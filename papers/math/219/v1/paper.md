# Minimum multiple blocking sets in planes of prime-square order and color loss on lines

## 1. Results

A $t$-fold blocking set in $\mathrm{PG}(2,q)$ is a set of points meeting each line at least $t$ times. Write $\tau_t(q)$ for its minimum size. The minimum is taken over simple sets. We use auxiliary integer weights in Section 6. A Baer subplane in order $s^2$ is a projective copy of $\mathrm{PG}(2,s)$ over the subfield. A Baer subline is defined similarly, and a Baer subpencil is its dual.

**Theorem 1.** Let $p$ be prime, $q=p^2$, and $t\ge 3$ an integer. If $p\ge t^2-t+1$, then

$$
                    \tau_t(q)=t(q+p+1).
$$

Every minimum set meets every line in either $t$ or $t+p$ points. If $p>t^2-t+1$, the minimum sets are precisely the unions of $t$ pairwise disjoint Baer subplanes.

The distinction between the weak and strict inequalities comes from a fixed-point count. For a hypothetical smaller set, a local polynomial has degree parameter at most $t-1$ but may have repeated roots. For a minimum set the degree parameter can reach $t$, but all roots are simple. In the strict range this gives a Baer subpencil at every selected point and a Baer subline on every long line. The main geometric step extracts a subplane without assuming consistency between the local choices.

For a coloring, define the loss on a set of points as its size minus the number of colors seen there. Thus loss at least two on a line allows a triple or two disjoint pairs.

**Theorem 2.** Suppose either

* $q=p^2$, $p$ prime, $t\ge3$ and $p\ge t^2-t+1$, or
* $q=s^2$, $s$ a prime power at least 5, and $t=2$.

Among colorings with loss at least $t-1$ on every line, the maximum number of colors is

$$
             q^2+q+2-t(q+\sqrt q+1).
$$

Equality requires one minimum $t$-fold blocking set in one color and fresh singleton colors on its complement. The same conclusions hold if each line is required to contain $t$ points of one color.

For example, at order 49 the maximum is 2,338 colors for loss at least one and 2,281 for loss at least two. At order 169 the loss-three maximum is 28,000. Theorem 1 gives a size of 171 for triple blocking in order 49 and 732 for fourfold blocking in order 169. Both of those size examples are on the boundary where we leave decomposition open. For triple blocking in order 121 we obtain both the minimum 399 and its decomposition.

We also classify regular deletions from the incidence graph in the strict range, with a dichotomy on the boundary (Theorem 6). The regularity condition concerns the vertices left in the graph. The proof has to handle selected lines containing every point and selected points with every incident line selected.

### Context

Blokhuis, Storme and Szőnyi [1] developed the lacunary-polynomial method for multiple blocking and Baer subplanes. In prime-square order their Theorem 1.1(3) covers $t<\sqrt p/2$ with an additional size condition satisfied at the candidate minimum. We extend the **range for the minimum and its structure** relative to that theorem. In particular the strict hypothesis in Theorem 1 allows $t$ up to order $\sqrt p$ with leading constant one. We do not seek the classification of all small sets above the minimum treated in [1]. The square-order construction and the earlier ranges are also discussed in [2]. For fixed $t$ and sufficiently large square order, the central minimum question was already settled. See the discussion of even extension degree following Conjecture 1.1 of [3]. We do not address its general odd-degree case.

For triples, Ball [4, Theorem 3.4] already obtains the sharp size for odd squares greater than 121. For orders 49 and 121 the lower bound in that theorem is $3q+2\sqrt q+3$, giving 164 and 388, respectively. These comparisons are with the specified results. For doubles we use the classical sharp lower bound of Ball and Blokhuis [5, Theorem 3.1(1)]. We use the intersection congruence of Ferret, Storme, Sziklai and Weiner [6, Theorem 4.2].

The double case of Theorem 2 is the upper chromatic number problem. Bacsó, Héger and Szőnyi [7] obtained the minimum-blocker formula for large square orders, recorded for $q>256$ in [8, Result 1.5]. The connection between large color classes, essential points and monochromatic pairs is central to [7,8]. Our coloring proof uses a zero-sum weighting on a minimal blocker and counts only lines on which the full retained set has exactly $t$ points. This works even for the loss rule allowing several smaller repetitions.

Gács, Héger and Weiner [9, Theorem 2.4] classify $t$-good structures, equivalently the regular deletions just mentioned, in prime-square order for $t<\sqrt p/2$. We use their preparatory results on complete points and lines. A variance bound and two dual counts of weighted excess replace the use of a structural theorem for small weighted blockers. The classification in Section 6 applies to all sizes in the strict range.

For the planar intersection congruence see also Blokhuis, Lovász, Storme and Szőnyi [10, Theorem 3.1]. The pencil counts and derivative argument have precedents in their Lemmas 2.3 and 2.4. We combine a Frobenius fixed-point bound with a global count of repeated excess. At equality, the geometric extraction in Lemma 5 uses both sides of the incidence relation to obtain many coincident projections at once.

## 2. Pencils and their distinct roots

Put $v=q^2+q+1$. There are $v$ lines, $q+1$ through each point. Any two distinct points are on exactly one line. We first recall the construction and give the local polynomial argument in the notation needed below.

**Construction.** For $q=s^2$ view $\mathbb{F}_{s^6}$ as a three-dimensional space over $\mathbb{F}_{s^2}$. The projective points represented by $\mathbb{F}_{s^3}^*$ form a Baer subplane. Indeed an element generating $\mathbb{F}_{s^3}$ over $\mathbb{F}_s$ still has degree three over $\mathbb{F}_{s^2}$. Its first three powers starting at the zeroth give a common basis over the respective fields. The subfield intersection is $\mathbb{F}_s$, so in the quotient group $\mathbb{F}_{s^6}^*/\mathbb{F}_{s^2}^*$ these points form a subgroup of size $s^2+s+1$. Its cosets give $s^2-s+1$ disjoint subplanes. Each meets every line in one or $s+1$ points, by restricting a linear equation to the subfield coordinates. The union of any $t$ of them gives the asserted construction in our ranges.

**Lemma 3 (pencil polynomial).** Let $M$ be an inclusion-minimal $t$-fold blocker of size $t(q+1)+c$, with $c\ge0$ and $c+2t-1<q$. For each point of $M$, send a line through it with exactly $t$ selected points to the infinite direction in its pencil. Index the other lines by $z\in\mathbb{F}_q$ and put $w_z=|M\cap L_z|-t$. Then

$$
         H(X)=\prod_z(X-z)^{w_z}=X^q U(X)+V(X),
         \qquad \deg U=c,\quad\deg V\le c.                       \tag{1}
$$

In particular at least $q-c$ lines of the pencil contain exactly $t$ selected points.

**Proof.** Minimality gives the required infinite direction. Dualize, and let $F$ be the homogeneous product of the selected line forms. Its order is at least $t$ at every vector in $\mathbb{F}_q^3$, including zero. Here order means the least total degree in the formal expansion about that vector.

For clarity, the products of $Z^\alpha$ with monomials in the three $Z_i^q-Z_i$, with $0\le\alpha_i<q$, form a triangular basis by their distinct leading monomials. Collect terms by the total power of the field polynomials. If the least such power were less than $t$, the coefficients at that power would all vanish on the grid, by comparing lowest homogeneous terms at each vector. The field polynomials have linear parts equal to minus the displacements. Each coefficient has degree below $q$ separately in each variable, so interpolation would make it zero. Powers greater than $t$ cannot occur since $\deg F=tq+t+c<(t+1)q$. The top homogeneous part therefore expresses $F$ as a sum of monomials of degree $t$ in the $Z_i^q$, with homogeneous coefficients of degree $t+c$.

Take the dual line of the chosen point to be $Z_3=0$. Extracting the coefficient of $Z_3$ restricts the product of the remaining forms to this line, up to scale. In coordinates $(X,1,0)$ with the chosen direction at infinity we obtain, after scaling,

$$
 (X^q-X)^{t-1}H(X)=R(X^q,X),\qquad
 \deg_T R(T,X)\le t,\qquad \deg_X R(T,X)\le t+c-1 .
$$

Each finite direction contributes its mandatory $t-1$ other points and its excess. As long as a factor $X^q-X$ remains on the left, $R(X,X)$ is zero on the field and has degree below $q$. It vanishes identically, so we can divide $R$ by $T-X$. Both partial degrees drop by one. After $t-1$ divisions we have (1), since the sum of the excesses is $q+c$. On the field, $H$ agrees with $XU+V$, of degree $c+1$. Thus at most $c+1$ directions have positive excess. $\square$

**Lemma 4 (Frobenius and multiplicities).** Over $\mathbb{F}_{p^2}$, with $p$ prime, suppose $X^p a+b$ splits completely, where $a,b$ are coprime and $1\le d=\deg a<p$, $\deg b\le d$. If $d>1$, the number $r_0$ of distinct roots satisfies

$$
                     p-d+2\le r_0\le d^2+1 .                     \tag{2}
$$

If $d=1$ the roots form a Baer subline.

**Proof.** Write $G=X^p a+b$. The polynomial $aG'-a'G=ab'-a'b$ is nonzero, since otherwise coprimality would imply $a\mid a'$ although $1\le d<p$. It has degree at most $2d-2$, the possible leading term canceling. A root of multiplicity $i$ contributes at least $i-1$ to its degree. This gives the lower bound, and also gives $p+1$ distinct roots if $d=1$.

On the roots, $z^p=f(z)$ with $f=-b/a$. No root is a pole. Therefore $z=f^{(p)}(f(z))$, where the superscript raises the coefficients to their $p$th powers. The composition has degree $d^2$, since substituting a coprime homogeneous pair into another gives a pair without common projective zeros. If $d>1$, equality with the identity at a point is a nonzero homogeneous equation of degree $d^2+1$. This proves (2).

If $d=1$ the roots are fixed by the semilinear projectivity $f^{-1}\circ(z\mapsto z^p)$. Conjugate by a projectivity carrying three roots to $0,1,\infty$. The conjugate is Frobenius followed by a projectivity fixing that triple. It is thus just Frobenius, with fixed set $\mathrm{PG}(1,p)$. $\square$

## 3. Minimum size in prime-square order

We prove the size assertion of Theorem 1. Suppose a smaller set exists and pass to an inclusion-minimal one $M$. Write $N=|M|=t(q+1)+c$. Counting through an exterior point gives $c\ge0$, and the assumption gives $c<tp$. Since $p\ge t^2-t+1\ge2t+1$, we have $t+c\le (q-1)/2$. The congruence theorem [6, Theorem 4.2] for a minimal weighted multiple blocker, here with weights one and test lines, gives

$$
      T_L=|M\cap L|=t+p x_L,\qquad x_L\in\mathbb{Z}_{\ge0}.
$$

Counting the lines at an exterior point again gives $c=kp$ for some $0\le k\le t-1$.

At any selected point apply Lemma 3, whose degree condition follows from $c\le(t-1)p$ and $p\ge 2t+1$. All multiplicities in (1) are multiples of $p$. Since the degree intervals $[0,c]$ and $[q,q+c]$ are disjoint, taking a $p$th root gives

$$
              \prod_z(X-z)^{x_{L_z}}=X^p A(X)+B(X),\qquad
              \deg A=k,\quad\deg B\le k.                         \tag{3}
$$

Divide out the gcd of $A,B$ to leave $X^p a+b$ as in Lemma 4, with $d=\deg a\le k$. A constant $a$ would force a root of multiplicity at least $p$, giving more than $q+1$ points on a line. Thus $1\le d\le k\le t-1$. If $d>1$ then (2) implies $p\le d^2+d-1\le t^2-t-1$. Hence $d=1$. In particular at least $p+1$ lines through every selected point have positive $x_L$.

At a selected point $P$ the sum of the $x_L$ over its pencil is $p+k$. Consequently

$$
                \sum_{L\ni P}(x_L-1)_+\le k-1,
$$

where $y_+=\max(y,0)$. Summing over $P\in M$ counts each line $t+p x_L$ times. Keeping just $p x_L$ gives

$$
                p\sum_L x_L(x_L-1)\le (k-1)N.                   \tag{4}
$$

On the other hand $\sum_L T_L=(q+1)N$ and $\sum_L T_L^2=qN+N^2$ by counting points and ordered pairs. Substituting $N=t(q+1)+kp$ gives

$$
\begin{aligned}
 \sum_L x_L&=tp+k(q+1),\\
 \sum_L x_L^2&=N-t^2+k^2,\\
 \sum_L x_L(x_L-1)&=(t-k)(p^2-p+1-t-k).
\end{aligned}                                                   \tag{5}
$$

Since $1\le k\le t-1$, equations (4) and (5) imply

$$
 p(p^2-p+2-2t)\le(t-2)\big[t(p^2+1)+(t-1)p\big].
$$

But the left side minus the right side equals

$$
 p^2(p-t^2+2t-1)-pt(t-1)-t(t-2)
 \ge t\big[p^2-p(t-1)-(t-2)\big]>0.
$$

This contradiction and the construction prove the minimum.

At equality the set is minimal, and $t(p+1)\le(q-1)/2$, so the congruence still holds. Now $k=t$ and (5) gives $\sum_L x_L(x_L-1)=0$. Each $x_L$ is zero or one, proving the asserted intersection numbers.

## 4. From local sublines to a subplane

We isolate the geometric step over any square field. It uses the intersection of projected sublines, as in [4, Lemmas 3.1–3.3], and the principle of completing a sufficiently populated subplane used in [1, Section 4]. The count here selects pencils and sublines on **both** sides of the incidence relation. It measures coincidences between them, then uses common neighbors in an affine direction graph.

**Lemma 5.** Let $s$ be a prime power, $j\ge2$ and $s\ge4j-1$. Let $X$ consist of $N=j(s^2+s+1)$ points in $\mathrm{PG}(2,s^2)$, meeting every line in $j$ or $s+j$ points. Call lines of the second kind long and let $Y$ be their set. Suppose every $P\in X$ has a Baer subpencil $A_P$ of long lines, and each $L\in Y$ has a Baer subline $B_L$ in $X\cap L$. Then $X$ contains a Baer subplane.

**Proof.** Let $r=s+j$ and $h=r-1$. Counting gives $|Y|=N$, with $r$ long lines through each selected point and $j$ through every other point. We may make all the local choices independently.

For $P\in X$ off $L\in Y$, the traces of $A_P$ on $L$ form a Baer subline $A_P^L$ by projectivity. Distinct Baer sublines meet in at most two points. Indeed a triple determines a unique subline, by sharp transitivity on ordered triples of projectivities of a line over either field.

Count quadruples $(P,M,Q,L)$ where $P,Q$ are distinct points of $X$ on $M\in Y$ and $L\in Y$ is a different long line through $Q$. There are $Nrh^2$ quadruples. The condition $M\in A_P$ discards $N(j-1)h^2$ by choosing $P,M$ first. The condition $Q\in B_L$ discards at most that many more by choosing $L,Q$ first. As $P,L,Q$ determine $M$, this gives

$$
       \sum_{L\in Y}\sum_{P\in X\setminus L}|A_P^L\cap B_L|
                  \ge N(s+2-j)h^2 .
$$

Fix $L$ with inner sum at least $(s+2-j)h^2$. Write $S=\{P\in X\setminus L:A_P^L=B_L\}$ and $u=|S|$. A mismatch contributes at most two hits, so

$$
         (s-1)u\ge (s+2-j)h^2-2(N-r),\qquad u>2s^2/3.            \tag{6}
$$

For the strict inequality put $a=j-2$ and $b=s-4j+1$, both nonnegative. Three times the middle expression minus $2s^2(s-1)$ expands to

$$
 a^3+21a^2 b+53a^2+9ab^2+88ab+160a+b^3+17b^2+88b+126>0.
$$

Make $L$ the line at infinity with $B_L$ the $s+1$ subfield directions. Each $P\in S$ lies on a long line in every such direction. Make a graph on $S$ by joining two different points when their direction belongs to $B_L$. In a fixed direction these points occupy at most $h$ parallel affine lines, since the point at infinity is on $r$ long lines including $L$. Cauchy on the occupancies of these lines gives at least $u^2/h-u$ ordered adjacent pairs in that direction. Hence the mean degree satisfies

$$
                      \bar d\ge(s+1)(u/h-1)>0 .
$$

An edge $PQ$ has degree sum at least $2\bar d$, because the mean degree sum over edges is $\sum_{R\in S}d_R^2/|E|$, where $E$ is the edge set and $d_R$ is the degree at $R$. It has at least $2\bar d-u$ common neighbors.

Translation, a matrix in $\mathrm{GL}_2(\mathbb{F}_s)$ and multiplication by a common nonzero scalar in $\mathbb{F}_{s^2}$ take $P,Q$ to $(0,0),(1,0)$ while preserving the direction set. A common neighbor $(x,y)$ off $PQ$ has both $x/y$ and $(x-1)/y$ in $\mathbb{F}_s$, hence $1/y$ and then $x,y$ in $\mathbb{F}_s$. At most $h-2$ common neighbors lie on $PQ$, which already contains the two endpoints and a selected point at infinity. The affine subfield plane consequently contains at least

$$
  2\bar d-u-(h-2)+2
  \ge \big(2(s+1)/h-1\big)u-2(s+1)-h+4
  >j(s-1)                                                        \tag{7}
$$

points of $S$. For the last inequality the coefficient of $u$ is positive. Substitute $2s^2/3$ from (6), subtract $j(s-1)$ and multiply by $3h$. The result is

$$
 36a^3+53a^2 b+91a^2+19ab^2+144ab+62a+2b^3+29b^2+106b+16>0 .
$$

Any missing affine subfield point would lie on only $j$ long lines. Its join to every point of $S$ in the subfield plane is long since the direction is in $B_L$. Each such line can contain at most $s-1$ other affine subfield points. This contradicts (7). The points at infinity of the subplane already belong to $B_L\subseteq X$. $\square$

## 5. Decomposition and the boundary

Assume $p>t^2-t+1$. For $1\le j\le t$, consider any set of $j(p^2+p+1)$ points with intersections $j,j+p$. By pencil counting, each selected point has $p+j$ long lines and every exterior point has $j$. In particular the set is a minimal $j$-fold blocker, and the long lines form a set with the same parameters in the dual plane.

As in (3) the positive directions at a selected point are the roots of $X^p A+B$ with $\deg A=j$, $\deg B\le j$. The degree hypothesis of Lemma 3 holds since $jp+2j-1<p^2$. Now **all roots are simple**. After removing the common factor as before the degree parameter $d$ satisfies $1\le d\le j$ and there are exactly $p+d$ distinct roots. For $d>1$ Lemma 4 gives $p+d\le d^2+1$, contradicting $p>t^2-t+1$. Thus $d=1$, giving a Baer subpencil of long lines. The dual argument gives a Baer subline of selected points on every long line.

For $t=3,4$, primality gives $p\ge11,17$, respectively, in the strict range. For $t\ge5$, $t^2-t+1\ge4t-1$. Thus $p\ge4j-1$. Whenever $j\ge2$, Lemma 5 extracts a Baer subplane. Its ambient secant lines were long since $p+1>j$. Removing the subplane leaves intersections $j-1,j-1+p$. The local choices can be constructed afresh at the next step.

At $j=1$ the spanned lines give a subplane of order $p$. Each two spanned lines meet in the set because an exterior point lies on only one long line. There is a quadrangle, since a triangle and its three sides cover at most $3p$ selected points. Taking a quadrangle to the reference frame, the subplane contains the prime subplane by closure under joins and intersections, and the sizes agree. This finishes Theorem 1.

At $p=t^2-t+1$, the proof allows $d=t$ at the first step. This is a genuine limitation of the local test. For instance the supplementary checker exhibits a split pencil polynomial with ten simple projective roots at $p=7$ and no eight-point Baer subline. In $\mathbb{F}_{49}=\mathbb{F}_7[w]$ with $w^2=3$, encode $a+bw$ as $a+7b$. The example has roots

$$
             0,1,2,7,8,9,29,31,34,\infty .
$$

The product of their binary linear forms, using $X-zY$ and $Y$, has coefficients $(0,44,7,2,0,0,0,11,47,1,0)$ in ascending powers of $X$. Thus it has the form $X^7 A_3+Y^7 B_3$ for binary cubics. This form is preserved by linear coordinate changes since seventh powers are additive, so we can take a nonroot to infinity to recover (3). Normalizing each ordered triple of roots to $\infty,0,1$ gives at most four roots in the prime projective line, as checked in the supplement. This tests all sublines containing at least three roots. Realization of such data by an entire minimum blocker is a separate question.


## 6. Regular deletions from the incidence graph

A proper $t$-good structure consists of a point set $X$ and a line set $Y$, leaving a nonempty $(q+1-t)$-regular induced graph when deleted from the incidence graph. Thus each point outside $X$ lies on exactly $t$ lines of $Y$, and each line outside $Y$ contains exactly $t$ points of $X$. The two sets have equal size $n$ by counting surviving incidences. Write $A$ for the centers (points with every incident line in $Y$) and $C$ for the full lines (lines with every incident point in $X$). Necessarily $A\subseteq X$ and $C\subseteq Y$.

**Theorem 6.** Under the hypotheses of Theorem 1 every proper $t$-good structure is of one of the following types.

1. There are $t$ centers and $t$ full lines, closed under taking joins and intersections. The set $X$ is the union of the full lines and $Y$ is the union of the pencils at the centers.
2. The size is $t(q+p+1)$ and $X$ has intersections $t,t+p$, with $Y$ precisely its long lines. If $p>t^2-t+1$, this is the point set and line set of $t$ disjoint Baer subplanes.

Here the first type includes degenerate subplanes in the sense of [9]. The second type at the boundary does not assert decomposition.

**Proof.** We use the following preparatory results of [9]. By Theorem 2.3(i), $n\le t(q+p+1)$. Write $a=|A|$ and $h=|C|$. Both are at most $t$ by Proposition 3.8. The centers and full lines are closed under joins and intersections by Corollary 3.11. Also every center lies on a full line, and dually. Indeed, a center is incident with $q+1\not\equiv t\bmod p$ selected lines. By the dual of Proposition 3.9 and Proposition 3.7 it is on a line of large index, which is full. Finally giving weight $t$ to every center and one to the rest of $X$ produces a weighted $t$-fold blocker. Proposition 3.12 assigns weight $t$ to the points of large index, all of which are centers by Proposition 3.7. Increasing the weights at any remaining centers preserves the blocking property. These results apply since $t\le p/2$ and $t<p$. The dual statements apply throughout.

Reduce these integer weights to a minimal weighted blocker $w$, writing zero off $X$. Every point of $X\setminus A$ retains weight one. It lies on a line outside $Y$ which has exactly $t$ points of $X$ and contains no centers. The total weight $W$ satisfies
$$
            W\le n+a(t-1)\le t(q+p+1)\le tq+(q-1)/2.            \tag{8}
$$

For the middle inequality set $\delta=t(q+p+1)-n\ge0$, $m=q+1-p-t$ and let $d_Y(R)$ count selected lines at $R$. Since $d_Y=t$ off $X$, expanding with $\sum d_Y=(q+1)n$ and $\sum d_Y^2=qn+n^2$ gives

$$
        a m^2\le\sum_{R\in X}(d_Y(R)-t-p)^2
                   =\delta(2pm+\delta).
$$

If $\delta<a(t-1)\le t(t-1)<p$, this would give $m^2<(t-1)p(2m+1)$. But $m-2p(t-1)=p(p+1-2t)+1-t\ge1$, so $m(m-2p(t-1))\ge m>p(t-1)$. This proves (8).

By [6, Theorem 4.2] each line has weight $w(L)=t+p x_L$ for some nonnegative integer $x_L$, zero for $L\notin Y$. Counting through an exterior point and using (8) gives an integer $c$ satisfying

$$
 W=t(q+1)+cp,\qquad 0\le c\le t,\qquad
              \sum_{L\ni R}x_L=c+p w_R                         \tag{9}
$$

for every point $R$. In particular $x_L\le c$ on nonfull lines by taking $R$ outside $X$. On full lines $q+1-t\le w(L)\le q+1+t(t-1)$. The only number congruent to $t$ modulo $p$ in this interval is $q+t$, since $p\ge2t+1$ and $t(t-1)<p$. Thus $x_L=p$ there, even if weights at some centers have dropped to zero.

The weighted analogue of (5) uses $\sum_L w(L)^2=W^2+q\sum_R w_R^2$ and gives

$$
 h p(p-1)\le\sum_L x_L(x_L-1)
     =(t-c)(p^2-p+1-t-c)+\sum_R w_R(w_R-1).
$$

The last sum is at most $t^2(t-1)<p(p-1)$. Hence $h\le t-c$.

In the other direction, each $R\in X$ off all full lines has weight one. If $d_Y(R)\le t$, then (9) gives $p+c\le tc$, impossible since $(t-1)c<p$. Thus $d_Y(R)>t$. Applying this very argument in the dual plane shows that **each line of $Y$ avoiding all centers contains more than $t$ points of $X$**. All its points in $X$ have weight one, so $x_L\ge1$ on every such line.

Through a point outside $X$, the $a$ joins to centers are distinct since any join of two centers is full. The other $t-a$ selected lines avoid all centers. By (9) we have $c\ge t-a$. It follows that $h\le t-c\le a$. Duality gives $a\le h$, so $a=h$ and $c=t-a$. Equality at every exterior point forces $x_L=0$ on every nonfull line containing a center.

If a center exists, the sum in (9) there comes entirely from full lines, hence is divisible by $p$. This forces $c=0$, so $a=h=t$. At any point of $X$ off the full lines the left side of (9) would now be zero, whereas the right side is $p$. This proves the asserted description of $X$ and dually $Y$.

If there are no centers there are no full lines. Then $w$ is the indicator of $X$, and $c=t$ gives $n=t(q+p+1)$. Theorem 1 applies and the long lines are precisely $Y$ by their number. In the strict range, each subplane secant is long, and each long line is a secant of exactly one of the disjoint subplanes by its intersection size. $\square$

## 7. Forcing one color on a blocker

We prove Theorem 2. Put $s=\sqrt q$. The minimum blocker size is $t(q+s+1)$ by Theorem 1 or, for doubles, by [5, Theorem 3.1(1)] and the construction. Coloring such a set in one color and giving all remaining points distinct new colors attains the stated number even for the stronger local rule.

For the converse suppose each line has loss at least $t-1$ and the whole plane has loss

$$
                        D\le t(q+s+1)-1.
$$

We will find a monochromatic $t$-fold blocker. Its color alone must then cost at least $t(q+s+1)-1$, forcing equality, minimum size and singleton colors elsewhere.

### Witness lines

Suppose $M$ is a minimal $t$-fold blocker in a set $Y$ and that every line with exactly $t$ points of $Y$ has them all in one color. Call these lines witnesses. Each meets $M$ in the same $t$ points. If $|M|-tq+t-1<q$, Lemma 3 applies with $c=|M|-t(q+1)$, nonnegative by counting from outside $M$. For a fixed point of $M$, each extra point of $Y$ destroys at most one of its lines with exactly $t$ points of $M$. Thus every point of $M$ is on at least

$$
              q-c-|Y\setminus M|=(t+1)q+t-|Y|                  \tag{10}
$$

witnesses. We claim that $M$ is monochromatic if this bound exceeds $q/t$.

Otherwise partition $M$ into two nonempty groups of sizes $a,b$ without splitting any color on $M$. Assign weights $1/a,-1/b$ to the two groups and zero off $M$. By incidence counting,

$$
 \sum_L\left(\sum_{P\in L}w_P\right)^2
       = q\sum_P w_P^2+\left(\sum_P w_P\right)^2
       = q\sum_P w_P^2 .
$$

On a witness the squared line sum equals $t$ times the sum of the incident squares. The witnesses alone would therefore give strictly more than the entire sum. This proves the claim.

### Counting the larger classes

Let $j$ count the classes of size at least three, $b$ those of size two, and let $B$ be the union of all nonsingleton classes. The points in colors repeated locally on a line number at least $t$, since their number minus the number of these colors is at least $t-1$. If a line has exactly $t$ points of $B$, they must therefore have the same color.

On a uniformly random line the expected number of points belonging to a given locally repeated color of global size $u$ is at most $\min(u/q,u(u-1)/q^2)$. Indeed a given point is on the line with probability $(q+1)/v<1/q$, an ordered pair of distinct points with probability $1/v<1/q^2$, and a local repetition of size $z\ge2$ supplies $z(z-1)\ge z$ ordered pairs. For $u\ge3$,

$$
       \min(u,u(u-1)/q)\le (1+3/q)(u-1)-2.
$$

Up to $u=q+1$ the difference from the quadratic bound is $(u-3)(q+1-u)/q$, and thereafter the linear bound suffices. A pair contributes at most $2/q$ after scaling by $q$. Summing yields

$$
     2j+(1+1/q)b\le (1+3/q)D-tq,\qquad |B|=D+j+b .             \tag{11}
$$

For $t\ge4$ we have $p\ge3t+1$. In this case and also when $t=3,p\ge11$,

$$
 |B|\le tq+2tp+5t-2+3t/p+(3t-3)/p^2
          \le (t+1-1/t)q+1 .
$$

Indeed the final two fractions sum to less than one. The difference $(1-1/t)p^2+1-(2tp+5t-1)$ increases with $p$ in this range. At $p=3t+1$ it is $3t^2-10t-3-1/t>0$ for $t\ge4$, and for $t=3$ it is positive at $p=11$. Take $Y=B$ and a minimal blocker $M\subseteq B$. The degree condition for (10) follows from $t<q/t$, and (10) exceeds $q/t$, proving the claim in these cases.

### Removing pairs

For the remaining cases let $X$ consist of the $j$ classes of size at least three. We show that $X$ still blocks $t$ times. A deficient line must be spanned by one of the $b$ pair classes. Put $e=\lceil\sqrt{2b}\rceil$. We will use

$$
 b<q,\qquad |X|+b+(t-1)e=D+j+(t-1)e<(t+1)q-1 .               \tag{12}
$$

For $t=3,p=7$, (11) gives $2j+b\le33$. Since $D\le170$ and $2\sqrt{2b}-b/2\le4$, integrality gives $D+j+2e\le192<195$. For $t=2,s\ge5$, we have $D\le2q+2s+1$ and (11) gives $2j+b\le2s+7+6/s+3/s^2<2s+9$. Hence $b<q$, $j\le s+4$, and $e-b/2\le2$ gives $D+j+e\le2q+3s+7<3q-1$.

Suppose a deficient line exists. In the dual plane take this point to be affine and avoid selecting any dual line of $X$ as the line at infinity. This is possible since $q+1+|X|<v$. The product of the affine line equations of $X$ has order below $t$ at some grid point but at least $t$ except at most $b$ times.

While the minimum order is below $t-1$, multiply by a nonzero polynomial of least degree vanishing on the set of points of current minimum order. Its degree is at most $e$ by counting monomials in two variables. It has a simple zero at one of these points. Otherwise each first derivative vanishes on the set and so is identically zero by minimality. Over a finite field of characteristic $r$ the polynomial would then be the $r$th power of a polynomial of smaller degree vanishing on that set, a contradiction. Orders add under products, so each step increases the minimum by exactly one.

The resulting polynomial has order $t-1$ somewhere and at least $t$ except at most $b$ times. Expand as in Lemma 3 in the two field polynomials. All reduced coefficients below total power $t-1$ vanish. Some coefficient at power $t-1$ is a nonzero function supported on at most $b$ grid points, of degree at most

$$
                    d=|X|+(t-1)e-(t-1)q.
$$

Any such function has support at least $\min(q,2q-1-d)$. Indeed factor off the $k$ identically zero columns of the reduced polynomial, using one linear factor each. The other columns give at least $(q-k)\max(1,q-d+k)$ nonzero values. If $d-k\ge q-1$, the first factor suffices. Otherwise use $uv\ge u+v-1$ for positive integers. This contradicts (12). Thus $X$ is a $t$-fold blocker.

### The small cases

Take a minimal $t$-fold blocker $M\subseteq X$ and write $\ell\le j$ for the number of colors on $M$. Retain in $Y$ all points of these colors and all but one point of every other color, so $|Y|=D+\ell$. An exact line of $Y$ contains its $t$ retained points in $M$. The other points have distinct colors absent from $M$, so the loss condition makes the retained points monochromatic.

For $t=3,p=7$, initially $|Y|\le170+16=186$. This meets the degree condition for (10), giving at least $199-186=13$ witnesses per point. Their other two points are distinct across these lines, so every color represented on $M$ costs at least 26. Thus $\ell\le6$, giving $|Y|\le176$ and (10) exceeds $49/3$.

For $t=2$ we have $|Y|\le2q+3s+5<3q-1$, so (10) applies. For $s\ge7$ this bound is less than $5q/2+2$ and the proof is complete. The only remaining prime power is $s=5$. Here $D\le61$, $\ell\le9$, and each represented color costs at least $z=16-\ell$ by counting distinct partners in (10). For $\ell=7,8,9$ this gives $\ell z>61$. For $\ell=4,5,6$, the maximum number of monochromatic pairs is at most

$$
      \binom{62-(\ell-1)z}{2}+(\ell-1)\binom{z+1}{2}.
$$

Indeed a class of cost $x$ contributes $x(x+1)/2$ pairs. Starting with the $\ell$ required costs $z$, convexity maximizes the sum by giving the entire spare budget to one of them. The three bounds are respectively 559, 417 and 341. Each is too small to cover all 651 lines since a pair lies on just one line. Hence $\ell\le3$ and $|Y|\le64$. Now (10) gives at least 13 witnesses, more than $25/2$. This completes Theorem 2. $\square$

## 8. Scope and reproducibility

The proofs above concern Desarguesian planes. The classification does not cover sizes above the minimum in Theorem 1. In particular, the two intersection sizes alone at $p=t^2-t+1$ have not been shown here to force a decomposition. We have not determined the optimal parameter range.

The proofs of Theorems 1, 2 and 6 do not require computation. In the supplement, run `python pg25.py` and `python powers.py` with ordinary Python 3 and assertions enabled to verify all lines of the supplied colorings. Run `python boundary.py` to check the local example in Section 5. The predicted counts are as follows.

| $q$ | $t$ | Size of repeated class | Colors | Lines with $t$ hits | Lines with $t+\sqrt q$ hits |
|---:|---:|---:|---:|---:|---:|
| 25 | 2 | 62 | 590 | 589 | 62 |
| 49 | 3 | 171 | 2,281 | 2,280 | 171 |
| 121 | 3 | 399 | 14,365 | 14,364 | 399 |
| 169 | 4 | 732 | 28,000 | 27,999 | 732 |

The supplement also supplies partial Lean 4.19.0 checks, including the aggregate moment contradiction, numerical inequalities in the subplane extraction and the witness argument for an abstract incidence matrix. The README specifies the inputs and how to rebuild. The geometric and polynomial arguments and the application of published results remain mathematical proofs in the text. We claim no end-to-end formalization.

OpenAI Codex developed the proofs, wrote the manuscript and prepared the verification files under the research direction of Alswek. Additional Codex agents reviewed arguments and checked sources. No independent human verification is claimed. The original programs and data are supplied under rStation's publication terms with no additional software license. Lean and Mathlib retain their own licenses.

## References

[1] A. Blokhuis, L. Storme and T. Szőnyi, Lacunary polynomials, multiple blocking sets and Baer subplanes. *Journal of the London Mathematical Society* 60 (1999), 321–332. [DOI](https://doi.org/10.1112/S0024610799007875).

[2] A. Blokhuis, Combinatorial problems in finite geometry and lacunary polynomials. *Proceedings of the International Congress of Mathematicians*, Beijing 2002, vol. 3, 537–546. [arXiv version](https://arxiv.org/abs/math/0304463).

[3] B. Csajbók, M. R. Kepes, E. M. Robin, B. Sógor, S. Wang and E. Williams, Small 3-fold blocking sets in $\mathrm{PG}(2,p^n)$. *European Journal of Combinatorics* 137 (2026), 104414. [DOI](https://doi.org/10.1016/j.ejc.2026.104414). [Preprint](https://arxiv.org/abs/2512.24689).

[4] S. Ball, On the size of a triple blocking set in $\mathrm{PG}(2,q)$. *European Journal of Combinatorics* 17 (1996), 427–435. [Author's version](https://web.mat.upc.edu/simeon.michael.ball/triple.pdf).

[5] S. Ball and A. Blokhuis, On the size of a double blocking set in $\mathrm{PG}(2,q)$. *Finite Fields and Their Applications* 2 (1996), 125–137. [DOI](https://doi.org/10.1006/ffta.1996.9999). [Author's version](https://web.mat.upc.edu/simeon.michael.ball/double.pdf).

[6] S. Ferret, L. Storme, P. Sziklai and Z. Weiner, A $t$ (mod $p$) result on weighted multiple $(n-k)$-blocking sets in $\mathrm{PG}(n,q)$. *Innovations in Incidence Geometry* 6–7 (2007–2008), 169–188. [DOI](https://doi.org/10.2140/iig.2008.6.169).

[7] G. Bacsó, T. Héger and T. Szőnyi, The 2-blocking number and the upper chromatic number of $\mathrm{PG}(2,q)$. *Journal of Combinatorial Designs* 21 (2013), 585–602. [DOI](https://doi.org/10.1002/jcd.21347).

[8] Z. L. Blázsik, T. Héger and T. Szőnyi, On the upper chromatic number and multiple blocking sets of $\mathrm{PG}(n,q)$. *Journal of Combinatorial Designs* 28 (2020), 118–140. [DOI](https://doi.org/10.1002/jcd.21686). [Preprint](https://arxiv.org/abs/1909.02867).

[9] A. Gács, T. Héger and Z. Weiner, On regular graphs of girth six arising from projective planes. *European Journal of Combinatorics* 34 (2013), 285–296. [DOI](https://doi.org/10.1016/j.ejc.2012.07.005). [Author's version](https://real.mtak.hu/13976/1/GHWkgproj-rev2.pdf).

[10] A. Blokhuis, L. Lovász, L. Storme and T. Szőnyi, On multiple blocking sets in Galois planes. *Advances in Geometry* 7 (2007), 39–53. [DOI](https://doi.org/10.1515/ADVGEOM.2007.003).
