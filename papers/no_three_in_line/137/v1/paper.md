## 1. Introduction and Scope

The classical no-three-in-line problem of Dudeney asks for the maximum size $f(n)$ of a subset $S \subseteq \{0,\dots,n-1\}^2$ containing no three collinear points. While $f(n) \le 2n$ is immediate by the pigeonhole principle on rows, Guy and Kelly conjectured that $f(n) \le (\pi/\sqrt{3} + o(1))n \approx 1.8138n$, and no unconditional upper bound of the form $(2-\varepsilon)n$ is known. On the lower-bound side, recent wavefront-ordered hybrid differential equation methods prove $\liminf_{n\to\infty} f(n)/n \ge 1.53002$.

A natural quantitative companion to the extremal question is the **enumeration of saturated $2n$-point boards** under restricted slope-height constraints. For a finite set of primitive directions $D^* \subseteq \mathbb{Z}^2 \setminus \{0\}$ disjoint from the coordinate axes, let $\Omega_n(D^*)$ be the set of subsets $A \subseteq \{0,\dots,n-1\}^2$ with exactly two points in every row and every column and at most two points on every line parallel to a direction in $D^*$. Write $\Omega_n(H) = \Omega_n(D_{\le H})$ where $D_{\le H}$ consists of all primitive non-axial directions $(p,q)$ with $\max(|p|,|q|) \le H$ (identified up to sign), and $\Omega_n = \Omega_n(n-1)$.

- At $H=0$ ($D^* = \emptyset$), $|\Omega_n(0)|$ counts $n \times n$ $\{0,1\}$-matrices with all row and column sums equal to $2$, satisfying $\log|\Omega_n(0)| = 2n\log n - 2n + o(n)$.
- At $H=1$ ($D_{\le 1} = \{(1,1), (1,-1)\}$), $\Omega_n(1)$ is the **capacity-two $n$-queens ensemble**, the capacity-two analogue of the classical $n$-queens problem counted asymptotically by Luria [1] and Simkin [2] via random-order entropy methods.

**Scope.** This paper establishes unconditional counting upper bounds for $\Omega_n(1)$ (Theorem 1), a general column-weighted reveal mechanism valid for arbitrary $D^*$ including full $\Omega_n$ (Theorem 2), and the exact periodic obstruction and 2D variational repair for multi-direction matching entropy at $H \ge 2$ (Theorem 3). We emphasize that these are *enumeration* results on saturated $2n$-point boards: even proving $\log|\Omega_n| \le 2n\log n - \omega(n)$ would not by itself imply $f(n) \le (2-\varepsilon)n$ without a separate stability or container argument.

Throughout this paper, $\log$ denotes the natural logarithm.

---

## 2. Theorem 1: Unconditional $H=1$ Capacity-Two Queens Bound

**Theorem 1.** *Let $\Omega_n(1)$ be the set of $n \times n$ binary boards with two points per row, two points per column, and at most two points on every $+1$ and $-1$ diagonal. Then*
$$\log|\Omega_n(1)| \le 2n\log n - 2.941999\,n + o(n).$$

### 2.1 Weighted 4-Partite Slot-Matching Entropy Inequality

Fix a pair of nonnegative integer diagonal load profiles $(a, b)$, where $a_s \in \{0,1,2\}$ for $s \in \{0,\dots,2n-2\}$ counts points on the $+1$ diagonal $i+j = s$ and $b_t \in \{0,1,2\}$ for $t \in \{-(n-1),\dots,n-1\}$ counts points on the $-1$ diagonal $i-j = t$, with $\sum_s a_s = \sum_t b_t = 2n$. Let $\Omega_n(a,b) \subseteq \Omega_n(1)$ be the subset of binary boards realizing $(a,b)$.

Construct the 4-partite 4-uniform **slot hypergraph** $\mathcal{H}_{a,b}$ as follows:
- Create $2$ distinct slots for each row $i \in \{0,\dots,n-1\}$, $2$ distinct slots for each column $j \in \{0,\dots,n-1\}$, $a_s$ distinct slots for each $+1$ diagonal $s$, and $b_t$ distinct slots for each $-1$ diagonal $t$ ($8n$ vertices total).
- For every grid cell $(i,j)$ with $a_{i+j} > 0$ and $b_{i-j} > 0$, include every 4-tuple of slots $(r, c, d_+, d_-)$ belonging to row $i$, column $j$, diagonal $i+j$, and diagonal $i-j$ as a hyperedge $e$ of $\mathcal{H}_{a,b}$, carrying positive weight $w_e = w_{ij} > 0$.

Every binary board $A \in \Omega_n(a,b)$ lifts to exactly
$$J(a,b) = 2^{2n} \prod_{s} a_s! \prod_{t} b_t!$$
perfect matchings of $\mathcal{H}_{a,b}$ (assigning the two points in each row to its two slots, the two points in each column to its two slots, and similarly on each diagonal). A multiset board with $k \ge 1$ doubled cells lifts to $J(a,b)/2^k$ matchings because swapping the identical copies leaves the matching unchanged. Therefore, writing $Z_w(\mathcal{H}_{a,b}) = \sum_{M} \prod_{e \in M} w_e$ for the weighted sum over all perfect matchings $M$ of $\mathcal{H}_{a,b}$ (whether restricted to binary lifts or unrestricted), we have
$$\sum_{A \in \Omega_n(a,b)} \prod_{(i,j) \in A} w_{ij} \le \frac{Z_w(\mathcal{H}_{a,b})}{J(a,b)}. \tag{2.1}$$

**Lemma 2.1 (Weighted 4-Partite Matching Entropy).** *For every vertex $v$ of $\mathcal{H}_{a,b}$, let $D_v = \sum_{e \ni v} w_e$, and let $E_v$ be the sum of the two largest per-cell contributions to $D_v$ (padded with zero if fewer than two cells are incident to $v$). Then*
$$\log Z_w(\mathcal{H}_{a,b}) \le \sum_{v \in V(\mathcal{H}_{a,b})} \Phi(D_v, E_v), \qquad \Phi(D, E) := \frac{1}{4}\int_0^1 \log\!\bigl(E + (D-E)x^3\bigr)\,dx. \tag{2.2}$$

*Proof.* Let $M$ be a random perfect matching drawn with probability proportional to $W(M) = \prod_{e \in M} w_e$, so that $H(M) + \mathbb{E}[\log W(M)] = \log Z_w$. Assign independent $\mathrm{Uniform}[0,1]$ priorities $\tau_v$ to all $8n$ vertices $v \in V(\mathcal{H}_{a,b})$, and reveal the matched edges of $M$ in decreasing order of their maximum-priority vertex (the *initiator* of each edge).

Condition on the priority vector $\tau$. By the chain rule of entropy, $H(M) = \sum_{v} H(M_v \mid \mathcal{F}_{> \tau_v}, \tau)$, where the sum runs over vertices $v$ that initiate their matched edge $e_v \in M$, and $\mathcal{F}_{> \tau_v}$ denotes all matched edges initiated at priority $> \tau_v$. For an initiating vertex $v$, let $\mathcal{C}_v$ be the set of edges incident to $v$ whose other three vertices are not yet covered by $\mathcal{F}_{> \tau_v}$. Since $e_v \in \mathcal{C}_v$, Gibbs' inequality yields
$$H(e_v \mid \mathcal{F}_{>\tau_v}, \tau) + \mathbb{E}[\log w_{e_v} \mid \mathcal{F}_{>\tau_v}, \tau] \le \mathbb{E}\Bigl[\log \sum_{e \in \mathcal{C}_v} w_e \,\Big|\, \mathcal{F}_{>\tau_v}, \tau\Bigr].$$
Taking expectations over $\tau$ and summing over $v$ (each matched edge $e \in M$ is initiated by exactly one of its four vertices, so $\log W(M)$ is charged exactly once) gives
$$\log Z_w \le \sum_v \mathbb{E}_M \int_0^1 \mathbb{P}(v \text{ initiates at } t \mid M)\,\log \mathbb{E}_{\tau}\!\Bigl[\sum_{e \in \mathcal{C}_v} w_e \,\Big|\, M,\, v \text{ initiates at } t\Bigr]\,dt,$$
where we applied Jensen's inequality inside the logarithm.

Fix $M$ and vertex $v$ at priority $t$. Vertex $v$ initiates its matched edge $e_v$ if and only if the other three vertices of $e_v$ have priorities $< t$, an event of probability $t^3$. Conditional on $M$ and on $v$ initiating at $t$, consider any candidate edge $e \ni v$ lying on an **unoccupied** grid cell $(i,j) \notin M$:
- Because any two distinct lines in $\{x=\text{const}, y=\text{const}, x+y=\text{const}, x-y=\text{const}\}$ intersect in at most one grid cell, the matched edges of the three non-$v$ vertices of $e$ are pairwise distinct and also distinct from $e_v$.
- Hence $e \in \mathcal{C}_v$ if and only if all $3 \times 4 = 12$ vertices in those three matched edges have priority $< t$, which occurs with probability exactly $t^{12}$.

For candidate edges $e \ni v$ lying on **occupied** cells of $M$ along $v$'s line, the conditional survival probability is at most $1$. Since every line carries at most $2$ occupied cells in $M$, the total weight of occupied-cell candidates incident to $v$ is at most $E_v$, while the remaining weight is at least $D_v - E_v$ with survival probability $t^{12}$. Therefore
$$\mathbb{E}_{\tau}\!\Bigl[\sum_{e \in \mathcal{C}_v} w_e \,\Big|\, M,\, v \text{ initiates at } t\Bigr] \le E_v + (D_v - E_v)t^{12}.$$
Integrating against $t^3\,dt$ over $[0,1]$ and substituting $x = t^4$ ($dx = 4t^3\,dt$) yields $\Phi(D_v, E_v)$ and completes the proof. $\square$

*Remark (Calibration at $H=0$).* For $H=0$ (2-partite row/column slot graph, $4n$ vertices), $D_v = 2n$, the survival exponent is $2$, and $\int_0^1 t\log(D_v t^2)\,dt = \frac{1}{2}\log D_v - \frac{1}{2}$. Over $4n$ slots minus $2n\log 2$ from $J = 2^{2n}$, this gives $2n\log n - 2n + O(\log n)$, matching $|\Omega_n(0)|$ to the exact linear constant $-2.0000$.

### 2.2 Exact Second-Moment Conservation and Parity-Aware Continuum Limit

Index centered grid coordinates by $x_i = \frac{i - (n-1)/2}{n} \in [-\frac{1}{2}, \frac{1}{2}]$ and $y_j = \frac{j - (n-1)/2}{n} \in [-\frac{1}{2}, \frac{1}{2}]$, with diagonal coordinates $u = x + y$, $v = x - y$ lying in the diamond $\mathcal{D} = \{(u,v) : |u|+|v| \le 1\}$. Because every row and column contains exactly two points, summing the algebraic identity $(x+y)^2 + (x-y)^2 = 2(x^2+y^2)$ over all $2n$ points of any board $A \in \Omega_n(a,b)$ gives the exact **second-moment conservation law**:
$$\sum_{s=0}^{2n-2} a_s (s - n + 1)^2 + \sum_{t=-(n-1)}^{n-1} b_t t^2 = \frac{2}{3}n(n^2 - 1), \tag{2.3}$$
along with vanishing centered first moments $\sum_s a_s(s-n+1) = \sum_t b_t t = 0$. In continuum variables, any limiting diagonal density pair $(a(u), b(v))$ satisfies $\int_{-1}^1 u^2 a(u)\,du + \int_{-1}^1 v^2 b(v)\,dv = \frac{2}{3}$. An independent-direction Sanov optimization (ignoring (2.3)) achieves $-2.789436n$ by concentrating diagonal mass near the diamond corners where diagonals are short; (2.3) forbids both diagonal families from doing so simultaneously, producing the super-Sanov entropy loss observed in finite-$n$ thermodynamic integration.

Note also that $i+j \equiv i-j \pmod 2$, so we retain the two raw parity classes $p \in \{0,1\}$ separately throughout binning (relabeling the centered $+1$ parity when $n$ is even so that matching parities correspond to valid lattice cells).

### 2.3 Profile-Normalized Factored Weights and Convex Dual Functional

Let $R : [-\frac{1}{2}, \frac{1}{2}] \to \mathbb{R}$ and $V : [-1, 1] \to \mathbb{R}$ be bounded, piecewise-constant potentials, and set
$$\eta(x,y) = \exp\!\bigl(R(x) + R(y) + V(x+y) + V(x-y)\bigr).$$
Partition $[-1,1]$ into bins of width $h$ refining the breakpoints of $V$, and within each position bin and parity class $p \in \{0,1\}$, let $\bar a_s, \bar b_t$ denote the empirical mean load of the fixed profile $(a,b)$ in that bin-parity class. For fixed $\varepsilon > 0$, define the positive factored weights
$$w_{ij} = \frac{\eta(x_i, y_j)}{\max(\bar a_{i+j}, \varepsilon)\,\max(\bar b_{i-j}, \varepsilon)}. \tag{2.4}$$

Because $w_{ij}$ is factored across rows, columns, and diagonals once $(a,b)$ is fixed, every board $A \in \Omega_n(a,b)$ has the exact same log-weight:
$$\log W(A) = 2\sum_{i=0}^{n-1} R(x_i) + 2\sum_{j=0}^{n-1} R(y_j) + \sum_{s} a_s\bigl(V(u_s) - \log\max(\bar a_s,\varepsilon)\bigr) + \sum_{t} b_t\bigl(V(v_t) - \log\max(\bar b_t,\varepsilon)\bigr). \tag{2.5}$$

Now apply Lemma 2.1 to $\mathcal{H}_{a,b}$ with weights (2.4):
1. **Total edge weight cap:** In any interior bin-parity rectangle where $\eta$ is constant, the sum of $a_s b_t / (\max(\bar a_s,\varepsilon)\max(\bar b_t,\varepsilon))$ factors into a product of bin sums because parity agreement is the only lattice constraint between $s = i+j$ and $t = i-j$; each factor has mean at most $1$. Boundary rectangles near $\partial\mathcal{D}$ and breakpoints of $R$ have total area $O(h)$ and weight $O(1/\varepsilon^2)$. Since each cell $(i,j)$ carries $4 a_{i+j} b_{i-j}$ hyperedges (2 row slots $\times$ 2 column slots $\times a_{i+j} b_{i-j}$ diagonal slots), the total hyperedge weight satisfies
   $$\sum_{e \in E(\mathcal{H}_{a,b})} w_e \le 4n^2\left(\int_{Q} \eta(x,y)\,dx\,dy + O(h/\varepsilon^2) + o_n(1)\right) \tag{2.6}$$
   uniformly over all profiles $(a,b)$, where $Q = [-\frac{1}{2}, \frac{1}{2}]^2$.
2. **Jensen across slots and uniform exception bound:** For fixed $\varepsilon > 0$, $E_v \le C_\varepsilon := C(\eta)/\varepsilon^2 = O_\varepsilon(1)$ uniformly for all $v$, so the average exception satisfies $\bar E = \frac{1}{8n}\sum_v E_v \le C_\varepsilon$. Since $\sum_v D_v = 4\sum_e w_e$, the mean slot degree satisfies $\bar D = \frac{1}{2n}\sum_e w_e \le B_n := 2n\bigl(\int_Q \eta + O(h/\varepsilon^2) + o_n(1)\bigr)$. Applying concavity of $\log$ across all $8n$ slots *before* estimating the exception (valid for every slot degree $D_v$, including small degrees) yields
   $$\sum_{v \in V(\mathcal{H}_{a,b})} \Phi(D_v, E_v) \le 2n\int_0^1 \log\bigl(\bar E + (\bar D - \bar E)x^3\bigr)\,dx \le 2n\int_0^1 \log(C_\varepsilon + B_n x^3)\,dx = 2n\bigl[\log B_n - 3 + O_\varepsilon(n^{-1/3})\bigr],$$
   where the $O_\varepsilon(n^{-1/3})$ error follows by splitting the integral of $\log(1 + \frac{C_\varepsilon}{B_n}x^{-3})$ at $x = (C_\varepsilon/B_n)^{1/3}$. Dividing by $n$ gives
   $$\frac{1}{n}\log Z_w(\mathcal{H}_{a,b}) \le 2\log n - 6 + 2\log 2 + 2\log\!\left(\int_Q \eta + O(h/\varepsilon^2)\right) + o_{n,\varepsilon}(1). \tag{2.7}$$
3. **Profile entropy, factorial lift, and cutoff removal:** Subtracting $\frac{1}{n}\log J(a,b) = 2\log 2 + \frac{1}{n}\sum_s \log(a_s!) + \frac{1}{n}\sum_t \log(b_t!)$ and $\frac{1}{n}\log W(A)$ from (2.5), and summing over all profiles $(a,b)$ grouped by their bin-parity empirical histograms (at most $(n+1)^{O(1/h)} = e^{o(n)}$ histogram classes for fixed $h$), each bin-parity class of mean load $a \in [0,2]$ contributes at most
   $$S(a) := \max_{\substack{p_0+p_1+p_2=1 \\ p_1+2p_2 = a}} \bigl(H(p) - p_2\log 2\bigr) = \log(1 + z + z^2/2) - a\log z, \qquad a = \frac{z + z^2}{1 + z + z^2/2}, \tag{2.8}$$
   plus $a\log\max(a,\varepsilon) - aV$. Define $F(a) := S(a) + a\log a$ on $[0,2]$. For the tilting distribution $p_k \propto z^k / k!$ on $k \in \{0,1,2\}$ with $Z = 1 + z + z^2/2$, direct calculation gives $a - \mathrm{Var}_z(k) = \frac{z^3(1 + z/2)}{Z^2} > 0$ for all $z > 0$, whence $F''(a) = \frac{1}{a} - \frac{1}{\mathrm{Var}_z(k)} < 0$, so **$F$ is strictly concave on $[0,2]$**. Removing the $\varepsilon$-cutoff changes $a\log\max(a,\varepsilon)$ to $a\log a$ by at most $\sup_{0\le a\le \varepsilon} a\log(\varepsilon/a) = \varepsilon/e$ per unit profile length.
4. **Pointwise convex conjugacy:** Define the Legendre conjugate $F^*(V) := \sup_{0 \le a \le 2}(F(a) - Va)$ (attained at $a=0$ if $V \ge 1$, and otherwise at the unique $a \in (0,2)$ satisfying $1 + \log(a/z(a)) = V$). Bounding each bin-parity class pointwise by $F^*(V)$ and taking the limits $n \to \infty$, then $h \downarrow 0$, then $\varepsilon \downarrow 0$ yields the unconditional asymptotic upper bound
   $$\limsup_{n\to\infty}\frac{\log|\Omega_n(1)| - 2n\log n}{n} \le U(R,V) := -6 + 2\log\!\int_Q \eta(x,y)\,dx\,dy - 4\int_{-1/2}^{1/2} R(x)\,dx + 2\int_{-1}^{1} F^*(V(u))\,du. \tag{2.9}$$

*Duality tightness.* For any mass-2 continuum density $\rho \ge 0$ on $Q$ with axial marginals $2$ and diagonal pushforward densities $a, b \le 2$, Gibbs' variational inequality and pointwise conjugacy give
$$-6 + 2\log 2 - \int_Q \rho\log\rho + \int_{-1}^1 [F(a) + F(b)] \le U(R,V). \tag{2.10}$$

### 2.4 Outward-Rounded 50-Digit Interval Certification and Finite Audits

The supplement file `h1_dual_cert.json` stores explicit 200-interval piecewise-constant potentials $R$ (constant on the 200 subintervals of $[-\frac{1}{2},\frac{1}{2}]$) and $V$ (constant on intervals centered at multiples of $1/200$). On each $1/200 \times 1/200$ grid square, $\eta$ takes exact area fractions $1/2$ on the central diagonal-bin pair and $1/8$ on each of the four adjacent diagonal-bin pairs, so $\int_Q \eta$ is a finite sum with exact dyadic rational weights.

Evaluating $U(R,V)$ in 50-digit `Decimal` arithmetic with strict outward rounding (`ROUND_FLOOR`/`ROUND_CEILING` plus 1-ulp safety expansion for `exp`, `ln`, and `sqrt`) via `verify_h1_counting_cert.py` yields:
$$U(R,V) \in \bigl[-2.9419994958131685871143719679418862679672283341859,\; -2.9419994958131685871143719679418862679672283330904\bigr],$$
an enclosure of width $1.0955 \times 10^{-45}$ strictly below $-2.941999$. This proves Theorem 1.

| Bound / Benchmark | Linear Coefficient $c$ in $2n\log n + cn + o(n)$ | Status |
| :--- | ---: | :--- |
| $H=0$ axial ensemble $\Omega_n(0)$ | $-2.000000$ | Exact calibration |
| Unweighted Jensen (no second moment) | $-2.182515$ | Certified continuum relaxation |
| Direct capacity-two reveal ($H=1$, §3) | $-2.369328$ | Certified unconditional bound |
| Unweighted Jensen (with second moment) | $-2.690664$ | Certified continuum relaxation |
| Independent-direction Sanov benchmark | $-2.789436$ | Benchmark (violates (2.3)) |
| **Theorem 1 weighted dual $U(R,V)$** | **$-2.941999$** | **Certified unconditional bound (50-digit interval)** |
| Primal density lower witness (2.10) | $-2.942055$ | Numerical lower witness (dual gap $5.6 \times 10^{-5}$) |

**Exact finite calibration ($n=6,7$).** `verify_h1_counting_cert.py` (Check 2) independently enumerates all binary boards and full slot profiles at $n=6$ ($1{,}097$ binary boards, $480$ full profiles, $1{,}997{,}012{,}992$ full slot matchings) and $n=7$ ($19{,}448$ binary boards, $4{,}553$ full profiles, $373{,}055{,}029{,}248$ full slot matchings). Every realized profile satisfies (2.3) identically, and Lemma 2.1 holds with **0 violations** across unit, general, and factored positive integer weights using certified upper enclosures of the integral $\Phi(D_v, E_v)$ (via exact outward-rounded interval quadrature).

---

## 3. Theorem 2: General Column-Weighted Capacity-Two Reveal and Hall-Deficit Bound

In Theorem 1, lifting to an $r$-partite hypergraph increases the number of slots per edge with $|D^*|$. To obtain an unconditional counting inequality that applies uniformly to *arbitrary* direction sets $D^*$—including the full no-three-in-line ensemble $\Omega_n = \Omega_n(n-1)$—we eliminate diagonal slots entirely and reveal only the bipartite row-to-column matching.

For any board $A \in \Omega_n(D^*)$ and any grid cell $(i,j) \notin A$, let $k_A(i,j)$ denote the number of lines in direction set $D^*$ passing through $(i,j)$ that are **saturated** in $A$ (contain two points of $A$).

**Theorem 2 (Column-Weighted Capacity-Two Reveal).** *Let $D^*$ be any set of non-axial primitive directions, let $\mathcal{F}_n \subseteq \Omega_n(D^*)$ be any nonempty family of valid boards, and let $w = (w_1,\dots,w_n) \in (0,\infty)^n$ be any positive column weights. Then*
$$\log|\mathcal{F}_n| \le -2n\log 2 - 2\sum_{j=1}^n \log w_j + \int_0^1 \mathbb{E}_{A \sim \mathrm{Unif}(\mathcal{F}_n)}\!\left[2\sum_{i=0}^{n-1} \log\!\left(2\sum_{j : (i,j)\in A} w_j + 2t\sum_{j : (i,j)\notin A} w_j\,\bigl(t(2-t)\bigr)^{k_A(i,j)}\right)\right]dt. \tag{3.1}$$
*Equivalently, pulling the factor of $2$ out of the $2n$ logarithms cancels $-2n\log 2$, giving*
$$\log|\mathcal{F}_n| \le -2\sum_{j=1}^n \log w_j + \int_0^1 \mathbb{E}_{A \sim \mathrm{Unif}(\mathcal{F}_n)}\!\left[2\sum_{i=0}^{n-1} \log\!\left(\sum_{j : (i,j)\in A} w_j + t\sum_{j : (i,j)\notin A} w_j\,\bigl(t(2-t)\bigr)^{k_A(i,j)}\right)\right]dt. \tag{3.1'}$$

*Proof.* Lift each $A \in \mathcal{F}_n$ to $2^{2n}$ bipartite matchings between $2n$ row slots and $2n$ column slots, assigning weight $w_j$ to each of the two slots of column $j$. Every lifted matching has identical log-weight $2\sum_{j=1}^n \log w_j$. Draw $A \sim \mathrm{Unif}(\mathcal{F}_n)$ and a uniform lift $M$ of $A$, so $H(M) = \log|\mathcal{F}_n| + 2n\log 2$. Assign independent $\mathrm{Uniform}[0,1]$ priorities to the $2n$ row slots and reveal their column-slot partners in decreasing priority order.

Condition on $M$ and on a row slot $r$ (in row $i$) having priority $t \in [0,1]$. By Gibbs' inequality and Jensen's inequality as in Lemma 2.1, the contribution of slot $r$ to $H(M) + 2\sum_j \log w_j$ is at most $\log \mathbb{E}[\sum_{c \in \mathcal{C}_r} w_c \mid M, \tau_r = t]$, where $\mathcal{C}_r$ is the set of column slots $c$ that are still unmatched and whose grid cell $(i,j)$ is not yet blocked by two already-revealed points on a common $D^*$-line.
- For each of the two **occupied** cells $(i,j) \in A$ in row $i$, the two column slots of column $j$ contribute at most $2w_j$.
- For an **unoccupied** cell $(i,j) \notin A$, a column slot $c$ of column $j$ is unmatched iff its matched row slot in $M$ has priority $< t$ (probability $t$). Simultaneously, each of the $k_A(i,j)$ saturated $D^*$-lines through $(i,j)$ blocks $(i,j)$ iff *both* of its two occupied points in $A$ have already been revealed (priority $> t$), which fails with probability $1 - (1-t)^2 = t(2-t)$.
- Because $(i,j) \notin A$, the row slot matched to $c$ (in column $j$) and all $2k_A(i,j)$ row slots corresponding to the pairs of points on the $k_A(i,j)$ distinct $D^*$-lines through $(i,j)$ are **pairwise distinct** (two distinct lines through $(i,j)$ meet only at $(i,j) \notin A$, and the column line $x=j$ is axial and hence disjoint from $D^*$).
- Therefore these $1 + k_A(i,j)$ events are mutually independent, giving exact availability probability $t(2t-t^2)^{k_A(i,j)}$ for each of the two slots in column $j$.

Summing over all $2n$ row slots (two per row $i$) and subtracting $2n\log 2 + 2\sum_{j=1}^n \log w_j$ yields (3.1) and (3.1'). $\square$

**Corollary 3.1 (Hall-Deficit Bound).** *For $A \in \Omega_n(D^*)$ and $K \ge 1$, let $B_A(K) = \{(i,j) \notin A : k_A(i,j) < K\}$ be the bipartite low-load graph. Suppose every board $A \in \mathcal{F}_n \subseteq \Omega_n(D^*)$ satisfies $\nu(B_A(K_n)) \le (1-\gamma)n$, where $\nu(\cdot)$ is maximum matching size and $\gamma \in (0,1]$. Then*
$$\log|\mathcal{F}_n| \le 2n\log n - \gamma n \min\Bigl\{K_n\log\!\frac{1}{1-\gamma^2/4},\,\log n\Bigr\} + O(n). \tag{3.2}$$

*Proof.* By Hall's marriage theorem (Kőnig–Egerváry), for every $A \in \mathcal{F}_n$ there exists a row subset $R \subseteq \{0,\dots,n-1\}$ whose neighborhood $C = N_{B_A(K_n)}(R) \subseteq \{0,\dots,n-1\}$ satisfies $|R| - |C| \ge \gamma n$. Partition $\mathcal{F}_n$ according to the pair $(R, C)$; there are at most $4^n = e^{O(n)}$ such pairs.

Fix a nonempty subfamily $\mathcal{F}_{R,C}$, set $\delta = \gamma/2 \in (0, 1/2]$ and $\theta = 1 - \delta^2 = 1 - \gamma^2/4 \in [3/4, 1)$, and define $\varepsilon := \max\{\theta^{K_n}, 1/n\} \in (0, 1]$. Apply (3.1') with column weights $w_j = \varepsilon$ for $j \in C$ and $w_j = 1$ for $j \notin C$:
- The weight correction is $-2\sum_{j=1}^n \log w_j = 2|C|\log(1/\varepsilon)$.
- For every row $i \in R$ and every $t \in [0, 1-\delta]$: the two occupied cells in row $i$ contribute at most $2 \le 2n\varepsilon$; every unoccupied cell $(i,j)$ with $j \in C$ has weight $\varepsilon$ (total at most $n\varepsilon$); and every unoccupied cell $(i,j)$ with $j \notin C$ has $k_A(i,j) \ge K_n$ (by definition of $C = N_{B_A(K_n)}(R)$) and therefore survival factor $(t(2-t))^{k_A(i,j)} = (1 - (1-t)^2)^{k_A(i,j)} \le \theta^{K_n} \le \varepsilon$ (total at most $n\varepsilon$). Thus each row $i \in R$ has inner sum at most $4n\varepsilon$ on $[0, 1-\delta]$, contributing at most $2(1-\delta)(\log n - \log(1/\varepsilon) + \log 4)$.
- On $t \in [1-\delta, 1]$ for $i \in R$, and on all of $[0, 1]$ for $i \notin R$, the inner sum is at most $n+2 \le 3n$, contributing at most $2\log n + O(1)$ per unit $t$-length.

Summing over all $n$ rows and adding the weight correction $2|C|\log(1/\varepsilon)$ gives
$$\log|\mathcal{F}_{R,C}| \le 2n\log n - 2\bigl((1-\delta)|R| - |C|\bigr)\log(1/\varepsilon) + 2n\log 4.$$
Since $|R| - |C| \ge \gamma n$, $|R| \le n$, and $\delta = \gamma/2$, we have $2((1-\delta)|R| - |C|) = 2(|R| - |C|) - 2\delta|R| \ge 2(\gamma - \delta)n = \gamma n$. Summing over the at most $4^n$ pairs $(R, C)$ yields a uniform remainder at most $3n\log 4$ (independent of $\gamma$) and completes the proof. $\square$

### 3.1 Moment Equivalence, Exact Finite Audits, and Exploratory Scaling

Define the exponential moment $M_A(q) := \frac{1}{n^2}\sum_{(i,j)\notin A} q^{k_A(i,j)}$ and lower tail $L_A(K) := \frac{1}{n^2}|B_A(K)|$ for $q \in (0,1)$. By Markov's inequality and splitting at $k_A = K$,
$$q^K L_A(K) \le M_A(q) \le L_A(K) + q^K, \tag{3.3}$$
so decay of $M_A(q)$ at any single $q$ (e.g. $q=3/4$) is equivalent to uniform decay of all fixed-$K$ lower tails $L_A(K)$. In particular, for any fixed $\varepsilon > 0$ (or any $\varepsilon_n > 0$ with $n\log(\varepsilon_n + 2/n)$), if $M_A(3/4) < \varepsilon$ on $\mathcal{F}_n$, the unweighted ($w \equiv 1$) case of Theorem 2 on $t \in [0, 1/2]$ already gives $\log|\mathcal{F}_n| \le 2n\log n + n\log(\varepsilon + 2/n) + O(n)$ (and at $H=1$, minimizing the saturated diagonal fraction subject to (2.3) yields mean saturation $\ge 0.3426310813$ and the direct bound $-2.369328n$).

**Exact finite audit ($n=6,7$).** `verify_h1_counting_cert.py` (Check 3) independently enumerates $\Omega_6$ ($50$ boards) and $\Omega_7$ ($132$ boards) via exact integer determinants, verifies the survival polynomial $t(2t-t^2)^{k_A(i,j)}$ at $t=1/2$ by exact subset enumeration ($4{,}800$ and $18{,}480$ slot-cell cases), verifies the exact averaged-logarithm inequality (3.1') (with lift subtraction included) across $14$ ($n=6$) and $28$ ($n=7$) weight families (uniform, increasing, decreasing, and Hall-neighborhood weights), and verifies the Hall row-mass bound ($4{,}216$ and $13{,}974$ row checks), with **0 violations**.

**Exploratory valid-board diagnostics ($n \le 46$).** For context (explicitly exploratory—the counts at $n=26,32,46$ are singletons from Flammenkamp's catalogue, not typical-board samples), we record the observed maximum $M_A(3/4)$ and Hall matching deficit $\gamma_A(K) = 1 - \nu(B_A(K))/n$ across $202$ distinct valid boards in $\Omega_n$:

| $n$ | Boards | Max $M_A(3/4)$ | $\gamma_A(1)$ | $\gamma_A(2)$ | $\gamma_A(3)$ | $\gamma_A(4)$ |
|--:|--:|--:|--:|--:|--:|--:|
| 6 | 50 (all) | 0.4957 | 0.333–1.000 | 0.000–0.333 | 0.000 | 0.000 |
| 7 | 132 (all) | 0.5227 | 0.429–1.000 | 0.000–0.286 | 0.000 | 0.000 |
| 10 | 4 | 0.4709 | 0.500–0.800 | 0.100–0.200 | 0.000 | 0.000 |
| 14 | 4 | 0.4139 | 0.786–1.000 | 0.286–0.429 | 0.000–0.071 | 0.000 |
| 18 | 4 | 0.3549 | 0.833–0.889 | 0.389–0.556 | 0.000–0.111 | 0.000 |
| 22 | 5 | 0.3400 | 0.818–0.909 | 0.364–0.545 | 0.000–0.136 | 0.000 |
| 26 | 1 | 0.3213 | 0.769 | 0.538 | 0.000 | 0.000 |
| 32 | 1 | 0.2636 | 0.969 | 0.562 | 0.188 | 0.031 |
| 46 | 1 | 0.2102 | 0.913 | 0.696 | 0.283 | 0.087 |

---

## 4. Theorem 3: Periodic Obstruction to Factored 1D Normalization and Exact 2D Variational Repair

A natural attempt to extend Theorem 1 to $r \ge 5$ directions (such as $r=5$: adding $2i-j$, or $H=2$: all six non-axial forms $i\pm j, 2i\pm j, i\pm 2j$) is to normalize each direction's load by its bin-averaged mean $\bar a^{(d)}$ and hope that any microscopic arithmetic correlation $R = \mathbb{E}_U[\prod_d r_d(L_d(i,j))] > 1$ (where $r_d = f_d / m_d$ has mean $1$) is compensated by the sum of 1D marginal profile-entropy penalties $\Delta = \sum_d \frac{2}{m_d}[S(m_d) - \mathbb{E}_{U_1} S(m_d r_d)]$, i.e., $E := 2\log R - \Delta \le 0$.

**Theorem 3 (Periodic Obstruction and 2D Variational Repair).**
1. *(Obstruction to factored 1D normalization)* There exist exact rational $q=3$ periodic profile tuples violating $2\log R \le \Delta$:
   - For $H=2$ (six non-axial forms, means $(1,1,2/3,2/3,2/3,2/3)$), taking $(3/2, 3/4, 3/4)$ on $i\pm j$ and $(11/10, 9/20, 9/20)$ on the four height-$2$ forms gives certified excess $E \in [0.3398766238, 0.3398766239]$.
   - For $r=5$ (three non-axial forms $i+j, i-j, 2i-j$, means $(1/10, 1/10, 1/10)$), taking $f_1 = (21/250, 33/250, 21/250)$, $f_2 = (1/10, 1/10, 1/10)$, $f_3 = (21/250, 21/250, 33/250)$ gives certified excess $E \in [0.0008428048, 0.0008428049]$. Moreover, this witness already satisfies mod-$3$ Radon consistency: the probability measure $\mu(i,j) = r_1(i+j)/9$ on $\mathbb{F}_3^2$ has uniform row and column marginals and exact normalized projections $3\nu_d$ equal to $(r_1, 1, r_1(-\cdot))$ (so $\nu_1 = r_1/3$, $\nu_2 = 1/3$, $\nu_3 = r_1(-\cdot)/3$).
2. *(Exact 2D variational repair)* Let $U$ be the uniform distribution on $(\mathbb{Z}/q\mathbb{Z})^2$, let $\mu$ be any probability distribution on $(\mathbb{Z}/q\mathbb{Z})^2$ with directional pushforwards $\nu_d = (L_d)_*\mu$, normalized profiles $r_d = q\nu_d$, and $m_d > 0$ with $m_d r_d \in [0,2]$, and set $P(i,j) = \prod_d r_d(L_d(i,j))$. Multiplying the edge weights by a nonfactored positive 2D residue weight $\theta(i,j) > 0$ after conditioning on the 2D residue counts (cost $\le (2n+1)^{q^2} = e^{o(n)}$) modifies the excess to $2\log\mathbb{E}_U(P\theta) - 2\mathbb{E}_\mu\log\theta - \Delta$, which satisfies
   $$\inf_{\theta > 0}\Bigl[2\log\mathbb{E}_U(P\theta) - 2\mathbb{E}_\mu\log\theta - \Delta\Bigr] = 2\sum_d D(\nu_d \| U_1) - 2D(\mu \| U) - \Delta \le -2D(\mu \| U) \le 0. \tag{4.1}$$

*Proof of Part 2.* For any positive $\theta$, apply Gibbs' variational inequality to the tilt $P\theta\,dU$:
$$\log\mathbb{E}_U(P\theta) - \mathbb{E}_\mu\log\theta = \log\mathbb{E}_U(P\theta) - \mathbb{E}_\mu\log(P\theta) + \mathbb{E}_\mu\log P \ge -D(\mu \| U) + \mathbb{E}_\mu\log P.$$
When $\mu > 0$ everywhere, equality is attained at $\theta(i,j) = \mu(i,j)/(U(i,j)P(i,j))$; when $\mu$ has zeros, the infimum is approached by taking positive cutoffs $\theta_\eta = (\mu + \eta)/(U(P+\eta))$ and letting $\eta \downarrow 0$. Since $\mathbb{E}_\mu\log P = \sum_d \mathbb{E}_{\nu_d}\log(q\nu_d) = \sum_d D(\nu_d \| U_1)$, the infimum equals $2\sum_d D(\nu_d \| U_1) - 2D(\mu \| U) - \Delta$. Finally, using $F(a) = S(a) + a\log a$ and its concavity on $[0,2]$ (§2.3),
$$\frac{2}{m_d}\bigl[S(m_d) - \mathbb{E}_{U_1} S(m_d r_d)\bigr] = 2\mathbb{E}_{U_1}(r_d\log r_d) + \frac{2}{m_d}\bigl[F(m_d) - \mathbb{E}_{U_1} F(m_d r_d)\bigr] \ge 2\mathbb{E}_{U_1}(r_d\log r_d) = 2D(\nu_d \| U_1).$$
Summing over $d$ yields $\Delta \ge 2\sum_d D(\nu_d \| U_1)$, proving (4.1). $\square$

`verify_h1_counting_cert.py` (Check 4) certifies both rational witnesses in 50-digit outward-rounded arithmetic and verifies (4.1) on both the $r=5$ witness $\mu(i,j) = r_1(i+j)/9$ (repaired excess $\le -0.04998 \le -2D(\mu\|U) \le -0.04904$) and a concentrated $H=2, q=3$ density with mass $7/27$ at $(0,0)$ and uniform axial marginals (repaired excess $\le -1.33703 \le -2D(\mu\|U) \le -0.49221$).

---

## 5. Discussion: Fixed-$H$ Diagonal Reduction and Open Gaps

A useful structural simplification for future work is that proving $\log|\Omega_n| \le 2n\log n - \omega(n)$ does *not* require uniform control over growing $H(n)$: because $\Omega_n \subseteq \Omega_n(H)$, proving $\log|\Omega_n(H)| \le 2n\log n - C_H n + o_H(n)$ for each fixed $H$ with $C_H \to \infty$ suffices immediately by taking $n$ large after choosing $H$. Moreover, the continuum multi-direction functional $\mathcal{F}_H(\rho) = -2 + 2\log 2 - \int_Q \rho\log\rho - \sum_{d \in D_{\le H}} \int (a_d - F(a_d))$ diverges uniformly without numerical optimization: evaluating the dual of $S(a)$ at $z=a$ gives $a - F(a) \ge a - \log(1+a+a^2/2) \ge \frac{e^{-2}}{6}a^3$ on $[0,2]$, so each direction of support length $\ell_d = |p|+|q|$ contributes $\int (a_d - F(a_d)) \ge \frac{4e^{-2}}{3\ell_d^2}$, whose sum over $D_{\le H}$ grows as $\Omega(\log H)$, giving $\sup_\rho \mathcal{F}_H(\rho) \le -2 - c\log H + O(1)$. (Exploratory $60\times 60$ grid optimization gives $\mathcal{F}_{r=5} \approx -3.1179$, $\mathcal{F}_{H=2} \approx -3.6527$, $\mathcal{F}_{H=3} \approx -4.3182$.)

Two concrete open problems remain:
1. **Arbitrary non-periodic correlations in fixed-$H$ matching entropy:** Theorem 3 repairs every fixed modulus $q$, but resonant non-periodic Fourier/Bohr phases along relations such as $L_1 + 3L_2 - 2L_3 = 0$ are invisible to any single prescribed modulus. Extending (4.1) via bounded-complexity arithmetic factors (e.g., Bohr partitions for $r=5$) is the main remaining step for fixed-$H$ upper bounds.
2. **Non-circular absolute counting for Route 2:** Combining Theorem 2 with double-counting over random partial permutations $P$ of size $\lfloor\delta n\rfloor$ reduces $\log|\Omega_n| \le 2n\log n - \omega(n)$ to showing that for $A \sim \mathrm{Unif}(\Omega_n(0))$ and independent $P$, the probability that $A$ and $P$ form at most $K|P|$ non-axial mixed triples is $\exp(-\omega(n))$.

---

## 6. Reproducibility and Verification Manifest

All numerical enclosures, exact finite audits, and rational witnesses in Theorems 1–3 are verified by a single standalone, stdlib-only Python script running in under 8 seconds on one CPU thread:

```bash
OMP_NUM_THREADS=1 python3 -I -S -W error verify_h1_counting_cert.py
```

- `h1_dual_cert.json` — SHA-256: `7a203eb70718d0872a3a439537c0752d95b0842855e07d9c7b6e1966b92cdae2`
- `verify_h1_counting_cert.py` — SHA-256: `12cb607d497c130b773d5906a56511e858e98a05594ce177b6c4aa6e11355785`

## References

1. Z. Luria, *New bounds on the number of $n$-queens configurations*, arXiv:1705.05225 (2017).
2. M. Simkin, *The number of $n$-queens configurations*, Adv. Math. 427 (2023), arXiv:2107.13460.
