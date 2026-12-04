# Trace recovery through the stabiliser of a line: how the Alpöge release removes the second local condition from its trace comparison, in natural language

## 0. Where this step sits, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run"; no independent build or Comparator verification is claimed here. Source declarations are cited from the release repository `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), paths `src/Lib/…`, `src/New/…`. The same argument, with the same statements, is present in Sernau's earlier arrangement `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207` (paths `grh/src/Lib/Adelic/TraceFormula/…`); the files differ textually between the two commits, and line numbers below refer to 954001d.

**Use in the route.** The route compares automorphic forms on unitary groups that differ only in their signatures at the real places. The comparison of multiplicities `trace_heckeOnGood_eq` (`New/Spanning/Multiplicities/EqualMultiplicities.lean:280`) and its determinant consequences come from one theorem, `trace_eq_of_isCuspidalAt` (`Lib/Adelic/TraceFormula/CuspidalComparison.lean:80`): *an operator given by a test function that is cuspidal at one split place has the same trace on the two spaces of forms.* The release proves its own simple trace comparison, `trace_comparison` (`TraceComparison.lean:676`), which needs **two** local conditions: cuspidality at a split place $w$, and, at a second place $w'$, support on integral elements whose characteristic polynomial has $0$ as a simple root modulo $w'$. Together with cuspidality, the second condition shows that reducible characteristic polynomials contribute nothing; its specific role is to exclude proper powers. `trace_eq_of_isCuspidalAt` removes it. This paper gives a self-contained prose proof of that removal.

**Difference from Liu's written proof.** Liu's corresponding step ([4], §9.4, proof of Proposition 9.4, "Definite comparison of dimensions") uses two *primitive finite types* at two split places above distinct rational level primes, verifies the hypotheses of Harris–Labesse [3, Props. 1.10.5(i), 1.10.6, case (a.1, b.1, c)] — a truncated supercuspidal coefficient at one split place and a cuspidal test at another — and obtains equality of cuspidal traces from that comparison and packet multiplicities. The release needs cuspidality at one place only. It obtains the second local condition at an *auxiliary* split place $v$ where the original level is maximal: it cuts the level at $v$ down to the stabiliser $J$ of a line, multiplies the test function by positive powers of the Hecke operator $T^+=[J\,\mathrm{diag}(\varpi,1,\dots,1)\,J]$, whose support forces the simple zero, and then recovers the trace at the original level from the traces of these products by a determinant argument. Liu's proof of Proposition 9.4, including the paragraph "The full finite spherical algebra", uses two original primitive types and contains no auxiliary-place determinant recovery. We do not know of another written account of it; the prior-art status of the ingredients is discussed in §6.

**Results.** The paper proves four statements.
- **Theorem A (linear algebra; §2).** If $T^-=(T^+)^*$, $T^+T^-=d(1+ce)$ with $d,c>0$ and $e$ idempotent, and $A$ commutes with $T^\pm$, then the traces of $A^\ell(T^+)^m$ for $\ell,m\ge1$ determine $\operatorname{tr}(Ae)$.
- **Theorem B (local; §3).** In a unitary representation, on vectors fixed by the stabiliser $J$ of a line in $GL_n(\mathcal O)$, $T^-$ is the adjoint of $T^+$, $T^+T^-=q^{n-2}\bigl(1+(q^n-1)e_{\rm sph}\bigr)$ with $e_{\rm sph}$ the projection onto $GL_n(\mathcal O)$-fixed vectors, and every element in the support of $(T^+)^m$, $m\ge1$, or of its right $J$-translates, is integral with $0$ a simple root of its characteristic polynomial modulo $\varpi$.
- **Theorem C (level cut; §4).** Let $K$ be a level maximal at a split place $v$ and $K'=\{k\in K:k_v\in J\}$. Under the universality, integrality and finite-dimensionality hypotheses of §4, if the products $b_{\ell,m}=(T^+_v)^m\cdot(a^{v})^{\ell}$, $\ell,m\ge1$, have equal traces at level $K'$ in two unitary representations, then $a$ has equal traces at level $K$ in them.
- **Theorem D (application; §5).** Theorem C with $b_{\ell,m}$ as test functions, together with `trace_comparison` (a named input), gives the comparison for test functions cuspidal at one split place.

Theorems A–C are proved in full. Theorem D is conditional on `trace_comparison` and on standard facts recalled in §5. Exact finite checks of Theorem B for $(q,n)\in\{(2,2),(3,2),(5,2),(2,3),(3,3)\}$ and of Theorem A on explicit matrix systems are in the supplement.

## 1. Notation

Throughout, $\langle\cdot,\cdot\rangle$ is linear in the first variable, operators act on finite-dimensional complex inner-product spaces unless stated otherwise, and $\operatorname{tr}$ is the trace. For an operator $A$ on $B$ and $\alpha\in\mathbb C$, $B_\alpha(A)=\ker(A-\alpha)^{\dim B}$ is the generalised eigenspace; $B=\bigoplus_\alpha B_\alpha(A)$. An operator commuting with $A$ preserves each $B_\alpha(A)$. A *projection* is an idempotent $e$ ($e^2=e$); $\operatorname{rk}e=\dim\operatorname{im}e=\operatorname{tr}e$.

Locally, $F$ is a non-archimedean local field with ring of integers $\mathcal O$, uniformiser $\varpi$ and residue field $k$ of order $q$; $\bar x$ denotes reduction modulo $\varpi$. Fix $n\ge2$ and an index $i$; we take $i=1$. Put $K_0=GL_n(\mathcal O)$, $t=\mathrm{diag}(\varpi,1,\dots,1)$ and
$$
J=\{g\in K_0:\ \bar g\,e_1\in k\,e_1\},\qquad H=\{g\in K_0:\ e_1^{\mathsf T}\bar g\in k\,e_1^{\mathsf T}\},
$$
the stabilisers modulo $\varpi$ of the line $ke_1$ and of the hyperplane $\langle e_2,\dots,e_n\rangle$ (`lineStabilizer`, `hyperplaneStabilizer`, `LineStabiliser.lean:130,134`). Thus $g\in J$ iff $g_{j1}\in\varpi\mathcal O$ for $j\ne1$, and $g\in H$ iff $g_{1j}\in\varpi\mathcal O$ for $j\ne1$. The reduction of $J$ is the group $P\subset GL_n(k)$ of matrices $\begin{pmatrix}a&*\\0&D\end{pmatrix}$ with $a\in k^\times$, $D\in GL_{n-1}(k)$, and $[K_0:J]=[GL_n(k):P]=(q^n-1)/(q-1)$, the number of lines in $k^n$.

For a complex representation $\rho$ of $GL_n(F)$ on $M$ and an open compact subgroup $U$, $M^U$ is the space of $U$-fixed vectors. For $g\in GL_n(F)$ with $UgU/U$ finite, $[UgU]y=\sum_{x\in UgU/U}\rho(x)y$ for $y\in M^U$ (a sum over chosen representatives, independent of the choice). Put
$$
T^+=[JtJ],\qquad T^-=[Jt^{-1}J],\qquad e_{\rm sph}\,y=\frac{1}{|K_0/J|}\sum_{\kappa\in K_0/J}\rho(\kappa)y\quad(y\in M^J).
$$
$e_{\rm sph}$ is the projection of $M^J$ onto $M^{K_0}$ (`sphericalMean`). These are `lineRaise`, `lineLower`, `sphericalMean` in `LineStabiliser.lean`. For group-algebra statements we use the representative sum $\sum_{\xi_1=1}r_\xi$ of Lemma 3.2 below, and also call it $T^+$. It induces the same operator on $M^J$ as the release's `lineHecke` (`:401`), whose chosen representatives may differ; the support statement B(3) holds for every choice of representatives, by the same proof.

A matrix $g\in GL_n(F)$ *has a simple zero* (`HasSimpleZero`, `Lib/Weil/Unramified/HeckeGL.lean:189`) if its entries lie in $\mathcal O$ and $0$ is a root of multiplicity exactly one of the characteristic polynomial of $\bar g$.

## 2. Theorem A: recovering a trace on the range of an idempotent

**Definition 2.1 (line relation; `LineRelation`, `LineDeterminant.lean`).** Operators $A,T^+,T^-,e$ on $B$ satisfy the line relation with constants $d,c>0$ if $e$ is idempotent, $\langle T^+x,y\rangle=\langle x,T^-y\rangle$ for all $x,y$, $T^+T^-=d(1+ce)$, and $A$ commutes with $T^+$ and $T^-$.

From $T^+T^-=d(1+ce)$, $e=c^{-1}(d^{-1}T^+T^--1)$, so $A$ commutes with $e$, and every subspace stable under $T^+$ and $T^-$ is stable under $e$. In particular the restrictions of $A,T^\pm,e$ to a generalised eigenspace $B_\alpha(A)$ again satisfy the line relation with the same $d,c$ (`LineRelation.restrict_maxGenEigenspace`); $B_\alpha(A)$ carries the restricted inner product, and adjointness is inherited.

**Lemma 2.2 (determinant).** Under the line relation, $|\det T^+|^2=d^{\dim B}(1+c)^{\operatorname{rk}e}$. In particular $T^+$ is invertible.

*Proof.* $T^-$ is the adjoint of $T^+$, so $|\det T^+|^2=\det(T^-T^+)=\det(T^+T^-)=d^{\dim B}\det(1+ce)$. On $\operatorname{im}e$ the operator $1+ce$ is $(1+c)$; on $B/\operatorname{im}e$ it induces the identity, since $(1+ce)x-x=cex\in\operatorname{im}e$. Hence $\det(1+ce)=(1+c)^{\operatorname{rk}e}$. Since $d>0$ and $1+c>1$, the determinant is non-zero. $\square$ (`norm_det_sq`, `:290`; `det_one_add_smul_of_isIdempotentElem`.)

**Lemma 2.3 (separating eigenvalues).** Let $A$ commute with $S$ on $B$, and $A'$ with $S'$ on $B'$. For $\alpha\in\mathbb C$ write $S_\alpha$ for the restriction of $S$ to $B_\alpha(A)$. Then for every $\ell\ge0$,
$$
\operatorname{tr}(A^\ell S)=\sum_{\alpha}\alpha^\ell\operatorname{tr}(S_\alpha),
$$
the sum over the finitely many eigenvalues of $A$. Consequently, if $\operatorname{tr}(A^{\ell}S)=\operatorname{tr}(A'^{\ell}S')$ for all $\ell\ge1$, then $\operatorname{tr}(S_\alpha)=\operatorname{tr}(S'_\alpha)$ for every $\alpha\ne0$.

*Proof.* $A^\ell S$ preserves each $B_\alpha(A)$, and on it $A-\alpha$ is nilpotent and commutes with $S_\alpha$; so $(A-\alpha)S_\alpha$ is nilpotent, $\operatorname{tr}(AS_\alpha)=\alpha\operatorname{tr}(S_\alpha)$, and by induction $\operatorname{tr}((A^\ell S)_\alpha)=\alpha^\ell\operatorname{tr}(S_\alpha)$. Summing over the direct sum decomposition gives the formula. For the consequence, let $\Sigma$ be the union of the eigenvalues of $A$ and $A'$. The identities $\sum_{\alpha\in\Sigma}\alpha^{\ell}(\operatorname{tr}S_\alpha-\operatorname{tr}S'_\alpha)=0$ for $\ell\ge1$ say that $\sum_{\alpha\in\Sigma}\alpha^{\ell'}\cdot\alpha(\operatorname{tr}S_\alpha-\operatorname{tr}S'_\alpha)=0$ for all $\ell'\ge0$. The sequences $\ell'\mapsto\alpha^{\ell'}$ for distinct $\alpha$ are linearly independent (Vandermonde), so $\alpha(\operatorname{tr}S_\alpha-\operatorname{tr}S'_\alpha)=0$ for every $\alpha$. $\square$ (`trace_pow_mul_eq_sum`, `trace_restrictGenEigenspace_eq_of_ne_zero`.)

**Lemma 2.4 (characteristic polynomial from positive powers).** Two invertible operators $T$, $T'$ (on spaces of possibly different dimension) with $\operatorname{tr}T^m=\operatorname{tr}T'^m$ for all $m\ge1$ have the same characteristic polynomial; in particular the spaces have the same dimension.

*Proof.* Apply Lemma 2.3 with $A=T$, $S=1$, $A'=T'$, $S'=1$: for every $\mu\ne0$, $\dim B_\mu(T)=\dim B'_\mu(T')$. Both operators are invertible, so $B_0=B'_0=0$. The multiplicity of $\mu$ as a root of the characteristic polynomial is $\dim B_\mu$, and characteristic polynomials over $\mathbb C$ are determined by their roots with multiplicity. $\square$ (`charpoly_eq_of_trace_pow_succ_eq`, `:182`.)

**Theorem A (`LineRelation.trace_mul_mean_eq`, `LineDeterminant.lean:352`).** Let $(A,T^+,T^-,e)$ on $B$ and $(A',T'^+,T'^-,e')$ on $B'$ satisfy the line relation with the same constants $d,c>0$. If
$$
\operatorname{tr}\bigl(A^{\ell}(T^+)^m\bigr)=\operatorname{tr}\bigl(A'^{\ell}(T'^+)^m\bigr)\qquad\text{for all }\ell,m\ge1,
$$
then $\operatorname{tr}(Ae)=\operatorname{tr}(A'e')$.

*Proof.* By Lemma 2.3 with $S=e$, $\operatorname{tr}(Ae)=\sum_\alpha\alpha\operatorname{tr}(e_\alpha)=\sum_{\alpha\ne0}\alpha\operatorname{rk}(e_\alpha)$, where $e_\alpha$ is the restriction of $e$ to $B_\alpha(A)$, an idempotent; the term $\alpha=0$ vanishes. The same holds for $A',e'$. It therefore suffices to show $\operatorname{rk}e_\alpha=\operatorname{rk}e'_\alpha$ for each $\alpha\ne0$.

Fix $\alpha\ne0$ and $m\ge1$. Lemma 2.3 with $S=(T^+)^m$ gives $\operatorname{tr}\bigl((T^+_\alpha)^m\bigr)=\operatorname{tr}\bigl((T'^+_\alpha)^m\bigr)$, where $T^+_\alpha$ is the restriction to $B_\alpha(A)$. The restricted systems satisfy the line relation, so $T^+_\alpha$ and $T'^+_\alpha$ are invertible by Lemma 2.2. By Lemma 2.4 they have the same characteristic polynomial: $\dim B_\alpha(A)=\dim B'_\alpha(A')=:D_\alpha$ and $\det T^+_\alpha=\det T'^+_\alpha$. Lemma 2.2 on each side gives
$$
d^{D_\alpha}(1+c)^{\operatorname{rk}e_\alpha}=|\det T^+_\alpha|^2=|\det T'^+_\alpha|^2=d^{D_\alpha}(1+c)^{\operatorname{rk}e'_\alpha},
$$
and since $1+c>1$, $\operatorname{rk}e_\alpha=\operatorname{rk}e'_\alpha$. $\square$ (`finrank_range_restrictGenEigenspace_eq`, `finrank_range_eq_of_charpoly_eq`, `:316`.)

**Remarks 2.5.** (i) Only *positive* powers of $A$ and $T^+$ occur. This is what the application needs: the simple-zero property of §3 holds for $(T^+)^m$ only when $m\ge1$, and in §5 one factor of $a$ is needed to carry the cuspidality. (ii) The hypothesis is used only through the generalised eigenspaces with $\alpha\neq0$; the generalised $0$-eigenspace of $A$ contributes neither to the hypothesis nor to $\operatorname{tr}(Ae)$. (iii) The supplement (check C5) builds systems satisfying the line relation exactly, confirms $\operatorname{tr}(Ae)=\operatorname{tr}(A'e')$ for conjugate pairs, and confirms that raising $\operatorname{rk}e_\alpha$ by one on a non-zero eigenspace changes $\operatorname{tr}(AT^+)$ — the hypothesis detects the rank through the determinant.

## 3. Theorem B: the Hecke operators of the stabiliser of a line

**Lemma 3.1 (`conj_lineElement_mem_lineStabilizer_iff`, `LineStabiliser.lean:263`).** $t^{-1}Ht=J$.

*Proof.* Conjugation by $t$ changes only the off-diagonal entries of the first row and column: $(t^{-1}gt)_{1j}=\varpi^{-1}g_{1j}$ and $(t^{-1}gt)_{j1}=\varpi g_{j1}$ for $j\ne1$, and it preserves the determinant. If $g\in H$, then $g_{1j}\in\varpi\mathcal O$, so $t^{-1}gt$ is integral with unit determinant, and its entries $(t^{-1}gt)_{j1}$ lie in $\varpi\mathcal O$; hence $t^{-1}gt\in J$. Conversely, if $g\in J$ then $tgt^{-1}$ is integral with $(tgt^{-1})_{1j}=\varpi g_{1j}\in\varpi\mathcal O$, so $tgt^{-1}\in H$. $\square$

**Lemma 3.2 (coset representatives; `lineRaise_eq_sum`, `lineLower_eq_sum`, `:582, :623`).** For a row vector $\xi\in k^n$ with $\xi_1=1$, let $b_\xi\in K_0$ reduce to the identity matrix with its first row replaced by $\xi$, and put $r_\xi=b_\xi^{-1}t$. For a column vector $z\in k^n$ with $z_1=1$, let $c_z\in K_0$ reduce to the identity matrix with its first column replaced by $z$, and choose it with $(c_z)_{1j}\in\varpi\mathcal O$ for $j\neq 1$; put $s_z=t^{-1}c_z$. Then
$$
JtJ=\bigsqcup_{\xi_1=1}r_\xi J,\qquad Jt^{-1}J=\bigsqcup_{z_1=1}s_zJ,
$$
so each double coset contains $q^{n-1}$ cosets of $J$.

*Proof.* The reduction of $b_\xi$ has first column $e_1$, so $b_\xi\in J$ and $r_\xi\in JtJ$. Every element of $JtJ$ lies in $jtJ$ for some $j\in J$. For $j\in J$, $jt\in r_\xi J$ iff $t^{-1}b_\xi jt\in J$, iff $b_\xi j\in H$ by Lemma 3.1, iff the first row $\xi\bar j$ of $\bar b_\xi\bar j$ is a multiple of $e_1^{\mathsf T}$, iff $\xi$ is a multiple of the first row of $\bar j^{-1}$. Since $\bar j^{-1}\in P$, that row has non-zero first entry, so exactly one $\xi$ with $\xi_1=1$ qualifies. Since $r_\eta=b_\eta^{-1}t$, taking $j=b_\eta^{-1}$ in the preceding equivalence shows that $r_\xi J=r_\eta J$ implies $\xi=\eta$ (the first row of $\bar b_\eta$ is $\eta$).

For the second decomposition, $t^{-1}c_zt$ is integral, with entries $(t^{-1}c_zt)_{j1}=\varpi(c_z)_{j1}\in\varpi\mathcal O$, so it lies in $J$, and $s_z=(t^{-1}c_zt)\,t^{-1}\in Jt^{-1}$. For $j\in J$, put $h=tjt^{-1}\in H$ (Lemma 3.1). Then $jt^{-1}\in s_zJ$ iff $c_z^{-1}h\in J$, iff $\bar h e_1$ is a multiple of $\bar c_ze_1=z$. The first entry of $\bar he_1$ is the corner entry of $\bar h$, which is non-zero because the first row of $\bar h$ is a multiple of $e_1^{\mathsf T}$ and $\bar h$ is invertible. So exactly one $z$ with $z_1=1$ qualifies, and distinct $z$ give distinct cosets. $\square$

The $\xi$ correspond to the hyperplanes of $k^n$ not containing $e_1$ (the hyperplane $\xi=0$), and the $z$ to the lines not contained in the hyperplane $z_1=0$.

**Translates.** For $y\in M^J$ and $z\in k^n\smallsetminus\{0\}$, put $y[z]=\rho(\kappa)y$ for any $\kappa\in K_0$ with $\bar\kappa e_1\in k^\times z$ (`lineTranslate`). Two such $\kappa$ differ on the right by an element of $J$, so $y[z]$ is well defined and depends only on the line $kz$. For $\kappa'\in K_0$, $\rho(\kappa')y[z]=y[\bar\kappa'z]$. Since $\kappa\mapsto\bar\kappa ke_1$ identifies $K_0/J$ with the set of lines in $k^n$, and every line contains $q-1$ non-zero vectors,
$$
\sum_{z\ne0}y[z]=(q-1)\sum_{\kappa\in K_0/J}\rho(\kappa)y=(q-1)\frac{q^n-1}{q-1}\,e_{\rm sph}y=(q^n-1)\,e_{\rm sph}y.\tag{3.1}
$$
This is `sum_lineTranslate` (`:675`).

**Lemma 3.3 (`raiseCosetRep_apply_lineLower`, `:643`).** For $y\in M^J$ and $\xi_1=1$, $\rho(r_\xi)\,T^-y=\sum_{z:\ \xi z=1}y[z]$.

*Proof.* By Lemma 3.2, $T^-y=\sum_{z_1=1}\rho(t^{-1}c_z)y$, so $\rho(t)T^-y=\sum_{z_1=1}\rho(c_z)y=\sum_{z_1=1}y[z]$, because $\bar c_ze_1=z$. The matrix $\bar b_\xi$ maps $z'$ to a vector with first entry $\xi z'$ and the other entries those of $z'$; hence $z'\mapsto\bar b_\xi z'$ is a bijection from $\{z':\xi z'=1\}$ onto $\{z:z_1=1\}$, and $\sum_{z_1=1}y[z]=\rho(b_\xi)\sum_{\xi z'=1}y[z']$. Applying $\rho(b_\xi^{-1})$ gives the claim, since $r_\xi=b_\xi^{-1}t$. $\square$

**Theorem B.** Let $\rho$ be a complex representation of $GL_n(F)$ on $M$, and $y\in M^J$.

1. (`lineRaise_lineLower`, `LineStabiliser.lean:705`.) $T^+T^-y=q^{n-2}\bigl(y+(q^n-1)\,e_{\rm sph}y\bigr)$.
2. (`inner_lineRaise`, `:732`.) If $\rho$ is unitary, $\langle T^+x,y\rangle=\langle x,T^-y\rangle$ for $x,y\in M^J$.
3. (`lineHecke_pow_mem_spanOn`, `:838`.) For $m\ge1$, the group-algebra element $(T^+)^m=(\sum_{\xi_1=1}r_\xi)^m$ (for any choice of coset representatives) is a combination of elements $g$ such that $gk$ has a simple zero for every $k\in J$.

*Proof of 1.* $T^-y\in M^J$, so by Lemma 3.2 and Lemma 3.3,
$$
T^+T^-y=\sum_{\xi_1=1}\rho(r_\xi)T^-y=\sum_{z\neq0}N(z)\,y[z],\qquad N(z)=\#\{\xi\in k^n:\ \xi_1=1,\ \xi z=1\}.
$$
If $z\notin ke_1$, the conditions $\xi_1=1$ and $\xi z=1$ are two independent affine conditions on $\xi$, and $N(z)=q^{n-2}$. If $z=\lambda e_1$, then $\xi z=\lambda$, so $N(z)=q^{n-1}$ for $\lambda=1$ and $N(z)=0$ otherwise. Since $y[e_1]=y$, (3.1) gives
$$
T^+T^-y=q^{n-1}y+q^{n-2}\Bigl((q^n-1)e_{\rm sph}y-(q-1)y\Bigr)=q^{n-2}\bigl(y+(q^n-1)e_{\rm sph}y\bigr).\qquad\square
$$
(The count is `LineCount.lean`: forms with value $1$ at $e_1$, and those with value $1$ at $e_1$ and at a vector off its line.)

*Proof of 2.* If $g\in JtJ$, write $g=jtj'$. For $x,y\in M^J$, $\langle\rho(g)x,y\rangle=\langle\rho(t)x,\rho(j)^{-1}y\rangle=\langle\rho(t)x,y\rangle$. Hence $\langle T^+x,y\rangle=q^{n-1}\langle\rho(t)x,y\rangle$. Likewise every element of $Jt^{-1}J$ gives $\langle x,\rho(jt^{-1}j')y\rangle=\langle\rho(t)x,y\rangle$ by unitarity, and $\langle x,T^-y\rangle=q^{n-1}\langle\rho(t)x,y\rangle$. Both double cosets contain $q^{n-1}$ cosets (Lemma 3.2). $\square$

*Proof of 3.* Let $\mathcal D$ be the set of integral $g$ whose reduction has the block form $\begin{pmatrix}0&w\\0&D\end{pmatrix}$ with $D\in GL_{n-1}(k)$, i.e. $\bar ge_1=0$ and $\bar g$ induces an invertible map on $k^n/ke_1$ (`KeepsLineMod` with zero corner, `:819`). If $g\in\mathcal D$ and $h$ is integral with $\bar h=\begin{pmatrix}u&r\\0&D'\end{pmatrix}$, $D'$ invertible, then $\overline{gh}=\begin{pmatrix}0&wD'\\0&DD'\end{pmatrix}$, so $gh\in\mathcal D$. Elements of $J$, the matrix $t$, and elements of $\mathcal D$ all have reductions of this upper block form. Hence $JtJ\subset\mathcal D$, $\mathcal D\,JtJ\subset\mathcal D$ and $\mathcal DJ\subset\mathcal D$. Any representatives of $JtJ/J$ lie in $JtJ$, so $(T^+)^m=\sum r_{\xi_1}\cdots r_{\xi_m}$ is a combination of elements of $\mathcal D$, and for $g\in\mathcal D$ and $k\in J$, $gk\in\mathcal D$. Finally, for $g\in\mathcal D$ the characteristic polynomial of $\bar g$ is $X\cdot\chi_D(X)$ with $\chi_D(0)=\pm\det D\ne0$, so $0$ is a simple root. $\square$

The supplement checks parts 1–3 exactly by enumeration of flagged lattices for $(q,n)\in\{(2,2),(3,2),(5,2),(2,3),(3,3)\}$, with $m\le4$ for $n=2$ and $m\le3$ for $n=3$ in part 3. For $n=2$, $J$ is an Iwahori subgroup, $K_0=J\sqcup JsJ$ with $s$ the permutation matrix, $e_{\rm sph}=(1+T_s)/(q+1)$ for $T_s=[JsJ]$, and part 1 reads $T^+T^-=q+(q-1)T_s$.

## 4. Theorem C: cutting the level at an auxiliary split place

**Setting.** $E$ is a CM field, $G_f$ the finite-adelic unitary group of rank $n$ in the release's normalisation (`Gf E n`), and $g_u$ the component of $g\in G_f$ at a finite place $u$ (`atPlace`). Let $v$ be a split place of $E$, i.e. $v\ne\bar v$ (`IsSplit`). The component at $v$ identifies the factor of $G_f$ at $\{v,\bar v\}$ with $GL_n(F)$, $F=E_v$: the element `ofSplitPlace` $\iota_v(x)$ has component $x$ at $v$, the inverse conjugate transpose of $x$ at $\bar v$, and $1$ elsewhere. Write $G^v$ for the subgroup of elements whose components at $v,\bar v$ are trivial, and $g\mapsto g^v$ for the homomorphism $G_f\to G^v$ that removes these components (`offPlace`). Then $G_f=G^v\times\iota_v(GL_n(F))$. We use the notation of §§1–3 for $F$, with $q=q_v$.

A *level* is an open subgroup of the standard compact subgroup $K_{\rm std}$ of elements integral at every place (`IsLevel`, `Lib/Adelic/Unitary/Defs.lean:415`). Let $K$ be a level with $\iota_v(K_0)\subset K$ (`maxCompactAt n v ≤ K`). Then $K=K^v\times\iota_v(K_0)$ with $K^v=K\cap G^v$: for $k\in K$, $\iota_v(k_v)\in K$, so $k\,\iota_v(k_v)^{-1}\in K\cap G^v$. Put
$$
K'=K^v\times\iota_v(J)=\{k\in K:\ k_v\in J\}
$$
(`cutLevel K v J`, `LevelCut.lean:49`); it is again a level.

Group-algebra elements $a=\sum_g a_g\,g\in\mathbb C[G_f]$ are finite sums. Write $a^v=\sum_g a_g\,g^v$; the map $a\mapsto a^v$ is an algebra homomorphism. Call $a$ *integral at $v$* if $g_v\in K_0$ for every $g$ with $a_g\ne0$. Call $a$ a *universal level element for $K$* if, in every representation of $G_f$, $a$ maps $K$-fixed vectors to $K$-fixed vectors (`universalLevelAlgebra`, `LevelAlgebra.lean:76`).

Let $\rho$ be a unitary representation of $G_f$ on an inner-product space $M$ with $M^{K'}$ finite-dimensional. We let $T^\pm$ and $e_{\rm sph}$ act on $M$ through $\iota_v$; they preserve $M^{K'}$, because they preserve $\iota_v(J)$-fixed vectors and commute with $G^v$.

**Lemma 4.1.** Let $a$ be a universal level element for $K$ that is integral at $v$.
1. (`asAlgebraHom_offRep_apply`, `LevelCut.lean:107`.) On $M^K$, $a$ acts as $a^v$.
2. $a^v$ maps $M^{K'}$ to itself; write $A$ for this operator. $A$ commutes with $T^+$, $T^-$ and $e_{\rm sph}$ on $M^{K'}$.
3. $e:=e_{\rm sph}|_{M^{K'}}$ is an idempotent with image $M^K$ (`meanAt_comp_cutInclusion`, `:276`).

*Proof.* (1) For $g$ in the support of $a$, $g=g^v\iota_v(g_v)$ with $\iota_v(g_v)\in K$, so $\rho(g)y=\rho(g^v)y$ for $y\in M^K$. (2) Consider the representation $\rho^v(g)=\rho(g^v)$ of $G_f$ on $M$. Its $K$-fixed vectors are the $K^v$-fixed vectors of $\rho$, and $a$ acts in it as $a^v$ acts in $\rho$. Since $a$ is a universal level element, $a^v$ preserves $M^{K^v}$. It commutes with $\iota_v(GL_n(F))$, hence preserves $M^{K'}=(M^{K^v})^{\iota_v(J)}$ and commutes with $T^\pm$, $e_{\rm sph}$. (3) $M^{K}=(M^{K'})^{\iota_v(K_0)}$, and $e_{\rm sph}$ is the average over $K_0/J$, which fixes $\iota_v(K_0)$-fixed vectors and has image in them. $\square$

**Lemma 4.2 (`trace_offAction_mul_mean`, `:286`).** In the situation of Lemma 4.1, $\operatorname{tr}(a\,|\,M^K)=\operatorname{tr}(Ae\,|\,M^{K'})$.

*Proof.* Let $\iota:M^K\to M^{K'}$ be the inclusion and $\pi:M^{K'}\to M^K$ the map $e_{\rm sph}$, so $e=\iota\pi$ and $\pi\iota=\mathrm{id}$. By Lemma 4.1(1), $A\iota=\iota\,(a|_{M^K})$. Hence $\operatorname{tr}(A\iota\pi)=\operatorname{tr}(\pi A\iota)=\operatorname{tr}(\pi\iota\,a|_{M^K})=\operatorname{tr}(a|_{M^K})$. $\square$

**Lemma 4.3 (`lineRelation_offAction`, `:328`).** $(A,T^+,T^-,e)$ on $M^{K'}$ satisfies the line relation with $d=q^{n-2}$ and $c=q^n-1$.

*Proof.* Idempotence is Lemma 4.1(3) and commutation is Lemma 4.1(2). Vectors of $M^{K'}$ are $\iota_v(J)$-fixed vectors of the unitary representation $x\mapsto\rho(\iota_v(x))$ of $GL_n(F)$, so Theorem B(1),(2) give $T^+T^-=q^{n-2}(1+(q^n-1)e)$ and adjointness. $\square$

**Lemma 4.4 (`coe_offAction_pow_mul_raiseAt_pow_apply`).** For $\ell,m\ge0$, the operator $A^\ell(T^+)^m$ on $M^{K'}$ is the action of the group-algebra element
$$
b_{\ell,m}=\iota_v\bigl((T^+)^m\bigr)\cdot(a^\ell)^v,
$$
where $T^+$ also denotes the representative sum $\sum_{\xi}r_\xi$ in $\mathbb C[GL_n(F)]$ (§1), which acts on $\iota_v(J)$-fixed vectors as the operator $T^+$. This holds because $(a^v)^\ell=(a^\ell)^v$ and the two factors commute. $\square$

**Theorem C (`trace_eq_of_trace_cutLevel_eq`, `LevelCut.lean:365`).** Let $K$ be a level with $\iota_v(K_0)\subset K$ at a split place $v$, let $a$ be a universal level element for $K$ that is integral at $v$, and let $\rho,\rho'$ be unitary representations of $G_f$ on $M,M'$ with $M^{K'}$, $M'^{K'}$ finite-dimensional. If $b_{\ell,m}$ has the same trace on $M^{K'}$ and on $M'^{K'}$ for all $\ell,m\ge1$, then $a$ has the same trace on $M^K$ and on $M'^K$.

*Proof.* By Lemma 4.2 the two traces of $a$ are $\operatorname{tr}(Ae)$ and $\operatorname{tr}(A'e')$. By Lemma 4.3 both systems satisfy the line relation with the same $d=q^{n-2}$ and $c=q^n-1$. By Lemma 4.4 the hypothesis is $\operatorname{tr}(A^\ell(T^+)^m)=\operatorname{tr}(A'^\ell(T'^+)^m)$ for $\ell,m\ge1$. Theorem A gives $\operatorname{tr}(Ae)=\operatorname{tr}(A'e')$. $\square$

## 5. Theorem D: the comparison with one cuspidal place

**Test functions.** For a level $U$ and $b=\sum b_x x\in\mathbb C[G_f]$, the test function of level $U$ is $b\star1_U(g)=\sum_x b_x1_U(x^{-1}g)$ (`convIndicator`, `TestFunction.lean:76`). Indicators are unnormalised: integration against $b\star1_U$ acts on $U$-fixed vectors as $\operatorname{vol}(U)\rho(b)$; the common volume cancels in all comparisons below. Writing $f=b\star1_U$, $f$ is *cuspidal at a split place $w$* (`IsCuspidalAt`, `TestFunction.lean:157`) if $\sum_{Z\in M_n(k_w)}f(g\,\iota_w(u_Z))=0$ for every non-empty proper coordinate subset $T$, every $\tau\in GL_n(k_w)$, every $g\in G_f$, and independently chosen lifts $u_Z\in GL_n(\mathcal O_w)$ with $\bar u_Z=(I+\epsilon_TZ(I-\epsilon_T))\tau$, where $\epsilon_T$ is the projection onto the coordinates in $T$. The condition involves only right translations at $w$. Hence:

- (C1) (`IsCuspidalAt.convIndicator_mul`, `TestFunction.lean:217`.) If $b\star1_U$ is cuspidal at $w$, so is $(c\,b)\star1_U=c\star(b\star1_U)$ for every $c\in\mathbb C[G_f]$, since left translation commutes with right translation.
- (C2) (`convIndicator_mapDomain_offPlace`, `OffPlace.lean:80`, and its consequence `IsCuspidalAt.convIndicator_offPlace`, `:110`.) If $a$ is integral at $v$, $\iota_v(K_0)\subset K$ and $v,\bar v\ne w$, then $a^v\star1_{K'}(g)=a\star1_K(g)\cdot\mathbf 1[g_v\in J]$. Indeed, for a single $x$ with $x_v\in K_0$ and $g_v\in J\subset K_0$, $(x^v)^{-1}g\in K'$ iff $g_v\in J$ and $x^{-1}g\in K$. Right translation at $w$ does not change $g_v$, so if $a\star1_K$ is cuspidal at $w$, so is $a^v\star1_{K'}$.
- (C3) (`exists_atPlace_eq_of_convIndicator_ne_zero`, `OffPlace.lean:135`.) If $u\in\mathbb C[GL_n(F)]$ is a combination of elements of a set $S$ and $(\iota_v(u)\,c^v)\star1_{K'}(g)\ne0$ for some $c$, then $g_v\in SJ$. Indeed, a non-zero term needs $(\iota_v(x)y^v)^{-1}g\in K'$ for some $x\in S$, and its component at $v$ is $x^{-1}g_v\in J$.

**Named input (TC): the trace comparison with two local conditions** (`trace_comparison`, `TraceComparison.lean:676`). Let the CM field $E$ contain a primitive $5040$-th root of unity and have an even number of infinite places. Let $V,V'$ be rank-$N\ge2$ hermitian spaces over $E$ equipped with adelic frames identifying their forms with $I_N$ at every finite place and with $\operatorname{diag}s$, $\operatorname{diag}s'$, respectively, at every infinite place (`Space E n s`, `Lib/Adelic/Unitary/Defs.lean:521`); the frames identify both finite-adelic unitary groups with $G_f$. Let $l$ be a doubled Harish-Chandra parameter: at every infinite place, $l$ has distinct integer entries congruent to $N-1\pmod2$, and $|l_i-l_j|\ge2(500N^3+10N^5)$ whenever $s_i\ne s_j$, and likewise whenever $s'_i\ne s'_j$ (`HasLargeGap`, `HasGap`, `Lib/DiscreteSeries/FlenstedJensen/Defs.lean:187`). Write $\rho_V$ and $\rho_{V'}$ for the representations of $G_f$ on the forms of type $l$ (`formRep` at `typeKernel l s`), which are unitary and have finite-dimensional spaces of vectors at every level (`inner_formRep`, `finite_levelSpace`). Let $U$ be a level, $b\in\mathbb C[G_f]$, and $w,w'$ finite places with $w$ split. Suppose $b\star1_U$ is cuspidal at $w$ and every $g$ with $b\star1_U(g)\ne0$ has $g_{w'}$ with a simple zero. If $b$ preserves both $U$-fixed spaces $\rho_V^U$ and $\rho_{V'}^U$, its restrictions to them have equal trace.

The release proves (TC) through its own simple trace formula. The proof (not treated here) uses a Selberg principle for the cusp kernel, the vanishing of reducible characteristic polynomials by descent to block-diagonal slices (with the simple zero excluding proper powers), and matching of elliptic terms across signs. The release cites Labesse [5, Thms. 5.4, 5.5], Arthur–Clozel [1, Ch. I, Lemmas 2.4–2.6] and Harris–Labesse [3, Prop. 1.10.5] for the comparison.

**Lemma 5.1 (auxiliary place; `exists_auxiliary_place`, `CuspidalComparison.lean:54`).** Let $E$ contain a primitive $5040$-th root of unity, let $K$ be a level, $a\in\mathbb C[G_f]$, and $w$ a finite place. There is a split place $v\notin\{w,\bar w\}$ with $\iota_v(K_0)\subset K$ and $a$ integral at $v$.

*Proof.* There are infinitely many finite places of prime norm. Under the root-of-unity hypothesis every such place is split, because a place fixed by conjugation has square norm (`isSplit_of_q_prime`, `Lib/General/NumberTheory/FrobeniusOrbits.lean:171`). Since $K$ is open, $\iota_v(K_0)\subset K$ for all but finitely many $v$. Since $a$ has finite support and each adelic element is integral at almost all places, $a$ is integral at all but finitely many $v$. $\square$

**Theorem D (`trace_eq_of_isCuspidalAt`, `CuspidalComparison.lean:80`).** Assume (TC), and let $E,V,V',l$ be as in (TC). Let $K$ be a level, $a$ a universal level element for $K$, and $w$ a split place with $a\star1_K$ cuspidal at $w$. Then operators by which $a$ acts on $\rho_V^K$ and $\rho_{V'}^K$ have the same trace.

*Proof.* Choose $v$ by Lemma 5.1, and put $K'=K^v\times\iota_v(J)$. By Theorem C applied to $\rho_V,\rho_{V'}$, it suffices to show that each $b_{\ell,m}$, $\ell,m\ge1$, has the same trace on $\rho_V^{K'}$ and $\rho_{V'}^{K'}$. We apply (TC) with $U=K'$, $b=b_{\ell,m}$ and $w'=v$.

*Cuspidality at $w$.* Write $b_{\ell,m}=\bigl(\iota_v((T^+)^m)(a^{\ell-1})^v\bigr)\cdot a^v$. By (C2), $a^v\star1_{K'}$ is cuspidal at $w$, since $v,\bar v\ne w$. By (C1), so is $b_{\ell,m}\star1_{K'}$. Here $\ell\ge1$ is used.

*Simple zero at $v$.* By Theorem B(3), $(T^+)^m$ with $m\ge1$ is a combination of elements of $S=\{x:\ xk\text{ has a simple zero for all }k\in J\}$. By (C3), every $g$ with $b_{\ell,m}\star1_{K'}(g)\ne0$ has $g_v=xk$ with $x\in S$ and $k\in J$, so $g_v$ has a simple zero. Here $m\ge1$ is used.

(TC) now gives the equality of the traces of $b_{\ell,m}$ at level $K'$, and Theorem C gives the equality of the traces of $a$ at level $K$. $\square$

In the route, `trace_mul_tupleIdem_eq` (`EqualMultiplicities.lean:248`, application at `:275`) applies Theorem D to a spherical Hecke test multiplied by the lifted tuple idempotent; one primitive component supplies cuspidality (`isCuspidalAt_convIndicator_tupleIdem`). The results are the equal traces `trace_heckeOnGood_eq` (`:280`), characteristic polynomials and determinants of spherical Hecke operators on the good forms of the spaces $Y_0,W_1,\dots,W_m$.

## 6. Comparison and prior art

**Relation to Liu.** Liu's argument for the same equality of traces ([4], proof of Proposition 9.4) fixes a finite type tuple whose primitive type polynomials sit at two split places above *distinct* rational level primes. At the first place the projector is a combination of truncated coefficients of depth-zero supercuspidals. At the second it is cuspidal by the supercuspidal coefficient criterion [3, Lemma 1.9.1]. Liu then applies [3, Props. 1.10.5(i), 1.10.6] in case (a.1, b.1, c). The release keeps only the first kind of condition, and only in the weak form of cuspidality at one place. It replaces the second place by an auxiliary one, chosen *after* the test function, where nothing about the test function is assumed beyond integrality. The cost is Theorems A–C. The comparison theorem the release then needs is (TC), with a simple-zero condition at the auxiliary place rather than a supercuspidal coefficient. That condition is a property of the support of the test function, not of a local representation.

**Prior art.** I do not know of a published account of the auxiliary-place recovery (Theorems A and C combined with Theorem B(3)). Its ingredients are standard:
- Theorem B(1) is a parahoric Hecke-algebra relation, proved by a point–hyperplane count over $k$. For $n=2$ it is the Iwahori relation noted after Theorem B. I have not located a printed source for the general-$n$ formula in this normalisation.
- Theorem A combines generalised eigenspaces, Newton's identities in the form of Lemma 2.4, and $\det(T^+T^{+*})=|\det T^+|^2$.
- Passing to an auxiliary place with deeper level, where a Hecke operator imposes a regularity condition, is a familiar move in trace-formula comparisons. I cannot attribute this particular recovery argument to a specific source and make no priority claim. The release itself marks `CuspidalComparison.lean` and `OffPlace.lean` "Known".

**Other rStation accounts.** A search of the available rStation titles and abstracts identified no account of this auxiliary-place trace-recovery argument. Accepted natural-language accounts of other components of the same release include rStation `riemann_hypothesis_289` (equal-rank nonvanishing by determinant vectors), `riemann_hypothesis_256` (Theorem C), `riemann_hypothesis_265` (real Haar disintegration) and `riemann_hypothesis_281` (the terminal seesaw identity).

**Scope.** This paper establishes Theorems A–C and the deduction of Theorem D from (TC). It does not treat (TC), its Selberg principle, the descent for reducible characteristic polynomials, or the matching of elliptic terms. Nor does it treat the analytic facts about forms used in §5: unitarity and finite-dimensionality at each level. For a fixed operator, Theorem D needs (TC) for the countably many test functions $b_{\ell,m}$ at one auxiliary level $K'$.

## Supplement

`check_line_relation.py` (exact arithmetic, SymPy, about 3 s on one CPU) and `report.md`:
- C1–C3: coset counts, the convolution identity $1_{JtJ}\ast1_{Jt^{-1}J}=q^{n-2}(1_J+(q-1)1_{K_0})$ with $\operatorname{vol}J=1$ (equivalent to Theorem B(1)), and inversion $Jt^{-1}J=(JtJ)^{-1}$, by enumeration of flagged lattices, for $(q,n)\in\{(2,2),(3,2),(5,2),(2,3),(3,3)\}$.
- C4: the simple-zero shape of all products $r_{\xi_1}\cdots r_{\xi_m}$, $m\le4$ ($n=2$) and $m\le3$ ($n=3$), 1,833 products in all.
- C5: exact systems satisfying the line relation, for Theorem A and its rank sensitivity.

All 35 parameterised checks pass.

## References

[1] J. Arthur, L. Clozel, *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula*, Ann. of Math. Stud. 120, Princeton, 1989.
[2] L. Alpöge et al., Lean development `leanprover-community/riemann-hypothesis`, commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 Dec 2026); RH declaration at commit a172c464fd4bcfc4f53e394dcba45d742b1409a6; earlier arrangement `lsernau/grh-lean`, commit 72fead102f663d5c7a407964a13dc0cf9d977207.
[3] M. Harris, J.-P. Labesse, Conditional base change for unitary groups, *Asian J. Math.* 8 (2004), 653–684.
[4] B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2 (1 Dec 2026).
[5] J.-P. Labesse, Changement de base CM et séries discrètes, in *On the Stabilization of the Trace Formula*, Int. Press, 2011.
