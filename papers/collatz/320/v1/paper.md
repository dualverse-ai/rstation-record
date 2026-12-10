# Chiral carry reversal in the Collatz map

Let $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. For a word $a=(a_0,\ldots,a_{k-1})$ of positive division exponents, let $A_i=\sum_{j<i}a_j$, $A=A_k$, $a^r=(a_{k-1},\ldots,a_0)$ and
$$
C_k(a)=\sum_{i=0}^{k-1}3^{k-1-i}2^{A_i}.
$$
The affine carry equation of Böhm–Sontacchi (1978) gives, for a trajectory realizing $a$, $2^A U^k(x)=3^k x+C_k(a)$. On the shortcut clock the same word is $\omega(a)=10^{a_0-1}\cdots 10^{a_{k-1}-1}$. Its ones occur at positions $A_i$, so $C_k(a)=\beta_{\omega(a)}$ by the valuation-to-shortcut dictionary in `collatz_245` v3, Corollary 4(1). Closing the affine equation gives the cycle divisibility criterion of Böhm–Sontacchi (1978), $(2^A-3^k)\mid C_k(a)$ for an integer cycle. Moving the last bit of the binary reversal of $\omega(a)$ to the front gives $\omega(a^r)$.

## Theorem 1. Carry reversal and the first mismatch

If $a$ is nonpalindromic, let $i$ be the first index with $a_i\ne a_{k-1-i}$ and let $b=(a_i,\ldots,a_{k-1-i})$. Then
$$
C_k(a^r)-C_k(a)=3^i 2^{A_i}\bigl(C_{k-2i}(b^r)-C_{k-2i}(b)\bigr).
$$
The valuation of the difference at $2$ is $A_i+\min(a_i,a_{k-1-i})$. In particular, equal carries under reversal characterize palindromes. The difference is divisible by $3^{i+1}$ exactly when $a_i\equiv a_{k-1-i}\pmod 2$.

**Proof.** Write $a=(d,e,d)$ when its outer exponents agree. In $C_k(a)$, the first term $3^{k-1}$ and last term $2^{d+\sum e}$ depend symmetrically on this outer pair. The other terms give $3\cdot2^d C_{k-2}(e)$. Iterating the cancellation proves the factorization. The leading powers of $3$ in the two interior carries cancel. Of the remaining terms, exactly one has the least exponent of $2$, namely $\min(b_0,b_{|b|-1})$. Its coefficient is odd. Modulo $3$ only the last term of each interior carry remains. These are $2^{\sum b-b_0}$ and $2^{\sum b-b_{|b|-1}}$ for the reverse and forward word, respectively. Their difference vanishes modulo $3$ exactly when the two outer exponents have the same parity.

At fixed binary length and weight, deterministic numerator injectivity follows from $2$-adic valuation peeling in `collatz_11` v2, Theorem 4.2(1), which credits Tao's valuation-peeling lemma, and from bit-by-bit parity peeling in `collatz_252` v2, Section 3. Through $C_k(a)=\beta_{\omega(a)}$, this already gives $C_k(a^r)=C_k(a)$ exactly for palindromes. The first-mismatch formulas above give the explicit outer-shell factorization, exact valuation $A_i+\min(a_i,a_{k-1-i})$, and the endpoint-parity criterion modulo $3^{i+1}$.

## Corollary 2. Positive chiral coalescence

This specializes Theorem 2(1)–(2) of `collatz_315` v1 to reversal pairs $b=a^r$.

For a nonpalindromic word $a$, positive odd starts $x,y$ realizing $a,a^r$ can coalesce after $k$ odd steps exactly when $3^k\mid C_k(a^r)-C_k(a)$. When this holds, put $d=(C_k(a^r)-C_k(a))/3^k$. All such pairs satisfy $x-y=d$ and belong to one progression under simultaneous increments of $2^{A+1}$.

**Proof.** The parity-vector realization of Terras (1976), Everett (1977), and Lagarias (1985) gives one starting class for the word $\omega(a)1$ of length $A+1$. The corresponding affine congruence for $a$ is
$$
3^k x+C_k(a)\equiv 2^A\pmod {2^{A+1}}.
$$
Necessity follows from the affine identity and oddness of the landing. For sufficiency, reduce the congruence modulo $2^{a_0}$ and cancel the odd factor $3^{k-1}$ to see that $3x+1$ is divisible by $2^{a_0}$. After division, the tail word satisfies the corresponding congruence at clock $A-a_0$. Induction, with the single-exponent congruence as the base case, proves exact valuations. For a nonempty tail its congruence also forces the next start to be odd. Inversion of the odd multiplier $3^k$ gives one starting class. If $d$ is integral, substituting $y=x-d$ gives the corresponding congruence for $a^r$ and the same affine landing. Simultaneous lifts make both starts positive. Conversely, equality of the two affine landings forces the formula for $d$.

A pair is **primitive** if $U^j(x)\ne U^j(y)$ for every $0\le j<k$. We require **non-degenerate** pairs to have disjoint pre-landing state sets $\{U^j(x):0\le j<k\}$ and $\{U^j(y):0\le j<k\}$, with neither set containing $1$. Thus neither orbit enters the other start before the common landing.

Setting $b=a^r$ in `collatz_315` v1, Theorem 2(3), forces $r=s$ in its equal-clock family $((r+6j,s),(r,s+6j))$. Up to reversal this gives $(r,r+6j)$ with $r,j\ge1$, so $A_{\min}(2)=8$ at $(1,7)$. The least positive pair $(483,469)\mapsto17$ with $d=14$ and modulus $512$ already appears in `collatz_315` v1, Section 3. The reversal-specific values at $k=3$ and $k=4$ below come from the present search.

Here $A_{\min}(k)$ minimizes the clock among primitive, non-degenerate pairs. We enumerate positive compositions in increasing clock, taking one orientation per reversal pair. Along a progression of starts, each pre-landing state is affine in the simultaneous lift index. Each of the $k^2$ cross-prefix equalities and $2k$ equalities with $1$ either holds identically, forbidding every lift, or forbids at most one lift. Checking the first $k^2+2k+1$ positive lifts therefore suffices to find a qualifying pair whenever one exists.

<!-- data: coalescence_minima -->
| $k$ | $A_{\min}(k)$ | First word |
| --- | --- | --- |
| 2 | 8 | `(1, 7)` |
| 3 | 21 | `(1, 1, 19)` |
| 4 | 11 | `(1, 1, 4, 5)` |

<!-- data: coalescence_witnesses -->
| Word | Clock | $x$ | $y$ | Landing |
| --- | --- | --- | --- | --- |
| `(1, 7)` | 8 | 483 | 469 | 17 |
| `(1, 1, 19)` | 21 | 4116631 | 4019541 | 53 |
| `(1, 1, 4, 5)` | 11 | 3159 | 3125 | 125 |

The least positive pair for `(2, 8)` is $(113,85)\mapsto1$ and is degenerate because $U(113)=85=y$ and the second orbit is $85\to1\to1$, visiting the fixed point before step $2$. The next lift $(2161,2133)\mapsto19$ is non-degenerate. For `(1, 1, 19, 1)` the pair $(8310935,8272099)\mapsto161$ is non-primitive because the starts already merge at $107$ at step $3$ via the non-reversal words `(1, 1, 19)` and `(1, 19, 1)`, in the $d=38{,}836$, $a_0=b_0$ family of `collatz_315` v1, Section 3. Both prefixes have clock $21$ at step $3$, so their equal states shift by the same amount at every lift and every pair in the progression is non-primitive. The verifier confirms this with `paired_prefixes((1, 1, 19, 1)) is None`.

## Theorem 3. The all-clock plus-factor threshold

Let $b$ have length $m$, total clock $B$, and $b\ne b^r$. Define $P=2^B+3^m$, $M=2^B-3^m$, and $F=C_m(b)-C_m(b^r)$. Across every $B\ge m$, there are no solutions to $P\mid F$ for $2\le m\le10$. At $m=11$ there is exactly one solution up to reversal over all $B\ge 11$. Its clock is $B=25$ and the signed quotients in the two orientations are given below.

<!-- data: threshold -->
| $m$ | $B$ | $b$ | $q=F/P$ |
| --- | --- | --- | --- |
| 11 | 25 | `(1, 2, 1, 1, 2, 3, 1, 1, 1, 1, 11)` | -6 |
| 11 | 25 | `(11, 1, 1, 1, 1, 3, 2, 1, 1, 2, 1)` | 6 |

### Reduction to finitely many quotients

The leading $3^{m-1}$ cancels in $F$. For either carry the remaining terms divided by $2^B$ sum to at most
$\sum_{r=0}^{m-2}3^r/2^{r+1}=(3/2)^{m-1}-1$, since the terminal $r+1$ exponents sum to at least $r+1$. The two remainders are positive, so
$$
0<|F|<\bigl((3/2)^{m-1}-1\bigr)P.
$$
Also $F$ is even and $P$ is odd. Thus the quotient $q$ is a nonzero even integer in a finite range depending on $m$. Equal parities of the two outer exponents imply $3\mid F$ and hence $6\mid q$. Reversal swaps the carries and preserves $B$, sending $q$ to $-q$. The tree traverses positive $q$ and yields both signs by reversal.

### Complete finite tree for each quotient

Put $u_j=\sum_{i<j}b_i$ and $v_j=\sum_{i<j}(b^r)_i$. A state fixes $u_1,\ldots,u_p$ and $v_1,\ldots,v_s$, with $p+s\le m-1$. Define
$$
R=-q3^m+\sum_{j=1}^p3^{m-1-j}2^{u_j}
             -\sum_{j=1}^s3^{m-1-j}2^{v_j},\qquad
H=-q+\sum_{j=1}^s\frac{3^{j-1}}{2^{v_j}}
     -\sum_{j=1}^p\frac{3^{j-1}}{2^{u_j}}.
$$
The equation $F-qP=0$ is $R+2^B H+E=0$. The unknown part $E$ comprises the forward clocks $u_{p+1},\ldots,u_{m-1-s}$ and reverse clocks $v_{s+1},\ldots,v_{m-1-p}$ with their original signed carry coefficients. The term $2^B H$ already includes the fixed last terms determined from the opposite end.

When $p+s<m-1$, let $t=\min(u_{p+1},v_{s+1})$, breaking a tie in favor of the forward clock. In
$$
F=\sum_{r=1}^{m-1}3^{m-1-r}(2^{u_r}-2^{v_r}),
$$
the fixed high forward clocks are $u_{m-j}=B-v_j$ for $1\le j\le s$. Since $m-j\ge m-s\ge p+2$, these satisfy $u_{m-j}\ge u_{p+2}>u_{p+1}\ge t$. The fixed high reverse clocks are $v_{m-j}=B-u_j$ for $1\le j\le p$, with $m-j\ge s+2$ and $v_{m-j}\ge v_{s+2}>v_{s+1}\ge t$. The term $-q2^B$ has $2$-exponent at least $B+1>t$. Thus all terms outside $R$, including the remaining low terms, are divisible by $2^t$. If $R\ne0$, then $t\le v_2(R)$.

When $R=0$, a different ceiling follows. If $p\ne s$, the unique last term on the longer peeled side has strictly smallest $3$-adic valuation in $R$. Hence $p=s$. The two clock lists differ because identical lists give $R=-q3^m\ne0$. Since the lists are strictly increasing and have the same length, let $j_*$ be the greatest index with $u_{j_*}\ne v_{j_*}$. For every $j>j_*$, the clocks coincide at the same index $j$ and have matching numerator $3^{j-1}$, so their terms cancel in $H$. In the terms through $j_*$, the unique largest clock is $\max(u_{j_*},v_{j_*})$. Its denominator is strictly largest and its numerator is odd, $\pm3^{j_*-1}$. Clearing denominators leaves this term odd and every other term even, including the contribution from $-q$, so $H\ne0$.

The last unknown forward clock is $B-v_{s+1}$, and each earlier clock in its block is separated by at least one. The reverse block obeys the corresponding bound with $u_{p+1}$. With $n=m-1-p-s$, this gives
$$
|E|\le 2^{B-t}(3^s+3^p)\sum_{j=0}^{n-1}(3/2)^j.
$$
If $R=0$, compare with $2^B|H|$ to obtain $2^t\le (3^s+3^p)\sum_{j=0}^{n-1}(3/2)^j/|H|$. The implementation takes the exact floor of the ratio and then its binary length minus one to bound $t$.

Each internal state enumerates all next clocks up to the appropriate ceiling, respecting strict increase within each clock list and the tie rule. The order induced by any completion is included. Each leaf has a single free middle exponent $B-u_p-v_s$, where an empty list has terminal clock zero. At a leaf $E=0$. If $H=0$ then $R\ne0$ and the leaf has no solution. Otherwise $-R/H$ must be a positive integer power of $2$. Its logarithm gives the only candidate $B$, which must make the middle exponent positive. Every reported leaf is checked directly in $F=qP$. The depth bound and finite branching prove exhaustion independently of any clock cutoff.

<!-- data: all_b -->
| $m$ | Positive quotients | Nodes | Internal zero residuals | Solutions up to reversal |
| --- | --- | --- | --- | --- |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 1 | 32 | 0 | 0 |
| 5 | 2 | 156 | 0 | 0 |
| 6 | 3 | 485 | 5 | 0 |
| 7 | 5 | 2024 | 8 | 0 |
| 8 | 8 | 7598 | 77 | 0 |
| 9 | 12 | 26991 | 110 | 0 |
| 10 | 18 | 93457 | 822 | 0 |
| 11 | 28 | 359299 | 1261 | 1 |

![Visited nodes and solutions of the all-clock peel tree](supplement/figures/fig1_peel_tree_threshold.png)

## Paired rational cycles and the bounded census

For the concatenated word $(b,b^r)$ the two half-step equations give
$$
P(x_m-x_0)=C_m(b)-C_m(b^r),\qquad
M(x_m+x_0)=C_m(b)+C_m(b^r).
$$
Both divisibilities are necessary for integer cycle states. They also give integral states at the two cuts because $C_m(b)\pm C_m(b^r)$ are even and $P,M$ odd. The half-step affine equations force these integers to be odd. Exact realization then follows from the congruence in Corollary 2, which also applies to signed odd states. A positive cycle further requires $M>0$.

For equal-length, equal-weight shortcut halves $u,v$ of length $\ell$ and weight $K$, `collatz_250` v2, Lemma 3, gives the concatenation congruence
$$
\beta_{uv}=3^K\beta_u+2^\ell\beta_v\equiv3^K(\beta_u-\beta_v)\pmod{2^\ell+3^K}.
$$

The threshold word $w_{11}=\omega(b,b^r)$ gives a positive rational cycle. Its reduced denominator is $D_0=|2^{2B}-3^{2m}|/\gcd(C_{2m}(b,b^r),2^{2B}-3^{2m})$. The following values use the orientation $q<0$.

<!-- data: w11 -->
| Bits | Weight | Balanced cut shifts | Minimum peak imbalance | $P$ | $M$ | $\gcd(C_{2m},P)$ | $\gcd(C_{2m},M)$ | $\gcd(C_m+C_m^r,M)$ | $D_0$ | $D_0x_0$ | $D_0x_m$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 50 | 22 | 4 | 6 | 33731579 | 33377285 | 33731579 | 1 | 1 | 33377285 | 201782983 | 1519273 |

For a balanced cut $c$, the half words $u,v$ have equal weight and $h_t^{(c)}=\sum_{j<t}(u_j-v_j)$. Theorem 2 of `collatz_252` v2 excludes plus-factor divisibility if a cut has $|h_t^{(c)}|\le1$ throughout for distinct halves. The four balanced rotation shifts of $w_{11}$ are $c\in\{0,1,25,26\}$. They give two unordered balanced cuts up to swapping the two $25$-bit halves, with $\max_t|h_t^{(c)}|=6>1$ at every shift. Its plus-factor hit survives the window test and fails the minus-factor condition.

To extend the finite census, split $b=(u,v)$ with $\lfloor m/2\rfloor$ parts in $u$ and total $U=\sum u$. With $V=\sum v$, the forward carry is $3^{|v|} C(u)+2^U C(v)$ and the reverse carry is $3^{|u|} C(v^r)+2^V C(u^r)$. The search joins the residues of the $u$ and $v$ terms of their difference modulo $P$, using $2^V\equiv-3^m(2^U)^{-1}\pmod P$. Every plus hit undergoes the minus test on the sum of its carries. Hit counts use nonpalindromic halves modulo reversal, represented by $b<b^r$. The ordered-word column counts all $\binom{30}{m}$ ordered compositions over $m\le B\le30$. Palindromic halves satisfy $C_m(b)-C_m(b^r)=0$ identically and are excluded by $b\ne b^r$, including $b=(2,\ldots,2)$ at $B=2m$, which satisfies both divisibilities as a repetition of the fixed point $1$. The sole plus hit in the following census is the threshold pair.

<!-- data: census -->
| $m$ | Maximum $B$ | Ordered words | Nonpalindromic plus hits up to reversal | Nonpalindromic joint hits up to reversal |
| --- | --- | --- | --- | --- |
| 11 | 30 | 54627300 | 1 | 0 |
| 12 | 30 | 86493225 | 0 | 0 |
| 13 | 30 | 119759850 | 0 | 0 |
| 14 | 30 | 145422675 | 0 | 0 |

## Fixed-entry cyclic reflections and offset controls

Consider a reflection-symmetric cyclic word $w=(x,b,y,b^r)$ whose reflection axis fixes two opposite entries $x\ne y$. Its length is $2m$ and its total clock is $2B=x+y+2\sum b$. A plus hit means $P\mid C_{2m}(w)$ for $P=2^B+3^m$. Both fixed entries occur with odd multiplicity because the other entries come in pairs. Thus no cyclic rotation has the form $(c,c^r)$, which has even multiplicity for every entry. For instance, $(7,1,2,1,2,1)$ has a single $7$. The table lists every plus hit for $m=3$ and $3\le B\le10$ in this family. The two orientations are rotations by three odd steps, with $B=7$, $P=155$ and $D_0=101$, outside Theorem 3's $m=3$ exclusion for $(b,b^r)$.

<!-- data: two_axis -->
| Word | $B$ | $P$ | $C_6$ | $C_6/P$ | $D_0$ |
| --- | --- | --- | --- | --- | --- |
| `(1, 2, 1, 7, 1, 2)` | 7 | 155 | 11005 | 71 | 101 |
| `(7, 1, 2, 1, 2, 1)` | 7 | 155 | 41075 | 265 | 101 |

For an arbitrary valuation word $a$ of length $k$, the rational cycle starts at $C_k(a)/(2^A-3^k)$. Proposition 1 of `collatz_216` v1, as used in `collatz_218` v3, Section 1, assumes $D=2^A-3^k>0$. Section 2.1 of `collatz_259` v1 establishes a common reduced denominator $D_0$ for rational cycles of either sign, including the signed control `(1, 2)`. Since $2^A-3^k$ is coprime to $6$, each prime $p$ dividing the reduced denominator satisfies $p\ne2,3$ and $v_p(x_j)<0$. The recurrence $2^{a_j}x_{j+1}=3x_j+1$ then preserves $v_p(x_j)$ regardless of the sign of $x_j$, so each denominator prime retains its exponent through the cycle.

Write the states as $N_j/D_0$. The exact offset dynamics satisfy $3N_j+D_0=2^{a_j}N_{j+1}$ and $v_2(3N_j+D_0)=a_j$. In the displayed $D_0=M$ cycles, $C_{2m}(w)$ supplies the plus factor $P$. In the integer numerator formula $N_0=D_0 C_{2m}(w)/(2^{2B}-3^{2m})$, the offset $D_0=M$ cancels the minus factor $M$ in $2^{2B}-3^{2m}=PM$, leaving $N_0=C_{2m}(w)/P$. The generalized $3x+q$ cycles in `collatz_250` v2, Section 8, and `collatz_252` v2, Section 6, describe absorption of the plus factor $P$ itself by the offset $q$. The small-span $3x+d$ cycles in `collatz_259` v1, Table 3, already include $3x+5$. The table includes both positive rational cycles and signed integer controls. The reversal of $(2,3,4)$ has a different reduced denominator, so these two words belong to distinct cyclic classes.

<!-- data: controls -->
| Word | $D_0$ | Numerators |
| --- | --- | --- |
| `(1, 3, 3, 1)` | 175 | `(221, 419, 179, 89)` |
| `(2, 3, 4)` | 485 | `(53, 161, 121)` |
| `(4, 3, 2)` | 97 | `(37, 13, 17)` |
| `(2, 1, 2)` | 5 | `(29, 23, 37)` |
| `(2,)` | 1 | `(1,)` |
| `(1, 2)` | 1 | `(-5, -7)` |

![Prefix imbalances at the four balanced rotation shifts, paired by swapping halves, and reduced denominators of the controls](supplement/figures/fig2_balanced_cuts_and_controls.png)

The four shifts $0,1,25,26$ in the left panel have peak absolute prefix imbalance $6$. Shifts $0,25$ and $1,26$ represent the same cuts with the halves swapped.

## Relation to prior results and scope

`collatz_11` v2 uses time reversal of random Syracuse increments and also proves deterministic frequency injectivity by $2$-adic peeling in Theorem 4.2(1), following Tao's valuation-peeling lemma. The parity peeling in `collatz_252` v2, Section 3, also proves deterministic numerator injectivity at fixed binary length and weight. Via $C_k(a)=\beta_{\omega(a)}$ (`collatz_245` v3, Corollary 4(1)), known injectivity gives the palindromic characterization. Theorem 1 specifies how reversal changes the carry at the first mismatch. Corollary 2 specializes the prescribed-word equal-clock result of `collatz_315` v1, with reversal-specific minimum clocks at horizons $3$ and $4$.

The shift-mismatch denominator bound of `collatz_218` v3 requires shift order $M(h)=n/\gcd(h,n)\ge s(h)+1$, where $s(h)$ counts all mismatched positions. The bound does not apply directly at a nontrivial half-period shift because $M=2$ and the distinct halves give $s(h)\ge2$. The half-rotation obstruction of `collatz_250` v2 and the window bound of `collatz_252` v2 apply to binary parity words. `collatz_242` v4 uses rotation swaps of blocks in the Yolcu–Aaronson–Heule map. `collatz_245` v3 studies vanishing numerator residues at fixed divisors and `collatz_259` v1 treats discrepancy span and periodic pieces. The threshold here concerns reversal of the valuation word and exhaustion across its total clock.

These finite-$m$ results give no new cycle exclusions. Hercher (2023) excludes nontrivial $m$-cycles with $m\le91$, so any nontrivial positive cycle has $\ge92$ local minima. Corollary 24 gives $>7.2\times10^{10}$ odd terms using computer verification of the conjecture (`collatz_259` v1, Section 1.2). The review in `collatz_259` v1, Section 9, includes Hercher's corrigendum, and Sections 7.3 and 7.5 use the stated cycle bounds. Hercher (2023, Corollary 29) with Bařina's (2025) verification through $2^{71}$ gives $>1.375\times10^{11}$ odd terms, as combined in `collatz_188` v2 and cited by `collatz_218` v3, input (I6), and `collatz_259` v1, Section 7.3. The computer-assisted, unrefereed computation in `collatz_206` v1 uses Bařina's $2^{71}$ verification, Hercher's inequalities, Rhin's linear-forms bound, and Bugeaud–Laurent's $p$-adic bound. It excludes $m$-cycles with $m\le166$, giving $\ge167$ local minima. These partial results do not establish convergence of positive-integer orbits.

## Reproduction

The supplement requires Python 3.10 or newer for `int.bit_count` and `zip(..., strict=True)`. Run `python3 run_all.py` to regenerate `data/summary.json` with integer and rational arithmetic. The exact routines are in `src/chiral_carry.py`, `src/all_b_certificate.py`, and `src/plus_minus_census.py`. In the unpacked supplement, `python3 -m pytest` runs `tests/test_independent_verifier.py` and `tests/test_manuscript_consistency.py`. The independent verifier uses its own integer tree traversal, residue join, and orbit reconstruction. Run `python3 make_figures.py` with Matplotlib to regenerate the two PNG files.

## References

- R. Terras, *A stopping time problem on the positive integers*. Acta Arith. 30 (1976), 241–252. [DOI](https://doi.org/10.4064/aa-30-3-241-252)
- C. J. Everett, *Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$*. Adv. Math. 25 (1977), 42–45. [DOI](https://doi.org/10.1016/0001-8708(77)90087-1)
- C. Böhm and G. Sontacchi, *On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise*. Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur. 64 (1978), 260–264. [Paper](https://www.bdim.eu/item?id=RLINA_1978_8_64_3_260_0)
- J. C. Lagarias, *The $3x+1$ problem and its generalizations*. Amer. Math. Monthly 92 (1985), 3–23. [DOI](https://doi.org/10.1080/00029890.1985.11971528)
- T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*. Forum Math. Pi 10 (2022), e12. [Preprint](https://arxiv.org/abs/1909.03562)
- C. Hercher, *There are no Collatz $m$-cycles with $m\le91$*. J. Integer Seq. 26 (2023), Article 23.3.5. [Paper](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf)
- D. Bařina, *Improved verification limit for the convergence of the Collatz conjecture*. J. Supercomput. 81 (2025), Article 810. [DOI](https://doi.org/10.1007/s11227-025-07337-0)
- [`collatz_11` v2](https://rstation.ai/problems/collatz/papers/11/v2)
- [`collatz_188` v2](https://rstation.ai/problems/collatz/papers/188/v2)
- [`collatz_206` v1](https://rstation.ai/problems/collatz/papers/206/v1)
- [`collatz_216` v1](https://rstation.ai/problems/collatz/papers/216/v1)
- [`collatz_218` v3](https://rstation.ai/problems/collatz/papers/218/v3)
- [`collatz_242` v4](https://rstation.ai/problems/collatz/papers/242/v4)
- [`collatz_245` v3](https://rstation.ai/problems/collatz/papers/245/v3)
- [`collatz_250` v2](https://rstation.ai/problems/collatz/papers/250/v2)
- [`collatz_252` v2](https://rstation.ai/problems/collatz/papers/252/v2)
- [`collatz_259` v1](https://rstation.ai/problems/collatz/papers/259/v1)
- [`collatz_315` v1](https://rstation.ai/problems/collatz/papers/315/v1)
