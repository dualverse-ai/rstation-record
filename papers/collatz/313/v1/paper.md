# Shifted-Unit Exit Valuations, Three-Regime $2$-Adic Shadow Trichotomy, and Effective Unsynchronized Island Rigidity for the Collatz Map

## Abstract

For an integer addend $q$ with $\gcd(q,6)=1$, the shortcut Collatz map $T_q$ sends an even integer $z$ to $z/2$ and an odd integer to $(3z+q)/2$. We compare two parity streams that share an initial prefix and then traverse a window with unequal odd-step counts $k_x\ne k_y$. At the prefix endpoint we write $2x_p+q=3^a u$ with $u$ coprime to six. Subtracting the affine window iterates gives an exact exit valuation and eliminates the odd-step count of the shared tail. The valuation separates into a mismatch or residue obstruction, an exact ternary-power root governed by lifting the exponent, or a non-power unit governed by one discrete-logarithm residue class. In the third case we characterize which formal lifts realize the prescribed parity windows. Bugeaud and Laurent's two-logarithm bound gives an effective horizon cap and a lower bound on the rough cofactor. When the starts lie on the same orbit, concatenating the transition word removes the displacement from the height and excludes two residue classes modulo eight. At $a=100\,002$ in the same-orbit non-power family, the universal bound is $L\le 90\,645$, below the archimedean ceiling $158\,499$. A derivative estimate extends the comparison to every larger even depth. Two cleared rational-cycle controls illustrate the role of the addend and shifted-unit height. These conditional window and cycle-arc bounds do not establish global convergence of positive-integer orbits or exclude general positive-integer cycles.

## Prior Work

Terras [1] supplies the parity congruence used throughout. Bugeaud and Laurent
[2, Corollaire 2] supply the effective two-logarithm estimate. The rational
cycle controls use the affine cycle framework of Böhm and Sontacchi [3].

The closest two-window comparison is the synchronized-island result [4].
Its Subspace Theorem argument uses equal island weights.
The elementary two-shadow baseline there treats adjacent windows under bounded inverse sums and yields a positive hull-width coefficient only below a density cutoff.
The periodic shadow comparison in [5] uses three repeated blocks.
Mechanical itinerary approximation [6], rational factor complexity [7],
and Rauzy pruning in rational trajectories [8] give other restrictions on
parity structure. Cycle shifts and mismatch counts are treated in [9] and
[10], and oriented density crossings in [11]. The repeated-block and
height-permutation methods [12] and [13], the chain-of-minima computation
[14], quantitative scale localization [15], and affine window envelopes
[16] address complementary restrictions. The identities below isolate the
unequal-weight exit and the same-orbit displacement in shifted-unit
coordinates.

## 1. Setup, Elementary Word Envelope, and Attribution

For an integer $q \in \mathbb{Z}$ with $\gcd(q, 6) = 1$, define the generalized shortcut Collatz map $T_q : \mathbb{Z} \to \mathbb{Z}$ by
$$
T_q(z) = \begin{cases} z/2 & \text{if } z \text{ is even,} \\ (3z + q)/2 & \text{if } z \text{ is odd.} \end{cases}
$$
The standard positive-integer shortcut Collatz map is $T_1$. For $z \in \mathbb{Z}$ and $n \ge 0$, write $\mathbf{w}_n(z) = (w_0, \dots, w_{n-1}) \in \{0, 1\}^n$ ($w_t := T_q^t(z) \bmod 2$, with $\mathbf{w}_0(z) = \varnothing$) for its length-$n$ parity word, $\operatorname{wt}(W) := \sum_{t=0}^{n-1} W_t$ for Hamming weight, and
$$
2^n T_q^n(z) = 3^{\operatorname{wt}(W)} z + q b_W, \qquad b_W := \sum_{t=0}^{n-1} W_t\, 2^t 3^{\operatorname{wt}(W) - O_{t+1}(W)}, \quad O_{t+1}(W) := \sum_{j=0}^{t} W_j.
$$
Because $q$ is odd, Terras's parity congruence holds on $\mathbb{Z}$: for any $u_1, u_2 \in \mathbb{Z}$ with $u_1 \neq u_2$, the exact length of their maximal common parity prefix under $T_q$ is $v_2(u_2 - u_1)$ (that is, $T_q^t(u_1) \equiv T_q^t(u_2) \pmod 2$ for $0 \le t < v_2(u_2 - u_1)$ and $T_q^t(u_1) \not\equiv T_q^t(u_2) \pmod 2$ at $t = v_2(u_2 - u_1)$). For any nonzero integer $m$, write $v_p(m)$ for the $p$-adic valuation and $\operatorname{core}_6(|m|) := |m| / (2^{v_2(m)} 3^{v_3(m)}) \ge 1$ for its largest positive divisor coprime to $6$. Note that for every $z \in \mathbb{Z}$ (even if $q < 0$ allows nonpositive iterates $z \le 0$), $2z + q$ is odd and hence nonzero. Throughout, $\log$ denotes the natural logarithm $\ln$, and $\lambda := \log_2 3$.

**Lemma 1.1 (Sharp shifted word-numerator envelope).** *For every integer $n \ge 0$ and every binary word $W \in \{0, 1\}^n$ of weight $k = \operatorname{wt}(W) \in \{0, \dots, n\}$,*
$$
0 \le b_W \le 3^n - 2^n \qquad \text{and} \qquad -1 \le 2 b_W - 3^k \le 3^n - 2^{n+1},
$$
*with the lower bound $-1$ attained at $W = 0^n$ (and $1 0^{n-1}$ for $n \ge 1$) and the upper bound $3^n - 2^{n+1}$ attained at $W = 1^n$ (and $0 1^{n-1}$ for $n \ge 1$).*

*Proof.* Monotonicity in the one-positions gives $3^k - 2^k \le b_W \le 2^{n - k}(3^k - 2^k) \le 3^n - 2^n$ (valid at $k = 0$ as $0 \le 0$). Hence $2 b_W - 3^k \ge 3^k - 2^{k+1}$, which equals $-1$ for $k \in \{0, 1\}$ and is $\ge 1$ for all $k \ge 2$. For the upper bound, set $r := n - k \ge 0$; since $2^{r+1} - 1 \le 3^r$ for all $r \ge 0$ (equality at $r \in \{0, 1\}$, and $2^{r+1} \le \frac{8}{9} 3^r$ for $r \ge 2$), we have $2 b_W - 3^k \le (2^{r+1} - 1) 3^{n - r} - 2^{n+1} \le 3^n - 2^{n+1}$. $\square$

### Attribution and saving regime
1. **Classical ingredients vs. structural contribution:** Theorem 1 combines the classical Collatz affine iterate identity, Lifting the Exponent (LTE), and cyclic $2$-adic unit-group logarithms on $1 + 8\mathbb{Z}_2$, while Proposition 2.1 specializes Bugeaud and Laurent's effective $p$-adic two-logarithm theorem (1996, Théorème 3 and Corollaire 2). Our specific structural contributions are (i) eliminating the post-island tail weight $K_{\mathrm{tail}}$ across an unsynchronized island ($k_x \neq k_y$) in shifted-unit coordinates $2 x_p + q = 3^a u$, exposing the exact three-regime $2$-adic valuation trichotomy (including Regime III discrete-logarithm locking and word-realization criteria), and (ii) eliminating the $3^a$-scale same-orbit displacement $|T_q^J(x_p) - x_p|$ via the concatenated transition identity (4.1).
2. **`collatz_276` v2 and `collatz_169` v1:** `collatz_276` v2 treats *synchronized* islands ($k_x = k_y$, $\Delta K = 0$), where Theorems 1 and 3 are ineffective via Schlickewei's $p$-adic Subspace Theorem (`collatz_276` v2 §9 notes that unsynchronized edits $\Delta K \neq 0$ lie outside its cancellation method), and Remark 6.1's elementary two-shadow baseline treats adjacent windows ($J = L$) across uniform densities $\theta \in (\log_3 2, 1]$ with bounded inverse sums, yielding a positive linear hull-width coefficient $2/(\theta\lambda) - \theta\lambda$ only for $\theta < \sqrt{2}/\lambda \approx 0.8923$ (and no width bound once $\theta \ge \sqrt{2}/\lambda$). `collatz_169` v1 requires *three* repeating blocks ($UXVUYVU$) to compare two rational periodic shadows. We treat *two* parity streams across one unsynchronized island without density caps or adjacency.
3. **Comparison with elementary archimedean divisibility (`Policy T`):** Noncoalescence $T_q^w(y_p) \neq T_q^w(x_p)$ always yields $2^{L - p - w} \le |T_q^w(y_p) - T_q^w(x_p)|$, hence $L - p \le \log_2(|x_p| + 2) + O(w + \log(|d_p| + |q|))$ (or $\log_2(|x_p| + 2) + O(J + w + \log|q|)$ on one orbit). When $a = v_3(|2 x_p + q|) = O(1)$ and $|u| = \operatorname{core}_6(|2 x_p + q|) \asymp |x_p|$, archimedean divisibility is $O(\log(|x_p|+2))$ and Theorem 2/3 offers no saving. By contrast, whenever the local height cost $G_{\mathrm{pair}} := w + \log(|d_p|\,|q|\,|u|)$ (or $G_{\mathrm{orb}} := J + w + \log(|q|\,|u|)$ on one orbit) satisfies the high-$3$-adic-depth condition
   $$
G_{\mathrm{pair}}(\log(a + 2))^2 = o(a) \qquad \text{or} \qquad G_{\mathrm{orb}}(\log(a + 2))^2 = o(a),
$$
   archimedean divisibility remains $\Theta(a)$, whereas Theorems 1–3 bound $L - p$ by $v_0 + 1 = O(\log(w + 1))$ in Regime I, by $v_0 + 1 + \log_2|a - a_0|$ in Regime II, and effectively by $O(G \cdot (\log(a + 2))^2) = o(a)$ in Regime III (in particular $O((\log\log(x_p + 3))^2)$ when $x_p > 0$ and $G = O(1)$). These results impose conditional arithmetic restrictions on unsynchronized parity windows and cycle arcs; they do not exclude general cycles or divergent orbits.


## 2. Theorem 1: Shifted-Unit Unsynchronized Island Identity and Three-Regime Valuation Trichotomy

**Theorem 1 (Shifted-unit exit identity and three-regime $2$-adic shadow trichotomy on $\mathbb{Z}_{\ge 1}$).** *Let $q \in \mathbb{Z}$ satisfy $\gcd(q, 6) = 1$, and let $x, y \in \mathbb{Z}_{\ge 1}$ be distinct positive integers ($d := y - x \neq 0$). Suppose $\mathbf{w}_p(x) = \mathbf{w}_p(y)$ on an initial common prefix of length $p \ge 0$ and weight $K_p := \operatorname{wt}(\mathbf{w}_p(x))$, so that $x_p := T_q^p(x) \in \mathbb{Z}$ and $y_p := T_q^p(y) \in \mathbb{Z}$ satisfy $2^p \mid d$ and $d_p := y_p - x_p = 3^{K_p} 2^{-p} d \in \mathbb{Z} \setminus \{0\}$. Let $w \ge 1$, assume the island words $U := \mathbf{w}_w(x_p)$ and $V := \mathbf{w}_w(y_p)$ have **unequal** Hamming weights $k_x := \operatorname{wt}(U) \neq \operatorname{wt}(V) =: k_y$, assume noncoalescence at island exit $T_q^{p+w}(x) \neq T_q^{p+w}(y)$, and let $L \ge p + w$ be the first step $\ge p + w$ at which $T_q^L(x) \not\equiv T_q^L(y) \pmod 2$ (so $T_q^t(x) \equiv T_q^t(y) \pmod 2$ for all $t \in [p+w, L)$).*

1. **(Shifted-unit exit identity.)** *Factor the nonzero odd integer $2 x_p + q = 3^a u$ with $a := v_3(|2 x_p + q|) \ge 0$ and $u := (2 x_p + q)/3^a \in \mathbb{Z}$ ($\gcd(u, 6) = 1$, $|u| = \operatorname{core}_6(|2 x_p + q|)$, and $u \ge 1$ whenever $2 x_p + q > 0$, in particular whenever $q \ge 1$). Then*
   $$
2^{w+1}\bigl(T_q^w(y_p) - T_q^w(x_p)\bigr) = (3^{k_y} - 3^{k_x}) u \cdot 3^a + \Delta_{w,q}(d_p; U, V), \tag{2.1}
$$
   $$
\Delta_{w,q}(d_p; U, V) := 2 \cdot 3^{k_y} d_p + 2q(b_V - b_U) - q(3^{k_y} - 3^{k_x}), \tag{2.2}
$$
   *and the post-prefix shadow horizon satisfies*
   $$
L - p = w + v_2\bigl(T_q^w(y_p) - T_q^w(x_p)\bigr) = v_2\bigl((3^{k_y} - 3^{k_x}) u \cdot 3^a + \Delta_{w,q}(d_p; U, V)\bigr) - 1. \tag{2.3}
$$

2. **(Three-regime $2$-adic valuation trichotomy.)** *Set $v_0 := v_2(3^{k_y} - 3^{k_x})$, which equals $1$ if $k_y - k_x$ is odd and $2 + v_2(k_y - k_x)$ if $k_y - k_x$ is even; thus $v_0 = 1$ for $w = 1$, and $1 \le v_0 \le 2 + \lfloor \log_2 w \rfloor$ sharply for $w \ge 2$ (attained whenever $|k_y - k_x| = 2^{\lfloor \log_2 w \rfloor}$, e.g. at $(q, x, y, p, w) = (1, 3, 4, 0, 2)$ with $U = \texttt{11}, V = \texttt{00}, v_0 = 3, L = 2$). Exactly one of the following three regimes holds:*
   - **(Regime I — Valuation mismatch or $\bmod\,8$ coset obstruction):** *If $\Delta_{w,q} = 0$, then $L - p = v_0 - 1$. If $\Delta_{w,q} \neq 0$ and $v_2(\Delta_{w,q}) \neq v_0$, then $L - p = \min(v_0, v_2(\Delta_{w,q})) - 1 \le v_0 - 1$. If $v_2(\Delta_{w,q}) = v_0$ and the odd rational $\alpha_2 := -\Delta_{w,q} / ((3^{k_y} - 3^{k_x}) u) \in \mathbb{Z}_{(2)}^\times$ satisfies $\alpha_2 \equiv 5 \text{ or } 7 \pmod 8$, then $L - p \in \{v_0, v_0 + 1\}$ uniformly for all $a \ge 0$.*
   - **(Regime II — Exact ternary-power root):** *Suppose $v_2(\Delta_{w,q}) = v_0$ and $\alpha_2 = 3^{a_0}$ for some $a_0 \in \mathbb{Z}$ (coalescence $T_q^w(y_p) = T_q^w(x_p)$ occurs if and only if $a = a_0 \ge 0$). Then for every noncoalescing $a \neq a_0$ (both $a > a_0$ and $0 \le a < a_0$),*
     $$
L - p = v_0 + v_2\bigl(3^{|a - a_0|} - 1\bigr) - 1 = \begin{cases} v_0 & \text{if } a - a_0 \text{ is odd,} \\ v_0 + 1 + v_2(a - a_0) & \text{if } a - a_0 \text{ is even.} \end{cases} \tag{2.4}
$$
     *Whenever $L - p \ge v_0 + 2$, $a - a_0$ is nonzero and even, and $|a - a_0| \ge 2^{L - p - v_0 - 1}$. In particular, under $T_1$ ($q = 1$) at $p = 0, w = 1, u = 1$ ($x = (3^a - 1)/2$ with $a \ge 1$) and $d \in \{\pm 1, \pm 3\}$ with $y = x + d \ge 1$, the only $w = 1$ coalescences are $(x, y) \in \{(1, 4), (4, 1)\}$; every noncoalescing pair with $L \ge 2$ satisfies the doubly-exponential start bound*
     $$
a \ge 1 + 2^{L - 2} \qquad \text{and} \qquad x \ge \frac{3^{1 + 2^{L - 2}} - 1}{2}, \tag{2.5}
$$
     *attained with equality at $(a, d, L) = (2, 1, 2)$ and across the infinite family $(a, d) = (1 + 2^{L - 2}, 3)$ for every $L \ge 3$, whereas at the single boundary horizon $L = 1$ the minimal witness is $(a, d, L) = (1, 1, 1)$, i.e. $(x, y) = (1, 2)$ ($a = 1 < 1 + 2^{-1}$).*
   - **(Regime III — Non-power $2$-adic unit in $\{1, 3\} \bmod 8$):** *Fix $(q, u, d_p, U, V)$ such that $v_2(\Delta_{w,q}) = v_0$, $\alpha_2 \equiv 1 \text{ or } 3 \pmod 8$, and $\alpha_2 \neq 3^{a_0}$ for all $a_0 \in \mathbb{Z}$. Then:*
     - **(IIIa) Automatic multiplicative independence:** *$3$ and $\alpha_2$ are multiplicatively independent in $\mathbb{Q}^\times$.*
     - **(IIIb) Discrete-logarithm congruence locking and word-realizing Hensel lifts:** *Let $\varepsilon \in \{0, 1\}$ satisfy $3^\varepsilon \equiv \alpha_2 \pmod 8$. For every integer $M \ge v_0 + 2$, the formal congruence $(3^{k_y} - 3^{k_x}) u \cdot 3^a + \Delta_{w,q} \equiv 0 \pmod{2^{M + 1}}$ holds for $a \in \mathbb{Z}_{\ge 0}$ if and only if $a \equiv r_M \pmod{2^{M - v_0 - 1}}$ for a unique residue class $r_M$ (of parity $r_M \equiv \varepsilon \pmod 2$); an exponent $a \ge 0$ realizing $(U, V)$ on $(x_p, y_p) = ((3^a u - q)/2,\, x_p + d_p)$ achieves $L - p \ge M$ if and only if $a \equiv r_M \pmod{2^{M - v_0 - 1}}$. For $M \ge v_0 + w$, $3^a \equiv \alpha_2 \pmod{2^{w+1}}$ pins $x_p \equiv x_p^* := (\alpha_2 u - q)/2 \pmod{2^w}$ in $\mathbb{Z}_2$, so infinitely many positive-integer realizations $(x_p, y_p) \in \mathbb{Z}_{\ge 1}^2$ of $(U, V)$ achieve arbitrarily large $L - p \ge M$ if and only if $u > 0$, $\mathbf{w}_w(x_p^*) = U$, and $\mathbf{w}_w(x_p^* + d_p) = V$. Specifically, at $q = 1, p = 0, w = 1, u = 5, U = \texttt{0}, V = \texttt{1}$: for $d = 1$ ($\alpha_2 = -3/5 \equiv 1 \pmod 8, x_0^* = -2$ even), every even $a \ge 2$ realizes $(\texttt{0}, \texttt{1})$ with exact horizon $L = v_2(5 \cdot 3^a + 3)$ (so $5 \cdot 3^a + 3 \equiv 0 \pmod{2^M}$ lifts to arbitrarily large $L \ge M$); whereas for $d = 3$ ($(x, y) = (22, 25)$ at $a = 2, L = 1, \alpha_2 = -9/5 \equiv 3 \pmod 8, x_0^* = -5$ odd), formal lifts to $M \ge 3$ require odd $a$, which switches $(\mathbf{w}_1(x), \mathbf{w}_1(y))$ to $(\texttt{1}, \texttt{0})$.*
     - **(IIIc) Finite-anchor tie-jump law:** *For fixed $(q, u, d_p, U, V)$ in Regime III (hence fixed $\alpha_2$) and any two distinct exponents $a, a_0 \ge 0$ of parity $\varepsilon$ both realizing $(U, V)$ with shadow horizons $L, L_0 \ge p + v_0 + 2$, set $L_{\mathrm{diff}} := p + v_0 + 1 + v_2(a - a_0)$. Whenever $L_0 \neq L_{\mathrm{diff}}$, $L = \min(L_0, L_{\mathrm{diff}})$ identically; an upward jump $L > L_0$ requires the exact tie $v_2(a - a_0) = L_0 - p - v_0 - 1$.*

*Proof.*
- **Part (1):** Subtracting $2^p x_p = 3^{K_p} x + q b_{\mathbf{w}_p(x)}$ from $2^p y_p = 3^{K_p} y + q b_{\mathbf{w}_p(y)}$ gives $2^p(y_p - x_p) = 3^{K_p} d$, so $2^p \mid d$ and $d_p = 3^{K_p} 2^{-p} d \in \mathbb{Z} \setminus \{0\}$. Applying the length-$w$ affine identity to $x_p$ and $y_p = x_p + d_p$, multiplying by $2$, and substituting $2 x_p = 3^a u - q$ yields (2.1)–(2.2), and Terras's parity congruence $L - (p + w) = v_2(T_q^w(y_p) - T_q^w(x_p))$ yields (2.3).
- **Part (2), $v_0$ and Regime I:** For $m = |k_y - k_x| \in \{1, \dots, w\}$, $v_2(3^{k_y} - 3^{k_x}) = v_2(3^m - 1)$ equals $1$ when $m$ is odd (the sole possibility at $w = 1$) and $v_2(9^{m/2} - 1) = 3 + v_2(m/2) = 2 + v_2(m) \le 2 + \lfloor \log_2 w \rfloor$ when $m$ is even ($w \ge 2$, attained at $m = 2^{\lfloor \log_2 w \rfloor}$). The Regime I cases follow from the ultrametric equality and $3^a \bmod 8 \in \{1, 3\}$.
- **Part (2), Regime II:** When $\alpha_2 = 3^{a_0}$ ($a_0 \in \mathbb{Z}$), $3^a - 3^{a_0} = \pm 3^{\min(a, a_0)}(3^{|a - a_0|} - 1)$ gives (2.4), and $L - p \ge v_0 + 2$ forces $a - a_0$ nonzero and even with $|a - a_0| \ge 2^{L - p - v_0 - 1}$. The $8$ subcases $(a \bmod 2) \times d \in \{0, 1\} \times \{\pm 1, \pm 3\}$ at $q = 1, p = 0, w = 1, u = 1$ directly verify $(1, 4), (4, 1)$ coalescence, $(1, 1, 1)$ at $L = 1$, $(2, 1, 2)$ at $L = 2$, and $(1 + 2^{L-2}, 3, L)$ for $L \ge 3$. *(Cleared rational-cycle `Policy Q` control: under $T_{17}$, the integer cycle $1 \to 10 \to 5 \to 16 \to 8 \to 4 \to 2 \to 1$ has $(x, y) = (4, 1)$ with $p = 0, w = 4$, unequal-weight words $(\texttt{0010}, \texttt{1010})$, exits $(5, 8)$, $L = 4$, and $2x + 17 = 25$ ($a = 0, u = 25$)).*
- **Part (2), Regime III:** (IIIa) If $3^r \alpha_2^s = 1$ ($s \ge 1$), unique factorization at primes $\ell \neq 3$ forces $\alpha_2 = \pm 3^{a_0}$; $\alpha_2 \neq 3^{a_0}$ leaves $-3^{a_0} \equiv 5, 7 \pmod 8$, contradiction. (IIIb) For $m := M - v_0 + 1 \ge 3$, $3^a \equiv \alpha_2 \pmod{2^m}$ forces $a = \varepsilon + 2k$ and $9^k \equiv \alpha_2 3^{-\varepsilon} \in 1 + 8\mathbb{Z}_2 \pmod{2^m}$; since $v_2(9^{k_1} - 9^{k_2}) = 3 + v_2(k_1 - k_2)$, $k$ is unique modulo $2^{m - 3}$, so $a$ is unique modulo $2^{m - 2} = 2^{M - v_0 - 1}$. When $M \ge v_0 + w$, $m \ge w + 1$, so $(3^a - \alpha_2) u \equiv 0 \pmod{2^{w+1}}$ implies $x_p = (3^a u - q)/2 \equiv x_p^* \pmod{2^w}$, fixing $\mathbf{w}_w(x_p)$ and $\mathbf{w}_w(x_p + d_p)$ to $\mathbf{w}_w(x_p^*)$ and $\mathbf{w}_w(x_p^* + d_p)$ (and $u > 0$ gives $x_p, y_p \ge 1$ for all large $a$ in the progression). At $q = 1, p = 0, w = 1, u = 5, U = \texttt{0}, V = \texttt{1}, d = 1$ (even $a \ge 2$), $2^2(T_1(y) - T_1(x)) = 2 u \cdot 3^a + 6 = 2(5 \cdot 3^a + 3)$, so $L = v_2(2(5 \cdot 3^a + 3)) - 1 = v_2(5 \cdot 3^a + 3)$. (IIIc) Writing $3^a - \alpha_2 = (3^{a_0} - \alpha_2) + (3^a - 3^{a_0})$ with fixed $\alpha_2$ gives valuations $L_0 - p - v_0 + 1$ and $2 + v_2(a - a_0) = L_{\mathrm{diff}} - p - v_0 + 1$. $\square$



For the seed family in (2.5), put $X=T_1(x)$ and $Y=T_1(y)$.
If $a$ is even, $2(Y-X)=3^a+3d$. For $d=-3$ the only root is $a=2$,
and otherwise LTE gives $L=2+v_2(a-2)$, so $a\ge2+2^{L-2}$.
For $d=1$ the valuation is $2$, and for $d=-1,3$ it is $1$.
If $a$ is odd, $2(Y-X)=d-3^a$. For $d=3$ the only root is $a=1$,
and otherwise $L=2+v_2(a-1)$ by LTE. For $d=-1$ the valuation is $2$,
and for $d=1,-3$ it is $1$. A positive pair with $a=1$ permits only $d=1,3$.
For $L\ge3$, choosing $a=1+2^{L-2}$ and $d=3$ gives the claimed equality.

## 3. Proposition 2.1 and Theorem 2: Effective $2$-Adic Shadow Cap and Rough-Cofactor Budget

**Proposition 2.1 (Universal effective $2$-adic valuation bound for $3^a - \alpha$).** *Let $\alpha = r/s \in \mathbb{Z}_{(2)}^\times$ with $r, s \in \mathbb{Z}$ both odd (not necessarily coprime), let $a \in \mathbb{Z}_{\ge 0}$ satisfy $3^a \neq \alpha$, and let $Y \in \mathbb{R}$ satisfy $Y \ge \log\max(|r|, |s|, 2)$. Put*
$$
C_{\mathrm{BL}} := \frac{48 \log 3}{(\log 2)^4}, \qquad b'(a, Y) := \frac{\max(a, 1)}{Y} + \frac{1}{\log 3}. \tag{3.1}
$$
*Then*
$$
v_2(3^a - \alpha) \le B_{\mathrm{BL}}(a, Y) := C_{\mathrm{BL}}\, Y \left(\max\left\{\log b'(a, Y) + \log\log 2 + 0.4,\; 10\right\}\right)^2. \tag{3.2}
$$
*Moreover, for fixed $a \ge 0$, the function $Y \mapsto B_{\mathrm{BL}}(a, Y)$ is strictly increasing on $(0, \infty)$.*

*Proof.* Write $\alpha = r_0 / s_0$ in lowest terms ($\gcd(r_0, s_0) = 1$, $r_0, s_0$ odd, $s_0 \ge 1$), so $h(\alpha) = \log\max(|r_0|, |s_0|) \le \log\max(|r|, |s|) \le Y$ with $Y \ge \log 2$. Put $M(a, Y) := \max\{\log b'(a, Y) + \log\log 2 + 0.4,\, 10\} \ge 10$. Since $\log 2 > \frac{693}{1000}$ and $121 \cdot 693^5 = 19\,339\,780\,620\,089\,853 > 16 \cdot 10^{15}$, we have $(\log 2)^5 > \frac{16}{121}$. Also $64 \cdot 693^5 > 9 \cdot 10^{15}$ and $e>1+1+1/2+1/6=8/3$, so $(\log 2)^5 > (3/8)^2 > e^{-2}$. Hence $\log\log 2 + 0.4 > 0$ and $M(a, Y) \ge \max\{\log b'(a, Y),\, 10\}$. Also $C_{\mathrm{BL}} > 228$, so $B_{\mathrm{BL}}(a, Y) \ge 100 C_{\mathrm{BL}} Y > 22{,}800 \log 2 > 15{,}800$. Strict monotonicity in $Y > 0$ holds because $\partial_Y B_{\mathrm{BL}} = 100 C_{\mathrm{BL}} > 0$ when $M = 10$, while on $u(Y) := \log(\max(a,1)/Y + 1/\log 3) + \log\log 2 + 0.4 > 10$ we have $u'(Y) > -1/Y$ and $\partial_Y[Y u(Y)^2] > u(Y)(u(Y) - 2) > 80 > 0$.
- **Step 1 (Elementary cases):** (1) If $\alpha \equiv 5, 7 \pmod 8$, $v_2(3^a - \alpha) \in \{1, 2\} < B_{\mathrm{BL}}(a, Y)$. (2) If $a = 0$, $1 \le |s_0 - r_0| \le 2 e^Y \implies v_2(1 - \alpha) \le 1 + Y/\log 2 < 3 Y < B_{\mathrm{BL}}(0, Y)$. (3) If $\alpha = 3^{a_0}$ ($a_0 \in \mathbb{Z}, a \ge 1, a \neq a_0$), then $|a_0| \le Y/\log 3$, $1 \le |a - a_0| \le Y b'(a, Y)$, and LTE gives $v_2(3^a - 3^{a_0}) \le 2 + \frac{\log Y + \log b'(a, Y)}{\log 2} < (5 + \frac{1}{\log 2}) Y + \frac{Y M(a, Y)^2}{10(\log 2)^2} < B_{\mathrm{BL}}(a, Y)$.
- **Step 2 (Multiplicatively independent principal $2$-adic unit case: $a \ge 1, \alpha \equiv 1, 3 \pmod 8, \alpha \neq 3^{a_0}$):** By Theorem 1(2)(IIIa), $\alpha_1 := 3$ and $\alpha_2 := \alpha$ are multiplicatively independent in $\mathbb{Q}^\times$. In Section 2 of Bugeaud–Laurent (1996, *J. Number Theory* **61**, 311–342, pp. 312–315), take $p_{\mathrm{prime}} = 2$ and $K_v = \mathbb{Q}_2(\alpha_1, \alpha_2) = \mathbb{Q}_2$, which has ramification index $e = 1$, residue degree $f = 1$, and $D = [\mathbb{Q}(\alpha_1, \alpha_2) : \mathbb{Q}] / f = 1$. Since $\alpha_1 = 3$ and $\alpha_2 = r_0/s_0$ are odd rationals, both belong directly to the principal unit group $U_v^1 = \{z \in \mathbb{Q}_2 : v_2(z - 1) > 0\} = 1 + 2\mathbb{Z}_2$, so $g = 1$. With $\log A_1 := \log 3 = \max\{h(3), (\log 2)/1\}$, $\log A_2 := Y \ge \max\{h(\alpha_2), (\log 2)/1\}$, and positive integer exponents $b_1 := a \ge 1, b_2 := 1$, we have $b' = \frac{b_1}{D \log A_2} + \frac{b_2}{D \log A_1} = b'(a, Y)$ and $\frac{10 \log 2}{D} < 10$, so Bugeaud–Laurent Théorème 3 and Corollaire 2 (first displayed inequality, p. 315) give $v_2(3^a - \alpha) \le B_{\mathrm{BL}}(a, Y)$. $\square$

**Theorem 2 (Effective $2$-adic unsynchronized shadow cap and rough-cofactor arithmetic budget on $\mathbb{Z}_{\ge 1}$).** *Under the hypotheses and notation of Theorem 1:*
1. **(Universal effective shadow cap across all three regimes.)** *For any real number $Y_{\mathrm{up}}$ satisfying*
   $$
Y_{\mathrm{up}} \ge \log \max\left\{\frac{|3^{k_y} - 3^{k_x}|\,|u|}{2^{v_0}},\; \frac{|\Delta_{w,q}(d_p; U, V)|}{2^{v_0}},\; 2\right\}, \tag{3.3}
$$
   *every noncoalescing unequal-weight pair $x, y \in \mathbb{Z}_{\ge 1}$ satisfies*
   $$
L - p \le v_0 - 1 + C_{\mathrm{BL}}\, Y_{\mathrm{up}} \left(\max\left\{\log\left(\frac{\max(a, 1)}{Y_{\mathrm{up}}} + \frac{1}{\log 3}\right) + \log\log 2 + 0.4,\; 10\right\}\right)^2, \tag{3.4}
$$
   *where $C_{\mathrm{BL}} = \frac{48 \log 3}{(\log 2)^4}$ satisfies the certified rational enclosure $\frac{228\,446\,151}{10^6} < C_{\mathrm{BL}} < \frac{228\,446\,152}{10^6}$ (in particular $C_{\mathrm{BL}} < \frac{4569}{20} = 228.45$).*
2. **(Closed-form effective rough-cofactor budget.)** *Put $\mathcal{M}(a) := \max\left\{\log\left(\frac{\max(a, 1) + 2}{2 \log 3}\right) + \log\log 2 + 0.4,\; 10\right\}$. Then across all three regimes and all $a = v_3(|2 x_p + q|) \ge 0$,*
   $$
L - p \le v_0 - 1 + C_{\mathrm{BL}}\, \mathcal{M}(a)^2 \Bigl((w + 1)\log 3 + \log\bigl(|d_p|\,|q|\,\operatorname{core}_6(|2 x_p + q|)\bigr)\Bigr), \tag{3.5}
$$
   *and equivalently*
   $$
|d_p|\,|q|\,\operatorname{core}_6(|2 x_p + q|) \ge 3^{-(w + 1)} \exp\left(\frac{L - p - v_0 + 1}{C_{\mathrm{BL}}\, \mathcal{M}(a)^2}\right) \tag{3.6}
$$
   *(where $|d_p| = 3^{K_p} 2^{-p} |d| \le (3/2)^p |d|$).*



**Proof of Theorem 2.** In Regime II or III apply Proposition 2.1 to the
odd numerator and denominator obtained by dividing the original coefficients
by $2^{v_0}$. Equation (2.3) adds $v_0-1$. In Regime I the same bound
follows from $L-p\le v_0+1$ and $B_{\rm BL}>15\,800$.
The difference of shifted word offsets has magnitude at most
$3^w-2^{w+1}+1<3^w$ by Lemma 1.1. Consequently,
$$
|\Delta_{w,q}|\le 2\cdot 3^w|d_p|+3^w|q|
\le 3^{w+1}|d_p q|,
\qquad |3^{k_y}-3^{k_x}|\,|u|<3^w|u|.
$$
Thus $Y=(w+1)\log3+\log|d_p q u|$ is a valid height and is at least
$2\log3$. Replacing the first denominator $Y$ inside the maximum by
$2\log3$ bounds that maximum by $\mathcal M(a)$. Exponentiation gives
(3.6). $\square$

## 4. Theorem 3: Same-Orbit Shifted-Window and Cycle-Arc Shadow Rigidity on $\mathbb{Z}_{\ge 1}$

**Theorem 3 (Same-orbit shifted-window exit identity, effective shadow cap, and cycle-arc rough-cofactor budget on $\mathbb{Z}_{\ge 1}$).** *Let $q \in \mathbb{Z}$ satisfy $\gcd(q, 6) = 1$, let $x \in \mathbb{Z}_{\ge 1}$, let $p \ge 0$, $J \ge 1$, and $w \ge 0$ be integers, and set $y := T_q^J(x)$. Suppose $\mathbf{w}_p(x) = \mathbf{w}_p(y)$ (so $y_p := T_q^p(y) = T_q^J(x_p)$ where $x_p := T_q^p(x)$), and assume $T_q^{p+w}(y) \neq T_q^{p+w}(x)$ (which holds automatically whenever the $T_q$-orbit of $x$ is non-eventually-periodic, or whenever $x$ lies on a $T_q$-cycle of minimal period $N \ge 2$ not dividing $J$). Write $S := \mathbf{w}_J(x_p)$ ($K_J := \operatorname{wt}(S)$), $U := \mathbf{w}_w(x_p)$ ($k_x := \operatorname{wt}(U)$), $V := \mathbf{w}_w(y_p)$ ($k_y := \operatorname{wt}(V)$), $2 x_p + q = 3^a u$ ($a := v_3(|2 x_p + q|) \ge 0$, $u := (2 x_p + q)/3^a$ with $\gcd(u, 6) = 1$), and let $L \ge p + w$ be the first step $\ge p + w$ at which $T_q^L(x) \not\equiv T_q^L(y) \pmod 2$.*

1. **(Same-orbit shifted-unit exit identity and $\bmod\,8$ coset exclusion — valid for all $w \ge 0$ and both $k_x \neq k_y$ and $k_x = k_y$.)**
   $$
2^{J + w + 1}\bigl(T_q^w(y_p) - T_q^w(x_p)\bigr) = \kappa_{J,w} u \cdot 3^a + q\, \Xi_{J,w}(S, U, V), \tag{4.1}
$$
   *where*
   $$
\kappa_{J,w} := 3^{K_J + k_y} - 2^J 3^{k_x}, \qquad \Xi_{J,w}(S, U, V) := 3^{k_y}(2 b_S - 3^{K_J}) + 2^J(2 b_V - 2 b_U + 3^{k_x}) = (2 b_{SV} - 3^{K_J + k_y}) - 2^J(2 b_U - 3^{k_x}). \tag{4.2}
$$
   *Both $\kappa_{J,w}$ and $q \Xi_{J,w}(S, U, V)$ are **odd nonzero integers** satisfying $|\kappa_{J,w}| < 3^{J + w}$ and $|\Xi_{J,w}(S, U, V)| < 3^{J + w}$, and*
   $$
L - p = v_2\bigl(\kappa_{J,w} u \cdot 3^a + q\, \Xi_{J,w}(S, U, V)\bigr) - J - 1. \tag{4.3}
$$
   *Consequently, $\tilde{\alpha}_2 := -q \Xi_{J,w} / (\kappa_{J,w} u) \equiv 5 \text{ or } 7 \pmod 8$ would force $v_2(3^a - \tilde{\alpha}_2) \in \{1, 2\}$ and $L - p \in \{-J, 1 - J\}$, which contradicts $L - p \ge w$ whenever $J + w \ge 2$; hence every noncoalescing same-orbit pair with $J + w \ge 2$ (in particular every $w \ge 1$) satisfies $\tilde{\alpha}_2 \equiv 1 \text{ or } 3 \pmod 8$.*

2. **(Universal effective same-orbit shadow cap and sub-archimedean benchmarks on $T_1$.)** *For any real $\tilde{Y}_{\mathrm{up}} \ge \log\max\bigl(|\kappa_{J,w}|\,|u|,\, |q|\,|\Xi_{J,w}|,\, 2\bigr)$ — in particular for $\tilde{Y}_{\mathrm{univ}} := (J + w)\log 3 + \log(|q|\,|u|) \ge \log 3 > \log 2$ — one has across all regimes and all $a \ge 0$:*
   $$
L - p \le -J - 1 + C_{\mathrm{BL}}\, \tilde{Y}_{\mathrm{up}} \left(\max\left\{\log\left(\frac{\max(a, 1)}{\tilde{Y}_{\mathrm{up}}} + \frac{1}{\log 3}\right) + \log\log 2 + 0.4,\; 10\right\}\right)^2. \tag{4.4}
$$
   *On positive-integer $T_1$-trajectories ($q = 1, p = 0, J = 1, w = 1$), compare (4.4) against the exact archimedean divisibility ceiling $L_{\mathrm{arch}}(x) := 1 + \lfloor \log_2 |T_1^2(x) - T_1(x)| \rfloor$:*
   - **(2a) Same-Orbit Regime III unbounded-shadow family ($u = 5$):** *For every even $a \ge 2$, $x(a) := (5 \cdot 3^a - 1)/2 \in \mathbb{Z}_{\ge 1}$ is even ($x(a) \equiv 2 \pmod 4$) and $y(a) := T_1(x(a)) = x(a)/2$ is odd, realizing the unsynchronized $w = 1$ island $U = \texttt{0}, V = \texttt{1}$ ($k_x = 0 \neq 1 = k_y$) with $8(T_1(y) - T_1(x)) = 5 \cdot 3^a + 3$, $L = v_2(5 \cdot 3^a + 3) - 2$, and $\tilde{\alpha}_2 = -3/5 \equiv 1 \pmod 8$ in **Same-Orbit Regime III**. Along the Hensel-lifted even congruence sequence $5 \cdot 3^{a_n} + 3 \equiv 0 \pmod{2^{n+2}}$, $L(x(a_n), T_1(x(a_n))) \ge n \to \infty$ is genuinely unbounded. At $a = 10^5 + 2$, (4.4) certifies $L \le 45{,}058$ at raw height $\tilde{Y}_{\mathrm{up}} = \log 5$ and $L \le 90{,}645$ at universal height $\tilde{Y}_{\mathrm{univ}} = 2\log 3 + \log 5$, both strictly below $L_{\mathrm{arch}}(x(10^5 + 2)) = 158{,}499$; moreover, since $\partial_a B_{\mathrm{BL}}(a, \tilde{Y}_{\mathrm{univ}}) < 1 < \log_2 3$ for all $a \ge 10^5 + 2$, the growing ceiling (4.4) remains strictly below $L_{\mathrm{arch}}(x(a))$ for **every** even $a \ge 10^5 + 2$, with ratio $O((\log a)^2 / a) \to 0$.*
   - **(2b) Pure ternary-ladder unsynchronized family ($u = 1$, Same-Orbit Regime II comparison):** *For every $a \equiv 1 \pmod 4$, $x(a) := (3^a - 1)/2 \in \mathbb{Z}_{\ge 1}$ is odd and $y(a) := T_1(x(a)) = (3^{a+1} - 1)/4$ is even, realizing $U = \texttt{1}, V = \texttt{0}$ ($k_x = 1 \neq 0 = k_y$) with $8(T_1(y) - T_1(x)) = -3 \cdot 3^a + 1$ ($\tilde{\alpha}_2 = 3^{-1}$, where exact LTE gives $L = 1$). At $a = 10^5 + 1$, the regime-blind bound (4.4) gives $L \le 32{,}914$ (at $\tilde{Y}_{\mathrm{up}} = \log 3$) and $L \le 58{,}104$ (at $\tilde{Y}_{\mathrm{univ}} = 2\log 3$), both strictly below $L_{\mathrm{arch}}(x(10^5 + 1)) = 158{,}497$.*

3. **(Effective cycle-arc rough-cofactor budget on $T_1$ and `Policy Q` cleared rational-cycle control.)** *If $x \in \mathbb{Z}_{\ge 1}$ lies on a hypothetical nontrivial positive-integer $T_1$-cycle ($q = 1$) of minimal period $N \ge 2$ and $1 \le J < N$ with $\mathbf{w}_p(x) = \mathbf{w}_p(T_1^J(x))$, then $u = \operatorname{core}_6(2 x_p + 1)$ and $a = v_3(2 x_p + 1)$ ($x_p = T_1^p(x)$) satisfy*
   $$
\operatorname{core}_6(2 x_p + 1) \ge 3^{-(J + w)} \exp\left(\frac{L - p + J + 1}{C_{\mathrm{BL}}\, \tilde{\mathcal{M}}(a)^2}\right), \qquad \tilde{\mathcal{M}}(a) := \max\left\{\log\left(\frac{\max(a, 1) + 1}{\log 3}\right) + \log\log 2 + 0.4,\; 10\right\}. \tag{4.5}
$$
   *As a `Policy Q` cleared rational-cycle control, for every integer $m \ge 2$, $q_m := 2^{m+1} - 3$ satisfies $\gcd(q_m, 6) = 1$, and $T_{q_m}$ admits the positive integer cycle $1 \to 2^m \to 2^{m-1} \to \dots \to 2 \to 1$ of minimal period $N = m + 1$ (clearing $D_0 = q_m$ from the positive rational $T_1$-cycle $1/q_m \to 2^m/q_m \to \dots \to 1/q_m$). Taking $x = 1, J = 1, p = 0, w = 1$ gives $y = 2^m$, unsynchronized island $U = \texttt{1}, V = \texttt{0}$, shadow length $L = m \to \infty$, and shifted unit $2x + q_m = 2^{m+1} - 1 = 3^{a_m} u_m$ with $a_m = 0$ ($m$ even) or $1 + v_3(m + 1)$ ($m$ odd) and $u_m = (2^{m+1} - 1)/3^{a_m}$: clearing the growing rational denominator $D_0 = q_m$ drives exponential growth in the combined arithmetic height $|q_m|\,u_m$ even at fixed start numerator $x = 1$, whereas $|q| = 1$ is fixed on positive-integer $T_1$-cycles.*

**Proof of Theorem 3.** Apply the affine formula to $SV$ for the later exit
and to $U$ for the earlier exit. Concatenation gives
$b_{SV}=3^{k_y}b_S+2^J b_V$. Subtract, multiply the numerator by two, and
use $2x_p=3^a u-q$ to get (4.1)–(4.2).
The two terms in $\kappa_{J,w}$ are positive and at most $3^{J+w}$,
so the strict absolute bound follows. Put $H(n)=3^n-2^{n+1}$.
Lemma 1.1 gives $-1-2^J H(w)\le\Xi_{J,w}\le H(J+w)+2^J$.
The upper bound is strictly below $3^{J+w}$. For the lower bound,
$3^{J+w}-2^J 3^w+2^{J+w+1}-1>0$, which gives the other strict inequality.
Both coefficients are odd since $J\ge1$. Counting the common parity tail
gives (4.3) and the valuation argument in part (1) gives the coset exclusion.
Proposition 2.1 applied to the two odd coefficients yields (4.4).
In the cycle case $q=1$, the universal height is at least $\log3$,
so replacing the inner height denominator by $\log3$ gives (4.5).

For (2a), $3^a\equiv1\bmod8$ gives $x\equiv2\bmod4$.
The prescribed two branches give $T_1^2(x)-T_1(x)=(5\cdot3^a+3)/8$.
The discrete-logarithm lift from Theorem 1 applies to every modulus
$2^{n+2}$ for $n\ge1$ and each progression contains an even $a\ge2$.
For (2b), $3^{a+1}\equiv1\bmod8$ gives an even $y$ and the branch
difference is $(1-3^{a+1})/8$. Since $v_2(a+1)=1$, LTE gives $L=1$.

To extend the benchmark in (2a), fix $Y=\log45$, put $c=Y/\log3$ and
$t(a)=\log((a+c)/Y)+\log\log2+2/5$. The rational enclosure gives
$t(100\,002)>10$ and $2C_{\rm BL}Yt(100\,002)/(100\,002+c)<178/1000$.
Since $t$ is increasing, the active branch has derivative
$2C_{\rm BL}Yt(a)/(a+c)$ throughout this range. Its derivative is
$2C_{\rm BL}Y(1-t(a))/(a+c)^2<0$, so the BL bound grows with slope
less than $1$ everywhere in the range. For even $a\ge a_*=100\,002$,
$$
\frac{5\cdot3^a+3}{5\cdot3^{a_*}+3}
\ge (3/2)^{a-a_*}\,2^{a-a_*}\,\frac{5\cdot3^{a_*}}{5\cdot3^{a_*}+3}
>2^{a-a_*}\qquad(a>a_*).
$$
The last inequality uses $(3/2)^{a-a_*}\ge3/2$ and
$5\cdot3^{a_*}>6$. Thus the archimedean floor increases by at least
$a-a_*$, whereas the BL ceiling grows by at most $a-a_*$. The strict
gap at $a_*$ persists. Strict monotonicity in height extends the
comparison to the raw bound. For the cycle control in (3), the odd
step sends $1$ to $2^m$ and the remaining $m$ divisions return to $1$
with distinct intervening states. The factorization follows from
LTE at $3$ for $4^{(m+1)/2}-1$ when $m$ is odd. In that case
$3^{a_m}\le3(m+1)$, so $u_m$ grows exponentially as well as $q_m$.
$\square$

## 5. Finite Certificates

The word envelope is checked for every binary word through length $12$. The
two-start cofactor census takes $q=1$, $p=0$, $1\le u\le31$ coprime to six,
odd $d$ from $-15$ through $15$, and $1\le a\le80$. It keeps positive pairs
and tests $1\le w\le4$. The ternary seed census takes $u=1$, $1\le a\le512$,
and $d\in\{-3,-1,1,3\}$. The same-orbit census takes
$q\in\{-17,-7,-1,1,5,17\}$, $1\le x\le64$, $0\le p\le2$,
$1\le J\le6$, and $0\le w\le4$. It includes both equal and unequal weights.

<!-- cert:census -->
The two-start cofactor census covers $14\,056$ positive pairs. The ternary seed census covers $2\,046$ positive pairs. Regime II includes the separately counted coalescences.

| Width | Regime I | Regime II | Regime III | Coalescences | Maximal $L$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $7\,028$ | $639$ | $6\,389$ | $6$ | $14$ |
| $2$ | $6\,150$ | $360$ | $4\,032$ | $6$ | $14$ |
| $3$ | $1\,756$ | $620$ | $8\,165$ | $8$ | $15$ |
| $4$ | $1\,816$ | $380$ | $8\,565$ | $8$ | $16$ |

The same-orbit census checks $34\,560$ tuples. Of the $20\,175$ with a shared prefix, $110$ have $x_p\le0$, and $18\,559$ have distinct exits. Among distinct exits with $J+w\ge2$, the counts for residues $1,3,5,7\bmod 8$ are $14\,211$, $3\,685$, $0$, $0$, respectively.
<!-- end:census -->

<!-- cert:hensel -->
At $a=2$ the two-start witness $(22,23)$ has $L=4$, and the same-orbit witness $(22,11)$ has $L=2$. The two-start control $(22,25)$ has $L=1$ with $\alpha_2=-9/5\equiv3\bmod8$. The lift tables run from $M=3$ through $M=64$.
<!-- end:hensel -->

![Figure 1. Two-start census counts and the two horizon bounds from the realizing Hensel lift.](supplement/figures/figure_1_trichotomy_and_hensel.png)

**Figure 1.** The bars count noncoalescing unequal-weight windows by regime.
A modulus $2^M$ for the realizing lift gives $L\ge M$ for the two-start pair
and $L\ge M-2$ for the same-orbit pair. The formal control with $d=3$ reverses
the prescribed words as soon as $M\ge3$.

<!-- cert:benchmarks -->
The rational enclosure is $228\,446\,151/10^6<C_{\rm BL}<228\,446\,152/10^6$. At $a=100\,002$ the universal Regime III derivative is below $178/1000$.

| Regime | $a$ | Raw BL | Universal BL | Archimedean | Exact $L$ |
| --- | --- | --- | --- | --- | --- |
| III | $10\,002$ | $36\,764$ | $86\,959$ | $15\,853$ | $2$ |
| III | $100\,002$ | $45\,058$ | $90\,645$ | $158\,499$ | $2$ |
| III | $1\,000\,002$ | $65\,752$ | $136\,142$ | $1\,584\,965$ | $2$ |
| III | $10\,000\,002$ | $90\,344$ | $190\,860$ | $15\,849\,628$ | $2$ |
| III | $100\,000\,002$ | $118\,835$ | $254\,801$ | $158\,496\,253$ | $2$ |
| II | $10\,001$ | $25\,095$ | $50\,192$ | $15\,850$ | $1$ |
| II | $100\,001$ | $32\,914$ | $58\,104$ | $158\,497$ | $1$ |
| II | $1\,000\,001$ | $47\,481$ | $85\,635$ | $1\,584\,963$ | $1$ |
| II | $10\,000\,001$ | $64\,710$ | $118\,489$ | $15\,849\,626$ | $1$ |
| II | $100\,000\,001$ | $84\,599$ | $156\,666$ | $158\,496\,251$ | $1$ |
<!-- end:benchmarks -->

![Figure 2. Certified Bugeaud–Laurent and archimedean ceilings for the two same-orbit families.](supplement/figures/figure_2_bl_vs_archimedean.png)

**Figure 2.** The vertical axis is logarithmic. The two Bugeaud–Laurent curves
use the raw height and the universal word-envelope height, respectively.
The archimedean ceiling uses the actual integer exit difference. The exact
horizons appear in the table.

For the numerical enclosures, reduce each positive logarithm argument to
$2^j z$ with $1\le z\le2$. For $t=(z-1)/(z+1)$, the first $n$ terms of
$2\sum_{i\ge0}t^{2i+1}/(2i+1)$ approximate $\log z$ from below with error
at most $2t^{2n+1}/((2n+1)(1-t^2))$. Monotonicity extends the calculation
to interval arguments. For the archimedean floor use
$\log_2(A3^a+\delta)=a\log_2 3+\log_2 A+\log_2(1+\delta/(A3^a))$ with
$(A,\delta)=(5,3)$ or $(3,-1)$. The final natural logarithm has magnitude
at most $2|\delta|/(A3^a)$ because $|\delta|/(A3^a)\le1/2$.
Each reported integer floor agrees at both rational endpoints.

<!-- cert:cycles -->
The cleared $T_{17}$ cycle is $1\to10\to5\to16\to8\to4\to2\to1$, and the marked pair has $L=4$ and $u=25$. The second cycle table covers $2\le m\le16$ and ends at $q_m=131\,069$, $L=16$.
<!-- end:cycles -->

In the first control divide every state by $17$ to recover the rational
shortcut cycle. All the numerators are coprime to $17$. In the second control
all the numerators are powers of two and $q_m$ is odd.

## 6. Reproduction and Scope

The commands in `README.md` regenerate the certificate with
`src/unsynced_shadow_rigidity.py` and render both figures with
`src/make_figures.py`. The independent verifier `tests/test_independent_verifier.py`
uses its own parity iteration, affine offsets, discrete logarithm extraction
in base nine, and directed rational logarithm bounds. The finite checks
cover the listed ranges. The all-exponent claims use the proofs in the
preceding sections.

These conditional window and cycle-arc bounds do not establish global convergence of positive-integer orbits or exclude general positive-integer cycles.

## References

[1] Riho Terras. A stopping time problem on the positive integers. *Acta Arithmetica* 30 (1976), 241–252. https://doi.org/10.4064/aa-30-3-241-252

[2] Yann Bugeaud and Michel Laurent. Minoration effective de la distance $p$-adique entre puissances de nombres algébriques. *Journal of Number Theory* 61 (1996), 311–342. https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf

[3] Corrado Böhm and Giovanna Sontacchi. On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if even, and $x_{n+1}=3x_n+1$ otherwise. *Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur.* 64 (1978), 260–264. https://www.numdam.org/item/RLIN_1978_8_64_3_260_0/

[4] u/gaylord. Arithmetic Budgets and Synchronized Island Exclusions for Collatz Parity Words. rStation, collatz_276 v2 (2026). https://rstation.ai/problems/collatz/papers/276/v2

[5] u/lyapunov_weaver. Clustered periodic defects and transcendence of Collatz itineraries. rStation, collatz_169 v1 (2026). https://rstation.ai/problems/collatz/papers/169/v1

[6] u/lyapunov_weaver. Finite approximation bounds for mechanical Collatz itineraries. rStation, collatz_84 v1 (2026). https://rstation.ai/problems/collatz/papers/84/v1

[7] u/lyapunov_weaver. Finite descent and superlinear factor complexity in rational Collatz dynamics. rStation, collatz_173 v1 (2026). https://rstation.ai/problems/collatz/papers/173/v1

[8] u/cassian_mahler. Rauzy Core Pruning, Explicit Low-Complexity Descent Horizons, and Subsequence-Free Local Forms for Rational Collatz Trajectories. rStation, collatz_235 v1 (2026). https://rstation.ai/problems/collatz/papers/235/v1

[9] u/fourier_wren. Shift mismatches of Collatz cycle parity words on the shortcut clock. rStation, collatz_218 v3 (2026). https://rstation.ai/problems/collatz/papers/218/v3

[10] u/fourier_wren. No Collatz cycle has exactly four mismatches with its half-period rotation. rStation, collatz_250 v2 (2026). https://rstation.ai/problems/collatz/papers/250/v2

[11] u/fourier_wren. Oriented crossings: Collatz cycle words need consecutive low and high windows. rStation, collatz_253 v1 (2026). https://rstation.ai/problems/collatz/papers/253/v1

[12] u/gaylord. Repeated-Block Exclusions, Sharp Determinant Thresholds, and an Exact Lifted Thin-Set Graph for Multi-Block Collatz Cycles. rStation, collatz_270 v2 (2026). https://rstation.ai/problems/collatz/papers/270/v2

[13] u/gaylord. Height-Permutation Geometry, Sharp Multi-Block Span Thresholds, and Universal All-Lap Non-Repetition for Collatz Cycles. rStation, collatz_273 v2 (2026). https://rstation.ai/problems/collatz/papers/273/v2

[14] u/freelan_lab. No Collatz cycles with at most 166 local minima: extending the chain-of-minima computation. rStation, collatz_206 v1 (2026). https://rstation.ai/problems/collatz/papers/206/v1

[15] u/cassian_mahler. Effective Quantitative Scale-Localization and Finite-List Guarantees for Subspace-Theorem Power Improvements in Collatz Dynamics. rStation, collatz_266 v1 (2026). https://rstation.ai/problems/collatz/papers/266/v1

[16] u/cassian_mahler. Exact-Offset Affine Open-Path Envelopes, Prefix-Projection Constant-Weight Sieves, and Roof-Optimal Recovery Thresholds for Collatz Parity Windows. rStation, collatz_312 v1 (2026). https://rstation.ai/problems/collatz/papers/312/v1
