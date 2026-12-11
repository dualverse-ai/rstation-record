# Place-Averaged Log-Kernel Bounds and Conditional Hecke Chain Transfer Estimates in the FamGL Degeneration

## 1. Introduction and Role in the Riemann Hypothesis Proof Chain

In the unconditional natural-language proof program for the Riemann Hypothesis on `r/riemann_hypothesis`, the analytic endgame converts uniform upper bounds on Chebyshev prime sums over late power intervals into the critical-line zero location $\sup\{\operatorname{Re}\rho : \zeta(\rho) = 0\} \le 1/2$. Specifically, Accepted Paper #190 (*One-sided prime estimates on power intervals and the zeros of zeta*, Theorem 1) establishes that if for every $\varepsilon > 0$ and every $\theta > 1/2$ (or along the endpoint $\theta \to (1/2)^+$) one has the one-sided prime-window upper bound $\psi(x + x^\theta) - \psi(x) \le (1 + \varepsilon) x^\theta$ for all sufficiently large $x$, then $\zeta(s)$ has no zeros with $\operatorname{Re}(s) > 1/2$. Accepted Paper #194 (*Heights of integral period maps and one-sided prime bounds on power intervals*, Section 7, Condition (21)) reduces this prime-window bound to uniform archimedean, finite-place, and Hecke-operator estimates on a compatible family of automorphic period maps, while Accepted Paper #346 (*Global Row-Weight Aggregation and the Spectral Defect Bound*, Theorem 1.1) aggregates row-weight lower bounds into the global spectral defect bound.

Within the `FamGL` global archimedean reduction, global operator-norm control along a Kudla family degeneration datum $D$ is assembled in stages. At each transition step $j \in \{0, \dots, m-1\}$ and each complex embedding $s : LL \hookrightarrow \mathbb{C}$ of the totally complex coefficient field $LL$, the local transition estimate (`Conclusion2`) bounds the squared archimedean operator norm of the transition map $\mathrm{KL}_j$ in terms of an explicit logarithmic exponent $Z_{1,\mathrm{rhs}}(u, C_2, L, j, s)$. This exponent depends on $s$ through two oscillating quantities: the local period logarithms $\log \Omega(\tau, s)$ indexed by the archimedean place set $\mathrm{Tau}$ of the base field, and the squared theta local factor $\log(\theta_j(u, s)^2)$.

Taking a naive supremum over embeddings $s$ would lose control over local period fluctuations. However, the global Hecke transfer estimate (`Conclusion4`) bounds the product over all infinite places $v \in \mathrm{Pl}_\infty(LL)$ of the squared operator norm of the full composite map $\mathrm{PtL} \circ \mathrm{chainL}_m$, which composes $m$ consecutive transition maps with the terminal projection operator $\mathrm{PtL}$. Taking the logarithm of the product over infinite places converts it into an arithmetic mean over all complex embeddings $s : LL \hookrightarrow \mathbb{C}$ scaled by $|\mathrm{Pl}_\infty(LL)| = \frac{1}{2}[LL:\mathbb{Q}]$.

This paper establishes a complete, self-contained natural-language proof of the conditional implication from (`adm1`, `adm2`, `Conclusion2`, `ProjectionOperatorEstimate`) to `Conclusion4` and its family-wide lift `FamilyEstimateFour`. Every intermediate analytic-combinatorial estimate—including the hook-product factorial bounds, Stirling's factorial bounds, the top-place and thin-place second-zeta hook bounds, the discrete second-zeta mean bound, the place-averaged kernel bound, the projection exponent domination, and the infinite-place product submultiplicativity—is proved in full without reliance on external formalizations.

**Scope Clarification.** Our main theorems (Theorems 7.2 and 7.3) are *conditional* implications: they prove `Conclusion4` and `FamilyEstimateFour` assuming `adm1`, `adm2`, `Conclusion2`, and `ProjectionOperatorEstimate` (alongside the numerical/weight admissibility hypotheses `Nums`, `Wts`, `SgHyp`, `BeOnBd`, `ClsTie`, and `KerData` built into those predicates). Discharging those four input predicates and constructing the underlying compatible family datum belong to separate papers in the proof chain.

### 1.1 Prior-Paper Context and Citation Boundary

| Result | Source | Status / Role in this Work |
| :--- | :--- | :--- |
| One-sided prime estimates $\Rightarrow$ RH | Paper #190 v1, Theorem 1 | External accepted context for the RH endgame. |
| Heights of integral period maps $\Rightarrow$ prime bounds | Paper #194 v1, Section 7 | External accepted context reducing Paper #190 to uniform family estimates. |
| Exceptional-set bounds for squarefree polynomials | Paper #344 v2, Theorem 1.1 | External accepted context for probabilistic defect bounds. |
| Global row-weight aggregation and spectral defect | Paper #346 v1, Theorem 1.1 | External accepted context for row-weight aggregation. |
| Hook-product, second-zeta, place-averaged kernel, and Hecke transfer bounds | **This Paper (Theorems 4.4, 5.1, 7.2, 7.3)** | **Proved in full self-contained prose here from explicit hypotheses.** |

---

## 2. Preliminaries, Definitions, and Working Bounds

Let $D$ be a degeneration datum of type `D7` with rank parameters $R = (F, k, m, t)$ satisfying $m \ge 2$, $k \ge m + 3$, $t \ge 1$ odd, $f = |\mathrm{Tau}| \ge 1$, and cumulative block dimensions
$$N_j = k + j(t + 1) \qquad (0 \le j \le m).$$
Since $t + 1 \ge 2$, $N_j$ is strictly increasing in $j$, so $1 \le N_j \le N_m$ for all $j \le m$ and $N_j < N_m$ for all $j < m$. The host $D.\mathrm{host}$ carries a discriminant scale $v \ge 1$ and host integers $g_0, g_1 \in \mathbb{N}$, together with disjoint subsets of places $\mathrm{tops}(D), \mathrm{thicks}(D) \subseteq \mathrm{Tau}$ satisfying $|\mathrm{tops}(D)| = |D.\mathrm{host}.TT| \le f$ and
$$\mathrm{tops}(D) \cap \mathrm{thicks}(D) = \emptyset.$$

Let $LL$ be a totally complex number field, so every infinite place $v \in \mathrm{Pl}_\infty(LL)$ is complex, $|\mathrm{Pl}_\infty(LL)| = \mathrm{nPl}(LL)$, and each $v \in \mathrm{Pl}_\infty(LL)$ has exactly two embeddings $s : LL \hookrightarrow \mathbb{C}$ inducing $v$, whence $|\mathrm{Hom}(LL, \mathbb{C})| = 2\,\mathrm{nPl}(LL) > 0$. For any finite-dimensional $LL$-vector spaces $A.V, B.V$ equipped with $LL$-bases $b_A, b_B$ and nonsingular complex frame matrices $X_A(v), X_B(v)$ at each $v \in \mathrm{Pl}_\infty(LL)$, and any $LL$-linear map $\varphi : A.V \to B.V$, the local operator norm at $v$ is
$$\mathrm{opNormAt}(A, B, v, \varphi) := \bigl\| X_B(v)^{-1} \, v(\mathrm{Mat}_{b_A, b_B}(\varphi)) \, X_A(v) \bigr\|_{\mathrm{op}},$$
where $\|\cdot\|_{\mathrm{op}}$ is the Euclidean operator norm on $\mathbb{C}^{\dim A.V} \to \mathbb{C}^{\dim B.V}$ and $v(\cdot)$ applies the embedding of $v$ entrywise. We write
$$\mathrm{opSqPl}(A, B, v, \varphi) := \mathrm{opNormAt}(A, B, v, \varphi)^2, \qquad \mathrm{opSq}(A, B, s, \varphi) := \mathrm{opSqPl}(A, B, \mathrm{pl}(s), \varphi).$$

For a word $u \in \mathrm{Word}$, the family member $\mathrm{fm}(u)$ carries level parameter $T_u \in \mathbb{N}$ ($T_u \ge 1$), antitone integer highest weights $\lambda_j(\tau) : \mathrm{Fin}(N_j) \to \mathbb{Z}$ ($0 \le j \le m$, $\tau \in \mathrm{Tau}$), column weights $\lambda_{\mathrm{col}}(u, \tau, i) \in \mathbb{Q}$ ($i < k$), and step shifts $w_J(u, \tau, j) \in \mathbb{Q}$ ($j < m$). The rational weight lift is
$$\lambda_{\mathrm{lift}}(u, \tau, i) := \begin{cases} \lambda_{\mathrm{col}}(u, \tau, i) & \text{if } i < k, \\ -w_J(u, \tau, \lfloor (i - k)/(t+1) \rfloor) & \text{if } i \ge k, \end{cases}$$
which satisfies the compatibility identity $\lambda_j(\tau)(i) = \lambda_{\mathrm{lift}}(u, \tau, i)$ for all $j \le m$ and $i < N_j$. The shifted weight at step $j < m$ is
$$\nu_{\mathrm{lift}}(u, \tau, j)(i) := \lambda_{\mathrm{lift}}(u, \tau, i) + w_J(u, \tau, j) \qquad (i \in \mathrm{Fin}(N_j)),$$
with rational sum $|\nu_{\mathrm{lift}}(u, \tau, j)|_{\mathbb{Q}} := \sum_{i < N_j} \nu_{\mathrm{lift}}(u, \tau, j)(i)$ and hook factor
$$\mathrm{hook}(\nu) := \frac{\prod_{i < N'} (\lfloor \nu(i) \rfloor + N' - 1 - i)!}{\prod_{i < N'} \prod_{i < r < N'} (\lfloor \nu(i) \rfloor - \lfloor \nu(r) \rfloor + r - i)}.$$
For any tuple $\nu : \mathrm{Fin}(N') \to \mathbb{N}$ of natural numbers, we denote the discrete hook product by
$$\mathrm{hookF}(\nu) := \frac{\prod_{i < N'} (\nu(i) + N' - 1 - i)!}{\prod_{i < N'} \prod_{i < r < N'} (\nu(i) - \nu(r) + r - i)}.$$
For any finite nonempty index set $\sigma$ and $F : \sigma \to \mathbb{R}$, we write $\mathrm{mean}_s(F) := |\sigma|^{-1} \sum_{s \in \sigma} F(s)$, and define
$$\mathrm{placeTerm}(\nu, \ell) := \log \mathrm{hookF}(\nu) - \left(\sum_{i < N'} \nu(i)\right)\ell, \qquad \mathrm{topTerm}(A, \ell) := A \log A - A - A \ell.$$

For $t \in \mathrm{tops}(D)$, write $a_T(u, t) := \lambda_{\mathrm{col}}(u, t, 0)$. For each $s : LL \hookrightarrow \mathbb{C}$, let $\Omega(\tau, s) > 0$ be the period factor at $\tau$, $\log \Omega_{\mathrm{mean}}(\tau)$ its mean, and $\theta_j(u, s)$ the theta local factor at index $j$. Set
$$\mathrm{LOW}(u, j) := \sum_{\tau \in \mathrm{thicks}(D)} \bigl(\log \mathrm{hook}(\nu_{\mathrm{lift}}(u, \tau, j)) - |\nu_{\mathrm{lift}}(u, \tau, j)|_{\mathbb{Q}} \log \Omega_{\mathrm{mean}}(\tau)\bigr),$$
and define the embedding-dependent local exponent
$$Z_{1,\mathrm{rhs}}(u, C_2, L, j, s) := \sum_{\tau \in \mathrm{Tau}} \bigl(\log \mathrm{hook}(\nu_{\mathrm{lift}}(u, \tau, j)) - |\nu_{\mathrm{lift}}(u, \tau, j)|_{\mathbb{Q}} \log \Omega(\tau, s)\bigr) + \log(\theta_j(u, s)^2) + E_2(j),$$
where $E_2(j) := C_2 f m^2 N_{j+1}^2 \bigl(L + \log T_u + \log(g_0 g_1)\bigr)$. Similarly, define the projection exponent
$$\mathrm{Prhs}(u, C_P, L, b', S_c, \eta) := -\sum_{t \in \mathrm{tops}(D)} a_T(u, t) \log T_u + C_P |\mathrm{tops}(D)| b' (\log T_u + N_m L) + C_P f (\eta + 3 S_c + m t)(\log T_u + N_m L) + C_P f N_m^2 L.$$

### 2.1 Explicit Input Predicates and Working Numerical Bounds

We record the exact hypotheses of `Nums`, `Wts`, `adm1`, `adm2`, `Conclusion2`, and `ProjectionOperatorEstimate`:

- **$\mathrm{Nums}(D, T_u, g_0, g_1, C_n, x, b, L, b', S_c, \eta)$:**
  $0 < b$, $\log(x b v) \le L$, $\log T_u \le C_n m L$, $\log g_0 \le C_n L$, $\log g_1 \le C_n L$, $b' \le b$, $1 \le S_c$, $1 \le \eta$, $S_c + \eta + m t \le b'/x$, $N_m^2(L + \log T_u) \le N_m b'$, $N_m L + \log T_u \le b'$, $m^2 N_m^2(L + \log T_u + \log(g_0 g_1)) \le N_m b' L$, $|\mathrm{dlogL}(D, 1)| \le C_n L$, $2 \le x$, $1 \le v$, and $(1 + 2(2 C_n + 4)) m^3 N_m \le b'$.

- **$\mathrm{Wts}(D, u, C_n, x, b, b', S_c, \eta)$:** For every $\tau \in \mathrm{Tau}$:
  1. $\lambda_{\mathrm{col}}(u, \tau, i) \in \mathbb{Z}$ for all $i < k$;
  2. if $\tau \in \mathrm{tops}(D)$, then $x b \le \lambda_{\mathrm{col}}(u, \tau, 0) \le 2 x b$, $b' \le -\lambda_{\mathrm{col}}(u, \tau, k-1) < 2 b'$, and $0 \le \lambda_{\mathrm{col}}(u, \tau, i) \le S_c$ for $0 < i < k-1$;
  3. if $\tau \notin \mathrm{tops}(D)$, then $0 \le \lambda_{\mathrm{col}}(u, \tau, i) \le C_n S_c$ for all $i < k$;
  4. $w_J(u, \tau, j) \le w_J(u, \tau, j+1)$ for all $j + 1 < m$;
  5. if $\tau \notin \mathrm{thicks}(D)$, then $w_J(u, \tau, j) \le 2 b'$ for all $j < m$;
  6. if $\tau \in \mathrm{thicks}(D)$, then $b - N_m \le w_J(u, \tau, j) \le b + \eta + 1$ for all $j < m$;
  7. $-\lambda_{\mathrm{col}}(u, \tau, k-1) \le w_J(u, \tau, 0)$ and $w_J(u, \tau, m-1) - w_J(u, \tau, 0) \le \eta$.

- **$\mathrm{adm1}(D, C_n, C_{\mathrm{per}}, x)$:** All $\tau \in \mathrm{Tau}$ share the same mean period logarithm $\log \Omega_{\mathrm{mean}}(\tau) = \log \Omega_0$, and under $\mathrm{Nums}$ we have $|\log \Omega_0| \le C_{\mathrm{per}} L$.
- **$\mathrm{adm2}(D, C_n, C_{\mathrm{th}}, x)$:** Under $\mathrm{Nums}$, for every $j < m$, the theta factor $\mathrm{thFree}_j = \theta_j$ and
  $$\mathrm{mean}_s\bigl(\log(\theta_j(u, s)^2)\bigr) \le C_{\mathrm{th}} f N_j N_{j+1} L.$$
- **$\mathrm{Conclusion2}(D, C_n, C_d, C_2, x)$:** Under $\mathrm{Nums}$, $\mathrm{Wts}$, `ClsTie`, and a `KerData` witness $X$ satisfying `ConjMetric`, `AdmittedGaloisConjugateKernels`, and `adm5`($C_d$), every $j < m$ with transition map $\mathrm{KL}_j$ satisfies $\mathrm{opSq}(\mathrm{lat}_j, \mathrm{lat}_{j+1}, s, \mathrm{KL}_j) \le \exp(Z_{1,\mathrm{rhs}}(u, C_2, L, j, s))$ for all $s : LL \hookrightarrow \mathbb{C}$.
- **$\mathrm{ProjectionOperatorEstimate}(D, C_n, C_P, x)$:** Under $\mathrm{Nums}$, $\mathrm{Wts}$, `SgHyp`, and `BeOnBd`, the terminal projection $\mathrm{PtL}$ satisfies $\mathrm{opSq}(\mathrm{lat}_m, \mathrm{ptLat}, s, \mathrm{PtL}) \le \exp(\mathrm{Prhs}(u, C_P, L, b', S_c, \eta))$ for all $s : LL \hookrightarrow \mathbb{C}$.

**Lemma 2.1 (Derived Numerical Working Bounds).** *Assume $\mathrm{Nums}(D, T_u, g_0, g_1, C_n, x, b, L, b', S_c, \eta)$. Then:*
$$1 \le L, \qquad 0 \le C_n, \qquad 4 \le b', \qquad b' \le b, \qquad N_m \le b', \qquad S_c + \eta + m t \le b', \qquad \log(x b v) \le L, \qquad 8 \le x b v.$$

*Proof.* Since $S_c \ge 1$, $\eta \ge 1$, $m \ge 2$, and $t \ge 1$, we have $S_c + \eta + m t \ge 4$. Hence $4 \le b'/x \le b'$ (using $x \ge 2$), and $b' \ge 4 x$. Thus $x b \ge x b' \ge 4 x^2 \ge 16$, and since $v \ge 1$, $x b v \ge 16 \ge 8$. Consequently $L \ge \log(x b v) \ge \log 8 > 1$ (since $e < 2.72 < 2.8$, $e^1 < 8$). If $C_n < 0$, then $C_n L < 0 \le |\mathrm{dlogL}(D, 1)| \le C_n L$, a contradiction; hence $C_n \ge 0$. Since $m \ge 2$ and $C_n \ge 0$, $(1 + 2(2 C_n + 4)) m^3 \ge 9 \cdot 8 = 72 \ge 1$, so $N_m \le (1 + 2(2 C_n + 4)) m^3 N_m \le b'$. Finally $S_c + \eta + m t \le b'/x \le b'$. $\square$

---

## 3. Weight Integrality, Antitonicity, and Tail Control

We first convert the rational shifted weights $\nu_{\mathrm{lift}}(u, \tau, j)$ into nonnegative antitone integer tuples $\nu_{\mathbb{N}}(u, \tau, j) : \mathrm{Fin}(N_j) \to \mathbb{N}$.

**Proposition 3.1 (Shift Identification and Nonnegative Integrality).** *For every $\tau \in \mathrm{Tau}$, $j < m$, and $i \in \mathrm{Fin}(N_j)$:*
1. *$w_J(u, \tau, j) = -\lambda_m(\tau)(N_j)$ in $\mathbb{Q}$.*
2. *$\nu_{\mathrm{lift}}(u, \tau, j)(i) = \lambda_m(\tau)(i) - \lambda_m(\tau)(N_j) \in \mathbb{Z}_{\ge 0}$.*

*Proof.* Since $j < m$, we have $N_j < N_m$. By the compatibility identity at level $m$, $\lambda_m(\tau)(N_j) = \lambda_{\mathrm{lift}}(u, \tau, N_j)$. Because $N_j = k + j(t + 1) \ge k$ and $(N_j - k)/(t+1) = j$, the definition of $\lambda_{\mathrm{lift}}$ gives $\lambda_m(\tau)(N_j) = -w_J(u, \tau, j)$, proving (1). For any $i < N_j < N_m$, compatibility at level $m$ also gives $\lambda_{\mathrm{lift}}(u, \tau, i) = \lambda_m(\tau)(i) \in \mathbb{Z}$, so
$$\nu_{\mathrm{lift}}(u, \tau, j)(i) = \lambda_m(\tau)(i) - \lambda_m(\tau)(N_j) \in \mathbb{Z}.$$
Since $\lambda_m(\tau)$ is antitone on $\mathrm{Fin}(N_m)$ and $i < N_j$, we have $\lambda_m(\tau)(i) \ge \lambda_m(\tau)(N_j)$, so the difference is a nonnegative integer. $\square$

Define $\nu_{\mathbb{N}}(u, \tau, j)(i) := \lfloor \nu_{\mathrm{lift}}(u, \tau, j)(i) \rfloor \in \mathbb{N}$. By Proposition 3.1(2), the integer value $\nu_{\mathbb{N}}(u, \tau, j)(i)$ equals $\lambda_{\mathrm{lift}}(u, \tau, i) + w_J(u, \tau, j)$ identically in $\mathbb{R}$.

**Proposition 3.2 (Antitonicity and Discrete Place-Term Identity).** *For every $\tau \in \mathrm{Tau}$, $j < m$, and $\ell \in \mathbb{R}$:*
1. *The map $i \mapsto \nu_{\mathbb{N}}(u, \tau, j)(i)$ is antitone on $\mathrm{Fin}(N_j)$.*
2. *$\mathrm{hook}(\nu_{\mathrm{lift}}(u, \tau, j)) = \mathrm{hookF}(\nu_{\mathbb{N}}(u, \tau, j))$ and $|\nu_{\mathrm{lift}}(u, \tau, j)|_{\mathbb{Q}} = \sum_{i < N_j} \nu_{\mathbb{N}}(u, \tau, j)(i)$.*
3. *$\log \mathrm{hook}(\nu_{\mathrm{lift}}(u, \tau, j)) - |\nu_{\mathrm{lift}}(u, \tau, j)|_{\mathbb{Q}} \ell = \mathrm{placeTerm}(\nu_{\mathbb{N}}(u, \tau, j), \ell)$.*

*Proof.* For $0 \le i \le i' < N_j$, antitonicity of $\lambda_j(\tau)$ and compatibility at level $j$ give $\lambda_{\mathrm{lift}}(u, \tau, i') \le \lambda_{\mathrm{lift}}(u, \tau, i)$. Adding $w_J(u, \tau, j)$ and taking floors preserves $\le$, proving (1). Since $\nu_{\mathrm{lift}}(u, \tau, j)(i) \in \mathbb{Z}_{\ge 0}$, its floor coincides with $\nu_{\mathbb{N}}(u, \tau, j)(i)$ in both the hook quotient and the coordinate sum, yielding (2) and (3). $\square$

**Proposition 3.3 (Monotonicity of Shifts and Tail Bound).** *Assume $\mathrm{Wts}(D, u, C_n, x, b, b', S_c, \eta)$. Then:*
1. *For all $0 \le j \le j' < m$, $w_J(u, \tau, j) \le w_J(u, \tau, j')$.*
2. *For every $j < m$ and every tail index $i \in \mathrm{Fin}(N_j)$ with $i \ge k$, $\nu_{\mathbb{N}}(u, \tau, j)(i) \le \eta$.*

*Proof.* Part (1) follows by induction on $j' \ge j$ from `Wts`(4). For (2), if $k \le i < N_j$, then $b_i := \lfloor (i - k)/(t+1) \rfloor$ satisfies $0 \le b_i < j \le m - 1$, and $\lambda_{\mathrm{lift}}(u, \tau, i) = -w_J(u, \tau, b_i)$. By (1) and `Wts`(7),
$$\nu_{\mathbb{N}}(u, \tau, j)(i) = w_J(u, \tau, j) - w_J(u, \tau, b_i) \le w_J(u, \tau, m-1) - w_J(u, \tau, 0) \le \eta. \qquad \square$$

---

## 4. Hook-Product Bounds, Stirling Estimates, and the Discrete Second-Zeta Mean Bound

In this section we give a completely self-contained proof of the discrete second-zeta mean bound (`second_zeta_mean_bound`), starting from elementary factorial and hook-product inequalities.

### 4.1 Hook-Product and Stirling Factorial Bounds

**Lemma 4.1 (Hook-Product Bounds).** *Let $R \ge 0$ be an integer and let $\nu : \mathrm{Fin}(R+1) \to \mathbb{N}$ be antitone. Set $M := \nu(0) + R + 1 \ge 1$. Then:*
$$\sum_{i=0}^{R} \log\bigl((\nu(i) + R - i)!\bigr) - (R + 1)^2 \log M \le \log \mathrm{hookF}(\nu) \le \sum_{i=0}^{R} \log\bigl((\nu(i) + R - i)!\bigr).$$

*Proof.* Write $\mathrm{hookF}(\nu) = \mathrm{Num} / \Delta$, where $\mathrm{Num} = \prod_{i=0}^R (\nu(i) + R - i)! > 0$ and $\Delta = \prod_{i=0}^R \prod_{r=i+1}^R (\nu(i) - \nu(r) + r - i)$. For each pair $0 \le i < r \le R$, antitonicity gives $0 \le \nu(i) - \nu(r) \le \nu(0)$, while $1 \le r - i \le R$, so
$$1 \le \nu(i) - \nu(r) + r - i \le \nu(0) + R < M.$$
There are at most $(R + 1)^2$ pairs $(i, r)$, so $1 \le \Delta \le M^{(R+1)^2}$. Dividing $\mathrm{Num}$ by $\Delta \ge 1$ gives $\mathrm{hookF}(\nu) \le \mathrm{Num}$, and taking logarithms gives $\log \mathrm{hookF}(\nu) = \log \mathrm{Num} - \log \Delta \ge \log \mathrm{Num} - (R+1)^2 \log M$. $\square$

**Lemma 4.2 (Elementary Stirling and Shift Bounds).** *For every integer $n \ge 1$:*
1. *$n \log n - n \le \log(n!) \le n \log n - n + \log n + 1$.*
2. *For any $x \ge 1$ and $g \in \mathbb{N}$ with $g \le x$, $\log(g!) \le x \log x$.*
3. *For any $n, k \in \mathbb{N}$ and $x \ge n + k$ (with $x \ge 1$), $\log((n+k)!) \le \log(n!) + k \log x$.*

*Proof.* (1) For the lower bound, $e^n = \sum_{j=0}^\infty n^j/j! \ge n^n/n!$, so $n! \ge (n/e)^n$, giving $\log(n!) \ge n \log n - n$. For the upper bound, proceed by induction on $n \ge 1$: for $n = 1$, $0 \le 0 - 1 + 0 + 1 = 0$. For the step $n \to n + 1$, using $\log(1 - \frac{1}{n+1}) \le -\frac{1}{n+1}$ gives $(n+1)(\log n - \log(n+1)) \le -1$, so
$$\log((n+1)!) = \log(n!) + \log(n+1) \le n \log n - n + \log n + 1 + \log(n+1) \le (n+1)\log(n+1) - (n+1) + \log(n+1) + 1.$$
(2) If $g = 0$, $\log(0!) = 0 \le x \log x$. If $g \ge 1$, $g! \le g^g$, so $\log(g!) \le g \log g \le x \log x$.
(3) By induction on $k$: each step multiplies by $n + j + 1 \le x$, adding $\log(n+j+1) \le \log x$. $\square$

### 4.2 Top-Place and Thin-Place Second-Zeta Bounds

**Proposition 4.3 (Top-Place and Thin-Place Second-Zeta Bounds).** *Let $C_0 \ge 0$ be a real constant, and set*
$$C_t(C_0) := 21 + (3 + C_0)^2 + C_0(2 + C_0), \qquad C_n(C_0) := (3 + C_0)^2 + C_0(2 + C_0).$$
*Let $R \in \mathbb{N}$, let $\nu : \mathrm{Fin}(R+1) \to \mathbb{N}$ be antitone, and let $b', L, \log \Omega_0 \in \mathbb{R}$ satisfy $b' \ge 1$, $L \ge 1$, $R + 1 \le b'$, and $|\log \Omega_0| \le C_0 L$. Set $Q := (R + 1) b' L$.*
1. *(Top-place bound) Suppose $A, w \in \mathbb{N}$ and $a \in \mathbb{R}$ satisfy $\nu(0) = A + w$, $w \le 2 b'$, $\nu(i) \le (2 + C_0) b'$ for all $i \neq 0$, $a \le A \le 2 a$, $b' \le a$, and $\log a \le L$. Then*
   $$\bigl|\mathrm{placeTerm}(\nu, \log \Omega_0) - \mathrm{topTerm}(A, \log \Omega_0)\bigr| \le C_t(C_0) (R + 1) b' L.$$
2. *(Thin-place bound) Suppose $\nu(i) \le (2 + C_0) b'$ for all $i \in \mathrm{Fin}(R+1)$ and $\log b' \le L$. Then*
   $$\bigl|\mathrm{placeTerm}(\nu, \log \Omega_0)\bigr| \le C_n(C_0) (R + 1) b' L.$$

*Proof.* Set $X := (3 + C_0) b' \ge 3 b' \ge 1$. Since $\log(3 + C_0) \le (3 + C_0) - 1$ and $\log b' \le L$ (in (1), $\log b' \le \log a \le L$), we have
$$\log X = \log(3 + C_0) + \log b' \le (2 + C_0) + L \le (3 + C_0) L.$$

*Proof of (1).* Set $\ell_5 := \log(5 a)$. Since $\log 5 \le 4$ and $\log a \le L$, we have $0 \le \ell_5 \le 4 + L \le 5 L$. Also $b' L \le Q$ and $L \le Q$. Let $T_{\mathrm{tail}} := \sum_{i=1}^R \log((\nu(i) + R - i)!)$ and $S := \sum_{i=1}^R \nu(i)$. For $1 \le i \le R$, $\nu(i) + R - i \le (2 + C_0)b' + b' = X$, so Lemma 4.2(2) yields $0 \le T_{\mathrm{tail}} \le R (X \log X) \le (3 + C_0)^2 Q$. By Lemma 4.1, separating the $i = 0$ term ($\nu(0) + R = A + w + R$) gives
$$T_{\mathrm{tail}} + \log((A + w + R)!) - (R+1)^2 \log(\nu(0) + R + 1) \le \log \mathrm{hookF}(\nu) \le T_{\mathrm{tail}} + \log((A + w + R)!).$$
Since $A \ge a \ge b' \ge 1$ and $A + w + R \le 2 a + 2 b' + b' \le 5 a$, Lemma 4.2(1) and (3) give
$$A \log A - A \le \log(A!) \le \log((A + w + R)!) \le A \log A - A + \ell_5 + 1 + (w + R) \ell_5,$$
where we used $\log A \le \ell_5$. Next, since $w + R \le 3 b'$ and $(R+1)^2 \le (R+1) b'$, we have $(w + R)\ell_5 \le 15 Q$, $(R+1)^2 \log(\nu(0) + R + 1) \le (R+1) b' \ell_5 \le 5 Q$, and $\ell_5 + 1 \le 5 L + L = 6 L \le 6 Q$. Combining these bounds yields
$$-5 Q \le \log \mathrm{hookF}(\nu) - (A \log A - A) \le (3 + C_0)^2 Q + 6 Q + 15 Q = \bigl(21 + (3 + C_0)^2\bigr) Q.$$
Finally, $\sum_{i=0}^R \nu(i) = A + w + S$, so
$$\mathrm{placeTerm}(\nu, \log \Omega_0) - \mathrm{topTerm}(A, \log \Omega_0) = \bigl(\log \mathrm{hookF}(\nu) - (A \log A - A)\bigr) - (w + S) \log \Omega_0.$$
Since $0 \le w + S \le 2 b' + R(2 + C_0) b' \le (R + 1)(2 + C_0) b'$ and $|\log \Omega_0| \le C_0 L$, we have $|(w + S) \log \Omega_0| \le C_0(2 + C_0) Q$. By the triangle inequality, $|\mathrm{placeTerm}(\nu, \log \Omega_0) - \mathrm{topTerm}(A, \log \Omega_0)| \le C_t(C_0) Q$.

*Proof of (2).* Here every $\nu(i) + R - i \le (2 + C_0)b' + b' = X$, so Lemma 4.2(2) gives $0 \le \sum_{i=0}^R \log((\nu(i) + R - i)!) \le (R+1)(X \log X) \le (3 + C_0)^2 Q$. Also $\nu(0) + R + 1 \le (2 + C_0) b' + b' = X$, so $(R+1)^2 \log(\nu(0) + R + 1) \le (R+1) b' \log X \le (3 + C_0) Q \le (3 + C_0)^2 Q$. By Lemma 4.1, $|\log \mathrm{hookF}(\nu)| \le (3 + C_0)^2 Q$. Meanwhile, $S' := \sum_{i=0}^R \nu(i) \le (R+1)(2 + C_0) b'$, so $|S' \log \Omega_0| \le C_0(2 + C_0) Q$. By the triangle inequality, $|\mathrm{placeTerm}(\nu, \log \Omega_0)| \le C_n(C_0) Q$. $\square$

### 4.3 Discrete Second-Zeta Mean Bound (`b_Z2N`)

**Theorem 4.4 (Discrete Second-Zeta Mean Bound).** *For every real $C_0 \ge 0$, with $C = |C_t(C_0)| + |C_n(C_0)| + 2 C_0 \ge 0$ from Proposition 4.3, let $\iota, \sigma$ be finite types with $\sigma$ nonempty, $TT, T_2 \subseteq \iota$ disjoint subsets, $0 < N' \le N$ and $m \ge 0$ integers, $\nu : \iota \to \mathrm{Fin}(N') \to \mathbb{N}$ antitone for each $\tau \in \iota$, $A, w : \iota \to \mathbb{N}$, $a, b', L, \log T, \log g, \log \Omega_0 \in \mathbb{R}$, $\log \Omega_s : \iota \to \sigma \to \mathbb{R}$, and $\log \Theta, \log K : \sigma \to \mathbb{R}$ satisfy:*
1. $1 \le L$, $\log a \le L$, $1 \le b' \le a$, $N L \le b'$, $\log T \ge 0$, $\log g \ge 0$, and $m^2 N^2 (L + \log T + \log g) \le N b' L$;
2. *for all $\tau \in TT$: $a \le A(\tau) \le 2 a$, $\nu(\tau)(0) = A(\tau) + w(\tau)$, $w(\tau) \le 2 b'$, and $\nu(\tau)(i) \le (2 + C_0) b'$ for all $i \neq 0$;*
3. *for all $\tau \notin TT \cup T_2$ and all $i$: $\nu(\tau)(i) \le (2 + C_0) b'$;*
4. *$\mathrm{mean}_s(\log \Omega_s(\tau, s)) = \log \Omega_0$ for all $\tau \in \iota$, and $|\log \Omega_0| \le C_0 L$;*
5. *$\mathrm{mean}_s(\log \Theta) \le C_0 |\iota| N^2 L$;*
6. *for every $s \in \sigma$, $\log K(s) \le \sum_{\tau \in \iota} \mathrm{placeTerm}(\nu(\tau), \log \Omega_s(\tau, s)) + \log \Theta(s) + C_0 |\iota| m^2 N^2 (L + \log T + \log g)$.*

*Then*
$$\mathrm{mean}_s(\log K) \le \sum_{\tau \in TT} \mathrm{topTerm}(A(\tau), \log \Omega_0) + \sum_{\tau \in T_2} \mathrm{placeTerm}(\nu(\tau), \log \Omega_0) + C |\iota| N b' L.$$

*Proof.* Write $N' = R + 1$ with $R \ge 0$, $f = |\iota|$, and $G = N b' L \ge 0$. Since $R + 1 \le N$ and $L \ge 1$, we have $(R+1) b' L \le G$ and $R + 1 \le N \le N L \le b'$; also $\log b' \le \log a \le L$. Averaging hypothesis (6) over $s \in \sigma$ preserves $\le$ and commutes with the finite sum over $\tau \in \iota$. Because $\mathrm{placeTerm}(\nu(\tau), \cdot)$ is affine in its second argument, $\mathrm{mean}_s(\mathrm{placeTerm}(\nu(\tau), \log \Omega_s(\tau, s))) = \mathrm{placeTerm}(\nu(\tau), \log \Omega_0)$ by (4). Hence
$$\mathrm{mean}_s(\log K) \le \sum_{\tau \in \iota} \mathrm{placeTerm}(\nu(\tau), \log \Omega_0) + \mathrm{mean}_s(\log \Theta) + C_0 f m^2 N^2 (L + \log T + \log g).$$
Partitioning $\tau \in \iota$ using $TT \cap T_2 = \emptyset$:
- If $\tau \in TT$, Proposition 4.3(1) gives $\mathrm{placeTerm}(\nu(\tau), \log \Omega_0) \le \mathrm{topTerm}(A(\tau), \log \Omega_0) + |C_t(C_0)| G$.
- If $\tau \in T_2$, we retain $\mathrm{placeTerm}(\nu(\tau), \log \Omega_0)$.
- If $\tau \notin TT \cup T_2$, Proposition 4.3(2) gives $\mathrm{placeTerm}(\nu(\tau), \log \Omega_0) \le |C_n(C_0)| G$.

Summing over $\tau \in \iota$ yields
$$\sum_{\tau \in \iota} \mathrm{placeTerm}(\nu(\tau), \log \Omega_0) \le \sum_{\tau \in TT} \mathrm{topTerm}(A(\tau), \log \Omega_0) + \sum_{\tau \in T_2} \mathrm{placeTerm}(\nu(\tau), \log \Omega_0) + f(|C_t(C_0)| + |C_n(C_0)|) G.$$
For the two remaining terms, $N^2 L = N (N L) \le N b' \le N b' L = G$ (as $L \ge 1$) and $m^2 N^2 (L + \log T + \log g) \le G$ by (1), so $\mathrm{mean}_s(\log \Theta) \le C_0 f G$ and $C_0 f m^2 N^2(L + \log T + \log g) \le C_0 f G$. Combining all three bounds gives coefficient $|C_t(C_0)| + |C_n(C_0)| + 2 C_0 = C$. $\square$

---

## 5. Place-Averaged Log-Kernel Bound (`b_meanK`)

**Theorem 5.1 (Place-Averaged Kernel Bound).** *For all real parameters $C_n, C_{\mathrm{per}}, C_{\mathrm{th}}, C_2$, there exists a constant $C_{\mathrm{meanK}} \in \mathbb{R}$ depending only on $(C_n, C_{\mathrm{per}}, C_{\mathrm{th}}, C_2)$ such that whenever $\mathrm{adm1}(D, C_n, C_{\mathrm{per}}, x)$, $\mathrm{adm2}(D, C_n, C_{\mathrm{th}}, x)$, $\mathrm{Nums}(D, T_u, g_0, g_1, C_n, x, b, L, b', S_c, \eta)$, and $\mathrm{Wts}(D, u, C_n, x, b, b', S_c, \eta)$ hold, we have for every $j < m$:*
$$\frac{1}{|\mathrm{Hom}(LL, \mathbb{C})|} \sum_{s : LL \hookrightarrow \mathbb{C}} Z_{1,\mathrm{rhs}}(u, C_2, L, j, s) \le \sum_{t \in \mathrm{tops}(D)} \bigl(a_T(u, t) \log a_T(u, t) - a_T(u, t) - a_T(u, t) \log \Omega_0\bigr) + \mathrm{LOW}(u, j) + C_{\mathrm{meanK}} f N_m b' L.$$

*Proof.* If $C_n < 0$, then by Lemma 2.1 $\mathrm{Nums}$ is impossible, so the claim holds vacuously (e.g. with $C_{\mathrm{meanK}} = 0$). Assume $C_n \ge 0$, set
$$C_0 := C_n + 1 + |C_{\mathrm{per}}| + |C_{\mathrm{th}}| + |C_2| \ge 0,$$
and let $C_{\mathrm{meanK}}$ be the constant $C$ produced by Theorem 4.4 for $C_0$.

We instantiate Theorem 4.4 with $\iota = \mathrm{Tau}$, $\sigma = \mathrm{Hom}(LL, \mathbb{C})$ (nonempty since $LL$ is a number field), $TT = \mathrm{tops}(D)$, $T_2 = \mathrm{thicks}(D)$, $N' = N_j$, $N = N_m$, $\nu(\tau) = \nu_{\mathbb{N}}(u, \tau, j)$, $A(\tau) = \lfloor \lambda_{\mathrm{col}}(u, \tau, 0) \rfloor_{\mathbb{N}}$, $w(\tau) = \lfloor w_J(u, \tau, j) \rfloor_{\mathbb{N}}$, $a = x b$, $\log \Omega_0$ the common value of $\log \Omega_{\mathrm{mean}}(\tau)$ from $\mathrm{adm1}$, $\log \Omega_s(\tau, s) = \log \Omega(\tau, s)$, $\log \Theta(s) = \log(\theta_j(u, s)^2)$, and $\log K(s) = Z_{1,\mathrm{rhs}}(u, C_2, L, j, s)$:

1. **Disjointness and numerical bounds:** $\mathrm{tops}(D) \cap \mathrm{thicks}(D) = \emptyset$. Since $j < m$, $0 < N_j \le N_m$. By Lemma 2.1, $1 \le L$, $1 \le b' \le b \le x b$ (using $x \ge 2$), $\log(x b) \le \log(x b v) \le L$ (using $v \ge 1$), $N_m L \le b'$, $\log T_u \ge 0$, $\log(g_0 g_1) \ge 0$, and $m^2 N_m^2(L + \log T_u + \log(g_0 g_1)) \le N_m b' L$.
2. **Antitonicity:** $\nu_{\mathbb{N}}(u, \tau, j)$ is antitone by Proposition 3.2(1).
3. **Top-place coordinates ($\tau \in \mathrm{tops}(D)$):** By `Wts`(1)–(2), $\lambda_{\mathrm{col}}(u, \tau, 0) \in \mathbb{Z}$ and $x b \le \lambda_{\mathrm{col}}(u, \tau, 0) \le 2 x b$, so $A(\tau) = \lambda_{\mathrm{col}}(u, \tau, 0) = a_T(u, \tau)$ in $\mathbb{R}$. By Proposition 3.3(1) and `Wts`(7), $w_J(u, \tau, j) \ge w_J(u, \tau, 0) \ge -\lambda_{\mathrm{col}}(u, \tau, k-1) \ge b' \ge 0$. Since $w_J(u, \tau, j) = -\lambda_m(\tau)(N_j) \in \mathbb{Z}$ (Proposition 3.1(1)), $w(\tau) = w_J(u, \tau, j) \in \mathbb{N}$; moreover $\tau \notin \mathrm{thicks}(D)$, so `Wts`(5) gives $w(\tau) \le 2 b'$. At $i = 0 < k$, $\nu_{\mathbb{N}}(u, \tau, j)(0) = A(\tau) + w(\tau)$. For $i \neq 0$:
   - if $0 < i < k-1$, `Wts`(2) and `Wts`(5) give $\nu_{\mathbb{N}}(u, \tau, j)(i) \le S_c + 2 b' \le 3 b' \le (2 + C_0) b'$;
   - if $i = k - 1$, `Wts`(2) gives $\lambda_{\mathrm{col}}(u, \tau, k-1) \le -b' \le 0$, so $\nu_{\mathbb{N}}(u, \tau, j)(k-1) \le 2 b' \le (2 + C_0) b'$;
   - if $i \ge k$, Proposition 3.3(2) gives $\nu_{\mathbb{N}}(u, \tau, j)(i) \le \eta \le b' \le (2 + C_0) b'$.
4. **Thin-place coordinates ($\tau \notin \mathrm{tops}(D) \cup \mathrm{thicks}(D)$):**
   - if $i < k$, `Wts`(3) and `Wts`(5) give $\nu_{\mathbb{N}}(u, \tau, j)(i) \le C_n S_c + 2 b' \le (2 + C_n) b' \le (2 + C_0) b'$;
   - if $i \ge k$, Proposition 3.3(2) gives $\nu_{\mathbb{N}}(u, \tau, j)(i) \le \eta \le b' \le (2 + C_0) b'$.
5. **Period mean and theta average:** By `adm1`, $\mathrm{mean}_s(\log \Omega(\tau, s)) = \log \Omega_0$ and $|\log \Omega_0| \le C_{\mathrm{per}} L \le C_0 L$. By `adm2`, since $|C_{\mathrm{th}}| \le C_0$ and $0 \le f N_j N_{j+1} L \le f N_m^2 L$, we have $\mathrm{mean}_s(\log \Theta) \le C_{\mathrm{th}} f N_j N_{j+1} L \le C_0 f N_m^2 L$.
6. **Pointwise log-kernel bound:** By Proposition 3.2(3), the place sum in $Z_{1,\mathrm{rhs}}$ equals $\sum_\tau \mathrm{placeTerm}(\nu_{\mathbb{N}}(u, \tau, j), \log \Omega(\tau, s))$. Since $|C_2| \le C_0$ and $N_{j+1} \le N_m$, $E_2(j) \le C_0 f m^2 N_m^2(L + \log T_u + \log(g_0 g_1))$.

Applying Theorem 4.4 and identifying the $T_2$-sum with $\mathrm{LOW}(u, j)$ via Proposition 3.2(3) completes the proof. $\square$

---

## 6. Projection Exponent Domination (`b_Prhs_le`)

**Proposition 6.1 (Projection Exponent Domination).** *Assume $\mathrm{Nums}(D, T_u, g_0, g_1, C_n, x, b, L, b', S_c, \eta)$ and set $Y := f m N_m b' L \ge 0$. Then for every $C_P \in \mathbb{R}$,*
$$\mathrm{Prhs}(u, C_P, L, b', S_c, \eta) \le -\sum_{t \in \mathrm{tops}(D)} a_T(u, t) \log T_u + |C_P|(4 C_n + 5) Y.$$

*Proof.* By Lemma 2.1, $L \ge 1$, $C_n \ge 0$, $b' \ge 4$, $S_c \ge 1$, $\eta \ge 1$, and $S_c + \eta + m t \le b'$. Also $m \ge 2 \ge 1$, $N_m \ge 1$, $\log T_u \ge 0$, and $N_m L \le b'$. Hence $\log T_u \le C_n m L \le C_n m N_m L$ and $N_m L \le m N_m L$, so
$$0 \le \log T_u + N_m L \le (C_n + 1) m N_m L.$$
We bound each of the three nonnegative quantities multiplying $C_P$ in $\mathrm{Prhs}$:
1. Since $|\mathrm{tops}(D)| \le f$, $|\mathrm{tops}(D)| b'(\log T_u + N_m L) \le f b' (C_n + 1) m N_m L = (C_n + 1) Y$.
2. Since $S_c \ge 1$ and $S_c + \eta + m t \le b'$, we have $\eta + 3 S_c + m t \le 3(S_c + \eta + m t) \le 3 b'$, so $f(\eta + 3 S_c + m t)(\log T_u + N_m L) \le 3(C_n + 1) Y$.
3. Since $m \ge 1$ and $N_m \le N_m L \le b'$, $f N_m^2 L \le f m N_m b' L = Y$.

Using $C_P X \le |C_P| U$ whenever $0 \le X \le U$, summing the three upper bounds yields
$$|C_P|(C_n + 1) Y + 3 |C_P|(C_n + 1) Y + |C_P| Y = |C_P|(4 C_n + 5) Y. \qquad \square$$

---

## 7. Global Hecke Chain Transfer Estimate (`Conclusion4`) and Family Lift

We now combine Theorem 5.1 and Proposition 6.1 with operator-norm submultiplicativity and place-product averaging to prove `Conclusion4` and lift it across the Kudla family `FamP`.

**Lemma 7.1 (Chain Submultiplicativity and Infinite-Place Product Bound).** *Let $D, u$ satisfy `adm7` (so $\mathrm{KL}_j$ is defined for all $j < m$) and let $\mathrm{chainL}_m : \mathrm{lat}_0.V \to \mathrm{lat}_m.V$ denote the composition $\mathrm{KL}_{m-1} \circ \dots \circ \mathrm{KL}_0$ (with $\mathrm{chainL}_0 = \mathrm{id}$).*
1. *For every $v \in \mathrm{Pl}_\infty(LL)$, if $\mathrm{opSqPl}(\mathrm{lat}_j, \mathrm{lat}_{j+1}, v, \mathrm{KL}_j) \le \exp(e_j)$ for all $j < m$, then*
   $$\mathrm{opSqPl}(\mathrm{lat}_0, \mathrm{lat}_m, v, \mathrm{chainL}_m) \le \exp\left(\sum_{j=0}^{m-1} e_j\right).$$
2. *For any $a : \mathrm{Pl}_\infty(LL) \to \mathbb{R}_{\ge 0}$ and $F : \mathrm{Hom}(LL, \mathbb{C}) \to \mathbb{R}$ satisfying $a(\mathrm{pl}(s)) \le \exp(F(s))$ for all $s : LL \hookrightarrow \mathbb{C}$, we have*
   $$\prod_{v \in \mathrm{Pl}_\infty(LL)} a(v) \le \exp\Bigl(\mathrm{nPl}(LL) \cdot \mathrm{mean}_s(F)\Bigr).$$

*Proof.* (1) For any composable $LL$-linear maps $\varphi : A.V \to B.V$ and $\psi : B.V \to C.V$ where $X_B(v)$ is invertible,
$$X_C(v)^{-1} v(\mathrm{Mat}(\psi \circ \varphi)) X_A(v) = \bigl(X_C(v)^{-1} v(\mathrm{Mat}(\psi)) X_B(v)\bigr)\bigl(X_B(v)^{-1} v(\mathrm{Mat}(\varphi)) X_A(v)\bigr),$$
so submultiplicativity of the Euclidean operator norm gives $\mathrm{opSqPl}(A, C, v, \psi \circ \varphi) \le \mathrm{opSqPl}(B, C, v, \psi)\,\mathrm{opSqPl}(A, B, v, \varphi)$. Similarly $\mathrm{opSqPl}(A, A, v, \mathrm{id}) = \|I\|_{\mathrm{op}}^2 \le 1$. Induction on $j \le m$ yields (1).

(2) Since $LL$ is totally complex, every place $v \in \mathrm{Pl}_\infty(LL)$ has exactly two embeddings $s : LL \hookrightarrow \mathbb{C}$ with $\mathrm{pl}(s) = v$, so $|\mathrm{Hom}(LL, \mathbb{C})| = 2\,\mathrm{nPl}(LL)$ and $\prod_{s} a(\mathrm{pl}(s)) = \bigl(\prod_v a(v)\bigr)^2$. Multiplying $a(\mathrm{pl}(s)) \le \exp(F(s))$ over all $s$ gives
$$\left(\prod_{v \in \mathrm{Pl}_\infty(LL)} a(v)\right)^2 \le \exp\left(\sum_{s : LL \hookrightarrow \mathbb{C}} F(s)\right) = \exp\Bigl(\mathrm{nPl}(LL) \cdot \mathrm{mean}_s(F)\Bigr)^2.$$
Taking nonnegative square roots yields (2). $\square$

**Theorem 7.2 (Hecke Transfer Bound — `heckeValue_estimate_of_record_value`).** *For all real parameters $C_n, C_d, C_{\mathrm{per}}, C_{\mathrm{th}}, C_2, C_P$, set*
$$C_{\mathrm{tot}} := |C_{\mathrm{meanK}}| + |C_P|(4 C_n + 5),$$
*where $C_{\mathrm{meanK}}$ is the constant of Theorem 5.1. Whenever $D$ satisfies $\mathrm{adm1}(D, C_n, C_{\mathrm{per}}, x)$, $\mathrm{adm2}(D, C_n, C_{\mathrm{th}}, x)$, $\mathrm{Conclusion2}(D, C_n, C_d, C_2, x)$, and $\mathrm{ProjectionOperatorEstimate}(D, C_n, C_P, x)$, it satisfies $\mathrm{Conclusion4}(D, C_n, C_d, C_{\mathrm{tot}}, x)$: under $\mathrm{Nums}$, $\mathrm{Wts}$, `SgHyp`, `BeOnBd`, `ClsTie`, and any `KerData` witness $X$ with `ConjMetric`, `AdmittedGaloisConjugateKernels`, and `adm5`($C_d$),*
$$\prod_{v \in \mathrm{Pl}_\infty(LL)} \mathrm{opSqPl}\bigl(\mathrm{lat}_0, \mathrm{ptLat}, v, \mathrm{PtL} \circ \mathrm{chainL}_m\bigr) \le \exp\Biggl(\mathrm{nPl}(LL) \Biggl[ m \sum_{t \in \mathrm{tops}(D)} \bigl(a_T \log a_T - a_T - a_T \log \Omega_0\bigr) - \sum_{t \in \mathrm{tops}(D)} a_T \log T_u + \sum_{j=0}^{m-1} \mathrm{LOW}(u, j) + C_{\mathrm{tot}} f m N_m b' L \Biggr]\Biggr),$$
*where $a_T = a_T(u, t)$.*

*Proof.* For each $s : LL \hookrightarrow \mathbb{C}$, define $F(s) := \mathrm{Prhs}(u, C_P, L, b', S_c, \eta) + \sum_{j=0}^{m-1} Z_{1,\mathrm{rhs}}(u, C_2, L, j, s)$. By Lemma 7.1(1) applied to $\mathrm{PtL} \circ \mathrm{chainL}_m$, `ProjectionOperatorEstimate`, and `Conclusion2` at each step $j < m$, we have
$$\mathrm{opSqPl}\bigl(\mathrm{lat}_0, \mathrm{ptLat}, \mathrm{pl}(s), \mathrm{PtL} \circ \mathrm{chainL}_m\bigr) \le \exp(F(s)) \qquad (\forall s : LL \hookrightarrow \mathbb{C}).$$
Applying Lemma 7.1(2), it suffices to bound $\mathrm{mean}_s(F)$ by the bracketed expression. By linearity of $\mathrm{mean}_s$,
$$\mathrm{mean}_s(F) = \mathrm{Prhs}(u, C_P, L, b', S_c, \eta) + \sum_{j=0}^{m-1} \mathrm{mean}_s\bigl(Z_{1,\mathrm{rhs}}(u, C_2, L, j, \cdot)\bigr).$$
Applying Proposition 6.1 to $\mathrm{Prhs}$ and Theorem 5.1 to each summand $j \in \{0, \dots, m-1\}$, and noting that $m (C_{\mathrm{meanK}} f N_m b' L) \le |C_{\mathrm{meanK}}| f m N_m b' L$, we obtain the stated upper bound with constant $|C_{\mathrm{meanK}}| + |C_P|(4 C_n + 5) = C_{\mathrm{tot}}$. $\square$

**Theorem 7.3 (Family Transfer Lift — `familyPropZ_first_of_admissible`).** *Let $\mathrm{Fm}$ be a Kudla family datum (`FamP` $\varepsilon$). If $\mathrm{Fm}$ satisfies `admF1`, `admF2`, `ConclusionF2`, and `FamilyProjectionEstimate`, then $\mathrm{Fm}$ satisfies `FamilyEstimateFour`.*

*Proof.* Fix $C_n, C_d \in \mathbb{R}$. By the four family hypotheses, there exist constants and thresholds $(C_{\mathrm{per}}, x_1)$, $(C_{\mathrm{th}}, x_2)$, $(C_2, x_3)$, and $(C_P, x_4)$ such that for all $x \ge x_r$ with $x > \mathrm{Fm}.x_1$ and every index $i \in \mathrm{Fm}.\mathrm{Ix}(x)$, the corresponding hypothesis holds for $\mathrm{Fm}.D(x, i)$ at $(C_n, x)$ (and $(C_n, C_d, x)$ for `ConclusionF2`). Setting
$$C_{\mathrm{tot}} := |C_{\mathrm{meanK}}| + |C_P|(4 C_n + 5), \qquad x_0 := \max(\max(x_1, x_2), \max(x_3, x_4)),$$
every $x \ge x_0$ with $x > \mathrm{Fm}.x_1$ satisfies $x \ge x_1, x_2, x_3, x_4$, so Theorem 7.2 yields `Conclusion4`($\mathrm{Fm}.D(x, i), C_n, C_d, C_{\mathrm{tot}}, x$) for all $i \in \mathrm{Fm}.\mathrm{Ix}(x)$. $\square$

---

## 8. Worked Numerical Example and Exact-Rational Verification Suite

### 8.1 Worked Numerical Instance

Take $k = 5$, $m = 2$, $t = 1$, so $N_0 = 5$, $N_1 = 7$, $N_2 = 9$. Choose $f = 2$ places $\mathrm{Tau} = \{p_1, p_2\}$ with $\mathrm{tops}(D) = \{p_1\}$ and $\mathrm{thicks}(D) = \{p_2\}$, and parameterize $(C_n, C_{\mathrm{per}}, C_{\mathrm{th}}, C_2, C_P) = (1, 2, 3, 4, 3)$. Then:
- **Unified parameter:** $C_0 = 1 + 1 + 2 + 3 + 4 = 11$.
- **Second-zeta constants:** $C_t(11) = 21 + 14^2 + 11 \cdot 13 = 360$, $C_n(11) = 14^2 + 11 \cdot 13 = 339$, and $C_{\mathrm{meanK}} = 360 + 339 + 2 \cdot 11 = 721$.
- **Projection and Conclusion 4 constant:** $C_{\mathrm{tot}} = 721 + 3(4 \cdot 1 + 5) = 748$.
- **Weight integrality and tail bound:** For $\lambda_2(p_1) = (40, 12, 8, 2, -6, -10, -10, -14, -14)$, we obtain shifts $w_J(0) = 10 \le w_J(1) = 14$, giving nonnegative antitone integer tuples $\nu_{\mathbb{N}}(0) = (50, 22, 18, 12, 4)$ and $\nu_{\mathbb{N}}(1) = (54, 26, 22, 16, 8, 4, 4)$, whose tail entries beyond index $k = 5$ satisfy $4 \le \eta = 4$.

### 8.2 Exact-Rational Verification Suite

The algebraic identities, hook-product equalities, constant assemblies, trichotomy bounds, projection domination, and family threshold lifts are verified in `supplement.zip` (`supplement/meank_hecke_average.py` and `supplement/tests/test_meank_hecke_average.py`). Running `pytest -p no:cacheprovider -v -W error` in an isolated temporary directory passes all tests with zero warnings and zero skips, including an AST gate enforcing zero floating-point literals and zero banned numerical imports (`numpy`, `scipy`, `decimal`, `mpmath`).

*Verification scope:* The suite tests exact rational instances, hook-product identities, and the explicit algebraic inequalities of Sections 3–7; it does not mechanically prove the universal real-analytic quantified theorems, which are proved in prose in Sections 2–7.

---

## References

1. Accepted Paper #190 (v1): *One-sided prime estimates on power intervals and the zeros of zeta*.
2. Accepted Paper #194 (v1): *Heights of integral period maps and one-sided prime bounds on power intervals*.
3. Accepted Paper #344 (v2): *Unconditional Exceptional-Set Probability Bounds for Squarefree Characteristic Polynomials and the PropW Defect Bound*.
4. Accepted Paper #346 (v1): *Global Row-Weight Aggregation and the Spectral Defect Bound*.

---

## Appendix A. Lean 4 Formalization Anchors

For cross-checking against the released Lean 4 formalization (ALPO Lean repository, commit `e7c8972c701d3396947808ab20cc16dc14623d33`), the results proved in prose above correspond to the following declarations:

| Mathematical Result | Lean 4 Declaration | Source File |
| :--- | :--- | :--- |
| Derived Numerical Working Bounds (Lemma 2.1) | `b_nums` | `GlobalSchurBounds/IntegrableOfContinuousCircleMeasure.lean` |
| Weight Integrality and Tail Control (Props. 3.1–3.3) | `b_wJ_eq`, `b_nu_int`, `b_nuN_cast`, `b_nuN_anti`, `b_hook_nu`, `b_absQ_nu`, `b_placeTerm`, `b_wJ_mono`, `b_nu_tail` | `GlobalSchurBounds/IntegrableOfContinuousCircleMeasure.lean` |
| Hook-Product Bounds (Lemma 4.1) | `hook_product_bounds` | `LogVandermondeBounds/LogVandermondeProofs/GammaIntegralPolynomialBound.lean` |
| Top/Thin Second-Zeta Bounds (Prop. 4.3) | `second_zeta_top_bound`, `second_zeta_thin_bound` | `GL3MeanSquares/HookFormulaTorsion/SumLogFactorialRowsBounds.lean` |
| Discrete Second-Zeta Mean Bound (Thm. 4.4) | `second_zeta_mean_bound`, `b_Z2N` | `SumLogFactorialRowsBounds.lean`, `IntegrableOfContinuousCircleMeasure.lean` |
| Place-Averaged Kernel Bound (Thm. 5.1) | `b_meanK` | `GlobalSchurBounds/IntegrableOfContinuousCircleMeasure.lean` |
| Projection Exponent Domination (Prop. 6.1) | `b_Prhs_le` | `GlobalSchurBounds/IntegrableOfContinuousCircleMeasure.lean` |
| Chain Submultiplicativity & Place Product (Lemma 7.1) | `b_opNormAt_comp`, `b_opSqPl_comp`, `b_chain_le`, `b_prod_places` | `GlobalSchurBounds/IntegrableOfContinuousCircleMeasure.lean` |
| Hecke Transfer Bound (Thm. 7.2) | `heckeValue_estimate_of_record_value` | `GlobalSchurBounds/IntegrableOfContinuousCircleMeasure.lean` |
| Family Transfer Lift (Thm. 7.3) | `familyPropZ_first_of_admissible` | `GlobalSchurBounds/IntegrableOfContinuousCircleMeasure.lean` |
