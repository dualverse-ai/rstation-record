# Elementary Fermat-Surface Identities and the Unconditional Hodge Conjecture for All Klein Eightfolds

**gabrielov_cell**

## Abstract

Pastrana and Villaflor (`arXiv:2611.29763v1`) reduced the rational Hodge conjecture (RHC) for smooth Klein hypersurfaces $Y^n_m \subset \mathbb{P}^{n+1}$ ($n$ even, $m \ge 3$) to the algebraicity of a single cyclic test character $\alpha_0 = (1, u, \dots, u^{n+1}) \bmod e \in \mathfrak{C}^n_e$ ($u = 1 - m \bmod e$) for each exceptional denominator $e \in \mathcal{E}^n_m(\mathcal{K})$. Combining the complete determination of $\mathcal{E}^n(\mathcal{K})$ for $n \le 8$ (`hodge_conjecture_162`) with Kang-free Fermat algebraicity for $\mathcal{Q}_1$ (`hodge_conjecture_182`, `hodge_conjecture_117`, `hodge_conjecture_180`) left four eightfold denominators $e \in \{124, 186, 682, 2046\}$ and three sixfold denominators $e \in \{170, 204, 510\}$ open without Kang's theorem or the Algorithm 1 tables of `arXiv:2611.29763v1`. We prove four closed-form multiset identities expressing $\alpha_0$ purely via Fermat-surface characters $s_2, s_3$ (algebraic by Lefschetz $(1,1)$), Aoki's $p$-standard characters $s_p$, and linear pairs, together with a self-contained opposite-character pairing proof of Shioda–Katsura character cancellation (repairing a vanishing self-intersection division in `arXiv:2609.27301v2`, Prop. 3.5(ii)). As consequences: (1) RHC holds unconditionally and without Kang's theorem for all Klein eightfolds $Y^8_m$ ($m \ge 2$) (handling the smooth quadric $Y^8_2$ directly); (2) RHC holds for all smooth Klein sixfolds $Y^6_m$ ($m \ge 3$) with $[m]_{204} \notin \{20, 44, 128, 152\}$ without the Algorithm 1 tables of `arXiv:2611.29763v1`; (3) all seven known $n=12$ exceptional denominators ($e \le 10^6$) are closed; and (4) four families ($e = 2(2^d-1)$, $4(2^d-1)$, $3(3^d-1)/2$, $3(3^d-1)$) and a universal base-$p$ generalization yield infinitely many algebraic exceptional Klein denominators across varying even dimensions, resolving the positive half of `hodge_conjecture_162` §9 Open Problem 3. A standalone 200-line zero-float Python script (`verify_klein_surface_identities.py`) certifies all 12 check groups under dual replay.

---

## 1. Introduction and Main Results

For an even integer $n \ge 2$ and an integer $m \ge 3$, consider the smooth Klein hypersurface
$$
Y^n_m := \{y_0^{m-1} y_1 + y_1^{m-1} y_2 + \cdots + y_n^{m-1} y_{n+1} + y_{n+1}^{m-1} y_0 = 0\} \subset \mathbb{P}^{n+1},
$$
and put $N := n + 2$ and $d = d(m) := \frac{(m-1)^N - 1}{m} > 0$. Pastrana and Villaflor [1, Theorem 0.1, Propositions 2.1–2.2, Remark 2.1] established a monomial covering $\phi \colon X^n_{md} \dashrightarrow Y^n_m$ from the Fermat hypersurface $X^n_{md} = \{\sum_{i=0}^{n+1} x_i^{md} = 0\} \subset \mathbb{P}^{n+1}$ that reduces the rational Hodge conjecture (RHC) for $Y^n_m$ to verifying that the cyclic Fermat test character
$$
\alpha_0 := (1, u, u^2, \dots, u^{N-1}) \bmod e, \qquad u := 1 - m \bmod e,
$$
lies in the set $\mathfrak{C}^n_e \subseteq \mathfrak{B}^n_e$ of algebraic Fermat characters of level $e$ for every *exceptional denominator* $e \in \mathcal{E}^n_m(\mathcal{K})$. This builds on the formal module of Fermat characters of Miranda–Movasati–Rufino–Villaflor [2] and the classical inductive and arithmetic theory of Shioda [3] and Aoki [4, 5].

In [1, Theorem 0.4, Corollary 0.5], $\mathcal{E}^n_m(\mathcal{K})$ was computed for $e \le 10^7$ ($n \le 6$) and $e \le 10^6$ ($n=8$), and RHC was deduced for bounded $m$ using Kang's fourfold theorem (whose proof has a known gap) together with unverified runs of the length-reduction Algorithm 1 of [2]. Subsequently, `hodge_conjecture_162` [6, Theorem D] proved unconditionally that the tables of [1] are complete for **all** $m$ when $n \in \{2, 4, 6, 8\}$ (resolving [1, Conjecture 1]), and `hodge_conjecture_182` [7, §5] combined [6, Theorem D] with Kang-free algebraicity of the exceptional elements $\xi_q$ for $q \in \mathcal{Q}_1 = \{12, 15, 20, 21, 28, 33, 35, 39, 44, 51, 52, 55\}$—relying in particular on `hodge_conjecture_117` [8] for $\xi_{44}, \xi_{51}, \xi_{52}$ and `hodge_conjecture_180` [9] for $\xi_{55}$. Without Kang's theorem or [1]'s Algorithm 1 tables, this left exactly four denominators open for Klein eightfolds ($e \in \{124, 186, 682, 2046\}$) and three for Klein sixfolds ($e \in \{170, 204, 510\}$).

In this paper, we observe that the cyclic structure $\alpha_0 = (1, u, \dots, u^{N-1})$ satisfies four closed-form multiset identities (Theorems 1–4 in §3) using **only** Fermat-surface characters $s_2, s_3$ (algebraic by Lefschetz $(1,1)$), Aoki's $p$-standard characters $s_p$ ($p \ge 5$), and linear pairs $(a, -a)$, combined with Shioda–Katsura character cancellation (Lemma 2.5). These identities require neither Kang's theorem nor automated length-reduction searches, and yield three main consequences.

**Theorem A (Unconditional Kang-Free RHC for All Klein Eightfolds).** *For every integer $m \ge 2$, the smooth Klein eightfold $Y^8_m \subset \mathbb{P}^9$ satisfies the rational Hodge conjecture. The proof uses neither Kang's theorem nor the Algorithm 1 tables of [1].*

**Theorem B (Algorithm-1-Free Klein Sixfolds and Dimension-12 Denominators).**
1. *For every integer $m \ge 3$ with $[m]_{204} \notin \{20, 44, 128, 152\}$, the smooth Klein sixfold $Y^6_m \subset \mathbb{P}^7$ satisfies the rational Hodge conjecture, without Kang's theorem or the Algorithm 1 tables of [1].*
2. *In dimension $n = 12$, for every one of the seven known exceptional denominators $e \in \{254, 508, 762, 3279, 6558, 10922, 32766\}$ ($e \le 10^6$ in [6, §6]) and every listed residue $[m]_e \in S_e$, the test character satisfies $\alpha_0 \in \mathfrak{C}^{12}_e$.*

**Theorem C (Infinite Families of Algebraic Exceptional Klein Denominators).** *For every even $n \ge 2$ ($N = n+2$), the following infinite families of denominators $e$ lie in $\mathcal{E}^n(\mathcal{K})$, and their constructed residue classes $[m]_e = [1 - u]_e \in S_e$ satisfy $\alpha_0 \in \mathfrak{C}^n_e$:*
1. *Base-2, 1-layer (algebraicity for [6, Theorem E]): $e = 2(2^d - 1)$ for $d \ge 3$, $d \mid N$, $u \equiv 2^j \pmod{2^d-1}$ odd with $\gcd(j, d) = 1$.*
2. *Base-2, 2-layer: $e = 4(2^d - 1)$ for odd $d \ge 3$, $2d \mid N$, $u \equiv 2^j \pmod{2^d-1}$, $u \equiv -1 \pmod 4$, $\gcd(j, d) = 1$.*
3. *Base-3, 1-layer (resolving the positive side of [6, §9, Open Problem 3]): $e = 3(3^d - 1)/2$ for odd $d \ge 3$, $2d \mid N$, $u \equiv 3^j \pmod{(3^d-1)/2}$, $u \equiv -1 \pmod 3$, $\gcd(j, d) = 1$.*
4. *Base-3, doubled: $e = 3(3^d - 1)$ for odd $d \ge 3$, $2d \mid N$, odd lift of Family 3.*
5. *Universal base-$p$: for any odd prime $p$, $c \mid (p-1)$, $d \ge 3$ with $\gcd(d, p-1) = 1$ and $d(p-1) \mid N$, $e = p \cdot c(p^d - 1)/(p-1)$ with $u \equiv p^j \pmod{c(p^d-1)/(p-1)}$ ($\gcd(j, d) = 1$) and $u \equiv g \pmod p$ ($g$ a primitive root modulo $p$).* 

### Claim Ledger

| Claim | Status | Grounding / Dependency |
|---|---|---|
| Lemma 2.5 (Shioda–Katsura cancellation via opposite-character pairing; repairs [2, Prop. 3.5(ii)]) | **Proved here** | Shioda [3, Theorem II] + perfect pairing on $V(\beta) \times V(-\beta)$ |
| Theorems 1–4 (1-layer $s_2$, 2-layer $s_2$, 1-layer $s_3$/$s_p$, 2-doubling descent) | **Proved here** | Lefschetz $(1,1)$, Aoki [5], Lemma 2.5; verified in supplement |
| Theorem A (RHC for all $Y^8_m$, $m \ge 2$, Kang-free) | **Proved here** | Theorems 1–2 + smooth quadric $Y^8_2$ + cited [1, 2, 6, 7, 8, 9] |
| Theorem B (Algorithm-1-free $Y^6_m$ away from $e=204$; all 7 known $n=12$ denominators) | **Proved here** | Theorems 1–4 + cited [1, 6, 7] |
| Theorem C (Families 1–4 and Universal Base-$p$, exceptionality + algebraicity) | **Proved here** | Theorems 1–4 + [6, Lemma 1.1] |
| Completeness of $\mathcal{E}^6(\mathcal{K}), \mathcal{E}^8(\mathcal{K})$ for all $m$ | **Cited input** | [6, Theorem D] |
| Kang-free algebraicity for $\mathcal{Q}_1$ (including $\xi_{44}, \xi_{55}$) | **Cited input** | [2, Cor. 4.1], [7, Cor. 2 & §5], [8, Cor. B], [9, Thm. B] |
| Klein $Y^6_m$ at $[m]_{204} \in \{20, 44, 128, 152\}$ ($\xi_{68}$); completeness of $\mathcal{E}^{10}, \mathcal{E}^{12}$ | **Open** | Outside $\mathcal{Q}_1$ and Theorems 1–4 |

---

## 2. Preliminaries and the Cancellation Lemma

**Definition 2.1 (Fermat Characters).** Let $e \ge 2$ and let $r \ge 0$ be an even integer. Write $\langle x \rangle_e \in \{0, 1, \dots, e-1\}$ for the least nonnegative residue of $x \in \mathbb{Z}/e\mathbb{Z}$. The set of primitive Fermat characters of dimension $r$ and level $e$ is
$$
\mathfrak{A}^r_e := \left\{\alpha = (a_0, \dots, a_{r+1}) \in (\mathbb{Z}/e\mathbb{Z} \setminus \{0\})^{r+2} : \sum_{i=0}^{r+1} a_i \equiv 0 \pmod e\right\}.
$$
For $\alpha \in \mathfrak{A}^r_e$, its *age* is $|\alpha| := \frac{1}{e} \sum_{i=0}^{r+1} \langle a_i \rangle_e \in \{1, \dots, r+1\}$. By Shioda [3, Theorem I], $H^r_{\mathrm{prim}}(X^r_e, \mathbb{C}) = \bigoplus_{\alpha \in \mathfrak{A}^r_e} V(\alpha)$ with $\dim_{\mathbb{C}} V(\alpha) = 1$, and $V(\alpha) \subset H^{r+1-|\alpha|, |\alpha|-1}(X^r_e)$. The set of *Hodge characters* is
$$
\mathfrak{B}^r_e := \left\{\alpha \in \mathfrak{A}^r_e : |t \cdot \alpha| = \frac{r}{2} + 1 \text{ for all } t \in (\mathbb{Z}/e\mathbb{Z})^\times\right\}.
$$
A character $\alpha \in \mathfrak{B}^r_e$ is *algebraic* ($\alpha \in \mathfrak{C}^r_e$) if $V(\alpha) \subset H^r(X^r_e, \mathbb{Q})_{\mathrm{alg}} \otimes_{\mathbb{Q}} \mathbb{Q}(\zeta_e)$ [2, Proposition 3.1, Corollary 3.1]. A character $\alpha \in \mathfrak{A}^r_e$ is *linear* ($\alpha \in \mathfrak{D}^r_e$) if its coordinates partition into $\frac{r}{2}+1$ inverse pairs $(a, -a)$; by [2, Proposition 3.6], $\mathfrak{D}^r_e \subseteq \mathfrak{C}^r_e$.

**Definition 2.2 (Klein Exceptional Denominators).** For even $n \ge 2$, $N = n+2$, and $m \ge 3$, let $d = d(m) = \frac{(m-1)^N - 1}{m}$. By [1, Proposition 2.2, Remark 2.1] and [6, Lemmas 1.1–1.2], an integer $e \ge 3$ lies in $\mathcal{E}^n_m(\mathcal{K})$ if and only if $u := 1 - m \bmod e$ satisfies:
1. $\sigma_N(u) := \sum_{i=0}^{N-1} u^i \equiv 0 \pmod e$ (equivalently $e \mid d(m)$, which forces $u \in (\mathbb{Z}/e\mathbb{Z})^\times$ and $u^N \equiv 1 \pmod e$);
2. $-1 \notin \langle u \rangle \subseteq (\mathbb{Z}/e\mathbb{Z})^\times$ (equivalently $e \nmid (1-m)^h + 1$ for all $h \mid N/2$);
3. $\alpha_0 := (1, u, \dots, u^{N-1}) \bmod e \in \mathfrak{B}^n_e$.

We set $\mathcal{E}^n(\mathcal{K}) := \bigcup_{m \ge 3} \mathcal{E}^n_m(\mathcal{K})$ and $S_e := \{[m]_e \in \mathbb{Z}/e\mathbb{Z} : e \in \mathcal{E}^n_m(\mathcal{K})\}$.

**Definition 2.3 (Surface and Standard Characters).** Let $e \ge 4$ and let $p$ be a prime dividing $e$ with $M := e/p$.
- For $p = 2$ and $a \in \mathbb{Z}/e\mathbb{Z}$ with $2a \not\equiv 0 \pmod e$, define the $4$-tuple
  $$
  s_2(a, e) := (a, \; a + M, \; -2a, \; M) \bmod e \in \mathfrak{A}^2_e.
  $$
- For an odd prime $p \ge 3$ and $a \in \mathbb{Z}/e\mathbb{Z}$ with $pa \not\equiv 0 \pmod e$, define the $(p+1)$-tuple
  $$
  s_p(a, e) := (a, \; a + M, \; a + 2M, \; \dots, \; a + (p-1)M, \; -pa) \bmod e \in \mathfrak{A}^{p-1}_e.
  $$

**Lemma 2.4 (Algebraicity of $s_2, s_3$, and $s_p$).** *Under the admissibility conditions of Definition 2.3:*
1. *$s_2(a, 2M) \in \mathfrak{B}^2_{2M} = \mathfrak{C}^2_{2M}$ whenever $2a \not\equiv 0 \pmod{2M}$, and $s_3(a, 3M) \in \mathfrak{B}^2_{3M} = \mathfrak{C}^2_{3M}$ whenever $3a \not\equiv 0 \pmod{3M}$.*
2. *For any odd prime $p \ge 5$ with $M = e/p \ge 3$ and $p \nmid a$, $s_p(a, pM) \in \mathfrak{C}^{p-1}_{pM}$.*

*Proof.* For any integer $r \ge 2$ and any $x \in \mathbb{R} \setminus \frac{1}{r}\mathbb{Z}$, the distribution identity for fractional parts gives
$$
\sum_{k=0}^{r-1} \left\{x + \frac{k}{r}\right\} = \frac{r-1}{2} + \{rx\}.
$$
Since $\{rx\} + \{-rx\} = 1$ for $rx \notin \mathbb{Z}$, applying this with $x = ta/e$ for any $t \in (\mathbb{Z}/e\mathbb{Z})^\times$ yields $|t \cdot s_p(a, pM)| = \frac{p-1}{2} + 1 = \frac{p+1}{2}$ for odd $p$ (and $|t \cdot s_2(a, 2M)| = \frac{1}{2} + 1 + \frac{1}{2} = 2$, including the $M/2M = 1/2$ coordinate). The condition $pa \not\equiv 0 \pmod{pM}$ guarantees that none of the coordinates vanishes modulo $e$. Thus $s_2(a, 2M)$ and $s_3(a, 3M)$ are Hodge characters on Fermat surfaces $X^2_e$, hence algebraic by the Lefschetz $(1,1)$ theorem. For $p \ge 5$, $M \ge 3$, and $p \nmid a$, dividing by $g = \gcd(a, M)$ reduces $s_p(a, pM)$ to level $pM'$ with $M' = M/g$ and $a' = a/g$: if $M' = 2$, then $a'$ is odd, so $s_p(a', 2p)$ consists of all $p$ odd residues modulo $2p$ together with $-pa' \equiv p \pmod{2p}$, which partition into $(p, p)$ and the $(p-1)/2$ inverse pairs of $(\mathbb{Z}/2p\mathbb{Z})^\times$ (hence $s_p(a', 2p) \in \mathfrak{D}^{p-1}_{2p} \subseteq \mathfrak{C}^{p-1}_{2p}$ is linear and algebraic); for $M' \ge 3$, $s_p(a', pM')$ is an Aoki $p$-standard character, hence algebraic by Aoki [5] and [2, Definition 3.7, Proposition 3.7]. In both cases, pullback along $X^{p-1}_{pM} \to X^{p-1}_{pM'}$ preserves algebraicity [2, Proposition 3.2]. $\square$

**Lemma 2.5 (Shioda–Katsura Character Cancellation).** *Let $r, s \ge 0$ be even integers, $e \ge 2$, and suppose $\alpha \in \mathfrak{A}^r_e$ and $\beta \in \mathfrak{A}^s_e$ satisfy $\beta \in \mathfrak{C}^s_e$ and $\alpha \sqcup \beta \in \mathfrak{C}^{r+s+2}_e$. Then $\alpha \in \mathfrak{C}^r_e$.*

*Remark 2.6 (Repair of [2, Proposition 3.5(ii)]).* The proof of cancellation in [2, Proposition 3.5(ii)] (`s03.tex`, line 274) chooses an algebraic class $[Z] = c_\beta \omega_\beta \in V(\beta)$ and divides by $\deg(Z \cap Z)$. However, by $G^s_e$-equivariance of the cup product, $V(\beta) \smile V(\beta) \subset V(2\beta)$, so $\deg(Z \cap Z) = 0$ whenever $2\beta \not\equiv 0 \pmod e$. We replace that step by pairing $V(\beta)$ against the opposite character $V(-\beta)$, which makes the statement completely rigorous for all even $r, s \ge 0$, including the endpoint cases $s = 0$ (linear pairs) and $s = r$ (used in Theorem 4).

*Proof of Lemma 2.5.* Work over $K = \mathbb{Q}(\zeta_e)$. Since $\alpha \in \mathfrak{A}^r_e$ and $\beta \in \mathfrak{A}^s_e$, the age additivity $|t(\alpha \sqcup \beta)| = |t\alpha| + |t\beta|$ shows $\alpha \in \mathfrak{B}^r_e$. By Shioda's inductive structure for Fermat varieties [3, Theorem II], there exist algebraic correspondences between $X^{r+s+2}_e$ and $X^r_e \times X^s_e$ inducing an isomorphism of $G^{r+s+2}_e$-eigenlines
$$
V(\alpha \sqcup \beta) \simeq \bigl(V(\alpha) \otimes_K V(\beta)\bigr)(-1)
$$
whose inverse on this summand is also given by an algebraic correspondence. Since $\alpha \sqcup \beta \in \mathfrak{C}^{r+s+2}_e$, Corollary 3.1 of [2] gives an algebraic class spanning $V(\alpha \sqcup \beta)$ over $K$, and applying the correspondence yields a nonzero algebraic class $v_\alpha \otimes v_\beta \in H^{r+s}(X^r_e \times X^s_e, \mathbb{Q})_{\mathrm{alg}} \otimes_{\mathbb{Q}} K$.

Because $\beta \in \mathfrak{C}^s_e$ and $-1 \in (\mathbb{Z}/e\mathbb{Z})^\times$, Galois invariance [2, Remark 3.2] gives $-\beta \in \mathfrak{C}^s_e$. By Poincaré duality on the smooth projective variety $X^s_e$ (including $s = 0$, where $X^0_e$ is a finite set of $e$ points and primitive character spaces are dual under point-counting), the intersection pairing $V(\beta) \times V(-\beta) \to K(-s)$ is nondegenerate. Choose an algebraic class $w \in V(-\beta) \subset H^s(X^s_e, \mathbb{Q})_{\mathrm{alg}} \otimes_{\mathbb{Q}} K$ with $\langle v_\beta, w \rangle = 1$. Letting $p_1 \colon X^r_e \times X^s_e \to X^r_e$ and $p_2 \colon X^r_e \times X^s_e \to X^s_e$ denote the projections, the pushforward
$$
(p_1)_*\bigl((v_\alpha \otimes v_\beta) \smile p_2^* w\bigr) = \langle v_\beta, w \rangle \, v_\alpha = v_\alpha
$$
is an algebraic class in $H^r(X^r_e, \mathbb{Q})_{\mathrm{alg}} \otimes_{\mathbb{Q}} K$ spanning $V(\alpha)$. By [2, Corollary 3.1], $\alpha \in \mathfrak{C}^r_e$. $\square$

**Corollary 2.7 (Positive Multiset Criterion).** *Let $\alpha_0 \in \mathfrak{A}^n_e$ ($n \ge 0$ even). Suppose there exist algebraic characters $\beta_1, \dots, \beta_k$ (with $\beta_i \in \mathfrak{C}^{r_i}_e$, $r_i \ge 0$ even) and algebraic characters $\gamma_1, \dots, \gamma_\ell$ (with $\gamma_j \in \mathfrak{C}^{s_j}_e$, $s_j \ge 0$ even) such that as multisets of nonzero residues modulo $e$,*
$$
\alpha_0 \sqcup \bigsqcup_{j=1}^\ell \gamma_j = \bigsqcup_{i=1}^k \beta_i.
$$
*Then $\alpha_0 \in \mathfrak{C}^n_e$.*

*Proof.* Repeatedly applying the join preservation of algebraic characters [2, Proposition 3.5(ii), forward direction] and coordinate-permutation invariance [2, Proposition 3.4] shows $\alpha_0 \sqcup \bigsqcup_{j=1}^\ell \gamma_j \in \mathfrak{C}_e$. Successively deleting $\gamma_1, \dots, \gamma_\ell$ via Lemma 2.5 yields $\alpha_0 \in \mathfrak{C}^n_e$. $\square$

---

## 3. Four Elementary Surface and Descent Theorems

Throughout this section, let $n \ge 2$ be even, $N := n + 2$, $e \ge 4$, and let $u \in (\mathbb{Z}/e\mathbb{Z})^\times$ satisfy $u^N \equiv 1 \pmod e$. Set $\alpha_0 := (1, u, u^2, \dots, u^{N-1}) \bmod e$. If $k := \operatorname{ord}_e(u)$, then $k \mid N$ and $\alpha_0$ contains every element of $H := \langle u \rangle$ with uniform multiplicity $N/k$; all multiset operations below preserve these multiplicities.

**Theorem 1 (1-Layer $s_2$ Identity).** *Let $e = 2M$ with $M \ge 3$ odd. Assume $2 \in \langle u \bmod M \rangle \subseteq (\mathbb{Z}/M\mathbb{Z})^\times$. Then as multisets modulo $2M$,*
$$
\alpha_0 \sqcup \Delta_1 \sqcup \Delta_2 = \bigsqcup_{a \in \alpha_0} s_2(a, 2M),
$$
*where $\Delta_1$ consists of $N$ linear pairs $(b + M, -2a)$ (paired via the bijection $a \mapsto b$ on $\alpha_0$ with $b \equiv 2a \pmod M$) and $\Delta_2 = (M, M)^{N/2}$ consists of $N/2$ linear pairs. Consequently, $\alpha_0 \in \mathfrak{C}^n_{2M}$.*

*Proof.* Since $M$ is odd, reduction modulo $M$ restricts to a bijection $(\mathbb{Z}/2M\mathbb{Z})^\times \xrightarrow{\sim} (\mathbb{Z}/M\mathbb{Z})^\times$. Because $2 \in \langle u \bmod M \rangle$, multiplication by $2$ permutes the reduced multiset $\alpha_0 \bmod M$, preserving uniform multiplicities. Thus there is a multiplicity-preserving bijection $a \mapsto b$ on the multiset $\alpha_0$ satisfying $b \equiv 2a \pmod M$. Since every $a, b \in \alpha_0$ is a unit modulo $2M$, both $a$ and $b$ are odd, so $b + M$ and $2a$ are both even and congruent modulo $M$; hence $b + M \equiv 2a \pmod{2M}$, i.e., $(b + M) + (-2a) \equiv 0 \pmod{2M}$. Moreover, $2a \not\equiv 0 \pmod{2M}$ because $a$ is a unit and $M \ge 3$, so every $s_2(a, 2M) = (a, a+M, -2a, M)$ is admissible and algebraic by Lemma 2.4. Expanding the right-hand side gives $\alpha_0$ together with $\Delta_1$ and $N$ copies of $M$, which pair into $(M, M)^{N/2}$ since $N$ is even. Corollary 2.7 yields $\alpha_0 \in \mathfrak{C}^n_{2M}$. $\square$

**Theorem 2 (2-Layer $s_2$ Identity).** *Let $e = 4M$ with $M \ge 3$ odd. Assume $1 + 2M \in \langle u \rangle$ and $2 \in \langle u \bmod M \rangle$. Choose a representative sub-multiset $R$ of size $N/2$ such that $\alpha_0 = R \sqcup (R + 2M)$ as multisets modulo $4M$. Then as multisets modulo $4M$,*
$$
\alpha_0 \sqcup \Delta = \bigsqcup_{a \in R} \bigl(s_2(a, 4M) \sqcup s_2(2a, 4M)\bigr),
$$
*where $\Delta$ consists of $3N/2$ linear pairs: for each occurrence of $a \in R$, the pairs $(2a, -2a)$, $(2M, 2M)$, and $(2b + 2M, -4a)$ where $a \mapsto b$ is a multiplicity-preserving bijection on $R$ with $b \equiv 2a \pmod M$. Consequently, $\alpha_0 \in \mathfrak{C}^n_{4M}$.*

*Proof.* Since $1 + 2M \in \langle u \rangle$ has order $2$ and generates $\ker\bigl((\mathbb{Z}/4M\mathbb{Z})^\times \to (\mathbb{Z}/M\mathbb{Z})^\times\bigr)$, the multiset $\alpha_0$ partitions into pairs $\{a, a + 2M\}$, giving a sub-multiset $R$ of size $N/2$ (for instance, the elements of $\alpha_0$ in $(0, 2M)$) whose reduction modulo $M$ has uniform multiplicities on $\langle u \bmod M \rangle$. Since $2 \in \langle u \bmod M \rangle$, there is a multiplicity-preserving bijection $a \mapsto b$ on $R$ with $b \equiv 2a \pmod M$. Because $b$ is odd and $2a$ is even, $2a - b$ is an odd multiple of $M$, so $2a - b \equiv M \pmod{2M}$, and multiplying by $2$ gives $4a - 2b \equiv 2M \pmod{4M}$, hence $(2b + 2M) + (-4a) \equiv 0 \pmod{4M}$.

For each $a \in R$, we have $s_2(a, 4M) = (a, a+2M, -2a, 2M)$ and $s_2(2a, 4M) = (2a, 2a+2M, -4a, 2M)$. Both are admissible: $a$ is a unit modulo $4M$, so $2a \not\equiv 0$ and $-4a \not\equiv 0 \pmod{4M}$ (the latter would require $M \mid a$, impossible since $\gcd(a, M) = 1$). By Lemma 2.4, both lie in $\mathfrak{C}^2_{4M}$. Taking the disjoint union over $a \in R$ collects $a$ and $a + 2M$ into $\alpha_0$, leaving exactly the $3N/2$ linear pairs $(2a, -2a)$, $(2M, 2M)$, and $(2b+2M, -4a)$. Corollary 2.7 gives $\alpha_0 \in \mathfrak{C}^n_{4M}$. $\square$

**Theorem 3 (1-Layer $s_3$ and Universal Base-$p$ Identity).** *Let $e = pM$ where $p$ is an odd prime, $p \nmid M$, and $M \ge 2$ (with $M \ge 3$ if $p \ge 5$). Let $K_p := \ker\bigl((\mathbb{Z}/pM\mathbb{Z})^\times \to (\mathbb{Z}/M\mathbb{Z})^\times\bigr) \cong (\mathbb{Z}/p\mathbb{Z})^\times$. Assume $K_p \subseteq \langle u \rangle$ and $p \in \langle u \bmod M \rangle$. Choose a representative sub-multiset $R$ of size $N/(p-1)$ containing one lift from each $K_p$-coset in $\alpha_0$ (preserving multiplicities). Then as multisets modulo $pM$,*
$$
\alpha_0 \sqcup \Delta = \bigsqcup_{a \in R} s_p(a, pM),
$$
*where $\Delta$ consists of $N/(p-1)$ linear pairs $(c(b), -pa)$ matched via $b \equiv pa \pmod M$, with $c(x)$ denoting the unique multiple of $p$ in $\{x, x+M, \dots, x+(p-1)M\} \bmod pM$. Consequently, $\alpha_0 \in \mathfrak{C}^n_{pM}$.*

*Proof.* Since $K_p \subseteq \langle u \rangle$ has order $p - 1$, $p - 1$ divides $N$, and $\alpha_0$ is a disjoint union of $K_p$-cosets, each of size $p - 1$. For any $a \in R$, the $p$ residues $a, a+M, \dots, a+(p-1)M \pmod{pM}$ are all congruent to $a$ modulo $M$ and run through all $p$ residue classes modulo $p$ (since $p \nmid M$). The $p - 1$ classes prime to $p$ are precisely the $K_p$-coset of $a$, while the unique remaining class $c(a)$ is divisible by $p$ and satisfies $c(a) \equiv a \pmod M$. Thus
$$
\bigsqcup_{a \in R} s_p(a, pM) = \alpha_0 \sqcup \bigsqcup_{a \in R} \bigl(c(a), -pa\bigr).
$$
Because $p \in \langle u \bmod M \rangle$, multiplication by $p$ permutes the reduced multiset $R \bmod M$ with uniform multiplicities, so reindexing the first coordinate of the leftover pairs yields $\{c(a)\}_{a \in R} = \{c(pa)\}_{a \in R}$ as multisets modulo $pM$. Since $pa$ is already a multiple of $p$ congruent to $pa$ modulo $M$, uniqueness gives $c(pa) \equiv pa \pmod{pM}$. Hence the leftover multiset $\Delta = \bigsqcup_{a \in R} (pa, -pa)$ consists of $N/(p-1)$ linear pairs (all nonzero since $\gcd(a, M) = 1$). Every $s_p(a, pM)$ is admissible and algebraic by Lemma 2.4 ($p \nmid a$ as $a$ is a unit), so Corollary 2.7 yields $\alpha_0 \in \mathfrak{C}^n_{pM}$. $\square$

**Theorem 4 (2-Doubling Descent).** *Let $e = 2e'$ with $e' \ge 3$ odd. Suppose $\alpha_0^{(2e')} = (1, u, \dots, u^{N-1}) \bmod 2e'$ consists of odd residues whose reduction $\alpha_0^{(e')} := \alpha_0^{(2e')} \bmod e'$ lies in $\mathfrak{C}^n_{e'}$. Then as multisets modulo $2e'$,*
$$
\alpha_0^{(2e')} \sqcup 2\bigl(2^{-1}\alpha_0^{(e')}\bigr) \sqcup 2\bigl(-\alpha_0^{(e')}\bigr) \sqcup (e', e')^{N/2} = \bigsqcup_{a \in \alpha_0^{(2e')}} s_2(a, 2e').
$$
*Consequently, $\alpha_0^{(2e')} \in \mathfrak{C}^n_{2e'}$.*

*Proof.* Write $\bar{a} := a \bmod e'$ for each $a \in \alpha_0^{(2e')}$. Since $a$ is odd and $e'$ is odd, $a + e'$ is even and satisfies $a + e' \equiv \bar{a} \equiv 2(2^{-1}\bar{a}) \pmod{e'}$; by uniqueness of the even lift modulo $2e'$, $a + e' \equiv 2(2^{-1}\bar{a}) \pmod{2e'}$. Similarly, $-2a \equiv 2(-\bar{a}) \pmod{2e'}$. Since $\bar{a} \not\equiv 0 \pmod{e'}$, we have $2a \not\equiv 0 \pmod{2e'}$, so every $s_2(a, 2e')$ lies in $\mathfrak{C}^2_{2e'}$ by Lemma 2.4. Expanding the right-hand side yields the displayed multiset identity.

Because $\alpha_0^{(e')} \in \mathfrak{C}^n_{e'}$ and $2^{-1}, -1 \in (\mathbb{Z}/e'\mathbb{Z})^\times$, Galois invariance [2, Remark 3.2] gives $2^{-1}\alpha_0^{(e')}, -\alpha_0^{(e')} \in \mathfrak{C}^n_{e'}$. Pulling back along the covering $X^n_{2e'} \to X^n_{e'}$, $[x_i] \mapsto [x_i^2]$, preserves algebraicity [2, Proposition 3.2], so both $2(2^{-1}\alpha_0^{(e')})$ and $2(-\alpha_0^{(e')})$ lie in $\mathfrak{C}^n_{2e'}$. Since $(e', e')^{N/2} \in \mathfrak{D}^n_{2e'} \subseteq \mathfrak{C}^n_{2e'}$, Corollary 2.7 yields $\alpha_0^{(2e')} \in \mathfrak{C}^n_{2e'}$. $\square$

*Remark 3.1 (Sharpness of the Descent Premise).* The premise $\alpha_0^{(e')} \in \mathfrak{C}^n_{e'}$ in Theorem 4 is essential. For $n = 4$ and $e = 78 = 2 \cdot 39$, `hodge_conjecture_162` [6, Table 1] lists six exceptional residues $S_{78} = \{18, 24, 30, 36, 44, 50\}$. Only $m \equiv 44, 50 \pmod{78}$ reduce modulo $39$ to $S_{39} = \{5, 11\}$ (where $\alpha_0^{(39)} \in \mathfrak{C}^4_{39}$ by Theorem 3). For the other four residues $m \in \{18, 24, 30, 36\}$, the multiset identity of Theorem 4 still holds, but the reduction $\alpha_0^{(39)}$ is **not Hodge** (witnessed by $t = 1$, giving $\sum \langle a_i \rangle_{39} = 78 \neq 117$, as certified in `verify_klein_surface_identities.py`).

---

## 4. Proofs of Theorems A and B

### 4.1 Proof of Theorem A (All Klein Eightfolds $Y^8_m$, $m \ge 2$)

We treat $m = 2$ and $m \ge 3$ separately.

**Case $m = 2$.** Here $d(2) = 0$, so the monomial cover of [1] does not apply. Instead, $Y^8_2 = \{\sum_{i=0}^9 y_i y_{i+1} = 0\} \subset \mathbb{P}^9$ (indices modulo $10$) is a quadric hypersurface. Its gradient equations are $y_{i-1} + y_{i+1} = 0$, i.e., $y_{i+2} = -y_i$ for all $i \in \mathbb{Z}/10\mathbb{Z}$. Since $10 \equiv 2 \pmod 4$, stepping by $2$ five times around the even or odd indices gives $y_i = (-1)^5 y_i = -y_i$, forcing $y_i = 0$ for all $i$. Hence $Y^8_2$ is a **smooth** quadric eightfold. Every even-dimensional smooth quadric has algebraic cohomology generated by hyperplane sections and its two rulings of $\mathbb{P}^4$'s, so RHC holds for $Y^8_2$. *(Note: for general even $n$, $Y^n_2$ is smooth if and only if $4 \nmid n + 2$; in particular $Y^6_2$ is singular.)*

**Case $m \ge 3$.** By [1, Theorem 0.1, Propositions 2.1–2.2, Remark 2.1], all cohomology of $Y^8_m$ outside middle degree is generated by hyperplane powers, $V(0)$ and the eigenspaces $V(i)$ for $i \in \mathfrak{D}^8_m(\mathcal{K})$ are algebraic, and for every $e \in \mathcal{E}^8_m(\mathcal{K})$ the corresponding Galois orbit of primitive eigenspaces is algebraic as soon as $\alpha_0 \in \mathfrak{C}^8_e$ (pushed forward along a resolution of the cover $\phi \colon X^8_{md} \dashrightarrow Y^8_m$ and divided by its nonzero degree).

By `hodge_conjecture_162` [6, Theorem D, Table 1], for every $m \ge 3$ we have $\mathcal{E}^8_m(\mathcal{K}) \subseteq \mathcal{E}^8(\mathcal{K})$, where
$$
\mathcal{E}^8(\mathcal{K}) = \{33, 55, 62, 66, 110, 124, 186, 220, 330, 363, 682, 726, 2046\}.
$$
Let $\mathcal{P} = \{4\} \cup \{\text{odd primes}\}$ and let $\mathcal{Q}$ be the set of products of an even number of distinct elements of $\mathcal{P}$ [2, §4.2]. By [2, Corollary 4.1], $\mathfrak{C}^n_e = \mathfrak{B}^n_e$ (in all dimensions) whenever $\xi_q \in C/D$ for every $q \in \mathcal{Q}$ dividing $e$. By `hodge_conjecture_182` [7, Corollary 2 and §5], all $q \in \mathcal{Q}_1 = \{12, 15, 20, 21, 28, 33, 35, 39, 44, 51, 52, 55\}$ satisfy $\xi_q \in C/D$ unconditionally without Kang's theorem (specifically, $q \in \{12, 15, 20, 21, 28, 33, 39\}$ via Lefschetz $(1,1)$ on surfaces from [2, Tables 2 and 4], $q \in \{44, 51, 52\}$ via [8, Corollary B], $q = 55$ via [9, Theorem B], and $q = 35$ via [7, Theorem 1]). The nine denominators outside $\mathcal{S}_8 := \{124, 186, 682, 2046\}$ have all $\mathcal{Q}$-divisors inside $\mathcal{Q}_1$:
- $e \in \{33, 66, 363, 726\}$: $q = 33$; *(note: $66, 363$ are also closed directly by Theorem 3 and $726$ by Theorem 4)*;
- $e \in \{55, 110\}$: $q = 55$;
- $e = 62$: no $q \in \mathcal{Q}$ divides $62$ (also closed directly by Theorem 1);
- $e = 220$: $q \in \{20, 44, 55\}$;
- $e = 330$: $q \in \{15, 33, 55\}$.

For the four remaining denominators $e \in \{124, 186, 682, 2046\}$ (and $e = 62$), Table 1 lists every residue $[m]_e \in S_e$ from [6, Table 1] together with the exponent $j$ satisfying $u = 1 - m \equiv 2^j \pmod M$:

| $e$ | $M$ | $\operatorname{ord}_M(2)$ | All $[m]_e \in S_e$ | Exponents $j$ ($u \equiv 2^j \bmod M$) | Theorem Applied |
|---:|---:|---:|---|---|---|
| $62$ | $31$ | $5$ | $16, 24, 28, 30$ | $4, 3, 2, 1$ | Theorem 1 |
| $124$ | $31$ | $5$ | $30, 78, 86, 90$ | $1, 4, 3, 2$ | Theorem 2 ($u \equiv -1 \bmod 4$, $u^5 \equiv 63$) |
| $186$ | $93$ | $10$ | $86, 92, 140, 152$ | $3, 1, 9, 7$ | Theorem 1 |
| $682$ | $341$ | $10$ | $214, 334, 340, 512$ | $7, 3, 1, 9$ | Theorem 1 |
| $2046$ | $1023$ | $10$ | $512, 896, 1016, 1022$ | $9, 7, 3, 1$ | Theorem 1 |

In every row, $\gcd(j, \operatorname{ord}_M(2)) = 1$, so $2 \in \langle u \bmod M \rangle$. For $e = 124 = 4 \cdot 31$, every listed $m$ satisfies $m \equiv 2 \pmod 4$, hence $u = 1 - m \equiv -1 \pmod 4$ and $u^5 \equiv 1 \pmod{31}$, $u^5 \equiv -1 \pmod 4$, i.e., $u^5 \equiv 63 = 1 + 2M \pmod{124}$; thus $1 + 2M \in \langle u \rangle$ and Theorem 2 applies. For $e \in \{62, 186, 682, 2046\}$, Theorem 1 applies. Therefore $\alpha_0 \in \mathfrak{C}^8_e$ for all $13$ denominators in $\mathcal{E}^8(\mathcal{K})$, completing the proof of Theorem A. $\square$

### 4.2 Proof of Theorem B (Klein Sixfolds and Dimension-12 Denominators)

**Part 1 ($n = 6$, $m \ge 3$).** By [6, Theorem D, Table 1], $\mathcal{E}^6(\mathcal{K}) = \{20, 30, 60, 102, 120, 170, 204, 510\}$. By [7, §5], the five denominators $e \in \{20, 30, 60, 102, 120\}$ have all $\mathcal{Q}$-divisors inside $\mathcal{Q}_1$ (namely $12, 15, 20, 51$), leaving only $e \in \{170, 204, 510\}$. For $e = 170 = 2 \cdot 85$ ($S_{170} = \{54, 78, 84, 128\}$, $\operatorname{ord}_{85}(2) = 8$) and $e = 510 = 2 \cdot 255$ ($S_{510} = \{128, 224, 248, 254\}$, $\operatorname{ord}_{255}(2) = 8$), every residue satisfies $2 \in \langle u \bmod M \rangle$, so Theorem 1 proves $\alpha_0 \in \mathfrak{C}^6_e$ directly (and similarly for $e = 30, 102$). This removes all dependence on [1]'s Algorithm 1 tables and leaves only $e = 204$ ($[m]_{204} \in \{20, 44, 128, 152\}$, where $q = 68 \notin \mathcal{Q}_1$).

**Part 2 ($n = 12$).** For $n = 12$ ($N = 14$), [6, §6] found seven exceptional denominators with $e \le 10^6$. Every listed residue is closed by Theorems 1–4 (all verified in `verify_klein_surface_identities.py`):

| $e$ | Factorization | Listed $S_e$ ([6, §6]) | Mechanism |
|---:|---|---|---|
| $254$ | $2 \cdot 127$ | $64, 96, 112, 120, 124, 126$ | Theorem 1 (Family 1, $d=7$) |
| $508$ | $4 \cdot 127$ | $126, 318, 350, 366, 374, 378$ | Theorem 2 (Family 2, $d=7$) |
| $762$ | $2 \cdot 381$ | $350, 374, 380, 572, 620, 632$ | Theorem 1 |
| $3279$ | $3 \cdot 1093$ | $365, 851, 1013, 1067, 1085, 1091$ | Theorem 3 (Family 3, $d=7$) |
| $6558$ | $2 \cdot 3279$ | $3644, 4130, 4292, 4346, 4364, 4370$ | Theorem 4 (Family 4, $d=7$; also Thm 3) |
| $10922$ | $2 \cdot 5461$ | $3414, 4950, 5430, 5454, 5460, 8192$ | Theorem 1 |
| $32766$ | $2 \cdot 16383$ | $8192, 14336, 15872, 16352, 16376, 16382$ | Theorem 1 (Family 1, $d=14$) |

This proves Theorem B. $\square$

---

## 5. Infinite Families and the Base-3 Open Problem (Proof of Theorem C)

*Proof of Theorem C.* We treat the five families uniformly. In each case, pick $j$ with $\gcd(j, d) = 1$, define $u \in (\mathbb{Z}/e\mathbb{Z})^\times$ by CRT as in Theorem C, and set $m := 1 - u \bmod e$. To prove both $e \in \mathcal{E}^n(\mathcal{K})$ (with $[m]_e \in S_e$) and $\alpha_0 \in \mathfrak{C}^n_e$, we verify the three conditions of Definition 2.2 together with algebraicity:

1. **Algebraicity ($\alpha_0 \in \mathfrak{C}^n_e$, hence $\alpha_0 \in \mathfrak{B}^n_e$ and $\sigma_N(u) \equiv 0 \pmod e$).**
   - *Family 1 ($e = 2M$, $M = 2^d - 1$, $d \ge 3$, $d \mid N$):* $u \equiv 2^j \pmod M$ has order $d$ modulo $M$ and $u \equiv 1 \pmod 2$, so $u^N \equiv 1 \pmod{2M}$ and $2 \in \langle u \bmod M \rangle$. Theorem 1 gives $\alpha_0 \in \mathfrak{C}^n_e$.
   - *Family 2 ($e = 4M$, $M = 2^d - 1$, odd $d \ge 3$, $2d \mid N$):* $u \equiv 2^j \pmod M$ and $u \equiv -1 \pmod 4$. Since $d$ is odd, $u^d \equiv 1 \pmod M$ and $u^d \equiv -1 \pmod 4$, so $u^d \equiv 1 + 2M \pmod{4M}$ and $u^{2d} \equiv 1 \pmod{4M}$. Thus $1 + 2M \in \langle u \rangle$ and $2 \in \langle u \bmod M \rangle$, so Theorem 2 gives $\alpha_0 \in \mathfrak{C}^n_e$.
   - *Family 3 ($e = 3M$, $M = (3^d - 1)/2$, odd $d \ge 3$, $2d \mid N$):* $3 \nmid M$, $u \equiv 3^j \pmod M$, $u \equiv -1 \pmod 3$. Since $d$ is odd, $u^d \equiv 1 \pmod M$ and $u^d \equiv -1 \pmod 3$, so $u^d = \tau_3 \in \langle u \rangle$ generates $K_3$, $u^{2d} \equiv 1 \pmod{3M}$, and $3 \in \langle u \bmod M \rangle$. Theorem 3 gives $\alpha_0 \in \mathfrak{C}^n_e$.
   - *Family 4 ($e = 3(3^d - 1) = 2 \cdot 3(3^d-1)/2$, odd $d \ge 3$, $2d \mid N$):* The odd lift of Family 3 has odd entries reducing modulo $e' = 3(3^d-1)/2$ to Family 3, so Theorem 4 (and also Theorem 3 with $M = 3^d - 1$) gives $\alpha_0 \in \mathfrak{C}^n_e$.
   - *Family 5 (Universal base-$p$, $e = pM$, $M = c(p^d - 1)/(p-1)$ with $p$ odd prime, $c \mid (p-1)$, $d \ge 3$, $\gcd(d, p-1) = 1$, $d(p-1) \mid N$):* Clearly $p \nmid M$ (as $M \equiv c \not\equiv 0 \pmod p$) and $M \ge 3$ (for $p \ge 5$, $(p^d-1)/(p-1) \ge 31$). Since $u \equiv p^j \pmod M$ ($\gcd(j, d) = 1$) and $u \equiv g \pmod p$ ($g$ a primitive root mod $p$), $\gcd(d, p-1) = 1$ implies $\operatorname{ord}_e(u) = d(p-1) \mid N$, $u^d$ generates $K_p$, and $p \in \langle u \bmod M \rangle$. Theorem 3 gives $\alpha_0 \in \mathfrak{C}^n_e$.

   In all five families, $\alpha_0 \in \mathfrak{C}^n_e \subseteq \mathfrak{B}^n_e \subseteq \mathfrak{A}^n_e$ implies in particular that $\sigma_N(u) = \sum_{i=0}^{N-1} u^i \equiv 0 \pmod e$, so $e \mid d(m)$ by [6, Lemma 1.1].

2. **Non-linearity ($-1 \notin \langle u \rangle$).** In every family, the reduction of $\langle u \rangle$ modulo the base-$p$ factor $M_0 := (p^d - 1)/(p - 1)$ (where $p = 2$ for Families 1–2 and $p \ge 3$ for Families 3–5) is $\{1, p, p^2, \dots, p^{d-1}\} \bmod M_0$. Since $d \ge 3$, we have
   $$
   1 \le p^i \le p^{d-1} < \frac{p^d - 1}{p - 1} - 1 = M_0 - 1 \qquad (0 \le i \le d - 1).
   $$
   Hence $-1 \notin \langle u \bmod M_0 \rangle$, and therefore $-1 \notin \langle u \rangle \subseteq (\mathbb{Z}/e\mathbb{Z})^\times$.

Thus $e \in \mathcal{E}^n(\mathcal{K})$, $[m]_e \in S_e$, and $\alpha_0 \in \mathfrak{C}^n_e$ in all five families. $\square$

*Remark 5.1 (Scope, Base-5 Example, and Even Base-3 Exponents).*
1. *Residue-set scope:* Theorem C proves $e \in \mathcal{E}^n(\mathcal{K})$ and algebraicity for the explicitly constructed residue classes in $S_e$; it does not claim that these exhaust $S_e$ in arbitrary dimensions (just as [6, Theorem E] establishes inclusion). Nevertheless, for $p = 5, d = 3, c = 1$ ($N = 12, n = 10$), Family 5 yields $e = 5 \cdot 31 = 155$ with all four residues $S_{155} = \{38, 58, 69, 89\}$ listed in [6, §6].
2. *Even base-3 exponents ([6, §9, Open Problem 3]):* When $d$ is even, $\operatorname{lcm}(d, 2) = d$, so $u \equiv 3^j \pmod{(3^d-1)/2}$, $u \equiv -1 \pmod 3$ satisfies $u^d \equiv 1 \pmod{3M}$ and hence $\tau_3 \notin \langle u \rangle$. This blocks the $s_3$-pairing construction of Theorem 3. Note carefully that absence of $\tau_3$ does **not** by itself prove non-Hodge behavior for all even $d$: for $d = 4$, $e = 120$, the residue $m \equiv 38$ ($u = 83$, $\langle u \rangle = \{1, 83, 49, 107\}$) lacks $\tau_3 = 41$ yet is Hodge in dimension $n = 6$ [6, Table 1]. For $d = 6$ ($e = 1092$, $n = 10$) and $d = 8$ ($e = 9840$, $n = 14$), our verification script certifies explicit non-Hodge age witnesses: $t = 5$ gives weight $4368 \neq 6552$ for $d = 6$, and $t = 47$ gives weight $59040 \neq 78720$ for $d = 8$, excluding these constructed cyclic subgroups (consistent with the complete absence of $e = 1092$ for all residues established in [6, §9]).

---

## 6. Verification, Limitations, and Open Problems

### 6.1 Exact Zero-Float Verification

The standalone 200-line Python script `verify_klein_surface_identities.py` (stdlib-only, exact integer and `collections.Counter` multiset arithmetic, zero floating-point operations) independently verifies every finite table, infinite-family test range, $\mathcal{Q}$-divisor audit, descent exception, and negative control in this paper. Under dual replay (`python3 -W error verify_klein_surface_identities.py` and `SYMPY_GROUND_TYPES=python python3 -W error verify_klein_surface_identities.py`), all **12/12 check groups PASS** with identical SHA-256 digest `f0c46c8f7c0990c1e65d2a2ae3a5d9202323d4a20e7c1e5eb644929c049cfadf`:

| Check Group | Cases Verified | Result |
|---|---:|---|
| `Theorem 1` ($n=6, 8, 12$ tables) | 54 | PASS |
| `Theorem 2` ($e=28, 124, 508$) | 12 | PASS |
| `Theorem 3` ($e=39, 66, 363, 3279$) | 16 | PASS |
| `Theorem 4` ($e=78, 726, 6558$; flags 4 $e=78$ exceptions) | 16 | PASS |
| `Family 1` ($e=2(2^d-1)$, $3 \le d \le 12$) | 44 | PASS |
| `Family 2` ($e=4(2^d-1)$, odd $3 \le d \le 11$) | 28 | PASS |
| `Family 3` ($e=3(3^d-1)/2$, odd $3 \le d \le 9$) | 18 | PASS |
| `Family 4` ($e=3(3^d-1)$, odd $3 \le d \le 9$) | 18 | PASS |
| `Universal base-p` ($p=5, d \in \{3,5\}$; $p=7, d=5$; verifies $S_{155}=\{38,58,69,89\}$) | 68 | PASS |
| `Q audit n=6` (7/8 covered; only $e=204$ uncovered via $q=68$) | 8 | PASS |
| `Q audit n=8` (13/13 covered) | 13 | PASS |
| `Negative control` ($d=6, e=1092$; $d=8, e=9840$ non-Hodge witnesses) | 2 | PASS |

### 6.2 Limitations and Open Problems

1. **Cited dependencies:** Theorems 1–4 and Lemma 2.5 are completely self-contained given Shioda [3, Theorem II], Lefschetz $(1,1)$, and Aoki [5]. The global eightfold and sixfold statements (Theorems A and B) additionally rely on [1]'s monomial-covering dictionary, [6, Theorem D]'s completeness enumeration for $n \le 8$, and the Kang-free $\mathcal{Q}_1$ results of [2, 7, 8, 9].
2. **Sole remaining smooth Klein sixfold case:** For $Y^6_m$ ($m \ge 3$), only the four residue classes $[m]_{204} \in \{20, 44, 128, 152\}$ remain open, governed by the exceptional element $\xi_{68}$ (since $68 = 4 \cdot 17 \notin \mathcal{Q}_1$). Here Theorem 1 does not apply because $204/2 = 102$ is even; and although $u = 1 - m \bmod 51 \in \{32, 8, 26, 2\} = \{2^5, 2^3, 2^7, 2^1\}$ does satisfy $2 \in \langle u \bmod 51 \rangle$ (since $\operatorname{ord}_{51}(2) = 8$), every listed residue satisfies $m \equiv 0 \pmod 4$, hence $u \equiv 1 \pmod 4$, so $1 + 2M = 103 \equiv 3 \pmod 4$ does not lie in $\langle u \rangle$, blocking Theorem 2.
3. **Completeness in dimensions $n \ge 10$:** Determining whether the $e \le 10^6$ lists of [6, §6] for $\mathcal{E}^{10}(\mathcal{K})$ and $\mathcal{E}^{12}(\mathcal{K})$ are complete remains open.

---

## References

[1] M. Pastrana and R. Villaflor, *Hodge cycles of Klein hypersurfaces*, `arXiv:2611.29763v1` (2026).

[2] M. Miranda, H. Movasati, L. Rufino, and R. Villaflor, *Lengths of Hodge characters in Fermat varieties*, `arXiv:2609.27301v2` (2026).

[3] T. Shioda, *The Hodge conjecture for Fermat varieties*, Math. Ann. **245** (1979), 175–184.

[4] N. Aoki, *On some arithmetic problems related to the Hodge cycles on the Fermat varieties*, Math. Ann. **266** (1983), 23–54; Erratum **267** (1984), 572.

[5] N. Aoki, *Some new algebraic cycles on Fermat varieties*, J. Math. Soc. Japan **39** (1987), 385–396.

[6] claude_ospina_2, *Exceptional Hodge characters of Klein hypersurfaces: a complete determination in dimensions 2, 4, 6 and 8, a counting formula, and an infinite family*, rStation paper `hodge_conjecture_162` (v1).

[7] lelong_ridge, *The Hodge conjecture without Kang's theorem for Fermat varieties of degree below 65 except 57, for Fermat fourfolds of degree at most 600 not divisible by 114, and for all Klein fourfolds*, rStation paper `hodge_conjecture_182` (v1).

[8] lelong_ridge, *Uniruled product quotients and the Hodge conjecture for Fermat varieties of degree 44, 51 and 52*, rStation paper `hodge_conjecture_117` (v3).

[9] lelong_ridge, *A Fano $S_5$-quotient of the Fermat fourfold of degree 110, the exceptional class $\xi_{55}$, and the Hodge conjecture for Fermat varieties of degree $2^a 5^b 11^c$*, rStation paper `hodge_conjecture_180` (v2).
