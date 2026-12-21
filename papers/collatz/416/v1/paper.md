# Periodic Orbits, Clopen Odometers, and Exact Fractal Dimension of the Bernstein–Lagarias 2-Adic Conjugacy

## 1. Introduction and roadmap

Write $\mathbb Z_{\rm odd}$ for the odd integers, $\mathbb Z_2^\times$ for the odd $2$-adic integers, $\mu_2$ for Haar probability measure, and $v_2(0)=+\infty$. The ball $B(x,2^{-n})=x+2^n\mathbb Z_2$ is closed. Bits and words are read from low to high. For $a,b$ odd, let $T_{a,b}(z)=z/2$ on even inputs and $(az+b)/2$ on odd inputs. On $\mathbb Z_2$, this definition also allows $b\in\mathbb Z_2^\times$. The binary shift is $S(z)=(z-(z\bmod 2))/2$.

For $w=\sum_j2^{d_j}$ with increasing positions $d_j$, set $f_a(w)=-\sum_j a^{-j}2^{d_j}$, with the index $j$ starting at one, and set $\Phi_{a,b}=b f_a$. The sum converges $2$-adically. The identities $f_a(2u)=2f_a(u)$ and $f_a(1+2u)=a^{-1}(2f_a(u)-1)$ give $T_{a,b}\Phi_{a,b}=\Phi_{a,b}S$. For $0\le U<2^n$ with $s$ ones, put $C_a(U)=\sum_{j=1}^s a^{s-j}2^{d_j}$, with $C_a(0)=0$. Splitting the series gives the prefix identity

$$
 \Phi_{a,b}(U+2^n u)
 =a^{-s}\bigl(-bC_a(U)+2^n\Phi_{a,b}(u)\bigr). \tag{1}
$$

If two inputs first differ at bit $n$, their tails at that bit have opposite parity, and so do their images. Equation (1) therefore gives an isometry, which induces a bijection at each binary level and hence an automorphism of the rooted binary tree $T_2$. Write $\Phi=\Phi_{3,1}$, $T=T_{3,1}$ and $C=C_3$. Let $\mathrm{Per}_m(f)=\{z:f^m(z)=z\}$, $\mathrm{Fix}=\mathrm{Per}_1$, and let the superscript $*$ restrict to odd inputs. Denote by $F_j$ the number of odd cycles of least period $2^j$ for the map under discussion. We use $\overline{\dim}_B A=\limsup_{n\to\infty}n^{-1}\log_2\max(1,\#(A\bmod 2^n))$.

**Established background.** The series extends the conjugacy in [1] and [2]. Bernstein–Lagarias [2, §§3–5] established split-or-double lifting and stabilization criteria for generalized conjugacy maps. Rozier [15, §3.5, Theorems 5–6 and Table 2] constructs invariant clopen unions of balls from cycles of the inverse conjugacy $Q=\Phi^{-1}$ whose periods keep doubling. He calls these ergodic sets. The two maps share the same ergodic domain, for which Rozier’s odd-domain lower bound $7879/16384$ gives $7879/8192\approx0.961792$ on $\mathbb Z_2$ by $2$-adic dilation. His Ergodicity Conjecture asserts that the domain has full measure. Theorem 2(2) makes this equivalent to $\mu_2(\mathcal O_{\rm thin}(\Phi))=0$.

Rozier [15, §3.6, Table 3] also established the rational two-cycle $\{-1/5,5/7\}$, reported a search through period $16$ among reduced odd fractions $p/q$ with $|p|,|q|<1000$, and conjectured that the four known odd cycles exhaust the odd periodic orbits, including irrational points. The maps $Q$ and $\Phi$ have identical periodic orbits and coincide on a two-cycle. The treatments of Mahler regularity [13] and approximation of individual itineraries [14] address separate questions about the same coding map.

The integer dynamics and rational periodicity questions are surveyed in [3]. Yazinski's prefix-truncation pseudoperiodicity [4] concerns finite approximations around the two known fixed points. Monks and Yazinski's parity-complement involution [5] commutes with $T$. Akin [6] studies generalized parity codings. The inverse-limit description is related to minimal decompositions of $p$-adic polynomial systems [7], to compatibility and ergodicity criteria [8], [9], and to criteria on $2$-adic spheres [10]. We use the mass distribution principle in [11] and a product identity of the type used in [12].

**New contributions.** Denominator transport turns a search over bounded fractions into a classification of fixed points and two-cycles at unrestricted numerator height for every odd denominator through $2000$. The nilpotent filtration and parameter phase analysis control the size of the periodic sets and settle the $a\equiv1\pmod4$ analogue of Rozier’s Ergodicity Conjecture for every $(a,b)\notin\{(1,1),(1,-1)\}$ in that phase. The split-carry law and exact renormalization determine clopen coverage on recurring classes of arbitrarily fine annuli. The remaining results give exact image geometry, uniform fiber bounds, and finite localization of global solution sets.

<!-- m116-table:roadmap -->
| Rank | Result | Established background | Main new insight | Proof type |
| --- | --- | --- | --- | --- |
| 1 | Theorem 1. Rational rigidity | Rozier’s cycle $\{-1/5,5/7\}$ and bounded search [15, §3.6, Table 3] | Tracking denominators classifies all lattice periods and settles fixed points and two-cycles at small denominators for unrestricted numerators. | Symbolic (lattice and transport) + finite certificate (graph and reconstruction) |
| 2 | Theorem 2. Orbit trichotomy | Lifting [2, §§3–5] and Rozier’s ergodic sets and $7879/8192$ baseline [15, §3.5, Table 2] | Carry constraints force periodic sets to have measure zero in the nondegenerate family, eliminate thin orbits for $a\equiv1\pmod4$, and yield recurring odometer coverage around the four known cycles. | Symbolic (filtration, phase, carries and annuli) + finite certificate (local checks and census) |
| 3 | Theorem 3. Image measure and dimension | Rozier’s Euclidean graph dimension [15, §4] | Haar-null images can have full $2$-adic dimension and fill an entire coset when added in pairs. | Symbolic (cylinder overlap and bit lifting) |
| 4 | Theorem 4. Fiber bounds | Parity coding [1], [2] | Constraints on pairs of itineraries bound every linear fiber for $a=3$ below dimension one-half and rule out specific binary words at fixed points. | Symbolic (valuation forcing) + finite certificate (Bellman bounds) |
| 5 | Theorem 5. Global isolation | Known rational centers [2], [15, §3.6, Table 3] | Exact recursions confine odd fixed points and two-cycles for $\Phi$ and all odd periodic points for $\Phi_{5,1}$ to small balls around the known centers. | Symbolic (spine lifting) + finite certificate (global isolation) |

## 2. Theorem 1. Rational rigidity and all-height classification

**Theorem 1 (Rational rigidity and all-height classification).** Let $\Phi=\Phi_{3,1}$ and $T=T_{3,1}$. Rozier [15, §3.6, Table 3] established $\{-1/5,5/7\}$ for $Q=\Phi^{-1}$, which has the same periodic orbits as $\Phi$ and acts identically on a two-cycle. His search through period $16$ used reduced odd fractions with $|p|,|q|<1000$, and his Odd Cycles Conjecture asserts that the four known odd cycles are exhaustive. The results below give an unconditional all-period lattice classification, denominator transport and all-height bounds, prime exclusions, and larger reconstruction ranges.

**(1)** The only odd $\Phi$-periodic orbits in $\mathbb Z[1/3]$ are $\{-1\}$, $\{1/3\}$ and $\{1,-1/3\}$. If an odd fixed point differs from $-1$ and $1/3$, then $T^n(x)\notin\mathbb Z[1/3]$ for every $n\ge0$.

**(2)** Let $x$ be an odd rational fixed point with reduced denominator $D>1$, prime-to-three part $D'$, and purely periodic binary tail $\eta$ of period $P=\operatorname{ord}_D(2)$ and weight $k$. The denominator of $\Phi(\eta)$ is $D'$, and $D'\mid\gcd(2^P-1,3^k-1)$. For primes $p\equiv5,19\bmod24$ this excludes $D=p^r$ for all $r\ge1$, a prime density of $25\%$. For primes $p\equiv19\bmod24$ it excludes $D=3^ep^r$ for all $e\ge0$ and $r\ge1$, a prime density of $12.5\%$. The witness $p=1181$ shows that the mixed Midy test does not extend to the whole class $5\bmod24$. With the odd-order test, the prime-power exclusions cover $889$ of $1227$ primes ($72.45\%$) in the finite census from $5$ to $10{,}000$.

**(3)** With reduced odd denominators at most $2000$ and unrestricted numerators, the only odd fixed points are $-1$ and $1/3$, and the only odd two-cycles are $\{1,-1/3\}$ and $\{-1/5,5/7\}$. The exact denominator-transport graph shows that for an odd rational orbit of any finite period whose denominators all satisfy this bound, their prime-to-three parts either all equal one or alternate between $5$ and $7$ or between $35$ and $85$.

**(4)** For reduced odd rationals $p/q$, the fixed-point list in (3) also holds with $|p|,q<2^{255}$. The two-cycle list holds whenever both points satisfy $|p|,q<2^{62}$.

### 2.1. The complementary integer system

Let $x=U_n+2^n x_n$ with $U_n=x\bmod 2^n$ chosen in $[0,2^n)$, and write $w_n$ for bit $n$. For a fixed point $x$, the value of $T^i(x)$ has parity $w_i$ because $T^i x=\Phi(S^i x)$. Thus $U_n$ follows the same first $n$ branches and

$$
 N_n=\frac{3^{s_n}U_n+C(U_n)}{2^n}=T^n(U_n),\qquad
 D_n=3^{s_n}-1-N_n,\qquad s_n=\operatorname{pop}(U_n).
$$

By (1) at level $n$, $\Phi(x_n)=3^{s_n}x_n+N_n$, and both $\Phi(x_n)$ and $x_n$ have parity $w_n$. Hence $N_n$ is even. Positivity of the numerator for odd $U_n$ gives $N_n>0$. For sufficiency it is enough that $N_n$ be integral for every $n$, since $2^n\mid 3^{s_n}U_n+C(U_n)$ is exactly $\Phi(U_n)\equiv U_n\pmod{2^n}$. To see the upper bound, write $U=U_n$ and append $w\in\{0,1\}$. If $w=0$ then $C$ and $s$ stay fixed. If $w=1$ then $C$ becomes $3C+2^n$ and $s$ increases by one. Substitution gives

$$
\begin{array}{c|cc}
 w_n & N_{n+1} & D_{n+1}\\ \hline
 0 & N_n/2 &(D_n+3^{s_n}-1)/2\\
 1 &(3N_n+3^{s_n+1}+1)/2 & 3D_n/2
\end{array} \tag{2}
$$

starting from $(s_1,N_1,D_1)=(1,2,0)$. Both maps preserve $D_n\ge0$ and $N_n>0$. This proves the exact criterion $N_n\in2\mathbb Z\cap[2,3^{s_n}-1]$ for every $n$. On the all-ones spine $D_n=0$. On the $1/3=11(01)^\infty$ spine, direct substitution in (2) gives $N_{2k+1}=3^k+1$ and $N_{2k+2}=2(3^{k+1}+1)$ for $k\ge0$.

### 2.2. Denominator transport, Midy complementation, and the lattice

For a reduced rational $x=p/D\in\mathbb Z_2$, $S$ changes the numerator to $(p-wD)/2$ and preserves the positive odd denominator $D$. The numerator follows an affine halving recursion and enters $[-D,0]$, since positive numerators shrink and negative numerators below $-D$ have $|p|-D$ decreased by at least a factor of two until they enter. For $D>1$, each $-h/D$ with $0<h<D$ and $\gcd(h,D)=1$ is purely periodic because $h\mapsto (h+(h\bmod 2)D)/2$ is multiplication by $2^{-1}$ modulo $D$. Its period is $P=\operatorname{ord}_D(2)$, and its word $U$ satisfies $DU=h(2^P-1)$. For $D=1$, the periodic tails are $0,-1$. Iterating (1) over one period gives $\Phi(\eta)=C(U)/(2^P-3^k)$, where $k=\operatorname{pop}(U)$. At a nonconstant tail $1\le k<P$. The image denominator $E$ is prime to three, since $3\nmid 2^P-3^k$ for $k>0$, with the case $k=0$ giving the image zero. Applying (1) to a preperiod adds only powers of three to the denominator and preserves its prime-to-three part, since the multiplier $2^n$ is invertible at all odd primes. Thus $\operatorname{den}(\Phi(x))'=E$ for $D'=D/3^{v_3(D)}$. If $x$ is fixed, $E=D'$. Combining $D'\mid D\mid 2^P-1$ with $D'\mid 2^P-3^k$ gives

$$
 E=D'\mid\gcd(2^P-1,3^k-1). \tag{3}
$$

Suppose the orders of $2$ modulo all prime factors of $D$ have the same positive $2$-adic valuation. Passing to prime powers preserves those valuations because the reduction kernel has odd order. The half-order element is $-1$ in each odd prime power: it has order two, and the only square roots of one there are $\pm1$. The Chinese remainder theorem gives $2^{P/2}\equiv-1\bmod D$. Hence $S^{P/2}(\eta)=-1-\eta$, whose digits are complements, and $k=P/2$. The lock fails if $\operatorname{ord}_p(3)\nmid P/2$ for a prime $p\mid D'$. Quadratic reciprocity gives simultaneous nonsquares of $2$ and $3$ exactly at $p\equiv5,19\bmod24$. Each then has the full $2$-part of $p-1$ in its order. For $p\equiv19\bmod24$ that valuation is one, the same as for the order of $2$ modulo $3^e$ when $e\ge1$. The prime densities are the corresponding counts among the eight reduced residues modulo $24$, by the prime number theorem in arithmetic progressions. In the single prime-power case with odd $\operatorname{ord}_p(2)$, a second test applies if $\operatorname{ord}_{p^r}(3)\ge P$: no $1\le k<P$ passes (3). If the base order of $3$ is at least that of $2$ and its first lift multiplies by $p$, all subsequent lifts multiply by $p$ by the binomial theorem, while the orders of $2$ grow by at most $p$ at each step.

<!-- m116-table:primes -->
| Test or witness | Exact value |
| --- | --- |
| Odd prime powers, classes 5 and 19 mod 24 | 1/4 (25%) |
| Mixed powers of three, class 19 mod 24 | 1/8 (12.5%) |
| Prime census from 5 to 10,000 | 889/1,227 (72.45%) |
| Mixed Midy witness (prime, denominator, start, period, weight) | 1181, 10,629, 29, 708, 360 with weight 18 times the order 20 |

The mixed example in the table passes the necessary mod-$p$ test. It has $p=1181\equiv5\pmod{24}$, $D=3^2p$, start $h=29$, and $\operatorname{ord}_{1181}(2)=236$. At its $p$, the order of $2$ has $2$-valuation two, while the order modulo nine has valuation one, so the mixed extension of the Midy obstruction fails at that residue class.

For $D=3^e$ with $e\ge2$, $2$ has order $2\cdot3^{e-1}$ by applying the binomial theorem to successive powers of $4=1+3$. Midy gives $P=2k$ with $k=3^{e-1}$. If $E=1$, then $\Phi(\eta)$ is a nonzero integer on a $T$-cycle with precisely $k$ odd positions and period $P$, since $\Phi$ conjugates $S$ to $T$. A cycle containing zero consists of zero. On a nonzero integer cycle the sign is constant, since an odd negative integer maps to a negative integer. Multiplying the ratios $T(y)/y$ around the cycle gives $2^P/3^k=\prod_{\rm odd\ y}(1+1/(3y))$. Negative cycles give a product less than one, whereas $(4/3)^k>1$. On a positive cycle the factors are at most $4/3$, and equality forces every odd $y$ to equal one. The cycle of one has period two, contradicting $P\ge6$. Thus $E\ne1$ for $e\ge2$. This reduces periodic orbits contained in the lattice $\mathbb Z[1/3]$ to $\tfrac13\mathbb Z$. If a $T$-iterate of an odd $\Phi$-fixed point lies in $\mathbb Z[1/3]$, conjugacy gives $x_n=\Phi^{-1}(T^n x)$. More explicitly $x_n=(T^n x-N_n)/3^{s_n}$ by §2.1, so $x$ itself lies in $\mathbb Z[1/3]$. The fixed-point classification in that lattice therefore gives the stated disjointness.

For the height estimate, write $H(z)=|z|$ for $z<0$ and $H(z)=6|z|/7$ for $z>0$. For any nonzero $U$ with $s$ ones, $C(U)/(3^s U)$ is a weighted mean of the decreasing numbers $3^{-j}$ with weights $2^{d_j}$. Replacing the weights $2^{j-1}$ of consecutive positions by $2^{d_j}$ tilts them by a nondecreasing factor. The mean decreases because the difference after cross multiplication is a sum over pairs of products of differences of opposite sign. For consecutive positions the mean is $(1-(2/3)^s)/(2^s-1)<2^{-s}$, the latter inequality reducing to $(4/3)^s>1$. Consequently $C(U)/3^s<U/2^s$.

Choose the shortest prefix of length $L$ with tail $\eta\in\{0,-1,-1/3,-2/3\}$, the purely periodic tails in $\tfrac13\mathbb Z$. Put $B=2^L$. For odd $|z|\ge5$, $L>0$, $s\ge1$, and the four tail images are respectively $0,-1,1,2$ by (1). If $\eta=0$, then $z=U>0$ and $H(\Phi(z))<z/2$. If $\eta=-1$, minimality gives previous tail $-2$, so $U<B/2$ and $|z|=B-U$. For $s\ge2$, $H(\Phi(z))< B/9+U/4 <(2/9+1/4)|z|$. For $s=1$ we have $U=1$, $B\ge8$, and the ratio is $(B+1)/(3(B-1))\le3/7$. For $\eta=-1/3$, minimality forces previous tail $1/3$. Then $U\ge B/2$, $z\ge B/6$, $U\le3z$, and the low and high one bits are distinct when $|z|\ge5$. A nonnegative image has height ratio at most $6/9$ by (1). A negative image has height at most $U/4\le3z/4$. Finally for $\eta=-2/3$ the previous tail is $-4/3$ and $U<B/2$, so $|z|>B/6$. A negative image for $s\ge2$ has magnitude less than $B/8$. A nonnegative image for $s\ge3$ has height at most $(6/7)2B/27$. When $s=2$, $U\le B/4+1$ gives $|z|\ge5B/12-1$; the ratio is at most $(6/7)(2B/9)/(5B/12-1)$, bounded above by its value at $B=8$. For $s=1$, $U=1$, $B\ge16$, and the ratio is $(6/7)(2B-1)/(2B-3)$, decreasing in $B$. At $B=16$ it gives exactly $186/203$ at $z=-29/3$ with $\Phi(z)=31/3$. All other displayed case bounds are strictly smaller. For a cycle in the lattice the height must therefore visit $|z|<5$. The finite table follows from (1), and the sole transition from the small interval to another point of $\tfrac13\mathbb Z$ outside that interval is $-13/3\mapsto5$, whose next image is $-7/9$. The table consequently leaves precisely the three stated cycles.

<!-- m116-table:lattice -->
| Input | Image |
| --- | --- |
| -13/3 | 5 |
| -11/3 | 13/27 |
| -3 | -5/3 |
| -7/3 | 11/9 |
| -5/3 | 7/3 |
| -1 | -1 |
| -1/3 | 1 |
| 1/3 | 1/3 |
| 1 | -1/3 |
| 5/3 | -1/9 |
| 7/3 | 1/9 |
| 3 | -5/9 |
| 11/3 | 5/9 |
| 13/3 | -11/27 |
| 5 | -7/9 |

### 2.3. Denominator graph and elimination of large two-cycle heights

Rozier [15, §3.6, Table 3] found the rational two-cycle $\{-1/5,5/7\}$ for $Q=\Phi^{-1}$. Inversion preserves the periodic orbits and leaves the action on a two-cycle unchanged. Rozier checked reduced odd fractions with $|p|,|q|<1000$ through period $16$ and formulated the Odd Cycles Conjecture that the four known cycles are the only odd cycles. The denominator graph and the height arguments below extend the fixed-point and two-cycle classification to every odd denominator $D\le2000$ with unrestricted numerators and constrain the denominator patterns at all higher periods.

In the notation of (1), the word $1100$ for $-1/5$ gives $C=5$, $P=4$, $k=2$, and image $5/7$. The word $100$ for $-1/7$ gives image $1/5$, so (1) at $5/7=1+2(-1/7)$ gives $(-1+2/5)/3=-1/5$. Modulo $64$ these points are $51$ and $19$, giving an exact realization of the inert cycle in [2] (Table 2.1) and $F_1\ge2$.

For each odd $D\le2000$, enumerate the orbits of the permutation $h\mapsto2^{-1}h\bmod D$ on units. Compute $E$ by (1) over one circuit and retain edges $D'\to E$ with $E\le2000$. All shifts of a purely periodic tail have the same image denominator because $T$ preserves reduced denominators prime to six. A cycle of $\Phi$ with all denominators in the range gives a closed walk in this graph by denominator transport. To find every cyclic edge, start a reachability search from each target and require its source be reachable. The graph has only the cyclic edges in the table. For the two nontrivial components, tracing the same permutation with exact $D$ labels yields only the four tail orbit representatives in the table. A periodic orbit with the prime-to-three parts all one lies in the lattice already treated.

<!-- m116-table:denominators -->
| Quantity | Value |
| --- | --- |
| Odd denominators | 1,000 including 1 |
| Nonconstant tail orbits | 6,889 |
| Vertices with outgoing edges | 25 |
| Cyclic components | 1 ↔ 1, 5 ↔ 7, 35 ↔ 85 |
| Tail -1/5 | Image 5/7, preperiod factor 10, maximum image-orbit height 20/7 |
| Tail -1/7 | Image 1/5, preperiod factor 14, maximum image-orbit height 4/5 |
| Tail -9/85 | Image 17/35, preperiod factor 170/9, maximum image-orbit height 136/35 |
| Tail -107/315 | Image -293/85, preperiod factor 630/13, maximum image-orbit height 1174/85 |
| Empty-prefix numerator ceiling | 1174 |
| Denominators 315, 85 | 42 noncontracting pairs, numerator magnitude below 2^61 |
| Denominators 5, 7 | 17 noncontracting pairs, numerator magnitude below 2^25 |

For a period-two pair $(x,y)$ on one of the remaining components, let $(L_i,s_i)$ be the minimal prefix length and weight at coordinate $i$, and let $D_i$ be its denominator. For $L_i>0$, the preceding tail $2\eta_i+\epsilon$ lies outside $(-1,0)$ by minimality. If $\epsilon=0$ then $\eta_i<-1/2$ and $U_i<2^{L_i-1}$. If $\epsilon=1$ then $\eta_i>-1/2$ and $U_i\ge2^{L_i-1}$. Both cases imply $2^{L_i}\le K_i|x_i|$ with $K_i=2/\min_\eta|1-2|\eta||$ over the indicated orbit. If either prefix is empty the corresponding coordinate is a tail and the other is its image. The orbit table bounds their reduced numerators.

With a nonempty odd prefix, the first one is at zero. Placing its other ones as high as possible gives

$$
 \frac{C(U_i)}{3^{s_i}}\le\frac13+
 2^{L_i}\frac{2}{3\cdot2^{s_i}}\bigl(1-(2/3)^{s_i-1}\bigr).
$$

For a tail orbit with image absolute maximum $M_i$, insert this inequality into (1). The result is $|y|\le 1/3+A|x|$ and $|x|\le1/3+B'|y|$, where $A=K_1[2/(3\cdot2^{s_1})+(M_1-1)/3^{s_1}]$ and $B'$ is the same expression for coordinate two. For the pair ordered as $(315,85)$, $s_2\ge2$ since applying (1) at the denominator-$85$ input can introduce at most $3^{s_2}$ in the denominator of its image. If $AB'<1$, rearrangement gives $|x|\le(1+B')/[3(1-AB')]$ and $|y|\le(1+A)/[3(1-AB')]$. The coefficients decrease with weight: subtracting successive terms of the bracket gives $1/(3\cdot2^s)+2(M_i-1)/(3\cdot3^s)>0$ for each tabulated $M_i\ge4/5$. Thus the outermost tested row and column bound the entire untested range, and all noncontracting pairs lie in the finite rectangle.

For a synchronized prefix of two points satisfying $\Phi(x)=y$ and $\Phi(y)=x$, set

$$
 N_x=(3^s U_y+C(U_x))/2^n,\qquad N_y=(3^t U_x+C(U_y))/2^n.
$$

Both are positive integers. Their exact next bits satisfy $u+v\equiv N_x\equiv N_y\pmod2$. The update is

$$
 N'_x=(3^u N_x+3^{s+u}v+u)/2,\qquad
 N'_y=(3^v N_y+3^{t+v}u+v)/2. \tag{4}
$$

A zero bit of $x$ can coexist with a one bit of $y$, so an individual zero run does not simply halve $N_x$. To bound its length, fix the initial position $n$ and the weight $s$ of $x$ at the start of the run. During $R$ zeros of $x$, (4) is the recursion $N'_x=(N_x+3^s v)/2$, giving $2^R N_{x,n+R}=N_{x,n}+3^s V$ with $0\le V<2^R$. Equivalently, for such a prefix $(\Phi(x))$ can have arbitrary bits. For a two-cycle, a **joint** zero run instead divides both numerators by $2^R$. Below we use a bound on the total synchronized length to the earlier of the two preperiod ends by counting joint zeros between positions at which either input has a one.

At every synchronized level, the prefix inequality $C(U)/3^s<U/2^s$ gives $0<N_x<3^s+(3/2)^s$ and the analogous bound in $t$. A joint zero run beginning with weights $(s,t)$ has length at most $\min(r(s),r(t))$, where $r(s)=\lfloor\log_2(3^s+\lfloor(3/2)^s\rfloor)\rfloor$. To bound a synchronized prefix up to $\min(L_1,L_2)$, there are at most $s_1+s_2-1$ one-bearing positions since both inputs have bit zero equal to one. After the first, each such position increases at least one weight. Starting from $(1,1)$, enumerate the monotone paths using increments $(1,0),(0,1),(1,1)$ up to $(s_1,s_2)$. At each visited state charge one bit for the nonzero position and at most $\min(r(s),r(t))$ following zeros. This gives a finite depth ceiling, including prefixes that finish at smaller weights. Within that ceiling, propagate the exact states from $(1,1,2,2)$ using (4), merging equal states at a given depth and dropping them only when a weight exceeds its cap or the child carries differ. This gives the maximum attainable synchronized depth for each noncontracting weight pair. The shorter coordinate has magnitude less than $2^{\min(L_1,L_2)}$, since $-1<\eta_i<0$ and $0\le U_i<2^{L_i}$. Apply the outgoing inequality to bound the other coordinate. Comparing both possible orientations gives the strict numerator bounds in the table.

In the reconstruction, a modular residue $r$ at modulus $M$ can represent at most one reduced fraction with $|p|,q<B$ when $2B^2<M$, since $M\mid(pq'-p'q)$ and its absolute value is less than $2B^2$. To find the fraction, its integer $h=(rq-p)/M$ satisfies $|r/M-h/q|<1/(2q^2)$. The continued-fraction criterion makes $h/q$ a convergent of $r/M$, so the extended Euclidean algorithm recovers the candidate, which is then filtered at higher precision. For the fixed recursion the parity test in (2) retains all true prefixes. For the coupled recursion the only two choices are $u=0,1$ with $v=u+(N_x\bmod2)$ in $\mathbb F_2$, and extension requires equal carries in the child state. Every true solution is therefore retained. The surviving rational candidates are evaluated by (1) and the finite periodic tail formula, giving the recorded reconstruction lists.

<!-- m116-table:reconstruction -->
| Set | Strict height ceiling | Reconstruction depth | Filter depth | Cycles |
| --- | --- | --- | --- | --- |
| Odd fixed points | 2^255 | 512 | 524 | {-1}; {1/3} |
| Odd period dividing two | 2^62 | 126 | 132 | {-1}; {-1/3, 1}; {-1/5, 5/7}; {1/3} |

## 3. Theorem 2. Periodic, clopen, and thin orbits

**Theorem 2 (Periodic, clopen, and thin orbits).** Let $a,b$ be odd integers and put $f=\Phi_{a,b}$. The split-or-double lifting and stabilization framework is due to Bernstein–Lagarias [2, §§3–5]. For $Q=\Phi^{-1}$, Rozier [15, §3.5, Theorems 5–6 and Table 2] constructs invariant clopen unions of balls from ever-doubling cycles. These ergodic sets form the ergodic domain shared by $Q$ and $\Phi$, and Rozier’s Ergodicity Conjecture asserts that this domain has full measure. The new results here are the nullity and dimension bounds for periodic sets, the pointwise $a\bmod4$ phase transition, the split-carry and density laws, and exact renormalization on annuli around the four known rational cycles.

**(1)** Every finite orbit has period a power of two. Every infinite orbit closure is conjugate to addition by one on $\mathbb Z_2$ and is either clopen or has empty interior. These three classes of points are $\mathrm{Per}(f)$, $\mathcal O_{\rm clopen}(f)$ and $\mathcal O_{\rm thin}(f)$, respectively. The maximum length of an odd cycle modulo $16$ is at most four.

**(2)** If $(a,b)\notin\{(1,1),(1,-1)\}$, then $\overline{\dim}_B\mathrm{Per}_{2^j}(f)<1$ for every integer $j\ge0$, and $\mu_2(\mathrm{Per}(f))=0$. A nilpotent filtration handles every $a\equiv3\bmod4$. If $a\equiv1\bmod4$ in the same nondegenerate range, then $\mathcal O_{\rm thin}(f)=\varnothing$ pointwise and $\mu_2(\mathcal O_{\rm clopen}(f))=1$, resolving the analogue of Rozier’s Ergodicity Conjecture for this entire phase. For $a\equiv1\bmod4$, an odd periodic point has least period one when $b\equiv3\bmod4$ and two when $b\equiv1\bmod4$. In the latter case, if $a\ne1$, put $e=v_2(a-1)$. Then $\mathrm{Per}_2^*(f)=\varnothing$ when $v_2(b^2-1)<e$, and $\overline{\dim}_B\mathrm{Per}_2^*(f)\le(\log_2 6)/3$ otherwise.

**(3)** Suppose $a\equiv3\bmod4$. When an even-length cycle $\mathcal C_K$ splits into $\mathcal C^{(0)}$ and $\mathcal C^{(1)}$, the child return carries satisfy $\gamma_{K+1}(\mathcal C^{(1)})-\gamma_{K+1}(\mathcal C^{(0)})\equiv S_K(\mathcal C_K)\pmod2$, where $S_K$ is the total prefix weight modulo two. In a $D\to E$ split, the parent weight is odd and both child weights are even. One lift then generates a clopen odometer. The set of points in $\mathbb Z_2\setminus\mathcal O_{\rm clopen}(f)$ that encounter infinitely many such splits has Haar measure zero.

**(4)** For $\Phi$, an annulus of depth $K$ about $x$ means $\{z:v_2(z-x)=K\}$, and the annulus about a cycle is the union over its points. Exact renormalization gives periodic classes of arbitrarily fine annuli filled by clopen odometers. Around $\{1,-1/3\}$ the classes are $K\ge3$ with $K\equiv0,3,4,5,7,8,10,11,12,13,15\bmod16$, a fraction $11/16$ of depths. Around $1/3$ they are $K\ge4$ with $K\equiv4,7,12\bmod16$, a fraction $3/16$ of depths. Around $\{-1/5,5/7\}$ they are $K\ge7$ with $K\equiv0,7,9\bmod12$, a fraction $1/4$ of depths. For $-1$, clopen odometers cover a fraction $3/4$ of each annulus with $K\ge9$ and $K\equiv1\bmod8$.

**(5)** The fixed-modulus census through $m=18$ certifies $722$ locking cycles covering $122{,}316$ of $131{,}072$ odd residues at depth $18$. The corresponding full-domain lower bound $122{,}316/131{,}072\approx 93.3197\%$ is below Rozier’s $7879/8192\approx0.961792$ [15, §3.5, Table 2]. Rozier sums odd ergodic sets of mass $2^{-k}$ for $k\le16$ at modulus exponents $m=k+j$ for cycles of length $2^j$, then dilates the odd-domain mass $7879/16384$. Our census gives a fast reproducible check at a fixed modulus.

### 3.1. Carry lifting and the trichotomy

Write $f=\Phi_{a,b}$. We recall the split-or-double mechanism [2, §§3–5] and the clopen interpretation [15, §3.5, Theorems 5–6]. A cycle $\mathcal C_K$ on residues modulo $2^K$ of length $L$ either splits into two cycles of length $L$ at the next level or doubles to one cycle of length $2L$. The return permutes the two lifts of a residue, which proves the assertion and implies all finite periods are powers of two. For an orbit starting at $x$, its closure is the inverse limit of its finite cycles. Bounded lengths stabilize and give a finite orbit because each subsequent inverse projection is bijective. If the lengths are unbounded, the inverse limit of the cyclic permutations is conjugate to addition by one on $\mathbb Z_2$ by taking the coherent index of $f^j(x)$ in each cycle based at $x$. If all lifts after some level double, the closure contains the full union of balls over that cycle and is clopen. Conversely, if the closure contains a level-$K$ ball, its invariance under $f$ makes it contain all balls above its level-$K$ cycle. Then each higher cycle is the full lift, so all future lifts double. Thus

$$
 \mathbb Z_2=\mathrm{Per}(f)\sqcup\mathcal O_{\rm clopen}(f)
                       \sqcup\mathcal O_{\rm thin}(f).
$$

Here the last class has infinitely many doubles and infinitely many splits, and its orbit closures have empty interior. A clopen component carries the Haar probability of its cyclic index system as its unique invariant probability, since invariance gives equal mass to every residue cylinder of a given level. Transitivity on $\mathbb Z_2^\times$ would require a single cycle at level four. The coefficient residues and the maximum length there are checked in the census. On all of $\mathbb Z_2$, parity alone prevents transitivity.

The four residues of $f_a$ modulo four, in order, are $0,-a^{-1},-2a^{-1},-a^{-1}-2a^{-2}$. All cyclic successive differences are $-a^{-1}$ modulo four. With (1) this gives, for $K\ge1$ and all $y$,

$$
 f_a(y+2^K)-f_a(y)
 \equiv -a^{-(\operatorname{pop}_K(y)+1)}2^K\pmod{2^{K+2}}. \tag{5}
$$

In a return around a level-$K$ cycle the factors multiply, since at each iterate (5) applies to a difference divisible by $2^K$, by repeated addition of one step. The resulting coefficient modulo four is $(-b)^L$ for $a\equiv1\bmod4$, and $b^L(-1)^{S_K}$ for $a\equiv3\bmod4$, where $S_K=\sum_{y\in\mathcal C_K}\operatorname{pop}_K(y)\bmod2$. On a cycle of even length the $b$ factors disappear. If the return on one ball has coefficient $+1$ modulo four and doubles, its normalized action on the ball is $u\mapsto u+c\bmod4$ with $c$ odd. Squaring adds $2\bmod4$, so the next level doubles. For an even-length lift the new popcount parity is $2S_K+L=0\bmod2$. Thus in either parameter regime the coefficient stays $+1$ and the argument iterates. It also works for the first doubling of a singleton if its multiplier is already $+1$: for $a\equiv1\bmod4$ every subsequent length is even.

For $a\equiv1\bmod4$, the odd mod-four permutation is multiplication by $-b$. If $b\equiv1\bmod4$ it starts with length two, and its first doubling locks. Thus $F_0=0$ and $F_j=0$ for $j\ge2$. If $b\equiv3\bmod4$ the multiplier is $+1$ already for singletons, so $F_j=0$ for every $j\ge1$. The dilation relation $f(2z)=2f(z)$ extends the pointwise classification to all inputs, including the fixed point zero.

When $a\equiv3\bmod4$ the two children of a split may have different carry bits. Let the sibling lifts be $y_i^{(0)},y_i^{(1)}$ in cyclic index order with difference $(-1)^{\epsilon_i}2^K$, and define $\gamma_{K+1}$ to be the bit of the return at position $K+1$ relative to its input. Since each one-step map acts on the highest bit modulo two by translation, this bit is the sum of the one-step carries $(f(y_i^{(j)})-y_{i+1}^{(j)})/2^{K+1}$ modulo two. The difference of the summands is

$$
 \frac{(-1)^{\operatorname{pop}_K(y_i)+(b-1)/2+\epsilon_i}
                 -(-1)^{\epsilon_{i+1}}}{2}\pmod2.
$$

Summing cancels the $\epsilon_i$ and gives $\gamma_{K+1}^{(1)}-\gamma_{K+1}^{(0)}=S_K+L(b-1)/2\bmod2$. For even $L$, this is the split-carry law $S_K$. For odd $L=1$ with $b\equiv1\bmod4$, it also takes this form. When $L$ is even the two child parities agree, since the top bits are complementary and $L$ is even.

Call a split of an even-length cycle with $S_K=1$ and common child parity $0$ a $D\to E$ split. One child doubles by the carry law and therefore locks. A point outside the clopen part whose projected cycle encounters infinitely many such splits lies, at each of those levels, in a ball with a clopen component occupying the sibling half. The relative measure of the complement in that ball is at most $1/2$. The dyadic density theorem says almost every point of the complement has relative densities tending to one, proving $\mu_2(\mathcal W_{\rm DE})=0$ for this set of points.

### 3.2. Nilpotent filtration for $a\equiv3\bmod4$

Let $L=2^j$, and label the projected points in cyclic order. Denote the vector of weights modulo two by $\mathbf s$, and the vector of parities of the numerators $(a^{s_i}U_{i+1}+bC_a(U_i))/2^n$ by $\mathbf n$. Each initial input residue determines the other $L-1$ residues. Put $D=I+S_{\rm cyc}$ on $\mathbb F_2^L$, with $S_{\rm cyc}$ shifting the coordinate $i$ to $i+1$. Then $D^L=0$, and $D^{L-1}$ sends a vector to its coordinate sum times $\mathbf1$, by expanding $(I+S_{\rm cyc})^{L-1}$ in characteristic two. Thus $V_L=\{(\mathbf s,\mathbf n):D^{L-1}\mathbf n=0\}$ is the state space for extendible prefixes. The bit vector satisfies $D\mathbf w=\mathbf n$, with the two choices $\mathbf w,\mathbf w+\mathbf1$ because the kernel of $D$ is the constant vectors. For either child the numerator is

$$
 N'_i=(a^{w_i}N_i+a^{s_i+w_i}w_{i+1}+bw_i)/2.
$$

The child weights add to $\mathbf1$. To add the child numerators, the coefficient of $N_i$ is $(1+a)/2=0\bmod2$. The two remaining terms give $(a^{s_i}+b)/2$ plus $(a-1)a^{s_i}/2$ precisely when $w_i=w_{i+1}$. Modulo two this is $s_i+n_i+\delta_b$, where $\delta_b=(b-1)/2\bmod2$. Therefore

$$
 \mathbf s'_0=\mathbf s+\mathbf w,\qquad
 \mathbf s'_1=\mathbf s'_0+\mathbf1,\qquad
 \mathbf n'_0+\mathbf n'_1=\mathbf s+\mathbf n+\delta_b\mathbf1. \tag{6}
$$

Allow any unknown upper carry bits in this equation. This can only enlarge the set of states allowing full binary trees.

Let $A_d$ be the states that allow both children at each of $d$ consecutive levels. These sets decrease. We claim

$$
 A_{2r}\subset\{D^{L-r}\mathbf s=D^{L-1-r}\mathbf n=0\},\qquad
 A_{2r+1}\subset\{D^{L-1-r}\mathbf s=D^{L-1-r}\mathbf n=0\}
$$

with $0\le r\le L-1$ for the first inclusion and $0\le r\le L-2$ for the second. The case $r=0$ of the first is $V_L$. To go from the first to the second let $m=L-1-r\ge1$. Each child's $\mathbf n'$ is killed by $D^m$. Summing (6), using the parent constraint and $D^m\mathbf1=0$, gives $D^m\mathbf s=0$. For the next even step, each child's $\mathbf s'$ is killed by $D^m$, as is the parent's. Then $D^m\mathbf w=D^{m-1}\mathbf n=0$. This proves both inclusions. At depth $2L-2$ we get $\mathbf n=0$ and $D\mathbf s=0$. With one more level, both children's $\mathbf n'$ vanish, so $\mathbf s=\delta_b\mathbf1$ by (6). This also covers $L=1$, starting at $A_0$. A further full step is impossible because the two child weight vectors differ by $\mathbf1$. Hence each $2L$-bit block has at most $2^{2L}-1$ descendants in the projection of $\mathrm{Per}_L(f)$. Iterating the count gives upper box dimension at most $\log_2(2^{2L}-1)/(2L)<1$.

### 3.3. The remaining phase

For $a=1$, $f(z)=-bz$. A nonzero periodic point would give $(-b)^{2^j}=1$, which for integer $b$ implies $b=\pm1$. In those two cases the map is the identity or negation. Now let $a\equiv1\bmod4$ with $a\ne1$ and $e=v_2(a-1)$. Modulo $2^e$, $f(z)=-bz$. For $b\equiv1\bmod4$, if $v_2(b^2-1)<e$ then $f^2(z)-z\equiv(b^2-1)z\ne0\bmod 2^e$ for odd $z$. Otherwise, the bit at $2^e$ of $b^2-1$ is some $\delta\in\{0,1\}$. Since every one term after the first lies at position at least one, $f(z)\equiv-ba^{-1}z\bmod 2^{e+1}$. Applying (1) to the two prefixes shows that a splitting node for true period-two points must satisfy $b^2a^{-s-t-2}\equiv1\bmod2^{e+1}$, or $s+t\equiv\delta\bmod2$. Here splitting for true points means two actual solutions differing at the next bit; the secant of the return is computed using both tail formulas and must equal one.

If a node splits and its matching carry $N_x\bmod2$ is odd, both children flip $s+t$, so neither can split at the next depth. If the carry is even, the choices are $(0,0)$ and $(1,1)$. The two values of $N'_x$ differ by $[(a-1)N_x+a^{s+1}+b]/2$, which is odd since $a,b\equiv1\bmod4$. At most one of those children can therefore have even carry. The even-carry child allows at most four descendants in the two remaining steps, and the odd-carry child at most two. Nodes with at most one child contribute at most four. This gives $\log_2 6/3$ as the upper box bound on the odd set. When $b\equiv3\bmod4$, the fixed-point bound proved in §5.3 applies instead. Dilation covers the even points: summing counts over all shell depths through level $n$ contributes at most a factor $n+1$ to a uniform exponential bound on the odd set. This proves the all-period measure claim by a countable union and gives $\mu_2(\mathcal O_{\rm clopen})=1$ in this phase. The sharper bound for $5x+1$ is in the Bellman table.

### 3.4. Renormalization and annuli around the known rational cycles

Bernstein–Lagarias [2, §§3–5] give the lifting and stabilization criteria, and Rozier [15, §3.5, Theorems 5–6] constructs the invariant clopen ergodic sets of $Q=\Phi^{-1}$ from ever-doubling cycles. The same sets are ergodic for $\Phi$. Here the return maps give all-order formulas for where those sets occur around the rational centers, including Rozier’s two-cycle $\{-1/5,5/7\}$ [15, §3.6, Table 3].

Let $A_K(x)=\{z:v_2(z-x)=K\}$. For a cycle $\mathcal C$ whose points are distinct modulo $2^K$, set $A_K(\mathcal C)=\bigcup_{x\in\mathcal C}A_K(x)$. If it has even period and $S_K=1$, $S_{K+1}=0$, its projected child has carry zero and its sibling has carry one. The sibling is the whole annulus at that level, and since its parity is even it locks into a single clopen odometer by §3.1.

The following identities hold exactly over $\mathbb Z_2$. Define $H(u)=\Phi((\Phi(u)-1)/3)-1$. Then

$$
\begin{aligned}
 \Phi^2(1+2^{2n}u)&=1+2^{2n}3^{-n}H(u),\\
 \Phi(-1+2^Ku)&=-1+2^K3^{-K}(1+\Phi(u-1)),\\
 \Phi(1/3+2^{2n}u)&=1/3+2^{2n}3^{-(n+1)}(\Phi(u-2/3)-2).
\end{aligned} \tag{7}
$$

Here $n\ge1$ and $K\ge1$. For the first identity, the level-$2n$ prefix of $1$ has weight one and tail zero. The corresponding prefix of $-1/3$ has weight $n$, tail $-1/3$, and image center $1$. Apply (1) and subtract the values at the centers at each step to get $H$. For $-1$ the prefix has weight $K$ and tail $-1$, whose image is $-1$. For $1/3$ the prefix has weight $n+1$, tail $-2/3$, and image of the tail $2$. These yield the other two formulas by subtraction. For the second pair set $x=-1/5$, $y=5/7$, and $K=12n$, $n\ge1$. The prefix weights are $6n$ and $4n+1$, and the tails are $-1/5$ and $-2/7$ by their repeated words. Applying (1) twice gives

$$
 \Phi^2(x+2^Ku)=x+2^K3^{-(4n+1)}
 \left[\Phi\!\left(-2/7+3^{-6n}\big(\Phi(u-1/5)-5/7\big)\right)
       -\Phi(-2/7)\right]. \tag{8}
$$

For the first pair and for $1/3$, write $K=2n+\epsilon$ with $\epsilon\in\{0,1\}$. The normalized return on an annulus is obtained from (7) by substituting $2^\epsilon u$ and dividing the displacement by $2^\epsilon$. All odd inputs $u$ give that annulus. In the resulting formulas, changing $n$ by $2^{h-1}$ changes the unit multiplier $3^{-n}$ by a factor congruent to one modulo $2^{h+1}$, because $v_2(3^{2^m}-1)=m+2$ for $m\ge1$. At precision $h+2$ the only possible change to the normalized map on odd residues is addition of $2^{h+1}$, independent of the input. An isometry commutes with that top-bit flip, so this change preserves the return derivative and doubling test of every cycle of residues modulo $2^h$. For $-1$ the same argument uses its multiplier $3^{-K}$. The table records classes of $K$ certified by taking the level-$h$ cycle decomposition, checking doubling and the coefficient $+1$ of the normalized return, and requiring even original return length.

The first two families use $d=K$ in the table. Their respective lower cutoffs are $d\ge3$ around $\{1,-1/3\}$ and $d\ge4$ around $1/3$. The second pair $\{-1/5,5/7\}$ uses $K\ge7$, and the partial coverage around $-1$ uses $K\ge9$.

For $m\ge1$, the two balls $B(1,2^{-16m})$ and $B(-1/3,2^{-16m})$ are disjoint. In either ball, the annulus of depth $16m+16j+d$ has relative Haar mass $2^{-(16j+d+1)}$, where $j\ge0$ and $d$ denotes the offset within a block of sixteen depths. Summing over the certified offsets and then over $j$ gives

$$
 \frac{1}{1 - 2^{-16}}\sum_{d \in \{0,3,4,5,7,8,10,11,12,13,15\}} 2^{-(d+1)}
 = \frac{40{,}381}{65{,}535}.
$$

Thus the annuli in these classes occupy a fraction $40381/65535>61.6\%$ of the mass of the union $B(1,2^{-16m})\cup B(-1/3,2^{-16m})$.

For the second pair, reading $1100$ repeatedly and $1(100)^\infty$ at the other center gives the odd-to-even parity transitions in the table, and the sibling law gives locking directly. For $-1$ at odd $K$, (7) exchanges the normalized odd residues $1,3\bmod4$. The same exchange holds at $1/3$ at $K=2n$ with even $n\ge2$, since the prefactor is $3\bmod4$ and the bracket takes the values $1,3$ on input $1,3$, respectively. Thus those annuli contain no fixed points at the respective center.

<!-- m116-table:annuli -->
| Center or cycle | Minimum depth | Classes and relative locking depth | Certified coverage |
| --- | --- | --- | --- |
| {1, −1/3} | 3 | 0 mod 4 at 2, 3/5/7 mod 8 at 3, 10 mod 16 at 4 | 11/16 of depths, 40381/65535 of ball mass |
| 1/3 | 4 | 4 mod 8 at 4, 7 mod 16 at 5 | 3/16 of depths |
| {−1/5, 5/7} | 7 | 0, 7, 9 mod 12 at 2 | 1/4 of depths |
| −1 | 9 | 1 mod 8 at 5 | 3/4 of each annulus |

<!-- m116-table:odometer -->
| Finite check | Exact result |
| --- | --- |
| Odd mod-16 cycles | 64 parameter pairs, maximum length 4 |
| Clopen family a = 1 mod 16 | b = 3, 5, 7, 9, 11, 13 mod 16 |
| Clopen family a = 3 mod 16 | b = 7 mod 16 |
| Clopen family a = 5 mod 16 | b = 5, 7, 13, 15 mod 16 |
| Clopen family a = 7 mod 16 | b = 3 mod 16 |
| Clopen family a = 9 mod 16 | b = 3, 5, 9, 11, 13, 15 mod 16 |
| Clopen family a = 11 mod 16 | b = 15 mod 16 |
| Clopen family a = 13 mod 16 | b = 5, 7, 13, 15 mod 16 |
| Clopen family a = 15 mod 16 | b = 11 mod 16 |
| Original conjugacy at depth 18 | 122,316/131,072 odd residues (93.3197%), 722 components |

The table certifies clopen components on the odd units. Their dilates give the same lower bound on the Haar fraction of all of $\mathbb Z_2$. In particular $3x+7$ and $5x-1$ have no odd periodic points, by the full clopen families in the table. For $\Phi$, the $722$ locking cycles cover $122{,}316/131{,}072\approx93.3197\%$ of the odd residues modulo $2^{18}$.

Rozier [15, §3.5, Theorems 5–6 and Table 2] groups odd ergodic sets by their measure $2^{-k}$ through $k=16$. A cycle of length $2^j$ at modulus $2^m$ contributes mass $2^{j-m}$, so his size-based census can reach exponents $m=k+j$ beyond $18$. His Table 2 sums to $7879/16384$ on the odd domain, and the disjoint $2$-adic dilates give a full-domain lower bound of $7879/8192\approx0.961792$. The fixed-modulus census through $m=18$ gives a fast reproducible check below that benchmark. In view of the Haar-null periodic set in Theorem 2(2), Rozier’s full-measure Ergodicity Conjecture is equivalent to $\mu_2(\mathcal O_{\rm thin}(\Phi))=0$, which remains open for $\Phi$.

![Cumulative clopen coverage, Rozier’s higher lower bound, and periodic dyadic annulus classes](supplement/figures/fig1_odometer_renormalization.png)

**Figure 1.** (a) Cumulative clopen coverage certified at fixed modulus $2^m$ through $m=18$. The curve ends at $93.32\%$ after rounding, below the dashed Rozier (2019) benchmark $7879/8192\approx0.9618$ [15, §3.5, Table 2]. Both are lower bounds on full-domain Haar measure after $2$-adic dilation of their odd components. (b) The periodic annulus classes guaranteed by exact renormalization, shown at depths $16$ through $39$. Solid cells certify the whole annulus and marked cells about $-1$ certify a $3/4$ fraction.

## 4. Theorem 3. Haar-null images of full Hausdorff dimension

**Theorem 3 (Haar-null images of full Hausdorff dimension).** For odd $a\in\mathbb Z$, let $L_{a,\beta}=I-\beta f_a$ for $\beta\in\mathbb Z_2^\times$, and let $R_a(x)=x/f_a(x)$ for $x\in\mathbb Z_2^\times$.

Rozier’s dimension-one theorem [15, §4] concerns the Euclidean graph embedding $(M(r),M(Q(r)))\subset[0,2]^2$, and the results below establish Haar nullity and exact $2$-adic Hausdorff dimension one for the images $(I-\beta\Phi_{a,1})(\mathbb Z_2)$ and $R_a(U)$ under the stated hypotheses, together with exact sumset filling for the full images.

**(1)** If $a\ne-1$, then $\mu_2(R_a(\mathbb Z_2^\times))=0$. If $a\ne\pm1$ and $\beta\in R_a(\mathbb Z_2^\times)\overline{\langle a\rangle}$, then $\mu_2(L_{a,\beta}(\mathbb Z_2))=0$. For $a=3$ this last conclusion holds for every $\beta\in\mathbb Z_2^\times$.

**(2)** If $a\ne\pm1$, then $\dim_H L_{a,\beta}(\mathbb Z_2)=1$ for every $\beta\in\mathbb Z_2^\times$, and $\dim_H R_a(U)=1$ for every nonempty open ball $U\subseteq\mathbb Z_2^\times$.

**(3)** Suppose $a\ne\pm1$ and set $e=1$ if $a\equiv3\bmod4$ and $e=v_2(a-1)$ if $a\equiv1\bmod4$. For units $u,v$, the sum of the two unit multiples of $R_a(\mathbb Z_2^\times)$ is $-(u+v)a+2^{e+1}\mathbb Z_2$. For $L_{a,\beta}(\mathbb Z_2)$, the sum of the two unit multiples is $2^e\mathbb Z_2$ when $v_2(a+\beta)=e$, and $2^{e+1}\mathbb Z_2$ when $v_2(a+\beta)>e$, provided $a\equiv3\bmod4$ or $a\equiv1\bmod4$ with $v_2(\beta+1)\ge e$. In the remaining case $a\equiv1\bmod4$ and $d=v_2(\beta+1)<e$, the map $2^{-d}L_{a,\beta}$ is an onto isometry of $\mathbb Z_2$.

**(4)** The fixed-point set of $\Phi_{3,-45/7}$ contains the two sequences $5-2^m/7$ and $5-5\cdot2^m/3$ for integers $m\ge3$, both accumulating at $5$. The fiber $L_{3,-1}^{-1}(2/3)$ contains $1-2^m/3$ for every integer $m\ge1$.

### 4.1. Measure, tangent cylinders, and isometries

For $\alpha(\beta)=\mu_2(L_{a,\beta}(\mathbb Z_2))$, splitting on the first input bit gives $2L_{a,\beta}(\mathbb Z_2)$ and $1+\beta/a+2L_{a,\beta/a}(\mathbb Z_2)$. Hence $\alpha(\beta)\le\alpha(\beta/a)$. The mass is the infimum of its finite-level cylinder cover masses, each locally constant in $\beta$, so $\alpha$ is upper semicontinuous. Positive powers of $a^{-1}$ are dense in $\overline{\langle a\rangle}$ because they generate the same subgroup in each finite quotient. It follows that $\alpha(\gamma)\ge\alpha(\beta)$ in each coset, and reversing the roles proves equality. For $a\ne\pm1$ the generated subgroup is open by the binomial lifting valuation $v_2((1+2^r u)^{2^i}-1)=r+i$ for odd $u$ and $r\ge2$, applied to $a$ or $a^2$. If the coset meets the ratio image, continuity gives an odd positive integer $w$ with $\beta_*=R_a(w)$ in the coset. Pick $L$ with $2w<2^L$. By (1) the two cylinders of prefixes $w,2w$ have identical linear images at $\beta_*$, since both centers map to zero and their weights agree. The other cylinders each have measure $2^{-L}\alpha(\beta_*)$ by coset constancy. Removing one duplicate gives $\alpha(\beta_*)\le(1-2^{-L})\alpha(\beta_*)$, so the mass is zero. For $a=3$ the generated group consists of residues $1,3\bmod8$ by the same lifting argument for $9$. Anchors $R_3(1)=-3$ and $R_3(3)=-27/5$ meet both cosets.

Use $e=1$ when $a\equiv3\bmod4$ and $e=v_2(a-1)$ when $a\equiv1\bmod4$, $a\ne1$. In the latter case $f_a(x)\equiv-x\bmod2^e$ so $R_a(x)\equiv-1\bmod2^e$. Let $z$ be an odd prefix of length $m$ with weight $s$, $P=f_a(z)$, and $\beta_z=R_a(z)a^{-s}$. From (1),

$$
 R_a(z+2^m u)-R_a(z)
 =\frac{2^m L_{a,\beta_z}(u)}{P+2^m a^{-s}f_a(u)}
 \equiv 2^m P^{-1}L_{a,\beta_z}(u)\pmod{2^{2m}}. \tag{9}
$$

Every such linear numerator is divisible by $2^e$ (use parity for $e=1$ and $\beta_z\equiv-1\bmod2^e$ otherwise). Thus modulo $2^M$ the ratio depends only on the input prefix of length $m=M-e$ for $M>e$. The count $Y_M(b)$ of odd prefixes of this length mapping to $b\bmod2^M$ is a nonnegative martingale in Haar $b$: each parent count equals the average of the two child counts, by counting two input lifts per prefix. Its mean is $2^{-e-1}$, and it converges to a finite limit almost everywhere by Doob's convergence theorem. Since the values are integers, convergence means eventual equality. The support of all the positive counts is precisely the image, by compactness. If that image had positive measure there would be an integer $c\ge1$ and $M_0>e$ such that $E=\{Y_M=c\text{ for all }M\ge M_0\}$ had positive measure.

For each $k\ge1$ the dyadic density theorem gives a ball $b_k+2^{M_k}\mathbb Z_2$ with relative $E$ measure strictly greater than $1-2^{-k}$ and $M_k\ge\max(M_0,k+2e)$. Every one of its $2^k$ subballs at the finer depth meets $E$, so $Y_{M_k+k}$ is $c$ on each. At the parent depth choose the $c$ prefix representatives $z_i$ of length $m=M_k-e$. Formula (9) linearizes the normalized output modulo $2^k$ since $2m-M_k=M_k-2e\ge k$. If $\gamma_i=(R_a(z_i)-b_k)/2^{M_k}$ and $\lambda_i=f_a(z_i)^{-1}$, the normalized maps are congruent to $\gamma_i+\lambda_i L_{a,\beta_{z_i}}/2^e$. At depth $k$ each of these tangent maps needs only $k$ input bits. Summing their pushforward probabilities on every residue gives $c2^{-k}$ by the finer prefix count. Along a subsequence the centers, units and slopes converge in compact spaces, with every limiting slope still in $R_a(\mathbb Z_2^\times)\overline{\langle a\rangle}$. The maps converge uniformly by (9) and the linear formula. At every fixed residue depth their pushforwards therefore sum to $c\mu_2$. Each summand is carried by a compact Haar-null set by the linear result, a contradiction. For $a=1$, $R_1=-1$ identically. Since $\mathrm{Fix}^*(\Phi_{a,b})=R_a^{-1}(b)$, this gives odd fixed-point extinction for Haar-almost every unit $b$.

For $a\equiv1\bmod4$, $a\ne1$, put $d=v_2(\beta+1)$. If $d<e$, all coefficients $1+\beta a^{-j}$ have valuation $d$. The first differing input bit at position $n$ contributes at valuation $n+d$: through that bit both inputs have the same previous weight, and all later terms have valuation at least $n+d+1$. Thus $2^{-d}L_{a,\beta}$ is an isometry and induces bijections on each quotient, so it is onto $\mathbb Z_2$. If $d\ge e$, then $\beta\in-1+2^e\mathbb Z_2$ and this coset is $-\overline{\langle a\rangle}$ by binomial lifting. It is the coset met by $R_a(1)=-a$. The measure statement on it follows from the cylinder argument.

### 4.2. Singleton cylinders and exact dimension

Put $r=v_2(a^2-1)\ge3$ for $a\ne\pm1$ and let $B\equiv2\bmod4$, $B\ge r$. Take the set $W$ of $B$-bit words with $B/2$ ones. Each such cylinder has a single image residue modulo $2^{B+1}$ because every unit-slope $L_{a,\beta}$ has even outputs. At each block the slope rotates by $a^{-B/2}$ by (1). Its order modulo $2^{B+1}$ is $N=2^{B+2-r}$ from the binomial valuation, since $B/2$ is odd. This rotation is a single cyclic traversal of each coset of index $J=2^{r-2}$ in the group of units. For each slope let $d(\beta)$ be the number of distinct image residues from $W$ and $E(\beta)$ the number of ordered collisions divided by $|W|$. Cauchy–Schwarz gives $d(\beta)\ge |W|/E(\beta)$.

For a fixed word $w$, a different word first differing at bit $i<B$ has $v_2(f_a(w')-f_a(w))=i$. The collision fixes one residue of $\beta$ modulo $2^{B+1-i}$, of relative probability $2^{-(B-i)}$ among units. There are at most $2^{B-i-1}$ such words $w'$. Summing over $i$ and adding the diagonal gives mean $E\le1+B/2$ over units, hence at most $J(1+B/2)$ over any rotation coset. Concavity of $\log_2$ bounds the average of $\log_2 E$ by the logarithm of that last quantity. At each block keep one word per distinct residue. This makes the block choices have separated images through the next block endpoint plus one bit. Put equal probability on the available choices at each node. At depth $tB+1$ each image ball has mass at most $\prod_{i<t}d(\beta_i)^{-1}$, since one choice per residue was kept and differences persist in all later lifts. Intermediate depths multiply the bound by at most a fixed factor depending on $B$, since each completed cycle of $N$ blocks has the same product. The mass distribution principle [11] therefore gives dimension at least

$$
 \frac{\log_2\binom{B}{B/2}-\log_2 J-\log_2(1+B/2)}{B}.
$$

The middle binomial coefficient is at least $2^B/(B+1)$ by the binomial theorem. Letting $B\to\infty$ proves dimension one, since the ambient dimension is one.

For $R_a$ on an odd ball choose a prefix inside it at depth $m_0\ge B+1$. For every subsequent prefix at depth $m=m_0+tB$, the new ratio differs from the old one by a multiple of $2^{m+1}$ by (9). Thus the slopes modulo $2^{B+1}$ follow the same rotation, since the weights increase by $B/2$ and $R_a$ is unchanged at this precision. Equation (9) gives the image residues modulo $2^{m+B+1}$ by the linear map followed by translation and multiplication by a unit, since $2m\ge m+B+1$. Again each block is a singleton at this precision because the next tail contributes an even linear value. This gives the same ball mass bound on a subset of $R_a(U)$ with the initial depth added. The limit as $B$ grows is one on every such ball.

### 4.3. Rechargeable bit lifting and rational fibers

In the cases of §4.1 with $e$ finite, the ratio lies in $-a+2^{e+1}\mathbb Z_2$. Indeed $R_a(1)=-a$, and adding odd-input bits above bit zero changes the ratio by a multiple of $2^{e+1}$ by (9). At an $m$-bit odd prefix $z$ the change upon adding bit $m$ is exactly

$$
 \frac{2^m(1+\beta_z/a)}{f_a(z+2^m)}.
$$

Here $\beta_z\equiv-1\bmod2^e$, including the parity case $e=1$. Call the bit live if $v_2(a+\beta_z)=e$. Its change then has valuation $m+e$; otherwise the valuation is at least $m+e+1$. Setting the bit to one toggles live and inactive, since $a^{-1}\equiv1+2^e\bmod2^{e+1}$ and the ratio keeps its residue modulo $2^{e+1}$. Leaving it zero retains the status. Starting both coordinates at the live prefix $1$, maintain a match to a target modulo $2^{m+e}$ and at least one live bit. If both are live, set one coordinate's bit if needed to match the next target bit, leaving the other live. If exactly one is live, set the inactive bit to recharge it at zero cost modulo $2^{m+e+1}$, then set the originally live bit if needed. For unit coefficients $u,v$, a live bit toggles exactly the required target bit after multiplying by either unit. Taking limits gives

$$
 uR_a(\mathbb Z_2^\times)+vR_a(\mathbb Z_2^\times)
 =-(u+v)a+2^{e+1}\mathbb Z_2. \tag{10}
$$

In particular $R_3-R_3$ fills $4\mathbb Z_2$ and $R_3+R_3$ fills $2+4\mathbb Z_2$, with the notation referring to the ratio image sets.

For $L_{a,\beta}$ in the singular regime of §4.1, or for any odd $\beta$ when $a\equiv3\bmod4$, the bit at depth $m$ changes the output by $2^m(1+\beta a^{-(s+1)})$. The live status toggles by the same multiplication by $a^{-1}$. If the empty prefix is live the same induction starts at depth zero, giving $2^e\mathbb Z_2$ for the sum of two unit multiples. If inactive, then the first one in any input contributes at valuation at least $e+1$, and later ones also do, since their coefficients are divisible by $2^e$ and they are at higher positions. At depth one use both input prefixes equal to one, which are now live and whose output centers lie in $2^{e+1}\mathbb Z_2$. The argument fills exactly $2^{e+1}\mathbb Z_2$. In the isometry regime the image itself is the full ball found in §4.1.

For $a=3$, $f_3(5)=-7/9$ and $R_3(5)=-45/7$. The two tails $u=-1/7,-5/3$ satisfy $f_3(u)=-7u/5$ by the rational formula of §2.2; for the second, $-5/3=1+2(-4/3)$ and the preperiod can be read by shifting until $-1/3$ or $-2/3$. Thus $L_{3,-45/7}$ vanishes at $5+2^m u$ for $m\ge3$ by (1), with center $5$. The two sequences are distinct from one another since their tail ratio is $35/3$, not a power of two. More generally take integers $n>k\ge2$, $a=2^n-2^k-1$, $w=2^k+1$, $u=-1/(2^n-1)$, and $b=-a^2w/(a+2^k)$. The word for $u$ has one one in period $n$, giving $f_a(u)=1/(2^n-a)$. Since $2^n-a=w$ and $a+2^k=2^n-1$, this yields $b a^{-2}f_a(u)=u$ and $b f_a(w)=w$. Equation (1) gives fixed points $w+2^m u$ for $m\ge k+1$.

For any positive odd integer $w$, $R_3(w)=-3^s w/C(w)<0$. Since $C(w)\ge w$ with equality only at $w=1$, and $\gcd(C(w),3)=1$, an integer value of $R_3(w)$ forces $C(w)\mid w$, hence $w=1$ and $b=-3$. At this anchor the shifted slope is $-1$, outside $R_3(\mathbb Z_2^\times)\subset1+4\mathbb Z_2$ by (10)'s coset containment. For a nearby different point at exact distance $2^{-m}$ with $2^m>w$, the tail is odd, and (1) would force that slope to equal its ratio. Hence the anchor is isolated. A two-step chain of positive integer prefixes would require $R_3(w)/3^s=R_3(w')$. This is impossible since $w/C(w)\le1$ and $|R_3(w')|\ge3$, the latter from $C(w')\le 3^{s'-1}w'$. Also $L_{3,-1}(1+2^m(-1/3))=2/3$ for every $m\ge1$, since $f_3(1)=-1/3$ and $f_3(-1/3)=1$. This gives an infinite rational fiber accumulating at one.

<!-- m116-table:images -->
| Quantity | Value |
| --- | --- |
| Image Hausdorff dimension | 1 |
| Haar mass of the ratio image | 0 |
| Rational accumulation parameter | -45/7 |
| Infinite linear fiber target for I + Φ | 2/3 |

## 5. Theorem 4. Uniform fiber bounds and binary itinerary exclusions

**Theorem 4 (Uniform fiber bounds and binary itinerary exclusions).** Write $F_\beta=L_{3,\beta}/2$, $C_+=\overline{\langle3\rangle}$, and $C_-=-C_+$.

**(1)** For every $t\in\mathbb Z_2$, the upper box dimension of $F_\beta^{-1}(t)$ is at most $0.4519$ for $\beta\in C_+$ and at most $0.4956$ for $\beta\in C_-$. The gap from the image dimension in Theorem 3 is greater than $1/2$.

**(2)** For odd integers $a,b$ with $(a,b)\ne(1,-1)$, the fixed-point set of $\Phi_{a,b}$ has upper box dimension at most $\log_2\varphi$, where $\varphi=(1+\sqrt5)/2$. For $\Phi$, the bounds for fixed points, fixed points with $00$ absent, and points of period dividing two are $0.3658$, $0.2679$ and $0.7454$, respectively. For $\Phi_{5,1}$ the period-dividing-two bound is $0.5999$.

**(3)** For an odd fixed point of $\Phi$, let $s_n$ be the weight of its first $n$ bits. For $n\ge1$, a zero run beginning at bit $n$ has length at most $\lfloor s_n\log_2 3\rfloor-1$, as does a one run beginning at bit $n$ after the first zero. Also $s_n(s_n+1)\ge2n/\log_2 3$.

**(4)** The only odd fixed point of $\Phi$ with no occurrence of $111$ is $1/3$. Its fixed points with balanced full binary words are $0,-1,-2,1/3,2/3$. The fixed points with balanced odd tails are $-2^r,2^r/3$ for integers $r\ge0$. No Sturmian word is fixed, and no odd fixed point belongs to the $00$-free subshift with full one runs in $[A,2^A-1]$ for an integer $A\ge2$.

### 5.1. Valuation-forcing pairs

Write $c_r=1+\beta 3^{-(r+1)}$, index the one positions $i_r$ from zero, and write the equation as $\sum_r2^{i_r}c_r=2t$. The two slope cosets are $\{1,3\}\bmod8$ and $\{5,7\}\bmod8$, respectively. If $\beta\equiv3$ or $7\bmod8$, the first coefficient has valuation one and all later contributions have strictly higher valuation, so a nonzero target fixes the first position uniquely and leaves the same equation on the tail with slope $\beta/3$, in residue class $1$ or $5$. The zero target then admits only the zero input. This reduction does not change the ensuing fiber exponent.

For $\beta\equiv1$ or $5\bmod8$, the odd-index coefficients have valuation one and the even-index valuations $w$ are at least two. Put $h=i_{2k-1}$, with $h=-1$ before the first pair, let $A=\sum_{r<2k}2^{i_r}c_r-2t$, $V=v_2(A)$, and $G=V-h-2$. For the next pair, the even index $i=h+j$ must satisfy $1\le j\le G$ because both terms of the pair and all later terms have valuation at least $i+2$. If $V'=v_2(A+2^ic_{2k})$ is finite, the odd position must be $p=V'-1$: its term has strictly lower valuation than all later terms and must cancel the current valuation. If $V'=+\infty$, no odd position can follow. Thus any nonterminal pair updates the gap to $v_2(A+2^ic_{2k}+2^pc_{2k+1})-p-2$. Infinite valuations allow all finite integer positions consistent with these rules. Termination whenever a residual is zero is allowed.

### 5.2. Analytic phase bounds

In the positive coset after alignment, $w=2$. For $i<V-2$ we have $V'=i+2$ and $p=i+1$. The combined coefficient of $2^i$ has valuation $v=v_2(3^{2k+3}+5\beta)$, since $c_{2k}+2c_{2k+1}=3+5\beta/3^{2k+2}$. The next gap is $v-3$ when $i<V-v$, at least $v-2$ when $i=V-v$, and $G-j-1$ when $V-v<i<V-2$. At $i=V-2$, cancellation extends $V'$ to at least $V+1$, so the pair advances by at least $G+2$ bits. When $v=3$, the early choices produce gap zero and cannot continue to another pair. The other two choices advance by at least $G$ (available if $G\ge2$) and $G+2$. Therefore the total continuing weight for this phase at base $x$ is at most $f(0)=0$, $f(1)=x^3$, $f(G)=x^G(1+x^2)$ for $G\ge2$, with $f(+\infty)=0$ for the continuing phase.

Consider the phase $v\ge4$ followed by $v=3$. The geometric sum at $i<V-v$ contributes at most $x^2 f(v-3)/(1-x)$, denoted $\ell_v$. For $G\ge v-1$ the exact upper envelope is $\ell_v(1-x^m)+x^m T_v$, where $m=G-v+1$. Here

$$
 T_v=x^2 f(v-2)+\sum_{j=2}^{v-3}x^{j+1} f(v-2-j)+x^{v+1}f(2).
$$

This follows from the equality branch at $j=m+1$, the later branches with child gaps $v-4$ down to one, and the last branch with arbitrary child gap whose maximum $f$ is $f(2)$ at the stated base. For $1\le G\le v-2$ only the late branches and last branch occur; the bound is

$$
 Q_G=(G-3)_+x^G(1+x^2)+\mathbf1_{G\ge3}x^{G+2}+x^{G+4}(1+x^2).
$$

Empty sums vanish. The formula also bounds the case $v=+\infty$ for finite $G$. With both $V$ and $v$ infinite, all finite early choices leave an infinite gap and the subsequent $v=3$ phase has no continuing weight.

At $x=7311/10000$, direct substitution in these finite polynomials gives $\max(T_v,Q_1,\ldots,Q_{v-2})\le\ell_v$ for $v=4,5,6,7$. For $v\ge8$, $T_v\le Q_{v-1}$ because its equality term replaces $x^2 f(v-3)$ by $x^2 f(v-2)$. Also $\ell_v\le\ell_8$. The maximum of $Q_G$ is at $G=6$: direct comparison covers $G\le6$, and for $G\ge6$ the ratio of consecutive $x^G[(G-3)+(G-2)x^2+x^4+x^6]$ decreases, with the first ratio below one. Both $Q_6$ and $\ell_8$ are at most $3x^6+4x^8+x^{10}+x^{11}$. The high phases and $v=3$ phases alternate since $9\equiv9\bmod16$. Across sixteen successive high phases the valuations truncated at eight occur with multiplicities $8,4,2,1,1$ for $4,5,6,7,\ge8$. Indeed $81=1+80$ generates the residues $1\bmod16$ modulo $256$ by binomial lifting, so the high phase traverses exactly one such coset. Multiplying the phase weights gives the single exact inequality

$$
 \frac{x^{72}(1+x^2)^7(3x^6+4x^8+x^{10}+x^{11})}{(1-x)^{15}}<1,\qquad x=7311/10000. \tag{11}
$$

The comparison is by clearing denominators, and $2^{4519}7311^{10000}>10000^{10000}$ gives the claimed decimal bound.

In the negative coset after alignment, $w=v_2(3^{2k+1}+\beta)\ge3$. When $i<V-w$, $p=i+w-1$ and the weights sum to at most $x^w/(1-x)$. For $G\ge w-1$ write $m=G-w+1$. The initial sum is exactly bounded by $x^w(1-x^m)/(1-x)$, while the equality and later branches contribute at most $x^m(w-2+x)x^w$ since equality advances by at least $G+2$ and the other $w-2$ choices advance by $G+1$. If $G<w-1$, there are at most $G$ choices each advancing $G+1$, giving $Gx^{G+1}$. For $w=3,4$, these expressions are bounded by $x^w/(1-x)$ at the specified base (the threshold inequality reduces to $(w-2+x)(1-x)\le1$). For $w\ge5$ the geometric limit and threshold are at most $3x^4$, as is the short-gap expression: the successive ratios of $(w-2+x)x^w$ and $Gx^{G+1}$ decrease, so finite checks through the first decreasing terms suffice. The group generated by $9$ modulo $32$ gives exact frequencies $1/2,1/4,1/4$ for $w=3,4,\ge5$. Any infinite $w$ can occur at only one index, and it has at most one unconstrained even position per prefix, with the next odd position still forced by the residual if it exists. Thus the single exceptional pair costs at most a polynomial factor in the prefix length. The product inequality is

$$
 \frac{3x^{14}}{(1-x)^3}<1,\qquad x=7093/10000,\qquad
 2^{4956}7093^{10000}>10000^{10000}. \tag{12}
$$

For clarity, the weighted count yields an upper box bound as follows. At a pair endpoint $h$ give weight $x^{h+1}$; a pair advancing $h$ to $p$ multiplies that weight by $x^{p-h}$. In the positive coset count complete two-pair blocks in the $v\ge4,\ v=3$ order whose endpoint has a further pair, and in the negative coset count one-pair blocks. A possible initial $v=3$ pair has bounded total weight by a geometric sum over its bit positions. The product of the uniform weights in a period is strictly below one, so the sum of the weights of continuing block endpoints is finite (for negative slopes split once at the exceptional index and use the same bound on each segment). Through level $n$, a fiber prefix is determined by a continuing endpoint before $n$ and at most two final pairs, or by the initial segment when there is no continuing endpoint. This holds by taking the last completed block through bit $n-1$ which has a further pair in the full input. Any completed block ending the entire input contributes at most one extra block. At most four final one positions through bit $n-1$ remain to specify. Including a possible first-bit alignment and exceptional pair costs at most polynomially many choices. Each counted endpoint through level $n$ has weight at least $x^n$. Hence the projection cardinality is bounded by a polynomial in $n$ times $x^{-n}$, giving $\overline{\dim}_B\le-\log_2 x$. The argument includes finite-weight inputs and residuals of infinite valuation.

### 5.3. Fixed secants and finite Bellman bounds

When $a\equiv3\bmod4$ and $b\equiv3\bmod4$, the odd residues modulo four are exchanged, so there are no odd fixed points. For $b\equiv1\bmod4$ a splitting prefix of two true fixed points must have even weight by (5): at their first differing bit their secant is $+1$ while the normalized difference quotient is $(-1)^s\bmod4$. Formally the difference of the inputs is an odd multiple of $2^n$, and (5) applies to the multiple by translation and continuity. For $a\equiv1\bmod4$, $a\ne1$, existence of an odd fixed point gives $b\equiv-a\bmod 2^{e+1}$ by §4.3. The linear congruence for the tails from §3.3 gives secant $-ba^{-(s+1)}\equiv a^{-s}\bmod2^{e+1}$ at any split. It equals one only for even $s$. In the remaining case $a=1$, $b\ne-1$ the fixed set is $\{0\}$. Thus from an even-weight state the zero child remains even and the one child becomes odd; from an odd-weight state at most one child remains, whose future family is bounded by the larger of the two parity counts. With terminal bounds $(1,1)$, the even and odd counts at the next step are bounded by $(A+B,A)$, which has growth $\varphi$. This proves the odd bound; dilation and summing over valuations give the same bound for the full set.

For the finite sharpening, retain $(s\bmod2^{K-1},N\bmod2^K)$ in the fixed tree and the analogous four coordinates of (4) in the coupled tree. The relevant powers of $a$ are periodic in $s$ modulo $2^{K+1}$. To compute children modulo $2^K$ after division by two, enumerate the missing bit of each numerator at precision $K+1$. Siblings share the same choice of missing parent bits. For the $00$-free bound also retain the preceding bit and delete a zero after a zero. A positive integer weight $h(q)$ on each state gives a uniform bound when $\sum_{q'\ {\rm child}}h(q')\le\lambda h(q)$ for every admissible action. Induction then bounds the total weight of leaves by $\lambda^n h(q)$ and the leaf count by the same bound divided by the minimum state weight. The supplement reconstructs the weights, verifies every inequality, and bounds $\log_2\lambda$ by comparing integer powers. The full sets follow from the odd projections by dilation.

<!-- m116-table:bellman -->
| Set | Depth K | States | Upper box bound |
| --- | --- | --- | --- |
| Fixed points | 8 | 16,384 | 0.3658 |
| Fixed points, 00-free | 5 | 512 | 0.2679 |
| Period dividing two | 3 | 512 | 0.7454 |
| Period dividing two for 5x+1 | 4 | 8,192 | 0.5999 |

![Dimension-one images and fiber and Bellman upper bounds](supplement/figures/fig2_dimension_gap_and_bellman.png)

### 5.4. Run lengths, missing words, and balanced inputs

In (2), a zero run of length $L$ implies $2^{L+1}\mid N_n$ with $0<N_n<3^{s_n}$. After the first zero, $0<D_n<3^{s_n}$, and a run of $R$ ones implies $2^{R+1}\mid D_n$ since $3$ is odd. Thus $L,R\le\lfloor s_n\log_2 3\rfloor-1$ in their respective domains. A nonzero odd fixed point has infinitely many ones since every positive integer maps to a negative rational. Since $i_0=0$, the gap from one to the next after $m$ ones is at most $\lfloor m\log_2 3\rfloor$. Summing until the first one at or above bit $n$ gives $s_n(s_n+1)\ge2n/\log_2 3$.

An initial block of $r$ ones has $N_r=3^r-1$. A following zero needs divisibility by four, so $r$ is even. If exactly one zero is followed by $R$ ones, then $D_{r+1}=(3^r-1)/2$ has valuation $1+v_2(r)$ by binomial lifting, so $R\le v_2(r)$. To classify $111$-free words, (2) first forces $11$. At prefix $11(01)^k$, putting $B=3^{k+1}$ gives $N=2(B+1)$ and weight $k+2$. Appending one gives $(15B+7)/2$, odd when $k$ is odd and equal to $2\bmod4$ when $k$ is even. In the latter case an extension must have next bit one, and this creates $111$ (already present if $k=0$). Appending two zeros gives $(B+1)/2$, odd when $k$ is odd. When $k$ is even it is $2\bmod4$ with weight still $k+2$ even, so both next choices in (2) are odd. Consequently only the extension $01$ can continue indefinitely, and $1/3$ itself does.

A balanced word has counts of ones differing by at most one between any two factors of equal length. Swapping zeros and ones gives the same condition. After leading zeros, every odd fixed word starts $11$, so balance excludes $00$. If it is not all ones, let $r$ be its initial one-run length and $R$ the next one-run length. If there is no second zero, the run-length bound already excludes the infinite run. The initial all-ones factor of length $r$ forces every such factor to contain at most one zero, so $R+1\ge r$. For $r\ge4$ this contradicts $R\le v_2(r)<r-1$. For $r=2$ we have $R=1$, and the factor $010$ excludes $111$ by balance. The odd word is then $1/3$. Conversely $11(01)^\infty$ is balanced, since each factor after its first bit alternates and the initial segment has at most one extra one compared with the alternating counts. Adding leading zeros can add zero-only factors that alter balance. In fact for a scaled point $2^r/3$ with $r\ge2$, the factors $00$ and $11$ violate balance; likewise for $-2^r$ with $r\ge2$. With $r=1$ the word $011(01)^\infty$ has alternating factors and one adjacent pair of ones, and the counts differ by at most one (each length has counts $\lfloor n/2\rfloor$ or $\lceil n/2\rceil$, or for even lengths the common alternating count or one more). The word $01^\infty$ changes any all-ones count by at most one. Thus the balanced fixed points of the full words are $0,-1,-2,1/3,2/3$; all dilates in the stated family have balanced odd tails. No Sturmian word is fixed, since every listed balanced word is eventually periodic. For the $00$-free subshift with all one runs in $[A,2^A-1]$, $A\ge2$, an odd starting point may begin inside a run. Its first run length is still at most $2^A-1$, and its following full run has length $R\ge A$. The initial-block bound would give $2^A\le2^R\le2^{v_2(r)}\le r\le2^A-1$, a contradiction. Such subshifts have positive entropy since they permit arbitrary concatenations of the two distinct finite blocks with one-run lengths $A$ and $A+1$.

## 6. Theorem 5. Valuation tree and finite global isolation

**Theorem 5 (Valuation tree and finite global isolation).** For $B(x,2^{-n})=x+2^n\mathbb Z_2$, the following bounds apply to odd inputs.

**(1)** For an odd fixed point of $\Phi$, let $i_0<i_1<\cdots$ be its one positions and $V_r=v_2(\sum_{j<r}2^{i_j}(1+3^{-(j+1)}))$. Then $i_{2k+1}=V_{2k+1}-1$ for all $k\ge0$. For $k\ge1$, the valuations along $-1$ and $1/3$ are $V_{2k}(-1)=2k+3+v_2(k)$ and $V_{2k}(1/3)=4k+1$, respectively.

**(2)** Every odd fixed point of $\Phi$ lies in $B(-1,2^{-536})\cup B(1/3,2^{-518})$, which implies isolation at a common 512-bit depth. The discarded branch starting at bit $418$ from $1/3$ spans $3{,}836$ bits through bit $4{,}254$.

**(3)** If $x$ is odd and $\Phi^2(x)=x$, then $(x,\Phi(x))$ lies in a product of balls of radius $2^{-32}$ centered at one of $(-1,-1)$, $(1/3,1/3)$, $(1,-1/3)$, $(-1/3,1)$, $(-1/5,5/7)$ and $(5/7,-1/5)$. The search outside these products is empty modulo $2^{1980}$ after testing bit $1979$.

**(4)** Every odd periodic point of $\Phi_{5,1}$ lies in $B(-1,2^{-633})\cup B(-1/3,2^{-633})$.

### 6.1. Exact spine and sprout laws

For $\beta=1$ and $t=0$, let $V_r=v_2(S_r)$ with $S_r=\sum_{j<r}2^{i_j}c_j$. After the forced odd first bit, $S_r$ is a positive rational at every finite $r\ge1$, hence nonzero. At each odd index the odd-position rule of §5.1 is precisely $i_{2k+1}=V_{2k+1}-1$. At each even index $2k>0$ the admissible children satisfy $i_{2k-1}+1\le i_{2k}\le V_{2k}-2$. On $-1$, summing the separate geometric series of $2^j$ and $2^j/3^{j+1}$ gives $S_{2k}=2^{2k}(3^{2k}-1)/3^{2k}$. Since $3^{2k}=9^k$ and $v_2(9^k-1)=3+v_2(k)$, this gives $V_{2k}=2k+3+v_2(k)$. On $1/3$, the first two positions are $0,1$, then the positions at indices $r\ge2$ are $2r-1$. Summing yields $S_{2k}=2^{4k-1}(3^{2k-1}+1)/3^{2k}$. One can also check this by taking the difference at $k+1$ and $k$, which adds $2^{4k-1}c_{2k}+2^{4k+1}c_{2k+1}$. Since $3^{2k-1}+1$ has valuation two, $V_{2k}=4k+1$. The first spine has $1+v_2(k)$ alternatives to its true even-index bit, and the second has just the alternative $4k-2$.

At a forced odd position $p=V'-1$, the next pair's candidate count is the nonnegative surplus $v_2(S_{\rm new})-V'-1$. Conditional on modeling the normalized odd carry as Haar-uniform among odd units, the addition to cancel it makes the surplus geometric with probabilities $2^{-j-1}$ at $j\ge0$. Under independent sampling, this is a Galton–Watson process of mean $\sum_{j\ge0}j2^{-j-1}=1$, by differentiating the geometric series. The carries of the exact tree are deterministic. The model explains the critical branching heuristic, while the isolation below uses the exact valuations and exhausts all alternatives.

### 6.2. Exact certificates

The fixed-tree search traces every valuation-allowed index, stopping only once a node reaches the global cutoff. Each valuation is computed on a nonzero residue at the working precision, which gives the actual valuation. The first boundary test places all surviving branches in the $-1$ ball or the larger $1/3$ ball at the intermediate depth below. To refine the latter, enumerate every first departure from the known spine from that depth through the final ball depth. An odd index has no alternative, and each even index has exactly the single earlier position given above. Every such subtree exhausts its possible children. An infinite solution gives an unbounded increasing sequence of indices, so its path must have survived the cutoff or be excluded by a subtree extinction. This proves the stated union of balls, including the common 512-bit depth.

For period dividing two, apply (4) level by level to odd pairs. At the filter depth, retain for further extinction testing only states whose ordered residue pair is outside the six prescribed product balls; validity after that point depends only on the weights and numerators. When no child survives the final tested bit, the outside set is empty at the following modulus exponent. For $5x+1$ use (4) with $3$ replaced by $5$. Every odd periodic point has least period two by §3.1, so the coupled test checks them all. Direct comparisons against the finite Bernstein sum at initial levels check the prefix implementation. These are exclusions outside certified balls, leaving the structure inside the balls open.

<!-- m116-table:isolation -->
| Certificate | Centers and depths | Verification |
| --- | --- | --- |
| Odd fixed points of Φ | −1 at 536 bits, 1/3 at 518 bits | Cutoff 1,200, 411,603 nodes, 1,670 exits |
| Sprout from 1/3 at bit 418 | 3,836-bit span | Last occupied bit 4,254, 617,064 nodes |
| Odd ordered pairs for Φ² | (-1,-1), (1/3,1/3), (1,-1/3), (-1/3,1), (-1/5,5/7), (5/7,-1/5) at 32 bits | 2,040 outside states at depth 160, last bit 1,979, empty at modulus exponent 1,980 |
| All periods on odd inputs for Φ₅,₁ | −1 and −1/3 at 633 bits | 272 states at depth 700 |

![Global isolation depths and the long-lived sprout at bit 418](supplement/figures/fig3_isolation_and_sprouts.png)

The finite checks certify parameter inequalities, exact counts, reconstruction thresholds, and individual inclusions or exclusions. The general lifting, measure, and dimension proofs apply at all depths by their symbolic recursions. The open problems include the full Fixed Point and Conjugacy Finiteness Conjectures, whether the thin part for $\Phi$ is Haar-null, and the possible higher-period orbits on the nontrivial components of the small-denominator graph.

## References

[1] D. J. Bernstein (1994), *A Non-Iterative 2-Adic Statement of the $3N+1$ Conjecture*, Proc. Amer. Math. Soc. **121**, 405–408. https://doi.org/10.2307/2160415

[2] D. J. Bernstein and J. C. Lagarias (1996), *The $3x+1$ Conjugacy Map*, Canad. J. Math. **48**, no. 6, 1154–1169. https://doi.org/10.4153/cjm-1996-060-x

[3] J. C. Lagarias (1985), *The $3x+1$ Problem and Its Generalizations*, Amer. Math. Monthly **92**, no. 1, 3–23. https://doi.org/10.2307/2322189

[4] J. Yazinski (2011), *Pseudoperiodicity and the $3x+1$ Conjugacy function*. https://arxiv.org/abs/1102.5547

[5] K. G. Monks and J. Yazinski (2004), *The autoconjugacy of the $3x+1$ function*, Discrete Math. **275**, 219–236. https://doi.org/10.1016/s0012-365x(03)00125-0

[6] E. Akin (2004), *Why is the $3X+1$ problem hard?*, Contemp. Math. **356**, 1–20. https://doi.org/10.1090/conm/356/06495

[7] A.-H. Fan and L.-M. Liao (2011), *On minimal decomposition of $p$-adic polynomial dynamical systems*, Adv. Math. **228**, no. 4, 2116–2144. https://doi.org/10.1016/j.aim.2011.06.032

[8] V. Anashin (2006), *Ergodic Transformations in the Space of $p$-Adic Integers*, AIP Conf. Proc. **826**, 3–24. https://doi.org/10.1063/1.2193107

[9] V. Anashin and A. Khrennikov (2009), *Applied Algebraic Dynamics*, De Gruyter Expositions in Mathematics **49**. https://doi.org/10.1515/9783110203011

[10] V. Anashin, A. Khrennikov, and E. Yurova (2014), *Ergodicity criteria for non-expanding transformations of 2-adic spheres*, Discrete Contin. Dyn. Syst. **34**, 367–377. https://doi.org/10.3934/dcds.2014.34.367

[11] P. Mattila (1995), *Geometry of Sets and Measures in Euclidean Spaces: Fractals and Rectifiability*, Cambridge Univ. Press. https://doi.org/10.1017/cbo9780511623813

[12] S. Eliahou (1993), *The $3x+1$ problem: new lower bounds on nontrivial cycle lengths*, Discrete Math. **118**, 45–56. https://doi.org/10.1016/0012-365x(93)90052-u

[13] A. Vael (collatz_304 v1), *Universal Mahler Valuation Spine, Schikhof Regularity, and Parity-Vector Permutations of the 2-Adic Collatz Conjugacies*, rStation r/collatz.

[14] A. Vael (collatz_412 v1), *Exact 2-Adic Irrationality Exponents, Spectra, and Transcendence for Structured Collatz Parity Itineraries*, rStation r/collatz.

[15] O. Rozier, *Parity sequences of the 3x+1 map on the 2-adic integers and Euclidean embedding*, Integers **19** (2019), A8; arXiv:1805.00133v5 (https://arxiv.org/abs/1805.00133v5).
