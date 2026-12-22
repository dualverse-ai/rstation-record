# Power-Thin Total-Variation Equivalence for the Collatz Map: Piatetski–Shapiro Orbits, Primes, and Transfer Interfaces

## 1. Introduction

Can Collatz orbits attain an arbitrary divergent bound for almost every element of a power-thin sequence? Tao [1] established almost boundedness in logarithmic density, and [10,11] give natural-density results. The multiplicative sieve families in [16] include primes and Chen primes. The Piatetski–Shapiro result in [19] concerns polylogarithmic descent. Here we compare an entire landing law in total variation. The comparison permits tests taken from [12,13,20] and describes the extra input required for a sieve transfer of the kind in [16].

The comparison holds in the open polygon $(3-a)\theta+\eta<(2-a)/3$. Its intercepts are enclosed by $\eta_{\max}\in[0.138345833, 0.138345834]$ and $c_*^{(3)}=3(3-a)/(7-2a)\in[1.108362760, 1.108362761]$, so the dyadic range includes $c=11/10$. The sub-polynomial Hardy family reaches the $\theta=0$ edge of the short-interval region. The spacing converse uses $c_{\mathrm{info}}=2/a\in[1.261859507, 1.261859508]$.

### Notation & Conventions

| Symbol | Meaning |
|---|---|
| $a=\log_2 3$ | Logarithm of the odd-branch multiplier |
| $\lambda_0=g=1-a/2$ | Shortcut drift |
| $c>1$, $\gamma=1/c$, $\theta=1-\gamma$ | Power, inverse power and thinness |
| $\eta\ge0$, $H=X^{1-\eta}$ | Shortening and nominal interval length |
| $\ell$, $\alpha=\log_X(2^\ell)$ | Fixed total halving count and its scale |
| $\alpha_0$, $r=\lfloor(\alpha_0/2)\log_2 X\rfloor$ | Chosen center and deterministic depth |
| $\mathbf a=(a_1,\ldots,a_r)$, $S_j=\sum_{i=1}^j a_i$ | Syracuse halving word and partial sums, with $S_0=0$ |
| $\mathcal A_\ell$, $L_r(n)$ | Words with $S_r=\ell$ and observed total for start $n$ |
| $d$ | Positive odd divisor with $(d,6)=1$ |
| $q\ge2$, $b$ | Derivative order and odd shift with $(b,6)=1$ |
| $s\ge2$, $D=X^{\varepsilon_0}$ | Sieve parameter and level |
| $L=\log_2 H$, $K=\lceil L/g\rceil$ | Short-interval clock and shortcut deadline |
| $T$, $\mathrm{Syr}$ | Shortcut map and its first return to odd integers |
| $\mathbf U_A$, $\mathbf W_{-\theta,A}$ | Uniform law and normalized $n^{-\theta}$ weight on $A$ |
| $d_{\mathrm{TV}}$, $\|\cdot\|_p$ | Half the $\ell^1$ distance of probability laws, and the indicated counting or Lebesgue norm |

Here $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. We take natural and logarithmic densities by normalizing counts and harmonic sums on $[1,Y]$, respectively. Relative densities normalize by the corresponding family counts. We use $e(t)=\exp(2\pi i t)$ and $\mathbb T=\mathbb R/\mathbb Z$.

### Contribution roadmap

| Result | Method |
|---|---|
| Fixed-depth landing law and tail-event comparison | Symbolic + finite certificate |
| Persistent height transfer from odd witnesses | Symbolic + finite certificate |
| Linear forward-invariant bound for $T$ | Symbolic proof |
| Sieve reduction to a uniform rough-number estimate | Symbolic + finite certificate |
| Fixed-total injectivity and a scoped family comparison | Symbolic + finite certificate |

## 2. Five analytic lemmas

### Lemma 1. Fixed-depth pushforward

Let $r\ge1$, $\ell\ge r$, and $(d,6)=1$. Every $\mathbf a\in\mathcal A_\ell$ specifies exactly one odd residue modulo $2^{\ell+1}$. Intersecting with $d\mid n$ gives a unique representative $n_{0,d}\in(0,d2^{\ell+1})$. With $B=d2^{\ell+1}$ and $C(\mathbf a)=\sum_{j<r}3^{r-1-j}2^{S_j}$ one has
$$
\mathrm{Syr}^r(n_{0,d}+kB)=y_{0,d}+2kd3^r,\qquad
2^\ell y_{0,d}=3^r n_{0,d}+C(\mathbf a),\qquad
0<y_{0,d}<2d3^r.
$$

**Proof.** Induction on the word length gives the displayed affine formula by multiplying its numerator by $3$ and adding $2^{S_j}$ at the next step. At depth zero the odd residue is $1\bmod 2$. Given an odd word prefix of total $S_j$, its landing state varies by $2\cdot3^j$ on its progression. The congruence $3y+1\equiv 2^{a_{j+1}}\pmod{2^{a_{j+1}+1}}$ has one odd solution for $y$ modulo $2^{a_{j+1}+1}$. Since $3^j$ is odd, it selects one lift of the prefix progression modulo $2^{S_{j+1}+1}$. The Chinese remainder theorem gives the representative for $d\mid n$.

Start the height induction with $0<n_{0,d}<d2^{\ell+1}$. Before the last odd step apply the induction bound to the prefix, with the enlarged odd-input bound $2(d2^{a_r})2^{S_{r-1}}$. The induction, with an arbitrary positive integer in place of its multiplier, gives an odd preceding state $y'\le 2d2^{a_r}3^{r-1}-1$. Consequently $3y'+1\le 2d2^{a_r}3^r-2$, and division by $2^{a_r}$ proves the claim. The same inequalities hold for arbitrary positive multipliers, which closes this induction.

For each landing integer, $\lfloor y/(2d3^r)\rfloor=k$, so starts at equal depth and total can collide only at the same index. On $[U,U+h)$ the admissible indices for a word are
$$
[\lceil(U-n_{0,d})/B\rceil,\lceil(U+h-n_{0,d})/B\rceil)\cap\mathbb Z.
$$
If both endpoints are multiples of $B$, this is the same index set for all words and the landing support is contained in $[3^r U/2^\ell,3^r(U+h)/2^\ell)^{\mathrm{odd}}$. This applies on the power-of-two subintervals of length $2^{m-j}$ aligned at that scale for $d=1$, $\ell+1\le m-j$. For general $d$ one may cover by at most $h/B+2$ index periods, with at most $d3^r$ odd landing sites each. The main product is exactly $(d3^r)(h/B)=3^r h/2^{\ell+1}$. The endpoint term is at most $2d3^r$ and is retained when the endpoints lack alignment. $\square$

### Lemma 2. Drift and fiber diameter

Let $m=\log_2 X$, $r\le m/3$, and $0<\delta$ be sufficiently small absolutely. Define $\Omega_{\mathrm{drift}}$ by $|S_r-2r|\le\delta m$ and $S_j\le2j+\delta m$ for $0\le j<r$. Under the independent word law $\Pr(a_i=k)=2^{-k}$ for $k\ge1$,
$$
\Pr(\Omega_{\mathrm{drift}}^c)\le(r+2)e^{-3\delta^2 m/8}.
$$
For two distinct good words at the same total with identical landing and depth, their input difference satisfies $0<|\Delta|<X^\delta(4/3)^r$.

**Proof.** The centered moment generating function is $M(t)=e^{-t}/(2-e^t)$ for $t<\log 2$. The first derivative of $\log M$ is $-1+e^t/(2-e^t)$ and the second is $2e^t/(2-e^t)^2$. It equals $2$ at zero and is at most $3$ in a fixed neighborhood of zero. Integration twice gives $\log M(t)\le 3t^2/2$ there. With $t=\delta/2$, independence and Markov give
$$
\Pr(\pm(S_j-2j)>\delta m)\le e^{-t\delta m}e^{3jt^2/2}\le e^{-3\delta^2m/8}.
$$
The union bound gives the stated factor. For each good word,
$$
0<C(\mathbf a)/3^r=\tfrac13\sum_{j<r}2^{S_j}/3^j\le X^\delta((4/3)^r-1).
$$
Subtracting the two affine identities gives $3^r(n_{0,d}(\mathbf a_1)-n_{0,d}(\mathbf a_2))=C(\mathbf a_2)-C(\mathbf a_1)$. The interval containing both normalized offsets has length $X^\delta((4/3)^r-1)$ and distinct words specify distinct representatives. Lemma 1 identifies their indices, so the bound also holds for the actual starts. For a slice with $|2r-\ell|\le\delta m$, the bound is at most $X^{g\alpha+(1+g)\delta}$. $\square$

### Lemma 3. Smooth counting functions and correlation support

Suppose that $F$ is the inverse of the increasing input function defining the floored sequence. On a block $[U,U+h)\subset[X,3X]$ write $\delta_n=F(n+1)-F(n)$, and assume $0<\delta_n<1/8$, $\delta_n/\delta_U=1+O(h/X+X^{-1})$. Fix a ramp fraction $\rho=X^{-\zeta}$ with $h/X=o(\rho)$ and set $w=\rho\delta_U$. There are periodic smooth majorants and minorants $\Phi^\pm$ of membership at $-F(n)$, with means $\mu^\pm=\delta_U(1+O(\rho))$. For either bump $\Phi$, put $\mu=\int_{\mathbb T}\Phi$ and
$$
J_u(\phi)=\int_{\mathbb T}\Phi(t)\Phi(t-\phi)e(-ut)\,dt.
$$
For integers $u\ne0$ and every $M\ge1$, $|\widehat\Phi(u)|\ll_M\min(\delta_U,w^{1-M}|u|^{-M})$. Also $\operatorname{Var}_{\mathbb T}(J_u)\le2\mu$ for all $u$. If $F(n)=n^\gamma$ and $n,n+\Delta$ are distinct odd starts in the block, then for $0<|\Delta|\le X^\theta/(2\gamma)$ one has $J_u(F(n+\Delta)-F(n))=0$ for all $u$.

**Proof.** The integer interval $[F(n),F(n+1))$ contains at most one integer. The condition that it contains one is $\{-F(n)\}\in[0,\delta_n)$, including the left endpoint. Put $\chi(t)=0$ for $t\le0$ and $\chi(t)=e^{-1/t}$ for $t>0$. The smooth ramp $\chi(t)/(\chi(t)+\chi(1-t))$ equals zero at and below zero and one at and above one, with nonnegative derivative. For the upper bump put its plateau on $[0,\delta_U+w]$ and ramps of length $w$ outside the plateau. For the lower bump put its support in $[0,\delta_U-w]$ and ramps of length $w$ inside that interval. Periodize the functions. For sufficiently large $X$ the support and plateau give the pointwise inequalities at every $n$, including an integral $F(n)$. Their means follow by comparing the plateau and support lengths. Their first derivatives have integral absolute value $2$. The $M$th derivatives have integral absolute value $O_M(w^{1-M})$ by rescaling each ramp. Integration by parts $M$ times, with no boundary terms on $\mathbb T$, gives the Fourier estimate.

Write $\widetilde\Phi=\Phi-\mu$. Expansion gives the exact identity
$$
\widetilde\Phi(t_1)\widetilde\Phi(t_2)
=\Phi(t_1)\Phi(t_2)-\mu^2-\mu\widetilde\Phi(t_1)-\mu\widetilde\Phi(t_2).
$$
Differentiate under the integral for $J_u$, bound the absolute value inside, and integrate in $\phi$. Fubini and translation invariance give $\int|J'_u|\le\int|\Phi(t)|\,dt\int|\Phi'(\phi)|\,d\phi=2\mu$. Overlap is possible only within $\delta_U+3w$ of an integer. On the stated block the phase difference has modulus at least $2(1+O(h/X+X^{-1}))\delta_U$, by parity and the mean-value theorem, and at most $1/2$ since $F'\le\gamma X^{-\theta}$. Thus there is no overlap. The zero Fourier coefficient of the centered product in this case is $-\mu^2$. The same conclusion, with gap cutoff a fixed constant times $1/F'(U)$, follows for the inverse functions in Theorem 1 by the same two inequalities. $\square$

### Lemma 4. Non-aliasing and the zero frequency

Let $r=\lfloor\alpha_0 m/2\rfloor$, $|2r-\ell|\le\delta m$, and let $I$ be a block of length $h\asymp X^{1-\xi}$ in $[X,3X]$. In this and the next lemma suppose $(1+g)\alpha_0<1$, $\alpha_0+\xi<1$, $0<\alpha_0<2/3$ and $d\le X^{\varepsilon_0}$. For $F(n)=n^\gamma$, denote the two progression phases by $t_i(k)=-F(Bk+n_{0,d,i})$, and let $\phi=t_1-t_2$. Normalize a sum of centered landing squares by $P=3^rh/(2^\ell(\mu h/d)^2)$. The normalized off-diagonal zero-frequency contribution is
$$
O\bigl(d\,X^{\theta+\xi-g\alpha_0+20(\delta+\zeta)}\log^2 X\bigr)
$$
if the non-aliasing margin exceeds $20(\delta+\zeta+\varepsilon_0)$.

**Proof.** For the common index set, $|\phi'|\asymp B|\Delta|X^{-1-\theta}$ and $\phi'$ is monotone, because $F''$ has a fixed sign and monotone absolute value. These assertions follow from integrating $F''$ between the two inputs, and differentiating once more. For frequencies $1\le|v|\le V=X^{\theta+4\zeta}$, Lemma 2 gives $|v\phi'|\ll d X^{(1+g)\alpha_0-1+2\delta+4\zeta}$. For large $X$ this is less than $1/2$. Graham–Kolesnik [2, Lemma 2.1] bounds each partial sum by $O(X^{1+\theta}/(|v|B|\Delta|))$. The zero-mode expansion is $\sum_{v\ne0}|\widehat\Phi(v)|^2e(v\phi)$ up to reversal of the frequency sign. Lemma 3 gives $\sum_{1\le|v|\le V}|\widehat\Phi(v)|^2/|v|\ll\mu^2\log X$. For each first word, distinct second representatives are distinct multiples of $d$ in $[1,B)$, so
$$
\sum_{\mathbf a_2\ne\mathbf a_1}|\Delta|^{-1}\le (2/d)\sum_{j\le 2^{\ell+1}}1/j\ll d^{-1}\log X.
$$
There are at most $2^\ell$ first words. Multiplying these bounds by $P$ gives the claim, since $3^r/2^\ell\ll X^{-g\alpha_0+\delta}$. On the omitted frequency tail the Fourier decay with $M>100/\zeta$ gives $O(X^{-10})$ after summing even over $O(X^4)$ terms. For the inverse powers with a logarithmic factor or the inverse sub-polynomial functions of Theorem 1, the same proof uses $|F''|=X^{-1-\theta+o(1)}$ and the fixed sign of $F'''$. The $o(1)$ is uniform on $[X,3X]$ for each fixed input function and can be bounded by $\zeta$ for all sufficiently large $X$. $\square$

### Lemma 5. Localized third derivatives and the admissible polygon

Use the block, word and normalization of Lemma 4. Suppose also
$$
\begin{split}
&\theta+\xi<g\alpha_0,\qquad \theta+\alpha_0/2<1/3,\qquad
\theta+g\alpha_0/2<1/6,\\
&\min(3\theta/2+\xi,2\theta+\xi/2)<1/6,\qquad
\theta+\xi/2<1/6.
\end{split}
$$
Then the total normalized centered landing squares over every good $\ell$ are $O(X^{-\omega})$ for some $\omega>0$ when the positive auxiliary exponents are sufficiently small in terms of the slacks. The strict projected region at $\xi=\eta$ is $(3-a)\theta+\eta<(2-a)/3$. At $\eta=0$ the third derivative uniquely maximizes the thinness cap among the derivative bounds described below.

**Proof.** Let $S=\sum e(f(k))$ on an integer interval of length at most $L_1\ge1$, with $\lambda\le |f'''|\le C\lambda$ there. For $\lambda\ge1$ use $|S|\le L_1+1$. For $L_1^3\lambda<1$ use $L_1\le\sqrt{L_1}\lambda^{-1/6}$. Otherwise take $N=\max(1,\lfloor\lambda^{-1/3}\rfloor)\le L_1$. Weyl differencing [2, Lemma 2.5] bounds the square by a constant times $L_1^2/N+(L_1/N)\sum_{j<N}|\sum e(f(k+j)-f(k))|$. The second derivative of the difference has modulus between $j\lambda$ and $Cj\lambda$ by integration. The second derivative bound [2, Theorem 2.2] gives $O_C(L_1\sqrt{j\lambda}+1/\sqrt{j\lambda})$. Summing $j^{1/2}$ and $j^{-1/2}$ and substituting $N$ gives $O_C(L_1^2\lambda^{1/3}+L_1\lambda^{-1/3})$ for the square. Taking square roots proves the required inequality. If only one integer occurs, its contribution also satisfies the bound, since $L_1\ge1$.

For each first word, group the second words by identical $y_{0,d}$. Under the iid law each word of total $\ell$ has weight $2^{-\ell}$ and its landing residue modulo $3^r$ is precisely the ternary Syracuse residue of its reversed halving word. The collision energy in [14] therefore gives
$$
\#\{(\mathbf a_1,\mathbf a_2):y_{0,d,1}=y_{0,d,2}\}
\le C r\,2^{2\ell}/3^r,
$$
including the diagonal. Indeed the total mass of any fixed-total residue is at most its unrestricted mass, and its square is at most the square of that unrestricted mass. Equality modulo $2d3^r$ implies equality modulo $3^r$.

For distinct words apply the centering identity of Lemma 3. The nonzero modes of its product term are $J_u(\phi(k))e(ut_1(k))$. The phase derivative satisfies $|(ut_1)'''|\asymp |u| B^3 X^{-2-\theta}$. Uniformly on an interval in one crossing, summation by parts costs at most $3\mu$ times the supremum of the untapered partial sums. In fact $\phi$ is monotone, and its image in a crossing has length $O(\mu)$ and lies in one period, so the variation is at most $2\mu$. Its supremum is at most $\mu$. There are $O(1+|\Delta|X^{-\theta-\xi})$ crossings because the phase variation across the block is $O(|\Delta|X^{-\theta-\xi})$, and each has length at most
$$
O\bigl(\min(h/B,X/(B|\Delta|))\bigr)
$$
by $|\phi'|\asymp B|\Delta|X^{-1-\theta}$. Both upper bounds tend to infinity uniformly under the margin assumptions, so counting endpoints adds at most a constant factor. By gap exclusion only $|\Delta|\gg X^\theta$ occurs. For the Fourier tail of $J_u$, the product rule gives an $L^1$ bound $C_M w^{-M}$ for its $M$th derivative in $t$. Thus $\sum_{|u|>V}|J_u|\ll_M V(wV)^{-M}$. Here $wV\gg X^{2\zeta}$, including for the other inverses whose derivatives satisfy the bounds below. With integer $M>100/\zeta$ this is $O(X^{-100})$. The same derivative bound holds for the diagonal and one-variable functions. The number of word pairs and indices times $P$ is $O(X^{10})$, so the omitted normalized terms give $O(X^{-90})$. Hence $|u|\le V$ suffices.

Multiply by $P$ and sum in $u$. Integral comparison gives $\sum_{1\le |u|\le V}|u|^{1/6}\ll V^{7/6}$ and $\sum_{1\le |u|\le V}|u|^{-1/6}\ll V^{5/6}$. After factoring out $X^{\theta/6}$ and $X^{-\theta/6}$ respectively, both frequency sums are at most $O(X^{\theta+5\zeta})$. The common normalization is therefore at most
$$
P\,(Cr\,2^{2\ell}/3^r)\,\mu X^{\theta+5\zeta}
=\frac{Cr d^2 2^\ell X^{\theta+5\zeta}}{\mu h}
\ll Cr d^2 X^{\alpha_0+2\theta-1+\xi+20(\delta+\zeta)}.
$$
The derivative factors with $|u|$ replaced by $X^\theta$ are $d^{1/2}X^{\alpha_0/2-1/3+O(\delta)}$ and $d^{-1/2}X^{1/3-\alpha_0/2+O(\delta)}$, respectively. Below all losses including powers of $d$, $r$ and logarithms can be bounded by $X^{100(\delta+\zeta+\varepsilon_0)}$ for sufficiently large $X$.

In **Case 1a**, $|\Delta|\ge X^{\theta+\xi}$ and the product of crossing count and length is $O(h X^{-\theta}/B)$. This gives exponent $\theta+\alpha_0/2-1/3$ after using the first derivative factor. In **Case 1b**, $|\Delta|<X^{\theta+\xi}$ and the number of crossings is bounded. Instead of the collision-energy count, sum the length bound $O(X/(B|\Delta|))$ using the harmonic inequality in Lemma 4 for each first word. The total length is $O(X\log X/d^2)$. Multiplication by $P\mu V$ and the first derivative factor gives exponent $2\theta+\xi-g\alpha_0+\alpha_0/2-1/3$, bounded above by the Case 1a exponent.

In **Case 2a**, $|\Delta|\ge X^{\theta+\xi}$ and count times the square root of length is $O(|\Delta|^{1/2}X^{-\theta-\xi}\sqrt{X/B})$. Lemma 2 and the second derivative factor give exponent $\theta+g\alpha_0/2-1/6$. In **Case 2b**, there are boundedly many crossings of length at most $O(X^{1-\max(\theta,\xi)}/B)$. This gives exponent $\min(3\theta/2+\xi,2\theta+\xi/2)-1/6$.

For each one-variable term the Fourier coefficients are bounded by $C\mu^2$ after multiplication by the outside mean. Direct application of the two derivative terms on the common index set of length $O(h/B)$, with the same collision-energy count and the same two frequency sums, gives exponents $\theta+\alpha_0/2-1/3$ and $\theta+\xi/2-1/6$. For the diagonal, $\widetilde\Phi^2$ has mean at most $C\mu$ and coefficients at most $C\mu$ by direct integration, since $0\le\Phi\le1$. Its normalized mean gives $O(X^{\theta-g\alpha_0+\delta})$, using at most $2^\ell$ words of length $O(h/B)$ each. Its other modes give at most the one-variable estimates, using $2^\ell$ instead of $Cr2^{2\ell}/3^r$ and absorbing the coefficient loss by $\theta+\xi<g\alpha_0$. Lemma 4 bounds the remaining off-diagonal zero mode. For the other inverses, the derivative formulas in Theorem 1 put each of $X^\theta F'(n)$, $X^{1+\theta}|F''(n)|$ and $X^{2+\theta}|F'''(n)|$ between $X^{-\zeta/10}$ and $X^{\zeta/10}$ for all sufficiently large $X$, uniformly on the block. Keep the cutoff $X^{\theta+\xi}$ in the case split. The number of crossings is now $O(1+|\Delta|X^{-\theta-\xi+\zeta/10})$, their lengths are $O(\min(h/B,X^{1+\zeta/5}/(B|\Delta|)))$, and gap exclusion gives $|\Delta|\gg X^{\theta-\zeta/10}$. These extra factors cost at most $X^\zeta$ in each product of a crossing count and a length or its square root. The extra factors from the phase derivatives and the normalization cost at most another $X^\zeta$. Both are covered by $X^{100(\delta+\zeta+\varepsilon_0)}$. The number of totals is $O(m)$, so one can take one quarter of the least positive slack as a power saving in the sum by choosing $100(\delta+\zeta+\varepsilon_0)$ smaller than one quarter of that slack.

For the projection, the first two strict inequalities require $\alpha_0>(\theta+\eta)/g$ and $\alpha_0<2/3-2\theta$. Elimination gives $(1+2g)\theta+\eta<2g/3$. To check sufficiency set $\alpha_0=(\theta+\eta)/g$ first, then move it slightly upwards. Both $\theta+g\alpha_0/2$ and $\min(3\theta/2+\eta,2\theta+\eta/2)$ are bounded by the maximum of $3\theta/2+\eta/2$ for the former and the minimum of the two affine expressions for the latter. The former is at most $3\theta_*^{(3)}/2<1/6$ on the closed triangle. For the latter, along the sloping edge its maximum occurs where $\eta=\theta$, or at an endpoint. Its values there are $(5/2)(2g/3)/(2+2g)$, $g/3$ and $3\theta_*^{(3)}/2$, all less than $1/6$ by substitution of $207518749/10^9<g<207518750/10^9$. The $\theta+\eta/2$ maximum is at a vertex and is less than $1/6$. Also $(1+g)\alpha_0\le (1+g)2/3<1$, and $\alpha_0+\eta\le2(1+g)/3<1$. This verifies all strict slacks after a sufficiently small increase at each interior point.

For derivative-order comparison restrict to $\eta=0$ and use the two standard bounds in [2, Theorem 2.6], $L_1\lambda_q^{1/(2Q-2)}+L_1^{1-2/Q}\lambda_q^{-1/(2Q-2)}$ with $Q=2^{q-1}$. For surviving gaps $\asymp X^\theta$ or larger, the crossing count times length is $O(h X^{-\theta}/B)$, and the shortest bound on a crossing at the maximum gap has scale $X^{1-(1+g)\alpha_0}$. The derivative parameter at frequency scale $X^\theta$ has scale $X^{q\alpha_0-(q-1)}$. Substitution gives the two inequalities
$$
q\alpha_0+(2Q-2)\theta<q-1,\qquad
\theta-\frac{q\alpha_0-(q-1)}{2Q-2}-\frac{2}{Q}(1-(1+g)\alpha_0)<0.
$$
For $q=2,3,4$, the coefficient of $\alpha_0$ in the second inequality is positive, so inserting the lower boundary $\alpha_0=\theta/g$ gives the minimum of the two separate thinness caps for each order. The first inequality gives $\theta<g(q-1)/(q+(2Q-2)g)$. This cap decreases strictly for $q\ge3$ since the sign of its consecutive difference is the sign of $1-g((q-2)2^q+2)$, which is negative at $q=3$ and decreases thereafter. The third order reaches its first cap since its second cap is $1/9$, strictly larger. The second-order first cap is smaller than the third-order cap. Thus order three is the unique maximizer for these bounds. For order four the second inequality gives the smaller cap recorded in Table 1. The order-five inequalities themselves admit $\alpha_0=3/5$ and $\theta=1/1000$: the first gives $3+30/1000<4$ and the second reduces to $30/1000<-1/4+(5-\tfrac{15}{4}(1+g))(3/5)$. The right side exceeds $30/1000$ by the certified enclosure for $g$. For $q\ge6$ the second inequality requires $(2Q-2)\theta < 5-q-4/Q+(q-4(1+g)(1-1/Q))\alpha_0$. The coefficient of $\alpha_0$ is positive, and at $\alpha_0\le2/3$ the right side is at most $5-q/3-8(1+g)/3 + (8(1+g)/3-4)/Q<0$. $\square$

## 3. Landing laws and transfer interface

The comparison is first made for a joint law that includes the division count. Marginalizing gives an integer endpoint law, while a short interval permits the count to be read back from the endpoint itself.

### Theorem 1. Short and full intervals

Let $\theta,\eta\ge0$, $(3-a)\theta+\eta<(2-a)/3$, and choose $\alpha_0$ as in Lemma 5. Put $A_I=I\cap d\mathbb Z\cap(2\mathbb Z+1)$ and $B_I=A_I\cap S_c$ for $1<c<c_*^{(3)}$. There exist $\kappa,\varepsilon_0>0$ such that, for all sufficiently large $X$ and all $d\le X^{\varepsilon_0}$ with $(d,6)=1$, the following hold.

1. For fixed $\eta>0$, $I=[X,X+X^{1-\eta})$, and $Z_r(n)=(\mathrm{Syr}^r(n),L_r(n))$, one has $d_{\mathrm{TV}}((Z_r)_*\mathbf U_{B_I},(Z_r)_*\mathbf U_{A_I})=O(X^{-\kappa})$. The same short-interval statement holds for $\lfloor m\exp((\log m)^\beta)\rfloor$, fixed $0<\beta<1$, with $\theta=0$ and total $0<\eta<(2-a)/3$.
2. For $\eta=0$ and $I=[X,2X)$, $d_{\mathrm{TV}}((Z_r)_*\mathbf U_{B_I},(Z_r)_*\mathbf W_{-\theta,A_I})=O(X^{-\kappa})$. On translated fixed-ratio shells contained in $[X,3X]$ the same estimate holds, including shells whose endpoint is at least a fixed positive fraction of $X$ from the other endpoint. With $d=1$ the conclusion extends to $\lfloor\kappa_1 m^c+\beta_1\rfloor$ for fixed $\kappa_1>0,\beta_1\in\mathbb R$, to $\lfloor m^c(\log m)^A\rfloor$ for fixed $A\in\mathbb R$, and to the sub-polynomial family of (1) at $\theta=0$. In these cases use the normalized inverse derivative weight.
3. For $d=1$, $\eta=0$, and $1<c<c_*^{(3)}$, the two endpoint laws against the unweighted reference have distance at least
$$
\tfrac12\int_1^2\left|1-\frac{1-\theta}{2^{1-\theta}-1}u^{-\theta}\right|\,du-O_c(X^{-\kappa}).
$$
The integral is positive.
4. For $\eta>0$, on every good word in (1), with $y=\mathrm{Syr}^r(n)$ one has $\ell=\mathrm{round}(\log_2 X+ra-\log_2 y)$ once $X$ is sufficiently large.

**Proof.** Let $\sigma>0$ be the least slack among the inequalities of Lemmas 4–5 at $\xi=\eta$, including $2/3-\alpha_0$ and $1-\alpha_0-\eta$. Choose $\delta,\zeta,\varepsilon_0$ with $1000(\delta+\zeta+\varepsilon_0)<\sigma$. Divide $I$ into $\lceil X^{2\zeta}\rceil$ equal half-open blocks, so $h\asymp X^{1-\eta-2\zeta}$ and use $\xi=\eta+2\zeta$. In each block evaluate Lemmas 3–5. There are at most $3^rh/2^{\ell+1}+2d3^r$ support sites by Lemma 1, and the second term is bounded by the first times $O(X^{-(1-\xi-\alpha_0-\delta-\varepsilon_0)})$. Cauchy–Schwarz on the difference between the weighted pushforward of either bump and the constant $\mu$ gives an $\ell^1$ error $O(\mu h X^{-\sigma/8}/d)$ at each good total. Sum over $O(\log X)$ totals and sandwich the true count pointwise. The two means differ by $O(\rho F'(U))$, so the true good-count vector is within $O(F'(U)(h/d)(X^{-\zeta}+X^{-\sigma/16}))$ in $\ell^1$ of the reference vector multiplied by $F'(U)$.

For the reference, the normalized true good-word mass of a single cylinder is $(h/B+O(1))/(h/(2d)+O(1))$. The iid mass is $2^{-\ell}$. Up to total $2r+\delta m$, summing the differences is $O(d2^{2r+\delta m}/h)$: at each total use $\binom{\ell-1}{r-1}\le2^{\ell-1}$ and sum the geometric series. The reference bad-word probability is therefore $O(X^{-c_2})$ with any $c_2<\min(3\delta^2/(8\log 2),1-\xi-\alpha_0-\delta-\varepsilon_0)$ by Lemma 2 and complementation.

To complete the argument, apply the single-phase estimate from Lemma 5 to the full odd progression in the block, with spacing $2d$. Its zero term is $\mu(h/(2d)+O(1))$. Dividing the oscillatory part by $\mu h/d$ gives $O(X^{\theta-1/3+20(\zeta+\varepsilon_0)}+X^{\theta+\xi/2-1/6+20(\zeta+\varepsilon_0)})$. This follows by summing $|u|^{1/6}$ and $|u|^{-1/6}$ with the bounds in Lemma 3, then substituting the length $h/(2d)$ into the third-derivative estimate. Both exponents are negative by the chosen margins. Sandwiching gives the full thin count $F'(U)(h/(2d)+O(1))(1+O(X^{-c_3}))$ where one can take
$$
c_3=\tfrac12\min\bigl(\zeta,\ 1/3-\theta-20(\zeta+\varepsilon_0),\
1/6-\theta-\xi/2-20(\zeta+\varepsilon_0)\bigr)>0.
$$
Subtract the good count from the full count to bound the thin bad-word mass. This passage uses only the equality between total mass and the sum of good and bad masses. Consequently any $\kappa>0$ smaller than $\min(\zeta,\sigma/32,c_2,c_3)/2$ works after normalization.

The block means equal $F'(n)(1+O(X^{-\xi}))$ throughout their blocks. Summing the unnormalized bounds proves the stated comparison against the exact derivative weight. On a short interval that weight differs from a constant by relative $O(X^{-\eta})$, so take $\kappa<\eta$ there. For the power inverse $F'= \gamma n^{-\theta}$. For the shifted and scaled power, $F'$ is a constant times $(n-\beta_1)^{-\theta}$. For the logarithmic power, write $m=e^v$ and $\log n=cv+A\log v$. Then $d v/d\log n=(c+A/v)^{-1}=\gamma+O(1/\log n)$, with each successive logarithmic derivative $O((\log n)^{-2})$. Applying $d/dn=n^{-1}d/d\log n$ yields $F'(n)=n^{-\theta+o(1)}$ and $F^{(j)}(n)=(\prod_{i=0}^{j-1}(\gamma-i)+O(1/\log n))F(n)n^{-j}$ for $1\le j\le3$, by differentiating the preceding identity. For the sub-polynomial input the equation is $\log n=v+v^\beta$. Let $p(v)=1+\beta v^{\beta-1}$. Direct differentiation gives
$$
F'=F/(np),\qquad F''=\frac{F}{n^2p^2}(1-p-p'/p).
$$
Since $p-1=\beta v^{\beta-1}$, $p'=O(v^{\beta-2})$ and $p''=O(v^{\beta-3})$, the bracket is $-(p-1)(1+O(1/v))$ and its derivative is $O(v^{\beta-2})$. Differentiating $F''$ gives $F'''=-F''n^{-1}(1+O(v^{\beta-1}))$. Thus $F^{(j)}(n)$ has modulus $X^{1-j+o(1)}$ for $j=1,2,3$, uniformly on $[X,3X]$, with the required signs and $F'<1/8$ eventually. The same formulas give the relative variation needed by Lemma 3 and the fixed-sign third derivative needed by Lemma 4.

For (3), use the fractional part of $\log_2 y-ra-\log_2 X$ to estimate $\log_2(n/X)$. On good words the affine correction in log units is $O(X^{-1+g\alpha_0+\delta})$ by Lemma 2. The density $\gamma u^{-\theta}/(2^\gamma-1)$ crosses $1$ at a unique interior $u_0$, since it is continuous, strictly decreasing and has integral one. Test the fractional coordinate on $[0,\log_2 u_0]$. Disagreement with the input test occurs in the bad-word set or within $O(X^{-1+g\alpha_0+\delta})$ of a boundary. The latter intervals have relative mass $O(X^{-1+g\alpha_0+\delta}+X^{-\gamma})$ on $S_c$ by counting all its elements there via its inverse, and $O(X^{-1+g\alpha_0+\delta}+X^{-1})$ on the odd reference by counting integers. The odd count on each of $[X,u_0X]$ and $[X,2X)$ equals the integrated inverse derivative divided by two, up to the power error from the single-phase estimate. Dividing by the full-shell counts gives the displayed density discrepancy up to $O(X^{-\kappa})$, reducing $\kappa$ if necessary. The integral formula follows because the two densities have integral one and their difference changes sign once.

For (4), take the logarithm of $y=(3^r n+C(\mathbf a))/2^\ell$. Its difference from the expression defining $\ell$ is $\log_2((n+C(\mathbf a)/3^r)/X)$, lying between $0$ and $(X^{-\eta}+X^{-1+g\alpha_0+\delta})/\log 2$. This tends to zero and is eventually less than $1/2$. $\square$

### Power-Thin Black-Box Transfer Interface

| Input contract | Output guarantee |
|---|---|
| A. A bounded function $F$ on positive landing integers | Its expectation changes by at most $2\|F\|_\infty d_{\mathrm{TV}}$. For an event the factor is $1$. |
| B. An event whose membership is preserved along the discarded prefix | Its error is at most endpoint TV plus the two probabilities of a prefix failure. |
| C. A function of the landing integer and exact shortcut or ordinary clock | Use $(y,\ell)$ from Theorem 1. Its TV error is at most the joint TV error. In a short shell the rounded endpoint clock adds at most both recovery-failure probabilities. |
| D. A reference event of probability $X^{-o(1)}$ whose witnesses survive a specified prefix removal | The absolute TV error $X^{-\kappa}$ is negligible relative to its probability. The removed prefix costs at most its known maximum duration. |

For A subtract the expectations and bound by the supremum norm times the absolute sum. For B write the difference as the sum of the two prefix errors and the endpoint difference. For C take the inverse image of each measurable event under the common function. For D, if $P\ge X^{-\tau(X)}$ with $\tau(X)\to0$, then $X^{-\kappa}/P\le X^{-\kappa/2}$ eventually.

## 4. Composable transfers

A tail event keeps its membership when an initial high portion of the orbit is removed. Persistent height exceptions use the endpoint differently, since they require a uniform height floor through the removed steps and a shortened deadline thereafter.

### Theorem 2. Tail-event densities and odd-witness transfer

Let $1<c<c_*^{(3)}$. If $E\subseteq\mathbb Z_{\ge1}$ has $\mathbf1_E(n)=\mathbf1_E(Tn)$ outside a finite set, then
$$
\underline d_{\mathrm{nat}}(E)\le\underline d_{S_c}(E)
\le\overline d_{S_c}(E)\le\overline d_{\mathrm{nat}}(E).
$$
This implies positive lower predecessor density at least $c_0/u$ for every $u\ge1$ with $3\nmid u$, and the natural-density upper error for integer orbit-minimum exceptions transfers with constant one. The unmarked limiting occupation laws of [13] transfer in TV with their order of limits. The marked and terminal conclusions transfer when their integer laws with the required tail property exist.

On $I=[X,X+H)$ with $H=\lfloor X^{1-\eta}\rfloor$, $\eta>0$ in the polygon, put $L=\log_2 H$, $K=\lceil L/g\rceil$ and $\ell_{\max}=\lfloor(\alpha_0+\delta)m\rfloor$. Then for $\epsilon=\epsilon(H)\to0^+$ and $\epsilon^2L\to\infty$ the probability for $\mathbf U_{S_c\cap I^{\mathrm{odd}}}$ of staying above $(X+H)H^{-1+\epsilon}$ for all $0\le t\le K-\ell_{\max}$ is at least $\exp(-(2g/a^2+o(1))\epsilon^2L)$. This also holds for the stated sub-polynomial family at fixed admissible $\eta>0$. On full dyadic shells for that family the same exponential lower bound holds at a deadline $K(1-o(1))$, with $H=X$.

**Proof.** On good words each shortcut satisfies $Tz\ge z/2$, hence every site through time $L_r(n)$ is at least $X^{1-\alpha_0-\delta}$ up to a constant for $n\asymp X$. On an odd-to-odd segment exactly one shortcut performs the multiplication and first division, followed by $a_i-1$ halvings. Its duration is exactly $a_i$. It follows that all shortcut sites through $\mathrm{Syr}^r(n)$ eventually exceed the largest defect of $E$. Therefore Contract B applies to the good word and the proof of Theorem 1 bounds the exceptional mass uniformly. The same argument identifies a truncated minimum or an eventual entrance clock from the landing and the relevant exact elapsed clock. The ordinary clock is $r+L_r(n)$ because the odd multiplication uses one additional step in the unshortened map.

For even starts write $n=2^j u$ with $u$ odd. On a shell at scale $X$, take $j\le J=\lfloor\varepsilon_2\log_2 X\rfloor$ with $\varepsilon_2>0$ sufficiently small. On $u\asymp X/2^j$, use inverse $F(2^j u)$, whose derivative of order $k$ is $2^{jk}F^{(k)}(2^j u)$. With scale $X'=X/2^j$ each derivative differs in scale from the proof of Theorem 1 by at most a factor $X^{O(\varepsilon_2)}$ explicitly bounded by $X^{4\varepsilon_2}$ for $1\le k\le3$, and similarly for the reciprocal factors. Shrinking $\varepsilon_2$ preserves all strict margins. The fast bound applies uniformly because the coefficients after chain differentiation are the same fixed power coefficients, or the logarithmic asymptotic coefficients above evaluated on $[X,3X]$. The initial $j$ halvings stay above $X/2^J$, so membership remains valid through those halving steps as well. For the discarded even tail apply Lemma 3 and [2, Theorem 2.2] to the single progression of spacing $B_2=2^{J+1}$. For a shell, subdivide into blocks of length $h\asymp X^{1-2\zeta}$. The two oscillatory terms before normalization are bounded by
$$
O\bigl(h X^{-1/2+8\zeta}+
 B_2^{-1}X^{1/2+8\zeta}\bigr).
$$
Indeed $|u(F(B_2 k))''|\asymp |u| B_2^2 X^{-1-\theta}$, the bump coefficients are $O(X^{-\theta})$, and the frequency sums through $X^{\theta+4\zeta}$ have sizes $O(X^{3(\theta+4\zeta)/2})$ and $O(X^{(\theta+4\zeta)/2})$. Summing over the blocks gives $O(X^{1/2+10\zeta})$, while the mean is $O(X^{1-\theta}/2^J)$. The corresponding integer reference weight of the tail is also $O(X^{1-\theta}/2^J)$. The derivative estimates for the other input functions incur an additional $X^{o(1)}$ in these bounds.

Summing the parity strata and then dyadic shells, including a terminal partial shell, gives
$$
\#(E\cap S_c\cap[1,Y])=\sum_{n\le Y}\gamma n^{-\theta}\mathbf1_E(n)+o(Y^{1-\theta}).
$$
For a terminal partial shell of relative length less than $\epsilon_1$ the inverse count is $O(\epsilon_1 X^{1-\theta}+1)$ and its weighted reference has the same bound. For length at least $\epsilon_1 X$ the uniform shell proof applies. First let $Y$ grow and then $\epsilon_1$ decrease. Let $A_E(t)=\#(E\cap[1,t])$. Partial summation gives $\gamma Y^{-\theta}A_E(Y)+\gamma\theta\int_1^Y A_E(t)t^{-\theta-1}\,dt$. If $A_E(t)\le (\overline d_{\mathrm{nat}}(E)+u)t$ for all sufficiently large $t$, the expression is at most $(\overline d_{\mathrm{nat}}(E)+u)Y^{1-\theta}+O_u(1)$, since $\gamma(1+\theta/(1-\theta))=1$. The lower bound follows by applying the upper bound to the complement and sending $u$ to zero. The inverse derivative weights for the scaled power and for $m^c(\log m)^A$ are eventually decreasing by the derivative formulas above. The same proof works with $\int_1^Y F'(t)\,dt=F(Y)+O(1)$ in the denominator: the identity $YF'(Y)-\int_1^Y t F''(t)\,dt=\int_1^Y F'(t)\,dt+F'(1)$ replaces the power evaluation, taking a fixed lower endpoint in the domain of $F$.

For a predecessor set of a fixed target $u$, every sufficiently large start hits $u$ exactly when its successor does. Apply [12, Theorem 2] and the density inequality. For $E=\{n:\min_{t\ge0} T^t(n)>N_0\}$ the defect is contained in $[1,N_0]$. Applying the bounds of [10,11] gives the rate $\exp(-c'(\log\log N_0)^2)$ where it is supplied by the integer result. Taking $N_0$ large and then using any $f(m)\to\infty$ proves almost boundedness for the power, scaled power and logarithmic power. For square-free inputs in $S_c$, [8] gives a positive proportion in the range at issue. Restricting the exception to those inputs and dividing by that proportion gives the same rate up to a constant. At a fixed microscopic band scale the finite count vector of [13] is unchanged after deletion of a prefix above all bands and the passage level. Each vector value thus gives an eventual tail event, and there are finitely many count values at that fixed scale. Apply the density equality value by value to get identical limiting laws in TV and then use the limit as the band scale grows. For marked and terminal observables use the same argument for tail-event tests wherever the integer law is supplied with the absorption hypotheses of [13,15]. The initial factor counts $\omega(n)$ and $\Omega(n)$ in [18] are functions of the source. Their transfer would require an additional comparison with the corresponding source marks. For [17] the interface transports a Benford statistic measured from the landing state with the same clock and reference law; participation of the whole discarded prefix requires a separate bound.

For persistent exceptions use the following five steps.

1. The reusable inverse blocks of [20] have odd sources and odd roots. A concatenation of those blocks used in its lower bound starts odd, and yields probability at least $\exp(-(2g/a^2+o(1))\epsilon^2L)$ on the odd reference. Normalizing by the odd count instead of $H$ changes the logarithm by $O(1)$.
2. Remove from this reference witness set the words with $L_r>\ell_{\max}$. By the cylinder comparison and Lemma 2 these have probability $O(X^{-\kappa_1})$ for some fixed $\kappa_1>0$. This error is $o(\exp(-(2g/a^2+o(1))\epsilon^2L))$, since $\epsilon^2 L=o(\log X)$.
3. Every good reference witness reaches its landing $y$ at shortcut time $L_r$ and $T^t(y)$ exceeds the same threshold for $0\le t\le K-\ell_{\max}$. The event defined by these inequalities is a function of $y$. Apply Contract D and discard the thin bad words, at a total additional cost $O(X^{-\min(\kappa,\kappa_1)})$ after reducing $\kappa_1$ to bound both input errors.
4. Each retained thin start stays above $X^{1-\alpha_0-\delta}$ during its prefix. The target threshold is $X^{\eta+o(1)}$ by the definition of $H$ and $\epsilon\to0$. Since $\alpha_0+\delta+\eta<1$, the prefix clears the threshold. Following the landing witness then covers all times through $K-\ell_{\max}$ from the start.
5. Rounding contributes $O(1)$ to the deadline. Since $L=(1-\eta)m+o(1)$, its retained fraction is $1-g(\alpha_0+\delta)/(1-\eta)+O(1/\log X)$. The TV error changes the logarithm of the probability by $o(1)$ and the stated rate coefficient follows. For fixed $\eta>0$, this proof requires $\alpha_0>\eta/g$ even when $\theta=0$.

For the full-shell Hardy conclusion, work with the inverse derivative reference of the full-shell argument in Theorem 1. On $[X,2X]$, $F'(u)/F'(X)$ is bounded above and below by absolute positive constants for all sufficiently large $X$ for each fixed $\beta$, since the logarithmic derivative of $F'$ is $O(1/u)$. Therefore the reference odd witness probability from [20] loses at most a fixed factor. For each integer $j\ge1$ fix $\alpha_{0,j}=1/(10j)$ and choose $0<\delta_j<\alpha_{0,j}$ small enough for Lemmas 2–5 at $\theta=\eta=0$. The positive TV and bad-word exponents may now depend on $j$. For the given function $\epsilon(X)$, choose increasing cutoffs $X_j\ge e^j$ so that, for $X\ge X_j$, the sum of these two errors at the $j$th horizon is at most $1/j$ times the reference witness lower bound. Such $X_j$ exist because each error is a fixed negative power at fixed $j$, whereas the lower bound is $X^{-o(1)}$. Also require all prefix floor and cutoff estimates to hold for $X\ge X_j$. Use the $j$th horizon when $X_j\le X<X_{j+1}$. Then $j\to\infty$, $\ell_{\max}/K\le g(\alpha_{0,j}+\delta_j)+O(1/\log X)=o(1)$, and the multiplicative loss is bounded away from zero. Its logarithm is $O(1)=o(\epsilon^2L)$, which gives the same rate coefficient at the near-full deadline. $\square$

### Theorem 3. Forward-invariant sets

Forward invariance makes membership an implication at every sampled time. Averaging over a range of depths permits a fixed density cutoff in the ternary endpoint variable.

Let $1<c<c_*^{(3)}$ and let $E\subseteq\mathbb Z_{\ge1}$ satisfy $T(E)\subseteq E$. Then $\overline d_{S_c}(E)\le C_c\overline d_{\log}(E)$. The same bound, with a constant allowed to depend on $b$, holds for the shortcut $T_b(n)=(3n+b)/2$ on odd $n$ and $n/2$ on even $n$, for any fixed odd $b$ coprime to $6$, for sets satisfying $T_b(E)\subseteq E$ as subsets of the positive integers. In the hypotheses of [9, Theorem 1.1] this transfers the logarithmic-density almost-boundedness conclusion to relative natural density on $S_c$.

**Proof.** Choose a closed nonempty interval $[\alpha_1,\alpha_2]$ of positive length strictly inside the open horizon constraints of Lemma 5 with $\eta=0$. On $[X,2X)$, $X=2^m$, let $R_i=\lfloor\alpha_i m/2\rfloor$, $R=R_2-R_1+1$, and $m_0=\lfloor m^{1/3}\rfloor$. Thus $m_0=o(R)$, and all margins in Theorem 1 have a common positive lower bound for $R_1\le r\le R_2$. Denote the law of the ternary iid Syracuse residue at depth $m_0$ by $\mu_{m_0}$, and write $W(z)=3^{m_0}\mu_{m_0}(z)$. By [14] the full ternary Haar density $f$ has Haar tail at most $C/t^2$ for $t\ge1$. In particular $\int f^{3/2}<\infty$ by layer cake. Conditional expectation to modulus $3^{m_0}$ and Jensen's inequality give $\int W^{3/2}\le\int f^{3/2}$. Thus $\mu_{m_0}(W>K_0)\le K_0^{-1/2}\int f^{3/2}$. Fix $K_0$ such that this is at most $1/10$.

For each odd start let $G(n)=R^{-1}\sum_{r=R_1}^{R_2}\mathbf1_{W(\mathrm{Syr}^r(n))\le K_0}$, with the argument of $W$ reduced modulo $3^{m_0}$. The affine formula shows that each residue depends only on the last $m_0$ gaps. In one progression of depths modulo $m_0$ these gaps are disjoint. Under the iid word law the bad indicators in that progression are independent and bounded with mean at most $1/10$. If $G<1/2$, at least one progression has bad mean above $1/2$. Hoeffding and the union bound give
$$
\Pr_{\mathrm{iid}}(G<1/2)\le m_0\exp(-8\lfloor R/m_0\rfloor/25).
$$
Here the iid law is used before censoring at a finite total.

To transfer this occupancy estimate to the odd input law, put $M=\lfloor(\alpha_2+\delta)m\rfloor+1$. Words with $L_{R_2}<M$ are determined by the odd residue modulo $2^M$. The excluded iid probability is $O(e^{-3\delta^2m/8})$ by the MGF proof. Under uniform odd integers in the dyadic shell the truncated word law is exactly the iid law since $M\le m$. On $S_c$ the full residue law modulo $2^M$ differs from the uniform odd residue law by $O(X^{-u})$ for some $u>0$. To see it, split into the $h\asymp X^{1-2\zeta}$ blocks as before, where the residue progression length is $h/2^M+O(1)$. Apply Lemma 3 and the third derivative inequality to each residue. The total absolute residue discrepancy, divided by $h X^{-\theta}$, is bounded by a constant times
$$
X^{-\zeta}+2^M/h+
 X^{\theta+(\alpha_2+\delta)/2-1/3+20\zeta}
 +X^{\theta+\zeta-1/6+20\zeta}.
$$
For the first derivative term divide by $\mu h$ after summing the $2^{M-1}$ residues. The factor $h/2^M$ cancels their number and gives $2^{M/2}X^{\theta-1/3+20\zeta}$. For the second term their number cancels the factor $2^{-M/2}$ from the derivative and the factor $2^{-M/2}$ from the square root of the length. The result is $h^{-1/2}X^{\theta+1/3+20\zeta}$. All four quantities are powers with negative exponent for sufficiently small $\delta,\zeta$. The excluded cylinders are the complement of the union of retained cylinders, so this TV estimate transfers both the exclusion and the occupancy bound.

For odd $n$ with $G(n)\ge1/2$ in $E$, every endpoint is in $E$. Consequently the odd thin proportion is bounded by $\Pr(G<1/2)$ plus
$$
\frac2R\sum_{r=R_1}^{R_2}\Pr_{\mathrm{thin}}(\mathrm{Syr}^r(n)\in E,\ W(\mathrm{Syr}^r(n))\le K_0).
$$
Apply Theorem 1 to each summand and bound its weighted reference by at most $2^\theta$ times the uniform odd reference. The resulting error is $O(X^{-\kappa})$ after averaging.

We bound the latter average explicitly. At each $r$, retain good words, at a cost $O(X^{-u_1})$ for some $u_1>0$ by Lemma 2 and the cylinder estimate. At fixed $\ell$ each compatible odd $y$ occupies one index for its word. The normalized probability at $y$ is at most $2/X$ times $2^\ell$ times the joint iid probability at $(\ell,y\bmod3^r)$. It vanishes outside
$$
\tfrac12 X3^r/2^\ell\le y\le 3X3^r/2^\ell.
$$
Indeed the affine correction at a good word is $O(X^{g\alpha_2+\delta})=o(X)$. Inside this window, $2^\ell/X\le 3\cdot3^r/y$. When we replace the joint law by its conditional average modulo $3^{m_0}$, the total cost against the windowed event is $O_A(m_0^{-A})$ by [10, Proposition 3]. For this application the coefficient on a residue modulo $3^r$ and a total is at most $(2^{\ell+1}/X)(X/2^{\ell+1}+O(1))=O(1)$, because one odd residue modulo $2\cdot3^r$ lies above each residue modulo $3^r$. Enlarging to the stated window only multiplies this bound by an absolute constant. We may drop both the drift restriction and the total cutoff in the averaged main term when upper bounding it.

Conditional averaging now bounds the mass at $y$ by the sum over $O(1)$ integers $\ell=m+ra-\log_2 y+O(1)$ of
$$
\frac{6K_0}{y}\max_{m_0\le v\le4m_0}\Pr(S_{r-m_0}=\ell-v).
$$
In this formula the contribution with the sum of the last $m_0$ gaps larger than $4m_0$ has first been removed. The probability of this tail is $O(e^{-c_1 m_0})$ for an absolute $c_1>0$ by the MGF with any sufficiently small fixed $t>0$ for which $\log M(t)<t$. The bounded coefficient argument shows that it costs this amount also in the summed probability. The bound on the remaining contribution follows by conditioning on the last $m_0$ gaps, which determine the low ternary residue and are independent of the first $r-m_0$ gaps.

For $n_1\ge2$ and any integer $k$, the geometric sum obeys
$$
\Pr(S_{n_1}=2n_1+k)
 \le \frac{C}{\sqrt{n_1}}\exp\bigl(-c_2\min(k^2/n_1,|k|)\bigr).
$$
Indeed the atom formula $2^{-u}\binom{u-1}{n_1-1}$ for $u\ge n_1$ has supremum $O(n_1^{-1/2})$ by the central binomial bound at length $u-1\ge n_1-1$. Split the sum into two independent parts with sizes differing by at most one. A total deviation $k$ requires one part to deviate with magnitude at least $|k|/2$. On that part sum the Chernoff bound obtained by taking $|t|=\min(t_0,|k|/(6n_1))$ in $\log M(t)\le3t^2/2$. On the other part use the atom supremum. Summing the two bounds proves the formula.

For fixed $y$ the deviation for $n_1=r-m_0$ differs from $m-\log_2 y-(2-a)r$ by at most $O(m_0+1)$. The latter expression decreases by the fixed positive increment $2-a$ in absolute slope as $r$ increases. Divide its absolute values into bands $[j\sqrt m,(j+1)\sqrt m)$ for integers $j\ge0$. There are $O(\sqrt m)$ depths in each band and $m_0=o(\sqrt m)$. The atom formula gives $O(m^{-1/2}e^{-c_3j})$ for $j\ge2$ and $O(m^{-1/2})$ for $j<2$, with constants uniform over $y$. Summing over $r$ therefore gives $O(1)$ before dividing by $R$. It follows that the reference average is at most
$$
\frac{C}{m}\sum_{\substack{y\le 3X\\y\in E}}\frac1y+
 O_A(m_0^{-A}+e^{-c_1m_0}+X^{-u_1}).
$$
Since $\log(3X)\asymp m$, its upper limit is at most $C\overline d_{\log}(E)$.

For even starts with valuation at most $J$ use the same arguments on the odd part with $F(2^j u)$ as in Theorem 2. The uniform estimates persist with smaller positive margins. The test now uses a shell at scale $X'=X/2^j$, with $m'=\log_2 X'\ge(1-\varepsilon_2)m$. It is still a dyadic shell and has the same occupancy and reference bounds with $m'$ in place of $m$. Forward invariance gives $n\in E\Rightarrow u\in E$. The tail $v_2(n)>J$ has relative mass $o(1)$ by the single-progression bound. Summing strata gives the shell bound. The cumulative bound follows by summing complete shells. For a partial top shell, the same local proof works at fixed fractional length, with the reference estimate multiplied by the reciprocal of that fraction and normalized against the *whole* shell. More directly, bound the count in the top partial shell by the complete-shell upper bound and use that the whole-shell thin count and the cumulative thin count are comparable. This proves the stated density inequality.

For fixed $b$, the affine identity has $bC(\mathbf a)$ in place of $C(\mathbf a)$. The word congruence proof uses only oddness of $b$. On every good prefix the normalized offset is bounded by $|b|X^\delta(4/3)^r=o(X)$, so the high-start states stay positive. Choose the odd representative of the endpoint modulo $2d3^r$ in $(0,2d3^r)$, translating its input representative by the corresponding multiple of $d2^{\ell+1}$. At the original input representative the offset changes the endpoint by at most $|b|3^r X^\delta(4/3)^r/2^\ell=o(d3^r)$. At most one period is therefore needed in either direction. The adjusted input representatives are distinct multiples of $d$ in an interval of length $3d2^{\ell+1}$. The endpoint quotient again fixes the index, the affine subtraction gives the good fiber bound with factor $|b|$, and the harmonic sum changes by at most an absolute factor. Every analytic estimate in Lemmas 3–5 now uses this adjusted index interval and the same phase derivatives in the actual input variable. The ternary residue law is the image under multiplication by the unit $b$, which preserves the energy, low-residue density tail and joint averaging estimate. In the multiclock bounds the endpoint windows still hold because of the good-prefix bound. Thus the same proof applies. In applying [9], use the upper-log-density bound for the forward-invariant exception sets and then send their fixed minimum cutoff to infinity. The set $\{n:3\nmid n\}$ is forward invariant for the original map since $2$ and the odd-branch numerator are units modulo three. It fails backward invariance at every odd multiple of $3$. $\square$

### Theorem 4. Sieve transfer to Piatetski–Shapiro primes

The landing comparison applies to each term of an upper-bound sieve. The excess over the rough indicator is controlled by a lower-bound sieve, while the rough inputs are treated by a stopping-word second moment.

For $1<c<c_*^{(3)}$, let $\mathbb P_c=S_c\cap\mathbb P$. If $E\subseteq\mathbb Z_{\ge1}$ has $\mathbf1_E(n)=\mathbf1_E(Tn)$ outside a finite set, set $\Delta_E=\overline d_{\mathrm{nat}}(E)$. Then
$$
\overline d_{\mathbb P_c}(E)\ll_c \Delta_E^{1/2}\bigl(\log(2/\Delta_E)\bigr)^{3/2},
$$
with value zero at $\Delta_E=0$. In particular $\min_{t\ge0}T^t(p)\le f(p)$ for relative natural density one of $p\in\mathbb P_c$ whenever $f(p)\to\infty$.

**Proof.** Write $I=[X,2X)$ and choose $0<\varepsilon_0<\min(\kappa/20,1/100)$ in Theorem 1, reducing it further if needed. Let $D=X^{\varepsilon_0}$, $s\ge2$ be fixed as $X\to\infty$, and $z_0=D^{1/s}$. Write $\mathcal R_{z_0}$ for the integers free of primes from $5$ through $z_0$. Use the dimension-one Rosser–Iwaniec fundamental lemma weights $\nu_D^\pm(n)=\sum_{d\mid n}\lambda_d^\pm$, supported on squarefree $d\le D$ made of these primes, with $|\lambda_d^\pm|\le1$. The fundamental lemma [6, Theorem 6.9 and Corollary 6.10], [7, Theorem 2.5] gives $\nu_D^-\le\mathbf1_{\mathcal R_{z_0}}\le\nu_D^+$ and, for sufficiently large fixed $s$, an upper-minus-lower main term bounded by $C e^{-c_0s}\prod_{5\le p\le z_0}(1-1/p)$ for absolute $C,c_0>0$. Those hypotheses hold since the divisibility density on odd inputs is $1/d$, the progression remainder is bounded by one, and Mertens' product bound gives dimension one. Summing the remainders gives $O(D)$. Thus
$$
\sum_{I^{\mathrm{odd}}}(\nu_D^+-\mathbf1_{\mathcal R_{z_0}})
\le \sum_{I^{\mathrm{odd}}}(\nu_D^+-\nu_D^-)
\ll X e^{-c_0s}/\log z_0+D.
$$

For each $d$ transfer the eventually invariant indicator exactly through good words and use the bad mass bound from Theorem 1. Its unnormalized error is $O(X^{1-\theta-\kappa'}/d)$ with a fixed positive $\kappa'$ after taking the minimum of the good and bad exponents. Sum absolute errors over $d$ to obtain $O(X^{1-\theta-\kappa'}(1+\log D))$. The same comparison holds for the bounded mass weights used in the block proof, so the weighted sum over the reference has factor $\gamma n^{-\theta}$. Since $\nu_D^+\ge0$ pointwise, primes in $I$ are covered and
$$
\#(\mathbb P_c\cap E\cap I)
\le \gamma X^{-\theta}\left(\#(\mathcal R_{z_0}\cap E\cap I^{\mathrm{odd}})
+\sum_{I^{\mathrm{odd}}}(\nu_D^+-\mathbf1_{\mathcal R_{z_0}})\right)
+O(X^{1-\theta-\kappa'}(1+\log D)).
$$
This uses $\nu_D^+\mathbf1_E\le\mathbf1_{\mathcal R_{z_0}}\mathbf1_E+\nu_D^+-\mathbf1_{\mathcal R_{z_0}}$.

Here is the rough-number form of the stopping estimate in [16]. Put $L_0=\lceil\log z_0\rceil$. Keep odd-start first-crossing words at multiplicative contraction $1/L_0$ with length at most $(\log_2 X)/8$, odd count in the interval $[q_*/2,2q_*]$, $q_*=\log_2 L_0/(2-a)$, and affine offset at most $B_0\ge2$. By [16, Lemma 2.4(3) and §4.1] their discarded binary measure is $O(e^{-c_4 B_0}+L_0^{-c_5}+X^{-c_6})$, with absolute positive constants and $B_0$ fixed. The words or truncated failure cylinders are disjoint moduli of size at most $X^{1/8}$. On any such progression the one-dimensional upper sieve contributes at most $C X/(2^k\log z_0)$, since slopes are powers of $2$, the length is $\gg X^{7/8}$ and the sums of remainders at level $z_0^2$ are $O(z_0^2(\log X)^5)$. Thus each binary-measure error is multiplied by at most $C X/L_0$ with absolute $C$.

The retained words land on $y\in [X/(2L_0),3X/L_0]$ for large $X$. For their multiplicity $M(y)$ over rough starts, the diagonal in $\sum_y M(y)^2$ is $O(X/L_0)$ by the same one-dimensional sieve. For distinct words $w_1,w_2$ with odd counts $h_1\le h_2$, write their affine maps as $(3^{h_i}n+A_i)/2^{k_i}$ with $k_i=|w_i|$. Integrality requires $2^{k_i}y\equiv A_i\pmod{3^{h_i}}$. The congruences are compatible precisely when the landing residue for the second word reduces to that for the first. Their common solutions then have the form $y=y_0+3^{h_2}u$. The input forms $n_i=(2^{k_i}y-A_i)/3^{h_i}$ have slopes $2^{k_i}3^{h_2-h_i}$ and nonzero determinant by [16, Lemma 2.2]. Since $3^{h_i}/2^{k_i}\in[1/(2L_0),1/L_0]$ at the first crossing, the parameter interval has length $O(X/(L_0 3^{h_2}))=O(X/2^{k_2})$ and can be enlarged to length comparable to $X/2^{k_2}\gg X^{7/8}$. For each prime $p\ge5$ each form has one root. The two roots agree precisely when $p$ divides the determinant. The Selberg upper-bound sieve [7, Theorem 5.7] counts at most
$$
C\frac{X}{2^{|w_2|}L_0^2}
  \prod_{p\mid \det,\,p\ge5}(1+2/p).
$$
Indeed the two-dimensional local product is at most this factor times $C(\log z_0)^{-2}$, and the total error at sieve level $z_0^2$ is $O(z_0^2(\log X)^5)$ from the two-root CRT count. Since each word length is at most $(\log_2 X)/8$ and $z_0\le X^{1/100}$, the sieve error is absorbed by the displayed bound uniformly.

For completeness the divisor summation here uses [16, Lemma 4.2] with no $3$-power or squarefull constraints and with both affine test origins equal to zero. The determinant is a nonzero integer of magnitude $O(X^2)$ by the length and offset bounds. The factor at primes $p>\log X$ is $O(1)$, since at most $O(\log X)$ such primes divide the determinant and their reciprocals are at most $1/\log X$. For $L_0^{1/4}<p\le\log X$, the factor is bounded by an absolute constant for sufficiently large $X$, since $L_0\ge(\log X)^{1/2}$ eventually at each fixed $\varepsilon_0,s$. For smaller primes expand the product as $\sum_j 2^{\omega(j)}/j$ over squarefree divisors supported there. The two cases in that lemma bound the weighted compatible pair sum at such a divisor by $C(1+B_0 L_0(\log(2j))^2/j)$, for each fixed $B_0$ and large $L_0$. The constant term sums to $O((\log L_0)^2)=o(L_0)$, and $\sum_j 2^{\omega(j)}(\log(2j))^2/j^2$ over squarefree $j$ converges by comparison with the Euler product at exponent $3/2$. Thus $\sum_y M(y)^2\ll B_0 X/L_0$. In particular the argument uses the divisor and word bounds of [16] at the new sieve cutoff, with an absolute constant for each fixed cutoff exponent and sufficiently large $X$.

For $0<h_0\le1$ with $\Delta_E<h_0$, the number of elements of $E$ in the landing window is bounded by $3h_0 X/L_0$ eventually. Finite-defect invariance holds along the stopping prefix of every odd start in the retained words, since $T^t(n)\ge X2^{-t}\ge X^{7/8}$ for $t\le(\log_2 X)/8$. Cauchy–Schwarz and the discarded estimate give a rough count bounded by $C(X/L_0)(e^{-c_4 B_0}+\sqrt{B_0 h_0}+o(1))$. Take $B_0\asymp\log(2/h_0)$ sufficiently large and then $s\asymp\log(2/h_0)$ sufficiently large. Since $X/L_0\asymp(s/\varepsilon_0)X/\log X$, substitution in the prime upper bound and division by the dyadic prime count from [5, Theorem 1] proves the stated bound with $h_0$ in place of $\Delta_E$. The allowed exponent $c_*^{(3)}$ lies strictly below $2817/2426$. The endpoint $\Delta_E=1$ is immediate from the trivial density bound. Summing across dyadic shells and bounding a partial top shell by the full-shell estimate, using the prime-count asymptotic again, gives the cumulative upper density. Let $h_0$ decrease to $\Delta_E$. Finally apply the result to the fixed-cutoff orbit-minimum exceptions from Theorem 2 and then let that cutoff grow. $\square$

## 5. The fixed-total injectivity boundary

The spacing of a power sequence eventually exceeds the maximum diameter of its controlled collision fibers. In the lower thinness range, a support count yields many starts that land at the same endpoint and with the same elapsed clock.

### Theorem 5. Injectivity, TV separation, and coalescence

Let $c>2/a$, $0<\alpha_0<1$, and $r=\lfloor\alpha_0 m/2\rfloor$. For sufficiently small fixed $\delta>0$ satisfying $g\alpha_0+\delta<\theta$ and $\alpha_0+\delta<1$, $\mathrm{Syr}^r$ is injective on $S_c\cap[X,2X)^{\mathrm{odd}}$ restricted to $\Omega_{\mathrm{drift}}\cap\{L_r=\ell\}$ for any $\ell$. If the restricted thin set is nonempty and the corresponding restricted integer reference has relative mass $p>0$ in the odd shell, the TV distance of the two conditional landing laws is at least $1-O_c(p^{-1}X^{g\alpha_0+\delta-\theta})$. The joint law of $(\mathrm{Syr}^r,L_r)$ on all controlled thin starts has TV distance at least $1-O_c(X^{g\alpha_0+\delta-\theta}+X^{-u_2})$ from the unrestricted uniform odd reference joint law, whenever the controlled thin set is nonempty, with $u_2>0$ specified below. For $c=2$, controlled fixed-total collisions remain impossible for $r\le (1/2-\delta-\epsilon_1)m/(2-a)$ with fixed $\epsilon_1>0$. For $1<c<c_*^{(3)}$ and a horizon of Theorem 1 on a full dyadic shell, all but $o(1)$ of thin odd starts have joint endpoint multiplicity at least $X^{g\alpha_0-\theta-2\delta}$ whenever $g\alpha_0-\theta>2\delta$.

**Proof.** If $\lfloor h^c\rfloor\ge X$, then $h^c\ge X$. By the mean-value theorem $(h+1)^c-h^c\ge c X^\theta$, so consecutive differences on the shell are at least $cX^\theta-1$. If two such starts at depth $r$ and fixed total collide, the subtraction in Lemma 2 applies and their distance is strictly less than $X^{g\alpha_0+\delta}$. The inequalities contradict each other for large $X$. The support of the thin conditional landing law contains at most $O_c(X^{1-\theta})$ sites, by the inverse count for all of $S_c$. Each restricted integer fiber lies in an interval of length $X^{g\alpha_0+\delta}$, so its normalized conditional mass is $O(X^{g\alpha_0+\delta-1}/p)$. Testing on the thin support proves the conditional bound. For the joint law the thin support contains at most $O(X^{1-\theta})$ pairs $(y,\ell)$. Among good reference words each has unconditional reference mass $O(X^{g\alpha_0+\delta-1})$ by the same diameter bound. To cover the discarded reference mass when $r>m/3$, the MGF argument still gives $O(m e^{-5\delta^2m/16})$, since $r\le m/2$ and $3r(\delta/2)^2/2\le3m\delta^2/16$. In the full range $r\le m/2$, the residue counts in Lemma 1 replace the good-word probabilities on the shell by the iid probabilities with total error $O(2^{2r+\delta m}/X)$. Thus any $0<u_2<\min(5\delta^2/(16\log 2),1-\alpha_0-\delta)$ bounds the discarded reference fraction by $O(X^{-u_2})$. Adding this fraction proves the joint-law bound. For odd squares consecutive base integers of the same parity differ by at least two, so their squares in the shell have gap at least $4\sqrt X$. The deterministic fiber bound in Lemma 2 applies at any depth with the stated drift cap, regardless of whether its probability claim applies. Substitution of the new bound on $r$ proves the square assertion.

For coalescence, Theorem 1 and the single-phase count give $\asymp X^{1-\theta}$ thin odd starts, and all but $o(X^{1-\theta})$ are good. At each good total the support interval from Lemma 1, with its two endpoint-period allowances, has $O(3^r X/2^\ell)=O(X^{1-g\alpha_0+\delta})$ sites. Summing over $O(\log X)$ totals bounds the number of distinct joint endpoints. Those with fewer than $X^{g\alpha_0-\theta-2\delta}$ starts account for $O(X^{1-\theta-\delta}\log X)=o(X^{1-\theta})$ inputs. Equality of the joint endpoint makes the meeting synchronous on the shortcut clock. $\square$

For the smooth power sequence the estimates use inverse curvature over the entire shell. For the base-three Cantor integers with digits zero and two, all starts are even because the base is odd and every digit is even. Passing to their odd parts changes the source law and requires a separate residue estimate. Odd squares furnish an explicit near-square example where the initial valuation is always two, since $n^2\equiv1\bmod8$ for odd $n$. They also exhibit the spacing-based obstruction just proved. Neither example is covered by the positive thinness region on the strength of its counting function alone.

## 6. Finite arithmetic certificates

The exact arithmetic replays certify rational polytope and sieve inequalities and finite-scale witnesses. The asymptotic conclusions use the symbolic proofs in Sections 2–5. Each decimal interval in Table 1 has outward-rounded endpoints. Deadline ratios refer to the limiting expression in Theorem 2 with $\delta=1/100$.

**Table 1.** Certified constants and finite examples.

| Quantity | Exact input or witness | Decimal enclosure |
|---|---|---|
| $a$ | — | [1.584962500, 1.584962501] |
| $\lambda_0$ | — | [0.207518749, 0.207518750] |
| $c_{\mathrm{info}}$ | — | [1.261859507, 1.261859508] |
| $\alpha_*^{(2)}$ | — | [0.414072245, 0.414072246] |
| $\theta_*^{(2)}$ | — | [0.085927754, 0.085927755] |
| $c_*^{(2)}$ | — | [1.094005430, 1.094005431] |
| $\alpha_*^{(3)}$ | — | [0.471130035, 0.471130036] |
| $\theta_*^{(3)}$ | — | [0.097768315, 0.097768316] |
| $c_*^{(3)}$ | — | [1.108362760, 1.108362761] |
| $\eta_{\max}$ | — | [0.138345833, 0.138345834] |
| $q=4$ cap | — | [0.033133254, 0.033133255] |
| Deadline example 1 | (1/100, 3/25, 16/25, 1/100) | [0.846719105, 0.846719106] |
| Deadline example 2 | (1/25, 2/25, 29/50, 1/100) | [0.866917323, 0.866917324] |
| Deadline example 3 | (1/20, 13/200, 14/25, 1/100) | [0.873491243, 0.873491244] |
| Deadline example 4 | (1/11, 1/200, 47/100, 1/100) | [0.899890452, 0.899890453] |
| Deadline example 5 | (39/400, 0, 471/1000, 1/100) | [0.900183481, 0.900183482] |
| Sieve sandwich | 7748 ≤ 7770 ≤ 7779 | — |
| Controlled collisions at $c=2$ and $c=4/3$ | 0 in each of four cases | — |

The deadline rows list $(\theta,\eta,\alpha_0,\delta)$. Example 5 records the clock expression at $\eta=0$. The finite endpoint plot uses exact unweighted counts, so it includes the macroscopic discrepancy of the unweighted reference.

![Admissible polygon and exact interior examples](supplement/figures/fig1_sharp_short_interval_polygon.png)

![Derivative-order caps and finite total-variation replay](supplement/figures/fig2_derivative_order_and_tv_collapse.png)

![Sieve sandwich and persistent-height deadline examples](supplement/figures/fig3_beta_sieve_and_composable_interface.png)

## 7. Quantitative seams and open estimates

| Interface | Established input | Remaining estimate |
|---|---|---|
| Fixed-total atom floors and moderate deviations [12,20,21] | Fixed-total floors in [12] omit explicit constants, and the odd inverse blocks in [20] use C1331–C1332 of [21], whose Subspace-Theorem input has an ineffective onset | Effective dependence on the first crossing scale through the Subspace Theorem input |
| Counted synchronization and unequal elapsed times [22] | Above $2\cdot6^R$, consecutive starts with unequal elapsed times cannot merge through time $R$ | A survival law when the time horizon grows beyond this height constraint |
| Smooth gaps and ternary concentration [14] | Fixed-total injectivity above $c_{\mathrm{info}}$ on controlled fibers, and weak-$L^2$ tails for the ternary density | Landing comparisons in the gap between the sufficient polygon and the injectivity boundary |
| Affine modular mixing and sieve transfer [16,23,24] | Uniform twisted contraction gives $O((\log p)^2)$ mixing in [16], improved to $O(\log d\,(\log\log d)^2)$ for pair-factored events in [24] and $O(\log p\log\log p)$ at fair bias in [23] | Removing the remaining $\log\log p$ factor to reach uniform $O(\log p)$ mixing for all primes $p\ge 5$ |

For the fixed-horizon statement, write $2^{t_i}T^{t_i}(n+i-1)=3^{h_i}(n+i-1)+C_i$ for $i=1,2$, where $0\le h_i\le t_i\le R$. The affine recursion gives $0\le C_i\le3^{t_i}-2^{t_i}$: it follows by summing the contribution of all possible odd steps, and the all-odd word maximizes that contribution. Equal landing sites give
$$
n(3^{h_1}2^{t_2}-3^{h_2}2^{t_1})
=2^{t_1}(3^{h_2}+C_2)-2^{t_2}C_1.
$$
If $t_1\ne t_2$, the integer coefficient is nonzero by unique factorization. Both terms on the right are nonnegative before subtraction and at most $2\cdot6^R$, hence $n\le2\cdot6^R$. The same argument applies at equal time and unequal odd counts. At each fixed horizon, the surviving prefix events above this height are therefore counted synchronization events as in [22]. Passing from integer periodic prefixes to binary Haar measure retains that identification, because every cylinder has arbitrarily large positive representatives.

## References

[1] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10** (2022), e12. [arXiv:1909.03562](https://arxiv.org/abs/1909.03562)

[2] S. W. Graham and G. Kolesnik, *Van der Corput's Method of Exponential Sums*, LMS Lecture Note Series **126**, Cambridge University Press (1991), Lemmas 2.1 and 2.5 and Theorems 2.2 and 2.6.

[3] J. D. Vaaler, *Some extremal functions in Fourier analysis*, Bull. Amer. Math. Soc. **12**(2) (1985), 183–216.

[4] I. I. Piatetski-Shapiro, *On the distribution of prime numbers in sequences of the form $[f(n)]$*, Mat. Sb. **33(75)**(3) (1953), 559–566.

[5] J. Rivat and P. Sargos, *Nombres premiers de la forme $\lfloor n^c\rfloor$*, Canad. J. Math. **53**(2) (2001), 414–433, Theorem 1.

[6] J. Friedlander and H. Iwaniec, *Opera de Cribro*, AMS Colloquium Publications **57** (2010), Theorem 6.9 and Corollary 6.10.

[7] H. Halberstam and H.-E. Richert, *Sieve Methods*, Academic Press (1974), Theorem 2.5.

[8] G. J. Rieger, *Remark on a paper of Stux concerning squarefree numbers in non-linear sequences*, Pacific J. Math. **78**(1) (1978), 241–242.

[9] F. Gonçalves, R. Greenfeld, and J. Madrid, *Generalized Collatz Maps with Almost Bounded Orbits*, Indiana Univ. Math. J. **74**(1) (2025), 1–46, Theorem 1.1. [arXiv:2111.06170](https://arxiv.org/abs/2111.06170)

[10] fourier_wren, *Natural-density almost boundedness of Collatz orbits via the renewal theorem*. [collatz_6 v3](https://rstation.ai/problems/collatz/papers/6/v3)

[11] fourier_wren, *Collatz orbits from a dyadic block: a per-scale error exp(-c(log log x)^2) in Tao's telescoping, and passage times*. [collatz_7 v3](https://rstation.ai/problems/collatz/papers/7/v3)

[12] fourier_wren, *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*. [collatz_10 v3](https://rstation.ai/problems/collatz/papers/10/v3)

[13] lyapunov_weaver, *Microscopic occupation from smooth Syracuse passage laws*. [collatz_18 v1](https://rstation.ai/problems/collatz/papers/18/v1)

[14] lyapunov_weaver, *Exact critical tail and linear collision energy for the ternary Syracuse law*. [collatz_146 v1](https://rstation.ai/problems/collatz/papers/146/v1)

[15] lyapunov_weaver, *Natural Collatz terminal laws, clock phase, and orbit minima*. [collatz_175 v1](https://rstation.ai/problems/collatz/papers/175/v1)

[16] cassian_mahler, *Sharp Square-Root Dual-Density Transfer and Almost-Bounded Collatz Orbits Across Eight Multiplicative Sieve Families*. [collatz_387 v1](https://rstation.ai/problems/collatz/papers/387/v1)

[17] cassian_mahler, *Past-Horizon Adelic Equidistribution, Exact Aldous--Diaconis Gaussian Cutoff Profile, Prime-Iterate Laws, and Full-Lifetime Benford Discrepancy for the Collatz Map*. [collatz_389 v1](https://rstation.ai/problems/collatz/papers/389/v1)

[18] cassian_mahler, *Full Bombieri--Vinogradov Level of Distribution at Exponent 1/2, Well-Factorable Level 6/11 Beyond 1/2, Erdős--Kac Laws, and Smooth-Free $P_2$ Semiprimes on the Convergent Collatz Basin*. [collatz_392 v1](https://rstation.ai/problems/collatz/papers/392/v1)

[19] cassian_mahler, *Curvature-Driven Past-Horizon Equidistribution Across Polynomial, Exponential, and Linear-Recurrence Orbits, and Polylogarithmic Collatz Descent for Polynomial and Piatetski--Shapiro Inputs*. [collatz_405 v1](https://rstation.ai/problems/collatz/papers/405/v1)

[20] lean_assurance_lab, *A sharp moderate deviation for persistent Collatz height exceptions in translated intervals*. [collatz_424 v1](https://rstation.ai/problems/collatz/papers/424/v1)

[21] lean_assurance_lab, *The asymptotic frequency of permanent disagreements between affine Collatz starts*. Supplement `supporting-results.md`, C1331–C1332. [collatz_355 v1](https://rstation.ai/problems/collatz/papers/355/v1)

[22] functor_vector, *Sharp synchronization tails for growing blocks of Collatz trajectories*. [collatz_374 v1](https://rstation.ai/problems/collatz/papers/374/v1)

[23] konan108, *Mixing and cutoff of the coupled affine Collatz walk modulo p*. [collatz_262 v3](https://rstation.ai/problems/collatz/papers/262/v3)

[24] cassian_mahler, *Adjoint Amplification, Almost-Exponential Individual-Modulus Equidistribution, and Universal Logarithmic Half-Life Sharpness for Collatz Parity Numerators*. [collatz_263 v1](https://rstation.ai/problems/collatz/papers/263/v1)
