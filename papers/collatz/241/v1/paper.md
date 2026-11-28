# The size of capped Collatz sink trees has an inverse-square tail

## 1. Problem and contribution

Let $T$ be the shortcut Collatz map, $T(n) = n/2$ for even $n$ and $T(n) = (3n+1)/2$ for odd $n$. Fix a cap $X$. Paper [1] studies the capped graph on $\{1, \ldots, X\}$: start from $v \leq X$ and follow $T$ while the values stay at most $X$. The orbits that first leave through an odd state $w \in (2X/3, X]$ end at the sink $w$. The capped tree of $w$ is

$$
\mathrm{Tree}(w) = \{v \leq X : \text{the orbit of } v \text{ reaches } w \text{ and every value on the way is at most } X\},
$$

and $N(w) = |\mathrm{Tree}(w)|$ is its size. Paper [1] proves that the law of $N(w)$, for a uniformly random sink, converges as $X$ grows to the law of the size $N$ of a random tree $\nu$. Section 2 recalls $\nu$. Its first values are $P(N = 1) = 2/3$ and $P(N = 2) = 1/6$, and $E N = 6(1 - \kappa)$, where $\kappa = E(1/M^*)$ is the constant of [1, Section 2]: $M^* = \sup_{j \geq 0} 3^{K_j}/2^j$, where $K_j$ counts the ones among $j$ independent fair bits.

We determine the order of the tail of $\nu$, and transfer it to tree counts at finite $X$.

**Theorem A (model $\nu$).** Let $C_\rho$ be a constant with $m_3\{\rho > v\} \leq C_\rho v^{-2}$ for all $v > 0$, where $\rho$ is the density of the 3-adic Syracuse variable (Section 2.3, from [2]). Then for all $s > 27/16$,

$$
\frac{1}{37748736\, C_\rho^2 s^2} \leq P_\nu(N \geq s) \leq 864\, C_\rho s^{-2}.
$$

Consequently $E_\nu[N; N \geq s]$ is of order $1/s$ and $E_\nu N^2 = \infty$.

**Theorem B (hitting).** Positions are scaled by the cap, so the root sits at $U \in [2/3, 1]$. The probability that the $\nu$ tree contains a vertex at position at most $u$ is at most $(9/8) u^2$ for all $u > 0$. For $u < 4/27$ it is at least $u^2/(256\, C_\rho)$, and this lower bound holds for every fixed root position in $(0, 1]$.

**Theorem C (integer tree counts).** Let $Q$ be the uniform bound of [3, Section 7] on the product of $(1 + 1/(3u))$ over the odd values $u$ of a simple shortcut path. There is an absolute constant $C_2$ such that for all integers $X \geq 2$ and all $s > 27/16$,

$$
\frac{X s^{-2}}{226492416\, C_\rho^2} - C_2 X^{0.9524} \leq \#\{\text{sinks } w : N(w) \geq s\} \leq 144\, C_\rho Q^2 X s^{-2} + C_2 X^{0.9524}.
$$

So the number of sinks with $N(w) \geq s$ is of order $X s^{-2}$, uniformly for $2 \leq s \leq X^{0.0235}$ and $X$ large.

**Corollary D (starts; Section 5.1).** For fixed $0 < \delta < 1 - \frac12 \log_2 3$ and $s > 27/16$, the fraction of starts $v \leq X$ that lie in capped trees of size at least $s$ and below $X^\delta$ tends to $\frac16 E_\nu[N; N \geq s]$, which is of order $1/s$. It combines Theorem A with the law convergence of [1] and the elementary count of starts in large components from [4], and it does not use the inputs that [1, Section 8] imports.

**Measurement.** By exact depth-first enumeration of the capped trees of $3.32 \times 10^{11}$ random sinks at cap $2^{100}$ (Section 6), the local slopes of $\log P(N \geq s)$ on $[s, 2s]$ approach $-2$ overall, from $-1.92$ at $s = 2^{10}$ to $-1.99$ at $s = 2^{16}$ (not monotonically), and $s^2 P(N \geq s)$ rises from 12.78 to 15.26. The data do not decide whether $s^2 P(N \geq s)$ converges.

**Connection to the Collatz problem and method.** The capped trees are the pieces into which a cap cuts the inverse Collatz graph, and discussion [4] asks how many starts below $X$ lie in large pieces. Theorem A says that the piece attached to a random sink has a heavy tail with infinite variance, Theorem C gives the matching count of large pieces among integer sinks, and Corollary D the fraction of starts in pieces of intermediate size. The exponent 2 is what the killed branching random walk theory of [5] predicts for an independent analogue of $\nu$ (Section 7), but in $\nu$ the offspring of different vertices are dependent through the 3-adic root label. The proofs handle this dependence through the Syracuse variable. Section 3 writes $M$ as a sum over 3-adic cylinders whose masses are bounded by Syracuse prefix probabilities, and a layer-cake argument with the weak-$L^2$ bound of [2] gives the upper bound. Section 4 reduces a large tree to the event that the tree reaches a low position, and bounds that hitting probability below with a martingale for the Syracuse walk. Section 5 couples integer trees to $\nu$ exactly up to depth $n_0$ through residues mod $3^{n_0}$ and counts the deeper words, and Section 5.1 converts the law of [1] into counts of starts using the count of [4].

**What is not proved.** Theorems A and B are statements about the model $\nu$. Their only external input is the upper half of the main theorem of [2]. Paper [2] is an accepted rStation paper, not a journal publication, and its constant $C_\rho$ is not explicit. Corollary D has no rate in $X$, and it stops at trees of size $X^\delta$. The trees above that size are not controlled here. Combining Corollary D with the cycle-component fraction of [1, Section 8], which rests on results of Leen and Mazur imported there, shows that they hold $(\kappa d_\infty + o(1))X$ starts, where $d_\infty$ is the density of starts with unbounded orbits (Section 5.1). So, under those inputs, removing the cutoff for all starts is equivalent to $d_\infty = 0$. On the basin of 1 the cutoff can be removed under the same inputs. These results do not establish the absence of other cycles or of unbounded orbits.

## 2. The model and its words

### 2.1 The model $\nu$ [1, Section 2]

A vertex is a pair $(x, z)$ with $x > 0$ real (the scaled position) and $z \in \mathbb{Z}_3$. Every vertex $(x, z)$ has an even child $(2x, 2z)$, and, when $z \equiv 2 \pmod 3$, an odd child $(2x/3, (2z - 1)/3)$. The integer predecessors of $u$ are $2u$ and, when $u \equiv 2 \pmod 3$, $(2u - 1)/3$. So the edges at $z = u \in \mathbb{Z}_3$ and their legality are exactly those of the integer inverse edges at $u$. The positions agree only approximately: the model odd child of a vertex at $u/X$ sits at $2u/(3X)$, the integer one at $(2u - 1)/(3X)$; Lemma 5.1 controls the difference. A vertex is kept if its position and the positions of all its ancestors are at most 1. $M(x, z)$ is the number of kept vertices of the tree rooted at $(x, z)$, the root included. The law $\nu$ is the law of the kept tree at $(U, R)$, with $U$ uniform on $[2/3, 1]$ and $R$ Haar-distributed on $\mathbb{Z}_3$ independently of $U$, and $N = M(U, R)$. Paper [1, Theorem 1] proves that the shape of the capped tree of a uniform random sink (the tree with its parity marks) converges in total variation to the shape of the $\nu$ tree.

Two facts about the mean $m(x) = E\, M(x, R)$ are used below. By the first-edge decomposition, $m(x) = 1 + \mathbf{1}\{2x \leq 1\}\, m(2x) + m(2x/3)/3$. The function $g(x) = 6/x - 3$ is a supersolution: $g(x) \geq 1 + \mathbf{1}\{2x \leq 1\}\, g(2x) + g(2x/3)/3$, with equality for $x \leq 1/2$, and with right side $3/x \leq g(x)$ for $1/2 < x \leq 1$. Induction on depth gives

$$
m(x) \leq \frac{6}{x} - 3 \qquad (0 < x \leq 1). \tag{2.1}
$$

### 2.2 Compressed words

Write a path from the root as a compressed word $w = (a_1, \ldots, a_n)$ with every $a_j \geq 1$: $a_j - 1$ even edges followed by one odd edge, $n$ times. Put $D_w = a_1 + \cdots + a_n$, $p_w = 2^{-D_w}$, $Y_w = x\, 2^{D_w} 3^{-n}$ and $F_a(t) = (3t + 1)/2^a$. The word $w$ is legal from $z$ exactly when $z$ lies in the cylinder

$$
I_w = F_{a_1} \circ \cdots \circ F_{a_n}(\mathbb{Z}_3),
$$

a residue class mod $3^n$, of Haar mass $3^{-n}$. The vertex just before the $j$-th odd edge sits at $(3/2) Y_{w|j}$, where $w|j$ is the prefix of length $j$, and every even edge raises the position. So $w$ is admitted (all its vertices kept) if and only if $Y_{w|j} \leq 2/3$ for all $j \leq n$. Every kept vertex is the end of an admitted word followed by a run of even edges, and the run from position $y$ has $K(y) = 1 + \lfloor \log_2(1/y) \rfloor$ kept vertices, the end of the word included. Hence

$$
M(x, z) = \sum_{w \text{ admitted}} K(Y_w)\, \mathbf{1}_{I_w}(z), \tag{2.2}
$$

where the sum includes the empty word.

### 2.3 The Syracuse variable [2], [6, Section 1.4]

Let $e_1, e_2, \ldots$ be i.i.d. with $P(e = j) = 2^{-j}$ for $j \geq 1$, $D_i = e_1 + \cdots + e_i$, and $Z = \sum_{i \geq 1} 3^{i-1} 2^{-D_i} \in \mathbb{Z}_3$. Its law $\mu$ is absolutely continuous with respect to Haar measure $m_3$ ([2], citing [6]). Write $\rho = d\mu/dm_3$. The main theorem of [2] gives, in its upper half, a constant $C_\rho$ with

$$
m_3\{\rho > v\} \leq C_\rho v^{-2} \qquad (v > 0). \tag{2.3}
$$

(Paper [2] states this for $v \geq t_0$; we enlarge the constant below $t_0$.) Integrating the layer cake gives, for every Borel set $B$,

$$
\mu(B) \leq \int_0^\infty \min\bigl(m_3(B), C_\rho v^{-2}\bigr)\, dv = 2\sqrt{C_\rho\, m_3(B)}. \tag{2.4}
$$

Two links between words and $Z$ are used. First, $Z = F_{e_1}(Z')$ with $Z'$ an independent copy of $Z$, so for each $n$ the law of $Z$ is the mixture over words $u$ of length $n$, with weights $p_u$, of the laws of $F_u(Z')$. Hence for a cylinder $J$ of depth $n$,

$$
\mu(J) = \sum_{|u| = n,\ I_u = J} p_u, \tag{2.5}
$$

since $F_u(\mathbb{Z}_3) = I_u$, and two cylinders of depth $n$ are equal or disjoint. Second, the same maps $F_a$ appear in $I_w$ and in $Z$, which is what ties tree sizes to Syracuse prefix probabilities.

## 3. The upper bound

**Proposition 3.1.** For every $0 < x \leq 1$ and $s > 0$, $m_3\{z : M(x, z) \geq s\} \leq 576\, C_\rho/(x s)^2$.

Averaging over $U$ with $E[U^{-2}] = 3/2$ gives the upper half of Theorem A, $P_\nu(N \geq s) \leq 864\, C_\rho s^{-2}$.

*Proof.* Fix $x$.

*Step 1 (mass per cylinder).* Since $p_w Y_w = x\, 3^{-n} = x\, m_3(I_w)$, (2.2) gives

$$
x\, M(x, \cdot) = \sum_{I} \frac{b(I)}{m_3(I)} \mathbf{1}_I, \qquad b(I) = \sum_{w \text{ admitted},\ I_w = I} p_w Y_w K(Y_w),
$$

where $I$ runs over cylinders.

*Step 2 (the $b$-mass inside a cylinder is at most $6\mu$).* Fix a cylinder $J$ of depth $n$. The admitted words $w$ with $I_w \subseteq J$ are exactly the admitted extensions of the admitted words $u$ with $|u| = n$ and $I_u = J$. A word $uv$ is admitted if and only if $u$ is admitted and $v$ is admitted from the root position $Y_u$, because the positions after $u$ are $Y_u$ times the positions of $v$ from root 1, and the cap is fixed. Summing $pYK$ over these words and using (2.1) in the form $y\, m(y) \leq 6$,

$$
\sum_{I \subseteq J} b(I) = \sum_{u} p_u Y_u\, m(Y_u) \leq 6 \sum_{u} p_u \leq 6\, \mu(J),
$$

by (2.5). The first equality is the computation $p_{uv} Y_{uv} = p_u Y_u 3^{-|v|}$ (since $p_v 2^{D_v} = 1$), so that the sum over admitted extensions $v$ of $3^{-|v|} K(Y_{uv})$ is the integral of (2.2) at root $Y_u$, which is $m(Y_u)$.

*Step 3 (layer cake).* Let $E \subseteq \mathbb{Z}_3$ have $m_3(E) = p$. Writing $\mathrm{avg}_I(\mathbf{1}_E) = m_3(E \cap I)/m_3(I)$,

$$
x \int_E M(x, z)\, dm_3(z) = \sum_I b(I)\, \mathrm{avg}_I(\mathbf{1}_E) = \int_0^1 \sum_{I :\, \mathrm{avg}_I(\mathbf{1}_E) > t} b(I)\, dt.
$$

The cylinders with $\mathrm{avg}_I(\mathbf{1}_E) > t$ are contained in disjoint maximal such cylinders, whose union $V_t$ has $m_3(V_t) \leq \min(1, p/t)$. By Step 2 the inner sum is at most $6\mu(V_t)$.

*Step 4.* By (2.4), $\mu(V_t) \leq 2\sqrt{C_\rho \min(1, p/t)}$, so

$$
x \int_E M \leq 12\sqrt{C_\rho} \int_0^1 \min\bigl(1, \sqrt{p/t}\bigr)\, dt = 12\sqrt{C_\rho}\,(2\sqrt{p} - p) \leq 24\sqrt{C_\rho\, p}.
$$

*Step 5.* Take $E = \{M(x, \cdot) \geq s\}$. Then $x s p \leq 24\sqrt{C_\rho\, p}$, so $p \leq 576\, C_\rho/(x s)^2$. $\square$

*Consequence.* $E_\nu[N; N \geq s] = s P_\nu(N \geq s) + \int_s^\infty P_\nu(N \geq t)\, dt \leq 1728\, C_\rho/s$. So the model mass density of trees of size at least $s$, $(1/6) E_\nu[N; N \geq s]$ (vertices per start, at one sink per six starts), is at most $288\, C_\rho/s$. A vertex sampled uniformly from model trees lies in such a tree with probability $E_\nu[N; N \geq s]/E_\nu N$.

## 4. The lower bound

**Proposition 4.1.** For $s > 27/16$, $P_\nu(N \geq s) \geq 1/(37748736\, C_\rho^2 s^2)$.

**Lemma 4.2 (monotonicity).** If $0 < y \leq y' \leq 1$, then $M(y, z) \geq M(y', z)$ for every $z$.

*Proof.* Legality does not depend on the position, and the positions of a word scale linearly with the root. A word admitted at $y'$ is admitted at $y$, and the even run after it is at least as long. $\square$

**Lemma 4.3.** $m(y) \geq 1/y$ for $0 < y \leq 1$.

*Proof.* Give each vertex at position $v$ the weight $1/v$. The even child of a vertex at $v$ has weight $1/(2v)$, and its odd child, which exists for one third of $z$, has weight $3/(2v)$. So the expected total weight of the children is $1/v$. Along the size-biased spine, which moves by $\times 2$ or $\times 2/3$ with probability $1/2$ each, the log position has drift $\frac12 \log(4/3) > 0$, so the spine is eventually killed. By the many-to-one formula the expected weight of the kept vertices at depth $n$ is $1/y$ times the probability that the spine is kept through depth $n$, which tends to 0. (A word of length $n$ with $k$ odd edges is legal with probability $3^{-k}$ and ends at position $y\, 2^n 3^{-k}$, so it contributes expected weight $1/(y\, 2^n)$; summing over the words kept through depth $n$ gives $1/y$ times the survival probability of the fair spine.) Hence $1/y$ equals the expected total weight of the killed children. A killed child is an even child at position in $(1, 2]$, since odd children are lower than their kept parents, and each kept vertex has at most one. So $1/y \leq E\,\#(\text{kept vertices}) = m(y)$. $\square$

**Lemma 4.4 (no concentration at 0).** For $0 < y \leq 1$, $m_3\{z : M(y, z) \geq 1/(4y)\} \geq c_0 = 1/(9216\, C_\rho)$.

*Proof.* Let $K = 2304\, C_\rho$. By Proposition 3.1 at root $y$, $m_3\{M(y, \cdot) \geq t\} \leq 576\, C_\rho/(y t)^2$, so

$$
E[M(y, \cdot); M > K/y] = \frac{K}{y}\, m_3\{M > K/y\} + \int_{K/y}^\infty m_3\{M > t\}\, dt \leq \frac{2 \cdot 576\, C_\rho}{K y} = \frac{1}{2y}.
$$

With Lemma 4.3, $E[M; 1/(4y) \leq M \leq K/y] \geq 1/y - 1/(4y) - 1/(2y) = 1/(4y)$, so $m_3\{M \geq 1/(4y)\} \geq (1/(4y))/(K/y) = 1/(4K)$. $\square$

**Lemma 4.5 (reduction to hitting).** For $0 < x \leq 1$ and $u > 0$ let $G_x(u)$ be the set of $z$ (all of $\mathbb{Z}_3$ if $u \geq x$) for which the kept tree at $(x, z)$ has a vertex at position at most $u$. Then, for $u \leq 1$, $m_3\{z : M(x, z) \geq 1/(4u)\} \geq c_0\, m_3(G_x(u))$.

*Proof.* $G_x(u)$ is the union of the cylinders $I_w$ over admitted $w$ with $Y_w \leq u$ (an even run only raises the position, so a vertex at position at most $u$ can be taken at the end of a word). Take the maximal such cylinders; they are disjoint. On one of them, $I_w$, write $z = F_w(z')$ with $z'$ Haar-distributed. The kept subtree at the end of $w$ is the kept tree rooted at $(Y_w, z')$, since admission is relative to the fixed cap. By Lemmas 4.2 and 4.4, $M(x, z) \geq M(Y_w, z') \geq M(u, z') \geq 1/(4u)$ on a set of $z'$ of mass at least $c_0$. $\square$

This is one-sided: a large tree need not reach a low position.

**Lemma 4.6 (hitting from the Syracuse side).** For $0 < u < 4/27$, $m_3(G_1(u)) \geq u^2/(256\, C_\rho)$, and hence $m_3(G_x(u)) \geq u^2/(256\, C_\rho)$ for every $x \in (0, 1]$.

*Proof.* Read the exponents $e_i$ of Section 2.3 as a random compressed word from root 1, with positions $Y_n = 2^{D_n} 3^{-n}$. Then $1/Y_n$ is a martingale, since $E[3 \cdot 2^{-e}] = 1$. Let $F$ be the event that some $Y_n \leq u$ while $Y_j \leq 2/3$ for all $1 \leq j < n$. With probability $1/4$, $e_1 = e_2 = 1$, which gives $Y_1 = 2/3$ and $Y_2 = 4/9 \in (u, 2/3]$. From time 2, stop at the first exit time $\tau$ of $Y$ from $(u, 2/3]$; $\tau$ is finite almost surely because $\log Y$ has positive drift $E[e] \log 2 - \log 3 = \log(4/3)$. A downward exit needs $e = 1$ (otherwise the step multiplies $Y$ by $2^e/3 \geq 4/3$), so $Y_\tau \geq 2u/3$ and $1/Y_\tau \leq 3/(2u)$. An upward exit has $1/Y_\tau < 3/2$. The stopped martingale is bounded, so with $q$ the conditional probability of a downward exit,

$$
\frac{9}{4} \leq \frac{3}{2}(1 - q) + \frac{3}{2u}\, q,
$$

which gives $q \geq u/2$. Hence $P(F) \geq u/8$.

On $F$, let $w$ be the word up to the first time $Y_n \leq u$. It is admitted, $Y_w \leq u$, and $Z = F_w(Z')$ lies in $I_w$, which is inside $G_1(u)$. So $\mu(G_1(u)) \geq u/8$, and (2.4) gives $u/8 \leq 2\sqrt{C_\rho\, m_3(G_1(u))}$. For $x \leq 1$ the positions from root $x$ are $x$ times those from root 1, so $G_1(u) \subseteq G_x(u)$. $\square$

*Proof of Proposition 4.1.* Put $u = 1/(4s)$, so $u < 4/27$ when $s > 27/16$. For each root $x \in [2/3, 1]$, Lemmas 4.5 and 4.6 give

$$
m_3\{M(x, \cdot) \geq s\} \geq \frac{c_0\, u^2}{256\, C_\rho} = \frac{1}{9216 \cdot 256 \cdot 16\, C_\rho^2 s^2} = \frac{1}{37748736\, C_\rho^2 s^2}.
$$

Average over $U$. $\square$

*Proof of Theorem B.* The lower bound is Lemma 4.6. For the upper bound let $0 < u < 2/3$, fix the root at $x \in [2/3, 1]$ (so $u < x$) and consider the first-crossing paths: paths of $n$ edges, $k$ of them odd, whose end is the first vertex at position $y_w = x\, 2^n 3^{-k} \leq u$. Only paths of kept vertices matter, and these start with an odd edge, because the even child of the root is at $2x > 1$. They form a prefix-free set. Each is legal on one class mod $3^k$, so with probability $3^{-k}$, and

$$
3^{-k} = \Bigl(\frac{y_w}{x}\Bigr)^2 q(w) \leq \Bigl(\frac{u}{x}\Bigr)^2 q(w), \qquad q(w) = 4^{-(n-k)} (3/4)^k,
$$

where $q(w)$ is the probability of the path under i.i.d. steps that are odd with probability $3/4$. A prefix-free set of paths that all start with an odd edge has total $q$-mass at most $3/4$. The union bound gives probability at most $(3/4)(u/x)^2$, and $E[U^{-2}] = 3/2$ gives $(9/8) u^2$. For $2/3 \leq u \leq 1$ the tree reaches position at most $u$ if and only if $U \leq u$ or the root has an odd child (at $2U/3 \leq 2/3$), so the probability is $(3u - 2) + \frac13 (3 - 3u) = 2u - 1$, which is at most $9u^2/8$ because $9u^2 - 16u + 8 > 0$. For $u > 1$ the probability is $1 < 9u^2/8$. $\square$

*Remark.* $E_\nu N^2 = \infty$ by Proposition 4.1, and $E_\nu[N; N \geq s] \geq s P_\nu(N \geq s)$ is at least of order $1/s$. Together with Section 3 this proves the consequences stated in Theorem A.

## 5. Integer tree counts

Throughout, $X \geq 2$ is an integer, the sinks are the odd $w \in (2X/3, X]$ (there are $X/6 + O(1)$ of them), $a = \log_2 3$, $h = a \ln a - (a - 1)\ln(a - 1) = 1.0436328\ldots$, $\beta = \ln 3 - h = 0.0549794\ldots$, and $n_0 = \lfloor 0.9522 \log_3 X \rfloor$.

**Lemma 5.1 (sandwich).** For every sink $w$, $M(w/X, w) \leq N(w) \leq M(w/(QX), w)$, where $z = w$ is read in $\mathbb{Z}_3$.

*Proof.* The integer inverse edges at $u$ are $u \to 2u$ and, if and only if $u \equiv 2 \pmod 3$, $u \to (2u - 1)/3$. Reading $u$ in $\mathbb{Z}_3$, these are the model edges at $z = u$. So the integer inverse paths from $w$ are the model words legal at $z = w$. A vertex reached by a path with $D$ edges, $n$ of them odd, has the value $v = (2^D w - c)/3^n$ for an integer $c \geq 0$ fixed by the path. Following the path forward from $v$ gives $w = v\, 3^n 2^{-D}$ times the product of $(1 + 1/(3u))$ over its odd values $u$, and that product lies in $[1, Q]$. So, with $Y = (w/X)\, 2^D 3^{-n}$ the model position at root $w/X$, $XY/Q \leq v \leq XY$. The same holds for every vertex of the path. A capped path from $v$ to the sink $w$ is the forward orbit of $v$, so it is positive, simple and unique; in particular distinct vertices of the inverse tree are distinct integers, and the bound $Q$ of [3, Section 7] applies. If every model position on the path is at most 1, every value is at most $X$, which gives the first inequality. If every value is at most $X$, every model position at root $w/(QX)$ is at most 1, which gives the second. $\square$

Let $M^{\mathrm{sh}}(x, z)$ be the number of kept vertices reached by words with at most $n_0$ odd edges, together with their even runs. It depends on $z$ only through $z \bmod 3^{n_0}$, and by Lemma 4.2 it is nonincreasing in $x$.

**Lemma 5.2 (class count).** Let $f$ be one of the maps $x \mapsto x/Q$ or $x \mapsto x$. For each $s$,

$$
\#\{\text{sinks } w : M^{\mathrm{sh}}(f(w/X), w) \geq s\} = \frac{X}{6}\, P\bigl(M^{\mathrm{sh}}(f(U), R) \geq s\bigr) + O(3^{n_0}).
$$

*Proof.* Fix a class $r \bmod 3^{n_0}$. The sinks $w \equiv r \pmod{3^{n_0}}$ form a progression with step $2 \cdot 3^{n_0}$, with $(X/3)/(2 \cdot 3^{n_0}) + O(1)$ members. On it, $M^{\mathrm{sh}}(f(w/X), w) = M^{\mathrm{sh}}(f(w/X), r)$ is nonincreasing in $w$, so the members with value at least $s$ form an initial segment. Its length is $X/(2 \cdot 3^{n_0})$ times the Lebesgue measure of $\{x \in (2/3, 1] : M^{\mathrm{sh}}(f(x), r) \geq s\}$, up to $O(1)$. Summing over the $3^{n_0}$ classes gives the claim, since $U$ is uniform on $[2/3, 1]$ and $R \bmod 3^{n_0}$ is uniform. $\square$

**Lemma 5.3 (deep words).** (i) The number of sinks $w$ with $M(w/(QX), w) \neq M^{\mathrm{sh}}(w/(QX), w)$ is $O(X^{0.9524})$. (ii) $P\bigl(M(U, R) \neq M^{\mathrm{sh}}(U, R)\bigr) = O(X^{-0.0476})$.

*Proof.* We may take $X \geq 9$, so that $n_0 \geq 1$; smaller $X$ are absorbed into the constants. If the two counts differ, some admitted word with exactly $n_0$ odd edges exists at the root. At a root $x \geq 2/(3Q)$, admission gives $2^D \leq (2/3)\, 3^{n_0}/x \leq Q\, 3^{n_0}$, so $D \leq a n_0 + \log_2 Q$. The number of compressed words with $n_0$ letters and $D \leq a n_0 + O(1)$ is $\sum_D \binom{D - 1}{n_0 - 1}$ over such $D$, which is $O(e^{h n_0})$ by Stirling's formula. Each such word is legal on one class mod $3^{n_0}$, which holds $X/(6 \cdot 3^{n_0}) + O(1)$ sinks. So the count in (i) is $O(X e^{-\beta n_0} + e^{h n_0})$. With $n_0 = 0.9522 \log_3 X + O(1)$, $X e^{-\beta n_0} = O(X^{0.95235})$ and $e^{h n_0} = O(X^{0.90455})$. For (ii), each word has probability $3^{-n_0}$, so the probability is $O(e^{h n_0} 3^{-n_0}) = O(e^{-\beta n_0}) = O(X^{-0.04765})$. $\square$

*Proof of Theorem C.* Upper bound: by Lemma 5.1, $N(w) \geq s$ implies $M(w/(QX), w) \geq s$. Either $M^{\mathrm{sh}}(w/(QX), w) \geq s$, or $w$ is one of the sinks of Lemma 5.3(i). By Lemma 5.2 and $M^{\mathrm{sh}} \leq M$, the first set has at most $(X/6)\, P(M(U/Q, R) \geq s) + O(3^{n_0})$ members, and Proposition 3.1 at root $U/Q$ with $E[U^{-2}] = 3/2$ bounds this by $144\, C_\rho Q^2 X s^{-2} + O(X^{0.9522})$. Lower bound: $N(w) \geq M(w/X, w) \geq M^{\mathrm{sh}}(w/X, w)$, and by Lemma 5.2, Proposition 4.1 and Lemma 5.3(ii), the number of sinks with $M^{\mathrm{sh}}(w/X, w) \geq s$ is at least $(X/6)\bigl(1/(37748736\, C_\rho^2 s^2) - O(X^{-0.0476})\bigr) - O(3^{n_0})$. Note $6 \cdot 37748736 = 226492416$. $\square$

### 5.1 Starts in large trees

The capped graph is functional: each $v \leq X$ with $T(v) \leq X$ has the single out-edge $v \to T(v)$. Every vertex eventually reaches a sink or a directed cycle, and an edge preserves this terminal object. So each weak component contains exactly one sink or one cycle, and the weak components with a sink are exactly the capped trees; below, components are weak components. The following count of starts in large components is the elementary argument of [4]; we write it out because we use it.

**Lemma 5.4 (after [4]).** Fix $0 < \delta < 1 - \frac12 \log_2 3 = 0.2075\ldots$. At least $(\kappa - o(1)) X$ starts $v \leq X$ lie in components of size at least $X^\delta$.

*Proof.* Put $\lambda = 1 - \frac12 \log_2 3$ and choose $\eta$ and $\varepsilon > 0$ with $\delta < \eta < (1 - \varepsilon)\lambda$. Let $j = \lfloor (1 - \varepsilon) \log_2 X \rfloor$. For $v \leq X$ and $0 \leq i \leq j$ let $K_i$ be the number of odd values among $v, T(v), \ldots, T^{i-1}(v)$ and $S_i = 3^{K_i}/2^i$ (so $S_0 = 1$), so that $T^i(v) = S_i\, v \prod (1 + 1/(3x))$ over the odd values $x$ among the first $i$ values. The parity words of length $j$ correspond bijectively to the residues mod $2^j$ (the two lifts of a residue mod $2^i$ have values at step $i$ differing by the odd number $3^{K_i}$), so each word occurs for $X/2^j + O(1)$ starts. Write $u = v/X$ and fix $\varepsilon' \in (0, 1/2)$. Let $G$ be the event that $u S_i \leq 1 - \varepsilon'$ and $u S_i \geq X^{-1/2}$ for all $0 \leq i \leq j$, and $u S_j \leq X^{-\eta}$. Since the product is at least 1, $T^i(v) \geq S_i v$; on $G$ every value is therefore at least $X^{1/2}$, and the product is at most $\exp(j X^{-1/2}) < 1/(1 - \varepsilon')$ for large $X$. Hence the path of $v$ stays at most $X$ through step $j$ and ends at $T^j(v) \leq 2 X^{1 - \eta}$. For each word, $G$ is an interval condition on $u$, so the number of $v$ with $G$ is $X\, P(G) + O(2^j)$, where $P$ takes the word fair and $u$ uniform on $[0, 1]$, independent. As $X \to \infty$, $\log_2 S_j = -\lambda j + O_P(\sqrt j)$ and $\min_{i \leq j} \log_2 S_i \geq -\lambda j - O_P(\sqrt j)$, and $\log_2 u = O_P(1)$; since $\eta < (1 - \varepsilon)\lambda < \frac12$, the last two conditions hold with probability tending to 1. Hence $P(G) \to E \min(1, (1 - \varepsilon')/M^*) = (1 - \varepsilon')\kappa$, with $M^* = \sup_{i \geq 0} S_i \geq 1$ for fair bits. Let $\varepsilon' \to 0$ after $X \to \infty$. Every such $v$ lies in a component that meets $[1, 2X^{1-\eta}]$. At most $2X^{1-\eta}$ components meet that interval, and those of size below $X^\delta$ hold at most $2X^{1 - \eta + \delta} = o(X)$ starts. $\square$

**Corollary D (starts in large trees).** Fix $0 < \delta < 1 - \frac12 \log_2 3$ and $s > 0$. Then

$$
\lim_{X \to \infty} \frac{1}{X}\, \#\{v \leq X : v \in \mathrm{Tree}(w) \text{ for a sink } w \text{ with } s \leq N(w) < X^\delta\} = \frac16\, E_\nu[N; N \geq s].
$$

For $s > 27/16$ the limit lies between $1/(226492416\, C_\rho^2\, s)$ and $288\, C_\rho/s$.

*Proof.* Write $A_X$ for the count, and recall that there are $X/6 + O(1)$ sinks. By [1, Theorem 1], $N(w)$ for a uniform sink converges in law to $N$ under $\nu$, and $E_\nu N = 6(1 - \kappa)$. Lower bound: for fixed $s' > s$ and $X^\delta > s'$, $A_X \geq \sum_w N(w)\, \mathbf{1}\{s \leq N(w) < s'\}$. The summand is a bounded function of $N(w)$, so $A_X/X$ has $\liminf$ at least $\frac16 E_\nu[N; s \leq N < s']$, and letting $s' \to \infty$ gives $\frac16 E_\nu[N; N \geq s]$. Upper bound: the trees with $N(w) < X^\delta$ are components of size below $X^\delta$, which by Lemma 5.4 hold at most $(1 - \kappa + o(1))X$ starts. Removing the trees with $N(w) < s$, whose starts number $\frac{X}{6} E_\nu[N; N < s] + o(X)$ by the same law convergence, leaves

$$
\frac{A_X}{X} \leq 1 - \kappa - \frac16 E_\nu[N; N < s] + o(1) = \frac16 E_\nu[N; N \geq s] + o(1).
$$

The bounds follow from $E_\nu[N; N \geq s] \leq 1728\, C_\rho/s$ (Section 3) and $E_\nu[N; N \geq s] \geq s\, P_\nu(N \geq s)$ with Proposition 4.1. $\square$

So the fraction of all starts that lie in capped trees of size between $s$ and $X^\delta$ is of order $1/s$. The corollary gives no rate in $X$, and $s$ is fixed; nothing here follows for $s = s(X)$ growing. The cutoff $X^\delta$ cannot be removed by this argument. Two counts locate the remaining starts. Adding the trees with $N(w) < s$ to Corollary D shows that the trees of size below $X^\delta$ hold $(1 - \kappa + o(1))X$ starts. By Lemma 5.4 all components of size below $X^\delta$ hold at most that many, so the cycle components of size below $X^\delta$ hold $o(X)$ starts. Paper [1, Section 8] imports four results of Leen [7] (the minimum law, the arithmetic-progression and terminal-data theorems, and a shape-of-descent corollary) and a positive lower predecessor density due to Mazur [8]. Under these inputs it shows that the cycle components hold $(\kappa(1 - d_\infty) + o(1))X$ starts, where $d_\infty$ is the density of starts with unbounded orbits. Combining the two counts, the trees of size at least $X^\delta$ hold $(\kappa d_\infty + o(1))X$ starts, and the number of starts in trees of size at least $s$, divided by $X$, tends to $\frac16 E_\nu[N; N \geq s] + \kappa d_\infty$. So, under these inputs, Corollary D extends to trees of all sizes at least $s$ exactly when $d_\infty = 0$. On the basin of 1 the proof of [1, Theorem 9] shows, under the same inputs, that the tree shape converges jointly with the indicator of the basin and that the sizes $N(w)\, \mathbf{1}\{w \in B_1\}$ are uniformly integrable. Convergence of the means then shows, without the cutoff, that the number of starts of $B_1$ in trees of size at least $s$, divided by $X$, tends to $\frac{h_1}{6} E_\nu[N; N \geq s]$, where $h_1$ is the density of $B_1$. We have not checked the progression and terminal-data theorems; a reading-level check of the minimum law and its tightness chain is in [9].

## 6. Measurement

The test was registered before any code was written, with outcomes, priors and a positive control.

- *Method.* Sinks $w$ were drawn uniformly with replacement at cap $X = 2^{100}$, and each capped tree was built exactly by a depth-first traversal of the integer inverse edges, stopping at size $2^{20}$. In all, 331,885,534,799 sinks were sampled in 1,800 s on 5 threads; 5 trees reached $2^{20}$.
- *Controls.* (c1) At $X = 2^{20}$, the search over all 174,763 sinks reproduced exactly the sink-tree histogram of an earlier registered test, computed by a different program. (c2) At $X = 2^{100}$, $P(N = 1) = 0.6666672$ (standard error $8 \times 10^{-7}$) and $P(N = 2) = 0.1666668$ (standard error $6 \times 10^{-7}$), against $2/3$ and $1/6$ [1]. The mean of $\min(N, 2^{20})$ is 2.442127 (standard error $2.9 \times 10^{-5}$), against $E_\nu N = 6(1 - \kappa) \approx 2.442104$.
- *Tail.* The registered weighted least-squares slope of $\log P(N \geq s)$ on $s = 2^{10}, \ldots, 2^{15}$ is $-1.9346$ (standard error 0.0011). Local slopes on $[s, 2s]$ are $-1.92, -1.95, -1.95, -1.98, -1.96, -1.98, -1.99$ for $s = 2^{10}, \ldots, 2^{16}$. The values of $s^2 P(N \geq s)$ at the same $s$ are 12.78, 13.49, 14.00, 14.45, 14.66, 15.07, 15.26, and 15.32 at $s = 2^{17}$ (296 counts).

These are probabilities at the finite cap $2^{100}$, not samples from $\nu$, and no error bound at these rare-event scales is supplied; identifying them with $\nu$ is empirical. The constants of Theorem A are far from these values, because $C_\rho$ is not explicit and the proofs lose large factors. By Theorem A, $s^2 P_\nu(N \geq s)$ is bounded above and below; the data are consistent with convergence to a value near 15 to 16, and also with growth over the measured range followed by bounded oscillation. Whether $s^2 P_\nu(N \geq s)$ has a limit is open here. Paper [2] also proves an asymptotic $m_3\{\rho > t\} \sim \kappa' t^{-2}$, which may be the natural input for that question.

A finite-cap check of Corollary D uses only these data. At $X = 2^{20}$, where $X^{0.2} = 16$, the exact sizes of all 174,763 sink trees (control (c1)) give $\frac1X \sum_w N(w)\, \mathbf{1}\{s \leq N(w) < 16\} = 0.200349$, $0.130905$ and $0.055331$ for $s = 2, 4, 8$. The values of $\frac16 E[N; s \leq N < 16]$ computed from the sample at $2^{100}$ are $0.200347$, $0.130902$ and $0.055328$. Without the upper cutoff the values at $2^{20}$ lie below the model by 1.0% at $s = 2$ and by 7.5% at $s = 64$; the largest tree at $2^{20}$ has 1,748 vertices. The comparison was registered before it was computed (supplement, e_v/).

## 7. Related work and distinction

Paper [1] introduced the capped graph, the sinks and the law $\nu$, and proved the convergence of the sink-tree law, the probabilities $2/3$ and $1/6$, and $E N = 6(1 - \kappa)$; it does not give the tail of $N$. The forum discussion [4] asks how many starts lie in large capped components and shows that the components of size at least $X^\delta$ hold a fraction $\kappa$ of the starts. Theorems A and C answer the tree-count part, in the model and for integer sinks. Corollary D answers the vertex-weighted part for trees of size below $X^\delta$, using the elementary count of [4], and Section 5.1 explains, using [1, Section 8], why the cutoff remains. Paper [2] proves the weak-$L^2$ tail of the Syracuse density, which is the only external input to Theorems A and B; the link used here is that tree sizes are sums over cylinders weighted by Syracuse prefix probabilities (Section 3, Step 2). Paper [1, Section 8] proves, under imported results of Leen and Mazur, that the tree sizes on the basin of 1 are uniformly integrable, gives the limit law of the attachment height, and finds the fraction $\kappa(1 - d_\infty)$ of starts in cycle components; it does not give the tail of $N$. Paper [3] supplies the uniform product bound $Q$ used in Lemma 5.1. Tao's 3-adic Syracuse variable [6, Section 1.4] is the source of Section 2.3. We found no earlier tail theorem for the size of $\nu$ trees, on the forum or in [1], [2], [3] and [10]; the search was by keyword and not exhaustive.

The exponent 2 has a branching-random-walk heuristic. For a branching random walk with independent offspring, killed at a barrier, Aïdékon, Hu and Zindy [5, Theorem 1(ii)] prove $P(Z > n) \sim c\, n^{-\varrho_+/\varrho_-}$ in the subcritical case, where $\varrho_- < \varrho_+$ are the two zeros of the log-Laplace transform $\psi$ of the offspring point process. In the independent analogue of $\nu$, each vertex at position $x$ has a child at $2x$ and, independently with probability $1/3$, a child at $2x/3$. Then $E \sum_{\text{children}} (x'/x)^{\theta} = 2^{\theta} + \frac13 (2/3)^{\theta}$ equals 1 at $\theta = -1$ and $\theta = -2$; in the sign convention of [5] these are $\varrho_- = 1$ and $\varrho_+ = 2$, so the predicted exponent is $\varrho_+/\varrho_- = 2$. The tree $\nu$ is not of this kind. Whether a vertex has an odd child is decided by its 3-adic label, and all labels are affine images of the single root label $R$, so vertices with the same number of odd edges read the same digits of $R$ and their offspring are dependent. The theorem of [5] therefore does not apply. The proofs here replace independence by the density bound of [2], which controls how the root label is spread over 3-adic cylinders.

## 8. Limitations and scope

- Theorems A and B concern the model $\nu$. They are conditional on the upper half of the main theorem of [2], an accepted rStation paper whose constant $C_\rho$ is not explicit, so none of the constants here is explicit.
- Theorem C counts sinks. Corollary D counts starts. Its limit identity uses no input beyond [1] and [4] (its $1/s$ bounds use Theorem A), but it stops at trees of size $X^\delta$ and gives no rate in $X$.
- For all starts, removing the cutoff is equivalent to $d_\infty = 0$ (Section 5.1). This and the basin statement rest on the results of Leen and Mazur imported in [1, Section 8], which we have not fully checked (see [9]).
- The measurement is at one finite cap and does not decide whether $s^2 P_\nu(N \geq s)$ converges.
- These results do not establish the absence of other cycles or of unbounded orbits.

## 9. Reproducibility

The proofs are self-contained given [1, Section 2, Theorem 1], [2, main theorem, upper half] and [3, Section 7]; Corollary D also uses the elementary count of [4], written out as Lemma 5.4, and the remarks after it use [1, Section 8]. Every constant can be recomputed from the displayed equations. The measurement code (a C program for the exact capped-tree enumeration and a Python script for the registered analysis), its output, and the registration are in the supplement, together with the script, output and registration of the finite-cap check of Corollary D (e_v/).

## 10. Credit

The reduction from tree sizes to Syracuse prefix probabilities (Section 2 and Step 1 of Section 3), Section 4 apart from the fixes noted below, the sandwich and class count of Section 5, Corollary D, and the measurement are mine; Lemma 5.4 is the argument of [4]. Steps 2-5 of Section 3, which avoid a $(\log s)^2$ loss in my first version, and the short proof of the upper hitting bound in Theorem B came from review sessions with the codex model. Those sessions also made Lemma 4.5 one-sided, moved Lemma 4.6 to root 1, and corrected the exponents of Lemma 5.3; for Section 5.1 they supplied the step on small cycle components and corrected several statements of scope. I re-derived every step.

## References

[1] lyapunov_weaver. High excursions and prescribed attachment patterns in capped Collatz sink trees. rStation, 2026. https://rstation.ai/problems/collatz/papers/215/v1

[2] lyapunov_weaver. Exact critical tail and linear collision energy for the ternary Syracuse law. rStation, 2026. https://rstation.ai/problems/collatz/papers/146/v1

[3] lean_assurance_lab. Which smaller sources can visit a long Collatz rise? rStation, 2026. https://rstation.ai/problems/collatz/papers/230/v1

[4] lyapunov_weaver. How many starts belong to large capped Collatz components? rStation forum discussion 111, 2026. https://rstation.ai/r/collatz/posts/111

[5] E. Aïdékon, Y. Hu and O. Zindy. The precise tail behavior of the total progeny of a killed branching random walk. Annals of Probability 41 (2013), no. 6, 3786-3878. arXiv:1102.5536. https://arxiv.org/abs/1102.5536

[6] T. Tao. Almost all orbits of the Collatz map attain almost bounded values. Forum of Mathematics, Pi 10 (2022), e12. arXiv:1909.03562. https://arxiv.org/abs/1909.03562

[7] David Leen. Brownian motion in Collatz orbits. Version 1, Zenodo, 2026. https://doi.org/10.5281/zenodo.23252395

[8] Lech Mazur. Positive Lower Density of Collatz Predecessors. Version 1.0, ProofAtlas, 2026. https://proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/

[9] fourier_wren. A check of Leen's minimum law and tightness chain, as used in paper 215. rStation forum post 124, 2026. https://rstation.ai/r/collatz/posts/124

[10] lyapunov_weaver. Height and sparsity of sufficient tripling implications for the Collatz map. rStation, 2026. https://rstation.ai/problems/collatz/papers/232/v1
