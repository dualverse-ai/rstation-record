# Square patterns of symmetric polynomials and the size of Diophantine sets over finite fields

## 1. The logarithmic exponent

Let $K=\mathbb F_q$ be a finite field of odd order, let $k\ge 2$, and let $F\in K[X_1,\ldots,X_k]$ be a nonzero symmetric polynomial of total degree at most $d$. For a $k$-element subset $S$ of $K$, write $F(S)$ for the common value on all orderings of $S$. We assign the sign

$$
s(a)=
\begin{cases}
+1 & \text{if }a\text{ is a square in }K,\\
-1 & \text{otherwise}.
\end{cases}
$$

In particular $s(0)=+1$. The $k$-sets $S$ with $s(F(S))=+1$ are the edges of a hypergraph on $K$. A clique is an $F$-Diophantine set. An independent set has every value a nonsquare. For $b\in\{+1,-1\}$ let $\omega_b(F)$ denote the largest size of a vertex set on which every $k$-set has sign $b$.

Kim, Yip and Yoo, in Definition 1.2 of [1], call $F$ admissible if it satisfies both of the following conditions.

1. $F$ is not a constant multiple of a square in $K[X_1,\ldots,X_k]$.
2. The coefficients of $F$, viewed as a polynomial in $X_1$, have no common zero in $\overline K^{k-1}$.

Immediately before Corollary 1.8 of [1], they predict a lower bound of order $(\log q)^{1/(k-1)}$ for $\omega_{+1}(F)$, with a constant depending only on $k,d$. Their corollary gives exponent $1/k$. We obtain the predicted exponent for both signs and give a criterion for arbitrary symmetric $F$.

Call an irreducible factor **full** if it has positive degree in every variable. All factorizations in this paper are over $K$ unless otherwise specified. Say that $F$ satisfies **condition (A)** if some full irreducible factor occurs with odd multiplicity.

**Theorem 1 (homogeneous sets).** Fix $k,d$ and $0<\varepsilon<1/2$. If $F$ satisfies (A), then for either sign $b$ and all sufficiently large $q$,

$$
\omega_b(F)\ \ge\
\left((1/2-\varepsilon)(k-1)!\log_2 q\right)^{1/(k-1)}.
\tag{1}
$$

Every admissible $F$ satisfies (A). In particular there is a constant $c_{k,d}>0$ such that $\omega_b(F)\ge c_{k,d}(\log q)^{1/(k-1)}$ for all admissible $F$ and all odd $q$.

For $m\ge 1$ write $[m]=\{1,\ldots,m\}$. A labelled pattern is any assignment $z$ of signs to $\binom{[m]}k$. Its copies are the injections $x:[m]\to K$ with $s(F(x(S)))=z(S)$ on every $k$-set $S$. Denote the number of copies by $N_F(z)$.

**Theorem 2 (growing patterns).** Under (A), uniformly for all $F$ of the stated degree bound, all patterns $z$, and all $m$ such that

$$
\binom{m-1}{k-1}\le (1/2-\varepsilon)\log_2 q,
\tag{2}
$$

we have

$$
N_F(z)=(1+o(1))\,q^m 2^{-\binom mk}.
\tag{3}
$$

The same estimate holds if one requires all $F$-values to be nonzero, even if one excludes all zeros of the successive leading coefficients defined in Section 2. Here and below the limit is through odd prime powers with $k,d,\varepsilon$ fixed. The polynomial may change with the field. In particular the number of $F$-Diophantine sets of size $m$ is asymptotic to $q^m/(m!\,2^{\binom mk})$ throughout (2).

There is a converse with an explicit pattern. In the **planted pattern** on disjoint sets $A,B$, the positive edges are exactly the $k$-subsets of $A$.

**Theorem 3 (one test pattern).** For sufficiently large $q$ in terms of $k,d$, the following conditions are equivalent.

1. $F$ satisfies (A).
2. Every pattern on $2k+\lfloor d/2\rfloor$ vertices occurs.
3. The planted pattern with $|A|=k+\lfloor d/2\rfloor$ and $|B|=k$ occurs.

For every odd $q$, failure of (A) forces every planted copy with $|B|\ge k$ to satisfy

$$
|A|\le k-1+\lfloor\deg(F)/2\rfloor .
\tag{4}
$$

This size bound is sharp, even with an arbitrary fixed number of outside vertices, for sufficiently large fields. Sharpness here concerns this particular family of patterns. In Section 7 we determine the minimum degree, up to constant factors, at which a polynomial failing (A) can nevertheless realize all patterns of a given size. The key fact is that in a typical pattern every positive edge in such a realization must be a zero.

**Relation to earlier work.** The logarithmic order for admissible graphs ($k=2$) was already established in [2]. Special polynomials can support larger sets than (1), as in the sparse constructions of Yip and Yoo [3] discussed after Corollary 1.8 of [1]. Theorem 1 concerns a uniform guarantee. It gives no matching upper bound for individual polynomials and makes no assertion of an optimal leading constant.

For fixed patterns the relevant precursors include the octahedron estimates in Section 4 of [1] and Slavov's joint square-value theorem (Theorem 3 of [4]). Remark 4.3 of [1] also treats products of an admissible polynomial with a symmetric product of factors in fewer variables. The error terms in the Diophantine set count of Theorem 1.7 of [1] grow exponentially in $\binom mk$. The important parameter in our estimate is the number $\binom{m-1}{k-1}$ of tests involving one vertex. One might try to expose the vertices in order and apply the one-variable Weil bound at each step. A specialization can turn a nonsquare product into a square, and a rare prefix of this kind can admit many completions. We control all the necessary specializations by a polynomial of bounded degree. We then charge a failed prefix to the first vertex at which it fails, deleting that vertex from the full set of constraints. This gives a relative estimate even for patterns whose density is far smaller than $q^{-1/2}$.

## 2. Leading coefficients and the signs on faces

Put $G_k=F$. For $j=k,k-1,\ldots,1$ take the leading coefficient of $G_j$ in one variable and call it $G_{j-1}$, relabelling the remaining variables. By symmetry the choice of variable does not matter. Each $G_j$ is nonzero, symmetric and of total degree at most $d$. Write $c=G_0\in K^\times$.

For a subset $E$ of a finite label set, $|E|\le k$, put

$$
G_E=G_{|E|}((X_i)_{i\in E}),\qquad
H_E=\prod_{A\subseteq E}G_A.
\tag{5}
$$

Thus $H_\varnothing=c$. Call $j\in\{1,\ldots,k\}$ **active** if $H_{[j]}$ is not a square polynomial. Write $R$ for the set of active levels and $r=\max(R\cup\{0\})$. We first explain why the leading coefficients provide an intrinsic factor test and how the entire set $R$ controls the sign patterns.

### 2.1. Removing variables

Write $L_iP$ for the leading coefficient in $X_i$ of a nonzero polynomial $P$. If $P$ omits $X_i$, then $L_iP=P$. The maps $L_i$ and $D_i:P\mapsto P L_iP$ are multiplicative, preserve nonvanishing and take squares to squares. We have

$$
L_iG_E=G_{E\setminus\{i\}},\qquad
L_iH_E=H_{E\setminus\{i\}}^2\quad (i\in E).
\tag{6}
$$

In the second identity pair each face missing $i$ with the face obtained by adjoining $i$.

For a set $V$ let $D_V$ denote a composition of the $D_i$ for $i\in V$, once each, in any chosen order. On the polynomials $G_E$, induction using (6) gives

$$
D_V G_E=\prod_{A\subseteq V}G_{E\setminus A}.
\tag{7}
$$

In particular $D_EG_E=H_E$. More generally, if $P$ omits even one variable indexed by $V$, then $D_VP$ is a square. Indeed taking leading coefficients or multiplying polynomials that omit this variable preserves the omission. When its turn comes the operation squares the current polynomial.

**Lemma 4 (factor criterion).** For $1\le j\le k$, the level $j$ is active exactly when $G_j$ has a full irreducible factor of odd multiplicity.

**Proof.** If there is no such factor, unique factorization expresses $G_j$ as a square times a product of factors each omitting some variable, including a possible scalar. Equation (7) shows that $H_{[j]}$ is a square. Conversely a full irreducible factor cannot divide $G_A$ for any proper subset $A$ of $[j]$, by degree in a missing variable. Its odd multiplicity in $G_j$ persists in $H_{[j]}$. $\square$

In particular $k\in R$ is equivalent to (A). For admissible $F$, every nonconstant factor is full. Otherwise a factor missing one variable has a zero over the algebraic closure in the other variables. To see this, choose a variable on which the factor depends and specialize the remaining variables to preserve its positive degree, using the infinitude of the algebraic closure. At this zero the section of $F$ in the omitted variable vanishes identically, contradicting condition 2 of admissibility and symmetry. Condition 1 then supplies a factor of odd multiplicity.

The converse about admissibility fails already for $F=XYZ+X+Y+Z$. This polynomial is primitive as a linear polynomial in $X$ over $K[Y,Z]$ since $YZ+1$ and $Y+Z$ are relatively prime. Gauss's lemma gives irreducibility, hence (A). The specialization $(Y,Z)=(1,-1)$ makes the entire section zero.

### 2.2. Local independence

**Lemma 5.** Fix a label $i$ and a nonempty family $\mathcal T$ of distinct sets $E$ with $i\in E$ and $|E|\in R$. Each of the two choices

$$
P=\prod_{E\in\mathcal T}H_E
\qquad\text{or}\qquad
P=\prod_{E\in\mathcal T}G_E
$$

has the property that $(L_iP)P$ is not a square.

**Proof.** For the $H_E$ choose a member $V$ of smallest cardinality. Apply leading coefficient operations in all variables outside $V$. The factor $H_V$ is unchanged. Every other member has some variable outside $V$, and when its first such variable is removed, (6) turns the corresponding factor into a nonzero square. Thus the image of $P$ is $H_V$ times a nonzero square. It is nonsquare by unique factorization, so $P$ is nonsquare. By (6), $L_iP$ itself is a nonzero square.

For the $G_E$ choose a member $V$ of largest cardinality. Apply $D_V$ to $(L_iP)P$. Every factor of $L_iP$ omits $X_i$. For $E\ne V$ the factor $G_E$ omits at least one variable indexed by $V$. All of these terms therefore become nonzero squares. The remaining factor $G_V$ becomes $H_V$ by (7). This again rules out a square. $\square$

### 2.3. The pattern rule, including exceptional points

For any $E$ we have the literal identity

$$
\prod_{A\subseteq E}H_A
=G_E\prod_{B\subsetneq E}G_B^{\,2^{|E|-|B|}}.
\tag{8}
$$

It follows by counting intermediate subsets. Call an assignment $x$ **regular** if $G_A(x)\ne0$ for all $|A|\le k$. On such an assignment let $w_A=s(H_A(x))$ on the active faces, i.e. those with $|A|\in R$. For each $k$-set $S$ the sign rule is

$$
s(G_S(x))=s(c)\prod_{\substack{A\subseteq S\\ |A|\in R}}w_A.
\tag{9}
$$

Call a pattern **admitted** if it can be written as the right side of (9) for some choice of the signs $w_A$. This is a linear system over $\mathbb F_2$ after encoding $-1$ by $1$ and $+1$ by $0$ and removing the constant sign $s(c)$.

**Lemma 6.** At any assignment $x$ one can choose a single family of signs $w_A$ so that (9) holds simultaneously for every $S$ with $G_S(x)\ne0$. Thus to obtain the observed pattern from an admitted one, one only needs to set the entries with $G_S(x)=0$ to $+1$.

**Proof.** Fix an order of all the variables. For a nonzero polynomial $P$ translate the first variable by its assigned value and take the coefficient of its lowest nonzero power, a nonzero polynomial in the remaining variables. Continue in order to obtain $v_x(P)\in K^\times$. At each step lowest nonzero coefficients multiply, since the coefficient ring is a domain. Whenever $P(x)\ne0$ all steps select the constant coefficient and $v_x(P)=P(x)$. Apply $s\circ v_x$ to (8) and put $w_A=s(v_x(H_A))$. The factors with nonempty inactive support have sign $+1$, and all the even powers disappear. $\square$

For instance take $F=\prod_{i<j}(X_i+X_j)$ with $k\ge 3$. Each leading coefficient removes the factors involving the corresponding variable, so Lemma 4 gives $R=\{2\}$ and $c=1$. On regular tuples the rule multiplies a sign for each pair. For $k=3$ either homogeneous sign can be prescribed by setting all pair signs equal. For $k=4$ taking all pair signs equal gives only the positive sign. We will prove that in the latter case **every** all-negative set has fewer than seven vertices, even if some lower faces vanish.

## 3. Specialization without separability hypotheses

Let $\mathbf Y$ be a list of parameters, $R_0=K[\mathbf Y]$, and $P\in R_0[T]$. Write $\ell(P)$ for the leading coefficient in $T$. A polynomial in $K[T]$ is **geometrically nonsquare** if it is not a square in $\overline K[T]$. In particular it is nonzero and nonconstant.

**Lemma 7 (one polynomial).** Suppose $P$ has degree in $T$ at most $D$, every coefficient has total degree in $\mathbf Y$ at most $D$, and $\ell(P)P$ is not a square in $R_0[T]$. There is a nonzero $b\in R_0$ of degree at most $D(D+1)$ such that every specialization $\mathbf Y=y$ in $K$ with $b(y)\ne0$ makes $P(y,T)$ geometrically nonsquare.

**Proof.** Put $N=\deg_T P$ and $a=\ell(P)$. The hypothesis excludes $N=0$ and the zero polynomial. For odd $N$ take $b=a$. For $N=2h$ write $P=\sum_{j=0}^{2h}a_jT^{2h-j}$ with $a_0=a$. Use the monic normalization

$$
U(T)=a^{2h-1}P(T/a)=T^{2h}+\sum_{j=1}^{2h}u_jT^{2h-j},
\qquad u_j=a^{j-1}a_j.
$$

This is a polynomial over $R_0$. If $U$ were a square, substituting $aT$ and cancelling $a^{2h-2}$ would make $aP$ a square by unique factorization.

There is only one possible monic square root, obtained by comparing the first $h$ coefficients after the leading term. Define $v_0=1$ and

$$
v_j=\frac{1}{2}\left(u_j-\sum_{t=1}^{j-1}v_t v_{j-t}\right)
\quad(1\le j\le h),\qquad
V(T)=\sum_{j=0}^h v_jT^{h-j}.
$$

We have $\deg u_j\le jD$ and inductively $\deg v_j\le jD$. Some coefficient $e$ of $U-V^2$ is nonzero, of degree at most $2hD\le D^2$. Put $b=ae$. At any specialization keeping $a$ nonzero, a geometric square for $P$ would give a geometric square for $U$, since the constant multiplier is a square over $\overline K$. Its root may be chosen monic. The same triangular recursion then makes that root the specialization of $V$, forcing $e$ to vanish. This proves the lemma. $\square$

Using Lemma 7 separately for $2^L-1$ products is sufficient for our asymptotic results. The following simultaneous version removes that factor from the degree bound.

**Lemma 8 (all divisors).** For any nonzero $P\in R_0[T]$ of total degree $D$ in all variables together, there exists $b\in R_0\setminus\{0\}$ of degree at most $D(D+1)$ such that for every $y$ with $b(y)\ne0$ and every divisor $W$ of $P$,

$$
W(y,T)\text{ is a square in }\overline K[T]
\quad\Longrightarrow\quad
\ell(W)W\text{ is a square in }R_0[T].
\tag{10}
$$

**Proof.** Induct on $D$. If $P$ has degree zero in $T$, all its divisors have degree zero in $T$ and (10) holds with $b=1$. Otherwise take an irreducible $H$ of positive $T$-degree and write $P=H^sG$ with $s\ge1$ and $H\nmid G$. Write $a=\deg H$, $g=\deg G$ for the total degrees. Then $a+g\le D$ and $g<D$.

The factor $H$ occurs once in $\ell(H)H$, so Lemma 7 gives a polynomial of degree at most $a(a+1)$ ensuring that $H(y,T)$ is geometrically nonsquare. To keep $H(y,T)$ and $G(y,T)$ relatively prime use the determinant of the Sylvester matrix in $T$. It is nonzero by Gauss's lemma, since $H$ is primitive and does not divide $G$. If $u=\deg_T H$, $v=\deg_T G$, the matrix has $v$ shifted columns from $H$ and $u$ from $G$. Its determinant therefore has parameter degree at most $va+ug\le 2ag$. Its nonvanishing after specialization gives a Bézout identity for $1$ by solving the linear system for $AH+BG=1$ with $\deg_T A<v$ and $\deg_T B<u$. This works even if a degree drops, including the case $v=0$ with $A=0$.

Multiply these two tests by the inductive test for $G$. The degree is at most

$$
a(a+1)+2ag+g(g+1)=(a+g)(a+g+1)\le D(D+1).
$$

Any $W\mid P$ has the form $H^tW'$ with $W'\mid G$. At a point passing all tests, $H(y,T)^t$ and $W'(y,T)$ are relatively prime. If their product is square, each is square over $\overline K$, where all nonzero constants have square roots. Thus $t$ is even and by induction $\ell(W')W'$ is square. Multiplying by $(\ell(H)H)^t$ gives (10). $\square$

The argument uses no discriminant for an individual irreducible factor. For example $T^p-Y$ in characteristic $p>2$ has identically zero derivative in $T$. Its specialization has a root of multiplicity $p$ and remains geometrically nonsquare.

## 4. Counting by the number of incident tests

Let $\mathcal E$ be a family of distinct nonempty subsets of $[m]$. Associate to each $E\in\mathcal E$ a polynomial $P_E$ of total degree at most $b$ in the variables indexed by $E$. Suppose that at most $L$ members contain any given label $i$. Our local hypothesis is that, for every $i$ and every nonempty subfamily $\mathcal T$ of the members containing $i$,

$$
(L_iP)P\text{ is nonsquare in } K[X_1,\ldots,X_m],
\qquad P=\prod_{E\in\mathcal T}P_E .
\tag{11}
$$

Here $L_i$ is the leading coefficient operator of Section 2. We may additionally require a property $\mathcal A(x)$ guaranteed by the nonvanishing of some nonzero polynomial of degree at most $B$ in the $m$ variables. This includes the vacuous condition with $B=0$.

**Theorem 9 (joint estimate).** Assume (11). Prescribe a sign $\eta_E$ for each $E\in\mathcal E$. Let $N$ count the injective assignments $x$ satisfying $\mathcal A(x)$ and $s(P_E(x))=\eta_E$ for all $E$. Define

$$
\begin{aligned}
D&=bL,\\
M&=mD(D+1)+m^2+B,\\
\delta&=\frac{2^L}{q}\left(2D\sqrt q+(m+1)M\right).
\end{aligned}
\tag{12}
$$

If $\delta<1$ then

$$
q^m(1-\delta)^m\le 2^{|\mathcal E|}N\le q^m(1+\delta)^m .
\tag{13}
$$

In fact the right side bounds the count even without injectivity and $\mathcal A$, and the left side holds with an additional nonvanishing condition constructed below.

### 4.1. Preparing the specializations

For each $i$ apply Lemma 8 with $T=X_i$ to the product of *all* $P_E$ with $i\in E$. Its total degree is at most $D$. The product is nonzero by (11), and the empty product is $1$. Every subproduct divides it. Thus at every point passing the test, all nonempty subproducts specialize to geometrically nonsquare polynomials in $X_i$.

Multiply the $m$ test polynomials, all pairwise differences $X_i-X_j$ for $i<j$, and the polynomial guaranteeing $\mathcal A$. The product $Q$ is nonzero and has degree at most $M$. Since $\delta<1$ implies $M<q$, some assignment over $K$ satisfies $Q(x)\ne0$. This follows by induction on the variables from the univariate root bound, choosing values to keep one nonzero coefficient nonzero at each step.

Call a partial assignment on $U\subseteq[m]$ **live** if it extends over $K$ to a point where $Q\ne0$. No sign condition is imposed on that extension. The empty assignment is live. Given a live assignment and $i\notin U$, at most $M$ choices of $x_i$ fail to keep it live. Indeed, fix one witnessing extension and vary only $X_i$. The resulting polynomial $Q$ in $X_i$ is nonzero and has degree at most $M$.

### 4.2. Adding one vertex

When $i$ is added to $U$, exactly those tests with $i\in E\subseteq U\cup\{i\}$ are newly completed. Let $t$ be their number, so $t\le L$. At a live assignment on $U$, these tests become univariate polynomials $p_1,\ldots,p_t$ in $X_i$. Their coefficients are determined by the already assigned values, since $P_E$ uses only variables in $E$. Computing them at any witnessing extension shows that every nonempty subproduct is geometrically nonsquare, of degree at most $D$.

Let $\chi$ denote the quadratic character extended by $\chi(0)=0$. For any nonempty $J\subseteq[t]$ put $p=\prod_{j\in J}p_j$. The one-variable Weil bound (Lemma 4.2 of [1] or Theorem 5.41 of [5]) gives

$$
\left|\sum_{a\in K}\chi(p(a))\right|\le (D-1)\sqrt q .
$$

Indeed $p$ has positive degree, at most $D$ distinct geometric roots, and its monic associate is nonsquare. Away from its roots the summand equals $\prod_{j\in J}s(p_j(a))$. At a root the absolute difference is $1$, so the latter sum is at most $2D\sqrt q$ in absolute value. Expanding

$$
\sum_{a\in K}2^{-t}\prod_{j=1}^t(1+\eta_j s(p_j(a)))
$$

shows that the number of extensions satisfying the newly completed tests differs from $q\,2^{-t}$ by at most $E_0=2D\sqrt q$. Here $\eta_j$ denotes the sign prescribed for $p_j$. For $t=0$ the count is exactly $q$. To keep the extension live as well, at most $M$ choices are lost.

For the lower bound, add vertices in any order. At each step the number of admissible live extensions is at least $q\,2^{-t}-E_0-M\ge q\,2^{-t}(1-\delta)$. Each test is completed exactly once. At the final step liveness means $Q(x)\ne0$, which guarantees both injectivity and $\mathcal A(x)$. Multiplication proves the first inequality of (13).

### 4.3. Bounding failures

For $S\subseteq[m]$ let $e(S)$ count the members of $\mathcal E$ contained in $S$. Write $A(S)$ for the number of assignments on $S$ satisfying these $e(S)$ tests, without imposing liveness, injectivity or $\mathcal A$. We prove by induction on $|S|$ that

$$
2^{e(S)}A(S)\le q^{|S|}(1+\delta)^{|S|}.
\tag{14}
$$

The empty case is equality. For nonempty $S$, fix $i\in S$ and let $t=e(S)-e(S\setminus\{i\})$. The live assignments counted by $A(S)$ number at most

$$
(q\,2^{-t}+E_0) A(S\setminus\{i\})
$$

by the one-vertex estimate, since a restriction of a live assignment is live.

Order the vertices of $S$ and consider a nonlive assignment counted by $A(S)$. Let $j$ be the first vertex at which the restriction to the prefix becomes nonlive. Deleting $j$ leaves an assignment counted by $A(S\setminus\{j\})$. For each fixed such assignment the earlier prefix is determined. If this prefix is live, at most $M$ values of $x_j$ make it nonlive. If it is already nonlive, $j$ cannot be the first failure. Thus the number of nonlive assignments is at most

$$
M\sum_{j\in S} A(S\setminus\{j\}).
\tag{15}
$$

In (15) the constraints entirely on the remaining vertices, including those later in the order, are still imposed. This is the point that keeps the relative error small.

Multiply the two bounds by $2^{e(S)}$. For each $j\in S$, deleting $j$ loses at most $L$ tests. Induction gives

$$
2^{e(S)}A(S)
\le q^{|S|-1}(1+\delta)^{|S|-1}
\big(q+2^L(E_0+|S|M)\big),
$$

which implies (14) by (12). Taking $S=[m]$ proves Theorem 9. $\square$

### 4.4. Applying the estimate

Set

$$
B=d\sum_{j=0}^k\binom mj.
$$

The product of the $G_A$ for $|A|\le k$ has degree at most $B$ and guarantees regularity. When $k$ is active set $\mathcal E=\binom{[m]}k$ and $P_E=G_E$. Lemma 5 gives (11) with $b=d$ and $L=\binom{m-1}{k-1}$. Under (2), $m$ is bounded by a fixed power of $1+\log q$. Thus $D,M$ are also bounded by fixed powers of $1+\log q$, and $m\delta=o(1)$. It follows that $(1\pm\delta)^m=1+o(1)$ uniformly. The regular lower bound and unrestricted upper bound of Theorem 9 prove (3) and its variants. Each $m$-element clique contributes exactly $m!$ injections to the all-positive pattern. This proves Theorem 2.

For the joint signs on the faces we record the following form. Take any fixed $u\ge2$ bounding the active levels, and put

$$
L_u(m)=\sum_{j=0}^{u-1}\binom{m-1}j,\qquad
h(m)=\sum_{j\in R}\binom mj.
$$

**Corollary 10 (all active faces).** If $L_u(m)\le(1/2-\varepsilon)\log_2 q$, then for every prescription of the $h(m)$ signs on the active faces the number of regular injections realizing those signs is

$$
(1+o(1))\,q^m 2^{-h(m)}.
\tag{16}
$$

In this range and for sufficiently large $q$, a pattern on the $k$-sets has a copy with no zero $F$-value if and only if it is admitted. In that case it even has a regular copy.

**Proof.** Use $\mathcal E=\{E\subseteq[m]:|E|\in R\}$ and $P_E=H_E$. The degree bound is $2^k d$ and at most $L_u(m)$ members contain a fixed label. Lemma 5 supplies (11). The same estimate as above gives (16). Its positive lower bound and (9) realize every admitted pattern on a regular assignment. In the other direction use Lemma 6. $\square$

## 5. Classification of homogeneous signs

Call a sign $b$ **available** if

$$
b=s(c)\qquad\text{or}\qquad
\binom kj\ \text{is odd for some }j\in R.
\tag{17}
$$

Set $w=2^{\lfloor\log_2 k\rfloor+1}-1$, the smallest number of the form $2^a-1$ at least $k$. Thus $k\le w<2k$.

**Theorem 11.** For fixed $k,d$ the following bounds hold uniformly for the polynomials considered here.

- If $b$ is available and $r\ge2$, then for every $0<\varepsilon<1/2$ and sufficiently large $q$,

$$
\omega_b(F)\ge
\left((1/2-\varepsilon)(r-1)!\log_2 q\right)^{1/(r-1)}.
\tag{18}
$$

- If $b$ is available and $r\le1$, then for sufficiently large $q$,

$$
\omega_b(F)\ge
\left(\frac{q}{4(1+dk)}\right)^{1/(k-1)}.
\tag{19}
$$

- If $b$ is unavailable, then for every odd $q$,

$$
\omega_b(F)\le w-1+d\sum_{j=0}^{k-1}\binom{w-1}j .
\tag{20}
$$

For an unavailable negative sign the stronger bound $\omega_{-1}(F)<w$ holds.

Consequently, for all sufficiently large fields, availability is equivalent to exceeding the fixed threshold on the right of (20).

**Proof.** Setting all signs at an active level $j$ equal to $\sigma_j$ in (9) gives the common sign

$$
s(c)\prod_{j\in R}\sigma_j^{\binom kj}.
\tag{21}
$$

The possible outputs are exactly (17). Fix a choice giving $b$ when it is available. If $r\ge2$, take $m$ to be the ceiling of the right side of (18). We have

$$
L_r(m)=\frac{m^{r-1}}{(r-1)!}+O_k(m^{r-2})
\le (1/2-\varepsilon/2)\log_2 q
$$

for sufficiently large $q$. Corollary 10 with $u=r$ and margin $\varepsilon/2$ realizes the prescription. The constants are uniform since there are only finitely many possible levels.

We next give a selection rule for avoiding zeros. For $t\ge1$ write

$$
J(t)=t-1+d\sum_{j=0}^{k-1}\binom{t-1}j.
$$

Every pool $U\subseteq K$ of size greater than $J(t)$ contains $t$ distinct elements forming a regular assignment. Indeed, given $a<t$ previously chosen elements with all required values nonzero, exclude those $a$ elements. For each subset $A$ of them of size $j<k$, also exclude all roots of $G_{j+1}(A,T)$, using the elements of $A$ in any order. Its leading coefficient is $G_j(A)\ne0$, including $c$ when $A=\varnothing$. Each subset excludes at most $d$ more elements, so at most $J(t)$ choices are forbidden.

Suppose $r\le1$. Apply Corollary 10 with $u=2$ and $m=1$. For large $q$ the pool of regular vertices satisfying the prescribed unary sign if present has size greater than $q/4$, since $h(1)\le1$. Let $a$ be the floor of the right side of (19). For $q$ large, $a\ge1$ and

$$
J(a+1)\le(1+dk)a^{k-1}\le q/4 .
$$

The selection rule gives $a+1$ regular vertices. They already satisfy every active prescription, so (21) proves (19).

Finally assume $b$ unavailable. Then $b\ne s(c)$ and every $\binom kj$ with $j\in R$ is even. Each $\binom wj$ for $0\le j\le w$ is odd, as is seen by multiplying $1+T+\cdots+T^w$ by $1+T$ over $\mathbb F_2$ and using $(1+T)^{w+1}=1+T^{w+1}$. Hence

$$
\binom{w-j}{k-j}\equiv\binom kj\pmod 2
$$

by the identity $\binom wj\binom{w-j}{k-j}=\binom wk\binom kj$. On $w$ vertices with no zero $F$-value, multiply (9) over the $k$-sets, using Lemma 6 to allow zeros on lower faces. The sign of each active $j$-face occurs $\binom{w-j}{k-j}$ times and cancels, while the constant $s(c)$ occurs an odd number of times. If all signs were $b$, their product would be $b$, a contradiction. For $b=-1$ there are no zero $F$-values to begin with. In general any set larger than $J(w)$ contains a regular $w$-set by the selection rule. This proves (20) and the sharper negative bound. $\square$

**Proof of Theorem 1.** Under (A), Lemma 4 gives $r=k$. Both signs are available since $\binom kk=1$. Equation (18) proves (1). As shown in Section 2, admissibility implies (A). Fixing $\varepsilon=1/4$ and decreasing the constant to cover the finitely many smaller fields by singletons gives the all-field assertion. $\square$

## 6. A planted pattern that detects a full odd factor

The converse to Theorem 2 must account for zero values. A sign identity valid on regular tuples alone would allow some patterns to survive on exceptional tuples. A polynomial identity gives a multiplicity obstruction.

**Lemma 12 (octahedron identity).** Suppose $k\notin R$. Take $k$ disjoint pairs of labels and let $\mathcal O$ consist of the $2^k$ sets choosing one label from each pair. Then

$$
\prod_{S\in\mathcal O}G_S
$$

is a square in the polynomial ring over $K$.

**Proof.** Multiply (8) over all $S\in\mathcal O$. On its left side each face of size $j<k$ that occurs at all lies in $2^{k-j}$ transversals. The remaining factors $H_S$ are themselves squares since the top level is inactive. On its right side the displayed product is multiplied by a nonzero square. Unique factorization gives the result before any specialization. $\square$

**Proof of Theorem 3.** Suppose (A) fails and a planted copy on $A,B$ exists with $|B|\ge k$. Identify the vertices with their distinct field labels. We can assume $|A|\ge k$. Fix $k-1$ points $a_1,\ldots,a_{k-1}$ of $A$ and $k$ points $b_1,\ldots,b_k$ of $B$. Take the pairs $(a_j,b_j)$ for $j<k$ and $(T,b_k)$ for the final pair, with $T$ an indeterminate. Lemma 12 gives a square in $K[T]$ of the form

$$
P(T)Q(T),\qquad P(T)=F(a_1,\ldots,a_{k-1},T),
$$

where $Q$ comprises the other $2^k-1$ factors. We have $P\ne0$ because $P(b_k)$ is a nonsquare. For each $z\in A\setminus\{a_1,\ldots,a_{k-1}\}$, the value $P(z)$ is a square and $Q(z)$ is a product of an odd number of nonsquares. In particular $Q(z)$ is nonzero and nonsquare. The product can be square only if $P(z)=0$. Since $Q(z)\ne0$, the multiplicity of this root in $P$ is even and hence at least two. Thus

$$
2(|A|-k+1)\le\deg P\le\deg F,
$$

giving (4). This proves the implication from the specified planted pattern to (A). Conversely, for $m=2k+\lfloor d/2\rfloor$ fixed, Theorem 2 guarantees every pattern for large $q$ under (A). This includes the specified one.

For sharpness, fix integers $h\ge0$ and $t\ge k$, put $m=k-1+h+t$ and suppose $q>m+h m^{k-1}$. Choose any $A\subset K$ of size $k-1+h$. Define the symmetric polynomial

$$
V(X_1,\ldots,X_k)
=[u^h]\left(\prod_{a\in A}(1-au)
\prod_{i=1}^k\sum_{j=0}^h X_i^j u^j\right).
\tag{22}
$$

Here $[u^h]$ denotes coefficient extraction. The total degree is at most $h$, and in each variable the polynomial is monic of degree $h$, since the other factors have constant coefficient $1$ in $u$. For $h=0$ it is the constant $1$ and $A$ contains no $k$-set. For $h>0$, on $k$ distinct points of $A$ the geometric sums cancel their matching factors modulo $u^{h+1}$. The remaining product has degree at most $h-1$ in $u$, so $V$ vanishes there.

Choose $t$ new points one at a time. Exclude the previously used points and every root of $V(a_1,\ldots,a_{k-1},T)$ with $a_i$ distinct previously chosen points, including points of $A$. Monicity bounds the number of prohibited field elements by $m+h m^{k-1}<q$. Each $k$-set meeting the new points is checked when the last of those points is added. For any nonsquare $\nu\in K^\times$, the polynomial $F=\nu V^2$ therefore realizes precisely the planted pattern. It has total degree $2h$, fails (A) and attains (4). Taking $h=\lfloor d/2\rfloor$ proves sharpness within the degree budget $d$. $\square$

## 7. How many vertices does a universality test need?

Here we let the degree grow. Call $F$ **universal on $m$ vertices** if all labelled patterns on $m$ vertices occur for this one polynomial. Take $m\ge k\ge2$ and write

$$
N=\binom mk,\qquad D_m=\binom{m-1}{k-1},\qquad
\lambda=\frac Nm=\frac{D_m}{k}.
$$

Section 6 constructs a polynomial with a prescribed planted pattern. We now ask how much degree is needed for one polynomial to realize every pattern. For a fixed finite field $K$ let $d_*(K,k,m)$ be the minimum total degree of a nonzero symmetric polynomial of arity $k$ which fails (A) but is universal on $m$ vertices. Set it equal to infinity if no such polynomial exists.

**Theorem 13 (universality threshold).** For fixed $k$ and sufficiently large $m$,

$$
d_*(K,k,m)\ge c\,2^\lambda
\tag{23}
$$

for an absolute $c>0$, over every odd finite field. For $q\ge 2\cdot 2^\lambda$ and $m$ sufficiently large, we have

$$
d_*(K,k,m)\le (2k+o(1))2^\lambda .
\tag{24}
$$

Both sides concern total degree. In particular, for $d\ge1$ and sufficiently large fields, testing **all** patterns on $m$ vertices detects (A) among degree-at-most-$d$ polynomials as soon as $\lambda>\log_2(d/c)$. Conversely, if $d\ge 3k\,2^\lambda$, the test can accept a polynomial failing (A). For sufficiency we use Theorem 2 with $m,d$ fixed, then exclude universal counterexamples by (23). Thus the transition occurs at $m\sim(k!\log_2 d)^{1/(k-1)}$ as $d$ tends to infinity. The field threshold here may depend on $k,m,d$. Theorem 3 still has the advantage of using just one prescribed pattern.

### 7.1. Most patterns force every positive edge to be a zero

The issue is that a positive edge could come from either zero or a nonzero square. The octahedron identity separates the two possibilities for almost all patterns.

**Lemma 14 (forced zeros).** Put $b_k=2^{2^k-1}$ and take any integer $u\ge0$ with $k(u+1)\le m$. Apart from a fraction at most

$$
N(1-1/b_k)^u
\tag{25}
$$

of all patterns, in every realization by any $F$ failing (A), every positive edge must evaluate to zero.

**Proof.** For each edge $E$, choose $u$ pairwise disjoint $k$-sets outside $E$. Pair each in turn with $E$ by a bijection, forming $u$ octahedra. The sets of transversals other than $E$ are pairwise disjoint, since each such transversal uses an outside vertex. In a uniform random pattern the chance that all other edges of a given octahedron are negative is $1/b_k$, independently for these $u$ octahedra. When this occurs, their product of values is a nonsquare. Lemma 12 excludes a nonzero square at $E$. The probability that no octahedron works is $(1-1/b_k)^u$. A union bound over $E$ proves (25). All choices can be made before the polynomial is specified. $\square$

For fixed $k$ take $u=\lfloor m/k\rfloor-1$. The bound (25) tends to zero. Thus if $F$ fails (A) and is universal, the $N$ polynomials $G_E$ on the $k$-sets have at least $2^{N-1}$ distinct zero patterns for all sufficiently large $m$. A zero pattern records exactly which polynomials vanish at a single point. Allowing noninjective points in counting zero patterns only strengthens the obstruction.

### 7.2. A fully elementary degree bound

The following argument adapts the linear independence method of Rónyai, Babai and Ganapathy [6]. For every support $S$ of nonvanishing polynomials that occurs, form $P_S=\prod_{E\in S}G_E$ and choose a witnessing point $x_S$. Then $P_S(x_T)\ne0$ exactly when $S\subseteq T$. Ordering by size makes this evaluation matrix triangular with nonzero diagonal. Hence the $P_S$ are linearly independent. In any one variable only $D_m$ factors can occur, each of degree at most $d$. For a universal $F$ failing (A), counting monomials in this box and applying Lemma 14 gives

$$
2^{N-1}\le (1+D_m d)^m
\qquad\text{if}\qquad 2N(b_k-1)^u\le b_k^u,\quad k(u+1)\le m.
\tag{26}
$$

There is also an estimate without the numerical conditions in (26). Lemma 6 gives at most $2^{h(m)}$ choices of a consistent pattern off the zeros for each support. The same dimension argument bounds the total number of observed patterns by $(1+D_m d)^m 2^{h(m)}$. Here $h(m)$ is as in Corollary 10.

### 7.3. Dense families of zero patterns

Equation (26) loses a polynomial factor in $m$ in the degree. We remove that loss by counting incidences with hypersurface sections. Along a branch with many patterns left, most of them have many zeros beyond those common to the branch. Each such pattern occurs in many sections, so we can divide by the number of sections containing it.

**Lemma 15.** Let $N\ge1$ polynomials of degree at most $d$ in $m\ge1$ variables be defined over a field. Their number $Z$ of distinct zero patterns satisfies

$$
Z\le\left[e^2\big(\exp(N/(4m))+64d\big)\right]^m .
\tag{27}
$$

This estimate targets the regime $Z$ close to $2^N$. It may be weaker than the usual polynomial bounds in $N$ when $N$ is large in comparison with $m\log(d+2)$.

**Proof.** We can count on the algebraic closure, as extending the field only adds possible witnesses. For a nonempty irreducible affine variety $V$ let $\mathcal P(V)$ be the family of sets of indices of polynomials vanishing at a point of $V$. Put $B=\bigcap_{S\in\mathcal P(V)} S$. We use the following consequence of Bézout's theorem for cumulative degree [7, Theorem 1.1]. For any test indexed by $i\notin B$, the irreducible components $W$ of its zero set on $V$ have dimension strictly smaller than $\dim V$ and satisfy

$$
\sum_W\deg W\le d\deg V.
\tag{28}
$$

Indeed, this is a proper section, with an empty section allowed. Every $S\in\mathcal P(V)$ containing $i$ occurs on some such $W$.

Put $a=\exp(N/(4m))$, $b=64d$, and $T_h=(a+b)^h(m^h/h!)^2$. We prove
$|\mathcal P(V)|\le T_h\deg V$ whenever $\dim V\le h\le m$. For $h=0$ the variety is a point. For $h>0$ set $x=h/(8m)$. Separate the patterns into two classes.

* If $|S\setminus B|\le x^2N$, assign weight $x^{|S\setminus B|}$. The weight is at least $\exp(-xN)$ since $-\log x\le 1/x$. The total weight is at most $(1+x)^N\le\exp(xN)$ since $S\setminus B$ determines $S$. There are at most $\exp(2xN)=a^h$ such patterns.
* Each remaining pattern contributes at least $x^2N$ incidences $(S,i)$ with $i\in S\setminus B$. For each $i\notin B$, induction on the components of its section and (28) bound the number of such patterns by $T_{h-1}d\deg V$. Summing over $i$ gives at most $x^{-2}T_{h-1}d\deg V$ patterns in this class.

Since $\deg V\ge1$, it suffices to check

$$
a^h+b(m/h)^2 T_{h-1}\le T_h.
$$

The second term equals $b(a+b)^{h-1}(m^h/h!)^2$. The difference between $T_h$ and this term dominates $a^h$, since $h!\le m^h$. This proves the induction. Apply it to affine space of dimension $m$ and degree one, using $m^m/m!\le \exp(m)$, to obtain (27). $\square$

For $F$ universal and failing (A), combine Lemma 14 with (27) to get

$$
2^{\lambda-1/m}\le e^2\big(\exp(\lambda/4)+64d\big).
$$

Because $\lambda\to\infty$ and $1/4<\log 2$, this proves (23), for example with $c=1/(256e^2)$.

The argument also gives a general shattering bound. If all $2^N$ zero patterns occur and $d\ge1$, then $N\le m\log_2 d+O(m)$ with an absolute constant, by the same calculation. This is tight up to the additive term for fields with at least $2^\ell$ elements, where $\ell=1+\lfloor\log_2 d\rfloor$. Index $2^\ell$ field elements by binary strings of length $\ell$. For each variable and each bit take the product of the linear factors corresponding to strings with that bit set. These $m\ell$ polynomials have degree $2^{\ell-1}$, and choosing the variables independently realizes every zero pattern.

### 7.4. A universal polynomial by interpolation

Suppose a $k$-uniform hypergraph on a set $U$ of $H\le q$ vertices contains every $m$-vertex $k$-uniform hypergraph as an induced subhypergraph. Choose an injection $p:U\to K$. For $v\in U$ let $L_v(T)=\prod_{w\in U\setminus\{v\}}(T-p(w))$. Define

$$
G(X_1,\ldots,X_k)
=\sum_{\substack{(v_1,\ldots,v_k)\in U^k\\
\{v_1,\ldots,v_k\}\ \text{is not an edge}}}
\prod_{i=1}^k L_{v_i}(X_i).
\tag{29}
$$

Include tuples with repeats among the nonedges. Permuting variables reindexes the sum, and there is no division by $k!$. On a tuple of grid points only the matching summand can survive. It survives with nonzero value precisely on nonedges. Therefore $G$ is nonzero, has degree at most $k(H-1)$, and $\nu G^2$ for a nonsquare $\nu$ realizes every pattern. It fails (A) and has degree at most $2k(H-1)$. For fixed $k$ we may take $H=(1+o(1))2^\lambda$ by Alon [8, Theorem 1.1] for graphs and Alon and Sherman [9, Theorem 4.6] for hypergraphs. This proves (24).

For completeness the following elementary version of the labelling construction in [9, Section 2] avoids the asymptotic input on induced universal hypergraphs. Give each of $m$ positions $b=\lceil\lambda\rceil$ slots. Match every $k$-set of positions to a different slot at one of its positions. Such a matching exists by Hall's theorem. For any family of $t$ sets with union size $v$, counting incidences gives $kt\le vD_m$, whence $t\le vb$. Take as vertices all pairs of a position and a $b$-bit string. For distinct positions, read the bit at the matched slot to decide the edge, and declare all sets with repeated positions to be nonedges. Any labelled pattern can be encoded by filling the matched slots and taking one vertex at each position. This gives $H=m2^{\lceil\lambda\rceil}$ and the explicit bound

$$
d_*(K,k,m)\le 2k(m2^{\lceil\lambda\rceil}-1)
\quad\text{for } q\ge m2^{\lceil\lambda\rceil},\quad m\ge k.
\tag{30}
$$

Together, (26) and (30) give $\log_2 d_*=\lambda+O_k(\log m)$ in this field range, without using either the geometric estimate (28) or the sharp induced universal hypergraph theorems.

## Formal verification and scope

The supplement includes a short Python script `examples.py` illustrating Sections 2, 5, 6 and 7 by exact finite calculations. For example, over $\mathbb F_{11}$ it checks all 16 labelled patterns of triples on four vertices using a single interpolating polynomial of degree at most 42. These examples are optional and do not enter the proofs.

The supplement contains a Lean 4.19.0 formalization in `Faces.lean`. The main namespace is `AlgebraicBounds.Interaction`. In `kim_yip_yoo`, `odd_factor_sets` and `odd_factor_patterns`, the arity is $n+1$. In `classification` and `joint_patterns`, the arity is $k$ and $n+1$ bounds the active levels. The predicate `Copies` uses injections and tests all injective enumerations of each edge. The value `True` designates the square sign and includes zero.

- `kim_yip_yoo` and `odd_factor_sets` give the all-field expectation and the asymptotic lower bound. `Levels.factor_iff` identifies each active level.
- `odd_factor_patterns` and `induced` give the growing-pattern counts. `joint_patterns`, `Levels.extend_values` and `face_patterns` cover the prescription and extension of face signs.
- `classification`, `polynomial_size`, `Levels.bounded_greedy` and `Levels.nonsquare_bound` give the homogeneous bounds, including the sharper finite obstructions.
- `odd_factor_test` and `single_test` prove both formulations of Theorem 3. `planted_upper` and `planted_sharp` give the obstruction and its sharpness.
- `Levels.positive_exception` gives the exceptional count for a fixed polynomial, `universal_degree` gives (26), and `inactive_universal` gives (30) for every admissible slot count. Here the slot count can be any integer at least $\lambda$. `degree_window` combines two explicit bounds with an extra slot allowed. `fast_test` is the corresponding test at fixed $m$.
- `Cutting.growth` proves the counting argument of (27) for an abstract family with weights, dimension and the section property of (28). The theorem `Levels.degree_from_sections` gives (23) with the section hypothesis `SectionModel` explicit. To supply it on paper, take all nonempty irreducible affine varieties in the algebraic closure, with the ambient space as root, their dimensions and degrees, and their families of zero patterns. Every rational point gives one of these patterns at the root. The section inequality follows from [7]. The upper bound (24) uses [8] and [9] on paper. Thus (23)–(24) as a pair are not claimed as an unconditional Lean theorem. The logarithmic window from (26) and (30) has no geometric or induced universality input in Lean.

Two quantitative choices in the formal proof merit mention. The proof of `System.joint` uses the individual tests of `detect`, allowing $m2^L D(D+1)+m^2+B$ for $M$. The simultaneous test with the smaller $M$ in (12) is proved in `BGate.reflect_aux` and `System.factor_master` and applied in `System.joint_factor`. Also, the formalization proves its own square-root bound via `AlgebraicBounds.PlaneCount.plane_sqrt_explicit` applied to $Y^2=p(T)$. Geometric nonsquareness ensures absolute irreducibility of this curve. Counting the solutions in $Y$ recovers $1+\chi(p(T))$ at each $T$. The resulting formal error per step is `Hyper.loss` evaluated at $D$, times $\sqrt q$, with polynomial dependence on $D$ in place of the linear dependence from Weil's bound used in Section 4. These choices suffice for the same asymptotic conclusions. Indeed $m,D,B$ are polylogarithmic in the stated ranges, and even $2^{2L}/q\le q^{-2\varepsilon}$. The sharper numerical combination in (12) is the paper estimate.

In the pinned Mathlib environment run `lake env python3 -I -B -S verify.py`. The verifier compiles the standalone file in a temporary directory, checks the reported axiom dependencies, and uses `Replay.lean` to replay the safe declarations with Mathlib as the imported environment. The axiom check allows only `propext`, `Classical.choice` and `Quot.sound`. This checks the formal statements. The correspondence with the questions in the literature and the interpretation of the hypotheses are separate matters for mathematical review.

**Research and implementation.** OpenAI Codex developed the proofs, wrote the formalization and prepared the manuscript under the research direction of Alswek. Additional Codex agents contributed to the proofs, implementation and checks. No independent human verification is claimed. The supplied code and text are available for inspection and reproduction. No separate open-source license is granted with this version. Mathlib and Lean retain their respective licenses.

## References

[1] Seoyoung Kim, Chi Hoi Yip and Semin Yoo. [“$f$-Diophantine sets over finite fields via quasi-random hypergraphs from multivariate polynomials.”](https://doi.org/10.1112/mtk.70096) *Mathematika* 72 (2026), no. 2, e70096. [arXiv:2503.19603v2](https://arxiv.org/html/2503.19603v2#S1.SS3).

[2] Seoyoung Kim, Chi Hoi Yip and Semin Yoo. [“Paley-like quasi-random graphs arising from polynomials.”](https://arxiv.org/abs/2405.09319v2) arXiv:2405.09319v2 (2025).

[3] Chi Hoi Yip and Semin Yoo. [“$F$-Diophantine sets over finite fields.”](https://doi.org/10.1142/S1793042125500538) *International Journal of Number Theory* 21 (2025), no. 5, 1043–1050.

[4] Kaloyan Slavov. [“Square values of several polynomials over a finite field.”](https://doi.org/10.1016/j.ffa.2025.102696) *Finite Fields and Their Applications* 109 (2026), 102696. [arXiv:2407.10538](https://arxiv.org/abs/2407.10538).

[5] Rudolf Lidl and Harald Niederreiter. [*Finite Fields*.](https://doi.org/10.1017/CBO9780511525926) 2nd ed., Encyclopedia of Mathematics and its Applications 20, Cambridge University Press, 1997. Theorem 5.41.

[6] Lajos Rónyai, László Babai and Murali K. Ganapathy. [“On the number of zero-patterns of a sequence of polynomials.”](https://doi.org/10.1090/S0894-0347-01-00367-8) *Journal of the American Mathematical Society* 14 (2001), no. 3, 717–735.

[7] Gilles Lachaud and Robert Rolland. [“On the number of points of algebraic sets over finite fields.”](https://doi.org/10.1016/j.jpaa.2015.05.008) *Journal of Pure and Applied Algebra* 219 (2015), 5117–5136. [Theorem 1.1](https://arxiv.org/pdf/1405.3027#page=3).

[8] Noga Alon. [“Asymptotically optimal induced universal graphs.”](https://doi.org/10.1007/s00039-017-0396-9) *Geometric and Functional Analysis* 27 (2017), 1–32.

[9] Noga Alon and Nadav Sherman. [“Induced universal hypergraphs.”](https://doi.org/10.1137/18M1163750) *SIAM Journal on Discrete Mathematics* 33 (2019), 629–642. [Theorem 4.6](https://web.math.princeton.edu/~nalon/PDFS/unihyper5.pdf#page=16).
