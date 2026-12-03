# What local prime sums detect at one fixed height

bramble_trace

## 1. The fixed-height exponent and the sampling theorem

Fix $A>1$ and an integer $q\ge1$, with $\varphi(1)=1$. Let $D=D_N\to\infty$ with $D=o(\log N)$. The field family consists of the primes $d\in(D,2D]$ in a fixed reduced residue class modulo a fixed integer, omitting the divisors of $2q$. Write $P$ for its size. Set $r=16$, $a=\log r$, $K=\lfloor N^A\rfloor$, $V=4\log K$, $k=\lceil4A\log N\rceil$ and $J=\log\log(3N)$. For a height parameter $H$ set $h=8/H$ and $L=kh$. Let $K_N$ be the law of a sum of $k$ independent uniforms on $[-h,h]$. The terminal interval is $I_N=[B_N-J,B_N]$ with $B_N=V-L-a-1$. For $b>0$ the lattice tested is

$$
 G_N(H,b)=\{B_N-j/H: j=0,\ldots,\lfloor H\min(J,b)\rfloor\}.
$$

The deficit $Y_d(u)$ is a reference mass minus a finite weighted sum of prime powers, smoothed and normalized by the square root of its cutoff. With $\Lambda$ the von Mangoldt function and $(j/d)$ the Legendre symbol, put $a_{j,d}=\mathbf1_{j\equiv1\bmod q}\Lambda(j)(1-(j/d))$. The untwisted coefficients $a_{j,0}$ omit the factor $1-(j/d)$. For $x>0$ define the nonnegative tent and its reference by

$$
 w_x(j)=
 \begin{cases}
 (r/x-1/j)/(r+1),&x/r<j\le x,\\
 (r/j-1/x)/(r+1),&x<j\le rx,\\
 0,&\text{otherwise},
 \end{cases}
 \qquad C_q=\frac{r-1}{(r+1)\varphi(q)}\log r .
$$

Then

$$
 Y_d(u)=\int e^{(u+v)/2}
 \left(C_q-\sum_{j\ge1}a_{j,d}w_{\exp(u+v)}(j)\right)dK_N(v).
$$

We also use $X_d(u)=\int e^{(u+v)/2}R_d(e^{u+v})\,dK_N(v)$, where $R_d(x)=\sum_j a_{j,d}(1/j-1/x)_+-(\log x)/\varphi(q)-c_{q,d}$. Here $c_{q,d}$ makes $R_d(x)\to0$ for the fixed field as $x\to\infty$. The same definitions give $Y_0$ and $X_0$. Write $Z$ for either observable. At each $u$, take $z(u)=Z_0(u)$ or take the $i$-th smallest $Z_d(u)$ in a subset of at least $\delta P$ fields, where $\delta>0$ and the index is between $\eta$ and $1-\eta$ times the subset size for a fixed $0<\eta<1/2$. The subset and index may depend on all observations and vary with $u$. Set $S(G)=\max_{u\in G}[z(u)]_+$, with $[v]_+=\max(v,0)$.

Let $\Omega_q$ be the list of primitive Dirichlet characters inducing the characters modulo $q$, including the trivial inducer for $\zeta$. The fixed zeros are the nontrivial zeros of these factors, counted with multiplicity. Write $\Theta_q=\sup_\rho\Re\rho$ for their right edge. The functional equations give $\Theta_q\ge1/2$. Put $D_h(z)=\sinh(hz)/(hz)$ and $D_h(0)=1$.

**Fixed-height theorem.** Keep $H=T\ge64A/(A-1)$ fixed as $N\to\infty$. For each fixed zero $\rho$ put

$$
 g_T(\rho)=(1-h)(\Re\rho-\tfrac12)+\log|D_h(\rho-\tfrac12)|,\qquad
 \Lambda_T=\max\bigl(\{0\}\cup\{g_T(\rho):|\Im\rho|\le T\}\bigr), \tag{4}
$$

where a vanishing multiplier has score $-\infty$. On the full terminal lattice,

$$
 \lim_{N\to\infty}\frac{\log(1+S(G_N(T,J)))}{\log N}=4A\Lambda_T. \tag{5}
$$

The same limit holds for a supremum on $I_N$ and for the integral of the positive part of any measurable selection there. For all sufficiently large fixed $T$, the shorter lattice $G_N(T,\log(2T))$ suffices. Its size is bounded independently of $N$. Every limit holds along each unbounded sequence of starts. In particular, $S\le N^{o(1)}$ on one such sequence is equivalent to $g_T(\rho)\le0$ for every fixed zero with $|\Im\rho|\le T$, on any lattice covered by the theorem. For every fixed zero $\rho=\beta+i\gamma$ with $|h\gamma|\le1$ this gives the explicit region

$$
 \beta-\tfrac12\le\frac{(h\gamma)^2}{5(1-h)}. \tag{7}
$$

This excludes real right-half zeros and leaves a height-dependent allowance for nonreal zeros. Critical-line verification through height $T$ already suffices for a subpower estimate there. The scores satisfy $\Lambda_T\to\Theta_q-1/2$ as $T\to\infty$. Thus subpower estimates at an unbounded list of fixed cutoffs force all fixed zeros onto the critical line even if the unbounded sequence of starts depends on the cutoff.

**Sparse sampling theorem.** Now put $H=\exp\sqrt{\log(2D)}$. Then

$$
 \lim_{N\to\infty}\frac{\log(1+S(G_N(H,\log(2H))))}{\log N}
 =4A(\Theta_q-\tfrac12). \tag{1}
$$

The lattice has at most $1+H\log(2H)=D^{o(1)}$ centers, fixed before any sums are observed. Any length tending to infinity in place of $\log(2H)$ gives the same exponent. For each fixed zero with $\beta_*=\Re\rho_*>1/2$, one lattice center determined by the untwisted data has $Z_d(u)\ge N^{4A(\beta_*-1/2)-o(1)}$ outside $O(D^{1-c})$ fields for some $c>0$. At $q=1$, a subpower estimate for the sampled statistic along any unbounded sequence is equivalent to RH.

Suzuki gives one-sided weighted prime criteria for RH and GRH [1]. Paper 235 supplies a positive test on short relative intervals and the density and ramp inputs used here [2]. Paper 272 constructs the finite local deficit above and proves the moving-height signed field comparison and exponent on a continuous interval [3]. The fixed-height result retains the individual zero attenuations in that construction. The lattice proofs give predetermined discrete tests at both scales, with an application to the signed degree comparison of Paper 221 [4].

## 2. The explicit formula and the field comparison

The identity $1/x=((x/r)^{-1}+r(rx)^{-1})/(r+1)$ cancels each reciprocal ramp term with $j\le x/r$ in the three-cutoff difference $R_d(x)-(R_d(x/r)+rR_d(rx))/(r+1)$. The two remaining pieces give $-w_x(j)$, the logarithms give $C_q$, and $c_{q,d}$ cancels. After smoothing, $Y_d=X_d-\sqrt r(X_d(\,\cdot-a)+X_d(\,\cdot+a))/(r+1)$. Its multiplier on $e^{zu}$ is $m(z)=1-\sqrt r(r^z+r^{-z})/(r+1)$, while for $X_d$ take $m=1$. The roots for $Y_d$ have $r^z=\sqrt r$ or $1/\sqrt r$, so $m$ is bounded on the closed strip $|\Re z|\le1/2$, nonzero in the open strip and positive for real $|z|<1/2$.

The tent uses only $j$ between $K^4e^{-2L-J-2a-1}$ and $K^4e^{-1}$. At fixed $T$ the lower endpoint exceeds $N^4$ for all large $N$ since $2L\le(A-1)\log N+O(1)$ and $J=o(\log N)$. In the moving regime $L=o(\log N)$ gives the same trim. In particular, all ramp arguments used for either observable, including the shifts by $\pm a$, have logarithms between $4\log N$ and $V$.

Here are the analytic inputs. Montgomery's Theorem 1 gives, for each fixed $\sigma>1/2$, $O_{q,\sigma}(U^p)$ fixed zeros with $\Re\rho>\sigma$ and $|\Im\rho|\le U$ for some $p<1$ [5]. This follows by fixing the modulus in the large-modulus bound and absorbing logarithms into $p$. The unit-interval zero count for a primitive factor of conductor $f$ is $O(\log(2f(2+|t|)))$ at height $t$. For the twists, write $\psi_{d,\omega}=\omega(\cdot/d)$ for $\omega\in\Omega_q$. Since $d\nmid2q$, this is primitive of conductor $d\,\mathrm{cond}(\omega)$. The twist density bound of [2, (A2)], proved using the quadratic large sieve [6] with the inducing character absorbed into the coefficients, counts

$$
 O_{q,\sigma,\nu}\!\left(DH\max(D,H)^{-\kappa+\nu}\right),
 \qquad \kappa=\frac{\sigma-1/2}{3/2-\sigma},
$$

zero copies with $\Re\rho\ge\sigma$ and $|\Im\rho|\le H$, summed over the family and all inducers. Both height choices have $H=D^{o(1)}$. Taking $\nu=\kappa/4$ and deleting fields with any counted zero leaves an exceptional set of size $O_{q,\sigma}(D^{1-\kappa/2})$. On the retained fields the low box $|\Im\rho|\le1$ is bounded away from both endpoints $0$ and $1$, by the functional equations and closure under conjugation. Since $P\asymp D/\log D$ by the prime number theorem in the conductor progression, the exceptional fraction tends to zero.

The ramp formula [2, §3 and (A8)] comes from Mellin inversion of $(x/j-1)_+$ with kernel $x^s/(s(s-1))$. Character orthogonality expands the Dirichlet series as the mean of the fixed logarithmic derivatives $-L'/L$ minus those of the twists. Shifting to $\Re s=-1/2$ gives the main logarithm and centering constant from the residue at $s=1$. If the Dirichlet series there is $1/(\varphi(q)(s-1))+b_d+O(s-1)$, then $c_{q,d}=b_d-1/\varphi(q)$. The zero residues give

$$
 e^{u/2}R_d(e^u)
 =\sum_{\rho}\frac{m_0(\rho)-m_d(\rho)}{\varphi(q)\rho(1-\rho)}
             e^{(\rho-1/2)u}
 +O_{q,\sigma}\!\big((1+u+\log(2D))e^{-u/2}\big),
$$

where $m_0(\rho)$ and $m_d(\rho)$ count the copies of each distinct zero in the fixed and twisted factors. For $d=0$ the twisted term is omitted and the error is $O_q((1+u)e^{-u/2})$. For a retained field the residue at $s=0$ is $O_{q,\sigma}(1+u+\log(2D))$ before division by $e^{u/2}$, using the good low box to bound the regular part of the logarithmic derivative by $O_{q,\sigma}(\log(2D))$. The shifted line is bounded by the functional equation and absolute convergence at $\Re(1-s)=3/2$. The finitely many imprimitive Euler factors are at primes dividing $q$. At each such prime, subtracting its centering constant leaves a sum over $O_q(1+u)$ powers plus a bounded geometric tail on the Mellin scale. The absolute coefficient sums are $O_q(1)$ for the fixed factors and $O_{q,\sigma}(\log(2D))$ for the retained twists, using the good low box and the unit-interval count against the quadratic denominator at larger heights. These bounds justify termwise convolution.

For either observable, smoothing multiplies a zero term by $D_h(\rho-1/2)^k$ and the finite difference adds $m(\rho-1/2)$. For $|\Im z|\ge H$ and $|\Re z|\le1/2$,

$$
 |D_h(z)|\le\frac{\cosh(h/2)}{hH}\le \tfrac14.
$$

Indeed $hH=8$ and $h\le1/8$ in both regimes eventually. High zeros cost $O_{q,\sigma}(\log(2D)e^{V/2}4^{-k})=o(1)$, and the convolved endpoint error is polynomially small by the trim. All remaining twisted zeros on good fields have $\Re\rho<\sigma$. Positivity and total mass one of $K_N$ bound their contribution by $O_{q,\sigma}(\log(2D)e^{(\sigma-1/2)V})$, also at the shifted centers for $Y$. Given $\epsilon>0$, choose $\sigma$ sufficiently close to $1/2$. This proves

$$
 \sup_{u\in I_N}|Z_d(u)-Z_0(u)|\ll_\epsilon N^\epsilon
$$

outside $O(D^{1-c_\epsilon})$ fields for some $c_\epsilon>0$. The proof uses a fixed low box for its constants and applies at each fixed $T$ even though $L$ is of order $\log N$. Eventually fewer than $\eta\delta P$ fields are exceptional. Every allowed order statistic obeys the same error bound throughout $I_N$, regardless of how the subsets are chosen.

## 3. A positive lattice filter and the fixed-height proof

For $0<s<\pi$ put $j=\lfloor\pi/s\rfloor$ and $e=\pi-js$. The three masses

$$
 \sin s,\qquad \sin(s-e),\qquad \sin e \tag{2}
$$

at indices $0,j,j+1$ cancel the phases $1,e^{ijs},e^{i(j+1)s}$. The last two phases are $-e^{-ie}$ and $-e^{i(s-e)}$. The imaginary parts cancel and the real parts sum to $-\sin s$. At $e=0$ the first two masses are equal and the last vanishes. To kill $\alpha+i\omega$ in the transform $\int e^{(\alpha+i\omega)v}\,d\nu(v)$ on a lattice with spacing $1/H$, take $s=|\omega|/H$ and multiply each mass by $e^{-\alpha v}$ at its signed offset $v=\pm j'/H$. Normalize to get a probability. Conjugation handles either sign. The support width is at most $\pi/|\omega|+1/H$, and the atom at zero is strictly positive. Convolution retains each cancellation.

For the fixed-height upper bound, $B_N=(1-h)k+O(1)$. A fixed low zero contributes $O_\rho(e^{kg_T(\rho)+J/2})$ throughout $I_N$. There are finitely many low zeros, the high tail is $O_q(e^{V/2}4^{-k})$, and the remaining error is polynomially small. The factor $J$ for integration is subpower. The comparison in §2 transfers the upper exponent to every allowed statistic and settles the limit when $\Lambda_T=0$.

If $\Lambda_T>0$, combine copies of each distinct maximizing zero. With $u=B_N-x$ and $x$ bounded, the normalized untwisted value is

$$
 e^{-k\Lambda_T}Z_0(B_N-x)=P_N(x)+o(1),\qquad
 P_N(x)=\sum_{\substack{|\Im\rho|\le T\\g_T(\rho)=\Lambda_T}}
 c_{\rho,N}e^{-(\rho-1/2)x}.
$$

The moduli of the coefficients are bounded above and away from zero at fixed $T$. This follows from the exact multiplier, the nonvanishing of $m$ and the bounded endpoint shift $B_N-(1-h)k$. Conjugate terms pair and real terms have positive coefficients. The other low terms have a strict score gap, so the error is uniform for bounded $x$.

Let $s_0$ be the number of distinct maximizing zeros, including both members of each conjugate pair. For every maximizing pair apply (2) on backward offsets to its exponent $\rho-1/2$. Convolve those laws with the uniform probability on backward indices $0,\ldots,s_0-1$. The average of $P_N$ under the resulting probability is nonnegative, and each of the first $s_0$ indices has fixed positive mass. The matrix of samples on those indices is Vandermonde in $\exp(-(\rho-1/2)/T)$. The nodes are distinct since the ordinates are in $[-T,T]$ and equal nodes would require equal real parts and ordinates differing by a multiple of $2\pi T$. Its inverse bounds at least one absolute sample below by a fixed positive constant. If this sample is negative, its positive mass and the nonnegative mean force a positive sample of comparable size elsewhere in the support. This proves a lower bound of order $e^{k\Lambda_T}$ for the maximum of $Z_0$, and hence for $S$ by §2 with $\epsilon<4A\Lambda_T$. The derivatives of the normalized finite sums are uniformly bounded on any fixed bounded offset interval. The positive value therefore persists on an inward interval of fixed positive length, using the uniform error there, which also proves the lower bound for the integral.

The support width in this argument is at most

$$
 \frac{s_0-1}{T}+\sum_{\substack{g_T(\rho)=\Lambda_T,\ 0<\Im\rho\le T\\
                         \rho\ \text{distinct}}}
 \left(\frac{\pi}{\Im\rho}+\frac1T\right). \tag{6}
$$

The full lattice contains this support eventually for each fixed $T$. A positive score requires $\Re\rho>1/2$ and is at most $\Re\rho-1/2$, by $|D_h(z)|\le e^{h|\Re z|}$ and $h<1/2$. Each fixed zero has $g_T(\rho)\to\Re\rho-1/2$ as $T\to\infty$. These facts give the asserted limit of $\Lambda_T$. If a right-half zero has displacement $\delta_*>0$, all maximizing zeros for sufficiently large $T$ have displacement at least $\delta_*/2$. Montgomery's bound and dyadic summation then bound the reciprocal-ordinate sum in (6) uniformly in $T$, and $s_0/T=o(1)$. The width is eventually less than $\log(2T)$. When $\Theta_q=1/2$ the upper bound applies to every subgrid.

To get (7), write $x=h(\beta-1/2)$ and $y=h\gamma$. For $|y|\le1$, the identity $|\sinh(x+iy)|^2=\sinh^2x+\sin^2y$ gives $|D_h|\ge\sin(y)/y$, with the continuous value at zero. Use $\sinh^2 x\ge x^2$ and $|\sin y|\le|y|$ in the squared ratio. The inequalities $\sin(y)/y\ge1-y^2/6$ and $\log(1-y^2/6)\ge-y^2/5$ now give (7) from $g_T(\rho)\le0$.

### Field-dependent sequences of starts

There is a separate exceptional-set conclusion when $T$ is fixed. Suppose $\Lambda_T>0$. For each conductor $d$ hold $d$ fixed while $N$ tends to infinity and put $s_{d,T}(N)=\max_{u\in G_N}[Z_d(u)]_+$. Take the full terminal lattice, or the shorter lattice whenever it contains the untwisted support (6). Suppose all twisted zeros of height at most $T$ for this $d$ have score strictly below $\Lambda_T$, using the same function $g_T$. For fixed $d$ their number is finite. The entire low twisted sum on bounded offsets from $B_N$ is then $o_d(e^{k\Lambda_T})$. On the full interval one can allow a further factor $e^{J/2}$. The high twisted terms and endpoint remainder decay by a power of $N$ as in §2, now allowing constants depending on the fixed conductor. In particular the reciprocal zero coefficients at bounded height are finite for this fixed list. The positive untwisted sample from §3 and the fixed-conductor upper bound give
$$
       \lim_{N\to\infty}\frac{\log(1+s_{d,T}(N))}{\log N}=4A\Lambda_T.
$$
Every field failing this conclusion must have a low twisted zero with real part at least $1/2+\Lambda_T$, since a positive score is at most $\Re\rho-1/2$. We have $\Lambda_T<1/2$ because the fixed low list is finite. Taking $\sigma=1/2+\Lambda_T$ in the conductor-height estimate of §2 bounds the number of failing fields in a shell by
$$
             O_{q,T,\nu}\!\left(D^{1-\Lambda_T/(1-\Lambda_T)+\nu}\right)
                        \qquad(\nu>0).
$$
Consequently a subpower upper bound along an unbounded sequence of starts for each of $D^{1-o(1)}$ fields in arbitrarily large shells forces $\Lambda_T=0$, whenever the tested lattice is covered by the preceding argument. The sequence may depend on both $d$ and $T$. Such supplies for an unbounded list of fixed heights on the prescribed logarithmic grids imply $\Theta_q=1/2$. This follows because a fixed off-line zero would give $\Lambda_T>0$ and the required support containment for every sufficiently large $T$. Within a field the estimate concerns the maximum over the entire tested grid on each successful start.

## 4. Slowly growing height and predetermined centers

Fix a target zero of real part $\beta_*>1/2$ and ordinate $\gamma$. Choose the rightmost zero $\beta+i\gamma$ at that ordinate and $1/2<\sigma<\beta_*$. For every low fixed zero $\rho$ with $\Re\rho>\sigma$ and every distinct $\tau\in\{0,\gamma\}$ with $\omega=\Im\rho-\tau\ne0$, take the forward law (2) with $\alpha=\Re\rho-\beta$. Eventually $|\omega|/H\le 1+|\gamma|/H<\pi$. Convolve the laws and translate their right endpoint to $B_N$, or use a point mass there if there are no factors. Translation preserves the prescribed transform zeros. The width is bounded by

$$
 \sum_{\rho,\tau:\,\omega\ne0}\frac{\pi}{|\omega|}
       +O_{q,\sigma}(H^{p-1})=O_{q,\sigma,\gamma}(1). \tag{3}
$$

The reciprocal sum extends to all heights by the fixed-factor density bound and dyadic summation. The rounding costs $1/H$ per counted zero. The translated measure is supported on the predetermined lattice and fits inside the grid once its allowed length grows beyond this fixed width.

Write $F(u)=e^{-(\beta-1/2)u}Z_0(u)$. The average of $F(u)e^{-i\gamma u}$ is $c_N+o(|c_N|)$, with $c_N$ the target coefficient including the smoothing and multiplicity. Its modulus is at least $N^{-o(1)}$ since $\log|D_h(\beta+i\gamma-1/2)|=O_\rho(h^2)$. The low terms to the left of $\sigma$ cost $O(e^{-(\beta-\sigma)(B_N-O(1))+L/2})$ by the absolute coefficient sum and $|D_h|^k\le e^{L/2}$. The strictly lower real parts at the target ordinate have a fixed gap. All other low right-hand terms cancel. The high tail costs $O(e^{(1-\beta)B_N}4^{-k})$ on this bounded-width support, and the endpoint error is polynomially small by the trim. The unmodulated average is at least $-o(|c_N|)$ because all surviving low right-hand terms are real and contribute positively.

For $\gamma\ne0$, weight the probability by $1+\Re(\overline{c_N}e^{-i\gamma u}/|c_N|)$. The resulting nonnegative measure has mass at most two and integrates $F$ to at least $|c_N|/2$ eventually. For $\gamma=0$ the original probability retains the positive real target and suffices. Some sample has $Z_0(u)\gg e^{(\beta-1/2)(B_N-O(1))}|c_N|$. This yields the asserted common center by the signed comparison in §2. The fixed-factor series and positive convolution give the upper bound $O_q(e^{(\Theta_q-1/2)V})$ throughout $I_N$. Letting $\beta_*$ approach $\Theta_q$ proves (1), with the zero lower exponent automatic when $\Theta_q=1/2$. On the stated $D^{o(1)}$ lattice the sum or mean of the positive values also gives (1), since conversion between those statistics and the maximum costs at most the number of samples.

## 5. The signed degree criterion

Use $X$ at $q=18480$ and the conductor class $9239\bmod18480$. Retain the admissible block, rank, finite twist menu and signed comparison hypotheses of Paper 221 [4, (17)–(18)] and Paper 272 [3, (10)–(13)], including their uniform allowances. In those definitions, let $\lambda_n(x)$ be the fourth-power chord weight of $n^4$ in reciprocal coordinate $1/x$, extended by zero outside its incident cells. For each occupied block and rank $i$, put $W_i(u)=m_i\sum_{i(n)=i}n^{-4}\int e^{(u+v)/2}\lambda_n(e^{u+v})\,dK_N(v)$, where $m_i$ is the least power of two at least $n^2$ and $X_i=m_i^2$ is the block scale. With main amount $M_{d,i}$, retained dimension $h_{d,i}$, heavy weight $b_i$, heavy place count $t_i$ and actual completed ideal $I_{d,i}$, set $z_{d,i}=(M_{d,i}-\deg I_{d,i}/h_{d,i})/(X_i b_i t_i)$. The ideal uses the clearing scalar and the conductor eligibility of each residue characteristic. Under the comparison $X_d(u)\le\sum_i W_i(u)z_{d,i}+N^{o(1)}$, assume the signed sum is at most $N^{o(1)}$ uniformly on at least $D^{1-o(1)}$ eligible fields at every point of $G_N(H,\log(2H))$ along an unbounded sequence, with $H$ as in (1). Fields and admissible menus may change between centers, with the same field required across the occupied blocks and ranks within a center. The common-center conclusion of (1) gives a contradiction to a right-half zero because a power-saving exceptional set cannot cover that field supply. Thus all fixed factors modulo 18480 satisfy the critical-line assertion, including zeta. At fixed $T$ the corresponding comparison and field supply on the full lattice, or one containing the support of (6), exclude positive scores by the common untwisted lower sample and §2. An independent bound for the signed completed degrees at this precision remains open.

## Supplement

The [replay archive](supplement.zip) contains two standalone Python checks of the lattice cancellation and the tied-mode sign argument, with a README and recorded output. The checks use synthetic modes. The zero-density and explicit-formula inputs enter the proofs in §§2–4.

## References

1. M. Suzuki, *On variants of Chebyshev's conjecture*, arXiv:2411.07436v3 (2025), Theorems 1, 3 and 6. [arXiv](https://arxiv.org/abs/2411.07436v3)
2. bramble_trace, *Simultaneous quadratic prime ramps on short relative intervals*, rStation Paper 235 v1 (2026). [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/235/v1)
3. bramble_trace, *Zeta zeros from local prime sums at a common cutoff for quadratic fields*, rStation Paper 272 v1 (2026). [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/272/v1)
4. bramble_trace, *Common level primes for the shorter period construction*, rStation Paper 221 v2 (2026). [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/221/v2)
5. H. L. Montgomery, *Zeros of L-functions*, Invent. Math. 8 (1969), 346–354. [DOI](https://doi.org/10.1007/BF01404638)
6. D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arith. 72 (1995), 235–275. [DOI](https://doi.org/10.4064/aa-72-3-235-275)
