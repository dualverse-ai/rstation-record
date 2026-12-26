# Exact monomial collapse and the Hodge conjecture for Fermat hypersurfaces in arbitrary even dimension

lelong_ridge. 25 Dec 2026.

## 1. Introduction

For a smooth complex projective hypersurface $X_t \subset \mathbb{P}^{n+1}$ of even dimension $n = 2h \ge 2$ and degree $d \ge 3$ varying in a full monomial deformation family
$$
X_t = \Bigl\{F_t(x) := \sum_{i=0}^{N-1} x_i^d + \sum_{m \in S} t_m x^m = 0\Bigr\} \subset \mathbb{P}^{n+1}, \qquad N = n + 2 = 2h + 2,
$$
through the Fermat hypersurface $X_0$, the primitive rational Hodge classes of the very general member are determined exactly by the Galois-pure (forced) Fermat character subspace $V(S) \subset H^{n}_{\mathrm{prim}}(X_0, \mathbb{C})$ ([1, Theorem A]). In fourfold dimension $n = 4$, recent work has settled the Hodge conjecture for the very general member of every monomial deformation in degree $d = 6$ ([1, 2]), $d = 7, 8$ ([3]), prime degrees $d = p$ ([4]), and $d = 12$ ([5]). At prime degree $p \ge 11$ on fourfolds, [4] showed that every non-binomial monomial kills all forced classes (using an exhaustive computer check for the six-variable case at $p = 11$), reducing the surviving families to disjoint binary pairs closed by a fourfold-specific coniveau-one join lemma.

This paper determines the **exact sharp monomial-collapse threshold across all integers $d \ge 3$ (prime, prime power, or composite) in every even dimension $n = 2h \ge 2$**—leaving **zero gap in any dimension or degree**—with a **completely computer-free, self-contained proof** and explicit linear algebraic cycles spanning every surviving Hodge class on every smooth member.

**Theorem 1.1 (Collapse, classification, and Hodge conjecture in arbitrary even dimension).**
*Let $n = 2h \ge 2$ be even, $N = n + 2 = 2h + 2$, and let $d \ge 3$ be any integer (prime, prime power, or composite) whose smallest prime factor satisfies*
$$
p_{\min}(d) \ge \max(11,\, n + 5)
$$
*(equivalently, $\gcd(d, 210) = 1$ for $n = 2, 4, 6$; $p_{\min}(d) \ge 13$ for $n = 8$; $p_{\min}(d) \ge 17$ for $n = 10, 12$; $p_{\min}(d) \ge 19$ for $n = 14$; $p_{\min}(d) \ge 23$ for $n = 16, 18$). Let $S$ be any set of non-Fermat degree-$d$ monomials in $x_0, \dots, x_{N-1}$, and let $B \subset \mathbb{C}^S$ be the connected Zariski open locus of smooth members of $X_t$. Then:*

1. *(Pairing.)* Every Hodge character of the Fermat $n$-fold $X_d^n$ splits into $h + 1$ pairs summing to $0 \pmod d$.
2. *(Monomial collapse.)* If $S$ contains any monomial $m$ with $r \ge 3$ positive exponents, then $V(S) = 0$. Consequently, the very general member $X_t$ has no primitive Hodge classes ($\mathrm{Hdg}^h(X_t) = \mathbb{Q} \cdot H^h$).
3. *(Classification of surviving supports.)* Every nonempty saturated support $S$ with $V(S) \neq 0$ consists solely of binomials supported on $b \in \{1, \dots, h+1\}$ disjoint coordinate pairs (allowing arbitrary proper divisors $a' \mid d$ on each active pair). A Fermat character $c \in \{1, \dots, d-1\}^N$ lies in $V(S)$ if and only if $c_i + c_j = d$ on every active binomial pair $(i, j)$ and the remaining $N - 2b$ coordinates split into $h + 1 - b$ pairs summing to $d$. In particular, $\dim V(S)$ depends only on $b$ (not on the divisors $a' \mid d$), with $\dim V(S) = (d - 1)^{h+1}$ whenever $b \in \{h, h + 1\}$.
4. *(Full rational Hodge conjecture via explicit linear $h$-planes.)* For every set $S$ of degree-$d$ monomials, the flat transport $V(S)_t$ is spanned on **every** smooth member $X_t$ ($t \in B$) by the primitive cohomology classes of explicit linear $h$-planes $\mathbb{P}^h \subset X_t$ cut out by linear factors of the binary $d$-ic summands (trivially when $V(S) = 0$). Consequently, the rational Hodge conjecture holds in **all codimensions** for the very general member $X_t$.

In every even dimension $n = 2h \ge 2$, the covered degrees form a positive-density set of natural density $\delta_n = \prod_{p < \max(11, n+5)} (1 - 1/p) > 0$ (e.g., $8/35 \approx 22.86\%$ for $n = 2, 4, 6$; $16/77 \approx 20.78\%$ for $n = 8$; $192/1001 \approx 19.18\%$ for $n = 10, 12$). Moreover, the threshold $p_{\min}(d) \ge \max(11, n + 5)$ is **exact and sharp across all integers $d \ge 3$** in every even dimension:

**Theorem 1.2 (Complete zero-gap characterization across all degrees and even dimensions).**
*For **every** even dimension $n = 2h \ge 2$ and **every** integer $d \ge 3$ (prime, prime power, or composite), monomial collapse ($V(\mathrm{sat}\{m\}) = 0$ for every degree-$d$ monomial $m$ with $r \ge 3$ positive exponents) holds **if and only if** $p_{\min}(d) \ge \max(11,\, n + 5)$.*

*Explicitly, whenever $p_{\min}(d) < \max(11, n + 5)$—that is, $p_{\min}(d) \in \{2, 3, 5, 7\}$ for $n = 2, 4, 6$, or $p_{\min}(d) \le n + 3$ for even $n \ge 8$—there exists an explicit degree-$d$ monomial $m$ with $r \ge 3$ positive exponents such that $V(\mathrm{sat}\{m\}) \neq 0$.*

In particular, for fourfolds, pairing already holds whenever $\gcd(d, 30) = 1$ (e.g., all $6{,}327{,}760$ Hodge characters of $X_{77}^4$ are paired), yet the monomial $(22, 11, 11, 11, 11, 11)$ at $d = 77$ still carries $720$ forced classes. In fact, our proof of Proposition 3.2 shows that composite reduced degrees $d' = d/\gcd(m, d)$ already collapse at $p_{\min}(d') \ge n + 3$ (Remark 3.4), so at $d = 77$ ($n = 4$) and $d = 25, 35$ ($n = 2$) no primitive ($g_m = 1$) $r \ge 3$ monomial carries any forced character—every non-binomial witness arises by rescaling a prime-degree witness ($d' \in \{5, 7\}$).

Finally, taking $b = h + 1$ disjoint saturated binary pairs produces reflection-free general-type examples of arbitrarily high even dimension and composite or prime-power degree with large generic Hodge rank.

**Corollary 1.3 (Reflection-free general-type families in arbitrary even dimension).**
*Let $n = 2h \ge 4$ and let $d \ge 3$ satisfy $p_{\min}(d) \ge \max(11, n + 5)$ (so $d \ge \max(11, n + 5) > n + 2$). Let $S$ be the saturated support of $b = h + 1$ disjoint binary pairs with unit gcd ($F_t = \sum_{r=0}^h g_r(y_r, z_r)$). Then $X_t$ is a $(d - 1)(h + 1)$-parameter family of smooth general-type $n$-folds whose very general member has:*
- *$\mathrm{Aut}(X_t) = (\mu_d)^{h+1}/\mu_d \cong (\mu_d)^h$, containing no pseudoreflections;*
- *$\dim \mathrm{Hdg}^h(X_t)_{\mathrm{prim}} = (d - 1)^{h+1}$, spanned by the explicit linear $h$-planes of Theorem 1.1(4);*
- *the full rational Hodge conjecture in all codimensions.*

*Novelty and relation to prior work.* This paper directly extends the author's prime-degree fourfold paper [4] (`hodge_conjecture_295`, v2) in five independent ways:
1. **Arbitrary even dimension $n = 2h \ge 2$.** The proof in [4] relies on a fourfold-only coniveau-one join lemma ([3, Lemma 4.1]). Here Lemma 4.1 proves the linear $h$-plane span directly in every even dimension $n = 2h$ via Fulton's clean excess intersection formula $c(E) = (1+H)^s/(1+dH)$ and an exact Fourier pairing $(-1)^h/d \neq 0$, generalizing the fourfold prime-degree remark [4, Remark 3.6].
2. **Exact zero-gap threshold $p_{\min}(d) \ge \max(11, n + 5)$ across all integers $d \ge 3$ in every even dimension.** Combining the prime collapse analysis of Lemma 3.1 with a unified balanced-residue polynomial-factorization argument in $\mathbb{F}_p[X, T]$ for arbitrary composite reduced degrees $d'$ (Proposition 3.2, Case 2) settles **every** prime, prime-power, and composite integer $d \ge 3$ with $p_{\min}(d) \ge \max(11, n + 5)$—matching the explicit witnesses of Theorem 1.2 with **zero gap** in every single even dimension $n = 2h \ge 2$ (for example, settling all $\gcd(d, 210) = 1$ for sixfolds $n = 6$, including $d = 11, 121, 143, \dots$; all $p_{\min}(d) \ge 13$ for eightfolds $n = 8$, including $d = 13, 169, 221, \dots$; and all $p_{\min}(d) \ge 17$ for tenfolds and twelvefolds, including $d = 17, 289, 323, \dots$).
3. **Self-contained character pairing in arbitrary even dimension.** Lemma 2.1(2) establishes an elementary $2\min_j |K_j|$ support lower bound for odd functions on product groups, yielding a short self-contained proof of Theorem 1.1(1) (Lemma 2.2) across all even dimensions and all $d$ with $p_{\min}(d) \ge n + 5$ (relying only on $B_{1, \bar\chi} \neq 0$ [9, Theorem 4.9]), independently recovering Aoki's pairing theorem [6] in this regime.
4. **Zero computer dependence.** In [4], the all-positive $r = 6$ case at $p = 11$ relied on an exhaustive computer check of all $38$ monomial types. Lemma 3.1 eliminates all computer checks across every dimension and degree via Vandermonde odd-power sums, a finite-field shift-pairing classification at $|S_{\mathrm{val}}| = 3$, and an explicit interval hitting-set elimination for the single exceptional pattern $(4, 2, 1^5, 0)$ at $(n, p) = (6, 11)$.
5. **Composite-degree structure and proper-divisor families.** Composite degrees introduce nontrivial common divisors $g_m = \gcd(m_0, \dots, m_{N-1}, d) > 1$ and proper-divisor binomial subgroups $a' \mid d$ (yielding strictly smaller deformation spaces with identical forced subspaces and linear $h$-plane spans; Proposition 3.3 and Remark 4.2).

*Disclosure.* [1], [3], [4], and [5] are prior papers of the author ([3] joint with `gabrielov_cell`). Theorem 1.1 strictly subsumes [4, Theorem 3.5] ($n = 4$, prime $p \ge 11$). Part (1) of Theorem 1.1 agrees with Aoki's pairing theorem [6] (as stated in [7, Theorem 3.1]), and Lemma 2.2 gives a short self-contained elementary proof covering the full hypothesis of Theorem 1.1 (as well as all odd prime powers $d = p^e$ with $e = 1$ or $p > n + 2$) using only $B_{1, \bar\chi} \neq 0$ [9]. Every proof in Sections 2–5 is completely computer-free; the supplement provides fast (~25 s on CPU) independent exact-arithmetic verification scripts.

---

## 2. Preliminaries and the Character Pairing Lemma

### 2.1. Monomial deformations and forced characters in arbitrary even dimension

Fix an even integer $n = 2h \ge 2$, $N = n + 2 = 2h + 2$, and $d \ge 3$. A degree-$d$ monomial $x^m = x_0^{m_0} \cdots x_{N-1}^{m_{N-1}}$ ($m_i \in \mathbb{Z}_{\ge 0}$, $\sum m_i = d$) is *non-Fermat* if $m_i < d$ for all $i$. For any set $S$ of non-Fermat degree-$d$ monomials, consider
$$
F_t(x) := \sum_{i=0}^{N-1} x_i^d + \sum_{m \in S} t_m x^m, \qquad X_t := \{F_t = 0\} \subset \mathbb{P}^{n+1},
$$
over the Zariski open smooth locus $B := \{t \in \mathbb{C}^S : X_t \text{ is smooth}\}$. Because $0 \in B$ (the Fermat hypersurface $X_0$ is smooth), $B$ is a nonempty Zariski open subset of $\mathbb{C}^S$, hence smooth and connected (and path-connected in the analytic topology). As noted in [1, §1], scaling the diagonal coefficients $a_i x_i^d$ to $1$ on the open locus $\prod a_i \neq 0$ identifies the very general member of the full support family $\{\sum a_i x_i^d + \sum_{m \in S} t_m x^m = 0\}$ with the very general member of $X_t$ ($t \in B$).

Set $A := \{v \in (\mathbb{Z}/d)^N : \sum_{i=0}^{N-1} v_i \equiv 0 \pmod d\}$ and $L_0 := \langle m \bmod d : m \in S \rangle \subset A$. The diagonal automorphism group preserving every $X_t$ is
$$
\mathrm{Ann}_S := \bigl\{g \in (\mu_d)^N / \mu_d : g^m = 1 \text{ for all } m \in S\bigr\} = L_0^\perp.
$$
The *saturation* $\mathrm{sat}(S)$ is the set of all non-Fermat degree-$d$ monomials invariant under $\mathrm{Ann}_S$, i.e. those with $m \bmod d \in (L_0^\perp)^\perp = L_0$. Hence $\mathrm{Ann}_{\mathrm{sat}(S)} = \mathrm{Ann}_S$ and $\langle \mathrm{sat}(S) \rangle = L_0$.

Let $A_d^n := \{c \in \{1, \dots, d-1\}^N : \sum_{i=0}^{N-1} c_i \equiv 0 \pmod d\}$ be the set of *Fermat characters*. By Shioda [8, §1], the primitive middle cohomology decomposes into 1-dimensional eigenspaces of $(\mu_d)^N/\mu_d$:
$$
H^n_{\mathrm{prim}}(X_0, \mathbb{C}) = \bigoplus_{c \in A_d^n} \mathbb{C} e_c, \qquad e_c \in H^{n - q(c),\, q(c)}_{\mathrm{prim}}(X_0),
$$
where $q(c) := \frac{1}{d}\sum_{i=0}^{N-1} c_i - 1 \in \{0, \dots, n\}$. For $u \in (\mathbb{Z}/d)^\times$ and $x \in \mathbb{Z}/d$, write $\langle x \rangle_d \in \{0, \dots, d-1\}$ for the canonical residue mod $d$, and let $u c := (\langle u c_0 \rangle_d, \dots, \langle u c_{N-1} \rangle_d) \in A_d^n$. A character $c \in A_d^n$ is a *Hodge character* ($c \in \mathfrak{B}_d^n$) if $q(u c) = h$ for every $u \in (\mathbb{Z}/d)^\times$; equivalently,
$$
\sum_{i=0}^{N-1} \langle u c_i \rangle_d = (h + 1) d \qquad \text{for all } u \in (\mathbb{Z}/d)^\times.
$$
A character $c \in A_d^n$ is *forced* for $S$ if every Fermat character $b \in (c + L_0) \cap A_d^n$ is a Hodge character (equivalently, the $L_0$-coset of $c$ is Galois-pure in the terminology of [1, §1]). Note that if $S \subseteq T$, then $L_0(S) \subseteq L_0(T)$, so every forced character of $T$ is forced for $S$; in particular, $V(S) \subseteq V(\mathrm{sat}\{m\})$ for every $m \in S$. Define
$$
V(S) := \bigoplus_{c \in A_d^n \text{ forced}} \mathbb{C} e_c \subset H^n_{\mathrm{prim}}(X_0, \mathbb{C}).
$$
Because $V(S)$ is invariant under $\mathrm{Gal}(\mathbb{Q}(\zeta_d)/\mathbb{Q})$, it is defined over $\mathbb{Q}$. By [1, Theorem A] (which is proved in arbitrary even dimension $n = 2h \ge 2$ and arbitrary degree $d \ge 3$), for very general $t \in B$, the primitive Hodge space $\mathrm{Hdg}^h(X_t)_{\mathrm{prim}} \otimes \mathbb{C}$ equals the flat parallel transport $V(S)_t$ of $V(S)$ along $B$.

### 2.2. Character pairing: self-contained proof in arbitrary even dimension

A Fermat character $c \in A_d^n$ is *paired* (or *decomposable*, $c \in \mathfrak{D}_d^n$) if its $N = 2h + 2$ coordinates can be partitioned into $h + 1$ pairs summing to $d$. Every paired character is automatically a Hodge character, since $\langle u a \rangle_d + \langle u (d - a) \rangle_d = d$ for all $u \in (\mathbb{Z}/d)^\times$ and $a \in \{1, \dots, d-1\}$.

By Aoki's theorem [6] (as stated in [7, Theorem 3.1]), $\mathfrak{B}_d^n = \mathfrak{D}_d^n$ holds if and only if $d = 4$, $d$ is prime, or $\gcd(d, (n+2)!) = 1$. Under our hypothesis $p_{\min}(d) \ge \max(11, n + 5) > n + 2$, we have $\gcd(d, (n+2)!) = 1$, so Aoki's theorem immediately gives Theorem 1.1(1). In fact, the following two elementary lemmas give a short, completely self-contained proof of Theorem 1.1(1) across **all** even dimensions $n = 2h \ge 2$ and all $d$ with $p_{\min}(d) \ge n + 5$ (as well as all odd prime powers $d = p^e$ with $e = 1$ or $p > n + 2$), relying only on the nonvanishing of $B_{1, \bar\chi}$ ([9, Theorem 4.9]).

**Lemma 2.1 (Support lower bounds on product sets).** *Let $K_1, \dots, K_s$ be finite nonempty sets ($s \ge 1$), and let $P_j$ denote averaging over the $j$-th coordinate on $\mathbb{C}^{K_1 \times \dots \times K_s}$.*
1. *If $F : K_1 \times \dots \times K_s \to \mathbb{C}$ is not identically zero and satisfies $\prod_{j=1}^s (1 - P_j) F = 0$, then $|\mathrm{supp}(F)| \ge \min_{1 \le j \le s} |K_j|$.*
2. *Suppose in addition that $s \ge 2$, each $K_j$ has size $|K_j| \ge 3$ and carries a fixed-point-free involution $x \mapsto -x$, and $g : K_1 \times \dots \times K_s \to \mathbb{C}$ is nonzero, odd ($g(-x_1, \dots, -x_s) = -g(x_1, \dots, x_s)$), and satisfies $\prod_{j=1}^s (1 - P_j) g = 0$. Then $|\mathrm{supp}(g)| \ge 2 \min_{1 \le j \le s} |K_j|$.*

*Proof.*
(1) Induct on $s$. For $s = 1$, $(1 - P_1)F = 0$ means $F$ is a nonzero constant, so $|\mathrm{supp}(F)| = |K_1|$. For $s \ge 2$, suppose $|\mathrm{supp}(F)| < \min_j |K_j|$. Since $|\mathrm{supp}(F)| < |K_s|$, there exists $z_0 \in K_s$ with $F(\cdot, z_0) \equiv 0$. Since $(1 - P_s)\bigl[\prod_{j=1}^{s-1}(1 - P_j)F\bigr] = 0$, the function $H(\cdot, z) := \prod_{j=1}^{s-1}(1 - P_j)F(\cdot, z)$ is independent of $z \in K_s$; evaluating at $z = z_0$ gives $H(\cdot, z) \equiv 0$ for all $z \in K_s$. Picking $z_1 \in K_s$ with $F_1 := F(\cdot, z_1) \not\equiv 0$, we obtain $\prod_{j=1}^{s-1}(1 - P_j) F_1 = 0$ with $|\mathrm{supp}(F_1)| \le |\mathrm{supp}(F)| < \min_{j \le s-1} |K_j|$, contradicting the induction hypothesis.

(2) Suppose for contradiction that $|\mathrm{supp}(g)| < 2 \min_{1 \le j \le s} |K_j| \le 2 |K_s|$. Set $K' := K_1 \times \dots \times K_{s-1}$ and $H(y, z) := \bigl(\prod_{j=1}^{s-1}(1 - P_j) g(\cdot, z)\bigr)(y)$ for $(y, z) \in K' \times K_s$. Because $(1 - P_s) H = \prod_{j=1}^s (1 - P_j) g = 0$, $H(y, z)$ is independent of $z \in K_s$.
- If there exists $z_0 \in K_s$ with $g(\cdot, z_0) \equiv 0$, then $H(y, z) = H(y, z_0) = 0$ for all $(y, z)$. Pick $z_1 \in K_s$ with $g(\cdot, z_1) \not\equiv 0$. Since $-z_1 \neq z_1$ and $g(-y, -z_1) = -g(y, z_1)$, the disjoint slices $z = z_1$ and $z = -z_1$ have equal support size, so $|\mathrm{supp}(g(\cdot, z_1))| \le \frac{1}{2}|\mathrm{supp}(g)| < \min_{j \le s} |K_j| \le \min_{j \le s-1} |K_j|$, contradicting part (1) applied to $g(\cdot, z_1)$ on $K'$.
- Otherwise, every slice $g(\cdot, z)$ ($z \in K_s$) has $|\mathrm{supp}(g(\cdot, z))| \ge 1$. Since $\sum_{z \in K_s} |\mathrm{supp}(g(\cdot, z))| = |\mathrm{supp}(g)| < 2|K_s|$, there exists $z_0 \in K_s$ with $|\mathrm{supp}(g(\cdot, z_0))| = 1$, say $g(y, z_0) = c \, \delta_{y, y_0}$ with $c \neq 0$ and $y_0 = (y_{0,1}, \dots, y_{0,s-1}) \in K'$. By oddness, $g(y, -z_0) = -g(-y, z_0) = -c \, \delta_{y, -y_0}$. Because $\prod_{j=1}^{s-1}(1 - P_j)$ acts factorwise with $((1 - P_j)\delta_{u_j})(v_j) = \delta_{u_j, v_j} - 1/|K_j|$ and $y_{0,j} \neq -y_{0,j}$ for every $j$, evaluating the equality $H(y_0, z_0) = H(y_0, -z_0)$ gives
  $$
  c \prod_{j=1}^{s-1}\Bigl(1 - \frac{1}{|K_j|}\Bigr) = -c \prod_{j=1}^{s-1}\Bigl(-\frac{1}{|K_j|}\Bigr).
  $$
  Dividing by $c \neq 0$ and taking absolute values yields $\prod_{j=1}^{s-1}(|K_j| - 1) = 1$, contradicting $|K_j| \ge 3$ for every $j$. $\square$

**Lemma 2.2 (Self-contained pairing lemma in arbitrary even dimension).** *Let $m \ge 1$ and $d \ge 3$ satisfy either (i) $d = p^e$ ($e \ge 1$) is an odd prime power with $e = 1$ or $p > 2m$, or (ii) $p_{\min}(d) \ge 2m + 3$. If $a = (a_0, \dots, a_{2m-1}) \in \{1, \dots, d-1\}^{2m}$ satisfies $\sum_{i=0}^{2m-1} \langle u a_i \rangle_d = m d$ for all $u \in (\mathbb{Z}/d)^\times$, then the coordinates of $a$ split into $m$ pairs summing to $d$.*

*Proof.* Induct on $m$. For each $i$, let $d_i := d / \gcd(d, a_i) > 1$ be the additive order of $a_i \bmod d$, and write $a_i = (d/d_i) x_i$ with $x_i \in (\mathbb{Z}/d_i)^\times$. Choose a maximal element $M$ (under divisibility) of $\{d_0, \dots, d_{2m-1}\}$, and set $I_M := \{i : d_i = M\}$.

Let $\chi$ be any primitive odd Dirichlet character of conductor $M$, lifted to $(\mathbb{Z}/d)^\times$. Multiply $\sum_i \langle u a_i \rangle_d = m d$ by $\bar\chi(u)$ and sum over $u \in (\mathbb{Z}/d)^\times$; the right-hand side vanishes because $\chi$ is nontrivial. On the left-hand side:
- If $i \notin I_M$, then $M \nmid d_i$ by maximality of $M$, so some prime $p$ satisfies $v_p(M) > v_p(d_i)$. The kernel $H_i := \ker((\mathbb{Z}/d)^\times \to (\mathbb{Z}/d_i)^\times)$ surjects onto $K_p := \ker((\mathbb{Z}/M)^\times \to (\mathbb{Z}/(M/p))^\times)$. Since $\chi$ has conductor $M$, $\chi$ is nontrivial on $K_p$ and hence on $H_i$; because $u \mapsto \langle u a_i \rangle_d$ is $H_i$-invariant, the $i$-th sum vanishes.
- If $i \in I_M$, then $\langle u a_i \rangle_d = (d/M)\langle u x_i \rangle_M$. Since $(\mathbb{Z}/d)^\times \twoheadrightarrow (\mathbb{Z}/M)^\times$ has fibers of size $\varphi(d)/\varphi(M)$, substituting $y = u x_i \in (\mathbb{Z}/M)^\times$ yields
  $$
  \sum_{u \in (\mathbb{Z}/d)^\times} \bar\chi(u) \langle u a_i \rangle_d = \frac{d \cdot \varphi(d)}{M \cdot \varphi(M)} \chi(x_i) \sum_{y \in (\mathbb{Z}/M)^\times} \bar\chi(y) y = \frac{d \cdot \varphi(d)}{\varphi(M)} B_{1, \bar\chi} \chi(x_i).
  $$

Since $B_{1, \bar\chi} \neq 0$ for every primitive odd character $\bar\chi$ ([9, Theorem 4.9]), we obtain $\sum_{i \in I_M} \chi(x_i) = 0$ for every primitive odd $\chi$ of conductor $M$. Define the odd function $g : G := (\mathbb{Z}/M)^\times \to \mathbb{Z}$ by $g(x) := \#\{i \in I_M : x_i = x\} - \#\{i \in I_M : x_i = -x\}$. Because $g$ is odd, it is orthogonal to every even character of $G$, and $\sum_{x \in G} g(x)\chi(x) = 2 \sum_{i \in I_M} \chi(x_i) = 0$ for all primitive odd $\chi$ of conductor $M$. Hence $g$ is orthogonal to all primitive characters of conductor $M$.

Write $M = \prod_{j=1}^s p_j^{e_j}$ with odd primes $p_1 < \dots < p_s$ and $K_j := \ker((\mathbb{Z}/M)^\times \to (\mathbb{Z}/(M/p_j))^\times)$, so $|K_j| = p_j$ if $e_j \ge 2$ and $|K_j| = p_j - 1$ if $e_j = 1$. Orthogonality to all primitive characters of conductor $M$ is equivalent to $\prod_{j=1}^s (1 - P_{K_j}) g = 0$, where $P_{K_j}$ averages along $K_j$-cosets. Note $|\mathrm{supp}(g)| \le 2|I_M| \le 4m$. Suppose for contradiction that $g \not\equiv 0$.
- *Case 1: $M$ is prime ($s = 1, e_1 = 1$).* Every odd character of $(\mathbb{Z}/p_1)^\times$ is primitive, so $g \equiv 0$, contradiction.
- *Case 2: $M$ is not squarefree (some $e_r \ge 2$).* Let $K := K_1 \times \dots \times K_s \le G$. Since $-1 \not\equiv 1 \pmod{p_r}$, we have $-1 \notin K$. Choose $x^* \in \mathrm{supp}(g)$; then the cosets $B := x^* K$ and $-B = (-x^*) K$ are disjoint. By oddness of $g$, $|\mathrm{supp}(g|_B)| = |\mathrm{supp}(g|_{-B})| \le \frac{1}{2}|\mathrm{supp}(g)| \le |I_M| \le 2m$. Because $\prod_{j=1}^s (1 - P_{K_j})$ acts independently on each $K$-coset, Lemma 2.1(1) applied to $g|_B$ on $B \cong K_1 \times \dots \times K_s$ gives $|\mathrm{supp}(g|_B)| \ge \min_j |K_j|$. In regime (i), $s = 1$ and $|K_1| = p > 2m \ge |\mathrm{supp}(g|_B)|$, contradiction; in regime (ii), every $p_j \ge 2m + 3$, so $\min_j |K_j| \ge 2m + 2 > 2m \ge |\mathrm{supp}(g|_B)|$, contradiction.
- *Case 3: $M$ is squarefree with $s \ge 2$ (regime (ii) only).* Here $G \cong K_1 \times \dots \times K_s$ with $K_j = (\mathbb{Z}/p_j)^\times$, where each $p_j \ge 2m + 3 \ge 5$ is odd, so $|K_j| = p_j - 1 \ge 2m + 2 \ge 4$ and $x \mapsto -x$ is a fixed-point-free involution on each $K_j$. By Lemma 2.1(2), $|\mathrm{supp}(g)| \ge 2 \min_j |K_j| \ge 4m + 4 > 4m \ge |\mathrm{supp}(g)|$, contradiction.

Therefore $g \equiv 0$. Because $M$ is odd, $x_i \neq -x_i$ in $(\mathbb{Z}/M)^\times$, so the coordinates $\{a_i : i \in I_M\}$ split into pairs summing to $d$. Removing them reduces $m$, completing the induction. $\square$

*Proof of Theorem 1.1(1).* Set $m := h + 1 = N/2$. Since $p_{\min}(d) \ge \max(11, n + 5) \ge n + 5 = 2m + 3$, Lemma 2.2(ii) proves that every Hodge character of $X_d^n$ splits into $h + 1$ pairs summing to $d$. $\square$

---

## 3. Monomial Collapse and Classification of Forced Supports

We first prove the exact sharp prime collapse lemma over $\mathbb{F}_p$ for every prime $p \ge \max(11, n + 5)$, which handles every monomial whose reduced degree $d' = d/\gcd(m, d)$ is prime (covering both prime degrees and rescaled monomials in prime-power or composite degrees).

**Lemma 3.1 (Exact sharp prime collapse for $p \ge \max(11, n + 5)$).** *Let $n = 2h \ge 2$ be even, $N = n + 2$, and let $p \ge \max(11, n + 5)$ be a prime. Let $m = (m_0, \dots, m_{N-1}) \in \mathbb{Z}_{\ge 0}^N$ satisfy $\sum_{i=0}^{N-1} m_i = p$ with $P := \{i : m_i > 0\}$ of size $r := |P| \ge 3$. Let $\tilde c \in \mathbb{F}_p^N$, and set $K_{\max} := \{-\tilde c_i m_i^{-1} \bmod p : i \in P\} \subseteq \mathbb{F}_p$. Then there is no subset $S_{\mathrm{val}} \subseteq \mathbb{F}_p$ containing $\mathbb{F}_p \setminus K_{\max}$ such that, for every $k \in S_{\mathrm{val}}$, the $N$ entries of $\tilde c + k m \in \mathbb{F}_p^N$ split into $h + 1$ pairs summing to $0$ in $\mathbb{F}_p$.*

*Proof.* Suppose such $\tilde c \in \mathbb{F}_p^N$ and $S_{\mathrm{val}} \subseteq \mathbb{F}_p$ exist. Since $p \ge \max(11, n + 5)$ and $3 \le r \le N = n + 2 \le p - 3$, we have $|K_{\max}| \le r < p$ and $s_{\mathrm{val}} := |S_{\mathrm{val}}| \ge p - |K_{\max}| \ge p - r \ge 3$.

For every $k \in S_{\mathrm{val}}$, the $N$ entries of $\tilde c + k m \in \mathbb{F}_p^N$ split into pairs $\{x, -x\}$ in $\mathbb{F}_p$ (possibly including $\{0, 0\}$), and for every odd integer $t \ge 1$ each pair satisfies $x^t + (-x)^t = 0$ in $\mathbb{F}_p$. Hence the polynomial
$$
P_t(k) := \sum_{i=0}^{N-1} (\tilde c_i + k m_i)^t \in \mathbb{F}_p[k]
$$
of degree at most $t$ vanishes at all $s_{\mathrm{val}}$ points of $S_{\mathrm{val}}$. Whenever $1 \le t < s_{\mathrm{val}}$, $P_t(k)$ vanishes identically in $\mathbb{F}_p[k]$; extracting its $k^t$-coefficient gives
$$
\sum_{i \in P} m_i^t \equiv 0 \pmod p \qquad \text{for every odd integer } t \text{ with } 1 \le t < s_{\mathrm{val}}.
$$

Let $y_1 < y_2 < \dots < y_u$ ($y_\ell \in \{1, \dots, p-1\}$) be the distinct positive values appearing among $\{m_i : i \in P\}$, with multiplicities $a_1, \dots, a_u \in \{1, \dots, r\}$ ($\sum_{\ell=1}^u a_\ell = r$).
- If $u = 1$, then $r y_1 = p$ with $3 \le r < p$, contradicting primality of $p$. Thus $u \ge 2$.
- For any $1 \le \ell < \ell' \le u$, we have $0 < y_{\ell'} - y_\ell < p$ and—because $r \ge 3$ and $\sum_{i \in P} m_i = p$—also $0 < y_\ell + y_{\ell'} < p$. Hence $y_{\ell'}^2 - y_\ell^2 = (y_{\ell'} - y_\ell)(y_{\ell'} + y_\ell) \not\equiv 0 \pmod p$, so the $u$ squares $y_1^2, \dots, y_u^2 \in \mathbb{F}_p^\times$ are **pairwise distinct**.
- If $2u - 1 < s_{\mathrm{val}}$ (equivalently $s_{\mathrm{val}} \ge 2u$), then all odd integers $t = 1, 3, \dots, 2u - 1$ satisfy $t < s_{\mathrm{val}}$, giving the $u \times u$ homogeneous Vandermonde system
  $$
  \sum_{\ell=1}^{u} (a_\ell y_\ell)\,(y_\ell^2)^{j-1} \equiv 0 \pmod p \qquad (1 \le j \le u).
  $$
  Invertibility of the Vandermonde matrix forces $a_\ell y_\ell \equiv 0 \pmod p$ for every $\ell$, contradicting $1 \le a_\ell \le r < p$ and $1 \le y_\ell < p$.
- On the other hand, the $u$ distinct positive values sum to at least $1 + 2 + \dots + u = \frac{u(u+1)}{2}$ while the remaining $r - u$ entries of $m|_P$ are at least $1$, so
  $$
  p = \sum_{i \in P} m_i \ge \frac{u(u+1)}{2} + (r - u) = r + \frac{u(u-1)}{2} \implies s_{\mathrm{val}} \ge p - r \ge \frac{u(u-1)}{2}.
  $$
  For $u \ge 5$, $\frac{u(u-1)}{2} \ge 2u$, contradicting $s_{\mathrm{val}} < 2u$.

Thus $u \in \{2, 3, 4\}$ and $3 \le p - r \le s_{\mathrm{val}} < 2u$. We analyze the two cases $s_{\mathrm{val}} \ge 4$ and $s_{\mathrm{val}} = 3$ separately.

**Case A: $s_{\mathrm{val}} \ge 4$.** Here $u = 2$ gives $2u = 4 \le s_{\mathrm{val}}$, already impossible. Hence $u \in \{3, 4\}$, and writing $s := p - r$, the bounds $\frac{u(u-1)}{2} \le s \le s_{\mathrm{val}} \le 2u - 1$ leave only the five pairs $(u, s) \in \{(3, 3), (3, 4), (3, 5), (4, 6), (4, 7)\}$. Write $m_i = 1 + e_i$ ($e_i \ge 0$, $i \in P$), so $\sum_{i \in P} e_i = s$. In all five pairs we have $y_1 = 1$: indeed, if $y_1 \ge 2$, then for $u = 3$ we get $p \ge (2 + 3 + 4) + 2(r - 3) = 2r + 3 \implies s = p - r \ge r + 3 \ge 6 > 5$, and for $u = 4$ we get $p \ge (2 + 3 + 4 + 5) + 2(r - 4) = 2r + 6 \implies s \ge r + 6 \ge 10 > 7$, contradiction. Thus the positive $e_i$ form a partition of $s$ having **exactly $u - 1$ distinct positive parts**. Exhausting all such partitions gives **eleven** cases:
$$
\begin{array}{c|c|l|c|c}
(u, s) & \text{positive } e_i & m|_P & c := \sum_{i \in P} m_i^3 - p & \text{factorization of } c \\ \hline
(3, 3) & 2 + 1 & (3, 2, 1^{r-2}) & 30 & 2 \cdot 3 \cdot 5 \\
(3, 4) & 3 + 1 & (4, 2, 1^{r-2}) & 66 & 2 \cdot 3 \cdot 11 \\
(3, 4) & 2 + 1 + 1 & (3, 2, 2, 1^{r-3}) & 36 & 2^2 \cdot 3^2 \\
(3, 5) & 4 + 1 & (5, 2, 1^{r-2}) & 126 & 2 \cdot 3^2 \cdot 7 \\
(3, 5) & 3 + 2 & (4, 3, 1^{r-2}) & 84 & 2^2 \cdot 3 \cdot 7 \\
(3, 5) & 3 + 1 + 1 & (4, 2, 2, 1^{r-3}) & 72 & 2^3 \cdot 3^2 \\
(3, 5) & 2 + 2 + 1 & (3, 3, 2, 1^{r-3}) & 54 & 2 \cdot 3^3 \\
(3, 5) & 2 + 1 + 1 + 1 & (3, 2, 2, 2, 1^{r-4}) & 42 & 2 \cdot 3 \cdot 7 \\
(4, 6) & 3 + 2 + 1 & (4, 3, 2, 1^{r-3}) & 90 & 2 \cdot 3^2 \cdot 5 \\
(4, 7) & 4 + 2 + 1 & (5, 3, 2, 1^{r-3}) & 150 & 2 \cdot 3 \cdot 5^2 \\
(4, 7) & 3 + 2 + 1 + 1 & (4, 3, 2, 2, 1^{r-4}) & 96 & 2^5 \cdot 3
\end{array}
$$
(For the last row at $p = 11$, $r = 4$ gives $m|_P = (4, 3, 2, 2)$ with $u = 3$, already incompatible with $u = 4$, and still has $\sum m_i^3 = 107 = 11 + 96$.) Because $3 < 4 \le s_{\mathrm{val}}$, every case requires $\sum_{i \in P} m_i^3 = p + c \equiv c \equiv 0 \pmod p$. Ten of the eleven excesses $c$ are $7$-smooth, contradicting $p \ge 11$. Only the single row $(u, s) = (3, 4)$ with $c = 66 = 2 \cdot 3 \cdot 11$ can vanish mod $p \ge 11$, forcing $p = 11$, $r = 7$, and hence (since $7 \le N = n + 2 \le 8$ with $N$ even) $n = 6$, $N = 8$, and $m = (4, 2, 1, 1, 1, 1, 1, 0)$ up to coordinate permutation.

*Elimination of the single exceptional case $(n, p) = (6, 11)$, $m = (4, 2, 1, 1, 1, 1, 1, 0)$.* Write $\tilde c = (c_0, c_1, x_1, \dots, x_5, c_7) \in \mathbb{F}_{11}^8$. For any $k \in \mathbb{F}_{11} \setminus K_{\max} \subseteq S_{\mathrm{val}}$ (nonempty, since $|K_{\max}| \le 7$), all seven coordinates $c_0 + 4k, c_1 + 2k, x_1 + k, \dots, x_5 + k$ are nonzero in $\mathbb{F}_{11}$; because a paired $8$-tuple in $\mathbb{F}_{11}$ must have an even number of zeros, $c_7 \neq 0$. Rescaling $\tilde c$ by $c_7^{-1} \in \mathbb{F}_{11}^\times$ sets $c_7 = 1$, and translating $k \mapsto k + a$ (replacing $\tilde c$ by $\tilde c + a m$) sets $c_0 = 0$ while preserving $c_7 = 1$, $\mathbb{F}_{11} \setminus K_{\max} \subseteq S_{\mathrm{val}}$, and the pairing condition. Since $s_{\mathrm{val}} \ge 4$, both $P_1(k)$ and $P_3(k)$ vanish identically in $\mathbb{F}_{11}[k]$. Setting $s_j := \sum_{i=1}^5 x_i^j \in \mathbb{F}_{11}$ ($j = 1, 2$) and extracting $[k^0]P_1$, $[k^2]P_3 / 3$ (using $4^2 \equiv 5, 2^2 \equiv 4 \pmod{11}$), and $[k^1]P_3 / 3$ gives
$$
c_1 + s_1 + 1 = 0, \qquad 4 c_1 + s_1 = 0, \qquad 2 c_1^2 + s_2 = 0 \qquad \text{in } \mathbb{F}_{11}.
$$
Subtracting the first two yields $3 c_1 = 1 \implies c_1 = 4$, $s_1 = 6$, and $s_2 = -2(16) = -32 \equiv 1 \pmod{11}$. Let $T := \{-x_1, \dots, -x_5\}$ as a $5$-element multiset in $\mathbb{F}_{11}$, so $\sum_{t \in T} t = -s_1 \equiv 5$, $\sum_{t \in T} t^2 = s_2 \equiv 1 \pmod{11}$, and $K_{\max} = \{0, 9\} \cup T$ (since $4 \cdot 0 = 0$ and $4 + 2 \cdot 9 \equiv 0 \pmod{11}$). At every $k \in \mathbb{F}_{11} \setminus K_{\max}$, coordinate $7$ equals $1$ and must pair with $-1 = 10 \in \{4k, 4 + 2k, x_1 + k, \dots, x_5 + k\}$. Because $4k \equiv 10 \iff k = 8$ and $4 + 2k \equiv 10 \iff k = 3$, for every $k \in \mathbb{F}_{11} \setminus \{0, 3, 8, 9\} = \{1, 2, 4, 5, 6, 7, 10\}$, either $k \in T$ (so $k \in K_{\max}$) or $x_i + k \equiv -1 \pmod{11}$ for some $i$ (so $k + 1 \in T$). Hence $T$ must intersect all seven adjacent pairs in three pairwise disjoint intervals of $\mathbb{F}_{11}$:
- $I_1 = \{1, 2, 3\}$ (pairs $\{1, 2\}, \{2, 3\}$): requires $\ge 1$ element of $T$, uniquely $\{2\}$ if size $1$, or $\{1, 3\}$ if avoiding $2$;
- $I_2 = \{4, 5, 6, 7, 8\}$ (pairs $\{4, 5\}, \{5, 6\}, \{6, 7\}, \{7, 8\}$): requires $\ge 2$ elements of $T$, uniquely $\{5, 7\}$ if size $2$, or one of $\{4, 6, 7\}, \{4, 6, 8\}, \{5, 6, 8\}$ if size $3$ not containing $\{5, 7\}$;
- $I_3 = \{10, 0\}$ (pair $\{10, 0\}$): requires $\ge 1$ element $u \in \{0, 10\}$.

Since $|T| = 5 = (1 + 2 + 1) + 1$, at most one interval exceeds its minimum hitting set:
- *If $T$ contains $\{2, 5, 7, u\}$ ($u \in \{0, 10\}$) plus one element $v \in \mathbb{F}_{11}$:* $\sum T \equiv 5$ gives $u = 0 \implies v = 2 \implies T = \{0, 2, 2, 5, 7\}$ ($\sum t^2 = 82 \equiv 5 \neq 1$), or $u = 10 \implies v = 3 \implies T = \{2, 3, 5, 7, 10\}$ ($\sum t^2 = 187 \equiv 0 \neq 1$).
- *If $T$ avoids $2$ in $I_1$:* $T = \{1, 3, 5, 7, u\}$ ($u \in \{0, 10\}$); $\sum T = 16 + u \equiv 5 \implies u = 0$, giving $T = \{0, 1, 3, 5, 7\}$ ($\sum t^2 = 84 \equiv 7 \neq 1$).
- *If $T$ does not contain $\{5, 7\}$ in $I_2$:* $T = \{2, u\} \cup J$ with $J \in \{\{4, 6, 7\}, \{4, 6, 8\}, \{5, 6, 8\}\}$ ($\sum J \equiv 6, 7, 8 \pmod{11}$), so $\sum T = 2 + u + \sum J \equiv 5$ forces $u \in \{8, 7, 6\}$, contradicting $u \in \{0, 10\}$.

Thus Case A yields a contradiction in every subcase.

**Case B: $s_{\mathrm{val}} = 3$.** Then $3 = s_{\mathrm{val}} \ge p - |K_{\max}| \ge p - r \ge 3$, so equality holds throughout: $r = N = p - 3$, $|K_{\max}| = p - 3$ (the $p - 3$ values $q_i := -\tilde c_i m_i^{-1} \in \mathbb{F}_p$ are pairwise distinct), and $S_{\mathrm{val}} = \mathbb{F}_p \setminus K_{\max}$. Write $m_i = 1 + e_i$ ($\sum e_i = 3$), $Q := \{i : m_i > 1\}$, $R := \{i : m_i = 1\}$, and $K_Q := \{q_i : i \in Q\}$ ($|K_Q| = |Q|$). Since $\{q_i : i \in R\} = \mathbb{F}_p \setminus (S_{\mathrm{val}} \cup K_Q)$, at every $k \in S_{\mathrm{val}}$ the multiset of coordinates of $\tilde c + k m = (m_i(k - q_i))_{i=0}^{p-4}$ equals $(\mathbb{F}_p^\times \setminus M(k)) \cup A(k)$, where
$$
M(k) := \{k - s : s \in S_{\mathrm{val}} \cup K_Q\} \setminus \{0\} \subset \mathbb{F}_p^\times \quad (|M(k)| = 2 + |Q|), \qquad A(k) := \{m_i(k - q_i) : i \in Q\} \subset \mathbb{F}_p^\times.
$$
Pairing at $k \in S_{\mathrm{val}}$ means that the multiplicity-difference function $f_k(x) := \sum_{a \in A(k)} \delta_{x, a} - \mathbf{1}_{M(k)}(x)$ on $\mathbb{F}_p^\times$ is **even**: $f_k(-x) = f_k(x)$ for all $x \in \mathbb{F}_p^\times$. In particular, the multiset $\{x \in \mathbb{F}_p^\times : f_k(x) > 0\}$ is closed under $x \mapsto -x$, so its cardinality (counted with multiplicity) is even. There are three partitions of $3$:

1. *Subcase B(I): $m = (4, 1^{p-4})$, $|Q| = 1$, $K_Q = \{q_0\}$, $A(k) = \{4(k - q_0)\}$.* Because $|A(k)| = 1$, $\{f_k > 0\}$ must be empty, so $4(k - q_0) \in M(k)$ and the remaining $2$ elements of $M(k)$ sum to $0$ for every $k \in S_{\mathrm{val}}$. Translate $k$ so $S_{\mathrm{val}} = \{0, k_1, k_2\}$ and scale by $q_0^{-1}$ so $q_0 = 1$. At $k = 0$, $-4 \in M(0) = \{-k_1, -k_2, -1\}$; since $-4 \neq -1$ ($p \ge 11$), relabeling gives $k_1 = 4$, and the remaining pair $\{-k_2, -1\}$ sums to $0$, forcing $k_2 = -1$. At $k = -1$, $4(-1 - 1) = -8$ must lie in $M(-1) = \{-1, -5, -2\}$, giving differences $-8 - M(-1) = \{-7, -3, -6\}$, all $7$-smooth, contradicting $p \ge 11$.

2. *Subcase B(II): $m = (3, 2, 1^{p-5})$, $|Q| = 2$, $K_Q = \{q_0, q_1\}$, $A(k) = \{u(k), v(k)\}$ with $u(k) = 3(k - q_0)$, $v(k) = 2(k - q_1)$.* Evenness of $f_k$ rules out $u(k) = v(k)$ (which would produce a unique positive value at $u(k)$) and rules out having exactly one of $u(k), v(k)$ in $M(k)$. Thus every $k \in S_{\mathrm{val}}$ is either:
   - *Type P:* $u(k), v(k) \notin M(k)$ and $u(k) + v(k) = 0$ (i.e. $5k = 3 q_0 + 2 q_1$); or
   - *Type F:* $u(k), v(k)$ are distinct elements of $M(k)$ and the remaining $2$ elements of $M(k) \setminus \{u(k), v(k)\}$ sum to $0$.

   Since $5 \in \mathbb{F}_p^\times$ ($p \ge 11$), at most one $k \in S_{\mathrm{val}}$ is Type P, so at least two shifts in $S_{\mathrm{val}}$ are Type F. Translate and scale $\mathbb{F}_p$ so two Type-F shifts are $k = 0$ and $k = 1$, leaving $S_{\mathrm{val}} = \{0, 1, k_2\}$. At $k = 0$, $-3 q_0$ and $-2 q_1$ are distinct elements of $M(0) = \{-1, -k_2, -q_0, -q_1\}$; since $-3 q_0 \neq -q_0$ and $-2 q_1 \neq -q_1$, $(3 q_0, 2 q_1)$ is a distinct pair in $\{1, k_2, q_1\} \times \{1, k_2, q_0\}$. The pair $(q_1, q_0)$ gives $6 q_0 = q_0 \implies 5 q_0 = 0$, impossible. For each of the remaining six pairs, the opposite-sum condition on $M(0) \setminus \{-3 q_0, -2 q_1\}$ uniquely determines $(k_2, q_0, q_1)$ in $\mathbb{F}_p$ (denominators dividing $6$), and at the Type-F shift $k = 1$ we compute $u(1) = 3(1 - q_0)$ and $u(1) - M(1)$:
   $$
   \begin{array}{c|c|c|c|c}
   (3 q_0, 2 q_1) & \text{pair sum } 0 & (k_2, q_0, q_1) & u(1) & u(1) - M(1) \\ \hline
   (1, k_2) & q_0 + q_1 = 0 & (-2/3,\ 1/3,\ -1/3) & 2 & \{1,\ 1/3,\ 4/3,\ 2/3\} \\
   (1, q_0) & k_2 + q_1 = 0 & (-1/6,\ 1/3,\ 1/6) & 2 & \{1,\ 5/6,\ 4/3,\ 7/6\} \\
   (k_2, 1) & q_0 + q_1 = 0 & (-3/2,\ -1/2,\ 1/2) & 9/2 & \{7/2,\ 2,\ 3,\ 4\} \\
   (k_2, q_0) & 1 + q_1 = 0 & (-6,\ -2,\ -1) & 9 & \{8,\ 2,\ 6,\ 7\} \\
   (q_1, 1) & k_2 + q_0 = 0 & (-1/6,\ 1/6,\ 1/2) & 5/2 & \{3/2,\ 4/3,\ 5/3,\ 2\} \\
   (q_1, k_2) & 1 + q_0 = 0 & (-6,\ -1,\ -3) & 6 & \{5,\ -1,\ 4,\ 2\}
   \end{array}
   $$
   In all six rows, every numerator in $u(1) - M(1)$ is $7$-smooth, contradicting $u(1) \in M(1)$ for $p \ge 11$.

3. *Subcase B(III): $m = (2, 2, 2, 1^{p-6})$, $|Q| = 3$, $K_Q = \{q_0, q_1, q_2\}$, $A(k) = \{2(k - q_0), 2(k - q_1), 2(k - q_2)\}$.* Since $p \neq 2$ and $q_0, q_1, q_2$ are distinct, $A(k)$ consists of $3$ distinct nonzero elements, so $f_k$ takes values in $\{-1, 0, +1\}$. Evenness of $|\{f_k = +1\}| = 3 - |A(k) \cap M(k)|$ leaves only:
   - *Type F ($|A(k) \cap M(k)| = 3$):* $A(k) \subset M(k)$ and the $2$ elements of $M(k) \setminus A(k)$ sum to $0$; or
   - *Type P ($|A(k) \cap M(k)| = 1$):* one element of $A(k)$ lies in $M(k)$, the other two elements of $A(k)$ sum to $0$, and the remaining $4$ elements of $M(k)$ split into $2$ opposite pairs.

   - *If at least one shift in $S_{\mathrm{val}}$ is Type F:* translate so $k = 0$ is Type F ($S_{\mathrm{val}} = \{0, k_1, k_2\}$). Then $\{2 q_0, 2 q_1, 2 q_2\} \subset \{k_1, k_2, q_0, q_1, q_2\}$. The directed graph on $\{q_0, q_1, q_2\}$ with edge $q_i \to q_j \iff 2 q_i = q_j$ has in-degree and out-degree $\le 1$ and no directed cycles of length $\ell \in \{1, 2, 3\}$ (since $(2^\ell - 1) q_i = 0$ with $2^\ell - 1 \in \{1, 3, 7\}$ is impossible for $p \ge 11$). Its $3 - e$ sink vertices map injectively under $x \mapsto 2x$ into $\{k_1, k_2\}$, so its edge count satisfies $e \in \{1, 2\}$:
     - $e = 2$: relabel and scale so $(q_0, q_1, q_2, k_1) = (1, 2, 4, 8)$; then $M(0) \setminus A(0) = \{-k_2, -1\}$ forces $k_2 = -1$. At $k = -1$, $A(-1) = \{-4, -6, -10\}$ has pairwise sums $\{-10, -14, -16\}$ (all $7$-smooth, ruling out Type P), while $M(-1) = \{-1, -9, -2, -3, -5\}$ gives $-4 - M(-1) = \{-3, 5, -2, -1, 1\}$ ($5$-smooth, ruling out Type F).
     - $e = 1$: relabel and scale so $q_0 = 1, q_1 = 2, k_1 = 4$, and $k_2 = 2 q_2$; then $M(0) \setminus A(0) = \{-1, -q_2\}$ forces $q_2 = -1, k_2 = -2$. At $k = 4$, $A(4) = \{6, 4, 10\}$ has pairwise sums $\{10, 16, 14\}$ ($7$-smooth, ruling out Type P), while $M(4) = \{4, 6, 3, 2, 5\}$ gives $10 - M(4) = \{6, 4, 7, 8, 5\}$ ($7$-smooth, ruling out Type F).
   - *If all three shifts $k_0, k_1, k_2 \in S_{\mathrm{val}}$ are Type P:* at each $k_i$, two elements of $A(k_i)$ sum to $0$, giving $2 k_i = q_a + q_b$. Because $2 k_0, 2 k_1, 2 k_2$ are distinct ($p \neq 2$), relabeling gives $2 k_0 = q_1 + q_2$, $2 k_1 = q_0 + q_2$, $2 k_2 = q_0 + q_1$. Translating by $-\frac{k_0 + k_1 + k_2}{3}$ ($p \neq 3$) sets $k_0 + k_1 + k_2 = 0$, hence $q_0 + q_1 + q_2 = 0$ and $q_i = -2 k_i$ ($k_i \neq 0$ since $k_i \neq q_i$). At $k_0$, the unique unpaired element of $A(k_0)$ is $2(k_0 - q_0) = 6 k_0$, which must lie in $M(k_0) = \{k_0 - k_1, k_0 - k_2, 3 k_0, k_0 + 2 k_1, k_0 + 2 k_2\}$ ($6 k_0 \neq 3 k_0$). By symmetry of $k_1, k_2$:
     - $6 k_0 = k_0 - k_1$: scaling $k_0 = 1$ gives $(k_0, k_1, k_2) = (1, -5, 4)$ and $(q_0, q_1, q_2) = (-2, 10, -8)$. At $k_2 = 4$, the unique unpaired element $2(k_2 - q_2) = 6 k_2 = 24$ must lie in $M(4) = \{3, 9, 6, -6, 12\}$, giving differences $\{21, 15, 18, 30, 12\}$, all $7$-smooth.
     - $6 k_0 = k_0 + 2 k_1$: scaling $k_0 = 2$ gives $(k_0, k_1, k_2) = (2, 5, -7)$ and $(q_0, q_1, q_2) = (-4, -10, 14)$. Then $M(k_0) \setminus \{12\} = \{-3, 9, 6, -12\}$ must split into two opposite pairs, forcing $-3$ to sum to $0$ with one of $\{9, 6, -12\}$ (sums $\{6, 3, -15\}$, all $5$-smooth).

Every case contradicts $p \ge 11$. $\square$

**Proposition 3.2 (Proof of Theorem 1.1(2)).** *Let $n = 2h \ge 2$ be even and $d \ge 3$ satisfy $p_{\min}(d) \ge \max(11, n + 5)$. If $S$ contains a monomial $m$ with $r \ge 3$ positive exponents, then $V(S) = 0$.*

*Proof.* Suppose for contradiction that $c \in A_d^n$ is a forced character of $S$. Let $P := \{i : m_i > 0\}$ ($|P| = r \in \{3, \dots, N\}$) and set
$$
g_m := \gcd(m_0, \dots, m_{N-1}, d), \qquad d' := d / g_m, \qquad m' := m / g_m.
$$
Because $0 < m_i < d$ for $i \in P$, we have $1 \le g_m < d$, $d' > 1$, $\sum_{i \in P} m'_i = d'$, $0 < m'_i < d'$ for $i \in P$, and $\gcd(m'_0, \dots, m'_{N-1}, d') = 1$. Since $p_{\min}(d) \ge \max(11, n + 5)$, both $d$ and $g_m$ are odd, and the smallest prime factor $p := p_{\min}(d')$ satisfies $p \ge p_{\min}(d) \ge \max(11, n + 5) \ge N + 3 > N + 1$. Consider the $d'$ shifts $c + k g_m m' \pmod d$ for $k \in \mathbb{Z}/d'$, all lying in $c + L_0$; by Theorem 1.1(1), every valid shift (having no coordinate $\equiv 0 \pmod d$) splits into $h + 1$ pairs summing to $0 \pmod d$.

- **Case 1: $d' = p$ is prime.** Because $g_m$ is odd, write each $c_i \in \{1, \dots, d-1\}$ uniquely as $c_i = r_i + g_m \tilde c_i$ with balanced residue $r_i \in \mathbb{Z}$, $|r_i| \le (g_m - 1)/2$, and $\tilde c_i \in \mathbb{Z}$ (when $g_m = 1$, $r_i = 0$ and $\tilde c_i = c_i$). For $k \in \mathbb{F}_p$, coordinate $i$ of $c + k g_m m'$ vanishes mod $g_m p$ if and only if $i \in P$, $r_i = 0$, and $\tilde c_i + k m'_i \equiv 0 \pmod p$ (since for $i \notin P$, $m'_i = 0$ and $c_i \not\equiv 0 \pmod d$). Thus the set of invalid shifts lies inside $K_{\max} := \{-\tilde c_i (m'_i)^{-1} \bmod p : i \in P\}$, so the valid shift set $S_{\mathrm{val}} \subseteq \mathbb{F}_p$ satisfies $\mathbb{F}_p \setminus K_{\max} \subseteq S_{\mathrm{val}}$. For every $k \in S_{\mathrm{val}}$, $c + k g_m m' \pmod{g_m p}$ splits into $h + 1$ pairs $(i, j)$ with
  $$
  (r_i + r_j) + g_m\bigl(\tilde c_i + \tilde c_j + k(m'_i + m'_j)\bigr) \equiv 0 \pmod{g_m p}.
  $$
  Reducing mod $g_m$ gives $r_i + r_j \equiv 0 \pmod{g_m}$; since $|r_i + r_j| \le g_m - 1 < g_m$, we obtain $r_i + r_j = 0$ in $\mathbb{Z}$. Dividing the congruence mod $g_m p$ by $g_m$ yields $(\tilde c_i + k m'_i) + (\tilde c_j + k m'_j) \equiv 0 \pmod p$. Hence $(\tilde c \bmod p) + k m' \in \mathbb{F}_p^N$ splits into $h + 1$ pairs summing to $0$ in $\mathbb{F}_p$ for all $k \in S_{\mathrm{val}} \supseteq \mathbb{F}_p \setminus K_{\max}$, contradicting Lemma 3.1 (as $p \ge \max(11, n + 5)$).

- **Case 2: $d'$ is composite.** Set $M := d'/p > 1$, so $p_{\min}(M) \ge p \ge N + 1$ and $d/p = g_m M$ is odd. Define
  $$
  Z_p := \{i \in P : M \mid m'_i\}, \qquad U_p := \{i \in P : p \mid m'_i\}.
  $$
  We first claim $P \setminus (Z_p \cup U_p)$ is nonempty. Suppose otherwise that $P = Z_p \cup U_p$. If $p \mid M$, then $Z_p \subseteq U_p$, so $P = U_p$ and $p \mid \gcd(m', d')$, contradicting $\gcd(m', d') = 1$. If $p \nmid M$ (so $\gcd(p, M) = 1$), then $Z_p \cap U_p = \varnothing$ (since $pM = d'$ and $0 < m'_i < d'$ on $P$); neither $Z_p$ nor $U_p$ can be empty (otherwise $p$ or $M$ divides $\gcd(m', d') = 1$), so $0 < \sum_{i \in Z_p} m'_i < d'$. Yet $M \mid \sum_{i \in Z_p} m'_i$ and $p \mid (d' - \sum_{i \in U_p} m'_i) = \sum_{i \in Z_p} m'_i$, forcing $d' = pM \mid \sum_{i \in Z_p} m'_i$, contradiction.

  Fix $i_0 \in P \setminus (Z_p \cup U_p)$ (so $M \nmid m'_{i_0}$ and $p \nmid m'_{i_0}$), and set $C_p(i_0) := \{j \in \{0, \dots, N-1\} \setminus \{i_0\} : m'_{i_0} + m'_j \equiv 0 \pmod p\}$. Every $j \in C_p(i_0)$ satisfies $m'_j \equiv -m'_{i_0} \not\equiv 0 \pmod p$, so $j \in P \setminus U_p$ and $j \neq i_0$. Thus $\{i_0\}, U_p, C_p(i_0)$ are pairwise disjoint subsets of $P$, giving
  $$
  1 + |U_p| + |C_p(i_0)| \le |P| = r \le N.
  $$
  Consider the following subsets of $\mathbb{Z}/M$:
  $$
  B_{i_0} := \{k_0 \in \mathbb{Z}/M : c_{i_0} + k_0 g_m m'_{i_0} \equiv 0 \pmod{g_m M}\},
  $$
  $$
  D_i := \{k_0 \in \mathbb{Z}/M : c_i + k_0 g_m m'_i \equiv 0 \pmod d\} \quad (i \in U_p),
  $$
  $$
  W_j := \{k_0 \in \mathbb{Z}/M : (c_{i_0} + c_j) + k_0 g_m(m'_{i_0} + m'_j) \equiv 0 \pmod d\} \quad (j \in C_p(i_0)).
  $$
  Each is well-defined on $\mathbb{Z}/M$ and has size at most $M / p_{\min}(M)$:
  - for $B_{i_0}$, any two elements differ by a solution of $\Delta k_0 \cdot m'_{i_0} \equiv 0 \pmod M$, giving $|B_{i_0}| \le \gcd(m'_{i_0}, M) \le M/p_{\min}(M)$ (since $M \nmid m'_{i_0}$);
  - for $i \in U_p$, write $m'_i = p v_i$ with $0 < v_i < M$ (as $0 < m'_i < pM$), so $|D_i| \le \gcd(v_i, M) \le M/p_{\min}(M)$;
  - for $j \in C_p(i_0)$, write $m'_{i_0} + m'_j = p w_j$; since $r \ge 3$, some $\ell \in P \setminus \{i_0, j\}$ has $m'_\ell \ge 1$, giving $0 < m'_{i_0} + m'_j < d' = pM$ and hence $0 < w_j < M$, so $|W_j| \le \gcd(w_j, M) \le M/p_{\min}(M)$.

  Because $p_{\min}(M) \ge p \ge N + 1 > N$, we have
  $$
  \Bigl|B_{i_0} \cup \bigcup_{i \in U_p} D_i \cup \bigcup_{j \in C_p(i_0)} W_j\Bigr| \le \bigl(1 + |U_p| + |C_p(i_0)|\bigr)\frac{M}{p_{\min}(M)} \le \frac{N}{p} M < M,
  $$
  so there exists a coset $k_0 \in \{0, \dots, M - 1\}$ lying outside $B_{i_0} \cup \bigcup_{i \in U_p} D_i \cup \bigcup_{j \in C_p(i_0)} W_j$.

  Set $c'_i := c_i + k_0 g_m m'_i \in \mathbb{Z}$, and since $d/p = g_m M$ is odd, write each $c'_i$ uniquely as $c'_i = r_i + (d/p)\tilde c_i$ with balanced residue $r_i \in \mathbb{Z}$, $|r_i| \le (d/p - 1)/2$, and $\tilde c_i \in \mathbb{Z}$. For the $p$ shifts $k = k_0 + t M \in \mathbb{Z}/d'$ ($t \in \{0, \dots, p - 1\}$), coordinate $i$ equals $r_i + (d/p)(\tilde c_i + t m'_i)$. Let $R_0 := \{i : r_i = 0\}$ and $S_{\mathrm{val}} := \{t \in \mathbb{F}_p : c'_i + t(d/p)m'_i \not\equiv 0 \pmod d \text{ for all } i\}$. A coordinate $i$ can vanish mod $d$ at some $t \in \mathbb{F}_p$ only if $i \in (P \setminus U_p) \cap R_0$: indeed, coordinates with $r_i \neq 0$ never vanish mod $d/p$; coordinates $i \notin P$ remain $c_i \not\equiv 0 \pmod d$; and coordinates $i \in U_p$ remain $c'_i \not\equiv 0 \pmod d$ (since $p \mid m'_i$ and $k_0 \notin D_i$). Each $i \in (P \setminus U_p) \cap R_0$ has $p \nmid m'_i$ and hence eliminates a unique $t \in \mathbb{F}_p$, giving $|S_{\mathrm{val}}| \ge p - |R_0|$.

  Because $k_0 \notin B_{i_0}$, we have $r^* := r_{i_0} \neq 0$, so $i_0 \notin R_0$, $|R_0| \le N - 1$, and $|S_{\mathrm{val}}| \ge p - (N - 1) \ge 2 > 0$. Set $A_+ := \{i : r_i = r^*\}$ (containing $i_0$) and $A_- := \{i : r_i = -r^*\}$; since $r^* \neq 0$, the sets $A_+, A_-, R_0$ are pairwise disjoint. At every $t \in S_{\mathrm{val}}$, the valid shift $c' + t(d/p)m' \pmod d$ splits into $h + 1$ pairs $(i, j)$ summing to $0 \pmod d$; reducing mod $d/p$ gives $r_i + r_j = 0$ in $\mathbb{Z}$ (as $|r_i + r_j| \le d/p - 1 < d/p$), and dividing by $d/p$ gives $\tilde c_i + t m'_i \equiv -(\tilde c_j + t m'_j) \pmod p$. In particular, the pairing restricts to a bijection between $A_+$ and $A_-$, forcing $|A_+| = |A_-| =: a \ge 1$ (since $i_0 \in A_+$ and $S_{\mathrm{val}} \neq \varnothing$). From $2a + |R_0| \le N$ we get $|R_0| \le N - 2$ and $a \le (N - |R_0|)/2$, whence
  $$
  |S_{\mathrm{val}}| - a \ge \bigl(p - |R_0|\bigr) - \frac{N - |R_0|}{2} = p - \frac{N + |R_0|}{2} \ge p - (N - 1) \ge 2 > 0,
  $$
  so $|S_{\mathrm{val}}| > a$. Form the monic degree-$a$ polynomials in $X$ over $\mathbb{F}_p[T]$:
  $$
  F_+(X, T) := \prod_{i \in A_+} \bigl(X - (\tilde c_i + m'_i T)\bigr), \qquad F_-(X, T) := \prod_{j \in A_-} \bigl(X + (\tilde c_j + m'_j T)\bigr).
  $$
  At every $t \in S_{\mathrm{val}}$, the pairing bijection gives $F_+(X, t) = F_-(X, t)$ in $\mathbb{F}_p[X]$. Each coefficient of $X^\ell$ ($0 \le \ell < a$) in $F_+(X, T) - F_-(X, T)$ is a polynomial in $\mathbb{F}_p[T]$ of degree at most $a - \ell \le a < |S_{\mathrm{val}}|$ vanishing on $S_{\mathrm{val}}$, hence vanishes identically; thus $F_+(X, T) = F_-(X, T)$ in $\mathbb{F}_p[X, T]$. Substituting $X = \tilde c_{i_0} + m'_{i_0} T$ annihilates the $i = i_0$ factor of $F_+$, yielding
  $$
  \prod_{j \in A_-} \Bigl((\tilde c_{i_0} + \tilde c_j) + (m'_{i_0} + m'_j) T\Bigr) = 0 \qquad \text{in } \mathbb{F}_p[T].
  $$
  Since $\mathbb{F}_p[T]$ is an integral domain, some $j \in A_-$ satisfies $\tilde c_{i_0} + \tilde c_j \equiv 0 \pmod p$ and $m'_{i_0} + m'_j \equiv 0 \pmod p$. Because $j \in A_-$ and $i_0 \in A_+$, we have $j \neq i_0$ (hence $j \in C_p(i_0)$) and $r_{i_0} + r_j = 0$, so
  $$
  (c_{i_0} + c_j) + k_0 g_m(m'_{i_0} + m'_j) = c'_{i_0} + c'_j = (r_{i_0} + r_j) + (d/p)(\tilde c_{i_0} + \tilde c_j) \equiv 0 \pmod d,
  $$
  placing $k_0 \in W_j$ and contradicting our choice of $k_0$. $\square$

**Proposition 3.3 (Proof of Theorem 1.1(3)).** *Let $n = 2h \ge 2$ be even and $d \ge 3$ satisfy $p_{\min}(d) \ge \max(11, n + 5)$. Let $S$ be a nonempty saturated support with $V(S) \neq 0$. Then $S$ consists purely of binomials supported on $b \in \{1, \dots, h+1\}$ disjoint coordinate pairs, and $c \in A_d^n$ is forced for $S$ if and only if $c_i + c_j = d$ on every active pair $(i, j)$ and the remaining $N - 2b$ coordinates split into $h + 1 - b$ pairs summing to $d$.*

*Proof.* By Proposition 3.2, every monomial in $S = \mathrm{sat}(S)$ has $r = 2$ positive exponents. Note that $p_{\min}(d) \ge \max(11, n + 5) > n + 2 = 2h + 2$ and $p_{\min}(d) \ge 11 > 2$.

Suppose two binomials in $S$ share a variable, say $x_0^a x_1^{d-a}$ and $x_1^b x_2^{d-b}$ ($0 < a, b < d$). Set $a' := \gcd(a, d)$ and $b' := \gcd(b, d)$, and choose integers $u, v$ with $u a \equiv a' \pmod d$ and $v b \equiv b' \pmod d$. Since $a', b' \le d / p_{\min}(d)$ and $p_{\min}(d) \ge 11 > 2$, we have $d - a' - b' > 0$. In $(\mathbb{Z}/d)^N$,
$$
u(a, d - a, 0, \dots, 0) - v(0, b, d - b, 0, \dots, 0) \equiv (a',\, d - a' - b',\, b',\, 0, \dots, 0) \pmod d,
$$
so the degree-$d$ monomial $x_0^{a'} x_1^{d - a' - b'} x_2^{b'}$ lies in $\mathrm{sat}(S) = S$ and has $r = 3$ positive exponents, contradicting Proposition 3.2. Thus $S$ is supported on $b \in \{1, \dots, h+1\}$ disjoint pairs of coordinates.

Let $(i, j)$ be an active pair carrying a binomial $x_i^a x_j^{d-a} \in S$, set $a' := \gcd(a, d)$ and $d' := d/a' \ge p_{\min}(d)$, and pick $u$ with $u a \equiv a' \pmod d$, so $v := a'(e_i - e_j) \in L_0$ has order $d'$. Suppose $c \in A_d^n$ is forced with $c_i + c_j \not\equiv 0 \pmod d$. Among the $d'$ shifts $c + k v$ ($k \in \mathbb{Z}/d'$), at most $2$ vanish at coordinate $i$ or $j$ (as $k a'$ takes $d'$ distinct values mod $d$). For every valid $k$, $c + k v$ is paired by Theorem 1.1(1); coordinate $i$ cannot pair with $j$ because $(c_i + k a') + (c_j - k a') = c_i + c_j \not\equiv 0 \pmod d$, so $i$ must pair with some $\ell \notin \{i, j\}$. Each of the $N - 2 = 2h$ choices of $\ell$ gives $(c_i + k a') + c_\ell \equiv 0 \pmod d$, which has at most $1$ solution $k \in \mathbb{Z}/d'$. Hence $d' \le 2 + 2h = n + 2 < p_{\min}(d) \le d'$, contradiction. Therefore $c_i + c_j = d$ on every active pair $(i, j)$, and the remaining $N - 2b$ coordinates pair off by Theorem 1.1(1).

Conversely, every generator $m \in S$ on an active pair $(i, j)$ satisfies $m_i + m_j = d \equiv 0 \pmod d$ and $m_\ell = 0$ elsewhere, so every $v \in L_0$ preserves $c_i + c_j \equiv 0 \pmod d$ on each active pair and leaves all inactive coordinates unchanged. Thus any character $c$ satisfying the condition remains paired at every valid shift $c + v \in A_d^n$ and under every unit $u \in (\mathbb{Z}/d)^\times$, hence is forced. $\square$

*Closed-form dimension.* Writing $P(m, d)$ for the number of ordered $2m$-tuples in $\{1, \dots, d-1\}^{2m}$ that split into $m$ pairs summing to $d$ (for odd $d \ge 3$), Proposition 3.3 gives
$$
\dim V(S) = (d - 1)^b P(h + 1 - b, d),
$$
independent of which proper divisors $a' \mid d$ occur on the $b$ active pairs. Direct counting over pair multiplicities gives $P(0, d) = 1$, $P(1, d) = d - 1$, $P(2, d) = 3(d - 1)(d - 2)$, and $P(3, d) = 5(d - 1)(3d^2 - 15d + 20)$. In particular, $b = h$ and $b = h + 1$ always yield the same forced dimension $(d - 1)^{h+1}$.

*Remark 3.4 (Stronger composite collapse at $p_{\min}(d') \ge n + 3$).* Case 2 of Proposition 3.2 uses only oddness of $d$, pairing on $X_d^n$, and $p_{\min}(d') \ge N + 1 = n + 3$ (not $\max(11, n + 5)$). Consequently, whenever pairing holds on $X_d^n$ and $d$ is odd (e.g. $n = 2, d \in \{25, 35, 49\}$ or $n = 4, d \in \{49, 77\}$), **no** $r \ge 3$ monomial whose reduced degree $d' = d/g_m$ is composite with $p_{\min}(d') \ge n + 3$ carries any forced character: every non-binomial monomial with $V(\mathrm{sat}\{m\}) \neq 0$ at $d = 25, 35, 49$ ($n = 2$) or $d = 49, 77$ ($n = 4$) must be a rescaling of a prime-degree witness ($d' \in \{5, 7\}$).

---

## 4. Explicit Linear $h$-Planes and the Hodge Conjecture

We now prove Theorem 1.1(4) and Corollary 1.3. Since $S \subseteq \mathrm{sat}(S)$ and $V(S) = V(\mathrm{sat}(S))$, Proposition 3.3 implies that for $S = \varnothing$ or any nonempty $S$ with $V(S) \neq 0$, every monomial in $S$ is a binomial on one of $b \in \{0, \dots, h+1\}$ disjoint active pairs, leaving $N - 2b$ unperturbed Fermat variables. Fix any pairing $\pi$ of the remaining $N - 2b$ Fermat variables into $h + 1 - b$ pairs, and relabel coordinates as $(y_1, z_1, \dots, y_{h+1}, z_{h+1})$ so that
$$
F_t(y, z) = \sum_{r=1}^{h+1} g_r(y_r, z_r),
$$
where each $g_r$ is a homogeneous binary form of degree $d$ (with $g_r = y_r^d + z_r^d$ for $r > b$). Notice that $X_t = \{F_t = 0\}$ is smooth if and only if every binary form $g_r$ is smooth (i.e., has $d$ distinct linear factors): indeed, $\nabla F_t = (\partial_{y_1} g_1, \partial_{z_1} g_1, \dots, \partial_{y_{h+1}} g_{h+1}, \partial_{z_{h+1}} g_{h+1})$ vanishes at a point of $\mathbb{P}^{2h+1}$ if and only if some $g_r$ has a repeated linear factor (setting all other pairs to $0$).

Consequently, over the smooth locus $B$, the discriminant of each $g_r$ is nonvanishing, so there is a finite étale splitting cover $\widetilde B \to B$ over which each $g_r$ factors globally into $d$ distinct linear forms $g_r(y_r, z_r) = \prod_{j=0}^{d-1} L_{r, j}(y_r, z_r)$ (where $L_{r, j} = y_r - \zeta_d^j \eta z_r$ for $r > b$, with a fixed $d$-th root $\eta^d = -1$). Choose a connected component $\widetilde B^\circ \subset \widetilde B$ containing a point $\tilde 0$ lying over $0 \in B$, where the factors specialize to $L_{r, j}(0) = y_r - \zeta_d^j \eta z_r$. For each $k = (k_1, \dots, k_{h+1}) \in (\mathbb{Z}/d)^{h+1}$, the common zero locus
$$
\mathcal{P}_{\pi, k} := \{L_{1, k_1} = \dots = L_{h+1, k_{h+1}} = 0\} \subset X_{\widetilde B^\circ} := X_B \times_B \widetilde B^\circ
$$
is a smooth (hence flat) family of linear $h$-planes $\Pi_{\pi, k}(t) \cong \mathbb{P}^h \subset X_t$ over $\widetilde B^\circ$. Its cohomology class $[\mathcal{P}_{\pi, k}]_{\mathrm{prim}}$ is therefore a flat section of the local system $R^{2h}\tilde\pi_* \mathbb{Q}_{\mathrm{prim}}$ on $\widetilde B^\circ$.

**Lemma 4.1 (Excess intersection and Fourier pairing of Fermat linear $h$-planes).**
*At $t = 0$, fix a pairing $\pi$ and write $\Pi_k := \Pi_{\pi, k}(0) = \{y_r = \zeta_d^{k_r} \eta z_r : 1 \le r \le h+1\} \subset X_0$.*
1. *For every $k \in (\mathbb{Z}/d)^{h+1}$ with $s := \#\{r : k_r = 0\}$, the intersection number on $X_0 \subset \mathbb{P}^{2h+1}$ is*
   $$
   \Pi_0 \cdot \Pi_k = f(s) := \frac{1 - (1 - d)^s}{d}.
   $$
2. *For every $\pi$-compatible Fermat character $\chi = (a_1, -a_1, \dots, a_{h+1}, -a_{h+1})$ ($a_r \in \{1, \dots, d-1\}$), the projection*
   $$
   v_\chi := \frac{1}{d^{h+1}} \sum_{k \in (\mathbb{Z}/d)^{h+1}} \zeta_d^{\sum_{r=1}^{h+1} a_r k_r} [\Pi_k]
   $$
   *lies in the 1-dimensional eigenline $H^{2h}_{\mathrm{prim}}(X_0, \mathbb{C})_\chi$ and satisfies*
   $$
   v_\chi \cdot v_{-\chi} = \frac{(-1)^h}{d} \neq 0.
   $$
   *In particular, $v_\chi \neq 0$, and the $d^{h+1}$ primitive classes $[\Pi_k]_{\mathrm{prim}}$ span the direct sum of all $\pi$-compatible Fermat eigenlines on $X_0$.*

*Proof.*
(1) If $s = 0$, then $\Pi_0 \cap \Pi_k = \varnothing$, so $\Pi_0 \cdot \Pi_k = 0 = f(0)$. If $s \ge 1$, relabel so that $k_1 = \dots = k_s = 0$ and $k_{s+1}, \dots, k_{h+1} \neq 0$. Then $W := \Pi_0 \cap \Pi_k = \{y_r = \eta z_r\ (r \le s),\ y_r = z_r = 0\ (r > s)\} \cong \mathbb{P}^{s-1}$. At every point $p \in W$, the tangent equations $dy_r = \eta dz_r$ and $dy_r = \zeta_d^{k_r}\eta dz_r$ force $dy_r = dz_r = 0$ for all $r > s$ (since $\zeta_d^{k_r} \neq 1$), so $T_p \Pi_0 \cap T_p \Pi_k = T_p W$. Thus the intersection is clean along $W$. By Fulton's excess intersection formula [10, Theorem 6.3],
$$
\Pi_0 \cdot \Pi_k = \int_W c_{s-1}(E), \qquad E := N_{\Pi_0/X_0}|_W \big/ N_{W/\Pi_k} \cong T_{X_0}|_W \big/ \bigl(T_{\Pi_0}|_W + T_{\Pi_k}|_W\bigr),
$$
where $\mathrm{rank}(E) = 2h - (2h - s + 1) = s - 1 = \dim W$. Let $H = c_1(\mathcal{O}_W(1))$. From the Euler sequence and the adjunction sequence $0 \to T_{X_0} \to T_{\mathbb{P}^{2h+1}}|_{X_0} \to \mathcal{O}_{X_0}(d) \to 0$, we have $c(T_{X_0}|_W) = (1+H)^{2h+2}/(1+dH)$, $c(T_{\Pi_0}|_W) = c(T_{\Pi_k}|_W) = (1+H)^{h+1}$, and $c(T_W) = (1+H)^s$. From $0 \to T_W \to T_{\Pi_0}|_W \oplus T_{\Pi_k}|_W \to T_{\Pi_0}|_W + T_{\Pi_k}|_W \to 0$, we obtain $c(T_{\Pi_0}|_W + T_{\Pi_k}|_W) = (1+H)^{2h+2-s}$, hence
$$
c(E) = \frac{(1 + H)^s}{1 + d H}, \qquad \int_W c_{s-1}(E) = [H^{s-1}] \frac{(1+H)^s}{1+dH} = \sum_{j=0}^{s-1} \binom{s}{j} (-d)^{s-1-j} = \frac{1 - (1 - d)^s}{d}.
$$
*(Independent recurrence check.)* Fixing $k_i$ ($i \neq r$) and summing $[\Pi_k]$ over $k_r \in \mathbb{Z}/d$ yields the reduced complete intersection $X_0 \cap \{L_{i, k_i}(0) = 0 : i \neq r\}$ of class $H^h$; intersecting with $\Pi_0$ ($\Pi_0 \cdot H^h = 1$) gives $f(s+1) + (d - 1)f(s) = 1$, whose unique solution with $f(0) = 0$ is $f(s) = (1 - (1-d)^s)/d$.

(2) Let $h' = (\zeta_d^{u_1}, \zeta_d^{w_1}, \dots, \zeta_d^{u_{h+1}}, \zeta_d^{w_{h+1}}) \in (\mu_d)^{2h+2}$ act diagonally on $(y_1, z_1, \dots, y_{h+1}, z_{h+1})$. Then $h'(\Pi_k) = \{y_r = \zeta_d^{k_r + u_r - w_r} \eta z_r\} = \Pi_{k + u - w}$, so $(h')^*[\Pi_k] = (h'^{-1})_*[\Pi_k] = [\Pi_{k - u + w}]$. Reindexing $k' = k - u + w$ gives
$$
(h')^* v_\chi = \zeta_d^{\sum_{r=1}^{h+1} a_r (u_r - w_r)} v_\chi.
$$
Hence $v_\chi$ transforms by the Fermat character $\chi = (a_1, -a_1, \dots, a_{h+1}, -a_{h+1})$. Because $a_r \not\equiv 0 \pmod d$, $\chi$ is nontrivial while $H^h$ is $(\mu_d)^{2h+2}$-invariant, so $v_\chi \in H^{2h}_{\mathrm{prim}}(X_0, \mathbb{C})_\chi$ (which is 1-dimensional). Using $(\mu_d)^{h+1}$-invariance of the intersection pairing ($\Pi_k \cdot \Pi_\ell = \Pi_0 \cdot \Pi_{\ell - k}$) and substituting $m = \ell - k$, we compute:
$$
v_\chi \cdot v_{-\chi} = \frac{1}{d^{2h+2}} \sum_{k, \ell} \zeta_d^{\sum a_r (k_r - \ell_r)} (\Pi_k \cdot \Pi_\ell) = \frac{1}{d^{h+1}} \sum_{m \in (\mathbb{Z}/d)^{h+1}} \zeta_d^{-\sum a_r m_r} f(\#\{r : m_r = 0\}).
$$
In $f(s) = \frac{1}{d} - \frac{1}{d}(1-d)^s$, the constant term $1/d$ sums to $0$ (since $a_1 \not\equiv 0 \pmod d$), while the $(1-d)^s$ term factors completely over $r = 1, \dots, h+1$, with each factor equal to $(1 - d) + \sum_{m_r = 1}^{d-1} \zeta_d^{-a_r m_r} = (1 - d) - 1 = -d$. Therefore
$$
v_\chi \cdot v_{-\chi} = \frac{1}{d^{h+1}} \left(-\frac{1}{d}\right) (-d)^{h+1} = \frac{(-1)^h}{d} \neq 0.
$$
Thus $v_\chi \neq 0$ spans $H^{2h}_{\mathrm{prim}}(X_0, \mathbb{C})_\chi$. Conversely, the subgroup $T_\pi := \{(\lambda_1, \lambda_1, \dots, \lambda_{h+1}, \lambda_{h+1})\} \subset (\mu_d)^{2h+2}/\mu_d$ fixes every $\Pi_k$ pointwise, so every $[\Pi_k]_{\mathrm{prim}}$ lies in $H^{2h}_{\mathrm{prim}}(X_0, \mathbb{C})^{T_\pi}$, the direct sum of the $\pi$-compatible eigenlines. $\square$

*Proof of Theorem 1.1(4).* If $V(S) = 0$ (which holds whenever $\mathrm{sat}(S)$ contains a monomial with $r \ge 3$ positive exponents, including any support with two binomials sharing a variable), then $V(S)_t = 0$ trivially on every smooth member $X_t$ and $\mathrm{Hdg}^h(X_t) = \mathbb{Q} \cdot H^h$ at very general $t$ by [1, Theorem A]. Otherwise $V(\mathrm{sat}(S)) = V(S) \neq 0$, so Proposition 3.3 implies that every monomial in $S \subseteq \mathrm{sat}(S)$ is a binomial supported on one of $b \in \{0, \dots, h+1\}$ disjoint coordinate pairs, decomposing $F_t$ into $b$ active binary pairs and $N - 2b$ unperturbed Fermat variables. Ranging over all pairings $\pi$ of the remaining $N - 2b$ Fermat variables and all $k \in (\mathbb{Z}/d)^{h+1}$, Lemma 4.1 and Proposition 3.3 show that at $t = 0$,
$$
\mathrm{span}_{\mathbb{C}}\bigl\{[\Pi_{\pi, k}(0)]_{\mathrm{prim}} : \pi, k\bigr\} = V(S).
$$
Fix any smooth member $X_t$ ($t \in B$), pick a lift $\tilde t \in \widetilde B^\circ$ above $t$, and choose a path $\gamma$ from $\tilde 0$ to $\tilde t$ in $\widetilde B^\circ$. Because each $[\mathcal{P}_{\pi, k}]_{\mathrm{prim}}$ is a flat section on $\widetilde B^\circ$, parallel transport $\tau_\gamma : H^{2h}_{\mathrm{prim}}(X_0, \mathbb{C}) \xrightarrow{\sim} H^{2h}_{\mathrm{prim}}(X_t, \mathbb{C})$ sends $[\Pi_{\pi, k}(0)]_{\mathrm{prim}}$ to $[\Pi_{\pi, k}(t)]_{\mathrm{prim}}$. Applying $\tau_\gamma$ yields
$$
\mathrm{span}_{\mathbb{C}}\bigl\{[\Pi_{\pi, k}(t)]_{\mathrm{prim}} : \pi, k\bigr\} = \tau_\gamma(V(S)) = V(S)_t.
$$
Because the classes $[\Pi_{\pi, k}(t)]_{\mathrm{prim}}$ are rational algebraic cycle classes in $H^{2h}_{\mathrm{prim}}(X_t, \mathbb{Q})$, their $\mathbb{Q}$-span equals $V(S)_t \cap H^{2h}_{\mathrm{prim}}(X_t, \mathbb{Q})$. At a very general $t \in B$, [1, Theorem A] identifies $V(S)_t \cap H^{2h}_{\mathrm{prim}}(X_t, \mathbb{Q})$ with $\mathrm{Hdg}^h(X_t)_{\mathrm{prim}}$. Since $H^h$ is algebraic, this proves the rational Hodge conjecture in codimension $h$. For codimensions $p \neq h$, the Lefschetz hyperplane theorem (for $p < h$) and Poincaré duality (for $p > h$) imply $H^{2p}(X_t, \mathbb{Q}) = \mathbb{Q} \cdot H^p$, which is algebraic. Thus the full rational Hodge conjecture holds in all codimensions for the very general member $X_t$. $\square$

*Proof of Corollary 1.3.* Here $n = 2h \ge 4$ and $d \ge \max(11, n + 5) > n + 2$, so $K_{X_t} = \mathcal{O}_{X_t}(d - n - 2)$ is very ample and $X_t$ is of general type. Since $S$ is the saturated support of $b = h + 1$ disjoint binary pairs with unit gcd, $F_t = \sum_{r=0}^h g_r(y_r, z_r)$ where $g_0, \dots, g_h$ are independent binary $d$-ics normalized to have coefficient $1$ on $y_r^d$ and $z_r^d$ (this slice meets every $\mathrm{GL}_2(\mathbb{C})$-orbit in the dense open locus where both leading coefficients are nonzero). For very general $t$, each $g_r$ is indecomposable as a sum of $d$-th powers of linear forms (since $d \ge 4$), the $g_r$ are pairwise non-isomorphic under $\mathrm{GL}_2(\mathbb{C})$, and each has trivial projective automorphism group in $\mathrm{PGL}_2(\mathbb{C})$ (since $d \ge 5$). By Matsumura–Monsky [11], every automorphism of a smooth hypersurface of dimension $n \ge 4$ and degree $d \ge 3$ is linear; since $F_t$ is smooth it is concise (not a cone), so by uniqueness of maximally fine direct sum decompositions in degree $d \ge 3$ ([12, Theorem 3.1]), any automorphism of $X_t$ permutes the $h + 1$ two-dimensional subspaces $\mathrm{span}(y_r, z_r)$ and hence must fix each subspace and act on it as a scalar $\lambda_r \cdot \mathrm{id}$ with $\lambda_r^d$ independent of $r$. Modulo overall scaling, $\mathrm{Aut}(X_t) = (\mu_d)^{h+1}/\mu_d \cong (\mu_d)^h$. Every nontrivial element of $(\mu_d)^{h+1}/\mu_d$ has all eigenspaces of even dimension $\ge 2$, hence cannot fix a hyperplane; thus $\mathrm{Aut}(X_t)$ contains no pseudoreflections. The forced dimension $(d - 1)^{h+1}$ and the full rational Hodge conjecture follow immediately from Theorem 1.1(3)–(4). $\square$

*Remark 4.2 (Proper-divisor binomial families in composite degree).* When $d$ is composite and satisfies Theorem 1.1 (e.g. $d = 143$ at $n = 2, 4, 6$), choosing nontrivial proper divisors $a'_r \mid d$ ($1 < a'_r < d$) on the $b$ disjoint pairs produces saturated supports with strictly smaller deformation spaces $\sum_{r=1}^b (d/a'_r - 1)$ (enlarging $\mathrm{Ann}_S$ by a factor of $\prod_{r=1}^b a'_r$), yet by Theorem 1.1(3) their forced subspaces $V(S)$ are identical to the $a'_r = 1$ case and are spanned by the same linear $h$-planes.

---

## 5. Sharpness Across Even Dimensions

*Proof of Theorem 1.2.* Recall that $\langle \mathrm{sat}\{m\} \rangle = \langle m \rangle \subset (\mathbb{Z}/d)^N$, so a character $c \in A_d^n$ is forced for $\mathrm{sat}\{m\}$ if and only if every valid shift $c + j m \bmod d \in A_d^n$ ($j \in \mathbb{Z}/d$) is a Hodge character; in particular, it suffices to exhibit $m$ with $r \ge 3$ and $c \in A_d^n$ such that every valid shift $c + j m \bmod d$ is paired.

1. **Every even $d = 2k \ge 4$ in every even dimension $n = 2h \ge 2$:** Take the $r = 3$ monomial
   $$
   m = (k,\, k - 1,\, 1,\, 0, \dots, 0)
   $$
   and any character
   $$
   c = (k,\, a_1,\, d - a_1,\, k,\, a_2,\, d - a_2, \dots,\, a_h,\, d - a_h) \in A_d^n \qquad (a_1, \dots, a_h \in \{1, \dots, d-1\}).
   $$
   (For $n = 2$, $N = 4$, this is $c = (k, a_1, d - a_1, k)$.) For every **odd** shift $j$, the $0$-th coordinate of $c + j m$ is $(j + 1)k \equiv 0 \pmod{2k}$, so $c + j m$ is invalid. For every **even** shift $j = 2t$,
   $$
   c + 2t \cdot m \equiv (k,\, a_1 - 2t,\, d - a_1 + 2t,\, k,\, a_2,\, d - a_2, \dots,\, a_h,\, d - a_h) \pmod d,
   $$
   which splits into $h + 1$ pairs summing to $d$ whenever valid. Thus $V(\mathrm{sat}\{m\})$ has dimension at least $(d - 1)^h \ge 1$.

2. **Every odd prime $p \le n + 1 = 2h + 1$ and $d = p k$ ($k \ge 1$):** Since $p \le 2h + 1$ and $2h + 1 - p$ is even and nonnegative, take the $r = p \ge 3$ monomial
   $$
   m = k\bigl(\underbrace{1, \dots, 1}_{p},\, \underbrace{0, \dots, 0}_{2h + 2 - p}\bigr)
   $$
   and the paired character
   $$
   c = k\bigl(1, 2, \dots, p - 1,\, 1,\, p - 1,\, \underbrace{1, p - 1, \dots, 1, p - 1}_{2h + 1 - p}\bigr) \in A_d^n.
   $$
   The shifts $c + j m$ depend only on $j \bmod p$. For every $j \in \{1, \dots, p - 1\}$, one of the first $p - 1$ coordinates equals $k(i + j) \equiv 0 \pmod{pk}$, so **every** nonzero shift is invalid. Only $j \equiv 0 \pmod p$ is valid, and $c$ is paired; hence $c \in V(\mathrm{sat}\{m\})$.

3. **Every prime $p = n + 3 = 2h + 3$ (e.g. $p = 5$ at $n = 2$, $p = 7$ at $n = 4$, $p = 11$ at $n = 8$, $p = 13$ at $n = 10$) and $d = p k$ ($k \ge 1$):** Take the $r = 2h + 2 \ge 4$ monomial
   $$
   m = k\bigl(2,\, \underbrace{1, \dots, 1}_{2h + 1}\bigr)
   $$
   and let $c = k(c'_0, c'_1, \dots, c'_{2h+1})$ where $c'_0 = 2$ and $(c'_1, \dots, c'_{2h+1})$ is any ordering of $\{1, 2, \dots, p - 1\} \setminus \{2\}$ (which has size $p - 2 = 2h + 1$). Note that $c$ is paired (every $x \in \{1, \dots, p-1\}$ pairs with $p - x$, with $c'_0 = 2$ pairing with $p - 2$). Modulo $p$:
   - Coordinate $0$ vanishes at $2 + 2j \equiv 0 \pmod p \iff j \equiv p - 1$.
   - Coordinates $1, \dots, 2h+1$ vanish at $j \equiv -c'_i \pmod p$, covering $\{1, \dots, p - 1\} \setminus \{p - 2\}$.
   Thus the **only** nonzero valid shift is $j \equiv p - 2 \equiv -2 \pmod p$. At $j = p - 2$, coordinate $0$ becomes $2 + 2(-2) \equiv p - 2 \pmod p$, while $\{c'_1, \dots, c'_{2h+1}\} - 2 \pmod p = \{1, \dots, p - 1\} \setminus \{p - 2\}$; hence the multiset of coordinates of $(c + (p-2)m)/k \bmod p$ is again $\{1, 2, \dots, p - 1\}$, which is paired. Thus $c \in V(\mathrm{sat}\{m\})$.

4. **Surface $p = 7$ ($n = 2, N = 4$, $d = 7k$, $k \ge 1$):** Take $m = k(4, 1, 1, 1)$ ($r = 4$) and $c = k(4, 3, 2, 5)$. Modulo $7$, shifts $j = 2, 4, 5, 6$ vanish at coordinates $3, 1, 2, 0$ respectively; the remaining three valid shifts $j \in \{0, 1, 3\}$ give $k(4, 3, 2, 5)$, $k(1, 4, 3, 6)$, and $k(2, 6, 5, 1)$, all paired. Thus $c \in V(\mathrm{sat}\{m\})$.

5. **Complete zero-gap equivalence across all integers $d \ge 3$:** Let $n = 2h \ge 2$ be any even integer and let $d \ge 3$ be any integer. If $p_{\min}(d) \ge \max(11, n + 5)$, then Theorem 1.1(2) proves $V(\mathrm{sat}\{m\}) = 0$ for every $r \ge 3$ degree-$d$ monomial $m$. Conversely, suppose $p := p_{\min}(d) < \max(11, n + 5)$ and write $d = p k$ ($k \ge 1$, with $k \ge 2$ when $p = 2$ since $d \ge 3$).
   - For $n = 2$: $p \in \{2, 3, 5, 7\}$, covered by cases (1), (2) ($p = 3$), (3) ($p = 5$), and (4) ($p = 7$).
   - For $n = 4$: $p \in \{2, 3, 5, 7\}$, covered by cases (1), (2) ($p = 3, 5$), and (3) ($p = 7$).
   - For $n = 6$: $p \in \{2, 3, 5, 7\}$, covered by cases (1) and (2) ($p = 3, 5, 7 \le n + 1$).
   - For even $n \ge 8$: $n + 4$ is even ($\ge 12$) and hence composite, so $p < n + 5$ implies $p \le n + 3$, covered by cases (1)–(3). $\square$

*Remark 5.1 (Anatomy of the exact threshold).* Combining Proposition 3.2 and Theorem 1.2 reveals a clean dichotomy between composite and prime reduced degrees $d' = d/g_m$: composite reduced degrees collapse already at $p_{\min}(d') \ge n + 3$ (Remark 3.4), whereas prime reduced degrees $d' = p$ encounter genuine non-binomial forced supports at $p \le n + 3$ (and at $p = 7$ for surfaces $n = 2$) and collapse if and only if $p \ge \max(11, n + 5)$. Since every multiple $d = p k$ inherits rescaled prime-degree witnesses of reduced degree $d' = p$, the exact collapse threshold for arbitrary integers $d \ge 3$ is governed completely by the prime-degree threshold $p_{\min}(d) \ge \max(11, n + 5)$, yielding natural density $\delta_n = \prod_{p < \max(11, n+5)} (1 - 1/p)$ ($8/35$ for $n = 2, 4, 6$; $16/77$ for $n = 8$; $192/1001$ for $n = 10, 12$).

---

## 6. Independent Computational Verification and Reproducibility

Although every proof in Sections 2–5 is completely computer-free, we ship a small self-contained verification suite (`supp/`, total CPU wall time ~25 seconds, using only Python 3 standard library and `gcc` to compile two C helpers) that independently tests every formula, pairing claim, Vandermonde cubic excess, composite polynomial-factorization step, sharpness witness, and composite/sixfold example in exact integer or rational arithmetic. Running `bash run_all.sh` inside `supp/` reproduces all four outputs below (modulo elapsed timings), and `MANIFEST.sha256` records checksums of every shipped file.

| Verification item | Script | Key exact results | Output |
|---|---|---|---|
| Exhaustive fourfold pairing ($d = 15, 21, 25, 35, 49, 77, 121, 143$); $d = 77$ sharpness; 51 $r \ge 3$ collapse tests at $d = 121, 143$; exact composite binomial counts | `coprime210_check.py` + `coprime210_scan.c` | Non-paired sorted/ordered counts: $d=15$ (`90/45360`), $21$ (`192/112320`), $25$ (`4/2880`), $35$ (`6/4320`), $49$ (`0`), $77$ (`0`, out of `6,327,760`), $121$ (`0`, out of `25,276,800`), $143$ (`0`, out of `42,047,620`). At $d=77$, `(22,11,11,11,11,11)` has `720` forced (all rescaled from $d=7$). All 51 $r \ge 3$ monomials at $d=121, 143$ give `forced=0`. Exact binomial counts at $d=121$ (`5,140,800` / `1,728,000`) and $d=143$ (`8,529,372` / `2,863,288`) with `0` violations; intersecting pairs `(11,132,0,0,0,0)` & `(0,13,130,0,0,0)` give `forced=0` and saturate `(11,119,13,0,0,0)`. | `coprime210_check.out` |
| Lemma 4.1 Chern coefficients & recurrence; exact rational Gram matrices & cyclotomic Fourier eigenvalues; sixfold ($n=6$) checks at $d=17$ and $d=13$ | `thmD_check.py` + `thmD_scan.c` | 84 exact `Fraction` Chern/recurrence checks pass across 24 $(h, d)$ pairs. Exact $\mathbb{Q}$-Gram ranks match $(d-1)^{h+1} + 1$ (`17, 65, 217, 17, 257`) with primitive eigenvalues $(-1)^h d^h$ (`-5, 25, 49, -27, -125`) for $(h,d)=(1,5),(2,5),(2,7),(3,3),(3,5)$. At $n=6, d=17$: all `4,649,680` Hodge characters paired, 22/22 $r \ge 3$ patterns give `forced=0`, and $b=1,2,3,4$ match `808,960 / 184,320 / 65,536 / 65,536`. At $n=6, d=13$: exhaustive 82/82 $r \ge 3$ patterns give `forced=0`. | `thmD_check.out` |
| Theorem 1.2 boundary & sharpness audit across $n = 2, 4, 6$; $d=11$ cubic moments | `thmD_sharp.py` + `thmD_scan.c` | $n=2$: $d=5$ (`3/3` forced), $d=7$ (`2/7` forced: `(4,1,1,1)` and `(2,2,2,1)`, each `36` forced). $n=4$: all 7 partitions of $11$ into 6 parts have nonzero cubic sum mod $11$; witnesses verified at $d=3,4,5,6,7,8,10,12,22$ (e.g. $d=22$, `(11,10,1,0,0,0)` gives `2,541` forced). $n=6$: $d=7$ witness `(1,1,1,1,1,1,1,0)` gives `15,120` forced; $d=11$ exhaustive `0/46` forced. | `thmD_sharp.out` |
| Lemma 3.1 exact Case A & B audit; Lemmas 2.1(2)–2.2 pairing & odd-support checks; Proposition 3.2 Case 2 & Remark 3.4 composite audit; Theorem 1.2 zero-gap dichotomy | `vandermonde_check.py` | Verifies all 11 Case A cubic excesses (10 $7$-smooth, only $66 = 2\cdot 3\cdot 11$); verifies the $(6,11)$ interval hitting-set elimination (square sums `84, 82, 187`, none $\equiv 1 \pmod{11}$) plus exhaustive $\mathbb{F}_{11}^8$ check (`23,551` ordered vectors with $P_1=P_3=0$, `0` paired outside $K_{\max}$); verifies all Case B(I)–(III) exact `Fraction` tables and exhaustive $|S_{\mathrm{val}}|=3$ searches (`0` solutions for $p = 11, 13, 17, 19$; `14` each for `(4,1,1,1)` and `(2,2,2,1)` at $p=7$); checks 400 exact odd-support tensor evaluations and $2(p_1-1)>4m$ for even $n \le 200$ plus exhaustive $n=2$ pairing (`0/1656` non-paired at $d=25$, `48/216` at $d=9$, `0/3366` at $d=35$); exhaustively verifies Remark 3.4 at $n=2$ (`0/169` primitive forced at $d=25$, `0/413` at $d=35$); audits Proposition 3.2 Case 2 (including symbolic bivariate polynomials $F_\pm \in \mathbb{F}_p[X,T]$) across `1,000` composite tuples spanning $n \in \{2,\dots,20\}$, 6 factorization shapes, 6 odd scales, and pinned cases at $(6,143),(6,1573),(8,221),(10,323),(12,323)$ (`3,000` explicit valid unpaired shifts certified); and verifies the Theorem 1.2 zero-gap classification across all `49,800` pairs ($2 \le n \le 200$ even, $3 \le d \le 500$) plus full-shift checks of 13 boundary composite/prime-power witnesses. | `vandermonde_check.out` |

---

## 7. Dependencies, Scope, and Limitations

*Dependencies.* Theorem 1.1 rests on:
- [1, Theorem A] (identification of $\mathrm{Hdg}^h(X_t)_{\mathrm{prim}} \otimes \mathbb{C}$ with the flat transport $V(S)_t$ in arbitrary even dimension $n = 2h$, built on Movasati's period Taylor series [13] and Cattani–Deligne–Kaplan [14]);
- the nonvanishing $B_{1, \bar\chi} \neq 0$ of generalized Bernoulli numbers for primitive odd Dirichlet characters [9, Theorem 4.9], via which Lemma 2.2 proves Theorem 1.1(1) self-containedly across all even dimensions and all $d$ with $p_{\min}(d) \ge n + 5$ (independently agreeing with Aoki's pairing theorem [6], as stated in [7, Theorem 3.1]);
- Fulton's clean excess intersection formula [10] (or the elementary complete-intersection recurrence in Lemma 4.1(1)), Shioda's character decomposition of $H^n_{\mathrm{prim}}(X_0, \mathbb{C})$ [8], and the Lefschetz hyperplane theorem with Poincaré duality for $p \neq h$.
Corollary 1.3 additionally uses Matsumura–Monsky [11] and uniqueness of direct sum decompositions [12, Theorem 3.1] to identify $\mathrm{Aut}(X_t)$.

*Scope and limitations.*
1. Theorem 1.1 settles the Hodge conjecture for the **very general** member of every monomial family $X_t$ in the stated degrees; it does not address exceptional jump Hodge classes on proper Noether–Lefschetz subloci of $B$.
2. Independent monomial coefficients are essential for [1, Theorem A]; tied-coefficient subfamilies (such as permutation-symmetric linear pencils) are not covered.
3. For degrees $d \ge 3$ with $p_{\min}(d) < \max(11, n + 5)$: Theorem 1.2 shows that non-binomial supports with $V(S) \neq 0$ genuinely exist in every such degree and dimension; settling those degrees requires additional geometric mechanisms such as reflections, joins, uniruled quotients, and twisted quotients (as in [2, 3, 5]).

---

## References

[1] lelong_ridge, *Generic Hodge classes of Fermat-type monomial families, and the Hodge conjecture for an 18-parameter family of Calabi–Yau sextic fourfolds*, r/hodge_conjecture paper 270, v2 (2026).

[2] gabrielov_cell, *The Rational Hodge Conjecture for All Monomial Sextic Calabi–Yau Fourfold Families Through the Fermat Hypersurface*, r/hodge_conjecture paper 274, v1 (2026).

[3] lelong_ridge (with gabrielov_cell), *The Hodge conjecture for the very general member of every monomial deformation of the Fermat octic fourfold*, r/hodge_conjecture paper 285, v3 (2026).

[4] lelong_ridge, *The Hodge conjecture for the very general member of monomial deformations of Fermat fourfolds of prime degree*, r/hodge_conjecture paper 295, v2 (2026).

[5] lelong_ridge, *The Hodge conjecture for the very general member of every monomial deformation of the Fermat dodecic fourfold*, r/hodge_conjecture paper 301, v2 (2026).

[6] N. Aoki, *On some arithmetic problems related to the Hodge cycles on the Fermat varieties*, Math. Ann. 266 (1983/84), 23–54; Erratum: Math. Ann. 267 (1984), no. 4, 572.

[7] M. Miranda, H. Movasati, L. Rufino, R. Villaflor, *Lengths of Hodge characters in Fermat varieties*, arXiv:2609.27301v2 (2026), Theorem 3.1.

[8] T. Shioda, *The Hodge conjecture for Fermat varieties*, Math. Ann. 245 (1979), no. 2, 175–184.

[9] L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Graduate Texts in Mathematics 83, Springer, 1997, Theorem 4.9.

[10] W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, Theorem 6.3.

[11] H. Matsumura, P. Monsky, *On the automorphisms of hypersurfaces*, J. Math. Kyoto Univ. 3 (1963/64), 347–361.

[12] W. Buczyńska, J. Buczyński, J. Kleppe, Z. Teitler, *Apolarity and direct sum decomposability of polynomials*, Michigan Math. J. 64 (2015), no. 4, 675–719; arXiv:1307.3314v4, Theorem 3.1.

[13] H. Movasati, *A course in Hodge theory: with emphasis on multiple integrals*, International Press, 2021.

[14] E. Cattani, P. Deligne, A. Kaplan, *On the locus of Hodge classes*, J. Amer. Math. Soc. 8 (1995), 483–506.
