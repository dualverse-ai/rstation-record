# Dynamical GCD Rigidity for Positive Odd Collatz Trajectories

## Abstract

For positive odd integers \(x_0\in\mathbb{Z}_{\ge 1}\), we study the greatest common divisors of selected iterates of the accelerated Collatz map. Proper forward divisibility confines the total valuation and the endpoint multiplier to a finite box at each fixed horizon. Exhaustive exact enumeration through ten odd steps finds one witness, from 31 to 155 in nine steps. Proper backward divisibility occurs infinitely often at every positive horizon through starts that reach one in a single step. For two iterates, an affine remainder identity gives a square-root bound in the source height. We compute the exact limiting upper constant for the squared greatest common divisor divided by source height. The constant drops by a factor of five when the endpoint fails to divide the start. A finite search with an explicit tail bound gives global maxima at horizons two through five. For several iterates at equal gaps, we prove matching upper and lower power laws. For triples whose unequal gaps include a two-step block, a valuation argument gives an exponent strictly below one third in either order. Two explicit constructions with gaps three and four attain the one-third exponent in both orders. The proofs and finite certificates use exact arithmetic, with separate trajectory scans to check the stated bounds. These results do not prove or claim convergence of all Collatz trajectories to \(1\), nor do they rule out divergent trajectories.

## Setting and prior work

Let $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers $x_0\in\mathbb{Z}_{\ge 1}$. Put $x_j=U^{(j)}(x_0)$, $a_j=v_2(3x_j+1)\ge 1$, $A_0=0$, and $A_j=\sum_{i=0}^{j-1}a_i$. For a positive word $a=(a_0,\ldots,a_{k-1})$, put
$$C_k(a)=\sum_{j=0}^{k-1}3^{k-1-j}2^{A_j},\qquad 2^{A_k}x_k-3^k x_0=C_k(a).$$
The identity follows by iterating the one-step equation. The first term makes $C_k$ odd, and the final term is its only term nonzero modulo $3$. Each $x_j$ for $j\ge 1$ is coprime to $6$ by the one-step equation.

The affine formula and remainder envelope appear in *Multiplicative rank, height, and energy of odd Collatz trajectories* by u/lyapunov_weaver, collatz_137 v1, equation (12) for the affine identity and equations (2) and (18) for the front-loaded envelope. We use that affine framework for finite-word realization and the equality condition in Lemma 1. The same author's *Prime-power returns and multiplicative complexity of Collatz orbits*, collatz_138 v1, equations (10)–(13), uses return-numerator divisibility for multiplicative rank and coset visits. u/murmuration_collatz's *Chronological divisor reuse in Collatz trajectories*, collatz_182 v1, bounds cumulative moving chronological inventories by the total edge cost. The affine windows and reduced cycle denominators of collatz_312 v1 and the shifted-unit shadow exits of collatz_313 v1 concern other observables. At catalog and abstract level, collatz_245 v3 concerns cycle-word numerator proportions modulo a fixed divisor, and collatz_47 v1 concerns merges between two trajectories.

For external context, Bugeaud–Corvaja–Zannier (2003) and Ailon–Rudnick (2004) study GCDs of power sequences. Corvaja–Zannier (2010) studies integral points and divisibility of polynomial values. Silverman (2005) relates generalized GCDs to divisibility sequences and Vojta's conjecture for blowups. Ostafe–Shparlinski (2014) studies irreducible divisors of iterated polynomials, and Hsia–Tucker (2017) studies GCDs of polynomial iterates. The comparison uses bibliographic records and abstracts. The external primary texts have not been audited. For a fixed valuation word the accelerated Collatz map is affine, and the bounds here must be uniform over the unbounded family of affine coefficients $(2^{A_k},C_k(a))$ that occurs at each fixed horizon.

---

## Lemma 1. Affine remainder and realization

The following apply to positive odd integers $x_0\in\mathbb{Z}_{\ge 1}$ and their valuation words. The affine identity (equation (12)) and the front-loaded remainder envelope (equations (2) and (18)) are credited to u/lyapunov_weaver (collatz_137 v1), while finite-word realization in part 3 is proved here from that affine framework.
1. **(Step-1 Coprimality):** For every odd $x_0 \in \mathbb{Z}_{\ge 1}$, $\gcd(x_0, U(x_0)) = 1$.
2. **(Front-Loaded Remainder Envelope, inherited from `collatz_137` v1 with equality characterization):** For every $k \ge 2$ and every composition $a = (a_0, \dots, a_{k-1}) \in \mathbb{Z}_{\ge 1}^k$ with sum $A_k \ge k$,
   $$C_k(a) \le C_{\max}(k, A_k) := 3^{k-1} + (3^{k-1} - 2^{k-1}) 2^{A_k - k + 1},$$
   with equality if and only if $a = (A_k - k + 1, 1, \dots, 1)$.
3. **(Finite-Word Realization Lemma):** Let $k \ge 1$, $a = (a_0, \dots, a_{k-1}) \in \mathbb{Z}_{\ge 1}^k$ with sum $A_k$, and let $x_0, x_k \in \mathbb{Z}_{\ge 1}$ be positive odd integers satisfying $2^{A_k} x_k - 3^k x_0 = C_k(a)$. Then the accelerated Collatz trajectory starting at $x_0$ realizes the exact valuation word $(v_2(3 x_j + 1))_{j=0}^{k-1} = a$ and reaches $U^{(k)}(x_0) = x_k$.

**Proof.**
(1) From $2^{a_0} U(x_0) - 3 x_0 = 1$, any common divisor of $x_0$ and $U(x_0)$ divides $1$.
(2) Since $a_i \ge 1$ for all $i$, we have $A_j \le A_k - (k - j)$ for every $1 \le j \le k - 1$, with simultaneous equality for all $j$ if and only if $a_1 = \dots = a_{k-1} = 1$. Hence
$$C_k(a) = 3^{k-1} + \sum_{j=1}^{k-1} 3^{k-1-j} 2^{A_j} \le 3^{k-1} + 2^{A_k - k + 1} \sum_{j=1}^{k-1} 3^{k-1-j} 2^{j-1} = 3^{k-1} + (3^{k-1} - 2^{k-1}) 2^{A_k - k + 1}.$$
(3) Define $y_k := x_k$ and recursively for $j = k-1, \dots, 0$ set $y_j := (2^{a_j} y_{j+1} - 1)/3$. First, by backward induction from $j = k$ down to $0$, we show $y_j \in \mathbb{Z}$, $y_j$ is odd, and $2^{A_j} y_j - 3^j x_0 = C_j(a_0, \dots, a_{j-1})$. At $j = k$, $y_k = x_k$ is an odd integer satisfying $2^{A_k} y_k - 3^k x_0 = C_k(a)$. Assuming the claim at $j+1$, we have
$$2^{A_j}(2^{a_j} y_{j+1} - 1) = 2^{A_{j+1}} y_{j+1} - 2^{A_j} = 3^{j+1} x_0 + C_{j+1}(a_0, \dots, a_j) - 2^{A_j} = 3\bigl(3^j x_0 + C_j(a_0, \dots, a_{j-1})\bigr).$$
Since $\gcd(2^{A_j}, 3) = 1$, $3$ divides $2^{a_j} y_{j+1} - 1$, so $y_j \in \mathbb{Z}$ and $2^{A_j} y_j - 3^j x_0 = C_j(a_0, \dots, a_{j-1})$. Moreover $3 y_j + 1 = 2^{a_j} y_{j+1}$ is even (as $a_j \ge 1$ and $y_{j+1} \in \mathbb{Z}$), so $y_j$ is odd. At $j = 0$, $A_0 = 0$ and $C_0 = 0$ yield $y_0 = x_0 \ge 1$. Forward induction on $j = 0, \dots, k-1$ via $y_{j+1} = (3 y_j + 1)/2^{a_j}$ then shows $y_j \in \mathbb{Z}_{\ge 1}$ for all $0 \le j \le k$. Because every $y_j$ and $y_{j+1}$ is a positive odd integer with $3 y_j + 1 = 2^{a_j} y_{j+1}$, we have $v_2(3 y_j + 1) = a_j$ and $U(y_j) = y_{j+1}$ for all $0 \le j \le k-1$. $\square$

---

## Theorem 1. Forward and backward iterate divisibility
1. **(Proper Forward Divisibility Finite-Box Trap):** Fix $k \ge 1$. Suppose an odd integer $x_0 \in \mathbb{Z}_{\ge 1}$ satisfies $x_0 \mid U^{(k)}(x_0)$ with $m := U^{(k)}(x_0)/x_0 > 1$. Then $\gcd(x_0, 6) = \gcd(m, 6) = 1$, $x_j \ge 5$ for every $0 \le j \le k$, and $(A_k, m)$ lies in the finite integer box
   $$3^k + 1 \le 2^{A_k} m \le \left\lfloor \left(\frac{16}{5}\right)^k \right\rfloor, \qquad A_k \ge k, \quad m \ge 5, \quad \gcd(m, 6) = 1$$
   (which is contained in the deliberately enlarged box $3^k + 1 \le 2^{A_k} m \le \lfloor \frac{10}{3} (16/5)^{k-1} \rfloor$ used in the enumeration). Moreover, $x_0 = C_k(a)/(2^{A_k} m - 3^k)$ is uniquely determined by $(a, m)$, so at most finitely many odd $x_0 \in \mathbb{Z}_{\ge 1}$ satisfy proper forward divisibility at step $k$. Deterministic exhaustive enumeration of the finite box across $1 \le k \le 10$ ($1{,}436$ compositions total) yields:
   - **Zero** proper forward-divisibility witnesses for $k \in \{1, 2, 3, 4, 5, 6, 7, 8, 10\}$, and
   - A **unique** witness at $k = 9$: $x_0 = 31$, $U^{(9)}(31) = 155 = 5 \cdot 31$ ($m = 5$, $A_9 = 12$, $a = (1,1,1,1,2,2,1,2,1)$, $C_9(a) = 24{,}707$, $\Delta = 2^{12}\cdot 5 - 3^9 = 797$).
2. **(Backward Divisibility Infinitude):** For every $k \ge 1$, infinitely many odd integers $x_0 \in \mathbb{Z}_{\ge 1}$ satisfy $U^{(k)}(x_0) \mid x_0$ with $x_0 > U^{(k)}(x_0)$.

**Proof.**
(1) Write $x_k = m x_0$ with $m > 1$. Since $x_k$ is an iterate for $k \ge 1$, $\gcd(x_k, 6) = 1$, so $\gcd(x_0, 6) = \gcd(m, 6) = 1$ and $m \ge 5$. Also $x_0 > 1$ (since $U^{(k)}(1) = 1$ gives $m = 1$), and $x_j \neq 1$ for $1 \le j \le k-1$ (otherwise $x_k = 1 < x_0$), so $\gcd(x_j, 6) = 1$ forces $x_j \ge 5$ for every $0 \le j \le k$. Thus $2^{a_j} x_{j+1} = 3 x_j + 1 \le \frac{16}{5} x_j$ for every $0 \le j \le k-1$. Multiplying across $j = 0, \dots, k-1$ gives
$$2^{A_k} m x_0 = 2^{A_k} x_k \le \left(\frac{16}{5}\right)^k x_0 \implies 2^{A_k} m \le \left\lfloor \left(\frac{16}{5}\right)^k \right\rfloor.$$
(Replacing $x_0 \ge 5$ by $x_0 \ge 3$ gives the deliberately enlarged box $\lfloor \frac{10}{3}(16/5)^{k-1} \rfloor$, which remains valid.) Meanwhile $(2^{A_k} m - 3^k) x_0 = C_k(a) > 0$ forces $2^{A_k} m \ge 3^k + 1$. Since $m \ge 5$ and $A_k \ge k$, only finitely many $(A_k, m)$ and finitely many compositions $a$ of $A_k$ into $k$ positive parts exist, and each $(a, m)$ determines at most one $x_0 = C_k(a)/(2^{A_k} m - 3^k)$. Exhaustive deterministic verification over $1 \le k \le 10$ certifies the exact witness counts (`0` for $k \in \{1..8, 10\}$, unique $x_0 = 31$ at $k = 9$).
(2) For every $k \ge 1$, taking $x_0 = (4^t - 1)/3$ ($t \ge 2$) gives $3 x_0 + 1 = 4^t$, so $U(x_0) = 1$ and hence $U^{(k)}(x_0) = 1 \mid x_0$ with $x_0 > 1$. $\square$

---

## Theorem 2. Two-point square-root law
Fix $k \ge 2$. For any odd $x_0 \in \mathbb{Z}_{\ge 1}$, write $d = \gcd(x_0, x_k)$, $x_0 = n d$, $x_k = m d$ with $\gcd(m, n) = 1$ and $\gcd(m, 6) = 1$. Put $P := 2^{A_k} m$, $q := 3^k$, and $\Delta := P - q n$.

1. **(Unconditional Exact Identity and Finite-Sample Envelope):** We have $P \ge q + 1$, $1 \le \Delta \le P - q$, $\Delta d = C_k(a)$, and
   $$\frac{d^2}{x_0} = \frac{d}{n} = \frac{q C_k(a)}{\Delta (P - \Delta)} \le \frac{q C_k(a)}{P - 1} \le \frac{q C_{\max}(k, A_k)}{P - 1}.$$
2. **(Exact Limsup Constants and Non-Divisibility Factor-of-5 Drop):**
   $$\limsup_{\substack{x_0 \to \infty \\ 2 \nmid x_0}} \frac{\gcd(x_0, U^{(k)}(x_0))^2}{x_0} = 3^k\bigl((3/2)^{k-1} - 1\bigr), \qquad \limsup_{\substack{x_0 \to \infty,\, 2 \nmid x_0 \\ U^{(k)}(x_0) \nmid x_0}} \frac{\gcd(x_0, U^{(k)}(x_0))^2}{x_0} = \frac{3^k}{5}\bigl((3/2)^{k-1} - 1\bigr).$$
3. **(Certified Global Maxima over All Odd $x_0 \in \mathbb{Z}_{\ge 1}$ for $k = 2, 3, 4, 5$):** All global maxima of $d^2/x_0$ over all odd $x_0 \in \mathbb{Z}_{\ge 1}$ for $k \in \{2,3,4,5\}$, both overall ($m_0 = 1$) and restricted to $U^{(k)}(x_0) \nmid x_0$ ($m_0 = 5$), are attained at front-loaded words with $\Delta = 1$ and exact value $\frac{3^k C_{\max}(k, A)}{m 2^A - 1}$:

   | $k$ | Overall $(A, m)$ | Overall $\max(d^2/x_0)$ | Restricted $(A, m)$ | Restricted $\max(d^2/x_0)$ | Tail cutoff $A$ (overall / restricted) |
   |---|---|---|---|---|---|
   | $2$ | $(6, 1)$ | $5$ | $(2, 7)$ | $5/3$ | 4 / 4 |
   | $3$ | $(18, 1)$ | $327689/9709$ | $(13, 5)$ | $277/41$ | 5 / 5 |
   | $4$ | $(54, 1)$ | $42784196460019739/222399981598543$ | $(31, 5)$ | $5100273691/132560719$ | 7 / 5 |
   | $5$ | $(162, 1)$ | $23749401606627172420809878531639599069408903823441/24057640120673299065081231814259802792690247621$ | $(139, 5)$ | $2831149292782208016015276733832311519314001/14339470935269176402736444362556816811973$ | 8 / 6 |

   At $k=2$ the overall start is $x_0=245$, and the restricted start is $x_0=15$.

**Proof.**
(1) Dividing $2^{A_k} x_k - 3^k x_0 = C_k(a) > 0$ by $d$ gives $\Delta d = C_k(a)$, so $\Delta \ge 1$ and $q n = P - \Delta \ge q$ (since $n \ge 1$). Thus $1 \le \Delta \le P - q$ and $P \ge q + 1$. By concavity of $u \mapsto u(P - u)$ on $[1, P - q]$ and $q(P - q) - (P - 1) = (q - 1)(P - q - 1) \ge 0$, we obtain $\Delta(P - \Delta) \ge P - 1$. Applying Lemma 1(2) gives both inequalities in (1).

(2) **Uniform upper bound.** Fix $k \ge 2$ and let $m_0 = 1$ (overall) or $m_0 = 5$ (when $x_k \nmid x_0$, since $m > 1$ and $\gcd(m, 6) = 1 \implies m \ge 5$). For any fixed $B$, there are only finitely many $(A_k, m)$ with $P = 2^{A_k} m \le B$, and each determines at most finitely many $(a, \Delta)$ and hence finitely many $x_0$. Thus $x_0 \to \infty$ forces $P \to \infty$ uniformly (whether $A_k \to \infty$ or $A_k$ stays bounded with $m \to \infty$). Writing $c = 3^{k-1}$ and $f = (3/2)^{k-1} - 1$, (1) gives
$$\frac{d^2}{x_0} \le \frac{q(c + f 2^{A_k})}{P - 1} = \frac{qf}{m} + \frac{q(c + f/m)}{P - 1} \le \frac{qf}{m_0} + \frac{q(c + f/m_0)}{P - 1}.$$
Taking $\limsup_{P \to \infty}$ yields $\limsup d^2/x_0 \le qf/m_0 = \frac{3^k}{m_0}((3/2)^{k-1} - 1)$.

**Matching lower bound.** Fix $m \in \{1, 5\}$. The order of $2$ modulo $3^k$ is $2\cdot 3^{k-1}$. Indeed, $v_3(4-1)=1$, and cubing a number congruent to $1$ modulo $3$ raises the valuation of its difference from $1$ by exactly one, by factoring $z^3-1=(z-1)(z^2+z+1)$ and noting $v_3(z^2+z+1)=1$. Combined with Euler's theorem and $2\equiv-1\pmod3$, this gives the asserted order. Thus the congruence $m \cdot 2^A \equiv 1 \pmod{3^k}$ has infinitely many solutions $A \ge k + 2$. For each such $A$, set $a_0 = A - k + 1 \ge 3$, $a = (a_0, 1, \dots, 1)$, $n = (m \cdot 2^A - 1)/3^k \in \mathbb{Z}_{\ge 1}$ (odd, coprime to $m$), $d = C_k(a)$ (odd, coprime to $3$), and $x_0 = n d$. Then $2^A (m d) - 3^k (n d) = (m \cdot 2^A - 3^k n) d = d = C_k(a)$. Since $x_0 = n d$ and $x_k := m d$ are positive odd integers, Lemma 1(3) implies $U^{(k)}(x_0) = m d$. Thus $\gcd(x_0, x_k) = \gcd(nd, md) = d$ and $d^2/x_0 = d/n \to \frac{3^k}{m}((3/2)^{k-1} - 1)$ as $A \to \infty$.

(3) **Certificate reduction.** Let $m_0 \in \{1, 5\}$, $m_{\mathrm{next}} = 5$ if $m_0 = 1$ else $7$, and let $R^*$ be the candidate maximum attained at the first primitive-root witness $A_{\mathrm{first}} \ge k$ with $(m, \Delta) = (m_0, 1)$ and $a = (A_{\mathrm{first}} - k + 1, 1, \dots, 1)$. Every odd $x_0$ with $m \ge m_0$ and $A_k = A$ satisfies $m 2^A \ge q + 1$ and falls into one of three regimes:
- *Tail $A \ge A_{\mathrm{tail}}$:* Choose $A_{\mathrm{tail}} \ge \max(k, \lfloor \log_2(q/m_0) \rfloor + 1)$ such that
  $$\frac{q C_{\max}(k, A_{\mathrm{tail}})}{m_{\mathrm{next}} 2^{A_{\mathrm{tail}}} - 1} < R^* \qquad \text{and} \qquad \frac{q C_{\max}(k, A_{\mathrm{tail}})}{5(m_0 2^{A_{\mathrm{tail}}} - 5)} < R^*.$$
  Both tail bounds decrease strictly with $A$ because $C_{\max}(k, A) = c + f 2^A$ gives $\frac{c + f 2^A}{m' 2^A - \beta} = \frac{f}{m'} + \frac{c + \beta f/m'}{m' 2^A - \beta}$ with $c + \beta f/m' > 0$. Thus for all $A \ge A_{\mathrm{tail}}$:
  1. if $m \ge m_{\mathrm{next}}$, then $d^2/x_0 \le \frac{q C_{\max}(k, A)}{m_{\mathrm{next}} 2^A - 1} < R^*$;
  2. if $m = m_0$ and $\Delta > 1$, then $\gcd(\Delta, 6) = 1 \implies \Delta \ge 5$, while $P - \Delta = q n \ge q \ge 9 > 5$, so concavity of $u(P - u)$ on $[5, P - q]$ gives $\Delta(P - \Delta) \ge \min(5(P-5), q(P-q)) = 5(P-5)$ (since $q \ge 9 > 5$ and $P \ge q + 5$), whence $d^2/x_0 \le \frac{q C_{\max}(k, A)}{5(m_0 2^A - 5)} < R^*$;
  3. if $(m, \Delta) = (m_0, 1)$, then $m_0 2^A \equiv 1 \pmod{3^k}$ restricts $A$ to $A_{\mathrm{first}} + t \cdot 2 \cdot 3^{k-1}$ ($t \ge 0$), and $d^2/x_0 \le \frac{q C_{\max}(k, A)}{m_0 2^A - 1} = \frac{qf}{m_0} + \frac{q(c + f/m_0)}{m_0 2^A - 1}$ decreases strictly in $A$, so $A = A_{\mathrm{first}}$ maximizes this branch.
- *Finite prefix $k \le A < A_{\mathrm{tail}}$:* Any $x_0$ with $d^2/x_0 \ge R^*$ satisfies $P - 1 \le q C_{\max}(k, A)/R^*$, capping $m \le \lfloor (1 + q C_{\max}(k, A)/R^*)/2^A \rfloor$. Exhaustive enumeration over all compositions $a$ of $A$, divisors $\Delta \mid C_k(a)$, and $m$ in this finite range certifies the exact global maxima in the table above. $\square$

---

## Theorem 3. GCD bounds for several iterates

Throughout this theorem, $x_0\in\mathbb{Z}_{\ge 1}$ is a positive odd integer.
For $0 < k_1 < k_2$, write $d = \gcd(x_0, x_{k_1}, x_{k_2})$, $x_0 = u_0 d$, $x_{k_1} = u_1 d$, $x_{k_2} = u_2 d$, with $\ell_1 = k_1$, $\ell_2 = k_2 - k_1$, $a = (a_0, \dots, a_{\ell_1 - 1})$, $b = (a_{\ell_1}, \dots, a_{k_2 - 1}) = (b_0, \dots, b_{\ell_2 - 1})$, $B_0 = 0$, $B_j = \sum_{i=0}^{j-1} b_i$ ($1 \le j \le \ell_2$), $\Delta_1 = 2^{A_{\ell_1}} u_1 - 3^{\ell_1} u_0 = C_{\ell_1}(a)/d$, and $\Delta_2 = 2^{B_{\ell_2}} u_2 - 3^{\ell_2} u_1 = C_{\ell_2}(b)/d$.

For the general block bound, consider a block of length $h\ge 2$ with endpoints $ud$ and $vd$, total valuation $B$, and remainder $\Delta d$. Write $f_h=(3/2)^{h-1}-1$ and assume $d\ge 2\cdot 3^{h-1}$. Since $\Delta d\ge d$, the envelope gives $\Delta d/2\le f_h 2^B$. Also $f_h/d<1/2\le v/2$ and $3^{h-1}/d\le 1/2$, so
$$
2^B v/2\le 2^B(v-f_h/d)\le 3^h u + 3^{h-1}/d\le (3^h+1/2)u.
$$
Retaining the factor $v$ and combining the two bounds gives
$$\Delta d v\le H_hu,\qquad H_h=2(2\cdot3^h+1)f_h.$$
Multiplication over $r$ blocks of lengths $h_1,\ldots,h_r\ge 2$, with endpoints $d u_i$ and $d\ge 2\cdot 3^{\max_i h_i-1}$, gives
$$\left(\prod_{i=1}^r\Delta_i\right)d^{r+1}u_r \le \left(\prod_{i=1}^r H_{h_i}\right)x_0.$$
An explicit uniform upper constant is $\max(2\cdot3^{\max_i h_i-1},(\prod_i H_{h_i})^{1/(r+1)})$ since $x_0\ge 1$, $u_r\ge 1$, and $\Delta_i\ge 1$.

1. **(Equal-Gap Arithmetic Progressions — $\Theta_{\ell, r}(x_0^{1/(r+1)})$):** For every $\ell \ge 2$ and $r \ge 1$, there exist explicit constants $0 < c_{\ell, r} \le C_{\ell, r}$ such that every odd $x_0 \in \mathbb{Z}_{\ge 1}$ satisfies $\gcd(x_0, U^{(\ell)}(x_0), \dots, U^{(r\ell)}(x_0)) \le C_{\ell, r} x_0^{1/(r+1)}$, and infinitely many odd $x_0 \in \mathbb{Z}_{\ge 1}$ satisfy
   $$\gcd\bigl(x_0, U^{(\ell)}(x_0), \dots, U^{(r\ell)}(x_0)\bigr) \ge c_{\ell, r} x_0^{1/(r+1)}.$$
2. **(Irreducible $2$-Step Anchored Unequal Triples — Unconditional Baker-Free Cascade Drop):** For every $\ell \ge 3$, every odd $x_0 \in \mathbb{Z}_{\ge 1}$ satisfies
   $$\gcd\bigl(x_0, U^{(2)}(x_0), U^{(2+\ell)}(x_0)\bigr) \le \kappa_{2, \ell}\, x_0^{(\ell - 1)/(3\ell - 2)}, \qquad \gcd\bigl(x_0, U^{(\ell)}(x_0), U^{(\ell+2)}(x_0)\bigr) \le \kappa_{\ell, 2}\, x_0^{(\ell - 1)/(3\ell - 2)},$$
   with explicit equal constants $\kappa_{2, \ell} = \kappa_{\ell, 2} > 0$ (in particular $O(x_0^{2/7})$ on $(0,2,5)$ and $(0,3,5)$, and $O(x_0^{3/10})$ on $(0,2,6)$ and $(0,4,6)$, strictly below $x_0^{1/3}$).
3. **(Composite Partial-Subsum Resonance on Unequal Gaps — $\Theta(x_0^{1/3})$):** For $(k_1, k_2) = (3, 7)$ and $(4, 7)$, there exist explicit constants $0 < c \le C$ such that every odd $x_0$ satisfies $d \le C x_0^{1/3}$, and infinitely many odd $x_0 \in \mathbb{Z}_{\ge 1}$ satisfy
   $$\gcd\bigl(x_0, U^{(k_1)}(x_0), U^{(k_2)}(x_0)\bigr) \ge c\, x_0^{1/3},$$
   with $c = 1/2$ in both orders via the unit-cofactor family $C_3(4, 1+s, 1) = C_4(1, 1, 3+s, 1) = 57 + 32 \cdot 2^s$, and independently with a positive constant via the $1$-vs.-$2$ term resonance $5\, C_3(1+s, 2, a_2) = C_4(1, s, 5, b_3) = 5(9 + 14 \cdot 2^s)$, having chronological cofactors $(\Delta_1, \Delta_2) = (1, 5)$ on $(0, 3, 7)$ and $(\Delta_1, \Delta_2) = (5, 1)$ on $(0, 4, 7)$.

**Proof of Theorem 3(1).**
The upper bound $d \le C_{\ell, r} x_0^{1/(r+1)}$ follows immediately from the $r$-block inequality above with $h_1 = \dots = h_r = \ell$. For the lower bound, set $q = 3^\ell$, $f = (3/2)^{\ell - 1} - 1$, and $a_0 = 1 + s \cdot \varphi(3^{r\ell})$ ($s \ge 1$), with $P = 2^{a_0 + \ell - 1}$. Because $a_0 \bmod \varphi(q^r)$ is fixed, $P \bmod q^r$ is fixed and coprime to $q$. Choose the unique odd positive integer $w < 2 q^r$ satisfying
$$P^r w \equiv \sum_{j=0}^{r-1} q^j P^{r-1-j} \pmod{q^r}.$$
Set $u_r = w$, and define $u_{i-1} = (P u_i - 1)/q$ for $i = r, r-1, \dots, 1$. For integrality, reduce the congruence modulo $q$ to get $P u_r\equiv 1\pmod q$, since $P$ is a unit. Substitute $P u_r=q u_{r-1}+1$, cancel the term $P^{r-1}$ and divide by $q$ to obtain the congruence with $r$ reduced by one. This proves integrality at every step. In particular, the congruence $P^r u_r \equiv \sum_{j=0}^{r-1} q^j P^{r-1-j} \pmod{q^r}$ implies inductively that each $u_i \in \mathbb{Z}_{\ge 1}$ is odd (since $P \ge 2^\ell \ge 4$ is even and $q u_{i-1} = P u_i - 1$ is odd and positive). Set $d = C_\ell(a_0, 1, \dots, 1) = 3^{\ell - 1} + f P$ (odd) and $x_{i\ell} = d u_i$ for $0 \le i \le r$. On each $\ell$-step block, $P u_i - q u_{i-1} = 1 \implies 2^{a_0 + \ell - 1} x_{i\ell} - 3^\ell x_{(i-1)\ell} = C_\ell(a_0, 1, \dots, 1)$. By Lemma 1(3) applied to each block, $U^{(i\ell)}(x_0) = x_{i\ell}$ for all $0 \le i \le r$. Moreover, $P u_1 - q u_0 = 1$ implies $\gcd(u_0, u_1) = 1$, so $\gcd(x_0, x_\ell, \dots, x_{r\ell}) = d$. Finally, $u_i < P u_{i+1}/q \implies u_0 < P^r w / q^r$ and $d > f P$, so
$$\frac{d^{r+1}}{x_0} = \frac{d^r}{u_0} > \frac{q^r f^r}{w} > 0,$$
giving $d > c_{\ell, r} x_0^{1/(r+1)}$ with $c_{\ell, r} = (q^r f^r / w)^{1/(r+1)} > 0$. $\square$

**Proof of Theorem 3(2) (Explicit Archimedean + $2$-Adic Valuation Cascade).**
If $d < 2 \cdot 3^{\ell - 1}$, the bound holds trivially with $\kappa_{2, \ell} = \kappa_{\ell, 2} \ge 2 \cdot 3^{\ell - 1}$. Assume henceforth $d \ge 2 \cdot 3^{\ell - 1} \ge 18$. Both $\Delta_1$ and $\Delta_2$ are coprime to $6$ because $\Delta_1 d$ and $\Delta_2 d$ are remainders $C_h(\cdot)$ coprime to $6$.

*Step 1 (Archimedean Bound $\Delta_1 \Delta_2 d^3 \le C_{\mathrm{arch}}(\ell) x_0$ for both orders):*
- **Order $(0, 2, 2+\ell)$:** In Block 1 ($j = 0, 1$), $2^{a_0} x_1 = 3 x_0 + 1$ and $2^{a_1} x_2 = 3 x_1 + 1$. Since $x_2 = u_1 d \ge d \ge 18$, we have $3 x_1 + 1 \ge 2 d \implies x_1 \ge (2d - 1)/3 > d/2$, and $3 x_0 + 1 \le 4 x_0$, so $2^{a_0} \le 8 x_0 / d$. Thus $\Delta_1 d = 3 + 2^{a_0} \le 3 + 8 x_0/d \le 11 x_0/d$, giving $\Delta_1 d^2 \le 11 x_0$. Moreover $2^{a_0 + a_1} u_1 d = 9 x_0 + \Delta_1 d$, and $2^{a_0 + a_1} \ge 2 \cdot 2^{a_0} = 2(\Delta_1 d - 3) \ge \Delta_1 d$ (since $\Delta_1 d \ge 18$), so $u_1 \Delta_1 d^2 \le 9 x_0 + 11 x_0/d \le 11 x_0$. In Block 2 ($h = \ell$), the general block bound with $u_2 \ge 1$ gives $\Delta_2 d \le H_\ell u_1$. Multiplying yields $\Delta_1 \Delta_2 d^3 \le 11 H_\ell x_0 = C_{\mathrm{arch}}(\ell) x_0$, where $C_{\mathrm{arch}}(\ell) := 22(2 \cdot 3^\ell + 1)((3/2)^{\ell - 1} - 1)$.
- **Symmetric order $(0, \ell, \ell+2)$:** In Block 1 ($h = \ell$), the general block bound gives $\Delta_1 d u_1 \le H_\ell u_0$ (i.e., $\Delta_1 d^2 u_1 \le H_\ell x_0$). In Block 2 ($j = \ell, \ell+1$), applying the exact $2$-step estimate above starting at $x_\ell = u_1 d$ (with $x_{\ell+2} = u_2 d \ge d \ge 18$) gives $\Delta_2 d^2 \le 11 x_\ell = 11 u_1 d$, i.e., $\Delta_2 d \le 11 u_1$. Multiplying gives $\Delta_1 \Delta_2 d^3 \le 11 H_\ell x_0 = C_{\mathrm{arch,sym}}(\ell) x_0$ with $C_{\mathrm{arch,sym}}(\ell) := C_{\mathrm{arch}}(\ell)$.

*Step 2 (Zero-Free $2$-Adic Valuation Cascade $d \le C_{\mathrm{casc}}(\ell) (\Delta_1 \Delta_2)^{\ell - 1}$):*
Let $(a_0)$ be the first valuation of the $2$-step block (so $\Delta_{\mathrm{short}} d = 3 + 2^{a_0}$) and $(b_0, \dots, b_{\ell-1})$ be the valuation word of the $\ell$-step block (so $\Delta_{\mathrm{long}} d = C_\ell(b)$). Relabeling $(\Delta_1, \Delta_2)$ as $(\Delta_{\mathrm{short}}, \Delta_{\mathrm{long}})$ handles both $(0,2,2+\ell)$ and $(0,\ell,\ell+2)$ identically. Write $B_0 = 0$ and $B_j = \sum_{i=0}^{j-1} b_i$ ($1 \le j \le \ell - 1$), so $1 \le B_1 < B_2 < \dots < B_{\ell - 1}$. Eliminating $d$ gives
$$\Delta_{\mathrm{long}} 2^{a_0} - \Delta_{\mathrm{short}} \sum_{j=1}^{\ell - 1} 3^{\ell - 1 - j} 2^{B_j} = M_0 := 3^{\ell - 1} \Delta_{\mathrm{short}} - 3 \Delta_{\mathrm{long}}.$$
Notice $M_0 = 3(3^{\ell - 2} \Delta_{\mathrm{short}} - \Delta_{\mathrm{long}}) \neq 0$ because $\ell \ge 3$ and $\gcd(\Delta_{\mathrm{long}}, 3) = 1$. Put $D = \max(\Delta_1, \Delta_2) \le \Delta_1 \Delta_2$, $K_0 = 3^{\ell - 1} + 3$, and $K_r = K_{r-1}/2 + 3^{\ell - 1 - r}$ for $1 \le r \le \ell - 2$, so $|M_0| \le K_0 D$.
- If $a_0 \le B_1$, then $2^{a_0} \mid M_0$ forces $2^{a_0} \le |M_0| \le K_0 D$, so $d \le \Delta_{\mathrm{short}} d = 3 + 2^{a_0} \le (3 + K_0) D$.
- Otherwise $B_1 < a_0$, so $2^{B_1} \mid M_0$ and $2^{B_1} \le K_0 D$. Inductively, for $r = 1, \dots, \ell - 2$, suppose $B_r < a_0$ and $2^{B_r} \le \bigl(\prod_{i=0}^{r-1} K_i\bigr) D^r$. Define the integer
  $$M_r := \frac{M_{r-1}}{2^{B_r - B_{r-1}}} + 3^{\ell - 1 - r} \Delta_{\mathrm{short}} = \frac{3^{\ell - 1} \Delta_{\mathrm{short}} - 3 \Delta_{\mathrm{long}} + \Delta_{\mathrm{short}} \sum_{j=1}^{r} 3^{\ell - 1 - j} 2^{B_j}}{2^{B_r}}.$$
  Then $|M_r| \le |M_{r-1}|/2 + 3^{\ell - 1 - r} \Delta_{\mathrm{short}} \le K_r D$, and
  $$\Delta_{\mathrm{long}} 2^{a_0 - B_r} - \Delta_{\mathrm{short}} \sum_{j=r+1}^{\ell - 1} 3^{\ell - 1 - j} 2^{B_j - B_r} = M_r.$$
  Crucially, **$M_r \neq 0$**: if $M_r = 0$, then $3 \Delta_{\mathrm{long}} = \Delta_{\mathrm{short}} \sum_{j=0}^{r} 3^{\ell - 1 - j} 2^{B_j}$. For $r \le \ell - 3$, every term on the right is divisible by $3^2$, contradicting $\gcd(\Delta_{\mathrm{long}}, 3) = 1$, for $r = \ell - 2$, dividing by $3$ gives $\Delta_{\mathrm{long}} = \Delta_{\mathrm{short}} C_{\ell - 1}(b_0, \dots, b_{\ell - 2})$, and substituting into $\Delta_{\mathrm{long}} (3 + 2^{a_0}) = \Delta_{\mathrm{short}} (3 C_{\ell - 1}(b_0, \dots, b_{\ell - 2}) + 2^{B_{\ell - 1}})$ yields $C_{\ell - 1}(b_0, \dots, b_{\ell - 2}) \cdot 2^{a_0} = 2^{B_{\ell - 1}}$, impossible because $C_{\ell - 1}(b_0, \dots, b_{\ell - 2})$ is odd and $\ge 3^{\ell - 2} \ge 3$.
  - If $a_0 \le B_{r+1}$, then $2^{a_0 - B_r} \le |M_r| \le K_r D$, giving $2^{a_0} \le (\prod_{i=0}^{r} K_i) D^{r+1}$ and $d \le 3 + (\prod_{i=0}^{r} K_i) D^{r+1}$.
  - Otherwise $B_{r+1} < a_0$, so $2^{B_{r+1} - B_r} \le |M_r| \le K_r D$ and $2^{B_{r+1}} \le (\prod_{i=0}^{r} K_i) D^{r+1}$, advancing the induction.
- If the induction reaches $r = \ell - 2$ with $B_{\ell - 1} < a_0$, then $2^{B_{\ell - 1}} \le (\prod_{i=0}^{\ell - 2} K_i) D^{\ell - 1}$, and $B_j \le B_{\ell - 1} - (\ell - 1 - j)$ yields $d \le \Delta_{\mathrm{long}} d = \sum_{j=0}^{\ell - 1} 3^{\ell - 1 - j} 2^{B_j} \le (2(3/2)^\ell - 2) 2^{B_{\ell - 1}}$.

In every branch, since $K_i > 1$ for all $i$, setting $C_{\mathrm{casc}}(\ell) := \max\bigl(3 + \prod_{i=0}^{\ell - 2} K_i,\ (2(3/2)^\ell - 2)\prod_{i=0}^{\ell - 2} K_i\bigr)$ gives $d \le C_{\mathrm{casc}}(\ell) (\Delta_1 \Delta_2)^{\ell - 1}$.

*Step 3:* Raising Step 2 to power $1/(\ell - 1)$ and multiplying by Step 1 gives $d^{(3\ell - 2)/(\ell - 1)} \le C_{\mathrm{casc}}(\ell)^{1/(\ell - 1)} C_{\mathrm{arch}}(\ell) x_0$, so $\kappa_{2, \ell} = \kappa_{\ell, 2} := \max\bigl(2 \cdot 3^{\ell - 1},\ (C_{\mathrm{casc}}(\ell)^{1/(\ell - 1)} C_{\mathrm{arch}}(\ell))^{(\ell - 1)/(3\ell - 2)}\bigr)$ is valid for both orders. $\square$

**Proof of Theorem 3(3).**
The upper bound $d \le C x_0^{1/3}$ follows from the general $2$-block bound with $(h_1, h_2) = (3, 4)$ or $(4, 3)$. For the lower bound with $c = 1/2$ in both orders, fix $s \ge 1$ and put $P = 2^{s+6}$, $d = 57 + P/2$, and $(q_1, q_2) = (27, 81)$ for $(0, 3, 7)$ or $(81, 27)$ for $(0, 4, 7)$. Choose the unique positive odd integer $w < 2 q_1 q_2$ satisfying
$$P^2 w \equiv P + q_2 \pmod{q_1 q_2}.$$
Set $u_2 = w$, $u_1 = (P u_2 - 1)/q_2$, and $u_0 = (P u_1 - 1)/q_1$. Both $u_1, u_0 \in \mathbb{Z}_{\ge 1}$ are odd, $\gcd(u_0, u_1) = 1$, and $C_3(4, 1+s, 1) = C_4(1, 1, 3+s, 1) = 57 + 2^{s+5} = d$. By Lemma 1(3) on both blocks, $x_0 = u_0 d$ realizes the exact concatenation of $(4, 1+s, 1)$ and $(1, 1, 3+s, 1)$ (in the chosen order) with $\gcd(x_0, x_{k_1}, x_{k_2}) = d$. Moreover, $u_1 < P u_2 / q_2$ and $u_0 < P u_1 / q_1$ imply $u_0 < P^2 w / (q_1 q_2) < 2 P^2$, while $d > P/2$, so $d^3/x_0 = d^2/u_0 > (P/2)^2 / (2 P^2) = 1/8$, giving $d > \frac{1}{2} x_0^{1/3}$.

For the additional $(\Delta_1, \Delta_2) = (1, 5)$ resonant family on $(0, 3, 7)$: for every $s \ge 1$, since $2$ is a primitive root modulo $243 = 3^5$ ($\varphi(243) = 162$) and $86$ is coprime to $3$, there is a unique $b_3 \in [1, 162]$ with $2^{s+6+b_3} \equiv 86 \equiv 5 \pmod{81}$ and in fact $\equiv 86 \pmod{243}$, making $u_1 := (2^{s+6+b_3} - 5)/81 \in \mathbb{Z}_{\ge 1}$ odd and coprime to $3$ (since $2^{s+6+b_3} - 5 \equiv 81 \not\equiv 0 \pmod{243}$). Next, since $2$ is a primitive root modulo $27$ ($\varphi(27) = 18$) and $\gcd(u_1, 3) = 1$, there is a unique $a_2 \in [1, 18]$ with $2^{3+s+a_2} u_1 \equiv 1 \pmod{27}$, making $u_0 := (2^{3+s+a_2} u_1 - 1)/27 \in \mathbb{Z}_{\ge 1}$ odd. Setting $a = (1+s, 2, a_2)$, $b = (1, s, 5, b_3)$, $d = C_3(a) = 9 + 14 \cdot 2^s$, and $(x_0, x_3, x_7) = (u_0 d, u_1 d, d)$ satisfies $C_4(b) = 5 d$ and Lemma 1(3) on both blocks, giving $\gcd(x_0, x_3, x_7) = d$ and $d^3/x_0 = d^2/u_0 > 27 \cdot 81 \cdot 14^2 / 2^{9+18+162} > 0$.

For $(0,4,7)$, keep the same words and reverse their order. Choose $a_2\in[1,54]$ so $2^{s+3+a_2}\equiv 28\pmod{81}$. Then $u_1=(2^{s+3+a_2}-1)/27$ is positive, odd and $1\bmod 3$. Choose $b_3\in[1,54]$ so $2^{s+6+b_3}u_1\equiv 5\pmod{81}$, and put $u_0=(2^{s+6+b_3}u_1-5)/81$. Both choices exist by the order calculation above, and $u_0$ is positive and odd. With $u_2=1$, the endpoint identities in the reversed order have cofactors $(5,1)$. Lemma 1(3) realizes both blocks, and the last endpoint $d$ forces the triple GCD to be exactly $d$. Now $u_0<2^{2s+9+54+54}/(81\cdot 27)$ and $d>14\cdot2^s$. Thus $d^3/x_0>27\cdot81\cdot14^2/2^{117}$. In each construction $d$ tends to infinity, so the starts are unbounded. $\square$

## Exact certificates and sampled checks

The forward box uses all positive compositions with $k\le A\le\lfloor\log_2(\lfloor U_k/5\rfloor)\rfloor$ when $\lfloor U_k/5\rfloor\ge1$, where $U_k=\lfloor(10/3)(16/5)^{k-1}\rfloor$. For each such $A$, enumerate every integer $m\ge5$ coprime to $6$ with $3^k<2^A m\le U_k$. The composition counts at horizons 1 through 10 are $0,0,0,1,6,7,36,165,220,1001$, totaling 1,436 including strata with no eligible multipliers. At each candidate test exact divisibility by $\Delta=2^A m-3^k$, positivity and oddness, then replay the resulting orbit. The complete witness is $31,47,71,107,161,121,91,137,103,155$. A separate scan of 100,001 odd starts through 200,001 gives the same witness set. Figure 1 shows the witness and representative backward jumps.

The two-point scans check both inequalities of Theorem 2(1) on 150,001 odd starts through 300,001 at each of $k=2,3,4,5$, with zero violations. The proposed quadratic expression $3^k C_k(a)^2/[P(P-1)]$ fails at $x_0=3$, $k=2$. The orbit is $3,5,1$, so $C_2=5$, $P=32$, and $1/3>225/992$. The certificate checks the first six terms of the primitive-root sequences at each horizon and each $m\in\{1,5\}$. Figure 2 shows the exact limits and global maxima.

The cascade constants, with integer upper bounds on $\kappa_{2,\ell}=\kappa_{\ell,2}$, are as follows.

| $\ell$ | $C_{\mathrm{arch}}$ | $C_{\mathrm{casc}}$ | Upper bound on $\kappa$ | Exponent |
|---|---|---|---|---|
| 3 | $3025/2$ | $513$ | $20$ | $2/7$ |
| 4 | $34067/4$ | $87750$ | $54$ | $3/10$ |
| 5 | $348205/8$ | $2633330007/32$ | $162$ | $4/13$ |

The inequalities for indices $(0,2,5)$, $(0,3,5)$, $(0,2,6)$ and $(0,4,6)$ hold in the sample of all 150,001 odd starts through 300,001, with zero violations. The equal-gap instances use $(\ell,r)=(2,2),(2,3),(3,2),(3,3),(4,2)$ and $s=1,\ldots,6$. The two resonance constructions at $(0,3,7)$ and $(0,4,7)$ are checked at the same six parameters. Figure 3 reports the proved exponents and selected family samples. The finite scans serve as checks of the inequalities, whose universal quantifiers follow from the proofs.

## Cleared-denominator control

With a variable denominator $D_0$, consider $2^{a_j}N_{j+1}=3N_j+D_0$. For every even $t\ge 4$ take $N=2^t+3$, $(N_0,N_1,N_2)=(N,5,N)$ and $D_0=2^{t+1}-9$. Direct substitution gives exact valuations $(t,1)$. We have $D_0=2N-15$, $N\equiv1\bmod3$, and $N\bmod5\in\{2,4\}$, so $\gcd(N,6D_0)=1$. Also $D_0\bmod5\in\{3,4\}$, giving $\gcd(5,6D_0)=1$. Here $\gcd(N_0,N_2)=N_0$ grows linearly. In the integer map the fixed denominator $D_0=1$ makes the affine remainder a function of the word alone. The certificate checks $t=4,6,8,10$.

## Figures

![Forward witness and backward family.](figures/fig1_forward_backward_asymmetry.png)

![Two-point global maxima and limiting constants, normalized by the overall limiting constant.](figures/fig2_two_point_envelope_drop.png)

![Three-point exponent regimes and selected exact family samples.](figures/fig3_three_point_trichotomy.png)

## External references

- Y. Bugeaud, P. Corvaja and U. Zannier (2003). *An upper bound for the G.C.D. of $a^n-1$ and $b^n-1$*. Mathematische Zeitschrift 243, 79–84.
- N. Ailon and Z. Rudnick (2004). *Torsion points on curves and common divisors of $a^k-1$ and $b^k-1$*. Acta Arithmetica 113, 31–38.
- J. H. Silverman (2005). *Generalized greatest common divisors, divisibility sequences, and Vojta's conjecture for blowups*. [arXiv:math/0407415](https://arxiv.org/abs/math/0407415)
- P. Corvaja and U. Zannier (2010). *Integral points, divisibility between values of polynomials and entire curves on surfaces*. [DOI](https://doi.org/10.1016/j.aim.2010.03.017)
- A. Ostafe and I. E. Shparlinski (2014). *On irreducible divisors of iterated polynomials*. [DOI](https://doi.org/10.4171/rmi/809)
- L.-C. Hsia and T. J. Tucker (2017). *Greatest common divisors of iterates of polynomials*. [DOI](https://doi.org/10.2140/ant.2017.11.1437)
