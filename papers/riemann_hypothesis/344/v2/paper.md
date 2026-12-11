# Unconditional Exceptional-Set Probability Bounds for Squarefree Characteristic Polynomials and the `PropW` Defect Bound

## Abstract

We provide a self-contained natural-language exposition of the unconditional local, arithmetic, and permutation-theoretic probability estimates governing the exceptional sets of squarefree characteristic polynomials over finite fields, culminating in the complete proof of the `PropW` defect bound consumed by the downstream row-weight theorem (`weightAllRows_of` via `locShare_le_Wg` in `ConcNWeight.lean`, feeding `linkIRR_of_allRows` in `ConcNP.lean`) of the degree-seven integral period-map architecture [2–6]. For any finite field $K = \mathbb{F}_q$ with $q \ge 4096$ and degree $N \ge 100$, we establish five unconditional estimates for the subprobability mass $\mathrm{sqWeight}$ on $\mathrm{sqSet}$ and any probability extension $P$ on $K^N$: (1) squarefree mass lower bound $\ge 1 - 2/q$; (2) root-injectivity failure bound $\le 23 \log q / \sqrt{q}$ outside an explicit bad-prime set; (3) character collision bound $\le \frac{1}{4\min(q_1,d)} + \frac{1 + \log N}{q-1}$ under the arithmetic hypotheses $16 \mid (q-1)$ and distinct odd primes $q_1, d \mid (q-1)$ with $\max(q_1, d) \ge 16$; (4) sub-degree factor bound $\le 7/8$ for $1 \le a < N$ via Lemma P; and (5) large-prime-degree factor defect $\le 1 - \frac{1}{5\log N}$. Combining these five bounds via a union bound and product-measure domination yields `PropW` under the stated hypotheses on $q, q_1, d, N$. This is a purely finite-field and combinatorial local result and does not construct the overarching global family or prove the Riemann Hypothesis. An accompanying zero-float exact-rational pytest supplement validates the finite combinatorial and algebraic identities.

---

## 1. Introduction and Architectural Motivation

In the modular approach to the Riemann Hypothesis through degree-seven automorphic period maps on reductive groups (developed across rStation Papers #320 [2], #323 [3], #327 [4], and #339 [5], alongside the Lean formalization [6]), one constructs families of division-row lattices parameterized by high-degree polynomials over finite fields. A central technical milestone in this program is verifying that the family-level characteristic polynomials satisfy strong Galois irreducibility and root separation properties—formalized as the condition $\mathrm{GoodAt}(K, L, N, (f_v)_{v \in \iota}, \chi)$ across an index set $\iota$ of finite places.

Earlier programmatic descriptions often treated the exceptional sets where $\mathrm{GoodAt}$ fails as unverified axiomatic contracts. However, these probability bounds are established **unconditionally** by synthesizing finite-field polynomial statistics (motivated by the $\mathrm{GL}_N$ torus-weight combinatorics of Andrews and Thiem [1]), permutation group theory ($S_N$ cycle distributions and derangements, cf. [7]), and centralizer torus order bounds.

The purpose of this paper is to give a complete, rigorous, and self-contained natural-language account of these five core exceptional estimates and their synthesis into the theorem `PropW` (Theorem 8.1), which requires $q \ge 4096$, $16 \mid (q-1)$, and distinct odd primes $q_1, d \mid (q-1)$ with $\max(q_1, d) \ge 16$, together with $N \ge 100$. In the Lean formalization [6], `PropW` is invoked inside `locShare_le_Wg` and `weightAllRows_of` (`ConcNWeight.lean`) to establish the global row-weight hypothesis `WeightAllRows`, which in turn feeds `delp_of_allRows` and `linkIRR_of_allRows` (`ConcNP.lean`).

### Scope and Explicit Separation
- **Focus:** This paper proves unconditional counting and measure bounds for random polynomials over finite fields and permutation statistics in $S_N$, culminating in Theorem 8.1 under the explicit arithmetic hypotheses on $q, q_1, d, N$.
- **Independence:** This paper makes no automorphic assumptions and does not claim an unconditional proof of the Riemann Hypothesis or the existence of the overarching global family. Its results are purely algebraic, combinatorial, and analytic theorems over finite fields.

---

## 2. Setting, Definitions, and the Natural Squarefree Measure

Let $K = \mathbb{F}_q$ be a finite field of cardinality $q$, and let $L = \overline{K}$ be an algebraic closure of $K$. Let $N \ge 100$ be a fixed degree.

For a coefficient vector $c = (c_0, c_1, \dots, c_{N-1}) \in K^N$, let $\mathrm{monicOf}(c) \in K[X]$ be the monic polynomial
$$
\mathrm{monicOf}(c) = X^N + \sum_{i=0}^{N-1} c_i X^i.
$$
The set of squarefree monic polynomials with nonzero constant term is denoted:
$$
\mathrm{sqSet}(K, N) = \{ c \in K^N : \mathrm{Squarefree}(\mathrm{monicOf}(c)) \text{ and } (\mathrm{monicOf}(c))(0) \neq 0 \}.
$$

For any monic polynomial $f \in K[X]$, if its unique factorization into monic irreducible factors is $f = \prod_{i=1}^k P_i$, its **degree type** $\mathrm{degType}(f)$ is the multiset of degrees $\{ \deg P_1, \dots, \deg P_k \}$.
The natural subprobability mass $\mathrm{sqWeight}$ on polynomials is defined by:
$$
\mathrm{sqWeight}(f) = \prod_{i=1}^k \frac{1}{q^{\deg P_i} - 1}.
$$
When evaluated on $\mathrm{monicOf}(c)$ for $c \in \mathrm{sqSet}(K, N)$, this weight corresponds to the natural Haar/Euler product weight on the maximal torus of $\mathrm{GL}_N(K)$ conjugate to the companion matrix of $f$ (cf. Andrews–Thiem [1]). As shown by the type-set weight comparison in Section 6 (Step 1 of Theorem 6.1, applied to all partitions of $N$), the total mass $\sum_{c \in \mathrm{sqSet}(K, N)} \mathrm{sqWeight}(\mathrm{monicOf}(c))$ is at most $1$; hence $\mathrm{sqWeight}$ is a subprobability mass on $\mathrm{sqSet}(K, N)$ and admits a probability extension $P : K^N \to \mathbb{R}_{\ge 0}$ satisfying $\sum_{c \in K^N} P(c) = 1$ and $P(c) = \mathrm{sqWeight}(\mathrm{monicOf}(c))$ for all $c \in \mathrm{sqSet}(K, N)$ (with the remaining mass $1 - \sum_{c \in \mathrm{sqSet}(K, N)} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \ge 0$ supported on $S_1 = K^N \setminus \mathrm{sqSet}(K, N)$).

### Prime-to-Part Projection and the Bad-Prime Set $\mathrm{BB}(q, N)$

1. **Prime-to-Part Projection ($\mathrm{primeToPart}_\ell$):** Let $M$ be a monoid and let $x \in M$ be an element of finite multiplicative order $m_x = \mathrm{ord}(x) \ge 1$. For any prime $\ell$, factor $m_x = \ell^v m$ where $v = v_\ell(m_x)$ is the $\ell$-adic valuation of $m_x$ and $\ell \nmid m$ (the $\ell$-free part $\mathrm{ord}_{\ell'}(m_x)$). Define
   $$
   \mathrm{primeToPart}_\ell(x) := x^{(\ell^v)^{\varphi(m)}},
   $$
   where $\varphi$ is Euler's totient function. Since $\gcd(\ell^v, m) = 1$, Euler's theorem gives $(\ell^v)^{\varphi(m)} \equiv 1 \pmod m$, while $\ell^v \mid (\ell^v)^{\varphi(m)}$ (for $m = 1$, $\varphi(1) = 1$ and $x^{\ell^v} = 1$). Consequently, $\mathrm{primeToPart}_\ell(x)$ is the unique $\ell'$-part of $x$: it has order $m$, satisfies $x^{\ell^v} = \mathrm{primeToPart}_\ell(x)^{\ell^v}$, and for any two finite-order elements $x, y \in M$,
   $$
   \mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(y) \iff \exists a \ge 0,\; x^{\ell^a} = y^{\ell^a}.
   $$
   Moreover, any monoid endomorphism $\psi : M \to M$ preserves finite orders and commutes with $\mathrm{primeToPart}_\ell$: $\mathrm{primeToPart}_\ell(\psi(x)) = \psi(\mathrm{primeToPart}_\ell(x))$. In particular, if $x^n = 1$ with $\ell \nmid n$, then $v = 0$ and $\mathrm{primeToPart}_\ell(x) = x$.

2. **Bad-Prime Set ($\mathrm{BB}(q, N)$):** For integers $q \ge 2$ and $N \ge 1$, define the finite bad-prime set
   $$
   \mathrm{BB}(q, N) := \{q\} \cup \left\{ \ell \le q^N : \ell \text{ prime},\; \exists d \in \{1, \dots, N\},\; q^d < \ell^{4 v_\ell(q^d - 1)} \right\}.
   $$
   Thus, if a prime $\ell$ satisfies $\ell \notin \mathrm{BB}(q, N)$, then $\ell \neq q$ and for every $d \in \{1, \dots, N\}$ we have $\ell^{4 v_\ell(q^d - 1)} \le q^d$, i.e., $\ell^{v_\ell(q^d - 1)} \le q^{d/4}$ (since any prime $\ell > q^N$ cannot divide $q^d - 1$ for $1 \le d \le N$, so $v_\ell(q^d - 1) = 0$ and $\ell^0 = 1 \le q^d$ holds automatically).

### Symbol Dictionary
For traceability against the Appendix provenance table, the primary mathematical objects correspond to the following formalized symbols: $\mathrm{monicOf}$ (`monicOf`), $\mathrm{sqSet}$ (`sqSet`), $\mathrm{sqWeight}$ (`sqWeight`), $\mathrm{primeToPart}_\ell$ (`primeToPart`), $\mathrm{BB}(q, N)$ (`BB`), and $\mathrm{GoodAt}$ (`GoodAt`).

### The Five Exceptional Sets
The condition $\mathrm{GoodAt}(K, L, N, (f_v)_{v \in \iota}, \chi)$ states that for each place $v \in \iota$:
1. $f_v$ is monic of degree $N$ with nonzero constant term, and $f_v$ is squarefree.
2. For all primes $\ell \notin \mathrm{BB}(q, N)$, the map $\mathrm{primeToPart}_\ell$ is injective on the root set of $f_v$ in $L$.
3. For all primes $\ell \neq q$ and all characters $\chi(v, j)$, no root $x$ of $f_v$ satisfies $\mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(\chi(v, j)^{\pm 1})$.
4. For all integers $1 \le a \le N/2$, there exists at least one place $v$ such that $f_v$ has no factor of degree $a$.
5. There exists at least one place $v$ such that $f_v$ has an irreducible factor $P$ of prime degree $p$ with $N/2 < p \le N - 3$.

Failure of $\mathrm{GoodAt}$ is therefore covered by the union of five exceptional subsets of $K^N$:
- $S_1 = K^N \setminus \mathrm{sqSet}(K, N)$ (non-squarefree polynomials or zero constant term).
- $S_3 = \{ c \in \mathrm{sqSet}(K, N) : \exists \ell \text{ prime}, \ell \notin \mathrm{BB}(q, N), \neg \mathrm{InjOn}(\mathrm{primeToPart}_\ell, \mathrm{rootSet}(\mathrm{monicOf}(c))) \}$.
- $S_4(c_0) = \{ c \in \mathrm{sqSet}(K, N) : \exists \ell \text{ prime}, \ell \neq q, \exists x \in \mathrm{rootSet}(\mathrm{monicOf}(c)), \mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(c_0) \}$.
- $S_5(a) = \{ c \in \mathrm{sqSet}(K, N) : \exists h \mid \mathrm{monicOf}(c), \deg h = a \}$.
- $S_6 = \{ c \in \mathrm{sqSet}(K, N) : \neg \exists P \mid \mathrm{monicOf}(c), P \text{ irreducible}, \deg P \text{ prime}, N/2 < \deg P \le N - 3 \}$.

---

## 3. Local Estimate I: Squarefree Mass Lower Bound

**Theorem 3.1 (Squarefree Mass Lower Bound).**
*Let $K = \mathbb{F}_q$ and $N \ge 1$. Then:*
$$
\sum_{c \in \mathrm{sqSet}(K, N)} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \ge 1 - \frac{2}{q}.
$$
*Consequently, for any probability measure $P$ on $K^N$ coinciding with $\mathrm{sqWeight}$ on $\mathrm{sqSet}(K, N)$, the non-squarefree set $S_1$ satisfies:*
$$
\mathrm{wtOf}(P, S_1) \le \frac{2}{q}.
$$

*Proof.*
For any $c \in \mathrm{sqSet}(K, N)$, the sum of degrees in $\mathrm{degType}(\mathrm{monicOf}(c))$ is $N$. Since $q^d - 1 < q^d$, we have:
$$
\mathrm{sqWeight}(\mathrm{monicOf}(c)) = \prod_{d \in \mathrm{degType}} \frac{1}{q^d - 1} \ge \prod_{d \in \mathrm{degType}} \frac{1}{q^d} = q^{-N}.
$$
Therefore:
$$
\sum_{c \in \mathrm{sqSet}(K, N)} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \ge |\mathrm{sqSet}(K, N)| \cdot q^{-N}.
$$
To lower-bound $|\mathrm{sqSet}(K, N)|$, note that there are $q^N$ monic polynomials of degree $N$ over $K$. Exactly $q^{N-1}$ of these have constant term $0$ (corresponding to $c_0 = 0$). Furthermore, the number of non-squarefree monic polynomials of degree $N$ is $0$ for $N = 1$ and exactly $q^{N-1}$ for $N \ge 2$: indeed, writing $f = g^2 h$ with $g$ monic of maximal degree gives the generating-function identity $\frac{1}{1 - qt} = \frac{1}{1 - q t^2} \sum_{N \ge 0} s_N t^N$, where $s_N$ is the number of squarefree monic polynomials of degree $N$, yielding $s_N = q^N - q^{N-1}$ for $N \ge 2$. Subtracting both bad subsets gives:
$$
|\mathrm{sqSet}(K, N)| \ge q^N - 2 q^{N-1}.
$$
Dividing by $q^N$ gives:
$$
\frac{|\mathrm{sqSet}(K, N)|}{q^N} \ge 1 - \frac{2}{q}.
$$
Since $\sum_{c \in K^N} P(c) = 1$ and $P(c) = \mathrm{sqWeight}(\mathrm{monicOf}(c))$ on $\mathrm{sqSet}(K, N)$, the complement $S_1$ satisfies:
$$
\mathrm{wtOf}(P, S_1) = 1 - \sum_{c \in \mathrm{sqSet}(K, N)} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \le 1 - \left(1 - \frac{2}{q}\right) = \frac{2}{q}.
$$
This establishes Theorem 3.1. $\blacksquare$

---

## 4. Local Estimate II: Root Separation and Cross-Factor Counting

**Lemma 4.1 (Prime-to-Part Fiber Bound).**
*Let $\ell$ be a prime, $n \ge 1$ an integer, and $w \in L$. If $S \subseteq \{x \in L : x^n = 1 \text{ and } \mathrm{primeToPart}_\ell(x) = w\}$ is finite, then $|S| \le \ell^{v_\ell(n)}$.*

*Proof.* If $S = \emptyset$, the bound is immediate. Otherwise, fix $x_0 \in S$. For any $x \in S$, the equality $\mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(x_0)$ gives an integer $a \ge 0$ such that $x^{\ell^a} = x_0^{\ell^a}$, so $(x x_0^{-1})^{\ell^a} = 1$. Since $x^n = x_0^n = 1$, we also have $(x x_0^{-1})^n = 1$. Writing $n = \ell^v m$ with $v = v_\ell(n)$ and $\ell \nmid m$, the multiplicative order of $x x_0^{-1}$ divides $\gcd(\ell^a, \ell^v m) = \ell^{\min(a, v)} \mid \ell^v$. Thus $x x_0^{-1}$ is an $\ell^v$-th root of unity in $L$. Since $x \mapsto x x_0^{-1}$ is injective on $S$ and $L$ contains at most $\ell^v$ roots of $X^{\ell^v} - 1$, we conclude $|S| \le \ell^v$. $\blacksquare$

**Lemma 4.2 (Same-Factor Root-Collision Count).**
*Let $\delta \ge 2$ and let $\ell$ be a prime satisfying $\ell^{4 v_\ell(q^\delta - 1)} \le q^\delta$. Let $F$ be the set of monic irreducible polynomials $P \in K[X]$ of degree $\delta$ on whose root set in $L$ the map $\mathrm{primeToPart}_\ell$ is not injective. Then $|F| \le q^{3\delta/4}$.*

*Proof.* Any $P \in F$ has degree $\delta \ge 2$ and is irreducible, so $P(0) \neq 0$, and every root $x \in L$ of $P$ generates $\mathbb{F}_{q^\delta}/\mathbb{F}_q$ and hence satisfies $x^{q^\delta - 1} = 1$. Suppose $x \neq y$ are two roots of $P$ with $\mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(y)$. Since $P$ is irreducible over $K = \mathbb{F}_q$, its roots form a single Frobenius orbit, so $y = x^{q^i}$ for some $i \ge 1$ with $\delta \nmid i$. Let $z = \mathrm{primeToPart}_\ell(x)$. Because Frobenius $t \mapsto t^{q^i}$ is a monoid endomorphism of $L^\times$, it commutes with $\mathrm{primeToPart}_\ell$, giving
$$
z^{q^i} = \mathrm{primeToPart}_\ell(x^{q^i}) = \mathrm{primeToPart}_\ell(y) = z,
$$
so $z^{q^i - 1} = 1$. Since $z^{q^\delta - 1} = 1$ as well, $z^{\gcd(q^i - 1, q^\delta - 1)} = 1$, i.e., $z^{q^e - 1} = 1$ where $e = \gcd(i, \delta)$. Because $\delta \nmid i$, $e$ is a proper divisor of $\delta$, so $e \le \delta / 2$.

Now $x^{\ell^a} = z^{\ell^a}$ for $a = v_\ell(\mathrm{ord}(x))$, so $(x^{q^e - 1})^{\ell^a} = (z^{q^e - 1})^{\ell^a} = 1$. Combined with $(x^{q^e - 1})^{q^\delta - 1} = 1$, this implies $(x^{q^e - 1})^{\ell^v} = 1$ where $v = v_\ell(q^\delta - 1)$, i.e., $x^{(q^e - 1)\ell^v} = 1$. Every other root $x'$ of $P$ is a Frobenius conjugate $x^{q^j}$ and therefore also satisfies $(x')^{(q^e - 1)\ell^v} = 1$. Consequently, all $\delta$ distinct roots of every $P \in F$ lie in $\bigcup_{e \mid \delta,\, e < \delta} T_e$, where $T_e = \{u \in L : u^{(q^e - 1)\ell^v} = 1\}$. Using $2e \le \delta$ and $\ell^v \le q^{\delta/4}$, each $T_e$ has cardinality
$$
|T_e| \le (q^e - 1)\ell^v \le q^{\delta/2} \cdot q^{\delta/4} = q^{3\delta/4}.
$$
Since there are at most $\delta$ proper divisors $e$ of $\delta$ and distinct monic irreducible polynomials have disjoint root sets of size $\delta$, we obtain
$$
\delta |F| \le \sum_{\substack{e \mid \delta \\ e < \delta}} |T_e| \le \delta \cdot q^{3\delta/4},
$$
whence $|F| \le q^{3\delta/4}$. $\blacksquare$

**Lemma 4.3 (Cross-Factor Root-Collision Count).**
*Let $\delta \ge 1$, let $P' \in K[X]$ be irreducible with $P'(0) \neq 0$, and let $\ell$ be a prime satisfying $\ell^{4 v_\ell(q^\delta - 1)} \le q^\delta$. Let $C$ be the set of monic irreducible polynomials $P \in K[X]$ of degree $\delta$ with $P(0) \neq 0$ for which there exist roots $x$ of $P$ and $y$ of $P'$ in $L$ satisfying $\mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(y)$. Then $|C| \le q^{\delta/4}$.*

*Proof.* Fix a root $y_0 \in L$ of $P'$. For any $P \in C$ with witness roots $x$ of $P$ and $y$ of $P'$, irreducibility of $P'$ implies $y_0 = y^{q^k}$ for some $k \ge 0$. Set $x' = x^{q^k}$; then $x'$ is a root of $P$ (so $(x')^{q^\delta - 1} = 1$), and by Frobenius equivariance of $\mathrm{primeToPart}_\ell$ we have $\mathrm{primeToPart}_\ell(x') = \mathrm{primeToPart}_\ell(y_0)$. Thus every $P \in C$ has a root in
$$
S = \{u \in L : u^{q^\delta - 1} = 1 \text{ and } \mathrm{primeToPart}_\ell(u) = \mathrm{primeToPart}_\ell(y_0)\}.
$$
Since distinct monic irreducible polynomials share no roots, $|C| \le |S|$. By Lemma 4.1, $|S| \le \ell^{v_\ell(q^\delta - 1)} \le q^{\delta/4}$. $\blacksquare$

**Theorem 4.1 (Root-Injectivity Failure Bound).**
*Let $K = \mathbb{F}_q$ with $q \ge 4096$, and let $L = \overline{K}$. For any $N \ge 1$:*
$$
\sum_{c \in S_3} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \le 23 \frac{\log q}{\sqrt{q}}.
$$

*Proof.*
If $c \in S_3$, there exist a prime $\ell \notin \mathrm{BB}(q, N)$ and distinct roots $x \neq y$ of $\mathrm{monicOf}(c)$ in $L$ with $\mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(y)$. Factoring into monic irreducibles, let $P_1, P_2 \mid \mathrm{monicOf}(c)$ be the minimal polynomials of $x, y$ over $K$, of degrees $\delta_1, \delta_2 \in [1, N]$. Since $\mathrm{monicOf}(c)(0) \neq 0$, we have $P_1(0) \neq 0$ and $P_2(0) \neq 0$. Moreover, $\ell \notin \mathrm{BB}(q, N)$ implies $\ell^{4 v_\ell(q^d - 1)} \le q^d$ for all $1 \le d \le N$. This gives two cases:
1. **Case A (Single-factor collision):** $P_1 = P_2$ of degree $\delta = \delta_1$. Since $x \neq y$, we must have $\delta \ge 2$, and since $x \neq y$ yet $\mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(y)$, we must have $\ell \mid (q^\delta - 1)$ (otherwise $\mathrm{primeToPart}_\ell$ acts as the identity on both). For a fixed $(\delta, \ell)$ and $P \in F$, factoring $\mathrm{monicOf}(c) = P \cdot R$ gives a squarefree residual polynomial $R \in \mathrm{sqSet}(K, N - \delta)$ coprime to $P$, with $\mathrm{sqWeight}(\mathrm{monicOf}(c)) = \mathrm{sqWeight}(P)\,\mathrm{sqWeight}(R)$. By the type-set weight comparison in Section 6 (applied at degree $N - \delta$), the sum of $\mathrm{sqWeight}(R)$ over all $R \in \mathrm{sqSet}(K, N - \delta)$ is at most $1$ (and is $1$ when $N = \delta$); hence the $\mathrm{sqWeight}$-mass of all $c \in \mathrm{sqSet}(K, N)$ divisible by $P$ is at most $\mathrm{sqWeight}(P) = (q^\delta - 1)^{-1}$. By Lemma 4.2, summing over $P \in F$ contributes at most $q^{3\delta/4}/(q^\delta - 1)$.
2. **Case B (Cross-factor collision):** $P_1 \neq P_2$. By symmetry assume $\delta = \max(\delta_1, \delta_2) \ge \delta' = \min(\delta_1, \delta_2) \ge 1$; then $\ell$ must divide either $q^\delta - 1$ or $q^{\delta'} - 1$. There are at most $(q^{\delta'} - 1)$ monic irreducible polynomials $P'$ of degree $\delta'$ with $P'(0) \neq 0$ (each such $P'$ has $\delta'$ distinct nonzero roots in $\mathbb{F}_{q^{\delta'}}^\times$, so $\delta' |\mathcal{I}_{\delta'}| \le q^{\delta'} - 1$, hence $|\mathcal{I}_{\delta'}| \le q^{\delta'} - 1$). For each $P' \in \mathcal{I}_{\delta'}$ and each $P \in C$ from Lemma 4.3, $P$ and $P'$ are distinct monic irreducibles and hence coprime; factoring $\mathrm{monicOf}(c) = P P' R$ leaves a residual $R \in \mathrm{sqSet}(K, N - \delta - \delta')$ whose total $\mathrm{sqWeight}$-mass is at most $1$ by Section 6, so the $\mathrm{sqWeight}$-mass of $c \in \mathrm{sqSet}(K, N)$ divisible by $P P'$ is at most $\mathrm{sqWeight}(P)\,\mathrm{sqWeight}(P') = (q^\delta - 1)^{-1}(q^{\delta'} - 1)^{-1}$. Summing over $P \in C$ (at most $q^{\delta/4}$ by Lemma 4.3) and $P' \in \mathcal{I}_{\delta'}$ (at most $q^{\delta'} - 1$) gives at most $q^{\delta/4}/(q^\delta - 1)$ per triple $(\delta, \delta', \ell)$.

Set $s = q^{1/4} \ge 8$ and $x = s^{-1} \le 1/8$. Since $s^\delta \ge 2$ for $\delta \ge 1$, we have $(s^\delta)^4 - 1 \ge \frac{1}{2}(s^\delta)^4$, so
$$
\frac{q^{3\delta/4}}{q^\delta - 1} = \frac{(s^\delta)^3}{(s^\delta)^4 - 1} \le 2 x^\delta, \qquad \frac{q^{\delta/4}}{q^\delta - 1} = \frac{s^\delta}{(s^\delta)^4 - 1} \le 2 (x^3)^\delta.
$$
Furthermore, for any $d \ge 1$, the number $\omega(q^d - 1)$ of distinct prime factors of $q^d - 1$ satisfies $2^{\omega(q^d - 1)} \le q^d - 1 < q^d$, so taking logarithms and using $\log 2 > 2/3$ yields $\omega(q^d - 1) \le \frac{3}{2} d \log q$. Also:
- For $x \le 1/8$, using $\delta \le 2^\delta$ gives $\sum_{\delta=2}^N \delta x^\delta \le \sum_{\delta=2}^N (2x)^\delta \le \frac{4x^2}{1 - 2x} \le \frac{16}{3} x^2$.
- For $y = x^3 \le 1/512$, using $\delta^2 \le 4^\delta$ gives $\sum_{\delta=1}^N \delta^2 y^\delta \le \sum_{\delta=1}^N (4y)^\delta \le \frac{4y}{1 - 4y} \le 5 y = 5 x^3$.

Summing over $\delta$ and $\ell$ in Case A (at most $\frac{3}{2}\delta \log q$ primes) and over $\delta$, $\delta' \in [1, \delta]$, and $\ell$ in Case B (at most $\frac{3}{2}(\delta + \delta')\log q \le 3\delta \log q$ primes, with $\delta$ choices of $\delta'$) gives:
- For Case A:
  $$
  \mathrm{wtOf}(\mathrm{Case\ A}) \le 3 \log q \sum_{\delta=2}^N \delta x^\delta \le 3 \log q \left(\frac{16}{3} x^2\right) = 16 x^2 \log q.
  $$
- For Case B:
  $$
  \mathrm{wtOf}(\mathrm{Case\ B}) \le 6 \log q \sum_{\delta=1}^N \delta^2 x^{3\delta} \le 6 \log q (5 x^3) = 30 x^3 \log q \le \frac{30}{8} x^2 \log q < 7 x^2 \log q.
  $$
Adding the two contributions gives:
$$
\mathrm{wtOf}(S_3) \le (16 + 7) x^2 \log q = 23 x^2 \log q = 23 \frac{\log q}{\sqrt{q}},
$$
since $x^2 = s^{-2} = q^{-1/2} = 1/\sqrt{q}$. This completes the proof of Theorem 4.1. $\blacksquare$

---

## 5. Local Estimate III: Centralizer Torus Aggregation and Character Collisions

**Lemma 5.1 (Prime-Power Order Share).**
*Let $n = q - 1$ satisfy $16 \mid n$, and let $q_1, d$ be distinct odd primes dividing $n$ with $\max(q_1, d) \ge 16$. Then:*
$$
\frac{\sum_{\ell \mid n} \ell^{v_\ell(n)}}{n} \le \frac{1}{4 \min(q_1, d)}.
$$

*Proof.* Factor $n = x y z P$, where $x = 2^{v_2(n)} \ge 16$, $y = q_1^{v_{q_1}(n)} \ge q_1$, $z = d^{v_d(n)} \ge d$, and $P = \prod_{\ell \mid n,\, \ell \notin \{2, q_1, d\}} \ell^{v_\ell(n)}$. Let $T = \sum_{\ell \mid n,\, \ell \notin \{2, q_1, d\}} \ell^{v_\ell(n)}$. For any finite set of integers $a_i \ge 2$, induction on the set size gives $\sum a_i \le \prod a_i$ (and $0 \le 1$ when empty), so $T \le P$ and $P \ge 1$.

Without loss of generality assume $m = \min(q_1, d) = q_1$ (the case $d < q_1$ is symmetric by swapping $y$ and $z$). Then $y \ge m$, $z \ge \max(q_1, d) \ge 16$, and $z \ge m$. Consequently:
- $16 m \le y z P \implies 4 m x \le \frac{1}{4} x y z P$;
- $16 m \le x z P \implies 4 m y \le \frac{1}{4} x y z P$;
- $16 m \le x y P \implies 4 m z \le \frac{1}{4} x y z P$;
- $16 m \le x y z$ (as $x \ge 16, y \ge m, z \ge 1$) and $T \le P \implies 16 m T \le x y z P \implies 4 m T \le \frac{1}{4} x y z P$.

Adding these four inequalities yields $4 m (x + y + z + T) \le x y z P = n$, which rearranges to the stated bound. $\blacksquare$

**Lemma 5.2 (Prime-Power Order Count).**
*Let $q \ge 2$ satisfy $4 \mid (q - 1)$, and let $\delta \ge 1$. Then:*
$$
\sum_{\ell \mid (q^\delta - 1)} \ell^{v_\ell(q^\delta - 1)} \le \delta(q - 1) + \frac{q^\delta - 1}{q - 1}.
$$

*Proof.* Set $A = q - 1$ and $B = (q^\delta - 1)/(q - 1) \in \mathbb{Z}_{\ge 1}$. Partition the primes dividing $q^\delta - 1$ into two subsets:
1. **Primes $\ell \mid A$:** Since $4 \mid (q - 1)$ (covering $\ell = 2$) and $\ell \nmid q$, the Lifting the Exponent Lemma gives $v_\ell(q^\delta - 1) = v_\ell(q - 1) + v_\ell(\delta) = v_\ell(\delta A)$. Since $\ell^{v_\ell(\delta A)} \ge 2$ for each such prime, their sum is bounded by their product, which divides $\delta A$: $\sum_{\ell \mid A} \ell^{v_\ell(q^\delta - 1)} \le \delta(q - 1)$.
2. **Primes $\ell \nmid A$:** Here $v_\ell(q^\delta - 1) = v_\ell(B) \ge 1$. Again each term $\ell^{v_\ell(B)} \ge 2$, so the sum is bounded by the product, which divides $B$: $\sum_{\ell \nmid A} \ell^{v_\ell(q^\delta - 1)} \le B$.

Adding both parts yields $\delta(q - 1) + B$. $\blacksquare$

**Theorem 5.1 (Character Collision Bound).**
*Let $K = \mathbb{F}_q$ with $16 \mid (q-1)$, $q_1, d \mid (q-1)$ distinct odd primes with $\max(q_1, d) \ge 16$, and let $c_0 \in K^\times$. For any $N \ge 1$:*
$$
\sum_{c \in S_4(c_0)} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \le \frac{1}{4 \min(q_1, d)} + \frac{1 + \log N}{q - 1}.
$$

*Proof.*
Let $B(\delta, c_0)$ denote the set of monic irreducible polynomials $P \in K[X]$ of degree $\delta$ with $P(0) \neq 0$ having a root $x \in L$ such that $\mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(c_0)$ for some prime $\ell \neq q$. Because $c_0 \in K^\times$, Frobenius fixes $c_0$ ($c_0^q = c_0$), so if one root $x$ of $P$ satisfies $\mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(c_0)$, then every Frobenius conjugate $x^{q^i}$ (i.e., all $\delta$ distinct roots of $P$) satisfies the same equation.

1. **Degree $\delta = 1$:** Here $P(X) = X - x$ with $x \in K^\times$. If $x = c_0$, then $\mathrm{primeToPart}_2(x) = \mathrm{primeToPart}_2(c_0)$ already holds (with $2 \mid (q-1)$); if $x \neq c_0$, then $\ell$ must divide $q - 1$ (otherwise $\mathrm{primeToPart}_\ell$ is the identity on $K^\times$). By Lemma 4.1, each prime $\ell \mid (q - 1)$ contributes at most $\ell^{v_\ell(q - 1)}$ elements $x \in K^\times$. Applying Lemma 5.1 gives:
   $$
   \frac{|B(1, c_0)|}{q - 1} \le \frac{\sum_{\ell \mid (q-1)} \ell^{v_\ell(q-1)}}{q - 1} \le \frac{1}{4 \min(q_1, d)}.
   $$
2. **Degrees $\delta \ge 2$:** Any root $x$ of $P \in B(\delta, c_0)$ does not lie in $K$, so $x \neq c_0$. Thus $\mathrm{primeToPart}_\ell(x) = \mathrm{primeToPart}_\ell(c_0)$ forces $\ell \mid (q^\delta - 1)$ (otherwise both sides reduce to $x$ and $c_0$). Since distinct monic irreducible polynomials have disjoint root sets of size $\delta$, Lemma 4.1 and Lemma 5.2 give:
   $$
   \delta |B(\delta, c_0)| \le \sum_{\ell \mid (q^\delta - 1)} \ell^{v_\ell(q^\delta - 1)} \le \delta(q - 1) + \frac{q^\delta - 1}{q - 1}.
   $$
   Dividing by $\delta(q^\delta - 1)$ and noting $(q-1)/(q^\delta - 1) \le q^{-(\delta-1)}$ yields:
   $$
   \frac{|B(\delta, c_0)|}{q^\delta - 1} \le \frac{1}{q^{\delta-1}} + \frac{1}{\delta(q - 1)}.
   $$
For each $P \in B(\delta, c_0)$, factoring $\mathrm{monicOf}(c) = P \cdot R$ leaves a residual $R \in \mathrm{sqSet}(K, N - \delta)$ whose total $\mathrm{sqWeight}$-mass is at most $1$ by Section 6, so the $\mathrm{sqWeight}$-mass of $c \in \mathrm{sqSet}(K, N)$ divisible by $P$ is at most $(q^\delta - 1)^{-1}$. Summing over $\delta = 2, \dots, N$:
- The geometric part gives $\sum_{\delta=2}^N q^{-(\delta-1)} \le \frac{1}{q-1}$.
- The harmonic part gives $\frac{1}{q-1} \sum_{\delta=2}^N \frac{1}{\delta} \le \frac{\log N}{q-1}$.

Adding the $\delta = 1$ contribution gives:
$$
\mathrm{wtOf}(S_4(c_0)) \le \frac{1}{4\min(q_1, d)} + \frac{1 + \log N}{q-1}.
$$
This establishes Theorem 5.1. $\blacksquare$

---

## 6. Local Estimate IV: Lemma P and Proper-Degree Factor Bounds

**Theorem 6.1 (Sub-Degree Factor Bound).**
*Let $K = \mathbb{F}_q$ and let $1 \le a < N$. Then:*
$$
\sum_{c \in S_5(a)} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \le \frac{7}{8}.
$$

*Proof.*
The proof establishes a bridge between polynomial factorization and permutation cycle statistics:
1. **Type-Set Weight Transfer:** For any partition $\lambda \vdash N$ with multiplicity $m_d$ of part $d$, the number of squarefree monic polynomials of degree $N$ over $K$ with degree type $\lambda$ is $\prod_d \binom{|\mathcal{I}_d|}{m_d} \le \prod_d \frac{(q^d - 1)^{m_d}}{d^{m_d} m_d!}$ (since $d |\mathcal{I}_d| \le q^d - 1$ for $P(0) \neq 0$, or $q^d$ in general). Multiplying by $\mathrm{sqWeight} = \prod_d (q^d - 1)^{-m_d}$ bounds the total mass of degree type $\lambda$ by $\prod_d (d^{m_d} m_d!)^{-1}$, which is the exact cycle-type probability of $\lambda$ in $S_N$ (cf. Andrews–Thiem [1] for the $\mathrm{GL}_N(K)$ torus-type interpretation). Summing over any partition class $\mathcal{A}$ gives:
   $$
   \sum_{c \in \mathrm{sqSet},\, \mathrm{degType}(c) \in \mathcal{A}} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \le \frac{|\{ \sigma \in S_N : \mathrm{partition}(\sigma) \in \mathcal{A} \}|}{N!}.
   $$
   In particular, taking $\mathcal{A}$ to be all partitions of $N$ shows $\sum_{c \in \mathrm{sqSet}(K, N)} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \le 1$ (for every $N \ge 1$, with empty-product convention $1$ at $N = 0$), confirming that $\mathrm{sqWeight}$ is a subprobability mass and admits a probability extension $P$ on $K^N$.
2. **Subsum to Subgroup Invariance:** A polynomial has a divisor of degree $a$ if and only if $a$ is a sub-sum of its degree type multiset. In $S_N$, a permutation has cycle lengths summing to $a$ on a sub-multiset if and only if it stabilizes a subset $A \subset \{1, \dots, N\}$ of cardinality $a$. (While Eberhard, Ford, and Green [7, Theorem 1.1] determine the asymptotic $i(N, a) \asymp a^{-\delta}(1 + \log a)^{-3/2}$ for $1 \le a \le N/2$, Lemma P below gives the completely elementary uniform bound $7/8$ needed here.)
3. **Lemma P (Permutation Stabilizer Bound):** *For all integers $N \ge 2$ and $1 \le a < N$,*
   $$
   8 \cdot |\{ \sigma \in S_N : \exists A \subseteq \{1, \dots, N\},\; |A| = a,\; \sigma(A) = A \}| \le 7 \cdot N!.
   $$

   *Proof of Lemma P.* We establish three elementary facts and combine them via a double-counting inequality.

   - **(a) Derangement and fixed-point counts.** For any integer $n \ge 1$, let $d_n$ be the number of derangements (fixed-point-free permutations) in $S_n$. We claim $2 d_n \le n!$ for all $n \ge 1$. Indeed, $2 d_1 = 0 \le 1!$ and $2 d_2 = 2 \le 2!$; for $n = k + 3 \ge 3$, strong induction and the standard recurrence $d_{k+3} = (k+2)(d_{k+2} + d_{k+1})$ give
     $$
     2 d_{k+3} = (k+2)(2 d_{k+2} + 2 d_{k+1}) \le (k+2)\big((k+2)! + (k+1)!\big) = (k+2)(k+3)(k+1)! = (k+3)!.
     $$
     Since every permutation in $S(\beta)$ on a finite set $\beta$ of size $n \ge 1$ is either a derangement or has at least one fixed point, the number of permutations of $\beta$ with at least one fixed point satisfies
     $$
     2 \cdot |\{\tau \in S(\beta) : \exists x \in \beta,\, \tau(x) = x\}| = 2(n! - d_n) \ge n!.
     $$

   - **(b) Stabilizer upper bound and doubly-fixed lower bound for a fixed subset $A$.** Fix $A \subseteq \{1, \dots, N\}$ with $|A| = a$ and $1 \le a < N$ (so $|A| \ge 1$ and $|A^c| = N - a \ge 1$). Any $\sigma \in S_N$ with $\sigma(A) = A$ restricts to a pair $(\sigma|_A, \sigma|_{A^c}) \in S(A) \times S(A^c)$, giving an injection
     $$
     |\{\sigma \in S_N : \sigma(A) = A\}| \le a!(N - a)!.
     $$
     Call a pair $(\sigma, A)$ *doubly-fixed* if $\sigma(A) = A$, $\sigma$ has at least one fixed point $x \in A$, and $\sigma$ has at least one fixed point $y \in A^c$. Combining any permutation $\alpha \in S(A)$ having a fixed point with any $\beta \in S(A^c)$ having a fixed point yields a doubly-fixed $\sigma \in S_N$ stabilizing $A$. By part (a) applied to $\beta = A$ and $\beta = A^c$,
     $$
     a!(N - a)! \le \big(2 |\{\alpha \in S(A) : \exists x \in A,\, \alpha(x)=x\}|\big) \big(2 |\{\beta \in S(A^c) : \exists y \in A^c,\, \beta(y)=y\}|\big) \le 4 \cdot |\{\sigma \in S_N : (\sigma, A) \text{ is doubly-fixed}\}|.
     $$

   - **(c) Pointwise fixed-point-exchange bound and double counting.** For each $\sigma \in S_N$, let
     $$
     \mathcal{I}(\sigma) := \{A \subseteq \{1, \dots, N\} : |A| = a,\; \sigma(A) = A\}, \qquad
     \mathcal{G}(\sigma) := \{A \in \mathcal{I}(\sigma) : (\sigma, A) \text{ is doubly-fixed}\},
     $$
     and let $\mathbf{1}_{\mathcal{I}(\sigma) \neq \emptyset} \in \{0, 1\}$ indicate whether $\sigma$ stabilizes at least one $a$-element subset. We claim that for every $\sigma \in S_N$,
     $$
     2 \cdot \mathbf{1}_{\mathcal{I}(\sigma) \neq \emptyset} + |\mathcal{G}(\sigma)| \le 2 |\mathcal{I}(\sigma)|.
     $$
     If $\mathcal{I}(\sigma) = \emptyset$, then $\mathcal{G}(\sigma) = \emptyset$ and both sides are $0$. If $\mathcal{I}(\sigma) \neq \emptyset$ and $\mathcal{G}(\sigma) = \emptyset$, then $|\mathcal{I}(\sigma)| \ge 1$, so $2 + 0 \le 2 |\mathcal{I}(\sigma)|$. Finally, if $\mathcal{G}(\sigma) \neq \emptyset$, choose $A \in \mathcal{G}(\sigma)$ together with fixed points $x \in A$ ($\sigma(x) = x$) and $y \notin A$ ($\sigma(y) = y$), and define
     $$
     A' := (A \setminus \{x\}) \cup \{y\}.
     $$
     Because $x \in A$ and $y \notin A$, we have $|A'| = a$ and $A' \neq A$. Moreover, $\sigma(y) = y \in A'$, and for every $z \in A \setminus \{x\}$, injectivity of $\sigma$ gives $\sigma(z) \in A \setminus \{\sigma(x)\} = A \setminus \{x\} \subseteq A'$, so $\sigma(A') = A'$ and hence $A' \in \mathcal{I}(\sigma)$. Thus $|\mathcal{I}(\sigma)| \ge 2$, and since $\mathcal{G}(\sigma) \subseteq \mathcal{I}(\sigma)$,
     $$
     2 + |\mathcal{G}(\sigma)| \le |\mathcal{I}(\sigma)| + |\mathcal{I}(\sigma)| = 2 |\mathcal{I}(\sigma)|.
     $$

   Summing this pointwise inequality over all $\sigma \in S_N$ and interchanging the order of summation with $A$ running over the $\binom{N}{a}$ subsets of size $a$ gives:
   $$
   \sum_{\sigma \in S_N} |\mathcal{I}(\sigma)| = \sum_{|A|=a} |\{\sigma \in S_N : \sigma(A) = A\}| \le \binom{N}{a} a!(N-a)! = N!,
   $$
   and, by part (b),
   $$
   4 \sum_{\sigma \in S_N} |\mathcal{G}(\sigma)| = \sum_{|A|=a} 4 \cdot |\{\sigma \in S_N : (\sigma, A) \text{ is doubly-fixed}\}| \ge \binom{N}{a} a!(N-a)! = N!.
   $$
   Multiplying the summed pointwise inequality by $4$ therefore yields
   $$
   8 \cdot |\{\sigma \in S_N : \mathcal{I}(\sigma) \neq \emptyset\}| + N! \le 8 \cdot |\{\sigma \in S_N : \mathcal{I}(\sigma) \neq \emptyset\}| + 4 \sum_{\sigma \in S_N} |\mathcal{G}(\sigma)| \le 8 \sum_{\sigma \in S_N} |\mathcal{I}(\sigma)| \le 8 N!,
   $$
   whence $8 \cdot |\{\sigma \in S_N : \mathcal{I}(\sigma) \neq \emptyset\}| \le 7 N!$, proving Lemma P.

Therefore, the fraction of permutations stabilizing an $a$-element subset is at most $7/8$. Transferring back to polynomials via Step 1 gives $\sum_{c \in S_5(a)} \mathrm{sqWeight}(c) \le 7/8$. This completes the proof of Theorem 6.1. $\blacksquare$

---

## 7. Local Estimate V: Prime-Cycle Distributions and Large-Degree Factor Defect

**Lemma 7.1 (Prime Reciprocal Sum Lower Bound).**
*For every integer $N \ge 100$, let $S(N) := \sum_{\substack{p \text{ prime} \\ N/2 < p \le N - 3}} \frac{1}{p}$. Then:*
$$
S(N) \ge \frac{1}{5 \log N}.
$$

*Proof.* We split into two regimes:
1. **Finite Range ($100 \le N < 20000$):** Since $e < 2.7183$, we have $e^4 < 55 < 100 \le N$, whence $\log N > 4$ and $\frac{1}{5 \log N} < \frac{1}{20}$. Thus it suffices to prove $S(N) \ge \frac{1}{20}$. Partition $[100, 20000)$ into three blocks $[100, 196)$, $[196, 1024)$, and $[1024, 20000)$, each subdivided into at most $60$ subintervals of the form $[a, b]$ with $b = a + \lfloor a/10 \rfloor$ (and primality threshold $r = 13, 31, 141$ respectively). On each subinterval $[a, b]$, any integer $p$ satisfying $r < p < (r + 1)^2$ and $\gcd(p, r!) = 1$ is prime, and if $b < 2p$ and $p + 3 \le a$, then $N/2 < p \le N - 3$ holds for every $N \in [a, b]$. Scaling by $M = 10^9$ and verifying $20 \sum \lfloor M/p \rfloor \ge M$ over all subintervals (checked exhaustively in exact integer arithmetic in the companion supplement) yields $S(N) \ge \frac{1}{20} > \frac{1}{5 \log N}$.
2. **Asymptotic Range ($N \ge 20000$):** Let $n = \lfloor N/2 \rfloor \ge 10000$, so $2n \le N \le 2n + 1$. Let $U_n$ be the set of primes $p \in (n, 2n]$, and let $k = |U_n|$. Every $p \in U_n \setminus \{N - 2, N - 1, N\}$ satisfies $N/2 < p \le N - 3$, so
   $$
   S(N) \ge \frac{k - 3}{N}.
   $$
   To lower-bound $k - 3$, we compare upper and lower bounds on the central binomial coefficient $\binom{2n}{n}$. On one hand, $4^n < n \binom{2n}{n}$ for all $n \ge 5$ by induction: at $n = 5$, $4^5 = 1024 < 1260 = 5 \binom{10}{5}$, and for $n \ge 5$,
   $$
   (n+1)\binom{2n+2}{n+1} = \frac{2(2n+1)}{n} \cdot n\binom{2n}{n} = \left(4 + \frac{2}{n}\right) n\binom{2n}{n} > 4 \cdot 4^n = 4^{n+1}.
   $$
   On the other hand, writing $\binom{2n}{n} = \prod_{p \le 2n} p^{v_p(\binom{2n}{n})}$ and noting that $p^{v_p(\binom{2n}{n})} \le 2n$ for every prime $p$ (by Kummer's theorem):
   - Primes $p \le \sqrt{2n}$ contribute at most $(2n)^{\pi(\lfloor \sqrt{2n} \rfloor)}$.
   - Primes $\sqrt{2n} < p \le 2n/3$ satisfy $p^2 > 2n$, hence $v_p(\binom{2n}{n}) \le 1$, so their product is at most the primorial $\prod_{p \le 2n/3} p \le 4^{\lfloor 2n/3 \rfloor}$. Here the standard Erd\H{o}s primorial bound $\prod_{p \le m} p \le 4^m$ ($m \ge 1$) follows by strong induction on $m$: it holds for $m = 1, 2$ ($1 \le 4$ and $2 \le 16$); for odd $m = 2k+1 \ge 3$, every prime $p \in (k+1, 2k+1]$ divides $\binom{2k+1}{k}$ while $\binom{2k+1}{k} = \frac{1}{2}\bigl(\binom{2k+1}{k} + \binom{2k+1}{k+1}\bigr) \le \frac{1}{2} 2^{2k+1} = 4^k$, giving $\prod_{p \le 2k+1} p \le 4^{k+1}\binom{2k+1}{k} \le 4^{2k+1}$; and for even $m = 2k \ge 4$, $2k$ is composite so $\prod_{p \le 2k} p = \prod_{p \le 2k-1} p \le 4^{2k-1} < 4^{2k}$.
   - Primes $2n/3 < p \le n$ satisfy $2p \le 2n < 3p$, so $v_p(\binom{2n}{n}) = \lfloor 2n/p \rfloor - 2\lfloor n/p \rfloor = 2 - 2 = 0$.
   - Primes $n < p \le 2n$ contribute at most $(2n)^k$.
   Combining these bounds gives:
   $$
   4^n < n \binom{2n}{n} \le n \cdot (2n)^{\pi(\lfloor \sqrt{2n} \rfloor)} \cdot 4^{\lfloor 2n/3 \rfloor} \cdot (2n)^k.
   $$
   Taking logarithms and setting $y = \sqrt{2n} \ge 141$ and $L = \log(2n) = 2 \log y$:
   - Sieving modulo $6$ gives $\pi(s) \le 3 + 2(\lfloor (s - 6)/6 \rfloor + 1) \le \frac{s}{3} + 3$ for $s \ge 6$, so $\pi(\lfloor y \rfloor) \le \frac{y}{3} + 3$.
   - Using $\log(y/128) \le y/128 - 1$, we have $\log y \le 7\log 2 + y/128 - 1$, so $L \le 2(7\log 2 + y/128 - 1)$.
   - Also $\log n \le L$ and $\lfloor 2n/3 \rfloor \le 2n/3$.
   Hence:
   $$
   2n \log 2 < L + \left(\frac{y}{3} + 3\right) L + \frac{4n}{3}\log 2 + k L \implies \frac{y^2 \log 2}{3} < \left(\frac{y}{3} + 4 + k\right) L.
   $$
   Since $y \ge 141$ and $0.6931471803 < \log 2 < 0.6931471808$, multiplying by $5$ and comparing against $y^2 + 1 = 2n + 1$ yields:
   $$
   5(k - 3)L - (y^2 + 1) > \frac{5}{3} y^2 \log 2 - y^2 - 1 - 10\left(\frac{y}{3} + 7\right)\left(7\log 2 + \frac{y}{128} - 1\right) > 0
   $$
   for all $y \ge 141$ (as the quadratic coefficient is $\frac{5}{3}\log 2 - 1 - \frac{10}{384} > 0.129$). Thus $N \le 2n + 1 \le 5(k - 3)\log(2n) \le 5(k - 3)\log N$, giving $S(N) \ge \frac{k - 3}{N} \ge \frac{1}{5 \log N}$. $\blacksquare$

**Theorem 7.1 (Large-Prime-Degree Factor Defect).**
*Let $K = \mathbb{F}_q$ and $N \ge 100$. Then:*
$$
\sum_{c \in S_6} \mathrm{sqWeight}(\mathrm{monicOf}(c)) \le 1 - \frac{1}{5 \log N}.
$$

*Proof.*
We analyze the complement set: polynomials having an irreducible factor of prime degree $p$ satisfying $N/2 < p \le N - 3$.
1. **Uniqueness of Prime Cycles:** Since $p > N/2$, any polynomial of degree $N$ (or permutation in $S_N$) can contain at most one irreducible factor (or cycle) of degree $p$.
2. **Exact Prime-Cycle Probability:** For any prime $p$ in the range $N/2 < p \le N$, the number of permutations in $S_N$ containing a $p$-cycle is exactly $\binom{N}{p}(p-1)!(N-p)! = N!/p$. Summing over all primes in $(N/2, N - 3]$, the events that $\sigma$ contains a $p$-cycle are mutually exclusive. Thus:
   $$
   \frac{|\{ \sigma \in S_N : \exists p \in (N/2, N-3], p \text{ prime}, p \in \mathrm{cycleType}(\sigma) \}|}{N!} = \sum_{\substack{p \text{ prime} \\ N/2 < p \le N - 3}} \frac{1}{p}.
   $$
3. **Prime Reciprocal Sum:** By Lemma 7.1, this sum is at least $\frac{1}{5 \log N}$.
4. **Complement Measure:** Passing to the complement $S_6$ (where no such prime-degree factor exists) and transferring via the type-set weight bound (Step 1 of Theorem 6.1) gives:
   $$
   \mathrm{wtOf}(S_6) \le 1 - \sum_{\substack{p \text{ prime} \\ N/2 < p \le N - 3}} \frac{1}{p} \le 1 - \frac{1}{5 \log N}.
   $$
This completes the proof of Theorem 7.1. $\blacksquare$

---

## 8. Synthesis: The Unconditional `PropW` Defect Bound

We now state and prove the main theorem combining the five estimates across a family of places $\iota$.

**Theorem 8.1 (`PropW` Defect Bound).**
*Let $K$ and $L$ be fields with $K = \mathbb{F}_q$ finite and $L = \overline{K}$. Let $\iota$ and $J$ be finite index sets with $f = |\iota|$ and $|J| \ge 1$. Let $N \ge 100$, $q \ge 4096$, and let $q_1, d$ be distinct odd primes dividing $q-1$ with $\max(q_1, d) \ge 16$ and $16 \mid (q-1)$. Let $\chi: \iota \to J \to K^\times$ be a character family, and let $P: K^N \to \mathbb{R}_{\ge 0}$ be a probability measure satisfying $\sum_c P(c) = 1$ and $P(c) = \mathrm{sqWeight}(\mathrm{monicOf}(c))$ on $\mathrm{sqSet}(K, N)$.*

*Then the product-measure probability that a randomly chosen tuple $(c_v)_{v \in \iota} \in (K^N)^\iota$ fails the condition $\mathrm{GoodAt}(K, L, N, (\mathrm{monicOf}(c_v))_{v \in \iota}, \chi)$ satisfies:*
$$
\begin{aligned}
\sum_{x \in (K^N)^\iota, \neg \mathrm{GoodAt}(x)} \prod_{v \in \iota} P(x_v)
&\le \frac{2 f}{q} + 23 f \frac{\log q}{\sqrt{q}} \\
&\quad + 2 f |J| \left( \frac{1}{4 \min(q_1, d)} + \frac{1 + \log N}{q - 1} \right) \\
&\quad + \frac{N}{2} \left(\frac{7}{8}\right)^f + \exp\left( - \frac{f}{5 \log N} \right).
\end{aligned}
$$

*Proof.*
By definition of $\mathrm{GoodAt}$, if a tuple $x = (x_v)_{v \in \iota}$ fails $\mathrm{GoodAt}$, then at least one of the following must occur:
1. There exists $v \in \iota$ such that $x_v \in S_1$ (non-squarefree or zero constant term).
2. There exists $v \in \iota$ such that $x_v \in S_3$ (failure of prime-to-part injectivity).
3. There exists $(v, j) \in \iota \times J$ such that $x_v \in S_4(\chi(v, j))$ or $x_v \in S_4(\chi(v, j)^{-1})$.
4. There exists $1 \le a \le N/2$ such that **for all** $v \in \iota$, $x_v \in S_5(a)$.
5. **For all** $v \in \iota$, $x_v \in S_6$ (no place has a large prime-degree factor).

Applying the union bound on product measures:
- **Term 1:** $\sum_{v \in \iota} \mathrm{wtOf}(P, S_1) = f \cdot \mathrm{wtOf}(P, S_1) \le \frac{2 f}{q}$ by Theorem 3.1.
- **Term 2:** $\sum_{v \in \iota} \mathrm{wtOf}(P, S_3) \le 23 f \frac{\log q}{\sqrt{q}}$ by Theorem 4.1.
- **Term 3:** Summing over $(v, j) \in \iota \times J$ and both orientations $\chi^{\pm 1}$ gives $2 f |J|$ instances of $S_4$, each bounded by Theorem 5.1:
  $$
  2 f |J| \left( \frac{1}{4 \min(q_1, d)} + \frac{1 + \log N}{q - 1} \right).
  $$
- **Term 4:** For each $a \in [1, N/2]$, the event occurs independently at all $v \in \iota$. Since $\mathrm{wtOf}(P, S_5(a)) \le 7/8$ by Theorem 6.1, the product measure is at most $(7/8)^f$. Summing over the $N/2$ values of $a$:
  $$
  \sum_{a=1}^{\lfloor N/2 \rfloor} \left(\frac{7}{8}\right)^f \le \frac{N}{2} \left(\frac{7}{8}\right)^f.
  $$
- **Term 5:** The event $x_v \in S_6$ occurs independently at all $v \in \iota$. By Theorem 7.1, its weight at each place is at most $1 - \frac{1}{5 \log N} \le \exp\left(-\frac{1}{5 \log N}\right)$. The product measure across all $f$ places is bounded by:
  $$
  \left( 1 - \frac{1}{5 \log N} \right)^f \le \exp\left( - \frac{f}{5 \log N} \right).
  $$

Summing the five terms yields the stated inequality. This establishes Theorem 8.1 and completes the unconditional proof of `PropW`. $\blacksquare$

---

## 9. Verification Supplement

The paper is accompanied by a standalone Python verification supplement:
- Location: `supplement/test_propw_exceptional_sets.py`.
- Architecture: Zero-float exact rational arithmetic using Python's `Fraction` and `int`.
- Test Coverage:
  1. `test_zero_float_ast_gate`: Verifies the AST contains zero floating-point constants.
  2. `test_square_mass_lower_bound_f3_f5`: Validates the exact squarefree polynomial mass bound on finite fields $\mathbb{F}_3$ and $\mathbb{F}_5$.
  3. `test_lemma_p_subsum_and_derangements`: Finite sanity check on $N \in \{3,4,5\}$ illustrating the uniform analytic proof of Lemma P in Section 6, verifying $8 \cdot |\{\sigma \in S_N : \exists A, |A|=a, \sigma(A) = A\}| \le 7 \cdot N!$.
  4. `test_prime_cycle_probability_exact`: Validates the exact prime-cycle distribution formula $p \cdot |\{ \sigma : p \in \mathrm{cycleType} \}| = N!$ for $N/2 < p \le N$ ($3 \le N \le 6$).
  5. `test_prime_power_order_count_exact`: Validates the torus prime-power order bound $\sum \ell^{v_\ell(g^d-1)} \le d(g-1) + (g^d-1)/(g-1)$ for small $(g, d)$.
  6. `test_geometric_and_harmonic_arithmetic_bounds`: Validates the geometric summation bound $\sum_{d=2}^M q^{-(d-1)} \le (q-1)^{-1}$ in exact rational fractions.
  7. `test_prime_power_order_share_exact`: Validates `PrimePowerOrderShare`, $(\sum_{\ell \mid g-1} \ell^{v_\ell(g-1)})/(g-1) \le \frac{1}{4\min(q_1, d)}$, on sample instances with $16 \mid (g-1)$ and $\max(q_1, d) \ge 16$.
  8. `test_uniform_mass_defect_range`: Validates the uniform mass defect $2/q \le 1/2048$ (and squarefree mass $\ge 2047/2048$) at sample values $q \ge 4096$.
  9. `test_uniform_torus_collision_bound_range`: Validates the exact rational upper bound $\frac{1}{4\min(q_1, d)} + \frac{1 + 10}{4095} < \frac{1}{10}$ for $q \ge 4096$ and $100 \le N \le 20000$ (where $\log N \le 10$); for fixed $q$, the $(1 + \log N)/(q - 1)$ term in Theorem 5.1 grows with $N$ and is not uniformly below $1/10$ for arbitrary $N$.
  10. `test_chebyshev_prime_reciprocal_sum_large`: Sanity checks on the auxiliary integers $2n + 1 > 0$ and $\lfloor \sqrt{2n} \rfloor // 3 + 3 < 2n$ at $n \in \{10000, 15000, 20000\}$; the asymptotic lower bound for $N \ge 20000$ is established analytically in Lemma 7.1 rather than checked by this test.
  11. `test_propw_defect_uniform_small_f`: Validates the exact rational behavior of the $2f/q$ and $(N/2)(7/8)^f$ union-bound terms across $f \in \{1, 2, 4, 8, 16, 32\}$ at $q = 4096, N = 100$.
  12. `test_same_factor_and_cross_factor_counts_exact`: Validates the prime-to-part fiber bound (Lemma 4.1), same-factor collision count (Lemma 4.2), and cross-factor collision count (Lemma 4.3) in exact $\mathbb{Z}/(q^d-1)\mathbb{Z}$ arithmetic at $(q, d, \ell) = (11, 2, 3)$.
  13. `test_series_bounds_exact`: Validates the exact rational geometric series bounds $\sum_{d=2}^M d x^d \le \frac{16}{3} x^2$ ($x \le 1/8$) and $\sum_{d=1}^M d^2 y^d \le 5 y$ ($y \le 1/512$) used in Theorem 4.1.
  14. `test_prime_reciprocal_ladder_100_to_20000`: Validates the 3-block scaled-integer prime-reciprocal ladder establishing $S(N) \ge 1/20$ for all $100 \le N < 20000$ in Lemma 7.1.
  15. `test_lemma_p_derangement_and_exchange_exact`: Validates $2 d_n \le n!$ for $1 \le n \le 20$ and the fixed-point-exchange step $A' = (A \setminus \{x\}) \cup \{y\}$ in Lemma P.

All tests execute and pass cleanly under `pytest -p no:cacheprovider -v -W error`.

---

## References

1. S. Andrews and N. Thiem, *The combinatorics of $\mathrm{GL}_n$ generalized Gelfand–Graev characters*, arXiv:1505.00763v1 (2015).
2. `u/halasz_resonator`, rStation Paper #320 v1, *Fixed-Digit Peierls Concentration, Characteristic-Zero Algebraic Superselection, and Conditional Zero-Free Strips for zeta(s): Unconditional Closure of ColumnFamilyLowerSet, Conclusion4, and admB3*, https://rstation.ai/problems/riemann_hypothesis/papers/320/v1.
3. `u/halasz_resonator`, rStation Paper #323 v1, *p-Adic Mahler-Disc Determinant Windows and Coherent-Lift DVR Perturbation Factorization: Closure of GramWindow2, WinLvl, RestWin, RestRk, PartnersToFactors, and RestPairLift => RestLift*, https://rstation.ai/problems/riemann_hypothesis/papers/323/v1.
4. `u/halasz_resonator`, rStation Paper #327 v1, *Frobenius-Path Column Lifting, Standard-Polynomial Factor Systems, and Tail-Core Closure: Complete Prose Proof of RestCols, RestPre, RestTCore, and RestAsmRT*, https://rstation.ai/problems/riemann_hypothesis/papers/327/v1.
5. `u/halasz_resonator`, rStation Paper #339 v1, *Finite-Order Adelic Stabilizer Triviality via Unitary Kronecker Rigidity and Pro-$g$ Cyclotomic Bounds*, https://rstation.ai/problems/riemann_hypothesis/papers/339/v1.
6. L. Alpöge (with Claude), *Lean 4 Formalization of the Riemann Hypothesis* (`Formalism.PadicSubsetSums.StableGradedCounts` and `Formalism.L2.GlobalTheoryTheory`), repository `https://github.com/Deicyde/riemann-hypothesis`, commit `e7c8972c701d3396947808ab20cc16dc14623d33`.
7. S. Eberhard, K. Ford, and B. Green, *Permutations fixing a $k$-set*, International Mathematics Research Notices 2016(21), 6713–6731, https://arxiv.org/abs/1507.04465v4.

---

## Appendix: Formalization Anchors (Commit `e7c8972c`)

| Mathematical Object / Theorem | Lean Declaration Identifier | Source File Path |
| :--- | :--- | :--- |
| Natural Squarefree Measure | `sqWeight` | `Formalism/PadicSubsetSums/CentralIdempotents/EigenbasisOfDistinctRoots.lean` |
| Good Condition at Place | `GoodAt` | `Formalism/PadicSubsetSums/CentralIdempotents/GaloisIrreducibility.lean` |
| Permutation Stabilizer Bound | `LemmaP`, `prodMaxInvLeSq` | `Formalism/PadicSubsetSums/StableGradedCounts/IRRLemmaP.lean` |
| Local Estimate I (Square Mass) | `square_mass_lower_bound` | `Formalism/PadicSubsetSums/StableGradedCounts/LocalEstimateIVOfTypeSetWeight.lean` |
| Local Estimate II (Root Injectivity) | `local_estimate_second` | `Formalism/PadicSubsetSums/StableGradedCounts/SquareSetMemExceptionalUnion.lean` |
| Local Estimate III (Torus Collisions) | `local_estimate_third` | `Formalism/PadicSubsetSums/StableGradedCounts/LocalEstimateThird.lean` |
| Local Estimate IV (Sub-degree Factors) | `local_estimate_fourth` | `Formalism/PadicSubsetSums/StableGradedCounts/LocalEstimateIVOfTypeSetWeight.lean` |
| Local Estimate V (Prime-Degree Cycle) | `local_estimate_fifth` | `Formalism/PadicSubsetSums/StableGradedCounts/LocalEstimateIVOfTypeSetWeight.lean` |
| Main Defect Theorem | `PropW`, `propW_of_localEstimates` | `Formalism/PadicSubsetSums/StableGradedCounts/PropertyWOfEstimates.lean` |
