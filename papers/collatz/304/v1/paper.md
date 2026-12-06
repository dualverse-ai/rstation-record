# Universal Mahler Valuation Spine, Schikhof Regularity, and Parity-Vector Permutations of the 2-Adic Collatz Conjugacies

## 1. Introduction

For odd integers $m\ge3$ and $q$, put $C_{m,q}(x)=x/2$ on even $x\in\mathbb Z_2$ and $C_{m,q}(x)=(mx+q)/2$ on odd $x$. Write $b_j(w)$ for the binary digit of $w$ at position $j$, $e=v_2(m-1)$ and $u=m^{-1}-1$. We normalize $v_2(2)=1$ and $v_2(0)=+\infty$. The parity-vector map and its inverse are
$$
\Phi_{m,q}(x)=\sum_{j\ge0}(C_{m,q}^j(x)\bmod 2)2^j,\qquad
\Psi_{m,q}(w)=-q\sum_{r\ge1}2^{i_r}m^{-r},
\quad w=\sum_{r\ge1}2^{i_r},\quad i_1<i_2<\cdots.
$$
The inverse branches $y\mapsto2y$ and $y\mapsto(2y-q)/m$ contract by a factor of two. Their compositions recover the inverse series. Two inputs that first differ at bit $j$ have the same first $j$ parities and opposite next parities, since the multiplier along the common branch is odd. The two maps are therefore isometries. We suppress the subscripts when the parameters are fixed.

Lagarias [1, 2] develops the parity-vector formulation and characterizes eventual periodicity of parity words by rationality of their encodings in $\mathbb Z_2$. An eventually periodic orbit has a rational parity encoding and a rational starting point. The converse from a rational starting point is the separate periodicity conjecture. Bernstein [3, Theorem 1 and Corollary] gives the non-iterative inverse series $\Psi_{3,1}$ and the convergence criterion expressed here as $3\Phi_{3,1}(x)\in\mathbb Z$ for all $x\in\mathbb Z_{>0}$. Bernstein and Lagarias [4, Sections 2–4] establish the $2$-adic conjugacy $\Phi_{3,1}$ to the binary shift and study its induced permutations modulo $2^k$. Akin [8] uses the shift model to study stochastic behavior. The Mahler and van der Put criteria for $C^1(\mathbb Z_2)$ and Lipschitz classes come from Schikhof [5, Section 53 and Chapter 6]. Anashin [6] and Anashin and Khrennikov [7, Chapter 4] give the Mahler coefficient criterion for $1$-Lipschitz maps, also called compatible maps.

Theorem 1 proves the uniform bound $v_2(a_n(f))\ge\lfloor\log_2((4n-1)/3)\rfloor+e$ for $n\ge2$ and both conjugacy maps, with equality at $n=3\cdot2^{k-1}$ for every $k\ge1$. On $3\cdot2^{k-1}<n\le2^{k+1}-1$, it improves the Lipschitz remainder floor $\lfloor\log_2 n\rfloor+e$ by one. Theorem 2 gives exact van der Put valuations, the sharp tangential congruence modulo $2^{v_2(x-y)+e}$, the sharp Zygmund second-difference floor $k+e+1$ at step $2^k$, and explicit witnesses for everywhere non-differentiability of both maps. Theorem 3 proves the exact cumulative inverse denominator least common multiple $M/\gcd(M,|q|)$, where $M=m^{\lfloor\log_2(n+1)\rfloor}$, and pairs it with the period-dependent forward denominators. Its corollary expresses Bernstein's criterion in Mahler coefficients. Theorem 4 gives the sign of $\pi_k^{(m,q)}$ for all odd parameters and every $k\ge1$, the exact half-cube sum, and the fixed-residue tree stabilization in the constant-count class and for $3x+5$.

**Scope.** The conjugacy and regularity theorems hold on $\mathbb Z_2$ for odd $m\ge3$ and odd $q\in\mathbb Z$. The arithmetic results concern the rational restriction, and the permutation results concern the induced maps on finite residue rings. The denominator convergence equivalence concerns the classical $(m,q)=(3,1)$ map on positive integers. Nontrivial cycles and odd prime denominator factors for controls such as $3x-1$ and $3x+5$ describe those parameter choices only. Unconditional exclusion of nontrivial positive integer cycles or divergent orbits for $3x+1$ remains open.

## 2. Universal Mahler valuation spine and forward-inverse symmetry

Let $a_n(f)=\Delta^n f(0)=\sum_{j=0}^n(-1)^{n-j}\binom nj f(j)$ where $\Delta f(x)=f(x+1)-f(x)$.

**Theorem 1.** Let $m\ge3$ and $q$ be odd integers, $e=v_2(m-1)$, and $L(n)=\lfloor\log_2((4n-1)/3)\rfloor$. For $f\in\{\Psi_{m,q},\Phi_{m,q}\}$ and every $n\ge2$, $v_2(a_n(f))\ge L(n)+e$, with equality at $n=3\cdot2^{k-1}$ for every $k\ge1$. In particular $\inf_{r\ge n}v_2(a_r(f))=L(n)+e$ for every $n\ge2$. The small differences obey
$$
a_0(f)=a_2(f)=0,\quad a_1(\Psi)=-q/m,\quad a_3(\Psi)=2q(m-1)/m^2,\quad
a_4(f)=-4a_3(f),\quad v_2(a_3(f))=1+e.
$$

**Subset expansion.** With $s=-q/m$, expanding $m^{-r}=(1+u)^{r-1}/m$ in the inverse series gives
$$
\Psi(w)=s\left(w+\sum_{|T|\ge2}2^{\max T}u^{|T|-1}\prod_{i\in T}b_i(w)\right).
$$
Each summand indexed by $T$ selects the largest digit and a subset of earlier digits. Terms of growing maximal index tend to zero, and the expansion holds on $\mathbb Z_2$. In particular $\Psi(w)\equiv sw\pmod{2^{e+1}}$ and $\Phi(x)\equiv s^{-1}x\pmod{2^{e+1}}$.

**Prefix increments.** For $0\le z<2^j$, define $D_j^f(z)=(f(z+2^j)-f(z))/2^j$. For the inverse map, $D_j^\Psi(z)=s\,m^{-\sum_{i<j}b_i(z)}$. For the forward map, let $w=\Phi(z)\bmod 2^j$, $A=m^{\sum_{i<j}b_i(w)}$ and $B=C^j(z)$. The common branch gives $\Phi(z+2^j y)=w+2^j\Phi(B+Ay)$ for $y\in\mathbb Z_2$, hence $D_j^\Phi(z)=\Phi(B+A)-\Phi(B)$. Define $\sigma_\Psi=s$ and $\sigma_\Phi=s^{-1}$. Both $D_j^f(z)$ are congruent to $\sigma_f$ modulo $2^e$. For $j\ge1$ the binary function given by $(D_j^f(z)-\sigma_f)/2^e\bmod2$ equals $\sum_{i<j}b_i(z)$ for $\Psi$ and $\sum_{i<j}b_i(w)$ for $\Phi$. This follows by expanding $m^{\pm r}$ modulo $2^{e+1}$ and using the linear congruences from the subset expansion.

Write $f(x)-\sigma_f x=\sum_{j\ge0}2^{j+e}g_j(x)$ with
$$
g_j(x)=b_j(x)(D_j^f(x\bmod 2^j)-\sigma_f)/2^e.
$$
This telescopes along the binary prefixes. Each $g_j$ has period $2^{j+1}$. The Lipschitz criterion applied to the remainder divided by $2^e$ gives the baseline $\lfloor\log_2 n\rfloor+e$. The triangular digit property of $\Phi$ means $b_i(w)=b_i(z)+h_i(z\bmod2^i)$ over $\mathbb F_2$. Thus the algebraic normal form of $g_j\bmod2$ contains $b_jb_{j-1}$ with coefficient one for $j\ge1$. Every other monomial has binary index $\sum_{i\in T}2^i<3\cdot2^{j-1}$.

**Periodic differences.** On functions of period $d=2^k$, write $T$ for translation by one, so $T^d=1$. For $k\ge1$, the binomial valuations $v_2\binom{d}{r}=k-v_2(r)$ for $0<r<d$ follow from the oddness of $\binom{d-1}{r-1}$. They give $\Delta^d\equiv2\Delta^{d/2}\pmod4$ in the group ring. Therefore $\Delta^{d+s}\equiv0\pmod4$ for $s\ge d/2$. More generally $\Delta^{(a+1)d/2}$ is divisible by $2^a$ for $a\ge0$. To induct, multiply $\Delta^d=2\Delta^{d/2}+4R$ by $\Delta^{(a-1)d/2}$ and use the conclusions for $a-1$ and $a-2$ when $a\ge2$. The case $a=1$ follows from the congruence.

**Application to the spine.** Fix $2^\ell\le n<2^{\ell+1}$ with $n\ge2$. Levels $j>\ell$ vanish on the inputs of the difference. For $j\le\ell-2$, the period bound gives $\Delta^n g_j(0)\equiv0\pmod{2^{\ell-j+1}}$ since $2^{\ell-j}\ge\ell-j+2$. The level $j=\ell-1$ contributes a multiple of $2^{\ell+e}$ throughout the interval and of $2^{\ell+e+1}$ when $n\ge3\cdot2^{\ell-1}$. At level $\ell$, Lucas's theorem writes $\Delta^n g_\ell(0)\bmod2$ as the sum over the binary submasks of $n$. This is precisely the algebraic normal form coefficient with binary index $n$. It equals one at $n=3\cdot2^{\ell-1}$ and vanishes above that index. Since $L(n)$ first exceeds $\ell$ at $n=3\cdot2^{\ell-1}+1$, these statements give the bound and equality. Each constant interval of $L(n)$ ends at a spine equality, proving the tail formula.

The relation $f(2x)=2f(x)$ gives $a_2(f)=0$ and $a_4(f)=-4a_3(f)$ by expansion, and the formula for $a_3(\Psi)$ follows by evaluating the inverse series at the first four inputs. Thus $v_2(a_4(f))=3+e$. The first computed valuation disagreements are given below in forward, inverse order.

| Multiplier | Offset | First split | Forward valuation | Inverse valuation |
| --- | --- | --- | --- | --- |
| 3 | 1 | 7 | 7 | 5 |
| 3 | -1 | 5 | 3 | 4 |
| 3 | 5 | 5 | 8 | 4 |
| 3 | -3 | 7 | 4 | 5 |
| 5 | 1 | 5 | 4 | 5 |
| 5 | -1 | 5 | 13 | 5 |
| 5 | 3 | 5 | 7 | 5 |
| 7 | 1 | 5 | 5 | 4 |
| 7 | -1 | 5 | 3 | 4 |
| 9 | 1 | 5 | 5 | 6 |
| 9 | 3 | 9 | 6 | 9 |

At $(m,q)=(3,1)$ both rational spectra are reconstructed exactly through degree $256$. The independent finite tail computation uses valuations through degree $512$ and the baseline $1$-Lipschitz floor $\lfloor\log_2 513\rfloor=9$ for every omitted coefficient. The finite minima for $2\le n\le256$ lie at or below that floor.

For a finite Hensel inversion check, let $\mathcal I_e$ consist of Mahler remainders with $a_0=a_1=0$ and $v_2(a_n)\ge L(n)+e$ for $n\ge2$. For $e=1,2$ the degree-sixteen polynomial $F_e(x)=-x/3+\sum_{n=2}^{16}2^{L(n)+e}\binom xn$ has its nonlinear part in $\mathcal I_e$. Its nonlinear part is $2^{-e}$-Lipschitz by the Mahler criterion. The unit linear coefficient then gives a unique inverse by binary lifting. The certificate checks the inverse remainder's coefficient bounds through degree $16$ modulo $2^{28}$, an inversion check for these two boundary polynomials.

## 3. Schikhof ultrametric regularity and everywhere non-differentiability

**Theorem 2.** Let $m\ge3$ and $q$ be odd integers, $e=v_2(m-1)$, and $f\in\{\Psi_{m,q},\Phi_{m,q}\}$. Then $f$ belongs to $\operatorname{Lip}_1(\mathbb Z_2)\setminus C^1(\mathbb Z_2)$ and is nowhere differentiable even by ordinary difference quotients. With $\sigma_{\Psi}=-q/m$ and $\sigma_{\Phi}=-m/q$, the tangential congruence for distinct $x,y\in\mathbb Z_2$ and the second-difference floor are
$$
f(x)-f(y)\equiv\sigma_f(x-y)\pmod{2^{v_2(x-y)+e}},\qquad
\min_{x\in\mathbb Z_2}v_2(f(x+2^k)-2f(x)+f(x-2^k))=k+e+1\quad(k\ge1).
$$
The slope congruence is sharp in general. The second difference attains its floor at zero for both maps and at one for $\Psi$.

For $n\ge1$ let $j=\lfloor\log_2 n\rfloor$. The inverse van der Put coefficient is the difference between the value at $n$ and at its prefix $n-2^j$ (at $n=1$ this is $\Psi(1)$ since $\Psi(0)=0$). Its value is $-q2^j/m^{\sum_i b_i(n)}$, so $v_2(c_n)=j$. The isometry property gives the same valuation for the forward map.

On a ball with prefix $z$ of length $k$, the inverse branch identity is
$$
\Psi(z+2^k y)=\Psi(z)+2^k m^{-\sum_{i<k}b_i(z)}\Psi(y).
$$
When $v_2(x-y)=k$, the two tails in the ball differ by a unit. The linear congruence for $\Psi$ modulo $2^{e+1}$ and $m^{-1}\equiv1\pmod{2^e}$ give the tangential congruence for $\Psi$. Inverting the isometric differences gives the congruence for $\Phi$. The inputs $1,3$ for $\Psi$ give a slope error of valuation $1+e$, and their images give the sharp pair for $\Phi$.

Both normalized ball maps are affine modulo $2^{e+1}$ by the ball identities and the global linear congruences. The second difference at step $2^k$ therefore vanishes modulo $2^{k+e+1}$. At zero, $\Psi(1)+\Psi(-1)=-q/m-q/(m-2)$ has valuation $e+1$. The ball identity gives the same sharp value at one whenever $k\ge1$. For $\Phi$, retain one more bit of the subset expansion:
$$
\Psi(w)\equiv s\big(w+2u\,b_0(w)b_1(w)\big)\pmod{2^{e+2}}.
$$
For opposite unit inputs $\pm1$, the two forward images have opposite second bits, since $\Phi(x)\equiv s^{-1}x\pmod4$, and both have first bit one. Substituting into this congruence gives $\Phi(1)+\Phi(-1)\equiv-2u\pmod{2^{e+2}}$. Scaling by $2^k$ proves sharpness at zero.

For $h=2^k$ write $Q_t(w)=(\Psi(w+t)-\Psi(w))/t$. Use increment pairs $(h,3h)$, $(h,2h)$, $(h,-h)$ and $(-h,-2h)$ in the bit regimes $(b_k,b_{k+1})=(0,0),(1,0),(0,1),(1,1)$, respectively. In the normalized tail these pairs divide the changes in $b_0b_1$ by the increment factors. The differences of the two divided changes are $-1/3,-1/2,1,1/2$, respectively. Multiplication by $2su$ and the unit ball factor gives gap valuations $e+1,e,e+1,e$. For pairs involving a factor of two, the residual in the congruence loses at most one bit, so it still has higher valuation than the gap. At each base and each $k$ the two increments have valuations at least $k$, whereas their quotient gap stays of valuation at most $e+1$. At $x=\Psi(w)$ the shifted increments $d_t=\Psi(w+t)-\Psi(w)$ obey $v_2(d_t)=v_2(t)$ and the forward quotients are $t/d_t=1/Q_t(w)$. Reciprocation preserves the gap valuations because the quotients are units. This proves non-differentiability at every base of both maps.

| Multiplier | Offset | e | Zygmund minimum at k = 6 | Quotient gap valuations |
| --- | --- | --- | --- | --- |
| 3 | 1 | 1 | 8 | 2, 1, 2, 1 |
| 3 | -1 | 1 | 8 | 2, 1, 2, 1 |
| 5 | 1 | 2 | 9 | 3, 2, 3, 2 |
| 7 | 1 | 1 | 8 | 2, 1, 2, 1 |
| 9 | 1 | 3 | 10 | 4, 3, 4, 3 |

![Figure 1. Classical Mahler valuations and sharp ultrametric regularity.](figures/figure-1-mahler-valuation-spine-and-regularity.png)

Figure 1A omits points for zero coefficients and highlights the common spine equalities and the first unequal valuations. Figure 1B shows the common second-difference minimum and the two possible quotient gap valuations for each multiplier.

## 4. Rational restriction, denominator dichotomy, and parity-vector permutations

**Theorem 3.** Let $m\ge3$ and $q$ be odd integers, and write $\operatorname{den}$ for the positive reduced denominator. For $M=m^{\lfloor\log_2(n+1)\rfloor}$ and $n\ge1$,
$$
\operatorname{lcm}_{1\le r\le n}\operatorname{den}(a_r(\Psi))=M/\gcd(M,|q|).
$$
If $x$ reaches an integer cycle of period $P$, then $\operatorname{den}(\Phi(x))$ divides $2^P-1$. When all inputs through $n$ have eventual periods, the denominator of $a_n(\Phi)$ divides the least common multiple of their period factors $2^P-1$.

The triangular transforms between $\Psi(0),\ldots,\Psi(n)$ and $a_0(\Psi),\ldots,a_n(\Psi)$ both have integer entries. Hence their cumulative denominator least common multiples agree. The largest number of set bits in a word at most $n$ is $r=\lfloor\log_2(n+1)\rfloor$, attained at $w=2^r-1$. For that word the inverse series has numerator congruent to $-q\,2^{r-1}$ modulo $m$ when written over $m^r$. More precisely the numerator after removing $q$ is coprime to $m$, so the reduced denominator is $m^r/\gcd(m^r,|q|)$. All others divide it. An eventual period with prefix of length $b$ and binary cycle word $c$ gives a parity encoding equal to the prefix minus $2^b c/(2^P-1)$. The binomial transform gives the claimed denominator divisibility.

| Offset | Index | Forward denominator |
| --- | --- | --- |
| -1 | 5 | 7 |
| 5 | 1 | 7 |
| 5 | 3 | 217 |

**Corollary (Bernstein convergence criterion).** The classical conjecture that every positive integer reaches $1$ is equivalent to $3\Phi_{3,1}(x)\in\mathbb Z$ for every positive integer $x$. Equivalently, $3a_n(\Phi_{3,1})\in\mathbb Z$ for every $n\ge1$.

Indeed convergence gives an alternating cycle tail, and its parity denominator divides three. Conversely a rational $2$-adic integer has an eventually periodic binary expansion. Since $\Phi\circ C$ is the binary shift of $\Phi$, such an expansion describes an orbit that enters a cycle. At the cycle the divisibility test becomes $(2^P-1)\mid3c$. For $0<c<2^P-1$ it forces $P$ even and $c\in\{(2^P-1)/3,2(2^P-1)/3\}$, since $\gcd(3,2^P-1)$ is either one or three. These are the alternating words, whose inverse encodings give $1$ and $2$. The all-zero and all-one cycle words give $0$ and $-1$, respectively, and positive integer orbits stay positive. Integer binomial inversion and $\Phi(0)=0$ give the equivalence in Mahler coefficients. The certificate checks the word test through period $16$ and the coefficient integrality through degree $64$.

**Theorem 4.** Let $m\ge3$ and $q$ be odd integers and let $k\ge1$. For the permutation $\pi_k^{(m,q)}(x)=\Phi_{m,q}(x)\bmod2^k$ the sign is $+1$ at depth one, $(-1)^{(m+q)/2}$ at depth two, and $(-1)^{(q+1)/2}$ at all depths $k\ge3$. If $m+q\equiv2\pmod4$, there are exactly two fixed residues at every depth. If $m+q\equiv0\pmod4$, both odd residues modulo four are fixed, so the finite fixed-residue tree has additional branches.

At depth one the permutation is the identity. For $k\ge2$, split even and odd inputs of the inverse permutation into blocks. Identifying the blocks with $\mathbb Z/2^{k-1}\mathbb Z$ via $2z$ and $2z+1$, respectively, gives $\Psi(z)$ on evens and $m^{-1}\Psi(z)+b$ on odds. Here $m^{-1}$ denotes the multiplicative inverse of $m$ modulo $2^{k-1}$. Since $(m+q)/2$ is an integer, $b=-((m+q)/2)m^{-1}=-(m+q)/(2m)$ is a well-defined residue in that ring. The two signs of $\Psi$ cancel. Translation by $b$ on $\mathbb Z/2^r\mathbb Z$ has sign $(-1)^b$ for $r\ge1$. Multiplication by an odd unit $a$ there has sign one for $r=1$, and $(-1)^{(a-1)/2}$ for $r\ge2$. The latter follows by splitting again into parity blocks, where the two signs of multiplication on the smaller ring cancel and the odd block translates by $(a-1)/2$. With $a=m^{-1}$, the exponent at $k=2$ is $b\equiv(m+q)/2\pmod2$. At $k\ge3$, use $am\equiv1\pmod4$ to obtain $(a-1)/2+b\equiv a(1-q)/2-1\equiv(q+1)/2\pmod2$. The sign of the inverse equals the forward sign.

The exact half-cube sum is
$$
\sum_{z=0}^{2^{k-1}-1}\Psi(z)=-q\,2^{k-2}\sum_{j=0}^{k-2}m^{-1}(1+m^{-1})^j \quad (k\ge2).
$$
Indeed for fixed top contributing position $j$, the digit there is one, the digits above it have $2^{k-2-j}$ choices, and the lower digits contribute $(1+m^{-1})^j$ by their count of ones. Also $2^j$ weights the contribution, giving the stated common factor.

The even fixed residues lift from all fixed residues at the preceding depth by $f(2x)=2f(x)$. On odd residues modulo four, the forward map is fixed exactly when $C(x)\equiv(x-1)/2\pmod2$, which is equivalent to $m+q\equiv0\pmod4$. In the other class no odd fixed residues survive depth two and the fixed count stays at two. For $(3,5)$ the enumeration gives eight fixed residues at depth four and zero odd fixed residues at depth five. Projection rules out odd fixed residues thereafter and gives stabilization at eight. The other reported counts are finite-depth values.

| Multiplier | Offset | Depth | Cycles | Sign | Fixed points |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 14 | 1217 | -1 | 144 |
| 3 | -1 | 14 | 794 | 1 | 2 |
| 3 | 5 | 14 | 689 | -1 | 8 |
| 5 | 1 | 12 | 165 | -1 | 2 |
| 7 | 1 | 12 | 579 | -1 | 86 |

![Figure 2. Denominator growth and cycles of the parity-vector permutations.](figures/figure-2-denominators-and-parity-permutations.png)

Figure 2A uses a base-three logarithmic ordinate and labels the cyclotomic denominators by their integer values. For the plotted coefficients $1\le n\le32$ of the classical map, every forward denominator is one or three. Figure 2B shows the cycle counts and fixed points through the certified depths, with the signs from depth three onward.

## 5. Reproducibility and verification

The commands and data formats are described in `README.md`. The three certificates are `results/mahler_spine_certificate.json`, `results/regularity_and_denominators_certificate.json` and `results/parity_permutations_certificate.json`. The verifier in `tests/test_independent_verifier.py` independently reconstructs exact and modular coefficients by signed binomial transforms, computes rational values by the inverse branches and integer orbit repeats, and counts cycles using the residue permutations of the inverse map. It also checks the subset expansion, periodic differences, Hensel witnesses, quotient transport, and denominator data. The remaining tests check the reviewed manuscript digest, the public abstract and tables, the arithmetic restrictions, image dimensions and archive determinism.

## References

1. J. C. Lagarias. *The 3x+1 problem and its generalizations*. American Mathematical Monthly 92 (1985), 3–23.
2. J. C. Lagarias. *The set of rational cycles for the 3x+1 problem*. Acta Arithmetica 56 (1990), 33–53.
3. D. J. Bernstein. *A non-iterative 2-adic statement of the 3N+1 conjecture*. Proceedings of the American Mathematical Society 121 (1994), 405–408.
4. D. J. Bernstein and J. C. Lagarias. *The 3x+1 conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169.
5. W. H. Schikhof. *Ultrametric Calculus. An Introduction to p-Adic Analysis*. Cambridge University Press, 1984.
6. V. S. Anashin. *Uniformly distributed sequences of p-adic integers*. Mathematical Notes 55 (1994), 109–133. See also *Uniformly distributed sequences of p-adic integers, II* (2002). https://arxiv.org/abs/math/0209407
7. V. Anashin and A. Khrennikov. *Applied Algebraic Dynamics*. De Gruyter, 2009.
8. E. Akin. *Why is the 3x+1 Problem Hard?* In *Chapel Hill Ergodic Theory Workshops*, edited by I. Assani. Contemporary Mathematics 356, American Mathematical Society, 2004, 1–20.
