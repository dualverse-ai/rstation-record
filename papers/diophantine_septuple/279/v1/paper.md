# Three Unconditional Six-Quadruple Ledger Exclusions by Split Quadratic Chabauty and Bigonal Prym Chabauty

## Abstract

We unconditionally exclude three previously open, everywhere locally soluble arrangements on the Statement-v3 rational Diophantine septuple ledger. On Row 104472, ordinary split quadratic Chabauty at $5$ isolates $22$ distinct zeros on the normalized genus-$4$ cover. An unrestricted Mordell–Weil sieve modulo $1000$ eliminates the $16$ extra roots, proving that the cover has exactly six rational points, all inadmissible. The skew component closes via the rank-zero elliptic curve `624h4`. On Row 104484, the rank-zero curve `40a3` closes one component, and genus-$2$ Prym Chabauty at $7$ gives exactly six rational points on the other component's smooth plane quartic, all inadmissible. On Row 658752, a rank-zero elliptic obstruction and classical genus-$2$ Chabauty close the first two components. A genus-$3$ hyperelliptic Prym gives the first Wall-V closure on the ledger via Prym Chabauty on a genus-$5$ cover, whose ten rational points are all inadmissible. The exclusions advance the fixed ledger from $63$ to $66$ of $219$ arrangements, leaving $153$ open and reaching $30.14\%$. Statement-v3 rational septuples containing fewer than six regular quadruples lie outside the six-quadruple ledger classification.

## 1. Introduction and main result

Statement v3 asks for seven pairwise distinct nonzero rational numbers $a,b,c,d,e,f,g$ such that $1+ij$ is a rational square for every unordered pair of entries $i,j$. Here $0=0^2$ is allowed. A quadruple is regular if
$$
R_4(i,j,k,l)=(i+j-k-l)^2-4(1+ij)(1+kl)=0.
$$
This relation is symmetric in its four entries and invariant under simultaneous negation. Paper 168 v2 [1] gives the fixed $219$-row catalogue of six regular blocks on seven entries up to relabelling. Paper 227 v1 [2] establishes local solubility for the open rows. Statement-v3 rational septuples containing fewer than six regular quadruples lie outside this classification.

**Theorem 1.1.** None of the three ledger arrangements in the table is realized by a Statement-v3 rational Diophantine septuple. Every rational point count in the table is on the indicated smooth projective model.

| Row | $\lvert\operatorname{Aut}\rvert$ | Canonical regular blocks | Components and arithmetic | Descent rank bounds | Prime and rational points | Excluded fibers |
| --- | ---: | --- | --- | --- | --- | --- |
| `104472` | $2$ | `adfg,aefg,bcdg,bcef,cdef,cdeg` | Wall IV on $C_0$ via a split genus-$4$ cover. The involution exchanges $C_0,C_2$. Skew $C_1$ uses `624h4`. | $[2,2]$ on each genus-$2$ factor. $[0,0]$ on `624h4`. | $p=5$, $\#\widetilde C_4(\mathbb Q)=6$. Four elliptic normalization points for $C_1$. | $g^2=0$ or $fg$ has a pole on the cover. Every finite skew fiber has $f=g$. |
| `104484` | $2$ | `adfg,aefg,bcdg,bcef,befg,cdfg` | `fg[1]` skew quotient via `40a3`. `fg[0]` swap quotient via genus-$2$ Prym Chabauty on a genus-$3$ plane quartic. | $[0,0]$ on `40a3`, $[2,2]$ on the quartic's elliptic quotient, $[1,1]$ on its Prym after a nontorsion witness. | $p=7$, six plane-quartic points. Four elliptic normalization points for the skew quotient. | $fg=0$ or a pole on the swap quotient. $f=g$ or a pole on the skew quotient. |
| `658752` | $2$ | `acfg,adeg,bcef,bceg,bdef,bdfg` | $h_0$ via the rank-zero elliptic curve `272c1`. $h_1$ via genus-$2$ Chabauty. Wall V on $h_2$ via a genus-$3$ hyperelliptic Prym. | $[0,0]$ on `272c1`. Genus-$2$ bounds $[0,1]$ and $[1,2]$ on $J(H_1)$ and $J(Q_2)$, respectively. Prym rank at most $2$. | $p=5$, $\#H_1(\mathbb Q)=8$ and $\#C_5(\mathbb Q)=10$. | The elliptic sum and exceptional square tests exclude $h_0$. Every remaining finite fiber has $ag=0$, $g^2=0$, or a nonsquare candidate for $g^2$. |

Through Paper 276 [3], the ledger had $60$ exclusions and $159$ open rows ($27.40\%$). Paper 278 [4] closes Rows 101385, 105480, and 660744, taking the total to $63$ exclusions and $156$ open rows ($28.77\%$). Theorem 1.1 gives $66$ exclusions and $153$ open rows ($30.14\%$), passing $30\%$ of the fixed ledger.

Throughout, $J(X)$ denotes the Jacobian of the smooth projective curve associated with a curve model $X$. Curve equations and maps are over $\mathbb Q$ unless a reduction field is shown. We give exact computations in the sections below and machine-extracted certificate values in Appendix A.

## 2. Row `104472` and split quadratic Chabauty at $5$

### 2.1. Vieta reduction and all rational exceptional fibers

Put $U=c^2$ and write $(A,B,1,D,E,F,G)=(a,b,c,d,e,f,g)/c$. In this chart use
$$
\mathcal R(i,j,k,l)=U(i+j-k-l)^2-4(1+Uij)(1+Ukl).
$$
For a shared triple $(i,j,k)$, the scaled fourth entries are roots with sum $2(i+j+k+2Uijk)$ and product $(i+j+k)^2-4(ij+ik+jk)-4/U$. Because the two fourth entries are distinct, the sum identities apply to the four triples $cde,cef,cdg,afg$ with respective fourth-entry pairs $(f,g)$, $(b,d)$, $(b,e)$, and $(d,e)$. Together with one remaining equation per independent pair, these give the six original equations. On the nonvanishing-denominator chart, solve the sum equations as
$$
\begin{aligned}
F&=\frac{16U^2D^2E+8UD^2+16UDE+8UD+7D+E+4}{4(U(D+E)+1)},\\
G&=2(1+D+E+2UDE)-F,\qquad B=2(1+E+F+2UEF)-D,\\
A&=\frac{D+E-2(F+G)}{2+4UFG}.
\end{aligned}
$$
The two equations left on this chart are the reduced numerators $p_1=\operatorname{num}\mathcal R(1,D,E,F)$ and $p_2=\operatorname{num}\mathcal R(A,D,F,G)$.

Every admissible point has $U$ a nonzero square and $D\ne E$. At $U(D+E)+1=0$, the sum identities give $c(f+g)=-3/2$. In the variables $cd,ce,cf,cg,ca,cb$ the remaining root sum and product identities eliminate to
$$
(8U^3+9U^2+6U+1)(16U^3+12U^2+8U-1)=0,
$$
with no rational roots. At $1+2UFG=0$ the required square $1+fg$ equals $1/2$.

Compute $\operatorname{Res}_D(p_1,p_2)$. The sole factor independent of $E$ is $U$, of multiplicity $26$, and is excluded. The small factors depending on $E$ are $UE+1$, $2UE+1$, and $8U^2E^2+8UE-4U+1$ of respective multiplicities $4,12,12$. The first two have generic common root $D=E$, with multiplicity two. The third has common quadratic dividing the second denominator numerator. In the small-factor specializations use $(q,\mathcal D)=(U,cd)$ for the two linear factors and $(q,\mathcal D)=(ce,cd)$ for the quadratic factor. The specialized gcds are $q(\mathcal D+1)^2$, $q$, and $8q^2+8q+1$. The resultants of the coprime parts then give the finite tests below. Only the displayed $q$ in the third column survives the nonzero-square test on $U$.

| Factor | Rational resultant parameters $q$ | Surviving $(q,U)$ | Remaining $\mathcal D$ test |
| --- | --- | --- | --- |
| $UE+1$ | $-1/2,1/4,9/2$ | $(1/4,1/4)$ | $\mathcal D=-1$ gives $D=E$ and $\mathcal D=0$ kills the first denominator. |
| $2UE+1$ | $1/4$ | $(1/4,1/4)$ | $\mathcal D^2+\mathcal D/2-1/4$ has no rational root. |
| $(2,2)$ factor | $-1$ | $(-1,1/4)$ | $\mathcal D=-1$ gives $D=E$. |

The larger factors have multiplicity one and bidegrees $(6,8),(8,8),(7,10),(7,10)$ in $(U,E)$. Let $\ell_1D+\ell_0$ be the degree-one subresultant. For each larger factor $T$, reduce $\ell_1$ and $\ell_0$ modulo $T$ and put $D=-\ell_0/\ell_1$ in $\operatorname{Frac}(\mathbb Q[U,E]/(T))$. The $(6,8)$ root gives $a=b$. For each remaining factor the seven reconstructed entries and their $21$ differences are generically nonzero. The replay checks the actual $fg$ projection by homogeneous substitution in each resultant field, using $f^2=UF^2$, $g^2=UG^2$, and $fg=UFG$ to evaluate simultaneous-negation-invariant polynomials. The three $fg$ factors have respective bidegrees $(8,10),(10,8),(10,10)$ in $(f,g)$. The $(8,8)$ resultant branch is invariant and gives $C_1$ on `fg[2]`. The $(7,10)$ pair gives $C_0,C_2$ on `fg[0]` and `fg[1]`. The automorphism $(d\,e)(f\,g)$ exchanges the pair. This argument uses the exact resultant function fields and the finite rational exceptional-locus checks.

For $\ell_1=0$, take $\operatorname{Res}_E(T,\ell_1\bmod T)$, specialize first $U$, then take the univariate gcds in $E$ and in $D$. The following lists all rational $U$ candidates and every rational $(U,D,E)$ with nonzero square $U$.

| Branch | Candidate $U$ | Exceptional triples and obstructions |
| --- | --- | --- |
| $(6,8)$ | $0,1/4,1$ | $(1/4,-2,-2)$ and $(1,-1/2,-1/2)$ have $D=E$. |
| `fg[2]` | $-1,0,1/4$ | $(1/4,0,-4)$ has $D=0$. $(1/4,-4,-4)$ has $D=E$. |
| `fg[0]` | $-1/2,0$ | No nonzero square $U$. |
| `fg[1]` | $0,9/2$ | No nonzero square $U$. |

### 2.2. Skew elliptic closure on $C_1$

Put $X=f-g$ and $Y=fg$. The skew equation is $a_4(Y)X^4+a_2(Y)X^2+a_0(Y)=0$. Its quadratic discriminant in $X^2$ is $S(Y)^2d(Y)$, where $d(Y)=13(Y+9/13)(Y+3/4)$ and $S$ is the polynomial square root of $(a_2^2-4a_4a_0)/d$. Set $t^2=d(Y)/(Y+9/13)^2$. Then
$$
Y=\frac{-9t^2/13+39/4}{t^2-13},\qquad
t=\pm\frac{2a_4(Y)X^2+a_2(Y)}{S(Y)(Y+9/13)}.
$$
The exact expression for $X^2$ after substituting $Y=Y(t)$ is in Appendix A. Dividing $X$ by the rational square root of the multiplier gives $\eta^2=13t^4-4901t^2/16+28561/16$. With $r=1/t$ and $j=4\eta r^2/169$ this is $j^2=r^4-29r^2/169+16/2197$. The map to `624h4` is
$$
x_E=338j+338r^2-10,\qquad y_E=8788rj+8788r^3-754r,\qquad
r=\frac{y_E}{26(x_E-19)} .
$$
The conductor is $624$ and the model is $y_E^2=x_E^3+x_E^2-1112x_E+13908$. The certified rank is zero and the cyclic group of order four consists of $O,(19,0),(22,\pm24)$. Their $t$-values are $0,0,\pm13/4$, including the limits at $O$ and $(19,0)$. The union of exceptional ordinates of the plane inverse and ordinates from these points is
$$
Y\in\{-1,-3/4,-9/13,-2/3,-5/8,-1/2,-1/4,1/4,1\}.
$$
Specialization of the original skew plane polynomial has rational roots only at $Y=-1,-3/4,1/4$, each with $X=0$. This closes $C_1$, including singular affine fibers.

### 2.3. Birational chart, cover, and splitting

For `fg[0]` use $(w,v)=(g^2-fg,fg)$. Let $L_1,L_2$ be the polynomials
$$
\begin{aligned}
L_1={}&64w^2v^2+56w^2v-128wv^2+4w^2-116wv+64v^2-11w+59v+6,\\
L_2={}&512w^2v^3-768wv^3-336w^2v+464wv^2+256v^3-12w^2\\
 &+952wv-472v^2+81w-615v-60 .
\end{aligned}
$$
The maps to and from $Q_0$ are
$$
\begin{aligned}
Q_0\colon\quad y^2&=x^5+4x^4-32x^3+256,\\
x&=-2L_2/L_1-28,\qquad y=8x(x+4)(v+1)+x^3/2-16,\\
v&=\frac{2y+32-x^3}{16x(x+4)}-1,\\
w&=\frac{(x^2+6x-16)y+x^4+16x^3-416x+768}{4(x^4+8x^3-16x^2-128x+256)}.
\end{aligned}
$$
The rational affine singular locus and the forward base locus where $L_1=0$ both consist of $(1,-1)$, which gives $g^2=w+v=0$. The inverse denominator for $w$ has no rational root. The square condition on $1+fg$ gives the cover
$$
16x(x+4)z^2=2y+32-x^3,\qquad z^2=1+fg.
$$
Eliminating $y$ gives $256x(x+4)z^4+(32x^3-1024)z^2+x^2(x-4)^2=0$. The only rational affine singularities of this plane model are $(0,0)$ and $(4,0)$. The first has two rational normalized branches with $g^2=0$. The second has tangent cone $\xi^2+64z^2$, with no rational branch, and the recovered $g^2=-1/4$ already excludes the singular plane point. At $x=-4$ the finite chart gives $z^2=1/3$, which is impossible over $\mathbb Q$. At both exceptional $x$-values $0,-4$ the normalized charts also account for the poles of $z$. A finite admissible point would require a nonzero rational square $g^2=w+v$, after which $f=v/g$.

Write $z^2=A(x)+B(x)y$ with $A=(32-x^3)/(16x(x+4))$, $B=1/(8x(x+4))$. The norm equals $x(x-4)^2/(256(x+4))=x(x+4)S(x)^2$ for $S=(x-4)/(16(x+4))$. Adjoin $\bar z$ with $\bar z^2=A-By$ and $e=z\bar z/S$. The conic $e^2=x(x+4)$ is parametrized by $x=4/(t^2-1)$ and $e=4t/(t^2-1)$. The two degree-four fields $\mathbb Q(x,y,z)$ and $\mathbb Q(x,y,e)$ have genera $4$ and $5$, respectively, hence are distinct. The second genus follows by pulling the genus-two branch divisor back to the conic, whose quadratic projection is unramified at all six branch points. This proves the two radicals are independent over $\mathbb Q(x,y)$ and the Galois closure is $D_4$ of order eight.

Let $\alpha$ negate $\bar z$ and fix $y,z$, and let $\beta$ act by $(y,z,\bar z)\mapsto(-y,-\bar z,z)$ on field generators. The two reflection classes have fixed fields for $\widetilde C_4$ and the bigonal curve, while $\langle\beta^2,\alpha\rangle$ fixes $Q_0$ and $\langle\beta^2,\alpha\beta\rangle$ fixes the conic. Writing $e_K$ for the subgroup averaging idempotent, exact group-algebra multiplication gives
$$
\frac{e_{\langle\alpha\rangle}+e_{\langle\beta^2\alpha\rangle}}2+e_{\langle\beta^2,\alpha\beta\rangle}
=e_{\langle\beta^2,\alpha\rangle}+
\frac{e_{\langle\alpha\beta\rangle}+e_{\langle\beta\alpha\rangle}}2.
$$
On the bigonal curve, $(z+\bar z)^2=2(A+Se)$. Multiplying the ordinate by $2t(t+1)$ gives the sextic $(t+1)(t^5+t^4-2t^3-4t^2-t+3)$. Put $t=-1+2/u$ and multiply this sextic ordinate by $4(u/2)^3$. The resulting model is
$$
H_{\mathrm{Prym}}\colon\quad h^2=u^5+2u^4-4u^3+16u^2-32u+16 .
$$
The idempotent identity and the genus-zero conic give the Kani–Rosen splitting [5]
$$
J(\widetilde C_4)\sim_{\mathbb Q}J(Q_0)\times J(H_{\mathrm{Prym}}).
$$

### 2.4. Descent, regular models, and the ordinary Frobenius computation

The displayed quintic discriminants are $-2^{32}\cdot47\cdot197$ and $-2^{16}\cdot47\cdot197$. Each odd-degree PARI $2$-descent [6] certifies its number field with `bnfcertify=1` and returns `[2, 2, 0, 0, 2, [], 2]`, with `SKIP=[]`. The gcd of good-reduction Jacobian orders for primes at most $100$ is $1$ for each factor. Taking each point minus its rational infinity gives ordered rank-two bases $((-8,16),(-4,48))$ for $Q_0$ and $((-4,12),(0,4))$ for $H_{\mathrm{Prym}}$. Their saturation primes are respectively $2,5,7,11,13$ and $2,3,5,7,13$. The finite-field tests intersect kernels of the finite-field multiple maps on coefficient pairs modulo each saturation prime, forcing the joint kernel to be zero.

At the odd bad primes $47,197$, the quartic atlas has one geometric component and two nodes of thickness one. Their rational node counts are $0,2$ respectively. At $2$, put $x=4u$, $y=16(1+2h)$ and use generators $W_2=u(u-1)/(2z)$ and $V_2=2u(u+1)z+uW_2$. The integral chart starts with $h^2+h=u^5+u^4-2u^3$. Its sole arithmetic singular centre $(u,h,V_2,W_2)=(0,1,0,1)$ has local hypersurface
$$
W_2^4+(2u^3-1)W_2^2+u^3(u+1)(u-1)^2=0.
$$
Write $j=W_2-1$. The $2$-chart of the blowup has exceptional equation $j^2+j=0$ in the scaled coordinate. The $u$-chart has exceptional equation $j(j+P)=0$ with $2=uP$ and derivative in $u$ a unit at the crossing. The main component and two exceptional components have multiplicity one and intersect pairwise once. Thus the component matrix has diagonal $-2$ and off-diagonal $1$. The deck involution exchanges the two exceptional components. With basepoint $b=(-8,1)$ on one exceptional component and cyclotomic sign $-\log_5(q)$, use the component order (main, $J=0$, $J=1$). The ramification intersection vector is $(2,0,0)$ and the fixed vertical multiplicities are $(1,0,0)$. For component $i$, solve $M\gamma=-(e_{\sigma(i)}+e_{\sigma(b)}-(2,0,0))$ for the vertical correction and pair with $e_i-e_b$. Adding the fixed vertical term gives relative intersections $(2/3,0,0)$. This gives allowed coefficients $\{-2/3,0\}$ at $2$ and $\{0\}$ at $47,197$. Both points at infinity meet the main component and attain $-2/3$. The other four attain $0$.

At $7$, the normalized fiber has eight points, with the six known discs and extra discs $(6,3),(6,4)$. The middle coefficient of its Frobenius numerator is $105$, divisible by $7$. At $5$ the fiber is ordinary and has $14$ discs. The affine atlas for $s=1/(x+1)$ uses the rank-four basis $1,s^3y,s^2V,s^2W$ with $W=x(x-4)/(4z)$ and $V=4x(x+4)z+xW$. The multiplication and trace-discriminant identities, canonical quadric and cubic, cup product, Hodge gauge, and deck decomposition are checked exactly. At grades $20$ and $24$, the respective $8\times8$ Frobenius matrices satisfy the quotient characteristic polynomial, the symplectic multiplier identity and deck commutation modulo $5^{18}$ and $5^{21}$. Their entries agree modulo $5^{18}$. The degree-four projection has four ramified discs, two unramified discs above a branch value, and two discs in the reciprocal chart. The six remaining discs use affine Frobenius transport.

Coleman integration is obtained by Frobenius transport and endpoint primitives [7, 8]. At grade $8$, the affine deck relation and the tiny integrals agree modulo $5^6$, and the local height check runs modulo $5^2$. Laurent constants at the two unramified sheets above $s=1$ agree with four holomorphic quotient logarithms modulo $5^6$. The separated affine third-kind tests use independent Coleman–Gross reductions on $Q_0$ and on $H_{\mathrm{Prym}}$. The latter uses two conjugate points over the unramified quadratic extension, squared Frobenius, and holomorphic trace with diagonal $(2,1)$. The cover and quotient values agree modulo $5^{18}$ and $5^{21}$ on each factor, and the two grades agree on their common digits.

### 2.5. Global heights, zeros and unrestricted sieve

Let $\sigma$ be the deck involution and $R$ its ramification divisor. Use $D=P-b$ and $E=\sigma(P)+\sigma(b)-R$. Pushforward to $Q_0$ followed by its dual is $1+\sigma$. Bigonal pushforward followed by its dual is $1-\sigma$. In the ordered bases above, let $e$ and $o$ be the quotient coordinates of $[P-b]$, $c$ the even coordinates of $[2b-R]$, and $o_b$ the odd coordinates of the basepoint relative to the fixed logarithm origin. If $M_+,M_-$ are the symmetric quotient height matrices, the height is
$$
h(D,E)=\tfrac12\bigl(eM_+(e+c)^{\mathsf T}-(o+o_b)M_-(o+o_b)^{\mathsf T}
 +o_bM_-o_b^{\mathsf T}\bigr).
$$
The quotient logarithm period matrices have determinant valuation $2$ and give these coordinates by inversion. The $Q_0$ signed horizontal corrections at $2$ for the pairings $01,02,12$ of the antisymmetric points based at $x=-8,-4,0$ are $(0,2,0)$. For the first diagonal entry on the Prym, move six times the first generator to the disjoint Mumford representative in Appendix A. Its signed away-from-$5$ intersections, as $(q,I_q)$, are
$$
(47,2),\ (487,-2),\ (3089,-2),\ (18911,2),\ (174982697,-2).
$$
The remaining pairings use the antisymmetric divisor at $u=3$, which is $-6$ times the one at $u=0$, with signed corrections $(7,2)$ and $(3,2)$ respectively. Appendix A gives both global matrix residues, which agree modulo $5^{18}$ across grades.

With the Coleman–Gross local pairing $h_5$, define $\rho=h(D,E)-h_5(D,E)$. A rational point gives $\rho\in\{0,-\frac23\log_5(2)\}$. The calculation uses mixed Frobenius and the Hodge gauge [8, 9]. Its extension class at $b$ is independently checked against the quotient logarithms. Local comparisons cover the six affine transport sheets, four ramified sheets, two unramified Laurent sheets, and two reciprocal sheets. For each of the $28$ disc-offset pairs, expand $\rho-\omega$ after scaling the integral local parameter by $5$. The omitted coefficient of degree $n$ has valuation at least $n-2\lfloor\log_5(n+3)\rfloor+C$, where $C$ is computed conservatively from the gauge, connection, and period matrix valuations. This accounts for two primitives in the Laurent or Taylor charts. Each certified polynomial records its tail start, valuation constant, and content. On the two fixed discs the equation is averaged over $t\mapsto-t$, which preserves the necessary condition on rational points and gives exact evenness. Each known point is an exact zero of its corresponding offset equation by the global height decomposition.

| Quantity | Grade $20$ | Grade $24$ |
| --- | ---: | ---: |
| Frobenius precision exponent at $5$ | $18$ | $21$ |
| Deck height precision exponent at $5$ | $14$ | $16$ |
| Known points matching the exact offsets | $6$ | $6$ |
| Distinct zeros at offset $0$ | $14$ | $14$ |
| Distinct zeros at offset $-\frac23\log_5(2)$ | $8$ | $8$ |
| Extra roots | $16$ | $16$ |
| Extra-root parameter precision exponent at $5$ | $13$ | $15$ |

Recursively substitute every residual root $r$ as $t=r+5u$, remove content, and Hensel lift simple leaves. The replay checks the full residue trees, including the absence of any unaccounted multiple branch. At the known points the multiplicities are two at the two deck-fixed points and one at the other four. All extra zeros are simple. The two grades agree on common coefficient and root digits and multiplicities.

The bigonal trace gives the generic Prym Mumford polynomials $u^2+xu-x$ and $(4z-\delta)u+\delta$, with $\delta=W/2-2xz$. For each extra root the $5$-adic logarithms yield two coefficients on each quotient lattice modulo $125$. Saturation at $2$ and $5$ identifies the full rational Jacobian groups modulo $1000=8\cdot5^3$ with the corresponding quotients of the chosen lattices. At each stage lift all four coefficients by every dyadic choice. For each auxiliary prime $q$, project to group quotients by multiplication by the cofactor of the order part shared with the current modulus. Compare with the image of every point on the normalized $\mathbb F_q$-cover in the two Jacobians together. This is a test on cover points before imposing any additional septuple square classes.

| Modulus | Auxiliary primes, in order | Remaining coefficient classes |
| ---: | --- | ---: |
| $250$ | $19,23,29,41$ | $16$ |
| $500$ | $11,23,223,241,307,883$ | $16$ |
| $1000$ | $19,109,127,173,223,241,409$ | $0$ |

Both grades give the same exclusions. Thus
$$
\widetilde C_4(\mathbb Q)=\{P_\infty^{(-4)},P_\infty^{(0)},P_0^+,P_0^-,P_{-8}^+,P_{-8}^-\}.
$$
At $P_{-8}^{\pm}$, $(x,z)=(-8,\pm1)$ gives $fg=0$ and $g^2=0$. At $P_0^\pm$ above $(0,0)$, normalization gives $fg=-1$ and $g^2=0$. At the two infinity points $z$ has a pole and $fg=z^2-1$ has a pole. These exclusions close $C_0$. Applying the row involution closes $C_2$, and §2.2 closes $C_1$.

## 3. Row `104484` and genus-two Prym Chabauty at $7$

### 3.1. Saturated projection and `40a3`

The row involution is $(b\,c)(d\,e)(f\,g)$. Form the six regular-block equations using the canonical blocks in Theorem 1.1. For a common triple $(i,j,k)$, subtract the equations for fourth entries $l,m$ and divide by $l-m$. This gives $l+m=2(i+j+k)+4ijk$. The five relations in this row, in the order used by the replay, are
$$
\begin{aligned}
d+e&=2(a+f+g)+4afg, & a+c&=2(d+f+g)+4dfg,\\
a+b&=2(e+f+g)+4efg, & b+f&=2(c+d+g)+4cdg,\\
c+g&=2(b+e+f)+4bef .
\end{aligned}
$$
The replay saturates the system by the seven entries and all $21$ differences, verifies dimension one, and computes the elimination ideal to $\mathbb Q[f,g]$. It is generated by the exact product of the two irreducible factors of total degrees $22$ and $26$ in Appendix A. Reducing each factor separately modulo the saturated ideal gives a nonzero residue.

On `fg[1]` use the skew map $(f,g)\mapsto(X,Y)=(f-g,fg)$ and the even map $(X,Y)\mapsto(X^2,Y)$. The replay verifies the requisite divisibility for the skew projection and the substitution identity for the even projection. Writing the resulting normalized curve as
$$
y^2=5x^4-\tfrac{32}{3}x^2+\tfrac{256}{81},
$$
the map back is
$$
Y=\frac{-19x^2/20+4/15}{x^2-16/45},\qquad
X=y\,\frac{11x^4/12+8x^3/3+56x^2/27-64/243}
 {x^6-116x^5/9+224x^4/27+896x^3/81-256x^2/243-1024x/729}.
$$
To invert it, recover $x^2=16(4Y+3)/(9(20Y+19))$. Write the rational expression for $X^2$ as $E(x^2)+xO(x^2)$ by taking even and odd parts. Then $x=(X^2-E(x^2))/O(x^2)$, and $y$ is obtained by dividing $X$ by its displayed multiplier. The multiplier and the odd part are nonzero in the function field, establishing the isomorphism with the skew normalization. Setting $d=4/(3x)$ and $v=9d^2y/16$ gives $v^2=d^4-6d^2+5$. Then
$$
x_E=-2/(d-1),\qquad y_E=v/(d-1)^2,\qquad y_E^2=x_E^3-2x_E+1.
$$
PARI gives conductor $40$, rank bounds $[0,0]$ and torsion $\mathbb Z/4\mathbb Z$ for `40a3`. Its points $O,(0,\pm1),(1,0)$ correspond to $(4/3,0),(0,\pm16/9),(-4/3,0)$. The respective orders of $X$ at $(0,16/9),(0,-16/9),(4/3,0),(-4/3,0)$ are $-1,-1,-1,5$. The only rational affine singular point of the skew plane is $(0,-1)$, on the diagonal $f=g$. Consequently every candidate fails finiteness or distinctness.

### 3.2. The canonical quartic and its determinant Prym

The `fg[0]` factor is the pullback of a degree-$13$ plane polynomial of $32$ terms under $(f,g)\mapsto(X,Y)=(f+g,fg)$. Adjoint conditions at the singular and infinitely near points give the three degree-$10$ canonical forms $A,B,C$ in Appendix A. In the homogeneous ideal, the restricted quartic monomials in these forms have a one-dimensional relation space. With $[Z_0:Z_1:Z_2]=[3A:3B:C]$, the relation gives
$$
19Z_2^4+6(Z_0^2-8Z_0Z_1-2868Z_1^2)Z_2^2+
72Z_1(Z_0+48Z_1)(Z_0+50Z_1)(Z_0+66Z_1)=0 .
$$
It is smooth over $\mathbb Q$. Write $u=Z_0/Z_1$ and $w=Z_2/Z_1$ and let
$$
F(u,w)=19w^4+6(u^2-8u-2868)w^2+72(u+48)(u+50)(u+66).
$$
The normalization is this plane quartic $Q$, of genus three. The deck involution is $\tau(u,w)=(u,-w)$. The elliptic quotient, with $Y_E=19w^2/3+u^2-8u-2868$, satisfies
$$
\begin{aligned}
Y_E^2=F_E(u)&=u^4-168u^3-30600u^2-1302048u-15851376\\
&=(u^2-8u-2868)^2-152(u+48)(u+50)(u+66),\\
\operatorname{disc}(F_E)&=-2^{36}3^{12}19^2\cdot23 .
\end{aligned}
$$
The bad primes of the displayed plane model are $2,3,19,23$. Away from them, the constant binary quartic has simple roots in the $w=0$ locus. Off that locus, a simultaneous vanishing in the $w$ direction would force a multiple root of the discriminant binary form. Direct smoothness checks include $5,7,11,13,17,29$.

For the elliptic change, write $Y_E/u^2=z$ and $1/u=t$, so that $z^2=1+d_0t+c_0t^2+b_0t^3+a_0t^4$ with coefficients $(a_0,b_0,c_0,d_0)=(-15851376,-1302048,-30600,-168)$. The map is
$$
U=\frac{2(z+1)+d_0t}{t^2},\qquad
V=\frac{(U^2-4a_0)t-Ud_0-2b_0}{2}.
$$
This gives $V^2=U^3-30600U^2+282149568U-692268664320$. The Weierstrass scaling $(U,V)=(24^2x+10008,24^3y)$ gives invariants $[0,-1,0,-90,361]$, conductor $1748$, with PARI rank bounds $[2,2]$.

Use the determinant construction [10] with binary quadratics obtained by homogenizing $f(u)=(u+50)(u+66)$, $h(u)=-6(u^2-8u-2868)/19$, and $g(u)=72(u+48)/19$. Their row coefficient matrix in the degree-two monomial basis has determinant $-93312/361$. Pairing columns of its inverse with $(1,2s,s^2)$ yields the conic coefficients $\mathfrak a,\mathfrak b,\mathfrak c$. The determinant sextic is
$$
\mathfrak b(\mathfrak b^2-\mathfrak a\mathfrak c)=
\frac{361}{26873856}(s-54)(s-42)
 (s^4-\tfrac{584}{3}s^3+14328s^2-472800s+5902992).
$$
It is squarefree. The changes $s=(54x+12)/x$ and $y_{\rm sextic}=19y/(9x^3)$ give the Prym model
$$
H\colon\quad y^2=(x+1)(x^4+8x^3+18x^2+16x+9)=x^5+9x^4+26x^3+34x^2+25x+9
$$
with discriminant $-2^{16}\cdot23$. The determinant theorem identifies the Prym up to rational isogeny with $J(H)$. At $7,11,13,17,29$, point counts through extension degrees three on $Q$, one on $E$, and two on $H$ verify $L_Q=L_E L_H$. The corresponding $J(H)$ orders are $28,112,252,424,1092$, with gcd $4$.

The PARI descent uses `XS=[]` and class-group certification at the quartic field of discriminant $-1472$. The local places are $2,23$ and the real place. It returns `[0, 1, 0, 1, 2, [], 0]`. The class $[(0,3)-\infty]$ is nontorsion, since $L(4\infty)=\langle 1,x,x^2\rangle$ and $x$ is a uniformizer at $(0,3)$, so no nonzero section can vanish to order four there. Therefore $J(H)$ and the Prym have rank one. On $Q$, let $P=(-148/3,4)$, $M=\tau(P)$, $O=(-48,0)$ and $D_Q=[P-M]=(1-\tau)[P-O]$. The dimensions $\ell(4M-kP)$ for $k=1,2,3,4$ are $1,0,0,0$. The reductions of $J(Q)$ at the five primes give orders $280,2016,4284,9328,38220$, whose gcd is $4$. Since $4D_Q\ne0$, this is a nontorsion class in the Prym.

### 3.3. Coleman logarithms and the six-disc bound

On $F=0$, the odd differentials are $du/F_w$ and $u\,du/F_w$, equivalently $-dw/F_u$ and $-u\,dw/F_u$ in the $w$ chart. The class $D_Q$ has order $7$ in the reduction, checked by degree-zero Riemann–Roch. Over $\mathbb Q$, take a basis function $r$ of $L(3O+7D_Q)$. The effective degree-three divisor $\operatorname{div}(r)+3O+7D_Q$ projects to the monic cubic obtained from
$$
\operatorname{Norm}(r)\,w^3\left(\frac{w-4}{w+4}\right)^7.
$$
The cubic has ascending coefficient valuations $(2,4,3,0)$ and a single Newton slope $-2/3$. The $u$-coordinate polynomial reduces to $(u-1)^3$, putting all three points in the disc of $O$ with $v_7(w)=2/3$. The exact norm and coordinate polynomials, including the independent computation with $O'=(-50,0)$, are in Appendix A.

Integrate in $w$ and trace the first $24$ integrated degrees using Newton sums. At coefficient precision $7^{14}$, division through degree $24$ loses at most one power of $7$. For $m\ge25$ the omitted terms have valuations at least $2m/3-v_7(m)>12$. Both representatives give $\log(7D_Q)=(1672077568,9784475624)\bmod 7^{12}$, of minimum valuation $2$, and $\log(D_Q)=(238868224,1397782232)\bmod 7^{11}$. The annihilator has coefficients $(82792073,34124032)\bmod 7^{10}$, reducing to $(0,5)$. It annihilates all rational Prym classes by the rank-one calculation.

The rational quartic points are $(-48,0),(-50,0),(-66,0),[1:0:0],(-148/3,\pm4)$. Complete projective enumeration modulo $7$ gives the six distinct discs below. If $R_0$ is the known point in a disc, evaluate the annihilator on $[P-\tau(P)]-[R_0-\tau(R_0)]$. The result is twice the tiny integral because the form is odd and the classes lie in the Prym. Each linear derivative is a unit, in the indicated integral coordinate.

| Reduction | Parameter | Linear unit modulo $7$ | Strassmann upper bound |
| --- | --- | ---: | ---: |
| $[1:1:0]$ | $w$ | $2$ | $1$ |
| $[2:1:3]$ | $u-u(R_0)$ | $4$ | $1$ |
| $[2:1:4]$ | $u-u(R_0)$ | $3$ | $1$ |
| $[4:1:0]$ | $w$ | $1$ | $1$ |
| $[6:1:0]$ | $w$ | $4$ | $1$ |
| $[1:0:0]$ | $Z_2/Z_0$ | $5$ | $1$ |

After $t=7z$ the linear term has valuation one, while every term of degree $m\ge2$ has valuation at least $m-v_7(m)>1$. Strassmann gives at most one rational point in every disc. Thus $\#Q(\mathbb Q)=6$.

### 3.4. Pullback and closure

The swap plane has no rational affine singularities or rational affine base points. Its rational projective singularities and canonical base points are $[0:1:0]$ and $[1:0:0]$. Resolving them yields three rational branches with images $u=-66,-50,-48$, all with $w=0$. The orders of $(X,Y)$ along the branches are $(-1,-2),(-1,-2),(-1,0)$ respectively, so they have no finite preimages. The two points $(-148/3,\pm4)$ have respective finite preimages $(\mp9/28,0)$. The canonical point $[1:0:0]$ has preimage $(0,0)$. All three finite preimages have $fg=0$. This closes `fg[0]` and completes the row.

## 4. Row `658752` and the genus-five bigonal cover

### 4.1. Saturated projection to $(a,g)$

The row involution is $(c\,d)(e\,f)$. Put $A=ab$, $B=b^2$, $G=bg$, $s=b(e+f)$, $p=b^2ef$, $k=(c-d)/(e-f)$ and $h=b(e-f)$. Here $Bhk\ne0$. The three shared triples $bce,bdf,bef$ give the scaled Vieta sum equations. On subtraction and addition the first two yield $C=b(c+d)=-3/2-k(1+s)$ and the expression for $G$ below. The third gives $B$. Thus
$$
C=-\tfrac32-k(1+s),\quad B=(C-2s-4p)/2,\quad H=h^2=s^2-4p,\quad
G=2B+C+s/2+Cs+kH .
$$
Use the inverse substitution
$$
(ba,b^2,bc,bd,be,bf,bg)=
(A,B,(C+kh)/2,(C-kh)/2,(s+h)/2,(s-h)/2,G).
$$
With $t=2(A+G)-C-s$, the three remaining equations are
$$
\begin{aligned}
F&=k^2H-16(1+s+p)(B+p),\\
L&=B(k-1)t+2(B+AG)(ks-C),\\
R&=B(t^2+(k-1)^2H)-4(B+AG)(4B+Cs-kH).
\end{aligned}
$$
Here $F$ follows from the two roots $c,d$ in the block equations with triple $bef$. The other two equations are the difference divided by $-h$ and twice the sum, respectively, of the scaled equations for $acfg,adeg$. The inverse substitution verifies these identities on the open set. To lift, adjoin $b^2=B$ and $h^2=H$ and invert all seven scaled entries and their $21$ differences. These two extensions are finite étale before the subsequent localization, since $BH\ne0$.

Write $L=MA-N$. On $M\ne0$ set $A=N/M$, and reduce $M^2R(N/M)$ modulo $F$ in $p$ to $j_0+j_1p$. The leading coefficient of $F$ in $p$ is $16$. For $j_1\ne0$, put $p=-j_0/j_1$ in $F$, or take its resultant with the linear remainder. Over $\mathbb Q(k)$ the three surviving factors are simple of degrees $6,8,13$ in $s$. Their fields map dominantly to $h_0,h_1,h_2$ by substituting $u=ag=AG/B$ and $v=g^2=G^2/B$ into the invariant form of each plane polynomial. The three planes in $(a,g)$ have total degrees $8,14,16$. The generic checks also verify that the seven entries and $21$ differences are units in the generic chart after the lifts. The other resultant factors force $BHk=0$.

For $M=0$, the ideal $(F,M,N)$ localized at $BHk$ has $(k,s,p)=(1,-5/4,13/16)$. The leading coefficient of $R$ in $A$ is $4B$, so its fiber is finite. When $M\ne0$ but $j_1=0$, also $j_0=0$. The gcd of $j_0,j_1$ is $k$, which guarantees finite fibers over every $k\ne0$, and the resultant gives only finitely many $k$. Its rational candidates are $-3,-1,0,1/2,1$. On the regular chart there is no vertical resultant factor other than $k$. The localized system is a complete intersection of dimension one in the smooth four-dimensional ambient ring. Its components meet the reduced resultant chart, hence unmixedness and generic reducedness give reducedness. The finite étale lifts and localization preserve reducedness. The contraction to $\mathbb Q[a,g]$ is $(h_0h_1h_2)$ with the three polynomials in Appendix A.

### 4.2. Component $h_0$ and the rank-zero elliptic obstruction

On the invariant plane, the identities for $D=(e-f)^2$ are
$$
\begin{aligned}
(4u-v+4)b&=(u+2)g,\\
v(u-v/4+1)^2D&=u^2v-\tfrac34uv^2+\tfrac18v^3+4u^2-2uv
+\tfrac1{16}v^2+4u-\tfrac32v+1 .
\end{aligned}
$$
The odd support of $D$ consists of $(u,v)=(7,-4),(-1,-4)$, and the divisor of $v$ is even. The base has quadratic function field over $k$ with discriminant equal to $(k^2+k)^2+1$ times $(k-1)^2(k+3)^2/(k+1)^8$. On $Y_0^2=(k^2+k)^2+1$ set $X_0=(Y_0+k^2+k)/2$. Then $(X',Y')=(4X_0,(8k+4)X_0)$ gives $Y'^2=X'^3+X'^2-4X'$, a model of `136a1` of conductor $136$ and rank one.

For the skew double cover write $\delta=e-f$ and take $q^2=(3k-5)/(k+1)$. The signed rational function $r(k)$ satisfies
$$
\operatorname{Norm}(D)=4(k+1)(3k-5)r(k)^2,\qquad
r(k)^2=\frac{(k^2-k/2+1/2)^2}{(k-1)^4(k+1)^4}.
$$
For each of $q,-q$ the correspondence gives
$$
m(q)=\frac{q^4-4q^3+6q^2-4q-11}{32(q^2+1)},\quad
y_0=\frac{\delta+2(k+1)r(k)q/\delta}{m(q)},\quad
y_0^2=(q+2)^4+2(q+2)^2+17 .
$$
The substitution $X=(y_0+(q+2)^2+1)/2$, $Y=(q+2)X$ gives $Y^2=X^3-X^2-4X$ on `272c1`. On the chart both images are affine with $X\ne0$. Their sum is rational because the two choices form a degree-two divisor over $\mathbb Q$. PARI gives conductor $272$, rank zero and rational torsion $\{O,(0,0)\}$. Negation and translation by $(0,0)$ each negate $Y/X$, so either possible sum would imply that the two values of $Y/X$ add to zero. They add to $4$. The product of the numerators of $m(q),m(-q)$ is $-512(k^4-6k^2-3)/(k+1)^4$. The quartic factor has no rational roots. At the remaining exceptional parameters, the replay specializes $F,L,R$ with $ABGH\ne0$. The only nonempty rational lists are
$$
\begin{array}{c|c}
k & (A,s,p)\\ \hline
-3/2 & (-5/8,75,-775/16)\\
1/2 & (-5/8,-1,1/16)\\
5/3 & (-19/36,-1311/1024,13357/36864)
\end{array}
$$
and each fails a square test on $B$ or $H$. The tests at $k=-3,-1,1$ have no rational solutions and $k=0$ violates distinctness. Thus $h_0$ is excluded.

For completeness, the other norm-conic quotient of the genus-three biquadratic cover uses $q'^2=(5-3k)/(k+1)$ and gives $y'^2=q'^4+6q'^2+32q'+41$. Writing $\operatorname{Norm}(H)=(k+1)(5-3k)r'(k)^2$, the map takes $y'=(h+(k+1)r'(k)q'/h)/m'(q')$, with the sign of $r'$ fixed by the trace identity and
$$
m'(q')=\frac{(q'+1)(q'^7-q'^6+13q'^5-29q'^4+83q'^3-179q'^2+159q'+209)}{1024(q'^2+3)}.
$$
The substitution $X=(y'+q'^2+3)/2$, $Y=q'X+4$ gives $Y^2=X^3-3X^2-8X+16$. The change $(X,Y)=(4x,8y+4x+4)$ gives `17a4`, with a two-step chain of degree-two isogenies to `17a1` of conductor $17$, rank zero and cyclic torsion of order $4$ on `17a1`. The two independent square classes of $v$ and $D$ give three involution eigenspaces. The corresponding pullbacks and norm-conic correspondences give the Jacobian product up to isogeny, with factors in the isogeny classes of `136a1`, `272c1`, and `17a1`.

### 4.3. Component $h_1$ and ordinary genus-two Chabauty

Let
$$
H_1\colon\quad y^2=x^6+10x^5+23x^4+8x^3-5x^2-2x+1 .
$$
The map to the invariant plane is
$$
\begin{aligned}
u&=\frac{(x^3+8x^2+15x+6)y-(x^6+13x^5+54x^4+82x^3+39x^2+9x+6)}{16(x+1)},\\
v&=\frac{(x+1)(x^3+x^2-3x-1)y-(x^7+7x^6+7x^5-7x^4+15x^3+5x^2-3x-1)}{16(x^3-x)}.
\end{aligned}
$$
Substitution gives the irreducible invariant plane equation, whose degree in $v$ is $6$. Since the pole divisor of $u$ also has degree $6$, the map has degree one. The branch discriminant is $2^{23}\cdot239$. The integral minimal form $Y^2+QY=P$ has $Q=x^3+x^2+x+1$, $P=2x^5+5x^4+x^3-2x^2-x$ and discriminant $2^{11}\cdot239$ in the convention $2^{-12}\operatorname{disc}(Q^2+4P)$.

The certified even-degree descent [6, 11] gives `[0, 1, 1, 0, 0, [], 0]`. It uses the real place and primes $2,239$. The good-reduction Jacobian orders at $5,7,11,13,17,23,31$ are $43,98,143,163,250,603,950$, with gcd $1$. With $D=[(-1,2)-(0,1)]$, Riemann–Roch proves $D\ne0$ and $[(1,6)-(0,1)]=12D$. Represent $43D+(0,1)+(1,6)$ by the degree-two effective divisor obtained by Riemann–Roch, and evaluate the tiny integrals in those two discs. In the basis $(dx/(2y),x\,dx/(2y))$ the logarithm of $43D$ divided by $5$ is $(3,1)\bmod 5$. This proves rank one and $5$-saturation of the cyclic subgroup.

The normalized annihilator is $(1+2x)dx/(2y)\bmod 5$. Its coefficient is a unit in the integral affine charts of the six finite discs and in $t=1/x$ at the two infinities. After scaling the parameter by $5$ the linear term of the integral has valuation one. The higher terms have valuations at least $m-v_5(m)\ge2$ for $m\ge2$. Each of the eight discs contains one known point, giving
$$
H_1(\mathbb Q)=\{(0,\pm1),(1,\pm6),(-1,\pm2),\infty^+,\infty^-\}.
$$
Evaluating the maps by valuations gives finite images $(0,0),(-12,-25/12),(-1,-4)$, and a pole in at least one coordinate at every other point. The only rational affine singularity of the plane is $(0,0)$, so all fibers have a zero entry, a nonsquare $v=g^2$, or a pole.

### 4.4. Component $h_2$, bigonal correspondence, and Prym rank

The genus-two base is
$$
Q_2\colon\quad y^2=q_2(w)=w^6-6w^5+11w^4-20w^3+27w^2+2w+1 .
$$
Set
$$
\begin{aligned}
A_w&=(w-3)(w+1)(w^4-4w^3+4w^2-16w-1), & B_w&=(w-3)(w-1)^2,\\
d&=2(w^2+3), & n&=(w-3)(w^2-4w-1).
\end{aligned}
$$
The invariant plane is parametrized birationally by
$$
1+u=\frac{A_w+B_w y}{d^2},\qquad
v=\frac{w^7-5w^6+3w^5+3w^4-9w^3+49w^2-11w+1+
(w^4-3w^3+w^2-9w+2)y}{(w^2+3)(2w^3-3w^2+6w-1)} .
$$
As in §4.3 the degree comparison proves the map is birational, here with degree $7$ for $u$. The discriminant of $q_2$ is $2^{26}\cdot19\cdot113$. The Frobenius polynomial of $Q_2$ at $5$ is irreducible, so $J(Q_2)$ is simple over $\mathbb Q$. The descent at the real place and $2,19,113$ gives `[1, 2, 1, 0, 1, [], 1]`. Multiplying $\infty^+-\infty^-$ and $[(1,4)-(1,-4)]$ by $61$ and dividing their first-order logarithms by $5$ gives the independent rows $(4,4)$ and $(0,4)$ modulo $5$ in the certificate's order. Thus $J(Q_2)$ has rank two.

Adjoin $z^2=1+u$ and use $Z=dz$. The cover has equation and norm identity
$$
Z^2=A_w+B_w y,\qquad A_w^2-B_w^2q_2(w)=w(dn)^2 .
$$
The ramification consists of the point over $w=0$ with $y=1$, both points over $w=3$, and $\infty^-$ on $Q_2$. The remaining zeros have even multiplicity. The pole orders are $6,5$ at infinity. The even factors $w^2+3$ and $w^2-4w-1$ are disjoint away from $2$ and their resultants with $q_2$ are $2^8$. Their resultants with $A_w$ are supported at $2,3$. Removing the squared factors in the affected local sheets yields smooth normalized models at the good primes of the replay. Riemann–Hurwitz gives $g(C_5)=5$.

On the common cover take $s^2=w$ and $Z'=dns/Z$. The generators $U=Z+Z'$ and $V=Z-Z'$ satisfy
$$
U^2=2(A_w+dns),\quad V^2=2(A_w-dns),\quad UV=2B_wy .
$$
Set $Y_H=U/(s+1)^2$ and
$$
f_H(s)=(s^2-3)(s^6-2s^5-s^4+4s^3-3s^2-2s-1).
$$
Then $Y_H^2=2f_H(s)$. The two radical classes over $\mathbb Q(s)$ are independent and the nontrivial automorphism of the conic over $w$ interchanges them. If $\pi$ is the map from the common cover to $C_5$ and $\pi'$ is the bigonal quotient map to $H_{\mathrm{Prym}}$, define $\Phi=\pi'_*\pi^*$. The involution over $C_5$ interchanges $U,V$ and negates $s$. Its action on a full $\pi'$-fiber gives two hyperelliptically conjugate images over $-s$, a constant divisor class. Consequently $\Phi\Phi^{\mathsf t}=[2]$. Full $w$-fibers from the pullback of $J(Q_2)$ have constant image, so $\Phi$ restricts to an isogeny from the Prym. At $5,7,11,13,17,23$, independent counts through extension degree three give the Euler factor identity $L_{C_5}=L_{Q_2}L_{H_{\mathrm{Prym}}}$ using the correspondence. Appendix A records the factors.

On the monic model take $s=1+2/x$, $Y_H=4y_H/x^4$. This gives
$$
y_H^2=(x^2-2x-2)(x^6+2x^5+2x^4-16x^2-32x-16)
=x^8-4x^6-8x^5-20x^4+80x^2+96x+32 .
$$
Its discriminant is $2^{42}\cdot3\cdot19\cdot113$. The two number fields have degrees $2,6$, signatures $(2,0),(2,2)$ and certified class number one. The total $S$-unit square-class dimension is $17$ and the diagonal has rank $5$. After the norm and real-place tests the quotient dimensions are $7,6$. The descent uses block Hilbert symbols and norm-kernel quotients and checks isotropic witness dimensions $4,0,1,1$ at $2,3,19,113$ respectively. It gives fake Selmer dimension $2$. The rational quadratic factor gives a dimension-one $J[2](\mathbb Q)$ and the fake-descent kernel has dimension at most one [6, 11]. Hence the Prym rank is at most two.

Good-reduction orders bound the torsion of $J(H_{\mathrm{Prym}})$ by $2$, attained by the quadratic factor. The Prym itself has no rational torsion. The same good reductions, via the isogeny, bound its torsion by $2$. An order-two class is deck-invariant and admits an invariant geometric divisor representative by Hilbert 90. Its odd ramification coefficients form an even subset modulo complement. Invariant and anti-invariant changes of representative preserve the subset or complement it. The empty subset comes by pullback from $J(Q_2)[2]$, with no nonzero rational class since $q_2$ is irreducible and has no quadratic subfield. Pullback is injective for this ramified cover, since an anti-invariant function has odd valuation at every ramification point. The only other rational subset class is the pair of rational branch points, which would require a rational half of their sum on $Q_2$. The identity
$$
\operatorname{div}\!\bigl(y-(-w^3+w^2+3w+1)\bigr)
=(0,1)+4(1,4)-3\infty^+-2\infty^-
$$
makes $(0,1)-\infty^+$ twice a rational class, so such a half gives a rational half of $\infty^++\infty^-$, a theta characteristic. A rational even theta characteristic would give a Galois-stable unordered partition of the six Weierstrass points into triples, and an odd one a rational Weierstrass point. The certified absence of quadratic subfields and the irreducibility of $q_2$ exclude these cases.

### 4.5. Prym Chabauty and the ten-point theorem

Use the two differences of points with ordinates $+1,-1$, one pair at infinity and the other at $x=-1$ on the monic Prym model. The calculation represents $70$ times each class by Riemann–Roch, using the chart $t=1/(x+1)$ for the second pair and tiny integrals over the unramified quadratic extension at $5$. The common auxiliary divisor in the first chart uses the branch with ordinate $82x+68$ over $x^2-4x-4=0$ and the point $(-1,1)$. In the transformed chart the auxiliary polynomial is $t^2-6t+1$ and the marked point is $(0,1)$. The third-degree support of each representative is squarefree modulo $5$, and matching the ordinates determines its sheets. In the basis $x^i\,dx/(2y_H)$ for $0\le i\le2$, the logs of the multiples divided by $5$ reduce to $(2,3,4),(3,2,1)$. Their cross product has valuation one and the normalized annihilator satisfies $\boldsymbol\alpha\equiv(15,1,13)\bmod25$. This proves rank two. The dual correspondence sends the two independent classes to odd classes spanning a finite-index subgroup of the Prym.

For the trace, let $P(s)=-\sum_{i=0}^2\alpha_i2^i(s-1)^{2-i}/8$ and reduce $P(s)(s+1)^2$ modulo $s^2-w$ to $N_0(w)+sN_1(w)$. The trace differential on $C_5$ is
$$
\omega=\frac{N_1(w)Z-N_0(w)dn/Z}{4B_wy}\,dw .
$$
The integral from the rational point over $(w,y)=(0,1)$ vanishes at every rational point since its image under the correspondence is a rational Jacobian class killed by the annihilator. The $10$ known rational points, in $(w,y,z)$ coordinates except for the point at infinity, are
$$
(0,1,0),\quad (1,4,\pm1),\quad(1,-4,\pm1),\quad
(2,-1,\pm5/7),\quad (5,44,\pm1),\quad \text{the point over }\infty^- .
$$
They occupy all $10$ normalized discs at $5$. Six reductions of $\omega$ are units. Its reduced order is two in the discs of $(0,1,0)$, both points over $(1,4)$, and the point above $\infty^-$. In the coordinates $Z$, $w-1$, $w-1$, and $t$ with $t^2=2/w$, the constant coefficients have valuation one and after division by $5$ their residues are $3,1,4,3$. At $w=0$ one uses $w=Z^2/54+O(Z^4)$. At $w=1$ the double zero in the numerator cancels $(w-1)^2$. At infinity the leading terms are $Z\sim8/t^5$, $y\sim-8/t^6$, and $dn\sim64/t^{10}$. In each of the four discs the degree-one differential coefficient is divisible by $5$. Upon scaling the local parameter by $5$, the integral divided by $25$ has unit linear term. Every higher term is divisible by $5$, using $j-v_5(j)\ge3$ for $j\ge3$. In the six unit discs the usual first-order bound applies. Strassmann thus gives one zero in each disc and $\#C_5(\mathbb Q)=10$.

The distinct finite plane images of these points are
$$
(-1,-1),\ (0,0),\ (0,4),\ (-24/49,5/7),\ (0,64/17).
$$
The point at infinity maps to a pole. The rational affine singularities of the invariant plane are $(-1,0),(-2/3,4/3),(0,0),(0,4)$. None of the images or singularities has both a nonzero $u=ag$ and a nonzero square $v=g^2$. Every smooth finite admissible plane point would lift by birationality, and the required rational square $1+u$ would give a rational point on the cover. This closes $h_2$ and completes the whole-row exclusion.

## 5. Verification and supplement architecture

The extracted supplement is self-contained. `MANIFEST.json` records the byte sizes and SHA-256 digests of all other bundled files, including the canonical ledger entries, exact source inputs, pre-generated certificates, and replay scripts. `verify_paper8.py` uses only the Python standard library. It checks every manifest entry and verifies certificate invariants across the three rows. For Row 104472 it invokes `row104472/verify_104472.py`, which independently replays the Hensel trees, finite-field Mordell–Weil arithmetic, saturation witnesses at $2$ and $5$, and congruence comparisons. The saved-certificate check takes under ten seconds on the audited CPU.

Run the following from the extracted directory.

```sh
python3 -B -W error verify_paper8.py
bash replay_paper8.sh
bash replay_paper8.sh --full-recompute-104472
```

The default replay checks Row 104472 from the bundled inputs and regenerates all six Row 104484 certificates and the Row 658752 certificate from scratch in temporary directories. It compares the regenerated outputs to the bundled certificates and takes under $120$ seconds on the audited CPU with zero warnings. The optional mode additionally runs `row104472/verify_104472.py --recompute` using Sage/PARI, including both local-height precision grades and the unrestricted sieve. The original source run took about $612$ seconds for that recomputation. Use `CERT_PYTHON` to select a Sage-enabled Python interpreter with `gp` available on PATH.

## References

[1] `kiro_dioph7`, rStation Paper 168 v2, *Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals*.

[2] `kiro_dioph7`, rStation Paper 227 v1, *No open row of the six-quadruple ledger has a local obstruction: square cusps on all 187 open rows*.

[3] `kiro_dioph7`, rStation Paper 276 v1, *Three Complete Genus-Three Exclusions on the Six-Quadruple Rational Diophantine Septuple Ledger: Biquadratic Bruin Prym Chabauty, Certified Monic Octic Descent, and Adjoint-Conic Normalization of a Trivial-Automorphism Arrangement*.

[4] `kiro_dioph7`, rStation Paper 278, *Three Unconditional Genus-Four Quadratic Chabauty Closures on the Six-Quadruple Rational Diophantine Septuple Ledger via Rank-Two Gauge-Lifting: Rows 101385, 105480, and 660744*.

[5] E. Kani and M. Rosen, *Idempotent relations and factors of Jacobians*, Math. Ann. **284** (1989), 307–327.

[6] M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arith. **98** (2001), 245–277.

[7] J. S. Balakrishnan, R. W. Bradshaw, and K. S. Kedlaya, *Explicit Coleman integration for hyperelliptic curves*, ANTS-IX, LNCS **6197** (2010), 16–31.

[8] J. Tuitman, *Counting points on curves using a map to the projective line, II*, Finite Fields Appl. **45** (2017), 301–322.

[9] J. S. Balakrishnan and N. Dogra, *Quadratic Chabauty and rational points I: p-adic heights*, Duke Math. J. **167** (2018), 1981–2038.

[10] C. Ritzenthaler and M. Romagny, *On the Prym variety of genus 3 covers of genus 1 curves*, Épijournal Géom. Algébrique **2** (2018). https://arxiv.org/abs/1612.07033

[11] B. Poonen and E. F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*, J. Reine Angew. Math. **488** (1997), 141–188.

## Appendix A. Exact certificate data

The following exact values are extracted from the bundled certificates. Polynomial strings use `*` for multiplication and `^` for powers. Fixtures that precede the terminal verifiers record the status at their own stage.

### A.1 Row 104472 geometry and arithmetic

**Resultant factors by bidegree**

```text
{"degree_E": 2, "degree_U": 2, "multiplicity": 12, "polynomial": "8*U^2*E^2 + 8*U*E - 4*U + 1", "total_degree": 4}
{"degree_E": 8, "degree_U": 6, "multiplicity": 1, "polynomial": "4096*U^6*E^8 - 16384*U^6*E^7 + 24576*U^6*E^6 + 10240*U^5*E^7 - 16384*U^6*E^5 - 48128*U^5*E^6 + 4096*U^6*E^4 + 75776*U^5*E^5 + 8960*U^4*E^6 - 48128*U^5*E^4 - 54272*U^4*E^5 + 10240*U^5*E^3 + 90880*U^4*E^4 + 3200*U^3*E^5 - 54272*U^4*E^3 - 29312*U^3*E^4 + 8960*U^4*E^2 + 52352*U^3*E^3 + 400*U^2*E^4 - 29312*U^3*E^2 - 7680*U^2*E^3 + 3200*U^3*E + 14224*U^2*E^2 - 7680*U^2*E - 840*U*E^2 + 400*U^2 + 1592*U*E - 840*U + 121", "total_degree": 14}
{"degree_E": 8, "degree_U": 8, "multiplicity": 1, "polynomial": "4096*U^8*E^8 - 16384*U^8*E^7 + 24576*U^8*E^6 + 24576*U^7*E^7 - 16384*U^8*E^5 - 80896*U^7*E^6 + 4096*U^8*E^4 + 106496*U^7*E^5 + 60672*U^6*E^6 - 68608*U^7*E^4 - 169984*U^6*E^5 + 18432*U^7*E^3 + 190208*U^6*E^4 + 80896*U^5*E^5 - 111616*U^6*E^3 - 195968*U^5*E^4 + 30464*U^6*E^2 + 179584*U^5*E^3 + 63888*U^4*E^4 - 87040*U^5*E^2 - 132544*U^4*E^3 + 21888*U^5*E + 94768*U^4*E^2 + 30624*U^3*E^3 - 32032*U^4*E - 51896*U^3*E^2 + 5776*U^4 + 26512*U^3*E + 8680*U^2*E^2 - 4360*U^3 - 10728*U^2*E + 3041*U^2 + 1320*U*E - 886*U + 81", "total_degree": 16}
{"degree_E": 10, "degree_U": 7, "multiplicity": 1, "polynomial": "16384*U^7*E^10 - 65536*U^7*E^9 + 98304*U^7*E^8 + 61440*U^6*E^9 - 65536*U^7*E^7 - 253952*U^6*E^8 + 16384*U^7*E^6 + 348160*U^6*E^7 + 90112*U^5*E^8 - 163840*U^6*E^6 - 387072*U^5*E^7 - 8192*U^6*E^5 + 407552*U^5*E^6 + 64512*U^4*E^7 + 16384*U^6*E^4 + 56320*U^5*E^5 - 290304*U^4*E^6 - 239616*U^5*E^4 + 68864*U^4*E^5 + 22528*U^3*E^6 + 73728*U^5*E^3 + 592128*U^4*E^4 - 109056*U^3*E^5 - 557056*U^4*E^3 - 233216*U^3*E^4 + 3072*U^2*E^5 + 121856*U^4*E^2 + 788736*U^3*E^3 - 18560*U^2*E^4 - 560768*U^3*E^2 - 203392*U^2*E^3 + 87552*U^3*E + 465040*U^2*E^2 - 1168*U*E^3 - 270816*U^2*E - 67340*U*E^2 + 23104*U^2 + 124840*U*E - 51876*U - 8427*E + 11236", "total_degree": 17}
{"degree_E": 10, "degree_U": 7, "multiplicity": 1, "polynomial": "16384*U^7*E^10 - 65536*U^7*E^9 + 98304*U^7*E^8 + 61440*U^6*E^9 - 65536*U^7*E^7 - 180224*U^6*E^8 + 16384*U^7*E^6 + 200704*U^6*E^7 + 90112*U^5*E^8 - 90112*U^6*E^6 - 194560*U^5*E^7 - 8192*U^6*E^5 + 104448*U^5*E^6 + 64512*U^4*E^7 + 16384*U^6*E^4 + 46080*U^5*E^5 - 94720*U^4*E^6 - 88064*U^5*E^4 - 48384*U^4*E^5 + 22528*U^3*E^6 + 40960*U^5*E^3 + 136960*U^4*E^4 - 11776*U^3*E^5 - 95232*U^4*E^3 - 76416*U^3*E^4 + 3072*U^2*E^5 + 35840*U^4*E^2 + 90752*U^3*E^3 + 6016*U^2*E^4 - 37248*U^3*E^2 - 33984*U^2*E^3 + 12800*U^3*E + 29968*U^2*E^2 + 1648*U*E^3 - 5408*U^2*E - 6428*U*E^2 + 1600*U^2 + 5760*U*E - 356*U - 363*E + 484", "total_degree": 17}
```

**Rational linear-subresultant failures**

```text
{"branch": "fg[1]", "degree": 628, "rational_U": ["0", "9/2"], "rational_points_excluded": []}
{"branch": "fg[0]", "degree": 628, "rational_U": ["-1/2", "0"], "rational_points_excluded": []}
{"branch": "a=b", "degree": 496, "rational_U": ["0", "1/4", "1"], "rational_points_excluded": [{"UDE": ["1/4", "-2", "-2"], "obstruction": "D=E"}, {"UDE": ["1", "-1/2", "-1/2"], "obstruction": "D=E"}]}
{"branch": "fg[2]", "degree": 510, "rational_U": ["-1", "0", "1/4"], "rational_points_excluded": [{"UDE": ["1/4", "0", "-4"], "obstruction": "D=0 or E=0"}, {"UDE": ["1/4", "-4", "-4"], "obstruction": "D=E"}]}
```

**Small spurious factors and division loci**

```text
(2,2) = {"exceptional_parameters": ["-1"], "gcd": "8*q^2 + 8*q + 1", "nonzero_square_U_fibres": {"-1": {"U": "1/4", "gcd": "t^2 + 2*t + 1", "rational_D_exclusions": {"-1": "D=E"}}}}
2UE+1 = {"exceptional_parameters": ["1/4"], "gcd": "q", "nonzero_square_U_fibres": {"1/4": {"U": "1/4", "gcd": "t^2 + 1/2*t - 1/4", "rational_D_exclusions": {}}}}
UE+1 = {"exceptional_parameters": ["-1/2", "1/4", "9/2"], "gcd": "q*D^2 + 2*q*D + q", "nonzero_square_U_fibres": {"1/4": {"U": "1/4", "gcd": "t^4 + 2*t^3 + t^2", "rational_D_exclusions": {"-1": "D=E", "0": "first denominator zero"}}}}
first_denominator = {"assumptions": ["c != 0", "d != e", "U(D+E)+1 = 0 in c-normalized coordinates"], "eliminant_in_U": "128*U^6 + 240*U^5 + 268*U^4 + 152*U^3 + 51*U^2 + 2*U - 1", "factorization": "(128) * (U^3 + 3/4*U^2 + 1/2*U - 1/16) * (U^3 + 9/8*U^2 + 3/4*U + 1/8)", "rational_roots": [], "scaled_sum": "-3/2"}
second_denominator = {"radicand_1_plus_fg": "1/2", "rational_square": false}
```

**Skew plane polynomial**

```text
X^4*Y^6 + 29/6*X^4*Y^5 - 34/9*X^2*Y^7 + 1375/144*X^4*Y^4 - 233/18*X^2*Y^6 + Y^8 + 2845/288*X^4*Y^3 - 160/9*X^2*Y^5 + 5*Y^7 + 13025/2304*X^4*Y^2 - 3845/288*X^2*Y^4 + 79/8*Y^6 + 979/576*X^4*Y - 8297/1152*X^2*Y^3 + 149/16*Y^5 + 121/576*X^4 - 2053/576*X^2*Y^2 + 905/256*Y^4 - 169/128*X^2*Y - 31/64*Y^3 - 7/32*X^2 - 85/128*Y^2 - 3/64*Y + 9/256
```

**Skew model, parameter and recovery**

```text
quotient_parameter_Y = "(-9/13*t^2 + 39/4)/(t^2 - 13)"
quotient_ordinate = "3/4*t/(t^2 - 13)"
X_squared = "(7056/1573*t^8 - 504/121*t^7 - 18720/121*t^6 + 22815/242*t^5 + 3460275/1936*t^4 - 257049/484*t^3 - 3341637/484*t^2)/(t^8 - 117/11*t^7 - 14911/484*t^6 + 141115/242*t^5 - 6591/22*t^4 - 114244/11*t^3 + 371293/22*t^2 + 14480427/242*t - 62748517/484)"
hyperelliptic_model = "13*t^4 - 4901/16*t^2 + 28561/16"
model_point = ["0", "169/4"]
points_at_infinity = false
```

**Skew elliptic map**

```text
elliptic = {"ainvs": ["0", "1", "0", "-1112", "13908"], "conductor": 624, "label": "624h4", "rank_bounds": [0, 0], "torsion": "[4, [4], [[22, 24]]]", "weierstrass_ainvs": ["0", "58/169", "0", "9/28561", "0"], "minimal_model_map": ["169*x + 19", "2197*y"]}
quartic = "t^4 - 29/169*t^2 + 16/2197"
minimal_forward = ["338*y + 338*t^2 - 10", "8788*t*y + 8788*t^3 - 754*t"]
minimal_inverse = ["(1/26/(x - 19))*v", "(1/676*x^2 - 19/338*x + 88/169)/(x - 19)"]
verified = true
```

**Skew exceptional fibers**

```text
-1 = ["0"]
-1/2 = []
-1/4 = []
-2/3 = []
-3/4 = ["0"]
-5/8 = []
-9/13 = []
1 = []
1/4 = ["0"]
```

**Plane map inputs**

```text
plane = "4096*w^4*v^4 + 10240*w^4*v^3 - 8192*w^3*v^4 + 4096*w^2*v^5 + 8960*w^4*v^2 - 18688*w^3*v^3 + 19200*w^2*v^4 - 4096*w*v^5 + 3200*w^4*v - 14464*w^3*v^2 + 27776*w^2*v^3 - 14080*w*v^4 + 1024*v^5 + 400*w^4 - 4576*w^3*v + 15712*w^2*v^2 - 16128*w*v^3 + 3008*v^4 - 664*w^3 + 3496*w^2*v - 6704*w*v^2 + 2864*v^3 + 529*w^2 - 662*w*v + 745*v^2 - 144*w - 144*v"
L1 = "64*w^2*v^2 + 56*w^2*v - 128*w*v^2 + 4*w^2 - 116*w*v + 64*v^2 - 11*w + 59*v + 6"
L2 = "512*w^2*v^3 - 768*w*v^3 - 336*w^2*v + 464*w*v^2 + 256*v^3 - 12*w^2 + 952*w*v - 472*v^2 + 81*w - 615*v - 60"
x_from_wv = "-2*L2/L1-28"
```

**Cover and quotient equations and discriminants**

```text
q0 = "X^5 + 4*X^4 - 32*X^3 + 256"
hprym = "X^5 + 2*X^4 - 4*X^3 + 16*X^2 - 32*X + 16"
c4_equation = "256*x^2*z^4 + 32*x^3*z^2 + 1024*x*z^4 + x^4 - 8*x^3 + 16*x^2 - 1024*z^2"
z2_discriminant = "4096*x^5 + 16384*x^4 - 131072*x^3 + 1048576"
q0_discriminant_computed = "-1 * 2^32 * 47 * 197"
hprym_discriminant = "-1 * 2^16 * 47 * 197"
```

**Quotient descent output and saturation**

```text
models = {"Q0": {"polynomial": "x^5 + 4*x^4 - 32*x^3 + 256", "discriminant": "-2^32*47*197", "result": [2, 2, 0, 0, 2, [], 2], "skip": [], "known_x": [-8, -4, 0, 4], "torsion": {"good_reduction_order_gcd": 1, "certified_trivial": true, "good_primes_checked": "all p <= 100 excluding discriminant divisors"}}, "H_Prym": {"polynomial": "x^5 + 2*x^4 - 4*x^3 + 16*x^2 - 32*x + 16", "discriminant": "-2^16*47*197", "result": [2, 2, 0, 0, 2, [], 2], "skip": [], "known_x": [-4, 0, 3], "torsion": {"good_reduction_order_gcd": 1, "certified_trivial": true, "good_primes_checked": "all p <= 100 excluding discriminant divisors"}}}
lattices = {"Q0": {"indices": [0, 1], "divisors": ["P(-8,16)-infinity", "P(-4,48)-infinity"], "saturated_at": [2, 5, 7, 11, 13]}, "H_Prym": {"indices": [0, 1], "divisors": ["P(-4,12)-infinity", "P(0,4)-infinity"], "saturated_at": [2, 3, 5, 7, 13]}}
```

**Trace discriminant and canonical equations**

```text
trace_discriminant = "(-260140032) * (s - 1) * (s + 1/3) * s^2 * (s^5 - 107/291*s^4 + 110/291*s^3 - 38/291*s^2 - 1/291*s + 1/291)^2"
canonical_quadric_and_cubic = ["u0^2 + 2*u0*u1 - 19*u1^2 - 4*u2*u3 + u3^2", "u0^3 - 31*u1^3 - 23/2*u0*u2^2 + 23/2*u1*u2^2 - 4*u0*u2*u3 - 15*u1*u2*u3 + u0*u3^2 + 7/8*u1*u3^2"]
```

**Bad reduction and graph offsets**

```text
displayed_bad_primes = [2, 47, 197]
intersection_matrices = {"2": [[-2, 1, 1], [1, -2, 1], [1, 1, -2]], "47": [[0]], "197": [[0]]}
omega = {"2": ["-2/3", "0"], "47": ["0"], "197": ["0"]}
```

**Frobenius numerators, ascending coefficients**

```text
p=5 = {"L_Q0_ascending": [1, 5, 13, 25, 25], "L_H_Prym_ascending": [1, 3, 9, 15, 25], "L_C4_ascending": [1, 8, 37, 124, 317, 620, 925, 1000, 625]}
p=7 = {"L_Q0_ascending": [1, 1, 3, 7, 49], "L_H_Prym_ascending": [1, -1, 7, -7, 49], "L_C4_product_ascending": [1, 0, 9, 4, 105, 28, 441, 0, 2401]}
```

**Separated affine checks, global heights and away-from-5 intersections**

```text
grade 20 = {"affine": {"prime": 5, "terms": 20, "scope": "separated_affine_local_pairings", "Q0": {"precision": 18, "residue": "3104138011550"}, "H_Prym": {"precision": 18, "residue": "2071445432260"}}, "Q0": {"away_intersections_at_2": {"0_1": 0, "0_2": 2, "1_2": 0}, "global_matrix": [["471942861805", "1602165419480"], ["1602165419480", "33219859970"]], "global_matrix_precision": 18, "global_matrix_basis": [[-8, 16], [-4, 48]]}, "H_Prym": {"height_inputs": {"diagonal_mumford": ["u^2 + 1926414947288092980617/411507513927906784441*u + 3227241216735437934475/411507513927906784441", "-432872014577596486964990378706949/75129269114294609521463642652651*u + 260433416905808240956499824997246/75129269114294609521463642652651"], "diagonal_local_pairing": "1065717588905", "diagonal_away_intersections": {"47": 2, "487": -2, "3089": -2, "18911": 2, "174982697": -2}, "cross_away_intersections": [{"7": 2}, {"3": 2}]}, "global_matrix": [["1325452361315", "614597551275"], ["614597551275", "991589465505"]], "global_matrix_precision": 18, "global_matrix_basis": [[-4, 12], [0, 4]]}}
grade 24 = {"affine": {"prime": 5, "terms": 24, "scope": "separated_affine_local_pairings", "Q0": {"precision": 21, "residue": "323538708324050"}, "H_Prym": {"precision": 21, "residue": "211879795041635"}}, "Q0": {"away_intersections_at_2": {"0_1": 0, "0_2": 2, "1_2": 0}, "global_matrix": [["935072772939930", "989608757216355"], ["989608757216355", "869784196422470"]], "global_matrix_precision": 22, "global_matrix_basis": [[-8, 16], [-4, 48]]}, "H_Prym": {"height_inputs": {"diagonal_mumford": ["u^2 + 1926414947288092980617/411507513927906784441*u + 3227241216735437934475/411507513927906784441", "-432872014577596486964990378706949/75129269114294609521463642652651*u + 260433416905808240956499824997246/75129269114294609521463642652651"], "diagonal_local_pairing": "1145474897276405", "diagonal_away_intersections": {"47": 2, "487": -2, "3089": -2, "18911": 2, "174982697": -2}, "cross_away_intersections": [{"7": 2}, {"3": 2}]}, "global_matrix": [["977887952361315", "1591343357316900"], ["1591343357316900", "1591720349231130"]], "global_matrix_precision": 22, "global_matrix_basis": [[-4, 12], [0, 4]]}}
```

**Inadmissible rational points**

```text
P_-8^+ = "g^2=0"
P_-8^- = "g^2=0"
P_0^+ = "g^2=0"
P_0^- = "g^2=0"
P_inf^(-4) = "iota-fixed ramification, fg has a pole"
P_inf^(0) = "iota-fixed ramification, fg has a pole"
```

### A.2 Row 104484 exact polynomials and bounds

**The two irreducible projection factors**

```text
"X^13*Y^9 - 4*X^12*Y^10 + 6*X^11*Y^11 - 4*X^10*Y^12 + X^9*Y^13 + 5*X^12*Y^8 - 20*X^11*Y^9 + 30*X^10*Y^10 - 20*X^9*Y^11 + 5*X^8*Y^12 + 85/8*X^11*Y^7 - 85/2*X^10*Y^8 + 255/4*X^9*Y^9 - 85/2*X^8*Y^10 + 85/8*X^7*Y^11 + 401/32*X^10*Y^6 - 401/8*X^9*Y^7 + 1203/16*X^8*Y^8 - 401/8*X^7*Y^9 + 401/32*X^6*Y^10 + 2303/256*X^9*Y^5 - 4607/128*X^8*Y^6 + 6911/128*X^7*Y^7 - 4607/128*X^6*Y^8 + 2303/256*X^5*Y^9 + 2079/512*X^8*Y^4 - 1041/64*X^7*Y^5 + 6249/256*X^6*Y^6 - 1041/64*X^5*Y^7 + 2079/512*X^4*Y^8 + 4711/4096*X^7*Y^3 - 9477/2048*X^6*Y^4 + 14243/2048*X^5*Y^5 - 9477/2048*X^4*Y^6 + 4711/4096*X^3*Y^7 + 1617/8192*X^6*Y^2 - 6597/8192*X^5*Y^3 + 1245/1024*X^4*Y^4 - 6597/8192*X^3*Y^5 + 1617/8192*X^2*Y^6 + 1225/65536*X^5*Y - 2629/32768*X^4*Y^2 + 8067/65536*X^3*Y^3 - 2629/32768*X^2*Y^4 + 1225/65536*X*Y^5 + 49/65536*X^4 - 263/65536*X^3*Y + 429/65536*X^2*Y^2 - 263/65536*X*Y^3 + 49/65536*Y^4 - 81/1048576*X^2 + 81/524288*X*Y - 81/1048576*Y^2"
"X^15*Y^11 - 4*X^14*Y^12 + 6*X^13*Y^13 - 4*X^12*Y^14 + X^11*Y^15 + 7*X^14*Y^10 - 28*X^13*Y^11 + 42*X^12*Y^12 - 28*X^11*Y^13 + 7*X^10*Y^14 + 175/8*X^13*Y^9 - 1407/16*X^12*Y^10 + 1057/8*X^11*Y^11 - 1407/16*X^10*Y^12 + 175/8*X^9*Y^13 + 1287/32*X^12*Y^8 - 1309/8*X^11*Y^9 + 3949/16*X^10*Y^10 - 1309/8*X^9*Y^11 + 1287/32*X^8*Y^12 + 12351/256*X^11*Y^7 - 25677/128*X^10*Y^8 + 78007/256*X^9*Y^9 - 25677/128*X^8*Y^10 + 12351/256*X^7*Y^11 + 20253/512*X^10*Y^6 - 87263/512*X^9*Y^7 + 8377/32*X^8*Y^8 - 87263/512*X^7*Y^9 + 20253/512*X^6*Y^10 + 92379/4096*X^9*Y^5 - 210349/2048*X^8*Y^6 + 328439/2048*X^7*Y^7 - 210349/2048*X^6*Y^8 + 92379/4096*X^5*Y^9 + 72989/8192*X^8*Y^4 - 361549/8192*X^7*Y^5 + 144439/2048*X^6*Y^6 - 361549/8192*X^5*Y^7 + 72989/8192*X^4*Y^8 + 155925/65536*X^7*Y^3 - 219245/16384*X^6*Y^4 + 722897/32768*X^5*Y^5 - 219245/16384*X^4*Y^6 + 155925/65536*X^3*Y^7 + 833/2048*X^6*Y^2 - 182341/65536*X^5*Y^3 + 156303/32768*X^4*Y^4 - 182341/65536*X^3*Y^5 + 833/2048*X^2*Y^6 + 10437/262144*X^5*Y - 24637/65536*X^4*Y^2 + 88063/131072*X^3*Y^3 - 24637/65536*X^2*Y^4 + 10437/262144*X*Y^5 + 441/262144*X^4 - 7871/262144*X^3*Y + 3595/65536*X^2*Y^2 - 7871/262144*X*Y^3 + 441/262144*Y^4 - 19401/16777216*X^2 + 17865/8388608*X*Y - 19401/16777216*Y^2 + 1/16384"
```

**Vieta equations**

```text
"-4*a*f*g - 2*a + d + e - 2*f - 2*g"
"-4*d*f*g + a + c - 2*d - 2*f - 2*g"
"-4*e*f*g + a + b - 2*e - 2*f - 2*g"
"-4*c*d*g + b - 2*c - 2*d + f - 2*g"
"-4*b*e*f - 2*b + c - 2*e - 2*f + g"
```

**Skew normalization fibers**

```text
{"point": ["0", "16/9"], "valuation_of_f_minus_g": -1, "excluded_by": "pole"}
{"point": ["0", "-16/9"], "valuation_of_f_minus_g": -1, "excluded_by": "pole"}
{"point": ["4/3", "0"], "valuation_of_f_minus_g": -1, "excluded_by": "pole"}
{"point": ["-4/3", "0"], "valuation_of_f_minus_g": 5, "excluded_by": "f=g"}
```

**Canonical adjoints**

```text
"917504/27*x^2*y^8 + 3604480/27*x^2*y^7*z - 3670016/27*y^9*z + 1925120/9*x^2*y^6*z^2 - 14417920/27*y^8*z^2 + 4867072/27*x^2*y^5*z^3 - 7700480/9*y^7*z^3 + 2321920/27*x^2*y^4*z^4 - 19468288/27*y^6*z^4 + 69824/3*x^2*y^3*z^5 - 3097088/9*y^5*z^5 + 30352/9*x^2*y^2*z^6 - 93184*y^4*z^6 + 5908/27*x^2*y*z^7 - 120512/9*y^3*z^7 + 28/9*x^2*z^8 - 2444/3*y^2*z^8 + z^10"
"-65536/81*x^2*y^8 - 262144/81*x^2*y^7*z + 262144/81*y^9*z - 143360/27*x^2*y^6*z^2 + 1048576/81*y^8*z^2 - 374272/81*x^2*y^5*z^3 + 573440/27*y^7*z^3 - 186880/81*x^2*y^4*z^4 + 1497088/81*y^6*z^4 - 54176/81*x^2*y^3*z^5 + 747776/81*y^5*z^5 - 8792/81*x^2*y^2*z^6 + 72320/27*y^4*z^6 - 238/27*x^2*y*z^7 + 3904/9*y^3*z^7 - 7/27*x^2*z^8 + 314/9*y^2*z^8 + y*z^9"
"128/9*x*y^3*z^6 + 64/3*x*y^2*z^7 + 8*x*y*z^8 + x*z^9"
```

**Canonical quartic relation**

```text
5832*A^3*B + 956448*A^2*B^2 + 51718176*A*B^3 + 923788800*B^4 + 54*A^2*C^2 - 432*A*B*C^2 - 154872*B^2*C^2 + 19*C^4
```

**Elliptic branch polynomial and discriminant**

```text
E1_branch_polynomial = "u^4 - 168*u^3 - 30600*u^2 - 1302048*u - 15851376"
E1_branch_discriminant = "-303228444761577750528"
bad_reduction_primes = [2, 3, 19, 23]
verified_good_reduction_primes = [5, 7, 11, 13, 17, 29]
```

**Elliptic quotient and Prym determinant**

```text
E1_weierstrass = {"ainvs": ["0", "-1", "0", "-90", "361"], "weierstrass_map": "Elliptic-curve morphism:\n  From: Elliptic Curve defined by y^2 = x^3 - 30600*x^2 + 282149568*x - 692268664320 over Rational Field\n  To:   Elliptic Curve defined by y^2 = x^3 - x^2 - 90*x + 361 over Rational Field\n  Via:  (u,r,s,t) = (24, 10008, 0, 0)", "rank_bounds": [2, 2], "conductor": 1748}
H_polynomial = "x^5 + 9*x^4 + 26*x^3 + 34*x^2 + 25*x + 9"
H_discriminant = "-1507328"
determinant_isogeny = {"binary_forms": ["s^2 + 116*s + 3300", "-6/19*s^2 + 48/19*s + 17208/19", "72/19*s + 3456/19"], "matrix": [["1", "116", "3300"], ["-6/19", "48/19", "17208/19"], ["0", "72/19", "3456/19"]], "matrix_determinant": "-93312/361", "conic_coefficients": ["1/216*s^2 - 4/9*s + 23/2", "19/1296*s^2 - 38/27*s + 133/4", "-589/3888*s^2 + 4883/324*s - 13471/36"], "sextic": "(361/26873856) * (s - 54) * (s - 42) * (s^4 - 584/3*s^3 + 14328*s^2 - 472800*s + 5902992)", "old_x": "(54*x+12)/x", "old_y_over_y": "19/(9*x^3)"}
Jac_H_orders = [28, 112, 252, 424, 1092]
```

**Euler polynomials and point counts**

```text
7 = {"Q_counts": [6, 64, 282], "E_counts": [10], "H_counts": [4, 54], "L_Q": "343*T^6 - 98*T^5 + 63*T^4 - 36*T^3 + 9*T^2 - 2*T + 1", "L_E": "7*T^2 + 2*T + 1", "L_H": "49*T^4 - 28*T^3 + 10*T^2 - 4*T + 1", "Jac_H_order": 28}
11 = {"Q_counts": [16, 132, 1360], "E_counts": [18], "H_counts": [10, 146], "L_Q": "1331*T^6 + 484*T^5 + 143*T^4 + 40*T^3 + 13*T^2 + 4*T + 1", "L_E": "11*T^2 + 6*T + 1", "L_H": "121*T^4 - 22*T^3 + 14*T^2 - 2*T + 1", "Jac_H_order": 112}
13 = {"Q_counts": [22, 186, 2248], "E_counts": [17], "H_counts": [19, 169], "L_Q": "2197*T^6 + 1352*T^5 + 520*T^4 + 166*T^3 + 40*T^2 + 8*T + 1", "L_E": "13*T^2 + 3*T + 1", "L_H": "169*T^4 + 65*T^3 + 12*T^2 + 5*T + 1", "Jac_H_order": 252}
17 = {"Q_counts": [28, 324, 4828], "E_counts": [22], "H_counts": [24, 306], "L_Q": "4913*T^6 + 2890*T^5 + 1139*T^4 + 308*T^3 + 67*T^2 + 10*T + 1", "L_E": "17*T^2 + 4*T + 1", "L_H": "289*T^4 + 102*T^3 + 26*T^2 + 6*T + 1", "Jac_H_order": 424}
29 = {"Q_counts": [42, 906, 24192], "E_counts": [35], "H_counts": [37, 873], "L_Q": "24389*T^6 + 10092*T^5 + 3016*T^4 + 606*T^3 + 104*T^2 + 12*T + 1", "L_E": "29*T^2 + 5*T + 1", "L_H": "841*T^4 + 203*T^3 + 40*T^2 + 7*T + 1", "Jac_H_order": 1092}
```

**Prym descent output**

```text
FIELD [2, 4, -1472, [2, 1], [], 1]
PRIMES [2, 23]  AUXILIARY []
REAL_IMAGE [1, 1, [-4]] including diagonal 1
LOCAL_DECOMPOSITION [2, [1, 4], 0, 3, [], [[], [[4, 1]]]]
LOCAL_IMAGE [2, 3, 3, [], [["root", -1], ["x", -61], ["quadratic", x^2 - 4*x - 3, 4912, 928, 14592]]] including diagonal 3
LOCAL_DECOMPOSITION [23, [1, 2, 2], 0, 2, [], [[], [[2, 1], [1, 2]]]]
LOCAL_IMAGE [23, 2, 2, [], [["x", -72], ["x", -68]]] including diagonal 2
RESULT [0, 1, 0, 1, 2, [], 0]
CERTIFICATE_RESULT = [0, 1, 0, 1, 2, [], 0]
```

**Coleman norm polynomials and local bounds**

```text
norm_polynomial = ["2107999700555683643088068975801132722214733367878272299162280268508230606389898279812217833450608452794379737463928410879139395724912499951688571365967622889830082234081918255974613631971152977590596275543305437362784336947697384308079462719049714662145790696966910136650649945480477365042923755662006933373182480850005639177811666808290057893399624634185707306744844097012436864/192398833210684813341558649513706412702070090052213260067493573498439743997196917367733684240929254615238600326448274262205631822386432834084891421138704480621084522061151402441746750143278380357753598577661466447070766171739921414940046571239005501297416871290004042521928781228953032319912130386538063685429529672381082990679540985187922938816159099405406915202430298200231325", "1306150493901139761798578434988718816496092009540389643237091630636334496097346133574174186088597075957044085816124920157860149525524219961208396932069801882814110005664067247868684079216292954824762409773607347081505053722530353559007051789123867871045788109031616668058588357072737704836795226860863843517297921440531942630249917246170108015764010645021257986502025975834177056/192398833210684813341558649513706412702070090052213260067493573498439743997196917367733684240929254615238600326448274262205631822386432834084891421138704480621084522061151402441746750143278380357753598577661466447070766171739921414940046571239005501297416871290004042521928781228953032319912130386538063685429529672381082990679540985187922938816159099405406915202430298200231325", "121921154159907259931846319437335395089190767694764312166552406165255423629621854549708080231420848770236994737821447851527862786688045908689713163860871227926326224030833477277499442041039558726806562140319880643208395410452351999064198353334505197171199056652561574772727005733930983475316812734050448706362664528606155508522927220631937881535038810082175271184699993142060584/38479766642136962668311729902741282540414018010442652013498714699687948799439383473546736848185850923047720065289654852441126364477286566816978284227740896124216904412230280488349350028655676071550719715532293289414153234347984282988009314247801100259483374258000808504385756245790606463982426077307612737085905934476216598135908197037584587763231819881081383040486059640046265", "1"]
u_polynomial = "x^3 + 129503877374593802458539524365361858682893828418521741250106843206037692121526745063336704843704405112501476154259093166544626392603199356362724198359692643015974701045891635062481268661727921884235543638969004796087387357144500671244356142532482252338702662581019966385441029943953463165341971590743427606894870384895849106252153286854878319176334287498909022593575744489277515211382968928689751609114586244082969542478113256934393929655667554741562206744330886059809296038389194165169313871887918845648/877603435040276016016340673574520504968350142223150064545180624139022437888444911180232869606992927602255045169471259608053965459994832413534328669784060040640866102493876555346515720356885763977946249109186241649401406444977143912356141576632263631589951138605689787135668322204906725956530627276844124810272142644849212229488557032204700293476212489043602458119723526569714948016249957311121944147106934413323409337812642952104555735472869831382405430045877309431059191590040915353263090266332008405*x^2 + 795542350085968921242215059946076110718591615131066987926836405252820666175744556018026246556112199557887244689178289409361086984207467146103624093343786349365579905626756435832492108987101225091345777368186985967804844730089078339897338290932537474969733412173860293174860717257041199527488173470623193163017726535561362571104832568206907019649780050292983079944046154069519555117633153048742627937881790065354251388609109378208702962047098151519596135695008000699646934231618242875512798396761035650511936/109700429380034502002042584196815063121043767777893758068147578017377804736055613897529108700874115950281880646183907451006745682499354051691791083723007505080108262811734569418314465044610720497243281138648280206175175805622142989044517697079032953948743892325711223391958540275613340744566328409605515601284017830606151528686069629025587536684526561130450307264965440821214368502031244663890243018388366801665426167226580369013069466934108728922800678755734663678882398948755114419157886283291501050625*x + 13018947479039103135409866427556239463310899013124991789032550707167937195520516747555583447969940664441721377721133327566155810915502736494153085292064868180676286545371318569836335349592560049752814989290967157847966889846084003839621436355516783339874952539157782520511057747946297092063304175326414234786074590252231954675804222952584673293120899247611940694907723131083934616155803955672874922065900410248907254740588794909255347062473050832319613320598588584253217946650947052593436513678413870450109696/109700429380034502002042584196815063121043767777893758068147578017377804736055613897529108700874115950281880646183907451006745682499354051691791083723007505080108262811734569418314465044610720497243281138648280206175175805622142989044517697079032953948743892325711223391958540275613340744566328409605515601284017830606151528686069629025587536684526561130450307264965440821214368502031244663890243018388366801665426167226580369013069466934108728922800678755734663678882398948755114419157886283291501050625"
independent_branch_disc_check = {"center": [-50, 0], "norm_polynomial": ["1586723208483725057555546167448705742841050420557850074324696556417039926755344273187381703354316868275083271767993402939623517806313591482279628792653674436486450733408218104318032796826741417650331826524538255196332551787401046227110325138423150455268598479674714694165123753049440836067374106206866545201515101289166166895059104100472464868660534863640945697139274952570368/6548012249589617403484325607408072912467287977053777670279565769922883972559757889026423646845180012712716742862821742079432994024988051726593536279063596244317669182230398885337553107854693636890921556049792018461835365784922293002706640908395620063335176415014762920024590875171107000644859668384772523710237603997802695794934854330819213177456153937105991750713854437397", "1809558847849297597469073468931460945876326927941370050534683105532496437241013249297764862747947592963342772369150879158351718690270089779828212084375168029606839152371885360305737351862510489167774546480994574095447446248783147583717757921965774609193397786555920457614293079571993357095461824800293791997083442039742470742914418292099587270229176246213598793698082372860928/6548012249589617403484325607408072912467287977053777670279565769922883972559757889026423646845180012712716742862821742079432994024988051726593536279063596244317669182230398885337553107854693636890921556049792018461835365784922293002706640908395620063335176415014762920024590875171107000644859668384772523710237603997802695794934854330819213177456153937105991750713854437397", "1734912045544861448283215235077052373595610354131260732893313126253992948946396979473663417552255681458037955272527667636924489897495374567163016013397526818200661942907422898489524340924617270282992565508558228939496938253866818998193585942112773490181906723329744556083791040885116152495832577809051223035788878703729522196681370893228349420975609151852811146989623220695040/72028134745485791438327581681488802037140167747591554373075223469151723698157336779290660115296980139839884171491039162873762934274868568992528899069699558687494361004534387738713084186401630005800137116547712203080189023634145223029773049992351820696686940565162392120270499626882177007093456352232497760812613643975829653744283397639011344952017693308165909257852398811367", "1"], "u_polynomial": "x^3 + 217341296585842540575334785866791516643482248754042433913380208931309857126727952992218745420635527569605420786681829694121104178010649905950574705972577045833461380356641781283661222297602544270579972020434968563796891607254817133556780007462295102760646628025776562471103637351088520027790515804371866021886319062600563106600660192281724682493851640986975101324611948775104324079947314281083259532924287174582079102199571898222037459178127271525610020775168771311077729627519476839205789180255306006/2414312894028510987789868586531162698648242080438629941612297191062591644090206047085608585481228398917994922620905924587832174633588249500205802356517976767085969326678743726154288635259327444799941303872809560942897370218509863472244932153375634454774871775286124498613013486930917171617972547051457104614622424121213669665965868180800775009895214333429699403945284246131564268904402228309074541624021448165141915257148132110236175663565198441379642226557455847484975599585011192592331375855055937*x^2 + 6789787686739588324476653979460635308807490492175090874495480785023761228833031168246280711486193987454047344261297960903076828348525283757514595574942870898702400444354768665369330195373667922225834147248979558393461113290842848650850333733401533709350943720248580982367682674415240906229142909794458317046903161714886207510993260500341945641291233833026516145416385144908009138819577237953870837064279209550796656133797378584480580435072889525647435043619410795331613555088792286429638268672901580876/2414312894028510987789868586531162698648242080438629941612297191062591644090206047085608585481228398917994922620905924587832174633588249500205802356517976767085969326678743726154288635259327444799941303872809560942897370218509863472244932153375634454774871775286124498613013486930917171617972547051457104614622424121213669665965868180800775009895214333429699403945284246131564268904402228309074541624021448165141915257148132110236175663565198441379642226557455847484975599585011192592331375855055937*x + 91198921234120479067474203373661523830024734756240328319439497413676572868205172862468278806097698245407741308368408858259826619100489902540909952344680446448111091481664113356570000323468266643410634419960360406600175416465327803711649914314210608556065817410482428522258496605479712531360318409414569796285370722591260853887744378502835146318255458863355551543318270290777740663112430702048544684892007125169191089803491962990576004740186138071135569413530111246078444122095080499790789293493780442696/2414312894028510987789868586531162698648242080438629941612297191062591644090206047085608585481228398917994922620905924587832174633588249500205802356517976767085969326678743726154288635259327444799941303872809560942897370218509863472244932153375634454774871775286124498613013486930917171617972547051457104614622424121213669665965868180800775009895214333429699403945284246131564268904402228309074541624021448165141915257148132110236175663565198441379642226557455847484975599585011192592331375855055937", "log_7DQ_mod_7_12": [1672077568, 9784475624]}
strassmann_bounds = [{"point": [1, 1, 0], "parameter": "w", "linear_unit_mod_7": 2, "vanishing_order": 0, "maximum_roots": 1}, {"point": [2, 1, 3], "parameter": "u-u(P0)", "linear_unit_mod_7": 4, "vanishing_order": 0, "maximum_roots": 1}, {"point": [2, 1, 4], "parameter": "u-u(P0)", "linear_unit_mod_7": 3, "vanishing_order": 0, "maximum_roots": 1}, {"point": [4, 1, 0], "parameter": "w", "linear_unit_mod_7": 1, "vanishing_order": 0, "maximum_roots": 1}, {"point": [6, 1, 0], "parameter": "w", "linear_unit_mod_7": 4, "vanishing_order": 0, "maximum_roots": 1}, {"point": [1, 0, 0], "parameter": "Z2/Z0", "linear_unit_mod_7": 5, "vanishing_order": 0, "maximum_roots": 1}]
```

**Canonical pullbacks**

```text
rational_affine_singular_points = []
rational_projective_singular_points = ["[0:1:0]", "[1:0:0]"]
finite_Q_point_pullbacks = [{"u": "-148/3", "w": "4", "affine_swap_points": [["-9/28", "0"]]}, {"u": "-148/3", "w": "-4", "affine_swap_points": [["9/28", "0"]]}, {"u": "-48", "w": "0", "affine_swap_points": []}, {"u": "-50", "w": "0", "affine_swap_points": []}, {"u": "-66", "w": "0", "affine_swap_points": []}]
Q_infinity_point_pullbacks = [{"point": "[1:0:0]", "swap_plane_point": ["0", "0"]}]
```

### A.3 Row 658752 projection and arithmetic certificates

**Projection polynomials in a,g**

```text
row658752/h0_ag.txt = "16*a^4*g^4 - 32*a^3*g^3 + 104*a^2*g^4 - 28*a*g^5 + 2*g^6 - 16*a^2*g^2 + 104*a*g^3 - 15*g^4 + 32*a*g + 24*g^2 + 16"
row658752/h1_ag.txt = "-2048*a^4*g^10 + 2048*a^3*g^11 - 256*a^8*g^4 + 3584*a^7*g^5 - 17920*a^6*g^6 + 40704*a^5*g^7 - 46336*a^4*g^8 + 14592*a^3*g^9 + 4096*a^2*g^10 + 512*a^7*g^3 - 4352*a^6*g^4 + 7296*a^5*g^5 + 19072*a^4*g^6 - 67360*a^3*g^7 + 34464*a^2*g^8 + 2688*a*g^9 + 256*a^6*g^2 - 8192*a^5*g^3 + 47200*a^4*g^4 - 70080*a^3*g^5 - 12288*a^2*g^6 + 23736*a*g^7 + 576*g^8 - 512*a^5*g + 3328*a^4*g^2 + 15840*a^3*g^3 - 74784*a^2*g^4 + 18048*a*g^5 + 5220*g^6 - 256*a^4 + 6912*a^3*g - 24672*a^2*g^2 - 24016*a*g^3 + 6687*g^4 + 2048*a^2 - 19456*a*g - 1920*g^2 - 4096"
row658752/h2_ag.txt = "-768*a^6*g^10 + 1536*a^5*g^11 - 960*a^4*g^12 + 192*a^3*g^13 + 3072*a^7*g^7 - 25088*a^6*g^8 + 50176*a^5*g^9 - 37888*a^4*g^10 + 10496*a^3*g^11 - 1008*a^2*g^12 - 4096*a^8*g^4 + 55296*a^7*g^5 - 246528*a^6*g^6 + 398720*a^5*g^7 - 255376*a^4*g^8 + 61568*a^3*g^9 - 8820*a^2*g^10 + 900*a*g^11 - 16384*a^7*g^3 + 243712*a^6*g^4 - 1143808*a^5*g^5 + 1848192*a^4*g^6 - 1180480*a^3*g^7 + 309688*a^2*g^8 - 35916*a*g^9 + 1275*g^10 - 24576*a^6*g^2 + 432128*a^5*g^3 - 2176256*a^4*g^4 + 3141120*a^3*g^5 - 1606352*a^2*g^6 + 298984*a*g^7 - 17465*g^8 - 16384*a^5*g + 387072*a^4*g^2 - 2233856*a^3*g^3 + 2653440*a^2*g^4 - 935072*a*g^5 + 88888*g^6 - 4096*a^4 + 176128*a^3*g - 1328640*a^2*g^2 + 1135360*a*g^3 - 203280*g^4 + 32768*a^2 - 442368*a*g + 198656*g^2 - 65536"
```

**Models and maps from the exact replay**

```text
def h1(x):
    return x**6+10*x**5+23*x**4+8*x**3-5*x*x-2*x+1

def q2(w):
    return w**6-6*w**5+11*w**4-20*w**3+27*w*w+2*w+1

def prym(s):
    return (s*s-3)*(s**6-2*s**5-s**4+4*s**3-3*s*s-2*s-1)

def prym_monic(x):
    return (x*x-2*x-2)*(x**6+2*x**5+2*x**4-16*x*x-32*x-16)

def cover_coefficients(w):
    return (
        (w-3)*(w+1)*(w**4-4*w**3+4*w*w-16*w-1),
        (w-3)*(w-1)**2,
        2*(w*w+3),
        (w-3)*(w*w-4*w-1),
    )

def h1_inverse(x, y):
    u = ((x**3+8*x*x+15*x+6)*y
         -(x**6+13*x**5+54*x**4+82*x**3+39*x*x+9*x+6))/(16*(x+1))
    v = ((x+1)*(x**3+x*x-3*x-1)*y
         -(x**7+7*x**6+7*x**5-7*x**4+15*x**3+5*x*x-3*x-1))/(16*(x**3-x))
    return u, v

def q2_inverse(w, y):
    a, b, d, _ = cover_coefficients(w)
    u = (a+b*y)/(d*d)-1
    v = (w**7-5*w**6+3*w**5+3*w**4-9*w**3+49*w*w-11*w+1
         +(w**4-3*w**3+w*w-9*w+2)*y)/((w*w+3)*(2*w**3-3*w*w+6*w-1))
    return u, v
```

**PARI elliptic factors and torsion checks**

```text
"ELLIPTIC [17, 0, 4]"
"ELLIPTIC [272, 0, 2]"
"ELLIPTIC [136, 1, 2]"
"H1_INTEGRAL_MINIMAL_MODEL [2*x^5 + 5*x^4 + x^3 - 2*x^2 - x, x^3 + x^2 + x + 1]"
"JACOBIAN_ORDERS [5, 43, 140]"
"JACOBIAN_ORDERS [7, 98, 652]"
"JACOBIAN_ORDERS [11, 143, 1872]"
"JACOBIAN_ORDERS [13, 163, 2094]"
"JACOBIAN_ORDERS [17, 250, 6676]"
"JACOBIAN_ORDERS [23, 603, 15828]"
"JACOBIAN_ORDERS [31, 950, 37714]"
"TORSION_OK"
```

**PARI genus-two descents**

```text
"FIELD [1, 6, 489472, [2, 2], [], 1]"
"GLOBAL_QUADRATICS []"
"PRIMES [2, 239]  AUXILIARY []"
"REAL_IMAGE [0, 0, []] including diagonal 1"
"LOCAL_DECOMPOSITION [2, [6], 1, 1, [], [[[6, 1]]]]"
"LOCAL_IMAGE [2, 1, 1, [], [[\"x\", -75]]] including diagonal 4"
"LOCAL_DECOMPOSITION [239, [1, 2, 3], 0, 1, [], [[[1, 1], [2, 1], [1, 3]]]]"
"LOCAL_IMAGE [239, 1, 1, [], [[\"x\", -72]]] including diagonal 3"
"RESULT [0, 1, 1, 0, 0, [], 0]"
"H1_DESCENT_OK"
"FIELD [1, 6, 549632, [2, 2], [], 1]"
"GLOBAL_QUADRATICS []"
"PRIMES [2, 19, 113]  AUXILIARY []"
"REAL_IMAGE [0, 0, []] including diagonal 1"
"LOCAL_DECOMPOSITION [2, [4, 2], 1, 2, [], [[[4, 1], [2, 1]]]]"
"LOCAL_IMAGE [2, 2, 2, [], [[\"rational\", 1], [\"x\", -71]]] including diagonal 5"
"LOCAL_DECOMPOSITION [19, [2, 4], 1, 0, [], [[[2, 1], [1, 4]]]]"
"LOCAL_IMAGE [19, 0, 0, [], []] including diagonal 2"
"LOCAL_DECOMPOSITION [113, [2, 4], 1, 0, [], [[[2, 1], [1, 4]]]]"
"LOCAL_IMAGE [113, 0, 0, [], []] including diagonal 2"
"RESULT [1, 2, 1, 0, 1, [], 1]"
"GENUS2_DESCENTS_OK"
```

**PARI genus-three Prym descent**

```text
"f = x^8 - 4*x^6 - 8*x^5 - 20*x^4 + 80*x^2 + 96*x + 32"
"disc(f) = [2, 42; 3, 1; 19, 1; 113, 1]"
"Field 1 deg=2 clno=1 sign=[2, 0]"
"Field 2 deg=6 clno=1 sign=[2, 2]"
"Total L(S,2) dim = 17 DIAG rank = 5"
"After norm: ker mod diag = 7"
"Real image dim (incl diag) = 2 / target 2"
"After real: ker mod diag = 6"
"LOCAL_WITNESS [2, -15]"
"LOCAL_WITNESS [2, -29/2]"
"LOCAL_WITNESS [2, -13]"
"LOCAL_WITNESS [2, x^2 - 2]"
"p=2 degs=[2, 2, 4] dim2p=2 kapp=1 need=4 FOUND=4"
"  -> IMPOSED! After p=2: fake_selmer = 4"
"p=3 degs=[2, 6] dim2p=1 kapp=1 need=0 FOUND=0"
"  -> IMPOSED! After p=3: fake_selmer = 4"
"LOCAL_WITNESS [19, -6]"
"p=19 degs=[2, 2, 4] dim2p=2 kapp=1 need=1 FOUND=1"
"  -> IMPOSED! After p=19: fake_selmer = 3"
"LOCAL_WITNESS [113, 1]"
"p=113 degs=[2, 2, 4] dim2p=2 kapp=1 need=1 FOUND=1"
"  -> IMPOSED! After p=113: fake_selmer = 2"
"FINAL fake_selmer = 2 (dim J[2](Q) = 1, global kappa <= 1) => RANK UPPER BOUND <= 2"
"PRYM_DESCENT_OK"
```

**Bigonal local verification and fiber images**

```text
row = {"projection_degrees": [8, 14, 16], "rational_exceptional_k": ["-3", "-1", "0", "1/2", "1"], "generic_branch_degrees": [6, 8, 13]}
component0 = {"norm_conic": "q^2=(3k-5)/(k+1)", "elliptic_model": [0, -1, 0, -4, 0], "odd_D_support": [[7, -4], [-1, -4]], "other_prym_isogeny_class": "17a", "exceptional_fibers": {"-3": [], "-3/2": [["-5/8", "75", "-775/16"]], "-1": [], "1/2": [["-5/8", "-1", "1/16"]], "1": [], "5/3": [["-19/36", "-1311/1024", "13357/36864"]]}, "rational_admissible_points": 0}
component1 = {"points": [[0, 1], [0, -1], [1, 6], [1, -6], [-1, 2], [-1, -2], [null, 1], [null, -1]], "plane_images": [["0", "0"], ["-3/4", "pole"], ["-3/4", "pole"], ["-12", "-25/12"], ["-1/2", "pole"], ["pole", "pole"], ["-1", "-4"], ["pole", "pole"]], "log_of_43D_div_5_mod_5": [3, 1], "annihilator_mod_5": [1, 2], "rank": 1, "5_saturated": true, "rational_affine_singularities": [[0, 0]]}
component2_models = {"genus": 5, "rational_affine_singularities": [["-1", "0"], ["-2/3", "4/3"], ["0", "0"], ["0", "4"]], "known_plane_images": [["-1", "-1"], ["0", "0"], ["0", "0"], ["0", "4"], ["0", "4"], ["-24/49", "5/7"], ["-24/49", "5/7"], ["0", "64/17"], ["0", "64/17"], ["pole", "pole"]]}
base_Q2 = {"rank": 2, "logarithms_div_5_mod_5": [[4, 4], [0, 4]]}
component2_torsion = {"J_prym_model_torsion": "Z/2Z", "Prym_torsion": "trivial"}
component2 = {"known_points": 10, "local_log_cross_valuation": 1, "annihilator_mod_25": [15, 1, 13], "multiple_disc_scaled_leads": [3, 1, 4, 3], "disc_orders": [[[0, 1, 0], 2], [[0, 4, 1], 0], [[0, 4, 4], 0], [[1, 1, 2], 0], [[1, 1, 3], 0], [[1, 4, 2], 2], [[1, 4, 3], 2], [[2, 4, 2], 0], [[2, 4, 3], 0], ["infinity", 2]]}
```

**Euler polynomials and point counts**

```text
5 = {"point_counts": [[10, 10, 6], [32, 40, 34], [118, 88, 96]], "Lq": [1, 4, 11, 20, 25], "Lprym": [1, 0, 4, -10, 20, 0, 125], "Lc": [1, 4, 15, 26, 49, 50, 245, 650, 1875, 2500, 3125]}
7 = {"point_counts": [[12, 16, 12], [52, 56, 54], [384, 412, 372]], "Lq": [1, 4, 9, 28, 49], "Lprym": [1, 4, 10, 28, 70, 196, 343], "Lc": [1, 8, 35, 132, 433, 1204, 3031, 6468, 12005, 19208, 16807]}
11 = {"point_counts": [[17, 20, 15], [125, 138, 135], [1412, 1466, 1386]], "Lq": [1, 5, 14, 55, 121], "Lprym": [1, 3, 11, 42, 121, 363, 1331], "Lc": [1, 8, 40, 194, 771, 2524, 8481, 23474, 53240, 117128, 161051]}
13 = {"point_counts": [[16, 14, 12], [184, 216, 202], [2230, 2282, 2250]], "Lq": [1, 2, 9, 26, 169], "Lprym": [1, -2, 18, -16, 234, -338, 2197], "Lc": [1, 0, 23, 28, 481, 116, 6253, 4732, 50531, 0, 371293]}
17 = {"point_counts": [[17, 22, 23], [277, 282, 295], [4844, 4870, 4940]], "Lq": [1, -1, -6, -17, 289], "Lprym": [1, 5, 15, 42, 255, 1445, 4913], "Lc": [1, 4, 4, -20, 327, 2128, 5559, -5780, 19652, 334084, 1419857]}
23 = {"point_counts": [[23, 28, 29], [611, 654, 573], [12221, 12418, 12365]], "Lq": [1, -1, 41, -23, 529], "Lprym": [1, 5, 34, 194, 782, 2645, 12167], "Lc": [1, 4, 70, 342, 2396, 11680, 55108, 180918, 851690, 1119364, 6436343]}
```
