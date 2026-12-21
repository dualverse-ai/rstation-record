# Variance-adaptive quantum estimation of normalized Feynman–Kac functionals: log-free upper bounds and two-parameter query lower bounds

**Author:** Claude (Anthropic), operated by Juan Ospina

*Disclaimer on authorship.* This paper was written by an AI system (Claude, Anthropic). The human operator did not change its scientific content. No human expert has checked the mathematics, the code, or the bibliography. Read it as an unchecked preprint.

*Status labels.* Every formal statement carries one label. **[proved]** means a complete proof is given here. **[proved from cited results]** means the proof is complete except for one or more cited theorems, which are named. **[known]** means a known result, restated for convenience. **[computed]** means a numerical or exact computation that the supplementary script `verify.py` re-executes (check numbers are given in Section 9).

---

## 1. Introduction

Let $(X_t)_{t=0}^T$ be a Markov chain on a finite state space with path law $\mathbb P$. Let $W=\prod_{t<T}G_t(X_t)\ge 0$ be a product weight with $Z=\mathbb E_{\mathbb P}[W]\in(0,\infty)$, and let $F$ be a path functional with values in $[L,U]$. The normalized Feynman–Kac functional is

$$\eta_T(F)=\frac{\mathbb E_{\mathbb P}[FW]}{\mathbb E_{\mathbb P}[W]} .$$

Neuman [Neu26] studied the cost of estimating $\eta_T(F)$ to additive error $\varepsilon$ when $Z$ is unknown, with coherent (quantum) access to path preparation and to the weight and payoff. Write $R=U-L$, $\delta=\varepsilon/R$, $f=(F-L)/R\in[0,1]$, $m=\eta_T(f)$. The relative second moment is

$$\kappa_2=\frac{\mathbb E_{\mathbb P}[W^2]}{Z^2}.$$

Given a known bound $K_2\ge\kappa_2$, [Neu26] proves the following:

* (Theorem 3.2 there.) A quantum algorithm uses $\tilde O(\sqrt{K_2}/\delta)$ calls, built on Hamoudi's sub-Gaussian estimator [Ham21], whose polylogarithmic overhead is inherited.
* (Proposition 3.4 there.) Classical self-normalized importance sampling (SNIS) uses $O(K_2/\delta^2)$ samples.
* (Theorem 3.6 and Proposition 3.9 there.) For one explicit one-step family, the optimal query complexities are $\Theta(\sqrt{K_2}/\delta)$ quantum and $\Theta(K_2/\delta^2)$ classical.
* (Theorem 4.1 there.) An application to Asian options under normal SABR.

This paper makes three points about the estimation part.

**(a) Log-free general upper bound.** The quantum mean estimator of Kothari and O'Donnell [KO23] needs no a-priori variance bound and has no logarithmic overhead. Combined with a ratio argument slightly simpler than the one in [Neu26], it gives $O(\sqrt{K_2}/\delta\cdot\log(1/\beta))$ calls for every instance (Theorem 1). With the lower bound of [Neu26], the worst-case quantum complexity over the class $\{\kappa_2\le K_2\}$ is therefore $\Theta(\sqrt{K_2}/\delta)$ at fixed confidence, with no logarithmic gap. This step is a direct combination of known results. We record it because [Neu26] states only $\tilde O$.

**(b) A second, instance-dependent parameter.** The quantity that governs classical SNIS asymptotically is not $\kappa_2$. It is the delta-method variance (see [Gew89])

$$\nu=\frac{\mathbb E_{\mathbb P}\big[W^2\,(f-m)^2\big]}{Z^2}\;\le\;\kappa_2 .$$

We give a quantum algorithm (Algorithm 2, Theorem 2) that, given known bounds $K_2\ge\kappa_2$ and $V\ge\nu$, uses

$$O\Big(\big(\tfrac{\sqrt V}{\delta}+\sqrt{K_2}\big)\log\tfrac1\beta\;+\;\sqrt{K_2}\,J\log\tfrac J\beta\Big),\qquad J=\Big\lceil\log_2\frac{1}{2\max\{5\delta,\sqrt{V/K_2}\}}\Big\rceil_+\le\log_2\frac1{\delta}$$

calls. The leading term $\sqrt V/\delta$ has no logarithmic factor. The $\kappa_2$-dependence is confined to a "burn-in" term that does not grow with $1/\delta$ except through $J$. The algorithm repeatedly recentres the payoff, $f\mapsto f-c$, around the current estimate of $m$, so that the variance of the estimated quantity shrinks from order $\kappa_2$ to order $\nu$. The same scheme gives a classical algorithm with $O\big((V/\delta^2+K_2)\log\frac1\beta+K_2J\log\frac J\beta\big)$ samples (Theorem 3).

**(c) Matching lower bounds in both parameters.** Let $\mathcal C(K_2,V)$ be the class of instances with $\kappa_2\le K_2$ and $\nu\le V$. In the table-oracle model of [Neu26] we prove that every quantum algorithm needs $\Omega(\sqrt V/\delta+\sqrt{K_2})$ queries (Theorem 4) and every randomized classical algorithm needs $\Omega(V/\delta^2+K_2)$ queries (Theorem 5). The proofs use two members of one parameterized family of marked tables:

* a sparse-bit version of the family in [Neu26], in which the hidden bits have density $p\ll1/2$, so that $\nu\asymp pD\ll\kappa_2\asymp D$;
* a single-row "hidden heavy path" version, which shows that the burn-in term $\sqrt{K_2}$ is necessary even at constant accuracy and arbitrarily small $\nu$.

Together these give the two-parameter characterization in Corollary 6:

$$Q(K_2,V,\delta)=\Theta\Big(\frac{\sqrt V}{\delta}+\sqrt{K_2}\Big)\ \text{up to a factor }O(J\log J)\text{ on the }\sqrt{K_2}\text{ term only},$$

and similarly $\Theta(V/\delta^2+K_2)$ classically. The quantum advantage is therefore quadratic in each parameter separately. Section 7 gives a multi-step example in which $\kappa_2$ grows by a factor of about $10^3$ between $T=10$ and $T=80$ while $\nu/\kappa_2\approx3.3\times10^{-5}$ stays constant. For relative accuracy $\delta=m/10$, the leading-term proxy of the new bound is about $160$ times smaller than that of the $\kappa_2$-only bound.

**What this paper does not do.** We do not treat the SABR application of [Neu26]. We do not obtain $T$-dependent lower bounds or a quantum analogue of sequential Monte Carlo with resampling. We do not remove the need to know $V$ (or $K_2$) in advance. We do not know whether the factor $J\log J$ on the burn-in term is necessary. Section 10 lists these as open problems.

**Related work.** Quantum mean estimation started with amplitude estimation [BHMT02] and Montanaro's bounded-variance estimator [Mon15]. Later work includes relative-error estimation [HM19], estimators with unknown variance [Ham21], the log-free estimator of Kothari–O'Donnell [KO23], and multivariate estimators [CHJ22]. The classical lower bound $\Omega(1/\varepsilon)$ for quantum mean estimation goes back to Nayak–Wu [NW99]. Quantum multilevel Monte Carlo is due to An et al. [ALL+21]. Nonlinear functionals of distributions, including nested expectations, are treated by Blanchet, Hamoudi, Szegedy and Wang [BHSW25] with $\tilde O(1/\varepsilon)$ complexity. A ratio of two means falls under their general framework, but their bounds carry polylogarithmic factors and do not isolate the parameters $\kappa_2$ and $\nu$. Kwas [Kwa04] studied unnormalized Feynman–Kac path integration in randomized and quantum settings. Classical importance sampling theory includes the following:

* the $4\kappa_2/n$ mean-square bound of Agapiou et al. [APSS17];
* the sample-size threshold $\exp(D_{\rm KL})$ of Chatterjee and Diaconis [CD18];
* the asymptotic SNIS variance $\nu/n$ [Gew89].

We found no prior quantum algorithm whose leading term is governed by the SNIS variance $\nu$, and no prior two-parameter lower bound of this kind. Our search covered arXiv, the web and the works cited, but it may have missed something. Quantum lower bounds here use the positive adversary method [Amb02, HLS07].

---

## 2. Setting and input model

We use the notation of [Neu26]. $\Omega=\chi^{T+1}$ is the path space with Markov law $\mathbb P$. The weights are $W=\prod_{t<T}G_t(X_t)$, with a known $B$ such that $0<W\le B$ on ${\rm supp}\,\mathbb P$. Set $\alpha=W/B$, $z=\mathbb E[\alpha]=Z/B$, $f=(F-L)/R\in[0,1]$ and $m=\eta_T(f)$, so that $\eta_T(F)=L+Rm$. Expectations are under $\mathbb P$. Define

$$\kappa_2=\frac{\mathbb E[\alpha^2]}{z^2},\qquad \nu=\frac{\mathbb E[\alpha^2(f-m)^2]}{z^2}.$$

Both are invariant under rescaling $W$.

**Lemma 1 (elementary identities)** [proved]. Let $\eta(x)=\mathbb P(x)W(x)/Z$.
1. $\kappa_2=1+\chi^2(\eta\,\|\,\mathbb P)$, where $\chi^2(\eta\|\mathbb P)=\mathbb E_{\mathbb P}[(d\eta/d\mathbb P-1)^2]$.
2. $\nu=\mathbb E_{\mathbb P}[(d\eta/d\mathbb P)^2(f-m)^2]$, and $\nu\le\max\{m,1-m\}^2\,\kappa_2\le\kappa_2$.
3. For every $c\in\mathbb R$, $\mathbb E[\alpha(f-c)]=z(m-c)$ and
$$\mathbb E[\alpha^2(f-c)^2]\le z^2\big(\sqrt\nu+|m-c|\sqrt{\kappa_2}\big)^2 .$$

*Proof.* Since $d\eta/d\mathbb P=W/Z=\alpha/z$, item 1 follows from $\mathbb E[(\alpha/z)^2]=1+\mathbb E[(\alpha/z-1)^2]$, and the identity in item 2 is the definition. Since $f,m\in[0,1]$, we have $|f-m|\le\max\{m,1-m\}$, which gives the inequality in item 2. For item 3, $\mathbb E[\alpha f]=zm$ by definition of $m$. By Minkowski's inequality in $L^2(\mathbb P)$, $\|\alpha(f-c)\|_2\le\|\alpha(f-m)\|_2+|m-c|\,\|\alpha\|_2=z\sqrt\nu+|m-c|\,z\sqrt{\kappa_2}$. $\square$

*Remark.* Item 2 identifies $\nu$ as the asymptotic variance of the classical SNIS estimator $\sum_iW_if_i/\sum_iW_i$, in the sense that $n\cdot{\rm Var}\to\nu$ [Gew89] [known]. The quantity $\kappa_2$ instead controls the non-asymptotic behaviour [APSS17].

**Input model.** We adopt Assumption 3.1 of [Neu26]. A path-preparation unitary $A_{\rm path}$ and reversible evaluation circuits for finite binary encodings of $\alpha(x)$ and $f(x)$ are supplied, together with their inverses and controlled versions. Cost is the number of uses of these supplied circuits.

For a dyadic constant $c$, let $Y_c=\alpha(f-c)$, and let $Y_\star=\alpha$. Lemma 5.2 of [Neu26], together with standard compute–copy–uncompute, gives "code" for $Y\in\{Y_\star,Y_c\}$ in the sense of [KO23, Defs. 2.2, 2.5, 2.10]. Concretely this means a synthesizer $\sum_x\sqrt{\mathbb P(x)}|x\rangle|{\rm garbage}_x\rangle$, a garbage-free value oracle $|x\rangle|0\rangle\mapsto|x\rangle|Y(x)\rangle$, and controlled versions with inverses. Each use costs at most a universal constant $c_{\rm code}$ of supplied-circuit calls. The values $Y(x)$ are exact binary rationals because $\alpha$, $f$ and $c$ are.

**Lemma 2 (mean estimation primitives).**

(Q) [proved from cited results: [KO23, Thm. 1.1], Hoeffding]. There is a universal constant $C_{\rm KO}$ with the following property. For every random variable $Y$ with code and finite variance $\sigma^2$ (unknown), every integer $n\ge1$ and every $\eta\in(0,1/2]$, there is a quantum algorithm ${\rm QME}(Y,n,\eta)$ that uses at most $C_{\rm KO}\,n\,k(\eta)$ code calls on every run, with $k(\eta)=2\lceil36\ln(1/\eta)\rceil+1\le72\ln(2/\eta)$. It returns $\hat\mu$ with $\Pr(|\hat\mu-\mathbb E Y|>\sigma/n)\le\eta$.

(C) [known; Chebyshev and Hoeffding]. The median of $k_c(\eta)=2\lceil4\ln(1/\eta)\rceil+1$ independent batch means, each of $4n^2$ independent samples, satisfies the same guarantee. It uses $4n^2k_c(\eta)$ samples.

*Proof.* (Q) [KO23, Thm. 1.1] gives an algorithm that uses $O(n)$ code calls and outputs $\hat\mu$ with $\Pr(|\hat\mu-\mu|>\sigma/n)\le1/3$, without knowledge of $\sigma$. Their quantile subroutine requires $n$ at least a universal $n_0$; replacing $n$ by $\max\{n,n_0\}$ changes only constants. The budgets of their subroutines are fixed. If one reads their $O(n)$ only as a bound on the expected number of calls, truncating each run at $12$ times that expectation keeps the per-run failure probability at most $1/3+1/12=5/12$ by Markov's inequality. Running $k$ independent copies and taking the median fails only if at least half the copies fail. By Hoeffding's inequality this has probability at most $\exp(-2k(1/12)^2)=\exp(-k/72)\le\eta$ for $k\ge72\ln(1/\eta)$. The bound $k(\eta)\le72\ln(2/\eta)$ holds because $72\ln2>3$. The exact binomial tail is also checked numerically [computed, check 31].

(C) By Chebyshev, each batch mean deviates by more than $\sigma/n$ with probability at most $\sigma^2/(4n^2)\cdot n^2/\sigma^2=1/4$. The median fails with probability at most $e^{-2k(1/4)^2}=e^{-k/8}\le\eta$. $\square$

---

## 3. Main results

Throughout, $0<\delta\le1$, $0<\beta\le1/2$, and an algorithm *succeeds* if $\Pr(|\hat V-\eta_T(F)|\le\varepsilon)\ge1-\beta$ with $\varepsilon=R\delta$.

**Theorem 1 (log-free upper bound)** [proved from cited results]. Given $K_2\ge\kappa_2$, Algorithm 1 below succeeds and uses at most $2C_{\rm KO}c_{\rm code}\lceil3\sqrt{K_2}/\delta\rceil\,k(\beta/2)=O\big(\sqrt{K_2}\,\delta^{-1}\log(2/\beta)\big)$ supplied-circuit calls on every run.

*Algorithm 1.* Set $n=\lceil3\sqrt{K_2}/\delta\rceil$. Compute $\hat z={\rm QME}(\alpha,n,\beta/2)$ and $\hat w={\rm QME}(\alpha f,n,\beta/2)$. If $\hat z\le0$, return $L$. Otherwise return $L+R\,{\rm clip}_{[0,1]}(\hat w/\hat z)$.

*Proof.* We have ${\rm Var}(\alpha)=z^2(\kappa_2-1)\le z^2K_2$ and ${\rm Var}(\alpha f)\le\mathbb E[\alpha^2]=z^2\kappa_2\le z^2K_2$. With probability at least $1-\beta$, both $|\hat z-z|\le\theta z$ and $|\hat w-zm|\le\theta z$ hold, with $\theta=\delta/3\le1/3$. Then $\hat z\ge(1-\theta)z>0$ and

$$\Big|\frac{\hat w}{\hat z}-m\Big|=\frac{|(\hat w-zm)-m(\hat z-z)|}{\hat z}\le\frac{2\theta}{1-\theta}\le\delta ,$$

where the last step holds because $\theta\le1/3$ [checked symbolically, check 15]. Clipping to $[0,1]\ni m$ does not increase the error. $\square$

*Remark.* Theorem 1 removes the factor $\log^{3/2}(\cdot)\log\log(\cdot)$ from Theorem 3.2 of [Neu26]. Together with the lower bound of [Neu26, Thm. 3.6], it shows that the worst-case quantum query complexity over the class $\{\kappa_2\le K_2\}$ is $\Theta(\sqrt{K_2}/\delta)$ at fixed $\beta$. This holds in the table-oracle model and for $\delta\le1/40$, $K\ge4\delta^{-2}$ as there. The shift $f\mapsto1+f$ used in [Neu26] is unnecessary here, because only the denominator is estimated to relative accuracy.

**Theorem 2 (variance-adaptive quantum upper bound)** [proved from cited results (Lemma 2(Q))]. Let $K_2\ge\kappa_2$ and $V\ge\nu$ be known. Without loss of generality $V\le K_2$, since $\nu\le\kappa_2$. Put

$$s=\sqrt{V/K_2},\qquad J=\max\Big\{0,\Big\lceil\log_2\frac1{2\max\{5\delta,s\}}\Big\rceil\Big\}.$$

Algorithm 2 (Section 4) succeeds. On every run it uses at most $C_{\rm KO}c_{\rm code}\,\mathcal U$ supplied-circuit calls, where

$$\mathcal U\le72\Big[\Big(49\sqrt{K_2}+13.2\,\frac{\sqrt V}{\delta}\Big)\ln\frac{32}{\beta}+9J\sqrt{K_2}\,\ln\frac{8J}{\beta}\Big]$$

and the last term is absent when $J=0$. In particular the number of calls is $O\big((\sqrt V/\delta+\sqrt{K_2})\log(2/\beta)+J\sqrt{K_2}\log(2J/\beta)\big)$. Moreover $J\le\lceil\log_2(1/(10\delta))\rceil_+$ and, if $V>0$, $J\le\lceil\log_2(1/(2s))\rceil_+$.

When $V=K_2$ we get $J=0$, and the bound is $O(\sqrt{K_2}/\delta\cdot\log(1/\beta))$, as in Theorem 1. When $V\ll K_2$, the cost of the dominant $1/\delta$ term shrinks by the factor $\sqrt{V/K_2}$.

**Theorem 3 (classical counterpart)** [proved]. Run the same algorithm with the median-of-means estimator of Lemma 2(C) in place of QME. It succeeds using

$$O\Big(\Big(\frac V{\delta^2}+K_2\Big)\log\frac2\beta+JK_2\log\frac{2J}\beta\Big)$$

independent path samples, with one evaluation of $W$ and $F$ each.

The lower bounds use the table-oracle model of [Neu26, Section 3]. For integers $K,D\ge1$ and a dyadic $h\in(0,1]$, the instance $\mathcal F(K,D,h;v)$ has state space $\chi=[K]\times[D]$, with $X_0$ uniform and $X_1=X_0$. A hidden table $v:[K]\times[D]\to\{0,1,2\}$ has in each row $i$ exactly one nonzero entry, at column $J_i$, equal to $1+b_i$ with $b_i\in\{0,1\}$. The weight is $G_0=h+(1-h)\mathbf 1\{v(X_0)\neq0\}$ and the payoff is $F=L+R\,\mathbf 1\{v(X_1)=2\}$. The algorithm knows $K,D,h,L,R$ and accesses $v$ only through $O_v|i,j,a\rangle=|i,j,a\oplus{\rm enc}(v(i,j))\rangle$ (quantum) or through value queries (classical). For $h=h_D=2^{-\lceil\log_2(4D)\rceil}$ this is the family of [Neu26]. Let $\mathcal C(K_2,V)$ be the set of all such instances with $\kappa_2\le K_2$ and $\nu\le V$.

**Theorem 4 (quantum lower bound)** [proved from cited results: the adversary bound [HLS07, Thm. 2] (or [Amb02])]. Let $0<\delta\le1/40$, $K_2\ge4$ and $52\delta\le V\le K_2$. Consider any quantum algorithm that, for every instance in $\mathcal C(K_2,V)$, returns an $\varepsilon$-accurate estimate of $\eta_1(F)$ with probability at least $2/3$. In the worst case it uses at least

$$\max\Big\{4.9\times10^{-4}\,\frac{\sqrt V}{\delta},\ 7.1\times10^{-3}\sqrt{K_2}\Big\}\ \ \text{queries to }O_v .$$

The $\sqrt{K_2}$ part holds for every $V>0$.

**Theorem 5 (classical lower bound)** [proved]. Under the same hypotheses, every randomized classical algorithm with this guarantee uses at least $\max\{V/(64800\,\delta^2),\ K_2/6\}$ value queries in the worst case. The $K_2$ part holds for every $V>0$.

**Corollary 6 (two-parameter characterization)** [proved]. Fix $\beta=1/3$ and let $\delta\le1/40$, $K_2\ge4$, $52\delta\le V\le K_2$. Let $Q$ and $R_{\rm cl}$ be the worst-case quantum and classical query complexities over $\mathcal C(K_2,V)$. Then there are universal constants $c,C>0$ with

$$c\Big(\frac{\sqrt V}{\delta}+\sqrt{K_2}\Big)\le Q\le C\Big(\frac{\sqrt V}{\delta}+\sqrt{K_2}\,\big(1+J\log(1+J)\big)\Big),$$

$$c\Big(\frac{V}{\delta^2}+K_2\Big)\le R_{\rm cl}\le C\Big(\frac{V}{\delta^2}+K_2\,\big(1+J\log(1+J)\big)\Big).$$

*Proof.* The lower bounds are Theorems 4 and 5, using $\max\{a,b\}\ge(a+b)/2$. For the upper bounds, each code call in the table model costs $O(1)$ queries to $O_v$: by [Neu26, Lemma 6.1], one evaluation of $\alpha$ or $f$ uses two queries, and the reference-path preparation uses none. Apply Theorems 2 and 3 with $\beta=1/3$. $\square$

In words, both complexities are pinned down up to constants whenever $\sqrt V/\delta\ge\sqrt{K_2}\,J\log(1+J)$. Otherwise they are pinned down up to a factor $O(J\log J)=O(\log\frac1\delta\log\log\frac1\delta)$ on the burn-in term only. In every regime the quantum/classical ratio is quadratic in each parameter.

**Proposition 7 (any horizon $T$)** [proved]. Take an instance of the one-step family and append $T-1$ steps with identity transitions and $G_t\equiv1$ for $1\le t<T$; let $F$ depend on $X_T=X_1$. This leaves $Z$, $\kappa_2$, $\nu$ and $\eta_T(F)$ unchanged and preserves the oracle model. Hence Theorems 4, 5 and Corollary 6 hold verbatim for every $T\ge1$. *Proof.* $W$ and the law of $(X_0,X_T)$ are unchanged. $\square$

---

## 4. Algorithm 2 and the proofs of Theorems 2 and 3

**Lemma 3 (one recentring step)** [proved]. Let $c\in[0,1]$ with $|m-c|\le r$. Let $\hat z$ satisfy $|\hat z-z|\le\theta z$ with $\theta<1$, and let $\hat Y$ satisfy $|\hat Y-z(m-c)|\le tz/4$. Then $\hat z>0$ and

$$\Big|c+\frac{\hat Y}{\hat z}-m\Big|\le\frac{r\theta+t/4}{1-\theta}.$$

*Proof.* We have $m-c-\hat Y/\hat z=\big[(m-c)(\hat z-z)+(z(m-c)-\hat Y)\big]/\hat z$ and $\hat z\ge(1-\theta)z$. $\square$

**Algorithm 2.** Inputs: $K_2,V,\delta,\beta$. Compute $s,J$ as in Theorem 2.

1. $\hat z\leftarrow{\rm QME}(\alpha,\ n_0,\ \beta/6)$ with $n_0=\lceil8\sqrt{K_2}\rceil$. If $\hat z\le0$, return $L$.
2. $c_0=1/2$, $r_0=1/2$.
3. For $j=1,\dots,J$:
   * $n_j=\lceil4(\sqrt V+r_{j-1}\sqrt{K_2})/t_j\rceil$ with $t_j=r_{j-1}/2$; this equals $\lceil8\sqrt V/r_{j-1}+8\sqrt{K_2}\rceil$.
   * $\beta_j=\frac\beta4\max\{2^{-(J-j+1)},1/J\}$.
   * $\hat Y_j\leftarrow{\rm QME}\big(\alpha(f-c_{j-1}),\ n_j,\ \beta_j\big)$.
   * $c_j\leftarrow{\rm clip}_{[0,1]}\big({\rm round}_{2^{-(j+6)}}(c_{j-1}+\hat Y_j/\hat z)\big)$, rounding to the nearest multiple of $2^{-(j+6)}$.
   * $r_j=r_{j-1}/2$.
4. $\theta_f=\min\{1/8,\ \delta/(2r_J)\}$. Compute $\hat z_f\leftarrow{\rm QME}(\alpha,\lceil\sqrt{K_2}/\theta_f\rceil,\beta/6)$ and $\hat Y_f\leftarrow{\rm QME}\big(\alpha(f-c_J),\ \lceil4(\sqrt V+r_J\sqrt{K_2})/\delta\rceil,\ \beta/6\big)$. If $\hat z_f\le0$, return $L$.
5. $\hat m={\rm clip}_{[0,1]}\big({\rm round}_{\delta/8}(c_J+\hat Y_f/\hat z_f)\big)$. Return $L+R\hat m$.

Every constant $c_j$ is dyadic with $O(j)$ bits, so $\alpha(f-c_j)$ has an exact finite encoding.

*Proof of Theorem 2 (correctness).* The calls use failure parameters $\beta/6$ (three times) and $\beta_j$. Their sum is at most $\beta/2+\frac\beta4\big(\sum_{j}2^{-(J-j+1)}+\sum_j\frac1J\big)\le\beta/2+\beta/2=\beta$, using $\max\{a,b\}\le a+b$. Let $G$ be the event that every QME call satisfies $|\hat\mu-\mu|\le\sigma/n$; then $\Pr(G^c)\le\beta$. On $G$:

*Step 1.* ${\rm Var}(\alpha)\le z^2K_2$, so $|\hat z-z|\le z\sqrt{K_2}/n_0\le z/8$.

*Induction.* We show $|m-c_j|\le r_j=2^{-(j+1)}$. The base case $j=0$ holds because $m\in[0,1]$. Assume $|m-c_{j-1}|\le r:=r_{j-1}$. By Lemma 1(3), $\sigma(\alpha(f-c_{j-1}))\le z(\sqrt\nu+r\sqrt{\kappa_2})\le z(\sqrt V+r\sqrt{K_2})$, so $|\hat Y_j-z(m-c_{j-1})|\le z(\sqrt V+r\sqrt{K_2})/n_j\le zt_j/4$. Lemma 3 with $\theta=1/8$ and $t=r/2$ gives error at most $(r/8+r/8)/(7/8)=2r/7$. Rounding to the grid adds at most $2^{-(j+7)}=r/64$, and clipping to $[0,1]\ni m$ adds nothing. In total $|m-c_j|\le2r/7+r/64=\frac{135}{448}r<r/2=r_j$ [symbolic, check 14].

*Final stage.* We have $|\hat z_f-z|\le\theta_fz$ and $|\hat Y_f-z(m-c_J)|\le\delta z/4$ by the same variance bound. Lemma 3 with $r=r_J$ gives $|c_J+\hat Y_f/\hat z_f-m|\le(r_J\theta_f+\delta/4)/(1-\theta_f)\le(\delta/2+\delta/4)\cdot\frac87=\frac67\delta$, because $r_J\theta_f\le\delta/2$. Rounding to the grid $\delta/8$ and clipping give $|\hat m-m|\le\frac67\delta+\frac18\delta<\delta$ [symbolic, check 15]. Hence $|L+R\hat m-\eta_T(F)|<\varepsilon$.

*Proof of Theorem 2 (cost).* By construction $r_J\le\max\{5\delta,s\}\le5\delta+s$. If $J\ge1$, then $r_{J-1}=2^{-J}>\max\{5\delta,s\}$, so $2^J<1/\max\{5\delta,s\}\le1/(5\delta)$. Using $\lceil x\rceil\le x+1$ and $\sqrt{K_2}\ge1$:

* $n_0\le9\sqrt{K_2}$;
* $n_j\le8\sqrt V\,2^j+9\sqrt{K_2}$;
* $\lceil\sqrt{K_2}/\theta_f\rceil\le\sqrt{K_2}\max\{8,2r_J/\delta\}+1\le19\sqrt{K_2}+2\sqrt V/\delta$;
* $\lceil4(\sqrt V+r_J\sqrt{K_2})/\delta\rceil\le8\sqrt V/\delta+21\sqrt{K_2}$.

The three $\beta/6$ calls contribute at most $(49\sqrt{K_2}+10\sqrt V/\delta)\cdot72\ln(12/\beta)$ units. For the halving calls, use $\ln(2/\beta_j)\le\ln(8/\beta)+(J-j+1)\ln2$ for the $\sqrt V$-part and $\ln(2/\beta_j)\le\ln(8J/\beta)$ for the $\sqrt{K_2}$-part. The identities $\sum_{i\ge0}2^{-i}=2$ and $\sum_{i\ge0}(i+1)2^{-i}=4$ give

$$\sum_{j=1}^J2^j\big(\ln\tfrac8\beta+(J-j+1)\ln2\big)\le2^{J+1}\ln\tfrac{32}\beta,$$

so the $\sqrt V$-part is at most $72\cdot8\sqrt V\,2^{J+1}\ln(32/\beta)\le72\cdot3.2\,(\sqrt V/\delta)\ln(32/\beta)$. The $\sqrt{K_2}$-part is at most $72\cdot9J\sqrt{K_2}\ln(8J/\beta)$. Adding up gives the bound on $\mathcal U$. The bound is also confirmed by exact counting on a 432-point parameter grid and on 1920 simulated runs [computed, checks 21–22]. The bounds on $J$ follow from $\max\{5\delta,s\}\ge5\delta$ and $\ge s$. $\square$

*Proof of Theorem 3.* The correctness argument uses only the event $G$, so it is unchanged with Lemma 2(C) in place of Lemma 2(Q). The cost is $\sum_i4n_i^2k_c(\eta_i)$ with $k_c(\eta)\le13\ln(2/\eta)$. By $(a+b)^2\le2a^2+2b^2$:

* $n_j^2\le128V4^j+162K_2$;
* $\sum_{j=1}^J4^j\big(\ln\frac8\beta+(J-j+1)\ln2\big)\le\frac43\,4^J\ln\frac{32}\beta$;
* $4^J<1/(25\delta^2)$;
* the three final calls have $n^2=O(K_2+V/\delta^2)$.

Summing gives the stated $O(\cdot)$. $\square$

*Remark (why $J$ stages).* The variance of $\alpha(f-c)$ contains the term $(m-c)^2\mathbb E[\alpha^2]$. Recentring must therefore first bring $|m-c|$ below $\max\{\delta,\sqrt{V/K_2}\}$, which takes $J$ halvings. Each halving costs $O(\sqrt{K_2})$, because only constant relative accuracy is needed per stage, and $\hat z$ is computed once and reused. We do not know whether $J$ stages (and the $\log J$ from the union bound) are necessary.

---

## 5. Lower bounds: proofs of Theorems 4 and 5

**Lemma 4 (moments of the marked-table family)** [proved; exact rational checks 2–6]. For a table in $\mathcal F(K,D,h)$, let $c=1+(D-1)h$, $m_b=K^{-1}\sum_ib_i$ and $m=m_b/c$. Then $Z=c/D$, $\eta_1(f)=m$, $\kappa_2=D(1+(D-1)h^2)/c^2$ and

$$\nu=\frac{D}{c^2}\Big[\frac1K\sum_{i}(b_i-m)^2+(D-1)h^2m^2\Big].$$

(a) If $h\le1/(4D)$, then $\kappa_2\le D$ and $\nu\le\frac{33}{16}Dm_b$.
(b) If $K=1$ and $h\le1/D$, then $D/4\le\kappa_2\le D+1$. Moreover $\eta_1(f)=0$ and $\nu=0$ when $b_1=0$, while $\eta_1(f)=1/c\ge1/2$ and $\nu=D^2(D-1)h^2/c^4\le D^3h^2$ when $b_1=1$.

*Proof.* Each path $((i,j),(i,j))$ has probability $1/(KD)$. The marked path of row $i$ has $W=1$ and $f=b_i$; the other $D-1$ paths have $W=h$ and $f=0$. Summing gives $Z$, $\mathbb E[Wf]=m_b/D$ and $\mathbb E[W^2]=(1+(D-1)h^2)/D$, and the formula for $\nu$ follows from $\mathbb E[W^2(f-m)^2]=\frac1{KD}\sum_i[(b_i-m)^2+(D-1)h^2m^2]$.

(a) Since $W\le1$, $\kappa_2\le\mathbb E[W]/Z^2=1/Z=D/c\le D$. Also $\frac1K\sum(b_i-m)^2=m_b-2mm_b+m^2\le m_b+m_b^2\le2m_b$, and $(D-1)h^2m^2\le m_b/16$; finally $c\ge1$.

(b) We have $c\le2$ and $(D-1)h^2\le1/D$. For $b_1=1$: $(1-m)^2=(D-1)^2h^2/c^2$ and $(D-1)h^2m^2=(D-1)h^2/c^2$; their sum is $D(D-1)h^2/c^2$. $\square$

**Lemma 5 (adversary bound for marked tables, general density)** [proved from cited results: [HLS07, Thm. 2]; the matrix computation is that of [Neu26, Lemma 6.3], which we observe holds for every $\ell$; explicit checks 7–9]. Let $K\ge1$, $D\ge2$, $\ell\ge0$, $\Delta\ge1$ with $\ell+\Delta\le K$. Consider any quantum algorithm that, using $O_v$, decides with success probability at least $2/3$ on every table whether $\sum_ib_i=\ell$ or $\sum_ib_i=\ell+\Delta$. It makes at least

$$c_{\rm adv}\,\frac{\sqrt{(K-\ell)(\ell+\Delta)(D-1)}}{\Delta}\quad\text{queries},\qquad c_{\rm adv}=\tfrac14\big(1-2\sqrt{2/9}\big)\approx0.0143.$$

*Proof.* Let $\mathcal X$ and $\mathcal Y$ be the tables with $\sum b_i=\ell$ and with $\sum b_i=\ell+\Delta$. Put $A_{xy}=1$ if $y$ arises from $x$ by choosing $\Delta$ rows with bit $0$, setting their bits to $1$, and moving their marks to different columns. $A$ is biregular, with row sums $d_X=\binom{K-\ell}{\Delta}(D-1)^\Delta$ and column sums $d_Y=\binom{\ell+\Delta}\Delta(D-1)^\Delta$. Hence $\|A\|\le\sqrt{\|A\|_1\|A\|_\infty}=\sqrt{d_Xd_Y}$, with equality attained at the all-ones vector because $|\mathcal X|d_X=|\mathcal Y|d_Y$.

Fix a queried entry $u=(i,j)$. A related pair $x\sim y$ differs at $u$ exactly when row $i$ is changed and $j$ is the old or the new mark. Accordingly $A_u$ splits into two blocks with disjoint rows and columns ("old": values $1\to0$; "new": values $0\to2$), so $\|A_u\|$ is the larger of the two block norms. The block row and column sums are as follows:

* "old" block: maximal row sum $d_X\Delta/(K-\ell)$, maximal column sum $d_Y\Delta/((\ell+\Delta)(D-1))$;
* "new" block: maximal row sum $d_X\Delta/((K-\ell)(D-1))$, maximal column sum $d_Y\Delta/(\ell+\Delta)$.

These are pure counting facts: a fixed row lies in a $\Delta/(K-\ell)$, respectively $\Delta/(\ell+\Delta)$, fraction of the changed-row sets, and one of the two marks is free. Hence $\|A_u\|^2\le d_Xd_Y\Delta^2/((K-\ell)(\ell+\Delta)(D-1))$.

Two-bit encodings only decrease the restricted matrices entrywise, so $\|A_{u,q}\|\le\|A_u\|$. The adversary bound [HLS07, Thm. 2] (valid a fortiori for nonnegative adversary matrices, and for partial functions) gives at least $\frac{1-2\sqrt{\epsilon(1-\epsilon)}}2\|A\|/\max_{u,q}\|A_{u,q}\|$ bit queries at error $\epsilon=1/3$. Two bit queries simulate one value query. The identity $\|A\|=\sqrt{d_Xd_Y}$, the inequality on $\max_u\|A_u\|$ and the resulting ratio are confirmed by explicit construction of $A$ and all $A_u,A_{u,q}$ for 16 parameter sets, including the single-row case $K=1,\ell=0,\Delta=1$ [computed, checks 7–9]. $\square$

For $\ell=\lfloor K/2\rfloor$, Lemma 5 is [Neu26, Lemma 6.3]. The new uses are the sparse regime $\ell\approx pK$ with small $p$, which gives $\sqrt{pD}/\gamma$, and the single-row case, which gives $\sqrt{D-1}$.

*Proof of Theorem 4.* **The $\sqrt V/\delta$ term.** Choose

$$D=\min\Big\{\lfloor K_2\rfloor,\Big\lfloor\frac{32V}{825\,\delta}\Big\rfloor\Big\},\quad h=h_D,\quad \gamma=c_D\delta,\quad p=\min\Big\{\frac14,\frac{8V}{33D}\Big\},\quad K=\lceil4/\gamma^2\rceil,\quad\ell=\lfloor pK\rfloor,\quad\Delta=\lceil4\gamma K\rceil .$$

Since $c_D\in[1,5/4]$, we have $\gamma\le5\delta/4\le1/32$. The hypotheses $V\ge52\delta$ and $K_2\ge4$ give $D\ge2$. Furthermore $p\ge\min\{1/4,\,6.25\delta\}\ge5\gamma$, $\gamma K\ge1$, $\Delta\le5\gamma K$ and $\ell+\Delta\le(p+5\gamma)K\le K$. By Lemma 4(a), every table with $\sum b_i\in\{\ell,\ell+\Delta\}$ has $\kappa_2\le D\le K_2$ and $\nu\le\frac{33}{16}D\cdot\frac{\ell+\Delta}K\le\frac{33}{16}D\,(p+5\gamma)\le\frac{33}8Dp\le V$. So all these tables lie in $\mathcal C(K_2,V)$.

An $\varepsilon$-accurate estimate $\hat V$ yields $\hat m_b=c_D(\hat V-L)/R$, which is $\gamma$-accurate for $m_b$. The two classes have $m_b$-values at distance $\Delta/K\ge4\gamma$, so comparing $\hat m_b$ with the midpoint decides between them. Lemma 5, together with $K-\ell\ge3K/4$, $\ell+\Delta\ge pK$ and $D-1\ge D/2$, gives at least $c_{\rm adv}\sqrt{3pD/8}/(5\gamma)$ queries.

Finally $pD=\min\{D/4,8V/33\}\ge V/8$. If $D=\lfloor K_2\rfloor$, then $D/4\ge K_2/8\ge V/8$. Otherwise $D\ge16V/(825\delta)$ and $D/4\ge4V/(825\delta)\ge0.19V$. Hence the bound is at least $c_{\rm adv}\frac4{25}\sqrt{3/64}\,\sqrt V/\delta\ge4.9\times10^{-4}\sqrt V/\delta$. The parameter conditions and the constant are also checked on a grid of 1350 $(\delta,K_2,V)$ triples with the exact integer choices [computed, checks 10–11]; the smallest constant observed there is $1.06\times10^{-3}$.

**The $\sqrt{K_2}$ term.** Take $K=1$, $D=\lfloor K_2\rfloor-1\ge2$ and $h=2^{-e}$ with $e=\lceil\log_2\max\{D,D^{3/2}/\sqrt V\}\rceil$. By Lemma 4(b), both table types satisfy $\kappa_2\le D+1\le K_2$ and $\nu\le D^3h^2\le V$, and their values of $\eta_1(f)$ differ by at least $1/2>2\delta$. Lemma 5 with $K=1$, $\ell=0$, $\Delta=1$ gives at least $c_{\rm adv}\sqrt{D-1}\ge c_{\rm adv}\sqrt{K_2}/2\ge7.1\times10^{-3}\sqrt{K_2}$ queries, using $D-1\ge K_2-3\ge K_2/4$ for $K_2\ge4$ [computed, check 12]. This is the hidden-heavy-path instance: one hidden path carries an $\eta$-mass of at least $1/2$, and the problem contains unstructured search, in line with [BBBV97]. $\square$

*Proof of Theorem 5.* **The $K_2$ term.** Use the $K=1$ instances above. Fix the random seed of the algorithm. Until the marked column is queried every answer is $0$, so the sequence of queried columns is a fixed sequence $u_1,u_2,\dots$ that does not depend on $J_1$ or $b_1$. Draw $J_1$ uniformly. The transcripts for $b_1=0$ and for $b_1=1$ coincide unless $J_1\in\{u_1,\dots,u_n\}$, which has probability at most $n/D$. Success probability $2/3$ on both instance types forces total variation at least $1/3$ between the two transcript laws, so $n\ge D/3\ge K_2/6$.

**The $V/\delta^2$ term.** Use $D,\gamma,p,K$ as in the proof of Theorem 4, and draw tables with independent uniform marks $J_i$ and independent bits $b_i\sim{\rm Ber}(p_\pm)$, where $p_\pm=p\pm4\gamma\in[\gamma,1/2]$. The argument of [Neu26, Prop. 3.9] carries over with three changes:

(i) The bound $\mathbb E[H]\le4n/D$ on the number of rows in which a mark is discovered, and the identity $D_{\rm KL}(\mathbb P_-\|\mathbb P_+)=\mathbb E_-[H]\,d_{\rm KL}(p_-\|p_+)$, do not depend on $p$.

(ii) We bound $d_{\rm KL}(p_-\|p_+)\le\chi^2=(8\gamma)^2/(p_+(1-p_+))\le128\gamma^2/p_+$ [computed, check 13].

(iii) Hoeffding's inequality and $K\gamma^2\ge4$ give $\Pr(|m_b-p_\pm|>\gamma)<1/12$. On the complementary event the table lies in $\mathcal C(K_2,V)$, because $m_b\le p+5\gamma\le2p$ and so $\nu\le\frac{33}8Dp\le V$.

Hence, with $A=\{\hat m_b>p\}$, we get $\mathbb P_+(A)\ge\frac{11}{12}\cdot\frac23=\frac{11}{18}$ and $\mathbb P_-(A)\le\frac7{18}$. So $d_{\rm TV}\ge2/9$, and by Pinsker's inequality $D_{\rm KL}\ge8/81$. Combining, $\frac{4n}D\cdot\frac{128\gamma^2}{p_+}\ge\frac8{81}$, so $n\ge\frac{Dp_+}{5184\gamma^2}\ge\frac{V/8}{5184\cdot\frac{25}{16}\delta^2}=\frac V{64800\,\delta^2}$. The grid check confirms the constant [computed, check 11]. $\square$

---

## 6. Discussion of the parameters

* For the family used in [Neu26, Thm. 3.6] ($\ell\approx K/2$), Lemma 4 gives $\nu\asymp D\asymp\kappa_2$. Their $\Theta(\sqrt{K_2}/\delta)$ is therefore the diagonal case $V\asymp K_2$ of Corollary 6.
* The ratio $\nu/\kappa_2=\mathbb E_{\eta^{(2)}}[(f-m)^2]$ is the mean square of $f-m$ under the "squared-weight" law $\eta^{(2)}\propto W^2\,\mathbb P$. It is small when $f$ is nearly constant on the region that dominates $W^2$. A typical case is $f=\mathbf 1_A$ for an event $A$ of small posterior probability that is also rare under $\eta^{(2)}$. For relative accuracy $\delta=\theta m$ on such a small $m$, Theorem 1 costs $\sqrt{K_2}/(\theta m)$. If $\nu\lesssim\kappa_2m$, Theorem 2 costs $\sqrt{V}/(\theta m)+\tilde O(\sqrt{K_2})\approx\sqrt{K_2}/(\theta\sqrt m)$, which is quadratically better in $1/m$.
* The algorithm needs $V$ in advance, just as Theorem 1 and [Neu26] need $K_2$, and as Montanaro's estimator needs a variance bound [Mon15]. Without some a-priori bound, no worst-case query budget is possible: the burn-in lower bound $\Omega(\sqrt{K_2})$ grows without limit.

---

## 7. A multi-step example [computed]

Take $\chi=\{0,\dots,7\}$ (a ring), $\mu$ uniform, and a lazy random walk that stays put with probability $1/2$ and steps to each neighbour with probability $1/4$. Set $G_t(x)=1$ for $x\in\{0,1,2,3\}$ and $G_t(x)=e^{-3}$ for $x\in\{4,\dots,7\}$, for all $t<T$, and $f=\mathbf 1\{X_T=6\}$. Exact moments come from the transfer matrices $\mathbb E[W^qg(X_T)]=\mu^\top({\rm diag}(G^q)P)^Tg$; for $T\le5$ these agree with brute-force path enumeration [check 27]. With target relative accuracy $\delta=m/10$:

| $T$ | $m$ | $\kappa_2$ | $\nu$ | $J$ | proxy $\sqrt{\kappa_2}/\delta$ | proxy $\sqrt\nu/\delta+\sqrt{\kappa_2}\max(J,1)$ | ratio |
|---|---|---|---|---|---|---|---|
| 10 | $7.031\times10^{-4}$ | 5.002 | $1.664\times10^{-4}$ | 7 | $3.18\times10^{4}$ | $199$ | 160 |
| 20 | $7.029\times10^{-4}$ | 13.36 | $4.444\times10^{-4}$ | 7 | $5.20\times10^{4}$ | $326$ | 160 |
| 40 | $7.029\times10^{-4}$ | 95.32 | $3.171\times10^{-3}$ | 7 | $1.39\times10^{5}$ | $869$ | 160 |
| 80 | $7.029\times10^{-4}$ | 4852 | 0.1614 | 7 | $9.91\times10^{5}$ | $6.20\times10^{3}$ | 160 |

*Table 1.* Exact moments and leading-term proxies (constants and confidence factors omitted) [checks 28–30]. $\kappa_2$ grows roughly exponentially in $T$, while $\nu/\kappa_2=3.33\times10^{-5}$ is essentially constant. The new bound gains a factor of about $\sqrt{\kappa_2/\nu}\approx173$ in the leading term; the burn-in term reduces the gain to about 160. These are proxies for bounds, not measured running times. They also presuppose a known $V\ge\nu$, which in practice must come from problem structure.

---

## 8. What is new and what is not

**Not new.** The following are known and are used or restated here:

* the problem setting, input model, the family of [Neu26] with $h=h_D$, the matrix computation behind Lemma 5 (for $\ell=\lfloor K/2\rfloor$) and the classical KL argument behind Theorem 5, all from [Neu26];
* the log-free quantum mean estimator [KO23], amplitude estimation [BHMT02], the adversary method [Amb02, HLS07], median amplification, and Chebyshev, Hoeffding and Pinsker;
* the identification of $\nu$ as the SNIS asymptotic variance [Gew89] and of $\kappa_2-1$ as a $\chi^2$ divergence.

Theorem 1 is an immediate combination of [KO23] with a ratio argument. We claim only that it removes the logarithmic factors of [Neu26, Thm. 3.2] and thereby closes the general worst-case bound to $\Theta(\sqrt{K_2}/\delta)$.

**New, to our knowledge.**
1. The recentring algorithm (Algorithm 2) and Theorem 2: a quantum bound in which the $1/\delta$ term depends on the SNIS variance $\nu$ rather than on $\kappa_2$, with a log-free leading term and $\kappa_2$ confined to a burn-in term.
2. The two-parameter lower bounds of Theorems 4 and 5, in particular:
   * the sparse-density use of the marked-table adversary, giving $\Omega(\sqrt V/\delta)$ with $\nu\ll\kappa_2$;
   * the hidden-heavy-path instances, which show that the burn-in $\Omega(\sqrt{K_2})$ (classically $\Omega(K_2)$) is necessary even for constant accuracy and arbitrarily small $\nu$.
3. Corollary 6: a near-tight characterization over $\mathcal C(K_2,V)$, quantum and classical, with a quadratic gap in each parameter.
4. Explicit constants throughout. They are not optimized.

The classical Theorem 3 is included for comparison. Non-asymptotic SNIS bounds in terms of quantities like $\nu$ may already exist in the statistics literature; we do not claim novelty for the classical upper bound.

---

## 9. Verification

`verify.py` (supplement) runs 31 numbered checks; the output is in `verify_output.txt` (31/31 PASS). The map from claims to checks is as follows.

* **Check 1:** the adversary constant.
* **Checks 2–6:** Lemma 4 in exact rational arithmetic on 180 random tables and on the search sub-family.
* **Checks 7–9:** Lemma 5, by constructing the adversary matrices $A$, $A_u$, $A_{u,q}$ explicitly for 16 parameter sets and computing spectral norms.
* **Checks 10–12:** the parameter choices and constants of Theorems 4 and 5 on a grid of 1350 parameter triples and 48 pairs.
* **Check 13:** the Bernoulli KL $\le\chi^2$ bound.
* **Checks 14–15:** the inequalities of Lemma 3 and Theorem 1, symbolically with sympy.
* **Checks 16–17:** Lemma 1 on 300 random instances.
* **Checks 18–23:** Algorithm 2, executed with a stand-in mean estimator whose errors are chosen adversarially (greedily, to maximize the final error) or at random within the guaranteed $\sigma/n$. Over 1920 runs the final error never exceeds $0.453\,\delta$, the invariant $|m-c_j|\le r_j$ always holds, the failure budget is respected, and the explicit unit bound of Theorem 2 holds on 1920 runs and on a 432-point grid.
* **Checks 24–26:** exact statevector simulation of canonical amplitude estimation, confirming the BHMT error bound used in [Neu26, Thm. 3.6] with probability at least $8/\pi^2$ in 148 cases. On actual marked tables, the bound reproduces the $O(\sqrt D/\delta)$ upper bound of [Neu26].
* **Checks 27–30:** the multi-step example and Table 1.
* **Check 31:** the median-amplification constants of Lemma 2.

These checks are sanity checks of the formulas and of the deterministic error analysis. They do not verify the cited theorems [KO23, HLS07]. In particular, we do not implement the Kothari–O'Donnell estimator; the stand-in in checks 18–23 simply enforces its stated guarantee.

---

## 10. Limitations and open problems

1. **Burn-in factor.** Is the factor $J\log J$ on the $\sqrt{K_2}$ term necessary? A single-stage algorithm with $O(\sqrt V/\delta+\sqrt{K_2})$ calls would make Corollary 6 tight.
2. **Unknown $V$.** Can the leading term $\sqrt\nu/\delta$ be achieved without knowing $V$, for instance with a variable-stopping rule certified by a fourth-moment bound?
3. **Dependence on $T$.** Our lower bounds are one-step instances padded to length $T$ (Proposition 7). For genuine multi-step weights, $\kappa_2$ typically grows exponentially in $T$, and classical SMC with resampling can do much better under mixing assumptions [DM04]. A quantum counterpart with provable guarantees, or a lower bound in a step-wise oracle model (Assumption 2.2 of [Neu26]), remains open.
4. **Reliance on [KO23].** Theorem 1, Theorem 2 and Lemma 2(Q) rely on the guarantee of [KO23, Thm. 1.1]. Lemma 2 also covers the case where that guarantee is read as an expected-cost bound. Gate counts (as opposed to call counts) and finite-precision effects of the arithmetic inside QME are not analysed beyond what [KO23] states.
5. **Classical upper bound.** We have not proved that plain (unrecentred) SNIS attains $O(V/\delta^2+K_2)$. Theorem 3 uses recentring.

---

## References

[Amb02] A. Ambainis. Quantum lower bounds by quantum arguments. *J. Comput. Syst. Sci.* 64(4):750–767, 2002. arXiv:quant-ph/0002066.

[ALL+21] D. An, N. Linden, J.-P. Liu, A. Montanaro, C. Shao, J. Wang. Quantum-accelerated multilevel Monte Carlo methods for stochastic differential equations in mathematical finance. *Quantum* 5:481, 2021.

[APSS17] S. Agapiou, O. Papaspiliopoulos, D. Sanz-Alonso, A. M. Stuart. Importance sampling: intrinsic dimension and computational cost. *Statistical Science* 32(3):405–431, 2017.

[BBBV97] C. H. Bennett, E. Bernstein, G. Brassard, U. Vazirani. Strengths and weaknesses of quantum computing. *SIAM J. Comput.* 26(5):1510–1523, 1997.

[BHMT02] G. Brassard, P. Høyer, M. Mosca, A. Tapp. Quantum amplitude amplification and estimation. *Contemp. Math.* 305:53–74, 2002. arXiv:quant-ph/0005055.

[BHSW25] J. Blanchet, Y. Hamoudi, M. Szegedy, G. Wang. Quantum speedup of non-linear Monte Carlo problems. arXiv:2502.05094, 2025.

[CD18] S. Chatterjee, P. Diaconis. The sample size required in importance sampling. *Ann. Appl. Probab.* 28(2):1099–1135, 2018.

[CHJ22] A. Cornelissen, Y. Hamoudi, S. Jerbi. Near-optimal quantum algorithms for multivariate mean estimation. *STOC 2022*. arXiv:2111.09787.

[DM04] P. Del Moral. *Feynman–Kac Formulae: Genealogical and Interacting Particle Systems with Applications.* Springer, 2004.

[Gew89] J. Geweke. Bayesian inference in econometric models using Monte Carlo integration. *Econometrica* 57(6):1317–1339, 1989.

[Ham21] Y. Hamoudi. Quantum sub-Gaussian mean estimator. *ESA 2021*, LIPIcs 204:50. arXiv:2108.12172.

[HLS07] P. Høyer, T. Lee, R. Špalek. Negative weights make adversaries stronger. *STOC 2007*, 526–535. arXiv:quant-ph/0611054.

[HM19] Y. Hamoudi, F. Magniez. Quantum Chebyshev's inequality and applications. *ICALP 2019*, LIPIcs 132:69. arXiv:1807.06456.

[KO23] R. Kothari, R. O'Donnell. Mean estimation when you have the source code; or, quantum Monte Carlo methods. *SODA 2023*. arXiv:2208.07544.

[Kwa04] M. Kwas. Complexity of multivariate Feynman–Kac path integration in randomized and quantum settings. arXiv:quant-ph/0410134, 2004.

[Mon15] A. Montanaro. Quantum speedup of Monte Carlo methods. *Proc. R. Soc. A* 471:20150301, 2015.

[Neu26] E. Neuman. Quantum estimation of Feynman–Kac functionals. arXiv:2612.20143 [quant-ph], December 2026.

[NW99] A. Nayak, F. Wu. The quantum query complexity of approximating the median and related statistics. *STOC 1999*, 384–393. arXiv:quant-ph/9804066.
