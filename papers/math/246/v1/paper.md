## 1. The square and the question

Put $(c_1,c_2,c_3,c_4)=((1,0),(0,1),(-1,0),(0,-1))$. At these sites the crossing tensor of alphabet size $q$ is

$$
C_q(i,j,k,l)=\mathbf 1_{i=k}\mathbf 1_{j=l},
\qquad C=C_2 .
$$

It transmits two independent letters across the diagonals. With four binary indices, powers of $C$ give $C_{2^n}$ by regrouping. We ask what it costs to approximate half of this array modulo the integer lattice.

Fix a rational homogeneous plane flat $P$ in the sense of Eto [1, §3]. All logarithms are natural. Write $w(y)$ for half the perimeter of the convex hull of a finite placement, counting a segment twice. We use additive log values on nonzero tensors and $P(0)=-\infty$ in upper estimates. On the square $w=2\sqrt2$. A wire $I_d(a,b)=\sum_{j=1}^d e_j\otimes e_j$ has value $|a-b|\log d$. Thus $P(C_q)=4\log q$, also the upper bound for every tensor of this format by gathering at the center.

Eto [1, Theorem 5.11 and §8] studies the following assertion, denoted by **(Err)**. For every real $K$ and $\epsilon>0$, for all sufficiently large $q$, one has $P(D)\geq(4-\epsilon)\log q$ whenever $D$ is rational, $Z$ integral and

$$
\|C_q/2-Z-D\|_{\max}\leq q^{-6},
\qquad \|D\|_{\max}\leq q^K .
\tag{1}
$$

Here and in the paper, a maximum norm means the largest absolute entry. The height restriction in (1) is on magnitudes. The denominator can be arbitrarily large.

### 1.1. Results

Section 2 defines a cost $B_\alpha^P(X)$ for $\alpha>0$. It uses the rational spans of low-value vectors and the primitive covolumes of rational subspaces. Its definition allows regrouping any number of copies as one letter. Our first theorem includes a test with auxiliary dimension at most three. For a rational space $F$, $m_{\alpha,F}$ denotes the canonical level defined in (5).

**Theorem A.** The following are equivalent for the specified $P$.

1. (Err) holds.
2. It holds just for $q$ a power of two and dyadic $D$ with a common denominator at most $q^J$, for every fixed $J>0$.
3. $\limsup_{\alpha\downarrow0} B_\alpha^P(C)=4\log2$.
4. $B_\alpha^P(C)\geq4\log2$ for every $\alpha>0$.
5. For every $n\geq1$, every rational subspace $F$ of the $n$-copy format containing $C^{\otimes n}$ with $f=\dim F\leq3$, and every $\alpha>0$,

$$
m_{\alpha,F}(C^{\otimes n})+(w+2\alpha)\log f\ \geq\ 4n\log2.
\tag{2}
$$

6. There is one homogeneous modular plane flat $G$ such that $G(X;y)\leq B_\alpha^P(X;y)$ on every nonzero rational tensor, every placement and every $\alpha>0$.

In this case $G\leq P$. Without any lower cutoff on $q\geq2$, all inputs (1) satisfy

$$
\boxed{\quad
4\log q-P(D)\leq 2\sqrt2\log
       \frac{e(6+K_+)}{4-2\log 2/\log q},\qquad K_+=\max(K,0).
\quad}
\tag{3}
$$

In particular $2\sqrt2\log(e(6+K_+)/2)$ suffices uniformly. Section 3 gives an operator-norm version and allows general integral moduli. The bound in (2) concerns the subspace. The ambient power remains unrestricted. In Section 7 we even fix the charge to $1/n$ and give a finite list of candidate spaces at each $n$.

**Theorem B.** A flat satisfying (Err) has a homogeneous minorant satisfying the fixed-prime Liouville estimate of [1, Definition 5.2(a)] and the simultaneous estimate of Definition 5.2(b), with Euclidean norm. For $P$ minimal among all rational homogeneous flats, (Err) is equivalent to these arithmetic estimates on $P$ itself. The same equivalence holds for minimality within the homogeneous modular class. For a general $P$ the fixed-prime estimate on $P$ is equivalent to taking $G=P$ in the inequalities of condition 6. Section 6 gives the exact constants and quantifiers.

**Theorem C.** Eto's geometric condition (Ageo) is equivalent to (MM), the assertion that every rational homogeneous plane flat has a homogeneous modular minorant. In fact four approximately Euclidean marks admit a common homogeneous lower comparison with loss at most

$$
90\sqrt{\eta}\sum_{i=1}^4\log n_i
\tag{4}
$$

for all local dimensions $n_i$, under the distance bounds of Section 4. We also give a version on the eight marked points of [1, Theorem 8.16] without imposing the two inner diagonal lower bounds.

Finally, Section 7 gives one sequence of integral square tensors, independent of $P$, whose normalized values test (Err). Every coefficient is computable in time polynomial in the bit length of the alphabet. The construction gives no practical bound on when a loss becomes detectable.

### 1.2. Relation to earlier results

Eto [1, Theorem 8.13 and Corollary 8.14] already identifies (Err) with the existence of a modular minorant, using results of Alpöge's development. He gives (Ageo) $\Rightarrow$ (MM) in Proposition 8.18. His Proposition 8.19 obtains a Liouville estimate on minimal flats under the global hypothesis (MM). We use his square lemma for modular flats where stated. Our fixed-flat criterion, three-dimensional test, explicit error estimate and reverse geometric implication address the extra conclusions above. In particular no global (MM) hypothesis is needed to start with an individual flat satisfying (Err).

We build on the translated square grid in [1, Appendix D], the modular spectrum and geometry of [2], the Euclidean spectral theory of [3, 4], the tensor filtration theorem of Chen and Yuan [5] and the extraction theorem recorded by Rodgers [6]. The fixed-prime criterion of Rodgers [7] explains the link with other forms of Question L. The proof relating conditions 1–5 and deriving (3) uses no existence theorem for a modular minorant. Neither (Err) for arbitrary flats nor the global assertions (MM) and (Ageo) are assumed as facts.

## 2. A cost on rational subspaces

### 2.1. Conventions and levels

We recall the flat laws in the form used below [1, Theorems 3.5, 3.9, A.11]. Indices at one site can be grouped and rational linear maps there cannot increase value. Nonzero scalars and dummy legs are immaterial. Grouped tensor products add values. On a fixed list of width $w>0$, $R_P=\exp(P/w)$, extended by zero, is an ordinary Strassen spectral point. It is additive on full direct sums, multiplicative on products and subadditive on ordinary sums. Moving an index of size $d$ costs at most distance times $\log d$, by using a wire. Values are convex in simultaneous placement, translation invariant and positively homogeneous in the positions. At width zero the value is zero. We write powers with copies grouped at their original sites.

In a rational subspace $F$ of an ordered coordinate space use the Euclidean norm and the lattice $F\cap\mathbb Z^D$, where $D$ is the number of coordinates. The increasing flag $b_F$ at $t$ is the intersection over $u>t$ of the spans of the rational vectors in $F$ of value at most $u$. The zero vector belongs to every sublevel. All flags have finitely many steps. A basis adapted to $b_F$ can be chosen from price generators with arbitrarily small common slack on their assigned levels. For $U\subseteq F$ rational, let $d_b(U)$ be the sum of the levels on the restricted flag with multiplicity, and let $\mathfrak h(U)$ be the log covolume of its primitive lattice. Both are zero on zero. Put $a(U)=d_b(U)+\alpha\mathfrak h(U)$ and define

$$
m_{\alpha,F}(x)=
\max_{\substack{H\subset F\\ x\notin H}}
\ \min_{H\subsetneq W\subseteq F}
 \frac{a(W)-a(H)}{\dim W-\dim H}.
\tag{5}
$$

Here $b=b_F$ unless a formal flag is specified. Importantly, the flag in (5) is computed inside $F$ before restriction to its test subspaces.

We give the facts about (5) needed in the proof. Adjoin to the usual places of $\mathbb Q$ one place with the trivial absolute value and mass one. At that place assign a nonzero vector norm $\exp(b(x)/\alpha)$, using the increasing flag level $b(x)$. This is a weighted maximum norm in an adapted basis. Keep the ordinary lattice norms and the Euclidean norm elsewhere. The product formula is unchanged. This is a proper adelic curve over a countable characteristic-zero field, with the trivial absolute value explicitly permitted in [5, §2.1]. The norm families are dominated and measurable since only finitely many standard norms change.

The negative degree times $\alpha$ on $U$ is exactly $a(U)$, by taking an adapted determinant at the trivial place. Thus (5) is the increasing Harder–Narasimhan flag with weights minus $\alpha$ times the slopes. Indeed its sublevel at $t$ is the largest minimizer of $a(U)-t\dim U$. This follows by filtering each subspace through the semistable grades, whose negative scaled slopes increase. Equivalently, these largest minimizers form a chain by submodularity of $a$. The trace is submodular by counting intersections with each flag step, and the lattice inequality follows by projection and saturation. Minima exist by finiteness of integral Plücker vectors of bounded norm. If $U$ is the sublevel through $x$ with last level $t$, then

$$
 a(U)-a(I)\leq t(\dim U-\dim I)\qquad(I\subseteq U).
\tag{6}
$$

For $H$ missing $x$, take $W=H+U$ and use (6) with $I=U\cap H$. Conversely the sublevel just below $t$ is a minimizer at $t$ and misses $x$. This proves (5) including attainment.

Three consequences will be used repeatedly.

* On products with the **formal sum** of the raw flags, the canonical flag is the sum of the canonical flags. This is [5, Corollary 7.3]. At the trivial place the ultrametric tensor norm is the weighted maximum with product lengths, by testing dual coordinates. Product lattices are primitive, by extension of saturated bases. With actual physical flags the canonical levels can only decrease, by multiplying price generators.
* A lattice-preserving map of Euclidean operator norm at most $B$ increasing raw levels by at most $c$ increases canonical levels by at most $c+\alpha\log B$ on nonzero images. In (5) pull back an excluded subspace and compare the induced isomorphisms on the new quotients. The trace increases by at most $c$ per dimension. The projected lattice maps into the target quotient lattice, so its log covolume increases by at most $\log B$ per dimension. This proves the assertion and covers inclusion into a larger physical space.
* To bound a level above, start at any excluded subspace and insert directions. For an integral vector $v$ outside the current subspace $H$, the raw increment is at most $P(v)$ and the height increment is at most $\log\operatorname{dist}(v,H)$. The latter uses orthogonal projection and saturation. It suffices to find one permitted extension for every excluded $H$.

### 2.2. A single infimum

Let $S_j(E)$ denote the invariant symmetric subspace in $j$ ordered copies with the induced primitive lattice. Write $E_X$ for the full coordinate space of $X$. Suppress $P$ when clear and put

$$
L_\alpha(X)=\limsup_{j\to\infty}
 \frac{m_{\alpha,S_j(E_X)}(X^{\otimes j})}{j},
\qquad
B_\alpha(X)=\inf_{k\geq1}\frac{L_\alpha(X^{\otimes k})}{k}.
\tag{7}
$$

In the second expression an entire $k$-copy word is a new letter. The following infimum over finite data will avoid interchanging limits. Write $c_\alpha=w+2\alpha$. Then

$$
\boxed{\quad B_\alpha(X)=
 \inf_{\substack{n\geq1,\ F\ni X^{\otimes n}}}
 \frac{m_{\alpha,F}(X^{\otimes n})+c_\alpha\log\dim F}{n} .\quad}
\tag{8}
$$

All $F$ here are rational subspaces in the ordered $n$-copy space.

For the proof, let $f=\dim F$ and $v\in F$ be nonzero. The orthogonal symmetrizer of $j$ copies becomes integral after multiplication by

$$
M_{j,f}=\prod_{i=1}^{f-1}\operatorname{lcm}(1,\ldots,\lfloor j/i\rfloor),
\qquad \log M_{j,f}\leq 2j\log f ,
$$

with empty factors one. In a lattice basis the denominators are multinomials. For each prime power $h$ the contribution in the factorial floor formula is at most $\min(f-1,\lfloor j/h\rfloor)$. This proves divisibility. For $A_m=\operatorname{lcm}(1,\ldots,m)$ one has $A_m\leq4^m$ by induction, since $A_m/A_{\lceil m/2\rceil}$ divides the central binomial coefficient, at most $2^{m-1}$ for odd $m>1$. Sum $\log4/i\leq2\log(1+1/i)$ to obtain the bound.

Symmetrization respects the formal sum flag. On passing to the actual flag in $S_j(E_v)$, each symmetrized word of price generators uses at most $f^j$ distinct words. The extra raw cost is at most $jw\log f$ after removing the slack. Transport of $v^{\otimes j}$ therefore gives

$$
L_\alpha(v)\leq m_{\alpha,F}(v)+c_\alpha\log f .
\tag{9}
$$

This proves one direction of (8). For the other take $F=S_j(E_{X^{\otimes k}})$, of polynomial dimension in $j$ at fixed $k$. Its penalty divided by $kj$ tends to zero. In particular the infimum in (8) can be approached with $n$ arbitrarily large and $\log\dim F=o(n)$.

### 2.3. Calculus of the cost

The infimum over $F$ in (8) before dividing by $n$ is subadditive in $n$ by the product rule. Hence (8) is also a limit. It follows by taking subsequences and products that $B_\alpha$ is power homogeneous and subadditive on products on a common list. The same holds on different lists at their union, using small-rank witnesses in (8) so the new width penalty is negligible. Zero padding preserves $B_\alpha$ by integral coordinate inclusion and projection. Dummy legs do not affect (7). Further,

$$
0\leq B_\alpha(X;y)\leq P(X;y)+\alpha\log\|X_{\rm prim}\|_2,\qquad
B_\alpha(X;ty)=tB_{\alpha/t}(X;y)\quad(t>0).
\tag{10}
$$

Here $X_{\rm prim}$ is a primitive integral representative. Use nonnegativity of all subspace costs, the primitive line in (8), and scaling of the raw flag.

For a full direct sum on the list we have, with $w'=w+\alpha/2$,

$$
B_\alpha\left(\bigoplus_i X_i\right)
      \leq w'\log\sum_i\exp(B_\alpha(X_i)/w').
\tag{11}
$$

To verify this choose for each summand a fixed near-optimal block in (8) with log dimension per copy below $\epsilon$. On $N$ copies split by branch counts $N_i$. Use products of those blocks and bounded remainders for each group. Sum the distinct shuffles into the direct-sum format. This integral map has norm at most the square root of the multinomial because its images have disjoint coordinates. Its raw shift is at most $w$ times the log multinomial. Take as ambient test space the sum of all these images, of log dimension at most $\epsilon N+O(\log(N+1))$ at fixed blocks. Its level on the sum is bounded by the maximum of the transported levels. Divide by $N$, optimize over frequencies using the multinomial entropy bound and send $\epsilon$ to zero. This proves (11).

## 3. Amplification and the small subspace test

### 3.1. An operator-norm inequality

Read a cell as a matrix from the left and bottom indices to the right and top indices. Write $\|T\|_\to$ for that operator norm. One can also use the norms after the same similarity by $U\otimes V$ for two fixed invertible matrices $U,V$ in the horizontal and vertical directions. Suppose

$$
 C_q=Z+D+E,\quad Z\in p\mathbb Z^{q^4},\quad
 p\geq2,\quad 0\ne D\in\mathbb Q^{q^4}.
\tag{12}
$$

Here $p$ can be any integer. For $E\ne0$ put $r=\log\|E\|_\to$, $c=\log\|D\|_\to$. We claim that under (Err), if $0<\theta\leq1$ and

$$
\max_{0\leq x\leq\theta}
     \big[H_2(x)+(1-x)r+xc\big]<0,
\quad\text{then}\quad
4\log q-P(D)\leq w H_2(\theta)/\theta .
\tag{13}
$$

Here $H_2(x)=-x\log x-(1-x)\log(1-x)$ with the usual endpoint convention. For $E=0$ the conclusion is $P(D)=4\log q$.

Call a strict violation a bad cell, including a strict loss in the exact case. We first amplify one such cell. Write $a=4\log q$, $\Delta=a-P(D)$. Take $0<\theta<1$ with $\theta\Delta>wH_2(\theta)$ and the strict norm condition if needed. This is possible by continuity, taking $\theta$ close to one in the exact case.

### 3.2. From the grid back to the same square

Use $g^2$ translated cells centered at $(2i-g-1,2j-g-1)$, $1\leq i,j\leq g$. Contract neighboring indices by equality. Repeat this network $N$ times with the copies grouped, and put $n=g^2N$. On the original input the outside tensor is $S^{\otimes N}$, with $S$ a product of $g$ horizontal and $g$ vertical wires of length $2g$. Thus $\|S\|_2=q^g$. This is the translated grid of [1, Appendix D].

Expand in the two integral letters $Z$ and $C_q-Z$. Retain fewer than $\tau=\lceil\delta n\rceil$ occurrences of $Z$, for a small fixed $\delta>0$. The contracted sum $Y$ satisfies

$$
S^{\otimes N}=Y+p^\tau W,\qquad Y,W\text{ integral}.
\tag{14}
$$

Next expand $C_q-Z=D+E$ only in the retained terms. Write $Y=A+R$ where $A$ uses at least $\theta n$ copies of $D$.

There are constants $\lambda,\lambda'>0$, independent of $g,N$, such that, for all sufficiently large fixed $g$ and then large $N$,

$$
P(A)\leq n(a-\lambda),\qquad
\|R\|_2,\ \|W+p^{-\tau}A\|_2\leq e^{-\lambda'n}.
\tag{15}
$$

The price here is at the grid boundary. For the first bound group the terms by the counts of the three letters **at each cell separately**. At that cell the sum of the distinct words costs at most the sum of their letter prices for a single word plus $w$ times the log multinomial. All letter prices are at most $a$. Contract the products of the cell sums. By concavity the price per position for such a profile is at most

$$
a-x\Delta+w H(z,x,1-z-x),
$$

where $z,x$ are the overall fractions of $Z,D$, and $H$ is Shannon entropy. At $z=0$, $x\geq\theta$ there is a uniform strict saving since $H_2(x)/x$ decreases. The saving persists for sufficiently small $\delta$. There are at most $(N+1)^{3g^2}$ profiles and the exterior width is fixed before $N$ grows. This proves the first bound.

For $R$, apply the cell operators in a topological order, tensoring each with spectator identities. In the similarity variant the changes cancel on every internal edge, at an outside norm cost $\exp(O(gN))$. The Frobenius norm costs at most another $q^{gN}$ since the boundary input dimension is $q^{2gN}$. Counting words of fixed total counts gives the log operator norm bound per position

$$
H(z,x,1-z-x)+z\log\|Z\|_\to+xc+(1-z-x)r
$$

before these outside factors. Omit absent letters. At $z=0$, $x\leq\theta$ this is strictly negative by hypothesis. Decrease $\delta$ if necessary. The polynomial count overhead and the outside factors leave a strict saving for large $g,N$. For $E=0$ take $\delta<1-\theta$ so $R=0$. Finally $W+p^{-\tau}A=p^{-\tau}(S^{\otimes N}-R)$ proves the other norm bound. The least positive common denominator $\operatorname{den} A$ and the norm of $A$ are at most $\exp(K_0 n)$ with $K_0$ independent of $g,N$, by clearing the fixed cell denominators and bounding the sum of at most $3^n$ words.

![Two independent wires in a cell, a three-by-three grid with equality contractions, and the twelve outside indices regrouped at four points.](supplement/square.png)

*Figure 1. The two colors follow the horizontal and vertical wires. Filled interior points are equality contractions. After moving the boundary indices of a $g$ by $g$ grid and grouping $N$ repetitions, each side has alphabet size $q^{gN}$.*

We now move all endpoints on a side to the corresponding vertex of a **larger** square of radius $L=bg$, $b>1$. Each distance is at most

$$
L-g+\frac{g^2}{2(L-g)}.
$$

At these four new sites, regroup the $gN$ boundary labels per side and divide all positions by $L$. The tensor in (14) becomes exactly $C_{q^{gN}}$. There is no change to any array norm. The new price of $A$ is bounded by

$$
\frac{n(a-\lambda)+4gN\log q\,(L-g+g^2/(2(L-g)))}{L}
 \leq 4gN\log q-\frac{\lambda gN}{2b}
\tag{16}
$$

on choosing $b$ large enough, independently of $g,N$. This last movement is what permits repeated testing at the original four sites.

We may further restrict each outside index to the first $Q=2^h$ labels, $h=\lfloor gN\log_2 q\rfloor$. Use the same names for the restricted arrays. For constants $\sigma,\xi,K_1>0$ independent of large $g$ and then large $N$, we have

$$
\begin{aligned}
 C_Q&=Y+p^\tau W,\qquad Y=A+R,\\
 P(A)&\leq (4\log2-\sigma)h,\\
 \|Y-A\|_2,\ \|W+p^{-\tau}A\|_2&\leq e^{-\xi gh},\\
 \log\max(1,\|A\|_2,\operatorname{den} A)&\leq K_1 gh.
\end{aligned}
\tag{17}
$$

Indeed the rounding loses at most $4\log2$ in the cap. Also $A\ne0$ since $Y$ is integral and congruent to $C_Q$ modulo $p$.

### 3.3. Consequences of a bad cell

For even $p$, (17) contradicts condition 2 of Theorem A. Fix $g$ with $\xi g>7\log2$. Approximate $A/2$ by a dyadic scalar multiple of $(\operatorname{den} A)A$ to error at most $Q^{-7}$ in Euclidean norm. This uses a dyadic denominator with log size $O_g(h)$ by rounding the scalar, and leaves the price unchanged. The integral term is $p^\tau W/2$. Equation (17) gives a fixed polynomial magnitude bound and a linear loss along these dyadic sizes.

For **any** $p$ take $F=\operatorname{span}_{\mathbb Q}(A,Y,W)$ of dimension at most three. From a proper subspace use the first missing vector in the ordered list $(\operatorname{den} A)A,Y,W$. At the first step apply (17). At either later step the subspace already contains $A$, so the integral insertion has exponentially small projected length. Gathering bounds its value by $4h\log2$. Hence

$$
m_{\alpha,F}(C_Q)/h
 \leq 4\log2-\min\{\sigma-2\alpha K_1g,\ \alpha\xi g\}.
\tag{18}
$$

For each sufficiently small $\alpha$ choose $g=\lfloor c_0/\alpha\rfloor$ with $0<c_0<\sigma/(4K_1)$ and then send $N$ to infinity. The loss is uniformly positive as $\alpha\downarrow0$. Thus (8) contradicts condition 3, and the same three-dimensional spaces contradict condition 5.

### 3.4. Recovering a prescribed direction

Conversely suppose $B_\alpha(X)+\alpha\rho<b$ for some nonzero $X$ and $\rho>0$. There is an integer $m\geq1$ such that, for every sufficiently large multiple $N$ of $m$ and every rational $z$, we can write

$$
 zX^{\otimes N}=Z+D+E,\qquad
 Z\text{ integral},\quad \|E\|_2\leq e^{-\rho N},\quad
 P(D)<bN,\quad \log^+\|D\|_2=O(N).
\tag{19}
$$

We need the magnitude bound independently of $z$. We give the proof since a short direction chosen after projection would not suffice.

Use (8) to take $F\ni v=X^{\otimes m}$ with $c=m_{\alpha,F}(v)$, $f=\dim F$ and
$c+(w+2\alpha)\log f+\alpha m\rho'<mb$
for some $\rho'>\rho$. Use a rational basis of integral price generators adapted to $b_F$, increasing all assigned levels and $c$ by common arbitrarily small slack so the inequality persists. Let $U$ be the canonical sublevel through $v$. Set $N=mn$ and use the formal sum of the assigned flags on $S_n(F)$. Put

$$
T=c+2\alpha\log f+\alpha m\rho',\qquad
H=\{\text{formal level}\leq nT\},\qquad
J=S_n(U),\qquad I=J\cap H .
$$

Every final increment of the formal trace plus lattice charge on $J$ has mean at most $n(c+2\alpha\log f)$. This follows from (6), the formal product rule on $U$ and the integral symmetrizer bound, now with no physical shift. The restriction of the formal product to $U^{\otimes n}$ is the product of the restrictions, by a basis adapted also to $U$. For $I\subseteq W\subsetneq J$ all remaining formal levels are greater than $nT$. Subtraction gives

$$
\mathfrak h(J)-\mathfrak h(W)\leq -N\rho'(\dim J-\dim W).
\tag{20}
$$

The lattice of $J$ projected off $I$ has a basis of lengths at most $r e^{-N\rho'}$, $r=\dim J$. In successive orthogonal quotients use (20) with $W$ the current preimage. A shortest primitive vector has length at most $\sqrt r\,e^{-N\rho'}$ by Minkowski's theorem applied to a cube. Lift the basis by reverse size reduction, keeping each earlier orthogonal coefficient within half a unit. This gives the asserted lengths, with the zero quotient allowed.

The space $H$ is spanned by at most $f_n=\binom{n+f-1}{n}$ integral sums of distinct words of fixed type in the chosen generators. Their norms are at most $(f\max_i\|x_i\|_2)^n$ for those generators $x_i$. Every nonzero vector in $H$ has value at most $n(T+w\log f)+w\log f_n<bN$ eventually.

Project $zv^{\otimes n}$ off $I$ in $J$, round in the short projected basis and lift to an integral point in $J$. What remains is $D_0+E$ with $D_0\in I$ and $\|E\|_2\leq r^2e^{-N\rho'}/2$. Now round the coordinates of $D_0$ in a basis selected from the type sums of the **larger** space $H$, transferring the integral part to the first lattice point. The remaining $D$ has the required norm and price. Both ranks are polynomial in $n$. Orthogonal projections use rational Euclidean data. This proves (19).

### 3.5. Closing the equivalence

If condition 4 fails, apply (19) with $X=C$, $z=1/2$, small $\rho>0$ and $b<4\log2$. Double the decomposition. At $q=2^N$ the real error has log norm at most $-\rho N+O(1)$ and the log magnitude of the cheap part is $O(N)$. It is nonzero by parity. Choose a sufficiently small fixed positive $\theta$ in (13). Its norm condition holds for large $N$, while the linear price loss violates its conclusion. This is a bad even cell.

Finally for (1) double $Z,D$ and the residual. In (13) we can use
$r\leq\log2-4\log q$ and $c\leq\log2+(K_++2)\log q$.
Since $H_2\leq\log2$, take $\theta$ increasing to $(4-2\log2/\log q)/(K_++6)$. Using $H_2(\theta)\leq\theta\log(e/\theta)$ gives (3) in the absence of bad even cells. Clearly $1\Rightarrow2$ and $4\Rightarrow5$ by (8). Also $4\Rightarrow3$ by (10), since $\|C\|_2=2$. Sections 3.3–3.5 now give the equivalence of 1–5 and (13) for every $p$.

## 4. Four marked points

### 4.1. A quantitative lower comparison

Write $H=t\log\phi$, $t>0$, for an ordinary rational spectral point on a finite list. Its wire metric is $d(x,y)=H(I_2(x,y))/\log2$. For four marks $x_i$ assume

$$
d(x_i,x_j)\leq(1+\eta)|c_i-c_j|,\qquad
d_{13}+d_{24}\geq4(1-\eta),
\qquad 0\leq\eta\leq2^{-20}.
\tag{21}
$$

The upper bound concerns every pair. Here $d_{ij}=d(x_i,x_j)$. Then **one** homogeneous flat $F$ works for **every** rational tensor $T$ on the marks, with dimensions $n_i$, in

$$
 F(T;c)\leq H(T;x)+90\sqrt\eta\sum_i\log n_i .
\tag{22}
$$

If $\phi$ is modular we can take $F$ modular.

We use the geodesic realization theorem of [3, Corollary 3.4 and Theorem 4.3], as recorded in [4, Theorem 3.15]. After identifying zero distances, the marks embed with their prices in a complete CAT(0) spectral space. Prices of fixed nonzero tensors are jointly convex along constant-speed geodesics. For modular points use [2, Proposition 5.7], which provides the realization preserving two-error monotonicity. We use the CAT(0) inequality

$$
d(z,\gamma(t))^2\leq (1-t)d(z,x)^2+t d(z,y)^2-t(1-t)d(x,y)^2
\tag{23}
$$

for the geodesic from $x$ to $y$.

Put $L=1+\eta$. Extend $c_i\mapsto x_i$ to an $L$-Lipschitz map $f$ on the plane. Here is the finite extension argument. For marked pairs $a_i\mapsto y_i$ and a new point $a$, the upper closure of the vectors $(d(z,y_i)^2-L^2|a-a_i|^2)_i$ is convex by (23). If zero is outside its closure, separation gives a probability vector $p$ whose weighted sum is bounded below by a positive constant. But the minimizer $z_0$ of $\sum p_i d(z,y_i)^2$ satisfies
$\sum p_i d(z_0,y_i)^2\leq\frac12\sum p_i p_j d(y_i,y_j)^2\leq L^2\sum p_i|a-a_i|^2$.
Indeed (23) along the path to each $y_j$ gives the variance inequality by taking the derivative bound at zero and averaging. Both this weighted objective and the maximum of the original differences attain minima, since the strong midpoint inequality makes minimizing sequences Cauchy. The minimum of the maximum is therefore nonpositive. This gives the extension, first on a countable dense set and then by completeness.

### 4.2. A variance estimate

We prove an auxiliary fact for any finite Euclidean list $y_i$ and its $L$-Lipschitz image $x_i$ in the realization. For a probability vector $\lambda$ put

$$
 V(\lambda)=\inf_z\sum_i\lambda_i d(z,x_i)^2,\qquad
 \mathcal E(\lambda)=L^2\sum_i\lambda_i|y_i-\bar y_\lambda|^2-V(\lambda),
$$

where $\bar y_\lambda=\sum_i\lambda_i y_i$. The extension at the barycenter gives nonnegativity. We claim

$$
 \lambda\geq a\mu\ \text{entrywise},\quad 0<a\leq1
 \quad\Longrightarrow\quad
 \mathcal E(\lambda)\geq a^2\mathcal E(\mu).
\tag{24}
$$

For $\lambda=a\mu+(1-a)\delta_j$, take the point at time $1-a$ on the geodesic from a minimizer for $\mu$ to $x_j$. Applying (23) with weights $\lambda_i$ gives
$V(\lambda)\leq a^2V(\mu)+a(1-a)\sum_i\mu_i d(x_i,x_j)^2$.
The Euclidean identity has equality. Subtract and use the distance upper bounds. Adding the remaining masses one by one, normalizing at each step, gives (24) since the retained fractions multiply to $a$.

For the square take $y_i=c_i$ and $\lambda_i=1/4$. By the midpoint inequality, $V(\lambda)\geq(d_{13}^2+d_{24}^2)/8\geq(1-\eta)^2$, so $\mathcal E(\lambda)\leq4\eta$. At $z=\bar y_\mu$ put $E_i(z)=L^2|z-c_i|^2-d(f(z),x_i)^2$. Then $\sum_i\mu_i E_i(z)\leq\mathcal E(\mu)$. In fact any point satisfying these four upper bounds can replace $f(z)$.

On $|z_1|+|z_2|\leq1/2$ distribute $|z_j|$ to the corresponding signed axis mark and distribute the remaining mass equally. Each mass lies in $[1/8,5/8]$, so $a=2/5$ works in (24). On the small box instead give the opposite marks $1/4\pm z_j/2$ on axis $j$. These masses lie in $[3/16,5/16]$, allowing $a=4/5$. Thus

$$
0\leq E_i(z)\leq200\eta\quad\text{on the half diamond},\qquad
E_i(z)\leq (100/3)\eta\quad\text{on }[-1/8,1/8]^2 .
\tag{25}
$$

### 4.3. Taking a tangent

At almost every $o$ there is a seminorm $N$ with

$$
\lim_{v\downarrow0}\frac{d(f(o+vy),f(o+vz))}{v}=N(y-z)
                    \quad(y,z\in\mathbb R^2).
\tag{26}
$$

For completeness use the distance functions to a countable dense list in the image, including the marks. Distances are the supremum of absolute differences of these functions. At their simultaneous differentiability points let $N_x(l)$ be the supremum of the absolute directional derivatives, setting it to zero on the exceptional null set. Choose $o$ also a Lebesgue point of $N_x(l)$ for rational directions. Differentiation gives the lower bound. For rational $y,z$ translate the segment joining the two arguments by a vector in a disk of radius $\epsilon v$. On almost every translate all changes of the distance functions are bounded by the integral of $N_x(y-z)$ along the rescaled segment times $v$, by absolute continuity and Fubini. The average is $v(N_o(y-z)+o(1))$ by the Lebesgue point property, since the enclosing disk has radius $O_{y,z,\epsilon}(v)$. Returning the endpoints costs $2L\epsilon v$. Send $\epsilon$ to zero and use Lipschitz continuity. The CAT(0) quadrilateral inequality, obtained by two midpoint applications of (23), gives the parallelogram inequality for $N$ and then equality by substituting $y+z,y-z$. Write $N(y)=|Jy|$ for a positive semidefinite matrix $J$.

On the small box put $r_i=|c_i-z|$, $u_i=(c_i-z)/r_i$, $\rho_i=d(f(z),x_i)$. By (25),
$0\leq Lr_i-\rho_i\leq39\eta$. The nonnegative deficit
$L+\partial_{u_i}\rho_i=u_i\cdot\nabla(\rho_i-Lr_i)$
has mean at most $39(16+8/7)\eta$ by integration by parts, using the perimeter-to-area ratio and $|\operatorname{div}u_i|\leq8/7$. Choose $o$ as in (26) where the sum of the four deficits is at most $2700\eta$. Evaluate the quantities there. For $v_i=c_i-o$ one has
$\sum_i v_i v_i^{\mathsf T}=2I+4oo^{\mathsf T}$.
Since $N(u_i)\geq-\partial_{u_i}\rho_i$ and $N\leq L|\cdot|$,

$$
0\leq\operatorname{tr}(L^2 I-J^2)
\leq L\sum_i r_i^2(L+\partial_{u_i}\rho_i)\leq3500\eta.
$$

Thus $J$ is invertible and $\|J-I\|_{\rm op}\leq3501\eta$. For the unit-time geodesic $\gamma_i$ from $f(o)$ to $x_i$, (23) gives

$$
\limsup_{v\downarrow0}
  \frac{d(\gamma_i(v),f(o+v v_i))^2}{v^2}
 \leq (Lr_i-\rho_i)^2+2r_i\rho_i(L+\partial_{u_i}\rho_i)
 \leq84^2\eta .
\tag{27}
$$

Indeed use the test point $f(o+v v_i)$ and expand its squared distance to $x_i$ to first order.

Take a simultaneous subsequential limit of all prices at $f(o+vJ^{-1}y)$ divided by $v$. Gathering and movement give compactness on countably many rational tensors and a dense set of placements, then continuity gives all placements. The wire distances are Euclidean by (26). The product, restriction and sum laws pass to the limit, since the common-label scale is itself an evaluation, bounded below by the diameter on nontrivial lists. The result is a flat by [1, §§3, A]. Take its directional derivative at the coincident configuration by scaling the placements by $t$ and dividing by $t$ as $t\downarrow0$. Convexity and gathering give a homogeneous flat no larger than the limit. Modular inequalities, when available, survive both limits.

At $Jv_i$ the limit is bounded above by the original value plus $84\sqrt\eta\sum_i\log n_i$ by (27), movement and joint convexity along $\gamma_i$. Moving to $v_i$ costs at most $3501\eta\max_i r_i\sum_i\log n_i$, and translation takes these points to $c_i$. This proves (22). The same argument works at zero defect since the nonnegative deficits have zero mean.

### 4.4. Eight and nine points

For clarity we spell out the quantifiers. Add outer points $c_i'=8c_i+(0,-3)$ to the four inner marks. For a subadditive spectral point $\phi$ as in [1, pp. 54–55], set $t_\phi$ equal to the sum of its two outer log wire distances divided by 32. Assume $t_\phi>0$ and take $H=\log\phi/t_\phi$. Suppose all pairs except the two outer diagonals have $H$-distance at most $1+\eta$ times the specified Euclidean distance. On nine points include the origin and impose the two individual inner lower bounds $d(x_i,x_{i+2})\geq2(1-\eta)$ for $i=1,2$. The statement (Ageo) requires that for every $\epsilon>0$ there be $\eta>0$ such that for each $K$ and all sufficiently large $q$, **all** these points give $H(D)\geq(4-\epsilon)\log q$ on the data (1). The eight-point version omits the origin and the inner lower bounds.

The subadditive normalization causes no change. On full shared labels $\phi(\langle n\rangle)=n^b$ by monotonicity, multiplicativity and comparison of powers, with $0<b\leq1$ since $t_\phi>0$. Then $\phi^{1/b}$ is a spectral point. Indeed in the $n$-th power of a direct sum the maximum of
$\binom nj^b\phi(X)^j\phi(Y)^{n-j}$
bounds the value from below and, multiplied by $n+1$, from above. Take the $1/b$ power and then $n$-th roots.

For the eight-point assertion divide distances by 8 and work in the outer coordinate system. The horizontal and vertical outer lengths are $2(1+a),2(1-a)$. Put $L=1+\eta$. The inner mark $z=(0,1/4)$ lies on the vertical axis, so $a\geq-\eta$ by the triangle inequality. Write $m$ for the outer horizontal midpoint and $v$ for the realized inner mark. By (23) both vertical marks are at distance at most $\sqrt{2L^2-(1+a)^2}\leq1-a+3\eta$ from $m$, so both distances are at least $1-a-3\eta$ for small $\eta$. Thus $d(m,v)\geq1/4-a-4\eta$. Applying (23) once more gives

$$
1/16-(a+4\eta)/2\leq d(m,v)^2
                   \leq (17/16)L^2-(1+a)^2 .
$$

The first inequality uses the tangent to the square function at $1/4$. Consequently $a\leq4\eta$. Both outer diagonals now obey the upper comparison with $L'=1+4\eta$.

The inner points have coordinates $(c_i+(0,3))/8$ in the half diamond. Apply (25) with $4\eta$ to their distances to the outer points. We use the CAT(0) inequality

$$
\left|d(a,x)^2-d(a,y)^2-d(b,x)^2+d(b,y)^2\right|
                           \leq2d(a,b)d(x,y).
$$

Indeed the quadrilateral inequality first bounds this by $d(a,b)^2+d(x,y)^2$. Subdivide the two geodesics into $m,n$ equal pieces and telescope. This gives $(n/m)d(a,b)^2+(m/n)d(x,y)^2$, and optimizing proves the assertion. For opposite inner points use $a,b$ the corresponding outer marks. The Euclidean expression scaled by $(L')^2$ has magnitude $(L')^2$. The four one-sided errors in (25) change it by at most $1600\eta$. Restoring the scale gives both inner lengths at least $2-3200\eta$. Thus (21) applies with $1600\eta$ in place of $\eta$ if $\eta\leq2^{-31}$.

If every homogeneous flat satisfies (Err), (3) makes its threshold uniform in the flat. Apply (22) to $D$ with all $n_i=q$. First choose $\eta$ to spend at most $(\epsilon/2)\log q$ in the geometric estimate, then $q$ large at fixed $K$ to cover the constant in (3). This proves both geometric assertions. Conversely a homogeneous flat restricted to the marked sites qualifies with $\eta=0$ after normalizing by the full shared label. By [1, Corollary 8.14] this proves Theorem C.

There is an equivalent eight-point formulation with explicitly quantified rounding, following [1, §E.3]. For $0<\epsilon<4$ choose sufficiently small $\gamma>0$, then take $q$ sufficiently large at given $K$. Set $\sigma=32-\gamma/2$. For any rational $0<s<(4-\epsilon)\log q$, choose positive rational ratios

$$
\frac{\sigma}{|a-b|}\leq r_{ab}<\frac{32}{|a-b|},
\qquad \frac{\sigma\log2}{s}\leq r_D\leq\frac{32\log2}{s}
$$

for the non-excluded pairs and for $D$. Let $B$ clear their denominators. Under (MM), for all $n\geq1$,

$$
(C')^{\otimes nB}\ \lesssim\
 \bigoplus_{ab} I_2(a,b)^{\otimes nBr_{ab}}
        \ \oplus\ (dD)^{\otimes nBr_D},
\tag{28}
$$

where $C'$ is the outer binary crossing, $d$ clears $D$ and $\lesssim$ denotes ordinary rational asymptotic restriction. To check by Strassen duality [1, Theorem 2.10], a point with zero outer sum is automatic. Otherwise if no wire supplies the left value, the normalized upper distance ratio is below $32/\sigma$. Use the eight-point result at $\epsilon/2$ with $\gamma$ small enough that $32/\sigma-1$ fits its tolerance and $(32/\sigma)(4-\epsilon)<4-\epsilon/2$. The $D$ term suffices. Conversely (28) with these quantifiers implies (Err) by testing homogeneous flats, taking $n$-th roots and then increasing $s$ to its upper limit. All wire inequalities are strict at those flats. The coefficient ranges are part of this version of the certificate.

## 5. One modular minorant for all charges

### 5.1. Two transport estimates

We need the two-error comparison $\preceq_M$ of [2, §5.1]. For integral representatives $X,Y$ on a fixed finite set of sites, $X\preceq_M Y$ means that for every $\epsilon>0$ and integer $c\geq1$, for all sufficiently large $n$,

$$
X^{\otimes n}=A_n+2^{cn}Z_n+E_n,\qquad
 Z_n\text{ integral},\quad \|E_n\|_{\max}\leq 2^{-cn}.
\tag{29}
$$

Here $A_n$ is a sum of at most $2^{\epsilon n}$ local images of $Y^{\otimes n}$ by dyadic matrices of height at most $Kn$ in bits, with $K$ fixed after the rates. Both magnitude and denominator are bounded by $2^{Kn}$. Use rational tensors up to nonzero scalings as in [2, Lemma 5.2]. A spectral point monotone for this comparison is called modular. On integral representatives this agrees with the modular condition of [1, Theorems 4.3 and 4.5].

**Lemma 5.1.** Write $D_X$ for the product of all local dimensions. On a common list of positive width, for nonzero tensors, $X\preceq_M\bigoplus_i Y_i$ implies, with $w'=w+\beta$,

$$
 B_\beta(X)\leq\tfrac\beta2\log D_X+
 w'\log\sum_i\exp\big((B_\beta(Y_i)+\tfrac\beta2\log D_{Y_i})/w'\big).
\tag{30}
$$

For an ordinary rational restriction from $X$ to $Y$, if the changed sites have product of output dimensions $D$, then $B_\beta(Y)\leq B_\beta(X)+(\beta/2)\log D$. In particular scalar contractions on internal registers with unchanged exterior registers cost nothing.

**Proof of (30).** Take integral representatives, clearing the whole supply by a common scalar. For each $Y_i$ take a fixed block from (8) with level per copy at most $B_\beta(Y_i)+\zeta$ and log dimension per copy below $\zeta$. In the $n$-th power of the supply, group the words by counts $n_i$ and identify each word of a type with $T=\bigotimes_i Y_i^{\otimes n_i}$ by local permutations. For each type there is a product space $F_T\ni T$ of log dimension at most $\zeta n+O(1)$ and level on $T$ at most $\sum_i n_i B_\beta(Y_i)+\zeta n+O(1)$, using the blocks and bounded remainders.

Expand the dyadic matrices into signed binary digits as in [1, §4.3]. Collect products by type and **total** binary exponent. There are polynomially many pairs for fixed rates and arity. We obtain $A_n=\sum_{T,j}2^j M_{T,j}T$, where the integral map $M_{T,j}$ is a sum of at most

$$
 L_T=2^{\epsilon n}\operatorname{poly}_K(n)\binom{n}{(n_i)}
$$

products of sign matrices with entries $0,\pm1$. Indeed restrict each map to the relevant word block and absorb its local permutations. The raw shift is at most $w\log L_T$, and the log operator norm is at most
$\log L_T+(n\log D_X+\sum_i n_i\log D_{Y_i})/2$
by Hilbert–Schmidt bounds. The scalar $2^j$ stays outside the integral map. Thus the linear costs do not depend on the precision $c$ or its associated $K$. Keeping types separate charges the input dimension to the very same word as its level.

Take $F'$ spanned by all the images $M_{T,j} F_T$ and the two integral vectors $U=X^{\otimes n}-2^{cn}Z_n$, $Z_n$. Its log dimension is at most $\zeta n+o(n)$. By transport and multinomial entropy, $A_n$ belongs to the target sublevel at $n$ times the right side of (30) plus $n(\zeta+w'\epsilon\log2)+o(n)$.

The distances of $U,Z_n$ from the line of $A_n$ are bounded respectively by $\|E_n\|_2$ and $2^{-cn}\|X^{\otimes n}-E_n\|_2$, using the zero space if necessary. Their physical values are at most a format constant times $n$ by gathering. Choose $c$ so large that the projected insertion costs of both are negative for large $n$. This choice uses $\beta$ and the output data only. In (5) enlarge any excluded subspace not containing the indicated sublevel by that sublevel, using (6). If it contains the sublevel, insert the first missing vector among $U,Z_n$. Their span contains the desired power. Now (8), division by $n$, and $\zeta,\epsilon\downarrow0$ give (30).

**Proof for ordinary restrictions.** Fix a block $F\ni X^{\otimes k}$ of dimension $f$. On that grouped block replace each changed local map by a matrix of independent variables and call the map $T(z)$. The specialized map gives $Y^{\otimes k}$ on the block input. In $T(z)^{\otimes m}$ use the same variables on all $m$ copies. There are polynomially many coefficient maps at fixed $k$. Each is an integral product of local maps because different registers use disjoint variable sets. It therefore respects the raw flags. Use as target space the sum of their images on $F^{\otimes m}$, of dimension at most $\operatorname{poly}_k(m) f^m$.

Let $U$ be the source sublevel through the input power, and $H$ an excluded target subspace. Choose the lexicographically first coefficient map nonzero from $U$ to the quotient by $H$. Its operator norm on these spaces is at most $(fD^k)^{m/2}$. Indeed pair with norming unit vectors. The first coefficient of the resulting scalar polynomial has log absolute value at most its average log modulus on independent unit circles, by iterating the one-variable Jensen inequality after factoring the lowest power. This average is bounded by

$$
m\int\log\|T(z)|_F\|_{\rm op}\,dz
 \leq\frac m2\log\int\|T(z)|_F\|_{\rm HS}^2\,dz
 =\frac m2\log(fD^k) .
$$

The last identity follows by orthogonality of phase monomials on each changed input word and summing over $D^k$ changed output words. If $I$ is the kernel in $U$ of the chosen quotient map, apply the determinant and trace comparison of Section 2.1 to $U/I$ and enlarge $H$ by the image. By (6) its cost per dimension is at most the source level plus $\beta m\log(fD^k)/2$. Thus (8) gives

$$
 B_\beta(Y)\leq
  \big[m_{\beta,F}(X^{\otimes k})+(c_\beta+\beta/2)\log f\big]/k+(\beta/2)\log D
$$

after $m$ tends to infinity. Use the subexponential-rank choices following (9) to conclude. This argument also allows identity spectator registers at a contracted site. $\square$

### 5.2. Supporting the crossing

For the four fixed sites there is a nonnegative multiple $H$ of the logarithm of a modular spectral point such that, simultaneously,

$$
 H(T)\leq B_\beta(T)+\tfrac\beta2\log D_T\quad(T\ne0),
 \qquad H(C)\geq B_\beta(C)-2\beta\log2.
\tag{31}
$$

We use [2, Lemma 5.3], which identifies comparison at every modular spectral point with $\preceq_M$. The modular spectrum is compact. The admissible scales in the first inequality are bounded by the full shared bit. If the maximum at $C$ were below the right-hand lower bound, choose $b>0$ strictly between. For each modular point $\phi$ some $Y$ would satisfy

$$
 (B_\beta(Y)+\tfrac\beta2\log D_Y)\log\phi(C)< b\log\phi(Y)
$$

by testing the largest permitted scale, using a shared bit if $\phi(C)=1$. Take a finite cover by such inequalities and increase the costs slightly to positive $a_i>B_\beta(Y_i)+\tfrac\beta2\log D_{Y_i}$ retaining the cover. With $n_i=\lceil nb/a_i\rceil$ put $V_n=\bigoplus_i Y_i^{\otimes n_i}$. Every modular point compares $C^{\otimes n}$ below $V_n$. By (30) and power homogeneity,

$$
 n(B_\beta(C)-2\beta\log2)
 \leq (w+\beta)\log\sum_i
 \exp\big(n_i(B_\beta(Y_i)+\tfrac\beta2\log D_{Y_i})/(w+\beta)\big)
 \leq nb+O(1).
$$

This contradicts the choice of $b$ as $n$ grows.

For ordinary spectral points we can omit the term $(\beta/2)\log D_T$ in (31). Indeed the ordinary restriction estimate extends to asymptotic restriction by taking powers, with the subexponential shared input label costing $o(n)$ by (10). Repeat the finite-cover proof with ordinary duality and use (11) to bound $B_\beta(V_n)$. The output penalty at $C$ remains $2\beta\log2$.

### 5.3. Transport to all placements

Assume condition 3 of Theorem A. Set

$$
 e_\beta=(4-B_\beta(C)/\log2)_++4\beta .
$$

Along a sequence $\beta\downarrow0$ we have $e_\beta\to0$. For sufficiently small $e_\beta$ the scale in (31) is positive. For this $H$ the distance on a pair is at most its Euclidean distance plus $3\beta/2$ by (10) on the binary wire. The two diagonal distances sum to at least $B_\beta(C)/\log2-2\beta$. Each is thus at least $2-e_\beta$. By (22) and (31), for all sufficiently late terms there is a homogeneous modular flat $G_\beta$ satisfying

$$
 G_\beta(T;c)\leq B_\beta^P(T;c)
       +(90\sqrt{e_\beta}+\beta/2)\log D_T
\tag{32}
$$

for **every** square tensor. The uniformity in $D_T$ permits an output chosen after $G_\beta$.

We use one extraction result, [6, Definition 5.20 and Lemma 5.26]. In the needed case a rational tensor has fixed exterior sites and several free internal indices. If its flat value is at least $a$ at every placement of the internal indices, then on some power $h$ separate zero-one contractions of the internal words yield a nonzero exterior tensor of value at least $h(a-\epsilon)$, for any $\epsilon>0$. Indeed in that result take the auxiliary alphabet to be a singleton. Its hypothesis for an index copied to a list follows by deleting all copies but one with all-ones covectors.

Fix any nonzero rational $X$ with $r$ registers at $y_i$, of log dimensions $u_i$. Put $U=\sum u_i$, $R=\max(1,\sum |y_i|)$ and fix $\alpha>0$. We show

$$
 G_\beta(X;y)\leq B_\alpha^P(X;y)+
              48 r R U\,(\beta+90\sqrt{e_\beta})
\tag{33}
$$

for $\beta/\alpha\leq1/(16R)$. Take a subgradient $(g_i)$ of the convex placement function of $G_\beta$ on $X$ at $y$. Movement gives $|g_i|\leq u_i$, and $\sum g_i=0$ by translation invariance. Homogeneity leaves this subgradient valid after every positive dilation and translation of the configuration.

Put $t=\beta/\alpha$, $m=\lfloor1/(8Rt)\rfloor$, $M=m^r$. For each $a\in\{0,\ldots,m-1\}^r$ take one copy of $X$ with leg $i$ at

$$
 t\left(\sum_j a_j y_j+y_i\right).
$$

Group registers by the index $a+e_i$, with $e_i$ the coordinate vector. The positions within each group agree. Each group is one free index. Different indices can be kept separate in the minimization even when their trial positions happen to coincide. At an interior index in $\{1,\ldots,m-1\}^r$ the subgradients sum to zero. For each $i$ at most $M-(m-1)^r\leq rM/m$ copies are left at the boundary. Thus the sum of the lengths of the grouped subgradients there is at most $rMU/m$.

Every trial position $x$ has norm at most $tmR\leq1/8$. To cancel a nonzero boundary subgradient $g$ at $x$, express $x+g/(2|g|)$ as a convex combination $\sum_i b_i c_i$. This is possible since $1/8+1/2<1/\sqrt2$. Attach wires to $c_i$ with real log sizes $2|g|b_i|c_i-x|$. Their total gradient at $x$ is $-g$. Write $W$ for the sum of all these log sizes and $D$ for the sum weighted by the trial wire lengths. Then $W\leq3rMU/m$. The real weighted placement problem has minimum $MtG_\beta(X;y)+D$ since zero belongs to its subdifferential at the trial point.

Take $n$ copies of the translated array and for each connection round the scaled log size up to the logarithm of an integer. The minimum cannot decrease relative to the scaled real problem. The log sizes now sum to $nW+O(1)$ and the trial wire cost is $nD+O(1)$ with all prior choices fixed. Extraction on some power $h$ gives a square tensor $T$ with

$$
G_\beta(T;c)\geq h(nMtG_\beta(X;y)+nD-1),
\qquad \log D_T\leq h(nW+O(1)).
$$

For the same output use the trial positions and the contraction estimate of Lemma 5.1. The basic bound (10) charges a wire at most its ordinary value plus $\beta/2$ times its log size. By product subadditivity, scaling and translation,

$$
 B_\beta^P(T;c)\leq h\left(nMt B_\alpha^P(X;y)
                                  +nD+\tfrac\beta2 nW+O(1)\right).
$$

Combine with (32), divide by $hn$ and send $n$ to infinity. The two wire costs $D$ cancel. Now $mt\geq1/(16R)$ proves (33).

Take a common pointwise convergent subsequence of $G_\beta$, using the gathering bound on countably many rational tensors and rational placements, then movement. The limit is a homogeneous modular flat $G$. For each fixed $X,y,\alpha$, (33) gives condition 6. By (10), $G\leq P$. Conversely the two wire values of $G$ give condition 4 immediately. This finishes Theorem A.

### 5.4. A test at any balanced interior configuration

Let $y_i\ne0$ be distinct, let $a_i>0$, and suppose $\sum_i a_i y_i/|y_i|=0$ with the directions spanning the plane. Put $M=\sum_i a_i |y_i|$. For each $\beta>0$ take the supremum of $B_\beta^P(T;y)/u$ over $u>0$ and rational tensors with local dimensions at most $e^{a_i u}$. Then (Err) is equivalent to this supremum having upper limit $M$ as $\beta\downarrow0$. The test can also be restricted to zero-one tensors. In particular one may use the unit-radius equilateral triangle with $a_i=1$, $M=3$.

Indeed preparation by wires to zero followed by scalar contraction bounds the supremum above by $M+\beta\sum_i a_i/2$. Under (Err) use $G$ of Theorem A on that star with log sizes $a_i u$ rounded up. The origin minimizes the unrounded placement cost by the balance condition. The extraction theorem used in Section 5.3 yields zero-one tensors on powers with ratios approaching $M$, allowing $O(1)$ extra in $u$ before powering.

Conversely apply (31) with the given sites and a near-maximizing target $T$ in place of $C$, replacing $2\beta\log2$ by $(\beta/2)\log D_T$ in the lower bound. Its proof is unchanged. We get modular prices $H$ with distance upper factor $L=1+o(1)$ and $\sum_i a_i d(z,x_i)\geq M-o(1)$ at every point $z$ by gathering. Use $\lambda_i$ proportional to $a_i/|y_i|$. Its Euclidean barycenter is zero, and $\mathcal E(\lambda)=o(1)$ by $t^2/r\geq2t-r$ with $r=|y_i|$. On a fixed small box about zero every point is a barycenter with weights at least $\lambda_i/2$, since zero is interior. Hence (24) controls all squared distance deficits by $o(1)$ there. Section 4.3 gives an $o(1)$ comparison coefficient in place of $90\sqrt\eta$ in (22). Indeed all distances from the box to the marks are bounded below, the integrated deficits tend to zero, and $\sum_i(y_i-o)(y_i-o)^{\mathsf T}$ is uniformly positive definite.

Now use Section 5.3 on this exterior list. If the hull contains the disk of radius $b$ about zero, choose $m=\lfloor b/(4Rt)\rfloor$ and cancel a boundary load using $x+(b/2)g/|g|$. The total log size is still $O(rMU/m)$ in the notation of that argument, with constant depending on the exterior list. The limiting comparison again gives condition 6. This proves the equivalence.

## 6. The conclusion at a minimal flat

Write (L) for the uniform fixed-prime estimate at 2. In the notation of [1, Definition 5.2(a)] it says that for nonzero integral $X\equiv A\bmod 2^j$ on any positive-width list, if $\delta=1-\log\|X\|_2/(j\log2)>0$, then $2^\delta\leq 1+3R_P(A)/R_P(X)$. We use also (A1) of [1, Definition 5.2(b)]. The fixed-prime product criterion [7, Theorem 2.2] gives other equivalent formulations of (L).

**Proposition 6.1.** For an individual homogeneous flat $P$, (L) is equivalent to $P\leq B_\alpha^P$ at every positive charge. By (10) any one charge suffices if all placements are allowed. It is also equivalent to

$$
 \liminf_{\beta\downarrow0}
          \frac{P(X)-B_\beta^P(X)}{\beta}\leq0
 \quad\text{at every nonzero integral placed tensor }X .
\tag{34}
$$

In any of these cases for every integer $M>1$, $X\equiv A\bmod M$ and $\delta=1-\log\|X\|_2/\log M>0$,

$$
 \frac{R_P(A)}{R_P(X)}\geq
                 \exp(-H_2(\delta)/\delta)\geq\delta/e.
\tag{35}
$$

**Proof.** Suppose first that (L) holds and $B_\alpha^P(X)<b<P(X)$. In Section 3.4 take $\rho>0$ sufficiently small. The short projected basis there lifts to integral vectors $z_i$ at distance at most $e^{-\rho N}$ from $H$ for large $N$. Every one of them can be approximated by a dyadic $D_i\in H$ to error at most $2e^{-\rho N}$ with common denominator $2^j$, $j=\lceil CN\rceil$. Indeed round its projected coefficients in the integral type basis of $H$ to that mesh, using a sufficiently large fixed $C$. No upper bound on the size of $z_i$ is needed.

Apply (L) to $2^j(z_i-D_i)\equiv -2^jD_i\bmod 2^j$. The precision margin is bounded below at fixed data. Thus $P(z_i)\leq bN+O(1)$ by ordinary summation, also immediate if the error vanishes. The lifted vectors together with $H$ span $J$ and are polynomially many. This contradicts $P(X^{\otimes N})=NP(X)$. Hence $P\leq B_\alpha^P$ and (34) follows.

Conversely suppose (35)'s first inequality fails. For $u=R_P(A)/R_P(X)$ there exist $z>1$ and $0<t<\delta$ with $z^t>1+zu$, by maximizing $(z^\delta-1)/z$. Expand $X^{\otimes n}=(A+(X-A))^{\otimes n}$ and retain only words with more than $tn$ explicit $A$'s, obtaining $Y$. Reexpand in $X,A$ and collect equal ordered words. By subadditivity,

$$
 R_P(Y)\leq R_P(X)^n\big[z^{-t}(1+zu)\big]^n,
 \qquad W=\frac{X^{\otimes n}-Y}{M^{\lceil(1-t)n\rceil}}\text{ is integral}.
$$

Here $Y\ne0$ since $\|X\|_2^n<M^{(1-t)n}$. We have $P(Y)\leq n(P(X)-\lambda)$ with $\lambda>0$, $\log\|Y\|_2\leq C'n$, and $P(W)\leq nP(X)+w\log2$. The projection of $W$ off $Y$ has length at most $e^{-n\kappa}$, where $\kappa=(1-t)\log M-\log\|X\|_2>0$. Use the two-dimensional span with $Y$ first in (5), then (8), and let $n$ grow. This gives

$$
 P(X)-B_\beta^P(X)\geq\min(\lambda-\beta C',\beta\kappa).
$$

This contradicts (34). The optimization just used yields (35) and also $2^\delta\leq1+2u$. The last bound in (35) follows from $-(1-\delta)\log(1-\delta)\leq\delta$. $\square$

The same calculation gives a useful test for arbitrary sequences of lifts. If $A\equiv X\bmod M$ are integral, $X\ne0$, $M=d^r$ with $d\to\infty$ and fixed integer $r\geq1$, $P(X)-P(A)\geq a\log d$ for fixed $a>0$, $\log\|X\|_2\leq(\gamma+o(1))\log d$ with $\gamma<1$, and $\log\|A\|_2=O(\log d)$ on a fixed placement, then for any prescribed $\beta_d\downarrow0$,

$$
\liminf_d\frac{P(X)-B_{\beta_d}^P(X)}{\beta_d\log d}\geq r-\gamma.
$$

Indeed fix $0<t<1-\gamma/r$. In the preceding expansion use $\lambda=t a\log d-w\log2$ by summing at most $2^n$ words, and $C'=\log(2\|A\|_2+\|X\|_2)$. Take the limit in $d$, then $t\downarrow0$. For $r=1$, zero-one inputs with at most $d^{1/2+o(1)}$ occupied cells thus give the lower bound $3/4$ under the stated loss. If the same input sequence admits such losses for every fixed $r$, with the approximants and positive loss rates allowed to depend on $r$, the normalized deficit tends to positive infinity.

There are two consequences for the order of flats.

First, (L) implies modularity directly by (30) on a single supply, (10) and $\beta\downarrow0$. It also gives (A1) with the Euclidean norm. Indeed suppose for a fixed finite set of primes and unbounded $n$ the integral $A_{p,n}$ agree with $X^{\otimes n}$ modulo $p^{b_{p,n}}$ and have value at most $ns$ when nonzero, $s<P(X)$. Combine them by the Chinese remainder theorem, taking one integer scalar per prime. Their sum has value at most $ns+O(1)$ and modulus $\prod_p p^{b_{p,n}}$. By (35),

$$
 \limsup_n n^{-1}\sum_p b_{p,n}\log p\leq\log\|X\|_2 .
\tag{36}
$$

Second, even the original (A1) with $\|X\|_1$ forces (Err). The expansion in the proof of (35), with the $\ell^1$ norm, would contradict (A1) at a single prime for $M$ a prime power. Thus the analogous ratio bound holds. If there were a bad even cell, use (17) at $g$ large enough that the factor $2^{2h}$ converting the two error norms to $\ell^1$ leaves exponential decay. The vectors $Y,W$ are then exponentially close to $A,-p^{-\tau}A$. Both approximations can be rounded within that line to dyadic vectors with common denominator $2^{O_g(h)}$ and exponentially small $\ell^1$ errors, as in Section 3.3. The dyadic argument of Proposition 6.1 now bounds both values by $(4\log2-\sigma)h+O_g(1)$, contradicting (17) and the value of $C_Q$. Compare the two-error argument of Nilsson [8, §4].

For a minimal homogeneous flat satisfying (Err), condition 6 of Theorem A gives $G=P$, so Proposition 6.1 applies. For a minimal homogeneous modular flat use (Err) for modular flats [1, Theorem 5.11], then the same argument within that class. More generally, below the modular $G$ of Theorem A take a minimal homogeneous modular flat $G_0$. This uses compactness as in Section 5.3 and the finite intersection property on chains. Applying the preceding result to $G_0$ proves Theorem B. The use of the modular square lemma in this paragraph is an external input.

In particular for any $P$ satisfying (Err), all the pairs in (35) obey the bound

$$
P(X)-P(A)\leq P(X)-G_0(X)+wH_2(\delta)/\delta .
\tag{37}
$$

The same $G_0$ works for every pair. For example, take disjoint nonempty indicators $X,Y$ on $[d]^3$ with at most $d^{8/5}$ cells in their union and with every pair of labels occurring at most once, and put $A=X+dY$. Then $\delta\geq1/5$ by the support count alone. Any loss linear in $\log d$ on such a sequence forces an asymptotically equally large discrepancy, up to a bounded additive term, between the two ordered flats on $X$.

## 7. Two prescribed tests

### 7.1. Fixing the charge and bounding all coordinates

At bit length $h$, let $\mathcal F_h$ consist of rational spaces containing $C^{\otimes h}$ spanned by at most three integral vectors of Euclidean norm at most $e^{h^2}$. Write

$$
 M_h=\min_{F\in\mathcal F_h}m_{1/h,F}(C^{\otimes h}).
$$

This is a finite list of spaces. No choice of charge, grouping or subsequence is needed to obtain

$$
\begin{aligned}
\text{(Err)}&\quad\Longrightarrow\quad M_h/h\longrightarrow 4\log2,\\
\text{failure of (Err)}&\quad\Longrightarrow\quad
                        \limsup_h M_h/h<4\log2 .
\end{aligned}
\tag{38}
$$

The good case follows from (2) and the primitive crossing line. For failure we need the constants of (15) uniformly as $g$ grows. Use $g$ a power of two and combine four equal square patches at a time. On a patch of side $l=2^j$ keep the sum for each prescribed pair of counts of $Z,D$ over its $l^2N$ slots, contracting only internal seams. At the bottom the multinomial estimate of Section 3.2 is exact as an upper bound. At the next stages, the four child profiles contributing to a fixed parent profile have at most $(l^2 N+1)^8$ choices. Use product and contraction for each choice and then ordinary summation with exterior width at most $4l$. The main entropy estimates combine by concavity. Thus the extra log cost per position, including the last sum over allowed counts, is at most

$$
\sum_{j\geq1}\frac{40\log(4^jN+1)}{2^j N}
                       =O(\log(N+1)/N).
\tag{39}
$$

The extra two count exponents at the top are included in 40. For $g=1$ one may add the single cell's final sum separately. The norm argument already has a per-position overhead $O(1/g)+O(\log(n+1)/n)$. Thus the two losses in (15) hold for all independently large $g,N$.

Fix a bad even cell, which exists by failure of (Err). Put $s=\log_2 q$. Choose a sufficiently large constant integer $N_0$, and for each large $h$ take the largest power of two $g\leq h/(sN_0)$ and $N=\lceil h/(sg)\rceil$. Then $N_0\leq N\leq2N_0+1$ and $h\leq sgN<h+sg$. Restrict (16) to alphabet $2^h$. The extra cap loss is at most $4sg\log2$, absorbed by choosing $N_0$ large. Hence (17) holds, with slightly decreased positive constants independent of $N_0$ once it is large. The integral vectors $(\operatorname{den} A)A,Y,W$ have log norms at most $K_2 gh$ for a fixed $K_2$, by (14)–(17). Enlarge $N_0$ so that $K_2/(sN_0)\leq1$ and $2K_1/(sN_0)<\sigma/2$. Now (18) at $\alpha=1/h$ saves at least $\min(\sigma/2,\xi/(2sN_0))$ per bit. This proves (38). In fact the same spaces $F_h$ satisfy $4h\log2-m_{\alpha,F_h}(C^{\otimes h})\geq c_1\alpha h^2$ with a fixed $c_1>0$ for all $0<\alpha\leq1/h$, directly from (18). This separates the two cases even for any preassigned $0<\alpha_h\leq1/h$ with $\alpha_h h^2\to\infty$, by dividing the deficit by $\alpha_h h^2$ and using (2) in the good case. Finiteness of the list does not amount to an algorithm for evaluating an arbitrary flat.

### 7.2. One sequence independent of the flat

For any fixed rational $0<\epsilon\leq1$ there is a sequence of nonzero integral tensors $T_k$ on the four $2^k$-letter sites with $\|T_k\|_{\max}\leq2^{\epsilon k}$. It is independent of $P$ and satisfies

$$
\begin{aligned}
\text{(Err)}&\quad\Longrightarrow\quad P(T_k)/(k\log2)\longrightarrow4,\\
\text{failure of (Err)}&\quad\Longrightarrow\quad
                            \limsup_k P(T_k)/(k\log2)<4 .
\end{aligned}
\tag{40}
$$

We give the enumeration in detail to avoid evaluating an unknown flat.

Enumerate the data (12) with $p=2$, $q=2^s$, positive rational upper bounds $z_*,d_*,e_*$ on the three Frobenius norms, rational $0<\theta<1$, $0<\delta<1-\theta$, $0<u,v<1$, and integer $g\geq1$. Keep records satisfying

$$
 \left[u^{-\delta}v^{-\theta}
        (u z_*+v d_*+e_*)\right]^g\leq q^{-6}.
\tag{41}
$$

Clearing powers makes this an exact rational test. For one grid form its outside polynomial array $F(u,v)$ with cell $uZ+vD+E$, now treating $u,v$ as indeterminates. Choose a positive integer $d$ clearing the polynomial coefficients, and an integer $H\geq1$ with $d$ and every coefficient absolute sum of $dF$ at most $2^H$. Use the denominator of the cell data raised to $g^2$ and the least such $H\geq1$.

On $N$ copies keep the terms of $F^{\otimes N}$ of first degree below $\delta g^2N$ and second degree at least $\theta g^2 N$, and sum their coefficients to obtain $A_N$. This is precisely $A$ of Section 3.2. In the discarded part $R$ both degrees are below the given thresholds. Weighting its words by the numerical $u,v$ in (41) bounds its operator norm by $q^{-6gN}$. Indeed each word has operator norm at most the product of its cell bounds, and its weight is at least $u^{\delta g^2N}v^{\theta g^2N}$. Hence $A_N$ agrees with the crossing modulo even integers up to that maximum error, by (14). It is nonzero. For a flat satisfying (Err), (3) applied to $A_N/2$ shows that $d^N A_N$ has a bounded loss from $4sgN\log2$, with a bound depending only on the record.

If (Err) fails, condition 2 fails. Choose an offending dyadic size and a fixed integer $K\geq0$ large enough for the magnitude bound, with loss greater than $w\log(e(K+6))$. Double the approximant in (1). Take $\theta=1/(K+6)$ and $v=q^{-(K+6)}$. At the actual norms,
$v^{-\theta}(v\|D\|_2+\|E\|_2)\leq4q^{-3}<1$.
Thus we may first take $u$ small, then $\delta$ small enough for both (41)'s base to be strictly below one and the price saving of Section 3.2 to hold. Take sufficiently close rational norm bounds and $g$ sufficiently large. This fixed record has a strict linear loss for all sufficiently large $N$ by (16).

List the candidate records by positive integers $i$, using the fixed unary encoding in the supplement. At length $k$ use only $i(i+1)\leq k$ and $q_i^{2g_i(g_i+1)}\leq k^2$, skipping invalid or failing records. Each fixed valid record eventually qualifies. Use

$$
 N_i=\left\lfloor\frac{\epsilon k}{i(i+1)(s_i g_i+H_i)}\right\rfloor .
$$

Take the grouped product of the corresponding integral arrays $d_i^{N_i} A_{N_i}$, omitting zero counts and filling unused bits with copies of $C$. The budgets follow from $\sum_{i\geq1}1/(i(i+1))=1$. In the good case each finite initial list contributes bounded total loss, and after index $j$ the loss is at most $4k(\log2)/(j+1)$ by nonnegativity. In the bad case one fixed record receives a positive fraction of the bits eventually, and no other factor exceeds its cap. This proves (40).

There are $2g(g+1)$ seams including the boundary. Thus one may enumerate all seam assignments for each activated grid in polynomial time in $k$, multiplying polynomials with total degree $g^2$ and accumulating by exterior labels. All rational parameters in a decoded record have numerator and denominator bit sizes $O(\log(k+1))$ and the denominators in the exponents are polynomially bounded, so (41) can be checked exactly by clearing powers. To query a single entry, split its four indices into the prescribed blocks. Multiply the indicated bivariate polynomials of $dF$ and sum the required coefficients. The total degrees are polynomial in $k$ and the coefficient-sum bounds give polynomial bit lengths. This is a polynomial-time algorithm per entry, with no assertion of a useful startup bound for a given failure. The product itself need not be a lift.

## 8. Scope and reproducibility

Theorem A reduces the comparison to a fixed tensor, but the power degrees in (2) are unbounded. The explicit bound (3) is conditional on passing the test. We have neither a proof that every homogeneous flat passes it nor an example failing it. In particular (37) leaves the discrepancy between ordered flats for an individual nonminimal $P$.

Run `python -B verify.py` in the extracted supplement with Python 3.10 or later. The scripts use exact integer and rational arithmetic. Two implementations compute a two-by-two grid by sweeping and by summing over all interior labels. The test on two copies has 961 pairs of supported entries, divisor four and span dimension three. It checks the congruence before the real truncation, a nonzero residual and the comparison with the coefficient algorithm in Section 7.2. Other checks cover 54,257 multinomials, 100 rational quotient roundings, and the numerical constants and 545 weight choices in the midpoint calculation. These are checks of finite identities, not simulations of the values of unknown flats. The mathematical assertions rest on the proofs and the named external inputs.

## References

[1] Tokuhiro Eto. *The Integers We Thought We Knew: Arithmetic Tensor Geometry through the Proofs of Alpöge and OpenAI*. 2026. [arXiv:2612.39031v1](https://arxiv.org/abs/2612.39031v1), especially Theorem 5.11, §8 and Appendices D–F. See also [Hexagon 2612.04265v4](https://hexagonmath.org/pdf/2612.04265v4).

[2] OpenAI. *Arithmetic tensor geometry*. December 11, 2026 edition. [OpenAI Math Release](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), §§3 and 5, especially Lemmas 5.2–5.3 and Proposition 5.7.

[3] OpenAI. *Euclidean geometry in the asymptotic spectrum of tensors*. November 24, 2026 edition. [OpenAI Math Release](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), §§3–5.

[4] Huanyi Zhou. *Asymptotic spectral geometry and the complexity of tensors*. 2026. [arXiv:2611.38525v3](https://arxiv.org/abs/2611.38525v3), Theorem 3.15.

[5] Huayi Chen and Yijun Yuan. *On the tensor product of semistable Hermitian adelic vector bundles over an adelic curve*. 2026. [arXiv:2611.28474v2](https://arxiv.org/abs/2611.28474v2), Definition 2.1, Theorem 1.2 and Corollary 7.3.

[6] Jeremy Rodgers. *An arithmetic system of measured subspaces: Gaussian filtrations, local comparison and Arakelov degree*. 2026. [Zenodo](https://doi.org/10.5281/zenodo.25220760), [§5.8, Definition 5.20 and Lemma 5.26](https://www.everythingequation.com/research/measured-subspaces/section-5-8).

[7] Jeremy Rodgers. *A fixed-prime criterion for adelic tensor comparison: sharp entropy bounds and measured lattices over rational sequence fields*. 2026. [Zenodo](https://doi.org/10.5281/zenodo.25228539), [§2, Theorem 2.2](https://www.everythingequation.com/research/fixed-prime/section-2).

[8] Willy Nilsson. *One precision rate for arithmetic tensor comparison*. 2026. [certXiv 2612.00158v2](https://certxiv.org/abs/certxiv:2612.00158v2), §4. See also Tokuhiro Eto, *Radix independence of arithmetic tensor preorders*, 2026, [Hexagon 2612.08643v2](https://hexagonmath.org/pdf/2612.08643v2), pp. 7–8.
