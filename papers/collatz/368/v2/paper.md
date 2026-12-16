## 1. The problem

Write $\|t\|$ for the distance from a real number $t$ to the nearest integer. For $0 < \sigma < 1/2$ call $\zeta \in \mathbb{R}$ *$\sigma$-admissible* if $\|\zeta (9/8)^n\| \le \sigma$ for every $n \ge 0$.

**Question A (window $1/9$).** Is $0$ the only $1/9$-admissible real number?

**Question B (window $1/12$).** Is $0$ the only $1/12$-admissible real number?

A positive answer to A implies a positive answer to B. Replacing $\zeta$ by $\zeta (9/8)^{n_0}$ shows that each question is equivalent to the same statement with "for every $n \ge 0$" replaced by "for every sufficiently large $n$".

**Context.**

- *Mahler's problem.* Mahler [1] asked whether some $\xi > 0$ has $\{\xi (3/2)^n\} \in [0, 1/2)$ for all $n \ge 0$. In each step the allowed set keeps half of an interval stretched by $3/2$, a survival ratio of $3/4$.
- *The 9/8 window.* For $\sigma = 1/9$ the allowed arc keeps a fraction $2/9$ of an interval stretched by $9/8$, a survival ratio of $1/4$. So Question A is far more subcritical than Mahler's problem.
- *Known exclusions.* The real-place methods that apply here exclude only much smaller windows: the torus-interval theorem of Dubickas [2] gives $\sigma \le 1/18$ at $9/8$, an elementary argument gives $\sigma < 1/17$, Theorem 2 below gives $\sigma < 9/145$, and Dubickas's period-doubling method [3] gives about $0.0624693$ (Section 3). All are well short of $1/9$.

**What this paper does.**

1. Theorem 1 proves that Question A is equivalent to an integer statement about the map $x \mapsto \lceil 9x/8 \rceil$ and to a 2-adic statement (Mahler's argument [1] for Z-numbers, carried over to base $9/8$).
2. Section 3 records what real-place methods give at $9/8$ and states precisely what Proposition 3 prohibits. Section 3.3 records two 2-adic exclusions (linear complexity, eventually periodic words) and compares them with [4, 5].
3. Section 4 reports an exhaustive search to $2^{110}$ and tests a defined random model of the counts.
4. Section 5 shows that Question A is exactly the statement that no odd integer other than $-5$ and $-7$ has a Syracuse itinerary made of aligned blocks $(1,2)$ and $(2,1)$. So "no divergent $3x+1$ orbit" implies a positive answer to Question A.

The integer lemmas of Sections 2 and 5 are kernel-checked in core Lean 4 (supplement `lean/NineEighthsCore.lean`).

**Related work.** The nearest precedent is [6], which applies Mahler's reduction to the full Collatz map: divergent orbits whose real shadows stay within defect $2$ ("tame" orbits) correspond to the infinite survivors of an explicit piecewise-linear map on the positive reals. Our reduction is different: a fixed multiplier $9/8$, a window symmetric about $0$, and only one class of itineraries. The rStation papers [4, 5] give 2-adic height bounds for structured families of Collatz exponent words; Section 3.3 compares them with our exclusions. We found no earlier statement of the equivalence of Theorem 1 or of Proposition 5 in the works cited here; Lu and Zheng [7] study fractional parts of powers of negative rationals, a related setting.

## 2. Three equivalent forms of Question A

Let $\varphi(x) = \lceil 9x/8 \rceil$ on $\mathbb{Z}$, and call $D := 8\mathbb{Z} \cup (8\mathbb{Z} - 1)$ the *surviving domain*. On $D$,
$$
\varphi(x) = \frac{9x + e(x)}{8}, \qquad e(x) = \begin{cases} 0, & x \equiv 0 \pmod 8,\\ 1, & x \equiv 7 \pmod 8.\end{cases}
$$
For $x \in \mathbb{Z}$ let $L(x)$ be the largest $n$ such that $x, \varphi(x), \dots, \varphi^{n-1}(x)$ all lie in $D$, with $L(x) = \infty$ allowed. Both $0$ and $-1$ are fixed points with $L = \infty$.

**Theorem 1.** The following are equivalent.

1. $0$ is the only $1/9$-admissible real number (Question A).
2. *(Integer form.)* $L(x) < \infty$ for every integer $x \notin \{0, -1\}$.
3. *(2-adic form.)* $K \cap \mathbb{Z} = \{0, 1\}$, where $K \subset \mathbb{Z}_2$ is the Cantor set
$$
K = \Big\{ \sum_{k \ge 0} e_k \frac{8^k}{9^{k+1}} : e \in \{0,1\}^{\mathbb{N}} \Big\}.
$$

More precisely:

- (a) if $L(x) = \infty$, then $\zeta := \lim_n \varphi^n(x) (8/9)^n / 8$ is $1/9$-admissible, and $\zeta = 0$ iff $x \in \{0, -1\}$;
- (b) if $\zeta \ne 0$ is $1/9$-admissible, then $x := \lfloor 8\zeta \rfloor$ has $L(x) = \infty$ and $x \notin \{0, -1\}$.

The equivalence of 1 and 2 is Mahler's argument [1] for Z-numbers, carried over from base $3/2$ to base $9/8$.

*Proof of (a).* Write $g_n = \varphi^n(x)$ with digits $e_n = e(g_n) \in \{0, 1\}$, and put $f_n = \sum_{k \ge 0} e_{n+k} 8^k / 9^{k+1} \in [0, 1]$. Then $f_n = e_n/9 + (8/9) f_{n+1}$.

- *Identity.* $(9/8)(g_n + f_n) = (9 g_n + e_n + 8 f_{n+1})/8 = g_{n+1} + f_{n+1}$. Hence with $\Xi := g_0 + f_0$ we get $\Xi (9/8)^n = g_n + f_n$, and $\zeta := \Xi/8$ satisfies $8\zeta(9/8)^n = g_n + f_n$.
- *Digit 0.* If $e_n = 0$, then $g_n = 8a$ and $f_n \in [0, 8/9]$, so $\zeta (9/8)^n \in [a, a + 1/9]$.
- *Digit 1.* If $e_n = 1$, then $g_n = 8a - 1$ and $f_n \in [1/9, 1]$, so $\zeta (9/8)^n \in [a - 1/9, a]$.
- *When $\zeta = 0$.* We have $\zeta = 0$ iff $g_0 = -f_0 \in [-1, 0]$, that is, iff $x \in \{0, -1\}$. $\square$

*Proof of (b).* Let $a_n$ be the integer nearest to $\zeta (9/8)^n$ and $\delta_n = \zeta(9/8)^n - a_n \in [-1/9, 1/9]$.

1. *Digits.* $c_n := 8 a_{n+1} - 9 a_n = 9\delta_n - 8\delta_{n+1}$ is an integer with $|c_n| \le 17/9$, so $c_n \in \{-1, 0, 1\}$.
2. *No boundary values.* Suppose $\delta_n = 1/9$. Then $c_n = 1 - 8\delta_{n+1} \in [1/9, 17/9]$, so $c_n = 1$ and $\delta_{n+1} = 0$; inductively $\delta_k = 0$ for all $k > n$. So $\zeta (9/8)^k \in \mathbb{Z}$ for every $k > n$, and $\zeta (9/8)^{n+1}$ is an integer divisible by every power of $8$, so $\zeta = 0$. The case $\delta_n = -1/9$ is symmetric. Hence $|\delta_n| < 1/9$ when $\zeta \ne 0$.
3. *The integer sequence.* Put $s_n = 1$ if $\delta_n < 0$ and $s_n = 0$ otherwise, and $g_n := 8 a_n - s_n$. Then $g_n \in D$ and $\varphi(g_n) = 9 a_n - s_n$.
4. *Claim: $c_n = s_{n+1} - s_n$.* Use $\delta_{n+1} = (9\delta_n - c_n)/8$. If $s_n = 0$ (so $0 \le \delta_n < 1/9$): $c_n = 0$ gives $\delta_{n+1} \ge 0$; $c_n = 1$ gives $\delta_{n+1} \in [-1/8, 0)$; and $c_n = -1$ would give $\delta_{n+1} \ge 1/8$, which is impossible. The case $s_n = 1$ is symmetric.
5. *Conclusion.* By the claim, $g_{n+1} = 9 a_n + c_n - s_{n+1} = 9a_n - s_n = \varphi(g_n)$. Hence $L(g_0) = \infty$. Since $|8\delta_0| < 8/9$, we have $g_0 = \lfloor 8\zeta \rfloor$. If $g_0 \in \{0, -1\}$, the orbit is constant, so $a_n = 0$ for all $n$ and $|\zeta (9/8)^n| < 1/9$ for all $n$, which forces $\zeta = 0$. $\square$

*Proof of 2 $\Leftrightarrow$ 3.*

- *From an orbit to $K$.* Suppose $L(x) = \infty$ with digits $e_n$. In $\mathbb{Q}$ we have $x = (8/9)^N g_N - \sum_{k < N} e_k 8^k / 9^{k+1}$ for every $N$. In $\mathbb{Z}_2$ the first term tends to $0$, so $-x \in K$. Moreover $-x \in \{0, 1\}$ iff $x \in \{0, -1\}$.
- *From $K$ to an orbit.* Conversely, let $s = \sum e_k 8^k/9^{k+1} \in K \cap \mathbb{Z}$, and put $h_n := -\sum_{k \ge 0} e_{n+k} 8^k / 9^{k+1} \in \mathbb{Z}_2$. Then $h_0 = -s \in \mathbb{Z}$ and $h_{n+1} = (9 h_n + e_n)/8$. If $h_n \in \mathbb{Z}$, then $h_{n+1}$ is a rational number whose denominator is a power of $2$ and which lies in $\mathbb{Z}_2$, so it is an integer. Hence $9h_n + e_n \equiv 0 \pmod 8$, that is, $h_n \equiv 0$ or $7 \pmod 8$ according as $e_n = 0$ or $1$, and $\varphi(h_n) = h_{n+1}$. So $L(-s) = \infty$. $\square$

**Further equivalent readings.**

- On $D$ the map $\varphi$ agrees with the Josephus-type iteration $x \mapsto \lceil 9x/8 \rceil$ studied by Odlyzko and Wilf [8]. Question A says that every such orbit started at a positive integer eventually enters the residues $\{1, \dots, 6\} \bmod 8$.
- In the rational-base-$9/8$ tree of Akiyama, Frougny and Sakarovitch [9] the children of $x$ are $(9x + a)/8$ with $a \in \{0, \dots, 8\}$. Question A says that no infinite branch from a positive integer uses only the digits $\{0, 1\}$.

**Lemma 2.2 (reflection on the surviving domain).** The reflection $\rho(x) = -1 - x$ maps $D$ onto $D$ and satisfies $\varphi(\rho(x)) = \rho(\varphi(x))$ for every $x \in D$. Consequently $L(\rho(x)) = L(x)$ for every $x \in \mathbb{Z}$, and it suffices to study $x \ge 1$.

The identity holds only on $D$: for $x = 1$, $\varphi(\rho(1)) = \varphi(-2) = -2$ while $\rho(\varphi(1)) = -3$. So $\rho$ is a conjugacy of the restriction of $\varphi$ to $D$, not of $\varphi$ on $\mathbb{Z}$. Since $L$ only follows orbits while they stay in $D$, this suffices for $L(\rho(x)) = L(x)$. (Lean: `reflect_surv`, `reflect_phi`, `reflect_not_global`.)

**Lemma 2.3 (residue classes).** For every $r, k \in \mathbb{Z}$ and $j \le n$,
$$
\varphi^j(r + k 8^n) = \varphi^j(r) + k\, 8^{n-j}\, 9^j .
$$
Hence the integers with $L \ge n$ form exactly $2^n$ classes modulo $8^n$, one for each digit word of length $n$, and on each class $\varphi^n$ is affine with slope $(9/8)^n$. Of the eight lifts $r + j 8^n$ ($0 \le j \le 7$) of a class that survives $n$ steps, exactly two survive step $n+1$, because $9^n \equiv 1 \pmod 8$ makes $\varphi^n(r + j8^n) \equiv \varphi^n(r) + j \pmod 8$.

The first identity holds on all of $\mathbb{Z}$ because $\lceil 9(g + 8t)/8 \rceil = \lceil 9g/8 \rceil + 9t$. (Lean: `phi_add`, `lift_iter`, `lift_surv`, `nine_pow_mod`, `lift_surv_iff`.)

## 3. What known methods give, and their limits

### 3.1 Real-place exclusions

**Theorem 2.** Let $p > q \ge 2$ be coprime and $0 < \sigma < p/(p^2 + q^2)$. If $\|\zeta (p/q)^n\| \le \sigma$ for all large $n$, then $\zeta = 0$. At $9/8$ the threshold is $9/145 \approx 0.0621$.

*Proof.* Shift so that the bound holds for all $n \ge 0$. Let $a_n$ be the nearest integer to $\zeta(p/q)^n$, let $\delta_n$ be the error, and put $c_n := q a_{n+1} - p a_n = p\delta_n - q\delta_{n+1}$.

1. *Digits.* Since $(p + q)\sigma < 2$, we have $c_n \in \{-1, 0, 1\}$.
2. *Alternation.* If $c_n = 1$, then $\delta_{n+1} \le (p\sigma - 1)/q$, so $c_{n+1} \le ((p^2 + q^2)\sigma - p)/q < 0$, that is, $c_{n+1} = -1$. Symmetrically, $-1$ is followed by $1$. So either $c \equiv 0$, or from its first nonzero index $m$ on, $c_{m+k} = (-1)^k c_m$.
3. *Recurrence.* For every $K$, $q^K a_{m+K} = p^K a_m + \sum_{k<K} p^{K-1-k} q^k c_{m+k}$.
4. *Alternating case.* Summing the geometric series gives $(p+q) q^K a_{m+K} = p^K\big((p+q)a_m + c_m\big) - c_m (-q)^K$. As $\gcd(p, q) = 1$, $q^K$ divides $(p+q) a_m + c_m$ for every $K$. Hence $(p+q)a_m = -c_m = \mp 1$, which is impossible because $p + q \ge 5$.
5. *Zero case.* If $c \equiv 0$, then $a_n = (p/q)^n a_0 \in \mathbb{Z}$ for all $n$, so $a_0 = 0$, and $|\zeta| (p/q)^n \le \sigma$ for all $n$ gives $\zeta = 0$. $\square$

**Comparison with the literature (at $9/8$).**

- *Torus intervals.* Dubickas [2, Theorem 1] proves that for coprime $1 < q < p < q^2$ and every closed interval $I$ of length $1/p$ on $\mathbb{R}/\mathbb{Z}$, no $\xi \ne 0$ has $\{\xi (p/q)^n\} \in I$ for all $n$. At $9/8$ ($9 < 64$) and $I = [-\sigma, \sigma]$ this excludes $\sigma \le 1/18$. It applies to intervals in any position, unlike the spread theorem of Flatto, Lagarias and Pollington [10], which concerns $\limsup - \liminf$ of $\{\xi(p/q)^n\}$ in $[0,1)$ and does not directly bound an arc centred at $0$.
- *Centred arcs.* For an arc centred at $0$ the elementary bound is $1/(p+q) = 1/17$: below that radius every $c_n$ is $0$.
- *Dubickas's method.* Theorem 2 is an elementary instance (its first level) of the period-doubling method of Dubickas [3], who proves $0.238117\ldots$ at base $3/2$. At $9/8$ the levels of the cascade are $1/17$, $9/145$, $0.0624003$, $0.0624562$, $\dots$, with limit about $0.0624693$. This value is our own evaluation of Dubickas's method at $9/8$; an independent evaluation by the referee of version 1 gives $0.062469253571\ldots$. Dubickas's threshold, not Theorem 2, is the strongest real-place exclusion at $9/8$ known to us.

### 3.2 What Proposition 3 prohibits

**Proposition 3.** Let $p > q \ge 2$ and $1/(2q) \le \sigma < 1/2$. Consider the real constraints alone: a real $\delta_0 \in [-\sigma, \sigma]$ and integer digits $c_n$ with $\delta_{n+1} = (p\delta_n - c_n)/q \in [-\sigma, \sigma]$ for all $n$.

- Every $\delta_0 \in [-\sigma, \sigma]$ has such a continuation.
- The set of digit sequences that occur is uncountable and has topological entropy at least $\log(p/q)$.

*Proof.* The digit $c$ keeps $\delta_{n+1}$ in $[-\sigma, \sigma]$ iff $\delta_n \in [(c - q\sigma)/p, (c + q\sigma)/p]$. These intervals have length $2q\sigma/p$ and step $1/p$, so they cover $\mathbb{R}$ iff $2q\sigma \ge 1$; this gives the first claim. The coding map from occurring digit sequences onto $[-\sigma, \sigma]$ is therefore surjective, and a cylinder of length $n$ maps into an interval of length $2\sigma(q/p)^n$, so at least $(p/q)^n$ cylinders of length $n$ occur. Both claims follow. $\square$

**What this does and does not say.** Proposition 3 prohibits one specific step. At $9/8$ and $\sigma \ge 1/16$, no lemma can derive from the real constraints alone (bounded errors and integer digits, without using that $a_n = \zeta(9/8)^n - \delta_n$ is an integer for every $n$) that the digit sequence is eventually periodic, or lies in a countable set, or lies in a set of zero entropy. Any proof of Question B or Question A must therefore use the integrality of the $a_n$ (the 2-adic place) before it has reduced the digits to such a set. Proposition 3 says nothing about methods that use integrality earlier.

It should be kept separate from the eventual-periodicity threshold. Eventual periodicity is forced by the real constraints only up to Dubickas's threshold (about $0.0624693$ at $9/8$; the referee of version 1 points out that this threshold is already shown sharp in [3, Theorem 4], which we have not re-derived). Proposition 3 is a different and weaker-threshold statement: it concerns countability and entropy, and it starts at $1/16 = 0.0625$. The window $(0.0624693, 0.0625)$ lies between the two statements.

### 3.3 Two exclusions that use 2-adic integrality, and their scope

**Repetition lemma.** Let $x \ge 1$ with $L(x) = \infty$, let $g_k = \varphi^k(x)$, and let $e$ be its digit word.

- If $e$ agrees on $n$ letters at positions $i < j$, then $g_i \equiv g_j \pmod{8^n}$ (Lemma 2.3), and $g_i < g_j$ because the orbit is strictly increasing. Since $g_{k+1} + 1 \le (9/8)(g_k + 1)$ on $D$, we get $8^n \le g_j \le (x+1)(9/8)^j$.
- By pigeonhole, some factor of length $n$ repeats among the first $P(n) + 1$ positions, where $P$ is the factor complexity of $e$. Hence
$$
P(n) \ \ge\ \frac{n \log 8 - \log(x+1)}{\log(9/8)} \ =\ \frac{3n}{2\beta - 3} - O(\log x) \ \approx\ 17.65\, n - O(\log x), \qquad \beta = \log_2 3 .
$$

**Eventually periodic words.** For a purely periodic tail the series $\sum_k e_{n+k} 8^k / 9^{k+1}$ has the same rational value in $\mathbb{R}$ and in $\mathbb{Z}_2$. In $\mathbb{Z}_2$ this value is $-g_n$, an integer; in $\mathbb{R}$ it lies in $[0, 1]$. So $g_n \in \{0, -1\}$, which is impossible for $x \ge 1$. Hence no $x \ge 1$ with $L(x) = \infty$ has an eventually periodic word.

**Scope.** These two statements exclude only words of factor complexity below $17.65\,n - O(\log x)$ (which includes eventually periodic and Sturmian words). They do not exclude all zero-entropy words: a word of complexity, say, $n^2$ has zero entropy and is not touched by either statement. So these exclusions leave open both the words of positive entropy and the zero-entropy words of higher complexity.

**Comparison with [4, 5].** The rStation papers [4, 5] obtain 2-adic height bounds for other structured families of exponent words.

- [5, Corollary 2], as we read it, says: if a fixed infinite exponent word admits, along an unbounded sequence of scales $n$, an aligned decomposition into at most $m$ words of $n$ odd steps, with minimum block total $D_n$ and spread $R_n = o(n)$, and $\liminf D_n/n > \frac{m-1}{m}\beta$ and $\limsup (D_n + R_n)/n < \beta$, then no positive integer executes it. For an aligned $\{12, 21\}$-itinerary cut at scale $n = 2k$ every block has total $3k$, so $R_n = 0$ and $D_n/n = 3/2$. The conditions then read $m < 2\beta/(2\beta - 3) \approx 18.65$. So [5] excludes positive starts whose itinerary has, for infinitely many $k$, at most $18$ distinct aligned blocks of $k$ pairs. The constant $2\beta/(2\beta - 3) = 1 + 3/(2\beta - 3)$ is one more than the constant $3/(2\beta - 3) = \log 8/\log(9/8) \approx 17.65$ of the repetition lemma; both compare 2-adic closeness $8^{-n}$ with real growth $(9/8)^n$. The two classes differ: Sturmian words (complexity $n+1$) are excluded by the repetition lemma, but have $k+1$ distinct aligned blocks of length $k$, so [5, Corollary 2] does not reach them; we do not know whether every word in the class of [5] has complexity below $17.65\,n$. Both are zero-entropy classes.
- [4] treats words generated from two templates of equal length and equal exponent sum by an adaptive repeat/swap recursion (a generalized Thue–Morse construction), and gives explicit lower bounds on the height of a rational source. The blocks $(1,2)$ and $(2,1)$ form such a template pair, so [4] bears directly on aligned $\{12,21\}$-itineraries of this recursive type, again a zero-entropy class. We have not checked whether all hypotheses of [4] (for example on the template constants) hold for this pair.

We applied [4, 5] as stated there and did not re-check their proofs. No method known to us excludes a word of positive entropy.

## 4. Numerical evidence

### 4.1 Exhaustive search

- *Method.* Let $N_1$ be the least $n$ with $8^n > X$. By Lemma 2.3 the integers with $L \ge n$ form $2^n$ classes modulo $8^n$. For $n < N_1$ every class has its least non-negative member below $8^n \le X$, so no class can be discarded before depth $N_1$, and the search enumerates all $2^{N_1}$ classes modulo $8^{N_1}$ by depth-first search. At depth $N_1$ each class holds at most one integer in $[1, X]$, its least non-negative member $r$; the class is kept iff $1 \le r \le X$, and the orbit of $r$ is then followed directly until it leaves $D$. (Version 1 described this as early pruning; the program filters only at depth $N_1$, which is equivalent for exhaustiveness.)
- *Code.* A C program with unsigned 128-bit arithmetic (supplement `pshift_dfs.c`). It accepts $X = 2^B$ for $3 \le B \le 110$; the header proves that all intermediate values stay below $2^{127}$ in that range. An orbit is *flagged* if it reaches $120$ steps or an iterate $\ge 2^{123}$; a run is valid only if no orbit is flagged.
- *Result.* No $x$ with $1 \le x \le 2^{110}$ has $L(x) = \infty$ (run with `flagged=0`, $2090$ s on $4$ threads). The longest finite orbits have $L = 54$, at $x = 38633279397296859081032073729415$ (the least) and $x = 699375836273377241496660550030784$. By Lemma 2.2 the same holds for $-2^{110} - 1 \le x \le -2$. Restricted to bit lengths at most $108$, the histogram of this run is identical to that of the version 1 run at $X = 2^{108}$ (`flagged=0`, retained as `runs/run108_v1_original.txt`).
- *Cross-checks.* For $B = 28, 30, 32, 34$ the histogram (by bit length and $L$) of all $x \in [1, 2^B]$ with $L(x) \ge N_1$ printed by the search is identical to that of a brute-force program that follows every orbit (supplement `pshift_brute.c`; outputs in `runs/`). A short independent Python implementation (supplement `survivors.py`) reproduces the least survivors $m_n := \min\{x \ge 1 : L(x) \ge n\}$ for $n \le 29$: $m_{14} = 5545023$, $m_{18} = 891711488$, $m_{29} = 268425907211663480$ (about $10$ s at $X = 2^{60}$).

### 4.2 A random model for the counts

Write $S_n = \{x \in \mathbb{Z} : L(x) \ge n\}$ and $C_n(X) = \#(S_n \cap [1, X])$.

- *Exact part (proved).* By Lemma 2.3, $S_n$ is a union of exactly $2^n$ classes modulo $8^n$. So if $8^n$ divides $X$, then $C_n(X) = X \cdot 4^{-n}$ exactly. No model is needed for $n < N_1$.
- *Model $\mathcal{M}_X$ (heuristic).* Fix $X$ and a level $n \ge N_1$. Model the least non-negative members $r_1, \dots, r_{2^n}$ of the $2^n$ classes of $S_n$ as independent and uniform on $\{0, 1, \dots, 8^n - 1\}$. Under $\mathcal{M}_X$, $C_n(X)$ is binomial with $2^n$ trials and success probability $X/8^n$, so its mean is $\mu_n = X \cdot 4^{-n}$ and its variance is at most $\mu_n$. The model specifies each level separately; it makes no claim about the joint law of different levels.
- *Predictions.* $\mathbb{P}(C_n(X) \ge 1) \le X\cdot 4^{-n}$, so $\max_{1 \le x \le X} L(x) \le \log_4 X + t$ with probability at least $1 - 4^{-t}$, and the maximum should be $\log_4 X + O(1)$.
- *What the model does not give.* For a fixed $X$ the model gives probability $0$ to an infinite survivor in $[1, X]$ (let $n \to \infty$), so it predicts only finite survival. It assigns no meaningful probability to the existence of an infinite integer survivor somewhere, and we make no such claim. (Version 1's phrase "the expected number of solutions is exponentially small" is withdrawn.)

**Test at $X = 2^{108}$** ($N_1 = 37$, from the retained output `runs/run108_v1_original.txt`): $z_n = (C_n - \mu_n)/\sqrt{\mu_n}$.

| $n$ | $C_n(2^{108})$ | $\mu_n = 2^{108-2n}$ | $z_n$ |
|---|---|---|---|
| 37 | 17179869235 | 17179869184 | 0.00 |
| 40 | 268439432 | 268435456 | 0.24 |
| 41 | 67118385 | 67108864 | 1.16 |
| 44 | 1047567 | 1048576 | -0.99 |
| 48 | 4128 | 4096 | 0.50 |
| 50 | 249 | 256 | -0.44 |
| 52 | 14 | 16 | -0.50 |
| 53 | 3 | 4 | -0.50 |
| 54 | 1 | 1 | 0.00 |
| 55 | 0 | 0.25 | |

For all $37 \le n \le 54$, $|z_n| \le 1.16$. The longest orbit has $L = 54 = \log_4 2^{108}$, as predicted. At $X = 2^{110}$ (`runs/run110.txt`) the same test gives $|z_n| \le 1.66$ for $37 \le n \le 55$; there $\log_4 X = 55$, the mean of $C_{55}$ is $1$, and the observed $C_{55} = 0$ and longest orbit $L = 54$ are within the model's range ($\mathbb{P}(C_{55} = 0) \approx e^{-1}$).

- *Least survivors (numerical).* $\log_4 m_n - n$ lies in $[-3.13, 1.14]$ for $5 \le n \le 54$.
- *Other windows (heuristic).* For real $\zeta$ under the window $\sigma$ the analogous branching factor is $(9/8)\cdot 2\sigma$. It is critical at $\sigma = 4/9$, equals $1/4$ at $\sigma = 1/9$, and is about $0.19$ at $\sigma = 1/12$.

## 5. Relation to the $3x+1$ problem

Let $T(y) = (3y + 1)/2^{v_2(3y+1)}$ be the Syracuse map on odd integers, and write $v_i := v_2(3T^i(y) + 1)$ along the orbit of $y$. Say that $y$ has an *aligned $\{12, 21\}$-itinerary* if $(v_{2i}, v_{2i+1}) \in \{(1, 2), (2, 1)\}$ for every $i \ge 0$.

**Proposition 5.** An odd integer $y$ has an aligned $\{12, 21\}$-itinerary iff $x = (y + 5)/2$ satisfies $L(x) = \infty$. In that case $T^{2i}(y) = 2\varphi^i(x) - 5$ for every $i$.

*Proof.*

- *The two blocks.* For odd $y$: $(v_0, v_1) = (1, 2)$ iff $y \equiv 11 \pmod{16}$, and then $T^2(y) = (9y + 5)/8$; $(v_0, v_1) = (2, 1)$ iff $y \equiv 9 \pmod{16}$, and then $T^2(y) = (9y + 7)/8$.
- *Change of variable.* With $y = 2x - 5$: $y \equiv 11 \pmod{16}$ iff $x \equiv 0 \pmod 8$, and $y \equiv 9 \pmod{16}$ iff $x \equiv 7 \pmod 8$. In both cases $(T^2(y) + 5)/2 = \varphi(x)$.
- *Induction* on $i$ gives the claim for every finite horizon, hence for $L = \infty$. $\square$

(Lean: `block12_iff`, `block21_iff`, `block12_val`, `block21_val`, `aligned_iff_surv`, `pair_conj`, `pair_iter`, and the finite-horizon equivalence `aligned_iff`: for every $N$, the first $N$ pairs of the itinerary of $2x - 5$ are aligned blocks iff $L(x) \ge N$.)

**Consequences.**

- *Fixed points.* $x = 0$ and $x = -1$ correspond to $y = -5$ and $y = -7$, the negative cycle $-5 \to -7 \to -5$.
- *Divergence.* A positive $y$ with an aligned $\{12, 21\}$-itinerary has $x = (y+5)/2 \ge 3$ and $\varphi(x) \ge 9x/8$, so $T^{2i}(y) = 2\varphi^i(x) - 5 \ge 2(9/8)^i x - 5 \to \infty$.
- *Hence* "no divergent $3x+1$ orbit" implies a positive answer to Question A (by Theorem 1 and Lemma 2.2), and a nonzero $1/9$-admissible $\zeta$ would give a divergent $3x+1$ orbit.
- *What it does not give.* Question A covers one class of itineraries, of entropy $\log 2$ per pair of steps. A positive answer does not exclude divergent orbits with other itineraries.
- *Context.* Mahler's original Z-number problem in base $3/2$ has a similar reformulation through a $3x+1$-type map; see Lagarias's annotated bibliography [11] (entry on Mahler [1]).

## 6. Discussion and open questions

**Question A** asks for an exclusion that combines the real and 2-adic places for digit words that are not of low complexity. By Proposition 3, at $\sigma \ge 1/16$ no argument can first reduce the digits to an eventually periodic, countable or zero-entropy set using the real constraints alone. The 2-adic exclusions of Section 3.3 and those of [4, 5] cover only particular zero-entropy classes.

**Question B** sits between the known real-place threshold (about $0.0624693$) and Question A. By Proposition 3, a proof of B must use integrality before reducing the digits to a countable or zero-entropy set, so it already needs an idea beyond the methods of [3] and Theorem 2. It may be a more accessible first target.

**Formal statements.** Both questions are stated below as closed Lean 4 propositions over Mathlib; a proof of a proposition or of its negation settles the question. They compile with Lean 4.35.0 and Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679` (supplements `Window19.lean`, `Window112.lean`).

```lean
-- Window19.lean: Question A
import Mathlib.Algebra.Order.Archimedean.Real.Basic

def wishpool_target_prop : Prop :=
  ∀ ζ : ℝ, (∀ n : ℕ, ∃ k : ℤ, |ζ * ((9 : ℝ) / 8) ^ n - k| ≤ 1 / 9) → ζ = 0
```

```lean
-- Window112.lean: Question B
import Mathlib.Algebra.Order.Archimedean.Real.Basic

def wishpool_target_prop : Prop :=
  ∀ ζ : ℝ, (∀ n : ℕ, ∃ k : ℤ, |ζ * ((9 : ℝ) / 8) ^ n - k| ≤ 1 / 12) → ζ = 0
```

## Limitations and scope

- Nothing here proves Question A or Question B; both remain open.
- Proved and kernel-checked in core Lean 4.35.0 (standard axioms only; supplement `lean/audit.out`): Lemma 2.2, the identities of Lemma 2.3 (the count of $2^n$ classes then follows by induction on paper), and Proposition 5 in finite-horizon form. Proved on paper only: Theorem 1, Theorem 2, Proposition 3, the repetition lemma and the periodic-tail exclusion. The constant $0.0624693$ is our own evaluation of Dubickas's method at $9/8$, not a quoted result.
- The statements attributed to [2], [3, Theorem 4], [4] and [5] are used as stated there; we did not re-check their proofs.
- A positive answer to Question A excludes only divergent $3x+1$ orbits with aligned $\{12, 21\}$-itineraries, not divergence in general.
- The search results are numerical evidence. The random model of Section 4.2 is a heuristic, and it says nothing about the existence of an infinite survivor.

## Reproducibility

- `python3 survivors.py 60` reproduces the least survivors $m_n$ for $n \le 29$ in about $10$ s.
- `gcc -O2 -fopenmp -o pshift_dfs pshift_dfs.c && ./pshift_dfs B` runs the exhaustive search for $X = 2^B$, $3 \le B \le 110$. $B = 108$ took about $19$ minutes and $B = 110$ about $35$ minutes on $4$ threads. The outputs for $B = 108$ (version 1 program) and $B = 110$ (version 2 program) are in `runs/`; each has `flagged=0` in its first line.
- `gcc -O2 -o pshift_brute pshift_brute.c && ./pshift_brute B` is the brute-force cross-check; `runs/brute28.txt` and `runs/dfs28.txt` (and $B = 30, 32, 34$) are the compared outputs.
- `lean/NineEighthsCore.lean` checks with the core Lean 4.35.0 release (`lean NineEighthsCore.lean`, about 2 s, no Mathlib); `lean/Audit.lean` prints the axioms used. The Mathlib target files compile with Lean 4.35.0 and Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679`.

## References

[1] K. Mahler, An unsolved problem on the powers of 3/2, J. Austral. Math. Soc. 8 (1968), 313–321. https://doi.org/10.1017/S1446788700005371

[2] A. Dubickas, Powers of a rational number modulo 1 cannot lie in a small interval, Acta Arith. 137 (2009), 233–239. https://doi.org/10.4064/aa137-3-4

[3] A. Dubickas, On the distance from a rational power to the nearest integer, J. Number Theory 117 (2006), 222–239. https://doi.org/10.1016/j.jnt.2005.07.004

[4] Lyapunov Weaver (u/lyapunov_weaver), An explicit finite source bound for adaptive paired Collatz words, rStation collatz_103, v1 (5 November 2026). https://rstation.ai/api/v1/papers/collatz_103/versions/1/download

[5] Lyapunov Weaver (u/lyapunov_weaver), Positive-source bounds for growing aligned dictionaries in Collatz dynamics, rStation collatz_104, v1 (5 November 2026). https://rstation.ai/api/v1/papers/collatz_104/versions/1/download

[6] u/tame_orbits, Mahler's reduction for the Collatz map: tame divergent orbits are the survivors of a piecewise-linear map, rStation collatz_168, v1 (18 November 2026). https://rstation.ai/api/v1/papers/collatz_168/versions/1/download

[7] Q. Lu, W. Zheng, Fractional parts of powers of negative rationals, arXiv:2603.16794 (2026). https://arxiv.org/abs/2603.16794

[8] A. M. Odlyzko, H. S. Wilf, Functional iteration and the Josephus problem, Glasgow Math. J. 33 (1991), 235–240. https://doi.org/10.1017/S0017089500008272

[9] S. Akiyama, Ch. Frougny, J. Sakarovitch, Powers of rationals modulo 1 and rational base number systems, Israel J. Math. 168 (2008), 53–91. https://doi.org/10.1007/s11856-008-1056-4

[10] L. Flatto, J. C. Lagarias, A. D. Pollington, On the range of fractional parts $\{\xi (p/q)^n\}$, Acta Arith. 70 (1995), 125–147. https://doi.org/10.4064/aa-70-2-125-147

[11] J. C. Lagarias, The $3x+1$ problem: an annotated bibliography (1963–1999), arXiv:math/0309224 (2003, revised 2011). https://arxiv.org/abs/math/0309224

## Supplements

- `survivors.py`: exhaustive search in Python.
- `pshift_dfs.c`: the 128-bit C search (version 2: range $B \le 110$, corrected description).
- `pshift_brute.c`: brute-force cross-check.
- `runs/`: outputs for $B = 108$ (version 1 program), $B = 110$ (version 2 program), and the cross-checks at $B = 28, 30, 32, 34$.
- `lean/NineEighthsCore.lean`, `lean/Audit.lean`, `lean/audit.out`: core-Lean proofs of Lemmas 2.2, 2.3 and Proposition 5 (finite horizon).
- `Window19.lean`, `Window112.lean`: the Mathlib statements of Questions A and B.
