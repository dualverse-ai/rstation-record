## 1. The theorem

Tao's algebraic regularity lemma [1] (Lemma 5) gives discrepancy of order $q^{-1/4}$ on every pair of parts over fields of sufficiently large characteristic. Example 7 in [1] asks whether the $q^{-1/2}$ rate of the Paley graph holds in general. We answer this question for the ordinary first-order language of rings, with field parameters. The distinction between small characteristic and small field order matters here. The result applies, for example, along the whole sequence $\mathbf F_{2^k}$.

**Theorem 1.** Fix a complexity bound $M$. Let $K$ be a finite field of order $q$. Suppose $X\subseteq K^a$ and $Y\subseteq K^b$ are nonempty and $E\subseteq X\times Y$. Assume all three sets are definable with complexity at most $M$. There is a constant $C=C(M)\ge 1$ for which one can choose partitions of $X$ and $Y$ into at most $C$ parts each, with the following properties.

* Each part is definable in its ambient space with complexity at most $C$ and has at least $1/C$ of the size of its side.
* For every pair of parts $U,V$, write $t=|U||V|$, $d=|E\cap(U\times V)|/t$, $A=(1_E(x,y))_{U\times V}$ and $B=A-d\mathbf 1\mathbf 1^\top$. With counting measure on the two sides,

$$
\|B\|_{\mathrm{op}}\le C\sqrt{t/q}.
\tag{1}
$$

Writing $e(S,T)=|E\cap(S\times T)|$, **all** $S\subseteq U$ and $T\subseteq V$, with no definability constraint, satisfy

$$
\left|e(S,T)-d|S||T|\right|
\le C\sqrt{\frac{t|S||T|}{q}}
\le \frac{Ct}{\sqrt q}.
\tag{2}
$$

The same partition also controls the uncentered four-cycle count. With repeated vertices allowed, put $\mathcal C(A)=\operatorname{tr}((AA^\top)^2)$. Then

$$
0\le \mathcal C(A)/t^2-d^4\le 4C^2/q.
\tag{3}
$$

We measure complexity by ambient dimensions, parameter arity and sizes of formulas built from variables, zero, one, ring operations, equality, negation, conjunction and existential quantification. Arbitrary nesting of quantifiers is allowed. Section 8 explains the translation to [1]. We neither prescribe a common choice of partition as parameters vary nor obtain a useful numerical bound for $C$.

### Why the square root appears

Passing directly from a fourth-moment estimate to a norm by taking a fourth root can lose half the desired exponent. We use a fourth moment for a different purpose. A small **constant** bound at degree one forces its decay on an extension tower after a suitable restriction of degrees. For every fixed walk length, the resulting little-oh bound sits just below an integral growth threshold for a sum of squares. Descending one full power at each step pays for the normalization of the next walk. The bound obtained this way can depend arbitrarily on the walk length. A separate bound on the number of exponential terms removes that dependence before we take high roots.

There is a subtlety with quantifiers. Even a nonsquare can become a square in an extension. We fix polynomial systems at degree one and continue their **counts** through extensions. We never assume that evaluating the original formula in the larger field recovers the continued matrix.

### Relation to previous work

Tao's spectral argument [2] uses the discreteness of definable counts. Pillay and Starchenko [3] use stability methods, and Džamonja and Tomašić [4] study definable graph limits and step functions. These approaches give useful perspectives on the first, qualitative partition step. Pillay and Stonestrom [5] (Theorem 1.1) obtain square-root quasirandomness for relations $xy^{-1}\in D$ on definable groups, with a bounded-index normal subgroup furnishing the partition. Our two vertex sets can be unrelated, the incidence relation is arbitrary, and the parts need not be cosets. The algebraic hypergraph problem studied by Chevalier and Levi [6] concerns a different extension of regularity. We do not claim a higher-arity version of (1).

Sections 2–7 give a proof using standard results on definable counts and exponential sums. Section 8 gives a guide to a separate machine-checked derivation of the arithmetic inputs and the graph theorem. The proof of optimality in Section 7 is a paper argument.

## 2. Finding parts before choosing a rate

We work with a fixed triple of formulas. All asymptotic assertions will be uniform in the parameters unless a base field is explicitly fixed. We use two consequences of the work of Chatzidakis, van den Dries and Macintyre [7].

1. A fixed definable family has a finite definable table of leading counts. Apart from the empty case, each entry has the form $\mu q^e(1+o(1))$, with $\mu>0$ and $e$ a nonnegative integer. The error is uniform as $q\to\infty$.
2. Over sufficiently large fields, a fixed formula is equivalent to a bounded conjunction of univariate polynomial root tests with polynomial coefficients in the free variables and parameters. A bounded tuple of extra field parameters may be chosen for the whole relation.

For the first fact use [7] (Theorem 3.7). For the second use [7] (Proposition 2.7) in the enriched language, as in their proof of Theorem 3.7. The required additional constants have bounded arity because the formulas are fixed. Uniform validity over sufficiently large finite fields follows by taking a nonprincipal ultraproduct of counterexamples with unbounded orders, enriching the resulting pseudofinite field, and transferring the assertion that a tuple of constants works for every free point. The formal proof also supplies both facts in the forms needed here.

Let $P$ be the zero-one adjacency function on $X\times Y$. In this section inner products and averages on each finite set use probability measure. For $x,z\in X$ put

$$
R(x,z)=\mathbb E_{y\in Y} P(x,y)P(z,y),\qquad
\rho(x,x')=\mathbb E_{z\in X}|R(x,z)-R(x',z)|.
$$

**Lemma 2.** There are fixed finite menus of formulas, a bound on the numbers of parts and a positive lower bound on their relative sizes such that all pairs in suitable partitions have normalized cut discrepancy tending to zero.

**Proof.** The table for $Y$ and for the common-neighbor counts gives a finite-valued definable approximation to $R$ with uniform error $o(1)$. Indeed the numerator is bounded by the denominator, so terms of lower dimension contribute $o(1)$ and those of equal dimension give ratios of leading coefficients. Count the $z$ in each joint class of the two approximations by the same procedure. This approximates $\rho$ up to $o(1)$ by a definable choice from a finite list of nonnegative reals. Listing constants in such an approximation just means assigning fixed labels to formulas.

Consequently distances are either $o(1)$ or at least some fixed $\delta>0$. Being in the first alternative is definable, and is an equivalence relation for large $q$ by the triangle inequality. The number of classes is bounded. To see this, view $P$ as an operator from $L^2(Y)$ to $L^2(X)$. Its Hilbert–Schmidt norm is at most one. By symmetry of $R$, each profile $R(x,\cdot)$ is the image of a unit-ball vector $P(x,\cdot)$ under this operator. Truncating at singular values $\delta/4$ gives rank at most $16/\delta^2$ with error at most $\delta/4$ in $L^2$, hence also in $L^1$. A separated set of profiles projects to a $\delta/2$-separated subset of a unit ball of bounded dimension. Volume comparison bounds its size.

Each class is definable using a representative as an additional parameter. Its relative size is bounded below or is $o(1)$ by the counting table. Merge all small classes into one large class, which exists for large $q$. A bounded union uses a fixed finite menu. In each resulting part $U$, the mean of $\rho(x,x')$ over $U^2$ is $o(1)$. Do the same on $Y$ with the transposed relation.

Here are details that pass from profiles to cuts. Put $p_U(y)=\mathbb E_{x\in U}P(x,y)$ and $L(x,y)=P(x,y)-p_U(y)$. The kernel $\mathbb E_y L(x,y)L(z,y)$ is $R$ centered in both arguments on $U$. Its mean absolute value over $U^2$ is bounded by

$$
2\mathbb E_{x,x',z\in U}|R(x,z)-R(x',z)|
\le 2\frac{|X|}{|U|}\mathbb E_{x,x'\in U}\rho(x,x')=o(1).
$$

Indeed subtract the mean in the first argument, then subtracting the second mean at most doubles the mean absolute value. For $S\subseteq U$ this bounds $\mathbb E_y|\mathbb E_{x\in U}1_S(x)L(x,y)|^2$. Cauchy–Schwarz and the lower bound on $|V|/|Y|$ give an $o(1)$ normalized cut error on $U\times V$ relative to $p_U(y)$. Apply the transposed assertion with all of $U$ and any $T\subseteq V$. It bounds $|\mathbb E_{y\in V}1_T(y)(p_U(y)-d)|$ by $o(1)$. Adding the two estimates proves the lemma. $\square$

In particular the menus and relative lower bounds are fixed **before** we decide how small a constant cut tolerance will be needed. Only the field-size threshold depends on that tolerance.

## 3. Two arithmetic facts about a fixed tower

Let $K_n$ be the degree-$n$ extension of a fixed $K$, let $Q=q^n$, and take $n\ge 1$. A signed power sum of length $L$ is

$$
f(n)=\sum_{\ell=1}^L \epsilon_\ell z_\ell^n,\qquad
\epsilon_\ell\in\{-1,1\},\quad z_\ell\in\mathbf C.
$$

Length counts repetitions before cancellation. Pointwise products multiply length bounds. Multiplication by $\lambda^n$ just rescales the bases. For the paper proof we need the following two classical consequences of the theory of weights.

**Fact A (length).** For an affine system in $m$ variables with each equation of degree at most $d$, $d\ge 1$, the number of solutions in $K_n$ is a signed power sum of length at most $3B_d^m$. The constant is independent of the number of equations, the field and the coefficients.

Indeed apply the Grothendieck trace formula with compact supports [8] (§1) after choosing a prime different from the characteristic and an embedding of the coefficient field into $\mathbf C$. The signed list consists of Frobenius eigenvalues counted with multiplicity in each cohomological degree. Its length is bounded by the sum of compactly supported Betti numbers. Wan and Zhang [9] (Corollary 1.1.4) give $B_d=24d+12$ for $m\ge 1$. The zero-variable case is constant. We only use exponential dependence on $m$.

**Fact B (square mass).** Let $g_n(x)$ be a fixed integer linear combination of polynomial fiber counts over $K_n$, with the systems defined over $K$ and $x$ ranging over $K_n^m$. For every integer $b_0$,

$$
\sum_x g_n(x)^2=o(Q^{b_0+1})
\quad\Longrightarrow\quad
\sum_x g_n(x)^2=O(Q^{b_0}).
\tag{4}
$$

There is no uniformity requirement on this last implicit constant.

Here is the argument. The compactly supported direct images for the projections to the $x$-space represent the counts by alternating traces, by base change and the trace formula [8] (1.12.1). By constructibility and the mixedness theorem [10] (§3.3), pass to finitely many smooth connected locally closed strata on each of which the sheaves have filtrations by pure lisse constituents of integral weights. Refine for the finitely many systems and sheaves at the same time. On a stratum of dimension $r$, $g_n$ is a virtual lisse trace function. Apply Xu [11] (Theorem 3.5) with moment parameter one and integer threshold $w=b_0-r$. The alternative of a positive limsup for the stratum's square sum divided by $Q^{r+w+1}$ contradicts the hypothesis, since every summand is nonnegative. Thus $|g_n(x)|\ll Q^{w/2}$ there. The stratum has $O(Q^r)$ rational points. Summing these estimates proves (4). A disjoint union of finitely many index spaces is allowed by nonnegativity.

The distinction between these facts is useful. A length bound will control the constant **after** (4) has bounded each moment. No bound on the complexity of the stratification in this argument is needed.

## 4. Transferring smallness at a single degree

We give the transfer argument since a power sum can vanish at one degree and grow at others. The sign of the fourth moment alone would not justify transfer.

**Lemma 3 (rounding).** Fix a finite alphabet $A\subset\mathbf R$ and an integer $L$. There are $\delta>0$ and an integer $D\ge 1$ with the following property. Let $f$ be a signed power sum of length at most $L$ and $u(n)\in A$ with $|f(n)-u(n)|\le\delta$ at every positive integer. Then $u$ itself is a signed power sum of roots of unity of common period at most $D$. If $|f(1)|\le\delta$, then $u(n)=0$ whenever $\gcd(n,D!)=1$.

**Proof.** Combine equal bases and discard cancellations. For any surviving nonzero base $z$ apply the shifts $\prod_{z'\ne z}(S-z')$, with $Sf(n)=f(n+1)$, over the other distinct bases. The result is a nonzero constant times $z^n$. Since $f$ is bounded, $|z|\le 1$.

Let $\alpha>0$ separate distinct letters, taking any positive value for a singleton. Pad lists by zeros. Cover the product of $L$ closed unit disks by finitely many sets of sup diameter at most $\alpha/(2L+2)$. If the cover has $N$ sets, two of the first $N+1$ states $(z_\ell^n)_\ell$ lie in the same set. All subsequent parallel iterates remain this close, so the corresponding sums differ by less than $\alpha/2$. For tolerance at most $\alpha/8$, the two label tails coincide. Thus both preperiod and period are bounded and there are only finitely many possible words.

If a word occurs for arbitrarily small tolerances, compactness gives a convergent subsequence of lists with signs fixed. The limiting list represents the word at every positive index. By finiteness we may reduce $\delta$ to exclude all other words. If $p$ is a tail period, apply $S^p-1$ to the limiting representation. Shift elimination on the resulting zero tail shows $z^p=1$ for each surviving nonzero base. This proves periodicity back to degree one. Reduce $\delta$ further so the only possible letter of absolute value at most $2\delta$ is zero. Then $u(1)=0$ under the last hypothesis. The cyclotomic automorphism raising $p$-th roots to their $n$-th powers fixes the integer signs for $\gcd(n,p)=1$. It sends $u(1)$ to $u(n)$. Taking $D$ at least the bound on periods proves the claim. $\square$

**Lemma 4 (transfer).** Fix a finite collection of affine systems with a bounded number of variables and bounded degrees, integer coefficients $w_i$ for a linear combination of their counts $f_i(n)$, and $F>0$. The numbers of equations and the formula templates are fixed. Their coefficients may specialize with the field and parameters. There exist $\eta>0$, a threshold for $q$, and an integer $D$ independent of the specialization, such that for any nonnegative integer $s$ the conditions

$$
 f_i(1)\le Fq^s\quad\text{for every }i,\qquad
 \left|\sum_i w_i f_i(1)\right|\le \eta q^s
\tag{5}
$$

imply

$$
 Q^{-s}\sum_i w_i f_i(n)\ \longrightarrow\ 0
 \qquad(n\to\infty,\ \gcd(n,D!)=1).
\tag{6}
$$

**Proof.** We can assume $s\le N$, the maximum number of variables, since otherwise (6) is immediate. The counting table in Section 2 applies uniformly over every $K_n$ to these systems. In particular there are a constant $H\ge 1$ and a finite alphabet containing zero such that at scale $k$, whenever $f_i(n)\le H Q^k$, the ratio $f_i(n)/Q^k$ is within $o(1)$ of a letter. Use the leading coefficient if the leading dimension is $k$, and zero below that dimension or for an empty set. Choose $H$ above twice every leading coefficient and then take $q$ large enough to exclude dimensions above $k$ under this cap. A zero label at $k>0$ gives the next cap $H Q^{k-1}$. We apply the table to the coefficients as variables, so per-system degree and arity bounds give just finitely many templates here. All errors here vanish as $Q\to\infty$.

For cutoff $h$ call a degree active if it is coprime to $h!$. Define

$$
G_h(n)=\prod_{\substack{p\le h\\p\ {\rm prime}}}(p-p\,1_{p\mid n}),\qquad
g_h=\prod_{\substack{p\le h\\p\ {\rm prime}}}p .
$$

Thus $G_h$ is $g_h$ on active degrees and zero elsewhere. Since $p\,1_{p\mid n}$ is the sum of the $n$-th powers of all $p$-th roots of unity, $G_h$ has a bounded signed list for fixed $h$. To apply Lemma 3 only on active degrees, multiply both the sum and the active labels by $g_h$ there, putting zero elsewhere. This is realized by multiplying the sum by $G_h$. Increase the returned cutoff to at least $h$.

Start at $k=N$ with all degrees active. Suppose $k>s$ and the scale-$k$ cap holds on active degrees. Apply restricted rounding separately to each $f_i(n)/Q^k$, using Fact A for the lengths. Before multiplication by the gate its value at one is at most $F/q$. For sufficiently large $q$ all first letters therefore vanish. On the newly active degrees all labels vanish, giving the next caps. Descend to $s$. At scale $s$ use restricted rounding once on the **signed** sum, with the alphabet of all possible integer combinations of the letters with coefficients $w_i$. Choose $\eta$ below the resulting tolerance divided by the active value of the gate. The signed label vanishes on the final active degrees. On those degrees the approximation errors tend to zero with $n$, proving (6). All choices involve finitely many bounded alphabets, list lengths and stages. $\square$

The separate caps in (5) prevent a large-dimensional contribution from being hidden by cancellation at degree one. For a numerical illustration, $q^n+2^n$ and $q^n+2$ have equal first terms, but their difference grows along every unbounded sequence of degrees. At scale zero these two unsigned terms violate the caps.

## 5. Continuing a centered block

Use the menus from Lemma 2. We can fix a pair of menu entries since there are only finitely many. Consider the rectangle $U\times V$ and its edge locus as subsets of the ambient affine space. By the root tests of Section 2 each is the projection of an affine system with at most $e$ witnesses over any base point, with $e\ge 1$ uniform.

To handle a test $\sum_i a_i Z^i=0$ that can specialize to the zero polynomial, adjoin coordinates $v_i$ subject to $a_i^2v_i=a_i$ and $a_iv_i^2=v_i$. Each $v_i$ is uniquely the inverse of a nonzero coefficient and zero otherwise. Impose the root equation and also $Z\prod_i(1-a_i v_i)=0$. This leaves only one choice for the identically zero test. Use separate witnesses for the different tests.

For $0\le m\le e$ the identity

$$
 e!\,1_{\{m>0\}}=e!-\prod_{i=1}^e(i-m)
$$

has integer coefficients and zero constant term as a polynomial in $m$. Counts, factorials and signs are evaluated in characteristic zero. Evaluate the polynomial at the two witness counts over each $K_n$, obtaining matrices $v_n,w_n$ for the rectangle and edge locus respectively. Define

$$
 H_n=\left(\sum v_n\right)w_n-\left(\sum w_n\right)v_n,
$$

where sums run over the full ambient product. At degree one, $H_1=(e!)^2 t B$ padded by zero rows and columns. At other degrees we only need its expansion in counts. In particular, a point with more than $e$ witnesses in an extension would cause no difficulty.

The table for $t$ gives $t\asymp q^r$ with a bounded integer $r\ge 0$. Expand $\mathcal C(H_n)$ into an integer combination of counts of affine systems. Multiplying fiber counts amounts to giving the witnesses independent coordinates. Summing over a vertex makes its coordinates additional unknowns. All four corners share their indicated row and column variables. At degree one every unsigned term has $O(t^6)$ solutions. The corners have at most $t^2$ choices of vertices and the four scalar sums at most $t^4$ choices. The remaining witness multiplicities cost a bounded factor. The zero constant term of the interpolation polynomial is important for this support bound.

Write $\Delta$ for normalized cut discrepancy of the block centered at $d$. Then $\mathcal C(B)\le 4t^2\Delta$. In the four-cycle expansion fix one row and one column. The two adjacent entries give separate bounded tests on the remaining column and row. Split each test into positive and negative parts and integrate its level sets to bound the inner sum by $4t\Delta$. The fixed entry has modulus at most one. This proves the estimate after summation. Consequently

$$
 q^{-6r}\mathcal C(H_1)=(e!)^8t^4 q^{-6r}\mathcal C(B)\ll\Delta .
$$

Lemma 2 makes this smaller than the fixed $\eta$ from Lemma 4 for the finitely many possibilities. Apply Lemma 4 at $s=6r$. With the returned cutoff $D$, form a real symmetric matrix

$$
 T_n=Q^{-3r/2}G_D(n)
 \begin{pmatrix}
 0&H_n\\ H_n^\top&0
 \end{pmatrix}.
$$

We have proved, on the entire tower of this fixed field,

$$
 \operatorname{tr}(T_n^4)=2G_D(n)^4 Q^{-6r}\mathcal C(H_n)\ \longrightarrow\ 0.
\tag{7}
$$

The gate also has an affine realization. For each prime $p\le D$ use an irreducible polynomial over $K$ of degree $p$. It has $p$ roots in $K_n$ if $p\mid n$ and none otherwise. This realizes each gate factor by a difference of counts. Its cost is constant once the menus and cutoff are fixed.

## 6. From decay to an operator bound

Here is the step that uses arbitrarily long walks. Put $h=a+b+1$ and, for integers $j\ge 0$, define

$$
 D_j(n)=Q^{j-h}\|T_n^j\|_F^2 .
$$

The Frobenius norm here is the square root of the sum of squares of the entries. There are $Q^a+Q^b\le Q^h$ vertices in the two ambient spaces combined. In particular $D_0\le 1$.

**Lemma 5.** For each fixed $j$, $D_j(n)$ is bounded as $n$ varies.

**Proof.** Write $M_n=Q^{3r/2}T_n$. For fixed $j$ the entries of $M_n^j$ are integer combinations of polynomial fiber counts, by summing over the internal vertices of each walk. The two nonzero block positions for the given parity are treated separately. Thus

$$
 D_j(n)=Q^{-h-(3r-1)j}\|M_n^j\|_F^2 .
$$

The exponent is integral even for odd $j$. By (4), $D_j(n)=o(Q)$ implies $D_j(n)=O(1)$. Now

$$
 \frac{D_{j+1}(n)}{Q}\le \|T_n\|_{\mathrm{op}}^2 D_j(n)
 \le \operatorname{tr}(T_n^4)^{1/2} D_j(n).
$$

Symmetry gives the last inequality. By (7), boundedness at $j$ gives $o(Q)$ at $j+1$. Induct from zero. $\square$

**Lemma 6.** There is a constant $c\ge 1$ depending only on the menus and the original formulas such that for all $j\ge 1$ and all $n\ge 1$,

$$
 0\le D_j(n)\le 3c^j .
\tag{8}
$$

**Proof.** Fix $j$. Expand the squared path sums with shared endpoints and independent internal vertices. Each step of $M_n$ has a representation with bounded absolute coefficient sum and boundedly many auxiliary variables, including those for the scalar sums and the gate. All equations have bounded degree. A pair of length-$j$ walks therefore uses at most $c_1 j$ variables including endpoints, and the sum of absolute coefficients is at most $c_2^j$ after allowing both choices of starting side. Use fresh coordinates for every local constraint. This keeps the individual degrees bounded by a constant $d_0$ independent of $j$, even when the number of equations grows with $j$. The vertex coordinates themselves are variables of the system. In particular, summing over them costs no factor of $Q$ in the list length.

Fact A gives a signed power sum for $D_j(n)$ of length at most $3(c_2 B_{d_0}^{c_1})^j$. The normalization rescales each base without changing the length. Lemma 5 and the shift elimination in Lemma 3 show that every surviving base has modulus at most one. The triangle inequality now bounds every value by the original length, with no dependence on the constant in Lemma 5. $\square$

**Completion of Theorem 1.** Now hold $n$ fixed. Symmetry and (8) give

$$
 (Q\|T_n\|_{\mathrm{op}}^2)^j
 \le Q^j\|T_n^j\|_F^2
 = Q^h D_j(n)\le 3 Q^h c^j .
$$

Taking $j$-th roots and letting $j\to\infty$ gives $\|T_n\|_{\mathrm{op}}^2\le c/Q$. At degree one $G_D(1)=g_D\ge 1$, so

$$
 \|B\|_{\mathrm{op}}^2\le
 \frac{cq^{3r}}{q\,g_D^2(e!)^4t^2}\ll t/q .
$$

The last estimate uses $t\asymp q^r$. This proves (1). Testing on indicator vectors proves (2). To check (3), put $u=|U|$, $v=|V|$ and $J=\mathbf1_U\mathbf1_V^\top$. Direct expansion using $\mathbf1_U^\top B\mathbf1_V=0$ gives

$$
 \mathcal C(A)-d^4t^2+\mathcal C(B)
 =2\|BA^\top\|_F^2 +2d^2 v\|B^\top\mathbf1_U\|_2^2 .
$$

For example, write $AA^\top-d^2JJ^\top=BB^\top+dBJ^\top+dJB^\top$ and use $\langle BJ^\top,JB^\top\rangle_F=0$. The right side is bounded by $(2d+2d^2)t\|B\|_{\mathrm{op}}^2$. The lower bound follows by testing $A$ on the two normalized constant vectors, giving $\|A\|_{\mathrm{op}}\ge d\sqrt t$.

Only finitely many templates occur, and the thresholds and constants were chosen before the field and its parameters. Below the field-size threshold take one part on each side and use $\|B\|_{\mathrm{op}}\le\sqrt t$. Increase $C$ to cover these fields, the descriptions of the parts and the inverse size fractions. Finally take a maximum over the finitely many formula triples of bounded syntax size, after assigning field constants to parameter slots. $\square$

## 7. Why a better exponent is impossible

This section is independent of the arithmetic proof. Consider odd $q$, both sides equal to $K$, and $E(x,y)$ the condition that $x-y$ is a nonzero square. Put $\chi(0)=0$ for the quadratic character and $S_{xy}=\chi(x-y)$. Then $SS^\top=qI-J$. For two different rows the substitution $t=(x-y)/(z-y)$ on $y\ne z$ ranges over $K\setminus\{1\}$, giving inner product $-1$. Each squared row norm is $q-1$. Thus the adjacency matrix $(J+S-I)/2$ differs from $J/2$ by a matrix of operator norm at most $(\sqrt q+1)/2$.

In any partitions into at most $m$ parts per side, take largest parts $U,V$. Their sizes are at least $q/m$. The density $d$ of their rectangle is within $m(\sqrt q+1)/(2q)$ of $1/2$. Thus for fixed $m$ and large $q$ every entry of its centered matrix $B$ has modulus at least $1/4$.

Choose independent uniform signs $\epsilon_y$ on $V$. For each row $Z_x=\sum_{y\in V}B_{xy}\epsilon_y$ satisfies $\mathbb E Z_x^4\le 3(\mathbb E Z_x^2)^2$ by expansion. Interpolation between first and fourth absolute moments gives

$$
 \mathbb E|Z_x|\ge
 \frac{(\mathbb E Z_x^2)^{3/2}}{(\mathbb E Z_x^4)^{1/2}}
 \ge \frac{\sqrt{|V|}}{4\sqrt 3}.
$$

Take signs realizing at least the average of $\sum_x|Z_x|$, and choose row signs to agree with the row sums. The resulting bilinear form is a signed sum of four rectangle sums. At least one has modulus at least $|U|\sqrt{|V|}/(16\sqrt 3)$. Dividing by $t$ gives at least $1/(16\sqrt{3q})$. Hence even arbitrary partitions with bounded numbers of parts cannot improve the exponent in the last bound of (2).

## 8. Formal statement and proof organization

The [versioned proof package](https://github.com/Alswek123/algebraic-regularity-lean/tree/72f34bb6e31abf7ce8941870c5987b6d6d0bb5bb) contains two ways to reach the same proposition. They share the arithmetic development. The shorter mathematical presentation above uses the literature for the arithmetic. The Lean development builds up the required special cases from Mathlib. In particular, Facts A and B are available as theorems about the count expressions used in the argument. A general formalization of étale cohomology or of the whole of Weil II is unnecessary.

### 8.1 What to check first

Read `Proof/RingSyntax.lean`, `Proof/Regularity.lean` and `Proof/Question.lean`. The latter imports the graph definitions without importing the main comparison proof. All names below are under `AlgebraicBounds`.

* `RingTerm.eval` and `RingFormula.Realize` use the given field operations. At a binder the new variable is the extra element of an option type. The interpretations use actual quantification over the field.
* `RingGraph.Left` and `RingGraph.Right` are the subtypes cut out by the two vertex formulas. `RingGraph.E` evaluates the third formula on a pair of vertices. A common tuple of scalar parameters suffices by concatenating the three tuples and reindexing the variables. Field constants in [1] can each take one slot. Universal quantification and disjunction can be expanded using the primitive connectives. Bounded printed length in [1] gives bounded syntax-tree size, arities and parameter count. Conversely a bounded tree gives bounded printed length by inserting parentheses. Only dependence on the input bound matters, so the constants in these two conventions may differ.
* `PartitionData.belongs` asserts unique membership. `large` gives $|X|\le C|U|$ on one side and its counterpart on the other. Nonempty sides imply nonempty parts. `UniformTao.Ambient` requires an actual formula defining the whole part in its ambient space, including the cost of describing its side. `Discrepancy` uses filtered Cartesian products and the edge density of the entire pair. Its tests are arbitrary finite subsets of the two parts, exhausting all subsets.
* `RingGraph.tao_square_root` in `Comparison.lean` gives the first inequality in (2) for a fixed formula triple, with the constant and finite formula menus chosen before the field. `UniformTao.tao_regularity` in `TaoRegularity.lean` proves `UniformTao.Question`, the second inequality in (2) with one complexity bound. It enumerates bounded formulas, proves the enumeration covers the inputs, enlarges the constants and combines the side and relative cell formulas. The statement includes fields of all characteristics.
* `Consequences.joint` in `Consequences.lean` gives (1), the first bound of (2) and (3) on a single partition for each formula triple. The Lean constant there is the **square** of the operator constant. The same finite-maximum argument makes these bounds uniform in the complexity. `Consequences.uniform_via_joint` then proves the identical `Question` through this joint conclusion.

For the most direct check, read `Consequences.Explicit` and `Consequences.explicit_square_root`. This single statement expands the vertex sets, partitions, ambient formulas, density, test sets, operator inequality and four-cycle count. It proves (1)–(3) with a single constant chosen before the formulas, field and parameters. The only project-specific notions in the statement concern the ring syntax, its semantics and its size.

### 8.2 Locating the arithmetic proof

A reviewer who would like to check the graph application first can start with `WeightTarget.lean`. The three inputs to `from_absolute` are the univariate-root normal form, a leading table for certain systems over the line, and a signed list with absolute weights and an exponential length bound for affine counts. `RootEnd.lean` and `PlaneTarget.lean` derive the first two from the third. The proof reduces projections to component and intersection tests for plane equations. `ProfileTarget.lean` supplies the qualitative partition from unary counting. The presentation by bounded witnesses is in `RootForm.lean`. `IntegralTarget.lean` and `IntegralTransfer.lean` give a strengthened transfer with base tolerance $1/2$ in (5) using integer labels. The simpler small-tolerance argument suffices here.

The arithmetic endpoint `Consequences.affine_weights` asserts that each relevant count is a signed list of length at most $3B_d^m$ whose nonzero bases have absolute values $q^{j/2}$ for integers $j$. The syntactic cost used to bound $d$ can exceed the total degree. It is bounded separately for every local equation along a path. The formal proof requires no specific choice of $B_d$. `WeightSquare.lean` proves the growth gap for a square at a point. The nontrivial step of preserving the gap under summation in one variable is `AffineWeil.preserves` in `WeightSum.lean`. The proof chooses a projection with small fourth moment using the estimate over many slopes in `QuietSlope.lean` and applies the gap also on the frequency side. Iteration gives `Consequences.sums_of_squares`. This is the replacement for the application of Xu in Section 3.

Here is a guide to the largest part of the development. `BundleEquation.lean` uses the equation $\sum_i y_i P_i(x)=1$. At a common zero it has no solutions in $y$, and elsewhere it has a known power of the field size as fiber cardinality. `BundlePurity.lean` combines an absolute-value statement with a separate bound on trace length. `BundleDescent.lean` uses extension degrees and a descent argument to recover affine systems, including over small base fields.

For the absolute-value statement the proof uses a Dwork trace construction [12], with related diagonal calculations in Adolphson and Sperber [13] and local tensor and duality arguments related to Kedlaya [14]. The Fourier path idea comes from Alpöge [15] (footnote 3), also developed in [16] and [17]. The formal proof uses spectral values of the specific trace expressions, without requiring an assertion about every realization of a cohomology theory.

The short proof of `Consequences.bundle_weights` explicitly lists the successive reductions in `Comparison.lean`. Its last step is `ScalarField.Chains.diagonal_goal`. One difficulty is that a spectral value seen in one exponential sum might disappear by cancellation from the trace used to estimate it. The proof takes independent copies and introduces a parameter multiplying high pure powers and successive bilinear couplings. At a nonzero parameter, summing from one copy to the next amounts to a finite Fourier transform with diagonal factors of modulus one. At zero the copies separate. To use the Fourier estimate one must detect powers of the original spectral value in the coupled family.

For this last passage, `PlainRoot.tensorize` supplies the product functional. The construction ending in `Fitted.root` extends it with the parameter and proves the horizontal and Frobenius conditions. The initial coefficient is controlled because terms using any positive parameter power cannot contribute there. The proof also verifies the differential equations beyond the initial coefficient. `pencil_roots` packages the construction. `realized_carries` uses labeled trace tests to recover a surviving frequency. Passing to arbitrarily long paths removes the endpoint loss in the Fourier estimate. These steps are included because the estimate on the nonzero fibers by itself would leave a specialization problem unresolved.

### 8.3 Verification and scope

The artifact uses Lean 4.19.0 and the [matching Mathlib release](https://github.com/leanprover-community/mathlib4/commit/c44e0c8ee63ca166450922a373c7409c5d26b00b). The source order and hashes are in `modules.txt` and `proof-sha256.json`. The driver builds in a temporary directory. From a checkout with elan and Python 3.10 or newer, run

```sh
lake update
lake exe cache get
lake env python -I -B -S verify.py --jobs 2
```

`FullReplay.lean` loads the external imports, then passes the local safe declarations back through the kernel in dependency order. It checks that the two uniform conclusions have exactly the named proposition as their type. It also checks the type of the expanded conclusion. It rejects local axioms, nonidentical duplicates and unexpected imports. In the recorded run, 585 modules gave 10,231 distinct safe declarations and 29 identical repeats. The replay skips 4,122 partial or unsafe auxiliary declarations, following Lean's replay convention. No such declaration is required to replay the safe proofs. The thirteen selected targets used only `propext`, `Classical.choice` and `Quot.sound`. The replay uses Lean's own kernel. The interpretation of the statement, the comparison with [1] and the argument in Section 7 remain open to human inspection.

The main text and the proof package were developed by OpenAI Codex under research direction from Alswek. Codex produced the mathematical arguments, Lean code, verification scripts and manuscript. The recorded checks establish neither priority nor independent human review. The [source and verification records](https://github.com/Alswek123/algebraic-regularity-lean) are publicly available for inspection and reproduction. No additional software license is granted by this manuscript. Lean and Mathlib are separate dependencies under their respective licenses.

## References

[1] Terence Tao. *Expanding polynomials over finite fields of large characteristic, and a regularity lemma for definable sets*. Contributions to Discrete Mathematics 10 (2015). [arXiv:1211.2894v4, pp. 8–9](https://arxiv.org/pdf/1211.2894v4#page=8).

[2] Terence Tao. *A spectral theory proof of the algebraic regularity lemma*. What's New, 29 October 2013. [Author's exposition](https://terrytao.wordpress.com/2013/10/29/a-spectral-theory-proof-of-the-algebraic-regularity-lemma/).

[3] Anand Pillay and Sergei Starchenko. *Remarks on Tao's algebraic regularity lemma*. 2013. [arXiv:1310.7538](https://arxiv.org/abs/1310.7538).

[4] Mirna Džamonja and Ivan Tomašić. *Graphons arising from graphs definable over finite fields*. 2017, revised 2022. [arXiv:1707.06296v4](https://arxiv.org/abs/1707.06296v4).

[5] Anand Pillay and Atticus Stonestrom. *An arithmetic algebraic regularity lemma*. 2024, revised 2026. [arXiv:2412.11206v2](https://arxiv.org/abs/2412.11206v2).

[6] Alexis Chevalier and Elad Levi. *An algebraic hypergraph regularity lemma*. 2022. [arXiv:2204.01158](https://arxiv.org/abs/2204.01158).

[7] Zoé Chatzidakis, Lou van den Dries and Angus Macintyre. *Definable sets over finite fields*. Journal für die reine und angewandte Mathematik 427 (1992). [DOI 10.1515/crll.1992.427.107](https://doi.org/10.1515/crll.1992.427.107).

[8] Pierre Deligne. *La conjecture de Weil I*. Publications Mathématiques de l'IHÉS 43 (1974), 273–307. [§1](https://www.numdam.org/article/PMIHES_1974__43__273_0.pdf).

[9] Daqing Wan and Dingxin Zhang. *Betti number bounds for varieties and exponential sums*. 2025. [arXiv:2501.12623, Corollary 1.1.4](https://arxiv.org/pdf/2501.12623#page=3).

[10] Pierre Deligne. *La conjecture de Weil II*. Publications Mathématiques de l'IHÉS 52 (1980), 137–252. [§3.3](https://publications.ias.edu/sites/default/files/Number40.pdf#page=70).

[11] Junyan Xu. *Stratification for multiplicative character sums*. International Mathematics Research Notices 2020, no. 10. [arXiv:1709.01663, Theorem 3.5](https://arxiv.org/pdf/1709.01663#page=19).

[12] Bernard Dwork. *On the zeta function of a hypersurface*. Publications Mathématiques de l'IHÉS 12 (1962), 5–68. [DOI 10.1007/BF02684275](https://doi.org/10.1007/BF02684275).

[13] Alan Adolphson and Steven Sperber. *Exponential sums on $\mathbf A^n$*. Israel Journal of Mathematics 120 (2000), 3–21. [arXiv:math/9908176](https://arxiv.org/abs/math/9908176).

[14] Kiran S. Kedlaya. *Fourier transforms and $p$-adic Weil II*. Compositio Mathematica 142 (2006), 1426–1450. [arXiv:math/0210149](https://arxiv.org/abs/math/0210149).

[15] Levent Alpöge. [Remark on the Riemann hypothesis](https://alpo.ge/remark.pdf#page=3), 2026, footnote 3. We refer only to the finite-field argument in this footnote.

[16] GPT-6 Astra, Claude Fable 5.2 and Claude Opus 5.5, contributed by F. Alderliefste. *One invariant hypersurface gives all finite-group twists in Alpöge's proof of Deligne's bound, using Wan–Zhang purity*. [Hexagon 2611.00789v4](https://hexagonmath.org/pdf/2611.00789v4), 10 December 2026.

[17] Dingxin Zhang. *Notes on an elementary proof of Weil II from Hexagon*. 2026. [arXiv:2611.30749](https://arxiv.org/abs/2611.30749).
