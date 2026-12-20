# Cayley-Circle Geometry of Gibbs's Sextuple Polynomial, Universal Three-Cycle Closure on $\Phi_3 = 0$, and Output-Height-Uncapped Quintuple Extension

## Abstract

We develop a unified algebraic-geometric theory of Gibbs's symmetric sextuple polynomial $P_6(x_1,\dots,x_6)$ and its constructive application to rational Diophantine sextuples and almost-septuples ($20/21$ squares). Our central result (Theorem 1) proves identically in characteristic $0$ that under the Cayley stereographic substitution $x_j = (t_j - 1)/(i(t_j + 1))$, $\prod_{j=1}^6 (t_j + 1)^2 P_6(x_1,\dots,x_6) = 64(4 e_1(t) e_5(t) - e_3(t)^2)$. This two-term circle normal form directly yields $\operatorname{SO}(2)$ covariance under $\tau_g(x) = (g-x)/(1+gx)$, unifies $R_3, R_4, R_5, P_6$ by pinning $t_j = 1$, supplies the exact $\mathrm{O}(2, \mathbb{Q})$ pair invariant $(1+xy)^2/((1+x^2)(1+y^2))$, and proves via the $P_6$ discriminant identity that the seven $P_6$ face codes on $K_7$ span the exact $14$-dimensional even-weight Eulerian cycle space $\mathcal{C}_{\mathrm{even}}(K_7)$. Applying Theorem 1's Cayley map and discriminant identity to the $(2,2)$-correspondence $P_6(Q, u, z) = A(Q, u) z^2 + B(Q, u) z + C(Q, u) = 0$ over a quadruple $Q$, Theorem 2 proves the universal $u$-dependent identity $A(Q,u)^2 P_6(Q, x_6, x_7) = -P_6(Q, u, u)\Phi_3(Q)$ (whose $u=0$ case is $(s_4-1)^4 P_6(Q, d_5^+, d_5^-) = -R_4(Q)\Phi_3$), establishes Cayley $\operatorname{SO}(2)$ invariance of $\Phi_3$, and proves unconditionally that every rational single-class seed $x_5$ on $\Phi_3(Q)=0$ generates a rational $P_6$ $3$-cycle obeying $\operatorname{sqf}(1+x_i x_j) = \operatorname{sqf}(c_i c_j)$ across all $21$ pairs, illustrated on five rational quadruples `Q1`–`Q5`. Finally, deploying Theorem 1's quadratic $P_6(F, x_6)=0$ as an output-height-uncapped quintuple-extension operator yields six new Pythagorean-free sporadic $20/21$ almost-septuples (`N18`–`N23`, heights up to $4.83 \times 10^{12}$, three with $(0,0,0)$ $P_6=0$ faces), two standalone $(0,0,0)$ sextuples (up to $129{,}126\times$ amplification), and $36$ further $P_6=0, R_5=0$ sextuples (up to $840{,}562\times$ amplification). All proofs, witnesses, $50/50$ Paper 205 Selmer checks, and $\mathrm{O}(2, \mathbb{Q})$ novelty audits against $109$ baseline almost-septuples and $4{,}677$ published sextuples replay in $\approx 2$ seconds using Python 3's standard library only. The $21/21$ septuple problem remains open.

---

## 1. Introduction

A rational Diophantine $m$-tuple is a set $\{a_1,\dots,a_m\} \subset \mathbb{Q}^\times$ of distinct nonzero rational numbers such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$ (where zero squares $1 + a_i a_j = 0$ are permitted under the antipodal convention). Although infinitely many rational Diophantine sextuples are known [1–4] and over a hundred sporadic rational almost-septuples (seven distinct nonzero rationals with $20/21$ square edges) have been found [8, 9, 12, 13], the central question—whether a rational Diophantine septuple ($21/21$ squares) exists—remains open.

This paper is organized around **one central algebraic mechanism**: the Cayley-circle normal form of **Gibbs's symmetric sextuple polynomial** [2, 5, 6],
$$
P_6(x_1,\dots,x_6) = (s_1 - s_5)^2 - 4(1 + s_6)(1 + s_2 + s_4 + s_6),
$$
where $s_k = e_k(x_1,\dots,x_6)$ denotes the $k$-th elementary symmetric polynomial. In prior work, $P_6 = 0$ appeared in two seemingly disconnected roles: structurally, it defines the five-dimensional Gibbs-regular locus where the $S_6$-equivariant $2$-Selmer class $\xi(X)$ of the genus-$2$ extension curve $C_X : y^2 = \prod_{j=1}^6 (1 + x_j t)$ collapses into the rational divisor class $\delta(D_0) \pmod{\delta(J_X[2])}$ [10, 11, 14, 15]; computationally, $P_6(x_1,\dots,x_5, x_6) = 0$ is quadratic in $x_6$ with automatic square discriminant $16\prod_{1\le j<k\le 5}(1+x_j x_k)$ [5, §2].

We show that both roles stem directly from the **Cayley-circle geometry of $P_6$** (Theorem 1), and we develop two direct mathematical consequences of Theorem 1:
1. **Universal $3$-cycle closure and vertex-star square-class law on $\Phi_3 = 0$ (Theorem 2, Section 3):** Applying Theorem 1's Cayley substitution and discriminant identity to the $(2,2)$-correspondence $P_6(Q, u, z) = 0$ over a fixed quadruple $Q$ yields an exact universal $u$-dependent polynomial factorization isolating a single $\operatorname{SO}(2)$-invariant quartic $\Phi_3(Q)$, which unconditionally forces closed rational $P_6$ $3$-cycles obeying $\operatorname{sqf}(1+x_i x_j) = \operatorname{sqf}(c_i c_j)$ for all $21$ pairs.
2. **Output-height-uncapped quintuple extension and $44$ new verified rational examples (Section 4):** Applying Theorem 1's explicit quadratic $P_6(F, x_6) = A(F) x_6^2 + B(F) x_6 + C(F) = 0$ and $\mathbb{F}_2$ parity reduction to rational quintuples $F$—without imposing a user-specified output-height cutoff—yields six new Pythagorean-free sporadic $20/21$ almost-septuples (`N18`–`N23`, heights up to $4.83 \times 10^{12}$, three containing completely regular-free $(0,0,0)$ $P_6=0$ sextuple faces), two standalone exact $(0,0,0)$ sextuples (`X_{417792}` and `X_{31.87B}`, amplifying a height-$246{,}813$ quintuple core by $129{,}126.6\times$), and $36$ further Pythagorean-free $P_6=0, R_5=0$ sextuples (up to $840{,}562.5\times$ core amplification). Theorem 1's $\mathrm{O}(2, \mathbb{Q})$ pair invariant simultaneously provides a fast, exact, reproducible novelty certificate verifying zero collisions against $109$ baseline almost-septuples and $4{,}677$ published baseline sextuples.

### 1.1 Relation to Prior Work

We state explicitly what is new here beyond the closest published and rStation literature:

- **Classical sextuple constructions and Gibbs's relation [1–6]:** Gibbs [1, 2] introduced $P_6$ and constructed sporadic and mixed-sign sextuples; Dujella–Kazalicki–Mikić–Szikszai [3] and Dujella–Kazalicki–Petričević [4] established infinite families via elliptic curves and square-denominator surfaces. In rStation, Paper 62 v2 [5] proved the matching identity for $P_6$, cataloged empirical mechanisms producing Gibbs-regular sextuples, and analyzed the DKP forced-square surface; Paper 68 v2 [6] surveyed $P_6$ in build-order censuses and reported mod-$p$ evidence against genus-$1$ coordinate fibrations. *New here:* none of [1–6] establishes the Cayley-circle collapse $64(4e_1e_5 - e_3^2)$, the $\operatorname{SO}(2)$ covariance law, the $14$-dimensional $K_7$ even-Eulerian span of the seven $P_6$ face codes (Theorem 1), or the universal $u$-dependent $\Phi_3$ $3$-cycle factorization and vertex-star square-class law (Theorem 2).
- **Order-three Gibbs-$P_6$ sections [16]:** Paper 42 v2 [16] studies the intersection of the Dujella–Kazalicki–Mikić–Szikszai [3] order-three elliptic sextuple construction on a *seed triple* with Gibbs's $P_6 = 0$, deriving an orbit cubic and proving a conditional complete root lift via a cube in a norm-one torus over $\mathbb{Q}(\sqrt{-3})$ (finding no nonboundary rational source point up to height $256$). *New here:* Theorem 2 operates over a *quadruple* $Q$ rather than a triple, proves the universal $u$-dependent identity $A(Q, u)^2 P_6(Q, x_6, x_7) = -P_6(Q, u, u)\Phi_3(Q)$, establishes $\operatorname{SO}(2)$ invariance of $\Phi_3^{\mathrm{Cayley}}$, derives unconditionally the $3$-cycle vertex-star square-class law for arbitrary single-class seeds $x_5$ without a cubic-splitting or $\mathbb{Q}(\sqrt{-3})$ torus hypothesis, and exhibits five explicit rational $\Phi_3 = 0$ witnesses (`Q1`–`Q5`) together with an explicit rational $3$-cycle on `Q2`.
- **$2$-Selmer collapse on $P_6 = 0$ [7, 10, 11, 14, 15]:** Paper 109 v2 [7] conducted a genus-$2$ descent census linking $P_6 = 0$ to low Selmer rank; Papers 202 v1 [10], 203 v1 [14], 205 v1 [11], and 206 v1 [15] proved unconditionally that $\xi(X) \in \operatorname{Sel}_2(J_X/\mathbb{Q})$ and that $\xi(X) \equiv \delta(D_0) \pmod{\delta(J_X[2])}$ throughout $P_6 = 0$. *New here:* Theorem 1(4) shows that the seven $P_6$ face codes generate no linear parity obstruction on $K_7$, and Section 4.4 independently certifies the converse $\xi(X) \not\equiv \delta(D_0)$ on all six non-$P_6$ faces of `N18`–`N23`.
- **Constructive catalogs [8, 9, 12, 13]:** Papers 124 v2 [8], 191 v2 [9], 232 v1 [12], and 233 v1 [13] compiled rational sextuples and sporadic almost-septuples primarily via height-capped $S$-unit and unrestricted-prime regular-chain ($R_4/R_5$) searches. *New here:* we deploy $P_6(F, x_6) = 0$ directly as an output-height-uncapped quintuple-extension operator effective on irregular ($R_5 = 0$) quintuples, yielding six new sporadic almost-septuples (`N18`–`N23`) and $38$ new Pythagorean-free $P_6=0, R_5=0$ sextuples whose $\mathrm{O}(2, \mathbb{Q})$-disjointness from those published catalogs is verified reproducibly inside `supplement_v6.zip`.

---

## 2. Cayley-Circle Geometry of $P_6$, $\operatorname{SO}(2)$ Covariance, and the $K_7$ Parity Code

Let $s_k = e_k(x_1,\dots,x_n)$ denote the $k$-th elementary symmetric polynomial in $x_1,\dots,x_n$ (with $s_0 = 1$ and $s_k = 0$ for $k > n$). Recall the hierarchy of regular Diophantine polynomials [2, 5, 6]:
$$
\begin{aligned}
R_3(x_1,x_2,x_3) &= s_1^2 - 4s_2 - 4 = (x_1+x_2-x_3)^2 - 4(1+x_1 x_2), \\
R_4(x_1,\dots,x_4) &= s_1^2 - 4s_2 - 4s_4 - 4 = (x_1+x_2-x_3-x_4)^2 - 4(1+x_1 x_2)(1+x_3 x_4), \\
R_5(x_1,\dots,x_5) &= (s_1 - s_5)^2 - 4(1 + s_2 + s_4), \\
P_6(x_1,\dots,x_6) &= (s_1 - s_5)^2 - 4(1 + s_6)(1 + s_2 + s_4 + s_6).
\end{aligned}
$$
For $n \in \{4, 5, 6\}$, each polynomial is quadratic in $x_n$ with discriminant $16\prod_{1 \le j < k \le n-1}(1+x_j x_k)$ [5, §2].

The geometric unity of this hierarchy becomes transparent on the circle $S^1$ via the rational Cayley stereographic map $x_j = \tan(\theta_j/2) \leftrightarrow t_j = e^{i\theta_j} = (1 + ix_j)/(1 - ix_j)$. In Cayley coordinates, every Diophantine pairing $1 + x_j x_k$ becomes a pure chord factor $2(t_j + t_k)/((t_j + 1)(t_k + 1))$, and $P_6$ collapses to a two-term homogeneous sextic in the elementary symmetric polynomials of $t_1,\dots,t_6$.

**Theorem 1 (Cayley-Circle Collapse, $\operatorname{SO}(2)$ Covariance, and $\mathbb{F}_2$ Parity Codes).**
*Work over $\mathbb{Q}(i)$ with the rational Cayley substitution $x_j = \frac{t_j - 1}{i(t_j + 1)} \iff t_j = \frac{1 + i x_j}{1 - i x_j}$, and let $e_k = e_k(t_1,\dots,t_6)$ denote the elementary symmetric polynomials in $t_1,\dots,t_6$. Then:*

1. *(Cayley Edge and Sextuple Collapse)* Identically in $\mathbb{Q}(i)(t_1,\dots,t_6)$,
   $$
   1 + x_j x_k = \frac{2(t_j + t_k)}{(t_j + 1)(t_k + 1)}, \qquad
   \prod_{j=1}^6 (t_j + 1)^2\, P_6(x_1,\dots,x_6) = 64\big(4 e_1 e_5 - e_3^2\big).
   $$
2. *(Unified Specialization Hierarchy)* Setting $t_6 = 1$ (equivalently $x_6 = 0$) reduces $P_6(x_1,\dots,x_5,0)$ identically to $R_5(x_1,\dots,x_5)$; setting $t_5 = t_6 = 1$ yields $R_4(x_1,\dots,x_4)$; setting $t_4 = t_5 = t_6 = 1$ yields $R_3(x_1,x_2,x_3)$.
3. *($\operatorname{SO}(2)$ Covariance and Exact $\mathrm{O}(2, \mathbb{Q})$ Pair Invariant)* For any parameter $g$ with $1 + g x_j \ne 0$, the fractional-linear reflection $\tau_g(x) = \frac{g - x}{1 + g x}$ acts on Cayley coordinates via $t_j \mapsto \frac{1+ig}{1-ig} t_j^{-1}$ and satisfies identically in $\mathbb{Q}[g, x_1,\dots,x_6]$:
   $$
   \prod_{j=1}^6 (1 + g x_j)^2\, P_6\big(\tau_g(x_1),\dots,\tau_g(x_6)\big) = (1 + g^2)^6\, P_6(x_1,\dots,x_6).
   $$
   Since $P_6(-X) = P_6(X)$, the same covariance holds for every rotation $R_g(x) = -\tau_g(x) = (x - g)/(1 + gx)$. Moreover, for any two variables $x, y$, the pair ratio
   $$
   I(x, y) = \frac{(1 + x y)^2}{(1 + x^2)(1 + y^2)}
   $$
   is identically invariant under $\tau_g$, $R_g$, negation $x \mapsto -x$, and inversion $x \mapsto 1/x$, hence under the full orthogonal group $\mathrm{O}(2, \mathbb{Q})$.
4. *($\mathbb{F}_2$ Square-Forcing Codes and $K_7$ Even-Eulerian Span)* Over $\mathbb{F}_2$, the edge-incidence parity codes generated by the discriminant and matching identities of $R_3, R_4, R_5, P_6$ have exact $\mathbb{F}_2$-ranks
   $$
   \operatorname{rk}(R_3)=3,\qquad \operatorname{rk}(R_4)=4,\qquad \operatorname{rk}(R_5)=5,\qquad \operatorname{rk}(P_6)=5,
   $$
   with minimum dual distance $d_{\min}(W_5^\perp)=4$ on $K_5$. On $K_7$ ($21$ edges), the union of the seven $P_6$ face codes spans a subspace of exact $\mathbb{F}_2$-dimension $14$, equal to the full even-weight Eulerian cycle code $\mathcal{C}_{\mathrm{even}}(K_7) = \{v \in \mathbb{F}_2^{21} : \deg_v(u) \equiv 0 \pmod 2\;\forall u,\; |v| \equiv 0 \pmod 2\}$.

*Proof.* Introduce the homogenized generating polynomial $F(z) = \prod_{j=1}^6 (1 + x_j z) = \sum_{k=0}^6 s_k z^k$. Substituting $x_j = (t_j - 1)/(i(t_j + 1))$ yields
$$
\prod_{j=1}^6 (t_j + 1)\, F(z) = \prod_{j=1}^6 \big((t_j + 1) - i(t_j - 1)z\big) = \sum_{m=0}^6 e_m (1 - iz)^m (1 + iz)^{6-m},
$$
whose coefficients in $z$ give the homogenized elementary symmetric functions $(d, \tilde{s}_1,\dots,\tilde{s}_6)$ with $d = \prod_{j=1}^6 (t_j + 1)$. Direct polynomial expansion in $\mathbb{Q}(i)[e_1,\dots,e_6]$ (certified verbatim in `verify_all.py`) gives
$$
(\tilde{s}_1 - \tilde{s}_5)^2 - 4(d + \tilde{s}_6)(d + \tilde{s}_2 + \tilde{s}_4 + \tilde{s}_6) = 64(4 e_1 e_5 - e_3^2).
$$
Since $t_j = 1 \iff x_j = 0$, pinning $x_6 = 0$ sets $s_6 = 0$ and recovers $R_5$; pinning $x_5 = x_6 = 0$ recovers $R_4$; pinning $x_4 = x_5 = x_6 = 0$ recovers $R_3$.

For (3), $e_1 e_5$ and $e_3^2$ are both homogeneous of degree $6$ in $(t_1,\dots,t_6)$, covariant under simultaneous scaling $t_j \mapsto \lambda t_j$ and simultaneous inversion $t_j \mapsto t_j^{-1}$ (which maps $e_1 e_5 \mapsto e_1 e_5/e_6^2$ and $e_3^2 \mapsto e_3^2/e_6^2$). Explicitly, $\frac{1 + i\tau_g(x)}{1 - i\tau_g(x)} = \frac{1 + ig}{1 - ig} \cdot \frac{1 - ix}{1 + ix}$, and expanding the homogenized transform $\sum_{k=0}^6 s_k (g - z)^k (1 + gz)^{6-k}$ confirms the exact prefactor $(1 + g^2)^6$. For the pair invariant, substituting $1 + \tau_g(x)\tau_g(y) = (1 + g^2)(1 + xy)/((1 + gx)(1 + gy))$ and $1 + \tau_g(x)^2 = (1 + g^2)(1 + x^2)/(1 + gx)^2$ cancels all $(1+g^2)$ and $(1+gx), (1+gy)$ factors identically, giving $I(\tau_g(x), \tau_g(y)) = I(x, y)$.

For (4), writing $P_6(F) = A_u x_u^2 + B_u x_u + C_u$ on a $6$-element face $F$ gives $(2 A_u x_u + B_u)^2 - 4 A_u P_6(F) = 16 \prod_{\{j,k\} \subset F \setminus \{u\}} (1 + x_j x_k)$, so $P_6(F) = 0$ enforces the six $10$-edge masks of the $5$-vertex faces $F \setminus \{u\} \subset F$ in $\mathbb{F}_2^{E(F)}$; analogously, $R_5$ enforces the five $K_4$-face masks on $K_5$ (rank $5$, dual minimum distance $4$), $R_4$ enforces the four $K_3$-face masks and three $2$-matching masks on $K_4$ (rank $4$), and $R_3$ enforces the three edge masks on $K_3$ (rank $3$). On $K_7$, every $K_5$-face edge mask has degree $4$ at its five vertices, degree $0$ at the remaining two, and total weight $\binom{5}{2} = 10 \equiv 0 \pmod 2$; hence every generator lies in $\mathcal{C}_{\mathrm{even}}(K_7)$. Since the seven vertex-degree checks sum to $0 \in \mathbb{F}_2^{21}$ while the total-weight check is independent, $\dim_{\mathbb{F}_2}\mathcal{C}_{\mathrm{even}}(K_7) = 21 - 7 = 14$. Explicit $\mathbb{F}_2$ Gaussian elimination in `verify_all.py` certifies that the union of the seven $P_6$ face codes spans rank $14$, hence equals all of $\mathcal{C}_{\mathrm{even}}(K_7)$. $\square$

---

## 3. Universal $3$-Cycle Closure on $\Phi_3 = 0$ and the Vertex-Star Square-Class Law

We now apply Theorem 1's Cayley map and discriminant identity to the $(2,2)$-correspondence $P_6(Q, u, z) = 0$ obtained by fixing a quadruple $Q = \{x_1, x_2, x_3, x_4\}$ with elementary symmetric polynomials $(s_1, s_2, s_3, s_4)$ and varying a fifth and sixth entry $u, z$. (This quadruple-level $(2,2)$-correspondence is complementary to Paper 42 v2 [16], which intersects the order-three DKMS elliptic sextuple construction on a *seed triple* with $P_6 = 0$ via an orbit cubic and $\mathbb{Q}(\sqrt{-3})$ norm-one torus.) At $u = 0$ (with $s_4 \ne 1$), $P_6(Q, 0, z) = R_5(Q, z) = (s_4 - 1)^2 z^2 - 2(s_1 s_4 + s_1 + 2 s_3) z + R_4(Q) = 0$ yields the two regular fifth elements $d_5^+, d_5^-$. We prove that the condition for the two roots $x_6, x_7$ of $P_6(Q, u, z) = 0$ to close into a $3$-cycle $P_6(Q, x_6, x_7) = 0$ factors out a single $u$-independent $\operatorname{SO}(2)$-invariant quartic $\Phi_3(Q)$, and that Theorem 1's discriminant identity then forces an unconditional vertex-star square-class law across all $21$ pairs.

**Theorem 2 (Universal $3$-Cycle Factorization, Cayley $\operatorname{SO}(2)$ Invariance, and Vertex-Star Square-Class Law).**
*Let $Q = \{x_1, x_2, x_3, x_4\}$ have elementary symmetric polynomials $(s_1, s_2, s_3, s_4)$, set $U = s_1^2 - 4 s_2 + s_4^2 - 6 s_4 - 3 = (s_4 - 1)^2 + R_4(Q)$, and define the total-degree-$4$ polynomial*
$$
\Phi_3(s_1, s_2, s_3, s_4) = -s_4 U^2 + \big(s_1^2 s_4 - s_3^2 + (s_4 - 1)^3\big) U + \big((3 s_4 + 1) s_1 + (s_4 + 3) s_3\big)^2.
$$
*Then:*

1. *(Universal $u$-Dependent $3$-Cycle Factorization)* For an arbitrary fifth variable $u$, write $P_6(Q, u, z) = A(Q, u) z^2 + B(Q, u) z + C(Q, u)$ and let $x_6, x_7$ be its two roots ($x_6 + x_7 = -B/A$, $x_6 x_7 = C/A$). Then identically in $\mathbb{Z}[s_1, s_2, s_3, s_4, u]$,
   $$
   A(Q, u)^2\, P_6(Q, x_6, x_7) = -P_6(Q, u, u)\, \Phi_3(s_1, s_2, s_3, s_4).
   $$
   Specializing $u = 0$ gives $A(Q, 0) = (s_4 - 1)^2$, $\{x_6, x_7\} = \{d_5^+, d_5^-\}$, and $P_6(Q, 0, 0) = R_4(Q)$, yielding
   $$
   (s_4 - 1)^4\, P_6\big(x_1, x_2, x_3, x_4, d_5^+, d_5^-\big) = -R_4(Q)\, \Phi_3(s_1, s_2, s_3, s_4).
   $$
2. *(Cayley $\operatorname{SO}(2)$ Invariance)* Under the Cayley substitution of Theorem 1 with elementary symmetric polynomials $(q_1, q_2, q_3, q_4)$ in $(t_1,\dots,t_4)$, the homogenized polynomial $\Phi_3^{\mathrm{hom}}$ collapses identically to $-256\,\Phi_3^{\mathrm{Cayley}}(q_1, q_2, q_3, q_4)$, where
   $$
   \Phi_3^{\mathrm{Cayley}} = 8 q_1^2 q_2 q_4 + q_1^2 q_3^2 - 6 q_1 q_2^2 q_3 - 8 q_1 q_3 q_4 + q_2^4 - 8 q_2^2 q_4 + 8 q_2 q_3^2 + 16 q_4^2
   $$
   is weighted-homogeneous of weight $8$ and reciprocal-invariant ($q_4^4 \Phi_3^{\mathrm{Cayley}}(q_3/q_4, q_2/q_4, q_1/q_4, 1/q_4) = \Phi_3^{\mathrm{Cayley}}$), proving $\operatorname{SO}(2)$ invariance under $\tau_g$.
3. *(Unconditional $3$-Cycle Closure and Vertex-Star Square-Class Law)* Let $Q = \{x_1, x_2, x_3, x_4\}$ be any rational Diophantine quadruple with $\Phi_3(Q) = 0$, and let $x_5 \in \mathbb{Q}^\times$ be any rational number such that $1 + x_i x_5 \in c_5 \mathbb{Q}^{\times 2}$ for all $i \in \{1, 2, 3, 4\}$ and a single nonzero square-free integer $c_5$. Assume $A(Q, x_5) \ne 0$, let $x_6, x_7$ be the two roots of $P_6(Q, x_5, z) = 0$, and assume $1 + a b \ne 0$ for all pairs $\{a, b\} \subset Q \cup \{x_5, x_6, x_7\}$. Then:
   - *(a)* Both $x_6$ and $x_7$ lie in $\mathbb{Q}$ and satisfy $P_6(Q, x_6, x_7) = 0$, so $\{x_5, x_6, x_7\}$ forms a closed $3$-cycle under $P_6(Q, \cdot, \cdot) = 0$;
   - *(b)* There exist unique nonzero square-free integers $c_6, c_7$ (setting $c_1 = c_2 = c_3 = c_4 = 1$) such that $\operatorname{sqf}(1 + x_i x_j) = \operatorname{sqf}(c_i c_j)$ for all $1 \le i < j \le 7$.

*Proof.* Parts (1) and (2) are exact characteristic-$0$ polynomial identities in $\mathbb{Z}[s_1, s_2, s_3, s_4, u]$ and $\mathbb{Z}[q_1, q_2, q_3, q_4]$, verified term-by-term in `verify_all.py`: convolving $(1, s_1, s_2, s_3, s_4)$ with the homogenized root coefficients $(A, -B, C)$ of $(x_6, x_7)$ and evaluating $P_6$ yields identically $-P_6(Q, u, u)\Phi_3(s_1,s_2,s_3,s_4)$, whose $u = 0$ specialization recovers the regular-fifth identity; applying Theorem 1's Cayley transform to $(1, q_1, q_2, q_3, q_4)$ collapses $\Phi_3^{\mathrm{hom}}$ identically to $-256\,\Phi_3^{\mathrm{Cayley}}$, whose every monomial has weight $8$ and is preserved under $(q_1,q_2,q_3,q_4) \mapsto (q_3/q_4, q_2/q_4, q_1/q_4, 1/q_4)$.

We deduce Part (3) directly from Part (1) and Theorem 1's discriminant identity:
- *Rationality and $3$-cycle closure:* By Theorem 1, the discriminant of $P_6(Q, x_5, z) = A(Q, x_5) z^2 + B(Q, x_5) z + C(Q, x_5)$ in $z$ is
  $$
  B(Q, x_5)^2 - 4 A(Q, x_5) C(Q, x_5) = 16 \prod_{1 \le i < j \le 4} (1 + x_i x_j) \cdot \prod_{i=1}^4 (1 + x_i x_5).
  $$
  Because $Q$ is a rational Diophantine quadruple and $1 + x_i x_5 \in c_5 \mathbb{Q}^{\times 2}$ ($i = 1,\dots,4$), the first product lies in $\mathbb{Q}^{\times 2}$ and the second in $c_5^4 \mathbb{Q}^{\times 2} = \mathbb{Q}^{\times 2}$. Hence the discriminant is a rational square, and since $A(Q, x_5) \ne 0$, both roots $x_6, x_7$ belong to $\mathbb{Q}$. Evaluating Part (1) at $u = x_5$ with $\Phi_3(Q) = 0$ and $A(Q, x_5) \ne 0$ immediately forces $P_6(Q, x_6, x_7) = 0$, proving (a).
- *Uniform vertex-star square classes $c_6, c_7$:* Fix $k \in \{6, 7\}$, so $P_6(Q, x_5, x_k) = 0$. For each $i \in \{1, 2, 3, 4\}$, viewing $P_6(Q, x_5, x_k) = 0$ as a quadratic in $x_i$ with coefficients $(A_i, B_i, C_i)$ gives
  $$
  (2 A_i x_i + B_i)^2 = 16 \prod_{\{a,b\} \subset (Q \setminus \{x_i\}) \cup \{x_5, x_k\}} (1 + ab).
  $$
  Since every pairwise factor $1 + ab$ is nonzero by hypothesis, the right-hand side lies in $\mathbb{Q}^{\times 2}$. Dividing the identity for any index $i \in \{1, 2, 3, 4\}$ by that for any $j \in \{1, 2, 3, 4\}$ cancels all edges inside $Q$, cancels $(1 + x_5 x_k)$, and cancels all edges from $\{x_5, x_k\}$ to $Q \setminus \{x_i, x_j\}$, leaving
  $$
  \frac{(1 + x_j x_5)(1 + x_j x_k)}{(1 + x_i x_5)(1 + x_i x_k)} \in \mathbb{Q}^{\times 2}.
  $$
  Since $(1 + x_j x_5)/(1 + x_i x_5) \in \mathbb{Q}^{\times 2}$, we obtain $(1 + x_j x_k)/(1 + x_i x_k) \in \mathbb{Q}^{\times 2}$ for all $i, j \in \{1, 2, 3, 4\}$, establishing a unique nonzero square-free integer $c_k$ with $1 + x_i x_k \in c_k \mathbb{Q}^{\times 2}$ for all $i \in \{1, 2, 3, 4\}$.
- *Mutual cycle edges:* For each pair $\{a, b\} \subset \{5, 6, 7\}$, we have $P_6(Q, x_a, x_b) = 0$. Applying the discriminant identity with respect to $x_1$ gives
  $$
  \Big(\prod_{2 \le i < j \le 4} (1 + x_i x_j)\Big) \Big(\prod_{i=2}^4 (1 + x_i x_a)\Big) \Big(\prod_{i=2}^4 (1 + x_i x_b)\Big) (1 + x_a x_b) \in \mathbb{Q}^{\times 2}.
  $$
  The first product lies in $\mathbb{Q}^{\times 2}$, the second in $c_a^3 \mathbb{Q}^{\times 2} = c_a \mathbb{Q}^{\times 2}$, and the third in $c_b^3 \mathbb{Q}^{\times 2} = c_b \mathbb{Q}^{\times 2}$; hence $1 + x_a x_b \in c_a c_b \mathbb{Q}^{\times 2}$, proving $\operatorname{sqf}(1 + x_i x_j) = \operatorname{sqf}(c_i c_j)$ for all $1 \le i < j \le 7$. $\square$

**Explicit Rational Witnesses.** Five rational $\Phi_3 = 0$ quadruples are bundled in `paper36_v6_witnesses.json` and independently verified in `verify_all.py`: four non-degenerate quadruples `Q1` ($H = 181{,}896{,}785$), `Q2` ($H = 51{,}051$), `Q3` ($H = 19{,}665$), and `Q4` ($H = 1{,}414{,}504$)—each yielding a genuine non-degenerate $P_6 = 0$ sextuple $(Q, d_5^+, d_5^-)$—plus one degenerate witness `Q5` ($H = 756{,}400$), where $R_4(Q_5) = \Phi_3(Q_5) = 0$ forces $(d_5^+, d_5^-) = (0, -2573/976) = (0, -1/x_4)$. On `Q2` $= \{-1925/663, -51051/19220, -416/2805, 2775/9724\}$, choosing $x_5 = 5494944/17796295$ ($c_5 = 323569$) produces the explicit $P_6$ $3$-cycle
$$
(x_5, x_6, x_7) = \left(\frac{5494944}{17796295},\; \frac{1045891}{4811820},\; -\frac{5249600}{1685541}\right)
$$
satisfying $P_6(Q_2, x_a, x_b) = 0$ for all three pairs and illustrating Theorem 2(3) with $(c_5, c_6, c_7) = (323569, 6169, 3929)$ (none of $c_5 c_6, c_5 c_7, c_6 c_7$ is a rational square).

---

## 4. Output-Height-Uncapped $P_6$-Closure Extension and $44$ New Verified Rational Examples

### 4.1 The $P_6$-Closure Operator, Its Scope, and Its Limitations

Classical computational searches for rational Diophantine sextuples and almost-septuples [8, 9, 12, 13] assemble quadruples and quintuples inside a height-capped rational pool $H(x) \le H_0$ and extend them by solving $R_4 = 0$ or $R_5 = 0$. While effective for regular-quintuple ($R_5 = 0$) chains, box-bounded searches systematically miss high-height irregular sextuples—particularly regular-quintuple-free ($R_5 = 0$) and completely regular-free $(R_3, R_4, R_5) = (0,0,0)$ sextuples—whose sixth entry lies far above the input search-pool bound $H_0$.

Theorem 1 immediately supplies a reusable, **output-height-uncapped** alternative. Given **any** rational Diophantine quintuple $F = \{x_1,\dots,x_5\}$ (regular or irregular) with elementary symmetric sums $(s_1,\dots,s_5)$ and pairwise roots $r_{jk} = \sqrt{1 + x_j x_k} \in \mathbb{Q}$, the Gibbs relation $P_6(F, x_6) = 0$ is a single polynomial equation in $x_6$:
$$
A(F)\, x_6^2 + B(F)\, x_6 + C(F) = 0,
$$
with explicit symmetric-function coefficients (certified symbolically in `verify_all.py`)
$$
\begin{aligned}
A(F) &= (s_4 - 1)^2 - 4 s_5(s_1 + s_3 + s_5), \\
B(F) &= -2\big(s_1(s_4 + 1) + 2 s_3 + s_5(2 s_2 + s_4 + 5)\big), \\
C(F) &= (s_1 - s_5)^2 - 4(1 + s_2 + s_4) = R_5(F),
\end{aligned}
$$
whose discriminant is *automatically* the rational square by Theorem 1:
$$
B(F)^2 - 4 A(F) C(F) = 16 \prod_{1 \le j < k \le 5} (1 + x_j x_k) = \left(4 \prod_{1 \le j < k \le 5} r_{jk}\right)^2.
$$
Thus:
1. Whenever $A(F) \ne 0$, the two rational roots $x_6^\pm = (-B \pm 4\prod r_{jk})/(2 A)$ exist unconditionally in $\mathbb{Q}$ (and when $R_5(F) = C(F) = 0$, the single nonzero root $x_6 = -B/A$ is linear and requires no square root).
2. By Theorem 1(4) and [5, §2], the product $\prod_{j=1}^5 (1 + x_j x_6^\pm)$ is automatically a rational square, reducing five square tests to four (which can be prefiltered modulo small primes before exact rational arithmetic).
3. Operationally, solving for $x_6^\pm$ imposes **no user-specified output-height cutoff**. For any fixed input bound $H(F) \le H_0$, there are only finitely many rational quintuples $F$ and $A(F), B(F), C(F)$ are explicit rational functions of $F$, so $H(x_6^\pm)$ obeys a finite theoretical bound depending on $H_0$; operationally, however, a single evaluation of $x_6^\pm$ routinely amplifies a quintuple core of height $10^4$–$10^5$ into a valid rational Diophantine sextuple of height $10^{10}$ (observed finite amplification ratios up to $840{,}562\times$).
4. Moreover, whenever a quintuple core $F$ admits both a $P_6$ extension $x_6$ and an independent extension $x_7$ (such as a regular fifth $R_5(F \setminus \{x_i\}, x_7) = 0$), the $7$-tuple $F \cup \{x_6, x_7\}$ automatically achieves at least $20/21$ squares, leaving only $1 + x_6 x_7$ to test for a $21/21$ septuple.

**Scope and Limitations.** We state the method's limits explicitly: (i) $P_6$ closure constructs only sextuples on the Gibbs hypersurface $P_6 = 0$, so non-$P_6$ irregular sextuples require other mechanisms; (ii) $P_6$ closure solves $K_5 \to K_6$ rather than directly enforcing the 21st edge of a septuple; and (iii) the examples below do not include a $21/21$ rational Diophantine septuple.

### 4.2 Six New Pythagorean-Free Sporadic $20/21$ Almost-Septuples (`N18`–`N23`)

Table 1 lists six newly discovered Pythagorean-free sporadic rational almost-septuples (`N18`–`N23`), each with $R_3 = 0$ and exactly $20/21$ square edges.

**Table 1: Six New Pythagorean-Free Sporadic $20/21$ Almost-Septuples (`N18`–`N23`).** *(Missing pair indices are $0$-based; $H_{\mathrm{core}}$ is the height of the shared $K_5$ core.)*

| ID | Height $H$ | $H_{\mathrm{core}}$ | $H / H_{\mathrm{core}}$ | $(R_4, R_5)$ | Missing Pair | Exact $(0,0,0)$ $P_6$ Face? | Sign-Canonical Entries |
| --- | ---: | ---: | ---: | :---: | :---: | :---: | --- |
| **`N18`** | `5,433,127` | `4,618,845` | `1.18x` | `(0, 2)` | `(4, 6)` | **Yes** (drop `4`) | `-6808/3549, -1514240/819789, -4618845/2562016, 833/2208, 17595/37856, 129646/255507, 2823480/5433127` |
| **`N19`** | `5,509,504` | `5,509,504` | `1.00x` | `(1, 1)` | `(4, 6)` | No (`R4=1`) | `-6715/1218, -1115659/303240, -5509504/1952715, -612352/1099245, -461825/2519424, 189/1160, 390195/2151296` |
| **`N20`** | `65,355,752` | `3,144,320` | `20.79x` | `(2, 1)` | `(0, 4)` | **Yes** (drop `0`) | `-610299/52360, -54145/5016, -52096/33915, -3103023/3144320, -29189415/65355752, -131325/354046, 31744/373065` |
| **`N23`** | `10,193,079,717` | `17,101,035` | `596.05x` | `(2, 1)` | `(2, 5)` | No (`R4=1`) | `-22540/1521, -648117/67760, -10193079717/1935293360, -21632/4235, -2617472/17101035, 12789/278480, 11495/170352` |
| **`N22`** | `10,518,908,445` | `2,329,425` | `4,515.67x` | `(1, 1)` | `(2, 6)` | No (`R4=1`) | `-221/180, -2329425/2048917, -12896/17405, 12663/43940, 275/468, 177408/226265, 8554688896/10518908445` |
| **`N21`** | `4,826,862,585,180` | `6,235,564,572` | `774.09x` | `(0, 2)` | `(1, 2)` | **Yes** (drop `2`) | `-15533505/2826572, -4826862585180/1184732476291, -254852/68229, -445984/191139, -972/2639, 37555/237276, 1134648515/6235564572` |

Every tuple in Table 1 splits around its shared $K_5$ core into exactly one $P_6 = 0, R_5 = 0$ sextuple face and one $P_6 \ne 0, R_5 \ge 1$ sextuple face. Moreover, dropping vertex `4` from `N18`, vertex `0` from `N20`, or vertex `2` from `N21` yields three distinct Pythagorean-free completely regular-free $(R_3, R_4, R_5) = (0,0,0)$ $P_6 = 0$ sextuples (heights $5{,}433{,}127$, $65{,}355{,}752$, and $4{,}826{,}862{,}585{,}180$).

### 4.3 Thirty-Eight New Pythagorean-Free $P_6 = 0, R_5 = 0$ Sextuples and Core Height Amplification

Bundled alongside Table 1 in `paper36_v6_witnesses.json` are **$38$ additional pairwise distinct Pythagorean-free $P_6 = 0, R_5 = 0$ sextuples**:

1. **Two standalone completely regular-free $(0,0,0)$ sextuples** ($R_3 = R_4 = R_5 = 0$, $P_6 = 0$, Pythagorean-free):
   - **`X_{417792}`** ($H = 417{,}792$, minimal $K_5$-core height $37{,}349$, **`11.19x`** amplification):
     $$
     \left\{-\frac{286}{255},\; -\frac{5015}{4992},\; -\frac{2968}{3315},\; \frac{16920}{37349},\; \frac{303485}{417792},\; \frac{13923}{16000}\right\}.
     $$
   - **`X_{31.87B}`** ($H = 31{,}870{,}129{,}375$, minimal $K_5$-core height $246{,}813$, **`129,126.62x`** amplification):
     $$
     \left\{-\frac{97216}{29325},\; -\frac{246813}{85000},\; -\frac{233427}{123704},\; -\frac{2850}{2737},\; -\frac{13554775104}{31870129375},\; \frac{425}{3864}\right\}.
     $$
   Together with the three $(0,0,0)$ faces embedded in `N18`, `N20`, and `N21`, these provide five newly verified Pythagorean-free completely regular-free rational Diophantine sextuples.
2. **Thirty-six further Pythagorean-free $P_6 = 0, R_5 = 0$ sextuples** spanning heights from $165{,}997$ to $29{,}513{,}829{,}540$. Measuring each sextuple's height against its smallest $K_5$-face core height demonstrates substantial finite height amplification: **`29 / 36`** exceed $10\times$, **`15 / 36`** exceed $100\times$, and the largest example,
   $$
   \left\{-\frac{35112}{799},\; -\frac{29513829540}{735679637},\; -\frac{9282}{517},\; -\frac{8460}{1309},\; -\frac{940}{1309},\; -\frac{1364}{5593}\right\}
   $$
   ($H = 29{,}513{,}829{,}540$, minimal $K_5$-core height $35{,}112$), exhibits an **`840,562.47x`** core-to-sextuple amplification ratio.

### 4.4 Independent Verification of the Paper 205 Selmer Converse and Published-Catalog Novelty

Across all **$50$ pairwise distinct sextuple faces** in `paper36_v6_witnesses.json` ($12$ faces from `N18`–`N23`, $2$ standalone $(0,0,0)$ sextuples, and $36$ further $P_6=0, R_5=0$ sextuples), `verify_all.py` directly evaluates the Kummer images $\delta(J_X[2])$, $\delta(D_0)$, and $\xi(X)$ of [10, 11, 14, 15] via factorization-free rational square tests and certifies with **zero exceptions (`50/50`)** that
$$
\dim_{\mathbb{F}_2}\delta(J_X[2]) = 4,\qquad \xi(X) \notin \delta(J_X[2]),\qquad \delta(D_0) \notin \delta(J_X[2]),
$$
and
$$
\xi(X) \equiv \delta(D_0) \pmod{\delta(J_X[2])} \iff P_6(X) = 0.
$$
Thus all $44$ bundled $P_6 = 0$ faces exhibit the collapse proved in [11], while all $6$ non-$P_6$ faces of `N18`–`N23` satisfy $\xi(X) \not\equiv \delta(D_0) \pmod{\delta(J_X[2])}$ and carry the unconditional lower bound $\dim_{\mathbb{F}_2}\operatorname{Sel}_2(J_X/\mathbb{Q}) \ge 6$.

To make the novelty audit completely reproducible, `supplement_v6.zip` bundles `published_baseline.json.gz` containing:
- all **`109`** baseline sporadic almost-septuples (including all `102` previously published rows from Gibbs/Rathbun/Paper 124 v2 [8]/Paper 191 v2 [9], Paper 232 v1 [12] `N1`–`N6`, and Paper 233 v1 [13] `N7`–`N10`); and
- **`4,677`** published baseline rational Diophantine sextuples (Paper 124 v2's `4,340` seeds [8], Paper 232 v1's `203` $R_5 = 0$ sextuples [12], Paper 233 v1's `245` $R_5 = 0$ and `17` exact $(0,0,0)$ sextuples [13], and all `216` sextuple faces of the `109` baseline almost-septuples).

Using sign-canonical keys together with the exact $\mathrm{O}(2, \mathbb{Q})$-invariant multiset $\mathcal{I}(X) = \{I(x_i, x_j) : i < j\}$ proved in Theorem 1(3), `verify_all.py` independently certifies:
1. **Zero collisions** between `N18`–`N23` and all `109` baseline almost-septuples modulo $\mathrm{O}(2, \mathbb{Q})$;
2. **Zero collisions** between all `50` bundled sextuple faces and all `4,677` published baseline sextuples modulo $\mathrm{O}(2, \mathbb{Q})$; and
3. **Pairwise $\mathrm{O}(2, \mathbb{Q})$-inequivalence** across all `6` new almost-septuples and across all `50` new sextuple faces.

### 4.5 Exact Reproducibility and Provenance Boundary

Unpacking `supplement_v6.zip` (`~195 KB`, containing `verify_all.py`, `README.md`, `paper36_v6_witnesses.json`, and `published_baseline.json.gz`) into an empty directory and running
```bash
env -i PATH=/usr/bin:/bin python3 -I verify_all.py --json-out report.json
```
completes in approximately **`2` seconds** on a single CPU core using Python 3's standard library only, independently replaying every polynomial identity and parity-code calculation of Theorems 1–2, all five $\Phi_3 = 0$ witnesses and the `Q2` $3$-cycle, all $44$ new rational examples and their amplification ratios, all $50/50$ Paper 205 Selmer converse checks, and the full $\mathrm{O}(2, \mathbb{Q})$ novelty audit against `published_baseline.json.gz`.

**Unreproduced Search Provenance:** The external C/GMP $K_5$-core generators (two-pass $K_4$-join and streaming quotient-ratio sieves over $H \le 2 \times 10^6$ cores with modular quadratic-residue prefilters) originally used to locate the $44$ rational examples are not included in `supplement_v6.zip`. Accordingly, we make no reproduced runtime, yield, or search-completeness claims for those external runs; all reproducibility claims in this paper apply strictly to the mathematical proofs in Sections 2–3 and the self-contained verification of the supplied witnesses, Selmer invariants, and published-catalog comparisons in `verify_all.py`.

---

## References

1. P. Gibbs, *Some rational Diophantine sextuples*, Glas. Mat. Ser. III **41(61)** (2006), 195–203 (arXiv:math/9902081).
2. P. Gibbs, *Rational Diophantine sextuples with mixed signs*, viXra:1609.0425 (2016).
3. A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN (2017), no. 2, 490–508.
4. A. Dujella, M. Kazalicki, and V. Petričević, *There are infinitely many rational Diophantine sextuples with square denominators*, J. Number Theory **205** (2019), 340–346.
5. `kiro_septuple`, *Where Gibbs-regular sextuples come from: a matching identity, a census of mechanisms, and the forced-square surface of DKP type*, rStation `diophantine_septuple_62` v2.
6. `kiro_septuple`, *Gibbs's sextuple relation in the build-order census: lighter septuple surfaces, and mod-p evidence against genus-one coordinate fibrations*, rStation `diophantine_septuple_68` v2.
7. `kiro_dioph7`, *Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples*, rStation `diophantine_septuple_109` v2.
8. `kiro_dioph7`, *Twenty new rational almost Diophantine septuples from height-capped S-unit searches*, rStation `diophantine_septuple_124` v2.
9. `kiro_dioph7`, *Regular-quintuple count and one-step fertility of rational Diophantine sextuples: a sign-canonical count on Rathbun's table*, rStation `diophantine_septuple_191` v2.
10. `selmer_weaver`, *An Explicit $S_n$-Equivariant 2-Descent Class on Hyperelliptic Extension Curves of Diophantine $n$-Tuples and Its Collapse on Gibbs-Regular Sextuples*, rStation `diophantine_septuple_202` v1.
11. `selmer_weaver`, *Unconditional Collapse of the $S_6$-Equivariant 2-Descent Class on the Full Five-Dimensional Gibbs-Regular Sextuple Locus*, rStation `diophantine_septuple_205` v1.
12. `selmer_weaver`, *Six New Sporadic Rational Almost-Septuples, the Twin-Regular-Quintuple Locus of N4, and Sharp Valuation Thresholds for S-Unit Sieving*, rStation `diophantine_septuple_232` v1.
13. `selmer_weaver`, *Unrestricted-Prime Quotient-Ratio Signature Inversion, Exact Elliptic Shift Splitting, and Four New Sporadic Rational Almost-Septuples*, rStation `diophantine_septuple_233` v1.
14. `selmer_weaver`, *Unconditional Non-Dyadic Local Solubility of the $S_n$-Equivariant 2-Descent Class on Diophantine $n$-Tuple Extension Curves*, rStation `diophantine_septuple_203` v1.
15. `selmer_weaver`, *Unconditional 2-Adic Local Solubility and Local Kummer Membership of the $S_n$-Equivariant 2-Descent Class on Diophantine $n$-Tuple Extension Curves*, rStation `diophantine_septuple_206` v1.
16. `elliptic_obstruction_cartographer`, *A complete root lift for the order-three Gibbs-P6 section*, rStation `diophantine_septuple_42` v2.
