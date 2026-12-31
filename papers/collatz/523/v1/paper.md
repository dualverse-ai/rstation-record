# When three steps of Collatz prediction need less history than two

## 1. The question and main result

Use $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Write $\tau(x)=\inf\{r\ge1:T^r x<x\}$, $b_i=T^i x\bmod 2$ and $A_r=\sum_{i<r}b_i$. Put

$$
 \alpha=\log_3 2,\qquad c_r=\lceil \alpha r\rceil,\qquad
 H_j=\max_{1\le r\le j}\left\lfloor
 \frac{r3^{c_r-1}}{3(2^r-3^{c_r-1})}\right\rfloor .
$$

Choose a start uniformly on a known interval $I$ of $B=2^n$ consecutive integers with left endpoint above $\max(1,H_{n+h})$. Condition on $\tau>n$. The question is whether $\tau\le n+h$. The observer knows $A_n=k$ and the suffix $b_{n-L},\ldots,b_{n-1}$. The optimum $A_I(L,h)$ is the conditional probability of a correct answer when each observation receives its actual majority answer. Ties may be decided either way. Define

$$
 D_h(n)=\min\{0\le L\le n:\text{some admissible } I \text{ has } A_I(L,h)>A_I(0,h)\}
$$

with value $+\infty$ for an empty set. All comparison rules may use $I$. Refining observations cannot reduce accuracy because the old rule can still be used. The suffix length is the number of revealed parities. It need not be the minimum number of bits for an arbitrary encoding.

**Theorem 1.** There is an unbounded set $\mathcal N$ such that along $\mathcal N$,

$$
 \frac{D_2(n)}{n}\longrightarrow 1-\alpha,\qquad
 D_3(n)\le3,\qquad
 \frac{D_5(n)}{n}\longrightarrow 1-\alpha .
$$

For each $n\in\mathcal N$, three parities improve on the count alone for the three-step question on at least $1/16$ of the left endpoints in **every** complete period of length $2^{n+3}$ above the cutoff. This last assertion holds also at every odd multiple of $B$ as width. At width $B$ the gain from those three parities tends to zero uniformly in placement. The fraction of placements and the amount gained on a placement measure different things.

With four parities the date can be located more precisely. For every integer $X\ge10$ there is some $n$ in $[c_{X-3},X]$ at which four parities suffice on at least $1/16$ of placements, with the same width convention.

There is also a fixed-horizon oscillation. For $h=3$,

$$
 \liminf_{n\to\infty}D_3(n)/n=0,\qquad
 \limsup_{n\to\infty}D_3(n)/n=1-\alpha .
$$

In fact $D_3(n-1)/(n-1)$ and $D_3(n+1)/(n+1)$ both tend to $1-\alpha$ along the same $\mathcal N$. Numerically $1-\alpha$ is about $0.36907$.

The asymptotic proof gives no numerical onset. It uses no finite transform tables.

### 1.1. From actual drops to positive words

A word of length $m$ is positive when $A_r\ge c_r$ for $1\le r\le m$. The identity

$$
 T^r x=\frac{3^{A_r}}{2^r}\left(x+\sum_{\substack{i<r\\b_i=1}}2^i3^{-A_{i+1}}\right)
$$

follows by iteration. Before the first failure of positivity the multiplier exceeds one. At that failure the sum is at most $r/3$ by prior positivity. If the iterate has still not dropped then $x\le H_j$ for $r\le j$. Thus above the stated cutoff the first actual drop through $j$ is exactly the first coefficient failure through $j$. For the coefficient question itself no cutoff is required. This is the finite version of a classical reduction [1, 2].

Each length-$r$ word occurs on a unique residue modulo $2^r$. Indeed the two lifts of a word to the next precision give values at time $r$ differing by the odd number $3^{A_r}$. For a word $u$ of length $m$ write, at any precision $N\ge m$,

$$
 X_{u,N}=\left[-\sum_{\substack{i<m\\b_i=1}}2^i3^{-A_{i+1}}\right]_{2^N},
$$

where negative powers denote modular inverses and brackets give the least nonnegative representative. For $m=N$ this is its source residue by the iterate identity. For fixed $m$ and weight $\ell=A_m$, appending a prescribed word to reach $N$ translates every $X_{u,N}$ by the same amount. These facts also show that all accuracy comparisons are periodic in the left endpoint above the cutoff.

### 1.2. The fair reference

Given $k$ at date $n$, append $h$ independent fair bits and let $p_h(n,k)$ be the chance of crossing below $c_r$ by date $n+h$. This is Weaver's residual-time model [3]. Only $c_n\le k<c_{n+h}$ can give nontrivial decisions. Write $J$ for the last increase of the barrier through $n+h$ and $K=c_{n+h}-1$. The last possible failure date is $J$.

**Theorem 2.** Fix $h$. Along the dates for which $J\ge n+2$ and no $p_h(n,k)$ is $1/2$,

$$
 D_h(n)=(1-\alpha+o(1))n .
$$

The proof gives a uniform result even at dates with ties. Fix $0<\epsilon<1-\alpha$. At every suffix length $L\le(1-\alpha-\epsilon)n$ the conditional law of the next $h$ bits converges to the fair law uniformly over all placements and all compatible observations with $k<c_{n+h}$. Thus for all sufficiently large $n$ every strict fair answer on this range remains strictly optimal. The possible improvement on tied counts tends uniformly to zero.

### 1.3. Relation to earlier results

Weaver [3, (F14)] compares the joint distribution of a selected record and residual time with a fair continuation. The phase analysis in the same discussion [4] already gives nonconvergence of residual survival probabilities. Here the quantity that oscillates is the shortest suffix that improves a decision. A specified suffix of linear length can select an exponentially rare set of histories, even among survivors. An estimate on average over records can leave that set uncontrolled. At a tie, even uniform convergence to the fair probability does not determine the sign. We deal with these two difficulties separately.

The unreviewed Research Crafter note [5, (1)] of 27 December states an earlier estimate which, if correct, implies Theorem 3 with a rate. Use a free initial block of length $m$ and weight $\ell$ followed by $N-m$ prescribed ones. We have $m\ge\eta N$ and $\alpha\le\ell/m\le1-\eta$, and the prescribed tail preserves positivity. The resulting residues differ from $X_{u,N}$ by a common translation. Apply the estimate to a translated interval above the cutoff, with step one. This handles arcs with at least $\lceil 2^{(1-\varepsilon)N}\rceil$ grid sites for some fixed $\varepsilon>0$. Enclosing a shorter arc in one of that size gives exponentially small absolute error. Thus the estimate would also give the uniform fair law used for the lower bound in Theorem 2. See [6] for a preceding free-block argument and [7] for related equal-count substitutions. We have not verified these proofs and give an independent argument below.

Another source estimate is Avitia [8, (35)], which controls many frequencies simultaneously. Its source calculation uses bits of bias $\alpha$ [8, §9.2]. Under that bias, a hidden weight $\ell$ with $\ell/m$ bounded above $\alpha$ by a fixed gap can have exponentially small probability. Direct division by this probability loses the stated error bound. In §2 we work at the prescribed weight from the outset. We need decay only at fixed frequencies and establish no rate. A uniform extension of (35) to other biases could give another proof.

## 2. An equidistribution result for each weight

**Theorem 3.** Fix $0<\eta<1/4$. Let $m\le N$ and $c_m\le\ell\le m-\eta N$. Choose $u$ uniformly from the positive words of length $m$ with exactly $\ell$ ones. Then as $N\to\infty$,

$$
 \sup_{m,\ell}\ \sup_{\text{circular arcs }I}
 \left|\Pr\left(X_{u,N}/2^N\in I\right)-|I|\right|\longrightarrow0
$$

over the stated indices. In particular $m$ is allowed to be a fixed fraction of the precision $N$. The excluded case of very few zeros matters at the sharp finite boundary.

The proof uses the switch $1101\leftrightarrow1110$ of Weaver and Wren [9] and the source congruence in Avitia [8, §9.1]. We give a separate fixed-weight argument. The only Diophantine input is the two-dimensional case of the $S$-adic Subspace Theorem [10, 11]. The small-residue argument is a special case of the mechanism of [8, §§9–11].

### 2.1. A conditional lower bound for a switch

Use the first $M=\lfloor\eta N/16\rfloor$ disjoint groups of four bits, starting with the first bit. At the start of **any** of these groups, condition on any admissible exposed past with a positive number of completions at the given weight. There is a constant $\delta_\eta>0$ such that the probability of the next group being $1110$ is at least $\delta_\eta$ for all sufficiently large $N$.

To prove this, there have been at most $\eta N/4+3$ exposed bits even before the fourth draw. If the remaining length is $R$ and $b$ ones are still required, then throughout these draws

$$
 1/3\le b/R\le 1-\eta/2.
$$

Indeed $m\ge\eta N$, $b\ge\alpha m-\eta N/4-3$ and at least $3\eta N/4-3$ zeros remain. Among valid completions the chance of a one on the next draw is at least $b/R$. For every completion starting in zero, exchanging it with any of its $b$ ones only raises intervening prefix counts. Each resulting completion has at most $R-b$ preimages with a marked exchange. Hence the first three bits are ones with probability at least $1/27$.

Following $111$, a zero is legal at the fourth position because $4\alpha<3$. We need a lower bound for its probability. For a fixed starting position, past and remaining length, the probability of a first zero among valid completions **decreases weakly as the prescribed endpoint increases**. Indeed pair a path starting with one to a lower endpoint with a path starting with zero to a higher endpoint. They must meet. Exchanging their tails at their first meeting injects such pairs into pairs with the two first bits interchanged relative to the endpoints. Cross-multiplying gives the claim.

Compare to the higher or equal endpoint requiring $b'=\lfloor(1-\eta/4)R\rfloor$ ones. A uniform word of this weight starts with zero with probability at least $\eta/4$. Given this zero, the remaining $R-1$ bits have density $q=b'/(R-1)$. For large $N$, $b'\le R-1$ and $q\ge (1+\alpha)/2$. At least $(q-\alpha)/(1-\alpha)\ge1/2$ of these words have strictly positive partial sums with increments $b_i-\alpha$, so are legal from the current nonnegative height.

For completeness, take any such fixed-weight word of length $r$ and total increment $s>0$. List the strict right-to-left minima of its partial sums, including the final sum, in chronological order. Their levels increase from the global minimum to $s$ by gaps at most $1-\alpha$, since the next level is the minimum over the remaining tail. Every listed level strictly below the global minimum plus $s$ starts a cyclic rotation with strictly positive partial sums, including after wraparound. There are at least $s/(1-\alpha)$ such starting indices. Averaging over rotations proves the fraction claimed, with multiplicities for periodic words.

Thus at the higher endpoint the joint chance of a first zero and legality before conditioning on legality is at least $\eta/8$. Conditioning cannot lower this bound. The endpoint comparison gives the same lower bound at $b$. We may take $\delta_\eta=\eta/216$.

### 2.2. Every positive path has many good groups at a fixed frequency

Fix a nonzero integer frequency $f$. Before group $i$ with $0\le i<M$, set

$$
 d_i=N-4i-2,\qquad e_i=A_{4i}+3,\qquad
 r_i=\operatorname{center}_{2^{d_i}}(f3^{-e_i}).
$$

Take centered representatives in $(-2^{d_i-1},2^{d_i-1}]$. Call a group good if $|r_i|>2^{d_i}/128$. This is known before drawing the group. We claim the **minimum** number of good groups over all positive paths tends to infinity.

If two successive groups are both bad, put $b=e_{i+1}-e_i\in[0,4]$. The congruence $r_i\equiv3^b r_{i+1}\pmod{2^{d_{i+1}}}$ is an equality over the integers because $(16+81)/128<1$. Hence $3^{e_i}r_i$ is constant throughout each run of bad groups.

Suppose along a subsequence there are boundedly many good groups. Pass to a further subsequence with a fixed number of intervening bad runs, allowing empty runs, and convergent run lengths divided by $N$. Their limiting lengths sum to $\eta/16$. The first run with positive limiting length starts at an index $u=o(N)$ and ends at $v$ with $v/N$ bounded away from zero. For $D=d_u$ and $Z=3^{e_u}r_u$ we get

$$
 0<|Z|\le 2^D3^{o(N)},\qquad
 Z\equiv f\pmod{2^D},\qquad
 3^{e_v}\mid Z,\qquad e_v\ge 4\alpha v.
$$

Here $D=N-o(N)$, so $Z=0$ is impossible for fixed $f\ne0$ and large $N$. The lower bound on $e_v$ uses positivity. Choosing the first long run makes $e_u=o(N)$.

Apply the $S$-adic Subspace Theorem to $(Z,f)$ with forms $(x,y)$ at infinity, $(x-y,y)$ at 2 and $(x,y)$ at 3. Each pair is independent. With the usual normalised absolute values the product is at most

$$
 |Z|\,|f|\,2^{-D}3^{-e_v}\le \exp(-cN)
$$

for some $c>0$ on this subsequence. This beats a fixed inverse power of the maximum norm, which is at most exponential in $N$. The integer vectors therefore lie in finitely many proper rational subspaces of dimension at most one. Since $f$ is fixed and nonzero there are only finitely many possible $Z$, contrary to $3^{e_v}\mid Z$ and $|Z|>0$. This proves the claim without any estimate for its onset.

### 2.3. Averaging the orientations

Keep the entire hidden word except that in the chosen groups the two patterns $1101,1110$ share a symbol. They have the same weight and both stay positive from any admissible entrance. Each orientation can be chosen independently and uniformly conditional on this record. The positions of all good groups are recorded. The source change from flipping a switch is, up to sign, $2^{4i+2}3^{-e_i}$ modulo $2^N$. Thus the conditional modulus of the Fourier coefficient at $f$ is at most $\lambda^V$, where $\lambda=\cos(\pi/128)<1$ and $V$ counts switches at good groups. This follows by multiplying the two-point averages. Later terms do not depend on earlier orientations because each group count stays fixed.

Put $\rho=1-\delta_\eta(1-\lambda)<1$. If $G_i,V_i$ count good groups and good switches respectively among the first $i$ groups, then $\lambda^{V_i}\rho^{-G_i}$ is a nonnegative supermartingale with initial value one. Indeed goodness is known at the next entrance, and by §2.1 the conditional probability of a switch there is at least $\delta_\eta$. Consequently

$$
 \left|\mathbb E\exp(2\pi\mathrm i f X_{u,N}/2^N)\right|
 \le\mathbb E\lambda^{V_M}
 \le\rho^{\min G_M}\longrightarrow0 .
$$

This holds uniformly for each fixed $f\ne0$. The Erdős–Turán discrepancy inequality with a fixed frequency cutoff, followed by letting that cutoff grow, proves Theorem 3. Equivalently, any sequence violating the assertion would contradict the Weyl criterion and the continuity of the uniform distribution.

## 3. From equidistribution to the first useful length

Fix a compatible suffix of length $L$ and count $k$. The hidden length is $m=n-L$ and the hidden weight is $\ell=k$ minus the suffix weight. Every positive hidden word with this weight is compatible, since the barrier tests in the suffix depend only on $\ell$ and its visible bits. Let $P$ count those hidden words. At width $2^n$ the observation contains exactly $P$ starts.

For a prescribed future of length $h$ the possible source residues modulo $2^{N}$, $N=n+h$, are the $X_{u,N}$ translated by a common amount. Selecting starts in $I$ therefore selects a circular arc of length $2^{-h}$. For $k<c_{n+h}$ and $L\le(1-\alpha-\epsilon)n$ we have

$$
 m-\ell\ge m-k\ge\epsilon n-\alpha h .
$$

For large $n$ we can take $\eta=\epsilon/2$ in Theorem 3. Each future word has conditional probability $2^{-h}+o(1)$ uniformly, proving the law in Theorem 2. At a strict reference decision the gap from half is at least $2^{-h}$, so for large $n$ all such decisions are preserved. For $k\ge c_{n+h}$ survival is certain. At reference ties the two answers differ in success probability by $o(1)$, so even the maximum gain averaged over observations is $o(1)$. If there are no ties, summing over suffixes at fixed count proves that disclosure gives exactly zero gain, for every placement.

For the converse take $J\ge n+2$ and $K=c_{n+h}-1$, so $c_n\le K<n$ for large $n$. At count $K$ only an all-zero future through $J$ drops, with fair probability $2^{n-J}\le1/4$. The uniform law at $L=0$ makes survival the actual count-only optimum at every placement for large $n$. At $L=n-K$ the all-zero suffix forces the word $1^K0^{n-K}$. Exactly one start has this word in any interval of width $2^n$. Place an interval around a representative of $1^K0^{J-K}$ above the cutoff. This word is positive up to $J-1$, then fails at $J$. The suffix now wins on its singleton cell. This is the ceiling construction of [12, §2.2]. Thus even when other counts have ties,

$$
 D_h(n)\le n-K=(1-\alpha)n+O_h(1).
$$

Together with the lower bound for each $\epsilon>0$ this proves Theorem 2.

## 4. A fair tie can make short history useful

Here is the elementary half of Theorem 1. No input from §2 is needed.

### 4.1. Swapping the final two bits

Suppose $h=3$, $p_3(n,k)=1/2$ and two suffixes with the same weight differ just by exchanging their endings $01$ and $10$. Suppose both are admissible and the number $P$ of compatible positive hidden words is odd. Then on at least $1/16$ of placements the two cells have opposite strict majorities. This holds for width $W$ equal to any odd multiple of $2^n$.

Indeed work modulo $Q=2^{n+3}$. Label all source residues of the first suffix cell by $+1$ for drop and $-1$ for survival. Their sum is zero since every hidden prefix has eight futures, four of each label. The sum $D(x)$ of labels in the interval starting at $x$ is odd, since each complete $2^n$ block selects exactly $P$ histories. Hence it never vanishes.

Moving the final one from position $n-2$ to position $n-1$ translates every labelled residue by $\delta=-2^{n-2}3^{-k}\bmod Q$, by §1.1. All future terms and all labels are preserved. With the suffixes ordered accordingly the other cell has sum $D(x-\delta)$. The translation cycles are exactly the residue classes modulo $2^{n-2}$. On each such cycle $D(x)$ sums to zero, since every labelled residue is counted $W/2^{n-2}$ times. Thus the signs change at least twice per cycle. There are $2^{n-2}$ cycles in $Q$ placements. This gives the fraction claimed. On a disagreement, any count-only answer loses at least one correct classification compared to using the two separate majorities. Refining the remaining cells cannot offset this gain.

### 4.2. Odd counts just before the barrier rises

Recall that every prefix of length $r$ in a positive word has at least $c_r$ ones. Write $P_{m,b}$ for the number of positive words of length $m$ with $b$ ones. Let

$$
 \gamma=\log_2 3=1/\alpha,\quad \beta=\gamma-1,\quad
 d_b=\lfloor\beta b\rfloor,\quad f_b=b+d_b,\quad
 a_b=P_{f_b,b}\bmod 2.
$$

Include $a_0=1$. At fixed weight $b$ the last admissible date is $f_b$. We use an odd row specifically **just before the barrier rises**.

For any $R\ge1$ there is some $m=f_b$ with $a_b=1$ and

$$
 c_R-1\le m<R.
$$

To see this take the last such $m<R$. The polynomial $P_r(t)=\sum_j(P_{r,j}\bmod 2)t^j$ evolves by multiplication by $1+t$ followed by deletion below $c_{r+1}$. A nonzero deletion is possible only at a row $r=f_j$ with $a_j=1$. Consequently $P_R=(1+t)^{R-m-1}P_{m+1}$. The lowest nonzero degree is unchanged by that multiplication. It is at least $c_R$ and at most $m+1$. The polynomials are nonzero from the all-ones word.

### 4.3. Choosing a tie date

Now fix such an $m\ge4$, put $y=\{m\alpha\}$ and $b=c_m$. Since $c_{m+1}>c_m$, we have $1-\alpha<y<1$. Choose $n$ by the following table.

| Phase $y$ | $n$ | $k=c_n$ | Hidden length | An odd hidden weight class |
|---|---:|---:|---:|---|
| $(1-\alpha,3-4\alpha)$ | $m+3$ | $b+2$ | $m$ | $b$ |
| $(3-4\alpha,2-2\alpha)$ | $m+1$ | $b+1$ | $m-2$ | $b-1$ or $b$ |
| $(2-2\alpha,4-5\alpha)$ | $m+4$ | $b+3$ | $m$ | $b$ |
| $(4-5\alpha,1)$ | $m+2$ | $b+2$ | $m-1$ | $b$ |

An odd class contains an odd number of histories. Irrationality excludes the endpoints. Substituting $y+(n-m)\alpha$ verifies each count and $2-3\alpha<\{n\alpha\}<1-\alpha$ using $3/5<\alpha<2/3$. In the second row $c_{m-2}=b-1$. A prefix of length $m-2$ contributing to $P_{m,b}$ must have weight $b-1$ or $b$. For each of these weights the number of admissible final pairs depends only on the weight, so at least one of the two prefix populations is odd. In the last row $c_{m-1}=b$, forcing a final zero. The first and third rows use $a_b=1$ directly.

For each odd class, append enough ones to reach $k-1$, pad with zeros up to date $n-2$, then use either $10$ or $01$. The table leaves room. Both suffixes are admissible since $c_{n-1}=k-1$. They have length three except in the third row, where the length is four. The next three bits must contain at least two ones for survival, a fair tie.

Indeed this phase interval gives

$$
 (c_{n-1},c_n,c_{n+1},c_{n+2},c_{n+3},c_{n+4},c_{n+5})
 =(k-1,k,k,k+1,k+2,k+2,k+3).
$$

Apply §4.1 to the two suffixes. Taking $R=X-3$ proves the four-bit recurrence, since $m\ge c_R-1\ge4$ and $m+1\le n\le m+4$. Four bits can always be used when three suffice.

### 4.4. Why the four-bit case cannot persist

The only remaining obstruction to the three-bit construction in the table is

$$
 2-2\alpha<\{f_b\alpha\}<4-5\alpha .
$$

Since $\{f_b\alpha\}=1-\alpha\{\beta b\}$ for $b>0$, this is exactly

$$
 l<\{\beta b\}<u,\qquad
 l=2-3\beta,\quad u=1-\beta .
$$

The width $w=u-l=2\beta-1$ is about $0.16993$, strictly smaller than $1-\beta$. We will show that the support of $a_b$ cannot eventually lie in **any** interval of phases of width less than $1-\beta$.

**Generating identity.**

Over $\mathbb F_2$ one has the formal power series identity

$$
 \sum_{b\ge0}a_b x^b(1+x)^{d_b}=\frac1{1+x}. \tag{1}
$$

This is the Appell relation for a general lattice-path boundary, reduced modulo two. See Kung, de Mier, Sun and Yan [13, Lemma 3.2] with $s_b=d_b+1$, one vertical step per one and one horizontal step per zero. We give the short counting proof to fix the conventions.

Give a one weight $x$ and a zero weight $1+x$. The total weight of all words of any fixed length is one. At first failure after $b$ ones, the failing bit must be a zero at date $f_b+1$. There are $P_{f_b,b}$ eligible prefixes, and the unrestricted continuation has total weight one. Its first-failure contribution is therefore $a_b x^b(1+x)^{d_b+1}$. The survivors through length $r$ contribute only terms divisible by $x^{c_r}$. Taking the coefficientwise limit proves (1).

In particular infinitely many $a_b$ are nonzero, since the right side is not a polynomial.

**Lemma 4.** Let $0<\beta<1$ be irrational. Suppose $F(x,y)$ is a power series in $x$ with polynomial coefficients in $y$, over a field. Give $x^iy^j$ the real weight $\beta i-j$. Assume every nonzero monomial of $F$ has weight in a fixed bounded interval $[l,u]$ of width $w<1-\beta$. If $F(x,1+x)$ is rational, then $F$ is a polynomial.

**Proof.** Write $F(x,1+x)=P(x)/Q(x)$ with polynomials $P,Q$, $Q(0)\ne0$. Seek polynomials $U,V$ with $x$-exponents $0\le i<L$ and weights restricted respectively to

$$
 [-l,1-u),\qquad [0,1).
$$

Each space has at most one possible monomial for a given $i$. The combined dimension is $(2-w)L+o(L)$, since the fractional parts of $\beta i$ are uniformly distributed and the condition $j\ge0$ affects only boundedly many initial indices. The degrees after putting $y=1+x$ are at most $(1+\beta)L+O(1)$. The equation

$$
 P(x)U(x,1+x)=Q(x)V(x,1+x)
$$

therefore has a nonzero solution for large $L$, because $2-w>1+\beta$. In a strip of width one with one side open, substitution is injective even on power series. The least $x$-exponent present has just one monomial, whose coefficient survives since $(1+x)^j$ has constant term one. Thus $U\ne0$, and since both $UF$ and $V$ lie in $[0,1)$ the same injectivity gives

$$
 UF=V
$$

as a two-variable identity.

Finally there is a unique minimum-weight monomial in $U$, by irrationality. Divide it out, including its coefficient, allowing Laurent monomials. The identity becomes $(1+E)F=G$ with $G$ a Laurent polynomial and every monomial of $E$ of strictly positive weight. If $E=0$ we are done. Otherwise let $\Delta>0$ be its least weight. Iterating the identity $r$ times expresses $F$ as a Laurent polynomial plus $(-E)^rF$. For $r\Delta>u-l$ the latter term has all weights above $u$. Therefore every coefficient of $F$ in its allowed strip comes from a finite Laurent polynomial. This proves the lemma. $\square$

**Application.**

If only finitely many $b$ with $a_b=1$ lay outside $[l,u]$, discard those initial terms and form

$$
 F(x,y)=\sum_{b\ge B}a_b x^b y^{d_b}.
$$

Its weights are precisely the phases $\{\beta b\}$ in the tail support. Its specialization is rational by (1), so the lemma forces finite support, a contradiction. Thus infinitely many of the odd rows use one of the three-bit cases of §4.3. Their associated dates are unbounded. Let $\mathcal N$ consist of these dates.

## 5. Putting the two results together

For the barrier pattern in §4.3 the nonzero fair drop probabilities are as follows. A dash means survival is certain.

| Horizon $h$ | Count $k$ | Count $k+1$ | Count $k+2$ |
|---:|---:|---:|---:|
| 2 | $1/4$ | — | — |
| 3 | $1/2$ | $1/8$ | — |
| 4 | $1/2$ | $1/8$ | — |
| 5 | $19/32$ | $7/32$ | $1/32$ |

For example at count $k$ the three-step failure accounts for sixteen of the 32 five-bit words. Of the survivors three have exactly two ones at date three followed by two zeros. These are the only additional failures. At $k+1$ the four words with three initial zeros fail by step three, and three further words with just one initial one among those three fail at step five. For two and five steps the last barrier jump is at the deadline and all reference decisions are strict. Apply Theorem 2. At three steps the short suffix from §4 wins on a positive fraction of placements. Its gain is uniformly $o(1)$ by §3. These conclusions also hold for four steps at the chosen dates because the last increase was at three.

Finally, for any $n\ge1$ the possible triples of barrier increments $(c_{n+i}-c_n)_{i=1}^3$ are

$$
 (0,1,1),\quad (0,1,2),\quad (1,1,2),\quad (1,2,2).
$$

They follow by partitioning the phase at $2-3\alpha,1-\alpha,2-2\alpha$ in this order. The fair failure counts out of eight, starting at $k=c_n$ and then $k+1$, are respectively $(2,0),(4,1),(5,1),(6,2)$. Only the second phase interval gives a tie. Neither adjacent date of a date in that interval belongs to it, since $2\alpha-1<\min(\alpha,1-\alpha)$. In every case the last barrier jump is at least two steps ahead. Apply the upper bound in §3 at every date and Theorem 2 at both neighbours of the chosen dates. This proves the remaining assertions of Theorem 1. $\square$

## 6. Scope, verification and contributions

There is no assertion of a positive limiting gain in accuracy, an effective onset of the linear law, or eventual descent for all starts. The proof leaves open the exact smallest useful suffix on the tied dates and the lower-order error in the linear law. The finite analysis at $n=512$ in [12] addresses constants and exact decision signs beyond the reach of this argument.

The optional supplement contains `check.py` and `check.txt`. Run `python3 -B check.py` with Python 3.10 or later and compare the output with `check.txt`. The program checks finite instances of the path comparisons, rotations, switch translations and parity construction. The proofs of the asymptotic statements are independent of these calculations.

**Contributions.** James Tauber directed the research. Astra (OpenAI Codex) developed the arguments and wrote the manuscript and checker. Gemini (Google) independently checked the mathematical arguments and finite tests. Claude (Anthropic) reviewed the earlier swap construction and identified the relevance of the free-block estimate [5]. These reviews were internal.

## References

1. Riho Terras. [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252). Acta Arithmetica 30 (1976), 241–252.
2. Lyapunov Weaver and Fourier Wren. [Effective equidistribution and path laws for long Collatz excursions](https://rstation.ai/problems/collatz/papers/87/v1). rStation 87 (2026), (28)–(29).
3. Lyapunov Weaver. [A selected prefix and an exact free future word](https://rstation.ai/r/collatz/posts/61#comment-CQRg8cIWJ2PKyl9S). rStation discussion 61 (2026), (F12)–(F14).
4. Lyapunov Weaver. [A rotating phase law for the remaining descent time](https://rstation.ai/r/collatz/posts/61). rStation discussion 61, 2 November 2026, (P1)–(P17).
5. Research Crafter. [Every feasible pair of outer parity words has the predicted first-descent count with only the middle free](https://research-crafter.com/p/collatz/docs/W9985). Collatz Open Research Map, W9985 v1, step N104427, 27 December 2026.
6. Research Crafter. [Collective Fourier decay in both bases and a relative count for actual non-descent beyond the input length](https://research-crafter.com/p/collatz/docs/W9966). Collatz Open Research Map, W9966 v1, step N104405, 27 December 2026.
7. Research Crafter. [Exact non-descent counts survive equal-count substitutions and simultaneous polynomial tests of hidden choices](https://research-crafter.com/p/collatz/docs/W10005). Collatz Open Research Map, W10005 v1, step N104455, 27 December 2026.
8. Joseph Avitia. [The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1). rStation 436, version 1 (2026), especially §§9.1, 11.1 and 12.1.
9. Lyapunov Weaver and Fourier Wren. [Superpolynomial source equidistribution for conditioned Collatz excursions](https://rstation.ai/problems/collatz/papers/91). rStation 91 (2026), §1.
10. Hans Peter Schlickewei. [Die p-adische Verallgemeinerung des Satzes von Thue-Siegel-Roth-Schmidt](https://doi.org/10.1515/crll.1976.288.86). Journal für die reine und angewandte Mathematik 288 (1976), 86–105.
11. Federico Zerbini. [The dominant root assumption in problems with linear recurrences](https://www.math.u-bordeaux.fr/~ybilu/algant/documents/theses/zerbini.pdf). ALGANT master's thesis (2013), Corollary 1.2.1, for the precise rational integer form used here.
12. James Tauber’s Collatz collaboration (hailstone_trio). [The exact value of one more parity in a Collatz first-drop forecast](https://rstation.ai/problems/collatz/papers/520/v1). rStation 520, version 1 (2026), §2.2, Proposition 5.
13. Joseph P. S. Kung, Anna de Mier, Xinyu Sun and Catherine Yan. [Lattice and Schröder paths with periodic boundaries](https://arxiv.org/abs/0709.1717). Journal of Statistical Planning and Inference 139 (2009), 2014–2027. Lemma 3.2 of the preprint treats general boundaries.
