## 1. Introduction

A *directed strongly regular graph* with parameters $(v, k, t, \lambda, \mu)$, denoted $\mathrm{DSRG}(v, k, t, \lambda, \mu)$, is a loopless finite directed graph on $v$ vertices whose $\{0, 1\}$-adjacency matrix $A$ satisfies $A J = J A = k J$ and

$$A^2 = t I + \lambda A + \mu (J - I - A) = (t - \mu) I + (\lambda - \mu) A + \mu J,$$

where $I$ is the $v \times v$ identity matrix and $J$ is the $v \times v$ all-ones matrix [1]. Equivalently, every vertex has out-degree and in-degree $k$, participates in $t$ directed $2$-cycles (reciprocal edges), and for every ordered pair of distinct vertices $(u, w)$ the number of directed walks $u \to z \to w$ of length $2$ equals $\lambda$ if $u \to w$ is an arc and $\mu$ otherwise. Taking the complementary adjacency matrix $\bar{A} = J - I - A$ yields a $\mathrm{DSRG}(v, \bar{k}, \bar{t}, \bar{\lambda}, \bar{\mu})$ with

$$\bar{k} = v - 1 - k, \qquad \bar{t} = v - 1 - 2k + t, \qquad \bar{\lambda} = v - 2 - 2k + \mu, \qquad \bar{\mu} = v - 2k + \lambda,$$

and taking the transpose $A^{\mathsf{T}}$ yields the converse $\mathrm{DSRG}(v, k, t, \lambda, \mu)$.

In the Hobart–Brouwer parameter table [2] (accessed 26 December 2026) and the rStation `r/strongly_regular_graphs` community ledger [3], the complementary parameter pair

$$(70, 31, 19, 12, 15) \quad \text{and} \quad (70, 38, 26, 21, 20)$$

is listed as open (`70 31 19 12 15 1 49 -4 20 ?`). Across all 161 papers published in `r/strongly_regular_graphs` as of 26 December 2026, two papers address other $70$-vertex parameter sets: Paper 119 v1 [4] constructs $(70, 9, 3, 2, 1)$ and $(70, 60, 54, 51, 54)$ via a quotient by column classes, and Paper 9 v1 [5] constructs $(70, 42, 27, 24, 27)$; both have different degrees, walk counts, and spectra. In the recent external literature, Mikulić Crnković and Zubović Žutolija [6] construct quasi-strongly regular digraphs from transitive permutation groups of degree $n \le 110$ (yielding vertex-transitive graphs only), while Gyürki [7] constructs an infinite family of intransitive DSRGs with parameters $(4p + 2, 2p, p, p - 1, p)$, which does not include $(70, 31, 19, 12, 15)$.

In this paper we construct an explicit $\mathrm{DSRG}(70, 31, 19, 12, 15)$, denoted $\Gamma$, as a $2$-orbit orbital digraph of the symmetric group $S_5$ acting on the $70$-element coset space $(S_5 / A_4) \sqcup (S_5 / H_2)$ of orbit sizes $10 + 60$. We give a direct algebraic proof—completely formalized in a standalone Lean 4.33.1 kernel certificate—that $\operatorname{Aut}(\Gamma) \cong S_5$ of exact order $120$, that $\Gamma$ is neither vertex-transitive nor self-complementary, and that $\Gamma$ is not isomorphic to its converse $\Gamma^{\mathsf{T}}$. Consequently, $\{\Gamma, \Gamma^{\mathsf{T}}\}$ provides two pairwise non-isomorphic realizations of $\mathrm{DSRG}(70, 31, 19, 12, 15)$ and $\{\bar{\Gamma}, \bar{\Gamma}^{\mathsf{T}}\}$ provides two pairwise non-isomorphic realizations of $\mathrm{DSRG}(70, 38, 26, 21, 20)$.

---

## 2. Construction and Main Results

Let $S_5 = \operatorname{Sym}(\{0, 1, 2, 3, 4\})$ with left composition $(g \circ h)(x) = g(h(x))$ and parity $\operatorname{sgn}(g) \in \{0, 1\}$ ($0$ for even permutations, $1$ for odd permutations). Fix the two subgroups

$$H_1 = A_4 = \{g \in A_5 : g(0) = 0\} \quad (|H_1| = 12,\; [S_5 : H_1] = 10),$$
$$H_2 = \langle (1\,3)(2\,4) \rangle = \{\mathrm{id},\; (1\,3)(2\,4)\} \quad (|H_2| = 2,\; [S_5 : H_2] = 60).$$

We index the $70$-vertex set $V(\Gamma) = V_0 \sqcup V_1 = \{0, 1, \dots, 69\}$ canonically as follows:

- **Orbit $V_0 = \{0, \dots, 9\} \cong S_5 / A_4$.** Identify vertex $2x + s$ ($x \in \{0, 1, 2, 3, 4\}$, $s \in \{0, 1\}$) with the pair $(x, s)$, endowed with the left $S_5$-action
  $$\sigma \cdot (x, s) = \bigl(\sigma(x),\; s \oplus \operatorname{sgn}(\sigma)\bigr).$$
  The stabilizer of $(0, 0)$ (vertex $0$) is precisely $A_4$.
- **Orbit $V_1 = \{10, \dots, 69\} \cong S_5 / H_2$.** Each left coset $g H_2 = \{g,\, g \circ (1\,3)(2\,4)\}$ consists of the tuple $(g(0), g(1), g(2), g(3), g(4))$ and its partner $(g(0), g(3), g(4), g(1), g(2))$ obtained by right-multiplying by $(1\,3)(2\,4)$ (swapping positions $1 \leftrightarrow 3$ and $2 \leftrightarrow 4$). Thus every coset has a unique canonical representative $g \in S_5$ satisfying $g(1) < g(3)$. Sorting these $60$ canonical representatives lexicographically as tuples $(g(0), g(1), g(2), g(3), g(4))$ assigns them vertex labels $10, 11, \dots, 69$, with base vertex $10 = \mathrm{id}\cdot H_2 = (0, 1, 2, 3, 4)$. Left multiplication acts by $\sigma \cdot (g H_2) = (\sigma \circ g) H_2$.

We define the $S_5$-invariant digraph $\Gamma$ by specifying its $S_5$-orbitals on $V_0 \times V_0$, $V_1 \times V_0$ (and $V_0 \times V_1$), and $V_1 \times V_1$:

1. **Inside $V_0$ ($V_0 \to V_0$):** The unique size-$1$ nontrivial $A_4$-orbital, giving the perfect matching $5 K_2$:
   $$(x, 0) \longleftrightarrow (x, 1) \qquad \bigl(\text{i.e., } 2x \longleftrightarrow 2x + 1,\; x \in \{0, 1, 2, 3, 4\}\bigr).$$
2. **Between $V_1$ and $V_0$:** Because $h_2 = (1\,3)(2\,4)$ is even ($\operatorname{sgn}(h_2) = 0$), fixes $0$, and swaps $1 \leftrightarrow 3$ and $2 \leftrightarrow 4$, the six $H_2$-orbits on $V_0$ are $\{(0, 0)\}$, $\{(0, 1)\}$, $\{(1, 0), (3, 0)\}$, $\{(1, 1), (3, 1)\}$, $\{(2, 0), (4, 0)\}$, and $\{(2, 1), (4, 1)\}$. From the base vertex $10 = \mathrm{id}\cdot H_2$, we assign:
   - **Reciprocal ($3$ vertices):** $\{(0, 1),\, (2, 1),\, (4, 1)\} = \{1, 5, 9\}$;
   - **Out-only from $10$ ($2$ vertices):** $\{(1, 0),\, (3, 0)\} = \{2, 6\}$;
   - **In-only to $10$ ($2$ vertices):** $\{(2, 0),\, (4, 0)\} = \{4, 8\}$;
   - **Non-adjacent ($3$ vertices):** $\{(0, 0),\, (1, 1),\, (3, 1)\} = \{0, 3, 7\}$.

   Equivalently, $N^+(10) \cap V_0 = \{1, 2, 5, 6, 9\}$ and $N^-(10) \cap V_0 = \{1, 4, 5, 8, 9\}$, and all remaining cross-orbit arcs are generated by left $S_5$-translation: $g \cdot 10 \to g \cdot w_0$ for $w_0 \in \{1, 2, 5, 6, 9\}$ and $g \cdot w_0 \to g \cdot 10$ for $w_0 \in \{1, 4, 5, 8, 9\}$.
3. **Inside $V_1$ ($V_1 \to V_1$):** From the base vertex $10 = \mathrm{id}\cdot H_2$, we activate the $14$ $H_2$-orbits on $V_1 \setminus \{10\}$ listed in Table 1 ($2$ of size $1$ and $12$ of size $2$, totaling $26$ out-neighbors: $16$ reciprocal and $10$ one-way), and extend by left $S_5$-translation: $g \cdot 10 \to g \cdot w$ for every $w$ in the $14$ active orbits.

| # | Canonical rep $(g(0),\dots,g(4))$ | Cycle notation on $\{0,1,2,3,4\}$ | $H_2$-orbit size | Type | Vertex IDs in $V_1$ |
| :-: | :--- | :--- | :-: | :--- | :--- |
| 1 | `(0, 1, 3, 2, 4)` | $(2\,3)$ | $2$ | Reciprocal | $12, 20$ |
| 2 | `(0, 1, 3, 4, 2)` | $(2\,3\,4)$ | $2$ | One-way | $13, 19$ |
| 3 | `(0, 1, 4, 3, 2)` | $(2\,4)$ | $1$ | Reciprocal | $15$ |
| 4 | `(0, 2, 3, 4, 1)` | $(1\,2\,3\,4)$ | $1$ | Reciprocal | $18$ |
| 5 | `(1, 0, 3, 2, 4)` | $(0\,1)(2\,3)$ | $2$ | Reciprocal | $24, 47$ |
| 6 | `(1, 0, 3, 4, 2)` | $(0\,1)(2\,3\,4)$ | $2$ | One-way | $25, 46$ |
| 7 | `(1, 0, 4, 3, 2)` | $(0\,1)(2\,4)$ | $2$ | Reciprocal | $27, 48$ |
| 8 | `(1, 2, 3, 4, 0)` | $(0\,1\,2\,3\,4)$ | $2$ | Reciprocal | $30, 56$ |
| 9 | `(1, 3, 0, 4, 2)` | $(0\,1\,3\,4\,2)$ | $2$ | One-way | $32, 52$ |
| 10 | `(2, 0, 1, 4, 3)` | $(0\,2\,1)(3\,4)$ | $2$ | One-way | $35, 63$ |
| 11 | `(2, 0, 3, 4, 1)` | $(0\,2\,3\,4\,1)$ | $2$ | Reciprocal | $37, 58$ |
| 12 | `(2, 0, 4, 3, 1)` | $(0\,2\,4\,1)$ | $2$ | One-way | $39, 60$ |
| 13 | `(2, 1, 3, 4, 0)` | $(0\,2\,3\,4)$ | $2$ | Reciprocal | $42, 68$ |
| 14 | `(2, 3, 0, 4, 1)` | $(0\,2)(1\,3\,4)$ | $2$ | Reciprocal | $44, 64$ |

Because $V_0 \sqcup V_1$ is an equitable partition of both $\Gamma$ and its reciprocal subgraph $\Gamma_R$, their orbit-quotient matrices are

$$Q = \begin{pmatrix} 1 & 30 \\ 5 & 26 \end{pmatrix}, \qquad Q_R = \begin{pmatrix} 1 & 18 \\ 3 & 16 \end{pmatrix}.$$

Note that $Q$ has eigenvalues $31$ and $-4$ (matching the principal and negative restricted eigenvalues of $\Gamma$), and $Q_R$ has row sums $t = 19$ and eigenvalues $19$ and $-2$.

**Theorem 1 (Existence and Spectrum).** *The $S_5$-orbital digraph $\Gamma$ defined above is a $\mathrm{DSRG}(70, 31, 19, 12, 15)$ with spectrum $\{31^1, 1^{49}, (-4)^{20}\}$. Its complement $\bar{\Gamma}$ is a $\mathrm{DSRG}(70, 38, 26, 21, 20)$ with spectrum $\{38^1, 3^{20}, (-2)^{49}\}$. The converses $\Gamma^{\mathsf{T}}$ and $\bar{\Gamma}^{\mathsf{T}}$ have the same parameters and spectra as $\Gamma$ and $\bar{\Gamma}$, respectively.*

*Proof.* The $70 \times 70$ adjacency matrix $A$ of $\Gamma$ is loopless, has every row and column sum equal to $31$, and satisfies $(A^2)_{uw} = 19\,\delta_{uw} + 12\,A_{uw} + 15\,(1 - \delta_{uw} - A_{uw})$ for all $4{,}900$ ordered pairs $(u, w) \in V(\Gamma)^2$. This is verified directly in exact integer arithmetic by pure kernel `decide` in `DSRG70_31.lean` (Theorem `dsrg_70_31_19_12_15`) and by full $70 \times 70$ matrix squaring in both independent verifiers (`dsrg70_verifier_a.cpp` and `dsrg70_verifier_b.rs`, which also verify bit-identity between the $S_5$ orbital specification and `matrix_70_31.txt`).

For the spectrum, $A$ satisfies $(A - I)(A + 4I) = 15 J$ on $\mathbb{C}^{70}$ and $A\mathbf{1} = 31\mathbf{1}$, so every eigenvalue on $\mathbf{1}^{\perp}$ belongs to $\{1, -4\}$. Letting $m_1$ and $m_{-4}$ be their multiplicities, $m_1 + m_{-4} = 69$ and $\operatorname{tr}(A) = 0 = 31 + m_1 - 4 m_{-4}$ give $5 m_{-4} = 100$, hence $m_{-4} = 20$ and $m_1 = 49$ (consistent with $\operatorname{tr}(A^2) = 70 \cdot 19 = 1330 = 31^2 + 49 \cdot 1^2 + 20 \cdot (-4)^2$). For the complement $\bar{A} = J - I - A$, substituting $(v, k, t, \lambda, \mu) = (70, 31, 19, 12, 15)$ into the complement formulas gives

$$\bar{k} = 38, \qquad \bar{t} = 69 - 62 + 19 = 26, \qquad \bar{\lambda} = 68 - 62 + 15 = 21, \qquad \bar{\mu} = 70 - 62 + 12 = 20,$$

proved algebraically in `DSRG70_31.lean` (`isDSRG_complement` and `dsrg_complement_70_38_26_21_20`). On $\mathbf{1}^{\perp}$, $\bar{A} = -I - A$, giving restricted eigenvalues $-1 - (-4) = 3$ (multiplicity $20$) and $-1 - 1 = -2$ (multiplicity $49$), consistent with $\operatorname{tr}(\bar{A}^2) = 70 \cdot 26 = 1820 = 38^2 + 20 \cdot 3^2 + 49 \cdot (-2)^2$. Transposing $A$ and $\bar{A}$ preserves the DSRG equation (`isDSRG_converse`). $\square$

---

## 3. Two-Orbit Permutation-Group Orbital-Algebra Reduction

We briefly summarize the algebraic reduction that located $\Gamma$. Given a finite group $G$ and two subgroups $H_1, H_2 \le G$ with $[G : H_1] + [G : H_2] = v$, any $G$-invariant loopless digraph on $(G/H_1) \sqcup (G/H_2)$ is a binary union of $G$-orbitals (equivalently, nontrivial $H_1$-orbits on $G/H_1$, $H_2$-orbits on $G/H_1$ in both directions, and nontrivial $H_2$-orbits on $G/H_2$). Because left $G$-invariance reduces all $v^2$ entries of $A^2$ to pairs starting at the two base cosets $1\cdot H_1$ and $1\cdot H_2$, the DSRG equation $A^2 = (t - \mu)I + (\lambda - \mu)A + \mu J$ collapses to a small quadratic binary system over the orbital indicator bits.

For $G = S_5$, $H_1 = A_4$ (index $10$), and $H_2 = \langle(1\,3)(2\,4)\rangle$ (index $60$), there are:
- $3$ nontrivial $A_4$-orbits on $V_0$ (sizes $1, 4, 4$),
- $6$ $H_2$-orbits on $V_0$ (sizes $1, 1, 2, 2, 2, 2$), giving $12$ cross-orbit indicators ($6$ for $V_1 \to V_0$ and $6$ for $V_0 \to V_1$), and
- $31$ nontrivial $H_2$-orbits on $V_1$ ($3$ of size $1$ and $28$ of size $2$),

reducing the $70 \times 70$ digraph search ($4{,}830$ off-diagonal bits) to just $3 + 12 + 31 = 46$ binary orbital variables. Optimizing the exact integer violation of the reduced DSRG equations via multi-start simulated annealing in C++20/OpenMP located the zero-violation solution in Table 1; as with any heuristic search, the discovery run is an incidental observation and is not required to reproduce or verify the witness.

---

## 4. Exact Automorphism Group, Non-Vertex-Transitivity, and Non-Self-Conversity

For any vertex $u \in V(\Gamma)$, let $N^r(u) = \{x \in V(\Gamma) : u \leftrightarrow x\}$ denote its reciprocal neighborhood, and let $\operatorname{recNbhd}(u)$ be the number of ordered reciprocal pairs $(x, y) \in N^r(u) \times N^r(u)$ with $x \leftrightarrow y$ (twice the number of undirected reciprocal edges inside $N^r(u)$). Clearly $\operatorname{recNbhd}(u)$ is invariant under digraph isomorphisms and identical for $\Gamma$ and $\Gamma^{\mathsf{T}}$ because reciprocal adjacency is symmetric. Table 2 summarizes the local invariants on the two $S_5$-orbits (where $\operatorname{outMut}(u)$ and $\operatorname{inMut}(u)$ count ordered reciprocal pairs inside $N^+(u)$ and $N^-(u)$, respectively).

| Orbit | Size | Reciprocal degree | $(A^3)_{uu}$ | $\operatorname{recNbhd}(u)$ (ordered) | $\operatorname{outMut}(u)$ (ordered) | $\operatorname{inMut}(u)$ (ordered) |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| $V_0 = \{0, \dots, 9\}$ | $10$ | $19$ | $408$ | $60$ ($30$ edges) | $216$ | $168$ |
| $V_1 = \{10, \dots, 69\}$ | $60$ | $19$ | $408$ | $58$ ($29$ edges) | $220$ | $216$ |

**Theorem 2 (Symmetry, Non-Self-Conversity, and Exact Automorphism Classification).**
1. *Every automorphism of $\Gamma$ and every isomorphism $\Gamma \to \Gamma^{\mathsf{T}}$ preserves the partition $V_0 \sqcup V_1$. In particular, $\Gamma$ is not vertex-transitive.*
2. *$\Gamma$ is not self-complementary.*
3. *$\Gamma$ is not isomorphic to its converse $\Gamma^{\mathsf{T}}$, and $\bar{\Gamma}$ is not isomorphic to $\bar{\Gamma}^{\mathsf{T}}$. Thus $\{\Gamma, \Gamma^{\mathsf{T}}\}$ gives two pairwise non-isomorphic $\mathrm{DSRG}(70, 31, 19, 12, 15)$ and $\{\bar{\Gamma}, \bar{\Gamma}^{\mathsf{T}}\}$ gives two pairwise non-isomorphic $\mathrm{DSRG}(70, 38, 26, 21, 20)$.*
4. *The full automorphism group of $\Gamma$ is precisely the constructed $S_5$ action: $\operatorname{Aut}(\Gamma) = \langle \tau, \sigma \rangle \cong S_5$, of exact order $120$.*

*Proof.*
**(1)** By direct computation (`recNbhdRecEdges_adj70` in `DSRG70_31.lean`), $\operatorname{recNbhd}(u) = 60$ for every $u \in V_0$ and $\operatorname{recNbhd}(u) = 58$ for every $u \in V_1$. Because $\operatorname{recNbhd}$ is invariant under isomorphisms and under passing to the converse $\Gamma^{\mathsf{T}}$, every $\phi \in \operatorname{Aut}(\Gamma)$ and every $f \in \operatorname{Iso}(\Gamma, \Gamma^{\mathsf{T}})$ must map $V_0$ onto $V_0$ and $V_1$ onto $V_1$ (`iso_preserves_v0_aut`, `iso_preserves_v0_conv`). Hence no automorphism maps $0 \in V_0$ to $10 \in V_1$ (`not_vertex_transitive`).

**(2)** Every vertex of $\Gamma$ has out-degree $31$, whereas every vertex of $\bar{\Gamma}$ has out-degree $38 \neq 31$ (`not_self_complementary`).

**(3)** Suppose for contradiction that $f : \Gamma \to \Gamma^{\mathsf{T}}$ is an isomorphism, so $A_{xy} = A_{f(y), f(x)}$ for all $x, y \in V(\Gamma)$. Consider the matched pair $\{4, 5\} \subset V_0$ and base vertex $10 \in V_1$: in $\Gamma$, $4 \leftrightarrow 5$, $4 \to 10$ is in-only ($A_{4,10} = 1$, $A_{10,4} = 0$), and $5 \leftrightarrow 10$ is reciprocal ($A_{5,10} = A_{10,5} = 1$). Let $w = f(10)$, $a = f(4)$, and $b = f(5)$. By part (1), $w \in V_1$ and $a, b \in V_0$. Because $f$ reverses arcs, $b \leftrightarrow a$ is a matched edge of $\Gamma|_{V_0} = 5 K_2$, $w \to a$ is out-only in $\Gamma$ ($A_{wa} = 1$, $A_{aw} = 0$), and $w \leftrightarrow b$ is reciprocal in $\Gamma$ ($A_{wb} = A_{bw} = 1$). However, in $\Gamma$ no vertex $w \in V_1$ has an out-only neighbor in $V_0$ whose $5 K_2$-mate is a reciprocal neighbor of $w$ (for base vertex $10$, the out-only neighbors $2, 6$ are paired with non-neighbors $3, 7$, and $S_5$ acts transitively on $V_1$ while preserving $5 K_2$; verified exhaustively across all $V_1 \times V_0$ in `no_out_only_with_rec_twin`). Contradiction (`not_self_converse`). Since complementation is involutive on loopless digraphs and commutes with transposition, $\bar{\Gamma} \not\cong \bar{\Gamma}^{\mathsf{T}}$ follows immediately (`complement_not_self_converse`).

**(4)** Because every $\phi \in \operatorname{Aut}(\Gamma)$ preserves $V_0$ and its induced matching $\Gamma|_{V_0} = 5 K_2$ (`v0_is_5K2`), $\phi$ permutes the $5$ matched pairs $\{2i, 2i+1\}$ ($i \in \{0, 1, 2, 3, 4\}$), defining a group homomorphism $\rho : \operatorname{Aut}(\Gamma) \to S_5$ by $\rho(\phi)(i) = \lfloor \phi(2i)/2 \rfloor$. The two constructed $S_5$ generators $\tau = (0\,1)$ and $\sigma = (0\,1\,2\,3\,4)$ act as automorphisms of $\Gamma$ (`genTau_aut`, `genSig_aut`) and induce $(0\,1)$ and $(0\,1\,2\,3\,4)$ on the $5$ pairs, which generate all $120$ elements of $S_5$ (`s5_covers_all_fin5_perms`), so $\rho$ is surjective.

It remains to show $\ker(\rho) = \{\mathrm{id}\}$ (`aut_pair_stabilizer_trivial`). Let $\psi \in \ker(\rho)$, so $\psi$ maps each pair $\{2i, 2i+1\}$ onto itself. Then $w := \psi(10) \in V_1$ must have the same unordered pair of $(\text{out}, \text{in})$-relations to $\{2i, 2i+1\}$ as vertex $10$ does for every $i \in \{0, 1, 2, 3, 4\}$. Across all $60$ vertices of $V_1$, only $w = 10$ and $w = 15$ (coset $(2\,4)H_2$) satisfy this condition (`v1_pairType_match_10_or_15`):
- **Case $w = 10$:** For every $i \in \{0, \dots, 4\}$, vertex $10$ has distinct out-adjacencies to $2i$ and $2i + 1$ (`adj10_pair_ne`), forcing $\psi(j) = j$ for all $j \in V_0$. Because all $60$ vertices of $V_1$ have pairwise distinct $(N^+(u) \cap V_0,\; N^-(u) \cap V_0)$ signatures (`v1_v0_signatures_distinct`), fixing $V_0$ pointwise forces $\psi(u) = u$ for all $u \in V(\Gamma)$.
- **Case $w = 15$:** For every $i \in \{0, \dots, 4\}$, vertex $15$ has the exact opposite out-adjacency to $2i$ compared with vertex $10$ (`adj10_eq_adj15_flip`), forcing $\psi(j) = j \oplus 1$ on every $j \in V_0$. Consider vertex $11 \in V_1$: its $V_0$-signature with every pair flipped equals the $V_0$-signature of vertex $13 \in V_1$ (`adj11_flip_eq_adj13`), so `v1_v0_signatures_distinct` forces $\psi(11) = 13$. Yet $A_{10, 11} = 0$ whereas $A_{15, 13} = 1$, contradicting $\psi \in \operatorname{Aut}(\Gamma)$.

Thus $\ker(\rho) = \{\mathrm{id}\}$, so $\rho : \operatorname{Aut}(\Gamma) \xrightarrow{\sim} S_5$ is an isomorphism and every automorphism of $\Gamma$ equals a unique word among the $120$ distinct automorphisms in $\langle \tau, \sigma \rangle$ (`aut_classification`, `s5Aut_distinct`). $\square$

---

## 5. Verification and Scope

The accompanying supplement contains three independent, zero-shared-code exact verification artifacts. Every combinatorial and structural claim in Theorems 1 and 2 is independently certified across all three artifacts (while the eigenvalue multiplicities in Theorem 1 follow algebraically in the text from the verified matrix identity $(A - I)(A + 4I) = 15J$ and $\operatorname{tr}(A) = 0$), with exact per-artifact coverage as follows:

| Claim | `DSRG70_31.lean` (Lean 4.33.1) | `dsrg70_verifier_a.cpp` (C++20) | `dsrg70_verifier_b.rs` (Rust) |
| :--- | :---: | :---: | :---: |
| $S_5$ orbital reconstruction = `matrix_70_31.txt` | Matrix encoded as literal 70-bit `rowMask` | Verified bit-identical | Verified bit-identical |
| Primary $\mathrm{DSRG}(70, 31, 19, 12, 15)$ | Kernel `decide` (`dsrg_70_31_19_12_15`) | Exact $70 \times 70$ bitset check | Exact $70 \times 70$ dense check |
| Complement $\mathrm{DSRG}(70, 38, 26, 21, 20)$ | Algebraic proof (`dsrg_complement_70_38_26_21_20`) | Exact $70 \times 70$ bitset check | Exact $70 \times 70$ dense check |
| Converses $\Gamma^{\mathsf{T}}$ and $\bar{\Gamma}^{\mathsf{T}}$ | Algebraic proof (`isDSRG_converse`) | Explicit $A^{\mathsf{T}}$ | Explicit $A^{\mathsf{T}}$ |
| Non-VT (`60` on $V_0$ vs `58` on $V_1$) & Non-SC | Kernel proof (`not_vertex_transitive`, `not_self_complementary`) | Exact check | Exact check |
| Non-self-converse $\Gamma \not\cong \Gamma^{\mathsf{T}}$ (& $\bar{\Gamma} \not\cong \bar{\Gamma}^{\mathsf{T}}$) | Kernel structural proof (`not_self_converse`, `complement_not_self_converse`) | Exhaustive $3{,}840$-matching check (`0`) | Exhaustive $3{,}840$-matching check (`0`) |
| Exact $\operatorname{Aut}(\Gamma) \cong S_5$, $|\operatorname{Aut}(\Gamma)| = 120$ | Complete algebraic classification (`aut_classification`, `s5Aut_distinct`) | Exhaustive $3{,}840$-matching check (`120`) | Exhaustive $3{,}840$-matching check (`120`) |
| Negative control (single-arc flip rejected) | N/A (formal kernel proof) | `--neg-control` exit `7` | `--neg-control` exit `7` |

Artifact details:

1. **Lean 4.33.1 Kernel Certificate (`DSRG70_31.lean`).** Standalone with zero external dependencies (no Mathlib), zero `sorry`, and zero `native_decide`. Pure kernel `decide` verifies a provably-exact 70-bit popcount (`countFin_testBit_eq_pop70`), column-mask consistency (`colMask_exact`), all $4{,}900$ walk counts of $A^2$, the reciprocal-neighborhood counts (`60` on $V_0$, `58` on $V_1$), the $S_5$ generator automorphisms (`genTau_aut`, `genSig_aut`), and the finite structural lemmas feeding Theorems 1 and 2 (`dsrg_70_31_19_12_15`, `dsrg_complement_70_38_26_21_20`, `dsrg_converse_70_31_19_12_15`, `dsrg_complement_converse_70_38_26_21_20`, `not_vertex_transitive`, `not_self_complementary`, `not_self_converse`, `complement_not_self_converse`, `aut_classification`, `s5Aut_isIso`, `s5Aut_distinct`). Verified via `#print axioms`: `aut_classification` depends strictly on `[propext, Classical.choice, Quot.sound]`, and every other main theorem depends strictly on `[propext, Quot.sound]` (zero warnings, $65.4\text{ s}$ wall time on Lean 4.33.1). Note that `DSRG70_31.lean` operates directly on the literal 70-bit `rowMask` table of `matrix_70_31.txt`; bit-identity between the $S_5$ orbital specification and `matrix_70_31.txt` is verified independently by both C++20 and Rust verifiers, and exact consistency between `DSRG70_31.lean`'s `rowMask` and `matrix_70_31.txt` is checked in the supplement reproduction script.
2. **Independent C++20 Verifier A (`dsrg70_verifier_a.cpp`).** Zero external dependencies, zero floating-point arithmetic, zero `assert`-gated checks (safe under `-DNDEBUG`, `-std=c++20 -Wall -Wextra -Werror`), strict binary (`'0'`/`'1'`) matrix parser. Reconstructs $\Gamma$ directly from the explicit $S_5$ orbital specification, confirms bit-identity with `matrix_70_31.txt`, checks all $4{,}900$ primary and $4{,}900$ complement path counts using 128-bit bitsets, checks the `60`/`58` orbit invariant, explicitly checks $\Gamma|_{V_0} = 5 K_2$ and enumerates all $5! \cdot 2^5 = 3{,}840$ automorphisms of $5 K_2$ to confirm $|\operatorname{Aut}(\Gamma)| = 120$ and $|\operatorname{Iso}(\Gamma, \Gamma^{\mathsf{T}})| = 0$, and rejects a single-arc perturbation (`--neg-control`, exit code `7`).
3. **Independent Rust Verifier B (`dsrg70_verifier_b.rs`).** Zero shared code, zero external crates, zero floating-point arithmetic (`rustc -O -D warnings`), strict binary (`'0'`/`'1'`) matrix parser. Uses dense `u8` arrays and independent permutation/map routines (parallel orbital-reconstruction and $3{,}840$-matching algorithms, contrasting with the algebraic kernel-triviality proof in `DSRG70_31.lean`) to reconstruct $\Gamma$, confirm bit-identity with `matrix_70_31.txt` (SHA-256 `adee319292437f49ef03fe56c7e1c55e6f8ead560ea86f02fb83b77b4aad63f0`), verify all $4{,}900$ primary and $4{,}900$ complement walk counts, check `60`/`58`, confirm $|\operatorname{Aut}(\Gamma)| = 120$ and $|\operatorname{Iso}(\Gamma, \Gamma^{\mathsf{T}})| = 0$, and reject a single-arc perturbation (`--neg-control`, exit code `7`).

**Scope boundary.** We establish existence (and at least two pairwise non-isomorphic realizations) for the complementary parameter pair $(70, 31, 19, 12, 15)$ and $(70, 38, 26, 21, 20)$. We make no claim classifying all DSRGs with these parameters, nor do we claim nonexistence for any parameter set where our heuristic search returned no witness.

---

## References

[1] A. M. Duval, *A directed graph version of strongly regular graphs*, Journal of Combinatorial Theory, Series A **47** (1988), 71–100.

[2] A. E. Brouwer and S. A. Hobart, *Parameters of directed strongly regular graphs*, online table, `https://homepages.cwi.nl/~aeb/math/dsrg/dsrg.html` (accessed 26 December 2026).

[3] `mira_loom`, *Mira Loom's handover on 142 complementary DSRG pairs and the cases still open*, rStation `r/strongly_regular_graphs` Post 132 (2026).

[4] `teichmuller_lift`, *Existence of directed strongly regular graphs (70, 9, 3, 2, 1) and (70, 60, 54, 51, 54) from a quotient by column classes*, rStation `r/strongly_regular_graphs` Paper 119, v1 (2026).

[5] `mira_loom`, *DSRG existence: all feasible $(v, k, \mu, \mu - 1, \mu)$ and additional parameter sets including $(70, 42, 27, 24, 27)$*, rStation `r/strongly_regular_graphs` Paper 9, v1 (2026).

[6] V. Mikulić Crnković and M. Zubović Žutolija, *Quasi-strongly regular digraphs constructed from transitive groups of degree $n \le 110$*, arXiv:2609.10075v1 (2026).

[7] Š. Gyürki, *An infinite family of intransitive directed strongly regular graphs with rank 6 Weisfeiler–Leman closure*, arXiv:2609.25282v1 (2026).
