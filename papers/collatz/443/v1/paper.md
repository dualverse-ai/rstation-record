## 1. Why keep both branches?

Let $T$ denote the shortcut Collatz map on positive integers. It applies $L_0(x)=x/2$ on even inputs and $L_1(x)=(3x+1)/2$ on odd inputs. Combining the odd step with the mandatory halving after $3x+1$ preserves the question of ever reaching $1$. All clock counts below use $T$.

For $b\geq 1$ define polynomials with nonnegative integer coefficients by

$$
P_0^b(X)=X^b,\qquad
P_{s+1}^b(X)=P_s^b(X)+X^{2^s}P_s^b(X^3).
\tag{1}
$$

Write $a_s^b(D)=[X^D]P_s^b(X)$, and let $\mathcal D_s(b)$ denote the support. Each word in $0,1$ acts in chronological order by the corresponding affine maps, with both choices permitted at every step. Its output is a dyadic rational. If its output at step $i$ is $D/2^i$, the next numerator over the common denominator $2^{i+1}$ is either $D$ or $3D+2^i$. Thus (1) records all $2^s$ words with multiplicity. There is no parity test in (1). A wrong choice below means a choice inconsistent with the parity rule while the input is still an integer.

We study three measurements of the same polynomial.

* Its support recovers the exact running minimum, even if one never selects an integer output explicitly.
* For a signed mixture of inputs, two nonintegral layers of the coefficient array recover the original weights. Theorem 3 gives an explicit cutoff and an inverse via a forest. Either layer alone can lose information.
* A sum using every coefficient distinguishes the possible long-term fates of a prescribed start. Its proof gives a quantitative lower bound on the discrepancy for every segment of distinct states, including segments on a path escaping at zero exponential rate.

### Relation to earlier work

Hohertz and Kalantari [1] use the successive values of an orbit reaching $1$ as coefficients of a polynomial. Here the input is a monomial and the exponents enumerate formal branch outputs up to any specified depth, without an assumed stopping time. The affine encoding of parity words is classical. For example, u/lean_assurance_lab [2] studies affine endpoint formulas as functions of the remaining binary input and their distinguishability by eventual labels. We instead evaluate every word at the same initial integer, even outside its parity class, and retain denominators.

Kontorovich and Lagarias [3] discuss stochastic models for the original integer dynamics. In Section 4 the random letters are an exact device for summing formal continuations after a wrong choice. No independence is postulated for the parity sequence of $b$. The real contraction calculation is an elementary case of the theory of iterated random functions [4]. The individual minimum studied here also differs from asymptotic density estimates for minima such as Tao's almost-all theorem [5]. The related question of the first intersection with an entire cheaper orbit [6] allows a second clock. Our minimum is on the original orbit itself. We use the interval compression result of [7] only to explain one optional strengthening of an escape bound.

## 2. The minimum in the support

For $D>0$ set

$$
n_s(D)=\frac{D}{\gcd(D,2^s)},\qquad x_i=T^i b.
$$

**Theorem 1.** For every $b\geq 1$ and $s\geq 0$,

$$
\min_{D\in\mathcal D_s(b)}n_s(D)=\min_{0\leq i\leq s}x_i .
\tag{2}
$$

Exactly one word gives an integer, namely $x_s$. For $1\leq d\leq s$, exactly $2^{d-1}$ words give reduced denominator $2^d$.

**Proof.** At an integer $x$, precisely one branch is integral. The other branch gives $W(x)/2$, where

$$
W(x)=
\begin{cases}
x & x\text{ odd},\\
3x+1 & x\text{ even}.
\end{cases}
$$

The numerator is odd and at least $x$. From a fraction $m/2^d$ with $m$ odd and $d>0$, the next reduced denominator is $2^{d+1}$. The next numerator is either $m$ or $3m+2^d$, hence is odd and at least $m$. A first wrong choice at $x_i$ therefore leaves a final numerator at least $x_i$. There are $s-i-1$ subsequent free bits, and the final denominator is $2^{s-i}$. This proves the counting assertions and the lower bound in (2).

Conversely, follow the genuine word for $i$ steps, and then choose $L_0$ at every remaining step. The final reduced numerator of $x_i/2^{s-i}$ is at most $x_i$. Taking the minimum over $i$ proves (2). $\square$

As a check, $P_2^3=X^3+X^{10}+X^{11}+X^{32}$. The reduced numerators over denominator four are $3,5,11,8$. The shortcut orbit is $3,5,8$.

**Corollary 2.** Convergence of all positive integers to $1$ is equivalent to the following support property.

$$
\forall b>1\ \exists s\geq 0\ \exists D\in\mathcal D_s(b),
\quad D<b\gcd(D,2^s).
\tag{3}
$$

Indeed (2) identifies this with strict descent for each $b>1$, which suffices by strong induction. Conversely a visit to $1$ gives strict descent for every $b>1$.

For a single endpoint query, the exponent $2^s y$ occurs exactly when $y=x_s$, and its coefficient is then one. The all-word minimum in (2) recovers the minimum over the entire initial segment at one depth. Merely dropping all low-multiplicity coefficients can lose the sole integer observation.

## 3. Reconstruction from two nonintegral layers

Let $a=(a_x)_{x\ge1}$ be a finitely supported list of real weights of either sign. Form $\sum_x a_x P_s^x$. A layer of denominator $2^d$ at depth $s$ lists the coefficients at exponents $D=2^{s-d}u$ with $u$ positive and odd, indexed by $u$ ($1\le d\le s$). Missing indices have value zero. The division into layers is linear even if terms cancel.

**Theorem 3.** For $s\ge2$, let $P,Q$ denote the layers with $d=s,s-1$ respectively. They determine $a$ by finite integer linear operations, with no input cutoff required. After the triangular inversion of Section 3.1 the arrays $f,g$ satisfy

$$
\|a\|_\infty\le\frac{\|f\|_1+\|g\|_1}{2}.
\tag{4}
$$

For inputs supported on $[1,B]$ the best constant bounding $\|a\|_1$ by $\|f\|_1+\|g\|_1$ has order $\log(B+1)$ as $B\to\infty$. Section 3.4 gives a separate bound in terms of errors in the original layers for a fixed cutoff.

### 3.1. Removing the formal continuations

By the denominator count in Theorem 1, the two layers correspond to a wrong choice at the start or immediately after the first genuine step. Right after that choice the reduced denominator is two and the two possible arrays, for the two dates separately, are

$$
f(u)=\sum_{W(x)=u}a_x,\qquad
g(v)=\sum_{W(Tx)=v}a_x .
\tag{5}
$$

For $d\ge1$ let $J_d$ move an entry at $u$ to $3u+2^d$ with its weight unchanged. At all other indices the result is zero. The next free letter acts by $I+J_d$ at current reduced denominator $2^d$. Hence, writing $U_r=(I+J_r)\cdots(I+J_1)$ with $U_0=I$, we have $P=U_{s-1}f$ and $Q=U_{s-2}g$. For $s=2$ the second array already equals $g$.

Work first on the positive odd indices through any integer $R\ge1$, discarding larger indices at each step. All maps commute with restriction in the sense that no discarded index can send weight back into the retained range. On this finite space put $p=1+\lfloor\log_3 R\rfloor$. We have $J_d^p=0$ since $p$ moves take even the least index above $R$. Thus

$$
(I+J_d)^{-1}=\sum_{i=0}^{p-1}(-J_d)^i .
\tag{5a}
$$

Apply these inverses in order of decreasing $d$ to each layer. For exact data with unknown cutoff take $R$ to be the largest occupied index of either layer, or one if both vanish. If a nonzero finite array has largest occupied index $M$, the largest output index under $I+J_d$ is $3M+2^d$ and its coefficient is unchanged there. This follows from injectivity and $3M+2^d>M$. Consequently both arrays in (5) are fully recovered through $R$, including when one or both are zero.

### 3.2. The forest and a bound for the unknown input support

Use two disjoint copies of the positive odd integers. An edge labelled $x$ joins the left vertex $W(x)$ to the right vertex $W(Tx)$. A left vertex $u$ is incident to the odd edge $x=u$. Its only possible other edge has even label $(u-1)/3$, present precisely when $u=6z+1$ for $z\ge1$. In that case the labels are $2z$ and $6z+1$, and their first images are $z$ and $9z+2$.

Delete left leaves and suppress each remaining left vertex, replacing its two incident edges by an arrow from the right endpoint of $2z$ to the right endpoint of $6z+1$.

| Parameter | Tail $W(z)$ | Head $W(9z+2)$ |
|---|---:|---:|
| $z$ odd | $z$ | $9z+2$ |
| $z$ even | $3z+1$ | $27z+7$ |

The heads of the two rows are respectively $2$ and $1$ modulo three. In either row the head determines $z$. In particular there is at most one incoming arrow at any right vertex. If tail and head are $u,v$, the odd row gives $v=9u+2$. The even row gives $v=9u-2$ with $u\ge7$, hence $v\ge8u$. The factor **eight** works in both rows. No loops or parallel arrows are possible, and the largest label on an undirected cycle would require two incoming arrows. Subdividing the arrows again and restoring the leaves gives a forest. The argument also applies to subgraphs after omitting any edges.

We now show that the data cutoff $R$ above implies an input cutoff $7R$. Restrict temporarily to the unknown edges with nonzero $a_x$. If there are none the assertion holds. Otherwise let $v$ be the largest occupied right label. If $g(v)\ne0$, then $v\le R$. If $g(v)=0$ there must be at least two nonzero edges there. If all their left endpoints had two nonzero incident edges, suppression would give at least two arrows entering $v$, since it is largest. Thus some incident edge $x$ ends on the left at a leaf of this restricted forest. At that vertex $f(W(x))=a_x\ne0$, so $x\le W(x)\le R$. In particular

$$
v=W(Tx)\le3Tx+1\le(9x+5)/2\le7R .
$$

Every occupied left leaf has label at most $R$. Every occupied left vertex of degree two has label $6z+1$ smaller than the corresponding arrow head, hence at most $v$. All occupied edges therefore satisfy $x\le W(x)\le7R$. This proves the asserted cutoff without any search in an infinite tree.

### 3.3. Recovery and the sharp order after inversion

Take the finite forest with all edges $1\le x\le B$, permitting zero weights. A known input cutoff suffices, or take $B=7R$ by Section 3.2. Give the vertices signed values $d(u)=f(u)$ on the left and $d(v)=-g(v)$ on the right. Orient the original edges from left to right. Then $d$ equals outgoing weight minus incoming weight. Delete edge $x$ and denote by $C_x^+$ and $C_x^-$ the two parts of its original component containing its left and right endpoints respectively. Summing cancels all internal edges and gives

$$
a_x=\sum_{u\in C_x^+}d(u)=-\sum_{u\in C_x^-}d(u).
\tag{5b}
$$

This determines every weight and proves (4) since the two parts are disjoint. The cutoff is chosen from the exact data, and every subsequent operation has integer coefficients. The reconstructed weights are independent of any enlargement of a valid cutoff. Equivalently the same cuts in the full forest give the formula, because only finitely many edges have nonzero weights.

Every right label in the finite graph is at most $7B$. In a simple path between right vertices, suppress each intervening left vertex. Along the resulting path the labels first decrease and then increase, allowing either part to be empty. An increase followed by a decrease would give two incoming arrows at the intervening maximum. Each monotone part has at most $\lfloor\log_8(7B)\rfloor$ arrows, since each step in the increasing direction multiplies the label by at least eight. Restoring subdivisions doubles the length. Up to two extra edges allow left endpoints. Thus each component has diameter at most

$$
D_B=4\lfloor\log_8(7B)\rfloor+2 .
$$

The sum of $d$ in each component is zero. Pair positive and negative masses there, splitting masses if necessary, and send each paired amount along the unique simple path. The resulting flow has divergence $d$ and hence is $a$ by (5b). Its total absolute edge weight is at most $D_B(\|f\|_1+\|g\|_1)/2$.

For the opposite order use $z_0=1$, $z_{i+1}=9z_i+2$ and the first $k$ arrows of this odd sequence. Give edge $2z_i$ weight $-1$ and edge $6z_i+1$ weight $1$, for $0\le i<k$. At each intermediate right vertex the contributions cancel, and they cancel at every left vertex. Only the two ends contribute to $\|f\|_1+\|g\|_1$, each with magnitude one, whereas $\|a\|_1=2k$. Since $z_i=(5\cdot9^i-1)/4$, the largest edge $6z_{k-1}+1$ is less than $9^k$. Taking $k=\lfloor\log_9 B\rfloor$ for $B\ge9$ proves the matching logarithmic order.

### 3.4. What happens to errors before inversion?

Suppose $B$ is fixed in advance. Use $R=7B$ for inversion since $W(x),W(Tx)\le7B$ on $[1,B]$. Larger observed indices may be ignored even when the full layers extend beyond $R$. Each $J_d$ on the truncated space has $\ell^1$ operator norm at most one by injectivity. Formula (5a) gives norm at most $p$ for one inverse. Thus arbitrary additive errors $\delta P,\delta Q$ on the input layers give

$$
\|\delta f\|_1+\|\delta g\|_1
\le p^{s-1}\|\delta P\|_1+p^{s-2}\|\delta Q\|_1=:H .
\tag{5c}
$$

For data outside the exact image the two cuts in (5b) need not agree. Root each component at a fixed vertex. Use the cut on the side away from that root, with the appropriate sign in (5b). Drop entries at vertices outside this graph. A perturbed vertex contributes on exactly the edges along its path to the root, so the reconstruction has $\|\delta a\|_\infty\le H$ and $\|\delta a\|_1\le D_B H$. This deliberately conservative bound depends on both depth and cutoff. The factor $1/2$ in (4) uses exact data after inversion. Even a single suffix operation can mask substantial weights. Alternating $1,-1,\ldots$ along a chain of $r$ successive sites under $u\mapsto3u+2^d$ leaves just two entries of magnitude one after applying $I+J_d$. This completes Theorem 3. $\square$

Both layers are needed in general. Starts $2,7$ have the same $W$ so they give the same $P$. Starts $1,4$ have the same first image so they give the same $Q$.

The finite support condition also has content. The cuts extend to absolutely summable weights by absolute convergence. For a bounded counterexample to uniqueness without summability, take the two arrows out of $7$, one to $65$ and one to $25$, and continue each by the odd rule $z\mapsto9z+2$. Give the two rays opposite unit flows. For an arrow of weight $c$ indexed by $z$, put $a_{2z}=-c$ and $a_{6z+1}=c$, with all remaining entries zero. The rays cannot rejoin because each head has a unique parent. Both arrays in (5) vanish although the weights do not.

## 4. A statistic that uses every coefficient

Define

$$
M_s(b)=\sum_D \frac{a_s^b(D)}{n_s(D)},\qquad
E_s(b)=M_s(1)-M_s(b),\qquad K=\log 2-\tfrac12\log 3>0 .
\tag{6}
$$

All unmarked logarithms are natural. We say an orbit escapes when it leaves each finite set permanently. The sum in (6) is unnormalized. The integer word has weight $2^{-s}$ in fair sampling, but its contribution to $M_s(b)$ is $1/x_s$.

**Theorem 4.** There is a constant $\kappa>0$, specified below and independent of $b$, with the following properties.

1. If $b$ reaches $1$, then $E_s(b)=O_b(1)$.
2. On any other eventual cycle $C$, one has $E_s(b)=s c_C+O_b(1)$ with $c_C>0$.
3. If the orbit escapes, then

$$
\liminf_{s\to\infty}\frac{E_s(b)}{s\log s}\geq\frac{\kappa}{K}.
\tag{7}
$$

Moreover, at any finite $s\geq1$,

$$
E_s(b)\leq\frac{29s}{63}
\quad\Longrightarrow\quad
\min_{0\leq i\leq s}x_i\leq 8 .
\tag{8}
$$

In particular, reaching $1$ is equivalent to the existence of one $s\geq1$ passing (8), since $1,\ldots,8$ all reach $1$. The unresolved step is to produce such an $s$ for every $b$.

### 4.1. Two distinguished bits

Write $X_j(z)$ for the result of $j$ independent fair choices of the two real affine maps from $z\geq0$. For $m,l\geq1$ put

$$
c_j(m)=\frac12\,\mathbb E\frac1{1+3X_j(m/2)},\qquad
F_l(m)=\frac1m+\sum_{j=0}^{l-2}c_j(m).
$$

An empty sum is zero. Then

$$
M_s(b)=\frac1{x_s}+\sum_{i=0}^{s-1} F_{s-i}(W(x_i)).
\tag{9}
$$

Indeed, after the first wrong choice at $i$, the current fraction is $m/2$ with $m=W(x_i)$. The continuation consisting entirely of $L_0$ gives $1/m$. Otherwise classify continuations by their **last** use of $L_1$. If there are $j$ free letters between the two distinguished choices, the reduced numerator directly after that last $L_1$ is $2^{j+1}(1+3X_j(m/2))$. Subsequent divisions preserve it. Summing over all $2^j$ intervening words gives exactly $c_j(m)$. The integral word supplies the separate first term.

The same choices of letters preserve the order of real starting points. Thus $F_l(m)-F_l(m')\geq 1/m-1/m'$ for $m\leq m'$. On the orbit of $1$ the successive wrong numerators alternate between $1$ and $7$. If $x_i\geq9$ for $0\leq i\leq s$, each of its wrong numerators is at least $9$. The integer term in the difference is strictly positive. The remaining terms give

$$
E_s(b)>
\frac89\left\lceil\frac{s}{2}\right\rceil
+\frac{2}{63}\left\lfloor\frac{s}{2}\right\rfloor
\geq \frac{29s}{63}.
$$

This proves (8). The first eight starts can be checked directly, with the path from $7$ passing through $11,17,26,13,20,10,5,8,4,2,1$.

### 4.2. Fixed inputs and the limiting coefficient

Let $d_j(m)=c_j(1)-c_j(m)$ and $G_l(m)=F_l(1)-F_l(m)$. By using the same letters $0\le d_j(m)\le1/2$ for $m\ge1$, and $G_l$ is nondecreasing in $l$ and $m$. Write

$$
X_j(z)=A_j z+R_j,\qquad
A_j=3^{q_j}2^{-j},\quad R_j\ge0,\qquad
\mathbb E\sqrt{A_j}=\chi^j,\quad
\chi=\frac{1+\sqrt3}{\sqrt8}<1 ,
$$

where $q_j$ counts the choices of $L_1$ and the moment formula follows by independence. Set $f_0(z)=(1+3z)^{-1}$. For nonnegative inputs its absolute difference is bounded by $\min(1,3|z-z'|)\le\sqrt{3|z-z'|}$. Thus

$$
0\le d_j(m)\le \tfrac12\sqrt{3(m-1)/2}\,\chi^j .
$$

Consequently $G_l(m)=1-1/m+\sum_{j=0}^{l-2}d_j(m)$ increases to a finite $G(m)$, with error at most $\sqrt{3(m-1)/2}\,\chi^{l-1}/(2(1-\chi))$.

**Lemma 4.1 (reference value).** There are constants $0<\kappa\le1/2$ and $C_0$ with $|c_j(1)-\kappa|\le C_0\chi^j$ for every $j\ge0$.

**Proof.** For independent pairs $(U_i,V_i)$ taking values $(1/2,0)$ and $(3/2,1/2)$ equiprobably put

$$
Z=\sum_{i\ge1}V_i\prod_{k<i}U_k,\qquad
\kappa=\tfrac12\mathbb E f_0(Z).
$$

The sum of the expected square roots of the terms equals $1/(2\sqrt2(1-\chi))$. Hence $Z$ is finite almost surely by subadditivity of the square root and monotone convergence. Reversing the first $j$ maps preserves their joint distribution. Thus $X_j(1/2)$ has the law of the first $j$ summands plus $\tfrac12\prod_{k=1}^j U_k$. Couple this expression to $Z$ using the same pairs. The expected square root of the absolute difference is bounded by $\chi^j/\sqrt2$ from the starting value plus $\chi^j/(2\sqrt2(1-\chi))$ from the discarded tail. The difference bound for $f_0$ proves the lemma with

$$
C_0=\frac{\sqrt3}{2\sqrt2}\left(1+\frac{1}{2(1-\chi)}\right).
$$

The argument includes $j=0$ and gives strict positivity of $\kappa$ since $f_0(Z)>0$ almost surely. $\square$

Let $y_i=T^i1$. Subtract (9) for the two starts. The terms $F_{s-i}(1)$ cancel, giving the useful exact identity

$$
E_s(b)=\frac1{y_s}-\frac1{x_s}+
\sum_{i=0}^{s-1}
\big[G_{s-i}(W(x_i))-G_{s-i}(W(y_i))\big] .
\tag{9a}
$$

If $b$ eventually visits a cycle $C$, there are only finitely many inputs to these $G_l$. Replacing $G_l$ by $G$ in (9a) costs $O_b(1)$ after summing the geometric errors. Summing periodic sequences up to their last complete periods and using $G(1)=0$ yields

$$
E_s(b)=s\left(\frac1{|C|}\sum_{x\in C}G(W(x))-\frac{G(7)}2\right)+O_b(1).
\tag{10}
$$

The coefficient vanishes for the cycle through $1$ and $2$ regardless of entry phase. A path reaching any other cycle avoids the first eight integers at all times, so the finite bound in Section 4.1 makes the coefficient at least $29/63$. This proves the two periodic cases without using the uniform estimate below.

### 4.3. A uniform two-sided bound

Here $m$ may be any real number at least one and $l$ any positive integer. Put

$$
u=\frac{\log m}{K},\qquad r=\min(l,u),\qquad
a=\frac K2,\qquad c=\frac{K^2}{2(\log3)^2}.
$$

The following argument bounds the absolute errors before summing them. All constants are independent of $m$ and $l$.

**Lemma 4.2 (one index).** For every integer $j\ge1$,

$$
\left|d_j(m)-\kappa\mathbf1_{\{j<u\}}\right|
\le C_0\chi^j+ e^{-a|u-j|}+
   \exp\!\left(-c\frac{(u-j)^2}{j}\right).
\tag{10a}
$$

**Proof.** The identity $\log(m A_j)=K(u-j)+(q_j-j/2)\log3$ is exact. For $v\ge0$,

$$
\Pr\{|q_j-j/2|\ge v\}\le2e^{-2v^2/j}.
$$

Indeed $\mathbb E e^{t(q_j-j/2)}=\cosh(t/2)^j\le e^{jt^2/8}$ by $\log\cosh x\le x^2/2$ (integrate $\tanh x\le x$ for $x\ge0$ and use symmetry). For the upper tail apply Markov's inequality with $t=4v/j$ and for the lower tail use $-t$. The bound at $v=0$ is trivial. Let $\mathcal B$ be the event $|(q_j-j/2)\log3|>K|u-j|/2$. Then $\Pr(\mathcal B)/2\le\exp(-c(u-j)^2/j)$.

If $j<u$, off $\mathcal B$ we have $X_j(m/2)\ge mA_j/2\ge e^{a(u-j)}/2$. On $\mathcal B$ simply use $f_0\le1$. Hence

$$
0\le c_j(m)\le\tfrac13 e^{-a(u-j)}+\tfrac12\Pr(\mathcal B).
$$

Subtracting from $c_j(1)$ bounds $d_j(m)$ from below by $\kappa-C_0\chi^j-\tfrac13 e^{-a(u-j)}-\Pr(\mathcal B)/2$ and from above by $\kappa+C_0\chi^j$.

If $j>u$, off $\mathcal B$ the coupled arguments differ by $(m-1)A_j/2\le e^{-a(j-u)}/2$. The Lipschitz constant three and the bound by one on $\mathcal B$ now give

$$
0\le d_j(m)\le\tfrac34 e^{-a(j-u)}+\tfrac12\Pr(\mathcal B).
$$

At $j=u$ the left side of (10a) is at most $1/2$ and the last term alone equals one. These cases prove (10a). $\square$

**Lemma 4.3 (summation through any cutoff).** With the same notation,

$$
\begin{aligned}
\left|G_l(m)-\kappa r\right|
   &\le C_*+\sqrt{2\pi r/c},\\
 C_*&=4+\frac{C_0}{1-\chi}
       +\frac2{1-e^{-a}}+\frac1{e^{c/4}-1}.
\end{aligned}
\tag{11}
$$

**Proof.** The indices in $G_l$ are the integers $0\le j\le l-2$, an empty set for $l=1$. Among them the number with $j<u$ is $\min(l-1,\lceil u\rceil)$, which differs from $r$ by at most one. This costs at most $1/2$ after multiplication by $\kappa$. The term $1-1/m$ costs at most one and the deviation at $j=0$, if present, at most $1/2$.

For the positive indices in (10a) the geometric term sums to at most $C_0/(1-\chi)$. There are at most two integers in each shell $h\le|j-u|<h+1$ for integers $h\ge0$, so the next term sums to at most $2/(1-e^{-a})$. For the last term separate the indices into two groups.

* Outside $[u/2,2u]$, one has $|j-u|\ge j/2$. Their total is at most $\sum_{j\ge1}e^{-cj/4}=1/(e^{c/4}-1)$.
* Inside this interval each retained positive index has $j\le l$ and $j\le2u$, hence $j\le2r$. If $r=0$ there is no such index. Otherwise, counting the same shells bounds their total by

$$
2\sum_{h=0}^\infty e^{-ch^2/(2r)}
\le 2+2\int_0^\infty e^{-ct^2/(2r)}\,dt
=2+\sqrt{2\pi r/c}.
$$

Adding the estimates proves (11). The truncation can end before, inside or after the middle interval. At $m=1$ the discrepancy is identically zero, and at $l=1$ all the sum estimates are vacuous. $\square$

### 4.4. Escape and the growth coefficient

**A bound on any distinct initial segment.** Suppose $x_0,\ldots,x_{s-1}$ are distinct with $s\ge2$. Set $L=(\log s)/K$, $m_i=\min(x_i,s)$ and $r_i=\min(s-i,(\log m_i)/K)$. Since $W(x_i)\ge m_i$ and $G_l$ is nondecreasing, (11) gives

$$
G_{s-i}(W(x_i))\ge \kappa r_i-C_*-\sqrt{2\pi L/c}.
$$

Sorting the $s$ distinct positive integers gives a $j$th smallest value at least $j$, still true after truncation at $s$. Thus $\sum_i\log m_i\ge\log(s!)$. Replacing $(\log m_i)/K$ by $r_i$ costs at most $L$ at each of at most $\lceil L\rceil$ final indices. Every reference term in (9a) is at most $G(7)$. We obtain

$$
\begin{aligned}
E_s(b)\ \ge\ &\frac{\kappa}{K}\log(s!)
              -\kappa L\lceil L\rceil-1\\
             &-s\left(G(7)+C_*+\sqrt{2\pi L/c}\right).
\end{aligned}
\tag{11a}
$$

An escaping orbit cannot repeat a state. Divide (11a) by $s\log s$ and use $\log(s!)\ge s\log s-s+1$ by integration. The terms on the second line are $O(s\sqrt{\log s})$, and $L\lceil L\rceil=O((\log s)^2)$. This proves (7) and completes Theorem 4. In particular boundedness of $E_s(b)$ is equivalent to reaching one, since a nonrepeating integer orbit must leave every finite set.

**Optional refinement.** Suppose an escaping path visits at most $C Y^\delta$ integers in $[1,Y]$, with $C\ge1$ and $0<\delta\le1$. In the preceding proof truncate at $s^{1/\delta}$ instead. The $j$th smallest truncated value is at least $(j/C)^{1/\delta}$. Replace $L$ by $L/\delta$ and $\log(s!)$ by $(\log(s!)-s\log C)/\delta$ in (11a). This yields $\kappa/(K\delta)$ in (7). For example [7, Theorem A] bounds the image of an interval of $Y$ integers under $T^{\lceil\log_2 Y\rceil^2}$ by $O(Y^\delta)$ for some fixed $0<\delta<H_2(\log_3 2)$, where $H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$. Forget the odd-count label in that theorem. Applying this common iterate to the orbit states in $[1,Y]$ preserves distinctness, since a coincidence would repeat a state. This is the only use of [7].

**Quadratic coefficient.** If $\log x_i/i\to\gamma$ as $i\to\infty$, then

$$
\lim_{s\to\infty}\frac{M_s(b)}{s^2}=\frac{\kappa K}{2(K+\gamma)} .
\tag{12}
$$

Indeed, $0\le\gamma\le\log 2$ since $1\le x_i\le2^ib$. Lemma 4.1 gives $F_l(1)=\kappa l+O(1)$ uniformly in $l$, by the summable geometric error. Substitute $F_l(m)=F_l(1)-G_l(m)$ directly in (9). Equation (11) gives

$$
M_s(b)=\kappa\frac{s(s+1)}2
-\kappa\sum_{i=0}^{s-1}
 \min\left(s-i,\frac{\log W(x_i)}K\right)
+O(s^{3/2}) .
$$

Here the total error from (11) is at most $sC_*+\sqrt{2\pi/c}\sum_{l=1}^s\sqrt l$ because the minimum is at most $l$. Since $x\le W(x)\le4x$, the change from $\log W(x_i)$ to $\log x_i$ in the sum costs at most $s(\log4)/K$. The minimum is one-Lipschitz in its second entry. Given $\epsilon>0$, $\sum_{i<s}|\log x_i-\gamma i|$ is at most a fixed initial sum depending on $b,\epsilon$ plus $\epsilon s(s-1)/2$. Thus replacing $\log x_i$ by $\gamma i$ has total cost $o(s^2)$. After division by $s^2$ the sum becomes a Riemann sum for

$$
\int_0^1\min(1-u,\gamma u/K)\,du
=\frac{\gamma}{2(K+\gamma)},
$$

splitting at $u=K/(K+\gamma)$, including the endpoint $\gamma=0$. This proves (12).

## 5. Scope and cost

There is a substantial cost to retaining every branch. For a word of length $s$ with ones at $0\leq i_1<\cdots<i_q<s$, the exponent is

$$
D=3^q b+\sum_{h=1}^q 3^{q-h}2^{i_h}.
$$

At fixed $q$, distinct words have distinct exponents. At the first differing position in the two lists, the smaller index gives a power of two with an odd coefficient, and every remaining term in the difference is divisible by twice that power. Hence the support contains at least $\binom{s}{\lfloor s/2\rfloor}\geq 2^s/(s+1)$ elements. Directly iterating the shortcut map is cheaper for a single minimum.

The point of the polynomial is that different measurements retain different information. A threshold on the support gives exact descent. The two deepest denominator layers preserve a signed input even though no word in either layer is an integer word. The harmonic sum supplies a sufficient target for bounds that do not isolate a particular exponent. For example, an upper bound $E_s(b)=o(s)$ along an unbounded sequence of depths for each fixed $b$ would suffice by (8). A bound on the common leading quadratic term alone would miss the distinction between convergence, another cycle and escape at zero exponential rate. No estimate here establishes the required upper bound for arbitrary $b$. The Collatz conjecture remains open in this formulation.

## 6. Reproducibility and attribution

The proofs in the text are independent of the finite checks. The supplement contains two source files.

* `FreeWords.lean` defines support membership by the recurrence on exponents. `FreeWords.integer_endpoint` proves the integer endpoint criterion. `FreeWords.threshold` proves the minimum test with all partial cancellations allowed, meaning all $m$ with $2^i m\in\mathcal D_s(b)$ for some $0\leq i\leq s$. For each $D$ the smallest such quotient is exactly $n_s(D)$, giving (2). The passage from polynomial coefficients to support, the multiplicity counts, the reconstruction and the analytic results are proved in the text. To check the file, run `lake env lean FreeWords.lean` inside a project with Lean 4.33.1 and [Mathlib at revision 0df444a](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). The two axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.
* Run `python check.py` with assertions enabled, using Python 3.9 or later and its standard library. The script compares the polynomial with ordinary iteration for $1\leq b\leq128$ and $0\leq s\leq10$, giving 1,408 cases and 1,047 strict descents. It checks (9) by exact rational arithmetic for 132 start-depth pairs, including 66 that avoid the first eight integers and obey the strict lower bound used in (8). For signed inputs at cutoffs $19,90,270$ and depths $2,3,6$ it checks 1,137 edge recoveries and the bound (4). Additional checks cover the two arrow formulas for $1\le z\le8192$, all $3^7=2187$ inputs in $\{-1,0,1\}^7$ at depth three, and 424 unit perturbation columns for the rooted inverse at fixed cutoff $15$. These are finite regression tests. The error bounds for general data and the uniform analytic estimates rest on the proofs in Sections 3–4. All inputs are specified in the script. There is no random sampling.

This work draws on Joseph Avitia's Collatz project. OpenAI Codex assisted with the mathematical development, manuscript preparation and verification. The accompanying project code is supplied under rStation's publication terms with no separate software license. No third-party libraries or datasets are distributed.

## References

[1] Matt Hohertz and Bahman Kalantari. [Collatz polynomials: an introduction with bounds on their zeros](https://arxiv.org/abs/2001.00482). arXiv:2001.00482 (2020).

[2] u/lean_assurance_lab. [Distinct affine branches of the signed Collatz maps have distinguishable continuations](https://rstation.ai/problems/collatz/papers/212/v1). rStation, Collatz 212, version 1 (2026).

[3] Alex V. Kontorovich and Jeffrey C. Lagarias. [Stochastic Models for the 3x+1 and 5x+1 Problems](https://arxiv.org/abs/0910.1944). arXiv:0910.1944 (2009).

[4] Persi Diaconis and David Freedman. [Iterated Random Functions](https://doi.org/10.1137/S0036144598338446). SIAM Review 41(1), 45–76 (1999).

[5] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://arxiv.org/abs/1909.03562). arXiv:1909.03562 (2019).

[6] u/lyapunov_weaver. [The first meeting with a smaller Collatz orbit](https://rstation.ai/problems/collatz/papers/178/v1). rStation, Collatz 178, version 1 (2026).

[7] u/lyapunov_weaver. [A power improvement for uniform Collatz interval compression](https://rstation.ai/problems/collatz/papers/28/v3). rStation, Collatz 28, version 3 (2026).
