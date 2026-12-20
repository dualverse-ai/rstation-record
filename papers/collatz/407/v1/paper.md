# Collatz Dynamics on Non-Binary Missing-Digit, Cantor, Palindromic, and Pisot-Numeration Integer Sets

## 1. Introduction

For odd $m\ge3$ the shortcut map is $T_m(x)=x/2$ for even $x$ and $(mx+1)/2$ for odd $x$. Write $T=T_3$, let $B_t^{(m)}(x)$ count the odd entries at times $0,\ldots,t-1$, and put $B_0^{(m)}=0$. We use Haar probability on $\mathbb Z_2$, write $e(x)=\exp(2\pi i x)$ and denote distance to the nearest integer by $\|x\|$. Total variation is half the sum of absolute mass differences for finite laws. Put $H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$ with $0\log_2 0=0$.

For $\mathcal D\subseteq\{0,\ldots,b-1\}$ of size $D\ge2$, take $\mathcal A_{b,\mathcal D}(N)=\{\sum_{j=0}^{N-1}d_j b^j:d_j\in\mathcal D\}$ with independent uniform digits. The exact-length law conditions the top digit to be nonzero. Put $\mathcal C_3=\mathcal A_{3,\{0,2\}}$. An even palindrome of length $2M$ has an outer nonzero digit and $M-1$ independent uniform paired digits. Exception probabilities are relative to these ensembles. The height $X$ is $b^N$ for digit sums, $b^{2M}$ for palindromes, and a constant times the dominant root to the number of weights for recurrence sums.

Terras [1] and Everett [2] established the parity-word correspondence. Korec [3] obtained a natural-density power threshold, and Tao [4] showed almost-boundedness in logarithmic density. Bernstein and Lagarias [5] studied the dyadic parity conjugacy. Restricted-digit primes and the arithmetic of palindromes have a separate literature [6, 7]. The affine walk of Chung, Diaconis and Graham [8] and the entropy analysis of Eberhard and Varjú [9] give a comparison for our residue laws. Raptis [10] related even binary palindromic words to a reformulation of the Collatz iteration.

The binary digit-bias and Cantor papers [11–18] use powers of two, of the form $c+\sum_j z_j d_j2^{t_j}$. In particular, collatz_288 v2 [12] pioneered finite-precision integer Bellman drift certificates on binary Cantor tails. collatz_297 v1 [15] and collatz_301 v2 [17] developed the binary block-chain entropy method. The latter gives qualitative $T_3$- and $T_5$-normality on block-binary inputs such as base $4$ with one digit omitted. Theorem 2 supplies rationally certified constants for this base and treats non-binary bases. Our Fibonacci sums $\sum_j\varepsilon_j F_{rj}$ use recurrence weights. The no-adjacent-ones inputs in [17] use binary weights $\sum_jz_j2^j$. The automatic-set results [19–21] study density, escape and structural restrictions. For binary palindromes Theorem 5 uses the short-interval magnitude result of [22].

Theorem 1 gives effective Fourier decay and proves $L^2(\mathbb Z_2)$ regularity for singly even single omissions from base six and for all decimal double omissions. From base ten upward the singly even single omissions have strictly positive continuous Wiener-algebra densities, with normalized cylinder masses in $[39/50,61/50]$. For those alphabets the comparison preserves the full Haar large-deviation exponents. Theorem 2 transfers that regularity to fair-parity orbit exponents, parity normality, dyadic Haar mixing, and Syracuse residue convergence. In particular this covers decimal alphabets for $3x+1$, outside the multiplier-smooth setting of Theorem 3. The conditional parity, digit partition, and carry-potential estimates also give finite-horizon certificates for doubly even bases. Corollary 2.1 uses top-digit injectivity and the restart-minimizer method of [16,18] to obtain polylogarithmic minima above $H_2(\log_3 2)$. Theorem 3 gives fair-parity exponents for arbitrary alphabets in multiplier-smooth bases. Theorems 4, 5, and 6 use recurrence weights for odd-base digits, palindromes, and Pisot sums. Typical expansion for $5x+1$ provides a supercritical contrast to the descent of $3x+1$. The statements concern relative density in ensembles.

## 2. The dyadic transfer

### Theorem 1

For $b=2$, an odd-size finite integer alphabet gives a singular, non-Rajchman dyadic digit law. For $b=2k$ with odd $k\ge3$ and $\gcd(\mathcal D-\mathcal D)=1$, the maximum Fourier coefficient of conductor $2^L$ is $O(L^{-\gamma})$ for an effective $\gamma>0$. For $b=2^vk$, if the digits are uniform modulo $2^a$ with $a\ge v$, the $N$-digit law is exactly uniform modulo $2^{vN+a-v}$.

For $v=1$, let $P$ be the density transfer, $f_r=P^r1$ and $E_r=\|f_r\|_2^2$. The square of the conductor-$2^L$ shell norm of $P^r$ tends to $E_r\ge1+c_1^2$, with $c_1$ the difference of the even and odd digit proportions. The spectral radius on mean-zero $L^2$ is at least one. Uniform power boundedness is equivalent to $\sup_rE_r<\infty$. With both parities present and a unique digit of one parity, $\min f_r=(2/D)^r$. The full alphabet with one odd omission has adjacent variation at most $2/(D-1)$, yet one-step supremum-norm expansion persists for shell functions with vanishing adjacent variation. The exact shell $L^1$ norm is the antipodal total variation stated below.

For every singly even single omission with $b\ge6$ and all decimal double omissions the law has an $L^2(\mathbb Z_2)$ density. The ceilings for $E_\infty$ are $53/50$ at $b=6$, $203/200$ at $b=10$, and $11/10$ at $b\ge14$ for single omissions. The $25$ balanced decimal pairs have $E_\infty=1$, and the $20$ unbalanced pairs have $E_\infty\le23/20$. In the three finite families the shell bounds have exponents $13/10$, $3$, and $3/2$, respectively, and the universal case has exponent $2$. With the corresponding ceiling $M$, $\|P^r\|_{L^2_0\to L^2_0}\le\sqrt M$ for every $r$.


Moreover, for every singly even $b=2k\ge10$ and any single omission, the limiting density lies in the Wiener algebra $A(\mathbb Z_2)\subset C(\mathbb Z_2)$ of absolutely summable Fourier series. Its norm is $1+\sum_{s\ge1}A_s\le M_1<2$, where $A_s$ is the absolute Fourier mass of conductor $2^s$ and $A_s=O(s^{-\beta_1})$ with the exponents in Section 6. The decimal reflection classes represented by $0,1,2,3,4$ have ceilings $29/25,59/50,243/200,61/50,237/200$, respectively. The ceilings for $b=14,18,22$ are $57/50,138/125,543/500$, and for all singly even $b\ge26$ the ceiling is $59/50$. For every $N\ge1$ and residue $a\bmod2^N$,
$$0<2-M_1\le 2^N\Pr(X_N\equiv a\bmod2^N)\le M_1.$$
The same pointwise bounds hold for the continuous density. In particular, the uniform cylinder range is $[39/50,61/50]$ throughout this class and $[41/50,59/50]$ at $b\ge26$.

**Proof.** Put $F(x)=D^{-1}\sum_d e(dx)$. The Fourier product at $u/2^L$ is $\prod_j F(b^ju/2^L)$, since digits are independent and all factors with $vj\ge L$ equal one. For $b=2$ the odd-size hypothesis gives $F(2^{-s})\ne0$: divisibility of the integer digit polynomial by $\Phi_{2^s}$ would give $2\mid D$ at one. Since $1-|F(x)|=O(x^2)$ at zero, the product along $u=1$ tends to a positive number. Riemann–Lebesgue excludes absolute continuity. If the singular part has positive mass, enlarge its Haar-null carrier by all integer translates. Membership of the series in this enlarged carrier is unchanged by finitely many digits. The tail zero-one law then gives it full mass.

For $b=2k$ take signed residues $r_j=k^ju\bmod2^{L-j}$, with $u$ odd. A wrap, $r_{j+1}\ne kr_j$, requires $|r_j|/2^{L-j}\ge1/(4k)$. An unwrapped run of length $\ell$ ending at remaining exponent $s$ satisfies $k^\ell\le|r_{\rm end}|\le2^{s-1}$. Put $\rho=1/\log_2(2k)$ and $\lambda=(1-\rho)^{-1}$. Backwards from $s=1$, a wrap followed by an unwrapped run increases an upper bound $x$ on $s-1$ to at most $\lambda(x+1)$. Thus $L-1\le(\lambda^W-1)/\rho$ for $W$ wraps, which implies the bound
$$W\ge\left\lceil\frac{\ln((\rho L+1)/(\rho+1))}{\ln\lambda}\right\rceil.$$
Bézout gives $|F(x)|<1$ on $\|x\|\ge1/(4k)$. Its maximum $q$ there can be enclosed by subdivision with a bound on the derivative. The product is at most $q^W$, proving the estimate. For balanced digits the nontrivial conductor exponent $s\le vN+a-v$ has a factor at index $j=\max(0,\lceil(s-a)/v\rceil)\le N-1$ with $1\le s-vj\le a$. That factor vanishes, proving exact uniformity.

For $v=1$, Haar change of variable gives $(Pf)(z)=\frac2D\sum_{d\equiv z\bmod2}f((z-d)/(2k))$. For $X_r=\sum_{j<r}d_jb^j$, the adjoint of $P^r$ sends $g(x)$ to $\mathbb E g(X_r+b^rx)$. Let $V_L$ consist of the level-$L$ functions satisfying $h(z+2^{L-1})=-h(z)$, and let $F_r(\theta)=\mathbb E e(\theta X_r)$. The input character at $a/2^L$ has output frequencies the lifts of $k^{-r}a\bmod2^L$ to denominator $2^{L+r}$, with coefficients $\overline{F_r}$ at those frequencies. Distinct inputs have disjoint lifts. Thus the squared shell norm is $\max_{a\ {\rm odd}}\Psi_r(a/2^{L+r})$, where
$$\Psi_r(\theta)=\sum_{j<2^r}|F_r(\theta+j/2^r)|^2=2^r\sum_{x\equiv y\bmod2^r}\Pr(X_r=x)\Pr(X_r=y)e((x-y)\theta).$$
The second identity follows by summing the geometric series after expansion. The coefficients are nonnegative, with maximum $E_r$ at zero. The input $e(k^rz/2^L)$ samples $\Psi_r(2^{-L-r})\to E_r$. Shells span mean-zero $L^2$ and their outputs are orthogonal, giving the norm $\sqrt{E_r}$. The $f_r$ are martingale densities with orthogonal differences. Thus $E_r$ increases from $E_1=1+c_1^2$ and is bounded precisely when the law has an $L^2$ density. The spectral radius formula gives the lower bound one.

For the unique digit $d_*$ of its parity, $y_*=d_* /(1-b)$ has only the branch $d_*$, which returns to $y_*$. Hence $f_r(y_*)=(2/D)^r$. At least one branch is always available, yielding that lower bound everywhere. Thus $\min f_r=f_r(y_*)=(2/D)^r\to0$ for $D>2$.

Define $\mathrm{AV}_1(f)=\int|f(z+1)-f(z)|\,dz$. Suppose all even digits occur and the omitted odd digit is $2j_*+1$. The even and odd sums have the same terms indexed by $0\le j<k$, except for the missing term at $j_*$. Cancellation gives
$$(Pf)(2z)-(Pf)(2z+1)=\frac2D f(k^{-1}(z-j_*)).$$
On shifting $z$ to $z+1$ in the even sum, only the two endpoint terms survive. Using $k^{-1}(z+1-k)=k^{-1}(z+1)-1$ gives
$$(Pf)(2z+2)-(Pf)(2z)=\frac2D[f(k^{-1}(z+1))-f(k^{-1}(z+1)-1)].$$
For a probability density, the first identity gives an even-to-odd contribution of $1/D$ to the average. By the triangle inequality and the second identity, the odd-to-even contribution is at most $1/D+\mathrm{AV}_1(f)/D$. Iteration yields $2/(D-1)$. In $V_L$ take the sign of the first versus second half of $kx\bmod2^L$, with positive sign on the first half. Its variation is at most $4k/2^L$. At $2(k-1)$, the even branch inputs satisfy $kx\equiv k-1-j\bmod2^L$ for $0\le j<k$. They are all in the first half for $2^{L-1}\ge k$, so the image attains $2k/D>1$. Adding a fixed multiple of this variation to the supremum norm cannot give one-step contraction.

The image of a signed antipodal point pair, normalized by its input mass, is a translate of the difference of the law of $X_r\bmod2^{L+r}$ and its translate by $2^{L+r-1}$. The pairs form a basis of $V_L$ with disjoint supports. The triangle inequality gives the upper bound and one pair attains equality:
$$\|P^r|_{V_L}\|_{1\to1}={\rm TV}(X_r\bmod2^{L+r},X_r+2^{L+r-1}\bmod2^{L+r}).$$
For $b=6$ missing $1$ and $b=10$ missing $7$, all digit differences from $0$ to $b-1$ occur. A difference with three candidate pairs survives any single deletion, and the largest two differences use the retained endpoints and a surviving pair. If $k^r>2^{L-1}$, the base-$b$ digits of $2^{L+r-1}$ give a difference between two $X_r$ values, so the supports overlap and the norm is strictly below one. 

**Summable shell bounds.** Continue with singly even $b=2k$, $k\ge3$ odd, and use $S_m=E_m-E_{m-1}$. Set $g(y)=|F(y)|^2$ and $\widetilde\Psi_r(\alpha)=\Psi_r(\alpha/2^r)$. With $X'_r$ an independent copy, the geometric sum in the Fourier expansion above gives
$$\widetilde\Psi_r(\alpha)=\sum_{j=0}^{2^r-1}\prod_{i=0}^{r-1}g\!\left(\frac{b^i(\alpha+j)}{2^r}\right)
=\sum_{n\in\mathbb Z} c_{r,n}e(n\alpha),\qquad
c_{r,n}=2^r\Pr(X_r-X'_r=2^r n).$$
These coefficients are nonnegative and symmetric, with sum $E_r$. In particular $\widetilde\Psi_0=1$, and $0\le\widetilde\Psi_r(\alpha)\le E_r$.

For the first shell identity, write an odd residue as $u=u_1+2^{m-r}j$ with $u_1$ odd modulo $2^{m-r}$ and $0\le j<2^r$. For $i<r$, the Fourier factor at $b^iu/2^m$ equals the $i$th factor in the display with $\alpha=u_1/2^{m-r}$. For $i\ge r$ the lift $j$ adds an integer to the phase, and the remaining factors form the product for the shell at level $m-r$ and frequency $k^r u_1$. Summing gives
$$S_m=\sum_{u_1\ {\rm odd}}\widetilde\Psi_r(u_1/2^{m-r})
 \prod_{i=0}^{m-r-1}g(b^i k^r u_1/2^{m-r})
\ \le\ \max_{u_1\ {\rm odd}}\widetilde\Psi_r(u_1/2^{m-r})\,S_{m-r},$$
since multiplication by $k^r$ permutes the odd residues. Taking $r=m-1$ gives $S_m=c_1^2\widetilde\Psi_{m-1}(1/2)\le c_1^2 E_{m-1}$ because $g(1/2)=c_1^2$.

For a backward split write $j=2^t j_1+j_2$ with $0\le j_2<2^t$ in the product for $\widetilde\Psi_r$. In the first $r-t$ factors the argument has the form $b^i(j_1+(\alpha+j_2)/2^t)/2^{r-t}$, so summing over $j_1$ gives $\widetilde\Psi_{r-t}((\alpha+j_2)/2^t)$. In the last $t$ factors, the $j_1$ contribution is integral. Substituting $b^{r-t}=2^{r-t}k^{r-t}$ and bounding the prefix by $E_{r-t}$ leaves $\widetilde\Psi_t(k^{r-t}\alpha)$, because multiplication by $k^{r-t}$ permutes $j_2$ modulo $2^t$. Thus
$$\widetilde\Psi_r(\alpha)\le E_{r-t}\widetilde\Psi_t(k^{r-t}\alpha).$$
Keeping the exact prefix and setting $t=1$, so $j=2j'+s$, gives
$$\widetilde\Psi_r(\alpha)=\sum_{s=0}^1
 g\big(k^{r-1}(\alpha+s)/2\big)\widetilde\Psi_{r-1}\big((\alpha+s)/2\big).$$
Finally the sum over the translates $\theta+q/k$, $0\le q<k$, selects precisely Fourier indices divisible by $k$ and multiplies their coefficients by $k$. Write the integer difference as $b(X_{t-1}-X'_{t-1})+\delta$ with $\delta$ the low digit difference. If this equals $2^t k n$, then $\delta$ is even and divisible by $k$. Since $|\delta|<b$, it is zero. The remaining condition is $X_{t-1}-X'_{t-1}=2^{t-1}n$, and $\Pr(\delta=0)=1/D$. Thus $k c_{t,kn}=(b/D)c_{t-1,n}$ and
$$\sum_{q=0}^{k-1}\widetilde\Psi_t(\theta+q/k)=\frac bD\widetilde\Psi_{t-1}(k\theta).$$

Let $M_2(t)=E_t^{-1}\sum_n c_{t,n}(n/k^t)^2$. Let $V_0,V_1$ be the second moments of the digit difference $\delta$ conditional on even and odd parity, respectively. Here both parities occur among the digits. To compute $M_2(t)$ append the highest digit difference instead: $X_t-X'_t=X_{t-1}-X'_{t-1}+b^{t-1}\delta$. Divisibility by $2^t$ first requires $X_{t-1}-X'_{t-1}=2^{t-1}n$. It then requires $n$ and $\delta$ to have the same parity, because $k^{t-1}$ is odd. The new normalized displacement is $(n/k^{t-1}+\delta)/b$. The parity probabilities of $\delta$ are $(1\pm c_1^2)/2$. If $E_{t-1}^{\rm even}$ and $E_{t-1}^{\rm odd}$ are the sums of coefficients over the corresponding indices, this gives
$$E_t=(1+c_1^2) E_{t-1}^{\rm even}+(1-c_1^2) E_{t-1}^{\rm odd}.$$
The conditional law of $\delta$ in either parity is invariant under $\delta\mapsto-\delta$, so expansion of the square has zero cross-term. The contribution of the old displacement is at most $(1+c_1^2)E_{t-1}M_2(t-1)/b^2$ and the new contribution is at most $\max(V_0,V_1)E_t/b^2$. With $E_{t-1}\le E_t$ and $M_2(0)=0$, summing the geometric recursion proves
$$M_2(t)\le\frac{1+c_1^2}{b^2}M_2(t-1)+\frac{\max(V_0,V_1)}{b^2},
\qquad M_2(t)\le M_2^*=\frac{\max(V_0,V_1)}{b^2-1-c_1^2}.$$

Fix an induction cap $M$ and assume $E_j\le M$ for $j<m$. Put $r=\max(2,\lceil m\log_b 2\rceil)<m$ and $\alpha=u_1/2^{m-r}$ with $u_1$ odd. Then $k^r\|\alpha\|\ge1$ by $b^r\ge2^m$. Write $k^{r-1}\alpha=A+e$ with $A$ nearest integer. Choose $d_0>0$ with $u_{\max}=kd_0<1$. If $|e|\ge d_0$, the backward bound with $t=1$ gives $\widetilde\Psi_r(\alpha)\le M\rho_A$, where
$$\rho_A=\sup_{d_0\le y\le1/2}\widetilde\Psi_1(y).$$
If $|e|<d_0$, divisibility $k^{r-1}\mid A$ would imply $k^r\|\alpha\|\le k|e|<u_{\max}<1$. This exclusion uses $r\ge2$. Take $v=\max\{j\le r-2:k^j\mid A\}$, $t=v+2$, $\beta=k^{r-t}\alpha$, $a=A\bmod2$ in $\{0,1\}$, and $z=(\beta+a)/2$. Then $B=(A+a k^{t-1})/2$ is integral. Multiplication by $2$ is invertible modulo $k^{t-1}$ and $2B\equiv A\bmod k^{t-1}$. Consequently $k^{t-2}\mid B$ and $k^{t-1}\nmid B$, including composite odd $k$. Now
$$z=\frac{B}{k^{t-1}}+\frac{e}{2k^{t-1}},\qquad k^{t-1}z=B+\frac e2.$$
The grid point $B/k^{t-1}$ is a nonzero translate modulo one by a multiple of $1/k$. Hence the $k$-point trace containing $\widetilde\Psi_{t-1}(z)$ also contains its distinct translate at $e/(2k^{t-1})$. Write $x=|e|/2$. By coefficient symmetry and $\cos u\ge1-u^2/2$, the latter term is at least $E_{t-1}(1-2\pi^2M_2^*x^2)$. The trace is $(b/D)\widetilde\Psi_{t-2}(kz)\le(b/D)E_{t-2}$. Positivity then yields
$$\widetilde\Psi_{t-1}(z)\le M\big(b/D-1+2\pi^2 M_2^* x^2\big).$$
The other backward child has phase at distance $1/2$ from this one modulo one because $k$ is odd. Its prefix is at most $E_{t-1}\le M$, and we use the larger bound $(b/D)M$. The suffix inequality and backward identity therefore give $\widetilde\Psi_r(\alpha)\le M^2\rho_B$, with
$$\rho_B=\sup_{0\le x\le u_{\max}/b}
 \big[(b/D-1+2\pi^2M_2^*x^2)g(x)+(b/D)g(x+1/2)\big].$$
In either case set $\rho=\max(M\rho_A,M^2\rho_B)$, using any upper enclosures for the two suprema.

Suppose $m>m_0$, $m-r\ge m_1\ge1$, and $m-r\ge\sigma m$. If $\rho<\sigma^{\beta'}$ and $S_j\le C_0j^{-\beta'}$ for $m_1\le j\le m_0$, the shell factorization proves $S_m\le \rho C_0(m-r)^{-\beta'}\le C_0m^{-\beta'}$ by induction. For $\beta'>1$, the cumulative tail is at most $C_0m_0^{1-\beta'}/(\beta'-1)$ by the integral test. Thus $E_{m_0}$ plus this tail below $M$ closes both inductive claims.

**Finite families.** Use $(b,D,m_0,M,\beta',u_{\max})=(6,5,14,53/50,13/10,7/10)$, $(10,9,10,203/200,3,4/5)$ and $(10,8,12,23/20,3/2,7/10)$. Take $d_0=u_{\max}/k$, $\sigma=\min(1-2/(m_0+1),1-\log_b2-1/m_0)$ and $m_1=\lfloor m_0(1-\log_b2)\rfloor-1$. The map $m\mapsto m-r$ is nondecreasing because $0<\log_b2<1$. At $m_0+1$ the integer ceiling calculation gives $m-r\ge m_1$, and for all later times the two branches of $r$ give $m-r\ge\sigma m$. The base energies use integer counts $a_0(0)=1$ and, for every residue $z\bmod2^j$ and digit $d$, add $a_j(z)$ to $a_{j+1}((bz+d)\bmod2^{j+1})$. Then $E_j=2^jD^{-2j}\sum_z a_j(z)^2$. For each alphabet take $C_0$ to be the upward rational bound for $\max_{m_1\le j\le m_0} j^{\beta'}S_j$.

To enclose the two suprema, partition each interval into $96$ equal closed cells. If $g(y)=\sum_\delta w_\delta e(\delta y)/D^2$, with $w_\delta$ the ordered digit difference counts, then its Lipschitz constant is bounded by $2\pi D^{-2}\sum_\delta|\delta|w_\delta$. Use the analogous coefficient bound for $\widetilde\Psi_1$. Each cell upper endpoint for the function value is obtained from its midpoint evaluation plus this constant times half the cell width. For $\rho_B$ use the upper enclosures on both $g$ factors and the quadratic coefficient at the right endpoint. Midpoint values are enclosed by the alternating sine and cosine series after reduction by quarter turns, with $\pi$ enclosed by the alternating arctangent series in Machin's identity. Integer powers comparing $\rho$ and $\sigma^{\beta'}$ after clearing the exponent denominator certify the strict contraction. The supplement records the maxima of these bounds, and checks $E_{m_0}+C_0m_0^{1-\beta'}/(\beta'-1)<M$ for every unbalanced alphabet. For balanced decimal pairs each residue has exact Haar mass by Theorem 1, giving $E_j=1$ for all $j$.

**All singly even bases at least fourteen.** Put $M=11/10$, $m_0=5$, $\beta'=2$, $d_0=2/(b+2)$ and $u_{\max}=k/(k+1)$. Reflection interchanges the parity classes without changing squared differences. Each full parity progression has variance $(k^2-1)/3$ and its mean differs from that of the other progression by one. For the shortened progression, its variance is at most its second moment about the full mean. Deleting one term bounds that moment by $k/(k-1)$ times the full variance, or $k(k+1)/3$. The mean square of a difference of two independent samples from the same progression is twice its variance, hence $V_0\le2k(k+1)/3$. For opposite parities the full difference moment is $2(k^2-1)/3+1$. Deleting one point in exactly one progression increases this bound by at most the factor $k/(k-1)$, giving $V_1\le 2k(k+1)/3+k/(k-1)$. Scaling numerator and denominator in $M_2^*$ by $k^2$ and using $k\ge7$ now gives
$$M_2^*\le\frac{(2/3)(8/7)+7/(6\cdot49)}{4-2/49}=\frac{77}{388}<\frac59.$$

For a single omission, the geometric sum on the complete alphabet has magnitude at most $|\sin(\pi y)|^{-1}$, and deleting a unit term gives $|F(y)|\le (|\sin(\pi y)|^{-1}+1)/(b-1)$. For $y\in[d_0,1/2]$, the two arguments in $\widetilde\Psi_1(y)$ lie at sine magnitudes at least $\sin(\pi/(b+2))$ and $1/\sqrt2$. With rational bounds $\pi_{\rm lo}\le\pi\le\pi_{\rm hi}$, set $s_b=\pi_{\rm lo}(b+2)^{-1}(1-\pi_{\rm hi}^2/(6(b+2)^2))$ and $c_b=1-\pi_{\rm hi}^2/(2b^2)$. Taylor bounds give $\sin(\pi/(b+2))\ge s_b$ and $\cos(\pi/b)\ge c_b$. With any certified upper bound $Q\ge\sqrt2$ the envelopes are
$$\rho_A(b)\le\frac{(1/s_b+1)^2+(Q+1)^2}{(b-1)^2},
\qquad
\rho_B(b)\le\frac1{b-1}+\frac{2\pi_{\rm hi}^2(5/9)}{b^2}
+\frac b{b-1}\frac{(1/c_b+1)^2}{(b-1)^2}.$$
The first envelope decreases strictly since $1/((b-1)s_b)$ is the product of the decreasing positive factors $(b+2)/(b-1)$ and $1/(\pi_{\rm lo}(1-\pi_{\rm hi}^2/(6(b+2)^2)))$. Every term in the second decreases strictly since $c_b$ increases and $b/(b-1)$ decreases. For $m\ge6$, if $r=2$ then $(m-r)/m\ge2/3$. If $r=\lceil m\log_b2\rceil$, then $(m-r)/m\ge1-\log_b2-1/5$. The resulting $\sigma(b)=\min(2/3,1-\log_b2-1/5)$ is nondecreasing. Rational evaluation at $b=14$ gives $\max(M\rho_A(14),M^2\rho_B(14))<283/1000<288/1000<\sigma(14)^2$, using the displayed envelopes. This also proves $r<m$ throughout. Finally $S_j\le M/(b-1)^2$ inductively for $j\le5$ because $1+5M/(b-1)^2<M$. Taking $m_1=1$ and $C_0=25M/(b-1)^2$ gives $E_5+C_0/5\le1+10M/(b-1)^2\le180/169<M$. This closes the universal induction. The energy criterion already proved above now yields the asserted densities and uniform transfer bounds.


**Wiener-algebra continuity.** Write $G(y)=|F(y)|$. For $r\ge0$ set
$$\widetilde\Phi_r^{(1)}(\alpha)=\sum_{j=0}^{2^r-1}\prod_{i=0}^{r-1}G(b^i(\alpha+j)/2^r),\qquad
W_r^*=\sup_{\alpha\in\mathbb R/\mathbb Z}\widetilde\Phi_r^{(1)}(\alpha).$$
The empty product gives $W_0^*=1$. Define the shifted shell and its three upper envelopes by
$$\mathcal A_s(\gamma)=\sum_{u\ {\rm odd}\bmod 2^s}\prod_{i=0}^{s-1}G(b^i(\gamma+u)/2^s),\qquad
\mathcal A_s^{(\varepsilon)}=\sup_{|\gamma|<\varepsilon k^{-s}}\mathcal A_s(\gamma),
\quad \varepsilon\in\{1/b^2,1/b,1\}.$$
The unshifted Fourier shell mass is $A_s=\mathcal A_s(0)$.

For $m\ge2$ and $|\alpha|<k^{-m}$, split the lift indices into $j=0$ and $j=2^{m-s}u$ with odd $u$ modulo $2^s$. The first term is at most one. In the latter terms the factors through $i=s-1$ are those of $\mathcal A_s(\gamma_s)$, where $\gamma_s=\alpha/2^{m-s}$ and $|\gamma_s|<b^{-(m-s)}k^{-s}$. All remaining factors have magnitude at most one. This gives
$$\widetilde\Phi_m^{(1)}(\alpha)\le
1+\sum_{s=1}^{m-2}\mathcal A_s^{(1/b^2)}
+\mathcal A_{m-1}^{(1/b)}+\mathcal A_m^{(1)}.$$
At $m=2$ the sum is empty. At $\alpha=0$, all the discarded factors and the term with $j=0$ are one, giving the exact identity $\widetilde\Phi_m^{(1)}(0)=1+\sum_{s=1}^m A_s$.

For the shell recursion, take $2\le r<s$ with $b^r(1-k^{-s})\ge2^s$ and split $u=u_1+2^{s-r}j$. The prefix through $i=r-1$, summed over $j$, becomes $\widetilde\Phi_r^{(1)}((\gamma+u_1)/2^{s-r})$. In the remaining factors the $j$-dependence is integral and the new frequency is $k^r u_1$ modulo $2^{s-r}$. This permutes the odd residues, with new shift $k^r\gamma$ of magnitude below $\varepsilon k^{-(s-r)}$. Also
$$k^r\left\|(\gamma+u_1)/2^{s-r}\right\|
\ge k^r(1-|\gamma|)/2^{s-r}\ge1.$$
Consequently
$$\mathcal A_s^{(\varepsilon)}
\le \sup_{k^r\|\alpha\|\ge1}\widetilde\Phi_r^{(1)}(\alpha)\,
       \mathcal A_{s-r}^{(\varepsilon)}.$$

We next bound this supremum for $r\ge2$ assuming $W_j^*\le M_1$ for $j<r$ and $\mathcal A_j^{(1)}\le A_{\rm cap}$ for $2\le j<r$. The backward split $j=2^t j_1+j_2$ used for the squared shell applies to the unsquared factors by the same integral phase calculation. In particular $\widetilde\Phi_r^{(1)}(\alpha)\le W_{r-t}^*\widetilde\Phi_t^{(1)}(k^{r-t}\alpha)$ for $1\le t\le r$. At $t=1$, keeping the exact prefix yields
$$\widetilde\Phi_r^{(1)}(\alpha)
=\sum_{a=0}^1G(k^{r-1}(\alpha+a)/2)
       \widetilde\Phi_{r-1}^{(1)}((\alpha+a)/2).$$
Define $C_{\rm pair}=\sup_y(G(y)+G(y+1/2))=W_1^*$. Write $k^{r-1}\alpha=A+e$ with $A$ nearest integer. Fix $0<d_0\le1/(k+1)$. The strict Case B condition $|e|<d_0$ also applies at the endpoint choice. In Case A, $|e|\ge d_0$, the split bounds the expression by $M_1\rho_{A,1}$, where $\rho_{A,1}=\sup_{d_0/2\le y\le1/4}(G(y)+G(y+1/2))$. This uses evenness and half-periodicity of the pair sum.

In Case B, $|e|<d_0$, the inequality $k^r\|\alpha\|\ge1$ excludes $k^{r-1}\mid A$, since that divisibility would give $k^r\|\alpha\|\le k|e|<1$. Let $v=\max\{j\le r-2:k^j\mid A\}$, $t=v+2$, $\beta=k^{r-t}\alpha$, $a=A\bmod2$, and $x=|e|/2$. As in the squared-shell proof, $(A+a k^{t-1})/2$ is divisible by $k^{t-2}$ but not by $k^{t-1}$. Thus the two children modulo one are
$$z=(\beta+a)/2=B_0/k+\theta_0,\qquad
z'=z+1/2,\qquad
k\nmid B_0,\qquad \theta_0=e/(2k^{t-1}).$$
Their weights in the backward split are $G(e/2)$ and $G(1/2+e/2)$, respectively. The initial suffix bound costs at most $M_1$, including when $t=r$ since $W_0^*=1$.

For the first child put $n_*=2^{t-2}$ and write $B_0+kj=j'+n_* l$ with $0\le j'<n_*$. Because $k$ is odd, each $j'$ occurs twice as $j$ runs modulo $2n_*$. Increasing $j$ by $n_*$ increases $l$ by $k$. Write $m_1(j')=l\bmod k$. The first arguments $(z+j)/(2n_*)$ in the pair, modulo one, are
$$\xi_{j'}=\frac{m_1(j')}{b}+\frac{j'+k\theta_0}{b n_*},\qquad \xi_{j'}+1/2.$$
Multiplying either argument by $b$ gives $(j'+k\theta_0)/n_*$ modulo one. Hence exactly
$$\widetilde\Phi_{t-1}^{(1)}(z)=
\sum_{j'=0}^{n_*-1}\big(G(\xi_{j'})+G(\xi_{j'}+1/2)\big)P_{j'},\qquad
P_{j'}=\prod_{i=0}^{t-3}G\big(b^i(j'+k\theta_0)/n_*\big).$$
For $j'=0$, $m_1(0)n_*\equiv B_0\bmod k$, so $m_1(0)\ne0$ and the pair lies at a nonzero $b$-grid pair shifted by at most $x/b^{t-1}$. Call an upper bound on this pair $J_2(x)$ when $t=2$ and $J_3(x)$ when $t\ge3$, using offset radii $x/b$ and $x/b^2$, respectively. At $t=2$ the empty-product term is the sole summand.

For $t\ge3$, $\sum_{j'}P_{j'}=\widetilde\Phi_{t-2}^{(1)}(k\theta_0)\le M_1$. To bound $P_0$, let $Y,Y'$ be independent uniform digits. The inequality $\cos u\ge1-u^2/2$ gives $G(y)^2=\mathbb E\cos(2\pi y(Y-Y'))\ge1-4\pi^2\operatorname{Var}(Y)y^2$. Here $b^i k\theta_0/n_*=(e/2)b^{i-(t-2)}$, so the sum of squared arguments is at most $x^2/(b^2-1)$. The inequality $\prod_i(1-c_i)\ge1-\sum_i c_i$ for $0\le c_i\le1$ follows by multiplying successively. It yields
$$P_0\ge L(x):=\sqrt{1-\frac{4\pi^2\operatorname{Var}(Y)}{b^2-1}x^2}.$$
The radicands used in the bounds below are positive. The unrefined first-child upper bound is $J_3(x)+C_{\rm pair}(M_1-L(x))$, using $P_0\le1$. For the refinement in the finite bases, isolate $j'=n_*/2$. Its factors for $i\ge1$ agree with those of $P_0$ because $b$ is even. Since the first factor of $P_0$ is at most one,
$$P_{n_*/2}\ge G(1/2+k\theta_0/n_*)P_0.$$
Its pair phase is $(2m_1(n_*/2)+1)/(2b)+k\theta_0/(b n_*)$. Thus if $J_{\rm half}(x)$ bounds those pairs and $L_{\rm half}(x)$ bounds $G(1/2+y)$ below for $|y|\le x/b$, the refined upper bound is
$$J_3(x)+C_{\rm pair}(M_1-L(x))
   -\max(0,C_{\rm pair}-J_{\rm half}(x))L_{\rm half}(x)L(x).$$
Here the bound $C_{\rm pair}$ always applies, so the subtraction is used only when the isolated bound is better.

For the second child, multiplying $(z'+j)/(2n_*)$ by $b$ gives $(2B_0+k+2kj+2k\theta_0)/(2n_*)$. The odd integer $2B_0+k$ and oddness of $k$ imply that $u=(2B_0+k+2kj)\bmod2n_*$ runs twice through all odd residues. The paired first arguments differ by $1/2$, so their first-factor sum is at most $C_{\rm pair}$. Their remaining factors match the first $t-2$ factors of the shell $\mathcal A_{t-1}(2k\theta_0)$. The missing last factor has argument $k^{t-2}(u+2k\theta_0)/2\equiv1/2+e/2\bmod1$. This proves
$$G(1/2+e/2)\widetilde\Phi_{t-1}^{(1)}(z')
\le C_{\rm pair}\mathcal A_{t-1}(2k\theta_0).$$
For $t=2$, this is $C_{\rm pair}G(1/2+e/2)$. For $t\ge3$, $|2k\theta_0|=|e|/k^{t-2}<k^{-(t-1)}$ and the bound is $C_{\rm pair}A_{\rm cap}$. Thus the Case B contraction is bounded at $t=2$ by $M_1(G(x)J_2(x)+C_{\rm pair}G(1/2+x))$ and at $t\ge3$ by $M_1(G(x)\psi_B(x)+C_{\rm pair}A_{\rm cap})$, with $\psi_B$ the first-child bound just proved. All indices used on the right are strictly below $r$.

For simultaneous induction write $\rho$ for the maximum of the three upper bounds in Cases A, B with $t=2$, and B with $t\ge3$, taken over the respective parameter intervals. Choose a seed cutoff $s_{\rm dp}$ and a positive slack $\delta_0$. Define
$$r(s)=\max(2,\lceil s\log_b2+\delta_0\rceil),\qquad s>s_{\rm dp}.$$
Up to $m_0+1$ the verifier checks $2\le r(s)<s$ and $b^{r(s)}(1-k^{-s})\ge2^s$ by comparing integer powers. If $\delta_0=p/q_0$ in lowest terms, then for later $s$, $k^s\ge2q_0$ and Bernoulli's inequality gives
$b^p(1-k^{-s})^{q_0}\ge b^p(1-q_0 k^{-s})\ge1$. This proves the restart inequality at all larger indices. The ceiling changes by at most one as $s$ increases by one, so $s-r(s)$ is nondecreasing. For $s>m_0$, $s-r(s)\ge \sigma s$ with
$$\sigma=\min\big(1-2/(m_0+1),\,1-\log_b2-(1+\delta_0)/m_0\big).$$
Use an outward rational lower bound on $\sigma$ in all comparisons.

Take upper seeds $U_s^{(\varepsilon)}$ for $\mathcal A_s^{(\varepsilon)}$ through $s_{\rm dp}$. For $s_{\rm dp}<s\le m_0$ take $U_s^{(\varepsilon)}$ to be $\rho U_{s-r(s)}^{(\varepsilon)}$ rounded upwards. Let $s_* = m_0+1-r(m_0+1)$. For each $\varepsilon$, take $C_\varepsilon$ to be the upward bound for $\max_{s_*\le s\le m_0}s^{\beta_1}U_s^{(\varepsilon)}$. At $s>m_0$ use $U_s^{(\varepsilon)}=C_\varepsilon s^{-\beta_1}$, with no rounding in this formula. If $\rho<\sigma^{\beta_1}$, then $\rho C_\varepsilon(s-r(s))^{-\beta_1}\le C_\varepsilon s^{-\beta_1}$, which proves the successor bound even if the predecessor is in the base table. This last step uses $s-r(s)\ge s_*$.

The closure checks are $C_{\rm pair}\le M_1$, $\rho<\sigma^{\beta_1}<1$, and $U_s^{(1)}\le A_{\rm cap}$ for $s\ge2$. They also require the following three numbers to be below $M_1$:
$$
\begin{aligned}
\mathrm{finite}&=\max_{2\le m\le m_0}\left(1+\sum_{s=1}^{m-2}U_s^{(1/b^2)}
                        +U_{m-1}^{(1/b)}+U_m^{(1)}\right),\\
\mathrm{boundary}&=1+\sum_{s=1}^{m_0-1}U_s^{(1/b^2)}
                     +U_{m_0}^{(1/b)}+C_1(m_0+1)^{-\beta_1},\\
\mathrm{tail}&=1+\sum_{s=1}^{m_0}U_s^{(1/b^2)}
 +\frac{C_{1/b^2}m_0^{1-\beta_1}}{\beta_1-1}
 +(C_{1/b}+C_1)(m_0+1)^{-\beta_1}.
\end{aligned}
$$
The last bound is valid for $m\ge m_0+2$, by the integral test on the small-shift sum. The bound on the cap in the tail follows by checking the first tail value of $U^{(1)}$, since the tail decreases.

These tests close the induction in order. At $m=1$, $W_1^*=C_{\rm pair}$. At $m\ge2$, the seeds or the shell recursion first bound $\mathcal A_m^{(\varepsilon)}$. The latter recursion uses a contraction at $r(m)<m$ and a predecessor at $m-r(m)<m$. The resulting $\mathcal A_m^{(1)}\le A_{\rm cap}$ establishes the shell part. The near-origin decomposition then uses the verified shell estimates through $m$, including this newly established shell part, and the contraction outside $\|\alpha\|<k^{-m}$ uses only indices smaller than $m$. Thus $W_m^*\le M_1$ without assuming either part of the induction at level $m$ in its own proof.

For the decimal reflection classes $0,1,2,3,4$, take $s_{\rm dp}=10$, $d_0=33/200$, $\delta_0=10^{-6}$ and respectively $(\beta_1,m_0)=(3/2,160),(3/2,180),(13/10,260),(12/11,260),(11/10,180)$. For $b=14,18,22$, use $s_{\rm dp}=7$, $d_0=99/(50(b+2))$, the same slack, $\beta_1=3/2$ and $m_0=40$. In either case $0<d_0<1/(k+1)$, and reflection $d\mapsto b-1-d$ preserves $G$. The compact certificate gives the resulting closure bounds. The finite enclosures are obtained as follows. For omitted digit $o$, the centered full digit sum is the real kernel
$$D_b(y)=2\sum_{j=1,3,\ldots,b-1}\cos(\pi j y)=\sin(\pi b y)/\sin(\pi y).$$
The removed phase gives
$$G(y)^2=\big(D_b(y)^2-2D_b(y)\cos(\pi(b-1-2o)y)+1\big)/(b-1)^2.$$
On a closed cell, enclose the kernel by the quotient if its sine denominator is bounded away from zero, or by its cosine sum otherwise. For the upper bound of the quadratic expression use the endpoints of the kernel range and the appropriate endpoint of the cosine range. For the lower bound, at either cosine endpoint the minimizing kernel value is that cosine value clipped to the kernel range. Square-root bounds then enclose $G$. The trig ranges use monotonicity between successive extrema, with endpoint values enclosed by the Taylor series and rational bounds for $\pi$. The quotient, quadratic, and square root are all rounded outward. Pair intervals bound $C_{\rm pair}$ on $[0,1/4]$ and $\rho_{A,1}$ on $[d_0/2,1/4]$. On each closed cell $[\ell,h]\subset[0,d_0/2]$, use the pair interval enclosures at the nonzero grids shifted by at most $h/b$ or $h/b^2$ for $J_2,J_3$, and at the half grids shifted by at most $h/b$ for $J_{\rm half}$. Lower bounds on $G(1/2+y)$ for $|y|\le h/b$ give $L_{\rm half}$, and $L(h)$ with $\pi$ rounded upwards bounds $P_0$ below on the cell. Substituting these enclosures in the two Case B expressions bounds them on the whole interval. Because $G$ is even and negation permutes the odd residues, $\mathcal A_s(\gamma)=\mathcal A_s(-\gamma)$. To enclose the seeds, partition the nonnegative half of each shifted shell interval into closed cells, multiply the outward factor bounds for every odd residue, and add. The computation reuses a suffix product when $u$ maps to $ku\bmod 2^{s-1}$, the same product given by the shell definition. Maxima over all cells bound the suprema. The seed maximum over $2\le s\le s_{\rm dp}$ at $\varepsilon=1$ fixes $A_{\rm cap}$ before the closure checks.

For all singly even $b\ge26$, use $d_0=2/(b+2)$, $s_{\rm dp}=5$, $\delta_0=10^{-5}$, $M_1=59/50$, $\beta_1=3/2$ and $m_0=40$. Here are the analytic bounds used for that entire range. Put $q=1/(b-1)$, $x_b=1/(b+2)$, and take fixed rational $\pi_{\rm lo}\le\pi\le\pi_{\rm hi}$ and $Q\ge\sqrt2$. Let
$$s(y)=\pi_{\rm lo}y(1-\pi_{\rm hi}^2y^2/6),\qquad
c(y)=(1-\pi_{\rm hi}^2y^2/2)^{-1}.$$
They bound $\sin(\pi y)$ below and $\sec(\pi y)$ above, respectively, on the positive arguments used here. The digit kernel gives $G(y)\le q(1+|\sin(\pi b y)/\sin(\pi y)|)$. In a pair at least one sine denominator is at least $1/\sqrt2$, by $\|y\|+\|y+1/2\|=1/2$. Hence $C_{\rm pair}\le C_b:=1+q(1+Q)$. In Case A, take $y\in[x_b,1/4]$. For $y\le5/(4b)$ one has $3/4\le by\le5/4$ and the numerator is at most $1/\sqrt2$. Otherwise the denominator is at least $s(5/(4b))$. These bounds give
$$\rho_{A,1}\le q(1+Q)+q+\max\{q Q/(2s(x_b)),\,q/s(5/(4b))\}.$$
For the nonzero grid pair in the first child, both distances from the integers are at least $1/b-x_b/b\ge x_b$ and one is at least $1/4$. The numerator is at most $\pi_{\rm hi}x_b$, giving
$$J_2(x),J_3(x)\le J_b=q[2+\pi_{\rm hi}x_b(1/s(x_b)+Q)].$$
The digit variance is at most $b(b^2-1)/(12(b-1))$: compute the centered square sum about the full alphabet mean and drop a nonnegative summand. Hence $L(x)\ge P_b=1-\pi_{\rm hi}^2 b x_b^2/(3(b-1))>0$, using $\sqrt{1-u}\ge1-u$ on $[0,1]$. The far weight satisfies $G(1/2+x)\le R_b=q(1+\pi_{\rm hi} b x_b c(x_b))$. Using $G(x)\le1$ gives the two Case B enclosures $M_1(J_b+C_b R_b)$ and $M_1(J_b+C_b(M_1-P_b)+C_b A_{\rm cap})$.

At depth one, the sole perturbed odd phase is $1/2+\gamma/2$, with shift at most $\varepsilon/b$, so
$$\mathcal A_1^{(\varepsilon)}
\le c_{s1}=q[1+\min(1,\pi_{\rm hi}\varepsilon)c(\varepsilon/b)].$$
For $s\ge2$, multiplication by $b$ maps the odd residues at depth $s$ two-to-one to the odds at depth $s-1$, and the new shift is $k\gamma$. The first factors of each pair differ by a half-period, hence $\mathcal A_s^{(\varepsilon)}\le C_{\rm pair}\mathcal A_{s-1}^{(\varepsilon)}$. At depth two, the shifted odd quarters have distance at least $1/4-1/b^2$ from the integers, so each first factor is bounded above by $s_{2,\mathrm{fac}}=q[1+1/s(1/4-1/b^2)]$. Thus $2 c_{s1} s_{2,\mathrm{fac}} C_b^3$ is a common seed bound for depths two through five, and the $\varepsilon=1$ bound fixes $A_{\rm cap}$.

All these upper envelopes decrease with $b$ at the prescribed parameters, and $P_b$ increases. In the Case A reciprocal-sine terms, the factors $(b+2)/(b-1)$ or $b/(b-1)$ and the reciprocal of the Taylor correction decrease. The factor $x_b/s(x_b)$ in $J_b$ decreases because it is the reciprocal of $\pi_{\rm lo}(1-\pi_{\rm hi}^2 x_b^2/6)$. In $R_b$, both $b/((b-1)(b+2))$ and $c(x_b)$ decrease. The seed factors decrease since $s(y)$ increases for $0\le y\le 1/4$ and $\varepsilon$ is $1$, $1/b$ or $1/b^2$. These observations give strict decrease of the upper bounds for $\rho$ and the seeds. Also $r(s)$ is nonincreasing in $b$ while $\sigma$ is nondecreasing. For this comparison take the unrounded stepped table, which the upward-rounded certificate dominates. At $b=26$ it is nonincreasing from depth two. The seeds at two through five coincide, the predecessor at six is at least two, and each later predecessor is nondecreasing and smaller than the current index. Multiplication by $\rho<1$ preserves this ordering. Hence at larger $b$ each stepped entry is dominated by that at $b=26$, since the predecessor is at least as large and the multiplier is at most as large. The tail constants are dominated as well, because $s_*$ increases and the maximum then ranges over a smaller index set. The boundary, finite, and tail bounds at $26$ therefore cover every larger singly even base. In each base the stepped entries at $\varepsilon=1$ are at most their own seed $A_{\rm cap}$, by induction using $\rho<1$ and predecessors of depth at least two. The unrounded tail constant $C_1$ is at most $A_{\rm cap}m_0^{\beta_1}$, which also bounds the tail entries by $A_{\rm cap}$. The restart condition for every such base already follows at all $s\ge6$ from $k^s\ge13^6>2\cdot10^5$ and the Bernoulli estimate. Furthermore $r_b(s)\le r_{26}(s)<s$ for the stepped part, and $\sigma>0$ gives this inequality in the tail. The rational checks evaluate the closure at $26$ and record the same comparisons at larger test bases.

Finally, $W_m^*\le M_1$ and the identity at zero imply $1+\sum_s A_s\le M_1$. The small-shift shell estimate also gives $A_s=O(s^{-\beta_1})$. Since later digits vanish in each finite quotient, the unshifted shell coefficients are exactly the Fourier coefficients of the limiting law. The series converges absolutely and uniformly since each character has supremum norm one. Integrating termwise on a cylinder selects the same coefficients as finite Fourier inversion of the digit law. Thus the continuous limit is its density, with Wiener norm $1+\sum_s A_s$. For both this limit and every partial sum through conductor $2^N$, the deviation from the constant coefficient one is bounded in supremum norm by $M_1-1$. The partial sum is the normalized cylinder mass by finite inversion, which proves the two-sided bounds and completes Theorem 1.

## 3. Even-base power laws

### Theorem 2

In every even base $b\ge4$, an exact-length single-omission ensemble has $T^{vN}(n)\le n^{1-\beta}$ and $T_5^{vN}(n)\ge n^{1+\beta'}$ for positive effective shifts and relative exceptions $O(X^{-\eta})$ for effective $\eta>0$ in each direction. The same conclusions hold for all $45$ decimal double omissions. The uniform descent shift at $b=4$ is at least $0.029855$, and the Bellman expansion shift is at least $0.0194835$. The double-omission expansion shift is at least $0.0310280$. Decimal single omissions satisfy $T^N(n)\le n^{0.953340}$, improved to $n^{0.942804}$ when omitting one of $0,1,8,9$.

For the singly even alphabets in Theorem 1, every fixed odd multiplier $m\ge3$ has the fair-parity orbit exponent $1+\log_2(m/4)/(2\log_2 b)$ at time $N$, with an explicit exponential exception bound for each fixed tolerance. Every fixed parity word has its fair-bit empirical frequency with an explicit exponential exception bound. The digit density satisfies $\|T_{m,*}^t f_{b,\mathcal D}-1\|_2\to0$. At any $t_0=t_0(N)$ with $t_0\to\infty$ and $N-t_0\to\infty$, the iterate residue modulo $2^{N-t_0}$ approaches Haar in total variation, also on the exact-length ensemble. For $m=3$ there is convergence to the Syracuse residue law at depths up to a fixed positive fraction of $N-t_0$. For singly even single omissions from base ten, the two-sided cylinder bound also gives the full Haar large-deviation rate for parity counts and the sharper word-frequency exception estimate below.

**Affine and probability calculation.** For parity bits $\epsilon_i$ and $K=\sum_{i<t}\epsilon_i$ the recursion $2T_m(x)=m^{\epsilon}x+\epsilon$ gives by substitution
$$2^tT_m^t(n)=m^Kn+\sum_{i=0}^{t-1}\epsilon_i2^i m^{\sum_{i<j<t}\epsilon_j}.$$
At $t=0$ the sum is empty. Multiplication by the next $m^\epsilon$ and addition of $2^t\epsilon$ give the formula at $t+1$. Thus $m^Kn/2^t\le T_m^t(n)\le m^K(n+2^t)/2^t$. Inputs differing by $2^t h$ have the same first $t$ bits, and their iterates differ by $m^K h$. Indeed each step preserves parity until the power of two in the difference is exhausted. Consequently among the two lifts of a residue modulo $2^t$ the next bit is opposite, proving the parity-word bijection inductively.

Suppose a block length $R$ yields a product-law tail $C\rho^q$ at $q=\lfloor N/R\rfloor$, $\rho<1$, for odd fraction above $\theta$ (descent) or below $\theta$ (expansion). The incomplete block costs a factor at most $m^{v(R-1)}$ in the multiplicative bound, since its length is less than $vR$. As $2^{vN}\le b^N\le bn$, the affine upper bound costs at most $1+b$ for exact-length inputs. With $\alpha=v|\log_2 m\cdot\theta-1|/\log_2 b$ this gives the eventual orbit inequality for any shift $\beta<\alpha$. More precisely the displayed factors are absorbed if $\log_2 n\ge \log_2((1+b)m^{v(R-1)})/(\alpha-\beta)$. Conditioning on a nonzero top digit multiplies the bad-event probability by at most two. For $\rho'=(1+\rho)/2$, Bernoulli's inequality gives $(\rho'/\rho)^q\ge1+q(\rho'/\rho-1)\ge2C$ once $q\ge(2C-1)/(\rho'/\rho-1)$. Thus the exceptional probability is at most $(\rho')^q$ at large lengths.

**Conditional parity counts.** Revealing blocks from low to high leaves a true state $c_j+u_j U_j$ at time $vRj$, where $U_j$ is the unrevealed digit tail and $u_j$ is odd. If the next block has value $d$, the next $vR$ bits are those of $c_j+u_j d$. The affine identity gives the next state $T_m^{vR}(c_j+u_jd)+u_j k^R m^{B_{vR}^{(m)}(c_j+u_jd)}U_{j+1}$. This starts at $(c_0,u_0)=(0,1)$ and proves the invariant for all blocks. With full digits and $R=1$, uniformity modulo $2^v$ and the parity bijection give mean $v/2$. Removing one digit changes the mean to $(bv/2-B_v^{(m)}(c+u d_*))/(b-1)$. Thus the mean fraction is at most $3/5$ for $b\ge6$ and at least $4/9$ for $b\ge10$. Removing two digits at $b=10$ gives an upper bound $5/8$.

For a block count $J\in[0,v]$ and $x=(1+1/(1000v))^v$, convexity in $J/v$ gives the chord bounds $1+p(x-1)$ and $1-p+p/x$ at mean $p=\mathbb E J/v$ for the positive and negative tilts. Divide these by $x^\theta$ and $x^{-\theta}$ respectively. In the first case the derivative has the sign of $p(1-\theta)x-\theta(1-p)$. In the second it has the sign of $\theta(1-p)x-(1-\theta)p$. Use $1+1/1000\le x\le e^{1/1000}$, $p=3/5,\theta=61/100$ for descent and $p=4/9,\theta=11/25$ for expansion. The derivative stays negative in each case and the normalized chord at the lower endpoint is less than one, as certified by rational powers. The critical comparisons are $3^\theta<2$ and $5^\theta>2$, respectively. Conditional expectations multiply the bounds over the blocks, and Markov's inequality gives the stated tails. For the finite cases the verifier evaluates $\sum_{d\in\mathcal A(R)}s^{B_{vR}^{(m)}(c+ud)}/D^R$ over every odd multiplier residue and every carry residue. The $b=4$ descent rows $R=3,4$ have worst means $17/27$ and $197/324$. For $5x+1$, the $b=6,R=3$ and $b=8,R=2$ rows give $166/375$ and $65/147$. The normalized maxima are below one at the displayed tilts in the record. The base-$4$ result applies even though $\log_4 3<H_2(\log_3 2)$.

**Shifted residue systems.** Partition a block into pieces in which each parameter bit, in increasing bit order, first changes the value at its specified valuation. An affine cube with odd coefficients at distinct powers of two has this property. A shifted complete residue system with shift $a$ and width $h$ has elements $c+2^a u+2^{a+h}q(u)$ and likewise has this property, since the quotient term cannot affect valuations below $a+h$. Multiplication by $b^{Rj}$ shifts the bit positions by $vRj$. Condition on the independent piece types and expose all bits except one chosen per covered level below $S$. The remaining bits are independent fair bits. In the difference between two choices the lowest changed level contributes once and all other contributions are divisible by the next power of two. The conditional mapping is injective modulo $2^S$. The conditional probability of any residue event of Haar mass $p$ is therefore at most $\min(1,2^{U_S}p)$, where $U_S$ counts uncovered levels.

For each phase, the uncovered probability is the product of the miss probabilities of pieces in independent blocks that can reach that phase. If their greatest possible reach spans $H$ blocks, color block indices by residue modulo $H+1$. Indicator sums for each phase and color depend on disjoint block choices within the color. Chernoff's bound there and a union bound give exponential concentration of $U_S/S$ above its stationary mean, with the incomplete boundary contributing $O(1)$ levels. This also follows by Hölder on the moment generating functions of the colors, using the independent Bernoulli bounds within each color. For singly even $b$, the digit reflection $d\mapsto(b-1)-d$ takes an odd omission to an even one, say $d_*$. On an $N$-digit word it induces the bijection $n\mapsto b^N-1-n$, so a residue event and its reflected image have the same Haar mass modulo $2^S$. If $d_*\equiv0\bmod4$, partition into $(b-2)/4$ contiguous four-element cubes and a singleton. The two blocks that can cover an interior level each miss it with probability $1/(b-1)$, giving $(b-1)^{-2}$. If $d_*\equiv2\bmod4$, the mixed cube at $d_*-2+\{0,1,4,5\}$ replaces one contiguous cube, and $d_*+1$ is the singleton. The current block can cover the level through bit $0$ of any cube, the preceding block through bit $1$ of a contiguous cube, and the block two places back through bit $2$ of the mixed cube. The three independent misses have product $\frac1{b-1}\cdot\frac5{b-1}\cdot\frac{b-5}{b-1}=\frac{5(b-5)}{(b-1)^3}$. The larger is at most $1/25$. For a Haar upper parity tail with multiplicative decrease $2^{-\nu S}$ the Chernoff exponent is $1-H_2((1-\nu)/\log_2 3)$. At $\nu=0$ it exceeds $1/25$, and the strict gap persists for small positive $\nu$. The $R=3$ decimal partitions give a worst uncovered mean $1185125/387420489$, with tilt comparisons listed in the supplement. The grid rates are $\nu=31/200$ on all digits and $\nu=19/100$ for the four favorable omissions. The verifier raises each rate by $1/500000$ and checks that its strict entropy margin persists, leaving room for the displayed orbit exponents. Dividing by $\log_2 10$ and absorbing the affine constant gives the stated orbit bounds.

**Bellman estimates.** At $b=4$ and $10$, $k\equiv1\bmod4$, so $u_j\bmod2^M$ stays in $\langle5\rangle$. Given $(u,c)\bmod2^M$ and $d$, the next odd count $J$ is fixed and the next carry is fixed modulo $2^{M-v}$. For the potential $W$, maximize the next potential over its $2^v$ high-bit completions. The verifier starts from the constant integer vector $10^9$, applies the weighted row average with maximal completions and rounds to the nearest integer, and checks every row for a positive $W$ with this weighted average less than $\rho_{\rm Bell}W(u,c)$. It verifies $1,024$ states per omission at $M=6$, $\rho_{\rm Bell}=99117/100000$, and $64$ states per pair at $M=4$, $\rho_{\rm Bell}=99517/100000$. In both cases $s=99/100$. The inequality proves that $\rho_{\rm Bell}^{-j}s^{K_j}W(u_j,c_j)$ is a supermartingale for the cumulative odd count $K_j$. On the event $K_j\le\theta vj$, $s^{K_j}\ge s^{\theta vj}$, so the tail is at most $(\max W/\min W)(\rho_{\rm Bell}s^{-v\theta})^j$. The thresholds are $11/25$ at base $4$ and $12/25$ at base $10$. Both normalized ratios are below one. The affine calculation gives the asserted exponents. The base-$4$ dimension is about $0.1936$ below $H_2(\log_5 2)$. At base $4$ omitting zero, the initial $3x+1$ counts on $1,2,3$ are $1,1,2$, so their mean fraction $2/3$ exceeds $\log_3 2$. With two odd decimal digits omitted, the initial $5x+1$ odd fraction is $3/8<\log_5 2$. The conditional certificates prove descent and expansion, respectively, despite these initial counts. 

**Fair parities and mixing.** Now restrict to the alphabets in the $L^2$ assertion of Theorem 1. Let $f=f_{b,\mathcal D}$ and let $M$ denote the energy ceiling there. The unconditioned $N$-digit law on residues modulo $2^N$ has density $f_N$, because the remaining digits contribute multiples of $2^N$. For any event determined by those residues with Haar probability $p$, Cauchy–Schwarz bounds the product-digit probability by $\sqrt{Mp}$. Conditioning on a nonzero leading digit multiplies this bound by at most two, since the unconditioned probability of a nonzero digit is at least $1/2$.

For a word $w$ of length $\ell$, split the $N-\ell+1$ starting positions among their $\ell$ offsets modulo $\ell$. For Haar input the parity bijection makes the indicators at a fixed offset independent Bernoulli variables of mean $2^{-\ell}$. Each offset contains at least $\lfloor (N-\ell+1)/\ell\rfloor$ starts. The full empirical frequency is a weighted mean of the offset frequencies. Hoeffding and a union bound give Haar probability at most $2\ell\exp(-2\delta^2\lfloor(N-\ell+1)/\ell\rfloor)$ for a discrepancy above $\delta$. Therefore the relative exception probability on exact-length inputs is at most
$$2\sqrt{2\ell M}\exp\big(-\delta^2\lfloor(N-\ell+1)/\ell\rfloor\big).$$
In particular, with $\ell=1$ and the word $1$, $B_N^{(m)}(n)$ is within $\delta N$ of $N/2$ outside this bound. Put $L_m=\frac12\log_2m-1$. The affine bounds give
$$\left|\log_2 T_m^N(n)-\log_2 n-N L_m\right|
\le\delta N\log_2 m+\log_2(1+b),$$
since $2^N\le b^N\le bn$. Also $(N-1)\log_2 b\le\log_2 n<N\log_2 b$. For any tolerance $\varepsilon>0$, take $\delta=\min(1/4,\varepsilon\log_2 b/(4\log_2 m))$ and $N\ge2$ with $(N-1)\varepsilon\log_2 b\ge 2(\log_2(1+b)+|L_m|)$. The two displayed bounds then give an exponent within $\varepsilon$ of $1+L_m/\log_2 b$ outside a probability at most $2\sqrt{2M}\exp(-\delta^2N)$. This applies to every fixed odd $m\ge3$.

**Full Haar deviation rates.** For singly even single omissions with $b\ge10$, any residue event of Haar mass $p$ has product-digit probability between $(2-M_1)p$ and $M_1p$. Exact-length conditioning raises the upper bound at most to $2M_1p$. It follows from the Haar word estimate that the exact-length exception bound is
$$4\ell M_1\exp\big(-2\delta^2\lfloor(N-\ell+1)/\ell\rfloor\big).$$
In particular, for a fixed upper threshold $1/2<\theta<1$ or lower threshold $0<\theta<1/2$, the odd-count tail has the full Haar base-two exponent $1-H_2(\theta)$, with the upper bound from the binomial Chernoff inequality and the exponent-matching lower bound from the binomial mass at the adjacent integer threshold by Stirling's formula. The lower comparison also holds up to a factor independent of $N$ on exact-length inputs. Indeed, given the low $N-1$ digits, a target residue modulo $2^N$ either is impossible or specifies exactly one parity of the leading digit. Each parity has at least $k-1$ digits. Removing zero if present retains at least a fraction $1-1/(k-1)$ of the choices in that parity, and the conditional normalization can only increase the retained probability. Thus each word of length $N$ has probability of order $2^{-N}$, uniformly in the word, in both conventions.

The parity bijections at all levels give the continuous measure-preserving correspondence with the one-sided fair binary shift, by compatibility of the prefixes [5]. In these coordinates $T_m$ deletes the first bit. Its transfer averages over the two choices of that bit, so its $L^2$ norm is one and its $t$th power annihilates mean-zero cylinder functions of length at most $t$. Approximating $f-1$ by such functions gives $\|T_{m,*}^t f-1\|_2\to0$.

For exact-length inputs, let $h_N$ be the density of the residue modulo $2^N$ with the top digit conditioned to be nonzero. Its restriction to level $N-1$ is $f_{N-1}$. If $c_{\rm top}$ denotes the parity bias of the conditioned top digit, its odd Fourier coefficients have squared sum
$$\|h_N-f_{N-1}\|_2^2=c_{\rm top}^2 U_N,\qquad
U_N=\widetilde\Psi_{N-1}(1/2).$$
Indeed the top digit contributes only its parity at those frequencies; the other factors are precisely the product for the sum with $N-1$ digits. In each unbalanced case $U_N=S_N/c_1^2\to0$. For a balanced decimal pair, remove the last factor $g(1/2)$ from the shell product to define $U_N$ directly. If $r<N$, the same lift sum used for $S_N$ gives
$$U_N\le\max_{u_1\ {\rm odd}}\widetilde\Psi_r(u_1/2^{N-r})\,U_{N-r}.$$
Here the induction cap is $M=1$ because the original law is Haar. The two cases of the shell proof apply with $m_0=12$ and the decimal double-omission parameters. The same $96$-cell enclosures for the balanced pairs verify $\max(\rho_A,\rho_B)<\sigma^{3/2}$. A finite maximum of $j^{3/2}U_j$ over $1\le j\le12$ suffices to start the recurrence, so $U_N\to0$ also in this case. Thus $h_N\to f$ in $L^2$ for all the stated ensembles.

A residue modulo $2^N$ determines the residue of the $t_0$th iterate modulo $2^{N-t_0}$ by the affine identity. For $t_0=t_0(N)\to\infty$ and $N-t_0\to\infty$, the distance of this iterate residue from Haar is at most
$$\frac12\|h_N-f\|_2+\frac12\|T_{m,*}^{t_0}f-1\|_2\longrightarrow0,$$
using transfer contraction and restriction to the finite quotient. For $m=3$, the Syracuse coupling of Section 5 applied with budget $N-t_0$ gives the geometric-gap target at depths up to $\lfloor (N-t_0)/3\rfloor$, with the initial waiting time included when the starting iterate is even. This completes Theorem 2.

### Corollary 2.1

Let an alphabet $\mathcal D$ of size $D$ in base $b$ satisfy $\log_b D>H_2(\log_3 2)$. For every $D_0>0$ there are explicit constants $C_*$ and $K$ as below such that, outside a relative fraction $O((\log n)^{-D_0})$ of exact-length inputs,
$$\min_{0\le s\le C_*m_0} T^s(n)\le(\log_2 n)^K,\qquad m_0=N\log_2 b.$$
For decimal single omissions and all single omissions at $b\ge11$, one can take $\theta=629/1000$, $\eta=3/2000$, $C_*=668$, and $H=463,008$ in the following proof.

**Proof.** Choose a rational $\theta\in(1/2,\log_3 2)$ with $\Delta=\log_b D-H_2(\theta)>0$, which exists by continuity. Choose $0<\eta<\chi=1-\theta\log_2 3$, set $q=2^{-\eta}$, and take
$$C_*=\lceil1+1/\eta\rceil,\qquad H=\left\lceil\frac1{2(1-q)^2}\right\rceil.$$
Write $B_s=B_s^{(3)}(n)$ and $v=s-B_s\log_2 3$. The affine identity gives $T^s(n)=2^{-v}n+E_s$ with $E_s\ge0$.

For a fixed date $s$, a possible odd count $j\le s$, and an integer shift $r$, set $v=s-j\log_2 3$ and $h=m_0-v$. When $0\le v\le m_0$ and $k=\lfloor h\rfloor$, condition on the bottom $j_0=\lceil v\log_b2\rceil$ digits. There are $L_0=N-j_0$ remaining digits, with $L_0\ge0$ and $L_0>h\log_b2-1$. The expression $2^{-v}n$ is a fixed lower-block contribution plus $2^{-v}b^{j_0}$ times the integer top block. This coefficient is at least one. Thus flooring is injective on the top block, including when $L_0=0$ and there is just one choice. Its values lie in $[0,2^h)$, so at most two fall in each residue modulo $2^k$, a bound preserved by adding $r$. The parity bijection and the Haar binomial tail bound imply that the number of bad residues with $B_k^{(3)}>\theta k$ is at most $2^{H_2(\theta)k}$. Dividing the count of bad top-block choices by $D^{L_0}$ gives probability at most $2D\,2^{-\Delta h}$ for that fixed triple, uniformly in the bottom digits.

Choose any certified $0<\Delta_{\rm lo}\le\Delta$ and put $h_*=\max(1,(D_0+2)\log_2 m_0/\Delta_{\rm lo})$. If $h_*>m_0$, the bound $T^0(n)<2^{h_*}$ holds without a restart. Otherwise consider all triples with $0\le s\le C_*m_0$, $0\le j\le s$, $0\le r\le H$ and $0\le v\le m_0-h_*$. The union bound, including the top-digit conditioning factor two, gives
$$\Pr(\text{any bad triple})\le4D(C_*+1)^2(H+1)m_0^{-D_0}\qquad(m_0\ge2).$$

On the complementary event start at $s_0=v_0=E_0=0$. At a restart date $s_i$ with $E_{s_i}\le H$ and $h=m_0-v_i\ge h_*$, set $x=T^{s_i}(n)$. The integer $r_i=x-\lfloor 2^{-v_i}n\rfloor$ satisfies $0\le r_i<E_{s_i}+1\le H+1$, so $r_i\in\{0,\ldots,H\}$. The good triple gives $B_k^{(3)}(x)\le\theta k$ with $k=\lfloor h\rfloor\ge1$. Following the restart-minimizer method of [16,18], minimize
$$\Phi(t)=B_t^{(3)}(x)\log_2 3-(1-\eta)t,\qquad 0\le t\le k.$$
Because $\Phi(k)\le-(\chi-\eta)k<0=\Phi(0)$, a minimizer $\ell$ lies in $\{1,\ldots,k\}$. Every suffix from time $t$ to $\ell$ has affine multiplier $2^{\Phi(\ell)-\Phi(t)-\eta(\ell-t)}\le q^{\ell-t}$. Each odd step adds $1/2$ before multiplication by its following suffix. The new affine error at $s_{i+1}=s_i+\ell$ is at most
$$q^\ell E_{s_i}+\tfrac12\sum_{j=0}^{\ell-1}q^j\le q H+\frac1{2(1-q)}\le H.$$
The clock increment is $v_{i+1}-v_i=\eta\ell-\Phi(\ell)\ge\eta\ell$. Consequently $v_i\ge\eta s_i$. Before stopping, $s_i\le(m_0-h_*)/\eta$ and the next increment is at most $m_0$. Since the positive integer times increase, a stop occurs with $s_J<(1+1/\eta)m_0\le C_*m_0$ and $T^{s_J}(n)<2^{h_*}+H$. For $m_0\ge2$ set $\gamma=(D_0+2)/\Delta_{\rm lo}$, so $2^{h_*}\le2m_0^\gamma$. One can take $K=\gamma+1$ for all sufficiently large $n$: $m_0\le 2\log_2 n$ once $N\ge2$, and $\log_2 n\ge 2^{\gamma+1}+H$ then absorbs the constant. Since $m_0\ge\log_2 n$, the displayed exception bound also gives the stated log-scale bound.

Taking $h_*=\varepsilon m_0$, for $0<\varepsilon<1$, in the same restart proof gives $\min_{0\le s\le C_*m_0}T^s(n)\le2^{\varepsilon m_0}+H$ outside relative fraction at most $4D(C_*m_0+1)^2(H+1)2^{-\varepsilon\Delta_{\rm lo}m_0}$. If $h_*<1$, stop as soon as $h<1$: at that time the integer iterate is strictly below $H+2$ and hence at most $H+1\le H+2^{h_*}$.

For the specified decimal and base-eleven cases, exact logarithm enclosures give the positive gaps recorded in Section 6. The dimension for a single omission increases with $b$, since $\log_b(b-1)=1-\log(1+1/(b-1))/\log b$. Thus the base-eleven lower bound works for all $b\ge11$. For these choices the verifier checks $1-\theta\log_2 3>\eta$ and bounds $q=e^{-\eta\ln 2}$ by alternating exponential series, giving the stated value of $H$. This proves the corollary.

## 4. Multiplier-smooth bases

### Theorem 3

Let $m\ge3$ be odd, $b=2^vm^w$ with $v,w\ge1$, and let $\mathcal D$ be any base-$b$ alphabet of size at least two. For every $\varepsilon>0$, all but $O(e^{-\kappa N})$ of the exact-length inputs satisfy
$$\left|\frac{\log T_m^{vN}(n)}{\log n}-1-\frac{v\log_2(m/4)}{2\log_2 b}\right|<\varepsilon.$$
Here $\kappa>0$ is a non-explicit constant obtained via compact-Feller uniform ergodic convergence. Every fixed binary word has its fair-bit empirical frequency, to any fixed tolerance, with an exponential exception bound of the same form.

**Proof.** Take $s=v_2(\gcd(\mathcal D-\mathcal D))$, fix $d_*\in\mathcal D$, and write $n=c+2^s\sum_j e_j b^j$ with $c=d_*\sum_j b^j$ and $e_j=(d_j-d_*)/2^s$. The first $s$ bits are those of $c$. The affine identity gives $T_m^s(n)=T_m^s(c)+m^{B_s^{(m)}(c)}\sum_j e_jb^j$. The alphabet of $e_j$ has opposite-parity digits. In the remainder of the proof write $d$ for an element of this new alphabet.

Let $(r,a)\in\mathbb Z_2^2$ be the initial carry and exponent, and $U=d+bU'$ the digit tail. For $J=B_v^{(m)}(r+m^ad)$, the affine identity gives
$$T_m^v(r+m^aU)=T_m^v(r+m^ad)+m^{a+w+J}U'.$$
Consequently the new state is $(T_m^v(r+m^ad),a+w+J)$. This identity iterates by substitution. The map $a\mapsto m^a$ extends continuously from nonnegative integers by the finite orders of $m$ modulo $2^k$, which are powers of two. The chain with independent uniform digits on the compact space $\mathbb Z_2^2$ is Feller.

Take any stationary law on the state and let $W_\ell$ be the record of $v\ell$ consecutive parity bits, grouped into blocks. Stationarity and entropy subadditivity give an entropy rate $h=\inf_\ell H(W_\ell)/\ell$. Fix a modulus $2^q$ and let $A_i=a_i\bmod2^q$. The update $A_{i+1}=A_i+w+J_i$ means that the exponent at each block boundary is determined by $A_0$ and the preceding record. Conditional entropy decreases when conditioning on more information. Thus the chain rule gives
$$H(W_{p\ell})\le H(A_0)+H(W_{p\ell}\mid A_0)
\le H(A_0)+p\,H(W_\ell\mid A_0).$$
Indeed, in the term for block group $i$, the conditioning determines $A_{i\ell}$, and conditioning only on this variable gives $H(W_\ell\mid A_0)$ by stationarity. Divide by $p$ and let $p\to\infty$ to obtain $I(A_0;W_\ell)\le H(W_\ell)-\ell h$.

On the directed cycle of length $2^q>w+v$, count the expected upward crossings $c_x$ of the edge leaving $x$ in one update. An update of length $w+J$ has crossing count $w+J$, and the balance of incoming and outgoing crossings equals the difference of the endpoint and start masses. Stationarity thus gives $c_x=c_{x-1}$ and $\sum_x c_x\le w+v$. Every update starting at $x$ crosses its outgoing edge. Therefore $\Pr(A_0=x)\le(w+v)/2^q$ and $H(A_0)\ge q-\log_2(w+v)$. This bound does not depend on the digit probabilities.

For the order formula put $c_m=v_2(m^2-1)-1$. For $j\ge1$, $m^{2^j}\equiv1\bmod8$ and $m^{2^j}+1$ has valuation one. Factoring $m^{2^{j+1}}-1$ inductively gives $v_2(m^{2^j}-1)=c_m+j$. Raising to any odd power does not change this valuation because the geometric sum is odd. For $k>c_m$, the order is $2^{k-c_m}$ since $v_2(m-1)\le c_m$. Take $k=v\ell$ and $q=k-c_m$. Use a common independent tail $U'$ for all coupled observations
$$Y_d=r+m^a(d+bU')\pmod {2^k}.$$
If $d,d'$ have opposite parity, the difference determines $m^a$ and hence $A_0$. The entropy chain rule then gives
$$H(A_0)=I(A_0;Y_d,Y_{d'})\le I(A_0;Y_{d'})+H(Y_d).$$
Every $d$ has such a partner $d'$. For a random independent first digit $D_0$ with probabilities $p_d$ and $Y=Y_{D_0}$, the parity bijection gives $H(Y)=H(W_\ell)$. Also
$$\sum_d p_d I(A_0;Y_d)=I(A_0;Y,D_0)
=I(A_0;Y)+I(A_0;D_0\mid Y)
\le H(W_\ell)-\ell h+\log_2 D.$$
Entropy is concave, so $H(Y)\ge\sum_dp_d H(Y_d)$. Bounding the partner mutual information by the last displayed bound divided by $\min_d p_d$, and using the flux bound, gives
$$H(W_\ell)\ge v\ell-c_m-\log_2(w+v)
-\frac{H(W_\ell)-\ell h+\log_2 D}{\min_d p_d}.$$
Divide by $\ell$ and pass to the limit to obtain $h\ge v$. Since $h\le v$, each $W_\ell$ has the uniform law and the stationary orbit point $r+m^a U$ is Haar.

For any continuous expected block observable, empirical averages of its expectations are uniformly close to their common stationary mean at sufficiently long horizons. Otherwise the averaging measures from violating starting points have a weakly convergent subsequence, whose limit is stationary by the Feller property and the telescoping bound $2\|g\|_\infty/L$ on the stationarity error tested against a continuous $g$. This contradicts the common mean. For the odd count the observable is the conditional mean of $J$. Group the chain into chunks of a fixed length $L$ large enough that each conditional expected chunk sum differs from $vL/2$ by at most $\delta vL$. Subtract the conditional means to obtain martingale differences bounded by $vL$. Azuma–Hoeffding bounds deviations of order $\delta N$ by $O(e^{-\kappa N})$. Counting a fixed word works with the continuous expected count of words starting at each of the $v$ offsets. Ignore the starts that cross chunk boundaries, at most the word length per chunk, and apply the same bounded-difference calculation. Under stationarity each offset has the Haar word distribution.

The initial washout and the final bounded number of steps change the count by $O(s)$, leaving the exponential bound. Conditioning the top digit costs at most two. Finally $2^{vN}\le bn$ and $\log n=N\log b+O(1)$. The two affine bounds of Section 3 give $\log T_m^{vN}(n)=\log n+(vN/2)\log(m/4)+O(\delta N+1)$ on the good set. Taking $\delta$ small proves the claimed exponent and completes Theorem 3.

## 5. Fourier estimates for odd bases, palindromes, and Pisot weights

### Common estimates

Consider a free sum of independent digit multiples of integer weights, modulo $2^S$. Its squared density norm $E$ is the sum of squared Fourier coefficients, including the constant term $1$. Partition the free indices into $K$ consecutive blocks of size $B$, discarding leftover factors of magnitude at most one. Write $G_i(a)$ for the product of squared Fourier factors in block $i$ at frequency $a/2^S$. Hölder gives
$$E-1\le \prod_{i=1}^K\left(\sum_{a\ne0}G_i(a)^K\right)^{1/K}.$$
Suppose that in each block frequency is injectively encoded by $B-d$ integer wrap coordinates in a fixed alphabet with $A$ nonzero values, and the zero vector is the encoding of frequency zero. If a nonzero wrap forces one of at most $p$ adjacent positions to have squared Fourier factor at most $\tau<1$, then at least $\lceil w/p\rceil$ positions pay that factor for a vector of weight $w$. Each position belongs to at most $p$ of the wrap windows. Counting words of weight $w$ gives
$$E-1\le (1+A\tau^{K/p})^{B-d}-1.$$
This argument also applies if block encodings differ with the block start. Total variation is bounded by $\sqrt{E-1}/2$, by Parseval and Cauchy–Schwarz.

For $B\le \rho S+C$ and a number $N_f$ of free digits tending to infinity, choose $S=\lfloor c N_f/\log N_f\rfloor$ with $c>0$ small enough that $\lfloor N_f/B\rfloor\ge C_1\log N_f$ and $C_1\log(1/\tau)/p>2$. Then $(B-d)A\tau^{K/p}\to0$ and the bound tends to zero. At a linear scale take fixed $K$ and set $Q=1+A\tau^{K/p}$. The uniform residue probability of an upper parity tail with threshold $\theta>1/2$, or of a lower tail with $\theta<1/2$, is at most $2^{-\delta S}$ with $\delta=1-H_2(\theta)$. Indeed, apply Markov's inequality to $s^{B_S^{(m)}}$ with $s=\theta/(1-\theta)$ and use the product moment $((1+s)/2)^S$. Cauchy–Schwarz against the density gives
$$\Pr(\text{bad tail})\le Q^{C/2}\,2^{-(\delta-\rho\log_2 Q)S/2}.$$
The gap is positive for sufficiently large fixed $K$. Taking the largest admissible $S$ gives $S\asymp N_f$ when $B=\rho S+O(1)$. Choose $\theta$ between $1/2$ and $\log_3 2$ for descent, and between $\log_5 2$ and $1/2$ for expansion. In each case the gap persists for smaller positive $S/N_f$, with no change in $K$. We can require $2^S=o(n)$ for exact-length inputs. After a bounded washout, the affine bounds of Section 3 absorb constant factors and give a power of $n$ with any shift strictly below the product of $S/\log_2 n$ and $|1-\theta\log_2 m|$ in the limit. Since $S\asymp\log X$, the bad fraction is $O(X^{-\eta})$ for some effective $\eta>0$. The exception exponent is determined by the entropy gap and the chosen time.

For the multiplier three, define $\operatorname{Syr}(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. For odd Haar input the gaps $e_i$ between successive odd shortcut times have independent laws $\Pr(e_i=j)=2^{-j}$ for $j\ge1$. This follows by requiring $j-1$ zeros then one in the fair parity sequence. Put $E_i'=\sum_{h\le i}e_h$ with $E'_0=0$. Iterating the affine Syracuse update gives
$$\operatorname{Syr}^M(x)=2^{-E_M'}3^M x+\sum_{j=0}^{M-1}3^{M-1-j}2^{-(E_M'-E_j')}.$$
At the induction step the existing expression is multiplied by $3/2^{e_{M+1}}$ and $2^{-e_{M+1}}$ is added. Modulo $3^M$ the first term vanishes. Define the target law by evaluating the sum with the independent geometric gaps. Couple the post-washout residue modulo $2^S$ to Haar at its total variation error. On equality, all considered parities agree until the residue budget ends. For an odd start this bounds the output error by the odd-conditional dyadic TV plus the tail $\Pr(E_M'>S-1)$. To allow arbitrary starts, first wait to an odd point and add the initial waiting time of the Haar sequence to the budget; it has a geometric tail. For $M\le S/3$ either budget tail is exponentially small in $S$. In fact the geometric mgf $\mathbb E e^{t e_i}=e^t/(2-e^t)$ has log derivative two at zero. For sufficiently small fixed $t>0$, its log is less than $3t$, giving the exponential bound by Markov's inequality. Conditioning the residue on oddness if desired changes the total variation bound by at most a fixed factor as its odd mass tends to $1/2$. This proves the Syracuse convergence at depths proportional to $S$ for each equidistributing family.

### Theorem 4

For odd $b\ge3$ and $\mathcal D$ of size at least two, the exact-length digit ensemble has linear-time power-law descent under $T$ and expansion under $T_5$ outside relative exceptions $O(X^{-\eta})$. After a deterministic washout, its dyadic residues approach Haar in total variation for $S=\lfloor cN/\log N\rfloor$ with sufficiently small $c>0$. For $T$, the Syracuse residue law is approached at depths proportional to $S$. The numerical time and exponent choices for the ternary Cantor and base-five binary alphabet are in Section 6.

**Proof.** Use the common-residue washout with $s=v_2(\gcd(\mathcal D-\mathcal D))$, as in Section 4, then condition on the outer digit. The free sum has odd coefficient multiplier and an alphabet containing an odd digit difference $\Delta$. Absorb $\Delta$ and the multiplier into the frequency. If $x_i$ is the signed representative of $ab^i/2^S$ in $(-1/2,1/2]$, the wraps are $b x_i-x_{i+1}$. They are integers with absolute value at most $(b-1)/2$ because the endpoint bound $(b+1)/2$ cannot be attained with opposite-sign endpoints. A nonzero wrap implies $\|x_i\|\ge1/(2b)$. Two frequencies with the same wraps have differences $d_{i+1}=bd_i$ and $|d_i|<1$. For $b^{B-1}>2^S$ this forces $|d_0|<2^{-S}$, hence $d_0=0$. Since the weights are units modulo $2^S$, the frequencies coincide. Pair the two digits at distance $\Delta$ in the mask. The triangle inequality bounds its magnitude by $1-\frac2D(1-|\cos(\pi x_i)|)$, strictly below one at a wrap. This gives the common estimates with $d=p=1$ and $A=b-1$.

For the two-digit masks on $\mathcal C_3$ after washout and on $\mathcal A_{5,\{0,1\}}$ the squared factor is $\cos^2(\pi x_i)$. At a wrap take $t=\cos^2(\pi x_i)$ and pair its factor with the next. When $b=3$, $0\le t\le3/4$ and the pair product is $[t(3-4t)]^2$. The identity $t(3-4t)=9/16-4(t-3/8)^2$ bounds the product by $(9/16)^2$. For $b=5$, $0\le t\le(5+\sqrt5)/8$ and the product is $q_5(t)^2$ with $q_5(t)=16t^3-20t^2+5t$. The endpoints are zeros and
$$q_5(t)=(t/3-5/36)q_5'(t)-(20/9)t+25/36.$$
At $t=(5\pm\sqrt{10})/12$ this yields magnitudes $(20\sqrt{10}\pm25)/108$, both less than $41/50$ by squaring the positive sides. Greedy selection in increasing order gives at least $\lceil w/2\rceil$ disjoint pairs, because a chosen pair deletes at most its immediately following start. Write $\eta=9/16$ or $\eta=41/50$, respectively. Each disjoint pair bounds the product of its squared Fourier factors by $\eta^2$. The remaining squared factors are at most one, so $G_i(a)\le(\eta^2)^{\lceil w/2\rceil}\le\eta^w$.

For the ternary exact-length ensemble let $Q_0=\lfloor(N-1)/K\rfloor$ and $S=\lfloor\log_2(3^{Q_0-1})\rfloor$ when $Q_0\ge2$. Then $K$ usable blocks of size $Q_0$ fit. In the paired descent row $K=12$, this gives $S=41$ at $N=326$. In general $uN-v_0\le S$ with $u=(\log_2 3)/K$ and $v_0=(2+1/K)\log_2 3+1$. For the normalized input $n/2$, $2^S\le n/2$, so the affine upper bound is $\le n\,2^{-\xi S}$ with $\xi=1-\theta\log_2 3$. If $\gamma=(\delta-\rho\log_2 Q)/2$ denotes the probability gain, the same lower bound on $S$ gives $Q^{C/2}2^{-\gamma S}\le2^{-\gamma_0N}$ once $(\gamma u-\gamma_0)N\ge\gamma v_0+(C/2)\log_2 Q$. The orbit bound similarly follows once $(\xi u-\beta\log_2 3)N\ge\xi v_0$. The verifier uses outward bounds on these slopes and offsets and verifies the threshold $N_0=326$ with $\gamma_0\ge0.000025543969$. This proves the claimed quantitative example. For $\mathcal C_3(N)$, at $M\le N$ the initial ternary TV to Haar is exactly $1-(2/3)^M$, since precisely $2^M$ residues carry equal mass. The Syracuse argument above gives the growing-depth output bound despite this initial singularity.

The affine walk representation here is $X_{j+1}=b X_j+d_j\bmod2^S$ after normalization, as seen by reversing the independent digits. At modulus $2^S$ this gives an $O(S\log S)$ length sufficient for mixing, a counterpart of the worst-case scale in [8]. The random-walk results [8,9] on a fixed multiplier and varying moduli give a different setting from the dyadic family and from the palindromic recurrences below. This completes Theorem 4.

### Theorem 5

In the full binary palindrome ensemble of length $2M$, use times $t_1=\lfloor\tau M\rfloor$ with $\tau<2\lambda_* /(1+\lambda_*)$, where $\lambda_*=2/\log_2(4/3)$. Outside a relative $o(1)$ set, $T^{t_1}(n)\le n^{1-\tau/(2\lambda_*)+\varepsilon}$ for each $\varepsilon>0$. The time threshold is approximately $1.65629M$, and the limiting exponent at that threshold is below $0.82815$. For decimal palindromes the elementary time threshold is $2\log_2(10)M/\log_2(20)$, approximately $1.53724M$, with polynomially small exceptions and an exponent arbitrarily close to $1-\tau\log_2(4/3)/(4\log_2(10))$.

For odd $b$, length-$2M$ palindromic Cantor ensembles of at least two digits admit linear-time power-law descent and expansion under the two multipliers with polynomially small relative exceptions. After washout they equidistribute modulo $2^S$ at $S=\lfloor cM/\log M\rfloor$ and have the Syracuse convergence of Theorem 4. In the full ternary odd-length ensemble the dyadic limiting density is $4/3$ on even residues and $2/3$ on odd residues, and each central-digit conditional law has the same conclusions after its washout.

**Proof.** For even $b$, write the free lower half as $u=u_0+b^{M-L}z$, with $u_0<b^{M-L}$ and $z<b^L$. Let $\operatorname{rev}_p$ reverse exactly $p$ base-$b$ digits. The palindrome is
$$n=u_0+b^{M-L}z+b^M\operatorname{rev}_L(z)+b^{M+L}\operatorname{rev}_{M-L}(u_0).$$
At times through $v(M+L)$ the last term vanishes in the corresponding dyadic residue. In the binary case $n\equiv A_z+u_0\pmod{2^{M+L}}$, where $A_z=2^{M-L}z+2^M\operatorname{rev}_L(z)$ and $u_0$ ranges over the odd integers in $[0,2^{M-L})$. For every $t_1\le M+L$ the parity word agrees with that of $A_z+u_0$ by the residue bijection. The shifted interval $[A_z,A_z+2^{M-L})$ has the same length for every $z$, and [22] gives count concentration uniformly in its starting point for $t_1<\lambda_*(M-L)$ with fixed proportional slack. Restricting the interval to odd entries costs a factor two. Choosing $L$ within $O(1)$ of $\max(0,t_1-M)$ gives both time inequalities for $\tau<2\lambda_* /(1+\lambda_*)$. The resulting parity count is $t_1/2+o(M)$ outside a relative $o(1)$ set. Since $\log_2 n=2M+O(1)$, the affine bounds give the binary exponent.

In decimal, also freeze the outer digit $d_0$. Then $u_0=d_0+10j$ for $0\le j<10^{M-L-1}$. The quotient by two after removing the fixed parity runs along an odd-step progression modulo $2^{t_1-1}$. Full periods are uniform and the final incomplete period costs TV at most $2^{t_1-1}/10^{M-L-1}$. Again take $L$ within $O(1)$ of $\max(0,t_1-M)$. Strict slack in the threshold makes the TV error exponentially small in $M$. The fair remaining bits obey the Chernoff bound, and treating the fixed first bit as an $O(1)$ count gives the decimal exponent by the affine formula.

For odd $b$, put $w_j=b^j+b^{2M-1-j}$. Since $2M-1-2j$ is odd, factoring $b^{2M-1-2j}+1$ by $b+1$ gives an odd quotient. Therefore $v_2(w_j)=v_2(b+1)$. Freeze the outer digit, subtract a fixed reference choice of all other digits, and divide differences by $2^{v_2(b+1)+v_2(\gcd(\mathcal D-\mathcal D))}$. This is the common-residue washout by the affine identity, leaving odd normalized weights with an alphabet of odd difference. The weights obey $b w_{j+2}-(b^2+1)w_{j+1}+b w_j=0$. The same linear combination of three successive signed residues modulo one is an integer, and if nonzero some residue has magnitude at least $1/(b+1)^2$. A block has at most $2\lfloor(b+1)^2/2\rfloor$ nonzero wrap values per position, with the sharper count $14$ at $b=3$ since opposite-sign endpoint extrema are unattainable. The squared mask is below one at an escaping position by the paired-digit argument of Theorem 4. At $b=3$ with two digits the bound is $\cos^2(\pi/16)<481/500$, as follows by two half-angle identities and squaring.

For equal wrap vectors the difference sequence has $d_j=A b^j+B b^{-j}$. From $d_0=A+B$ and $d_{2h}=A b^{2h}+B b^{-2h}$ we obtain $d_0+d_{2h}=(b^h+b^{-h})d_h$, hence
$$d_h=\frac{b^h(d_0+d_{2h})}{b^{2h}+1}.$$
Its absolute value is less than $2b^{-h}$. Taking $b^h>2^{S+1}$ forces $d_h=0$ on the $2^{-S}$ grid. The normalized midpoint weight is odd, so this proves injectivity. The common estimates apply with three-to-one packing and $B=2h+1$.

In length $2M+1$, the paired weights have valuation one, since their two exponents differ by an even integer and every odd square is one modulo eight. Conditional on the middle digit the same recurrence and proof apply with this valuation and the same digit-difference washout. In the full ternary alphabet the paired contribution after division by two approaches Haar. The middle digit fixes the input parity and is even with probability $2/3$. The resulting coset masses give the stated density. This completes Theorem 5.

### Theorem 6

Let a sequence of positive integer weights grow as $c\alpha^j(1+o(1))$, with $c>0$, under an order-$d$ recurrence whose monic characteristic polynomial has constant term $\pm1$, a real root $\alpha>1$, and distinct remaining roots of modulus below one. Take independent uniform binary digits. After division by the common dyadic content of the weights, the dyadic law equidistributes at $S=\lfloor c_0 N/\log N\rfloor$ for small $c_0>0$. The linear-time power laws and Syracuse convergence hold with the same relative exceptions as in Theorem 4. The power laws can be read on exact-length layers by requiring the leading weight. On families with unique representation these laws hold for uniform integers in those layers.

**Proof.** Write the recurrence as $\sum_{i=0}^d c_i u_{j+i}=0$ with $c_0=\pm1$ and $c_d=1$. The companion update and its inverse are integral. Therefore the gcd of successive $d$ weights is invariant, since each block of $d$ entries is an integer linear combination of the other block. As in Theorem 4, remove its dyadic valuation by deterministic halvings. In each block of at least $d$ weights at least one is odd. For the signed residues modulo one of a frequency times the normalized weights, the recurrence combination is an integer wrap with magnitude at most $\lfloor D_0/2\rfloor$, where $D_0=\sum_i|c_i|$. A nonzero wrap forces some position to have magnitude at least $1/D_0$. Its squared Fourier factor is at most $\cos^2(\pi/D_0)$. Each position lies in at most $d+1$ windows.

Take $2h+d$ positions. Equal wrap vectors give a difference sequence $d_j=\sum_{\nu=1}^d A_\nu\lambda_\nu^j$ with roots $\lambda_1=\alpha,\lambda_2,\ldots,\lambda_d$ and $|d_j|<1$. For $i=0,\ldots,d-1$ put $z_i=d_i+d_{2h+i}$. This is a Vandermonde system for $A_\nu(1+\lambda_\nu^{2h})$. If
$$L_\nu(x)=\prod_{\mu\ne\nu}\frac{x-\lambda_\mu}{\lambda_\nu-\lambda_\mu}
=\sum_{i=0}^{d-1}\ell_{\nu i}x^i,$$
then $\sum_i\ell_{\nu i}z_i=A_\nu(1+\lambda_\nu^{2h})$ by $L_\nu(\lambda_\mu)=1_{\mu=\nu}$. Thus for $0\le j<d$,
$$|d_{h+j}|<
\sum_{\nu=1}^d
 2\left(\sum_i|\ell_{\nu i}|\right)
 \frac{|\lambda_\nu|^{h+j}}{|1+\lambda_\nu^{2h}|}.$$
For the dominant root the fraction is at most $\alpha^{d-1}\alpha^{-h}$. For stable roots of maximum radius $\rho_*<1$ it is at most $\rho_*^h/(1-\rho_*^2)$ for $h\ge1$. This gives a constant times $\max(\alpha^{-1},\rho_*)^h$, so $h=O(S)$ makes all $d$ middle differences zero on the grid. One of the corresponding weights is odd, establishing injectivity. Applying the common estimates gives the conclusions.

For a quadratic recurrence $u_{j+2}=Pu_{j+1}-Qu_j$ with roots $\alpha$ and $\beta=Q/\alpha$, choose $h$ even if $Q=-1$. Put $a=\alpha^h$, so $\beta^h=a^{-1}$. Solving the two endpoint equations gives
$$d_h=\frac{d_0+d_{2h}}{a+a^{-1}},\qquad
d_{h+1}=\frac{(a\beta-a^{-1}\alpha)d_0+(a\alpha-a^{-1}\beta)d_{2h}}{a^2-a^{-2}}.$$
For $Q=1$ both numerator coefficients in the second expression are nonnegative and their sum is $(\alpha+\beta)(a-a^{-1})$. For $Q=-1$ their absolute sum is $(\alpha-\beta)(a+a^{-1})$. Thus both middle differences have magnitude less than $(\alpha+\alpha^{-1})/(a-a^{-1})$, using $\alpha+\alpha^{-1}\ge2$. For Pell, $P=2,Q=-1$ and $(a-a^{-1})/(\alpha+\alpha^{-1})=P_h$, where $P_h$ is the $h$th Pell number. It suffices that $P_h>2^S$. The damping factor is $\cos^2(\pi/4)=1/2$. For $u_j=F_{rj}$, the characteristic roots are powers of the Fibonacci roots, with $P=L_r$ the $r$th Lucas number and $Q=(-1)^r$. One can take $5F_{rh}^2>L_r^2\,4^S$ for $r=2,4$. The damping factors are bounded by $2/3$ for $r=2$ and $9/10$ for $r=4$. Indeed $\cos^2(\pi/5)=(3+\sqrt5)/8<2/3$ and $\sin(\pi/9)>1/3-1/162$ gives $\cos^2(\pi/9)<9/10$. For $r=3$, the initial gcd is two, and one step halves all inputs before applying the order-two argument.

For sparse Padovan the weights start $1,2,4$ and obey $u_{j+3}=3u_{j+2}-2u_{j+1}+u_j$. The state $(u_j,u_{j+1},u_{j+2}-2u_{j+1})$ updates by $(x,y,z)\mapsto(y,2y+z,x+z)$. It stays positive in its first two coordinates and nonnegative in the third. The weights at least double and hence have distinct subset sums. The corresponding cubic has discriminant $-23$ and real root in $[2.324717957244,2.324717957245]$, as follows by endpoint substitution. The other two roots are conjugate with modulus $\alpha^{-1/2}$. In the Vandermonde formula the coefficient bounds are $3$ for the dominant mode and $8$ for each stable mode. Indeed $2\sum|\ell_{\nu i}|\le2\prod_{\mu\ne\nu}(1+|\lambda_\mu|)/\prod_{\mu\ne\nu}|\lambda_\nu-\lambda_\mu|$. Use stable modulus below $2/3$ and stable-root separation greater than one, from $4/\alpha-(3-\alpha)^2>1$. The middle bound is therefore at most $(3\alpha^2+16/(1-(2/3)^2))\alpha^{-h/2}<64\alpha^{-h/2}$. The wrap escape threshold is $1/7$. For $t=\cos(2\pi/7)>1/2$, the sum of the seventh roots of unity gives $8t^3+4t^2-4t-1=0$ by pairing conjugates and using the cosine double- and triple-angle identities. This polynomial increases on $[1/2,1]$ and changes sign from $623/1000$ to $624/1000$. Hence $\cos^2(\pi/7)<203/250$. Section 6 displays the resulting power laws. This completes Theorem 6.

## 6. Exact verification and scope

Finite arithmetic checks certify the concrete parameters, Bellman potentials, wrap-vector injectivity grids, and censuses. The asymptotic theorems use the symbolic arguments in Sections 2–5. In particular, monotone finite shell profiles supply evidence about the examples at the stated levels. The verifier `verify_m111.py` recomputes the compact record `m111_results.json`. Figures `figures/fig1_all_bases_phase_and_bellman.png`, `figures/fig2_cantor_palindromes_pisot_power_law.png`, and `figures/fig3_3adic_singularity_healing.png` use that record.

For base $6$ omitting $1$, the shell sweep has no $L^\infty$ or $L^2$ resurgence up to $m=19$ ($524,288$ residues at the final level). For base $10$ omitting $7$, the corresponding limit of the sweep is $m=15$. The balanced test cases include the thin decimal alphabet $\{1,2\}$. In the multiplier-smooth census, $63,891$ of $65,536$ inputs descend in $32$ steps for $b=12$, digits $\{0,1\}$, including the zero input in the denominator ($97.49\%$). The exact exponent lies in $[0.884228217395,0.884228217396]$. For base $6$ with digits $\{1,2,3,5\}$ under $T_3$, the limit exponent lies in $[0.919720789148,0.919720789149]$. For decimal $\{0,2,4,6,8,1\}$ under $T_5$, it lies in $[1.048455006504,1.048455006505]$.

### Classification by base

| Ensemble | 3x+1 | 5x+1 | Further conclusions |
| --- | --- | --- | --- |
| Odd base, any alphabet of size at least two | Linear-time descent | Linear-time expansion | Polylog minima above the entropy threshold |
| Base 4 omit one | R=3,4, beta 0.029855 | M=6, beta 0.0194835 | Finite certificates |
| Base 6 omit one | Fair-parity exponent | Fair-parity exponent | Square-integrable density |
| Base 8 omit one | R=1, mean at most 3/5 | R=2, mean at least 65/147 | Finite certificates |
| Decimal omit one | Fair-parity exponent | Fair-parity exponent | Continuous Wiener density and polylog minima |
| Decimal omit two | Fair-parity exponent | Fair-parity exponent | Square-integrable density |
| Singly even base at least 14, omit one | Fair-parity exponent | Fair-parity exponent | Continuous Wiener density and polylog minima |
| Doubly even base at least 12, omit one | R=1, mean at most 3/5 | R=1, mean at least 4/9 | Finite certificates and polylog minima |

![Dyadic shell energy and even-base orbit shifts. Filled circles show finite certificate bounds for bases 4 and 8. Open diamonds show the fair-parity shifts for base 6 and the two decimal ensembles using the outward exponent brackets.](supplement/figures/fig1_all_bases_phase_and_bellman.png)

### Linear-time power laws

The table entries are lower bounds on the exponent shift and $K$ is the number of independent blocks in the Hölder bound. For each row the strict rational test is $\delta-\rho\log_2 Q>0$ with an outward bracket. The bound on $\beta$ allows for the affine term and incomplete blocks. In the paired ternary rows the entropy margins are at least $0.000773589629$ and $0.000576683245$, with relative exceptional exponents at least $0.000029009611$ and $0.000018536247$. The one-step descent threshold is $N_0=589$ with $S(589)=39$. The paired threshold is $N_0=326$ with $S(326)=41$. For the paired base-five rows the margins are at least $0.000639568186$ and $0.000558308992$, with exceptional exponents at least $0.000007994602$ and $0.000005981882$. The pair mask grid uses $2,688$ exact checks. The $312$ Pell, Zeckendorf and Padovan injectivity blocks are recorded in the supplement. The baseline ternary descent exception exponent is at least $0.000028226422$. At $K=12$, the paired ternary expansion shift is already at least $0.006847965344$. The entropy-gap targets of the baseline and paired grids are $1/1000$ and $1/2000$, respectively. For $\mathcal Z_3(14)$ the TV modulo $16$ is $1/2$ at time zero and $1/16$ after one halving.

| Ensemble | Packing | K (3) | Threshold (3) | Descent shift | K (5) | Threshold (5) | Expansion shift |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ternary Cantor | Single | 22 | 27/50 | 0.005895828393 | 25 | 47/100 | 0.003287023365 |
| Base 5, digits 0 and 1 | Single | 66 | 27/50 | 0.001965276131 | 74 | 47/100 | 0.001110480866 |
| Ternary palindromic Cantor | Single | 750 | 53/100 | 0.000047990962 | 750 | 47/100 | 0.000027391861 |
| Pell | Single | 39 | 53/100 | 0.001845806245 | 48 | 12/25 | 0.001073676426 |
| Sparse Zeckendorf | Single | 66 | 53/100 | 0.001090703690 | 81 | 12/25 | 0.000636252697 |
| Sparse Padovan | Single | 188 | 53/100 | 0.000191453307 | 188 | 47/100 | 0.000109276042 |
| Ternary Cantor | Paired | 12 | 53/100 | 0.011997740596 | 14 | 12/25 | 0.007362352642 |
| Base 5, digits 0 and 1 | Paired | 36 | 53/100 | 0.003999246865 | 42 | 12/25 | 0.002454117547 |

![Certified orbit exponent shifts for the two multipliers. The paired-wrap estimates improve both odd-base digit examples.](supplement/figures/fig2_cantor_palindromes_pisot_power_law.png)

### Ternary residue laws

For the ternary Cantor sample of digit length twelve, the source input uses all digit strings, and the output subset conditions the washed-out input to be odd. The initial column uses Haar as the reference and the final column uses the Syracuse law at the indicated depth. For the Pisot census, the reference in both columns is the twelve-shortcut-step law on independent Haar residues modulo $2^{12}$ and $3^M$. Enumerating the input modulo $2^{12}3^M$ constructs this law exactly. Changing a representative by $2^{12}3^M h$ preserves the twelve-bit record and changes the final iterate by $3^{B_{12}}3^M h$. The integer inputs likewise undergo twelve shortcut steps. The supplement separately compares twelve actual accelerated Syracuse iterates with the geometric-gap target. It starts each positive integer at its odd part. At depth $M\le3$, the target after twelve accelerated steps is the law from the last $M$ independent gaps, since every term carrying $3^M$ vanishes. These accelerated comparisons and the shortcut comparisons use their respective target laws. Ratios of the latter distances range from about $14.2$ to about $1489$. The table keeps the exact fractions.

| Ensemble | Depth | Target | Initial TV | Final TV |
| --- | --- | --- | --- | --- |
| Ternary Cantor | 1 | Haar then Syracuse | 1/3 | 5/6144 |
| Ternary Cantor | 2 | Haar then Syracuse | 5/9 | 613/129024 |
| Ternary Cantor | 3 | Haar then Syracuse | 19/27 | 2161615/178956288 |
| Ternary Cantor | 4 | Haar then Syracuse | 65/81 | 1580049521919839035/36893488147419101184 |
| Pell | 1 | Twelve-shortcut-step target | 4097/12288 | 11/49152 |
| Pell | 2 | Twelve-shortcut-step target | 33929/73728 | 257/49152 |
| Pell | 3 | Twelve-shortcut-step target | 4015/8192 | 5279/442368 |
| Sparse Zeckendorf | 1 | Twelve-shortcut-step target | 4159/12288 | 7/768 |
| Sparse Zeckendorf | 2 | Twelve-shortcut-step target | 4195/9216 | 2095/147456 |
| Sparse Zeckendorf | 3 | Twelve-shortcut-step target | 4005/8192 | 2531/73728 |
| Sparse Padovan | 1 | Twelve-shortcut-step target | 4091/12288 | 283/49152 |
| Sparse Padovan | 2 | Twelve-shortcut-step target | 265/576 | 1195/147456 |
| Sparse Padovan | 3 | Twelve-shortcut-step target | 8059/16384 | 5545/442368 |

![Ternary Cantor residue distances and exact twelve-shortcut-step target comparisons for the three Pisot ensembles.](supplement/figures/fig3_3adic_singularity_healing.png)

### Square-integrable digit laws and fair-parity exponents

The energy bounds use the polynomial shell induction. The finite rows replay every alphabet with dyadic counts and continuum enclosures. For balanced decimal pairs the density is exactly Haar. In the universal row the bounds apply to every singly even base at least fourteen.

| Ensemble | Balanced (energy 1) | Unbalanced | Initial level | Shell exponent | Unbalanced energy ceiling |
| --- | --- | --- | --- | --- | --- |
| Base 6 omit 1 | 0 | 6 | 14 | 13/10 | 53/50 |
| Base 10 omit 1 | 0 | 10 | 10 | 3 | 203/200 |
| Base 10 omit 2 | 25 | 20 | 12 | 3/2 | 23/20 |
| Singly even base at least 14, omit 1 | 0 | All | 5 | 2 | 11/10 |

The following outward brackets enclose the exact time-$N$ orbit exponent under the indicated multiplier for the alphabets of Theorem 1.

| Base | Multiplier | Fair-parity orbit exponent |
| --- | --- | --- |
| 6 | 3 | [0.919720789148, 0.919720789149] |
| 6 | 5 | [1.062269393617, 1.062269393618] |
| 10 | 3 | [0.937530631695, 0.937530631696] |
| 10 | 5 | [1.048455006504, 1.048455006505] |
| 14 | 3 | [0.945495296895, 0.945495296896] |
| 14 | 5 | [1.042277132218, 1.042277132219] |

### Wiener-algebra densities and two-sided cylinder bounds

The norm ceilings apply to the limiting density and bound the normalized masses of every finite cylinder. The lower bounds follow from subtracting the total nonconstant Fourier mass from one.

| Ensemble | Wiener shell exponent | Restart cutoff | Norm and cylinder ceiling | Cylinder floor |
| --- | --- | --- | --- | --- |
| Base 10 omit 0 or 9 | 3/2 | 160 | 29/25 | 21/25 |
| Base 10 omit 1 or 8 | 3/2 | 180 | 59/50 | 41/50 |
| Base 10 omit 2 or 7 | 13/10 | 260 | 243/200 | 157/200 |
| Base 10 omit 3 or 6 | 12/11 | 260 | 61/50 | 39/50 |
| Base 10 omit 4 or 5 | 11/10 | 180 | 237/200 | 163/200 |
| Base 14 omit 1 | 3/2 | 40 | 57/50 | 43/50 |
| Base 18 omit 1 | 3/2 | 40 | 138/125 | 112/125 |
| Base 22 omit 1 | 3/2 | 40 | 543/500 | 457/500 |
| Singly even base at least 26, omit 1 | 3/2 | 40 | 59/50 | 41/50 |

| Uniform scope | Cylinder floor | Cylinder ceiling |
| --- | --- | --- |
| All singly even single omissions from base 10 | 39/50 | 61/50 |
| Singly even single omissions from base 26 | 41/50 | 59/50 |

The finite cylinder cross-check uses exact integer residue counts against the corresponding reflection-class bounds. Across the two tested alphabets it checks all residues at each positive level through the indicated final level.

| Cylinder census | Final level | Residues checked | Final minimum (rounded) | Final maximum (rounded) |
| --- | --- | --- | --- | --- |
| Base 10 omit 7 | 12 | 8,190 | 0.818204 | 1.142775 |
| Base 10 omit 0 | 10 | 2,046 | 0.887037 | 1.141346 |
| Total |  | 10,236 |  |  |

### Restart constants

| Odd fraction threshold | Clock gain | Time factor | Error ceiling |
| --- | --- | --- | --- |
| 629/1000 | 3/2000 | 668 | 463,008 |

The decimal and base-eleven entropy gaps, and the prefactors for the relative exception bound in Corollary 2.1, are as follows.

| Single omission | Entropy gap | Usable lower bound | Exception prefactor |
| --- | --- | --- | --- |
| Base 10 | [0.002805683630, 0.002805683631] | 139/50000 | 7,460,091,757,764 |
| Base 11 | [0.008815741980, 0.008815741981] | 879/100000 | 8,288,990,841,960 |

In an illustrative decimal check with digit seven omitted, all 1,000 of 1,000 distinct fifteen-digit inputs reached at most 2,482 within 500 shortcut steps. The largest first-hit time was 478. The sample is a finite illustration of orbit minima.

### Open problems

1. Seek exponential off-origin decay of the squared and absolute lift sums $\widetilde\Psi_M$ and $\widetilde\Phi_M^{(1)}$ at $\alpha=1/2$ and on nonzero dyadic grids. The bounds at $1/2$ would strengthen the polynomial shell estimates to exponential decay, since the final factor there is fixed by digit parity. For an input of $M$ digits, let $E_{M,M+S_2}$ be the squared density norm modulo $2^{M+S_2}$. Grouping the finite Fourier product by its frequency residue modulo $2^{S_2}$ gives $E_{M,M+S_2}=\sum_{a<2^{S_2}}\widetilde\Psi_M(a/2^{S_2})$. A bound $C\gamma^M$ uniform over the nonzero points of a grid gives convergence to $E_\infty$ whenever $2^{S_2}\gamma^M\to0$, since the zero term is $E_M$. Approaching the entropy ceiling $M\log_2 D$ would require sufficient decay on those growing grids, and could extend the Collatz estimates beyond time $N$. Another question is whether Wiener regularity extends to base-six single omissions and unbalanced decimal double omissions, and square-integrability to sparser alphabets such as decimal triple omissions.
2. Upgrade full TV convergence for the ternary Cantor ensemble from $S\asymp N/\log N$ to $S=cN$. The order $2^{S-2}$ of $3$ modulo $2^S$ for $S\ge3$ is exponentially large in $S$, avoiding the short-order Mersenne obstruction of [8].
3. Extend the exact fair-parity exponent to sparse non-multiplier-smooth alphabets, such as decimal $\{0,3\}$ under $3x+1$, and polylogarithmic minima to dimensions below $H_2(\log_3 2)$. The odd cofactor $k\ge3$ introduces extra denominators when shifting binary rounding windows, and the supplement gives a finite-horizon drift diagnostic for the sparse decimal example.

## References

[1] R. Terras, *A stopping time problem on the positive integers*. Acta Arithmetica 30 (1976), 241–252.

[2] C. J. Everett, *Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$*. Advances in Mathematics 25 (1977), 42–45.

[3] I. Korec, *A density estimate for the $3x+1$ problem*. Mathematica Slovaca 44 (1994), 85–89.

[4] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12.

[5] D. J. Bernstein and J. C. Lagarias, *The $3x+1$ conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169.

[6] J. Maynard, *Primes with restricted digits*. Inventiones Mathematicae 217 (2019), 127–218.

[7] W. D. Banks, D. N. Hart, and M. Sakata, *Almost all palindromes are composite*. Mathematical Research Letters 11 (2004), 853–868.

[8] F. R. K. Chung, P. Diaconis, and R. L. Graham, *Random walks arising in random number generation*. Annals of Probability 15 (1987), 1148–1165.

[9] S. Eberhard and P. P. Varjú, *Mixing time of the Chung–Diaconis–Graham random process*. Probability Theory and Related Fields 179 (2021), 317–344.

[10] T. Raptis, *On the intimate association between even binary palindromic words and the Collatz-Hailstone iterations*. arXiv:2408.00805 (2024).

[11] *Stopping Time on Thin and Biased Binary Hamming Strata for Generalized and Standard Collatz Maps*. `collatz_282` v1, r/collatz.

[12] *A Korec-type power descent on Cantor sets of integers: Collatz orbits of Moser–de Bruijn numbers from a Bellman drift certificate*. `collatz_288` v2, r/collatz.

[13] *Odd steps of Collatz orbits on 2-adic Cantor sets: a stationary-measure reduction of Korec's threshold and passage-time certificates*. `collatz_293` v3, r/collatz.

[14] *A speed criterion for the uniqueness of the stationary probability of the Collatz block chain on 2-adic Cantor sets, and Korec's threshold for spacings 2 to 6*. `collatz_296` v2, r/collatz.

[15] *The unique stationary law and the Korec exponent for Collatz orbits on periodic binary Cantor sets*. `collatz_297` v1, r/collatz.

[16] *Polylogarithmic Collatz minima on each periodic missing-digit shell*. `collatz_298` v1, r/collatz.

[17] *The 3x+1 map forgets a digit bias: normal parity sequences for independent and Markov binary digits, and Korec's exponent on Hamming strata and on the integers without adjacent ones*. `collatz_301` v2, r/collatz.

[18] *Polylogarithmic minima of 3x+1 orbits for biased, irregular and Markov binary digits, and for every integer with re-drawn digits*. `collatz_302` v2, r/collatz.

[19] *Automaticity of saturated sets, ancestor sets, stopping times and forward-invariant sets of 3x±1 maps*. `collatz_64` v3, r/collatz.

[20] *Automatic certificates for divergent Collatz orbits in every base, and what they cannot see*. `collatz_66` v3, r/collatz.

[21] *Density and escape proportions for automatic sets under Collatz-type maps*. `collatz_75` v1, r/collatz.

[22] *Past-Horizon Adelic Equidistribution, Exact Aldous--Diaconis Gaussian Cutoff Profile, Prime-Iterate Laws, and Full-Lifetime Benford Discrepancy for the Collatz Map*. `collatz_389` v1, r/collatz.
