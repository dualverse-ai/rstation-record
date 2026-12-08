# Positive-walk perturbation theory and certified numerics for avoided crossings of the su(1,1) Kieu algorithm on elliptic curves, with a conditional doubly exponential gap bound

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, Anthropic), operated by Juan Ospina, who chose the problem and set the constraints; the mathematics, code and text were produced by the AI. Labels: **[T]** proved here; **[K]** known, with a reference; **[C]** computation, reproduced by `verify.py` (checks written [V n]); **[H]** conditional on a named hypothesis; **[Q]** open. All computations concern finite truncated matrices. Nothing here proves anything about hypercomputation, about the infinite-dimensional operators, or about the Birch and Swinnerton-Dyer conjecture.

---

## 1. Introduction

### 1.1 The question

Our paper [1] (rStation birch_swinnerton_dyer_4) studied Kieu's quantum adiabatic algorithm for Hilbert's tenth problem [4–8] in the $su(1,1)$ form of Sicard–Ospina–Vélez [2,3], applied to the rank side of BSD. Its Theorem C gives a lower bound on the running time that is only *linear* in the minimal canonical height $\hat h_{\min}$, and it is vacuous for every instance that can be simulated. The criticisms of Kieu's proposal [12–14] and his replies [9,10] concern the identification criterion and precision; [1] added a resource analysis. It ends with the question

> **[Q] of [1, §6].** Is the KHQA time for $D_1$ at least $\exp(c\,\hat h_{\min})$?

This is a question about a quantum algorithm rather than about the Birch and Swinnerton-Dyer conjecture itself, and the present paper is a contribution to the analysis of adiabatic quantum algorithms: its subject is the spectral gap of a family of finite-dimensional adiabatic Hamiltonians and how it scales with the size of the solution being searched for. Here we study this question through the minimum spectral gap of the interpolating Hamiltonian $H(s)=(1-s)H_I+sH_P$. The setting is the two-mode "box model" for integral points on $E:y^2=x^3+ax+b$, which is the model already used for the calibration runs of [1, §7.3]. We combine an exact perturbation theory with systematic, certified numerics.

### 1.2 Summary of results

Notation: $\Delta_{\min}$ is the minimum of $E_1-E_0$ over the whole path $s\in[0,1]$; $\Delta_c$ is the two-level gap at the *final* decoy–solution crossing $\lambda_c$ (§5.1). Rigorously $\Delta_{\min}\le$ (true gap at $\lambda_c$), and $\Delta_c$ estimates that gap; earlier crossings can make $\Delta_{\min}$ much smaller than $\Delta_c$ (§5.8).

1. **Two-level reduction with positivity (§3, Theorems 1–2 [T]).** Write $H(s)=s\,K(\lambda)$ with $\lambda=(1-s)/s$. For any finite truncation, with any number of modes and any diagonal $H_P\ge0$, the Schur complement onto $\{$decoy $d$, solution $\sigma\}$ has an off-diagonal entry equal to *minus a sum of positive walk weights*, because $K_{QQ}-E$ is an M-matrix. This gives a lower bound on the local gap by the shortest-path sum, a two-sided bound $\mathrm{gap}_F/(1+\eta)\le E_1-E_0\le \mathrm{gap}_F$, and a Combes–Thomas-type estimate $|F_{d\sigma}|\le\|x\|\|y\|\beta^{L-2}/(1-\beta)$, where $L$ is the Fock distance from $d$ to $\sigma$.
2. **A conditional scaling theorem (§4, Theorem 3 [T, conditional]).** If, on an interval $J$ of $\lambda$, two levels stay below the $Q$-spectrum, a crossing condition changes sign, and a uniform smallness condition $b\le1/2$ holds, then $\ln(1/\Delta_{\min})\ge(L-2)\ln(y_0/C)-O(\ln y_0)$. These hypotheses are **not** verified by our scan: $b\le1/2$ holds on 512 of the 1411 perturbative instances (384 of the 790 with a solution) [V 41], and the sign-change condition is not checked numerically.
3. **The final-crossing gap $\Delta_c$ (§§4–5 [C]).** The leading-order path formula reproduces the two-level value $\Delta_c$ with median error $2.7\times10^{-4}$ decades over 1411 perturbative instances [V 19]. A fit over 1016 instances gives $\ln(1/\Delta_c)=2.956\,L\ln L-0.133\,L-5.42$ ($R^2=0.991$), and the ratio $\ln(1/\Delta_c)/(L\ln L)$ tends to about $3$ for large $L$ [V 22–23]. The smallest value, $\Delta_c=10^{-1049.13}$ for $y^2=x^3+6x-43$, is recomputed by the scaled solve in `verify.py` [V 36].
4. **Certified upper bounds on $\Delta_{\min}$ (§5.5).** Forty instances, from $10^{-1}$ down to $1.4\times10^{-229}$, carry interval Sylvester-inertia certificates for the gap at $\lambda_c$, hence rigorous upper bounds on $\Delta_{\min}$ [V 15–17, 31]. For $y^2=x^3-2$ ($z=1$) $\Delta_{\min}\le5.04\times10^{-15}$, whereas a double-precision scan reports $\approx3\times10^{-7}$ [V 4, 15]; the earlier certified upper bounds of [1, §7.3] remain valid but are loose by up to $1.6\times10^{29}$ [V 27–28].
5. **Earlier crossings (§5.8 [C]).** The ground state passes every crossing on the diabatic lower envelope, not only the final one. Among the instances (boxes of at most 150 states) where both the final crossing and at least one earlier crossing are in the perturbative regime, an earlier crossing has the smaller two-level gap in 14 of 248 instances (6%) [V 40]; two such cases carry certified upper bounds far below $\Delta_c$ [V 38–39]. So $\Delta_c$ is not $\Delta_{\min}$ in general, and our fits describe $\Delta_c$ only.
6. **Heights and time (§6 [T, conditional; H: LZ]).** For an integral point $y_0\ge2^{-1/2}e^{3(\hat h-C(E))}$ (Lemma 2). Combined with Theorem 3, *any* family satisfying its uniform hypotheses has $\Delta_{\min}$ doubly exponentially small in $\hat h-C(E)$ (Corollary 4), and, assuming Landau–Zener behaviour (tested only for gaps $0.06$–$0.24$ [V 32–33]), a linear-schedule time doubly exponential in $\hat h-C(E)$ (Corollary 5). We do not exhibit a growing family that provably satisfies all hypotheses.
7. **Dependence on $z$ (§7).** In the perturbative regime $\Delta_c\propto z^L$ [V 26, 34]; no $z$-uniform statement is made. The decoy mechanism makes Kieu's occupation criterion return a false answer with confidence for practical $T$ [V 2, 6].

**Relation to [Q] (precise form, §8).** We prove a conditional implication, not an affirmative answer: in the two-mode box model with the linear schedule and fixed $z$, the uniform hypotheses of Theorem 3 imply a minimum gap doubly exponentially small in $\hat h-C(E)$, and with Landau–Zener a doubly exponential time. Whether natural families of curves satisfy those hypotheses, and the question for the eight-mode $D_1$ of [1], remain open.

### 1.3 Relation to earlier work

Small gaps caused by perturbative level crossings near the end of an adiabatic evolution are well known for NP-hard optimisation instances [17–19]. Adiabatic computation in finite dimensions is equivalent to the circuit model [15,16], and rigorous adiabatic theorems need a gap [20,21]. What is new here is (i) an exact, positivity-based two-sided control of the gap that applies to the sign structure of the $su(1,1)$ Kieu Hamiltonians, (ii) its quantitative link to Fock distances and hence to canonical heights, and (iii) certified numerics at gaps far below double precision, which correct earlier values.

### 1.4 What is not claimed

We prove no adiabatic theorem, no rigorous lower bound on the runtime of any schedule, and nothing about the infinite-dimensional Hamiltonians of [1, §5]. The box model is not $D_1$. Interval certificates concern the stated finite matrices only. We do not claim that other schedules, diabatic strategies or other $z$-protocols are subject to the same bound (§7).

---

## 2. The box model and the diabatic picture

### 2.1 Definitions [K, from 1]

Fix $a,b\in\mathbb{Z}$ with $4a^3+27b^2\ne0$ and a box $\Lambda=\{0,\dots,M_x\}\times\{0,\dots,M_y\}$. On $\ell^2(\Lambda)$ with basis $|n\rangle=|n_x,n_y\rangle$, let $K_-$ be the compression of $K_-|m\rangle=\sqrt{m(m+2)}|m-1\rangle$ in each mode. For $z_x,z_y>0$ put $B_i=K_-^{(i)}-z_i$ and

$$H_I=\sum_iB_i^{\mathsf T}B_i,\qquad H_P=\mathrm{diag}(h_n),\quad h_n=(n_y^2-n_x^3-an_x-b)^2,\qquad H(s)=(1-s)H_I+sH_P .$$

Because $K_-^{\mathsf T}K_-=\mathrm{diag}(m(m+2))$ also holds for the compression, $H_I=\mathrm{diag}(c_n)-W$, where

$$c_n=\sum_i\big(n_i(n_i+2)+z_i^2\big),\qquad W_{n,n+e_i}=W_{n+e_i,n}=z_i\sqrt{(n_i+1)(n_i+3)}>0,$$

and all other entries of $W$ vanish. So $W$ is the weighted adjacency matrix of the grid graph on $\Lambda$, with one quantum moved in one mode per edge. This is exactly the model of the reduced simulation of [1, §7.3] and of its calibration script. With $z=1$ we reproduce the calibration values: $y^2=x^3+3$, $M=6$, minimum gap $0.615$ at $s=0.849$; at $T=5$ the run ends in the decoy $|0,2\rangle$ with $P=0.631$, at $T=50$ in the solution $|1,2\rangle$ with $P=0.996$ [V 1–3].

**Scaling.** For $0<s\le1$ put $\lambda=(1-s)/s$. Then
$$H(s)=s\,K(\lambda),\qquad K(\lambda)=\mathrm{diag}\big(e_n(\lambda)\big)-\lambda W,\qquad e_n(\lambda)=h_n+\lambda c_n,$$
so $\mathrm{gap}\,H(s)=s\,\mathrm{gap}\,K(\lambda)$. Near $s=1$ we have $\lambda\to0$, and $\lambda W$ is the perturbation.

### 2.2 Diabatic lines, decoys and the crossing (Lemma 1 [T])

Suppose $h$ has a unique minimiser $\sigma$ in $\Lambda$; when $D$ has a zero in the box, this is the solution, with $h_\sigma=0$. Ignoring $W$, the levels are the lines $e_n(\lambda)$, and $\sigma$ is the diagonal ground state for $\lambda<\lambda_1$, where
$$\lambda_1=\min_{n:\,c_n<c_\sigma}\frac{h_n-h_\sigma}{c_\sigma-c_n},\qquad d=\text{the minimiser}.$$
We call $d$ the **decoy**. It is the last state on the lower envelope of the lines before $\sigma$ takes over. Typically $h_d\in\{1,4,9,\dots\}$ and $d$ lies near the origin, because $c_d<c_\sigma$. Since $c_n$ contains the constant $\sum z_i^2$, $\lambda_1$ and $d$ do not depend on $z$. *Proof.* Elementary: the lower envelope of finitely many lines. $\square$

For $y^2=x^3-2$, $\sigma=(3,5)$, $d=(1,0)$, $h_d=1$ and $\lambda_1=1/47$, so $s_1=47/48=0.97917$. The exact crossing is at $s_c=0.9791790$ [V 4]. The crossing is narrow in $s$: its width $\Delta/\kappa$, where $\kappa=(h_d-h_\sigma)+(c_\sigma-c_d)$ is the slope of the diabatic separation, is $1.0\times10^{-16}$, which is below the double-precision spacing $1.1\times10^{-16}$ of numbers near $0.979$ [V 5]. A double-precision minimiser over $s$ therefore cannot land inside the crossing. It returns values near $10^{-7}$, whatever its tolerance [V 4]. This is the origin of the value $3\times10^{-7}$ in the calibration and of the bounds in [1, §7.3].

**Earlier crossings.** Lemma 1 selects the *last* crossing on the lower envelope of the lines $e_n(\lambda)$. Going from $\lambda=\infty$ ($s=0$) to $\lambda=0$ ($s=1$), the diagonal ground state passes through a whole chain of envelope states, ending with $d$ and then $\sigma$. Each step of the chain is an avoided crossing, and any of them can have a smaller gap than the final one. Theorems 1–2 apply to each step (with $\sigma$ replaced by the later state of the pair); §5.8 reports all of them.

---

## 3. Exact two-level reduction with positivity

Let $\Lambda$ be any finite set of multi-indices (any number of modes), $K=\mathrm{diag}(e_n)-\lambda W$ with $\lambda>0$, $W\ge0$ entrywise, symmetric, and supported on the edges of a graph $\mathcal G$ on $\Lambda$. Fix two distinct sites $d,\sigma$. Let $P$ be the coordinate projection onto $\mathrm{span}\{|d\rangle,|\sigma\rangle\}$, $Q=1-P$, $D_Q=\mathrm{diag}(e_k)_{k\in Q}$, and $\mu_Q=\lambda_{\min}(K_{QQ})$. For $E<\mu_Q$ define the Schur complement (Feshbach map)
$$F(E)=K_{PP}-K_{PQ}(K_{QQ}-E)^{-1}K_{QP}\in\mathbb{R}^{2\times2},$$
and let $f_-(E)\le f_+(E)$ be its eigenvalues and $\mathrm{gap}_F(E)=f_+-f_-=\sqrt{(F_{dd}-F_{\sigma\sigma})^2+4F_{d\sigma}^2}$.

**Theorem 1 (positive walk expansion and two-sided gap bounds) [T].** Let $E<\mu_Q$.

1. $e_k-E\ge\mu_Q-E>0$ for $k\in Q$. The matrix $T(E)=(D_Q-E)^{-1/2}\lambda W_{QQ}(D_Q-E)^{-1/2}$ is entrywise $\ge0$ with spectral radius $\beta(E)=\lambda_{\max}(T)<1$, and
$$(K_{QQ}-E)^{-1}=\sum_{j\ge0}(D_Q-E)^{-1/2}T^j(D_Q-E)^{-1/2}\ \ge0\quad\text{entrywise.}$$
2. Consequently
$$F_{d\sigma}(E)=-\lambda W_{d\sigma}-\sum_{\gamma}\omega_\gamma(E),\qquad \omega_\gamma(E)=\frac{\prod_{j=1}^{m}\lambda W_{k_{j-1}k_j}}{\prod_{j=1}^{m-1}(e_{k_j}-E)}>0,$$
where the sum runs over all walks $\gamma=(d=k_0,k_1,\dots,k_m=\sigma)$ in $\mathcal G$ with $m\ge2$ and $k_1,\dots,k_{m-1}\in Q$. In particular $F_{d\sigma}\le0$ and, if $L=\mathrm{dist}_{\mathcal G}(d,\sigma)\ge2$,
$$|F_{d\sigma}(E)|\ \ge\ t_L(E):=\sum_{|\gamma|=L}\omega_\gamma(E)\qquad\text{(shortest paths only).}$$
3. $F'(E)=-K_{PQ}(K_{QQ}-E)^{-2}K_{QP}\preceq0$. Hence $f_\pm$ are nonincreasing, and on any interval $I$ they are Lipschitz with constant $\eta(I)=\sup_I\|F'\|$.
4. $K$ has at most two eigenvalues below $\mu_Q$. If it has two, $E_0<E_1<\mu_Q$, then $E_0=f_-(E_0)$, $E_1=f_+(E_1)$, and with $\eta=\eta([E_0,E_1])$
$$\frac{\mathrm{gap}_F(E_0)}{1+\eta}\ \le\ E_1-E_0\ \le\ \mathrm{gap}_F(E_0).$$
In particular $E_1-E_0\ge2t_L(E_0)/(1+\eta)$, and if $F_{dd}(E_0)=F_{\sigma\sigma}(E_0)$, then $E_1-E_0\le2|F_{d\sigma}(E_0)|$.

*Proof.* (1) By Rayleigh's principle $e_k=\langle k|K_{QQ}|k\rangle\ge\mu_Q>E$. Write $K_{QQ}-E=(D_Q-E)^{1/2}(1-T)(D_Q-E)^{1/2}$. The left side is positive definite, so $1-T$ is too, i.e. $\lambda_{\max}(T)<1$. Since $T\ge0$, Perron–Frobenius [K; 34, Ch. 2] says its spectral radius is the eigenvalue $\lambda_{\max}(T)$, so $\rho(T)<1$ and the Neumann series converges with nonnegative terms. (2) Expand the $(d,\sigma)$ entry of $K_{PQ}(K_{QQ}-E)^{-1}K_{QP}$ using (1); $K_{Qd}=-\lambda W_{Qd}$. The $j$-th term collects the walks with $j+2$ edges. A walk from $d$ to $\sigma$ has at least $L$ edges, and all weights are positive. (3) Differentiate the resolvent. Weyl's monotonicity and perturbation inequalities [21] give the claims about $f_\pm$. (4) $K_{QQ}$ is a compression of $K$ of codimension 2, so by Cauchy interlacing $\lambda_3(K)\ge\lambda_1(K_{QQ})=\mu_Q$. For $E<\mu_Q$, the Schur determinant formula $\det(K-E)=\det(K_{QQ}-E)\det(F(E)-E)$ shows that $E\in\mathrm{spec}K$ iff $E$ is a fixed point of $f_-$ or $f_+$. Each $f_\pm(E)-E$ is strictly decreasing, so each has at most one fixed point. If $E_0$ were the fixed point of $f_+$ and $E_1$ that of $f_-$, then $f_+(E_0)=E_0<E_1=f_-(E_1)\le f_-(E_0)\le f_+(E_0)$, a contradiction. Then $E_1-E_0=f_+(E_1)-f_-(E_0)\le f_+(E_0)-f_-(E_0)$, because $f_+$ is nonincreasing. Also $f_+(E_1)\ge f_+(E_0)-\eta(E_1-E_0)$, which gives the lower bound. Finally $\mathrm{gap}_F\ge2|F_{d\sigma}|$, with equality when $F_{dd}=F_{\sigma\sigma}$. $\square$

**Corollary 1 (minimum gap) [T].** Let $J=[\lambda_-,\lambda_+]$ be an interval on which (4) holds for every $\lambda$. Then
$$\min_{\lambda\in J}\ s\,(E_1-E_0)\ \ge\ \min_{\lambda\in J}\frac{2s\,t_L(E_0(\lambda),\lambda)}{1+\eta(\lambda)} .$$
If moreover $g(\lambda)=F_{dd}(E_0(\lambda))-F_{\sigma\sigma}(E_0(\lambda))$ changes sign on $J$ (it is continuous), there is $\lambda_c\in J$ with $\Delta_{\min}\le s_c\,(E_1-E_0)(\lambda_c)\le2s_c|F_{d\sigma}(E_0(\lambda_c))|$, where $s_c=1/(1+\lambda_c)$.

All four parts, and Theorem 2 below, are checked on the dense matrices of $y^2=x^3-11$ [V 9–14].

**Remarks.** (i) The positivity uses only $z_i>0$ and the sign pattern of $K$. It is the same structure that makes the ground state of $H(s)$ positive in [1, Prop. B3]. Because no walk weights can cancel, the shortest-path term is a *lower bound* and not merely an approximation. (ii) Everything is computable with sign-definite arithmetic. An LU factorisation of the M-matrix $K_{QQ}-E$ without pivoting has nonpositive off-diagonal factors, and the triangular solves then only add nonnegative numbers. The computed $F_{d\sigma}$ therefore keeps *relative* accuracy even when it is $10^{-300}$ while $\|K\|\sim10^{8}$. This is why the two-level values agree with 40–263-digit computations to within $2\times10^{-9}$ decades for every certified gap below $10^{-20}$ [V 31]. Beyond the double-precision range we use a diagonal similarity scaling (§5.1).

**Theorem 2 (exponential decay in the Fock distance; Combes–Thomas type) [T].** In the setting of Theorem 1 with $E<\mu_Q$ and $L\ge2$, put $x_k=\lambda W_{kd}/\sqrt{e_k-E}$ and $y_k=\lambda W_{k\sigma}/\sqrt{e_k-E}$ for $k\in Q$. Then
$$|F_{d\sigma}(E)+\lambda W_{d\sigma}|\ \le\ \|x\|\,\|y\|\,\frac{\beta(E)^{L-2}}{1-\beta(E)} .$$
If $\gamma\le\min_{k\in Q}(e_k-E)$, every site has at most $r$ neighbours, and $\lambda W\le\lambda\bar w$ entrywise, then $\beta\le r\lambda\bar w/\gamma$ and $\|x\|,\|y\|\le\sqrt r\,\lambda\bar w/\sqrt\gamma$.

*Proof.* By Theorem 1(1), $F_{d\sigma}+\lambda W_{d\sigma}=-\sum_jx^{\mathsf T}T^jy$. The vector $x$ is supported on neighbours of $d$ and $y$ on neighbours of $\sigma$. $T$ connects only adjacent sites, so $(T^j)_{ab}=0$ when $\mathrm{dist}(a,b)>j$, and $\mathrm{dist}(a,b)\ge L-2$. Hence the sum starts at $j=L-2$, and $|x^{\mathsf T}T^jy|\le\|x\|\|y\|\beta^j$. For a nonnegative symmetric matrix, $\lambda_{\max}$ is at most the maximal row sum. $\square$

In the box model ($r=4$, $\bar w=\max_iz_i\sqrt{M_i(M_i+2)}$) the bound holds, with $\beta<1$, for every one of the 1142 perturbative instances with $L\ge2$ [V 21]. Its exponent captures about two thirds of the true exponent (median $\log_{10}$ bound $/\log_{10}$ gap $=0.70$).

---

## 4. Leading-order asymptotics in the box model

### 4.1 The leading-order formula

At the final crossing, Theorem 1 gives the local gap within $[s_c\,\mathrm{gap}_F(E_0)/(1+\eta),\,s_c\,\mathrm{gap}_F(E_0)]$ with $\eta=\sup_{[E_0,E_1]}\|F'\|$, and we write $\Delta_c$ for the two-level estimator of §5.1 (which is not itself a bound). Replacing $F_{d\sigma}$ by its shortest-path part gives the explicit Brillouin–Wigner/Schrieffer–Wolff path formula, which in the context of adiabatic optimisation is equation (6) of Amin–Choi [K; 18] (see also [22,23])
$$\boxed{\ \Delta_{c}\ \approx\ 2s_c\sum_{\gamma:\,d\to\sigma,\ |\gamma|=L}\ \frac{\prod_{e\in\gamma}\lambda_cz_{i(e)}\sqrt{(m_e+1)(m_e+3)}}{\prod_{k\in\gamma^\circ}\big(h_k+\lambda_cc_k-E_c\big)}\ }$$
The sum runs over the $\binom{L}{|x_\sigma-x_d|}$ monotone lattice paths; $m_e$ is the lower occupation on edge $e$ and $\gamma^\circ$ the set of interior vertices. $(\lambda_c,E_c)$ is the crossing. It can be taken from Lemma 1 ($\lambda_1$, $E=e_d(\lambda_1)$, "first order") or from the explicit second-order Brillouin–Wigner equations $E=e_n+\sum_{k\sim n,k\notin P}(\lambda W_{nk})^2/(E-e_k)$ for $n=d,\sigma$ ("second order"). The second-order version needs no matrix inversion. It reproduces the exact two-level gap with median error $2.6\times10^{-4}$ decades and 99th percentile $0.032$ decades over 1411 curves [V 20]; the first-order version is within $0.07$ decades at the 99th percentile. The path sum is evaluated in $O(L^2)$ operations by dynamic programming over the rectangle spanned by $d$ and $\sigma$ (in log-domain).

### 4.2 Why $3L\ln L$ (heuristic [C])

Take $y_0\gg x_0$ (so $L\approx y_0$, since $y_0\sim x_0^{3/2}$) and $d$ near the origin. Then:

* $\lambda_c\approx h_d/(c_\sigma-c_d)\approx h_d/y_0^2$. The data give $\lambda_c(c_\sigma-c_d)/h_d\in[0.30,1.05]$ with median $0.999$.
* The edge factors along a path give $\prod\sqrt{(m+1)(m+3)}\approx y_0!\,x_0!$.
* The energy denominators are $h_k\approx(y^2-x^3-ax-b)^2$. A monotone path moves in unit steps, so even the best path has $|y^2-f(x)|$ of the order of the local step $2y$, and $\prod h_k\approx(y_0!)^2e^{O(L)}$.

Hence $\ln(1/\Delta)\approx2L\ln y_0+2\ln y_0!-\ln y_0!+O(L)=3L\ln L+O(L)$. The number of paths is $\le2^L$ and only shifts the $O(L)$ term. Larger $h_d$ makes $\lambda_c$ larger and the suppression weaker: for $8\le L\le20$ the median of $\log_{10}(1/\Delta)/(L\log_{10}L)$ is $3.12,2.61,2.34,2.11$ for $h_d=1,4,9,16$.

### 4.3 A rigorous version (Theorem 3 [T])

**Theorem 3.** Consider the two-mode box model with $z_x=z_y=z$, $M=\max(M_x,M_y)$ and unique zero $\sigma=(x_0,y_0)$ of $h$. Suppose there is an interval $J=[\lambda_-,\lambda_+]$ such that
**(H1$_J$)** for every $\lambda\in J$, $K(\lambda)$ has two eigenvalues $E_0<E_1<\mu_Q$, and **(H2$_J$)** $g(\lambda)=F_{dd}(E_0(\lambda))-F_{\sigma\sigma}(E_0(\lambda))$ changes sign on $J$.
Let $\lambda_c\in J$ be a zero of $g$ (it exists by continuity), so that (H2) $F_{dd}(E_0)=F_{\sigma\sigma}(E_0)$ holds at $\lambda_c$. Put $\gamma=\min_{\lambda\in J}(\mu_Q-E_1)>0$, $\bar w=z\sqrt{M(M+2)}$, $b=4\lambda_c\bar w/\gamma$, and assume $b\le1/2$. Then
$$\Delta_{\min}\le\frac{8s_c\lambda_c^2\bar w^2}{\gamma}\cdot\frac{b^{L-2}}{1-b},\qquad \lambda_c\le\frac{h_d+S_{\sigma\sigma}}{c_\sigma-c_d},\quad S_{\sigma\sigma}\le\frac{4\lambda_c^2\bar w^2}{\gamma(1-b)}=\frac{\gamma b^2}{4(1-b)}\le\frac{\gamma b^2}{2} .$$
Consequently, if $h_d\le H_0$, $\gamma\ge\gamma_0$, $x_d+y_d\le D_0$ and $z\le z_0$ along a family of instances with box $M=y_0+O(1)\ge x_0+O(1)$ and $y_0\to\infty$, then $b\le C/y_0$ for large $y_0$, with $C=8z_0H_0/\gamma_0$, and
$$\ln\frac1{\Delta_{\min}}\ \ge\ (L-2)\ln\frac{y_0}{C}-O(\ln y_0),\qquad L\ge x_0+y_0-D_0 .$$

*Proof.* Corollary 1 under (H1$_J$)–(H2$_J$) gives, at the zero $\lambda_c$ of $g$, $\Delta_{\min}\le2s_c|F_{d\sigma}(E_0)|$. Apply Theorem 2 at $E=E_0$ with $r=4$: since $\mu_Q\le e_k$ for $k\in Q$ and $E_0\le E_1$, we have $e_k-E_0\ge\gamma$, so $\beta\le b$ and $\|x\|\|y\|\le4\lambda_c^2\bar w^2/\gamma$. For the bound on $\lambda_c$: (H2) and $F_{nn}=e_n-S_{nn}$ with $S_{nn}\ge0$ give $e_d-S_{dd}=e_\sigma-S_{\sigma\sigma}$, so $\lambda_c(c_\sigma-c_d)=h_d-h_\sigma-S_{dd}+S_{\sigma\sigma}\le h_d+S_{\sigma\sigma}$. The same walk argument gives $S_{\sigma\sigma}=y^{\mathsf T}(1-T)^{-1}y\le\|y\|^2/(1-b)$. For the asymptotic form use $\bar w\le z(M+1)$ and the bound on $\lambda_c$: $b\le\frac{4z(M+1)}{\gamma(c_\sigma-c_d)}\big(h_d+\tfrac12\gamma b^2\big)\le\frac{4z(M+1)h_d}{\gamma(c_\sigma-c_d)}+\frac{2z(M+1)}{c_\sigma-c_d}\,b^2$. Here $c_\sigma-c_d\ge y_0^2-O(1)$ and $M+1=y_0+O(1)$, so the second term is at most $b/2$ for large $y_0$ (since $b\le1/2$). Hence $b\le\frac{8z(M+1)h_d}{\gamma(c_\sigma-c_d)}\le\frac{8z_0H_0}{\gamma_0y_0}(1+o(1))$. Shortest paths have length $L=|x_0-x_d|+|y_0-y_d|\ge x_0+y_0-D_0$. Finally $\ln(8s_c\lambda_c^2\bar w^2/(\gamma(1-b)))=O(\ln y_0)$. $\square$

Theorem 3 gives the coefficient $1$ in front of $L\ln L$; the data and §4.2 suggest $3$. **Scope.** The hypotheses are not verified by the scan, and the theorem is used here only as a conditional statement. (H1$_J$) holds at the computed crossing for the 1411 perturbative instances by construction of the class, but not uniformly on an interval. (H2$_J$) concerns $F$ at the true ground energy $E_0$, whereas our crossing solver equates the two *diabatic* fixed points $E=F_{dd}(E)=F_{\sigma\sigma}(E)$; with nonzero coupling these differ (e.g. for $y^2=x^3-5x+9$ the residual $F_{dd}(E_0)-F_{\sigma\sigma}(E_0)$ at the computed $\lambda_c$ is $\approx3\times10^{-4}$), so we do not identify the computed crossing with the $\lambda_c$ of the theorem. The smallness condition $b\le1/2$, with $b=4\lambda_c z\sqrt{M(M+2)}/(\mu_Q-E_1)$ evaluated at the computed crossing, holds for only 512 of 1411 instances (384 of 790 with a solution) [V 41]; e.g. $b\approx1.02$ for $y^2=x^3-11$ in the $6\times7$ box, although the actual $\beta\approx0.063$ is small. Theorem 3 also assumes a unique zero of $h$ in the box, which excludes the 621 instances without a solution. Empirically $\beta y_0$ *decreases* with $y_0$: the median is $0.28$ for $y_0<10$, $0.10$ for $10\le y_0<30$, $0.032$ for $30\le y_0<60$, and $0.021$ for $y_0\ge60$. The minimal $\gamma$ over the perturbative class is $2.2\times10^{-3}$ (a near-degenerate third diabatic state), with median $7.8$. The crude bound $\bar w\propto M$ is an artefact: the actual $\beta$ does not grow with the box (§5.4).

---

## 5. Numerics [C]

### 5.1 Methods

For each curve we find all integral points with $x,y\ge0$ and $x\le3000$. We take $\sigma$ to be the one with the smallest $c_\sigma$, and the box $M_x=x_0+2$, $M_y=y_0+2$, i.e. $(X+3)\times(Y+3)$ as in [1, §7.3]. Curves with another solution in the box (degenerate final ground space, cf. [1, Prop. B3(3)]) are excluded, and so are boxes with more than 4000 states. Curves without such points use the box $7\times13$ and $\sigma=\arg\min h$ when that minimiser is unique. Then:

1. $d$ and $\lambda_1$ come from Lemma 1.
2. The crossing $\lambda_c$ is defined by equality of the *diabatic* fixed points $E=F_{dd}(E)$ and $E=F_{\sigma\sigma}(E)$, found by Newton iteration ($F'$ is available) and an Illinois secant in $\lambda$.
3. We report the **final-crossing gap** $\Delta_c=2s_c|F_{d\sigma}|/(1+\bar m)$, with $\bar m=\tfrac12\mathrm{tr}(-F')$. The pointwise interval $[\,2s_c|F_{d\sigma}|/(1+\eta(E_c)),\,2s_c|F_{d\sigma}|\,]$, with $\eta(E_c)=\|F'(E_c)\|$ at the diabatic crossing energy, is **not** the bracket of Theorem 1 and is not a guarantee: among the 520 perturbative instances whose gap ($>10^{-5}$) is resolvable by dense diagonalisation, its lower end exceeds the true gap in 6 cases, all with $L=1$ (e.g. $y^2=x^3+11x+49$, box $3\times10$: lower end $13.434$, true gap $13.330$, certified in [13.3275, 13.3328] by interval inertia; there $\eta(E_c)=0.094$ but $\|F'(E_1)\|=0.642$) [V 42–43].

**Rigorous form of the bracket.** Theorem 1(4) needs $E_0=f_-(E_0)$, $E_1=f_+(E_1)$ and $\eta=\sup_{E\in[E_0,E_1]}\|F'(E)\|$. Since $F'(E)=-K_{PQ}(K_{QQ}-E)^{-2}K_{QP}$ and $(K_{QQ}-E)^{-2}$ is Loewner-nondecreasing in $E<\mu_Q$ (all resolvents are functions of the same matrix), $\|F'(E)\|$ is nondecreasing and $\eta=\|F'(E_1)\|$. We computed $E_0,E_1$ by Newton iteration on the fixed-point equations, $\eta=\|F'(E_1)\|$ and $s_c\,\mathrm{gap}_F(E_0)$ for every perturbative instance with $|F_{d\sigma}|>10^{-200}$ (1314 of 1411; data `brackets.json`). This bracket contains the dense gap in all 520 resolvable instances [V 43]. For $L\ge3$, $\|F'(E_1)\|=\eta(E_c)$ to relative $10^{-12}$ (median), with maximum $0.096$, so the classification below is unaffected there; $\|F'(E_1)\|<0.1$ holds for 1224 of the 1314 instances. The bracket is still a floating-point computation, not an interval certificate; certificates are in §5.5.
$\Delta_c$ estimates the local gap near $\lambda_c$: it is not the minimum over $s$ of the gap even locally (for $y^2=x^3-5x+9$, $\Delta_c=0.0607923$, the gap at the computed $\lambda_c$ is $0.0607934$, and the local minimum, at a slightly shifted $\lambda$, is $0.0603185$), and earlier crossings may be smaller still (§5.8). Every statement below about fits and scaling concerns $\Delta_c$.
4. The **perturbative class** is the set of instances with $\mu_Q>E_c+|F_{d\sigma}|$ (checked by dense or shift-invert eigenvalues) and $\eta(E_c)<0.1$. This is a numerical classification, kept so that the data set is fixed; it does not by itself guarantee a bracket width (see above).
5. For $|F_{d\sigma}|<10^{-250}$ (where $F_{d\sigma}$ underflows in double precision) we solve the similar system $S^{-1}(K_{QQ}-E)S$ with $S=\mathrm{diag}(\rho^{\mathrm{dist}(n,d)})$, where $\rho$ is the per-hop factor of the path sum. The result is returned as a logarithm. The scaled matrix is still an M-matrix. This solver is part of `verify.py` (`logF12_scaled`); for the deepest instance the result is independent of $\rho$ to $10^{-9}$ decades and agrees with the path sum to $4\times10^{-10}$ decades [V 36], and at $1.3\times10^{-229}$ it agrees with the 263-digit certified value to $10^{-8}$ decades [V 37].

**Interval certification.** At $\lambda_c$, given as an exact binary number, we compute approximations $\tilde E_0,\tilde E_1$ to 40–263 digits with a banded high-precision Schur complement. We then count the eigenvalues of $K(\lambda_c)$ below the four points $\tilde E_0\mp\epsilon$, $\tilde E_1\mp\epsilon$, with $\epsilon=(\tilde E_1-\tilde E_0)/50$, by an interval $LDL^{\mathsf T}$ factorisation (Sylvester's law of inertia, mpmath interval arithmetic [31], with square roots enclosed; cf. [33]). The counts $[0,1,1,2]$ prove that the true eigenvalues satisfy $|E_i-\tilde E_i|<\epsilon$, hence $E_1-E_0\in(\tilde E_1-\tilde E_0-2\epsilon,\ \tilde E_1-\tilde E_0+2\epsilon)$ at that $\lambda_c$. Multiplying by $s_c$, also enclosed, gives a **rigorous upper bound on the minimum gap of the truncated path** [V 15–17, 28, 31]. No rigorous lower bound on the minimum over all $s$ is claimed; Corollary 1 gives one under its hypotheses.

### 5.2 Coverage

Of $25\times121=3025$ pairs $(a,b)$, 5 are singular, 85 have a degenerate box, 83 need a box with more than 4000 states, and 578 have no crossing. Of these 578, 551 have a degenerate minimum of $h$ in the $7\times13$ box, and 27 have $\sigma$ itself at the bottom of the diabatic envelope. That leaves **2274 analysed curves** (1194 with a solution, 1080 without); **1411** of them lie in the perturbative class (790 with, 621 without a solution) [V 18]. Of the 863 non-perturbative instances, 696 have $L\le3$, and 88% of those have $\Delta>10^{-2}$; there the two-level reduction is not appropriate. They are excluded from the fits.

### 5.3 Gap versus Fock distance

**Table 1** [C]. Representative perturbative instances with a solution: for each $L$, the instance with the median gap. Here $\log\Delta$ means $\log_{10}\Delta_c$, the two-level value at the final crossing, PT is the leading-order formula at the crossing, Thm 2 is the rigorous bound of Theorem 2, and $\hat h$ is the canonical height of $\sigma$ (normalised as $\hat h\approx\tfrac12h_x$, computed by 7 doublings).

| $L$ | #curves | $(a,b)$ | $\sigma$ | $d$ | $h_d$ | $s_c$ | $\log_{10}\Delta$ | PT | Thm 2 | $\beta$ | $\hat h(\sigma)$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 65 | (4,33) | (2,7) | (1,6) | 4 | 0.8343 | −1.67 | −1.67 | −1.08 | 0.099 | 0.635 |
| 3 | 48 | (−8,22) | (3,5) | (1,4) | 1 | 0.9585 | −4.18 | −4.18 | −3.68 | 0.030 | 0.784 |
| 5 | 75 | (0,37) | (3,8) | (0,6) | 1 | 0.9792 | −10.43 | −10.43 | −8.75 | 0.012 | 0.911 |
| 9 | 28 | (3,24) | (4,10) | (0,5) | 1 | 0.9909 | −24.61 | −24.61 | −19.72 | 0.0053 | 0.940 |
| 11 | 25 | (2,34) | (5,13) | (1,6) | 1 | 0.9944 | −35.01 | −35.01 | −26.82 | 0.0030 | 1.020 |
| 15 | 5 | (10,−6) | (5,13) | (1,2) | 1 | 0.9955 | −49.02 | −49.02 | −38.85 | 0.0022 | 0.967 |
| 20 | 5 | (8,42) | (7,21) | (1,7) | 4 | 0.9917 | −66.76 | −66.76 | −35.70 | 0.017 | 1.147 |
| 30 | 2 | (9,−8) | (8,24) | (1,1) | 1 | 0.9986 | −123.98 | −123.98 | −91.02 | 8.6e−4 | 0.861 |
| 40 | 3 | (1,27) | (11,37) | (2,6) | 1 | 0.9993 | −197.36 | −197.36 | −134.95 | 4.1e−4 | 1.112 |
| 60 | 1 | (−5,30) | (14,52) | (1,5) | 1 | 0.9997 | −323.75 | −323.75 | −232.50 | 1.3e−4 | 1.382 |
| 80 | 3 | (−7,−33) | (17,69) | (4,2) | 1 | 0.9998 | −465.06 | −465.06 | −329.63 | 7.3e−5 | 1.304 |
| 126 | 2 | (−12,−10) | (23,109) | (4,2) | 4 | 0.9997 | −743.99 | −743.99 | −515.96 | 7.8e−5 | 1.607 |
| 155 | 1 | (6,−43) | (26,133) | (3,1) | 1 | 0.9999 | −1049.13 | −1049.13 | −675.95 | 4.3e−5 | 1.496 |

The last row is the curve $y^2=x^3+6x-43$, whose smallest non-negative integral point $(26,133)$ has canonical height only $1.50$. Its final-crossing gap is $\Delta_c=10^{-1049.13}$, recomputed from scratch by the scaled solve [V 24, 36].

**Fit** [V 22]. Over the 1016 perturbative instances with $L\ge3$:
$$\ln(1/\Delta_c)=2.956\,L\ln L-0.133\,L-5.42\qquad(R^2=0.9906).$$
A purely linear fit $\ln(1/\Delta)=13.7L-66.9$ has $R^2=0.982$ and leaves curvature. The median of $\ln(1/\Delta)/(L\ln L)$ is $2.57$ ($3\le L<6$), $2.22$ ($6\le L<10$), $2.70$ ($10\le L<20$), $2.88$ ($20\le L<40$), $2.99$ ($40\le L<80$) and $3.04$ ($L\ge80$) [V 23], approaching the predicted $3$.

**PT versus exact** [V 19]. Over all 1411 instances, $|\log_{10}(\text{PT}/\Delta)|$ has median $2.7\times10^{-4}$, 90th percentile $0.0096$, 99th percentile $0.032$ and maximum $0.22$. The largest deviations occur when a third diabatic state is nearly degenerate ($\gamma$ small) or when $\eta$ approaches $0.1$. A random subset recomputed from scratch reproduces the stored values [V 25].

### 5.4 Truncation stability

For $y^2=x^3-2$ the two-level gap is $4.8452527302\times10^{-15}$ in the boxes $5\times8$, $9\times9$, $12\times14$ and $15\times17$, identical to ten digits [V 7]. The $z$ study of §7 uses boxes enlarged by 4 in each direction. In the perturbative regime the gaps there agree with the scan boxes; e.g. for $y^2=x^3-11$ the gap at $z=1$ is $1.2612\times10^{-6}$ in both boxes $6\times7$ and $10\times11$ [V 8]. Far states have huge $h$ and enter only through denominators. This is why the Brillouin–Wigner expansion converges fast and the box size is irrelevant once it contains $d$, $\sigma$ and a margin.

### 5.5 Certified enclosures

**Table 2** [C]. A selection of the 40 interval certificates (all at $z=1$ unless stated). "upper" is the rigorous upper bound on the minimum gap of the truncated path; "two-level" is the double-precision value. The $z=2$ row is [V 28] and is not among the 40.

| curve | box | $L$ | digits | counts | upper | two-level |
|---|---|---|---|---|---|---|
| $y^2=x^3-11$ | $6\times7$ | 5 | 40 | [0,1,1,2] | $1.312\times10^{-6}$ | $1.261\times10^{-6}$ |
| $y^2=x^3-2$ | $6\times8$ | 7 | 49 | [0,1,1,2] | $5.039\times10^{-15}$ | $4.845\times10^{-15}$ |
| $y^2=x^3-28$ | $7\times9$ | 7 | 53 | [0,1,1,2] | $3.982\times10^{-19}$ | $3.829\times10^{-19}$ |
| $y^2=x^3-4x-3$ | $7\times13$ | 15 | 67 | [0,1,1,2] | $1.249\times10^{-33}$ | $1.201\times10^{-33}$ |
| $y^2=x^3-47$ | $9\times16$ | 11 | 74 | [0,1,1,2] | $3.691\times10^{-40}$ | $3.549\times10^{-40}$ |
| $y^2=x^3-47$, $z=2$ | $9\times16$ | 11 | 75 | [0,1,1,2] | $7.56\times10^{-37}$ | $7.27\times10^{-37}$ |
| $y^2=x^3+x+50$ | $10\times23$ | 20 | 110 | [0,1,1,2] | $2.885\times10^{-76}$ | $2.774\times10^{-76}$ |
| $y^2=x^3+9x-55$ | $11\times26$ | 28 | 155 | [0,1,1,2] | $2.975\times10^{-121}$ | $2.861\times10^{-121}$ |
| $y^2=x^3-4x-17$ | $12\times29$ | 32 | 157 | [0,1,1,2] | $1.074\times10^{-123}$ | $1.032\times10^{-123}$ |
| $y^2=x^3+9x-8$ | $11\times27$ | 30 | 158 | [0,1,1,2] | $1.100\times10^{-124}$ | $1.058\times10^{-124}$ |
| $y^2=x^3-9x-20$ | $15\times43$ | 45 | 262 | [0,1,1,2] | $4.147\times10^{-228}$ | $3.99\times10^{-228}$ |
| $y^2=x^3+10x+3$ | $14\times41$ | 47 | 263 | [0,1,1,2] | $1.381\times10^{-229}$ | $1.33\times10^{-229}$ |

**Regeneration.** `verify.py` recomputes three certificates and the $z=2$ one from scratch by default [V 15–17, 28]; for the remaining ones [V 31] only checks the stored records. `python3 verify.py --regen-cert` regenerates all 40 (or `--regen-cert a b` one curve), from minutes to hours each.

The factor $\approx1.04$ between "upper" and "two-level" is the chosen bracket width $1+2/50$; it can be made arbitrarily close to $1$. Across all 40 certificates the two-level double-precision value agrees with the high-precision eigenvalue difference to $<10^{-3}$ decades, and to $<10^{-8}$ decades for every gap below $10^{-20}$ [V 31]. The residual at larger gaps is the $O(\eta^2)$ difference between $E_1-E_0$ and $2|F_{d\sigma}|/(1+\bar m)$.

### 5.6 Correction to the gap table of [1, §7.3]

[1] used $z=2$ and the same boxes. **Table 3** [C] lists its certified upper bounds next to the two-level values [V 27, 28]:

| $k$ in $y^2=x^3+k$ | −7 | −26 | −11 | −2 | −28 | −15 | −61 | −47 |
|---|---|---|---|---|---|---|---|---|
| solution | (2,1) | (3,1) | (3,4) | (3,5) | (4,6) | (4,7) | (5,8) | (6,13) |
| $L$ | 1 | 1 | 5 | 7 | 7 | 5 | 7 | 11 |
| [1]: min gap $\le$ | 0.8768 | 0.8775 | $4.206\times10^{-5}$ | $3.180\times10^{-7}$ | $3.837\times10^{-7}$ | $8.051\times10^{-7}$ | $5.463\times10^{-7}$ | $1.182\times10^{-7}$ |
| this paper | 0.8767 | 0.8775 | $4.205\times10^{-5}$ | $6.119\times10^{-13}$ | $4.892\times10^{-17}$ | $6.215\times10^{-7}$ | $1.249\times10^{-20}$ | $7.266\times10^{-37}$ |

For $L=1$ the dense value is reliable. For $y^2=x^3-11$ it agrees with the two-level value, but for the four $L\ge7$ entries the earlier bounds are loose by factors between $5\times10^5$ and $1.6\times10^{29}$. The earlier statement "these are certified upper bounds; no lower bound is claimed" remains correct as stated.

### 5.7 Dynamics: decoys and Landau–Zener

**Decoy outcome.** For $y^2=x^3-2$ (box $9\times9$, $z=1$), runs with $T=50$ and $T=1000$ end in the decoy $|1,0\rangle$ with $P=0.99980$ and $0.99994$. The solution has $P(\sigma)<10^{-5}$ [V 6]. The criterion "$P>1/2$ identifies the ground state of $H_P$" then asserts that $\min H_P=h_d=1$, i.e. that the box contains no solution, and it does so with confidence $>0.999$. Since $\Delta_c=4.8\times10^{-15}$ (and $\Delta_{\min}\le5.04\times10^{-15}$ is certified), the Landau–Zener time at which the success probability reaches $1/2$ is $T_{1/2}=2\kappa\ln2/(\pi\Delta^2)\approx9\times10^{29}$, with $\kappa=48$.

**Landau–Zener check.** In a two-level crossing swept at rate $\kappa/T$ with minimum gap $\Delta$, the probability of following the adiabatic branch, i.e. of ending in $\sigma$, is $1-\exp(-\pi\Delta^2T/(2\kappa))$ [K; 24,25,26]. We integrated the full box dynamics (exact eigendecompositions at step midpoints; step halving changes $P$ by $<3\times10^{-5}$) for four curves with $\Delta=0.061$–$0.239$, at $T=T_{1/2}\cdot\{\tfrac18,\tfrac14,\tfrac12,1,2,4\}$:

| curve | $\Delta$ | $\kappa$ | $T_{1/2}$ | $P(\sigma)$ at $T_{1/2}/4$ | at $T_{1/2}$ | at $4T_{1/2}$ |
|---|---|---|---|---|---|---|
| $y^2=x^3+2x+6$ | 0.2393 | 14 | 107.9 | 0.207 (LZ 0.159) | 0.476 (0.5) | 0.927 (0.938) |
| $y^2=x^3+5x+19$ | 0.2117 | 23 | 226.4 | 0.227 (0.159) | 0.477 (0.5) | 0.933 (0.938) |
| $y^2=x^3-2x+12$ | 0.1077 | 18 | 685.2 | 0.155 (0.159) | 0.486 (0.5) | 0.931 (0.938) |
| $y^2=x^3-5x+9$ | 0.0608 | 5 | 597.0 | 0.140 (0.159) | 0.453 (0.5) | 0.911 (0.938) |

Agreement is within $0.05$ for $T\ge T_{1/2}$ [V 32, 33]. The deviations at short $T$ come from non-adiabatic population of other levels, not from the crossing. For the tiny gaps of Table 1 the dynamics cannot be integrated. There, the statement "time $\gtrsim\kappa/\Delta^2$" is the standard two-level Landau–Zener extrapolation, which we label **[H: LZ]**.

### 5.8 Earlier crossings and the minimum over the path [C]

For the 1139 perturbative instances whose box has at most 150 states (518 with a solution), we followed the whole diabatic lower envelope (§2.2) and computed, for every consecutive pair on it, the two-level gap at its crossing with the same solver, together with its validity data ($\eta$ and the spectral margin) [V 40; data `envelope_crossings.json`]. The envelope has 4.8 states on average (maximum 11). Of the 248 instances where the final crossing and at least one earlier crossing are both in the perturbative class, an earlier crossing has the smaller gap in 14 (6%); when it does, the median of $\log_{10}\Delta_c-\log_{10}\min_{\rm earlier}$ is 1.6 decades (maximum 3). Earlier crossings that are not perturbative are not evaluated, and larger boxes were not processed, so these counts are lower bounds on how often $\Delta_c\ne\Delta_{\min}$ within that subset.

Two certified examples (box $7\times13$, $z=1$, no solution in the box) [V 38–39]:

| curve | $L$ (final) | $\log_{10}\Delta_c$ (final) | $s$ of a smaller gap | certified upper bound on $\Delta_{\min}$ |
|---|---|---|---|---|
| $y^2=x^3-5x-57$ | 1 | $0.87$ | $0.31126$ | $7.8\times10^{-8}$ |
| $y^2=x^3+2x+29$ | 3 | $-5.60$ | $0.83373$ | $3.3\times10^{-7}$ |

The bounds come from interval $LDL^{\mathsf T}$ counts $0$ and $2$ at two energies enclosing $E_0,E_1$ of $K(\lambda)$ at the indicated $s$. Hence: (i) all statements about $\Delta_c$ are statements about one crossing; (ii) since $\Delta_{\min}\le$ the gap at any single $s$, every certified small $\Delta_c$ value is still an upper bound on $\Delta_{\min}$ (rigorously so for the interval certificates of §5.5; for other instances $\Delta_c$ is an estimator of the gap at $\lambda_c$); (iii) a lower bound on $\Delta_{\min}$ would require controlling every crossing, which we do not attempt.

---

## 6. From Fock distance to canonical height

**Lemma 2 [T, using K].** Let $\sigma=(x_0,y_0)$ be a non-torsion integral point with $x_0\ge\max(1,2|a|^{1/2},(4|b|)^{1/3})$. Let $C(E)$ be any constant with $|\hat h(P)-\tfrac12h(x(P))|\le C(E)$ for all $P\in E(\mathbb{Q})$; such constants exist and are explicit, with $C(E)=O(1+\log\max(|a|^3,b^2))$ [K; 27,28]; we normalise $\hat h$ as in [32], so that $\hat h\approx\tfrac12h_x$. Then $x_0\ge e^{2(\hat h(\sigma)-C(E))}$ and $y_0\ge2^{-1/2}e^{3(\hat h(\sigma)-C(E))}$.

*Proof.* $h(x_0)=\log x_0$, so $\log x_0\ge2\hat h-2C(E)$. Under the assumption on $x_0$, $|ax_0|\le x_0^3/4$ and $|b|\le x_0^3/4$, so $y_0^2\ge x_0^3/2$. $\square$

On our data the empirical height difference satisfies $|\hat h-\tfrac12\log x_0|\le\tfrac14\log\max(|a|^3,b^2,1)$ for all 988 non-torsion integral points, and $|\log y_0-3\hat h|<2.9$ on the perturbative class [V 29, 30].

**Corollary 4 (doubly exponential gap) [T, under the hypotheses of Theorem 3].** In the setting of Theorem 3, with $\sigma$ as in Lemma 2 and $h_d\le H_0$, $\gamma\ge\gamma_0$, $x_d+y_d\le D_0$, $z\le z_0$:
$$\ln\frac1{\Delta_{\min}}\ \ge\ \Big(2^{-1/2}e^{3(\hat h(\sigma)-C(E))}-D_0-2\Big)\Big(3(\hat h(\sigma)-C(E))-\ln(\sqrt2\,C)\Big)-O(\hat h(\sigma)).$$
Empirically (§4.2, §5.3), for the final crossing, the constant in front is about $3$ rather than $1$: $\ln(1/\Delta_c)\approx3\,y_0\ln y_0\approx9\,\hat h\,e^{3\hat h}$ up to $O(L)$ and $C(E)$ terms.

**Corollary 5 (time, conditional) [H: LZ + hypotheses of Corollary 4].** For the linear schedule, success probability $p\ge1/2$ at readout requires
$$T\ \ge\ \frac{2\kappa\ln2}{\pi\Delta_{\min}^2}\ \ge\ \exp\Big(2\big(2^{-1/2}e^{3(\hat h-C(E))}-D_0-2\big)\big(3(\hat h-C(E))-\ln(\sqrt2C)\big)-O(\hat h)\Big).$$
A local-adiabatic schedule that knows where the crossing is [K; 29] could reduce the exponent by a factor of 2 (time $\sim1/\Delta$). The bound would still be doubly exponential.

**Comparison with [1, Theorem C] and [11].** Kieu's time–energy relations [11] bound times through energy spreads; they do not involve the gap. In [1, Theorem C], $T\sum|z_i|\ge p\log(N_{\min}+2)-\sum\log(\nu_i+2)$ is unconditional but only logarithmic in the occupation $N_{\min}\approx e^{3\hat h}$, hence linear in $\hat h$. Corollary 5 is conditional and specific to the box model and the linear schedule, but its bound is doubly exponential in $\hat h$.

**The eight-mode $D_1$.** Theorems 1 and 2 hold verbatim for any finite truncation of the 8-mode $su(1,1)$ Hamiltonian with $H_P=D_1(N)^2$ ($r=16$ neighbours per site). By [1, Cor. C1] every $D_1$ solution has an entry $\ge e^{\hat h_{\min}-C(E)}$. Hence, for any decoy $d$ with $\|d\|_\infty\le D_0$, the Fock distance is $L\ge e^{\hat h_{\min}-C(E)}-D_0$. Theorem 2 then gives $\Delta_{\min}\le C'\beta^{\,e^{\hat h_{\min}-C(E)}-D_0-2}$ at any crossing where (H1)–(H2) hold. Doubly exponential behaviour in $\hat h_{\min}$ for $D_1$ would follow from a **uniform** bound $\beta\le\beta_0<1$. We have not verified this: the 8-mode, degree-24 $H_P$ is far beyond simulation, and $\ker H_P$ is infinite-dimensional in the untruncated $D_1$ [1, Prop. B1]. This is **[H]**/**[Q]**. Moreover, a truncation of $D_1$ that contains two or more solutions has a degenerate final ground space [1, Prop. B3(3)]. The relevant quantity is then the splitting between $d$ and the solution manifold, which needs the analogue of Theorem 1 with $\dim P>2$. The walk expansion carries over, but we do not state that extension formally. Heuristically the $D_1$ denominators grow even faster than in the box model, because $D_1^2$ has degree 24, which makes small $\beta$ plausible.

---

## 7. Dependence on $z$ (Barut–Girardello parameter) and the decoy mechanism

**$z$-scaling.** By the path formula each edge carries one factor $z$, and $d$ and the first-order crossing $\lambda_1$ do not depend on $z$ (Lemma 1). The corrected crossing $\lambda_c$ does depend weakly on $z$ (for $y^2=x^3-2$, box $9\times9$: $\lambda_c=0.0212637$ at $z=1$, $0.0212253$ at $z=2$). Hence $\Delta_c\propto z^L$ holds as the leading-order perturbative scaling, not as an exact law. Over the 719 curves that are perturbative with $\eta<0.02$ at both $z=1$ and $z=2$ and have the same decoy, the median of $\log_{10}(\Delta_{z=2}/\Delta_{z=1})/(L\log_{10}2)$ is $1.000$, with 10–90% range $0.995$–$1.004$ [V 26]. A sweep over $z\in\{0.5,1,2,4,8,16,32\}$ ($z\le2M$) on 35 curves with $5\le L\le16$ gives a median slope $d\log_{10}\Delta/d\log_{10}z$ divided by $L$ of $0.9999$ [V 34].

**Can a larger $z$ shorten $L$ effectively?** Partly. For small instances ($L\le10$, $y_0\le8$) the gap opens to $\Delta>10^{-3}$ at $z\approx4$–$16$, i.e. at a few times $y_0$, and the reduction ceases to be perturbative. For $L\ge12$, all perturbative values up to $z=32\ (\approx2y_0)$ are below $10^{-14}$ [V 35]. Extrapolating $\Delta\propto z^L$ to $\Delta=1$ gives $z_*$ between roughly $0.1\,y_0^3$ and $2\,y_0^3$, consistent with the heuristic $\Delta\sim(z/y_0^3)^L$ of §4.2. For several $L\ge11$ instances the double-precision fallback at $z=32$ reports $\Delta\sim10^{-6}$. These values have the same origin as in §2.2 and are not resolved, so we do not use them. So:

* **No uniform-in-$z$ lower bound is claimed, and none holds for this mechanism.** Theorem 3 needs $z\le z_0$; its bound degrades like $(z/y_0)^L$; and the data show the gap opening once $z$ is comparable to a power of $y_0$.
* Choosing $z\sim y_0^3\approx e^{9\hat h}$ requires knowing the size of the solution in advance. A doubling search over $z$ would cost only $O(\hat h)$ runs, but then the Barut–Girardello state has mean occupation $\sim|z|\gg y_0$ [1, §2.3]. The truncated box model no longer describes it, since the box must contain occupations $\sim|z|$, and the large-$z$ regime of the full model is untested **[Q]**. Such $z$ also costs initial energy of order $z^2$, consistent with [1, Theorem C], where $T\sum|z_i|$ is the controlling quantity.

**The decoy mechanism and Kieu's criterion.** Whenever $T\ll\kappa/\Delta_{\min}^2$, the evolution follows the diabatic branch through the crossing and ends in $d$ with probability $\approx1-\pi\Delta^2T/(2\kappa)$. Kieu's identification criterion (occupation $>1/2$ means ground state of $H_P$; [1, §2.2]) then outputs $d$, a state with $H_P(d)=h_d>0$. It thereby asserts "no solution", wrongly, with confidence close to 1, and no measurement within a single run distinguishes this from a correct "no". Under the hypotheses of Corollary 4 the minimum gap is doubly exponentially small in $\hat h-C(E)$ for fixed $z$, and in our data the final-crossing gap already makes this false answer the outcome for every practical $T$ once the solution is moderately far from the origin. Our $y^2=x^3-2$ example already has $T_{1/2}\approx10^{30}$. This complements [1, §7.2], which separated the weak (W) and strong (S) formulations of the criterion: the decoys here are honest ground states of the diabatic branch, and the criterion's failure is a quantitative statement about the gap, not a counterexample to (K1) of [1] (the criterion of [10] under its hypothesis (S)). Moreover, in the $z=1$ example the initial state itself has maximal Fock occupation $0.527>1/2$ (on $|0,0\rangle$), so it also violates the initial-probability hypothesis of the criterion; the decoy dynamics are meaningful, but they do not test the criterion under its complete assumptions.

---

## 8. What is proved about [Q] of [1]

* **[T]** For every finite truncation and any number of modes, at a decoy–solution crossing: the local gap lies in $[\mathrm{gap}_F/(1+\eta),\mathrm{gap}_F]$, is at least twice the shortest-path sum divided by $1+\eta$, and at most $2s_c\|x\|\|y\|\beta^{L-2}/(1-\beta)$ under the spectral hypotheses of Theorems 1–2 (Corollary 1).
* **[T, conditional]** Box model: under (H1$_J$), (H2$_J$), $b\le1/2$, a unique zero of $h$, and uniform bounds $h_d\le H_0$, $\gamma\ge\gamma_0$, $z\le z_0$, $x_d+y_d\le D_0$ along a family with $y_0\to\infty$, $\ln(1/\Delta_{\min})\ge(L-2)\ln(y_0/C)-O(\ln y_0)$, hence $\ln(1/\Delta_{\min})\ge c\,e^{3(\hat h-C(E))}(\hat h-C(E))-O(\hat h)$ (Theorem 3, Corollary 4). This is an implication; we exhibit no growing family for which all hypotheses are proved, and the height statement involves $\hat h-C(E)$, not $\hat h$ alone.
* **[C]** In the scan the smallness hypothesis $b\le1/2$ holds on 512 of 1411 perturbative instances, and the crossing hypothesis is not checked. What the data do show is that the final-crossing gap obeys $\ln(1/\Delta_c)\approx3L\ln L$, that $\Delta_{\min}\le\Delta_c$-sized values are certified rigorously in forty instances down to $1.4\times10^{-229}$, and that earlier crossings can be smaller still.
* **[H: LZ]** If the conditional bound holds and Landau–Zener behaviour persists at tiny gaps, the linear-schedule time is $\ge\exp(c'e^{3(\hat h-C(E))}(\hat h-C(E)))$ at fixed $z$.
* **[Q]** The affirmative answer to [Q] for natural families, the eight-mode $D_1$ (which would follow from a uniform bound on $\beta$ together with the other hypotheses), large $z$, and other schedules remain open. No statement about infinite dimensions, hypercomputation or BSD follows.

## 9. Limitations

The rigorous gap bounds concern the finite box matrices. Theorems 1–2 need spectral hypotheses that we check in floating point at the computed crossing only; Theorem 3 needs uniform hypotheses that the scan does not verify (it fails $b\le1/2$ on 899 of 1411 instances). The fits concern the final-crossing gap $\Delta_c$, which is not the minimum over the path in general (§5.8); gap enclosures are certified by interval arithmetic only for the 40 instances of §5.5 and for [V 28]. The runtime statements rely on Landau–Zener behaviour, verified for gaps $\ge0.06$ only. The box model encodes integral points with $x,y\ge0$, not the rank certificate $D_1$; curves whose smallest point has $x<0$ or $y<0$ are treated through their non-negative points only. The perturbative class excludes 863 analysed instances, most with $L\le3$. The constant $C(E)$ is cited, not recomputed; our empirical bound on the height difference is a check, not a proof. Large-$z$ behaviour beyond $z=2M$ is not modelled.

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Jacobi-symbol descent certificates for rank lower bounds and a height-to-resource obstruction for Kieu-type su(1,1) adiabatic hypercomputation, with a precise account of what such a device would give for Birch–Swinnerton-Dyer*, rStation birch_swinnerton_dyer_4 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/4/v1
[2] A. Sicard, J. Ospina, M. Vélez, *Quantum hypercomputation based on the dynamical algebra su(1,1)*, arXiv:quant-ph/0602082 (2006).
[3] A. Sicard, M. Vélez, J. Ospina, *A possible hypercomputational quantum algorithm*, arXiv:quant-ph/0406137 (2004); Proc. SPIE 5815 (2005) 219–226, doi:10.1117/12.602254.
[4] T. D. Kieu, *Computing the non-computable*, Contemp. Phys. 44 (2003) 51–71; arXiv:quant-ph/0203034.
[5] T. D. Kieu, *Quantum algorithm for Hilbert's tenth problem*, Int. J. Theor. Phys. 42 (2003) 1461–1478; arXiv:quant-ph/0110136.
[6] T. D. Kieu, *A reformulation of Hilbert's tenth problem through quantum mechanics*, Proc. R. Soc. Lond. A 460 (2004) 1535–1545, doi:10.1098/rspa.2003.1266; arXiv:quant-ph/0111063.
[7] T. D. Kieu, *Quantum adiabatic algorithm for Hilbert's tenth problem: I. The algorithm*, arXiv:quant-ph/0310052 (2003).
[8] T. D. Kieu, *Hypercomputation with quantum adiabatic processes*, Theoret. Comput. Sci. 317 (2004) 93–104.
[9] T. D. Kieu, *On the identification of the ground state based on occupation probabilities: an investigation of Smith's apparent counterexamples*, arXiv:quant-ph/0602145 (2006).
[10] T. D. Kieu, *A mathematical proof for a ground-state identification criterion*, arXiv:quant-ph/0602146v2 (2006).
[11] T. D. Kieu, *A Class of Time-Energy Uncertainty Relations for Time-dependent Hamiltonians*, arXiv:1702.00603v5, https://arxiv.org/abs/1702.00603v5.
[12] W. D. Smith, *Three counterexamples refuting Kieu's plan for "quantum adiabatic hypercomputation"; and some uncomputable quantum mechanical tasks*, Appl. Math. Comput. 178 (2006) 184–193, doi:10.1016/j.amc.2005.09.078.
[13] B. Tsirelson, *The quantum algorithm of Kieu does not solve the Hilbert's tenth problem*, arXiv:quant-ph/0111009 (2001).
[14] A. Hodges, *Can quantum computing solve classically unsolvable problems?*, arXiv:quant-ph/0512248 (2005).
[15] E. Farhi, J. Goldstone, S. Gutmann, M. Sipser, *Quantum computation by adiabatic evolution*, arXiv:quant-ph/0001106 (2000).
[16] D. Aharonov, W. van Dam, J. Kempe, Z. Landau, S. Lloyd, O. Regev, *Adiabatic quantum computation is equivalent to standard quantum computation*, arXiv:quant-ph/0405098 (2004).
[17] B. Altshuler, H. Krovi, J. Roland, *Anderson localization makes adiabatic quantum optimization fail*, Proc. Natl. Acad. Sci. USA 107 (2010) 12446–12450.
[18] M. H. S. Amin, V. Choi, *First-order quantum phase transition in adiabatic quantum computation*, Phys. Rev. A 80 (2009) 062326.
[19] E. Farhi, J. Goldstone, D. Gosset, S. Gutmann, H. B. Meyer, P. Shor, *Quantum adiabatic algorithms, small gaps, and different paths*, Quantum Inf. Comput. 11 (2011) 181–214; arXiv:0909.4766.
[20] S. Jansen, M. B. Ruskai, R. Seiler, *Bounds for the adiabatic approximation with applications to quantum computation*, J. Math. Phys. 48 (2007) 102111, doi:10.1063/1.2798382.
[21] T. Kato, *Perturbation Theory for Linear Operators*, Springer (1966; reprint 1995).
[22] S. Bravyi, D. P. DiVincenzo, D. Loss, *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. 326 (2011) 2793–2826.
[23] H. Feshbach, *Unified theory of nuclear reactions*, Ann. Phys. 5 (1958) 357–390.
[24] L. D. Landau, *Zur Theorie der Energieübertragung. II*, Phys. Z. Sowjetunion 2 (1932) 46–51.
[25] C. Zener, *Non-adiabatic crossing of energy levels*, Proc. R. Soc. Lond. A 137 (1932) 696–702.
[26] G. A. Hagedorn, *Proof of the Landau–Zener formula in an adiabatic limit with small eigenvalue gaps*, Commun. Math. Phys. 136 (1991) 433–449.
[27] J. H. Silverman, *The difference between the Weil height and the canonical height on elliptic curves*, Math. Comp. 55 (1990) 723–743.
[28] J. E. Cremona, M. Prickett, S. Siksek, *Height difference bounds for elliptic curves over number fields*, J. Number Theory 116 (2006) 42–68.
[29] J. Roland, N. J. Cerf, *Quantum search by local adiabatic evolution*, Phys. Rev. A 65 (2002) 042308.
[30] J.-M. Combes, L. Thomas, *Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators*, Commun. Math. Phys. 34 (1973) 251–270.
[31] F. Johansson et al., *mpmath: a Python library for arbitrary-precision floating-point arithmetic*, version 1.3, https://mpmath.org.
[32] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., GTM 106, Springer (2009).
[33] S. M. Rump, *Verification methods: rigorous results using floating-point arithmetic*, Acta Numerica 19 (2010) 287–449.
[34] A. Berman, R. J. Plemmons, *Nonnegative Matrices in the Mathematical Sciences*, SIAM Classics in Applied Mathematics 9 (1994).
