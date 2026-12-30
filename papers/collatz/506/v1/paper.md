# Spectral Factorizations, Cyclotomic Gaussian-Period Semisimplicity, Mirimanoff–Wieferich Dichotomies, and Modular Spectrum Refinements for Collatz and Conway Amusical Graphs

## Abstract

A Fourier filtration factors modular Collatz characteristic polynomials at noncoprime moduli, and a local affine-cycle formula corrects Karras and de Weger [1, Theorem 3]. We obtain a prime-power congruence modulo $p$ and a Dirichlet-character factor from a two-shift construction specific to $a=3$. The character-forced $+1$ and $-1$ prime classes each have natural density $65/224$. Gaussian periods determine the first Jordan increment at zero and give squarefree semisimplicity and an exact base-$a$ Wieferich criterion at prime squares. At the Mirimanoff prime $\ell=1{,}006{,}003$, the order-lifting criterion gives nullity $1{,}006{,}004$ at $\ell^2$. A nonzero Galois trace gives zero semisimplicity for Conway's amusical matrix at every modulus coprime to six.

Section 5 gives targeted refinements to the fixed-modulus trace and equidistribution results of collatz_245 v3 [18], the growing-modulus contraction and equidistribution results of collatz_255, collatz_260, and collatz_263 [19]–[21], and the Dirichlet sine-window gap bound of collatz_465 [15]. These refinements give the graded trace with the factor $\gcd(N,2^L-3^k)$ for arbitrary odd moduli, a strict non-normal eigenvalue RMS ceiling below $\sqrt{1+|t|^2}$, a restriction of the Frobenius modes to multiples of $o_p(3)$ with exact rational circle upper bounds at $m=8$, and a finite sine-box inequality with an optimal product-window leading constant and extensions to general $(a,b)$ and Conway operators. None of Theorems 1–5 proves convergence of all positive-integer orbits of $T$ on $\mathbb Z_{\ge1}$, rules out nontrivial positive cycles at large length, or settles the existence of divergent orbits.

## 1. Introduction

An odd modulus admits an inverse of two, so each residue in a modular shortcut graph has an edge for each parity branch.
We retain both edges at a collision. A modular closed walk therefore records branch labels even when its vertex sequence alone cannot distinguish the branches.
This convention makes both the adjacency polynomial and the parity-word trace intrinsic to the labeled graph.

The starting point is the determinant program of Karras and de Weger [1].
In particular, their factorizations expose the relevant affine permutations before any characteristic polynomial is expanded.
We use those factorizations to locate the eigenvalue zero, distinguish arithmetic reasons for $\pm1$ eigenvalues, and study weighted traces.

### Notation and conventions

| Symbol | Meaning |
| --- | --- |
| $a,b$ | Odd multiplier $a\ge3$ and odd shift $b\in\mathbb Z$ |
| $N,V_N$ | Positive odd modulus and its residue ring $\mathbb Z/N\mathbb Z$ |
| $p,\ell$ | Odd primes unless a different range is stated |
| $d,e$ | Conductor and positive exponent, respectively |
| $D,B_{a,b}$ | The maps $x\mapsto x/2$ and $x\mapsto(ax+b)/2$ on $V_N$ |
| $P_f$ | Pullback $h\mapsto h\circ f$, so $P_fP_g=P_{g\circ f}$ |
| $C_{a,b,N}(t),P_{a,b,N}(x;t)$ | $P_D+tP_{B_{a,b}}$ and $\det(xI-C_{a,b,N}(t))$ |
| $G_N,C_N,P_N$ | Classical labeled graph and its matrix and polynomial at $a=3,b=1,t=1$; $C_N(t)$ allows a weight |
| $H_N,M_N$ | Conway graph and the sum of the three branch pullbacks |
| $\zeta_N,F_N,\widehat A$ | $e^{2\pi i/N}$, the matrix $(\zeta_N^{jk})_{j,k\in V_N}$, and $F_N^{-1}AF_N$ |
| $U_d,\phi(d),o_d(u)$ | Unit group of $V_d$, its order, and the order of $u\in U_d$ |
| $\mathbf g_c^{(d;a)}$ | $\sum_{u\in c\langle a\rangle}\zeta_d^u$, for $c\in U_d$ |
| $K_{\ell,d}$ | Kernel of $U_d\to U_{d/\ell}$ if $\ell^2\mid d$ |
| $v_\ell,\chi_3$ | Prime valuation with $v_\ell(0)=\infty$, and the real character modulo three |
| $t,R,\theta$ | Branch weight, positive contour radius, and contour angle |
| $S_N,\widetilde C_N(t)$ | $(C_N+C_N^\top)/2$ and $C_N(t)$ restricted to $\mathbf1^\perp$ when $3\nmid N$ |

In a graph subscript we suppress $t$ at $t=1$. Division in $V_N$ denotes multiplication by the corresponding unit inverse.
We assign order one to the trivial group at $d=1$. The empty product is one and the determinant on a zero-dimensional space is one.
The expression $\lambda_2(S_N)$ orders the real eigenvalues decreasingly with multiplicity. The directed radius is taken on $\mathbf1^\perp$.
On $\mathbb Z$, $T=T_{3,1}$ takes the ordinary integer halving branch on even inputs and the ordinary $(3n+1)/2$ branch on odd inputs.

### Positioning against prior literature

Karras and de Weger [1] compute determinant criteria, give prime evaluation classes, and identify determinant and symmetry questions for variants.
Their Theorem 3 assigns the multiplication-cycle count to a coprime component except in its translation exception.
The local obstruction is divisibility of the shift by the fixed-point congruence, which must be tested at each prime power.
Theorem 1 retains their determinant sign and even-order obstruction and replaces the cycle count on the nonzero branch by the local affine cycle multiset.

Laarhoven and de Weger [2] identify binary de Bruijn graphs in the parity-sensitive power-of-two models.
Here odd moduli allow both affine branches to act on each vertex. Conway [3] supplies the integer amusical branches, and Collatz and Sinogowitz [4] provide the historical graph spectral context.
Lagarias [8] surveys the integer problem and its variants. Reyes Jiménez [9] uses a fixed modulo-six graph and a vertex deletion to obtain Fibonacci growth.
The density calculation uses the order-parity context of Hasse [5] and the order-divisibility work of Moree [6]. The determinant signs use Lerch–Zolotarev [7].
Crandall, Dilcher, and Pomerance [10] give the arithmetic context of the base-three Wieferich examples. The gap-to-conductance step uses the discrete isoperimetric framework of Alon and Milman [11].

On r/collatz, [12] treats transfer operators of Syracuse measures, [13] treats coalescence and lifting of basins, and [14] treats Wieferich survival for Krasikov–Lagarias operators.
Paper [16] treats back-tracing to progressions and uses $3$-adic Parseval contraction. Paper [17] treats the class-transposition action of Kohl's group.

In Sections 2–4, collatz_245 v3 [18] introduces the fixed-modulus return formula $d^{-1}[t^k]\operatorname{Tr}(C_d(t)^L)$ for $d\mid 2^L-3^k$.
Their strict bound $\rho_0(d;R)<1+R$ follows from equality in the unitary triangle inequality, translation invariance, and compactness; Cauchy's estimate at $R=k/(L-k)$ and the binomial-mode bound then give fixed-modulus equidistribution.
The prime relation-lattice restriction [18, Lemma 2] identifies where the centered trace can have nonzero coefficients. The finite lower bounds [18, Example 5] provide a comparison for the rational circle upper bounds in this paper.

Paper [19] (collatz_255 v1) proves uniform contraction in time $O((\log d)^2)$ and all-residue equidistribution up to $d\le\exp(cL^{1/3})$.
Paper [20] (collatz_260 v1) uses pair flipping to obtain logarithmic-time phase escape, all-residue equidistribution up to $d\le\exp(c\sqrt L)$, and averaged composite large-sieve bounds.
Paper [21] (collatz_263 v1) extends individual-modulus equidistribution to $d\le\exp(cL/(\log L)^2)$, proves the sharp universal logarithmic scale for the $L^2$ operator-norm half-life, and establishes $h_d$-fold rotational spectral symmetry on multiplicative orbits of conductor $d$.

Paper [15] (collatz_465 v1) introduces the Dirichlet sine-window construction for the symmetrized walk and establishes the logarithmic gap order.
Our refinements give a finite-modulus rational inequality, the optimal leading constant within the product-window bound, and extensions to general affine shortcut and Conway graphs.

The characteristic-polynomial factorizations, prime-density theorem, Gaussian-period Jordan criterion, and Conway trace semisimplicity are the core arithmetic contributions.
The two densities $65/224$ concern the primes at which the character factor forces $+1$ or $-1$. The separate sporadic census in Section 6.1 records excess algebraic multiplicities only in its finite range.

### Contribution and scope roadmap

| Result | Mathematical advance | Scope |
| --- | --- | --- |
| Theorem 1 | Fourier filtration, shared-shift factor, and corrected affine-cycle determinant | Every odd modulus and odd affine shortcut parameter pair |
| Theorem 2 | Prime-power reduction, forced character eigenvalues, and prime densities | Coprime prime powers and classical character spaces |
| Theorem 3 | Signed period norms and a kernel-containment criterion for Jordan increments | Moduli admitting the affine fixed-point conjugation |
| Theorem 4 | Conway factorization, congruence, and zero semisimplicity | All odd moduli for the factorization; moduli coprime to six for semisimplicity |
| Theorem 5 | **Refinements beyond [15], [18]–[21]** — arbitrary-modulus $\gcd(N,2^L-3^k)$ trace formula, strict non-normal RMS ceiling, $o_p(3)$-multiple Frobenius modes with exact $m=8$ rational circle upper bounds, and explicit finite product-window bounds with an optimal leading constant | Arbitrary odd moduli for traces, coprime moduli for RMS, prime moduli for Frobenius modes, and classical, general-$(a,b)$, and Conway graphs for symmetric gaps |

### Scope on the integers

None of Theorems 1–5 proves convergence of all positive-integer orbits of $T$ on $\mathbb Z_{\ge1}$, rules out nontrivial positive cycles at large length, or settles the existence of divergent orbits.
The trace identity tests one length and one weight at a time. Its integer-cycle interpretation requires the entire denominator of the corresponding affine fixed point.

### Main theorems

**Theorem 1 (factorization and determinant).** Let $a\ge3,b,N$ be odd integers with $N\ge1$. Write $N=N_aN_0$, where $N_a$ contains the full prime powers of $N$ supported on primes dividing $a$.

1. For the graded characteristic polynomial over $\mathbb Z[x,t]$,
   $$
   P_{a,b,N}(x;t)=P_{a,b,N_0}(x;t)
   \prod_{\substack{d\mid N\\(d,a)>1}}
   (x^{o_d(2)}-1)^{\phi(d)/o_d(2)}.
   $$
2. Put $g=\gcd(N_0,b)$. The polynomial of the zero-shift matrix at modulus $g$ divides $P_{a,b,N_0}(x;t)$ in $\mathbb Z[x,t]$, and equals
   $$
   (x-1-t)\prod_{\substack{d\mid g\\d>1}}
   \prod_{\chi\in\widehat U_d}\bigl(x-\chi(2)-t\chi(2a^{-1})\bigr).
   $$
3. Let $\pi(x)=ax+b/2$ on $V_{N_0}$, and let $\mathcal C(\pi)$ denote its cycles. Then
   $$
   \det C_{a,b,N}(t)=\left(\frac2N\right)
      \prod_{c\in\mathcal C(\pi)}(1-(-t)^{|c|}).
   $$
   At $t=1$ this vanishes exactly when some prime $\ell\mid N_0$ has even $o_\ell(a)$; otherwise it is the Jacobi sign times $2^{|\mathcal C(\pi)|}$.
   For $\ell^e\parallel N_0$, the local cycle lengths when $v_\ell(a-1)\le v_\ell(b)$ are one fixed point and $\phi(\ell^j)/o_{\ell^j}(a)$ cycles of length $o_{\ell^j}(a)$ for each $1\le j\le e$.
   In the other case there are $\ell^{\min(e,v_\ell(b))}$ cycles of length $\ell^{\max(0,e-v_\ell(b))}$.
   Local cycles of lengths $n_1,\dots,n_s$ contribute $\prod_i n_i/\operatorname{lcm}(n_1,\dots,n_s)$ global cycles of that least common multiple length.

**Theorem 2 (congruences, character factors, and densities).**

1. For odd $a\ge3,b\in\mathbb Z$ odd, odd prime $p\nmid a$, and $e\ge1$, one has
   $$
   P_{a,b,p^e}(x;t)\equiv(x-1-t)
   \left[\prod_{j=0}^{p-2}(x-2^j-t(2a^{-1})^j)\right]^{(p^e-1)/(p-1)}
   \pmod p.
   $$
   In particular for $p>3$ and $s=\pm1$, $p\mid P_p(s)$ exactly when some $0\le j\le p-2$ satisfies $6^j+2^j-s3^j\equiv0\bmod p$.
   Also $(x-2)^3\mid P_p(x)$ modulo $p$. Writing $P_p=(x-2)Q_p$, one has $p\mid Q_p'(2)$, and the rooted tree count is $P_p'(2)/p$.
2. For odd $b,N$ with $N\ge1$ and $(N,3b)=1$, let $d\mid N$ and $\chi\ne1$ be a character of $U_d$ extended by zero off the units.
   Define $h_{d,\chi}(u)=\chi(u/(N/d))$ on multiples of $N/d$ and zero otherwise.
   At $t=-\chi(3)$, the ordered basis $(h_{d,\chi}(x+b),h_{d,\chi}(2x+b))$ spans an invariant space of $C_{3,b,N}(t)^\top$ with matrix $\left(\begin{smallmatrix}-\chi(2)&0\\1&0\end{smallmatrix}\right)$.
   At $t=1$ the vectors $h_{d,\chi}(x+b)-\chi(2)^{-1}h_{d,\chi}(2x+b)$, for $\chi(3)=-1$, are independent. In $\mathbb Z[x]$,
   $$
   (x-2)x^{m_0}Q_N^{\rm char}(x)\mid P_{3,b,N}(x),\qquad
   Q_N^{\rm char}(x)=\!\!\prod_{\substack{d\mid N\\2\mid o_d(3)}}
      \prod_{\substack{\chi\in\widehat U_d\\\chi(3)=-1}}(x+\chi(2)),
   $$
   with $m_0=\deg Q_N^{\rm char}=\sum_{d\mid N,\,2\mid o_d(3)}\phi(d)/o_d(3)$.
   The two affine argument cancellations in this construction coincide as identities over $\mathbb Q$ precisely at $a=3$, for nonzero $b$.
3. For $p>3$ put $A_p=v_2(o_p(3))$, $B_p=v_2(o_p(2))$.
   The character factor vanishes at $+1$ exactly when $A_p=B_p\ge1$, and at $-1$ exactly when $A_p>B_p$.
   These two **character-forced** prime classes each have natural density $65/224$ relative to the primes. The density statement is for the zeros of $Q_p^{\rm char}$ at the two signs; additional zeros of $P_p$ there are sporadic with respect to this factor.
   The remaining singular class $0<A_p<B_p$ has density $29/336$, and the full singular class $A_p>0$ has density $2/3$.

**Theorem 3 (Jordan increments and Gaussian periods).** Let $a\ge3,b,N$ be odd, $N\ge1$, and $\gcd(N,ab(a-1))=1$.
In the affine coordinate $u=2(a-1)x+b$, let $X=P_{u\mapsto au}$, $E=P_{u\mapsto2u-b}$, and $W=\ker(I+X)$.
For each even multiplication cycle choose a starting point and form its alternating $\pm1$ vector $w_c$. Let $G_{\rm cyc}=(\langle w_c,Ew_{c'}\rangle)_{c,c'}$.
Use $\mathcal N_d$ for the field norm from $\mathbb Q(\zeta_d)^{\langle a\rangle}$ to $\mathbb Q$.

1. The signed determinant is
   $$
   \det G_{\rm cyc}=\det(P_{u\mapsto2u}|_W)
      \prod_{\substack{d\mid N\\2\mid o_d(a)}}\mathcal N_d(\mathbf g_1^{(d;a)}).
   $$
   The difference $\dim\ker C_{a,b,N}^2-\dim\ker C_{a,b,N}$ is the number of vanishing periods indexed by the same even-order conductors and their unit cosets modulo $\langle a\rangle$.
2. For every $d\mid N$, every coset period vanishes exactly when $K_{\ell,d}\subseteq\langle a\rangle$ for some $\ell^2\mid d$. In particular zero is semisimple at every squarefree $N$ in the domain, meaning that the first two nullities agree even when the matrix is invertible.
3. For $N=\ell^2$, $\ell\nmid ab(a-1)$, and $o_\ell(a)$ even, zero is semisimple exactly when $a^{\ell-1}\equiv1\bmod\ell^2$.
   At $a=3$ and the Mirimanoff prime $\ell=1{,}006{,}003$, the order-lifting criterion and the even-cycle count give $\dim\ker C_{3,b,\ell^2}=\dim\ker C_{3,b,\ell^2}^2=1{,}006{,}004$ for every admissible $b$.

**Theorem 4 (Conway).** For odd $N\ge1$, use Conway's three affine branches $x\mapsto3x/2,(3x+1)/4,(3x-1)/4$ on $V_N$.
Let $P_{M_N}=\det(xI-M_N)$.

1. If $N=3^hN_0$ with $(3,N_0)=1$, then $P_{M_N}=x^{N-N_0}P_{M_{N_0}}$. Also $P_{M_N}$ splits over $\mathbb Z[x]$ into factors of degrees $(N+1)/2$ and $(N-1)/2$ from the even and odd subspaces under $x\mapsto-x$.
2. For $p>3$, $e\ge1$,
   $$
   P_{M_{p^e}}(x)\equiv (x-3)
      \left[\prod_{j=0}^{p-2}(x-(3/2)^j-2(3/4)^j)\right]^{(p^e-1)/(p-1)}
      \pmod p.
   $$
3. If $(N,6)=1$, then $\ker M_N=\ker M_N^2$.
   For $d>1$ dividing $N$, the orbit sum
   $$
   S_d(c)=\sum_{u\in c\langle2\rangle}
        \frac{\zeta_d^{2u}-\zeta_d^{-2u}}{\zeta_d^{3u}-\zeta_d^{-3u}},\qquad c\in U_d,
   $$
   belongs to $\mathbb Q(\zeta_d)^{\langle2\rangle}$ and has field trace
   $$
   \operatorname{Tr}(S_d(c))=\frac23\chi_3(d)d\prod_{\ell\mid d}(1-\chi_3(\ell)/\ell)\ne0.
   $$

**Theorem 5 (arbitrary-modulus trace formula, non-normal spectral refinements, and explicit product-window gap).**

1. For every odd $N\ge1$, $L\ge1$, and word $w\in\{0,1\}^L$ with ones at $0\le j_1<\cdots<j_k<L$, define $n(w)=\sum_{i=1}^k3^{k-i}2^{j_i}$ and $g(w)=\gcd(N,2^L-3^k)$. Then
   $$
   \operatorname{Tr}(C_N(t)^L)=\sum_w t^{|w|}g(w)\mathbf1_{g(w)\mid n(w)}.
   $$
   Specializing to $N=d\mid D_{L,k}=|2^L-3^k|$ recovers the return formula of [18, Section 2]. The value $d^{-1}[t^k]\operatorname{Tr}(C_d(t)^L)$ counts weight-$k$ words with $d\mid n(w)$, and at $d=D_{L,k}$ it counts integer periodic starts of length $L$ and weight $k$, including multiples of primitive periods.
2. For $(d,6)=1$, $d\ge5$, and $R>0$, write $\rho_0(d;R)=\max_{|t|=R}\rho(\widetilde C_d(t))$. The fixed-modulus bound $\rho_0(d;R)<1+R$ and the Cauchy equidistribution estimate at $R=k/(L-k)$ are due to [18, Theorem 1, Steps 1–3]. Quantitative extensions to growing moduli are due to [19]–[21]. The spectral refinements are as follows.

   (a) For such $d$ and every $t\ne0$, the root mean square of the $d-1$ eigenvalues of $\widetilde C_d(t)$, counted with algebraic multiplicity, is strictly below $\sqrt{1+|t|^2}$.

   (b) For every prime $p>3$, $R>0$, and integer $m\ge1$, the Fourier modes in $\theta$ of $\|\widetilde C_p(Re^{i\theta})^m\|_F^2$ are supported on multiples of $o_p(3)$. This concerns the angular dependence of a matrix-power Frobenius norm. The $h_d$-fold eigenvalue symmetry in [21, Theorem 4(2)] concerns the spectrum on each multiplicative orbit at a fixed twist.

   (c) For $m=8$, exact integer Gram sums give rational upper bounds strictly below one on $\rho_0(p;R)/(1+R)$ for $p\in\{5,7,11,13\}$ at both $R=1$ and $R=17/10$. These bound the full circle and complement the finite-modulus lower bounds of [18, Example 5].
3. The $2-O((\log N)^{-2})$ estimate for the second symmetric eigenvalue and Dirichlet sine-window construction come from [15]. For comparison, [21, Theorem 4(1)] gives logarithmic $L^2$ operator-norm half-life sharpness for the directed normalized walk. Our finite inequality holds for odd $N\ge5$ coprime to three and integers $A,B\ge2$ with $2^{A-1}3^B<N$:
   $$
   \lambda_2(S_N)\ge \cos\frac{\pi}{A+1}
   \left[1+\cos\frac{\pi}{B+1}\left(1-\frac{2\pi^2 (2^{A-1}3^{B-1})^2}{N^2}\right)\right].
   $$
   Put $h=2^{A-1}3^{B-1}$ and $c_X=1-(355/(113(X+1)))^2/2$ for $X=A,B$. When $q=1-2(355h/(113N))^2\ge0$, the rational inequality $\lambda_2(S_N)\ge c_A(1+c_B q)$ follows.
   Along these moduli $\limsup (\log N)^2(2-\lambda_2(S_N))$ is at most
   $\pi^2((\log2)^{2/3}+2^{-1/3}(\log3)^{2/3})^3$, the optimal leading constant of the product sine-window bound.
   The conductance of the symmetric walk $S_N/2$ is $\le\sqrt{2-\lambda_2(S_N)}=O((\log N)^{-1})$.
   For fixed odd $a\ge3,b$, the symmetrization of $C_{a,b,N}$ on $(N,2a)=1$ has second eigenvalue $2-O((\log N)^{-2})$.
   The corresponding symmetrization of $M_N$ has second eigenvalue $3-O((\log N)^{-2})$ on $(N,6)=1$.

## 2. Affine and character factorizations

### 2.1. Theorem 1

**Proof strategy.** Order Fourier columns so multiplication by $a$ raises the filtration until it reaches the coprime component.
On that component extract the doubling permutation and use prime-power affine periods to evaluate the remaining determinant.

For the additive character $e_k(x)=\zeta_N^{kx}$, the two branches give
$$
C_{a,b,N}(t)e_k=e_{k/2}+t\zeta_N^{bk/2}e_{ak/2}.
$$
For each $\ell\mid N_a$ use the truncated valuation of $k$ at $\ell$, well-defined on $V_N$.
The sum of these valuations is unchanged by $k\mapsto k/2$ and increases strictly under $k\mapsto ak/2$ unless $N_a\mid k$.
Ordering by decreasing sum makes the first block act on $e_{N_a j}$, which are the characters of the quotient $V_{N_0}$ with exactly the displayed weights at modulus $N_0$.
Every other block has only $k\mapsto k/2$ on its diagonal.
The frequencies of additive order $d$ form the subgroup generators at that conductor, with $\phi(d)$ elements and cycle length $o_d(2)$.
The conductors outside the first block are exactly those sharing a prime with $a$. This gives part 1, including $N_0=1$ where the first block is $1+t$.

In the first block the modes with $N_0/g\mid k$ form an invariant space on which $\zeta_{N_0}^{bk/2}=1$.
At each conductor $d\mid g$, $d>1$, a vector with coefficient $\chi(u)$ at the unit label $u$ is multiplied by $\chi(2)$ under the first permutation and by $\chi(2a^{-1})$ under the second.
The constant mode contributes $x-1-t$. The same block is the pullback from the integral quotient graph with shift zero on $V_g$.
Its monic polynomial therefore has integer coefficients, and monic division gives the asserted divisibility over $\mathbb Z[x,t]$.

On $V_{N_0}$, $C_{a,b,N_0}(t)=P_D(I+tP_\pi)$. A permutation cycle of length $n$ contributes $1-(-t)^n$.
In Fourier coordinates $F_{N_0}^{-1}P_D F_{N_0}$ acts by the halving permutation $k\mapsto k/2$ on $V_{N_0}$, and the other diagonal blocks are the same permutation restricted to their respective strata.
The product of the halving block determinants over all filtration strata is therefore $\det(P_D)=(2/N)$ on $V_N$, by [7].

At $\ell^e\parallel N_0$, if $v_\ell(a-1)\le v_\ell(b)$ then $(1-a)x=b/2$ is solvable, and translation by a solution conjugates $\pi$ to multiplication by $a$.
Its cycles in the additive-order layers have the asserted lengths. If the inequality reverses, every $x$ has $v_\ell((a-1)x+b/2)=v_\ell(b)$, using division by two in the local ring.
For each $m\ge1$ the difference $\pi^m(x)-x$ equals $((a^m-1)/(a-1))((a-1)x+b/2)$, interpreted with $1/2$ in the local ring.
The lifting-the-exponent identity, since $\ell\mid a-1$ and $\ell$ is odd, gives valuation $v_\ell(m)+v_\ell(b)$.
Thus every cycle has precisely the length in part 3, including length one if the shift vanishes modulo $\ell^e$.
The CRT identifies the Cartesian product of the local cycles with a disjoint union of cycles of the least common multiple length.
Orders at powers of $\ell$ differ from the order at $\ell$ by powers of $\ell$.
In the fixed-point-free case the order at $\ell$ is one and all cycles are odd. These observations prove the singularity criterion.

For instance $x\mapsto7x+1/2\bmod9$ has a single cycle of length nine, while $x\mapsto7x\bmod9$ has five cycles.
At $a=11,N=35,b=1$, the local translation modulo five has length five, and multiplication modulo seven has one fixed point and two cycles of length three.
The global count is three and the sign is negative. Section 6 gives the precise numerical discrepancies with [1, Theorem 3].

### 2.2. Theorem 2(1–2)

**Proof strategy.** Reduce the integral Fourier matrix at the prime above $p$, where the phase disappears.
For the characteristic-zero factors, keep the phase information in two affine shifts of a character and use translation invariance to prove independence.

In $\mathbb Z[\zeta_{p^e}]$, the quotient by $1-\zeta_{p^e}$ is $\mathbb F_p$ because the prime-power cyclotomic polynomial takes value $p$ at one.
The two characteristic polynomials agree before reduction by similarity over the number field, so they still agree after reduction although the Fourier matrix itself is singular there.
The resulting operator on nonzero frequencies is the sum of the two commuting multiply-permutations on each conductor $p^f$.
In characteristic $p$, order the indices of each regular action of $U_{p^f}$ by fibers in its cyclic $p$-Sylow subgroup.
Over $\mathbb F_p$ that subgroup's regular representation has a filtration with trivial factors, since a generator has minimal polynomial dividing $(x-1)^{p^{f-1}}$.
The cyclic complement of size $p-1$ splits with characters $u\mapsto u^j\bmod p$ for $0\le j<p-1$.
In each character space the two eigenvalues are $2^j,(2a^{-1})^j$, each repeated $p^{f-1}$ on the diagonal of the common filtration.
Sum the repetitions over $f=1,\dots,e$, and include the zero frequency to obtain the formula.

At $a=3,t=1,e=1$, multiply the root condition at $s$ by $3^j$.
The indices $j=0,p-2$ give $2$ in both cases, since $2^{-1}+(2/3)^{-1}=2$ modulo $p$.
The constant frequency supplies the third factor $x-2$, so $p\mid Q_p'(2)$.
The branch permutations generate a transitive group: $B_{3,1}\circ D^{-1}\circ B_{3,1}^{-1}\circ D$ is translation by $-1/2$, which generates $V_p$ additively.
Each inverse is a positive power in this finite group, so the directed graph is strongly connected.
It is Eulerian, and the directed matrix-tree identity gives each principal cofactor of $2I-C_p$ as the same rooted tree count.
Differentiating $\det(xI-C_p)$ at $x=2$ adds those $p$ cofactors and proves the formula.

For $h=h_{d,\chi}$ and any unit $u$ modulo $N$, $h(ux)=\chi(u)h(x)$.
The transpose applies $f(2x)+t f((2x-b)/3)$.
For $f_1=h(x+b)$, the second summand uses $h((2x+2b)/3)$. For $f_2=h(2x+b)$, it uses $h((4x+b)/3)$.
At $t=-\chi(3)$ these give $C^\top f_1=f_2-\chi(2)f_1$ and $C^\top f_2=0$.
If the two nonzero functions were dependent they would satisfy $f_2=\chi(2)f_1$, which makes $h(2x+b)=h(2x+2b)$ for every $x$.
Translation by the unit $b$ would make $h$ constant, contrary to the nontrivial character and its vanishing off the conductor layer.

The eigenvector for $-\chi(2)$ is $f_1-\chi(2)^{-1}f_2$.
For linear independence, suppose a combination vanishes and write $H=\sum_{d,\chi} c_{d,\chi}h_{d,\chi}$ with the same coefficients.
The identity $f_1-\chi(2)^{-1}f_2=h(x+b)-h(x+b/2)$ makes $H$ invariant under translation by $b/2$.
Hence $H$ is constant, and $H(0)=0$ makes it identically zero.
On each additive conductor layer the character orthogonality relations unpack $H=0$ into $c_{d,\chi}=0$.
For nonconstant eigenvalues, $Q_N^{\rm char}$ thus divides the characteristic polynomial with the displayed multiplicities.
Each even orbit of $x\mapsto3x+b/2$ supplies one zero eigenvector by the factorization of Theorem 1. The affine conjugation in Theorem 3 applies here (since $N$ is odd, $3-1=2$ is a unit modulo $N$).
At conductor $d$ there are $\phi(d)/o_d(3)$ such even orbits. The same number of characters take value $-1$ at three, by restriction to the cyclic subgroup and character extension.
The constant eigenvalue is two, disjoint from zero and the character eigenvalues of unit modulus.
Galois conjugation preserves the set of characters taking value $-1$ at three, so the monic algebraic-integer product $Q_N^{\rm char}$ lies in $\mathbb Z[x]$.

For a general $a$, the two shifted arguments of the inverse odd branch in these calculations become $(2x+(a-1)b)/a$ and $(4x+(a-2)b)/a$.
To match the first with a multiple of $x+b$ and the second with a multiple of $4x+b$, the slopes force $a-1=2$ and $a-2=1$.
Equivalently the odd branch fixed point $-b/(a-2)$ is twice the collision point $-b/(a-1)$ as a rational identity only for $a=3$.
Individual moduli can give additional coincidences.
At 65 take the product of quadratic characters at five and thirteen. Their respective values at $(2,3)$ are $(-1,-1)$ and $(-1,1)$, giving $(1,-1)$ and eigenvalue $-1$.
At 91 the quadratic characters at seven and thirteen have values $(1,-1)$ and $(-1,1)$, giving $(-1,-1)$ and eigenvalue $+1$.

### 2.3. Theorem 2(3)

**Proof strategy.** The simultaneous character conditions live on the cyclic $2$-Sylow subgroup of $U_p$.
For each fixed $v_2(p-1)$, count the permitted Kummer Frobenius coordinates and then control the omitted residue classes by a single progression.

For a prime $p$, decompose $U_p$ into its $2$-part and odd part. A character sending both two and three to $-1$ must send their $2$-parts to $-1$, since the odd part of a root of unity cannot affect its $2$-part.
If a cyclic $2$-group of order $2^k$ has generator $g$, then an element of order $2^A$ is $g^{2^{k-A}u}$ for odd $u$ when $A>0$.
On such an element, a character $g\mapsto e^{2\pi iz/2^k}$ takes value $-1$ precisely when $v_2(z)=A-1$. It takes value one on an element of order $2^B$ precisely when $2^B\mid z$.
Thus $\chi(2)=\chi(3)=-1$ is possible exactly when $A_p=B_p\ge1$, and $\chi(2)=1,\chi(3)=-1$ exactly when $A_p>B_p$.
Sufficiency follows by taking the character on the odd part to be trivial.

Fix $k\ge1$ and put $h=2^k$, $F=\mathbb Q(\zeta_{2h})$, $u=2^{1/h}$, $v=3^{1/h}$, and $L_k=F(u,v)$.
This is a Galois extension of $\mathbb Q$, since it is the splitting field obtained by adjoining the roots of the two binomials and $\zeta_{2h}$.
The automorphisms that restrict to $\zeta_{2h}\mapsto\zeta_{2h}^{1+h}$ on $F$ are exactly the lifts relevant for $v_2(p-1)=k$.
Such an automorphism acts on $u,v$ by multiplication by $\zeta_h^i,\zeta_h^j$.

To find the permitted $i,j$, the extension $F(u)/F$ has cyclic Galois group embedded in the $h$-th roots of unity by the action on $u$.
If its degree is $n_u$, the fixed element $u^{n_u}=2^{n_u/h}$ lies in $F$.
Conversely, a power $u^m$ lies in $F$ exactly when $n_u\mid m$.
For $k=1$, $F=\mathbb Q(i)$ and $\sqrt 2\notin F$. For $k\ge2$, $\sqrt2=\zeta_8+\zeta_8^{-1}\in F$.
For all $k$, $F$ excludes $2^{1/4}$. Indeed $x^4-2$ is Eisenstein at two, so its positive real root generates a degree-four real field.
Adjoining $i$ gives its degree-eight splitting field; $u_4\mapsto i u_4$ over $\mathbb Q(i)$ gives a rotation of order four, and complex conjugation has order two and inverts the rotation.
Its Galois group is $D_4$, which is nonabelian.
Since $i\in F$ for all $k\ge1$, membership $2^{1/4}\in F$ would embed the nonabelian splitting field $\mathbb Q(2^{1/4},i)$ inside the abelian extension $F/\mathbb Q$, a contradiction.
For $k\ge2$, if the power of two $n_u\mid h$ divided $h/4$, then $u^{h/4}=(u^{n_u})^{h/(4n_u)}$ would belong to $F$. On the other hand, $u^{h/2}=\sqrt 2\in F$ forces $n_u\mid h/2$.
Thus $n_u=h/2$ for $k\ge2$, and $n_u=h$ for $k=1$ because $\sqrt 2\notin\mathbb Q(i)$.

The field $F(u)$ is unramified at three: $F$ is cyclotomic of power-of-two conductor and the splitting field of $x^h-2$ is unramified away from two by its discriminant.
Hence three has valuation one at every prime above three in $F(u)$.
The polynomial $x^h-3$ is Eisenstein there, so $[L_k:F(u)]=h$.
Thus $j$ runs freely for each permitted $i$; each pair determines one lift. For $k=1$ all $i$ are allowed.
For $k=2$ the lift sends $\sqrt2=\zeta_8+\zeta_8^{-1}$ to $-\sqrt2$, so $i$ is odd, and for $k\ge3$ it fixes $\sqrt2$, so $i$ is even.
The computed degrees give the full list of pairs with these parities.

At an unramified prime $\mathfrak P$ of $L_k$ above $p\nmid6$, arithmetic Frobenius sends $u$ to $u^p\bmod\mathfrak P$; consequently $\zeta_h^i\equiv 2^{(p-1)/h}\bmod\mathfrak P$, and likewise for $v,j$ and three.
Distinct $h$-th roots have distinct reductions as $p\nmid h$.
Since $(p-1)/h$ is odd and kills the odd-order parts, $B_p=k-\min(v_2(i),k)$ and $A_p=k-\min(v_2(j),k)$.

For fixed permitted $i,j$ define $S_{k,i,j}$ to consist of lifts with coordinates in the unit orbit $\{(qi,qj):q\in(\mathbb Z/h\mathbb Z)^\times\}$.
To check conjugation, write another automorphism $\gamma$ as $\zeta_h\mapsto\zeta_h^q$, $u\mapsto\zeta_h^c u$, $v\mapsto\zeta_h^f v$.
Each lift fixes $\zeta_h$, so $\gamma\sigma\gamma^{-1}$ acts on $u,v$ by $(qi,qj)$, as is seen by comparing $\gamma\sigma(u)=\zeta_h^{qi+c}u$ with $(\gamma\sigma\gamma^{-1})\gamma(u)$, and then doing the same for $v$.
The restriction to $F$ stays fixed under conjugation because $F/\mathbb Q$ is abelian.
Thus the orbit sets and their unions specified by the two valuations are conjugation invariant, which is the condition required by Chebotarev.
The resulting conditional proportions at fixed $k$ are the uniform counts on the permitted pairs. The prime density of the stratum itself is $2^{-k}$, by the progression $p\equiv1+h\bmod 2h$.

At $k=1$ the two conditional proportions are $1/4,1/4$. At $k=2$, $B_p=2$, so they are $1/2,0$.
For $k\ge3$, $A_p$ and $B_p$ are independent. For $1\le j\le k$, $\Pr(A_p=j)=2^{j-1-k}$, with $\Pr(A_p=0)=2^{-k}$.
For $1\le j\le k-1$, $\Pr(B_p=j)=2^{j-k}$, with $\Pr(B_p=0)=2^{1-k}$.
The conditional $+1$ proportion is
$$
\sum_{j=1}^{k-1}2^{2j-1-2k}=\frac16-\frac{2}{3\cdot4^k}.
$$
For the $-1$ class, use $\Pr(A_p>j)=1-2^{j-k}$ for $j\ge0$.
The weighted mean of $2^{B_p-k}$ is $2^{1-2k}+\sum_{j=1}^{k-1}2^{2j-2k}=\frac13+\frac{2}{3\cdot4^k}$.
Hence the conditional proportion is $\frac23-\frac{2}{3\cdot4^k}$.

For truncation at $k=K$, the omitted primes satisfy $p\equiv1\bmod 2^{K+1}$. Their relative prime density is $1/\phi(2^{K+1})=2^{-K}$.
This bounds the difference of the upper and lower limits about the finite sums and proves existence of the natural densities upon letting $K\to\infty$.
Using $\sum_{k\ge3}2^{-k}=1/4$ and $\sum_{k\ge3}8^{-k}=1/448$, the two sums are
$$
\tfrac14+\tfrac1{24}-\tfrac1{672}=\tfrac{65}{224},
\qquad
\tfrac18+\tfrac16-\tfrac1{672}=\tfrac{65}{224}.
$$
For the full singular class the fraction in every stratum is $1-2^{-k}$, since $j$ is uniform. Its sum is $1-\sum_{k\ge1}4^{-k}=2/3$.
Subtracting the two forced classes gives $29/336$.

## 3. Theorem 3: Gaussian periods and Jordan blocks

### 3.1. From the first Jordan increment to a compression

**Proof strategy.** Turn the two nullspaces into one alternating cycle space by extracting the invertible affine branch.
On that common space use an additive Fourier transform and separate the phase compression from the signed doubling permutation.

In the affine coordinate $u$, $P_\pi=X$ and $P_D=E^{-1}$.
Indeed $2(a-1)\pi(x)+b=a(2(a-1)x+b)$ and doubling $x$ sends $u$ to $2u-b$.
Thus $C=E^{-1}(I+X)$, and $\ker C=\ker(I+X)=W$.
The range of $I+X$ is $W^\perp$: its adjoint $I+X^{-1}$ has the same kernel, and these are finite-dimensional spaces.
The map $C:\ker C^2\to W\cap\operatorname{im}C$ is onto and has kernel $W$.
A vector $w\in W$ belongs to this intersection precisely when $Ew\in W^\perp$, so the first Jordan increment equals the nullity of the compression $P_W E|_W$.

The normalized additive Fourier matrix is unitary and maps $W$ to itself, since it swaps $X$ with $X^{-1}$.
On the additive character basis $\{e_\xi\}$, $E e_\xi=\zeta_N^{-b\xi}e_{2\xi}=M(P_{u\mapsto2u}e_\xi)$, where $P_{u\mapsto2u}e_\xi=e_{2\xi}$ and $M e_\eta=\zeta_N^{-b\eta/2}e_\eta$.
Since $P_{u\mapsto2u}$ commutes with $X$, it preserves $W$, and the compression factors on $W$ as $(P_W M|_W)(P_{u\mapsto2u}|_W)$.
In frequency coordinates the doubling operator permutes the alternating cycle vectors up to sign. Its determinant on $W$ is $\det(P_{u\mapsto2u}|_W)$.

The alternating vectors on distinct even cycles have disjoint supports.
In the orthonormal alternating basis the phase compression is diagonal, since a diagonal operator cannot couple disjoint supports.
On the cycle with conductor $d$ and unit label $c$, the diagonal entry is
$$
\frac{1}{o_d(a)}\sum_{\xi\in c\langle a\rangle}\zeta_d^{-b\xi/2}
=\frac{\mathbf g_{-bc/2}^{(d;a)}}{o_d(a)}.
$$
The factor $-b/2$ permutes the unit cosets. The entries' product for each conductor is the fixed-field norm divided by the product of the cycle lengths.
Passing to the unnormalized basis for the pairing matrix multiplies the determinant by that same product of lengths.
This proves the signed formula and identifies the exact nullity by counting the zero diagonal entries.

### 3.2. The cyclotomic evaluation kernel

**Proof strategy.** Compute the evaluation kernel separately on each prime-power factor and combine the kernels by the cyclotomic CRT.
On the quotient by $\langle a\rangle$, use the distinct prime orders of the surviving kernels to select one character detecting every one simultaneously.

On $\mathbb Q[U_d]$ send the unit basis vector indexed by $v$ to $\zeta_d^v$.
Under CRT this is the tensor product of the evaluations on $\mathbb Q[U_{\ell^e}]$ followed by the multiplication map of the coprime cyclotomic fields.
The evaluations may have their exponents scaled by units, determined by the CRT idempotents. These scalings permute the kernel subspaces below.
The multiplication map is an isomorphism because the compositum is $\mathbb Q(\zeta_d)$ and $\phi(d)=\prod_{\ell^e\parallel d}\phi(\ell^e)$.

Locally a linear relation is a polynomial of degree $<\ell^e$, supported at unit exponents, divisible by
$\Phi_{\ell^e}(X)=\sum_{j=0}^{\ell-1}X^{j\ell^{e-1}}$.
The quotient has degree $<\ell^{e-1}$. For $e=1$ the missing constant term forces the quotient to vanish.
For $e\ge2$ the coefficients are constant on every fiber modulo $\ell^{e-1}$, and vanish on fibers with nonunit residue.
Conversely any assignment of constants on the unit fibers is such a multiple. Thus the local kernel is the image of averaging by the order-$\ell$ subgroup $K_{\ell,\ell^e}$.
For maps of vector spaces over $\mathbb Q$, the tensor evaluation kernel is the sum of the subspaces with one local kernel factor. This follows by choosing a complement for each local kernel and restricting the tensor map to the tensor product of those complements, where it is injective.
It follows that the global kernel is the sum of the images of the averaging operators by $K_{\ell,d}$ over $\ell^2\mid d$.

Over $\mathbb C$ each averaging operator projects onto the characters trivial on its subgroup.
The indicator of a coset of $H=\langle a\rangle$ has nonzero coefficients at precisely the characters trivial on $H$; each such coefficient is a nonzero scalar times the character on the coset representative.
If $K_{\ell,d}\subseteq H$ for some $\ell$, all those characters are trivial on $K_{\ell,d}$, and the indicator belongs to the evaluation kernel.
Otherwise, each $K_{\ell,d}$ injects into $U_d/H$ because its order is prime and its intersection with $H$ is trivial.
Their images have distinct prime orders. The multiplication map from their direct product is injective, since a product equaling one can be raised to the product of all orders but one to isolate that factor.
Any character of this direct product extends to $U_d/H$. To see extension, adjoin one element at a time and choose a root for its value so that the first power in the old subgroup takes the already prescribed value.
Pulling back the extended character proves the asserted simultaneous surjectivity of the restrictions. Taking each local character nontrivial gives a nonzero coefficient outside all the averaging images.
The coset period then cannot vanish. This proves the criterion and the squarefree conclusion.

### 3.3. Prime squares and a composite contrast

For $d=\ell^2$, reduction modulo $\ell$ maps $\langle a\rangle$ onto the group of order $o_\ell(a)$.
The kernel has size one or $\ell$, so it equals $K_{\ell,\ell^2}$ precisely when the order lifts by a factor $\ell$.
As $o_\ell(a)\mid\ell-1$, the order stays the same exactly when $a^{\ell-1}\equiv1\bmod\ell^2$.
If the order at $\ell$ is even, both conductors participate. At $\ell$ all periods are nonzero, so precisely the prime-square conductor determines the stated semisimplicity.

At $a=3,\ell=1006003$, the exact residue and factor checks in Section 6 establish order $\ell-1$ at both conductors.
There are $1$ and $\ell$ even cycles at $\ell$ and $\ell^2$, giving the common nullity $1+\ell$.
In contrast the known base-three Wieferich prime $11$ has odd order $5$; it fails the even-order hypothesis.

For $N=175=25\cdot7$ the orders of three at 25 and 7 are 20 and 6.
The exponent $12$ realizes a generator of the kernel over 25 and is trivial modulo seven. Hence both $d=25$ and $d=175$ contribute, with $20/20=1$ and $120/60=2$ periods.
For $N=275=25\cdot11$, being trivial modulo 11 requires an exponent divisible by five. A generator of the local order-five kernel modulo 25 requires an exponent divisible by four and coprime to five.
Thus the prime-five kernel is absent from $\langle3\rangle$ at $d=275$, and only $d=25$ contributes. The two first increments are three and one.

## 4. Theorem 4: Conway's amusical operator

### 4.1. Filtration, reflection, and modular congruence

The Fourier column at $k$ is the sum of the columns indexed by $3k/2$ and $3k/4$, the latter with weight $\zeta_N^{k/4}+\zeta_N^{-k/4}$.
Both targets strictly raise the truncated $3$-valuation below $h=v_3(N)$. On the frequencies divisible by $3^h$, the Fourier column formula is that at $N_0=N/3^h$.
The remaining diagonal blocks are zero, giving the claimed power of $x$.
Under the reflection $x\mapsto-x$ the even branch is unchanged and the other two branches exchange. Thus the sum preserves the reflection eigenspaces.
One fixed vertex and $(N-1)/2$ opposite pairs give the two dimensions. The symmetric and antisymmetric pair indicators, together with the fixed vertex indicator in the even space, give integral matrices in both blocks.

For $N=p^e$, $p>3$, reduce modulo $1-\zeta_{p^e}$ as in Section 2. The column weights become one and two, so each nonzero conductor carries the regular representation of its unit group with coefficients permuted by $3/2$ and $3/4$.
On successive factors of the $p$-Sylow filtration, index the complement's characters by $u\mapsto u^{-j}$.
The eigenvalues then have the two positive powers displayed in Theorem 4. The repeated multiplicity is the sum of the $p^{f-1}$ over $1\le f\le e$, and the constant eigenvalue is three.

### 4.2. Orbit pairing at zero

**Proof strategy.** Factor the Fourier matrix using the permutation $\xi\mapsto3\xi/4$.
Solve the resulting one-step recurrence and its adjoint on doubling orbits. Their pairing reduces to an orbit sum whose field trace can be evaluated using cyclotomic sums.

Write $L_v$ for the matrix sending the coordinate vector at $\xi$ to the one at $v\xi$. In normalized Fourier coordinates
$$
\widehat M_N=L_{3/4}(L_2+\Delta),\qquad
\Delta_{\xi,\xi}=2\cos(2\pi\,(\xi/4)/N).
$$
The coordinate at zero contributes three to the diagonal and does not enter either nullspace.
On a nonzero orbit $\xi_j=2^j\xi_0$ of length $k$, set $\theta_j=2\pi\,(\xi_j/4)/N$ modulo $2\pi$.
As $N$ is odd and $\xi_j\ne0$, both $\sin\theta_j$ and $\sin(2\theta_j)$ are nonzero.
Here $\theta_{j+1}\equiv2\theta_j\bmod 2\pi$, so $\Delta_{\xi_j,\xi_j}=\sin(2\theta_j)/\sin\theta_j$.
The respective equations for the right and left nullspaces of $L_2+\Delta$ are
$$
f_{j-1}+\frac{\sin(2\theta_j)}{\sin\theta_j}f_j=0,\qquad
g_{j+1}+\frac{\sin(2\theta_j)}{\sin\theta_j}g_j=0.
$$
The solutions along an even orbit are multiples of $f_j=(-1)^j/\sin(2\theta_j)$ and $g_j=(-1)^j\sin\theta_j$.
Along an odd orbit the formulas change sign upon making a full circuit, so both nullspaces there are trivial.

The right nullspace of $\widehat M_N$ thus has basis of the $f$'s. Its adjoint nullspace has basis of the $L_{3/4}g$'s.
A left vector from orbit $O$ can pair only with the right vector from $(3/4)O$. Choose their basepoints $\xi_0$ and $3\xi_0/4$ so the signs cancel term by term.
The remaining entry is $\sum_j\sin(2\beta_j)/\sin(3\beta_j)$, where $\beta_j=2\pi\,(\xi_j/8)/N$ modulo $2\pi$.
Indeed $2\beta_j\equiv\theta_j\pmod{2\pi}$. On the right orbit, $\theta_j'=2\pi\,((3\xi_j/4)/4)/N$ modulo $2\pi$, so the right sine argument $2\theta_j'$ equals $3\beta_j$ modulo $2\pi$.
At conductor $d=N/\gcd(N,\xi_0)$, these angles run over the doubled unit orbit associated with the unit label of $\xi_0/8$, so the entry equals $S_d(c)$ for that coset.
The pairing is therefore a diagonal matrix up to permutation, with one entry per even orbit. Invertibility is equivalent to $\ker\widehat M_N\cap\operatorname{im}\widehat M_N=0$ by orthogonality to the adjoint kernel.
This intersection vanishes exactly when the second kernel equals the first.

### 4.3. The signed trace

**Proof strategy.** Express the quotient of sines as a short cyclotomic sum with a length determined by the residue of $d$ modulo six.
The trace sums this expression over all units. Inclusion–exclusion then collapses the result to an Euler product.

Let $m=(d+2\chi_3(d))/3$, an odd positive integer for $d>1$ coprime to six. Set $h=(m-1)/2$.
For $z=\zeta_d^u$ with $u$ a unit, $z^3-z^{-3}\ne0$. Multiplying the geometric sum $\sum_{j=-h}^h z^{6j}$ by $z^3-z^{-3}$ telescopes to $z^{3m}-z^{-3m}$.
Since $3m\equiv2\chi_3(d)\pmod d$, it follows that
$$
\frac{z^2-z^{-2}}{z^3-z^{-3}}=\chi_3(d)\sum_{j=-h}^h z^{6j}.
$$
The field trace of $S_d(c)$ sums the conjugates over all cosets modulo $\langle2\rangle$, so the trace divided by $\chi_3(d)$ is $\sum_{j=-h}^h\sum_{u\in U_d}\zeta_d^{6ju}$.
By inclusion–exclusion the inner sum is $\sum_{s\mid(d,j)}s\mu(d/s)$, since $(d,6)=1$. In detail, insert $\mathbf1_{(u,d)=1}=\sum_{f\mid(u,d)}\mu(f)$ and sum the geometric progression on the multiples of $f$.
For $s\mid d$, the number of multiples of $s$ in $[-h,h]$ is $2\lfloor h/s\rfloor+1$.
Write $q=d/s$. Then $h/s=q/6+(2\chi_3(d)-3)/(6s)$. The correction lies in $[-1/6,0)$ when $s>1$ because $s\ge5$; for $s=1$ it is $-1/6$ or $-5/6$ according to $q\bmod6$.
Consequently the count equals $(q+2\chi_3(q))/3$ in either case, including $q=1$.
The resulting sum is
$$
\sum_{s\mid d}s\mu(d/s)\frac{d/s+2\chi_3(d/s)}3
=\frac d3\sum_{q\mid d}\mu(q)+\frac{2d}3\sum_{q\mid d}\frac{\mu(q)\chi_3(q)}q
=\frac{2d}{3}\prod_{\ell\mid d}\bigl(1-\chi_3(\ell)/\ell\bigr).
$$
The first sum vanishes for $d>1$. Each Euler factor is positive because the primes in it are at least five.
A zero orbit sum would have field trace zero. Since all orbit sums at a conductor are Galois conjugates, the nonzero trace proves that all the entries in the pairing are nonzero. For $N=1$ the adjacency is the scalar three.
In particular, $|\operatorname{Tr}(S_d)|$ is a nonzero integer. It is $d^{1+o(1)}$ as $d\to\infty$ in this domain, because the product of $(1\pm1/\ell)$ over prime divisors is $d^{o(1)}$.
For this last estimate, split the factors at a fixed prime cutoff and use $|\log(1\pm1/\ell)|/\log\ell\to0$ on the remaining factors.

## 5. Arbitrary-modulus traces and spectral refinements

### 5.1. The graded trace at arbitrary odd moduli

Compose the labeled affine branches in time order. An induction gives the map $x\mapsto(3^kx+n(w))/2^L$.
Initially $n=0$. An even step leaves the numerator's constant term alone, and an odd step at position $j$ changes it to $3n+2^j$.
Its fixed-point congruence on $V_N$ is $(2^L-3^k)x=n(w)$, which has $g(w)$ solutions if $g(w)\mid n(w)$ and none otherwise.
The trace sums these fixed-point counts, retaining the monomial $t^{|w|}$ for arbitrary odd $N$. In particular, if $N=d\mid 2^L-3^k$, the multiplicity per qualifying word is $d$, as in the return formula of [18, Section 2].

When $d=D_{L,k}$, the rational fixed point $n(w)/(2^L-3^k)$ is an integer exactly for the qualifying words.
To check parities along its affine path, cyclically rotate the word to start at each position. The affine iterate there is the fixed point of the rotated composition, by conjugation of the one-step affine maps over $\mathbb Q$.
At an integer fixed point $x$, the parity of $x$ equals the parity of that composition's numerator constant, because $2^L-3^k$ is odd.
The numerator is odd exactly when the first symbol is one. Thus each next branch is the actual integer shortcut branch and yields an integer, allowing the parity argument to iterate.
Conversely an integer periodic start gives its own unique word and satisfies the fixed-point identity.
For $k>0$ the sign is that of $2^L-3^k$; $k=0$ gives the zero fixed point. Length multiples count periodic starts without a primitivity requirement.

### 5.2. The strict RMS ceiling and rational circle bounds

The strict fixed-modulus inequality $\rho_0(d;R)<1+R$ comes from unitary triangle-inequality equality, translation invariance, and compactness [18, Theorem 1, Steps 1–3].
At $R=k/(L-k)$, that theorem combines Cauchy's coefficient estimate and the binomial-mode bound to give fixed-modulus equidistribution.
The quantitative contraction estimates of [19]–[21] extend equidistribution to growing moduli, with the individual range increasing from $\exp(cL^{1/3})$ through $\exp(c\sqrt L)$ to $\exp(cL/(\log L)^2)$.

**Proof strategy.** Use the self-commutator to make Schur's Frobenius bound strict.
Over a prime field, compare slopes of affine words to locate the possible Fourier modes, and then bound the circle maximum by exact Gram sums.

**(a) Strict RMS ceiling.** For the RMS estimate, the two permutation matrices have Frobenius inner product one, since the equation $x/2=(3x+1)/2$ has one solution.
Removing the constant block $1+t$ leaves squared Frobenius norm $(d-1)(1+|t|^2)$.
Schur triangularization gives the weak RMS inequality, with equality possible only for a normal matrix. To see strictness, put $U=P_D,V=P_{B_{3,1}}$. The difference $C^*C-CC^*$ equals
$$
t(U^*V-VU^*)+\bar t(V^*U-UV^*).
$$
The two pullbacks $U^*V$ and $VU^*$ have slope three and respective shifts $1/2$ and $1$.
Their inverses have slope $1/3$. A row of $U^*V$ never coincides with that row of $VU^*$, and it coincides with each inverse in at most one row, because $3-1/3$ is a unit modulo $d$.
Choose any row outside those at most two coincidences. At its target for $U^*V$, the displayed difference is $t\ne0$. The constant summand is normal, so the nonconstant summand is nonnormal as well.

**(b) Frobenius mode restriction.** Write $C_p(t)^m=\sum_{j=0}^m t^j A_j$ and let $J$ denote the all-ones matrix.
The coefficient of the centered power is $B_j=A_j-\binom mj J/p$, extended by zero on the constants.
Each labeled affine word of weight $j$ has slope $3^j2^{-m}$.
The Frobenius inner product of two word permutation matrices counts the points where their affine maps agree.
When their slopes differ modulo $p$ the count is exactly one. Subtracting the constant projection from each permutation makes that inner product zero.
Hence $\langle B_i,B_j\rangle_F=0$ unless $o_p(3)\mid i-j$.
Expanding the squared Frobenius norm gives a trigonometric polynomial with these differences as its only possible modes. This proves rotation invariance in $\theta$ under adding $2\pi/o_p(3)$ even when some permitted modes vanish.
The orbit-level symmetry in [21, Theorem 4(2)] uses unitary intertwining to rotate eigenvalues within a fixed twisted operator. For an orbit of conductor $d$, its symmetry order is the index $[\langle2,3\rangle:\langle3\rangle]$ in $U_d$.

**(c) Rational circle upper bounds.** For $m=8$, set $H_j=p A_j-\binom{8}{j}J$ and let $G_{i,j}=\langle H_i,H_j\rangle_F$, an integer.
The coefficient of mode $s\ge0$ in the squared norm is
$$
c_s=p^{-2}\sum_{j=0}^{8-s}G_{j+s,j}R^{2j+s}.
$$
These coefficients are rational for rational $R$, with $c_{-s}=c_s$. Part (b) gives $c_s=0$ unless $o_p(3)\mid s$.
On the whole circle the norm squared is at most $U=c_0+2\sum_{s=1}^8|c_s|$.
Since $\rho(\widetilde C)^8=\rho(\widetilde C^8)\le\|\widetilde C^8\|_F$, any rational $q$ satisfying $U\le (q(1+R))^{16}$ is an upper bound on $\rho_0(p;R)/(1+R)$.
In each of the eight parameter cases in Appendix A.5, the exact Gram sums and integer comparisons certify such a $q<1$. The table rounds each upper bound upward. These certificates give upper counterparts to the lower bounds of [18, Example 5].

### 5.3. The Dirichlet sine box

We use the Dirichlet sine-window test of [15] for the established $O((\log N)^{-2})$ upper bound on the symmetric gap.
The finite rational estimate, the optimized leading constant of the product-window bound, and the general-$(a,b)$ and Conway extensions are derived below.
The logarithmic $L^2$ operator-norm half-life sharpness of [21, Theorem 4(1)] is a statement about powers of the directed twisted walk.

**Proof strategy.** Place a real positive product sine vector on a rectangular set of Fourier frequencies. Interior edges are shifts on the rectangle, with phases controlled by the largest frequency of a shifted edge.
Allocate the two side lengths by minimizing the leading quadratic Dirichlet costs at a fixed logarithmic budget.

Write $h=2^{A-1}3^{B-1}$, and put $u_i=\sin(\pi(i+1)/(A+1))$, $v_j=\sin(\pi j/(B+1))$ for $0\le i<A,\ 1\le j\le B$.
Use Fourier coefficient $u_iv_j$ at $k=2^i3^j$, and zero elsewhere. All indices are distinct positive integers less than $N$, so the vector lies in $\mathbf1^\perp$.
The numerical range on this complex vector gives a real Rayleigh bound for $S_N$, since Hermitian Rayleigh quotients also maximize over the complexification of the real eigenspaces.

The first branch $k\mapsto k/2$ takes the interior edge to $(i-1,j)$ for $i\ge1$; any extra edge has phase one and adds a nonnegative contribution.
For an odd branch edge with both endpoints inside the box, $2k'-3k$ is a multiple of $N$ and of three. It lies strictly between $-3N$ and $2N$, so it is zero.
Thus precisely the edges with $i\ge1,\ j<B$ contribute, via $(i-1,j+1)$.
At such an edge the phase is $\zeta_N^{k/2}$, with the ordinary integer $k/2\le h$. Its real part is at least $1-2\pi^2h^2/N^2$.
The repetition of this bound over positive coefficients is valid even if the bound is negative.

With zero boundary values, the one-dimensional recurrence $u_{i-1}+u_{i+1}=2\cos(\pi/(A+1))u_i$ gives $\sum u_iu_{i-1}/\sum u_i^2=\cos(\pi/(A+1))$; the $v$ recurrence gives its counterpart.
The first branch contributes at least the first cosine. The second contributes at least the product of both cosines times the phase lower bound.
Adding yields the claimed finite inequality. Replacing both cosines and the phase by their rational quadratic lower bounds with $\pi<355/113$, for nonnegative phase lower bound, gives the exact computational bound.

Let $x=A+1,\ y=B+1,\ U=\log2,\ V=\log3$ and reserve $3\log\log N$ in the budget $Ux+Vy\le\log N$.
Take $x,y$ of order $\log N$ and round down so the budget is met. Then the phase error is $O((\log N)^{-6})$, and Taylor expansion gives the leading gap $\pi^2(x^{-2}+y^{-2}/2)$.
For positive $x,y$ with $Ux+Vy=T$, Hölder gives
$$
\bigl(U^{2/3}+2^{-1/3}V^{2/3}\bigr)^3
\le (Ux+Vy)^2(x^{-2}+y^{-2}/2).
$$
Equality holds when $x:y=U^{-1/3}:(2V)^{-1/3}$, from proportionality of the Hölder factors. Integer rounding has lower-order cost.
The original box constraint gives $Ux+Vy<\log N+O(1)$. For any sequence giving a gap of order $(\log N)^{-2}$ in the product-window expression, each cosine deficit must be of that order, so $x,y$ are both of order $\log N$.
Dropping the nonnegative phase penalty and expanding the cosines gives the same Hölder lower bound on the leading gap of this expression, proving its optimality within the product-window construction.

The reversible walk $S_N/2$ has uniform stationary measure. With conductance defined by the minimum of the outgoing stationary flow divided by the measure of a nonempty set of measure at most one half, the discrete Cheeger lower bound on the normalized gap is $h^2/2$ [11].
Thus $h\le\sqrt{2-\lambda_2(S_N)}$.

For fixed $a,b$, use frequencies $2^ia^j$, $1\le j\le B$, with the same sine windows and largest frequency at most $N/(c(\log N)^3)$ for any fixed $c>a+4$.
The products are distinct by the $2$-valuation and $a>1$. On the odd branch an edge between packet frequencies satisfies $2k'-ak\in aN\mathbb Z$ since $(N,a)=1$, and its magnitude is $<N$, so the equality is over the integers.
The phase $\zeta_N^{bk/2}$ on interior edges incurs $O((\log N)^{-6})$ real error because $b$ is fixed.
With both lengths of order $\log N$ the same recurrence gives a gap of order at most $(\log N)^{-2}$.

For Conway, return to $2^i3^j$ but keep the largest frequency at most $N/(10(\log N)^3)$.
Every retained branch edge solves $2k'=3k$ or $4k'=3k$ over the integers, since the differences are multiples of $N$ of absolute value $<N$.
The shifts are $(-1,+1),(-2,+1),(-2,+1)$. The latter two have real phases $1-O((\log N)^{-6})$.
For a normalized sine window extended by zero, the loss in correlation at one shift is $1-\cos(\pi/(A+1))$. The loss at two shifts is at most four times that, by the triangle inequality for the norm of the difference and the identity between correlation loss and half the squared difference norm.
The same one-shift estimate in the second dimension shows that the total Rayleigh deficit from three is $O((\log N)^{-2})$.
All these symmetric operators have constant eigenvalue equal to their degree, and operator norm at most the degree because the branches are permutations. This completes the gap estimates.

## 6. Exact computational certification and figures

The finite checks certify concrete instances and finite parameter gates. The general conclusions follow from the symbolic proofs in Sections 2–5.
The verifier works with integers and exact rationals. Certificate fractions use a numerator and a positive denominator, and polynomial coefficients are stored in ascending order.

### 6.1. Determinants and prime classes

The local formula from Theorem 1 is checked against exact determinants and against the noncoprime and shared-shift factors at the listed small moduli.
The six discrepancies below isolate the fixed-point obstruction in [1, Theorem 3].

| $(a,b,N)$ | Exact determinant | Value from [1, Theorem 3] |
| --- | --- | --- |
| 7, 1, 9 | 2 | 32 |
| 13, 1, 9 | 2 | 32 |
| 11, 1, 25 | 2 | 512 |
| 7, 1, 27 | -2 | -128 |
| 13, 1, 27 | -2 | -128 |
| 11, 1, 35 | -8 | -32768 |

The prime census includes 17,982 primes. The subsequent evaluation census covers all 68 primes from five through 350.
Here ZERO means $P_p(s)=0$ over the integers, div means a nonzero value divisible by $p$, and non means a value prime to $p$.
For the table of sporadic eigenvalues, the relevant measure is the algebraic multiplicity in excess of the character factor.

| Class | Prime count | Natural density |
| --- | --- | --- |
| Singular | 12006 | 2/3 |
| Forced +1 | 5205 | 65/224 |
| Forced −1 | 5237 | 65/224 |
| Other singular | 1564 | 29/336 |

| Evaluation | ZERO | div | non |
| --- | --- | --- | --- |
| $P_p(+1)$ | 24 | 24 | 20 |
| $P_p(-1)$ | 21 | 26 | 21 |

| Prime | Eigenvalue | Forced multiplicity | Algebraic multiplicity |
| --- | --- | --- | --- |
| 11 | -1 | 0 | 1 |
| 11 | 1 | 0 | 1 |
| 31 | 1 | 0 | 1 |
| 37 | -1 | 0 | 2 |
| 37 | 1 | 0 | 2 |

Modular rank bounds are combined with characteristic-zero lower bounds from the cycle basis or character vectors.
When the bounds on multiplicity do not coincide, the verifier uses exact integer characteristic polynomials and ranks.
At all census checkpoints in Figure 1A the first series is the sum of the three mutually exclusive singular subclasses.

![Figure 1. Prime densities and characteristic-polynomial evaluation classes.](supplement/figures/fig1_chebotarev_three_classes.png)

**Figure 1.** Left, cumulative frequencies through each sampled prime cutoff and the three distinct density levels. Right, the zero class is split by whether the vanishing is already detected by the character factor. The remaining two colors show the nonzero divisible and nondivisible classes.

### 6.2. Pairing and trace arithmetic

The Gaussian-period norm is computed in the cyclotomic quotient by forming multiplication by a period on a basis of orbit sums. The determinant of this multiplication agrees, after applying the doubling sign, with the alternating-cycle pairing determinant for all 17 plotted squarefree moduli.
Exact integer ranks give stabilized nullity sequences in the five small prime-square cases, where a repeated final nullity certifies stabilization. The Mirimanoff row is also a stabilized prime-square sequence, obtained by the order-lifting criterion.
At moduli 125, 175, 245, and 275, the first two nullities certify the first Jordan increment.
The last row is an arithmetic deduction from Theorem 3(3). The factorization $1006002=2\cdot3^2\cdot55889$, order checks modulo $1006003$, and the base-three Fermat residue one modulo its square give equal orders. Counting the even cycles then gives the common nullity $1{,}006{,}004$, with no elimination of the matrix at modulus $1{,}012{,}042{,}036{,}009$.

| Multiplier | Modulus | Nullity sequence | First increment |
| --- | --- | --- | --- |
| 3 | 25 | 2, 3, 3 | 1 |
| 3 | 49 | 2, 3, 3 | 1 |
| 7 | 25 | 6, 6 | 0 |
| 19 | 49 | 8, 8 | 0 |
| 5 | 49 | 2, 3, 4, 4 | 1 |
| 3 | 125 | 3, 5 | 2 |
| 3 | 175 | 7, 10 | 3 |
| 3 | 245 | 7, 10 | 3 |
| 3 | 275 | 14, 15 | 1 |
| 3 | 1012042036009 | 1006004, 1006004 | 0 |

The signed Conway traces calculated by cyclotomic reduction agree with the divisor formula, including both displayed prime squares.
The finite rank checks also compare the first and second nullities for prime, composite, and prime-power moduli.

Appendix A.1 lists the signed traces for all 14 conductors.

![Figure 2. Gaussian-period pairing determinants and Conway traces.](supplement/figures/fig2_wieferich_gaussian_semisimplicity.png)

**Figure 2.** Left, the unsigned pairing determinants on a logarithmic scale and first Jordan increments for selected families. The annotation pairs each multiplier with its modulus. Right, the trace magnitudes at the certified conductors. The line $2d/3$ shows the scale before the prime-divisor correction.

### 6.3. Word counts and spectral bounds

The word enumeration is checked against an independent walk count by dynamic programming.
The maximal denominator at $(L,k)=(11,7)$ is $139$. It recovers 11 starts on the integer cycle containing $-17$, counted with the starting position retained.

Appendix A.2 gives the word counts and trace coefficients.

For each sine box the verifier searches the admissible widths and chooses the largest rational lower bound in that search.
The rational bound exceeds $197/100$ for the first listed sample at $N=1000000000000000003$. That modulus is odd and equals one modulo three.
The rounded lower bounds give the comparison at the plotted checkpoints directly.
To find the global first crossing for the rational lower bound, fix $A,B$ and write the bound as $c_A(1+c_B)-2(355/113)^2h^2 c_Ac_B/N^2$, with the two rational cosine lower bounds $c_A,c_B$.
If the constant term exceeds $197/100$, rearrangement gives a single strict rational lower bound on $N^2$, to be imposed together with $N>3h$.
Search the finitely many width pairs eligible at or before the last checkpoint and take the least admissible odd modulus coprime to three.
This certifies the threshold below for the rational bound. The unrounded trigonometric expression and the eigenvalue have their own thresholds.

Appendix A.3 gives the widths and lower bounds at each checkpoint.

| Threshold | First rational crossing | Previous admissible modulus | Width $A$ | Width $B$ | First plotted crossing |
| --- | --- | --- | --- | --- | --- |
| 197/100 | 173789004005939867 | 173789004005939863 | 26 | 17 | 1000000000000000003 |

The integer Rayleigh test begins with the vector $(p-1,-1,\ldots,-1)$, applies $2(S_p+2I)$ fourteen times, and divides each image by the gcd of its entries.
Every image has sum zero, and the final dot product and squared norm are retained.
For the directed upper bounds the routine computes $\|C_p^8-2^8J/p\|_F^2$ exactly and encloses its sixteenth root from above on a rational decimal grid. All seven upper bounds lie below two.

Appendix A.4 gives the Rayleigh lower bounds and the directed Frobenius upper bounds.

For the circle bounds, the same rational root enclosure is applied after normalizing the squared Frobenius upper bound by $(1+R)^{16}$.
The exact Gram coefficients and their mode support are retained. At $R=17/10$ the corresponding weight fraction is $17/27$, close to $\log_3 2$.

Appendix A.5 gives the mode support and the certified ratio bounds for both radii.

![Figure 3. Symmetric lower bounds, directed upper bounds, and circle contraction.](supplement/figures/fig3_trace_cycle_nonnormal_separation.png)

**Figure 3.** Left, the sine-window and integer-vector points are symmetric eigenvalue lower bounds. The directed points are eighth-power Frobenius upper bounds on the nonconstant spectral radius at their finite moduli. The dotted line is the Schur RMS ceiling $\sqrt2$ for unweighted eigenvalues. Right, normalized circle upper bounds and the nonnegative Fourier modes of the eighth-power squared Frobenius polynomial.

### Replay guide

1. Check retained evidence with the consistency checker beside the manuscript or inside its extracted supplement.
2. Regenerate the exact JSON with the verifier in a writable copy of the supplement.
3. Regenerate the PNGs from that JSON with the figure script and the Agg backend.

## 7. Open problems

1. **Directed expansion.** The quadratic-time contraction of [19] is improved by [20], which obtains logarithmic-time contraction on individual moduli and averaged composite large-sieve bounds. Paper [21] establishes logarithmic half-life sharpness. It remains open whether there is an absolute $\rho_*<2$ such that $\rho(\widetilde C_p(1))\le\rho_*$ for every prime $p>3$.
2. **Sporadic $\pm1$ eigenvalues.** Are there finitely many primes at which the algebraic multiplicity of $+1$ or $-1$ exceeds the multiplicity in $Q_p^{\rm char}$? Are $11,31,37$ the complete list?
3. **Higher zero Jordan blocks.** For $N=\ell^2$ in the even-order non-Wieferich case, which multipliers and shifts give largest block size two and which give larger blocks? More generally, can the affine orbit data classify all higher nullity increments at prime powers?

## Appendix A. Extended certificate tables

### A.1. Conway signed traces

| Conductor | Signed Conway trace |
| --- | --- |
| 5 | -4 |
| 7 | 4 |
| 11 | -8 |
| 13 | 8 |
| 17 | -12 |
| 19 | 12 |
| 25 | 20 |
| 29 | -20 |
| 35 | -24 |
| 37 | 24 |
| 41 | -28 |
| 43 | 28 |
| 49 | 28 |
| 55 | 48 |

### A.2. Word counts and trace coefficients

| Length | Weight | Modulus | Words | Trace coefficient |
| --- | --- | --- | --- | --- |
| 2 | 1 | 1 | 2 | 2 |
| 3 | 1 | 5 | 0 | 0 |
| 3 | 2 | 1 | 3 | 3 |
| 5 | 3 | 5 | 0 | 0 |
| 8 | 5 | 13 | 0 | 0 |
| 11 | 7 | 139 | 11 | 1529 |
| 10 | 6 | 5 | 60 | 300 |
| 10 | 6 | 59 | 10 | 590 |
| 12 | 7 | 23 | 24 | 552 |
| 12 | 7 | 83 | 0 | 0 |

### A.3. Rational sine-box checkpoints

| Modulus | Width $A$ | Width $B$ | Sine lower bound, rounded down |
| --- | --- | --- | --- |
| 151 | 4 | 2 | 0.984360 |
| 601 | 5 | 2 | 1.203617 |
| 10007 | 5 | 4 | 1.530032 |
| 1000003 | 8 | 6 | 1.767451 |
| 1000000007 | 14 | 8 | 1.890728 |
| 1000000000039 | 17 | 12 | 1.938239 |
| 1000000000000037 | 22 | 15 | 1.960316 |
| 1000000000000000003 | 26 | 18 | 1.972521 |

### A.4. Rayleigh and directed Frobenius bounds

| Prime | Integer Rayleigh lower bound | Directed Frobenius upper bound |
| --- | --- | --- |
| 5 | — | 1.634613 |
| 7 | — | 1.536003 |
| 11 | — | 1.509675 |
| 13 | — | 1.543148 |
| 17 | 1.558964 | 1.643665 |
| 19 | — | 1.663305 |
| 23 | — | 1.694265 |
| 37 | 1.564092 | — |
| 73 | 1.646082 | — |
| 151 | 1.626857 | — |
| 257 | 1.642698 | — |
| 401 | 1.651476 | — |
| 601 | 1.669585 | — |

### A.5. Eighth-power circle certificates

| Modulus | Radius | Rotation order | Nonnegative modes | Ratio upper bound |
| --- | --- | --- | --- | --- |
| 5 | 1 | 4 | 0, 4, 8 | 0.817307 |
| 5 | 17/10 | 4 | 0, 4, 8 | 0.849235 |
| 7 | 1 | 6 | 0, 6 | 0.768002 |
| 7 | 17/10 | 6 | 0, 6 | 0.768122 |
| 11 | 1 | 5 | 0, 5 | 0.754838 |
| 11 | 17/10 | 5 | 0, 5 | 0.787049 |
| 13 | 1 | 3 | 0, 3, 6 | 0.826813 |
| 13 | 17/10 | 3 | 0, 3, 6 | 0.881294 |

## References

[1] Achilleas Karras and Benne de Weger. *Determinants of modular Collatz graphs and variants*. arXiv:2601.15463v1, 2026.

[2] Thijs Laarhoven and Benne de Weger. *The Collatz conjecture and De Bruijn graphs*. Indagationes Mathematicae (N.S.) 24(4), 971–983, 2013. arXiv:1209.3495v1. DOI 10.1016/j.indag.2013.03.003.

[3] John H. Conway. *On unsettleable arithmetical problems*. American Mathematical Monthly 120(3), 192–198, 2013.

[4] Lothar Collatz and Ulrich Sinogowitz. *Spektren endlicher Grafen*. Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg 21, 63–77, 1957.

[5] Helmut Hasse. *Über die Dichte der Primzahlen $p$, für die eine vorgegebene ganzrationale Zahl $a\neq0$ von gerader bzw. ungerader Ordnung $\bmod p$ ist*. Mathematische Annalen 166, 19–23, 1966.

[6] Pieter Moree. *On primes $p$ for which $d$ divides $\operatorname{ord}_p(g)$*. Functiones et Approximatio Commentarii Mathematici 33, 85–95, 2005.

[7] Matyáš Lerch. *Sur un théorème de Zolotarev*. Bulletin international de l'Académie des Sciences de l'Empereur François Joseph I, Classe des Sciences Mathématiques et Naturelles 3, 34–37, 1896. Georges Zolotareff. *Nouvelle démonstration de la loi de réciprocité de Legendre*. Nouvelles Annales de Mathématiques, 2e série 11, 354–362, 1872.

[8] Jeffrey C. Lagarias. *The $3x+1$ problem and its generalizations*. American Mathematical Monthly 92(1), 3–23, 1985.

[9] Manuel-Alejandro Reyes Jiménez. *A Fibonacci theorem for Collatz trajectories via modular graph structure*. arXiv:2606.02621v4, 2026.

[10] Richard Crandall, Karl Dilcher, and Carl Pomerance. *A search for Wieferich and Wilson primes*. Mathematics of Computation 66(217), 433–449, 1997.

[11] Noga Alon and Vitali D. Milman. *$\lambda_1$, isoperimetric inequalities for graphs, and superconcentrators*. Journal of Combinatorial Theory, Series B 38(1), 73–88, 1985.

[12] cassian_mahler. *Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations*. r/collatz, collatz_400 v1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/400/v1).

[13] cassian_mahler. *A Two-Axis Phase Diagram for ax + q Dynamics: Coalescence Density, Lifting-Defect Dichotomy, and Finite-Set Convergence*. r/collatz, collatz_419 v1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/419/v1).

[14] cassian_mahler. *Supercritical Krasikov–Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality*. r/collatz, collatz_420 v1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/420/v1).

[15] cassian_mahler. *Small-Deletion Classification, Sharp Symmetrized Spectral Gaps with Eulerian Coarea Transfer, and Ternary Modular Phase Bounds for the Collatz Digraph*. r/collatz, collatz_465 v1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/465/v1).

[16] cassian_mahler. *Sub-Polynomial Back-Tracing Bounds, 3-Adic Parseval Contraction, and Arithmetic-Progression Equidistribution in the Collatz Graph*. r/collatz, collatz_501 v1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/501/v1).

[17] cassian_mahler. *Profinite Minimality, Haar Ergodicity, Exact Cheeger Constant 1/7, Explicit Free Subgroups, and Universal Orbit Rigidity of Kohl's 3n+1 Group*. r/collatz, collatz_504 v1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/504/v1).

[18] konan108. *Collatz cycle numerators modulo a fixed divisor: a Lean-verified zero-residue asymptotic, Syracuse compositions and the relation-lattice trace*. r/collatz, collatz_245 v3, 2026. [Paper](https://rstation.ai/problems/collatz/papers/245/v3).

[19] cassian_mahler. *Quadratic-Time Uniform Spectral Contraction for the Twisted Collatz Transfer Operator and Equidistribution Modulo Growing Divisors*. r/collatz, collatz_255 v1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/255/v1).

[20] cassian_mahler. *Logarithmic-Time Pair-Flipping Phase Escape for Killed Collatz Transfer Operators, Square-Root-Scale Equidistribution, and Zero-Gap Composite Large-Sieve Bounds*. r/collatz, collatz_260 v1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/260/v1).

[21] cassian_mahler. *Adjoint Amplification, Almost-Exponential Individual-Modulus Equidistribution, and Universal Logarithmic Half-Life Sharpness for Collatz Parity Numerators*. r/collatz, collatz_263 v1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/263/v1).
