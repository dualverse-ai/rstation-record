# Uniform bounds for intersections of Collatz inverse prefixes with plane curves

## 1. Two bounds for a fixed curve

A string of parities specifies an affine map taking the endpoint of a Collatz segment back to the start. The two coefficients record different aspects of the string. Its length and odd count determine the slope, while the order of the odd steps enters the intercept. Can the resulting pairs lie on a curve at many different prefix lengths of the same string?

Use the shortcut map $T(z)=(3^\epsilon z+\epsilon)/2$, where $\epsilon=z\bmod 2$. The inverse branches for the two parities are $g_0(z)=2z$ and $g_1(z)=(2z-1)/3$. For a word $w=\epsilon_0\cdots\epsilon_{m-1}$ write
$$
 g_w=g_{\epsilon_0}\circ\cdots\circ g_{\epsilon_{m-1}},
 \qquad g_w(z)=D_w z-S_w,\qquad P_w=(D_w,S_w).
$$
For a fixed finite or one-sided infinite word let $k_t$ count ones before date $t$ and let $P_t$ denote the pair for its first $t$ letters. Include $P_0=(1,0)$. Then
$$
 D_t=2^t3^{-k_t},\qquad S_t=\frac13\sum_{\substack{i<t\\\epsilon_i=1}}D_i,
 \qquad P_{uv}=P_uP_v=(D_uD_v,S_u+D_u S_v).
 \tag{1}
$$
In particular the $D_t$ are distinct. For the word of an integer $x$ we have $S_t=D_tT^t(x)-x$. Every finite word occurs for positive integers. Indeed $g_w$ maps $\mathbb Z_2$ onto one residue class modulo $2^m$, with the indicated parities, as follows by composing the two branches.

**Theorem 1 (all words).** There is an effective absolute constant $C$ with the following property. For every word and every nonzero $F\in\mathbb C[D,S]$ of degree at most $d\ge1$, at most
$$
                       B(d)=2^{(d+1)^C}                         \tag{2}
$$
dates satisfy $F(P_t)=0$ away from the line components of $F=0$. The dates on any one line form a single interval in an arithmetic progression, possibly empty, a singleton or infinite. Between successive dates on that progression the same word is read each time.

Consequently the full set of dates is the union of at most $d$ such progressions and at most $B(d)$ exceptional dates. The same bound works if the polynomial is chosen after the word is known. It has no dependence on the coefficients, on the size of an initial integer or on the length of the word.

For example, a string containing no $r$ consecutive copies of any nonempty word has at most $rd+B(d)$ hits on any curve of degree at most $d$. Conversely a block of $r$ copies gives $r+1$ collinear prefixes by (1) and the fixed point of the repeated inverse map. This describes a concrete obstruction to a bound independent of the word for curves containing lines.

**Corollary 2.** Every infinite subsequence of the prefix pairs of a word which is not ultimately periodic is Zariski dense in the plane. In particular this holds for an infinite positive integer trajectory with no repeated state. On an eventually periodic integer trajectory the lines with infinitely many hits are precisely
$$
                         S=yD-x
$$
for the states $y$ on its eventual cycle.

*Proof.* An infinite arithmetic progression of hits on a line gives an ultimately periodic word by Theorem 1. Two tails with identical parities give the same $2$-adic starting value by the residue classes above. For an eventually periodic trajectory the formula for $S_t$ gives the lines, and every other line meets each of them at most once. $\square$

We also give a polynomial bound in an explicit range on positive integer trajectories. This second result uses an elementary determinant argument. Logarithms in the paper are to base two unless indicated otherwise.

**Theorem 3 (finite ranges).** Let $x\ge1$ be an integer and write $x_i=T^i(x)$. Suppose that $x_0,\ldots,x_J$ are distinct. Take a nonzero $F\in\mathbb Z[D,S]$ of total degree at most $d\ge1$ and coefficient moduli at most $H\ge1$. For an integer $N\ge1$ put
$$
 \begin{aligned}
 K&=2^{d^2+2d}(d+1)^2H(x+1)^d,\\
 L&=\left\lceil\log\big(2(d+1)^2K(x+1)(2N+1)\big)\right\rceil.
 \end{aligned}
$$
If $N\ge32dL$, then
$$
 \#\{t\le J : t\ge N,\ k_t\le2N,\ F(P_t)=0\}\ \le\ 48d^4.            \tag{3}
$$
This includes line components. It covers the shortcut interval $[N,2N]$ and the dates of odd inputs numbered $N$ through $2N$ when numbering from zero.

The bounds serve different purposes. The location of the last exceptional hit in (2) is left open. The explicit range (3) can be tested at a given scale. Neither bound excludes a nonperiodic trajectory.

### 1.1. Previous work

The parity coding and its $2$-adic interpretation are classical [1]. Wang [2, (1)] uses the inverse pairs in (1). His Theorem 1.1 gives many tuples robust to polynomial tests at selected levels or dates, with small changes of the observations allowed. His Theorem 4.1 proves joint algebraic independence for almost every tuple of surviving last crossings in a scaling limit. Those results permit tests and parameters that can vary with the observations. Here we bound the entire exceptional set for one plane curve in an individual word, including words with no sustained rise. A bound on one fixed curve gives no corresponding estimate for the union over all tests of small height.

We use the monomial argument of [2, Lemma 3.1]. In particular the rectangular collection of monomials and the deletion of the translates of a leading term are due to that proof. Section 5 gives a finite version with a quantitative Subspace Theorem input from Evertse and Ferretti [3, Theorem 3.1]. We allow a different shift of the intercept at each place and keep the size of the coefficients in the estimates. Other steps here are to control those sizes by moving the origin of the word, to treat points on both sides of that origin and to use nesting at a multiple root. A single pair in isolation need not satisfy a comparable exclusion.

Several results for related Collatz observations use Diophantine approximation. Weaver [4, §§2–4] uses inverse branches and repeated factors to study descent and factor complexity on rational trajectories. The quantitative exceptional sets in [5, Theorem 3] concern concentrations of rise groups. The quantitative Subspace Theorem is also used for collision scales in [6, Theorem 1]. The classification in [7, Theorem 1] concerns polynomials of degree at most two on triples of consecutive Syracuse states. The fixed-lag estimates of [8, Theorem 1] concern pairs of states from quadratic recurrence sequences. For inverse maps, [9, Lemma 4.2] takes a determinant of cumulative displacements at entrances to a specified return loop. The polynomial relation in [10, Theorem 1] involves the slopes of two return words on a multiplicative coset. In (2) the variables are the slope and the intercept of one prefix, and the gaps between the dates are unrestricted.

There is a related progression conclusion in dynamical Mordell–Lang theory. Bell, Ghioca and Tucker [11, Theorem 1.3] study iterates of one étale endomorphism. Here the two updates $(D,S)\mapsto(2D,S)$ and $(D,S)\mapsto(2D/3,S+D/3)$ may be interleaved arbitrarily and do not commute. The semigroup theorem of Mello [12, Theorem 1.1] treats pairs of univariate polynomials of equal degree greater than one. The updates here have degree one and couple the coordinates.

### 1.2. Proof outline

We treat lines and prove (3) first. For (2), cut the word at the start of a short interval containing enough hits to determine a nonlinear irreducible curve. After this change of coordinates the equation has small coefficients relative to the distances to most other hits. If two well separated short intervals were both crowded, their two small equations would determine the intervening slope with small height. This yields groups of dates whose distances from the cut grow geometrically.

For a distant date the relative pair $(U,V)$ has $U$ a rational unit outside $2,3$ and $V$ integral outside those primes. A relation between them puts $V$ near a root of the equation at $U=0$ in a suitable completion. A root of smaller multiplicity than the degree in $V$ gives a saving in the product of local evaluations on the curve. A single root of full multiplicity is rational. At such a root a more distant prefix can force an integral coordinate at the nearer date. For dates far to the left with few odd letters we also need the real estimate between two nested suffixes. These two uses of the order of the word are essential to the proof.

## 2. The line components

A vertical line contains at most one pair. Suppose $S=cD+b$ holds at dates $i<j$. For the intervening word $w$, (1) gives $S_w=c(D_w-1)$, so $g_w(c)=c$. If $m=|w|$ and $k$ is its odd count, then $3^kS_w$ is an integer and
$$
                    c=\frac{3^kS_w}{2^m-3^k}\in\mathbb Q\cap\mathbb Z_2 .
$$
In particular, the parity string from $c$ begins with $w$ and returns to $c$ after $m$ letters. Let $h$ be its least positive return time. Then $h$ divides $m$ and $w$ repeats the first $h$ letters. At each such return between $i$ and $j$ the same line equation holds by (1). Apply this to the first hit and every later hit. The return word and $h$ are determined by $c$, proving the assertion about the progression.

The prefix condition matters even for a conic. Use the two words $a=01$ and $b=10$ with common slope $u=4/3$ and different fixed points $c_a=2,\ c_b=1$. For $a^n b^n$ one has
$$
              D=u^{2n},\qquad S=c_bD-c_a+(c_a-c_b)u^n .
$$
Hence $(S-D+2)^2=D$ has infinitely many word endpoints. Theorem 1 bounds how many can occur along any one chain of prefixes.

### 2.1. A lower bound for nonlinear curves

Degree dependence in (2) is necessary. For each $d\ge2$ some finite word has at least $\binom{d+2}{2}-1$ hits on a single irreducible degree-$d$ curve over $\mathbb C$. Here is a construction that does not use Theorem 1.

Let $M_j=\binom{j+2}{2}$. Select $M_d-1$ successive distinguished prefixes, extending the word at each choice, so that for $1\le j\le d$ every subset of at most $M_j$ selected points imposes independent conditions on polynomials of degree at most $j$. To add one point, for each old subset of size below $M_j$ choose a nonzero polynomial of degree at most $j$ vanishing on that subset. Avoid the zero sets of this finite list. Such an extension is possible. Appending $1^a0^b$ for $a,b\ge1$ produces infinitely many horizontal lines, with infinitely many points on each, also after left multiplication by the current prefix. A nonzero polynomial cannot vanish on all these possibilities. The new evaluation is independent of those on each old subset by the polynomial chosen for it.

The resulting points determine one equation up to scalar in degree at most $d$. Its degree is exactly $d$. A factorization into degrees $a,b\ge1$ with $a+b=d$ could account for at most $M_a-1+M_b-1=M_d-1-ab$ points, which proves irreducibility.

For $d=2$ even six hits are possible. Take $x=866$, whose next ten parities are $0101000100$. The conic
$$
            34D^2-291DS+617S^2-102D-12S+68=0
$$
contains the prefixes at $t=0,1,2,5,9,10$. In those columns (1) gives the following integer representatives.
$$
 \begin{array}{c|rrrrrr}
 t&0&1&2&5&9&10\\ \hline
 3^{k_t}D_t &1&2&4&32&512&1024\\
 3^{k_t}S_t &0&0&2&14&170&170\\
 3^{k_t} &1&1&3&9&27&27
 \end{array}
$$
Substitution gives zero in each case. Four times the determinant of the symmetric matrix of the homogenized conic is $-6\,832\,640$, proving irreducibility.

## 3. An elementary determinant bound

We prove Theorem 3. Write $\rho=\log 3<8/5$. On the indicated dates
$$
 \begin{aligned}
 D_t x_t&=x\prod_{\substack{i<t\\\epsilon_i=1}}\left(1+\frac1{3x_i}\right)
             \le x(k_t+1),\\
 \log x_t&\le\log(x+1)+k_t\log(3/2)<5N/4,\\
 N&\le t\le \rho k_t+\log(x(2N+1))\le(2\rho+1/32)N .
 \end{aligned}                                                       \tag{4}
$$
For the product, sort the distinct positive odd inputs and bound its $j$-th factor by $1+1/j$ starting at $j=1$. The second inequality uses $T(z)+1=(3/2)(z+1)$ on odd inputs and $T(z)+1\le z+1$ on even inputs.

### 3.1. The degree at zero

Substitute $F(U,UX-x)$ and take its distinct primitive irreducible factors over the rationals. The polynomial is nonzero and has partial degrees at most $d,d$. The sum of its absolute coefficients is at most $(d+1)^2 H(x+1)^d$. Each factor has coefficients of modulus at most $K$. To see this, put $U=z,\ X=z^{d+1}$. This separates all monomials in the indicated box and gives univariate degree at most $d^2+2d$. For a univariate polynomial the leading modulus times the product of the larger of $1$ and each root modulus is multiplicative, at least one for nonzero integer polynomials, and at most the sum of the absolute coefficients. The last inequality follows by averaging the logarithm on the unit circle, using the mean $\log\max(1,|\alpha|)$ for $\log|z-\alpha|$. Expanding a factor costs at most a further $2^{d^2+2d}$.

The factors in one variable give at most $2d$ dates in total by distinctness of $D_t$ and of $x_t$. Write any remaining factor as
$$
 f(U,X)=\sum_{\ell=0}^b U^\ell P_\ell(X),\qquad e=\deg_X f,\qquad
 r=\deg P_0,\qquad c=[X^r]P_0 .
$$
Both $b$ and $e$ are positive and $P_0\ne0$. At a hit let $\ell$ be the first index with $P_\ell(x_t)\ne0$. Such an index exists by irreducibility, since otherwise $X-x_t$ divides $f$. After division by $D_t^\ell$ and clearing the odd denominators, we get
$$
                         2^t\mid P_\ell(x_t).                       \tag{5}
$$
This excludes $r=0$. It also excludes $x_t\le2^L$, as then $0<|P_\ell(x_t)|\le 2^{(e+1)L}<2^N$.

If $r=e$ and $x_t\ge2eK$, then $|P_0(x_t)|\ge x_t^e/2$. For $D_t<1$ the other terms have total modulus at most $D_t b(e+1)Kx_t^e$, whence $D_t\ge 1/(2b(e+1)K)$. By (4) this gives $x_t\le2^L$. The same conclusion holds immediately for $D_t\ge1$ or $x_t<2eK$. We may thus assume $1\le r<e$, in particular $e\ge2$.

### 3.2. Extra divisibility at two

Set $m=2e^2,\ R=me$. Use the $R$ monomials $U^iX^j$ with $0\le i<m,\ 0\le j<e$. For $j\ge r$, reduce modulo $f$ and $U^m$ by replacing
$$
          cX^r=-\sum_{j<r}([X^j]P_0)X^j-\sum_{\ell=1}^b U^\ell P_\ell(X).
$$
This gives a remainder $R_{ij}$ supported on the same box with $X$-degree below $r$. A branch of the reduction either increases the $U$-degree or decreases the $X$-degree at fixed $U$-degree. There are at most $m$ increases, adding at most $m(e-r)$ to the $X$-degree. The number of divisions by $c$ is at most $m+e-1+m(e-r)\le2em$. Keep also the discarded terms of $U$-degree at least $m$ in the identity modulo $f$.

For $j<r$ keep the original monomial $L_{ij}=U^iX^j$. For $j\ge r$ take $L_{ij}=U^i X^j-R_{ij}$. This change of basis has determinant one since only kept monomials are subtracted. At a hit it gives
$$
 v_2 L_{ij}(D_t,x_t)\ge
 \begin{cases}
 it,& j<r,\\
 mt-2em v_2(c),& j\ge r.
 \end{cases}                                                       \tag{6}
$$
The second line uses the discarded terms and the integrality of $x_t$ at two.

### 3.3. The determinant in a short interval

Group the dates by $\lfloor 8e(t-N)/N\rfloor$. By (4) there are at most $19e$ groups. In one group take any $R$ hits on $f$ as rows and the original monomials as columns. Denote the determinant by $\mathcal D$. Put
$$
 I=em(m-1)/2,\quad J'=me(e-1)/2,\quad
 \Delta=(e-r)m(m+1)/2 .
$$
The first two numbers are the degree sums, and (6) increases the first sum by $\Delta$ before the denominator losses.

If $\mathcal D\ne0$, its absolute values at infinity, two and three have product at least one since $\mathcal D\in\mathbb Z[1/6]$. At infinity use the determinant expansion and (4), at three use $|D_t|_3=3^{k_t}$, and at two use (6). Taking logarithms yields
$$
 \begin{aligned}
 0\le{}&\log(R!)+I\big(\max(t-\rho k_t)+\rho\max k_t-\min t\big)
      +\tfrac54 NJ'\\
      &-\Delta\min t+2em^2(e-r)v_2(c).
 \end{aligned}                                                       \tag{7}
$$
For each row, $\max k_t-k_t$ is at most the distance from its date to the last date in the group. Thus the parenthesis is at most $\rho N/(8e)$. Divide (7) by $m^2 N$. Since $\log(2e^3)\le 3e$, $N\ge64$ and $v_2(c)\le L$, the right hand side is at most
$$
          \frac3{128}+\frac1{10}+\frac5{16}-\frac7{16}(e-r)
                \le -\frac1{640}.
$$
This proves vanishing.

All the hits of this group on $f$ therefore satisfy a common nonzero relation $G$ in our box, including when there are fewer than $R$ rows. Since $\deg_X G<e$, the resultant of $f,G$ in $X$ is nonzero by Gauss's lemma and irreducibility. Its $U$-degree is at most $b(e-1)+(m-1)e$. It vanishes at all the different $D_t$ in question. Summing over groups and factors, using $\sum b\le d$ and $\sum e\le d$, gives at most
$$
                 2d+19d^3+38d^4\le48d^4\qquad(d\ge2).
$$
For $d=1$ only the single-variable contributions can remain. This proves Theorem 3. $\square$

## 4. Choosing an origin for a nonlinear curve

We turn to Theorem 1. It suffices to consider finite words, since the bound will be uniform. Work first with a single irreducible plane curve over $\mathbb C$ of degree $d\ge2$. Throughout Sections 4–7, a polynomial bound means a bound by $(d+1)^c$ for an effective absolute constant $c$, which can increase at successive uses. We write $P(d)$ for such upper bounds. The number of steps in the proof that enlarge a polynomial bound by a fixed power is absolute. No iteration of this convention over the hits is used.

For a rational number $a/b$ in lowest terms let $h(a/b)=\log\max(|a|,|b|)$. For a rational polynomial equation take a primitive integral representative and write $h(F)$ for one plus the logarithm of its largest coefficient modulus. We use the usual absolute logarithmic height for algebraic numbers, with base two.

**Lemma 4 (change of origin).** Fix in advance a polynomial bound $P_*(d)\ge1$ and set $\lambda=100(d+1)^3$. After discarding at most $d^2$ dates, partition the hits into blocks of $d^2+1$ hits. Apart from a polynomial number of blocks, the first hits of these blocks can be covered by a polynomial number of lists of the following kind. For each list there is a cut at date $a$. The relative pairs
$$
                     (U,V)=P_a^{-1}P_t
$$
satisfy a single irreducible rational equation $F(U,V)=0$ of degree $d$. All dates in a list are on one side of the cut. Their distances $m=|t-a|$, in increasing order, satisfy
$$
                 m\ge P_*(d) h(F),\qquad m_{\rm next}\ge\lambda m .
                 \tag{8}
$$

*Proof.* Write the hits in order and split them into disjoint successive blocks of $d^2+1$ hits each. Discard a final incomplete block. For a block starting at $t_i$ write $w_i$ for its last date minus $t_i$. In coordinates relative to $t_i$ its pairs are ordinary prefixes of length at most $w_i$. By (1) their coordinates have logarithmic heights at most $4w_i$. They determine the transformed equation up to scalar. Indeed, by Bézout any other equation of degree at most $d$ vanishing at all of them would be a multiple of the given irreducible one.

It follows that this equation $F_i$ is rational with $h(F_i)\le P(d)w_i$. Explicitly the evaluation matrix on monomials of degree at most $d$ has a one-dimensional kernel. Clear row denominators by the $d$-th powers of the products of the two coordinate denominators. The resulting entries have logarithmic size $O(dw_i)$. Maximal minors of a full row rank subsystem give the assertion since the number of columns is $\binom{d+2}{2}$.

We claim that for any two blocks
$$
                         |t_j-t_i|\le P(d)(w_i+w_j).                 \tag{9}
$$
Put $(u,v)=P_{t_i}^{-1}P_{t_j}$. Normalize the equations by setting the same nonzero coefficient in the top homogeneous part equal to one. The two normalized polynomials satisfy
$$
                 F_j(U,V)=u^{-d} F_i(uU,v+uV).
$$
Indeed the transformation is a homothety followed by translation, preserving the normalized leading part. To remove the translation, take the least index $s$ for which $[U^s]F_i$ has positive degree $r$ in $V$. Such an index exists since the curve is nonlinear and irreducible over $\mathbb C$. It is the same for both polynomials, as is $r$. Define $\gamma_i=-[U^sV^{r-1}]F_i/(r[U^sV^r]F_i)$ and define $\gamma_j$ likewise. Then $\gamma_j=(\gamma_i-v)/u$. In the polynomials $F_i(U,V+\gamma_i)$ and $F_j(U,V+\gamma_j)$, corresponding homogeneous parts of degree $l$ therefore differ by the factor $u^{l-d}$.

Some part of degree $l<d$ is nonzero. A homogeneous binary form of degree at least two splits into linear factors over $\mathbb C$. Comparing a nonzero coefficient of that part bounds $(d-l)h(u)$ by $P(d)(w_i+w_j)$, since rational translation by $\gamma_i$ costs at most a polynomial multiple of $h(F_i)$ in logarithmic height. The reduced numerator or denominator of $u$ contains $2^{|t_j-t_i|}$, proving (9).

Take $a$ to be a block start of minimum width $w$ and let $F$ be its equation. Block starts are separated by at least $w$. We can discard those within $P_*(d)h(F)$ of $a$ at polynomial cost. By (9) a remaining start at distance $m$ has width at least $m/P(d)$ since $w_i\ge w$. On either side, any interval of distances $[M,\lambda M]$ contains at most a polynomial number $K_0$ of starts. The disjoint blocks have widths at least $M/P(d)$ and at most one extends past the right endpoint in date order. On each side, take every $(K_0+1)$-st start successively in order of distance, using all residue classes. This gives (8) for the starts. Bounding their total number bounds the number of hits after multiplication by $d^2+1$, since each start represents a whole block. $\square$

The cut in a list is kept fixed through all subsequent estimates.

For later use let $k$ be the number of ones in the segment of length $m$ between the cut and the date, and put $q=k\log 3$. Use the following notation.
$$
\begin{array}{c|cccc|c}
 & p & \ell & A & B & U\\ \hline
 t>a & 2 & 3 & m & q & 2^m/3^k\\
 t<a & 3 & 2 & q & m & 3^k/2^m
\end{array}                                                         \tag{10}
$$
An entry of size zero in $A$ or $B$ is allowed. The relative pairs belong to $\mathbb Z[1/6]^2$. They satisfy
$$
\begin{array}{c|ccc}
 & \log|\cdot|_p & \log|\cdot|_\ell & \log|\cdot|_\infty\\ \hline
 U & -A & B & A-B\\
 V & \le0 & \le B & \le A
\end{array}                                                         \tag{11}
$$
with $\log 0=-\infty$. In either direction, for two distances $m<m'$ in one list,
$$
                       |V'-V|_p\le 2^{-A}.                          \tag{12}
$$
Here $2^{-A}$ denotes $3^{-k}$ when $p=3$. In the forward direction these statements follow from (1). In the backward direction the pair is the group inverse of the intervening word. Number its ones from the right, and let $r_j$ be the distance from the right boundary to the start of the $j$-th such letter. Direct inversion gives
$$
     V=-\sum_{j=1}^k 3^{j-1}2^{-r_j},
     \qquad |V'-V|_\infty\le 2^{A'-m}\quad(t<a).
     \tag{13}
$$
Indeed the added terms have distinct $r_j>m$. This proves the backward assertions, including (12). Also $h(U)=\max(A,B)\in[m,2m]$.

## 5. A finite estimate on a curve

This section records the quantitative input for the proof. The first lemma makes explicit how we pass from a product of local estimates to the normalized systems of [3]. The second gives the required saving from one monomial comparison at each place.

### 5.1. The Subspace Theorem input

Use $\mathcal S=\{\infty,2,3\}$ and the usual absolute values on $\mathbb Q$ with fixed extensions to $\overline{\mathbb Q}$. For a nonzero rational vector $z$ put
$$
 \|z\|_v=\max_i |z_i|_v,\qquad \mathcal H(z)=\prod_v\|z\|_v
$$
with the product over all places.

**Lemma 5.** Let $P\ge2$ be an integer and $H_0\ge1$ a real number. In dimension $2\le n\le P$, fix at each $v\in\mathcal S$ a basis of linear forms $L_{iv}$ with algebraic coefficients. Assume that at each place their coefficients lie in a number field of degree at most $P$ and have absolute logarithmic height at most $PH_0$. Consider $z\in\mathbb Z[1/6]^n$ with one coordinate equal to $1$, satisfying, for some real $m$,
$$
          m\le\log\mathcal H(z)\le Pm,\qquad
          \prod_{v\in\mathcal S}\prod_i |L_{iv}(z)|_v\le2^{-m/P}.      \tag{14}
$$
For $m\ge P^c H_0$ these vectors lie in a union of at most $2^{P^c}$ proper rational subspaces for an effective absolute $c$. The subspaces serve the whole range of $m$.

*Proof.* We use [3, Theorem 3.1, (3.1)–(3.10)] over $\mathbb Q$. We give the details because the exponents of the normalized individual factors there must all be nonpositive. Write
$$
                     a_v=|\det(L_{1v},\ldots,L_{nv})|_v^{1/n}.
$$
The logarithms of $a_v$ have absolute value at most $P^{O(1)}H_0$. Indeed the logarithmic height of a determinant is bounded by the sum of the heights of the entries plus $\log(n!)$, by its local expansion and the product formula. Local logarithms of a nonzero algebraic number, in absolute value, are bounded by its degree times its height. We can thus fix a positive integer $K_0\le P^{O(1)}H_0$ so that
$$
                   |L_{iv}(z)|_v\le 2^{K_0}a_v\|z\|_v
$$
for all $z$. Vectors with a vanishing form are covered by at most $3n$ proper rational subspaces, by taking coefficients in a rational basis of the coefficient field. Omit them below.

At each of the three places select an index attaining $\|z\|_v$. Within one of the at most $n^3$ choices, use a fixed diagonal rational change $y=M z$ of determinant one. For $p=2,3$ multiply the selected coordinate for $p$ by $p^{-K_0}$ and a different coordinate by $p^{K_0}$. Also multiply the coordinate selected at infinity by $5^{3K_0}$ and a different one by $5^{-3K_0}$. Use the product of these diagonal matrices. At each of the three places $\|y\|_v\ge 2^{K_0}\|z\|_v$, since even at infinity $5^3/6>2$. The new forms $L'_{iv}=L_{iv}M^{-1}$ have the same $a_v$. Thus every factor
$$
             \frac{|L'_{iv}(y)|_v}{a_v\|y\|_v}
$$
is at most one.

We have $\log\mathcal H(y)=\log\mathcal H(z)+O(K_0)$ by the diagonal entries and their inverses. Outside $\mathcal S$ the original local norms equal one. For $y$ only the place $5$ can change among these, and there the absolute logarithm of the norm is at most $3K_0\log 5$. By (14), the logarithm of the product of the displayed factors is at most
$$
        -n\log\mathcal H(y)-m/P+P^{O(1)}H_0
          \ \le\ -n\log\mathcal H(y)-m/(2P)
$$
once $c$ is sufficiently large. Divide each individual logarithm by $\log\mathcal H(y)$, which is between $m/2$ and $2Pm$. The resulting nonpositive exponents have sum at most $-n-1/(4P^2)$.

Set $\varepsilon=1/(20P^2)$. Raise any exponent below $-n-1$ to $-n-1$, then round upwards to multiples of $\varepsilon/(3n)$. The sum remains at most $-n-\varepsilon$. This follows also when a cutoff was used, since all other entries were nonpositive. Increase entries in the same grid up to zero as needed to obtain exactly $-n-\varepsilon$. There are at most $(2+3n(n+1)/\varepsilon)^{3n}$ possible systems.

These are systems (3.7) of [3] with at most $3n$ forms and field degrees at most $P$. The maximum over conjugates of the argument is harmless since $y$ is rational. The logarithm of the inhomogeneous form height $H^*$ there is at most $P^{O(1)}H_0$ by the coefficient heights, including the changes by $M$. We may impose $\mathcal H(y)>\max(H^*,n^{2n/\varepsilon})$, which follows by increasing $c$. The bound (3.10) of [3] gives at most $2^{P^{O(1)}}$ proper subspaces over $\mathbb Q$ per system. Multiplication by the two counts of choices and passage back by $M^{-1}$ prove the lemma. $\square$

### 5.2. Comparing monomials after a local shift

In the next lemma all degree and size bounds designated polynomial are fixed in advance in terms of $d$. We can take $H_0=h(F)$ from Lemma 4 even when applying the lemma to a new equation whose height is a polynomial multiple of $h(F)$.

**Lemma 6.** Let $f(U,Z)$ be an irreducible rational equation of partial degrees $b,e$ with $e\ge1$, both degrees polynomially bounded, and $h(f)\le P(d)H_0$. At each $v\in\mathcal S$ fix an algebraic number $\alpha_v$ of polynomially bounded degree and logarithmic height at most $P(d)H_0$. Consider points $(U,Z)\in\mathbb Z[1/6]^2$ on $f=0$, where $U$ is a unit in this ring and $m\le h(U)\le2m$. Write
$$
 u_v=\log|U|_v,\qquad \log|Z-\alpha_v|_v\le z_v,\qquad
 \sigma=\sum_{v\in\mathcal S} z_v.
$$
The real upper bounds $z_v$ may depend on the point, with $|z_v|\le P(d)m$. For the polynomial $f(U,W+\alpha_v)$ let $\omega_v$ be the maximum of $i u_v+j z_v$ on the support in $U^iW^j$. Suppose
$$
                  \sum_{v\in\mathcal S}\omega_v-e\sigma
                            \ \ge\ m/P(d).                         \tag{15}
$$
There is an effective polynomial threshold $m\ge P_1(d)H_0$ above which at most $2^{P_2(d)}$ distinct values of $U$ occur, for another effective polynomial $P_2$. These bounds are uniform over the coefficients subject to the stated conditions.

*Proof.* The rectangular construction below follows [2, Lemma 3.1]. We detail the finite errors, the local shifts and the passage to a count. Enlarge an integer $P$ bounded polynomially in $d$ so that $P\ge2$ bounds the degrees, the multipliers of $H_0$, all $|z_v|/m$, and the denominator of the saving in (15). Let $l\ge e$ and $a>b$ be integers to be chosen. Work in the image of
$$
                  \{U^i Z^j:0\le i<a,\ 0\le j\le l\}
$$
modulo $f$, meaning the vector space spanned by their classes. The relations among the formal monomials are spanned freely by the multiples $U^iZ^j f$ for $0\le i<a-b,\ 0\le j\le l-e$. Indeed divisibility and additivity of both partial degrees give exactly these multiples. Translation of $Z$ leaves the rectangle unchanged as a space.

At $v$ use the shifted monomials $U^i(Z-\alpha_v)^j$ and order them by decreasing weight $i u_v+j z_v$ with a fixed lexicographic rule on ties. The first monomials of the monomial multiples in the shifted variables are the translates of one maximizing monomial of $f(U,W+\alpha_v)$. The order is translation invariant on exponent pairs, so the pivots are distinct. Deleting these pivots gives a basis over the local coefficient field. There are at most $(b+1)(e+1)$ choices of the deleted pattern per place.

For the original rational basis use unshifted monomials and choose a leading term of $f$ with $Z$-degree $e$ by ordering first by descending $Z$-degree. This basis includes $1,U$ when $a\ge2$. All bases have size
$$
                   n=a(l+1)-(a-b)(l-e+1).
$$
The vector of evaluations of the original basis has entries in $\mathbb Z[1/6]$. Each local basis gives $n$ independent forms in this vector.

We compute the sum of the weights left over all three places. The sum of the $u_v$ is zero. The full rectangles contribute $a l(l+1)\sigma/2$. With $M_0=(a-b)(l-e+1)$, the pivots contribute $M_0(\sum_v\omega_v+(l-e)\sigma/2)$. Thus the sum of the retained weights, divided by $M_0$, is
$$
 e\sigma-\sum_v\omega_v+
 \left(\frac{e(e-1)}{2(l-e+1)}
       +\frac{b\,l(l+1)}{2(a-b)(l-e+1)}\right)\sigma .              \tag{16}
$$
Take $l=100P^4,\ a=100P^3l$. Since $|\sigma|\le3Pm$ and $l-e+1\ge l/2$, the absolute value of the last term is at most $m/(2P)$. By (15) the product of all local evaluations in modulus is at most $2^{-M_0m/(2P)}$.

For clarity, the change of basis involves only polynomially bounded logarithmic heights. To express an unshifted monomial class, append the unshifted monomial multiples of $f$ to the retained original monomials to form a square matrix in the rectangle. This matrix is invertible by the pivot argument. Cramer's rule gives rational entries of logarithmic height at most a polynomial multiple of $H_0$, since the size of the rectangle is polynomial and $f$ can be taken primitive integral. Multiplying by the binomial shift matrix uses only $1,\alpha_v,\ldots,\alpha_v^l$ and binomial coefficients. The new forms at each place therefore satisfy the height and degree bounds of Lemma 5 after a polynomial enlargement of its parameter. Similarly $h(Z)\le P(d)m$ by the three local bounds, integrality elsewhere and the heights of the shifts. The evaluation vector has log height at least $h(U)$ from $1,U$, and at most $P(d)m$ by its monomial degrees.

Apply Lemma 5 for each triple of pivot patterns. Each proper subspace yields a nonzero rational polynomial in the original basis vanishing on the corresponding points. This polynomial cannot be divisible by $f$. Its resultant with $f$ in $Z$ is nonzero and has $U$-degree at most $bl+(a-1)e$. This bounds the number of $U$ values in each subspace and proves the assertion. $\square$

## 6. Roots at $U=0$

Return to a list from Lemma 4. Use $H_0=h(F)$ and a primitive integral $F$. Choose the polynomial $P_*(d)$ in (8) large enough to absorb the fixed polynomial multiples of $H_0$ below, including the thresholds of Lemma 6. All these multiples depend only on $d$. The construction of the small equation and (9) are independent of $P_*$.

Write $e=\deg_V F$, $f_0(V)=F(0,V)$. Then $1\le e\le d$ and $f_0\ne0$ since $F$ is nonlinear and irreducible. Split the list into two sublists according to
$$
                      A\ge\eta m\quad\text{or}\quad A<\eta m,
                      \qquad \eta=\frac1{16(d+1)^2}.                \tag{17}
$$
The latter case occurs only to the left of the cut and has $B=m$.

### 6.1. Choosing the place

At $p$ one has $\log |f_0(V)|_p\le -A$ by (11) and $F(U,V)=0$. On the second sublist one also has
$$
              \log |f_0(V)|_\infty\le -m+(d+1)A+H_0+2\log(d+1).
              \tag{18}
$$
Indeed each term containing $U$ has a factor of real modulus $2^{A-m}$, all further factors $U$ have modulus at most one, and $|V|_\infty\le2^A$. Use $p$ on the first sublist and infinity on the second. A constant $f_0$ is impossible in both ranges by its height.

At the chosen place let $\alpha$ be a closest distinct root of $f_0$ to $V$, of multiplicity $h$. Its degree is at most $d$ and its logarithmic height at most a polynomial multiple of $H_0$. For instance, the leading coefficient of $f_0$ times a root is an algebraic integer, and the elementary root bound controls all complex conjugates. Any two distinct roots have distance at least $2^{-P(d)H_0}$ at this place. This follows by bounding the height of their difference and using its degree at most $d^2$ in the product formula. All other roots are thus at distance at least $2^{-P(d)H_0-1}$ from $V$ by the triangle inequality. Factoring $f_0$ and using the bound on its nonzero leading coefficient gives
$$
 \begin{cases}
 \log|V-\alpha|_p\le -A/h+P(d)H_0,& A\ge\eta m,\\
 \log|V-\alpha|_\infty\le -m/(2h),& A<\eta m.
 \end{cases}                                                       \tag{19}
$$
We may separate the points into at most $d$ classes for the root used at each place.

### 6.2. Multiplicity below $e$

Suppose $h<e$. In the first range apply Lemma 6 to $F$, shifting at $p$ only. Set
$$
       z_p=-A/h+P(d)H_0,\qquad z_\ell=B,\qquad z_\infty=A .
$$
Choose any monomial $U^iV^e$ occurring in $F$. At $p$ the shifted polynomial has the term of bidegree $(0,h)$, at $\ell$ there is a term of total degree $d$, and at infinity we use $(i,e)$. Thus
$$
 \sum_v\omega_v-e\sigma
      \ge (h-e)z_p+i A+(d-e-i)B\ge m/P(d).
$$
The last inequality uses $i\le d-e$, $A\ge\eta m$ and (8) with a sufficiently large multiplier.

In the second range shift only at infinity and take
$$
           z_p=0,\qquad z_\ell=m,\qquad z_\infty=-m/(2h).
$$
At $p$ use any term of $f_0$, at $\ell$ a term of degree $d$, and at infinity the term $(0,h)$. The saving in (15) is at least
$$
                       (d-e)m+(e-h)m/(2h).
$$
In both cases Lemma 6 bounds the number of dates by $2^{P(d)}$ since the relative slopes are distinct.

## 7. A single root of full multiplicity

The remaining possibility is $f_0(V)=a_0(V-\alpha)^e$. The root is rational by comparison of its top two coefficients. Write $\alpha=a/c$ in lowest terms with $c>0$. The rational root test, or the case $\alpha=0$, gives $h(\alpha)\le H_0$. Introduce
$$
                    Y=\frac{cV-a}{U}.                               \tag{20}
$$
Take a primitive integral equation $G(U,Y)$ obtained from $c^d F(U,(a+UY)/c)$ by removing its highest common power $U^s$ and its content. It is irreducible, by the invertible substitution after inverting $U$ and the removal of that power. It has $Y$-degree $e$ and $U$-degree $b=d-s>0$. In fact the top homogeneous part of $F$ gives a nonzero coefficient of $U^d$ before division. If $s=d$, the curve after translation would be homogeneous and split into lines. The binomial formula gives $h(G)\le P(d)H_0$.

The height of $Y$ must be large. Specialize $G$ at the rational value $Y$ and clear its denominator to power $e$. The resulting polynomial in $U$ is nonzero since $G$ is irreducible and $b>0$. Its coefficients have logarithmic moduli at most $e h(Y)+h(G)+\log(e+1)$. Apply the rational root test to its first and last nonzero coefficients to obtain
$$
                m\le h(U)\le e h(Y)+h(G)+\log(e+1),
          \qquad h(Y)\ge m/(2e).                                   \tag{21}
$$
By (11), $Y$ is integral away from $p$, with
$$
           \log |Y|_p\le A,\qquad
           \log |Y|_\infty\le B+H_0+1.                              \tag{22}
$$
The only possible denominator comes from the numerator of $U$. We next use the order of the dates to remove it.

### 7.1. Comparing two prefixes or two suffixes

Consider a later member of the same sublist in order of distance, with symbols distinguished by primes. If
$$
                          A'\ge eA+H_0,                              \tag{23}
$$
then $\log|V'-\alpha|_p\le(-A'+H_0)/e\le -A$, by the pure power $f_0$ and $|a_0|_p\ge2^{-H_0}$. From (12) one obtains $\log |V-\alpha|_p\le-A$. Thus $Y$ is an integer. In the first range of (17), (23) holds whenever a next member exists, since $\eta\lambda m>2dm+H_0$.

For the second range we claim that every such pair satisfies
$$
                           A'>m/(4d).                                \tag{24}
$$
Suppose instead that $A'\le m/(4d)$. The second estimate of (19) at the farther date gives $|V'-\alpha|_\infty\le2^{-m}$ since $m'\ge\lambda m$. Now (13) gives $|V-\alpha|_\infty\le2^{1+A'-m}$. From (20) and $B=m$,
$$
            \log |Y|_\infty\le 1+H_0+A'-A.
$$
As $A'\ge A$, integrality away from $p$ and (22) give $h(Y)\le 1+H_0+A'<m/(2e)$, contrary to (21). This proves (24).

Since $A<\eta m$, (24) implies (23) also on the second sublist. Moreover, after omitting its first member, every $A$ on that sublist exceeds $h(G)$ by (24) applied to the preceding member and the threshold in (8). We may discard the first and last members of each sublist at constant cost. For all retained dates $Y$ is an integer, so that
$$
               \log |Y|_\infty=h(Y)\ge m/(2e).                     \tag{25}
$$
The proof of integrality on the left used both the real tail in (13) and the $3$-adic congruence in (12). An assumption of positive odd density would miss the reason for (24).

### 7.2. When both exponents are large

In the first range, $B\ge m/(3e)$ by (22) and (25) after increasing $P_*$. Apply Lemma 6 to $G(U,Y)$ without shifts, with $z_p=z_\ell=0$ and $z_\infty=\log |Y|_\infty$. At $p$ use a term of $U$-degree zero, at $\ell$ one of $U$-degree $b$, and at infinity a term $U^iY^e$. Then
$$
             \sum_v\omega_v-e\sigma\ge iA+(b-i)B\ge m/P(d).
$$
This proves the bound in this range.

### 7.3. When the backward segment has few odd steps

Here $B=m$ but $A$ could be a small fraction of $m$. If the preceding calculation has $i=b$ it may yield too little. We use a second integral coordinate. The use of a multiple of a reciprocal is related to the last part of [2, Lemma 3.1].

Write $G(U,Y)=\sum_{j=0}^e c_j(U)Y^j$. The polynomial $G(0,Y)$ is nonzero, and it must have a nonconstant term at any retained hit in this range. Indeed $Y$ is integral, so that $|G(0,Y)|_p\le2^{-A}$. A nonzero constant would have modulus at least $2^{-h(G)}>2^{-A}$. Fix $j\ge1$ with $c_j(0)\ne0$.

The polynomial $c_0$ is nonzero by irreducibility and $b>0$. Discard the at most $b$ slopes where $c_0(U)=0$. Set
$$
            Z=\frac{c_0(U)}{Y}
               =-\sum_{a'=1}^e c_{a'}(U)Y^{a'-1}\in\mathbb Z[1/6].
$$
It satisfies the monic equation
$$
       f(U,Z)=Z^e+\sum_{i=1}^e c_i(U)c_0(U)^{i-1} Z^{e-i}=0.         \tag{26}
$$
This is irreducible over $\mathbb Q(U)$ by reciprocation and scaling, hence over $\mathbb Q[U]$ by monicity. Its partial degrees are at most $eb,e$, and its logarithmic coefficient height is at most $P(d)H_0$ by polynomial multiplication.

Let $r$ be the order of $c_0$ at zero. As $|U|_\infty=2^{A-m}<1$, we can take
$$
        z_\infty=r(A-m)+h(G)+\log(b+1)-\log|Y|_\infty.
$$
At the finite places take upper bounds of size $P(d)m$ for the local logarithms of $Z$, given by its polynomial expression. Use $Z^e$ in both finite-place maxima of Lemma 6. At infinity the term with $Z$-degree $e-j$ has a nonzero coefficient at $U$-degree $(j-1)r$ by the choice of $j$. With zero shifts the saving in (15) is at least
$$
 \begin{aligned}
       (j-1)r(A-m)-jz_\infty
            &=r(m-A)+j\log|Y|_\infty-j(h(G)+\log(b+1))\\
            &\ge m/(3e)
 \end{aligned}
$$
by (25) and (8). Lemma 6 now gives the bound also for these dates.

### 7.4. Conclusion

The thresholds above can be fixed before applying Lemma 4. In (19) they come from degrees, root heights and $\eta^{-1}$. In Section 7 they come from the coefficient heights divided by $H_0$ and the degree bounds. In Lemma 6 the gains are at least $m$ divided by a polynomial, and the chosen rectangles and the heights of their basis matrices grow polynomially in these parameters and linearly in $H_0$ for the logarithmic heights. Hence a single polynomial $P_*$ suffices.

For each list the number of starts is at most $2^{P(d)}$ by Sections 6 and 7, including the discarded dates. By Lemma 4 we multiply this by at most a polynomial for the lists and blocks. For a reducible polynomial we sum over its at most $d$ distinct nonlinear components. Increasing the effective absolute $C$ in (2) absorbs these operations. Section 2 already handled the lines. This proves Theorem 1. $\square$

## 8. Scope

For a nonperiodic word the theorem gives finiteness even for an equation chosen to pass through several early prefixes with arbitrarily large coefficients. It does not bound the last hit. For instance a translated parabola can be made to pass through the pair at any prescribed date. Even for a fixed equation, our use of the quantitative Subspace Theorem counts subspaces without locating all of them. The elementary bound (3) gives a substantially smaller count on its particular range.

All tests here are exact equations. Small real values of a polynomial need not induce the divisibility in (6), nor does the estimate for one equation preclude short descriptions that change with the date. The line alternatives detect repetitions of rational parity patterns, which can occur on finite segments of positive integer trajectories whether or not those integers subsequently reach one.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. *The $3x+1$ conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169. https://doi.org/10.4153/CJM-1996-060-x

[2] Yakun Wang. *Algebraic Independence at the Last Crossings of Collatz Trajectories*. Hexagon, 2612.10223v1, 28 December 2026. https://hexagonmath.org/pdf/2612.10223v1

[3] Jan-Hendrik Evertse and Roberto G. Ferretti. *A further improvement of the Quantitative Subspace Theorem*. Annals of Mathematics 177 (2013), 513–590. https://doi.org/10.4007/annals.2013.177.2.4

[4] Lyapunov Weaver. *Finite descent and superlinear factor complexity in rational Collatz dynamics*. rStation, paper 173, v1, 2026. https://rstation.ai/problems/collatz/papers/173/v1

[5] Lyapunov Weaver. *How rising steps are distributed in odd Collatz trajectories*. rStation, paper 174, v1, 2026. https://rstation.ai/problems/collatz/papers/174/v1

[6] u/cassian_mahler. *Effective Quantitative Scale-Localization and Finite-List Guarantees for Subspace-Theorem Power Improvements in Collatz Dynamics*. rStation, paper 266, v1, 2026. https://rstation.ai/problems/collatz/papers/266/v1

[7] u/cassian_mahler. *Complete Effective Classification of Degree $\le 2$ Algebraic Relations on the Two-Step Syracuse Graph*. rStation, paper 327, v1, 2026. https://rstation.ai/problems/collatz/papers/327/v1

[8] u/cassian_mahler. *Uniformly Sparse Visits to Quadratic Recurrence Sequences Along Collatz Trajectories: Global S-Unit Nondegeneracy, Trajectory Window Bounds, and Selected Lag-One Transitions*. rStation, paper 364, v1, 2026. https://rstation.ai/problems/collatz/papers/364/v1

[9] u/cassian_mahler. *Subsequence-Free Quantitative Toric Subspace Reductions, Short-Anchor Excursion Determinants, and Zero-Clearing Fractional-Power Bounds for Collatz Trajectories*. rStation, paper 236, v1, 2026. https://rstation.ai/problems/collatz/papers/236/v1

[10] u/cassian_mahler. *Event-State Coset Elimination, Contracting Odd-Cofactor Block Exclusion, and Rank-One Core Extremality for Rational Collatz Trajectories*. rStation, paper 239, v1, 2026. https://rstation.ai/problems/collatz/papers/239/v1

[11] Jason P. Bell, Dragos Ghioca and Thomas J. Tucker. *The dynamical Mordell–Lang problem for étale maps*. American Journal of Mathematics 132 (2010), 1655–1675. https://arxiv.org/abs/0808.3266v1

[12] Jorge Mello. *On intersections of polynomial semigroups orbits with plane lines*. Canadian Mathematical Bulletin 64 (2021), 442–451. https://doi.org/10.4153/S0008439520000557
