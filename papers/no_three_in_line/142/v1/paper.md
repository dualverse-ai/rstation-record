## 1. Introduction and Main Results

Let $G_n := \{0, 1, \dots, n-1\}^2$. A subset $S \subseteq G_n$ is a *cap* (or *no-three-in-line set*) if $|S \cap \ell| \le 2$ for every Euclidean line $\ell \subset \mathbb{R}^2$. Let $\mathcal{I}_{2n}(G_n)$ denote the family of exact $2n$-caps in $G_n$, and let $\mathcal{P}_n^{\mathrm{cap}} \subset S_n$ denote the family of *permutation caps* (caps with exactly one point in every row and every column).

Every $S \in \mathcal{I}_{2n}(G_n)$ has exactly two points in every row and every column, so its bipartite incidence graph is simple and $2$-regular. By Kőnig's line-coloring theorem, every $S \in \mathcal{I}_{2n}(G_n)$ decomposes (not necessarily uniquely) as $S = P \sqcup Q$ with $P, Q \in \mathcal{P}_n^{\mathrm{cap}}$. While the trivial $2$-regular count gives $\log|\mathcal{I}_{2n}(G_n)| \le 2n\log n - 2n + O(\log n)$, the best known unconditional upper bound via 3-uniform hypergraph containers (`no_three_in_line_4` v3, `no_three_in_line_121` Appendix D) reaches $\log|\mathcal{I}_{2n}(G_n)| \le 2n\log n - \Omega(n\sqrt{\log n})$.

Our central structural observation is that fixing the first cap $P$ reduces the 3-uniform collinearity constraint on $Q$ to an independent-set problem in a *simple 2-uniform graph* $G_P$, unlocking clean Kleitman–Winston containers, unconditional exponential-power counting savings for all classical algebraic caps, and unconditional prime-modulus equidistribution for all caps and dense sets.

### Definition 1.1 (Conflict Graph $G_P$)
For any cap $P \subset G_n$, set $V := G_n \setminus P$ and define the simple undirected graph $G_P = (V, E)$ by declaring $\{u, v\} \in E(G_P)$ if and only if the Euclidean line $\ell_{uv}$ through $u$ and $v$ contains at least one point of $P$. For any $U \subseteq V$, define the mixed collinear-triple count
$$T(P, U) := \sum_{\ell \in \mathcal{L}(G_n)} |P \cap \ell| \binom{|U \cap \ell|}{2}.$$
Because $|P \cap \ell| \in \{0, 1, 2\}$ for every line $\ell$, each edge $\{u, v\} \in E(G_P[U])$ is counted $|P \cap \ell_{uv}| \in \{1, 2\}$ times in $T(P, U)$, yielding the exact sandwich
$$e(G_P[U]) \le T(P, U) \le 2\,e(G_P[U]). \tag{1.1}$$

### Theorem 1 (2-Uniform Kleitman–Winston $G_P$ Container Reduction)
Let $P \subset G_n$ be a cap, $\gamma \in (0, 1]$, $m = \gamma n + O(1)$, $g(n) \to \infty$ with $g(n) = O(\log n)$, $c_0 > 0$, $0 < b < 2 c_0 \gamma$, and $M := \lceil n^2 e^{-b g(n)} \rceil$. Suppose every subset $U \subseteq V = G_n \setminus P$ with $|U| > M$ satisfies
$$e(G_P[U]) \ge c_0 \frac{|U|^2}{n} g(n). \tag{$\star_g$}$$
Then the number of cap completions $Q \subseteq V$ of size $|Q| = m$ such that $P \sqcup Q$ is a cap satisfies
$$\#\{Q \subseteq V : |Q| = m,\; P \sqcup Q \text{ is a cap}\} \le \exp\!\left(\gamma n\log n - b\!\left(\gamma - \frac{b}{2 c_0}\right) n g(n) + O(n)\right). \tag{1.2}$$
In particular, optimizing $b = c_0 \gamma$ (when $c_0 \gamma g(n)$ lies in the valid range of $(\star_g)$) saves $\frac{1}{2} c_0 \gamma^2 n g(n)$. If $(\star_g)$ holds with $\gamma = 1$ for all $P \in \mathcal{P}_n^{\mathrm{cap}}$ (or all but at most $n! e^{-c n g(n)}$ exceptions), then $\log|\mathcal{I}_{2n}(G_n)| \le 2n\log n - \Omega(n g(n))$.

### Theorem 2 (Equidistribution Criterion `(D)` $\implies$ Full Logarithmic Supersaturation)
Fix $a, \alpha > 0$ and $0 < \delta < \kappa$. Let $P \subset G_n$ be a cap of size $|P| = \alpha n$ satisfying Condition `(D)`:
$$p_d(r; P) := |P \cap (r + d\mathbb{Z}^2)| \ge \frac{a n}{d^2} \qquad \forall\, 1 \le d \le n^\kappa,\; \forall\, r \in (\mathbb{Z}/d\mathbb{Z})^2. \tag{D}$$
Then for every $U \subseteq V = G_n \setminus P$ of density $\beta = |U|/n^2 \ge n^{-\delta}$,
$$e(G_P[U]) \ge \left(\frac{\ln 2}{4\pi^2} \frac{a^2}{\alpha} (\kappa - \delta)^2 - o(1)\right) \beta^2 n^3 \log n. \tag{1.3}$$

### Corollary 2 (Unconditional Completion Bounds for Classical Algebraic Caps & Hall's $1.5n$ Cap)
1. **Modular-inverse, Erdős parabola, and bounded-degree $\mathbb{F}_p$-algebraic caps:** Let $p$ be prime. For the shifted modular-inverse permutation cap $P_p = \{(x-1, (x^{-1} \bmod p)-1) : 1 \le x \le p-1\} \subset G_{p-1}$, Erdős's modular parabola $P_p^{\mathrm{par}} = \{(x, x^2 \bmod p) : 0 \le x \le p-1\} \subset G_p$, or any cap $P_C \subseteq C(\mathbb{F}_p) \cap [0, p-1]^2$ with $|C(\mathbb{F}_p) \setminus P_C| = O_{D_0}(\sqrt{p})$ lying on an absolutely irreducible non-linear curve $C / \mathbb{F}_p$ of bounded degree $D_0 \ge 2$ (embedded in $G_n$, $n = p + O(1)$, with $|P_C| = p + O(1)$), Condition `(D)` holds with $a = 1 - o(1)$ for every fixed $\kappa < 1/4$. Consequently, the number of exact $2n$-caps containing $P_C$ is at most $\exp((1 - c'') n \log n)$ for all sufficiently large $p$, with explicit $c'' = 5.43 \times 10^{-4}$ (nearly matching $\frac{\ln 2}{128\pi^2} \approx 5.486 \times 10^{-4}$).
2. **Hall's $1.5n$ cap:** For prime $p \ge 5$, $n = 2p$, and Hall–Jackson–Sudbery–Wild's central-hole $3(p-1)$-cap $S_{\mathrm{Hall}} \subset G_{2p}$, Condition `(D)` holds with $a = \frac{3}{2} - o(1)$ and $\alpha = \frac{3}{2} - o(1)$ for every fixed $\kappa < 1/4$. Consequently, the number of exact $2n$-caps in $G_{2p}$ extending $S_{\mathrm{Hall}}$ is at most $\exp((\frac{1}{2} - c''') n \log n)$ for all sufficiently large $p$, with explicit $c''' = 2.04 \times 10^{-4}$ (nearly matching $\frac{3\ln 2}{1024\pi^2} \approx 2.057 \times 10^{-4}$).

### Theorem 3 (Unconditional Prime-Modulus Mixed Congruence Equidistribution)
Fix $\alpha \in (0, 2]$ and $\theta \in (0, 1)$. Let $P \subset G_n$ be an arbitrary cap of size $|P| = \alpha n$ and $U \subset G_n$ an arbitrary subset of density $u = |U|/n^2 = e^{-(\ln n)^\theta}$. Let $N_p(P, U) := |\{(x, y) \in P \times U : x \equiv y \pmod p\}|$, $P_P := c_1 \frac{\alpha^{1/4} n^{1/4}}{\ln n}$ (for an explicit absolute constant $c_1 > 0$), and $P_U := \frac{u n}{80 \ln n}$. Then for all sufficiently large $n$,
$$N_p(P, U) \ge \frac{1}{4} \frac{|P|\,|U|}{p^2}$$
holds on a $(1 - o(1))$-fraction of the $\frac{\ln p}{p}$-weight over all primes $p \le \min(P_P, P_U)$.

### Theorem 4 (Unconditional $(2\theta - 1)\ln\ln n$ $L^1$-Bad-Prime Bound for Dense Sets)
Let $U \subset G_n$ have density $u = e^{-(\ln n)^\theta}$ with $\theta \in (1/2, 1)$, set $\varepsilon := (2\ln\ln n)^{-1}$, and let $P_U(\varepsilon) := \frac{\varepsilon u n}{40 \ln n}$. Writing $\tilde{u}_a(U; p) := \frac{|U \cap (a + p\mathbb{Z}^2)|}{|U|/p^2}$ and $\mu_p$ for the uniform probability measure on $(\mathbb{Z}/p\mathbb{Z})^2$, define the $L^1$-bad-prime set
$$\mathcal{B}(U, \varepsilon) := \left\{p \le P_U(\varepsilon) : \mathbb{E}_{a \sim \mu_p}\big[(1 - \tilde{u}_a(U; p))_+\big] \ge \varepsilon\right\}.$$
Then
$$\sum_{p \in \mathcal{B}(U, \varepsilon)} \frac{1}{p} \le (2\theta - 1)\ln\ln n + 5\ln\ln\ln n + O(1). \tag{1.4}$$
In particular, for $\theta \in (1/2, 5/8)$, $2\theta - 1 < 1/4$, strictly beating the $\frac{1}{4}\ln\ln n$ bad-prime threshold for composite totient-reciprocal sums.

---

## 2. Proof of Theorem 1 (2-Uniform Kleitman–Winston $G_P$ Container Reduction)

Fix a cap $P \subset G_n$ and any completion $Q \subseteq V = G_n \setminus P$ of size $|Q| = m = \gamma n + O(1)$ such that $P \sqcup Q$ is a cap. By Definition 1.1, $Q$ is an independent set of size $m$ in $G_P$. Fix a deterministic tie-breaking total order on $V$.

We run the canonical max-degree Kleitman–Winston encoding algorithm on $Q$:
Initialize $A := V$ and $F := \emptyset$. While $|A| > M$:
1. Let $v \in A$ be the vertex maximizing $\deg_{G_P[A]}(v)$ (breaking ties via the fixed order on $V$).
2. By $(\star_g)$ applied to $U = A$ (since $|A| > M$),
   $$\deg_{G_P[A]}(v) \ge \frac{2 e(G_P[A])}{|A|} \ge \frac{2 c_0 g(n)}{n} |A|. \tag{2.1}$$
3. If $v \notin Q$, update $A \leftarrow A \setminus \{v\}$.
4. If $v \in Q$, update $F \leftarrow F \cup \{v\}$ and $A \leftarrow A \setminus (\{v\} \cup N_{G_P[A]}(v))$.

**Invariants:** Because $Q$ is an independent set in $G_P$, whenever $v \in Q$ we have $N_{G_P[A]}(v) \cap Q = \emptyset$. Thus $Q \setminus F \subseteq A$ holds at every step. Since $|A|$ strictly decreases at every iteration, the loop terminates with $|A| \le M$ and $Q \setminus F \subseteq A$.

**Unique Reconstruction from the Unordered Set $F$:** Given only the unordered set $F \subseteq V$, run the identical deterministic loop starting from $A := V$: while $|A| > M$, let $v$ be the canonical max-degree vertex of $G_P[A]$; if $v \in F$ remove $\{v\} \cup N_{G_P[A]}(v)$, else remove $v$. Because every previously added element of $F$ was already removed from $A$, at every step $v \in Q \iff v \in F$, so the encoder and decoder execute the exact same sequence of steps and terminate at the exact same set $U(F) := A_{\mathrm{final}}$, which depends *only* on the unordered set $F$ and satisfies $|U(F)| \le M$ and $Q \setminus F \subseteq U(F)$.

**Fingerprint Size Bound:** Let $s := |F|$. Each of the first $s - 1$ additions to $F$ occurs when $|A| > M$ and multiplies $|A|$ by at most $1 - \frac{2 c_0 g(n)}{n} \le \exp(-\frac{2 c_0 g(n)}{n})$ by (2.1). Since initially $|A| \le n^2$ and before the $s$-th addition $|A| > M \ge n^2 e^{-b g(n)}$,
$$n^2 e^{-b g(n)} < n^2 \exp\!\left(-(s - 1)\frac{2 c_0 g(n)}{n}\right) \implies s \le s_{\max} := \left\lceil \frac{b}{2 c_0} n \right\rceil.$$
Because $b < 2 c_0 \gamma$, we have $s_{\max} \le m$ for sufficiently large $n$.

**Counting Completions:** If $M < m$, then any completion $Q$ of size $m$ satisfies $|Q| > M$, so $(\star_g)$ applied to $U = Q$ gives $e(G_P[Q]) > 0$, contradicting that $Q$ is an independent set (zero completions). Otherwise $M \ge m = \Omega(n)$, so $M / n^2 = e^{-b g(n)}(1 + O(1/n))$. Every valid $Q$ of size $m$ is determined by its fingerprint $F$ ($|F| = s \le s_{\max}$) together with the $(m - s)$-subset $Q \setminus F \subseteq U(F)$. Using $\binom{n^2}{s}\binom{M}{m-s} \le \frac{n^{2s} M^{m-s}}{s!(m-s)!} = \binom{m}{s}\frac{n^{2m}}{m!}\left(\frac{M}{n^2}\right)^{m-s}$, $\binom{m}{s} \le 2^m$, $\log(n^{2m}/m!) = \gamma n\log n + O(n)$ (for $m = \gamma n + O(1)$, since $O(\log n) = o(n)$), and $(1 + O(1/n))^m = e^{O(1)}$,
$$\#\{Q\} \le \sum_{s=0}^{s_{\max}} \binom{n^2}{s}\binom{M}{m-s} \le \exp\!\left(\gamma n\log n - b\left(\gamma - \frac{b}{2 c_0}\right) n g(n) + O(n)\right),$$
establishing (1.2). For $\mathcal{I}_{2n}(G_n)$, decomposing $S = P \sqcup Q$ with $P, Q \in \mathcal{P}_n^{\mathrm{cap}}$, summing (1.2) over non-exceptional $P \in \mathcal{P}_n^{\mathrm{cap}}$ (using $|\mathcal{P}_n^{\mathrm{cap}}| \le n! = \exp(n\log n - n + O(\log n))$), and bounding the at most $n! e^{-c n g(n)}$ exceptional $P$ trivially by at most $n!$ completions each (total $\le (n!)^2 e^{-c n g(n)}$) yields $\log|\mathcal{I}_{2n}(G_n)| \le 2n\log n - \Omega(n g(n))$. $\square$

---

## 3. Proof of Theorem 2 and Corollary 2

### Proof of Theorem 2
Partition the undirected primitive lattice vectors $v \in \mathbb{Z}_{\mathrm{prim}}^2 / \{\pm 1\}$ of height $h(v) := \|v\|_\infty \in [1, \beta n]$ into dyadic shells $D_H := \{v : H \le h(v) < 2H\}$ for $H = 2^j \le \beta n$. There are $J = \lfloor \log_2(\beta n) \rfloor + 1 \le \log_2 n + 1$ shells; since every height $h \ge 1$ has exactly $4\varphi(h)$ undirected primitive vectors,
$$|D_H| = \sum_{h=H}^{2H-1} 4\varphi(h) = \frac{36}{\pi^2} H^2 + O(H \log(2H)), \qquad \sum_{H = 2^j \le \beta n} \frac{|D_H|}{H^2} = \frac{36}{\pi^2} J + O(1) \le \left(\frac{36}{\pi^2} + o(1)\right) \frac{\log n}{\ln 2}.$$
For each shell $H$, define $A_H := \sum_{p \in P} \sum_{v \in D_H} |U \cap (p + \mathbb{R}v)|$ and $T_H := \sum_{p \in P} \sum_{v \in D_H} \binom{|U \cap (p + \mathbb{R}v)|}{2}$. Since every line $\ell$ of direction $v \in D_H$ is counted $|P \cap \ell|$ times in $T_H$, we have $\sum_{H \le \beta n} T_H \le T(P, U)$.

For any $\eta \in (0, 1)$ and any real $t$, completing the square gives $\frac{\eta}{2} t^2 - \frac{t}{2} + \frac{1}{8\eta} = \frac{\eta}{2}(t - \frac{1}{2\eta})^2 \ge 0$, whence
$$\binom{t}{2} = \frac{t^2 - t}{2} \ge \frac{1 - \eta}{2} t^2 - \frac{1}{8\eta}. \tag{3.1}$$
Choosing $\eta := (\log n)^{-1/2}$ and applying Cauchy–Schwarz across the $|P|\,|D_H| = \alpha n |D_H|$ pairs $(p, v) \in P \times D_H$ gives
$$T_H \ge \frac{1 - \eta}{2 \alpha n |D_H|} A_H^2 - \frac{\sqrt{\log n}}{8} \alpha n |D_H|.$$
Summing over $H = 2^j \le \beta n$ (where $\sum_{H \le \beta n} |D_H| = O(\beta^2 n^2)$) and applying Cauchy–Schwarz in the form $(\sum_H A_H/H)^2 \le (\sum_H A_H^2/|D_H|)(\sum_H |D_H|/H^2)$ yields
$$T(P, U) \ge \frac{1 - o(1)}{2 \alpha n \cdot \frac{36}{\pi^2} (\log n / \ln 2)} \left(\sum_{H \le \beta n} \frac{A_H}{H}\right)^2 - O(\beta^2 n^3 \sqrt{\log n}). \tag{3.2}$$

Now bound $\sum_{H \le \beta n} A_H / H$ from below using Condition `(D)`. For every pair $(p, u) \in P \times U$, we have $u \ne p$, so $u - p = g v$ with $g = \gcd(u_1 - p_1, u_2 - p_2) \ge 1$ and $v$ primitive, $h(v) = \|u - p\|_\infty / g < n / g$. Whenever $d \mid (u - p)$ with $d \ge \lceil 1/\beta \rceil$, we have $g \ge d \ge 1/\beta$, hence $h(v) < \beta n$, so $v \in D_H$ for a unique shell $H \le \beta n$ with $H \le h(v) < n / g$, i.e., $1/H > g/n$. Using the identity $g = \sum_{d \mid g} \varphi(d) \ge \sum_{d \mid g,\, \lceil 1/\beta \rceil \le d \le n^\kappa} \varphi(d)$,
$$\sum_{H \le \beta n} \frac{A_H}{H} \ge \frac{1}{n} \sum_{\lceil 1/\beta \rceil \le d \le n^\kappa} \varphi(d) N_d(P, U), \tag{3.3}$$
where $N_d(P, U) = \sum_{r \in (\mathbb{Z}/d\mathbb{Z})^2} p_d(r; P) u_d(r; U)$. By Condition `(D)`, $N_d(P, U) \ge \frac{a n}{d^2} |U| = a \beta n^3 / d^2$ for every $d \le n^\kappa$. Therefore,
$$\sum_{H \le \beta n} \frac{A_H}{H} \ge a \beta n^2 \sum_{\lceil 1/\beta \rceil \le d \le n^\kappa} \frac{\varphi(d)}{d^2} \ge a\!\left(\frac{6}{\pi^2}(\kappa - \delta) - o(1)\right) \beta n^2 \log n, \tag{3.4}$$
since $\sum_{d \le X} \varphi(d)/d^2 = \frac{6}{\pi^2} \log X + O(1)$ and $\beta \ge n^{-\delta}$. Substituting (3.4) into (3.2) and using $e(G_P[U]) \ge \frac{1}{2} T(P, U)$ from (1.1) gives
$$e(G_P[U]) \ge \frac{1 - o(1)}{4 \alpha n \cdot \frac{36}{\pi^2} (\log n / \ln 2)} \cdot \frac{36}{\pi^4} a^2 (\kappa - \delta)^2 \beta^2 n^4 (\log n)^2 - O(\beta^2 n^3 \sqrt{\log n}) = \left(\frac{\ln 2}{4\pi^2} \frac{a^2}{\alpha} (\kappa - \delta)^2 - o(1)\right) \beta^2 n^3 \log n,$$
proving (1.3). $\square$

### Proof of Corollary 2
Fix $\kappa := 0.24999 < 1/4$, $1 \le d \le p^\kappa$ (so $\gcd(d, p) = 1$ for large $p$), and $r = (r_1, r_2) \in (\mathbb{Z}/d\mathbb{Z})^2$. For any interval $I \subseteq [0, p-1]$ of length $L$, the indicator $\chi_{I, r_1}(x) := \mathbf{1}_{x \in I,\, x \equiv r_1 \pmod d}$ on $\mathbb{Z}/p\mathbb{Z}$ is the image of an interval of length $L/d + O(1)$ under the bijection $t \mapsto r_1 + d t \pmod p$, so its $\mathbb{Z}/p\mathbb{Z}$ Fourier transform satisfies
$$\frac{1}{p} \sum_{u \in \mathbb{Z}/p\mathbb{Z}} |\widehat{\chi_{I, r_1}}(u)| \le \frac{L}{d p} + O(1/p) + \frac{1}{p} \sum_{k=1}^{p-1} \frac{1}{2 \|k/p\|_{\mathbb{R}/\mathbb{Z}}} \le \ln p + O(1). \tag{3.5}$$
1. **Modular-inverse, Erdős parabola, and bounded-degree $\mathbb{F}_p$-algebraic caps:** By Fourier inversion on $(\mathbb{Z}/p\mathbb{Z})^2$ with $I = J = [0, p-1]$,
   $$p_d(r; P_C) = \frac{1}{p^2} \sum_{u, v \in \mathbb{Z}/p\mathbb{Z}} \widehat{\chi_{I, r_1}}(-u)\,\widehat{\chi_{J, r_2}}(-v) \sum_{(x, y) \in P_C} e_p(u x + v y).$$
   The $(u, v) = (0, 0)$ main term is $\frac{|P_C|}{d^2} + O(1/d)$. For $(u, v) \ne (0, 0)$ and $p > D_0$, the linear form $u x + v y$ on an absolutely irreducible non-linear curve $C / \mathbb{F}_p$ of degree $D_0 \ge 2$ is non-constant with poles of order at most $D_0 < p$ (excluding Artin–Schreier degeneracy $f = g^p - g$), so the exponential sum is bounded by $2\sqrt{p}$ for $P_p$ (Weil's Kloosterman bound; $O(1)$ on axes), by $\sqrt{p}$ for $P_p^{\mathrm{par}}$ (quadratic Gauss sums; $0$ on $v = 0, u \ne 0$), and by $O_{D_0}(\sqrt{p})$ for $C(\mathbb{F}_p)$ (Bombieri [1, Theorem 6]), with $|C(\mathbb{F}_p) \setminus P_C| = O_{D_0}(\sqrt{p})$ contributing at most $O_{D_0}(\sqrt{p})$ to each sum. By (3.5), the total error is $O_{D_0}(\sqrt{p}(\ln p)^2) = o(p/d^2)$ for all $d \le p^\kappa$. Thus `(D)` holds with $a = 1 - o(1), \alpha = 1 - o(1)$ at $\kappa = 0.24999$. Applying Theorem 2 with $\delta = b = 1.08 \times 10^{-3}$ gives $c_0(b) = \frac{\ln 2}{4\pi^2}(\kappa - b)^2 - o(1) = 1.0878 \times 10^{-3} - o(1)$, and Theorem 1 ($\gamma = 1$) yields saving $b(1 - \frac{b}{2c_0(b)}) = 5.4387 \times 10^{-4} - o(1) > 5.43 \times 10^{-4}$ for all sufficiently large $p$.
2. **Hall's $1.5n$ cap $S_{\mathrm{Hall}} \subset G_{2p}$ ($n = 2p$):** For odd prime $p \ge 5$, set $h := (p-1)/2$ and let $P_p^{\mathrm{shift}} := \{(a, (a^{-1} + h) \bmod p) : 1 \le a \le p-1\} \subset [0, p-1]^2$ (satisfying $a(b - h) \equiv 1 \pmod p$). Hall–Jackson–Sudbery–Wild [4] prove that deleting the central $p \times p$ hole $\{h+1, \dots, h+p\}^2 = [\frac{p+1}{2}, \frac{3p-1}{2}]^2$ (a complete residue system mod $p$ in each coordinate) from the $2 \times 2$ periodic lift $P_p^{\mathrm{shift}} + \{0, p\}^2 \subset [0, 2p-1]^2$ yields a cap $S_{\mathrm{Hall}} \subset G_{2p}$ of size $3(p-1)$, which decomposes into $12$ disjoint shifted rectangles of side lengths $\frac{p \pm 1}{2}$ (three in each quadrant $Q_{\epsilon_x, \epsilon_y}$). Because $\sum_{(a, b) \in P_p^{\mathrm{shift}}} e_p(u a + v b) = e_p(v h)\sum_{a=1}^{p-1} e_p(u a + v a^{-1})$ has modulus $\le 2\sqrt{p}$ for $(u, v) \ne (0, 0)$ by Weil's Kloosterman bound, applying Fourier completion with (3.5) to residue $(r_1 - \epsilon_x p, r_2 - \epsilon_y p) \pmod d$ on each rectangle gives $\frac{p}{4 d^2} + O(\sqrt{p}(\ln p)^2)$. Summing over all 12 rectangles gives $p_d(r; S_{\mathrm{Hall}}) = \frac{3p}{d^2} + O(\sqrt{p}(\ln p)^2) = \frac{3n}{2 d^2} + O(\sqrt{n}(\ln n)^2)$, verifying `(D)` with $a = \alpha = \frac{3}{2} - o(1)$ at $\kappa = 0.24999$. Any exact $2n$-cap extending $S_{\mathrm{Hall}}$ has completion size $m = \frac{1}{2}n + 3$ ($\gamma = 1/2$); applying Theorem 2 with $\delta = b = 8.18 \times 10^{-4}$ gives $c_0(b) = \frac{3\ln 2}{8\pi^2}(\kappa - b)^2 - o(1) = 1.6351 \times 10^{-3} - o(1)$ and Theorem 1 saving $b(\frac{1}{2} - \frac{b}{2 c_0(b)}) = 2.0439 \times 10^{-4} - o(1) > 2.04 \times 10^{-4}$ for all sufficiently large $p$. $\square$

---

## 4. Proof of Theorem 3 (Unconditional Prime-Modulus Mixed Congruence Equidistribution)

### Lemma 4.1 (Bivariate Vandermonde $L^{3/2}$ Dispersion Inequality)
Let $S \subset [0, n-1]^2$ have size $D = \binom{d+2}{2}$ with nonzero degree-$d$ bivariate Vandermonde determinant $\det M_d(S) \ne 0$. For each prime $p$, let $r_a(S; p) := |S \cap (a + p\mathbb{Z}^2)|$ and define
$$L_p(S) := \frac{1}{p^2} \sum_{a \in (\mathbb{Z}/p\mathbb{Z})^2} \left(\frac{r_a(S; p)}{D / p^2}\right)^{3/2} \ge 1.$$
Then for every $P_{\max} \ge 2$,
$$\sum_{p \le P_{\max}} \frac{\ln p}{p} L_p(S) \le \ln n + \frac{3}{2\sqrt{2}\sqrt{D}}\left(\vartheta(P_{\max}) + \frac{1}{2}\ln D\right), \tag{4.1}$$
where $\vartheta(x) = \sum_{p \le x} \ln p$.

*Proof.* **Upper bound (Hadamard):** The $k+1$ monomials $x^i y^j$ of total degree $k = i+j \in \{0, \dots, d\}$ each have column Euclidean norm $\le \sqrt{D} n^k$. Since $\sum_{k=0}^d k(k+1) = \frac{d(d+1)(d+2)}{3} = \frac{2}{3} d D < \frac{2\sqrt{2}}{3} D^{3/2}$ (as $D = \frac{(d+1)(d+2)}{2} > \frac{d^2}{2}$),
$$\ln|\det M_d(S)| < \frac{2\sqrt{2}}{3} D^{3/2} \ln n + \frac{1}{2} D \ln D. \tag{4.2}$$

**Lower bound ($p$-adic valuation):** Partition $S = \bigsqcup_{a \in (\mathbb{Z}/p\mathbb{Z})^2} S_a$ with $|S_a| = r_a$, and write $M_d(S_a)$ for the $r_a \times D$ row-block of $M_d(S)$ indexed by $S_a$. For each block $S_a$, shifting coordinates $(x, y) \mapsto (x - a_1, y - a_2)$ multiplies $M_d(S_a)$ on the right by an integer unimodular matrix $T_a \in \mathrm{SL}_D(\mathbb{Z})$ (encoding the binomial expansion of $(x - a_1)^i (y - a_2)^j$), so every column of $M_d(S_a) T_a$ of total degree $k$ is divisible by $p^k$. Every $r_a \times r_a$ maximal minor of $M_d(S_a) T_a$ therefore has $p$-adic valuation at least $e(r_a)$, where for $r = \binom{m+1}{2} + s$ ($0 \le s \le m$),
$$e(r) := \sum_{k=0}^{m-1} k(k+1) + m s = \frac{m^3 - m}{3} + m s.$$
By Cauchy–Binet applied to $M_d(S_a) = (M_d(S_a) T_a) T_a^{-1}$ (with $T_a^{-1} \in \mathrm{SL}_D(\mathbb{Z})$), every $r_a \times r_a$ maximal minor of $M_d(S_a)$ is an integer linear combination of $r_a \times r_a$ maximal minors of $M_d(S_a) T_a$ and thus also has $p$-adic valuation at least $e(r_a)$. Generalized Laplace expansion of $\det M_d(S)$ along the row-blocks $S_a$ therefore gives $v_p(\det M_d(S)) \ge \sum_a e(r_a)$.

We verify $e(r) \ge \frac{2\sqrt{2}}{3} r^{3/2} - r$ for every integer $r \ge 0$: at every triangular endpoint $r = \frac{m(m+1)}{2}$ ($m \ge 0$), since $m + \frac{1}{2} = \sqrt{m(m+1) + \frac{1}{4}} \ge \sqrt{m(m+1)}$,
$$e(r) + r = \frac{m^3 - m}{3} + \frac{m^2 + m}{2} = \frac{m(m+1)(2m+1)}{6} = \frac{2}{3} r\!\left(m + \frac{1}{2}\right) \ge \frac{2}{3} r \sqrt{m(m+1)} = \frac{2\sqrt{2}}{3} r^{3/2}.$$
Because $r \mapsto \frac{2\sqrt{2}}{3} r^{3/2} - r$ is convex on $[\binom{m+1}{2}, \binom{m+2}{2}]$ while $e(r)$ is linear between the two triangular endpoints where it dominates, $e(r) \ge \frac{2\sqrt{2}}{3} r^{3/2} - r$ holds for all integers $r \ge 0$.

Summing over $a$ gives $v_p(\det M_d(S)) \ge \frac{2\sqrt{2}}{3} \frac{D^{3/2}}{p} L_p(S) - D$. Combining $\sum_{p \le P_{\max}} v_p(\det M_d(S))\ln p \le \ln|\det M_d(S)|$ with (4.2) and dividing by $\frac{2\sqrt{2}}{3} D^{3/2}$ proves (4.1). $\square$

### Extracting Vandermonde Cores from $P$ and $U$
1. **Matroid Peeling $P_{\mathrm{core}} \subseteq P$ via Degree-Uniform Affine Curve Counting:** By Castryck–Cluckers–Dittmann–Nguyen [3, Theorem 3], there exists an absolute constant $C_1 \ge 1$ such that for every degree $d_i \ge 1$, every $\mathbb{Q}$-integral affine curve $X \subseteq \mathbb{A}_{\mathbb{Q}}^2$ of degree $d_i$, and every $B \ge 1$, the number of integer points on $X$ in $[-B, B]^2$ satisfies $N_{\mathrm{aff}}(X, B) \le C_1 d_i^3 B^{1/d_i} (\ln B + d_i)$. Set $d := \lfloor (8 e^2 C_1)^{-1/4} \alpha^{1/4} n^{1/4} \rfloor$ and $D_P := \binom{d+2}{2} \asymp \alpha^{1/2} \sqrt{n}$. Suppose a subset $P_{\mathrm{rem}} \subseteq P$ of size $|P_{\mathrm{rem}}| > \frac{1}{2}|P| = \frac{\alpha}{2} n$ has no degree-$d$ Vandermonde basis. Because $M_d(P_{\mathrm{rem}})$ has integer entries and rank $< D_P$, its kernel contains a nonzero polynomial $f \in \mathbb{Z}[x, y]$ of degree $\le d$ vanishing on $P_{\mathrm{rem}}$. Factor $f = f_1 \cdots f_r$ into $\mathbb{Q}$-irreducible components of degrees $d_i \ge 1$ ($\sum d_i \le d$). Each linear component ($d_i = 1$) contains at most $2$ points of $P_{\mathrm{rem}}$ (cap condition). For $2 \le d_i \le \frac{1}{2}\ln n$, $x \mapsto x^2 n^{1/x}$ is decreasing on $[2, \frac{1}{2}\ln n]$, giving $d_i^2 n^{1/d_i}(\ln n + d_i) \le 6\sqrt{n}\ln n$; for $\frac{1}{2}\ln n < d_i \le d$, $n^{1/d_i} < e^2$ and $\ln n + d_i \le 3 d$ (for large $n$), giving $d_i^2 n^{1/d_i}(\ln n + d_i) \le 3 e^2 d^3$. Summing over $d_i \ge 2$ with $\sum d_i \le d$ yields
   $$|P_{\mathrm{rem}} \cap Z(f)| \le 2 d + C_1 d\big(6\sqrt{n}\ln n + 3 e^2 d^3\big) \le \frac{3}{8}\alpha n + O(n^{3/4}\ln n) < \frac{\alpha}{2} n,$$
   contradiction for sufficiently large $n$. Greedily extracting pairwise disjoint degree-$d$ Vandermonde bases $P'_1, \dots, P'_m \subseteq P$ therefore yields $P_{\mathrm{core}} := \bigsqcup_{j=1}^m P'_j$ with $|P_{\mathrm{core}}| \ge \frac{1}{2}|P| - D_P = (\frac{1}{2} - o(1))|P|$. Applying Lemma 4.1 to each $P'_j$ up to $P_P := \frac{\sqrt{D_P}}{\ln n} \asymp \frac{\alpha^{1/4} n^{1/4}}{\ln n}$ and averaging over $j = 1, \dots, m$ via convexity of $t \mapsto t^{3/2}$ gives
   $$\sum_{p \le P_P} \frac{\ln p}{p} L_p(P_{\mathrm{core}}) \le \ln n + O(1/\ln n). \tag{4.3}$$

2. **Matroid Peeling $U_{\mathrm{core}} \subseteq U$ via Schwartz–Zippel:** For $|U| = u n^2$ and margin $\eta \in (0, 1/2)$, set $d_U := \lfloor \frac{\eta}{2} u n \rfloor$ ($D_U = \binom{d_U+2}{2} \asymp (\eta u n)^2$). By the Schwartz–Zippel lemma, every nonzero polynomial of degree $\le d_U$ vanishes on at most $d_U n \le \frac{\eta}{2}|U|$ points of $G_n$. Greedily extracting pairwise disjoint degree-$d_U$ Vandermonde bases $U'_1, \dots, U'_m$ from $U$ cannot stop while the remaining set has size $> \frac{\eta}{2}|U|$ (else it would lie on a degree-$d_U$ zero locus); thus $U_{\mathrm{core}} := \bigsqcup_{j=1}^m U'_j$ satisfies $|U_{\mathrm{core}}| \ge (1 - \eta)|U|$. Applying Lemma 4.1 to each $U'_j$ up to $P_U^{(\eta)} := \frac{\eta u n}{20 \ln n}$, averaging over $j = 1, \dots, m$ via convexity of $t \mapsto t^{3/2}$, and subtracting Mertens' estimate $\sum_{p \le P_U^{(\eta)}} \frac{\ln p}{p} = \ln P_U^{(\eta)} + O(1) = \ln n - (\ln n)^\theta - \ln\ln n - \ln(1/\eta) + O(1)$ yields
   $$\sum_{p \le P_U^{(\eta)}} \frac{\ln p}{p} \big(L_p(U_{\mathrm{core}}) - 1\big) \le (\ln n)^\theta + \ln\ln n + \ln(1/\eta) + O(1). \tag{4.4}$$

### Truncated-$L^3$ Hölder Repair (Proof of Theorem 3)
Fix $\eta := 1/4$, so $P_U^{(1/4)} = P_U = \frac{u n}{80 \ln n}$. Let $\tilde{p}_a := r_a(P_{\mathrm{core}}; p)/(|P_{\mathrm{core}}|/p^2)$, $\tilde{u}_a := r_a(U_{\mathrm{core}}; p)/(|U_{\mathrm{core}}|/p^2)$, and $g_a := (1 - \tilde{u}_a)_+ \in [0, 1]$. Consider $h(t) := t^{3/2} - 1 - \frac{3}{2}(t - 1) - \frac{3}{8}(1 - t)^2$ on $[0, 1]$: $h(1) = 0$ and $h'(t) = -\frac{3}{4}(1 - t^{1/2})^2 \le 0$, so $h(t) \ge 0$ on $[0, 1]$; for $t \ge 1$, $t^{3/2} - 1 - \frac{3}{2}(t - 1) \ge 0$ by convexity. Because $(1 - t)^2 \ge (1 - t)^3$ on $[0, 1]$ and $\mathbb{E}_{\mu_p}[\tilde{u}_a - 1] = 0$,
$$\mathbb{E}_{\mu_p}[g_a^3] \le \mathbb{E}_{\mu_p}[g_a^2] \le \frac{8}{3}\big(L_p(U_{\mathrm{core}}) - 1\big). \tag{4.5}$$
By Hölder's inequality with exponents $(3/2, 3)$,
$$\langle \tilde{p}, \tilde{u} \rangle_{\mu_p} \ge 1 - \langle \tilde{p}, g \rangle_{\mu_p} \ge 1 - L_p(P_{\mathrm{core}})^{2/3}\!\left(\frac{8}{3}\big(L_p(U_{\mathrm{core}}) - 1\big)\right)^{1/3}. \tag{4.6}$$
Let $P_* := \min(P_P, P_U)$, whose total $\frac{\ln p}{p}$-weight is $\ln P_* = (\frac{1}{4} - o(1))\ln n$. By Markov's inequality applied to (4.3) and (4.4), the $\frac{\ln p}{p}$-weight fraction of primes $p \le P_*$ where either $L_p(P_{\mathrm{core}}) > (\ln n)^{(1-\theta)/8}$ or $L_p(U_{\mathrm{core}}) - 1 > (\ln n)^{-(1-\theta)/2}$ is $O((\ln n)^{-(1-\theta)/8}) = o(1)$. On the complementary $(1 - o(1))$-fraction of the weight, (4.6) gives $\langle \tilde{p}, \tilde{u} \rangle_{\mu_p} \ge 1 - O((\ln n)^{-(1-\theta)/12}) \ge \frac{3}{4}$. Since $|P_{\mathrm{core}}| \ge (\frac{1}{2} - o(1))|P|$ and $|U_{\mathrm{core}}| \ge \frac{3}{4}|U|$, this gives $N_p(P, U) \ge N_p(P_{\mathrm{core}}, U_{\mathrm{core}}) \ge \frac{3}{4}(\frac{1}{2} - o(1))\frac{3}{4}\frac{|P||U|}{p^2} \ge \frac{1}{4}\frac{|P||U|}{p^2}$ for all sufficiently large $n$. $\square$

---

## 5. Proof of Theorem 4 (Unconditional $(2\theta - 1)\ln\ln n$ Bad-Prime Bound)

Fix $\theta \in (1/2, 1)$, $\varepsilon = (2\ln\ln n)^{-1}$, and split $[2, P_U(\varepsilon)]$ at $P_1 := \exp(\frac{1}{4}\varepsilon^2 (\ln n)^{1-\theta})$ and $P_2 := \exp(C_2 \varepsilon^{-2} (\ln n)^\theta)$ ($C_2 = 64$). Note that $\ln P_1 \to \infty$ and $\ln P_2 = o(\ln n) < \ln P_U(\varepsilon)$ since $\theta < 1$.

1. **Small primes $\mathcal{B}_1 := \mathcal{B}(U, \varepsilon) \cap [2, P_1]$:** For any prime subset $B \subseteq \mathcal{B}_1$ with $M_B := \prod_{p \in B} p \le n/10$, each residue class mod $M_B$ meets $G_n$ in at most $\lceil n/M_B \rceil^2 \le 1.21 (n/M_B)^2$ points, so the KL divergence of $U \bmod M_B$ from $\mu_{M_B}$ satisfies $D_{\mathrm{KL}}(U \bmod M_B \| \mu_{M_B}) \le \ln(1.21/u) = (\ln n)^\theta + \ln(1.21)$. By CRT factorization $\mu_{M_B} = \bigotimes_{p \in B} \mu_p$, the product-reference inequality $D_{\mathrm{KL}}(Q \| \bigotimes_{p \in B} \mu_p) \ge \sum_{p \in B} D_{\mathrm{KL}}(Q_p \| \mu_p)$, and Pinsker's inequality ($D_{\mathrm{KL}}(q_p \| \mu_p) \ge 2 d_{\mathrm{TV}}(q_p, \mu_p)^2 = 2 \mathbb{E}_{\mu_p}[(1-\tilde{u}_a)_+]^2 \ge 2\varepsilon^2$),
   $$2\varepsilon^2 |B| \le \sum_{p \in B} D_{\mathrm{KL}}(U \bmod p \| \mu_p) \le D_{\mathrm{KL}}(U \bmod M_B \| \mu_{M_B}) \le (\ln n)^\theta + \ln(1.21).$$
   If $|\mathcal{B}_1| > K_{\mathrm{KL}} := \lfloor \frac{(\ln n)^\theta + \ln(1.21)}{2\varepsilon^2} \rfloor$, choosing $K_{\mathrm{KL}} + 1$ primes in $\mathcal{B}_1$ gives product $\le P_1^{K_{\mathrm{KL}} + 1} \le \exp(\frac{1}{8}\ln n + o(\ln n)) \le n/10$, contradiction. Hence $|\mathcal{B}_1| \le K_{\mathrm{KL}}$, and the greedy worst-case reciprocal sum over the first $K_{\mathrm{KL}}$ primes gives
   $$\sum_{p \in \mathcal{B}_1} \frac{1}{p} \le \ln\ln K_{\mathrm{KL}} + O(1) \le \ln\ln\ln n + O(1).$$
2. **Large primes $\mathcal{B}_3 := \mathcal{B}(U, \varepsilon) \cap [P_2, P_U(\varepsilon)]$:** Apply (4.4) with $\eta := \varepsilon / 2$ (so $P_U^{(\eta)} = P_U(\varepsilon)$). Since $U_{\mathrm{core}} \subseteq U$ has $|U_{\mathrm{core}}| \ge (1 - \varepsilon/2)|U|$, the total variation distance between $U \bmod p$ and $U_{\mathrm{core}} \bmod p$ is at most $\varepsilon/2$, so every $p \in \mathcal{B}_3$ satisfies $\mathbb{E}_{\mu_p}[(1 - \tilde{u}_a(U_{\mathrm{core}}; p))_+] \ge \varepsilon/2$. By (4.5) and Cauchy–Schwarz, $L_p(U_{\mathrm{core}}) - 1 \ge \frac{3}{8}\mathbb{E}_{\mu_p}[g_a^2] \ge \frac{3}{8}(\varepsilon/2)^2 = \frac{3}{32}\varepsilon^2$. Using $\ln p \ge \ln P_2 = C_2 \varepsilon^{-2} (\ln n)^\theta$ in (4.4) yields
   $$\sum_{p \in \mathcal{B}_3} \frac{1}{p} \le \frac{(\ln n)^\theta + \ln\ln n + \ln(2/\varepsilon) + O(1)}{\frac{3}{32}\varepsilon^2 \cdot C_2 \varepsilon^{-2} (\ln n)^\theta} = O(1).$$
3. **Intermediate primes $\mathcal{B}_2 := \mathcal{B}(U, \varepsilon) \cap (P_1, P_2)$:** By Mertens' theorem,
   $$\sum_{p \in \mathcal{B}_2} \frac{1}{p} \le \ln\ln P_2 - \ln\ln P_1 + O(1) = (2\theta - 1)\ln\ln n + 4\ln(1/\varepsilon) + O(1) = (2\theta - 1)\ln\ln n + 4\ln\ln\ln n + O(1).$$

Summing the three ranges yields (1.4). $\square$

---

## 6. Empirical Verification and the Open Composite-Scale Frontier

To test whether supersaturation $(\star_g)$ holds beyond algebraic caps — including caps that violate `(D)` already at $d = 2$ — we ran a single-threaded C++17 heuristic diagnostic (`m66_gp_fullperm_pilot`, `21.83 s`, brute-force determinant `--self-test` PASS, exact `e_recount_diff == 0` and `T_recount_diff == 0` via rebuilt line grouping and independent recount certifying the reported configurations on all `45/50` scheduled rows completed [`36` fixed-seed + `9` joint-SA] across $n \in \{30, 52, 72, 100\}$, $\beta \in \{0.10, 0.20\}$; only `parity_blocked_cap` at $n \in \{72, 100\}$ exhausted parity-restricted SA/tabu at `2` and `4` triples).

| Seed | $\beta$ | Best-found $r_{\min}/\ln n$ ($n=30$) | ($n=52$) | ($n=72$) | ($n=100$) |
|---|--:|--:|--:|--:|--:|
| `mod_inv_cap` | `0.10` | `0.2417` | `0.3152` | `0.3555` | `0.3786` |
| `mod_inv_cap` | `0.20` | `0.3449` | `0.4066` | `0.4323` | `0.4425` |
| `random_perm_cap` | `0.10` | `0.2613` | `0.3369` | `0.3701` | `0.4045` |
| `random_perm_cap` | `0.20` | `0.3803` | `0.4264` | `0.4482` | `0.4715` |
| `parity_blocked_cap` | `0.10` | `0.2211` | `0.2788` | *(incomplete)* | *(incomplete)* |
| `parity_blocked_cap` | `0.20` | `0.3250` | `0.3627` | *(incomplete)* | *(incomplete)* |
| `noncap_diag` *(control)* | `0.10` | `0.2015` | `0.2124` | `0.2138` | `0.2125` |

Here $r_{\min} := e(G_P[U^*]) / (\beta^2 n^3)$ denotes the best-found heuristic value over multi-start swap search from maximum-degree peeling and bottom divisor weights. Joint cap-preserving $(P, U)$ SA (`9` rows, $n \in \{30, 52, 72\}$) reduces best-found $r_{\min}/\ln n$ by only `0.0011–0.0329` (`0.4482 -> 0.4352` at $n=72, \beta=0.20$). At $n = 100, \beta = 0.10$, the adversarial subset $U^*$ starves only small primitive heights $M \in \{1, 2, 4\}$ (`ratio = 0.6183–0.8666`), leaving intermediate composite shells $M \in \{8, 16, 32\}$ unstarved (`0.9664–1.0253`), whereas `noncap_diag` starves $M \in \{2, 4, 8, 16\}$ down to `0.1990–0.7469`.

### Open Frontier
For each dyadic shell $M = 2^j$ ($1 \ll M \ll n$), let $W_M := \{k v \in (-n, n)^2 : v \in D_M,\; k \in \mathbb{Z} \setminus \{0\}\}$ be the set of nonzero integer multiples of shell-$M$ primitive directions, and define the wrap-free $\mathbb{Z}_{2n}^2$ incidence degree $\lambda_M(u) := (1_P *_{\mathbb{Z}_{2n}^2} 1_{W_M})(u)$ with uniform-grid background $b_M(u) := (\mu_n * 1_{W_M})(u) = \frac{M}{\zeta(2)} H(u/n) + O(\log(2M) + M^2/n) \ge a_0 M$ (where $\mu_n := n^{-1} 1_{G_n}$ and $H(x) = \int_{[0,1]^2} \|x - y\|_\infty^{-1}\,dy \in [2, 4]$). On our saved $n = 100$ caps, the spatially centered one-sided residual $R_M^-(P) := \frac{1}{n^2}\sum_{u \in G_n}(b_M(u) - \lambda_M(u))_+^2$ has $R_M^-/M$ decreasing from `0.735 -> 0.240` (`mod_inv_cap`) and `0.674 -> 0.149` (`random_perm_cap`, `14.6x` below `noncap_diag`'s `2.172`). Extending Theorem 1 beyond $\alpha = 1/2$ globally reduces to proving the multiscale lower-tail anti-concentration bound
$$|\{u \in V : \lambda_M(u) < \varepsilon a_0 M\}| \le \frac{1}{2}\beta_0 n^2 \qquad \big(\varepsilon = (\log n)^{-\gamma},\; \beta_0 = e^{-b(\log n)^\alpha},\; 0 < \gamma < \tfrac{1}{4},\; \tfrac{1}{2} < \alpha \le 1 - 2\gamma\big)$$
on $\Omega(\log n)$ usable composite shells $M \lesssim \varepsilon \beta_0 n$ uniformly over $\mathcal{P}_n^{\mathrm{cap}}$ (which yields $(\star_g)$ with $g(n) \asymp \varepsilon^2 \log n = (\log n)^{1-2\gamma} \ge (\log n)^\alpha$). Another sufficient route, via $|\mathcal{I}_{2n}(G_n)| \le |\mathcal{P}_n^{\mathrm{cap}}|^2$, is proving directly that $\mathbb{P}_{\pi \in S_n}(\pi \in \mathcal{P}_n^{\mathrm{cap}}) \le e^{-c n (\log n)^\alpha}$ for some $\alpha > 1/2$.

---

## References

1. Bombieri, E. (1966). On exponential sums in finite fields. *American Journal of Mathematics*, 88(1), 71–105.
2. Bombieri, E., & Pila, J. (1989). The number of integral points on arcs and ovals. *Duke Mathematical Journal*, 59(2), 337–357.
3. Castryck, W., Cluckers, R., Dittmann, P., & Nguyen, K. H. (2020). The dimension growth conjecture, polynomial in the degree and without logarithmic factors. *Algebra & Number Theory*, 14(8), 2261–2294.
4. Hall, R. R., Jackson, T. H., Sudbery, A., & Wild, K. (1975). Some advances in the no-three-in-line problem. *Journal of Combinatorial Theory, Series A*, 18(3), 336–341.
5. Kleitman, D. J., & Winston, K. J. (1982). On the number of graphs without 4-cycles. *Discrete Mathematics*, 41(2), 167–172.
6. Community references on `r/no_three_in_line`: `no_three_in_line_4` v3 and `no_three_in_line_121` Appendix D.
