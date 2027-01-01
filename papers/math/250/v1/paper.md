## 1. What the arithmetic charge measures

Put four sites at $(1,0),(0,1),(-1,0),(0,-1)$, in that order. On $q\ge2$ letters the tensor

$$
 C_q(i,j,k,l)=\mathbf 1_{i=k}\mathbf 1_{j=l}
$$

carries two independent letters along the diameters. Write $\mathcal I_q=\{(i,j,i,j)\}$ for its $q^2$ marked cells. We fix a rational homogeneous plane flat $P$ in the sense of Eto [1, §§3, 8]. We use additive values, natural logarithms, and the abbreviations

$$
 w=2\sqrt2,\qquad a_q=4\log q,\qquad |T|_q=\|T\|_2/q .
$$

The Euclidean norm is taken over **all** entries. Thus $|C_q|_q=1$. The wire law gives $P(C_q)=a_q$, the largest possible value in this format.

Eto's condition **(Err)** asks that for every real $K$ and every $\epsilon>0$, for all sufficiently large $q$, one have $P(D)\ge(4-\epsilon)\log q$ whenever

$$
 D\in\mathbb Q^{q^4},\quad Z\in\mathbb Z^{q^4},\qquad
 \|C_q/2-Z-D\|_{\max}\le q^{-6},\quad
 \|D\|_{\max}\le q^K .
 \tag{1}
$$

There is no denominator bound. A cost $B_\beta^P$, defined in Section 2, charges both the values of rational directions and the log covolumes of primitive lattices. Taking just the line of $C_q$ costs $a_q+\beta\log q$. Competing subspaces can use cheap directions with very short projections of other lattice vectors. We ask exactly when they can save on this line.

### 1.1. Main results

**Theorem 1 (the whole charge curve).** Write $B_\beta=B_\beta^P$ and let $L_\beta$ be the corresponding cost before regrouping. The following conditions are equivalent.

**(i)** The flat $P$ satisfies (Err).

**(ii)** At every $q\ge2$ and $\beta>0$,

$$
 B_\beta(C_q)=L_\beta(C_q)=(4+\beta)\log q .
 \tag{2}
$$

**(iii)** At $q=2$ there are arbitrarily small $\beta>0$ with $B_\beta(C_2)\ge4\log 2$.

Under these conditions, for every integer $p\ge2$ and every integral $Y\equiv C_q\bmod p$,

$$
 P(Y)=a_q,\qquad B_\beta(Y)\ge (4+\beta)\log q\quad(\beta>0).
 \tag{3}
$$

In particular (2) holds with arbitrary signs on the marked cells and zeros elsewhere. **Unconditionally**, (2) holds for $\beta\ge4\sqrt2$. In that range the lower bound on $B_\beta$ holds for any rational array nonzero on every marked cell, even with arbitrary additional entries.

The second result replaces the subspaces by a question about one list of integers. Call $v$ a relation for $a$ if $v$ is integral and $\langle a,v\rangle=0$. A row isolating $i\in\mathcal I_Q$ has $v_i=1$ and $v_j=0$ at the other marked cells. A coordinate line varies one index and fixes the other three.

**Theorem 2 (isolating a single cell).** Set $Q=2^h$. For each fixed $\sigma>0$ consider all nonzero integral $a$ on this square with

$$
 \log\|a\|_2\le h^2,\qquad d=a_Q-P(a)\ge\sigma h.
 \tag{4}
$$

If (Err) holds, put $r=\exp(-d/(4+w))$. For every sufficiently large $h$, all but an $O(h^2r)$ fraction of the marked cells individually admit a relation for $a$ isolating that cell, with

$$
 v_j\in\{0,1,-1\},\qquad
 |\operatorname{supp}v|=O(Q^2r),\qquad
 \sum_{j\in\ell}v_j=0\quad\text{on every coordinate line }\ell .
 \tag{5}
$$

The bounds are uniform in $a$. Conversely if (Err) fails, there exist $\sigma,c>0$ such that **at every sufficiently large $h$** some $a$ in (4) satisfies

$$
 \langle a,v\rangle=0,\quad v\in\mathbb Z^{Q^4},\quad
 \|v\|_{\max}\le e^{ch^2}
 \quad\Longrightarrow\quad \langle C_Q,v\rangle=0 .
 \tag{6}
$$

Consequently, to prove (Err) it suffices to show that for each $\sigma>0$ and arbitrarily large $h$, every eligible $a$ admits some relation with entries in $\{0,\pm1\}$ and nonzero crossing sum. Different tensors may use different rows. The positive and negative entries in (5) give disjoint subsets with equal sums of the listed integers and equal counts on every proper projection, with multiplicity. Exactly one of their cells belongs to the crossing.

### 1.2. Distinction from earlier results

Eto [1, Theorems 7.8, 7.11, 8.13 and Corollary 8.14] treats exact crossing values, lifts modulo two for modular flats, and the equivalence of (Err) for an individual homogeneous flat with existence of a modular minorant. The preceding paper [2, Theorem A] characterized (Err) by the zero-charge limit and by tests in dimension at most three. In particular it gave the lower bound $4\log 2$ on $B_\beta(C_2)$ under (Err). The primitive line leaves a gap of $\beta\log 2$ above that lower bound.

Here we determine the full additional term. The unconditional large-charge theorem uses a physical comparison at a new placement, independently of modularity. For small charges the main change is to measure an error relative to the norm of the crossing. This allows the absolute error in lattice rounding to grow exponentially. The same comparison controls the entire real line of multiples of an integer vector modulo the lattice. Fourier inversion using only **unmarked** coordinates then gives Theorem 2. The failure direction keeps both precisions of the earlier grid construction. Section 6 also gives a test by orthogonal decompositions.

We use the flat laws of [1], the lattice formalism and translated grid of [2, §§2–3, 7.1], and the Hermitian tensor theorem of Chen and Yuan [3]. The unconditional bound in Section 3 uses only the one-space flag calculation of Section 2. The grid in Section 4 needs only the flat laws. Section 5 combines the grid with the tensor theorem to finish Theorem 1. Readers interested only in the integer relations can go directly from the flat laws in Section 2.1 to Sections 4 and 7. Neither main result assumes a minimality property of $P$.

## 2. Physical values and rational subspaces

### 2.1. Conventions

Write $w(y)$ for half the perimeter of the convex hull of a finite placement $y$, counting a segment twice. This equals the integral of the support function of the hull against half the angular measure on the unit circle, so widths add under Minkowski addition. We use the following flat laws [1, §§2–3 and Appendix A].

* Grouping registers at one site and applying rational linear maps locally cannot increase $P$. Invertible local maps and nonzero scalar changes preserve it. Products add values, including when we group registers at the same sites. We use $P(0)=-\infty$ in upper bounds.
* A label of size $m$ shared at a list of sites costs $w(y)\log m$. Two sites give a wire. Moving a leg of dimension $m$ costs at most the distance times $\log m$, by supplying a wire. Preparing at the center and sending four legs proves the cap $a_q$.
* The value is translation invariant, positively homogeneous and jointly convex in the positions, hence subadditive in them. An ordinary sum of $s$ tensors costs at most the maximum value plus $w(y)\log s$, by subadditivity of $\exp(P/w(y))$ at positive width. At zero width all nonzero values are zero.

All tensor coordinates are ordered, with the standard integral lattice. Powers group the copies of each leg at its original position. All subspaces below are rational.

### 2.2. Two flags

In a subspace $F$ give $U\subseteq F$ the lattice $U\cap\mathbb Z^D$ in the ambient word coordinates, and write $\mathfrak h(U)$ for its log covolume in the Euclidean metric. The raw flag on $F$ is

$$
 b_{\le t}=\bigcap_{s>t}\operatorname{span}_{\mathbb Q}
                 \{z\in F:P(z)\le s\}.
$$

It has finitely many levels. One can choose an adapted basis of integral generators with prices within any positive slack above their levels. For this, at each jump take a sufficiently close higher cutoff giving the same span, extend the previous basis from the generating set, and clear denominators. For $U\subseteq F$ let $d_b(U)$ be the sum of the levels, counted with multiplicity, on the **restricted** flag. Put $a_\beta(U)=d_b(U)+\beta\mathfrak h(U)$, with both summands zero on the zero space. We use the canonical level

$$
 m_{\beta,F}(x)=
 \max_{\substack{H\subseteq F\\x\notin H}}
 \min_{H\subsetneq W\subseteq F}
 \frac{a_\beta(W)-a_\beta(H)}{\dim W-\dim H},\qquad 0\ne x\in F.
 \tag{7}
$$

The raw flag is formed inside $F$ before restricting it. We use (7) also for a specified formal flag in place of the physical raw flag.

For clarity, the canonical sublevel at $t$ is the largest minimizer of $a_\beta(U)-t\dim U$. Indeed $a_\beta$ is submodular. For the trace, write it as a multiple of dimension minus a positive linear combination of dimensions of intersections with the steps. For the lattice, project off the intersection and use the volume of a concatenated basis, which can only drop on saturation. Minima exist by discreteness of the primitive integral exterior vectors of bounded norm, since the flag has bounded levels. Minimizers are closed under sum and intersection. Comparing the two minima at distinct parameters by submodularity gives nesting, with any earlier minimizer contained in any later one. On any compact parameter interval only finitely many spaces need be considered. Thus at the first level $c$ containing $x$, the preceding minimizer still minimizes at $c$ and misses $x$. The largest minimizer $J$ at $c$ satisfies

$$
 a_\beta(J)-a_\beta(I)\le c(\dim J-\dim I)\qquad(I\subseteq J).
 \tag{8}
$$

Using $W=H+J$ and $I=H\cap J$ gives the upper bound in (7), and the preceding minimizer gives the lower bound. In particular, if every final increment to a whole space has mean at most $c$, its top level is at most $c$.

We record three rules used below, with their hypotheses.

1. A map carrying lattice to lattice, of operator norm at most $M>0$, that raises raw levels by at most $b_0$ raises canonical levels on nonzero images by at most $b_0+\beta\log M$. Pull back a target subspace missing the image, and extend that preimage in (7). On the new quotient the induced map is an isomorphism onto its image with the quotient norms, of norm at most $M$. The source projected lattice maps into the target projected lattice. The log volume increment therefore increases by at most $\log M$ per dimension. The bound on raw trace follows from the induced quotient flags.
2. For the **formal sum flag** on a tensor product, the canonical flag is the sum of the canonical flags. We use [3, Corollary 7.3] as in [2, §2.1]. Equip $\mathbb Q$ with its usual places and an additional place of mass one with the trivial absolute value. At that place the norm of a nonzero vector of raw level $b(x)$ is $\exp(b(x)/\beta)$. This is a weighted maximum norm in an adapted basis. The product formula is unchanged, the curve is proper and the norms differ from standard ones at only finitely many places. The ordinary finite norms come from the primitive lattice and the real norm is Euclidean. The negative degree times $\beta$ on each subspace is exactly $a_\beta$. The increasing canonical levels are the negative slopes times $\beta$. At the extra place the tensor norm gives the formal sum flag, as seen by dual coordinates in adapted bases. Product lattices are primitive by extending saturated bases. This invokes the exact Hermitian tensor theorem only for formal flags.
3. For the physical flag, adjoining an integral vector $z$ outside $H$ increases the trace by at most $P(z)$ and the log covolume by at most $\log\operatorname{dist}(z,H)$. Project off $H$ and allow saturation. When using (7) one may start from any excluded $H$ and take the first missing vector in a specified spanning list.

### 2.3. Regrouping and a finite bound

Write $E_X$ for the coordinate space and $S_j(E)$ for the invariant subspace in $j$ ordered copies under simultaneous slot permutations. It has the induced metric and primitive lattice. Set

$$
 L_\beta(X)=\limsup_{j\to\infty}j^{-1}
       m_{\beta,S_j(E_X)}(X^{\otimes j}),\qquad
 B_\beta(X)=\inf_{k\ge1}k^{-1} L_\beta(X^{\otimes k}).
 \tag{9}
$$

In the last formula a $k$-slot block is a new letter. The primitive line, using rule 1 for inclusion, gives

$$
 B_\beta(X)\le L_\beta(X)\le
        P(X)+\beta\log\|X_{\rm prim}\|_2 ,
 \tag{10}
$$

where $X_{\rm prim}$ is a primitive integral representative. We need only the following finite comparison. If $X^{\otimes m}\in F$, $f=\dim F$, then

$$
 m B_\beta(X)\le m_{\beta,F}(X^{\otimes m})+
              w(y)\log f+\beta(f-1)\log 4 .
 \tag{11}
$$

We use a coarser dimension penalty than [2, (8)] because we will apply (11) only at $f\le3$. To prove it let $\Pi_j$ average over permutations on $F^{\otimes j}$. Multiplication by

$$
 M_{j,f}=\operatorname{lcm}(1,\ldots,j)^{f-1}
$$

makes it integral. In a lattice basis the denominators are multinomial coefficients. At a prime power $p^l\le j$ the factorial floor difference is at most $f-1$. Also $\operatorname{lcm}(1,\ldots,j)\le4^j$. Indeed its ratio to the corresponding lcm at $\lceil j/2\rceil$ divides the central binomial coefficient, bounded by $2^j$ for even $j$ and $2^{j-1}$ for odd $j>1$. Induct on $j$.

Give the source the formal sum flag. Its symmetrized generator words have at most $f^j$ distinct summands, so passage to the physical flag in the symmetric ambient space costs at most $jw(y)\log f$ after letting the generator slack go to zero. Apply rules 1 and 2 to $M_{j,f}\Pi_j$, whose operator norm is at most $M_{j,f}$. It fixes the marked power up to a scalar. Divide by $j$ and use (9). This proves (11).

## 3. An unconditional comparison by copying letters

Consider any placement $y=(y_i)$ of positive width $w_0$. Let $K$ be a finite list of displacement vectors containing zero and of width $v>0$. At each leg $i$ copy its basis letter at all positions $y_i+z$ for $z\in K$, with separate registers even at coincidences. Denote this linear operation by $T\mapsto T[K]$. Assume some point $o$ belongs to every $y_i+K$.

**Proposition 3.** For every nonzero rational tensor $T$ in this format,

$$
 B_{2v}(T)\ \ge\ P(T[K]).
 \tag{12}
$$

The left side uses the original sites. At $o$ the tensor on the right has a record of the entire cell. Consequently any subset of the occupied cells can be selected there and assigned arbitrary rational coefficients. This operation is used only at the final placement.

### 3.1. The path to the common site

Write $P_t(Z)=P(Z[tK])$ for $0\le t\le1$. At zero the extra copies can be created and erased locally. Put $W=w_0+v$. The width along the path is $w_0+tv$, by Minkowski addition. Convexity and subadditivity in the positions give

$$
 \begin{aligned}
 P_t(Z)&\le (1-t)P_0(Z)+tP_1(Z)\le P_1(Z),\\
 P_t(Z)&\ge P_1(Z)-(1-t)v\log|\operatorname{supp} Z| .
 \end{aligned}
 \tag{13}
$$

For the first line delete all records except those at zero displacement to see $P_0\le P_1$. For the second, split the positions $y_i+z$ into $y_i+tz$ and $(1-t)z$. In the latter placement, each displacement has a complete cell record. Grouping gives a single shared label indexed by the support, with its coefficients absorbed at one record.

### 3.2. Which directions can lower the cost?

Fix any grouping $k$ in (9) and take $n$ grouped slots. Let $F=S_n(E_{T^{\otimes k}})$ have dimension $f$, so $\log f=O_k(\log(n+1))$. Its lattice basis consists of indicators $e_\omega$ of disjoint simultaneous permutation orbits of cells. Put $X=T^{\otimes kn}$, $c=m_{2v,F}(X)$ and let $J$ be the canonical sublevel at $c$. Use all orbits $\omega$ that occur with a nonzero coefficient in **some** element of $J$. Write

$$
 Q_\omega=P_1(e_\omega),\qquad h_\omega=\log|\omega|.
$$

For every such orbit there is $Z\in J$ with that coefficient nonzero and

$$
 P_0(Z)\le c-vh_\omega+w_0\log f+1 .
 \tag{14}
$$

Indeed the coefficient functional is integral on the lattice of $J$ and has dual norm at most $|\omega|^{-1/2}$. Its kernel in $J$ therefore gives a final log volume increment at least $h_\omega/2$. The raw trace increment is the least restricted raw level detected by this functional. Apply (8). A vector there is a sum of at most $f$ ambient generators at that level with slack at most one. This proves (14) even if those generators are outside $J$.

At $t=1$, reading cells at $o$ and summing over the disjoint orbits gives, for every nonzero $Z\in J$,

$$
 \max_{\omega\text{ in }Z}Q_\omega
 \le P_1(Z)
 \le \max_{\omega\text{ in }Z}Q_\omega+W\log f.
 \tag{15}
$$

We now control the support cost in (13) without assuming a gap between consecutive orbit prices. Take a subsequence realizing $\liminf c/n$. The finite sets of pairs $(Q_\omega/n,h_\omega/n)$ lie in a fixed compact rectangle by gathering and the word count. After passing to a further subsequence they converge in Hausdorff distance to a nonempty compact set. This compactness follows, for instance, by fixing successively the occupied boxes in finite grids of mesh tending to zero and taking a diagonal subsequence.

Let $A$ be the largest first coordinate of the limit, and $H$ the largest second coordinate among points with first coordinate $A$. Choose orbits converging to $(A,H)$ and take $Z=Z_n$ from (14) for those orbits. In particular $A\ge kP_1(T)$ by (15) on $X$. Given $\epsilon>0$, choose $\delta>0$ so small that for large $n$,

$$
 Q_\omega/n\ge A-\delta\quad\Longrightarrow\quad
 h_\omega/n\le H+\epsilon.
$$

Otherwise a limit point with first coordinate $A$ and second coordinate at least $H+\epsilon$ would exist. Split $Z=Z_++Z_-$ at this threshold with equality assigned to $Z_+$. Neither piece needs to belong to $J$. The chosen orbit remains in $Z_+$, whose support has size at most $f\exp(n(H+\epsilon))$. For fixed $0<u<1$ with $uv(H+\epsilon)<\delta/2$, (13) and the argument of (15) give

$$
 \begin{aligned}
 P_{1-u}(Z_+)/n&\ge A-uv(H+\epsilon)-o(1),\\
 P_{1-u}(Z_-)/n&\le A-\delta+o(1).
 \end{aligned}
$$

Apply ordinary addition to $Z_+=Z-Z_-$. The separation gives $P_{1-u}(Z)\ge P_{1-u}(Z_+)-W\log2$ for large $n$. On the other hand (13) bounds $P_{1-u}(Z)$ above by $uP_0(Z)+(1-u)P_1(Z)$, and $P_1(Z)/n\le A+o(1)$. Thus $\liminf P_0(Z)/n\ge A-v(H+\epsilon)$. By (14),

$$
 \liminf c/n\ \ge\ A-v\epsilon .
$$

First send $\epsilon$ to zero with $k$ fixed. Then (9) gives (12). The order of these limits allows orbit prices to become arbitrarily close.

### 3.3. Consequences at the square

For $\beta\ge2w$ choose $K$ containing zero, the four reflected sites $-y_i$, and the four points $-(\beta/(2w))y_i$. Its width is $v=\beta/2$ and all four copies meet at zero. Select the $q^2$ marked cells there with coefficient one. Each of the two independent labels on the resulting crossing has hull equal to a diameter segment plus $\operatorname{conv}K$, hence width $2+v$. Proposition 3 gives the lower bound $(4+\beta)\log q$ whenever all marked cells are nonzero. On $C_q$ and its sign variants, (10) and the physical cap give equality for both costs.

For completeness, at $0<\beta\le2w$ the same inputs satisfy

$$
 B_\beta(T)\ \ge\ \frac{\beta}{2w}(4+2w)\log q .
 \tag{16}
$$

Indeed $a_\beta$ is the convex combination of $a_{2w}$ and $d_b$ with weights $\beta/(2w)$ and $1-\beta/(2w)$. Every trace increment is nonnegative. Apply (7) and then (9). Estimate (16) loses the constant physical term as $\beta$ tends to zero. The rest of the paper identifies the arithmetic property that recovers it.

## 4. A relative error estimate

Write $H_2(x)=-x\log x-(1-x)\log(1-x)$, with $0\log0=0$. We use $H$ for entropy on longer lists. A cell is a decomposition

$$
 C_q=Z+D+E,\qquad Z\in p\mathbb Z^{q^4},\quad p\in\mathbb Z,\quad p\ge2,\qquad
 0\ne D\in\mathbb Q^{q^4}.
 \tag{17}
$$

**Proposition 4.** Under (Err), if $E=0$ then $P(D)=a_q$. Otherwise for $0<\theta\le1$,

$$
 \begin{aligned}
 &\max_{0\le x\le\theta}
 \big\{H_2(x)+(1-x)\log|E|_q+x\log|D|_q\big\}<0\\
 &\hspace{20mm}\Longrightarrow\quad
 a_q-P(D)\le w H_2(\theta)/\theta .
 \end{aligned}
 \tag{18}
$$

The converse already holds with $p=2$. In particular every input in (1) satisfies, under (Err),

$$
 a_q-P(D)\le w\log\frac{e(6+K_+)}4,\qquad K_+=\max(K,0).
 \tag{19}
$$

In [2, (13)] the two norms in the test are operator norms. Here each is a Frobenius norm divided by $q$, which is at most the ordinary operator norm of the $q^2$ by $q^2$ cell. The gain matters when the residual is concentrated in few singular directions.

### 4.1. Random changes on a translated grid

View a cell as a matrix from the left and bottom labels to the right and top labels, so $C_q$ is the identity. At each occurrence independently conjugate by $U\otimes V$ for two independent uniform signed permutation matrices of size $q$. Use the same change for all letters at one occurrence, writing $\widehat T$ for a changed letter. It fixes $C_q$, preserves divisibility and is a product of invertible local maps. For any two real letters,

$$
 \mathbb E(\widehat T^{\mathsf T}\widehat S)
       =q^{-2}\langle T,S\rangle I .
 \tag{20}
$$

The signs kill off-diagonal entries in the conjugate of $T^{\mathsf T}S$. The permutations are transitive on diagonal positions.

Use the grid of [1, Appendix D] and [2, §3.2]. Place $g^2$ translated cells with centers $(2i-g-1,2j-g-1)$ for $1\le i,j\le g$. Contract neighboring registers by equality at their common position. Use $N$ parallel repetitions with the boundary registers grouped at each position, and put $n=g^2N$. There are $g$ input letters on each of the left and bottom edges in one repetition. For a fixed word $T_1,\ldots,T_n$ let $V_T$ denote the resulting random boundary array. Then

$$
 \mathbb E\|V_T\|_2^2=q^{2gN}\prod_{i=1}^n |T_i|_q^2 .
 \tag{21}
$$

In a topological ordering the running map starts at the identity on $q^{2gN}$ inputs. Each next gate acts on two frontier registers with identity on the remaining registers, up to permutations. Conditional expectation multiplies the squared norm by the factor in (20). Thus (21) does not require any independence between different words.

### 4.2. Two truncations

Suppose there is a strict violation of (18), or of the exact conclusion. Write $\Delta=a_q-P(D)$. By continuity we may take $0<\theta<1$ with $\theta\Delta>wH_2(\theta)$ and the strict norm condition if needed. In the exact case choose $\theta$ close to one.

In the integral expansion using $Z,C_q-Z$, retain the sum $Y$ with fewer than $\tau=\lceil\delta n\rceil$ explicit letters $Z$, for small fixed $\delta>0$. The full output $S$ consists of straight wires and

$$
 S=Y+p^\tau W,\qquad Y,W\text{ integral},\qquad \|S\|_2=q^{gN}.
 \tag{22}
$$

Expand the remaining letters as $D+E$. Write $Y=A+R$, where $A$ uses at least $\theta n$ occurrences of $D$. At overall fractions $z,x,1-z-x$ of $Z,D,E$, (21), Cauchy–Schwarz on each word and the triangle inequality bound the log expected norm of that count sum, divided by $n$, by

$$
 \frac{\log q}{g}+H(z,x,1-z-x)
       +z\log|Z|_q+x\log|D|_q+(1-z-x)\log|E|_q .
 \tag{23}
$$

Omit absent letters and terms with zero count. When $E\ne0$, for $x\le\theta$ the expression without the first term is uniformly negative at $z=0$. This persists for sufficiently small $\delta$ and $z\le\delta$. When $E=0$ take $\delta<1-\theta$ so $R=0$. There are at most $(n+1)^2$ overall count pairs. For sufficiently large $g,N$ some realization gives, with a fixed $\xi>0$,

$$
 \|Y-A\|_2,\quad\|W+p^{-\tau}A\|_2\le e^{-\xi n}.
 \tag{24}
$$

For the second estimate use $p^{-\tau}(S-R)$ and choose $(\log q)/g<\delta\log p/2$. The norm and least positive common denominator of $A$ are bounded by $\exp(K_0 n)$ for a constant depending on the fixed cell data. Indeed all changed letters have a common denominator, and there are at most $3^n$ products with operator norms bounded exponentially in $n$.

For **every** realization, the price of $A$ at the original boundary is at most $n(a_q-\lambda)$ for some fixed $\lambda>0$, for all sufficiently large dyadic $g$ and all sufficiently large $N$ independently. Here are the details ensuring uniformity. At a single location sum the words over its $N$ slots with prescribed counts. Different changes at these slots are one product of local maps applied to the ordinary count sum. Thus at fractions $z,x,1-z-x$ this costs per slot at most

$$
 a_q-x\Delta+w H(z,x,1-z-x).
 \tag{25}
$$

The same main bound holds for a patch at its overall counts by product, contraction and concavity. Combining four children into a patch of side $l=2^j$ uses at most $(l^2 N+1)^8$ child count choices for any parent count. The boundary has width at most $4l$. Including the final sum over admissible count pairs at the root, the extra price per occurrence is at most

$$
 \sum_{j\ge1}\frac{40\log(4^jN+1)}{2^jN}
           =O(\log(N+1)/N).
 \tag{26}
$$

At $z=0$ and $x\ge\theta$ the saving in (25) is strict uniformly, since $H_2(x)/x$ decreases. Reduce $\delta$ initially to preserve it. The estimate follows from (26). This is the patch argument of [2, §7.1] with slotwise changes. The sums need not be symmetric tensors.

### 4.3. Returning to the square

Move the registers on each side to the corresponding vertex at radius $bg$ for fixed $b>1$, group and rescale to radius one. Each of the $4g$ registers of dimension $q^N$ travels at most $(b-1)g+g/(2(b-1))$. Now $S=C_{q^{gN}}$ after consistent reindexing at opposite ends. The saving gives

$$
 P(A)\le 4gN\log q-\frac{gN}{b}
                   \left(\lambda-\frac{2\log q}{b-1}\right).
 \tag{27}
$$

Fix $b$ making the parenthesis positive. None of the array norms changes.

For any modulus put $m=p^\tau$ and $u=m\bmod2\in\{0,1\}$. The half crossing has the approximation

$$
 \frac S2=\frac{m-u}{2}W+\frac{1-u/m}{2}A
              +\frac{(Y-A)+u(W+A/m)}2 .
 \tag{28}
$$

The first term is integral. The second is a nonzero multiple of $A$ since $Y$ is integral and nonzero modulo $p$, and (24) holds. The last term is exponentially small by (24). Fix a sufficiently large dyadic $g$ with $\xi g>6\log q$, then let $N$ tend to infinity. The magnitude of the middle term is at most a fixed power of $q^{gN}$. This contradicts (Err) by (27). The second small residual in (24) is what permits odd moduli.

For (1) double the approximation in (17), using $p=2$. The relative error is at most $2q^{-5}$ and the relative norm of the doubled cheap term at most $2q^{1+K_+}$. Put $S_0=6+K_+$ and $\theta_0=(5-2\log2/\log q)/S_0$. Using $H_2\le\log2$, (18) applies for $\theta<\theta_0$. Let $\theta$ increase to $\theta_0$. This already proves the converse. For $q\ge4$ use $\theta_0\ge4/S_0$ and $H_2(t)/t\le\log(e/t)$. At $q=2$ the trivial loss cap $4\log 2$ suffices. At $q=3$ and $S_0\ge7$ use $\sqrt2\log3<\log(7e/4)$. Otherwise at $q=3$, $\theta_0>1/2$ and $2\log2<\log(6e/4)$. This gives (19).

### 4.4. Both precisions at every large size

We isolate the failure statement for later use. If (Err) fails, there is **one fixed cell** with $p=2$ violating Proposition 4. Indeed the last paragraph would give (19) from the absence of such cells. We may keep this cell fixed in the construction even though (Err) now fails.

Write $s=\log_2 q$. Fix a large integer $N_0$. For each sufficiently large $h$, take the largest power of two $g\le h/(sN_0)$ and set $N=\lceil h/(sg)\rceil$. Then

$$
 N_0\le N\le2N_0+1,\quad h\le sgN<h+sg,\qquad
 \frac{h^2}{2s^2N_0}<n\le\frac{(1+1/N_0)h^2}{s^2N_0}.
$$

At all four ends restrict to the first $Q=2^h$ labels. Keep the names of the arrays, so that $S=C_Q$. The cost cannot increase. The cap decreases by less than $4sg\log 2$, absorbed by (27) for $N_0$ sufficiently large. Coordinate restriction preserves (22), (24) and the height upper bounds. In particular $Y$ is nonzero and hence so is $A$. Enlarge $N_0$ initially so that clearing the denominator of $A$ gives an integral $a=(\operatorname{den}A)A$ of norm at most $\exp(h^2)$. This follows from $2K_0 n\le h^2$. For some fixed $\sigma,\gamma>0$ we obtain, for all large $h$,

$$
 \begin{aligned}
 C_Q&=Y+mW,\qquad m=2^\tau\ge e^{\gamma h^2},\\
 P(a)&=P(A)\le a_Q-\sigma h,\qquad
 \|Y-A\|_2,\ \|W+A/m\|_2\le e^{-\gamma h^2}.
 \end{aligned}
 \tag{29}
$$

No uniformity of these constants over different failures is claimed.

## 5. The full height term

### 5.1. Rounding with a relative target

The lattice argument below makes explicit the change needed in [2, §3.4]. The permitted absolute error can grow.

**Lemma 5.** Let $X\ne0$ be rational at width $w_0>0$. If $B_\beta(X)<p_0+\beta b$ for real $p_0,b$, there are $\eta>0$ and a fixed positive integer $l$ such that for all sufficiently large multiples $M$ of $l$ and all rational $\lambda$,

$$
 \begin{aligned}
 \lambda X^{\otimes M}&=Z+D+E,\qquad Z\text{ integral},\\
 P(D)&\le M(p_0-\eta),\qquad
 \|D\|_2\le e^{O(M)},\qquad \|E\|_2\le e^{M(b-\eta)} .
 \end{aligned}
 \tag{30}
$$

The constants are independent of $\lambda$.

**Proof.** By (9) choose first a grouping and then a sufficiently large symmetric degree in that grouping. This gives $F\ni X^{\otimes l}$, $f=\dim F$ and $c=m_{\beta,F}(X^{\otimes l})$ satisfying

$$
 c+(w_0+2\beta)\log f<l(p_0+\beta b).
 \tag{31}
$$

Indeed at each fixed grouping the dimension grows polynomially with the symmetric degree. In this argument we need a sharper bound on the symmetrizer than (11) since $f$ is variable. On $n$ slots we can use the multiplier

$$
 D_{n,f}=\prod_{i=1}^{f-1}\operatorname{lcm}
              (1,\ldots,\lfloor n/i\rfloor),\qquad
 \log D_{n,f}\le2n\log f ,
$$

with empty lcm equal to one. In the factorial formula the contribution at a prime power $p^j$ is at most $\min(f-1,\lfloor n/p^j\rfloor)$, exactly the number of factors contributing that prime power. The log bound follows by summing $(\log4)/i\le2\log(1+1/i)$. This is the integral symmetrization bound of [2, §2.2].

Let $U$ be the canonical sublevel through $X^{\otimes l}$ at $c$. Choose

$$
 c+2\beta\log f-\beta l b < T < lp_0-w_0\log f .
$$

In $S_n(F)$ use the restriction of the formal $n$-fold raw sum flag. Write $J=S_n(U)$, let $H$ be the formal sublevel at $nT$, and set $I=J\cap H$. All these spaces are in $M=l\cdot n$ slots. On $U$ with the restricted raw flag the top canonical level is at most $c$ by (8). By the product rule and the integral symmetrizer, the top canonical level on $J$ with the restricted formal flag is at most $n(c+2\beta\log f)$. Indeed symmetrization maps onto $J$ with no formal level increase. Restricting the formal product to $U^{\otimes n}$ agrees with taking the product of restrictions, by a basis adapted to the flag and $U$.

For every $I\subseteq W\subsetneq J$ the raw quotient levels are greater than $nT$. Subtracting them from the final increment bound gives

$$
 \frac{\mathfrak h(J)-\mathfrak h(W)}{\dim J-\dim W}
 \le n(c+2\beta\log f-T)/\beta
 \le M(b-2\eta)
 \tag{32}
$$

for a sufficiently small fixed $\eta>0$.

The lattice of $J$ projected off $I$ has a basis of lengths at most $r e^{M(b-2\eta)}$, where $r=\dim J$. To see this, choose a shortest nonzero vector in the projected lattice, then iterate in its orthogonal quotient. The vectors are primitive at each step. At every step (32) on the current preimage bounds the log covolume per remaining dimension. Minkowski's theorem applied to a cube gives lengths at most $\sqrt r\,e^{M(b-2\eta)}$ in the successive orthogonal quotients. Reduce the lifts against preceding basis vectors in reverse order, keeping each earlier orthogonal coefficient within half a unit. This gives the asserted lengths. A zero quotient requires no rounding.

Round the projection of $\lambda X^{\otimes M}$ in this basis and lift the rounded point to the lattice of $J$. The remainder is in $I$ up to a rational error of norm at most $r^2 e^{M(b-2\eta)}/2$. All orthogonal projections here use rational Euclidean data. As $r$ grows polynomially in $n$, this gives the error in (30).

To bound the other term, take integral price generators forming an adapted basis of $F$, with small fixed slack $\zeta>0$. The subspace $H$ has a basis of integral sums of distinct words of given counts in these generators. Each sum has norm at most $(f\max_i\|x_i\|_2)^n$ for the fixed generators $x_i$. Its price is at most $n(T+\zeta+w_0\log f)$. Reduce the remaining vector in $I$ modulo this basis of the **larger** space $H$, transferring integral parts to $Z$. There are at most $\binom{n+f-1}{n}$ basis vectors. Ordinary summation now gives the price bound in (30) after choosing $\zeta,\eta$ small, and the norm bound is independent of the initial scalar. $\square$

### 5.2. Proof of Theorem 1

Assume (Err) and $Y\equiv C_q\bmod p$. The exact case of Proposition 4 gives $P(Y)=a_q$. Suppose that $B_\beta(Y)<a_q+\beta\log q$. Use Lemma 5 with $p_0=a_q$, $b=\log q$ and $\lambda=1/p$. Then

$$
 Y^{\otimes M}-pZ=pD+pE\equiv C_{q^M}\pmod p ,
 \qquad |pE|_{q^M}\le p e^{-\eta M}.
$$

The congruence refers to the integral sum on the left. Its norm is at least $q^M$ because every marked entry is nonzero, so $D\ne0$ eventually. With $|pD|_{q^M}\le e^{O(M)}$, a sufficiently small fixed positive $\theta$ satisfies the strict test (18) at alphabet $q^M$ for all large $M$ with nonzero error. Thus the loss is bounded, contradicting the linear loss in (30). Zero error gives the same contradiction. This proves (3). Use (10) for equality on the unsigned crossing and on all sign choices by taking $p=2$. In particular (ii) implies (iii).

For the reverse implication suppose (Err) fails. Use (29) and take $F=\operatorname{span}_{\mathbb Q}(a,Y,W)$ of dimension at most three, containing $C_Q=C_2^{\otimes h}$. At any excluded subspace insert the first missing vector in this list. For $a$ the log projected length is at most $h^2$. In either later case the subspace contains $A$, so the log projected length is at most $-\gamma h^2$. Prices on later insertions are at most $a_Q$. Thus

$$
 m_{\beta,F}(C_Q)\le a_Q-
         \min\{\sigma h-\beta h^2,\ \beta\gamma h^2\}.
$$

For every sufficiently small $\beta>0$ take $h=\lfloor\sigma/(2\beta)\rfloor$. The saving divided by $h$ stays bounded below by a positive constant, while the penalty in (11) divided by $h$ tends to zero. Hence $\limsup_{\beta\downarrow0}B_\beta(C_2)<4\log2$. This contradicts (iii) and completes the theorem.

## 6. An equivalent test by orthogonal decompositions

The relative scale in (18) allows a direct argument on ordinary powers. It gives a test with no lattice flags in its statement.

**Proposition 6.** Under (Err), let $Y$ be integral with $Y\equiv C_q\bmod p$, $p\ge2$, and write $Y=\sum_{i=1}^m T_i$ for pairwise orthogonal nonzero rational arrays. For every $0\le t\le1$,

$$
 \sum_i \exp\left(\frac{(1-t)(P(T_i)-a_q)}w\right)
                     |T_i|_q^{2t}\ \ge\ 1.
 \tag{33}
$$

Conversely it suffices to test one or two terms with $p=2$, $q=2^h$ and $t=h^{-3/2}$ at an unbounded sequence of integers $h$. In the two-term test the second price can even be replaced by $a_q$.

**Proof.** Put $s_i=\exp((P(T_i)-a_q)/w)$ and $z_i=|T_i|_q^2$. We claim there is a probability vector $b$ with both

$$
 A(b)=H(b)+\sum_i b_i\log s_i\ge0,\qquad
 B(b)=H(b)+\sum_i b_i\log z_i\ge0 .
$$

Otherwise by compactness $\min(A(b),B(b))\le-2\delta$ everywhere for some $\delta>0$. Expand $Y^{\otimes n}$. Put in $D$ the types with $A(b)\le-\delta$, and in $E$ the remaining types. There are at most $(n+1)^m$ types. At frequency $b$ the number of words is at most $\exp(nH(b))$. Ordinary addition and product give $P(D)\le na_q-nw\delta+O(\log n)$. The distinct words are orthogonal, so the squared norm of each remaining type divided by $q^{2n}$ is at most $\exp(nB(b))$. Consequently $|E|_{q^n}\le\exp(-\delta n+O(\log n))$. Also $D\ne0$ eventually since $|Y^{\otimes n}|_{q^n}\ge1$, and $\log|D|_{q^n}\le O(n)$ by orthogonality. Apply (18) at a small fixed $\theta$, or its exact case, using the congruence of $Y^{\otimes n}$ at $q^n$. This contradicts the price loss. For the common $b$, the log sum inequality gives

$$
 \log\sum_i s_i^{1-t}z_i^t\ge(1-t)A(b)+tB(b)\ge0 .
$$

For the converse take (29) and let $T_1$ be the orthogonal projection of $Y$ on the line of $A$, $T_2=Y-T_1$. They are rational. We have $\|T_2\|_2\le e^{-\gamma h^2}$, and $T_1$ is nonzero since $\|Y\|_2\ge Q$. Also $\log\|T_1\|_2=O(h^2)$ by (29) and the bound on $a$. At $t=h^{-3/2}$ the first term in (33) is at most $\exp(-(1-t)\sigma h/w+O(\sqrt h))$. The second, if present, is at most $\exp(-2\gamma\sqrt h)$ even with its price replaced by the cap. Thus the sum tends to zero along all large $h$. $\square$

At $t=0$ inequality (33) follows from the exact price and ordinary addition. At $t=1$ it follows from the $q^2$ nonzero marked entries. The simultaneous control of costs and norms for interior $t$ is essential in the converse.

## 7. Equal sums with prescribed marked cells

We prove Theorem 2, including a version for lists. The main issue is to keep a relation from using other marked coordinates to cancel the one being tested. We sample only among the unmarked coordinates. The test at half the crossing then provides information about each marked coordinate through its distance to the integers.

### 7.1. A distance estimate on a torus

For now let $a_1,\ldots,a_s$ be integral arrays at size $Q$, at least one nonzero. Put

$$
 B=\max_j\log\max(1,\|a_j\|_2),\qquad
 p_*=\sup_{0\ne X\in\operatorname{span}_{\mathbb Q}(a_1,\ldots,a_s)}P(X).
$$

Choose $2\le q\le Q/3$. On each wire choose $q$ disjoint ordered triples of labels. On its first leg use rows $e_x^{\mathsf T}-e_y^{\mathsf T}$, on its opposite leg $e_x^{\mathsf T}-e_z^{\mathsf T}$, one for each triple $(x,y,z)$. Write $J$ for the four-leg product. On each wire the matrix of pairings of the two row lists is the identity. Thus $JC_Q=C_q$, and $\|J\|_{\rm op}=4$ since each list has orthogonal rows of norm $\sqrt2$.

The transpose sends each coordinate to the alternating signs on a box of 16 cells. These boxes are disjoint because each letter identifies its triple. On a wire, equality between the two ends can occur only for the same triple and then only at its base $x$. Thus a box over a marked cell meets the original crossing exactly once, with coefficient $+1$. All other boxes miss the crossing. Every box has zero sums on coordinate lines.

Set $b^{(j)}=Ja_j$ and write $b_l=(b^{(1)}_l,\ldots,b^{(s)}_l)$ at a cell $l$. Put

$$
 \begin{aligned}
 d'&=4\log q-p_*,& \theta&=\exp(1-d'/w),\\
 H_0&=B+\log(4s),&
 \Lambda&=\frac{H_2(\theta)+\theta H_0}{1-\theta},\qquad
 \epsilon_0=\frac{1-e^{-2\Lambda}}4 .
 \end{aligned}
 \tag{34}
$$

Assume $\theta\le1/2$ and (Err). For $t\in(\mathbb R/\mathbb Z)^s$ let $x_l=\operatorname{dist}(t\cdot b_l,\mathbb Z)$, set $I=\mathcal I_q$ and $U(t)=\sum_{l\notin I}x_l^2$. We claim

$$
 \sum_{i\in I}x_i(1-x_i)\ \le\ U(t)+\epsilon_0q^2 .
 \tag{35}
$$

Indeed $C_q/2-\sum_j t_j b^{(j)}$ is at Euclidean distance at least $q e^{-\Lambda}/2$ from the integer lattice. A strict violation can be witnessed at rational $t$ by continuity. Choose representatives of magnitude at most $1/2$, which changes the tensor by an integral vector. If the combination is zero the distance is $q/2$. Otherwise double the approximation and apply (18) to $D=2\sum_j t_j b^{(j)}$ with modulus two. We have $P(D)\le p_*$ by locality, $\log|D|_q\le H_0$, and the putative error has relative norm less than $e^{-\Lambda}$. The test is strict by (34) and monotonicity of $H_2$ up to $1/2$. Yet $wH_2(\theta)/\theta<w\log(e/\theta)=d'$. The exact case is also impossible. On $I$ the distances are $1/2-x_i$, so squaring gives (35).

For example, use $(1,2,3)$ on each wire and take the box over the two base labels. With row labels $(i,j)$ ordered as $11,12,21,22$, and column labels $(k,l)$ as $11,13,31,33$, its nonzero part is

$$
 \begin{pmatrix}
  1&-1&-1&1\\
  -1&1&1&-1\\
  -1&1&1&-1\\
  1&-1&-1&1
 \end{pmatrix}.
$$

Only the upper left position uses the same pair for its row and column. This is why the correction terms can be kept completely off the crossing.

### 7.2. Sampling away from the crossing

Choose an integer $L\ge1$. Partition the unmarked cells into groups of size $L$ with the last possibly shorter. In each group independently choose one uniform index $l$ and multiply $b_l$ by the difference of two independent fair bits. Let $W$ be the sum of the resulting integer vectors. Its characteristic function on the torus is

$$
 F(t)=\prod_G\left(\frac1{|G|}\sum_{l\in G}\cos^2(\pi t\cdot b_l)\right),
 \qquad 0\le F(t)\le e^{-4U(t)/L}.
 \tag{36}
$$

Here the product runs over groups, and the bound uses $\sin(\pi x)\ge2x$ on $[0,1/2]$. Use probability Haar measure. Conditioning on the chosen indices, the two bit sums are independent with the same law. In each component the possible readings lie in an integer interval of length at most $4q^2e^B$ by Cauchy–Schwarz. Thus by the sum of squared probabilities,

$$
 p_0=\int F=\Pr(W=0)\ge e^{-sK_0},\qquad K_0=\log(1+4q^2e^B).
$$

Let $\mathbb E_*$ denote expectation with density $F/p_0$. By (36) and concavity of $-x\log x$,

$$
 \mathbb E_* U\le\frac{L}{4p_0}\int -F\log F
             \le\frac L4\log(1/p_0).
$$

Write $\alpha_i=\mathbb E_* x_i$. Since $x(1-x)\ge x/2$ on the half interval, (35) yields

$$
 q^{-2}\sum_{i\in I}\alpha_i
       \le 2\epsilon_0+\frac{LsK_0}{2q^2}=:\delta_0.
 \tag{37}
$$

For any integers $m_i$ with $2\pi\sum_{i\in I}|m_i|\alpha_i<1$, Fourier inversion gives

$$
 \frac{\Pr(W=\sum_i m_i b_i)}{p_0}
    =\mathbb E_*\cos\left(2\pi t\cdot\sum_i m_i b_i\right)
    \ge1-2\pi\sum_i|m_i|\alpha_i>0 .
 \tag{38}
$$

The inequality is the triangle inequality for distance modulo one and $1-\cos(2\pi x)\le2\pi\,\operatorname{dist}(x,\mathbb Z)$. Subtract a realizing sample from the prescription on $I$ and apply $J^{\mathsf T}$. The row annihilates all $a_j$. By the box properties it has zero line sums, the prescribed entries at the corresponding base cells, and zero on all other marked cells. Its support size is at most

$$
 16\left(|\{i:m_i\ne0\}|+\lceil q^4/L\rceil\right).
 \tag{39}
$$

Its entries belong to $\{0,\pm1\}$ for sign prescriptions with zeros allowed. For example, within any fixed choice of triples one can discard at most a fraction $\delta_0/\nu$ of the marked base cells, for any $\nu>0$. On those retained one can prescribe any fewer than $1/(2\pi\nu)$ signs simultaneously, with a separate relation for each prescription.

### 7.3. Sizes, exceptional fraction and converse

For individual positive unit prescriptions at most a fraction $2\pi\delta_0$ can fail in the base set, by (37)–(38). Independently permute the labels of the two wires uniformly before choosing the triples. Every original marked cell has the same inclusion probability $q^2/Q^2$. If an original cell has no such relation for any choice, it fails whenever included. Taking expectations gives the same exceptional fraction globally for individual prescriptions.

Now take $Q=2^h$, $B\le h^2$, $d=4\log Q-p_*\ge\sigma h$ and $r=\exp(-d/(4+w))$. We allow

$$
 1\le s\le Q^{\,2-12/(4+w)}/100 .
$$

Choose $q=\lfloor Qr/3\rfloor$ and $L=\lceil q^2r/s\rceil$. Since $d\le4\log Q$, eventually $q\ge Qr/6$ and $q^2r\ge Q^{2-12/(4+w)}/36$. Hence $L\le2q^2r/s$. Also $d'\ge wd/(4+w)-4\log6$, so $\theta=O(r)$ and (34) gives $\epsilon_0=O(h^2r)$ using $H_2(\theta)\le\theta\log(e/\theta)$. By (37) the exceptional fraction is $O(h^2r)$. Equation (39) gives support $O(sQ^2r)$. Taking $s=1$ proves the positive assertion of Theorem 2. The list assertion uses the price bound on the **whole rational span**.

Finally suppose (Err) fails and take the single tensor $a$ in (29). Choose $0<c<\gamma$. Any row as in (6) annihilates $A$. Hence

$$
 |\langle v,Y\rangle|\le Q^2 e^{(c-\gamma)h^2}<1.
$$

This integer must vanish. Thus $m$ divides $\langle v,C_Q\rangle$, whose absolute value is at most $Q^2 e^{ch^2}<m$. This proves (6). The large modulus rules out every nonzero crossing sum, including even ones. $\square$

## 8. Scope and verification

There is a distinction between the endpoints of the charge curve. Copying needs a displacement set wide enough to give a common record. This proves the high-charge identity directly. For low charges Theorem 1 tests the exact cost by an arithmetic condition, and Theorem 2 tests that condition by finite integer equations on individual inputs. Both the power sizes and the range of input arrays remain unbounded. Even for a finite list of arrays the hypotheses involve their values in a specified flat. Fourier inversion proves existence without an efficient algorithm for finding a row.

In particular we have proved neither (Err) for every rational homogeneous plane flat nor a failure in a genuine flat. We make no inference from the large-charge equality alone to the zero-charge limit or to a general Liouville estimate.

The supplement contains four standard-library Python programs and a driver. Run `python -B verify.py` with Python 3.10 or later in the extracted directory. The checks include the lattice multipliers and projected rounding, independent signed conjugations and 4,096 component identities for (28) at even and odd moduli. For the row construction they compare exact discrete laws with Fourier inversion, check the box incidences and line sums, and compute 546 scalar examples using rational minima of squared distances on the circle. The guide distinguishes exact computations from floating-point checks. No finite test evaluates an unknown flat, proves an asymptotic assertion, or verifies the imported adelic tensor theorem.

## References

[1] Tokuhiro Eto. *The Integers We Thought We Knew: Arithmetic Tensor Geometry through the Proofs of Alpöge and OpenAI*. 2026. [arXiv:2612.39031v1](https://arxiv.org/abs/2612.39031v1). Especially Theorems 3.5, 3.9, 5.11, 7.8, 7.11, 8.13, Corollary 8.14, Theorem A.11 and Appendix D.

[2] jivatmanx (Joseph Avitia). *Three-dimensional tests and spectral minorants for the arithmetic square lemma*. rStation Mathematics 246, version 1, 2027. [Published manuscript and review](https://rstation.ai/problems/math/papers/246/v1). Especially Theorem A, Sections 2, 3 and 7.1.

[3] Huayi Chen and Yijun Yuan. *On the tensor product of semistable Hermitian adelic vector bundles over an adelic curve*. 2026. [arXiv:2611.28474v2](https://arxiv.org/abs/2611.28474v2). Definition 2.1 and Corollary 7.3.
