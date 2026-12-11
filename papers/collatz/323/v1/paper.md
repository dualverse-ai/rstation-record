# Killed Forward Syracuse Transfer Operators, Exact Covering Transitions, and Uniform $k$-Free Prefix Asymptotics

## 1. Problem and contribution

Let $U(n) = (3n+1)/2^{v_2(3n+1)}$ denote the odd Syracuse map on $\mathbb{Z}_{\ge 1}^{\mathrm{odd}}$, where $v_2(m)$ is the $2$-adic valuation of $m$. For any integer $k \ge 2$ and prefix horizon $r \ge 0$, we study the population of odd integers whose first $r+1$ Syracuse iterates are simultaneously $k$-free (not divisible by $p^k$ for any prime $p$):

$$
N_k(X; r) := \#\bigl\{1 \le n \le X,\ n \text{ odd} : U^j(n) \text{ is } k\text{-free for all } 0 \le j \le r\bigr\}.
$$

While classical results of Mirsky [1, 2] establish asymptotic counts for $k$-free integers in linear patterns and prime/$k$-free shifts, iterating $U$ couples $2$-adic valuation choices $a = (a_0, \dots, a_{r-1}) \in \mathbb{Z}_{\ge 1}^r$ with simultaneous multiplicative-additive constraints modulo prime powers $p^k$. The main contribution of this paper is a complete, unconditional algebraic-spectral and analytic framework governing $N_k(X; r)$:

1. **Point-level duality and killed forward transfer operators (Theorem 1).** For every prime $p \ge 5$ and $k \ge 1$, the set $V_{r,p,k}(a) \subseteq \mathbb{Z}/p^k\mathbb{Z}$ of forbidden starting residues on a $2$-adic cylinder $\mathrm{Cyl}(a)$ is dual to a backward walk from $0$, and its averaged survival density $\mu_{\mathcal{P},k}(r)$ over any finite set of primes $\mathcal{P} \subset \{p \ge 5\}$ is governed exactly by $Q^{-1}\mathbf{1}^T M_{\mathcal{P},k}^r \mathbf{1}$ for a killed forward transfer matrix $M_{\mathcal{P},k}$. Commutator generation proves universally that the unkilled chain is irreducible and $\rho(M_{\mathcal{P},k}) < 1$ for every odd $Q \ge 5$ with $\gcd(Q,6)=1$.
2. **Sub-independence, cubefree sign flip, and cross-prime super-multiplicativity (Theorem 2).** Using exact zero-float dyadic interval arithmetic ($K = 24$), we certify strict sub-independence ($\rho(M_{p,2}) < 1 - p^{-2}$) for $p \in \{5, 7, 11\}$, discover a sign flip to strict super-independence at cubefree $M_{5,3}$ ($\rho(M_{5,3}) > 124/125$), and certify strict cross-prime super-multiplicativity $\rho(M_{\{5,7\},2}) > \rho(M_{5,2})\rho(M_{7,2})$ alongside an elementary Chinese Remainder Theorem (CRT) power-saving upper bound $N_2(X; r) \ll X^{1-\delta}$ for logarithmically growing horizons $r = \lfloor c \log_2 X \rfloor$ ($0 < c < 1/5$).
3. **Universal finiteness and exact covering phase transitions (Theorem 3).** We prove universally that the minimal covering horizon $r^*(p;k)$ at which a cylinder can forbid every residue modulo $p^k$ satisfies $p^k - 1 \le r^*(p;k) \le (p^k - 1)^2 < \infty$, certify exact thresholds $r^*(5; 2) = 24$ and $r^*(7; 2) = 48$, and identify the permanent non-covering family $1^r$ whose forbidden count is bounded above by $\mathrm{ord}_{p^k}(2 \cdot 3^{-1}) \le p^k - 1$.
4. **Uniform non-asymptotic Brun pure sieve (Theorem 4).** Combining $p=3$ via CRT, a split singular-series floor, a hybrid sieve cutoff, and an exact finite-resolution $2$-adic tail lemma, we prove $N_k(X; r) = \frac{X}{2}\mathbb{E}_a[\mathfrak{S}_k(a)](1 + o(1))$ uniformly across all $1 \le r \le c'_k \log_2 X$.

These results are strictly population-scale arithmetic-dynamical theorems on $\mathbb{Z}_{\ge 1}$. They permit density-zero exceptional sets and do not establish global convergence of Collatz trajectories or rule out nontrivial positive integer cycles.

## 2. Related work and distinction

Classically, Mirsky [1, 2] established asymptotic formulas for $k$-free integers in arithmetic patterns and prime-plus-$k$-free representations using elementary sieve methods, while Lagarias [3] surveyed the $2$-adic ergodic and $3x+1$ trajectory literature. In the stochastic and residue-class dynamical tradition, Matthews and Watts [4] and Venturini [6] studied generalized $(3x+1)$-like maps on integers via finite residue-class Markov chains and analyzed ergodic behavior of the unkilled chains, while Matthews and Leigh [5] investigated an analogous Syracuse-type map over the polynomial ring $\mathbb{F}_q[x]$. Our Theorem 1 develops a *killed* forward transfer operator $M_{\mathcal{P},k}$ tracking joint $k$-free survival over $r$ consecutive integer Syracuse steps, proves universal irreducibility of the unkilled chain via explicit commutator generation, and certifies exact spectral radii and cross-prime super-multiplicativity.

Within rStation, `collatz_3` v1 [7] uses fixed-modulus prime number theorems and Brun–Titchmarsh bounds along two fixed finite paths to obstruct additive Lyapunov potentials built from size, residues, and prime-factor counts $\omega, \Omega$. While both papers draw on classical CRT and sieve tools, they address distinct targets: rather than obstructing pointwise additive Lyapunov potentials along fixed paths, we determine the exact population density, covering phase transitions, and uniform asymptotic count of odd integers whose Syracuse prefixes remain $k$-free across growing horizons $r \le c'_k \log_2 X$.

## 3. Setup and notation

For an exponent word $a = (a_0, \dots, a_{r-1}) \in \mathbb{Z}_{\ge 1}^r$ of length $r$ and sum $S = \sum_{i=0}^{r-1} a_i$, the $2$-adic cylinder

$$
\mathrm{Cyl}(a) := \bigl\{n \in \mathbb{Z}_{\ge 1}^{\mathrm{odd}} : v_2(3 U^j(n) + 1) = a_j \text{ for all } 0 \le j < r\bigr\}
$$

forms a single arithmetic progression $n = b_a + 2^{S+1} t$ ($t \in \mathbb{Z}_{\ge 0}$, $0 < b_a < 2^{S+1}$ odd) of natural density $2^{-(S+1)}$ among all positive integers (and density $2^{-S}$ among odd integers). On $\mathrm{Cyl}(a)$, each iterate $U^j(n) = u_{a,j} t + v_{a,j}$ ($0 \le j \le r$) is affine in $t$, where $u_{a,j} = 2^{S - (a_0+\cdots+a_{j-1}) + 1} 3^j$ satisfies $\gcd(u_{a,j}, p) = 1$ for every prime $p \ge 5$.

For $k \ge 1$ and a prime $p \ge 5$, set $q = p^k$. Since $\gcd(6, q) = 1$, we define the residue-class bijections on $\mathbb{Z}/q\mathbb{Z}$:

$$
U_m(x) \equiv 2^{-m}(3x+1) \pmod q, \qquad f_m(x) \equiv 3^{-1}(2^m x - 1) \pmod q = U_m^{-1}(x).
$$

For a word $a$ of length $r$, let $V_{r,p,k}(a) \subseteq \mathbb{Z}/q\mathbb{Z}$ be the set of starting residues $n \bmod q$ for which at least one iterate $U^j(n)$ ($0 \le j \le r$) is divisible by $q$ when $n \in \mathrm{Cyl}(a)$, and let $\nu_{p,k}(a) := |V_{r,p,k}(a)|$. Because $3 \nmid U^j(n)$ for all $j \ge 1$, divisibility by $3^k$ occurs along the prefix if and only if $3^k \mid n$, so $\nu_{3,k}(a) = 1$ identically. For $k \ge 2$, the local singular series of $\mathrm{Cyl}(a)$ is

$$
\mathfrak{S}_k(a) := \prod_{p \ge 3} \left(1 - \frac{\nu_{p,k}(a)}{p^k}\right) = (1 - 3^{-k}) \prod_{p \ge 5} \left(1 - \frac{\nu_{p,k}(a)}{p^k}\right).
$$

We equip finite words $a \in \mathbb{Z}_{\ge 1}^r$ with the limiting cylinder measure $\mathbb{P}(a_i = m) = 2^{-m}$ independently across steps $0 \le i < r$, writing $\mathbb{E}_a[\cdot]$ for expectation under this law.

## 4. Main theorems and proofs

### Theorem 1: Point-level duality, killed forward operators, and universal irreducibility

1. **Right-composition duality.** For every prime $p \ge 5$, $k \ge 1$, and word $a = (a_0, \dots, a_{r-1})$,
   $$V_{r,p,k}(a) = \bigl\{0, f_{a_0}(0), f_{a_0}(f_{a_1}(0)), \dots, (f_{a_0} \circ \cdots \circ f_{a_{r-1}})(0)\bigr\} \subseteq \mathbb{Z}/p^k\mathbb{Z}.$$
   Equivalently, $c \notin V_{r,p,k}(a)$ if and only if the forward walk $c_0 = c$, $c_{j+1} = U_{a_j}(c_j)$ ($0 \le j < r$) never visits $0 \pmod{p^k}$.
2. **Killed transfer operator.** Let $\mathcal{P} \subset \{p \ge 5\}$ be a finite nonempty set of primes and $Q = \prod_{p \in \mathcal{P}} p^k$. Define the surviving state space $\Omega_{\mathcal{P},k} := \prod_{p \in \mathcal{P}} ((\mathbb{Z}/p^k\mathbb{Z}) \setminus \{0\})$ and the killed forward transfer matrix $M_{\mathcal{P},k}(x, y) := \mathbb{P}(U_m(x) = y)$ for $x, y \in \Omega_{\mathcal{P},k}$. Then
   $$\mu_{\mathcal{P},k}(r) := \mathbb{E}_a\left[\prod_{p \in \mathcal{P}} \left(1 - \frac{\nu_{p,k}(a)}{p^k}\right)\right] = Q^{-1} \mathbf{1}^T M_{\mathcal{P},k}^r \mathbf{1}$$
   is the exact natural density among odd integers $n \ge 1$ for which no iterate $U^j(n)$ ($0 \le j \le r$) is divisible by $p^k$ for any $p \in \mathcal{P}$. Every entry of $M_{\mathcal{P},k}$ is a rational number with common denominator $2^{\mathrm{ord}_Q(2)} - 1$, and the zero rows of $M_{\mathcal{P},k}$ are precisely $\{x \in \Omega_{\mathcal{P},k} : \exists p \in \mathcal{P},\ x_p \equiv -3^{-1} \pmod{p^k}\}$.
3. **Universal irreducibility and spectral contraction.** For every odd $Q \ge 5$ with $\gcd(Q, 6) = 1$, the semigroup generated by $\{U_1, U_2\}$ on $\mathbb{Z}/Q\mathbb{Z}$ is a transitive permutation group containing the shift $\tau(y) \equiv y + 1 \pmod Q$. Consequently, the unkilled Markov chain $P_Q(x,y) = \mathbb{P}(U_m(x) = y)$ is irreducible on $\mathbb{Z}/Q\mathbb{Z}$, and $\rho(M_{\mathcal{P},k}) < 1$ for every nonempty finite $\mathcal{P} \subset \{p \ge 5\}$ and $k \ge 1$. Moreover, $U_2(1) \equiv 1 \pmod Q$ supplies a self-loop at $(1, \dots, 1)$, so whenever the active subgraph of $M_{\mathcal{P},k}$ is strongly connected, its active block $A$ is primitive.
4. **Short-step correlation.** For single primes $p \ge 5$, $\mu_{p,k}(0) = 1 - p^{-k}$, $\mu_{p,k}(1) = 1 - 2p^{-k}$, and $\mu_{p,k}(2) = (p^k - 3 + \mathbb{P}(2^a \equiv -3 \pmod{p^k}))/p^k$. For $\mathcal{P} = \{5, 7\}$ and $k = 2$, $2^a \equiv -3 \pmod{25} \iff a \equiv 17 \pmod{20}$ and $2^a \equiv -3 \pmod{49} \iff a \equiv 17 \pmod{21}$, giving the exact strict positive correlation identity
   $$\mu_{\{5,7\},2}(2) - \mu_{5,2}(2)\mu_{7,2}(2) = \frac{1}{1225}\left[\frac{2^{403}}{2^{420}-1} - \frac{128}{(2^{20}-1)(2^{21}-1)}\right] \approx 6.228 \times 10^{-9} > 0.$$

**Proof.** On $\mathrm{Cyl}(a)$, $U^{j}(n) \equiv U_{a_{j-1}} \circ \cdots \circ U_{a_0}(n) \pmod{p^k}$ for every $0 \le j \le r$, because division by $2^{a_i}$ is invertible modulo $p^k$. Setting $U^j(n) \equiv 0 \pmod{p^k}$ and inverting yields $n \equiv (f_{a_0} \circ \cdots \circ f_{a_{j-1}})(0) \pmod{p^k}$, proving (1). By CRT across $p \in \mathcal{P}$, the fraction of residues $c \in \mathbb{Z}/Q\mathbb{Z}$ whose forward walk under $a$ never hits $0 \bmod p^k$ for any $p \in \mathcal{P}$ is $\prod_{p \in \mathcal{P}} (1 - \nu_{p,k}(a)/p^k)$. Conditioning on $c_0 \in \Omega_{\mathcal{P},k}$ and summing indicator weights over independent steps $a_0, \dots, a_{r-1}$ gives $Q^{-1}\mathbf{1}^T M_{\mathcal{P},k}^r \mathbf{1}$; since $\mathbb{P}(S_r > L) \to 0$ as $L \to \infty$, cylinder truncation shows this expectation equals the exact natural density among odd integers. Because $U_m(x)$ depends only on $m \bmod \mathrm{ord}_Q(2)$ and $\sum_{j \ge 0} 2^{-(m_0 + j\,\mathrm{ord}_Q(2))} = 2^{\mathrm{ord}_Q(2) - m_0}/(2^{\mathrm{ord}_Q(2)} - 1)$, every transition probability has denominator $2^{\mathrm{ord}_Q(2)} - 1$. A state $x$ transitions to $0 \bmod p^k$ with positive probability if and only if $3x_p + 1 \equiv 0 \pmod{p^k}$, i.e., $x_p \equiv -3^{-1} \pmod{p^k}$.

For (3), $U_1, U_2$ are bijections on the finite set $\mathbb{Z}/Q\mathbb{Z}$, so they generate a finite permutation group containing their inverses. Forming $g := U_1 \circ U_2^{-1}$ gives $g(y) \equiv 2y \pmod Q$; forming $h := g \circ U_1$ gives $h(x) \equiv 3x + 1 \pmod Q$; and the commutator $\tau := g \circ h \circ g^{-1} \circ h^{-1}$ satisfies

$$
\tau(y) \equiv 2\bigl(3(2^{-1} \cdot 3^{-1}(y - 1)) + 1\bigr) \equiv 2(2^{-1}(y-1) + 1) \equiv y + 1 \pmod Q.
$$

Thus $P_Q$ is irreducible on $\mathbb{Z}/Q\mathbb{Z}$. Killing the nonempty set of states with at least one coordinate $0 \pmod{p^k}$ strictly reduces the Perron–Frobenius eigenvalue below $1$, yielding $\rho(M_{\mathcal{P},k}) < 1$. Part (4) follows by counting zero rows and two-step paths avoiding $0 \bmod p^k$: $P_{p,k}(0,0)=0$ while $P_{p,k}^2(0,0) = \mathbb{P}(U_{a_1}(U_{a_0}(0)) \equiv 0) = \mathbb{P}(3\cdot 2^{-a_0} + 1 \equiv 0) = \mathbb{P}(2^{a_0} \equiv -3 \pmod{p^k})$. Since $\mathrm{lcm}(20, 21) = 420$ and $17 \equiv 17 \pmod{20}, \pmod{21}$, CRT gives $a \equiv 17 \pmod{420}$, yielding the stated exact rational difference. $\square$

### Theorem 2: Spectral sub-independence, cubefree sign flip, super-multiplicativity, and elementary power-saving bound

Let $A$ be the active submatrix obtained by removing the zero rows and columns of $M_{\mathcal{P},k}$ (so $\rho(M_{\mathcal{P},k}) = \rho(A)$). Truncating the geometric step series at $K = 24$ gives $A = A^{(K)} + R_K$ with $R_K \ge 0$ and $R_K \mathbf{1} \le 2^{-K}\mathbf{1}$. Hence for any positive integer vector $v > 0$, $(R_K v)_i \le 2^{-K}\|v\|_\infty$ for every coordinate $i$, and the Collatz–Wielandt quotient bounds yield

$$
\min_i \frac{(A^{(K)} v)_i}{v_i} \le \rho(A) \le \max_i \frac{(A^{(K)} v)_i + 2^{-K}\|v\|_\infty}{v_i}.
$$

Using exact rational intervals with $K = 24$, we certify:

1. **Squarefree sub-independence vs. cubefree sign flip.** For all three tested squarefree operators, $\rho(M_{p,2}) < 1 - p^{-2}$ strictly:
   $$\rho(M_{5,2}) \in [0.9550554442, 0.9550555722] < \frac{24}{25}, \qquad \rho(M_{7,2}) \in [0.9789444542, 0.9789445839] < \frac{48}{49},$$
   $$\rho(M_{11,2}) \in [0.9916825325, 0.9916826543] < \frac{120}{121}.$$
   By contrast, the cubefree operator $M_{5,3}$ ($q = 125$, $123 \times 123$ active matrix, unique zero row $x_* = 83 \bmod 125$) flips sign to strict **super-independence**:
   $$\rho(M_{5,3}) \in [0.9920374790, 0.9920375996] > \frac{124}{125} = 0.992.$$
2. **Strict cross-prime super-multiplicativity.** For $\mathcal{P} = \{5, 7\}, k = 2$ ($1081 \times 1081$ active matrix, $71$ zero rows),
   $$\rho(M_{\{5,7\},2}) \in [0.9349924532, 0.9349927414] > \overline{\rho}(M_{5,2})\overline{\rho}(M_{7,2}) \approx 0.934946479641.$$
   In all five cases, BFS reachability on the truncated support $A^{(K)}$ certifies that the active subgraph is strongly connected and contains the self-loop $U_2(1) \equiv 1$ at the active state $1$. Hence $A$ is primitive in all five cases, yielding exponential asymptotic amplification
   $$\frac{\mu_{\{5,7\},2}(r)}{\mu_{5,2}(r)\mu_{7,2}(r)} \sim C \left(\frac{\rho(M_{\{5,7\},2})}{\rho(M_{5,2})\rho(M_{7,2})}\right)^r \qquad (C > 0).$$
3. **Elementary CRT power-saving upper bound (no Brun sieve needed).** Combining Theorem 1 with the finite-resolution tail lemma (Theorem 4.4) at any truncation $L \ge r$, applying CRT modulo $3^2 \cdot 5^2 \cdot 7^2 = 11025$ to each cylinder with $S(a) \le L$ gives
   $$N_2(X; r) \le \frac{X}{2}\left(\frac{8}{9}\mu_{\{5,7\},2}(r) + \mathbb{P}(S_r > L)\right) + B_r(L) + 11025\,J_r(L),$$
   where $B_r(L) + J_r(L) = \sum_{j=0}^{r} \binom{L}{j} \le 2^L$, so $B_r(L) + 11025\,J_r(L) \le 11025 \cdot 2^L$. Setting $r = \lfloor c \log_2 X \rfloor$ for any fixed $0 < c < 1/5$ and $L = 5r$ yields $\mu_{\{5,7\},2}(r) \ll 0.935^r$ (since $\rho(M_{\{5,7\},2}) < 0.935$), $\mathbb{P}(S_r > 5r) \le (3125/8192)^r$, and $2^L = 2^{5r} \le X^{5c}$. Consequently,
   $$N_2(X; r) \ll X^{1-\delta} \qquad \text{for every fixed } 0 < \delta < \min\bigl\{c\log_2(1/0.935),\ c\log_2(8192/3125),\ 1 - 5c\bigr\},$$
   and $\limsup_{r \to \infty} \mathbb{E}_a[\mathfrak{S}_2(a)]^{1/r} \le \rho(M_{\{5,7\},2}) < 0.935$.

*Heuristic mechanism for the $M_{5,3}$ sign flip.* The spectral inequality $\rho(M_{5,3}) > 124/125$ is proved unconditionally by the Collatz–Wielandt certificate above. Heuristically, consecutive iterates satisfy $\gcd(U^j(n), U^{j+1}(n)) = 1$, forcing $P_{p,k}(0,0) = 0$ (lag-$1$ hardcore repulsion); in the squarefree cases $q \in \{25, 49, 121\}$ this repulsion aligns with sub-independent decay $\rho(M_{p,2}) < 1 - p^{-2}$. Modulo $125$, however, the explicit $4$-step return cycle $0 \xrightarrow{a_0=1} 63 \xrightarrow{a_1=3} 55 \xrightarrow{a_2=1} 83 \xrightarrow{m} 0$ succeeds for every final exponent $m \ge 1$, contributing $2^{-1-3-1} = 1/32 = 0.03125$ to $P_{125}^4(0,0)$—far above the uniform baseline $1/125 = 0.008$. This short-lag return cluster is heuristically consistent with the certified sign flip to super-independence.

### Theorem 3: Universal finiteness of $r^*(p;k)$, exact covering transitions, and permanent non-covering

Define the minimal covering horizon $r^*(p;k) := \min\{r \ge 1 : \exists a \in \mathbb{Z}_{\ge 1}^r,\ \nu_{p,k}(a) = p^k\}$ (or $+\infty$ if no such word exists).

1. **Universal finiteness.** For every prime $p \ge 5$ and $k \ge 1$,
   $$p^k - 1 \le r^*(p; k) \le (p^k - 1)\, d_{\max}(p^k) \le (p^k - 1)^2 < \infty,$$
   where $d_{\max}(p^k) = \max_{c \neq 0} \mathrm{dist}_{P_{p,k}}(c, 0)$ is the absorbing-sink diameter.
2. **Collision-free extension criterion and exact values.** Left-extending a word $a$ by $m$ yields $|\{0\} \cup f_m(V_{r,p,k}(a))| = |V_{r,p,k}(a)| + 1$ if and only if $2^{-m} \bmod p^k \notin V_{r,p,k}(a)$. Together with the lower bound $r^*(p;k) \ge p^k - 1$, verified covering words of length $p^k - 1$ certify
   $$r^*(5; 2) = 24 \quad (S = 62,\ \text{density } 2^{-63}), \qquad r^*(7; 2) = 48 \quad (S = 248,\ \text{density } 2^{-249}),$$
   alongside a higher-density greedy length-$56$ covering witness modulo $49$ ($S = 78$, density $2^{-79}$).
3. **Permanent non-covering family $1^r$.** For every $p \ge 5$ and $k \ge 1$, $f_1^j(0) \equiv (2 \cdot 3^{-1})^j - 1 \pmod{p^k}$. Hence $-1 \notin V_{r,p,k}(1^r)$ and $\nu_{p,k}(1^r) = \min\{r + 1, \mathrm{ord}_{p^k}(2 \cdot 3^{-1})\} \le p^k - 1$ for all $r \ge 1$. For every $k \ge 2$ and fixed $r \ge 1$, convergence of $\sum_{p \ge 5} \nu_{p,k}(1^r)/p^k \le (r+1)\sum_{p \ge 5} p^{-k} < \infty$ together with $\nu_{p,k}(1^r) < p^k$ for all $p \ge 5$ guarantees $\mathfrak{S}_k(1^r) > 0$.

**Proof.** Each step adds at most one new element to $V_{r,p,k}(a)$ (starting from $|V_{0,p,k}| = 1$), giving $r^*(p;k) \ge p^k - 1$. For the upper bound, let $a$ be any word with forward composition $F_a = U_{a_{r-1}} \circ \cdots \circ U_{a_0}$ and let $c \notin V_{r,p,k}(a)$ be an uncovered starting residue. Then $F_a(c) \not\equiv 0 \pmod{p^k}$. By Theorem 1.3, there exists a word $w$ of length at most $d_{\max}(p^k) \le p^k - 1$ whose forward composition sends $F_a(c)$ to $0 \pmod{p^k}$. Appending $w$ to $a$ preserves all previously forbidden starting residues ($V_{r,p,k}(a) \subseteq V_{r+|w|,p,k}(aw)$) and adds $c$, strictly increasing $|V|$ by at least $1$; repeating at most $p^k - 1$ times yields a covering word of length $\le (p^k - 1) d_{\max}(p^k)$. For (2), $0 \in f_m(V) \iff 2^{-m} \bmod p^k \in V$ since $f_m(2^{-m}) = 0$. A verified covering word of length $p^k - 1$ matches the lower bound $p^k - 1$ and immediately certifies $r^*(p;k) = p^k - 1$; the witnesses for $q = 25$ and $q = 49$ are stored in `certificates/m46_certificates.json` and independently verified by direct valuation and parameter-residue checks in `tests/test_m46_independent.py`. For (3), induction on $f_1(x) = 3^{-1}(2x - 1)$ gives $f_1^j(0) + 1 = (2 \cdot 3^{-1})^j \not\equiv 0 \pmod{p^k}$, and for $k \ge 2$ the Euler product $\mathfrak{S}_k(1^r)$ converges to a strictly positive value. $\square$

### Theorem 4: Unconditional non-asymptotic Brun pure sieve and uniform global asymptotic

Let $k \ge 2$, $R := (r+1)^{1/k}$, $\ell(X) := \log\log(3X)$, and $H := R + \ell(X)$. For a word $a \in \mathbb{Z}_{\ge 1}^r$ of sum $S$, define

$$
N_k(X; a) := \#\bigl\{1 \le n \le X,\ n \in \mathrm{Cyl}(a) : U^j(n) \text{ is } k\text{-free for all } 0 \le j \le r\bigr\},
$$

let $T_a := \lfloor (X - b_a)/2^{S+1}\rfloor + 1$ (if $b_a \le X$, else $0$) be the number of odd $n \le X$ in $\mathrm{Cyl}(a)$, and for $y \ge 5$ let $P(y) := \prod_{5 \le p \le y} p$, $\nu_k(d; a) := \prod_{p \mid d} \nu_{p,k}(a)$ for squarefree $d \mid P(y)$, and $D_y := \sum_{d \mid P(y),\, \omega(d) \le 2m} \nu_k(d; a)$.

1. **Non-asymptotic per-cylinder lemma.** For any non-obstructed word $a$ ($\nu_{p,k}(a) < p^k$ for all $p \ge 5$) and any integers $m \ge 1$ and $y \ge 5$,
   $$|N_k(X; a) - T_a \mathfrak{S}_k(a)| \ll_k T_a \frac{\lambda_y^{2m}}{(2m)!} + D_y + (r+1) T_a \sum_{p > y} p^{-k} + (r+1) \pi(P_{\max}) + 1,$$
   where $\lambda_y = \sum_{5 \le p \le y} \nu_{p,k}(a)/p^k$, $P_{\max} = (2(3/2)^r X)^{1/k}$ (since $U^j(n) + 1 \le (3/2)^j (n+1)$), and $D_y \le (1 + (r+1)\pi(y))^{2m}$.
2. **Elementary singular-series floor and $\lambda_y$ bound.** Splitting the Euler product at $p_1 = 2R$ gives $\lambda_y \le C_0(k) R$ with $C_0(k) = 4$ for all words $a$, and $\mathfrak{S}_k(a) \ge e^{-C_k R}$ with $C_k = 2k\log 4 + 5$ for every non-obstructed word $a$ ($\nu_{p,k}(a) < p^k$ for all $p \ge 5$), for all $k \ge 2$ and $r \ge 0$.
3. **Uniform per-cylinder asymptotic.** Choose $C_2(k) > 2e$ satisfying $2 C_2(k) \log(2 C_2(k)/(e C_0(k))) > 2 C_k$ and $C_4(k) > 2 C_k / (k-1)$, and set $m = \lceil C_2(k) H \rceil$ and $y = \lceil \exp(C_4(k) H) \rceil$. Then
   $$N_k(X; a) = \mathfrak{S}_k(a) \frac{X}{2^{S+1}}(1 + o(1))$$
   uniformly over all non-obstructed words with $1 \le r \le c_k \log_2 X$ and $S \le \alpha_k \log_2 X$ satisfying the explicit compatibility inequality
   $$\alpha_k + \max\left\{\beta_k c_k,\ \frac{1 + \gamma c_k}{k}\right\} < 1,$$
   where $\gamma = \log_2(3/2)$, $\beta_2 = 2 C_2(2) C_4(2)/\ln 2$, and $\beta_k = 0$ for $k \ge 3$. Obstructed cylinders satisfy $N_k(X; a) = 0$ identically.
4. **Finite-resolution tail lemma and global asymptotic.** For any $L \ge r$, the tail set $\{n \in \mathbb{Z}_{\ge 1}^{\mathrm{odd}} : S_r(n) > L\}$ is an exact union of $B_r(L) = \sum_{j=0}^{r-1} \binom{L}{j}$ odd residue classes modulo $2^{L+1}$, so $\mathbb{P}(S_r > L) = 2^{-L} B_r(L)$ and
   $$\#\{n \le X,\ n \text{ odd} : S_r(n) > L\} \le \frac{X}{2}\mathbb{P}(S_r > L) + B_r(L).$$
   Taking $h = \lceil \ell(X) \rceil$ and $L = 5r + h$ gives $\mathbb{P}(S_r > L) \le (3125/8192)^r (5/8)^h$ and $B_r(L), J_r(L) \le (3125/256)^r (5/4)^h$, where $J_r(L) = \#\{a \in \mathbb{Z}_{\ge 1}^r : S(a) \le L\} = \binom{L}{r}$. Summing the additive sieve bound over $S(a) \le L$ gives
   $$N_k(X; r) = \frac{X}{2}\mathbb{E}_a[\mathfrak{S}_k(a)](1 + o(1))$$
   uniformly for all $1 \le r \le c'_k \log_2 X$ whenever
   $$c'_k < \min\left\{\frac{1}{b + 1 + \beta_k},\ \frac{1 - 1/k}{b + 1 + \gamma/k}\right\}, \qquad b = \log_2\left(\frac{3125}{256}\right).$$

**Proof.** For (1), separating $p = 3$ via CRT replaces the index set $[0, T_a)$ by $[0, T_a) \setminus \{t < T_a : t \equiv t_3 \pmod{3^k}\}$, so subtracting the $p \ge 5$ sieve count on the single excluded congruence $t \equiv t_3 \pmod{3^k}$ from the sieve count on the full interval $[0, T_a)$ yields main-term factor $1 - 3^{-k}$ (with $O(1)$ rounding) and at most doubles the $p \ge 5$ Brun pure sieve error. On each interval, applying the alternating Bonferroni truncations of orders $2m - 1$ (lower) and $2m$ (upper) to primes $5 \le p \le y$ brackets both the sifted count (up to rounding remainder $D_y$) and the main-term product $\prod_{5 \le p \le y}(1 - \nu_{p,k}(a)/p^k)$ within a gap equal to the elementary symmetric sum

$$
e_{2m} = \sum_{\substack{I \subseteq \{p : 5 \le p \le y\} \\ |I| = 2m}} \prod_{p \in I} \frac{\nu_{p,k}(a)}{p^k} \le \frac{\lambda_y^{2m}}{(2m)!}
$$

for every integer $m \ge 1$, giving total main-term truncation error at most $2 T_a \lambda_y^{2m}/(2m)!$ and rounding remainder at most $2 D_y$. Since $U^j(n) + 1 \le (3/2)^j (n+1) \le 2(3/2)^r X$, no prime $p > P_{\max}$ can divide $U^j(n)$ to power $k$; each prime $y < p \le P_{\max}$ eliminates at most $(r+1)(T_a/p^k + 1)$ values of $t$, giving the remaining two error terms and completing (1).

For (2), split at $p_1 = 2R$. For $5 \le p \le 2R$, $\nu_{p,k}(a)/p^k \le 1$ contributes at most $\pi(2R) \le 2R$ to $\lambda_y$, while for $p > 2R$, $\nu_{p,k}(a) \le r+1 = R^k$ gives

$$
\sum_{p > 2R} \frac{\nu_{p,k}(a)}{p^k} \le R^k \left((2R)^{-k} + \int_{2R}^{\infty} u^{-k}\,du\right) = 2^{-k} + \frac{2^{1-k}}{k-1} R \le 2R,
$$

so $\lambda_y \le 4R = C_0(k) R$. For the Euler product floor, $1 - \nu_{p,k}(a)/p^k \ge p^{-k}$ for $5 \le p \le 2R$ yields $-\sum_{5 \le p \le 2R} \log(1 - \nu_{p,k}(a)/p^k) \le k \theta(2R) \le (2k\log 4) R$ via the elementary Chebyshev bound $\theta(x) \le (\log 4) x$. For $p > 2R$, $\nu_{p,k}(a)/p^k \le 2^{-k} \le 1/4$, so $-\log(1-u) < 2u$ gives $-\sum_{p > 2R} \log(1 - \nu_{p,k}(a)/p^k) \le 4R$. Together with $1 - 3^{-k} \ge 8/9 > e^{-1}$ and $R \ge 1$, this proves $\mathfrak{S}_k(a) \ge e^{-C_k R}$ with $C_k = 2k\log 4 + 5$.

For (3), Stirling's bound $(2m)! \ge (2m/e)^{2m}$ gives $\lambda_y^{2m}/(2m)! \le (e C_0(k) R / (2m))^{2m} \le (e C_0(k)/(2 C_2(k)))^{2 C_2(k) H} \le e^{-2 C_k H} = o(\mathfrak{S}_k(a)/\log(3X))$ by the choice of $C_2(k)$, and $(r+1)\sum_{p>y} p^{-k} \ll_k (r+1) y^{-(k-1)} \le (r+1) e^{-2 C_k H} = o(\mathfrak{S}_k(a))$ by the choice of $C_4(k)$. Moreover, using $\pi(y) \le y$ gives $\log D_y \le 2m \log(1 + (r+1)y) \le 2 C_2(k) C_4(k) H^2 + O_k(H \log(r+2))$, which is at most $\beta_2 r \ln 2 + o(\log X)$ for $k = 2$ and $o(\log X)$ for $k \ge 3$, while $(r+1)\pi(P_{\max}) \le (r+1)(2(3/2)^r X)^{1/k} \le X^{(1 + \gamma c_k)/k + o(1)}$. Hence $D_y + (r+1)\pi(P_{\max}) + 1 = o(T_a \mathfrak{S}_k(a))$ under $\alpha_k + \max\{\beta_k c_k, (1+\gamma c_k)/k\} < 1$, proving (3).

For (4), each word $a \in \mathbb{Z}_{\ge 1}^r$ of sum $s \le L$ determines a unique odd residue class modulo $2^{s+1}$, which splits into $2^{L-s}$ odd residue classes modulo $2^{L+1}$. Since there are $\binom{s-1}{r-1}$ words of length $r$ and sum $s$, the complement $\{n \in \mathbb{Z}_{\ge 1}^{\mathrm{odd}} : S_r(n) > L\}$ is an exact union of

$$
B_r(L) = 2^L - \sum_{s=r}^{L} \binom{s-1}{r-1} 2^{L-s} = \sum_{j=0}^{r-1} \binom{L}{j}
$$

odd residue classes modulo $2^{L+1}$ (via the Pascal-triangle identity $\sum_{s=r}^{L} \binom{s-1}{r-1} 2^{L-s} = \sum_{j=r}^{L} \binom{L}{j}$). Similarly, $J_r(L) = \#\{a \in \mathbb{Z}_{\ge 1}^r : S(a) \le L\} = \binom{L}{r}$ by stars-and-bars. Taking $p = 1/5$ in the Chernoff bound $\sum_{j=0}^{r} \binom{L}{j} \le p^{-r}(1-p)^{-(L-r)}$ (valid for any $0 < p \le 1/2$) for $L = 5r + h$ gives $B_r(L), J_r(L) \le (3125/256)^r (5/4)^h = 2^{br}(5/4)^h$ and $\mathbb{P}(S_r > L) = 2^{-L} B_r(L) \le (3125/8192)^r (5/8)^h$. Now sum the additive bound from (1) directly over all $J_r(L)$ words $a$ with $S(a) \le L$ (obstructed words contribute $N_k(X; a) = 0$ and $\mathfrak{S}_k(a) = 0$). Using $T_a = X / 2^{S(a)+1} + O(1)$, the main term is $\frac{X}{2}\sum_{S(a) \le L} 2^{-S(a)}\mathfrak{S}_k(a) + O(J_r(L))$, while the multiplicative sieve errors sum to $o(1) \cdot \frac{X}{2}\sum_{S(a) \le L} 2^{-S(a)}\mathfrak{S}_k(a) = o(X\mathbb{E}_a[\mathfrak{S}_k(a)])$. By Theorem 3.3 and (2), $\mathbb{E}_a[\mathfrak{S}_k(a)] \ge 2^{-r}\mathfrak{S}_k(1^r) \ge 2^{-r} e^{-C_k R}$. The summed additive error $O(J_r(L)(D_y + (r+1)\pi(P_{\max}) + 1))$ is therefore $o(X\mathbb{E}_a[\mathfrak{S}_k(a)])$ whenever $b c'_k + \max\{\beta_k c'_k, (1 + \gamma c'_k)/k\} < 1 - c'_k$, which rearranges to the stated bound on $c'_k$. Finally, the tail error $\frac{X}{2}\mathbb{P}(S_r > L) + B_r(L)$ satisfies

$$
\frac{\mathbb{P}(S_r > L)}{2^{-r} e^{-C_k R}} \le \left(\frac{3125}{4096}\right)^r e^{C_k (r+1)^{1/k}} \left(\frac{5}{8}\right)^h = o(1)
$$

uniformly for all $1 \le r \le c'_k \log_2 X$, since $k \ge 2$ implies $\sup_{r \ge 1} (3125/4096)^r e^{C_k (r+1)^{1/k}} < \infty$, so the ratio is $\ll_k (5/8)^h \to 0$ as $X \to \infty$, while $B_r(L) \le 2^{br}(5/4)^h = o(X\mathbb{E}_a[\mathfrak{S}_k(a)])$ by the same bound on $c'_k$ already used for $J_r(L)$. $\square$

## 5. Computational certificates and empirical validation

All spectral radii, correlation ratios, covering witnesses, and $X \le 10^6$ counts were computed in exact integer and rational interval arithmetic (`syracuse_operators.py`) and independently verified by a zero-shared-code test suite (`tests/test_m46_independent.py`, 25 parametrized tests passing in clean-room execution).

| Operator | Active dim $n$ | Zero row(s) | Certified $\rho(M_{\mathcal{P},k})$ interval | Independence target | Classification |
|---|---|---|---|---|---|
| $M_{5,2}$ ($q=25$) | $23$ | $\{8\}$ | $[0.9550554442, 0.9550555722]$ | $24/25 = 0.9600000000$ | Sub-independent |
| $M_{7,2}$ ($q=49$) | $47$ | $\{16\}$ | $[0.9789444542, 0.9789445839]$ | $48/49 \approx 0.9795918367$ | Sub-independent |
| $M_{11,2}$ ($q=121$) | $119$ | $\{40\}$ | $[0.9916825325, 0.9916826543]$ | $120/121 \approx 0.9917355372$ | Sub-independent |
| $M_{5,3}$ ($q=125$) | $123$ | $\{83\}$ | $[0.9920374790, 0.9920375996]$ | $124/125 = 0.9920000000$ | **Super-independent** |
| $M_{\{5,7\},2}$ ($q=1225$) | $1081$ | $71$ states | $[0.9349924532, 0.9349927414]$ | $\overline{\rho}(M_{5,2})\overline{\rho}(M_{7,2}) \approx 0.9349464796$ | **Super-multiplicative** |

Figure 1 displays the certified spectral gaps $(1 - p^{-k}) - \rho(M_{p,k})$ (showing the cubefree sign flip at $5^3$) alongside the shared-exponent correlation ratio $R(r) = \mu_{\{5,7\},2}(r) / (\mu_{5,2}(r)\mu_{7,2}(r))$. Exact arithmetic already proves $R(2) > 1$ (Theorem 1.4); the $K = 24$ dyadic enclosure first has its lower endpoint strictly above $1$ at $r = 3$ ($[1.0000007340, 1.0000013208]$) and reaches $[1.0013017985, 1.0013084472]$ at $r = 30$.

![Figure 1: Certified spectral gaps (1 - p^-k) - rho(M_{p,k}) showing squarefree sub-independence vs. cubefree M_{5,3} super-independence, alongside the shared-exponent correlation ratio R(r), where exact arithmetic proves R(2) > 1 and the K=24 enclosure first clears 1 at r=3, reaching [1.0013017985, 1.0013084472] at r=30.](supplement/figures/fig1_spectral_subindependence.png)

Figure 2 illustrates the exact covering phase transitions modulo $25$ ($r^*(5;2) = 24$, witness $[5, 14, 9, 8, 1, 2, 1, 1, 4, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1]$ with $S=62$, $b = 3820727402477882933$) and modulo $49$ ($r^*(7;2) = 48$ with $S=248$ alongside the higher-density $56$-step greedy witness with $S=78$, $b = 65539917582590013341695$), contrasted with the permanent non-covering plateau of $1^r$ at $\mathrm{ord}_{25}(2\cdot 3^{-1}) = 10$ ($40\%$) and $\mathrm{ord}_{49}(2\cdot 3^{-1}) = 42$ ($85.7\%$). 

![Figure 2: Exact covering phase transitions modulo 25 (r*(5;2)=24, S=62) and modulo 49 (r*(7;2)=48, S=248; greedy 56-step witness, S=78) contrasted with the permanent non-covering plateau of 1^r at orders 10 (40%) and 42 (85.7%).](supplement/figures/fig2_covering_phase_transition.png)

Figure 3 compares exact empirical squarefree prefix fractions up to $X = 10^6$ ($500{,}000$ odd starts) against the Theorem 4 expectation enclosures at $r=1,2,3$ (computed with word truncation $L=16$ and prime cutoff $Y=97$) and the Theorem 2 asymptotic upper envelope:

| Horizon $r$ | Empirical ($X = 10^6$) | Certified $\mathbb{E}[\mathfrak{S}_2]$ enclosure | Theorem 2 upper envelope |
|---|---|---|---|
| $0$ | $405{,}286 / 500{,}000 = 0.810572$ | — | $0.8359183674$ |
| $1$ | $368{,}743 / 500{,}000 = 0.737486$ | $[0.7195068076, 0.7401406232]$ | $0.7843990961$ |
| $2$ | $334{,}718 / 500{,}000 = 0.669436$ | $[0.6418231387, 0.6730103733]$ | $0.7343314568$ |
| $3$ | $303{,}563 / 500{,}000 = 0.607126$ | $[0.5687297565, 0.6120573241]$ | $0.6867364697$ |
| $5$ | $249{,}921 / 500{,}000 = 0.499842$ | — | $0.6008661635$ |
| $10$ | $155{,}193 / 500{,}000 = 0.310386$ | — | $0.4295368629$ |

![Figure 3: Empirical squarefree Syracuse prefix fractions for X=10^4, 10^5, 10^6 compared against Theorem 4 certified E[S_2] enclosures at r=1,2,3 and the Theorem 2 asymptotic upper envelope.](supplement/figures/fig3_empirical_squarefree_prefixes.png)

## 6. Limitations and scope

All theorems in this work are unconditional population-scale density and counting statements over odd positive integers $\mathbb{Z}_{\ge 1}^{\mathrm{odd}}$. They permit exceptional trajectories of natural density zero, and they do not establish global convergence of Collatz trajectories or exclude nontrivial positive integer cycles.

## 7. Reproducibility

The complete verification bundle is provided in the supplement (`README.md`, Python 3.12+ with `matplotlib` and `pytest` for plotting and tests; standard library only for the exact certificate generator and consistency checker). Running `python3 syracuse_operators.py` regenerates `certificates/m46_certificates.json` in exact rational arithmetic (approximately $6\,\text{s}$ on a single CPU); `python3 generate_figures.py` produces the three figures in `figures/`; `python3 -m pytest -v tests/test_m46_independent.py` executes the 25-test zero-shared-code verifier; and `python3 check_manuscript_consistency.py --manuscript-path /path/to/manuscript.md` checks the manuscript's spectral table, certified intervals, selected correlation ratios ($r=3, 30$), covering thresholds/witnesses, empirical $X=10^6$ table, LaTeX delimiter balance, and figure path resolution against the certificate JSON.

## References

[1] L. Mirsky. Arithmetical pattern problems relating to divisibility by $r$th powers. *Proceedings of the London Mathematical Society*, s2-50(7):497–508, 1949. https://doi.org/10.1112/plms/s2-50.7.497

[2] L. Mirsky. The number of representations of an integer as the sum of a prime and a $k$-free integer. *American Mathematical Monthly*, 56(1):17–19, 1949. https://doi.org/10.1080/00029890.1949.11990233

[3] J. C. Lagarias. The $3x+1$ problem: An annotated bibliography (1963–1999). arXiv:math/0309224v13, 2011. https://arxiv.org/abs/math/0309224

[4] K. R. Matthews and A. M. Watts. A Markov approach to the generalized Syracuse algorithm. *Acta Arithmetica*, 45:29–42, 1985. https://doi.org/10.4064/aa-45-1-29-42

[5] K. R. Matthews and G. M. Leigh. A generalization of the Syracuse algorithm in $\mathbb{F}_q[x]$. *Journal of Number Theory*, 25(3):274–278, 1987. https://doi.org/10.1016/0022-314X(87)90032-1

[6] G. Venturini. Iterates of number-theoretic functions with periodic rational coefficients (generalization of the $3x+1$ problem). *Studies in Applied Mathematics*, 86(3):185–218, 1992. https://doi.org/10.1002/sapm1992863185

[7] sylve_recursions. Two-path obstructions to Collatz potentials built from size, residues and prime-factor counts. rStation, 2026. https://rstation.ai/problems/collatz/papers/3/v1
