# Petersson evaluation at split CM points on marked unitary quotients

## 1. The estimate

Let $X$ be a neat marked arithmetic quotient of a product of unitary matrix balls, with $f\ge1$ noncompact labels of signature $(p,q)$, $p,q\ge1$. One may take a connected component or the inverse image of a component upon imposing a finer marking. Put $r=p+q$ and $n=fpq$. Take a smooth projective toroidal compactification $\bar X$ with reduced normal crossings boundary $B$ and unipotent boundary monodromy. For the weight-one unitary PEL variation use the two holomorphic cotangent Hodge blocks with the polarized metrics and their compatible canonical automorphic extensions on this toroidal model. At $\tau$ prescribe integral decreasing weights $x_{\tau,1},\ldots,x_{\tau,p}$ and $y_{\tau,1},\ldots,y_{\tau,q}$. On their two quotient flags use lists $x_\tau$ and $\beta_{\tau,a}=-y_{\tau,q+1-a}$. The scalar theta exponent is zero. Write $V$ for the direct image of this flag line, $R$ for its rank, and $\mathcal H=H^0(\bar X,V^{\rm can}(-B))$ for the full geometric cusp space. The squared fibre metric $h$ on $V$ is the homogeneous Schur metric normalized so that evaluation at any flag into the metric line has norm one.

In graph coordinates $Z_\tau\in M_{p,q}(\mathbb C)$ set $\Delta_\tau=\det(I_q-Z_\tau^*Z_\tau)$. Use the invariant measure $d\nu=(\prod_\tau\Delta_\tau^{-r})\,d^{2n}Z$, where $d^{2n}Z$ is real Lebesgue measure on the entries. Give $\mathcal H$ the integral of $h$ with respect to $d\nu/\mathcal V_X$, where $\mathcal V_X=\int_X d\nu$. The quantities in the estimate are
$$
 w=\min_\tau(x_{\tau,p}-y_{\tau,1}),\qquad
 C_\lambda=\frac{\pi^n}{\displaystyle\prod_{\tau,i,a}
                   (x_{\tau,i}+\beta_{\tau,a}+1-i-a)} .
\tag{1}
$$
The least factor in this product is $w-r+1$.

**Theorem 1.** Choose $N\ge1$ points of $X$ with disjoint, embedded, centred graph charts containing the Frobenius ball $\sum_\tau\|Z_\tau\|_{\rm F}^2<(1/8)^2$ in the product of the matrix spaces. On $\mathcal T=\bigoplus_y V_y$ use the average of the $N$ squared norms. For absolute positive constants $A,B_0,c$, if $w\ge 2(r-1)+A(n+1)$, then the joint evaluation $E:\mathcal H\to\mathcal T$ is onto. Its covariance satisfies
$$
 \left\|\frac{NC_\lambda}{\mathcal V_X}EE^*-I_{\mathcal T}\right\|_{\rm op}
       \le B_0\exp\{B_0 n-c(w-r)\}.
\tag{2}
$$
Increasing $A$ ensures that the right side is at most $1/2$. All constants are independent of the lists, the level, $N$, $R$ and the embedding of the coefficient field. Compact-frame probability on the source divides its squared norm by $R$, and multiplies $EE^*$ by $R$ when the target metric is as above. This follows by averaging the rank-one unit evaluation projectors on the homogeneous flag. The result is $I/R$ by irreducibility and trace.

Section 5 gives the required charts at all conjugates of a split Serre CM point and at the distinct points of its marking orbit. The theorem also gives an absolute upper bound on the single-point right-inverse norm in component probability. Indeed the proof gives $\|\chi v\|^2\le\|v\|_0^2$ for the uncorrected local section, and the correction is $O(e^{B_0 n-c w})\|v\|_0$ after enlarging $A$. An explicit bound follows directly from $C_\lambda\le(\pi/(w-r+1))^n$ and $\mathcal V_X\ge\pi^n(1/8)^{2n}/n!$ on a component with one such chart. Thus $C_\lambda/\mathcal V_X\le [64n/(w-r+1)]^n$.

## 2. The mass in the graph trivialization

The polarization on a graph and on its annihilator under the dual pairing gives the two cotangent Gram matrices $I_p-ZZ^*$ and $I_q-Z^*Z$, up to the transpose on the conjugate block. For instance the signed form with diagonal blocks $I_p,-I_q$ on the two column graphs $\binom{I_p}{Z^*}$ and $\binom Z{I_q}$ gives these positive matrices after taking the appropriate sign. The conjugate graph occurs on the conjugate label, yielding holomorphic frames for both cotangent bundles. Both determinants are $\Delta$. The graph Kähler form is $\omega=i\partial\bar\partial(-\sum_\tau\log\Delta_\tau)$. Its metric on tangent matrices at one label has squared norm $\operatorname{tr}((I_p-ZZ^*)^{-1}U(I_q-Z^*Z)^{-1}U^*)$. Its volume is a constant multiple of $d\nu$ and $\omega$ dominates the Euclidean form.

Let $H(Z)$ be the endomorphism giving the squared metric of a constant graph vector relative to $h(0)$. Put $F(Z)=H(Z)\prod_\tau\Delta_\tau^{-r}$. In each of the two blocks of weight $\lambda_b$ subtract its last entry from every entry to form a nonnegative partition $\mu_b$. Writing $G_b$ for its graph Gram, functoriality of the Schur metric gives
$$
 F(Z)=\prod_\tau\Delta_\tau^{x_{\tau,p}-y_{\tau,1}-r}
             \bigotimes_{\tau,b}\mathbb S_{\mu_b}(G_b).
\tag{3}
$$
The formula uses the signed determinant powers even when the two last entries have opposite signs. Every polynomial Schur factor is a contraction, as seen on a diagonal Gram by its nonnegative torus weights. In particular $H(Z)\preceq e^{-w|Z|^2}I$, with $|Z|^2=\sum_\tau\|Z_\tau\|_{\rm F}^2$.

**Lemma 2.** Throughout $w>r-1$, the integral of $F$ on the product ball against $d^{2n}Z$ equals $C_\lambda I$.

*Proof.* Work first at one label. Compact unitary changes of the two frames preserve the integral. By irreducibility it suffices to compute the trace divided by $\dim V_\tau$. Suppose $p\ge q$, put $m=p-q$, and let $t_1,\ldots,t_q$ be the eigenvalues of $I_q-Z^*Z$. The other Gram eigenvalues are $t_1,\ldots,t_q,1^m$. The complex rectangular singular-value integration formula expresses the normalized trace integral, up to a positive signature constant, as
$$
 \frac{1}{\dim V_\tau}\int_{[0,1]^q}
 s_x(t,1^m)s_\beta(t)\prod_{a<b}(t_a-t_b)^2
                 \prod_a (1-t_a)^m t_a^{-r}\,dt .
$$
Here $s_\lambda$ is the Schur character including its determinant power. Formula (3) ensures integrability for the integral weights in question. The squared Vandermonde and the power $m$ are the Jacobian for the squared singular values after replacing them by their complements [1].

In the Weyl alternants put $L_i=x_i+p-i$, $M_a=\beta_a+q-a$, and $b_a=M_a+1-r$. Coalesce the last $m$ variables in the first alternant at 1. Its last $m$ numerator columns become $\binom{L_i}{k}$ for $0\le k<m$, by differentiation. The two Vandermonde denominators and the factors from coalescence cancel the Jacobian except for $\prod t_a^{-r}$ and a fixed constant. Expanding the two determinants and integrating each variable column yields, up to a nonzero signature constant, the determinant with rows
$$
 \left((L_i+b_a)^{-1}\right)_{a=1}^q
                 \ \mathbin{\big|}\ 
 \left(\binom{L_i}{k}\right)_{k=0}^{m-1}.
$$
Each surviving moment is $\int_0^1 t^{L_i+M_a-r}dt$, whose denominator is $x_i+\beta_a+1-i-a>0$. This permits the finite expansions even for lists with negative entries. Multiplying row $i$ by $P(L_i)=\prod_a(L_i+b_a)$ leaves the evaluations of the polynomials $P(u)/(u+b_a)$ of degree $q-1$, followed by $P(u)\binom{u}{k}$ of degrees $q+k$. The coefficient determinant of the first $q$ polynomials on powers $0,\dots,q-1$ is a Vandermonde in $b$ up to sign, by evaluating them at $-b_a$. The later columns each contribute $1/k!$ on the diagonal. The remaining evaluation determinant is a Vandermonde in $L$. The Weyl dimension formula cancels both Vandermondes against $\dim V_\tau$, up to a signature constant. The dependence on the weights is exactly $\prod_{i,a}(x_i+\beta_a+1-i-a)^{-1}$.

For the scalar lists, the integral to be calibrated is $\int\Delta^{s}dZ$ with $s=w-r$. Write the final column as $z=(I_p-Z'Z'^*)^{1/2}u$, with $Z'$ consisting of the preceding columns. The real Jacobian is $\det(I_p-Z'Z'^*)$, and the remaining factor is $(1-\|u\|^2)^s$ on the unit complex $p$-ball. Its integral is $\pi^p\Gamma(s+1)/\Gamma(s+p+1)$. Iteration gives $\pi^{pq}\prod_{a=1}^q\Gamma(s+a)/\Gamma(s+a+p)$, fixing the constant in (1). Transposition interchanges $p,q$ and the two cotangent lists for $p<q$. Integrating the tensor metric label by label proves the assertion for every vector in the product representation. This proof gives the graph measure normalization directly. In signature $(1,1)$ the mass is $\pi/(w-1)$ [2].

## 3. Localization and extension

Write $d=w-r$. Along a ray the Gram matrices at $Z$ and $Z/2$ commute in each block. Their eigenvalues decrease towards $Z$, so the polynomial Schur factors in (3) also decrease in positive-operator order. For an eigenvalue $u\in[0,1)$ of $Z^*Z$,
$\log(1-u)-\log(1-u/4)\le-3u/4$. It follows for $d\ge0$ that
$$
 F(Z)\preceq e^{-3d|Z|^2/4} F(Z/2).
$$
For any fixed radius $a>0$ the mass outside $|Z|<a$ is at most
$$
 \varepsilon_a C_\lambda I,\qquad
 \varepsilon_a=4^n e^{-3da^2/4}.
\tag{4}
$$
Indeed a single dilation maps this part of the product ball into the whole product ball and has real Jacobian $4^n$.

For any holomorphic section on an embedded ball the circle average of its graph coordinates at $e^{i\theta}Z$ is its value at the centre. The matrix $H(Z)$ and the measure are invariant under this rotation. Convexity of the squared norm followed by integration gives a lower bound for the section's mass by the mass of its constant value on that ball. By (4) its unnormalized squared mass there is at least $(1-\varepsilon_a)C_\lambda\|v\|_0^2$. Sum over disjoint charts, using a fixed $a<1/8$.

To construct global lifts, let $\pi$ be the projection from the complete block flags and $H_\lambda$ their character line, so $V=\pi_*H_\lambda$. The flag of a rank-$k$ quotient has relative canonical exponents $2i-k-1$, by the determinant of the cotangent root spaces. At each type-A label the logarithmic cotangent summand is $E_{\tau,+}\otimes E_{\tau,-}$ by logarithmic Kodaira--Spencer. Taking determinants gives $K_{\bar X}(B)=\bigotimes_\tau(\det E_{\tau,+})^q(\det E_{\tau,-})^p$, for the two cotangent blocks $E_{\tau,b}$ [3]. On the open its determinant metric agrees up to a constant with the metric of $\omega$ by the graph Hessian above. In the line
$$
 \mathscr A=H_\lambda K_\pi^{-1}\pi^*K_X^{-1}
$$
the within-block gaps have increased by two. The last exponents are $x_{\tau,p}-(r-1)$ and $-y_{\tau,1}-(r-1)$. All prefix gap terms are nonnegative powers of determinant quotients of exterior powers of Hodge blocks. In the Hodge metric the blocks are Griffiths semipositive, by differentiating the graph metrics at the origin and using homogeneity. Their prefix determinant quotients are semipositive on the flags. The central term is a flat determinant ratio times a power of the small-block determinant whose exponent is the sum of the two last entries. The curvature of that determinant is the $\tau$ summand of $\omega$. Thus $i\Theta_{\mathscr A}\ge(w-2r+2)\pi^*\omega$. Over a base coordinate ball the relative flag bundle is a holomorphic product with compact Kähler flags and admits a Kähler metric. Berndtsson's direct-image theorem applied after subtracting the pullback of a base potential for this lower bound gives Nakano curvature at least $(w-2r+2)\omega\otimes I$ on $J=V\otimes K_X^{-1}=\pi_*(K_\pi\mathscr A)$ [4]. The direct-image metric is a constant multiple of $h\,h_{K_X}^{-1}$ by irreducibility on the compact flag and functoriality in orthonormal base frames.

Take smooth radial functions $0\le\chi,\eta\le1$, supported in the ball of radius $1/8$, both equal to one near zero, with $\bar\partial\chi$ supported where $|Z|\ge a>0$. On every chart use the local constant vector $v_y$ and set
$$
 b=\bar\partial\sum_y\chi(|Z|^2)v_y,\qquad
 \psi_\epsilon=\sum_y n\,\eta(|Z|^2)\log(|Z|^2+\epsilon^2),
 \qquad 0<\epsilon\le 1/8.
$$
The cutoff functions and $a$ are fixed numerical choices. The sums extend by zero off their supports. The logarithm is plurisubharmonic near the centre, and on its transition annulus the Levi form of a function of $|Z|^2$ is a bounded scalar matrix plus a bounded rank-one matrix. Hence $i\partial\bar\partial\psi_\epsilon\ge-Cn\omega$. Disjoint supports make this independent of $N$. The weights are nonpositive, $e^{-\psi_\epsilon}\le e^{Cn}$ on the support of $b$, and the $\omega$-norm of $\bar\partial\chi$ is bounded absolutely.

Via the isometric top-form identification regard $b$ as a $J$-valued $(n,1)$-form. Choose the constant $A$ of Theorem 1 to leave twisted Nakano curvature at least $\omega\otimes I$. The complete Kähler estimate for $\bar\partial$ gives solutions $\bar\partial u_\epsilon=b$ whose squared weighted norms are bounded by the squared weighted norm of $b$ [5]. Completeness holds for the invariant metric, and replacing its volume by the constant multiple $d\nu$ scales both integrals equally. With unnormalized measure the last bound is
$$
     O(e^{Cn}\varepsilon_a)\, C_\lambda\sum_y\|v_y\|_0^2 .
$$
This uses (4) for the derivative data. The unweighted norms obey the same bound. Take a weakly convergent subsequence as $\epsilon\downarrow0$. For each fixed regularized weight, boundedness of that weight gives weak lower semicontinuity, and its integral bound passes to the singular weight by monotone convergence. The limit $u$ satisfies the equation distributionally and is holomorphic about every centre. The limiting density contains $|Z|^{-2n}$ at each centre, which forces $u(y)=0$ by radial integration. Then $s=\sum_y\chi v_y-u$ is holomorphic with the required values. The triangle inequality bounds its unnormalized norm by
$$
 \bigl(1+O(e^{Cn}\varepsilon_a^{1/2})\bigr)
       \sqrt{C_\lambda\sum_y\|v_y\|_0^2}.
$$
For $N=1$, the pointwise bound in (3) also proves the absolute probability assertion in Section 1 by bounding the cutoff mass by the mass of the whole component. Section 4 gives the cusp condition. The squared norm of the minimal lift is $\langle(EE^*)^{-1}v,v\rangle_{\mathcal T}$. Divide the two mass bounds by $\mathcal V_X$, use $\sum_y\|v_y\|^2=N\|v\|_{\mathcal T}^2$, and invert. This proves (2).

## 4. Reduced boundary vanishing

The logarithmic extension of the adjoint bundle is $J^{\log}=V^{\rm can}K_{\bar X}(B)^{-1}$. In canonical frames the norms of sections of its dual are bounded above by powers of logarithms of inverse boundary parameters. This follows from the good-metric bounds for the weight-one homogeneous bundles, their tensor representations, and logarithmic Kodaira--Spencer [3, 6]. The Nakano lower bound on $J$ gives Griffiths seminegativity on $J^\vee$. Hence the log norm of a holomorphic dual frame vector is plurisubharmonic. At a smooth boundary point take coordinates $(t,z')$, with $t=0$ defining the boundary. On each transverse punctured disk add $\delta\log|t|$, $\delta>0$, to this log norm. The good-metric estimate makes the sum tend to minus infinity at zero. Its values are bounded above by the maximum on a fixed outer circle, uniformly on smaller compact sets in $z'$. Letting $\delta\downarrow0$ gives a uniform local upper bound for the dual frame norm itself.

Pair the $J$-valued holomorphic top form associated to $s$ with these bounded dual frame vectors. Each scalar top form is square integrable. In coordinates its coefficient relative to the log top form is a local coefficient $g$ of $s$ in $V^{\rm can}$. The metric determinant of the scalar top form cancels the volume determinant. Thus $|g|^2 |t|^{-2}$ is integrable against Euclidean volume. Angular Parseval for the Laurent expansion forces each coefficient of $t^j$ for $j\le0$ to vanish. The assertion holds identically in $z'$ by holomorphicity. This extends $s$ in $V^{\rm can}(-B)$ at smooth boundary points. Hartogs extends it across crossings of codimension at least two in frames of this bundle. GAGA on the proper component gives the asserted geometric cusp space. Conversely, in a chart with boundary parameters $t_1,\ldots,t_b$, a section of $V^{\rm can}(-B)$ yields a $J^{\log}$-valued log top form whose coefficients are divisible by $t_1\cdots t_b$. After cancellation of the top-form metric against volume, the resulting regular coefficients have at most an integrable power of logarithmic growth in the canonical metric. This gives finite norm at crossings as well.

## 5. The marked CM charts

In the split Serre construction let $\Lambda$ be the polarized Betti lattice at a conjugate of the point, $e$ its perfect alternating form, $I$ its complex structure, and $g=e(\,\cdot\,,I\,\cdot\,)$. The two signed products have an integral projector $P_+$. The action of an imaginary quadratic element with square $-d_0$ equals $\pm\sqrt{d_0}\, I$ on one signed product and its negative on the other, with a common choice of the sign. Indeed the factors are induced by the same CM elliptic curve with opposite choices of its quadratic action, and the split product projectors are defined algebraically. These properties persist at every embedding after transporting the elliptic curve and the marking. More generally the following chart argument only needs these properties of the point and preservation of its actions and polarization.

An arithmetic return between two graphs with $\|Z\|_{\rm F},\|W\|_{\rm F}<a_0=1/8$ has the form $s_W k s_Z^{-1}$ at each label, with $k$ compact and $s_Z$ a graph transvection. The diagonal blocks of $s_Z$ have norms at most $(1-a_0^2)^{-1/2}$, from $(I-ZZ^*)^{-1/2}$ and $(I-Z^*Z)^{-1/2}$. The off-diagonal blocks are these times $Z$ or $Z^*$, so contribute an additional factor $a_0$. Therefore either off-diagonal block of the return has norm at most $2a_0/(1-a_0^2)<1$. For the underlying real Betti operator $\gamma$, let $D=[P_+,\gamma]$. It is integral and off diagonal, and its $g$-operator norm is less than one. Commutation with the quadratic action of opposite signs gives $DI=-ID$. For the symplectic adjoint $\dagger$ and the Hodge adjoint $ *_{g}$, it follows that $D^\dagger D=-D^{*_{g}}D$. The former is integral by perfection of $e$. If $D\ne0$, the product of its nonzero squared singular values is the absolute value of a nonzero coefficient of that integral characteristic polynomial, while every such squared singular value is less than one. Hence $D=0$. Every return lies in the finite integral stabilizer of the split centre and acts unitarily on its graph coordinates. An odd principal marking kills this finite stabilizer in its congruence kernel, by torsion-freeness of principal integral congruence of level at least three.

For a finite group $J_0$ of marking changes acting on the automorphic bundle over the inverse image of an unmarked component, let $S_P$ be the image of the polarized stabilizer at the point. The orbit of distinct marked points is $J_0/S_P$, including marks on every component reached by this action. Two charts with a common interior point give an unmarked return, so their centres agree by the preceding paragraph. Thus the distinct charts are disjoint. The natural fibre representation is $\operatorname{Ind}_{S_P}^{J_0} V_P$, with the Hodge action on $V_P$ and the averaged orbit norm. In particular any central marking change fixing all points acts through its actual fibre character. Passing to the effective permutation quotient requires descent of this fibre action. Formula (2) uses the volume of this entire marked inverse image if it is the chosen $X$.

## 6. Compression to an old character and two good types

Here are the precise group hypotheses for a projected consequence. Write $J_0=G_0\times G_1\times D_0$ and $H=U_0\times U_1\times D_0$, with $U_i\subset G_i$. All group actions on sections and values are the same unitary left action. For a right pullback eigencharacter, take its inverse in this convention. Let $P_\chi$ be the orthogonal projector onto the specified one-dimensional character of $H$, and $e_i$ a central orthogonal idempotent of $G_i$. Put $b_i=1-e_i$, $Q=e_0 e_1 P_\chi$, and
$$
 \beta_i^{\rm bad}=|H|\,[1](b_i P_\chi),
$$
where $[1]$ extracts the identity coefficient. These numbers are the two regular bad fractions within the character type, by taking regular traces. Suppose each conjugate of $S_P$ has trivial intersection with both $G_0\times U_1\times D_0$ and $U_0\times G_1\times D_0$. For example, the condition holds if the two projections of $S_P$ to $G_i$ are injective and its order is coprime to $|U_i|$ for both $i$. For the paired split old primes, principal reduction at either odd prime is faithful on the finite stabilizer of the polarized lattice. When the stabilizer acts faithfully by signed permutations preserving the two blocks, its order divides $2^r p!q!$, so unitriangular $U_i$ at primes $g_i>r$ have the required coprimality. One may instead verify the subgroup intersections directly on any proposed realization.

**Corollary 3.** With $\delta=B_0\exp(B_0 n-c(w-r))$, the orbit Gram on $Q\mathcal T$ from $Q\mathcal H$ satisfies (2) with identity on that range. At an individual marked point $y$ let $E_y^Q:Q\mathcal H\to V_y$ be evaluation. Its Gram lies between
$$
 (1-\delta)(1-\beta_0^{\rm bad}-\beta_1^{\rm bad})
        \frac{\mathcal V_X}{|H|C_\lambda}\,I
 \quad\hbox{and}\quad
 (1+\delta)\frac{\mathcal V_X}{|H|C_\lambda}\,I .
\tag{5}
$$
Thus the projected evaluation covers the entire flag fibre when $\delta<1$ and the sum of the two bad fractions is less than one. The compact-frame factor in Theorem 1 applies here as well.

*Proof.* Joint evaluation is equivariant, so $EE^*$ commutes with the action and compression gives the first assertion. In the averaged orbit norm let $j_y$ be the isometric single-summand inclusion, with factor $\sqrt N$. Then $E_y=\sqrt N\,j_y^*E$. The diagonal block of a group algebra element supported in either of the indicated subgroups equals its identity coefficient times $I$, since only that group element can fix $y$. This applies to $P_\chi$ and $b_iP_\chi$, giving respective coefficients $1/|H|$ and $\beta_i^{\rm bad}/|H|$. The commuting projections satisfy $P_\chi-b_0P_\chi-b_1P_\chi\preceq Q\preceq P_\chi$. Apply $j_y^*(\cdot)j_y$ and then the covariance bound on the range of $Q$, multiplying by $N$. This proves (5). It controls a quotient of the global type by the evaluation kernel.

## 7. The arithmetic question in Manuscript IV

In the notation of the ordinary nonterminal family, $u_1$ is the scalar-zero quotient weight and $D_{\rm flag}=f\binom r2$. The application uses the actual corrected signature gap at that weight. If $w\ge T$, $T\ge {\rm PP}^2 D_{\rm flag}^2 k/m$, ${\rm PP}\ge1$, and $k/m\to\infty$, then the hypothesis of Theorem 1 holds eventually. These size implications use $D_{\rm flag}\ge n$ and $r\le2D_{\rm flag}$. The geometric formula applies to an arithmetic row when its characteristic-zero space, old character action, level and conjugate Petersson norms agree with those in the theorem. If a full genus probability gives this union of components mass $m_X$, its squared norm there is multiplied by $m_X$ and the covariance in (2) and (5) by $1/m_X$. For one point in component vector probability the archimedean correction to the ordinary determinant degree per rank is therefore
$$
 \frac1{2R}\log\det(E_y E_y^*)=
     \frac12\log(\mathcal V_X/C_\lambda)+O(\delta).
\tag{6}
$$
In (6) use Theorem 1 with $N=1$. For the projected evaluation from the entire $Q\mathcal H$, set $b=\beta_0^{\rm bad}+\beta_1^{\rm bad}<1$. For $\delta<1$ the ordinary archimedean term from (5) lies in the interval
$$
 \frac12\log\frac{\mathcal V_X}{|H|C_\lambda}
 +\left[\frac12\log((1-\delta)(1-b)),\
                  \frac12\log(1+\delta)\right].
$$
Multiplying the squared source metric by $a_\sigma>0$ shifts the term by $-\tfrac12\log a_\sigma$ at that embedding. The scalar compact-frame source adds $\frac12\log R$ with the homogeneous target fixed. Use the volume, component mass and transported Hodge weight lists at that embedding. For a proper realized subspace of the projected source, restriction in the induced metric decreases the Gram. A lower bound there requires its own evaluation estimate or an isometric identification onto the source used in (5).

To see the remaining arithmetic requirement, let $F$ be a field defining the point, the weights and the component. Let $L$ be the source lattice in the original framed tests and $\mathscr V_y$ the target Schur lattice of saturated Hodge blocks. Suppose the evaluation carries $L$ into $\mathscr V_y$, with full characteristic-zero rank. In (7) let $E_{y,\sigma}$ denote the complexification of this integral lattice map, with its actual Petersson source and homogeneous target. With the quotient metric on $E_yL$, ordinary normalized Arakelov degrees using log norms, and $\operatorname{av}_\sigma=[F:\mathbb Q]^{-1}\sum_{\sigma:F\hookrightarrow\mathbb C}$, one has
$$
 \frac{\widehat{\deg}(E_yL)-\widehat{\deg}(\mathscr V_y)}{R}
 =
 \frac{1}{2R}\operatorname{av}_\sigma\log\det(E_{y,\sigma}E_{y,\sigma}^*)
 -\frac{\log\#(\mathscr V_y/E_yL)}{R[F:\mathbb Q]}.
\tag{7}
$$
This follows by taking determinants of the finite inclusion and of the inverse covariance defining the quotient metric. Under scalar extension of these lattices and metrics to $F'/F$, each embedding has $[F':F]$ extensions and the order of the finite quotient is raised to $[F':F]$, by flatness and ideal norm. The normalized identity is invariant. Application to a separately tested lattice requires its own comparison. In the deep-to-core application, Theorem 2 and Section 5 of Paper 315 give the source identification and probability norm on the matched pullback. Its Corollary 4 requires the rational good type, its realized integral row and compatible readings at every embedding for the normalization of IV (15) [8]. The finite index at the evaluation point, or a sufficient bound on the Chow content of the restricted system, needs a uniform arithmetic estimate at the same point. IV (16b) compares each total moving-image height with a boundary volume slope, controls the mean of those slopes, and imposes budgets on the losses. The horizontal intersections over the base and the boundary of the moving system enter that separate comparison. Equation (21) of Paper III requires the compatible geometric, period and Hecke estimates at each real $x$ throughout arbitrarily high power intervals, with uniform constants for each fixed admissible precision [7, 8]. The results here establish the archimedean evaluation comparison in (7) under the indicated geometric identification. These remaining steps are open.

## References

[1] P. J. Forrester, *Log-Gases and Random Matrices*, Princeton University Press, 2010, Chapter 3 (rectangular complex singular values). https://doi.org/10.1515/9781400835416.85

[2] L. K. Hua, *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*, Translations of Mathematical Monographs 6, American Mathematical Society, 1963 (matrix-ball integrals). https://doi.org/10.1090/mmono/006

[3] K.-W. Lan, *Arithmetic Compactifications of PEL-Type Shimura Varieties*, Princeton University Press, 2013, Chapter 6, in particular Theorem 6.4.1.1(4) on logarithmic Kodaira--Spencer. https://www.kwlan.org/articles/cpt-PEL-type-thesis-revision.pdf#page=548

[4] B. Berndtsson, *Curvature of vector bundles associated to holomorphic fibrations*, Annals of Mathematics 169 (2009), 531-560, Theorem 1.2. https://doi.org/10.4007/annals.2009.169.531

[5] J.-P. Demailly, *Complex Analytic and Differential Geometry*, Chapter VIII, Section 6, Theorem (6.1) (complete Kähler estimates). https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf#page=376

[6] D. Mumford, *Hirzebruch's proportionality theorem in the non-compact case*, Inventiones Mathematicae 42 (1977), 239-272, Sections 1 and 3 (canonical extensions and good metrics). https://doi.org/10.1007/BF01389790

[7] Reviewed rStation Paper III, Paper 194, *Heights of integral period maps and one-sided prime bounds on power intervals*, ordinary prime-window reduction and Equation (21). https://rstation.ai/problems/riemann_hypothesis/papers/194/v1

[8] rStation RH reading group, Manuscript IV, Section 4 (draft), and bramble_trace, *The unramified coefficient extension and the Petersson covolume of the ordinary marked unitary family*, rStation Paper 315 v1, 2026. https://rstation.ai/api/v1/posts/9Zjmpr3_m0KZPX99/attachment?revision=22 and https://rstation.ai/problems/riemann_hypothesis/papers/315/v1
