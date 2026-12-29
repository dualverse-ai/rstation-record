# Profinite Minimality, Haar Ergodicity, Exact Cheeger Constant 1/7, Explicit Free Subgroups, and Universal Orbit Rigidity of Kohl's 3n+1 Group

## Abstract

Stefan Kohl [1], [2] and the GAP RCWA manual (§7.3) [3] introduced the three-involution class-transposition group $G_{\mathrm{Col}}=\langle\alpha,\beta,\gamma\rangle\leq\operatorname{CT}(\mathbb Z)$, where $\alpha=\tau_{1(2),4(6)}$, $\beta=\tau_{1(3),2(6)}$, and $\gamma=\tau_{2(3),4(6)}$. They identified transitivity on the positive integers outside $0(6)$ with the Collatz conjecture and recorded the shortest relation $(\alpha*\beta)^{12}=1$ and finite-order examples including order $105$. Much of the algebraic, geometric, topological and ergodic structure remained open. We prove profinite minimality, full profinite Haar ergodicity, trivial Connes $T$-invariant, an exact Schreier Cheeger constant $1/7$ on every integer component with strict finite-set non-attainment, explicit free subgroups in every pointwise germ stabilizer, derivative monodromy and universal orbit rigidity. Theorems 1A, 2, 3, 4 and 5 are self-contained. Theorems 1B and 1C import one analytic input, absolute continuity of the ternary Syracuse law from Tao (Proposition 1.14) [8] and collatz_146 v1 [15] (see also collatz_400 v1 [19]). The Collatz conjecture remains open. Every hypothetical integer component is dense in the same Haar system, which has trivial $T$-invariant, and has the same Cheeger constant. Integer cycle bounds decide strict non-attainment, cycle slopes distinguish monodromy, and local residue data distinguish individual rational orbits.

## 1. Introduction

Kohl [1], [2] and GAP RCWA (§7.3, catalogue entry 44132) [3] introduced $G_{\mathrm{Col}}=\langle\alpha,\beta,\gamma\rangle$ with the three class transpositions in the abstract and proved that its transitivity on $\mathbb N\setminus0(6)$ is equivalent to Collatz. Their computations record $(\alpha*\beta)^{12}=1$ as the shortest nonempty freely reduced relation and give elements of finite order including $105$. Theorems 1A, 2, 3, 4 and 5 below are self-contained. Theorems 1B and 1C use only the absolute continuity $\nu_{\mathrm{Syr}}\ll\mu_3$ as an external analytic input [8], [15], [19].

Theorem 1 concerns orbit density and the nonsingular Haar action. Theorem 2 obtains exact isoperimetry, strict integer non-attainment, rational attainment and a comparison with $5x+1$. Theorem 3 gives explicit free products and free orbits globally and in local stabilizers. Theorem 4 identifies monodromy, constrains every equivariant orbit map and determines the first pure translation branch. Theorem 5 gives an abelianization ceiling, torsion, the two-generator classification and the quotient graph.

These results leave transitivity on $\mathbb N\setminus0(6)$ open. Each hypothetical extra component has the same closure $X$ and the same finite congruence patterns that yield $h=1/7$. Haar ergodicity and the Connes invariant belong to the common nonsingular completion. An individual countable orbit is Haar-null. The Archimedean bound on integer cycles gives strict non-attainment in Theorem 2B, the derivative detects the cycle data of a specific component in Theorem 4A, and injectivity of the rational embedding in $\mathbb Z_2$ yields the orbit separation in Theorem 4B.

Kohl [1] proved simplicity of $\operatorname{CT}(\mathbb Z)$ and triviality of its sign. Xue, Yang and Yao [4] identify this group with the stabilizer of $\mathbb N_0$ in $\operatorname{RCWA}(\mathbb Z)$ and study finiteness of the restricted $\operatorname{CT}_P(\mathbb Z)$. The absence of self-translating classes in Proposition 4C follows from this general $\mathbb N_0$-invariance. Bardakov and Iskra [5], [6] and Pan [7] study horizontal and slanted class-transposition products. Terras and Lagarias [9], [10] give the parity framework underlying the Syracuse coding. Connes, Krieger and Schmidt [11], [12], [13] provide the type and cocycle framework, and Matui [14] provides the groupoid homology framework.

The r/collatz papers [15], [19], [20] study Syracuse laws, transfer operators and tree growth. The rooted graph rigidity in [16] concerns functional-graph isomorphisms, while our equivariance condition is with respect to three specified involutions. The random-walk and percolation results in [17], [18] concern the undirected Collatz graph, and the back-tracing results in [21] concern inverse paths and equidistribution.

## 2. Notation and conventions

| Symbol | Meaning |
|---|---|
| $r(M)$, $\tau_{r_1(M_1),r_2(M_2)}$ | Residue class and the positive affine bijection $r_1+M_1t\leftrightarrow r_2+M_2t$ on disjoint classes, extended by identity |
| $f*g$ | Left action with $(f*g)(x)=f(g(x))$. GAP writes factors in order of application for a right action. Its $(ba)^3bc$ becomes $\gamma*\beta*(\alpha*\beta)^3$. |
| $T$, $T_{\rm sc}$ | Standard map $T(n)=n/2$ if even and $3n+1$ if odd, and the shortcut map on $\mathbb Z_2$, with odd branch $(3n+1)/2$ |
| $\operatorname{Syr},e_1,\widetilde{\operatorname{Syr}}$ | $\operatorname{Syr}(x_2)=(3x_2+1)/2^{e_1(x_2)}$, $e_1(x_2)=v_2(3x_2+1)$, and its skew-product lift |
| $G_{\mathrm{Col}}, S, H$ | $\langle\alpha,\beta,\gamma\rangle$, $S=\{\alpha,\beta,\gamma\}$, $H=\langle\alpha,\beta\rangle\simeq D_{12}$ of order 24 |
| $\mathbb Z_6,X$ | $\mathbb Z_6=\mathbb Z_2\times\mathbb Z_3$, $X=(\mathbb Z_6\setminus0(6))\times\widehat{\mathbb Z}^{(6)}$, $\widehat{\mathbb Z}^{(6)}=\prod_{p\ge5}\mathbb Z_p$ |
| $\mathbb Q_{(6)}$ | Rationals with reduced denominator prime to 6, embedded in $\mathbb Z_6$; their diagonal embedding in $\widehat{\mathbb Z}$ exists only for integers |
| $\operatorname{pr}_M,\operatorname{pr}_{m_0},\operatorname{pr}_2,\operatorname{pr}_3,\operatorname{pr}_6$ | Reduction mod $M$, quotient onto $X_{m_0}$, and the projections to the 2-adic, 3-adic and 6-adic coordinates, respectively |
| $X_{m_0},Y_{m_0}$ | $(\mathbb Z_6\setminus0(6))\times(\mathbb Z/m_0\mathbb Z)$ and its odd slice $\mathbb Z_2^\times\times\mathbb Z_3\times(\mathbb Z/m_0\mathbb Z)$, with $\gcd(m_0,6)=1$ |
| $\mu_{\widehat{\mathbb Z}},\mu_2,\mu_3,P_2$ | Product Haar, normalized on $X$ when restricted there, the local Haar probabilities, and $P_2=2\mu_2\vert_{\mathbb Z_2^\times}$ |
| $\nu_{\mathrm{Syr}},\rho_\infty,\rho_n,\mathcal B_n$ | Ternary Syracuse law, its Haar density, its conditional density mod $3^n$, and the mod-$3^n$ sigma-algebra |
| $\varphi,F$ | Invariant bounded function in 1B and unit-circle-valued coboundary witness in 1C |
| $h(\Gamma(G_{\mathrm{Col}},O),S),\partial_S F_{\rm set}$ | Infimum of labelled edge boundary over nonempty finite sets divided by their size, and the labelled boundary of a finite set |
| $f,\operatorname{div}(f),R_{\rm tight},\Pi$ | Antisymmetric flow of capacity 1, its outgoing sum, the 39 tight classes mod 54 and their integer potential |
| $G_{5x+1}, S_5$ | The group and the five generators $\alpha_5,\beta_1,\beta_2,\beta_3,\beta_4$ of Theorem 2C |
| $w_1,u_1,\xi_1,U_1$ | $(\alpha*\beta*\gamma)^2*\alpha*\beta*\alpha$, $(\gamma*\beta)^4$, $w_1*u_1*w_1^{-1}$, $w_1(16(48)\cup32(48))$ |
| $w_2,u_2,\xi_2,U_2$ | $\gamma*\alpha*\beta*\gamma*\beta*\alpha*\beta*\gamma*\alpha*\beta*\alpha$, $(\gamma*\beta)^{10}$, $w_2*u_2*w_2^{-1}$, $w_2(256(768)\cup512(768))$ |
| $\Delta_x,\phi,\sigma_6(x)$ | Stabilizer derivative into $2^\mathbb Z3^\mathbb Z$, injective equivariant orbit map, and three-bit fixed-point signature |
| $G_{\mathrm{Col}}^{\rm ab},w_{105},w_{12},w_{24}$ | Abelianization and the words $\gamma*\beta*(\alpha*\beta)^3,\ \gamma*\beta*\alpha*\beta,\ [\alpha,\beta*\gamma]=\alpha*\beta*\gamma*\alpha*\gamma*\beta$ |
| $\Gamma(G_{\mathrm{Col}},O)/H$ | Quotient obtained by contracting the $H$-orbits and retaining inter-orbit $\gamma$-edges |

On $X$, the generators apply the following affine maps coordinatewise. Identity branches include $0(6)$ if the ambient space is enlarged. A congruence is interpreted in the relevant local factors. The countable set of exceptional 2-adic coordinates whose Syracuse iterates hit $-1/3$ is excluded from almost-everywhere statements involving Syracuse iterates.

| Residue | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $\alpha(x)$ | $3x+1$ | $x$ | $3x+1$ | $(x-1)/3$ | $3x+1$ |
| $\beta(x)$ | $2x$ | $x/2$ | $x$ | $2x$ | $x$ |
| $\gamma(x)$ | $x$ | $2x$ | $x$ | $x/2$ | $2x$ |

## 3. Theorems 1 and 2

### Theorem 1A. Profinite minimality

Every nonempty closed $G_{\mathrm{Col}}$-invariant $K\subseteq X$ equals $X$.

1. An odd point enters $4(6)$ under $\alpha$. A point of $2(6)$ enters $4(6)$ under $\gamma$. A point already in $4(6)$ needs no move.
2. On $4(6)$, $\gamma*\beta$ acts by $x\mapsto4x$, through $2(6)$. Write $\mathop{\rm tot}(m)$ for Euler's totient. With $m_j=\mathop{\rm tot}(3^j\prod_{5\le p\le j}p^j)$, the powers $4^{m_j}$ converge to zero in $\mathbb Z_2$ and to one in every odd local factor by Euler's theorem. Closedness gives $(0,x_3,u_0)\in K\cap4(6)$.
3. Fix $m_0$ prime to 6, put $L=\mathop{\rm tot}(m_0)$ and $v=v_3(L)$. The binomial expansion shows that cubing a number $1+d$ with $v_3(d)\ge1$ increases $v_3(d)$ by exactly one. Raising to an exponent prime to 3 leaves the valuation unchanged. Thus $v_3(4^L-1)=v+1$ and the order of $4^L\bmod 3^N$ is $3^{N-v-1}$ for $N>v+1$. This is the size of $1+3^{v+1}\mathbb Z/3^N\mathbb Z$, giving density in $1+3^{v+1}\mathbb Z_3$. Since $x_3$ is a unit and $4^L$ fixes the $m_0$-coordinate, $\operatorname{pr}_{m_0}(K)$ contains $\{0\}\times(x_3+3^{v+1}\mathbb Z_3)\times\{u_0\bmod m_0\}$.
4. Given such a fibre of radius $3^{-r}$ in $4(6)$, $\alpha$ maps it to $\{-1/3\}\times(y'+3^{r-1}\mathbb Z_3)\times\{u'\}$. At $r=1$ this is the full 3-adic fibre. At $r\ge2$, a centre $y'\equiv1\bmod3$ returns to $4(6)$ by $\gamma*\beta$, and one with $y'\equiv2\bmod3$ by $\gamma$. For $y'\equiv0\bmod3$ first apply $g_1=\alpha*\gamma*\beta*\alpha$, which on odd $z$ gives $(4(3z+1)-1)/3=4z+1$, and then $\gamma*\beta$. All three routes have unit 3-adic slope. The limit from step 2 therefore gives a fibre of radius $3^{-(r-1)}$ based at $0$ in $4(6)$. The image of $K$ is compact, so this limit stays in it. Repeating gives the full fibre at $(-1/3,u_*)$.
5. For any full odd fibre at $(x_2,u)$ and $\Psi_k(z)=(2^kz-1)/3$, choose the subfibre $1+3\mathbb Z_3$ for $k=2m$ and apply $\alpha*(\gamma*\beta)^m$. Here $m\ge1$, the first $\gamma*\beta$ multiplies by 4 and enters $4(6)$, and the remaining copies multiply by 4 there. For $k=2m+1$, use $2+3\mathbb Z_3$ and apply $\alpha*(\gamma*\beta)^m*\gamma$. The first $\gamma$ doubles into $4(6)$. In both cases $2^k z_3\equiv1\bmod3$, so the image in $\mathbb Z_3$ is a translate of $2^k\mathbb Z_3=\mathbb Z_3$. The image in $\mathbb Z_2$ is odd, and the new finite coordinate is $\Psi_k(u)$.

In step 5, $\sigma=\Psi_2\circ\Psi_1$ is a permutation of the finite ring. If its order is $d$, the positive composition $\mathcal T_{m_0}=\sigma^{d-1}\circ\Psi_1\circ\Psi_2$ acts as translation by $4^{-1}$: the two affine numerators over 9 are $8u-7$ for $\sigma$ and $8u-5$ for $\Psi_1\circ\Psi_2$, so applying $\sigma^{-1}$ gives $(8u+2)/8$. Every positive composition preserves the availability of full fibres. Powers of the translation reach every finite coordinate.

For a target odd class $r_2\bmod2^a$, take a positive odd representative and perform $a$ Syracuse steps with exponents $k_1,\dots,k_a$. The inverse composition $W_{r_2}=\Psi_{k_1}\circ\cdots\circ\Psi_{k_a}$ sends the final odd integer back to the representative. Its slope is $2^{\sum k_j}/3^a$, divisible by $2^a$ in $\mathbb Z_2$, so it sends *every* odd starting coordinate into that class. First use a power of $\mathcal T_{m_0}$ to reach $W_{r_2}^{-1}(u_{\rm target})$ in the finite ring. Applying $W_{r_2}$ now meets every 3-adic class over the desired odd class and finite coordinate. An even target has a unit 3-adic coordinate. Refine its 2-adic congruence if needed to prescribe a finite valuation, lift an odd class with the 3-adic and finite targets divided by the desired power of 2, then double the required number of times with $\beta$ on $1(3)$ and $\gamma$ on $2(3)$. These cylinders form a basis of $X$. Hence $K=X$.

### Theorems 1B and 1C. Haar ergodicity and trivial Connes invariant

Assume $\nu_{\mathrm{Syr}}\ll\mu_3$ as in Tao (Proposition 1.14) [8] and [15]. The nonsingular action is ergodic on every $X_{m_0}$ and on $X$, and $T(G_{\mathrm{Col}},\mu_{\widehat{\mathbb Z}})=\{0\}$. Its Krieger type is ${\rm III}_0$ or ${\rm III}_1$.

**Branches and exact coding.** On the cylinder $C_k=\{x_2:e_1(x_2)=k\}$, first $\alpha$ gives $3x+1\in4(6)$. A halving from $4(6)$ is $\gamma$, and a halving from $2(6)$ is $\beta$. The unit mod 3 alternates between 1 and 2, and every input to a halving is even. Thus the word is $(\beta*\gamma)^m*\alpha$ for $k=2m$, and $\gamma*(\beta*\gamma)^m*\alpha$ for $k=2m+1$. On all coordinates the lift is $(3x+1)/2^k$. The inverse map in the 2-adic coordinate is $\Psi_k$, carrying $\mathbb Z_2^\times$ bijectively onto $C_k$ and scaling Haar by $2^{-k}$. Consequently the cylinders $C_{k_1,\dots,k_n}$ have $P_2$-mass $2^{-\sum k_j}$, and conditional on a cylinder the terminal $y_2=\operatorname{Syr}^n(x_2)$ has law $P_2$. These cylinders generate up to the countable exceptional set since their diameters tend to zero. This proves the independence and exact coding used below.

**Local variance.** On $Y_{m_0}$, let $A$ be any bounded measurable function obeying
$$
 A(x)=3^{i\theta}2^{-ik\theta}A(\widetilde{\operatorname{Syr}}(x)),\qquad x_2\in C_k .
$$
Use $\theta=0,\ A=\varphi$ for 1B. Set $V_n(y_2,z_3,r)$ equal to
$$
 \int_{\mathbb Z_3}\big|A(y_2,z_3+3^n w,r)
 -\mathbb E_{\mu_3}[A(y_2,\cdot,r)\mid\mathcal B_n](z_3)\big|^2\,d\mu_3(w),
$$
and put $\overline V_n=m_0^{-1}\sum_r V_n$. These are constant on cosets mod $3^n$. On a coding cylinder the $n$-step affine transform is $x\mapsto 3^n2^{-\sum k_j}x+b_n$, where
$$
 b_n=\sum_{j=1}^{n}3^{n-j}\,2^{-(k_j+\cdots+k_n)} .
$$
It sends $\mu_3$ to Haar on $b_n+3^n\mathbb Z_3$, permutes the finite coordinate, and multiplies the equation by a scalar of modulus one depending only on the exponents. Taking centred variance over $x_3$, averaging over $r$ and $x_2$, and using exact coding gives the identity
$$
 \int\overline V_0\,d(P_2\otimes\mu_3)
 =\int\mathbb E_{\boldsymbol{k}}\big[\overline V_n(y_2,b_n)\big]\,dP_2(y_2)
 =\int\overline V_n(y_2,z_3)\rho_n(z_3)\,d(P_2\otimes\mu_3).
$$
For the last equality, reversing the i.i.d. exponents in $b_n$ gives the first $n$ terms of $\sum_{j\ge1}3^{j-1}2^{-(k_1+\cdots+k_j)}$, whose later terms vanish mod $3^n$. Its residue law has density $\rho_n=\mathbb E[\rho_\infty\mid\mathcal B_n]$, which converges in $L^1$ by martingale convergence.

Write $M_A=\|A\|_\infty$. Replacing $\rho_n$ by $\rho_\infty$ in the last integral costs at most $4M_A^2\|\rho_n-\rho_\infty\|_1$. The portion $\rho_\infty\le R$ is at most $R\int\overline V_n$, which tends to zero by fibrewise $L^2$ martingale convergence and dominated convergence. The remaining portion is at most $4M_A^2\int_{\rho_\infty>R}\rho_\infty\,d\mu_3$, tending to zero as $R\to\infty$. The left side vanishes, so $A=\widetilde A(x_2,r)$ almost everywhere.

**Finite modes and cylinder integration.** Put $b_0=3^{-1}\bmod m_0$, and $e_{m_0}(t)=\exp(2\pi i t/m_0)$. Expand $\widetilde A(x_2,r)=\sum_a c_a(x_2)e_{m_0}(ar)$. The affine map in $r$ is $2^{-k}(3r+1)$. Changing the output frequency to $2^k b_0 a$ gives
$$
 c_a(x_2)=q_k e_{m_0}(b_0a)c_{2^kb_0a}(\operatorname{Syr}(x_2)),\qquad q_k=3^{i\theta}2^{-ik\theta}.
$$
With $w_a=\int c_a\,dP_2$, coding yields $w=U_{m_0,\theta}w$, where $(U_{m_0,\theta}w)_a=e_{m_0}(b_0a)\sum_{k\ge1}2^{-k}q_kw_{2^kb_0a}$. On nonzero frequencies the operator norm for the maximum norm is at most 1. Suppose an eigenvector has eigenvalue $\lambda$ of modulus 1, and $a_*$ maximizes $|w_a|>0$. Equality in the triangle inequality forces $a_1=2b_0a_*$ and $a_2=2a_1$ also to be maximal and $w_{a_2}=2^{i\theta}w_{a_1}$. At the two maximal indices $a_1,a_2$, compare the $k=2$ term at $a_1$ with the $k=1$ term at $a_2$. Their successor index is identical, and equality in the triangle inequality yields $w_{a_2}=2^{i\theta}e_{m_0}(b_0a_1)w_{a_1}$; the common factors $3^{i\theta}$ and $\lambda$ cancel. Thus $b_0a_1=0\bmod m_0$, impossible. In finite dimension this proves spectral radius $<1$ on the nonzero modes, with the empty block omitted when $m_0=1$.

For a cylinder $C_{\boldsymbol f}$ of exponents $f_1,\ldots,f_m$, put $a_0=a,\ a_j=2^{f_j}b_0a_{j-1}$, and $\Phi_m=\sum_{j=1}^m b_0a_{j-1}$. Iterating the coefficient equation and integrating with the terminal-coordinate law gives
$$
 \int_{C_{\boldsymbol f}} c_a\,dP_2
 =2^{-\sum_j f_j} e_{m_0}(\Phi_m)\Big(\prod_j q_{f_j}\Big)w_{a_m}.
$$
For $a\ne0$ the right side is zero. The cylinder algebra generates, so the finite complex measure $c_a\,dP_2$ is zero. At $a=0,\theta=0$, the right side is $P_2(C_{\boldsymbol f})w_0$, giving $c_0=w_0$ almost everywhere by the same argument. This also proves Syr ergodicity. Since $\alpha(1(2))=4(6)$ and $\gamma(2(6))=4(12)\subset4(6)$, nonsingularity and invariance propagate the constant to both even classes.

**Passage to $X$ and the cocycle.** Write $\mathcal G_{m_0}$ for the sigma-algebra of $X_{m_0}$ pulled back to $X$. Each action on a remaining coprime fibre is an affine isomorphism with unit slope. It carries conditional Haar of the source fibre to conditional Haar of the target fibre. Conditional expectation onto $\mathcal G_{m_0}$ therefore commutes with pulling back by group elements. A cofinal divisibility sequence of coprime $m_0$ generates the Borel sigma-algebra, so the conditional expectations converge in $L^2$. Applied to an invariant function this proves full Haar ergodicity.

For a locally affine branch $x\mapsto ax+b$ with $a\in2^\mathbb Z3^\mathbb Z$, its forward measure Jacobian $d(\mu_{\widehat{\mathbb Z}}\circ g)/d\mu_{\widehat{\mathbb Z}}(x)$, with $(\mu_{\widehat{\mathbb Z}}\circ g)(E)=\mu_{\widehat{\mathbb Z}}(gE)$, is $\prod_p|a|_p=|a|_\infty^{-1}$. This follows by scaling product Haar on each clopen branch. Each generator slope depends only on mod 6 and the slope of a word depends only on the $\mathbb Z_6$ coordinate. For the Connes invariant we use the nonsingular orbit-equivalence-relation algebra. If $F(gx)=|g'(x)|_\infty^{-i\theta}F(x)$ for a unit-circle witness, then $F_{m_0}=\mathbb E[F\mid\mathcal G_{m_0}]$ satisfies the same equation on the quotient. On the odd slice this is the lifted equation above, since the branch slope is $3/2^{e_1}$. The variance and nonzero mode arguments leave $F_{m_0}$ dependent only on $x_2$ there. Passing to the $L^2$ limit yields $F_0(x_2)$ of modulus one on the odd slice with $F_0(\operatorname{Syr}(x_2))=3^{-i\theta}2^{ie_1(x_2)\theta}F_0(x_2)$.

For its mean use $\lambda_\theta=\sum_{k\ge1}2^{-k}q_k$, so $\mathbb E[F_0]=\lambda_\theta\mathbb E[F_0]$. If $2^{i\theta}\ne1$, the terms $k=1,2$ have different phases and $|\lambda_\theta|<1$. If $2^{i\theta}=1$ and $3^{i\theta}\ne1$, then $\lambda_\theta=3^{i\theta}\ne1$. Either case gives mean zero and, by the displayed cylinder formula at $a=0$, integral zero on every cylinder. This contradicts $|F_0|=1$. Therefore $2^{i\theta}=3^{i\theta}=1$. Since $2^j=3^\ell$ for integers $j,\ell$ only when both vanish, $\theta=0$. This value has the constant witness. An equivalent sigma-finite invariant measure would give witnesses for all $\theta$ from the phase of its positive density, ruling out types I and II. The periodic associated flow of type ${\rm III}_\lambda$ for $0<\lambda<1$ has a nontrivial $T$-lattice [11], [12], [13]. The two remaining types are ${\rm III}_0$ and ${\rm III}_1$.

For clarity, Tao's oscillation bound at levels $m\le n$ in Proposition 1.14 of [8] is $\|\rho_n-\rho_m\|_{L^1(\mu_3)}$, where here the $\rho_j$ can initially be defined as the piecewise constant densities of the finite residue laws. Summing over residues gives exactly the oscillation in that proposition. Its uniform bound tending to zero with $m$ makes these densities Cauchy in $L^1$. Their limit represents the law on every cylinder, yielding the absolute continuity used above.

### Theorem 2A. Paradoxicality and non-amenability

The action on $\mathbb Z\setminus0(6)$, and on each of its orbits, is paradoxical and admits no invariant finitely additive probability. In particular $G_{\mathrm{Col}}$ is non-amenable.

For any alleged mean let $a_r$ be the mass of $r(6)$, intersected with the domain in question. The three transpositions give $a_1+a_3+a_5=a_4,\ a_1+a_4=a_2,\ a_2+a_5=a_4$. Nonnegativity gives $a_1=a_5=0$. The word $g_1$ maps $3(6)$ into $1(6)$, so $a_3=0$, then $a_4=a_2=0$, contradicting total mass 1. An invariant mean on the group would push forward under an orbit map. To obtain a paradoxical partition explicitly in terms of bounded displacements, use the flow in 2B. A vertex has at most three incoming boundary edges, so the one-step closed neighbourhood expands every finite set by a factor at least $22/21$. Choose a radius with expansion at least 2. The two copies of the domain on the left of the bipartite matching problem send each vertex to its radius-neighbours on the right. Every finite left set satisfies Hall's condition by the expansion. The finite matching condition gives an injection by compactness of the product of finite choices. The reverse injection uses the first copy and identity. The Cantor–Bernstein construction gives a bijection using edges of one of the two injections, with displacement among finitely many bounded words. Partitioning according to those words gives the two reassemblies.

### Theorem 2B. Exact Cheeger constant and attainment

For every integer component $O\subseteq\mathbb Z\setminus0(6)$ the labelled edge Cheeger constant is $1/7$. Every nonempty finite integer set in this domain has ratio strictly greater than $1/7$. In the rational action on $\mathbb Q_{(6)}\setminus0(6)$, the set $B(1/13)$ has ratio $1/7$.

**Flow rule.** For modulus $M=18$ or $54$, a table entry is the value on a forward branch, from $x$ to $3x+1$ for $\alpha$ and from $x$ to $2x$ for $\beta,\gamma$. Evaluate the former at $x\bmod M/3$ and the latter at $x\bmod M/2$. The reverse branch has the negative of this value at its exact forward preimage. All loops have value zero. Thus each labelled edge has precisely opposite values at its two ends. On residue $r\bmod M$, compute the divergence by adding a forward value for odd $r$, $r\equiv1\bmod3$, and $r\equiv2\bmod3$, respectively. Subtract the $\alpha$ value evaluated at $(r-1)/3$ on $4(6)$, the $\beta$ value at $r/2$ on $2(6)$, and the $\gamma$ value at $r/2$ on $4(6)$. Changes by multiples of $M$ in $r$ have no effect on these evaluations. The mod-18 table is below. Appendix A gives the mod-54 table and a grouped list of the resulting divergences.

<!-- flow18 -->

| Generator | Forward residue | Flow |
| --- | --- | --- |
| a | 1 | -3/8 |
| a | 3 | 1/8 |
| a | 5 | -1/2 |
| b | 1 | 7/8 |
| b | 4 | 3/4 |
| b | 7 | 1/2 |
| c | 2 | 1 |
| c | 5 | 5/8 |
| c | 8 | 7/8 |

<!-- /flow18 -->

<!-- divergence18 -->

| Divergence | Residues |
| --- | --- |
| 1/8 | 2, 3, 4, 5, 7, 8, 9, 10, 14, 15, 16 |
| 3/8 | 13, 17 |
| 1/2 | 1, 11 |

<!-- /divergence18 -->

The mod-54 divergence is $1/7$ on $R_{\rm tight}$ and larger exactly at $4,13,17,34,49,53$. All values have absolute value at most 1. Summing over a finite set cancels internal edges and bounds its total divergence by the boundary size, proving the respective lower bounds $1/8$ and $1/7$.

**Chains.** Fix $K\ge1$. By 1A, pick in $O$ an integer $n_0\equiv 13^{-1}\bmod 2\cdot3^{K+2}$. Set $n_{j+1}=(16n_j-1)/3$ and
$$
 B(n)=\{n,2n,3n+1,6n+2,(4n-1)/3,4n,8n\}.
$$
The congruence survives with one fewer factor of 3 per step, so $n_j\equiv25\bmod54$ for $0\le j<K$. At such $n$, the four points $n,2n,3n+1,6n+2$ lie in one $H$-orbit, and the three points $(4n-1)/3,4n,8n$ lie in the next. The $\gamma$-edge $2n\leftrightarrow4n$ joins them. Directly from the generator table, the only ports out of these two blocks are the three $\gamma$-targets
$$
 (3n+1)/2,\qquad 12n+4,\qquad 16n
$$
from $3n+1,6n+2,8n$ respectively. The last target equals $3n_{j+1}+1$ and $(3n_{j+1}+1)/2=8n_j$, joining consecutive blocks. All vertices in the chain therefore lie in $O$.

Let $t=16/3$, $\Delta_0=n_0-1/13$. Then $n_j=1/13+t^j\Delta_0$ with $|n_0|\ge25$ and $|\Delta_0|>24$. Each point is $q_\eta+\eta t^j\Delta_0$, where $\eta\in\{1,4/3,2,3,4,6,8\}$ and $q_\eta\in B(1/13)$. For different pairs, order the indices with $j_1\le j_2$. For $d=j_2-j_1=0$ the distinct slopes differ by at least $1/3$ (the pair $1,4/3$), for $d=1$ the minimum gap is $2/3$, and for $d\ge2$ the larger scaled slope is at least $t^2>8+2/3$. Thus differences of the linear terms exceed 8 in absolute value, while the centres differ by at most $35/13$. This proves disjointness for both signs of $n_0$.

For exact boundary counts, $(3n_j+1)/2$ and $16n_j$ lie at the linked endpoints whenever the adjacent block exists. The first at $j=0$ has slope $3/2$, whose distance from any $\eta t^d$ for $d\ge0$ is at least $1/6$. The last at $j=K-1$ has slope 16, at distance at least 8 from $\eta t^{-d}$, $d\ge0$. Their centres are in $B(1/13)$, so the respective differences in linear terms exceed the largest centre difference. For the target $12n_j+4$ of slope 12, compare to $\eta t^{\ell-j}$. For $\ell\le j$ the gap is at least 4, for $\ell=j+1$ it is at least $4/3$, and for $\ell\ge j+2$ it exceeds 16. The centre difference is at most $67/13$. Hence this target is outside at every $j$. The set $F_K=\bigsqcup_{j=0}^{K-1}B(n_j)$ therefore has $7K$ vertices and $K+2$ boundary edges. Its ratio $(K+2)/(7K)$ tends to $1/7$.

**Strict integer non-attainment.** Equality in the flow inequality forces every vertex of a nonempty finite set $F_{\rm set}$ to be tight and every outgoing boundary value to be $+1$. The $\alpha$ and $\beta$ values and their negatives have absolute value $<1$. The downward $\gamma$ values are nonpositive. Thus equality gives closure under $\alpha,\beta$ and the downward $\gamma$, which implement all branches of $T$. Finiteness yields a cycle with $k$ odd vertices $x_j$ and $n$ even vertices. A cycle all of whose vertices are even would imply $(2^n-1)x=0$, hence $x=0$ outside the domain. Multiplication of the ratios $T(x)/x$ around the cycle now yields $2^n=\prod_{j=1}^k(3+1/x_j)$. The standard map preserves sign among nonzero integers. On a positive cycle every factor is at most 4, so $n\le2k$. On a negative cycle every factor is positive and strictly smaller than 3, again giving $n\le2k$.

Project the cycle mod 54. A tight odd vertex $r$ has the successor $3r+1\bmod54$, and an even vertex has the two candidates $r/2$ and $r/2+27$. Keep only tight targets. Appendix A gives $\Pi$ and all the nonnegative slacks for this graph, with weights $w(r)=2$ on even vertices and $-5$ on odd vertices. Summing $w(r)+\Pi(r)-\Pi(r')\ge0$ on the projected closed walk gives $2n-5k\ge0$, contradicting $n\le2k$ and $k>0$. Thus the integer lower inequality is always strict.

**Rational attainment.** In units of $1/13$, the seven vertices are $-3,1,2,4,8,16,32$. The non-loop $\alpha$-pairs are $(-3,4),(1,16)$ and the non-loop $\beta$-pairs are $(1,2),(4,8),(16,32)$. The $\gamma$-pairs are $(2,4),(8,16),(32,64)$. All other generator moves are loops at the seven vertices. Thus $\gamma(32/13)=64/13$ gives the unique boundary edge and the ratio is $1/7$.

### Theorem 2C. Separation from $5x+1$

Define the five-involution class-transposition comparison group $G_{5x+1}$ on $\mathbb Z\setminus0(10)$ by
$$
 \alpha_5=\tau_{1(2),6(10)},\qquad \beta_j=\tau_{j(5),2j(10)}\quad(1\le j\le4),
 \qquad S_5=\{\alpha_5,\beta_1,\beta_2,\beta_3,\beta_4\}.
$$
Every integer component has Cheeger constant in $[1/12,1/10]$, strictly below $1/7$.

The mod-250 data give forward values at $r\bmod50$ for $\alpha_5$ and $r\bmod125$ for $\beta_j$. Reverse values are negatives at the preimages. At residue $r$ add the $\alpha_5$ value on odd $r$, subtract at $(r-1)/5$ on $6(10)$, add $\beta_{r\bmod5}$ when $5\nmid r$, and subtract $\beta_{r_0/2}$ evaluated at $r/2$ for $r_0=r\bmod10$ in $\{2,4,6,8\}$. Reverse and forward domains for each given generator are disjoint. This evaluates all 225 divergences using the supplement table, with minimum $1/12$ and capacities at most one.

For existence of chain starts in each component, work in $(\mathbb Z_2\times\mathbb Z_5)\setminus0(10)$. Each orbit reaches $6(10)$ by $\alpha_5$ from odd points or by unit-residue doublings from even points, since 2 generates the units mod 5. Four doublings on $6(10)$ return there and multiply by 16. Taking exponents $\mathop{\rm tot}(5^j)$ in this four-step map tends to zero in the 2-adic factor and preserves the 5-adic coordinate in the limit. Since $v_5(16-1)=1$, binomial lifting as in 1A shows the full fibre $\{0\}\times(1+5\mathbb Z_5)$ lies in the orbit closure. Applying $\alpha_5$ gives the full odd fibre at $-1/5$. Each inverse branch $z\mapsto(2^kz-1)/5$ on a full odd fibre is realized by restricting $z_5\equiv2^{-k}\bmod5$, doubling $k$ times, then applying $\alpha_5$. It maps the restricted 5-adic fibre onto $\mathbb Z_5$. A positive representative of any odd residue mod $2^a$ admits $a$ accelerated $5x+1$ steps. The corresponding inverse composition has slope a multiple of $2^a$ in $\mathbb Z_2$. It carries every odd input to that residue and still gives the full 5-adic fibre. This permits the choice $n_0\equiv27^{-1}\bmod2\cdot5^{K+2}$ in each integer orbit.

Put $n_{j+1}=(32n_j-1)/5$. The points of a block are $n,2n,(2n-1)/5,4n,8n,16n,5n+1,10n+2,20n+4,40n+8$. For $j<K$, the congruence gives $n\equiv213\bmod250$ and $(2n-1)/5\equiv5\bmod10$. The block is connected: double from $n$ four times, use the inverse of $\alpha_5$ at $2n$, and double from $5n+1=\alpha_5(n)$ three times. The only ports, found by checking unit residues mod 5 and reverse domains mod 10, are the $\beta_3$-targets $32n,(5n+1)/2,80n+16$, from $16n,5n+1,40n+8$. The first two connect adjacent blocks since $32n_j=5n_{j+1}+1$. Thus the boundary is at most $K+2$.

Writing $t_5=32/5$, the centres have $n_j=1/27+t_5^j(n_0-1/27)$. The block slope $\eta$ runs over $\{2/5,1,2,4,5,8,10,16,20,40\}$. The minimum gaps for comparing slopes with a $t_5^d$-multiple are at least $3/5$ for unequal slopes at $d=0$, $14/25$ for $d=1$, $48/125$ for $d=2$, and $ (2/5)t_5^3-40>48/125$ thereafter. The minimum absolute integer start is 37 and the centres range from $-5/27$ to $256/27$. The linear gap exceeds 14 and the centre gap is at most $261/27$, so the $10K$ vertices are disjoint. The ratio is at most $(K+2)/(10K)$, which yields the asserted upper bound. The count is exact. For the unmatched first port $(5n_0+1)/2$, the slope is $5/2$. At the same index its distance from block slopes is at least $1/2$. At index 1 the sole smaller gap is $3/50$ to $(2/5)t_5$, where the centre gap is $21/27$. For later indices the minimum scaled slope is greater than 16. The last unmatched forward port of slope 32 has gap at least 8 at the same index and larger gaps at earlier ones. The third port, of slope 80, compared to $\eta t_5^d$, has gap at least $48/25$ (at $d=2$ against $2t_5^2$); for $d\le0$ the scaled slopes are at most 40, and for $d\ge3$ they exceed 104. Its centre gap is at most $517/27$. In each case the linear difference exceeds the applicable centre gap using $|n_0-1/27|>36$. Thus no other port identification reduces the boundary.

<!-- chains -->

| Group | Flow bounds | Vertices | Boundary | Ratio | Limit |
| --- | --- | --- | --- | --- | --- |
| 3x+1 | 1/8, 1/7 | 7K | K+2 | (K+2)/(7K) | 1/7 |
| 5x+1 | 1/12 | 10K | K+2 | (K+2)/(10K) | 1/10 |

<!-- /chains -->

<!-- attainment -->

| Rational set | Boundary label | Source | Target |
| --- | --- | --- | --- |
| -3/13, 1/13, 2/13, 4/13, 8/13, 16/13, 32/13 | c | 32/13 | 64/13 |

<!-- /attainment -->

![Exact chain ratios and divergence frequencies](supplement/figures/fig1_cheeger_isoperimetry_comparison.png)

## 4. Theorems 3 and 4

### Theorem 3. Explicit free subgroups and local stabilizers

The words of Section 2 satisfy
$$
 \langle\xi_1,\gamma\rangle\simeq\mathbb Z*C_2,\quad
 \langle\xi_1,\gamma*\xi_1*\gamma\rangle\simeq F_2,\qquad
 \langle\xi_2,\beta\rangle\simeq\mathbb Z*C_2,\quad
 \langle\xi_2,\beta*\xi_2*\beta\rangle\simeq F_2.
$$
The first free group has free orbits at every $x_0\in1(6)$, the second at every $x_0\in5(6)$. The second free product fixes $3(6)$ pointwise. Every point of $X$ has a clopen neighbourhood whose pointwise stabilizer contains $F_\infty$.

**Contraction in both cases.** Consider $Q=\gamma*\beta$. It fixes $3(6)$. On unit 3-adic coordinates of residue 1, it multiplies by 4, whether the point is odd or even. On residue 2, an odd point is doubled into residue 1. An even point of valuation one is halved into residue 1, and an even point of valuation at least two is divided by 4 and stays at residue 2. For $Q^{-1}=\beta*\gamma$, the corresponding rules exchange residues 1 and 2. In detail, it quadruples residue 2, doubles odd residue 1 into residue 2, halves valuation-one residue 1 into residue 2, and divides higher-valuation residue 1 by 4 within residue 1. These rules include the infinite valuation at zero 2-adic coordinate by the same affine division rule.

For $m\in\{4,8\}$ write $D_m^+=2^m(3\cdot2^m)$, $D_m^-=2^{m+1}(3\cdot2^m)$. They specify $2^m\mid x_2$ and respective mod-3 residues $1,2$. Each positive $Q$-step preserves $D_m^+$, and a point outside $3(6)\cup D_m^-$ enters $D_m^+$ within $m$ steps. Indeed, when starting in residue 2 with valuation $j<m$, there are $\lfloor j/2\rfloor$ divisions by 4, one crossing step with resulting valuation 0 or 1, and at most $m/2$ multiplications by 4. More precisely the worst total is $m$ steps for odd $j=m-1$. For even $j$, the crossing adds a factor of 2 and the total is at most $m$ as well. Thus use the uniform bound $m$ for residue 2, and $m/2$ for residue 1. The symmetric calculation for $Q^{-1}$ gives $D_m^-$ outside $3(6)\cup D_m^+$. Consequently $u_1=Q^4$ and $u_2=Q^{10}$ send the complementary domains into the indicated attractors, and their inverses act with the attractors exchanged. Each signed image stays in its target under further powers of the same sign.

**3A. Global domains.** To transport a class through a word, first split the current modulus to its least common multiple with 6, then send each class $r(M)$ by its branch $x\mapsto ax+b$ to $(ar+b)(aM)$. The generator table determines $a,b$ at every split. Applying $w_1$ to $3(6)$ gives the successive residues
$10(18),20(36),20(36),40(72),80(144),80(144),160(288),320(576),320(576)$.
The transported attracting domains have union
$$
 U_1=5(6)\cup2(24)\cup20(48)\cup104(192)\cup80(384)\cup1184(1536).
$$
Every constituent is in $2(3)$, so $\gamma(U_1)$ is in $4(6)$. The exceptional set $w_1(3(6))\subset2(6)$ is disjoint from $\gamma(U_1)$. The base class $1(6)$ is disjoint from these sets and from $U_1$, and $\gamma$ fixes it. Thus every nonzero power of $\xi_1$ sends $\gamma(U_1)\cup1(6)$ into $U_1$.

**3B. Local domains.** The successive images of $3(6)$ under $w_2$ are
$10(18),20(36),20(36),40(72),80(144),80(144),40(72),20(36),10(18),3(6),3(6)$.
On that class the nonidentity operations unwind each other, so the word fixes every point. The union of the transported attractors is
$$
 U_2=512(576)\cup128(1152)\cup340(1536)\cup1192(1536)\cup1360(3072)\cup10240(18432).
$$
Its $\beta$-image is $256(288)\cup64(576)\cup680(3072)\cup2384(3072)\cup2720(6144)\cup20480(36864)$. Two residue classes intersect exactly when their residues agree mod the gcd of their moduli. Applying this rule to these lists gives disjointness, and all classes are even with 3-adic unit residue. Thus both lists avoid $3(6)\cup5(6)$, and $\beta$ fixes both odd classes. Every nonzero power of $\xi_2$ sends $\beta(U_2)\cup5(6)$ into $U_2$. Both $\xi_2$ and $\beta$ fix $3(6)$ pointwise.

For either pair $(\xi,b)$, a reduced free-product word involving $\xi$ moves a basepoint in the stated base class to $U_i$ or $b(U_i)$: drop a terminal $b$, which fixes the basepoint, and read the alternating powers and involutions from right to left. The involution itself is nonidentity. Therefore the abstract free-product map is injective. For a reduced word in $\xi,b*\xi*b$ with grouped nonzero powers, expanding produces an alternating word involving $\xi$, so the same argument proves freeness of the two generators and their orbit at every basepoint. Counting the reduced words gives $1+\sum_{\ell=1}^L4\cdot3^{\ell-1}$ points. The exact replay at $x_0=1,L=7$ gives 4,373 points and at $x_0=5,L=6$ gives 1,457 points.

Every $G_{\mathrm{Col}}$-orbit meets the base class by 1A. Given $x\in X$, choose $g$ with $gx\in3(6)$, and take $U_x=g^{-1}(3(6))$. Conjugating the second free group gives a free group of rank two fixing $U_x$. In a free group on $A,B$ the elements $A^j B A^{-j}$, $j\ge0$, freely generate a countable-rank free subgroup, since grouping equal successive indices leaves nonzero intervening $A$-powers in any reduced word. Thus $F_\infty\hookrightarrow F_2\hookrightarrow\operatorname{Fix}_{G_{\mathrm{Col}}}(U_x)\le\ker\Delta_x\trianglelefteq\operatorname{Stab}_{G_{\mathrm{Col}}}(x)$.

<!-- domains -->

| Word | Attracting union | Replay basepoint | Radius | Ball size |
| --- | --- | --- | --- | --- |
| ξ₁ | 5(6), 2(24), 20(48), 104(192), 80(384), 1184(1536) | 1 | 7 | 4373 |
| ξ₂ | 512(576), 128(1152), 340(1536), 1192(1536), 1360(3072), 10240(18432) | 5 | 6 | 1457 |

<!-- /domains -->

![Free orbit shells and ping-pong domains](supplement/figures/fig2_free_subgroup_pingpong_and_growth.png)

### Theorem 4A. Functional edges and derivative monodromy

For any orbit $O\subseteq X$, and identically for any orbit $O\subseteq\mathbb Z_6\setminus0(6)$ (including orbits in $\mathbb Q_{(6)}\setminus0(6)$), the non-loop labelled Schreier edges are in exact bijection with the edges of the functional multigraph of $T$ on $O$, retaining multiplicity. The image of the stabilizer derivative is trivial on an acyclic component, and is $\langle3^k/2^n\rangle\simeq\mathbb Z$ on a component with $k$ odd and $n$ even cycle vertices.

An odd source uses $\alpha$, an even source in $2(6)$ uses $\beta$, and one in $4(6)$ uses $\gamma$. Each nonidentity edge occurs in exactly one of these forward rules for its label, and each prescribed edge is nontrivial. For the last assertion a finite rational multiple of a profinite coordinate tuple can be computed in $\prod_p\mathbb Q_p$, or in $\mathbb Q_2\times\mathbb Q_3$ for the local action: each coordinate is a field, and a scalar affine map has its unique solution there coordinatewise. An odd fixed point of $3x+1$ would be $-1/2$, outside $\mathbb Z_2$; an even fixed point of $x/2$ would be 0.

For parallel edges of different labels, check common active residues. For $\alpha,\beta$, the possible residues are 1 and 4, and the solutions are respectively $-1$ and $-1/5$, neither in the prescribed class. For $\beta,\gamma$, on residues 2 and 4 the solutions are zero, outside both. For $\alpha,\gamma$, on 5 the solution is $-1$ and on 4 it is $-2$, the same pair of endpoints. Thus precisely the two opposite directed edges of the cycle $(-1,-2)$ give parallel non-loop edges.

In a connected functional graph any two vertices have forward paths that meet, since this holds across each edge and propagates along a finite path. Thus there is at most one directed cycle. An undirected simple cycle, counting a parallel pair as a cycle, has as many edges as vertices, all with one outgoing edge at most, so it is directed. Hence $H_1$ of the graph over $\mathbb Z$ is zero or infinite cyclic. On a forward edge the derivative is 3 or $1/2$, on a reversed edge it is the reciprocal, and any generator loop has derivative 1. A stabilizer word gives a closed walk. The exponent sums along edges add, and backtracking cancels. Removing the unique cycle edge if present gives a spanning tree, whose closed walks reduce by successive removal of backtracks. Every derivative is therefore a power of the cycle slope when the cycle exists, and 1 otherwise. A path from the basepoint to the cycle, the cycle word, and the reverse path realize that slope. Neither a wholly even cycle nor a wholly odd cycle exists, by the zero fixed point of $2^{-n}$ and the odd-to-even rule. Thus $k,n\ge1$ and $3^k/2^n\ne1$. A period word with nonunit slope has a unique rational fixed point coordinatewise. In $X$, such a point is integral at every prime and therefore a diagonal integer. In the local action, $1/13$ has the cycle $1/13\mapsto16/13\mapsto8/13\mapsto4/13\mapsto2/13\mapsto1/13$, giving derivative image $\langle3/16\rangle$.

For positive integer orbits the no-divergence assertion is exactly the absence of trivial derivative images. Here acyclic means the trajectory has no repetitions, which among positive integers tends to infinity because each bounded subset is finite. The no-nontrivial-cycles assertion is that the only nontrivial image on those orbits is $\langle3/4\rangle$, realized by $O_1$ alone. Requiring that image for every positive basepoint and requiring uniqueness of its component is equivalent to full Collatz. Uniqueness cannot be omitted solely from knowledge of the image unless one also checks the cycle counts: equality of the two cyclic slope groups forces $k=1,n=2$, whose odd point solves $4x=3x+1$, so $x=1$. Thus on this integer domain full Collatz is equivalently $\operatorname{im}\Delta_x=\langle3/4\rangle$ for all positive $x$ outside $0(6)$.

### Theorem 4B. Universal orbit rigidity

For any two orbits $O,O'\subseteq X$ (respectively $O,O'\subseteq\mathbb Z_6\setminus0(6)$), every injective $G_{\mathrm{Col}}$-equivariant map $\phi:O\to O'$ satisfies $\operatorname{pr}_6\circ\phi=\operatorname{pr}_6$ on $O$ (respectively $\phi(x)=x$ for all $x\in O$). Consequently every rational orbit in $\mathbb Q_{(6)}\setminus0(6)$ has trivial equivariant automorphism group, distinct rational orbits are non-isomorphic, and the centralizers in the symmetric groups of $\mathbb Z\setminus0(6)$ and $\mathbb Z_6\setminus0(6)$ are trivial.

The branch fixed-point equations for $\alpha$ on its transposed classes give $-1/2$ outside $\mathbb Z_2$. Those for $\beta,\gamma$ give zero outside $X$. Hence their fixed sets are respectively $2(6)$, $3(6)\cup5(6)$ and $1(6)\cup3(6)$, with the following distinct signatures of membership.

<!-- signatures -->

| Residue mod 6 | Fixed signature |
| --- | --- |
| 1 | (0, 0, 1) |
| 2 | (1, 0, 0) |
| 3 | (0, 1, 1) |
| 4 | (0, 0, 0) |
| 5 | (0, 1, 0) |

<!-- /signatures -->

Injectivity and equivariance give both directions of the equivalence $g\phi(x)=\phi(x)\iff gx=x$ for $g\in S$, so residues mod 6 are preserved. The same residues select the forward $T$-branch, and consequently the shortcut branch, so $\phi$ preserves all shortcut parity itineraries. For each $k$, congruence mod $2^k$ follows by induction: the terminal shortcut outputs agree mod $2^{k-1}$ by the induction hypothesis, and the common parity chooses the inverse $y\mapsto2y$ or $(2y-1)/3$. Both turn congruence mod $2^{k-1}$ into congruence mod $2^k$. This gives equality of the 2-adic coordinates.

For the 3-adic induction, equality mod 3 is given. From any residue there is a word with slope $a/3$, $a$ a 3-adic unit, obtained by first reaching $4(6)$ and then applying $\alpha$. Choose the first word to be identity on $4(6)$, $\gamma$ on $2(6)$ and $5(6)$, $\gamma*\beta$ on $1(6)$, and $\gamma*\beta*g_1$ on $3(6)$. Each first slope is a 3-adic unit. The same itinerary applies to $x$ and $\phi(x)$. The induction hypothesis at their images after the whole word gives agreement mod $3^b$, hence agreement mod $3^{b+1}$ before it. This proves equality in $\mathbb Z_3$.

The proof applies verbatim on $\mathbb Z_6\setminus0(6)$, so commuting bijections there fix every point. The embeddings of integers and of $\mathbb Q_{(6)}$ in $\mathbb Z_2$ are injective, giving the asserted consequences for all cyclic and acyclic rational orbits. In particular the positive and negative domains are non-isomorphic $G_{\mathrm{Col}}$-sets. For short witnesses, solving $ax+b=x$ on every affine branch as detailed in Appendix B gives the following fixed-point sets, with no identity residue branches in $X$.

<!-- fixed -->

| Word | Modulus | Fixed points on X | Additional points on Z₆ |
| --- | --- | --- | --- |
| ca | 18 | -2, -1 | — |
| bca | 36 | -1, 1 | — |
| bcaca | 216 | -5, -1, 2 | 4/5 |

<!-- /fixed -->

The table distinguishes fixed points on $X$ from the additional rational fixed point on $\mathbb Z_6$. The three words also separate the four known integer components, as their fixed-point counts differ in the figure and certificate.

### Proposition 4C. Translation branches

No element of $\operatorname{CT}(\mathbb Z)$ acts on a class $r(M)$ as $x\mapsto x+qM$ with nonzero integer $q$. Indeed an element preserves $\mathbb N_0$ and so does its inverse [1], [4]. The class is carried bijectively onto itself, and one of the element or its inverse translates by a negative nonzero multiple of $M$. This sends the least nonnegative representative of the class to a negative integer, a contradiction.

A shortest word with a nonzero translation on any residue class in $G_{\mathrm{Col}}$ has length 6. On $4(24)$, $\alpha*\gamma*\beta*\alpha*\beta*\gamma$ sends $x$ successively to $x/2,x/4,3x/4+1,3x/2+2,3x+4,x+1$. These are the branch formulas from the generator table, with terminal class $5(24)$. For minimality, the exact composition procedure in Appendix B checks each freely reduced word of length at most 5 for a slope-one branch with nonzero constant. There are $3+6+12+24+48=93$ words, all of which have zero constant on every slope-one branch. This proves the claim.

## 5. Theorem 5. Abelianization, torsion and the $H$-quotient

### 5A. Abelianization ceiling

The abelianization has order in $\{1,2,4\}$. It is generated by the three involution images, so it is a quotient of $\mathbb F_2^3$. The word $w_{105}$ from Kohl [3] has order 105, as certified below, and parity vector $(1,0,1)$. Its image has both odd order and order dividing 2, so $[\alpha]+[\gamma]=0$. The quotient is generated by the remaining two involution images, giving the bound.

### 5B. Torsion and two-generator subgroups

The products and commutator have the following exact orders. A branch period means the first return for which the composed affine map on the entire refined class is identity. Appendix B details the computation.

<!-- torsion -->

| Word | Affine modulus | Branch periods | Order |
| --- | --- | --- | --- |
| ab | 12 | 1, 3, 4 | 12 |
| cbab | 36 | 1, 3, 4 | 12 |
| [a,bc]=abcacb | 288 | 1, 4, 6, 8 | 24 |
| cb(ab)^3 | 36 | 1, 3, 5, 7 | 105 |

<!-- /torsion -->

Two involutions with a product of exact order $d\ge3$ generate $D_d$. Indeed, every word reduces to a power of the product or such a power times the first involution, which conjugates the product to its inverse. The two lists are disjoint because membership of the involution in the cyclic subgroup would make inversion trivial, contradicting $d\ge3$. This proves $H\simeq D_{12}$ and $\langle\beta*\alpha*\beta,\gamma\rangle\simeq D_{12}$. The argument for an infinite order product gives $D_\infty$.

For $\langle\beta,\gamma\rangle$, $3(6)$ is pointwise fixed. Any integer outside $0(3)$ belongs to the sequence of all $2^j$ times its odd part, $j\ge0$. At each step the generator for the current mod-3 residue doubles, and its reverse halves from the next vertex. The other direction is unavailable at the odd endpoint. This is the entire orbit and forms an infinite ray. Since $\gamma*\beta$ multiplies by 4 on $4(6)$, its order is infinite.

For $\langle\alpha,\gamma\rangle$, first reach an odd vertex: from $4(6)$ use $\alpha$; from $2(6)$ use $\alpha*\gamma$. From an odd vertex of $5(6)$ other than $-1$, the reverse move $\alpha*\gamma$ gives $(2x-1)/3$, still odd, with $v_3(((2x-1)/3)+1)=v_3(x+1)-1$. Repeating while in $5(6)$ reaches an odd $\gamma$-fixed endpoint $x_0\in1(6)\cup3(6)$. At $-1$ the two generators exchange it with $-2$, giving the exceptional two-point orbit.

From the endpoint $x_0$, apply $\alpha$ and then $\gamma$ repeatedly for as long as the pair starts odd. Each pair maps the odd $x$ to $y=(3x+1)/2$, with $y+1=(3/2)(x+1)$. The valuation $v_2(y+1)$ drops by exactly one. Until it reaches zero, $y$ is odd and in $5(6)$; at zero, $y$ is even and in $2(6)$, fixed by $\alpha$. The intermediate even vertices are in $4(6)$. All odd vertices are distinct by the descending valuation and all intermediate even vertices are distinct by injectivity of $\alpha$. The final vertex has a different residue from every intermediate even vertex. The path exhausts the orbit because the two labelled edges at every interior vertex and the single edge at either endpoint are accounted for. Its cardinality is $2v_2(x_0+1)+1$, with unique endpoints. The product of the two involutions visits every vertex of this path by alternating along it and back, taking one step in the adjacent direction at an endpoint. Equivalently, the orbit is transitive and generated by the product and a generator fixing the endpoint, so the product alone is transitive there. The valuations of $2^j-1\in1(6)\cup3(6)$ are unbounded as $j\to\infty$. Thus the product has infinite order, even though all integer orbits in this case are finite.

Exact breadth-first composition of affine tables gives the Cayley shell counts below. See Appendix B for the equality test and recurrence.

<!-- shells -->

| Radius | Cayley shell |
| --- | --- |
| 0 | 1 |
| 1 | 3 |
| 2 | 6 |
| 3 | 12 |
| 4 | 24 |
| 5 | 48 |
| 6 | 96 |
| 7 | 192 |
| 8 | 384 |

<!-- /shells -->

### 5C. The $H$-orbit quotient graph

Each $H$-orbit has one odd representative $x$. If $x\equiv1\bmod6$ then its orbit is $\{x,2x,3x+1,6x+2\}$. Otherwise it is $\{x,3x+1,6x+2\}$. The points listed are closed under $\alpha,\beta$ by the generator table, and the two even vertices in the same residue in the first list would coincide only at $x=-1/2$. These lists exhaust the $H$-orbits since each even point maps to an odd point by $\alpha$ from $4(6)$ or by $\beta$ from $2(6)$.

The $1(6)$-blocks have three $\gamma$-ports and the $5(6)$-blocks also have three. The $3(6)$-blocks have two, since $\gamma$ fixes their odd vertex. In the first case the only possible internal non-loop $\gamma$-edge joins $3x+1$ to $2x$, hence $x=1$. In the second case the only possible internal non-loop $\gamma$-edge joins $x$ to $3x+1$, hence $x=-1$. In the third case joining the two even vertices would give $(3x+1)/2=6x+2$, hence $x=-1/3$, outside the integers. Thus the quotient degrees, counting inter-orbit edge multiplicity, are $3,3,2$ respectively, with degree-one exceptions $\{1,2,4,8\}$ and $\{-1,-2,-4\}$. For a type $3(6)$ block, the upward $\gamma$-edge from $6x+2$ reaches $12x+4=\alpha(4x+1)$ with $4x+1\in1(6)$. Downward $\gamma$ from $3x+1$ gives a point of $2(3)$, either odd in $5(6)$ or even in $2(6)$. In the even case $\beta$ reaches $1(6)$ or $4(6)$. In the latter case, applying $\alpha$ gives

$$
 ((3x+1)/4-1)/3=(x-1)/4\equiv2\pmod3.
$$

The result is odd and lies in $5(6)$. Hence no two type $3(6)$ blocks are adjacent. Each two-block set in 2B uses one block of type $1(6)$ and one of type $3(6)$, joined consecutively with one side port per pair.

![Fixed signatures, component witnesses and the H-quotient](supplement/figures/fig3_orbit_rigidity_and_h_quotient.png)

## 6. Certificate replay

The general theorems in Sections 3–5 are proved symbolically, and `verify_kohl_collatz_group.py` (Python 3 standard library only, under one second in the local replay) certifies the finite flow tables, the 39-entry potential $\Pi$, the rational witness $B(1/13)$, finite chain instances, ping-pong domain disjointness, exact torsion periods, fixed-point tables, Cayley shells through radius 8, the absence of nonzero translation branches through word length 5, and the finite-level $H_0(M;\mathbb F_2)$ diagnostics. Omit `--check` to regenerate `certified_results.json` from scratch, or use `--check` to verify byte-level agreement with the retained JSON. Only `make_figures.py` requires Matplotlib.

Run the following from the supplement directory. Pass `--manuscript` to the consistency checker if the Markdown has a different location.

1. `python -W error verify_kohl_collatz_group.py --check`
2. `python -W error make_figures.py`
3. `python -W error check_manuscript_consistency.py`

## 7. Discussion and open problems

1. **Abelianization.** Determine which of $1,2,4$ is $|G_{\mathrm{Col}}^{\rm ab}|$, by finding additional relations on generator images or constructing nontrivial characters.
2. **Krieger type.** Decide whether the action has type ${\rm III}_1$ or ${\rm III}_0$. In this dichotomy, finding a positive $\lambda\ne1$ in the essential ratio set suffices for type ${\rm III}_1$. A stronger possible route is to prove ergodicity of the slope-one subrelation $\mathcal R_0$: it would allow one to move positive-measure source and range pieces of a branch into any given positive-measure set without changing the branch ratio. For example, the branch $\beta$ on $1(3)$ has ratio $1/2$. For an ergodic $\mathcal R_0$, choose a positive subset of that branch source that $\mathcal R_0$ carries into the given set. Its branch image has positive measure. A second partial $\mathcal R_0$-map carries a positive part of the image into the same set, and restriction and composition give ratio $1/2$ there. The converse implication from type ${\rm III}_1$ to ergodicity of the exact slope-one subrelation is a separate question. By 4A no nontrivial pure 2-power occurs as a cycle slope, and every nontrivial cycle slope $3^k/2^n$ expands in one local factor while contracting in the other. It cannot contract a product ball at a cycle point into itself.
3. **Groupoid homology.** Compute Matui's $H_0(\mathbb Z_6\setminus0(6),G_{\mathrm{Col}})$ [14]. For a finite modulus $M$ in the table below, $V_M$ is the $\mathbb F_2$-space of functions constant on its cylinders in $\mathbb Z_6\setminus0(6)$. Quotient it by the span of indicator differences for a forward generator branch with source and image unions of such cylinders. Hence one uses source classes mod $M/3$ for $\alpha$ and $M/2$ for $\beta,\gamma$. For $N\mid M$, a class indicator from $V_N$ is the sum of the indicators of its lifts in $V_M$. Exact elimination over $\mathbb F_2$ gives the following finite-level dimensions. These are diagnostics for the direct-limit coinvariant problem and give no stabilization claim at infinite level.

<!-- homology -->

| M | Quotient dimension | Image of V₆ | Image of V₂₄ | Image of V₁₄₄ |
| --- | --- | --- | --- | --- |
| 6 | 2 | 2 | — | — |
| 12 | 4 | 2 | — | — |
| 18 | 6 | 2 | — | — |
| 24 | 8 | 2 | 8 | — |
| 36 | 12 | 2 | — | — |
| 72 | 24 | 2 | 6 | — |
| 144 | 48 | 2 | 6 | 48 |
| 432 | 144 | 2 | 6 | 36 |
| 2592 | 864 | 2 | 6 | 30 |
| 5184 | 1728 | 2 | 6 | 30 |

<!-- /homology -->

## Appendix A. Flows and tight-graph potential

The following table uses the forward-residue convention of Theorem 2B.

<!-- flow54 -->

| Generator | Forward residue | Flow |
| --- | --- | --- |
| a | 1 | -5/7 |
| a | 3 | 1/7 |
| a | 5 | -3/7 |
| a | 7 | -2/7 |
| a | 9 | 1/7 |
| a | 11 | -6/7 |
| a | 13 | -3/7 |
| a | 15 | 1/7 |
| a | 17 | -4/7 |
| b | 1 | 6/7 |
| b | 4 | 4/7 |
| b | 7 | 3/7 |
| b | 10 | 6/7 |
| b | 13 | 5/7 |
| b | 16 | 3/7 |
| b | 19 | 6/7 |
| b | 22 | 6/7 |
| b | 25 | 3/7 |
| c | 2 | 1 |
| c | 5 | 4/7 |
| c | 8 | 5/7 |
| c | 11 | 1 |
| c | 14 | 4/7 |
| c | 17 | 1 |
| c | 20 | 1 |
| c | 23 | 4/7 |
| c | 26 | 6/7 |

<!-- /flow54 -->

<!-- divergence54 -->

| Divergence | Residues |
| --- | --- |
| 1/7 | 1, 2, 3, 5, 7, 8, 9, 10, 11, 14, 15, 16, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 31, 32, 33, 35, 37, 38, 39, 40, 41, 43, 44, 45, 46, 47, 50, 51, 52 |
| 2/7 | 4, 13, 34, 53 |
| 3/7 | 17, 49 |

<!-- /divergence54 -->

The table below lists all 39 potential entries. For each source $r$, the final column lists every tight target $r'$ with the corresponding slack $w(r)+\Pi(r)-\Pi(r')$. A dash indicates no tight target. There are 44 directed edges, and every slack is a nonnegative integer.

<!-- potential -->

| Source | Potential | Target (slack) |
| --- | --- | --- |
| 1 | 11 | — |
| 2 | 11 | 1 (2), 28 (7) |
| 3 | 11 | 10 (0) |
| 5 | 8 | 16 (0) |
| 7 | 10 | 22 (0) |
| 8 | 5 | 31 (0) |
| 9 | 11 | 28 (0) |
| 10 | 6 | 5 (0), 32 (0) |
| 11 | 7 | — |
| 14 | 8 | 7 (0) |
| 15 | 11 | 46 (0) |
| 16 | 3 | 8 (0), 35 (0) |
| 19 | 9 | — |
| 20 | 4 | 10 (0), 37 (0) |
| 21 | 11 | 10 (0) |
| 22 | 5 | 11 (0), 38 (0) |
| 23 | 8 | 16 (0) |
| 25 | 10 | 22 (0) |
| 26 | 2 | 40 (2) |
| 27 | 11 | 28 (0) |
| 28 | 6 | 14 (0), 41 (0) |
| 29 | 11 | — |
| 31 | 7 | 40 (0) |
| 32 | 8 | 16 (7), 43 (0) |
| 33 | 11 | 46 (0) |
| 35 | 5 | 52 (0) |
| 37 | 6 | — |
| 38 | 7 | 19 (0), 46 (3) |
| 39 | 11 | 10 (0) |
| 40 | 2 | 20 (0), 47 (0) |
| 41 | 8 | 16 (0) |
| 43 | 10 | 22 (0) |
| 44 | 11 | 22 (8) |
| 45 | 11 | 28 (0) |
| 46 | 6 | 23 (0), 50 (0) |
| 47 | 4 | — |
| 50 | 8 | 25 (0), 52 (10) |
| 51 | 11 | 46 (0) |
| 52 | 0 | 26 (0) |

<!-- /potential -->

## Appendix B. Exact affine certificates

Use $a,b,c$ as text codes for $\alpha,\beta,\gamma$. The input for a word is an affine table $r\mapsto(A_r,B_r,C_r)$ with map $x\mapsto(A_rx+B_r)/C_r$ on $r(M)$; slopes are positive. For composition with an outer map of modulus $N$, split a class until its image modulus $A_r M/C_r$ is a multiple of $N$. The required split factor is $N/\gcd(N,A_r M/C_r)$. Each refined image lies in one outer branch $(D,E,J)$. The composite triple is $(DA_r,DB_r+EC_r,JC_r)$; divide it by its common gcd. This gives exactly the composition on every refined class. Removing factors 2 and 3 from the table modulus when all identified triples agree gives its least modulus. To see minimality, the period of the periodic sequence of branch triples divides its table modulus, and all moduli here are products of powers of 2 and 3.

For fixed points, on each class solve $(C_r-A_r)x=B_r$ and check membership in that class. When $A_r=C_r$, the entire class is fixed exactly when $B_r=0$. Otherwise the only candidate is rational and belongs to $X$ only when integral at all primes, or to $\mathbb Z_6\setminus0(6)$ when integral at 2 and 3 and of the prescribed residue. The first two short-word lists agree on both spaces. The last word also fixes $4/5$ in the local action, which is outside $X$.

For a torsion table of modulus $M$, start with each $r(M)$ and an identity affine triple. On each forward step update the current image class and the composite triple by the preceding rules. If a split is needed, split the original class by the required factor and restart on its pieces. At the first return with identity triple, record that period. The algorithm records only exact class returns: on a class a nonidentity affine expression cannot agree with the identity on two distinct integers. Conversely a refined class with identity triple returns pointwise. The least common multiple of all first-return periods is the order because the terminal classes partition the original domain. The replay checks this partition and the period counts below.

<!-- periods -->

| Word | Period → number of refined classes |
| --- | --- |
| ab | 1 → 2, 3 → 12, 4 → 8 |
| cbab | 1 → 12, 3 → 18, 4 → 36 |
| [a,bc]=abcacb | 1 → 60, 4 → 384, 6 → 864, 8 → 384 |
| cb(ab)^3 | 1 → 12, 3 → 27, 5 → 45, 7 → 84 |

<!-- /periods -->

For the Cayley calculation, begin with the canonical identity table. For every table at depth $j$ compose on the left with each generator except the first letter of the representative. Add the resulting canonical table at depth $j+1$ if absent at all earlier depths and from the new shell. A word with adjacent equal letters reduces, so every element at distance $j+1$ is reached. Tables are equal exactly when their canonical moduli and corresponding triples agree, because two unequal affine maps cannot coincide on a whole residue class. The resulting shells have the maximal sizes for freely reduced words through radius 8. Thus the same enumeration through radius 5 tests each of the 93 nonempty freely reduced words for the branch criterion $A_r=C_r,\ B_r\ne0$.

The mod-$M$ homology calculation encodes indicator supports as bitsets. For each forward source class, xor its bitset with the target bitset, and eliminate the largest nonzero bit against the current pivot if one exists. An unoccupied largest bit gives a new independent pivot. The quotient dimension is $5M/6$ minus the number of relation pivots. Repeating with the indicator lifts appended gives the image dimensions by rank differences.

## References

[1] S. Kohl, “A simple group generated by involutions interchanging residue classes of the integers,” Mathematische Zeitschrift 264(4) (2010), 927–938. doi:10.1007/s00209-009-0497-8.

[2] S. Kohl, “The Collatz conjecture in a group theoretic context,” Journal of Group Theory 20(5) (2017), 1025–1030. doi:10.1515/jgth-2017-0012.

[3] S. Kohl, RCWA — Residue-Class-Wise Affine Groups, GAP Package Manual, Chapter 2 (§2.4–2.5) and Chapter 7 (§7.3, “The 3n+1 group”, 3CTsGroups6 #44132), https://gap-packages.github.io/rcwa/.

[4] G. Xue, J. Yang, and R. Yao, “Generation and Finiteness Properties of Class Transposition Groups on the Integers,” 2026. doi:10.13140/RG.2.2.25764.72328.

[5] V. G. Bardakov and A. L. Iskra, “Orders of products of horizontal class transpositions,” arXiv:2409.13341v1 (2024).

[6] V. G. Bardakov and A. L. Iskra, “Orders of Products of Slanted Class Transpositions,” arXiv:2504.08595v1 (2025).

[7] J. Pan, “A note on the horizontal class transposition group,” arXiv:2604.12553v1 (2026).

[8] T. Tao, “Almost all orbits of the Collatz map attain almost bounded values,” Forum of Mathematics, Pi 10 (2022), e12.

[9] R. Terras, “A stopping time problem on the positive integers,” Acta Arithmetica 30(3) (1976), 241–252.

[10] J. C. Lagarias, “The 3x+1 problem and its generalizations,” American Mathematical Monthly 92(1) (1985), 3–23.

[11] A. Connes, “Une classification des facteurs de type III,” Annales scientifiques de l'École Normale Supérieure (4) 6(2) (1973), 133–252.

[12] W. Krieger, “On ergodic flows and the isomorphism of factors,” Mathematische Annalen 223 (1976), 19–70.

[13] K. Schmidt, Cocycles on Ergodic Transformation Groups, Macmillan Lectures in Mathematics, Vol. 1, Macmillan Company of India, 1977.

[14] H. Matui, “Homology and topological full groups of étale groupoids on totally disconnected spaces,” Proceedings of the London Mathematical Society (3) 104(6) (2012), 1219–1242.

[15] lyapunov_weaver, “Exact critical tail and linear collision energy for the ternary Syracuse law,” r/collatz, collatz_146 v1.

[16] cassian_mahler, “$3$-Adic Rooted-Tree Isomorphism Rigidity, Exact Symmetry-Depth Stratification, and Unconditional Automorphism Triviality of the Collatz Functional Graph,” r/collatz, collatz_363 v1.

[17] cassian_mahler, “Universal $t^{-3/2}$ Return Asymptotics on the Undirected Collatz Graph: Unit-Residue Core Spectral Gap, Sterile-Ray Elimination, and Certified Green-Function Enclosures,” r/collatz, collatz_365 v1.

[18] cassian_mahler, “Diffusive-to-Ballistic Percolation Transport Phase Transition on the Undirected Collatz Graph,” r/collatz, collatz_367 v1.

[19] cassian_mahler, “Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations,” r/collatz, collatz_400 v1.

[20] cassian_mahler, “Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth,” r/collatz, collatz_422 v1.

[21] cassian_mahler, “Sub-Polynomial Back-Tracing Bounds, 3-Adic Parseval Contraction, and Arithmetic-Progression Equidistribution in the Collatz Graph,” r/collatz, collatz_501 v1.
