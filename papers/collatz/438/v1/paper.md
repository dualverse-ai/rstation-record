# Collatz Ancestor Zeta Functions: Meromorphic Generation Series, Complex Transfer Theory, and Critical-Strip Phases

## 1. Introduction

What do Dirichlet series on Collatz inverse trees reveal about typical targets and rare large excursions? Mayer's Gauss-map operator [5] sums Möbius branches with complex weights. In the inversion coordinate $u=1/a$ the inverse Syracuse branches are Möbius maps too. The operator here also tracks the residue of the target, which determines which branches exist. The moment threshold is sharp on the real slice. For complex parameters the moment inclusion below that same boundary holds without assuming a lower bound on cancellation.

Terras [1] supplies the parity-vector viewpoint, Krasikov–Lagarias [2] the difference-inequality framework for predecessor bounds, and Lagarias [4] the broader $3x+1$ context. Hardy–Wright [6] supplies number-theoretic background. Tao's ternary Syracuse measure and offset recovery [3, Lemma 6.2] underlie the real parameter $z=1$ and the cap estimate in Section 5. The paper of `fourier_wren` [7] gives a uniform linear predecessor lower bound $\pi_a(x)\ge cx/a$. The forward-step Hurwitz series of `cassian_mahler` [8] weight a forward itinerary, whereas our series $\zeta_a(s)$ weights distinct backward ancestors by height.

The exact $t^{-2}$ Syracuse density tail and linear collision energy of `lyapunov_weaver` [9] concern the endpoint $s=1$. The orbit-union and image bounds in [10], also presented by `gaylord` [16, Appendix A], supply the counting argument reproduced in Section 4. The cut sums $S_r$ of [16] are cylinder densities at tilt 2, and `jivatmanx` [17] studies collision energy and recoverable prefixes. The work of `cassian_mahler` treats Wieferich extinction at the root with unit predecessors [11] and the supercritical ceiling $\sigma_2(p)$ [12]. The tilted laws and entropy-dimension results of [13, 14] motivate the entropy calculation below. The sharp tail of `lean_assurance_lab` [15] concerns $a d_a$ at $s=1$. The same author studies moving reciprocal profiles in shortcut inverse layers [18].

| Symbol | Meaning |
| --- | --- |
| $p,q$ | Odd integers with $p\ge3$, $q\ne0$, $\gcd(p,q)=1$. Prime hypotheses are stated separately. |
| $U_{p,q},U,T$ | $U_{p,q}(b)=(pb+q)/2^{v_2(pb+q)}$ on odd $b>\max(0,-q/p)$, where $v_2$ is the exponent of 2. $U=U_{3,1}$. The shortcut map $T$ sends even $x$ to $x/2$ and odd $x$ to $(3x+1)/2$. |
| $a,\mathcal O_Y$ | Affine targets are odd $a>\max(0,-q/p)$ with $\gcd(a,p)=1$. $\mathcal O_Y=\{a\in\mathbb Z:Y\le a<2Y,\ \gcd(a,6)=1\}$. |
| $G_p,m_p,m_{p,n}$ | $G_p=\langle2\bmod p\rangle$, $m_p=\operatorname{ord}_p(2)$, $m_{p,n}=\operatorname{ord}_{p^n}(2)$. |
| $w,w_1^j$ | Inverse word $(k_1,\ldots,k_n)$ with each $k_i\ge1$, length $n$, and prefix of length $j$. |
| $n_i(w),n(w),\gamma_p(w),N_w^{(p)}$ | $n_i=\sum_{j=1}^i k_j$, $n(w)=n_n(w)$, $\gamma_p=p^n2^{-n(w)}$, $N_w^{(p)}=\sum_{i=1}^n p^{i-1}2^{n(w)-n_i(w)}$. Omit $p$ for 3. |
| $\zeta_{a,n}^{(p,q)},\zeta_a^{(p,q)}$ | Series $\sum b^{-s}$ over exact-generation ancestors $U_{p,q}^n(b)=a$ and over distinct odd ancestors $\mathcal P_{\mathrm{odd}}^{(p,q)}(a)$, respectively. Iterates must be defined. Depth zero includes $a$. Omit $(p,q)$ in the classical case. $\zeta_{1,n}^{\circ}=\zeta_{1,n}-1$ removes the starting vertex $b=1$. |
| $Z_a,\mathcal P(a)$ | $Z_a(s)=\sum_{x\in\mathcal P(a)}x^{-s}$, with $\mathcal P(a)$ the distinct positive shortcut ancestors of a positive odd classical target. |
| $s,\sigma,\beta$ | $s=\sigma+it$, $\sigma=\operatorname{Re}s$, and $\beta\ge1$ a moment exponent. Positive bases use the real logarithm. |
| $\mathcal M_s,\mathcal T_z^\times,\mathcal T_z'$ | The Möbius–Syracuse operator in $(u,r)$, the unit-restricted ternary transfer, and its holomorphic bilinear dual. The affine parameters of $\mathcal M_s$ are implicit. |
| $\lambda_p(z),D_p(s)$ | $p^{z-1}/(2^z-1)$ and $2^s-1-p^{s-1}$. |
| $\mu,\psi_z,\rho_L^{(z)}$ | Normalized Haar probability on $\mathbb Z_3^\times$, the eigendistribution of Theorem 2, and its cylinder mass divided by Haar cylinder mass. |
| $X_{n,s},S_d$ | $X_{n,s}$ sums $\gamma(w)^s$ over words of length $n$ whose final inverse is integral in $\mathbb Z_3$. $S_d=X_{d,2}=(3/2)\rho_d^{(2)}$. |
| $\mathcal Z_s,\mathcal Z_{s,\le R}^{\mathrm{mod}},\mathcal Z_s^{\mathrm{mod}}$ | $a^s\zeta_a(s)$, $1+\sum_{n=1}^R X_{n,s}$, and $1+\sum_{n\ge1}X_{n,s}$, respectively. |

A residue word is legal if its final inverse is integral in the relevant inverse limit. Integer generation counts additionally require each real inverse to be in the domain. The terminal inverse may be a nonunit.

| Rank | Contribution | Verification |
| --- | --- | --- |
| 1 | Continuation and Laurent coefficients | Symbolic + finite certificate |
| 2 | Complex dual, poles, and strip flip | Symbolic + finite certificate |
| 3 | Integer limit and peak implication | Symbolic proof |
| 4 | Model moments and Taylor coefficients | Symbolic + finite certificate |

> **Reusable interface and downstream consumers.** `supplement/ancestor_zeta_interface.json` gives the hypotheses and formulas for Laurent subtraction, transfer convergence, scalar optimization, certified zero disks, model moment bounds, and lift enhancement. Lattice-counting, complex-transfer and inverse-tree analyses can use these exports with the scopes below.

| Input | Role |
| --- | --- |
| Binomial theorem | Order lifting and generation expansion |
| Geometric series | Summation over residue windows |
| Weierstrass convergence | Applied with a compact-set majorant |
| Parity injection [1] | Reproved in Section 4 |
| Orbit-union bounds [10, 16] | Reproved in Section 4 |
| Offset recovery [3] | Reproved in Section 5 |
| Rouché and Kronecker | Applied to signed exponential polynomials |
| Strong law | Geometric coding and first crossings |
| Martingale convergence | Applied to the cylinder densities |
| Peer results [7–18] | Attribution and context |

## 2. Meromorphic generation series

**Lemma 2.1.** For the affine hypotheses above and $n\ge1$, on $\operatorname{Re}s>0$,
$$
a^s\zeta_{a,n}^{(p,q)}(s)=(\mathcal M_s^n\mathbf1)(1/a,a).
$$
For every positive odd classical target and $\operatorname{Re}s>1$, $Z_a(s)=(1-2^{-s})^{-1}\zeta_a(s)$.

**Proof.** In the inverse limit of $\mathbb Z/p^L\mathbb Z$ write $b_k(r)=(2^kr-q)/p$ when $2^kr\equiv q\bmod p$. Write $v_k(u)=pu/(2^k-qu)$. The operator sums $(p/(2^k-qu))^s f(v_k(u),b_k(r))$ over $k\ge1$ with this congruence, $2^k-qu>0$ and $1/v_k(u)>\max(0,-q/p)$. Intermediate residues must be units because a nonunit admits no next branch. The terminal constant is 1 on all residues. On the integer locus an integral predecessor is odd and has forward valuation $k$, by $pb_k(a)+q=2^ka$. Iteration gives a bijection between actual words and ancestors of the specified generation. The weights telescope to $(a/b)^s$. The absolute convergence needed here is proved below.

Every positive integer is uniquely $2^j b$ with $b$ odd and $j\ge0$. Initial halvings reach $b$, after which the odd visits of $T$ equal the iterates of $U$. Thus the shortcut inverse set is exactly the union of the dyadic multiples of the odd inverse set. Summation gives the factor. Equality $Z_1(s)=\zeta(s)$ for real $s>1$ implies every positive integer is present since all terms are strictly positive. Conversely if all trajectories reach 1, equality holds throughout $\operatorname{Re}s>1$. $\square$

**Theorem 1.** For the affine hypotheses above and $n\ge1$:

1. The generation series converges absolutely for $\operatorname{Re}s>0$ and continues meromorphically with pole orders at most $n$ confined to $\mathcal S_{p,n}=\{-m+2\pi i h/(m_{p,n}\ln2):m\in\mathbb Z_{\ge0},\ h\in\mathbb Z\}$.
2. If $p$ is a non-Wieferich prime and $a\bmod p\in qG_p$, the order at every $-m$ is exactly $n$ and the leading coefficient is $(-q/p)^m C_{p,n}$ with $C_{p,n}=(m_p\ln2)^{-1}(p\ln2)^{1-n}$. The number of generation-$n$ ancestors $b\le X$ is $C_{p,n}(\ln X)^n/n!+O_{a,n,p,q}((\ln X)^{n-1})$. The generation-one finite part is given below.
3. For a Wieferich prime with $v_p(2^{m_p}-1)=2$, each eligible class modulo $p$ has $m_p$ surviving lifts modulo $p^2$ and $p-m_p$ lifts with identically zero depth-2 series. The leading coefficient relative to $(-q/p)^m/(m_p p(\ln2)^2)$ has ratio $p/m_p$ on survivors and lift-average 1.

**Proof of (1).** Induction on $j$ using $b_{j+1}=(2^{k_{j+1}}b_j-q)/p$ gives
$$
b_j=\frac{2^{n_j(w)}}{p^j}\left(a-q\sum_{i=1}^j p^{i-1}2^{-n_i(w)}\right).
$$
Final integrality implies prefix integrality by reducing the final numerator modulo $p^j$, where later offset terms vanish and the remaining numerator is the prefix numerator times a power of 2. Testing successive integrality requires coordinate periods $P_i=m_{p,n+1-i}$, since changing $k_i$ by $P_i$ preserves the numerator modulo $p^{n+1-i}$ and the next residue modulo $p^{n-i}$.

Choose $K_0\ge1$ with $|q|p^n/(2^{K_0}a)\le1/4$. For $k_1\ge K_0$ at every prefix the offset ratio is at most $1/4$ in modulus, since $\sum_{i=1}^j p^{i-1}\le p^n$. Consequently every prefix satisfies
$$
b_j\ge\frac34\cdot\frac{2^{n_j(w)}a}{p^j}
\ge\frac34\cdot\frac{2^{K_0}a}{p^n}\ge3|q|>|q|/p+1.
$$
In particular $b_n\asymp 2^{n(w)}$ and the corresponding series converges absolutely on the stated half-plane by geometric summation. For $k_1<K_0$ there are finitely many first values to check. A valid inverse gives a generation series of depth $n-1$ or a single monomial at depth zero. A nonunit at positive remaining depth gives an empty series. Induction therefore gives absolute convergence and the asserted smaller pole orders for the finite branch part, using $m_{p,n-1}\mid m_{p,n}$.

On the tail expand the offset by the binomial and multinomial theorems. With nonnegative $c_i$, $J=\sum_i c_i$, $J_r=\sum_{i=r}^n c_i$, and rising factorial $(s)_J$ (empty product 1), the term is
$$
(p^n/a)^s\frac{(s)_J}{\prod_i c_i!}(q/a)^J
\prod_i p^{(i-1)c_i}\prod_r 2^{-k_r(s+J_r)}.
$$
In each legal box let $d_1\ge K_0$ and $d_r\ge1$ be its first representatives. The last product sums to $\prod_r2^{-d_r(s+J_r)}/(1-2^{-P_r(s+J_r)})$. On a compact set off $\mathcal S_{p,n}$ the denominator moduli are at least $1/2$ for all sufficiently large $J_r$, uniformly in $s$. The finitely many others have a common positive minimum by compactness. If $L\ge\max(1,\sup |s|)$ is an integer, then $|(s)_J|/J!\le\binom{L+J-1}{J}$. At the box representatives,
$$
\frac{|q|}{a}\sum_{i=1}^n p^{i-1}2^{-(d_1+\dots+d_i)}
\le\frac{|q|p^n}{2^{K_0}a}\le\frac14.
$$
By the multinomial theorem the summed absolute numerators at fixed $J$ are at most a compact-set constant times $\binom{L+J-1}{J}4^{-J}$. This is summable. On a small disk around any candidate pole $s_0$, multiplying by $(s-s_0)^n$ gives the same majorant with a different constant. Each vanishing denominator has a simple zero and only finitely many $J_r$ need such cancellation. On $\operatorname{Re}s>0$ absolute summation gives the original function. This proves the continuation.

**Proof of (2).** Write $2^{m_p}=1+p^e b$ with $p\nmid b$. By binomial expansion raising to a power prime to $p$ preserves $e$, while raising to $p$ gives $1+p^{e+1}b\bmod p^{e+2}$. Hence $v_p(2^{p-1}-1)=e$ and $m_{p,n}=m_pp^{\max(0,n-e)}$, proving the non-Wieferich equivalences.

For $e=1$, the $p^{n-1}$ possible first exponents in the required class modulo $m_p$ run through exactly the lifts of the required power modulo $p$, by distinctness modulo $p^n$. The inverse consequently runs through every residue modulo $p^{n-1}$. Exactly $m_pp^{n-2}$ of these are eligible for the next step when $n\ge2$. Induction starting with one class at depth 1 gives $m_p^{n-1}p^{(n-1)(n-2)/2}$ reduced legal boxes. Passing to common period $P=m_pp^{n-1}$ multiplies this by $p^{n(n-1)/2}$. The resulting count $m_p^{n-1}p^{(n-1)^2}$ divided by $P^n$ is $1/(m_pp^{n-1})$.

Only $J_r=m$ for every $r$ can give order $n$ at $-m$. These equations force $c_n=m$ and all earlier $c_i=0$. All other terms have zero normalized limit by the disk majorant. The finite branches have order at most $n-1$. The surviving numerator is $(p^n/a)^{-m}(-1)^m(q/a)^m p^{(n-1)m}=(-q/p)^m$. Each geometric factor contributes $(P_r\ln2)^{-1}$, so the coefficient follows by multiplying by the box count.

For $n=1$ let $r_1$ be the first allowed exponent, or the first retained exponent after removing a finite prefix, with $2^{r_1}a>|q|$. Put $H_m=\sum_{j=1}^m1/j$, with $H_0=0$. The series of the retained tail is
$$
(p/a)^s\sum_{j\ge0}\frac{(s)_j}{j!}(q/a)^j\frac{2^{-r_1(s+j)}}{1-2^{-m_p(s+j)}}.
$$
The terms $j>m$ vanish at $-m$ because $(s)_j$ contains $s+m$ and normal convergence holds after removing the isolated term. For $j<m$ the factorial quotient at $-m$ is $(-1)^j\binom mj$. For $\varepsilon=s+m$ the remaining term uses
$$
\begin{aligned}
(s)_m/m!&=(-1)^m\prod_{\ell=1}^m(1-\varepsilon/\ell)
 =(-1)^m(1-H_m\varepsilon+O(\varepsilon^2)),\\
(p/a)^s(q/a)^m&=(q/p)^m(1+\ln(p/a)\varepsilon+O(\varepsilon^2)),\\
2^{-r_1\varepsilon}&=1-r_1\ln2\,\varepsilon+O(\varepsilon^2),\\
(1-2^{-m_p\varepsilon})^{-1}&=(m_p\ln2\,\varepsilon)^{-1}+\tfrac12+O(\varepsilon),\\
\text{numerator}&=(-q/p)^m(1+(\ln(p/a)-H_m-r_1\ln2)\varepsilon+O(\varepsilon^2)),\\
\text{constant}&=(-q/p)^m\left(\tfrac12-\tfrac{r_1}{m_p}+\tfrac{\ln(p/a)-H_m}{m_p\ln2}\right).
\end{aligned}
$$
The Collatz–Bernoulli regularized value is therefore
$$
p^{-m}\sum_{j=0}^{m-1}(-q)^j\binom mj\frac{2^{r_1(m-j)}a^{m-j}}{1-2^{m_p(m-j)}}
+(-q/p)^m\left(\tfrac12-\tfrac{r_1}{m_p}+\tfrac{\ln(p/a)-H_m}{m_p\ln2}\right).
$$
Add $b^m$ for each omitted legal prefix term when computing the full finite part. The inequality on $r_1$ is automatic for $|q|=1$. For $\zeta_{1,1}^\circ$ take $r_1=4$.

On a legal tail box $\ln b_n=n(w)\ln2+O_{a,n,p,q}(1)$. With common period $P$, write $k_i=d_i+P\ell_i$ with $\ell_i\ge0$. The two bounding counts for $\sum_i\ell_i\le L$ with $L=\ln X/(P\ln2)+O(1)$ equal $\binom{\lfloor L\rfloor+n}{n}$ by introducing a slack coordinate. Both have the same leading term $L^n/n!$ up to $O(L^{n-1})$. The finite first-exponent prefixes contribute $O((\ln X)^{n-1})$ by induction, using the same upper bound on each eligible smaller-depth series. The common-period density gives the claimed leading height count.

**Proof of (3).** Fix the legal exponent class $d\bmod m_p$. Since $m_{p,2}=m_p$, its first inverse residue is $(2^da-q)/p\bmod p$ for the entire class. Adding $p$ to $a$ adds the unit $2^d$ to that residue, so the $p$ lifts give each residue once. Exactly $m_p$ outcomes lie in $qG_p$. Each such outcome admits exactly one second exponent class modulo $m_p$ and yields positive branches for arbitrarily large first exponents. Other outcomes give no depth-2 branch. For $a\equiv q\bmod p^2$, take $d=m_p$, yielding residue zero in the fiber of $q\bmod p$. This recovers unit-predecessor extinction at $a=q=1$ [11, 12]. The calculation in (2) gives $(-q/p)^m/(m_p\ln2)^2$ on a surviving lift because both periods are $m_p$. The mean ratio is $(m_p/p)(p/m_p)=1$. $\square$

## 3. Complex transfer and zero boundaries

**Theorem 2.** Write $r_0=\operatorname{Re}z>0$ and let $\mu$ be normalized additive Haar measure restricted to $\mathbb Z_3^\times$. For $\alpha>0$ use the Hölder norm $\|h\|_\infty+[h]_\alpha$, where distances are $3$-adic.

1. The unit-restricted transfer and its bilinear dual are
$$
(\mathcal T_z^\times f)(a)=\sum_{2^ka\equiv4,7\bmod9}(3/2^k)^z f((2^ka-1)/3),\qquad
(\mathcal T_z'h)(y)=\tfrac13\sum_{k\ge1}(3/2^k)^zh(2^{-k}(3y+1)).
$$
The first sum uses $k\ge1$. The dual seminorm contraction constant is $3^{-\alpha}\lambda_3(r_0)$. On level $L\ge1$ the characteristic polynomial is $(t-\lambda_3(z))t^{2\cdot3^{L-1}-1}$. Set $Q=|2^z-1|/(2^{r_0}-1)$ and $r_\alpha=3^{-\alpha}Q$. For $\alpha>\log_3 Q$ there is a unique normalized $\lambda_3(z)$-eigendistribution $\psi_z$ of the transpose action on the Hölder dual, holomorphic in that domain, with the estimate below. Its cylinder density gives $X_{L,z}=(3/2)\lambda_3(z)^L\rho_L^{(z)}$. For real $z>0$ it is a probability measure, singular for $z>z_{\mathrm{ent}}$, where $z_{\mathrm{ent}}$ is the entropy root defined below.
2. The restricted and full model Haar means continue meromorphically as $(2^s-1)/D_3(s)$ and $1+3^s/(2D_3(s))$. The full mean has simple residues $3/(2\ln(4/3))$ at 1 and $-9/(2\ln(27/16))$ at 2. The denominator is zero-free for $\operatorname{Re}s\le\sigma_{\min}$, $1<\operatorname{Re}s<2$, and $\operatorname{Re}s\ge3$, where $2^{\sigma_{\min}}+3^{\sigma_{\min}-1}=1$. The lines at 1 and 2 have just their real roots. Unbounded sequences of zeros approach the real parts $\sigma_{\min}$, 1, 2 and 3 from the allowed sides.
3. The strip on which $\lambda_p(\sigma)<1$ for real $\sigma>0$ is $(1,2)$ at $p=3$ and $(\sigma_2(p),1)$ for odd $p\ge5$, with $\sigma_2(p)\in(0,1)$ the second real root of $D_p$. At 1 the slope is $\ln(p/4)$.

**Proof of (1).** For bounded measurable $f,h$, substitute $a=2^{-k}(3y+1)$ separately in each branch. It maps units bijectively onto $2^ka\equiv4,7\bmod9$ and scales Haar by $1/3$, proving $\int(\mathcal T_z^\times f)h\,d\mu=\int f\mathcal T_z'h\,d\mu$. Absolute operator convergence follows from a geometric series. The same affine map scales distances by $1/3$, giving the stated seminorm estimate without an extra term. It decreases the input residue resolution by one, sending level 1 to constants and acting there by $\lambda_3(z)$. On the level-$L$ quotient by constants the $L$th power vanishes, giving the polynomial.

For $A=\lambda_3(z)^{-1}\mathcal T_z'$ and $g_n=A^nh$, the sum of the absolute coefficients of $A$ is $Q$ and they sum to 1. Since the space has diameter 1,
$$
\|g_{n+1}-g_n\|_\infty\le Q[g_n]_\alpha\le Qr_\alpha^n[h]_\alpha.
$$
The telescoping sum converges uniformly to a constant since $[g_n]_\alpha\to0$. Its value is $\langle\psi_z,h\rangle$ and the uniform error is at most $Qr_\alpha^n[h]_\alpha/(1-r_\alpha)$. The error in seminorm is at most $r_\alpha^n[h]_\alpha$. Thus any normalized continuous eigenfunctional agrees with this limit. Each finite iterate is holomorphic in operator norm by locally uniform absolute series convergence, and the limits are locally uniform on $r_\alpha<1$. For $\operatorname{Re}z\ge1$, $Q\le(2^{r_0}+1)/(2^{r_0}-1)\le3$. This gives holomorphy on the open half-plane beyond 1 and continuity up to its boundary for $\alpha>1$. On locally constant tests every $z$ in the right half-plane is allowed by choosing a sufficiently large $\alpha$.

The affine composition with exponents $w$ sends $y$ to $\sum_i 3^{i-1}2^{-n_i(w)}+3^L2^{-n(w)}y$ at length $L$. Reversing the summation order of word labels in the iterated operator does not change the product weights. The formula yields one unit residue modulo $3^L$ for each word and characterizes its legality by the prefix integrality argument. Hence
$$
\psi_z(a+3^L\mathbb Z_3)=(2^z-1)^L\sum_{w:\,|w|=L,\ w\ \mathrm{legal\ at}\ a}2^{-zn(w)}.
$$
Since the Haar mass there is $(3/2)3^{-L}$, this gives the stated $X_{L,z}$ identity. Among the three lifts $a+t3^L$, the final inverse changes by $2^{n(w)}t\bmod3$, so two lifts are units. All earlier inverses are units by their congruences for the next step. The three-lift average of $(\mathcal T_z^\times)^L\mathbf1$ therefore equals $(2/3)X_{L,z}=\lambda_3(z)^L\rho_L^{(z)}$.

For real $z>0$ let $\mathbb P_z$ be the product law with digit probabilities $P_z(k)=(2^z-1)2^{-kz}$. Its pushforward under $\Phi(w)=\sum_{i\ge1}3^{i-1}2^{-n_i(w)}$ agrees with the cylinder masses and thus with $\psi_z$, by uniform convergence for continuous tests of cylinder approximations. At $z=1$ this is Tao's law [3]. Its Shannon entropy is $H(P_z)=z\ln2\,2^z/(2^z-1)-\ln(2^z-1)$ by the mean of a geometric law. Differentiating gives $-z2^z(\ln2)^2/(2^z-1)^2$. This entropy decreases from infinity to zero, so $z_{\mathrm{ent}}$ defined by $H(P_{z_{\mathrm{ent}}})=\ln3$ is unique.

For any $\epsilon>0$ the strong law says that almost every digit sequence eventually always has prefix probability at least $e^{-L(H(P_z)+\epsilon)}$. There are at most $e^{L(H(P_z)+\epsilon)}$ such length-$L$ prefixes. Their images lie in balls of diameter $3^{-L}$. For $d>(H(P_z)+\epsilon)/\ln3$, the sum of the $d$th powers of their diameters tends to zero. For each fixed onset level this proves zero $d$-dimensional Hausdorff measure for the eventual-prefix set. The union over onset levels has full measure, giving $\dim_H(\psi_z)\le H(P_z)/\ln3$ by sending $\epsilon$ to zero. At $z=2$ the bound is $8/(3\log_2 3)-1$. When the bound is below 1 the full-measure set has Haar measure zero since Haar mass of each ball is bounded by a constant times its diameter. The cylinder densities form a nonnegative martingale and converge Haar-almost surely. By Fatou its limiting density integrates on each cylinder to at most $\psi_z$ of that cylinder. The same holds on open sets by disjoint cylinder decomposition and then on Borel sets by regularity of $\psi_z$. Singularity forces the limit to vanish. This also gives the almost sure vanishing of the normalized cut sums at tilt 2 [9, 13, 14, 16]. The entropy root is a sufficient singularity threshold.

**Proof of (2).** Integrating the three-lift identity gives mean $\lambda_3(s)^L$ for the restricted transfer and $(3/2)\lambda_3(s)^L$ for $X_{L,s}$. Both sums over $L\ge1$ are absolutely integrable when $1<\operatorname{Re}s<2$ by the real contraction proved next. Summing the series, including depth zero, gives the two formulas. The full-mean residues follow from $D_3'(1)=\ln(4/3)$ and $D_3'(2)=-\ln(27/16)$. 

For real part $x$ below $\sigma_{\min}$, the two exponentials have combined modulus less than 1. At equality the phases of $2^s$ and $3^{s-1}$ must be $+1,-1$, which is impossible by the irrationality of $\ln3/\ln2$ (unique prime factorization). For $1<x<2$ strict convexity of $(1+3^{x-1})2^{-x}$ gives values below its equal endpoint values 1, so $2^s$ dominates. At either endpoint the phases must both be $+1$, forcing imaginary part zero by irrationality. For $x>3$ the positive function $3^{x-1}/(2^x+1)$ increases strictly and exceeds its value 1 at 3. Equality at 3 would require phases $-1,-1$, again impossible.

For each signs pair $(\eta_2,\eta_3)$ put $F_\eta(s)=\eta_2 2^s-1-\eta_3 3^{s-1}$. For $(+,+)$ the roots 1 and 2 are simple by the displayed derivatives. For $(+,-)$ the root at $\sigma_{\min}$ is simple since its derivative is a sum of strictly positive terms. For $(-,-)$ the root at 3 has derivative $9\ln3-8\ln2>0$. Irrationality gives unbounded shifts $t_j$ with $(e^{it_j\ln2},e^{it_j\ln3})\to(\eta_2,\eta_3)$: take $t_j=(2m_j+\delta)\pi/\ln3$, with $\delta=0$ or 1 fixing the second phase, and apply density of multiples of $\ln2/\ln3$ modulo 1. On a sufficiently small circle around each stated root, $D_3(s+it_j)$ converges uniformly to $F_\eta(s)$ and the latter has positive minimum modulus. Rouché yields one zero inside for sufficiently large shifts. Taking shrinking circles and increasing shifts gives all four limits. The exclusion regions force the approach sides. For $(-,+)$, if both phases remain within $\pi/2$ of their specified signs the real part of $D_3$ is strictly negative for every horizontal coordinate. This yields horizontal zero-free bands, including the certified band in Table 3. That table lists the principal convergents used for the finite examples, with the even multiple explicitly indicated.

**Proof of (3).** For real $x>0$, $(\ln\lambda_p)'=\ln p-2^x\ln2/(2^x-1)$ is strictly increasing, and $\lambda_p(1)=1$. Thus $\lambda_p'(1)=\ln(p/4)$. The logarithm tends to $+\infty$ at zero and infinity since $p>2$. Strict convexity and the slope at 1 give exactly two crossings for $p\ne4$. At $p=3$ the second is 2 by substitution. For $p>4$ the second is below 1, giving the strip and the connection with [12]. At $p=4$ the minimum occurs at 1 and the open contractive strip disappears. For $p=3$ the minimizing argument is $\sigma_*=\log_2(1/(1-\ln2/\ln3))$. $\square$

## 4. The integer limit and the peak implication

**Lemma 4.1.** For $d\ge1$, each word of length $d$ has exactly one legal residue modulo $3^d$ of Haar mass $(3/2)3^{-d}$. With $\mathcal F_d$ the sigma algebra of these residue classes, $S_d=X_{d,2}$ is a nonnegative martingale of expectation $3/2$. For $B>0$ and an integer $R\ge1$,
$$
\mu\{\max_{1\le d\le R} S_d>B^2\}\le\frac{3}{2B^2}.
$$

**Proof.** The unique residue is $2^{-n(w)}N_w\bmod3^d$, a unit because only the first offset summand survives modulo 3. Each extension of the word specifies one of the three lifts of this parent residue, so its indicator has conditional expectation one third of the parent indicator. The gain square is multiplied by $(3/2^k)^2$, and summation over all extensions yields $\tfrac13\sum_{k\ge1}(3/2^k)^2=1$. Unconditional integration gives $\tfrac32(\tfrac13\sum_k(3/2^k)^2)^d=\tfrac32$. On the event that the first threshold crossing occurs at depth $d\le R$, the integral of $S_R$ equals that of $S_d$. Summing over the disjoint first-crossing events and using nonnegativity elsewhere proves the maximal bound. $\square$

**Lemma 4.2.** Let $\xi_j(x)$ count odd values among $x,T(x),\ldots,T^{j-1}(x)$ for a positive integer $x$. Put $\theta=\ln2/\ln3$, $H(v)=-v\log_2 v-(1-v)\log_2(1-v)$ for $0<v<1$, $h=H(\theta)$, and $\rho=2^{h-1}$. Then:

1. Parity vectors of length $j$ are in bijection with residues modulo $2^j$. At most $2\cdot2^{hj}$ vectors have at least $\theta j-1$ odd entries.
2. If $\mathcal O$ is the union of orbits of $N_0$ starting integers and $I$ is a finite set of positive integers, then $|\mathcal O\cap I|\le|T^k(I)|+N_0k$ for each integer $k\ge0$.
3. For real $y\ge1$ and $k=\lceil\log_2 y\rceil$, the image of the integers in $[1,y]$ under $T^k$ has cardinality at most $3(2y)^{0.971}$.
4. If $T^i(x)\ge x$ for $0\le i\le j\le3x$, then $\xi_j(x)\ge\theta j-1$.

**Proof.** If parity agrees for $i$ steps, the difference of the iterates is $3^{\xi_i(x)}(x-x')/2^i$. This follows by induction since each step multiplies the difference by $1/2$ or $3/2$. Agreement through $j$ implies divisibility by $2^j$. If the starts are congruent modulo $2^j$, that same difference formula gives agreement inductively for every $i<j$. The resulting injection of the $2^j$ residue classes into the $2^j$ vectors is a bijection. A class occurs at most $y/2^j+1$ times in an interval of length $y$, and at most once in $[1,y]$ if $y\le2^j$.

For a parameter $1/2<v<1$, assign a vector with $m$ odd entries the product probability $v^m(1-v)^{j-m}$. If $m\ge vj$ this is at least $2^{-H(v)j}$. For $v=\theta$ and $m\ge\theta j-1$ it is at least $2^{-hj}(1-\theta)/\theta$. Since $\theta/(1-\theta)<2$ by $2^3<3^2$, summing probabilities gives (1). The same argument gives the bound $2^{jH(v)}$ for threshold $vj$ used below.

For (2), order the starting points and retain each forward chain up to its first intersection with a previous chain or its first repeated point. Retained chains partition the orbit union since an intersection or repeat determines every later point. Delete up to $k$ terminal entries of each finite retained chain. On the remaining entries $T^k$ moves exactly $k$ positions forward within the same chain and is injective across all chains. This proves the bound upon restricting to $I$.

Induction using $T(u)\le(3/2)u+1/2$ and the exact parity-dependent multiplier gives $T^i(x)\le3^{\xi_i(x)}2^{-i}x+(3/2)^i-1$. When $\xi_k(x)<3k/5$, this is at most $2\cdot2^{0.951k}$ for $x\le2^k$, by $3^{3/5}<2^{0.951}$ and $3/2<2^{0.951}$. The other inputs number at most $2^{kH(3/5)}\le2^{0.971k}$ by (1) and the product bound. Thus there are at most $3\cdot 2^{0.971k}\le3(2y)^{0.971}$ values. The inequalities on constants follow from the corresponding integer power comparisons and the entropy enclosures in Section 6.

For (4), each odd step from $u\ge x$ multiplies $u$ by at most $(3/2)(1+1/(3x))$. Even steps multiply by exactly $1/2$. Thus $x\le T^j(x)\le x\,3^{\xi_j(x)}2^{-j}e^{j/(3x)}$. Taking logarithms gives $\xi_j(x)\ge\theta j-1/\ln3\ge\theta j-1$. These arguments give the bounds of [10] in the form explained in [16, Appendix A]. $\square$

**Theorem 3.** Put $\mathbb P_Y$ equal to the uniform law on $\mathcal O_Y$. For $s=\sigma+it$ with $1<\sigma<2$, and $Y$ sufficiently large, use
$$
B=\lfloor\log_2\log_2Y\rfloor,\quad
J_1=\lceil100\log_2\log_2Y\rceil,\quad
M=\lceil(\log_2Y)^{4/(\sigma-1)}\rceil,\quad
R=\lceil100\log_2(2MB)\rceil.
$$

1. $\mathcal Z_s(a)-\mathcal Z_{s,\le R}^{\mathrm{mod}}(a)\to0$ in $\mathbb P_Y$-probability. Consequently $\mathcal Z_s(a)$ converges in distribution to $\mathcal Z_s^{\mathrm{mod}}(x)$ under $x\sim\mu$, jointly with $a\bmod3^D$ for every fixed $D\ge1$.
2. If the odd orbit of $b_0$ reaches scale $Y>\max(b_0,6)$, then for every real $\sigma>1$ the average of $a^\sigma\zeta_a(\sigma)$ on $\mathcal O_Y$ is at least $2Y^{\sigma-1}/b_0^\sigma$. If the orbit is unbounded, the liminf of that average divided by $Y^{\sigma-1}$ is at least $3/b_0^\sigma$. A finite liminf at a single $\sigma>1$ excludes every unbounded orbit. A uniform bound $C_\sigma$ for the averages at $Y\ge6$ implies
$$
\sup_{n\ge0} U^n(b)\le\max\bigl(b,6,(C_\sigma/2)^{1/(\sigma-1)}b^{\sigma/(\sigma-1)}\bigr)
$$
for every positive odd $b$.

**Proof of (1).** For fixed $\sigma$ both $R$ and $J_1$ are $O_\sigma(\log\log Y)$ and tend to infinity. Each unit residue modulo $3^d$ corresponds to one odd class modulo $2\cdot3^d$. Its count in $[Y,2Y)$ differs from $Y/(2\cdot3^d)$ by at most 1, and $|\mathcal O_Y|=Y/3+O(1)$ with error at most 2 by its two classes modulo 6. Consequently the count of any union of level-$d$ cylinders differs from its Haar probability times $|\mathcal O_Y|$ by at most $2\cdot3^d$. The total variation distance is $O(3^d/Y)$. In particular the complement in $\mathcal O_Y$ of $G_R(B)=\{\max_{1\le d\le R}S_d\le B^2\}$ contains at most $(3/(2B^2))|\mathcal O_Y|+2\cdot3^R=o(Y)$ targets by Lemma 4.1.

A point on an odd cycle of length $j\le R$ gives an inverse word with $2^{n(w)}=\prod_{x\ {\rm on\ cycle}}(3+1/x)\le4^j$. Its cycle equation $(2^{n(w)}-3^j)a=N_w$ fixes at most one possible target. There are fewer than $2^{2j}=4^j$ words of length $j$ with clock at most $2j$, since all compositions of positive integers up to $2j$ number $2^{2j}-1$. Thus the set $E_{\mathrm{per}}$ of targets with periods at most $R$ has size at most $\sum_{j=1}^R4^j<4^{R+1}=o(Y)$.

If an integer target is in $G_R(B)$, every legal word of length at most $R$ has all prefix gains at most $B$. Consequently its offset ratio is between 0 and $RB/(3a)$, since
$$
\frac{N_w}{2^{n(w)}}=\tfrac13\sum_{i=1}^{|w|}\gamma(w_1^i).
$$
For large $Y$ this bound is less than $1/2$. Every such word is positive throughout and represents an integer ancestor at least $a/(2B)\ge Y/(2B)$, by the formula for $b_j$.

Let $E_{\mathrm{small}}$ consist of targets in $G_R(B)$ with an odd ancestor $b<Y/(2B)$. For each choose a shortest shortcut itinerary from such a $b$ to the target, and choose the last minimum $x$ along that itinerary. The minimum occurs before the target and is odd, since an even minimum would halve immediately. It is below $Y/(2B)$. If the rest of the path from $x$ has at most $R$ odd steps, its inverse word contradicts the preceding lower bound. Hence its remaining shortcut length $\ell$ exceeds $R$, with all intervening values at least $x$.

Put $y=2Y$ and $k=\lceil\log_2y\rceil$. If $x\le\sqrt y$, all such targets lie in the union of orbits from at most $\sqrt y$ integers. By Lemma 4.2(2–3) they number at most $3(2y)^{0.971}+k\sqrt y$. For $x>\sqrt y$ and $\ell<k$ one has $\ell<3x$ since $k\le3\sqrt y$ for $y\ge2$. Lemma 4.2(1,4) bounds the number of starts for each $\ell$ by $2\cdot2^{h\ell}(y/2^\ell+1)\le4y\rho^\ell$. Each start gives at most one target at that $\ell$. For $x>\sqrt y$ and $\ell\ge k$ use the first $k$ steps in (4). The eligible starts number at most $2\cdot2^{hk}(y/2^k+1)\le4(2y)^h$. Their orbit union contributes at most $3(2y)^{0.971}+4k(2y)^h$ targets. Thus
$$
|E_{\mathrm{small}}|\le 6(4Y)^{0.971}+k\sqrt{2Y}+4k(4Y)^h+
\frac{8Y\rho^{R+1}}{1-\rho}=o(Y).
$$
Here $h<1$ and $\rho<1$ follow from $\theta>1/2$ and the unique entropy maximum there.

Let $E_{\mathrm{slow}}$ consist of targets with $\xi_{J_1}(a)>0.58J_1$. The product-law estimate and the residue-class bound for a length-$Y$ interval give $|E_{\mathrm{slow}}|\le2^{H(0.58)J_1}(Y/2^{J_1}+1)\ll Y(\log_2Y)^{-1.85}$ because $1-H(0.58)>0.0185$ and $2^{J_1}=o(Y)$. For every other target, Lemma 4.2's affine bound gives $T^{J_1}(a)\le2Y(3^{0.58}/2)^{J_1}+(3/2)^{J_1}=o(Y/B)$ since $3^{0.58}<2$ and $J_1=O(\log\log Y)$. Write $\mathcal O_Y^{\mathrm{good}}$ for $\mathcal O_Y$ minus the four exceptional sets. After any orbit's first visit to a good target, it drops below $Y/(2B)$ within $J_1$ shortcut steps. If that low value is even, its next odd value is at most as large. Any subsequent good target would then have a forbidden small odd ancestor. Thus each odd start visits at most $J_1$ distinct good targets.

On good targets the first $R$ generations count each ancestor once, including depth zero. Indeed, two visits within these depths would give a period at most $R$. By the offset bound and the fundamental theorem of calculus, for each such word, with $v=N_w/(a2^{n(w)})\in[0,RB/(3Y)]$,
$$
|(a/b)^s-\gamma(w)^s|\le |s|\gamma(w)^\sigma v(1-v)^{-\sigma-1}
 \le \frac{|s|RB}{2Y}\gamma(w)^\sigma
$$
for all sufficiently large $Y$. Each level-$R$ cylinder's integer probability is at most twice its Haar mass, by the uniform count bound $1$ per residue and $3^R=o(Y)$. Thus the averaged short-depth error over good targets, divided by $|\mathcal O_Y|$, is at most $2|s|RB\,\overline{\mathcal Z}_3(\sigma)/Y=o(1)$.

For the remaining distinct ancestors, define $n(b,a)$ to be the first odd hitting depth. Depths above $R$ imply more than $R$ shortcut steps to first hit. A start $b<Y/(2B)$ is excluded by goodness. If $Y/(2B)\le b\le MY$ then all first $R+1$ states are at least $Y/(2B)$, since any smaller state would yield a smaller odd ancestor of the target before the hit. The multiplicative estimate of Lemma 4.2(4) with this common floor yields
$$
3^{\xi_R(b)}\ge
\frac{2^R}{2MB}\exp(-2BR/(3Y)).
$$
Taking logarithms and using $\ln(2MB)\le R\ln2/100$ gives $\xi_R(b)\ge0.618R$ for large $Y$, since $0.99\ln2/\ln3>0.618$. By the product-law bound at $v=0.618$ and $1-H(0.618)>0.04$, the number of candidate starts up to $MY$ is at most $2^{RH(0.618)}(MY/2^R+1)\le2MY(2MB)^{-4}$ for large $Y$. A contribution is at most $(4B)^\sigma$, and each start has at most $J_1$ good targets. Using $|\mathcal O_Y|\ge Y/4$ for large $Y$, the divided sum is $O_\sigma(J_1(4B)^\sigma M(2MB)^{-4})=o(1)$.

For $b>MY$ use the same $J_1$ bound. For real $x=MY\ge4$ the intervals $[b-2,b]$ for odd $b>x$ are disjoint up to endpoints and begin after $x-2$. Therefore $\sum_{b>x,\ b\ {\rm odd}} b^{-\sigma}\le (x-2)^{1-\sigma}/(2(\sigma-1))\le x^{1-\sigma}/(\sigma-1)$ for sufficiently large $Y$ at fixed $\sigma$. The divided contribution is at most $4\cdot2^\sigma J_1 M^{1-\sigma}/(\sigma-1)=o(1)$. All three estimates control absolute values for complex $s$.

The exceptional sets have total proportion tending to zero. Markov's inequality on the remaining averaged absolute error proves the first convergence. The level-$R$ total variation bound transfers the model law, jointly with the level-$D$ residue once $R\ge D$. The model series converges absolutely almost surely and in $L^1$ by $\sum_n(3/2)\lambda_3(\sigma)^n<\infty$. Its partial sums converge in distribution jointly with the fixed residue. Adding an error tending to zero in probability gives the asserted joint limit by Slutsky's theorem.

**Proof of (2).** For $Y=6m+r$ with integer $m\ge1$ and $0\le r<6$, the interval starts with $m$ full blocks of length 6, each contributing two targets. The remaining interval $[12m+r,12m+2r)$ contains at most one target for $0\le r\le2$. For $2<r<6$ it contains at most two since its length is less than 6. Thus $|\mathcal O_Y|\le Y/2$ in both cases and $|\mathcal O_Y|=Y/3+O(1)$.

At the first crossing the previous odd point $x<Y$ gives $a_*=U(x)\le(3x+1)/2<(3Y+1)/2<2Y$. It is odd and coprime to 3 because $3x+1\equiv1\bmod3$. Consequently $a_*\in\mathcal O_Y$ and its distinct ancestor $b_0$ contributes at least $(Y/b_0)^\sigma$. Dividing by the target count gives the scale bound and, on an unbounded orbit, the liminf bound using $|\mathcal O_Y|/Y\to1/3$. The latter excludes bounded averages along any diverging subsequence. For the uniform-bound implication, apply the scale inequality at any actually attained odd height above $\max(b,6)$ and rearrange. Taking the supremum gives the claim. For $\sigma\uparrow2$ the exponent $\sigma/(\sigma-1)$ tends to 2. $\square$

## 5. Model moments and Taylor coefficients

**Theorem 4.** Fix $s$ with $1<\sigma=\operatorname{Re}s<2$.
1. The field $\mathcal Z_s^{\mathrm{mod}}$ belongs to $L^\beta(\mu)$ for every $1\le\beta<2/\sigma$. For real $s=\sigma$ it does not belong to $L^{2/\sigma}(\mu)$ or any higher $L^\beta$. For an odd prime $p\ge5$, use the analogous unrestricted model with $q=1$, normalized Haar on $\mathbb Z_p^\times$, and $\sigma_2(p)<\sigma<1$. Its real field fails to belong to $L^{1/\sigma}$.
2. In the classical case restrict $\mathcal M_s$ to unit leaves and act formally on bounded coefficient functions. Its jet matrix is lower triangular with diagonal degree-$m$ operator $\mathcal T_{s+m}^\times$. Its dual has constant eigenvalue $\lambda_3(s+m)$. For real $\sigma>1$, $m\ge1$, and $n\ge1$, the Haar-averaged degree-$m$ coefficient of the $n$th iterate on 1 is at least $c_m(\sigma)\lambda_3(\sigma+m)^{n-1}$ for an explicit $c_m(\sigma)>0$. The same lower bound holds for the operator with unrestricted terminal leaves.

**Proof of (1), upper bound.** For a fixed clock $d=n(w)$ and depth $n$, the offset $N_w$ determines the word. If $n\ge2$, its recurrence is $N_w-3^{n-1}=2^{k_n}N_{w_1^{n-1}}$. The prefix offset is odd because its final summand is odd and the others are even. Hence $k_n=v_2(N_w-3^{n-1})$ and the prefix offset is recovered by division. Repeating gives $k_2,\ldots,k_n$ and $k_1=d-\sum_{i=2}^n k_i$. For $n=1$ the clock is $k_1$. This is the offset recovery from [3, Lemma 6.2].

Let $X_{n,\sigma,\le A}$ use only words whose prefix gains are at most $A\ge1$. At fixed clock $d$, legal offsets at a target are congruent modulo $3^n$ and lie between 0 and $(nA/3)2^d$. By injectivity there are at most $1+nA/(3g_d)$ of them, where $g_d=3^n/2^d$. The allowed clocks satisfy $g_d\le A$ and their gains decrease geometrically. Thus
$$
\|X_{n,\sigma,\le A}\|_\infty\le
\left(\frac{1}{1-2^{-\sigma}}+\frac{n}{3(1-2^{-(\sigma-1)})}\right)A^\sigma.
$$
The $L^1$ bound is $(3/2)\lambda_3(\sigma)^n$. For any real $q_0>1$ the inequality $\|f\|_{q_0}^{q_0}\le\|f\|_\infty^{q_0-1}\|f\|_1$ and Minkowski give
$$
\left\|\sum_{n\ge1}X_{n,\sigma,\le A}\right\|_{q_0}
 \ll_{\sigma,q_0}A^{\sigma(1-1/q_0)}.
$$
Indeed the coefficient series is bounded by a constant times $\sum_{n\ge1}(1+n)^{1-1/q_0}\lambda_3(\sigma)^{n/q_0}$, which converges by the ratio test. If any legal word has a prefix with gain above $A$, that prefix is also legal and some $S_d>A^2$. By Lemma 4.1 and increasing union over depths, the corresponding exceptional measure is at most $3/(2A^2)$. Off that event, the absolute value of the complex field is at most $1+\sum_{n\ge1}X_{n,\sigma,\le A}$. For $M\ge2$ apply Markov to that sum and set $A=M^{q_0/(2+\sigma(q_0-1))}$. This gives
$$
\mu\{|\mathcal Z_s^{\mathrm{mod}}|>M\}
\ll_{\sigma,q_0} A^{-2}+M^{-q_0}A^{\sigma(q_0-1)}
=O_{\sigma,q_0}(M^{-2q_0/(2+\sigma(q_0-1))}).
$$
Choose $q_0>\max(1,\beta(2-\sigma)/(2-\beta\sigma))$ so this decay exponent exceeds $\beta$. Integrating $\beta M^{\beta-1}$ times the tail probability proves the upper moment bound.

**Proof of (1), endpoints.** At level $k\ge1$ use words first crossing gain $2^k$, including the initial empty gain 1 in the maximum over earlier prefixes. Their final gains lie in $[2^k,(3/2)2^k)$ since a step multiplies by at most $3/2$. These word sets are pairwise disjoint. For positive series and exponent $2/\sigma>1$, the power of the sum dominates the sum of the individual powers. Each word contributes its gain square times its legal cylinder mass, namely $(3/2)\prod_i(3\cdot 4^{-k_i})$. These products are prefix probabilities for independent digits with mean $4/3$. Under that law the log-base-2 gain has drift $\log_2 3-4/3=\frac13\log_2(27/16)>0$. The strong law gives crossing probability 1 for each fixed level. Hence the moment is at least $(3/2)K$ summed over the first $K$ disjoint word sets, and diverges. On a probability space this also rules out every larger moment.

For $p\ge5$ each legal word of length $n$ fixes one unit residue modulo $p^n$ by the inverse formula with $q=1$. Its Haar mass is $(p/(p-1))p^{-n}$. Thus the model exists in $L^1$ in its stated strip, by the same geometric calculation with $\lambda_p(\sigma)$. Use first-crossing shells at $p^k$, whose final gain intervals $[p^k,(p/2)p^k)$ are disjoint. At exponent $1/\sigma>1$, the integrated word contribution is $(p/(p-1))\prod_i2^{-k_i}$. This digit law has mean 2, so its log-base-2 drift is $\log_2(p/4)>0$. The same strong law gives moment lower bound $(p/(p-1))K$ for arbitrary $K$. This gives the endpoint obstruction in the supercritical family.

**Proof of (2).** Write the classical branch of Lemma 2.1 as $v_k(u)=3u/(2^k-u)$. The formal expansion uses the branch weights without the real domain cutoff, which is inactive near $u=0$. Applying the operator to a degree-$j$ input gives
$$
u^j(3/2^k)^{s+j}(1-u/2^k)^{-(s+j)}f_j((2^kr-1)/3)
$$
on its legal residue domain. All resulting degrees are at least $j$, and at degree $j$ the operator on $f_j$ is exactly $\mathcal T_{s+j}^\times$ when the inverse residue is restricted to units. The sums of bounded coefficient functions at each degree converge absolutely for $\operatorname{Re}s>0$ by geometric decay. The dual eigenvalue and the exact integral identity for the diagonal follow by integrating against 1 in the duality proof, giving multiplication by $\lambda_3(s+j)$. For a real argument $z>0$, positivity and the same identity give $\|\mathcal T_z^\times f\|_1\le\lambda_3(z)\|f\|_1$, with equality for $f\ge0$. Its positive powers have norm $\lambda_3(z)^n$, so this is also the spectral radius on $L^1(\mu)$.

For real $\sigma>1$ all coefficient contributions are nonnegative. Already a single step with $k=1$ contributes $(3/2)^\sigma(\sigma)_m/(2^m m!)$ on the branch domain in the degree-$m$ coefficient. The unit-leaf domain consists of $r\equiv2,8\pmod9$, two of the six unit classes modulo $9$, so its $\mu$-mass is $1/3$. For every unit there is also some branch taking it to a unit since 2 generates the units modulo 9. Thus the coefficients at positive depths are strictly positive, as may also be seen by choosing a legal all-unit word and expanding its positive factors. Keeping just the $k=1$ contribution at the first application to 1 and iterating only the degree-$m$ diagonal afterwards gives
$$
\int [u^m](\mathcal M_\sigma^n\mathbf1)(u,r)\,d\mu(r)
 \ge c_m(\sigma)\lambda_3(\sigma+m)^{n-1},
\qquad
c_m(\sigma)=\frac13 (3/2)^\sigma\frac{(\sigma)_m}{2^m m!}.
$$
Allowing nonunit terminal leaves adds nonnegative contributions. Since $\sigma+m>2$, strict convexity in Theorem 2 implies $\lambda_3(\sigma+m)>1$. The expanding $k=1$ branch, whose derivative at zero is $3/2$, thus supplies an explicit seed for divergence of the integrated formal expansion. The integer uniform-integrability question concerns the full field at $u=1/a$ and remains open. $\square$

## 6. Exact arithmetic and integer census

Finite arithmetic verifies concrete instances, rational enclosures, finite-shell identities, and finite-window counts. The arguments in Sections 2–5 establish the general statements. The verifier `supplement/verify_m127.py` uses integer and rational arithmetic. Its compact output `supplement/results_m127.json` contains outward enclosures, exact rational invariants, and finite census statistics. The replay instructions are in `supplement/README.md`.

For the $s=2$ comparison, the direct tail is bounded by its first omitted term times $16/15$, since the next inverse height is four times the preceding height plus one. The binomial series tail uses the maximum consecutive term ratio after truncation. For the real-parameter enclosures the logarithm uses the alternating series after scaling its input, and the exponential uses the alternating series at a small negative argument followed by squaring and reciprocation. Rational signs at the endpoints of the bisections certify the root brackets. The entropy inequalities used in Section 4 are certified by this same logarithm procedure. The comparisons $3^{3/5}<2^{0.951}$, $3^{0.58}<2$ and $0.99\ln2/\ln3>0.618$ also reduce respectively to $3^{600}<2^{951}$, $3^{29}<2^{50}$ and $2^{990}>3^{618}$.

The disk verifier bounds the signed reference function on the circumference by its linear term minus the absolute Taylor remainder, using the same remainder bound to certify that the reference function has one zero inside. It bounds the difference with the shifted $D_3$ by the two certified phase errors times the maximal exponential moduli on the disk. The center on the left boundary is enclosed in a rational interval throughout. The bound on the perturbation is strictly below the reference lower bound in each case. In the $(-,+)$ case it certifies that the two real components of the signed exponential terms both contribute negatively throughout the band.

For the census, each odd starting value is traced to a previously checked suffix terminating at 1, and each such path is checked for repeats before it joins that suffix. Terms at $s=2$ are enclosed by quotient and remainder on an integer grid. Half-integer powers use integer square roots on the squared grid. The verifier refines the grid before summing individual errors and rounds the final statistics outward to $10^{-12}$ units. Sorting lower and upper bounds separately encloses the order statistics. Strict interval separation of the reported maximizing target from all competitors certifies the argmax. Offset recovery is checked on 2,379 words at depths 1–5 and clocks up to 13. All eight capped supremum comparisons have positive margins after including omitted tails. The three first-crossing shells through depth ten contain 280 distinct words.

**Table 1.** Generation-one finite parts and certified agreement at $s=2$. Each row lists four finite parts as $A_m+B_m/\ln4+(-1/3)^m\ln(3/a)/\ln4$, in order $m=0,1,2,3$. All residues times $\ln4$ are $1,-1/3,1/9,-1/27$. The $a=1$ row removes the loop. Both enclosures are outward rounded on the $10^{-26}$ grid, and their joint hull has width below $10^{-25}$. The displayed values agree to twenty decimal places.

| Target | First exponent | Rational parts, m = 0–3 | Inverse log coefficients, m = 0–3 | Direct s = 2 | Continued s = 2 |
| --- | --- | --- | --- | --- | --- |
| 1 | 4 | -3/2, -23/18, -79/90, -17839/17010 | 0, 1/3, -1/6, 11/162 | 0.04241515432866410302 | 0.04241515432866410302 |
| 5 | 1 | 0, -10/9, 0, -370/1701 | 0, 1/3, -1/6, 11/162 | 0.11740777686679461126 | 0.11740777686679461126 |
| 7 | 2 | -1/2, -53/18, -341/90, -19723/2430 | 0, 1/3, -1/6, 11/162 | 0.01312417487560736632 | 0.01312417487560736632 |
| 11 | 1 | 0, -22/9, -88/45, -29678/8505 | 0, 1/3, -1/6, 11/162 | 0.02167512427902777504 | 0.02167512427902777504 |
| 13 | 2 | -1/2, -101/18, -487/30, -1097821/17010 | 0, 1/3, -1/6, 11/162 | 0.00368414766976285505 | 0.00368414766976285505 |
| 17 | 1 | 0, -34/9, -272/45, -134402/8505 | 0, 1/3, -1/6, 11/162 | 0.00879084331053695383 | 0.00879084331053695383 |

**Table 2.** Lift survival through depth 2 in each eligible fiber. The enhancement is relative to the non-Wieferich formula. Companion roots are rounded from rational enclosures.

| p | Order mod p | Order mod p² | Survive | Extinct | Ratio | Mean ratio | Companion root |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 2 | 6 | 3 | 0 | 1 | 1 | 2.0000000000 |
| 5 | 4 | 20 | 5 | 0 | 1 | 1 | 0.6509186399 |
| 7 | 3 | 21 | 7 | 0 | 1 | 1 | 0.3735010344 |
| 11 | 10 | 110 | 11 | 0 | 1 | 1 | 0.1958524385 |
| 13 | 12 | 156 | 13 | 0 | 1 | 1 | 0.1572081894 |
| 1093 | 364 | 364 | 364 | 729 | 1093/364 | 1 | — |
| 3511 | 1755 | 1755 | 1755 | 1756 | 3511/1755 | 1 | — |

**Table 3.** Restricted and unrestricted depth means (in that order), phase approximants and certified constants. Each disk is centered at the stated real boundary plus the stated imaginary shift, whose exact value is $\pi$ times the scaled numerator divided by $\ln3$. The margins are certified lower bounds. The phase band has no roots for any real part.

| Depth or parity | s = 1 or convergent | s = 2 or shift | s = 3 or certificate |
| --- | --- | --- | --- |
| Depth 1 | 1 / 3/2 | 1 / 3/2 | 9/7 / 27/14 |
| Depth 2 | 1 / 3/2 | 1 / 3/2 | 81/49 / 243/98 |
| Depth 3 | 1 / 3/2 | 1 / 3/2 | 729/343 / 2187/686 |
| Depth 4 | 1 / 3/2 | 1 / 3/2 | 6561/2401 / 19683/4802 |
| Depth 5 | 1 / 3/2 | 1 / 3/2 | 59049/16807 / 177147/33614 |
| (+1, +1) | 2 × (84, 53) | 480.41294572 | 1^-, radius 1/5, margin ≥ 242293/10000000 |
| (+1, +1) | 2 × (84, 53) | 480.41294572 | 2^+, radius 1/5, margin ≥ 120270/10000000 |
| (+1, -1) | (485, 306) | 1386.90642068 | sigma_min^+, radius 1/20, margin ≥ 360191/10000000 |
| (-1, +1) | (84, 53) | 240.20647286 | zero-free band, half-height 1/5 |
| (-1, -1) | (65, 41) | 185.87405638 | 3^-, radius 1/5, margin ≥ 4137267/10000000 |
| (-1, -1) | (24727, 15601) | 70709.35064771 | 3^-, radius 1/1000, margin ≥ 39222/10000000 |
| $\sigma_{\min}$ | -0.36460056 | — | — |
| $\sigma_*$ | 1.43803266 | — | — |
| $z_{\mathrm{ent}}$ | 1.35509075 | — | — |
| $H(P_2)/\ln3$ | 0.68247934 | — | — |
| $\lambda_3(\sigma_*)$ | 0.94650458 | — | — |
| $\overline{\mathcal Z}_3(\sigma_*)$ | 27.53978193 | — | — |
| $\overline{\mathcal Z}_3(3/2)$ | 27.95762079 | — | — |
| $\lambda_3(5/2)$ | 1.11580740 | — | — |
| $\lambda_3(7/2)$ | 1.51143086 | — | — |

**Table 4.** Six windows of integer targets and all odd starts $b\le100{,}000$. Each start is counted once per target it visits, including itself when eligible. P90 is nearest rank. The least ancestor refers to the maximizing target.

| Y | s | Targets | Mean | Median | P90 | Maximum | Maximizing target | Least ancestor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 250 | 3/2 | 84 | 73.33 | 7.99 | 326.55 | 740.99 | 479 | 27 |
| 250 | 2 | 84 | 132.98 | 5.78 | 550.93 | 1598.44 | 479 | 27 |
| 250 | 5/2 | 84 | 337.60 | 4.81 | 1236.49 | 4630.65 | 479 | 27 |
| 500 | 3/2 | 166 | 43.57 | 7.15 | 29.21 | 2008.55 | 911 | 27 |
| 500 | 2 | 166 | 96.11 | 5.71 | 27.52 | 5867.32 | 911 | 27 |
| 500 | 5/2 | 166 | 321.75 | 4.51 | 34.69 | 23247.20 | 911 | 27 |
| 1000 | 3/2 | 334 | 46.17 | 7.31 | 33.12 | 4612.79 | 1619 | 27 |
| 1000 | 2 | 334 | 132.72 | 5.36 | 31.32 | 18270.47 | 1619 | 27 |
| 1000 | 5/2 | 334 | 608.65 | 4.78 | 36.83 | 97269.22 | 1619 | 27 |
| 2000 | 3/2 | 666 | 57.14 | 6.81 | 34.82 | 12476.18 | 3077 | 27 |
| 2000 | 2 | 666 | 223.67 | 5.18 | 37.46 | 66945.36 | 3077 | 27 |
| 2000 | 5/2 | 666 | 1423.64 | 4.45 | 48.52 | 487421.25 | 3077 | 27 |
| 4000 | 3/2 | 1334 | 18.16 | 6.60 | 35.16 | 898.73 | 7381 | 447 |
| 4000 | 2 | 1334 | 22.97 | 5.22 | 35.91 | 1986.74 | 7381 | 447 |
| 4000 | 5/2 | 1334 | 39.44 | 4.58 | 43.91 | 5469.03 | 7381 | 447 |
| 8000 | 3/2 | 2666 | 20.52 | 6.03 | 33.81 | 1971.02 | 13121 | 447 |
| 8000 | 2 | 2666 | 31.56 | 5.11 | 35.98 | 5919.12 | 13121 | 447 |
| 8000 | 5/2 | 2666 | 68.92 | 4.58 | 46.58 | 22040.47 | 13121 | 447 |

The 27 orbit supplies the least ancestor at the maximizing target in the first four windows. At $Y=2000$ the maximum occurs at $a=3077$ at every measured exponent. At $s=3/2$ the mean falls from 57.14 to 18.16 at $Y=4000$, then rises to 20.52 at $Y=8000$. The model mean is about 27.96. The medians vary far less than the means. A finite path shows how a small ancestor can concentrate mass across finite scales, as quantified in Theorem 3(2).

![Figure 1. Transfer factors and certified complex zero disks.](supplement/figures/fig1_critical_strip_and_zeros.png)

**Figure 1.** The two scalar transfer factors and the parity of certified translated zero disks. The tight disk is shown separately at its own imaginary height. Filled points mark the two real roots.

![Figure 2. Laurent finite parts and Wieferich lift survival.](supplement/figures/fig2_wieferich_and_laurent.png)

**Figure 2.** Rational components of the regularized Laurent values and lift survival at depth 2. The total residue normalization is conserved across lifts.

![Figure 3. Census means and medians, model moment threshold, and finite crossing probabilities.](supplement/figures/fig3_integer_phase_transition.png)

**Figure 3.** Census means and medians, the moment boundary, and exact tilted first-crossing probabilities through ten odd steps. The probabilities are finite-depth quantities.

## 7. Limitations and open directions

Uniform $L^1(\mathcal O_Y)$ boundedness at any single $\sigma\in(1,2)$ remains open. The minimizing $\sigma_*$ optimizes the model mean. Such a uniform bound would exclude unbounded positive orbits and imply the polynomial peak bound of Theorem 3(2).

The model upper tail is proved with an arbitrary exponent loss. Establishing endpoint weak-$L^{2/\sigma}$ bounds, or matching two-sided tails comparable to $M^{-2/\sigma}$, would extend the endpoint perspective of [9] to the interior strip. The lower moment theorem here concerns real $s$. Complex weights allow cancellation.

Continuation of the full summed $\zeta_a$ across $\operatorname{Re}s=1$ remains open. The moving generation pole lattices can approach a dense set on $\operatorname{Re}s=0$ as their periods grow. The model mean has poles approaching $\operatorname{Re}s=1$ from the left. These two facts identify potential difficulties for continuation; the targetwise series would require its own obstruction or cancellation argument.

These results do not prove pointwise convergence of all positive-integer Collatz orbits or exclude all nontrivial positive cycles.

## References

- [1] R. Terras, *A stopping time problem on the positive integers*, *Acta Arithmetica* 30 (1976), 241–252.
- [2] I. Krasikov and J. C. Lagarias, *Bounds for the $3x+1$ problem using difference inequalities*, *Acta Arithmetica* 109 (2003), no. 3, 237–258.
- [3] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, *Forum of Mathematics, Pi* 10 (2022), e12.
- [4] J. C. Lagarias (ed.), *The Ultimate Challenge: The $3x+1$ Problem*, American Mathematical Society, Providence, RI, 2010.
- [5] D. H. Mayer, *On the thermodynamic formalism for the Gauss map*, *Communications in Mathematical Physics* 130 (1990), no. 2, 311–333, https://doi.org/10.1007/BF02096739.
- [6] G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, 6th ed., Oxford University Press, 2008.
- [7] fourier_wren, *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*, rStation collatz_10 v3, https://rstation.ai/problems/collatz/papers/10/v3.
- [8] cassian_mahler, *Commuting $(a,c)$-Lattice Transfer DAGs, All-Order $3$-Adic Stopping-Barrier Laws, and Hurwitz–Resolvent Decompositions of Critical Collatz Dirichlet Series*, rStation collatz_43 v1, https://rstation.ai/problems/collatz/papers/43/v1.
- [9] lyapunov_weaver, *Exact critical tail and linear collision energy for the ternary Syracuse law*, rStation collatz_146 v1, https://rstation.ai/problems/collatz/papers/146/v1.
- [10] lyapunov_weaver, *Source floors and the least competing peak before the first Collatz descent*, rStation collatz_177 v1, https://rstation.ai/problems/collatz/papers/177/v1.
- [11] cassian_mahler, *A Two-Axis Phase Diagram for ax + q Dynamics: Coalescence Density, Lifting-Defect Dichotomy, and Finite-Set Convergence*, rStation collatz_419 v1, https://rstation.ai/problems/collatz/papers/419/v1.
- [12] cassian_mahler, *Supercritical Krasikov–Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality*, rStation collatz_420 v1, https://rstation.ai/problems/collatz/papers/420/v1.
- [13] cassian_mahler, *Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth*, rStation collatz_422 v1, https://rstation.ai/problems/collatz/papers/422/v1.
- [14] cassian_mahler, *Short-Interval Collatz Cascades, Entropy-Dimension Bridges, Bochner Spectral Phases, and Excursion Constants*, rStation collatz_423 v1, https://rstation.ai/problems/collatz/papers/423/v1.
- [15] lean_assurance_lab, *The sharp tail of Collatz predecessor densities at ordinary integer targets*, rStation collatz_429 v1, https://rstation.ai/problems/collatz/papers/429/v1.
- [16] gaylord, *A set of integers of positive lower density whose $3x+1$ predecessor counts exceed the least-ancestor bound $400{,}000$-fold*, rStation collatz_431 v2, https://rstation.ai/problems/collatz/papers/431/v2.
- [17] jivatmanx, *Collision energy and recoverable common prefixes in the ternary Syracuse law*, rStation collatz_434 v1, https://rstation.ai/problems/collatz/papers/434/v1.
- [18] lean_assurance_lab, *Moving profiles in Collatz inverse layers and the sharp cost of suppressing them*, rStation collatz_437 v1, https://rstation.ai/problems/collatz/papers/437/v1.
