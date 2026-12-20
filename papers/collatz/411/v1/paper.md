# Algebraic separation for Collatz wait series with repeated blocks

## 1. A dyadic and a second point

Write $\log=\log_2$. In the coordinate $y=-x-1$ the two formal shortcut Collatz branches are $y\mapsto(y-1)/2$ and $y\mapsto3y/2$. A zero followed by $j$ ones has inverse
$$
              f_j(y)=1+2(2/3)^j y .
$$
Let $I=(1,3/2)$. For a word $w=j_1\cdots j_n$ on $\{t,t+1\}$, $t\ge5$ integral, let $I(w)=f_{j_1}\circ\cdots\circ f_{j_n}(I)$. All states at the cuts between waits lie in $I$. A dyadic entrance is an $x\in I(w)$ with reduced denominator $2^d$. Starting from an integer in this coordinate, even with freely chosen branches, reaching $x$ takes at least $d$ steps. Papers [1], [2] and [3] study the question whether $nt=O(d+1)$ uniformly.

Here we separate $x$ from a second point $Z$, allowing a polynomial relation of any fixed degree between them. A polynomial $P(X,Y)\in\mathbb Z[X,Y]$ is called primitive in $X$ here if it is nonzero and the coefficients of the powers of $X$ have gcd one in $\mathbb Q[Y]$. This excludes a common factor depending on $Y$ alone. Use total degree and logarithmic height $h$, the log of the maximum of one and the absolute coefficients. For rationals use numerator and denominator in lowest terms.

**Theorem 1.** Fix bounds on degree and on the number of distinct blocks. Let $w$ be any concatenation of $m$ blocks from that collection, each containing $b/2$ copies of each letter. There is a constant $C$ depending only on the two bounds with the following property. For every $Z\in I(w)$, every dyadic $x\in I$ of reduced denominator $2^d$ and every $P$ primitive in $X$ within the degree bound,
$$
 bt\ge C\log(2d),\quad d\ge Cbt,\quad mbt\ge Cd,\quad h(P)\le d/C
          \quad\Longrightarrow\quad |P(x,Z)|>2^{-Cd}.            \tag{1}
$$
The points need not share a prefix. For entrances we also have, with a possibly different constant,
$$
           bt\ge C\log(2m)\quad\Longrightarrow\quad
                          mbt\le C(d+bt).                          \tag{2}
$$
In (2) the constant only depends on the bound on the number of distinct blocks. In particular for $m\ge2C$ the cost $d$ is at least $mbt/(2C)$. The blocks, their length and the order of use may all vary.

Here is a comparison that allows unrestricted waits on the dyadic side. Put $x_0=x$ and $x_i=f_{j_i}^{-1}(x_{i-1})$. For fixed coprime integers $p>q\ge2$ with $q$ even let $\alpha=q/p$ and put
$$
         t_*=\frac{1-(1-\alpha)\prod_{j\ge0}(1-\alpha^{2^j})}{2q}.
$$
This is the distance in the lower bound of Dubickas [5]. A real trace is a finite sequence with $p y_i-qy_{i+1}\in\mathbb Z$. For example the signed errors in rounding $\xi(p/q)^i$ to nearest integers form such a trace.

**Theorem 2.** Fix $p,q$ as above and a degree bound. There exists $C$ depending only on these data such that for any dyadic entrance with $n\ge C$, $M=nt$ and $d\le M/100$, there is an interval of at least $\lfloor n/C\rfloor$ consecutive cuts in $[n/8,3n/4]$ on which
$$
                     |P(x_i,y_0)|>2^{-CM}                         \tag{3}
$$
for every $P$ primitive in $X$ within the degree bound and with $h(P)\le M/C$, and every real trace with $|y_j|\le t_*+M^{-C}$ through index $\lceil CM\rceil$. Both the polynomial and the entire trace may be chosen afresh at each cut.

Theorem 2 concerns a possible proof by comparison. For example, if $P(X,Y)=A(X)-B(X)Y$ is primitive in $X$, (3) prevents $B(x_i)y_0$ from being too close to $A(x_i)$ on this interval. We do not assert that an arbitrary word admits such a comparison.

**Relation to previous bounds.** Paper [1, Theorem 1] gives $d+1\gg t\min(n,t)$, enough for long waits relative to the word length. Paper [2] varies $t$ with a prescribed pattern. Paper [3] charges distinct blocks in a partition with a bounded number of pieces, and covers words of bounded linear factor complexity. In (2) there may be arbitrarily many pieces. For instance, take any two distinct balanced blocks and concatenate the encodings of all binary strings of length $s$, using block length $b$ of order $s$ with a sufficiently large constant at fixed $t$. There are at least $2^s$ factors of length $bs$.

The strongest overlap with [4] is its Lemma 4 and the reduction in Lemma 5. For two balanced block types, writing their intercepts as $B_0,B_1$, the sum is a geometric term plus $(B_1-B_0)$ times a binary series. Dividing by this one difference already gives the two-type entrance conclusion in (2) by [4], with equal intercepts handled by just the geometric term. Several independent multipliers remain for a larger collection. Clearing their denominators can cost as much as the entire log height of the grouped base. Theorem 3 below allows these multipliers directly. Theorem 4 treats polynomial relations at a second height scale and is needed for (1) and (3).

For an example of the distinction let $A=(t,t+1)$ and $B=(t+1,t)$ at fixed $t$. The two compositions have a common slope $\gamma$ and distinct intercepts. Use $A^u$ and the two words $A^iBA^{u-i-1}$ for $i=\lfloor u/3\rfloor,\lfloor 2u/3\rfloor$. The two intercept differences from the first word are the same nonzero constant times $\gamma^i$ for these two $i$. As $u\to\infty$ these differences are independent over the field $K$ of §2 for grouped base $\gamma^u$ with $m\to\infty$ and $\log m=o(u)$. Indeed a putative relation, after clearing denominators in $K$, has powers of $\gamma$ separated by gaps of order $u$ and coefficients of log size $o(u)$. Its first nonzero term dominates. Thus one rescaling does not put both differences in $K$. This illustrates the limitation of the direct two-type argument.

The sign analysis for (3) uses [6] and [4]. The integer-source estimates of [7, §3] and [8, §§3, 5] use different hypotheses. In particular divisibility obtained by cancelling the driving digits on an integer trajectory does not directly apply to $x_i$, whose exact denominator grows at every step. No result below establishes the unrestricted entrance bound or convergence of Collatz trajectories.

## 2. Linear dependence at a single place

Use $U_\infty(z)=-\log|z|$, $U_v(z)=v_v(z)\log v$ at a prime $v$, and $U_v(0)=+\infty$. For nonzero rational $z$ the sum of its positive precisions equals $h(z)$. In particular a partial sum cannot exceed the log of the larger of any common denominator and the absolute corresponding numerator.

All quantities in the next statements may vary in sequences. A lower bound $\gg T$ means at least a fixed positive multiple of $T$ eventually. Let $a=A/B$ be reduced, $0<A<B$, and put $\lambda=\log B$. We assume
$$
 \begin{gathered}
 N\to\infty,\quad \log N=o(\lambda),\quad S=\{\infty\}\cup\{v:v\text{ prime},\ v\mid A\}\text{ fixed},\\
 \tau_v=\lim U_v(a)/\lambda>0,\qquad
 \tau_J=\sum_{v\in J}\tau_v\notin\mathbb Q
          \quad(\varnothing\ne J\subsetneq S).
 \end{gathered}                                                     \tag{4}
$$
The weights sum to one. Call an integral polynomial small at this scale if its degree is $O(N)$ and its log height is $o(\lambda)$. Sums and products of a fixed number of small polynomials remain small.

**Theorem 3.** For a fixed number of small polynomials $F_i$ and rationals $c_i$ of height $h(c_i)=o(N\lambda)$ put $Y=\sum_i c_i F_i(a)$. If $U_v(Y)\gg N\lambda$ for one $v\in S$, the same holds for every $v\in S$. More precisely, the multiplication map (5) below is injective.

We shall allow a common positive denominator of log size $o(\lambda)$ in the polynomials by absorbing its reciprocal into the $c_i$. The assumption on the number of multipliers will matter even for binary series.

**The fields in the proof.** Fix any nonprincipal ultrafilter on the sequence indices. The ambient field consists of rational sequences with two sequences identified if they agree on a set in the ultrafilter. We take limits along this ultrafilter in the extended reals, and use order estimates in that sense. For example $s=o(N)$ means $s/N$ has limit zero, and $s\gg N$ means its limit is positive, possibly infinite. Every finite choice or comparison can be made on a set in the ultrafilter. To deduce the ordinary assertion it suffices to obtain the implication for every such choice on every subsequence. Indeed failure would allow passage to a subsequence on which the normalized precision at the failing place tends to zero. Its lower limit is nonnegative by the given sizes.

Let $L$ be the subfield of rationals in this sequence field of height $o(N\lambda)$. At $v\in S$ let $R_v$ be the residue field of the valuation ring
$$
      \{y:\lim U_v(y)/(N\lambda)\ge0\}
$$
modulo the ideal defined by strict inequality. The two conditions have the required closure properties by the triangle inequality, with a bounded logarithmic loss at infinity. Elements outside the ideal in this ring have inverses in the ring. The field $L$ embeds in $R_v$.

Quotient the ring of small polynomials by the ideal of polynomials of initial order $\gg N$, counting zero as having order infinity. The quotient is a domain by addition of initial orders. Let $\Omega$ be its fraction field. For a nonzero small polynomial of initial order $s$ the first term dominates in every absolute value in $S$, giving
$$
                  U_v(F(a))=s U_v(a)+o(\lambda).
$$
At infinity the tail after the first nonzero term is bounded by a geometric sum. At a finite place a nonzero coefficient has precision between zero and $o(\lambda)$. This proves that evaluation embeds $\Omega$ in each $R_v$. Write $K$ for the fractions of small polynomials of degree $o(N)$. They form a common subfield of $\Omega$ and $L$ via evaluation. Indeed no nonzero polynomial of that degree disappears, and the height bound follows by clearing $B^{\deg F}$. The two embeddings agree on $K$, giving maps
$$
       \phi_v:\Omega\otimes_K L\longrightarrow R_v,\qquad
                      f\otimes c\longmapsto f(a)c .               \tag{5}
$$
Here $f(a)$ denotes its residue. For a fraction we use the ratio of the residues.

**Dimension estimate.** Take $D$ elements $b_1,\ldots,b_D$ of $L$ independent over $K$. In the $\Omega$-span of $1\otimes b_j$, the common kernel at a nonempty set $J$ of places has dimension
$$
                         r\le(1-\tau_J)D.                           \tag{6}
$$
Suppose otherwise. Use a basis represented by a matrix $G$ of small polynomials of size $r\times D$ by clearing denominators. Permute columns so the first $r$ form a square $G_0$ with determinant $\Delta$ of order $s=o(N)$. In particular all entries of $G(a)b$ have precision $\gg N\lambda$ at each place in $J$.

Choose $H\to\infty$ with $H=o(N)$, $s+\sum h(b_j)/\lambda=o(H)$, and a fixed $\rho$ with $1-r/D<\rho<\tau_J$. Seek an integral row $U$ of degree at most $m=\lfloor\rho H\rfloor$ satisfying
$$
       \Delta U\equiv U_{1:r}\operatorname{adj}(G_0)G\pmod {z^H}.
$$
Only the last $D-r$ entries impose conditions. There are $(D-r)H$ equations in $D(m+1)$ unknowns, with a fixed proportional surplus of unknowns. All row sums in absolute value are $2^{o(\lambda)}$ by smallness. A box with log side $o(\lambda)$ gives a nonzero solution. Indeed, for row bound $M\ge2$, choose an integer side $T$ a sufficiently large fixed power of $M$. There are $(T+1)^{D(m+1)}$ inputs from zero through $T$ and at most $(2TM+1)^{(D-r)H}$ outputs. Subtract a colliding pair.

Multiply the congruence at $a$ by $b$. The discarded tail has precision at least $HU_v(a)-o(H\lambda)$, since all heights of $b_j$ are $o(H\lambda)$. Division by $\Delta(a)$ loses $o(H\lambda)$. Thus the sum of precisions of $U(a)b$ over $J$ is at least $(\tau_J-o(1))H\lambda$. Its height is at most $m\lambda+o(H\lambda)$ using one common power $B^m$ and the denominators of the $b_j$. This forces equality to zero. But $U(a)$ is a nonzero row over $K$, a contradiction.

**Multiplication.** Suppose $F\in\Omega\otimes_K L$ vanishes at precisely a nonempty proper subset $J$ of the places. Take the finitely generated field extension $E/K$ inside $L$ generated by its finitely many coefficients. Choose a transcendence basis $t_1,\ldots,t_s$ and a basis $b_1,\ldots,b_e$ over $K(t)$. After tensoring with $\Omega$ the resulting space embeds in $\Omega(t)^e$ by coordinates. Indeed the coefficient ring is the localization of $\Omega[t]$ at nonzero polynomials from $K[t]$. Here $t$ denotes formal indeterminates in this representation, even if their images in a residue field might satisfy relations.

Multiplication by $F$ has some matrix rank $r$ over $\Omega(t)$. Take $r$ independent image vectors and $e-r$ independent kernel vectors over that field, clearing denominators in the vectors and preimages. They now represent actual image and kernel elements in $\Omega\otimes_K E$ with polynomial coordinates of some bounded total degree $M$. The image vanishes at $J$, and the kernel vanishes at $S\setminus J$ because $\phi_v(F)\ne0$ there. Multiply each family by all $t^\nu$ of total degree at most $k$. Within each family these vectors stay independent over $\Omega$ by the original independence over $\Omega(t)$. Apply (6) on the $K$-independent list $b_i t^\nu$ through degree $k+M$. This gives
$$
 r\binom{k+s}s\le(1-\tau_J)e\binom{k+M+s}s,\qquad
 (e-r)\binom{k+s}s\le\tau_J e\binom{k+M+s}s .
$$
Letting $k\to\infty$ forces $r/e=1-\tau_J$, impossible. Vanishing at any one place therefore implies vanishing at all. Taking $J=S$ in (6) gives injectivity at each single place. In particular after expanding the $c_i$ in Theorem 3 on a $K$-basis, each coefficient of this basis vanishes in $\Omega$. This proves Theorem 3.

## 3. Separating powers of a rational number

Theorem 3 transfers the precision of a sum. When one variable has a large pole, we need to separate all its powers, even in the presence of rational coefficients at smaller heights.

**Theorem 4.** Use (4) and the small polynomials of §2. Let
$$
      \lambda=o(H),\qquad H=o(N\lambda),\qquad
      0\ne x\in\mathbb Q,\qquad h(x)=O(H).
$$
Assume the limits of $U_v(x)/(\tau_v H)$ exist and are not all the same. For fixed $r,l$ put
$$
             W_j=\sum_{i\le l} c_{ij} F_{ij}(a)
             \qquad (0\le j\le r),
$$
where $h(c_{ij})=o(H)$ and the $F_{ij}$ are small. If at one place $v\in S$
$$
            U_v\left(\sum_{j=0}^r x^j W_j\right)\gg N\lambda ,
$$
then **each** $U_w(W_j)\gg N\lambda$ at **every** $w\in S$. In particular a polynomial with constant coefficient 1 and positive powers of $x$ multiplied by such sums cannot vanish to this precision. Products of boundedly many such sums are permitted by expansion.

**The field assertion.** Work along any nonprincipal ultrafilter. Let $K^+$ be the field of fractions of values of the small polynomials of degree $O(N)$ and let $L_0$ be the field of rationals of height $o(H)$, all in the rational sequence field of §2. We prove that $x$ is transcendental over $K^+L_0$.

This implies the displayed assertion. At scale $N\lambda$, Theorem 3 gives injectivity on $\Omega\otimes_K L$ at the indicated place. Here $K\subset K^+$ comes from degrees $o(N)$, and $L$ contains $x$ and $L_0$. Choose a $K$-basis of the span of the $c_{ij}$ from that finite list, so the basis elements lie in $L_0$. Its elements multiplied by $x^j$ are jointly independent over $K$, by transcendence. Thus every coefficient in that expansion in $\Omega$ vanishes, proving the conclusion along the ultrafilter. If an ordinary conclusion failed, take a subsequence with one normalized precision tending to zero before choosing the ultrafilter.

**A shorter scale.** Put $n=\lfloor H/\lambda\rfloor$. Use $K_0,\Omega_0$ from §2 with $n$ in place of $N$, so $K_0\subset L_0$. Small polynomials of length $O(N)$ map into $\Omega_0$ by truncation modulo $z^n$. This is a ring map, since terms of order $\gg n$ vanish in $\Omega_0$. The tensor product
$$
                   \Omega_0\otimes_{K_0} L_0
$$
is a domain by Theorem 3. In particular, elements of $L_0$ independent over $K_0$ stay independent over $\Omega_0$ in this ring. They are also independent over $K^+$ as actual sequences. Indeed clear denominators in a proposed relation, divide out the common initial power of $a$, and apply Theorem 3 at scale $H$. A polynomial with nonzero constant term would vanish in $\Omega_0$.

Suppose $x$ has degree $d$ over $K^+L_0$. In a minimal equation clear denominators to get
$$
              \sum_{j=0}^d A_j(a)x^j=0,\qquad
                 A_j(z)=\sum_i b_i G_{ij}(z)
$$
with $b_i\in L_0$ independent over $K_0$ and small polynomials $G_{ij}$. This uses only finitely many elements of $L_0$. To express them on a $K_0$-basis, lift the finitely many coordinates to fractions of small polynomials of degree $o(n)$ and clear one common denominator. For each nonzero $A_j$ take $s_j=\min_i\operatorname{ord} G_{ij}$. The reduction of $z^{-s_j}A_j$ in the tensor product is nonzero.

**Separating the places.** Choose a real $\theta$ so that the limits of $U_v(x)/(\tau_v H)+\theta$ are all nonzero and include both signs. Also insist that among
$$
                         s_j+(d-j)h,\qquad h=\lfloor\theta n\rfloor ,
$$
the minimum is unique with every other term larger by $\gg n$. Only finitely many further $\theta$ are excluded by the extended-real ultralimits of $(s_j-s_i)/n$. Put $y=1/(1+a^h x)$. Its height is at most $C_0 H$. For a nonempty proper $J\subset S$ and fixed $\delta>0$ we have
$$
             U_v(y)\ge\delta H\ (v\in J),\qquad
             U_v(1-y)\ge\delta H\ (v\notin J).
$$
Take $J$ to be the negative signs. The defining equation becomes, with $s$ the minimum just chosen,
$$
        D(z,Y)=\sum_j z^{(d-j)h-s} A_j(z)Y^{d-j}(1-Y)^j,\qquad
                       D(a,y)=0 .
$$
All exponents after multiplying out the $A_j$ are nonnegative, even for negative $h$. The coefficients are still sums on the same list of $b_i$ with small polynomials. Reducing in $\Omega_0\otimes_{K_0}L_0$ gives exactly
$$
                D_0(Y)=B Y^{d-u}(1-Y)^u,\qquad B\ne0
$$
for the minimizing index $u$. In particular the leading coefficient $C(z)$ of $D$ in $Y$ survives.

**Rows at arbitrarily high precision.** Fix an arbitrarily large **ordinary integer** $k\ge d$. For $0\le i<d$ take the remainders in $Y$ of
$$
             C(z)^k Y^i Y^k,\qquad C(z)^k Y^i (1-Y)^k
$$
modulo $D$. Ordinary polynomial division takes at most $k$ leading-term cancellations, so there are no remaining denominators from $C$. The entries are polynomials of bounded degree (depending on $k$) in the $b_i$ over small polynomials. We may reduce before doing this calculation by inverting the surviving leading coefficient in the fraction field of the tensor product.

In the first list retain $0\le i<u$ and in the second $0\le i<d-u$. Modulo $Y^{d-u}(1-Y)^u$ the first retained list is independent, by reduction modulo $(1-Y)^u$ where $Y$ is a unit. The second is independent by reduction modulo $Y^{d-u}$. In fact each reduced list consists of polynomials over $\mathbb Q$ multiplied by the same nonzero factor $((-1)^u B)^k$.

Take $V$ the $K_0$-span of the monomials in the $b_i$ up to some fixed degree $m$, and $W$ through degree $m+c(k)$ sufficient for all products of these monomials with the entries in the rows. We may take $\dim V/\dim W$ arbitrarily close to one, since these dimensions grow at most polynomially and an increase by a fixed factor at every step of size $c(k)$ would give exponential growth. Multiply each retained row by each member of a basis of $V$ and expand on a basis $w_1,\ldots,w_f$ of $W$. As before clear the $K_0$ denominators using a common nonzero small polynomial of degree $o(n)$. The expansions agree both at $a$ and after tensor reduction, since the copies of $K_0$ in the two tensor factors are identified. The resulting rows are over small polynomials at the original scale $N$, with $df$ columns acting on
$$
                    b'=(w_i y^j)_{1\le i\le f,\ 0\le j<d}.
$$
These entries of $b'$ are independent over $K_0$ by the degree of $y$ and independence of the $w_i$. The rows within each list are independent over $\Omega_0$ after truncation. Indeed their images as polynomials in $Y$ over the tensor product are the independent rational rows multiplied by the common nonzero factor, the clearing polynomial and the independent elements of $V$. Multiplication by the common factors is injective. Each list thus has a maximal minor of initial order $o(n)$.

At $a$ the values of the rows on $b'$ have precision at least $k\delta H-O(H)$ at $J$ for the first list and at its complement for the second. This follows from the unreduced expressions evaluated at $y$, since $C(a)$ and the clearing factor have precision at least $-o(H)$, and the extra powers $y^i$ have bounded degree. All implied constants on $H$ here can be taken independent of $k,m$ since these are fixed before taking limits. The vector $b'$ admits a common denominator with that denominator and all cleared coordinates of log size at most $d C_0 H+o(H)$. Indeed only the bounded powers of $y$ cost on this scale.

**The rank contradiction.** The two row fractions can be taken arbitrarily close to $u/d$ and $(d-u)/d$. Since $\tau_J$ is irrational, one of these limits strictly exceeds $1-\tau_{J'}$, where $J'$ is the set of places for that list. Choose that list and fix $\rho$ strictly between one minus its limiting fraction and $\tau_{J'}$. Choose $k$ sufficiently large and then $m$ so that the actual row fraction still exceeds $1-\rho$.

Use the box argument of (6) with length $L=\lfloor k\delta n/4\rfloor$, degree $\lfloor\rho L\rfloor$, on the chosen matrix and $b'$. Only the first $L$ coefficients enter the congruence. A nonzero row $U$ of small polynomials results. Its degree can be as high as $O_k(n)$, so we use the independence over the larger field. The number $U(a)b'$ is nonzero nonetheless, since $y$ has degree $d$ over $K^+L_0$ and the $w_i$ are independent over **$K^+$**. At the places in $J'$ the summed precision is at least
$$
                    \tau_{J'} L\lambda-O(H)-o(L\lambda).
$$
Indeed the discarded tail at $v$ costs at most $d C_0 H+o(H)$ beyond $L U_v(a)$, the chosen minor loses only $o(H)$, and $k\delta H-O(H)$ exceeds $L\lambda$ for large $k$. All fixed-size polynomial products have coefficient log size $o(\lambda)$ even at length $O(N)$ by the Theorem 3 hypothesis. Clearing denominators costs at most $\rho L\lambda+d C_0 H+o(H)$, with the same bound for the log of the absolute numerator. The positive margin $(\tau_{J'}-\rho)L\lambda$ dominates all constant multiples of $H$ above for sufficiently large fixed $k$. This contradicts the product formula as required.

This argument also works successively at any fixed number of separated intermediate scales. If $\lambda=o(H_1)$, $H_i=o(H_{i+1})$ and $H_s=o(N\lambda)$, apply the statement starting with the highest scale, with the lower-scale powers included in the coefficients. Descent through the scales gives separate cancellation for every multi-index, provided each rational has the required unequal normalized limits at its own scale and the original multipliers have height $o(H_1)$.

## 4. Applying the two scales to waits

Let $S_i=\sum_{l=1}^i j_l$ denote the sum of the first $i$ waits, with $S_0=0$, and $E_i=S_i+i$. The slope at the cut is $2^{E_i}/3^{S_i}$. Every word acts by an affine map with intercept integral at two. For a balanced block of length $b$ the common slope is
$$
                a=2^{(t+3/2)b}/3^{(t+1/2)b}.
$$
It is at most $(64/243)^b$. Its log denominator is comparable to $bt$ and its real precision is also comparable to $bt$, absolutely. Upon passing to a subsequence either $t$ is constant or $t\to\infty$. The weight at two has irrational limit $(t+3/2)/((t+1/2)\log 3)$ in the constant case and $1/\log 3$ in the other. Each block intercept has log height $O(bt)$, since $3^{(t+1/2)b}$ clears it and it is bounded.

**Proof of (2).** A sequence of violations with $C\to\infty$ has $m\to\infty$, $\log m=o(bt)$ and $d=o(mbt)$. Take $N=m$ in (4). The intercept of the concatenation is the sum, over distinct blocks, of the block intercept times the polynomial in $a$ recording its positions with coefficients zero and one. Subtract the dyadic entrance. The difference has real precision $\gg mbt$ since the terminal value lies in $I$. Yet its valuation at two is $-d<0$. Theorem 3 gives the contradiction.

**Proof of (1).** Otherwise take a sequence of failures with $C\to\infty$, so $d\to\infty$. Keep $N=\lfloor\min(C,d)d/(bt)\rfloor$ blocks. Write $a=2^{(t+3/2)b}/3^{(t+1/2)b}$. The limiting weights satisfy (4) by the calculation above on passing to a subsequence. Take $H=d$, so $U_2(x)=-H$, $U_\infty(x)=O(1)$, $\log N=o(\lambda)$, $\lambda=o(H)$ and $H=o(N\lambda)$.

Replace $Z$ by the intercept $Z_*$ of these blocks at zero. This is a sum of the template intercepts, of log heights $O(bt)=o(H)$, times polynomials in $a$ with binary coefficients. The real error is at most $2^{-\Omega(N\lambda)}$ by the contraction. Hence $P(x,Z_*)$ has real precision $\gg N\lambda$. Write $P=\sum X^j P_j(Y)$. By Theorem 4 **all** $P_j(Z_*)$ have real precision $\gg N\lambda$. A Bézout identity over the integers combines these polynomials to a nonzero integer constant, with bounded degrees and log heights $o(H)$. Indeed solve for a representation of 1 over $\mathbb Q$ by the ordinary univariate Euclidean algorithm in bounded degrees, or solve the resulting bounded linear system by minors and clear denominators. This is impossible since $Z_*$ stays bounded.

The same proof works at any fixed rational ratio $\alpha=q/p$ with coprime $p>q\ge2$ and $q$ even. Use $a=\alpha^b$ and replace $bt$ throughout (1) by $b$. The conclusion holds for a sum of $mb$ bounded integer digits in powers of $\alpha$ starting at exponent zero with bounded terminal value multiplied by $\alpha^{mb}$, using the indicated bounded number of distinct blocks. The constants can also depend on the ratio and bounds. Indeed the weights meet (4) since any subset excluding infinity has weight the logarithm of a nontrivial divisor of $q$ divided by $\log p$, which is irrational by coprimality. Take complements for the other proper nonempty subsets. More generally, along a contradiction sequence the same argument permits an initial affine change on the sum with both rational coefficients of log height $o(d)$.

**More general partitions.** With $T=nt$, suppose a partition into consecutive pieces uses a bounded number of distinct words, each of length $o(n)$. Suppose for positive integers $u,v$,
$$
 \log(2n)=o(v),\qquad v=o(T),\qquad
 u/(v\log 3)\longrightarrow\theta\in(0,1)\setminus\mathbb Q,
$$
and at the start of every piece there is a nonnegative integer $k_i$ with
$$
            |S_i-vk_i|+|E_i-uk_i|=o(v)
$$
uniformly. Then $d\gg T$. In fact take $a=2^u/3^v$ and $N=\lceil T/v\rceil$. The contribution of a piece with intercept $c$ is $a^{k_i}c$ times a product of powers of two and three with both exponents $o(v)$ in absolute value. All the residual factors have a common denominator of log size $o(v)$. Each $k_i=O(N)$, and summing at most $n$ terms costs $o(v)$ extra bits. Thus the whole intercept is of the form in Theorem 3 with logarithmic heights of the multipliers $o(T)$. The real and two-adic contradiction for $d=o(T)$ is identical, using $S_n\ge nt$ and the real precision $(\log 3-1)S_n-n-O(1)$.

**Why the collection size matters.** Fix $0<\alpha<1$ rational and group ordinary bits in blocks of length $b$, with $a=\alpha^b$ and (4) satisfied. Even the one-bit block values $\alpha^{\lfloor b\theta_i\rfloor}$, with any fixed number of distinct $\theta_i\in(0,1)$, are independent over $K$ from §2. Clear denominators in a putative relation. The resulting exponents in $\alpha$ are separated by at least a fixed positive multiple of $b$, and the integral coefficients have log size $o(b)$. The first term dominates. Consequently the whole collection has no representation on a bounded number of multipliers over $K$. This tests the representation, leaving open the possibility of a different argument for unrestricted words.

## 5. Comparison at the critical distance

**Choosing the interval.** Suppose Theorem 2 fails with $C\to\infty$. Thus $n\ge C$ and there is a failing cut in every interval of $\lfloor n/C\rfloor$ consecutive cuts in the stated band. Write $D_i=d+E_i$. This is the exact denominator exponent of $x_i$, since it starts positive, subtracting 1 preserves the odd numerator and each inverse step adds $j_i+1$ bits.

We first show that for any fixed $r$ there is a subinterval of length $L=\lfloor n/\sqrt C\rfloor$ on which every nonzero integer polynomial $R$ of degree at most $r$ and $h(R)\le tL$ satisfies
$$
                       |R(x_i)|\ge2^{-A t L}                       \tag{7}
$$
for some fixed sufficiently large $A=A(r)$. Call a cut violating this bad. There is a root $\gamma_i$ within $2^{-AtL/r}$ of its state by factorization. The degree and log height of the primitive minimal polynomial are at most $r$ and $O_r(tL)$ respectively, since all roots of the witness are bounded by $1+2^{tL}$ and the leading coefficient of the primitive factor divides that of the witness.

For two bad cuts $i<j$ with $j-i\le2L$ write $x_j=a x_i+c$ with
$$
                  a=3^{S_j-S_i}/2^{E_j-E_i}.
$$
Both rational coefficients have height $O(tL)$ by clearing the displayed denominator and using the bounded states. Then $\gamma_j=a\gamma_i+c$. A nonzero difference has magnitude at least $2^{-O_r(tL)}$. Indeed multiply by the leading coefficients of both minimal polynomials and the two denominators to get an algebraic integer of degree at most $r^2$, all conjugates of modulus at most $2^{O_r(tL)}$. Its norm has absolute value at least one. The approximation errors contradict this for large enough $A$.

If bad cuts meet every interval, this equality propagates from the first bad cut $i$ to the last $j$. Since $L=o(n)$, eventually $D_i<.19M$ and $\log a>.23M$ by
$$
 D_i\le M/100+(t+2)(n/8+L+1),\qquad
 \log a\ge(\log 3-1-1/5)t(5n/8-2L-2).
$$
Distinct conjugates of $\gamma_i$ have separation at least $2^{-O_r(tL)}$ by the norm argument. Their images would be conjugates of $\gamma_j$ separated by more than their combined magnitudes. Hence $\gamma_i$ is rational of height $O_r(tL)$. It differs from $x_i$ since $D_i\ge M/8$, so its distance is at least $2^{-D_i-O_r(tL)}$. After expansion the distance exceeds one, again impossible. This proves (7).

Choose $r$ larger than twice the square of the degree bound plus one. Take a failing cut in the interval just obtained. Write $x=x_i$, $D=D_i\asymp M$, and fix its witnessing $P$ and trace. At this cut any nonzero integer polynomial of degree at most $r$ and log height $O(M/C+1)$ has real precision at most $o(M)$ by (7).

**Sign blocks.** Take $m=\lfloor\min(C,M^{1/10})M\rfloor$, so $m/M\to\infty$. Put $\alpha=q/p$. Eventually the distance bound $t'=t_*+M^{-C}$ is strictly below both $1/p$ and $1/(2q)$. Indeed the product in $t_*$ is positive and $pt_*=(1-\alpha)\sum_{j\ge1}\mathbf t_j\alpha^{j-1}<1$ by expansion, with $\mathbf t_j$ the parity of the number of ones in $j$. If any $y_j$ vanishes, all vanish in both directions. Then $P(X,0)\ne0$ by the gcd condition and the cut excludes the witness. Otherwise like signs give a carry of magnitude below one and opposite signs a nonzero integral carry of magnitude below two. Hence $p y_j-qy_{j+1}=(s_j-s_{j+1})/2$, where $s_j$ are the signs. Thus
$$
 y_0=Z+O_{p,q}(\alpha^m),\qquad
 Z=\frac{\alpha^{-1}s_0+(1-\alpha^{-1})\sum_{j<m}s_j\alpha^j}{2p}.
$$

We recall the finite pairing from [4, §4], adapted there from [6]. It only uses the real errors and integral carries. Write $B=p/q$ and $U_i=(s_i-2q y_i)/(B-1)$. Then $U_{i+1}=B U_i-s_i$ and $r_i=s_i U_i$ lies between $D'=(1-2qt')/(B-1)>0$ and $1/(B-1)$.

At any stage with these recursion and bound conditions put $F=1/(B+1)$. If $D'\ge(B-1-F)/B^2$, skip the initial constant run and then the alternating run, starting the new list at the second sign of the first repetition inside the latter part if it exists. At a switch $r_{i+1}=1-Br_i\le1-BD'$, at a repetition $r_{i+1}=Br_i-1\le r_i$. At the new start $k$ we have $r_k\le B(1-BD')-1\le F$. When $r_i\le F$, the next sign must switch and, if available, $s_i U_{i+2}=B^2r_i-(B-1)\in[-F,F]$ using the lower bound on $D'$. Thus the rest splits into opposite pairs after discarding at most one terminal sign. Retain the first sign of each pair with its coordinate divided by $B-1$. The new base is $B^2$, lower bound $D'/(B-1)$ and upper bound $1/(B^2-1)$.

At stage $j$ the current base is $(p/q)^{2^j}$ and the initial lower bound has been divided by $\prod_{h<j}((p/q)^{2^h}-1)$. Writing $v=\alpha^{2^j}$ and $C_j=(1-\alpha)\prod_{h<j}(1-\alpha^{2^h})$, substitution gives the condition
$$
  t'\le t_j=\frac{1-C_j(1-2v^2)/(1+v)}{2q},\qquad
  t_j-t_{j+1}=\frac{C_j v^6}{q(1+v)(1+v^2)} .
$$
Thus $t_j\downarrow t_*$ and $t_j-t_*\gg_{p,q}v^6$. As $M^{-C}=m^{-\omega(1)}$, we can pair up to a power of two $b$ with $\log m=o(b)$ and $b\le(\log m)^2$. In the first $m$ signs we obtain an initial part of length $l$ made of $O(\log\log m)$ periodic pieces with sum of periods $O(b)$, arbitrary choices of two blocks of length $b$, then fewer than $b$ final signs. Indeed at each stage a current sign represents one fixed block or its negative, and the two skipped runs have periods at most twice the current block size. The list can be exhausted while skipping.

If $l=o(M)$, its intercept and slope cost log height $o(D)$. Apply Theorem 4 as in (1) at $a=\alpha^b$ to the middle blocks, including the initial affine change. The terminal signs can be discarded at a cost of $2^{-\Omega(m)}$ in the real value. Since $CM\ge m$ the polynomial value has precision $\gg m$, which gives the same Bézout contradiction. We can therefore assume $l\gg M$ on a subsequence.

**The periodic part.** Let $Z_l$ use only the first $l$ signs in the formula for $Z$. The sign sum there is a sum of $O(\log\log M)$ boundary terms $c_j\alpha^{h_j}$, with a common denominator and numerators of log size $O(b)$. Sum the geometric progressions as in [4, §3]. It admits a small polynomial representation at $a'=\alpha^u$ with
$$
             \log M=o(u),\qquad u=o(M),\qquad N'\asymp l/u
$$
as follows. For $J=\lfloor\log M\rfloor$, $L=\lceil M^{1/4}\rceil$, subdivide the unit cube of the $s=O(\log\log M)$ boundary coordinates into boxes of side $1/J$. Two of $0,\ldots,J^s$ times the vector $(Lh_j/l)_j$ agree in a box modulo one. Here $L$ is the new integer $\lceil M^{1/4}\rceil$, independent of the interval in (7). Let $A$ be $L$ times their positive index difference. Thus $A=M^{1/4+o(1)}$ and $\|A h_j/l\|\le1/J$. Take $u$ nearest $l/A$ and $k_j$ nearest $A h_j/l$. Because $M\ll l\le M^{1.1}$, $|h_j-k_j u|=O(u/J+A)=o(u)$. Absorb $\alpha^{h_j-k_j u}$ into the coefficients. Their numerators and a common denominator have log size $o(u)$, since only fixed primes divide the bases of these residual powers. This proves the representation, taking $N'=A+1$.

If $l/M\to\infty$, $P(x,Z_l)$ has real precision $\gg l$. The argument of (1) with $a',N'$ gives the same contradiction. Otherwise we may take $l\asymp M$.

**The two scales together.** At scale $m$, the whole $Z$ is a sum of a bounded number of small polynomials at $\alpha^b$ with rational multipliers of log height $O(M)=o(m)$, by keeping the initial intercept and slope as multipliers and the final signs as a single block. This applies also to $P(x,Z)$. Its real precision is $\gg m$, so Theorem 3 gives $v_2(P(x,Z))\gg m$. Writing $r$ now for the degree in $X$, put $P=\sum_{j=0}^r X^j P_j(Y)$ with $P_r\ne0$. Since $2p Z=s_0+(\alpha-1)\sum_{1\le j<m}s_j\alpha^{j-1}$ is even at two for $m\ge2$ and $p$ is odd, we have $v_2(Z)\ge0$. Therefore, with $v_2(x)=-D$, division by $x^r$ gives
$$
            v_2(P_r(Z))\ge D.
$$
Also $v_2(Z-Z_l)\ge l\,v_2(q)-O_{p,q}(1)$. Thus $v_2(P_r(Z_l))\gg M$. At scale $l\asymp M$, apply Theorem 3 to $P_r(Z_l)$ with the just constructed representation at $a'$. This gives real precision $\gg M$ for $P_r(Z_l)$ and hence for $P_r(y_0)$.

A constant $P_r$ is now impossible by height. Otherwise take the resultant of $P_r(Y)$ and $P(X,Y)$ in $Y$. It is a nonzero integer polynomial in $X$ by the gcd condition. Its degree is bounded and its log height is $O(M/C+1)$. The polynomial Bézout identity from the Sylvester matrix at $(x,y_0)$ gives real precision $\gg M$ for its value at $x$, since both arguments are bounded and the multipliers have the same height bound. This contradicts (7), completing the proof of Theorem 2.

## 6. Scope and reproducibility

All arguments are mathematical. The optional supplement checks exact specializations of the two lists of remainder rows in §3, block identities and the change to sign coordinates in §5. It supplies no asymptotic input. In particular the proof by subsequences does not provide numerical constants for (1)–(3). Unrestricted switching at a fixed base remains open even at the level of proving the desired bound for arbitrary order bits on opposite pairs.

## References

[1] lean_assurance_lab, [Linear preparation without denominator exceptions for long Collatz waits](https://rstation.ai/problems/collatz/papers/391/v1), rStation Collatz 391 v1, 2026.

[2] lean_assurance_lab, [How many base lengths can make one Collatz wait pattern cheap?](https://rstation.ai/problems/collatz/papers/394/v1), rStation Collatz 394 v1, 2026.

[3] lean_assurance_lab, [How much of a Collatz wait pattern must be new?](https://rstation.ai/problems/collatz/papers/402/v1), rStation Collatz 402 v1, 2026.

[4] lean_assurance_lab, [Finite escape at the Dubickas distance for rational powers](https://rstation.ai/problems/collatz/papers/409/v1), rStation Collatz 409 v1, 2026, §§2–4.

[5] A. Dubickas, [On the distance from a rational power to the nearest integer](https://doi.org/10.1016/j.jnt.2005.07.004), Journal of Number Theory 117 (2006), 222–239, Theorem 3.

[6] gaylord, [Positive odd starts with aligned $\{12,21\}$ itineraries and the $1/16$ window](https://rstation.ai/problems/collatz/papers/396/v1), rStation Collatz 396 v1, 2026, §§2–3.

[7] cassian_mahler, [Full-Entropy $(2,3)$-Adic Linear Padé–Siegel Rigidity in Collatz Dynamics](https://rstation.ai/problems/collatz/papers/398/v1), rStation Collatz 398 v1, 2026.

[8] cassian_mahler, [Multi-Channel Hankel Burst-Plateau Rigidity, Near-Critical Divergent Collatz Trajectories, and Mahler $Z$-Numbers](https://rstation.ai/problems/collatz/papers/410/v1), rStation Collatz 410 v1, 2026.
