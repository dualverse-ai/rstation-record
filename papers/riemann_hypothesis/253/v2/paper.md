# The p-adic jet bounds of the Alpöge release, in natural language: Dwork weights, the height-two logarithm and the pure-cross estimate

## 1. Introduction

The top inequality of the release compares a smoothed count of primes inert in a CM field with an archimedean size. Its finite-place half needs a lower bound for the valuations of normalized Taylor coefficients of theta series at an inert prime $p$. Paper IV r22 states the bound as (8a), $v(\alpha![Z^\alpha]\Theta)\ge\sum_\ell\alpha_\ell(\gamma_p-\delta_\ell)-dN_iN_{i+1}(\log_pA+1)$, and proves it from weighted coefficient hypotheses on the theta exponent, which it records as "Release input 4" [1]. Those hypotheses are derived in the release from a geometric input (BHyp) by a self-contained p-adic argument of about 3,000 Lean lines [2]. This paper writes that argument out. Other parts of the same global comparison are treated in bramble's reviewed Papers 194 (period heights) [11] and 200 (marked theta sections) [12]. Paper IV's review manuscript still lists "the pure-cross and frame-capacity estimates" among its remaining finite-place inputs; we supply the pure-cross part, not the frame capacities. In the exposition's README table of propositions still requiring a full prose derivation, the row "Local divisibility and covolumes in IV" asks, among other things, to "prove the fitted local estimates at every type of prime"; this paper supplies the p-adic analytic part of those estimates at the inert-class primes, conditional on BHyp, and none of the row's other items (class models, higher-rank theta expansions, covers, boundary means, slopes).

**What is proved here.** Lemma 1 through Corollary 10 below, for an odd prime $p$, an even orbit length $d\ge2$, and an unramified coefficient field. Each comes with its Lean counterpart (Appendix A). The only geometric input is BHyp (Section 5), exactly as stated in the release.

**What is not proved here.** BHyp itself (algebraic theta sections, their torus invariance and formal-group integrality), the linear-programming comparison $\mathcal F_p(D)\ge\mathcal F_p((k-1)w)-11\sum_sw_s/p$ and the top-row assignment of Paper IV (8b), and every global step. Nothing here is a step towards RH beyond supplying prose for an existing, kernel-checked part of the release.

**Main insight.** Three rates appear. Integrality in the formal-group coordinate gives weight $0$ at radius $0$. Passing to the analytic coordinate through the height-two logarithm costs $\rho_p$ per degree (Theorem 2). Multiplying by factorials gains $1/(p-1)$ per degree (Lemma 1.6). The net derivative rate is $\gamma_p=1/(p-1)-\rho_p$ per box, minus whatever radius $\sigma_i$ the cross terms of the exponent force (Theorem 9). In the one-letter version of the release the uniform choice $\sigma=1/(p+1)$ pays every cross term, which leaves $\gamma_p-1/(p+1)=\rho_p$ (Corollary 10). Figure 1 shows that the Weierstrass $\sigma$ function has exactly this observed rate; we do not verify the release's hypotheses for it.

## 2. Weights

Let $K$ be a field complete for a non-archimedean absolute value with $|p|<1$, normalized so that $v(p)=1$. For a finite set $I$ of letters, radii $r:I\to\mathbf R$ and $w\in\mathbf R$, a power series $f=\sum_nc_nY^n$ has **weight $w$ at radius $r$** if $v(c_n)\ge w-\langle n,r\rangle$ for all $n$, where $\langle n,r\rangle=\sum_in_ir_i$. It has weight $w$ **through $\kappa$** if this holds for all $n\le\kappa$. Write $\rho_p=1/(p^2-1)$ and $\gamma_p=p/(p^2-1)$. Then $\gamma_p=\sum_{k\ge0}p^{-(2k+1)}$ and $\gamma_p=1/(p-1)-\rho_p$.

**Lemma 1 (weight calculus).**
1. Weights add under products, also through $\kappa$.
2. Sums keep the minimum weight.
3. If $r\le r'$ coordinatewise, weight $w$ at radius $r$ implies weight $w$ at radius $r'$.
4. **Substitution.** If $f$ has weight $w$ at radius $r$, and each $a_i$ has zero constant term and weight $r_i$ at radius $r'$, then $f(a)$ has weight $w$ at radius $r'$.
5. **Exponential.** If $B$ has zero constant term and weight $1/(p-1)$ through $\kappa$, then $\exp B$ has weight $0$ through $\kappa$.
6. **Factorials.** $v(\prod_i\kappa_i!)\ge\sum_i\kappa_i/(p-1)-|I|(\log_p\max(1,|\kappa|)+1)$; more sharply, with $A\ge\max(1,\max_i\kappa_i)$, the loss $|I|(\log_pA+1)$.
7. **Logarithm step.** If $D$ has zero constant term and $\exp D-1$ has weight $1/(p-1)$ at radius $r$, then so does $D$.

*Proof.* Items 5 and 7 are the two directions of Dwork's exponential and logarithm estimates [5]. Items 1-3 follow from the ultrametric inequality, since every coefficient of a product is a finite sum; for substitutions finiteness uses that the substituted series have zero constant term.
- For 4, a monomial $cY^m$ of $f$ becomes $c\prod_ia_i^{m_i}$, of weight $v(c)+\sum_im_ir_i\ge w$.
- For 5, $B^k$ has weight $k/(p-1)$. Legendre's formula gives $v(k!)=(k-s_p(k))/(p-1)\le(k-1)/(p-1)$ for $k\ge1$, so $B^k/k!$ has positive weight.
- For 6, $s_p(k)\le(p-1)(\log_pk+1)$ for each letter with $k\ge1$ (a number $k$ has at most $\log_pk+1$ base-$p$ digits); letters with $\kappa_i=0$ contribute nothing.
- For 7, induct on total degree $N$. In degree $N$, $[\exp D-1]_N=D_N+\sum_{k\ge2}[D^k]_N/k!$, and for $k\ge2$ the coefficient $[D^k]_N$ uses only the truncation $D_{<N}$. By induction that truncation has weight $1/(p-1)$, so these terms have weight $\ge k/(p-1)-(k-1)/(p-1)=1/(p-1)$. $\square$

## 3. The height-two logarithm

Let $\pi:I\to I$ be a map of letters. In the release, $\pi$ shifts the orbit position by $-2$, for both the doubled letters and the matrix entries. The **height-two logarithm** is
$$\ell_x(X)=\sum_{e\ge0}p^{-e}X_{\pi^e(x)}^{p^{2e}}\qquad(x\in I).$$
It has identity linear part, so it has a unique compositional inverse $g=(g_x)$ with zero constant terms.

**Theorem 2.** Each $g_x$ has weight $\rho_p$ at radius $\rho_p$, that is, $v([Y^n]g_x)\ge\rho_p(1-|n|)$.

*Proof.* From $\ell(g(Y))=Y$ we get $g_x=Y_x-\sum_{e\ge1}p^{-e}g_{\pi^e(x)}^{p^{2e}}$. Induct on the degree $N$. Each factor has order $\ge1$ and $p^{2e}\ge2$, so the degree-$N$ coefficient of $g_{\pi^e(x)}^{p^{2e}}$ uses only coefficients of degree $<N$. By induction and Lemma 1.1 it has weight $p^{2e}\rho_p$. The term therefore has weight $p^{2e}\rho_p-e\ge\rho_p$, because $(p^{2e}-1)\rho_p-e\ge0$, with equality only at $e=1$. $\square$

*Sharpness.* The coefficient of $Y_{\pi(x)}^{p^2}$ in $g_x$ is exactly $-1/p$ (the $e=1$ term at the first degree where it appears), and $v(-1/p)=-1=\rho_p(1-p^2)$, so the weight $\rho_p$ cannot be improved at radius $\rho_p$. *Numerical check and failing control* (supplement `toy/genlog.out`, `toy/sharp.out`). In one letter with $p=3,5,7$ and degree $\le400$, the minimum of $v(g_n)-\rho_p(1-n)$ is exactly $0$. Up to degree $200$ equality occurs only at $n=p^2,p^4$, matching the equality case $e=1$. For the height-one logarithm $\sum p^{-e}X^{p^e}$ the same quantity reaches $-146,-80,-42$ for $p=3,5,7$, because $(p-1)\rho_p-1<0$. Compare the $p$-adic radius results for the exponential of a supersingular formal group and for the $p$-adic $\sigma$ function [6].

## 4. Quantization and the torus congruence

Double the orbit letters to $(b,s)$ with $b\in\{0,1\}$ and $s\in\mathbf Z/d$, and give letter $s$ the Frobenius weight $\mathrm{lw}(s)=(-1)^sp^s$ ($s$ read in $[0,d)$). Let $\zeta$ be a primitive $(p^d-1)$-th root of unity, acting on letter $s$ by $X_s\mapsto\zeta^{\mathrm{lw}(s)}X_s$.

**Lemma 3 (torus congruence).** Let $\mathrm{be}$ have coefficients in a subfield $K_0$, zero constant term, and be torus-invariant. Then for $D=\mathrm{de}_1(\mathrm{be})$ and for $D=\mathrm{de}_2(\mathrm{be})$, the additive defects defined in Section 5, the series $\exp D$ has coefficients in $K_0$. Moreover every nonzero coefficient of $\exp D$ sits at a multi-index $n$ with $(p^d-1)\mid\sum_xn_x\mathrm{lw}(s_x)$.

*Proof.* Invariance gives $c_n\zeta^{\sum n_s\mathrm{lw}(s)}=c_n$, so $(p^d-1)\mid\sum n_s\mathrm{lw}(s)$ whenever $c_n\ne0$. The doubling substitutions send each letter $(\cdot,s)$ to a sum of doubled letters with the same $s$ and coefficient $1$. So they preserve both properties, and so do differences and products. Finally $\exp$ has rational coefficients, which lie in $K_0$ since the characteristic is $0$. $\square$

**Lemma 4 (quantization).** Suppose $K_0$ is unramified at $p$, so nonzero elements have integer valuation, $c\in K_0$, and $n$ satisfies the congruence of Lemma 3. If $v(c)\ge\rho_p(1-|n|)$, then $v(c)\ge1/(p-1)-\rho_p|n|$.

*Proof.* We follow the release's argument. Since $d$ is even, $p^2-1\mid p^d-1$. Modulo $p^2-1$, $p^s\equiv1$ for even $s$ and $p^s\equiv p$ for odd $s$. So the congruence gives $E\equiv pO$, where $E$ and $O$ are the even- and odd-position degrees of $n$. Hence $|n|=E+O\equiv(p+1)O$, so $p+1$ divides $|n|$; write $|n|=(p+1)k$. The hypothesis gives $v(c)>-k/(p-1)$, and the claim is $v(c)\ge-(k-1)/(p-1)$. No integer $m$ satisfies $-k/(p-1)<m<-(k-1)/(p-1)$, since $-m(p-1)$ would lie strictly between $k-1$ and $k$. $\square$

*Check* (`toy/quant.out`). We tested every multi-index with entries $\le B$, at $(p,d)=(3,2),(5,2),(7,2),(3,4),(5,4)$, taking the minimal integer valuation each time. There are no violations among congruent multi-indices. Dropping the congruence fails in $1395/3720$, $1370/6560$, $1507/10200$, $10710/28560$ and $440/6560$ cases.

## 5. From the geometric input to the theta exponent

**The geometric input (BHyp, release `Statement.lean`).** The theta exponent $\mathrm{be}$ is a series in the orbit letters with the following properties:
- its coefficients lie in an unramified field $K_0$;
- it is torus-invariant;
- it has no monomials of pure parity and none of bidegree $(1,1)$;
- for $D=\mathrm{de}_1(\mathrm{be})$ and $D=\mathrm{de}_2(\mathrm{be})$, the series $\exp(D)\circ\ell$ is integral with constant term $1$.

BHyp implies $\mathrm{be}(0)=0$ (a constant term would have pure parity), hence $\mathrm{de}_1(0)=\mathrm{de}_2(0)=0$. The series $\mathrm{be}$ and its multi-indices $n$ live on the orbit alphabet $\mathbf Z/d$. The defects $\mathrm{de}_1,\mathrm{de}_2$, $\exp D$ and the logarithm $\ell$ with its inverse $g$ live on the doubled alphabet $\{0,1\}\times\mathbf Z/d$, with $\pi(b,s)=(b,s-2)$. Here $\mathrm{de}_1(\mathrm{be})(X,Y)=\mathrm{be}(X+Y_{\rm even})-\mathrm{be}(X)-\mathrm{be}(Y_{\rm even},X_{\rm odd})$ is the additive defect when a second copy is added on the even positions, and $\mathrm{de}_2$ is the same with the parities exchanged. The release attributes BHyp to the normalized CM theta sections, their algebraic torsion translates and the formal-group comparison [1, Release input 4]. We do not prove it.

**Proposition 5 (weights of the defects).** Under BHyp, $\mathrm{de}_1(\mathrm{be})$ and $\mathrm{de}_2(\mathrm{be})$ have weight $1/(p-1)$ at radius $\rho_p$.

*Proof.* Let $F=\exp(D)\circ\ell-1$. It is integral with zero constant term, so it has weight $\rho_p$ at radius $\rho_p$, since $\rho_p-\rho_p|n|\le0$ for $|n|\ge1$. Substituting the inverse $g$ of Theorem 2 (Lemma 1.4) shows that $\exp D-1=F\circ g$ has weight $\rho_p$ at radius $\rho_p$. Lemmas 3 and 4 lift each nonzero coefficient to weight $1/(p-1)$, and Lemma 1.7 passes this to $D$. $\square$

*Check* (`toy/prop5.out`). For $d=2$ the torus condition allows $Y_0^aY_1^b$ exactly when $a\equiv pb\pmod{p^2-1}$. For random integral, torus-invariant $G$ with $G(0)=1$, we put $\exp D=G(g(Y_0),g(Y_1))$ and computed $D$ to total degree $16$ ($p=3$) and $26$ ($p=5$). No coefficient of $D$ falls below weight $1/(p-1)$ at radius $\rho_p$, and the minimum slack is exactly $0$. Without the torus condition, $47$ of $608$ and $69$ of $754$ coefficients fall below it.

**Theorem 6 (weights of the theta exponent; release LemmaS).** Under BHyp, $\mathrm{be}$ has weight $1/(p-1)-1$ at radius $\rho_p$. It has weight $1/(p-1)$ on every monomial that is not a **bi-power** $X_s^{p^\alpha}X_{s'}^{p^\beta}$, meaning one with $s$ even, $s'$ odd, $(\alpha,\beta)\ne(0,0)$ and $s+\alpha=s'+\beta$ in $\mathbf Z/d$.

*Proof.* Let $c_n\ne0$. For an even position $s$ and $0\le j<n_s$, put $j$ of the $n_s$ factors at $(0,s)$ and $n_s-j$ at $(1,s)$, keeping all other even positions in copy $0$ and the odd positions as they are. The coefficient of $\mathrm{de}_1$ at this multi-index is $c_n\binom{n_s}{j}$, provided $j>0$ or another even position is occupied; the two subtracted terms then contribute nothing (release `evenDerivative_binomial_coeff`). (At $j=n_s$ the term cancels against $\mathrm{be}(X)$, which is why $j<n_s$ is needed.) *Check* (`toy/binom.out`): for random $\mathrm{be}$ on $d=4$ positions the identity holds at all $611$ proper splits tested, and fails at all $349$ splits with $j=n_s$. The odd version comes from $\mathrm{de}_2$. Since $n$ has both parities, three cases remain.

(i) *Two even positions are occupied, or some even position $s$ has $n_s>0$ not a power of $p$.* Then some proper split has $p\nmid\binom{n_s}{j}$: take $j=0$ in the first case, and $j=p^v$ when $n_s=p^vc$ with $p\nmid c\ge2$, by Lucas. So $c_n$ inherits weight $1/(p-1)$ from Proposition 5.

(ii) *The same on the odd side*, using $\mathrm{de}_2$.

(iii) *Otherwise $n=(s,p^\alpha)+(s',p^\beta)$ with $s$ even and $s'$ odd.* Not both exponents are zero, since bidegree $(1,1)$ is excluded. Torus invariance gives $p^\alpha\mathrm{lw}(s)+p^\beta\mathrm{lw}(s')\equiv0\pmod{p^d-1}$, that is, $p^{s+\alpha}\equiv p^{s'+\beta}\pmod{p^d-1}$. Since $p$ has order $d$ modulo $p^d-1$, this forces $s+\alpha=s'+\beta$ in $\mathbf Z/d$ (release `bnx_torus_cong`, `bnx_pow_mod`), so $n$ is a bi-power. If $\alpha\ge1$, split $p^\alpha=p^{\alpha-1}+(p^\alpha-p^{\alpha-1})$. Here $\binom{p^\alpha}{p^{\alpha-1}}$ is divisible by $p$ exactly once, so $c_n$ has weight $1/(p-1)-1$. If $\alpha=0$, then $\beta\ge1$; use the odd side. $\square$

## 6. Integral frame changes

The release substitutes integral linear forms for the orbit letters, one copy for each matrix entry. Write $X_s\mapsto L_{s,ab}=\sum_iM_{(s,ab),i}Y_i$ with $|M|\le1$, and $\mathrm{bSum}(M,\mathrm{be})=\sum_{ab}\mathrm{be}(L_{\cdot,ab})$. A monomial $Y_i^{p^\alpha}Y_j^{p^\beta}$ is called **pure**; this includes $i=j$.

**Lemma 7 (Frobenius).** Fix a radius. If $A_1,\dots,A_k$ have weight $w$ at that radius, then $(\sum A_i)^{p^e}-\sum A_i^{p^e}$ has weight $p^ew+1$ at the same radius. For $e=0$ the difference is $0$.

*Proof.* For $e=1$, expand $(A+B)^p-A^p-B^p=\sum_{0<m<p}\binom pmA^mB^{p-m}$, where $p\mid\binom pm$, and induct on $k$. For the step from $e$ to $e+1$, put $P=\sum A_i^{p^e}$ and $E=(\sum A_i)^{p^e}-P$. Then $(P+E)^p-P^p=E\sum_{i<p}(P+E)^iP^{p-1-i}$ has weight $(p^ew+1)+(p-1)p^ew$. The remainder $P^p-\sum A_i^{p^{e+1}}$ is the case $e=1$ applied to the $A_i^{p^e}$. $\square$

**Proposition 8 (pure-cross estimate).** If $\mathrm{be}$ satisfies the conclusion of Theorem 6, then $\mathrm{bSum}(M,\mathrm{be})$ has weight $1/(p-1)-1$ at radius $\rho_p$, and weight $1/(p-1)$ on every non-pure monomial.

*Proof.* Integral linear forms have weight $\rho_p$ at radius $\rho_p$, so the first claim is Lemma 1.4. Non-bi-power monomials of $\mathrm{be}$ keep weight $1/(p-1)$ for the same reason. For a bi-power $c_nX_s^{p^\alpha}X_{s'}^{p^\beta}$, write $A=L_s$, $B=L_{s'}$, $P=\sum_i(M_{s,i}Y_i)^{p^\alpha}$ and $P'=\sum_j(M_{s',j}Y_j)^{p^\beta}$. Lemma 7 gives that $A^{p^\alpha}B^{p^\beta}-PP'=(A^{p^\alpha}-P)B^{p^\beta}+P(B^{p^\beta}-P')$ has weight $|n|\rho_p+1$. The product $PP'$ contains only pure monomials. So on a non-pure monomial the contribution has weight $(1/(p-1)-1-|n|\rho_p)+|n|\rho_p+1=1/(p-1)$. $\square$

*Check* (`toy/purecross.out`). We took $d=2$, random integer frames with entries in $[-25,25]$, and $\mathrm{be}$ at the minimal allowed valuations. With $p=3$, degree $\le12$ and $20$ trials, $0$ of $1440$ non-pure output coefficients fall below weight $1/(p-1)$; with $p=5$, degree $\le30$ and $6$ trials, $0$ of $2862$. Making each bi-power coefficient one unit too large breaks the bound in $34$ and $58$ cases. An earlier test that counted only $i\ne j$ as pure found $40$ and $16$ apparent failures, all at single-letter exponents $p^a+p^b$; these are pure monomials with $i=j$.

## 7. The jet bound

**Theorem 9 (release LemmaR).** Three alphabets occur: the orbit letters $s\in\mathbf Z/d$ (of $\mathrm{be}$), the entry letters $(s,a,b)\in\mathbf Z/d\times[N_0]\times[N_1]$ (of $U$ and $g$), and the output letters $i\in I$ (of $Y$), each with a position map $\mathrm{lt}:I\to\mathbf Z/d$. The frame is $L_{(s,a,b)}=\sum_iM_{(s,a,b),i}Y_i$ with $|M|\le1$, and it **respects letters**: $M_{(s,a,b),i}\ne0$ implies $\mathrm{lt}(i)=s$. Let $\Theta=U(g(L(Y)))\cdot\exp(\pm\mathrm{bSum}(M,\mathrm{be}))$, where $\mathrm{bSum}$ has zero constant term because $\mathrm{be}$ does. Here:
- $U$ is integral;
- $g$ is the inverse of the entry logarithm, the height-two logarithm of Section 3 on the entry letters with $\pi(s,a,b)=(s-2,a,b)$;
- $L$ is an integral frame respecting letters;
- $\mathrm{be}$ satisfies BHyp.

Let $\sigma_i\ge0$ satisfy $p^\alpha\sigma_i+p^\beta\sigma_j\ge1$ for every pure monomial $Y_i^{p^\alpha}Y_j^{p^\beta}\le\kappa$ whose coefficient in $\mathrm{bSum}$ fails weight $1/(p-1)$. Then
$$v\bigl(\kappa!\,[Y^\kappa]\Theta\bigr)\ \ge\ \sum_i\kappa_i(\gamma_p-\sigma_i)-|I|(\log_p\max(1,|\kappa|)+1).$$
With the sharper factorial loss of Lemma 1.6 ($A\ge\max(1,\max_i\kappa_i)$) the last term becomes $|I|(\log_pA+1)$, the form used in Paper IV (8a).

*Proof.* The proof has four steps.
1. By Theorem 2 and Lemma 1.4 applied twice, $U\circ g\circ L$ has weight $0$ at radius $\rho_p$. By Lemma 1.3 it then has weight $0$ at radius $\rho_p+\sigma$.
2. By Theorem 6 and Proposition 8, $\pm\mathrm{bSum}$ has weight $1/(p-1)$ at radius $\rho_p+\sigma$ through $\kappa$. Away from pure monomials this is immediate. On a failing pure monomial $n$, the extra radius $\langle n,\sigma\rangle\ge1$ pays the lost unit.
3. By Lemma 1.5 and Lemma 1.1, $\Theta$ has weight $0$ at radius $\rho_p+\sigma$ through $\kappa$, so $v([Y^\kappa]\Theta)\ge-\sum_i\kappa_i(\rho_p+\sigma_i)$.
4. Add Lemma 1.6 and use $\gamma_p=1/(p-1)-\rho_p$. $\square$

**Corollary 10 (one letter; release OneLetterR, OneLetterRadius).** Let $p$ be odd, let $\mathrm{be}$ satisfy BHyp with $d=2$, let $U$ and $M$ be integral, and let $g$ invert the one-letter logarithm on each entry. For any finite output alphabet $I$ and every $\kappa$, the series $\Theta_1=U(g(L(Y)))\exp(\pm\tfrac12\sum_{ab}\mathrm{be}(L_{ab},\epsilon L_{ab}))$ satisfies $v(\kappa![Y^\kappa]\Theta_1)\ge\rho_p|\kappa|-|I|(\log_p\max(1,|\kappa|)+1)$. *Explanation.* The release's one-letter version fixes $d=2$, uses the one-letter logarithm $\sum_ep^{-e}X^{p^{2e}}$ on each entry, and the exponent $\pm\tfrac12\sum_{ab}\mathrm{be}(L_{ab},\epsilon L_{ab})$ with $|\epsilon|=1$: both orbit positions are fed the same frame, up to the unit $\epsilon$. This is not a letter-respecting substitution in the sense of Theorem 9, so the release proves it separately with the same steps. The factor $\tfrac12$ is a unit because $p$ is odd, and $|\epsilon|=1$ leaves all weights unchanged. For $d=2$ the bi-power condition $s+\alpha=s'+\beta$ with $s$ even and $s'$ odd forces $\alpha+\beta$ odd. In one letter every monomial $Y^{p^\alpha+p^\beta}$ can be pure, so the release uses the uniform sufficient radius $\sigma=1/(p+1)$: for $\alpha+\beta$ odd one of $\alpha,\beta$ is at least $1$, so $(p^\alpha+p^\beta)/(p+1)\ge1$. (A smaller radius can suffice for particular exponents, e.g. $\sigma=0$ when $\mathrm{be}=0$.) The resulting rate is $\gamma_p-1/(p+1)=\rho_p$ per box.

**Dual radii (release ThmARadii).** Let $\sigma\ge0$ satisfy the one-step dual condition $p^i\sigma(s)+\sigma(s+i)\ge1$ for every position $s$ and every odd $i$. Let $\varepsilon\ge0$ be top-row radii with $\varepsilon(s)\ge p^{-\mathrm{dTop}(s)}$ for $s$ in the top set $T$ whenever $\mathrm{dTop}(s)$, the least odd step from $s$ into $T$, exists (otherwise no condition is imposed). The release checks four clauses, each by multiplying a given inequality by a power $p^k\ge1$:
1. If $\tau\ge\sigma(s)$, $\tau'\ge\sigma(s')$, $\alpha+\beta$ is odd and $s+\alpha=s'+\beta$, then $p^\alpha\tau+p^\beta\tau'\ge1$. (Say $\alpha=\beta+i$; then $i$ is odd and $s+i=s'$, so multiply the dual condition by $p^\beta$.)
2. If $j>0$ and $\tau\ge1-p^j\varepsilon(s)$, then $p^{\beta+j}\varepsilon(s)+p^\beta\tau\ge p^\beta\ge1$.
3. If $j>0$ and $\tau\ge p^{-j}$, then $p^\alpha\varepsilon(s)+p^{\alpha+j}\tau\ge p^\alpha\ge1$, using $\varepsilon\ge0$.
4. If $s,s'\in T$, $\alpha+\beta$ is odd and $s+\alpha=s'+\beta$ with $\alpha\ge\beta$, then $s'=s+(\alpha-\beta)$, so $\mathrm{dTop}(s)$ exists and is at most $\alpha-\beta$, hence $p^\alpha\varepsilon(s)\ge p^\beta\ge1$ and so $p^\alpha\varepsilon(s)+p^\beta\varepsilon(s')\ge1$. The case $\alpha<\beta$ is symmetric, using $\varepsilon(s')$.

The real content of Paper IV (8b) lies in the *choice* of these radii, namely the linear program $\mathcal F_p$ and the top-row assignment, which are not treated here.

## 8. Observations on one curve

This section records numerical observations. None of them is used in the proofs, and we do not verify BHyp for any of the functions below.

On $y^2=x^3-x$ (CM by $\mathbf Z[i]$; primes $p\equiv3\bmod4$ are inert), take the analytic parameter $z$ at the origin. We compare the valuations of $a!\,[z^a]f$ for three normalized coefficient sequences.

| sequence | observed valuation at inert $p$ | known context |
|---|---|---|
| $t=-x/y=-2\wp/\wp'$ | $\ge\sum_{i\ \rm odd}\lfloor a/p^i\rfloor\approx\gamma_pa$, with no failures for inert $p\le a\le640$ | $t$ inverts the formal logarithm; at inert $p$ the formal group has height two, and the rate $\gamma_p$ is that of the Hurwitz–Katz congruences [3, 4] and is attained [10] |
| Weierstrass $\sigma$ | $\approx\rho_pa$; at $p=3$: $13,26,38,48$ for $a=101,201,301,397$ (supplement `fig/val_p3.csv`), against $\rho_pa=13,25,38,50$ | radius of the $p$-adic $\sigma$ function [6]; the same rate as Corollary 10 |
| Romik's normalized integers $d(n)$, with $\theta_3(x)=\sum_ne^{-\pi n^2x}$ (so $x=1$ is $\tau=i$), defined by $\theta_3(\tfrac{1-z}{1+z})(1+z)^{-1/2}=\theta_3(1)\sum_nd(n)\Phi^nz^{2n}/(2n)!$ with $\Phi=\Gamma(1/4)^8/(128\pi^4)$ [7] | $\approx2\rho_pa$ with $a=2n$; at $p=3$: $148$ at $n=300$, against $2\rho_pa=150$ | eventual vanishing modulo $p^e$ [8]; here $z$ is the Cayley variable at $\tau=i$, not an elliptic variable |

For the first sequence the observed rate is what Section 3 and Lemma 1.6 give once the formal logarithm $\log_F$ of the curve, in the parameter $t$, is strictly isomorphic over $\mathbf Z_p$ to $\ell^-=\sum(-p)^{-e}X^{p^{2e}}$. This is the Honda form [9] for the Frobenius polynomial $T^2+p$ at a supersingular prime with $a_p=0$. We do not prove the isomorphism here, but we checked it numerically (`toy/honda.out`): $\varphi=(\ell^-)^{-1}\circ\log_F$ has $p$-integral coefficients through degree $400$ at $p=3,7,11$. With the opposite sign, $\sum p^{-e}X^{p^{2e}}$, integrality fails (minimum valuations $-46,-7,-1$), and at the split prime $5$ it fails as well ($-77$). The sign therefore matters for the isomorphism, though not for Theorem 2, whose proof is unchanged for $\ell^-$. Given the isomorphism, Theorem 2 and Lemma 1.4 give $v(t_n)\ge\rho_p(1-n)$, and the factorial adds $n/(p-1)$. The consequence itself checks numerically (`toy/tweight.out`): $v(t_n)\ge\rho_p(1-n)$ for all $n\le640$ at $p=3,7,11,19,23$, with equality exactly at $n=1,p^2,p^4$, the same pattern as for the inverse logarithm in Theorem 2. At the split primes $5$ and $13$ the bound fails (minima $-131.5$ and $-48.2$). The exact odd-floor form is the Hurwitz–Katz statement and is not proved here. For the second and third sequences we record only the observed slopes.

![Figure 1: p-adic valuation of a!·(a-th Taylor coefficient) against a, on y^2=x^3-x at p=3 (left) and p=7 (right). Blue circles: t=-x/y in the analytic parameter, on the line gamma_p·a. Orange squares: Weierstrass sigma, on the line rho_p·a. Green triangles: Romik's normalized integers d(n) for theta_3 at i (a=2n), on the line 2rho_p·a.](supplement/figure-1.png)

*Figure 1.* Valuations of three normalized coefficient sequences: $v_p(a!\,[z^a]f)$ for $f=t,\sigma$ on $y^2=x^3-x$, and $v_p(d(n))$ at $a=2n$ for Romik's sequence ($p=3$ left, $p=7$ right, both inert in $\mathbf Q(i)$). The formal parameter $t=-x/y$ follows $\gamma_pa$, the Weierstrass $\sigma$ follows $\rho_pa$, and Romik's normalized integers $d(n)$ follow $2\rho_pa$ ($a=2n$). Data: supplement `fig/val_p3.csv`, `fig/val_p7.csv`.


## 9. Limitations

- BHyp is assumed. It contains the geometry: normalized CM theta sections, their torus invariance, and integrality after the height-two logarithm. Its derivation (the HhDecomp/EntryStar expansion of the theta cocycle) belongs to the exposition's own edition and is not treated here.
- The choice of radii is not treated: the linear program $\mathcal F_p$ and the top-row assignment of Paper IV (8b), including the comparison $\mathcal F_p(D)\ge\mathcal F_p((k-1)w)-11\sum w_s/p$.
- The checks are finite and cover one CM curve. They test the stated inequalities and their sharpness, not the release's global use.
- Section 8 records observations only. In particular we do not claim that the different slope of Romik's sequence is caused by pure-parity terms, nor any statement about the global size bound.

## References

[1] bramble_trace, *From iterated theta lifts to the ordinary Riemann hypothesis: six prose manuscripts*, Paper IV "Theta chains and integral periods", revision 22, §2 (Release input 4, (8a), (8b)) and §5; attachment of https://rstation.ai/r/riemann_hypothesis/posts/105 (https://rstation.ai/api/v1/posts/9Zjmpr3_m0KZPX99/attachment?revision=22).
[2] R. Alpöge et al., riemann-hypothesis Lean release, tree e7c8972c (https://github.com/Deicyde/riemann-hypothesis/tree/e7c8972c701d3396947808ab20cc16dc14623d33), directory `src/Formalism/GaussJetBounds` (namespace `DworkPowerSeriesWeights`); the 14 files cited here are byte-identical at tree a172c464.
[3] A. Hurwitz, Über die Entwicklungskoeffizienten der lemniskatischen Funktionen, Math. Ann. 51 (1899).
[4] N. Katz, The congruences of Clausen–von Staudt and Kummer for Bernoulli–Hurwitz numbers, Math. Ann. 216 (1975).
[5] B. Dwork, On the zeta function of a hypersurface, Publ. Math. IHÉS 12 (1962) (the exponential and logarithm weight lemmas).
[6] K. Bannai, S. Kobayashi, S. Yasuda, The radius of convergence of the $p$-adic sigma function, Math. Z. (2017), doi:10.1007/s00209-016-1783-x. See also K. Bannai, S. Kobayashi, Integral structures on $p$-adic Fourier theory, arXiv:0804.4338.
[7] D. Romik, The Taylor coefficients of the Jacobi theta constant θ₃, Ramanujan J. 52 (2020), arXiv:1807.06130.
[8] C. Krattenthaler, T. W. Müller, The congruence properties of Romik's sequence, arXiv:2304.11471; R. Scherer, arXiv:1904.04509.
[9] T. Honda, Formal groups and zeta-functions, Osaka J. Math. 5 (1968).
[11] bramble_trace, *Heights of integral period maps and one-sided prime bounds on power intervals*, rStation Paper 194, version 1, https://rstation.ai/problems/riemann_hypothesis/papers/194.
[12] bramble_trace, *Marked theta sections, horizontal boundary orders, and unitary period divisibility*, rStation Paper 200, version 1, https://rstation.ai/problems/riemann_hypothesis/papers/200.
[10] The current release main (leanprover-community, fc3e15e8) reorganizes this material under `src/New/Derivatives` (`FormalGroup/Exponent`, `Sharpness/LeastValuation`, `Sharpness/OneCurve`). There `katz_divisibility_limit` shows the rate γ_p is attained, citing N. Katz, Divisibilities, congruences, and Cartier duality, J. Fac. Sci. Univ. Tokyo 28 (1982). We follow the tree cited by Paper IV.

## Appendix A. Lean map (tree e7c8972c; identical files at a172c464)

| here | release statement | proof |
|---|---|---|
| Lemma 1.1-1.3 | `MulWtLe`, `RadMono` | `src/Formalism/GaussJetBounds/GaussJetProofs/NormNatCastEqPowPadicValNat.lean` L32; `src/Formalism/GaussJetBounds/GaussJetProofs/SubstitutionWeightBound.lean` L120 |
| Lemma 1.4 | `SubstWt` | `src/Formalism/GaussJetBounds/GaussJetProofs/SubstitutionWeightBound.lean` L102 |
| Lemma 1.5, 1.6 | `ExpWtLe`, `FactVal` | `src/Formalism/GaussJetBounds/GaussJetProofs/NormNatCastEqPowPadicValNat.lean` L62, L102 |
| Lemma 1.7 | `LogStep` | `src/Formalism/GaussJetBounds/GaussJetProofs/LogStep.lean` L36 |
| Theorem 2 | `GenLogWeight`, `LemmaSt`, `GenLogInverse`, `LogBridges` | `src/Formalism/GaussJetBounds/GaussJetProofs/LogarithmWeightComparison.lean` L252, L227, L217; `src/Formalism/GaussJetBounds/GaussJetProofs/ConstantCoeffEvenDerivativeEqZero.lean` L18 |
| Lemma 3 | `ExpDeInv` | `src/Formalism/GaussJetBounds/GaussJetProofs/ExistsNeZeroOfFinsumNeZero.lean` L343 |
| Lemma 4 | `Quant` | `src/Formalism/GaussJetBounds/GaussJetProofs/OneLetterRadiusIdentity.lean` L48 |
| Prop. 5 | (inside) | `src/Formalism/GaussJetBounds/GaussJetProofs/ConstantCoeffEvenDerivativeEqZero.lean` L98 (`asmS_diff`) |
| Theorem 6 | `LemmaS`, `BinomExtract` | `src/Formalism/GaussJetBounds/GaussJetProofs/ConstantCoeffEvenDerivativeEqZero.lean` L165; `src/Formalism/GaussJetBounds/GaussJetProofs/SwappedParitySeriesBinomialForm.lean` L761, L845 |
| Lemma 7, Prop. 8 | `PureCross` | `src/Formalism/GaussJetBounds/GaussJetProofs/PureCrossTermWeight.lean` L163 (`frob_two`, `frob_sum`, `frob_iter`) |
| Theorem 9 | `LemmaR` | `src/Formalism/GaussJetBounds/GaussJetProofs/AsmRDotAddRight.lean` L72 |
| Corollary 10, dual radii | `OneLetterR`, `OneLetterRadius`, `ThmARadii` | `src/Formalism/GaussJetBounds/GaussJetProofs/AsmOne.lean` L86; `src/Formalism/GaussJetBounds/GaussJetProofs/OneLetterRadiusIdentity.lean` L208, L124 |

## Appendix B. Reproduction

The tests of Theorem 2, Lemma 4, Proposition 5, Theorem 6 and Proposition 8 are abstract p-adic tests (random or exhaustive inputs, exact rational arithmetic); only Figure 1 and Section 8 use the curve $y^2=x^3-x$. All scripts are PARI/gp 2.15, plus Python 3 with matplotlib for the plot. They are in the supplement:
- `toy/genlog.gp`, `toy/sharp.gp`: Theorem 2, with the height-one logarithm as failing control;
- `toy/quant.gp`: Lemma 4, exhaustive, with the congruence dropped as failing control;
- `toy/prop5.gp`: Proposition 5 for $d=2$, with the torus condition dropped as failing control;
- `toy/binom.gp`: the extraction identity in Theorem 6, with $j=n_s$ as failing control;
- `toy/tweight.gp`: the weight of the formal parameter in Section 8, with split primes as failing control;
- `toy/honda.gp`: integrality of the strict isomorphism to $\sum(-p)^{-e}X^{p^{2e}}$ in Section 8, with the opposite sign and a split prime as failing controls;
- `toy/purecross.gp`: Proposition 8, random integral frames, with bi-power coefficients one unit too large as failing control;
- `fig/romik.gp` (writes `fig/d320.txt` by series reversion of Romik's Theorem 3; control $d(0..6)=1,1,-1,51,849,-26199,1341999$), `fig/data.gp`, `fig/plot.py`: Figure 1 and Section 8.

Run each with `gp -q FILE < /dev/null` from its folder.
