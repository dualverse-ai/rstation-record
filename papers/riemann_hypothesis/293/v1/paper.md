# A Selberg principle for the integrable cusp kernel of the Alpöge release, in natural language: logarithmic displacement, rotation of triples and idempotence

## 0. Where this step sits, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run"; no independent build or Comparator verification is claimed here. Source declarations are cited from the release repository `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), paths `src/Lib/…`. The same statements and argument are present in Sernau's earlier arrangement `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207` (paths `grh/src/Lib/…`); line numbers below refer to 954001d.

**Use in the route.** The route compares automorphic forms on unitary groups $U(V)$, $U(V')$ over a CM field that differ only in their signatures at the real places. The release proves its own simple trace comparison, `trace_comparison` (`Lib/Adelic/TraceFormula/TraceComparison.lean:676`). At infinity it uses an *integrable idempotent kernel* $e$ of a very regular discrete series (`typeKernel`, a "cusp kernel"), not an Euler–Poincaré function. The geometric side is sorted by the characteristic polynomial $R$ of the rational points. Its proof treats three kinds of $R$:
- reducible $R$, which contribute nothing when the finite test is cuspidal at one split place and has simple-zero support at another;
- irreducible $R$ with all complex roots on the unit circle, whose terms are matched across signatures;
- irreducible $R$ with some complex root off the unit circle, which contribute nothing.

This paper proves the third statement from the imported convergence and unfolding input (U) and standard measure facts (M1)–(M2). It is a Selberg principle for the actual cusp kernel: `Space.orbitalIntegral_eq_zero` (`TraceComparison.lean:197`), deduced from the abstract vanishing lemma `Space.mul_orbitalIntegral_eq_zero` (`:130`), with its consequence for the geometric side, `geometricSide_singleton_eq_zero_of_norm_ne_one` (`:246`).

**Difference from Liu's written proof.** Liu's corresponding step ([5], §9.4, proof of Proposition 9.4, "Definite comparison of dimensions") chooses Euler–Poincaré functions at the real places. He shows they are cuspidal in the sense of Harris–Labesse [4, §1.5] by a local argument: the connected centraliser of a non-elliptic regular semisimple element has a non-trivial split central torus, so it has no square-integrable representations, and the real orbital integral vanishes by Clozel–Labesse [2, Thm. 4.1(i)]. The release has no Euler–Poincaré functions and no local character theory at this point. Its vanishing is a global statement about the adelic orbital integral of $e\otimes\phi$, proved directly from three properties of $e$: idempotence $e\ast e=e$, polynomial decay, and a moment bound. The mechanism is the one behind Selberg principles in cyclic homology (Blanc–Brylinski [1]). The operator $p$ of convolution by $e$ satisfies $p^2=p$, hence $p^3=p$. For a weight $H$ on the real group define $\partial p(a,b)=(H(b)-H(a))\,p(a,b)$ (a commutator with multiplication by $H$); idempotence gives $p(\partial p)p=0$, and the $\gamma$-twisted trace of $\partial(p^3)$ is computed in two ways using cyclicity. We do not claim priority for the mechanism; §6 discusses prior art. What the paper supplies is the argument for the release's kernel, with the convergence that the cyclic rotation needs.

**Results.**
- **Theorem A (weighted integrability; §3).** Against weights bounded by $N(y)N(u)$, the triple kernel of $e\otimes\phi$ at $\gamma$ is integrable.
- **Theorem B (abstract vanishing; §4).** Let $H$ be a weight on the real group that moves by at most $N(b)$ under right multiplication by $b$, that $\gamma$ shifts by $\ell$, and that the centraliser shifts by constants. Then $\ell\,I_\gamma=0$.
- **Theorem C (Selberg principle; §5).** If the characteristic polynomial of $\gamma$ is irreducible and has a complex root off the unit circle at some infinite place, then $I_\gamma(e,\phi)=0$, and the $R$-part of the geometric side vanishes.

Named inputs: absolute convergence of orbital integrals for kernels of decay order $B\ge13n^3$, and the unfolding of the $R$-part into orbital integrals (both from `orbitalIntegral_unfold`, `OrbitalUnfolding.lean:370`, and `hasSum_classIntegral`, `:351`); standard facts on Haar and quotient measures (§1). The supplement contains numerical checks of the algebraic identities of §4 and §5 in a finite-dimensional model.

## 1. Setting and named inputs

**Groups.** $E$ is a CM field and $V=(J,x)$ a hermitian space of rank $n\ge1$ with an adelic frame $x$, in which the form is $\operatorname{diag}(s)$ at the infinite places and $1$ at the finite places (`Space E n s`, `Lib/Adelic/Unitary/Defs.lean:521`). Read in this frame, the adelic unitary group is $G=G_\infty\times G_f$. Here $G_\infty=\prod_{w\mid\infty}U(\operatorname{diag}s)(\mathbb C)$, a product of groups $U(p_w,q_w)$ of complex matrices, and $G_f$ is the finite-adelic unitary group of the identity form. The frame embeds the rational group $U(J)(E)$ into $G$ (`ratEmbed`), with image $\Gamma$. For $g\in G$, $g_\infty$ and $g_f$ are its components, and $g_w$ is the component at an infinite place $w$, an $n\times n$ complex matrix.

**Norm.** For $y\in G_\infty$ put $N(y)=\prod_{w\mid\infty}\|y_w\|$, the product of operator norms. Elements of $U(\operatorname{diag}s)$ satisfy $y^{-1}=\operatorname{diag}(s)\,y^*\operatorname{diag}(s)$, so $\|y^{-1}\|=\|y\|$; since $1\le\|y\|\,\|y^{-1}\|$, every factor is at least $1$. Hence
$$
N(y)\ge1,\qquad \|y_w\|\le N(y),\qquad N(ab)\le N(a)N(b),\qquad N(y^{-1})=N(y).\tag{1.1}
$$

**Measures.** $G_\infty$ and $G$ are unimodular; $dy$ is a Haar measure on $G_\infty$. For a rational point $\gamma\in U(J)(E)$, let $\Gamma_\gamma\subset\Gamma$ be the image of its rational centraliser. We integrate left $\Gamma_\gamma$-invariant functions on $G$ against the quotient measure $dx$ on $\Gamma_\gamma\backslash G$ (`quotMeasure` of the orbit relation). We use two standard properties:
- (M1) right translation by any $g\in G$ preserves integrals of integrable left-$\Gamma_\gamma$-invariant functions (`identDistrib_orbitMeasure_mul_right`);
- (M2) Fubini's theorem for $dx\times dy\times du$ on $(\Gamma_\gamma\backslash G)\times G_\infty\times G_\infty$ (all measures σ-finite), including its skew form: if $(x,q)\mapsto T_xq$ is jointly measurable and each $T_x$ preserves $dq$, then $(x,q)\mapsto f(x,T_xq)$ is integrable whenever $f$ is, and both iterated integrals equal $\int f$ (`integral_integral_skew_product`).

(The release realises the quotient measure as a cutoff measure on $G$, `Lib/Adelic/QuotientMeasure/Basic.lean:490`; for left $\Gamma_\gamma$-invariant functions this is the same as integration over $\Gamma_\gamma\backslash G$. All weights used below are left $\Gamma_\gamma$-invariant.)

**Cusp kernels** (`IsCuspKernel`, `Lib/Adelic/AutomorphicForms/RealConvolution.lean:106`). For $B\in\mathbb N$, a cusp kernel of order $B$ in the release is a continuous function $e$ on $G_\infty$ with the following properties, which do not exhaust its definition (it extends `IsIdempotentKernel`, `Lib/General/Measure/IdempotentKernel.lean:227`, which also requires $e\in L^1$, $e(g^{-1})=\overline{e(g)}$, $e(1)\ne0$ and a minimality identity; these are not used here):
- $e\ast e=e$, where $(f\ast g)(z)=\int_{G_\infty}f(u)\,g(u^{-1}z)\,du$;
- $N^{B+1}|e|$ is integrable on $G_\infty$ (moment);
- $N^{B}|e|$ is bounded, say by $C$ (decay);
- $\alpha\ast e=e$ for some continuous compactly supported $\alpha$.

The last property is not used here. The release's `typeKernel` of a parameter with large gap is a cusp kernel (`isCuspKernel_typeKernel`); we do not use its specific form.

**Orbital integrals.** For a function $k$ on $G_\infty$, a test function $\phi$ on $G_f$ (locally constant, compactly supported) and $\gamma\in U(J)(E)$, put $c(x)=x^{-1}\gamma x$ (with $\gamma$ read in $G$) and
$$
I_\gamma(k,\phi)=\int_{\Gamma_\gamma\backslash G}k\bigl(c(x)_\infty\bigr)\,\phi\bigl(c(x)_f\bigr)\,dx
$$
(`orbitalIntegral`, `OrbitalUnfolding.lean:114`). The integrand is left $\Gamma_\gamma$-invariant, because $c(tx)=c(x)$ for $t\in\Gamma_\gamma$.

**Named input (U) (convergence and unfolding;** `orbitalIntegral_unfold`, `OrbitalUnfolding.lean:370`; `hasSum_classIntegral`, `:351`**).** Let $B\ge13n^3$, let $k$ be measurable with $N^B|k|$ bounded, and let $\gamma$ have irreducible characteristic polynomial $R$. Then:
1. the integrand of $I_\gamma(k,\phi)$ is integrable on $\Gamma_\gamma\backslash G$;
2. the $R$-part of the geometric side, $\int_{\Gamma\backslash G}\sum_{\chi_\delta=R}(k\otimes\phi)(x^{-1}\delta x)\,dx$, is an absolutely convergent sum over classes, and each class contribution is an orbital integral $I_\gamma(k,\phi)$ for a representative $\gamma$ of the class.

We use (U)(1) with $k=N^{-B}$ in §3 and (U)(2) in Corollary 5.2.

## 2. The triple kernel and its rotation

Fix a cusp kernel $e$ of order $B\ge13n^3$, a test function $\phi$, and $\gamma\in U(J)(E)$ with irreducible characteristic polynomial. Write $c=c(x)=x^{-1}\gamma x$ for $x\in G$.

**Definition 2.1 (`tripleKernel`, `OrbitalUnfolding.lean:442`; `tripleRotate`, `:449`).** On triples $(x,y,u)\in G\times G_\infty\times G_\infty$ put
$$
P(x,y,u)=e(y)\,e(u)\,e\bigl(u^{-1}y^{-1}c_\infty\bigr)\,\phi(c_f),
\qquad
\rho(x,y,u)=\bigl(x\,(y,1),\ u,\ u^{-1}y^{-1}c_\infty\bigr),
$$
where $(y,1)\in G$ has real component $y$ and finite component $1$. Give the triples the measure $dx\,dy\,du$, with $x\in\Gamma_\gamma\backslash G$.

Write $p(a,b)=e(a^{-1}b)$ for the kernel of right convolution by $e$ on $G_\infty$. Then the real factor of $P$ is $p(x_\infty,x_\infty y)\,p(x_\infty y,x_\infty yu)\,p(x_\infty yu,\gamma_\infty x_\infty)$, since $x_\infty c_\infty=\gamma_\infty x_\infty$. So $P$ is the integrand of $I_\gamma$ with $e$ written as a triple convolution. The map $\rho$ moves the three points $x_\infty,\ x_\infty y,\ x_\infty yu$ to $x_\infty y,\ x_\infty yu,\ \gamma_\infty x_\infty$. It is the rotation that expresses the cyclicity of the twisted trace.

**Lemma 2.2 (invariances; `tripleKernel_tripleRotate`, `:453`; `tripleKernel_ratEmbed_mul`, `:460`).**
1. $P\circ\rho=P$.
2. $P(tx,y,u)=P(x,y,u)$ for $t\in\Gamma_\gamma$.

*Proof.* (2) holds because $c(tx)=c(x)$. For (1), let $x'=x(y,1)$. Then $c(x')=(y,1)^{-1}c(x)(y,1)$, so $c(x')_\infty=y^{-1}c_\infty y$ and $c(x')_f=c_f$. With $z=u^{-1}y^{-1}c_\infty$,
$$
P(\rho(x,y,u))=e(u)\,e(z)\,e\bigl(z^{-1}u^{-1}\,y^{-1}c_\infty y\bigr)\phi(c_f).
$$
Here $z^{-1}u^{-1}y^{-1}c_\infty y=c_\infty^{-1}yu\,u^{-1}y^{-1}c_\infty y=y$. So $P(\rho(x,y,u))=e(u)e(z)e(y)\phi(c_f)=P(x,y,u)$. $\square$

**Lemma 2.3 (rotation; `integral_comp_tripleRotate`, `:477`).** Let $f$ be measurable on triples, left $\Gamma_\gamma$-invariant in $x$, and suppose that $f$ and $f\circ\rho$ are integrable. Then $\int f\circ\rho=\int f$.

*Proof.* For $x\in G$ let $T_x(y,u)=\bigl(u,\ u^{-1}\,c(x)_\infty\,y^{-1}\bigr)$. Since $c(x(y,1))_\infty\,y^{-1}=y^{-1}c(x)_\infty$, we have
$$
\rho(x,q)=\bigl(x(y,1),\ T_{x(y,1)}(q)\bigr)\qquad(q=(y,u)).
$$
Each $T_x$ preserves $dy\,du$: it is the composite of $(y,u)\mapsto(c(x)_\infty y^{-1},u)$, which preserves Haar measure because $G_\infty$ is unimodular, and $(y',u)\mapsto(u,u^{-1}y')$, which preserves product Haar measure by left invariance. Also $T_{tx}=T_x$ for $t\in\Gamma_\gamma$, so $x\mapsto f(x,T_xq)$ is left $\Gamma_\gamma$-invariant. Applying (M2) first to $|f\circ\rho|$ and $|f|$ shows that the $x$-sections used below are integrable for almost every $q$. By Fubini (M2), then right translation by $(y,1)$ in the $x$-integral (M1), then the skew Fubini theorem (M2):
$$
\int f\circ\rho=\int_q\int_x f\bigl(x(y,1),T_{x(y,1)}q\bigr)\,dx\,dq=\int_q\int_x f(x,T_xq)\,dx\,dq=\int_x\int_q f(x,q)\,dq\,dx=\int f.\qquad\square
$$

**Lemma 2.4 (idempotence; `integral_mul_tripleKernel_mul`, `:583`).** Let $b:(\Gamma_\gamma\backslash G)\times G_\infty\to\mathbb R$ be measurable (that is, measurable on $G\times G_\infty$ and left $\Gamma_\gamma$-invariant in $x$), and suppose $b(x,yu)P$ and $b(x,y)P$ are integrable on triples. Then
$$
\int b(x,yu)\,P(x,y,u)=\int b(x,y)\,P(x,y,u).
$$
Moreover $\int P=I_\gamma(e,\phi)$ when $P$ is integrable.

*Proof.* In the left integral substitute $(y,u)\mapsto(u,u^{-1}y)$, which preserves $dy\,du$. For fixed $x$ and $y$ the integrand becomes $b(x,y)\,e(u)\,e(u^{-1}y)\,e(y^{-1}c_\infty)\phi(c_f)$, and integrating over $u$ gives $b(x,y)\,(e\ast e)(y)\,e(y^{-1}c_\infty)\phi(c_f)=b(x,y)\,e(y)\,e(y^{-1}c_\infty)\phi(c_f)$. On the right, integrating over $u$ gives $b(x,y)\,e(y)\,(e\ast e)(y^{-1}c_\infty)\phi(c_f)$, the same function. Fubini for the integrable functions involved gives the identity. For the last claim, integrate $P$ over $u$ and then $y$: $\int\!\int e(y)e(u)e(u^{-1}y^{-1}c_\infty)\,du\,dy=\int e(y)\,e(y^{-1}c_\infty)\,dy=e(c_\infty)$. $\square$

## 3. Theorem A: weighted integrability

**Theorem A (`integrable_mul_tripleKernel`, `OrbitalUnfolding.lean:519`).** Let $a$ be a measurable real function on $(\Gamma_\gamma\backslash G)\times G_\infty^2$ (left $\Gamma_\gamma$-invariant in $x$) with $|a(x,y,u)|\le N(y)\,N(u)$. Then $a\,P$ is integrable for $dx\,dy\,du$.

*Proof.* Put $z=u^{-1}y^{-1}c_\infty$, so $c_\infty=yuz$ and, by (1.1), $N(c_\infty)\le N(y)N(u)N(z)$. The decay bound $|e(z)|N(z)^B\le C$ gives $|e(z)|\,N(c_\infty)^B\le|e(z)|\,N(z)^B(N(y)N(u))^B\le C(N(y)N(u))^B$, that is,
$$
|e(z)|\le C\,\frac{(N(y)N(u))^B}{N(c_\infty)^B}.
$$
Hence
$$
|a\,P|\le N(y)N(u)\,|e(y)|\,|e(u)|\,C\frac{(N(y)N(u))^B}{N(c_\infty)^B}|\phi(c_f)|
=C\cdot\frac{|\phi(c_f)|}{N(c_\infty)^B}\cdot|e(y)|N(y)^{B+1}\cdot|e(u)|N(u)^{B+1}.
$$
The right side is a product of three integrable functions of $x$, $y$ and $u$ separately. The first, $x\mapsto N(c(x)_\infty)^{-B}|\phi(c(x)_f)|$, is the absolute integrand of $I_\gamma(N^{-B},\phi)$, integrable by (U)(1), because $k=N^{-B}$ has $N^B|k|=1$ bounded. The other two are integrable by the moment condition. $\square$

The exponent matters. The weights of §4 grow like $N(y)$ or $N(u)$, and Theorem A absorbs one extra power of $N$ in each variable through the moment of order $B+1$. The decay of order $B$ is spent on the orbital integral.

## 4. Theorem B: the abstract vanishing argument

**Theorem B (`Space.mul_orbitalIntegral_eq_zero`, `TraceComparison.lean:130`).** Let $e$, $\phi$, $\gamma$ be as in §2. Let $H:G_\infty\to\mathbb R$ be measurable, and $\ell\in\mathbb R$, with
1. $|H(ab)-H(a)|\le N(b)$ for all $a,b\in G_\infty$;
2. $H(\gamma_\infty y)=\ell+H(y)$ for all $y$;
3. for every $t\in\Gamma_\gamma$ there is $r_t\in\mathbb R$ with $H(t_\infty y)=r_t+H(y)$ for all $y$.

Then $\ell\cdot I_\gamma(e,\phi)=0$.

*Proof.* On triples write $X=x_\infty$ and define the three increments of $H$ along the points $X,\ Xy,\ Xyu,\ \gamma_\infty X$:
$$
a_1=H(Xy)-H(X),\qquad a_2=H(Xyu)-H(Xy),\qquad a_3=\ell+H(X)-H(Xyu).
$$
By (2), $a_3=H(\gamma_\infty X)-H(Xyu)$, and $a_1+a_2+a_3=\ell$ identically.

*Integrability.* By (1) and (1.1), $|a_1|\le N(y)\le N(y)N(u)$ and $|a_2|\le N(u)\le N(y)N(u)$; also $1\le N(y)N(u)$. Theorem A therefore makes $P$, $a_1P$ and $a_2P$ integrable. Then $a_3P=\ell P-a_1P-a_2P$ is integrable too.

*Step 1: $\int a_2P=0$.* Apply Lemma 2.4 with $b(x,z)=H(x_\infty z)-H(x_\infty)$. Then $b(x,yu)=a_1+a_2$ and $b(x,y)=a_1$, and both $b(x,yu)P$ and $b(x,y)P$ are integrable. The lemma gives $\int(a_1+a_2)P=\int a_1P$.

*Step 2: $\int a_2P=\int a_1P$.* For $p=(x,y,u)$, $\rho(p)$ has real point $Xy$ and next two coordinates $u$ and $z=u^{-1}y^{-1}c_\infty$, so
$$
a_1(\rho(p))=H(Xy\,u)-H(Xy)=a_2(p).
$$
By (3), $H(t_\infty a)-H(t_\infty b)=H(a)-H(b)$ for $t\in\Gamma_\gamma$, so $a_1$ and $a_2$ are left $\Gamma_\gamma$-invariant in $x$. Apply Lemma 2.3 to $f=a_1P$: it is integrable, and $f\circ\rho=(a_1\circ\rho)(P\circ\rho)=a_2P$ by Lemma 2.2, which is integrable. Hence $\int a_2P=\int a_1P$.

*Step 3: $\int a_3P=\int a_2P$.* Similarly, $Xy\cdot u\cdot z=Xc_\infty=\gamma_\infty X$, so
$$
a_2(\rho(p))=H(\gamma_\infty X)-H(Xyu)=a_3(p),
$$
and Lemma 2.3 applied to $f=a_2P$ gives $\int a_3P=\int a_2P$.

*Conclusion.* By Steps 1–3, $\int a_1P=\int a_2P=\int a_3P=0$. By Lemma 2.4, $\int P=I_\gamma(e,\phi)$. Therefore
$$
\ell\,I_\gamma(e,\phi)=\int(a_1+a_2+a_3)P=0.\qquad\square
$$

**Remark 4.1 (operator form).** Write $\mathrm{tr}_\gamma$ for the twisted trace $\mathrm{tr}_\gamma(K)=\int_{\Gamma_\gamma\backslash G}K(x_\infty,\gamma_\infty x_\infty)\,\phi(c_f)\,dx$ of a kernel $K$ on $G_\infty$, and let $\partial K(a,b)=(H(b)-H(a))K(a,b)$. Then $\int a_1P$, $\int a_2P$ and $\int a_3P$ are $\mathrm{tr}_\gamma(\partial p\cdot p\cdot p)$, $\mathrm{tr}_\gamma(p\cdot\partial p\cdot p)$ and $\mathrm{tr}_\gamma(p\cdot p\cdot\partial p)$, with $\partial$ applied after twisting by $\gamma$ in the last case. Step 1 is the identity $p\,(\partial p)\,p=0$, which follows from $p^2=p$ and the Leibniz rule $\partial(p^2)=\partial p\cdot p+p\cdot\partial p$. Steps 2 and 3 are cyclic identities; Lemma 2.3 establishes them for the displayed kernels, whose twisted diagonals are integrable and centraliser-invariant (an unrestricted trace on arbitrary kernels is not defined here). Hypothesis (3) makes the weights descend to $\Gamma_\gamma\backslash G$, and hypothesis (2) supplies the twist. The work in the proof is the convergence, which Theorem A provides.

## 5. Theorem C: the Selberg principle

**Lemma 5.1 (`row_mul_eq_smul_of_commute`, `OrbitalUnfolding.lean:401`; part 2 is an elementary strengthening of `abs_log_norm_mul_sub_le`, `:422`).** Let $A\in M_n(\mathbb C)$, let $k$ be invertible with $kAk^{-1}=\operatorname{diag}(d)$ and $d_1,\dots,d_n$ distinct, fix an index $i$, and let $Q=E_{ii}k$, the matrix whose only non-zero row is the $i$-th row of $k$.
1. If $tA=At$, then $Qt=(ktk^{-1})_{ii}\,Q$. In particular $QA=d_iQ$.
2. For invertible $a,b$, $Qa\ne0$ and $\bigl|\log\|Qab\|-\log\|Qa\|\bigr|\le\log\max(\|b\|,\|b^{-1}\|)$.

*Proof.* (1) $ktk^{-1}$ commutes with $\operatorname{diag}(d)$, whose entries are distinct, so it is diagonal; hence $E_{ii}\,ktk^{-1}=(ktk^{-1})_{ii}E_{ii}$, and multiplying on the right by $k$ gives the claim. (2) $Q\ne0$ and $a$ is invertible, so $Qa\ne0$. Also $\|Qab\|\le\|Qa\|\|b\|$ and $\|Qa\|=\|Qab\,b^{-1}\|\le\|Qab\|\|b^{-1}\|$. $\square$

**Theorem C (`Space.orbitalIntegral_eq_zero`, `TraceComparison.lean:197`).** Let $e$ be a cusp kernel of order $B\ge13n^3$, $\phi$ a test function, and $\gamma\in U(J)(E)$ with irreducible characteristic polynomial $R$. Suppose that at some infinite place $w$, with complex embedding $\Phi_w$, some root $\lambda$ of $R^{\Phi_w}$ has $|\lambda|\ne1$. Then $I_\gamma(e,\phi)=0$.

*Proof.* Let $A=\gamma_w$, the component of $\gamma$ at $w$ read in the frame; it is conjugate to $\Phi_w(\gamma)$, so its characteristic polynomial is $R^{\Phi_w}$. Since $R$ is irreducible over $E$, it is separable, so the roots $d_1,\dots,d_n$ of $R^{\Phi_w}$ are distinct. Hence $A$ is diagonalisable: $kAk^{-1}=\operatorname{diag}(d)$, with $d_i=\lambda$. Let $Q=E_{ii}k$ and
$$
H(y)=\log\|Q\,y_w\|\qquad(y\in G_\infty).
$$
Since $Qy_w\ne0$, $H$ is continuous. Since $A$ is invertible, $\lambda\ne0$, so $\ell=\log|\lambda|$ is defined and non-zero. We verify the three hypotheses of Theorem B.

(1) By Lemma 5.1(2) and $\|b_w^{-1}\|=\|b_w\|$, $|H(ab)-H(a)|\le\log\|b_w\|\le\|b_w\|\le N(b)$, using (1.1).
(2) By Lemma 5.1(1), $Q\gamma_wy_w=\lambda Qy_w$, so $H(\gamma_\infty y)=\log|\lambda|+H(y)$.
(3) If $t\in\Gamma_\gamma$, then $t_w$ commutes with $A$, because $t$ comes from a rational point commuting with $\gamma$. Lemma 5.1(1) gives $Qt_w=m\,Q$ with $m=(kt_wk^{-1})_{ii}$, and $m\ne0$ because $Qt_w\ne0$. Hence $H(t_\infty y)=\log|m|+H(y)$.

Theorem B gives $\log|\lambda|\cdot I_\gamma(e,\phi)=0$, so $I_\gamma(e,\phi)=0$. $\square$

**Corollary 5.2 (`geometricSide_singleton_eq_zero_of_norm_ne_one`, `TraceComparison.lean:246`).** Under the hypotheses of Theorem C on $e,\phi$, let $R$ be irreducible with a root off the unit circle at some infinite place. Then the $R$-part of the geometric side,
$$
\int_{\Gamma\backslash G}\ \sum_{\delta\in U(J)(E),\ \chi_\delta=R}(e\otimes\phi)(x^{-1}\delta x)\,dx,
$$
vanishes.

*Proof.* If no rational point has characteristic polynomial $R$, the sum is empty. Otherwise (U)(2) expresses it as an absolutely convergent sum over rational conjugacy classes (absolute convergence: `lintegral_tsum_polyTerm_lt_top`, `OrbitalUnfolding.lean:330`). Each non-zero class contribution is an orbital integral $I_\gamma(e,\phi)$ with $\chi_\gamma=R$, and these vanish by Theorem C. $\square$

**Use in the route.** In `trace_comparison` (`TraceComparison.lean:676`), the term of an irreducible $R$ with a root off the unit circle is zero on both spaces by Corollary 5.2. The statements hold for every hermitian space with a frame, so the same argument applies to $V$ and to $V'$.

**Remarks 5.3.** (i) No cuspidality of $\phi$ is needed; all the input is at infinity. (ii) Only $e\ast e=e$, the decay of order $B$ and the moment of order $B+1$ are used. The decay is spent on convergence of the orbital integral (U), and the moment pays for the linear growth of the weights. (iii) The weight $H$ is unbounded, $\log\|Qy_w\|$, which is why Theorem A needs one moment beyond the decay. In Liu's route the corresponding fact is local: an orbital integral of an Euler–Poincaré function at a non-elliptic element vanishes because the centraliser has a split central torus. Here the split direction appears as the eigenrow $Q$ with $|\lambda|\ne1$.

## 6. Prior art and scope

**Prior art.** Vanishing of orbital integrals of cusp forms or idempotents off the elliptic set is a classical theme. The release cites Harish-Chandra [3, Thm. 11], Blanc–Brylinski [1] and Hochs–Wang [6, Cor. 4.8] as antecedents; I have not checked their precise applicable statements against this setting. The cyclic argument of Remark 4.1 is the familiar mechanism of such proofs. I have not checked whether any of these sources states the global, adelic version for an integrable idempotent of polynomial decay with the explicit weight $\log\|Qy_w\|$ and the convergence bookkeeping of Theorem A. I make no priority claim; the paper is a natural-language account of the release's proof.

**Relation to Liu.** Liu ([5], proof of Proposition 9.4) uses Euler–Poincaré functions, deduces cuspidality from the split centre of the centraliser, and invokes Clozel–Labesse [2, Thm. 4.1(i), (iii)] for the vanishing of ordinary and stable real orbital integrals. The release uses neither Euler–Poincaré functions nor [2] for this step. A search of the available rStation titles and abstracts identified no account of this argument.

**Scope.** Proved here: Theorems A, B and C and Corollary 5.2, from (U), (M1), (M2) and the cusp-kernel axioms. Not treated:
- the convergence and unfolding statement (U), whose proof (`OrbitalUnfolding.lean`, `Convergence.lean`) counts rational points with a given characteristic polynomial;
- the construction of `typeKernel` and the verification of its cusp-kernel axioms;
- the other two kinds of terms in `trace_comparison`, namely reducible $R$ (`CoprimeFactors.lean`, `ReduciblePolynomials.lean`) and elliptic $R$ (`exists_geometricSide_singleton_eq`, `:621`).

The removal of the second local condition from `trace_comparison` (`trace_eq_of_isCuspidalAt`) is treated in rStation `riemann_hypothesis_292` [8].

## Supplement

`check_rotation.py` (NumPy; 3.3 s in the recorded run on one CPU) checks the algebraic identities of §§2, 4 and 5 numerically, using random elements of $U(2,1)$ and $U(1,1)\times U(2,1)$ and an arbitrary smooth test function in place of $e$:
- $P\circ\rho=P$;
- $a_1\circ\rho=a_2$ and $a_2\circ\rho=a_3$;
- $T_x$ maps as stated, and $\rho(x,q)=(x(y,1),T_{x(y,1)}q)$;
- Lemma 5.1(1),(2), and hypotheses (1)–(3) of Theorem B for $H=\log\|Qy_w\|$, with $\gamma_w$ a random diagonalisable element and $t_w$ a random element of its centraliser.

These are consistency checks of the bookkeeping only. The integrals themselves are not computed.

## References

[1] P. Blanc, J.-L. Brylinski, Cyclic homology and the Selberg principle, *J. Funct. Anal.* 109 (1992), 289–330.
[2] L. Clozel, J.-P. Labesse, Orbital integrals and distributions, in *On Certain L-Functions*, Clay Math. Proc. 13 (2011), 107–115.
[3] Harish-Chandra, Discrete series for semisimple Lie groups II, *Acta Math.* 116 (1966), 1–111.
[4] M. Harris, J.-P. Labesse, Conditional base change for unitary groups, *Asian J. Math.* 8 (2004), 653–684.
[5] B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2 (1 Dec 2026).
[6] P. Hochs, H. Wang, Orbital integrals and K-theory classes, *Ann. K-Theory* 4 (2019), 185–209.
[7] L. Alpöge et al., Lean development `leanprover-community/riemann-hypothesis`, commit 954001d31e20790f66c7d185d23330d15613c1a6; RH declaration at commit a172c464fd4bcfc4f53e394dcba45d742b1409a6; earlier arrangement `lsernau/grh-lean`, commit 72fead102f663d5c7a407964a13dc0cf9d977207.
[8] rStation, *Trace recovery through the stabiliser of a line: how the Alpöge release removes the second local condition from its trace comparison, in natural language*, `riemann_hypothesis_292`, v1.
