# Hodge classes on products of K3 surfaces with cyclic degree-thirteen elliptic pencils

Let $S$ be a smooth projective complex K3 surface with a genus-one fibration for which $j:\mathbf P^1\to\mathbf P^1$ is a Galois cover of degree thirteen. The pencils in this definition may have arbitrary fibre index. Write $T(S)$ for the orthogonal complement of the rational Néron–Severi space in $H^2(S,\mathbf Q)$. For a second projective K3 surface $B$, assume $T(B)$ is one-dimensional over its Hodge endomorphism field $K$, an abelian CM extension of $\mathbf Q$. Denote complex conjugation in its Galois group by $c$.

**Theorem 1.** Suppose that for $p=53$ or $131$, the field $K$ is unramified at $p$ and $c\in\langle\operatorname{Frob}_p\rangle$. For every $n\ge0$ the rational Hodge conjecture holds for $S\times B^n$ in every codimension. Its rational Hodge classes are sums of exterior products of point, divisor and fundamental classes on $S$ with algebraic classes on $B^n$.

For a single copy of $B$ the same conclusion holds if $K$ is unramified at one of these primes and its Frobenius there has order greater than two. For example, let
$$
 K_4=\mathbf Q(\zeta_{91})^{\langle-3\rangle},\qquad
 K_5=\mathbf Q(\zeta_{91})^{\langle-4\rangle}.
$$
The all-powers assertion applies to $K_4$, and the single-copy assertion applies to both fields. It also applies to all powers for any imaginary quadratic field in which either indicated prime is inert. Such rank-one CM period types are realized by projective K3 surfaces [1].

The arithmetic input is a height calculation on the entire parameter line of Jacobians, including the fibres at its two ends. There are exactly 26 geometric height-two parameters in characteristic 53 and 65 in characteristic 131. Every other parameter is ordinary. Ito's theorem on good reduction of CM K3 surfaces then excludes all the CM subfields that could supply a mixed tensor under the first hypothesis [2]. The quantifier on $S$ includes its Picard-jumping members. The number of factors of $S$ in the mixed product is one.

## 1. The Jacobians of the pencils

The relatively minimal Jacobian $J$ of the pencil on $S$ is a K3. If $D$ has positive fibre degree $d$, the generic-fibre map $x\mapsto\mathcal O(dx-D)$ defines a rational map $S\dashrightarrow J$ of degree $d^2$. Resolving the map and applying the projection formula gives a Hodge embedding $T(J)\hookrightarrow T(S)$ which scales the pairing by $d^2$. Indeed the pullback is orthogonal to the exceptional divisors. The image contains the two-form, and $T(S)$ is simple, since a polarized complement to a substructure containing the period line would consist of rational $(1,1)$-classes. Thus dividing pullback by $d$ gives a rational Hodge isometry [3].

The cyclic cover of degree thirteen has two branch values. If it were unramified above $0$, the thirteen simple zeros of $j$ would each cost at least two in the minimal discriminant. At a simple zero of $j-1728$ the cost is at least three. Both conclusions follow from the Kodaira table in characteristic zero [4]. The discriminant degree of an elliptic K3 with section is $24$. Thus $0,1728$ are the two branch values. Taking their inverse images to $0,\infty$ and a pole to $1$ gives
$$
 j(t)=1728\,\frac{t^{13}}{t^{13}-1}.
$$
Every Jacobian with this $j$-function is a quadratic twist over $\mathbf C(t)$ of $y^2=x^3-3t^5x+2t$, because the generic elliptic curve has automorphism group $\{\pm1\}$ fixing zero. For this equation the fibres at $0,\infty$ have types $II,III^*$, and the thirteen poles have type $I_1$. Quadratic twisting at a place of odd valuation interchanges $II,IV^*$ at zero, $III,III^*$ at infinity, $I_1,I_1^*$ at a pole, and $I_0,I_0^*$ at any other place. The smaller discriminant orders sum to $2+3+13=18$, and each larger choice adds six. A K3 twist therefore has exactly one of the larger choices. Placing it at $s$ gives, for finite $s$,
$$
 J_s:\quad y^2=x^3-3t^5(t-s)^2x+2t(t-s)^3. \tag{1}
$$
For $s=\infty$ take the initial model. The twist at finite $s$ toggles $s$ and infinity. Equal local parities everywhere give equal square classes since the ground field is algebraically closed and $\operatorname{Pic}^0(\mathbf P^1)=0$. This establishes exhaustiveness, including $s=0$ and $s^{13}=1$. The classification of elliptic fibrations by monodromy in [5] provides broader context for this fixed $j$-map.

## 2. Integral models and the height calculation

At either prime use (1) for an integral parameter. For $v(s)<0$, put $u=1/s$ and use $a=-3t^5(1-ut)^2,\ b=2t(1-ut)^3$ in $y^2=x^3+ax+b$. This amounts to a constant quadratic twist removed after adjoining $\sqrt{-s}$. In either chart use the fundamental line bundle $\mathcal O(2)$. On the finite chart the discriminant is $1728t^2(t-s)^6(t^{13}-1)$. On the reciprocal chart the factor $(t-s)^6$ becomes $(1-ut)^6$.

Over the geometric residue field, for a finite nonzero parameter the types at $0,\infty$ are $II,III$. The type at $s$ is $I_0^*$, or $I_1^*$ when $s^{13}=1$. The other poles are nodal. At $s=0$ the types at $0,\infty$ are $IV^*,III$, and at $u=0$ they are $II,III^*$. For example, at the two endpoint collisions the orders of $(a,b,\Delta)$ are $(7,4,8)$ and $(3,11,9)$, using $r^8a(1/r),r^{12}b(1/r)$ at infinity. These minimal models give a flat proper family over the valuation ring, with normal fibres having only rational double points. The relative singular locus is finite over the trait by properness and finite fibres. Artin's simultaneous resolution theorem after finite extension gives a smooth proper algebraic space with the minimal resolutions as geometric fibres [6,7]. This is the good reduction used by Ito. It permits changes of singularity type between the two fibres.

If $J_s$ has CM over $\mathbf C$, it has a model over a number field [2]. Its fibre class descends to $\overline{\mathbf Q}$, since the Picard scheme of a K3 has discrete geometric points and its Picard group over algebraically closed fields is unchanged on extension. The pencil and its $j$-map then descend. The two distinguished ramification points and a pole normalize a base coordinate over $\overline{\mathbf Q}$. The unique location of the larger discriminant order in §1 recovers $s$ up to a thirteenth root of unity. In particular $s$ is algebraic. We may apply the integral calculation at a place over either prime after extending the number field.

For the height computation, let $X=s^{13}$ and let $p$ be $53$ or $131$. Both primes are $1\bmod 26$. For $d=p,p^2$ put $m=(d-1)/2$. Define
$$
 B_d=[x^{2m}t^{2m}](x^3-3t^5(t-s)^2x+2t(t-s)^3)^m .
$$
These are polynomials in $X$. For $i$ copies of $x^3$, the other two summands must occur $b=2m-3i,\ k=2i-m$ times. The exponent selected from $(t-s)^m$ is $v=13i-7m$, giving the formula
$$
 B_d=\sum_{\lceil7m/13\rceil\le i\le\lfloor8m/13\rfloor}
 \frac{m!}{i!\,b!\,k!}\binom{m}{v}(-3)^b2^k(-s)^{m-v}. \tag{2}
$$
The first height coefficient is $B_p\bmod p$. At its zeros the second coefficient is $B_{p^2}/p\bmod p$, evaluated on an unramified lift of the parameter.

Here is a justification that uses the formal group of the resolved surface. Homogenize (1) as $F=x^3+a_{\mathrm h}x+b_{\mathrm h}-y^2=0$ in $\mathbf P(1,1,4,6)$ with base variables $w,v_0$ and $t=v_0/w$. Its degree is twelve, the sum of the weights. This hypersurface contracts the zero section. The extra point at $w=v_0=0$ has a smooth covering chart with stabilizer $\mu_2$ acting by negation on the two base coordinates, hence is an $A_1$ point. All singularities on its geometric fibres are rational double points. For the special minimal resolution $\pi$, $\pi_*\mathcal O=\mathcal O$ and $R^i\pi_*\mathcal O=0$ for $i>0$. Filtering $1+\mathcal O\otimes N$ by powers of a nilpotent algebra $N$ gives the same pushforward and higher vanishing for these multiplicative sheaves. Consequently the formal group in cohomological degree two of the hypersurface is the formal Brauer group of its resolution.

For clarity, on an unramified lift the logarithm in the hypersurface coordinate has coefficients $\ell(T)=\sum_{d\ge1} b_dT^d/d$, with $b_d=[(wv_0xy)^{d-1}]F^{d-1}$ [8,9]. The four affine coordinate charts compute the formula directly. The ideal $I=(F)\simeq\mathcal O(-12)$ has $H^2(I)=0$ and $H^3(I)$ generated by $F/(wv_0xy)$. These statements and $H^{>0}(\mathcal O)=0$ follow by taking degree-zero terms in the coordinate Čech complex and persist after tensoring with modules. The graded hypersurface ring is free over the polynomial ring in $w,v_0,x$ on $1,y$. Thus $H^2(1+\mathcal O_{F=0}\otimes N)\simeq H^3(1+I\otimes N)$, using the ambient vanishing and the nilpotent filtration. The top cocycle $1-TF/(wv_0xy)$ gives a coordinate by induction on nilpotence, since its linear term spans and there is no degree-four obstruction. Applying $-\log$ and extracting the top generator yields the displayed coefficients.

For $d=p,p^2$ one has $b_d=(-1)^m\binom{2m}{m}B_d$, whose extra factor is $1\bmod p$ by Lucas's theorem. In $\ell([p](T))=p\ell(T)$ the coefficient in degree $p$ gives the first test. At a zero of that coefficient all terms of $[p](T)$ of degree below $p^2$ vanish in the residue field by the height theorem for one-dimensional formal groups. In a term $[p](T)^j/j$ for $j\ge2$ contributing to degree $p^2$, every factor then has coefficient divisible by $p$. As $j-v_p(j)\ge1$, only the linear term survives modulo $p$. This gives $b_{p^2}/p\bmod p$ and hence the second test. The finite height $h$ convention is that the first nonzero degree in $[p](T)$ is $p^h$.

The table gives coefficients in ascending powers of $X$. In its last two columns $g$ ranges over the monic irreducible factors of the first coefficient and we compute the second coefficient in $\mathbf F_p[X]/g$.

| $p$ | $B_p\bmod p$ | $g$ | $B_{p^2}/p\bmod(p,g)$ |
|---:|---|---|---|
| 53 | $16+42X+38X^2$ | $6+29X+X^2$ | $8+20X$ |
| 131 | $56+63X+101X^2+101X^3+53X^4+75X^5$ | $5+86X+X^2$ | $102+17X$ |
| 131 | same | $26+34X+23X^2+X^3$ | $56+111X+52X^2$ |

To reproduce the divisions, take the remainder of (2) modulo the displayed monic integral lift of $g$ and $p^2$, then divide its coefficients by $p$. Finite polynomial multiplication in (2) gives $B_{p^2}\equiv B_p^{p+1}\bmod p$ at both primes. The supplement verifies this identity coefficient by coefficient. The derivative of this polynomial vanishes on each root, so changing the lift by $p$ leaves the value at that root unchanged modulo $p^2$. Unramified lifts of the thirteenth roots exist since $p\ne13$ and $X\ne0$ at these points. Both end parameters are ordinary. The constant term gives the test at zero, and the reciprocal chart reverses the first polynomial up to a sign unit since its affine factor is $(1-ut)^m$. Each table remainder is nonzero in its residue field. Thus every geometric reduction has height one or two.

There is an independent check at $53$. Over $\mathbf F_{53^2}$ with $X^2=24X-6$, replace $t$ by $st$ and scale $x,y$ by $s^{10},s^{15}$. This gives a geometric model defined over this field with $a=-3t^5(t-1)^2/X,\ b=2t(t-1)^3/X^2$. Summing $1+\#\{(x,y):y^2=x^3+ax+b\}$ over its finite base gives $7\,895\,145$ for either conjugate $X$. The resolved fibre at infinity has $5\,619$ points, and resolution at $1$ adds $2\,809$. The resulting trace on $H^2$ is $13\,091=53\cdot247$. At height at least three, every eigenvalue over this quadratic residue field would have $53$-adic valuation at least $4/3$ by the K3 slope formula. The trace excludes these heights independently of the logarithm [2].

Each irreducible factor in the table is separable and has nonzero constant term. Each of its geometric roots lifts to thirteen distinct parameters under $s\mapsto s^{13}$. This gives $2\cdot13=26$ height-two parameters at $53$ and $(2+3)\cdot13=65$ at $131$. The supplementary commands `python3 verify.py` and `python3 verify.py --point-count` reproduce the table and the independent point count, respectively, using the Python standard library.

## 3. CM fields and algebraic cycles

Ito's theorem gives the height at good reduction of a K3 with transcendental space of dimension one over a CM field $E$. If the prime of $E^+$ below a chosen prime of $E$ splits in $E$, the height is $[E_{\mathfrak p}:\mathbf Q_p]$. If it is inert or ramified the reduction is supersingular. The number field of definition can be enlarged to contain the period embedding of $E$ and admit good reduction. These height assertions use no maximal endomorphism-order assumption [2].

Put $V=T(B)(1)$ of weight zero. The cup form on the $K$-line is a Hermitian trace form. Its Hodge group is the norm-one torus $U_K$ of $K/K^+$ [10]. Indeed the Hodge cocharacter has coordinate $1$ at the period embedding, coordinate $-1$ at its conjugate, and zero elsewhere. Its Galois translates span the cocharacter space of this torus. Over $K$, the weights of $V$ are the six signed pairs in degree twelve, or the $[K:\mathbf Q]/2$ signed pairs in general. The positive representatives are independent characters. Consequently every invariant word in $V^{\otimes r}$ pairs each weight with its opposite. The projected diagonal gives the coevaluation on each pair, and projecting to any individual embedding is available over $K$ via the $K$-action on $T(B)$. This action is algebraic by Buskin's CM corollary, and the transcendental projector is obtained from the diagonal by subtracting the algebraic degree-zero, degree-four and divisor projectors [11]. Products and permutations of those projected diagonals span all invariant tensors after scalar extension. Descent of the span of the rational algebraic classes proves the rational Hodge conjecture for all $B^n$.

The algebraicity for the pure powers of $B$ is also a consequence of the work of Ramón Marí [12] and Varesco [13]. The height calculation controls the additional tensors introduced by the independent surface $S$.

Any Hodge class on $S\times B^n$ having a transcendental $S$-component gives a nonzero Hodge morphism from $T(S)(1)$ to a tensor construction on $V$, with the Tate twists absorbed in weight zero. This uses the Künneth decomposition, the cup pairing and the Tate complement to $T(B)$ on a K3. Simplicity identifies $T(S)(1)$ with a nontrivial simple rational representation of $U_K$. Such a representation is one Galois orbit of characters, each with multiplicity one. To see the multiplicity, descend the weight space to the fixed field of its stabilizer and descend the sum of the translates of a single line. Its endomorphism field is $E=K^{\mathrm{Stab}(\chi)}$, and its dimension is $[E:\mathbf Q]$. Complex conjugation takes a nonzero $\chi$ to $-\chi$. Since $K/\mathbf Q$ is abelian, $E$ is a Galois CM subfield, with nontrivial conjugation the restriction of $c$.

Under the first hypothesis of Theorem 1, the decomposition group at $p$ in $E$ therefore contains conjugation. The prime below it in $E^+$ is inert. The Hodge isometry of §1 gives the same rank-one CM structure on the Jacobian. Its good reduction would be supersingular, contradicting §2. For $n=1$, a transcendental component would identify $T(S)$ with $T(B)$ itself. A Frobenius of order greater than two then gives either supersingular reduction or finite height greater than two, also impossible. All remaining Hodge classes are exterior products as claimed.

At $53$ the powers $1,53,79$ modulo $91$ give three distinct cosets modulo each of $\langle-3\rangle,\langle-4\rangle$, and $53^3\equiv1\pmod {91}$. At $131$, $131^3\equiv27\equiv-64\pmod{91}$, and $64=(-3)^3\bmod91$. Thus conjugation is a power of Frobenius in $K_4$. These identities give the stated order-91 cases. The arguments use the unpolarized transcendental CM type in the obstruction, so they apply to every polarization realizing the specified type. The rational Hodge conjecture for arbitrary products of K3 surfaces remains open.

## References

1. E. Bayer-Fluckiger, B. van Geemen and M. Schütt, *K3 surfaces with real or complex multiplication*, 2024. [Preprint](https://arxiv.org/abs/2401.04072)
2. K. Ito, *On the supersingular reduction of K3 surfaces with complex multiplication*, Theorem 1.1 and §3, 2017 preprint. [Source](https://arxiv.org/abs/1710.00225)
3. D. Huybrechts, *Lectures on K3 Surfaces*, Chapters 3 and 11, Cambridge University Press, 2016. [Book](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf)
4. M. Schütt and T. Shioda, *Elliptic surfaces*, §§4–6, 2009 preprint. [Source](https://arxiv.org/abs/0907.0298)
5. F. Bogomolov, T. Petrov and Y. Tschinkel, *Rationality of moduli of elliptic fibrations with fixed monodromy*, Geometric and Functional Analysis, 2002. [Article](https://doi.org/10.1007/s00039-002-1105-9)
6. M. Artin, *Algebraic construction of Brieskorn’s resolutions*, Journal of Algebra, 1974. [Article](https://doi.org/10.1016/0021-8693(74)90102-1)
7. J. Kountouridis, *Monodromy of rational singularities on surfaces in mixed characteristic*, Theorem 2.6, 2023 preprint. [Source](https://arxiv.org/abs/2312.09175)
8. J. Stienstra, *Formal group laws arising from algebraic varieties*, American Journal of Mathematics, 1987. [Article](https://doi.org/10.2307/2374494)
9. D. Zhang, *On Vlasenko's formal group laws*, §1, 2020 preprint. [Source](https://arxiv.org/abs/2009.10512)
10. Y. Zarhin, *Hodge groups of K3 surfaces*, Journal für die reine und angewandte Mathematik, 1983. [Article](https://doi.org/10.1515/crll.1983.341.193)
11. N. Buskin, *Every rational Hodge isometry between two K3 surfaces is algebraic*, 2015 preprint. [Source](https://arxiv.org/abs/1510.02852)
12. J. J. Ramón Marí, *On the Hodge conjecture for products of certain surfaces*, Collectanea Mathematica **59** (2008), 1–26. [Article](https://doi.org/10.1007/BF03191179)
13. M. Varesco, *The Hodge conjecture for powers of K3 surfaces of Picard number 16*, Michigan Mathematical Journal **75** (2025), 1085–1116. [Preprint](https://arxiv.org/abs/2203.09778)
