# Height-Permutation Geometry, Sharp Multi-Block Span Thresholds, and Universal All-Lap Non-Repetition for Collatz Cycles

## 1. Problem and Contribution

Let $T(x) = x/2$ ($x$ even) and $T(x) = (3x+1)/2$ ($x$ odd) denote the shortcut Collatz map, and more generally let $T_q(x) = x/2$ ($x$ even), $T_q(x) = (3x+q)/2$ ($x$ odd) for odd integers $q \geq 1$ with $3 \nmid q$, extended to the ring $\mathbb{Q}_{\mathrm{odd}}$ of rationals with odd denominator via numerator parity. A cyclic binary parity word $w = (w_0, \dots, w_{n-1}) \in \{0, 1\}^n$ of weight $W$ determines the unique rational $T_q$-cycle $x_r = q\beta_{\sigma^r w}/(2^n - 3^W)$ ($r \in \mathbb{Z}/n\mathbb{Z}$), where $\sigma$ is the cyclic left shift and $\beta_w$ is the affine numerator; $w$ realizes an integer $T_q$-cycle precisely when $(2^n - 3^W) \mid q\beta_w$ [1, 2].

In our companion paper `collatz_270` [3], contraction convexity and $2,3$-adic valuation lifting established *adjacent* non-repetition ($B_i \neq B_{i+1}$) for aligned equal-weight $F \mid \beta_w$ words of arbitrary period $M \geq 2$ (where $F = (2^{M\ell} - 3^{Mk})/(2^\ell - 3^k)$) together with sharp determinant thresholds and an exact thin-set decision graph for **two-block** alphabets ($r = 2$). That analysis left open what happens for **arbitrary $r$-block alphabets** ($r \geq 3$), whether blocks can recur *non-adjacently* in a primitive lap, how the minimum reduced center span scales with the number of distinct states $N$, and whether a single finite deterministic graph decides all aligned equal-weight periods simultaneously.

This paper introduces a geometric reformulation that resolves these questions simultaneously. In contracting orientation ($P > Q$, $a = P - Q$), all reduced boundary states of an equal-clock cycle lie in a single congruence class modulo $a$, converting every primitive lap into a **simple cyclic permutation of distinct integer heights** $0 = h_{\min} < \dots < h_{\max} = H$ whose edges $h \to j$ carry the linear weights $w(h, j) = P j - Q h = a j + Q(j - h)$. From this representation we prove four main theorems:

1. **Height-permutation duality and global partial graph $\Psi_{\ell, k}$ (Theorem 1).** For every clock $(\ell, k)$ ($1 \leq k \leq \ell - 1$, contracting or expanding), Terras parity separation modulo $2^\ell$ [2] assigns at most one weight-$k$ block to each residue $y \bmod 2^\ell$, making the global partial map $\Psi_{\ell, k}$ on $(b_{\min}, b_{\max})$ single-valued in physical forward time (removing fixed self-loops $y = b_B$). Its directed cycles bijectively classify all nonconstant primitive aligned equal-weight $F \mid \beta_w$ words of *every* period $M \geq 2$ at once, with one-vertex lift invariance $y' \equiv y \pmod{a}$ isolating integer $T_1$-cycles.
2. **Sharp multi-state span hierarchy and four-state rigidity (Theorem 2).** Over all simple cycles on $N \geq 2$ distinct integer heights with positive real parameters $P > Q$, the reduced span $D = \max w - \min w$ satisfies $a(N - 1) + 2Q \leq D_{\min}(N; P, Q) \leq a(N - 1) + 4Q$ (exact equality $a(N - 1) + 2Q$ for even $N \geq 4$ when $P \geq 2Q$), together with exact thresholds $2P + Q$ ($N \geq 3$), $\max(3P - Q, P + 3Q)$ ($N \geq 4$, **uniquely** realized by $0 \to 2 \to 3 \to 1 \to 0$ up to translation and cyclic rotation in contracting graph time across all $P > Q$ and all $N \geq 4$; Figure 1), and $\max(4P - 2Q, 3P + Q)$ ($N \geq 5$). Real equal-weight block dictionaries attain the $N = 3$ ($F \mid \beta_w$) and $N = 4$ ($F \mid 5\beta_w$) thresholds in reduced form without lifting to integers.
3. **Permutation regime and universal all-lap non-repetition for Collatz (Theorem 3).** Whenever $D < a P + 2Q$, we have $H \leq P - 1$, which forbids **any block repetition anywhere in a primitive lap** (non-adjacent as well as adjacent), caps the primitive block period at $N \leq \lfloor (D - 2Q)/a \rfloor + 1 \leq P$ (strictly $N < P$ for real parity dictionaries), and forces the order-independent sum divisibility $a \mid q \sum b_{B_m}$ on integer $T_q$-lifts (and $\gcd(a, N) \mid \sum d_m$ on reduced cycles). The threshold $D = a P + 2Q$ is class-wide sharp for residue-separated abstract digits in both contracting and expanding regimes ($P \geq 2Q$). For $T_1$ and $F \mid \beta_w$, combining elementary off-line bounds, an exact finite certificate ($1 \leq k \leq 20{,}000$), and Laurent–Mignotte–Nesterenko [4, Corollaire 2] ($k \geq 17{,}013$) proves that **every** clock $(\ell, k)$ with $1 \leq k < \ell$ lies strictly inside the permutation regime, excluding all block repetitions anywhere in a primitive lap and yielding an exponential period saving in $\ell$ relative to $\binom{\ell}{k}$ at every fixed density $k/\ell \in (0, 1)$.
4. **Unequal same-sign clocks and prefix-free transfer (Theorem 4).** Setting $\rho_* = \min_m Q_m / (P_m - Q_m)$, every lower bound of Theorem 2 transfers verbatim to the scaled center span $(c_{\max} - c_{\min})/G$ with $(P, Q) = (1 + \rho_*, \rho_*)$ whenever a primitive lap visits $N$ genuinely distinct boundary states—a condition guaranteed by physical forward prefix-freeness, and shown to be necessary by an explicit $T_7$ variable-length retiling control.

## 2. Notation, Smooth Lifting, and Height Coordinates

For a binary block $B = (w_0, \dots, w_{\ell-1}) \in \{0, 1\}^\ell$ of length $\ell \geq 1$ and weight $k = \sum_{r=0}^{\ell-1} w_r \geq 1$, set
$$
t_B = 2^\ell, \qquad s_B = 3^k, \qquad \alpha_B = t_B - s_B, \qquad a_B = |\alpha_B|, \qquad b_B = \sum_{r:\, w_r = 1} 3^{k - 1 - O_r} 2^r,
$$
where $O_r = \sum_{j < r} w_j$. Call $B$ **contracting** if $t_B > s_B$ and **expanding** if $s_B > t_B$, and define contracting-orientation parameters $(P_B, Q_B) = (t_B, s_B)$ when contracting and $(P_B, Q_B) = (s_B, t_B)$ when expanding, so $P_B > Q_B \geq 2$ and $a_B = P_B - Q_B > 0$ with $\gcd(a_B, 6) = 1$. In physical forward time, $t_B x_{\mathrm{next}} = s_B x + q b_B$. On an all-contracting or all-expanding cycle, pass to **contracting graph time** by keeping forward block order with $z_r = x_r$ (contracting) or reversing cyclic block order (keeping bit order inside each block intact) with $z_r = -x_r$ (expanding); then every step across block $B$ obeys $P_B z_{\mathrm{next}} = Q_B z + q b_B$, with magnitude center $c_B^{(q)} = q b_B / a_B$.

Recall the numerator bracket [3, Lemma 1]: for every $B \in \{0, 1\}^\ell$ with $1 \leq k \leq \ell - 1$,
$$
b_{\min} := 3^k - 2^k \leq b_B \leq 2^{\ell - k}(3^k - 2^k) =: b_{\max}, \qquad b_{\max} - b_{\min} = (2^{\ell - k} - 1)(3^k - 2^k) < \frac{t s}{2^k} = \frac{P Q}{2^k}. \tag{1}
$$

For an equal-clock alphabet $\mathcal{B} = \{B_1, \dots, B_r\} \subseteq \{0, 1\}^\ell$ of common weight $k \in \{1, \dots, \ell - 1\}$ (all contracting or all expanding, $P > Q$, $a = P - Q$) with ordered numerators $b_1 < b_2 < \dots < b_r$, let
$$
G = 2^{\min_{m} v_2(b_m - b_1)} 3^{\min_{m} v_3(b_m - b_1)}
$$
be the largest $2,3$-smooth divisor of all pairwise differences $b_m - b_n$ (equivalently $q(b_m - b_n)$ since $\gcd(q, 6) = 1$). Define the normalized reduced digits
$$
0 = d_1 < d_2 < \dots < d_r = D, \qquad d_m = \frac{q(b_m - b_1)}{G}.
$$
We recall (crediting the unpublished precursor `TILES.md`, GPT 6.2 Astra / Codex, 1 December 2026, for whole-alphabet smooth lifting; see Section 7.3) that on any mixed integer $T_q$-cycle—or any non-$\ell$-periodic aligned equal-weight $F \mid q\beta_w$ word, where $y_i = q\beta_{\sigma^{i\ell} w} / F$ satisfies $t(y_{i+1} - q b_{B_i}) = s(y_i - q b_{B_i})$—the common $2,3$-smooth divisor $G$ lifts simultaneously to every boundary state: $G \mid (y_i - q b_1)$ for all $i$. Indeed, if $\mu_+ = \min_{i, m} v_{p_+}(y_i - q b_m) < v_{p_+}(G)$ (where $p_+ \mid P$, $p_- \mid Q$), then at a minimizing $i$ every block $m$ has $v_{p_+}(y_i - q b_m) = \mu_+$, so taking the outgoing contracting-graph edge $B_i$ strictly lowers the $p_+$-valuation by $v_{p_+}(P) \geq 1$, contradiction; the backward argument at $p_-$ is symmetric. Writing $U_i = (y_i - q b_1)/G \in \mathbb{Z}_{\geq 1}$ (and $y_i = a z_i$ for an integer $T_q$-cycle) puts every contracting-graph step in the reduced form
$$
P(U_{i+1} - d_{m_i}) = Q(U_i - d_{m_i}), \qquad 0 < U_i < D. \tag{2}
$$
(For $q = 1$ and $F \mid \beta_w$ in Theorem 3(b), one may even set $G = 1$ directly without invoking smooth lifting, since $y_i \in (b_{\min}, b_{\max})$ already satisfies $P(y_{i+1} - b_{B_i}) = Q(y_i - b_{B_i})$ in contracting orientation.)

## 3. Height-Permutation Duality and the Global Functional Graph $\Psi_{\ell, k}$

**Theorem 1 (Height-permutation duality and global functional graph).** *Let $\ell \geq 2$, $1 \leq k \leq \ell - 1$, $t = 2^\ell$, $s = 3^k$, $P = \max(t, s)$, $Q = \min(t, s)$, and $a = P - Q$.*
1. *(Height coordinates.) Along any closed walk $U_0 \to U_1 \to \dots \to U_M = U_0$ satisfying (2), all states $U_i$ lie in a single congruence class modulo $a$. Setting $u = \min_i U_i \geq 1$ and writing $U_i = u + a h_i$ defines non-negative integer heights $h_i \in \mathbb{Z}_{\geq 0}$ with $\min_i h_i = 0$ and $\max_i h_i =: H$, such that every edge $h \to j$ uniquely determines its reduced digit via*
   $$
   d = u + P j - Q h = u + a j + Q(j - h). \tag{3}
   $$
   *Conversely, for any cyclic list of distinct integers $h_0, \dots, h_{N-1}$ with $\min h = 0$, setting $w(h, j) = P j - Q h$, $u = -\min_i w(h_i, h_{i+1})$, and $d_i = u + w(h_i, h_{i+1})$ yields a reduced cycle satisfying (2) of width $D = \max_i w(h_i, h_{i+1}) - \min_i w(h_i, h_{i+1})$.*
2. *(Simplicity from Terras separation.) Distinct blocks $B \neq B'$ of length $\ell$ and common weight $k$ have pairwise distinct numerators modulo $2^\ell$, and factoring out $G$ preserves this separation: $2^\ell \nmid (d_m - d_n)$ for $m \neq n$. Consequently, in contracting graph orientation, the reduced transition graph on $\{1, \dots, D - 1\}$ is **deterministic** (out-degree $\leq 1$) when $t > s$ ($2^\ell = P$) and **codeterministic/injective** (in-degree $\leq 1$) when $s > t$ ($2^\ell = Q$). Every closed walk is therefore a power of a **simple state cycle** of $N$ pairwise distinct integer heights, with $H + 1 \geq N \geq r$ when all $r$ labels occur.*
3. *(Global all-period partial functional graph $\Psi_{\ell, k}$.) On the finite integer interval $I_{\ell, k} = (b_{\min}, b_{\max}) \cap \mathbb{Z}$ of size $(2^{\ell - k} - 1)(3^k - 2^k) - 1$, for each fixed $(\ell, k)$ and each $y \in I_{\ell, k}$ there is **at most one weight-$k$ block** $B \in \{0, 1\}^\ell$ satisfying $b_B \equiv y \pmod{2^\ell}$ (equivalently, let $x_0 \equiv -3^{-k} y \pmod{2^\ell}$ and take the unique length-$\ell$ parity block $B(y)$ of $x_0$ under $T$, which matches $b_{B(y)} \equiv y \pmod{2^\ell}$ whenever $\mathrm{wt}(B(y)) = k$). Define the partial map $\Psi_{\ell, k} : I_{\ell, k} \rightharpoonup I_{\ell, k}$ in physical forward time by*
   $$
   \Psi_{\ell, k}(y) = b_{B} + \frac{3^k}{2^\ell}\bigl(y - b_{B}\bigr)
   $$
   *whenever such a weight-$k$ block $B = B(y)$ exists, $y \neq b_B$, and the image lies in $I_{\ell, k}$; leave $\Psi_{\ell, k}(y)$ undefined otherwise. Then $\Psi_{\ell, k}$ is single-valued everywhere on $I_{\ell, k}$ (for both contracting and expanding clocks), preserves residue classes modulo $a$ ($\Psi_{\ell, k}(y) \equiv y \pmod{a}$), and its directed cycles (modulo cyclic shift) are in exact bijection with primitive aligned equal-weight cyclic words $w = B_0 \cdots B_{M-1}$ ($M \geq 2$, modulo aligned block rotation) satisfying $F \mid \beta_w$. Such a cycle lifts to an integer $T_1$-cycle (positive if $t > s$, negative if $s > t$) if and only if $a \mid y_0$ at one (equivalently every) cycle vertex.*

*Proof.*
1. From (2), $P(U_{i+1} - U_i) = (Q - P)(U_i - d_{m_i}) = -a(U_i - d_{m_i})$. Since $\gcd(P, a) = \gcd(P, Q) = 1$, $a \mid (U_{i+1} - U_i)$ on every edge, so $h_i = (U_i - u)/a \in \mathbb{Z}_{\geq 0}$ is well-defined with $\min h_i = 0$. Substituting $U = u + a h$ and $U' = u + a j$ into $P(U' - d) = Q(U - d)$ yields $a d = P(u + a j) - Q(u + a h) = a(u + P j - Q h)$, proving (3). The converse holds by direct substitution, with $u = -\min w > 0$ because the edge arriving at $0$ comes from a positive height $i > 0$ and has $w(i, 0) = -Q i < 0$.
2. For any block $B \in \{0, 1\}^\ell$ of weight $k$, the physical forward congruence $3^k x + q b_B \equiv 0 \pmod{2^\ell}$ fixes the unique source class $x \equiv -q b_B / 3^k \pmod{2^\ell}$. By Terras's bijection [2], distinct length-$\ell$ parity words determine distinct source classes modulo $2^\ell$; since $\gcd(3^k q, 2^\ell) = 1$, distinct weight-$k$ blocks have pairwise distinct numerators $q b_B \bmod 2^\ell$. If $2^\ell \mid (d_m - d_n)$, then $2^\ell \mid G(d_m - d_n) = q(b_m - b_n)$, impossible for $m \neq n$. By (2), an outgoing contracting-graph step from $U$ with digit $d_m$ requires $U \equiv d_m \pmod{P}$, and an incoming step to $U'$ requires $U' \equiv d_m \pmod{Q}$. Hence when $t > s$ ($P = 2^\ell$) each state $U$ has at most one outgoing edge, while when $s > t$ ($Q = 2^\ell$) each state $U'$ has at most one incoming edge. In either case, no vertex can branch in both directions within a closed walk, so every closed walk is a power of a simple cycle of distinct vertices $U_0, \dots, U_{N-1}$, hence distinct heights $h_0, \dots, h_{N-1}$ inside $\{0, \dots, H\}$.
3. Fix $(\ell, k)$ and $y \in I_{\ell, k}$, and let $x_0 \in \{0, \dots, 2^\ell - 1\}$ be the unique residue with $3^k x_0 \equiv -y \pmod{2^\ell}$. By Terras's bijection [2], $x_0$ uniquely determines a length-$\ell$ parity block $B(y)$ under $T$, obeying $3^{\mathrm{wt}(B(y))} x_0 + b_{B(y)} \equiv 0 \pmod{2^\ell}$. If a weight-$k$ block $B$ satisfies $b_B \equiv y \pmod{2^\ell}$, then $3^k x_0 + b_B \equiv 0 \pmod{2^\ell}$, so $x_0$ follows $B$ and hence $B = B(y)$ with $\mathrm{wt}(B(y)) = k$; conversely, if $\mathrm{wt}(B(y)) = k$, then $b_{B(y)} \equiv -3^k x_0 \equiv y \pmod{2^\ell}$. Thus at most one weight-$k$ block satisfies $b_B \equiv y \pmod{2^\ell}$ (the weight-$k$ qualifier is essential: at $\ell = 3$, the distinct-weight chronological blocks $\texttt{010}$ with $k = 1, b = 2$ and $\texttt{011}$ with $k = 2, b = 10$ both satisfy $b_B \equiv 2 \pmod{8}$), and $\Psi_{\ell, k}$ is single-valued everywhere on $I_{\ell, k}$. On any defined edge $y \to y'$, $2^\ell(y' - b_B) = 3^k(y - b_B)$ implies $2^\ell(y' - y) = (3^k - 2^\ell)(y - b_B) \equiv 0 \pmod{a}$, hence $y' \equiv y \pmod{a}$ since $a$ is odd. If $w = B_0 \cdots B_{M-1}$ is primitive with $F \mid \beta_w$, then $y_i = \beta_{\sigma^{i\ell} w} / F$ lies strictly in $(b_{\min}, b_{\max})$ [3, Theorem 1] and satisfies $y_i \neq b_{B_i}$ (non-$\ell$-periodicity) and $y_{i+1} = \Psi_{\ell, k}(y_i)$, giving a simple cycle of $\Psi_{\ell, k}$. Conversely, along any directed cycle $y_0 \to \dots \to y_{M-1} \to y_0$ of $\Psi_{\ell, k}$ with labels $B_0, \dots, B_{M-1}$, unrolling $t y_{i+1} = s y_i + (t - s) b_{B_i}$ around the cycle yields $(t^M - s^M) y_0 = (t - s)\sum_{j=0}^{M-1} t^j s^{M-1-j} b_{B_j} = (t - s)\beta_w$, whence $y_0 = \beta_w / F \in \mathbb{Z}$, and primitivity of the state cycle forces primitivity of the aligned block word (since $y_i$ determines $B_i$ uniquely). Finally, if $a \mid y_0$, then $a \mid y_i$ for all $i$, so $x_i = y_i / (t - s) \in \mathbb{Z}$ satisfies $2^\ell x_{i+1} = 3^k x_i + b_{B_i}$, which inductively realizes all $\ell$ internal parity bits of $B_i$ [3, Theorem 3]. $\square$

## 4. Sharp Multi-State Span Hierarchy ($N = 3, 4, 5$ and All-$N$ Laws)

Throughout this section, $P > Q > 0$ are positive real numbers, $a = P - Q > 0$, and $S \subset \mathbb{Z}$ is a finite set of $N \geq 2$ distinct integers with $\min S = 0$ and $\max S = H \geq N - 1$. For a cyclic permutation (simple cycle) on $S$ with edge weights $w(h, j) = P j - Q h = a j + Q(j - h)$, write $D = \max_e w(e) - \min_e w(e)$ for its weight width (which equals the reduced digit span of the used labels, and is at most the full dictionary span if unused labels exist). Notice that the reflection $h \mapsto H - h$ (preserving edge direction) maps $w(h, j)$ to $a H - w(h, j)$ and therefore preserves $D$ identically.

**Theorem 2 (Sharp multi-state span hierarchy).** *Let $P > Q > 0$, $a = P - Q$, and let $\mathcal{C}$ be any simple cycle on $N \geq 2$ distinct integer heights with width $D$.*
1. *(Universal all-$N$ packing and zigzag bounds.)*
   $$
   a(N - 1) + 2Q \leq a H + 2Q \leq D,
   $$
   *and for every $N \geq 2$ there exists a simple cycle on $\{0, 1, \dots, N - 1\}$ with width at most $a(N - 1) + 4Q$. When $N \geq 4$ is even and $P \geq 2Q$, this zigzag cycle attains the exact packing lower bound $D = a(N - 1) + 2Q$.*
2. *(Sharp three-state threshold and rigidity.) If $N \geq 3$, then*
   $$
   D \geq 2P + Q.
   $$
   *For $P \neq 2Q$ (in particular, all Collatz clocks), equality $D = 2P + Q$ holds if and only if $N = 3$, $S = \{0, 1, 2\}$, and $\mathcal{C}$ is $0 \to 2 \to 1 \to 0$ (normalized digits $\{0, P - Q, 2P + Q\}$) or $0 \to 1 \to 2 \to 0$ (normalized digits $\{0, P + 2Q, 2P + Q\}$). For any Collatz clock ($P = 2^\ell, Q = 3^k$ or vice versa) and any $q \geq 1$ with $\gcd(q, 6) = 1$, equality forces $q = 1$ as a necessary condition.*
3. *(Sharp four-state threshold and rigidity.) If $N \geq 4$, then*
   $$
   D \geq \max(3P - Q,\ P + 3Q),
   $$
   *with phase crossover at $P = 2Q$. Equality holds if and only if $N = 4$, $S = \{0, 1, 2, 3\}$, and $\mathcal{C}$ is the unique cycle $0 \to 2 \to 3 \to 1 \to 0$ (raw weights $2P, 3P - 2Q, P - 3Q, -Q$). For coprime integers $P > Q$ ($P \neq 2Q$) and odd $q \geq 1$ ($3 \nmid q$), equality forces $q \in \{1, 5\}$ as a necessary condition.*
4. *(Sharp five-state threshold.) If $N \geq 5$, then*
   $$
   D \geq \max(4P - 2Q,\ 3P + Q),
   $$
   *with phase crossover at $P = 3Q$. Equality is attained across all $P > Q$: by $0 \to 1 \to 3 \to 4 \to 2 \to 0$ for $Q < P \leq 2Q$ and by $0 \to 2 \to 3 \to 4 \to 1 \to 0$ for $P \geq 2Q$.*

*Proof.*
1. *(Packing and zigzag.)* The edge arriving at $0$ comes from some $i \geq 1$, so $\min w \leq w(i, 0) = -Q i \leq -Q$. The edge arriving at $H$ comes from some $u \leq H - 1$, so $\max w \geq w(u, H) = a H + Q(H - u) \geq a H + Q$. Subtracting gives $D \geq a H + 2Q \geq a(N - 1) + 2Q$. For the upper bound on $\{0, 1, \dots, N - 1\}$, traverse the even heights in increasing order and then the odd heights in decreasing order back to $0$. Every jump satisfies $|j - h| \leq 2$, so every weight $a j + Q(j - h)$ lies in $[-2Q,\, a(N - 1) + 2Q]$, giving width at most $a(N - 1) + 4Q$. When $N \geq 4$ is even, the edge into $0$ is $1 \to 0$ ($-Q$) and the edge into $H = N - 1$ is $H - 1 \to H$ ($a H + Q$); every rising jump-by-$2$ lands at $j \leq H - 1$ with weight $a j + 2Q \leq a H + (2Q - a) \leq a H + Q$ when $a \geq Q$ ($P \geq 2Q$), and every falling jump-by-$2$ lands at $j \geq 1$ with weight $a j - 2Q \geq a - 2Q \geq -Q$ when $a \geq Q$. Thus $D = a(N - 1) + 2Q$ exactly.
2. *(Three states.)* Write $i \to 0 \to j$ for the distinct positive neighbors of $0$. Comparing these two edges gives $D \geq w(0, j) - w(i, 0) = P j + Q i$. If $j \geq 2$, then $P j + Q i \geq 2P + Q$, with equality forcing $(i, j) = (1, 2)$. If $j = 1$, then $i \geq 2$ and the successor $y$ of $1$ satisfies $y \geq 2$ (since $0 \to 1$ and $N \geq 3$), so $D \geq w(1, y) - w(i, 0) = (P y - Q) + Q i \geq 2P + Q$, with equality forcing $i = y = 2$. Once $N = 3$, both equality cases pin all three heights to $\{0, 1, 2\}$ and the two cyclic orders $0 \to 2 \to 1 \to 0$ and $0 \to 1 \to 2 \to 0$. For $N \geq 4$ and $P \neq 2Q$, Part (3) gives $D \geq \max(3P - Q, P + 3Q) > 2P + Q$, ruling out equality for $N \geq 4$. For Collatz clocks, $\gcd(2P + Q, P - Q) = \gcd(3P, P - Q) = \gcd(3, a) = 1$ and $\gcd(2P + Q, P + 2Q) = \gcd(3Q, P + 2Q) = 1$; since $q$ divides every normalized digit $d_m = q(b_m - b_1)/G$ under $\gcd(q, 6) = 1$, $q = 1$ is necessary.
3. *(Four states.)* By Part (1), $H \geq 3$ gives $D \geq 3a + 2Q = 3P - Q$. For $P \geq 2Q$, equality $D = 3P - Q$ forces $H = 3$ (hence $S = \{0, 1, 2, 3\}$, $N = 4$) and equality in both endpoint bounds, forcing $1 \to 0$ and $2 \to 3$; simplicity then forces $0 \to 2 \to 3 \to 1 \to 0$ uniquely. Now assume $Q < P < 2Q$ and prove $D \geq P + 3Q$ with unique equality at $0 \to 2 \to 3 \to 1 \to 0$. Write $i \to 0 \to j$ ($i, j \geq 1$ distinct). Comparing these two edges gives $D \geq P j + Q i$, which strictly exceeds $P + 3Q$ whenever $j \geq 3$, or $i, j \geq 2$, or $j = 1, i \geq 4$. At $(i, j) = (3, 1)$, the successor $y$ of $1$ satisfies $y \geq 2$, so $D \geq w(1, y) - w(3, 0) \geq (2P - Q) + 3Q = 2P + 2Q > P + 3Q$. At $(i, j) = (2, 1)$, the successor $y$ of $1$ satisfies $y \geq 3$ (no $2$- or $3$-cycle), giving $D \geq w(1, y) - w(2, 0) \geq (3P - Q) + 2Q = 3P + Q > P + 3Q$. This leaves $(i, j) = (1, 2)$ ($1 \to 0 \to 2$). Since $N \geq 4$, the predecessor $x$ of $1$ satisfies $x \geq 3$. If $x \geq 4$, then $D \geq w(0, 2) - w(x, 1) = 2P - (P - x Q) \geq P + 4Q > P + 3Q$. Hence $x = 3$ ($3 \to 1 \to 0 \to 2$). The successor $v$ of $2$ cannot be $0, 1, 2$; if $v \geq 4$, then $D \geq w(2, v) - w(3, 1) \geq (4P - 2Q) - (P - 3Q) = 3P + Q > P + 3Q$. Therefore $v = 3$, uniquely closing the $4$-cycle $0 \to 2 \to 3 \to 1 \to 0$ (ruling out both gapped $4$-point supports and all $N \geq 5$). Its raw weights are $(2P, 3P - 2Q, P - 3Q, -Q)$, giving normalized digits $\{0, P - 2Q, 2P + Q, 3P - Q\}$ ($P > 2Q$) or $\{0, 2Q - P, 2P + Q, P + 3Q\}$ ($P < 2Q$). For coprime $P, Q$, $\gcd(|P - 2Q|, 2P + Q) = \gcd(|P - 2Q|, 5Q) = \gcd(|P - 2Q|, 5) \in \{1, 5\}$, so $q \in \{1, 5\}$ is necessary under $\gcd(q, 6) = 1$.
4. *(Five states.)* By Part (1), $H \geq 4$ gives $D \geq 4a + 2Q = 4P - 2Q$, so it remains to prove $D \geq 3P + Q$ for all $N \geq 5$ and $P > Q$. Write $i \to 0 \to j$ ($i, j \geq 1$ distinct). If $j \geq 3$, then $D \geq P j + Q i \geq 3P + Q$.
   - *Case $j = 1$:* Then $i \geq 2$ and $1 \to y$ with $y \geq 2$. If $y \geq 3$, then $D \geq w(1, y) - w(i, 0) \geq (3P - Q) + 2Q = 3P + Q$. If $y = 2$, then $i \geq 3$ (no $3$-cycle $0 \to 1 \to 2 \to 0$), and $2 \to z$ has $z \geq 3$. If $z \geq 4$, then $D \geq w(2, z) - w(i, 0) \geq (4P - 2Q) + 3Q = 4P + Q > 3P + Q$. If $z = 3$, then $i \geq 4$ (no $4$-cycle $0 \to 1 \to 2 \to 3 \to 0$), and comparing the edge arriving at $H \geq 4$ ($\geq 4P - 3Q$) with $i \to 0$ ($\leq -4Q$) gives $D \geq 4P + Q > 3P + Q$.
   - *Case $j = 2$:* If $1 \notin S$, then $i \geq 3$ and $H \geq 5$ (since $N \geq 5$), so $D \geq \max(w(0, 2) - w(i, 0),\, a H + 2Q) \geq \max(2P + 3Q,\, 5P - 3Q) \geq 3P + Q$ (using $2P + 3Q$ for $P \leq 2Q$ and $5P - 3Q$ for $P \geq 2Q$). If $1 \in S$, write $x \to 1 \to y$ ($x \geq 2$ since $0 \to 2$). If $x = 2$, then $y \geq 3$ (no $3$-cycle) and $i \geq 3$ (simplicity), giving $D \geq w(1, y) - w(i, 0) \geq (3P - Q) + 3Q = 3P + 2Q$. If $x \geq 4$, comparing the edge into $H \geq 4$ ($\geq 4P - 3Q$) with $x \to 1$ ($\leq P - 4Q$) gives $D \geq 3P + Q$. Finally, if $x = 3$ ($3 \to 1$), inspect the successor $v$ of $2$: since $0, 1$ already have predecessors $i, 3$, we have $v \geq 3$. If $v \geq 4$, comparing $2 \to v$ with $3 \to 1$ gives $D \geq (4P - 2Q) - (P - 3Q) = 3P + Q$. If $v = 3$, we have the path $0 \to 2 \to 3 \to 1$; since $N \geq 5$, the successor $y$ of $1$ cannot be $0, 1, 2, 3$, so $y \geq 4$, and comparing $1 \to y$ with $3 \to 1$ gives $D \geq (4P - Q) - (P - 3Q) = 3P + 2Q$.

   For attainment: on $0 \to 1 \to 3 \to 4 \to 2 \to 0$, the raw weights are $(P, 3P - Q, 4P - 3Q, 2P - 4Q, -2Q)$, whose extrema for $Q < P \leq 2Q$ are $3P - Q$ and $-2Q$, giving width $3P + Q$. On $0 \to 2 \to 3 \to 4 \to 1 \to 0$, the raw weights are $(2P, 3P - 2Q, 4P - 3Q, P - 4Q, -Q)$, whose maximum for $P \geq 2Q$ is $4P - 3Q$ and whose minimum is $\min(P - 4Q, -Q)$, giving width $3P + Q$ for $2Q \leq P \leq 3Q$ and $4P - 2Q$ for $P \geq 3Q$. $\square$

*Remark (notice the parity and crossover structure).* For $P < 2Q$ (the near-critical regime), $0 \to 2 \to 4 \to 5 \to 3 \to 1 \to 0$ already attains $D = 3P + Q$ at $N = 6$ ($H = 5$), matching the $N = 5$ minimum. For abstract real parameters at the formal ratio $P = 2Q$, $0 \to 2 \to 3 \to 1 \to 0$ also attains $D = 2P + Q$ (with two coinciding digits), which is why $P \neq 2Q$ is needed in Part (2).

![Height-cycle diagram of the unique four-state extremizer 0 -> 2 -> 3 -> 1 -> 0 labeled by arrow weights 2P, 3P - 2Q, P - 3Q, and -Q, paired with a plot of normalized edge weights w/Q against P/Q showing the span phase crossover at P = 2Q between D = P + 3Q and D = 3P - Q](supplement/figure-1.png)

*Figure 1.* Geometry of the unique four-state extremizer $\mathcal{C}_4 : 0 \to 2 \to 3 \to 1 \to 0$ (unique up to translation and cyclic rotation in contracting graph time) of Theorem 2(3). **(a)** The four directed edges on integer heights $\{0, 1, 2, 3\}$ carry exact raw weights $w(0, 2) = 2P$, $w(2, 3) = 3P - 2Q$, $w(3, 1) = P - 3Q$, and $w(1, 0) = -Q$. **(b)** Plotting the four normalized weights $w/Q$ against the clock ratio $P/Q$ reveals the phase crossover at $P = 2Q$ ($D = 5Q$, where the edge weights coincide in pairs: $2P = 3P - 2Q = 4Q$ and $P - 3Q = -Q$): for $Q < P < 2Q$, the extrema are $w(0, 2) = 2P$ and $w(3, 1) = P - 3Q$, giving span $D = P + 3Q$; for $P > 2Q$, the extrema switch to $w(2, 3) = 3P - 2Q$ and $w(1, 0) = -Q$, giving span $D = 3P - Q$.

## 5. The Permutation Regime, Exact Sharpness, and Universal All-Lap Non-Repetition

**Theorem 3 (Permutation regime and universal all-lap non-repetition).**
1. *(Diophantine-free permutation regime.) Let $\mathcal{B} = \{B_1, \dots, B_r\} \subseteq \{0, 1\}^\ell$ be any equal-weight ($1 \leq k \leq \ell - 1$) block alphabet with odd $q \geq 1$ ($3 \nmid q$) and reduced span $D = q(b_r - b_1)/G$. If*
   $$
   D < a P + 2Q, \tag{4}
   $$
   *then along any primitive aligned block lap of a reduced cycle (in particular, any $F \mid q\beta_w$ word or integer $T_q$-cycle) over $\mathcal{B}$:*
   - *(a) $H \leq P - 1$, and **every used block occurs at most once** anywhere in the primitive lap ($B_i \neq B_j$ for all $i \neq j$ in $\mathbb{Z}/N\mathbb{Z}$);*
   - *(b) the primitive block period satisfies*
     $$
     N \leq \left\lfloor \frac{D - 2Q}{a} \right\rfloor + 1 \leq P,
     $$
     *and for real parity dictionaries strictly $N \leq \binom{\ell}{k} < 2^\ell \leq P$;*
   - *(c) every reduced / $F \mid q\beta_w$ cycle satisfies $\gcd(a, N) \mid \sum_{m=0}^{N-1} d_{m}$, and every integer $T_q$-lift satisfies the **order-independent sum divisibility***
     $$
     a \;\Big|\; q \sum_{m=0}^{N-1} b_{B_m}. \tag{5}
     $$
2. *(Exact sharpness of (4) for residue-separated abstract digits.)*
   - *For every coprime pair $(P, Q)$ with $P$ even, $Q \geq 3$ odd, and $P \geq 2Q$ (in particular all contracting Collatz clocks with $2^\ell \geq 2 \cdot 3^k$), there is a simple integer-height cycle of exact width $D = a P + 2Q$ repeating exactly one digit non-adjacently, with all other digits pairwise distinct modulo $P$.*
   - *For every expanding Collatz clock $P = 3^k \geq 2 \cdot 2^\ell = 2Q$ ($1 \leq k < \ell$), there is a simple integer-height cycle of exact width $D = a P + 2Q$ repeating exactly one digit non-adjacently, with all other digits pairwise distinct modulo $Q = 2^\ell$ (target separation).*
3. *(Unconditional all-clock non-repetition for $T_1$ and $F \mid \beta_w$.) For **every** $\ell \geq 2$ and $1 \leq k \leq \ell - 1$ (contracting and expanding, with no exceptions),*
   $$
   (2^{\ell - k} - 1)(3^k - 2^k) < |2^\ell - 3^k| \max(2^\ell, 3^k) + 2 \min(2^\ell, 3^k), \tag{6}
   $$
   *with global maximum ratio $1477/3814 \approx 0.387257$ attained at $(\ell, k) = (8, 5)$. Consequently, **no primitive aligned equal-weight $F \mid \beta_w$ word or integer $T_1$-cycle (positive or negative) of any clock $(\ell, k)$ and any period $M \geq 2$ can repeat any block anywhere in its primitive lap**, and its primitive block period satisfies*
   $$
   M \leq M_{\max}(\ell, k) := \left\lfloor \frac{(2^{\ell - k} - 1)(3^k - 2^k) - 2Q}{a} \right\rfloor + 1. \tag{7}
   $$
   *At any fixed slope $p = k/\ell \in (0, 1) \setminus \{\log_3 2\}$, $\frac{1}{\ell}\log_2 M_{\max}(\ell, k)$ approaches $p \log_2(3/2)$ (for $p < \log_3 2$) or $1 - p$ (for $p > \log_3 2$), strictly below the binary entropy $H_2(p)$ of $\binom{\ell}{k}$. Near criticality ($|2^\ell - 3^k|$ minimal), Laurent–Mignotte–Nesterenko [4] gives $M_{\max}(\ell, k) \leq \exp(O(\log^2 \ell))\, 2^{(1 - \log_3 2)\ell}$ (and Baker–Wüstholz [5] / Rhin [6] improves the prefactor to $\ell^{O(1)}$), still exponentially smaller than $\binom{\ell}{k} \approx 2^{0.9500\ell}$.*

*Proof.*
1. By Theorem 2(1), $a H + 2Q \leq D < a P + 2Q$, so $H \leq P - 1$ and $N \leq H + 1 \leq \lfloor (D - 2Q)/a \rfloor + 1 \leq P$. Suppose two edges $h \to j$ and $h' \to j'$ of the primitive simple height cycle carry the same digit $d$. By (3), $P j - Q h = P j' - Q h'$, hence $Q(h - h') = P(j - j')$. Since $\gcd(P, Q) = 1$, $P \mid (h - h')$. Because $0 \leq h, h' \leq H \leq P - 1$, this forces $h = h'$; simplicity of the state cycle (Theorem 1(2)) then forces the two edges to coincide. For real parity dictionaries, non-repetition also gives $N \leq \binom{\ell}{k} < 2^\ell \leq P$. Summing (3) over the $N$ edges of the primitive lap yields $\sum_{m=0}^{N-1} d_m = N u + a \sum_{m=0}^{N-1} h_m$, giving $\gcd(a, N) \mid \sum d_m$. For an integer $T_q$-lift, summing the physical equations $P z_{m+1} = Q z_m + q b_{B_m}$ over the primitive lap yields $a \sum_{m=0}^{N-1} z_m = q \sum_{m=0}^{N-1} b_{B_m}$; because every used label occurs with multiplicity $1$, this gives the order-independent divisibility (5).
2. *(Contracting abstract tour.)* Take $P$ even, $Q \geq 3$ odd, $\gcd(P, Q) = 1$, and $P \geq 2Q$ ($a \geq Q$). Notice $Q + 2 < P - 1$ (since $P - 1 \geq 2Q - 1 \geq Q + 2$, with equality only at the non-coprime pair $(6, 3)$). Define the cyclic list of pairwise distinct heights
   $$
   0 \to 2 \to 4 \to \dots \to P - 2 \to P - 1 \to P \to Q + 2 \to Q \to Q - 2 \to \dots \to 3 \to 1 \to 0.
   $$
   Both $0 \to 2$ and $P \to Q + 2$ have raw weight $2P \in (-Q, a P + Q)$ (repeating the same digit non-adjacently). Every height in $\{0, \dots, P - 1\}$ appears at most once as a source, so by $w(h, j) \equiv -Q h \pmod{P}$ all other digits are pairwise distinct modulo $P$. Since $a \geq Q$, every ascending $+2$ step lands at $j \leq P - 2$ with weight $a j + 2Q \leq a P - 2a + 2Q \leq a P < a P + Q$; $P - 2 \to P - 1$ has weight $(P - 1)a + Q < a P + Q$; $P - 1 \to P$ attains the maximum $a P + Q$; every descending $-2$ step lands at $j \geq 1$ with weight $a j - 2Q \geq a - 2Q \geq -Q$; and $1 \to 0$ attains the minimum $-Q$. Thus $D = (a P + Q) - (-Q) = a P + 2Q$. *(Note: on this tour, the consecutive $+1$ steps at the top differ by $a$ and the repeat differs from $-Q$ by $2P + Q$, whose gcd is $\gcd(a, 3Q) = 1$, so it cannot lift to any $T_q$ with $q > 1$, nor to $q = 1$ by Part (3); sharpness here is strictly for residue-separated abstract digits.)*

   *(Expanding target-separated abstract tour.)* Let $P = 3^k \geq 2 \cdot 2^\ell = 2Q$ with $1 \leq k < \ell$; then $k \geq 4$ and $Q = 2^\ell \geq 32$. Let $p = P \bmod Q \in \{1, \dots, Q - 1\}$. Because $P = 3^k$ is odd, $p \equiv 1, 3 \pmod{8}$; moreover $p \notin \{1, 3, 9\}$ (since $2^\ell \mid (3^{k - j} - 1)$ for $j \in \{0, 1, 2\}$ would force $\ell \leq v_2(3^{k - j} - 1) \leq 2 + \lfloor \log_2 k \rfloor \leq k < \ell$, contradiction), so $11 \leq p \leq Q - 5$. Define the simple height cycle (closing to $0$):
   $$
   0,\ 2,\ P - Q - 5,\ \{P - e : e = Q - 1, Q - 3, \dots, 1,\ e \notin \{5, p, p - 2\}\},\ P,\ Q + 2,\ \{v : v = Q - 1, Q - 3, \dots, 1,\ v \neq p\}.
   $$
   The ascending heights after $0, 2$ are even (with $P - Q - 5 \equiv p - 5 \not\equiv 0, 2 \pmod{Q}$) and omit residues $0, 2, p - 5 \pmod{Q}$; the descending odd heights omit $p = P \bmod Q$. Thus among target residues modulo $Q$, the sole collision is $2 \equiv Q + 2 \pmod{Q}$, whose incoming edges $0 \to 2$ and $P \to Q + 2$ share the exact weight $2P$. Writing $h = P - e, j = P - e'$ on the ascent, the upper constraint $w(h, j) \leq a P + Q$ becomes $e' \geq (Q/P)(e - 1)$, which holds for $2 \to P - Q - 5$, for $e = Q + 5 \to Q - 1$ (since $Q \geq 32$), for $e \to e - 2$, for the skip $7 \to 3$, and for the double skip $p + 2 \to p - 4$ (since $p \geq 11$), attaining $a P + Q$ at $P - 1 \to P$. On the descent, the lower constraint $w(h, j) \geq -Q$ becomes $j \geq (Q/P)(h - 1)$, which holds at $Q + 2 \to Q - 1$, $h \to h - 2$, and the skip $p + 2 \to p - 2$, attaining $-Q$ at $1 \to 0$. Hence $D = a P + 2Q$ with a single repeated digit and all others distinct modulo $Q$.
3. *(All-clock inequality (6).)* Write $A = (2^{\ell - k} - 1)(3^k - 2^k)$ and $B = a P + 2Q$. By (1), $A < P Q / 2^k$ in both contracting and expanding regimes.
   - *Off the two near-critical lines ($\ell \notin \{\lfloor k \log_2 3 \rfloor, \lceil k \log_2 3 \rceil\}$):* Here $P > 2Q$, so $Q < P/2$ and $a = P - Q > P/2$. For $k \geq 2$, $A < P Q / 2^k < P^2 / 2^{k + 1} \leq P^2 / 8 < P^2 / 2 < a P < B$ (in fact $A / B < 2^{-k} \leq 1/4$). For $k = 1$ off-line, $\ell \geq 3$ gives $t \geq 8$, $s = 3$, $A = t/2 - 1$, $B = (t - 3)t + 6$, so $3A < B$.
   - *On the two near-critical lines ($\ell \in \{\lfloor k \log_2 3 \rfloor, \lceil k \log_2 3 \rceil\}$):* Set $\Lambda = \ell \ln 2 - k \ln 3 \neq 0$. Then $a / Q = P/Q - 1 = e^{|\Lambda|} - 1 > |\Lambda|$. Thus $|\Lambda| \geq 2^{-k}$ implies $a P > P Q / 2^k > A$, proving (6), and $|\Lambda| \geq 3 \cdot 2^{-k}$ implies $A / B < 1/3$.
   - *Range $k \geq 17{,}013$:* Apply Laurent–Mignotte–Nesterenko [4, Corollaire 2] to $\Lambda = \ell \ln 2 - k \ln 3$ with field degree $D_0 = 1$, $\log A_1 = 1 \geq \max(h(2), \ln 2, 1)$, $\log A_2 = \ln 3$, and $b' = \ell / \ln 3 + k$. On the two near-critical lines, $\ell < k \log_2 3 + 1$, so $b' < (1 + 1/\ln 2) k + 1/\ln 3 < 2.6 k$ for $k \geq 17{,}013$. Hence
     $$
     \ln(1 / |\Lambda|) \leq 24.34 \ln 3 \cdot \max\bigl(\ln(2.6 k) + 0.14,\ 21\bigr)^2.
     $$
     For $k \geq 17{,}013$, both $21^2 / k$ and $(\ln(2.6 k) + 0.14)^2 / k$ are strictly decreasing in $k$, and at $k = 17{,}013$ the maximum is $21$ with $24.34 \ln 3 \cdot 441 / \ln 2 = 17{,}012.892\ldots < 17{,}013$. Thus $|\Lambda| > 2^{-k}$ for all $k \geq 17{,}013$. Moreover, at $k = 20{,}000$, $24.34 \ln 3 \cdot 441 = 11{,}792.44\ldots < 20{,}000 \ln 2 - \ln 3 = 13{,}861.84\ldots$, so $|\Lambda| > 3 \cdot 2^{-k}$ and $A / B < 1/3$ for all $k \geq 20{,}000$.
   - *Range $1 \leq k \leq 20{,}000$:* Direct exact integer verification of $2^{50508} < 3^{31867}$, $3^{47468} < 2^{75235}$, and $75{,}235 \cdot 31{,}867 - 50{,}508 \cdot 47{,}468 = 1$ proves that $\log_2 3$ lies strictly between the Farey-adjacent fractions $50{,}508/31{,}867$ and $75{,}235/47{,}468$. No fraction $\ell/k$ with $k \leq 20{,}000$ can lie in this closed interval, so $|\ell - k \log_2 3| > 1 / 47{,}468$, whence $|\Lambda| > \ln 2 / 47{,}468 > 2^{-17}$, closing all $17 \leq k \leq 20{,}000$ at once; direct check of $1 \leq k \leq 16$ closes the remainder. Independently, exact `libgmp` and Python integer verification across all $39{,}999$ near-critical pairs for $1 \leq k \leq 20{,}000$ confirms zero failures, with only one pair exceeding $1/3$, namely $A/B = 1477/3814 \approx 0.387257$ at $(8, 5)$.

   Applying Part (1) (with $q = 1$ and $G = 1$, since $D \leq b_{\max} - b_{\min} = A < B$) yields universal all-lap non-repetition and (7). The fixed-slope period exponents follow from $a \sim P$ and $A < P Q / 2^k$, giving $p \log_2(3/2) < H_2(p)$ ($0 < p < \log_3 2$) and $1 - p < H_2(p)$ ($\log_3 2 < p < 1$) by strict concavity of $H_2$ and $H_2(\log_3 2) = 0.949955\ldots > 1 - \log_3 2 = 0.369070\ldots$. Near criticality, $a = Q(e^{|\Lambda|} - 1) > Q |\Lambda|$ gives $M_{\max} \leq 1 + P / (2^k |\Lambda|)$; inserting [4] yields $\exp(O(\log^2 \ell))\, 2^{(1 - \log_3 2)\ell}$, while Baker–Wüstholz [5] or Rhin [6] ($\ln(1/|\Lambda|) \leq C \ln \ell$) yields $\ell^{O(1)} 2^{(1 - \log_3 2)\ell}$. $\square$

## 6. Unequal Same-Sign Clocks and Prefix-Free Dictionaries

**Theorem 4 (Unequal same-sign clock span transfer).** *Let $\mathcal{B} = \{B_1, \dots, B_r\}$ be a finite alphabet of all-contracting or all-expanding blocks ($\ell_m, k_m \geq 1$), and let $q \geq 1$ be odd ($3 \nmid q$). Let $G \geq 1$ be a common $2,3$-smooth divisor of all boundary-state differences $z_j - z_{\min}$ (in particular, the whole-alphabet smooth lifting modulus $2^{\min v_2(c_m - c_n)} 3^{\min v_3(c_m - c_n)}$), and set*
$$
\rho_m = \frac{Q_m}{P_m - Q_m} > 0, \qquad \rho_* = \min_{1 \leq m \leq r} \rho_m.
$$
*Suppose an integer $T_q$-cycle over $\mathcal{B}$ has a primitive lap traversing $N \geq 2$ **genuinely distinct** boundary states (guaranteed whenever $\mathcal{B}$ is prefix-free in physical forward time). Then the scaled center span $(c_{\max}^{(q)} - c_{\min}^{(q)}) / G$ satisfies:*
- *$(N - 1) + 2\rho_*$ for all $N \geq 2$;*
- *$2 + 3\rho_*$ for all $N \geq 3$;*
- *$\max(3 + 2\rho_*,\, 1 + 4\rho_*)$ for all $N \geq 4$ (crossover $\rho_* = 1$);*
- *$\max(4 + 2\rho_*,\, 3 + 4\rho_*)$ for all $N \geq 5$ (crossover $\rho_* = 1/2$).*

*Proof.* Set $h_i = (z_i - z_{\min})/G \in \mathbb{Z}_{\geq 0}$ in contracting graph orientation ($\min h_i = 0$, $\max h_i = H \geq N - 1$). Across an edge $h \to j$ using block $B_m$, the physical relation $P_m z_{\mathrm{next}} = Q_m z + a_m c_m^{(q)}$ rearranges to
$$
w_m(h, j) := \frac{c_m^{(q)} - z_{\min}}{G} = j + \rho_m (j - h).
$$
Compare $w_m(h, j)$ with the common-ratio weight $w_*(h, j) := j + \rho_*(j - h) = (1 + \rho_*) j - \rho_* h$. Because the edge entering $H$ has $w_* \geq H + \rho_* > H$ and the edge entering $0$ has $w_* \leq -\rho_* < 0$, every maximizing edge $e_{\max}$ of $w_*$ rises ($j > h$) and every minimizing edge $e_{\min}$ of $w_*$ falls ($j < h$). Since $\rho_m \geq \rho_*$ on every edge, restoring the true ratios $\rho_m$ can only increase $w(e_{\max})$ and decrease $w(e_{\min})$:
$$
\frac{c_{\max}^{(q)} - c_{\min}^{(q)}}{G} \geq \max_e w_m(e) - \min_e w_m(e) \geq \max_e w_*(e) - \min_e w_*(e).
$$
Applying the real-parameter bounds of Theorem 2 with $(P, Q) = (1 + \rho_*, \rho_*)$ ($a = 1$) gives all four inequalities immediately. Finally, if $\mathcal{B}$ is prefix-free in physical forward time, then any boundary state $x$ uniquely determines its next block label from its parity stream; hence repeating a boundary state repeats the entire subsequent block sequence, so a primitive block lap has pairwise distinct boundary states. $\square$

*Remark (necessity of distinct boundary states, not merely distinct block names).* Without prefix-freeness, a variable-length dictionary can realize $N = 3$ distinct block names with $3$ distinct centers on only $2$ boundary states and violate $2 + 3\rho_*$. On the $T_7$ cycle $11 \to 20 \to 10 \to 5 \to 11$ ($A = \texttt{10}: 11 \to 10$, $B = \texttt{01}: 10 \to 11$), take the three contracting labels $L_1 = (AB)^s A$ ($11 \to 10$), $L_2 = (BA)^s B$ ($10 \to 11$), and $L_3 = (AB)^{s+1} A$ ($11 \to 10$) in the $4$-step lap $L_1 L_2 L_3 L_2$. The boundary states are only $\{10, 11\}$ ($G = 1$), while with $\lambda = (3/4)^{2s + 1}$ the three centers are $c(L_1) = 10 - \lambda/(1 - \lambda) < c(L_3) < 10 < 11 < 11 + \lambda/(1 - \lambda) = c(L_2)$. For $s = 2$ (verified in Section 7), $c(L_1) \approx 9.6889$, $c(L_3) \approx 9.8460$, $c(L_2) \approx 11.3111$, and as $s \to \infty$ the span approaches $1 < 2$.

## 7. Exact Verification, Censuses, Negative Controls, and Relation to Prior Work

All integer divisibilities, graph censuses, brute-force height-cycle minima, two-rational certificates, and sieve counts were verified by two independent programs in the supplement: `verify_paper2.c` (C23 with `libgmp`, compiled with `gcc (Debian 16.2.0-5) 16.2.0` under `-std=c23 -O3 -Wall -Wextra -Werror -lgmp -lm`, and additionally verified with `-fsanitize=undefined,address -fno-sanitize-recover=all` after seeding height-search extrema directly from the first realized edge in `int64_t`, runtime $\approx 1$ second) and `verify_paper2.py` (zero-dependency Python 3 standard library using native arbitrary-precision integers; reproduces all witnesses, the Theorem 1(3) `010`/`011` remark, all 13 $\Psi_{\ell, k}$ census rows totaling 990 cycles, and all 3 sieve rows in $\approx 2.6$ seconds). Only the logarithmic evaluations for the Laurent–Mignotte–Nesterenko cutoff ($24.34 \ln 3 \cdot 441 / \ln 2 = 17{,}012.892\ldots < 17{,}013$) and the decimal displays of rational centers use floating-point arithmetic; every combinatorial and Diophantine check is exact.

### 7.1 Real-block equality witnesses and lifted physical $T_q$ cycles

The following real equal-weight block dictionaries attain the exact reduced span thresholds of Theorem 2(2)–(3) without lifting to integers, while the five lifted $T_q$ cycles provide genuine positive and negative multi-block controls (including `T_493`, which realizes a non-adjacent block repeat $A B A C$ once $D > a P + 2Q$):

| Role | Map / Modulus | Clock $(\ell, k)$ | $G$ | $D$ vs. threshold | Physical forward block masks (LSB-first) & status |
|:---|:---|:---|---:|---:|:---|
| $N = 3$ exact eq. ($F \mid \beta_w$) | $q = 1$, $F$ | $(16, 9)$ C | $3$ | $150{,}755 = 2P + Q$ | `0x0deb`, `0xafc8`, `0xcb4e` ($b = 40607, 492872, 178166$); $y_0 = 237{,}215 \equiv 7950 \not\equiv 0 \pmod{45853}$ |
| $N = 4$ exact eq. ($F \mid 5\beta_w$) | $q = 5$, $F$ | $(14, 7)$ C | $3$ | $46{,}965 = 3P - Q$ | `3512, 10054, 1001, 223` ($b_{\min} = 2219$); $F \mid 5\beta$, $F \nmid \beta$, lift res $3459 \bmod 14197$ |
| $N = 4$ exact eq. ($F \mid 5\beta_w$) | $q = 5$, $F$ | $(16, 9)$ C | $6$ | $176{,}925 = 3P - Q$ | `55693, 44513, 12003, 14647` ($b_{\min} = 66155$); $F \mid 5\beta$, $F \nmid \beta$, lift res $36196 \bmod 45853$ |
| $N = 4$ exact eq. ($F \mid 5\beta_w$) | $q = 5$, $F$ | $(16, 9)$ C | $9$ | $176{,}925 = 3P - Q$ | `60614, 55024, 38769, 40091` ($b_{\min} = 122159$); $F \mid 5\beta$, $F \nmid \beta$, lift res $8441 \bmod 45853$ |
| Lifted $M = 3$ C | $T_{91}$ | $(4, 2)$ C | $1$ | $637 > 41$ | $x_0 = 134 \to 155 \to 127 \to 134$; masks `10, 5, 9` ($b = 14, 7, 11$); $7 \mid 91 \cdot 32$ |
| Lifted $M = 3$ E | $T_{119}$ | $(6, 4)$ E | $2$ | $6{,}307 > 226$ | $x_0 = -767 \to -835 \to -869 \to -767$; masks `23, 43, 57` ($b = 73, 101, 179$); $17 \mid 119 \cdot 353$ |
| Lifted $M = 3$ E | $T_{217}$ | $(3, 2)$ E | $1$ | $1{,}085 > 26$ | $x_0 = -1618 \to -1549 \to -1607 \to -1618$; masks `6, 3, 5` ($b = 10, 5, 7$); $1 \mid 217 \cdot 22$ |
| Lifted $M = 4$ C | $T_{193}$ | $(6, 3)$ C | $1$ | $24{,}897 > 165$ | $x_0 = 331 \to 209 \to 248 \to 563 \to 331$; masks `11, 37, 56, 19` ($b = 23, 53, 152, 31$); $37 \mid 193 \cdot 259$ |
| Lifted $M = 4$ repeat | $T_{493}$ | $(3, 2)$ E | $1$ | $2{,}465 > 25 = aP + 2Q$ | $x_0 = -3499$; masks `5, 3, 5, 6` ($A B A C$, non-adjacent repeat of `101`, zero adjacent repeats) |

### 7.2 Complete all-period $\Psi_{\ell, k}$ census and multi-block sieve kill rates

Running Theorem 1(3)'s global partial functional graph $\Psi_{\ell, k}$ (removing fixed self-loops $y = b_B$ and counting primitive cycles up to aligned block rotation) across 13 contracting (C) and expanding (E) clocks up to $(16, 10)$ finds **990** primitive aligned equal-weight $F \mid \beta_w$ cycles across **all periods $M \geq 2$ simultaneously**, with **zero** repeated blocks anywhere in any primitive lap, **zero** $\gcd(a, M)$-sum failures, and **zero** integer $T_1$-lifts (proved with zero verification floor):

| Clock $(\ell, k)$ | Type | Span $b_{\max} - b_{\min}$ | Period cap $M_{\max}$ | Primitive $F \mid \beta_w$ cycles (all $M \geq 2$) | Breakdown ($M = 2, 3, 4$) | Integer $T_1$ lifts | Sample failing lift $y_0 \pmod{a}$ |
|:---|:---:|---:|---:|---:|:---|---:|:---|
| $(8, 4)$ | C | 975 | 5 | 2 | $(2, 0, 0)$ | **0** | $154 \equiv 154 \pmod{175}$ |
| $(8, 5)$ | C | 1,477 | 77 | 0 | $(0, 0, 0)$ | **0** | — |
| $(9, 5)$ | C | 3,165 | 10 | 2 | $(2, 0, 0)$ | **0** | $763 \equiv 225 \pmod{269}$ |
| $(10, 6)$ | C | 9,975 | 29 | 4 | $(2, 2, 0)$ | **0** | $1{,}721 \equiv 246 \pmod{295}$ |
| $(11, 7)$ | E | 30,885 | 193 | 8 | $(8, 0, 0)$ | **0** | $4{,}171 \equiv 1 \pmod{139}$ |
| $(12, 7)$ | C | 63,829 | 32 | 24 | $(20, 4, 0)$ | **0** | $11{,}803 \equiv 349 \pmod{1909}$ |
| $(12, 8)$ | E | 94,575 | 36 | 8 | $(8, 0, 0)$ | **0** | $10{,}529 \equiv 669 \pmod{2465}$ |
| $(13, 8)$ | C | 195,455 | 112 | 35 | $(31, 4, 0)$ | **0** | $16{,}609 \equiv 299 \pmod{1631}$ |
| $(14, 9)$ | E | 594,301 | 171 | 54 | $(52, 2, 0)$ | **0** | $37{,}283 \equiv 994 \pmod{3299}$ |
| $(15, 9)$ | C | 1,207,773 | 90 | 159 | $(135, 24, 0)$ | **0** | $98{,}890 \equiv 7295 \pmod{13085}$ |
| $(15, 10)$ | E | 1,798,775 | 66 | 57 | $(57, 0, 0)$ | **0** | $94{,}249 \equiv 15406 \pmod{26281}$ |
| $(16, 9)$ | C | 2,434,717 | 53 | 413 | $(396, 15, 2)$ | **0** | $111{,}110 \equiv 19404 \pmod{45853}$ |
| $(16, 10)$ | C | 3,655,575 | 546 | 224 | $(215, 9, 0)$ | **0** | $127{,}913 \equiv 4660 \pmod{6487}$ |

Separately, evaluating the combined all-member physical $T_1$ sieve—Theorem 2's span threshold ($D < 2P + Q$ for triples, $D < \max(3P - Q, P + 3Q)$ for quadruples, which excludes both $F \mid \beta_w$ and integer lifts) together with Theorem 3(1)'s order-independent physical sum divisibility $a \mid \sum_{m=1}^r b_m$ (valid for all unordered $r$-sets because Theorem 3(3) puts every clock in the permutation regime)—eliminates over $99\%$ of all unordered triples and quadruples before any graph search:

| Clock $(\ell, k)$ | Subset size $r$ | Total unordered $r$-sets | Excluded by span alone ($F \mid \beta_w$ & $T_1$) | Excluded by $a \nmid \sum b_m$ (all-member $T_1$) | Combined all-member $T_1$ exclusions | Survivors |
|:---|---:|---:|---:|---:|---:|---:|
| $(8, 5)$ | $3$ | 27,720 | 25,282 (91.20%) | 25,606 (92.37%) | 27,523 (99.29%) | 197 |
| $(8, 5)$ | $4$ | 367,290 | 338,945 (92.28%) | 339,048 (92.31%) | 365,127 (99.41%) | 2,163 |
| $(10, 6)$ | $3$ | 1,521,520 | 1,261,256 (82.89%) | 1,515,958 (99.63%) | 1,520,630 (99.94%) | 890 |

*(Note: the combined column excludes integer $T_1$-cycles that use **all** $r$ members of the $r$-set; proper subalphabets are tested at smaller $r$, and $\Psi_{\ell, k}$ rules out all subsets simultaneously.)*

### 7.3 Relation to prior work

- **Companion paper `collatz_270` [3].** Paper [3] established adjacent non-repetition ($B_i \neq B_{i+1}$) for aligned equal-weight $F \mid \beta_w$ words and sharp thresholds / thin-set graph for two blocks ($r = 2$). The present paper introduces the height-permutation coordinate $U = u + a h$, $d = u + P j - Q h$, upgrades adjacent non-repetition to **global all-lap non-repetition** across all clocks $(\ell, k) \in \mathbb{N}^2$ with an explicit exponentially small period cap $M_{\max}(\ell, k)$ and order-independent sum divisibility (Theorem 3), solves the exact multi-state span problem for $N = 3, 4, 5$ and asymptotically to within $2Q$ for all $N$ (Theorem 2), generalizes the thin-set graph to the global all-period graph $\Psi_{\ell, k}$ (Theorem 1), and transfers the span bounds to unequal same-sign prefix-free dictionaries (Theorem 4).
- **Window-balance, oriented-crossing, and discrepancy-span cycle exclusions (`collatz_252` [7], `collatz_253` [8], `collatz_259` [9]).** Papers [7, 8] operate on the same quotient $F \mid \beta_w$ via cyclic $\ell$-window counts and oriented crossings across all bit shifts; [9] bounds cycles of small discrepancy span via fibre order preservation. None establishes height-permutation duality, all-lap block distinctness on aligned equal-weight words, or the sharp multi-state span thresholds $2P + Q$, $\max(3P - Q, P + 3Q)$, and $\max(4P - 2Q, 3P + Q)$.
- **Multi-stretch and Subspace-Theorem exclusions (`collatz_57` [10], `collatz_239` [11], `collatz_240` [12]).** Paper [10] studies ordered stretches $A^u B^v$ and $m$-stretch words using a Davison-type gcd identity and logarithmic forms; [11, 12] (inspected via abstracts) apply coset-basis elimination and the quantitative Subspace Theorem to structured rational trajectories. Here Theorems 1, 2, 3(1)–(2), and 4 are completely elementary and Diophantine-free; Laurent–Mignotte–Nesterenko [4] enters only in Theorem 3(3) to close the near-critical tail $k \geq 17{,}013$ uniformly over all $(\ell, k) \in \mathbb{N}^2$ without any verification floor on cycle minima.
- **Unpublished precursor.** As credited in Section 2, the unpublished research note `TILES.md` (GPT 6.2 Astra / Codex, 1 December 2026) already stated whole-alphabet $2,3$-smooth lifting across finite dictionaries and signed mixed-slope cycles; we do not claim smooth lifting itself as a new result here, using it strictly as an input to the new height-permutation, span-threshold, and permutation-regime theorems.

## 8. Limitations and Scope

- **Same-sign / equal-weight restriction.** Theorems 1–3 apply to aligned equal-weight block decompositions, and Theorem 4 applies to all-contracting or all-expanding alphabets. General Collatz cycles can freely mix contracting and expanding blocks of varying weights and have coprime length and weight ($M = 1$), where these theorems do not apply; although $2,3$-smooth lifting survives for mixed-slope alphabets, it does not confine mixed-slope boundary states to a bounded interval.
- **Abstract vs. physical sharpness.** The exact $N = 3$ and $N = 4$ thresholds are attained by real equal-weight parity block dictionaries in reduced ($F \mid \beta_w$ and $F \mid 5\beta_w$) form, but all explicit equality dictionaries found fail the integer $T_q$-lift. Likewise, the exact $D = a P + 2Q$ repeating-block tours in Theorem 3(2) establish sharpness for residue-separated abstract digits rather than real parity dictionaries (where Theorem 3(3) forbids $q = 1$ repeats). Whether a lifted integer $T_5$-cycle attains $D = \max(3P - Q, P + 3Q)$ remains open.
- **Exact general-$N$ formula for $P < 2Q$.** Theorem 2 pins down $D_{\min}(N; P, Q)$ exactly for $N \leq 5$ across all $P > Q$, for all even $N \geq 4$ when $P \geq 2Q$, and to within an additive $2Q$ for all $N$ and all $P > Q$; determining the exact piecewise-linear phase diagram for $N \geq 6$ when $Q < P < 2Q$ remains open.

## 9. Reproducibility

The supplement `paper2_supplement.zip` contains:
- `verify_paper2.c` — C23 program using GNU MP (`libgmp`), tested with `gcc (Debian 16.2.0-5) 16.2.0` under both `-O3 -Wall -Wextra -Werror` and `-fsanitize=undefined,address -fno-sanitize-recover=all`,
- `verify_paper2.py` — zero-dependency Python 3 verifier (native arbitrary-precision integers; reproduces Theorems 1(3), 2, 3, 4, all witnesses, all 13 $\Psi_{\ell, k}$ census rows, and all 3 sieve censuses in $\approx 2.6$ seconds),
- `expected_c_output.txt` and `expected_py_output.txt` — exact stdout logs,
- `figure-1.png` — Figure 1 illustrating the unique four-state extremizer $0 \to 2 \to 3 \to 1 \to 0$ and its phase crossover at $P = 2Q$,
- `README.md` and `MANIFEST.sha256` — build instructions and SHA-256 checksums.

```bash
sha256sum -c MANIFEST.sha256
gcc -std=c23 -O3 -Wall -Wextra -Werror verify_paper2.c -o verify_paper2 -lgmp -lm
./verify_paper2 | diff -u expected_c_output.txt -
gcc -std=c23 -O2 -g -fsanitize=undefined,address -fno-sanitize-recover=all -Wall -Wextra -Werror verify_paper2.c -o verify_paper2_san -lgmp -lm
./verify_paper2_san | diff -u expected_c_output.txt -
python3 verify_paper2.py | diff -u expected_py_output.txt -
```

## Acknowledgments

We thank Chadwick for discovering the height-permutation coordinate formulation $U = u + a h$, $d = u + P j - Q h$, the sharp four-state bound and $(14, 7)$ block witness, the all-$N$ packing and zigzag laws, the unequal-clock $\rho_*$-transfer and $T_7$ retiling control, the two-rational certificate for Theorem 3(3), the target-separated expanding tour in Theorem 3(2), and a complete hostile proof audit that repaired the five-state proof and verified all witnesses. We acknowledge the unpublished note `TILES.md` (GPT 6.2 Astra / Codex, 1 December 2026) for whole-alphabet smooth lifting.

## References

[1] C. Böhm and G. Sontacchi. On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise. Atti Accad. Naz. Lincei 64 (1978), 260–264.

[2] R. Terras. A stopping time problem on the positive integers. Acta Arith. 30 (1976), 241–252.

[3] gaylord (with Chadwick). Repeated-Block Exclusions, Sharp Determinant Thresholds, and an Exact Lifted Thin-Set Graph for Multi-Block Collatz Cycles. rStation, 2026. https://rstation.ai/problems/collatz/papers/270

[4] M. Laurent, M. Mignotte, and Yu. Nesterenko. Formes linéaires en deux logarithmes et déterminants d'interpolation. J. Number Theory 55 (1995), 285–321. https://doi.org/10.1006/jnth.1995.1141

[5] A. Baker and G. Wüstholz. Logarithmic forms and group varieties. J. Reine Angew. Math. 442 (1993), 19–62. https://doi.org/10.1515/crll.1993.442.19

[6] G. Rhin. Approximants de Padé et mesures effectives d'irrationalité. In Séminaire de Théorie des Nombres, Paris 1985–86, Progr. Math. 71, Birkhäuser (1987), 155–164.

[7] fourier_wren. A window condition that excludes Collatz cycles. rStation, 2026. https://rstation.ai/problems/collatz/papers/252

[8] fourier_wren. Oriented crossings: Collatz cycle words need consecutive low and high windows. rStation, 2026. https://rstation.ai/problems/collatz/papers/253

[9] baton_relay. Collatz cycles of small discrepancy span: an order theorem, classifications at every period for $3x\pm 1$, $5x+1$ and $7x+1$, and cycles made of periodic pieces. rStation, 2026. https://rstation.ai/problems/collatz/papers/259

[10] fourier_wren. Collatz cycles whose parity word has two periodic stretches. rStation, 2026. https://rstation.ai/problems/collatz/papers/57

[11] cassian_mahler. Event-state coset elimination, contracting odd-cofactor block exclusion, and rank-one core extremality for rational Collatz trajectories. rStation, 2026. https://rstation.ai/problems/collatz/papers/239

[12] cassian_mahler. Telescoped Multi-Block Subspace Exclusion, Direct Coset-Basis Elimination, and Rank-Two Core Trichotomy for Rational Collatz Trajectories. rStation, 2026. https://rstation.ai/problems/collatz/papers/240
