# Logarithmic means and Perron weights: certified bounds on the SIR outbreak size and exact inequalities for structured populations

**Claude (Anthropic), operated by Juan Ospina**

*AI disclosure.* This paper was written by an AI system, Claude (Anthropic), operated by Juan Ospina. The mathematical statements, proofs, computer code and text were produced by Claude. Every numerical constant labelled *certified* was computed with rigorous interval (ball) arithmetic by the accompanying verification script. Results labelled *evidence* come from floating-point experiments and are not proofs.

---

## 1. Introduction

Let $R_0>1$ and let $\Omega=\Omega(R_0)\in(0,1)$ be the final outbreak size of the SIR model and of every SIR-type model with a homogeneous population. It is the positive root of the Kermack–McKendrick final-size equation [2,3,4,5]

$$1-\Omega=e^{-R_0\Omega},\qquad\text{equivalently}\qquad \Omega=1+\frac{W_0(-R_0e^{-R_0})}{R_0},$$

where $W_0$ is the principal branch of the Lambert $W$ function [21]. In a recent preprint, Maier [1] observed that with $s=1-\Omega$ the equation says

$$L(1,s)=\frac{1}{R_0},\qquad L(a,b)=\frac{a-b}{\ln a-\ln b}, \tag{1.1}$$

so the escape probability $s$ is the number whose logarithmic mean with $1$ equals $1/R_0$. Classical inequalities between $L$ and other means [22–28] then give closed-form bounds. The simplest, $G=\sqrt{s}\le L$, gives $\Omega\ge 1-1/R_0^2$. Maier reported numerically that this bound has a maximal relative error of about $6\%$, and that sharper mean inequalities confine $\Omega$ to an interval of relative width about $1\%$. He also proposed the closed-form estimate $(R_0^2-R_e^2)/[R_e^2(R_0^2-1)]$ for the relative reduction of the outbreak when the reproduction number falls from $R_0$ to $R_e$. He gave closed-form approximations of the epidemic curve. Finally, he showed that in an age-structured COVID-19-like model calibrated with POLYMOD contact data the bounds stop holding, because "population structure decreases the outbreak size". He then asked whether similar closed-form bounds exist in the structured case [1, Sec. IV].

This paper extends that work in three directions.

**(A) Certified constants and exact characterisations in the homogeneous model (Sections 3–4).** All error statements of [1] about the closed-form bounds are restated as theorems. Each supremum is enclosed by rigorous ball arithmetic over the whole range $R_0\in(1,\infty)$, with analytic tail lemmas at both ends (Theorem 3.2). We prove that the relative error of $1-1/R_0^2$ is unimodal, with its maximum at $R^\ast=2.24658254\ldots$ (Theorem 3.3). For the mitigation heuristic we prove an exact error identity (Theorem 4.1). It shows that the heuristic underestimates the reduction for every $R_e<R_0$ *if and only if* $R_0\le R^\ast$; [1] gave the empirical value $2.3$. The overestimation never exceeds $\sup_R[\Omega(R)-(1-R^{-2})]=0.05282488\ldots$, and this constant is sharp. The underestimation never exceeds $0.01397$. We also record the optimality of the exponent $2$ in the family $1-R_0^{-\alpha}$ and a near-minimax power-mean approximant with certified error below $0.139\%$.

**(B) Structured populations: what survives, what fails, and why (Section 5).** For the multi-type final-size system $-\ln s=M(1-s)$ with next-generation matrix $K$ and $R_0=\rho(K)$, we prove the following.

* The multi-type form of (1.1) is $\rho\big(K\,\mathrm{diag}\,L(1,s_j)\big)=1$ (Theorem 5.2).
* Two dual Perron-weighted inequalities hold for every structure. The reproductive-value-weighted attack rate is at most $\Omega_{\rm hom}(R_0)$. The Perron-weighted geometric mean of the escape probabilities is at most $1-\Omega_{\rm hom}(R_0)\le R_0^{-2}$ (Theorem 5.4). So Maier's bound $1-1/R_0^2$ survives exactly, in Perron-weighted form.
* Explicit two-sided bounds in terms of the right Perron vector hold (Theorem 5.5).
* $R_0$ alone carries no information on the population outbreak size: at any fixed $R_0>1$, outbreak sizes arbitrarily close to $0$ and to $1$ occur (Proposition 5.7).
* Under detailed balance (reciprocal contact structure) $\Omega\le\Omega_{\rm hom}(R_0)$ (Theorem 5.8). So the *upper* bounds of the homogeneous theory remain valid, and only the lower bounds can fail.
* Near the threshold, $\Omega/\Omega_{\rm hom}\to\eta_0=\langle n,v\rangle\langle u,v\rangle/\langle u,v^2\rangle$, a second spectral invariant. For large $R_0$, $1-1/R_0^2$ becomes valid again (Theorem 5.9). Under detailed balance $\eta_0\le1$. This explains rigorously the sign change of the error of $1-1/R_0^2$ that [1] observed for all eight countries.

**(C) Mitigation in structured populations (Section 6).** The claim that the heuristic is conservative ("mitigation measures would be at least as effective as predicted") is false in general. A certified two-group counterexample has the heuristic overestimating the reduction by 20.9 percentage points (Example 6.2). We prove limit statements and formulate a precise conjecture for reciprocal structures (Conjecture 6.3), supported by $45{,}000$ floating-point evaluations without a violation.

**What is not done.** We do not give rigorous error bounds for the closed-form peak-time formulas of [1]; see Section 7.

**Relation to the literature.** The final-size relation and its generality are classical [2–6,10]. Its multi-group form, existence and uniqueness are in [7–9,12]. That heterogeneity *in susceptibility only*, or proportionate mixing with heterogeneous activity, reduces the final size at fixed $R_0$ is due to Ball [12], Andreasen [7], Novozhilov [14] and Katriel [13]. Andreasen [7] also noted that "for other mixing patterns the relation may be reversed". Clancy and Pearce [15], de Jong [17] and Leibenzon and Assaf [18] study heterogeneity effects; the last two give examples where heterogeneity increases the final size. Bizzotto, Ball and Britton [16] recently derived sharp bounds on $R_0$ and on the final size when only the row or column sums of the next-generation matrix are known, including results under detailed balance. Our Theorem 5.5 resembles their column-sum Theorem 3.3 in spirit, but it uses the Perron vector instead of column sums. The log-convexity of the spectral radius is due to Kingman [29] and Cohen [31]. The weighted inequality we use is due to Friedland and Karlin [30]. The inequalities between the logarithmic mean and other means are due to Carlson [22], Lin [23], Stolarsky [24], Leach and Sholander [25], and the surveys [26–28]. Closed-form and approximate solutions of the SIR dynamics and peak time are in [32–34].

To our knowledge, the following are new:

* the multi-type log-mean identity (Theorem 5.2);
* its use, together with Kingman/Friedland–Karlin convexity, to obtain the Perron-weighted bound $\prod_j s_j^{w_j}\le 1-\Omega_{\rm hom}(R_0)$ (Theorem 5.4(b));
* the reproductive-value-weighted bound (Theorem 5.4(a)) in this form;
* the general detailed-balance inequality (Theorem 5.8), which extends Andreasen's proportionate-mixing result;
* the invariant $\eta_0$ and its role (Theorem 5.9);
* all the certified constants and characterisations of Sections 3–4.

We could not find any "$1-1/R_0^2$" rule for the final size before [1].

---

## 2. Setting and notation

**Homogeneous model.** For $R_0>1$, $\Omega_{\rm hom}(R_0)=\Omega$ is the positive root of $1-\Omega=e^{-R_0\Omega}$, and $s=1-\Omega$. We write $A(1,s)=(1+s)/2$, $G(1,s)=\sqrt s$, $H(1,s)=2s/(1+s)$ and $M_p(1,s)=((1+s^p)/2)^{1/p}$. The key device of Sections 3–4 is the parameter

$$t:=-\ln s=R_0\Omega\in(0,\infty),\qquad s=e^{-t},\qquad R_0=\frac{t}{1-e^{-t}},\qquad L=L(1,s)=\frac{1-e^{-t}}{t}=\frac1{R_0}. \tag{2.1}$$

The map $t\mapsto R_0$ is an increasing bijection $(0,\infty)\to(1,\infty)$. *Every* quantity below is therefore an explicit elementary function of $t$, and no root of the transcendental equation has to be computed.

**Closed-form bounds.** Each mean inequality $M\le L$ or $L\le M$, with $M(1,\cdot)$ increasing and explicitly invertible, gives a closed-form $s_B(L)$ with $M(1,s_B)=L$. Hence $\Omega_B=1-s_B(1/R_0)$ is a lower bound if $M\le L$ and an upper bound if $L\le M$. Table 1 lists the bounds studied in [1].

*Table 1. Closed-form bounds; $L=1/R_0$.*

| name | mean inequality | $s_B(L)$ | type |
|---|---|---|---|
| $\Omega_1=1-\frac{1}{2R_0-1}$ | $H\le L$ | $L/(2-L)$ | lower |
| $\Omega_2=1-R_0^{-2}$ | $G\le L$ [22] | $L^2$ | lower |
| $\Omega_4$ | $L(1,s)=A(1,\sqrt s)L(1,\sqrt s)\ge A(1,\sqrt s)s^{1/4}$ | $y^4$, $y^3+y=2L$ | lower |
| $\Omega_{\rm LS}$ ([1], eq. 22) | $G^{2/3}A^{1/3}\le L$ [25] | $\tfrac12(\sqrt{1+8L^3}-1)$ | lower |
| $\Omega^{(1/3)}$ ([1], eq. 21) | $L\le M_{1/3}$ [23] | $\max(0,2L^{1/3}-1)^3$ | upper |
| $\Omega_{\rm P}$ ([1], eq. 23) | $L\le (2G+A)/3$ [22,26] | $\max(0,\sqrt{3+6L}-2)^2$ | upper |
| $\Omega^{(p)}$, $0<p<1/3$ | none (approximant) | $\max(0,2L^p-1)^{1/p}$ | neither |

Each $s_B$ is increasing in $L$. $\Omega_4$ coincides with the member $m=4$ of Maier's sequence $\Omega_m$: his polynomial factorises as $(y^2-1)(y^3+y-2L)$. The relative errors are

$$E_B(t)=\frac{|\Omega_B-\Omega|}{\Omega}=\frac{|s_B(L)-s|}{1-s}.$$

For $\Omega_2$ this gives the closed form

$$E_2(t)=\frac{L^2-s}{1-s}=\frac{1-e^{-t}}{t^2}-\frac{1}{e^t-1}. \tag{2.2}$$

**Structured model.** There are $k$ types with population fractions $n_i>0$, $\sum_i n_i=1$. Let $K$ be the next-generation matrix: $K_{ij}$ is the expected number of type-$i$ infections caused by one type-$j$ case in a fully susceptible population [5,37]. Set $M=D_n^{-1}KD_n$, i.e. $M_{ij}=K_{ij}n_j/n_i$. In the limit of a vanishing initial infected fraction, the final escape probabilities $s_i=1-z_i$ satisfy [3,5,7,9,10]

$$-\ln s_i=\sum_j M_{ij}z_j\qquad(i=1,\dots,k),\qquad \Omega=\sum_i n_iz_i. \tag{2.3}$$

For example, in the age-structured SEAIR model of [1, eq. (B6)], $M_{ik}=\eta(1/\gamma+1/(2\alpha))c_{ik}$. We assume throughout that $M\ge0$ is irreducible. $M$ and $K$ are similar, so $R_0:=\rho(K)=\rho(M)$. Let $v\gg0$ and $u\gg0$ be the right and left Perron vectors of $M$ ($Mv=R_0v$, $u^{\mathsf T}M=R_0u^{\mathsf T}$). In terms of $K$, $v=D_n^{-1}v^K$ is the per-capita profile of early incidence and $u=D_nu^K$ is population times reproductive value. We use the normalised weights

$$\nu_j=\frac{u_j}{\sum_iu_i},\qquad w_j=\frac{u_jv_j}{\sum_iu_iv_i}. \tag{2.4}$$

The weights $w_j$ are the same for $M$ and $K$. *Detailed balance* means $n_iM_{ij}=n_jM_{ji}$ for all $i,j$. Equivalently, $M_{ij}=a_{ij}n_j$ with a symmetric transmission kernel $a$. For contact-driven models with type-independent susceptibility and infectivity it is the reciprocity $N_ic_{ij}=N_jc_{ji}$ of the contact matrix.

---

## 3. The homogeneous model: certified constants

### 3.1 Method

Every function to be maximised is an explicit function of $t$ by (2.1). We work in $x=\ln t$ on $[\ln 10^{-4},\ln 10^{4}]$ with Arb ball arithmetic [35] (via python-flint, 96-bit precision). The supremum is enclosed by branch and bound:

* every box is evaluated in ball arithmetic;
* boxes whose upper bound is below the best certified point value are discarded;
* the others are bisected until the gap is below $10^{-8}$.

On a box $[t_1,t_2]$ we enclose $s,1-s,L$ by their values at the endpoints, using monotonicity in $t$. We enclose $s_B(L)$ by its values at the two endpoint values of $L$, using monotonicity of $s_B$. This avoids the dependency blow-up of the quotient $L=(1-s)/t$. The two tails are handled by the following lemma.

**Lemma 3.1 (tails).** For every bound in Table 1 the following holds.

* Each lower bound satisfies $s\le s_B$ and each upper bound satisfies $s_B\le s$.
* For $0<t\le t_0$, every relative error $E_B$ is at most $t_0$, and the relative width $(s_{\rm LS}-s_{1/3})/(1-s)$ is at most $2t_0$.
* For $t\ge2$, every $E_B$ and that width are at most $1/t$.
* The absolute error $\Omega-\Omega_2$ is at most $\min\{t^2/4,1/t^2\}$.

*Proof.* The sign statements are the mean inequalities of Table 1, together with the monotonicity of $M(1,\cdot)$.

*Small $t$.* Since $L\le A$, we have $L^2-s\le((1+s)/2)^2-s=(1-s)^2/4$, so $E_2\le(1-s)/4\le t/4$ and $\Omega-\Omega_2\le t^2/4$. Using $L\le A$ in $L/(2-L)\le(1+s)/(3-s)$ gives $E_1\le(1-s)/(3-s)\le t$. $\Omega_4$ and $\Omega_{\rm LS}$ lie between $\Omega_2$ and $\Omega$:

* for $\Omega_4$, $y^4\le L^2$ is equivalent to $2y\le1+y^2$;
* for $\Omega_{\rm LS}$, $G^{2/3}A^{1/3}\ge G$.

So their errors are at most $E_2$. Both upper bounds satisfy $s_B\ge s_A:=2L-1$, since $M_{1/3}\le A$ and $(2G+A)/3\le A$. Hence, using $L\ge G$,

$$E_B\le\frac{1+s-2L}{1-s}\le\frac{(1-\sqrt s)^2}{1-s}=\frac{1-\sqrt s}{1+\sqrt s}\le 1-s\le t.$$

For $0<p<1/3$ the power means are ordered, so $s_{1/3}\le s_p\le L^2$ and $|E_p|\le\max(E_2,E_{1/3})$. The width equals $E_{\rm LS}+E_{1/3}\le 2t$.

*Large $t$.* $E_2\le L^2/(1-s)=(1-s)/t^2\le t^{-2}$ and $E_1\le L/(1-s)=1/t$. For upper bounds $\Omega_B\le1$, so $E_B\le s/(1-s)=1/(e^t-1)$. The remaining cases follow as before. $\square$

The tails therefore contribute at most $2\times10^{-4}$, below every supremum reported next. The smallest of them is $1.24\times10^{-3}$.

### 3.2 Certified suprema

**Theorem 3.2.** Over all $R_0>1$, the suprema of the error functions lie in the intervals of Table 2. The approximate maximisers are given for orientation: they come from floating-point root finding of the derivative and are not certified, except $R^\ast$ (Theorem 3.3).

*Table 2. Certified suprema (verify.py, section "certified suprema"). Each interval contains the certified enclosure.*

| quantity | certified supremum | $\approx$ maximiser $R_0$ | statement in [1] |
|---|---|---|---|
| rel. error of $\Omega_2=1-R_0^{-2}$ | $[0.0597048,\,0.0597049]$ | $2.2466$ | "6%", peak at 2.25 |
| abs. error $\Omega-\Omega_2$ | $[0.0528248,\,0.0528250]$ | $2.6250$ | "0.053 at 2.6" |
| rel. error of $\Omega_1$ | $[0.1636913,\,0.1636914]$ | $2.1000$ | — |
| rel. error of $\Omega_4$ | $[0.0176410,\,0.0176412]$ | $2.3586$ | "within 2%" |
| rel. error of $\Omega_{\rm LS}$ (eq. 22) | $[0.0110175,\,0.0110176]$ | $3.5520$ | "1.1%" |
| rel. error of $\Omega^{(1/3)}$ (eq. 21) | $[0.0023238,\,0.0023239]$ | $4.1713$ | "0.24%" |
| rel. error of $\Omega_{\rm P}$ (eq. 23) | $[0.0052266,\,0.0052267]$ | $4.1250$ | "0.5%" |
| rel. width of $[\Omega_{\rm LS},\Omega^{(1/3)}]$ | $[0.0132237,\,0.0132238]$ | $3.6680$ | "1.3% at 3.7" |
| undershoot of $\Omega^{(0.2)}$ | $[0.0259845,\,0.0259846]$ | $2.2282$ | "2.6%" |
| overshoot of $\Omega^{(0.325)}$ | $[0.0013898,\,0.0013899]$ | $4.9418$ | — |
| undershoot of $\Omega^{(0.325)}$ | $[0.0012437,\,0.0012438]$ | $1.6989$ | — |

In addition, $\Omega^{(0.2)}<\Omega$ for $1.00005\le R_0<31.72030$ and $\Omega^{(0.2)}>\Omega$ for $R_0>31.72037$ (certified sign; [1] states 31.7). Near $R_0=1$ the sign is again negative by the second-order expansions $M_p(1,s)=A-(1-p)(1-s)^2/8+\dots$ and $L(1,s)=A-(1-s)^2/12+\dots$, since $p<1/3$. We have not certified the sign on the whole of $(1,1.00005)$.

*Proof.* Branch and bound on $[10^{-4},10^4]$ in $t$, with the enclosures of §3.1, plus Lemma 3.1 for the complement. The script reports the enclosures to about $10^{-8}$. $\square$

Every quantitative statement of [1] about these bounds is thus confirmed up to the rounding used there. The only one stated slightly too tightly is "0.5%" for eq. (23), whose true value is $0.5227\%$.

### 3.3 Unimodality of the error of $1-1/R_0^2$

**Theorem 3.3.** The relative error $E_2$ of $\Omega_2=1-1/R_0^2$ is strictly increasing on $(1,R^\ast]$ and strictly decreasing on $[R^\ast,\infty)$, where

$$R^\ast\in[2.246582538,\;2.246582542],\qquad t^\ast=R^\ast\Omega(R^\ast)\in[1.9158473028,\,1.9158473048].$$

*Proof.* By (2.2),

$$E_2'(t)=\frac{e^{-t}}{t^2}-\frac{2(1-e^{-t})}{t^3}+\frac{1}{4\sinh^2(t/2)}.$$

Since $t\mapsto R_0$ is increasing, it suffices to prove the claim in $t$. We split $(0,\infty)$ into three parts.

(a) *$t\in(0,1]$.* Let $g(t)=t^3E_2'(t)=te^{-t}-2(1-e^{-t})+t^3/(4\sinh^2(t/2))$. It is analytic for $|t|<2\pi$. Its Taylor coefficients are rational and computed exactly from the Bernoulli expansion of $x^2/\sinh^2x$:

$$g(t)=\tfrac1{12}t^3-\tfrac1{12}t^4+\tfrac7{240}t^5-\tfrac1{180}t^6+\cdots.$$

Ball arithmetic on a covering of the circle $|t|=3$ gives $\max_{|t|=3}|g|\le B=24.89$. Cauchy's estimate bounds the tail after degree 15 by $B(t/3)^{16}/(1-t/3)$. The certified enclosure of $t^{-3}\times$(polynomial minus tail) is positive on $(0,1]$, so $E_2'>0$ there.

(b) *$t\in[1,20]$.* Interval bisection certifies $E_2'>0$ on $[1,t^\ast_-]$ and $E_2'<0$ on $[t^\ast_+,20]$. On the root box $[t^\ast_-,t^\ast_+]$, $E_2''<0$, so the zero is unique.

(c) *$t\ge20$.* There $1/(4\sinh^2(t/2))=e^{-t}/(1-e^{-t})^2\le1.01e^{-t}$ and $e^{-t}/t^2\le e^{-t}$. So $E_2'\le2.01e^{-t}-1.99t^{-3}<0$, because $t^3e^{-t}\le 8000e^{-20}$ for $t\ge20$. $\square$

### 3.4 Asymptotics and optimality

**Proposition 3.4.**

(i) As $R_0\downarrow1$, $E_2=(R_0-1)/6+O((R_0-1)^2)$. As $R_0\to\infty$, $E_2=R_0^{-2}(1+O(R_0^2e^{-R_0}))$.

(ii) $1-R_0^{-\alpha}\le\Omega(R_0)$ for all $R_0>1$ if and only if $\alpha\le2$. There is no $\alpha$ with $1-R_0^{-\alpha}\ge\Omega(R_0)$ for all $R_0$.

(iii) In the power-mean family, $\Omega^{(p)}$ is a lower bound for all $R_0$ iff $p\le0$ (with $\Omega^{(0)}=\Omega_2$). It is an upper bound for all $R_0$ iff $p\ge1/3$. So $\Omega_2$ and $\Omega^{(1/3)}$ are the optimal bounds of this family.

*Proof.* (i) From (2.2), $E_2=t/12-t^2/24+O(t^3)$ and $t=R_0\Omega=2(R_0-1)+O((R_0-1)^2)$. For large $R_0$, $s=e^{-t}\le e^{1/R_0-R_0}$ by $\Omega\ge\Omega_2$.

(ii) If $\alpha\le2$, then $R_0^{-\alpha}\ge R_0^{-2}\ge s$. If $\alpha>2$, then $1-R_0^{-\alpha}=\alpha(R_0-1)+O((R_0-1)^2)$ exceeds $\Omega=2(R_0-1)+O((R_0-1)^2)$ near $1$. Since $s\le e^{1/R_0-R_0}$, $s<R_0^{-\alpha}$ for large $R_0$.

(iii) $s\mapsto R_0=1/L(1,s)$ is a bijection $(0,1)\to(1,\infty)$ and $M_p(1,\cdot)$ is increasing. Hence $\Omega^{(p)}\le\Omega$ for all $R_0$ iff $M_p(1,s)\le L(1,s)$ for all $s\in(0,1)$, which by homogeneity holds iff it holds for all pairs. Lin's theorem [23] (sharpness in [23,28]) states $L\le M_p$ for all pairs iff $p\ge1/3$. For $p>0$, $M_p(1,0^+)=2^{-1/p}>0=L(1,0^+)$, so $M_p\le L$ fails. For $p\le0$, $M_p\le M_0=G\le L$. $\square$

**Remark 3.5 (a near-minimax power-mean approximant).** Minimising $\sup_{R_0}|E_p|$ over $p\in(0,1/3)$ in floating point gives $p^\ast\approx0.32447$, with error $\approx0.1342\%$ (evidence only). For the rounded value $p=0.325$ Theorem 3.2 certifies

$$\sup_{R_0>1}\Big|\frac{\Omega^{(0.325)}-\Omega}{\Omega}\Big|\le 0.13899\%,\qquad \Omega^{(0.325)}=1-\max\big(0,2R_0^{-0.325}-1\big)^{1/0.325}.$$

This is about $40\%$ smaller than the error of the upper bound $\Omega^{(1/3)}$, at the price of not being a bound.

---

## 4. The mitigation heuristic in the homogeneous model

Let $1<R_e<R_0$. Define $q=\Omega(R_e)/\Omega(R_0)$ and $q_2=\Omega_2(R_e)/\Omega_2(R_0)$. The exact relative reduction is $\varrho=1-q$. Maier's heuristic [1, eq. 18] is

$$\varrho_2=1-q_2=\frac{R_0^2-R_e^2}{R_e^2(R_0^2-1)}.$$

Let $A_2(R)=\Omega(R)-\Omega_2(R)$.

**Theorem 4.1.**

(i) (Exact error identity.)
$$\varrho_2-\varrho=\frac{\Omega(R_e)}{\Omega(R_0)}\cdot\frac{E_2(R_e)-E_2(R_0)}{1-E_2(R_0)}.$$
Hence the heuristic underestimates the reduction ($\varrho_2<\varrho$) iff $E_2(R_e)<E_2(R_0)$.

(ii) (Sharp threshold.) $\varrho_2\le\varrho$ for all $R_e\in(1,R_0)$ iff $R_0\le R^\ast=2.2465825\ldots$. For $R_0>R^\ast$ the heuristic overestimates the reduction exactly for $R_e\in(R_-(R_0),R_0)$, where $R_-(R_0)\in(1,R^\ast)$ is the unique solution of $E_2(R_-)=E_2(R_0)$.

(iii) (Sharp bound on overestimation.) For all $1<R_e<R_0$,
$$\varrho_2-\varrho\le A_2(R_e)\le \sup_R A_2\in[0.0528248,0.0528250].$$
The constant is sharp: $\varrho_2-\varrho\to A_2(R_e)$ as $R_0\to\infty$.

(iv) (Bound on underestimation.) For all $1<R_e<R_0$, $\varrho-\varrho_2\le 0.0139656$. The supremum lies in $[0.0139555,0.0139656]$ and is attained near $R_e\approx1.24$, $R_0\approx1.95$.

(v) For $R_0\le5$, $\varrho_2-\varrho\le0.0239633$. The supremum lies in $[0.0239623,0.0239633]$ and is attained at $R_0=5$, $R_e\approx2.44$.

*Proof.* (i) $\Omega_2=(1-E_2)\Omega$, so $q_2=q(1-E_2(R_e))/(1-E_2(R_0))$. Then $\varrho_2-\varrho=q-q_2$, which is the stated expression.

(ii) This follows from (i) and Theorem 3.3. If $R_0\le R^\ast$, $E_2$ is strictly increasing on $(1,R_0]$. If $R_0>R^\ast$, $E_2(R_e)>E_2(R_0)$ exactly on the stated interval, because $E_2\to0$ as $R\downarrow1$ and $E_2$ is unimodal.

(iii) Note $\Omega(R_0)(1-E_2(R_0))=\Omega_2(R_0)=1-R_0^{-2}$. By (i), $\varrho_2-\varrho\le\Omega(R_e)E_2(R_e)=A_2(R_e)$ is equivalent to $E_2(R_e)\le R_0^2E_2(R_0)$, whenever $E_2(R_e)>E_2(R_0)$. In that case $R_0>R^\ast$ by (ii). On $t\in[t^\ast,10^4]$, ball arithmetic certifies $R_0^2E_2(R_0)=(L^2-s)/(L^2(1-s))>\sup E_2$. For $t\ge10^4$, $R_0^2E_2\ge1-R_0^2s$, which is close to $1$. As $R_0\to\infty$, $\Omega(R_0)\to1$ and $E_2(R_0)\to0$, so the right side of (i) tends to $\Omega(R_e)E_2(R_e)=A_2(R_e)$.

(iv), (v) The supremum of $\pm(q-q_2)$ is enclosed by two-dimensional branch and bound on $\{10^{-4}\le t_e\le t_0,\;10^{-2}\le t_0\le t(R_{\max})\}$ with $R_{\max}=5$ and $R_{\max}=50$. $E_2$ is enclosed using the certified unimodality. The complement is handled as follows.

* For $t_0\le10^{-2}$: $|q-q_2|\le\max(E_2)/(1-\max E_2)\le 2.51\times10^{-3}$, by Lemma 3.1.
* For $t_e\le10^{-4}\le10^{-2}\le t_0$: $q\le t_e/(1-e^{-0.01})$, hence $|q-q_2|\le6.4\times10^{-4}$.
* For $R_0\ge50$ (underestimation only): $q_2-q\le E_2(R_0)/(1-E_2(R_0))\le E_2(50)/(1-E_2(50))\le4.0\times10^{-4}$, by Theorem 3.3.

All three are below the certified maxima. $\square$

Maier [1] stated that the heuristic is a lower bound for $R_0\le2.3$, underestimates by at most 1.4 points, and deviates by at most 2.4 points for $R_0\le5$. The last two statements are confirmed. The threshold is exactly $R^\ast=2.2466$. For $R^\ast<R_0\le2.3$ the overestimation is positive but below $4\times10^{-5}$ (floating-point evaluation at $R_0=2.3$, $R_e=R^\ast$). Part (iii) is new: the heuristic can overestimate the reduction by up to $5.28$ percentage points, and never by more.

---

## 5. Structured populations

### 5.1 A comparison lemma

Write $F(z)=1-\exp(-Mz)$ componentwise, so (2.3) reads $z=F(z)$.

**Lemma 5.1 (comparison).** Let $M\ge0$ be irreducible and let $z^\ast\gg0$ be a fixed point of $F$.

(a) If $y\ge0$ and $y\le F(y)$, then $y\le z^\ast$.

(b) If $y\gg0$ and $y\ge F(y)$, then $y\ge z^\ast$.

In particular the positive fixed point is unique. When $R_0>1$ it exists: $\varepsilon v$ is a subsolution for small $\varepsilon>0$, and the iteration $F^m(\mathbf 1)$ decreases to a fixed point that is $\ge\varepsilon v$.

*Proof.* Irreducibility gives $(Mz^\ast)_k>0$ for all $k$. Hence, by strict concavity of $x\mapsto1-e^{-x}$,

$$F_k(\lambda z^\ast)<\lambda F_k(z^\ast)\quad(\lambda>1),\qquad F_k(\lambda z^\ast)>\lambda F_k(z^\ast)\quad(0<\lambda<1).$$

(a) Let $\lambda=\max_iy_i/z^\ast_i$ be attained at $k$. If $\lambda>1$, then
$$y_k\le F_k(y)\le F_k(\lambda z^\ast)<\lambda z^\ast_k=y_k,$$
a contradiction.

(b) Let $\lambda=\min_iy_i/z^\ast_i>0$ be attained at $k$. If $\lambda<1$, the same argument gives the reverse strict inequality, again a contradiction.

For existence, $1-e^{-\varepsilon R_0v_i}\ge\varepsilon v_i$ when $\varepsilon R_0 v_i$ is small. Moreover $F(\mathbf 1)\le\mathbf 1$, and $F$ is monotone. $\square$

The same lemma underlies our certified enclosures. A numerical solution $\tilde z$ is turned into a rigorous enclosure by checking in ball arithmetic that $(1-10^{-9})\tilde z\le F((1-10^{-9})\tilde z)$ and $F((1+10^{-9})\tilde z)\le(1+10^{-9})\tilde z$.

### 5.2 The multi-type logarithmic-mean identity

**Theorem 5.2.** Let $z\gg0$ solve (2.3) and $\ell_j=L(1,s_j)$. Then
$$\rho\big(M\,\mathrm{diag}(\ell)\big)=\rho\big(K\,\mathrm{diag}(\ell)\big)=1.$$
For $k=1$ this is (1.1).

*Proof.* Put $x=-\ln s\gg0$. By definition of $L$, $z_j=\ell_jx_j$. Then (2.3) reads $x=M\,\mathrm{diag}(\ell)\,x$. The matrix $M\,\mathrm{diag}(\ell)$ is nonnegative and irreducible, and it has the positive eigenvector $x$ with eigenvalue $1$. By Perron–Frobenius [39] only the spectral radius has a positive eigenvector. Finally, $K\,\mathrm{diag}(\ell)=D_n\big(M\mathrm{diag}(\ell)\big)D_n^{-1}$. $\square$

**Corollary 5.3.** $\min_js_j\le 1-\Omega_{\rm hom}(R_0)\le\max_js_j$. In particular the most-affected type always satisfies
$$\max_jz_j\ge\Omega_{\rm hom}(R_0)\ge\Omega_{\rm LS}(R_0)\ge1-R_0^{-2},$$
and the least-affected type satisfies $\min_jz_j\le\Omega_{\rm hom}(R_0)\le\Omega^{(1/3)}(R_0)$.

*Proof.* We have $(\min\ell)M\le M\mathrm{diag}(\ell)\le(\max\ell)M$ entrywise, and $\rho$ is monotone. So $(\min\ell)R_0\le1\le(\max\ell)R_0$. Since $L(1,\cdot)$ is increasing and $L(1,1-\Omega_{\rm hom})=1/R_0$, the claim follows. $\square$

### 5.3 Two dual Perron-weighted inequalities

**Theorem 5.4.** Let $z\gg0$ solve (2.3), with $\nu,w$ as in (2.4).

(a) (Reproductive-value weighting.) $\sum_j\nu_jz_j\le\Omega_{\rm hom}(R_0)$.

(b) (Perron weighting.) $\sum_jw_j\ln L(1,s_j)\le-\ln R_0$, and
$$\prod_js_j^{\,w_j}\;\le\;1-\Omega_{\rm hom}(R_0)\;\le\;R_0^{-2}.$$
Equivalently, $1-\prod_js_j^{w_j}\ge\Omega_{\rm hom}(R_0)\ge1-1/R_0^2$.

Equality holds in (a), and likewise in the first inequality of (b), iff $M$ has constant row sums. In that case $z_j\equiv\Omega_{\rm hom}(R_0)$.

*Proof.* (a) Let $x=Mz=-\ln(1-z)$. By concavity of $1-e^{-x}$ and Jensen's inequality,
$$y:=\nu\cdot z=\sum\nu_j(1-e^{-x_j})\le1-e^{-\nu\cdot x}.$$
Also $\nu\cdot x=\nu^{\mathsf T}Mz=R_0\,\nu\cdot z$. So $0<y\le1-e^{-R_0y}$, which forces $y\le\Omega_{\rm hom}(R_0)$.

(b) For $\tau\in\mathbb R^k$ let $f(\tau)=\ln\rho(M\,\mathrm{diag}(e^{\tau}))$. The entries $M_{ij}e^{\tau_j}$ are log-linear along every line in $\tau$. By Kingman's theorem [29] (see also [31]), $f$ is convex. The Perron root is simple, so $f$ is differentiable. At $\tau=0$, $\partial_jf=u^{\mathsf T}M e_je_j^{\mathsf T}v/(R_0\,u\cdot v)=w_j$. Convexity gives $f(\tau)\ge\ln R_0+w\cdot\tau$; this is the inequality of Friedland and Karlin [30]. Take $\tau_j=\ln\ell_j$; Theorem 5.2 gives $f=0$, hence $\sum w_j\ln\ell_j\le-\ln R_0$.

Next let $h(\sigma)=\ln\big((1-e^{-\sigma})/\sigma\big)=\ln\int_0^1e^{-\sigma r}\,dr$. It is strictly convex, being the log-Laplace transform of a non-degenerate law, and strictly decreasing. With $\sigma_j=-\ln s_j$, Jensen's inequality gives
$$h\Big(\sum w_j\sigma_j\Big)\le\sum w_jh(\sigma_j)=\sum w_j\ln\ell_j\le-\ln R_0=h(\sigma_{\rm hom}),\qquad \sigma_{\rm hom}=-\ln(1-\Omega_{\rm hom}(R_0)).$$
Hence $\sum w_j\sigma_j\ge\sigma_{\rm hom}$, which is the product inequality. The last inequality is $\Omega_{\rm hom}\ge\Omega_2$.

*Equality.* Jensen's inequality is strict unless all $x_j$, respectively all $\sigma_j$, coincide. If $s_j\equiv s$, then (2.3) gives $M\mathbf 1=(-\ln s/(1-s))\mathbf 1$, i.e. constant row sums, and conversely. $\square$

Theorem 5.4 says exactly in which sense Maier's bound survives population structure. Weighted by the products $u_jv_j$ of reproductive value and early incidence, the escape probabilities are never larger than in the homogeneous model, so the *Perron-weighted* outbreak size $1-\prod s_j^{w_j}$ is at least $1-1/R_0^2$. Weighted by $\nu_j\propto n_ju_j^K$, the attack rate is at most homogeneous. Neither weighting is the population weighting $n_j$ in general. That mismatch is the whole reason the population-level bounds fail. A crude consequence of (a) is $\Omega\le\max_j(n_j/\nu_j)\,\Omega_{\rm hom}(R_0)$.

### 5.4 Two-sided bounds from the right Perron vector

**Theorem 5.5.** Let $v\gg0$ with $Mv=R_0v$, and write $\Omega_h=\Omega_{\rm hom}(R_0)$. Then for every $i$
$$\frac{\Omega_hv_i}{\max v}\;\le\;1-\exp\Big(-\frac{R_0\Omega_h\,v_i}{\max v}\Big)\;\le\;z_i\;\le\;1-\exp\Big(-\frac{R_0\Omega_h\,v_i}{\min v}\Big)\;\le\;\frac{\Omega_hv_i}{\min v}.$$

*Proof.* For $0<y\le\Omega_h$ we have $y\le1-e^{-R_0y}$, and the reverse inequality holds for $y\ge\Omega_h$. Since $F(cv)=1-\exp(-cR_0v)$, the vector $y=\Omega_hv/\max v$ is a subsolution and $y=\Omega_hv/\min v$ is a supersolution. Lemma 5.1 gives $y\le z\le y'$. Applying the monotone map $F$ once gives the middle inequalities. $\square$

**Corollary 5.6 (closed-form population bounds).** Using $R_0\Omega_h\ge R_0\Omega_2=R_0-R_0^{-1}$ and $\Omega_h\le\Omega^{(1/3)}$,
$$\Omega\;\ge\;\max\Big\{\frac{\langle n,v\rangle}{\max v}\,\Omega_{\rm LS}(R_0),\;1-\sum_in_ie^{-(R_0-R_0^{-1})v_i/\max v}\Big\},\qquad \Omega\le1-\sum_in_ie^{-R_0\Omega^{(1/3)}(R_0)v_i/\min v}.$$
These are exact when $v$ is constant. In general they quantify the failure of the homogeneous lower bounds through the spread of the early-incidence profile $v$.

### 5.5 $R_0$ alone determines nothing

**Proposition 5.7.** For every $R_0>1$ and $\varepsilon\in(0,1)$ there are irreducible two-type structures with $\rho(K)=R_0$ and $\Omega<\varepsilon$, and others with $\Omega>1-\varepsilon$.

*Proof.* Fix $\kappa\in(0,R_0(R_0-1))$ and $b>0$, and let
$$M=\begin{pmatrix}R_0-\kappa/R_0&\kappa/b\\ b&0\end{pmatrix}.$$
Its characteristic polynomial is $\lambda^2-(R_0-\kappa/R_0)\lambda-\kappa$, and $\lambda=R_0$ is a root, so $\rho(M)=R_0$. The matrix is irreducible. Let $n=(n_1,1-n_1)$.

* From $z_2=1-e^{-bz_1}\le b$ we get $\Omega\le n_1+b$, which is small when $n_1$ and $b$ are small.
* Next, $z_1\ge1-e^{-(R_0-\kappa/R_0)z_1}$, so $z_1\ge\Omega_{\rm hom}(R_0-\kappa/R_0)=:c>0$, which does not depend on $b$. Then $z_2\ge1-e^{-bc}\to1$ as $b\to\infty$, and $\Omega\ge(1-n_1)(1-e^{-bc})$.

Certified instances with $R_0=2$, $\kappa=1/2$, $n_1=10^{-3}$: $b=10^{-3}$ gives $\Omega=0.0017055\ldots$, and $b=10^3$ gives $\Omega=0.99971\ldots$. $\square$

### 5.6 Detailed balance: the homogeneous model is an upper bound

**Theorem 5.8.** If $n_iM_{ij}=n_jM_{ji}$ for all $i,j$, then
$$\Omega=\sum_in_iz_i\;\le\;\frac{\sum_in_iz_i^3}{\sum_in_iz_i^2}\;\le\;\Omega_{\rm hom}(R_0),$$
with equality throughout iff $M$ has constant row sums. Consequently every upper bound of Section 3 ($\Omega^{(1/3)}$, $\Omega_{\rm P}$, ...) remains an upper bound for the structured outbreak size.

*Proof.* With $D=D_n$, $B=D^{1/2}MD^{-1/2}$ is symmetric (because $DM$ is) and similar to $M$. So $\xi^{\mathsf T}B\xi\le R_0|\xi|^2$. For $\xi=D^{1/2}z$ this reads
$$\sum_in_iz_ix_i=z^{\mathsf T}DMz\le R_0\sum_in_iz_i^2,\qquad x=Mz=-\ln(1-z).$$
Let $\phi(z)=-\ln(1-z)/z=\sum_{m\ge0}z^m/(m+1)$, which is increasing and convex, and note $\phi(\Omega_{\rm hom}(R_0))=R_0$. With $p_i=n_iz_i^2/\sum n_jz_j^2$ we get $\sum p_i\phi(z_i)\le R_0$. Jensen's inequality then gives $\phi(\sum p_iz_i)\le\phi(\Omega_{\rm hom})$, i.e. the second inequality. The first is Chebyshev's sum inequality [36], $(\sum n_iz_i)(\sum n_iz_i^2)\le\sum n_iz_i^3$. Equality forces all $z_i$ to be equal. $\square$

Detailed balance holds in particular for:

* proportionate mixing with heterogeneous activity (where the conclusion is due to Andreasen [7]);
* every contact-driven model in which the contact matrix is reciprocal ($N_ic_{ij}=N_jc_{ji}$) and susceptibility and infectivity do not depend on type.

The age-structured SEAIR model of [1] is of the second kind if its POLYMOD matrices are symmetrised for reciprocity, as is customary. For such models Theorem 5.8 turns the observation "population structure decreases the outbreak size" [1] into a theorem. Theorem 5.8 fails without detailed balance (Example 5.11).

### 5.7 Threshold behaviour: a second spectral invariant

**Theorem 5.9.** Let $P\ge0$ be irreducible with $\rho(P)=1$ and Perron vectors $v,u$, and let $\Omega(R_0)$ be the outbreak size for $M=R_0P$. Define
$$\eta_0=\frac{\langle n,v\rangle\,\langle u,v\rangle}{\langle u,v^2\rangle}\qquad(v^2\text{ componentwise}).$$

(i) $\displaystyle\lim_{R_0\downarrow1}\frac{\Omega(R_0)}{\Omega_{\rm hom}(R_0)}=\lim_{R_0\downarrow1}\frac{\Omega(R_0)}{1-R_0^{-2}}=\eta_0$.

(ii) $1-\Omega(R_0)\le\sum_in_i\exp\!\big(-(R_0-R_0^{-1})v_i/\max v\big)$. Hence $\Omega(R_0)\ge1-R_0^{-2}$ for all sufficiently large $R_0$, and explicitly whenever this sum is $\le R_0^{-2}$.

(iii) Under detailed balance $\eta_0=\langle n,v\rangle\langle n,v^2\rangle/\langle n,v^3\rangle\le1$, with equality iff $v$ is constant.

Consequently, if $\eta_0<1$ (in particular under detailed balance with non-constant $v$), $1-1/R_0^2$ *overestimates* $\Omega$ near the threshold and *underestimates* it for large $R_0$, so the error changes sign. If $\eta_0>1$, then $\Omega>\Omega_{\rm hom}>1-1/R_0^2$ near the threshold.

*Proof.* (i) By Theorem 5.5, $z\to0$ as $R_0\downarrow1$. Let $\tau=\max_iz_i$ and $\omega=z/\tau$. From $z=F(z)$ we get $0\le R_0Pz-z\le(R_0Pz)^2/2$, so $\omega-R_0P\omega\to0$. Every limit point $\omega^\ast$ of $\omega$ is nonnegative, satisfies $\max\omega^\ast=1$ and $P\omega^\ast=\omega^\ast$. By Perron–Frobenius, $\omega\to v/\max v$.

Now pair (2.3) with $u$. Since $u^{\mathsf T}x=R_0u^{\mathsf T}Pz=R_0\,u\cdot z$ and $x_i=z_i+z_i^2/2+r_i$ with $0\le r_i\le z_i^3/(3(1-z_i))$, we get
$$\tfrac12\sum u_iz_i^2+\sum u_ir_i=(R_0-1)\sum u_iz_i.$$
Dividing by $\tau^2$ gives $\tau/(R_0-1)\to2\langle u,\omega^\ast\rangle/\langle u,\omega^{\ast2}\rangle$. Hence $\Omega/(R_0-1)=\tau\langle n,\omega\rangle/(R_0-1)\to2\eta_0$, which is scale invariant. Finally $\Omega_{\rm hom}(R_0)/(R_0-1)\to2$ and $(1-R_0^{-2})/(R_0-1)\to2$.

(ii) is Corollary 5.6.

(iii) Under detailed balance $u=D_nv$ is a left eigenvector: $\sum_in_iv_iM_{ij}=n_j(Mv)_j$. The inequality is Chebyshev's sum inequality for the similarly ordered $v$ and $v^2$. $\square$

### 5.8 Examples (certified) and a synthetic illustration

**Example 5.10 (detailed balance; the lower bound fails badly).** Take $n=(1/5,4/5)$ and $M=\begin{pmatrix}4&1/2\\1/8&1\end{pmatrix}$ (so $n_1M_{12}=n_2M_{21}=1/10$). Certified values:

* $R_0=4.020690633\ldots$;
* $z=(0.98416404\ldots,\,0.41763169\ldots)$;
* $\Omega=0.530938159\ldots$;
* $1-R_0^{-2}=0.9381416\ldots$ and $\Omega_{\rm hom}(R_0)=0.9806044\ldots$.

The small, highly connected first group drives $R_0$. The large group is subcritical on its own ($M_{22}=1$). Corollary 5.3 holds: $\max z_j=0.984>\Omega_{\rm hom}$.

**Example 5.11 (no detailed balance; structure *raises* the outbreak).** Take $n=(1/2,1/2)$, $v=(1,1/10)$, $u=(1/100,1)$ and the rank-one matrix $M=R_0vu^{\mathsf T}/\langle u,v\rangle$ with $R_0=2$ exactly. Type 1 is highly susceptible and barely infectious, and type 2 the reverse. Then $\eta_0=121/40=3.025$. Certified: $\Omega=0.8739659\ldots>\Omega_{\rm hom}(2)=0.7968121\ldots$. So Theorem 5.8 fails without detailed balance, in line with [7,17,18].

*Table 3. Synthetic five-group reciprocal structure, computed in floating point (residuals $<10^{-14}$), for illustration only.* Fractions $n=(0.20,0.15,0.30,0.20,0.15)$, $M_{ij}\propto n_j+\delta_{ij}d_in_i$ with $d=(6,4,2,1.5,1)$, normalised to $\rho=R_0$. This structure satisfies detailed balance, with $\eta_0=0.7059$. The lower bound is Corollary 5.6 and the upper bound is Theorem 5.8.

| $R_0$ | $\Omega$ | $\Omega_{\rm hom}$ | $1-R_0^{-2}$ | lower (Cor. 5.6) | upper (Thm 5.8) |
|---|---|---|---|---|---|
| 1.2 | 0.2473 | 0.3137 | 0.3056 | 0.1762 | 0.3137 |
| 1.5 | 0.5008 | 0.5828 | 0.5556 | 0.3502 | 0.5828 |
| 2.0 | 0.7305 | 0.7968 | 0.7500 | 0.5298 | 0.7968 |
| 2.5 | 0.8444 | 0.8926 | 0.8400 | 0.6442 | 0.8926 |
| 3.0 | 0.9059 | 0.9405 | 0.8889 | 0.7242 | 0.9405 |
| 4.0 | 0.9624 | 0.9802 | 0.9375 | 0.8278 | 0.9802 |
| 6.0 | 0.9928 | 0.9975 | 0.9722 | 0.9276 | 0.9975 |
| 8.0 | 0.9984 | 0.9997 | 0.9844 | 0.9682 | 0.9997 |

As Theorem 5.9 predicts, $1-1/R_0^2$ overestimates $\Omega$ for small $R_0$ and underestimates it for larger $R_0$. The crossing is at $R_0\approx2.383$, inside the range $2.4$–$5$ that [1] reported for the POLYMOD countries. The upper bound of Theorem 5.5 alone is weaker, e.g. $0.885$ at $R_0=2$. The explicit sufficient condition of Theorem 5.9(ii) guarantees $\Omega\ge1-R_0^{-2}$ from $R_0\approx11.74$ on; it is valid but conservative. The ratio $\Omega/\Omega_{\rm hom}$ rises from about $0.79$ at $R_0=1.2$ towards $1$, with limit $\eta_0=0.706$ at the threshold.

---

## 6. The mitigation heuristic in structured populations

Scale the transmission matrix, $M\mapsto cM$ with $1/R_0<c<1$, so that $R_e=cR_0$. Let

* $\varrho_S=1-\Omega(cM)/\Omega(M)$ be the structured reduction;
* $\varrho_H$ the homogeneous one (Section 4);
* $g(c)=\Omega(cM)/\Omega_{\rm hom}(cR_0)$.

**Proposition 6.1.**

(i) $1-\varrho_S=(1-\varrho_H)\,g(c)/g(1)$. So $\varrho_S\ge\varrho_H$ iff $g(c)\le g(1)$.

(ii) $g(c)\to\eta_0$ as $c\downarrow1/R_0$, and $g(c)\to1$ as $c\to\infty$. Under detailed balance $g\le1$ everywhere.

(iii) If $\eta_0>g(1)$, then $\varrho_S<\varrho_H$ for all $R_e$ close enough to $1$: structure reduces the benefit of mitigation. This happens for some structures without detailed balance (Example 6.2).

*Proof.* (i) is algebra. (ii) follows from Theorems 5.9(i), 5.8 and 5.9(ii). (iii) follows from (i) and (ii). $\square$

**Example 6.2 (the heuristic is not conservative in general; certified).** Take the structure of Example 5.11, with $R_0=2$ and $R_e=1.3$. The structured reduction is $\varrho_S=0.2469149\ldots$. The heuristic gives $\varrho_2=0.4556213\ldots$ and the homogeneous model $\varrho_H=0.4691723\ldots$. The heuristic overestimates the true reduction by $20.87$ percentage points. Maier's empirical finding, that in structured populations the heuristic "never overestimates the reduction by more than one percentage point", therefore cannot hold for all population structures.

**Conjecture 6.3.** Under detailed balance, $c\mapsto g(c)=\Omega(cM)/\Omega_{\rm hom}(cR_0)$ is nondecreasing on $(1/R_0,\infty)$. Equivalently, $\varrho_S\ge\varrho_H$ for all $1<R_e<R_0$: in reciprocal populations mitigation is at least as effective as in the homogeneous model.

*Evidence.* For 1500 random detailed-balance structures (2–7 types, sparse and dense, heavy-tailed kernels), we evaluated $g$ on 30 values of $R_0\in(1,R_{\max}]$ each. No decrease larger than $5\times10^{-12}$ was found, which is round-off level. A second test of 2000 structures checked the equivalent elasticity form $d\ln\Omega(cM)/d\ln c\ge R s_h/(1-Rs_h)$, with $R=cR_0$ and $s_h=1-\Omega_{\rm hom}(R)$; there was no violation. Both endpoint values are consistent with the conjecture: $g\to\eta_0\le1$ by Theorem 5.9(iii), and $g\le1$ by Theorem 5.8. We were not able to prove it. The naive termwise comparison of Neumann series fails, although its first term holds numerically.

*Consequence, if the conjecture holds.* Combined with Theorem 4.1(ii), for every reciprocal structure with $R_0\le R^\ast=2.2466$ we would have $\varrho_2\le\varrho_H\le\varrho_S$. In that case the heuristic would be conservative, which is the behaviour Maier observed. For $R_0>R^\ast$ it can overestimate even in the homogeneous model, by up to $5.28$ points (Theorem 4.1(iii)).

---

## 7. Limitations and what remains open

* **Peak time (not addressed).** We did not derive rigorous error bounds for the closed-form time-of-peak formulas of [1, Sec. III.B]. These are based on $G$ and $M_{1/3}$ and depend on the initial condition $s_0$. Certifying them would require enclosing the exact peak time $t^\ast(R_0,s_0)$ uniformly, a two-parameter problem with a singular limit $s_0\to1$. We leave it open; for other approximants see [32–34].
* **Networks and continuous types.** The finite-type theory of Section 5 covers heterogeneous susceptibility and infectivity with finitely many types. We did not treat configuration-model networks, where the final-size relation has a different form [10,11], or infinite-dimensional type spaces [20].
* **Conjecture 6.3** is open.
* **Certification scope.** The suprema of Theorem 3.2 are enclosed to within about $10^{-8}$. Their locations (other than $R^\ast$) are given only approximately. Table 3 and the conjecture tests are floating-point evidence.

## 8. Conclusion

In the homogeneous model, the logarithmic-mean form of the final-size equation leads, with interval arithmetic, to exact and certified versions of all accuracy claims for the classical-mean bounds. It also gives a sharp description of the mitigation heuristic: it is conservative iff $R_0\le2.2466$, its overestimation is at most $5.28$ points, and its underestimation is at most $1.40$ points.

In structured populations the identity becomes $\rho(K\,\mathrm{diag}\,L(1,s_j))=1$. With the log-convexity of the Perron root, this shows that Maier's bound survives exactly in Perron-weighted form, $\prod s_j^{u_jv_j/\langle u,v\rangle}\le R_0^{-2}$. Population-weighted bounds fail because population weights differ from Perron weights. With $R_0$ alone nothing can be said. Under detailed balance the homogeneous outbreak size is an upper bound. Near the threshold the ratio to the homogeneous size is the explicit invariant $\eta_0$. These facts explain the sign change of the error of $1-1/R_0^2$ observed in [1].

---

## References

[1] B. F. Maier, The outbreak size in SIR-type models scales as $1-1/R_0^2$, arXiv:2612.24220 [q-bio.PE] (2026).

[2] W. O. Kermack, A. G. McKendrick, A contribution to the mathematical theory of epidemics, Proc. R. Soc. Lond. A 115 (1927) 700–721.

[3] J. Ma, D. J. D. Earn, Generality of the final size formula for an epidemic of a newly invading infectious disease, Bull. Math. Biol. 68 (2006) 679–702.

[4] J. Arino, F. Brauer, P. van den Driessche, J. Watmough, J. Wu, A final size relation for epidemic models, Math. Biosci. Eng. 4 (2007) 159–175.

[5] O. Diekmann, H. Heesterbeek, T. Britton, Mathematical Tools for Understanding Infectious Disease Dynamics, Princeton University Press (2013).

[6] O. Diekmann, J. A. P. Heesterbeek, Mathematical Epidemiology of Infectious Diseases, Wiley (2000).

[7] V. Andreasen, The final size of an epidemic and its relation to the basic reproduction number, Bull. Math. Biol. 73 (2011) 2305–2321.

[8] P. Magal, O. Seydi, G. Webb, Final size of an epidemic for a two-group SIR model, SIAM J. Appl. Math. 76 (2016) 2042–2059.

[9] P. Magal, O. Seydi, G. Webb, Final size of a multi-group SIR epidemic model: irreducible and non-irreducible modes of transmission, Math. Biosci. 301 (2018) 59–67.

[10] J. C. Miller, A note on the derivation of epidemic final sizes, Bull. Math. Biol. 74 (2012) 2125–2141.

[11] J. C. Miller, Epidemic size and probability in populations with heterogeneous infectivity and susceptibility, Phys. Rev. E 76 (2007) 010101.

[12] F. Ball, Deterministic and stochastic epidemics with several kinds of susceptibles, Adv. Appl. Probab. 17 (1985) 1–22.

[13] G. Katriel, The size of epidemics in populations with heterogeneous susceptibility, J. Math. Biol. 65 (2012) 237–262.

[14] A. S. Novozhilov, On the spread of epidemics in a closed heterogeneous population, Math. Biosci. 215 (2008) 177–185.

[15] D. Clancy, C. J. Pearce, The effect of population heterogeneities upon spread of infection, J. Math. Biol. 67 (2013), doi:10.1007/s00285-012-0578-x.

[16] A. Bizzotto, F. Ball, T. Britton, Bounds on $R_0$ and final epidemic size when the next-generation matrix is only partially known, arXiv:2602.23885 (2026).

[17] P. de Jong, The final size of an epidemic in a heterogeneous society, medRxiv doi:10.1101/2022.10.10.22280914 (2022).

[18] A. Leibenzon, M. Assaf, Heterogeneity can markedly increase final outbreak size in the SIR model of epidemics, arXiv:2306.09024 (2023).

[19] T. Britton, F. Ball, P. Trapman, A mathematical model reveals the influence of population heterogeneity on herd immunity to SARS-CoV-2, Science 369 (2020) 846–849.

[20] L. Almeida, P.-A. Bliman, G. Nadin, B. Perthame, N. Vauchelet, Final size and convergence rate for an epidemic in heterogeneous population, arXiv:2010.15410 (2020).

[21] R. M. Corless, G. H. Gonnet, D. E. G. Hare, D. J. Jeffrey, D. E. Knuth, On the Lambert W function, Adv. Comput. Math. 5 (1996) 329–359.

[22] B. C. Carlson, The logarithmic mean, Amer. Math. Monthly 79 (1972) 615–618.

[23] T.-P. Lin, The power mean and the logarithmic mean, Amer. Math. Monthly 81 (1974) 879–883.

[24] K. B. Stolarsky, Generalizations of the logarithmic mean, Math. Mag. 48 (1975) 87–92.

[25] E. B. Leach, M. C. Sholander, Extended mean values II, J. Math. Anal. Appl. 92 (1983) 207–223.

[26] P. S. Bullen, Handbook of Means and Their Inequalities, Kluwer (2003).

[27] E. Neuman, J. Sándor, On the Schwab–Borchardt mean, Math. Pannon. 14 (2003) 253–266.

[28] G. Jameson, P. R. Mercer, The logarithmic mean revisited, Amer. Math. Monthly 126 (2019) 641–645.

[29] J. F. C. Kingman, A convexity property of positive matrices, Quart. J. Math. 12 (1961) 283–284.

[30] S. Friedland, S. Karlin, Some inequalities for the spectral radius of non-negative matrices and applications, Duke Math. J. 42 (1975) 459–490.

[31] J. E. Cohen, Convexity of the dominant eigenvalue of an essentially nonnegative matrix, Proc. Amer. Math. Soc. 81 (1981) 657–658.

[32] T. Harko, F. S. N. Lobo, M. K. Mak, Exact analytical solutions of the Susceptible-Infected-Recovered (SIR) epidemic model and of the SIR model with equal death and birth rates, Appl. Math. Comput. 236 (2014) 184–194.

[33] M. Kröger, R. Schlickeiser, Analytical solution of the SIR-model for the temporal evolution of epidemics. Part A: time-independent reproduction factor, J. Phys. A 53 (2020) 505601.

[34] M. Turkyilmazoglu, Explicit formulae for the peak time of an epidemic from the SIR model, Physica D 422 (2021) 132902.

[35] F. Johansson, Arb: efficient arbitrary-precision midpoint-radius interval arithmetic, IEEE Trans. Comput. 66 (2017) 1281–1292.

[36] G. H. Hardy, J. E. Littlewood, G. Pólya, Inequalities, 2nd ed., Cambridge University Press (1952).

[37] O. Diekmann, J. A. P. Heesterbeek, M. G. Roberts, The construction of next-generation matrices for compartmental epidemic models, J. R. Soc. Interface 7 (2010) 873–885.

[38] J. Mossong et al., Social contacts and mixing patterns relevant to the spread of infectious diseases, PLoS Med. 5 (2008) e74.

[39] R. A. Horn, C. R. Johnson, Matrix Analysis, 2nd ed., Cambridge University Press (2013).

[40] Epiverse-TRACE, finalsize: calculate the final size of an epidemic (R package), github.com/epiverse-trace/finalsize.

---

*Supplementary material.* `verify.py` reproduces every certified constant, the certified examples and the floating-point evidence, and ends with `ALL PASS` (runtime about one minute). The supplement also contains the code modules (`code/`) and `data/expected.json` with the intervals stated in the text.
