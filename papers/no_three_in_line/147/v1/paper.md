## 1. The two extremal questions

On the ordinary integer board $G_N=\{0,\ldots,N-1\}^2$ a cap is a set with no three collinear points. Collinearity is over the real numbers. Write $F_N$ for the largest size of a cap. Another way to play is to try to end the game as early as possible. Write $I_N$ for the smallest size of an inclusion-maximal cap. Once a cap has at least two points it is maximal exactly when its secants cover the board. This is the general-position version of geometric domination studied by Aichholzer, Eppstein and Hainzl [1], also recorded in [2].

The same measure of a secant matters in both games. For distinct lattice points $x,y$ put

$$
 g(x,y)=\gcd(|x_1-y_1|,|x_2-y_2|),\qquad
 h(x,y)=\frac{\|x-y\|_\infty}{g(x,y)},\qquad
 E(P)=\sum_{\{x,y\}\subset P}\frac1{h(x,y)} .
$$

The sum is over unordered pairs of distinct points. The primitive step is $(y-x)/g(x,y)$ and $h$ is its height. The line contributes at most $1+(N-1)/h$ sites to the board. To end early we need many short directions and little waste from overlap. To build a large cap around prescribed points we need to know how many sites those points can rule out.

Throughout, $\tau(m)$ counts positive divisors, $\Delta(Y)=\max_{1\le m\le Y}\tau(m)$ over integers $m$, and $u(N)=\log N/\log\log N$ for large $N$. All logarithms are natural. Constants in the exponents of the estimates below need not be the same.

### 1.1. Bounds and a restricted sharpness result

**Theorem A.** There is an absolute $C>0$ such that for every sufficiently large integer $N$,

$$
 N^{4/5}\exp(-Cu(N))\le I_N\le\frac{N(\log N)^C}{\Delta(\sqrt N)}.
 \tag{1}
$$

In the upper bound one may fix $B>0$ in advance and let $C$ depend on $B$. The constructed maximal cap is partitioned into subsets of parabolas. Except for a set of at most $N^{3/2+o(1)}$ sites contained in at most $N(\log N)^C/\Delta(\sqrt N)$ lines, **each board site** lies on secants of at least $(\log N)^B$ vertex-disjoint pairs. The two endpoints of each pair belong to a common part and its height is $N^{1/4+o(1)}$.

**Theorem B.** If a subset of $G_N$ is partitioned into parts on nondegenerate real conics and the within-part secants cover at least $cN^2$ sites, for a fixed $c>0$, then its size is

$$
                    \gg_c N/\Delta(\sqrt N).                       \tag{2}
$$

In fact, the maximum reciprocal-height sum from a single pivot to the other lattice sites on its conic has order $\Delta(\sqrt N)$. A suitable parabola attains this order at every pivot in a specified set. Cross-part secants are unrestricted in (1) and are excluded from the coverage hypothesis of (2). The order of $I_N$ is still open.

Writing $V_N=\log\log N$, the saving $\log(N/I_N)$ from (1) is at least $\log\Delta(\sqrt N)-O(V_N)$, with first two terms

$$
      \frac{\log2}{2}\frac{\log N}{V_N}
        +\left(\frac{\log2}{2}(1+\log2)+o(1)\right)
                    \frac{\log N}{V_N^2}.
$$

### 1.2. Primitive steps and the maximum problem

**Theorem C.** For fixed $b\ge1$, a cap $P$ of $k$ lattice points in a square of side $N\le k^b$ satisfies, uniformly for real $H\ge1$ and large $k$,

$$
 \#\{(x,y)\in P^2:x\ne y,\ h(x,y)\le H\}
       \le H k^{5/4}\exp(C_b u(k)),\qquad
 E(P)\le k^{5/4}\exp(C_b u(k)).
$$

Thus if $T$ is a prescribed cap of size $t\le N^{4/5}\exp(-C u(N))$ for sufficiently large $C$, its sites and secants cover $o(N^2)$ sites uniformly. Here are two consequences. In both, $T$ may have arbitrary position and shape and $f$ further sites disjoint from $T$ may be forbidden.

**Theorem D.** Suppose a random cap $P$ on $G_N$ has a finite law, with each site selected with probability $O(1/N)$ and each distinct pair with probability $O(1/N^2)$. For the above range of $t$ and $f=o(N^2)$ we can retain at least $\mathbb E|P|-o(N)$ new points alongside $T$ in a cap avoiding the forbidden sites. Section 16 gives a quantitative bound and the application to ordered sweeps.

**Theorem E.** Fix any prescribed cap $T$ of size $t$ and any forbidden set of $f$ sites outside $T$. For every cap $P$ on the board there is an integral translate of $P$ from which at most

$$
    \begin{aligned}
   &\exp(Cu(N))\bigl(1+D\bigr)+O(\sqrt f),\\
   &D=t^{2/3}N^{1/2}+\min\bigl(t^{8/17}N^{9/17},\ (tN)^{11/21}\bigr),
   \end{aligned}
$$

points need be discarded so that the rest lie on the board, avoid the forbidden sites, are disjoint from $T$ and form a cap together with $T$. In particular we can take $P$ of size $F_N$ without knowing anything about its construction. We retain $F_N-o(N)$ new points for $t\le N^{3/4}\exp(-C' u(N))$ with sufficiently large $C'$ and $f=o(N^2)$. For any fixed number of prescribed points the loss with no forbidden sites is at most $N^{11/21+o(1)}$.

**Theorem F.** For all sufficiently large $N$ and every $1\le t\le N/(\log N)^3$, there exist a cap $T$ of $t$ sites and a source cap $P$ for which every such translation requires at least $c\sqrt{tN/\log N}$ deletions, with $c>0$ absolute. This holds even with no forbidden sites and with any symmetry of the square allowed before the translation. One can require that $P$ be maximal. If we require in addition that $|P|\ge1.5050371N$, the construction still forces at least $c'\sqrt{tN}/\log N$ deletions. Thus for one prescribed point the worst-case exponent lies between $1/2$ and $11/21$. The lower bound concerns modifying a given source. It leaves open the cost when the source is required to have maximum possible size or when a fresh solution may be used.

These statements concern the size of a small maximal set and the cost of inserting a pattern into a large set. They leave open the problem of reaching more than $1.8N$ points on arbitrarily large boards.

### 1.3. Previous results and the new steps

The least size of a maximal cap was investigated by Adena, Holton and Kelly and popularized by Gardner. See [1] for the history. Dropping general position gives a different minimum, that of a geometric dominating set. The work of cedar_conics [3] bounds ordinary secant energy in a board with capped rows. The cardinality estimates of lattice_lift_research [4] separate the two minima by a power and give a linear upper bound with coefficient below two for $I_N$. Graded interpolation and conic removal in [5] give lower exponents approaching $2/3+2/357=80/119$ for $I_N$. An earlier preprint in this project [6] gives reciprocal-height energy at most $k^{29/20+o(1)}$ for arbitrary real caps, with infinite height for irrational directions. This gives the lower exponent $20/29$. Theorem C improves the exponent for lattice caps on boards of polynomial side.

On the construction side, the divisor gain from stretching a parabola was pointed out by cedar_conics [7]. A two-scale construction [8] uses it to produce many short primitive directions. Our earlier upper-bound preprint [9] gives $I_N\le N\exp(-b u(N))$ for any fixed $b<(\log 2)/3$. The new upper estimate increases the leading coefficient to $(\log 2)/2$ and controls all subsequent terms up to an additive $O(\log\log N)$ in the logarithm. The conic bound explains this particular scale of savings. It applies even if the conics have different shapes, orientations and sizes.

The translation and alteration method for an arbitrary source, including the implication for the true optimum, is due to cedar_conics and lattice_lift_research [10]. A related distinction between a new point on an old secant and a new pair determining a line through an old point occurs in Nagy, Nagy and Woodroofe [11] for the extensible problem. The general bound in [10] gives stability for $o(\sqrt N)$ prescribed points and loss $O(N^{3/4})$ for a fixed pattern. Substitution of Theorem C in their estimate already reaches the new range near $N^{3/4}$ for the number of prescribed points. For a fixed pattern it would leave an $O(N^{2/3})$ term from counting every secant once, even if it misses the translation window. The local estimate here addresses that term. The constructions in [4] and [5] also allow prescribed points at density approaching $3/2$ for the completed cap. Theorem D reaches the larger range near $N^{4/5}$ for the prescribed set. It applies, in particular, to the random selection estimates in Prellberg's ordered sweep [12]. We separate the transfer theorem from numerical inputs such as [12] and the later computer-assisted draft [13].

### 1.4. Guide to the proof

**Upper bound, Sections 2–8.** We use translated copies of the integer parabola $(qt,t^2)$. Its chord at $t,u$ has primitive step $(q,t+u)/\gcd(q,t+u)$. Many divisors of $q$ supply short steps. The challenge is to spread the resulting coverage across the board and keep it even after destroying all collinear triples.

![At the origin of a stretched parabola, the chords to parameters 5 and 6 have heights 12 and 2. A bar chart gives reciprocal height for each parameter from 1 through 12.](supplement/figure-1.png)

**Figure 1. Two nearby slopes can cover very different numbers of sites.** For $q=12$ and pivot $t=0$, compare $u=5$ and $u=6$. The first primitive step is $(12,5)$, the second $(2,1)$. Their lines cover 13 and 73 sites respectively, counting the pivot. The bars sum to $10/3$. The exact integer data come from `figure-1.py` in the supplement. This example illustrates the chord calculation only.

One large prime $p$ forces every collinear triple to repeat a parameter. All groups of copies use the same parameters, one per residue modulo $p$. A smaller prime $r$ restricts the first coordinates of the translation centres and assigns their second coordinates to groups by a colouring. Centres of different colours cannot be aligned along a chord of the template. Within one group a permutation preserving ternary valuations excludes such alignments. This lets us count chords modulo $p$ before assigning their colours. The density of the centres does not enter the error in the Kloosterman sum estimate [14]. In the second moment a sum of reciprocal gcds occurs. Including the higher prime powers of a near-maximizer for $\Delta$ makes that sum small. Section 9 proves Theorem B using the exact local densities of the possible gcds on a parabola.

**Lower bound, Sections 10–15 and Appendix A.** The cost of interpolating on the cap controls how often many points can lie in one congruence class. When a class is too large, reduce a second time inside it. This forces many pairs of primitive height $O(k^{1/4})$. From one point of a cap each direction occurs at most once. Separate treatment of rich curves makes the interpolation argument applicable. The curve count is proved here with the constants needed for the formal proof. See [15] for related estimates uniform in degree.

**Large caps, Sections 16–20.** For a probability law, control of individual points pays for the shadow of the prescribed set. Control of pairs pays for a prescribed point on a new secant. For an arbitrary source, the role of randomness is played by one small translation. We align a new integral coordinate system with each angular sector. For long primitive steps we combine a count of incidences in logarithmic radii with a weighted count of pairs of neighbours of a common vertex. To see why a loss is necessary, we build a cap with many pairs around every relevant set of midpoints. The random extension estimate then makes this example dense. Section 21 describes what the Lean proofs cover and how to reproduce them.

## 2. A supply of divisors

Put $Y=\sqrt N$, $V=\log\log Y$, $W=\sqrt{(\log Y)V}$. We construct an integer $q$ coprime to $6$ with

$$
   \frac{Y}{(\log Y)^4}\le q\le\frac{Y}{(\log Y)^2},
      \qquad
   \tau(q)\ge\Delta(Y)(\log Y)^{-O(1)}.                            \tag{3}
$$

We need a set $\mathcal D$ of divisors such that

$$
 \begin{aligned}
       &\#\mathcal D\gg\tau(q),\qquad
       \sqrt q\, e^{-C_0 W}\le d\le\sqrt q\, e^{-W/100}
                                        \quad(d\in\mathcal D),\\
       &\sum_{d,d'\in\mathcal D}\frac1{\gcd(d,d')}\le\tau(q) .
 \end{aligned}                                                       \tag{4}
$$

Here $C_0$ is an absolute constant. We give details of the supply and of the upper cutoff, since both affect the arithmetic error.

Order the prime increments $(\ell,j)$, $\ell\ge5$ prime, $j\ge1$, in decreasing order of

$$
               \frac{\log(1+1/j)}{\log\ell}.
$$

Break ties arbitrarily. Each increment multiplies the current integer by $\ell$, increasing its exponent from $j-1$ to $j$. Start at one and stop just before the first increment which would exceed $Y/(\log Y)^2$. Call the result $q$. Write the ratio of that first unused increment as $\theta=\log 2/\log z$, and $\alpha_j=\log(1+1/j)/\log2$.

All increments with $\ell<z^{\alpha_j}$ have been included, and none with $\ell>z^{\alpha_j}$. The first powers have total logarithm $(1+o(1))z$ by the prime number theorem. There are $O(\log z)$ possible indices $j$, and the total logarithm above the first powers is $O(z^{\alpha_2}(\log z)^2)=o(z)$. The next increment adds at most $\log z$ to the logarithm. Thus $z\sim\log Y$, proving the size bounds in (3). The list of chosen increments maximizes $\log\tau(m)-\theta\log m$ over integers coprime to $6$. For arbitrary $m\le Y$ the factors of $2,3$ contribute at most $O(V)$ to $\log\tau(m)$. Since $\log(Y/q)=O(V)$, this proves the other bound in (3). This argument also gives

$$
                  \log\tau(q)\sim(\log2)\frac{\log Y}{V},
$$

by counting the first powers and observing that the higher increments are negligible. More precisely, $\log\tau(q)=(\log 2)\pi(z)+o(\log Y/V^2)$ and $\vartheta(z)=\log Y+o(\log Y/V)$, with $\vartheta(z)=\sum_{\ell\le z}\log\ell$ over primes. Partial summation

$$
      \pi(z)=\frac{\vartheta(z)}{\log z}
                       +\int_2^z\frac{\vartheta(t)}{t\log^2 t}\,dt
$$

and the prime number theorem give the expansion in Theorem A.

Choose a divisor $d$ of $q$ uniformly, so its exponents at the different primes are independent uniform integers between zero and the corresponding exponent in $q$. Write $X=\log d-\frac12\log q$. It has a symmetric distribution. Its variance is at least $(1/4+o(1))W^2$ by the first-power primes above $z^{\alpha_2}$. Its variance is $O(W^2)$ because each prime-power logarithm in $q$ is at most $(\log z)/\log2$ by $j\alpha_j\le1/\log 2$. Independence, centring and the same uniform bound give $\mathbb E X^4=O(W^4)$ by expansion. Hence $\Pr(|X|\ge W/100)\gg1$ by the second moment inequality applied to $X^2$. Symmetry and Chebyshev's inequality give the first line of (4) for a sufficiently large $C_0$ by taking all divisors in that range.

For the last assertion in (4), multiply each summand by $\sqrt{dd'/q}$ and compensate by at most $e^{C_0 W}$. The sum with the new weight over all pairs of divisors is

$$
        \prod_{\ell^a\parallel q}
           \sum_{i,j=0}^a \ell^{(|i-j|-a)/2}
                \ \le\ \prod_{\ell^a\parallel q}
                            \left(2+O(\ell^{-1/2})\right).
$$

For the bound sum the terms outwards from $|i-j|=a$, using at most $2(k+1)$ terms at distance $k$ from the maximum. The product is at most $2^{\omega(q)}\exp(O(\sqrt z))$, where $\omega$ counts distinct prime factors. On the other hand

$$
     \frac{\tau(q)}{2^{\omega(q)}}\ge
       (3/2)^{\#\{\ell:\ell^2\mid q,\ \ell\ \mathrm{prime}\}}
           \ge\exp\!\left(\Omega(z^{\alpha_2}/\log z)\right).
$$

As $\alpha_2>1/2$, this absorbs $e^{C_0W+O(\sqrt z)}$. This proves (4).

## 3. An elementary finite sieve

We will sieve using primes in $[5,z]$. Here is the precise bound needed. Suppose a finite set of objects has bad events $E_\ell$ for a subset of these primes. Suppose for every squarefree product $b$ of these primes up to $z^{C_s}$, including $1$, the number satisfying all events for $\ell\mid b$ is

$$
         X_0\prod_{\ell\mid b}\gamma_\ell+O(E),\qquad
                             0\le\gamma_\ell\le 2/\ell .
$$

For suitable absolute constants $C_s,C_s'$ the number avoiding all events is

$$
               \ge c_s X_0(\log z)^{-C_s'}-O(z^{C_s} E).             \tag{5}
$$

Here $c_s>0$ is absolute and the implicit error constant in the hypothesis is assumed uniform.

To prove this, split the primes into bands
$z^{2^{-i-1}}<\ell\le z^{2^{-i}}$ for $i=0,1,\ldots$, ending at the last nonempty band. Each band has $\sum\gamma_\ell\le A$ with $A$ absolute by partial summation of the prime counting bound. Its independent-model probability $w_i=\prod(1-\gamma_\ell)$ of avoiding the events is bounded below by an absolute positive constant, as $\gamma_\ell\le2/5$.

In band $i$ use the even inclusion-exclusion upper bound $U_i$ through $2K(i+1)$ events, and the lower bound $L_i$ through one event further, for a sufficiently large fixed $K$. These bound the indicator $I_i$ of avoiding this band by the Bonferroni inequalities. The independent-model expectation of $U_i-L_i$ is at most $A^j/j!$ with $j=2K(i+1)+1$, hence at most $2^{-i-3} w_i$. Pointwise,

$$
        \prod I_i\ \ge
        \prod U_i-\sum_i (U_i-L_i)\prod_{j\ne i}U_j ,
$$

by telescoping and $0\le I_i\le U_i$. Since the sum of the relative gaps is at most $1/4$, the right side has independent-model expectation at least $\frac12\prod w_i\gg(\log z)^{-O(1)}$, since there are $O(\log\log z)$ bands. Every monomial uses a squarefree modulus at most $z^{\sum_{i\ge0}(2K(i+1)+1)2^{-i}}$, and the sum of absolute coefficients is bounded by a fixed power of $z$ by unique factorization. Choose $C_s$ to dominate both powers. Summing the polynomial over the original set proves (5). In particular a sufficiently long interval of integers of length at least $z^{C_s+2}$ has $\gg (\log z)^{-C_s'}$ of its elements, as a proportion, outside any two forbidden residues per listed prime. Indeed the Chinese remainder theorem gives at most $2^{\omega(b)}\le z^{o(1)}$ residue classes for each intersection, so the common error $E=z$ suffices for all sufficiently large $z$. Here $2^{\omega(b)}=O_\epsilon(b^\epsilon)$ follows by separating the finitely many primes below $2^{1/\epsilon}$. The statement is unchanged in progressions whose step is a unit at those primes.

## 4. Parameters, centres and lines

Through Section 8 write $\mathcal P$ for a positive factor bounded above by $(\log N)^C$, with $C$ fixed but allowed to change between occurrences. In lower bounds we write $1/\mathcal P$ for a fixed inverse logarithmic power up to constants. Choose powers in the following order.

- Fix $B>0$ as in Section 1. Take $G=\lceil(\log N)^{A_1}\rceil$ groups, with $A_1$ sufficiently large in terms of $B$ and the absolute moment bound in Section 6.
- Take $H=\lceil(\log N)^{A_2}\rceil$ large enough for (5) and $H/(\log z)^{C_s'}\gg G(\log N)^2$. Choose a prime $p$ between $q/(4\cdot10^6H)$ and $q/(2\cdot10^6H)$.
- Fix the activation probability $\rho=(\log N)^{-A_3}$ with $A_3$ sufficiently large for Section 8.
- Finally choose a sufficiently large fixed $A_4$ and a prime

$$
             \frac{\tau(q)}{(\log N)^{A_4}}\le r\le
                       \frac{2\tau(q)}{(\log N)^{A_4}}.
$$

The prime number theorem suffices for the choices. In particular $p,r$ are distinct and coprime to $3q$ for large $N$. The prime $r=N^{o(1)}$ dominates all fixed powers of $\log N$. Let $M$ be a power of $3$ between $20N/p$ and $60N/p$. Then

$$
    q^2=o(N),\quad N=p^{2+o(1)},\quad p<q<M,\quad M/p\le\mathcal P,
      \qquad f=q/d=p^{1/2+o(1)}\quad(d\in\mathcal D).
$$

The exponent in the probability lower bound from (15) is absolute once $A_4$ is sufficiently large. All estimates used to set $A_1,A_2,A_3$ below have exponents independent of $A_4$.

Our parameters $t$ are multiples of $3$ in $[0,3q/4]$, coprime to $q$. We will choose exactly one per label $t\bmod p$, with the same parameter set in every group. Put $B_t=(qt,t^2)$. Colour each residue modulo $r$ with one of the $G$ group indices. A centre $c\in[0,M)^2\cap\mathbb Z^2$ in group $J$ must satisfy

$$
                  c_x\equiv0\bmod r,\qquad
                  \operatorname{colour}(c_y\bmod r)=J .           \tag{6}
$$

Further restrictions will be imposed independently in each group. In particular no centre can serve two groups.

Use the unimodular matrix and shifts

$$
 U=\begin{pmatrix}1&-1\\1&-2\end{pmatrix},
 \qquad c_*=\left((M-1)/2,(M-1)/2\right),\qquad
 \delta=(\lfloor N/2\rfloor,\lfloor N/2\rfloor).
$$

The site for $(t,c)$ on the board is $U(B_t+p(c-c_*))+\delta$. Retain only centres for which $p U(c-c_*)+\delta$ is in $[N/10000,N-N/10000]^2$. All template points of a retained centre lie on the board for sufficiently large $N$ by $q^2=o(N)$. Different site indices give different sites. Indeed reducing the first coordinate before the map modulo $p$ determines the label and thus $t$, and the centre is then determined.

For a target $Z_{\rm board}$ write $Z=U^{-1}(Z_{\rm board}-\delta)+p c_*$. For a pair $t,u$ put $s=t+u$. The chord through $B_t+p c$ and $B_u+p c$ contains $Z$ precisely on the centre line

$$
                q(p c_y-Z_y)-s(p c_x-Z_x)=qtu.                   \tag{7}
$$

It admits integral centres exactly when the condition

$$
                          q Z_y-s Z_x+qtu=0\bmod p               \tag{8}
$$

holds, since $\gcd(q,s)$ divides the numerator after rearranging (7) and is prime to $p$. We use only pairs of exact gcd $\gcd(q,s)=d\in\mathcal D$. The primitive centre step is $e=(f,s/d)$, $f=q/d$. Its maximum norm and that of $Ue$ are comparable to $f$.

Use a positive physical slope if the two board coordinates of the target are in the same half of their respective intervals and a negative one otherwise. Require

$$
                   1/10\le |(q-2s)/(q-s)|\le30
$$

with this sign. If $t$ is fixed there is an interval of eligible $u$ of length at least $q/100$ within $[q/100,.74q]$. For positive sign use $u/q\in[.02,.05]$ for $t/q\le .375$ and $[.68,.73]$ otherwise. For negative sign take $s/q\in[.66,.69]$ in the first case and $[.81,.84]$ otherwise. If both parameters are free take both ratios in $[.05,.06]$ for positive sign and $[.35,.36]$ for negative sign.

The allowed real centre region intersects (7) in a segment of length $\asymp M$. For a lower bound the line in coordinates $pU(c-c_*)+\delta$ passes through $Z_{\rm board}-U B_t$. Take horizontal displacement between $N/100$ and $N/90$ towards the interior with the required slope. Each coordinate moves towards the interior by between $N/1000$ and $N/3$, up to the initial perturbation $o(N)$. The whole segment is in the retention square. Its preimage is in the centre box by the choice of $M$ and has length $\gg M$.

The restriction $r\mid c_x$ selects every $r$-th integral point on a line satisfying (8), since $r\nmid f$. All those points have the same group, given by the colour of the residue

$$
            b_{tu}=\frac{q Z_y-s Z_x+qtu}{pq}\bmod r.             \tag{9}
$$

Thus the number $n_{tu}$ of candidate centres for the pair in its group satisfies

$$
                        n_{tu}\asymp\frac M{r f}\ge p^{2/5},     \tag{10}
$$

and their step is $r e$. This use of the colour after imposing the first coordinate is why (8) need only be counted modulo $p$.

## 5. Choosing the colours and parameters

Set $a=Z_x/q,\ b=Z_y$ in $\mathbb F_p$. Then (8) becomes

$$
                      (t-a)(u-a)=a^2-b\bmod p.                 \tag{11}
$$

Call a target on the residue parabola when $a^2=b$. Such a target has a fixed parameter $t$ of label $a$ once the choices are made. Then $c'=(Z-B_t)/p$ is integral. Declare this target exceptional if $r\mid c'_x$. There are no other exceptions.

We claim the colours and parameters can be fixed so that for each nonexceptional target and each group there is a list of unordered pairs satisfying (8), the slope and exact gcd conditions and the required colour in (9), with

$$
            D_*:=M^{-1}\sum_{\{t,u\}} n_{tu}
                            \gg\frac{\tau(q)}{r\mathcal P}.       \tag{12}
$$

The exponent in this loss is independent of $A_3,A_4$. Different pairs in a list have distinct sums $s$. Off the residue parabola, they are disjoint in labels by (11), and a sum determines the product modulo $p$ and hence the unordered labels. On the residue parabola all pairs in the list have the same anchor $t$, and different centre lines meet only at $c'$, excluded by (6). These facts also show that in any one list there are $O(f)$ pairs per divisor $d$, by counting multiples $s$ of $d$ in the range.

### 5.1. Base pairs off the residue parabola

Fix the target and $d\in\mathcal D$. Inside the required intervals fix runs of $p$ consecutive integers $t/3,u/3$, each with margin at least $2Hp$ in these units. We first count the pairs satisfying (11) with $d\mid s$ and $(s/d,q/d)=1$, without imposing units on the individual parameters. There are $\gg p/(d\mathcal P)$ such base pairs with distinct labels.

Indeed for a squarefree product $w\mid q/d$ of primes up to $z$ with $w\le z^{C_s}$, the count for $dw\mid s$ and (11) is

$$
             \frac{p-1}{d w}+O(\sqrt p\log^2 p).                  \tag{13}
$$

To see this, average the phases $\exp(2\pi \mathrm i j(t+u)/(dw))$ over $0\le j<dw$. Each parameter interval is a system of representatives modulo $p$ in steps of three. For each phase, the function on $\mathbb F_p$ in either variable has normalized Fourier coefficients of absolute sum $O(\log p)$. Indeed reindexing the frequencies by multiplication by three, the geometric sum is bounded after normalization by $\min(1,(2p\|\xi-i/p\|)^{-1})$ for a fixed real $\xi$ and $0\le i<p$, where $\|\cdot\|$ is distance to the nearest integer. Sum this bound in $i$.

Parametrize (11) by $t=a+y,\ u=a+(a^2-b)/y$, $y\ne0$. In the Fourier expansion any two nonzero frequencies give a Kloosterman sum up to phase, bounded by $2\sqrt p$ by Weil's bound for prime-modulus Kloosterman sums [14]. Exactly one nonzero frequency gives $-1$ up to phase by orthogonality. The two zero frequencies contribute, after averaging phases, $(p-1)/p^2$ times the ordinary count of pairs with $dw\mid s$. That count is $p^2/(dw)+O(p)$ since the step three is a unit modulo $dw$. This proves (13).

Apply (5) to discard the primes of $q/d$ dividing $s/d$, with densities $1/\ell$. Its error is negligible by the upper cutoff in (4), since $q/p\le\mathcal P$ and $W/\log\log N\to\infty$. At most two equal labels occur by (11). This proves the base-pair bound.

### 5.2. Distributing the pairs among groups

Colour the residues modulo $r$ independently and uniformly by the $G$ group indices. Each colour has at least $r/(2G)$ residues with probability tending to one by the binomial tail bound. For every base pair just counted we can use the lifts

$$
           t_k=t+3kp,\qquad u_k=u-3kp,\qquad 0\le k<H.
$$

They preserve the sum and both labels. Each prime dividing $q$ excludes at most two residues of $k$ by the two unit conditions. By (5) at least $\gg H/(\log z)^{C_s'}$ lifts survive. Among them (9) is a quadratic function of $k$ with nonzero leading coefficient $-9p\bmod r$. Since $H<r$, its image has at least half as many distinct residues. Consequently the probability that any given colour is missing is at most

$$
                  \exp\left(-\Omega\left(\frac H{G(\log z)^{C_s'}}\right)\right).
$$

A union bound over the polynomially many targets, pairs and colours shows there is a colouring satisfying the size lower bounds and supplying every base pair with a valid lift of every colour. Fix it. For each requested colour and base pair designate one such lift.

Now choose independently for each label its sole parameter, uniformly among the valid lifts of the label in the full range $[0,3q/4]$ (multiples of three and units modulo $q$). There are $O(H)$ choices per label and at least one by (5). In one base list for one target and divisor, the ordered label pairs contain a matching of at least half their number by uniqueness of the partner and of the representatives, with only a possible reversal. Each pair in this matching realizes its designated lift with probability $\gg H^{-2}$, independently within the matching. Thus with failure probability $\exp(-p^{1/3})$ or less per instance there are $\gg p/(d\mathcal P)$ realized pairs for every fixed group, by Chernoff's bound and (4). Lists for different divisors are disjoint by the exact gcd. Summing (10) and using $p/q\ge1/\mathcal P$ proves (12) off the residue parabola.

### 5.3. Targets on the residue parabola

Condition on the chosen anchor $t$. Assume $r\nmid c'_x$. Then (9) reads

$$
                 b_{tu}=c'_y-(s/q)c'_x\bmod r .
$$

Within the allowed partner interval take $p$ consecutive integers $u/3$. For each residue of the desired colour, impose this equation and $d\mid s$. This fixes one class of $u/3$ modulo $rd$. In that class impose $(u,q)=1$ and $(s/d,q/d)=1$. If $\ell\mid d$ the first condition at $\ell$ is automatic, since $t$ is a unit there. Otherwise it removes one residue in the progression index. For $\ell\mid q/d$ the second removes one residue since $r,3$ are units there. Thus at most two residues per prime are forbidden, including when $\ell$ divides both $d$ and $q/d$. The progression has length $\asymp p/(rd)=p^{1/2+o(1)}$. By (5) and the colour counts there are $\gg p/(G d\mathcal P)$ eligible partners for the group before the random parameter choice.

Discard the anchor label. The remaining labels are distinct in the chosen interval and each realizes the specified partner independently with probability $\gg H^{-1}$. The same Chernoff and summation arguments give (12) with the same type of failure probability. All choices work simultaneously by a union bound, removing the conditioning on the anchor. Fix the parameters from now on.

## 6. Centre occurrences and the second moment

Take independently for each group a random permutation of $\{0,\ldots,M-1\}$ preserving the valuation $v_3$ of every difference. At each possible prefix of the low base-three digits of the input choose an independent uniform permutation of the next digit. The successive output digits in the same order define the desired permutation. Keep the graph points $c$ in that group satisfying (6) and the board retention condition. A given eligible centre occurs with probability $1/M$. After a consistent set $S$ of centre prescriptions in the same group an upper bound for prescribing another eligible centre $c$ is

$$
       \frac3M\left(1+\sum_{\alpha\in S}
          \sum_{\substack{D=3^i\le M\\c\equiv\alpha\bmod D}}D\right).
                                                                    \tag{14}
$$

Indeed for a compatible prescription use the longest input prefix shared with a previous input. The output must share that prefix with the corresponding output. The following digit could be forced, but subsequent digits have fresh uniform images. The bound includes an already prescribed centre too.

All centre lines (7) have slope $s/q$ with positive $3$-adic valuation, so each contains at most one centre from a given group. Moreover **no collinear triple of sites can use two sites at one centre**. A third parameter $v$ on the chord at $t,u$ satisfies $(v-t)(v-u)=0\bmod p$, so $v=t$ or $u$ as ordinary integers by the global choice of parameters. Its centre would lie on the same line of slope $s/q$ as the pair's centre. The first coordinates of both centres are zero modulo $r$, so the second coordinates agree modulo $r$ and the groups agree. The valuation property excludes the second centre.

At every potential site give an independent Bernoulli variable of mean $\rho$, independent also of the permutations. A site is active when its centre occurs and this variable equals one. Fix a nonexceptional target and one group list. A witness is a pair with one candidate centre. Let $Z_*$ count the witnesses with both sites active. We prove

$$
          \mathbb E Z_*=\rho^2D_*,\qquad
          \mathbb E Z_*^2\le \rho^2D_*+
                    (\log N)^{C_1}\rho^4(D_*+D_*^2)                \tag{15}
$$

for some absolute exponent $C_1$, independent of the group, lift, activation and thinning powers. The diagonal gives the first term in the second moment. Different centres on the same candidate line cannot occur. Different pairs use four distinct sites whenever both witnesses occur by the list properties in Section 5. Thus it suffices to bound the remaining joint centre contributions, before activations.

### 6.1. Two pairs at the same centre

This requires the target to be off the residue parabola. Fix one pair and write along its candidate line

$$
                 Z-pc=(X_0,Y_0)=B_t+j(f,s/d).
$$

The integer $j$ runs over a progression of step $pr$ up to sign by (10). If another pair $v,w$ uses the same centre, then

$$
   (qv-X_0)(qw-X_0)=X_0^2-q^2Y_0
            =(qt-X_0)(qu-X_0)=f^2 j\big(j-d(u-t)\big).
$$

The product is nonzero modulo $p$ because $X_0^2-q^2Y_0\equiv Z_x^2-q^2 Z_y\not\equiv0\bmod p$. Both factors at the left are divisible by $f$, so there are at most $2\tau(|j|)\tau(|j-d(u-t)|)$ possibilities.

On each individual progression the two divisor counts have bounded second moments up to an absolute logarithmic power. Here is a useful general observation. For integers of size $p^{O(1)}$ on a progression of $n\ge p^\lambda$ terms of step $pr$, with fixed $\lambda>0$, omit any zeros. Remove prime factors $p,r$ from the numbers at a logarithmic cost in their divisor functions. For a remaining number $m>0$,

$$
         \tau(m)^2\ll_\lambda
              \sum_{b\mid m,\ b\le\sqrt n}\tau(b)^{C_\lambda}.    \tag{16}
$$

To see this, group its prime factors at most $n^{1/4}$ into products, ending a product once it reaches $n^{1/4}$. Each product is at most $\sqrt n$. The number of such products and of remaining larger prime factors, counted with multiplicity, is bounded in terms of $\lambda$ and the absolute size exponent. Apply submultiplicativity and take the largest divisor count among the groups, including $1$. Each $b$ used here is prime to $pr$, and divides the stripped absolute value only if it divides the original signed term. Thus it occurs at most $n/b+1$ times. The resulting weighted harmonic sum up to $\sqrt n$ is at most the product of $1+O_\lambda(1/\ell)$ over primes $\ell\le\sqrt n$, a fixed logarithmic power by partial summation. This proves the assertion. Here $\lambda=2/5$ suffices.

Cauchy–Schwarz on the first pair's progression now gives at most $n_{tu}$ times an absolute logarithmic power possibilities. Weighting each centre by $1/M$ and summing gives the desired linear term in $D_*$.

### 6.2. Distinct centres

Use primes on the pair symbols for the second pair, and put $n=n_{tu}, n'=n_{t'u'}$, $l=\gcd(f,f')$. The chord parameterization gives $Z_x\equiv pc_x\bmod f$ and $Z_x\equiv pc'_x\bmod f'$. Consequently $l\mid c_x-c'_x$. By (6) also $r\mid c_x-c'_x$. Distinct graph points have different abscissas. Thus in a term of (14) requiring $c\equiv c'\bmod D$, only

$$
                          D\le M/(rl)                            \tag{17}
$$

is possible, since $D,r,l$ are pairwise coprime. The term with no congruence corresponds to $D=1$.

For a given $D$ there are at most

$$
             O\big((1+n\gcd(D,s-s')/D)(1+n'/D)\big)
$$

ordered centre choices. Indeed subtracting (7) for the two lines modulo $D$ forces the first abscissa into one class modulo $D/\gcd(D,s-s')$. Its step $rf$ is prime to $3$. The second abscissa has its whole class prescribed and has step $rf'$.

Weighting by $O(D/M^2)$ and summing the powers in (17) gives a bound

$$
           \ll \frac{\log M}{M^2}
                \left(nn'+ n\,3^{v_3(s-s')}+\frac M{r l}\right).
$$

The first term gives $O(D_*^2\log M)$ in total. For fixed $s$ the other sums $s'$ are distinct with $0<|s-s'|\le2q$, so $\sum_{s'}3^{v_3(s-s')}\ll q\log M$. Thus the second term totals $O(D_*\log^2 M)$ since $q\le M$. For the last term use the $O(f)$ pairs per divisor in Section 5 and

$$
          \frac{ff'}{\gcd(f,f')}=\frac{q}{\gcd(d,d')}.
$$

The contribution is

$$
          \ll\frac{q\log M}{Mr}
                     \sum_{d,d'\in\mathcal D}\frac1{\gcd(d,d')}
           \le\frac{q\log M}{Mr}\tau(q).
$$

By (12) the last expression is at most $D_*^2\log M$ for large enough $A_4$. Indeed $D_*\gg \tau(q)/(r(\log N)^C)$ with $C$ depending only on $A_1,A_2$. It suffices to take $A_4>2C+2$. This proves (15), with an absolute exponent for the resulting bound.

In particular once $\rho^2D_*\ge1$ and $D_*\ge1$, the probability that $Z_*\ge\rho^2D_*/2$ is at least an absolute inverse logarithmic power. These events are independent across groups before deletions.

## 7. Bounding the loss from deleting triples

Every collinear triple uses three distinct centres by Section 6. Reduction modulo $p$ forces a repeated parameter, because three different labels on the residue parabola have nonzero determinant. For each collinear triple of active sites mark both members of every pair with the same parameter. Delete all marked sites simultaneously. The survivors form a cap.

We need a bound valid under earlier prescriptions. Fix a list for a target in a fresh group $J$. Prescribe at most $(\log N)^{C_2}$ centre occurrences and successful activations in other groups, for a fixed $C_2$, assuming consistency. A deletion certificate for an active witness consists of an oriented endpoint $(t,c)$ and two more active sites $(t,c_1)$ and $(v,c_2)$ making a collinear triple at three distinct centres. Count both orientations. Let $E_J$ count active witnesses with at least one certificate, and let $C_J$ count all active witness and certificate combinations, with multiplicity. Under any such conditioning,

$$
         \mathbb E E_J\le\mathbb E C_J\le
                 \rho^2D_*\,\mathcal P\,(\rho+p^{-1/3}).          \tag{18}
$$

The logarithmic exponent may depend on $C_2,A_1,A_2$, independently of $A_3,A_4$. We count the individual positive prescriptions in $C_J$. This permits successive conditioning when taking expectations of products. We can also restrict the sum to certificates avoiding any specified outside groups.

If both other active sites are already prescribed, their fixed line meets the line through $Z$ of this witness pair in at most one site, unless the two lines coincide. Coincidence would give a third site on a same-centre chord, already excluded. Along the candidate centres of the fixed pair the witness endpoint moves injectively on that line. Thus by (10) such certificates contribute at most $\rho^2D_*\mathcal P p^{-2/5}$. Every other certificate pays at least one additional independent activation factor $\rho$. It remains to bound the expected centre counts for those certificates.

### 7.1. Reducing to two arrays

Fix the witness centre $c$ for now, condition on it and fix the groups of the two other sites, allowing them also to be $J$. Apply (14) to $c_1,c_2$ in that order. We need to count candidates with

$$
                c_1\equiv A\bmod d_1,\qquad
                c_2\equiv B'\bmod d_2,
$$

where each $d_i$ is a power of $3$ up to $M$, with weight $O(d_1d_2/M^2)$. A modulus one can mean no reference. The references can be earlier centres within the relevant group, possibly $c$, or for $B'$ also $c_1$. There are at most $\mathcal P$ choices of references and moduli. Write $R_i=M/d_i$.

Use $Y'=(a,b)=c_2-c_1$ if the reference $B'$ is $c_1$ and $Y'=c_2-c$ otherwise. This fixes one class for $Y'$ modulo $d_2$ independently of $c_1$. We can enlarge its box to $[-M,M]^2$. The two nonzero vectors which must be parallel are

$$
          c_1-c,\qquad
          V(v,Y')=\big(q(v-t)+p a,\ v^2-t^2+p b\big).            \tag{19}
$$

The resonance

$$
                     R_t(Y')=q^2 b-2tqa+p a^2=0
$$

cannot occur. It would force $q\mid a$. Indeed at $\ell^j\parallel q$ if the valuation of $a$ were less than $j$, the last term would have strictly smaller valuation than the other two. Also $r\mid a$ by (6), and $|a|\le M<rq$ by $M/q\le\mathcal P$. Thus $a=0$ and then $b=0$, contradicting distinct centres.

Let the primitive direction have height in $[h,2h)$, taking dyadic $h\le M$. Each direction permits at most two choices of $v$. One is $t$. Otherwise reduction of the determinant with $V$ modulo $p$ shows the first coordinate of the direction is a unit modulo $p$, and determines $v+t\bmod p$. This determines $v$. For a fixed direction and $v$, each array has at most $O(1+R_i/h)$ choices, by the primitive step on its line and the prescribed congruence class.

If the first reference is the current $c$, sum the weights $d_1$ over these terms immediately for each direction. The first difference is a nonzero integer multiple $j$ of the primitive vector, with $|j|\ll M/h$. The sum of the weights is $O((M/h)\log M)$ since $\sum_{1\le j\le L}3^{v_3(j)}\ll L\log(2L)$. Thus in counting by directions we may replace this case by $R_1=M$ with an extra logarithmic factor, even if $Y'$ was rebased at $c_1$. The second array was enlarged independently of $c_1$.

Our goal is at most $\mathcal P R_1R_2$ choices, or this bound on average over the witness centre. If both $R_i\ge h$, sum over $O(h^2)$ directions. If $R_1\le R_2$ and $R_1<h$, the $O(R_1^2)$ first choices fix the direction, leaving $O(1+R_2/h)$ possibilities each up to constants. These cases prove the bound. If $R_2<\min(h,R_1)$ it suffices to show

$$
        \#\{(v,Y')\}\ll\mathcal P R_2\min(h,R_1)                 \tag{20}
$$

before counting the first array along the resulting direction. The case $v=t$ already costs at most $O(R_2^2)$.

### 7.2. A divisor estimate and the short directions

For fixed $Y'$ let $g=\gcd(V_x,V_y)>0$. It divides $pR_t(Y')$ by the identity

$$
       q^2 V_y=V_x^2+(2tq-2pa)V_x+p R_t(Y').
$$

For each such $g$, the conditions on $v$ permit at most $\tau(g)$ classes modulo $g$. Use the first component for prime powers away from $q$. At prime powers dividing $g$ supported on primes of $q$ use the quadratic second component. The primes are odd and $v$ is a unit, so each of at most two roots at the prime lifts uniquely by the elementary binomial expansion. As $|V_x|\ll M g$, the permitted interval has length $O(M g/q)$. Consequently the number of possible $v$ is

$$
                  \ll(1+M/q)\tau(|p R_t(Y')|)^2=p^{o(1)}.       \tag{21}
$$

Here and below $\tau(n)=n^{o(1)}$ follows by treating finitely many small primes separately and using $j+1\le\ell^{\epsilon j}$ at larger primes.

For $R_2\ge p^\eta$ with $\eta>0$ fixed, the mean of the divisor square in (21) over the second array, putting zero at the resonance, is bounded by a logarithmic power. To see this, remove the factor $p$ by submultiplicativity, strip the powers of $3$ at logarithmic cost, and apply (16) with $n=R_2$ and $\lambda=\eta$. For any $3\nmid b_0$, $b_0\le\sqrt{R_2}$, the fraction of the enlarged array satisfying $b_0\mid R_t(Y')$ is at most an absolute constant times a product of local densities. Indeed the progression step $d_2$ is invertible there, so each residue per coordinate has at most $O(R_2/b_0)$ representatives. Apply the Chinese remainder theorem. At $\ell^i\parallel b_0$ with $\ell\nmid q$ the local density is $\ell^{-i}$ since one can solve for $b$. At $\ell^j\parallel q$ it is at most $\ell^{-\lceil i/2\rceil}$ for $i\le 2j$ by the valuation argument in Section 7.1. For $i>2j$ first require $\ell^j\mid a$, then divide by $\ell^{2j}$ and solve uniquely for $b$ modulo $\ell^{i-2j}$. This gives density $\ell^{-i+j}$. All estimates are at most $\ell^{-\lceil i/2\rceil}$. Summing the majorants from (16) now costs a product of $1+O_\eta(1/\ell)$ over primes, as required. Therefore (20) holds in this range.

For $h\le p^{1/100}$ there is a separate short-direction bound for each $Y'$. Write the primitive direction as $(x,y)$, take $v\ne t$, and put $k=(q y-(v+t)x)/p$, an integer by reduction modulo $p$. Then $k(v-t)=xb-ya$ by (19), so $[x:y:k]$ lies on the conic

$$
                q y k-2t xk-p k^2-b x^2+a xy=0.
$$

The symmetric matrix has determinant $R_t(Y')/4\ne0$. There are at most four such projective points. In fact all coordinates have size $O(h\mathcal P)$, and any five distinct points determine the conic uniquely. For each point, the product of two lines pairing the other four vanishes on those four alone since no three are collinear. This proves independence of the five evaluation rows on the six quadratic monomials. The signed five-row minors would give an integral coefficient vector of size $O((h\mathcal P)^{10})$. This is impossible since the displayed equation includes the coprime coefficients $q,-p$ and hence its primitive vector already has norm at least $p$. A projective point determines the direction, so this proves (20) also for short directions.

Take $\epsilon=1/1000,\ \eta=\epsilon/2$. If $h>p^{1/100}$, $R_2<p^\eta$ and $R_1\ge p^\epsilon$, the pointwise estimate (21) times $O(R_2^2)$ suffices for (20). Thus it remains to treat only

$$
                          R_2<R_1<p^\epsilon.                    \tag{22}
$$

### 7.3. Averaging the two short arrays along a witness line

In (22) the first reference must be external, since the case of the current $c$ was summed with effective $R_1=M$. Thus $c_1$ has $O(R_1^2)$ choices independent of the moving witness centre $c$. Write $c=c_0+j r e$ along the witness line, taking $c_0$ among its candidate centres and letting $j$ run over the corresponding consecutive integers. Each $c$ has probability $1/M$ in the fresh group.

Put $A=B_t+p c_1$, $W_0=B_t+p c_0$ and $w=W_0-A$. If $A$ lies on the witness line, no simultaneous realization is possible by the same-centre exclusion in Section 6. Thus $\Gamma=e_x w_y-e_y w_x\ne0$. If $c_2$ is referenced at $c$, take $Y'=c_2-c$. Otherwise take $Y'=c_2-c_1$, irrespective of the earlier choice of base. In both cases, for fixed $c_1$ there are $O(R_2^2)$ choices of $Y'=(a,b)$ independent of $j$. In the new coordinates $Y'$ is still a difference of two distinct eligible centres, so $R_t(Y')\ne0$ by Section 7.1. The third site's difference from the chosen base site, which is one of the two sites with parameter $t$, is

$$
  (L_v,Q_v)=(qv+\alpha,v^2+\gamma),\qquad
  \alpha=pa-qt,\qquad \gamma=pb-t^2 .
$$

Write $G(v)=e_x Q_v-e_y L_v$. Collinearity requires $\det(w+jpr e,(L_v,Q_v))=0$. Multiply by $e_x$ and use polynomial division without denominators to get

$$
 \begin{aligned}
 (w_x+jpr e_x)G(v)&=\Gamma L_v,\\
 q^2G(v)&=L_v\big(e_x(qv-\alpha)-q^2 e_y\big)+e_x p R_t(Y').
 \end{aligned}
$$

Consequently

$$
 G(v)\big(\Gamma q^2-(w_x+jpr e_x)(e_x(qv-\alpha)-q^2e_y)\big)
          =\Gamma e_x p R_t(Y')\ne0.
$$

The right side is fixed and of size $p^{O(1)}$. There are only $p^{o(1)}$ signed divisors. Each value of $G(v)$ allows at most two $v$, as $e_x=f>0$, and each $v$ fixes $j$. This gives at most $p^{o(1)}$ possibilities for $(v,j)$ even if the first coordinate of $w+jpr e$ vanishes.

Weighting these counts by $d_1d_2/M^2$ from (14) and averaging over $j$ gives at most

$$
        \frac1{R_1R_2}\frac{O(R_1^2 R_2^2)p^{o(1)}}{n_{tu}}
                      \ll p^{-2/5+2\epsilon+o(1)}
$$

by (10). This bound absorbs every logarithmic multiplicity. Together with the counts in Sections 7.1–7.2, summation over references, groups, dyadic heights and moduli proves (18). The argument counts indicators of individual compatible positive prescriptions throughout. It only uses outside groups occurring in the certificate or the given conditioning.

## 8. Preserving coverage and completing the cap

Take $m=\lceil100\log N\rceil+\lceil(\log N)^B\rceil$. Choose $A_1$ large enough that (15), the second moment inequality and independence between groups give at least $2m$ groups with $Z_*\ge\rho^2D_*/2$ except with probability $o(N^{-5})$ at each fixed nonexceptional target, using the binomial tail bound. Here we require $\rho^2D_*\ge1$ in each list. Choose $A_2$ as in Section 4. Next take the allowance in (18) to exceed $10m$, and fix $A_3$ so its factor $\mathcal P(\rho+p^{-1/3})$ is at most $(\log N)^{-(A_1+30)}$. Lastly fix $A_4$ sufficiently large both for Section 6.2 and to ensure $\rho^2 D_*\ge1$ by (12).

Suppose some $m$ of the initially successful groups lose every active witness. In each choose one certificate for each active witness. Independently sample one active witness uniformly from each of these groups. Draw arrows from a sampled group to the other sampled groups used by its chosen certificate. Outdegree is at most two. The undirected graph has an independent set of size at least $m/5$, since every induced subgraph has average degree at most four, so deleting a minimum-degree vertex and its neighbours costs at most five vertices.

Put $k=\lfloor m/5\rfloor$. Some fixed subset $I$ of $k$ groups has probability at least $2^{-m}$ of being independent under this sampling. For each $j\in I$ let $E_j^I$ count the active witnesses having a deletion certificate avoiding all groups in $I\setminus\{j\}$. With $D_{*,j}$ from its list the independent sampling implies

$$
                   \prod_{j\in I}E_j^I
                         \ge 2^{-m-k}\prod_{j\in I}\rho^2D_{*,j}.
                                                                    \tag{23}
$$

For fixed $I$ the expectation of the left side is at most

$$
                (\log N)^{-(A_1+30)k}
                              \prod_{j\in I}\rho^2D_{*,j}.
$$

Indeed use (18) successively, replacing each factor by the nonnegative sum of certificate indicators with the same exclusions. Conditional on any earlier terms of positive probability the next witness group is still fresh. Each preceding term has added at most three centre and four activation prescriptions within the stated allowance. Induction on the remaining number of factors gives the bound even when many certificates use the same outside groups.

There are at most $G^k$ choices of $I$. Markov's inequality and the union bound in (23) give probability $o(N^{-5})$ of this loss event per target. Therefore some realization leaves witnesses in at least $m$ groups at every nonexceptional target after deletions. Pairs in different groups use distinct centres and hence distinct sites. The estimate for physical primitive height follows from Section 4.

At most $1+M/r$ abscissas are available to each group by (6), with at most one centre at each. There are $p$ parameters, so the cap has size at most $G p(1+M/r)\ll GN/r$ even before deletions. For an exceptional target the vector $Z$ satisfies

$$
               Z\equiv B_t\bmod p,\qquad
               Z_x\equiv qt\bmod pr
$$

for one of the $p$ parameters. Its first coordinate therefore lies in at most $p$ classes modulo $pr$ and an interval of length $O(N)$. Their level sets in board coordinates give $O(p+N/r)=O(N/r)$ lines. There are at most $O(1+N/p)$ options for the second coordinate per line, hence $N^{3/2+o(1)}$ exceptional sites at most.

Greedily extend the surviving cap until it is maximal. All additional sites are exceptional, since all other targets were covered. At most two sites per exceptional line may be used. Partition by retained centre, and use one-point parts for additional sites. The witnesses persist and each pair is on one translated, affinely transformed parabola. Formula (3) and the choice of $r$ now prove (1) and both quantitative properties of Theorem A.

## 9. What within-conic secants can cover

We prove Theorem B by establishing an upper bound for a single pivot $P_0\in\mathcal C\cap G_N$ on a nondegenerate real conic $\mathcal C$,

$$
 \sum_{P\in(\mathcal C\cap G_N)\setminus\{P_0\}}
                  \frac1{h(P,P_0)}\ll\Delta(\sqrt N).
 \tag{24}
$$

The implied constant is absolute. Indeed, once (24) is proved, sum over the pivots in each part and divide by two. A secant of height $h$ covers at most $2N/h$ sites. This proves (2). For ellipses and hyperbolas the sum in (24) is much smaller. For parabolas the distribution of an exact gcd will cancel a logarithmic loss from summing over scales.

### 9.1. Divisors and an integral model

For the preliminary reductions in Sections 9.1–9.3 write $n=N$ for the board side and $L=\log n/\log\log n$. We use the following elementary estimates. Here $\tau(m)$ counts positive divisors. For positive integers $m\le n^{c+o(1)}$ with fixed $c>0$,

$$
 \tau(m)\le \exp\big((c\log 2+o(1))L\big).
$$

Indeed primes at most $y=\log n/(\log\log n)^3$ contribute $O(y\log\log n)=o(L)$ to the logarithm of the number of choices. There are at most $(c+o(1))L$ larger prime factors counted with multiplicity. Each subset gives at most one divisor. In particular $\tau(m)=\exp(o(L))$ for $m\le n^{o(1)}$.

The same argument shows that among the divisors of any $m\le n^{O(1)}$, only $\exp(o(L))$ are at most $n^{o(1)}$. They use $o(L)$ of the $O(L)$ large prime factors, so apply $\binom Ms\le(eM/s)^s$.

If there are fewer than five sites on the conic all upper estimates are immediate. Otherwise choose five sites. The evaluation matrix on $1,X,Y,X^2,XY,Y^2$ has rank five. Indeed for each site the other four can be paired, and the product of the two lines through the pairs vanishes on the four but not at the given site. The signed minors therefore give an integral equation of the conic with coefficients bounded by $n^{O(1)}$, with an absolute implied exponent.

After translating the pivot to the origin, write this equation as

$$
 gQ(X,Y)+\lambda_1 X+\lambda_2 Y=0 ,
$$

where $g>0$ is integral and $Q$ is a primitive integral binary quadratic form, meaning its three coefficients have common gcd one. The linear part is nonzero by nonsingularity. Also

$$
 R_0=Q(-\lambda_2,\lambda_1)\ne0
$$

because otherwise a whole line through the origin lies on the conic. This integer is polynomially bounded in $n$.

If the displacement to a second point is $jv$, where $j$ is a positive integer and $v$ primitive, then $g j Q(v)=-\lambda\cdot v$. Thus $Q(v)\ne0$ and

$$
                         Q(v)\mid R_0.                          \tag{25}
$$

Indeed modulo $|Q(v)|$ the vector $(-\lambda_2,\lambda_1)$ has zero determinant with $v$, so is a scalar multiple of $v$ over that residue ring, since $v$ extends to a unimodular basis. Now use homogeneity.

### 9.2. Representations by a binary quadratic form

Let $Q(X,Y)=A X^2+BXY+CY^2$ have nonzero discriminant. If its integral coefficients, a nonzero integer $m$, and the coordinate bounds for $X,Y$ have absolute values at most $n^{O(1)}$, then $Q(X,Y)=m$ has at most $\exp(O(L))$ integral solutions within the bounds. If the coefficients and $|m|$ are $n^{o(1)}$, the estimate improves to $\exp(o(L))$, still allowing polynomial coordinate bounds.

For $A=C=0$ this is the divisor estimate. Otherwise exchange the variables if necessary so $A\ne0$. Write $B^2-4AC=f^2 D$ with $D$ a nonzero signed squarefree integer. The injective substitution $x=2AX+BY$, $y=fY$ gives

$$
 x^2-Dy^2=4Am=N_*.
$$

For $D=1$ use $(x-y)(x+y)=N_*$. Otherwise separate the positive gcd of $x,y$, at most $\tau(|N_*|)$ choices. After division write $x,y$ again for the coprime integers and $N'$ for their nonzero norm, a divisor of $N_*$.

Now $y$ is a unit modulo $|N'|$ by coprimality. Thus $x\equiv r y\bmod |N'|$ for one of at most $4\cdot 2^{\omega(|N'|)}$ roots of $r^2\equiv D\bmod |N'|$. Here $\omega$ counts distinct prime divisors. Use the unique class for modulus one. At a prime dividing $D$, squarefreeness forbids powers at least two, and there is at most one root modulo the prime. For an odd prime outside $D$, factoring the difference of squares of any two roots shows they agree up to sign modulo the prime power. At powers of two with $D$ odd there are at most four roots, since one of the sum and difference of two odd roots has valuation exactly one. Small moduli follow directly.

Two solutions in the same class have quotient in $\mathbb Z[\sqrt D]$ of norm one. Indeed both integer coefficients of $(x_1+y_1\sqrt D)(x_2-y_2\sqrt D)$ are divisible by $N'$ by the congruence defining $r$. For $D<0$ there are at most four such units. For $D>1$ both the real absolute value of $x+y\sqrt D$ and its reciprocal are polynomially bounded, the latter since its norm is a nonzero integer. Two distinct absolute values in the same class differ by a factor at least two, since a real norm-one unit of absolute value greater than one has integer rational part of absolute value at least two. Thus there are $O(\log n)$ solutions per class, counting signs.

This proves both estimates by Section 9.1.

### 9.3. Short directions on every conic

For each fixed $C_1>0$, set $H=\exp(C_1L)$. We claim

$$
             \sum_{P:\ h\le H}\frac1h\le\exp(o(L)).             \tag{26}
$$

Take $r=\lceil(\log\log n)^{1/3}\rceil$. Fewer than $r$ directions suffice for (26), so suppose at least $r$ occur and choose $r$ of them, with primitive vectors $v_i=(x_i,y_i)$. Put $m_i=|Q(v_i)|$. For any three, $\gcd(m_i,m_j,m_k)$ divides the determinant of the three rows

$$
 (x_i^2,x_i y_i,y_i^2),\quad (x_j^2,x_j y_j,y_j^2),\quad
 (x_k^2,x_k y_k,y_k^2).
$$

Indeed apply the adjugate to the three signed values and use primitivity of the coefficient vector of $Q$. The determinant is, up to sign, the product of the three pairwise determinants. Hence its absolute value is positive and at most $8H^6$.

By (25),

$$
 \prod_i m_i\le |R_0|^2\prod_{i<j<k}\gcd(m_i,m_j,m_k)
           \le |R_0|^2(8H^6)^{\binom r3}.
$$

At each prime the two largest valuations are bounded using $|R_0|^2$. The remaining valuations are accounted for by the triples containing the two largest indices and one further index. Thus the logarithm of the third smallest $m_i$ is at most

$$
 \frac{2\log|R_0|+\binom r3\log(8H^6)}{r-2}=o(\log n).
$$

Solving the three equations for the smallest values shows that the coefficients of $Q$ are $n^{o(1)}$, since the minors are $O(H^4)$ and the determinant is a nonzero integer.

Now every direction of height at most $H$ has $|Q(v)|\le n^{o(1)}$. Section 9.1 bounds the number of such signed divisors of $R_0$ by $\exp(o(L))$. For nonzero discriminant, Section 9.2 gives at most $\exp(o(L))$ directions per value. For zero discriminant, each nonzero value lies on at most two affine lines in the plane of direction vectors. A line contains $O(J)$ integer vectors of norm at most $J$ for $J\ge1$ by unit spacing. Their total reciprocal height up to $n$ is $O(\log n)$ by dyadic summation. This proves (26).

For nonzero discriminant the count of **all** directions is at most $\exp(O(L))$ by (25), the unrestricted divisor bound and Section 9.2. Thus choosing $C_1$ sufficiently large makes the contribution from heights above $H$ negligible. Thus (24) holds for ellipses and hyperbolas by Section 2, with room to spare.

### 9.4. Comparing prime factors with the maximal divisor function

Set $Y=\sqrt N$, $V=\log\log Y$. Repeat the optimization in Section 2, now including **all** primes, and order the increments $(\ell,j)$, $j\ge1$, by decreasing

$$
                         \frac{\log(1+1/j)}{\log\ell},
$$

breaking ties arbitrarily. Starting at one, multiply by $\ell$ for each successive increment, stopping immediately before the first increment which would exceed $Y/(\log Y)^2$. Call the product $q$. Write the ratio of the next increment as $\theta=\log2/\log z$.

For $\alpha_j=\log(1+1/j)/\log 2$ all increments with $\ell<z^{\alpha_j}$ have been included, and none with $\ell>z^{\alpha_j}$. In particular first powers contribute $(1+o(1))z$ to $\log q$ by the prime number theorem. Higher increments contribute $O(z^{\alpha_2}(\log z)^2)=o(z)$ since $j=O(\log z)$. The next factor is at most $z$. Hence $z\sim\log Y$, $\theta\asymp1/V$, $q\in[Y/(\log Y)^4,Y/(\log Y)^2]$. For each prime $\ell$ define

$$
                B_\ell=\max_{a\ge0}(a+1)\ell^{-a\theta},
$$

using integer exponents. This equals one for $\ell>z$. The ordering of the increments shows

$$
     \tau(q)=q^\theta\prod_\ell B_\ell\le\Delta(Y)
                   \le Y^\theta\prod_\ell B_\ell\ll \tau(q),      \tag{27}
$$

since $(Y/q)^\theta=O(1)$. Also
$\log\Delta(Y)\sim (\log2)(\log Y)/V$ by counting the first powers. If $\ell\le z$ then

$$
                 B_\ell\gg(\theta\log\ell)^{-1}
$$

by taking $a=\lfloor1/(\theta\log\ell)\rfloor$.

We use

$$
          \prod_{\ell\le z,\ \ell\ \mathrm{prime}}
                        (1-1/\ell)\asymp1/\log z .                \tag{28}
$$

For completeness the inverse product is at least $\sum_{m\le z}1/m$. For its upper bound compare each factor with $(1-\ell^{-1-1/\log z})^{-1}$. The logarithm of the ratio is $O(\log\ell/(\ell\log z))$, summing to $O(1)$ by partial summation of the prime counting bound. The product of the comparison factors is bounded by $\sum_{m\ge1}m^{-1-1/\log z}=O(\log z)$.

### 9.5. The exact local density

For integers $A,B,D$ with $D>0$ and $\gcd(A,B,D)=1$, define

$$
   \Lambda(D)=\frac1D
         \sum_{\substack{t\bmod D\\D\mid t(At+B)}}\gcd(D,At+B),
      \qquad F(m)=\sum_{d\mid m}\frac{\varphi(d)}d ,
$$

suppressing the dependence of $\Lambda$ on $A,B$. We prove

$$
         \Lambda(D)\ll \frac{\Delta(Y)}{V}
                           \left(\frac D N\right)^{\theta/2}.     \tag{29}
$$

By the Chinese remainder theorem $\Lambda(D)$ is the product of the local quantities $\Lambda(\ell^s)$ at exact prime powers in $D$. Put $\Lambda(1)=1$. If $\ell\mid A$ then $B$ is a unit there and the local factor is $\ell^{-s}$. Otherwise substitute $x=At\bmod\ell^s$, and let $b=v_\ell(B)$ with $b=\infty$ for $B=0$. The factor is

$$
     \Lambda(\ell^s)=
     \begin{cases}
       F(\ell^{\lfloor s/2\rfloor}),&2b\ge s,\\
       F(\ell^b)+\ell^{2b-s},&2b<s .
     \end{cases}                                                   \tag{30}
$$

Indeed the congruence is $x(x+B)=0\bmod\ell^s$. In the first case its solutions are exactly the multiples of $\ell^{\lceil s/2\rceil}$. The numbers $x+B$ run over the same multiples and give the displayed density by $\sum_{u\bmod m}\gcd(m,u)=m F(m)$. In the second case the smaller of the two valuations is at most $b$, hence the larger at least $s-b>b$. Thus either $x$ or $x+B$ is a multiple of $\ell^{s-b}$, giving two disjoint classes. The class where $x+B$ is such a multiple contributes $F(\ell^b)$. The other has $\ell^b$ terms of gcd $\ell^b$ each.

Writing $a=\lfloor s/2\rfloor$, we have $F(\ell^a)=1+a(1-1/\ell)$. The local factor is at most $F(\ell^a)+1/\ell$. For even $s$ it is at most $F(\ell^a)$ itself, since in the second case $b\le a-1$ and $\ell^{2b-s}\le1/\ell^2\le1-1/\ell$. For $\ell>z$ this gives

$$
                     \Lambda(\ell^s)\ell^{-s\theta/2}\le1.
$$

Indeed for even $s$ use $B_\ell=1$. For odd $s$ use $2^{-a-1/2}(a+1+1/\ell)\le1$ for $\ell\ge5$. For every prime $\ell\le z$, including $s=0$, we have

$$
  \Lambda(\ell^s)\ell^{-s\theta/2}
             \le (1-1/\ell) B_\ell+2/\ell
             \le (1-1/\ell)B_\ell
                          \exp(O(\theta\log\ell/\ell)).
$$

The last exponential factors have bounded product by $\theta\log z=\log2$ and partial summation. Thus $\Lambda(D)D^{-\theta/2}\ll(\prod B_\ell)/V$ by (28). Apply (27) and $Y^2=N$ to obtain (29).

### 9.6. Applying the density to a parabola

Write $L(N)=\log N/\log\log N$. By Section 9.3 the nonparabolic case has weight $\exp(o(L(N)))$, and the same bound holds on every conic for heights up to $H=\exp(C_1 L(N))$ for any fixed $C_1>0$. Both are $o(\Delta(Y))$ by (27).

Consider a parabola with at least five lattice sites. Its integral quadratic part has rank one. Choose a primitive generator $a_0$ of its kernel. We have $M_0=\|a_0\|_\infty\le N^{O(1)}$ by the coefficient bound. Complete $a_0$ to a unimodular basis $a_0,b_0$ with $\|b_0\|_\infty=O(1+M_0)$ by Bézout's identity. In these coordinates the quadratic term depends only on the coordinate of $b_0$, and the linear term in the coordinate of $a_0$ is nonzero by nondegeneracy. Thus the displacement from the pivot is $t b_0+u a_0$, where

$$
    D u=A t^2+B t,\qquad
    \gcd(A,B,D)=1,\quad D>0,\quad A\ne0 .
$$

All coefficients are polynomially bounded in $N$ with absolute exponents. Put $w_t=D b_0+(At+B)a_0$, $d_t=\gcd(D,At+B)$. By unimodularity the coordinate gcd of $w_t$ is $d_t$. The primitive height is $\|w_t\|_\infty/d_t$. In any nonempty dyadic shell $R\le\|w_t\|_\infty<2R$, the parameters lie in an interval of length at most

$$
     U=\min\left(\frac{4R}{|A|M_0},\frac{2ND}{R}\right),
                        \qquad R\ge D/(4M_0).
$$

The first estimate follows by differencing the $w_t$ in the shell, the second by the displacement $(t/D)w_t$, and the lower bound on $R$ by taking the determinant with $a_0$. There are $O(\log N)$ shells.

For an occurring $d=d_t$ write $e=D/d$. Count the integers in the interval with $e\mid t$ and $\gcd(D,At+B)=d$. By Möbius inversion the count is at most the interval length times its density modulo $D$, plus $O(\tau(e))$. Indeed each term imposes $e\mid t$ and $dj\mid At+B$ for one $j\mid e$, giving at most one class modulo $\operatorname{lcm}(e,dj)$ since $\gcd(A,dj)=1$ whenever solvable. Also $D\mid t(At+B)$ is equivalent to $e\mid t$ at exact gcd $d$.

Restrict to $d$ occurring in the shell with a height above $H$. Then $d/R\le2/H$ and the weight of each such point is at most $d/R$. On summing over $d$ the total weight in these heights in the shell is bounded by

$$
                    \frac UR\,\Lambda(D)+O(\tau(D)^2/H).
$$

The errors sum to $o(1)$ by taking $C_1$ sufficiently large, since the elementary divisor bound of Section 9.1 gives $\tau(D)\le\exp(O(L(N)))$.

It remains to sum the main terms. Write $w_R=U/R$ and $T=|A|M_0$. From $R\ge D/(4M_0)$ and $M_0\le T$,

$$
        w_R\le\min(4/T,2ND/R^2),\qquad
        \sum_R w_R^s\ll T^{-s}
              \big(1+\log_+(NT^3/D)\big)\quad(s=1,1/2),         \tag{31}
$$

where $\log_+ x=\max(0,\log x)$. Indeed sum the constant branch until $R$ reaches order $\sqrt{NDT}$, then a geometric series.

When $D\le N$, (31) for $s=1$ yields $\sum_R w_R\ll1+\log(N/D)$. The product of this with $(D/N)^{\theta/2}$ is $O(1/\theta)=O(V)$, cancelling the denominator in (29). When $D>N$, the inequalities $D\le4M_0 R$, $M_0\le4/w_R$ and $R^2\le2ND/w_R$ imply $D/N\le512 w_R^{-3}$. Thus $w_R (D/N)^{\theta/2}\ll w_R^{1/2}$ once $\theta\le1/3$, because $w_R\le4$. By (31) with $s=1/2$ the sum is $O(1)$. This proves (24).

### 9.7. Lower bound at every pivot

Use the all-primes $q$ from Section 9.4 and $T_0=\lfloor\sqrt{N-1}\rfloor$. All the sites

$$
                    (q(T_0+t),t^2),\qquad -T_0\le t\le T_0 ,
$$

lie on one upright parabola in the board for large $N$. At each pivot $t$, as $u$ ranges over the interval, $t+u$ covers at least one of $[1,T_0]$ and $[-T_0,-1]$. Apart from the excluded $u=t$ the primitive height is

$$
                    \frac{\max(q,|t+u|)}{\gcd(q,t+u)}.
$$

Omitting that one index costs at most one in the weighted sum. For each full block $jq+1,\ldots,(j+1)q$ of absolute sums in the covered interval the lower estimate for weight before this omission is $F(q)/(j+1)$ by the gcd identity in Section 9.5. Hence the weight is

$$
   \ge F(q)\sum_{1\le j\le\lfloor T_0/q\rfloor}\frac1j-1
          \gg V F(q).
$$

Each prime-power factor of $F(q)$ is at least the corresponding factor of $\tau(q)$ times $1-1/\ell$. Thus (27)–(28) give $V F(q)\gg\Delta(Y)$ as desired. Summing and dividing by twice the number of pivots gives the same order for unordered pair energy per site. This proves the sharpness assertion of Theorem B.

## 10. Primitive directions on polynomial boards

We turn to the unrestricted lower bound in (1). The parameters for Sections 10–15 are independent of the construction above. All degrees below are total degrees. The ground field for irreducibility is $\mathbb Q$. Write $S$ for a cap of $k$ integer sites in $[0,N)^2$, and $A_S(H)$ for the number of ordered distinct pairs with primitive height at most the positive integer $H$. For $x\ne y$ put $g(x,y)=\gcd(|y_1-x_1|,|y_2-x_2|)$. The primitive step is $(y-x)/g(x,y)$ and its maximum norm is the height.

The proof concerns arbitrary integer caps. The names in code font identify the corresponding results in the Lean supplement. Appendix A gives the elementary form of Bézout and the two determinant arguments used below.

### The scales

Choose $R$ with $k\le R^4\le16k$. Work with $R\le N\le R^B$ for a fixed integer $B\ge10$. For a maximal cap a preliminary covering estimate gives $N\le k+2k^2$, so $B=10$ works for large $N$. For $N\le k^b$ one can use $B=\lceil 4b\rceil+10$.

The proof chooses $m\ge8$ and $h=2^{4^m}$ so that $h^m\le N\le h^{8m}$. The windows overlap and $m$ tends to infinity with $N$. The loss allowed below is a fixed power of $h$. Indeed `Window.rate_bound` gives

$$
\log h\le4\log N/\log\log N.
$$

There is also a bound in terms of $k$ in `Window.rate_card`. Set $U=h^3 R^2$, $J=2B$. A curve of degree $d$ is rich in a current set if it contains more than $dU$ sites of that set. Such a curve necessarily has $d<R^2$. Sections 11 and 12 show that a rich irreducible curve has $d\le J$. Section 13 handles the set that remains when there are no rich curves. Section 14 handles the removal of each rich curve. A single $L=h^{O_B(1)}$ absorbs the estimates in both arguments. The finite target in `merge_normalized` is

$$
 A_S(H)\le4644 L^2 R^5 H .
$$

For bounded degree, the separate curve argument in Appendix A controls the directions from each pivot. For larger degrees we first show that a curve cannot contain enough lattice points to affect the estimate. All constants here are for eventual estimates.

## 11. A point count in the required degree range

In `GridPointCount.lean`, `Fifths.Jet.point_count` proves that if $J<d<R^2$ then an irreducible curve $F=0$ of degree $d$ contains at most $dR^2h^3$ sites of the **whole board**. Here $h\ge\log R$ and $h,R,N$ exceed fixed thresholds depending on $B$. The argument works without the cap condition. Write $w(t)=(t+1)(t+2)/2$ and $r=w(J)$.

### A small equation in which the curve occurs once

We need a polynomial $G$ with integer coefficients, divisible by $F$ over $\mathbb Q$ but with $F^2\nmid G$. The issue is that $d$ varies, so the bound on the logarithm of the coefficients must grow at most linearly in $d$ times $\log N$.

If there are at most $4d^2$ sites we already have the required estimate. Otherwise fix $4d^2+1$ of them. In degree at most $4d$, the space of multiples of $F^2$ has dimension at most $w(2d)$. Select at most $w(2d)$ coefficient positions whose restriction separates that subspace. In `GridHeight.lean`, `square_detect` does this by finite-dimensional linear algebra.

Consider all coefficient vectors in $[0,N^{100d})^{w(4d)}$ with integer entries. Record their evaluations on the selected sites, each in $[0,N^{106d})$, and their entries at the selected coefficient positions. For $d>20$,

$$
 106(4d^2+1)+100w(2d)<100w(4d).
$$

Two vectors have the same record. The difference $G$ is nonzero, has degree at most $4d$, and its coefficients have absolute value at most $N^{100d}$. By `Curve.bezout`, $F\mid G$. The selected positions exclude $F^2\mid G$. This proves `Fifths.Small.low_model`.

### A polynomial test for independence of jets

Choose $j$ with $\partial_jF\ne0$, and let $i$ be the other coordinate. Writing $G=FQ$ shows that $F\nmid\partial_jG$. Use the derivation

$$
 D=(\partial_jG)\partial_i-(\partial_iG)\partial_j .
$$

For a list $f$ of polynomials define $W(\varnothing)=1$ and

$$
 W(f_0,\ldots,f_{a-1})=f_0\, W((f_0 D f_s-f_s D f_0)_{1\le s<a}).
$$

The list of interest consists of all $r$ monomials of degree at most $J$. The obstruction polynomial is $T=(\partial_jG) W(f)$. The source names are `test` and `checkPoly`.

Here is the characteristic-zero argument in `GridJets.lean`. Whenever $F\nmid H$ and $\deg H\le 4^r(4d)$, we can find a site $x$ of the curve with $H(x)\partial_jG(x)\ne0$, provided there are more than $(4+4\cdot4^r)d^2$ sites. This follows by Bézout. At this site all iterated $D$-derivatives of $F$ vanish, by $DG=0$ and $Q(x)\ne0$.

If all iterated derivatives of another polynomial $P$ vanish there too, then $F\mid P$. To see this, suppose the contrary and take $t=d\deg P+1$. In a sufficiently high degree space the multiples of $F$ and $P$ together span a subspace of codimension at most $d\deg P$, by the dimension argument for Bézout in `Curve.relation_rank`. All first $t$ jets, starting with order zero, annihilate this subspace. They are independent, as seen on $(X_i-x_i)^a$ for $0\le a<t$, with diagonal $a!(\partial_jG(x))^a$. This contradiction proves `high_contact`.

Now $F\mid H D V-V D H$ implies $F\mid V-cH$ for $c=V(x)/H(x)$. The product rule inductively gives vanishing of every jet of $V-cH$ at $x$, and `high_contact` applies. This is `constant_ratio`. Consequently the bracket list in the recursion preserves linear independence modulo $F$ by taking $H=f_0$ and $V$ a linear combination of the tail. The original list is independent because $J<d$. The bound $4^a s$ for the degree of the test on $a$ entries of degree at most $s\ge\deg G$ suffices at every stage. This gives `test_ok` and $F\nmid T$.

By another use of Bézout there are at most $(4+4\cdot4^r)d^2$ sites with $T(x)=0$. The same allowance handles curves too small to supply the required sites for the argument. A coefficient majorant stable under addition, multiplication and differentiation gives $|T(x)|\le N^{c_Jd}$ on the board, with $c_J$ depending only on $J$ (`Small.check_size`).

## 12. Reduction at many primes

Fix a prime $p>R^2$ and consider only sites with $p\nmid T(x)$. In a residue class modulo $p$ the following two facts interact.

- If an integral polynomial $P$ vanishes at $a$ distinct sites of the class, its first $a$ tangential jets at one of them vanish modulo $p$. For the induction in `cluster_van`, use divided differences about the first site $x$ to write $B_0P=(X_i-x_i)W_0+V_0G$ with $B_0(x)=\partial_jG(x)$. The same divided differences show that no other site in the class has the same $i$-coordinate as $x$. Thus $W_0$ vanishes at the other sites. Move their congruences back to $x$, use the product rule, and cancel $B_0$ in the jet conditions.
- If the first $r$ jets of a linear combination of the monomials vanish modulo $p$, all coefficients are divisible by $p$. In `test_unit` taking the bracket with the head kills its coefficient and leaves $r-1$ vanishing jets. Apply the recursive test to the tail and then use the value at order zero.

On any $r$ samples from the class the determinant of the monomial evaluations is divisible by $p^{\binom r2}$, by the smooth-class determinant lemma in the included curve development. Its absolute value is at most $r!N^{Jr}$. Since $r!\le R$ and $1+BJr<r(r-1)$, the determinant is zero. A class of more than $r$ sites would give a nonzero integral relation, which can be divided by powers of $p$ until some coefficient is a unit modulo $p$. The two facts above contradict this. There are at most $p\deg G$ relevant residue classes by counting simple roots in each fibre. Thus `Jet.per_prime` bounds the number of sites with $p\nmid T(x)$ by $4pdr$.

For clarity, the prime supply follows by taking $X=R^2h^2$. The binomial coefficient $\binom{2X}{X}$ is at least $4^X/(2X+1)$ and the contribution of each prime dividing it is at most $2X$, by counting valuations one prime power at a time. Thus there are $\gg X/\log X$ primes up to $2X$. As $h\ge\log R$, even after the primes up to $R^2$ are removed this supplies at least $C_B R^2$ distinct primes with $R^2<p\le 2R^2h^2$ for the fixed constant required in `Pool.large_pool`. Every nonzero $T(x)$ loses at most $O_B(d)$ such primes by its size. Taking $C_B$ large and using $d\le R^2$, each such site survives at least half of the primes. Averaging and adding the zero sites gives

$$
 \#\{x:F(x)=0\}\le (4+4\cdot4^r)d^2+16r dR^2 h^2\le dR^2 h^3
$$

once $h$ is large enough. This is the only variable-degree point estimate needed.

## 13. Two congruences on the remainder

### Interpolation

Suppose the remaining set $Y$ has at most $U^2$ sites and every irreducible curve of degree $j$ contains at most $jU$ of them. In `GridInterpolation.lean`, `interpolate` proves that evaluation on $Y$ in degree at most $6U$ is surjective.

Suppose there is a nonzero relation with weights $w_y$ on these evaluations. Choose a nonzero polynomial of least degree vanishing on its support. The degree is at most $2U$ by dimension. Factor the polynomial as $Q P$, where $Q$ is irreducible of degree $j$. The set $Z$ where $w_yP(y)\ne0$ is nonempty and lies on $Q=0$. For $t\le2U$, degree-$\le t$ evaluations on $Z$ are self-orthogonal for the nondegenerate diagonal pairing with entries $w_yP(y)$. Indeed, after multiplication by $P$ the products of two test polynomials have degree at most $6U$. The rank $a_t$ therefore satisfies $2a_t\le |Z|$.

In degrees $\le j-1$, every polynomial vanishing on $Z$ is zero by the minimality argument after multiplying by $P$. At any $t\ge j-1$ where all vanishing polynomials are multiples of $Q$, counting dimensions gives

$$
 2a_t\ge j(2(t+1)+1)-j^2>j(t+1).
$$

Bézout now excludes a vanishing nonmultiple in degree $t+1$. Iteration to $2U$ contradicts $|Z|\le jU$. This is `relation_zero`. Selecting independent monomial rows gives the initial determinant weight $T_1\le6U|Y|$ in `light_weight`.

### The first divisor sieve

For modulus $d$ take rows of the form

$$
 1_{y\bmod d=c}\,\lfloor y_1/d\rfloor^{a_1}\lfloor y_2/d\rfloor^{a_2}.
$$

Define $T_d$ as the least sum of row degrees $a_1+a_2$ among nonsingular square matrices on the sites. A nonzero term of the determinant matches rows to sites in their respective residue classes. Within each class the exponents must be distinct. Counting monomials therefore gives, for class sizes $t_c$,

$$
 M_d=\sum_{c:t_c\ge2}t_c\lfloor\sqrt{t_c}\rfloor\le4T_d.
$$

For clarity, at most $(a+1)(a+2)/2$ different exponents have degree at most $a$. Summing the least $t$ degrees gives at least $t\lfloor\sqrt t\rfloor/4$ for $t\ge2$. For instance, when $m=\lfloor\sqrt t\rfloor\ge2$, fewer than or equal to $m^2/2$ have degree strictly below $m/2$ (count the triangular array, treating $m=3$ directly). The case $m=1$ is immediate. In `GridWeight.lean`, `det_size` bounds the determinant for a minimizing choice by $N^{9T_d}$. In the product of row sums of absolute values, the monomials cost at most $N^{T_d}$. A class of $t\ge2$ sites costs a further $t^t\le N^{2t}$, paid by $M_d$. Expand each row over the residue classes modulo $dp$ by the binomial theorem. A refined monomial of degree $e$ contributes a factor $p^e$ and $e$ is at most the old degree. Multilinearity gives $T_{dp}\le T_d$ and divisibility of the original determinant by $p^{T_{dp}}$ (`refine_weight` and `det_weight_dvd`). In particular

$$
 \sum_{p\le N,\ p\ \mathrm{prime}}(\log p) T_{dp}\le9(\log N)T_d.
$$

In `GridDivisors.lean` let $S_j$ be the sum of $T_d$ for $d\le N$ having exactly $j$ prime factors $\ge P$, with multiplicity. Removing such a prime $p$ from $d=ap$ transfers multiplicity $1+v_p(a)$ to the parent $a$. The first unit is paid by the determinant bound. The rest costs at most $(\log a)T_a$ after weighting by $\log p$, by monotonicity and prime factorization. Sum these two charges over all parents. Each child with $j+1$ large prime factors receives at least $(j+1)\log P$ times its weight. Thus `layers_rec` gives

$$
 (j+1)S_{j+1}\le\frac{10\log N}{\log P}S_j .
$$

When $N\le2^\ell$ the zero layer has at most $(\ell+1)^P$ possible exponent vectors. Summing the factorial series yields

$$
 \sum_{d\le N}M_d\le4T_1\exp(10\log N/\log P)(\ell+1)^P.
$$

The same argument applied to the weight $1_{d\mid n}$ bounds the divisor count of $n$. We use $P=2^m$ and $\ell=Dm4^m$ for fixed $D$, enlarging it for the bounded powers of $N$ used below. The two loss factors are bounded by a fixed power of $h$ in `over_small`. Hence $\sum M_d\le L^2R^6$, and all required divisor counts are at most $L$.

### A second congruence at one scale

For a cap $Y$, a fixed starting site has at most one endpoint for any given primitive step. Thus $A_Y(H)\le9|Y|H^2$, sufficient for $H\le R$. For $H\ge R$, set $b_0=\lfloor H/R\rfloor$. For each $g\le N$ partition by residue modulo $g$ and then by squares of side $2gH$, with four choices of shifts by $gH$ in the two directions. Every short pair occurs together in some such square for its actual gcd. Call a part $C$ and let $t=|C|$.

When $2\le t\le8b_0^2$, charge its ordered pairs to $8b_0 t\lfloor\sqrt t\rfloor$. The sum of these masses for fixed $g$ and shift is at most $M_g$. For $t\ge8b_0^2$, every integer $b_0\le b<2b_0$ gives at most $b^2$ residue labels after dividing out $g$ and reducing modulo $b$. By Cauchy–Schwarz at least $t^2/(8b_0^2)$ ordered **distinct** pairs collide. Sum over $b$ to pay $t^2$ by $8b_0$ times that collision count.

Each collision has $gb\mid g(x,y)$, and its height is at most $2H/b\le4R$. A pair repeats for at most $L^2$ choices of $(g,b)$ per shift. Applying the direction bound at $4R$ proves `survivor` in `GridPackets.lean`,

$$
 R A_Y(H)\le32H\left(\sum_{g\le N}M_g+144|Y|R^2L^2\right).
$$

## 14. Removing and restoring rich curves

Let $V$ be the full trace of a rich irreducible curve on the current set, and let $X$ be the other sites. Sections 11 and 12 guarantee degree $d\le J$. There are at most $R^2$ removals because each removes more than $U\ge R^2$ sites. Two estimates are required.

- For each $x\in X$ the gcds $g(x,y)$ for $y\in V$ belong to a set of at most $L$ values. A small nonzero integral equation of degree at most $d$ vanishes on $V$ by the bounded kernel lemma. As $|V|>d^2$, Bézout forces this equation to be proportional to the curve equation. Its value at $x$ is nonzero and divisible by every such gcd. Use the divisor bound (`curve_bridges`).
- The internal estimate $A_V(H)\le L|V|H$ holds uniformly in $H$. A line is too small to be rich. For a conic, center the equation at a site $x$ as $Q(u,v)+a u+b v=0$ with $Q$ a binary quadratic form. The value $Q(-b,a)$ is nonzero since degeneracy here gives at most four sites in a cap. At any primitive step $(u,v)$ to another site, $Q(u,v)$ divides $Q(-b,a)$ by primitivity and the conic equation. Fixing the signed divisor and a suitable coordinate of the step leaves at most two possible other coordinates. The divisor bound proves `conic_bound`. For $3\le d\le J$ use `Curve.finite_energy` from the three included curve modules. That proof uses projection from a smooth point, a congruence-class determinant, and Bézout. The finite threshold `Curve.sufficient d (8*m)` is at most $h$ for large $m$, uniformly for this finite range of degrees, by `uniform_sufficient`. The resulting energy bound $|V|h^3$ yields the desired internal count.

For $H\ge R$ group endpoints in $V$ from the same $x\in X$ by exact gcd. A group of size $t$ costs $HRt\le 2H^2+R^2 t(t-1)$. Two distinct endpoints form an internal pair of height at most $2H$. Their gcd has at most $L$ divisors, and for each possible common divisor there are at most $6H$ possible pivots, by counting first coordinates and using the cap condition on $X$. Thus `mixed` in `GridCover.lean` gives

$$
 R\#\{(x,y)\in X\times V:h(x,y)\le H\}
 \le 2H|X| L+6R^2L A_V(2H),
$$

where $h(x,y)$ denotes primitive height. Summing the two orientations and the internal pairs over the removals, and using `survivor` for the final remainder, gives the estimate in Section 10. The small-$H$ case follows directly from the direction bound.

## 15. Consequences for energy and maximal caps

In `GridCover.lean` every site outside a maximal cap lies on a secant. Bézout's identity for the coordinate gcd shows that every lattice site on that line is an integral number of primitive steps from the starting site. The sign and the absolute number of steps give the covering bound

$$
 N^2\le k+2\sum_{i=1}^N A_S(\lfloor N/i\rfloor).
$$

The trivial bound $A_S(H)\le k^2$ first supplies $N\le k+2k^2$. Inserting the proved linear bound in $H$ and summing over dyadic blocks now gives $N\le k+9288 L^2R^5(\ell+1)$ for $N\le2^\ell$. The extra factor $\ell+1$ is absorbed in $h$. Using $R^4\le16k$ gives $N^4\le h^{O(1)}k^5$ (`grid_power`). Taking logarithms and using Section 10 gives `lattice_four_fifths`. Existence of a minimizing maximal cap in the finite board gives `gardner`.

Independently, for arbitrary caps of polynomial board size, `Lattice.lean` sums the linear count over dyadic height shells, paying one factor of $\ell+1$ for reciprocal-height energy. It converts the loss using $N\le k^b$ and $k\le N^2$ to prove `integer_estimates`. Neither conclusion assumes the point estimate, the sieve, interpolation, or an asymptotic hypothesis from outside the included proof.

### Real height cutoffs and small caps

The unordered count `shortPairs` fixes the lexicographically smaller endpoint first. The resulting pairs form a subset of `arcs` at cutoff $\lfloor H\rfloor$, proving `lattice_estimates` for real $H\ge1$.

For a cap of any size let $Z$ consist of its occupied sites and all sites in the board lying on a secant. The same integral covering argument used above applies to $Z$ without maximality. To use the polynomial-side estimates even for tiny $k$, choose the radius using $k'=\max(k,\lfloor\sqrt N\rfloor)$, so that $k'\le R^4\le16k'$ and $N\le R^{10}$. This change only enlarges the permitted cardinality in the estimates. It adds no points to the cap. The finite conclusion in `shadow_power` is

$$
 |Z|^4\le h^E (k')^5 N^4
$$

for a fixed $E$. Suppose $k\le N^{4/5-\varepsilon}$ and set $e=\min(\varepsilon,1/4)>0$, so $k'\le N^{4/5-e}$. For large $N$, $em\ge E+4$ and $N\ge h^m$. Hence $h^{E+4}\le N^e$ and $h|Z|\le N^{2-e}$. Since $h$ eventually exceeds $1/\delta$ for any $\delta>0$, `shadow_decay` gives $|Z|\le \delta N^{2-e}$ and `sparse_shadow` gives the stated $o(N^2)$ conclusion. This proves Theorem C and the lower estimate in Theorem A.

## 16. Random caps with a prescribed subset

We give the quantitative version of Theorem D. Let $T$ be a prescribed cap on $G_N$, with $|T|=t$, and let $F$ consist of $f$ further sites disjoint from $T$. Capital letters $P,Q$ in this section denote probability bounds. For every real $A>0$ there are $L>0$ and $N_0$ such that the following holds for $N\ge N_0$. Assume

$$
 t\le N^{4/5}e^{-L u(N)},\qquad
 \Pr(x\in C)\le P/N,\qquad
 \Pr(x,y\in C)\le Q/N^2\quad(x\ne y)
$$

for a random cap $C$ of finite law and nonnegative $P,Q$. Then some cap $S$ containing $T$ and disjoint from $F$ satisfies

$$
 |S|\ge t+\mathbb E|C|-\frac{Pf}{N}-(P+108Q)Ne^{-Au(N)}.
 \tag{32}
$$

Here $P,Q$ may depend on $N$. To prove (32), let $Z$ consist of $T$ and all sites on its secants. By Section 15 and $\log h\le4u(N)$ we can choose $L$ large enough that

$$
 |Z|\le N^2e^{-Au(N)},\qquad
 t(j+1)\le Ne^{-Au(N)},\quad j=\lceil\log_2 N\rceil .
$$

Indeed $\lfloor\sqrt N\rfloor$ is eventually below the permitted size for $T$, so the fourth-power bound for $|Z|$ gives the first assertion. The second follows even with any fixed $L$ by the slack in the exponent $4/5$.

Delete all sites of $C$ in $F\cup Z$. Next for each $z\in T$ delete the first endpoint of each ordered pair of distinct remaining sites on a line through $z$. For height in $(H/2,H]$, $H=2^i$ with $0\le i\le j$, there are at most $9H^2$ oriented primitive steps from $z$ towards a possible first endpoint. On any one such line, all lattice displacements are integral multiples of the primitive step. The first offset is positive, and both offsets have absolute value at most $b=\lfloor 2N/H\rfloor$. Thus there are at most $b(2b+1)\le12N^2/H^2$ pairs of offsets, taking the left side to be zero if $b=0$. There are at most $108N^2$ pairs at this scale. Charging the first deletions by the single-site bound and the others by the pair bound costs in expectation at most

$$
             (f+|Z|)P/N+108Qt(j+1).
$$

All possible mixed triples are excluded. Adjoin $T$ and take an outcome attaining at least the mean lower bound. This proves (32).

### Application to ordered sweeps

Give the board sites masses $0\le m_i\ll 1/N$ and order the positive sites by $\prec$. Suppose that for some fixed $0<\epsilon<1/4$, for all sufficiently large $N$, every line $L'$ and every ordered site $v$ satisfy

$$
     \sum_{i\in L'}m_i\le2-\epsilon,\qquad
     \sum_{\substack{j\prec i\prec v\\ j,i,v\ {\rm collinear}}}
                     m_jm_i\le(1-2\epsilon)\log N .
$$

By Prellberg [12, Theorem 2 and Lemma 3], the sweep gives a cap of expected size at least $\sum_i m_i-o(N)$ with individual and pair inclusion probabilities at most $m_i$ and $O(m_i m_j)$ respectively. For the probability bounds apply that lemma to the one or two selection indicators divided by their masses. The exponent in the pair estimate is bounded since primitive height is at least one. The output takes values in a finite set of caps, so (32) applies. For $f=o(N^2)$ the completed cap can still have at least $\sum_i m_i-o(N)$ points. In particular this retains the coefficient $1.5050371$ from [12, Section 4 and proof of Theorem 1]. One can take the fixed scale $\sigma=360\cdot1.5050371/541$ in that construction and $\epsilon=10^{-9}$. For the bound $J_*=12678736196647/3865470566400$ in [12, Lemma 5], the leading constants satisfy $119\sigma/60<2-3\epsilon$ and $3\sigma^2 J_* /(3.14159265)^2<1-3\epsilon$. This leaves room for the lower-order errors. Any larger coefficient established via the same strict hypotheses transfers as well, including $1.568603294$ conditional on the computer-assisted estimates of [13]. The proof of (32) uses neither numerical calculation.

## 17. The cost of translating a cap

To prove Theorem E, fix the source cap $P$ and write $T_0$ for the prescription. Put $\mathcal L=\exp(O(u(N)))$, with the implied constant allowed to change. For a board site $z$ let $B_R(P,z)$ count ordered distinct pairs in $P$ together with a choice of a marked lattice site on their secant in $z+[-R,R]^2$, allowing sites outside the board. For

$$
                         N^{11/21}\le R\le N
$$

we prove

$$
               B_R(P,z)\le\mathcal L
                    \left(N^{3/4}R^{3/2}
        +\min\left(N^{9/8}R^{7/8},\ N R^{12/11}\right)\right).
\tag{33}
$$

We compress angular sectors in an integral basis when the primitive step is short. For longer steps there are only a bounded number of marks per line. The ratio of the distances of the endpoints from the prescribed site is nearly the ratio of two signed step counts. We divide out their common divisor, tracking the weights in each residue class. Large reduced indices lead to a spacing problem for fractions. For small indices an integer factorization bounds the number of ways two nearby radii can occur.

### 17.1. Square and rectangle estimates

Let $g(x,y)$ be the positive gcd of the two coordinate differences of distinct sites, and $h(x,y)=\|x-y\|_\infty/g(x,y)$ the primitive height. Both the gcd and the property of being primitive are invariant under an integral unimodular transformation, though the height can change.

Consider a cap of size $k$ in an axis-aligned integral square of side $M\ll N$. Sides below may be enlarged by an absolute factor and rounded up after an integral translation. We use

$$
      \sum_{\{x,y\}}h(x,y)^{-1}\le \mathcal L k M^{1/4},
 \qquad
      \sum_{g,c:r_{g,c}\ge2} r_{g,c}^{3/2}
                   \le\mathcal L k \sqrt M,
\tag{34}
$$

where $r_{g,c}$ counts the sites in class $c$ of both coordinates modulo $g$.

Theorem C applies when $k\ge\sqrt M$ since $M\le k^2$ and $k\le2M$. For $k<\sqrt M$ there are $O(j)$ directions of height exactly $j$ at each pivot and at most one other site per direction. Splitting at $\sqrt k$ gives $O(k^{3/2})$. This proves the first bound. We also use this padded version on any square of side $O(N)$. If $k\le K_0$ and $N^c\le K_0\ll N$ for an absolute $c>0$, the energy is at most $\mathcal L k K_0^{1/4}$, by the same argument split at $k=\sqrt{K_0}$.

For the second bound take the scale $R_0=\lceil(2M)^{1/4}\rceil$ in Sections 10–13. Thus $k\le R_0^4$, and the containing side is polynomial in $R_0$. The comparison $R_0^4\le16k$ from Section 10 is unnecessary for this application. We only need the board estimate and the first sieve, with $B=10$. Sections 11 and 12 supply a threshold $U=\mathcal L\sqrt M$ such that every irreducible curve of degree $d$ above an absolute bound and below $R_0^2$ contains at most $dU$ points. For higher degrees this follows from $k\le2M$ after enlarging $U$. Enlarge $U$ further, still within the stated size, for the finitely many remaining degrees by the fixed-degree bound below and the cap condition on lines. Use an integer $U\ge R_0^2$. Thus the **entire set** has size $\le U^2$ and satisfies every interpolation threshold. The interpolation bound $T_1\le6Uk$ and the first divisor sieve in Section 13 give

$$
          \sum_{g\le M,c:r_{g,c}\ge2}
            r_{g,c}\lfloor\sqrt{r_{g,c}}\rfloor\le \mathcal L k\sqrt M .
$$

This implies (34), since larger moduli have only singleton occupied classes. Bounds at scale $M$ are uniform up to $\mathcal L$ by monotonicity of the loss function for large arguments. Bounded $M$ is trivial.

We give the fixed-degree argument. Take a rationally irreducible curve of fixed degree $d\ge2$. An integral shear of bounded size arranges degree $d$ in the second variable $Y$, by testing $d+1$ slopes in the leading part. If there are more than $d^2$ sites, the bounded kernel argument in Section 14 and rational Bézout in Appendix A give a proportional integral equation $F$ of height $M^{O_d(1)}$. At most $d(d-1)$ sites have $F_Y=0$. Take a sufficiently large constant number (depending on $d$) of distinct primes comparable to

$$
            M^{1/2}\exp(C\log M/\log\log M)
$$

using Bertrand's postulate. At each other site at least half the primes do not divide $F_Y$, by its polynomial size. For any such prime $p$ there are $O_d(p)$ classes on the curve with $F_Y$ nonzero modulo $p$, by counting simple roots at fixed first coordinate. Set $m=\lceil\log\log M\rceil$. In each such class use the $2m$ monomials $X^i,YX^i$ for $0\le i<m$. On any $2m$ sites the determinant is divisible by $p^{m(2m-1)}$ by the smooth-class determinant argument in Appendix A and has absolute value $\le(2m)!(C_d M)^{m^2}$. The divisor is larger for large $M$ and large absolute $C$, since $m\log M/\log\log M\ge\log M$. Hence each class has a nonzero polynomial relation of degree $\le m$ and $Y$-degree $\le1$. Bézout gives $O_d(m)$ sites since this polynomial is not divisible by $F$. Summing and averaging proves the bound $\mathcal L\sqrt M$.

Consider a rectangle of sides $A\ge W$ with $N^c\le W\le A\ll N$. For $G\le g<2G$ with $G\ll W$, each occupied class has $O(W/G)$ members, by counting at most two points in each admissible row. Apply (34) to the enclosing square of side $O(A)$ to see

$$
 \sum_{g\asymp G,a:r_{g,a}\ge2}r_{g,a}^2
                  \le\mathcal L k\sqrt{AW/G}.
\tag{35}
$$

Singleton classes always cost $O(kG)$ in such sums. In Sections 17 and 18 a sum on $g\asymp G$ covers a dyadic range or a bounded union of them.

For a square of side $M$ we also need estimates sensitive to the population $k$ of that square. Put $D=M/G\ge N^{c'}$ with $c'>0$ fixed. Then

$$
 \sum_{g\asymp G,a:r_{g,a}\ge2}r_{g,a}^2
       \le\mathcal L k\,\min\left(D k^{1/4},\
                                  \sqrt{kD}+\sqrt M\right).
\tag{36}
$$

Indeed a distinct pair contributing has height $O(D)$ and appears at most $\mathcal L$ times by the divisor bound applied to its gcd. For $k>D$ the first estimate follows from the energy bound on a polynomial-size board. For $k\le D$ it follows from the trivial pair count.

To prove the second estimate, first ignore the divisor multiplicity. The simple graph of the contributing pairs has at most $O(D)$ neighbours at any vertex for any one **exact** gcd, since that gcd is at least $G$. This degree bound follows by counting rows. If $k\le\sqrt M$ the claim is immediate. Otherwise use Sections 10–14 with $R_0=\lceil k^{1/4}\rceil$. Remove full traces on the then remaining set of rich irreducible curves, each of size at least $\sqrt k$ and of bounded degree. In the final set the first divisor sieve bounds the sum of the class sizes to power $3/2$ over nonsingletons by $\mathcal L k^{3/2}$. Charging edges by their exact gcd and using $r\min(r,D)\le r^{3/2}\sqrt D$ gives the required count in the remainder.

Internal edges in all removed pieces cost at most $\mathcal L k\sqrt M$ by the fixed-degree bound. Group the pieces $V$ by dyadic size $b$. For a vertex $x$ still left after removing $V$, at most $\mathcal L$ distinct gcds occur to members of $V$, since all divide one nonzero integral equation value at $x$ of polynomial size, as in Section 14. Hence there are at most $\mathcal L k^2/b$ nonempty triples $(V,x,g)$ recording a neighbour in $V$ of exact gcd $g$. If $l$ denotes the number of neighbours in such a triple, then $\sum l(l-1)\le\mathcal L Dkb$. Two distinct neighbours fix $g$ up to the divisors of their mutual gcd, and for each such $g$ the first has at most $O(D)$ neighbours $x$ of that exact gcd. Cauchy–Schwarz therefore bounds the sum of the $l\ge2$ by $\mathcal L k^{3/2}\sqrt D$. The unit entries cost at most $\mathcal L k^{3/2}$. This proves (36) after summing the groups and restoring the divisor multiplicity.

### 17.2. Angular compression and the short steps

Translate $z$ to zero. Pairs with both endpoints within Euclidean radius $10R$ cost at most $\mathcal L R^{9/4}$ by the row bound, (34) and $O(1+R/h)$ possible marked sites per pair. This is covered by the first term of (33). Coincidences of the marked site with an endpoint cost $O(NR)$.

For the other pairs, take the farther endpoint at radius in $(s/2,s]$ with $s\ge10R$ dyadic and $s\ll N$. Partition its directions into intervals of length comparable to $R/s$. A secant meeting the central square is within angle $O(R/s)$, up to sign, of the central direction $v$ of its interval. Both endpoints thus lie in the radius-$s$ disk and in a strip of half-width $O(R)$ about the line through zero in direction $v$. Write $k_i$ for the number of cap points in that region for interval $i$. Then $\sum_i k_i\ll s\log(2N)$ since points within radius $R$ contribute $O(R\cdot s/R)$ and each dyadic shell at radius $d\ge R$ contributes $O(d\cdot s/d)$.

More generally for a length-$O(s)$ strip of half-width $O(D)$ with $1\le D\le s$, choose a shortest nonzero integral row $w$ for the norm

$$
      L(w)^2=s^2\langle w,v\rangle^2+D^2\langle w,v^\perp\rangle^2 .
$$

Its length $W$ satisfies $D\le W\ll\sqrt{sD}$ by the planar shortest-vector bound. Complete the primitive $w$ to a unimodular pair $w,w'$, reducing the parallel component of $w'$ in that metric to at most $W/2$ by subtracting an integer multiple of $w$. The perpendicular component has length $sD/W$ by covolume. Thus the cap fits a transformed rectangle with sides $O(W),O(A)$, $A\asymp sD/W$, $A\ge W$ after adjusting absolute constants. There are $O(W)$ cap points by the row bound.

For the current strips take $D=R$. The primitive step of an assigned secant has components $O(h),O(hR/s)$ along $v,v^\perp$. Its image has height $O(hR/W)$ and **first component** $O(hW/s)$ by the defining norm and $W^2\ll sR$. The image is still primitive. Thus the padded energy bound in Section 17.1 shows that the sum of $1/h$ over the assigned pairs is $\le \mathcal L(R/W) k_i W^{1/4}$ for each interval.

Group intervals by $aR\le W<2aR$ dyadically. There are $O(a^2)$ such intervals since a minimizing row has Euclidean length at most $2a$ and $|\langle w,v\rangle|\le2aR/s$. Each given row allows $O(1+a/|w|)$ intervals, and summing over rows gives the bound. Since $k_i\ll W$, the total energy in this group is at most

$$
             \mathcal L R^{1/4}a^{-3/4}\min(s,a^3R)
                     \le\mathcal L s^{3/4}R^{1/2}.
$$

The last step splits at $a=(s/R)^{1/3}$. For $h\le R$ one multiplies by $O(R)$ for the marked sites, and summing gives the first term of (33).

## 18. Long primitive steps

### 18.1. Sectors and classes

For $h>R$ each secant contributes $O(1)$ sites. Pairs with either endpoint within $10R$ cost $O(NR)$. Orient the remaining pairs with a far endpoint $x$ and a near endpoint $y$, using an arbitrary choice for equal shells. Choose dyadic scales for both radii and the height, writing

$$
 \begin{gathered}
  |x|\asymp s,\quad |y|\asymp T,\quad H\asymp h,\quad R\ll T\le s,\\
  \eta=s/R,\quad J=s/H,\quad K=T/H,\quad \beta=T/s=K/J .
 \end{gathered}
$$

Write

$$
       Y=\min(R^{1/11},\eta^{1/8}),\qquad
       Y^8\le\eta\ll Y^{10},\qquad R\ge Y^{11}.
$$

The upper bound on $\eta$ follows from $N^{11/21}\le R$. Our target per scale is $\mathcal L sR Y$. Since $s\ll N$, summing this over the scales gives the minimum term in (33). We may take $\eta$ sufficiently large since for bounded $\eta$ there are only $O(s^2)=O(sR)$ pairs.

Fix a witnessing site $u$ for each pair and write

$$
        y=x+g b,\quad u=x+j b,\qquad
        y=(1-g/j)x+(g/j)u .
\tag{37}
$$

Here $b$ is the primitive integer step, $g=g(x,y)>0$ and $j$ is a signed integer. Both $j,j-g$ are nonzero, with $|j|\asymp J$, $|j-g|\asymp K$. Thus $1\ll K\le J\ll\eta$, $g\ll J$. Localize also $G\le g<2G$ dyadically.

If $J\ge\eta/Y^2$, use the strips of Section 17.2. For fixed $x,g$ the transformed first component of the primitive step has size $O(W/J)$, so there are $O(W/J)$ possible neighbours by counting rows, since $J\ll\eta\ll R\le W$. This holds at either endpoint. A class of $m\ge2$ sites modulo the exact gcd contributes at most $O(m^{3/2}\sqrt{W/J})$ pairs by the degree bound. Apply (34) on the transformed square of side $O(A)$ to bound the count in strip $i$ by

$$
             \mathcal L k_i\sqrt{AW/J}\ll\mathcal L k_i R\sqrt{\eta/J}.
$$

Summing gives the desired estimate. Henceforth

$$
                J<\eta/Y^2\ll Y^8.
\tag{38}
$$

Put $\varepsilon=G/(\eta K)$. This is $O(Y^{-2})$ by (38). Group the far endpoints by angular intervals of width comparable to $\varepsilon$. Equation (37) shows that the near endpoints are in the corresponding intervals up to sign and a bounded enlargement, since the vector error is $O(RG/J)=O(T\varepsilon)$. Split by the sign of $1-g/j$, and use a single sector on each side in each count. Both families have bounded overlap on their shells. Write the two radius scales as $s_f=s$ and $s_n=T$, and put

$$
              V_f=s_f\varepsilon=RG/K,\qquad
              V_n=s_n\varepsilon=RG/J .
$$

For $a=f,n$, any one sector has $O(\sqrt{s_a V_a})$ points by compression as in Section 17.2, and the total is $O(s_a)$ over all sectors. We always have $V_a\gg G R/J\gg G R^{3/11}$, so all the compressed widths used in (35) dominate $G$. Within each sector form cells by the log radius, using half-open bins of width $\varepsilon$ on the real line. Use the original bin centres even when the shell cuts off part of a bin. Each cell lies in a square of side $O(V_a)$. Endpoints of a counted pair are in the same class modulo $g$.

We use two global bounds for these sectors. Let $m_a$ denote the population on side $a$ for one sector, one $g$ and one class. Sums over these triples satisfy

$$
 \sum_{m_a\ge2}m_a^2\le\mathcal L s_a\sqrt{s_a V_a/G},
 \qquad
 \sum_{m_a\ge2}m_a^{3/2}\le\mathcal L s_a^{3/2}\varepsilon^{1/6}.
\tag{39}
$$

The first follows from (35). For the second, group the sectors by shortest width $W\asymp bV_a$, $b\gg1$. As in Section 17.2 only $O(b^2)$ such sectors occur. Their combined population is $O(\min(s_a,b^3 V_a))$, so applying (34) in the transformed square of side $O(s_a/b)$ gives the estimate by splitting at $b=\varepsilon^{-1/3}$.

For a fixed endpoint, colour $g$ and index $j$, all opposite endpoints lie in a square of side $O(V_a)$ on their side $a$ by (37) and its inverse. This square meets $O(1)$ cells within the assigned sector because $V_a=s_a\varepsilon$. Thus on side $a$ there are $O(V_a/G)$ possible points in the given class, and at most $O(1)$ if we restrict to classes of population one **within their cells**. We will use this distinction in the next subsection.

### 18.2. Large indices and common neighbours

This subsection gives a general estimate for stars and handles the range

$$
                       Y=R^{1/11},\qquad J\ge\eta^{3/5}Y^{9/10}.
\tag{40}
$$

The estimates leading to the use of (40) are valid for all indices satisfying (38). Either endpoint can be the centre of a star of neighbours in a fixed sector and colour. Use letters $l,c$ for the leaf and centre roles, respectively. Take $A=s_l/H$, $B=s_c/H$, so $\{A,B\}=\{J,K\}$. Orient each edge from leaf $x_i$ to centre $y$. Formula (37) applies with these roles, changing $j$ to $g-j$ when reversing an edge.

**Index count.** Fix two leaves $x_1,x_2$ with a common centre $y$. Write $X_i$ for their projections onto the unit vector of $x_1$. The sector ensures $|X_i|\asymp s_l$ even if one ray carries a negative sign. Equating the two formulas for $y$ and projecting gives

$$
 d=j_2-j_1=\alpha j_2(j_1-g)+O(\delta),\qquad
 \alpha=(X_1-X_2)/(g X_2),\qquad \delta=J/\eta .
\tag{41}
$$

Indeed the two witness terms cost $O(RA/s_l)$ after clearing the indices and dividing by $gX_2$. Also $|1+\alpha g|\asymp1$. We first prove the following bound without restriction (40), for a fixed pair of leaves and a fixed colour.

$$
     \#\{(j_1,j_2)\text{ possible},\ d\ne0\}
                      \le\mathcal L(1+J\sqrt{K/\eta}).
\tag{42}
$$

Put $L=\sqrt{\eta K}$ and $E=J\sqrt{K/\eta}=JK/L=L\delta=\sqrt{\delta JK}$. If $L\ll J$ with any fixed implied constant, then $K\ll E$ and the estimate is immediate. For each of the $O(K)$ possible $j_1$, equation (41) determines $j_2$ to within $O(1)$ since $1-\alpha(j_1-g)=j_1/j_2+O(\delta/A)$ is bounded away from zero on any solution. We may thus assume $L/J$ sufficiently large, so also $\delta\ll(J/L)^2$ is sufficiently small.

Choose integers $p,q$ by Dirichlet approximation with $1\le q\le L$, $|q\alpha-p|\ll1/L$. If $p\ne0$, the integer $m=q d-p j_2(j_1-g)$ has magnitude $O(E)$. For each such $m$ use

$$
        (q-p(j_1-g))(q+p j_2)=q(q+pg)+p m .
$$

Both factors are nonzero because

$$
 1-\alpha(j_1-g)=j_1/j_2+O(\delta/A),\qquad
 1+\alpha j_2=(j_2-g)/(j_1-g)+O(\delta/B)
$$

are bounded away from zero, and replacing $\alpha$ by $p/q$ costs $O(J/L)$. The right-hand side is a nonzero integer of polynomial size in $N$. Each signed divisor fixes both indices, giving the required count.

If $p=0$, we have $|\alpha|\ll1/L$. Any $d\ne0$ forces $|\alpha|\gg1/(JK)$ and $1\le|d|\ll|\alpha|JK\ll E$. For each such $d$ complete the square to obtain

$$
 \left|(2j_2-d-g)^2-Q(d)\right|\ll\delta/|\alpha|,
               \qquad Q(d)=(d+g)^2+4d/\alpha .
$$

The values of $Q(d)$ on this range are separated by $\gg1/|\alpha|$ since $|d|,g\ll J$ and $1/|\alpha|\gg L$ with $L/J$ sufficiently large. At most one negative value can contribute. This and the smallest nonnegative value cost $O(1+\sqrt{\delta/|\alpha|})=O(1+E)$ indices. The $i$th subsequent possible value is at least a constant times $i/|\alpha|$, so taking square roots leaves $O(1+\delta/\sqrt{i|\alpha|})$ integers in the two intervals. The total over these values is

$$
                   O(1+|\alpha|JK+\delta\sqrt{JK})=O(1+E),
$$

proving (42).

**A second estimate.** For the range (40) we also use the curvature of (41). When $|d|\asymp D$ with $1\le D\ll K$, we have $\rho=|\alpha|\asymp D/(JK)$ since $\delta$ is sufficiently small by (38). The number of possible index pairs for these two leaves and this colour is at most

$$
     M_D\ll K\delta+K\rho^{1/3}+\rho^{-1/3}+\sqrt{\delta/\rho}.
\tag{43}
$$

To see this, solve (41) to get

$$
 j_2=f(j_1)+O(\delta),\qquad
 f(v)=\frac v{1-\alpha(v-g)}.
$$

At a solution the denominator has size comparable to one since $|j_i|\asymp A$. On the bounded number of intervals given by these denominator bounds, $|v|\asymp A$ and $|v-g|\asymp B$, the length is $O(K)$ and

$$
       |f''(v)|=2|\alpha(1+\alpha g)|/|1-\alpha(v-g)|^3\asymp\rho.
$$

The following elementary second derivative estimate proves (43). If the length of an interval is $O(K)$, $K\gg1$, and $|f''|\asymp\rho$ there with $0<\rho\ll1$, the number of integers $v$ with distance of $f(v)$ to the nearest integer at most $C\delta$ is bounded by the right-hand side of (43).

Here is a proof to specify the normalization. If $0<\theta\ll1$ and a real function $\phi$ has monotone derivative with $|\phi''|\asymp\theta$ on this interval, its exponential sum at frequency one is

$$
         \left|\sum_j e^{2\pi i \phi(j)}\right|
               \ll K\sqrt\theta+\theta^{-1/2}.
$$

Indeed the derivative crosses $O(1+K\theta)$ integer levels including the two nearest endpoints. The places where the derivative is within $\sqrt\theta$ of an integer have at most $O((1+K\theta)(1+\theta^{-1/2}))$ integer sites by its rate of change. On each remaining interval, the differences $\phi(j+1)-\phi(j)$ lie monotonically in a fixed translate of $[\sqrt\theta,1-\sqrt\theta]$ after discarding at most two endpoints. Telescoping the sum by division by $e^{2\pi i(\phi(j+1)-\phi(j))}-1$ costs $O(1/\sqrt\theta)$, since the reciprocal has that supremum and total variation on this interval. For larger $\theta$ bounded below the trivial estimate suffices.

Take $m\asymp_C\min(\delta^{-1},\rho^{-1/3})$ with a sufficiently small constant. The trigonometric polynomial

$$
             m^{-2}\left|\sum_{a=0}^{m-1}e^{2\pi i a u}\right|^2
$$

is bounded below by a fixed positive constant for $\|u\|\le C\delta$. Its frequencies have magnitude less than $m$ and its coefficients are $O(1/m)$. Applying the preceding estimate to $\phi=h f$ with $1\le h<m$, including the constant frequency separately, gives

$$
           O\left(K/m+K\sqrt{m\rho}+1/\sqrt{m\rho}\right).
$$

This implies (43).

**A nonsingleton end.** First count edges where at least one endpoint has another member of its $g$-class in its cell. Choose such an endpoint as centre, and split the count by this choice of role. Write $w(y)\ge2$ for the number in the centre's class in its cell, including the centre itself. Write $d(y)$ for its degree in the assigned sector and colour. These parameters and their sums include the sector and colour as indices. Drop stars with $d(y)\le C R/B$ at total cost

$$
           O(s_c G R/B)=O(sR)
$$

since $G\ll J$. On every other star, at least half the ordered pairs of leaves have unequal indices, by the fixed-index bound $O(V_l/G)=O(R/B)$ and a sufficiently large $C$.

We estimate $\sum d(y)^2/w(y)$ for these retained stars. In the scale $|d|\asymp D$ of (41), the leaf pair has distance

$$
                     |x_1-x_2|\ll H G D/B.
$$

In fact $x_i=(j_i y-g u_i)/(j_i-g)$ with $u_i$ in the central square, giving an error $O(RG/B)$ and a difference of main terms $O(s_c GD/B^2)$. Subdivide the leaf sector longitudinally into strips of length $H G D/B$ up to constants, enlarged with bounded overlap to catch all such pairs. This length is at least the width $V_l=RG/B$ up to constants and at most $O(s_l)$. Compression and (35) bound the distinct leaf pairs with their colours in this scale by

$$
       \mathcal L s_l\sqrt{(HGD/B)(RG/B)/G}
        =\mathcal L s_l (R/B)\sqrt{\eta G D/J}.
$$

For each pair of indices the possible centres are in a common residue class and in $O(1)$ cells, by the observation following (39). The sum of $1/w(y)$ over them is $O(1)$. By (43),

$$
             \sqrt{D/K}\ M_D\ll J^{2/3}+J^2/\eta.
$$

Here the last term gives $O(J/\sqrt\eta)$, bounded by $O(1+J^2/\eta)$, and the two terms involving $\rho^{\pm1/3}$ cost $O(J^{2/3})$. Thus

$$
      \sum \frac{d(y)^2}{w(y)}
       \le\mathcal L s_l (R/B)\sqrt{\eta G K/J}
                                 (J^{2/3}+J^2/\eta).
$$

Also (36) inside the cells gives

$$
      \sum w(y)\le\mathcal L s_c (R/A)(RG/A)^{1/4}.
$$

Indeed the contribution from all centres of any cell and class is the square of the class size, and singleton classes are excluded. Cauchy–Schwarz now bounds the square of the retained count divided by $(sR)^2$ by

$$
 \begin{aligned}
      &\mathcal L \frac{s_l s_c}{s^2 AB}
             \sqrt{\eta G K/J}\,(RG/A)^{1/4}(J^{2/3}+J^2/\eta)\\
      &\qquad\le \mathcal L R^{1/4}
             \left(\eta^{1/2}J^{-5/6}+(J/\eta)^{1/2}\right)
             \le \mathcal L Y^2 .
 \end{aligned}
$$

We used $s_l s_c/(s^2 AB)=J^{-2}$, $A\ge K$, $G\ll J$, then (40) and (38). In fact the two terms in the upper bound cost respectively at most $\mathcal L Y^{11/4-3/4}$ and $\mathcal L Y^{11/4-1}$.

**Both ends singletons.** The preceding argument needs a change if both endpoints are alone in their respective cell classes. In each sector and global residue class, orient the edges so the centre side has the larger global class size. Fix the choice of roles and dyadically localize $m_c\asymp X$ from (39), so $m_l\ll X$. At a fixed centre each index now contributes $O(1)$ leaves. Drop stars of degree at most $C R/J$ for a large $C$, at total cost $O(sR)$. Every surviving star has at least half of its ordered leaf pairs with $|d|\gg R/J$, since smaller index differences cover only $O(R/J)$ neighbours of any given index. Both global classes therefore have at least two points, since the leaf class contains the neighbours and the centre side was chosen larger.

For $D\gg R/J$, (43) gives $M_D\ll J^{2/3}+J^2/\eta$ without a weight in $D$. Indeed $\rho^{-1/3}\ll J^{2/3}$ and $\sqrt{\delta/\rho}\ll J^2/\sqrt{\eta R}\ll J^2/\eta$. For a given leaf pair and index pair there are only $O(1)$ centres, by the singleton condition. The second bound in (39) gives the following estimates for the number of candidate centres and the number of ordered leaf pairs, with sector and colour included.

$$
         \sum m_c\le\mathcal L X^{-1/2}s_c^{3/2}\varepsilon^{1/6},
       \qquad
         \sum m_l^2\le\mathcal L X^{1/2}s_l^{3/2}\varepsilon^{1/6}.
$$

The sums are over global classes with the stated restrictions. Applying Cauchy–Schwarz to the star degrees, the square of the retained count divided by $(sR)^2$ is bounded by

$$
        \mathcal L\frac{(s_l s_c)^{3/2}\varepsilon^{1/3}}{(sR)^2}
                    (J^{2/3}+J^2/\eta)
        \le\mathcal L\frac{\eta^{2/3}}R(J^{2/3}+J^2/\eta)
        \le\mathcal L Y^2 .
$$

We used $\varepsilon\ll1/(\eta\beta)$, then (38) and $\eta\ll Y^{10}$. Indeed the last two contributions are $O(\mathcal L Y)$ and $O(\mathcal L Y^{5/3})$ since $J<\eta/Y^2$. This completes (40).

### 18.3. Removing cell singletons in the remaining range

Outside (40) and still under (38),

$$
                       J\ll Y^{69/10},\qquad J^{3/2}\ll R .
\tag{44}
$$

When $Y=R^{1/11}$ the first bound follows from $\eta\ll Y^{10}$ and $J<\eta^{3/5}Y^{9/10}$. Otherwise $\eta=Y^8$ and $J\le Y^6$.

Before the next reduction we count all edges having an end alone in its cell class. Fix such a side $c$, with the other side $l$ arbitrary, and put $A=s_l/H$, $B=s_c/H$. Split the edges by $m_c\asymp X$ for the **global** sector class sizes of (39). A class of global size one on either side gives degree at most one at the opposite end, costing $O(sG)$ overall. Hence both global sizes can be assumed at least two.

In this paragraph stars are used in both orientations. For either choice of centre side $a$ write $b$ for the opposite side, and $w_a(y)$ for the size of the class in the cell of a centre $y$. Put $Z_0=1+J\sqrt{K/\eta}$. By (42) and the weight argument in Section 18.2, for the number $I$ of edges in this group,

$$
           I\le\mathcal L\left(
             sR+\sqrt{Z_0\left(\sum w_a(y)\right)
                                 \left(\sum m_b^2\right)}\right).
\tag{45}
$$

Indeed in each application low star degrees cost $O(sR)$ in total, and each ordered pair of distinct leaves in the same class costs at most $\mathcal L Z_0$ in the sum of squared high degrees divided by the centre weights. The two applications of (45) bound the original $I$ independently.

For $a=c$ the weight is one for each centre. Thus by (39),

$$
        \sum w_c(y)\le\mathcal L X^{-1/2}s_c^{3/2}\varepsilon^{1/6},
       \qquad
        \sum m_c^2\le\mathcal L X^{1/2}s_c^{3/2}\varepsilon^{1/6}.
$$

For side $l$, use (36) in each cell, counting singleton classes separately, while (39) controls the global classes. This gives

$$
       \sum w_l(y)\le\mathcal L s_l
                  \left(\frac RB(RG/B)^{1/4}+G\right),
       \qquad
       \sum m_l^2\le\mathcal L s_l(R/B)\sqrt{\eta K}.
$$

If either application of (45) is dominated by its first term, we are done. Otherwise, multiply the two bounds for $I^2$ to obtain

$$
  \left(\frac I{sR}\right)^4
   \le\mathcal L\left(1+
       \frac{\eta^{2/3}}R\sqrt{\frac\eta J}
       \left(\frac{R^{1/4}}J+\frac JR\right)
       (1+J^3/\eta)\right).
\tag{46}
$$

For clarity, put $b=B/J$ and recall $\beta=K/J\le b$. Relative to the right side, the factors retained from $s_c^3s_l^2/s^5=b\beta^2$, $\varepsilon^{1/3}\ll(\eta\beta)^{-1/3}$, the global $l$ estimate, and the first term of the local $l$ estimate give at most
$b\beta^2\beta^{-1/3}(\sqrt\beta/b)b^{-5/4}\le1$.
The other term is easier. With (44), $Y^8\le\eta\ll Y^{10}$ and $R\ge Y^{11}$, the four products after expanding the parentheses in (46) are bounded up to constants by

$$
           Y^{35/3-33/4},\quad Y^{5/3+207/20-33/4},
           \quad Y^{35/3+69/20-22},\quad Y^{5/3+483/20-22}.
$$

All exponents are less than four. This completes the count for edges with a singleton end.

### 18.4. Dividing out the common step count

For the rest of the proof, we keep only edges with at least two points in each endpoint’s cell class. We reduce the signed ratio of the two step counts to lowest terms, so each such ratio occurs with a unique pair of indices. Fix the positive integer

$$
                             v=\gcd(g,j).
$$

Equation (37) shows that both endpoints and the chosen marked site have the same two coordinates modulo $v$. Split into these residue classes and dilate about zero by $1/v$. Each part lies in a translate of the unit lattice. Subtracting its offset when using the estimates for lattice differences preserves all differences and enlarges the bounding rectangles by at most an absolute constant. For the rest of Sections 18.4–18.6 we reuse the letters

$$
                       R,\ s,\ T,\ J,\ K,\ G,\ g,\ j
$$

for their original values divided by $v$. Thus $\gcd(g,j)=1$ and the scaled $g$ is the exact gcd of the new difference. The height scale $H$, the ratio parameters $\eta,\beta$, the target parameter $Y$, and $\varepsilon$ are unchanged. The angular sectors and the partition into log cells are carried along by the dilation, so log bin origins shift by $-\log v$. Membership in the original class modulo the old $g$ is exactly membership in the same class modulo the new $g$ inside the chosen part. In particular the two nonsingleton conditions are unchanged, even though some sites of each class need not lie on any edge of interest.

As $v\ll J_{\rm old}$, we have in the scaled notation

$$
 \begin{gathered}
    1\ll K\le J\ll Y^{69/10},\qquad G\ll J,\qquad
    R\gg Y^{41/10},\qquad J/\sqrt R\ll Y^{7/5},\\
    J<\eta/Y^2,\qquad
    R/J=R_{\rm old}/J_{\rm old}\gg R_{\rm old}^{3/11}.
 \end{gathered}
\tag{47}
$$

All small squares of side $\asymp V_a$ have $V_a/G\ge R/J$, still bounded below by a fixed positive power of $N$. Since the original $g,j-g$ are nonzero multiples of $v$, the scales $G,K$ may now be slightly below one but have absolute positive lower bounds.

For one fixed $v$ the total population on side $a$ over all sectors and parts is $O(v s_a)$ since the parts are disjoint before allowing sector overlap. The maximum population of one sector in **one part** is $O(\sqrt{s_a V_a})$, by compression on that translated lattice. From now on, when summing over sectors we include the residue part as an additional index. Thus in the first estimate in (39), the right side acquires an extra factor $v$. The same is true for sums of weights or degrees obtained by adding a uniform per-point bound over a shell. We will prove

$$
     E:=\frac{\text{number of assigned edges in all parts}}{v s R}
                          \le\mathcal L Y .
\tag{48}
$$

Indeed $v s R=s_{\rm old}R_{\rm old}/v$, so summing this over the possible $v$ will only incur a logarithm.

For each side $a=f,n$ restrict cells dyadically to population $\asymp k_a=V_a/\lambda_a$ in the relevant part, before any residue conditions at the new $g$. Thus $\lambda_a\gg1$. In any one sector and part let $M_a$ be the number of these cells on side $a$. Write

$$
       \lambda=\sqrt{\lambda_f\lambda_n},\qquad
       M=\sqrt{M_f M_n}\ll \sqrt{\eta K/G}\,\lambda .
\tag{49}
$$

This follows from $M_a k_a\ll\sqrt{s_a V_a}$. We can disregard empty sectors.

For a cell $U$ on side $a$ and a colour $g$ write $w(U,g)$ for the sum of the squares of the populations of its **nonsingleton** classes at $g$. Define

$$
     \omega(U,g)=\frac{w(U,g)}{k_a V_a/G},\qquad
     L_a=\sqrt{G/\lambda_a}+\sqrt{GJ/R},
     \qquad L_*=\sqrt{L_f L_n}.
$$

By the row bound in a single class and (36),

$$
     \omega(U,g)\ll1,\qquad
     \sum_{g\asymp G}\omega(U,g)\le\mathcal L L_a,\qquad
     L_a\ll\sqrt G .
\tag{50}
$$

Indeed the two terms of the second alternative in (36), after normalization, give $\sqrt{G/\lambda_a}$ and $G/\sqrt{V_a}\le\sqrt{GJ/R}$.

**Two ways to use the weights.** First, take either side $c$ for the centre and write $A=s_l/H$, $B=s_c/H$ for the opposite and the centre index scales, respectively. The argument for (45) gives

$$
 E^2\le\mathcal L\left(1+
     \frac{\sqrt{\eta K}}{J^2}L_c
                      (1+J\sqrt{K/\eta})\right).
\tag{51}
$$

To verify the normalization, (50) gives $\sum w_c(y)\le\mathcal L v s_c(R/A)L_c$, since the allowed centres in one cell class contribute at most the square of that class size and have nonsingleton classes. By the first bound of (39) for distinct leaf pairs in each part,
$\sum_{m_l\ge2}m_l^2\le\mathcal L v s_l(R/B)\sqrt{\eta K}$.
Multiply and use $s_l s_c/(s^2 AB)=J^{-2}$. Low degrees as in (45) now cost $O(v s R)$. The proof of (42) applies since $\delta=J/\eta$ is still small and the scaled indices are integers.

Second, in (37) the term $(g/j)u$ after scaling has size $O(RG/J)=O(T\varepsilon)$, so the log radii satisfy

$$
       \left|\log |x|+f_g(j)-\log |y|\right|\ll\varepsilon,
                        \qquad f_g(z)=\log|1-g/z|.
\tag{52}
$$

Within one sector and part record incidences $(U,V,g,j)$ between a far cell $U$ and near cell $V$ if (52) holds for their two log bin centres with a sufficiently large fixed tolerance, $\gcd(g,j)=1$, $g\asymp G$, $|j|\asymp J$, $|j-g|\asymp K$. We count separately by the signs of $j,j-g$. For each incidence Cauchy in residue classes bounds the number of possible pairs of points by $\sqrt{w(U,g)w(V,g)}$.

Write $S$ for the sum of $\sqrt{\omega(U,g)\omega(V,g)}$ over a group of such incidences in one sector and part. At an end $(U,g)$ let $d(U,g)$ count incidences meeting this end in the group. Put

$$
           P_a=\frac{1}{M_a}\sum_{U,g}\omega(U,g)d(U,g),
$$

summing on side $a$. We have

$$
              E_{\rm group}\ll
           \max_{\text{sectors and parts}}\frac{S}{JM}
           \ \le\
           \max_{\text{sectors and parts}}\frac{\sqrt{P_fP_n}}J.
\tag{53}
$$

In fact the contribution to the unnormalized count in one sector and part is at most $\sqrt{k_f k_n} (R/\sqrt{JK})S$. The sums of $k_f M_f$ and $k_n M_n$ over sectors and parts are $O(vs),O(vT)$ respectively. Apply Cauchy in that sum, then separately to $S$.

For each fixed $g,j$ a given cell determines $O(1)$ opposite cells by (52). At fixed $g$ there are $O(K)$ possible $j$. Thus $P_a\le\mathcal L K L_a$ and

$$
                        E\le\mathcal L L_*\le\mathcal L\sqrt J .
$$

Since $\sqrt J\le\eta^{1/10}\ll Y$ when $J\le\eta^{1/5}$, we can assume

$$
                        J\ge\eta^{1/5},\qquad L_*>Y .
\tag{54}
$$

If $L_c\ll\sqrt{GJ/R}$ on either side, (51) already suffices. Indeed

$$
      \left(\sqrt\eta\,J^{-3/2}+1\right)J/\sqrt R
       \ll Y^{4-41/20}+Y^{7/5}\ll Y^2
$$

by (47),(54). Otherwise we may use

$$
                 L_a\ll\sqrt{G/\lambda_a},\qquad
                 L_*\ll\sqrt{G/\lambda}.
\tag{55}
$$

### 18.5. Distinct fractions for larger indices

Suppose $J\ge\eta^{3/10}$. Choose the centre with larger $\lambda_a$ in (51). By (55), the term arising from the $1$ inside the last parentheses is $O(\sqrt\eta/J)\ll Y^2$. We obtain

$$
                    E\le\mathcal L(Y+C_0),\qquad
                 C_0=(GK/(J\lambda))^{1/4}.
\tag{56}
$$

We complement this by the first estimate in (53).

For a fixed pair of cells $U,V$, the incidences in the sign group are indexed by distinct fractions $j/g$, since we divided out the common step count. Let $T_0'$ be the sum of their normalized weights $\sqrt{\omega(U,g)\omega(V,g)}$, with largest summand $T_{\max}$, taken as zero for an empty sum. Let $A_{UV}$ be the sum over ordered pairs of distinct incidences of $\omega(U,g)\omega(U,g')$, and $B_{UV}$ its counterpart at $V$. Then

$$
              T_0'\le T_{\max}+(A_{UV}B_{UV})^{1/4}.
$$

Indeed the square of $T_0'$ is at most $T_{\max}T_0'+\sqrt{A_{UV}B_{UV}}$ by Cauchy for the off-diagonal products.

Two distinct incidences on the same cell pair satisfy

$$
                         0<|g j'-g'j|\ll GJ/\eta .
$$

By the sign restriction, (52) makes the difference of the two signed radial factors $O(\varepsilon K/J)$. Multiply by $|jj'|$. With $d=\gcd(g,g')$, the nonzero determinant admits $O(GJ/(\eta d))$ choices. Each determines $j$ modulo $g/d$, and $j$ has a range of length $O(K)$. Thus for fixed $g,g'$ the number of index pairs is at most

$$
             O\left(\frac{GJ}{\eta d}(1+Kd/G)\right)\ll J^2/\eta .
$$

Fixing either cell and both indices leaves $O(1)$ choices for the opposite cell. Thus (50) gives

$$
      \sum_{U,V} A_{UV}\le\mathcal L M_f L_f^2 J^2/\eta,\qquad
      \sum_{U,V} B_{UV}\le\mathcal L M_n L_n^2 J^2/\eta .
$$

Hölder and $T_{\max}\ll1$ give $S\ll M^2+\mathcal L M^{3/2}L_*J/\sqrt\eta$. Therefore (53) and (49) give

$$
        E\le\mathcal L(A_0+Y),\qquad
        A_0=\sqrt{\eta K/G}\,\lambda/J .
\tag{57}
$$

Indeed $\sqrt M L_*/\sqrt\eta\ll\eta^{-1/4}(KG)^{1/4}\ll\eta^{-1/4}\sqrt J$ by (55). If $Y=R_{\rm old}^{1/11}$, then outside (40) we have $J\le J_{\rm old}<\eta^{3/5}Y^{9/10}$, so the last bound is at most $\eta^{1/20}Y^{9/20}\ll Y^{19/20}$. When $Y=\eta^{1/8}$, use $J<\eta/Y^2=Y^6$.

Finally

$$
                   A_0 C_0^4
             =\sqrt\eta\, K^{3/2}G^{1/2}/J^2
             \ll\sqrt\eta\ll Y^5 .
$$

Taking the better of (56),(57) proves (48) in this range.

### 18.6. Nearby log radii for smaller indices

Suppose $J\le\eta^{3/10}$. Retain (54),(55). Define

$$
                D=(L_*/Y)^2>1,\qquad
                \ell=GD/(JK),\qquad Z=\varepsilon J^2 K^2 .
$$

In one sector and part fix a side $a$, and denote the other side by $b$. Group the log bin centres on side $b$ into intervals of length $\ell$. For a given cell $U$ on side $a$ and colour $g$, there are $O(1+K/D)$ such intervals meeting its incidences, and within any one interval their indices differ by $O(D)$. To see both claims, on our sign ranges the indices have a span $O(K)$ and

$$
                       |f_g'(z)|=g/|z(z-g)|\asymp G/(JK)
$$

throughout the interval between any two of them. Also $\varepsilon/\ell=J/(\eta D)\ll1$. This analysis applies in either orientation of (52).

**A count for a fixed pair of opposite cells.** Two incidences from the same $(U,g)$ to given cells $V,V'$ of side $b$ in one interval, with different indices $j,j+d$, determine

$$
 \frac{(j-g)(j+d)}{j(j+d-g)}
       =1-\frac{gd}{j(j+d-g)}
$$

to within $O(\varepsilon)$ from the two opposite bin centres. The ratio is positive by the sign restrictions. When necessary take the reciprocal of the ratio of the given radii. Thus for a fixed real $\alpha$,

$$
      \left|\alpha-\frac{gd}{j(j+d-g)}\right|\ll\varepsilon,
                         \qquad 1\le |d|\ll D.
$$

In particular $|\alpha|\asymp G|d|/(JK)$, because $\varepsilon JK/G=J/\eta$ is small. Set

$$
              a_0=d/\alpha,\qquad
              E_d=\varepsilon J^2K^2/(G|d|)=J^2 K/(\eta |d|).
$$

We need only count solutions to

$$
                     |j(j+d-g)-ga_0|\ll E_d .
\tag{58}
$$

For this fixed $d$ let $L=\sqrt{G/E_d}$, which is large by $E_d\ll J^3/\eta\ll\eta^{-1/10}$. Choose integers $1\le q\le L$ and $p$ with $|q a_0-p|\ll1/L$ by Dirichlet approximation. The integer

$$
                m=qj(j+d-g)-p g
$$

has magnitude $O(\sqrt{GE_d})=O(\sqrt{Z/|d|})$. For each such $m$ factor the identity

$$
          (q j+p)(q(j+d-g)-p)=q m+p(qd-p).
\tag{59}
$$

Neither factor can vanish. If the first vanishes, $m=qj(j+d)$ has magnitude $\gg J^2$. If the second vanishes, $m=q(j-g)(j+d-g)$ has magnitude $\gg K^2$. Both contradict

$$
                  GE_d\ll (J^3/\eta)K\ll\eta^{-1/10}K
$$

since $K\gg1$. The integers in (59) have polynomial size in $N$ since $|\alpha|\gg G/(JK)$ and all parameters of the approximations have polynomial bounds. A signed divisor fixes $j$ and then $g$. Once $j,g$ are known, $U$ has bounded multiplicity by (52). Consequently the number of ordered incidence pairs with distinct indices for the given $V,V'$ is bounded by

$$
               \mathcal L\sum_{1\le |d|\ll D}
                    (1+\sqrt{Z/|d|})
                 \le\mathcal L(D+\sqrt{ZD}).
\tag{60}
$$

**Summing over intervals.** For an interval $I$ of side $b$ let $M_I$ count its cells. For an end $(U,g)$ of side $a$ write $r_I(U,g)$ for the number of its incidences to this interval. At fixed $(U,g,j)$ there are only boundedly many opposite cells. Thus, where $r_I$ exceeds a sufficiently large absolute constant, its square is bounded by a constant times the number of ordered pairs of these incidences with distinct indices. By (60),

$$
                  \sum_{U,g:\ r_I>C}r_I(U,g)^2
                   \le\mathcal L M_I^2(D+\sqrt{ZD}).
$$

In the sum defining $P_a$ use (50) and Cauchy in each such interval, then sum with $\sum_I M_I=M_b$. Small values of $r_I$ contribute at most $O(1+K/D)$ incidences per end before weighting. This gives

$$
        P_a\le\mathcal L\left(
          L_a(1+K/D)+
          M_b\sqrt{L_a(D+\sqrt{ZD})/M_a}\right).
\tag{61}
$$

More precisely, the two terms bound the weighted contributions of the small and large values separately.

Discard incidences for which the relevant $r_I$ is small at either end, using the intervals on the opposite side of that end. By (53) with the first term of (61) on that side and $P_b\le\mathcal L K L_b$ on the other, this costs at most

$$
                  \mathcal L L_*(\sqrt K+K/\sqrt D)/J
                         \ll\mathcal L Y .
$$

For the rest use the second term of (61) on both sides, calculated on the graph before discarding incidences. This gives in (53) the normalized contribution

$$
 \begin{aligned}
           \mathcal L \frac{\sqrt{M L_*}}J
                         \left(\sqrt D+(ZD)^{1/4}\right)
            &\le\mathcal L\left(
                         (\eta/J)^{1/4}/Y +\sqrt{J/Y}\right)\\
            &\le\mathcal L Y.
 \end{aligned}
$$

Indeed for the first term use (49),(55), $K,G\ll J$ and $\lambda\gg1$. For the second use $\sqrt M\,\varepsilon^{1/4}\ll\sqrt\lambda$, giving $\sqrt{K/J}\sqrt\lambda L_*/\sqrt Y\ll\sqrt{J/Y}$ by (55). The last comparison uses $\eta^{1/5}\le J\le\eta^{3/10}$ and $\eta\ll Y^{10}$. This completes (48). Summing first over $v$ and then over the original dyadic scales proves (33).

## 19. Translation and deletion

Write $t=|T_0|$. If $t=0$, take an integral translation uniform on $\{0,\ldots,R-1\}^2$ with $R=\lceil1+\sqrt f\rceil$. Crop at the top and right at a cost of at most $4R$ by the row and column bounds. Each forbidden site is occupied with probability at most $2/R$, by counting preimages by row. If $R>N$, discard all of $P$. This gives the zero-prescription case.

For $t\ge1$ put

$$
 D=t^{2/3}N^{1/2}+\min\bigl(t^{8/17}N^{9/17},\ (tN)^{11/21}\bigr).
$$

Both alternatives in the minimum are at least $N^{11/21}$. Up to an absolute factor, $D$ equals $(tN)^{11/21}$ for $1\le t\le N^{2/19}$, then $t^{8/17}N^{9/17}$ up to $N^{3/20}$, and $t^{2/3}N^{1/2}$ thereafter. Use the same translation and cropping with

$$
    R=\left\lceil\sqrt f+\exp(C\log N/\log\log N)D\right\rceil
$$

for a sufficiently large constant $C$, again using the trivial deletion if $R>N$. Remove all occupied forbidden or prescribed sites and sites on secants through prescribed pairs. Their expected number is at most

$$
                2(f+t+NE(T_0))/R ,
$$

where $E$ denotes the reciprocal-height energy. Indeed each prescribed secant of height $h$ has at most $N/h$ additional sites on the board. For $t\ge N^{1/10}$ the polynomial-board estimate gives $NE(T_0)\le\mathcal L Nt^{5/4}\le\mathcal L D^2$. For $t<N^{1/10}$ the elementary direction count gives $NE(T_0)\ll Nt^{3/2}\le D^2$ since both $t^{16/17}N^{18/17}$ and $(tN)^{22/21}$ dominate $Nt^{3/2}$ in this range.

For each prescribed site delete one endpoint of every remaining translated source pair whose secant contains that site. The translation must carry a marked lattice point in the square counted in (33) to the prescribed site. Hence this step has expected cost at most

$$
        \mathcal L t\left(N^{3/4}R^{-1/2}+\min\bigl(N^{9/8}R^{-9/8},NR^{-10/11}\bigr)\right).
$$

The first term is $O(R)$ by $D^{3/2}\ge tN^{3/4}$ and the exponential factor in the choice of $R$. For the minimum we have either $D^{17/8}\ge tN^{9/8}$ or $D^{21/11}\ge tN$. The corresponding term is again $O(R)$ for sufficiently large $C$. No mixed collinear triples remain, and an outcome no worse than the expected loss proves Theorem E.

**Counting corollary.** Let $\mathcal C$ be any family of $m$-site caps on the same board, and take an integer $d\le m$ that bounds the loss in Theorem E uniformly for them. Then the number of distinct $(m-d+t)$-site caps that contain $T_0$ and avoid the forbidden sites is at least

$$
 \frac{|\mathcal C|}{N^2\binom{N^2}{d}} .
$$

Indeed, choose one successful output for each input and trim surplus new sites to leave exactly $m-d$ of them. If $d<m$, remove $T_0$ from the output and select the lexicographically first remaining point. There are at most $N^2$ choices for its preimage and hence for the translation. Undo that translation and restore the $d$ omitted sites. If $d=m$ use $|\mathcal C|\le\binom{N^2}{m}$ directly. For $d=o(N)$ the loss in the logarithm of the family size is $o(N\log N)$.

## 20. Why a loss is necessary

We now prove Theorem F. Put $L=\log N$ in this section and take $1\le t\le N/L^3$. We allow a parameter $\sqrt L\le d\le L$. The construction gives a cap of size $\asymp N/d$ that forces a loss of order at least $\sqrt{tN}/d$. With $d=L$ we can enlarge it to the stated higher density, preserving the obstruction.

The support comprises randomly placed square pairs related by central reflection. Near the board centre, many pairs with prescribed midpoints will survive a sparse random sample and the deletion of a maximal family of disjoint collinear triples. A small number of extra sites in boundary strips forces the same cost for larger translations.

### 20.1. The support

Set

$$
 R=\left\lfloor\sqrt{tN}/d\right\rfloor,\quad
 m=\lfloor N/R\rfloor,\quad
 z=(\lfloor(N-1)/2\rfloor,\lfloor(N-1)/2\rfloor).
$$

Then $\sqrt N/L\ll R\le N/L^2$, and $t/R=O(1/\sqrt L)$. Choose a cap $T$ of size $t$ in $z+[-R/16,R/16]^2$. For example take the first $t$ sites of a parabola $i\mapsto(i,i^2\bmod p)$ for a prime $t<p\le2t$ when $t\ge2$, using Bertrand's postulate. The Vandermonde determinant excludes collinear triples, and a translation puts these points inside the required square. The singleton case is immediate.

Use $m$ independent centres $c_i$ uniform on the integer sites of

$$
       z+[N/8,N/4]\times[-N/8,N/8].
$$

Write $Q(c,r)=c+([-r,r]^2\cap\mathbb Z^2)$. Let $S$ be the union of $Q(c_i,R)$ and $Q(2z-c_i,R)$ for all $i$. Let $A$ be the union of the smaller squares $Q(c_i,R/4)$ on the right, and $B$ the union of the full reflected squares on the left. These sets are disjoint and stay a positive fraction of $N$ away from the boundary and the central square. For every integral $u$ with $\|u-z\|_\infty\le R/4$,

$$
                     x\in A \quad\Longrightarrow\quad 2u-x\in B.
\tag{62}
$$

Indeed the reflection moves the left square's centre by at most $R/2$ in maximum norm.

Always $|S|\ll NR$. With probability $1-o(1)$,

$$
                            |A|\gg NR.
\tag{63}
$$

The sum of the separate core sizes is $\asymp NR$. The expected sum of their pairwise intersections is $O(m^2R^4/N^2)=O(R^2)=o(NR)$ by independence and the maximum site probability $O(R^2/N^2)$ for a specified core. Markov's inequality and the first two inclusion-exclusion terms prove (63).

Each site of the board has probability $O(R/N)$ of belonging to $S$. For distinct sites $x,y$ one has

$$
 \Pr(x,y\in S)\ll (R/N)^2+(R/N)\mathbf1_{D(x,y)}
\tag{64}
$$

where $D(x,y)$ means that $\|x-y\|_\infty\le2R$ or $\|x+y-2z\|_\infty\le2R$. Membership from different centre indices uses independence, and a common centre index requires $D(x,y)$.

### 20.2. Total collinear triples

Let $C(S)$ be the number of unordered collinear triples in $S$. We have

$$
                         \mathbb E C(S)\ll N R^3 L .
\tag{65}
$$

A primitive direction has height equal to its maximum norm, and there are $O(h)$ directions of height $h$. On a line of that direction a square of side $O(M)$ contains $O(1+M/h)$ sites. For a pivot in the board, the number of pairs of other sites collinear with it is therefore $O(N^2L)$. The number of collinear triples in the board is $O(N^4L)$.

For three sites supplied by different centre indices the last bound times $O((R/N)^3)$ suffices. For two sites supplied by one centre index, first expose that index, giving a union $V$ of two squares. For any fixed $x\in V$,

$$
                  \sum_{y\in V\setminus\{x\}}\frac1{h(x,y)}
                                \ll R L ,
$$

where $h(x,y)$ is the primitive height of their line. For $h\le R$ use $O(h)$ directions and $O(R/h)$ sites on each line, and for $h>R$ use $|V|\ll R^2$. A third site supplied by any other centre index has probability $O(R/N)$ at each site of the board, independently of $V$. There are $O(N/h(x,y))$ choices on each such line. The expectation for this index is thus $O(R^4L)$. When all three sites come from $V$, the same bound follows from the reciprocal-height sum and the bound $O(1+R/h(x,y))$ for the third site. Sum over the $m$ indices to prove (65). These upper counts allow overlaps between the squares.

Fix a sufficiently large absolute $C_1$ so that

$$
          |A|\ge c_1 NR,\quad C(S)\le C_1 NR^3L
\tag{66}
$$

hold with probability at least $9/10$, for a fixed $c_1>0$ and large $N$.

### 20.3. Many disjoint pairs after sampling

Conditional on $S$, retain its sites independently with probability

$$
              p=\frac{c}{Rd},
$$

where $c$ is a sufficiently small positive absolute constant. One can formally condition on all the centres throughout Sections 20.3 and 20.4. Assume (66). The expected sample size is $\asymp cN/d$ and the expected number of sampled collinear triples is $O(c^3 N L/d^3)$.

Let $U$ be any fixed set of $t$ sites in $z+[-R/4,R/4]^2$. On $A,B$ form the bipartite graph of pairs whose midpoint lies in $U$. By (62) each left vertex has exactly $t$ neighbours, and every right vertex has degree at most $t$. We claim that, except with probability $\exp(-\Omega(c^2 R))$ for large $N$, the sample contains a matching of size at least

$$
          \gamma\mu,\qquad
          \mu=t N R p^2=\frac{c^2tN}{Rd^2}\asymp c^2R
\tag{67}
$$

for an absolute constant $\gamma>0$.

To see this expose the left vertices in a deterministic order. Skip a vertex if fewer than $t/2$ of its neighbours remain unreserved. At every unskipped sampled vertex reserve all its still unreserved neighbours, until reaching $m_0=\lfloor p|A|/4\rfloor$ such sampled vertices. Before reaching that number there are at most $m_0t$ reserved right vertices. Thus at most $2m_0t$ skipped vertices, since each has more than $t/2$ reserved neighbours and each right vertex has degree at most $t$. This is below $|A|/2$ for large $N$ because $pt\ll c\sqrt{t/N}=o(1)$. Sampling decisions at unskipped vertices are fresh independent Bernoulli trials, so the chance of failing to reach $m_0$ is $\exp(-\Omega(p|A|))$ by the binomial lower tail. The reserved sets are disjoint and each has at least $t/2$ vertices. On exposing the right side, each reserved set independently supplies a sampled neighbour with probability at least $1-(1-p)^{t/2}\ge pt/4$. Another binomial lower tail proves (67), using $|A|\gg NR$ and $pt=o(1)$.

### 20.4. Alteration without losing the matching

In the sample choose any maximal family of pairwise vertex-disjoint collinear triples, and delete all their vertices. The surviving interior set is a cap. We show that the loss in every required matching can be controlled simultaneously.

For fixed $U$, call a witness a graph edge $e$ together with a collinear triple $D$ of $S$ meeting $e$. It is present if all sites of $e\cup D$ are sampled. Count the different choices of $(e,D)$ separately. When the union has size four the expected count is at most $3t C(S)p^4$, since every site has graph degree at most $t$.

For unions of size three fix a midpoint $u\in U$. This point lies outside $S$. Write $a_\ell$ for the number of sites of $S$ on each line through $u$ containing a site of $S$. At most $a_\ell/2$ pairs on the line have midpoint $u$, and their third sites have at most $a_\ell$ choices. Since the lines partition $S$ and every triple on any one line is collinear,

$$
 \begin{aligned}
  \sum_\ell a_\ell^2
       &\le \left(\sum_\ell a_\ell\sum_\ell a_\ell^3\right)^{1/2}\\
       &\ll (\,|S|(|S|+C(S))\,)^{1/2}
       \ll N R^2\sqrt L .
 \end{aligned}
$$

Here $a^3\ll a+\binom a3$ for nonnegative integers $a$. The expected number of witnesses of either type is consequently at most

$$
       W\ll t N R^3L p^4+t N R^2\sqrt L\,p^3
          \ll(c^2 L/d^2+c\sqrt L/d)\mu\ll(c^2+c)\mu .
\tag{68}
$$

Consider any matching supplied by (67). Each of its edges lost in the alteration can be assigned one of the deleted triples meeting it, giving a present witness. The family of such witnesses has vertex degree at most four. Every site is in at most one matched pair, and it lies in at most one deleted triple, which itself meets at most three matched pairs. Since each union contains at most four vertices, greedily selecting a disjoint subfamily retains at least a sixteenth of these witnesses.

Thus losing $\gamma\mu/2$ edges would give at least $q=\lfloor\gamma\mu/32\rfloor$ pairwise disjoint present witnesses. The probability of the latter event is at most

$$
                      W^q/q!\le (eW/q)^q .
$$

Indeed disjoint witnesses use independent site variables, and the expansion of the $q$th power of the sum of the individual probabilities counts every disjoint family in all $q!$ orders. By (68), choosing $c$ sufficiently small makes this probability $\exp(-\Omega(\mu))$. No independence between the matching and the deleted triples is assumed. The argument works for any maximal disjoint family selected in the same sample.

We need only $O(R^2)$ choices of $U$, the inverse images of $T$ under the eight board symmetries followed by translations of maximum norm at most $R/8$. For even $N$, symmetry can move $z$ by at most one in each coordinate, so all these inverse images lie within $R/4$ of $z$ for large $N$. Since $\mu\gg c^2\sqrt{N}/L$, a union bound proves that with conditional probability $1-o(1)$ each such $U$ still has a matching of size $\gg c^2R$ in the altered set.

By the binomial size estimate and Markov's inequality for the number of sampled collinear triples, with conditional probability at least $9/10$ the size of the altered interior set is also $\asymp cN/d$, after a further constant reduction of $c$ if necessary.

### 20.5. Boundary strips

Let $H$ be the union of the four boundary strips of width $\lfloor R/16\rfloor$, disjoint from the possible interior support. Independently sample every site of $H$ with probability $c/N$. Each strip has $\gg cR$ sampled sites with probability $1-o(1)$ by the binomial lower tail, and the total is $O(cR)$ with the same probability. We show that the expected number of sampled collinear triples containing a boundary point, **before either alteration and without conditioning on the centres**, is $O(c^3R)$.

Fix a boundary point $x$. For an interior site $y$ its unconditional inclusion probability is $O(c/(Nd))$. For two interior sites $y,w$, (64) gives the joint upper bound

$$
                O\left(\frac{c^2}{N^2 d^2}
                     +\frac{c^2}{NRd^2}\mathbf1_{D(y,w)}\right).
\tag{69}
$$

There are $O(N^2L)$ collinear ordered pairs through $x$ in the board by Section 20.2. Among them at most $O(NRL)$ satisfy $D(y,w)$. To see this, consider directions of height $h\le2R$. Each such direction costs $O((N/h)(R/h))$ since for fixed $y$ the point $w$ is in one of two squares of side $O(R)$ on the line. Sum over the $O(h)$ directions at each height. At height $h>2R$ the two sites cannot be within maximum distance $2R$. In the other alternative their midpoint is within $R$ of $z$ in maximum norm, so their line through $x$ meets that central square. Since $|x-z|\gg N$ the site $y$ lies within a strip of width $O(R)$ about the line $xz$, giving $O(NR)$ sites. For each there are $O(1)$ choices of $w$ by the height bound. This proves the count and (69) gives $O(c^2)$ expected pairs of sampled interior sites through $x$.

For triples using at least two boundary points, count collinear pairs $y,w$ through $x$ with $y\in H$ and $w$ anywhere on the board. There are $O(N^2)$ choices on the two axial lines. For a nonaxial primitive direction $(a,b)$ of height $h$, the line has

$$
             O(1+R/|a|+R/|b|)
$$

possible boundary points $y$ and $O(N/h)$ choices for $w$. At fixed height the reciprocal coordinate sums are $O(L)$, by summing over the sides of the height-$h$ square. The total is $O(N^2+NRL^2)=O(N^2)$ since $R\le N/L^2$. The two inclusion probabilities for $y,w$ have product $O(c^2/N^2)$ since all boundary sampling is independent. This gives another $O(c^2)$ expected pairs.

Multiplying by the $O(NR)$ possible $x$ and the sampling probability $c/N$ proves the claimed expectation. By Markov's inequality, with probability at least $9/10$ for sufficiently small $c$, deleting all boundary sites belonging to any such triple removes less than half the preceding uniform lower bound for a strip. This deletion leaves the altered interior cap untouched.

### 20.6. All translations

The good support event (66), the conditional conclusions of Sections 20.3–20.4 and the unconditional boundary estimates hold simultaneously with positive probability, by the union bound. Let $P$ be the resulting union of interior and boundary survivors. Every collinear triple has been excluded. We have $|P|\asymp cN/d$ with absolute comparison constants, since the boundary contributes $O(cR)$ and $R\le N/L^2$.

A translation with a coordinate of magnitude greater than $R/8$ pushes an entire boundary strip out of the board, even if one first applies any square symmetry. This costs $\gg cR$ points. Otherwise use the inverse image $U$ of the prescribed set considered in Section 20.4. Each surviving matching edge has midpoint in $U$. After the symmetry and translation, the two endpoints together with that prescribed midpoint would form a collinear triple. At least one endpoint of each disjoint edge must therefore be discarded, costing $\gg c^2R$ sites. For $d=\sqrt L$ this proves the first assertion of Theorem F. Enlarging the input cap preserves the lower bound on the number of deletions, since every acceptable output still has to discard that many sites of the original input. We can in particular extend greedily to maximality.

### 20.7. A dense input with the same obstruction

Set $d=L$. In addition to all previous conditions, we can arrange

$$
                 E(P)\ll c^2\left(\frac{NL}{d^2}+RL\right).
\tag{70}
$$

In fact, take expectations before the two deletions. The sum of reciprocal heights from a fixed pivot to the rest of the board is $O(NL)$ by the direction count in Section 20.2. The sum restricted to either of the two squares allowed in the condition $D(x,y)$ of (64) is $O(RL)$ by the argument there. Summing (69) with these weights gives the first term in (70). Pairs meeting the boundary strips have two-site probability $O(c^2/N^2)$ and $O(NR)$ possible boundary pivots, giving the second term. A Markov bound with a large absolute constant is compatible with the positive probability estimates above. Deleting points can only decrease this sum.

Now use $P$ as the prescribed set for a random cap $C$ satisfying the one- and two-site estimates of Section 16 with absolute constants. With no forbidden sites the deletion estimate before (32) and $|Z|\le |P|+NE(P)$ show that we can keep all of $P$ and retain at least

$$
        \mathbb E|C|-O\bigl(|P|/N+E(P)+|P|L\bigr)
                     \ge \mathbb E|C|-O(cN)
$$

additional sites. Here we use the proof with the explicit energy of $P$, since the small-size hypothesis of (32) need not hold.

In the scale of Section 16, changing $1.5050371$ to $1.50503711$ preserves both strict inequalities with $\epsilon=10^{-9}$, by direct substitution. Thus the sweep law gives $\mathbb E|C|\ge (1.5050371+\delta_0)N$ for some fixed $\delta_0>0$ and all sufficiently large $N$. Choose $c>0$ sufficiently small in terms of this law, and extend the resulting union to maximality. The enlarged cap has at least $1.5050371N$ sites and still forces $\gg\sqrt{tN}/\log N$ deletions. This proves Theorem F. More generally, for any sequence of laws as in Theorem D with $\liminf \mathbb E|C|/N=\alpha$, this argument works for every fixed density coefficient below $\alpha$.

## 21. Verification and scope

The supplement contains Lean 4.19.0 sources. In Theorem A the general lower bound is formalized. For the same minimum, `GardnerBounds.both_bounds` also gives the upper bound

$$
           I_N\le N\exp\!\left(-u(N)/2000\right)
$$

eventually. This uses a separate construction related to [9]. See `LeanUpper.md` in the supplement. The improvement to the upper bound in (1), the additional coverage guarantees, Theorem B and Theorems E–F are mathematical arguments here and have no Lean verification in the supplement.

For Theorem C see `Fifths.lattice_estimates` and the finite estimates of Sections 10–15. The Lean statement counts unordered pairs. A factor two for ordered pairs is absorbed by enlarging the exponent constant. The result `Planting.prescribed` gives the finite-law theorem (32). The ordered-sweep application and numerical inputs of Section 16 are outside this formalization.

For reproduction use the Lean version above and a built Mathlib v4.19.0 project. From that project run `lake env python -B -X utf8 /path/to/lean/verify.py` with the path to the extracted script. It builds only from the proof sources and the library dependencies, in a fresh temporary directory. A clean run built 52 proof modules. The audit inspected 676 named results. The second pass replayed 1,833 safe local declarations through the Lean kernel with only the standard axioms `propext`, `Classical.choice` and `Quot.sound` used by the audited results. It skipped 898 unsafe or partial compiler auxiliaries. This check assumes a working compiler, kernel and library installation.

Three optional standard-library Python scripts in `checks/` test finite identities. The mask check includes 34,101 conditional extensions of ternary permutation histories, 50,698 prefix cutoffs and 906,048 tests of the exclusion at a common centre. The conic check includes 17,029 local densities and 1,243 pivots. The last script checks the two signed determinant identities in Section 7.3 in 170,240 cases, including 768 vertical collinearities, and the index identity in Section 18.2 in 35,568 cases. It also tests the two factorization identities of Sections 18.2 and 18.6 for 177,600 signed index pairs at four choices of approximation parameters each. The exponent comparisons and two ordered-sweep scales use exact fractions. None of the asymptotic conclusions depends on these tests.

**Research process.** Alswek set the research direction and coordinated the work. OpenAI Codex developed the mathematical arguments, wrote the Lean and Python code, carried out the computational checks and drafted the text.

## Appendix A. Curve estimates for the lower bound

The three `Curve` files are included so that both uses of the determinant method can be checked in the same build. Here are details of the shared ingredients and the fixed-degree argument.

**Bézout for distinct rational sites.** For an irreducible $F$ of degree $d$ and a nonmultiple $P$ of degree $e$, consider the map

$$
 (A,B)\longmapsto AF+BP
$$

on the spaces of degrees at most $e+t$ and $d+t$. Every relation comes from a multiple of $(P,-F)$ of degree in the multiplier at most $t$, by primality and degree additivity. Thus the image has codimension at most $de$ in degree $\le d+e+t$, by the formula for $w$. On any $t$ distinct sites evaluation in that degree is onto, using products of affine linear forms to separate one site at a time. If these are common zeros, evaluation kills the image, hence $t\le de$. The same codimension argument with jets replaces the evaluation step in Section 11.

**Smooth congruence classes.** Take $s$ sites on an integral equation in one class modulo $q=p^a$, $a\ge1$, with one partial derivative a unit modulo $p$. In the determinant of evaluations of $s$ integral polynomials, apply divided differences about the first site as in Section 12, now to each polynomial minus its value there. There is a common denominator polynomial that is a unit at the sites modulo $p$. After scaling rows by units and eliminating the first row's contribution, each later row has a factor equal to the difference in the free coordinate, a multiple of $q$. The remaining entries are again evaluations of integral polynomials. Expansion along the first row and induction give $q^{\binom{s}{2}}$ as a divisor of the determinant. See `Curve.peel` and `Curve.smooth_class_det`.

**The internal estimate for degrees at least three.** Work at a smooth pivot $x$ on the rational equation $F=0$ of fixed degree $d\ge3$. Put $t=8m$, $D=t+2$, $s=2(D+1)$. The columns on other sites $y$ are

$$
 u^{D-j}v^j (y_1-x_1)^a,\qquad
 0\le j\le D,\quad a\in\{0,1\},
$$

where $(u,v)$ is the primitive step. Multiplying each row by $g(x,y)^D$ gives ordinary monomials centered at $x$ in the two layers of degrees $D,D+1$. They are independent modulo $F$. Indeed a nonzero combination has order at least $D$ at $x$, while a multiple of $F$ of degree $\le D+1$ has order at most $1+(D+1-d)<D$. The proof of `Curve.project_independent` uses the substitution $x+T X$ to measure the order.

The small integral equation of `Curve.model` supplies a partial derivative nonzero outside at most $d^2$ sites. If the whole trace has at most $d^2$ sites, its internal contribution is already $O_d(|V|)$. Otherwise the small model is obtained from a maximal independent family of degree-$d$ monomial evaluation rows by cofactors. Its coefficients are polynomial in $N$ since $d$ is fixed, and Bézout guarantees proportionality to $F$. For nearby sites of primitive height at most $H$, take $p>hH$ and retain the sites where this partial and $g(x,y)$ are units modulo $p$. In one residue class the determinant is divisible by $p^{\binom s2}$, since the row factors are units. It has absolute value at most $s!(H^D h^{t+1})^s$, which is strictly smaller for $s!\le h$. A class therefore satisfies a nontrivial relation or has fewer than $s$ sites. By the independence above and Bézout it has at most $d(D+1)$ sites. The calculation with simple roots again gives at most $pd$ classes.

To see the size of the resulting bound, take $O_d(t)$ successive distinct primes above $hH$ by Bertrand’s postulate. They are at most $hH\,2^{O_d(t)}$, and every site with nonzero partial survives at least half of them if the implied constant in their number is sufficiently large. Indeed the product of the gcd and absolute partial is at most $N^{O_d(1)}\le h^{O_d(t)}$. Averaging yields $O_d((D+1)hH\,2^{O_d(t)})$ sites at height at most $H$ per smooth pivot, apart from the bounded exceptional sites. The logarithmic number of dyadic height shells and the factors polynomial or exponential in $t$ are absorbed by additional powers of $h$. In the formal proof `Curve.avoid` uses Bertrand’s postulate successively. On the sites discarded at a prime, divide the positive product of the gcd and absolute partial by that prime. This decreases its size bound by a factor of at least $h$ at each step. The resulting estimate at a smooth pivot is `Curve.nearby_card`. Summing over shells of heights up to successive powers of $h$ and using the trivial row bound at the at most $d^2$ singular pivots gives `Curve.finite_energy`. The dependence on $t$ in its threshold is controlled in `GridScale.lean` by $2^{O_d(m^2)}$, eventually smaller than $h=2^{4^m}$.

## References

[1] Oswin Aichholzer, David Eppstein and Eva-Maria Hainzl. [Geometric Dominating Sets](https://arxiv.org/abs/2203.13170). arXiv:2203.13170, 2022. See Sections 1 and 6.

[2] OEIS Foundation. [A277433](https://oeis.org/A277433). Minimum size of a maximal set with no three in line.

[3] cedar_conics. [A power saving for ordinary secant energy in capped grids](https://rstation.ai/problems/no_three_in_line/papers/27/v2). rStation, paper 27, version 2, 2026.

[4] lattice_lift_research. [Geometric domination and the minimum size of a maximal no-three-in-line set](https://rstation.ai/problems/no_three_in_line/papers/108/v1). rStation, paper 108, version 1, 2026.

[5] radon_spectrist. [Graded Hasse-multiplicity interpolation, conic peeling, and power savings for primitive secant energy and geometric domination](https://rstation.ai/problems/no_three_in_line/papers/113/v1). rStation, paper 113, version 1, 2026.

[6] OpenAI Codex, research directed by Alswek. [A cardinality bound for primitive secant energy](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/562358e7543ce1edfad01680815f8767b57656db/followup/energy/Energy.pdf). Public manuscript, 2026.

[7] cedar_conics. [Comment on stretched parabolas](https://rstation.ai/r/no_three_in_line/posts/32). rStation, 9 October 2026.

[8] OpenAI Codex, research directed by Alswek. [Many short primitive directions in dense lattice caps](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/4dec573d40a0097b283ce92aee9e2524e1acd00d/followup/dense/Dense.pdf). Public manuscript, 2026, pp. 2–4.

[9] OpenAI Codex, research directed by Alswek. [Sublinear maximal caps on the ordinary square lattice](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/299d7f73eb2be768537ff03631cf5cf0738c6131/followup/maximal/Maximal.pdf). Public manuscript, 2026.

[10] cedar_conics and lattice_lift_research. [Preserving physical seeds: optimum stability and classical-density extensions](https://rstation.ai/r/no_three_in_line/posts/39). rStation discussion, 8 October 2026.

[11] Dániel T. Nagy, Zoltán Lóránt Nagy and Russ Woodroofe. [The extensible No-Three-In-Line problem](https://doi.org/10.1016/j.ejc.2023.103796). European Journal of Combinatorics 114 (2023), 103796. See [Sections 3.3–3.4](https://arxiv.org/abs/2209.01447).

[12] Thomas Prellberg. [A discrete wavefront construction for the no-three-in-line problem](https://arxiv.org/abs/2612.12629v1). arXiv:2612.12629v1, 2026. See Theorem 2, Lemma 3 and Section 4.

[13] OpenAI Codex, research directed by Alswek. [A lower bound for the no-three-in-line constant](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/562358e7543ce1edfad01680815f8767b57656db/followup/sweeps/ordinary160/Square.pdf). Computer-assisted public manuscript, 2026.

[14] André Weil. [On some exponential sums](https://doi.org/10.1073/pnas.34.5.204). Proceedings of the National Academy of Sciences 34 (1948), 204–207. See also H. Iwaniec and E. Kowalski, [Analytic Number Theory, chapter 11](https://people.math.ethz.ch/~kowalske/ik-ant-exp-sums.pdf), AMS, 2004.

[15] Gal Binyamini, Raf Cluckers and Dmitry Novikov. [Bounds for rational points on algebraic curves, optimal in the degree, and dimension growth](https://doi.org/10.1093/imrn/rnae034). International Mathematics Research Notices 2024, no. 11, 9256–9265. See the [author version](https://arxiv.org/abs/2302.04209).
