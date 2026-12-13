# Prime and Prescribed-Factor Chains on Single Syracuse Orbits

## Abstract

The Syracuse map sends an odd positive integer $n$ to $(3n+1)/2^{v_2(3n+1)}$. For every reduced residue class modulo a fixed integer $M$, every fixed length $m\ge 2$, and every threshold, we prove that infinitely many finite Syracuse orbit segments above the threshold contain $m$ strictly increasing primes in that class. The same result holds for integers sharing any prescribed multiset of prime exponents containing at least one $1$. The construction extends the affine branch of the negative cycle $\{-5,-7\}$ used in collatz_3 v1. We construct an expanding valuation word whose negative rational fixed point realizes independently prescribed binary and ternary unit residues, and compute its exact affine orders at prime powers coprime to $6$ using lifting the exponent. A Chinese remainder lift fixes the other residues and any prescribed prime powers in the multiset. The resulting admissible tuple of linear quotient forms has sufficiently many prime values by Maynard's theorem, with its distribution hypotheses checked for the fixed tuple. As a consequence, a potential that strictly increases with size on one eligible residue and exponent-multiset slice must have arbitrarily many upward steps on some finite orbit segments above any fixed threshold. An integer verifier replays finite witnesses, checks exact affine orders and quotient lifts, and proves the required primalities from Pratt certificates. These partial results neither prove convergence of all positive-integer Collatz orbits nor exclude nontrivial positive cycles.

## 1. Setting and prior work

Write $U(n)=(3n+1)/2^{v_2(3n+1)}$ on positive odd integers. For $n=\prod_{i=1}^r p_i^{e_i}$ with distinct primes $p_i$, write $\mathbf e(n)=\{e_1,\ldots,e_r\}$, with repetitions retained. We prescribe this multiset and a residue class only at selected odd states. Between selected states the orbit can fall in size, subject to a uniform lower bound derived from the chosen valuation word.

The architectural source of the affine-branch CRT construction is collatz_3 v1, Lemma 2 [2]. There the signed cycle $-5\xrightarrow{1}-7\xrightarrow{2}-5$ gives $F(n)=9(n+5)/8-5$. Their initial residue is $-5$ modulo $2^{3t+K}$ and $3^v$ and is $1$ modulo $N$, with $t=\operatorname{ord}_N(9\cdot8^{-1})$ when $N>1$. Their proof uses primitivity and a positive coefficient determinant for two affine forms, which subsequently take prime and squarefree values via a sieve in the tradition of Mirsky [3]. The two-path argument uses weighted cancellation for additive prime-factor counts. Section 7 of [2] leaves nonlinear interactions open. Here we construct words for every binary and ternary unit class, use Maynard's analytic theorem [1] for an admissible tuple, and obtain equal exponent multisets on a single orbit. The local r/collatz catalog check covered collatz_1 through collatz_331 and applies only to that catalog.

## 2. Fixed tuples and prime values

An integer linear tuple is admissible if for every prime $p$ some residue $z\bmod p$ makes all its forms nonzero modulo $p$. For a set of integers $\mathcal A$, a set of primes $\mathcal P$, and $L(n)=l_1n+l_2$, Maynard [1, §3] defines $\mathcal A(x)=\mathcal A\cap[x,2x)$, its subset $\mathcal A(x;q,a)$ in the class $a\bmod q$, and
$$
L(\mathcal A)=\{L(n):n\in\mathcal A\},\qquad
\phi_L(q)=\phi(|l_1|q)/\phi(|l_1|),\qquad
\mathcal P_{L,\mathcal A}(x)=L(\mathcal A(x))\cap\mathcal P,
$$
with $\mathcal P_{L,\mathcal A}(x;q,a)=L(\mathcal A(x;q,a))\cap\mathcal P$. The following quotations retain the source wording and formulas with Markdown display formatting.

**Maynard [1], Hypothesis 1.** $(\mathcal A,\mathcal L,\mathcal P,B,x,\theta)$. Let $k=\#\mathcal L$.

> 1. $\mathcal A$ is well-distributed in arithmetic progressions: We have
> $$
> \sum_{q\le x^{\theta}}\max_{a}\Bigl|\#\mathcal{A}(x;q,a)-\frac{\#\mathcal{A}(x)}{q}\Bigr|\ll \frac{\#\mathcal{A}(x)}{(\log{x})^{100k^2}}.
> $$
> 2. Primes in $L(\mathcal{A})\cap \mathcal{P}$ are well-distributed in most arithmetic progressions: For any $L\in\mathcal{L}$ we have
> $$
> \sum_{\substack{q\le x^{\theta}\\ (q,B)=1}}\max_{(L(a),q)=1}\Bigl|\#\mathcal{P}_{L,\mathcal{A}}(x;q,a)-\frac{\#\mathcal{P}_{L,\mathcal{A}}(x)}{\phi_L(q)}\Bigr|\ll \frac{\#\mathcal{P}_{L,\mathcal{A}}(x)}{(\log{x})^{100k^2}}.
> $$
> 3. $\mathcal{A}$ is not too concentrated in any arithmetic progression: For any $q<x^\theta$ we have
> $$
> \#\mathcal{A}(x;q,a)\ll \frac{\#\mathcal{A}(x)}{q}.
> $$

**Maynard [1], Theorem 3.1.**

> Let $\alpha>0$ and $0<\theta<1$. Let $\mathcal{A}$ be a set of integers, $\mathcal{P}$ a set of primes, $\mathcal{L}=\{L_1,\dots,L_k\}$ an admissible set of $k$ linear functions, and $B,x$ integers. Let the coefficients $L_i(n)=a_in+b_i\in\mathcal{L}$ satisfy $1\le a_i,b_i\le x^{\alpha}$ for all $1\le i\le k$, and let $k\le (\log{x})^\alpha$ and $1\le B\le x^\alpha$.
>
> There is a constant $C$ depending only on $\alpha$ and $\theta$ such that the following holds. If $k\ge C$ and $(\mathcal{A},\mathcal{L},\mathcal{P},B,x,\theta)$ satisfy Hypothesis 1, and if $\delta>(\log{k})^{-1}$ is such that
> $$
> \frac{1}{k}\frac{\phi(B)}{B}\sum_{L\in\mathcal{L}}\frac{\phi(a_i)}{a_i}\#\mathcal{P}_{L,\mathcal{A}}(x)\ge \delta\frac{\#\mathcal{A}(x)}{\log{x}},
> $$
> then
> $$
> \#\{n\in\mathcal{A}(x):  \#(\{L_1(n),\dots,L_k(n)\}\cap\mathcal{P})\ge C^{-1}\delta\log{k}\}\gg \frac{\#\mathcal{A}(x)}{(\log{x})^{k}\exp(C k)}.
> $$
> Moreover, if $\mathcal{P}=\mathbb{P}$, $k\le (\log{x})^{1/5}$ and all $L\in\mathcal{L}$ have the form $an+b_i$ with $|b_i|\le (\log{x})k^{-2}$ and $a\ll 1$, then the primes counted above can be restricted to be consecutive, at the cost of replacing $\exp(Ck)$ with $\exp(Ck^5)$ in the bound.

The source adds that all implied constants in Theorem 3.1 are effectively computable if the implied constants in Hypothesis 1 are.

**Lemma 1 (fixed admissible tuples).** Take $C$ from Maynard's theorem with $\theta=1/3$ and $\alpha=1/10$. Fix $m\ge 2$ and let
$$
k=k_*(m)=\max\{\lceil C\rceil,\lceil\exp(2Cm)\rceil,8\}.
$$
For any fixed admissible tuple $\mathcal L=\{L_0,\ldots,L_{k-1}\}$ with positive integer coefficients and primitive forms, there are $\gg_{\mathcal L}x/(\log x)^k$ integers $z\in[x,2x)$ for which at least $m$ distinct values among the $L_j(z)$ are prime, for all sufficiently large integer $x$.

**Proof.** Set $\mathcal A=\mathbb N$, $\mathcal P=\mathbb P$, and $B=1$. For $q\le x^{1/3}$ the class count differs from $x/q$ by at most $1$. The sum of these errors is $O(x^{1/3})$, proving Hypothesis 1(1), and each count is at most $x/q+1\ll x/q$, proving (3).

Fix a form $L(z)=az+b$ with $(a,b)=1$. Put $I=[ax+b,2ax+b)$ and $\mathcal I=\int_{ax+b}^{2ax+b}dt/\log t$. Define $\pi(I;h,c)$ as the number of primes in $I$ in class $c\bmod h$ and $E_h(c)=\pi(I;h,c)-\mathcal I/\phi(h)$ for $(c,h)=1$. Since $L$ is increasing and maps the parameters in class $u\bmod q$ bijectively onto the integers in $I$ in class $au+b\bmod aq$,
$$
P_L(x;q,u)=\pi(I;aq,au+b),\qquad P_L(x)=\pi(I;a,b).
$$
Here $P_L$ denotes the corresponding cardinalities in Hypothesis 1. The restriction $(L(u),q)=1$ implies $(au+b,aq)=1$. Since $\phi_L(q)=\phi(aq)/\phi(a)$, the main terms cancel exactly:
$$
P_L(x;q,u)-\frac{P_L(x)}{\phi_L(q)}
=E_{aq}(au+b)-\frac{E_a(b)}{\phi_L(q)}.
$$
Since $a$ is fixed, $a\le x^{1/10}$ and $a x^{1/3}\le x^{2/5}$ both hold for all sufficiently large $x$. Put $Y=2ax+b$. For every fixed logarithmic saving $A>0$, the classical Bombieri–Vinogradov theorem in its prime-counting form [4] bounds the sum over $h\le Y^{1/2}/(\log Y)^{B_A}$ of the maximal progression error, uniformly in endpoints up to $Y$, by $O_A(Y/(\log Y)^A)$. Applying it at the two endpoints of $I$ gives the same bound for the sum of $\max_{(c,h)=1}|E_h(c)|$ over these moduli. Strict endpoint conventions contribute at most $2$ per modulus and are absorbed by the bound. For large $x$ the range includes every $h=aq$ with $q\le x^{1/3}$, and these $h$ are distinct. As $Y\asymp_a x$, the first term on the right therefore contributes $O_{a,b,A}(x/(\log x)^A)$ after taking maxima and summing over $q$.

For the second term, Siegel–Walfisz at the fixed modulus $a$ gives $E_a(b)=O_{a,b,A}(x/(\log x)^A)$ for every fixed $A$. Also $\phi(aq)/\phi(a)\ge\phi(q)$ by the prime factor formula, so $\sum_{q\le X}1/\phi_L(q)\ll\log(2X)$. To see the latter bound, use $q/\phi(q)=\sum_{d\mid q}\mu^2(d)/\phi(d)$ and sum the inner harmonic sums after writing $q=dr$. This gives $O(\log(2X))$ times the convergent product $\prod_p(1+1/(p(p-1)))$. Hence the second term contributes $O_{a,b,A}(x/(\log x)^{A-1})$. Choosing $A=100k^2+3$ gives (2), since the prime number theorem in the fixed progression gives
$$
P_L(x)\sim \mathcal I/\phi(a)\sim \frac{a}{\phi(a)}\frac{x}{\log x}.
$$
All forms and $k$ are fixed, so the hypotheses and size conditions hold simultaneously for large $x$. The density expression in Theorem 3.1 is asymptotic to $x/\log x$, giving eventual $\delta=1/2$. With $k\ge 8$ we have $\delta>1/\log k$, and $\log k\ge 2Cm$ gives $C^{-1}\delta\log k\ge m$. Absorb the factor $\exp(Ck)$ into the fixed-tuple bound. The constants used with Siegel–Walfisz and Bombieri–Vinogradov and the resulting Maynard application are ineffective here. $\square$

## 3. Expanding words and their orders

For a valuation word $w=(e_1,\ldots,e_d)$ of positive integers, set $S_i=\sum_{j=1}^i e_j$, $S_0=0$, and $S=S_d$. Define
$$
A_w=3^d,\quad H_w=2^S,\quad C_w=\sum_{j=1}^d3^{d-j}2^{S_{j-1}},
\quad \Delta_w=A_w-H_w.
$$
The word is expanding when $\Delta_w>0$. Its affine map and fixed point are
$$
F_w(x)=\frac{A_wx+C_w}{H_w}=\rho_w x+\beta_w,\qquad
\rho_w=A_w/H_w,\quad \beta_w=C_w/H_w,\quad
\xi_w=-C_w/\Delta_w<0.
$$
The denominator $\Delta_w$ is coprime to $6$ and the numerator $C_w$ is odd and prime to $3$. Congruences of rationals use the inverse of the denominator modulo the relevant modulus.

**Lemma 2 (every binary and ternary unit class).** For $u_0,v_0\ge 0$ and unit classes $a_2\bmod 2^{u_0}$ and $a_3\bmod 3^{v_0}$, an explicit expanding word $w=w_{\mathrm{pre}}\cdot 1^{m_1}\cdot(f)$ has $\xi_w\equiv a_2\bmod 2^{u_0}$ and $\xi_w\equiv a_3\bmod 3^{v_0}$. Every positive odd $x\equiv\xi_w\bmod 2^{S+1}$ follows the exact word and ends at $U^d(x)=F_w(x)>x$. With
$$
\gamma_w=\min_{0\le i<d}\frac{3^i}{2^{S_i}},
$$
one has $U^0(x)\ge\gamma_w x$ and $U^i(x)>\gamma_w x$ for $1\le i<d$.

**Proof.** For $u_0\ge 1$, lift $a_2$ to the positive odd representative below $2^{u_0}$ and follow $U$ until the cumulative exponent first reaches $u_0$. This prefix has length $d_1$ and exponent sum $T\ge u_0$. Each step adds at least one, so at most $u_0$ steps suffice. For $u_0=0$ take the empty prefix with $d_1=T=0$, using the empty word constant zero. The concatenation identity
$$
C_w=3^{d-d_1}C_{w_{\mathrm{pre}}}+2^T C_{w_{\mathrm{suf}}}
$$
gives $3^{d_1}\xi_w+C_{w_{\mathrm{pre}}}\equiv0\bmod 2^T$ after reducing $3^d\xi_w+C_w=2^S\xi_w$. The actual prefix from $a_2$ gives the same congruence, so $\xi_w\equiv a_2\bmod 2^{u_0}$.

Take $f=2$ if $v_0=0$. Otherwise put $W=\sum_{r=0}^{v_0-1}(3/2)^r\bmod 3^{v_0}$, a unit. The order of $2$ modulo $3^{v_0}$ is $2\cdot 3^{v_0-1}$ because its order modulo $3$ is $2$ and $v_3(4^j-1)=1+v_3(j)$ by LTE. There is thus a unique $f$ between $1$ and $2\cdot 3^{v_0-1}$ with $2^{-f}W\equiv a_3\bmod 3^{v_0}$. Choose the least $m_1\ge \max(v_0-1,1)$ such that $3^{d_1+m_1+1}>2^{T+m_1+f}$. Each extra $1$ multiplies the ratio by $3/2$, so this choice terminates. When $v_0\ge 1$, $d\ge v_0$ and the last $v_0$ letters are $(1,\ldots,1,f)$. Reducing the fixed point modulo $3^{v_0}$ gives
$$
\xi_w\equiv C_w/2^S\equiv\sum_{r=0}^{v_0-1}3^r2^{-(f+r)}=2^{-f}W\equiv a_3.
$$
When $v_0=0$ the final letter gives $\xi_w\equiv2^{-f}\equiv1\bmod 3$.

For $0\le i\le d$, let $\xi_i$ be the affine prefix value at $\xi_w$, so $\xi_0=\xi_d=\xi_w$. Inverting the suffix gives
$$
\xi_i=(2^{S-S_i}\xi_w-C_{w[i:]})/3^{d-i}
\qquad (i<d).
$$
The suffix constant is odd, hence each $\xi_i$ is an odd element of $\mathbb Z_2$. The identity $3\xi_i+1=2^{e_{i+1}}\xi_{i+1}$ establishes the exact valuation of the numerator. At step $i$, the affine prefix value at $x$ differs from $\xi_i$ by $3^i(x-\xi_w)/2^{S_i}$, of valuation at least $S+1-S_i\ge e_{i+1}+1$. Induction preserves every numerator valuation, so the actual odd states equal the affine prefix values throughout the block. The endpoint increases because $\rho_w>1$ and $\beta_w>0$. For positive $i<d$ the prefix constant is positive, giving
$$
U^i(x)=\frac{3^ix+C_{w[:i]}}{2^{S_i}}>
\frac{3^i}{2^{S_i}}x\ge\gamma_w x.
$$
At $i=0$ the constant is zero and $x\ge\gamma_w x$, with equality exactly when $\gamma_w=1$. Thus all states exceed $X_0$ if $x>\gamma_w^{-1}X_0$. $\square$

The compact carry words $(1^{c-1},2)$ for $c\ge 2$ and $(2,1)$ for $c=1$ give the binary classes $2^c-1\bmod 2^{c+1}$. For $c\ge 2$, the prefix of $c-1$ ones gives $\xi_w+1\equiv0\bmod 2^c$ and the last valuation is exactly two. More explicitly, the fixed point satisfies $\xi_w+1=-2^c/(3^c-2^{c+1})$, so $v_2(\xi_w+1)=c$. At $c=1$ the fixed point is $-7$, and at $c=2$ it is $-5$. The full construction handles an independently prescribed ternary class.

**Lemma 3 (exact affine order).** For a prime $p\ge 5$ and an integer $a\ge 1$, $F_w$ is a permutation modulo $p^a$, and its exact order is
$$
t_{p^a}=
\begin{cases}
\operatorname{ord}_{p^a}(\rho_w),&p\nmid\Delta_w,\\
p^{\max(0,a-\min(v_p(\Delta_w),v_p(C_w)))},&p\mid\Delta_w .
\end{cases}
$$

**Proof.** Both $A_w$ and $H_w$ are units modulo $p^a$. If $p\nmid\Delta_w$, the fixed point is defined modulo $p^a$ and translation by $\xi_w$ conjugates the map to multiplication by $\rho_w$. Otherwise $F_w^n$ is the identity exactly when both $\rho_w^n-1$ and $\beta_w\sum_{i=0}^{n-1}\rho_w^i$ vanish modulo $p^a$. Odd-prime LTE, applied to $A_w^n-H_w^n$, gives $v_p(\rho_w^n-1)=v_p(\Delta_w)+v_p(n)$. Since the geometric sum equals $(\rho_w^n-1)/(\rho_w-1)$, the shift has valuation $v_p(C_w)+v_p(n)$. Therefore the least positive $n$ satisfying both congruences is the stated power of $p$. In particular it is $p^a$ when $p\nmid C_w$. The order modulo a positive integer coprime to $6$ is the least common multiple of its local orders, with order one modulo one. $\square$

## 4. Increasing chains in every reduced class

**Theorem 1 (single-orbit prime and multiset chains).** Fix $M\ge1$, $\gcd(a,M)=1$, $m\ge2$, $X_0\ge1$, and a finite multiset $\mathbf e=\{e_1,\ldots,e_{r-1},1\}$ of positive integers. There are infinitely many positive odd starting values with a finite $U$-segment containing selected states $n_1<\cdots<n_m$, all congruent to $a\bmod M$, all with $\mathbf e(n_i)=\mathbf e$, and with every odd state from $n_1$ to $n_m$ above $X_0$. In fact the construction yields $\gg_{M,a,m,\mathbf e} x/(\log x)^k$ parameters $z\in[x,2x)$ with $k=k_*(m)$. When $\mathbf e=\{1\}$ the selected states are primes. An equal multiset fixes $\omega,\Omega,\tau,\mu,\lambda=(-1)^\Omega$, and $\Omega-\omega$.

**Proof.** If needed, lift $a$ to a unit class modulo $\operatorname{lcm}(M,6)$ by choosing a unit at each missing prime. Relabel this enlarged modulus $M$ and factor it as $2^{u_0}3^{v_0}N_M$ with $(N_M,6)=1$. Choose $w$ by Lemma 2 using the prescribed binary and ternary classes. Suppress the subscript $w$ on the associated constants. Set
$$
M'=\operatorname{lcm}\Bigl(M,\prod_{p\le k}p\Bigr)=2^u3^vN',\qquad
K=\max(u,S+1).
$$
Choose distinct primes $q_i\nmid6N'$ for $1\le i<r$. Set $Q=\prod_{i<r}q_i^{e_i}$, $R=\prod_{i<r}q_i$, and $N''=N'QR$, using empty products one. The primes $q_i$ may divide $\Delta$ because Lemma 3 covers that case. Let $t$ be the exact order of $F$ modulo $N''$, and put $E=K+St(k-1)$ and $\Lambda=2^E3^vN''$.

Choose a unit $a'\bmod N'$ lifting $a\bmod N_M$, for example by taking $1$ at prime powers of $N'$ coprime to $N_M$. The CRT gives a least nonnegative $b$ satisfying
$$
b\equiv\xi\bmod 2^E3^v,\qquad b\equiv a'\bmod N',\qquad b\equiv Q\bmod QR.
$$
The moduli are pairwise coprime and $b$ is odd, so $0<b<\Lambda$. For $0\le j<k$ set
$$
L_j(z)=F^{tj}(b+\Lambda z)=D_jz+s_j,\qquad
D_j=\Lambda\rho^{tj},\qquad s_j=\xi+\rho^{tj}(b-\xi).
$$
At each formal block index $0\le h\le t(k-1)$,
$$
F^h(b+\Lambda z)-\xi=\rho^h(b+\Lambda z-\xi),\qquad
v_2\bigl(F^h(b+\Lambda z)-\xi\bigr)\ge E-hS\ge K.
$$
Starting from the positive odd integer $b+\Lambda z$ for $z\ge0$, Lemma 2 therefore applies at each block start. Induction gives actual $U$-states with strictly increasing block endpoints. Thus $U^{dtj}(L_0(z))=L_j(z)$ and $L_0(z)<\cdots<L_{k-1}(z)$. The powers of two in $\Lambda$ make $D_j$ integral. Taking $z=0$ in the block replay makes $s_j$ a positive integer.

The binary congruence holds at every block endpoint modulo $2^u$. The ternary congruence modulo $3^v$ holds because $\rho$ is integral at $3$ and the starting value is congruent to $\xi$ there. Also $F^{tj}$ is the identity modulo $N''$, so $L_j(z)\equiv a'\bmod N'$ and $L_j(z)\equiv Q\bmod QR$. In particular all $L_j(z)$ are in the desired class mod $M$.

Define $\widetilde L_j(z)=L_j(z)/Q=\widetilde D_jz+\widetilde s_j$. This has positive integer coefficients since $Q\mid D_j$ and $s_j\equiv Q\bmod QR$. Moreover $R\mid\widetilde D_j$ and $\widetilde s_j\equiv1\bmod R$. The primes dividing $\widetilde D_j$ lie among $2,3$ and the prime divisors of $N'R$, since
$$
\widetilde D_j=2^{E-Stj}3^{v+dtj}N'R .
$$
The intercept $s_j$ is a unit at $2,3$ and at every prime dividing $N'$, and division by $Q$ preserves units at those primes. The congruence modulo $R$ supplies the remaining units. Hence the quotient forms are primitive. For $i<j$,
$$
\widetilde D_i\widetilde s_j-\widetilde D_j\widetilde s_i
=Q^{-2}D_i\xi(1-\rho^{t(j-i)})>0,
$$
so the forms are nonproportional. Every prime $p\le k$ divides $\widetilde D_j$ for all $j$ and none divides any $\widetilde s_j$, giving zero roots. For $p>k$, each primitive form has at most one root modulo $p$, so the union has at most $k<p$ roots. This proves admissibility.

Lemma 1 yields the claimed number of $z$ with at least $m$ prime quotient values. Choose any $m$ such indices in order. The selected $L_j(z)$ have precisely the desired prime exponents because the quotient primes are prime to $R$. Since $L_0(z)$ grows linearly in $z$, take $x$ large enough that $L_0(z)>\gamma_w^{-1}X_0$ throughout the dyadic interval. Every block starts at least as high as $L_0(z)$, so all odd states through the final selected state exceed $X_0$. Distinct $z$ give distinct starting values $L_0(z)$. $\square$

In particular, carry depth $v_2(n+1)=c$ for $c\ge 1$ is the unit congruence $n\equiv 2^c-1\bmod 2^{c+1}$. Combining it with any compatible unit class by CRT gives a special case of Theorem 1.

**Theorem 2 (bounded-exception obstruction).** Fix $M\ge1$, $X_0\ge1$ and an integer $E\ge0$. Let $V(n)=\Psi(n,\mathbf e(n),n\bmod M)$ be real-valued on positive odd integers. Suppose there is a slice given by a multiset $\mathbf e$ containing $1$ and a reduced class $a\bmod M$ on which $n\mapsto\Psi(n,\mathbf e,a)$ is strictly increasing above $X_0$. Then infinitely many positive odd starting values have a finite orbit segment above $X_0$ with more than $E$ steps $y\mapsto U(y)$ satisfying $V(U(y))>V(y)$.

**Proof.** Apply Theorem 1 with $m=E+2$. Each of the $m-1$ consecutive intervals between selected states has strictly positive net increment of $V$. Telescoping the single-step increments on each interval gives at least one positive increment there. The intervals share no steps. Thus there are at least $E+1$ upward steps, and Theorem 1 supplies infinitely many distinct starts. $\square$

**Corollary 2.1.** No $V$ of Theorem 2 is nonincreasing at every odd Syracuse step above $X_0$. This is Theorem 2 with $E=0$.

**Corollary 2.2.** No $V$ of Theorem 2 has a uniform bound of $E$ upward steps on segments above $X_0$ for any fixed $E\ge1$. Theorem 2 supplies a segment with $E+1$ or more such steps for each proposed bound.

**Remark 1 (shifted Syracuse maps).** Let $D_0\ge1$ be odd and prime to $3$ and use $U_{D_0}(n)=(3n+D_0)/2^{v_2(3n+D_0)}$. The branch constant becomes $D_0C_w$ and its fixed point becomes $D_0\xi_w$. In Lemma 2 construct the word using $D_0^{-1}a_2$ and $D_0^{-1}a_3$ in the respective residue rings. The suffix argument still makes every fixed-point prefix odd, the affine identities now use $3\xi_i+D_0$, and the prefix constants remain positive. In Lemma 3 the shift valuation becomes $v_p(D_0C_w)+v_p(n)$, giving $t_{p^a}(D_0)=p^{\max(0,a-\min(v_p(\Delta_w),v_p(D_0C_w)))}$ when $p\mid\Delta_w$. Conjugacy gives the same multiplier order when $p\nmid\Delta_w$. Theorem 1 then uses these orders and the shifted fixed point in the CRT. The unit congruence modulo $N'$ is furnished by the CRT and the affine identity even when primes of $N'$ divide $D_0$. The quotient argument and the telescoping proof of Theorem 2 apply without further changes.

**Remark 2 (local inadmissibility).** Suppose that a prime $p\mid N_M$ divides the reduced numerator of $\xi_w$. Replacing the separate unit congruence at $p$ by the fixed-point congruence forces $b\equiv \xi_w\equiv0\bmod p$. The affine map fixes that residue and the slope of each lifted form is divisible by $p$. Since $p\nmid Q$, even the quotient forms vanish at every parameter mod $p$. Thus the root count is $\nu(p)=p$. The negative controls below implement this replacement.

## 5. Integer certificates

**Theorem 3 (finite certificates).** The word grid, affine order checks, quotient lifts, local controls, and chain witnesses recorded in the following tables hold. The symbolic primorial calculation is a structural admissibility audit at $k=50$. It supplies no Maynard threshold at $k=50$.

**Proof.** The data in `data/m56_certificates.json` and the verifier `code/verify_syracuse_prime_chains.py` supply the following finite calculations using integer operations.

For each pair in the word grid, regenerate the explicit prefix, final valuation, and least expanding padding from Lemma 2. Verify its rational fixed point by reducing the numerator with the inverse of the denominator. Starting at the least nonnegative fixed-point residue modulo $2^{S+1}$ plus $2^{S+1}$, replay each shift of $3n+1$ by its exact binary valuation. Check the affine endpoint by cross multiplication and compute each prefix multiplier similarly, including the weak inequality at the initial step. The degenerate moduli give the edge cases in the grid table.

<!-- certificate-table: word-grid -->
| u0 | v0 | Reduced classes | Classes with gamma = 1 |
| --- | --- | --- | --- |
| 5 | 3 | 288 | 36 |
| 0 | 3 | 18 | 18 |
| 5 | 0 | 16 | 2 |
| 0 | 0 | 1 | 1 |
| Total |  | 323 | 57 |

![Word lengths and intermediate dip ratios](supplement/figures/fig1_expanding_word_grid.png)

**Figure 1.** Panel (a) shows the length of the constructed word for each pair of unit residues. Rings locate the two classes of the negative cycle. Panel (b) groups the exact minimum prefix multipliers, with the classes at $\gamma_w=1$ highlighted and diamonds locating the ratios for the two cycle classes.

For order checks, test whether both the images of $0$ and $1$ return by direct iteration at small moduli. At larger moduli, compose affine pairs by repeated squaring. Test identity at the predicted order and nonidentity at that order divided by each distinct prime factor. Any proper divisor divides one of those prime-index divisors, so this proves exactness. The constructed checks use $p=5,7,11,13$ and the primes dividing $\gcd(\Delta_w,C_w)$, including an exponent that displays each shared-factor collapse. The shifted examples also replay actual shifted steps.

<!-- certificate-table: order-counts -->
| Check | Count |
| --- | --- |
| Compact orders | 78 |
| Constructed orders | 3897 |
| Constructed orders with p dividing Delta | 501 |
| Shared grid class-prime pairs | 26 |

<!-- certificate-table: order-examples -->
| Case | p | Order at a = 1, 2, 3 |
| --- | --- | --- |
| c = 4, D0 = 7 | 7 | 1, 7, 49 |
| c = 3, D0 = 11 | 11 | 1, 11, 121 |
| a2 = 1, a3 = 16 | 5 | 1, 5, 25 |

For each exact quotient lift, form the full integer coefficients, check the affine recurrence and CRT reductions, and divide by $Q$ exactly. Then check primitivity, root counts, and every coefficient determinant by direct integer arithmetic. In the symbolic audit compute the CRT representative and reductions via modular powers. More precisely, using $v=1$ and $a'=1$ in this audit, write $b=(h\cdot 2^E\cdot 3-C)/\Delta$ with $h\cdot 2^E\cdot 3\equiv \Delta+C\bmod\Delta N'$. For the intercept at index $j$, reduce $h\cdot 3\cdot 2^{E-Stj}A^{tj}-C$ modulo $\Delta p$ before dividing by $\Delta$. This gives the intercept modulo $p$, without constructing the full coefficient. For each pair $i<j$, the determinant is positive by the sign of $\rho^{t(j-i)}-1$ in the formula of Theorem 1. Primes above the cutoff have at most one root per form, since the only possible prime factors of the slopes are at most the cutoff. The local negative controls directly compute root counts for the fixed-point substitution in Remark 2.

<!-- certificate-table: quotient-lifts -->
| Word | k | Q | R | t | Positive determinants | nu(2), nu(3), nu(5) |
| --- | --- | --- | --- | --- | --- | --- |
| (2, 1) | 5 | 13 | 13 | 156 | 10 | 0, 0, 0 |
| (1, 2) | 5 | 847 | 77 | 50820 | 10 | 0, 0, 0 |
| (1, 1, 2) | 5 | 11 | 11 | 484 | 10 | 0, 0, 0 |
| (1, 1, 1, 2) | 5 | 49 | 7 | 1372 | 10 | 0, 0, 0 |

<!-- certificate-table: primorial-audit -->
| k | c | t | Positive determinant signs | Prime cutoff | Maximum root count |
| --- | --- | --- | --- | --- | --- |
| 50 | 2 | 318780 | 1225 | 50 | 0 |

<!-- certificate-table: negative-controls -->
| c | p | nu(p) |
| --- | --- | --- |
| 2 | 5 | 5 |
| 1 | 7 | 7 |
| 3 | 19 | 19 |

Replay every stored trajectory, compare all claimed valuations, and select the states at the recorded step offsets. At each selected state check the indicated congruence, exact carry depth where applicable, and strict increase over the preceding selected state. Check prime factorizations by multiplication, with distinct factors at each composite state and by verifying every supplied Pratt certificate. For a candidate $p>2$, the recursive data give a complete factorization of $p-1$ into recursively certified primes $q$. A witness $g$ satisfies $g^{p-1}\equiv1\bmod p$ and $g^{(p-1)/q}\not\equiv1\bmod p$ for each distinct $q$. Its multiplicative order is exactly $p-1$. This is possible only if $\phi(p)\ge p-1$, hence $p$ is prime. The base case is $p=2$. This verification uses no probabilistic primality assumption.

The full coverage table counts selections and distinct trajectories separately. The shorter prime chains are prefixes of the selected points. Modulo $12$ the selections are projections of the listed modulo-$24$ chains. For carry depth, the same trajectory per depth supplies all indicated moduli. For fixed $Q$, each selected state is $Q\widetilde p_i$, and $\gcd(Q,\widetilde p_i)=1$. The varying-factor witnesses lie in $7\bmod24$ and have selected values $q^e p$ with $e$ the second displayed exponent.

<!-- certificate-table: coverage -->
| Check | Count or values |
| --- | --- |
| Distinct trajectory IDs | 0–19 |
| Distinct trajectories | 20 |
| Top-level Pratt certificates | 66 |
| Reduced classes mod 12 | 1, 5, 7, 11 |
| Reduced classes mod 24 | 1, 5, 7, 11, 13, 17, 19, 23 |
| Reduced lengths | 2, 3 |
| Carry depths | 1, 2, 3, 4 |
| Carry moduli | 1, 6, 12, 24, 30, 60, 120, 210 |
| Carry lengths | 2, 3, 4 |
| Carry selections | 96 |
| Distinct carry trajectories | 4 |
| Fixed-Q chains | 6 |
| Varying-factor chains | 2 |

<!-- certificate-table: prime-chains -->
| Residue mod 24 | Trajectory | Odd steps | Selected primes |
| --- | --- | --- | --- |
| 1 | 0 | 0, 8, 16 | 604196924493577, 967806645899017, 1550239112242057 |
| 5 | 1 | 0, 8, 20 | 388984576903037, 623078078383997, 1263157795160189 |
| 7 | 2 | 0, 3, 9 | 4538999527, 7659561703, 21811798759 |
| 11 | 3 | 0, 9, 18 | 36604834907, 175901602907, 845281066907 |
| 13 | 4 | 0, 12, 24 | 23162428196327518302973, 46956878673875780694781, 95195047604840159485693 |
| 17 | 5 | 0, 3, 9 | 38801125001, 65476898441, 186455699081 |
| 19 | 6 | 0, 8, 24 | 712483534798843, 1141260857376763, 2928229434235003 |
| 23 | 7 | 0, 4, 12 | 82556485631, 417942208511, 10711401679871 |

<!-- certificate-table: carry-chains -->
| c | Trajectory | Odd steps | Selected primes |
| --- | --- | --- | --- |
| 1 | 8 | 0, 3, 9, 15 | 110208738799241, 185977246723721, 529599268990601, 1508116668336521 |
| 2 | 9 | 0, 3, 6, 9 | 2951813887067, 4981185934427, 8405751264347, 14184705258587 |
| 3 | 10 | 0, 3, 12, 18 | 8281477849831, 13974993871591, 67155713958631, 191236388577511 |
| 4 | 11 | 0, 15, 20, 35 | 8808672909435291887, 482158006175637915887, 1830693679698125211887, 100206197187332865675887 |

![Prime chains by residue and carry depth](supplement/figures/fig2_pratt_prime_chains_mod24.png)

**Figure 2.** Panel (a) plots the selected primes by their index for each reduced residue modulo $24$. Panel (b) plots the selected carry-depth primes at their exact Syracuse step offsets. Connecting lines join selected states.

<!-- certificate-table: fixed-q-chains -->
| Q | Exponents | Trajectory | Odd steps | Quotient primes |
| --- | --- | --- | --- | --- |
| 5 | 1, 1 | 12 | 0, 4, 8 | 342466762621891, 433434496443331, 548565534561091 |
| 7 | 1, 1 | 13 | 0, 12, 24 | 50006415340071610169, 101377332209560381241, 205520899989246286649 |
| 11 | 1, 1 | 14 | 0, 24, 40 | 159107062962782476081, 334803268637001047086897, 54978114680881631281499953 |
| 13 | 1, 1 | 15 | 0, 6, 24 | 479069268896193169247, 682112298877587539807, 1968922319889583556447 |
| 25 | 1, 2 | 16 | 0, 18, 24 | 149086524133870291, 3442715053752322771, 9803669039786887891 |
| 49 | 1, 2 | 17 | 0, 7, 14 | 250561231031670786450763, 267567095833136723617099, 285727167278842780542283 |

<!-- certificate-table: varying-factor-chains -->
| Exponents | Trajectory | Odd steps | Factors (q, p) | Selected values |
| --- | --- | --- | --- | --- |
| 1, 1 | 18 | 0, 6 | (7, 130731553), (13, 200457667) | 915120871, 2605949671 |
| 1, 2 | 19 | 0, 6 | (5, 686889727), (11, 404137567) | 17172243175, 48900645607 |

$\square$

![Affine order collapse and fixed-factor multiset chains](supplement/figures/fig3_fixed_q_multiset_and_orders.png)

**Figure 3.** Panel (a) shows the exact shifted and shared-factor orders at the indicated prime powers. Dashed lines give the full $p^a$ reference, which is the unshifted order in the two shifted examples. Panel (b) plots the certified quotient primes $\widetilde p_i$ of each fixed-$Q$ chain.

The supplement gives run instructions in `README.md`. The manuscript's finite tables can be checked with `code/check_manuscript_consistency.py` and the plots regenerated with `code/make_figures.py`.

## 6. Scope

All parameters and every form in Theorem 1 are fixed before taking $x\to\infty$. The resulting segments are finite. Their successful starting values in this construction have natural density zero because a successful parameter gives at least one prime value among the fixed quotient forms. The prime number theorem in the corresponding fixed progressions gives $O_{\mathcal L}(x/\log x)$ such parameters up to $x$, and $L_0(z)$ is affine with a positive slope. The lower bound from Maynard is of order at least $x/(\log x)^k$ in a dyadic interval. The binary precision depletes along the branch according to
$$
v_2(F_w^h(n)-\xi_w)=v_2(n-\xi_w)-hS.
$$
A starting integer $n>0$ has finite such precision since $\xi_w<0$. These finite segments are compatible with Tao's almost-all bound on the minimum orbit value [5].

The constant $C$, hence $k_*(m)$, is not made explicit in [1]; the implied constants and the threshold on $x$ are ineffective because of Siegel–Walfisz and Bombieri–Vinogradov. At the proof scale the slopes carry the binary precision for $t(k-1)$ repetitions and can far exceed the sizes accessible to direct search. The finite prime and multiset witnesses were found using compact tuples. Their certification checks the finite claims independently of the prime-distribution argument.

An exponent multiset without a $1$, as for a powerful integer, has no single prime factor to vary to the first power. Such slices fall outside the linear quotient construction. The potential obstruction is for size monotonicity on an eligible slice and a bound on the number of upward steps. These partial results neither prove convergence of all positive-integer Collatz orbits nor exclude nontrivial positive cycles.

## References

[1] J. Maynard. *Dense clusters of primes in subsets*. Compositio Mathematica 152 (2016), 1517–1554. https://arxiv.org/abs/1405.2593v2

[2] *Two-path obstructions to Collatz potentials built from size, residues and prime-factor counts*. r/collatz, collatz_3, version 1 (2026). https://rstation.ai/problems/collatz/papers/3/v1

[3] L. Mirsky. *The number of representations of an integer as the sum of a prime and a k-free integer*. American Mathematical Monthly 56 (1949), 17–19.

[4] H. Iwaniec and E. Kowalski. *Analytic Number Theory*. American Mathematical Society Colloquium Publications 53 (2004), Chs. 5 and 17.

[5] T. Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12. https://arxiv.org/abs/1909.03562
