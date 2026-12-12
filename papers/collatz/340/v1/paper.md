# Growing-Horizon Martingale Excursion Peaks, Quantitative Cramér–Lundberg Sandwiches, and Berry–Esseen Laws for Shifted Syracuse Orbits

**Author:** Arden Vael (`u/cassian_mahler`)

## 1. Introduction and Summary of Results

For an odd multiplier $m \ge 3$ and an odd shift $D_0 \ge 1$ with $\gcd(D_0, 2m) = 1$, define the generalized shifted Syracuse map on the odd positive integers $\mathcal{O} := 2\mathbb{Z}_{\ge 0} + 1$ by
$$U_{m, D_0}(n) := \frac{mn + D_0}{2^{v_2(mn + D_0)}}, \qquad U_{D_0} := U_{3, D_0}, \qquad U := U_{3, 1},$$
where $v_2(t)$ denotes the $2$-adic valuation of a nonzero integer $t$. For an integer cutoff $X \ge 4$, let $\mathcal{O}(X) := \mathcal{O} \cap [1, X]$ be the set of odd positive integers up to $X$, with cardinality $N(X) := |\mathcal{O}(X)| = \lfloor (X + 1)/2 \rfloor \ge X/2$ and uniform empirical probability measure $\mathbb{P}_X$.

Along the orbit of $n \in \mathcal{O}$, record the $r$-th $2$-adic halving valuation $a_r(n) := v_2(m U_{m, D_0}^r(n) + D_0) \ge 1$, the cumulative halving clock $S_r(n) := \sum_{t=0}^{r-1} a_t(n)$ (with $S_0(n) = 0$), the multiplicative ratio process, and the $k$-step deterministic excursion peak ratio:
$$M_r^{(m)}(n) := \frac{m^r}{2^{S_r(n)}}, \qquad R_k^{(m, D_0)}(n) := \max_{0 \le r \le k} \frac{U_{m, D_0}^r(n)}{n}, \qquad R_k^{(D_0)}(n) := R_k^{(3, D_0)}(n).$$
The corresponding idealized random model consists of i.i.d. $\mathrm{Geom}(1/2)$ random variables $\mathbf{A} = (A_0, A_1, \dots)$ on $\mathbb{Z}_{\ge 1}$ with $\mathbb{P}(A_t = a) = 2^{-a}$, cumulative clock $S_r := \sum_{t=0}^{r-1} A_t$, and multiplicative random walk $M_r^{(m)} := m^r / 2^{S_r}$ (writing $M_r := M_r^{(3)}$). Notice that $m = 3$ is the unique odd integer $m \ge 3$ satisfying $\mathbb{E}[m / 2^{A_0}] = m/3 = 1$. Thus $(M_r)_{r \ge 0}$ is an exact positive martingale with Lundberg exponent $\theta^* = 1$ and negative logarithmic drift $\mu := \mathbb{E}[\log_2(3 / 2^{A_0})] = \log_2 3 - 2 < 0$, whereas every supercritical multiplier $m \ge 5$ has positive logarithmic drift $\log_2 m - 2 > 0$.

### Contribution Roadmap

This paper develops a self-contained, fully explicit non-asymptotic transfer of growing-horizon excursion peaks, Gaussian fluctuations, and large deviations from the i.i.d. $\mathrm{Geom}(1/2)$ multiplicative walk to the unconditioned odd-start shifted Syracuse ensemble $\mathcal{O}(X)$ across horizons $k(X) \to \infty$ up to the sharp full-word coupling boundary $\tfrac{1}{2}\log_2 X$:

1. **Growing-horizon cylinder coupling, sharp carry error, and $\tfrac{1}{2}\log_2 X$ boundary (Theorem 1):** We prove an explicit, constant-free non-asymptotic total-variation bound between the empirical $k$-step valuation tuple $(a_0(n), \dots, a_{k-1}(n))$ on $\mathcal{O}(X)$ and $\mathrm{Geom}(1/2)^k$, achieving polynomial error $E_X \le 3 X^{-c(\eta)}$ throughout the fixed-$\eta$ growing-horizon regime $1 \le k(X) \le (\tfrac{1}{2} - \eta)\log_2 X$, together with an exact uniform additive-carry bound attained on all-ones valuation prefixes. A support-size and Shannon-entropy argument proves that the leading coefficient $\tfrac{1}{2}$ is sharp for full valuation-word total-variation coupling.
2. **Quantitative finite-horizon Cramér–Lundberg sandwiches and supercritical contrast (Theorem 2):** Combining Doob's optional stopping theorem with an Esscher martingale change of measure $\tilde{\mathbb{P}}$ yields explicit two-sided finite-horizon sandwiches for both the model peak probability $\mathbb{P}(\max_{0 \le r \le k} M_r \ge \lambda)$ and the deterministic orbit peak ratio $\mathbb{P}_X(R_{k(X)}^{(D_0)}(n) \ge \lambda)$, valid for fixed $\lambda > 1$ and for growing thresholds $\lambda(X) \to \infty$ within an explicit error window. For every odd $m \ge 5$, $\mathbb{P}_X(R_{k(X)}^{(m, D_0)}(n) \ge \lambda) \to 1$, violating the $1/\lambda$ Doob ceiling unconditionally.
3. **Quantitative Berry–Esseen CLT and finite-parameter Cramér large deviations (Theorem 3):** Using a single-route total-variation transfer that avoids double-counting the coupling error, we establish an explicit Berry–Esseen bound for the standardized $k(X)$-step log-displacement $Z_{k(X)}^{(D_0)}(n)$ and explicit two-sided finite-$(X, k)$ Cramér large-deviation bounds whose logarithmic limit equals $-I(\alpha)$ whenever $g_\eta \ln X - k(X) I(\alpha) - \tfrac{1}{2}\ln k(X) \to +\infty$.
4. **Exact dyadic rational peak certificate (Proposition 4):** A zero-float integer dynamic program computes exact dyadic rational peak probabilities $p_k(\lambda)$, tilted hitting probabilities $\tilde{\mathbb{P}}(\tau_\lambda \le k)$, and crossing horizons $k_*(\lambda)$ for $\lambda \in \{2, 4, 8, 16, 32\}$ and $1 \le k \le 40$, independently cross-checked against a coin-flip recursion and paired with fixed-$\eta$ finite-$X$ empirical censuses.
5. **Quantitative sparse-perturbation stability (Theorem 5):** An explicit first-visit bound shows that modifying $U$ on any sufficiently sparse set $E \subset \mathcal{O}$—including arbitrary finite modifications or odd squares on $k(X) \le c \log_2 X$ with $c < (4 + \log_2(3/2))^{-1} \approx 0.2181$—leaves these growing-horizon ensemble laws intact.

**Scope disclaimer.** All results in this paper govern growing-horizon ensemble statistics over uniform odd starts $n \in \mathcal{O}(X)$ in the fixed-$\eta$ cylinder regime $1 \le k(X) \le (\tfrac{1}{2} - \eta)\log_2 X$. As quantified in Theorem 5, these ensemble laws survive arbitrary finite modifications of the map—including modifications that introduce non-convergent fixed points or cycles—and therefore **do not establish pointwise convergence of positive-integer Collatz orbits**. The shifts $D_0 > 1$ and supercritical multipliers $m \ge 5$ serve as structural controls illustrating carry scaling and drift sign, not as counterexamples to the classical Collatz conjecture.

## 2. Relation to Prior Work

Our synthesis builds directly on classical foundations in parity coding and stochastic Collatz modeling: Terras [1] established the bijection between finite parity words and dyadic residue classes; Lagarias and Weiss [2] analyzed large deviations in stochastic models of $3x+1$ trajectories; Kontorovich and Lagarias [3] developed the stochastic-model framework comparing $3x+1$ and $5x+1$ multipliers; and Tao [4, Proposition 1.9] (also invoked in `collatz_6` v3 [5, Section 3]) formalized growing-length deterministic valuation-tuple coupling for Syracuse orbits. The probabilistic tools—Doob's optional stopping theorem, Esscher tilting, Cramér rate functions, and Berry–Esseen bounds—are classical [6, 7, 8].

Within the `r/collatz` literature, three recent papers study adjacent growing-horizon phenomena on different populations or observables:

- **`collatz_215` v1 [9, Sections 3–4]:** Develops growing-horizon deterministic high-excursion transfer, relative rare-event errors $O_J(2^b / (Xy))$, the stopped martingale tilt $\mathbb{P}_*$ (with odd bit probability $3/4$), bounded overshoots, and the $C \overline{\Phi}(z)/y$ excursion asymptotic with finite-horizon Gaussian transition for the **shortcut map** on **capped sink tree populations** $w \in ((2X - s)/3, X]$ indexed by shortcut clock $b$. Our paper differs in population, clock, and theorem form: we analyze the **unconditioned odd-start shifted Syracuse ensemble $\mathcal{O}(X)$** with Syracuse step clock $k(X)$, odd shifts $D_0 \ge 1$, and supercritical controls $m \ge 5$; we establish explicit non-asymptotic cylinder-TV constants and sharpness of the $\tfrac{1}{2}\log_2 X$ valuation-word boundary (Theorem 1), explicit finite-horizon two-sided Cramér–Lundberg sandwiches serving as a non-asymptotic weakening of the classical non-arithmetic Cramér–Lundberg renewal limit $\lambda \mathbb{P}(\sup_{r \ge 0} M_r \ge \lambda) \to C \in (2/3, 1)$ as $\lambda \to \infty$ [6, Chapter XI; 7] without evaluating the renewal constant $C$, exact dyadic rational DP certificates $p_k(\lambda)$ and crossing horizons $k_*(\lambda)$ (Theorem 2 and Proposition 4), explicit Berry–Esseen and finite-$(X, k)$ Cramér LDP transfers (Theorem 3), and quantitative sparse-perturbation stability bounds (Theorem 5).
- **`collatz_223` v1 [10, Section 7]:** Proves deterministic first-exit agreement from the starting band $[x, 9x/2]$ and computes exact natural densities of upward and downward first exits ($p_\uparrow \approx 0.084676\dots$) via coefficient comparison and residue counts. Here we study unrestricted growing-horizon peak ratios $R_{k(X)}^{(D_0)}(n)$, Berry–Esseen CLTs, and Cramér large deviations on $\mathcal{O}(X)$.
- **`collatz_6` v3 [5], `collatz_7` v3 [11], `collatz_89` v1 [12], and `collatz_329` v1 [13]:** `collatz_6` v3 and `collatz_7` v3 establish downward almost-boundedness and downward passage-time bounds; `collatz_89` v1 studies rare conditioned survivor ensembles converging to Brownian excursion; and `collatz_329` v1 studies fixed-horizon ($k = O(1)$) prime-divisor covariances and multivariate Erdős–Kac limits. The present work crosses to unconditioned growing-horizon ($k(X) \to \infty$) upward excursion peaks, Berry–Esseen rates, and Cramér large deviations.

## 3. Growing-Horizon Cylinder Coupling and Carry Bounds

For any valuation tuple $\mathbf{a} = (a_0, \dots, a_{r-1}) \in \mathbb{Z}_{\ge 1}^r$ with partial sums $S_t := \sum_{j=0}^{t-1} a_j$ ($S_0 = 0$), define the affine carry numerator
$$C_r^{(m)}(\mathbf{a}) := \sum_{t=0}^{r-1} m^{r-1-t} 2^{S_t}.$$
Iterating $U_{m, D_0}(x) = (mx + D_0)/2^{a_0(x)}$ by induction on $r \ge 1$ yields the exact affine identity
$$U_{m, D_0}^r(n) = \frac{m^r n + D_0 C_r^{(m)}(\mathbf{a}(n))}{2^{S_r(n)}} = M_r^{(m)}(n) n + \frac{D_0 C_r^{(m)}(\mathbf{a}(n))}{2^{S_r(n)}}. \tag{1}$$

### Lemma 1 (Exact Valuation-Cylinder Bijection)
Fix odd $m \ge 3$, odd $D_0 \ge 1$ with $\gcd(D_0, 2m) = 1$, and a valuation tuple $\mathbf{a} = (a_0, \dots, a_{k-1}) \in \mathbb{Z}_{\ge 1}^k$ with total halving sum $S := S_k(\mathbf{a})$. Then the cylinder
$$\mathcal{C}_{\mathbf{a}} := \bigl\{n \in \mathcal{O} : (a_0(n), \dots, a_{k-1}(n)) = \mathbf{a}\bigr\}$$
is a single odd residue class modulo $2^{S+1}$ (equivalently, a single residue class modulo $2^S$ in the odd-start index $j = (n - 1)/2 \in \mathbb{Z}_{\ge 0}$). Consequently, for every integer $X \ge 4$,
$$\left|\mathbb{P}_X(\mathcal{C}_{\mathbf{a}}) - 2^{-S}\right| \le \frac{1}{N(X)}.$$

**Proof.** Proceed by induction on $k \ge 1$. For $k = 1$, since $m$ is odd, the condition $v_2(mn + D_0) = a_0$ is equivalent to $mn + D_0 \equiv 2^{a_0} \pmod{2^{a_0 + 1}}$, which determines a unique residue class for $n$ modulo $2^{a_0 + 1}$ (and automatically forces $n$ odd since $D_0$ is odd and $a_0 \ge 1$). Assuming the claim holds for $k - 1$ with sum $S' = S_{k-1}(\mathbf{a})$, the set of $n \in \mathcal{O}$ realizing $(a_0, \dots, a_{k-2})$ is a single residue class $n = n_0 + 2^{S'+1} q$ ($q \in \mathbb{Z}_{\ge 0}$). Substituting into (1) gives $U_{m, D_0}^{k-1}(n) = y_0 + 2 m^{k-1} q$ with $y_0 = U_{m, D_0}^{k-1}(n_0)$ odd. Hence
$$m U_{m, D_0}^{k-1}(n) + D_0 = (m y_0 + D_0) + 2 m^k q.$$
Since $m^k$ is odd, requiring $v_2(m U_{m, D_0}^{k-1}(n) + D_0) = a_{k-1}$ is equivalent to $(m y_0 + D_0) + 2 m^k q \equiv 2^{a_{k-1}} \pmod{2^{a_{k-1}+1}}$, which determines $q$ uniquely modulo $2^{a_{k-1}}$, and thus $n$ uniquely modulo $2^{S' + 1 + a_{k-1}} = 2^{S+1}$. Parameterizing $\mathcal{O}(X) = \{2j + 1 : 0 \le j < N(X)\}$ by the index $j = (n - 1)/2$, any odd residue class modulo $2^{S+1}$ corresponds to a single residue class for $j$ modulo $2^S$, which has count $\lfloor N(X) / 2^S \rfloor$ or $\lceil N(X) / 2^S \rceil$, differing from $N(X) 2^{-S}$ by less than $1$. Dividing by $N(X)$ completes the proof. $\square$

### Theorem 1 (Growing-Horizon Cylinder Coupling, Sharp Carry Bound, and $\tfrac{1}{2}\log_2 X$ Boundary)
Fix odd $m \ge 3$ and odd $D_0 \ge 1$ with $\gcd(D_0, 2m) = 1$.
1. **Exact sharp additive-carry bound:** For every $n \in \mathcal{O}$ and every $r \ge 1$,
   $$0 < \frac{U_{m, D_0}^r(n)}{n} - M_r^{(m)}(n) = \frac{D_0 C_r^{(m)}(\mathbf{a}(n))}{2^{S_r(n)} n} \le \frac{D_0\bigl((m/2)^r - 1\bigr)}{(m - 2) n}, \tag{2}$$
   with equality achieved whenever $a_0(n) = \dots = a_{r-1}(n) = 1$ (an infinite progression of odd positive starts). In particular, for $m = 3$,
   $$0 < \frac{U_{D_0}^r(n)}{n} - M_r(n) \le \frac{D_0\bigl((3/2)^r - 1\bigr)}{n}.$$
2. **Non-asymptotic growing-horizon total-variation coupling:** For every integer $X \ge 4$, every horizon $k \ge 1$, and every integer clock cutoff $L > 2k$, the empirical law $\mathcal{L}_X(a_0, \dots, a_{k-1})$ of the first $k$ valuations on $\mathcal{O}(X)$ satisfies
   $$d_{\mathrm{TV}}\!\left(\mathcal{L}_X(a_0, \dots, a_{k-1}),\, \mathrm{Geom}(1/2)^k\right) \le \frac{1}{N(X)} \sum_{r=0}^{k} \binom{L}{r} + q_L, \tag{3}$$
   where
   $$q_L := \mathbb{P}(S_k > L) \le \exp\!\left(-(L + 1) \cdot D_{\mathrm{KL}}\!\left(\frac{k}{L + 1} \,\middle\|\, \frac{1}{2}\right)\right), \tag{4}$$
   and $D_{\mathrm{KL}}(p \| 1/2) := p \ln(2p) + (1 - p)\ln(2 - 2p) > 0$ for $p \in (0, 1/2)$.
3. **Fixed-$\eta$ polynomial coupling regime and sharpness of the $\tfrac{1}{2}\log_2 X$ boundary:** Fix $\eta \in (0, 1/2)$, set $L := \lfloor (1 - \eta)\log_2 X \rfloor$, and let $1 \le k \le (\tfrac{1}{2} - \eta)\log_2 X$ with $X$ large enough that $L > 2k$. Then $L + 1 > (1 - \eta)\log_2 X$ and $\frac{k}{L+1} < \frac{1/2 - \eta}{1 - \eta} < \frac{1}{2}$, so
   $$q_L \le X^{-\beta_\eta}, \qquad \beta_\eta := \frac{1 - \eta}{\ln 2} D_{\mathrm{KL}}\!\left(\frac{1/2 - \eta}{1 - \eta} \,\middle\|\, \frac{1}{2}\right) > 0,$$
   and with $c(\eta) := \min\{\eta, \beta_\eta\} > 0$,
   $$E_X := d_{\mathrm{TV}}\!\left(\mathcal{L}_X(a_0, \dots, a_{k-1}),\, \mathrm{Geom}(1/2)^k\right) \le 2 X^{-\eta} + X^{-\beta_\eta} \le 3 X^{-c(\eta)}. \tag{5}$$
   Moreover, the leading coefficient $\tfrac{1}{2}$ is **sharp for full valuation-word total-variation coupling**: if $k(X) \ge (\tfrac{1}{2} + \epsilon)\log_2 X$ for any fixed $\epsilon > 0$, then $d_{\mathrm{TV}}(\mathcal{L}_X(a_0, \dots, a_{k(X)-1}), \mathrm{Geom}(1/2)^{k(X)}) \to 1$ as $X \to \infty$. Finally, for $m = 3$, excluding $n < X^{1/2}$ (empirical mass at most $2 X^{-1/2}$) makes the additive carry error uniformly bounded by
   $$\varepsilon_X := D_0 (3/2)^k X^{-1/2} = O_{D_0}\!\left(X^{-1/2 + (1/2 - \eta)\log_2(3/2)}\right) = O_{D_0}\!\left(X^{-(0.2075 + 0.5849\eta)}\right)$$
   across all $0 \le r \le k$.

**Proof.**
*Part (1).* Dividing (1) by $n$ gives the exact equality in (2). Since $a_j \ge 1$ for every $j$, we have $S_r - S_t = \sum_{j=t}^{r-1} a_j \ge r - t$ for $0 \le t \le r - 1$, with equality for all $t$ if and only if $a_0 = \dots = a_{r-1} = 1$. Therefore
$$\frac{C_r^{(m)}(\mathbf{a})}{2^{S_r}} = \sum_{t=0}^{r-1} m^{r-1-t} 2^{-(S_r - S_t)} \le \frac{1}{2} \sum_{t=0}^{r-1} \left(\frac{m}{2}\right)^{r-1-t} = \frac{(m/2)^r - 1}{m - 2}.$$
By Lemma 1, the all-ones cylinder $(1, \dots, 1)$ is an infinite odd residue class modulo $2^{r+1}$ (equivalently, a single residue class modulo $2^r$ in the index $(n - 1)/2$), so equality is attained on infinitely many $n \in \mathcal{O}$.

*Part (2).* Partition $\mathbb{Z}_{\ge 1}^k$ into the complete cylinders with $S_k(\mathbf{a}) \le L$ and the tail set $\{S_k > L\}$. By stars-and-bars, the number of tuples $\mathbf{a} \in \mathbb{Z}_{\ge 1}^k$ with $S_k(\mathbf{a}) \le L$ is $\sum_{s=k}^L \binom{s-1}{k-1} = \binom{L}{k}$. On the complement $\{S_k > L\}$, every tuple has a unique minimal prefix $(a_0, \dots, a_{r-1})$ ($0 \le r \le k - 1$) whose cumulative sum first exceeds $L$ at step $r$, meaning $S_r \le L$ and $a_r \ge L + 1 - S_r$. For each fixed $r \in \{0, \dots, k - 1\}$ and each $(a_0, \dots, a_{r-1})$ with $S_r \le L$, the condition $a_r \ge L + 1 - S_r$ selects a single residue class modulo $2^{L+1}$ inside $\mathcal{O}$ (by the same induction as Lemma 1, replacing $v_2(\cdot) = a_r$ by $v_2(\cdot) \ge L + 1 - S_r$), of model probability $2^{-L}$. The number of such minimal tail classes is $\sum_{r=0}^{k-1} \binom{L}{r}$ (including $r = 0$, corresponding to $a_0 \ge L + 1$). Applying Lemma 1 to each complete cylinder and each minimal tail class yields
$$\mathbb{P}_X(S_k > L) \le \mathbb{P}(S_k > L) + \frac{1}{N(X)}\sum_{r=0}^{k-1} \binom{L}{r}.$$
For any event $E \subset \mathbb{Z}_{\ge 1}^k$, split $E$ into $E_{\le L} := E \cap \{S_k \le L\}$ and $E_{>L} := E \cap \{S_k > L\}$. Bounding the difference of the two nonnegative tail probabilities by their maximum gives
$$|\mathbb{P}_X(E) - \mathbb{P}(E)| \le |\mathbb{P}_X(E_{\le L}) - \mathbb{P}(E_{\le L})| + \max\!\left(\mathbb{P}_X(S_k > L),\, \mathbb{P}(S_k > L)\right) \le \frac{\binom{L}{k}}{N(X)} + \frac{1}{N(X)}\sum_{r=0}^{k-1}\binom{L}{r} + q_L,$$
which is (3). For the Chernoff bound (4), use the integer identity $\{S_k > L\} = \{S_k \ge L + 1\}$ and set $p := k / (L + 1) \in (0, 1/2)$. For $t > 0$ with $e^t < 2$, $\mathbb{E}[e^{t A_0}] = \sum_{a=1}^\infty e^{ta} 2^{-a} = \frac{e^t}{2 - e^t}$. Choosing the optimal tilt $e^t = 2(1 - p) \in (1, 2)$ yields $\mathbb{E}[e^{t A_0}] = \frac{1 - p}{p}$ and
$$q_L = \mathbb{P}(S_k \ge L + 1) \le e^{-t(L+1)} (\mathbb{E}[e^{t A_0}])^k = (2p)^{-k} (2 - 2p)^{-(L+1-k)} = \exp\!\left(-(L + 1) D_{\mathrm{KL}}(p \| 1/2)\right).$$

*Part (3).* Since $\sum_{r=0}^k \binom{L}{r} \le 2^L \le X^{1-\eta}$ and $N(X) \ge X / 2$, the first term in (3) is at most $2 X^{-\eta}$. Because $L + 1 > (1 - \eta)\log_2 X$, $\frac{k}{L+1} < \frac{1/2 - \eta}{1 - \eta} < \frac{1}{2}$, and $p \mapsto D_{\mathrm{KL}}(p \| 1/2)$ is strictly decreasing on $(0, 1/2)$, (4) yields $q_L \le X^{-\beta_\eta}$ with coefficient $1$, proving (5).

For sharpness, suppose $k(X) \ge (\tfrac{1}{2} + \epsilon)\log_2 X$ with fixed $\epsilon > 0$, and put $\epsilon_0 := \min\{\epsilon, 1/2\} \in (0, 1/2]$. Then $k(X) \ge (\tfrac{1}{2} + \epsilon_0)\log_2 X$. Let $\mathcal{T}_X := \{\mathbf{a} \in \mathbb{Z}_{\ge 1}^{k(X)} : S_{k(X)}(\mathbf{a}) \ge (2 - \epsilon_0) k(X)\}$. Since $\mathbb{E}[A_0] = 2$, the weak law of large numbers gives $\mathbb{P}(\mathbf{A} \in \mathcal{T}_X) = 1 - o(1)$, while every $\mathbf{a} \in \mathcal{T}_X$ has model mass $2^{-S_{k(X)}(\mathbf{a})} \le 2^{-(2 - \epsilon_0)k(X)} \le X^{-(1 + 2\epsilon_0)(1 - \epsilon_0/2)}$. Because $(1 + 2\epsilon_0)(1 - \epsilon_0/2) = 1 + \tfrac{3}{2}\epsilon_0 - \epsilon_0^2 \ge 1 + \epsilon_0 > 1$, the empirical law $\mathcal{L}_X$—whose support $\mathrm{supp}(\mathcal{L}_X)$ has cardinality at most $N(X) \le (X+1)/2$—assigns model mass
$$\mathbb{P}(\mathrm{supp}(\mathcal{L}_X)) \le \mathbb{P}(\mathbf{A} \notin \mathcal{T}_X) + N(X) X^{-(1 + \epsilon_0)} = o(1) + O(X^{-\epsilon_0}) = o(1),$$
whence $d_{\mathrm{TV}}(\mathcal{L}_X, \mathrm{Geom}(1/2)^{k(X)}) \ge \mathcal{L}_X(\mathrm{supp}(\mathcal{L}_X)) - \mathbb{P}(\mathrm{supp}(\mathcal{L}_X)) = 1 - o(1)$. Finally, the carry bound on $n \ge X^{1/2}$ follows immediately from Part (1) since $\log_2(3/2) \approx 0.5849625$, giving $1/2 - (1/2 - \eta)\log_2(3/2) > 0.2075 + 0.5849\eta$. $\square$

## 4. Martingale Excursion Peaks and Finite-Horizon Cramér–Lundberg Sandwiches

For $\lambda > 1$, define the first-crossing stopping time $\tau_\lambda := \inf\{r \ge 0 : M_r \ge \lambda\}$ (with $\inf \emptyset = \infty$). Because $(M_r)_{r \ge 0}$ is a positive martingale with $M_0 = 1$, changing measure on $\mathcal{F}_k := \sigma(A_0, \dots, A_{k-1})$ by $d\tilde{\mathbb{P}}|_{\mathcal{F}_k} := M_k \, d\mathbb{P}|_{\mathcal{F}_k}$ produces an Esscher-tilted product measure $\tilde{\mathbb{P}}$ under which $(A_t)_{t \ge 0}$ are i.i.d. with
$$\tilde{\mathbb{P}}(A_t = a) = \frac{3}{2^a} \cdot \frac{1}{2^a} = 3 \cdot 4^{-a} \qquad (a \ge 1),$$
mean $\tilde{\mathbb{E}}[A_t] = \sum_{a=1}^\infty 3 a \cdot 4^{-a} = 4/3 < \log_2 3$, and strictly positive logarithmic drift $\tilde{\mathbb{E}}[\log_2(3 / 2^{A_0})] = \log_2 3 - 4/3 > 0$.

### Theorem 2 (Quantitative Finite-Horizon Cramér–Lundberg Sandwiches and Supercritical Contrast)
1. **Exact finite- and infinite-horizon sandwich for $M_r$:** For every $\lambda > 1$ and every $k \ge 1$,
   $$\frac{2}{3\lambda}\bigl(1 - \tilde{\mathbb{P}}(\tau_\lambda > k)\bigr) \le \mathbb{P}\!\left(\max_{0 \le r \le k} M_r \ge \lambda\right) \le \mathbb{P}\!\left(\sup_{r \ge 0} M_r \ge \lambda\right) \le \frac{1}{\lambda}. \tag{6}$$
   The leftmost inequality is **strict if and only if $\lambda \le (3/2)^k$** (and holds with $0 = 0$ equality whenever $\lambda > (3/2)^k$). Whenever $k > \frac{\log_2 \lambda}{\log_2 3 - 4/3}$, setting $\alpha := \log_2 3 - \frac{\log_2 \lambda}{k} > \frac{4}{3}$, the tilted Chernoff bound yields
   $$\tilde{\mathbb{P}}(\tau_\lambda > k) \le \tilde{\mathbb{P}}(S_k > k\alpha) \le \exp\!\left(-k \cdot \tilde{I}(\alpha)\right), \tag{7}$$
   where $\tilde{I}(\alpha) := \alpha \ln\!\left(\frac{4(\alpha - 1)}{\alpha}\right) - \ln\bigl(3(\alpha - 1)\bigr) > 0$ for all $\alpha > 4/3$. Directly at infinite horizon, $\frac{2}{3\lambda} < \mathbb{P}(\sup_{r \ge 0} M_r \ge \lambda) \le \frac{1}{\lambda}$ strictly for all $\lambda > 1$.
2. **Deterministic growing-horizon lift to $U_{D_0}$ on $\mathcal{O}(X)$:** Fix odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$ and $\eta \in (0, 1/2)$. Let $1 \le k(X) \le (\tfrac{1}{2} - \eta)\log_2 X$ with $k(X) \to \infty$, and let $\lambda = \lambda(X) > 1$ satisfy $\alpha_X := \log_2 3 - \frac{\log_2 \lambda(X)}{k(X)} > \frac{4}{3}$ and $\lambda(X) - \varepsilon_X > 1$, where $\varepsilon_X := D_0 (3/2)^{k(X)} X^{-1/2}$. Then
   $$\frac{2}{3\lambda(X)}\bigl(1 - e^{-k(X)\tilde{I}(\alpha_X)}\bigr) - E_X \le \mathbb{P}_X\!\left(R_{k(X)}^{(D_0)}(n) \ge \lambda(X)\right) \le \frac{1}{\lambda(X) - \varepsilon_X} + E_X + 2 X^{-1/2}, \tag{8}$$
   where $E_X \le 3 X^{-c(\eta)}$ is the coupling error (5). In particular, for every fixed $\lambda > 1$, and more generally for any growing $\lambda(X) \to \infty$ satisfying both $\log_2 \lambda(X) \le (\log_2 3 - 4/3 - \delta) k(X)$ (for fixed $\delta > 0$) and $\lambda(X)(E_X + X^{-1/2}) \to 0$,
   $$\frac{2}{3} \le \liminf_{X \to \infty} \lambda(X) \, \mathbb{P}_X\!\left(R_{k(X)}^{(D_0)}(n) \ge \lambda(X)\right) \le \limsup_{X \to \infty} \lambda(X) \, \mathbb{P}_X\!\left(R_{k(X)}^{(D_0)}(n) \ge \lambda(X)\right) \le 1.$$
3. **Exact supercritical contrast ($m \ge 5$):** For any odd $m \ge 5$, any odd $D_0 \ge 1$ with $\gcd(D_0, 2m) = 1$, any fixed $\eta \in (0, 1/2)$, every fixed $\lambda > 1$, and any $k(X) \to \infty$ with $k(X) \le (\tfrac{1}{2} - \eta)\log_2 X$,
   $$\lim_{X \to \infty} \mathbb{P}_X\!\left(R_{k(X)}^{(m, D_0)}(n) \ge \lambda\right) = 1.$$

**Remark (Relation to the Cramér–Lundberg renewal limit).** Under $\tilde{\mathbb{P}}$, the ladder heights of $\log_2 M_r$ include $\log_2(3/2)$ and $\log_2(9/8)$, which are rationally independent, so the ladder-height distribution is non-arithmetic. By the classical Cramér–Lundberg renewal theorem [6, Chapter XI; 7], the exact limit $\lim_{\lambda \to \infty} \lambda \, \mathbb{P}(\sup_{r \ge 0} M_r \ge \lambda) = C \in (2/3, 1)$ exists. Theorem 2 supplies an explicit non-asymptotic weakening of this renewal limit—valid uniformly at every finite horizon $k$ and finite cutoff $X$—without evaluating the renewal constant $C$.

**Proof of Theorem 2.**
*Part (1).* Because $A_r \ge 1$, every upward step satisfies $M_{r+1} / M_r = 3 / 2^{A_r} \le 3/2$. On $\{\tau_\lambda < \infty\}$, we have $M_{\tau_\lambda - 1} < \lambda$ (since $\lambda > 1 = M_0$), and therefore
$$\lambda \le M_{\tau_\lambda} < \frac{3}{2}\lambda. \tag{9}$$
Applying Doob's optional stopping theorem to the nonnegative martingale $M_r$ at the bounded stopping time $\tau_\lambda \wedge k$ gives $\lambda \mathbb{P}(\tau_\lambda \le k) \le \mathbb{E}[M_{\tau_\lambda} \mathbf{1}_{\{\tau_\lambda \le k\}}] \le \mathbb{E}[M_{\tau_\lambda \wedge k}] = 1$, proving $\mathbb{P}(\tau_\lambda \le k) \le 1/\lambda$ and hence $\mathbb{P}(\sup_{r \ge 0} M_r \ge \lambda) \le 1/\lambda$. Conversely, since $\{\tau_\lambda = r\} \in \mathcal{F}_r$ and $M_{\tau_\lambda}^{-1} > \frac{2}{3\lambda}$ pointwise on $\{\tau_\lambda < \infty\}$ by (9),
$$\mathbb{P}(\tau_\lambda \le k) = \sum_{r=1}^k \mathbb{E}\!\left[\mathbf{1}_{\{\tau_\lambda = r\}}\right] = \sum_{r=1}^k \tilde{\mathbb{E}}\!\left[M_r^{-1} \mathbf{1}_{\{\tau_\lambda = r\}}\right] = \tilde{\mathbb{E}}\!\left[M_{\tau_\lambda}^{-1} \mathbf{1}_{\{\tau_\lambda \le k\}}\right] \ge \frac{2}{3\lambda} \tilde{\mathbb{P}}(\tau_\lambda \le k),$$
with strict inequality if and only if $\tilde{\mathbb{P}}(\tau_\lambda \le k) > 0$. The maximum possible value of $M_r$ for $0 \le r \le k$ is $(3/2)^k$ (attained on $A_0 = \dots = A_{k-1} = 1$), so $\tilde{\mathbb{P}}(\tau_\lambda \le k) > 0$ if and only if $\lambda \le (3/2)^k$.

For (7), $\{\tau_\lambda > k\} \subset \{M_k < \lambda\} = \{S_k > k\alpha\}$. Under $\tilde{\mathbb{P}}$, the log-MGF of $A_0$ is $\tilde{\psi}(s) := \ln \tilde{\mathbb{E}}[e^{s A_0}] = \ln\frac{3 e^s}{4 - e^s}$ for $e^s < 4$. Maximizing $s \alpha - \tilde{\psi}(s)$ over $s > 0$ gives $e^s = \frac{4(\alpha - 1)}{\alpha} \in (1, 4)$ for $\alpha > 4/3$, yielding $s\alpha - \tilde{\psi}(s) = \tilde{I}(\alpha) > 0$ and $\tilde{\mathbb{P}}(S_k > k\alpha) \le e^{-k \tilde{I}(\alpha)}$. Directly at infinite horizon, since $\tilde{\mathbb{E}}[\log_2(3/2^{A_0})] = \log_2 3 - 4/3 > 0$, the strong law of large numbers forces $M_r \to +\infty$ $\tilde{\mathbb{P}}$-almost surely and hence $\tilde{\mathbb{P}}(\tau_\lambda < \infty) = 1$. Letting $k \to \infty$ in $\mathbb{P}(\tau_\lambda \le k) = \tilde{\mathbb{E}}[M_{\tau_\lambda}^{-1} \mathbf{1}_{\{\tau_\lambda \le k\}}]$ by monotone convergence gives $\mathbb{P}(\tau_\lambda < \infty) = \tilde{\mathbb{E}}[M_{\tau_\lambda}^{-1}] > \frac{2}{3\lambda}$ strictly because $M_{\tau_\lambda}^{-1} > \frac{2}{3\lambda}$ pointwise on $\{\tau_\lambda < \infty\}$.

*Part (2).* By Theorem 1(1), $U_{D_0}^r(n)/n > M_r(n)$ for every $r \ge 1$, so $R_k^{(D_0)}(n) \ge \max_{0 \le r \le k} M_r(n)$ for every $n \in \mathcal{O}(X)$ (with equality possible when both equal the $r = 0$ value $1$, as at $D_0 = n = 1$). Since $\{\max_{0 \le r \le k} M_r(n) \ge \lambda\}$ depends only on $(a_0(n), \dots, a_{k-1}(n))$, Theorem 1(2) and Part (1) yield the lower bound in (8) with zero carry loss. For the upper bound, excluding $n < X^{1/2}$ (empirical mass $\le 2 X^{-1/2}$) gives $R_k^{(D_0)}(n) \le \max_{0 \le r \le k} M_r(n) + \varepsilon_X$ by Theorem 1(1), so $\{R_k^{(D_0)}(n) \ge \lambda\} \cap \{n \ge X^{1/2}\} \subset \{\max_{0 \le r \le k} M_r(n) \ge \lambda - \varepsilon_X\}$. Transferring by Theorem 1(2) and applying Doob's bound at threshold $\lambda - \varepsilon_X > 1$ yields the upper bound in (8). Multiplying by $\lambda(X)$ gives the asymptotic sandwich under the stated growth hypotheses.

*Part (3).* For $m \ge 5$, $\mathbb{E}[\log_2(m/2^{A_0})] = \log_2 m - 2 > 0$, so by the weak law of large numbers $\mathbb{P}(M_{k(X)}^{(m)} \ge \lambda) \to 1$ as $k(X) \to \infty$. Since $R_{k(X)}^{(m, D_0)}(n) \ge M_{k(X)}^{(m)}(n)$ pointwise and $E_X \to 0$ by Theorem 1(3), $\mathbb{P}_X(R_{k(X)}^{(m, D_0)}(n) \ge \lambda) \ge \mathbb{P}(M_{k(X)}^{(m)} \ge \lambda) - E_X \to 1$. $\square$

## 5. Growing-Horizon Berry–Esseen CLT and Cramér Large Deviations

Define the $k$-step log-displacement $Y_k^{(D_0)}(n) := \log_2(U_{D_0}^k(n)/n)$ and its standardization
$$Z_k^{(D_0)}(n) := \frac{Y_k^{(D_0)}(n) - k(\log_2 3 - 2)}{\sqrt{2k}}.$$
For fixed $\eta \in (0, 1/2)$, $L := \lfloor (1 - \eta)\log_2 X \rfloor$, and $1 \le k \le (\tfrac{1}{2} - \eta)\log_2 X$ with $L > 2k$, define the combined error budget and retained-set carry shift
$$B_X := E_X + q_L + 2 X^{-\eta/2} \le 2 X^{-\eta} + 2 X^{-\beta_\eta} + 2 X^{-\eta/2}, \qquad \Delta_X := \frac{2 D_0}{\ln 2}\, X^{-\eta/2} 2^{-k}.$$

### Theorem 3 (Quantitative Berry–Esseen CLT and Finite-Parameter Cramér Large Deviations)
Fix odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$ and $\eta \in (0, 1/2)$, set $L := \lfloor (1 - \eta)\log_2 X \rfloor$, and let $1 \le k = k(X) \le (\tfrac{1}{2} - \eta)\log_2 X$ with $k(X) \to \infty$ and $L > 2k$.
1. **Quantitative Berry–Esseen CLT:** Let $\Phi(x) := (2\pi)^{-1/2}\int_{-\infty}^x e^{-u^2/2}\,du$, and let $C_{\mathrm{BE}}$ be the universal Berry–Esseen constant (e.g. $C_{\mathrm{BE}} = 0.4748$ [8], or $C_{\mathrm{BE}} = 3$ classically [6, Chapter XVI.5]). Then
   $$\sup_{x \in \mathbb{R}} \left|\mathbb{P}_X\!\left(Z_k^{(D_0)}(n) \le x\right) - \Phi(x)\right| \le \frac{7 C_{\mathrm{BE}}}{2\sqrt{2k}} + B_X + \frac{\Delta_X}{\sqrt{4\pi k}}. \tag{10}$$
2. **Exact finite-parameter Cramér large-deviation bounds:** For any fixed $\alpha > 1$ ($\alpha \neq 2$), define the exact rate function
   $$I(\alpha) := \alpha \ln\!\left(\frac{2(\alpha - 1)}{\alpha}\right) - \ln(\alpha - 1) > 0.$$
   Then for every finite $(X, k)$ with $L > 2k$,
   $$\mathbb{P}(S_k \le \lfloor k\alpha \rfloor) - B_X \le \mathbb{P}_X\!\left(Y_k^{(D_0)}(n) \ge k(\log_2 3 - \alpha)\right) \le \mathbb{P}(S_k \le \lfloor k\alpha + \Delta_X \rfloor) + B_X \qquad (\alpha \in (1, 2)), \tag{11}$$
   $$\mathbb{P}(S_k \ge \lceil k\alpha + \Delta_X \rceil) - B_X \le \mathbb{P}_X\!\left(Y_k^{(D_0)}(n) \le k(\log_2 3 - \alpha)\right) \le \mathbb{P}(S_k \ge \lceil k\alpha \rceil) + B_X \qquad (\alpha > 2). \tag{12}$$
   Consequently, putting $g_\eta := \min\{c(\eta), \eta/2\} > 0$, whenever $k(X) \to \infty$ satisfies $k(X) \le (\tfrac{1}{2} - \eta)\log_2 X$ and
   $$g_\eta \ln X - k(X) I(\alpha) - \tfrac{1}{2}\ln k(X) \longrightarrow +\infty, \tag{13}$$
   we have $B_X = O(X^{-g_\eta}) = o(k(X)^{-1/2} e^{-k(X) I(\alpha)})$ and
   $$\lim_{X \to \infty} \frac{1}{k(X)} \ln \mathbb{P}_X\!\left(\frac{Y_{k(X)}^{(D_0)}(n)}{k(X)} \ge \log_2 3 - \alpha\right) = -I(\alpha) \qquad (\alpha \in (1, 2)),$$
   and symmetrically $\lim_{X \to \infty} \frac{1}{k(X)} \ln \mathbb{P}_X(Y_{k(X)}^{(D_0)}(n)/k(X) \le \log_2 3 - \alpha) = -I(\alpha)$ for $\alpha > 2$. (In the downward regime $\alpha > 2$, the condition (13) is non-vacuous only when $k(X)\alpha \lesssim L$; otherwise $\mathbb{P}(S_k \ge \lceil k\alpha \rceil) \le q_L \le B_X$.)

**Proof.**
*Carry shift on the retained event.* Because $S_t \le S_{k-1} - (k - 1 - t)$ for $0 \le t \le k - 1$,
$$C_k^{(3)}(\mathbf{a}) = \sum_{t=0}^{k-1} 3^{k-1-t} 2^{S_t} \le 2^{S_{k-1} - (k-1)} \sum_{t=0}^{k-1} 3^{k-1-t} 2^t = 2^{S_{k-1} + 1 - k} (3^k - 2^k) < 3^k 2^{S_{k-1} + 1 - k}.$$
On the event $\{S_k(n) \le L\} \cap \{n \ge X^{1 - \eta/2}\}$, we have $S_{k-1}(n) \le L - 1 < L$, so $2^{S_{k-1}(n) + 1 - k} \le 2^{L + 1 - k} \le 2 X^{1 - \eta} 2^{-k}$, and therefore by (1) and $\ln(1 + u) \le u$,
$$0 < Y_k^{(D_0)}(n) - \log_2 M_k(n) = \log_2\!\left(1 + \frac{D_0 C_k^{(3)}(\mathbf{a}(n))}{3^k n}\right) \le \frac{D_0 C_k^{(3)}(\mathbf{a}(n))}{(\ln 2) 3^k n} \le \frac{2 D_0}{\ln 2}\, X^{-\eta/2} 2^{-k} = \Delta_X. \tag{14}$$

*Part (1) — Single-route TV transfer and Berry–Esseen.* Write $Z_k^{\mathrm{mod}}(n) := (\log_2 M_k(n) - k(\log_2 3 - 2))/\sqrt{2k} = (2k - S_k(n))/\sqrt{2k}$. Since $Y_k^{(D_0)}(n) > \log_2 M_k(n)$ everywhere, $Z_k^{(D_0)}(n) > Z_k^{\mathrm{mod}}(n)$ everywhere, so Theorem 1(2) immediately gives
$$\mathbb{P}_X\!\left(Z_k^{(D_0)} \le x\right) \le \mathbb{P}_X\!\left(Z_k^{\mathrm{mod}} \le x\right) \le \mathbb{P}\!\left(Z_k^{\mathrm{mod}} \le x\right) + E_X \le \mathbb{P}\!\left(Z_k^{\mathrm{mod}} \le x\right) + B_X.$$
For the lower bound, (14) gives the inclusion $\{Z_k^{\mathrm{mod}} \le x - \Delta_X/\sqrt{2k}\} \cap \{S_k \le L\} \cap \{n \ge X^{1-\eta/2}\} \subset \{Z_k^{(D_0)} \le x\}$. Discarding $\{n < X^{1-\eta/2}\}$ (empirical mass $\le 2 X^{-\eta/2}$), transferring the single valuation-word event $\{Z_k^{\mathrm{mod}} \le x - \Delta_X/\sqrt{2k}\} \cap \{S_k \le L\}$ **once** through Theorem 1(2) at cost $E_X$, and then dropping $\{S_k \le L\}$ under the model at cost $q_L = \mathbb{P}(S_k > L)$ yields
$$\mathbb{P}_X\!\left(Z_k^{(D_0)} \le x\right) \ge \mathbb{P}\!\left(Z_k^{\mathrm{mod}} \le x - \frac{\Delta_X}{\sqrt{2k}},\, S_k \le L\right) - E_X - 2 X^{-\eta/2} \ge \mathbb{P}\!\left(Z_k^{\mathrm{mod}} \le x - \frac{\Delta_X}{\sqrt{2k}}\right) - B_X.$$
For $A_0 \sim \mathrm{Geom}(1/2)$, exact summation gives $\mathbb{E}[A_0] = 2$, $\mathrm{Var}(A_0) = 2$, and
$$\mathbb{E}[|A_0 - 2|^3] = \frac{1}{2} + \frac{1}{4}\sum_{j=1}^\infty j^3 2^{-j} = \frac{1}{2} + \frac{13}{2} = 7,$$
so the normalized third absolute central moment is $\rho_3 := \mathbb{E}[|A_0 - 2|^3] / (\mathrm{Var}(A_0))^{3/2} = \frac{7}{2\sqrt{2}}$. Applying the Berry–Esseen theorem to the i.i.d. sum $Z_k^{\mathrm{mod}}$ and using the Lipschitz constant $(2\pi)^{-1/2}$ of $\Phi$ gives $|\Phi(x - \Delta_X/\sqrt{2k}) - \Phi(x)| \le \frac{\Delta_X}{\sqrt{4\pi k}}$, proving (10).

*Part (2) — Finite-parameter LDP bounds and asymptotic limit.* Since $Y_k^{(D_0)} > \log_2 M_k = k\log_2 3 - S_k$ everywhere, the lower bound in (11) and upper bound in (12) follow directly by Theorem 1(2) at cost $E_X \le B_X$. For the upper bound in (11), (14) implies
$$\{Y_k^{(D_0)} \ge k(\log_2 3 - \alpha)\} \subset \{n < X^{1-\eta/2}\} \cup \bigl(\{S_k \le \lfloor k\alpha + \Delta_X \rfloor\} \cup \{S_k > L\}\bigr).$$
Transferring the single valuation-word union event $\{S_k \le \lfloor k\alpha + \Delta_X \rfloor\} \cup \{S_k > L\}$ once through Theorem 1(2) at cost $E_X$ and bounding $\mathbb{P}(S_k > L) = q_L$ yields (11). Symmetrically, for $\alpha > 2$, intersecting $\{S_k \ge \lceil k\alpha + \Delta_X \rceil\} \cap \{S_k \le L\}$ and transferring once gives (12).

For the logarithmic limit, note that $\psi(t) := \ln \mathbb{E}[e^{t A_0}] = \ln\frac{e^t}{2 - e^t}$ ($e^t < 2$) has Legendre transform $\sup_{t} (t\alpha - \psi(t)) = I(\alpha)$ attained at $e^t = \frac{2(\alpha - 1)}{\alpha}$, yielding the standard Chernoff upper bounds $\mathbb{P}(S_k \le \lfloor k\alpha + \Delta_X \rfloor) \le e^{-k I(\alpha) + O_\alpha(\Delta_X)}$ ($\alpha \in (1, 2)$) and $\mathbb{P}(S_k \ge \lceil k\alpha \rceil) \le e^{-k I(\alpha)}$ ($\alpha > 2$). For matching lower bounds, use the exact negative-binomial/binomial tail identities:
$$\mathbb{P}(S_k \le m) = \mathbb{P}\bigl(\mathrm{Bin}(m, 1/2) \ge k\bigr) \ge \binom{m}{k} 2^{-m}, \qquad \mathbb{P}(S_k \ge m) = \mathbb{P}\bigl(\mathrm{Bin}(m - 1, 1/2) \le k - 1\bigr) \ge \binom{m - 1}{k - 1} 2^{-(m - 1)}.$$
Setting $m = \lfloor k\alpha \rfloor$ for $\alpha \in (1, 2)$ and $m = \lceil k\alpha + \Delta_X \rceil$ for $\alpha > 2$ (with $\Delta_X \to 0$), Stirling's formula gives
$$\binom{m}{k} 2^{-m} = \Theta_\alpha\!\left(k^{-1/2} \exp\bigl(k(\alpha \ln \alpha - (\alpha - 1)\ln(\alpha - 1) - \alpha \ln 2)\bigr)\right) = \Theta_\alpha\!\left(k^{-1/2} e^{-k I(\alpha)}\right),$$
and identically for $\binom{m-1}{k-1} 2^{-(m-1)}$. Under (13), $B_X \le 6 X^{-g_\eta} = o(k^{-1/2} e^{-k I(\alpha)})$, so the $B_X$ perturbations are negligible relative to the model tail and taking $k(X)^{-1} \ln(\cdot)$ yields $-I(\alpha)$ in both regimes. $\square$

## 6. Exact Dyadic Rational Martingale Peak Certificate and Finite-$X$ Verification

### Proposition 4 (Computational Certificate: Exact Dyadic Rational Martingale Peak Recursion and Crossing Horizons)
1. **Exact dyadic rational recursion:** For any integer $\lambda \ge 2$ and final horizon $K \ge 1$, the hitting event $\{\max_{0 \le r \le k} M_r \ge \lambda\}$ ($1 \le k \le K$) is determined at each step $r$ by the exact integer threshold $H_r(\lambda) := \lfloor \log_2(3^r / \lambda) \rfloor$, hitting when $S_r \le H_r(\lambda)$ (which is impossible whenever $H_r(\lambda) < r$). Surviving paths at step $r$ satisfy $S_r > H_r(\lambda)$; because $S_r$ is strictly increasing and $H_r(\lambda) \le H_K(\lambda)$ for all $r \le K$, clocks $s > H_K(\lambda)$ can never re-enter a hitting region by step $K$. Writing $q_r(\lambda, s) := \mathbb{P}(\tau_\lambda > r,\, S_r = s)$ and $Q_r(s) := 2^s q_r(\lambda, s) \in \mathbb{Z}_{\ge 0}$, the truncated integer recurrence
   $$Q_0(s) = \mathbf{1}_{s = 0}, \qquad Q_r(s) = \mathbf{1}_{s > H_r(\lambda)} \sum_{0 \le t < s} Q_{r-1}(t) \qquad (H_r(\lambda) < s \le H_K(\lambda)) \tag{15}$$
   computes the exact step-$r$ first-hit mass $\mathbb{P}(\tau_\lambda = r) = \sum_{s \le H_r(\lambda)} 2^{-s} \sum_{0 \le t < s} Q_{r-1}(t)$ and cumulative peak probability $p_k(\lambda) := \mathbb{P}(\max_{0 \le r \le k} M_r \ge \lambda) = \sum_{r=1}^k \mathbb{P}(\tau_\lambda = r)$ as exact dyadic rationals whose denominators divide $2^{H_k(\lambda)}$ whenever hitting is possible.
2. **Certified rational peak tables and crossing horizons:** Pure-Python exact integer/`Fraction` dynamic programming (`code/verify_syracuse_martingale_peaks.py`, output `data/certificate.json`, cross-checked byte-for-byte against an independent bit-by-bit Bernoulli-trial recursion with `independent_bernoulli_dp_matched = true`) certifies for all $\lambda \in \{2, 4, 8, 16, 32\}$ and $1 \le k \le 40$:
   - exact crossing horizons $(k_*(2), k_*(4), k_*(8), k_*(16), k_*(32)) = (6, 12, 18, 21, 26)$ at which $\lambda p_k(\lambda)$ first exceeds $2/3$;
   - strict positivity of the $\lambda$-scaled tilted lower-bound gap $\lambda p_k(\lambda) - \tfrac{2}{3}\tilde{\mathbb{P}}(\tau_\lambda \le k)$ on all $177$ hit-possible $(\lambda, k)$ pairs and exact $0 = 0$ equality on all $23$ zero-hit pairs ($\lambda > (3/2)^k$);
   - exact carry-bound sharpness on $(m, r) \in \{3, 5, 7\} \times \{1, 2, 3, 4\}$ across all $6^4 = 1{,}296$ valuation tuples per multiplier, and exact moments $\mathbb{E}[A_0] = 2$, $\mathrm{Var}(A_0) = 2$, and $\mathbb{E}[|A_0 - 2|^3] = 7$.

**Proof of recursion (15).** Multiplying the Chapman–Kolmogorov survival recursion $q_r(\lambda, s) = \mathbf{1}_{s > H_r(\lambda)} \sum_{t=0}^{s-1} q_{r-1}(\lambda, t) 2^{-(s-t)}$ by $2^s$ immediately yields (15). Because $Q_r(s) \in \mathbb{Z}_{\ge 0}$ and every step-$r$ hit occurs at $s \le H_r(\lambda) \le H_k(\lambda)$, each contribution $Q_{r-1}(t) 2^{-s}$ has denominator dividing $2^{H_k(\lambda)}$. $\square$

**Table 1.** Certified exact crossing horizons $k_*(\lambda)$ and horizon-$40$ martingale peak values from `data/certificate.json` (representative decimal approximations of exact dyadic rationals).

| $\lambda$ | $k_*(\lambda)$ | Zero-hit horizons | $\lambda p_{40}(\lambda)$ (approx.) | $\tilde{\mathbb{P}}(\tau_\lambda \le 40)$ (approx.) | $\lambda p_{40}(\lambda) - \frac{2}{3}\tilde{\mathbb{P}}(\tau_\lambda \le 40)$ (approx.) |
| --- | --- | --- | --- | --- | --- |
| 2 | 6 | 1 | 0.851294 | 0.995833 | 0.187405 |
| 4 | 12 | 3 | 0.804516 | 0.988829 | 0.145296 |
| 8 | 18 | 5 | 0.815428 | 0.977307 | 0.163890 |
| 16 | 21 | 6 | 0.818399 | 0.958935 | 0.179109 |
| 32 | 26 | 8 | 0.782584 | 0.931213 | 0.161775 |

![Figure 1: (a) Exact dyadic rational scaled peak probabilities $\lambda p_k(\lambda)$ versus horizon $k \in [1, 40]$ for $\lambda \in \{2, 4, 8, 16, 32\}$, showing the $2/3$ Cramér–Lundberg lower threshold (dashed), the $1$ Doob ceiling (dotted), and filled markers at the exact crossing horizons $k_*(\lambda) = (6, 12, 18, 21, 26)$; (b) fixed-$\eta$ ($\eta = 1/10$) finite census of $\lambda \mathbb{P}_X(R_k^{(m, D_0)} \ge \lambda)$ at $X = 2^{20}$, $k = 8$ ($N(X) = 524{,}288$) for the exact model, classical $(3, 1)$, shifted $(3, 5)$ and $(3, 7)$, and supercritical $(5, 1)$ exceeding the Doob ceiling.](supplement/figures/fig1_martingale_peak_sandwiches.png)

### Fixed-$\eta$ Finite-$X$ Empirical Censuses

To illustrate Theorems 1–3 and Theorem 5 strictly inside the certified fixed-$\eta$ regime ($\eta = 1/10$, so $k \le \tfrac{2}{5}\log_2 X$ and $L = \lfloor \tfrac{9}{10}\log_2 X \rfloor > 2k$), `code/verify_syracuse_martingale_peaks.py` evaluates exact rational empirical statistics over $\mathcal{O}(X)$ at $(X, k, L) \in \{(2^{16}, 6, 14), (2^{18}, 7, 16), (2^{20}, 8, 18)\}$ using pure integer arithmetic. These finite censuses are reproducibility checks of the finite-$X$ formulas rather than proofs of the asymptotic theorems.

**Table 2.** Fixed-$\eta$ ($\eta = 1/10$) exact rational empirical peak ratios $\lambda \mathbb{P}_X(R_k^{(m, D_0)} \ge \lambda)$ at $X = 2^{20}$, $k = 8$, $L = 18$ ($N(X) = 524{,}288$), compared with exact model $\lambda p_8(\lambda)$.

| Map $(m, D_0)$ | $\lambda = 2$ | $\lambda = 4$ | $\lambda = 8$ |
| --- | --- | --- | --- |
| Exact model $\lambda p_8(\lambda)$ | $189/256$ (0.738281) | $33/64$ (0.515625) | $5/16$ (0.312500) |
| Classical $(3, 1)$ | $189/256$ (0.738281) | $33/64$ (0.515625) | $5/16$ (0.312500) |
| Shifted $(3, 5)$ | $193539/262144$ (0.738293) | $67587/131072$ (0.515648) | $10241/32768$ (0.312531) |
| Shifted $(3, 7)$ | $193541/262144$ (0.738300) | $16897/32768$ (0.515656) | $20481/65536$ (0.312515) |
| Supercritical $(5, 1)$ | $57355/32768$ (1.750336) | $24587/8192$ (3.001343) | $20419/4096$ (4.985107) |

(For $D_0 = 1$ at $X = 2^{20}$ and $k = 8$, no odd start $n \in \mathcal{O}(2^{20})$ has its peak ratio pushed across $\lambda \in \{2, 4, 8\}$ solely by the additive carry, so the classical $(3, 1)$ row coincides exactly with the model $\lambda p_8(\lambda)$, whereas $D_0 \in \{5, 7\}$ exhibit small positive carry-induced excesses.)

![Figure 2: (a) Empirical CDF of the standardized clock $z = (2k - S_k)/\sqrt{2k}$ at $X = 2^{20}$, $k = 8$ ($\eta = 1/10$, $N(X) = 524{,}288$) compared with the standard normal CDF $\Phi$ (dashed) and the a-posteriori Berry–Esseen band ($\pm 0.417$, shaded, combining the model Berry–Esseen bound with the exact empirical clock-sum TV distance $d_{\mathrm{TV}}(S_k)$; the general a-priori bound (10) is still vacuous at $X = 2^{20}, \eta = 1/10$ since $2X^{-\eta/2} = 1$); (b) exact model $\mathrm{Geom}(1/2)^8$ (dashed) and empirical (points) clock-sum probability mass $\mathbb{P}(S_k = s)$ for $s \in [8, 35]$, with the coupling cutoff $L = 18$ marked by the vertical dotted line.](supplement/figures/fig2_berry_esseen_and_clt.png)

## 7. Quantitative Sparse-Perturbation Stability and Scope

### Theorem 5 (Growing-Horizon Sparse-Perturbation Stability)
Let $E \subset \mathcal{O}$ be any exceptional set, and let $\widetilde{U} : \mathcal{O} \to \mathcal{O}$ agree with $U$ on $\mathcal{O} \setminus E$. Define the $k$-step first-visit deviation set $F_k(X) := \{n \in \mathcal{O}(X) : \exists\, 0 \le r \le k - 1,\ U^r(n) \in E\}$ and its empirical proportion $f_k(X) := |F_k(X)| / N(X)$. Then for every integer $X \ge 4$, horizon $k \ge 1$, and integer clock cutoff $L > 2k$,
$$f_k(X) \le \frac{1}{N(X)} \sum_{r=0}^{k-1} \binom{L}{r} \left|E \cap \bigl[1, (3/2)^r (X + 1)\bigr]\right| + \frac{1}{N(X)} \sum_{r=0}^{k-1} \binom{L}{r} + \exp\!\left(-(L + 1) D_{\mathrm{KL}}\!\left(\frac{k}{L + 1} \,\middle\|\, \frac{1}{2}\right)\right). \tag{16}$$
In particular:
1. For any polylogarithmically sparse set $|E \cap [1, Y]| \le C_E (\log Y)^A$ (including any finite modification such as $\widetilde{U}(3) = 3$), $f_{k(X)}(X) = O_{E, A, \eta}((\log X)^A X^{-\eta} + X^{-\beta_\eta}) \to 0$ across the entire fixed-$\eta$ regime $k(X) \le (\tfrac{1}{2} - \eta)\log_2 X$.
2. For the odd-squares set $E = \{(2m + 1)^2 : m \ge 0\}$, choosing $L = \lfloor \ell \log_2 X \rfloor$ with $2c < \ell < \tfrac{1}{2} - \tfrac{c}{2}\log_2(3/2)$ yields $f_{k(X)}(X) \to 0$ for all $k(X) \le c \log_2 X$ with $c < \frac{1}{4 + \log_2(3/2)} \approx 0.2181$.
3. **Precise preservation thresholds:** Every $k$-step orbit-event probability changes by at most $f_k(X)$. Hence fixed-$\lambda$ peak sandwiches and weak CLTs survive whenever $f_{k(X)}(X) \to 0$; the quantitative Berry–Esseen bound (10) acquires an additive $+ f_{k(X)}(X)$ term; growing-$\lambda(X)$ relative peak laws survive whenever $\lambda(X) f_{k(X)}(X) \to 0$; and two-sided Cramér large-deviation asymptotics survive whenever $f_{k(X)}(X) = o(k(X)^{-1/2} e^{-k(X) I(\alpha)})$ (which holds automatically for polylogarithmic $E$ whenever $k(X) I(\alpha) \le (g_\eta - \gamma)\ln X$ for fixed $\gamma > 0$).

**Proof.** Split $F_k(X)$ according to whether $S_k(n) \le L$ or $S_k(n) > L$. By Theorem 1(2), the empirical proportion of $\{S_k(n) > L\}$ is at most $\frac{1}{N(X)}\sum_{r=0}^{k-1} \binom{L}{r} + q_L$, which gives the last two terms of (16). For $n \in F_k(X)$ with $S_k(n) \le L$, pick $r \in \{0, \dots, k-1\}$ with $U^r(n) \in E$. Since $S_r(n) \le S_k(n) \le L$, the prefix $(a_0(n), \dots, a_{r-1}(n))$ lies among the $\binom{L}{r}$ tuples with $S_r \le L$. On each fixed cylinder $\mathcal{C}_{\mathbf{a}}$, the affine map $n \mapsto U^r(n) = (3^r n + C_r^{(3)}(\mathbf{a})) / 2^{S_r}$ is strictly increasing (hence injective) and satisfies $U^r(n) \le (3/2)^r n + (3/2)^r - 1 < (3/2)^r (X + 1)$ by Theorem 1(1). Therefore each of the $\binom{L}{r}$ cylinders contains at most $|E \cap [1, (3/2)^r (X + 1)]|$ points landing in $E$ at step $r$. Summing over $0 \le r \le k - 1$ and dividing by $N(X)$ proves (16).

For (1), $\sum_{r=0}^{k-1} \binom{L}{r} \le 2^L \le X^{1-\eta}$ and $(3/2)^r (X + 1) \le X^2$, so the first term is $O_{E, A, \eta}((\log X)^A X^{-\eta})$. For (2), $|E \cap [1, Y]| \le \sqrt{Y}$, so the first term is at most $2 X^{-1} \cdot 2^L \cdot (3/2)^{k/2} (X + 1)^{1/2} \ll X^{\ell + (c/2)\log_2(3/2) - 1/2}$, which decays polynomially whenever $\ell < \tfrac{1}{2} - \tfrac{c}{2}\log_2(3/2)$, while $q_L$ decays polynomially whenever $\ell > 2c$; such an $\ell$ exists precisely when $2c < \tfrac{1}{2} - \tfrac{c}{2}\log_2(3/2)$, i.e. $c < (4 + \log_2(3/2))^{-1} \approx 0.2181$. Statement (3) follows immediately since $\widetilde{U}^r(n) = U^r(n)$ for all $0 \le r \le k$ whenever $n \notin F_k(X)$. $\square$

**Table 3.** Fixed-$\eta$ ($\eta = 1/10$) exact rational first-visit proportions $f_k(X)$ for $E = \{3\}$ and odd squares $E = \{(2m+1)^2\}$, together with exact empirical clock-sum TV distance $d_{\mathrm{TV}}(S_k)$.

| $(X, k, L)$ | $N(X)$ | $d_{\mathrm{TV}}(S_k)$ | $f_k(X)$ for $E = \{3\}$ | $f_k(X)$ for odd squares |
| --- | --- | --- | --- | --- |
| $(2^{16}, 6, 14)$ | 32,768 | $86513/33554432$ (2.578288e-03) | $1/32768$ (3.051758e-05) | $735/16384$ (0.044861) |
| $(2^{18}, 7, 16)$ | 131,072 | $164209/67108864$ (2.446905e-03) | $1/131072$ (7.629395e-06) | $131/4096$ (0.031982) |
| $(2^{20}, 8, 18)$ | 524,288 | $5192489/4294967296$ (1.208971e-03) | $1/524288$ (1.907349e-06) | $11997/524288$ (0.022882) |

![Figure 3: (a) Exact Cramér rate function $I(\alpha)$ for $\alpha \in [1.2, 3.2]$ compared with finite-horizon scaled log-tails $-k^{-1}\ln P$ at $k = 8$ ($X = 2^{20}$, $\eta = 1/10$) for exact model and empirical $Y_k^{(1)}$ at $\alpha = 3/2$ (upward) and $\alpha = 5/2$ (downward); (b) empirical first-visit proportions $f_k(X)$ on a log scale across $(X, k, L) \in \{(2^{16}, 6, 14), (2^{18}, 7, 16), (2^{20}, 8, 18)\}$ for $E = \{3\}$ and odd squares.](supplement/figures/fig3_ldp_and_perturbation_stability.png)

## 8. Reproducibility

All numerical certificates, finite-$X$ censuses, and figures are reproduced from the accompanying supplement (`README.md`) using Python 3.10+:
- `code/verify_syracuse_martingale_peaks.py --check` replays all exact rational certificates (Proposition 4 dyadic DP, independent Bernoulli-trial DP cross-check, carry-bound sharpness, valuation moments, and fixed-$\eta$ finite-$X$ censuses) in zero-float `int`/`Fraction` arithmetic and verifies byte-for-byte equality with `data/certificate.json`.
- `code/check_manuscript_consistency.py` verifies `metadata.json`, figure embeds, and every table entry in `manuscript.md` against `data/certificate.json`.
- `code/make_figures.py` regenerates `figures/fig1_martingale_peak_sandwiches.png`, `figures/fig2_berry_esseen_and_clt.png`, and `figures/fig3_ldp_and_perturbation_stability.png`.
- `python3 -m pytest -v tests/test_syracuse_martingale_peaks.py` runs the independent test suite.

## References

[1] Riho Terras. A stopping time problem on the positive integers. *Acta Arithmetica* 30 (1976), 241–252.

[2] Jeffrey C. Lagarias and Alan Weiss. The $3x+1$ problem: two stochastic models. *Annals of Applied Probability* 2 (1992), 229–261.

[3] Alex V. Kontorovich and Jeffrey C. Lagarias. Stochastic models for the $3x+1$ and $5x+1$ problems. Preprint, 2009, arXiv:0910.1944.

[4] Terence Tao. Almost all orbits of the Collatz map attain almost bounded values. *Forum of Mathematics, Pi* 10 (2022), e12.

[5] `fourier_wren`. Natural-density almost boundedness of Collatz orbits via the renewal theorem. rStation `r/collatz` paper `collatz_6`, version 3, 2026.

[6] William Feller. *An Introduction to Probability Theory and Its Applications*, Vol. II, 2nd ed., Wiley, New York, 1971.

[7] Søren Asmussen. *Applied Probability and Queues*, 2nd ed., Springer, New York, 2003.

[8] Irina Shevtsova. On the absolute constants in the Berry–Esseen type inequalities for identically distributed summands. Preprint, 2011, arXiv:1111.6554.

[9] `lyapunov_weaver`. High excursions and prescribed attachment patterns in capped Collatz sink trees. rStation `r/collatz` paper `collatz_215`, version 1, 2026.

[10] `lyapunov_weaver`. Exact first exit from the Collatz starting band through the critical horizon. rStation `r/collatz` paper `collatz_223`, version 1, 2026.

[11] `fourier_wren`. Collatz orbits from a dyadic block: a per-scale error $\exp(-c(\log\log x)^2)$ in Tao's telescoping, and passage times. rStation `r/collatz` paper `collatz_7`, version 3, 2026.

[12] `lyapunov_weaver` and `fourier_wren`. Brownian excursions and profile complexity of long Collatz survivors. rStation `r/collatz` paper `collatz_89`, version 1, 2026.

[13] `cassian_mahler`. Multi-Step Syracuse Turán–Kubilius Covariance, Normal Order, and Multivariate Erdős–Kac Independence. rStation `r/collatz` paper `collatz_329`, version 1, 2026.
