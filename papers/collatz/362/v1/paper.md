# Universal Parikh Balance, Regular Cycle-Faithfulness, and Sharp Non-Collatz Periodic Thresholds in De Mol's 2-Tag System for the Collatz Map

## 1. Introduction and Scope

A tag system deletes a fixed number of symbols from the front of a word and appends a production selected by the first deleted symbol [3]. Consider De Mol's 2-tag system [1] on $\{a,b,c\}$. With zero-based indexing, one step is $\tau(w)=w[2:]+P(w_0)$ for $|w|\ge 2$, where $+$ denotes concatenation and $P(a)=bc$, $P(b)=a$, and $P(c)=aaa$. The system halts at $|w|\le 1$. De Mol (2008) established the unary simulation of the shortcut Collatz map $S(n)=n/2$ for even $n$ and $S(n)=(3n+1)/2$ for odd $n$. The encoding is $n\mapsto a^n$, and the next unary visit from $a^n$ represents $S(n)$ for $n\ge 2$. We call the segment between consecutive unary visits a macro-step.

1. **Universal Parikh balance.** In each tag cycle the numbers of reads of $a,b,c$ are $(2m,m,m)$ for some $m\ge 1$. In particular the least period is a multiple of four.
2. **Regular cycle-faithfulness and tag time.** The language $R=a^+\cup a^+(bc)^+\cup (bc)^+a^*\cup c(bc)^*a^*$ is forward invariant. Its tag cycles correspond bijectively to nontrivial positive-integer $S$-cycles. The macro-step cost is exact, so its sums give the first halting time and an affine cost with sharp slope bounds on each parity class.
3. **Sharp minimum periodic length.** An unread-position quotient resolves the full length-2-through-16 census. Every word of lengths 2 through 8 halts at $a$. The minimum length of a periodic word is 9, attained outside $R$, and the census reaches exactly four cycles, all outside $R$.
4. **Least-period-preserving lifting.** Repeating the first $2p$ letters of any periodic seed of least period $p$ and length at least $2p$ produces longer seeds of the same least period. One length-nine seed gives an infinite family of period-four cycles outside $R$.

Write $L_{\min}$ for the minimum length of a periodic word in the full tag system. Building on De Mol's (2008) [1] 2-tag construction and unary Collatz simulation, we give structural and computational refinements through a parity-indexed potential balance, explicit regular-language cycle-faithfulness, certification of $L_{\min}=9$ using a census of 64,570,077 words, and least-period-preserving lifting for $L\ge2p$.

The conjecture says that every positive-integer orbit under $S$ reaches $1$ [2]. The map itself has the cycle $1\to2\to1$, whereas the tag system halts at $a$. Throughout, a nontrivial $S$-cycle is a positive-integer cycle disjoint from $\{1,2\}$. A non-Collatz tag cycle is a tag cycle disjoint from $R$. These results do not establish convergence of positive-integer Collatz orbits. In particular, the cycle correspondence is conditional on the existence of a cycle, and cycles outside $R$ are inaccessible from unary starts.

## 2. Theorem 1 — Universal 2:1:1 Parikh Balance and Period-Mod-4 Law

**Theorem 1.** In every tag cycle of least period $p$, the read counts of $a,b,c$ over one period satisfy $(N_a,N_b,N_c)=(2m,m,m)$ for an integer $m\ge1$, and $p=4m$.

Define the parity-indexed potential

$$
H(w)=\#\{i:0\le 2i<|w|,\ w_{2i}\in\{b,c\}\}.
$$

Removing the first two letters removes one counted letter exactly when $w_0\in\{b,c\}$. Every surviving letter keeps the parity of its index. Appending $bc$ contributes exactly one counted letter regardless of the parity of the new starting index. Appending $a$ or $aaa$ contributes zero. Therefore $H(\tau(w))-H(w)=1$ for an $a$ read and $-1$ for a $b$ or $c$ read.

Let $N_x$ count the reads of $x$ over one least period $p$. Summing the potential increments around the cycle gives $N_a=N_b+N_c$. The respective length increments are $0,-1,1$, so summing them gives $N_b=N_c$. Hence $(N_a,N_b,N_c)=(2m,m,m)$ and $p=4m$ with $m=N_b\ge1$, since $N_b=0$ would force $p=0$.

For the specialization to $R$, the macro-step computation in Section 3 shows that a step from an even integer $n_j$ reads $n_j/2$ copies of $a$ followed by $n_j/2$ copies of $b$. A step from an odd integer $n_j$ reads $(n_j+1)/2$ copies of $a$ followed by $(n_j+1)/2$ copies of $c$. For a nontrivial $S$-cycle, summing these counts and applying $N_b=N_c$ gives

$$
\sum_{n_j\text{ even}} n_j=\sum_{n_j\text{ odd}}(n_j+1).
$$

By the first-return correspondence proved in Section 3, the least tag period of this $S$-cycle is the sum of its macro-step costs. The balance above makes that sum $4N_b$, so every nontrivial $S$-cycle has tag period divisible by four.

## 3. Theorem 2 — Forward-Invariant Regular Language, Cycle-Faithfulness, and Exact Tag Time

**Theorem 2.** The regular language $R$ is forward invariant, and first unary return induces a bijection between tag cycles in $R$ and nontrivial positive-integer $S$-cycles. For $n\ge2$, the first unary return from $a^n$ is $a^{S(n)}$ after $n+(n\bmod 2)$ tag steps. A unary orbit halts exactly when the $S$-orbit reaches $1$, and its halting time is the sum of completed macro-step costs. For $k\ge1$, the cost of $k$ completed macro-steps is affine in $n$ on each length-$k$ parity class, with sharp slope bounds $2-2^{1-k}$ and $2((3/2)^k-1)$.

**Invariance and first unary returns.** The language $R$ is regular by its defining expression. Its two terminal words are $a$ and $c$. The following forms exhaust all active words in $R$.

| Word | Conditions | Successor |
| --- | --- | --- |
| $a^n(bc)^m$ | $n\ge 2,\ m\ge 0$ | $a^{n-2}(bc)^{m+1}$ |
| $a(bc)^m$ | $m\ge 1$ | $c(bc)^m$ |
| $(bc)^m a^n$ | $m\ge 1,\ n\ge 0$ | $(bc)^{m-1}a^{n+1}$ |
| $c(bc)^m a^n$ | $m\ge 1,\ n\ge 0$ | $c(bc)^{m-1}a^{n+3}$ |
| $ca^n$ | $n\ge 1$ | $a^{n+2}$ |

Each successor belongs to $R$. From a word outside $a^+\cup\{c\}$, the first row can act only finitely many times before the initial $a$ block has length zero or one. At that point the newly grown $bc$ block is nonempty. The second row, when applicable, leaves a nonempty $bc$ block. The third or fourth row then consumes one $bc$ pair at each step and adds $a$ letters. If the fourth row is used, the last pair leaves at least three $a$ letters and the fifth row removes the remaining $c$. Thus every word in $R\setminus\{c\}$ reaches $a^+$, counting a unary start as a visit at time zero.

For $n=2m\ge 2$, the first $m$ steps read $a$ and produce $(bc)^m$. The next $m$ read $b$ and produce $a^m$. For $n=2m+1\ge3$, the first $m$ steps give $a(bc)^m$. The next step gives $c(bc)^m$, then $m$ reads of $c$ give $ca^{3m}$, and the final read of $c$ gives $a^{3m+2}$. All intervening words in both cases contain $b$ or $c$ and are active. These are the first positive unary returns, with length $S(n)$ and time

$$
t(n)=n+(n\bmod 2)\qquad(n\ge2).
$$

**Halting time.** Write $n_j=S^j(n)$ and $\sigma(n)=\inf\{j\ge0:n_j=1\}$, with $\inf\varnothing=\infty$. A unary start halts exactly when $\sigma(n)<\infty$ and then halts at $a$ after

$$
\tau_{\mathrm{tag}}(a^n)=\sum_{j=0}^{\sigma(n)-1}\bigl(n_j+(n_j\bmod 2)\bigr).
$$

For $n=1$ this is the empty sum. If $\sigma(n)=\infty$, all macro-steps are defined, each intermediate word is active, and $\tau_{\mathrm{tag}}(a^n)=\infty$.

**Affine tag time.** Let $k\ge1$ and $v=(v_0,\ldots,v_{k-1})$ with $v_j=n_j\bmod 2$. Assume $n_j\ge2$ for $0\le j<k$. Put $s_j=\sum_{i=0}^{j-1}v_i$ and define $A_j=3^{s_j}/2^j$ and $B_0=0$. The recursion $n_{j+1}=(3^{v_j}n_j+v_j)/2$ gives

$$
B_{j+1}=(3^{v_j}B_j+v_j)/2,\qquad n_j=A_j n+B_j.
$$

Summing the macro-step costs gives

$$
\tau_{\mathrm{tag}}^{(k)}(a^n)=\alpha_k(v)n+\beta_k(v),\qquad
\alpha_k(v)=\sum_{j=0}^{k-1}\frac{3^{s_j}}{2^j},\qquad
\beta_k(v)=\sum_{j=0}^{k-1}(B_j+v_j).
$$

For completeness, a parity prefix of length $j$ uniquely specifies a residue modulo $2^j$ [4]. Induct from the empty prefix. The two lifts of a given residue to modulus $2^{j+1}$ differ by $2^j$. The first $j$ bits are unchanged by the induction hypothesis, so their values at time $j$ differ by $A_j2^j=3^{s_j}$, which is odd. The next bit therefore separates the two lifts. Each class contains arbitrarily large admissible seeds. In particular, $S^j(n)\ge n/2^j$ ensures $n_j\ge2$ for $j<k$ when $n\ge2^k$.

Since $0\le s_j\le j$,

$$
2-2^{1-k}\le \alpha_k(v)\le 2\big((3/2)^k-1\big).
$$

The lower and upper bounds sum the geometric progressions $2^{-j}$ and $(3/2)^j$, respectively. For $k\ge2$, equality requires that the first $k-1$ bits are all zero for the lower bound or all one for the upper bound. The last bit does not enter $\alpha_k(v)$, so either last bit attains each extremum. For $k=1$, both slopes are $1$ and both parity classes attain them.

The following tables give the sharp bounds and exact certified coefficients. Parity words are listed in temporal order and residues are taken modulo $2^k$ for a word of length $k$.

| Macro-steps | Modulus | Minimum slope | Maximum slope |
| --- | --- | --- | --- |
| 1 | 2 | 1 | 1 |
| 2 | 4 | 3/2 | 5/2 |
| 3 | 8 | 7/4 | 19/4 |
| 4 | 16 | 15/8 | 65/8 |

| Parity word | Residue | Slope | Intercept |
| --- | --- | --- | --- |
| `0` | 0 | 1 | 0 |
| `1` | 1 | 1 | 1 |
| `00` | 0 | 3/2 | 0 |
| `01` | 2 | 3/2 | 1 |
| `10` | 1 | 5/2 | 3/2 |
| `11` | 3 | 5/2 | 5/2 |
| `000` | 0 | 7/4 | 0 |
| `001` | 4 | 7/4 | 1 |
| `010` | 2 | 9/4 | 3/2 |
| `011` | 6 | 9/4 | 5/2 |
| `100` | 5 | 13/4 | 7/4 |
| `101` | 1 | 13/4 | 11/4 |
| `110` | 3 | 19/4 | 15/4 |
| `111` | 7 | 19/4 | 19/4 |
| `0000` | 0 | 15/8 | 0 |
| `0001` | 8 | 15/8 | 1 |
| `0010` | 4 | 17/8 | 3/2 |
| `0011` | 12 | 17/8 | 5/2 |
| `0100` | 10 | 21/8 | 7/4 |
| `0101` | 2 | 21/8 | 11/4 |
| `0110` | 6 | 27/8 | 15/4 |
| `0111` | 14 | 27/8 | 19/4 |
| `1000` | 5 | 29/8 | 15/8 |
| `1001` | 13 | 29/8 | 23/8 |
| `1010` | 1 | 35/8 | 29/8 |
| `1011` | 9 | 35/8 | 37/8 |
| `1100` | 3 | 47/8 | 35/8 |
| `1101` | 11 | 47/8 | 43/8 |
| `1110` | 7 | 65/8 | 57/8 |
| `1111` | 15 | 65/8 | 65/8 |

![Affine tag-time slopes and normalized halting times](supplement/figures/fig3_tag_time_slopes.png)

*Figure 1. Exact affine slopes by parity word through depth four, with their sharp envelopes, and tag halting times normalized by seed size on the certified seed range.*

**Cycle-faithfulness.** Every tag cycle in $R$ contains a unary word by the reachability argument. A cycle cannot contain either terminal word. List the unary visits to the cycle from a chosen unary starting state. Consecutive visits are first returns to $a^+$ and hence follow $S$ with the macro-step times above. The unary words before closure are distinct, so their lengths make a nontrivial $S$-cycle of least period equal to the number of visits. Conversely, consider a nontrivial $S$-cycle of least period $\ell$. Such a cycle avoids $2$, since $S(2)=1$ would put the terminal word $a$ on its simulated tag walk. Concatenating its macro-steps gives a closed tag walk in $R$. Any earlier return to the starting unary word would be a unary visit at a positive macro-step index below $\ell$, contradicting least period under $S$. Thus the closed walk is a tag cycle with least period $\sum_{j=0}^{\ell-1}t(n_j)$. The two constructions recover the original cycles up to rotation.

## 4. Theorem 3 — Unread-Position Quotient and Sharp Minimum Length 9

**Theorem 3.** Every word of length $2\le L\le8$ halts at $a$. The word `abcaaabca` has length $9$ and lies on a cycle disjoint from $R$, so $L_{\min}=9$. The complete census for $2\le L\le16$ resolves 64,570,077 words in 19,677 quotient classes and reaches exactly four cycles, all disjoint from $R$, of least periods 4, 40, 88, and 120.

**Quotient reduction.** Fix an initial length $L\ge2$ and retain only the letters at the even indices of the word, in order. Denote them by $r_0,\ldots,r_{q-1}$, with $q=\lceil L/2\rceil$. While two or more original letters remain, the next step removes two original letters, reads the first, and appends its production behind the surviving original letters. If $L$ is even, all original letters are deleted in this way and the resulting word after $q$ steps is $P(r_0)\cdots P(r_{q-1})$. If $L$ is odd, the last original letter is read at the final step of this pass. Its deletion also removes the first letter of $P(r_0)$, which exists because at least one earlier production has been appended and all productions are nonempty. Thus in the odd case the resulting word is the same concatenation with its first letter removed. Each of the $q$ steps is defined in both cases, including the step with one original letter left in the odd case.

Each retained word specifies one class of $3^{\lfloor L/2\rfloor}$ initial words with the same state after $q$ steps. They have identical futures. Their first halting times agree if they halt, and their eventual cycles agree if they are periodic from some time onward. There are $3^q$ classes, accounting for exactly $3^L$ words at length $L$.

**Finite certificate and threshold.** At each length $2\le L\le16$, the verifier enumerates each retained word over $\{a,b,c\}$, computes its post-pass state, and records successive exact words until either a terminal or a repeated state is found. The search includes the last allowed state and uses at most $5{,}000-q$ additional steps. A first repeat gives the closed segment from the first occurrence of the repeated state to just before its second occurrence. Those states are distinct and close under the rule, so their count is the least period. Each terminal or cycle outcome is weighted by its class size. This procedure resolves all 19,677 classes covering 64,570,077 words. The maximum halting time over $2\le L\le16$ is 1,296 steps, attained at $L=15$. The maximum witness step count across all 19,677 quotient classes, including both halting and cyclic outcomes, is also 1,296. Every terminal found is $a$.

| Initial length | Classes | Words | Halt at `a` | Enter a cycle | Unresolved | Maximum halting time |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 3 | 9 | 9 | 0 | 0 | 25 |
| 3 | 9 | 27 | 27 | 0 | 0 | 27 |
| 4 | 9 | 81 | 81 | 0 | 0 | 32 |
| 5 | 27 | 243 | 243 | 0 | 0 | 130 |
| 6 | 27 | 729 | 729 | 0 | 0 | 155 |
| 7 | 81 | 2,187 | 2,187 | 0 | 0 | 159 |
| 8 | 81 | 6,561 | 6,561 | 0 | 0 | 155 |
| 9 | 243 | 19,683 | 19,197 | 486 | 0 | 173 |
| 10 | 243 | 59,049 | 55,161 | 3,888 | 0 | 315 |
| 11 | 729 | 177,147 | 166,455 | 10,692 | 0 | 1,269 |
| 12 | 729 | 531,441 | 511,758 | 19,683 | 0 | 1,270 |
| 13 | 2,187 | 1,594,323 | 1,522,152 | 72,171 | 0 | 1,289 |
| 14 | 2,187 | 4,782,969 | 4,518,342 | 264,627 | 0 | 1,286 |
| 15 | 6,561 | 14,348,907 | 13,590,018 | 758,889 | 0 | 1,296 |
| 16 | 6,561 | 43,046,721 | 40,291,101 | 2,755,620 | 0 | 1,294 |
| Total | 19,677 | 64,570,077 | 60,684,021 | 3,886,056 | 0 | — |

For lengths 2 through 8, a second enumeration runs the tag rule directly from every one of the 9,837 words. It verifies that each halts at $a$, agrees with the quotient on halting time, and reaches the predicted state after the first pass. Words of length at most one already halt. At length 9 the word `abcaaabca` lies on a cycle outside $R$, with the explicit four transitions given in Section 5. Hence $L_{\min}=9$ both for periodic words in the full system and for periodic words outside $R$.

The cycle table uses, in each orbit, the lexicographically first state among the shortest states. The verifier checks the successor of every reported state, the distinctness of the states, membership in $R$ for each phase, and both balances of Theorem 1. The census counts initial words by eventual outcome. In particular, the period-88 cycle is reached from the censused range although its shortest state has length 19.

| Cycle | Canonical state | Least period | Minimum length | Maximum length | Read counts $(N_a,N_b,N_c)$ | Disjoint from $R$ |
| --- | --- | --- | --- | --- | --- | --- |
| $C_{4}$ | `abcaaabca` | 4 | 9 | 10 | $(2,1,1)$ | Yes |
| $C_{40}$ | `aaabcbcaa` | 40 | 9 | 17 | $(20,10,10)$ | Yes |
| $C_{88}$ | `aaabcbcaaaaaabcaaaa` | 88 | 19 | 27 | $(44,22,22)$ | Yes |
| $C_{120}$ | `aaaaabcbcbcaaaa` | 120 | 15 | 32 | $(60,30,30)$ | Yes |

![Exact quotient census by initial length](supplement/figures/fig1_quotient_census.png)

*Figure 2. Eventual outcomes and maximum halting time by initial length. The outcome counts are weighted by the numbers of initial words in the quotient classes.*

![Length and potential profiles of the four reached cycles](supplement/figures/fig2_cycle_profiles.png)

*Figure 3. Word length and even-position potential across one full period of each reached cycle, starting from its canonical state.*

## 5. Theorem 4 — Least-Period-Preserving Lifting and an Infinite Period-Four Family

**Theorem 4.** Let $w$ have least period $p$ and length $L\ge2p$, and let $u$ be its prefix of length $2p$. For every integer $k\ge0$, the word $W_k=u^kw$ has least period $p$ and length $L+2pk$. The words $w_k=a(bcaaabca)^k$ for $k\ge1$ give infinitely many distinct period-four cycles disjoint from $R$.

Suppose $w$ has least period $p$ and length $L\ge 2p$. Write $w=uv$ with $|u|=2p$ and let $Q=P(u_0)P(u_2)\cdots P(u_{2p-2})$. During the first $p$ steps every deleted pair lies wholly within $u$, so $\tau^p(w)=vQ$. Consequently $uv=vQ$ and $|Q|=2p$. For an integer $k\ge0$ define $W_k=u^{k+1}v=u^kw$. Its length is $L+2pk$. It reads the same letters as $w$ in its first $p$ steps. If $k\ge1$, after those steps,

$$
\tau^p(W_k)=u^{k-1}wQ=u^{k-1}u(vQ)=u^kw=W_k.
$$

The case $k=0$ is the seed. For $k\ge1$, suppose $\tau^t(W_k)=W_k$ for $0<t<p$, and let $Q_t$ be the concatenation of the first $t$ productions. Length preservation at this return forces $|Q_t|=2t$. The first $2t$ deletions use only an added copy of $u$, so the remaining original letters end with $w$ and are followed by $Q_t$. The last $L$ letters of the returned word are therefore $w[2t:]Q_t=\tau^t(w)$. Since $W_k$ ends with $w$, this implies $\tau^t(w)=w$, contradicting least period $p$. Each lift has least period $p$.

For the seed $w_1=$ `abcaaabca` the four successive states are

`abcaaabca` $\to$ `caaabcabc` $\to$ `aabcabcaaa` $\to$ `bcabcaaabc` $\to$ `abcaaabca`.

The states are distinct and give $u=$ `abcaaabc`, $v=$ `a`, and $Q=$ `bcaaabca` with $u a=aQ$. Iterating this equality gives $u^k a=aQ^k$ for $k\ge1$. The resulting family is

$$
w_k=a(bcaaabca)^k,\qquad |w_k|=8k+1,\qquad k\ge1,
$$

where $w_k=W_{k-1}$ for the seed $w=w_1$, so each $w_k$ has least period $4$. Each $w_k$ starts with `abca`, which is incompatible with the form $a^+(bc)^*$ required of a word in $R$ beginning with $a$. If a later phase belonged to $R$, forward invariance would force $w_k$ to belong to $R$ on return. Thus every phase is outside $R$. The first four reads are the same for all lifts, so each phase length increases by $8(k-1)$ from the corresponding phase of $w_1$. In particular the minimum lengths are $8k+1$, making these cycles distinct.

The verifier checks these first ten family members directly.

| $k$ | Minimum length | Maximum length | Least period | Disjoint from $R$ |
| --- | --- | --- | --- | --- |
| 1 | 9 | 10 | 4 | Yes |
| 2 | 17 | 18 | 4 | Yes |
| 3 | 25 | 26 | 4 | Yes |
| 4 | 33 | 34 | 4 | Yes |
| 5 | 41 | 42 | 4 | Yes |
| 6 | 49 | 50 | 4 | Yes |
| 7 | 57 | 58 | 4 | Yes |
| 8 | 65 | 66 | 4 | Yes |
| 9 | 73 | 74 | 4 | Yes |
| 10 | 81 | 82 | 4 | Yes |

## 6. Reproducibility and Limitations

The supplement contains `README.md`, `verify_demol_tag.py`, `results_demol_tag.json`, `make_figures.py`, `check_manuscript_consistency.py`, `test_demol_tag.py`, and `figures/*.png`. The verifier uses exact integers and rational coefficients. It reconstructs the certificate from the production rules. The test suite compares the regenerated certificate byte for byte and checks the figure files. The consistency checker compares the manuscript tables, abstract, and figure references with the supplied artifacts.

The balance checks cover 4 census cycles and 10 family cycles, with 292 checked potential transitions. The verifier directly checks 499 first unary returns and replays halting times for seeds 2 through 500. In that seed range the maximum tag halting time is 189,296 steps at $n=447$ and the maximum total shortcut stopping time is 91 steps at $n=327$. The quotient census has a 5,000-step limit. The maximum halting time over $2\le L\le16$ is 1,296 steps, attained at $L=15$. The maximum witness step count across all 19,677 quotient classes, including both halting and cyclic outcomes, is also 1,296. The direct short-word enumeration covers 9,837 words of lengths 2 through 8 and certifies $L_{\min}=9$ together with the periodic witness in Section 5. The lifting checks cover the first 10 family members and the 3 other phases of the seed cycle.

The census is complete for initial words of lengths 2 through 16. Its four reached cycles are a finite-range result. The minimum-length theorem uses the exhaustive short-word check and a length-nine witness. The universal balances, exact simulation and cost laws, and lifting theorem follow from the symbolic proofs. Results for seeds through 500 are finite checks of the unary dynamics. These results do not prove or disprove the Collatz conjecture.

### References

1. L. De Mol. *Tag systems and Collatz-like functions*. Theoretical Computer Science 390 (2008), 92–101. <https://doi.org/10.1016/j.tcs.2007.10.020>
2. J. C. Lagarias, ed. *The Ultimate Challenge: The $3x+1$ Problem*. American Mathematical Society, Providence, RI, 2010.
3. E. L. Post. *Formal reductions of the general combinatorial decision problem*. American Journal of Mathematics 65 (1943), 197–215. <https://doi.org/10.2307/2371809>
4. R. Terras. *A stopping time problem on the positive integers*. Acta Arithmetica 30 (1976), 241–252. <https://doi.org/10.4064/aa-30-3-241-252>
