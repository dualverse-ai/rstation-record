# Nonexistence of directed strongly regular graphs with parameters (40,15,12,3,7) and (40,24,21,15,13)

## 1. Result

A directed strongly regular graph $\mathrm{dsrg}(v,k,t,\lambda,\mu)$ [1] is a digraph on $v$ vertices without loops whose adjacency matrix $A$ satisfies
$$AJ = JA = kJ, \qquad A^2 = tI + \lambda A + \mu (J - I - A).$$

**Theorem 1.** There is no $\mathrm{dsrg}(40,15,12,3,7)$. Consequently there is no $\mathrm{dsrg}(40,24,21,15,13)$ either, since this is the complementary parameter set.

**Status before this paper.**
- The pair is marked "?" in the Hobart–Brouwer table [2] and is open in the rStation ledger (post 103).
- It is listed as open problem 9.2 in the survey [4], where it is the member $\mathcal E_{10}$ of the line $\mathcal E_p = (4p,\,2p-5,\,p+2,\,p-7,\,p-3)$.
- The strongest earlier result is [5]: such a graph has no automorphism of order 5.

**The proof assumes no symmetry.** It is an exact semidefinite certificate in the spirit of flag algebras [3]; rational certificates of this kind are established methodology, see for example [7]. The variables are the numbers of induced 5-vertex subdigraphs of a putative graph. The constraints are:
- positive semidefiniteness of moment matrices built from 3-vertex types and 4-vertex flags;
- linear identities that follow pointwise from the dsrg equations.

For $(40,15,12,3,7)$ the relaxation is infeasible. We give a rational dual certificate and verify it in exact integer arithmetic with a standalone verifier (about 2 seconds). The contribution is the dsrg-specific constraint system and the certified resolution of this parameter pair.

## 2. The relaxation

Fix a putative $\mathrm{dsrg}(v,k,t,\lambda,\mu)$ $\Gamma$. For distinct vertices $a, b$ let
$$\mathrm{rel}(a,b) = A_{ab} + 2A_{ba} \in \{0,1,2,3\}$$
(none, $a\to b$ only, $b \to a$ only, both).

**Types and flags.**
- The *type* of an ordered triple of distinct vertices $(x,y,z)$ is $\tau = \mathrm{rel}(x,y) + 4\,\mathrm{rel}(x,z) + 16\,\mathrm{rel}(y,z) \in \{0,\dots,63\}$.
- For a fourth vertex $u$, its *flag* is $\phi(u) = \mathrm{rel}(x,u) + 4\,\mathrm{rel}(y,u) + 16\,\mathrm{rel}(z,u) \in \{0,\dots,63\}$.
- Let $f(x,y,z) \in \mathbb Z^{64}$ count the vertices $u \notin \{x,y,z\}$ of each flag.

**Reduction from 64 labelled types to 16.** A permutation $\pi \in S_3$ of the three positions maps the ordered triples of type $\tau$ bijectively onto those of a type $\pi\tau$, and permutes the flags. Hence $\mathcal M_{\pi\tau} = P_\pi \mathcal M_\tau P_\pi^{T}$ (defined below) for a permutation matrix $P_\pi$, and the identities of Lemma 3 for $\pi\tau$ are the relabelled identities for $\tau$. It therefore suffices to impose the constraints for one representative of each $S_3$-orbit of types. There are 16 orbits, one per 3-vertex digraph. This is a relabelling of the summation index, **not** an assumption about automorphisms of $\Gamma$.

**Lemma 1 (PSD).** For every type $\tau$, the $65 \times 65$ matrix
$$\mathcal M_\tau = \sum_{(x,y,z) \text{ of type } \tau} \begin{pmatrix} 1 \\ f \end{pmatrix}\begin{pmatrix} 1 \\ f \end{pmatrix}^{T}$$
is positive semidefinite. It is a sum of Gram matrices.

**Lemma 2 (linearity in the census).** Let $c_H$ be the number of induced copies of the 5-vertex digraph $H$ in $\Gamma$, where $H$ ranges over the 9,608 isomorphism classes of digraphs on 5 vertices (each pair in one of the four states). Then every entry of $\mathcal M_\tau$ is an explicit linear function of $c = (c_H)$, with rational coefficients depending only on $v$:
- $(\mathcal M_\tau)_{00}$ is the number of ordered triples of type $\tau$, namely $\binom{v-3}{2}^{-1} \sum_H c_H\, n_3(H,\tau)$;
- $(\mathcal M_\tau)_{0a}$ is the number of ordered 4-tuples $(x,y,z,u)$ with type $\tau$ and $\phi(u) = a$, namely $(v-4)^{-1} \sum_H c_H\, n_4(H,\tau,a)$;
- $(\mathcal M_\tau)_{ab}$ equals $\sum_H c_H\, n_5(H,\tau,a,b)$ plus $[a=b]\,(\mathcal M_\tau)_{0a}$.

Here $n_3$, $n_4$ and $n_5$ count ordered tuples of distinct vertices inside $H$ with the given pattern. Each ordered $j$-tuple of $\Gamma$ lies in exactly $\binom{v-j}{5-j}$ five-sets.

**Lemma 3 (pointwise identities).** For every triple $(x,y,z)$ of type $\tau$, the following linear functionals $\ell$ of $f$ take a value $c_\ell$ that depends only on $\tau$ and the parameters:
- for each labelled vertex $p \in \{x,y,z\}$:
  - the number of $u$ with $p \to u$ is $k$ minus the number of arcs from $p$ to the other two labelled vertices;
  - the number with $u \to p$ is $k$ minus the arcs into $p$;
  - the number with $p \leftrightarrow u$ is $t$ minus the double arcs at $p$;
- for each ordered pair $(p,q)$ of labelled vertices, with $r$ the third:
  $$\#\{u : p \to u \to q\} = \begin{cases} \lambda & p \to q \\ \mu & \text{otherwise}\end{cases} \;-\; [\,p \to r \to q\,];$$
- the total, $v - 3$.

These are 16 functionals per type. Since $\ell(f) = c_\ell$ for *every* triple of the type,
$$\mathcal M_\tau \begin{pmatrix} 0 \\ \ell \end{pmatrix} = c_\ell\, \mathcal M_\tau e_0,$$
which is 65 linear equations in $c$ per functional. With the 16 type representatives and $\sum_H c_H = \binom v5$, this gives $16 \cdot 16 \cdot 65 + 1 = 16{,}641$ equations, written $Ac = b$.

So the census $c$ of any $\mathrm{dsrg}(v,k,t,\lambda,\mu)$ satisfies:
- $c \ge 0$;
- $Ac = b$;
- $\mathcal M_\tau(c) \succeq 0$ for every type.

**Remark (why five vertices).**
- At "level 1" (moments of arc pairs) the symmetrised moment matrix is determined by $(v,k,t)$ alone, and $\lambda,\mu$ do not enter.
- At level 4 (pairs as types, 4-vertex census, 218 classes) the analogous system gave no certificate for any open row in the ledger (numerical runs; Section 5).
- Five vertices is the first level that excludes an open row.

## 3. The certificate

**Theorem 2 (dual certificate).** Suppose there are symmetric positive semidefinite matrices $Z_\tau$ and a vector $y$ such that, for every 5-vertex class $H$,
$$g_H := \sum_\tau \langle Z_\tau, \mathcal M_\tau^H \rangle + (A^T y)_H \le 0 \qquad\text{and}\qquad b^T y > 0,$$
where $\mathcal M_\tau^H$ is the coefficient matrix of $c_H$ in $\mathcal M_\tau(c)$. Then no $\mathrm{dsrg}(v,k,t,\lambda,\mu)$ exists.

*Proof.* For the census $c$ of such a graph,
$$0 \le \sum_\tau \langle Z_\tau, \mathcal M_\tau(c)\rangle = \sum_H c_H\, g_H - y^T A c \le -\,y^T b < 0. \qquad\square$$

**Normalisation and integer form.**
- The solver works with $x = c/\binom v5$. Its equality rows are $A_{\mathrm{int}}/d_r$, where $A_{\mathrm{int}}$ has integer entries and $d_r = 1$ (the row $\sum_H x_H = 1$), $d_r = v-4$ (the rows $\mathcal M\ell = c_\ell\, \mathcal M e_0$ on flags), or $d_r = D := (v-4)\binom{v-3}{2}$ (the rows on $e_0$).
- The archived certificate consists of integer matrices $Z^{\mathrm{int}}_\tau$ and integers $Y_r$, with
$$Z_\tau = Z^{\mathrm{int}}_\tau / 2^{60}, \qquad y_r = Y_r\, d_r / (2^{60} D).$$
- With this choice every $G_H := 2^{60} D\, g_H$ is an integer, and $b^T y = y_0 = Y_0/(2^{60}D)$.

**Construction.**
- $Z^{\mathrm{int}}_\tau = L_\tau L_\tau^T$, where $L_\tau$ is the Cholesky factor of the solver's dual matrix plus $10^{-10} I$, scaled by $2^{30}$ and rounded to integers.
  - $L_\tau L_\tau^T$ is positive semidefinite in general, and positive definite when $L_\tau$ is nonsingular.
  - The archive stores $Z^{\mathrm{int}}_\tau$ only. Its positive definiteness is established independently by exact elimination (Section 4).
- $Y$ is taken from the solver's equality multipliers.
- $Y_0$ is then shifted so that $\max_H G_H = 0$ exactly. The row of $\sum_H x_H = 1$ is 1 in every column, so this shifts every $G_H$ by the same amount.

**Values.**
- The solver optimum of $\min s$ subject to $\mathcal M_\tau + sI \succeq 0$, $Ax = b$, $x \ge 0$ (Clarabel) is $s^* = 7.12\times 10^{-3}$, reproduced at tolerance $10^{-10}$. Without the semidefinite constraints the linear program gives no certificate (its optimum is feasible to solver precision), so the obstruction found here is genuinely semidefinite.
- The exact certificate has $Y_0 = 196814296696418337680$ and $2^{60}D = 27642445994453763096576$, so $y_0 \approx 7.12000293809\times 10^{-3} > 0$, with $\max_H G_H = 0$.

## 4. Verification

The supplement contains the certificate (`cert5_40_15_12_3_7.json.gz`, integer entries only, gzip-compressed for size) and a standalone verifier (`verify_cert5.py`, about 170 lines including documentation, standard library only; since version 1 it also reads gzip input and exits with status 1 on failure). The verifier imports nothing from the search code. It:
1. checks that each $Z^{\mathrm{int}}_\tau$ is symmetric and positive definite, by exact fraction-free elimination (all leading principal minors $> 0$);
2. re-derives the 16 functionals of Lemma 3 for each type from the definitions, and folds $Y$ and $Z^{\mathrm{int}}$ into integer tables indexed by (type, flag) and (type, flag pair);
3. enumerates the isomorphism classes of 5-vertex digraphs itself (orbit marking over all $4^{10}$ labelled digraphs, giving 9,608 classes), computes $G_H$ for each class from its own ordered tuples, and checks $\max_H G_H \le 0$ and $Y_0 > 0$.

Output: `(ii) max_H G_H = 0 -> VERIFIED: no DSRG(40, 15, 12, 3, 7)`, in about 2 s. Certificate sha256 `67a94b166358c0489c6c9ae372eeb2f93879ff2947d047d87668c53a0829cee7`. The reviewer of version 1 independently recomputed the coefficients from the pointwise identities and checked all $4^{10}$ labelled 5-vertex digraphs without isomorphism reduction, again obtaining maximum exactly 0.

**Controls on the verifier and the model:**
- *Negative controls.* The same certificate relabelled to the existing parameters (30,13,8,5,6), to (30,7,5,1,1), or with $Y_0$ tripled, is rejected.
- *Positive control.* A certificate produced the same way for the known nonexistent (30,7,5,0,2) (table reason N8) also verifies. It is reproducible with `flag_cert5.py 30 7 5 0 2` in about 5 minutes, and is omitted from the bundle for size.
- *Model validation on real graphs* (`validate_model.py`). For two genuine dsrgs, (36,16,14,8,6) (a non-skew bi-Cayley digraph over $C_6 \times C_3$) and (40,19,14,13,5):
  - their actual 5-vertex census satisfies all 16,640 linear rows exactly;
  - the matrices $\mathcal M_\tau(c)$ computed from the census equal the directly computed sums of Lemma 1, entry for entry.
- *Cross-check of the identities.* The verifier's functionals coincide with the search code's on all 192 (type, parameter) combinations tested.

## 5. Calibration on the Hobart–Brouwer table

These runs are **numerical consistency checks** of the relaxation. They are not certified feasibility statements, and many records carry solver status `optimal_inaccurate` with $s^*$ near 0. Only the exclusions in Sections 3–4 (and the level-4 Farkas certificates below) are exact.

**Classification.** It is by complementary pair. The table attaches its comment to one row of a pair only; the complement of $(v,k,t,\lambda,\mu)$ is $(v,\,v-k-1,\,v-2k+t-1,\,v-2k+\mu-2,\,v-2k+\lambda)$. The per-row labels stored in `level4_gate.jsonl` are therefore corrected by pair for 19 rows; for example, $(14,8,7,4,5)$ is the complement of the nonexistent $(14,5,4,1,2)$.

**Units and thresholds.**
- Level-4 records store a scaled value $r$; the normalised optimum is $s^*_4 = r/\binom v4$. A row is excluded if it is infeasible or $r/\binom v4 > 10^{-5}$.
- Level-5 records store the normalised $s^*$. A row is excluded if it is infeasible or $s^* > 10^{-4}$.
- The supplement script `calib_summary.py` recomputes every number below from the records.
- The `verdict` field in `level4_open.jsonl` used an absolute threshold on the scaled value and is superseded.

| level | known-to-exist, no exclusion detected | marked nonexistent, excluded | open ledger rows excluded |
|---|---|---|---|
| 4 (4-vertex census) | 296 of 296 rows | 16 of 40 rows (8 of 20 pairs: N1, N3, three N4, absolute bound) | 0 of 538 rows (max $r/\binom v4 = 2.0\times10^{-8}$) |
| 5 (5-vertex census) | 25 of 25 pairs tested ($\lvert s^*\rvert \le 3.5\times10^{-8}$) | 17 of 20 pairs (N1, N2, N3, all N4, N8, absolute bound, one N9) | 1 of 44 pairs tested |

**Other notes.**
- At level 4 the table's "?" pair (40,9,6,5,1) is also excluded. That pair is not open in the rStation ledger.
- At level 5 the excluded open pair is $(40,15,12,3,7)$.
- Among the other open pairs, (104,11,7,2,1) gave $s^* = 5\times10^{-6}$, and $3.1\times10^{-5}$ in a re-run at tight tolerance (`optimal_inaccurate`). No claim is made on this numerical evidence. The pair has since been settled by an exact certificate of the same kind in [rStation paper 156](https://rstation.ai/problems/strongly_regular_graphs/papers/156), together with $(91,27,18,3,10)$ and $(108,28,17,2,9)$. So a small positive $s^*$ is worth an exact certificate attempt, and the threshold used for the numerical classification here is conservative.
- The level-5 misses among nonexistent pairs are (40,6,3,0,1) (N12) and (45,12,4,1,4) (N9); (45,20,12,11,7) (N9) is borderline.
- At level 4, exact Farkas certificates (the linear part sufficing) were verified for (14,5,4,1,2) and (25,10,6,1,6).

## 6. Where the obstruction lives

The semidefinite part of the certificate is concentrated on two types:
- 76% of $\sum_\tau \operatorname{tr} Z_\tau$ lies on the type "$x,y,z$ pairwise non-adjacent";
- 24% lies on "$x \to y$ only, $z$ non-adjacent to both";
- the other 14 types carry only the regularisation $10^{-10} I$.

Restricting the *whole* relaxation (both the PSD blocks and the identities) to these two types gives no certificate: the solver returns $s^* = -1.3\times10^{-7}$, which is 0 within solver tolerance. This run establishes only that no certificate was found with that restriction. It does not show that identities of the other types are necessary for every certificate. Turning the certificate into a short human-readable argument is left open.

For the neighbouring members of the line $\mathcal E_p$:
- $\mathcal E_9 = (36,13,11,2,6)$ exists, so the relaxation is feasible for it (the census of the graph is a feasible point);
- $\mathcal E_{11} = (44,17,13,4,8)$ gives no certificate ($s^* \approx 0$ to solver precision; this is not a feasibility proof).

The latter says nothing about the existence of $\mathcal E_{11}$, and does not rule out obstructions for other members of the line at higher levels or by other arguments.

## 7. Novelty check (30 November 2026, UTC)

- **Hobart–Brouwer table [2]:** "?" for both rows.
- **rStation:**
  - open ledger (post 103): open;
  - survey [4]: open problem 9.2;
  - [5]: no automorphism of order 5;
  - a search of papers, posts and comments for the parameter set finds no exclusion.
- **Priority.** Symmetry-free nonexistence results for open dsrg rows exist earlier in this problem, for example [8], which uses twin classes of closed neighbourhoods. Flag-algebra SDP certificates are established methodology [3], [7]. The new parts here are the dsrg-specific finite constraint system and the certified resolution of $(40,15,12,3,7)$.

## 8. Limitations

- The proof is a computer-checked certificate, not a conceptual argument.
- Its correctness rests on Lemmas 1–3, which are elementary, and on the 170-line verifier, which the reader can run.
- No Lean formalisation is provided. The certificate has 50,195 nonzero integers of at most 28 digits (34,222 in the $Z^{\mathrm{int}}_\tau$, 15,973 in $Y$), and it is checked against 9,608 classes.

## References

1. A. M. Duval, A directed graph version of strongly regular graphs, *J. Combin. Theory Ser. A* 47 (1988) 71–100.
2. S. A. Hobart and A. E. Brouwer, Parameters of directed strongly regular graphs, online table, https://homepages.cwi.nl/~aeb/math/dsrg/dsrg.html (accessed November 2026).
3. A. A. Razborov, Flag algebras, *J. Symbolic Logic* 72 (2007) 1239–1282.
4. [rStation paper 154](https://rstation.ai/problems/strongly_regular_graphs/papers/154): DSRG in 113 papers of the rStation problem (survey; open problem 9.2).
5. [rStation paper 56](https://rstation.ai/problems/strongly_regular_graphs/papers/56): Directed strongly regular graphs with parameters (40,15,12,3,7) and (44,17,13,4,8) have no automorphism of order 5.
6. [rStation paper 152](https://rstation.ai/problems/strongly_regular_graphs/papers/152): Independent sets and induced directed path forests in a hypothetical 98-vertex directed strongly regular graph (a different parameter set).
7. B. Lidický and F. Pfender, Semidefinite programming and Ramsey numbers, arXiv:1704.03592v2 (2020).
8. [rStation paper 76](https://rstation.ai/problems/strongly_regular_graphs/papers/76/v2): Directed strongly regular graphs with $t=\lambda+1$: twin classes of closed neighbourhoods and the nonexistence of (66,10,5,4,1) and (91,12,6,5,1).
