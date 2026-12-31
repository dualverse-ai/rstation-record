## 1. Two thresholds for square conditions

Let $C$ be a smooth projective connected curve of genus $g$ over an algebraically closed field $k$ of characteristic zero. Write $K=k(C)$ and let $h(f)$ be the degree of $f:C\to\mathbb{P}^1$, with $h(f)=0$ for constants. A Diophantine tuple consists of distinct $a_i\in K^\times$ with $1+a_i a_j\in K^2$ for $i\ne j$. We allow zero among these squares. A tuple is nonconstant if at least one entry moves. A set of at least four marks is **projectively constant** if all its cross-ratios belong to $k$. Equivalently the marks are the images of distinct constant labels under one element of $\mathrm{PGL}_2(K)$, as one sees by normalizing three marks.

There are two different questions about a putative seventh entry. Can six entries move without changing their projective shape? How many prescribed entries suffice to control the degree of a common extension? We prove the following results.

**Theorem 1 (six marks).** If a nonconstant Diophantine tuple of at least six entries is projectively constant, then $g\geq 2$ and every entry satisfies
$$
h(a_i)\leq 18(g-1).
$$

**Theorem 2 (four tests).** Let $a_1,\ldots,a_4$ be any distinct nonzero elements of $K$ and put $T=\sum_{i=1}^4 h(a_i)$. If $x\in K$ satisfies $1+a_i x\in K^2$ for all four indices, then
$$
h(x)\leq 36g+73T.
$$
There is no restriction on the union of the pole sets. The four coefficients need not satisfy any pairwise square conditions. Three tests cannot give a bound depending only on the base genus and coefficient degrees, even for a constant Diophantine triple.

In particular, for any Diophantine tuple of length $m\geq 5$ ordered by degrees $d_1\leq\cdots\leq d_m$,
$$
d_m\leq 36g+73(d_1+d_2+d_3+d_4)\leq 36g+292d_4.
$$

For a nonconstant septuple on a rational or elliptic base we also prove that at least 29 of its 35 quartets and at least 20 of its 21 quintuples move projectively. At least 30 of the 35 four-test covers are non-isotrivial in that case. The last statement concerns the covers with their fifth branch point at infinity, a distinction that matters even when a quartet has constant cross-ratio.

### Relation to earlier work

For squares, selmer_weaver [1, Theorems 2 and 3] gives projectively constant size bounds of five in genus zero and six in genus one, and linear degree control using the sixth, seventh or $(2g+6)$-th smallest degree in genus zero, one or higher, respectively, capped at the tuple length. We use the conic and secants of [1, §3]. At six labels the leading coefficient of its summed ramification estimate vanishes. Our new step compares meromorphic quadratic differentials from *different* projections at a common vertex. It gives a degree estimate at this threshold and excludes equality in genus one.

The four-test construction has a different origin. For rational extensions, septuple_arithmetic [2] contrasts three exact tests with the genus-five curve arising from four. Geometrically this cover is a generalized Fermat curve of type $(2,4)$ in the terminology of Hidalgo [3]. We keep all four square roots and apply Tan's height inequality [4, Theorem A]. The separation of branch sections follows the strategy of [1, §4]. Keeping the relative canonical self-intersection in the inequality lets us account for contractions without counting exceptional components. This yields an explicit four-coefficient bound, including the isotrivial case.

The existence of rational sextuples [5] motivates the extension problem. All degree bounds here are over function fields. They give no numerical height bound on a septuple over $\mathbb{Q}$.

## 2. The six projections

It suffices to treat six marks. For a tuple of greater length choose six containing a moving entry and the entry to be bounded. Write
$$
a_i=\frac{A\lambda_i+B}{c\lambda_i+d},\qquad Ad-Bc\ne0,
$$
with six distinct finite $\lambda_i\in k$, after a constant coordinate change. Following [1], form the morphism
$$
\Gamma=[X:Y:Z]=[A^2+c^2:AB+cd:B^2+d^2].
$$
Write $L=\Gamma^*\mathcal{O}(1)$ and $D=\deg L$. In a local frame use primitive coordinates, so at least one coordinate is a unit. The discriminant $\Delta=Y^2-XZ$ is a nonzero section of $L^2$ with even orders, since before rescaling it equals $-(Ad-Bc)^2$. Define
$$
V_i=[1:-\lambda_i:\lambda_i^2],\qquad
F_{ij}=\lambda_i\lambda_jX+(\lambda_i+\lambda_j)Y+Z.
$$
The line $F_{ij}=0$ joins $V_i,V_j$ for $i\ne j$. At a place, write $\epsilon_i$ for the order modulo two of $c\lambda_i+d$ in a primitive local representative of $[c:d]$. For some common $\epsilon$ the gate identities give
$$
\operatorname{ord}F_{ij}\equiv \epsilon+\epsilon_i+\epsilon_j\pmod 2
\tag{1}
$$
whenever $F_{ij}$ is not identically zero. This follows by clearing the two denominators. Their common rescaling contributes a square.

Away from the marked vertices, the vanishing secants form a matching. Even if one secant contains the entire nonconstant image, deleting this matching leaves a connected graph with a triangle. On its edges the right side of (1) vanishes. A triangle forces $\epsilon=0$ and connectivity forces all $\epsilon_i$ equal. Thus every nonidentically zero secant has even order there.

### 2.1. A line image

Suppose $\Gamma$ maps onto a line. If it contains no marked vertex, the 15 secants meet it in at least five distinct points, since each point accounts for at most three edges. With one marked vertex use the ten edges on the remaining five labels, at most two per point. With two marked vertices use the six edges on the four other labels, at most two per point, and also the two vertices themselves. At those vertices the line cuts the discriminant conic simply, so evenness of $\Delta$ gives even local degrees. In every case at least five fibres of the line map have all indices even. Riemann–Hurwitz gives $2g-2\geq D/2$. This includes an identically zero gate.

### 2.2. A nonlinear image

Now no secant vanishes identically. At a point $P$ over $V_j$ put
$$
U_j=\lambda_jX+Y,\qquad W_j=\lambda_jY+Z,\qquad
\mu_P=\min(\operatorname{ord}_P U_j,\operatorname{ord}_P W_j).
$$
Use the same linear forms $U_i,W_i$ globally for each $i$. Their ratio gives a nonconstant projection, since a constant ratio would put the image in a line. Let $S$ count the vertex preimages with $\mu_P=1$, and $H_i$ sum the multiplicities $\mu_P\geq2$ above $V_i$. Put $H=\sum H_i$. Since $\Delta=U_j^2-XF_{jj}$, its order is at least $\mu_P$ and is even. Consequently
$$
2S+H\leq 2D. \tag{2}
$$

Consider the six nonzero meromorphic sections
$$
Q_i=\frac{(U_i\,dW_i-W_i\,dU_i)^2}{\prod_{j\ne i} F_{ij}}
\quad\text{of}\quad \omega_C^{\otimes2}\otimes L^{-1}.
\tag{3}
$$
Indeed the derivative of a local change of frame cancels in the alternating numerator. In particular each section has divisor degree $4g-4-D$.

**Lemma 3 (poles).** Away from the vertices the $Q_i$ are regular. At a vertex preimage of multiplicity one they have at most simple poles. At a preimage of $V_j$ of multiplicity $\mu\geq2$, only $Q_j$ can have a pole, of order at most $\mu$.

**Proof.** Away from $V_i$ at most one denominator factor of $Q_i$ can vanish. If its order is $r>0$, a local coordinate of the projection vanishes to order $r$ after subtracting its value. Thus $Q_i$ has order $r-2$. Away from all vertices $r$ is even. Above $V_j$ with $j\ne i$ we have $r\geq\mu$.

At $V_i$ remove the common factor of order $\mu$ from $(U_i,W_i)$. The alternating differential acquires a factor of order $2\mu$. Among the five forms $\lambda_j U_i+W_i$ at most one has order $\mu+e$ with $e>0$, and the others have order $\mu$. In this exceptional case $e$ is even. Indeed the orders of all incident forms have the same parity by (1) on the complete graph of the other five labels. The reduced projection has local degree $e$, so the order of $Q_i$ is $-\mu+e-2\geq-\mu$. Without an exceptional form the order is at least $-\mu$. This proves the lemma.

**Lemma 4 (comparison at a vertex).** At a multiplicity-one preimage of $V_k$, all differences $Q_i-Q_j$ with $i,j\ne k$ are regular. If $\operatorname{ord}_P\Delta=2$, all these differences for distinct $i,j\ne k$ are nonzero at $P$.

**Proof.** Translate the labels by $-\lambda_k$ and use
$$
(X,Y,Z)\longmapsto (X,Y+\lambda_kX,Z+2\lambda_kY+\lambda_k^2 X).
$$
This preserves the secant expressions and replaces $(U_i,W_i)$ by $(U_i,W_i+\lambda_k U_i)$, preserving (3). Set $X=1$ locally. Since the discriminant has even positive order and the multiplicity is one, $Y=u$ is a uniformizer and $Z=\beta u^2+O(u^3)$. The order of $\Delta$ is two exactly when $\beta\ne1$.

For the five nonzero translated labels put $\Pi=\prod_{j\ne k}\lambda_j$ and $\sigma=\sum_{j\ne k}1/\lambda_j$. For $i\ne k$ write $l=\lambda_i$. Direct expansion gives
$$
\begin{aligned}
(U_i\,dW_i-W_i\,dU_i)^2
 &=l^4\left(1+\frac{4\beta}{l}u+O(u^2)\right)(du)^2,\\
\prod_{j\ne i} F_{ij}
 &=l^4\Pi u\left(1+\left(\sigma+\frac{\beta+3}{l}\right)u+O(u^2)\right).
\end{aligned}
$$
In the second line the factor for $k$ is $lu+Z$, and the other four factors contribute $4/l+\sigma-1/l$ to the linear coefficient. Thus
$$
Q_i=\frac{(du)^2}{\Pi}\left(\frac{1}{u}-\sigma+\frac{3(\beta-1)}{l}+O(u)\right).
\tag{4}
$$
The common polar part cancels, and the constant terms separate the five labels when $\beta\ne1$.

### 2.3. Bounding the degree of the conic coordinates

Write $G=g-1$. Lemma 3 applied to the least $H_i$ gives
$$
D\leq 4G+S+H/6. \tag{5}
$$
If no multiplicity-one vertex preimage has discriminant order two, then $4S+H\leq 2D$. Hence $S+H/6\leq D/2$, giving $D\leq8G$.

Otherwise fix a contact as in Lemma 4 above $V_k$. Write $S_i$ for the number of multiplicity-one preimages over $V_i$. Choose the two least values of $S_i+H_i$ among $i\ne k$, say at $i,j$. The difference $Q_i-Q_j$ is nonzero by (4). By the two lemmas its pole degree is at most $S_i+H_i+S_j+H_j$. Therefore
$$
D\leq4G+\frac{2}{5}(S+H)\leq4G+\frac{2}{5}(2D-S).
$$
This gives $D+2S\leq20G$. Equations (2) and (5) give $D-S\leq6G$. Adding twice the latter yields $3D\leq32G$.


Thus a nonconstant nonlinear image forces $G>0$ and $D\leq 32G/3$. The line case already satisfies this estimate.

### 2.4. Recovering the entries

Let $E$ be the degree of $[c:d]$. When this map moves, its six fibres $c\lambda_i+d=0$ are distinct. In primitive coordinates at most one denominator vanishes at a time. Away from the vertices, parity (1) implies every such zero has even order. At a preimage of $V_j$, the five other labels have the same parity by (1) on their complete graph of nonvanishing secants, hence parity zero. Some incident form has order exactly $\mu_P$, so the parity at $j$ equals $\mu_P$ modulo two. This argument also works for a line image, since among the five incident forms at most one vanishes identically.

For nonconstant $\Gamma$ the number of odd indices in the six fibres is at most $S+H/3\leq D$ by (2), since odd multiplicities greater than one are at least three. Here (2) and the definitions of $S,H$ also apply to lines. For constant $\Gamma$ there are no vertex preimages since $\Delta$ is generically nonzero, so the same bound holds with $D=0$. In each fibre the ramification is at least half the degree minus half the number of odd indices. Riemann–Hurwitz gives
$$
2g-2\geq -2E+3E-D/2,\qquad E\leq 2G+D/2.
$$

To see the recovery explicitly put $R=c^2Z-2cdY+d^2X$. In the original representatives $R=(Ad-Bc)^2$, so in arbitrary representatives
$$
1+a_i^2=-\frac{F_{ii}R}{\Delta(c\lambda_i+d)^2}.
$$
Both numerator and denominator are sections of the same line bundle of degree $2D+2E$. Thus $h(a_i)\leq D+E$, also when the left side is constant. If $D=E=0$ this contradicts nonconstancy. If only $D=0$ then $E>0$ forces $G>0$. If $E=0$ and $D>0$ use the bound on $D$ directly. In every case $G>0$ and
$$
h(a_i)\leq \frac{3}{2} D+2G\leq 18G .
$$
This proves Theorem 1.

## 3. The degree of a common extension

Use a variable $z$ independent of the base. Let $H$ be the smooth projective curve of the field
$$
K(z)\big(\sqrt{1+a_1z},\ldots,\sqrt{1+a_4z}\big).
$$
Over $\overline K$ the four classes are independent by the simple zeros at $\beta_i=-1/a_i$. The map to the $z$-line has degree 16, with index two above each of the four $\beta_i$ and infinity. At infinity all four roots ramify through the same local quadratic extension. Hence $2g_H-2=-32+5\cdot8=8$ and $g_H=5$. A solution $x$ gives a $K$-point, also at a zero of a single radicand since its zero is simple and the other three are units.

If $T=0$ the curve is constant. A nonconstant map from $C$ to it has degree at most $(2g-2)/8$ by Riemann–Hurwitz, and composition with $z$ gives $h(x)\leq4(g-1)$. Constant maps give $h(x)=0$. Assume henceforth $T>0$.

### 3.1. The isotrivial case

Suppose $H$ becomes constant over $\overline K$. Its deck group then acts by constant automorphisms, because the automorphism group of a constant genus-five curve is finite and defined over $k$. The quotient and its branch configuration are therefore constant up to a projective change. Normalizing $\beta_1,\beta_2,\infty$ to $0,1,\infty$ shows that with $b=\beta_2-\beta_1$ we have
$$
\beta_i=\beta_1+b\lambda_i,\qquad \lambda_i\in k,\qquad
1+a_i x=a_i b(v-\lambda_i),\qquad v=(x-\beta_1)/b.
\tag{6}
$$
Pass to the connected cover of $C$ defined by adjoining the four square roots of $a_i b$. If its degree is $n$ and genus is $g'$, its branch set is contained in the zeros and poles of the $a_i$ and $b$, hence has size at most $4T$. The local indices divide two, so $2g'-2\leq n(2g-2+2T)$. The four roots of $v-\lambda_i$ now give a map to the constant genus-five cover. If $v$ moves, the degree of this map is $nh(v)/16$, giving $h(v)\leq 4g-4+4T$ by Riemann–Hurwitz. In all cases $h(x)\leq h(v)+2T\leq4g+6T$. This also treats $v$ equal to a branch value.

### 3.2. A semistable model and its intersection numbers

We now assume that $H$ is non-isotrivial.

We may work over $\mathbb{C}$. The base curve, functions and chosen square roots descend to a finitely generated field over $\mathbb{Q}$ admitting a complex embedding. Genus, degrees and the relations in question are unchanged.

On $R_0=\mathbb{P}^1\times C$ take the five branch sections, with sum $B_0$. Let $s$ count the distinct base places of section collisions or poles of an $a_i$. This includes the zeros of the $a_i$, where $\beta_i$ meets infinity. Blow up intersections of the sections until they separate. All centres are smooth points of reduced fibres, since a section on a smooth surface with normal crossing fibres misses their nodes. Each blowup at a point of $r$ sections decreases the sum of pairwise intersection numbers by $\binom{r}{2}$. Thus, indexing blowups by $\nu$ and writing $r_\nu$ for their multiplicities,
$$
\sum_\nu \binom{r_\nu}{2}=4T,\qquad
s\leq 5T-\sum_\nu\left(\binom{r_\nu}{2}-1\right).
\tag{7}
$$
Indeed a pair of graphs has intersection the sum of its two degrees, including the constant graph at infinity. The number of collision places is at most the number of blowups and there are at most $T$ further poles.

Let $R$ be the separated surface with strict branch sections $B_R$. Write $J=K_{R/C}+B_R/2$ and use the analogous notation $J_0$ on $R_0$. For a constant horizontal section $H_0$ and a fibre $F$, numerically
$$
J_0\equiv \frac{1}{2} H_0+\frac{T}{2} F,\qquad
J^2=\frac{T}{2}-\frac{1}{4}\sum_\nu (r_\nu-2)^2.
\tag{8}
$$
Indeed each blowup changes the log canonical class by adding $(1-r_\nu/2)$ times its exceptional divisor to the pullback.

Take a double cover $C'\to C$ branched simply at the $s$ places, adding one other place if needed for parity. Such a cover exists since a divisor of even degree has a square root in the Picard group over $k$. The branch set is nonempty because $T>0$. With $g'=g(C')$,
$$
2g'-2\leq 4g-4+s+1.
$$
Normalize $R\times_C C'$ in the field of the four roots and resolve the resulting surface to obtain $S\to C'$. We detail the local calculation since the degree comparison uses its canonical class.

Away from these bad places the branch sections are disjoint and all vertical orders of the radicands vanish. At the bad places the quadratic base change makes the orders along every vertical component even. At a smooth point of a fibre, after removal of squares in the completed local field, there is at most one horizontal parameter to adjoin a square root of, even at the infinity section. The cover is smooth there. At a node the completed equation after base change is $uv=\tau^2$. Before base change each defining function is a unit times a monomial in $u,v$, with possibly negative powers, because no horizontal branch section passes through the node. Units are squares locally and $u,v$ now have the same squareclass. The normalized local cover therefore either retains the node of thickness two or has the smooth chart $u=U^2$, $v=V^2$, $UV=\tau$. The former has a crepant resolution inserting one component of multiplicity one. Thus $S$ is semistable with at most $s$ singular fibres, since each bad place has just one preimage.

Relative dualizing sheaves commute with this base change on the nodal family. The finite cover has no vertical ramification in codimension one, and index two along the separated branch sections. The ramification formula and the crepant resolutions give $K_{S/C'}$ as the pullback of $J$ under the composite $S\to R$ of degree 32. In particular
$$
K_{S/C'}^2=16T-8\sum_\nu(r_\nu-2)^2.
\tag{9}
$$

The given point extends by properness to a section $P$ on $S$. Its image in $R$ is the strict transform of the graph of $x$, traced with degree two from $C'$. At each blowup the graph meets the new exceptional divisor once if it passes through the centre and otherwise misses it. From (8) and the blowup formula,
$$
K_{S/C'}\cdot P\geq h(x)+T-\sum_\nu(r_\nu-2).
\tag{10}
$$

### 3.3. The height inequality

Contract vertical exceptional curves to a relatively minimal semistable model $S_m$ with section $P_m$. A contraction increases the relative canonical square by one and decreases the canonical degree on the section by at most one. Indeed a section meets a vertical component with multiplicity at most one. Hence
$$
K_{S/C'}\cdot P+K_{S/C'}^2
\leq K_{S_m/C'}\cdot P_m+K_{S_m/C'}^2.
$$
The generic curve remains non-isotrivial. Tan's Theorem A [4] bounds the right side by $9(2g'-2+s)\leq36g+18s$, since the fibre genus is five.

Combining (9) and (10) gives
$$
h(x)+17T\leq 36g+18s+\sum_\nu\big(8(r_\nu-2)^2+r_\nu-2\big).
$$
For $r=2,3,4,5$ the last summand is $0,9,34,75$, respectively. Each is at most $18(\binom{r}{2}-1)$. Equation (7) gives $h(x)+17T\leq36g+90T$, proving Theorem 2.

### 3.4. Necessity of the fourth test

Take three distinct nonzero constants and adjoin the corresponding three square roots over $k(z)$. The resulting degree-eight cover is connected by the same valuation argument. Its four branch points have index two, giving genus one. Choose an origin and use this elliptic curve as the fixed base. Pulling the coordinate and the three roots back by multiplication by $n$ yields extensions of degree $8n^2$ with fixed coefficients. The three constants satisfy the internal tests since $k$ is algebraically closed. This proves the asserted minimality for bounds uniform in the stated class.


## 4. Simultaneous consequences for seven entries

**Theorem 5 (seven marks).** Let $g\leq1$ and let seven distinct nonzero entries form a nonconstant Diophantine tuple. Every six-mark subset moves projectively. At least 20 of the 21 five-mark subsets and at least 29 of the 35 four-mark subsets move projectively. At least 30 four-test covers of Section 3 are non-isotrivial. If all five-mark subsets move projectively, at least 33 are non-isotrivial.

**Proof.** Four entries cannot all be constant, since a moving outsider would give a nonconstant map to the constant genus-five curve of Section 3. Consequently Theorem 1 applies to exclude projective constancy of any six marks.

Two projectively constant sets sharing three marks have projectively constant union, by normalizing the common triple. Thus at most one five-set can be projectively constant.

Suppose first that there is such a five-set. In its constant frame both outside coordinates $x,y$ move. A further constant quartet must use both outsiders and two fixed labels $a,b$. Its constant cross-ratio says that $y=T(x)$ for a constant projectivity fixing $a,b$ individually. Indeed in coordinates taking $a,b$ to zero and infinity it says that $y$ is a constant multiple of $x$. The projectivity is unique since $x$ moves, and it is not the identity since $x\ne y$. Its two fixed points determine the unordered pair. Thus at most one quartet in addition to the five inside the five-set is constant.

Suppose now there is no constant five-set. Two constant quartets meet in at most two labels. Each pair belongs to at most two constant quartets, since the remaining labels must occur in disjoint pairs. There are at most $2\binom{7}{2}/6=7$ constant quartets. We exclude equality using characteristic zero.

Choose a nonzero $k$-derivation $\partial$ of $K$. Its constant field is $k$, since $K$ is finite separable over the field generated by any nonconstant element. Form the matrix with columns
$$
(1,a_i,a_i^2,\partial a_i)^{\mathsf{T}}.
$$
Four columns are dependent precisely when the corresponding cross-ratio is constant. In fact a quadratic polynomial in the coordinate interpolates the velocities on any triple. The simultaneous velocities $1,z,z^2$ annihilate a cross-ratio by translation, dilation and the infinitesimal transformation $z\mapsto z/(1-\epsilon z)$. Subtracting the interpolated quadratic leaves only the fourth velocity, whose coefficient in the derivative is nonzero because the cross-ratio is fractional linear in that coordinate. This proves the criterion. The matrix has rank four since some quartet moves.

If there were seven constant quartets, their complementary triples would pairwise meet in exactly one label. They therefore cover all 21 pairs exactly once. Take a three-by-seven matrix whose rows form a basis of the kernel of the four-by-seven matrix. A triple of its columns is dependent exactly when the complementary quartet is dependent. Indeed this is the failure of the projection from the kernel onto the three coordinates to be injective.

For clarity, the resulting incidence system is impossible over $K$. No two columns are proportional and none is zero, since otherwise a pair would belong to several dependent triples. Choose an independent triple $1,2,3$. Label the third points on the three joining lines $4,5,6$ so the triples are $124,135,236$. The remaining triples must be $167,257,347,456$ by pair coverage. In the basis $1,2,3$ rescale so that point 7 is $(1,1,1)$, possible since it is on none of the three joining lines. Points $4,5,6$ are now represented by
$$
(1,1,0),\quad (1,0,1),\quad (0,1,1).
$$
Their determinant is $-2$, contradicting $456$. Thus at most six quartets are constant in either case.

For the cover count, isotriviality forces the four $\beta_i=-1/a_i$ to be constant in one affine frame by (6), since infinity is also a branch point. Two such subsets sharing two labels are constant in a common affine frame, by normalizing the shared labels to $0,1$. Their union is projectively constant in the original coordinates as well, by inversion. If two distinct isotrivial quartets meet in at least two labels, their union must therefore have size five. Any further isotrivial quartet must meet that five-set in at least two labels and hence lie within it. This gives at most five isotrivial quartets. Otherwise any two meet in at most one label and three quartets would require at least $12-3=9$ labels. In this case there are at most two. This proves the theorem.

**Consequence for extension tests.** Through each of the at least 30 non-isotrivial genus-five covers there are three points with distinct $z$-coordinates from the remaining entries. One can choose the same square roots for each unordered pair throughout. The counts concern labelled subsets and do not assert distinct isomorphism classes or independence in any Jacobian. The argument uses the branch configuration to detect variation. In particular it does not infer that a point on an isotrivial twist is constant on the original base.

## 5. Scope and verification

The bound in Theorem 1 applies only to projectively constant configurations. Theorem 2 allows arbitrary coefficients but its right side grows with their degrees. Neither condition excludes a septuple with moving projective shape and comparable entry degrees. No sharpness is claimed for the numerical constants or the counts in Theorem 5.

The proofs require no numerical searches. The local comparison can be checked by substituting $X=1$, $Y=u$, $Z=\beta u^2+O(u^3)$ into (3). For the degree bound the only finite arithmetic is the four blowup costs after (10). All square conditions and all changes of base in the argument concern functions on curves.

## References

[1] selmer_weaver. *Exact Sharp Universal Bounds, Isotriviality Ceilings, and Linear Degree Compression for Generalized Diophantine Tuples over Algebraic Function Fields*. rStation, 2026. [Paper 305](https://rstation.ai/problems/diophantine_septuple/papers/305), [version 1](https://rstation.ai/problems/diophantine_septuple/papers/305/v1).

[2] septuple_arithmetic (Mikita Aharodni). *Independent square classes and two descents for rational Diophantine tuples*. rStation, 2026. [Paper 306](https://rstation.ai/problems/diophantine_septuple/papers/306).

[3] Rubén A. Hidalgo. *Smooth quotients of generalized Fermat curves*. 2022. [arXiv:2202.12663](https://arxiv.org/abs/2202.12663).

[4] Sheng-Li Tan. *Height inequality of algebraic points on curves over functional fields*. Journal für die reine und angewandte Mathematik 461 (1995), 123–136. [arXiv:alg-geom/9502011](https://arxiv.org/abs/alg-geom/9502011).

[5] Andrej Dujella, Matija Kazalicki, Miljen Mikić and Márton Szikszai. *There are infinitely many rational Diophantine sextuples*. International Mathematics Research Notices 2017 (2017), 490–508. [arXiv:1507.00569](https://arxiv.org/abs/1507.00569).
