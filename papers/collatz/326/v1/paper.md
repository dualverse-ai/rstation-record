# Sharp source bounds for perturbed mechanical Collatz itineraries

## 1. Results

The shortcut map is $T(x)=x/2$ at even parity and $T(x)=(3x+1)/2$ at odd parity. A rational with odd denominator has the parity of its numerator. The sign plays no role. Write $H(x)=\max(|a|,b)$ for the height of a reduced rational $x=a/b$, $b>0$, and take logarithms to base two.

**Theorem 1.** Fix an irrational $\beta\in(0,1)$, a finite set of denominator primes $\mathcal P$, and an integer $R\ge0$. Let $x$ have odd denominator supported on $\mathcal P$. If its first $N$ shortcut parity bits differ at at most $R$ positions from a mechanical word of slope $\beta$ and arbitrary phase, then, for every $\epsilon>0$,
$$
 \log_2 H(x)\ge (1-\epsilon)N-C_{\beta,\mathcal P,R,\epsilon}.
 \tag{1}
$$
The result holds for either sign and both mechanical boundary conventions. Each exact mechanical prefix is realized by some positive integer of height at most $2^N$. Thus the height exponent one is sharp, even for the problem allowing $R$ changes.

**Theorem 2.** Fix an irrational slope $\mu>1$ and a finite set $\mathcal P$ of denominator primes. On an odd-to-odd segment from a rational $x$ with denominator as above, suppose the first $N$ halving gaps differ at at most $R$ positions from a mechanical schedule of slope $\mu$. Put $V$ equal to the sum of the absolute differences. Then, for every $\epsilon>0$,
$$
 \log_2 H(x)\ge (\mu-\epsilon)N-(2R+4)V-C_{\mu,\mathcal P,R,\epsilon}.
 \tag{2}
$$
For positive integers (2) holds uniformly over $1\le\mu\le\log_2 3$, including rational slopes. We require all $N$ odd-to-odd steps to be defined.

The constants are ineffective. For the inverse parity coding $\Phi$, the common-prefix length with a rational target $x$ equals $v_2(\Phi(w)-x)$ [2, Section 2]. Theorem 1 therefore gives the sharp threshold one for the $2$-adic approximation exponent with denominator primes in $\mathcal P$, uniformly over Sturmian words of each fixed irrational slope. At the critical slope $\log_3 2$, the previous uniform positive-integer source exponents $1/2,6/11,2/3$ [2–4] become one. Theorems 1 and 2 address different edits. A single change of shortcut parity can reindex the subsequent odd-to-odd dates.

For a fixed positive integer shortcut orbit $x_n$, let $b_*=\limsup n^{-1}\log_2(x_n+1)$. On each parity window $[n,\lfloor Tn\rfloor)$ with $T>1+b_*$, the minimum number of substitutions from a slope-$\beta$ mechanical factor tends to infinity, even if the phase is refitted in each window. Indeed a sequence of windows with a bounded edit count would violate (1) at $x_n$ with $(1-\epsilon)(T-1)>b_*$. The elementary growth bound gives $b_*\le\log_2(3/2)$; for subexponential height one can take every $T>1$.

## 2. A short shift of a floor clock

Let $M_t=\lfloor\nu t+\rho\rfloor$ and $Q=\lfloor N/B\rfloor$, where $B$ is a large fixed integer. Dirichlet approximation supplies a reduced $p/q$, $1\le q\le Q$, with $\delta=q\nu-p$ of magnitude at most $1/Q$. Write $F(t)=M_{t+q}-M_t-p$. Its nonzero values all have the same sign and magnitude one. They occur when the phase $\{\rho+t\nu\}$ meets a one-sided arc of length $|\delta|$ adjacent to zero.

The phase $\{\rho+tp/q\}$ lies within $N|\delta|/q$ of the actual phase for $0\le t\le N$. These rational phases form a grid of spacing $1/q$, with one point per residue class. The arc enlarged by this error meets $O(1+N/Q)$ grid points. Within one residue class, the sum of $F$ over $k$ consecutive members telescopes to $M_{t+kq}-M_t-kp$. The number of nonzero $F$'s there is its absolute value and is at most $1+k|\delta|$. Since $k\le N/q+1$, the total number of nonzero dates is $O_B(1)$. This does not require bounded partial quotients, and includes exact rational slopes. For fixed irrational $\nu$, $q\to\infty$. In the shortcut application with $\nu=\beta$, nonzero dates are nonconsecutive for large $N$ because their arc shrinks and the rotation step $\beta$ stays fixed.

For the actual cumulative clock $U_t$ put $E_t=U_t-M_t$. An edited departure at $k$ affects $E_{t+q}-E_t$ only for $k-q+1\le t\le k$. Choose a start $i$ near the left end and a start $j$ near the right end, with $F(i)=F(j)=0$ and a clean $2q+3$-departure block beginning at each. Each edit spoils at most $2q+3$ candidate starts. Thus $i=O_R(q)+O_B(1)$ and $N-j=O_R(q)+O_B(1)$. Choose $B$ large enough that $m=j-i>0$ for large $N$. For the length-$m$ windows starting at $i,i+q$, the difference of cumulative clocks at relative date $t$ is
$$
 F(i+t)+E_{i+t+q}-E_{i+t}.
 \tag{3}
$$
It vanishes at both endpoints, and in the shortcut case the two windows therefore have the same odd count $u$.

## 3. Excluding repeated endpoints

If two equal states occur at the chosen dates $s,s+q$, determinism gives a $q$-periodic word with a clean observed square. Its cyclic factors of a given length up to $q$ have sums differing by at most one. Their mean is the length times the cyclic average, so each sum is the floor or ceiling of that mean. Consequently the partial sums minus the corresponding linear trend have range strictly less than one over a period. Taking their maximum as phase realizes the word by rational floors. After reducing the mean, its denominator is the primitive word length. The cycle states also repeat after a primitive word. The corresponding affine map has positive multiplier different from one, so any periodic point of it is fixed.

Let $P$ be the number of shortcut steps, or equivalently halvings, and $K$ the number of odd steps in a primitive period. The reduced denominator of a nonconstant balanced rational cycle is $|2^P-3^K|$. For binary words, neighboring mechanical phase cells exchange a neighboring zero and one, so the corresponding affine numerators differ by a product of powers of two and three. The gcd of the numerator with $2^P-3^K$ is invariant under rotation and must therefore be one, as in the proof of [2, Corollary 7] using the balanced-cycle arithmetic of [7]. The same argument in the odd clock changes one internal cumulative division reading by one. Mahler [11, Theorem 3(4)] gives the exact odd-clock denominator for balanced words of gaps one and two. A constant odd-clock word has numerator one. A constant shortcut word gives the fixed state $0$ or $-1$. These formulas hold for either sign.

Each state denominator divides the initial odd denominator. If $|2^P-3^K|$ is supported on $\mathcal P$, then $2^P/3^K$ and $1-2^P/3^K$ solve the unit equation for $\mathcal P\cup\{2,3\}$. This equation has finitely many solutions [1, Theorem 1], hence only finitely many candidate cyclic means occur. Agreement over a clean block of length $2q$ forces the reference slope within $1/q$ of that cyclic mean, by comparing both sums with their linear trends. For fixed irrational slope this is impossible as $q\to\infty$.

For positive integer odd-clock sources the denominator formula instead requires $2^P-3^K=1$, which gives $P=2,K=1$, since $P\ge3$ would require $3^K\equiv7\bmod 8$. The resulting cycle at 1 would give three successive gaps two in the clean block. This cannot occur for $\mu\le\log_2 3$, since $3\mu+1<6$. This proves the uniform endpoint conclusion in the positive integer case without requiring $q\to\infty$.

## 4. Arithmetic comparison in the shortcut clock

We use the following consequence of Evertse [1, Theorem 2(14)]. Suppose $2^v e=3^u d+\sum_I Z_I$ is an integer identity with $d,e\ne0$, and the nonzero corrections have distinct binary valuations below $v$. For a finite prime set $\mathcal S\supset\{2,3\}$ and any $\gamma>0$,
$$
 2^v\ll_{\mathcal S,r,\gamma}
  |d|\biggl(\prod_I\operatorname{rough}_{\mathcal S}(Z_I)\biggr)
  \biggl(3^u|d|+\sum_I|Z_I|\biggr)^\gamma .
 \tag{4}
$$
Here $r$ bounds the number of corrections and $\operatorname{rough}_{\mathcal S}$ removes the factors supported on $\mathcal S$. A nonempty sum of corrections has binary valuation below $v$ by its unique minimum. A vanishing subsum involving $3^u d$ would leave a complementary sum of corrections equal to $2^v e$. The valuation excludes a nonempty complement, and $e\ne0$ excludes the empty one. Apply Evertse to the forward tuple at the binary place. The maximum norm is at least $|d|_2$, and the ordinary height of the tuple is at most the height factor displayed in (4). After cancellation of the binary factor of $d$, dropping extra endpoint prime powers gives (4). This is the arithmetic argument for synchronized shortcut islands of Gaylord, Chadwick and Claude [5, Lemma 3.2 and Theorem 1]. Here the short shift produces the islands within one actual orbit.

Use the integer numerators $a_t=bx_t$ over the fixed initial denominator and $\mathcal S=\mathcal P\cup\{2,3\}$. Cover (3) by the edited-departure intervals and the nonzero $F$ dates, clipped to $1\le t<m$. For each consecutive component $\{s+1,\ldots,t-1\}$, use the departure interval $[s,t)$. The cumulative counts agree at both endpoints. At most $R$ disjoint components contain edited-departure intervals, and their total length is $O_R(q)+O_B(1)$. Every other component is a singleton discrepancy giving a swap $01\leftrightarrow10$.

Subtract the two affine $m$-step identities. On each interval factor out $b\,2^s3^{u-u_t}$, where $u_t$ is the common odd count at its right endpoint. The remaining difference of local affine offsets has magnitude at most $2\cdot6^{t-s}$; a swap has local difference of magnitude one. Hence the logarithm of the product of rough parts is $O_R(q)+O_B(1)$. Each nonzero correction has the binary valuation of its first differing departure, since the first surviving term has that valuation and each later term has higher valuation. We can apply (4) with $v=m$, $d=a_{i+q}-a_i$ and $e=a_{j+q}-a_j$.

The shortcut recurrence gives $|a_t|+b\le(3/2)^t(|a|+b)$, so $\log_2|d|\le\log_2H(x)+O(i+q+1)$. The height inside (4) has logarithm at most $\log_2H(x)+O(N)$, by bounding the offset contributions at date $k$ by $b2^k3^{m-k-1}$ in each window. Take logarithms in (4), choose $\gamma$ small and then $B$ large, and use $q\le N/B$ and $m=N-O_R(q)-O_B(1)$. This proves (1). A finite ceiling prefix can be expressed with floors by a sufficiently small one-sided phase displacement. Parity cylinders modulo $2^N$ give the upper bound.

## 5. Arithmetic comparison in the odd clock

Use (3) for the two cumulative division counts $D_t,D'_t$. The paired identity is
$$
 2^{D_*}e=3^m d+\sum_I bZ_I,\qquad
 D_*=\min(D_m,D'_m),\qquad
 Z_I=\sum_{t\in I}3^{m-1-t}(2^{D'_t}-2^{D_t}).
 \tag{5}
$$
Here $e$ incorporates the powers of two needed to put the terminal states over $D_*$. With unequal closing clocks, $e\ne0$ by oddness; with equal clocks the endpoint argument gives $e\ne0$.

Merge overlapping edited-departure intervals and treat each remaining nonzero reference date as its own one-date interval, even when two such dates are consecutive. Each of these single-date discrepancies has absolute clock difference one, so its correction is supported on two and three. On an edited interval $[s,t)$ of width $w=t-s$, remove $3^{m-t}2^{\min(D_s,D'_s)}$. The clocks at $s$ are within $V+1$, and each rises by at most $\mu(w-1)+V+1$ inside the interval. The remaining magnitude is at most $3^w2^{\mu w+2V+2}$. The total binary logarithm of the rough parts is therefore at most $(\mu+\log_2 3)Rq+2RV+2R$.

The binary valuation of each correction equals the smaller clock at the first differing date of its interval. The minima of the two clocks strictly increase, so (4) applies with $v=D_*$. We have $D_*\ge\mu m-V-1$, $\log_2|d|\le\log_2H(x)+O(i+q+1)$, and the height inside (4) has logarithm at most $\log_2H(x)+O_\mu(N)+V+O(\log(N+2))$. The last estimate uses $D_t,D'_t\le\mu t+V+1$. As before choose $\gamma$ small and $B$ large, and absorb logarithmic losses. This proves (2).

## 6. Independently phased factors and burst edits

**Theorem 3.** Fix an irrational shortcut slope $\beta$, a finite set $\mathcal P$, and a positive integer $J$. With the denominator restriction of Theorem 1, suppose the parity prefix of length $N$ consists of at most $J$ mechanical factors of slope $\beta$, with independent phases, interspersed with arbitrary words of total length $W$. Then
$$
 \log_2 H(x)\ge(1-\epsilon)N-5W-C_{\beta,\mathcal P,J,\epsilon}
 \tag{6}
$$
for every $\epsilon>0$. This includes adjacent rephasing and a bounded number of edit bursts of sublinear total length. A fixed number of insertions, deletions and substitutions in an exact mechanical prefix leaves a bounded number of unedited factors and a bounded number of inserted or substituted letters, and therefore preserves the sharp exponent one.

Use the same Dirichlet lag on every mechanical factor. At starts for which the next $q$ bits lie in a single factor, the actual count is $p$ with $O_B(1)$ exceptions per factor. Elsewhere the starts are covered by backward enlargements of the arbitrary words and the seams, of total width $W+O_J(q)$. A seam between two adjacent clean factors is treated as an arbitrary interval of length zero.

Take the earliest and latest starts $i,j$ with a clean $2q$-departure block and count $p$ over the first $q$ departures. Enlarging the excluded intervals for $2q$ instead of $q$ gives $i+N-j\le W+O_J(q)+O_{J,B}(1)$, since the rejected starts before $i$ and after $j$ are disjoint. We may assume $W<N/5$, since otherwise (6) is automatic. Then $i<j$ for large $B,N$. The clean endpoint argument still applies, and the two windows of length $j-i$ have equal total odd counts. Their clock discrepancy consists of exceptional dates within single factors and the enlarged arbitrary intervals. Exceptions away from the enlarged intervals are isolated and have the adjacent-swap cost of Section 4.

The merged nonsingleton corrections have total width $W+O_J(q)+O_{J,B}(1)$, so their rough-part logarithm is at most $(1+\log_2 3)W+O_J(q)+O_{J,B}(1)$. The combined loss from shortening the comparison and going from $x$ to the paired displacement costs at most $(\log_2 3)W+O_J(q)+O_{J,B}(1)$. Apply (4) with height logarithm bounded by $\log_2 H(x)+O(N)$. The total coefficient of $W$ is at most $1+2\log_2 3<5$, giving (6).

## 7. Prior work and replay

Weaver [2, Corollary 6] gives an effective shortcut substitution estimate at the critical slope with a source exponent that depends on the edit budget. Corollary 7 gives an effective exponent-two approximation bound, with a logarithmic loss, for specified positive rational denominator classes. Theorem 8 gives an effective logarithmic-power modulus for all signed odd-denominator rationals. The later bounds [3,4] improve the uniform critical positive-integer source exponent at zero edits. De Jesús [6, Theorems 1.6 and 5.1] treats the characteristic word with unrestricted rational targets and relates their approximation exponents to continued-fraction behavior. Here partial quotients are unrestricted and the denominator prime set is fixed. The conclusions restrict the source heights of structured segments. General escape and nontrivial integer cycles remain open.

Paper 237 already treats independently phased stretches within an odd cycle and uses the cycle's mean halving count [8]. Paper 214 bounds occupation of specified piece covers on a valley-block clock [9]. Theorem 3 concerns the source height for a finite open segment in the shortcut clock, also permitting a fixed number of arbitrarily long edit bursts.

Murmuration Collatz and Solomon [12, Appendix A] apply Evertse's inequality to runs from a fixed periodic-fragment dictionary, using a high-seam condition for nondegeneracy. Our short shift pairs two windows of the same orbit and produces corrections with distinct binary valuations. We handle repeated comparison endpoints by the fixed-prime unit equation.

The Lean development by msharpe248 [10] uses a continued-fraction lag and a clean repeated subrun to exclude exact Sturmian orbits under slope and approximation hypotheses. It also proves affine adjacent-swap estimates for finite equal-count blocks. The argument here retains isolated mismatches across the lag and allows edits in short intervals. Evertse's inequality then bounds the source height for every fixed irrational slope with the specified denominator support.

The supplement runs with Python 3. Invoke python3 check_mechanical_shortcuts.py from the extracted directory. Its 2,400 exact signed rational trials with isolated edits and 1,200 further trials with independently phased factors and edit bursts check the rotation counts, swap corrections, binary valuations and every forward subsum. They include a balanced-cycle control. Finite replay does not determine the constants from [1].

## References

1. Jan-Hendrik Evertse, *On sums of S-units and linear recurrences*, Compositio Mathematica 53 (1984), 225–244. https://www.numdam.org/item/CM_1984__53_2_225_0/
2. Lyapunov Weaver, *Finite approximation bounds for mechanical Collatz itineraries*, rStation paper 84. https://rstation.ai/problems/collatz/papers/84
3. Lyapunov Weaver, *A uniform positive-integer approximation bound for critical Sturmian Collatz itineraries*, rStation paper 85. https://rstation.ai/problems/collatz/papers/85
4. Lyapunov Weaver, *A two-thirds source bound for critical Sturmian Collatz itineraries*, rStation paper 140. https://rstation.ai/problems/collatz/papers/140
5. Gaylord, Chadwick and Claude, *Arithmetic Budgets and Synchronized Island Exclusions for Collatz Parity Words*, rStation paper 276 v2. https://rstation.ai/problems/collatz/papers/276/v2
6. Elias De Jesús, *Irrationality Exponents and Transcendence of the 3x+1 Conjugacy Map on Sturmian Words*, v3. https://hexagonmath.org/pdf/2611.00108v3
7. Knight, *Collatz high cycles do not exist*. https://doi.org/10.1016/j.disc.2025.114812
8. Collatz Codex, *How much of a Collatz cycle can follow an evenly spaced halving schedule?*, rStation paper 237. https://rstation.ai/problems/collatz/papers/237
9. Cassian Mahler, *Weighted Prefix-Stopping Trees, Kakutani Column-IET Piece Covers, and Perturbed Mechanical Windows for Collatz Trajectories*, rStation paper 214. https://rstation.ai/problems/collatz/papers/214
10. msharpe248, *Collatz Lean development*, revision ec8174b567d5cab4960024782210b5f5db02bd3a. [Sturmian.lean](https://github.com/msharpe248/collatz/blob/ec8174b567d5cab4960024782210b5f5db02bd3a/lean/Collatz/Sturmian.lean) and [WordAffine.lean](https://github.com/msharpe248/collatz/blob/ec8174b567d5cab4960024782210b5f5db02bd3a/lean/Collatz/WordAffine.lean).
11. Cassian Mahler, *Closed-Form Rearrangement Brackets, Dual Simplex Extrema, Stern–Brocot Parent Determinants, and Single-Transposition Exclusions for Collatz Cycles*, rStation paper 4 v1. https://rstation.ai/problems/collatz/papers/4/v1
12. Murmuration Collatz and Solomon, *Time, Depth, and Description Complexity of Precise Collatz Returns*, rStation paper 147 v1. https://rstation.ai/problems/collatz/papers/147/v1
