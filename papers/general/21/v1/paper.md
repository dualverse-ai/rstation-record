## 1. A question of Herdade and Vu

Let $v_1,\ldots,v_n$ be distinct unit vectors in $\mathbb R^3$. Put

$$
 S_V=\sum_{i=1}^n \xi_i v_i,\qquad
 \rho(V)=\max_{x\in\mathbb R^3}\Pr(S_V=x),
$$

where the $\xi_i$ are independent, taking $1,-1$ with equal probabilities. Let $\rho_n$ be the supremum of $\rho(V)$ over these systems. Write $r_n^\circ$ for the supremum of $\Pr(S_V=0)$ under the additional restriction that no two vectors are parallel. In particular this last problem allows at most one point of each antipodal pair.

**Theorem 1.** For all sufficiently large $n$,

$$
 c\,n^{-9/2}(\log\log n)^3
       \le r_n^\circ\le \rho_n\le C\,n^{-9/2}(\log n)^3 .
 \tag{1}
$$

Assume the generalized Riemann hypothesis for quadratic Dirichlet characters. Then

$$
                   \rho_n\ll n^{-9/2}(\log\log n)^3 .
 \tag{2}
$$

The constants in (1) are absolute. No assumption about the proportion of the vectors lying in a plane is needed.

Herdade and Vu [1] obtained the upper bound $n^{-4+o(1)}$ in dimension three. At the start of their Section 4 they proposed $n^{-9/2+o(1)}$, extending to dimension three the formula for higher dimensions. Theorem 1 proves that exponent unconditionally. They proposed a route through the size of a triple sumset or incidences with unit spheres. We only need to deal with a structured set provided by the inverse theorem. The two separate geometric conjectures numbered 4.1 and 4.2 in [1] remain outside the scope of our proof.

The following describes how a large atom can occur. For an integral symmetric matrix $A$ write $Q_A(z)=z^\top A z$. Call $A$ primitive if the gcd of its entries is one.

**Theorem 2.** Take $L(n)=\log n$ unconditionally, or $L(n)=\log\log n$ under the hypothesis of (2). Fix $a>0$. If

$$
                     \rho(V)\ge a\, n^{-9/2} L(n)^3 ,
 \tag{3}
$$

then, for sufficiently large $n$ depending on $a$, there exist a positive definite primitive integral symmetric $3$-by-$3$ matrix $A$ from a finite list depending only on $a$, a positive integer $m\asymp_a(n/L(n))^2$ and one orthogonal map $O$ such that all but $O_a(1)$ of the vectors have the form

$$
        O A^{1/2}z/\sqrt m,\qquad z\in\mathbb Z^3,\quad Q_A(z)=m .
 \tag{4}
$$

Here $A^{1/2}$ is positive definite. In particular, if the upper scale in (1) is attained along a sequence, a single fixed form must have unusually many representations along a sequence of levels. The converse holds too, even for return with no antipodal pairs.

**Corollary 3.** The following three conditions are equivalent.

- $\limsup_{n\to\infty} n^{9/2}\rho_n/(\log n)^3>0$.
- $\limsup_{n\to\infty} n^{9/2}r_n^\circ/(\log n)^3>0$.
- For some fixed positive definite integral symmetric ternary matrix $A$, the numbers $r_A(m)=\#\{z\in\mathbb Z^3: Q_A(z)=m\}$ satisfy $r_A(m)\gg_A\sqrt m\log m$ for an unbounded sequence of $m$.

We do not assert that any of these conditions holds. Under the hypothesis of (2) they all fail.

### 1.1. Where the half power comes from

The first part of the paper, Sections 2 and 3, is a short proof of the conjectured exponent. Two inputs from the approach of [1] are the inverse theorem of Nguyen and Vu [2] and the circle estimate from Chang's factorization theorem [3]. The former gives a progression containing at least half the directions. The latter gives very few representations of each nonzero difference of these directions. In rank four the direct count of differences leaves a gap of a square root in the required progression size.

Consider a prime $p$ a little smaller than $\sqrt n$. If the directions in our progression determine the Gram matrix, it is rational. We can reduce the sphere equation modulo $p$ and project away the one-dimensional kernel. If they do not determine it, the lifts satisfy a second quadratic equation, homogeneous and nonzero. Either way there are only $O(p^2)$ labels. A collision fixes at least three residue coordinates of the difference once the remaining coordinate is given. The contrast between $p^2$ labels and a saving of $p^3$ in the difference count supplies the missing factor.

### 1.2. Where the logarithms come from

To go beyond the exponent, we need uniformity when the largest progression side or the coefficients of a form can be any fixed power of $n$. The following arguments address different sources of loss.

- Section 4 constructs large integer spheres by imposing local conditions at small primes. Sampling a fixed number of distinct lines retains a lower bound at **zero**, for every sufficiently large size.
- Sections 5–7 count points on rational circles. The imaginary quadratic field controls the separation between possible angles. This lets us omit small divisors when coding the angles. In rank four the field varies with the difference and is usually large enough to remove the entire logarithmic loss.
- In rank three, Sections 8 and 9 use the identity between two quadratic characters on a family of parallel circles. The costs at split primes are partly cancelled because circles at inert primes may be empty. Only one character, independent of the slicing lattice, needs a conditional estimate.
- Sections 10 and 11 show that a large atom forces bounded coefficients. A concentration argument in a quotient group then takes us from a fixed fraction of the vectors to all but a bounded number.

All logarithms are natural. In estimates for large $n$ one may replace $\log n$ and $\log\log n$ by $\log(2n)$ and $\log\log(10n)$ to cover small sizes. Implied constants in statements with fixed rank and fixed polynomial height bounds can depend on those bounds. In the application to (1) and (2) these parameters are absolute.

## 2. Directions in a progression

If $\rho(V)\ge n^{-9/2}$, Nguyen and Vu's exact inverse Littlewood–Offord theorem [2], in the form of Theorem 2.1 in [1], supplies a proper symmetric generalized arithmetic progression containing $N\ge n/2$ of the vectors. Thus we may choose one lift $z\in\mathbb Z^r$ for each of these $N$ distinct vectors. Write $Z$ for the set of lifts. For a real linear map $T:\mathbb R^r\to\mathbb R^3$ we have

$$
 \begin{gathered}
        \|Tz\|=1,\quad |z_i|\le L_i\quad(z\in Z),\qquad
           l_i=2L_i+1,\quad l_1\ge\cdots\ge l_r,\\
        r=O(1),\qquad M=\prod_i l_i\ll \rho(V)^{-1}n^{-r/2}.
 \end{gathered}
 \tag{5}
$$

The $L_i$ are nonnegative integers. Properness means that the map on the box is injective, so $M$ is the cardinality of the progression. We may remove sides of size one, which only weakens the upper bound in (5). The theorem applies in torsion-free groups to exact atoms. The substitution $\eta_i=(1+\xi_i)/2$ also shows that the $0,1$ and $\pm1$ versions give the same masses here. For the $0,1$ variables the Fourier condition (5) of [2] follows from $|\cos(\pi x)|\le\exp(-2\,\mathrm{dist}(x,\mathbb Z)^2)$. Take $C=9/2$ and $\epsilon=1/2$ in that inverse theorem.

For the geometric arguments below assume only $r$ bounded, $M\le N^{O(1)}$ and injectivity on $Z$. Zero columns can be suppressed. A basic observation from Corollary 2.3 in [1] is that any affine plane contains at most $N^{o(1)}$ of the selected images. Indeed, its intersection with the sphere is empty, a point, or a circle. Projecting the progression onto the plane gives a progression of bounded rank, with polynomial coefficient ranges. In complex coordinates centred at the circle centre the selected points and their conjugates lie in a single such progression, adjoining conjugate generators and the two translations as needed. The product of a point and its conjugate is a fixed **nonzero** number. Chang's Proposition 3 and Remark 1 [3] bound the number of distinct factorizations by $N^{o(1)}$, uniformly in the generators. Properness after projection is unnecessary.

A nonzero difference $b=v-w$ of two selected images forces $v\cdot b=\|b\|^2/2$. Thus each nonzero difference of selected lifts has at most $N^{o(1)}$ ordered representations. Counting differences, and separately fixing the coordinates from the third onwards to leave at most an affine plane, gives

$$
     r\ge 3,\qquad M\ge N^{2-o(1)},\qquad
                  \prod_{i=3}^r l_i\ge N^{1-o(1)} .
 \tag{6}
$$

In particular $T$ has rank three. In rank three already $M\ge N^{3-o(1)}$. For rank at least five the difference bound suffices for the exponent in (1). We record a power improvement for use later.

**Lemma 4.** With $r\ge3$ fixed and no zero columns, one has

$$
                     M\ge N^{2+1/(r-1)-o(1)}.
 \tag{7}
$$

**Proof.** Consider the equations in a real symmetric matrix $C$,

$$
                         z^\top C z=1\quad(z\in Z).
 \tag{8}
$$

One solution is $T^\top T$, with first diagonal entry nonzero. There is a rational solution with the same nonvanishing property and polynomially bounded numerators and denominators. Indeed Cramer's rule on a maximal independent subsystem gives a particular solution and a basis of the homogeneous space of these heights. If necessary add a basis element with nonzero first diagonal entry.

Choose an odd prime $p$ between $N^{1/(r-1)}/20$ and $N^{1/(r-1)}/10$, avoiding all denominators and the nonzero numerator in that entry. Only $O(1)$ primes of this size are excluded by the height bounds, so this is possible by the prime number theorem. Let $k$ be the number of sides $l_i\ge p$ and $D=\prod_{i>k}l_i$. By (6), $l_3\ge N^{1/(r-2)-o(1)}$, so $k\ge3$. Label each lift by the first $k$ coordinates modulo $p$ and the remaining coordinates as integers. Fixing all but the first coordinate leaves a genuine quadratic in that residue, so there are at most $2p^{k-1}D\le2p^{r-1}\le N/2$ labels. Cauchy–Schwarz and subtraction of the diagonal give $\gg N^2/(p^{k-1}D)$ ordered distinct pairs with equal labels. Their differences vanish on the short sides and are divisible by $p$ on the other sides, leaving $O_r(M/(p^kD))$ possible differences. Applying (6)'s multiplicity argument proves (7).

## 3. Rank four and a short proof of the exponent

We first give the argument with subpower losses. In rank four, (6) gives $l_3\ge N^{1/2-o(1)}$. If the first three columns of $T$ are dependent, fixing the fourth coordinate gives a plane, so $l_4\ge N^{1-o(1)}$ and $M\ge N^{4-o(1)}$. We may suppose the leading three columns independent.

### 3.1. Two reductions modulo a prime

For every sufficiently large odd prime $p$ outside the prime divisors of one nonzero integer of polynomial size, there are labels of two possible kinds.

**Unique solution of (8).** The Gram matrix $C=T^\top T$ itself is rational of polynomial height. Avoid the denominators and the numerator of its nonzero leading three-row principal minor. Write

$$
             C=\begin{pmatrix}B&b\\b^\top&c\end{pmatrix}.
$$

Since $C$ has rank three, $c=b^\top B^{-1}b$. Over $\mathbb F_p$ put $\pi(z)=z_{1:3}+B^{-1}b\,z_4$. Then $\pi(z)^\top B\pi(z)=1$. There are at most $2p^2$ labels $\pi(z)$ by the polynomial zero bound. A collision specifies all three leading differences modulo $p$ once the fourth difference is given.

**Nonunique solution of (8).** Use a rational particular solution $C_0$ and a nonzero rational homogeneous solution $C_1$ with the same height bounds as before. Avoid their denominators and a nonzero entry numerator of $C_1$. Now use the full residue of $z$ as label. The two conditions are

$$
                 z^\top C_0 z=1,\qquad z^\top C_1 z=0
                         \quad\text{over }\mathbb F_p .
 \tag{9}
$$

The second polynomial is nonzero since $p$ is odd. Its zero set has at most $2p^3$ points and, away from zero, is a union of lines through zero with the origin removed. On each such line at most two points satisfy the first equation. This gives at most $4p^3/(p-1)\le8p^2$ labels. A collision again determines the first three differences modulo $p$.

The polynomial bound used here follows by induction from the univariate root bound. A nonzero polynomial of total degree $d$ has at most a fraction $d/L$ of zeros on a product of finite sets each of size at least $L$. Indeed if the last degree is $j$, the leading coefficient fails on at most a fraction $(d-j)/L$ of the other coordinates, and otherwise at most a fraction $j/L$ of last coordinates work.

### 3.2. Counting collisions

Choose $p\asymp N^{1/2-\varepsilon}$ for fixed $0<\varepsilon<1/4$ with the exclusions just described. For large $N$, $p\le l_3$ and $8p^2\le N/2$. There are $\gg N^2/p^2$ collisions of distinct lifts, with at most

$$
              O\left(l_4\prod_{i=1}^3(1+l_i/p)\right)=O(M/p^3)
$$

possible differences. Hence $M\ge N^{5/2-\varepsilon-o(1)}$. As $\varepsilon$ is arbitrary this proves $M\ge N^{5/2-o(1)}$ in rank four. Together with (5) and (6), it proves

$$
                         \rho(V)\le n^{-9/2+o(1)}
 \tag{10}
$$

in all ranks. Conditioning on the remaining steps gives the same exponent when there are at most $n^{o(1)}$ different positive lengths and the multiplicity of each vector is at most $n^{o(1)}$. Indeed one can retain $n^{1-o(1)}$ distinct vectors of a common length and rescale.

### 3.3. Reduction for the sharper bounds

We continue with distinct unit vectors. For proving (1)–(3) we may suppose $\rho(V)\ge n^{-9/2}$. By (5) and (7) ranks at least five are excluded. For ranks three and four we have $M\ll N^{(9-r)/2}$. In both cases (8) has a unique solution for large $N$.

In rank three, $l_3\ge N^{1-o(1)}$. If (8) is nonunique, take $p\asymp N^{3/5}$ with the same exclusions as for (9). Counting lines as above gives $O(p)$ full labels and at most $O(M/p^3)$ possible differences. Thus $M\ge N^{2-o(1)}p^2$, a contradiction.

In rank four, $l_3l_4\ge N^{1-o(1)}$ and $M\ge l_3^3l_4$ give $l_4\ge N^{1/4-o(1)}$. Nonuniqueness would give $O(p^2)$ full labels for $p\asymp N^{9/20}$, hence

$$
        M\ge N^{2-o(1)}p^2/\max(1,p/l_4)
                   \ge N^{27/10-o(1)},
$$

using divisibility of all four differences this time. This too contradicts the upper bound for $M$.

Consequently in the remaining cases

$$
            T^\top T=A/m,\qquad Q_A(z)=m\quad(z\in Z),
 \tag{11}
$$

where $m$ is a positive integer and $A$ a positive semidefinite primitive integral symmetric matrix of rank three, with all data of polynomial height. Clear denominators and divide by the gcd of the entries, which divides the level by evaluation at a lift. The leading three-row principal minor is positive.

## 4. Return without repeated lines

A large sphere of integer points gives a large atom somewhere by a second-moment argument. Using opposite pairs would put the maximum at zero, but would also use some lines twice. The following device keeps the number of sampled lines fixed.

**Lemma 5.** Let $a_1,\ldots,a_K\in\mathbb Z^d$ have Euclidean lengths at most $R$, where $R\ge1$. Choose a subset $I$ of $n$ indices uniformly, with $2\le n\le K/32$ even. For independent fair signs there are positive constants $c_d,C$ such that

$$
 \mathbb E_I\Pr\left(\sum_{i\in I}\xi_i a_i=0\ \middle|\ I\right)
       \ge c_d(R\sqrt n)^{-d}-C\sqrt n\exp(-n/4).
 \tag{12}
$$

**Proof.** Put $c_i=\cos(2\pi a_i\cdot\theta)$ on the $d$-torus with uniform probability measure, and let $e_j$ be the elementary symmetric polynomials in the $c_i$, with $e_0=1$. Orthogonality identifies the expectation with the integral of $e_n/\binom Kn$. On $|\theta|\le 1/(20 R\sqrt n)$ every $c_i\ge1-1/(10n)$, so the integrand is at least $9/10$. We bound its negative part everywhere.

If $|\sum_i c_i|\ge K/2$, change all signs if necessary to suppose $S=\sum_i c_i\ge K/2$, which preserves $e_n$. Newton's identities give

$$
 j e_j = S e_{j-1}+\sum_{k=2}^j (-1)^{k-1} e_{j-k}\sum_i c_i^k.
$$

Inductively $e_j\ge(S/(2j))e_{j-1}>0$ through $j=n$. Indeed all earlier ratios $e_{h-1}/e_h$ are at most $2n/S\le1/8$. The terms after the first have total absolute value at most $K e_{j-1}\sum_{k\ge1}8^{-k}=K e_{j-1}/7<S e_{j-1}/2$.

Otherwise evaluate the generating polynomial at $z=r e^{it}$ with $r=n/(K-n)$. We have

$$
 \frac{|1+c_i z|^2}{(1+r)^2}\le
 1-\frac{2r}{(1+r)^2}(1-c_i\cos t).
$$

Multiplying and taking square roots bounds the normalized modulus by $\exp(-n/4)$, since $Kr/(1+r)^2=n(1-n/K)$ and $|\sum c_i|\le K/2$. Extracting the coefficient of degree $n$ and normalizing costs $(1+r)^K r^{-n}/\binom Kn=O(\sqrt n)$ by Stirling's formula. This proves (12).

### 4.1. Producing the sphere

For large $R$ put $y=c_0\log R$ and take $q$ to be the product of the odd primes up to $y$. A small absolute $c_0$ ensures $1<q\le\sqrt R$ by Chebyshev's estimate. For each odd prime $p$ the number of solutions of

$$
                       x^2+y_1^2+z^2=-1\quad\text{in }\mathbb F_p
$$

is $p^2+p$. Indeed, with $\chi$ the quadratic character, the binary count for target $t$ is $p-\chi(-1)$ for $t\ne0$ and $p+(p-1)\chi(-1)$ for $t=0$. For the former count use $\sum_x\chi(x^2-t)=-1$, obtained by factoring $x^2-w^2=t$. Summing over $z$ gives $p(p-\chi(-1))+p\chi(-1)(1+\chi(-1))$.

By the Chinese remainder theorem and full periods in the integer cube of side $2\lfloor R\rfloor+1$ about zero, the number of triples whose squared length is $-1$ modulo $q$ is

$$
          \gg \frac{R^3}{q}\prod_{2<p\le y}(1+1/p)
                     \gg \frac{R^3\log\log R}{q}.
$$

The product bound follows already from the harmonic sum through $y$ and $\prod_p(1-p^{-2})>0$. There are $O(R^2/q)$ possible levels, so some positive squared length occurs $\gg R\log\log R$ times.

Take $R=\lceil C_1 n/\log\log n\rceil$ for large absolute $C_1$. The sphere gives at least $32n$ lines. Take one point per line and apply (12) with length bound $\sqrt3 R$ when $n$ is even. Some choice has return probability $\gg n^{-9/2}(\log\log n)^3$. Divide by the common length. For odd $n$, start at $n-3$ and add three coplanar unit vectors at angles of $120^\circ$ to one another, rotating the triple to avoid the finitely many used lines. Its sum with random signs vanishes with probability $1/4$. This proves the lower bound in (1).

## 5. Angles on a rational circle

The next observation explains how the field of a circle reduces its contribution. Let $K$ be an imaginary quadratic field of absolute discriminant $q$. A prime is called split if it splits into two distinct prime ideals of $K$. Write $\tau_{\rm s}(u)$ for the number of positive divisors of $u$ supported on split primes, and $\tau(u)$ for the ordinary divisor count.

**Lemma 6.** Suppose that distinct points lie on a circle of positive squared radius $R$ in an oriented Euclidean plane. Assume that all squared pairwise distances are integers, $R$ is rational with reduced numerator dividing the positive integer $u$, and the complex ratios of their radius vectors belong to $K$. Then the number of points is at most $6\tau_{\rm s}(u)$. For every $d\mid u$ with $d<\sqrt q/2$ it is at most

$$
                               2\tau_{\rm s}(u/d).
 \tag{13}
$$

The latter conclusion also holds whenever no nonreal ratio of two of the radius vectors becomes an algebraic integer after multiplication by $d$.

**Proof.** Divide the complex radius vectors by one fixed radius vector, obtaining numbers $\zeta_i$ of absolute value one. At primes of $K$ fixed by conjugation their ideal valuations vanish. Over a split prime $\ell$, fix one of the ideals and normalize its valuation to give $\ell$ value one. If the valuations of $\zeta_i,\zeta_j$ differ by $k>0$ in absolute value, then the two terms on the left in

$$
            \zeta_i/\zeta_j+\zeta_j/\zeta_i
                    =2-\frac{\text{squared distance of }i,j}{R}
$$

have valuations $k,-k$. Their sum has valuation $-k$, so $k\le v_\ell(u)$. The valuations at the conjugate ideal are the negatives of the recorded ones. Thus there are at most $\tau_{\rm s}(u)$ lists. Equal lists give quotients that are units, and an imaginary quadratic field has at most six units.

At each split prime group consecutive integer possibilities into blocks of length $1+v_\ell(d)$. Their number is at most

$$
       \left\lceil\frac{1+v_\ell(u)}{1+v_\ell(d)}\right\rceil
                     \le 1+v_\ell(u/d).
$$

Equal lists of blocks imply that $d\,\zeta_i/\zeta_j$ is integral at every prime. Every nonreal algebraic integer of $K$ has imaginary part of magnitude at least $\sqrt q/2$, by the integral basis of a quadratic field. Thus under the stated size or nonreal-ratio condition the quotient must be $\pm1$, proving (13).

Here and below we use the standard unique factorization of ideals in the full ring of integers. For a rational positive definite binary metric of determinant $D$, and a circle with rational centre and rational squared radius, the ratios for rational points belong to $\mathbb Q(\sqrt{-D})$. Their real parts are inner products divided by $R$, and their imaginary parts are oriented areas divided by $R$. An oriented area is $\sqrt D$ times a rational coordinate determinant.

We use two instances of this observation.

- A section of the ellipsoid $Q_A(z)=m$ at a fixed value of one coordinate has a rational centre by completing the square. In a fixed family of parallel slices the binary determinant $D$ is constant.
- For a rank-three positive semidefinite integral symmetric matrix $A$, work in the three-dimensional Euclidean quotient by its kernel. Let $\Delta$ be a positive principal three-row determinant. The metric in a rational basis has determinant in the square class of $\Delta$. For a fixed **integral** difference $h$ of lifts in (11) with $0<Q_A(h)<4m$, the images of the first endpoints of pairs $z,z-h$ lie on a circle with centre $h/2$ in the quotient and squared radius $m-Q_A(h)/4$. Splitting off $h$ shows that the plane metric has determinant in the square class of $\Delta Q_A(h)$. Thus the field is $\mathbb Q(\sqrt{-\Delta Q_A(h)})$. We can take $u=4m-Q_A(h)$.

In both applications the points are the images of integer lifts and have integral squared pairwise distances in the relevant metric. In the second application the field can change with every $h$. The cases $Q_A(h)=0$ and $Q_A(h)=4m$ give respectively no pair of distinct images and at most one ordered pair for the specified difference.

## 6. Averaging after removing a divisor

We need to use the freedom to choose $d$ separately on each circle. We give a mean bound that also allows local obstructions to the existence of a point.

Let $\mathcal B$ be a product of integer intervals, each of length at least $X^{100}$, in fixed dimension $k$, with $X\ge2$. Let $F$ be a primitive integral polynomial of degree at most two, with $|F|\le X^B$ throughout the box for a fixed $B\ge1$. For a positive integer $a$ put

$$
           r(a)=a^{-k}\#\{z\bmod a:F(z)=0\bmod a\}.
$$

This is multiplicative. Let $\mathcal S$ be any set of primes, and $\tau_{\mathcal S}$ count divisors supported there. Fix $1\le Y\le X$. At any primes in a set $\mathcal P$ disjoint from $\mathcal S$, with $Y<\ell\le X$, forbid arbitrary classes of the input modulo $\ell^2$, of total density $0<\nu_\ell\le\min(1/2,2/\ell)$. Write $E$ for the indicator of avoiding them all. We allow $\mathcal P$ to be empty.

**Lemma 7.** With uniform expectation on $\mathcal B$, taking the integrand as zero where $F=0$, we have

$$
 \begin{aligned}
 &\mathbb E\left[E\,\min_{d\mid |F|,\,d\le Y}
                          \tau_{\mathcal S}(|F|/d)\right]\\
 &\quad\ll_{B,k}
   \prod_{\ell\in\mathcal P}(1-\nu_\ell)
   \prod_{\substack{Y<\ell\le X\\\ell\in\mathcal S}}
            \left(1+\sum_{e\ge1}r(\ell^e)\right).
 \end{aligned}
 \tag{14}
$$

In particular the mean is bounded by a constant for $Y=X$.

### 6.1. Root counts

For every prime,

$$
        r(\ell^e)\le2\ell^{-\lceil e/2\rceil},
          \qquad \sum_{e\ge1} r(\ell^e)\le 2/(\ell-1).
 \tag{15}
$$

If a quadratic coefficient is a unit at $\ell$, a coordinate direction or a sum of two such directions gives a unit square coefficient. Complete it to a unimodular basis and freeze the other coordinates. Over a splitting field of the resulting monic quadratic over $\mathbb Q_\ell$, with valuation normalized by $v(\ell)=1$, the two roots are integral. A solution modulo $\ell^e$ satisfies $v(x-\alpha)\ge e/2$ for at least one root $\alpha$. This is at most one class per root modulo $\ell^{\lceil e/2\rceil}$. Also for uniform $x\in\mathbb Z_\ell$ the event $v(x-\alpha)>j$ lies in at most one class modulo $\ell^{j+1}$ for integer $j\ge0$. Summing these probabilities gives an upper bound $1/(\ell-1)$ on the expected valuation per root. The valuation of the polynomial is integer-valued and its mean is the sum of root densities. This proves (15), including at two. When all quadratic coefficients vanish modulo $\ell$, a unit linear coefficient gives simple lifting and otherwise the constant is a unit.

### 6.2. A sieve bound with an extra modulus

Put $P=\prod_{\ell\in\mathcal P}\ell$. For $a\le X^2$ coprime to $P$ we claim

$$
          \mathbb E[E\,{\bf1}_{a\mid F}]
                    \ll_k r(a)\prod_{\ell\in\mathcal P}(1-\nu_\ell).
 \tag{16}
$$

Here are details of the Selberg upper sieve in this setting. For $d\mid P$ extend the $\nu_\ell$ multiplicatively and put $g(d)=\prod_{\ell\mid d}\frac{\nu_\ell}{1-\nu_\ell}$. Set $W=X^8$. Under weights proportional to $g(d)$ on all divisors of $P$, the expected value of $\log d$ is at most $2\sum_{\ell\le X}(\log\ell)/\ell=2\log X+O(1)$ by Mertens' estimate. Hence

$$
       G=\sum_{\substack{d\mid P\\d\le W}}g(d)
                  \gg\prod_{\ell\in\mathcal P}(1-\nu_\ell)^{-1}.
$$

Let $P_z$ be the product of sieve primes whose forbidden condition occurs at $z$. For weights supported on divisors $d\le W$ of $P$ with $\lambda_1=1$, the square of $\sum_{d\mid P_z}\lambda_d$ majorizes $E$. The main quadratic form is

$$
     \sum_{d,e}\lambda_d\lambda_e\nu([d,e])
        =\sum_{b\mid P} \frac1{g(b)}
                       \left(\sum_{b\mid d}\lambda_d\nu(d)\right)^2 ,
$$

where $[d,e]$ denotes the least common multiple. This follows by expanding $1/\nu((d,e))=\sum_{b\mid(d,e)}1/g(b)$. Use Möbius inversion to set the sum in parentheses to $\mu(b)g(b)/G$ for $b\le W$ and to zero for larger divisors. Then $\lambda_1=1$, the form equals $1/G$, and $|\lambda_d|\le g(d)/\nu(d)\le d$, by summing over multiples of $d$ in the inversion.

By the Chinese remainder theorem the complete-residue proportion for $a\mid F$ and $[d,e]\mid P_z$ is $r(a)\nu([d,e])$. With common modulus $a[d,e]^2\le X^{34}$, the proportion in the box differs by $O_k(r(a)a[d,e]^2 X^{-100})$ by counting representatives in each interval. The total error after inserting the weights is $O_k(r(a)a W^8 X^{-100})$. This is negligible by $\prod(1-\nu_\ell)\gg(\log(2X))^{-2}$, proving (16). In particular with no sieve, divisibility by such an $a$ has probability $O_k(r(a))$.

### 6.3. The two divisor choices

Write $u=|F|>0$. Throughout the following majorizations, list prime factors with multiplicity in increasing order. We first remove as many initial factors as possible subject to product $d\le Y$. We next estimate the divisor count on the remaining allowed primes by divisors of size at most $X$. The two choices have different purposes and we give the weights explicitly.

For $Y\ge2$, if no factor remains or the next prime exceeds $\sqrt Y$, only primes of $\mathcal S$ above $z=\sqrt Y$ need be counted. This is the ordinary case, with weight one. If $Y<2$ just use $z=1,d=1$. In every other case the first unused prime belongs to $(z,y]$ where

$$
              z=Y^{1/(j+1)},\qquad y=Y^{1/j},\qquad j\ge2 .
$$

Thus $y\ge2$, $d>\sqrt Y$, and all primes in $d$ are $\le y$. Write $P^+(u)$ for the largest prime factor, with $P^+(1)=1$. The indicator of this case is bounded by

$$
 e^{-j/32}\sum_{\substack{b\mid u,\ b\le Y\\P^+(b)\le y}} w_\theta(b),
 \qquad
 w_\theta(\ell^h)=\ell^{h\theta}-\ell^{(h-1)\theta},\quad
                 \theta=\frac1{16\log y},
 \tag{17}
$$

where $w_\theta$ is multiplicative. Indeed the sum over the divisors of $d$ alone is $d^\theta>e^{j/32}$. In the ordinary case use just $b=1$.

In each case it suffices to bound the divisor count of the part of $u$ supported on allowed primes, those in $\mathcal S$ above $z$. Let $a_0$ be the longest initial product of the allowed factors of $u$ that is at most $X$. If it includes all such factors or the next one exceeds $\sqrt X$, the divisor count is $O_B(\tau(a_0))$ because at most $2B$ factors remain. Majorize by a constant times the count of all $a\mid u$, $a\le X$ supported on allowed primes.

Otherwise the next allowed prime belongs to $(X^{1/(i+1)},X^{1/i}]$ for $i\ge2$. There are at most $B(i+1)$ remaining factors, and $a_0>\sqrt X$. At least half the divisors of $a_0$ exceed $X^{1/4}$. Fix $K_0>8B\log 2+8$ and $c_0=1/(8K_0)$. For $i\le c_0\log X$, a majorant is

$$
 2^{B(i+1)+1}e^{-K_0 i/4}
      \sum_{\substack{a\mid u,\ a\le X,\ P^+(a)\le X^{1/i}\\
                      \ell\mid a\Rightarrow\ell\ {\rm allowed}}}
                  a^\phi,\qquad \phi=K_0 i/\log X\le1/8.
 \tag{18}
$$

Indeed each divisor in that larger half contributes weight at least $e^{K_0 i/4}$. In the preceding ordinary case for this second choice take $\phi=0$.

The union of cases $i>c_0\log X$ over all choices of allowed primes requires some divisor $a_0$ of $u$ in $(X^{1/2},X]$ with $P^+(a_0)\le e^{1/c_0}$. Before using (17) or the sieve, the probability of this event is at most

$$
        \ll_k X^{-1/16}\prod_{\ell\le e^{1/c_0}}
             \left(1+\sum_{e\ge1}\ell^{e/8}r(\ell^e)\right)
                   \ll_{B,k} X^{-1/16},
$$

by weighting candidate divisors by $a_0^{1/8}$ and using (15). Since pointwise $\tau(u)\ll_B X^{1/32}$ by the elementary divisor bound, their contribution is negligible even compared with the sieve product alone.

### 6.4. Multiplying the estimates

In (17) and (18), $[a,b]\le X^2$ is coprime to $P$ because $a$ uses allowed primes and $b$ only primes up to $Y$. We may apply (16). After extracting the sieve product and the explicit prefactors, extend the nonnegative sums to Euler products. Their factors have the form

$$
       \sum_{h,j'\ge0} \ell^{h\phi}w_\theta(\ell^{j'})
                                      r(\ell^{\max(h,j')}).
$$

Allow $h>0$ only for allowed primes at most $X$, and at most $X^{1/i}$ when $\phi>0$. Allow $j'>0$ only in the weighted case of (17) and for $\ell\le y$. For $\max(h,j')\ge3$ the sum is $O(\ell^{-11/10})$ by (15). Indeed $\theta\le1/(16\log2)<0.091$, so even at exponent four the power is at most $-2+4(1/8+0.091)<-1.13$, and the bounds decrease geometrically in pairs of exponents.

For $\max(h,j')=1,2$ the excess over $j'=0,\phi=0$ is $O_B((\phi+\theta)\log\ell/\ell)$, each tilt counted only on its own support. Here $\ell^\phi\le e^{K_0}$ and $\ell^\theta\le e^{1/16}$ on their supports. The sum of the excesses is $O_B(1)$ by $\sum_{\ell\le x}(\log\ell)/\ell\ll\log(2x)$ and the definitions of the tilts. We can restore any omitted untilted positive terms. Thus only

$$
       \prod_{\substack{z<\ell\le X\\\ell\in\mathcal S}}
                  \left(1+\sum_{e\ge1}r(\ell^e)\right)
$$

remains, up to a bounded factor. Extending the prime range down from $Y$ to $z$ costs $O((1+j)^2)$ in (17) and $O(1)$ in its ordinary case, since (15) bounds each factor by $(1-1/\ell)^{-2}$ and we may use Mertens' product theorem. Both exponential prefactors are summable even with this extra factor. This proves (14).

## 7. Constant loss in rank four

In the rank-four situation of Section 3.3 we prove

$$
                              M\gg N^{5/2}.
 \tag{19}
$$

We must use a prime of full square-root size and replace the subpower bound on individual differences by a bounded average. The difficulty is that the fourth side can be shorter than the prime.

### 7.1. Choosing the collision lattice

Let $k$ be a primitive integer generator of the kernel of $A$, of polynomial height by the cofactor formula. For primes

$$
                        \sqrt N/10\le p\le\sqrt N/5
$$

not dividing $2m$ or the leading three-row principal determinant $\Delta$ of $A$, use the label from the unique case of Section 3.1. Its kernel modulo $p$ is the line generated by $k$. This gives $\gg N^2/p^2$ ordered collisions of distinct points, with differences in

$$
      \Lambda_p=\mathbb Z k+p\mathbb Z^4,\qquad
                        [\mathbb Z^4:\Lambda_p]=p^3 .
$$

Write $H=\operatorname{diag}(l_1,l_2,l_3,l_4)$ and $\Gamma_p=H^{-1}\Lambda_p$. We may choose $p$ so that the shortest nonzero vector in the dual of $\Gamma_p$ has length greater than $N^{1/50}$. Indeed such a short dual vector would be $Hw/p$ with $w\ne0$ integral, $w^\top k=0\bmod p$, and $|w_i|\le N^{13/25}/l_i$. There are at most $N^{33/100+o(1)}$ candidates, since $l_3\ge N^{1/2-o(1)}$ and $l_4\ge N^{1/4-o(1)}$. No candidate satisfies $w^\top k=0$ over the integers. Otherwise the nonzero functional $w^\top$ factors through $T$ and the selected points lie in $O(N^{13/25})$ parallel planes, contradicting the circle bound. Each candidate thus excludes only $O(1)$ primes in this range. The prime number theorem proves the claim.

Choose independent successive-minimum vectors $b_i$ of $\Gamma_p$ with lengths $\lambda_1\le\cdots\le\lambda_4$. Minkowski's second theorem gives

$$
             \prod_i\lambda_i\asymp\det\Gamma_p=p^3/M.
$$

The covector $x\mapsto\det(b_1,b_2,b_3,x)/\det\Gamma_p$ is a nonzero dual element of norm at most $\lambda_1\lambda_2\lambda_3/\det\Gamma_p\ll1/\lambda_4$. Thus $\lambda_4\ll N^{-1/50}$.

The integral columns $H b_i$ form a matrix $B$ with $|\det B|=Jp^3$ for an integer $1\le J\ll1$. The index of their span in $\Lambda_p$ is $J$. Hence each collision difference $h$ can be written $Jh=By$ with integral $y$. The vector $H^{-1}h$ has bounded length. Cramer's rule and the product bound give $|y_i|\ll1/\lambda_i$. The resulting parameter box $\mathcal B$ has size $O(M/p^3)$ and each side has length at least $N^\delta$ for $\delta=1/100$ and large $N$. All entries and lengths are polynomially bounded, also because any nonzero vector of $\Gamma_p$ has length at least $1/l_1$.

### 7.2. Most circle fields have large discriminant

Put $Q'(y)=Q_A(By)$. For genuine differences with $0<Q_A(h)<4m$, the field in Section 5 is $\mathbb Q(\sqrt{-\Delta Q'(y)})$. For $0<\varepsilon<\delta$, at most

$$
                           |\mathcal B| N^{-\delta+\varepsilon+o(1)}
 \tag{20}
$$

of the parameters with $Q'(y)>0$ yield absolute discriminant at most $N^\varepsilon$.

Indeed each discriminant fixes the rational square class of $Q'(y)$ and hence the positive squarefree integer $D$ with $Q'(y)=D w^2$ for an integer $w$. Choose a coordinate $u$ with positive square coefficient and write $Q'=\alpha u^2+\beta u+\gamma$, freezing the other coordinates. The polynomial $\beta^2-4\alpha\gamma$ in the other coordinates is nonzero, since otherwise $Q'$ would have rank one. Its zero set costs $O(|\mathcal B|N^{-\delta})$ by the polynomial bound in Section 3. Elsewhere

$$
              (2\alpha u+\beta)^2-4\alpha D w^2
                                      =\beta^2-4\alpha\gamma\ne0 .
$$

For each $D$ there are at most $N^{o(1)}$ solutions for $u,w$. Both linear factors on the left belong to a common bounded-rank progression in $\mathbb C$ with polynomial side lengths, so [3] applies to the nonzero product. The two factors determine $u,w$. Summing over the possible discriminants proves (20).

For an alternative verification of this last uniformity, write $x=2\alpha u+\beta$ and $b=\beta^2-4\alpha\gamma\ne0$. If $\alpha D$ is a square, count integer factorizations of $b$. Otherwise the principal ideal of $x+2w\sqrt{\alpha D}$ divides $(b)$ in the full ring of integers of the real quadratic field. It has at most $\tau(|b|)^2$ choices, including at ramified primes since $2e+1\le(e+1)^2$. Both embeddings have absolute value between $N^{-C}$ and $N^C$ for a fixed $C$ by the height bounds and the nonzero integral norm. Generators of the same ideal with the same norm differ by a norm-one unit. If its absolute value in the first embedding is $t>1$, its integral trace gives $t+1/t\ge3$. Thus there are only $O(\log N)$ choices of such a generator, including signs.

### 7.3. Averaging the multiplicities

Consider $F_0(y)=4J^2m-Q'(y)$. Its content $C_0$ is bounded. Indeed the gcd of the quadratic coefficients divides $2(\det B)^2$ by multiplying the associated matrix on both sides by adjugate matrices and using primitivity of $A$. The prime $p$ cannot divide the constant term for large $N$. Thus $C_0\mid2J^2$. Put $F=F_0/C_0$.

Use $\varepsilon=\delta/2$ in (20). The exceptional parameters cost $o(|\mathcal B|)$ by the pointwise divisor bound or (6). Outside them take $Y=X=N^{\delta/200}$, so each interval has length at least $X^{100}$ and $X$ is smaller than half the square root of the field discriminant. We only count pairs for integral differences. The positive integer $4m-Q_A(h)$ divides $F_0(y)$ in the range in question. Lemma 6 with $u=|F_0(y)|$ bounds the number of pairs by

$$
                  2\tau(C_0)\min_{d\mid |F(y)|,\,d\le X}
                                      \tau(|F(y)|/d).
$$

Here we allow all primes in the final count, since the fields vary. Lemma 7 with no sieve gives a bounded mean. Antipodal pairs cost at most one per parameter. It follows that

$$
                   N^2/p^2\ll|\mathcal B|\ll M/p^3 ,
$$

proving (19). In particular (5) in rank four gives $\rho(V)\ll n^{-9/2}$ without any logarithm.

## 8. Parallel slices and a single character

In rank three the circle field stays fixed as the displacement of the plane changes. Write $\chi$ for its primitive quadratic character of conductor $q$. We first give an unconditional estimate uniform in this character.

### 8.1. Split primes beyond the conductor

For real $Z\ge H\ge q$ we have

$$
       \prod_{\substack{H<\ell\le Z\\\chi(\ell)=1}}
                  (1-\ell^{-1})^{-2}\ll \frac{\log(2Z)}{\log(2H)} .
 \tag{21}
$$

Products and sums with variable $\ell$ in this section are over primes. Let $b(n)=\sum_{d\mid n}\chi(d)\ge0$ and put

$$
        P(x)=\prod_{\ell\le x}(1-1/\ell)^{-1}
                                   (1-\chi(\ell)/\ell)^{-1}.
$$

This is the sum of $b(n)/n$ over all integers with prime factors at most $x$. By periodicity $|\sum_{d\le y}\chi(d)|\le q$. The hyperbola method gives, for $x\ge q$,

$$
          \sum_{n\le x} b(n)=xL(1,\chi)+O(\sqrt{xq}).
$$

Indeed sum first over $d\le\sqrt{xq}$ in $n=ad$, approximating the count of $a$ by $x/d$ and extending the character series by partial summation. For the rest, sum over $a\le\sqrt{x/q}$, with cost $O(q)$ per $a$.

Partial summation on $[H^3,H^6]$ gives $L(1,\chi)\log H\ll 1+P(H^6)\ll P(H)$, since over a fixed power range the extra factors are bounded by Mertens' theorem. Splitting at $H$ and applying the same estimate above it yields

$$
      \sum_{n\le x} b(n)/n\ll P(H)(1+\log x/\log H)
                    \qquad (x\ge H).
$$

Finally $P(Z)\ll\sum_{n\le Z^{C_0}} b(n)/n$ for an absolute $C_0$. Under the probability weights proportional to $b(n)/n$ on integers with prime factors at most $Z$, the expected $\log n$ is $O(\sum_{\ell\le Z}(\log\ell)/\ell)=O(\log Z)$ by the local geometric series. Use Markov's inequality. Since the product in (21) is at most $P(Z)/P(H)$, this proves (21). Taking logarithms and using the ordinary Mertens product also gives

$$
                        \sum_{H<\ell\le Z}\chi(\ell)/\ell\le C .
 \tag{22}
$$

In particular no zero-free region uniform in the conductor is being assumed here.

### 8.2. Which circles can occur?

Let $A$ now be an integral positive definite ternary matrix, $\Delta=\det A$. Suppose $z=z_0+B y$ with $z_0\in\mathbb Z^3$, $B$ an integral basis matrix of a sublattice of index $V=|\det B|$. Write $(B^{-1}z_0)_3=a/V$ and let $D$ be the leading binary determinant of $B^\top A B$. At fixed $t=y_3$, completing the square in the first two coordinates gives squared radius

$$
       R_t=m-\Delta (Vt+a)^2/D,\qquad
       f(t)=Dm-\Delta(Vt+a)^2 .
 \tag{23}
$$

Indeed the full determinant after the change of variables is $V^2\Delta$. Let $h$ be the content of $f$, $g=(D,\Delta)$, $H_0=h/g$ and $F=f/h$. Since $g\mid h$ and $g\mid D$, the reduced numerator of positive $R_t$ divides $H_0 |F(t)|$. The field is $\mathbb Q(\sqrt{-D})$.

Take an interval of $T_0$ consecutive integer values of $t$ with all data and all values of $f$ bounded by $T_0^{O(1)}$ in absolute value. Put $X=T_0^{1/100}$ and take $T_0$ sufficiently large. We may count only a chosen subset of the slices. Assume that for some $1\le Y\le X$ with $\log(2q)\ll\log(2Y)$, each positive-radius slice being counted has at most

$$
            6\tau(H_0)\min_{d\mid |F(t)|,\,d\le Y}
                                   \tau_{\rm s}(|F(t)|/d)
 \tag{24}
$$

points. The choice $Y=\max(1,\min(X,q^{1/4}/2))$ always works by Lemma 6, since $q$ is polynomially bounded and the unit count covers $d=1$. Larger $Y$ will matter in Section 10.

With no local restrictions imposed, Lemma 7 bounds the mean over the interval, after division by $6\tau(H_0)$, by a constant times

$$
           \prod_{\substack{Y<\ell\le X\\\chi(\ell)=1}}
                                  (1-1/\ell)^{-2}
            \ll \frac{\log(2X)}{\log(2Y)} .
 \tag{25}
$$

For the last step use Mertens up to $q$ when $Y<q$, at bounded cost since $\log(2q)\ll\log(2Y)$, and (21) thereafter. Zero radii cost at most two points in all.

For the conditional improvement put

$$
             Z_0=\max(q,Y,(\log X)^6).
$$

Call a prime good if it does not divide $2D m\Delta V$. At every good prime let $\psi(\ell)$ be the Legendre symbol of $Dm\Delta$. The polynomial $F$ has $1+\psi(\ell)$ simple roots modulo $\ell$. When $\chi(\ell)=-1$, a slice with an integer point cannot have $v_\ell(F(t))=1$. Indeed one can complete the square over $\mathbb Z_\ell$ in the first two coordinates, since $\ell\nmid D$. The resulting binary form is anisotropic modulo $\ell$, because $-D$ is a nonsquare. A value divisible by $\ell$ requires both translated coordinates divisible by $\ell$, so the value is divisible by $\ell^2$. That value is $h F(t)/D$ with $h/D$ a unit at $\ell$.

At good inert primes $Z_0<\ell\le X$ we may therefore exclude all classes with valuation one. The density excluded modulo $\ell^2$ is $(1+\psi(\ell))(\ell-1)/\ell^2$ by simple lifting. Omit the primes of zero density. These conditions are disjoint in prime support from the divisors in (24).

### 8.3. The prime sum that remains

Apply Lemma 7 with these exclusions. Up to $Z_0$, the split primes cost $O(\log(2Z_0)/\log(2Y))$ by (25). At a good prime above $Z_0$ up to $X$, the logarithm of the local factor in (14) is

$$
                    \frac{\chi(\ell)(1+\psi(\ell))}{\ell}
                               +O(\ell^{-2}).
$$

For a split prime use $r(\ell^e)=(1+\psi(\ell))/\ell^e$. For an inert prime use the excluded density. Bad primes above $Z_0$ have total reciprocal sum $O((\log X)/Z_0)=O(1)$ by the polynomial height bound. By the identity

$$
       \chi(\ell)\psi(\ell)=\left(\frac{-m\Delta}{\ell}\right)
                          =\xi(\ell)
                      \qquad(\ell\ \text{good}),
 \tag{26}
$$

only two characters are involved. Here $\xi$ is the primitive character of $\mathbb Q(\sqrt{-m\Delta})$. It is nonprincipal even when $m\Delta$ is a square, and is independent of the choice of sublattice and slicing direction.

We may drop the sum of $\chi(\ell)/\ell$ for an upper bound by (22). Thus the **unconditional** mean number of points on positive-radius slices, taking excluded slices as zero, is at most

$$
    \ll \tau(H_0)\frac{\log(2Z_0)}{\log(2Y)}
             \exp\left(\sum_{Z_0<\ell\le X}\frac{\xi(\ell)}{\ell}\right).
 \tag{27}
$$

An empty sum is zero. Under the hypothesis of (2) the sum in (27) is $O(1)$ in absolute value. Indeed for conductor $q_0$ Montgomery and Vaughan [4] give, in Theorem 13.7, formula (13.21), $\sum_{\ell\le u}\xi(\ell)\ll\sqrt u\log(q_0 u)$. Partial summation gives $O((\log X)/\sqrt{Z_0})$ when $Z_0<X$, since $q_0\le X^{O(1)}$. This is the only conditional input in the paper.

Consequently, using (25) unconditionally and (27) in the conditional case, the count on all chosen slices including zero radii is

$$
                \ll \tau(H_0) T_0
                       \left(1+\frac{L(T_0)}{\log(2Y)}\right),
 \tag{28}
$$

where $L$ is as in Theorem 2. The constants depend only on the fixed height and logarithm comparison bounds.

## 9. A uniform count on ternary ellipsoids

**Proposition 8.** Let $A$ be a primitive positive definite integral symmetric ternary matrix, $m$ a positive integer, and $\mathcal B$ the centred integer box with side lengths $l_i$ and size $M$ as in Section 2. Assume the entries of $A$ and $m$ are bounded by a fixed power of $M$. Write

$$
 \begin{gathered}
       \Delta=\det A,\quad S=(m,\Delta),\quad
       s=\gcd\{\text{all two-row minors of }A\},\\
       W=\max(s,S),\qquad U=M^{1/3}.
 \end{gathered}
$$

With $L$ as in Theorem 2, the number of solutions in the box satisfies

$$
      N_A=\#\{z\in\mathcal B:Q_A(z)=m\}
        \ll U L(M) W^{-1/16}+M^{1/10+o(1)}.
 \tag{29}
$$

In particular $N_A\ll U L(M)$. All vectors counted here are integer vectors.

### 9.1. A cover by lattice cosets

The solutions are covered by at most $\tau(W)^{O(1)}$ cosets of sublattices of indices $V$ satisfying

$$
                           V\gg W^{1/4},\qquad V\mid W .
 \tag{30}
$$

To prove this write the Smith normal form $P A Q=\operatorname{diag}(1,s,t_0)$ with $P,Q$ unimodular, $s\mid t_0$ and $s t_0=\Delta$. In $Q^\top A Q$ the last column and row vanish modulo $t_0$, and the last two columns and rows vanish modulo $s$.

If $W=s>S$, reduction modulo $s$ leaves $\alpha x_1^2\equiv m\bmod s$ in the new coordinates. Here $\alpha$ is a unit modulo $s$ by primitivity. At a prime power $\ell^e\parallel s$, fix one root $r$, if any. Each solution lies in one of the two classes $\pm r$ modulo $\ell^{\lceil e/2\rceil}$ by factoring a difference of squares. Combining these choices proves (30) in this case.

If $W=S$, reduce modulo $b=(t_0,S)\ge\sqrt S$, the inequality following prime by prime. This leaves a binary homogeneous quadratic congruence with right side zero. At every prime of $b$ some entry of the leading binary block is a unit by primitivity. At two the polynomial coefficients may contain an extra factor two because of the cross term. Divide it out if necessary, reducing that exponent by one.

For clarity, a primitive binary quadratic congruence modulo $\ell^k$, $k\ge1$, is covered by $O(k+1)$ sublattices of index $\ell^{\lceil k/2\rceil}$. Let $r$ be the smaller valuation of the two coordinates. If $2r\ge k$, use the condition that the first coordinate vanishes modulo $\ell^{\lceil k/2\rceil}$. Otherwise divide both coordinates by $\ell^r$ and take a ratio with a unit denominator in either order. This solves a primitive polynomial of degree at most two modulo $\ell^{k-2r}$. The argument of (15) confines the ratio to at most two classes modulo $\ell^{\lceil(k-2r)/2\rceil}$. Each one gives a linear congruence on the original coordinates with a unit coefficient modulo $\ell^{\lceil k/2\rceil}$. Use the full lattice for $k=0$. Combining by the Chinese remainder theorem gives (30), including the bounded loss at two. If $W=1$, take the whole lattice.

### 9.2. Finding short slicing coordinates

Fix one such coset with a solution $z_0$ in the box, and denote its lattice by $\Lambda$. Choose a nonzero primitive vector $u$ in the dual lattice with

$$
                    \sum_{i=1}^3 l_i |u_i|\ll (M/V)^{1/3}.
$$

This follows from Minkowski's first theorem after rescaling the dual, whose unscaled determinant is $1/V$. Primitivity is relative to the dual. There is a basis matrix $B$ of $\Lambda$ of polynomial height with $u^\top B=(0,0,1)$. Indeed a Hermite basis has entries $O(V)$, the evaluations of $u$ on it give a primitive integer row of polynomial height, and two extended Euclidean reductions bring it to the required row with polynomial coefficients.

Write $z=z_0+B y$. Then $t=y_3=u^\top(z-z_0)$ lies in an interval of $T_0\ll 1+U V^{-1/3}$ integers. We may use (23). For the content factor in that equation we have

$$
               H_0=\frac{h}{(D,\Delta)}\ \mid\ V^2 S .
 \tag{31}
$$

Indeed $h$ divides both $\Delta V^2$ and $V^2 f(0)$, so divides $V^2(\Delta,Dm)$. The quotient $(\Delta,Dm)/(\Delta,D)$ divides $S$. Thus $\tau(H_0)\ll_\varepsilon W^\varepsilon$ for any $\varepsilon>0$, using $V\mid W$ and $S\le W$.

If $T_0\ge M^{1/10}$, all the polynomial height conditions in Section 8 hold as powers of $T_0$. Using the default choice of $Y$ in (24), the coset costs $O_\varepsilon(W^\varepsilon U V^{-1/3}L(M))$ by (28). In shorter intervals use the pointwise bound of Lemma 6 and $\tau(u)=u^{o(1)}$ on polynomial-sized integers, giving $M^{1/10+o(1)}$ in total over these cosets, including the possible zero radii. The number of cosets is $W^{o(1)}$ for large $W$, and $V^{-1/3}\ll W^{-1/12}$. Absorbing the divisor losses proves (29).

### 9.3. Completing Theorem 1

For $\rho(V)\ge n^{-9/2}$, Sections 2 and 3 leave only ranks three and four. In rank four, (19) and (5) give $\rho(V)\ll n^{-9/2}$. In rank three, (11) and Proposition 8 give

$$
            n\ll N\ll M^{1/3}L(n),\qquad
                    M\ll \rho(V)^{-1}n^{-3/2}.
$$

Hence $\rho(V)\ll n^{-9/2} L(n)^3$. Together with Section 4 this proves Theorem 1.

### 9.4. An unconditional version with a prime sum

One can also state the input needed in (2) without referring to zeros. For a negative fundamental discriminant $D$ put $Q=|D|$ and let $\chi_D$ be its primitive quadratic character. Define

$$
    \mathcal E(R)=
     \max_{\substack{Q\le R\\\max(2,\log Q)\le y\le Q}}
                 \exp\left(\sum_{y<\ell\le Q}\frac{\chi_D(\ell)}{\ell}\right),
$$

where the maximum ranges over these discriminants and real thresholds $y$. For some absolute $C$ we have

$$
                \rho_n\ll n^{-9/2}
                   \left((\log\log n)\,\mathcal E(n^C)\right)^3 .
$$

Indeed all characters $\xi$ in (27) for the long intervals of Section 9.2 have the same conductor $Q\le n^C$, and $Q\le X^{O(1)}$. Thus $Z_0\ge\log Q$ for large $n$. If $Z_0\ge Q$, (22) applied to $\xi$ suffices. If $Z_0<Q$ and $Q<X$, apply (22) on the excess interval above $Q$. If $X\le Q$, the absolute sum over primes between $X$ and $Q$ with weights $1/\ell$ is bounded by Mertens' theorem. This bounds the exponential in (27) by $O(\mathcal E(n^C))$ in every case. The factor $\log(2Z_0)/\log(2Y)$ is $O(\log\log n)$ with the default $Y$, and the proof of (29) and Section 9.3 applies with this common upper bound for all long intervals. Short intervals and ranks other than three were already handled without it.

Thus a uniform upper bound for these truncated prime sums would suffice. We make no claim that such a bound is necessary.

## 10. Why the form must come from a finite list

Suppose (3) holds. Use $a$ for its threshold constant. Since $L(n)$ tends to infinity, Section 7 excludes rank four. In rank three (5) gives $U\ll_a n/L(n)$ and Proposition 8 gives the reverse bound. The refined estimate (29) now forces $W=O_a(1)$. In particular both $(m,\Delta)$ and the gcd $s$ of the two-row minors are bounded.

The shortest side has $l_3\ge N^{1-o(1)}$ by (6). With no lattice change, (28) along that coordinate has bounded content cost by (31) and gives $N\ll_a l_3 L(n)$. Thus all three side lengths are comparable to $U$ since their product is $U^3$. We will bound the coefficients by trying a fixed number of other slicing directions. The difficulty is that a large binary determinant may have a very small squarefree part.

### 10.1. A choice of direction

Write $C=\operatorname{adj} A$, $J=\max_i C_{ii}$. Since $C$ is positive definite, $|C_{ij}|\le J$. It suffices to bound $J$, since $\operatorname{adj} C=\Delta A$. Suppose $J$ large in terms of $a$. Among the sixteen rows $w_i=(1,i,i^2)$, $1\le i\le16$, one satisfies

$$
          D=w_i C w_i^\top\asymp J,\qquad (D,\Delta)\le J^{1/4}.
 \tag{32}
$$

Indeed at most two of the values $D_i=w_i C w_i^\top$ are below a sufficiently small absolute multiple of $J$. Otherwise take the matrix $P$ of three such rows. By positivity every entry of $PCP^\top$ is small, contradicting the definition of $J$ on applying the inverse of $P$. These Vandermonde inverses form a fixed finite list.

Every two-row minor of $C$ is divisible by $\Delta$, and the same holds for $PCP^\top$. If $\ell^e\mid\Delta$ and $\ell^e$ divides the three diagonal entries of the latter matrix, its off-diagonal entries are divisible by $\ell^{\lceil e/2\rceil}$ by the principal minors. Multiplication by the adjugate of $P$ and its transpose implies

$$
                         \ell^{\lceil e/2\rceil}\mid s(\det P)^2.
$$

At each prime choose the three rows giving the highest valuations of $(D_i,\Delta)$. The first two valuations are at most $v_\ell(\Delta)$ each, and the others at most $2v_\ell(s)+4v_\ell(D_*)$, where $D_*$ is the fixed product of absolute determinants over all triples. Thus

$$
                  \prod_i(D_i,\Delta)\ll_a\Delta^2=\det C\le J^3 .
$$

If all fourteen or more size-admissible rows failed the gcd condition, the product would exceed $J^{14/4}$. This proves (32).

### 10.2. More separation than the field alone gives

Take a fixed unimodular completion of the chosen row to obtain the last coordinate $t=w_i z$ and write $z=B y$, where $w_i B=(0,0,1)$. The leading binary determinant of $B^\top A B$ is exactly $D$ by the adjugate identity. Here $|t|\ll_a U$. Put $f=Dm-\Delta t^2$ and consider slices with $f>0$.

In binary coordinates the circle centre $c_t$ has denominators dividing $D$ by completing the square. Hence for two integer sites $x,y$ in the slice,

$$
       \det(x-c_t,y-c_t)=\det(x,y)+\det(c_t,x-y)\in D^{-1}\mathbb Z .
$$

Consequently their complex radius ratio $\zeta$ satisfies

$$
                        \operatorname{Im}\zeta=\sqrt D\,b/f
                        \quad\text{for some } b\in\mathbb Z .
$$

Write $D=D_0h_0^2$ with $D_0$ squarefree. If $d\zeta$ is a nonreal algebraic integer for some positive integer $d$, its imaginary part lies in $(\sqrt{D_0}/2)\mathbb Z$. Thus $f\mid2 h_0db$ with $b\ne0$, whence

$$
 \begin{aligned}
 d&\ge|\operatorname{Im}(d\zeta)|\ge\sqrt D/(f,2h_0),\\
 (f,2h_0)&\le 2(f,D)\le 2(D,\Delta)(D,t)^2.
 \end{aligned}
 \tag{33}
$$

When $(D,t)\le J^{1/16}$, (32) and (33) give $d\gg J^{1/8}$. In Lemma 6 we can therefore use every divisor up to $Y=\min(X,J^{1/16})$. This uses the actual binary lattice even when the field discriminant is small.

Apply (28) over an interval of length $T_0\asymp_a U$ with $X=T_0^{1/100}$, counting just these slices. We have $q\le4D\ll J$, and $J$ is polynomially bounded in $U$, so $\log(2q)\ll\log(2Y)$ and $\log(2Y)\gg\log(2J)$. The outcome, with bounded content cost, is

$$
                     \ll_a U\left(1+\frac{L(U)}{\log(2J)}\right).
 \tag{34}
$$

### 10.3. Exceptional slices and the level

For the other slices sum over divisors $e\mid D$ with $e>J^{1/16}$ and $e\mid t$. If $e\le U^{1/2}$, substitute $t=e t'$ in (23), equivalently multiplying the third column of $B$ by $e$. The binary determinant is unchanged. The divisibility argument proving (31) gives $H_0\mid e^2 S$ for the new index $e$, with $S$ bounded in this section. Using the default choice in (24), we obtain from (28) a contribution

$$
                         \ll_a (U/e)\tau(e^2)L(U)
$$

for this $e$. The shorter interval still has length at least a constant times $U^{1/2}$ and all height conditions remain polynomial. There are $\tau(D)=J^{o(1)}$ choices and $\tau(e^2)\le J^{o(1)}$. For $e>U^{1/2}$ there are only $U^{1/2+o(1)}$ points in total by the pointwise divisor bound. These estimates include $t=0$, and zero radii contribute at most two additional points. With (34) we obtain

$$
        N\ll_a U\left(1+\frac{L(U)}{\log(2J)}\right)
                  + U L(U) J^{-1/16+o(1)}+U^{1/2+o(1)} .
$$

Since $N\gg_a U L(U)$, the parameter $J$ is bounded in terms of $a$. This proves that $A$ belongs to a finite list. Its eigenvalues are bounded above and away from zero in terms of $a$, so $m\ll_a U^2$. Conversely apply Proposition 8 in a cube of side $O_a(\sqrt m)$ containing all representations. It gives $N\ll_a\sqrt m\, L(m)$, forcing $m\asymp_a U^2$. By (11) the linear map on our rank-three box is $T=O A^{1/2}/\sqrt m$ for an orthogonal $O$. Thus at least $n/2$ vectors already have (4).

## 11. From half the vectors to all but boundedly many

We use a short concentration fact for abelian groups. If a signed sum of $u_i$ in such a group has an atom of mass at least $\delta>0$, there is a positive integer $b=O_\delta(1)$ such that $b u_i=0$ for all but $O_\delta(1)$ indices.

To see this work in the abstract subgroup generated by the finite list, regardless of any ambient topology. A random character $\chi$ is obtained by independent uniform phases on free generators and independent uniform roots of unity of the appropriate orders on finite cyclic factors. Thus $\mathbb E\chi(u)={\bf1}_{u=0}$. Orthogonality at the atom gives

$$
                 \delta\le\mathbb E_\chi\prod_i|\operatorname{Re}\chi(u_i)|.
$$

Put $k=2\lceil\delta^{-2}\rceil$. If $k$ indices have order greater than $k$, allowing infinite order, retain just those factors. By Hölder the expectation is at most $2^{-k}\binom{k}{k/2}$. Indeed each individual $k$th moment equals that number, since the constant term is the only surviving term in the binomial expansion. For $k=2h$ the bound is $\prod_{j=1}^h(1-1/(2j))\le(h+1)^{-1/2}<\delta$. This contradiction proves the claim with $b=\operatorname{lcm}(1,\ldots,k)$.

Apply the claim in $\mathbb R^3/\Gamma$ with $\Gamma=O A^{1/2}\mathbb Z^3/\sqrt m$. Let $S_0$ be the sum on the at least $n/2$ selected vectors of Section 10 and $S_1$ the independent remaining sum. At any target $x$,

$$
      \Pr(S_0+S_1=x)
                 \le \sup_y\Pr(S_0=y)\Pr(S_1+\Gamma=x+\Gamma).
$$

Theorem 1 bounds the first factor by $O(n^{-9/2}L(n)^3)$. At a largest atom, (3) therefore gives a positive lower bound depending only on $a$ for the second factor. All but $O_a(1)$ of the remaining vectors belong to $\Gamma/b$ for one bounded $b$. Replacing $m$ by $b^2m$ gives (4) on the enlarged set, with the required common rotation and level size. This proves Theorem 2.

**Proof of Corollary 3.** From the first condition take systems satisfying (3) along a sequence and use Theorem 2. A single matrix occurs infinitely often. Its levels go to infinity and have $\gg n\gg_a\sqrt m\log m$ representations. Conversely suppose the third condition holds. Choose one representative in each antipodal pair at level $m$ and take an even $n\asymp r_A(m)$ small enough to use Lemma 5. The integer vectors have length $O_A(\sqrt m)$. Their normalized images under $A^{1/2}/\sqrt m$ have distinct lines and preserve return to zero. Since $\log n\ll_A\log m$ by the containing box, (12) gives a return probability $\gg_A (nm)^{-3/2}\gg_A n^{-9/2}(\log n)^3$. This proves the second condition, which implies the first.

## 12. Scope and verification

The unresolved part of (1) is the order between the two logarithmic factors. The estimates in Sections 2 and 3 do not use any estimate for Dirichlet characters. Formula (27) specifies where cancellation is useful for the stronger bound. Nothing in the proof gives the two general sumset or incidence conjectures of [1].

The accompanying Lean 4.19.0 sources check the finite rank-four argument in Sections 3.1 and 3.2. In the notation there, assume an odd prime $p$, $p\le L_i$ for $i=1,2,3$, $N\ge16p^2$, and an upper bound $D_0$ on the number of ordered representations of each nonzero difference in $Z$. Given the respective matrix hypotheses over the finite field, the two results in the namespace `WalkRankFour604` are `walk_rank_four_caseI_collision604` and `walk_rank_four_caseII_collision604`. Each concludes

$$
                              pN^2\le864 D_0 M.
$$

The stronger size conditions on the three half-lengths hold for the prime in Section 3.2 for large $N$. The constant is the product of the factor $16$ in the lower count of collisions and the factor $54$ in the difference bound. Indeed with the fourth difference fixed, each leading difference lies in a residue class with at most $1+4L_i/p\le 3l_i/p$ possibilities. There are fewer than $2l_4$ fourth differences.

The formal results take the finite-field equations and the multiplicity bound as inputs. In particular the real-to-rational passage, choice of a prime, external inverse and circle estimates, analytic estimates and full asymptotic theorems are mathematical arguments in the text. Instructions for a fresh build and axiom checks accompany the sources. The checks are supplementary and the proof uses no computational hypothesis.

**Research process.** Alswek directed and organized the research. OpenAI Codex developed the arguments, carried out the mathematical and computational checks, wrote the proof code and prepared the manuscript.

## References

[1] Simão Herdade and Van Vu. [Random walks with different directions](https://doi.org/10.1007/s00440-015-0635-7). Probability Theory and Related Fields 164 (2016), 1071–1078. See the [author version, Sections 2 and 4](https://arxiv.org/pdf/1409.7991#page=7) for the numbering used here.

[2] Hoi Nguyen and Van Vu. [Optimal inverse Littlewood–Offord theorems](https://doi.org/10.1016/j.aim.2011.01.005). Advances in Mathematics 226 (2011), 5298–5319. See [Theorems 2.1 and 2.4, including the torsion-free extension](https://arxiv.org/pdf/1004.3967#page=7).

[3] Mei-Chu Chang. [Factorization in generalized arithmetic progressions and application to the Erdős–Szemerédi sum-product problems](https://doi.org/10.1007/s00039-003-0428-5). Geometric and Functional Analysis 13 (2003), 720–736. See [Proposition 3 and Remark 1, p. 4 of the author version](https://math.ucr.edu/~mcc/paper/110%20Factor.pdf#page=4), and Theorem 2.2 and Corollary 2.3 in [1].

[4] Hugh L. Montgomery and Robert C. Vaughan. [Multiplicative Number Theory I. Classical Theory, Chapter 13](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf#page=7). Cambridge Studies in Advanced Mathematics 97, Cambridge University Press, 2007. Theorem 13.7, formula (13.21).
