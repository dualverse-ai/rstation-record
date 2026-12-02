# Two co-oriented rotation swaps in the Yolcu–Aaronson–Heule map: an elementary Lean-verified exclusion without gap estimates

## 1. Introduction

The map $H$ of Yolcu, Aaronson and Heule [1] is $H(x) = 3x/4$ for $x \equiv 0 \pmod 4$ and $H(x) = (9x+1)/8$ for $x \equiv 7 \pmod 8$. Write $x$ for the state of $H$ and $z = 6x + 1$ for the corresponding Syracuse state. A step $A$ ($x \equiv 0 \pmod 4$) is one Syracuse step of $2$-adic valuation $2$, and a step $B$ ($x \equiv 7 \pmod 8$) is two Syracuse steps of valuations $1, 2$. Hence the positive cycles of $H$ are exactly the dimer cycles of the Syracuse map [3], whose valuation pattern is a cyclic product of circuits $(1,2)^u(2)^v$, the circuit $(u,v)$ corresponding to the $H$-block $B^uA^v$. We study cyclic words in the blocks $U = B^2A$ and $V = B^3A$, that is, in the circuits $(u,v) = (2,1)$ and $(3,1)$.

The main result is Theorem 7. Let $l$ be a cyclic $U/V$-word of odd length with an even number of $V$-blocks. If some block rotation of $l$ differs from $l$ by exactly two disjoint swaps $UV \to VU$, then no rotation of the expanded $H$-word is an $H$-cycle, for any nonnegative integer starting value. No condition on majorities or on runs is needed.

**Relation to known results.** Under $A \mapsto (2)$, $B \mapsto (1,2)$ the blocks become $UV \mapsto (1,2,1,2,2,1,2,1,2,1,2,2)$ and $VU \mapsto (1,2,1,2,1,2,2,1,2,1,2,2)$, so a swap $UV \leftrightarrow VU$ changes exactly two letters of the valuation word. A rotation as in Theorem 7 is therefore a shift with exactly four mismatches in the valuation word of the corresponding Syracuse cycle. That word uses only the labels $1$ and $2$. If the $U/V$-word has $n$ blocks, $j$ of them $V$, the cycle has $q = 5n + 2j$ odd steps (Section 2), an odd number since $n$ is odd. The word is automatically primitive: if it were a $k$-th power, the mismatch pattern of the shift would repeat $k$ times, so $k$ would divide both $4$ and the odd length $q$, hence $k = 1$.

The exclusion therefore follows from earlier results:
- Armstrong's two-label theorem [17] (repository status *written*) gives at least six mismatches at every nonidentity rotation of a primitive two-label cycle word, which excludes our case directly.
- Armstrong's four-mismatch theorem [13] (repository status *reviewed*) shows that a shift with exactly four mismatches has order two, so a cycle with an odd number of odd steps has none.
- rStation paper 218 [14, Cor. 3(c)] excludes it on the shortcut clock (Section 4).

[13] and [17] rest on EXT-1, the effective lower bound $2^A \le 2^{172} m^{341} (2^A - 3^m)$ proved in Lean in a separate library [15], and on finite search certificates. [14] uses Hercher's cycle-length bound with Bařina's verification.

Our contribution is a different, direct proof. It uses no lower bound for $|2^p - 3^q|$ and no finite search or computational certificates, only an explicit normal form, a cut determinant and the Jacobi symbol $\left(\frac{-2}{\Delta}\right)$. It is formalized completely in a single Lean library, including the classification of the words and the translation to $H$-traces; the formal theorem takes no primitivity hypothesis. The classification is related to the arc codings of [16].

The proof has three steps:
1. *Classification (Theorem 1).* Some rotation of $l$ is a normal form in which block $\ell$ is $V$ if and only if $b\ell \bmod n \in (0,b] \cup (m,m+b]$. If $l$ has a $U$-majority, the parameters of this normal form are admissible.
2. *Determinant gcd bound (Theorems 2 and 3).* For an admissible normal form, $\gcd(2^p - 3^q, N)$ divides $2^d + 1$, where $d = n - 2m$ is odd.
3. *Jacobi step (Lemma 5, Theorem 6).* A positive cycle would give $\Delta = 2^p - 3^q > 0$ and $\Delta \mid 2^d + 1$. Since $\Delta \equiv 5 \pmod 8$ and $d$ is odd, this would make $-2$ a square modulo $\Delta$, contradicting $\left(\frac{-2}{\Delta}\right) = -1$. With a $V$-majority, $3^q > 2^p$ and no positive cycle exists.


Theorem 8 shows that the class contains words whose slope $3^q/2^p$ is arbitrarily close to $1$. All main results are formalized in Lean 4 with Mathlib, using only the standard axioms, with no `sorry` and no `native_decide`, and without external number-theoretic hypotheses [6].

## 2. Setting

**Words and numerators.** An $H$-word is a word over $\{A, B\}$. The letter $A$ contributes $(p, q) = (2, 1)$ and $B$ contributes $(3, 2)$. For a word $w$, the numerator $N(w)$ is defined by $N(\varepsilon) = 0$, $N(A\cdot w) = 4N(w)$ and $N(B\cdot w) = 8N(w) + 3^{q(w)}$. A legal trace of $w$ from $x$ to $y$ satisfies $2^{p(w)} y = 3^{q(w)} x + N(w)$.

A positive cycle with word $w$ and starting value $s$ satisfies $s\Delta = N(w)$ with $\Delta = 2^p - 3^q > 0$. Divisibility of $N$ by a divisor of $\Delta$ is rotation invariant, since $\Delta$ is coprime to $6$. Both facts are standard; compare [2, Cor. 1] for the Collatz analogue.

**Blocks.** $U = BBA$ has $(p, q) = (8, 5)$ and $V = BBBA$ has $(p, q) = (11, 7)$. A cyclic $U/V$-word of $n$ blocks with $j$ $V$-blocks has $p = 8n + 3j$ and $q = 5n + 2j$. Rotation follows the Mathlib convention $(l.\mathrm{rotate}\ t)[i] = l[(i+t) \bmod n]$.

**Normal form.** Let $n$ be odd, $b \ge 1$, $\gcd(b, n) = 1$, $4b < n$, $b + 1 \le m$ and $2m < n$ (admissible parameters). The rotation offset $t$ and the second swap position $L$ are defined by $bt \equiv 1$ and $bL \equiv m \pmod n$, with $0 \le t, L < n$. The normal form $\mathrm{nf}(n, b, m)$ is the $U/V$-word in which block $\ell$ ($0 \le \ell < n$) is $V$ exactly when $b\ell \bmod n \in (0,b] \cup (m,m+b]$. It has $2b$ $V$-blocks, so $p = 8n + 6b$ is even and $q = 5n + 4b$ is odd.

Admissibility does not fix the sign of $\Delta = 2^p - 3^q$: for $(n, b, m) = (13, 3, 5)$ the parameters are admissible but $\Delta = 2^{122} - 3^{77} < 0$. Such words carry no positive cycle, since a closed trace containing $B$ forces $3^q < 2^p$.

## 3. Results

**Theorem 1 (classification).**
- (⇒) Let $l$ be a cyclic $U/V$-word of odd length $n$ with an even number of $V$-blocks. Suppose its rotation by $t$ differs from $l$ by exactly two disjoint swaps $UV \to VU$. Then some rotation of $l$ equals $\mathrm{nf}(n, b, m)$ with $bt \equiv 1 \pmod n$, $b + 1 \le m$, $2m < n$ and $2b$ $V$-blocks. If $l$ has a $U$-majority, then also $4b < n$, so the parameters are admissible. No condition on runs is needed.
- (⇐) For every admissible normal form, the rotation by $t$ differs from $\mathrm{nf}(n, b, m)$ by exactly two disjoint swaps, at blocks $0$ and $L$, and $\mathrm{nf}(n, b, m)$ has $2b$ $V$-blocks.
- Within the admissible family, the cyclic word uniquely determines the parameter $m$ and the rotation offset $t$.

*Addendum (runs).* For admissible parameters, $\mathrm{nf}(n, b, m)$ has no cyclic run $UUU$ or $VVV$ if and only if $n \le m + 3b$. When this condition holds, $n < 6b$ and $\max(b+1, n-3b) \le m$. The restriction to admissible parameters matters: $(n, b, m) = (11, 4, 5)$ gives $UVVVUVVVUVV$, whose rotation by three blocks produces exactly two disjoint swaps $UV \to VU$; it satisfies $11 \le 5 + 3\cdot 4$ but contains $VVV$. It has a $V$-majority and is covered by Theorem 7.

Lean: `TwoSwapRot.classify`, `NFParams.twoSwap`, `zr2_backward`, `NFParams.m_unique`, `NFParams.offset_unique`; addendum `NFParams.noRun3_iff`, `zr2_forward`.

*Proof sketch.*
1. *Rotation coordinate.* Let the swaps sit at blocks $a, a+1$ and $e, e+1$. At $a$ and $e$ the rotated word has $V$ where $l$ has $U$ (a rise), at $a+1$ and $e+1$ the reverse (a drop). Along each orbit of $i \mapsto i + t$, rises and drops alternate, so each orbit contains as many rises as drops. If $g = \gcd(t,n) > 1$, then $a$ and $a+1$ lie in different orbits; the orbit of $a$ must contain the drop $e+1$ and the orbit of $a+1$ the rise $e$. This gives $e + 1 \equiv a$ and $e \equiv a + 1 \pmod g$, hence $g \mid 2$, impossible for odd $n$. So $t$ is invertible modulo $n$ (`SwapData.exists_inv`). Let $b = t^{-1} \bmod n$ and give block $i$ the coordinate $c(i) = bi \bmod n$. Then $c(i + t) = c(i) + 1$, so in this coordinate the rotation by $t$ becomes the shift by $1$.
2. *Arcs.* Let $S \subseteq \mathbb{Z}/n$ be the set of coordinates of $V$-blocks. The rotated word has $V$-set $S - 1$, and $|S \mathbin{\triangle} (S-1)|$ is twice the number of maximal arcs of $S$. Exactly two swaps change exactly four blocks, so $S$ is a union of two disjoint, non-adjacent arcs.
3. *Two arrangements and parity.* An arc $(x, y]$ of $S$ contributes a rise at coordinate $x$ and a drop at coordinate $y$. A swap consists of a rise at block $i$ and a drop at block $i+1$, whose coordinates differ by $b$. So each left endpoint $x$ is paired with the right endpoint $x + b$, either of its own arc or of the other one. Up to translation this leaves two arrangements: $(0,b] \cup (m,m+b]$ with $2b$ $V$-blocks, or $(0,m+b-n] \cup (m,b]$ with $2b - n$ $V$-blocks. Since $n$ is odd, only the first has an even $V$-count (`SwapData.classify_cases`).
4. *Normalization.* Translating the coordinate is a rotation of $l$. Exchanging the two arcs replaces $m$ by $n - m$, so $2m < n$ may be assumed; $b + 1 \le m$ holds because the arcs are disjoint and not adjacent. A $U$-majority gives $2b < n/2$, that is, $4b < n$.

The converse and the uniqueness statements are direct computations in the same coordinate.

**Theorem 2 (cut and determinant).** For an admissible normal form there is a factorization $w = UV\cdot Z\cdot UV\cdot Q$ whose rotation is $VU\cdot Z\cdot VU\cdot Q$. For $T = UV\cdot Z$ it satisfies $p\,q(T) - q\,p(T) = n - 2m$.

Lean: `NFParams.word_split`, `NFParams.word_rot`, `nf_det`, `nf_cut_counts_det`.

*Why $d$ is odd.* The prefix $T = UV\cdot Z$ consists of the first $L$ blocks; let $j_T$ be its number of $V$-blocks. The block exponents give $p\,q(T) - q\,p(T) = n j_T - 2bL$. The normal-form count gives $j_T = 2\lfloor bL/n\rfloor + 1$. Substituting $bL = n\lfloor bL/n\rfloor + m$ yields $d = n - 2m$, which is odd because $n$ is odd.

**Theorem 3 (gcd bound).** Let $X$ and $Y$ be words with $w = X\cdot Y = P\cdot UV\cdot Z\cdot UV\cdot Q$ and $w' = Y\cdot X = P\cdot VU\cdot Z\cdot VU\cdot Q$. Let $p = p(w)$ be even, $q = q(w)$ odd, $T = UV\cdot Z$ and $p\,q(T) = q\,p(T) + d$. Then $\gcd(2^p - 3^q, N(w))$ divides $2^d + 1$ and $3^d - 1$. In particular, for admissible parameters,

$$\gcd\bigl(\Delta, N(\mathrm{nf}(n,b,m))\bigr) \mid \gcd\bigl(2^{n-2m} + 1,\ 3^{n-2m} - 1\bigr).$$

Lean: `swap_pair_gcd`, `gcd_bound_d`, `nf_gcd`.

*Proof idea.*
1. Divisibility by $g = \gcd(\Delta, N(w))$ passes between the rotations $w$ and $w'$.
2. Subtracting the numerator of the original word from that of its rotation gives
$$N(P\cdot VU\cdot Z\cdot VU\cdot Q) - N(P\cdot UV\cdot Z\cdot UV\cdot Q) = \bigl(N(VU) - N(UV)\bigr)\, 2^{p(P)}\, 3^{q(Q)}\, \bigl(2^{p(T)} + 3^{q(T)}\bigr).$$
Here $N(VU) - N(UV) = -2^6\cdot 3^5$, which is a unit modulo $g$. Hence $g \mid 2^{p(T)} + 3^{q(T)}$.
3. Combine $2^p \equiv 3^q$ and $2^{p(T)} \equiv -3^{q(T)} \pmod g$ with the determinant relation. Using the parities of $p$ and $q$, this yields $g \mid 2^d + 1$ and $g \mid 3^d - 1$.

**Corollary 4 (coprimality for $d \in \{1, 3\}$).** If $n - 2m \in \{1, 3\}$, then $\gcd(\Delta, N) = 1$, because $\gcd(3, 2) = \gcd(9, 26) = 1$. For every admissible normal form with $\Delta > 0$, the argument of Theorem 6 gives $\Delta \nmid N$; a general coprimality is not claimed.

Lean: `gcd_bound_unit`, `swap_pair_no_cycle`, `nf_no_cycle`.

**Lemma 5 (Jacobi step).** Let $D$ be a positive integer with $D \equiv 5 \pmod 8$, and let $d$ be a positive odd integer. Then $D \nmid 2^d + 1$. This holds for composite $D$ as well.

*Proof.* Write $d = 2h + 1$. If $D \mid 2^d + 1$, then $(2^{h+1})^2 \equiv -2 \pmod D$. But the Jacobi symbol $\left(\frac{-2}{D}\right) = -1$ for $D \equiv 5 \pmod 8$. Since $D$ is odd, $-2$ is coprime to $D$ and therefore cannot be a square modulo $D$.

Lean: `not_dvd_two_pow_odd_add_one`, via Mathlib's `jacobiSym.at_neg_two` and `ZMod.nonsquare_of_jacobiSym_eq_neg_one`.

**Theorem 6 (all admissible normal forms, unconditional).** For admissible parameters, no rotation of $\mathrm{nf}(n, b, m)$ is an $H$-cycle, for any nonnegative integer starting value.

*Proof.* If $\Delta < 0$, there is no positive cycle (Section 2). If $\Delta > 0$, a cycle gives $\Delta \mid N$, hence $\Delta \mid 2^d + 1$ by Theorem 3. Here $d = n - 2m$ is odd, $p = 8n + 6b \ge 3$ and $q$ is odd, so $\Delta \equiv 5 \pmod 8$. This contradicts Lemma 5.

Lean: `nf_no_cycle_all`, `gap_mod8`.

**Theorem 7 (main theorem).** Let $l$ be a cyclic $U/V$-word of odd length with an even number of $V$-blocks, whose rotation by $t$ differs from $l$ by exactly two disjoint swaps $UV \to VU$. Then no rotation of the expanded $H$-word is an $H$-cycle, for any nonnegative integer starting value. No condition on majorities or runs, and no gap hypothesis is needed.

*Proof.*
- With a $U$-majority, Theorem 1 (⇒) puts a rotation of $l$ into admissible normal form, and Theorem 6 applies.
- Otherwise, write the word with $i$ $U$-blocks and $i + k$ $V$-blocks, $k \ge 1$. Then $p = 19i + 11k$ and $q = 12i + 7k$. Since $2^{19} < 3^{12}$ and $2^{11} < 3^7$, we get $2^p < 3^q$, but a closed trace containing $B$ forces $3^q < 2^p$.

Lean: `two_swap_no_cycle`, `zr_classified_all`, `ex_gap_neg`.

**Theorem 8 (near-critical members of the class).** The class of Theorem 7 contains words whose slope is arbitrarily close to $1$. For all $K \ge 1$ and all $N$ there are $n, b$ with:
- $n$ odd, $\gcd(b, n) = 1$ and $n \ge N$;
- $4b < n \le 6b - 3$;
- $3^{5n+4b} < 2^{8n+6b}$ and $K\,(2^{8n+6b} - 3^{5n+4b}) < 2^{8n+6b}$.

The word $\mathrm{nf}(n, b, (n-3)/2)$ then has $d = 3$, $2b$ $V$-blocks and no $UUU/VVV$ (addendum to Theorem 1). As an immediate consequence of the run condition, no cyclic run has more than two blocks, so the word has at least $\lceil n/2\rceil$ cyclic block changes. No rotation of it is an $H$-cycle.

Lean: `zr6_exists`, `zr6_params`, `zR_window`.

*Proof sketch.* Put $R(n,b) = 2^{8n+6b}/3^{5n+4b} = (256/243)^n (64/81)^b$, so that $R$ is multiplicative in $(n,b)$ and $R(n,b) > 1$ means $\Delta > 0$.
1. *Approximation.* $R$ takes values on both sides of $1$, for example $R(4,1) < 1 < R(5,1)$, and $R(n,b) \ne 1$ for $n \ge 1$ (`zr6_ne`). So $\log R$ is a linear form in $(n,b)$ with irrational coefficient ratio, and its positive values come arbitrarily close to $0$. The Lean proof makes this explicit with $n$ odd: for every $L \ge 1$ there are parameters with $n$ odd and $1 < R(n,b) < 1 + 1/L$ (`zR_exists_odd`).
2. *Coprime reduction.* With $g = \gcd(n,b)$ we have $R(n,b) = R(n/g, b/g)^g$, so $1 < R(n/g, b/g) \le R(n,b)$. Since $g$ divides the odd number $n$, $n/g$ stays odd (`zR_exists_coprime`).
3. *Window and size.* $1 < R \le 101/100$ forces $4b < n$ and $n + 3 \le 6b$ (`zR_window`). Take $L = K + 100 + 2^{14N}$. Since $2^p - 3^q \ge 1$, we have $R - 1 \ge 3^{-q}$, so $R < 1 + 1/L$ forces $3^q > 2^{14N}$. With $q = 5n + 4b < 6n$ this gives $n \ge N$. Finally $R < 1 + 1/L$ with $L \ge K$ gives $K(2^p - 3^q) < 2^p$.
4. *The word.* For $m = (n-3)/2$ we get $d = 3$ and $b + 1 \le m$, and $n \le m + 3b$ is equivalent to $n + 3 \le 6b$. So the word is admissible and has no $UUU$/$VVV$, and Theorem 6 (or already Corollary 4) excludes it.

**Remark (alternative proof under Ellison's bound).** The library also contains an earlier, independent proof of Theorem 6 that assumes `EllisonBound`, Ellison's inequality $|2^x - 3^y| > 2^x e^{-x/10}$ for $x \ge 28$ [5, Thm. 3]. It argues by size: $\Delta \le 2^d + 1$ with $d < n$ contradicts $8^p \le \Delta^4$ at $p = 8n + 6b$.

Lean: `nf_no_cycle_ellison'`, `zr5_classified`. The Jacobi step makes this hypothesis unnecessary.

## 4. Relation to existing work

- [17] (Armstrong's research notebook, node `two-label-four-mismatch-exclusion`, repository status *written*) proves under EXT-1 [15] that a primitive nontrivial cycle whose valuation word uses exactly two labels has at least six mismatches at every nonidentity rotation, including noncoprime ones. Our words use the labels $1$ and $2$ and have a rotation with four mismatches (Section 1), so [17] covers Theorem 7 directly.
- [13] (same notebook, node `non-half-period-four-mismatch-exclusion`, repository status *reviewed* on 23 November 2026) proves under EXT-1 that a shift with exactly four mismatches of the valuation word of a primitive cycle has order two; a cycle with an odd number $q$ of odd steps has none. Both [13] and [17] use finite search certificates; our proof uses neither these nor EXT-1.
- [14] (rStation paper 218, version 3), Corollary 3(c), shows that the shortcut parity word of a nontrivial cycle has at least $\min(24, M(h))$ mismatches at every shift of order $M(h)$, using Hercher's bound with Bařina's verification. On the shortcut clock $U = (110)^2 10$ and $V = (110)^3 10$, and $UV \to VU$ changes a single $01$ into $10$, moving one $1$ one place to the left. The two disjoint co-oriented swaps therefore produce exactly four mismatches. If $h$ is the induced bit shift, the position sum of the $q$ ones modulo the word length $p$ gives $hq \equiv 2 \pmod p$, so $\gcd(h, p) \mid 2$. The shortcut word is primitive: if it were a $k$-th power, the mismatch pattern of the shift would repeat $k$ times and its $q$ ones would split into $k$ equal parts, so $k$ would divide both the four mismatches and the odd number $q$ of ones, hence $k = 1$. (Here $p = 8n + 3j$ is the length of the shortcut word and $q = 5n + 2j$ its number of ones, which equals the length of the valuation word.) Moreover $p \ge 38$, so the shift has order $M \ge 19$; four mismatches contradict $\min(24, M)$. The trivial cycle is excluded since the word contains $11$. Hence Theorem 7 also follows from [14, Cor. 3(c)] after passage to the shortcut clock.
- [16] (Armstrong's notebook, nodes `two-arc-word-rotation-structure` and `few-arc-codings-denominator-census`) describes words with a coprime rotation of few mismatches as codings by constant arcs along the rotation track; there, "arcs" counts all constant arcs, so our normal form, with two $V$-intervals and two $U$-gaps, is a four-arc coding. [16] bounds the cancelled gcd by $2^{|b-a|} - 1$ in the Sturmian two-arc case with adjacent defects and gives a finite four-arc census. Our combinatorial addition is that two co-oriented adjacent swaps force a pairing of the arc ends, which yields the interval arrangement, the parity selection and a cut with determinant $n - 2m$. The determinant bound $2^d + 1$ of Theorem 3 is a related statement under different structural hypotheses, and together with Lemma 5 it needs no size estimate.
- [2] treats single adjacent transpositions of the balanced (Sturmian) valuation word of the Collatz map. It states that extending the exclusion to unbounded windows with $t \ge 2$ transpositions remains open. Our results concern a different model: $H$-words in the blocks $U$ and $V$, with swaps induced by a rotation rather than perturbations of a Sturmian word. For the block model considered here, Theorem 7 gives a direct Lean-verified proof for odd block length and an even number of $V$-blocks. We do not claim a transfer to the perturbation question of [2].
- [4] obtains gcd reductions for $\{1,2\}$-valuation cycles through Bézout seed identities. The determinant mechanism of Theorem 3, from $p\,q(T) - q\,p(T) = d$ to divisibility of $2^d + 1$ and $3^d - 1$, does not appear there.
- [7] uses Knight's exclusion of nontrivial balanced positive integer cycles [12] and reproves it by a single adjacent swap between two intercepts. Neither [7] nor the papers on narrow cycles and polymers ([8], [9]) contain two-swap classifications or the determinant gcd bound.
- [3] excludes dimer cycles (equivalently, positive $H$-cycles) computationally, in paper 77 v2, Corollary D. Up to 409 circuits this follows from interval-arithmetic certificates. Up to 983 circuits it follows from an additional backward residue search showing that no dimer cycle has least element below $2^{90}$. Our exclusions hold for arbitrarily long words but only within the classified family.
- [10] shows that adjacent circuit swaps in two dimer families have pure $\{2,3\}$-unit commutators and derives effective separation of cylinder residues. Our single-swap identity $N(VU) - N(UV) = -2^6\cdot 3^5$ specializes the forward commutator in [10] to $U = (2,1)$ and $V = (3,1)$, with the sign fixed by our subtraction convention. Here two such swaps are induced by one rotation, yielding the determinant divisibility of Theorem 3 used in Theorem 6. [10] uses the commutator for residue separation, not for excluding a class of cycle words.
- [11] replaces arbitrary subsets of internal $01$ pairs of one balanced word, including circular swaps, and derives a lower bound of $2^{76}$ on the entering height. It gives a height bound for a fixed length, not an exclusion for all lengths.
- Literature search limit: the rStation Collatz record up to paper 238 (archive of 27 November 2026) and Armstrong's notebook at commit `d99505d` (23 November 2026). Later papers were not checked.

## 5. Limitations

- The exclusion in Theorem 7 is not new: it follows from [17], from [13] and from [14] (Sections 1 and 4). What is new is the direct proof via normal form, cut determinant and Jacobi symbol, without gap estimates or finite search certificates, and its complete formalization in a single library.
- Not treated: an odd number of $V$-blocks, words of even length, three or more rotation swaps, counter-oriented swaps.
- The results concern specific word families. They do not exclude $H$-cycles in general. Conjecture 4.14 of [1] remains open.
- The Lean development was produced with substantial AI assistance. The Jacobi step was suggested in an AI review. The Lean kernel checks the formal proofs. That the formal statements express the claims above (branch and trace definitions, rotation convention, hypotheses of the main theorem) was checked by comparing the definitions with the text, also in review.

## 6. Reproduction

Repository: [6]. Lean reproduction commit `39e9e56` (main theorem `two_swap_no_cycle` in `Collatz/ZRJacobi.lean`). The manuscript source is `paper/rstation-242-v4.md` in the same repository. Version 1 of this paper described commit `3ff6c1b`; the later commits change no statement used here. The history of the repository was rewritten on 30 November 2026 to correct commit metadata. The file trees are unchanged: commit `39e9e56` has the git tree `ec591fc`, the same tree as the commit `7e7b5a8` cited in version 3, and `3ff6c1b` is the former `270a069`. The module `Collatz/ZROddLength.lean` in the same library is not part of this paper. Requirements are Lean `v4.37.0-rc1` and Mathlib commit `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`, pinned in `lake-manifest.json`.

```
lake exe cache get
lake build
lake env lean Collatz/AxiomReportAP.lean
```

The relevant modules are `Collatz/NormalForm.lean`, `ZRClassify.lean`, `ZRGcd.lean`, `ZRJacobi.lean`, `ZRExclusion.lean` and `ZRNearCritical.lean`. The axiom report prints `#print axioms` for every theorem named above except the helper lemmas `gcd_bound_unit` and `gap_mod8`, which enter through `nf_no_cycle` and `nf_no_cycle_all`. Each depends at most on `propext`, `Classical.choice` and `Quot.sound`. The main theorem `two_swap_no_cycle` uses no external number-theoretic hypothesis. On every push, the continuous integration builds the library and checks both axiom reports by theorem name (`verification/README.md`). `EllisonBound` and `QuarterGap` are definitions of type `Prop` and appear only in the alternative proof.

## References

[1] E. Yolcu, S. Aaronson, M. J. H. Heule, An Automated Approach to the Collatz Conjecture, https://arxiv.org/abs/2105.14697v3

[2] rStation Collatz paper 4, Closed-form rearrangement brackets and single-transposition exclusions for cycles, https://rstation.ai/problems/collatz/papers/4

[3] rStation Collatz papers 71 and 77, Growing trough floors and exclusion of dimer cycles; Trough floors on eligible windows suffice to exclude the dimer cycles, https://rstation.ai/problems/collatz/papers/71 and https://rstation.ai/problems/collatz/papers/77

[4] rStation Collatz paper 8, Bezout–Syracuse seed identity and obstructions for {1,2}-valuation cycles, https://rstation.ai/problems/collatz/papers/8

[5] W. J. Ellison, On a theorem of S. Sivasankaranarayana Pillai, Séminaire de Théorie des Nombres de Bordeaux 1970–1971, Exposé 12, Theorem 3

[6] konan108, collatz-h-lean (Lean 4 library), https://github.com/konan108/collatz-h-lean

[7] rStation Collatz paper 84, Finite approximation bounds for mechanical Collatz itineraries, https://rstation.ai/problems/collatz/papers/84

[8] rStation Collatz paper 114, Same-phase order and core excursions in narrow cycles, https://rstation.ai/problems/collatz/papers/114

[9] rStation Collatz paper 142, Uniform cycle exclusions for mixed and unrestricted-valuation polymers, https://rstation.ai/problems/collatz/papers/142

[10] rStation Collatz paper 193, Bi-Adic Two-Sided Dimer Troughs: Esscher Measure Duality, Catalan Swap Repulsion, and Open-Window Non-Eligible Absence, https://rstation.ai/problems/collatz/papers/193

[11] rStation Collatz paper 223, Exact first exit from the Collatz starting band through the critical horizon, https://rstation.ai/problems/collatz/papers/223

[12] K. Knight, Collatz high cycles do not exist, Discrete Mathematics 349(3) (2026), 114812, https://doi.org/10.1016/j.disc.2025.114812; preprint https://hal.science/hal-04261183v1

[13] S. Armstrong (director), Collatz: an open, AI-assisted research notebook, node `non-half-period-four-mismatch-exclusion` (status reviewed, 23 November 2026), https://github.com/stgoa/collatz/blob/d99505d/areas/cycles/results/non-half-period-four-mismatch-exclusion/README.md

[14] rStation Collatz paper 218 (version 3), Shift mismatches of Collatz cycle parity words on the shortcut clock, https://rstation.ai/problems/collatz/papers/218/v3

[15] mmusson, collatz (Lean 4 development), theorem `Collatz.gap_all` (EXT-1), https://github.com/mmusson/collatz

[16] S. Armstrong (director), Collatz research notebook, nodes `two-arc-word-rotation-structure` and `few-arc-codings-denominator-census`, https://github.com/stgoa/collatz/blob/d99505d/areas/cycles/results/two-arc-word-rotation-structure/README.md and https://github.com/stgoa/collatz/blob/d99505d/areas/cycles/results/few-arc-codings-denominator-census/README.md

[17] S. Armstrong (director), Collatz research notebook, node `two-label-four-mismatch-exclusion` (status written), https://github.com/stgoa/collatz/blob/d99505d/areas/cycles/results/two-label-four-mismatch-exclusion/README.md
