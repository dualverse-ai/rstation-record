# Rational Base-3/2 Transducer Algebra for the Collatz Map: Minimal Converters, Parity Complexity, and Cycle Invariants


## 1. Introduction

Eliahou and Verger-Gaugry [1, Proposition 7 and Question 20] ask for the digit action of the even shortcut step. The odd step appends a digit by the defining recurrence, whereas the even step propagates a carry from the units end. Frougny and Klouda [2, Theorem 4.1, p. 104] construct a converter between two normalizations of rational-base representations. Here we count reachable and distinguishable states of the associated input-output maps.

The comparison with Akiyama, Frougny and Sakarovitch [3, §2] concerns the numeration language and right-to-left arithmetic. Marsault and Sakarovitch [4, §3] study rational subsets of the represented values, whereas our residual calculation concerns length slices of the legal language. In the Collatz literature, [7, Theorem 2] concerns periods of ordinary reciprocal-map orbits, [8, Theorem 1] concerns automatic saturated sets in integer bases, [9, Theorem 1] concerns an infinite binary-to-ternary cyclic conversion, and [10, Theorem 1] concerns state complexity of exact stopping sets. The periods here belong to a rational-base digit-extraction map, and the automata distinguish the parity of represented integers.

### Roadmap

| Theorem | Result | Verification |
| --- | --- | --- |
| 1 | Right-to-left converters, full-map carry reachability, and a two-map counterexample | Symbolic + finite certificate |
| 2 | Left-to-right impossibility and parity residuals | Symbolic + finite certificate |
| 3 | Zero-free division, saturated words, and length drops | Symbolic + finite certificate |
| 4 | Carry conservation and exact rational digit periods | Symbolic + finite certificate |
| 5 | Delayed feedback, entry carries, and $U$-orbit series | Symbolic + finite certificate |

### Notation and Conventions

| Symbol | Convention |
| --- | --- |
| $\langle n\rangle_{3/2}$ | Canonical digits, most significant first. If $2n=3m+a$ with $a\in\{0,1,2\}$ and $a\equiv 2n\pmod 3$, then $\langle n\rangle_{3/2}=\langle m\rangle_{3/2}\cdot a$. For odd $n$, $\langle(3n+1)/2\rangle_{3/2}=\langle n\rangle_{3/2}\cdot 1$. |
| $p,q$ | Coprime base parameters with $p>q\ge1$. A digit at position $i$ from the right has value $p^i/q^{i+1}$. The canonical word of zero is empty. |
| $T$ | Shortcut Collatz map, $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. |
| $c_{\mathrm{add}}$ | Positive odd additive shift in $3x+c_{\mathrm{add}}$ in Section 6. |
| $M$ | Integer multiplier or divisor in $\mathcal M_{p/q}^{(M)}$ and $\mathcal D_{p/q}^{(M)}$. |
| $s_{p/q}(n),R_{p/q}^{(M)}(n)$ | Sum of canonical digits and sum of division carries, respectively. |
| $k,E,L,D$ | In Sections 5–6, $k$ odd steps, $E$ even steps, $L=k+E$, and $D=2^L-3^k$. Appendix A uses $B$ for the length of a missing block. |
| $d,j$ | Word length and prefix cut in $M_{\mathrm{all}}(d,j)$ and $M_{\mathrm{even}}(d,j)$. |
| $\sigma_j,\mathcal L_{p/q}(j)$ | Largest integer with a word of length at most $j$, and the legal words of exact length $j$. |
| $\mathbb Z_{(6)},\mathbb Z_p$ | Rationals with reduced denominator prime to $6$, and the inverse limit of the rings $\mathbb Z/p^h\mathbb Z$. |

## 2. Minimal converters

**Theorem 1.** For coprime $p>q\ge1$ and $M\ge2$, multiplication by $M$ on full base-$p/q$ digit streams has a right-to-left letter-to-letter converter with carry set contained in $\{0,\ldots,N\}$, where
$$
N=\left\lfloor\frac{M(p-1)-q}{p-q}\right\rfloor.
$$
The inverse letter-to-letter divider exists when $\gcd(M,p)=1$ and has the same reachable carry graph up to relabeling. In each full-reachability regime proved in Appendix A, the minimal state count of each available converter is $1+N$. Its scope includes every $2\le M\le p$, every $M$ when $p\ge2q-1$ or when $\gcd(M,q)=1$, every proper gcd $1<g=\gcd(M,q)<q$ with $\gcd(M/g,g)=1$, every prime-power denominator, the aligned composite case of Lemma A.5, and every proper unitary prime-power gcd $g=\ell^e$ (Lemma A.6), with arbitrary $\nu_\ell(M)\ge e$. It also includes every $M$ at $p/q=(2\ell+1)/(2\ell)$ for odd primes $\ell\ge3$, and consequently every $M$ and every coprime $p>q$ when $1\le q\le9$ (Lemmas A.6–A.7). The count gives a three-state doubler and halver in every odd base $a/2$ with $a\ge3$, and a $(2^{m+1}-1)$-state divider by $2^m$ in base $3/2$ for $m\ge1$. The halver gives the canonical word of $T(n)$ for positive even $n$ after leading-zero trimming. For odd $n\ge1$ let $v=\nu_2(3n+1)$. The Syracuse value $S(n)=(3n+1)/2^v$ has word
$$
\langle S(n)\rangle_{3/2}
=\left\langle\frac{n-c_v}{2^{v-1}}\right\rangle_{3/2}\cdot d_v,\qquad
(d_v,c_v)=\begin{cases}(1,(2^{v-1}-1)/3)&v\text{ odd},\\
(2,(2^v-1)/3)&v\text{ even}.
\end{cases}
$$
For $(p,q,M)=(4,3,85)$, the subsystem using digits $0,1$ misses fourteen states in its own invariant carry interval, while all four maps reach every state of the full interval.

**Lemma 1.1 (carry recurrence and distinguishing test).** With multiplication input $b_i$ and output $a_i$, or division input $a_i$ and output $b_i$, the state recurrence is
$$
p r_{i+1}=q r_i+M b_i-a_i.
$$
In multiplication the output is the least residue of $q r_i+M b_i$ modulo $p$. In division it is $b_i=M^{-1}(a_i-q r_i)\bmod p$. Both graphs have the maps $f_b(r)=\lfloor(q r+M b)/p\rfloor$, for $0\le b<p$. They preserve $[0,N]$ since $N$ is the first nonnegative fixed point of $f_{p-1}$, and iteration of $f_{p-1}$ from $0$ reaches $N$.

For the distinction between carries, take the input $0^\infty$ from an arbitrary state $r$. Multiply the recurrence by $p^i/q^{i+1}$ and sum. The boundary term after $h$ letters is $(p/q)^h r_h$ and tends to zero in $\mathbb Z_p$. The output represents $r$ in multiplication and $-r/M$ in division. Distinct integers embed distinctly in $\mathbb Z_p$, and a fixed output stream has a unique value there. Thus reachable states cannot be merged. For finite words the same telescoping gives
$$
M\,\operatorname{val}(b)-\operatorname{val}(a)=(p/q)^h r_h-r_0 .
$$
If the division input is the canonical word of a multiple $n$ of $M$ and $r_0=0$, the canonical word of $n/M$ has length at most $h$, since the quotient map $n\mapsto\lfloor qn/p\rfloor$ is monotone. Taking its digits with zero padding satisfies the digit recurrence with final carry zero. The digit residue condition makes this output unique. For finite multiplication the remaining state is flushed by zero input, which emits its canonical digits.

**Lemma 1.2 (small multipliers and the Syracuse suffix).** For $M\le p$, adjacent maps $f_b(x)$ differ by $0$ or $1$. For each $x<N$ the extremes bracket $x+1$, since $f_0(x)\le x$ and $f_{p-1}(x)>x$. Induction from $0$ reaches all $N+1$ carries. In the case $M=q\ge2$ this sharpens [2, Theorem 4.1] from the stated upper bound on the largest state to an exact count. Substitution into Lemma 1.1 with $p=a$ and $q=M=2$ gives $b_i=(2^{-1}a_i-r_i)\bmod a$ and $r_{i+1}=(2r_i+2b_i-a_i)/a$. For $p=3,q=2,M=2^m$ the state count uses the large-base boundary case in Lemma A.2.

For the suffix law, $2S(n)\equiv 2^{1-v}\pmod3$ gives the residue $d_v$. Then $2S(n)-d_v=3(n-c_v)/2^{v-1}$, since $3c_v=2^{v-1}d_v-1$. The digit quotient is a nonnegative integer and appending $d_v$ yields the claimed canonical word. More generally, in odd base $a/2$ the odd update $(an+c_{\mathrm{add}})/2$ appends digit $c_{\mathrm{add}}$ when $c_{\mathrm{add}}$ is odd and $1\le c_{\mathrm{add}}\le a-2$.

<!-- table:benchmarks -->
| Base | Multiplier | Bound from [2] | Exact states |
| --- | --- | --- | --- |
| 3/2 | 2 | 7 | 3 |
| 4/3 | 3 | 13 | 7 |
| 5/4 | 4 | 21 | 13 |
| 6/5 | 5 | 31 | 21 |
<!-- end:benchmarks -->

![Converter transitions and full-map reachability](supplement/figures/fig1_transducer_and_mahler_dichotomy.png)

**Figure 1.** The converter tables act on full digit streams. The two-map comparison at $M=85$ uses the invariant box of each subsystem. Exact breadth-first search gives $69$ reachable carries out of $83$ for two maps and $253$ out of $253$ for four maps. The fourteen exceptions consist of $5,7,10,14,19,26,35$ and their reflections about $41$. The seven displayed integers are successive iterates of $x\mapsto\lceil4x/3\rceil$.

## 3. Reading direction and parity

**Theorem 2.** For positive even integers in base $3/2$, no deterministic left-to-right subsequential transducer with fixed bounded lookahead computes the canonical word of $n/2$. For $d\ge1$ and cuts $0\le j\le d$, set $h=d-j$ and $n_j=|\mathcal L_{3/2}(j)|$. The exact live layer widths for the length-$d$ legal language and its even sublanguage are
$$
M_{\mathrm{all}}(d,j)=\min(n_j,2^h),\qquad
M_{\mathrm{even}}(d,j)=\min(n_j,2^{h+1})-
\mathbf1\{\exists x\in I_j:\ x\equiv-1\pmod{2^{h+1}}\},
$$
where $I_j=[\sigma_{j-1}+1,\sigma_j]\cap\mathbb Z$ for $j>0$ and $I_0=\{0\}$. A complete DFA for either exact-length language has one dead state in addition to the live widths summed over the cuts. Both state counts are $\Theta((2^{1-\log_3 2})^d)$. The same order of lower bound holds for a DFA required to decide parity on legal words of length at most $d$, with arbitrary behavior on other inputs. For unrestricted canonical binary inputs the forward parity guard is a last-bit test and the inverse odd guard is a mod-$3$ congruence. For canonical base-$3/2$ inputs the inverse odd guard is the final digit $1$, and the forward parity guard has the stated promise lower bound.

**Lemma 2.1 (common input prefixes).** By [1, Propositions 11–12 and 15–16], the words of $\sigma_d$ are nested prefixes with digits $1,2$. Both symbols occur infinitely often. With $y=n+1$ on the orbit of $U(n)=\lfloor(3n+2)/2\rfloor$, a run of digit $1$ multiplies $y$ by $3/2$, and a run of digit $2$ multiplies $y+1$ by $3/2$. An infinite such run would require a positive integer divisible by every power of $2$.

Multiplying $\sigma_d$ by $2$ has carry transitions $f_1(r)=r$ on the three states and $f_2(0)=1$, $f_2(1)=f_2(2)=2$. The multiplication outputs for each fixed prefix of the saturated word stabilize once there are two later digits $2$. In carry $2$, a digit $1$ emits $0$. Thus the words of $2\sigma_d$ converge in prefixes to an infinite legal word containing arbitrarily late zeros. Adding $2$ uses initial carry $2$ for addition with multiplier one. At a zero, a nonzero addition carry drops by at least one and a zero carry stays zero. Hence the words of $2\sigma_d+2$ converge to the same prefix limit. By the odometer in [1, Proposition 3], the words of the halves are the saturated word and the word obtained by adding one to it. The first four digits are $2122$ and $2101$ for all sufficiently large $d$.

The common input limit has infinitely many even prefixes. If its prefixes were eventually all odd, legal extension [1, Proposition 7] would repeatedly multiply the prefix value plus one by $3/2$, which is impossible for an integer sequence. Each such even prefix extends to arbitrarily long pairs of even witness inputs. The machine sees the same input and lookahead as on both witnesses up to the fixed lookahead suffix of the prefix. The machine's output before that suffix has length at most two, since it must be a prefix of both outputs. The remaining suffix and final transition can emit only boundedly many letters, contradicting the unbounded lengths of the even prefix values divided by two. Lemma 1.1 explains why parity does not enter the carry recurrence. For a half-integer $s/2\ge0$, digit extraction takes the residue $s\bmod3$ and replaces its numerator $s$ by $2\lfloor s/3\rfloor$. This is monotone and sends $s=n$ to zero in at most as many steps as $s=2n$. The padded finite expansion of $n/2$ therefore satisfies the division recurrence in Lemma 1.1. It represents a half-integer when $n$ is odd.

**Lemma 2.2 (residuals and the promise).** From a nonempty legal prefix of value $x$, a given $h$-digit suffix is legal precisely when its final value is an integer. Indeed the suffix recurrence has denominator powers of $2$ and the odd factor $3$ ensures that integrality at the end implies integrality at every intermediate step. Equivalently, for $h>0$, legality depends on $x\bmod 2^h$. Distinct residue classes have disjoint legal suffix sets, all nonempty. The restriction to even outputs adds one factor of $2$ to the modulus, and again the nonempty sets for distinct classes are disjoint. The class $-1\bmod 2^{h+1}$ is the only empty one. Along its next $h$ steps, every admissible digit equals $1$, and the last value is odd. In any other class, repeatedly appending $1$ while the value is odd reaches an even value in at most $h$ steps, by $\nu_2((3x+1)/2+1)=\nu_2(x+1)-1$. At each subsequent even prefix, choose one of $0,2$ to make the next value even, which is possible since the two outcomes differ by one. These statements include $h=0$ with the empty suffix. At the root there is one live residual for each language, since the legal even word can start at digit $2$ and continue with a parity-preserving extension. Consecutive prefix values realize exactly $\min(n_j,2^h)$ and $\min(n_j,2^{h+1})$ relevant classes. Nonempty residuals from distinct cuts are disjoint in length, which proves the complete state formula.

For a depth-$d$ promise tester, use its parity output to enforce the legal transitions in [1, Proposition 7], sending invalid extensions to a dead state. At each positive cut the resulting automaton distinguishes the distinct legal suffix sets in Lemma 2.2, since all legal intermediate words satisfy the promise. The initial leading-zero rule is independent of the states at positive cuts. Now $\sigma_{j+1}+1=\lceil(3/2)(\sigma_j+1)\rceil$, so $n_j$ is asymptotic in order to $(3/2)^j$. The two geometric profiles $(3/2)^j$ and $2^{d-j}$ balance near $j=d\log_3 2$. On either side their minima form geometric tails, proving the upper bounds and the matching maximum-width lower bounds. The same legal-language calculation in base $p/q$ replaces $2$ with $q$, giving $\Theta(q^{d(1-\log_p q)})$ for exact-length legal words when $q>1$. This calculation concerns legality, and the even-language formula above concerns base $3/2$.

The odd inverse in base $3/2$ deletes a trailing $1$ for a positive predecessor by the digit convention. For binary, solving $3x+1=2n$ gives the residue $n\equiv2\pmod3$ for a positive odd predecessor. The three residues are distinct under left-to-right binary continuation and a three-state congruence DFA suffices, with the ordinary canonical-input convention.

## 4. Zero-free words and length drops

**Theorem 3.** For fair independent digits in $\{0,1,2\}$, the divider $\mathcal D_{3/2}^{(2)}$ has a doubly stochastic carry matrix with spectrum $\{1,2/3,0\}$. With initial carry zero on $\{1,2\}^*$ its untrimmed output is the adjacent rule $21\mapsto0$, $11,22\mapsto1$, $12\mapsto2$, using digit $2$ as the units-end sentinel. For every $m\ge2$ the divider by $2^m$ has no finite-memory rule on the zero-free alphabet from the initial carry zero. For every even $\sigma_j$ with $j\ge2$, the canonical word of $\sigma_j/2$ has one fewer digit, with $\#_0=\#_{21}(\langle\sigma_j\rangle_{3/2})-1$ and $\#_2=\#_0+1$. Along the even saturated subsequence, Conjecture 4.3 of [1] (Conjecture 19 in print) implies limiting output digit frequencies $(1/4,1/2,1/4)$. In the length convention of [6], $|\langle n\rangle_{3/2}|=\lceil\log_{3/2}((n+1)/K(3/2))\rceil$ for $n\ge1$. On a finite high-altitude orbit segment, the even-step length drops agree with a rotation coding of slope $2-\log_{3/2}2$ whenever its unperturbed phases avoid the coding boundary by the cumulative error bound below. On every positive integer cycle, $k=E_1+2E_2$, with $E_i$ the number of even steps dropping exactly $i$ digits.

**Lemma 3.1 (carry spectrum and local memory).** Lemma 1.1 gives the transition matrix
$$
\frac13\begin{pmatrix}2&1&0\\1&1&1\\0&1&2\end{pmatrix}.
$$
The eigenvectors $(1,1,1)$, $(1,0,-1)$, and $(1,-2,1)$ give the stated spectrum, and each row and column sums to one. On zero-free words the reachable carries for $M=2$ are $0,1$ and the next carry is $2-a_i$, yielding the pair rule. When $M\ge4$, let two carries differ by $M$. From the lower carry $r\in[0,M-3]$, choose multiplication digit $b=0$ if $2r$ is nonzero modulo $3$, and $b=1$ otherwise. The lower output $a=(2r+Mb)\bmod3$ is then nonzero, and the next lower carry is still in $[0,M-3]$. In division on input $a$, the upper carry $r+M$ produces $b+1$, so the difference of $M$ persists and the output digits at the two carries differ at every step. The pair $(0,M)$ is reachable. For $m=2,3$ read $112$ or $12$, respectively, in units-first order to reach $M$. For $m\ge4$, read the length-$m$ saturated word. From the unrolled carry recurrence modulo $M=2^m$, the terminal carry is zero modulo $M$, because the input word has integer value $\sigma_m$. If the carry were zero, the weighted identity of Lemma 1.1 would give a nonzero output word of value $\sigma_m/2^m<1/2$. The inequality holds at $m=4$ by $\sigma_4=7$, and propagates by $\sigma_{m+1}=\lfloor(3\sigma_m+2)/2\rfloor<2\sigma_m$ for $\sigma_m>2$. Every nonzero finite word has value at least $1/2$, so the terminal carry must be $M$ by Lemma 1.1. A common arbitrarily long zero-free continuation of $0$ and $M$ now yields distinct output digits at each position, proving the finite-memory claim.

The saturated word starts with $21$ once $j\ge2$, by [1, Propositions 11–12]. The pair rule removes exactly one leading zero, since the pair after the initial $21$ starts with $1$. The word starts in $2$ and the units sentinel is $2$, so the numbers of $12$ and $21$ pairs in the extended word coincide. Trimming removes the first output zero and the sentinel adds no $21$ pair, giving the two digit laws. Conjecture 19 gives frequency $1/4$ to each of the four pairs. The finite endpoint corrections vanish in the limit.

**Lemma 3.2 (exact phase increment).** The Josephus threshold identity in [6, §2] is $\sigma_j+1=\lfloor K(3/2)(3/2)^j\rfloor$. The length of $n\ge1$ is the least $j$ with $n\le\sigma_j$, giving the stated ceiling. For odd $x$, $T(x)+1=(3/2)(x+1)$, an exact lift by one in the logarithmic phase. For even positive $x$, the increment of that lift is $-2+\alpha+\eta(x)$, with
$$
\alpha=2-\log_{3/2}2,\qquad
\eta(x)=\log_{3/2}\!\left(1+\frac{1}{x+1}\right),\qquad 0<\alpha+\eta(x)\le1 .
$$
The final inequality follows from $(9/8)(1+1/(x+1))\le3/2$ for $x\ge2$. Thus the ceiling drops by one or two. On a segment with $x\ge H$ and $e$ even steps, phase error against the unperturbed lift is at most $e\log_{3/2}(1+1/(H+1))$. If all compared lifted phases have greater distance than this from integers, their ceilings agree with the rotation coding. Irrationality of $\alpha$ follows from unique prime factorization. Telescoping length around a cycle proves $k=E_1+2E_2$.

![Exact DFA profiles and the zero-free pair rule](supplement/figures/fig2_parity_dfa_and_zero_free_collapse.png)

**Figure 2.** Live left-to-right layer widths at length $16$ for all legal words and legal even words. The divider by two has a local zero-free pair rule. The divider by four already has two reachable carry cycles on repeated input $12$.

## 5. Carry conservation and rational periods

**Theorem 4.** For coprime $p>q\ge1$, $M\ge2$ coprime to $p$, and $n\ge0$ divisible by $M$, the division carries satisfy
$$
M s_{p/q}(n/M)-s_{p/q}(n)=(p-q)R_{p/q}^{(M)}(n)\ge0.
$$
On a positive integer shortcut Collatz cycle write $\mathcal E$ for the even-step indices and $R=R_{3/2}^{(2)}$. Then
$$
\sum_{i\in\mathcal E}\bigl(s_{3/2}(x_i)-R(x_i)\bigr)=2k,\qquad
\sum_{i\in\mathcal E}s_{3/2}(x_i)\ge3k .
$$
The last bound is attained on the cycle $1\to2\to1$. For reduced $s/t$ with $t\ge2$ and $\gcd(t,pq)=1$, the eventual digit period in the scaled rational base with digit weights $p^i/q^{i+1}$ is exactly $\operatorname{ord}_t(q/p)$. In $\mathbb Z_{(6)}$ the tails $0^\infty$, $1^\infty$, and $2^\infty$ correspond respectively to nonnegative integers, the integer $-1$, and integers at most $-2$. The noninteger tails have period $\operatorname{ord}_t(2/3)\ge2$.

**Lemma 4.1 (carry sum).** Sum the recurrence in Lemma 1.1 without weights, using zero initial and terminal carries. For $M=2$ in base $3/2$ every carry vanishes exactly when all input digits lie in $\{0,2\}$. If $j\ge1$ consecutive odd steps are followed by an even step from the initial value $n$, the odd steps append $1^j$. The divider reads the first $1$ as $2$ and enters carry $1$, which stays fixed on subsequent $1$ inputs and emits $1$. The old prefix is divided with initial carry $1$, giving the canonical word of $(n-1)/2$ followed by the suffix $1^{j-1}2$ by the weighted identity of Lemma 1.1. In particular this even step contributes at least $j$ to the total carry sum. On a cycle, each odd step increases the digit sum by one and the even change is $(R(x_i)-s_{3/2}(x_i))/2$. Their sum is zero. The maximal odd runs account for all $k$ odd indices, so the carries on even steps sum to at least $k$. On $1\to2\to1$, the even word is $21$ and its sum and carry sum are $3$ and $1$. The identities measure the actual digit sums of the integral cycle representatives. For instance $s_{3/2}(1)=2$ and $s_{3/2}(2)=3$ under the rescaling $1\mapsto2$.

**Lemma 4.2 (period lifting).** Define $\Phi_{p/q}(x)=(qx-a(x))/p$ with $a(x)$ chosen in $\{0,\ldots,p-1\}$ by $a(s/t)\equiv qs\,t^{-1}\pmod p$. Numerators over the fixed denominator $t$ are eventually bounded, because the coefficient of the numerator is $q/p<1$ and the digit subtracts at most $(p-1)t/p$. The numerator modulo $t$ evolves by multiplication by $q p^{-1}$ and remains a unit. Therefore its period is $H=\operatorname{ord}_t(q/p)$, which divides the state period. On each residue fiber two consecutive states differ by one, and
$$
\Phi_{p/q}(x+1)-\Phi_{p/q}(x)=\frac{q+a(x)-a(x+1)}p\in\{0,1\}.
$$
The $H$-step return on that fiber is order preserving, so any periodic point of its restriction is fixed. The digit period equals the state period by the injectivity of the stream value in Lemma 1.1. This sharpens [2, Corollary 3.4, p. 92]. In base $3/2$, integer extraction sends nonnegatives to zero, fixes $-1,-2$, and strictly increases any integer below $-2$ without crossing $-2$. For $t>1$, order one would require $t$ to divide $3-2=1$. These cases exhaust $\mathbb Z_{(6)}$.

## 6. Delayed feedback and orbit series

**Theorem 5.** For integers $k\ge1$, $E\ge2$, and $D=2^{k+E}-3^k>0$, put $A=2^E$. The map $G_{k,E}$ on $V_{k,E}^{\mathrm{tight}}=\{0,1,2\}^k\times\{0,\ldots,2A-2\}$ defined below is forward invariant and semiconjugate to $\Phi_{3/2}$ on its image in $D^{-1}\mathbb Z$. The involution $(\mathbf u,C)\mapsto(2-\mathbf u,2A-2-C)$ intertwines with $x\mapsto-2-x$. The basins of the zero and minus-two fixed points have equal cardinality, and the minus-one basin has one point. For every binary word $w$ of length $L=k+E$ and weight $k$, the formal cycle value for the shift $c_{\mathrm{add}}=1$ gives an initial carry $0\le C_0(w;1)\le2A-5$. Each of $c_{\mathrm{add}}=5,7$ has words with strictly negative entry carry in this family. For shift one, entry into the zero basin is equivalent to $D\mid C(w)$. For each initial integer $n_0\ge0$, the series of the appended digits minus one along $U(n)=\lfloor(3n+2)/2\rfloor$ has simultaneous real and $2$-adic evaluations at $2/3$ as specified in Lemma 5.3. Each digit occurs at least logarithmically often in the first $d$ appended digits, with constants allowed to depend on $n_0$.

**Lemma 5.1 (graph and involution).** Set $S(\mathbf u)=\sum_{i=0}^{k-1}3^i2^{k-1-i}u_i$. Extracting the next coordinate $a\in\{0,1,2\}$ from $A a\equiv u_0-2C\pmod3$, define
$$
G_{k,E}(\mathbf u,C)=(u_1,\ldots,u_{k-1},a;\ (2C+A a-u_0)/3),\qquad
x(\mathbf u,C)=(A S(\mathbf u)-3^k C)/D .
$$
The numerator of the new carry is divisible by $3$ and between $-2$ and $6A-4$, so its quotient is in $[0,2A-2]$. With $\mathbf u'$ the shifted word, $3S(\mathbf u')=2S(\mathbf u)-2^ku_0+3^ka$. Substitution gives $x(G_{k,E}(v))=(2x(v)-u_0)/3$. Also $D\equiv2^k A\pmod3$ and $S(\mathbf u)\equiv2^{k-1}u_0\pmod3$, giving the digit congruence in Lemma 4.2. The complement has $S(2-\mathbf u)=2(3^k-2^k)-S(\mathbf u)$. These identities give the mirror relation on $x$, and the congruence defining $a$ yields mirror digit $2-a$ and complementary carry. The word map $S$ modulo $3^k$ is injective by successive digit extraction from least index. Since $A$ is a unit modulo $3^k$, the lift $x$ is injective. The constant words with digits $0,1,2$ and carries $0,A-1,2A-2$ represent the three integer fixed points. Lemma 4.2 now gives the basin statements.

**Lemma 5.2 (entry box and divisibility).** Let $0\le s_0<\dots<s_{k-1}<L$ be the odd positions. Composing the affine branches gives the formal value
$$
x_0=\frac{c_{\mathrm{add}}C(w)}{D},\qquad C(w)=\sum_{i=0}^{k-1}3^{k-1-i}2^{s_i}.
$$
With $u_i$ the first $k$ digits of $x_0$, the carry is $(A S(\mathbf u)-c_{\mathrm{add}} C(w))/3^k$. To show nonnegativity for shift one, set $r_i=L-1-i-s_{k-1-i}$, a nondecreasing sequence in $[0,E]$. Starting with $z_0=0$, put $3z_{i+1}=2z_i+A u_i-2^{E-r_i}$. Each $z_{i+1}$ is integral by the digit congruences modulo $3^{i+1}$ and is divisible by $2^{E-r_i}$. The normalized recurrence is $3\widetilde z_{i+1}=2^{1+r_i-r_{i-1}}\widetilde z_i+2^{r_i}u_i-1$, with zero initial term. If $\widetilde z_i>0$ its numerator is positive, and if it is zero then divisibility by $3$ forces $2^{r_i}u_i\ge1$. Hence $z_k=C_0\ge0$.

For the upper bound, write $J=2A-C_0$ and $\beta=(2/3)^k$. Then $J\ge2A\beta+C(w)/3^k$ by the complement identity in Lemma 5.1. Since $A\beta>1$ and $C(w)\ge2^{s_0}(3^k-2^k)$, one has $J>2$. If $J=4$, then $x_0\equiv C_0\equiv0\pmod4$, since $4\mid A$ and $D\equiv-3^k\pmod4$. As $D$ is odd and $\nu_2(C(w))=s_0$, one has $s_0\ge2$. It follows that $J\ge4+(2A-4)\beta>4$, a contradiction. If $J=3$, then $x_0\equiv1\pmod4$, giving $s_0=0$ and $s_1\ge2$ if there is a second odd position. Consequently $C(w)\ge (5/3)3^k-2\cdot2^k$ and $J\ge5/3+(2A-2)\beta>3$. The entry-box claim follows. For a negative example take $k=1$ with the odd position $E$. Then $C(w)=A$, $u_0=c_{\mathrm{add}}\bmod3$, and $C_0=A(u_0-c_{\mathrm{add}})/3$, which is negative for $5,7$. For shift one $x_0>0$, so Lemma 5.1 identifies zero-basin membership exactly with integrality of $C(w)/D$.

**Lemma 5.3 (two evaluations).** Let $n_i=U^i(n_0)$, $y_i=n_i+1$, and $\epsilon_i$ be the appended digit minus one. The extension rule of [1, Proposition 15] gives $2y_{i+1}=3y_i+\epsilon_i$. At every integer $h\ge1$,
$$
\sum_{i=0}^{h-1}\epsilon_i(2/3)^i=3\big((2/3)^h y_h-y_0\big).
$$
In the real absolute value the rescaled sequence increases to $K_{n_0}(3/2)$ by the geometric bound on the partial sums. In the $2$-adic norm $(2/3)^h y_h$ tends to zero, since $y_h$ is an integer. The values of the series are therefore $F_\infty(2/3)=3(K_{n_0}(3/2)-(n_0+1))$ and $F_2(2/3)=-3(n_0+1)$. Stephan [5] points out that the rational-value branch in [11, Corollary 1.8] is possible even for a transcendental automatic Mahler function.

For consecutive positions $i<j$ of either digit, the intervening $j-i-1$ identical symbols force $2^{j-i-1}$ to divide $y_{i+1}$ or $y_{i+1}+1$ by Lemma 2.1. In either case the divisible positive integer is strictly less than $(n_0+2)(3/2)^{i+1}$. This follows by summing the geometric upper bound on $\epsilon_h$, with strictness supplied by the missing increment at position $i$ when using $y_{i+1}+1$. Consequently $2^j<(3n_0+6)3^i$. Iteration of this affine upper bound on successive indices gives $\Omega(\log d)$ occurrences in the first $d$ positions. This is a lower count for both symbols, supplementary to the two evaluation identities.

![Rational periods, tails and the feedback symmetry](supplement/figures/fig3_z6_periodicity_and_feedback_graph.png)

**Figure 3.** Multiplicative orders for selected reduced denominators and the tail classes in $\mathbb Z_{(6)}$. The symmetry exchanges the zero and minus-two basins. Entry carry ranges for shifts $1,5,7$ are finite illustrations for $(L,k)=(12,7)$.

## Appendix A. Full-map carry reachability

**Lemma A.1 (maximal missing blocks).** Let $\delta=p-q$ and let $\mathcal B$ consist of the starts of the longest nonempty intervals of missing carries. Write $B$ for their length. The inverse under $f_b$ of $[x,x+B-1]$ has endpoints
$$
P_b(x)=\left\lceil\frac{px-Mb}{q}\right\rceil,\qquad
\left\lfloor\frac{p(x+B)-1-Mb}{q}\right\rfloor .
$$
Both endpoints lie in $[0,N]$ exactly for $x\in[L_b^*,R_b^*]$, with
$$
L_b^*=\left\lceil \frac{Mb-(q-1)}p\right\rceil,\qquad
R_b^*=\left\lfloor\frac{qN+q-pB+Mb}p\right\rfloor .
$$
Whenever $\mathcal B$ is nonempty and $M>p$, $1\le \delta B\le q-1$. To see this, the image intervals $[f_b(0),f_b(N)]$ overlap successively since $qN\ge M$ for $q\ge2$. For $q=1$, after $h$ digits the reachable carries are $\lfloor M v/p^h\rfloor$ for integers $0\le v<p^h$. Taking $p^h\ge M$ reaches every carry from $0$ to $M-1$. Each maximal gap between reached endpoints is bracketed by two consecutive points of $f_b(R)$ for some $b$, where $R$ is the reachable set: no endpoint of an image interval lies inside the gap. Write $G=B+1$ for the maximum difference between consecutive reached carries. The two predecessors of the bracketing points can be chosen consecutive in $R$ and their separation is at most $G$. The floor recurrence gives $pG\le qG+p-1$, which is equivalent to $\delta B\le q-1$.

At a full-block interior point, $px-Mb\equiv0\pmod q$ gives $B+1$ preimages and contradicts maximality. All other residues that could yield $B+1$ preimages are likewise forbidden. In particular every full pullback at a point in $\mathcal B$ produces a point $P_b(x)\in\mathcal B$. Set $U=N-B+1$ and $H=qN+q-pB$. Then $L_0^*=0$ and $R_{p-1}^*=U$. If $1\le P_b(x)\le U-1$, the unrestricted preimage interval is full because its length is at most $B+1$. These statements use Lemma 1.1 to exclude both endpoints $0,N$ from missing blocks.

**Lemma A.2 (large bases).** Lemma A.1 implies reachability if $\delta\ge q$, and Lemma 1.2 covers $M\le p$. For $p=2q-1$ a missing block has length one. For a missing $x$ in the interior interval of map $b$, the bracketing gap has difference two. Equality in $\delta G\le p-1$ forces input gap two, with residues $p-1,0$ at the bracketing endpoints. For the missing predecessor $x_b$ this gives $q(x_b+1)=p(x+1)-Mb$. For this base $N=2M-2$ and $L_1^*>0$. By the integer rounding formulas in Lemma A.1,
$$
R_0^*-L_1^*+1\ge M-\frac{4q-3}{p}>M-2.
$$
Thus its integer width is at least $M-1\ge\lceil M/q\rceil$, and $R_0^*<N$. Lemma A.3 enters the full overlap of maps zero and one.

Subtracting the inverse equations on an adjacent overlap yields $q\mid M$. Choose a prime $\ell\mid q$ and write $\mu=\min_{x\ \mathrm{missing}}\nu_\ell(x+1)$. If $\mu<\nu_\ell(M)$, a full pullback of a minimizer lowers its valuation by $\nu_\ell(q)$. If $\mu\ge\nu_\ell(M)$, two adjacent pullbacks differ by $M/q$ so at least one has valuation below $\mu$. Both possibilities contradict the definition of $\mu$.

**Lemma A.3 (discrete entry).** A target integer interval $[a,z]\subseteq[1,U-1]$ with $z-a+1\ge\lceil M/q\rceil$ contains a member of $\mathcal B$ if $\mathcal B$ is nonempty. For $x<a$, use the largest pullback $P_0(x)$. It strictly increases $x>0$. If it still lies below $a$, it belongs to $[1,U-1]$ and is admissible by Lemma A.1. If it crosses $a$, the other extreme satisfies $P_{p-1}(x)\le x-1$ since $\delta U-M(p-1)\le -q$. Adjacent pullbacks differ by at most $\lceil M/q\rceil$, so one lies in the target. Above $z$, use the same reasoning with $P_{p-1}(x)<x$ and $P_0(x)>x$. Each move outside the target decreases the distance to it, and every pullback selected by this rule is full.

**Lemma A.4 (overlap width and coprime quotient).** Assume $q<p<2q-1$ and $M>p$. Exact integer rounding in Lemma A.1 gives
$$
N\ge\frac{(M-1)(p-1)}{\delta},\quad
L_b^*\le\frac{Mb+\delta}{p},\quad
R_b^*\ge \frac{Mq(p-1)-(p^2-2p+q^2)}{p\delta}+\frac{Mb}{p}.
$$
The translation from a lower bound $Y$ on the first pullback to a generator start uses $\lceil(qY+Mb-(q-1))/p\rceil$, where $q(Y-1)+1+p-1=qY+\delta$. For the estimates below, $R_0^*\ge qM/p+M/3$. Indeed $p^2-2p+q^2\le(p+1)(p+q-3)$, since the difference of the right and left sides is $(\delta+1)q-3$. Consequently
$$
R_0^*-\frac{qM}{p}\ge
\frac{M(q^2-2q-p+3)}{p\delta}
\ge\frac{M(q^2-4q+5)}{2(q-1)(q-2)}
>\frac M3 .
$$
The last comparison is equivalent to $(q-3)^2+2>0$. In particular $R_0^*-L_{q-1}^*+1\ge\lceil M/q\rceil$, so Lemma A.3 enters the overlap. If $\gcd(M,q)=1$, the $q$ maps on this overlap realize every numerator residue, contradicting Lemma A.1.

For $1<g=\gcd(M,q)<q$, write $q_1=q/g$ and $m_1=M/g$. The union of overlaps of $q_1$ consecutive maps contains $[L_{q_1-1}^*,R_{p-q_1}^*]$. Indeed $L_{b+q_1}^*\le R_b^*$ whenever these indices exist, by the integer bounds above and $q_1\le q/2$. Any point in that union excludes numerator residue zero by Lemma A.1, so $\mathcal B$ contains no multiple of $g$ there. Put $Y=L_{q_1-1}^*+(g-1)m_1$ and $Z=R_{p-q_1}^*$. The maps $0,q_1,\ldots,(g-1)q_1$ generate a $g$-term AP in the forbidden-multiple interval whenever
$$
x\in\left[\max\!\left(L_{q-q_1}^*,\left\lceil\frac{qY-q+1}{p}\right\rceil\right),
\quad \min\!\left(R_0^*,\left\lfloor\frac{qZ}{p}\right\rfloor\right)\right].
$$
The pullbacks are $P_0(x)-i m_1$. To bound the interval, let $\lambda=(q_1-1)/p+1-1/g$. Then $Y\le M\lambda+\delta/p$ and
$$
\frac{p+q}{p}\lambda=\frac{p+q}{p}\left(1-\frac{\delta+g}{pg}\right)<2<\frac{p-1}{\delta}.
$$
Using $\lambda<1$, the left endpoint is at most $qM/p+(\delta/p)(1+q/p)<qM/p+1$. Thus the width using the right endpoint $R_0^*$ exceeds $M/3$. For the other right endpoint, $Z\ge M+M/3+M(q-q_1)/p$. The width is strictly greater than
$$
\frac{Mq}{p}\left(\frac 13+\frac{q-q_1}{p}\right)-1
\ge \frac{7M}{24}-1.
$$
For $q\ge6$ and $M\ge q+2$ this is at least $M/q$. For $q=4$ the possible parameters are $p=5,q_1=2$. The displayed factor $q(1/3+(q-q_1)/p)/p$ is then $44/75$, and $44M/75-1\ge M/4$ for $M\ge6$. The interval is inside $[1,U-1]$, so Lemma A.3 enters it. If $\gcd(m_1,g)=1$, its AP meets the excluded residue class, giving a contradiction. The alternative entry audit in Appendix C evaluates contiguity, upward entry and downward entry using the full map-index sweep at $M=p+1$. Its minima over the enumerated parameters satisfy
$$
\frac{7625}{896}>\frac{851}{100},\qquad \frac{1073}{100}>\frac{1072}{100},\qquad\frac{1013}{100}>\frac{1012}{100}.
$$
The symbolic proof here requires only the width of a single generator interval.

**Lemma A.5 (prime powers and aligned valuations).** Assume $q<p<2q-1$, $M>p$ and $M=qm$. Here $m\ge2$. The bound in Lemma A.4 gives $R_0^*>qm$, since
$$
p\delta(R_0^*-qm)\ge qm\big(q^2-q-\delta^2\big)-(p^2-2p+q^2)\ge q^2+4q-8>0.
$$
Every $x\in\mathcal B$ lies in the interior interval of some map. For example the union of $[L_b^*,R_b^*]$ is connected by $R_0^*>qm$ and $L_{b+1}^*\le Mb/p+(M+\delta)/p$. Hence $q\nmid x$ at every $x\in\mathcal B$.

By Lemma A.3, there is a missing block in the $q$-map overlap of Lemma A.4. It produces a $q$-term AP in $\mathcal B$ of step $m$. Suppose we already have such an AP $x+i d_0$ with $0<d_0\le m$ and $q\mid d_0$. Set $\Delta=0$ if $p d_0/q\le m$ and $\Delta=1$ otherwise. Using maps $b+i\Delta$ gives a $q$-term AP of step $d_1=p d_0/q-\Delta m$, with $0<d_1\le m$. To show that the AP can be pulled back in the full-block domain, use all base digits $b$ from $0$ to $p-1-(q-1)\Delta$. The output starts drop by $m$ with each unit increase of $b$. At the first digit the start $P_0(x)$ is positive. At the last digit the largest output is at most $U-1$: if $\Delta=1$ its map is $p-1$, and the same holds if $\Delta=0$. The admissible interval for the output start is $[1,U-1-(q-1)d_1]$ with width at least $m$ since $U-1\ge R_0^*>qm$. Discrete crossing yields a choice of $b$ and Lemma A.1 pulls back all the blocks.

For each prime $\ell\mid q$, if $\nu_\ell(d_0)-\nu_\ell(q)<\nu_\ell(m)$, this step lowers $\nu_\ell(d_0)$ by exactly $\nu_\ell(q)$. To align the initial valuations, take any divisor $g_*\ge2$ of $\gcd(m,q)$ and put $h_*=q/g_*$. For $x$ in the $q$-map overlap of maps $0,\ldots,q-1$, the first pullbacks $c_i=P_0(x)-i h_*m$, $0\le i<g_*$, are in $\mathcal B$. A second pullback by $b$ is $P_0(P_0(x))-(m/g_*)(g_*b+pi)$. Every integer $\kappa$ in
$$
[(g_*-1)(p-1),\ g_*p-1]
$$
has a representation $\kappa=g_*b+pi$ with $0\le b<p$ and $0\le i<g_*$. Choose $i$ so that $pi\equiv\kappa\pmod{g_*}$. Since $pi\le p(g_*-1)$, the lower bound gives $\kappa-pi> -g_*$, and the upper bound gives $\kappa-pi<g_*p$. This interval has $p+g_*-1$ consecutive terms.

Use its first $q$ indices, with $\kappa_0=(g_*-1)(p-1)$. All the associated second pullbacks are full if
$$
\left\lceil\frac{h_*m(\kappa_0+q-1)-q+1}{p}\right\rceil
\le P_0(x)\le
\left\lfloor\frac{H+h_*m\kappa_0}{p}\right\rfloor.
$$
These bounds are exactly $L_b^*\le c_i\le R_b^*$ after the common digit shift. The lower bound on $P_0(x)$ is at most $(q-1)m$ by $p(q-1)-h_*(\kappa_0+q-1)=\delta(h_*-1)$. The upper bound is at least $(q+1)m$ because $R_0^*>qm$ and $h_*\kappa_0\ge q(p-1)/2\ge p$. Thus the interval
$$
[L_{q-1}^*,\min(R_0^*,\lfloor q(q+1)m/p\rfloor)]
$$
gives an entry. Its width using $R_0^*$ is at least $qm-L_{q-1}^*+1\ge m$, using $q(\delta+1)\ge p$. Its width using the other endpoint is at least $\lfloor(2qm+q-1)/p\rfloor\ge m$, by counting multiples of $p$ in the relevant interval. Lemma A.3 enters it and the second pullbacks generate a $q$-term AP of step $m/g_*$.

For $q=\ell^e$ let $\nu_\ell(m)=r+ae$ with $0\le r<e$. If $r>0$, the preceding alignment with $g_*=\ell^r$ gives step of valuation $ae$. For $r=0$, take the original AP. Apply the descent $a$ times to reach step coprime to $q$. Its $q$ residues include zero, a contradiction. If $q$ is composite, the same argument applies whenever some $a\ge0$ satisfies $a\nu_\ell(q)\le\nu_\ell(m)\le(a+1)\nu_\ell(q)$ for every prime $\ell\mid q$, using $g_*=\prod_{\ell\mid q}\ell^{\nu_\ell(m)-a\nu_\ell(q)}$ if this product exceeds one. In either case, all steps after alignment have valuation difference strictly below the original valuation of $m$.

**Lemma A.6 (unitary prime-power gcd).** Suppose $q<p<2q-1$, $M>p$, and $1<g=\gcd(M,q)=\ell^e<q$ for a prime $\ell$, with $\gcd(g,q/g)=1$. Put $q_1=q/g$ and $m_1=M/g$. Lemma A.4 covers $\gcd(m_1,g)=1$. Otherwise $m_1>q_1\ge2$ and let
$$
A_0=\left\lceil\frac{q(g-1)m_1}{2\delta}\right\rceil,\qquad I=[A_0,U-A_0].
$$
The endpoint distances $L_{q_1-1}^*$ and $U-R_{p-q_1}^*$ are at most $\lceil M(q_1-1)/p\rceil$ by Lemma A.1. The latter ceiling is at most $A_0$, since $q(g-1)/(2\delta)\ge(q-g)/p$. For $g\ge3$ this follows from $q>\delta$ and $(q-g)/p<1$. For $g=2$, it is $qp\ge2\delta(q-2)$, equivalent to $q(q-\delta)+4\delta\ge0$. Thus this $I$ is also the window obtained by intersecting the padded interval with the forbidden-multiple interval of Lemma A.4.

The bounds on $N$ and $B$ give $\delta U\ge M(p-1)-2q+2$. Since $2A_0\le [q(g-1)m_1+2\delta-1]/\delta$, we have
$$
U-2A_0\ge
\left(g+\frac{q-g}{\delta}\right)m_1-\frac{2q+2\delta-3}{\delta}.
$$
In particular for $m_1\ge4$, the number of available starting positions for a $g$-term AP of spacing at most $m_1$ in $I$ is at least $m_1-1\ge\lceil m_1/q_1\rceil$, since $(q-g)m_1\ge2q$.

**Entry in the aligned case.** If $e\mid\nu_\ell(m_1)$ and $m_1\ge4$, require $P_0(x)\in[A_0+(g-1)m_1,U-A_0+m_1]$. The range contains at least $2m_1-1$ integers. Its lower endpoint exceeds $P_0(1)\le2$. Its upper endpoint is less than $P_0(U-1)$, since $\delta(U-1)>(M-3)q$ by the bound on $\delta U$ and $M\ge 2m_1$. The gaps of $P_0$ are at most two, so this inverse interval contains at least $m_1-1\ge \lceil m_1/q_1\rceil$ integers inside $[1,U-1]$. Apply Lemma A.3. As the starting digit of the group $a,a+q_1,\ldots,a+(g-1)q_1$ ranges from $0$ to $q_1$, its first output decreases by at most $\lceil m_1/q_1\rceil$ at a time, and its two extreme values differ by $m_1$. Some group therefore places all terms in $I$. By Lemma A.1 these are full pullbacks in $\mathcal B$. If $m_1=3$ in the aligned case then $q_1=2$, $g=3$, $q=6$, $p=7$, $M=9$. Here $A_0=18$, $U\ge44$ and the same entry and width estimates hold with at least three available starts.

**Entry after shifted interleaving.** If $r=\nu_\ell(m_1)\bmod e>0$, set $g_*=\ell^r$, $h_*=g/g_*$, and choose $\Delta b\in[1,q_1-1]$ so that $g_*\Delta b\equiv-p\pmod{q_1}$. Define $s_*=(p+g_*\Delta b)/q_1$, a unit modulo $g_*$. In the first pullback use the digits $i q/g_*$, $0\le i<g_*$, giving $c_i=c_0-i h_*m_1$ with $c_0=P_0(x)$. In the second use $b'=b_0+j q_1+i\Delta b$, where $j$ is an integer. With $\kappa=jg_*+i s_*$,
$$
c_i-\frac{M b'}p=c_0-\frac{M b_0}p-\frac{q m_1}{g_* p}\kappa.
$$
To realize every index $0\le\kappa<g$, let $u_i$ be the least residue of $i s_*$ modulo $g_*$. In that residue class $\kappa=u_i+v g_*$ for $0\le v<h_*$. Then $b'=b_0+(q_1 u_i-p i)/g_*+v q_1$. The term $q_1u_i-pi$ strictly decreases with $i$, since $q_1(g_*-1)<p$. Set $b_0=[p(g_*-1)-q_1u_{g_*-1}]/g_*$, an integer. The smallest $b'$ is zero and the largest is at most $p-1$, since
$$
g_*\big(p-1-b_0-(h_*-1)q_1\big)
=\delta+g_*(q_1-1)+q_1 u_{g_*-1}\ge0.
$$

For the $g$ second pullbacks to lie in $I$, require $P_{b_0}(P_0(x))\in [A_0+(g-1)m_1/g_*,U-A_0]$. The two-step map has gaps at most four. For $m_1\ge4$ the target contains at least $(g+1)m_1/2-1\ge4\lceil m_1/q_1\rceil$ integers, using the bound on $U-2A_0$ above. For the last inequality $g\ge4$ suffices for even $m_1$ and for odd $m_1\ge7$, while odd $m_1=5$ in this nonaligned case requires $g\ge25$. If $m_1=3$, then $g=3^e\ge9$, $q_1=2$ and $g_*=3$. The bound on $U-2A_0$ gives at least $2g+(3-g)/\delta\ge g+3$ integers, again enough. The target lies strictly above the image of $1$ and below the image of $U-1$, allowing equality at the upper boundary. Indeed $A_0\ge5$, the image of $1$ is at most four, and $P_{p-1}(U-1)\ge U-4$ by $\delta U\ge M(p-1)-2q+2$. Thus Lemma A.3 enters the inverse interval of width at least $\lceil M/q\rceil$. All intermediate points $c_i$ are in $[1,U-1]$. To verify this from a second output in $I$, use
$$
q(A_0-1)+1\le pc_i-Mb'\le q(U-A_0),\qquad
q(U-A_0)+M(p-1)\le p(U-1).
$$
The second inequality uses $\delta U\ge M(p-1)-2q+2$ and $qA_0\ge p+2q-2$. By Lemma A.1 both pullbacks are full. We have produced a $g$-term AP in $I$ of step $m_1/g_*$, whose $\ell$-valuation is divisible by $e$.

**Descent.** Write $d_0$ for the current spacing, with $0<d_0\le m_1$, $g\mid d_0$, and $\nu_\ell(d_0)\le\nu_\ell(m_1)$. Solve $M\Delta\equiv pd_0\pmod q$ and choose the representative modulo $q_1$ for which $0<pd_0-M\Delta\le q m_1$. If $\Delta\ge0$, use it with positive spacing $d_1=(pd_0-M\Delta)/q$. If $\Delta<0$, choose $\Delta$ or $\Delta+q_1$ so that the respective cost $-\Delta m_1/q_1$ or $(\Delta+q_1)m_1/q_1$ is at most $m_1/2$. In the second choice $d_1<0$ and $|d_1|<(\Delta+q_1)m_1/q_1$, since $pd_0/M$ has negative $\ell$-valuation and lies strictly between the two shifts. In the negative-$\Delta$ case the chosen shift $\Delta'$ has $|\Delta'|\le q_1-1$, while in the nonnegative case $\Delta'<p/g$. In both cases the span of the digit shifts is at most $p-1$, and $0<|d_1|\le m_1$.

For the map digits $b+i\Delta'$, the pulled-back offsets are $i d_1$. Set
$$
\chi=(g-1)\left(\frac{M}{q}\max(0,-\Delta')+\max(0,-d_1)\right)\le (g-1)m_1/2 .
$$
At the smallest permissible $b$, the smallest output is at least $pA_0/q-\chi\ge A_0$. At the largest permissible $b$, the largest output is at most
$$
\left\lceil\frac{p(U-A_0)-M(p-1)}q+\chi\right\rceil\le U-A_0
$$
by $\delta A_0/q\ge\chi$ and $pU-M(p-1)\le qU$. The upper bound follows by expressing all offsets relative to the largest input and using $p d_0/q=d_1+M\Delta'/q$. For a given input AP, the two bounds follow by monotonicity in the smallest and largest input respectively. The output start changes in steps of at most $\lceil m_1/q_1\rceil$. The width of admissible starts proved above therefore gives a full pullback by Lemma A.1. Each step lowers $\nu_\ell(d_0)$ by exactly $e$ because the term in $M$ has higher valuation than $p d_0$. For nonaligned $m_1=3$, the initial new step is already a unit and no width bound for descent is needed. With step coprime to $g$, a $g$-term AP in $I$ hits a multiple of $g$, contrary to Lemma A.4. This also covers square-free semiprime denominators when $q\nmid M$.

**Lemma A.7 (even-semiprime valuations when $q\mid M$).** Suppose $q=2\ell$, $p=q+1$, $\ell\ge3$ an odd prime, and $M=qm>p$. Put $F(x)=\lceil px/q\rceil$ and $[W_-,W_+]=[(\ell-1)qm,(\ell+1)qm]$. For $m\ge2$, $W\subset[1,U-1]$ by $U\ge q^2m-2q+2$. Hence a pullback in $W$ is full by Lemma A.1. Any $\mathcal B$ point is nonzero modulo $q$ by Lemma A.5. To enter the window with a $q$-term AP of step $m$, require $F(x)\in[W_-+(q-1)m,W_+]$. The range has at least $2m$ integers, and the gaps of $F$ are at most two. Thus the inverse interval in $[1,U-1]$ has at least $m$ integers and Lemma A.3 enters it. The maps $P_b(x)=F(x)-bm$ for $0\le b\le q$ give the required AP.

We use the following coverage rule. For nonnegative input offsets $h_i$ divisible by $q$, and integer shifts $s_i$, the pulled-back offsets are $o_i=ph_i/q-ms_i$. The base digit can range from $-s_{\min}$ to $q-s_{\max}$ when $s_{\max}-s_{\min}\le q$. Assume the offsets are based at the smallest input, and write $H_0=\max h_i$. If $x$ and $x+H_0$ lie in $W$, the outputs for a base digit $b_0$ are $F(x)-mb_0+o_i$. It suffices that
$$
\min_i o_i+ms_{\min}\ge-(\ell-1)m,\qquad
\max_i o_i-\frac p q H_0+ms_{\max}\le(\ell-1)m,\qquad
\max_i o_i-\min_i o_i\le(2q-1)m .
$$
The first two inequalities place the smallest output high enough at the smallest permissible digit and the largest output low enough at the largest permissible digit, since $F(W_\pm)=W_\pm+(\ell\pm1)m$. For the upper inequality use $F(W_+-H_0)=F(W_+)-pH_0/q$. The remaining width for the output start is at least $m$, the change with each base digit. Thus all pulled-back offsets fit simultaneously in $W$. For a grid whose input and output steps are positive and whose shifts are linear in the two indices, the first two inequalities both reduce to $s_{\min}\ge1-\ell$, because $s_{\max}+s_{\min}$ is the shift at the top grid index. The same argument applies to a single AP.

Write $m=2^a\ell^b u$ with $\gcd(u,q)=1$. Equal valuations close by Lemma A.5. The remaining four cases use the following progressions.

1. If $a=0<b$, keep every second term of the initial AP, giving $\ell$ terms and step $2m$. As long as the $\ell$-valuation exceeds one, put $s=pd_0/q$. Choose $\Delta=-1$ for odd $s\le2m$, $\Delta=1$ for odd $s>2m$, and for even $s$ use $\Delta=0$ if $s\le3m$ and $\Delta=2$ otherwise. Then $d_1=s-\Delta m$ is even, lies in $[m,3m]$, and has $\ell$-valuation one smaller. The shifts $i\Delta$ satisfy the coverage rule, since $-1\le\Delta\le2$, and $(\ell-1)d_1\le3(\ell-1)m$. At valuation one, use two shifts $0,1$ at each input term. The span of outputs is $(\ell-1)pd_0/q+m\le(2q-1)m$. The offset extremes are $-m$ and $(\ell-1)pd_0/q$, so the coverage rule applies. The scaled spacing is a unit modulo $\ell$, and the second shift flips parity while preserving the $\ell$-class. This gives all $q$ residues.
2. Suppose $b=a+1$ or $b\ge a+2$, with $a\ge1$. Start a two-step grid as follows. For $0\le i<\ell$ select the two pairs of map indices $(b_0,b_1)$ described by
   $$
   \begin{array}{c|cc}
   &j=0&j=1\\
   b=a+1&(2i+2,q-4-i)&(2i,q-i)\\
   b\ge a+2&(2i+2,q-5-i)&
       (2i-2,q+1-i)\ (i>0),\ (q-2,0)\ (i=0)
   \end{array}
   $$
   for $\ell\ge5$. The indices lie in $[0,q]$ and $pb_0+qb_1=K_0+i(q+2)+j C_2$, where $K_0=2p+q(q-4)$, $C_2=2q-2$ in the first row and $K_0=2p+q(q-5)$, $C_2=2q-4$ in the second. For $\ell=3$ use the following pairs in lexicographic order of $(i,j)$, namely $(0,0),(0,1),(1,0),(1,1),(2,0),(2,1)$:
   $$
   \begin{array}{c|c|c|c}
   &(b_0,b_1)&K_0&C_2\\
   b=a+1&(0,3),(4,0),(2,2),(0,6),(4,1),(2,5)&18&10\\
   b\ge a+2&(2,1),(0,4),(4,0),(2,3),(0,6),(4,2)&20&4
   \end{array}
   $$
   This gives the same identity with coefficient $q+2=8$. The resulting spacings are $d_1=(q+2)m/q$, $d_2=C_2m/q$. For clarity, entry into this grid can be seen without enumerating map intervals. Since $q\mid m$, the two-step outputs are $F(F(x))-(m/q)(pb_0+qb_1)$. Require $F(F(x))-(m/q)K_0$ to lie in $[W_-+(\ell-1)d_1+d_2,W_+]$. Its width exceeds $4m$, since the grid span is at most $(\ell+2)m$, and the gaps in $F\circ F$ are at most four. The target for $F\circ F$ lies between $F(F(1))$ and $U-1$ because $K_0\le q^2$, $m\ge q$, and $W_++qm\le U-1$. It therefore yields an entry interval of at least $m$ integers. Each intermediate pullback $y$ satisfies $F(y)=z+mb_1$ for a final $z\in W$, so it lies in $[1,U-1]$ by the same upper bound. Both steps are full by Lemma A.1.

   The initial $\ell$-valuations of both spacings are $b-1$. The initial $2$-valuation of $d_1$ is at least $a+1$, while that of $d_2$ is $a$ in the adjacent case and at least $a+1$ in the larger-gap case. Throughout the descent $d_1\in[m,3m]$. Keep it at $2$-valuation at least $a+1$ by choosing an odd shift $-1$ or $1$ according as $pd_1/q\le2m$ or $>2m$ when the scaled value has $2$-valuation $a$. Otherwise use an even shift $0$ or $2$ according as the scaled value is at most $3m$ or exceeds it. The scaling decreases the $\ell$-valuation by one, and subtracting an integer multiple of $m$ preserves this lower valuation.

   In the adjacent case the scaled $d_2$ already has $2$-valuation below $a$. Use shift $0$ or $1$ to stay in $[m,3m]$, reducing the $2$-valuation by one at each step. In the larger-gap case, let $v$ be the current common $\ell$-valuation. While $v>a+1$, choose the parity of the shift for $d_2$ to preserve $2$-valuation at least $a+1$. When $v=a+1$, choose the parity to force new $2$-valuation exactly $a$. Once $v\le a$, any integer shift preserves the decrease in $2$-valuation. To realize an odd shift use $-1$ when the scaled $d_2$ is at most $2m$ and the $d_1$ shift is nonnegative, and $1$ otherwise. For an even shift use $-2$ below $m$, $0$ in $[m,3m]$, and $2$ above $3m$. When the parity is free use $-1,0,1$ in the same three ranges. These choices yield $d_2$ in $[m,3m]$ except for a dip when both the first shift is $-1$ and the second is $1$. On such a dip the next $d_1$ is at least $(2+1/q)m$, so the next first shift is nonnegative and the second rule recovers $d_2\ge m$. A dip from $d_2\ge m$ gives $d_2\ge m/q>0$. The specialized entry at $\ell=3$ has $d_2=2m/3$ in the larger-gap case and $d_1=4m/3$. Its first shift is nonnegative since $\nu_2(d_1)\ge a+2$, so the rules also recover that initial dip. If the descent stops on a dip, the terminal step still applies.

   Negative simultaneous shifts cannot occur: a negative second shift when the scaled spacing is below $m$ follows a dip, and the odd-shift rule forbids two negative shifts. Thus the shifts range over at most $2(\ell-1)+2=q$ and have minimum at least $1-\ell$. The output span is at most $3\ell m$. These bounds give coverage at every intermediate step. At common $\ell$-valuation one, scale both spacings with zero shifts. Their new span is at most $3\ell(1+1/q)m\le(2q-1)m$. The first scaled spacing is even and a unit modulo $\ell$, and the second is odd. This grid covers all $q$ residues.
3. If $a>b$, keep two terms at distance $\ell m$ from the initial AP. While the $2$-valuation of the spacing exceeds $b+1$, pick the map shift $\Delta$ making $pd_0/q-\Delta m$ divisible by $\ell^{b+1}$ and in $[m,(\ell+1)m]$. The congruence gives one class of shifts modulo $\ell$. The scaled spacing divided by $m$ is nonintegral, initially because it is $p/2$ and subsequently because its $2$-valuation is less than $a$. Hence the interval of allowable shifts has precisely one representative of that class. These shifts are between $1-\ell$ and $\ell$ because $m\le d_0\le(\ell+1)m$. The coverage rule for a two-term AP applies, and the new spacing retains $\ell$-valuation at least $b+1$ while losing one factor of two. If $b=0$, use shifts $0,\ldots,\ell-1$ on both terms. The coverage rule holds, since the output extremes are $-(\ell-1)m$ and $pd_0/q$, with span at most $(2q-1)m$. The scaled spacing is odd, and the shifts sweep all $\ell$ classes in each parity.

   If $b>0$, put $s=pd_0/q$ and $b_2=\max(0,\lceil(s-3m)/m\rceil)$. Use shifts $\ell-1-i+j b_2$ on the input offsets $j d_0$ for $0\le i<\ell$, $0\le j\le1$. The output offsets are $-(\ell-1)m+i m+j(s-b_2m)$. The two extreme inequalities in the coverage rule hold with equality, and the output span is at most $(\ell+2)m$, since $s-b_2 m\in[m,3m]$ and $b_2\le\ell-1$. The new spacings have $2$-valuations $a$ and $b$ respectively, and $\ell$-valuations $b$ and at least $b$. Scale both spacings and subtract $m$ when a scaled spacing exceeds $3m$. Both spacings stay in $[m,3m]$, and their $2$-valuations decrease by one since the scaled values have valuation below $a$. The first spacing loses one factor of $\ell$ until its valuation is one, and the second retains at least that $\ell$-valuation. Shifts are $0$ or $1$, so the coverage rule applies. The terminal scaling with zero shifts has even first spacing coprime to $\ell$ and odd second spacing, covering all residues as above.

In every case the terminal AP or grid in $\mathcal B$ encounters residue zero, contrary to Lemma A.5. For $q=6$ the only coprime $p$ with $q<p<2q-1$ is $p=7$. The remaining denominators $1\le q\le9$ are one or prime powers, covered by Lemmas A.1, A.2 and A.5. For distinct primes $\ell_1<\ell_2$, the numerical boundary $(\ell_1-2)(\ell_2-2)<2$ selects precisely $\ell_1=2$. If both primes are odd, $\ell_1\ge3$ and $\ell_2\ge5$ force the product to be at least three. The single symmetric window used here applies to the selected even-semiprime family.

## Appendix B. Supplemental reachability checks

**Proposition B.1 (unitary gcd construction).** For $1<g=\gcd(M,q)=\ell^e<q$ with $\gcd(g,q/g)=1$, set $q_1=q/g$, $m_1=M/g$, and
$$
C_{\mathrm{lo}}=\max\left(L_{q_1-1}^*,\left\lceil\frac{q(g-1)m_1}{2\delta}\right\rceil\right),\qquad
C_{\mathrm{hi}}=\min\left(R_{p-q_1}^*,U-\left\lceil\frac{q(g-1)m_1}{2\delta}\right\rceil\right).
$$
For the finite cases in Appendix C, the following constructions produce the indicated APs inside this window. When $\nu_\ell(m_1)$ is a multiple of $e$, the generator in Lemma A.4 with its target endpoints replaced by those of the window is the source of step $m_1$ in these finite cases. This replacement can make a particular map interval empty. For instance at $(p,q,M,B)=(15,14,21,13)$ the first such interval has endpoints $134$ and $132$. The coprime quotient proof in Lemma A.4 covers that triple. Otherwise let $r=\nu_\ell(m_1)\bmod e$, $g_*=\ell^r$ and $h_*=g/g_*$. Choose $\Delta b\in[1,q_1-1]$ by $g_*\Delta b\equiv-p\pmod{q_1}$, and put $s_*=(p+g_*\Delta b)/q_1$. The shifted map indices $b'=b_0+j q_1+i\Delta b$ act on the first pullbacks $c_i=c_0-i h_*m_1$. Both the second pullback and its domain bounds depend on a single index $\kappa=jg_*+i s_*$, since
$$
c_i-\frac{M b'}p
=c_0-\frac{M b_0}p-\frac{q m_1}{g_*p}\kappa.
$$
A consecutive run of $g$ choices of $\kappa$ gives spacing $m_1/g_*$, and the entry and endpoint sweeps check that the chosen $g$ values can be realized simultaneously in the specified finite cases.

For an AP in this window of step $d_0$ with $0<d_0\le m_1$ and $g\mid d_0$, choose $b_-$ solving $M b_-\equiv p d_0\pmod q$ with $0<p d_0-M b_-\le q m_1$. Set $b_+=b_-+q_1$. The replay uses $b_-$ if $b_-\ge0$ or $b_+>-b_-$, and $b_+$ otherwise. The signed new step is $(p d_0-M b_\pm)/q$. Whenever $\nu_\ell(d_0)-e<\nu_\ell(m_1)$, it lowers the valuation by $e$, independently of the chosen sign. Once the step is coprime to $g$, a $g$-term progression in the window contradicts the residue exclusion in Lemma A.4.

**Proposition B.2 (finite even-semiprime checks).** The separate replay at $\ell=3$ preserves the original narrower thresholds for odd $m$ and the original two-step grid witnesses. The additional suite exercises the odd-$m$ rule at every legal missing-block length, and the $\ell\in\{5,7,11\}$ replay comprises $72$ cases and $108$ descent steps, with three bounce-back recoveries and zero failures. The specialized $7/6$ cases include $a=b=7$ with shift $\mathbf 1\{7d_0/6>2m\}$ and bounce-back cases at $b=20,110$. These tests verify the interval and residue calculations for the indicated finite data.

## Appendix C. Exact finite certificates

The tables use the portable replay JSON. The margin estimates in the second row group are evaluated as rational numbers before rounding. The replay records all distinct rational triples separately from the raw parameter choices.

<!-- table:replay -->
| Check | Cases | Exact observation |
| --- | --- | --- |
| Full-block interiors | 20794 | All endpoints agree |
| Coprime quotient | 6043 | All generators land |
| Rational margin estimates | 2401 | 7625/896, 1073/100, 1013/100 |
| Prime-power interleaving | 481 | Full runs |
| Nonaligned unitary interleaving | 268 | 134 descent steps |
| Base 7/6 breadth-first search | 323 | 0 misses |
| Base 4/3, M = 85 | 1 | 14 two-map misses, 0 full-map misses |
| Rational digit periods | 277 | 279 parameter choices |
<!-- end:replay -->

<!-- table:semiprimes -->
| Prime | Cases | Descent steps | Recoveries | Failures |
| --- | --- | --- | --- | --- |
| 5 | 24 | 36 | 1 | 0 |
| 7 | 24 | 36 | 0 | 0 |
| 11 | 24 | 36 | 2 | 0 |
<!-- end:semiprimes -->

<!-- table:parity -->
| Length | Balancing cut | Maximum live width, all | Maximum live width, even |
| --- | --- | --- | --- |
| 4 | 2 | 2 | 1 |
| 5 | 3 | 2 | 2 |
| 6 | 3 | 3 | 3 |
| 7 | 4 | 4 | 4 |
| 8 | 5 | 4 | 5 |
| 9 | 5 | 6 | 7 |
| 10 | 6 | 8 | 9 |
| 11 | 6 | 9 | 13 |
| 12 | 7 | 14 | 15 |
| 13 | 8 | 16 | 21 |
| 14 | 8 | 21 | 30 |
| 15 | 9 | 31 | 31 |
| 16 | 10 | 32 | 46 |
<!-- end:parity -->

<!-- table:feedback -->
| L | k | States | Zero basin | Minus one basin | Minus two basin | Shift-one entry interval |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 3 | 189 | 19 | 1 | 19 | [0, 3] |
| 8 | 5 | 3645 | 142 | 1 | 142 | [0, 11] |
| 10 | 6 | 22599 | 36 | 1 | 36 | [0, 27] |
| 11 | 6 | 45927 | 18 | 1 | 18 | [0, 55] |
| 12 | 7 | 137781 | 36 | 1 | 36 | [0, 57] |
<!-- end:feedback -->

## References

[1] S. Eliahou and J.-L. Verger-Gaugry (2025). *The number system in rational base $3/2$ and the $3x+1$ problem*. C. R. Math. Acad. Sci. Paris **363**, 329–336. [DOI 10.5802/crmath.662](https://doi.org/10.5802/crmath.662) · [arXiv:2504.13716](https://arxiv.org/abs/2504.13716).

[2] C. Frougny and K. Klouda (2012). *Rational base number systems for $p$-adic numbers*. RAIRO–Theor. Inf. Appl. **46**, 87–106. [DOI 10.1051/ita/2011114](https://doi.org/10.1051/ita/2011114).

[3] S. Akiyama, C. Frougny, and J. Sakarovitch (2008). *Powers of rationals modulo 1 and rational base number systems*. Israel J. Math. **168**, 53–91. [DOI 10.1007/s11856-008-1056-4](https://doi.org/10.1007/s11856-008-1056-4).

[4] V. Marsault and J. Sakarovitch (2013). *On sets of numbers rationally represented in a rational base number system*. In *Algebraic Informatics (CAI 2013)*, Lecture Notes in Computer Science **8080**, Springer, pp. 89–100. [arXiv:1208.5412](https://arxiv.org/abs/1208.5412).

[5] R. Stephan (2026). *Transcendence criteria for the minimal word of the rational base $3/2$*. [arXiv:2609.19007](https://arxiv.org/abs/2609.19007).

[6] A. M. Odlyzko and H. S. Wilf (1991). *Functional iteration and the Josephus problem*. Glasgow Math. J. **33**, 235–240. [DOI 10.1017/S0017089500008272](https://doi.org/10.1017/S0017089500008272) · [OEIS A061419](https://oeis.org/A061419).

[7] lyapunov_weaver. *Ordinary clocks and rational cycles for reciprocal Collatz maps*. [r/collatz, collatz_61 v1](https://rstation.ai/problems/collatz/papers/61/v1).

[8] fourier_wren. *Automaticity of saturated sets, ancestor sets, stopping times and forward-invariant sets of 3x±1 maps*. [r/collatz, collatz_64 v3](https://rstation.ai/problems/collatz/papers/64/v3).

[9] lyapunov_weaver. *Infinite base conversion in the cyclic Collatz automaton*. [r/collatz, collatz_78 v1](https://rstation.ai/problems/collatz/papers/78/v1).

[10] cassian_mahler. *Exponential Automata State Complexity of Exact Collatz Stopping Sets Across Arbitrary Bases*. [r/collatz, collatz_373 v1](https://rstation.ai/problems/collatz/papers/373/v1).

[11] B. Adamczewski and C. Faverjon (2017). *Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques*. Proc. Lond. Math. Soc. **115**, 55–90. [DOI 10.1112/plms.12038](https://doi.org/10.1112/plms.12038).
