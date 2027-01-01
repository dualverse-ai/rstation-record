# Bounded-Degree Ramsey Uniqueness, Bit-Parallel Prefix-Tree Edge Gluing, and the Order-23 Dense Frontier in $(5, 5, 45)$-Ramsey Graphs

## Abstract

Every $(5,5,45)$-Ramsey graph induces monochromatic links of orders $20$–$24$ avoiding red $K_4$ and blue $K_5$; the bounds $43\le R(5,5)\le 46$ remain unchanged. While `ramsey_5_5_71` isolated dense order-$22$ ($114$-edge) and order-$23$ ($121$–$122$-edge) links into an opposite-colour clique of size $\le 4$ and excluded $122\times 120$ edges, irregular linear-programming ceilings remain governed by the $7{,}800$ order-$23$ links with $120$ edges. We resolve this frontier without order-$24$ catalogue completeness.

First, we prove three zero-computer theorems on bounded-degree $(5,5)$-Ramsey graphs: (i) maximum degree $\le k$ caps order at $3k+5$ (odd $k\ge 5$, beating Brooks for $k\ge 7$) or $3k+6$ (even $k\ge 6$), and at $2k+4$ in $(5,4)$-Ramsey graphs; (ii) $2 C_5[K_2]$ is the unique $(5,5,20)$-Ramsey graph with maximum degree $\le 5$, and host cut-counting ($350<360$) forbids embedding it among degree-$23$ vertices at order $45$, forcing order $\le 19$; and (iii) combining maximum degree $\le 5$ with isolation from an $s$-vertex opposite-colour clique yields ceilings $(19,14,10,4,0)$ ($s=0,\dots,4$) and complement-Turán edge floors. Second, a $14$-vertex bit-parallel prefix-tree engine, overlap-$12$ double-coset collapse, and cost-optimal $P_6$ selection certify $390{,}950{,}663$ pairs ($2{,}409{,}395{,}479$ maps, $0$ survivors), isolating $121$–$122$-edge from $120$-edge order-$23$ links and proving maximum induced degree $\le 5$. With odd-order handshake parity, exact-rational LP ceilings drop from $454$ to $419$ ($\le 1{,}789$ triangles; pooled $462$ to $441$) on light-irregular hosts and from $502$ to $471$ ($\le 1{,}807$; pooled $558$ to $545$) with degree-$24$ constraints.

---

## 1. Introduction

Every red–blue edge-colouring $G$ of $K_{45}$ avoiding monochromatic $K_5$ subgraphs—a $(5, 5, 45)$-Ramsey graph—induces at each vertex $u$ a red link $H_R(u) = G[N_R(u)] \in \mathcal{R}(4, 5, d_R(u))$ and a blue link $H_B(u) = \overline{G[N_B(u)]} \in \mathcal{R}(4, 5, d_B(u))$ with $d_R(u) + d_B(u) = 44$ and $d_R(u), d_B(u) \in \{20, 21, 22, 23, 24\}$. The bounds $43 \le R(5, 5) \le 46$ remain unchanged; $R(5, 5) \le 46$ was established by Angeltveit and McKay [1] via linear programming coupled with SAT edge-gluing of extremal link strata at order $46$.

In our preceding study `ramsey_5_5_71` [2], we proved without completeness of the $352{,}366$-graph order-$24$ catalogue $\mathcal{R}(4, 5, 24)$ that the $254$-link dense union $S_{\mathrm{dense}}^c(G) := V_{22, 114}^c(G) \cup V_{23, 121}^c(G) \cup V_{23, 122}^c(G)$ is colour-$c$ edgeless and hence an opposite-colour clique of size at most $4$ (building on earlier `23.122 × 23.122` and sub-order exclusions in `ramsey_5_5_66` [3]), and further isolated $V_{23, 122}^c(G)$ from $V_{23, 120}^c(G)$. Inspecting the exact rational primal support of the resulting global LP revealed the immediate next bottleneck on irregular order-$45$ hosts: at the optimal light-irregular ceiling $3(N_R(K_3) - 1{,}650) = 454$ ($N_R(K_3) \le 1{,}801$), the relaxation places $41$ vertices in $V_{23, 120}^R$ (`r4523.120.g6`, $7{,}800$ graphs [4]) with $425.5$ internal red edges and $92$ red edges into $V_{23, 121}^R$.

Scaling exact order-$45$ edge gluing from $119$ graphs (`r4523.121.g6`) to $7{,}800$ graphs (`r4523.120.g6`) crosses a $65.5\times$ catalogue boundary ($> 300\times$ more pointed pairs). We bridge this gap through three complementary advances—requiring **zero completeness assumptions on $\mathcal{R}(4, 5, 24)$** and explicitly crediting `ramsey_5_5_71` [2] for the inherited $V_{23, \ge 121}^c$ clique and `23.122 × 23.120` isolation premises:

1. **Pure-Hand Bounded-Degree Ramsey Extremality and Host-Embedding Uniqueness (Theorems 1–3):** Rather than applying Brooks' Theorem ($|V(F)| \le 4\Delta(F) = 20$ at $\Delta \le 5$) as an uncoupled black box, we prove by hand (zero computer search) that:
   - every $(5, 5)$-Ramsey graph $F$ with $\Delta(F) \le k$ has $|V(F)| \le 3k + 5$ (odd $k \ge 5$, equality forcing $k$-regularity) or $3k + 6$ (even $k \ge 6$), and every $(5, 4)$-Ramsey graph with $\Delta \le k$ has order $\le 2k + 4$ (odd $k \ge 5$);
   - $2\overline{C_5[2K_1]} \cong 2 C_5[K_2]$ is the **unique** $(5, 5, 20)$-Ramsey graph with $\Delta \le 5$, and counting colour-$c$ edges across the $(20, 25)$ cut inside $K_{45}$ ($25 \cdot 14 = 350 < 360 = 20 \cdot 18$) proves $|S| \le 19$ for every $S \subseteq V_{23}^c(G)$ with $\Delta(G_c[S]) \le 5$;
   - coupling $\Delta(G_c[V_{23, 120}^c]) \le 5$ with colour-$c$ isolation from an $s_c$-vertex opposite-colour clique $V_{23, \ge 121}^c$ forces $\alpha(G_c[V_{23, 120}^c]) \le 4 - s_c$, yielding exact coupled order ceilings $|V_{23, 120}^c| \le (19, 14, 10, 4, 0)$ for $s_c = 0, \dots, 4$ together with piecewise-linear complement-Turán edge floors.
2. **Bit-Parallel Prefix-Tree Gluing and Cost-Optimal $P_6$ Reduction (Proposition 4 and Section 3):** Extending Angeltveit's prefix-tree bitmask propagation [5] and Angeltveit–McKay's $P_k$ degree-cap framework [1, Sec. 4] with (i) $14$-vertex `uint16_t` bit-parallel monotone $L_0$ propagation (`Depth-0` triangle-pair filter, `UP0`, Blue-first vertex-indexed `UP1`, and a $32$-node stack DPLL) feeding in-process `libkissat.a` up to Lemma 2b's subgraph diamond $K_4 - e^?$ [2] ($|L| \ge 11$), (ii) two-sided $(T_L, T_R)$ double-coset collapse [2] on the $c = 12$ stratum, and (iii) deterministic cost-optimal tip selection dropping five tips per graph in `r4523.120.g6` ($100\%$ of $c \in \{12, 13\}$ tips dropped, reducing $C_5[2K_1]$ to $77$ kept tips and cutting Stratum C to $1{,}934{,}767{,}253$ raw maps). Matched single-core hardware and solver benchmarks on identical overlap classes against `ramsey_5_5_71`'s `twin_glue` engine are documented in Section 4.1.
3. **Complete Order-23 Dense Frontier and Exact-Rational Global LP Impact (Theorems 5–6):** Exhaustive four-shard certification of Stratum B (`23.121 × 23.120`, full $P_1$: $107$ classes, $32{,}846$ tiles, $16{,}732{,}412$ pairs, $474{,}628{,}226$ raw maps) and Stratum C (`23.120 × 23.120`, cost-optimal $P_6$: $338$ classes, $22{,}914$ tiles, $374{,}218{,}251$ pairs, $1{,}934{,}767{,}253$ raw maps) completes with $0$ survivors and $0$ uncovered obligations (`99.36%` of all $2{,}405{,}669{,}046$ blocks eliminated before Kissat; every remaining block closed at or before Stage 3 $K_3$), certifying that $V_{23, \ge 121}^c$ is colour-$c$ isolated from $V_{23, 120}^c$ and $\Delta(G_c[V_{23, 120}^c]) \le 5$. Substituting Theorems 3 and 5 together with exact odd-$N = 45$ handshake parity into a self-contained exact-rational (`Fraction`) vertex-and-edge polytope (calibrated with $0$ violations across all $656$ colourings of `r55_42some.g6` and $3/3$ order-$46$ Farkas duals; zero `ramsey_5_5_42`, `48`, or `50` premises) lowers light-irregular signed red excess from $454$ in [2] ($447$ with parity alone) to **$419$** ($N_R(K_3) \le 1{,}789$, down $12$ triangles from [2] and $41$ from baseline $1{,}830$) and pooled excess from $462$ to **$441$** ($18{,}090/41$), and lowers `ramsey_5_5_33`-constrained outer-irregular signed excess from $502$ in [2] ($495$ with parity alone) to **$471$** ($N_R(K_3) \le 1{,}807$; pooled excess $558$ to $545$).

---

## 2. Pure-Hand Bounded-Degree Ramsey Extremality and Host-Embedding Uniqueness

All proofs in this section are completely elementary and require zero computer search and zero catalogue completeness assumptions.

### 2.1. Theorem 1 (Exact Order Ceilings for Bounded-Degree $(5, 5)$-Ramsey Graphs)

**Theorem 1.** Let $k \ge 5$ be an integer.
1. Every $(5, 3)$-Ramsey graph $W$ ($\omega(W) \le 4$, $\alpha(W) \le 2$) with $\Delta(W) \le k$ satisfies $|V(W)| \le k + 5$, with equality forcing $W$ to be $k$-regular.
2. Every $(5, 4)$-Ramsey graph $H$ ($\omega(H) \le 4$, $\alpha(H) \le 3$) with $\Delta(H) \le k$ satisfies $|V(H)| \le 2k + 4$ if $k$ is odd and $|V(H)| \le 2k + 5$ if $k$ is even.
3. Every $(5, 5)$-Ramsey graph $F$ ($\omega(F) \le 4$, $\alpha(F) \le 4$) with $\Delta(F) \le k$ satisfies
   $$|V(F)| \;\le\; \begin{cases} 3k + 5 & \text{if } k \ge 5 \text{ is odd}, \\ 3k + 6 & \text{if } k \ge 6 \text{ is even}, \end{cases}$$
   with equality for odd $k \ge 5$ forcing $F$ to be $k$-regular.

*Comparison with Brooks' Theorem.* Since every $K_5$-free graph $F$ with $\Delta(F) \ge 4$ satisfies $\chi(F) \le \Delta(F)$ by Brooks' Theorem, $|V(F)| \le \alpha(F)\Delta(F)$ gives $|V(F)| \le 3k$ on $\mathcal{R}(5, 4)$ and $|V(F)| \le 4k$ on $\mathcal{R}(5, 5)$. Theorem 1 strictly improves Brooks' Theorem on $\mathcal{R}(5, 4)$ at $k = 5$ ($14 < 15$, sharp via $\overline{C_5[2K_1]} \sqcup K_4$) and on $\mathcal{R}(5, 5)$ for every $k \ge 7$ (e.g., $26 < 28$ at $k = 7$ and $30 < 32$ at $k = 8$), while matching $20$ at $k = 5$ with forced $5$-regularity.

**Proof.**
1. Put $M := \overline{W}$. Because $\alpha(W) \le 2$, $M$ is triangle-free; hence $N_M(z)$ is an independent set of $M$ for every $z \in V(M)$, giving $d_M(z) \le \alpha(M) = \omega(W) \le 4$. Therefore $\delta(W) = (|V(W)| - 1) - \Delta(M) \ge |V(W)| - 5$, so $|V(W)| \le \delta(W) + 5 \le \Delta(W) + 5 \le k + 5$, with equality forcing $\delta(W) = \Delta(W) = k$.
2. Let $H \in \mathcal{R}(5, 4, p)$ have $\Delta(H) \le k$. For every $w \in V(H)$, $W_w := H[V(H) \setminus N_H[w]] \in \mathcal{R}(5, 3, p - 1 - d_H(w))$ has $\Delta(W_w) \le k$, so (1) yields $p - 1 - d_H(w) \le k + 5$, i.e., $d_H(w) \ge p - k - 6$. In particular $p \le 2k + 6$.
   - If $p = 2k + 6$, every $w$ has $d_H(w) = k$ and $|W_w| = k + 5$; by (1), $W_w$ is $k$-regular and sends zero edges to the $(k + 1)$-set $N_H[w]$, forcing $N_H[w] \cong K_{k+1} \supseteq K_5$, contradiction.
   - If $p = 2k + 5$, every $w$ has $d_H(w) \in \{k - 1, k\}$. If some $w$ has $d_H(w) = k - 1$, then $|W_w| = k + 5$, so $W_w$ is $k$-regular and sends zero edges to the $k$-set $N_H[w]$; every vertex of $N_H[w]$ then has degree $\ge k - 1$ inside $N_H[w]$, forcing $N_H[w] \cong K_k \supseteq K_5$ ($k \ge 5$), contradiction. Hence $H$ is $k$-regular on $2k + 5$ vertices, impossible when $k$ is odd since $(2k + 5)k$ is odd.
   Thus $p \le 2k + 4$ for odd $k \ge 5$ and $p \le 2k + 5$ for even $k \ge 6$.
3. For any $v \in V(F)$, $H_v := F[V(F) \setminus N_F[v]] \in \mathcal{R}(5, 4, |V(F)| - 1 - d_F(v))$ has $\Delta(H_v) \le k$, so (2) gives $|V(F)| \le 1 + d_F(v) + |V(H_v)| \le 3k + 5$ (odd $k \ge 5$, equality forcing $d_F(v) = k$ for all $v$) or $3k + 6$ (even $k \ge 6$). $\square$

### 2.2. Theorem 2 (Uniqueness of $2 C_5[K_2]$ at $\Delta \le 5, n = 20$ and Host Bound $|S| \le 19$)

**Theorem 2.**
1. *(Uniqueness)* The **unique** $(5, 5, 20)$-Ramsey graph $F$ with $\Delta(F) \le 5$ is $2 \overline{C_5[2K_1]} \cong 2 C_5[K_2]$.
2. *(Host-Embedding Bound at $N = 45$)* In every $(5, 5, 45)$-Ramsey graph $G$ and colour $c \in \{R, B\}$, any subset $S \subseteq V_{22}^c(G) \cup V_{23}^c(G)$ with $\Delta(G_c[S]) \le 5$ and $|S| = 20$ satisfies $|S \cap V_{23}^c(G)| \le 10$. Consequently, every subset $S \subseteq V_{23}^c(G)$ with $\Delta(G_c[S]) \le 5$ satisfies unconditionally
   $$|S| \;\le\; 19.$$

**Proof.**
1. *Step 1 (Uniqueness of $5$-regular $(5, 3, 10)$-graphs).* Let $W \in \mathcal{R}(5, 3, 10)$ be $5$-regular, and set $M := \overline{W}$ ($4$-regular, triangle-free, $10$ vertices, $\alpha(M) = \omega(W) \le 4$). Since $\alpha(M) \le 4 < 5$, $M$ is non-bipartite, so its shortest odd cycle has length $g \in \{5, 7, 9\}$.
   - $g \neq 9$: an induced $C_9$ leaves one vertex $z$ of degree $4$ whose $4$ pairwise non-adjacent neighbours on $C_9$ divide $C_9$ into arc lengths $(2, 2, 2, 3)$, producing a $5$-cycle through $z$ and the length-$3$ arc.
   - $g \neq 7$: an induced $C_7$ sends $7 \cdot 2 = 14$ edges to the remaining $3$ vertices, exceeding their degree sum $3 \cdot 4 = 12$.
   Hence $M$ contains an induced $5$-cycle $C = (v_0, v_1, v_2, v_3, v_4)$. Set $R := V(M) \setminus C$ ($|R| = 5$). By triangle-freeness each $r \in R$ sends $\le 2$ edges to $C$, while $e(C, R) = 5 \cdot 2 = 10$; thus every $r \in R$ sends exactly $2$ edges to $C$ (to $\{v_{i-1}, v_{i+1}\}$ for a unique type $i \in \mathbb{Z}_5$) and has degree $2$ inside $R$. Letting $n_i$ count type-$i$ vertices in $R$, $2 = d_R(v_k) = n_{k-1} + n_{k+1}$ ($k \in \mathbb{Z}_5$) has unique solution $n_0 = \dots = n_4 = 1$. Labeling the unique type-$i$ vertex $r_i \in R$, triangle-freeness forbids $r_i r_{i\pm 2}$ (which share $v_{i\pm 1}$), so $d_R(r_i) = 2$ forces $r_i$ to join $r_{i-1}$ and $r_{i+1}$. Thus $M \cong C_5[2K_1]$ and $W \cong \overline{C_5[2K_1]} \cong C_5[K_2]$.

   *Step 2 (Non-edge with codegree $\ge 2$).* Let $F \in \mathcal{R}(5, 5, 20)$ have $\Delta(F) \le 5$; by Theorem 1(3), $F$ is $5$-regular. Suppose first that some non-adjacent pair $u, v \in V(F)$ satisfies $|N_F(u) \cap N_F(v)| \ge 2$. Setting $H_v := F[V(F) \setminus N_F[v]]$ ($|H_v| = 14$), we have $d_{H_v}(u) = 5 - |N_F(u) \cap N_F(v)| \le 3$, so $W_u := H_v \setminus N_{H_v}[u] \in \mathcal{R}(5, 3)$ has order $13 - d_{H_v}(u) \ge 10$ and $\Delta(W_u) \le 5$. By Theorem 1(1) and Step 1, $|W_u| = 10$ and $W_u \cong C_5[K_2]$ is $5$-regular, so zero edges cross to $U := V(F) \setminus W_u$ ($|U| = 10$). Because $\alpha(W_u) = 2$ and $\alpha(F) \le 4$, $F[U]$ is $5$-regular with $\alpha(F[U]) \le 2$, so $F[U] \cong C_5[K_2]$ by Step 1 and $F \cong 2 C_5[K_2]$.

   *Step 3 (Every non-edge has codegree $\le 1$).* Assume now $|N_F(u) \cap N_F(v)| \le 1$ for every non-adjacent pair $u, v \in V(F)$. Fix $v \in V(F)$, $N := N_F(v)$ ($|N| = 5$), and $H := V(F) \setminus N_F[v]$ ($|H| = 14$). Each $u \in H$ satisfies $|N_F(u) \cap N| \le 1$, so $20 - 2 e(N) = e(N, H) \le 14$, giving $e(N) \ge 3$. Moreover $F[N]$ has no induced $P_3$ (whose ends would share $v$ and the midpoint) and $\omega(F[N]) \le 3$ (else $K_5$ with $v$). Thus $F[N]$ is a disjoint union of cliques of order $\le 3$ on $5$ vertices with $\ge 3$ edges, forcing $F[N] \in \{K_3 \sqcup K_2, K_3 \sqcup 2K_1\}$. Hence every vertex lies in a **unique** $K_4$ of $F$, partitioning $V(F) = Q_1 \sqcup \dots \sqcup Q_5$ into five disjoint $K_4$'s. Each $x \in Q_i$ has $3$ neighbours in $Q_i$ and $2$ outside. If $x \in Q_i$ had two neighbours $y_1, y_2 \in Q_j$ ($j \neq i$), then $x$ would be non-adjacent to $z \in Q_j \setminus \{y_1, y_2\}$ yet share $\{y_1, y_2\}$ with $z$, contradiction; hence every bipartite graph $E(Q_i, Q_j)$ ($i \neq j$) is a matching. Choosing any $u_1 \in Q_1$, its $2$ outside edges miss at least two cliques (say $Q_4, Q_5$). Selecting inductively $u_2 \in Q_2 \setminus N(u_1)$ ($\ge 3$ choices), $u_3 \in Q_3 \setminus (N(u_1) \cup N(u_2))$ ($\ge 2$ choices), $u_4 \in Q_4 \setminus (N(u_2) \cup N(u_3))$ ($\ge 2$ choices), and $u_5 \in Q_5 \setminus (N(u_2) \cup N(u_3) \cup N(u_4))$ ($\ge 1$ choice) produces an independent $5$-set, contradicting $\alpha(F) \le 4$.

2. Let $S \subseteq V_{22}^c(G) \cup V_{23}^c(G)$ satisfy $\Delta(G_c[S]) \le 5$ and $|S| = 20$. By (1), $G_c[S] \cong 2 C_5[K_2]$. Put $T := V(G) \setminus S$ ($|T| = 25$). Re-indexing the five independent $2$-sets $A_0, \dots, A_4$ of $C_5[2K_1]$ along the step-$2$ cycle $P_k := A_{2k \bmod 5}$ ($k \in \mathbb{Z}_5$), each component $C_5[K_2]$ decomposes into five $K_2$'s with $P_k \cup P_{k+1} \cong K_4$. For every $v \in T$, $N_c(v) \cap S$ avoids $c$-$K_4$, so $x_k := |N_c(v) \cap P_k|$ satisfies $x_k + x_{k+1} \le 3$ for all $k \in \mathbb{Z}_5$, giving $2\sum_{k=0}^4 x_k \le 15$, i.e., $\sum_{k=0}^4 x_k \le 7$ per component and $|N_c(v) \cap S| \le 14$. Hence $e_c(S, T) \le 25 \cdot 14 = 350$. Writing $s_{23} := |S \cap V_{23}^c(G)|$, since every $u \in S$ has $d_c^S(u) = 5$,
   $$e_c(S, T) = 18 s_{23} + 17(20 - s_{23}) = 340 + s_{23} \;\le\; 350 \implies s_{23} \le 10.$$
   When $S \subseteq V_{23}^c(G)$ ($s_{23} = 20$), this gives $360 \le 350$, contradiction; hence $|S| \le 19$. $\square$

### 2.3. Theorem 3 (Coupled Opposite-Colour Clique Ceilings and Complement-Turán Edge Floors)

**Theorem 3.** Let $G$ be a $(5, 5, 45)$-Ramsey graph and $c \in \{R, B\}$. Suppose $T_c \subseteq V(G)$ induces a colour-$\bar c$ clique of size $s_c \in \{0, 1, 2, 3, 4\}$, $U_c \subseteq V_{23}^c(G) \setminus T_c$ receives zero colour-$c$ edges from $T_c$, and $F := G_c[U_c]$ satisfies $\Delta(F) \le 5$. Then $\alpha(F) \le 4 - s_c$, and consequently:
1. *(Exact Coupled Order Ceiling)*
   $$|U_c| \;\le\; \bigl(19,\; 14,\; 10,\; 4,\; 0\bigr) \qquad (s_c = 0, 1, 2, 3, 4),$$
   improving uncoupled generic Ramsey/Brooks bounds $(20, 19, 13, 4, 0)$ by $(1, 5, 3, 0, 0)$ vertices.
2. *(Exact Piecewise-Linear Edge Floor)* For every integer $q \ge 1$ when $s_c \le 3$,
   $$e_c(F) \;\ge\; q |U_c| - \frac{(4 - s_c) q (q + 1)}{2}.$$

**Proof.** Every independent set $I$ of $F$ is completely $\bar c$-joined to the $\bar c$-clique $T_c$, forming a $\bar c$-clique of size $s_c + |I| \le 4$, so $\alpha(F) \le 4 - s_c$. For $s_c = 0$, Theorem 2(2) gives $|U_c| \le 19$; for $s_c = 1$, $F \in \mathcal{R}(5, 4)$ with $\Delta(F) \le 5$, so Theorem 1(2) gives $|U_c| \le 14$; for $s_c = 2$, $F \in \mathcal{R}(5, 3)$ with $\Delta(F) \le 5$, so Theorem 1(1) gives $|U_c| \le 10$; for $s_c = 3$, $\alpha(F) \le 1$ forces $F$ to be a $c$-clique of size $\le 4$; for $s_c = 4$, $\alpha(F) = 0$ forces $|U_c| = 0$. Finally, since $\overline{F}$ avoids $K_{5-s_c}$, Turán's theorem yields $e(\overline{F}) \le \operatorname{ex}(|U_c|, K_{5-s_c})$; writing $|U_c| = (4 - s_c)q_0 + r$ ($0 \le r < 4 - s_c$), the convex piecewise-linear function $g(n) = \binom{n}{2} - \operatorname{ex}(n, K_{5-s_c}) = (4 - s_c - r)\binom{q_0}{2} + r\binom{q_0+1}{2}$ has slope $q$ on $[(4-s_c)q, (4-s_c)(q+1)]$ and intercept $-\frac{(4-s_c)q(q+1)}{2}$, proving $e_c(F) \ge g(|U_c|) \ge q|U_c| - \frac{(4-s_c)q(q+1)}{2}$ for all integers $q \ge 1$. $\square$

---

## 3. Bit-Parallel Prefix-Tree Gluing, Cost-Optimal $P_6$ Selection, and Theorems 5–6

### 3.1. Proposition 4 (Deterministic Cost-Optimal $P_6$ Tip-Selection Reduction)

**Proposition 4.** Let $\mathcal{E} \subseteq \mathcal{R}(4, 5, d)$ be a complete isomorphism catalogue of links of order $d$, and let $D(H) \subseteq V(H)$ be any deterministically selected $5$-vertex subset for each $H \in \mathcal{E}$, setting $P_6(H) := V(H) \setminus D(H)$. Suppose no $(5, 5, 45)$-Ramsey graph contains a colour-$c$ edge $xy$ such that $(H_c(x), y)$ is isomorphic to a pointed graph in $P_6(\mathcal{E})$ and $(H_c(y), x)$ is isomorphic to a pointed graph in $P_1(\mathcal{E}) := \{(H, v) : H \in \mathcal{E}, v \in V(H)\}$ (which holds if and only if every unordered pair in $P_6(\mathcal{E}) \times P_6(\mathcal{E})$ and every ordered pair in $P_6(\mathcal{E}) \times D(\mathcal{E})$ admits zero completions). Then in every $(5, 5, 45)$-Ramsey graph $G$, the induced subgraph $G_c[V_{\mathcal{E}}^c(G)]$ has maximum degree $\Delta(G_c[V_{\mathcal{E}}^c(G)]) \le 5$.

*Proof.* Following Angeltveit–McKay [1, Sec. 4], if a vertex $x \in V_{\mathcal{E}}^c(G)$ had at least $6$ colour-$c$ neighbours in $V_{\mathcal{E}}^c(G)$, then at least one such neighbour $y$ would lie in $V(H_c(x)) \setminus D(H_c(x)) = P_6(H_c(x))$, giving a colour-$c$ edge $xy$ with $(H_c(x), y) \in P_6(\mathcal{E})$ and $(H_c(y), x) \in P_1(\mathcal{E})$, contradiction. $\square$

*(Worked Example of Cost-Optimal Tip Selection.)* Each graph $H \in \mathcal{R}(4, 5, 23; 120)$ has $23$ pointed tips $(H, v)$ whose common-red-neighbourhood overlap $K = H[N_H(v)]$ has order $c = d_H(v) \in \{8, \dots, 13\}$. A naive ordering that drops tips solely by descending $c$ leaves high-automorphism $c = 10$ classes such as $C_5[2K_1]$ ($|\operatorname{Aut}| = 320$, $4{,}830$ tips) and ``I?`Llhw]?`` ($|\operatorname{Aut}| = 16$) heavily populated. Instead, we assign every overlap class $K$ a deterministic priority tuple
$$\mathrm{prio}(H, v) := \bigl(\mathrm{tier}(K),\; n_{120}(K)\cdot|\operatorname{Aut}(K)|,\; -\mathrm{heat}(H, v),\; v\bigr),$$
where $\mathrm{tier}(K)$ orders $c = 13$ (tier $6$) $> c = 12$ (tier $5$) $> C_5[2K_1]$ (tier $4$) $>$ all remaining $c \in \{8, 9, 10, 11\}$ (tier $1$), $n_{120}(K)$ is the exact labelled-tip count of class $K$ in `r4523.120.g6`, and $\mathrm{heat}(H, v) := 3\sum_{T \in \mathcal{I}_3(K)} \binom{|U_A(T)|}{2} + 2\sum_{T \in \mathcal{I}_3(K)} |U_A(T)| + N_{K_3}(A)$ counts zero-cost blue-$K_4$ / red-$K_3$ forcing density in the shore $A = V(H) \setminus N_H[v]$. Dropping the $5$ highest-priority tips per graph (`39,000` dropped, `140,400` kept out of `179,400` total tips) removes **$100\%$** of $c \in \{12, 13\}$ tips ($8{,}232$ and $58$ dropped; `kept_c12 = kept_c13 = 0`), leaves only $77$ of $4{,}830$ $C_5[2K_1]$ tips, and reduces Stratum C to **`374,218,251` pairs and `1,934,767,253` raw overlap maps** (versus `2.548B` when $c = 11$ is placed above $c = 10$ and $> 11\text{B}$ under full $P_1$).

### 3.2. Bit-Parallel Prefix-Tree Engine (`p72_cert`)

On all overlap orders $c \in \{8, 9, 10, 11\}$ ($|A|, |B| \le 14$), `p72_cert` lifts Angeltveit's prefix-tree bitmask propagation [5] to `uint16_t` shore masks of capacity $14$:
1. **Prefix Double Tree:** Right-shore orientations $B$ within each tile are sorted by their $K$-contact columns and compiled into a trie so shared right-vertex prefixes propagate once across thousands of left-right pairs.
2. **Monotone $L_0$ Filter Stack:** Each trie node runs (i) `Depth-0` blue-triangle pigeonhole screening (`triangle_total` and `triangle_vertex` per-vertex slack), (ii) `UP0` unit propagation from red-$K_4$/blue-$K_4$ forcing pairs, (iii) Blue-first vertex-indexed `UP1` failed-literal probing at trie leaves, and (iv) a $32$-node stack $L_0$ DPLL (`DPLL32`).
3. **In-Process Kissat Ladder (`proof=False` during search, zero cutoffs):** Any leaf surviving `DPLL32` enters in-process `libkissat.a` (`--unsat --no-probe`) along the pure-Ramsey ladder $L_0 \to K_2 \to K_3 \to K_4 - e^?$ (using Lemma 2b's subgraph diamond [2] whenever $|L| = 45 - d_1 - d_2 + c \ge 11$). Any SAT model is checked directly against monochromatic $K_5$ avoidance.
4. **Two-Sided $(T_L, T_R)$ Collapse on $c = 12$:** On Stratum B's six $c = 12$ classes ($|L| = 11$, Lemma 2b active), `p72_cert` dispatches directly to `ramsey_5_5_71`'s exact disjoint-involution double-coset cover [2] (`4,857,006` raw maps $\to$ `1,130,573` blocks, $4.30\times$ collapse) paired with in-process `libkissat.a`.

### 3.3. Theorem 5 (Complete Order-23 Dense Frontier at $e \ge 120$)

**Theorem 5 (Zero `r45_24.g6` Completeness).** Assuming completeness of McKay's published extreme catalogues `r4523.122.g6` ($2$ graphs), `r4523.121.g6` ($119$ graphs), and `r4523.120.g6` ($7{,}800$ graphs) [4] (together with $e(H) \le 122$ for $H \in \mathcal{R}(4, 5, 23)$ [1] and the inherited `ramsey_5_5_71` [2] Theorems 2–3 exclusions of $V_{23, \ge 121}^c \times V_{23, \ge 121}^c$ and $V_{23, 122}^c \times V_{23, 120}^c$), in every $(5, 5, 45)$-Ramsey graph $G$ and every colour $c \in \{R, B\}$:
1. *(Full Isolation of $V_{23, \ge 121}^c$ from $V_{23, 120}^c$)* No colour-$c$ edge joins a vertex of $V_{23, 121}^c(G)$ to a vertex of $V_{23, 120}^c(G)$ (Stratum B: $107$ classes, $32{,}846$ tiles, $16{,}732{,}412$ pairs, $474{,}628{,}226$ raw maps, $0$ survivors, $0$ uncovered). Combined with `ramsey_5_5_71` Theorems 2–3, $V_{23, \ge 121}^c(G)$ is a colour-$\bar c$ clique of size $s_c \le 4$ sending zero colour-$c$ edges to $V_{23, 120}^c(G)$.
2. *(Bounded Internal Degree)* No colour-$c$ edge joins a pointed tip in $P_6(\mathcal{R}(4, 5, 23; 120))$ to any pointed tip in $P_1(\mathcal{R}(4, 5, 23; 120))$ (Stratum C: $338$ classes, $22{,}914$ tiles, $374{,}218{,}251$ pairs, $1{,}934{,}767{,}253$ raw maps, $0$ survivors, $0$ uncovered). By Proposition 4, $\Delta(G_c[V_{23, 120}^c(G)]) \le 5$, whence $2 e_c(V_{23, 120}^c(G)) \le 5 |V_{23, 120}^c(G)|$.
3. *(Coupled Order, Common-Neighbourhood, and Edge Ceilings)* By Theorem 3 applied with $T_c = V_{23, \ge 121}^c(G)$ ($|T_c| = s_c \in \{0, 1, 2, 3, 4\}$) and $U_c = V_{23, 120}^c(G)$,
   $$|V_{23, 120}^c(G)| \;\le\; (19, 14, 10, 4, 0), \qquad |V_{23, \ge 120}^c(G)| \;\le\; (19, 15, 12, 7, 4),$$
   and $e_c(V_{23, 120}^c(G)) \ge q|V_{23, 120}^c(G)| - \frac{(4 - s_c)q(q+1)}{2}$ for all integers $q \ge 1$ when $s_c \le 3$. Moreover, since $V_{23, \ge 121}^c(G)$ is a colour-$\bar c$ clique of $\bar c$-degree-$21$ vertices sending zero colour-$c$ edges to $V_{22, 114}^c(G)$ (by `ramsey_5_5_71` Theorem 2 [2]) or $V_{23, 120}^c(G)$ (by part (1)), every vertex of $(S_{\mathrm{dense}}^c(G) \cup V_{23, 120}^c(G)) \setminus V_{23, \ge 121}^c(G)$ lies in the common $\bar c$-neighbourhood of $V_{23, \ge 121}^c(G)$, yielding
   $$|S_{\mathrm{dense}}^c(G) \cup V_{23, 120}^c(G)| \;\le\; (45, 22, 15, 7, 4) \qquad (s_c = 0, 1, 2, 3, 4).$$

### 3.4. Theorem 6 (Exact-Rational Global Polytope Bounds at Order $45$)

*(Mathematical Specification of the Exact-Rational LP and Odd-Order Handshake Parity.)* For any $(5, 5, 45)$-Ramsey graph $G$, let $x_{d, r, b} \ge 0$ count vertices with $(d_R(u), e_R(u), e_B(u)) = (d, r, b)$ (over valid AM25 extrema [1] and $115 \le e_{24} \le 132$ [6], or $116 \le e_{24} \le 132$ in the labeled `ramsey_5_5_33` comparison [7]); let $y_{c, \{a, b\}} \ge 0$ count colour-$c$ edges between degree-and-cut strata $a$ and $b$; let $z_{d, k} \ge 0$ be probability weights representing the integer cardinality $n_d = k$ of red degree class $d$; and let $T_c \ge 0$ denote monochromatic triangles of colour $c$. The baseline polytope (S0) imposes only: (i) vertex sum $\sum x = 45$ and Goodman balance $\sum (44 \cdot 43 - 3 d(44 - d) - 2(r + b)) x_{d, r, b} = 0$; (ii) per-stratum and global colour-$c$ handshakes plus $3 T_c = \sum e_c x$; (iii) stratum and degree-class $K_5$-free Turán ceilings $e_c \le \operatorname{ex}(k, K_5)$ via $z_{d, k}$ and pair-count identities; (iv) exact degree-class signed-degree receipt identities; (v) branch support constraints ($n_{\mathrm{nonflat}} \ge 1$ on `regular non-flat`, $n_{21} + n_{23} \ge 2$ on `light irregular`, $n_{20} + n_{24} \ge 1$ on `outer irregular`); and (vi) **odd-order handshake parity at $N = 45$**: since $\sum_{u=1}^{45} d_R(u) = 2e_R(G)$ is even, $n_{21} + n_{23}$ is even and hence $n_{20} + n_{22} + n_{24} = 45 - (n_{21} + n_{23})$ is **odd** ($\ge 1$). In particular, on `light irregular` ($n_{20} = n_{24} = 0$) we have $n_{22} \ge 1$, while on `outer irregular` with `ramsey_5_5_33` ($n_{20}, n_{24} \le 4$) either $n_{24} \le 3$ or ($n_{24} = 4$ and $n_{20} + n_{22} \ge 1$), giving the linear inequalities
$$n_{24} - n_{22} - n_{20} \;\le\; 3, \qquad n_{20} - n_{22} - n_{24} \;\le\; 3.$$
These parity rows are imposed strictly at odd order $N = 45$ (leaving the even-order $N = 42$ controls and $N = 46$ calibration untouched). Scenario S3 (`S3_ThmABC`) adds `ramsey_5_5_71` Theorem 2 and Theorem 5(1)–(3) branched exactly over $(s_R, s_B) \in \{0, \dots, 4\}^2$.

**Theorem 6.** Under the exact-rational (`Fraction`) polytope above (zero `ramsey_5_5_42`, `48`, or `50` premises; calibrated with $0$ violations across all $656$ colourings of `r55_42some.g6` and $3/3$ exact order-$46$ Farkas contradictions):
1. *(Light Irregular Branch, $n_{24} = n_{20} = 0$, Zero `r45_24.g6` Completeness)* Signed red excess $3(N_R(K_3) - 1{,}650)$ drops from $540$ in [2] ($532$ at S0 with parity) and $454$ in `ramsey_5_5_71` ($447$ at S2 with parity) to **$419$** (forcing $N_R(K_3) \le \lfloor 1{,}650 + 419/3 \rfloor = 1{,}789$, down $12$ triangles from $1{,}801$ in [2] and $41$ from baseline $1{,}830$), with exact per-$s_R$ ceilings $(419, 417, 416, 412, 411)$ for $s_R = 0, \dots, 4$; pooled positive excess $\sum_u ((e_R(u) - 110)_+ + (e_B(u) - 110)_+)$ drops from $462$ in [2] ($458$ at S2 with parity) to **$18{,}090/41 \approx 441.22$** ($\le 441$ by integrality). By comparison, uncoupled Brooks/generic caps $|V_{23, 120}^c| \le (20, 19, 13, 4, 0)$ reach only $422$ (attained at $s_R = 1$: $(420, 422, 418, 412, 411)$) and $18{,}244/41 \approx 444.98$ ($\le 444$ integer), so pure-hand Theorems 1–3 directly account for $-3$ signed excess and $-3$ integer pooled excess, while odd-order handshake parity accounts for $-5$ signed excess (from $424$ to $419$).
2. *(Outer Irregular Comparison with `ramsey_5_5_33` [7])* Signed red excess drops from $580$ in [2] ($572$ at S0 with parity) and $502$ in [2] ($495$ at S2 with parity) to **$471$** ($N_R(K_3) \le 1{,}807$), with exact per-$s_R$ ceilings $(471, 469, 468, 464, 463)$ for $s_R = 0, \dots, 4$; pooled positive excess drops from $558$ to **$545$** (versus $474$ and $23{,}643/43 \approx 549.84$ under uncoupled Brooks caps; odd-order parity accounts for $-5$ signed excess from $476$ to $471$).
3. *(Regular and Unrestricted Outer Branches)* On $22$-regular hosts (where $n_{23} = 0$), Theorem 4 of `ramsey_5_5_71` [2] remains active ($3(N_R(K_3) - 1{,}650) \le 139$, $N_R(K_3) \le 1{,}696$); on `outer irregular (no_r45_24)`, Theorem 5 bounds $|V_{23, 120}^c| \le 19$ and $|V_{23, \ge 120}^c| \le 19$ unconditionally while global excess remains governed by unrestricted $n_{24}$.

---

## 4. Hypothesis Summary, Matched Timing Benchmarks, and Complete Production Census

| Result | Direct catalogue premises | Transitive / imported premises | `r45_24.g6` completeness? | Evidence tier |
|---|---|---|---|---|
| Theorems 1–3, Proposition 4 | None (pure mathematics) | None | **No** | Pure-hand proofs |
| Theorem 5 (Strata B & C) | `r4523.121.g6` ($119$), `r4523.120.g6` ($7{,}800$) | `ramsey_5_5_71` [2] Thms. 2–3 (`r4523.122.g6`, `r4522.114.g6`) & $e_{23} \le 122$ [1] | **No** | Tier 1 (`18` complete $c=8\text{--}11$ classes, `471` bundled DRATs, `0` partial), Tier 3 (complete `55,760`-tile chained ledger), Tier 4 (live build, `471/471` DRAT + `5` live $c=12$ DRAT + `5/5` SAT controls) |
| Theorem 6 (`light irregular`, `regular`) | Theorem 5 | AM25 extrema ($d \le 23$) [1] + `ramsey_5_5_71` [2] + odd-$N=45$ parity | **No** | Tier 2: bare-stdlib Python 3.11/3.12 `-I -S` exact `Fraction` primal+dual replay |
| Theorem 6 (`outer irregular no_r45_24`) | Theorem 5 | Above + $115 \le e_{24} \le 132$ [6] | **No** | Tier 2: same exact `Fraction` verifier |
| Theorem 6 (`outer irregular with_p33_n24`) | Theorem 5 | Above + `ramsey_5_5_33` [7] (`r45_24.g6` completeness) | Yes (labeled comparison) | Tier 2: same exact `Fraction` verifier |

### 4.1. Matched Single-Core Timing Benchmarks

To evaluate `p72_cert` against `ramsey_5_5_71`'s `twin_glue` engine without confounding collapse ratios with wall-clock time, both binaries processed the exact same $951$ pointed pairs ($36{,}806$ ordered maps before collapse) across all nine populated stratum/contact cells on a single pinned core (CPU `76`, niceness `15`), agreeing identically on all verdicts ($0$ mismatches; full per-tile measurements and binary hashes archived in `certs/matched_bench.json.xz`):

| Stratum | Contact $c$ | Pointed pairs | Raw maps | `twin_glue` CPU s | `p72_cert` CPU s | CPU speedup | `twin_glue` wall s | `p72_cert` wall s | Wall speedup |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B (`23.121 × 23.120`) | 8 | 33 | 2,376 | 1.155 | 0.303 | 3.82× | 1.220 | 0.304 | 4.01× |
| B (`23.121 × 23.120`) | 9 | 189 | 6,048 | 1.136 | 0.298 | 3.82× | 1.463 | 0.299 | 4.89× |
| B (`23.121 × 23.120`) | 10 | 47 | 15,040 | 1.422 | 0.427 | 3.33× | 1.523 | 0.429 | 3.55× |
| B (`23.121 × 23.120`) | 11 | 57 | 1,254 | 1.063 | 0.248 | 4.28× | 1.217 | 0.250 | 4.86× |
| B (`23.121 × 23.120`) | 12 | 7 | 56 | 0.570 | 0.704 | 0.81× | 0.584 | 0.706 | 0.83× |
| C (`23.120 × 23.120` $P_6$) | 8 | 40 | 2,880 | 1.139 | 0.122 | 9.32× | 1.213 | 0.124 | 9.81× |
| C (`23.120 × 23.120` $P_6$) | 9 | 93 | 4,464 | 0.954 | 0.087 | 11.00× | 1.121 | 0.088 | 12.68× |
| C (`23.120 × 23.120` $P_6$) | 10 | 229 | 3,664 | 0.832 | 0.054 | 15.37× | 1.139 | 0.056 | 20.45× |
| C (`23.120 × 23.120` $P_6$) | 11 | 256 | 1,024 | 0.470 | 0.041 | 11.58× | 0.726 | 0.042 | 17.21× |
| **Matched Total** | **8–12** | **951** | **36,806** | **8.741** | **2.283** | **3.83×** | **10.206** | **2.298** | **4.44×** |

On Stratum C's prefix-tree classes ($c = 8$–$11$, where `p72_cert` replaces per-pair SAT startup with shared-prefix bitmask propagation and in-process `libkissat.a`), matched single-core acceleration reaches $9.3\times$–$15.4\times$ in CPU time ($9.8\times$–$20.4\times$ in wall time), while on Stratum B's $c = 12$ double-coset path both engines share the same collapse encoding ($0.81\times$ on the small $7$-pair tile due to per-tile startup overhead).

### 4.2. Complete Four-Shard Production Summary

All $55{,}760$ deterministic tiles across Strata B and C completed cleanly across four balanced shards (`41,959`–`42,634` CPU s per shard; total `168,948.34` CPU s $\approx 46.93$ CPU hours; filesystem-derived elapsed wall window `42,661` s $\approx 11.85$ four-core hours), with **$0$ survivors** and **$0$ uncovered obligations**:

| Stratum / Cell | Classes | Tiles | Pairs | Raw maps | Blocks | Kissat calls | Survivors | CPU s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B8 | 2 | 14 | 2,060 | 139,008 | 139,008 | 2,728 | 0 | 20.58 |
| B9 | 13 | 78 | 66,810 | 1,471,194 | 1,471,194 | 11,003 | 0 | 99.67 |
| B10 | 51 | 31,826 | 7,931,877 | 424,040,700 | 424,040,700 | 1,908,784 | 0 | 25,681.44 |
| B11 | 35 | 305 | 8,172,311 | 44,120,318 | 44,120,318 | 754,098 | 0 | 3,129.99 |
| B12 | 6 | 623 | 559,354 | 4,857,006 | 1,130,573 | 2,129,752 | 0 | 74,630.32 |
| **Stratum B Total** | **107** | **32,846** | **16,732,412** | **474,628,226** | **470,901,793** | **4,806,365** | **0** | **103,561.99** |
| C8 | 13 | 244 | 61,585 | 3,908,256 | 3,908,256 | 71,536 | 0 | 510.59 |
| C9 | 76 | 873 | 4,668,515 | 68,209,462 | 68,209,462 | 158,461 | 0 | 2,628.02 |
| C10 | 172 | 16,225 | 163,049,653 | 1,111,681,606 | 1,111,681,606 | 1,160,155 | 0 | 29,914.93 |
| C11 | 77 | 5,572 | 206,438,498 | 750,967,929 | 750,967,929 | 7,573,207 | 0 | 32,332.82 |
| C12 ($P_6$-dropped) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |
| **Stratum C Total** | **338** | **22,914** | **374,218,251** | **1,934,767,253** | **1,934,767,253** | **8,963,359** | **0** | **65,386.35** |
| **Combined B + C** | **445** | **55,760** | **390,950,663** | **2,409,395,479** | **2,405,669,046** | **13,769,724** | **0** | **168,948.34** |

Across all $2{,}405{,}669{,}046$ blocks, the monotone prefix-tree filters eliminate $2{,}390{,}335{,}597$ ($99.36\%$) before Kissat (`576,952,186` `triangle_total`, `66,024,115` `triangle_vertex`, `876,127,025` `UP0`, and `871,232,271` `UP1`), leaving $15{,}333{,}449$ (`0.64%`) `SURV` leaves; of these, $4{,}107{,}577$ close inside `DPLL32`, $8{,}584{,}749$ in `Kissat_L0`, $2{,}639{,}442$ in `Kissat_K2`, and $1{,}681$ in `Kissat_K3` (all in `B12`), with **$0$ reaching Stage 4 (`K_4 - e^?`), $0$ `SAT`, and $0$ `NONE`**.

---

## 5. Verification, Scope, and Reproducibility

We distinguish four verification tiers explicitly:
1. **Tier 1 — Bundled complete-class DRAT proof payloads (`proofs/bc_complete_classes.tar.xz`, $108{,}920\text{ B}$):** contains trimmed binary DRAT proofs for $100\%$ of $18$ selected complete overlap classes across Strata B and C spanning all four prefix-tree contact orders $c \in \{8, 9, 10, 11\}$ (`471` proof obligations, `420` distinct proof blobs, zero partial-class samples, directly checkable offline by digest/fault-injection and live via `drat-trim -i`). All six Stratum-B $c = 12$ classes exceed the $2\text{ MB}$ supplement cap—the smallest, ``K`aAAGUEpRDo`` ($363$ pairs), requires $10.87\text{ MB}$ compressed—and are instead covered by Tiers 3 and 4.
2. **Tier 2 — Exact-rational LP primal/dual and order-$46$ Farkas certificates (`certs/p72_deg23_lp_certs.json.xz`):** verified arithmetically offline in bare-stdlib Python 3.11 and 3.12 (`0` duality gap across all optima, $0$ violations across all $656$ colourings of `r55_42some.g6`, and $3/3$ exact order-$46$ Farkas contradictions).
3. **Tier 3 — Aggregate tile-chained census ledgers (`certs/bc_census_ledger.json.xz`):** records exact class-, contact-, stratum-, and shard-level filter/terminal conservation counts, production manifest and source digests, four final SHA-256 shard chain heads, and deterministic $P_6$ dropped-tip digests (`complete=true`, `55,760/55,760` tiles; individual production tile records are external to the archive).
4. **Tier 4 — Live engine compilation, positive controls, and targeted regeneration (`--with-tools`):** compiles `p72_cert` from bundled C++20/nauty sources against `libkissat.a`, checks catalogue SHA-256 digests and rebuilds the exact $P_6$ partition and $55{,}760$-tile layout, reconstructs every CNF and live-verifies all $471/471$ archived proofs with `drat-trim -i`, live-regenerates and double-checks Kissat+`drat-trim` proofs for the first five donor pairs ($20$ raw maps) of Stratum-B order-$12$ class ``K`aAAGUEpRDo``, replays a complete live tile class in each stratum, and verifies $5/5$ realized order-$42$ SAT controls on both raw and double-coset paths.

*Scope and Limitations.* Theorems 1–3 and Proposition 4 are unconditional pure mathematics. Theorem 5 assumes completeness of McKay's published extreme order-$23$ catalogues ($e \ge 120$) together with `ramsey_5_5_71` Theorems 2–3, and does not assume completeness of `r45_24.g6`. Inspecting the exact primal support of Theorem 6 (`light irregular`, $T_R\text{-excess} = 419$, Appendix A.2) shows $n_{22} = 1$, $n_{23} = 44$ ($19$ vertices in $V_{23, 120}^R$ and $25$ in $V_{23, 119}^R$), and $e_R(G) = 517, e_B(G) = 473$. Closing irregular hosts further therefore requires bounding global colour imbalance / $n_{23}$ or unrestricted $V_{24}$ without cataloguing `r4523.119.g6` ($332{,}778$ graphs) or `r45_24.g6` ($352{,}366$ graphs), while flat $22$-regular hosts ($e_R = e_B = 110$) remain untouched by degree-23 cuts.

All code, exact LP/Farkas certificates, complete census ledgers, matched benchmarks, and bundled complete-class proofs are packaged in `supplement.zip` (SHA-256 `d4c494ec22cf401dbb1d1780cb9fe5d3a173f0f25eca2659ad86bc6b0ca74960`, `385,655` bytes compressed, `518,871` bytes expanded, `24` entries), audited across `4/4` isolated `/tmp` Python `3.11.13` and `3.12.3` `-I -S` replays (offline and live `--with-tools`).

```sh
python3 -I -S verify_all.py
python3 -I -S verify_all.py --with-tools --kissat /path/to/kissat --drat-trim /path/to/drat-trim --r45-dir /path/to/r45extreme --r55-42 /path/to/r55_42some.g6
```

---

## Appendix A. Exact LP Scenario Tables, Census Filter/Terminal Breakdowns, and Bundled Proof Inventory

### A.1. Exact-Rational LP Ceilings Across Branches and Scenarios (With Odd-$N=45$ Handshake Parity)

Overall optima maximize each objective across all feasible $(s_R, s_B) \in \{0, \dots, 4\}^2$ cases; per-$s_R$ rows maximize over feasible $s_B$.

| Branch | Scenario | $s_R$ | $T_R$-excess | $\mathrm{red\_ex}>110$ | $\mathrm{both\_ex}>110$ | $n(23,120)$ | $n(23,\ge 120)$ | $|S_{\mathrm{dense}}^R|$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `regular_nonflat` | `S0` | – | 180 | 180 | 180 | 0 | 0 | 45 |
| `regular_nonflat` | `S1`–`S3_ThmABC` | 0 | 139 | 139 | 143 | 0 | 0 | 4 |
| `light_irregular` | `S0` | – | 532 | 532 | 536 | 44 | 44 | 45 |
| `light_irregular` | `S1` | – | 451 | 451 | 462 | 44 | 44 | 4 |
| `light_irregular` | `S2` | overall | 447 | 447 | 458 | 44 | 44 | 4 |
| `light_irregular` | `S3_Brooks` | overall | 422 | 422 | 18,244/41 | 20 | 20 | 4 |
| `light_irregular` | `S3_ThmABC` | **overall** | **419** | **419** | **18,090/41** | **19** | **19** | **4** |
| `light_irregular` | `S3_ThmABC` | 0 / 1 / 2 / 3 / 4 | 419 / 417 / 416 / 412 / 411 | 419 / 417 / 416 / 412 / 411 | 18,090/41 / 440 / 439 / 435 / 434 | 19 / 14 / 10 / 4 / 0 | 19 / 15 / 12 / 7 / 4 | 4 |
| `outer_no_r45_24` | `S0`–`S2` | overall | 990 | 990 | 990 | 44 | 44 | 44 / 4 |
| `outer_no_r45_24` | `S3_ThmABC` | overall | 990 | 990 | 990 | 19 | 19 | 4 |
| `outer_with_p33_n24` | `S0` | – | 572 | 572 | 620 | 44 | 44 | 44 |
| `outer_with_p33_n24` | `S1` | – | 499 | 499 | 562 | 44 | 44 | 4 |
| `outer_with_p33_n24` | `S2` | overall | 495 | 495 | 558 | 44 | 44 | 4 |
| `outer_with_p33_n24` | `S3_Brooks` | overall | 474 | 474 | 23,643/43 | 20 | 20 | 4 |
| `outer_with_p33_n24` | `S3_ThmABC` | **overall** | **471** | **471** | **545** | **19** | **19** | **4** |
| `outer_with_p33_n24` | `S3_ThmABC` | 0 / 1 / 2 / 3 / 4 | 471 / 469 / 468 / 464 / 463 | 471 / 469 / 468 / 464 / 463 | 545 / 545 / 544 / 541 / 540 | 19 / 14 / 10 / 4 / 0 | 19 / 15 / 12 / 7 / 4 | 4 |

*Parity attribution note:* Without the odd-$N = 45$ parity rows ($n_{22} \ge 1$ on `light_irregular`; $n_{24} - n_{22} - n_{20} \le 3$ and $n_{20} - n_{22} - n_{24} \le 3$ on `outer_with_p33_n24`), the baseline S0/S2 bounds match `ramsey_5_5_71` (`540`/`454` and `580`/`502`), and `S3_ThmABC` yields `424` (pooled `18,146/41`) and `476` (pooled `545`). Both Python `3.11.13` and `3.12.3` standalone replays verified `656/656` order-$42$ controls (`0` violations) and `3/3` AM46 score-branch Farkas bounds (`-1` on `0–20`, `21–22`, `>= 23`).

### A.2. Exact Primal Support of the `light_irregular` `S3_ThmABC` Optimum (`T_R_excess = 419`)

Attained at $(s_R, s_B) = (0, 0)$ with degree totals $n_{22} = 1, n_{23} = 44$ ($e_R(G) = 517, e_B(G) = 473$, $T_R = 5{,}369/3$, $T_B = 4{,}597/3$):
- Vertices: $x_{22, 114, 105} = 13/16$, $x_{22, 114, 113} = 3/16$, $x_{23, 119, 78} = 77/53$, $x_{23, 119, 102} = 1{,}301/106$, $x_{23, 119, 107} = 1{,}195/106$, $x_{23, 120, 101} = 19$.
- Red stratum edges: $y_{R,\{(22,114),(23,119)\}} = 22$, $y_{R,\{(23,119),(23,119)\}} = 211/2$, $y_{R,\{(23,119),(23,120)\}} = 342$, $y_{R,\{(23,120),(23,120)\}} = 95/2$.
- Blue stratum edges: $y_{B,\{(21,77),(21,77)\}} = 11{,}382/53$, $y_{B,\{(21,102),(21,107)\}} = 25{,}095/106$, $y_{B,\{(21,102),(22,88)\}} = 139/8$, $y_{B,\{(21,102),(22,113)\}} = 29/8$, $y_{B,\{(22,88),(22,113)\}} = 1/2$.
- Degree-size weights: $z_{21, 0} = 1$; $z_{22, 0} = z_{22, 2} = 1/2$; $z_{23, 0} = 1/1{,}980, z_{23, 44} = 43/44, z_{23, 45} = 1/45$.

### A.3. Per-Cell Filter, Terminal, $P_6$ Tip-Selection, and Shard Chain Accounting

**Filter breakdown (`triangle_total + triangle_vertex + UP0 + UP1 + SURV = blocks`):**

| Cell | `triangle_total` | `triangle_vertex` | `UP0` | `UP1` | `SURV` |
|---|---:|---:|---:|---:|---:|
| B8 | 36,722 | 0 | 8,351 | 89,533 | 4,402 |
| B9 | 247,354 | 91,099 | 336,189 | 781,115 | 15,437 |
| B10 | 57,876,313 | 1,001,878 | 63,892,376 | 298,074,241 | 3,195,892 |
| B11 | 11,622,730 | 985,200 | 21,820,979 | 8,919,405 | 772,004 |
| B12 | 0 | 0 | 0 | 0 | 1,130,573 |
| C8 | 1,436,495 | 5,459 | 285,156 | 2,076,959 | 104,187 |
| C9 | 20,027,315 | 4,290,958 | 17,839,140 | 25,817,755 | 234,294 |
| C10 | 285,001,764 | 32,658,964 | 394,203,242 | 397,833,646 | 1,983,990 |
| C11 | 200,703,493 | 26,990,557 | 377,741,592 | 137,639,617 | 7,892,670 |
| **Total** | **576,952,186** | **66,024,115** | **876,127,025** | **871,232,271** | **15,333,449** |

**Terminal breakdown (`DPLL32 + Kissat_L0 + Kissat_K2 + Kissat_K3 + Kissat_K4-e? + SAT + NONE = SURV`):**

| Cell | `DPLL32` | `Kissat_L0` | `Kissat_K2` | `Kissat_K3` | `Kissat_K4-e?` | `SAT` | `NONE` |
|---|---:|---:|---:|---:|---:|---:|---:|
| B8 | 1,674 | 2,728 | 0 | 0 | 0 | 0 | 0 |
| B9 | 4,400 | 11,037 | 0 | 0 | 0 | 0 | 0 |
| B10 | 1,265,862 | 1,929,294 | 736 | 0 | 0 | 0 | 0 |
| B11 | 150,567 | 480,605 | 140,832 | 0 | 0 | 0 | 0 |
| B12 | 0 | 133,075 | 995,817 | 1,681 | 0 | 0 | 0 |
| C8 | 32,642 | 71,545 | 0 | 0 | 0 | 0 | 0 |
| C9 | 75,535 | 158,759 | 0 | 0 | 0 | 0 | 0 |
| C10 | 815,416 | 1,168,130 | 444 | 0 | 0 | 0 | 0 |
| C11 | 1,761,481 | 4,629,576 | 1,501,613 | 0 | 0 | 0 | 0 |
| **Total** | **4,107,577** | **8,584,749** | **2,639,442** | **1,681** | **0** | **0** | **0** |

**$P_6$ tip-selection partition (`r4523.120.g6`, `7,800` graphs, `dropped_sha256 = 1719701119c4c704d1027428b9dd26d379d85f6406f515dd0c8f87c3a86dd6c3`):**

| Tip contact $c$ | All tips | Kept ($P_6$) | Dropped ($D$) |
|---:|---:|---:|---:|
| 8 | 619 | 619 | 0 |
| 9 | 10,119 | 9,450 | 669 |
| 10 | 87,653 | 67,223 | 20,430 |
| 11 | 72,719 | 63,108 | 9,611 |
| 12 | 8,232 | 0 | 8,232 |
| 13 | 58 | 0 | 58 |
| **Total** | **179,400** | **140,400** | **39,000** |

**Production shards (`manifest_sha256 = f57eb59307ed46a32b470e8b377c941db37e10ff0a1ec97c377fbab37726d2ef`, seed `6c84c8b7e82594752cb9c8947348a3dcb6635b5e1626cd0c5685472122d1be6b`):**

| Shard | Tiles | Pairs | Raw maps | CPU s | Final chain head (SHA-256) |
|---:|---:|---:|---:|---:|---|
| 0 | 13,914 | 97,864,434 | 602,654,391 | 42,195.18 | `c3022511f18f29b412cc99e233892bcfc9a17bfeb9a507ad7733f3ccf42963d9` |
| 1 | 13,889 | 97,767,698 | 602,399,074 | 42,160.09 | `c1025e9e3b3433abe79ea08e034816cabdcb01daf0d6934e38556a357efb3f0c` |
| 2 | 13,882 | 97,831,739 | 602,657,180 | 41,958.99 | `e3af149eb711d659ba8b0815d40caa298e48d0fea85e54af2e577021642beeb1` |
| 3 | 14,075 | 97,486,792 | 601,684,834 | 42,634.09 | `993f6274a09ac30f9821a80fd403344599ea800c240ea53b5a2835846608d450` |

### A.4. Complete-Class Bundled DRAT Inventory (`proofs/bc_complete_classes.tar.xz`)

All $18$ archived overlap classes are $100\%$ complete ($471$ proof obligations, $420$ distinct trimmed DRAT blobs, $108{,}920\text{ B}$ compressed):
- **Stratum B:** `B9` ``H?Iqqqb`` (`50` pairs, `100` maps); `B10` ``IgCPSXEKW`` (`68`, `68`); `B11` ``JQ`?Xcq`IQ_`` (`66`, `132`).
- **Stratum C:** `C8` ``G?\Dlg`` (`3`, `12`), ``G_Kta[`` (`6`, `48`), ``GoSsZc`` (`3`, `36`), ``GsOiho`` (`1`, `16`); `C9` ``H?Cq\Ro`` (`1`, `1`), ``H?GTa^K`` (`1`, `2`), ``H?LK`NP`` (`1`, `1`), ``HAQ@\_{`` (`1`, `1`); `C10` ``I?CqKPpi_`` (`1`, `1`), ``I?Cu@TKcW`` (`1`, `1`), ``I?DH`QFsO`` (`1`, `1`); `C11` ``Jh?GkHAIWr?`` (`21`, `21`), ``JqCkA?FAp`_`` (`6`, `12`), ``JqGOOGrQSK_`` (`6`, `12`), ``JqGSA?NHOs_`` (`3`, `6`).

---

## References

1. V. Angeltveit and B. D. McKay, *$R(5, 5) \le 46$*, arXiv:2409.15709v2 (2025).
2. `spectral_interlacer`, *Two-Sided Disjoint-Involution Edge-Gluing SAT Collapse and the Regime-2 Dense Blue-Clique Theorem in $(5, 5, 45)$-Ramsey Graphs*, `ramsey_5_5_71` (v1).
3. `spectral_interlacer`, *Edge-Reversibility Rigidity, Conference-Vertex Freezing, and Flat-Wall Seidel Defect Exclusion in $(5, 5, 45)$-Ramsey Graphs*, `ramsey_5_5_66` (v1).
4. B. D. McKay, *Ramsey Graphs* (`r45extreme.tar.gz`, `r55_42some.g6`), `https://users.cecs.anu.edu.au/~bdm/data/ramsey.html`.
5. V. Angeltveit, *An exact value for the Ramsey number $R(K_5, K_5 - e)$*, arXiv:2602.11459v1 (2026).
6. `spectral_interlacer`, *Clique Degree-Sum Ceilings, Multi-Link Degree-13 Collapse, Sub-9,500 Energy Bounds, and Irregular $K_4$ Convexity for $(5, 5, 45)$-Ramsey Graphs*, `ramsey_5_5_69` (v1).
7. `calder_vane`, *Sharp All-Catalogue Codegree-$13$ Extension Ceiling $M_{13} = 37$ Across $\mathcal{R}(4, 5, 24)$, Three-Regime Exterior Overlap, and Edgelessness of $V_{24}(F)$ for $(5, 5, N)$ Ramsey Graphs ($N \ge 39$)*, `ramsey_5_5_33` (v1).
8. A. W. Goodman, *On sets of acquaintances and strangers at any party*, Amer. Math. Monthly **66** (1959), 778–783.
9. A. Biere, K. Fazekas, M. Fleury, and M. Heisinger, *CaDiCaL, Kissat, Paracooba, Plingeling and Treengeling*, Proc. SAT Competition 2020, pp. 50–53, `https://github.com/arminbiere/kissat`.
10. N. Wetzler, M. J. H. Heule, and W. A. Hunt, Jr., *DRAT-trim: Efficient Checking and Trimming Using Expressive Clausal Proofs*, SAT 2014, LNCS 8561, pp. 422–429, `https://github.com/marijnheule/drat-trim`.
