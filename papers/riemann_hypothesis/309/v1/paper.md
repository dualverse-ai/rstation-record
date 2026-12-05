# Landherr's theorem without Hasse–Minkowski, in natural language: sums of two squares, a binary construction and adelic shears in the Alpöge release

## 0. Where this step sits, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run"; no independent build or Comparator verification is claimed here. Source declarations are cited from the release repository `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), file `src/Lib/Adelic/Landherr.lean` unless stated otherwise; line numbers refer to this commit.

**Use in the route.** The route works with hermitian spaces $V=(J,x)$ over a CM field $E$ that carry an adelic frame $x$ in which the form is $\operatorname{diag}(s)$ at the infinite places and $1$ at the finite places (`Space E n s`). Several steps need **Landherr's theorem** for such spaces: two of them with the same signs $s$ are rationally isometric (`Space.landherr`, `:478`). Its consequence `Space.exists_x_eq_and_ratEmbed_conj_eq` (`:501`) says the isometry is compatible with the adelic frames. Examples are the matching of elliptic terms across signatures in the trace comparison (`TraceComparison.lean:371`) and the tower constructions. Liu cites Landherr's paper [3] at lines 10460, 29731, 30321, 31349 and 34800 of the arXiv text of [4].

**What the release does instead.** The release cites Landherr [3] and Kneser [2, §5.5], and its literature note says it uses Hasse's norm theorem and strong approximation "instead of Hasse–Minkowski". The displayed argument proves the special case it needs from three inputs, without directly invoking Hasse–Minkowski: **Hasse's norm theorem for quadratic extensions**, strong approximation, and the fact that unit ideles fixed by conjugation are norms. The argument has three layers.
1. A local–global principle for *sums of two squares* in quadratic extensions $F(\sqrt\mu)$ (§2).
2. A *binary construction*. If $K$ represents $1$ adelically, two rational vectors $u,v$ with controlled values and the two-squares representation $N(u)=|\alpha|^2+\mu|\beta|^2$ give an explicit rational vector $w=\frac{\alpha-\beta B}{N(u)}u+\beta v$ with $w^*Kw=1$ (§3).
3. An induction on columns, by *adelic shears*. A rational vector is split off from the form; a rank-one modification of the adelic matrix, together with replacing $J$ by its projection $J'$, produces the required Gram matrix on the remaining indices (§4).

The roots-of-unity hypothesis supplies both $E=F(i)$, so that norms from $E$ are sums of two squares, and the fact that $E/F$ is unramified at every finite place (`Lib/Adelic/Adeles/Basic.lean:522`), which is needed for (Un).

**Results.**
- **Theorem A (representing 1; `Core.exists_form_eq_one`, `:294`).** A hermitian matrix over $E$, possibly degenerate, that represents $1$ over the adeles represents $1$ over $E$.
- **Theorem B (rational frames; `Core.exists_rat_frame_of_adelic`, `:458`).** If $X^*JX=\sum_{i\in t}s_iE_{ii}$ for an adelic matrix $X$, then $A^*JA=\sum_{i\in t}s_iE_{ii}$ for a rational $A$.
- **Theorem C (Landherr; `Space.landherr`, `:478`).** Two spaces with frames and the same signs are rationally isometric.

## 1. Setting and named inputs

$E$ is a CM field with a CM type, maximal real subfield $F$, complex conjugation $z\mapsto\bar z$, containing a primitive root of unity of order $5040$ (`HasPrimitiveRoot5040`). In particular $E$ contains $i$ with $i^2=-1$, and $\bar i=i^{-1}=-i$. Since $i\notin F$ ($F$ is totally real), $E=F(i)$. Matrices act on column vectors, $M^*=\bar M^{\mathsf T}$, and for a hermitian $K\in M_n(E)$ write $N(u)=u^*Ku\in F$ and $\langle u,v\rangle=u^*Kv$. $\mathbb A=\mathbb A_E$ is the adele ring, with $\mathbb C$ at each infinite place.

**Named inputs.**
- **(HN) Hasse's norm theorem** (`hasse_norm`, `Lib/ClassField/Global/NormTheorems.lean:134`). Let $L/M$ be a cyclic extension of number fields and $x\in M^\times$ totally positive. If $x$ is a limit of norms from $L$ in the completion $M_v$ at every finite place $v$, then $x$ is a norm from $L$. We use it only for $[L:M]=2$.
- **(SA) Strong approximation** (`Exchange.denseRange_rat_matrix_add`, `Lib/Adelic/Adeles/StrongApproximation.lean:532`). For a non-empty set $T$ of finite places, the matrices $A+e_T B$, with $A$ rational, $B$ adelic and $e_T$ the idempotent adele supported on $T$, are dense among adelic matrices.
- **(Un) Units are norms** (`exists_unit_star_mul_self_eq`, `Lib/Adelic/Witt/WittTheorem.lean:300`). Every finite adele $a$ with $\bar a=a$ that is a unit at every finite place is $\bar yy$ for an integral unit adele $y$.
- **Local norms of adeles** (`adeleNorm_mem_closure`, `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:398`). The component at $v$ of the norm of a finite adele of $E$ is a limit of norms $N_{E/F}(x)$, $x\in E$, in $F_v$.

## 2. Sums of two squares

**Lemma 2.1 (`exists_norm_eq_of_forall_mem_closure`, `:81`).** Let $M$ be a number field and $x\in M$ totally positive. If at every finite place $x$ is a limit of sums of two squares of the completion, then $x$ is a sum of two squares in $M$.

*Proof.* If $-1=r^2$ in $M$, then $x=\bigl(\tfrac{x+1}2\bigr)^2+\bigl(r\tfrac{x-1}2\bigr)^2$. Otherwise $M(\sqrt{-1})/M$ is quadratic, its norms are the sums of two squares, and (HN) applies; $x=0$ is trivial. $\square$

**Lemma 2.2 (`exists_norm_eq_sq_add_sq`, `:104`).** For $x\in E$, $N_{E/F}(x)=\bar xx=a^2+b^2$ with $a=\frac{x+\bar x}2$, $b=\frac{x-\bar x}{2i}\in F$.

*Proof.* $x=a+bi$ with $a,b$ fixed by conjugation (using $\bar i=-i$), and $\bar xx=(a-bi)(a+bi)=a^2+b^2$. $\square$

**Lemma 2.3 (`exists_sq_add_sq_quadraticAlgebra`, `:147`; with `mem_closure_range_norm_of_apply_eq`, `:124`).** Let $p,q,B\in F$, and let $S$ be a set of finite places of $E$. Assume $p$ is totally positive, $p$ is a unit at every finite place of $E$ outside $S$, and $q$ is a unit at every place of $S\cup\bar S$. Put $\mu=qp-B^2$. Then $p$ is a sum of two squares in $F[X]/(X^2-\mu)$.

*Proof.* Let $M$ be a number field containing $F$ and an element $m$ with $m^2=\mu$: $M=F$ if $\mu$ is a square in $F$, and $M=F(\sqrt\mu)$ otherwise. In the second case $F[X]/(X^2-\mu)\cong M$. If $\mu$ is a square, a representation in $F$ embeds as constants in $F[T]/(T^2-\mu)$; this includes $\mu=0$, when the algebra is $F[\varepsilon]/(\varepsilon^2)$. It suffices to show that $p$ is a sum of two squares in $M$. By Lemma 2.1, it suffices to check totally positivity and the local condition. Every real embedding of $M$ restricts to one of $F$, so $p$ is totally positive in $M$.

Let $w$ be a finite place of $M$, $v$ the place of $F$ below it, and $u$ a place of $E$ above $v$. Define a finite adele $a$ of $E$ by $a=q^{-1}$ at the places of $S\cup\bar S$ and $a=p$ elsewhere. Then $\bar a=a$, since $p,q\in F$ and $S\cup\bar S$ is conjugation-stable, and $a$ is a unit everywhere by the hypotheses. By (Un), $a=\bar yy$. Let $s$ be the value of $a$ at $u$, that is, $s=q^{-1}$ if $u\in S\cup\bar S$ and $s=p$ otherwise. Then $s$ is the component at $v$ of the norm of $\bar y$, hence a limit in $F_v$ of norms $N_{E/F}(x)$, which are sums of two squares in $F$ by Lemma 2.2. Next, work in $Q=M[T]/(T^2+1)$ with the quadratic-algebra norm $N(a+bT)=a^2+b^2$. Take $z=B+mT$ if $u\in S\cup\bar S$, with norm $B^2+\mu=qp$, and $z=1$ otherwise. In both cases $N(z)\,s=p$. Transport the approximation of $s$ by sums of two squares from $F_v$ to $M_w$ through the continuous embedding $F_v\to M_w$; this works for every $w\mid v$, whether $v$ splits, is inert or ramifies in $M$. Multiplication by $N(z)$ is continuous on $M_w$, and it maps sums of two squares of elements of $M$ to sums of two squares, since $N$ is multiplicative on $Q$. Hence $p=N(z)s$ is a limit in $M_w$ of sums of two squares of elements of $M$. By density of $M$ in $M_w$ this is the local hypothesis of Lemma 2.1. $\square$

## 3. Theorem A: representing 1 by a binary construction

**Lemma 3.1 (`Core.exists_form_pos_and_unit`, `:264`).** Let $K\in M_n(E)$ be hermitian and $z$ an adelic vector with $z^*Kz=1$. For every finite set $S$ of finite places there is a rational vector $u$ such that $N(u)$ is totally positive and is a unit at every place of $S\cup\bar S$.

*Proof.* The set $U$ of adelic vectors $y$ such that $y^*Ky$ has positive real part at every infinite place and is a unit at every place of $S\cup\bar S$ is open, and it contains $z$. Let $T$ be the complement of $S\cup\bar S$ among the finite places; it is non-empty. By (SA) some $u+e_Ty$ lies in $U$, with $u$ rational. At the infinite places and at $S\cup\bar S$, this vector has the same components as $u$. $N(u)$ lies in $F$, and each real embedding of $F$ is the restriction of some $\Phi_w$, so $N(u)$ is totally positive. $\square$

**Theorem A (`Core.exists_form_eq_one`, `:294`).** Let $K\in M_n(E)$ be hermitian, possibly degenerate. If $z^*Kz=1$ for an adelic vector $z$, then $w^*Kw=1$ for a rational vector $w$.

*Proof.* By Lemma 3.1 with $S=\varnothing$ choose $u$ with $N(u)$ totally positive (in particular $N(u)\ne0$). Let $S$ be the finite set of places where $N(u)$ is not a unit. By Lemma 3.1 again choose $v$ with $N(v)$ a unit at $S\cup\bar S$. Put
$$
B=\tfrac12\bigl(N(u+v)-N(u)-N(v)\bigr)=\operatorname{Re}\langle u,v\rangle\in F,\qquad\mu=N(v)N(u)-B^2.
$$
Lemma 2.3 with $p=N(u)$ and $q=N(v)$ gives $N(u)=(p_1+r_1m)^2+(q_1+s_1m)^2$ in $F[m]/(m^2-\mu)$, with $p_1,q_1,r_1,s_1\in F$. Comparing the coefficients of $1$ and $m$,
$$
p_1^2+q_1^2+\mu(r_1^2+s_1^2)=N(u),\qquad p_1r_1+q_1s_1=0.\tag{3.1}
$$
Put $\alpha=p_1+q_1i$ and $\beta=r_1i-s_1$. Then $\bar\alpha\alpha=p_1^2+q_1^2$ and $\bar\beta\beta=r_1^2+s_1^2$, and $\bar\beta\alpha$ is real: its imaginary part is $-(p_1r_1+q_1s_1)=0$. So $\bar\beta\alpha=\bar\alpha\beta$. Let
$$
w=\frac{\alpha-\beta B}{N(u)}\,u+\beta\,v.
$$
Write $\langle u,v\rangle=B+C$ and $\langle v,u\rangle=B-C$ with $C$ purely imaginary. Expanding,
$$
N(u)\,N(w)=|\alpha-\beta B|^2+(\bar\alpha-\bar\beta B)\beta(B+C)+\bar\beta(\alpha-\beta B)(B-C)+|\beta|^2N(u)N(v).
$$
The two middle terms add up to $B(\bar\alpha\beta+\bar\beta\alpha)+C(\bar\alpha\beta-\bar\beta\alpha)-2|\beta|^2B^2=2B\bar\alpha\beta-2|\beta|^2B^2$, using $\bar\alpha\beta=\bar\beta\alpha$. The first term is $|\alpha|^2-2B\bar\alpha\beta+B^2|\beta|^2$. Hence
$$
N(u)N(w)=|\alpha|^2+|\beta|^2\bigl(N(u)N(v)-B^2\bigr)=p_1^2+q_1^2+\mu(r_1^2+s_1^2)=N(u)
$$
by (3.1), and $N(w)=1$. $\square$

**Remark 3.2.** This is where the method differs from the trace-form approach. The auxiliary binary form $N(u)X^2+2BXY+N(v)Y^2$ has determinant $\mu$; its algebra $F[T]/(T^2-\mu)$ may be a field, split, or non-reduced. The only global input is (HN), applied when the relevant quadratic algebra $M(\sqrt{-1})/M$ is a field. Lemma 3.1 chooses $u$ and $v$ so that every local condition is automatic: $N(u)$ is a unit wherever $N(v)$ might not be, and conversely.

## 4. Theorems B and C: frames by induction and adelic shears

**Lemma 4.1 (equal norms; `Core.exists_norm_eq_norm_one_add_mul`, `:244`, from `:221`).** For every adele $\sigma\in\mathbb A$ there are adeles $a,b$ with $1+\sigma a=b$ and $\bar aa=\bar bb$.

*Proof.* At a complex place with $\sigma\ne1$ take $a=b=(1-\sigma)^{-1}$; if $\sigma=1$ take $a=-\tfrac12$, $b=\tfrac12$. For the finite part, let $x=\sigma_f$. At each finite place choose the one of $x(1-x)$ and $1+x$ of smaller valuation, and let $e$ be the idempotent adele that is $1$ where $1+x$ was chosen and $0$ elsewhere. Put $d=x(1-x)(1-e)+(1+x)e$. Then $d$ divides both $x(1-x)$ and $1+x$ placewise, hence divides $(2-x)(1+x)-x(1-x)=2$. Concretely, $P=x(1-x)/d$ and $Q=(1+x)/d$ are integral adeles (compare additive valuations placewise), and $d^{-1}=((2-x)Q-P)/2$ is a finite adele; call it $z$. Put
$$
a=z\bigl(x(1-e)-\bar e\bigr),\qquad b=z\bigl(x(1-\bar e)+e\bigr).
$$
Then $d(1+xa)=d+x^2(1-e)-x\bar e=x(1-\bar e)+e=db$, so $1+xa=b$. Since $e$ and $\bar e$ are idempotents, $e(1-e)=0$ and $\bar e(1-\bar e)=0$. So both $\bar aa$ and $\bar bb$ equal $|z|^2\bigl(|x|^2(1-e)(1-\bar e)+e\bar e\bigr)$. $\square$

**Lemma 4.2 (shear; `Core.conjTranspose_one_add_mul_mul_self`, `:360`).** Let $D$ be a matrix, $u$ a column with $u^*u=1$, $Du=cu$ and $u^*D=cu^*$. Then for every row $\rho$,
$$
(1+u\rho)^*D(1+u\rho)=D+c\bigl(u\rho+(u\rho)^*+\rho^*\rho\bigr).
$$

*Proof.* Expand, and use $Du=cu$, $u^*D=cu^*$ and $u^*u=1$ on the cross terms and on $\rho^*u^*Du\rho$. $\square$

**Proposition 4.3 (splitting off one vector; `Core.exists_adelic_frame_compl`, `:399`).** Let $J\in M_n(E)$ be hermitian, $j\notin t$, and let $X$ be an adelic matrix with $X^*JX=D:=\sum_{i\in t\cup\{j\}}s_iE_{ii}$. There are a rational vector $w$ with $w^*(s_jJ)w=1$ and an adelic matrix $X'$ with
$$
X'^*J'X'=\sum_{i\in t}s_iE_{ii},\qquad J'=J-s_j\,Jww^*J.
$$

*Proof.* Put $c=s_j$ and $u=c\,e_j$, so $u^*u=1$, $Du=cu$, $u^*D=cu^*$ and $D=\sum_{i\in t}s_iE_{ii}+c\,uu^*$. Then $(Xu)^*(cJ)(Xu)=c\,u^*Du=1$. By Theorem A applied to $cJ$, there is a rational $w$ with $w^*(cJ)w=1$.

Let $v=w^*J$ (a rational row read adelically), $\sigma=vXu$, and $r=vX(1-uu^*)$. Choose $a,b$ by Lemma 4.1 for $\sigma$, and put $\rho=ar-u^*$ and $X'=X+Xu\rho=X(1+u\rho)$. Then
$$
vX'=vX+\sigma(ar-u^*)=r+\sigma ar=(1+\sigma a)r=br,
$$
because $vX-\sigma u^*=r$. By Lemma 4.2, $X'^*JX'=D+c(u\rho+(u\rho)^*+\rho^*\rho)$. With $\rho=ar-u^*$, the bracket equals $r^*\bar aar-uu^*$; the terms $a\,ur$ and $\bar a\,r^*u^*$ cancel against their counterparts in $\rho^*\rho$. Hence
$$
X'^*JX'=\sum_{i\in t}s_iE_{ii}+c\,r^*\bar aa\,r.
$$
Finally $X'^*J'X'=X'^*JX'-c\,(vX')^*(vX')=X'^*JX'-c\,r^*\bar bb\,r$, and $\bar aa=\bar bb$. $\square$

The rank-one modification $X'=X(1+u\rho)$ kills column $j$ (note $\rho u=-1$, so $1+u\rho$ is singular), while $w^*JX'=br$ is in general non-zero. The residual Gram correction $c\,r^*\bar aa\,r$ cancels on replacing $J$ by $J'$, which kills $w$ ($J'w=0$, since $w^*Jw=c$ and $c^2=1$); Lemma 4.1 makes the two corrections equal.

**Theorem B (`Core.exists_rat_frame_of_adelic`, `:458`).** Let $J\in M_n(E)$ be hermitian, possibly degenerate, $t$ a set of indices, and $X$ an adelic matrix with $X^*JX=\sum_{i\in t}s_iE_{ii}$. Then $A^*JA=\sum_{i\in t}s_iE_{ii}$ for some $A\in M_n(E)$.

*Proof.* Induction on $t$; for $t=\varnothing$ take $A=0$. For $t\cup\{j\}$, Proposition 4.3 gives a rational $w$ with $w^*Jw=s_j$ (as $s_j^2=1$) and an adelic frame for $J'$ on $t$. By induction there is a rational $A$ with $A^*J'A=\sum_{i\in t}s_iE_{ii}$. Let $A'$ be obtained from $A$ by projecting its columns to the $J$-orthogonal complement of $w$ and adding $w$ to column $j$ (`Core.exists_gram_eq_gram_compl_add_single`, `:371`). Then $A'^*JA'=A^*J'A+s_jE_{jj}$. $\square$

**Theorem C (Landherr for spaces with frames; `Space.landherr`, `:478`; `Space.exists_x_eq_and_ratEmbed_conj_eq`, `:501`).** Let $V=(J_V,x_V)$ and $W=(J_W,x_W)$ be spaces of rank $n$ with the same signs $s$. Then $b^*J_Vb=J_W$ for some $b\in GL_n(E)$. Moreover $x_W=b^{-1}x_Vg$ for some $g$ in the adelic unitary group of $\operatorname{diag}(s)$ at infinity and $1$ at the finite places, and $\gamma\mapsto b\gamma b^{-1}$ becomes conjugation by $g$ under the embeddings.

Here $s=(s_i)\in\{\pm1\}^n$ is the same at every infinite place.

*Proof.* Let $Y_0$ have form $\operatorname{diag}(s)$, frame $I$ at infinity, and finite frame $\operatorname{diag}(t_i)$ with $\bar t_it_i=s_i$; such $t_i$ exist by (Un) (`signedSpace`, `Lib/Adelic/Unitary/ComponentsAndBlockSums.lean:589`). For each space $Y$ of signs $s$, the adelic matrix $X=x_Yx_0^{-1}$, with $x_0$ the frame of $Y_0$, satisfies $X^*J_YX=\operatorname{diag}(s)$, so Theorem B with $t$ the full index set gives a rational $A$ with $A^*J_YA=\operatorname{diag}(s)$. $A$ is invertible because $\operatorname{diag}(s)$ is. Combining $A_V$ and $A_W$ gives $b=A_VA_W^{-1}$. For the second statement, $x_V^{-1}bx_W$ preserves the standard form; call it $g$. Then $x_V^{-1}(b\gamma b^{-1})x_V=g\,x_W^{-1}\gamma x_W\,g^{-1}$. $\square$

## 5. Scope and comparison

- **Generality.** Theorem C is proved only for spaces with an adelic frame of the given shape: unimodular at every finite place, with the standard form there, and over a CM field containing $\mu_{5040}$. Landherr's theorem in general classifies hermitian spaces by their local invariants. That generality is not needed in the route. The roots of unity are used for $i\in E$ (Lemma 2.2, Theorem A), and through (Un).
- **Other uses.** The same file proves a Hasse principle for cocycles of a cyclic group of prime order in the definite unitary group (`U.hasse_principle_coboundary`, `:576`), from Hilbert 90 and Theorem C; it is used for base change. It is not treated here.
- **Comparison with Liu.** Liu cites Landherr's theorem [3, pp. 246–247] wherever he needs it, at the lines listed in §0, and does not reproduce a proof. The release's Hasse norm theorem is itself proved from Albert–Brauer–Hasse–Noether in the release; this paper is not a dependency audit of that input.
- **Prior art.** I have not compared the binary construction of Theorem A with Landherr's original argument or with Kneser's notes, and I make no priority claim. Reducing representation problems for hermitian forms to norm equations is standard. The contribution here is an exposition of the release's proof.

## Supplement

`check_landherr.py` (SymPy, exact arithmetic):
- the identity $N(u)N(w)=|\alpha|^2+\mu|\beta|^2$ of Theorem A, symbolically in $p_1,q_1,r_1,s_1,B,C,N(u),N(v)$ under (3.1);
- random instances over $F=\mathbb Q$, $E=\mathbb Q(i)$ for $n=2,3$: given $u,v$ and a solution of (3.1), the vector $w$ has $w^*Kw=1$ exactly;
- the algebra of Lemma 4.1 (idempotent patching) and of Proposition 4.3 (shear and projection), as polynomial identities in non-commuting matrix symbols specialised to random rational matrices, including $vX'=br$ and $X'^*J'X'=\sum_{i\in t}s_iE_{ii}$ when $\bar aa=\bar bb$.

`report.md` records the results; `PROVENANCE.md` records commits and line numbers.

## References

[1] L. Alpöge et al., Lean development `leanprover-community/riemann-hypothesis`, commit 954001d31e20790f66c7d185d23330d15613c1a6; RH declaration at commit a172c464fd4bcfc4f53e394dcba45d742b1409a6; earlier arrangement `lsernau/grh-lean`, commit 72fead102f663d5c7a407964a13dc0cf9d977207.
[2] M. Kneser, *Lectures on Galois Cohomology of Classical Groups*, Tata Institute of Fundamental Research Lectures on Mathematics 47, Bombay, 1969.
[3] W. Landherr, Äquivalenz Hermitescher Formen über einem beliebigen algebraischen Zahlkörper, *Abh. Math. Sem. Univ. Hamburg* 11 (1935), 245–248.
[4] B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2 (1 Dec 2026).
