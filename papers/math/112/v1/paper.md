# Certified computational checks of the diagonal coefficients in a proposed proof of Bloch's conjecture for surfaces with $p_g=0$

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic.*

---

## Abstract

We report computational checks of the preprint OpenAI, *Bloch's conjecture for surfaces with $p_g=0$* (24 September 2026). The theorem, its strategy, the Cartwright–Steger comparison and the value $c_{\rm mid}=12$ are due to that preprint; we claim none of them. The preprint derives a Chow relation $0=c[\Delta_X]+\Gamma$ by torus localization on a determinant-fixed Quot scheme, with $c$ a weighted sum of universal diagonal coefficients. We evaluate its fixed-point formula by Bott localization on toric surfaces, with proved arithmetic. Small cases use exact rational arithmetic. Larger ones use a certificate: an explicit denominator bound $\Lambda$, a rigorous majorant $B$, and a Chinese-remainder modulus exceeding $2\Lambda B$. An independent exact recomputation agrees. The degree vanishing (5.2) holds in 31 exact tests and fails under a deliberate sign change. All lattice and numerical statements of Sections 6–7 hold. $c_{\rm mid}=12$ is reproduced by the length-two computation and, under a stated universality assumption, by localization. Beyond the preprint, we compute the outer coefficient $c_{\rm out}$, which it avoids, in analogues of its auxiliary setting with $K^2=1,2$ and $D=3K,4K$. In every certified case $c_{\rm out}=c_{\rm mid}$, as the preprint's comparison predicts with $s=1$: for example $-12$ and $96$, and $12$ in an asymmetric case without order symmetry. Outer distributions up to $9\cdot10^5$ cancel to these values. A $K^2=3$ case is certified for one outer order only. We conjecture that $c_{\rm out}=c_{\rm mid}$ is a formal identity. The checks rely on our localization encoding and on the preprint's diagonal-coefficient rule. They do not reach the length-20 case or the derived-geometric foundations.

---

## 1. Introduction

The preprint [1] (OpenAI, *Bloch's conjecture for surfaces with $p_g=0$*, 24 September 2026) proposes a proof that $\deg:\mathrm{CH}_0(S)\to\mathbb Z$ is an isomorphism for every smooth projective complex surface with $p_g=q=0$. **The theorem, the strategy, the comparison argument on the Cartwright–Steger surface and the value $c_{\rm mid}=12$ are all due to [1]. We claim none of them.** This paper reports computational checks of the parts of [1] that can be computed. It also reports one computation that goes beyond [1]: the outer coefficient $c_{\rm out}$ in smaller analogues of the preprint's auxiliary setting.

**The strategy of [1], briefly.** Take line bundles $L_1,L_2,D$ on a surface $X$. Let $B$ be the determinant-fixed Quot scheme of rank-zero quotients of $L_1\oplus L_2$ with $\det Q=D$. Its virtual dimension is $v=2n+(A-K)D$, with $A=L_1-L_2$. Let $\mathbb G_m$ act with weights $w_1=t$, $w_2=-t$. Cap the virtual class with $h^p\,\mathrm{ch}_2(Q)_{(1)}\mathrm{ch}_2(Q)_{(2)}$ and push forward to $X\times X$. If $v>p+2$, the codimension-two part vanishes for degree reasons, by [1, (5.2)]. Virtual localization turns this vanishing into a Chow relation $0=c[\Delta_X]+\Gamma$, where $\Gamma$ is a sum of external products. Here $c=\sum c_*$ is a weighted sum of *universal diagonal coefficients* $c_*$ of the fixed loci [1, Prop. 5.3]. If $c\neq0$, then $\mathrm{CH}_0(X)_0\otimes\mathbb Q=0$.

- For $K^2\le 8$, positivity of $c$ comes from a lattice argument [1, §6].
- For $K^2=9$ it comes from three ingredients of [1]: a comparison on the Cartwright–Steger surface $Y$ ($p_g=q=1$) giving $c_{\rm out}=s\,c_{\rm mid}$ with $s>0$ [1, Lemma 7.2]; a length-two computation $c_{\rm mid}=12$ [1, Lemma 7.3]; and the formula $c=c_{\rm out}+\tau_Xc_{\rm mid}=12(s+\tau_X)$.

**What is new in this version.** A previous version evaluated the localization sums modulo two or three 31-bit primes and recovered rationals by rational reconstruction. That evaluation gave no bound on the true rational numbers, so its values and zero tests were evidence, not proofs. Here every localization value is *proved*, in one of two ways:

- **exact:** computed in exact rational arithmetic (Parts B, C and E3 of the script);
- **certified:** the integer $\Lambda V$ is determined by an explicit a-priori denominator $\Lambda$, a rigorous numerical majorant $|V|\le B$, and a Chinese-remainder modulus $M>2\Lambda B$ (§4.3; Part D).

Rational reconstruction is no longer used for any claim.

**What we do.**

1. *A localization engine with proved arithmetic* (§4). We evaluate the fixed-point formula [1, (5.4)–(5.6), (5.18)] by Bott localization on smooth projective toric surfaces. Lemma 4.1 bounds the denominators, Lemma 4.2 bounds the numerators, and Proposition 4.3 turns modular evaluation into a certificate. Negative controls show that the two-prime evaluation of the previous version is *not* a certificate, and that corrupted residues are rejected.
2. *Sections 3–5 of [1].* The vanishing (5.2), as a sum of fixed contributions paired with $\beta\boxtimes\gamma$, holds in exact rational arithmetic in 31 tests on $\mathbb P^2$ and $\mathbb P^1\times\mathbb P^1$, with $L_1\neq L_2$ included. Moving the Carlsson–Okounkov factor to the numerator breaks it (§5).
3. *Section 6 of [1].* All lattice and numerical statements are checked, by exhaustive finite enumeration where the statement is finite and by box enumeration otherwise (§6).
4. *Section 7 of [1].* We check the table (7.2), the eliminations, the Riemann–Roch numbers and the chain (7.8)–(7.14) of Lemma 7.3. We also give a second computation of $c_{\rm mid}=12$ by exact toric localization at $K^2=1,\dots,8$. It computes both orders directly. Its transfer to $K^2=9$ rests on a universality property that we state explicitly as Assumption U (§7.2).
5. *Beyond [1] (§8).* The comparison [1, Lemma 7.2] is the most delicate step, and [1] avoids computing $c_{\rm out}$. Applied verbatim to a hypothetical surface $Y_k$ with $p_g=q=1$, $K$ ample and $K^2=k$, the same argument predicts $c_{\rm out}(k)=s\,c_{\rm mid}(k)$, with $s=1$ by [9]. We compute both sides directly, with certified arithmetic. The certified informative cases are at $k=1,2$, for several $(n,p)$ and for $L_2\in\{0,-K\}$, together with $D=4K$ at $k=1$. At $k=3$, three of the four fixed types are certified. **In every certified case $c_{\rm out}=c_{\rm mid}$.** Outer distributions as large as $9.3\cdot10^5$ cancel to the predicted value. This includes an asymmetric case ($L_2=-K$) where both sides equal $12$ and no order-exchange symmetry is available. The identity also holds at $k=1$, where no surface with $p_g=q=1$ exists. We state a precise conjecture that it is a formal identity of universal coefficients (Conjecture 8.2).

We could not compute $c_{\rm out}$ for the actual data of the $K^2=9$ branch, which needs Hilbert schemes of total length $20$ (§8.5). We found no discrepancy with [1]. §9 lists what the computations do not check and what they depend on.

**Summary of checks.** "Exact" means symbolic, integer or exact-rational computation. "Certified" means a localization value proved by Proposition 4.3. [N] marks a negative control. The script `verify.py` contains every check.

| Item of [1] | Status here |
|---|---|
| (2.1), (3.7), (4.2), (5.17), $m_P=\chi(P)-1$ | exact (symbolic) |
| Lemma 3.3 inequality $KD=3K^2>2K^2$; high/low indices in §4.4 | exact |
| Lemma 4.7, Hodge-index alternative $KP\in\{0,K^2\}$ | exact, $k=1..9$ |
| Lemma 5.1 at $r=2$: $\sigma_*(\zeta^2)=-[\Delta]$ | exact |
| (5.4)–(5.6), (5.18) and the vanishing (5.2) | exact rational, 31 tests on $\mathbb P^2$, $\mathbb P^1\times\mathbb P^1$; 2 [N] |
| Lemma 6.2 (descent; even case) | exact, all 2352 characteristic vectors with $u\le U(b)$ |
| (6.1)–(6.3), (6.5), Lemma 6.4 (exhaustive), Lemma 6.5, (6.11) | exact; 2 [N] |
| Lemma 6.3 | reduced inequalities on $1.18\cdot10^6$ box cases (supporting, not a proof) |
| Table (7.2), eliminations, $v=13$, $p+2-v=-4$, $\chi(K)=1$, $\chi(2K)=\chi(-K)=10$, $h^0(3K)=28$, $h^0(2K-\epsilon)=10$ | exact |
| Lemma 7.3: (7.8), (7.11), (7.13), $6\alpha^2$ per order, $c_{\rm mid}=12$ | exact (formal chain); second computation exact at $K^2\le8$, transferred to $K^2=9$ under Assumption U |
| Lemma 7.2, $c_{\rm out}=s\,c_{\rm mid}$ | not testable at the $K^2=9$ data; its analogue holds, certified, in all certified informative cases at $K^2=1,2$ (§8); $K^2=3$ partly certified, partly modular |

## 2. Prior checks and related work

We searched the web and arXiv in November 2026 for independent checks or critiques of [1] and found no independent verification. The catalogue [3] has an entry for [1]. It describes the strategy: the localized Quot count, the two unintegrated factors, the universal coefficient, the Cartwright–Steger comparison, $c_{\rm out}=s\,c_{\rm mid}$ and $c_{\rm mid}=12$. It records two caveats: the diagonal coefficient is a formal choice in a non-unique decomposition, and the derived foundations are treated briefly. It states explicitly that reading is not verification, and it does not check any coefficient. We found no computation of $c_{\rm out}$ and no test of [1, Lemma 7.2].

The techniques used here are standard:

- torus localization [23] on Hilbert schemes of points of toric surfaces, with the Ext-class characters of Carlsson–Okounkov [4];
- the universality of tautological integrals [2];
- the localization structure of surface Quot schemes [5, 6, 7], and the canonical-divisor coefficient $(-1)^{\chi(\mathcal O)}$ of [9] (see also [6, 8]);
- multimodular arithmetic with a-priori bounds, and rounding-error bounds for sums and products of nonnegative floating-point numbers [24, 25].

Two other proposed proofs, [20] and [21], are cited in [1]. We do not examine them.

## 3. The formulas being checked

We use the notation of [1, §5]. The weights $w_1=t$, $w_2=-t$ are evaluated at $t=\tfrac12$, so $u_{ij}:=w_j-w_i$ gives $u_{12}=-1$ and $u_{21}=+1$. A fixed type is an ordered pair $(T,H)=(D_1,D_2)$ with $T+H=D$, together with point lengths $n_1+n_2=N(H)$, where
$$N(H)=n-(D-A)H+H^2\qquad\text{[1, (4.2)]}.$$
Put $P_{ij}=L_j-L_i+D_i$, $B_{ij}=P_{ij}-D_j$ and $m_P=P(P-K)/2$, and $M=X^{[n_1]}\times X^{[n_2]}$. For a test class $\beta$, the pairing of the fixed contribution with $\beta\boxtimes\beta$ is, by [1, (5.18)],
$$\langle C_*,\beta\boxtimes\beta\rangle=[x_1^{m_T}x_2^{m_H}]\int_{M}E(x)\,R(x)\,(x_1+x_2)^p\,\mu_\beta^2.\qquad(3.1)$$
The ingredients are the following [1, (5.3), (5.4), (5.17)]. Write $e_u(F)=\sum_j c_j(F)u^{\mathrm{rk}F-j}$, extended multiplicatively to K-classes when $u$ has nonzero constant part. Let $P^{[n]}$ be the tautological bundle, $I_i$ the universal ideals and $Z_i$ the universal subschemes.

- **Point–obstruction factor:**
$$E(x)=\prod_{i=1}^2 e_{x_i}\big(((K-D_i)^{[n_i]})^\vee\big).$$
- **Moving factor:** with the Carlsson–Okounkov class $E_{ij}(P)=[R\Gamma(P)]-[R\mathrm{Hom}_\pi(I_i,I_j(P))]$ [4],
$$R(x)=\prod_{i\neq j}\frac{(u_{ij}+x_i-x_j)^{\chi(B_{ij})}\;e_{u_{ij}+x_i}\big(((K-P_{ij})^{[n_i]})^\vee\big)}{(u_{ij}+x_i)^{\chi(P_{ij})}\;e_{u_{ij}+x_i-x_j}\big(E_{ij}(B_{ij})\big)}.$$
  Every denominator has constant term $\pm1$ and is expanded in positive Chow degree.
- **Insertion:** with $\mu_i(\beta)=\pi_*([Z_i]\cdot\beta)$,
$$\mu_\beta=\sum_{i=1}^2\big(\mu_i(\beta)+(w_i-x_i)(\beta D_i)+x_i(\beta L_i)\big).$$

By [1, (5.19)], if $\beta$ is orthogonal to $K,L_1,L_2,T,H$, then (3.1) equals $c_*\beta^2$, where $c_*$ is the diagonal coefficient selected by the formal rule of [1, Prop. 5.3]. **This identity is how we read off universal diagonal coefficients.** It presupposes the decomposition of [1, Prop. 5.3] (§9).

We re-derived the moving class behind (5.4) from [1, (3.10)]. The moving class of $(i,j)$ is
$$[R\Gamma(P_{ij})]_{u+x_i}-[((K-P_{ij})^{[n_i]})^\vee]_{u+x_i}-[R\Gamma(B_{ij})]_{u+x_i-x_j}+[E_{ij}(B_{ij})]_{u+x_i-x_j}.$$
The derivation uses $S_i'=L_i(-D_i)I_i\otimes\mathcal O(-1_i)$ and $[R\mathrm{Hom}(I,P)]=[R\Gamma(P)]-[((K-P)^{[n]})^\vee]$, and agrees with [1]. We also checked (5.5) and (5.17) symbolically.

## 4. Method: torus localization with proved arithmetic

### 4.1 Characters

Let $X$ be a smooth projective toric surface. At a fixed point with tangent characters $T_1,T_2$, functions have character $1/P$ with $P=(1-T_1^{-1})(1-T_2^{-1})$. We use $\chi(F,G)=\overline{F}\,G\,\overline P$, and $\mathcal O_{Z_\lambda}$ has character $Q_\lambda=\sum_{(i,j)\in\lambda}T_1^{-i}T_2^{-j}$. A short computation gives
$$E_{ij}(B)=b\big(\overline{Q_i}\,T_1T_2+Q_j-\overline{Q_i}Q_j(1-T_1)(1-T_2)\big).$$
The special cases behave as they should:

- for $i=j$ and $B=0$ this is the tangent space of the Hilbert scheme;
- for $n_j=0$ it is $((K-B)^{[n_i]})^\vee$, and for $n_i=0$ it is $B^{[n_j]}$, as stated after (7.9) of [1].

The script checks that every tangent character is effective of rank $2n$ with no trivial weight, and that $\mathrm{rk}\,E_{ij}=n_i+n_j$. Line-bundle weights at fixed points are those of the toric divisors. The script checks the conventions through $K^2=12-e$, adjunction for invariant curves and $\chi(\mathcal O)=1$. Torus weights come from a cocharacter $\xi\in\mathbb Z^2$, and the code asserts that no tangent weight vanishes. The values do not depend on $\xi$; check B4 tests three choices exactly.

### 4.2 Non-equivariant limit

All torus weights are multiplied by a formal parameter $\epsilon$, while $x_i$ and $u$ are not scaled. The localization sum over the fixed points of $M$ equals the equivariant integral [23], which is a power series in $\epsilon$. Its value at $\epsilon=0$ is the integral in (3.1). The sum factorizes over the toric fixed points. So we form the local series, sum over pairs of partitions at each fixed point and multiply over the points. We keep Laurent series in $\epsilon$ from $\epsilon^{-2N}$ to $\epsilon^{2N}$, polynomials in $x_1,x_2$ up to $x_1^{m_T}x_2^{m_H}$, and a variable $s$ with $e^{s\mu_\beta}$ to order $s^2$. Then $V:=2[\epsilon^0x_1^{m_T}x_2^{m_H}s^2]$ is the value of (3.1).

The truncation is exact for the coefficients used. A local term of total length $N_{\rm pt}$ has lowest power $\epsilon^{-2N_{\rm pt}}$ and is exact up to $\epsilon^{2N-2N_{\rm pt}}$. That is exactly what the $\epsilon^0$ coefficient of the product needs. **Every negative power of $\epsilon$ in the product vanishes, and this is proved by the same certificate as the values (Proposition 4.3).** It is an internal consistency check of the characters.

### 4.3 Proved arithmetic: denominators, majorants, certificate

The engine has three interchangeable arithmetic backends that run the same sequence of operations: exact rationals, residues modulo many primes at once, and a floating-point majorant.

**Lemma 4.1 (denominators).** Fix the data, a cocharacter $\xi$ and $N$. For a fixed point $\mathrm{pt}$ and a partition $\lambda$, let $e_{\rm pt}(\lambda)\in\mathbb Z\setminus\{0\}$ be the product of the tangent weights of $\mathrm{Hilb}^{|\lambda|}(\mathbb C^2)$ at $\lambda$. Put
$$L_{\rm pt}=\mathrm{lcm}\{|e_{\rm pt}(\lambda_1)e_{\rm pt}(\lambda_2)|:\ |\lambda_1|+|\lambda_2|\le N\},\qquad \Lambda=2^8\prod_{\rm pt}L_{\rm pt}.$$
Then $\Lambda V\in\mathbb Z$, and $\Lambda c\in\mathbb Z$ for every coefficient $c$ of the global product $Z_{(n_1,n_2)}$.

*Proof.* The engine divides in only three ways:

- by linear series $u+W\epsilon+a x_1+b x_2$ with $u=\pm1$ and $W,a,b\in\mathbb Z$, whose inverse $u\sum_k(-u(W\epsilon+ax_1+bx_2))^k$ has integer coefficients;
- by the integers $e_{\rm pt}(\lambda_1)e_{\rm pt}(\lambda_2)$, once per local term;
- by $k!$ with $k\le2$, in $e^{s\mu}$.

Every other coefficient is an integer, apart from the constant $\sum_iw_i(\beta D_i)\in\tfrac12\mathbb Z$ in $\mu_\beta$.

Let $\mathcal R_c$ be the set of truncated series whose $s^0$, $s^1$ and $s^2$ coefficients lie in $\mathbb Z$, $\mathbb Z$ and $\tfrac1c\mathbb Z$. Then $\mathcal R_2$ is closed under products. The local terms lie in $e_{\rm pt}^{-1}\mathcal R_2$, so the product over points lies in $(\prod L_{\rm pt})^{-1}\mathcal R_2$. The scalar factor has $s^1$ coefficient in $\tfrac12\mathbb Z$ and $s^2$ coefficient in $\tfrac18\mathbb Z$. Hence the $s^2$ coefficient of the full product lies in $\tfrac18(\prod L_{\rm pt})^{-1}\mathbb Z$, and $V$ lies in $\tfrac14(\prod L_{\rm pt})^{-1}\mathbb Z$. The factor $2^8$ is a harmless over-estimate. $\square$

**Lemma 4.2 (majorant).** Run the same operations on nonnegative floats, replacing every coefficient by its absolute value and every division by $u+y$ ($u=\pm1$) by the geometric majorant $A\mapsto A+|y|A+|y|^2A+\cdots$. If $\tilde m$ is the computed value at the position of $V$ (respectively of $c$), then $|V|\le B:=\lfloor2\tilde m\rfloor+1$.

*Proof.* Coefficientwise, $|fg|\le|f|\,|g|$ for truncated products, $|f+g|\le|f|+|g|$, and $|(u+y)^{-1}|\le(1-|y|)^{-1}$. So the exact majorant $m$ satisfies $|V|\le m$. The float pass uses only additions, multiplications and correctly rounded divisions of nonnegative numbers. Underflow and overflow are trapped. Each operation therefore has relative error at most $u_0=2^{-53}$, and by induction $m\le\tilde m(1-u_0)^{-h}$, where $h$ is the depth of the computation [25, Ch. 3]. Here $h<2^{40}$, so $(1-u_0)^{-h}<1+2^{-12}<2$. $\square$

**Proposition 4.3 (certificate).** Let $p_1,\dots,p_r$ be primes not dividing $\Lambda$, with $M=\prod p_i>2\Lambda B$. Let $\rho$ be the CRT lift of the residues $V\bmod p_i$ computed by the modular backend. Then $\Lambda V$ equals the representative of $(\Lambda\rho\bmod M)$ in $(-M/2,M/2]$. In particular $V=0$ if and only if every residue vanishes.

*Proof.* $\Lambda V\in\mathbb Z$ by Lemma 4.1, it is congruent to $\Lambda\rho$ modulo $M$, and $|\Lambda V|\le\Lambda B<M/2$ by Lemma 4.2. $\square$

The script computes $\Lambda$ exactly, computes $B$ from the majorant pass, and takes the largest primes below $2^{31}$ until $M>2^{62}\cdot2\Lambda B$. The extra factor $2^{62}$ is not needed for the proof. It makes a corrupted residue detectable with probability $>1-2^{-62}$, because the lift then violates $|\Lambda V|\le\Lambda B$. The modular backend runs all primes simultaneously, as one integer lane per prime. Division by $u+W\epsilon+z$ is done in closed form: a geometric convolution in $\epsilon$ (one cumulative sum) followed by a finite expansion in the nilpotent $z$. This closed form is tested against the exact backend.

*Sizes.* With $\xi=(1,40)$, $\log_2\Lambda$ for an outer type ranges from 258 (length $2$) to 2861 (length $9$), and $\log_2 B\le124$. Up to 99 primes are used; the tables in §8 give the numbers per case. For every outer type, the two-prime modulus of the previous version ($M\approx2^{62}$) is far below $2\Lambda B$. It suffices only for some short middle types (1 of 28 types). Check E1 records this: the earlier outer values were correct but not certified.

*Independent exact recomputation.* Check E3 recomputes complete Part D cases in exact rational arithmetic (Python `Fraction`), with the iterative division algorithm instead of the closed form. It obtains identical values and identical vanishing of negative powers.

### 4.4 What a certified number means

For fixed data on a fixed toric surface, each number reported is the exact value of an explicit finite sum. That sum is the Bott localization formula for (3.1) on the smooth projective variety $X^{[n_1]}\times X^{[n_2]}$, built from our characters. It is the integral (3.1) provided our encoding of $E$, $R$ and $\mu_\beta$ by characters is correct. That encoding is the implementation risk. It is tested by the vanishing (5.2), by the negative controls, by the cancellation of all negative powers of $\epsilon$, by independence of $\xi$ and by agreement with the formal chain of [1, Lemma 7.3]. It is not proved.

On a toric surface with $\beta\perp K$ and $T,H,L_i\in\mathbb ZK$, [1, (5.19)] gives $c_*=\langle C_*,\beta\boxtimes\beta\rangle/\beta^2$. For $K^2\le 8$ no universality assumption enters the values of $c_*$, but the identification uses the decomposition of [1, Prop. 5.3].

## 5. Sections 3–5: the vanishing (5.2) and the fixed-point formula

On a toric surface ($p_g=q=0$), the fixed locus of [1, Prop. 4.4] is $|T|\times|H|\times X^{[n_1]}\times X^{[n_2]}$, over all effective ordered pairs $T+H=D$. Theorem 5.4 of [1] then predicts
$$\sum_{(T,H)}\ \sum_{n_1+n_2=N(H)}\langle C_*(T,H;n_1,n_2),\beta\boxtimes\gamma\rangle=0\quad\text{whenever }v>p+2.\qquad(5.1)$$

*Results (exact rational arithmetic).*

- On $\mathbb P^2$ with $\beta=\gamma=h$, we took $(L_1,L_2,D,n)\in\{(0,0,h,0),(0,0,2h,1),(0,0,2h,2),(h,0,2h,1),(0,h,2h,3),(2h,0,h,1),(0,0,3h,2)\}$ and every admissible $p\in\{0,v-4,v-3\}$. That gives 19 tests, with point lengths up to $3$.
- On $\mathbb P^1\times\mathbb P^1$ we used mixed pairings $\beta\boxtimes\gamma$, by polarization, with $L_1\ne L_2$, in three data sets (12 tests).

**Every sum (5.1) is exactly $0$**, and every negative power of $\epsilon$ cancels. The individual fixed contributions are nonzero. For example, for $\mathbb P^2$, $D=2h$, $n=1$, $p=0$ they are $(2h,0):\{-5,3\}$, $(h,h):\{4\}$ and $(0,2h):\{3,-5\}$.

*Negative controls.*

- (i) If the Carlsson–Okounkov factor $e(E_{ij})$ is moved to the numerator of (5.4), the sums become $590$ and $100$.
- (ii) At the boundary $p=v-2$, where (5.2) forces nothing, $\mathbb P^2$ with $(0,0,h,0)$ gives $-2$.

*Conclusion.* On toric surfaces, the fixed-point formula of [1] is consistent with virtual localization, including its signs and the placement of $E_{ij}$ in the denominator. So are the Chern-character insertion [1, (5.5), (5.17)] and the degree vanishing (5.2). These checks hold on $p_g=q=0$ surfaces, where the obstruction theory is the standard one. They say nothing about the derived constructions of [1, §3] on irregular surfaces.

## 6. Section 6: lattice lemmas and inequalities

- **Lemma 6.2.** For $b=1,\dots,8$ we enumerated all 2352 characteristic vectors $(u;v_1\ge\dots\ge v_b>0)$ of $I_{1,b}$ with $u^2-\sum v_i^2=9-b$ and $u\le U(b)$, where $U=301,201,101,61,41,31,25,21$. For each we ran the reflection descent of [1] and asserted at each step:
  - for $b\ge3$: $\ell^2-u^2\ge(9-b)(v_3^2-1)>0$ and $\ell^2<3u^2$;
  - for $b=2$: $\ell^2-u^2=2v_1v_2-7>0$ and $4\ell^2<9u^2$;
  - in both cases: $0<u'<u$.

  We then pulled the class $-e_i$ back through the isometries and checked $h_0^2=-1$ and $K_0h_0=1$. Descent needs at most 7 reflections. In the even case the only solutions of $2ab=8$ with $a,b$ even are $\pm(2,2)$, and the even indefinite case occurs only for $b=1$.
- **(6.1)–(6.3).** For $k_0=1,\dots,8$, with both parities at $k_0=8$: $(h')^2=-1$, $Kh'=1$, $\alpha K=0$, $\alpha^2=\alpha h'=h_0^2-a^2/k_0<0$.
- **(6.5).** $v=2d>p+2$ for $k=1,\dots,5$. [N] Without the blowups ($k=6,7,8$, $d=3$, $p=k-2$) the inequality fails, as [1] says.
- **Lemma 6.4, exhaustively.** For each $k\le5$, the only $(r,s)$ with $r>k$, $dk-r>k$, $r\le s<r^2/k$, $s\equiv r\pmod 2$ and $N\ge0$ is $(k+1,k+1)$, with $N=0$ and $m_T=p$. This reproduces (6.10). [N] Raising $n$ by $3$ admits other pairs, e.g. $(k,r,s)=(3,5,5)$, so the bound (6.6) is what isolates $N=0$.
- **Lemma 6.3.** Write $P=\pi^*P_0+\sum a_jE_j$ with $r_0=K_0P_0\ge0$ and $s_0=P_0^2$. We checked the numerical implications used in the proof on the box $0\le r_0<40$, $-60\le s_0$, $|a_j|\le6$ ($1.18\cdot10^6$ cases): strict Hodge index on $X_0$ together with $m_P\ge0$ forces $r_0>k_0$ and $KP>0$, and then $KP>k$. This supports the short proof but is not a proof. The proof itself is elementary, and we found no gap in it.
- **Lemma 6.5 and (6.11).** $KH=H^2=k+1$, $m_H=0$, $m_T=p$, $B_0(K-H)=-a<0$ and $B_0(K-T)=(2-d)k_0+a<0$. Also $\chi(T-H+K)-\chi(T+K)=-TH$ with $TH$ even, so $R(0,0)=1$.

## 7. Section 7: the $K^2=9$ numerics and $c_{\rm mid}=12$

### 7.1 Numerics and the formal chain

All entries of table (7.2) agree with (4.2) and with $m_P=P(P-K)/2$ for $H\equiv aG$, $K\equiv3G$, $G^2=1$. The cases $a=1,2,7,8$ have a negative $m$, and $a=4,5$ have zero length. Further: $v=13>9=p+2$, $p+2-v=-4$, $\chi(K)=1$, $\chi(2K)=\chi(-K)=10$, $h^0(3K)=\chi(3K)=28$ and $h^0(2K-\epsilon)=10$.

In Lemma 7.3 of [1] we checked symbolically:

- the scalar part (7.8) $=-(1-x)$;
- the expansion behind (7.11): the Chern-degree-two part of $[x^2]\,(1-x)e_x(U^\vee)/e_{1-x}(N)$ is $u_2+2u_1\nu_1+\nu_1^2-\nu_2$;
- the pullbacks (7.13) and the bracket $P_1P_2-(3P_1+2P_2)E+3E^2$;
- $\sigma_*(\zeta^2)=c_2(\mathcal O_\Delta)=-[\Delta]$, which gives $\pi_*E^2=-[\Delta]$ as in (7.14).

These give $I=-\tfrac12\cdot3\cdot(-1)\cdot4\alpha^2=6\alpha^2$ per order, hence the value $c_{\rm mid}=12$ of [1].

### 7.2 A second computation by exact localization, under Assumption U

For the middle type we computed the Hilbert part of (3.1) for both orders, without the scalar factors and without $h^p$:
$$G_{(T,H)}(x)=\sum_{n_1+n_2=2}\int_{X^{[n_1]}\times X^{[n_2]}}E\,R_{\rm loc}\,\mu_\beta^2/\beta^2 .$$
We did this on toric surfaces with $K^2=8,7,\dots,1$: $\mathbb P^1\times\mathbb P^1$ and iterated toric blowups of $\mathbb P^2$, with $\beta\perp K$, $T=2K$, $H=K$ and the reverse order. The arithmetic is exact rational. Results:

- $G_{(2K,K)}=-2x-8x^2-20x^3+\dots$ and $G_{(K,2K)}=2x-8x^2+20x^3+\dots$, **identical for all eight values $K^2=1,\dots,8$**;
- the distributions $(1,1)$ and $(0,2)$ (resp. $(2,0)$ and $(1,1)$) vanish identically, as [1] proves via $c_{\rm top}(\mathcal O^{[n]})=0$.

The scalar factors of (5.4) depend on the data only through Riemann–Roch. At $K^2=9$ they are $-(1-x)$ for $(2K,K)$ and $-(1+x)$ for $(K,2K)$. Extracting $[x^9]\,x^7(\cdot)\,G$ gives **$6$ for each order**. The second order is computed directly, not by the $t\mapsto -t$ exchange.

The passage from $K^2\le8$ to $K^2=9$ needs the following property. No toric surface with $K^2=9$ has a class orthogonal to $K$.

> **Assumption U (universality with a degree bound).** Fix $n_1,n_2\ge0$. For smooth projective surfaces with $\chi(\mathcal O)=1$, line classes $L_1,L_2,T,H\in\mathbb ZK$ (fixed multiples) and $\beta\in H^2(X)$ with $\beta K=0$, consider the integral over $X^{[n_1]}\times X^{[n_2]}$ of each fixed $x$-coefficient of $E\,R_{\rm loc}\,\mu_\beta^2$. It equals $\beta^2\,g(K^2)$ for a polynomial $g$, independent of $X$, of degree at most $7$.

*Justification and status.* For one Hilbert scheme and tautological bundles, universality — the integral is a universal polynomial in the intersection numbers of $K$, $c_2$ and the line classes — is [2, Thm. 4.1]. That proof is a recursion through the nested Hilbert schemes $X^{[r-1,r]}$. The integrand here has two Hilbert factors and Ext classes $R\mathrm{Hom}_\pi(I_i,I_j(P))$. By Grothendieck–Riemann–Roch these are polynomials in Chern characters of the universal ideals and in classes pulled back from $X$ [1, (5.13)–(5.14)]. The same recursion applied to each factor in turn is exactly [1, Lemma 5.2]. It shows that the integral is a polynomial in the intersection numbers. Each monomial contains at most one intersection number per connected component of non-output slots, hence at most $n_1+n_2$ of them, and each such number is linear in $K^2$ here (with $c_2=12-K^2$). So the degree of $g$ is at most $n_1+n_2=2$. Universality statements of this kind, for integrals over $X^{[n_1]}\times X^{[n_2]}$ involving Ext classes between the two universal ideals, are also used in the Vafa–Witten literature [22].

We have not checked a published statement covering exactly this integrand, so we treat U as an assumption. We need much less than the expected degree $\le2$: a polynomial of degree $\le7$ that is constant at the eight values $K^2=1,\dots,8$ is constant, so $g(9)=g(8)$. Under Assumption U, the localization computation gives **$c_{\rm mid}=12$ at $K^2=9$, with both orders computed directly**. This is a second derivation of the value of [1], not an independent proof of [1, Lemma 7.3]. The formal chain of §7.1 does not use Assumption U. Assumption U is used nowhere else in this paper; all values at $K^2\le8$ in §8 are computed directly.

## 8. Beyond the preprint: testing $c_{\rm out}=s\,c_{\rm mid}$

### 8.1 The prediction and its hypotheses

Lemma 7.2 of [1] compares universal coefficients on the Cartwright–Steger surface. Its proof uses the following facts about the auxiliary surface $Y$, all taken from [1]:

- $p_g=q=1$ and $K_Y$ ample, so the obstruction theory is perfect ([1, Lemma 3.3] with $KD>2K^2$);
- the high/low choice of [1, §4.4];
- the cosection support lemma [1, Lemma 4.7], which is numerical and valid for any $K^2$ and any Picard rank (we verified its alternative $KP\in\{0,K^2\}$ for $k=1,\dots,9$);
- the canonical sign lemma [1, Lemma 4.8], which uses $h^0(K)=1$ and the smoothness of the Picard curve ($q=1$), not the value of $K^2$;
- the restriction to fibres [1, Prop. 4.9], and the vanishing of the pairing of external products with $\mathrm{Re}\,\omega$.

Consider a surface $Y_k$ with $p_g=q=1$, $K$ ample and $K^2=k$, and data $L_1=0$, $L_2=cK$, $D=3K$, $n$, $p$ with $v=2n-3(c+1)k>p+2$. The surviving types are $(3K,0)$ and $(0,3K)$ with multiplier $1$, and $(2K,K)$ and $(K,2K)$ with multiplier $-s$. Their lengths are
$$N(0)=n,\quad N(3K)=n-3ck,\quad N(K)=n-(2+c)k,\quad N(2K)=n-2(1+c)k.$$
The hypotheses behind the prediction are:

- **(H1)** a minimal surface $Y_k$ with $p_g=q=1$, $K^2=k$ and **$K$ ample** exists;
- **(H2)** Lemmas 3.3, 4.5–4.8 and Proposition 4.9 of [1] hold for $Y_k$ with these data; [1] states them for $D=3K$, $L_1=L_2=0$, and they use only $KD>2K^2$;
- **(H3)** the identification $s=1$ via the Chang–Kiem coefficient $(-1)^{\chi(\mathcal O)}$ [9, Thm. 1.3], as noted in [1] after Lemma 4.8.

> **Prediction 8.1.** Under (H1)–(H3), $c_{\rm out}(k;c,n,p)=c_{\rm mid}(k;c,n,p)$, where $c_{\rm out}$ sums the universal coefficients of both orders of $(3K,0)$ over all distributions, and $c_{\rm mid}$ does the same for $(2K,K)$.

Both sides are universal numbers [1, Prop. 5.3]. For $k\le8$ we compute them on a toric surface with $K^2=k$ and $\beta\perp K$, including $c_{\rm out}$, which [1] never computes.

How much the hypotheses are known varies with $k$:

- Minimal surfaces with $p_g=q=1$ exist for $2\le K^2\le9$: for example [16] for $K^2=2$, [17] for $K^2=3$ and [18] for $K^2=9$.
- All of them have $K^2\ge2$, by Debarre's inequality $K^2\ge2p_g$ for irregular surfaces [19].
- **We did not verify ampleness of $K$ for any example with $K^2\le8$.** For $k=2,3$, Prediction 8.1 is therefore conditional on (H1) with ampleness.
- (H2) for $L_2\neq0$ is our reading of [1] and was not checked line by line.
- For $k\le1$, (H1) fails, so the prediction has no geometric basis. A positive result there is evidence of a formal identity (Conjecture 8.2).

The cases with $c=0$ and $p+2-v$ odd are uninformative, because the two orders cancel by the $t\mapsto-t$ symmetry of [1, (5.2)]. For $c\ne0$ no such symmetry is available.

### 8.2 Results (certified)

Every value is certified (Proposition 4.3), and every negative power of $\epsilon$ vanishes. "Distributions" lists $c_*(T,H;n_1,n_2)$ for $n_1+n_2=N$. The last column gives the certificate sizes for the largest type of the case: $\log_2\Lambda$ / $\log_2B$ / number of primes.

| $K^2$ | $L_2$ | $n$ | $p$ | $v$ | outer types: length, sum | middle types: length, sum | $c_{\rm out}$ | $c_{\rm mid}$ | informative? | certificate |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 6 | 0 | 6 | (3K,0): 6, $-6$; (0,3K): 6, $-6$ | (2K,K): 2, $-6$; (K,2K): 2, $-6$ | $-12$ | $-12$ | yes | 1477 / 84 / 53 |
| 2 | 0 | 6 | 2 | 6 | (3K,0): 6, $0$; (0,3K): 6, $0$ | (2K,K): 2, $0$; (K,2K): 2, $0$ | $0$ | $0$ | yes | 1477 / 84 / 53 |
| 1 | 0 | 4 | 1 | 5 | (3K,0): 4, $0$; (0,3K): 4, $0$ | (2K,K): 2, $0$; (K,2K): 2, $0$ | $0$ | $0$ | yes | 843 / 49 / 31 |
| 1 | 0 | 5 | 1 | 7 | (3K,0): 5, $0$; (0,3K): 5, $0$ | (2K,K): 3, $0$; (K,2K): 3, $0$ | $0$ | $0$ | yes | 1208 / 61 / 43 |
| 2 | $-K$ | 2 | 0 | 4 | (3K,0): 2, $0$; (0,3K): 8, $0$ | (2K,K): 0, $0$; (K,2K): 2, $0$ | $0$ | $0$ | yes | 2373 / 113 / 83 |
| 2 | $-K$ | 2 | 1 | 4 | (3K,0): 2, $0$; (0,3K): 8, $0$ | (2K,K): 0, $0$; (K,2K): 2, $0$ | $0$ | $0$ | yes | 2373 / 113 / 83 |
| 2 | 0 | 7 | 0 | 8 | (3K,0): 7, $48$; (0,3K): 7, $48$ | (2K,K): 3, $48$; (K,2K): 3, $48$ | $96$ | $96$ | yes | 1917 / 96 / 67 |
| 2 | 0 | 7 | 2 | 8 | (3K,0): 7, $0$; (0,3K): 7, $0$ | (2K,K): 3, $0$; (K,2K): 3, $0$ | $0$ | $0$ | yes | 1917 / 96 / 67 |
| 2 | 0 | 7 | 4 | 8 | (3K,0): 7, $0$; (0,3K): 7, $0$ | (2K,K): 3, $0$; (K,2K): 3, $0$ | $0$ | $0$ | trivial | 1917 / 96 / 67 |
| 2 | $-K$ | 3 | 0 | 6 | (3K,0): 3, $0$; (0,3K): 9, $12$ | (2K,K): 1, $0$; (K,2K): 3, $12$ | $12$ | $12$ | yes | 2861 / 124 / 99 |

*$K^2=3$, $n=8$: partly certified.* For $p=1$ and $p=3$ ($v=7$), three of the four types are certified: the outer order $(3K,0)$ and both middle orders. The $(3K,0)$ distributions are those listed below. They reach $7.1\cdot10^5$ and sum to $6$ for $p=1$ and to $0$ for $p=3$. The middle sums are $6+6=12$ for $p=1$ and $0$ for $p=3$. The certificates have $\log_2\Lambda=2071$, $\log_2B=115$ and $73$ primes. The certified run of the second outer order $(0,3K)$ did not finish within our time budget. Its value, $6$ (resp. $0$), comes from the previous version's two-prime computation and is **modular evidence only**. So $c_{\rm out}=c_{\rm mid}=12$ at $K^2=3$ is certified for one outer order only. The script contains this case under `--more`.

*Two further cases are not certified in this version.* The previous version also computed $K^2=2$, $L_2=+K$, $n=8$, $p=0,1$ (§8.2) and $K^2=2$, $D=4K$, $n=8$, $p=0,2,4$ (§8.4). In both, $c_{\rm out}=c_{\rm mid}=0$ with nonzero length-8 distributions (up to $7422$). Those values came from two primes and rational reconstruction, so they are **modular evidence only**. We do not use them, and they are not counted below. The script contains both cases under the option `--more`, but they were not run for this version within our time budget.

Examples of distributions $(c_*(n_1,N-n_1))_{n_1=0..N}$:

- $K^2=2$, $n=6$, $p=0$, type $(3K,0)$: $0,116,-104,768,-3316,4162,-1632$ (sum $-6$);
- $K^2=2$, $n=7$, $p=0$, type $(3K,0)$: $0,-1344,600,11448,-87072,217404,-214368,73380$ (sum $48$);
- $K^2=3$, $n=8$, $p=1$, type $(3K,0)$: $0,-480,624,11946,-137712,473859,-714297,497754,-131688$ (sum $6$);
- $K^2=3$, $n=8$, $p=3$, type $(3K,0)$: $0,-168,336,6348,-59928,183108,-254772,167352,-42276$ (sum $0$);
- $K^2=1$, $n=5$, $p=1$, type $(3K,0)$: $0,10,-10,-10,10,0$ (sum $0$);
- $K^2=2$, $L_2=-K$, $n=2$, $p=0$, type $(0,3K)$: $-2376,7068,-7398,3138,-432,6,-60,54,0$ (sum $0$);
- $K^2=2$, $L_2=-K$, $n=3$, $p=0$, type $(0,3K)$: $223314,-749340,929922,-511512,113148,-5472,-1080,3072,-2040,0$ (sum $12$). Here the middle side is the single distribution $(0,3)$ of $(K,2K)$, equal to $12$.

In every middle type, all points lie on the factor whose divisor is $2K$: the distribution is $(N,0)$ for $(2K,K)$ and $(0,N)$ for $(K,2K)$. This is the mechanism of [1, Lemma 7.3], since $(K-K)^{[n]}=\mathcal O^{[n]}$ has vanishing top Chern class.

**In every case $c_{\rm out}=c_{\rm mid}$, so Prediction 8.1 holds with $s=1$.** Many of the cases are informative. At $K^2=2$, $n=7$, $p=0$, the eight outer distributions sum to $48=c_{\rm mid}/2$.

### 8.3 Discussion and a conjecture

1. **Support for Lemma 7.2.** Lemma 7.2 of [1] rests on Lemmas 4.5–4.9 of [1] and on transporting the formal coefficient from a $q=1$ surface to universal numbers. If any of these steps changed the bookkeeping, the analogous identity would generically fail at $K^2=2,3$. Examples: a missing surviving fixed type, a wrong sign or multiplicity of the canonical contribution, an error in the restriction to fibres, or a $q$-dependence in the transport. The identity holds, with $s=1$. Our data are inconsistent with $s\ne1$ in every informative case with $c_{\rm mid}\neq0$, for example $c_{\rm out}=c_{\rm mid}=-12$ at $K^2=2$, $n=6$, $p=0$. This is evidence for Lemma 7.2, not a proof: we test a numerical consequence, not the derived-geometric constructions on $Y$, and at $k=2,3$ the test is conditional on (H1)–(H2).
2. **A formal identity.** The identity also holds at $K^2=1$ ($n=4,5$), where (H1) fails. There, nonzero outer distributions cancel to $0=c_{\rm mid}$ for $D=3K$, and to $-4=c_{\rm mid}$ for $D=4K$ (§8.4). This suggests:

> **Conjecture 8.2.** Fix integers $k\ge1$, $d\in\{3,4\}$, $c$, $n\ge0$, $p\ge0$ with $v:=2n-d(c+1)k>p+2$. Consider the numerical data $\chi(\mathcal O)=1$, $K^2=k$, $\int c_2=12-k$, $L_1=0$, $L_2=cK$, $D=dK$, $t=\tfrac12$. For an ordered pair $(T,H)$ and lengths $n_1+n_2=N(H)$ as in (4.2), let $c_*(T,H;n_1,n_2)$ be the universal diagonal coefficient of [1, Prop. 5.3]. Equivalently, $c_*=\langle C_*,\beta\boxtimes\beta\rangle/\beta^2$ on any surface with these data carrying a class $\beta\perp K$ with $\beta^2\ne0$. Set
> $$c_{\rm out}=\sum_{(T,H)\in\{(dK,0),(0,dK)\}}\ \sum_{n_1+n_2=N(H)}c_*,\qquad c_{\rm mid}=\sum_{(T,H)\in\{((d-1)K,K),(K,(d-1)K)\}}\ \sum_{n_1+n_2=N(H)}c_*,$$
> where a type with $N(H)<0$ or $m_T<0$ or $m_H<0$ contributes $0$. Then $c_{\rm out}=c_{\rm mid}$.

   The conjecture is verified, with certified arithmetic, in the 13 data sets of §8.2 and §8.4. One of them is trivial; the others are informative. No hypothesis on the existence of surfaces with $p_g=q=1$ enters it. At the data of [1] ($k=9$, $d=3$, $c=0$, $n=20$, $p=7$) it predicts $c_{\rm out}=12$, which is consistent with $c=12(s+\tau_X)$ and $s=1$. A direct proof, for instance at the level of generating series, would make the $K^2=9$ branch of [1] independent of the Cartwright–Steger surface. We have no such proof. For $d\ge5$ we have not determined which fixed types survive, so the conjecture is stated only for $d=3,4$.
3. **Trivial cases.** In some cases every distribution vanishes individually (marked "trivial"). Such cases carry no information and are listed for completeness.

### 8.4 An extension: $D=4K$

[1] fixes $D=3K$ in its setting (ii). The proof uses $KD>2K^2$, in [1, Lemma 3.3] with $r=2$ and in the high/low choice. We believe the same argument applies to $D=4K$, but have not checked it in detail. If it does, [1, Lemma 4.7] again leaves only the low divisors $0$ and $K$. For $(2K,2K)$ both indices are high, and the low class $2K$ has no degeneracy point. The surviving types are then $(4K,0)$ and $(0,4K)$ with multiplier $1$, and $(3K,K)$ and $(K,3K)$ with multiplier $-s$. Their lengths are $N(0)=N(4K)=n$ and $N(K)=N(3K)=n-3k$ (for $L_1=L_2=0$). The same prediction $c_{\rm out}=s\,c_{\rm mid}$ follows. Certified results:

| $K^2$ | $n$ | $p$ | $v$ | outer: length, sum | middle: length, sum | $c_{\rm out}$ | $c_{\rm mid}$ | informative? | certificate |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 0 | 6 | (4K,0): 5, $-2$; (0,4K): 5, $-2$ | (3K,K): 2, $-2$; (K,3K): 2, $-2$ | $-4$ | $-4$ | yes | 1208 / 76 / 44 |
| 1 | 5 | 1 | 6 | (4K,0): 5, $-1$; (0,4K): 5, $1$ | (3K,K): 2, $-1$; (K,3K): 2, $1$ | $0$ | $0$ | yes | 1208 / 76 / 44 |
| 1 | 5 | 3 | 6 | (4K,0): 5, $2$; (0,4K): 5, $-2$ | (3K,K): 2, $0$; (K,3K): 2, $0$ | $0$ | $0$ | yes | 1208 / 76 / 44 |

The distributions of $(4K,0)$ at $K^2=1$, $n=5$, $p=0$ are $0,40,-32,-68,80,-22$ (sum $-2$), and the middle distribution is the single value $-2$. So the identity holds for $D=4K$ in the computed cases.

### 8.5 Why $c_{\rm out}$ at the data (7.1) is out of reach here

At $K^2=9$ the outer type needs $\int$ over $X^{[n_1]}\times X^{[n_2]}$ with $n_1+n_2=20$. Each toric fixed point contributes a sum over about $8\cdot10^4$ pairs of partitions, each a Laurent series of length $81$ in $\epsilon$ and $28$ in $x$. Certification at that length would also need $\Lambda$ of several tens of thousands of bits. Our engine handles outer length $9$ on a surface with $10$ fixed points; length $20$ would take many orders of magnitude longer with this method. An informative case at $K^2=4$ ($n=10$, $p=2$, where $c_{\rm mid}=-12$ is predicted; outer length $10$) is also beyond the present time budget and remains open.

## 9. What the computations do not check, and what they depend on

**Not checked.**

- **Derived foundations** ([1, Props. 3.4, 3.6; Lemmas 3.1, 3.2, 3.5]): perfectness of the determinant-fixed theory through the derived fibre (3.5), and identification of the fixed obstruction *morphism* needed for [11]. We checked only their numerical shadows: $v$, the virtual tangent classes and the moving class (3.10). The arguments cite [12, 13, 14]. They seemed coherent to us but were not checked line by line.
- **Lemma 4.5** (relative determinant pullback via [15]) and **Lemma 4.6** (excess bundle) of [1]. These are not computable here. Prediction 8.1 depends on them, and its confirmation is indirect support only.
- **Lemma 4.8 of [1]**: the sign $-s$ with $s>0$, and $s=1$ via [9]. Our data are consistent with $s=1$, and inconsistent with $s\ne1$ wherever $c_{\rm mid}\ne0$, presupposing the rest of the argument.
- **Lemma 7.2 at the data (7.1)**: not computed (§8.5).
- **Section 8 of [1]** (Roitman, Kahn–Murre–Pedrini, de Cataldo–Migliorini): standard citations, not checked.

**Dependencies of the numerical results.**

- (a) *Implementation.* The certified numbers are exact values of our finite localization sums (§4.4). Their identification with (3.1) depends on our encoding of [1, (5.3)–(5.5)] by characters. This is tested, not proved.
- (b) *Arithmetic.* This rests on Lemmas 4.1–4.2 and Proposition 4.3, on the correctness of the three backends (cross-checked by E3 and by a randomized test of the closed-form division), and on IEEE rounding for the majorant.
- (c) *The formal diagonal-coefficient rule.* We read $c_*$ off by [1, (5.19)], which presupposes the decomposition of [1, Prop. 5.3]. We do not re-implement the graph rule. If that rule were inconsistent across surfaces, our toric values would still be what (5.19) defines on toric surfaces, but their transport to $Y$ would fail.
- (d) *Assumption U*, only for the passage of §7.2 to $K^2=9$.
- (e) *Hypotheses (H1)–(H3)*, only for interpreting §8 as a test of [1, Lemma 7.2].

## 10. Conclusion

Every computable item of [1] that we examined is confirmed, with proved arithmetic. Localization values are exact or certified by an explicit a-priori bound, and no claim rests on rational reconstruction. We found no discrepancy. The new contribution is a direct, certified computation of outer coefficients $c_{\rm out}$, which [1] avoids. It covers $K^2=1,2$ and $D=3K,4K$ completely, and $K^2=3$ for one outer order (outer point lengths up to $9$). In every case it agrees with the identity $c_{\rm out}=s\,c_{\rm mid}$, $s=1$, that underlies [1, Lemma 7.2], and it suggests that the identity is formal (Conjecture 8.2).

These checks reduce, but do not remove, several risks:

- the correctness of our localization encoding;
- the formal diagonal-coefficient rule of [1, Prop. 5.3], on which every reading of $c_*$ depends;
- Assumption U for the second derivation of $c_{\rm mid}$;
- the existence and ampleness hypotheses (H1)–(H2) for the auxiliary surfaces.

Above all, they do not touch the derived-geometric constructions of [1, §§3–4] or the length-20 outer coefficient, which no computation of this size can settle.

## References

1. OpenAI, *Bloch's conjecture for surfaces with $p_g=0$*, preprint, 24 September 2026, https://github.com/openai/math/tree/main/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026.
2. G. Ellingsrud, L. Göttsche, M. Lehn, On the cobordism class of the Hilbert scheme of a surface, J. Algebraic Geom. 10 (2001), 81–100; arXiv:math/9904095.
3. *What the machine invented: mining new mathematical instruments from OpenAI's October 2026 release of AI-generated mathematics*, arXiv:2610.17090, §9.1.4.
4. E. Carlsson, A. Okounkov, Exts and vertex operators, Duke Math. J. 161 (2012), 1797–1815.
5. A. Marian, D. Oprea, R. Pandharipande, Segre classes and Hilbert schemes of points, Ann. Sci. ÉNS 50 (2017), 239–267.
6. D. Oprea, R. Pandharipande, Quot schemes of curves and surfaces: virtual classes, integrals, Euler characteristics, Geom. Topol. 25 (2021), 3425–3505.
7. N. Arbesfeld, D. Johnson, W. Lim, D. Oprea, R. Pandharipande, The virtual K-theory of Quot schemes of surfaces, J. Geom. Phys. 164 (2021); arXiv:2008.10661.
8. W. Lim, Virtual $\chi_{-y}$-genera of Quot schemes on surfaces, arXiv:2003.04429.
9. H.-L. Chang, Y.-H. Kiem, Poincaré invariants are Seiberg–Witten invariants, Geom. Topol. 17 (2013), 1149–1163.
10. Y.-H. Kiem, J. Li, Localizing virtual cycles by cosections, J. Amer. Math. Soc. 26 (2013), 1025–1050.
11. T. Graber, R. Pandharipande, Localization of virtual classes, Invent. Math. 135 (1999), 487–518.
12. K. Behrend, B. Fantechi, The intrinsic normal cone, Invent. Math. 128 (1997), 45–88.
13. B. Toën, M. Vaquié, Moduli of objects in dg-categories, Ann. Sci. ÉNS 40 (2007), 387–444.
14. T. Schürg, B. Toën, G. Vezzosi, Derived algebraic geometry, determinants of perfect complexes, and applications to obstruction theories, J. Reine Angew. Math. 702 (2015), 1–40.
15. C. Manolache, Virtual pull-backs, J. Algebraic Geom. 21 (2012), 201–245.
16. F. Catanese, On a class of surfaces of general type, in *Algebraic Surfaces*, CIME 1977, Liguori (1981), 269–284.
17. F. Catanese, C. Ciliberto, Surfaces with $p_g=q=1$, Symposia Math. 32 (1991), 49–79.
18. D. I. Cartwright, V. Koziarz, S.-K. Yeung, On the Cartwright–Steger surface, J. Algebraic Geom. 26 (2017), 655–689.
19. O. Debarre, Inégalités numériques pour les surfaces de type général, Bull. Soc. Math. France 110 (1982), 319–346.
20. V. Guletskii, The Bloch conjecture, arXiv:2512.12451.
21. K. Banerjee, Bloch's conjecture on surfaces with $p_g=q=0$, $K^2=9$, arXiv:2508.13594.
22. L. Göttsche, M. Kool, Virtual refinements of the Vafa–Witten formula, Comm. Math. Phys. 376 (2020), 1–49; arXiv:1703.07196.
23. M. F. Atiyah, R. Bott, The moment map and equivariant cohomology, Topology 23 (1984), 1–28.
24. J. von zur Gathen, J. Gerhard, *Modern Computer Algebra*, 3rd ed., Cambridge Univ. Press (2013), §5.4 (Chinese remainder algorithm).
25. N. J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., SIAM (2002), Ch. 3.

## Appendix: reproducibility

**Reference run.** The reference run is `python3 -I verify.py --full --extra --jobs 2`. `verify_output.txt` is its log. The logged run took 76 s because it reused checkpointed Part D tasks (see *Provenance* below). Computing those certified and exact-rational tasks took about 5000 CPU-seconds in total; the length-9 type alone took 2435 s, and the longest length-8 type 982 s. It runs:

- Parts A–C;
- seven Part D cases (13 checks): the five default cases, the heavier case $K^2=2$, $n=7$, and the asymmetric length-9 case $K^2=2$, $L_2=-K$, $n=3$;
- Part E, including exact-rational recomputations of two complete Part D cases.

**Default mode.** `python3 -I verify.py --jobs 2` takes about 25 minutes on two cores. It runs Parts A–C, five Part D cases and Part E.

**Not run.** The case $K^2=4$, $n=10$ was not run. The `--more` cases were not completed: for $K^2=3$, $n=8$, three of its four types are certified and recorded in `partD_results.jsonl`.

**Provenance of the log.** Because of the time budget, the certified Part D tasks were computed by the same engine in an earlier invocation, run as two processes plus one separate process for the length-9 case. They were stored in the checkpoint file `partD_results.jsonl`, together with the exact-rational recomputations used by check E3. The logged run then reused them, and the log marks the Part D tasks `[checkpoint]`. Parts A–C, the comparisons of Part E and checks E1–E2 were computed in the logged run itself. Running without `--ckpt` recomputes everything. The script that produced the checkpoint differs from the shipped one only in the case lists and command-line options.

**Output format.** Each check prints a running number, a tag ([E] exact or certified, [N] negative control) and PASS or FAIL. There are no floating-point checks. For every Part D type, the log lists $\log_2\Lambda$, $\log_2B$, the number of primes and $\log_2M$, so the certificate inequality $M>2\Lambda B$ can be read off. The script asserts it before every lift. The file `partD_results.jsonl` in the supplement records the certified values and certificate sizes of every Part D type. The script ends with `FALLOS = 0`. Requirements: Python 3, NumPy, SymPy.
