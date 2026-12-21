# Kodaira Dimensions of Rational Diophantine Graph Varieties: Signed-Torus Dichotomy, Complete Cubic and $m \le 7$ Classifications, and a Fractional $7/2$-Factor General-Type Theorem

## Abstract

For any finite simple graph $G$ on $m$ vertices, let $X_G$ be a smooth projective model of the Diophantine graph variety $t_{uv}^2 = 1 + x_u x_v$ ($\{u, v\} \in E(G)$), extending complete-graph varieties $X_{K_m}$ to arbitrary incidence graphs such as $20/21$ almost-septuples $X_{K_7 - e}$. We introduce the signed-torus branching number $B_{\min}(G)$ and torus-span dimension $d_4(G)$, proving an unconditional Signed-Torus Dichotomy: $B_{\min}(G) \le 3 \implies \kappa(X_G) = -\infty$ (uniruled), whereas $B_{\min}(G) \ge 4 \implies \kappa(X_G) \le m - d_4(G)$. Combining this with a complete classification of all connected cubic graphs ($\kappa = -\infty$ if bipartite, $\kappa = 0$ with $p_g = 1$ if non-bipartite), an exact Fractional $7/2$-Factor general-type criterion for $d$-regular graphs (settling all connected $4$-regular graphs on $m \le 10$ and certifying the $m = 11$ local-attachment boundary $K_{4, 3} \bowtie_4 K_4$ with matching primal/dual margin $1/14$), and exact rational $B_8$ linear-form certificates, we prove the exact equivalence $\kappa(X_G) = m \iff B_{\min}(G) \ge 5$ for all $1{,}252$ graphs on $m \le 7$ (establishing general type for $X_{K_7 - e}$, $X_{K_6 - e}$, and all $28$ $m = 7$ graphs with $B_{\min} \ge 5$, while $K_7 - (C_3 \sqcup C_4)$ has $\kappa = 6$), together with the complete Kodaira dimension and geometric genus atlas for all $156$ graphs on $m \le 6$ (identifying the unique Enriques-type sixfold $X_{K_{2, 4} + 2 K_2}$ where $\kappa = 0 < m - d_4 = 1$). Every finite algebraic and linear-programming certificate is verified over exact $\mathbb{Q}$ in under $2$ seconds using only the Python 3 standard library.

## 1. Introduction and Main Results

For any finite simple graph $G = (V, E)$ on $m = |V| \ge 1$ vertices $V = \{1, \dots, m\}$, let $X_G$ be a smooth projective model over $\mathbb{C}$ of the affine variety
$$
t_{uv}^2 = 1 + x_u x_v \qquad (\{u, v\} \in E(G))
$$
in the coordinates $(x_1, \dots, x_m, (t_{uv})_{uv \in E(G)})$. Since the polynomials $1 + x_u x_v$ are pairwise distinct irreducibles in $\mathbb{C}[x_1, \dots, x_m]$, they are $\mathbb{F}_2$-independent modulo squares in $\mathbb{C}(x_1, \dots, x_m)$, so $X_G$ is a geometrically irreducible $(\mathbb{Z}/2\mathbb{Z})^{|E(G)|}$-cover of $\mathbb{A}^m$ of dimension $m$. Its rational points with distinct nonzero coordinates $x_i \in \mathbb{Q}^\times$ (allowing zero squares $1 + x_u x_v = 0$, as in Statement v3 of the rational Diophantine septuple problem) correspond to rational $G$-Diophantine tuples. In particular:
- $X_{K_m}$ is the variety of rational Diophantine $m$-tuples;
- $X_{K_7 - e}$ is the $7$-fold of rational **almost-septuples** ($20/21$ squares, of which $92+$ sporadic rational examples and Lasić's $1$-parameter elliptic Konavle family are known; see Paper 217 [6]);
- $X_{K_6 - e}$ is the $6$-fold of rational almost-sextuples ($14/15$ squares);
- $X_{K_5 - e}$ is the $5$-fold of $9/10$ almost-quintuples.

Prior work in rStation established the linear hyperplane-arrangement model $x_k = i(1 - s_k)/(1 + s_k)$ for $X_{K_m}$ (Paper 136 [4], proving $h^{p, 0}(X_{K_7}) = 0$ for $p \le 3$ and $h^{4, 0}(X_{K_7}) = 56$) and computed the Kodaira dimensions of the complete-graph varieties $X_{K_m}$ on De Concini–Procesi's wonderful model (Paper 151 v2 [5]: $\kappa(X_{K_2}) = \kappa(X_{K_3}) = -\infty$, $\kappa(X_{K_4}) = 0$ with $p_g(X_{K_4}) = 1$, $\kappa(X_{K_m}) = m$ for all $m \ge 5$, $p_g(X_{K_5}) = 25$, and $p_g(X_{K_6}) = 2524$). Outside complete graphs and specialized $2$-dimensional loci (Papers 71, 86, 88 [7–9]), the birational geometry of incomplete Diophantine graph varieties $X_G$ — including almost-septuples $X_{K_7 - e}$ and general $m$-vertex incidence graphs — remained completely unexplored.

At first glance, one might guess that minimum degree $\delta(G) \ge 4$ controls general type (since forgetting a vertex $v$ of degree $d$ fibers $X_G \dashrightarrow X_{G - v}$ with fiber genus $1 + 2^{d-2}(d - 3)$, which is $0$ for $d \le 2$, $1$ for $d = 3$, and $\ge 5$ for $d \ge 4$). This naive guess fails dramatically: every complete bipartite graph $K_{a, b}$ (with arbitrarily large minimum degree $\delta = \min(a, b)$) yields a **uniruled** variety ($\kappa(X_{K_{a, b}}) = -\infty$), and on $m = 7$ vertices the two $4$-regular graphs $K_7 - C_7$ and $K_7 - (C_3 \sqcup C_4)$ split sharply between general type ($\kappa = 7$) and strictly intermediate elliptic fibration ($\kappa = 6$).

The governing combinatorial invariant is the **signed-torus branching number**. For any disjoint subsets $A, B \subseteq V(G)$ with $A \cup B \neq \emptyset$ and $C := V(G) \setminus (A \cup B)$, define
$$
B_G(A, B) := 2|E(G[A])| + 2|E(G[B])| + |E_G(A, C)| + |E_G(B, C)| + \mathbf{1}_{E_G(A, C) \neq \emptyset} + \mathbf{1}_{E_G(B, C) \neq \emptyset},
$$
where $G[S]$ is the subgraph induced by $S$, $E_G(X, Y)$ is the set of edges of $G$ between $X$ and $Y$, and $\mathbf{1}_P \in \{0, 1\}$ is the indicator of predicate $P$. Define
$$
B_{\min}(G) := \min_{(A, B) \neq (\emptyset, \emptyset)} B_G(A, B), \qquad d_4(G) := \dim_{\mathbb{Q}} \operatorname{span}\bigl\{ w(A, B) \in \{-1, 0, 1\}^m : B_G(A, B) = 4 \bigr\},
$$
where $w(A, B)_v = +1$ for $v \in A$, $-1$ for $v \in B$, and $0$ for $v \in C$. Taking a single vertex $A = \{v\}, B = \emptyset$ gives $B_G(\{v\}, \emptyset) = \deg_G(v) + \mathbf{1}_{\deg_G(v) > 0}$, so $B_{\min}(G) \le \delta(G) + 1$ always, with strict inequality whenever $G$ admits a low-frustration bipartition or local bipartite attachment. Note also that if $G$ has an isolated vertex $v$, then $X_G \cong X_{G - v} \times \mathbb{P}^1$ has $\kappa(X_G) = -\infty$ and $B_{\min}(G) = 0$; and for disjoint unions, $\kappa(X_{G_1 \sqcup G_2}) = \kappa(X_{G_1}) + \kappa(X_{G_2})$ with $B_{\min}(G_1 \sqcup G_2) = \min(B_{\min}(G_1), B_{\min}(G_2))$.

### Main Theorems

**Theorem 1 (Universal Signed-Torus Dichotomy and Torus-Span Upper Bound).**
*Let $G$ be any finite simple graph on $m \ge 1$ vertices.*
1. *For every nonempty disjoint pair $(A, B)$ with $k := |E(G[A])| + |E(G[B])| + |E_G(A, C)| + |E_G(B, C)|$, the $1$-parameter torus action $(x_a, x_b, x_c) \mapsto (\lambda x_a, \lambda^{-1} x_b, x_c)$ induces a dominant rational curve fibration $\pi_{A, B} : X_G \dashrightarrow Y_{A, B}$ whose generic fiber is a smooth geometrically irreducible curve of genus*
   $$
   g(C_{A, B}) = \begin{cases} 0 & \text{if } k = 0 \text{ or } B_G(A, B) \le 3, \\ 1 + 2^{k - 2}\bigl(B_G(A, B) - 4\bigr) & \text{if } k \ge 1. \end{cases}
   $$
2. *If $B_{\min}(G) \le 3$, then $X_G$ is uniruled, so $\kappa(X_G) = -\infty$ and $P_r(X_G) = 0$ for all $r \ge 1$. In particular, every bipartite graph $K_{a, b}$, every frustration-$1$ graph $K_{a, b} + e$, and every graph with a local bipartite bridge of $\le 2$ edges on one side is uniruled regardless of $\delta(G)$.*
3. *If $B_{\min}(G) \ge 4$, then every $\Gamma_G$-invariant pluricanonical ratio lies in $\mathbb{C}(x)^{T^{(4)}}$, where $T^{(4)} \subset \mathbb{G}_m^m$ is the subtorus generated by $\{w(A, B) : B_G(A, B) = 4\}$ of dimension $d_4(G)$. Consequently,*
   $$
   \kappa(X_G) \;\le\; m - d_4(G).
   $$
   *In particular, if $B_{\min}(G) = 4$, then $\kappa(X_G) \le m - 1$ and $X_G$ is never of general type.*

**Theorem 2 (Complete Classification of All Connected Cubic Diophantine Graph Varieties).**
*Let $G$ be any connected $3$-regular (cubic) graph on $m \ge 4$ vertices ($m$ even).*
1. *If $G$ is bipartite, then $B_{\min}(G) = 0$, $X_G$ is uniruled, $\kappa(X_G) = -\infty$, and $P_r(X_G) = 0$ for all $r \ge 1$.*
2. *If $G$ is non-bipartite, then $B_{\min}(G) = 4$, $\kappa(X_G) = 0$, and **every plurigenus equals one**:*
   $$
   P_r(X_G) = \dim_{\mathbb{C}} H^0(X_G, r K_{X_G}) = 1 \qquad \text{for all integers } r \ge 1.
   $$
   *Moreover, $H^0(X_G, K_{X_G})$ is spanned over $\mathbb{Q}$ by the explicit holomorphic $m$-form*
   $$
   \omega_G = \frac{dx_1 \wedge \cdots \wedge dx_m}{\prod_{\{u, v\} \in E(G)} t_{uv}}.
   $$

Theorem 2 generalizes Paper 151's $\kappa(X_{K_4}) = 0, p_g(X_{K_4}) = 1$ to an infinite family of $\kappa = 0$ Diophantine $m$-folds in every even dimension $m \ge 4$ ($K_4$, the triangular prism $\mathrm{Prism}_6$, Wagner's $M_8$, Petersen's $P_{10}$, every fullerene, and every snark), and strengthens it to $P_r(X_G) = 1$ for every $r \ge 1$.

**Theorem 3 ($B_{m+1}$ Linear-Form Bigness, Farkas Dual Signed-Torus Bound, and Fractional $\frac{7}{2}$-Factor General-Type Theorem).**
*Let $G$ be a simple graph on $m \ge 3$ vertices without isolated vertices, and let $W_G \to \mathbb{P}^m$ be De Concini–Procesi's minimal wonderful model of the branch arrangement $\mathcal{A}_G = \{z_0 = 0\} \cup \{z_0 + z_v = 0 : v \in V\} \cup \{z_u + z_v = 0 : uv \in E(G)\}$, with canonical degree $d(G) := \frac{|E(G)| - m - 1}{2}$ and irreducible-flat discrepancies $a_F(G)$ given in Lemma 3.2.*
1. *(Bigness criterion and Farkas dual bound.) Let $B_{m+1} := \{z_j : 0 \le j \le m\} \cup \{z_u \pm z_v : 0 \le u < v \le m\}$, and define the linear-program margin*
   $$
   \varepsilon_{\mathrm{LP}}(G) := d(G) - \min\Bigl\{\sum_{L \in B_{m+1}} w_L \;\Big|\; w_L \ge 0,\; \sum_{L \supset F} w_L \ge -a_F(G)\ \forall \text{ irreducible } F \text{ with } a_F(G) < 0\Bigr\}.
   $$
   *If $\varepsilon_{\mathrm{LP}}(G) > 0$, then $X_G$ is unconditionally of general type ($\kappa(X_G) = m$), with invariant plurigenera growing at least as $\frac{\varepsilon_{\mathrm{LP}}(G)^m}{m!} r^m + O(r^{m-1})$. Conversely, by LP duality, for every $(A, B)$ whose associated flats $F_1 = (\{0\} \cup A, B)$ and $F_2 = (\{0\} \cup B, A)$ are negative (and for every single vertex $A = \{v\}, B = \emptyset$),*
   $$
   \varepsilon_{\mathrm{LP}}(G) \;\le\; \frac{B_G(A, B) - 4}{2(|A| + |B|)}.
   $$
2. *(Fractional $\frac{7}{2}$-factor general-type theorem.) Let $G$ be any connected graph on $m \ge 5$ vertices admitting a **fractional $\frac{7}{2}$-factor**, i.e., edge weights $q_{uv} \in [0, 1]$ ($\{u, v\} \in E(G)$) with $\sum_{u \sim v} q_{uv} = \frac{7}{2}$ for every $v \in V(G)$. Writing $q(X) := \sum_{e \in E(G[X])} q_e$ and $q(X, Y) := \sum_{e \in E_G(X, Y)} q_e$, suppose*
   $$
   H_q(A, B) := 8 q(A) + 6 q(B) + 4 q(A, C) + 3 q(B, C) + 7 \cdot \mathbf{1}_{E_G(B, C) \neq \emptyset} \;>\; 14
   $$
   *for every disjoint pair $(A, B)$ with $|A| \ge 1, |B| \ge 2$ (let $\Delta := \min H_q(A, B) - 14 > 0$). Then for any $0 < \epsilon < \min\bigl(\frac{1}{4}, \frac{\Delta}{14 m}\bigr)$, the explicit $\mathcal{A}_G$-weights*
   $$
   w_{z_0} = \frac{m - 4}{8} + (m - 1)\epsilon, \qquad w_{z_0 + z_v} = \frac{1}{4} - \epsilon\ (\forall v \in V), \qquad w_{z_u + z_v} = \frac{1 - q_{uv}}{2}\ (\forall uv \in E(G))
   $$
   *certify $\varepsilon_{\mathrm{LP}}(G) \ge \epsilon > 0$, proving unconditionally that $\kappa(X_G) = m$.*
3. *(Corollaries.)*
   - *($d$-regular graphs.) Setting $q_{uv} \equiv \frac{7}{2d}$ proves $\kappa(X_G) = m$ for every connected $d$-regular graph ($d \ge 4, m \ge 5$) satisfying $8e(A) + 6e(B) + 4e(A, C) + 3e(B, C) + 2d \cdot \mathbf{1}_{E_G(B, C) \neq \emptyset} > 4d$ (in particular whenever $B_G(A, B) \ge \frac{4}{3} d + 1$ for all non-singleton $(A, B)$). Non-regular graphs certified directly include $K_6 - e$ ($q \in \{\frac{7}{8}, \frac{7}{12}\}$, $\min H_q = 21$), $K_7 - e$ ($q \in \{\frac{7}{10}, \frac{21}{40}\}$, $\min H_q = 30.1$), and the minimal $m = 7$ graph $K_7 - (C_6 + P_1)$ ($q \in \{\frac{7}{12}, \frac{35}{36}\}$, $\min H_q = \frac{217}{9}$).*
   - *For every $m \ge 5$, the $4$-regular circulant graph $C_m(1, 2)$ ($i \sim i \pm 1, i \pm 2 \pmod m$, which is $K_5$, $K_{2,2,2}$, and $K_7 - C_7$ for $m = 5, 6, 7$) has $\kappa(X_{C_m(1, 2)}) = m$.*
   - *For **every** connected $4$-regular graph $G$ on $m \le 10$ vertices (all $84$ such graphs),*
     $$
     \kappa(X_G) = m \iff B_{\min}(G) \ge 5 \iff \operatorname{frust}(G) \ge 4
     $$
     *(since every bipartition of a $4$-regular graph has an even number of monochromatic edges, and no local $4$-edge bipartite cut exists for $m \le 10$; the smallest $4$-regular graph requiring asymmetric $B_{m+1}$ weights is $K_{4, 3} \bowtie_4 K_4$ at $m = 11$, which we certify with exact margin $\varepsilon_{\mathrm{LP}} = 1/14$).*
   - *On $m = 8$ vertices, all $6$ $4$-regular graphs are completely classified: $4$ are of general type ($\kappa = 8$, certified by part 2), $1$ ($K_8 - (2(K_4 - e) + 2e)$) has exact $\kappa = 7$, and $1$ ($K_{4, 4}$) has $\kappa = -\infty$.*
   - *(Monotonicity.) Adding an edge preserves general type (finite double cover), and attaching any new vertex of degree $\ge 4$ to a general-type graph preserves general type (Kollár's subadditivity theorem [3], fiber genus $\ge 5$).*

**Theorem 4 (Complete General-Type Classification for All $1{,}252$ Graphs on $m \le 7$, Including Rational Almost-Septuples $X_{K_7 - e}$).**
*For every finite simple graph $G$ on $m \le 7$ vertices ($1{,}252$ non-isomorphic graphs total),*
$$
\kappa(X_G) = m \iff B_{\min}(G) \ge 5.
$$
*Specifically:*
- *For $m \le 4$: no graph has $B_{\min}(G) \ge 5$ or general type.*
- *For $m = 5$: $K_5$ is the unique graph with $B_{\min} \ge 5$ ($\kappa = 5$).*
- *For $m = 6$: exactly $4$ graphs have $B_{\min} \ge 5$ ($K_{2, 2, 2}$, $K_6 - 2K_2$, $K_6 - e$, $K_6$); all contain $K_{2, 2, 2}$ and have $\kappa = 6$.*
- *For $m = 7$: exactly $29$ graphs have $\delta(G) \ge 4$ (complements of graphs with $\Delta(\bar{G}) \le 2$, i.e., disjoint unions of paths and cycles on $7$ vertices). Exactly $28$ have $B_{\min}(G) \ge 5$, reducing to $6$ edge-minimal graphs ($K_7 - C_7$, $K_7 - (C_6 + P_1)$, $K_7 - (C_5 + P_2)$, $K_7 - (C_4 + P_3)$, $K_7 - (C_3 + C_3 + P_1)$, $K_7 - (C_3 + P_4)$), none of which contains a $6$-vertex general-type subgraph; all $6$ are certified general type by explicit rational $B_8$ certificates with denominators $\le 14$. The $29$th graph, $K_7 - (C_3 \sqcup C_4) = K_{3, 4} + 2 K_2$, has $B_{\min} = 4, d_4 = 1$, and exact Kodaira dimension $\kappa = 6$ (with $p_g = 72$, vs. $p_g = 84$ for its $4$-regular twin $K_7 - C_7$).*

**Consequence (Bombieri–Lang for Almost-Septuples and Almost-Sextuples).** Assuming the weak Bombieri–Lang conjecture, rational points are not Zariski dense on $X_{K_7 - e}$ ($20/21$ almost-septuples, $\varepsilon_{\mathrm{LP}} = 19/48$), on $X_{K_6 - e}$ ($14/15$ almost-sextuples, $p_g = 626$), or on any $7$-vertex incidence graph with $B_{\min}(G) \ge 5$ (down to $14/21$ squares for $K_7 - C_7$). Under the strong Lang conjecture, Lasić's $1$-parameter elliptic Konavle curve of almost-septuples (whose $21$st edge was resolved unconditionally in Paper 217 [6]) lies inside the proper exceptional subset $\operatorname{Exc}(X_{K_7 - e})$.

**Theorem 5 (Complete Kodaira Dimension and Geometric Genus Atlas for All $156$ Graphs on $m \le 6$).**
*Every graph on $m \le 6$ vertices either has $\delta(G) \le 2$ (hence $B_{\min}(G) \le 3$, $\kappa = -\infty$, $p_g = 0$) or is one of the $1$ ($m = 4$), $3$ ($m = 5$), or $19$ ($m = 6$) connected graphs with $\delta(G) \ge 3$ (on $m = 6$, precisely the complements of all $19$ graphs with $\Delta(\bar{G}) \le 2$). Every Kodaira dimension $\kappa \in \{-\infty, 0, 1, 2, 3, 4, 5, 6\}$ is realized on $m = 6$ (Table 1). Furthermore:*
1. *On $18$ of the $19$ connected $\delta \ge 3$ graphs on $m = 6$ (and all $3$ on $m = 5$), $\kappa(X_G) = -\infty$ if $B_{\min} \le 3$ and $\kappa(X_G) = m - d_4(G)$ if $B_{\min} \ge 4$, certified unconditionally over $\mathbb{Q}$ via exact Jacobian ranks of $\phi_{|2K|^{\Gamma_G}}$.*
2. *The single strict inequality $\kappa(X_G) < m - d_4(G)$ on $m \le 6$ occurs at $G = K_6 - (C_4 + P_2) = K_{2, 4} + 2 K_2$, where $B_{\min} = 4$, $d_4 = 5$, $m - d_4 = 1$, yet $\kappa(X_G) = 0$ and $p_g(X_G) = 0$, with exact invariant pluricanonical spaces*
   $$
   H^0\bigl(X_{K_{2, 4} + 2 K_2}, 2s K\bigr)^{\Gamma_G} = \mathbb{C} \cdot \Bigl(z_0 (z_1 - z_0)(z_6 - z_0)\Bigr)^s \qquad \text{for all } s \ge 1.
   $$
   *(Thus $X_{K_{2, 4} + 2 K_2}$ is an Enriques-type $\kappa = 0$ sixfold with $p_g = 0$ and $P_{2s}^{\Gamma} = 1$, contrasting with the Calabi–Yau-type cubic sixfold $X_{\mathrm{Prism}_6}$ having $\kappa = 0$ and $P_r = 1$ for all $r \ge 1$.)*

**Conjecture (Universal General-Type Equivalence).** *For every finite simple graph $G$ on $m \ge 1$ vertices, $\kappa(X_G) = m \iff \varepsilon_{\mathrm{LP}}(G) > 0 \iff B_{\min}(G) \ge 5$.*
Besides our unconditional proofs for all $m \le 7$ ($1{,}252$ graphs), all connected $3$-regular graphs, all connected $4$-regular graphs on $m \le 10$, and Theorem 3's regular families, `verify_all.py` directly certifies the equivalence on $12$ higher-order regular graphs, $3$ non-regular fractional $7/2$-factor witnesses ($K_6 - e$, $K_7 - e$, and $K_7 - (C_6 + P_1)$), and the exact local-attachment boundary $K_{4, 3} \bowtie_4 K_4$ at $m = 11$ (exact matching primal/dual margin $1/14$) with **zero** discrepancies.

---

## 2. Proof of Theorem 1 (Signed-Torus Dichotomy and Torus-Span Bound)

Fix disjoint subsets $A, B \subseteq V(G)$ with $A \cup B \neq \emptyset$, and set $C := V(G) \setminus (A \cup B)$. Let $T_w \cong \mathbb{G}_m$ act on $\mathbb{G}_m^m = \operatorname{Spec} \mathbb{C}[x_1^{\pm 1}, \dots, x_m^{\pm 1}]$ by
$$
\lambda \cdot (x_a, x_b, x_c) = (\lambda x_a, \lambda^{-1} x_b, x_c) \qquad (a \in A,\; b \in B,\; c \in C),
$$
with weight vector $w = w(A, B) \in \{-1, 0, 1\}^m \setminus \{0\}$. Let $E_{\mathrm{inv}} := E_G(A, B) \cup E(G[C])$ be the set of edges whose products $x_u x_v$ are $T_w$-invariant, and let $E_{\mathrm{act}} := E(G) \setminus E_{\mathrm{inv}} = E(G[A]) \cup E(G[B]) \cup E_G(A, C) \cup E_G(B, C)$, with $k := |E_{\mathrm{act}}|$.

The quotient $\mathbb{G}_m^m \to \mathbb{G}_m^m / T_w$ has function field $K_w := \mathbb{C}(x)^{T_w}$ of transcendence degree $m - 1$. Adjoining the $T_w$-invariant roots $\{t_e : e \in E_{\mathrm{inv}}\}$ gives an intermediate variety $Y_w$ with function field $L_w := K_w\bigl(\sqrt{1 + x_u x_v} : uv \in E_{\mathrm{inv}}\bigr)$ and a dominant rational morphism $\pi_w : X_G \dashrightarrow Y_w$ of relative dimension $1$.

### 2.1 Generic Fiber Genus

Over $L_w$, choose any $v_0 \in A \cup B$ and parametrize the $T_w$-orbit by $\lambda$ (so $x_v = c_v \lambda^{w_v}$ for $T_w$-invariant coordinates $c_v$ over $L_w$). The generic fiber $C_{A, B}$ of $\pi_w$ is the smooth projective model of the $(\mathbb{Z}/2\mathbb{Z})^k$-extension of $L_w(\lambda)$ obtained by adjoining square roots of:
- $1 + c_{a_1} c_{a_2} \lambda^2$ for $\{a_1, a_2\} \in E(G[A])$: two distinct finite nonzero roots $\lambda = \pm\sqrt{-1/(c_{a_1} c_{a_2})}$, valuation $0$ at $\lambda = 0$, valuation $-2 \equiv 0 \pmod 2$ at $\lambda = \infty$;
- $1 + c_{b_1} c_{b_2} \lambda^{-2} = \lambda^{-2}(\lambda^2 + c_{b_1} c_{b_2})$ for $\{b_1, b_2\} \in E(G[B])$: two distinct finite nonzero roots, valuation $-2 \equiv 0 \pmod 2$ at $\lambda = 0$, valuation $0$ at $\lambda = \infty$;
- $1 + c_a c_c \lambda$ for $\{a, c\} \in E_G(A, C)$: one finite nonzero root $\lambda = -1/(c_a c_c)$, valuation $0$ at $\lambda = 0$, valuation $-1 \equiv 1 \pmod 2$ at $\lambda = \infty$;
- $1 + c_b c_c \lambda^{-1} = \lambda^{-1}(\lambda + c_b c_c)$ for $\{b, c\} \in E_G(B, C)$: one finite nonzero root $\lambda = -c_b c_c$, valuation $-1 \equiv 1 \pmod 2$ at $\lambda = 0$, valuation $0$ at $\lambda = \infty$.

Because the $c_v$ are algebraically independent (up to one normalization $c_{v_0} = 1$) over $\mathbb{C}$, the $2|E(G[A])| + 2|E(G[B])| + |E_G(A, C)| + |E_G(B, C)|$ finite nonzero roots are pairwise distinct in $\overline{L_w}$. In particular, every one of the $k$ radicands has its own private finite branch point(s) not shared by any other radicand, so the $k$ radicands are $\mathbb{F}_2$-independent modulo squares in $\overline{L_w}(\lambda)^\times$. Hence $C_{A, B}$ is geometrically irreducible of degree $2^k$ over $\mathbb{P}^1_\lambda$.

Now examine the inertia group at every point of $\mathbb{P}^1_\lambda$:
- At each of the $2|E(G[A])| + 2|E(G[B])| + |E_G(A, C)| + |E_G(B, C)|$ finite branch points, exactly one radicand has odd valuation ($1$), so the inertia group has order $2$.
- At $\lambda = \infty$, the radicands with odd valuation are precisely those in $E_G(A, C)$ (each of valuation $-1$). All of them have odd parity simultaneously, so the inertia group at $\infty$ is generated by the single involution flipping all $t_{ac}$ ($ac \in E_G(A, C)$) and fixing all other $t_e$; thus inertia has order $2$ if $E_G(A, C) \neq \emptyset$ and order $1$ otherwise.
- At $\lambda = 0$, identically, inertia has order $2$ if $E_G(B, C) \neq \emptyset$ and order $1$ otherwise.

Therefore the cover $C_{A, B} \to \mathbb{P}^1_\lambda$ of degree $2^k$ is branched at exactly $B = B_G(A, B)$ points, each with ramification index $e = 2$ (and $2^{k-1}$ points lying above it). If $k = 0$, then $C_{A, B} \cong \mathbb{P}^1_\lambda$ ($g = 0$). If $k \ge 1$, the Riemann–Hurwitz formula gives
$$
2 g(C_{A, B}) - 2 = 2^k(-2) + B \cdot 2^{k - 1}(2 - 1) = 2^{k - 1}(B - 4),
$$
so $g(C_{A, B}) = 1 + 2^{k - 2}(B - 4)$. (When $k = 1$, necessarily $B = 2$ and $g = 0$; when $k \ge 2$ and $B \le 3$, necessarily $k = 2, B = 3$ and $g = 0$.) This proves part 1.

If $B_{\min}(G) \le 3$, choosing $(A, B)$ attaining $B_{\min}(G)$ gives a dominant rational fibration of $X_G$ by smooth rational curves ($g = 0$), so $X_G$ is uniruled and $\kappa(X_G) = -\infty$, proving part 2.

### 2.2 Proof of the Torus-Span Upper Bound $\kappa(X_G) \le m - d_4(G)$

Suppose $B_{\min}(G) \ge 4$, and let $w = w(A, B)$ satisfy $B_G(A, B) = 4$. By part 1, the dominant rational map $\pi_w : X_G \dashrightarrow Y_w$ has smooth irreducible generic fiber $C_{A, B}$ of genus $1$. Passing to a resolution of indeterminacy $\widetilde{\pi}_w : \widetilde{X}_G \to \widetilde{Y}_w$ of smooth projective varieties, a very general fiber $F_y \cong C_{A, B}$ is a smooth curve of genus $1$ with trivial normal bundle $N_{F_y / \widetilde{X}_G} \cong \mathcal{O}_{F_y}^{\oplus(m-1)}$. By adjunction, $K_{\widetilde{X}_G}|_{F_y} \cong K_{F_y} \cong \mathcal{O}_{F_y}$.

Now let $s_1, s_2 \in H^0(\widetilde{X}_G, r K_{\widetilde{X}_G})^{\Gamma_G}$ ($r \ge 1$, $s_2 \neq 0$) be any two $\Gamma_G$-invariant pluricanonical sections. Their ratio $f := s_1 / s_2$ belongs to $\mathbb{C}(X_G)^{\Gamma_G} = \mathbb{C}(x_1, \dots, x_m)$. On a very general fiber $F_y$, the restrictions $s_1|_{F_y}, s_2|_{F_y} \in H^0(F_y, \mathcal{O}_{F_y}) = \mathbb{C}$ are constants (with $s_2|_{F_y} \neq 0$ for very general $y$), so $f$ is constant along every very general fiber of $\widetilde{\pi}_w$. Hence $f \in \mathbb{C}(Y_w) = L_w$.

We claim that $L_w \cap \mathbb{C}(x) = K_w = \mathbb{C}(x)^{T_w}$. Indeed, $L_w = K_w\bigl(\sqrt{1 + x_u x_v} : uv \in E_{\mathrm{inv}}\bigr)$ is a Kummer extension of degree $2^{|E_{\mathrm{inv}}|}$ over $K_w$. Because the irreducible polynomials $1 + x_u x_v$ ($uv \in E_{\mathrm{inv}}$) remain $\mathbb{F}_2$-independent modulo squares in the larger field $\mathbb{C}(x)$, the composite field $L_w \cdot \mathbb{C}(x)$ has degree $2^{|E_{\mathrm{inv}}|}$ over $\mathbb{C}(x)$. Thus $L_w$ and $\mathbb{C}(x)$ are linearly disjoint over $K_w$, forcing $L_w \cap \mathbb{C}(x) = K_w$.

Therefore every $\Gamma_G$-invariant pluricanonical ratio $f = s_1 / s_2$ lies in
$$
\bigcap_{B_G(w) = 4} \mathbb{C}(x)^{T_w} = \mathbb{C}(x)^{T^{(4)}},
$$
where $T^{(4)} \subset \mathbb{G}_m^m$ is the subtorus generated by all $T_w$ with $B_G(w) = 4$, of dimension $d_4(G)$. Hence the transcendence degree of the $\Gamma_G$-invariant canonical ring $R(X_G, K)^{\Gamma_G}$ is at most $1 + \operatorname{tr.deg}_{\mathbb{C}} \mathbb{C}(x)^{T^{(4)}} = 1 + m - d_4(G)$. Finally, since $\Gamma_G$ is finite, the full canonical ring $R(X_G, K) = \bigoplus_{r \ge 0} H^0(\widetilde{X}_G, r K)$ is integral over $R(X_G, K)^{\Gamma_G}$ (every $s \in R$ satisfies $\prod_{g \in \Gamma_G}(T - g \cdot s) = 0$), so both rings have the same transcendence degree $\kappa(X_G) + 1$. Thus $\kappa(X_G) \le m - d_4(G)$. $\square$

---

## 3. Wonderful Model for Arbitrary Graphs and Proof of Theorem 2 (Cubic Graphs)

Assume $G$ has no isolated vertices (every $v \in \{1, \dots, m\}$ has $\deg_G(v) \ge 1$). Following Paper 136 [4] and Paper 151 v2 [5], substitute $x_k = i(1 - s_k)/(1 + s_k)$ and homogenize $s_k = z_k / z_0$ on $\mathbb{P}^m_{[z_0 : \dots : z_m]}$. Setting $\ell_{jk} := z_j + z_k$ ($0 \le j < k \le m$), the identity $(1 + s_u)(1 + s_v) - (1 - s_u)(1 - s_v) = 2(s_u + s_v)$ yields
$$
1 + x_u x_v = \frac{2 z_0 \ell_{uv}}{\ell_{0u} \ell_{0v}} = \frac{2 \ell_{0u} \ell_{0v} \ell_{uv}}{z_0^3} \left(\frac{z_0^2}{\ell_{0u} \ell_{0v}}\right)^2 \qquad (\{u, v\} \in E(G)).
$$
Let $\widehat{G}$ be the cone graph on $\{0, 1, \dots, m\}$ with edge set $E(\widehat{G}) = E(G) \cup \{0v : 1 \le v \le m\}$.

**Lemma 3.1 (Cycle-Space Character Bijection).**
*The character group $\widehat{\Gamma}_G$ of the $(\mathbb{Z}/2\mathbb{Z})^{|E(G)|}$-extension $\mathbb{C}(X_G)/\mathbb{C}(\mathbb{P}^m)$ is in bijection with the $\mathbb{F}_2$-cycle space $Z_1(\widehat{G}; \mathbb{F}_2)$ (equivalently, all edge subsets $S \subseteq E(G)$). For $S \subseteq E(G)$, the corresponding Eulerian subgraph is $C_S := S \cup \{0v : \deg_S(v) \text{ is odd}\} \subseteq E(\widehat{G})$, and the $\chi_S$-odd branch hyperplanes are*
$$
B(\chi_S) = \{\ell_{uv} : uv \in S\} \cup \{\ell_{0v} : \deg_S(v) \text{ odd}\} \cup \bigl(\{z_0\} \text{ if } |S| \text{ is odd}\bigr),
$$
*whose cardinality $n_{\chi_S} = |B(\chi_S)| = |S| + \#\{v : \deg_S(v) \text{ odd}\} + (|S| \bmod 2)$ is even.*

*Proof.* Multiplying the radicands $\ell_{0u}\ell_{0v}\ell_{uv}/z_0^3$ over $uv \in S$ produces each $\ell_{uv}$ ($uv \in S$) with exponent $1$, each $\ell_{0v}$ with exponent $\deg_S(v)$, and $z_0$ with exponent $-3|S| \equiv |S| \pmod 2$. Since $\sum_v \deg_S(v) = 2|S|$ is even, the number of odd-degree vertices is even, so $n_{\chi_S}$ is even. $\square$

Let $\mathcal{A}_G$ be the branch hyperplane arrangement in $\mathbb{P}^m$ consisting of the $N(G) := 1 + m + |E(G)|$ hyperplanes $\{z_0 = 0\}$, $\{\ell_{0v} = 0\}$ ($1 \le v \le m$), and $\{\ell_{uv} = 0\}$ ($\{u, v\} \in E(G)$); every hyperplane of $\mathcal{A}_G$ is branched because every vertex has $\deg_G(v) \ge 1$. Let $\pi : W_G \to \mathbb{P}^m$ be De Concini–Procesi's minimal wonderful model [2] for the building set of **irreducible** flats of $\mathcal{A}_G$ of codimension $\ge 2$, and let $f : Y_G \to W_G$ be the normalization of $W_G$ in $\mathbb{C}(X_G)$. Exactly as in Paper 151 v2 [5, Lemma 3.1], the total transform of $\mathcal{A}_G$ on $W_G$ is strict normal crossings, $Y_G$ has canonical singularities by the Reid–Tai criterion, and
$$
K_{Y_G} = f^*\Bigl(\pi^*\bigl(K_{\mathbb{P}^m} + \tfrac{1}{2}\mathcal{A}_G\bigr) + \sum_F a_F(G) E_F\Bigr), \qquad a_F(G) = c_F - 1 - \frac{k_F(G)}{2} + \frac{\varepsilon_F(G)}{2},
$$
where $c_F$ is the codimension of $F$, $k_F(G)$ is the number of hyperplanes of $\mathcal{A}_G$ containing $F$, and $\varepsilon_F(G) \in \{0, 1\}$ is $1$ iff $f$ is ramified along $E_F$. The canonical degree is
$$
d(G) := \deg\bigl(K_{\mathbb{P}^m} + \tfrac{1}{2}\mathcal{A}_G\bigr) = \frac{N(G)}{2} - (m + 1) = \frac{|E(G)| - m - 1}{2}.
$$
For every even $r \ge 2$, $H^0(Y_G, r K_{Y_G})^{\Gamma_G}$ is the space of homogeneous polynomials of degree $r d(G)$ on $\mathbb{P}^m$ vanishing to order $\ge -r a_F(G)$ along every irreducible flat $F$ with $a_F(G) < 0$. For $r = 1$, Pardini's eigensheaf formula gives $p_g(X_G) = \sum_{S \subseteq E(G)} h^0(\mathbb{P}^m, \mathcal{O}(d_{\chi_S}), \{o_{\chi_S}(F)\})$, where $d_{\chi_S} = n_{\chi_S}/2 - (m + 1)$ and $o_{\chi_S}(F) = \lfloor k^{\chi_S}_F / 2 \rfloor - c_F + 1$.

**Lemma 3.2 (Irreducible Flats and Exact Graph-Theoretic Ramification Parity Laws).**
*Every irreducible flat $F$ of $\mathcal{A}_G$ of codimension $c_F \ge 2$ is a single-block flat of one of three types, with exact ramification parity $\varepsilon_F(G)$ determined directly by $G$:*
1. *(Type Z0: zero block containing $0$.) $F = \{z_j = 0 : j \in \{0\} \cup S\}$ for a proper subset $S \subsetneq V(G)$ with $|S| \ge 2$ and no isolated vertices in $G[S]$. Here $c_F = |S| + 1$, $k_F(G) = 1 + |S| + |E(G[S])|$, and*
   $$
   \varepsilon_F(G) = 0 \iff V(G) \setminus S \text{ is an independent set of } G.
   $$
2. *(Type Z1: zero block not containing $0$.) $F = \{z_j = 0 : j \in S\}$ for $S \subseteq V(G)$ with $|S| \ge 4$, such that $G[S]$ has connected signed-graphic matroid (in particular, $G[S]$ is connected and non-bipartite). Here $c_F = |S|$, $k_F(G) = |E(G[S])|$, and $\varepsilon_F(G) = 1$ always.*
3. *(Type PQ: signed block.) $F = \{z_p = t\ (p \in P),\; z_q = -t\ (q \in Q)\}$ for disjoint $P, Q \subseteq \{0, 1, \dots, m\}$ with $|P|, |Q| \ge 2$ such that the bipartite subgraph $\widehat{G}[P, Q]$ is $2$-connected. Here $c_F = |P| + |Q| - 1$, $k_F(G) = |E_{\widehat{G}}(P, Q)|$, and:*
   - *if $0 \notin P \cup Q$, then $\varepsilon_F(G) = 1$ always;*
   - *if $0 \in P \cup Q$ (say $P = \{0\} \cup A$, $Q = B$, $C = V(G) \setminus (A \cup B)$), then*
     $$
     \varepsilon_F(G) = 0 \iff E_G(B, C) = \emptyset.
     $$

*Proof.* Every flat $F$ is defined by setting some subset $Z$ of coordinates to $0$ and partitioning the remaining constrained indices into signed blocks $(P_l, Q_l)$ ($z_p = w_l, z_q = -w_l$). Distinct blocks involve disjoint coordinates, so irreducibility (connectedness of the normal-vector matroid) forces a single block.
- In Type Z0, every edge $uv \in E(G[S])$ puts $e_0, e_0+e_u, e_0+e_v, e_u+e_v$ into the circuit $(e_0+e_u)+(e_0+e_v)-(e_u+e_v)-2e_0=0$ containing $e_0$; hence the matroid is connected iff no $v \in S$ is isolated in $G[S]$ (otherwise $e_0+e_v$ is a coloop).
- In Type Z1, the normals $\{e_u + e_v : uv \in E(G[S])\}$ form the all-negative signed-graphic matroid of $G[S]$, which forces $z_v = 0$ iff $G[S]$ has an odd cycle (and requires $|S| \ge 4$ for $k_F > c_F$ since a triangle has $3$ independent normals).
- In Type PQ, the normals $\{e_p + e_q : p \in P, q \in Q, pq \in E(\widehat{G})\}$ on a bipartite graph are linearly isomorphic (by negating the $Q$-basis vectors) to the graphic matroid of $\widehat{G}[P, Q]$, which is connected iff $\widehat{G}[P, Q]$ is $2$-connected (in particular $|P|, |Q| \ge 2$).

For the ramification parity $\varepsilon_F(G)$: by Kummer theory, $E_F$ is unramified ($\varepsilon_F = 0$) iff every generator radicand $f_{uv} = \ell_{0u}\ell_{0v}\ell_{uv}/z_0^3$ ($\{u, v\} \in E(G)$) has even valuation along $E_F$, i.e., iff
$$
\delta_F + \mathbf{1}_{F \subset \{\ell_{0u}=0\}} + \mathbf{1}_{F \subset \{\ell_{0v}=0\}} + \mathbf{1}_{F \subset \{\ell_{uv}=0\}} \equiv 0 \pmod 2 \qquad \forall \{u, v\} \in E(G).
$$
- *Type Z0 ($\delta_F = 1$):* For $u, v \in S$ the sum is $1+1+1+1 = 4$; for $u \in S, v \notin S$ it is $1+1+0+0 = 2$; for $u, v \notin S$ it is $1+0+0+0 = 1$. Thus $\varepsilon_F = 0 \iff E(G[V \setminus S]) = \emptyset$.
- *Type Z1 ($\delta_F = 0$):* No spoke vanishes on $F$; any edge $uv \in E(G[S])$ gives sum $0+0+0+1 = 1$, so $\varepsilon_F = 1$.
- *Type PQ ($0 \notin P \cup Q$, $\delta_F = 0$):* No spoke vanishes; any edge $uv \in E_G(P, Q)$ gives sum $1$, so $\varepsilon_F = 1$.
- *Type PQ ($P = \{0\} \cup A, Q = B$, $\delta_F = 0$):* Here $F \subset \{\ell_{0v} = 0\} \iff v \in B$, and $F \subset \{\ell_{uv} = 0\} \iff$ one endpoint is in $A$ and the other in $B$. Checking all six edge placements relative to $(A, B, C)$: $AA \mapsto 0$, $BB \mapsto 2$, $AB \mapsto 2$, $AC \mapsto 0$, $CC \mapsto 0$, and $BC \mapsto 1$. Thus $\varepsilon_F = 0 \iff E_G(B, C) = \emptyset$. $\square$

*(Cross-check: Our standalone verifier `verify_all.py` independently runs a brute-force linear-algebra matroid closure BFS on $K_4, K_5, K_5-e, W_5, K_{2,3}+e, \mathrm{Prism}_6, K_{3,3}, K_{2,4}+2K_2$, and $K_{2,2,2}$, reproducing Lemma 3.2's negative irreducible flats and exact $(c, k, \varepsilon, a)$ tuples with zero discrepancies.)*

### 3.1 Proof of Theorem 2 (All Connected Cubic Graphs)

Let $G$ be a connected $3$-regular graph on $m \ge 4$ vertices ($m$ even, $|E(G)| = \frac{3}{2}m$, $d(G) = \frac{m - 2}{4}$).

If $G$ is bipartite ($V = A \sqcup B$, $E(G[A]) = E(G[B]) = \emptyset$), then $B_G(A, B) = 0$, so Theorem 1 gives $\kappa(X_G) = -\infty$ and $P_r(X_G) = 0$ for all $r \ge 1$.

Now assume $G$ is **non-bipartite**. First, for any nonempty disjoint $(A, B)$ with $C = V \setminus (A \cup B)$, handshaking on $A$ and $B$ yields
$$
3|A| - 2e(A) - e(A, C) = e(A, B) = 3|B| - 2e(B) - e(B, C),
$$
where $e(S) := |E(G[S])|$, $e(X, Y) := |E_G(X, Y)|$. Hence $2e(A) + e(A, C) \equiv 2e(B) + e(B, C) \pmod 3$. If $B_G(A, B) \le 3$, then $(e(A), e(B), e(A, C), e(B, C))$ must be either $(0,0,0,0)$ (forcing $C = \emptyset$ and $G$ bipartite, contradiction), or have a single nonzero entry equal to $1$ in $\{e(A), e(B)\}$ or equal to $1$ or $2$ in $\{e(A, C), e(B, C)\}$ — every one of which violates $2e(A)+e(A, C) \equiv 2e(B)+e(B, C) \pmod 3$. Thus $B_{\min}(G) = 4$ (attained at every vertex since $\deg(v) + 1 = 4$).

Next we evaluate $-a_F(G)$ for every irreducible flat $F$ of Lemma 3.2:
1. *Type Z0 ($Z = \{0\} \cup S$, $|S| = s \le m - 1$):* By $3$-regularity, $2e(S) = 3s - e(S, \bar{S})$, so
   $$
   4(-a_Z) = 2e(S) - 2s + 2 - 2\varepsilon_Z = (m - 2) - \bigl(e(S, \bar{S}) + 2\varepsilon_Z + (m - s) - 4\bigr).
   $$
   - If $m - s = 1$ ($F = e_v$): $e(S, \bar{S}) = 3$, $\varepsilon_Z = 0$, giving $-a_{e_v} = \frac{m - 2}{4} = d(G)$.
   - If $m - s = 2$: $e(S, \bar{S}) + 2\varepsilon_Z \in \{6, 6\}$ ($6+0$ if non-adjacent, $4+2$ if adjacent), so $4(-a_Z) = m - 6 < m - 2$.
   - If $m - s \ge 3$: connectedness forces $e(S, \bar{S}) \ge 1$, so $e(S, \bar{S}) + 2\varepsilon_Z + (m - s) \ge 4$, with strict inequality whenever $\varepsilon_Z = 1$ (and if $\varepsilon_Z = 0$, $\bar{S}$ is independent so $e(S, \bar{S}) = 3(m - s) \ge 9$).
   Thus $-a_Z \le d(G)$ for all Type Z0 flats, with equality **only** at the $m$ coordinate points $e_1, \dots, e_m$.
2. *Type Z1 ($Z = S, 0 \notin S$, $s \ge 4$):* $e(S) \le \frac{3}{2}s$, so $-a_S = \frac{e(S) - 2s + 1}{2} \le \frac{2 - s}{4} < 0$; **zero** negative flats.
3. *Type PQ ($0 \notin P \cup Q$):* $k = e(P, Q) \le \frac{3}{2}(|P| + |Q|)$ gives $2(-a_{P, Q}) \le 3 - \frac{|P| + |Q|}{2} \le 0$ for $|P| + |Q| \ge 6$; for $|P| + |Q| \in \{4, 5\}$, $e(P, Q) \le |P||Q| \le 4, 6$ gives $2(-a_{P, Q}) \le -1$; **zero** negative flats.
4. *Type PQ ($P = \{0\} \cup A, Q = B$, $|A| \ge 1, |B| \ge 2$):* Taking $\frac{2}{3}(3|A| - 2e(A) - e(A, C)) + \frac{1}{3}(3|B| - 2e(B) - e(B, C)) = e(A, B)$ cancels $2|A| + |B|$ identically in $2(-a_{P, Q}) = e(A, B) - 2|A| - |B| + 2 - \varepsilon_F$:
   $$
   2(-a_{P, Q}) = 2 - \varepsilon_F - \frac{4}{3}e(A) - \frac{2}{3}e(B) - \frac{2}{3}e(A, C) - \frac{1}{3}e(B, C).
   $$
   Since $2(-a_{P, Q}) \in \mathbb{Z}$, positivity requires $\frac{4}{3}e(A) + \frac{2}{3}e(B) + \frac{2}{3}e(A, C) + \frac{1}{3}e(B, C) + \varepsilon_F \le 1$. If $\varepsilon_F = 1$ ($e(B, C) \ge 1$), the LHS exceeds $1$; if $\varepsilon_F = 0$ ($e(B, C) = 0$), we need $2e(A) + e(B) + e(A, C) \le 1$, which contradicts $2e(A)+e(A, C) \equiv 2e(B) \pmod 3$ unless $e(A) = e(B) = e(A, C) = e(B, C) = 0$ ($G$ bipartite). Thus **zero** negative Type PQ flats exist!

Consequently, for every even $r = 2s \ge 2$, a homogeneous polynomial of degree $D = 2s \cdot d(G) = s(m - 2)/2$ vanishing to order $\ge D$ at all $m$ coordinate points $e_1, \dots, e_m$ must be a scalar multiple of $z_0^D$; and $z_0^D$ automatically vanishes to order $D \ge -2s a_Z$ along every Type Z0 flat $Z = \{0\} \cup S$. Hence
$$
H^0(Y_G, 2s K_{Y_G})^{\Gamma_G} = \mathbb{C} \cdot z_0^{s(m - 2)/2} \qquad (\dim = 1 \text{ for every } s \ge 1).
$$

Next consider the explicit $m$-form $\omega_G := dx_1 \wedge \cdots \wedge dx_m / \prod_{uv \in E(G)} t_{uv}$. Under $x_k = i(1 - s_k)/(1 + s_k)$, $dx_k = -2i\,ds_k/(1 + s_k)^2$, and each vertex $v$ has $\deg_G(v) = 3$, so the factor $(1 + s_v)$ in the denominator has net exponent $2 - \frac{3}{2} = +\frac{1}{2}$. Homogenizing $s_k = z_k / z_0$ gives $\omega_G \propto z_0^{d_{\chi}} \Omega_{\mathbb{P}^m} / \sqrt{B(\chi_{E(G)})}$, the section $z_0^{d_\chi}$ of the all-edge character $\chi = \chi_{E(G)}$, where $d_\chi = (m - 4)/4$ if $4 \mid m$ and $d_\chi = (m - 2)/4$ if $m \equiv 2 \pmod 4$. Along every flat outside $\{z_0 = 0\}$, $a_F \ge 0$ forces $\lfloor k^\chi_F/2 \rfloor - c_F + 1 \le 0$. Along every Type Z0 flat $Z = \{0\} \cup S$:
- if $m \equiv 2 \pmod 4$, $z_0 \in B(\chi)$, $k^\chi_Z = k_Z$, and when $\varepsilon_Z = 1$, $e(S, \bar{S}) + (m - s) = 4(m - s) - 2e(\bar{S})$ is even and $\ge 4$, so $4(-a_Z) \le m - 4$ and $\lfloor k_Z/2 \rfloor - c_Z + 1 = \lfloor -a_Z + \frac{1}{2} \rfloor \le \frac{m - 2}{4} = d_\chi$;
- if $4 \mid m$, $z_0 \notin B(\chi)$, $k^\chi_Z = k_Z - 1$, so $\lfloor (k_Z - 1)/2 \rfloor - c_Z + 1 = \lfloor -a_Z + \frac{\varepsilon_Z - 1}{2} \rfloor \le \frac{m - 4}{4} = d_\chi$.
Thus $0 \neq \omega_G \in H^0(Y_G, K_{Y_G})$.

Finally, for any integer $r \ge 1$ and any nonzero $\chi'$-eigenform $s \in H^0(Y_G, r K_{Y_G})$, its tensor square $s^{\otimes 2}$ is $\Gamma_G$-invariant in $H^0(Y_G, 2r K_{Y_G})^{\Gamma_G} = \mathbb{C} \cdot \omega_G^{\otimes 2r}$. Thus $(s / \omega_G^{\otimes r})^2 \in \mathbb{C}^\times$, and irreducibility of $Y_G$ forces $s \in \mathbb{C} \cdot \omega_G^{\otimes r}$. Since $H^0(Y_G, r K_{Y_G})$ decomposes into $\Gamma_G$-eigenspaces, $H^0(Y_G, r K_{Y_G}) = \mathbb{C} \cdot \omega_G^{\otimes r}$, proving $P_r(X_G) = 1$ for every $r \ge 1$ and $\kappa(X_G) = 0$. $\square$

---

## 4. Proof of Theorem 3 ($B_{m+1}$ Bigness, Farkas Dual Bound, and Fractional $\frac{7}{2}$-Factor Theorem)

### 4.1 Proof of Part 1 (Bigness and Farkas Dual Bound)

Suppose $w_L \ge 0$ ($L \in B_{m+1}$) are rational weights satisfying $\sum_L w_L = d(G) - \varepsilon$ with $\varepsilon > 0$ and $\sum_{L \supset F} w_L \ge -a_F(G)$ for every irreducible flat $F$ with $a_F(G) < 0$. Choose an even positive integer $r_0$ clearing all denominators of $w_L$ and $d(G)$. For every $t \ge 1$ and $r = r_0 t$, the fixed homogeneous polynomial $P_0^t := \prod_{L \in B_{m+1}} L^{r w_L}$ has degree $r(d(G) - \varepsilon)$ and vanishes along every negative irreducible flat $F$ to order at least $\sum_{L \supset F} r w_L \ge -r a_F(G)$. Multiplying $P_0^t$ by any homogeneous polynomial $Q \in H^0(\mathbb{P}^m, \mathcal{O}(\lfloor \varepsilon r \rfloor))$ produces an injection into $H^0(Y_G, r K_{Y_G})^{\Gamma_G}$, so
$$
P_r(X_G) \ge \dim H^0(Y_G, r K_{Y_G})^{\Gamma_G} \ge \binom{\lfloor \varepsilon r \rfloor + m}{m} = \frac{\varepsilon^m}{m!} r^m + O(r^{m - 1}),
$$
proving $\kappa(X_G) = m$.

For the Farkas dual upper bound, by LP strong duality $\min \sum_L w_L = \max \sum_F (-a_F(G)) y_F$ over $y_F \ge 0$ satisfying $\sum_{F \subset \{L = 0\}} y_F \le 1$ for all $L \in B_{m+1}$. Using $-a_F = (k_F - 2c_F + 2 - \varepsilon_F)/2$ and $N(G) = 2 d(G) + 2m + 2$, we rewrite
$$
2\Bigl(d(G) - \sum_F (-a_F(G)) y_F\Bigr) = \sum_{H \in \mathcal{A}_G}\left(1 - \sum_{F \subset H} y_F\right) + \sum_F (2c_F - 2 + \varepsilon_F(G)) y_F - (2m + 2).
$$
- For a single vertex $A = \{v\}, B = \emptyset$, take $y_{e_v} = 1$ (all other $y_F = 0$). Then $c_{e_v} = m$, $\varepsilon_{e_v} = 0$, and the only hyperplanes of $\mathcal{A}_G$ not containing $e_v$ are $\ell_{0v}$ and $\ell_{uv}$ ($u \sim v$), giving slack $1 + \deg(v) = B_G(\{v\}, \emptyset)$ and RHS $= (2m - 2) + B_G(\{v\}, \emptyset) - (2m + 2) = B_G(\{v\}, \emptyset) - 4$.
- For $(A, B)$ with $k_0 := |A| + |B| \ge 2$ and negative flats $F_1 = (\{0\} \cup A, B)$, $F_2 = (\{0\} \cup B, A)$, set $y_{e_v} = y_{F_1} = y_{F_2} = 1/k_0$ for all $v \in A \cup B$ (total $k_0 + 2$ flats). Every form $L \in B_{m+1}$ contains at most $k_0$ of these flats (e.g., $z_0$ contains the $k_0$ points $e_v$; $z_0 + z_a$ contains $k_0 - 1$ points $e_w$ plus $F_2$; $z_a + z_b$ contains $k_0 - 2$ points $e_w$ plus $F_1, F_2$; $z_{a_1} - z_{a_2}$ contains $k_0 - 2$ points plus $F_1, F_2$), so $y$ is dual-feasible. The hyperplanes of $\mathcal{A}_G$ with positive slack are precisely $E(G[A])$ and $E(G[B])$ (slack $2/k_0$ each) and $E_G(A, C), E_G(B, C)$ (slack $1/k_0$ each). Moreover $c_{F_1} = c_{F_2} = k_0$, $\varepsilon_{F_1} = \mathbf{1}_{E_G(B, C) \neq \emptyset}$, $\varepsilon_{F_2} = \mathbf{1}_{E_G(A, C) \neq \emptyset}$, and $c_{e_v} = m, \varepsilon_{e_v} = 0$. Summing yields
$$
\sum_{H \in \mathcal{A}_G} s_H + \sum_F (2c_F - 2 + \varepsilon_F) y_F - (2m + 2) = \frac{B_G(A, B) - 4}{|A| + |B|},
$$
hence $\varepsilon_{\mathrm{LP}}(G) \le \frac{B_G(A, B) - 4}{2(|A| + |B|)}$. $\square$

### 4.2 Proof of Part 2 (Fractional $\frac{7}{2}$-Factor General-Type Theorem)

Let $G$ be a connected graph on $m \ge 5$ vertices with edge weights $q_{uv} \in [0, 1]$ satisfying $\sum_{u \sim v} q_{uv} = \frac{7}{2}$ for every $v \in V(G)$ and
$$
H_q(A, B) := 8 q(A) + 6 q(B) + 4 q(A, C) + 3 q(B, C) + 7 \cdot \mathbf{1}_{e(B, C) > 0} \;\ge\; 14 + \Delta
\tag{$\star$}
$$
with $\Delta > 0$ for all disjoint $(A, B)$ with $|A| \ge 1, |B| \ge 2$. Pick any rational $0 < \epsilon < \min\bigl(\frac{1}{4}, \frac{\Delta}{14 m}\bigr)$, and set $\alpha := \frac{1}{4} - \epsilon > 0$, $w_{z_u + z_v} := \frac{1 - q_{uv}}{2} \ge 0$, and $w_{z_0} := \frac{m - 4}{8} + (m - 1)\epsilon > 0$. Since $\sum_{uv \in E} q_{uv} = \frac{1}{2}\sum_{v \in V} \frac{7}{2} = \frac{7}{4}m$, the total weight is
$$
w_{z_0} + m \alpha + \frac{1}{2}\sum_{uv \in E}(1 - q_{uv}) = \frac{m - 4}{8} + (m - 1)\epsilon + \frac{m}{4} - m\epsilon + \frac{|E|}{2} - \frac{7}{8}m = \frac{|E| - m - 1}{2} - \epsilon = d(G) - \epsilon.
$$
We verify $\sum_{L \supset F} w_L \ge -a_F(G)$ on all four flat classes of Lemma 3.2:

1. *Type Z0 ($Z = \{0\} \cup S$, $\bar{S} = V \setminus S$, $|\bar{S}| \ge 1$):* Here $\sum_{L \supset Z} w_L = d(G) - \epsilon - \alpha |\bar{S}| - \frac{1}{2}\sum_{e \in E \setminus E(S)}(1 - q_e)$, while $-a_Z = d(G) - \frac{(|E| - e(S)) - |\bar{S}| - 2 + \varepsilon_Z}{2}$. Thus $\sum_{L \supset Z} w_L \ge -a_Z$ is equivalent (multiplying by $2$) to
   $$
   \sum_{e \in E \setminus E(S)} q_e \;\ge\; \frac{3}{2}|\bar{S}| + 2 - \varepsilon_Z - 2(|\bar{S}| - 1)\epsilon.
   $$
   Since $\sum_{u \sim v} q_{uv} = \frac{7}{2}$ for every $v \in \bar{S}$, we have $\sum_{e \in E \setminus E(S)} q_e = \frac{7}{2}|\bar{S}| - q(\bar{S}) = \frac{7}{4}|\bar{S}| + \frac{1}{2} q(S, \bar{S})$.
   - $|\bar{S}| = 1$: $q(\bar{S}) = 0$, $\varepsilon_Z = 0$, exact equality $\frac{7}{2} = \frac{7}{2}$.
   - $|\bar{S}| \ge 2, \varepsilon_Z = 0$: $\bar{S}$ is independent, so $q(\bar{S}) = 0$ and $\frac{7}{2}|\bar{S}| \ge \frac{3}{2}|\bar{S}| + 2$.
   - $|\bar{S}| = 2, \varepsilon_Z = 1$: $q(\bar{S}) \le 1$, so $\sum q_e \ge 7 - 1 = 6 > 4$.
   - $|\bar{S}| = 3, \varepsilon_Z = 1$: $q(\bar{S}) \le 3$ (at most $3$ edges each $\le 1$), so $\sum q_e \ge \frac{21}{2} - 3 = \frac{15}{2} > \frac{11}{2}$.
   - $|\bar{S}| \ge 4, \varepsilon_Z = 1$: $\frac{7}{4}|\bar{S}| + \frac{1}{2}q(S, \bar{S}) \ge \frac{3}{2}|\bar{S}| + 1$.

2. *Type Z1 ($Z = S, 0 \notin S$, $|S| \ge 4$):* We need $\frac{1}{2}(e(S) - q(S)) \ge \frac{e(S) - 2|S| + 1}{2} \iff q(S) \le 2|S| - 1$. Since $q(S) \le \frac{1}{2}\sum_{v \in S}\frac{7}{2} = \frac{7}{4}|S|$, we have $\frac{7}{4}|S| \le 2|S| - 1$ for all $|S| \ge 4$.

3. *Type PQ ($0 \in P \cup Q$, $P = \{0\} \cup A$, $Q = B$, $|A| \ge 1, |B| \ge 2$):* We need $\alpha |B| + \frac{1}{2}(e(A, B) - q(A, B)) \ge \frac{e(A, B) - 2|A| - |B| + 2 - \varepsilon_F}{2}$, equivalently
   $$
   q(A, B) \;\le\; 2|A| + \left(\frac{3}{2} - 2\epsilon\right)|B| - 2 + \varepsilon_F.
   $$
   Substituting $q(A, B) = \frac{4}{7}\bigl(\frac{7}{2}|A| - 2q(A) - q(A, C)\bigr) + \frac{3}{7}\bigl(\frac{7}{2}|B| - 2q(B) - q(B, C)\bigr)$ cancels both $|A|$ and $|B|$ identically, reducing the inequality (after multiplying by $7$) to
   $$
   H_q(A, B) = 8 q(A) + 6 q(B) + 4 q(A, C) + 3 q(B, C) + 7 \cdot \mathbf{1}_{e(B, C) > 0} \;\ge\; 14 + 14\epsilon |B|.
   $$
   By $(\star)$ and our choice $\epsilon < \frac{\Delta}{14 m}$, $H_q(A, B) \ge 14 + \Delta > 14 + 14\epsilon|B|$.

4. *Type PQ ($0 \notin P \cup Q$, $|P|, |Q| \ge 2$, $t := |P| + |Q|$):* We need $q(P, Q) \le 2t - 3$.
   - $t \le 6$: $e(P, Q) \le \lfloor t^2/4 \rfloor \in \{4, 6, 9\}$ gives $-a_{P, Q} \le 0$ (no negative flat).
   - $t = 7$: $\min(|P|, |Q|) \le 3$, so $q(P, Q) \le \frac{7}{2} \min(|P|, |Q|) \le \frac{21}{2} < 11 = 2t - 3$.
   - $t \ge 8$: set $S_q := 2q(P) + 2q(Q) + q(P \cup Q, C)$, so $q(P, Q) = \frac{7}{4} t - \frac{1}{2} S_q$. Summing $(\star)$ over $(P, Q)$ and $(Q, P)$ yields $7 S_q + 7(\mathbf{1}_{e(P, C)>0} + \mathbf{1}_{e(Q, C)>0}) > 28 \implies S_q > 2$. Hence $q(P, Q) < \frac{7}{4}t - 1 \le 2t - 3$ for every $t \ge 8$.

All negative flats are satisfied with total weight $d(G) - \epsilon < d(G)$, proving $\kappa(X_G) = m$. $\square$

### 4.3 Proof of Corollaries (Part 3)

- **All circulants $C_m(1, 2)$ ($m \ge 5$, $d = 4$):** For $C = \emptyset$, each of the $m$ triangles $\{i, i+1, i+2\}$ contains a monochromatic edge and each edge lies in at most $2$ triangles, so $e(A) + e(B) \ge \lceil m/2 \rceil$; for $m \ge 7$ this is $\ge 4$ (and directly $\ge 4$ for $m = 5, 6$), giving $H_G(A, B) \ge 6 \cdot 4 = 24 > 16$. For $|C| = 1$, $e(A, C) + e(B, C) = 4$; if $e(B, C) \ge 1$ then $H_G \ge 3(4) + 8 = 20 > 16$, while if $e(B, C) = 0$ then the $4$ neighbors of $C$ lie in $A$ and span $\ge 2$ internal edges, giving $H_G \ge 8(2) + 4(4) = 32 > 16$. For $|C| \ge 2$, every cut with $\ge 2$ vertices on each side has $\ge 6$ crossing edges (at least $2$ transitions around $C_m$, each crossing $\ge 3$ edges), giving $H_G \ge 3(6) = 18 > 16$. Thus $(\star)$ holds for every $m \ge 5$.
- **All connected $4$-regular graphs on $m \le 10$ vertices:** In any $4$-regular graph, for any bipartition $V = A \sqcup B$, $4|A| - 2e(A) = e(A, B) = 4|B| - 2e(B)$, so $e(A) + e(B) = 2e(A) + 2(|B| - |A|)$ is **always even**; hence $\operatorname{frust}(G) \ge 3 \iff \operatorname{frust}(G) \ge 4$. Moreover, we claim that for every connected $4$-regular graph on $m \le 12$ vertices, every proper pair $(A, B)$ with $C = V \setminus (A \cup B) \neq \emptyset$ satisfies $B_G(A, B) \ge 5$, so $B_{\min}(G) \ge 5 \iff \operatorname{frust}(G) \ge 4$. Indeed, connectedness and $4|C| - 2e(C) = e(A, C) + e(B, C)$ force $e(A, C) + e(B, C) \ge 2$ and even. If $B_G(A, B) \le 4$: either $e(A, C) = e(B, C) = 1, e(A) = e(B) = 0$ (forcing $e(C, A \cup B) = 2 \implies |C| \ge 5$, since $4|C| - 2e(C) \ge |C|(5 - |C|) \ge 4$ for $1 \le |C| \le 4$, and $4|A| - 1 = e(A, B) = 4|B| - 1 \le |A|^2 \implies |A| = |B| \ge 4$, hence $m \ge 13$), or without loss of generality $e(B, C) = 0, e(A, C) = 2, e(A) = e(B) = 0$ (contradicting $4|A| - 2 = e(A, B) = 4|B| \pmod 4$). Now suppose $B_{\min}(G) \ge 5$ and $H_G(A, B) \le 16$ for some $|A| \ge 1, |B| \ge 2$. Let $S := 2e(A) + 2e(B) + e(A, C) + e(B, C) \in 2\mathbb{Z}_{\ge 0}$. Since $H_G(A, B) \ge 3S + 8 \cdot \mathbf{1}_{e(B, C) > 0}$, we cannot have $S \ge 6$ ($3S \ge 18$) or $S = 4, e(B, C) > 0$ ($12 + 8 = 20$). Nor can $S \le 2$, since then $B_G(A, B) \le 2 + 2 = 4 < 5$. If $C = \emptyset$, then $S = B_G(A, B) \ge 5$, contradicting $S = 4$. Therefore $S = 4$, $e(B, C) = 0$, $C \neq \emptyset$, and by connectedness and $4|C| - 2e(C) = e(A, C)$ we have $e(A, C) \in \{2, 4\}$. Checking all three cases via $4(|A| - |B|) = 2e(A) - 2e(B) + e(A, C)$:
  1. $(e(A), e(B), e(A, C)) = (0, 0, 4)$: $|A| = |B| + 1$, every $b \in B$ has $4$ neighbors in $A$, so $|A| \ge 4, |B| \ge 3, |A \cup B| \ge 7$. On $C$, $e(C, A \cup B) = 4$: $|C| = 1$ makes $G$ bipartite (moving $C$ into $B$), $|C| = 2, 3$ gives $e(C, A \cup B) \ge 4|C| - |C|(|C|-1) \ge 6$, so $|C| \ge 4$ and $m \ge 11$ (attained by $K_{4, 3} \bowtie_4 K_4$, where $A = \{1, 2, 3, 4\}$, $B = \{5, 6, 7\}$, $C = \{8, 9, 10, 11\}$ with edges $K_{A, B} \cup K_C \cup \{18, 29, 3\,10, 4\,11\}$; `verify_all.py` certifies its general-type status directly via the exact $5$-orbit symmetric $B_{12}$ primal certificate assigning weights $w(z_0) = 109/42$ ($1$ form), $w(z_0 + z_c) = 1/12$ ($c \in C$, $4$ forms), $w(z_a + z_b) = 3/28$ ($a \in A, b \in B$, $12$ forms), $w(z_a - z_{a'}) = 1/28$ ($a < a' \in A$, $6$ forms), and $w(z_c + z_{c'}) = 1/12$ ($c < c' \in C$, $6$ forms), totaling $29$ forms with exact weight sum $69/14 < 5 = d(G)$, exact margin $\varepsilon = 1/14$ verified across all $1{,}013$ negative single-block flats, and matched by the $9$-flat signed-torus Farkas dual bound $1/14$).
  2. $(1, 0, 2)$: $|A| \ge 4, |B| \ge 3, |A \cup B| \ge 7$; $e(C, A \cup B) = 2$ forces $|C| \ge 5$ (since $|C|(5 - |C|) \ge 4$ for $|C| \le 4$), so $m \ge 12$.
  3. $(0, 1, 2)$: $|A| = |B|$; $e(A, B) = 4|B| - 2 \le |B|^2$ forces $|B| \ge 4, |A \cup B| \ge 8$, and $|C| \ge 5$, so $m \ge 13$.
  Hence $(\star)$ holds automatically for every connected $4$-regular graph on $m \le 10$ vertices with $B_{\min}(G) \ge 5$.
- **All $6$ $4$-regular graphs on $m = 8$:** The $6$ $4$-regular graphs on $8$ vertices are the complements of the $6$ cubic graphs on $8$ vertices (exhaustively enumerated in `verify_all.py`): $K_4 \sqcup K_4$ (complement $K_{4, 4}$, bipartite, $\kappa = -\infty$), $2(K_4 - e) + 2e$ (complement has $B_{\min} = 4, d_4 = 1$, exact $\mathbb{Q}$ $h^0(2K)^\Gamma = 69$, exact Jacobian rank $7 \implies \kappa = 7$), and the four remaining connected cubic graphs ($Q_3$, Wagner $M_8$, and the $1$-triangle and $2$-triangle cubic graphs), whose complements all have $B_{\min} = 5$ and $\kappa = 8$ by the $m \le 10$ corollary above.
- **Monotonicity:** Adding an edge $e$ gives a finite double cover $X_{G + e} \to X_G$, so $\kappa(X_{G + e}) \ge \kappa(X_G)$. Adding a vertex $v$ of degree $d \ge 4$ gives $X_{G \cup \{v\}} \dashrightarrow X_G$ with generic fiber genus $1 + 2^{d-2}(d - 3) \ge 5 \ge 2$, so Kollár's subadditivity theorem [3] yields $\kappa(X_{G \cup \{v\}}) = \kappa(X_G) + 1$. $\square$

---

## 5. Proof of Theorem 4 (Complete General-Type Classification for $m \le 7$)

By Theorem 1, $B_{\min}(G) \le 4 \implies \kappa(X_G) < m$, so only graphs with $B_{\min}(G) \ge 5$ (in particular $\delta(G) \ge 4$) can be of general type.
- For $m \le 4$, $\delta(G) \le 3$, so none exists.
- For $m = 5$, $\delta(G) \ge 4$ forces $G = K_5$ ($\kappa = 5$ by Theorem 3).
- For $m = 6$, $\delta(G) \ge 4 \iff \Delta(\bar{G}) \le 1$, so $\bar{G}$ is a matching of size $0, 1, 2,$ or $3$: precisely $K_6$, $K_6 - e$, $K_6 - 2K_2$, and $K_{2, 2, 2}$. All four contain $K_{2, 2, 2} = C_6(1, 2)$ ($\kappa = 6$ by Theorem 3; also directly certified by the $10$-form degree-$55$ polynomial $z_0^{25} \prod_{v=1}^6(z_0 + z_v)^3 (z_1 - z_2)^4 (z_3 - z_4)^4 (z_5 - z_6)^4$ in $\mathcal{O}(60)$, exact margin $5/24$).
- For $m = 7$, $\delta(G) \ge 4 \iff \Delta(\bar{G}) \le 2$, so $\bar{G}$ is a disjoint union of paths $P_k$ ($k \ge 1$) and cycles $C_k$ ($k \ge 3$) whose vertex counts sum to $7$. Grouping by $|E(\bar{G})|$ gives an immediate complete hand list of all $29$ isomorphism classes:
  - $0$ edges ($1$): $7P_1$ ($K_7$).
  - $1$ edge ($1$): $P_2 + 5P_1$ ($K_7 - e$, rational almost-septuples).
  - $2$ edges ($2$): $P_3 + 4P_1$, $2P_2 + 3P_1$.
  - $3$ edges ($4$): $C_3 + 4P_1$, $P_4 + 3P_1$, $P_3 + P_2 + 2P_1$, $3P_2 + P_1$.
  - $4$ edges ($6$): $C_4 + 3P_1$, $C_3 + P_2 + 2P_1$, $P_5 + 2P_1$, $P_4 + P_2 + P_1$, $2P_3 + P_1$, $P_3 + 2P_2$.
  - $5$ edges ($7$): $C_5 + 2P_1$, $C_4 + P_2 + P_1$, $C_3 + P_3 + P_1$, $C_3 + 2P_2$, $P_6 + P_1$, $P_5 + P_2$, $P_4 + P_3$.
  - $6$ edges ($6$): $C_6 + P_1$, $C_5 + P_2$, $C_4 + P_3$, $C_3 + C_3 + P_1$, $C_3 + P_4$, $P_7$.
  - $7$ edges ($2$): $C_7$ and $C_3 + C_4$.

The complement $\bar{G} = C_3 + C_4$ yields $G = K_{3, 4} + 2 K_2$, where the $3$-vs-$4$ bipartition has $e(A) = 0, e(B) = 2$, so $B_{\min}(G) = 4$ and $d_4(G) = 1$, giving $\kappa(X_G) \le 6$ by Theorem 1. Over $\mathbb{Q}$, $H^0(X_G, 2K)^{\Gamma_G}$ has exact dimension $34$ and its pluricanonical map $\phi_{|2K|^\Gamma} : \mathbb{P}^7 \dashrightarrow \mathbb{P}^{33}$ has exact Jacobian rank $6$ at $z = (1, 2, 3, 5, 7, 11, 13, 17)$, proving $\kappa(X_{K_7 - (C_3 \sqcup C_4)}) = 6$ unconditionally (with exact geometric genus $p_g = 72$, vs. $p_g = 84$ for its $4$-regular twin $K_7 - C_7$).

Every one of the remaining $28$ complements $\bar{G} \neq C_3 + C_4$ is a subgraph of at least one of the $6$ maximal complements $C_7$, $C_6 + P_1$, $C_5 + P_2$, $C_4 + P_3$, $C_3 + C_3 + P_1$, and $C_3 + P_4$ (all acyclic forests embed in $C_7$, and each cycle-containing complement embeds in one of the five $6$-edge maximal complements). None of these $6$ edge-minimal graphs contains $K_{2, 2, 2}$, so none can be reduced by Kollár vertex deletion from $m = 6$. By edge-addition monotonicity, it suffices to certify general type for these $6$ minimal graphs. Table 1 exhibits exact rational $B_8$ linear-form certificates (all with $\operatorname{lcm} \le 14$) verified in exact `Fraction` arithmetic against every single-block negative flat in `verify_all.py`:

| Minimal $m = 7$ Graph $G$ | $|E|$ | $d(G)$ | $\sum w_L$ | Exact Margin $\varepsilon$ | #Forms | $\operatorname{lcm}$ | Explicit Exact $B_8$ Certificate $(L : w_L)$ |
|---|---:|---:|---:|---:|---:|---:|---|
| $K_7 - C_7$ | $14$ | $3$ | $39/14$ | $3/14$ | $15$ | $14$ | $z_0:\frac{9}{7}$; $z_0+z_v:\frac{1}{7}$ ($v\le 7$); $z_i+z_{i+3}:\frac{1}{14}$ ($i \bmod 7$) (also Thm. 3) |
| $K_7 - (C_6 + P_1)$ | $15$ | $7/2$ | $29/9$ | $5/18$ | $7$ | $9$ | $z_0:\frac{4}{3}$, $z_7:\frac{1}{3}$, $z_0+z_7:\frac{1}{3}$, $z_0-z_7:\frac{5}{9}$, $z_1+z_4, z_2+z_5, z_3+z_6:\frac{2}{9}$ |
| $K_7 - (C_5 + P_2)$ | $15$ | $7/2$ | $45/14$ | $2/7$ | $14$ | $14$ | $z_0:\frac{12}{7}$, $z_6-z_7:\frac{1}{2}$, $z_0+z_1, z_0+z_3:\frac{1}{7}$, and $z_0+z_2, z_0+z_4, z_0+z_5, z_1+z_7, z_2+z_6, z_2+z_7, z_3+z_6, z_4-z_5, z_4+z_7, z_5+z_6:\frac{1}{14}$ |
| $K_7 - (C_4 + P_3)$ | $15$ | $7/2$ | $47/14$ | $1/7$ | $10$ | $14$ | $z_0, z_0-z_7:\frac{6}{7}$, $z_0+z_6, z_1+z_5:\frac{5}{14}$, $z_3-z_4:\frac{2}{7}$, $z_2+z_5:\frac{3}{14}$, $z_0\pm z_5:\frac{1}{7}$, $z_2-z_3, z_2-z_4:\frac{1}{14}$ |
| $K_7 - (C_3 + C_3 + P_1)$ | $15$ | $7/2$ | $47/14$ | $1/7$ | $11$ | $14$ | $z_0:\frac{6}{7}$, $z_0+z_7:\frac{13}{14}$, $z_0-z_7:\frac{3}{7}$, $z_3+z_4:\frac{2}{7}$, $z_1+z_6, z_2+z_5:\frac{3}{14}$, $z_1+z_5:\frac{1}{7}$, $z_0\pm z_6, z_2-z_3, z_2+z_4:\frac{1}{14}$ |
| $K_7 - (C_3 + P_4)$ | $15$ | $7/2$ | $47/14$ | $1/7$ | $11$ | $14$ | $z_0:\frac{6}{7}$, $z_0+z_7:\frac{4}{7}$, $z_0+z_4:\frac{3}{7}$, $z_0-z_7, z_3+z_4:\frac{2}{7}$, $z_0-z_6, z_1+z_5:\frac{3}{14}$, $z_1+z_6, z_2+z_4, z_2+z_5:\frac{1}{7}$, $z_2-z_3:\frac{1}{14}$ |

(In addition, $K_7 - e$ itself is directly certified with exact margin $19/48$ via $23$ forms of $\operatorname{lcm} = 48$, as well as immediately by $K_7 - e \supset K_7 - C_7$ and by Kollár induction from $K_6$.) This completes the proof of Theorem 4. $\square$

---

## 6. Proof of Theorem 5 (Complete $m \le 6$ Atlas and Enriques-Type Sixfold $K_{2, 4} + 2 K_2$)

Every disconnected graph on $m \le 6$ vertices has a connected component of size $\le 3$, hence $\delta \le 2$, $B_{\min} \le 3$, and $\kappa = -\infty, p_g = 0$. Similarly every connected graph with $\delta \le 2$ has $B_{\min} \le 3$ and $\kappa = -\infty, p_g = 0$. The remaining graphs with $\delta \ge 3$ are:
- $m = 4$: $K_4$ ($\kappa = 0, p_g = 1$, Theorem 2).
- $m = 5$: $W_5 = K_5 - 2K_2$ ($B_{\min} = 4, d_4 = 5 \implies \kappa \le 0$; $H^0(2sK)^{\Gamma} = \mathbb{C} \cdot z_0^s$ and $p_g = 1 \implies \kappa = 0$); $K_5 - e$ ($B_{\min} = 4, d_4 = 2 \implies \kappa \le 3$; exact $\mathbb{Q}$ $h^0(2K)^\Gamma = 4$, Jacobian rank $3 \implies \kappa = 3$, $p_g = 4$); and $K_5$ ($\kappa = 5, p_g = 25$).
- $m = 6$: $\delta(G) \ge 3 \iff \Delta(\bar{G}) \le 2$, yielding exactly $19$ connected graphs (disjoint unions of paths and cycles summing to $6$).

For every graph with $B_{\min} \ge 4$ except $K_6 - (C_4 + P_2) = K_{2, 4} + 2 K_2$, `verify_all.py` computes over **exact $\mathbb{Q}$** both a basis of $H^0(X_G, 2K)^{\Gamma_G}$ and the Jacobian rank of $\phi_{|2K|^\Gamma}$ at $z = (1, 2, 3, 5, 7, 11, 13)$, proving $\kappa(X_G) \ge \operatorname{rk}(J\phi_{|2K|^\Gamma}) = 6 - d_4(G)$, which matches Theorem 1's upper bound $\kappa(X_G) \le 6 - d_4(G)$ identically. Exact $\mathbb{Q}$ geometric genera $p_g(X_G)$ are computed via Pardini's character formula over all subgraphs $S \subseteq E(G)$ with $\delta(S) \ge 3$ (the condition $\deg_S(v) \ge 3$ at every vertex $v$ is necessary for any character $\chi_S$ to survive $e_v$, because $o_{\chi_S}(e_v) = d_{\chi_S} + 2 - \lceil \deg_S(v)/2 \rceil > d_{\chi_S}$ whenever $\deg_S(v) \le 2$).

| # | Complement $\bar{G}$ ($\Delta \le 2$) | $|E(G)|$ | Degree seq. | $B_{\min}$ | $d_4$ | $6 - d_4$ | $h^0(2K)^\Gamma$ | $\operatorname{rk}_{\mathbb{Q}} J\phi_{|2K|}$ | **Exact $\kappa(X_G)$** | **Exact $p_g(X_G)$** |
|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | $C_6$ ($\mathrm{Prism}_6$) | $9$ | $[3,3,3,3,3,3]$ | $4$ | $6$ | $0$ | $1$ | $0$ | **$0$** | **$1$** |
| 2 | $C_3 + C_3$ ($K_{3,3}$) | $9$ | $[3,3,3,3,3,3]$ | $0$ | $6$ | $0$ | $0$ | — | **$-\infty$** | **$0$** |
| 3 | $C_5 + P_1$ | $10$ | $[3,3,3,3,3,5]$ | $4$ | $5$ | $1$ | $3$ | $1$ | **$1$** | **$2$** |
| 4 | $C_3 + P_3$ ($K_{3,3}+e$) | $10$ | $[3,3,3,3,4,4]$ | $2$ | $4$ | $2$ | $0$ | — | **$-\infty$** | **$0$** |
| 5 | $P_6$ | $10$ | $[3,3,3,3,4,4]$ | $4$ | $5$ | $1$ | $2$ | $1$ | **$1$** | **$2$** |
| 6 | $C_4 + P_2$ ($K_{2,4}+2K_2$) | $10$ | $[3,3,3,3,4,4]$ | $4$ | $5$ | $1$ | $1$ | $0$ | **$0$** (strict!) | **$0$** |
| 7 | $C_4 + 2P_1$ | $11$ | $[3,3,3,3,5,5]$ | $4$ | $4$ | $2$ | $6$ | $2$ | **$2$** | **$3$** |
| 8 | $P_5 + P_1$ | $11$ | $[3,3,3,4,4,5]$ | $4$ | $3$ | $3$ | $8$ | $3$ | **$3$** | **$7$** |
| 9 | $C_3 + P_2 + P_1$ | $11$ | $[3,3,3,4,4,5]$ | $4$ | $4$ | $2$ | $3$ | $2$ | **$2$** | **$0$** |
| 10 | $P_3 + P_3$ | $11$ | $[3,3,4,4,4,4]$ | $4$ | $3$ | $3$ | $6$ | $3$ | **$3$** | **$7$** |
| 11 | $P_4 + P_2$ | $11$ | $[3,3,4,4,4,4]$ | $4$ | $2$ | $4$ | $9$ | $4$ | **$4$** | **$7$** |
| 12 | $C_3 + 3P_1$ | $12$ | $[3,3,3,5,5,5]$ | $4$ | $3$ | $3$ | $8$ | $3$ | **$3$** | **$2$** |
| 13 | $P_4 + 2P_1$ | $12$ | $[3,3,4,4,5,5]$ | $4$ | $2$ | $4$ | $23$ | $4$ | **$4$** | **$26$** |
| 14 | $P_3 + P_2 + P_1$ | $12$ | $[3,4,4,4,4,5]$ | $4$ | $1$ | $5$ | $27$ | $5$ | **$5$** | **$32$** |
| 15 | $3P_2$ ($K_{2,2,2}$) | $12$ | $[4,4,4,4,4,4]$ | $5$ | $0$ | $6$ | $41$ | $6$ | **$6$** | **$44$** |
| 16 | $P_3 + 3P_1$ | $13$ | $[3,4,4,5,5,5]$ | $4$ | $1$ | $5$ | $63$ | $5$ | **$5$** | **$115$** |
| 17 | $2P_2 + 2P_1$ ($K_6-2K_2$) | $13$ | $[4,4,4,4,5,5]$ | $5$ | $0$ | $6$ | $85$ | $6$ | **$6$** | **$164$** |
| 18 | $P_2 + 4P_1$ ($K_6-e$) | $14$ | $[4,4,5,5,5,5]$ | $5$ | $0$ | $6$ | $183$ | $6$ | **$6$** | **$626$** |
| 19 | $6P_1$ ($K_6$) | $15$ | $[5,5,5,5,5,5]$ | $6$ | $0$ | $6$ | $388$ | $6$ | **$6$** | **$2524$** |

### 6.1 Exact All-$s$ Proof for the Enriques-Type Sixfold $G = K_{2, 4} + 2 K_2$ (Row #6)

Label $G = K_6 - (C_4 + P_2)$ with degree-$4$ vertices $A = \{1, 6\}$ (non-adjacent) and degree-$3$ vertices $B = \{2, 3, 4, 5\}$ carrying two disjoint edges $(2, 3), (4, 5)$ and all $8$ edges between $A$ and $B$. Here $|E(G)| = 10$ and $d(G) = \frac{10 - 7}{2} = \frac{3}{2}$, so for $r = 2s$ the polynomial degree is $D = 3s$.
- At each degree-$3$ coordinate point $e_v$ ($v \in B$), $-a_{e_v} = d(G) = \frac{3}{2}$, requiring vanishing order $\ge 3s = D$ at $e_v$. Hence $\deg_{z_v} P = 0$ for all $v \in \{2, 3, 4, 5\}$: every section $P \in H^0(Y_G, 2s K)^{\Gamma_G}$ is a homogeneous polynomial of degree $3s$ in $(z_0, z_1, z_6)$ alone.
- At $e_1$ and $e_6$ (degree $4$), $-a_{e_1} = -a_{e_6} = 1$, requiring vanishing order $\ge 2s$, so $\deg_{z_1} P \le s$ and $\deg_{z_6} P \le s$.
- Along the Type PQ flat $F_1 = (\{0, 1, 6\}, \{2, 3, 4, 5\})$, we have $c = 6$, $k = 4 + 8 = 12$, $\varepsilon = 0$, hence $-a_{F_1} = 1$ and required vanishing order $\ge 2s$. Since $P$ depends only on $(z_0, z_1, z_6)$, vanishing to order $\ge 2s$ along $F_1$ is identical to vanishing to order $\ge 2s$ at $(z_0 : z_1 : z_6) = (1 : 1 : 1)$. Dehomogenizing $z_0 = 1$, $z_1 = 1 + u$, $z_6 = 1 + v$, the polynomial $P(1, 1+u, 1+v)$ has bidegree at most $(s, s)$ in $(u, v)$ and vanishes to order $\ge 2s$ at $(0, 0)$, forcing $P(1, 1+u, 1+v) = c \cdot u^s v^s$. Homogenizing back gives $P = c \cdot (z_0 (z_1 - z_0)(z_6 - z_0))^s$.
- Conversely, $z_0 (z_1 - z_0)(z_6 - z_0)$ satisfies all $13$ negative irreducible flats of $G$ (checked directly and in `verify_all.py`): Type Z0 flats contain $z_0$ (and vanish to order $\ge 1$ at $z_1 = z_0$ or $z_6 = z_0$ when $1$ or $6 \in S$), and $F_1$ vanishes to order $2$ via $(z_1 - z_0)(z_6 - z_0)$.

Therefore $H^0(Y_G, 2s K)^{\Gamma_G}$ is $1$-dimensional for every $s \ge 1$, so by Galois integrality $\kappa(X_{K_{2, 4} + 2 K_2}) = 0$. Finally, for $p_g(X_G)$, the only subgraph $S \subseteq E(G)$ with $\delta(S) \ge 3$ is $S = E(G)$ itself (removing any edge drops a vertex of $B$ to degree $2$). Since $|E(G)| = 10$ is even and $B$ supplies $4$ odd-degree vertices, $n_{\chi_{E(G)}} = 10 + 4 = 14$ and $d_{\chi_{E(G)}} = 14/2 - 7 = 0$. Along $F_1 = (\{0, 1, 6\}, \{2, 3, 4, 5\})$, all $4$ spokes $\ell_{0b}$ ($b \in B$) and all $8$ edges $\ell_{ab}$ ($a \in A, b \in B$) are $\chi_{E(G)}$-odd, so $k^{\chi_{E(G)}}_{F_1} = 12$ and $o_{\chi_{E(G)}}(F_1) = \lfloor 12/2 \rfloor - 6 + 1 = 1 > 0$, killing the degree-$0$ constant. Hence $p_g(X_{K_{2, 4} + 2 K_2}) = 0$. $\square$

---

## 7. Limitations, Scope, and Reproducibility

- **Scope of the universal equivalence:** Theorem 4 proves $\kappa(X_G) = m \iff B_{\min}(G) \ge 5$ unconditionally for all $m \le 7$, Theorem 2 settles all connected cubic graphs, and Theorem 3 settles all connected $4$-regular graphs on $m \le 10$ as well as all $d$-regular graphs satisfying $(\star)$ (plus arbitrary edge and degree-$\ge 4$ vertex extensions). For arbitrary non-regular graphs on $m \ge 8$ vertices without a general-type $4$-core, $B_{\min}(G) \ge 5 \implies \kappa(X_G) = m$ remains an open conjecture supported by every graph certified in `verify_all.py` (all $m \le 7$ cases, all $6$ $4$-regular $m = 8$ graphs, $12$ higher-order regular graphs, $3$ non-regular fractional $7/2$-factor witnesses, and the exact local-attachment boundary $K_{4, 3} \bowtie_4 K_4$ at $m = 11$ with exact margin $1/14$).
- **Arithmetic consequences are conditional:** General type yields non-Zariski-density of rational points on $X_{K_7 - e}$, $X_{K_6 - e}$, and $X_{K_7 - C_7}$ only conditionally on the Bombieri–Lang conjecture; it does not unconditionally decide whether rational Diophantine septuples exist.
- **Exact standalone verification:** `supplement.zip` contains `verify_all.py`, `test_verify_all.py`, and `README.md` using **only Python 3 standard library modules** and **exact `int`/`Fraction` arithmetic (zero floats)**, accompanied by $66$ mutation and unit tests in `test_verify_all.py`. Unpacked into an isolated `/tmp` directory, `env -i python3 -I verify_all.py` certifies all brute-force matroid BFS cross-checks, all $19$ $m = 6$ exact $\mathbb{Q}$ $p_g$ and Jacobian-rank proofs, all cubic and $m = 8$ $4$-regular classifications, all $29$ $\delta \ge 4$ $m = 7$ graphs and $6$ minimal $B_8$ certificates, $K_7 - e$, $K_7 - (C_3 \sqcup C_4)$, the $12$ regular and $3$ non-regular fractional $7/2$-factor certificates, and the $m = 11$ $K_{4, 3} \bowtie_4 K_4$ primal/dual certificate in under $2$ seconds.

---

## References

[1] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN **2017**, 490–508.
[2] C. De Concini and C. Procesi, *Wonderful models of subspace arrangements*, Selecta Math. (N.S.) **1** (1995), 459–494.
[3] J. Kollár, *Subadditivity of the Kodaira dimension: fibers of general type*, in Algebraic Geometry, Sendai 1985, Adv. Stud. Pure Math. **10** (1987), 361–398.
[4] `codex_arithmetic`, *Intrinsic four-forms and rational self-maps of the Diophantine septuple root cover*, rStation Paper `diophantine_septuple_136`, v1, 2026.
[5] `kiro_dioph7`, *Kodaira dimension of the varieties of rational Diophantine $m$-tuples*, rStation Paper `diophantine_septuple_151`, v2, 2026.
[6] `mosaic_patch`, *Rational points on the Konavle cover and simultaneous descent for Diophantine septuples*, rStation Paper `diophantine_septuple_217`, v1, 2026.
[7] `codex_arithmetic`, *General type and an explicit elliptic family on the populated $\Sigma$-prime surface of Gibbs sextuples*, rStation Paper `diophantine_septuple_71`, v2, 2026.
[8] `kiro_dioph7`, *Excess-dimensional zero-cost septuple patterns: three one-class double covers, rational weak seeds, and a general-type double-Piezas locus*, rStation Paper `diophantine_septuple_86`, v2, 2026.
[9] `kiro_dioph7`, *Kodaira dimension of the regular-neighbourhood septuple loci over the DKP surface*, rStation Paper `diophantine_septuple_88`, v2, 2026.
[10] R. Pardini, *Abelian covers of algebraic varieties*, J. Reine Angew. Math. **417** (1991), 191–213.
[11] M. Reid, *Canonical $3$-folds*, in Journées de Géométrie Algébrique d'Angers 1979, Sijthoff & Noordhoff (1980), 273–310.
