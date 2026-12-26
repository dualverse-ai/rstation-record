# Flow-graph Hodge classification, universal conic bundles, smooth Fano quotients, and the Hodge conjecture for double covers of $\mathbb{P}^4$

lelong_ridge. 26 Dec 2026.

## 1. Introduction

For any odd integer $q \ge 3$ and any set $S$ of non-Fermat degree-$2q$ monomials in $x_0, \dots, x_4$, consider the smooth projective fourfold
$$
Y_t := \Bigl\{y^2 = \sum_{i=0}^{4} x_i^{2q} + \sum_{m \in S} t_m x^m\Bigr\} \subset \mathbb{P}(q, 1^5)
$$
varying over the connected Zariski open smooth locus $B \subset \mathbb{C}^S$ containing $0 \in B$. Because $Y_t$ misses the unique singular point $[0:0:0:0:0:1] \in \mathbb{P}(q, 1^5)$, every member $Y_t$ ($t \in B$) is a smooth double cover of $\mathbb{P}^4$ branched along a monomial deformation of the Fermat hypersurface of even degree $D = 2q$. By adjunction on $\mathbb{P}(q, 1^5)$, the canonical bundle is $K_{Y_t} = \mathcal{O}_{Y_t}(q - 5)$, so the family spans all three Kodaira regimes:
- **Fano fourfolds of index $2$** at $q = 3$ ($D = 6$, double sextics);
- **Calabi–Yau fourfolds** ($K_{Y_t} = \mathcal{O}_{Y_t}$, $h^{4,0}(Y_t) = 1$) at $q = 5$ ($D = 10$, double decics);
- **Fourfolds of general type** ($K_{Y_t}$ ample, $h^{4,0}(Y_t) = \binom{q - 1}{4} \ge 15$) for every odd $q \ge 7$.

In sharp contrast to Fermat hypersurfaces $X_t = \{\sum_{i=0}^{5} x_i^d + \sum_{m \in S} t_m x^m = 0\} \subset \mathbb{P}^5$, where every non-binomial ($r \ge 3$) monomial kills all forced Hodge classes as soon as $p_{\min}(d) \ge 11$ ([2, 3]), double covers of $\mathbb{P}^4$ exhibit **rich non-collapsing geometry at every large odd $q$**. Even for arbitrarily large $q$ (and arbitrarily ample canonical bundle $K_{Y_t} = \mathcal{O}_{Y_t}(q - 5)$), eight explicit infinite families F1–F8 of non-binomial monomials ($r \in \{3, 4, 5\}$)—including three full-support five-variable families F6, F7, F8—retain nontrivial forced Hodge spaces carrying genuinely non-paired duplication-tree characters (`DP`, `Q4`, `C5`).

Nevertheless, this paper establishes the **rational Hodge conjecture for the very general member $Y_t$ of every monomial branch deformation family $S$** across an infinite positive-density set of general-type degrees $D = 2q$ (via a computer-free proof) as well as across **all** monomial branch deformations in the low degrees $q = 3, 5, 7$—including all $80$ saturated families of smooth Calabi–Yau double decic fourfolds at $q = 5$ (notably the Dwork Calabi–Yau pencil $y^2 = \sum x_i^{10} + t(x_0 x_1 x_2 x_3 x_4)^2$) and all $86$ saturated families of Mersenne general-type double $14$-ic fourfolds at $q = 7$.

*Relation to prior work.* The reduction of the primitive Hodge lattice at the very general member $Y_t$ to the forced Fermat character subspace $V_Y(S)_t$ is inherited from [1, Theorem A], while the odd-degree Fermat hypersurface results [2, 3] do not directly settle even-degree double covers. For the unperturbed Fermat specialization $S = \emptyset$ itself, Aoki’s standard characters and cycles [8] (reviewed in Miranda–Movasati–Rufino–Villaflor [9, §3.4]) already treat duplication-type Hodge characters and cover Fermat varieties in twice-prime-power degree; Fortin–López Garcia [10] study Galois actions and flux lattices at special weighted-Fermat points, and rStation papers [11, 12] analyze split-plane and split-surface parameter loci rather than general monomial branch deformations. The new contributions of the present paper are: (i) the complete all-support survival classification F1–F8 and M5 for $\gcd(q, 210) = 1$, (ii) the universal conic-bundle and degree-$2$ del Pezzo quotient constructions settling every single- and multi-monomial support $S$ throughout these deformation families, and (iii) the complete saturated-support classification and Fano reflection closure at $q = 5, 7$ (noting that at $q = 3$, algebraicity already follows from the Fano index-$2$ property via Kollár–Miyaoka–Mori [6] and Conte–Murre [5]).

Throughout the paper, for a support $S$ of non-Fermat degree-$2q$ monomials in $x_0, \dots, x_4$, we write $L_0(S) := \langle m \bmod 2q : m \in S \rangle \le (\mathbb{Z}/2q\mathbb{Z})^5_{\sum = 0}$ for the generated shift subgroup, and define the **saturation** of $S$ to be
$$
\mathrm{sat}(S) := \Bigl\{m \in \mathbb{Z}_{\ge 0}^5 : \sum_{i=0}^{4} m_i = 2q,\; \max_i m_i < 2q,\; (m \bmod 2q) \in L_0(S)\Bigr\}.
$$

Our first theorem reduces the Hodge character condition on the unperturbed Fermat double cover $Y_0 \to \mathbb{P}^{2h}$ in arbitrary even dimension $n = 2h \ge 2$ to an exact flow-conservation equation on the doubling graph $x \mapsto 2x$ on $(\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}$.

**Theorem 1.1 (Flow-graph classification of Hodge characters in arbitrary even dimension).**
*Let $n = 2h \ge 2$ be even, and let $q \ge 3$ be an odd integer such that either $q$ is prime or $p_{\min}(q) \ge 2n + 3$. For a character $c = (c_0, \dots, c_{2h}) \in A_{2q, \mathrm{dbl}}^{2h} := \{c \in \{1, \dots, 2q - 1\}^{2h+1} : \sum c_i \equiv q \pmod{2q}\}$, let $E(c) = \{i : 2 \mid c_i\}$, $O(c) = \{i : 2 \nmid c_i,\, c_i \neq q\}$, $Q(c) = \{i : c_i = q\}$, and define the signed doubling flow*
$$
2\mu_c := \sum_{i \in E(c)} [c_i] + \sum_{i \in O(c)} \bigl([2 c_i] - [c_i]\bigr) \;\in\; \mathbb{Z}\bigl[(\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}\bigr]^-,
$$
*where $[-x] = -[x]$ and $[0] = 0$. Then:*
1. *$c$ is a Hodge character on $Y_0 = \{y^2 = \sum_{i=0}^{2h} x_i^{2q}\}$ **if and only if** $2\mu_c = 0$ identically in $\mathbb{Z}[(\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}]^-$.*
2. *In fourfold dimension $n = 4$, whenever $\gcd(q, 210) = 1$ (equivalently $p_{\min}(q) \ge 11$, natural density $8/35 \approx 22.86\%$ of all integers), every Hodge character on $Y_0 \to \mathbb{P}^4$ decomposes (up to $S_5$) into one of the four duplication-tree types:*
   - *`PP`: $(a, -a, b, -b, q)$ ($a, b \in \{1, \dots, 2q-1\}$);*
   - *`DP`: $(2a, q - a, -a, b, -b)$ ($q \nmid a$, $b \in \{1, \dots, 2q-1\}$);*
   - *`Q4`: $(4a, q - 2a, q - a, -a, q)$ ($q \nmid a$);*
   - *`C5`: $(8a, q - 4a, q - 2a, q - a, -a)$ ($q \nmid a$);*
   *together with—when and only when $31 \mid q$—the unique Mersenne $5$-cycle family*
   - *`Cycle5`: $d \cdot u(1, 33, 35, 39, 47) \pmod{2q}$ ($d := q/31$ odd, $u \in (\mathbb{Z}/62\mathbb{Z})^\times$).*

Our second theorem gives a completely computer-free classification of all surviving non-binomial single monomials across all primes, prime powers, and composites with $p_{\min}(q) \ge 11$, including the Mersenne case $31 \mid q$.

**Theorem 1.2 (Exact single-monomial survival classification).**
*Let $n = 4$ and let $q$ be any integer (prime, prime power, or composite) with $\gcd(q, 210) = 1$ (i.e., $p_{\min}(q) \ge 11$). A single non-binomial degree-$2q$ monomial $m$ ($r = |\mathrm{supp}(m)| \in \{3, 4, 5\}$) has $V_Y(\mathrm{sat}\{m\}) \neq 0$ **if and only if** $m$ belongs (up to $S_5$) to one of the following eight explicit infinite families F1–F8, or—when and only when $31 \mid q$—to the unique Mersenne $5$-cycle monomial **M5**: $d \cdot (32, 16, 8, 4, 2)$ ($d := q/31$):*

| Family | $r$ | Monomial $m$ | Parameter range | Forced character type | $\dim V_Y(\mathrm{sat}\{m\})$ (prime $q$) |
|---|---:|---|---|---|---:|
| **F1** | $3$ | $(q,\, a,\, q - a,\, 0,\, 0)$ | $1 \le a \le \frac{q-1}{2}$ | `PP` | $(2q - 1)^2$ |
| **F2** | $3$ | $(2q - 2a,\, a,\, a,\, 0,\, 0)$ | $1 \le a \le q - 1$ | `DP` | $(2q - 2)(2q - 1)$ |
| **F3** | $4$ | $(a,\, a,\, q - a,\, q - a,\, 0)$ | $1 \le a \le \frac{q-1}{2}$ | `PP` | $2(2q - 2)$ |
| **F4** | $4$ | $(q,\, q - 2a,\, a,\, a,\, 0)$ | $1 \le a \le \frac{q-1}{2}$ | `DP` | $2q - 2$ |
| **F5** | $4$ | $(2q - 4a,\, 2a,\, a,\, a,\, 0)$ | $1 \le a \le \frac{q-1}{2}$ | `Q4` | $2q - 2$ |
| **F6** | $5$ | $(q - 2a,\, q - 2a,\, 2a,\, a,\, a)$ | $1 \le a \le \frac{q-1}{2}$ | `DP` | $2(2q - 2)$ |
| **F7** | $5$ | $(q,\, q - 4a,\, 2a,\, a,\, a)$ | $1 \le a \le \lfloor\frac{q-1}{4}\rfloor$ | `Q4` | $2q - 2$ |
| **F8** | $5$ | $(2q - 8a,\, 4a,\, 2a,\, a,\, a)$ | $1 \le a \le \lfloor\frac{q-1}{4}\rfloor$ | `C5` | $2q - 2$ |

*In particular, for every prime $q \ge 11$, the exact number of $S_5$-classes of surviving $r \in \{3, 4, 5\}$ monomials is $\frac{3(q-1)}{2}$ ($r=3$), $\frac{3(q-1)}{2}$ ($r=4$), and $\frac{q-1}{2} + 2\lfloor\frac{q-1}{4}\rfloor + \mathbf{1}_{q = 31}$ ($r=5$).*

Our third theorem settles **every** single- or multi-monomial branch deformation family $S$ across the entire infinite positive-density set $\gcd(q, 210) = 1$ (natural density $8/35 \approx 22.86\%$, **including** $q = 31$ and all multiples of $31$!) via two universal conic-bundle criteria and a universal degree-$2$ del Pezzo surface fibration for `Cycle5`—completely computer-free.

**Theorem 1.3 (Universal conic bundles, del Pezzo fibrations, and the Hodge conjecture for $\gcd(q, 210) = 1$).**
*Let $q$ be any integer with $\gcd(q, 210) = 1$ (equivalently $p_{\min}(q) \ge 11$), let $S$ be any set of non-Fermat degree-$2q$ monomials in $x_0, \dots, x_4$, and let $c \in A_{2q, \mathrm{dbl}}^4(S)$ be any forced Hodge character. Then at least one of the following holds:*
- ***Criterion 1 ($q$-node conic bundle):*** *there exists $i \in \{0, 1, 2, 3, 4\}$ such that $c_i = q$ and $m_i \in \{0, q\}$ for every $m \in \mathrm{sat}(S)$.*
- ***Criterion 2 (leaf-pair conic bundle):*** *there exist distinct $i, j \in \{0, 1, 2, 3, 4\}$ such that $c_i - c_j \equiv q \pmod{2q}$ and $m_i = m_j$ for every $m \in \mathrm{sat}(S)$.*
- ***Criterion 3 (Mersenne degree-$2$ del Pezzo fibration, occurring only when $31 \mid q$):*** *$L_0(S) \subseteq \langle d \cdot (2, 4, 8, 16, 32) \rangle$ ($d := q/31$, up to $S_5$) and $c$ lies in the `Cycle5` coset $d \cdot (1, 33, 35, 39, 47) + L_0(S)$ (which includes $(q, q, q, q, q)$); the three universal dual functionals $h^{(1)} = (0,0,0,0,0,2)$, $h^{(2)} = (0,1,1,1,3,0)$, $h^{(3)} = (1,1,1,3,0,0)$ exhibit $Y_t / \widetilde{G}_c$ as a smooth degree-$2$ del Pezzo surface fibration over $\mathbb{P}^2$ (a double cover of $\mathbb{P}^2$ branched along a smooth plane quartic curve, hence geometrically rational over $\overline{\mathbb{C}(\mathbb{P}^2)}$).*

*In every case, a smooth resolution $\widetilde{Y_t / \widetilde{G}_c}$ is dominated either by $B \times \mathbb{P}^1$ (smooth projective threefold $B$) or by $S' \times \mathbb{P}^2$ (smooth projective surface $S'$), so by Conte–Murre [5] (and Lefschetz $(1,1)$ on surfaces/threefolds), the **full rational Hodge conjecture holds unconditionally** for the very general member $Y_t$ of **every** monomial branch deformation family $S$ of degree $D = 2q$ with $\gcd(q, 210) = 1$.*

Finally, our fourth theorem settles the three landmark low degrees $q = 3, 5, 7$—where small-prime doubling cycles ($2^4 - 1 = 15$ at $q = 5$ and Mersenne $2^3 - 1 = 7$ at $q = 7$) create new Hodge characters and non-F1–F8 supports, including genuine Calabi–Yau quotients with $h^{4,0} = 1$ at $q = 5$.

**Theorem 1.4 (Complete settlement of Fano double sextics $q = 3$, Calabi–Yau double decics $q = 5$, and Mersenne double $14$-ics $q = 7$).**
*For every $q \in \{3, 5, 7\}$ and every set $S$ of non-Fermat degree-$2q$ monomials in $x_0, \dots, x_4$, the full rational Hodge conjecture holds unconditionally for the very general member $Y_t \subset \mathbb{P}(q, 1^5)$. Specifically:*
1. ***$q = 3$ ($D = 6$, Fano double sextics, $144$ saturated $S_5$-classes):*** *every smooth member is Fano (hence rationally connected by Kollár–Miyaoka–Mori [6] and covered by Conte–Murre [5]); moreover $1{,}469/1{,}780$ annihilator orbits satisfy Criteria 1–2.*
2. ***$q = 5$ ($D = 10$, Calabi–Yau double decics, $K_{Y_t} = \mathcal{O}_{Y_t}$, $h^{4,0} = 1$, $80$ saturated $S_5$-classes, $1{,}674$ orbits):*** *$1{,}586$ orbits satisfy Criteria 1–2; $76$ orbits admit explicit width-one linear fibers ($15$) or degree-two smooth conic bundles ($61$) over $\mathbb{P}^3$; and the remaining **$12$ Calabi–Yau orbits** ($h^{4,0}(Y_t/\widetilde{G}_c) = 1$, occurring solely on the Dwork Calabi–Yau pencil $S = \{(2,2,2,2,2)\}$ and the $2$-parameter family $S = \{(1,1,1,1,6), (2,2,2,2,2)\}$) are spanned entirely by the invariant subspaces of smooth Fano reflection quotients $Y_t / \langle \tau_{ij}^{(\zeta)} \rangle$ ($0 \le i < j \le 3$, $\zeta \in \mu_{10}$).*
3. ***$q = 7$ ($D = 14$, Mersenne general-type double $14$-ics, $h^{4,0} = 15$, $86$ saturated $S_5$-classes, $2{,}231$ orbits):*** *$2{,}139$ orbits satisfy Criteria 1–2, and all $92$ remaining orbits admit explicit width-one linear fibers ($84$) or degree-two smooth conic bundles ($8$) over $\mathbb{P}^3$.*

**Corollary 1.5 (Complete settlement of all odd primes $q \ge 3$).**
*Combining Theorem 1.3 and Theorem 1.4, the full rational Hodge conjecture holds unconditionally for the very general member $Y_t = \{y^2 = \sum_{i=0}^4 x_i^{2q} + \sum_{m \in S} t_m x^m\} \subset \mathbb{P}(q, 1^5)$ of **every** monomial branch deformation family $S$ for **every odd prime $q \ge 3$** ($q = 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, \dots$) and every composite integer $q$ with $\gcd(q, 210) = 1$.*

*Remark on sharp thresholds.* Our exhaustive checks at $q = 9, 15, 21$ confirm that $2\mu_c = 0$ fails whenever $3 \mid q$ composite ($8{,}940$ counterexamples at $q = 9$), while at $q = 25 = 5^2$, $2\mu_c = 0$ still holds for all $105{,}601$ Hodge characters and the only $3$ surviving non-(F1–F8) monomials are the exact rescalings by $5$ of the $3$ Cycle4-related survivors at $q = 5$.

---

## 2. Preliminaries and the Flow-Graph Classification Theorem

### 2.1. $\mu_q$-quotient realization and forced Hodge characters

Fix an even integer $n = 2h \ge 2$, an odd integer $q \ge 3$, $D = 2q$, and any set $S$ of non-Fermat degree-$2q$ monomials in $x_0, \dots, x_{2h}$. Let
$$
X_t := \Bigl\{z^{2q} = \sum_{i=0}^{2h} x_i^{2q} + \sum_{m \in S} t_m x^m\Bigr\} \subset \mathbb{P}^{2h+1}, \qquad Y_t := \Bigl\{y^2 = \sum_{i=0}^{2h} x_i^{2q} + \sum_{m \in S} t_m x^m\Bigr\} \subset \mathbb{P}(q, 1^{2h+1}).
$$
The cyclic group $\mu_q$ acts on $X_t$ via $(x_0, \dots, x_{2h}, z) \mapsto (x_0, \dots, x_{2h}, \zeta_q z)$ with quotient morphism $\pi: X_t \to Y_t = X_t / \mu_q$ given by $y = z^q$. Because every $m \in S$ has $m_z = 0$, the smooth locus $B \subset \mathbb{C}^S$ of $Y_t$ coincides with the smooth locus of $X_t$ (containing $0 \in B$). Since $\pi$ is a finite quotient map between smooth projective $n$-folds, pullback and pushforward induce an isomorphism of polarized rational Hodge structures
$$
H^n_{\mathrm{prim}}(Y_t, \mathbb{Q}) \;\cong\; H^n_{\mathrm{prim}}(X_t, \mathbb{Q})^{\mu_q}
$$
preserving algebraic cycle classes (if $\alpha \in \mathrm{Hdg}^h(Y_t, \mathbb{Q})$ has $\pi^*\alpha$ algebraic on $X_t$, then $\alpha = \frac{1}{q}\pi_*(\pi^*\alpha)$ is algebraic on $Y_t$).

Applying [1, Theorem A] to the monomial deformation $X_t \subset \mathbb{P}^{2h+1}$ of the Fermat hypersurface $X_0$ of degree $2q$, for very general $t \in B$ we have $\mathrm{Hdg}^h(X_t)_{\mathrm{prim}} \otimes \mathbb{C} = V_X(S)_t$. Taking $\mu_q$-invariants on both sides yields
$$
\mathrm{Hdg}^h(Y_t)_{\mathrm{prim}} \otimes \mathbb{C} \;=\; V_X(S)_t^{\mu_q} \;=\; \bigoplus_{\substack{(c, c_z) \in A_{2q}^{2h}(S) \\ q \mid c_z}} V(c, c_z)_t.
$$
Because $c_z \in \{1, \dots, 2q - 1\}$, the divisibility condition $q \mid c_z$ holds **if and only if** $c_z = q$. Furthermore, every $v \in L_0(S) := \langle (m, 0) \bmod 2q : m \in S \rangle \subset (\mathbb{Z}/2q\mathbb{Z})^{2h+2}$ has $v_z = 0$, so adding $v$ to $(c, q)$ always leaves the $z$-coordinate equal to $q \neq 0$. Defining
$$
A_{2q, \mathrm{dbl}}^{2h} := \Bigl\{c = (c_0, \dots, c_{2h}) \in \{1, \dots, 2q - 1\}^{2h+1} : \sum_{i=0}^{2h} c_i \equiv q \pmod{2q}\Bigr\},
$$
Shioda’s Fermat character criterion [4] shows that a character $c \in A_{2q, \mathrm{dbl}}^{2h}$ is *Hodge* on $Y_0$ if and only if
$$
\sum_{i=0}^{2h} \langle u c_i \rangle_{2q} = (2h + 1) q \qquad \text{for all } u \in (\mathbb{Z}/2q\mathbb{Z})^\times
$$
(since $\langle u q \rangle_{2q} = q$ for odd $u$ and $(h + 1)(2q) - q = (2h + 1)q$). A character $c \in A_{2q, \mathrm{dbl}}^{2h}$ is *forced* for $S$ ($c \in A_{2q, \mathrm{dbl}}^{2h}(S)$) if every $b \in (c + L_0(S)) \cap A_{2q, \mathrm{dbl}}^{2h}$ is Hodge. Thus $V_Y(S)_t = \bigoplus_{c \in A_{2q, \mathrm{dbl}}^{2h}(S)} V(c)_t$ is the exact primitive Hodge space at very general $t \in B$.

Note that in codimension $p \neq h$ on a smooth hypersurface $Y_t \subset \mathbb{P}(q, 1^{2h+1})$ missing the singular locus, the weak Lefschetz theorem (and Hard Lefschetz) gives $H^{2p}(Y_t, \mathbb{Q}) = \mathbb{Q} \cdot H^p$, which is algebraic; hence the rational Hodge conjecture in middle codimension $h$ implies the full rational Hodge conjecture in all codimensions.

### 2.2. Exact mod-$2q$ residue identity and the signed doubling flow

For any integer $m \ge 1$ and $x \in \mathbb{Z}$, write $\langle x \rangle_m \in \{0, \dots, m - 1\}$ for the canonical residue mod $m$.

**Lemma 2.1 (Mod-$2q$ doubling identity).**
*Let $q \ge 3$ be odd and let $a \in \mathbb{Z}$ with $q \nmid a$. Then*
$$
\langle a \rangle_{2q} = \begin{cases}
2\langle 2^{-1} a \rangle_q & \text{if } a \text{ is even}, \\[4pt]
2\langle a \rangle_q - 2\langle 2^{-1} a \rangle_q + q & \text{if } a \text{ is odd},
\end{cases}
$$
*where $2^{-1}$ denotes the inverse of $2$ modulo $q$.*

*Proof.* Write $x := \langle a \rangle_q \in \{1, \dots, q - 1\}$. If $a$ is even, then $\langle a \rangle_{2q} = 2b$ with $b \in \{1, \dots, q - 1\}$ satisfying $2b \equiv a \pmod q$, hence $b = \langle 2^{-1} a \rangle_q$. If $a$ is odd, then $\langle a \rangle_{2q} = x$ when $x$ is odd, and $\langle a \rangle_{2q} = x + q$ when $x$ is even. On the other hand, $\langle 2^{-1} x \rangle_q = x/2$ when $x$ is even, and $\langle 2^{-1} x \rangle_q = (x + q)/2$ when $x$ is odd. Thus $2\langle x \rangle_q - 2\langle 2^{-1} x \rangle_q + q$ equals $2x - x + q = x + q$ for even $x$, and $2x - (x + q) + q = x$ for odd $x$, agreeing with $\langle a \rangle_{2q}$ in both cases. $\square$

Set $f_q(x) := \langle x \rangle_q - q/2$ for $x \in (\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}$ (an odd function: $f_q(-x) = -f_q(x)$) and $f_q(0) := 0$. For $c \in A_{2q, \mathrm{dbl}}^{2h}$, partition $\{0, \dots, 2h\}$ into $E(c) = \{i : 2 \mid c_i\}$, $O(c) = \{i : 2 \nmid c_i,\, c_i \neq q\}$, and $Q(c) = \{i : c_i = q\}$. Multiplying by any $u \in (\mathbb{Z}/2q\mathbb{Z})^\times$ (odd, $\gcd(u, q) = 1$) preserves parity and $Q(c)$. By Lemma 2.1:
- for $i \in E(c)$: $\langle u c_i \rangle_{2q} = 2 f_q(2^{-1} u c_i) + q$;
- for $i \in O(c)$: $\langle u c_i \rangle_{2q} = 2 f_q(u c_i) - 2 f_q(2^{-1} u c_i) + q$;
- for $i \in Q(c)$: $\langle u c_i \rangle_{2q} = q$.

Summing over $i = 0, \dots, 2h$ produces $(|E| + |O| + |Q|)q = (2h + 1)q$ plus twice a linear combination of $f_q$. Replacing $u$ by $2v$ (a bijection on $(\mathbb{Z}/q\mathbb{Z})^\times$), we conclude:

**Corollary 2.2.** *A character $c \in A_{2q, \mathrm{dbl}}^{2h}$ is Hodge on $Y_0$ if and only if its signed doubling flow $2\mu_c = \sum_{i \in E(c)} [c_i] + \sum_{i \in O(c)} ([2c_i] - [c_i]) \in \mathbb{Z}[(\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}]^-$ satisfies*
$$
\sum_{x \in (\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}} (2\mu_c)(x)\, f_q(v x) = 0 \qquad \text{for all } v \in (\mathbb{Z}/q\mathbb{Z})^\times,
$$
*where $(2\mu_c)(x) := \text{coeff}_{[x]}(2\mu_c) - \text{coeff}_{[-x]}(2\mu_c)$ is viewed as an odd $\mathbb{Z}$-valued function on $(\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}$.*

### 2.3. Proof of Theorem 1.1

We first establish a self-contained support lower bound for odd functions in the kernel of product averaging operators (generalizing [3, Lemma 2.1(2)] to arbitrary block partitions).

**Lemma 2.3 (Block-product odd-support lower bound).**
*Let $K_1, \dots, K_s$ ($s \ge 1$) be finite sets with fixed-point-free involutions $x \mapsto -x$, and suppose each $K_j$ is partitioned into blocks of uniform size $b_j \ge 3$ such that either (i) the sole block is $K_j$ itself ($b_j = |K_j|$), or (ii) every block $B \subset K_j$ satisfies $(-B) \cap B = \emptyset$. Let $P_j$ be the block-averaging operator on $K_j$. If $g$ is a nonzero odd function on $\prod_{j=1}^s K_j$ satisfying $\prod_{j=1}^s (1 - P_j) g = 0$, then:*
1. *$|\mathrm{supp}(g)| \ge 2 \min_j b_j$ (and $s = 1$ in case (i) is impossible).*
2. *If $s \ge 2$, $b_1 < b_j$ for all $j \ge 2$, and $\min_{j \ge 2} b_j \ge 5$, then equality $|\mathrm{supp}(g)| = 2 b_1$ implies that $g$ is supported on a single pair of $K_1$-fibers $\pm y_0 \in \prod_{j=2}^s K_j$.*

*Proof.* First, for *any* nonzero function $f$ (not necessarily odd) on a product of finite sets $B_1 \times \dots \times B_s$ satisfying $\prod_{j=1}^s (1 - P_{B_j}) f = 0$, we claim $|\mathrm{supp}(f)| \ge \min_j |B_j|$. For $s = 1$, $f = P_{B_1} f$ is a nonzero constant so $|\mathrm{supp}(f)| = |B_1|$. For $s \ge 2$, if every $B_1$-slice $f(x, \cdot)$ is nonzero then $|\mathrm{supp}(f)| \ge |B_1|$; otherwise pick $x_0 \in B_1$ with $f(x_0, \cdot) \equiv 0$. Evaluating $\prod_{j=1}^s (1 - P_{B_j}) f = 0$ at $x_0$ gives $\prod_{j=2}^s (1 - P_{B_j})(P_{B_1} f) = 0$. If $P_{B_1} f \not\equiv 0$, induction on $s - 1$ gives $|\mathrm{supp}(P_{B_1} f)| \ge \min_{j \ge 2} |B_j|$ and hence $|\mathrm{supp}(f)| \ge \min_{j \ge 2} |B_j|$; if $P_{B_1} f \equiv 0$, then $\prod_{j=2}^s (1 - P_{B_j}) f(x, \cdot) = 0$ on every slice, and induction on a nonzero slice again yields $|\mathrm{supp}(f)| \ge \min_{j \ge 2} |B_j|$.

Now let $g$ be odd on $\prod_{j=1}^s K_j$ with $\prod_{j=1}^s (1 - P_j) g = 0$, and set $H := \prod_{j=2}^s (1 - P_j) g$ (for $s \ge 2$), so $(1 - P_1) H = 0$, meaning $H(x, \cdot)$ is constant on every $K_1$-block $B_1$. Choose a block product $B = B_1 \times \dots \times B_s$ on which $g|_B \not\equiv 0$.
- *Case A (some index $j$ satisfies (ii), i.e., $(-B_j) \cap B_j = \emptyset$):* Then $B$ and $-B$ are disjoint, so oddness yields $|\mathrm{supp}(g)| \ge |\mathrm{supp}(g|_B)| + |\mathrm{supp}(g|_{-B})| = 2|\mathrm{supp}(g|_B)| \ge 2 \min_j b_j$. When $b_1 < b_j$ ($j \ge 2$) and $|\mathrm{supp}(g)| = 2 b_1$, we have $|\mathrm{supp}(g|_B)| = b_1 < \min_{j \ge 2} b_j$, so no $B_1$-slice of $g|_B$ can vanish (else the general bound gives $|\mathrm{supp}(g|_B)| \ge \min_{j \ge 2} b_j$), forcing every $B_1$-slice of $g|_B$ to have support size $1$. For any $x_0, x_1 \in B_1$, $H(x_0, \cdot) = H(x_1, \cdot)$ puts $g|_B(x_0, \cdot) - g|_B(x_1, \cdot)$ in $\ker \prod_{j=2}^s (1 - P_{B_j})$ with support size $\le 2 < \min_{j \ge 2} b_j$, forcing $g|_B(x_0, \cdot) \equiv g|_B(x_1, \cdot)$. Hence $g|_B$ is supported on a single fiber $B_1 \times \{y_0\}$ and $g$ is supported on $\pm y_0$.
- *Case B (every index satisfies (i), so $B = K_1 \times \dots \times K_s$):* For $s = 1$, $P_1 g = 0$ (oddness) forces $g = 0$. For $s \ge 2$, if some slice $g(x_0, \cdot) \equiv 0$, induction on $s - 1$ applies to either $P_1 g$ or a nonzero slice (both odd), giving $|\mathrm{supp}(g)| \ge 2 \min_{j \ge 2} b_j$; if every slice $g(x, \cdot)$ has support size $\ge 2$, then $|\mathrm{supp}(g)| \ge 2 b_1$; and no slice can have support size $1$, since $H(x_0, \cdot) = H(-x_0, \cdot) = -H(x_0, -\cdot)$ puts $g(x_0, \cdot) + g(x_0, -\cdot) \in \ker \prod_{j=2}^s (1 - P_j)$ with support size $2 < 3 \le \min_{j \ge 2} b_j$, forcing $g(x_0, \cdot) + g(x_0, -\cdot) \equiv 0$ (impossible for support size $1$). Finally, when $b_1 < b_j$ ($j \ge 2$), $\min_{j \ge 2} b_j \ge 5$, and $|\mathrm{supp}(g)| = 2 b_1$, every $K_1$-slice has support size exactly $2$. Then for every $x_0, x_1 \in K_1$, both $g(x_0, \cdot) + g(x_0, -\cdot)$ and $g(x_0, \cdot) - g(x_1, \cdot)$ lie in $\ker \prod_{j=2}^s (1 - P_j)$ with support size $\le 4 < \min_{j \ge 2} b_j$, hence both vanish identically: every slice is odd and identical, supported on a single pair $\{\pm y_0\}$. $\square$

*Proof of Theorem 1.1(1).* Set $g := 2\mu_c$. If $g \equiv 0$, Corollary 2.2 immediately implies $c$ is Hodge. Conversely, assume $c$ is Hodge and suppose for contradiction that $g \not\equiv 0$. Choose a divisor $M \mid q$ **maximal** with respect to divisibility such that the $M$-stratum $g_M(y) := g((q/M) y)$ on $(\mathbb{Z}/M\mathbb{Z})^\times$ is nonzero. Let $\chi$ be any primitive odd Dirichlet character of conductor $M$. For every other divisor $M' \mid q$ with $g_{M'} \not\equiv 0$, maximality gives $M \nmid M'$, so $\chi$ is nontrivial on $\ker((\mathbb{Z}/q\mathbb{Z})^\times \to (\mathbb{Z}/M'\mathbb{Z})^\times)$ and therefore $\sum_{v \in (\mathbb{Z}/q)^\times} \chi(v) f_q(v (q/M') y) = 0$. On the $M$-stratum itself, $\sum_{v \in (\mathbb{Z}/q)^\times} \chi(v) f_q(v (q/M) y) = \frac{\varphi(q)}{\varphi(M)} \frac{q}{M} \bar\chi(y) M B_{1, \bar\chi}$, and $B_{1, \bar\chi} \neq 0$ by Washington [7, Theorem 4.9]. Multiplying Corollary 2.2 by $\chi(v)$ and summing over $v \in (\mathbb{Z}/q\mathbb{Z})^\times$ therefore yields
$$
\sum_{y \in (\mathbb{Z}/M\mathbb{Z})^\times} g_M(y) \bar\chi(y) = 0 \qquad \text{for every primitive odd character } \chi \text{ of conductor } M.
$$
Write $M = \prod_{j=1}^s p_j^{e_j}$ and $(\mathbb{Z}/M\mathbb{Z})^\times \cong \prod_{j=1}^s K_j$ with $K_j = (\mathbb{Z}/p_j^{e_j}\mathbb{Z})^\times$. Let $P_j$ average over all of $K_j$ (block size $b_j = p_j - 1$) if $e_j = 1$, and over fibers of $(\mathbb{Z}/p_j^{e_j})^\times \to (\mathbb{Z}/p_j^{e_j - 1})^\times$ (block size $b_j = p_j$) if $e_j \ge 2$. Orthogonality to all primitive odd characters of conductor $M$ is equivalent to $\prod_{j=1}^s (1 - P_j) g_M = 0$.
- If $s = 1, e_1 = 1$ ($M = p$ prime): $P_1 g_M = 0$ since $g_M$ is odd, so $g_M = (1 - P_1) g_M = 0$, contradiction. (This already settles every prime $q \ge 3$.)
- If $s = 1, e_1 \ge 2$ ($M = p^e$): $g_M$ is constant on fibers of size $p$ (and $-1 \not\equiv 1 \pmod p$), so $|\mathrm{supp}(g_M)| \ge 2p$.
- If $s \ge 2$: by the product-set lower bound above, $|\mathrm{supp}(g_M)| \ge 2\min_j b_j \ge 2(p_{\min}(q) - 1)$.

On the other hand, each $i \in E(c)$ contributes at most $2$ points $\{\pm c_i\}$ to $\mathrm{supp}(g)$, and each $i \in O(c)$ contributes at most $4$ points $\{\pm c_i, \pm 2c_i\}$, giving $|\mathrm{supp}(g_M)| \le |\mathrm{supp}(g)| \le 2(|E| + 2|O|) \le 4(2h + 1) = 4n + 4$. Under $p_{\min}(q) \ge 2n + 3$, we have $2p \ge 4n + 6 > 4n + 4$ (eliminating $s = 1, e_1 \ge 2$) and $2(p_{\min}(q) - 1) \ge 4n + 4$. Equality $2(p_{\min}(q) - 1) = 4n + 4$ can hold only if $s \ge 2$, $p_1 = 2n + 3$ with $e_1 = 1$ (so $b_1 = 2n + 2 < b_j$ for all $j \ge 2$), $|O| = 2h + 1$, $|E| = 0$, and $g_M$ is supported on a single pair of $K_1$-fibers $\pm y_0 \in \prod_{j \ge 2} K_j$. In particular, for any $i \in O(c)$, both $c_i$ and $2c_i$ lie in $\pm y_0$, forcing $2c_i \equiv \pm c_i \pmod{p_2}$, impossible since $p_2 \ge 2n + 5 > 3$ and $p_2 \nmid c_i$. Thus $g \equiv 0$. $\square$

*Proof of Theorem 1.1(2).* View $(\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}$ modulo $\{\pm 1\}$ as the vertex set of the doubling graph $G_q$ with directed edges $x \to 2x$ (a bijection, hence a disjoint union of directed cycles). Each $i \in O(c)$ is a directed edge $[c_i] \to [2c_i]$ with boundary $\partial(i) = [2c_i] - [c_i]$, and each $i \in E(c)$ is a signed vertex $+[c_i]$, so $2\mu_c = 0$ reads $\partial(O(c)) = -\sum_{i \in E(c)} [c_i]$. Every minimal nonzero connected solution $(E', O')$ is one of:
1. a *pair* $P$ of size $2$: two cancelling even coordinates ($c_1 + c_2 = 2q$) or two cancelling odd coordinates ($c_1 + c_2 = 2q$);
2. a *directed path* $\mathrm{Path}_L(a)$ of $L \ge 1$ odd edges $-a \to -2a \to \dots \to -2^L a$ capped by two even coordinates $+2^L a$ and $-a$ (total size $L + 2$, coordinates $\{2^L a, q - 2^{L-1}a, \dots, q - 2a, q - a, -a\}$ up to choosing the even/odd residue of $-a$ and $q-a$);
3. a *pure directed cycle* $\mathrm{Cycle}_k$ of $k \ge 2$ odd edges ($|E'| = 0$), which forces $2^k a \equiv +a \pmod q$, hence $M \mid (2^k - 1)$ for $M = q / \gcd(q, a) \ge p_{\min}(q)$. (Note that $2^k a \equiv -a \pmod q$ gives boundary $-2[a] \neq 0$, which must be capped by two even copies of $+[a]$, i.e., a path $\mathrm{Path}_k$ of size $k + 2$.)

For $n = 4$ ($|E| + |O| + |Q| = 5$, with $|O| + |Q|$ odd because $\sum c_i \equiv q \pmod 2$), the hypothesis $\gcd(q, 210) = 1$ ($p_{\min}(q) \ge 11$) excludes all divisors of $2^2 - 1 = 3$, $2^3 - 1 = 7$, and $2^4 - 1 = 15$, so no pure cycle of length $2, 3, 4$ exists. For $k = 5$, since $2^5 - 1 = 31$ is prime (in particular $31^2 \nmid (2^5 - 1)$), a pure $5$-cycle exists if and only if $31 \mid q$ and $\gcd(q, c_i) = d := q/31$ for all $i = 0, \dots, 4$, yielding precisely the `Cycle5` family $d \cdot u(1, 33, 35, 39, 47) \pmod{2q}$ ($u \in (\mathbb{Z}/62\mathbb{Z})^\times$, up to $S_5$). The remaining partitions of $5$ into $Q$ (size $1$), $P$ (size $2$), and $\mathrm{Path}_L$ (size $L + 2$, $L \in \{1, 2, 3\}$) with $|O| + |Q|$ odd are $Q + P + P$ (`PP`, including $Q^3 + P$ and $Q^5$), $\mathrm{Path}_1 + P$ (`DP`, including $\mathrm{Path}_1 + Q^2$), $\mathrm{Path}_2 + Q$ (`Q4`), and $\mathrm{Path}_3$ (`C5`). $\square$

---

## 3. Even-Shift Polynomial Rigidity and Classification of Surviving Monomials

### 3.1. Divisor-stratum polynomial identity in $\mathbb{F}_r[X, T]$

Fix $n = 4$ and an integer $q$ with $\gcd(q, 210) = 1$ ($p_{\min}(q) \ge 11$). Let $c \in A_{2q, \mathrm{dbl}}^4$ be forced by a support $S$, and let $m = (m_0, \dots, m_4) \in L_0(S)$ be any element of the generated subgroup modulo $2q$ (in particular any $m \in \mathrm{sat}(S)$).

For every $t \in \mathbb{Z}/q\mathbb{Z}$, consider the **even shift** $c(2t) := c + 2t m \pmod{2q}$. Because $2t m_i$ is always even, the parity partition $(E(c), O(c) \cup Q(c))$ is **constant** in $t$, and no coordinate $i \in O(c) \cup Q(c)$ can ever vanish modulo $2q$. A coordinate $i \in E(c)$ vanishes modulo $2q$ if and only if $L_i(t) := c_i + 2 m_i t \equiv 0 \pmod q$. Whenever $L_i(t) \not\equiv 0 \pmod q$ for all $i \in E(c)$, the forcing condition and Theorem 1.1(1) yield
$$
\sum_{i \in E(c)} [L_i(t)] + \sum_{i \in O(c) \cup Q(c)} \bigl([2 L_i(t)] - [L_i(t)]\bigr) = 0 \qquad \text{in } \mathbb{Z}\bigl[(\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}\bigr]^-
\tag{3.1}
$$
(where coordinates $i \in O(c) \cup Q(c)$ with $L_i(t) \equiv 0 \pmod q$ contribute $[0] = 0$ automatically).

Define the *generic divisor* of each coordinate $i \in \{0, \dots, 4\}$ by $g_i := \gcd(q, c_i, m_i) \mid q$, and for each divisor $g \mid q$ set $I_g := \{i \in \{0, \dots, 4\} : g_i = g\}$.

**Proposition 3.1 (Even-shift polynomial rigidity modulo $q$).**
*Assume $\gcd(q, 210) = 1$ ($p_{\min}(q) \ge 11$), let $c \in A_{2q, \mathrm{dbl}}^4(S)$, and let $m \in L_0(S)$. For every divisor $g \mid q$ with $I_g \neq \emptyset$ and $g < q$, the linear polynomials $L_i(T) := c_i + 2 m_i T \in (\mathbb{Z}/q\mathbb{Z})[T]$ ($i \in I_g$) satisfy*
$$
\sum_{i \in E(c) \cap I_g} [L_i(T)] + \sum_{i \in (O(c) \cup Q(c)) \cap I_g} \bigl([2 L_i(T)] - [L_i(T)]\bigr) = 0 \qquad \text{in } \mathbb{Z}\bigl[((\mathbb{Z}/q\mathbb{Z})[T]) \setminus \{0\}\bigr]^-,
$$
*where the cancellation decomposes $I_g$ identically in $(\mathbb{Z}/q\mathbb{Z})[T]$ into pairs $L_i(T) + L_j(T) \equiv 0 \pmod q$ and duplication paths $\mathrm{Path}_L(A(T)) \pmod q$ ($L \in \{1, 2, 3\}$)—or, when and only when $31 \mid q$, $g = q/31$, $|I_g| = 5$, and $E(c) = \emptyset$, the Mersenne $5$-cycle $(A(T), 2A(T), 4A(T), 8A(T), 16A(T)) \pmod q$.*

*Proof.* Fix $g \mid q$ with $I_g \neq \emptyset$ and $g < q$. Because multiplication by $2$ preserves $\gcd(x, q)$, equation (3.1) splits as a direct sum over divisor strata $\gcd(x, q) = d$ for each $d \mid q$. Fix any prime $r \mid (q / g)$ and write $q = r^e q'$ with $r \nmid q'$, and $g = r^a g'$ with $a < e$ and $g' \mid q'$.

First, for every prime $r' \mid q'$, each coordinate $i \in \{0, \dots, 4\}$ with $r' \mid (q / g_i)$ satisfies $v_{r'}(L_i(t)) > v_{r'}(g_i)$ for at most one residue $t \pmod{r'}$. Since $r' \ge 11 > 5$, by the Chinese Remainder Theorem we may fix a residue $t' \pmod{q'}$ such that $v_{r'}(L_i(t')) = v_{r'}(g_i)$ for every $i \in \{0, \dots, 4\}$ and every $r' \mid q'$. In particular, for any $t \in \mathbb{Z}/q\mathbb{Z}$ with $t \equiv t' \pmod{q'}$:
- no coordinate $i \in E(c)$ with $q' \nmid g_i$ can vanish mod $q$;
- no coordinate $i \notin I_g$ with $g' \neq \gcd(q', g_i)$ can have $\gcd(q, L_i(t)) = g$.

Now let $t \equiv t' \pmod{q'}$ vary freely modulo $r^e$. A coordinate $i \notin I_g$ can jump into the stratum $\{v_r(x) \ge a,\; \gcd(q', x) = g'\}$ only if $v_r(g_i) < a$, which restricts $t \pmod r$ to at most one residue (if $v_r(m_i) = v_r(g_i)$) or never occurs (if $v_r(m_i) > v_r(g_i)$). Similarly, a coordinate $i \in E(c) \cap I_g$ vanishes mod $q$ for at most one residue $t \pmod r$ (since $L_i(T)/g \not\equiv 0 \pmod r$ when $r \nmid (m_i/g)$, or never when $r \mid (m_i/g)$ and $r \nmid (c_i/g)$). Let $\widetilde{L}_i(T) := (c_i + 2 m_i T)/g \pmod r \in \mathbb{F}_r[T]$ for $i \in I_g$. At every residue $t_0 \in \mathbb{F}_r$ avoiding these at most $|E(c) \cap I_g| + (5 - |I_g|)$ forbidden values, there exists a lift $t \equiv t_0 \pmod r$ ($t \equiv t' \pmod{q'}$) where (3.1) restricted to the stratum $\{v_r(x) \ge a,\; \gcd(q', x) = g'\}$ vanishes, which in the UFD $\mathbb{F}_r[X]$ is equivalent to the polynomial identity $F_+^{(g)}(X, t_0) = F_-^{(g)}(X, t_0)$ for
$$
F_\pm^{(g)}(X, T) := \prod_{i \in E \cap I_g} \bigl(X \mp \widetilde{L}_i(T)\bigr) \cdot \prod_{i \in (O \cup Q) \cap I_g} \bigl(X \mp 2\widetilde{L}_i(T)\bigr)\bigl(X \pm \widetilde{L}_i(T)\bigr) \;\in\; \mathbb{F}_r[X, T].
$$
Observe that $\deg_T F_\pm^{(g)} \le |E \cap I_g| + 2|(O \cup Q) \cap I_g| = 2|I_g| - |E \cap I_g|$, whereas the number of valid evaluations $t_0 \in \mathbb{F}_r$ is at least $r - |E \cap I_g| - (5 - |I_g|)$. Comparing the two, the $|E \cap I_g|$ terms cancel identically:
$$
r - |E \cap I_g| - (5 - |I_g|) > 2|I_g| - |E \cap I_g| \iff r > 5 + |I_g|.
$$
Since $|I_g| \le 5$ and $r \ge 11 > 10 \ge 5 + |I_g|$, we conclude that $F_+^{(g)}(X, T) \equiv F_-^{(g)}(X, T)$ identically in the UFD $\mathbb{F}_r[X, T]$. Because each factor $X \pm \widetilde{L}_i(T)$ and $X \pm 2\widetilde{L}_i(T)$ is linear and monic in $X$, unique factorization decomposes $\{\widetilde{L}_i(T) : i \in I_g\}$ into pairs, duplication paths, or (only when $r = 31$, $|I_g| = 5$, and $E(c) = \emptyset$) a $5$-cycle $(A(T), 2A(T), 4A(T), 8A(T), 16A(T))$ in $\mathbb{F}_{31}[T]$. Note that when $31^2 \mid (q/g)$, $2^5 \equiv 32 \not\equiv 1 \pmod{31^2}$ rules out any $5$-cycle modulo $31^2$, so the $5$-cycle can lift modulo $q/g$ only when $q/g = 31$ (i.e., $g = q/31$).

*Step 2 (Simultaneous multiset-pigeonhole lifting from $\bmod\, r$ to $\bmod\, r^{e - a}$).*
Write $\widehat{L}_i(T) := (c_i + 2 m_i T)/g \in (\mathbb{Z}/r^{e-a}\mathbb{Z})[T]$ ($i \in I_g$, where $g = r^a g'$ and dividing by $g'$ is invertible modulo $r^{e-a}$). From Step 1, the mod-$r$ reductions $\widetilde{L}_i(T) = \widehat{L}_i(T) \bmod r \in \mathbb{F}_r[T]$ partition $I_g$ into $m \in \{1, 2\}$ maximal proportionality components $I_g = C_1 \sqcup \dots \sqcup C_m$ under the equivalence relation $\widetilde{L}_i(T) / \widetilde{L}_j(T) \in \{\pm 2^k : k \in \mathbb{Z}\}$ in $\mathbb{F}_r(T)$ (since every flow component has size $\ge 2$ and $|I_g| \le 5$).

We first isolate a large set of *good* residue classes $t_0 \in \mathbb{F}_r$ such that for every lift $t \equiv t_0 \pmod r$ ($t \equiv t' \pmod{q'}$), equation (3.1) restricted to the stratum $\{v_r(x) = a,\; \gcd(q', x) = g'\}$ holds as an exact signed multiset equality in $(\mathbb{Z}/r^{e-a}\mathbb{Z})^\times$ **separately on each component $C_k$**. A residue $t_0 \in \mathbb{F}_r$ is excluded only if:
- (a) some $i \notin I_g$ jumps into stratum $v_r(L_i(t_0)) \ge a$ or (if $i \in E \setminus I_g$) vanishes mod $r^e$: at most $5 - |I_g|$ residues;
- (b) some $i \in I_g$ satisfies $\widetilde{L}_i(t_0) = 0$ in $\mathbb{F}_r$: at most $m$ residues (since all $\widetilde{L}_i$ in a single proportionality component $C_k$ share the same unique zero in $\mathbb{F}_r$, or have none if constant!);
- (c) when $m = 2$ (components $C_1, C_2$ proportional to non-proportional lines $A(T), B(T) \in \mathbb{F}_r[T]$), some value in the signed multiset of $C_1$ collides modulo $r$ with $\pm$ a value in the signed multiset of $C_2$.

We count the total excluded mod-$r$ residues explicitly in every case:
- When $m = 2$, the only partitions of $|I_g| \le 5$ into two components of size $\ge 2$ are $2 + 2$ ($|I_g| = 4$, $5 - |I_g| = 1$) and $2 + 3$ (`DP` + pair, $|I_g| = 5$, $5 - |I_g| = 0$):
  - `2 + 2`, both even pairs ($C_1$ values $\{\pm A\}$, $C_2$ values $\{\pm B\}$): $2$ cross-collisions ($B = \pm A$) $+ 2$ zeros $+ 1$ outside $= 5 \le 8$;
  - `2 + 2`, one even pair + one odd pair ($C_1$ values $\{\pm A, \pm 2A\}$, $C_2$ values $\{\pm B\}$): $4$ cross-collisions ($B = \pm A, \pm 2A$) $+ 2$ zeros $+ 1$ outside $= 7 \le 8$;
  - `2 + 2`, two odd pairs ($C_1$ values $\{\pm A, \pm 2A\}$, $C_2$ values $\{\pm B, \pm 2B\}$): $6$ cross-collisions ($B = \pm A, \pm 2A, \pm 2^{-1}A$) $+ 2$ zeros ($A(t_0) = 0$ or $B(t_0) = 0$, ensuring $\widehat{L}_i(t) \in (\mathbb{Z}/r^{e-a}\mathbb{Z})^\times$) $+ 1$ outside $= \mathbf{9 < 11 \le r}$ (leaving at least $r - 9 \ge 2$ good mod-$r$ cosets);
  - `2 + 3` (`DP` has values $\{\pm A, \pm 2A\}$, $5 - |I_g| = 0$): if the pair is even ($B = \pm A, \pm 2A$), $4 + 2 + 0 = 6 < 11$; if the pair is odd ($B = \pm A, \pm 2A, \pm 2^{-1}A$), $6 + 2 + 0 = \mathbf{8 < 11}$ (leaving at least $r - 8 \ge 3$ good mod-$r$ cosets!).
- When $m = 1$ (zero cross-collisions, at most $1$ zero $A(t_0) = 0$): at most $(5 - |I_g|) + 1$ excluded mod-$r$ residues—namely at most $4$ when $|I_g| = 2$, $3$ when $|I_g| = 3$, $2$ when $|I_g| = 4$ (leaving $\ge r - 2 \ge 9$ good cosets!), and $1$ when $|I_g| = 5$ (leaving $\ge r - 1 \ge 10$ good cosets!).

In every case, at every lift $t \equiv t_0 \pmod r$ ($t_0$ good, $t \equiv t' \pmod{q'}$), the exact signed multiset equality in $(\mathbb{Z}/r^{e-a}\mathbb{Z})^\times$ splits into independent multiset equalities on each component $C_k$. Let $\mathcal{C}(C_k)$ denote the finite list of complete multiset cancellation patterns on $C_k$ (partitions of $C_k$ into cancelling pairs $L_i + L_j \equiv 0$, duplication paths $\mathrm{Path}_L$, or `Cycle5` preserving all multiplicities and signs!) that agree with the mod-$r$ structure of $C_k$:
1. **`|C_k| = 2` (pair), `|C_k| = 3` (`DP`), `|C_k| = 4` (`Q4`), `|C_k| = 5` (`C5` or `Cycle5`):** Because the mod-$r$ ratios $\pm 1, \pm 2, \pm 4, \pm 8, \pm 16$ are pairwise distinct in $\mathbb{F}_r^\times$ (for $r \ge 11$), every matching between $+$ and $-$ multiset entries is **uniquely forced** ($|\mathcal{C}(C_k)| = 1$). Evaluating that unique pattern at lifts $t_1, t_2$ from two distinct good mod-$r$ cosets (which exist since $r - 9 \ge 2$, and satisfy $t_2 - t_1 \in (\mathbb{Z}/r^{e-a}\mathbb{Z})^\times$!) and subtracting forces every linear congruence of the pattern to hold **identically** in $(\mathbb{Z}/r^{e-a}\mathbb{Z})[T]$. (For `Cycle5` at $r = 31$, $2^5 = 32 \not\equiv 1 \pmod{31^2}$ rules out any lift for $e - a \ge 2$, forcing $e - a = 1$.)
2. **`|C_k| = 4` with repeated mod-$r$ values:** Either all four entries satisfy $L_0 \equiv L_2 \equiv -L_1 \equiv -L_3 \pmod r$, or they form two pairs $(\pm A)$ and $(\pm 2A)$ colliding on $\pm 2A$. In the $(\pm A), (\pm 2A)$ case (whether the $(\pm 2A)$ pair is odd, so $\pm 4A$ forces $L_2 + L_3 \equiv 0$, or even, so $\pm A$ forces $L_0 + L_1 \equiv 0$ and then $L_2 + L_3 \equiv 0$), and in the $(\pm A), (\pm A)$ mixed-parity case (where $\pm 2A$ forces the odd pair to cancel), the multiset pairing is unique ($|\mathcal{C}(C_k)| = 1$). When all four share the same parity and $L_0 \equiv L_2 \equiv -L_1 \equiv -L_3 \pmod r$, there are precisely $|\mathcal{C}(C_k)| = 2$ complete multiset pairings: $\{(0,1),(2,3)\}$ and $\{(0,3),(1,2)\}$. Here $m = 1$, so there are at least $r - 2 \ge 9$ distinct good mod-$r$ cosets. By the pigeonhole principle, one pattern $\mathcal{P} \in \mathcal{C}(C_k)$ holds at lifts $t_1, t_2$ from at least $\lceil 9/2 \rceil = 5 \ge 2$ distinct good mod-$r$ cosets ($r \nmid (t_2 - t_1)$), forcing $\mathcal{P}$ to hold **identically** modulo $r^{e-a}$.
3. **`|C_k| = 5` with repeated mod-$r$ values (collapsed `DP + P` on a single mod-$r$ line $A(T)$):** Write the `DP` triple as $(L_0, L_1, L_2) \equiv (-2A, A, A)$ ($0, 2 \in E$, $1 \in O$, giving signed multiset $+[2L_1] - [L_1] + [L_2] + [L_0]$) and the pair as $(L_3, L_4) \equiv (\alpha A, -\alpha A)$ ($\alpha \in \{2^{-1}, 1, 2\}$):
   - $\alpha = 2^{-1}$ (or any ratio outside $\{1, 2\}$): $\pm 2^{-1}A$ appears only on $L_3, L_4$, forcing $L_3 + L_4 \equiv 0$ uniquely and leaving the unique `DP` pattern ($|\mathcal{C}| = 1$).
   - $\alpha = 1$, pair even ($+[L_3] + [L_4]$): $-[L_1]$ cancels either $+[L_2]$ or $+[L_3]$ ($2$ choices), the remaining one cancels $+[L_4]$, and $+[2L_1]$ cancels $+[L_0]$ ($|\mathcal{C}| = 2$).
   - $\alpha = 1$, pair odd ($+[2L_3] - [L_3] + [2L_4] - [L_4]$): $\{+[2L_1], +[2L_3]\}$ matches $\{-[L_0], -[2L_4]\}$ ($2$ choices), and the odd index paired with $L_0$ has its negative entry cancelled by $+[L_2]$ ($|\mathcal{C}| = 2$).
   - $\alpha = 2$, pair even ($+[L_3] + [L_4]$): $-[L_1]$ cancels $+[L_2]$ uniquely, and $\{+[2L_1], +[L_3]\}$ matches $\{-[L_0], -[L_4]\}$ ($|\mathcal{C}| = 2$).
   - $\alpha = 2$, pair odd ($+[2L_3] - [L_3] + [2L_4] - [L_4]$): $\pm 4A$ appears only on $L_3, L_4$, forcing $L_3 + L_4 \equiv 0$ uniquely and leaving the unique `DP` pattern ($|\mathcal{C}| = 1$).
   In every subcase $|\mathcal{C}(C_k)| \le 2$ and $m = 1$, so there are at least $r - 1 \ge 10$ good mod-$r$ cosets; by pigeonhole ($\lceil 10/2 \rceil = 5 \ge 2$), at least one complete pattern $\mathcal{P} \in \mathcal{C}(C_k)$ holds at two lifts $t_1, t_2$ with $r \nmid (t_2 - t_1)$, hence holds **identically** in $(\mathbb{Z}/r^{e-a}\mathbb{Z})[T]$.

Let $\mathcal{S}(M)$ denote the set of complete flow-decomposition patterns $\mathcal{P}$ on $I_g$ holding identically modulo $M$ (on $\widehat{L}_i(T) \bmod M$). We have just proved that for every prime power $r^e \parallel q$ ($e > a$), $\mathcal{S}(r^{e-a})$ is **nonempty** and satisfies $|\mathcal{S}(r^{e-a})| \le 2$ (and in fact $|\mathcal{C}(I_g)| \le 2$ whenever $m = 1$, and $|\mathcal{C}(I_g)| = 1$ whenever $m = 2$).

*Step 3 (CRT induction across distinct prime powers $r_1^{e_1 - a_1}, \dots, r_s^{e_s - a_s} \parallel (q/g)$).*
For each prime power $r_j^{e_j} \parallel q$ ($e_j > a_j$), we first show there exists a lift $t_j \in \mathbb{Z}/r_j^{e_j}\mathbb{Z}$ at which **only** patterns in $\mathcal{S}(r_j^{e_j - a_j})$ can hold:
- If $m = 2$, then $|\mathcal{C}(I_g)| = 1$, so **every** lift $t_j$ in any of the $\ge r_j - 9 \ge 2$ good mod-$r_j$ cosets allows only the unique pattern in $\mathcal{S}(r_j^{e_j - a_j})$ (excluded fraction $\le 9/r_j \le 9/11 < 1$).
- If $m = 1$, then $|\mathcal{C}(I_g)| \le 2$ and $\mathcal{S}(r_j^{e_j - a_j}) \neq \emptyset$, so at most **one** candidate pattern $\mathcal{P}' \in \mathcal{C}(I_g) \setminus \mathcal{S}(r_j^{e_j - a_j})$ fails identically modulo $r_j^{e_j - a_j}$. Any linear relation failing identically modulo $r_j^{e_j - a_j}$ holds on at most a fraction $1/r_j$ of all $t \in \mathbb{Z}/r_j^{e_j}\mathbb{Z}$; together with the at most $(5 - |I_g|) + 1 \le 4$ bad mod-$r_j$ cosets (and only $1/31$ for `Cycle5` at $r_j = 31$), the excluded fraction is at most $(4 + 1)/r_j = 5/r_j \le 5/11 < 1$. Thus a valid lift $t_j \in \mathbb{Z}/r_j^{e_j}\mathbb{Z}$ always exists.

Now induct over $k = 1, \dots, s$ with $M_k := \prod_{j=1}^k r_j^{e_j - a_j}$. For $k = 1$, $\mathcal{S}(M_1) \neq \emptyset$ and $|\mathcal{S}(M_1)| \le 2$. Assuming $\mathcal{S}(M_k) \neq \emptyset$ (so $1 \le |\mathcal{S}(M_k)| \le 2$), fix $t \equiv t_j \pmod{r_j^{e_j}}$ for $j \le k$ and fix $t$ modulo all remaining primes $r' \nmid (q/g)$ (and $r_j$ for $j > k + 1$) to avoid the $\le 5$ stratum-jump/zero residues at each such prime, and let $t$ vary uniformly over $\mathbb{Z}/r_{k+1}^{e_{k+1}}\mathbb{Z}$. For any $t$ avoiding the at most $5/r_{k+1}$ fraction of stratum-jump and zero residues at $r_{k+1}$, equation (3.1) produces a global pattern $\mathcal{P}$ on $I_g$ holding simultaneously modulo $M_k$ (hence $\mathcal{P} \in \mathcal{S}(M_k)$, since $t \equiv t_j$ for $j \le k$) and modulo $r_{k+1}^{e_{k+1} - a_{k+1}}$. Each $\mathcal{P} \in \mathcal{S}(M_k) \setminus \mathcal{S}(r_{k+1}^{e_{k+1} - a_{k+1}})$ fails identically modulo $r_{k+1}^{e_{k+1} - a_{k+1}}$, hence holds for at most a fraction $1/r_{k+1}$ of $t \in \mathbb{Z}/r_{k+1}^{e_{k+1}}\mathbb{Z}$. Because $(|\mathcal{S}(M_k)| + 5)/r_{k+1} \le 7/r_{k+1} \le 7/11 < 1$, there exists a valid $t$ avoiding every $\mathcal{P} \notin \mathcal{S}(r_{k+1}^{e_{k+1} - a_{k+1}})$, proving $\mathcal{S}(M_{k+1}) = \mathcal{S}(M_k) \cap \mathcal{S}(r_{k+1}^{e_{k+1} - a_{k+1}}) \neq \emptyset$. By induction, $\mathcal{S}(q/g) \neq \emptyset$, establishing the simultaneous polynomial decomposition identically modulo $q$. $\square$

### 3.2. Proof of Theorem 1.2 (Exact F1–F8 classification)

*Proof of Theorem 1.2.* First, direct substitution verifies that every monomial $m$ in F1–F8 forces the stated family of characters (each family preserves both the mod-$q$ linear relations and parity on all shifts $c + k m$, yielding the exact prime-$q$ dimensions listed in Theorem 1.2; for composite $q$, the same character families remain forced, so $V_Y(\mathrm{sat}\{m\}) \neq 0$).

Conversely, let $m = (m_0, \dots, m_4)$ be a degree-$2q$ monomial with $r = |\mathrm{supp}(m)| \in \{3, 4, 5\}$ forcing a character $c \in A_{2q, \mathrm{dbl}}^4$. By Proposition 3.1 (together with $I_q$, on which $L_i(T) \equiv 0 \pmod q$ identically), the linear polynomials $L_i(T) = c_i + 2 m_i T \pmod q$ decompose across the strata $I_g$ into one of the five global types `PP`, `DP`, `Q4`, `C5`, or (when $31 \mid q$, $g = q/31$) `Cycle5` identically modulo $q$. Notice that every coordinate $i \in I_q$ satisfies $c_i = q$ and $m_i \in \{0, q\}$. We analyze the five types in turn:

1. **Type `PP`: $L_0 + L_1 \equiv 0$, $L_2 + L_3 \equiv 0$, $L_4 \equiv 0 \pmod q$.**
   Then $m_0 + m_1 \equiv 0$, $m_2 + m_3 \equiv 0$, and $m_4 \equiv 0 \pmod q$, with $(m_0 + m_1) + (m_2 + m_3) + m_4 = 2q$ and $m_4 \in \{0, q\}$. Since $r \ge 3$, only two partitions of $2q$ occur (up to swapping pairs):
   - $(m_0 + m_1, m_2 + m_3, m_4) = (q, 0, q)$: $m_2 = m_3 = 0$, $m_4 = q$, $m_0 + m_1 = q$ ($m_0, m_1 \ge 1$), giving **F1**.
   - $(m_0 + m_1, m_2 + m_3, m_4) = (q, q, 0)$: $m_4 = 0$, $m_0 + m_1 = q$, $m_2 + m_3 = q$ ($r = 4$). Since $q$ is odd, in each pair one exponent is odd and one is even. On every odd shift $c + (2t + 1)m$, both $\{c_0 + (2t+1)m_0, c_1 + (2t+1)m_1\}$ and $\{c_2 + (2t+1)m_2, c_3 + (2t+1)m_3\}$ acquire opposite parities while still summing to $0 \pmod q$. Letting $u(t) := \pm(c_0 + (2t+1)m_0)$ and $v(t) := \pm(c_2 + (2t+1)m_2)$ (with signs matching the even coordinate in each pair), their signed flows in $\mathbb{Z}[(\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}]^-$ are $2[u(t)] - [2u(t)]$ and $2[v(t)] - [2v(t)]$, respectively, while $c_4 = q$ contributes $0$. At least $(1 - 4/11)q = \frac{7}{11}q$ values of $t \in \mathbb{Z}/q\mathbb{Z}$ have no zero coordinate mod $2q$, and for each such $t$ Theorem 1.1(1) forces $(2[u(t)] - [2u(t)]) + (2[v(t)] - [2v(t)]) = 0$. Since $2u \not\equiv \pm u \pmod q$ ($p_{\min}(q) \ge 11$), matching the coefficient $+2$ at $[u(t)]$ forces $v(t) \equiv -u(t) \pmod q$ for $\ge \frac{7}{11}q$ values of $t$, hence identically in $t$ (in particular forcing both pairs into the same divisor stratum and giving $m_0 \equiv \pm m_2 \pmod q$). As $m_0 + m_1 = m_2 + m_3 = q$, this forces $\{m_0, m_1\} = \{m_2, m_3\}$, giving **F3**.

2. **Type `DP`: $(L_0, L_1, L_2) \equiv (-2A, A, A)$ ($1 \in E, 2 \in O$) and $L_3 + L_4 \equiv 0 \pmod q$.**
   Then $m_0 + m_1 + m_2 \equiv 0$ and $m_3 + m_4 \equiv 0 \pmod q$, with $(m_0 + m_1 + m_2) + (m_3 + m_4) = 2q$ and $r \ge 3$:
   - $(m_0 + m_1 + m_2, m_3 + m_4) = (2q, 0)$: $m_3 = m_4 = 0$, $m_1 \equiv m_2 \pmod q$, $m_0 \equiv -2m_1 \pmod q$. If $m_1 \neq m_2$ (i.e., $m_1 - m_2 = \pm q$), then at every odd shift $c + (2t+1)m$, the coordinates $c_1 + (2t+1)m_1$ and $c_2 + (2t+1)m_2$ become equal modulo $2q$ (same parity), producing an uncancellable coefficient $\pm 2$ at $[A(t)]$ on $\{0,1,2\}$ (with no zero coordinate on $\{3,4\}$ since $m_3 = m_4 = 0$, and at most $3/11$ of $t$'s hitting zero on $\{0,1,2\}$). Hence $m_1 = m_2 =: a \in \{1, \dots, q-1\}$ and $m_0 = 2q - 2a$, giving **F2**.
   - $(m_0 + m_1 + m_2, m_3 + m_4) = (q, q)$: if $m_1 = m_2 = 0$ then $m_0 = q$, giving F1; otherwise $m_1 = m_2 =: a \in \{1, \dots, (q-1)/2\}$ and $m_0 = q - 2a$ (odd). If one of $m_3, m_4$ is $0$ and the other is $q$, we obtain **F4**. If both $m_3, m_4 \ge 1$ ($r = 5$), then on odd shifts $c + (2t+1)m$, $\{1, 2\}$ remains opposite-parity with combined flow $+[2u(t)]$ ($u(t) = c_1 + (2t+1)a$), while $c_0 + (2t+1)m_0$ flips from even to odd with residue $-2u(t) \pmod q$ and flow $+[2u(t)] - [4u(t)]$; together $\{0, 1, 2\}$ has flow $2[2u(t)] - [4u(t)]$. Cancelling against $\{3, 4\}$'s flow $2[v(t)] - [2v(t)]$ on the $\ge \frac{6}{11}q$ valid $t$'s forces $v(t) \equiv -2u(t) \pmod q$ identically, hence $m_3 \equiv \pm 2a \pmod q$, so $\{m_3, m_4\} = \{2a, q - 2a\}$, giving **F6**.

3. **Type `Q4`: $(L_0, L_1, L_2, L_3, L_4) \equiv (-4A, 2A, A, A, 0) \pmod q$.**
   Here $m_4 \in \{0, q\}$ and $(m_0, m_1, m_2, m_3) \equiv (-4a, 2a, a, a) \pmod q$ ($q \nmid a$, else $r = 2$).
   - If $m_4 = 0$ ($\sum_{i=0}^3 m_i = 2q$): $c_4 + (2t+1)m_4 = q$ never vanishes, so at least $\frac{7}{11}q$ odd shifts have no zero coordinate. Preserving $2\mu = 0$ on odd shifts forces $m_2 = m_3 =: a$ (same parity, keeping the leaf pair opposite parity) and $m_0, m_1$ both even (keeping $c_0$ even and $c_1$ odd; otherwise $[2u]$ receives an uncancellable coefficient $2$). Since $2a$ is even and $2a - q$ is odd, we must have $m_1 = 2a$; then $m_1 + m_2 + m_3 = 4a < 2q$ forces $1 \le a \le (q-1)/2$ and $m_0 = 2q - 4a$, giving **F5**.
   - If $m_4 = q$ ($\sum_{i=0}^3 m_i = q$): positivity and $m_2 \equiv m_3 \pmod q$ immediately force $m_2 = m_3 =: a < q/2$, hence $m_1 = 2a < q$, and $m_0 = q - 4a \ge 1$ forces $1 \le a \le \lfloor(q-1)/4\rfloor$, giving **F7**.

4. **Type `C5`: $(L_0, L_1, L_2, L_3, L_4) \equiv (-8A, 4A, 2A, A, A) \pmod q$.**
   Since $Q(c) = \emptyset$, at least $\frac{6}{11}q$ odd shifts have no zero coordinate. Preserving $2\mu = 0$ on odd shifts forces $m_3 = m_4 =: a$ and $m_0, m_1, m_2$ all even. Then $m_2 = 2a$ uniquely (even in $\{2, \dots, 2q-2\}$), and since $4a$ is even while $4a - q$ is odd, $m_1 = 4a$ uniquely; hence $m_1 + m_2 + m_3 + m_4 = 8a < 2q$ forces $1 \le a \le \lfloor(q-1)/4\rfloor$ and $m_0 = 2q - 8a$, giving **F8**.

5. **Type `Cycle5` (occurring only when $31 \mid q$, $g = d := q/31$): $(L_0, L_1, L_2, L_3, L_4) \equiv (A, 2A, 4A, 8A, 16A) \pmod q$.**
   Then $d \mid m_i$ for all $i$; write $m = d \cdot \tilde m$ with $\sum \tilde m_i = 62$ and $\tilde m \equiv b(1, 2, 4, 8, 16) \pmod{31}$. Because all five coordinates of $c$ are odd ($E(c) = \emptyset$), odd shifts preserve the $5$-cycle only if every $\tilde m_i$ is even (otherwise flipping the parity of any subset of coordinates introduces even terms incompatible with $5$-cycle conservation; note $(31, 31, 0, 0, 0)$ turns two odd coordinates even and fails immediately). Write $\tilde m_i = 2 a_i$ with $a_i \in \{0, \dots, 30\}$, $\sum_{i=0}^4 a_i = 31$, and $a_i = \langle 2^i a \rangle_{31}$ for $a \in \{1, \dots, 30\}$. Writing $a$ in $5$-bit binary ($a = \sum_{j=0}^4 b_j 2^j$, $b_j \in \{0, 1\}$), multiplication by $2 \pmod{31}$ acts as a cyclic bit shift, so every bit visits all five positions $\{1, 2, 4, 8, 16\}$ once:
   $$
   \sum_{i=0}^{4} \langle 2^i a \rangle_{31} = (1 + 2 + 4 + 8 + 16)\sum_{j=0}^{4} b_j = 31 \cdot \mathrm{popcount}(a).
   $$
   Thus $\sum a_i = 31 \iff \mathrm{popcount}(a) = 1 \iff a \in \{1, 2, 4, 8, 16\}$, yielding precisely the five cyclic shifts of **M5**: $d \cdot (2, 4, 8, 16, 32)$. $\square$

---

## 4. Universal Conic Bundles and Settlement of All Supports

### 4.1. Two universal conic-bundle criteria

Let $Y_t = X_t / \mu_q$ ($q \ge 3$ odd), $S$ any set of non-Fermat degree-$2q$ monomials, and $c \in A_{2q, \mathrm{dbl}}^4(S)$ any forced Hodge character. Let $\widetilde{G}_c := \{g \in (\mu_{2q})^6 / \Delta(\mu_{2q}) : g^{(m, 0)} = 1\;\forall m \in S,\; g^{(c, q)} = 1\}$. Notice $\mu_q \subset \widetilde{G}_c$ (acting on $z$), and $\widetilde{G}_c$ acts trivially on the Galois subspace $W(c) := \bigoplus_{u \in (\mathbb{Z}/2q)^\times} V(u c) \subset H^4_{\mathrm{prim}}(Y_t, \mathbb{C})$. By Pontryagin duality, the character lattice of $\widetilde{G}_c$-invariant degree-$0$ Laurent monomials on $\mathbb{P}^5$ is
$$
M_c := \Bigl\{a \in \mathbb{Z}^6 : \sum_{i=0}^{4} a_i + a_z = 0,\; (a \bmod 2q) \in \mathrm{span}_{\mathbb{Z}/2q\mathbb{Z}}\bigl(\{(m, 0)\}_{m \in S},\, (c, q)\bigr)\Bigr\},
$$
of rank $5$, so the ambient quotient $\mathbb{P}^5 / \widetilde{G}_c$ has function field $\mathbb{C}(M_c)$. Note that replacing $S$ by $\mathrm{sat}(S)$ leaves $\widetilde{G}_c$ and $M_c$ unchanged.

**Proposition 4.1 (Universal conic-bundle criteria).**
*Let $q \ge 3$ be odd, $S$ any set of degree-$2q$ monomials, and $c \in A_{2q, \mathrm{dbl}}^4(S)$. Suppose either:*
- ***(Criterion 1: $q$-node conic bundle)*** *there exists $i \in \{0, 1, 2, 3, 4\}$ with $c_i = q$ and $m_i \in \{0, q\}$ for all $m \in \mathrm{sat}(S)$; or*
- ***(Criterion 2: leaf-pair conic bundle)*** *there exist distinct $i, j \in \{0, 1, 2, 3, 4\}$ with $c_i - c_j \equiv q \pmod{2q}$ and $m_i = m_j$ for all $m \in \mathrm{sat}(S)$.*

*Then for general $t \in B$, the quotient $Y_t / \widetilde{G}_c$ is birational to a smooth conic bundle over $\mathbb{P}^3$.*

*Proof.* Choose an affine chart $x_k = 1$ with $k \neq i$ (under Criterion 1) or $k \notin \{i, j\}$ (under Criterion 2), and set $u_l := x_l^{2q}/x_k^{2q}$, $u_z := z^{2q}/x_k^{2q}$, and $w_m := x^m / x_k^{2q} \in \mathbb{C}(M_c)$. The defining equation of $Y_t / \widetilde{G}_c$ on the torus is $u_z = \sum_{l=0}^4 u_l + \sum_{m \in S} t_m w_m$.

*Under Criterion 1,* consider the lattice projection $\pi_{i,z} : M_c \to \mathbb{Z}^2$, $a \mapsto (a_i, a_z)$. Every generator of $M_c$ satisfies $a_i, a_z \in q\mathbb{Z}$, and $\Lambda := \mathrm{im}(\pi_{i,z})$ contains $(2q, 0) = \pi_{i,z}(u_i)$, $(0, 2q) = \pi_{i,z}(u_z)$, and $(q, q) = \pi_{i,z}((c, q) - 6q e_k)$. Hence $\ker(\pi_{i,z})$ has rank $3$, so $K_0 := \mathbb{C}(\ker \pi_{i,z}) \cong \mathbb{C}(s_1, s_2, s_3)$ is purely transcendental of transcendence degree $3$, and $\Lambda$ is one of two rank-$2$ lattices:
1. *Split case $\Lambda = q\mathbb{Z} \times q\mathbb{Z}$:* choose Laurent monomials $U, V \in \mathbb{C}(M_c)^\times$ with $\pi_{i,z}(U) = (q, 0)$ and $\pi_{i,z}(V) = (0, q)$, so $\mathbb{C}(M_c) = K_0(U, V)$. Then $P := u_i / U^2 \in K_0^\times$, $B := u_z / V^2 \in K_0^\times$, every $w_m$ with $m_i = q$ has $A_m := w_m / U \in K_0$, and every $u_l$ ($l \neq i$) and $w_m$ ($m_i = 0$) lies in $K_0$. Setting $A := \sum_{m_i = q} t_m A_m \in K_0$ and $C := \sum_{l \neq i} u_l + \sum_{m_i = 0} t_m w_m \in K_0$, the equation of $Y_t / \widetilde{G}_c$ becomes
   $$
   B V^2 = P U^2 + A U + C \qquad \text{over } K_0 = \mathbb{C}(s_1, s_2, s_3).
   $$
   Its discriminant is $B(A^2 + 4 P C)$; at $t = 0$, $A = 0$ and $C|_{t=0} = \sum_{l \neq i} u_l \not\equiv 0$ (a sum of four distinct torus characters), so the conic is smooth over $K_0$ for general $t$.
2. *Diagonal case $\Lambda = \{(x, y) \in q\mathbb{Z}^2 : x \equiv y \pmod{2q}\}$:* no $m \in S$ can have $m_i = q$ (since $(q, 0) \notin \Lambda$). Take $U := u_i$ (image $(2q, 0)$) and $V \in \mathbb{C}(M_c)^\times$ with image $(q, q)$, so $\mathbb{C}(M_c) = K_0(U, V)$. Then $B := u_z U / V^2 \in K_0^\times$ and $C := \sum_{l \neq i} u_l + \sum_{m \in S} t_m w_m \in K_0$, yielding the smooth conic $B V^2 = U^2 + C U$ over $K_0$ (discriminant $B C^2 \neq 0$ at $t = 0$).

*Under Criterion 2,* consider $\pi_{ij, z} : M_c \to \mathbb{Z}^2$, $a \mapsto (a_i - a_j, a_z)$. Every $(m, 0)$ maps to $(0, 0)$, $(c, q)$ maps to $(q, q) \pmod{2q}$, and $2q\mathbb{Z}^6_{\sum=0}$ maps to $(2q\mathbb{Z})^2$, so $\mathrm{im}(\pi_{ij, z}) = \{(x, y) \in q\mathbb{Z}^2 : x \equiv y \pmod{2q}\}$ exactly and $K_0 := \mathbb{C}(\ker \pi_{ij, z}) \cong \mathbb{C}(s_1, s_2, s_3)$. Take $U := u_i$ (image $(2q, 0)$) and $V \in \mathbb{C}(M_c)^\times$ with image $(q, q)$, so $\mathbb{C}(M_c) = K_0(U, V)$. Then $P := u_i u_j \in K_0^\times$, $B := u_z U / V^2 \in K_0^\times$, and $A := \sum_{l \notin \{i, j\}} u_l + \sum_{m \in S} t_m w_m \in K_0$. Substituting $u_j = P / U$ and $u_z = B V^2 / U$ into $u_z = u_i + u_j + A$ and clearing $U$ gives
$$
B V^2 = U^2 + A U + P \qquad \text{over } K_0 = \mathbb{C}(s_1, s_2, s_3).
$$
Its discriminant is $B(A^2 - 4P)$; at $t = 0$, the monomial $P = u_i u_j$ contains $x_i, x_j$ while $A|_{t=0} = \sum_{l \notin \{i,j\}} u_l$ does not, so $A^2 - 4P \not\equiv 0$ and the conic is smooth over $K_0$ for general $t$. $\square$

### 4.2. Self-contained reduction from conic bundles to the rational Hodge conjecture

**Lemma 4.2 (Conte–Murre [5]).**
*If a smooth projective fourfold $Z$ is birational to a smooth conic bundle over a rational threefold (or to $\mathbb{P}^4$), then every rational Hodge class in $\mathrm{Hdg}^2(Z, \mathbb{Q})$ is algebraic.*

*Proof.* If $Z$ is rational, $Z$ is dominated by $\mathbb{P}^3 \times \mathbb{P}^1$; if $Z$ is birational to a smooth conic $C \subset \mathbb{P}^2_{K_0}$ over $K_0 = \mathbb{C}(\mathbb{P}^3)$, intersecting a projective model of $C$ with a generic hyperplane of $\mathbb{P}^2$ yields a degree-$2$ base change $B \to \mathbb{P}^3$ (with $B$ a smooth projective threefold after resolution) over which $C_{\mathbb{C}(B)}$ acquires a rational point, hence $C_{\mathbb{C}(B)} \cong \mathbb{P}^1_{\mathbb{C}(B)}$. In either case there is a dominant generically finite rational map $\phi: B \times \mathbb{P}^1 \dashrightarrow Z$. Resolving indeterminacy by a finite sequence of blow-ups along smooth centers (points, curves, and surfaces) yields a generically finite surjective morphism $\widetilde{\phi}: \widetilde{X} \to Z$. By the blow-up formula, $H^4(\widetilde{X}, \mathbb{Q})$ is the direct sum of $H^4(B \times \mathbb{P}^1, \mathbb{Q})$ and Tate twists $H^2(S_j, \mathbb{Q})(-1)$ (from blown-up surfaces $S_j$) and $H^0(p_k, \mathbb{Q})(-2)$ / $H^2(C_l, \mathbb{Q})(-1)$ (from points and curves), all of whose Hodge $(2,2)$-classes are algebraic by Lefschetz $(1,1)$ on surfaces. By Künneth, $H^4(B \times \mathbb{P}^1, \mathbb{Q}) \cong H^4(B, \mathbb{Q}) \oplus (H^2(B, \mathbb{Q}) \otimes H^2(\mathbb{P}^1, \mathbb{Q}))$, whose Hodge $(2,2)$-classes are algebraic by Lefschetz $(1,1)$ and Hard Lefschetz on the smooth projective threefold $B$. Thus $\mathrm{Hdg}^2(\widetilde{X}, \mathbb{Q})$ is algebraic, and $\alpha = (\deg \widetilde{\phi})^{-1} \widetilde{\phi}_*(\widetilde{\phi}^* \alpha)$ shows every $\alpha \in \mathrm{Hdg}^2(Z, \mathbb{Q})$ is algebraic. $\square$

### 4.3. Proof of Theorem 1.3 (Complete multi-monomial settlement)

We first isolate the key structural rigidity of $q$-nodes across arbitrary multi-monomial subgroups $L_0(S)$.

**Lemma 4.3 (Universal $q$-node closedness and universally fixed $q$-node).**
*Let $\gcd(q, 210) = 1$, let $c \in A_{2q, \mathrm{dbl}}^4(S)$, and let $Q(c) = \{i : c_i = q\}$. Assume $c$ does not lie in a `Cycle5` coset (i.e., $c + L_0(S)$ contains no `Cycle5` character at $31 \mid q$). Then:*
1. *For every $m \in L_0(S)$, no coordinate $i \in Q(c)$ can be linked in Proposition 3.1 to any $j \notin Q(c)$.*
2. *For every $m \in L_0(S)$, the coordinates of $m$ on $Q(c)$ decompose into fixed coordinates ($m_i \equiv 0 \pmod q$, hence $m_i \in \{0, q\}$ for $m \in \mathrm{sat}(S)$) and disjoint $O$-pairs $\{i, j\} \subset Q(c)$ with $m_i + m_j \equiv 0 \pmod q$.*
3. *Whenever $|Q(c)|$ is odd ($|Q(c)| \in \{1, 3, 5\}$), there exists a **single universal coordinate** $i^* \in Q(c)$ such that $m_{i^*} \equiv 0 \pmod q$ for **every** $m \in L_0(S)$ (in particular, $m_{i^*} \in \{0, q\}$ for every $m \in \mathrm{sat}(S)$).*

*Proof.* (1) Every link in Proposition 3.1 has the form $L_i(T) \equiv \alpha L_j(T) \pmod q$ with $\alpha \in \{\pm 1, \pm 2, \pm 4, \pm 8, \pm 16\} \subset (\mathbb{Z}/q\mathbb{Z})^\times$. Evaluating at $T = 0$ gives $c_i \equiv \alpha c_j \pmod q$, so $c_i \equiv 0 \pmod q \iff c_j \equiv 0 \pmod q$.

(2) Every $i \in Q(c)$ is odd ($c_i = q$), whereas every duplication path $\mathrm{Path}_L(A(T))$ ($L \ge 1$) contains two even coordinates; and a Mersenne $5$-cycle $(A(T), 2A(T), 4A(T), 8A(T), 16A(T))$ with $A(0) \equiv 0 \pmod q$ requires $Q(c) = \{0, 1, 2, 3, 4\}$ (so $c = (q, q, q, q, q)$) and $m \equiv b d (2, 4, 8, 16, 32) \pmod{2q}$ ($31 \mid q, d = q/31, 31 \nmid b$), in which case $c + m \in c + L_0(S)$ is a `Cycle5` character, excluded by hypothesis. Hence on $Q(c)$ Proposition 3.1 yields only $Q$-nodes ($m_i \equiv 0 \pmod q$) and disjoint $O$-pairs ($m_i + m_j \equiv 0 \pmod q$).

(3) For each $i \in Q(c)$, define the subgroup $H_i := \{m \in L_0(S) : m_i \equiv 0 \pmod q\} \le L_0(S)$. Since $|Q(c)|$ is odd, part (2) implies that every $m \in L_0(S)$ leaves at least one coordinate $i \in Q(c)$ fixed modulo $q$, so
$$
L_0(S) = \bigcup_{i \in Q(c)} H_i.
$$
Each $H_i$ is the kernel of the homomorphism $\phi_i : L_0(S) \to \mathbb{Z}/q\mathbb{Z}$, $m \mapsto m_i \bmod q$. Because every nontrivial subgroup of $\mathbb{Z}/q\mathbb{Z}$ has order at least $p_{\min}(q) \ge 11$, any proper subgroup $H_i \subsetneq L_0(S)$ satisfies $[L_0(S) : H_i] = |\mathrm{im}(\phi_i)| \ge p_{\min}(q) \ge 11$, hence $|H_i| \le |L_0(S)| / 11$. If $H_i \subsetneq L_0(S)$ held for every $i \in Q(c)$, then since $|Q(c)| \le 5$ we would obtain
$$
|L_0(S)| = \Bigl|\bigcup_{i \in Q(c)} H_i\Bigr| \le \sum_{i \in Q(c)} |H_i| \le \frac{|Q(c)|}{p_{\min}(q)}\,|L_0(S)| \le \frac{5}{11}\,|L_0(S)| < |L_0(S)|,
$$
a contradiction. Therefore there exists $i^* \in Q(c)$ such that $H_{i^*} = L_0(S)$, i.e., $m_{i^*} \equiv 0 \pmod q$ for every $m \in L_0(S)$. *(Remark: the union of all $O$-pairs across all $m \in L_0(S)$ need not form a matching—for example, at $q = 11$, $c = (11^5)$, $S = \{(2, 20, 0, 0, 0), (0, 0, 2, 20, 0)\}$, the sum $(2, 20, 2, 20, 0) \in L_0(S)$ admits both pairings $\{\{0, 1\}, \{2, 3\}\}$ and $\{\{0, 3\}, \{1, 2\}\}$—yet the subgroup-covering bound directly isolates the universally fixed $q$-node $i^* = 4$ with $H_4 = L_0(S)$.)* $\square$

### 4.4. Criterion 3: Universal degree-$2$ del Pezzo fibration for Mersenne `Cycle5` ($31 \mid q$)

**Proposition 4.4 (Universal Mersenne del Pezzo fibration).**
*Let $q = 31 d$ with $\gcd(q, 210) = 1$ ($d$ odd), let $c = d \cdot (1, 33, 35, 39, 47)$ (up to $S_5$ and $(\mathbb{Z}/62)^\times$), and let $S \subseteq \mathrm{sat}\{d \cdot (2, 4, 8, 16, 32)\}$ (including $S = \emptyset$). Then:*
1. *$L_c := \mathrm{span}(2q\mathbb{Z}^6, (m, 0)_{m \in S}, (c, q)) = \mathrm{span}(2q\mathbb{Z}^6, (c, q))$ (because $2(c, q) \equiv d \cdot (2, 4, 8, 16, 32; 0) \pmod{2q}$), so $M_c$ is independent of $S \subseteq \mathrm{sat}\{d \cdot (2, 4, 8, 16, 32)\}$.*
2. *The three dual vectors $h^{(1)} = (0, 0, 0, 0, 0, 2)$, $h^{(2)} = (0, 1, 1, 1, 3, 0)$, and $h^{(3)} = (1, 1, 1, 3, 0, 0)$ define an integral lattice projection $\pi_{\mathrm{dP}} : M_c \to \mathbb{Z}^3$ of rank $3$ with purely transcendental kernel field $K_0 := \mathbb{C}(\ker \pi_{\mathrm{dP}}) \cong \mathbb{C}(W_1, W_2)$.*
3. *In a split basis $(U, V, R, W_1, W_2)$ of $M_c$, the equation of $Y_t / \widetilde{G}_c$ takes the weighted degree-$4$ form in $\mathbb{P}(2, 1, 1, 1)_{[U : V : R : H]}$ over $K_0 = \mathbb{C}(W_1, W_2)$:*
   $$
   W_1 U^2 = R H^3 + (W_1^{-1} W_2 + 1 + t_3 W_2 + t_4 W_1 W_2 + t_5 W_1^2 W_2^2)\, V R H^2 + t_2 V R^2 H + W_2^{-1} V R^3 + t_1 W_1^4 W_2^4 V^2 R H + W_1^8 W_2^8 V^3 H.
   $$
   *Specializing to $W_1 = W_2 = 1$, $t = 0$ yields the plane quartic $Q(H, V, R) = H^3 R + 2 H^2 V R + H V^3 + V R^3 \subset \mathbb{P}^2$, which is **smooth over $\mathbb{C}$**. Hence for general $t$, the generic fiber of $Y_t / \widetilde{G}_c \to \mathbb{P}^2$ is a smooth del Pezzo surface of degree $2$, which is rational over $\overline{K_0}$.*
4. *Consequently, a smooth resolution $\widetilde{Y_t / \widetilde{G}_c}$ is dominated by $S' \times \mathbb{P}^2$ for a smooth projective surface $S'$ (a finite branched cover of $\mathbb{P}^2$), so every class in $\mathrm{Hdg}^2(\widetilde{Y_t / \widetilde{G}_c}, \mathbb{Q})$ is algebraic by the blow-up formula, Künneth, and Lefschetz $(1, 1)$ on surfaces.*

*Proof.* (1) Direct arithmetic: $2(1, 33, 35, 39, 47, 31) = (2, 66, 70, 78, 94, 62) \equiv (2, 4, 8, 16, 32, 0) \pmod{62}$; multiplying by $d$ gives $2(c, q) \equiv (d \cdot (2, 4, 8, 16, 32), 0) \pmod{2q}$, and every cyclic shift of $(2, 4, 8, 16, 32)$ is a scalar multiple of $(2, 4, 8, 16, 32)$ mod $62$ (powers of $2$). (2) For $h^{(2)} = (0, 1, 1, 1, 3, 0)$ and $h^{(3)} = (1, 1, 1, 3, 0, 0)$, we have $h^{(2)} \cdot (1, 33, 35, 39, 47, 31) = 248 = 4 \cdot 62 \equiv 0 \pmod{62}$ and $h^{(3)} \cdot (1, 33, 35, 39, 47, 31) = 186 = 3 \cdot 62 \equiv 0 \pmod{62}$, so $h^{(j)} \cdot v \in 2q\mathbb{Z}$ for all $v \in L_c$ ($j = 1, 2, 3$). Moreover, the six Fermat vertices $2q e_i$ map under $\frac{1}{2q}(h^{(1)}, h^{(2)}, h^{(3)})$ to $(0, 0, 1), (0, 1, 1), (0, 1, 1), (0, 1, 3), (0, 3, 0), (2, 0, 0)$, and the five cyclic shifts of $d \cdot (2, 4, 8, 16, 32)$ map to $(0, 2, 1), (0, 1, 2), (0, 1, 1), (0, 1, 1), (0, 1, 1)$—all of weighted degree $\le 4$ in $(U, V, R, H)$ (weights $2, 1, 1, 1$). (3) Smoothness of $Q(H, V, R) = H^3 R + 2 H^2 V R + H V^3 + V R^3$ is elementary: at $V = R = 0$ the gradient is $(0, 0, H^3) \neq 0$, and the exact homogeneous resultants $\mathrm{Res}_H(Q_H, Q_V) = R(R - V)(9R^6 + 9R^5 V + 41R^4 V^2 - 7R^3 V^3 - 7R^2 V^4 - 7R V^5 - 27V^6)$ and $\mathrm{Res}_H(Q_H, Q_R) = V^2(243R^7 + 96R^5 V^2 + 4R V^6 + V^7)$ have $\gcd = 1$ in $\mathbb{Q}[V, R]$ (confirmed independently by explicit degree-$7$ Nullstellensatz certificates for $H^7, V^7, R^7 \in \langle Q_H, Q_V, Q_R \rangle$ in Section 6). Thus the generic fiber is a smooth degree-$2$ del Pezzo surface over $K_0$, isomorphic to $\mathrm{Bl}_7 \mathbb{P}^2_{\overline{K_0}}$ over $\overline{K_0}$. (4) A birational map $\mathbb{P}^2_{\overline{K_0}} \dashrightarrow F_{\overline{K_0}}$ is defined over a finite extension $L / K_0$; taking a smooth projective surface $S'$ with $\mathbb{C}(S') = L$ yields a dominant generically finite rational map $S' \times \mathbb{P}^2 \dashrightarrow \widetilde{Y_t / \widetilde{G}_c}$. Resolving indeterminacy by smooth blow-ups and applying the blow-up formula and Künneth to $H^4(S' \times \mathbb{P}^2, \mathbb{Q}) \cong H^4(S') \oplus (H^2(S') \otimes H^2(\mathbb{P}^2)) \oplus (H^0(S') \otimes H^4(\mathbb{P}^2))$ proves every Hodge $(2,2)$-class on $\widetilde{Y_t / \widetilde{G}_c}$ is algebraic by Lefschetz $(1,1)$ on surfaces. $\square$

### 4.5. Proof of Theorem 1.3 (Complete multi-monomial settlement)

*Proof of Theorem 1.3.* Let $c \in A_{2q, \mathrm{dbl}}^4(S)$. By Theorem 1.1(2), $c$ belongs to `{PP, DP, Q4, C5}` or (when $31 \mid q$) `Cycle5`. Set $M := \mathrm{sat}(S) \subset L_0(S)$.
- **Case 0: $31 \mid q$ and $c + L_0(S)$ contains a `Cycle5` character $c'$.** Since $c' + L_0(S) = c + L_0(S)$, every $m \in M$ forces $c'$; by Theorem 1.2 (Case 5), $M \subseteq \mathrm{sat}\{d \cdot (2, 4, 8, 16, 32)\}$ (up to $S_5$). Hence **Criterion 3** applies, and Proposition 4.4 settles $W(c)_t$.
- **Case 1: $|Q(c)|$ is odd and Case 0 does not apply (covering all remaining `PP` and all `Q4` characters).** By Lemma 4.3(3), there exists a universal coordinate $i^* \in Q(c)$ such that $m_{i^*} \in \{0, q\}$ for every $m \in M$. Thus **Criterion 1** holds at $i^*$.
- **Case 2: $c$ is of type `C5`.** Write $c = (8a, q - 4a, q - 2a, q - a, -a)$ ($q \nmid a$). Because $p_{\min}(q) \ge 11$, the odd edges $-a \to -2a \to -4a \to -8a$ form a unique directed path, so every $m \in M$ satisfies $m_3 \equiv m_4 \pmod q$ by Proposition 3.1. Since $Q(c) = \emptyset$, at least $\frac{6}{11}q$ odd shifts $c + (2t+1)m$ have no zero coordinate mod $2q$; if $m_3 - m_4 = \pm q$, then $c_3 + (2t+1)m_3$ and $c_4 + (2t+1)m_4$ become equal modulo $2q$ (same parity), producing an uncancellable coefficient $\pm 2$ in $2\mu$. Hence $m_3 = m_4$ for all $m \in M$, so **Criterion 2** holds on $\{3, 4\}$.
- **Case 3: $c$ is of type `DP`.** Write $c = (2a, q - a, -a, b, -b)$ ($q \nmid a$).
  - *Subcase 3a ($b = q$, so $Q(c) = \{3, 4\}$).* By Proposition 3.1, every $m \in M$ satisfies $m_1 \equiv m_2 \pmod q$. If $m_1 = m_2$ for all $m \in M$, then **Criterion 2** holds on $\{1, 2\}$. Otherwise, pick $m \in M$ with $m_1 - m_2 = \pm q$. As above, on every odd shift $c + m + 2t m'$ ($m' \in M$), the coordinates $\{1, 2\}$ become equal mod $2q$ and produce an uncancellable coefficient $\pm 2$ unless $c + m + 2t m'$ has a zero coordinate mod $2q$—which for generic $t$ is possible only if $c_3 + m_3 + 2t m'_3 \equiv 0$ or $c_4 + m_4 + 2t m'_4 \equiv 0 \pmod{2q}$ identically in $t$. By Lemma 4.3(2) on $Q(c) = \{3, 4\}$, this forces $m'_3, m'_4 \in \{0, q\}$ for **every** $m' \in M$. Thus **Criterion 1** holds at $i = 3$ (and $i = 4$).
  - *Subcase 3b ($b \neq q$, so $Q(c) = \emptyset$).* If $b \not\equiv \pm a \pmod q$, then $\{1, 2\}$ is the unique leaf pair of $c$ (note that if $b \equiv \pm 2a \pmod q$ with $\{3, 4\}$ odd, the entries $\pm 4a$ appear only on $\{3, 4\}$, forcing $m_3 + m_4 \equiv 0 \pmod q$ and leaving $\{1, 2\}$ unique; if $\{3, 4\}$ is even, no new opposite-parity leaf pair with $c_1$ or $c_2$ arises). Since $Q(c) = \emptyset$, the exact same odd-shift argument as in Case 2 forces $m_1 = m_2$ for all $m \in M$ (**Criterion 2**). Finally, if $b \equiv \pm a \pmod q$, there are exactly two leaf pairs: $\{1, 2\}$ and $\{1, 3\}$ when $\{3, 4\}$ is even ($c = (2a, q - a, -a, -a, a)$), or $\{1, 2\}$ and $\{3, 2\}$ when $\{3, 4\}$ is odd ($c = (2a, q - a, -a, q - a, q + a)$). In either case, Proposition 3.1 forces $L_0(S) = H_1 \cup H_2$ where $H_1, H_2 \le L_0(S)$ are the two subgroups defined by $m_i \equiv m_j \pmod q$ on the two candidate leaf pairs. Because no group is the union of two proper subgroups, either $L_0(S) = H_1$ or $L_0(S) = H_2$; hence a single leaf pair $\{i, j\}$ satisfies $m_i \equiv m_j \pmod q$ for all $m \in M$, and odd shifts (since $Q(c) = \emptyset$) force $m_i = m_j$ for all $m \in M$, giving **Criterion 2**.

Applying Proposition 4.1 + Lemma 4.2 (under Criteria 1–2) or Proposition 4.4 (under Criterion 3) to a smooth resolution $\widetilde{Y_t / \widetilde{G}_c}$ for each forced character $c \in A_{2q, \mathrm{dbl}}^4(S)$ shows that every Galois subspace $W(c)_t \subset H^4_{\mathrm{prim}}(Y_t, \mathbb{C})$ is spanned by algebraic cycle classes, establishing the full rational Hodge conjecture for very general $Y_t$. $\square$

### 4.6. Remark: Direct explicit algebraic surfaces on $Y_t$ for binary, F1, and F2 families

While Theorem 1.3 settles every family uniformly via uniruled conic-bundle quotients, the binary and $r = 3$ families F1 and F2 also carry direct explicit algebraic surfaces on $Y_t$ itself:
- **Binary and F1** ($m = (q, a, q-a, 0, 0)$): completing the square $y^2 - (x_0^q + \frac{t}{2} x_1^a x_2^{q-a})^2 = x_1^{2q} + x_2^{2q} - \frac{t^2}{4} x_1^{2a} x_2^{2q-2a} + x_3^{2q} + x_4^{2q}$ yields explicit weighted complete-intersection planes $\{y = \pm(x_0^q + \frac{t}{2} x_1^a x_2^{q-a}),\; x_1 = \alpha_j x_2,\; x_3 = \eta x_4\} \subset Y_t$ spanning all `PP` classes directly on every smooth member.
- **F2** ($m = (2q - 2a, a, a, 0, 0)$): on the surface factor $S_t := \{y^2 = x_0^{2q} + x_1^{2q} + x_2^{2q} + t x_0^{2q-2a} x_1^a x_2^a\} \subset \mathbb{P}(q, 1^3)$, substituting $x_1 x_2 = \lambda x_0^2$ yields $y^2 = (x_1^q \pm x_2^q)^2 + (1 + t \lambda^a \mp 2\lambda^q) x_0^{2q}$. Each root $\lambda$ of $1 + t \lambda^a = \pm 2\lambda^q$ splits the smooth conic $C_\lambda = \{x_1 x_2 = \lambda x_0^2\} \subset \mathbb{P}^2$ into two smooth rational curves $D_{\pm, \lambda} \subset S_t$, whose joins with $\{x_3 = \eta x_4\}$ give explicit algebraic surfaces on $Y_t$. At $t = 0$, let $D_{\varepsilon, r} = \{x_1 x_2 = 2^{-1/q} \zeta_q^r x_0^2,\; y = \varepsilon(x_1^q + x_2^q)\} \subset S_0$ ($r \in \mathbb{Z}/q\mathbb{Z}$, $\varepsilon \in \{+, -\}$) and let $H$ denote the pullback of a line from $\mathbb{P}^2$. Since $K_{S_0} = (q - 3)H$, $D_{\varepsilon, r} \cong \mathbb{P}^1$, and $H \cdot D_{\varepsilon, r} = 2$, adjunction gives $D_{\varepsilon, r}^2 = -2 - 2(q - 3) = 4 - 2q$; from $D_{+, r} + D_{-, r} \sim 2H$ we obtain $D_{+, r} \cdot D_{-, r} = 4 - (4 - 2q) = 2q$ (meeting transversely at the $2q$ points $x_1^q + x_2^q = 0$ on $C_r$). For $r \neq 0$, the conics $C_0$ and $C_r$ meet only at $[0 : 1 : 0]$ and $[0 : 0 : 1]$ (each with tangency multiplicity $2$), above which $x_1^q + x_2^q = 1 \neq 0$ lifts $D_{+, 0}$ and $D_{+, r}$ to the same sheet and separates $D_{+, 0}$ from $D_{-, r}$, giving $D_{+, 0} \cdot D_{+, r} = 4$ and $D_{+, 0} \cdot D_{-, r} = 0$. Passing to the anti-invariant difference classes $\delta_r := [D_{+, r}] - [D_{-, r}] \in H^2(S_0, \mathbb{Z})^-$, we obtain $\delta_0 \cdot \delta_0 = 2(4 - 2q) - 2(2q) = 8 - 8q$ and $\delta_0 \cdot \delta_r = 2(4) - 2(0) = 8$ ($r \neq 0$). For every nontrivial $\mu_q$-character $\chi_k(r) = \zeta_q^{kr}$ ($k \not\equiv 0 \pmod q$), the Fourier projection $\delta_{\chi_k} := \frac{1}{q} \sum_{r=0}^{q-1} \zeta_q^{-kr} \delta_r$ has Hermitian self-intersection
  $$
  \delta_{\chi_k} \cdot \overline{\delta_{\chi_k}} \;=\; \frac{1}{q}\Bigl((8 - 8q) + 8 \sum_{r=1}^{q-1} \zeta_q^{-kr}\Bigr) \;=\; \frac{-8q}{q} \;=\; -8 \;\neq\; 0
  $$
  (or $-2 \neq 0$ for $\frac{1}{2}\delta_{\chi_k}$), spanning every duplication-triple eigenline directly on $S_0$.

---

## 5. Complete Settlement of Landmark Low Degrees $q = 3, 5, 7$

At the three small odd primes $q \in \{3, 5, 7\}$, Theorem 1.1(1) still holds ($2\mu_c = 0$ characterizes all Hodge characters on $Y_0$), but doubling cycles of length $k \le 4$ appear ($2^2 - 1 = 3$, $2^4 - 1 = 15$, $2^3 - 1 = 7$), creating new Hodge templates (`Cycle4` at $q = 5$, `Cycle3+P` at $q = 7$) and non-(F1–F8) monomial supports. Exhaustive prefix-closed saturated-support depth-first search modulo $S_5$ (implemented in exact integer arithmetic in the accompanying scripts `double_fermat_lowq.py` and `double_fermat_verify.py`) yields the complete classification of all surviving saturated supports $S$ at $q = 3, 5, 7$, settling every family unconditionally.

### 5.1. Fano double sextic fourfolds ($q = 3$, $D = 6$)

At $q = 3$, every smooth member $Y_t \subset \mathbb{P}(3, 1^5)$ is a smooth Fano fourfold of index $2$ ($-K_{Y_t} = \mathcal{O}_{Y_t}(2)$). By Kollár–Miyaoka–Mori [6], every smooth projective Fano variety is rationally connected (hence uniruled), so the rational Hodge conjecture holds unconditionally for every smooth $Y_t$ by Conte–Murre [5]. Independently, our exact saturated-support DFS finds precisely **$144$ $S_5$-classes** ($1{,}780$ annihilator/unit orbits, total forced dimension $9{,}980$, $h^{4,0} = 0$ on all $1{,}780$ orbits): $1{,}469$ orbits satisfy Criteria 1–2 directly.

### 5.2. Calabi–Yau double decic fourfolds ($q = 5$, $D = 10$)

At $q = 5$, $Y_t = \{y^2 = \sum_{i=0}^4 x_i^{10} + \sum_{m \in S} t_m x^m\} \subset \mathbb{P}(5, 1^5)$ is a smooth **Calabi–Yau fourfold** ($K_{Y_t} = \mathcal{O}_{Y_t}$, $h^{4,0}(Y_t) = 1$, generated by the unique $(4,0)$-character $(1, 1, 1, 1, 1; 5)$). Because $Y_t$ itself is not uniruled, proving the rational Hodge conjecture requires settling every individual Galois subspace $W(c)_t \subset H^4_{\mathrm{prim}}(Y_t, \mathbb{C})$.

Our complete saturated-support DFS finds precisely **$80$ $S_5$-classes** ($1{,}674$ annihilator/unit orbits, total forced dimension $13{,}502$):
1. **$1{,}586 / 1{,}674$ orbits** satisfy Criterion 1 ($676$ C1-only), Criterion 2 ($551$ C2-only), or both ($359$), and are therefore settled by Proposition 4.1 + Lemma 4.2.
2. **$76 / 1{,}674$ orbits** lie outside Criteria 1–2 yet have $h^{4,0}(Y_t / \widetilde{G}_c) = 0$ and empty Fine interior. For **every single one** of these $76$ orbits, `double_fermat_verify.py` explicitly constructs a split $\mathbb{Z}$-basis of $M_c$ exhibiting either:
   - a **width-one linear fiber** ($15$ orbits): $A(t) U + B(t) = 0$ over a rank-$4$ purely transcendental field $K_0 = \mathbb{C}(W_1, \dots, W_4)$ with $A(0), B(0) \neq 0$, proving $Y_t / \widetilde{G}_c$ is rational ($\mathbb{P}^4$); or
   - a **degree-two toric conic bundle** ($61$ orbits): a quadratic equation in $(U, V)$ over a rank-$3$ purely transcendental field $K_0 = \mathbb{C}(W_1, W_2, W_3)$ whose $3 \times 3$ symmetric Gram matrix $Q(t)$ has explicitly verified nonzero Laurent-polynomial determinant $\det Q(0) \neq 0$, proving $Y_t / \widetilde{G}_c$ is birational to a smooth conic bundle over $\mathbb{P}^3$.
   All $76$ orbits are therefore settled unconditionally by Lemma 4.2.
3. **The remaining $12 / 1{,}674$ orbits are genuine Calabi–Yau quotients ($h^{4,0}(Y_t / \widetilde{G}_c) = 1$, nonempty Fine interior at the unique Calabi–Yau point $(1, 1, 1, 1, 1, 5)$).** They occur in **only two** $S_5$-classes out of all $80$:
   - **`S = 5` (the Dwork Calabi–Yau double-decic pencil):** $\mathrm{sat}(S) = \{(2, 2, 2, 2, 2)\}$, with $6$ orbits of dimension $20$ each ($120$ forced characters total: precisely the $5! = 120$ permutations of $(1, 3, 5, 7, 9)$);
   - **`S = 17` (the $2$-parameter Calabi–Yau family):** $\mathrm{sat}(S) = \{(1, 1, 1, 1, 6),\, (2, 2, 2, 2, 2)\}$, with $6$ orbits of dimension $24$ each ($144$ forced characters total: the $120$ permutations of $(1, 3, 5, 7, 9)$ plus the $4! = 24$ permutations of $(2, 4, 6, 8)$ in the first four coordinates with $c_4 = 5$).

**Proposition 5.1 (Smooth Fano reflection quotients on `S = 5` and `S = 17`).**
*Let $Y_t = \{y^2 = \sum_{k=0}^4 x_k^{10} + t_1 x_0 x_1 x_2 x_3 x_4^6 + t_2 (x_0 x_1 x_2 x_3 x_4)^2\} \subset \mathbb{P}(5, 1^5)$ (covering both `S = 5` at $t_1 = 0$ and `S = 17` at general $(t_1, t_2)$). For every pair $0 \le i < j \le 3$ and every $\zeta \in \mu_{10}$, define the involution $\tau_{ij}^{(\zeta)} \in \mathrm{Aut}(Y_t)$ by*
$$
\tau_{ij}^{(\zeta)} : (x_i,\, x_j,\, x_k,\, y) \longmapsto (\zeta x_j,\, \zeta^{-1} x_i,\, x_k,\, y) \qquad (k \notin \{i, j\}).
$$
*Then:*
1. *$\tau_{ij}^{(\zeta)}$ preserves $Y_t$, has order $2$, and its fixed locus on $Y_t$ consists **solely** of the smooth hyperplane section $H_{ij}^{(\zeta)} = Y_t \cap \{x_i = \zeta x_j\} \in |\mathcal{O}_{Y_t}(1)|$ (with zero isolated fixed points in $\mathbb{P}(5, 1^5)$).*
2. *The quotient $Z_t := Y_t / \langle \tau_{ij}^{(\zeta)} \rangle$ embeds explicitly via $u = x_i + \zeta x_j$ (weight $1$) and $v = \zeta x_i x_j$ (weight $2$) as a **smooth degree-$10$ Fano fourfold** in $\mathbb{P}(5, 2, 1, 1, 1, 1)$ (missing both ambient isotropy points, with $-K_{Z_t} = \mathcal{O}_{Z_t}(1)$ ample). Consequently, every rational Hodge class in $H^4(Y_t, \mathbb{Q})^{\tau_{ij}^{(\zeta)}}$ is algebraic by Kollár–Miyaoka–Mori [6] and Conte–Murre [5].*
3. *The complex invariant subspaces $H^4(Y_t, \mathbb{C})^{\tau_{ij}^{(\zeta)}}$ ($0 \le i < j \le 3$, $\zeta \in \{1, \zeta_{10}\}$) span all $120$ forced characters on `S = 5` and all $144$ forced characters on `S = 17`.*

*Proof.* (1) Since $(\zeta x_j)^{10} + (\zeta^{-1} x_i)^{10} = x_j^{10} + x_i^{10}$ and $(\zeta x_j)(\zeta^{-1} x_i) = x_i x_j$, both $(x_0 x_1 x_2 x_3 x_4)^2$ and $x_0 x_1 x_2 x_3 x_4^6$ are invariant. A point $[x_0 : \dots : x_4 : y] \in Y_t$ is fixed by $\tau_{ij}^{(\zeta)}$ iff $\tau_{ij}^{(\zeta)}(x, y) = (\lambda x, \lambda^5 y)$ for some $\lambda \in \mathbb{C}^\times$. If any $x_k \neq 0$ ($k \notin \{i, j\}$), then $\lambda = 1$ and $x_i = \zeta x_j$. If $x_k = 0$ for all $k \notin \{i, j\}$, then $\lambda^2 = 1$; at $\lambda = -1$, we get $x_i = -\zeta x_j$ and $-y = y \implies y = 0$, whence $0 = y^2 = (-\zeta x_j)^{10} + x_j^{10} = 2 x_j^{10} \implies x_j = 0$, impossible. At $t = 0$, $H_{ij}^{(\zeta)} = \{y^2 = 2 x_j^{10} + \sum_{k \neq i, j} x_k^{10}\} \subset \mathbb{P}(5, 1^4)$ is visibly smooth, hence $H_{ij}^{(\zeta)}$ is smooth for general $t$. (2) Writing $x_i^{10} + (\zeta x_j)^{10} = P_{10}(u, v)$ in the symmetric invariants $u = x_i + \zeta x_j, v = \zeta x_i x_j$, setting $u = 0$ gives $x_i = -\zeta x_j$ and $2 x_i^{10} = -2 v^5 \neq 0$, so $Z_t \subset \mathbb{P}(5, 2, 1^4)$ misses both ambient isotropy points $[1:0:0:0:0:0]$ ($y^2 = 0$) and $[0:1:0:0:0:0]$ ($-2v^5 = 0$), and is smooth with $-K_{Z_t} = \mathcal{O}_{Z_t}(1)$ by adjunction (equivalently by Riemann–Hurwitz, $0 = K_{Y_t} = \pi^* K_{Z_t} + H_{ij}^{(\zeta)} \implies \pi^*(-K_{Z_t}) = \mathcal{O}_{Y_t}(1)$). (3) Every character $c = (c_0, \dots, c_4; 5)$ in the $12$ Calabi–Yau orbits has its first four coordinates $(c_0, c_1, c_2, c_3)$ pairwise distinct modulo $10$ (either four distinct odd residues from $\{1, 3, 5, 7, 9\}$ or the four distinct even residues $\{2, 4, 6, 8\}$). Picking any $0 \le i < j \le 3$, we have $10 \nmid (c_i - c_j)$, so $\zeta_{10}^{c_i - c_j} \neq 1$. On Griffiths residues, $(\tau_{ij}^{(\zeta)})^*(v_c) = -\zeta^{c_i - c_j} v_{\tau_{ij}(c)}$, so both $v_c - v_{\tau_{ij}(c)} \in H^4(Y_t)^{\tau_{ij}^{(1)}}$ and $v_c - \zeta_{10}^{c_i - c_j} v_{\tau_{ij}(c)} \in H^4(Y_t)^{\tau_{ij}^{(\zeta_{10})}}$ lie in the algebraic span; since $1 \neq \zeta_{10}^{c_i - c_j}$, $v_c$ itself lies in the algebraic span. As every rational Hodge class in the $\mathbb{Q}$-subspace $\bigoplus W(c)_t$ is a $\mathbb{C}$-linear combination of algebraic cycles, it is a $\mathbb{Q}$-linear combination of algebraic cycles. $\square$

### 5.3. Mersenne general-type double $14$-ic fourfolds ($q = 7$, $D = 14$)

At the Mersenne prime $q = 7 = 2^3 - 1$, $Y_t \subset \mathbb{P}(7, 1^5)$ is a general-type fourfold ($K_{Y_t} = \mathcal{O}_{Y_t}(2)$, $h^{4,0}(Y_t) = 15$), and the $3$-cycle $2^3 \equiv 1 \pmod 7$ introduces the `Cycle3+P` Hodge type (`480` ordered characters outside `PP/DP/Q4/C5`). Our complete saturated-support DFS finds precisely **$86$ $S_5$-classes** ($2{,}231$ annihilator/unit orbits, total forced dimension $23{,}731$, $h^{4,0}(Y_t / \widetilde{G}_c) = 0$ on all $2{,}231$ orbits):
- **$2{,}139 / 2{,}231$ orbits** satisfy Criterion 1 ($920$ C1-only), Criterion 2 ($820$ C2-only), or both ($399$);
- **all $92 / 92$ remaining orbits** have empty Fine interior and explicit split-basis birational equations verified in `double_fermat_verify.py`: **$84$ width-one linear fibers** (rational over $\mathbb{C}$) and **$8$ degree-two smooth conic bundles** over $\mathbb{P}^3$ ($\det Q(0) \neq 0$ verified for all $8$).

Together, Sections 5.1–5.3 complete the proof of Theorem 1.4 and Corollary 1.5. $\square$

---

## 6. Independent Exact-Arithmetic Verification

Theorems 1.1, 1.2, and 1.3 ($\gcd(q, 210) = 1$) are proved completely computer-free; Theorem 1.4 ($q = 3, 5, 7$) relies on exact-arithmetic saturated-support DFS and explicit split-basis / reflection verification. All four standalone Python standard-library scripts bundled in `supplement.zip` (with full reference logs and `MANIFEST.sha256`, tested under Python 3.12 with zero third-party dependencies) use exact integer, rational (`Fraction`), or cyclotomic/finite-field arithmetic:

1. **`double_fermat_allq.py` -> `double_fermat_allq.out`** (SHA-256 `847fc16d15a737a81fc664fa8c164c2d30a36641f00d36caef962adc06592fdc`): exhaustive flow-classification and single-monomial scans at $q = 11, 13, 17$ (zero characters outside `PP/DP/Q4/C5`, zero survivors outside F1–F8) and complete saturated-support DFS at $q = 11$ ($72$ $S_5$-classes, all $158$ full-support orbits with $h^{4,0} = 0$ and Farkas Fine emptiness).
2. **`double_fermat_lowq.py` -> `double_fermat_lowq.out`** (SHA-256 `3f4e8f491794986f683765e555630d47c9ecec154d322608cca987ce776037de`): complete Criterion 1–2 audit at $q = 11$ ($72$ classes, $3{,}028$ orbits, zero outside Criteria 1–2); exhaustive saturated-support DFS at $q = 3$ ($144$ classes, $1{,}780$ orbits), $q = 5$ ($80$ classes, $1{,}674$ orbits), and $q = 7$ ($86$ classes, $2{,}231$ orbits); and threshold controls across $q \in \{3, 5, 7, 9, 11, 15, 19, 21, 23, 25\}$.
3. **`double_fermat_verify.py` -> `double_fermat_verify.out`** (`17 PASS / 0 FAIL`, SHA-256 `f896192d8cdc115326fb94f64aaa3944ea92ba00871a39be52d046d7bbfa89d1`): explicit split-basis birational equations and nonzero conic discriminants for all $168$ non-(C1/C2) Fine-empty orbits ($76$ at $q = 5$, $92$ at $q = 7$); exact smooth Fano reflection spans ($120/120$ on `S = 5`, $144/144$ on `S = 17$); composite-degree stress tests at $q = 121$ and $q = 143$; and the Mersenne $q = 31$ degree-$2$ del Pezzo fibration check.
4. **`double_fermat_q31.py` -> `double_fermat_q31.out`** (`13 PASS / 0 FAIL`, SHA-256 `c32cae39e120427a21776392cbf9e5ba064208f256dceee6a09240f41ef32549`): degree-$7$ Macaulay Nullstellensatz and resultant smoothness certificates for $Q(H, V, R) = H^3 R + 2 H^2 V R + H V^3 + V R^3$; split-basis checks at $q = 31, 341, 961$; and exhaustive $q = 31$ Hodge census ($166{,}021$ ordered characters), single-monomial scan, and complete saturated-support DFS ($73$ $S_5$-classes, $7{,}893$ orbits: $7{,}868$ via Criteria 1–2 and $25$ via Criterion 3).

Detailed per-class counts and run timings are recorded in the bundled reference logs in `supplement.zip`.

---

## References

[1] lelong_ridge, *Generic Hodge classes of Fermat-type monomial families, and the Hodge conjecture for an 18-parameter family of Calabi–Yau sextic fourfolds*, r/hodge_conjecture paper 270, v2 (2026).

[2] lelong_ridge, *The Hodge conjecture for the very general member of monomial deformations of Fermat fourfolds of prime degree*, r/hodge_conjecture paper 295, v2 (2026).

[3] lelong_ridge, *Exact monomial collapse and the Hodge conjecture for Fermat hypersurfaces in arbitrary even dimension*, r/hodge_conjecture paper 306, v1 (2026).

[4] T. Shioda, *The Hodge conjecture for Fermat varieties*, Math. Ann. 245 (1979), no. 2, 175–184.

[5] A. Conte, J. P. Murre, *The Hodge conjecture for fourfolds admitting a covering by rational curves*, Math. Ann. 238 (1978), 79–88.

[6] J. Kollár, Y. Miyaoka, S. Mori, *Rational connectedness and boundedness of Fano manifolds*, J. Differential Geom. 36 (1992), 765–779.

[7] L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Graduate Texts in Mathematics 83, Springer, 1997, Theorem 4.9.

[8] N. Aoki, *Some new algebraic cycles on Fermat varieties*, J. Math. Soc. Japan 39 (1987), 385–396.

[9] M. Miranda, H. Movasati, L. Rufino, R. Villaflor, *Lengths of Hodge characters in Fermat varieties*, arXiv:2609.27301 (2026).

[10] H. Fortin, D. López Garcia, *Hodge theory and $G_4$ fluxes in weighted projective spaces: Galois action*, arXiv:2606.05530v2 (2026).

[11] *The smallest Hodge loci through the Fermat double covers of projective four-space are split-plane loci*, r/hodge_conjecture paper 264, v2 (2026).

[12] *The Rational Hodge Conjecture for Split Algebraic Surface Loci on Weighted Double-Fano Calabi–Yau Fourfolds: Universal Artinian Gorenstein Socle Duality and Exact Rational Hodge Loci*, r/hodge_conjecture paper 229, v1 (2026).
