# Sign-Dependent Artin–Mazur Zeta Dichotomy, Ordinary-Clock Denominator Laws of Large Numbers, and Sublinear Aggregate-Gap Bounds for Rational Collatz Cycles

## 1. Introduction

A periodic parity pattern determines an affine fixed point. For a positive rational cycle its reduced denominator measures how much cancellation occurs in that fixed point. A denominator cutoff changes the growth rate of the cycle count, and the sign of the odd rule changes both typical denominator growth and the first singularity of the cycle zeta function.

Theorem 3 partitions the nonzero circular parity patterns between the two signs to obtain the exact Lucas product identity
$$
Z_\infty^{(+)}(z)Z_\infty^{(-)}(z)=\frac{1-z}{1-z-z^2}.
$$
The plus function has a simple pole at $R_+=\varphi^{-1}$. The minus function has a finite square-root cusp along the positive real axis at $R_-=e^{-H_{\rm ind}(\alpha_c)}$. At every finite denominator cutoff the radius is one. The finite-cutoff function is rational if there are finitely many Euler factors, and the unit circle is a natural boundary if there are infinitely many. The argument uses Pólya–Carlson in the dynamical setting studied by Bell–Miles–Ward [6,10].

Theorem 2 establishes two denominator laws of large numbers, $\log D(C)/n\to\lambda_\sigma$ in probability for uniform primitive cycles of ordinary period $n$, with $\lambda_+\ne\lambda_-$. The contribution is the sign-specific limit in the ordinary clock. Fixed-weight Bernoulli conditioning makes the residue estimates uniform near the dominant weights. Ordinary-clock enumeration locates those weights for each sign, and passage to uniform primitive cycles accounts for imprimitive words and the different marking multiplicities in the shortcut and ordinary clocks. A subexponential count of candidate common divisors lets the cancellation estimate hold across the ensemble.

The affine word correspondence comes from Böhm–Sontacchi and Lagarias [1–3]. The short-block uniqueness argument is due to Lagarias [3, Theorem 4.1, pp. 47–48]. In fixed-weight notation, for $g$ coprime to $3$ and $m=\lfloor\log_3 g\rfloor\le A$, split $w=uv$ into a short prefix $u$ of weight $q$ and a long suffix $v$ of weight $p-q$. The identity $B(uv)=3^{p-q}B(u)+2^mB(v)$ lets one fix $v$ and recover at most one $u$ in a given residue class. Summing over the suffixes gives $\#\{w\in\Omega_{A,p}:B(w)\equiv r\pmod g\}\le\sum_q\binom{A-m}{p-q}$. Lagarias [3, Theorem 4.3, pp. 51–52, eqs. (4.17)–(4.18)] already combines numerator congruence bounds, separation of powers of $2$ and $3$, and subexponential divisor counts to control cancellation. Section 4 adapts the residue argument to fixed weights and all odd moduli. The parity-numerator results of `collatz_245` v3 and `collatz_263` v1 are complementary recent work [15,18]. The denominator laws complement results on rotation codings in `collatz_216` v1 and near-critical minima in `collatz_256` v2 [13,16].

Theorem 1 gives a sublinear-in-$d$ bound on the aggregate logarithmic gap at fixed denominator $d$ and minimum height at least $H$. The tail argument in `collatz_217` v1 [14] combines a small-state product comparison, parity-word injection, an exponential moment estimate, and a geometric reciprocal tail. Here the dyadic layers give explicit $(d,H)$ dependence, the product estimate extends to $3x-1$, and the odd and even reciprocal sums sharpen the plus-sign prefactor by a factor of $3/4$. The permutation geometry is related to `collatz_273` v2 [19]. The fixed-denominator integer model belongs to the $3x+d$ framework of Lagarias and Belaga–Mignotte [3,4]. Belaga [5, eqs. (1.5)–(1.9)] already obtains polynomial cycle-count bounds at fixed denominator through perigee bounds and linear forms in logarithms. Here the aggregate saving gives explicit dependence on the denominator cutoff $Q$, the height threshold $H$, and the ordinary period cutoff $N$:
$$
P_Q^{(\sigma)}(N)\le \frac H3 Q^2+K_\sigma(H)Q^{2-\eta_\sigma(H)}N^{13.3},
$$
with explicit positive exponents $\eta_\sigma(H)$. We use Rhin's explicit lower bound as stated by Rozier–Terracol [7,8], together with an independent two-logarithm fallback from Laurent–Mignotte–Nesterenko [9].

Theorem 4 presents exact finite checks and enclosures for the constants. The phase-minimal families of `collatz_26` v2, the avoidance certificate of `collatz_186` v2, and the discrepancy-span classifications of `collatz_259` v1 address other restrictions on cycles and orbits [11,12,17].

### Scope

The counting and dynamical statements cover cycles across every connected component of $\mathbb Q_{\mathrm{odd},3}^+$ for both signs. The law of large numbers uses the ensemble pooled over those components. The results do not prove convergence of positive-integer Collatz orbits, exclude nontrivial integer cycles or rule out divergent trajectories. They do not decide whether $Z_1^{(+)}(z)$ has finitely or infinitely many Euler factors.

## 2. Rational dynamics and the affine word formula

Let $\mathbb Q_{\mathrm{odd},3}^+$ be the set of positive reduced fractions $x=a/d$ with $\gcd(d,6)=1$. Write $\sigma\in\{1,-1\}$. The ordinary map $T_\sigma$ sends $a/d$ to $(a/2)/d$ for even $a$ and to $(3a+\sigma d)/d$ for odd $a$. In the minus case we use the partial map on positive fractions, so an odd step is defined when $3a-d>0$. Its shortcut map on numerators is denoted $S_{d,\sigma}$, with even branch $a/2$ and odd branch $(3a+\sigma d)/2$.

### Lemma 1. Denominator invariance and cycle words

Every step with positive output preserves the reduced denominator. Every positive cycle contains an odd step, all of its numerators are coprime to $3$, and its minimum has odd numerator. If the ordinary period is $n=A+p$ with $p$ odd steps, it contains $A$ halvings. Contracting the halving after each odd step gives a shortcut word of length $A$ and weight $p$. Here $1\le p\le A$.

Conversely, let $w\in\Omega_{A,p}$, the binary words of length $A$ with $p\ge1$ ones. For the positions $0\le s_0<\cdots<s_{p-1}<A$ of the ones put
$$
B(w)=\sum_{i=0}^{p-1}3^{p-1-i}2^{s_i},\qquad \Delta=2^A-3^p.
$$
The word gives a positive periodic point precisely for $\sigma\Delta>0$. In that case the starting point is $B(w)/|\Delta|$ and the reduced denominator is $D=|\Delta|/\gcd(B(w),|\Delta|)$. Primitive shortcut necklaces correspond bijectively to primitive ordinary cycles.

**Proof.** Halving an even numerator preserves coprimality with the odd denominator. For an odd numerator $\gcd(3a+\sigma d,d)=1$ because $\gcd(d,3)=1$. The odd branch outputs an even numerator congruent to $\sigma d$ modulo $3$, and halving preserves nondivisibility by $3$. A positive orbit made solely of halvings cannot close. Every odd step therefore has a following halving, and a cycle minimum cannot occur at an even numerator.

The shortcut affine composition along $w$ sends $x$ to $(3^px+\sigma B(w))/2^A$. This gives the claimed fixed point and sign since $B(w)>0$ and $\Delta\ne0$. To check the branches, let $\rho w$ be the left rotation through one step. The formula for $B$ gives
$$
2B(\rho w)=3^{w_0}B(w)+w_0\Delta.
$$
Also $B(w)\equiv w_0\pmod2$, while $\Delta$ is odd and coprime to $3$. Thus all the positive values $B(\rho^jw)/|\Delta|$ have their prescribed parity after reduction and satisfy the shortcut transition. An odd step in the minus case has positive intermediate value because twice the next shortcut value is positive. Expansion inserts that intermediate even state after each odd step.

The word of a periodic point is determined by its orbit. A repeated shortcut word gives a repeated state because the affine map of the shorter block and its iterate have the same unique fixed point. Conversely, an early state return repeats the parity word. Contraction and expansion commute with rotation of cyclic words and are inverse operations on ordinary circular words without adjacent ones. A repeat in either word induces a repeat in the other. This proves the bijection. $\square$

Write $D(C)$ and $m(C)$ for the reduced denominator and minimum of a primitive cycle $C$. We count cycles up to rotation. Denote the number with ordinary period at most $N$ and $D(C)\le Q$ by $P_Q^{(\sigma)}(N)$. Denote period-$n$ primitive cycle counts by $c_Q^{(\sigma)}(n)$, and fixed-point counts for $T_\sigma^n$ by $N_Q^{(\sigma)}(n)$. The subscript $\infty$ means all denominators are included.

## 3. Counting cycles of bounded denominator

The tail bound of `collatz_217` v1 [14] combines the small-state product comparison, parity-word injection, an exponential moment estimate, and a geometric reciprocal tail for positive $3x+1$ cycles. Here the numerator cutoff imposed by $m(C)\ge H$ yields explicit $(d,H)$ dependence, the product estimate extends to $3x-1$, and the odd and even reciprocal sums give the improved factor $3/4$ for $3x+1$. Belaga [5, eqs. (1.5)–(1.9)] establishes polynomial cycle-count bounds at fixed denominator via perigee bounds and linear forms in logarithms. Theorem 1 bounds the total logarithmic gap by a sublinear power of $d$ and uses this saving to make the cycle-count bound explicit in $(Q,H,N)$.

### Theorem 1. Sublinear aggregate-gap cycle bounds

Take $H\in\{2,6,12,24,60\}$ for $\sigma=1$ or $H\in\{1,6,12\}$ for $\sigma=-1$. Define the binary entropy in bits by $h_2(t)=-[t\log t+(1-t)\log(1-t)]/\log 2$. Put
$$
b_+=3+1/H,\quad b_-=3,\quad
\theta_\sigma=\frac{\log 2}{\log b_\sigma},\quad
\rho_\sigma=2^{h_2(\theta_\sigma)},\quad \eta_\sigma=1-h_2(\theta_\sigma).
$$
Then $\eta_\sigma>0$. For every fixed denominator $d$,
$$
\sum_{\substack{C:D(C)=d\\ m(C)\ge H}}
\delta(C)\le K_\sigma(H)d^{1-\eta_\sigma},\qquad
\delta(C)=|A\log 2-p\log 3|,
$$
where
$$
K_+(H)=\frac{1}{2(2-\rho_+)H^{\eta_+}},\qquad
K_-(H)=\frac{2H^{1-\eta_-}}{(3H-1)(2-\rho_-)}.
$$
The plus bound with the unsharpened prefactor is $K_+^{\rm raw}(H)=4K_+(H)/3$. For integers $Q,N\ge1$,
$$
P_Q^{(\sigma)}(N)\le \frac H3 Q^2+K_\sigma(H)Q^{2-\eta_\sigma}N^{13.3}.
$$

**Proof.** Fix $d$ and a finite union $U$ of shortcut numerator cycles of minimum at least $Hd$. For $L\ge1$ put $U_L=\{a\in U:a<2^L\}$. The iterate $S_{d,\sigma}^L$ permutes $U$. Its image of $U_L$ is a subset of the same size, so its product is at least the product over $U_L$. If $k(a)$ is the number of odd steps of the length-$L$ segment from $a$, the quotient of its image by $a$ is at most $b_\sigma^{k(a)}2^{-L}$. It follows that on a nonempty $U_L$ the mean of $k(a)$ is at least $\theta_\sigma L$.

Each distinct $a\in U_L$ gives a distinct length-$L$ parity word. Indeed, two inputs with a common word of length $L$ have images differing by $3^k(a-a')/2^L$. Integrality implies $a\equiv a'\pmod{2^L}$. For $t=\theta_\sigma/(1-\theta_\sigma)>1$, convexity and the full binary-word generating function give
$$
|U_L|\,t^{\theta_\sigma L}\le\sum_{a\in U_L}t^{k(a)}\le(1+t)^L.
$$
Hence $|U_L|\le \rho_\sigma^L$. A numerator in $[2^{j-1},2^j)$ satisfies $1/a\le\sum_{L\ge j}2^{-L}$. Since $U_L$ is empty for $2^L\le Hd$, summing the geometric series gives
$$
\sum_{a\in U}\frac1a\le \sum_{L\ge1}\frac{|U_L|}{2^L}
\le \frac{2(Hd)^{-\eta_\sigma}}{2-\rho_\sigma}.
$$

The cycle product expresses $\delta(C)$ as the sum over odd shortcut numerators $a$ of $\log(1+d/(3a))$ for plus or $-\log(1-d/(3a))$ for minus. The terms are at most $d/(3a)$ and $Hd/((3H-1)a)$ respectively, by $\log(1+u)\le u$, $-\log(1-u)\le u/(1-u)$ and $a\ge Hd$. For plus, if $O$ and $E$ are the odd and even reciprocal sums on the shortcut cycle, invariance under the shortcut permutation gives
$$
O+E=2E+\sum_{a\ {\rm odd}}\frac{2}{3a+d}<2E+\frac23 O.
$$
Thus $O<3(O+E)/4$. Substituting these bounds proves the two prefactors on finite unions. Taking the supremum over finite subunions proves the stated aggregate inequality for the entire nonnegative sum.

Distinct cycles have distinct minima. For an ordinary cycle, writing $x$ for an odd state and using $m=m(C)$, the same product gives $\delta\le p/(3m)$ for plus and $\delta\le p/(3m-1)$ for minus. For plus, $\log(2^A/3^p)\ge (2^A-3^p)/2^A$. For minus, $\log(3^p/2^A)\ge(3^p-2^A)/3^p$. Consequently
$$
m_+\le \frac{p2^A}{3(2^A-3^p)},\qquad
m_-\le \frac13+\frac{p3^p}{3(3^p-2^A)}.
$$
Maximizing the relevant right side over eligible $(A,p)$ with $A+p\le N$ gives a ceiling $M_\sigma(N)$, with empty maximum set to zero. The minimum injects cycles of period at most $N$ and denominator at most $Q$ into reduced fractions $a/d$ with $d\le Q$, $\gcd(d,6)=1$, $\gcd(a,6d)=1$ and $1\le a\le dM_\sigma(N)$.

For minima below $H$ and $Q\ge2$, the number of odd positive integers $a<Hd$ is at most $Hd/2$ for integral $Hd$. The sum of the eligible $d$ is at most $\lceil Q/2\rceil^2$, the sum of all positive odd $d\le Q$. Since $\lceil Q/2\rceil\le 3Q/4$, the low-minimum count is at most $HQ^2/3$. For $Q=1$ and $6\mid H$, counting residues $1,5\bmod 6$ below $H$ gives $H/3$. For the minus cutoff $H=1$ the low set is empty. The case $Q=1$, plus and $H=2$ is handled below.

For $n\le N$ and $\max(A,p)\ge2$, Rhin's bound [7,8] gives $\delta(C)\ge\max(A,p)^{-13.3}\ge N^{-13.3}$. The case $(A,p)=(1,1)$ has $\delta=\log(3/2)\ge1/3>2^{-13.3}$. Every high-minimum cycle of period at most $N$ therefore contributes at least $N^{-13.3}$ to the aggregate. Summing $d^{1-\eta_\sigma}$ over eligible $d\le Q$ gives at most $Q^{2-\eta_\sigma}$. In the remaining plus case $Q=1,H=2$, only the cycle of $1$ has minimum below $6$, because $5\mapsto16\mapsto8\mapsto4\mapsto2\mapsto1$. For $N\ge3$, use $1+K_+(6)N^{13.3}$ and the certified inequality $K_+(2)-K_+(6)>1/3$ to get $2/3+K_+(2)N^{13.3}$. For $N<3$ there are no plus cycles. $\square$

For finite $Q$ this gives $P_Q^{(\sigma)}(N)=O_Q(N^{13.3})$ and $N_Q^{(\sigma)}(n)\le nP_Q^{(\sigma)}(n)$. Each sign has an integer cycle, so the bounded-denominator periodic-orbit entropy is zero. If Rhin's exponent $13.3$ [7,8] is replaced by the two-logarithm bound of Laurent, Mignotte, and Nesterenko [9, Corollary 2] applied to $\Lambda=A\log 2-p\log 3\ne 0$ (field degree $D=1$, $\log A_1=1\ge\max(h(2),\log 2,1)$, $\log A_2=\log 3$, $b'=A/\log 3+p\le n\le N$), namely
$$
\delta(C)=|A\log 2-p\log 3|\ge\exp\!\left[-24.34\log 3\,\max\{\log N+0.14,\,21\}^2\right],
$$
then $N^{13.3}$ in the high-minimum term of $P_Q^{(\sigma)}(N)$ is replaced by $\exp(O((\log N)^2))$ (and the estimate $\log|\Delta|=M+O(\log n)$ in the proof of Theorem 2 becomes $\log|\Delta|=M+O((\log n)^2)$). This fallback does not independently establish the polynomial exponent $13.3$, but it suffices on its own for zero bounded-denominator periodic-orbit entropy, the finite-cutoff Pólya–Carlson zeta dichotomy, and the denominator law of large numbers.

The exact totient identity used in the census follows by counting the two complete reduced residue systems modulo $6d$ in $1\le a<12d$. Each has $\phi(6d)=2\phi(d)$ elements when $\gcd(d,6)=1$.

## 4. Parity numerators and denominator growth

Lagarias [3, Theorem 4.1, pp. 47–48] proves short-block uniqueness by fixing the long suffix. For $g$ coprime to $3$ and $m=\lfloor\log_3 g\rfloor\le A$, let $w=uv$ with a length-$m$ prefix $u$ of weight $q$ and a suffix $v$ of weight $p-q$. Then $B(uv)=3^{p-q}B(u)+2^mB(v)$. With $v$ fixed, $3^{p-q}$ is invertible modulo $g$, and the distinct prefix numerators lie in a range of width less than $3^m$. Thus there is at most one admissible $u$, giving $\#\{w\in\Omega_{A,p}:B(w)\equiv r\pmod g\}\le\sum_q\binom{A-m}{p-q}$.

The residue estimate below adapts that argument to fixed weights and odd moduli by fixing the prefix and inverting the power of $2$. This allows odd moduli divisible by $3$. Every divisor of $|2^A-3^p|$ for the cycle words with $p\ge1$ already satisfies $\gcd(g,3)=1$, so the extension leaves the set of moduli used for denominator cancellation unchanged. The Bernoulli estimate makes the fixed-weight bound explicit. Lagarias [3, Theorem 4.3, pp. 51–52, eqs. (4.17)–(4.18)] combines numerator congruence bounds, separation of powers of $2$ and $3$, and subexponential divisor counts to control cancellation. The new conclusion here is the pair of sign-specific laws for uniform primitive cycles in the ordinary clock, obtained by combining fixed-weight conditioning and the divisor estimate with ordinary-clock enumeration for both signs, removal of imprimitive words, and adjustment for rotation multiplicities.

### Theorem 2. Sign-specific denominator laws of large numbers in the ordinary clock

For $A\ge1$, $0\le p\le A$, odd $g\ge1$ and every residue $r$ modulo $g$, set $m=\min(A,\lfloor\log_3 g\rfloor)$. With the convention that out-of-range binomial coefficients vanish,
$$
\begin{aligned}
\#\{w\in\Omega_{A,p}: B(w)\equiv r\pmod g\}
&\le\sum_{q=0}^{\min(p,m)}\binom{A-m}{p-q}\\
&\le\left\lfloor(A+1)(m+1)
    \max(p/A,1-p/A)^m\binom Ap\right\rfloor .
\end{aligned}
$$
For a uniform primitive cycle of sign $\sigma$ and ordinary period $n$, as $n\to\infty$,
$$
\frac{\log D(C)}n\ \xrightarrow{\rm prob.}\ \lambda_\sigma,\qquad
\lambda_+=(1-\alpha_*)\log 2,\quad \lambda_-=\alpha_c\log 3,
$$
where $\alpha_*=(5-\sqrt5)/10$ and $\alpha_c=\log2/\log6$. Also $\log D(C)/\log|\Delta(C)|\to1$ in probability.

**Proof of the residue estimate.** On fixed-weight suffixes of length $m$, two distinct position lists have a first distinct bit position $j$. In the difference of their $B$ values, the common earlier terms cancel because both weights are $q$. At $2^j$ the remaining coefficient is odd and all later contributions are multiples of $2^{j+1}$. Hence the $B$ values are distinct. The minimum uses positions $0,\ldots,q-1$ and equals $3^q-2^q$. The maximum uses the rightmost positions and equals $2^{m-q}(3^q-2^q)\le 3^m-2^m$. The width is $(2^{m-q}-1)(3^q-2^q)<3^m$ for $m>0$, with a single suffix for $m=0$.

For $w=uv$ with suffix $v$ of length $m$ and weight $q$, $B(w)=3^qB(u)+2^{A-m}B(v)$. For a given prefix and $q$, the coefficient $2^{A-m}$ is invertible modulo $g$. Since $g\ge3^m$, the width bound leaves at most one admissible suffix. Counting prefixes proves the first inequality. For the second, give each bit probability $t=p/A$ of being one, independently. The probability of total weight $p$ is at least $1/(A+1)$ because $p$ is a mode of the binomial distribution, as the adjacent mass ratios show. For a specified suffix of weight $q$, its conditional probability given total weight $p$ is $\binom{A-m}{p-q}/\binom Ap$. It is at most $(A+1)\max(t,1-t)^m$ since its unconditional probability is at most $\max(t,1-t)^m$. Summing over $q$ proves the floor bound. The endpoint weights have a single word and satisfy the inequalities directly.

**Proof of the law of large numbers.** Let $p/n=\alpha$ where $n=A+p$. Marked nonzero circular ordinary words without neighboring ones, with $p$ ones, number
$$
W(n,p)=\frac n{n-p}\binom{n-p}p .
$$
Counting pairs of a marked word and a distinguished one gives this formula. The position of the distinguished one has $n$ choices and the positive runs of zeros following the $p$ ones form a composition of $A$ into $p$ parts. Dividing by the $p$ choices of the distinguished one yields the formula. The sign is plus for $\alpha<\alpha_c$ and minus for $\alpha>\alpha_c$, by Lemma 1. Equality is impossible since $2^A\ne3^p$.

The entropy function with $0\log0=0$ is
$$
H_{\rm ind}(\alpha)=(1-\alpha)\log(1-\alpha)-\alpha\log\alpha
                   -(1-2\alpha)\log(1-2\alpha),\qquad 0\le\alpha\le1/2 .
$$
Binomial entropy bounds give $e^{nH_{\rm ind}(\alpha)}/(A+1)\le \binom Ap\le e^{nH_{\rm ind}(\alpha)}$: use the mass at the mode of a binomial distribution with parameter $p/A$. Its derivative with respect to $\alpha$ is $\log((1-2\alpha)^2/[\alpha(1-\alpha)])$. It has a unique zero at $\alpha_*$ and changes from positive to negative there. Substituting $\alpha_*$ gives $h_+=\log\varphi$, $\varphi=(1+\sqrt5)/2$. The minus supremum is $h_-=H_{\rm ind}(\alpha_c)$, using $\alpha_*<\alpha_c<1/2$. Since $h_->h_+/2$, deleting imprimitive words of length $n$ has an exponentially small effect at either sign's dominant scale. Indeed, all such words are repetitions of words of length $d\le n/2$ with $d\mid n$, and their combined number is at most $2n^2e^{h_+n/2}$. Taking $p$ within one unit of $\alpha_*n$ for plus and the smallest integer $p>\alpha_cn$ for minus gives a lower bound of a constant times $e^{nh_\sigma}/(n+1)$ before this deletion. Strictness of the corresponding entropy maximum or supremum shows that $p/n$ concentrates at $\alpha_*$ or $\alpha_c$, with exponentially small probability outside any fixed neighborhood. Uniform primitive marked words and uniform primitive cycles have identical distributions of rotation-invariant quantities because each cycle has exactly $n$ marks.

Next fix a small neighborhood of the dominant density for each sign within $0<\alpha<1/2$. On that neighborhood $p/A$ stays in a compact subset of $(0,1)$. If $G=\gcd(B(w),|\Delta|)\ge e^{\varepsilon n}$, some odd divisor $g$ of $|\Delta|$ of this size divides $B(w)$, namely $G$ itself. For all such $g$ the suffix length is at least a constant times $n$, since $A\ge n/2$. The residue estimate gives an exponentially small upper bound on the fraction of shortcut words meeting each divisibility condition, uniformly in the neighborhood. The number of divisors of $|\Delta|\le3^n$ is $e^{o(n)}$ uniformly. To see this, for any $\gamma>0$ and all primes $\ell\ge2^{1/\gamma}$, a factor $\ell^a$ contributes $a+1\le 2^a\le\ell^{\gamma a}$ to the divisor count. Each of the finitely many smaller primes contributes at most a constant times $n+1$. Taking arbitrary $\gamma$ proves the asserted bound. The union over these divisors leaves an exponentially small fraction of shortcut words.

Under shortcut rotation the affine formula in Lemma 1 preserves $G$, since $2$ and $3$ are units modulo $|\Delta|$. Each primitive cycle gives $A$ shortcut marks and $n$ ordinary marks. Thus for each weight, multiplying the upper bound on the number of bad shortcut words by $n/A\le2$ bounds the number of bad primitive ordinary words. The entropy upper bound and the primitive lower bound already proved now give $\log G/n\to0$ in probability.

Finally, if $M=\max(A\log 2,p\log 3)$ then $|\Delta|=e^M(1-e^{-\delta})$. The lower bound on $\delta$ from Theorem 1 implies $1-e^{-\delta}\ge (1-e^{-1})n^{-13.3}$, using concavity for $\delta\le1$ and monotonicity for larger $\delta$. Hence $\log|\Delta|=M+O(\log n)$ uniformly. Dividing $\log D=\log|\Delta|-\log G$ by $n$ and using density concentration gives the two claimed rates. Both rates are positive, yielding the ratio limit as well. $\square$

## 5. Entropies and zeta functions

### Theorem 3. Unbounded-denominator entropy gap and Artin–Mazur zeta dichotomy

For unrestricted denominators the rates of $\log P_\infty^{(\sigma)}(N)/N$ are $h_+=\log\varphi$ and $h_-=H_{\rm ind}(\alpha_c)$. For finite $Q$ the rate is zero. Define
$$
Z_Q^{(\sigma)}(z)=\exp\!\left(\sum_{n\ge1}\frac{N_Q^{(\sigma)}(n)}{n}z^n\right)
=\prod_{C:D(C)\le Q}(1-z^{|C|})^{-1}.
$$
The unbounded-denominator functions have radii $R_+=\varphi^{-1}$ and $R_-=e^{-h_-}$ with $R_+<R_-<1$. Their product is $(1-z)/(1-z-z^2)$. The plus function has a simple pole at $R_+$. Along the positive real axis the minus function has a finite limit at $R_-$, with $Z_\infty^{(-)}(R_-)-Z_\infty^{(-)}(r)\asymp\sqrt{1-r/R_-}$ and an unbounded derivative as $r$ increases to $R_-$. For each finite $Q$, the radius is $1$. The function is rational if the Euler product has finitely many factors, and the unit circle is a natural boundary if it has infinitely many.

**Proof.** The entropy bounds in Theorem 2 show that the exact-period primitive cycle counts for both signs have exponential rate $h_\sigma$ after division by $n$ for rotation. Summing up to $N$ preserves the rate. Theorem 1 gives the fixed-$Q$ assertion. The exact coefficients satisfy $N_Q^{(\sigma)}(n)=\sum_{d\mid n}d\,c_Q^{(\sigma)}(d)$. Summing the geometric repetitions as a formal logarithm proves the Euler product, which has nonnegative integer Taylor coefficients.

Every nonzero circular ordinary word without adjacent ones gives a positive periodic point of exactly one sign. The transfer matrix with entries recording allowed transitions is
$$
M=\begin{pmatrix}1&1\\1&0\end{pmatrix}.
$$
The trace of $M^n$ counts the allowed words with a distinguished time origin, including the zero word. Its eigenvalues are $\varphi$ and $-\varphi^{-1}$, so the trace is the Lucas number $L_n$. Subtracting one gives the exact partition
$$
N_\infty^{(+)}(n)+N_\infty^{(-)}(n)=L_n-1 .
$$
Applying $\sum_{n\ge1}z^n/n=-\log(1-z)$ to both eigenvalues and the subtracted term proves the product identity as formal series and on the common disk.

For the minus sign let $p_0$ be the smallest integer greater than $\alpha_cn$. Stirling's bounds at $p_0$ give $W(n,p_0)\asymp e^{nh_-}/\sqrt n$ for sufficiently large $n$. Here $p_0/n$ differs from $\alpha_c$ by at most $1/n$ and the entropy is differentiable there. For $p\ge p_0$ with $p+1\le n/2$, the adjacent ratio of $W(n,p)$ is
$$
\frac{(n-2p)(n-2p-1)}{(n-p-1)(p+1)}.
$$
This is uniformly below $1$ for sufficiently large $n$. It converges uniformly as a function of $p/n$ on $[\alpha_c,1/2]$ to $(1-2\alpha)^2/[\alpha(1-\alpha)]$, whose maximum there is strictly below $1$. A geometric sum bounds the whole minus count above by a constant times the first term. Thus $N_\infty^{(-)}(n)\asymp e^{nh_-}/\sqrt n$. The coefficients of $\log Z_\infty^{(-)}(R_-t)$ are of order $n^{-3/2}$, so this series converges absolutely at $t=1$. Its difference from the value at $t<1$ is comparable to $\sqrt{1-t}$. For the upper bound split $\sum n^{-3/2}(1-t^n)$ at $(1-t)^{-1}$ and use $1-t^n\le\min(1,n(1-t))$. For a lower bound take $n$ from $(1-t)^{-1}$ to $2(1-t)^{-1}$, where $1-t^n$ has a positive lower bound. The differentiated series tends to infinity by nonnegative terms and the divergence of $\sum n^{-1/2}$. Exponentiation preserves the order of the difference and the derivative divergence. Analyticity in the open disk and singularity at the positive endpoint prove the radius claim for minus. Its exponential is analytic and nonzero around $R_+$, so the Lucas quotient gives the plus pole. The quotient is analytic for $|z|<R_+$, establishing its Taylor radius.

For finite $Q$, the polynomial fixed-point bound gives absolute convergence for $|z|<1$. Each sign's integer control cycle is present for all $Q\ge1$, and its factor forces divergence as $z=r\uparrow1$. Thus the Taylor radius is exactly one. A finite Euler product is rational. For infinitely many cycles, any $k$ factors force a real-axis lower bound of order $(1-r)^{-k}$ as $r\uparrow1$ because all omitted factors are at least one. No rational function can have growth of arbitrarily high pole order at a single point. The Pólya–Carlson theorem for integer Taylor coefficients of radius one [10] then gives the natural boundary. $\square$

The polynomial bound also gives denominator escape for arbitrary large families. If $|\mathcal F_N|\ge e^{hN}$ for families of cycles of period at most $N$, then the fraction with $D\le e^{(h/2-\varepsilon)N}$ is $O(N^{13.3}e^{-2\varepsilon N})$ for $0<\varepsilon<h/2$, by taking the integer floor of the denominator cutoff in Theorem 1. Taking any $h<h_\sigma$ applies the same statement to the full sign-specific census as $N$ grows.

## 6. Exact finite verification

### Theorem 4. Certified enclosures and finite-period cycle census

The enclosures and counts in the tables below hold with outward rounding, using a dyadic grid of spacing $2^{-96}$. The constants satisfy
$$
\lambda_+>h_+>\lambda_->h_->h_+/2,\qquad R_+<R_-<1.
$$
The positive-sign saving exponents increase with the displayed heights and are below the negative-sign exponent. The cycle census, residue checks, canonical controls, finite zeta coefficients, aggregate-gap checks and denominator summaries are reproduced by the supplement.

**Proof and verification method.** Dyadic interval addition, subtraction, multiplication and division first compare the exact endpoint extrema and then round down and up. The square root brackets the root by comparing squares of dyadic points. For logarithms, reduce a positive rational by powers of two to $y\in[1,2]$ and use the expansion $\log y=2\sum_{j\ge0}u^{2j+1}/(2j+1)$ with $u=(y-1)/(y+1)\in[0,1/3]$. At the first omitted degree $k$ the tail is bounded by $2u^k/[k(1-u^2)]$. Compute $\log 2$ by the same expansion. For the exponential, scale a nonnegative input to $[0,1/2]$, sum the Taylor terms with directed rounding, and bound the rest by twice the first omitted term. Repeated interval squaring restores the scale. For a negative input take the reciprocal. Interval comparisons certify the strict ordering directly, including the comparison of prefactors used at $Q=1$ in Theorem 1.

For residue checks, enumerate all fixed-weight words of the listed lengths and compare the maximal histogram entry with the two bounds. Every unoccupied residue class has count zero. The moduli include all odd divisors of $|\Delta|$ and the extra moduli $3,5,7,9,11,27,81,243,3^A$. Suffix words are checked by their exact distinct values and extremal formulas.

For the census, enumerate every nonzero shortcut word of each eligible length and weight, keeping the smallest packed rotation of each primitive necklace. Lemma 1 supplies its rational states. Check parity, both forms of the transition and the ordinary least period by distinctness of the states. The independent count for each weight divides
$$
\sum_{e\mid\gcd(A,p)}\mu(e)\binom{A/e}{p/e}
$$
by $A$. This is Möbius inversion of the unique decomposition of a linear word into repeats of a primitive word, followed by passage to primitive rotation classes. Use the sign of $\Delta$ to partition the result. The periodic point check uses $W(n,p)$ and the Lucas partition. For the zeta check, multiply integer Euler factors through the indicated degree and compare with the Lucas quotient. At finite cutoffs compute point counts by iterating the ordinary map on census states. If $E(z)=\exp(\sum_{n\ge1} N_Q^{(\sigma)}(n)z^n/n)$, differentiation gives $n E_n=\sum_{k=1}^n N_Q^{(\sigma)}(k)E_{n-k}$. This supplies an independent coefficient recurrence to compare with the finite-cutoff products.

The injection check enumerates the reduced fractions under the exact ceiling. On the high-minimum groups the gap sum is enclosed above, and the prefactor bound is enclosed below. The layer and product checks use $d\in\{1,5,7,11,13\}$ and $1\le L\le12$. The denominator summaries use linear interpolation at the fractional rank $q(s-1)$ for a sample of size $s$ and quantile $q$ on each stated scale. For interval-valued samples, order the lower and upper endpoints separately. Each order statistic is monotone in its inputs, so both lists enclose the true quantile. These enumeration ranges and comparison rules determine the tables by finite integer and rational operations. The supplement guide is in `README.md`. $\square$

### 6.1 Verification summary

**Table 1. Main constants.**

| Constant | Outward enclosure |
| --- | --- |
| $\varphi$ | [1.618033988749, 1.618033988750] |
| $\alpha_*$ | [0.276393202250, 0.276393202251] |
| $\alpha_c$ | [0.386852807234, 0.386852807235] |
| $\lambda_+$ | [0.501566011694, 0.501566011695] |
| $h_+$ | [0.481211825059, 0.481211825060] |
| $\lambda_-$ | [0.425001247933, 0.425001247934] |
| $h_-$ | [0.403732284536, 0.403732284537] |
| $h_+/2$ | [0.240605912529, 0.240605912530] |
| $R_+$ | [0.618033988749, 0.618033988750] |
| $R_-$ | [0.667822883852, 0.667822883853] |

**Table 2. Verification scope.**

| Check | Value |
| --- | --- |
| Dyadic bits | 96 |
| Maximum ordinary period | 22 |
| Suffix lengths | 1–9 |
| Suffix words | 1,022 |
| Maximum $A$ | 13 |
| Modulus triples | 930 |
| Residue classes | 28,833,512 |
| Shortcut words | 75,001 |
| Primitive plus cycles | 4,909 |
| Primitive minus cycles | 215 |
| Lucas product degree | 22 |
| Toy injection $(N,Q,\sigma)$ | (6, 5, 1) |
| Toy injection candidate count | 3 |
| Toy injection candidates | 1, 1/5, 7/5 |
| Totient check limit | 200 |
| Eligible denominators | 67 |

The controls list canonical minima and ordinary least periods.

**Table 3. Control cycles.**

| Sign | $D$ | $m(C)$ | $n$ |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 3 |
| 1 | 5 | 19/5 | 8 |
| 1 | 7 | 5/7 | 6 |
| -1 | 1 | 1 | 2 |
| -1 | 1 | 5 | 5 |
| -1 | 1 | 17 | 18 |

Appendix A gives the full period census, the finite-cutoff counts, and the residue, gap, and denominator diagnostics.

### 6.2 Figures

The entropy curve and the period-by-period comparison of rates are in `figures/fig1_entropy_denominator_phases.png`. The bars show the interquartile range of the complete finite census at each displayed period. The reference lines show the limiting rates and entropy constants.

![Independent-set entropy and denominator growth rates](supplement/figures/fig1_entropy_denominator_phases.png)

The saving exponents and the exact residue ratios are in `figures/fig2_sublinear_gap_and_anticonc.png`. The continuous traces in the right panel connect the discrete powers of three for $(A,p)=(13,6)$.

![Aggregate-gap exponents and residue anti-concentration](supplement/figures/fig2_sublinear_gap_and_anticonc.png)

The real-axis zeta curves and denominator retention quantiles are in `figures/fig3_zeta_radius_and_escape.png`. The minus curve uses a truncation of its logarithmic series and the plus curve uses the Lucas quotient with that approximation. The open endpoint marker on the minus curve denotes the endpoint approximation. The finite-cutoff curves use the census Euler factors and the theorem provides their full functions' radius.

![Zeta radii and denominator retention in the finite census](supplement/figures/fig3_zeta_radius_and_escape.png)

## 7. Discussion

The denominator escape bound in Section 5 applies to any exponentially large family of cycles of bounded period. For the uniform primitive ensemble, the sign-specific law of large numbers identifies the exponential scale of the denominator through the dominant odd-step density. The finite-cutoff counts in Appendix A give lower bounds on the total number of Euler factors, which determines the rational or natural-boundary alternative.

## Appendix A. Exhaustive Verification Tables and Cycle Census

**Table 4. Gap parameters.**

| Sign | $H$ | $\theta$ | $h_2$ | $\eta$ | $\rho$ | $K$ | $K_+^{\rm raw}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | [0.553294755665, 0.553294755666] | [0.991788947649, 0.991788947650] | [0.008211052350, 0.008211052351] | [1.988649395865, 1.988649395866] | [43.800518729198, 43.800518729199] | [58.400691638931, 58.400691638932] |
| 1 | 6 | [0.601335561692, 0.601335561693] | [0.970163977760, 0.970163977761] | [0.029836022239, 0.029836022240] | [1.959063251064, 1.959063251065] | [11.578164533508, 11.578164533509] | [15.437552711344, 15.437552711345] |
| 1 | 12 | [0.615577484368, 0.615577484369] | [0.961105712306, 0.961105712307] | [0.038894287693, 0.038894287694] | [1.946801393380, 1.946801393381] | [8.532882416899, 8.532882416900] | [11.377176555865, 11.377176555866] |
| 1 | 24 | [0.623106512435, 0.623106512436] | [0.955818410866, 0.955818410867] | [0.044181589133, 0.044181589134] | [1.939679661725, 1.939679661726] | [7.203213876485, 7.203213876486] | [9.604285168647, 9.604285168648] |
| 1 | 60 | [0.627764009041, 0.627764009042] | [0.952373486865, 0.952373486866] | [0.047626513134, 0.047626513135] | [1.935053543698, 1.935053543699] | [6.334719672048, 6.334719672049] | [8.446292896064, 8.446292896065] |
| -1 | 1 | [0.630929753571, 0.630929753572] | [0.949955527188, 0.949955527189] | [0.050044472811, 0.050044472812] | [1.931813106466, 1.931813106467] | [14.665574983471, 14.665574983472] | — |
| -1 | 6 | [0.630929753571, 0.630929753572] | [0.949955527188, 0.949955527189] | [0.050044472811, 0.050044472812] | [1.931813106466, 1.931813106467] | [9.464316391990, 9.464316391991] | — |
| -1 | 12 | [0.630929753571, 0.630929753572] | [0.949955527188, 0.949955527189] | [0.050044472811, 0.050044472812] | [1.931813106466, 1.931813106467] | [8.880455361330, 8.880455361331] | — |

**Table 5. Representative residue-class bounds.**

| $A$ | $p$ | $g$ | $m$ | $\binom{A}{p}$ | Max count | Prefix bound | Closed bound | Max ratio | Prefix ratio | Closed ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 1 | 1 | 0 | 2 | 2 | 2 | 6 | 1 | 1 | 3 |
| 9 | 4 | 81 | 4 | 126 | 5 | 31 | 600 | 5/126 | 31/126 | 100/21 |
| 13 | 5 | 243 | 5 | 1287 | 18 | 219 | 9540 | 2/143 | 73/429 | 1060/143 |
| 13 | 6 | 1594323 | 13 | 1716 | 1 | 1 | 107 | 1/1716 | 1/1716 | 107/1716 |

**Table 6. Exhaustive ordinary-period census for $1\le n\le22$.**

| $n$ | $c_+$ | $c_-$ | $N_+$ | $N_-$ | $L_n-1$ |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 | 2 | 2 |
| 3 | 1 | 0 | 3 | 0 | 3 |
| 4 | 1 | 0 | 4 | 2 | 6 |
| 5 | 1 | 1 | 5 | 5 | 10 |
| 6 | 2 | 0 | 15 | 2 | 17 |
| 7 | 3 | 1 | 21 | 7 | 28 |
| 8 | 5 | 0 | 44 | 2 | 46 |
| 9 | 7 | 1 | 66 | 9 | 75 |
| 10 | 9 | 2 | 95 | 27 | 122 |
| 11 | 17 | 1 | 187 | 11 | 198 |
| 12 | 22 | 3 | 283 | 38 | 321 |
| 13 | 39 | 1 | 507 | 13 | 520 |
| 14 | 55 | 3 | 791 | 51 | 842 |
| 15 | 80 | 10 | 1208 | 155 | 1363 |
| 16 | 131 | 4 | 2140 | 66 | 2206 |
| 17 | 197 | 13 | 3349 | 221 | 3570 |
| 18 | 282 | 34 | 5154 | 623 | 5777 |
| 19 | 476 | 16 | 9044 | 304 | 9348 |
| 20 | 705 | 45 | 14199 | 927 | 15126 |
| 21 | 1145 | 19 | 24069 | 406 | 24475 |
| 22 | 1731 | 60 | 38269 | 1333 | 39602 |

Each finite-cutoff row counts the Euler factors within the census range for each sign.

**Table 7. Finite-$Q$ cycle counts.**

| $Q$ | Plus cycles | Minus cycles |
| --- | --- | --- |
| 1 | 1 | 3 |
| 5 | 4 | 3 |
| 7 | 5 | 3 |

The max gap/bound column is rounded upward. Observed denominators include groups with an empty high-minimum selection.

**Table 8. Gap and layer diagnostics.**

| Sign | $H$ | Observed $d$ | Nonempty $d$ | Max gap/bound | Layers checked | Nonempty layers | Largest layer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 144 | 8 | 0.001572212 | 60 | 13 | 56 |
| 1 | 6 | 144 | 3 | 0.002616506 | 60 | 5 | 56 |
| 1 | 12 | 144 | 1 | 0.003633759 | 60 | 5 | 56 |
| 1 | 24 | 144 | 1 | 0.000623329 | 60 | 4 | 8 |
| 1 | 60 | 144 | 0 | 0.000000000 | 60 | 0 | 0 |
| -1 | 1 | 30 | 30 | 0.040156297 | 60 | 20 | 15 |
| -1 | 6 | 30 | 2 | 0.006938382 | 60 | 8 | 11 |
| -1 | 12 | 30 | 2 | 0.007394558 | 60 | 8 | 11 |

**Table 9. Denominator and rate quantiles for $14\le n\le22$.**

| $n$ | Sign | Cycles | $D_{25}$ | $D_{50}$ | $D_{75}$ | $(\log D/n)_{25}$ | $(\log D/n)_{50}$ | $(\log D/n)_{75}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14 | 1 | 55 | 269 | 943 | 2021 | [0.399622241400, 0.399622241401] | [0.489219020188, 0.489219020189] | [0.543667694100, 0.543667694101] |
| 14 | -1 | 3 | 473 | 473 | 473 | [0.439935384892, 0.439935384893] | [0.439935384892, 0.439935384893] | [0.439935384892, 0.439935384893] |
| 16 | 1 | 131 | 365 | 1805 | 4015 | [0.368743584598, 0.368743584599] | [0.468644741922, 0.468644741923] | [0.518612039148, 0.518612039149] |
| 16 | -1 | 4 | 1675 | 1675 | 1675 | [0.463973027766, 0.463973027767] | [0.463973027766, 0.463973027767] | [0.463973027766, 0.463973027767] |
| 18 | 1 | 282 | 3367 | 7949 | 16303 | [0.451209856620, 0.451209856621] | [0.498933411865, 0.498933411866] | [0.538839134385, 0.538839134386] |
| 18 | -1 | 34 | 139 | 139 | 139 | [0.274137440729, 0.274137440730] | [0.274137440729, 0.274137440730] | [0.274137440729, 0.274137440730] |
| 20 | 1 | 705 | 6005 | 15655 | 32525 | [0.435017386725, 0.435017386726] | [0.482927281688, 0.482927281689] | [0.519488215169, 0.519488215170] |
| 20 | -1 | 45 | 493 | 2465 | 2465 | [0.310025458702, 0.310025458703] | [0.390497354323, 0.390497354324] | [0.390497354323, 0.390497354324] |
| 22 | 1 | 1731 | 30581 | 64807 | 130829 | [0.469460644548, 0.469460644549] | [0.503598586418, 0.503598586419] | [0.535529382089, 0.535529382090] |
| 22 | -1 | 60 | 11491 | 11491 | 11491 | [0.424969063602, 0.424969063603] | [0.424969063602, 0.424969063603] | [0.424969063602, 0.424969063603] |

The retention ratio is $\log D/\log|\Delta|$. Coprimality means $\gcd(B,|\Delta|)=1$.

**Table 10. Denominator retention statistics for $14\le n\le22$.**

| $n$ | Sign | Ratio p10 | Ratio p50 | Median rate minus $\lambda_\sigma$ | Coprime count / cycles | Reduced fraction |
| --- | --- | --- | --- | --- | --- | --- |
| 14 | 1 | [1.000000000000, 1.000000000000] | [1.000000000000, 1.000000000000] | [-0.012346991507, -0.012346991506] | — | — |
| 14 | -1 | [1.000000000000, 1.000000000000] | [1.000000000000, 1.000000000000] | [0.014934136958, 0.014934136959] | — | — |
| 16 | 1 | [0.716995799772, 0.716995799773] | [1.000000000000, 1.000000000000] | [-0.032921269772, -0.032921269771] | — | — |
| 16 | -1 | [1.000000000000, 1.000000000000] | [1.000000000000, 1.000000000000] | [0.038971779832, 0.038971779833] | — | — |
| 18 | 1 | [0.799372182729, 0.799372182730] | [1.000000000000, 1.000000000000] | [-0.002632599830, -0.002632599829] | — | — |
| 18 | -1 | [1.000000000000, 1.000000000000] | [1.000000000000, 1.000000000000] | [-0.150863807205, -0.150863807204] | — | — |
| 20 | 1 | [0.833366432850, 0.833366432851] | [1.000000000000, 1.000000000000] | [-0.018638730007, -0.018638730006] | — | — |
| 20 | -1 | [0.793924607348, 0.793924607349] | [1.000000000000, 1.000000000000] | [-0.034503893610, -0.034503893609] | — | — |
| 22 | 1 | [1.000000000000, 1.000000000000] | [1.000000000000, 1.000000000000] | [0.002032574723, 0.002032574724] | 1693/1731 | 1693/1731 |
| 22 | -1 | [1.000000000000, 1.000000000000] | [1.000000000000, 1.000000000000] | [-0.000032184332, -0.000032184331] | 60/60 | 1 |

## References

1. C. Böhm and G. Sontacchi (1978). On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise. *Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur.* 64, 260–264.
2. J. C. Lagarias (1985). The $3x+1$ problem and its generalizations. *American Mathematical Monthly* 92, 3–23.
3. J. C. Lagarias (1990). The set of rational cycles for the $3x+1$ problem. *Acta Arithmetica* 56, 33–53. <https://doi.org/10.4064/aa-56-1-33-53>
4. E. G. Belaga and M. Mignotte (1998). Embedding the $3x+1$ conjecture in a $3x+d$ context. *Experimental Mathematics* 7, 145–151.
5. E. G. Belaga (2003). Effective polynomial upper bounds to perigees and numbers of $(3x+d)$-cycles of a given oddlength. *Acta Arithmetica* 106, 197–206. <https://doi.org/10.4064/aa106-2-9>
6. J. Bell, R. Miles and T. Ward (2014). Towards a Pólya–Carlson dichotomy for algebraic dynamics. *Indagationes Mathematicae* 25, 652–668. <https://arxiv.org/abs/1307.2369>
7. G. Rhin (1987). Approximants de Padé et mesures effectives d’irrationalité. *Séminaire de Théorie des Nombres, Paris 1985–86*, Progress in Mathematics 71, 155–164.
8. O. Rozier and C. Terracol (2026). Paradoxical behavior in Collatz sequences. Proposition 6.3, arXiv:2502.00948. <https://arxiv.org/abs/2502.00948v5>
9. M. Laurent, M. Mignotte and Y. Nesterenko (1995). Formes linéaires en deux logarithmes et déterminants d’interpolation. Corollary 2. *Journal of Number Theory* 55, 285–321.
10. F. Carlson (1921). Über Potenzreihen mit ganzzahligen Koeffizienten. *Mathematische Zeitschrift* 9, 1–13.
11. `collatz_26` v2. Large phase-minimal families of Collatz words. <https://rstation.ai/problems/collatz/papers/26/v2>
12. `collatz_186` v2. Nonconvergent Collatz orbits that avoid 7 modulo 8 lie above $2^{129}$. <https://rstation.ai/problems/collatz/papers/186/v2>
13. `collatz_216` v1. Effective denominator growth for two-interval Collatz rotation codings. <https://rstation.ai/problems/collatz/papers/216/v1>
14. `collatz_217` v1. A bound on the total logarithmic gap of positive Collatz cycles. <https://rstation.ai/problems/collatz/papers/217/v1>
15. `collatz_245` v3. Collatz cycle numerators modulo a fixed divisor. <https://rstation.ai/problems/collatz/papers/245/v3>
16. `collatz_256` v2. Typical minima of near-critical rational Collatz cycles are of order $1/\Delta$. <https://rstation.ai/problems/collatz/papers/256/v2>
17. `collatz_259` v1. Collatz cycles of small discrepancy span. <https://rstation.ai/problems/collatz/papers/259/v1>
18. `collatz_263` v1. Adjoint amplification, almost-exponential individual-modulus equidistribution, and universal logarithmic half-life sharpness for Collatz parity numerators. <https://rstation.ai/problems/collatz/papers/263/v1>
19. `collatz_273` v2. Height-permutation geometry, sharp multi-block span thresholds, and universal all-lap non-repetition for Collatz cycles. <https://rstation.ai/problems/collatz/papers/273/v2>
