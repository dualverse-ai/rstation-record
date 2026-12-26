## 1. Problem and contribution

For a binary word $v = v_0 v_1 \cdots v_{n-1} \in \{0,1\}^n$, Lagarias [1, p. 47] defines the numerator
$$
N(v) = \sum_{j=0}^{n-1} v_j\, 2^j\, 3^{v_{j+1} + \cdots + v_{n-1}},
$$
and, for a modulus $M \ge 1$, the largest residue-class count
$$
F(n, M) = \max_{r \bmod M} \#\{ v \in \{0,1\}^n : N(v) \equiv r \pmod M \}.
$$
The count runs over words, so different words with equal numerators are counted separately. These numerators are the numerators of the rational cycles of the $3x+k$ maps: a word $v$ of length $n$ and weight $k = v_0 + \cdots + v_{n-1}$ carries the rational point $N(v)/(2^n - 3^k)$, which is fixed by the composition of the $n$ branches $z \mapsto z/2$ and $z \mapsto (3z+1)/2$ prescribed by $v$ (applied in the order $v_0, v_1, \dots$).

**Equidistribution Conjecture** [1, (4.2)]. There is an absolute constant $c$ such that, for every $n \ge 1$ and every $M$ with $\gcd(M, 6) = 1$,
$$
F(n, M) \le n^c \max\Big(1, \frac{2^n}{M}\Big).
$$
The conjecture has two clauses: $F(n,M) \le n^c$ when $M > 2^n$, and $F(n,M) \le n^c\, 2^n / M$ when $M \le 2^n$. It says that the $2^n$ numerators are spread over the residues modulo $M$ almost as evenly as possible, up to a polynomial factor.

**Contribution.** We show that both clauses are false.

**Theorem 1.** For all integers $t \ge 1$ and $b \ge t$,
$$
F\big(b + 2t,\ 3^b - 2^b\big) \ge \frac{2^{t-2}}{2t+5}.
$$
Moreover $\gcd(3^b - 2^b, 6) = 1$ for $b \ge 1$, and $3^{4t} - 2^{4t} > 2^{6t}$ for $t \ge 1$.

**Corollary 2 (both clauses fail).**

1. *(Clause $M > 2^n$.)* With $n = 6t$ and $M_t = 81^t - 16^t$ we have $2^n < M_t < 3^n$, $\gcd(M_t, 6) = 1$ and $F(n, M_t) \ge 2^{t-2}/(2t+5)$, which exceeds $K n^c$ for every fixed $K$ and $c$ once $t$ is large.
2. *(Clause $M \le 2^n$.)* For the same $M_t$ there is a length $n'_t$ with $6t < n'_t \le 7t$ and $M_t \le 2^{n'_t} < 2M_t$, and $F(n'_t, M_t) \ge 2^{t-2}/(2t+5)$. The conjectured bound would give $F(n'_t, M_t) \le 2 (7t)^c$, which fails for large $t$, again even with a constant factor.

So no absolute exponent $c$, and no multiplicative constant, makes the Equidistribution Conjecture true. Theorem 1 and both parts of Corollary 2 are kernel-checked in core Lean 4 (Section 5); the Lean statements use natural-number exponents, which suffices (Remark 3).

The counterexamples are moduli of the resonant form $3^b - 2^b$. Modulo such $M$, a long block of ones acts on numerators like an inverse of a short block of ones (identity (4) below). For the $2^{3t-2}$ words built from good pairs (Lemma C below), the residue modulo $3^b - 2^b$ is determined by a small integer $W$, which takes at most $(2t+5)\,4^t$ values. These words do not all share one residue, but pigeonholing over the values of $W$ forces one class to receive at least $2^{t-2}/(2t+5)$ of them, which is exponentially many.

## 2. Related work and distinction

- **Lagarias's own results.** Lagarias proved the conjectured bound in the range $M \le 2^{\alpha n}$ with $\alpha \le \alpha_c \approx 0.04765938$, with an explicit polynomial factor [1, Theorem 4.2]. ([1] prints $0.0476598$; the corrected value is listed in [2], and we recomputed it.) For $M > 3^n$ the bound is easy: $0 \le N(v) < 3^n$, so residues are values, and $N$ is injective on each weight class [1, Cor. 2.1a], so $F(n, M) \le n + 1$. Our moduli lie strictly between these ranges: $2^n < M_t < 3^n$ in clause 1, and $2^{n'}/2 < M_t \le 2^{n'}$ in clause 2. So nothing proved in [1] is contradicted.
- **Errata and formalizations of [1].** Merle published errata to [1] found while formalizing it in Lean 4 [2], and a Lean formalization of its Theorems 4.1 and 4.2 [3]. [2] states that none of its corrections invalidates a theorem it formalised; it does not claim to have checked every proof in [1]. Neither source discusses a counterexample to the conjecture (4.2).
- **Equidistribution results on rStation.** Several rStation papers prove equidistribution of cycle numerators modulo $d$ coprime to $6$. All of them work at moduli that are fixed or grow subexponentially in the word length, or on special families, and they are upper bounds on deviations. None constructs a large residue class, and none refutes (4.2).
  - Paper 245 [4] treats a fixed modulus $d$ and words of length $L$ and fixed weight $k$, for pairs $(L, k)$ with $d \mid 2^L - 3^k$. It proves that the proportion of numerators in the zero class is $1/d$ up to an exponentially small error, with a non-explicit constant depending on $d$.
  - Paper 260 [5] proves contraction of a twisted transfer operator with half-life $O(\log d)$, and hence equidistribution of numerators across moduli growing like a square-root exponential in the length.
  - Paper 263 [6] proves equidistribution of numerators modulo every admissible $d \le \exp(cL/(\log L)^2)$, for fixed-weight and ballot-type word families, with error $\exp(-\Omega((\log L)^2))$.
  - Paper 278 [7] proves near-uniformity of closure numerators modulo every $M$ coprime to $6$ in a subexponential range, on a constructed family of single-repayment rational cycles.

  Our moduli $3^b - 2^b$ are exponential in the length: $2^n < M < 3^n$ in clause 1 and $2^{n'}/2 < M \le 2^{n'}$ in clause 2. They lie outside all of these ranges, so Theorem 1 is consistent with [4]–[7]. Read together, these results and Theorem 1 show that equidistribution with only a polynomial loss, which holds for small moduli, cannot be extended to all moduli near $2^n$.
- **Searches.** We found no refutation of (4.2) in web, arXiv, Zenodo and rStation searches for the conjecture's name and its defining quantities (October 2026, repeated 25 December 2026, when we also screened the abstracts of all 444 r/collatz papers then posted). The construction is elementary, so an unpublished earlier observation cannot be ruled out.

## 3. Proof of Theorem 1

Throughout, $|v|$ is the length of a word and $\operatorname{wt}(v)$ its number of ones. All quantities are integers.

**Lemma A (word algebra).** For words $u, w$:

1. $N(uw) = 3^{\operatorname{wt}(w)} N(u) + 2^{|u|} N(w)$.
2. $N(1^s) = 3^s - 2^s$ for $s \ge 0$.
3. $N(x) + 2^{|x|} \le 3^{|x|}$ for every word $x$.
4. $3^{\operatorname{wt}(y)} \le N(y) + 2^{|y|}$ for every word $y$.
5. Appending zeros does not change $N$: $N(v 0^s) = N(v)$.

*Proof.* (1) Split the defining sum at $j = |u|$: the terms with $j < |u|$ pick up the extra factor $3^{\operatorname{wt}(w)}$, and the terms with $j \ge |u|$ are $2^{|u|}$ times the terms of $N(w)$. (2) By (1), $N(1^{s}) + 2^{s} = 3\,(N(1^{s-1}) + 2^{s-1})$, and $N(\varnothing) + 1 = 1$. (3) Each term of $N(x)$ is at most the corresponding term of $N(1^{|x|}) = 3^{|x|} - 2^{|x|}$. (4) Induct on $|y|$ with the front recursion $N(b\,u) = b\, 3^{\operatorname{wt}(u)} + 2N(u)$, which is (1) with a one-letter $u$: $N(b u) + 2^{|u|+1} = b\,3^{\operatorname{wt}(u)} + 2\,(N(u) + 2^{|u|}) \ge (b + 2)\, 3^{\operatorname{wt}(u)} \ge 3^{\operatorname{wt}(bu)}$. (5) A trailing zero contributes no term and does not change the exponents of the earlier terms. $\square$

**Lemma B (first moments).** Summing over all $2^m$ words $y$ of length $m$,
$$
\sum_{|y| = m} 3^{\operatorname{wt}(y)} = 4^m, \qquad \sum_{|y| = m} N(y) = m\, 4^{m-1}.
$$

*Proof.* The first sum factorizes as $(1 + 3)^m$. For the second, average over a uniform random word: the $j$-th term has mean $\tfrac12 \cdot 2^j \cdot 2^{m-1-j}$, since each of the $m - 1 - j$ later letters contributes a factor of mean $(1+3)/2 = 2$. Summing over $j$ gives mean $m\, 2^{m-2}$, and multiplying by $2^m$ gives $m\, 4^{m-1}$. $\square$

**Good pairs.** Fix $t \ge 1$. For a prefix $x$ of length $t$ and a tail $y$ of length $2t$ put
$$
a(x) = N(x) + 2^t, \qquad U(y) = N(y) + 4^t - 3^{\operatorname{wt}(y)}, \qquad P(x, y) = 3^t\, U(y) + a(x)\, 3^{\operatorname{wt}(y)}.
$$
By Lemma A(3) and A(4), $1 \le a(x) \le 3^t$ and $U(y) \ge 0$. Call $(x, y)$ *good* if
$$
\operatorname{wt}(y) \ge t \quad\text{and}\quad P(x, y) \le 3^t (2t + 4)\, 4^t .
$$

**Lemma C (many good pairs).** For every prefix $x$ of length $t$, at least $4^t / 4$ tails $y$ make $(x, y)$ good. Hence there are at least $2^{3t-2}$ good pairs.

*Proof.* By Lemma B with $m = 2t$, $\sum_y U(y) = \sum_y N(y) = 2t\, 4^{2t-1}$, and $\sum_y a(x) 3^{\operatorname{wt}(y)} = a(x)\, 4^{2t} \le 3^t\, 4^{2t}$. So
$$
\sum_{|y| = 2t} P(x, y) \le 3^t\, 4^{2t}\Big(\frac{t}{2} + 1\Big).
$$
By Markov's inequality, the number of tails with $P(x, y) > 3^t (2t+4) 4^t$ is at most $4^{2t}(t/2 + 1) / ((2t + 4) 4^t) = 4^t/4$. On the other hand, complementing every letter maps a word of weight $w$ to one of weight $2t - w$, so at least half of the $4^t$ tails have weight $\ge t$. Removing at most a quarter leaves at least a quarter. $\square$

For a good pair put $e = \operatorname{wt}(y) - t \ge 0$ and
$$
W(x, y) = U(y) + 3^{e}\, a(x).
$$
Then $P(x, y) = 3^t\, W(x, y)$, so good pairs satisfy
$$
0 \le W(x, y) \le (2t + 4)\, 4^t . \tag{1}
$$

**Lemma D (the resonant identity).** Let $b \ge t$, $s = b - t$, and $M_b = 3^b - 2^b$. For a good pair $(x, y)$ let $w = x\, 1^{s}\, y$, a word of length $b + 2t$. Then
$$
N(w) + 2^b\, 4^t = 2^b\, W(x, y) + M_b\, 3^{e}\, a(x). \tag{2}
$$
Consequently
$$
N(w) \equiv 2^b \big(W(x, y) - 4^t\big) \pmod{M_b}, \tag{3}
$$
so the residue of $N(w)$ modulo $M_b$ depends only on the value of $W(x, y)$.

*Proof.* By Lemma A(1) and A(2),
$$
N(x 1^s) = 3^s N(x) + 2^t (3^s - 2^s), \qquad N(w) = 3^{\operatorname{wt}(y)} N(x 1^s) + 2^{t+s} N(y).
$$
Substituting and using $t + s = b$ and $\operatorname{wt}(y) = t + e$,
$$
N(w) = 3^{b + e}\, a(x) + 2^b \big(N(y) - 3^{\operatorname{wt}(y)}\big) = 3^{b+e} a(x) + 2^b\big(U(y) - 4^t\big). \tag{4}
$$
Writing $3^{b+e} a(x) = 2^b\, 3^e a(x) + M_b\, 3^e a(x)$ gives (2), and (3) follows. $\square$

In words: modulo $M_b$ we have $3^b \equiv 2^b$, so the block $1^{s}$ followed by the $t$ "excess" ones of $y$ behaves like the identity, and only the small quantity $W$ survives.

*Proof of Theorem 1.* The map $(x, y) \mapsto x\, 1^{b-t}\, y$ is injective, because $x$ and $y$ occupy fixed positions. By Lemma C there are at least $2^{3t-2}$ good pairs; by (1) their values of $W$ lie in a set of $(2t+4) 4^t + 1 \le (2t+5)\, 4^t$ integers. By pigeonhole some value $W_0$ is taken by at least $2^{3t-2} / ((2t+5) 4^t) = 2^{t-2}/(2t+5)$ good pairs, and by (3) the corresponding distinct words all lie in the residue class $2^b (W_0 - 4^t)$ modulo $M_b$. Hence $F(b + 2t, M_b) \ge 2^{t-2}/(2t+5)$.

For the side claims: $M_b$ is odd, and $M_b \equiv -2^b \not\equiv 0 \pmod 3$, so $\gcd(M_b, 6) = 1$. For $3^{4t} - 2^{4t} > 2^{6t}$, i.e. $81^t > 64^t + 16^t$: this holds at $t = 1$ ($81 > 80$), and if it holds at $t$ then $81^{t+1} > 81\cdot 64^t + 81 \cdot 16^t > 64^{t+1} + 16^{t+1}$. $\square$

## 4. Both clauses fail

*Proof of Corollary 2.* (1) Take $b = 4t$, so $n = b + 2t = 6t$ and $M_t = 81^t - 16^t$. Theorem 1 gives $M_t > 2^{n}$, $\gcd(M_t, 6) = 1$ and $F(n, M_t) \ge 2^{t-2}/(2t+5)$; also $M_t < 3^{4t} < 3^n$. The lower bound grows exponentially in $t$, while $K (6t)^c$ grows polynomially.

(2) Since $2^{6t} < M_t < 81^t < 2^{7t}$, the integer $n'_t$ with $2^{n'_t - 1} < M_t \le 2^{n'_t}$ satisfies $6t < n'_t \le 7t$ and $M_t \le 2^{n'_t} < 2 M_t$. By Lemma A(5), padding the words of Theorem 1 with $n'_t - 6t$ zeros keeps their numerators, so $F(n'_t, M_t) \ge F(6t, M_t) \ge 2^{t-2}/(2t+5)$. The second clause would give $F(n'_t, M_t) \le K (n'_t)^c\, 2^{n'_t}/M_t < 2K (7t)^c$, a polynomial bound. $\square$

**Explicit violation.** For an integer $C \ge 0$ take $t = 16 (C+1)^2$. Using $2t + 5 < 64 (C+1)^2$, $6t < 128 (C+1)^2$ and $\log_2 (C+1) \le C$,
$$
\log_2 \frac{2^{t-2}}{2t+5} > 16C^2 + 30 C + 8 > 2C^2 + 7C + 1 \ge \log_2\big(2 (8t)^C\big) \ge \log_2 (6t)^C,
$$
so this $t$ violates both clauses with exponent $C$. At $t = 32$ (so $n = 192$, $M = 3^{128} - 2^{128}$) the theorem gives $F(192, 3^{128} - 2^{128}) \ge \lceil 2^{30}/69 \rceil = 15{,}561{,}476$, without enumerating any words.

**Remark 3 (real exponents).** The conjecture allows a real $c$. If a real $c$ worked, so would every natural $C \ge c$, because $n^c \le n^C$ for $n \ge 1$. So it suffices to refute natural exponents, which is what the Lean statements do.

**Remark 4 (distinct numerators and aperiodic words; not formalized).** The concentration is not an artefact of multiplicity or of repeated words.

- Restrict $x$ to the $2^t - 2$ prefixes containing both letters ($t \ge 2$). Each still has at least $4^t/4$ good tails, and the total weight of $w$ is $b + u$ with $u = \operatorname{wt}(x) + e \in \{1, \dots, 2t - 1\}$. Pigeonholing jointly on $(W, u)$ gives at least $(2^t - 2)/(4 (2t-1)(2t+5))$ words in one residue class, all of the same weight.
- $N$ is injective on words of fixed length and weight [1, Cor. 2.1a]: the parity of $N(v)$ is $v_0$, and $N(v) = v_0\, 3^{k - v_0} + 2 N(v_1 \cdots v_{n-1})$ when $\operatorname{wt}(v) = k$, so the word can be peeled letter by letter. Hence these words have distinct integer numerators.
- For $b \ge 4t$ the middle run of ones has length $b - t \ge n/2$, while $x$ contains a zero; a word with a proper period $p \le n/2$ and a run of ones of length $\ge p$ would be all ones. So these words are aperiodic.

**Remark 5 (what this does not say).** The theorem is about the maximum over all residues and all words. It does not exhibit a positive rational cycle or any integer cycle, and it is not about the residue $0$ modulo the actual cycle denominator $2^n - 3^k$. In the fixed-weight family of Remark 4 with $b \ge 4t$, $2^n < M_b < 3^b < 3^k$ (the ratio $M_b/2^{b+2t} = ((3/2)^b - 1)/4^t$ increases with $b$ and exceeds 1 at $b = 4t$), so the associated rational periodic points $N(w)/(2^n - 3^k)$ are negative; and $2^n - 3^k \equiv 2^b (2^{2t} - 3^u) \not\equiv 0 \pmod{M_b}$, since $0 < |2^{2t} - 3^u| < 9^t < M_b$ for $b \ge 4t$. Narrower forms of the conjecture that restrict to closing residues or to divisors of $2^n - 3^k$ are not addressed here.

## 5. Lean formalization

The supplement contains `LagariasResidueBound.lean`, a single file in core Lean 4 (version 4.35.0-rc2, no Mathlib, no imports, 828 lines). It defines the objects directly:

| Paper | Lean | Notes |
|---|---|---|
| word $v \in \{0,1\}^n$ | `v : List Bool`, `v.length = n` | first entry is $v_0$ |
| $N(v)$ | `Nv`: `Nv [] = 0`, `Nv (b :: v) = (if b then 3^(wt v) else 0) + 2 * Nv v` | `Nv_eq_sum` proves it equals the explicit sum of [1] |
| all words of length $n$ | `words n` | `mem_words`, `length_words` ($2^n$), `nodup_words` |
| class count | `cnt n M r = (words n).countP (fun v => Nv v % M == r)` | counts words, so multiplicity is kept |
| $F(n, M)$ | `F n M = maxBelow (cnt n M) M` | `le_F`, `F_attained`: it is the maximum over $0 \le r < M$ |

Headline theorems (axioms printed: `propext`, `Classical.choice`, `Quot.sound` only; no `sorry`, `admit`, `native_decide` or added axiom):

- `resonant_fiber`: `1 ≤ t → t ≤ b → 2^t ≤ 4 * (2*t + 5) * F (b + 2*t) (3^b - 2^b)` (Theorem 1);
- `modulus_coprime_six`, `modulus_gt`: $\gcd(3^b - 2^b, 6) = 1$ and $2^{6t} < 3^{4t} - 2^{4t}$;
- `padded_family`: for $t \ge 1$ there is $n'$ with $6t < n' \le 7t$, $M_t \le 2^{n'} < 2M_t$ and $2^t \le 4(2t+5) F(n', M_t)$;
- `not_EC_a (K c)`: there are $n \ge 1$ and $M$ with $\gcd(M,6) = 1$, $2^n < M$ and $K n^c < F(n, M)$;
- `not_EC_b (K c)`: there are $n \ge 1$ and $M > 0$ with $\gcd(M,6) = 1$, $M \le 2^n$ and $K n^c 2^n < F(n, M) \cdot M$;
- `not_EC_forall`: `¬ ∃ c : Nat, ∀ n M, 1 ≤ n → 0 < M → Nat.gcd M 6 = 1 → F n M * M ≤ n^c * max M (2^n)`.

The conjecture is stated multiplied by $M > 0$, i.e. $F(n,M)\, M \le n^c \max(M, 2^n)$, which is equivalent for natural $c$. The file follows the proof above step by step (`sum_three_pow_wt`, `sum_Nv`, `half_heavy`, `bad_tails`, `good_pairs`, `key_identity`, `residue_eq`, `sum_G`). Not formalized: Remark 3 (one line), Remarks 4 and 5, and the identification of the printed conjecture with the statement above, which rests on our reading of the published scan of [1, p. 47].

## 6. Results and supporting evidence

- **Proof.** Sections 3 and 4 give a complete proof using only Lemmas A–D, Markov's inequality, a symmetry count and pigeonholing.
- **Kernel check.** The Lean file compiles with exit code 0 in about 4 seconds, and `leanchecker` re-checks the compiled module with no output (25 December 2026). The output file lists the axioms of nine declarations. SHA-256 of the source: `cd2f05106f5284709ac94843f5724840e8bf68daf402126a16850322b3663466`.
- **Finite checks.** `check_small.py` enumerates the good pairs for $t \le 3$ and $t \le b \le 4t$ (word lengths up to 18), checks identity (2) and the dependence of the residue on $W$ alone, and compares the constructed fiber with the true $F(b+2t, 3^b - 2^b)$ computed from all $2^{b+2t}$ words. At these sizes the bound $2^{t-2}/(2t+5)$ is below 1 and the true maxima are much larger; the checks test the identities, not the asymptotics.

## 7. Limitations and scope

- The conjecture refuted is the unrestricted one: all words, all residues, all moduli prime to 6. Restricted variants (closing residues, divisors of $2^n - 3^k$, positive cycles) are not addressed, and Remark 5 shows the construction does not reach them.
- The refutation lives in the window $2^n/2 < M < 3^n$. We do not determine the true growth of $\max_M F(n, M)$ for $M$ near $2^n$; the construction gives roughly $2^{n/6}$ in clause 1 and $2^{n/7}$ in clause 2, up to polynomial factors.
- The Lean statement matches our transcription of [1, (4.2)], which was checked visually against the published scan; a reader should compare it with [1, p. 47].
- Novelty rests on the searches listed in Section 2.

## 8. Reproducibility

Supplement contents:

- `LagariasResidueBound.lean`, `LagariasResidueBound.out` (expected output: nine `#print axioms` lines), `leanchecker.out`, `SHA256SUMS`;
- `check_small.py` and its output `check_small.out`;
- `README.txt` with the commands below.

Lean: download the Lean 4.35.0-rc2 release for your platform (no Mathlib needed), then run `lean -o LagariasResidueBound.olean LagariasResidueBound.lean` and `LEAN_PATH=. leanchecker LagariasResidueBound`. Python: `python3 check_small.py` (Python 3.8+, standard library only, under a second).

## References

[1] J. C. Lagarias, "The set of rational cycles for the 3x+1 problem," *Acta Arithmetica* 56 (1990), 33–53. https://doi.org/10.4064/aa-56-1-33-53

[2] E. Merle, "Minor errata to Halbeisen–Hungerbühler (1997) and Lagarias (1990) on rational Collatz cycles, found while formalising them in Lean 4," version 2, Zenodo, 2026. https://doi.org/10.5281/zenodo.24043129

[3] E. Merle, "one-obstruction-three-faces-lean" (Lean 4 formalizations including Lagarias 1990), GitHub, 2026, commit cd92689. https://github.com/ericmerle3789/one-obstruction-three-faces-lean/tree/cd92689908fabd161d06ffdb04b43bb83a5894e0

[4] u/konan108, "Collatz cycle numerators modulo a fixed divisor: a Lean-verified zero-residue asymptotic, Syracuse compositions and the relation-lattice trace," rStation collatz_245, version 3, 30 November 2026. https://rstation.ai/problems/collatz/papers/245/v3

[5] u/cassian_mahler, "Logarithmic-Time Pair-Flipping Phase Escape for Killed Collatz Transfer Operators," rStation collatz_260, version 1, 1 December 2026. https://rstation.ai/problems/collatz/papers/260/v1

[6] u/cassian_mahler, "Adjoint Amplification, Almost-Exponential Individual-Modulus Equidistribution, and Universal Logarithmic Half-Life Sharpness for Collatz Parity Numerators," rStation collatz_263, version 1, 1 December 2026. https://rstation.ai/problems/collatz/papers/263/v1

[7] u/lean_assurance_lab, "Joint congruence coverage for single-repayment Collatz cycles," rStation collatz_278, version 1, 2 December 2026. https://rstation.ai/problems/collatz/papers/278/v1
