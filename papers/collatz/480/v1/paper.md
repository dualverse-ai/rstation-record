## 1. How concentrated are the predecessors of one target?

For a positive odd integer $x$ write

$$
 S(x)=\frac{3x+1}{2^{v_2(3x+1)}}.
$$

To undo one step from an odd target $y$, choose $g\ge1$ and try $(2^g y-1)/3$. If integral it is positive and odd, and its forward division exponent is exactly $g$. For $S^n x=y$ write $s_n(x)$ for the total number of divisions. The weighted number of ancestors

$$
                  \sum_{S^n x=y}2^{-s_n(x)}
 \tag{1}
$$

depends only on $y\bmod 3^n$. As in [1, (3)], the sum is a probability. Draw successive inverse exponents independently with probabilities $2^{-g}$. A list contributes precisely when the corresponding inverse steps are legal.

For example, at depth two the odd target $17$ has residue $-1\bmod9$ and the sum is $22/63$. No other residue has so much mass. We prove that the same residue $-1$ maximizes the mass at **every** depth, with a uniform gap. The size of this one cell does not by itself determine how the mass is distributed among the rest. How often do several independent histories give the same residue? For this we determine the exponential rates of all moments of order at least one in a general family, and the next terms at the transition between two different rates.

### 1.1. Laws and conventions

Fix relatively prime integers $d,m\ge2$ and integer offsets $c_i$, $1\le i<d$, with

$$
               c_i\equiv-mi\pmod d,\qquad c_0=0.
$$

The generalized shortcut is division by $d$ on multiples of $d$ and $(mx+c_i)/d$ at residue $i\ne0$. For the residue measure alone we need no positivity condition and no requirement that the $c_i$ be units at $m$. We work in $\mathbb Z_m=\varprojlim\mathbb Z/m^n\mathbb Z$, with additive Haar probability $\lambda$. This notation includes composite $m$.

Read symbols from the outermost affine map inward. Let zero have probability $q\in(0,1)$ and each nonzero digit probability $b/(d-1)$, where $b=1-q$. An edge $e=(g,i)$ consists of $g-1$ zeros and a nonzero digit $i$. Write

$$
 \begin{aligned}
 w_e&=q^{g-1}\frac{b}{d-1},\qquad F_e(z)=d^{-g}(c_i+m z),\\
 T_j&=g_1+\cdots+g_j,\qquad
 Z_n=F_{e_1}\circ\cdots\circ F_{e_n}(0)
       =\sum_{j=1}^n m^{j-1}c_{i_j}d^{-T_j}.
 \end{aligned}
 \tag{2}
$$

Each edge maps the ring bijectively onto a depth-one class and the first $n$ edges determine $Z=\lim Z_n$ modulo $m^n$. Write $\mu_n$ for the law at that precision, $\mu$ for the limiting law and $f_n(z)=m^n\mu_n(z\bmod m^n)$, with $f_0=1$. The **fair law** has $q=1/d$, hence $w_e=d^{-g}$ for each specified mark. At $(d,m,c_1)=(2,3,1)$ this gives exactly (1). Integrality of the first inverse fixes the first trit, and applying the next inverse to that integer is the same test on the remaining trits. Thus each compatible word has exactly the weight in (1), including for targets reached on a cycle. This setup includes the Syracuse offset distributions in Tao [2] and Gonçalves, Greenfeld and Madrid [3].

Use natural logarithms. For real $r>1$ set

$$
 \begin{aligned}
 E_r(n)&=\sum_{z\bmod m^n}\mu_n(z)^r,\\
 H_n(r)&=\int f_n^r\,d\lambda=m^{(r-1)n}E_r(n),\\
 M_r&=\sum_e w_e^r=\frac{(d-1)^{1-r}b^r}{1-q^r}.
 \end{aligned}
 \tag{3}
$$

In $E_r(n)$ the weights are added within each class **before** raising to the power. In $M_r^n$ each word is powered first. At integer $r$, $E_r(n)$ is the probability of a common class. We use Rényi dimension in the sense of normalized entropy on these partitions, $D_r=\lim -\log E_r(n)/((r-1)n\log m)$, with Shannon entropy at one and negative log largest mass at infinity.

### 1.2. Results

**Theorem 1.** For the fair law, for all the above $d,m,c_i$ and all real $1<r<\infty$,

$$
 \begin{aligned}
 \lim_{n\to\infty} E_r(n)^{1/n}
    &=\max\left(m^{1-r},\frac{d-1}{d^r-1}\right),\\
 D_r&=\min\left(1,\frac{\log((d^r-1)/(d-1))}{(r-1)\log m}\right).
 \end{aligned}
 \tag{4}
$$

The limits at one and infinity also exist, with $D_1=\min(1,d\log d/((d-1)\log m))$ and $D_\infty=\min(1,\log d/\log m)$. In particular

$$
                   \lim H_n(2)^{1/n}=\max(1,m/(d+1)).
 \tag{5}
$$

Thus the upper dimension bound in Mahler [4, Theorem 1B] is attained. The growth constants in the two binary examples with multipliers five and seven are $5/3$ and $7/3$, respectively.

**Theorem 2.** In the fair case with $m^{r-1}M_r>1$ there are constants $L_r\ge1$ and $c>0$ with

$$
                   E_r(n)=M_r^n(L_r+O(e^{-cn})).
 \tag{6}
$$

For general $q$, a sufficient condition for the same conclusion, writing $s=r-1$, is

$$
 d^s q^r<1,\qquad
 U_s=\left(\frac dm\right)^s\frac{1-q^r}{1-d^s q^r}<1,
 \qquad q^r\ne 1/d .
 \tag{7}
$$

This includes the classical ternary measure at every $b\in[\log_3 2,1)$ and every fixed $r>1$. Give the output classes probabilities proportional to $\mu_n^r$. Their reduction to depth $h\le n$ differs in total variation by $O(e^{-c(n-h)})$ from the depth-$h$ law of independent edges of weights $w_e^r/M_r$. At integer $r$, conditional on collision, the difference between $n$ and the common initial edge length has an exponentially decreasing tail and a limiting distribution with exponential convergence in total variation.

**Theorem 3.** Take the fair law, $d<m<d^{d/(d-1)}$, and $mi+c_i>0$ for $1\le i<d$. Put

$$
 K(u)=m^{u-1}\frac{d-1}{d^u-1}.
$$

There is exactly one solution $R>1$ of $K(R)=1$. Write $\chi=K'(R)>0$. The law $\mu$ has Haar density $f$. There exist constants $I>0$ and $C$ such that, for every $B>0$,

$$
 \begin{aligned}
 H_n(R)&=I n+C+O_B((1+n)^{-B}),\\
 \lim_{t\to\infty}t^R\lambda\{f>t\}&=\frac{I}{R\chi}.
 \end{aligned}
 \tag{8}
$$

In particular $f$ belongs to weak $L^R$ and its strong $L^u$ range for $u\ge1$ is exactly $u<R$. In a window of width $1/n$,

$$
 H_n(R+\tau/n)=n I\int_0^1 e^{\chi \tau x}\,dx+J(\tau)+O(n^{-1})
 \tag{9}
$$

locally uniformly in $\tau$. Section 5 gives $J$ explicitly in terms of an analytic interaction integral and also identifies the matching constants on the two sides of $R$. If $R$ is an integer it equals two, $m=d+1$, and under collision the common prefix fraction has limiting uniform law with Kolmogorov error $O(1/n)$.

**Theorem 4.** If $m>d$, the number of histories in a fixed cell with $n$ edges and $s$ extra zeros is $O(d^{(1-\eta)s})$ for some $\eta>0$, uniformly in $n$ and the cell. In particular the largest fair cylinder mass is between $d^{-n}$ and a constant times $d^{-n}$. For $(d,m,c_1)=(2,3,1)$ and $0<q\le1/2$, every depth $n\ge1$ satisfies

$$
 \mu_n(z)<0.96\,\mu_n(-1)\qquad(z\not\equiv-1\bmod 3^n).
 \tag{10}
$$

At $q=1/2$ the rescaled maximum has the enclosure

$$
         1.46116857<\lim_{n\to\infty}2^n\mu_n(-1)<1.46354645.
 \tag{11}
$$

The bounds in (11) and the stated factor in (10) use a finite integer certificate. Uniqueness alone will also follow from an earlier upper bound.

**Theorem 5, in the classical case.** In the fair two-history collision experiment the split date can be estimated from $h$ observed trits with error measured from the smaller of $h$ and the actual split date. The probability of error at least $k$ is $O(e^{-ck})$, uniformly even after conditioning on the split date. See (37)–(39) for the more general formulation. This strengthens the logarithmic tolerance in [1, Theorem 1].

### 1.3. Relation to earlier work

The classical $(2,3)$ dimension formula is known. Weaver [5, Theorems 8–9] proves the full moment spectrum in that case, and El Jaouhari [6] proves the sharp integrability range. Weaver [7] obtains the exact quadratic tail and linear bounds on energy. Paper 434 [1] proves convergence of the classical energy increments, recovery of the shared length and a critical fluctuation law. Farrior and Sultanow [8] give a stopped-shell approach to rapid convergence of the classical primitive energy. Our calculation extends the ranking by real size to arbitrary marks and signs, solves the general dimension question in [4] and treats critical orders that need not be integers. The critical argument below proves an analytic estimate for the interaction of different first edges. It gives the second term in (9) without a functional limit theorem. We do not claim the classical leading window law of [1] as new.

The restriction to paths below a real cap in Section 4 is related to the bounded real restrictions of [5] and the first-entry laws of [9]. The latter are different from the unrestricted measure in (4). At the extreme end of the spectrum, [4] gives a logarithmic prefactor in the uniform binary bound. Mahler [10] proved strict increase and bounds $1.450928<L<1.494950$ for the classical fixed class, as well as decay for other fixed integers. Mahler [11, Theorem 5] determines the extremal dimension at the higher ternary biases. We locate the largest class among **all moving residues** and bound its gap to every competitor. Our numerical construction uses the superharmonic comparison of [10].

For tilted ternary laws, Leen [12, Theorems C and D] gives the entropy dimension and the obstruction to a square-integrable density. Ibrahimi [13, Theorem 2.1] proves exponential decoding in the binary positive-drift range. The finite-precision results of [14] include the separate boundary of zero real drift. Our carry argument builds on [15, Section 4]. Its use here is on an auxiliary distribution, even when the original distribution has negative drift. It allows several nonzero symbols, a composite target modulus and offsets sharing factors with that modulus. The distinction between the two distributions is central to (6) and (8).

| Question | Ingredient |
|---|---|
| What determines the exponential rate? | Fixed-length integer ranking, Section 2 |
| How much survives when histories are grouped? | Decoding after taking powers of the input weights, Section 3 |
| What happens at the crossing? | A split at the largest real multiplier, Sections 4–5 |
| Which single residue is largest? | Excess division counts and the two competing lifts of the fixed point, Sections 6–7 |

## 2. Ranking integer numerators

A word with $n$ edges and $t$ total digits gives the ordinary integer $C=d^t Z_n$. Digit strings here end at a nonzero symbol. In the reading order of (2), appending a digit $i$ after $j$ nonzero digits updates the numerator to

$$
                        d C + m^j c_i .
 \tag{12}
$$

From the new count $k$ and numerator $C'$ the appended digit is $-m^{-k}C'\bmod d$. This works also for zero. Remove its term, divide by $d$ and repeat. In particular all the numerators at fixed $n,t$ are distinct. Equal output residues at these parameters force the numerators to differ by a multiple of $m^n$.

Put $V=1+|C|/m^n$. At fixed $t$ in one cell at most $1+2B$ representatives have $V\le B$. Consequently, for every subset of $N$ representatives in that cell at this length,

$$
                       N^r\ll_r \sum_w V(w)^{r-1}.
 \tag{13}
$$

Indeed the $k$th smallest $V$ is at least a fixed constant times $k$. No cancellation assumption on the real sum has entered the estimate.

### 2.1. Changing the input weights

For a real order $r>1$ denote by $\mathbb P_r$ the product law with edge probabilities $w_e^r/M_r$. We call it the escort law and always specify the order. Its marks are still uniform among nonzero digits and its gap probabilities are $(1-q^r)(q^r)^{g-1}$. Denote the original probability of a word $w$ by $p_w$, the product of its edge weights. With $s=r-1$ and $c_*=\max_i|c_i|$,

$$
 V\le 1+\frac{c_*}{m}\sum_{j=1}^n\prod_{l=j+1}^n\frac{d^{g_l}}m,
 \qquad \mathbb E_r (d^g/m)^s=U_s
 \tag{14}
$$

when the geometric moment is finite. Subadditivity for $s\le1$ and the power-mean inequality otherwise give

$$
 \mathbb E_r V^s\ll (1+n)^{\max(1,s)}\max(1,U_s)^n .
 \tag{15}
$$

For the fair law $U_s=1/(m^s M_r)$. Restrict first to $t\le Bn$. The weight of each word at length $t$ is $d^{-t}$. Use Hölder in the at most $Bn+1$ lengths at a cell, followed by (13), to obtain

$$
 \sum_z\mu_{n,\{t\le Bn\}}(z)^r
       \ll_r(1+Bn)^{r-1} M_r^n\mathbb E_r V^s .
 \tag{16}
$$

Here a subscript event denotes the unnormalized output mass on that event. The discarded total probability is at most $\exp(-aBn)(\mathbb E\exp(ag))^n$ for any small fixed $a>0$. Choose $B$ sufficiently large, and use that the $\ell^r$ norm of discarded masses is at most their sum. The lower bounds on $E_r(n)$ are $m^{-sn}$ by Jensen and $M_r^n$ by keeping each word power separately. This proves (4) and gives a polynomial prefactor at the larger of the two exponential rates.

For Shannon entropy, monotonicity in the order gives the lower rate by letting $r$ decrease to one. The entropy cannot exceed $n\log m$ or the entropy $nd\log d/(d-1)$ of the edge list. At infinity use $\max \mu_n\le E_r(n)^{1/r}$ and $\max \mu_n\ge\max(m^{-n},d^{-n})$, the last inequality from one unit-gap history. Let $r$ increase to infinity. This proves Theorem 1. $\square$

![Exact dimension curves for the classical case, two larger multipliers and a composite modulus.](supplement/dimensions.png)

**Figure 1.** The dimension in (4) as a function of the real moment order. At $(d,m)=(3,5)$ the departure from full dimension occurs at about $1.090655$. At $(2,3)$ and $(3,4)$ it occurs at two. The binary multiplier five already has dimension below one at order one.

### 2.2. A bound for rare subfamilies

We need to bound the original output norm of a restricted family by its probability under the escort law. Compare the classical quadratic estimates of [8, Lemmas 4.2–4.3]. Separating by real size first allows us to use the same power estimate at nonintegral orders and with several marks. Suppose on an event $A$ of $n$ edges we have

$$
             \mathbb E_r[\mathbf1_A V^{s'}]\le C,\qquad s'>s=r-1 .
$$

Then for every event $B$ on these edges,

$$
          \|\mu_{n,A\cap B}\|_{\ell^r}
          \le C' M_r^{n/r}\,\mathbb P_r(B)^\delta
 \tag{17}
$$

for some $\delta>0$. The constants can be taken uniform when $r$ varies in a compact subinterval of $(1,\infty)$ with a fixed positive margin in $s'-s$ and uniform moment bound.

Here we must avoid a growing cost for all possible clocks. At fixed $n$, the common word weights $u_t=q^{t-n}(b/(d-1))^n$ have ratio $q$ in $t$. For $0\le N_t\le D$ we have

$$
        \left(\sum_t N_t u_t\right)^r
                  \le C_{r,q}D^{r-1}\sum_t N_t u_t^r.
 \tag{18}
$$

Write $A_0=\sum N_t u_t^r$ and split at $u_t=(A_0/D)^{1/r}$ if both are positive. The larger terms in the linear sum cost at most $A_0(A_0/D)^{(1-r)/r}$. The others cost at most $D(A_0/D)^{1/r}/(1-q)$. This proves (18).

On each shell $2^a\le V<2^{a+1}$, $a\ge0$, we can take $D=5\cdot 2^a$ by the spacing at fixed length. Use (18) within a cell, sum over cells and take the triangle inequality over shells. Apart from $C'M_r^{n/r}$ the cost is bounded by

$$
             \sum_{a\ge0}2^{as/r}
                  \min\{\mathbb P_r(B),C2^{-as'}\}^{1/r}.
$$

Bound the minimum by the product of the first entry to power $\theta$ and the second to power $1-\theta$, with $0<\theta<1-s/s^\prime$. This proves (17). Under (7) we may take $A$ to be the entire space: by continuity the contraction in (14) persists at a slightly larger power $s'$ with the **same** escort law. Sum the geometric bounds by subadditivity for $s^\prime\le1$ or Minkowski otherwise.

## 3. Distinguishing the first edge

### 3.1. A decoding lemma for several marks

Consider an independent digit law with total probability $\beta$ of a nonzero digit and equal mass $\beta/(d-1)$ on each such digit. Suppose

$$
            \beta>\log d/\log m,\qquad 1-\beta\ne\beta/(d-1).
 \tag{19}
$$

There is a decision rule for the first edge from $Z\bmod m^n$ with error $O(\exp(-cn))$. The constants can be uniform for $\beta$ in a compact subset of the open range (19). We first prove this for the first digit, including zero.

Fix two different first digits. Take the two subprobabilities on output cells specifying these first digits, of masses $s_z,t_z$. On the product of their conditional digit histories in each shared cell put mass $\sqrt{s_z t_z}$. Denote the resulting measure by $\Lambda$. As in [15, (9)],

$$
     \Lambda(E\times F)\le \sqrt{\mathbb B_\beta(E)\mathbb B_\beta(F)}
 \tag{20}
$$

for any separate events, where the probabilities on the right refer to the original independent digit law of parameter $\beta$ on each side. This follows from Cauchy after replacing the product of the two conditional probabilities by its square root. The subscript on $\mathbb B_\beta$ denotes nonzero digit probability.

Use the first $n$ **digits** of each history, regardless of the number of edges by then. After $t$ digits let $Q_t,P_t$ be the two nonzero counts and $C_t,C'_t$ their numerators from (12). Write $u=Q_t-P_t$, $e=\min(Q_t,P_t)$ and $z=(C_t-C'_t)/m^e$. This is integral since the two full outputs agree modulo $m^n$ and the unseen portions are divisible by $m^e$ after multiplication by $d^t$. For digits $i,j$ next and $a_i=\mathbf1_{i\ne0}$ we have

$$
 \begin{aligned}
 u'&=u+a_i-a_j,\\
 m^{e'-e}z'&=d z+m^{u_+}c_i-m^{(-u)_+}c_j,\\
 z'&\equiv -m^{(u')_+} i + m^{(-u')_+}j\pmod d.
 \end{aligned}
 \tag{21}
$$

In the last line cancel the power of $m$, using $c_i\equiv-mi\bmod d$ and absorbing the extra factor of $m$ on a nonzero digit. For given new state and digit pair the old state is unique if it exists, since $e'-e=\min(u_++a_i,(-u)_++a_j)$. The initial state is $(0,0)$. A return to $(0,0)$ requires equal digits and the same preceding state. It is therefore impossible after the distinct first digits.

Call a step charged when $z'\not\equiv0\bmod d$. The last congruence in (21) is a permutation of the second digit given the first. On a charged step it moves zero. If the individual digit masses are $\pi_i$, then $\sum_i\sqrt{\pi_i\pi_{\sigma(i)}}$ is at most one for every permutation, and at most some fixed $\theta<1$ for every permutation moving zero. This uses the unequal masses in (19). Sum products of geometric-mean weights backwards from a fixed endpoint. Paths with at least $\delta n$ charges then cost at most $\theta^{\delta n}$, since dividing each charged row by $\theta$ leaves every backward row sum at most one.

By Hoeffding and (20), outside mass $O(\exp(-c_\epsilon n))$, all prefix counts on each side are within $\epsilon n$ of their means. At the final time the number of possible states on that event is $\exp(O(\epsilon n)+O(\log n))$. Indeed the counts differ by at most $2\epsilon n$, and the monomials of $C_n/m^e,C'_n/m^e$ are bounded by a constant times $\exp(O(\epsilon n))(d/m^\beta)^{n-t}$ for a digit at time $t$. This follows by subtracting two prefix counts. The ratio is below one. For fixed small $\delta$, choose $\epsilon$ small enough. Summing the backward estimate over the possible endpoints, and using (20) for individual cylinder pairs, excludes $\delta n$ or more charges at exponentially small cost.

### 3.2. Long stretches without charges

Prescribe the positions and the two digits of fewer than $\delta n$ charged steps. This costs $\exp(O_d(\delta\log(2/\delta))n)$ choices. Elsewhere zero status agrees, $u$ is constant and $j=m^u i\bmod d$. The second string is now determined by the first and the prescription.

At a nonzero $u$ there is a block of fixed length for which at least one of two candidate first strings is impossible. Let $h$ be the largest integer such that $m^h$ divides every $c_i$ with $i\ne0$. If $u>0$, choose $i$ with partner $j$ such that $m^{h+1}\nmid c_j$. If $u<0$ choose such an $i$ itself. Then

$$
 D=m^{u_+}c_i-m^{(-u)_+}c_j
$$

is divisible by $m^h$ and not by $m^{h+1}$. Fix an integer $l>h+1+\log_2 d$. The first string $i^l0$ and the first string $0i^l$ cannot both extend a given state through an uncharged block. Writing $B_l=\sum_{k=0}^{l-1}d^{l-1-k}m^k$, feasibility of both would require divisibility by $m^l$ of $d^lz+D B_l$ and $d^{l+1}z+D B_l$. Hence $m^l\mid(d-1)D$ since $B_l$ is coprime to $m$. Take a prime divisor $p$ of $m$ with $\nu_p(D)<(h+1)\nu_p(m)$ to contradict this. This uses divisibility in the integers even for composite $m$.

If at least $n/4$ positions are in such stretches, use disjoint blocks of length $l+1$ within them. Only $O(l(\delta n+1))$ positions are lost at ends. Conditional on past first digits each test excludes a word of probability bounded below, since the entering state is determined or the history has already failed. This bounds the first marginal exponentially. Apply (20) and sum over the prescriptions, taking $\delta$ sufficiently small.

The remaining case has at least $n/2$ positions in uncharged stretches with $u=0$ of length $L\ge L_0$, for $L_0$ fixed large and $\delta$ small enough after $L_0$. These are identical-symbol stretches. On entry the carry $z$ is nonzero and must be divisible by $m$ to the power of their count, by (21). Fix $\beta'$ strictly between $\log d/\log m$ and $\beta$. To each such stretch associate one of the following deficient intervals, with a specified side:

* the stretch itself, if its count is at most $\beta' L$;
* an interval immediately preceding the stretch, of length at least $\lfloor L/10\rfloor$ and count at most $\beta'$ times length on that side.

One must exist. Otherwise every long suffix of the past supplies its full lower count bound. At the equal entering counts, divide each ordinary numerator by the common $m$ power. For suffix lengths at least $\lfloor L/10\rfloor$ sum the geometric series with ratio $d/m^{\beta'}<1$. The shorter lengths contribute $O(d^{L/10})$. Hence $|z|<m^{\beta' L}$ for large $L_0$, contrary to divisibility.

Greedily select disjoint deficient intervals on the common time axis in decreasing order of length. Each rejected interval meets a selected one at least as long, and its associated stretch lies within an enlargement of that selected interval by at most 15 lengths on each side. Thus the total selected length is at least $n/62$ and one side supplies at least $n/124$. The cost of choosing such a family on that side is $\exp(O((\log L_0)/L_0)n)$ by counting the ordered endpoints of at most $11n/L_0$ disjoint intervals, allowing coincident endpoints. For each fixed choice, independence and Hoeffding give an exponentially small probability with exponent independent of $L_0$. Apply (20), first fixing $L_0$ large and then $\delta$ small. All these bounds are uniform on the stated compact subsets. This proves exponential decay of the overlap for each unequal digit pair.

The most likely first digit thus errs with exponentially small probability by summing the off-diagonal affinities. For the full first edge, truncate the first gap at $n$ at an exponentially small cost. For every two candidate edges remove all their common leading zeros. This is a unit rescaling of the observations and leaves the precision unchanged. The remaining first digits differ. Their overlap is bounded by the digit estimate since the two restricted subprobabilities are dominated by the corresponding digit masses. Sum over the polynomial number of edge pairs. This proves the decoding lemma. $\square$

### 3.3. Proof of Theorem 2

Under the escort law of order $r$, the nonzero digit probability is $\beta=1-q^r$. Condition (7) implies $\mathbb E_r\log(d^g/m)<0$ by Jensen, hence $\beta>\log d/\log m$. The last condition in (7) excludes equal digit masses. Use the first-edge decision rule of Section 3.1 for this escort. The error event $B$ has probability $O(e^{-cn})$ under that law. Under the original law the submass $y(z)$ of words assigned to a wrong first edge therefore satisfies $\|y\|_r\ll M_r^{n/r}e^{-c'n}$ by (17). The same bound without the exponential applies to $\mu_n$.

Write $\mu_{n,e}$ for the part starting with edge $e$. At every cell

$$
 0\le\mu_n^r-\sum_e\mu_{n,e}^r
      \le\mu_n^r-(\mu_n-y)^r\le r\mu_n^{r-1}y .
$$

The sum over all cells of the individual edge powers is exactly $M_r E_r(n-1)$ by the bijection onto the edge image. Hence by Hölder,

$$
 0\le E_r(n)/M_r^n-E_r(n-1)/M_r^{n-1}\ll e^{-c'n}.
 \tag{22}
$$

The sequence starts at one, proving (6). In the fair case $d^s q^r=1/d$ and $U_s=1/(m^s M_r)$, so the indicated assumption suffices.

At $(d,m)=(2,3)$ put $p=\log_3 2$. For $b\ge p$ we have $q\le1-p<1/2$, and

$$
 \frac{1-(2/3)^s}{1-3^{-s}}>1-p\ge q(2q)^s,\qquad s>0 .
$$

The strict inequality uses the decrease of $(1-e^{-t})/t$. Rearranging gives $U_s<1$. Also, (7) holds at $r=2$ for every $1/2<b<1$, since $U_1<1$ then reduces to $4q^2<1$. This gives (6) at order two all the way down to the strict boundary of that range. In particular at $b=p$ the second and fourth residue moments have exponential bases $b/(2-b)$ and $b^4/(1-(1-b)^4)$, respectively.

For a depth-$h$ prefix, first keep the distinct word prefixes separate and then raise each contribution to the power $r$. The resulting masses are dominated by the full cell powers and sum to $M_r^h E_r(n-h)$. After normalization their projection to depth $h$ is the law of the independent escort prefix. The missing fraction is $O(e^{-c(n-h)})$ by (22), giving the claimed total variation estimate. At integer $r$, with $L$ the common initial edge count of all $r$ words, we have exactly

$$
 \Pr(n-L\le k\mid\text{collision})
     =\frac{E_r(k)/M_r^k}{E_r(n)/M_r^n},\qquad 0\le k\le n .
 \tag{23}
$$

The mass function is the sequence of nonnegative increments, including the starting one, divided by their partial sum. Equation (22) gives exponential convergence in total variation and the exponential tail. $\square$

## 4. Interactions between different first edges

For the rest of Sections 4 and 5 assume the hypotheses of Theorem 3. Use $a_e=m d^{-g}$, $A_i=\prod_{j=1}^i a_{e_j}=m^i d^{-T_i}$ and $A_0=1$. Then $K(u)=\mathbb E a_e^{u-1}$. We have $K(1)=1$ and $(\log K)'(1)=\log m-d\log d/(d-1)<0$. Since $\log K$ is strictly convex and $K(u)\to\infty$, the crossing $R>1$ is unique. Under the order-$u$ escort the mean of $\log a_e$ is $(\log K)'(u)$, strictly positive in an open neighborhood of $R$. At $R$ the mean and variance are

$$
 \chi=\log m-\frac{\log d}{1-d^{-R}},\qquad
 v=(\log K)''(R)=\frac{d^R(\log d)^2}{(d^R-1)^2}.
 \tag{24}
$$

### 4.1. Capped continuations

We use [3, Definition 1.2, Theorem 1.3 assumptions and Proposition 4.1] with their $p,q,r(i)$ equal to our $d,m,c_i$. Their (4.1) is (2) at the fair law. The positivity, congruence, coprimality and strict drift hypotheses hold. For the classical example see also [2, Proposition 1.14]. In terms of densities on all of $\mathbb Z_m$ the input is

$$
                \|f_n-f_l\|_1\ll_B l^{-B},\qquad n>l\ge1
 \tag{25}
$$

for every $B>0$. Indeed uniform lifting of the depth-$l$ law is exactly conditional expectation on that partition. Completeness and the prescribed marginals give a limiting density $f$, with $f_n=\mathbb E_\lambda(f\mid\mathcal F_n)$ for the partition $\mathcal F_n$ into depth-$n$ cylinders. For $1<u<R$ choose $u<w<R$. By (16) the $L^w$ norm of $f_n$ is polynomial in $n$. Interpolate consecutive differences with (25) and sum to get convergence faster than any inverse power in $L^u$.

We need stronger integrability for a restricted measure. Let $\sigma_n$ be the subdensity obtained by requiring $A_j\le1$ for $1\le j\le n$, with $\sigma_0=1$. Retain the first edge as a label when $n\ge1$. Then $\sigma_n$ and its limit $\sigma$ have bounded norms at every fixed finite order, and

$$
        \left\|\sum_e|\sigma_{n,e}-\sigma_e|\right\|_u
                   \ll_{u,B}(1+n)^{-B},\qquad 1\le u<\infty.
 \tag{26}
$$

Here subdensities use the original weights without dividing by the probability of the cap.

First, $\|\sigma_n\|_\infty\ll(1+n)^2$. At total length $t$ the cap bounds $|Z_n|$ as a real number by $c_* n/m$, since the $j$th term has size at most $c_* A_j/m$. Spacing gives at most $1+2c_* n d^t/m^{n+1}$ representatives per cell. Multiply by $m^n d^{-t}\le1$ for a nonempty group to obtain $O(1+n)$ at that $t$. Sum to a large fixed multiple of $n$; the omitted probability times $m^n$ is exponentially small.

Next freeze the cap after $l=\lfloor n/2\rfloor$ edges. The mass lost in restoring it is exponentially small, also for an infinite continuation, since for $1<u<R$ the sum of the probabilities of $A_j>1$ over $j>l$ is at most $\sum_{j>l} K(u)^j$. At a fixed allowed prefix, pushing forward $f_{n-l}$ or $f$ into its image cylinder preserves their $L^1$ distance. Average over prefixes, keeping the first label. Thus (25) gives the rapid convergence in (26) at order one. Interpolating consecutive labeled differences using the polynomial supremum bound and summing gives (26) at every finite order. The limiting cap density is the density of the infinite restricted measure, by the same comparison.

### 4.2. The date of maximum multiplier

Split each history at the date $i$ maximizing $A_j$ over $0\le j\le n$. There are no ties since $m,d$ are coprime. The prefix of length $i$ is a strict record, meaning $A_i>A_j$ for $0\le j<i$. The remaining edges independently obey a **fresh** unit cap, in the sense that the event of having maximum date $i$ factors as the record condition and this cap. Use $g_{i,n,e}$ for the subdensity with date $i$ and first edge $e$, and write $g_{i,n}=\sum_e g_{i,n,e}$. These sum over dates to $f_n$. At date zero the subdensity is $\sigma_n$. We also have $g_{i,\infty,e}$ since under the original fair law $A_j\to0$ almost surely by the law of large numbers.

For $i\ge1$, any further event $B$ on the first $i$ edges and all real $u$ in a sufficiently small closed neighborhood of $R$, we claim

$$
       \|g_{i,n;B}\|_u\le C K(u)^{i/u}\mathbb P_u(B)^\delta
              \qquad(n\ge i,\text{ including }n=\infty).
 \tag{27}
$$

Indeed on a record $V\le1+(c_*/m)\sum_{j=1}^i A_j/A_i$ and each ratio is at most one. For a small $\theta>0$ we have $\mathbb E_u a_e^{-\theta}\le c<1$ uniformly there by the positive escort drift. Thus for any fixed large $k$ the $k$th moment of each ratio restricted to the record is at most $c^{i-j}$, by dropping the record condition after lowering its power to $\theta$. Minkowski gives bounded moments of $V$ of any fixed order on the record, without conditioning the independent edges on the maximum date. Apply (17). Converting its mass norm to a density norm multiplies by $m^{i(1-1/u)}$. In each depth-$i$ class the different prefix maps transport the suffix cap by a bijection preserving normalized Haar measure. Use the triangle inequality in the class and the bounded $L^u$ norm of that cap. This proves (27).

With $i\ge1$ the first label is already part of the prefix. The same argument with the cap difference yields

$$
 \left\|\sum_e |g_{i,n,e}-g_{i,\infty,e}|\right\|_u
 \ll_{B'} K(u)^{i/u}(1+n-i)^{-B'}.
 \tag{28}
$$

The case $i=0$ uses (26). Uniformity of the cap bounds follows by using a fixed larger finite norm. In particular the sum of the $L^R$ norms through date $i$ is $O(1+i)$.

### 4.3. An analytic estimate across the critical order

Write $f_{n,e}$ for the part of $f_n$ beginning with edge $e$. On its image it equals $a_e f_{n-1}\circ F_e^{-1}$ and it vanishes elsewhere. Define $f_e$ with $f$ in place of $f_{n-1}$. For nonnegative summable vectors $x$ put $|x|=\sum_e x_e$ and

$$
 \begin{aligned}
 \mathcal D_z(x)&=|x|^z-\sum_e x_e^z,\qquad 0^z=0,\\
 G_n(z)&=\mathcal D_z((f_{n,e})_e),\quad I_n(z)=\int G_n(z)\,d\lambda,\\
 G(z)&=\mathcal D_z((f_e)_e),\quad I(z)=\int G(z)\,d\lambda .
 \end{aligned}
 \tag{29}
$$

For complex orders we take the real logarithm of each positive base. The difference is taken pointwise. The individual integrals forming the difference may be infinite at the limit. Write $G_n(z)$ and $G(z)$ for functions of the output point, with $z$ here denoting the order.

**Interaction lemma.** On some complex disk about $R$ the function $I(z)$ is analytic. On a smaller closed disk and for every $B>0$,

$$
 \|G_n(z)-G(z)\|_1\ll_B (1+n)^{-B}.
 \tag{30}
$$

There also exists $\epsilon>0$ such that $\|G_n(r)\|_{1+\epsilon}$ is bounded uniformly in $n$ for real $r$ in a neighborhood of $R$.

**Proof.** We give a uniform bound for the increment when the date-$i$ vector is added to all preceding dates. For real $r>1$, $\mathcal D_r$ is increasing in every coordinate. For complex $z$ with $r=\operatorname{Re}z>1$ in a compact set,

$$
               |\mathcal D_z(x)|\le C\mathcal D_r(x).
 \tag{31}
$$

In fact, add one coordinate at a time. A scalar cross difference $(s+t)^z-s^z-t^z$ is the integral of $z(z-1)(x+y)^{z-2}$ over $[0,s]\times[0,t]$. Take absolute values, then finite truncations and limits. The identical domination holds for a mixed difference over a nonnegative base.

Fix a small $\eta>0$ and let $l=\lfloor\eta i\rfloor$. Denote the contributions of dates below $l$, dates from $l$ through $i-1$ and date $i$ by vectors $X,Z,Y$ respectively. We treat $l\ge1$, since finitely many earlier increments are bounded by (27). Compare the full increment to $\mathcal D_z(Z+Y)-\mathcal D_z(Z)$. By the mixed-difference bound their difference is bounded in modulus by a constant times

$$
   (|X|\,|Y|)^s (|X|+|Z|+|Y|)^{r-2s},
             \qquad s=\min(1,r/2).
 \tag{32}
$$

Indeed for $r\ge2$ bound the second derivative by a constant times the largest argument to power $r-2$. For $1<r<2$ remove the nonnegative base to upper bound the real mixed difference, then take the geometric mean of the two bounds $C|X||Y|^{r-1}$ and $C|Y||X|^{r-1}$. For the sum of coordinatewise differences the same estimates follow by summing products at $r\ge2$ and Cauchy at $r<2$.

Choose $u<R$ close to $R$ and set $1/v=2/r-1/u$. Take the disk sufficiently small that $v>R$ and both orders are in the range of (27). By Hölder the integral of (32) is at most

$$
 C(\|\,|X|\,\|_v\|\,|Y|\,\|_u)^s
       \|\,|X|+|Z|+|Y|\,\|_r^{r-2s}.
$$

The second factor in the product in parentheses decays like $K(u)^{i/u}$. The first costs at most $C(1+i)K(v)^{l/v}$. Choose $\eta$ small enough for exponential decay at $r=R$. By (27) the last norm is bounded by $C(1+i)\max(1,K(r)^{i/r})$. Shrink the disk to preserve a fixed exponential saving.

For $Z+Y$, decide the first edge using the initial $l$ residue digits by the decoder of Section 3 for the order-$r$ escort. The escort zero probability is $d^{-r}$, and (19) holds uniformly here by the positive drift. For every date $j$ in $[l,i]$ the error condition depends on the initial $j$ edges and has unconditioned escort probability $O(e^{-c l})$. By (27) the sum of the wrong-label parts of $Z+Y$ has $L^r$ norm at most

$$
             C(1+i)\max(1,K(r)^{i/r})e^{-c' l}.
$$

At a cell, $\mathcal D_r(x)\le r|x|^{r-1}(|x|-x_{e_*})$ for any chosen label $e_*$. Use this inequality, (31) and Hölder, shrinking the disk again if necessary. This gives exponential decay for the integral of the absolute increment on the recent dates, including the term with $Z$ alone. Altogether the $L^1$ norms of the successive complex increments are $O(e^{-c_0 i})$, uniformly in $n\ge i$ including infinity.

For real $r$ nearby the increments also have $L^2$ norms at most $C e^{C i}$: (27) is needed only on a small neighborhood of $R$, so here use instead the elementary bound $m^j$ for the density of each prefix of length $j$, the triangle inequality and the uniform finite norms of the cap in (26). Interpolation gives a summable geometric bound in $L^{1+\epsilon}$ for some $\epsilon>0$. This proves the last assertion.

To compare the two interactions truncate the sum of increments at $i\le C_B\ln(n+2)$. The discarded terms are $O_B(n^{-B})$ for large $C_B$. For retained components use (28) and

$$
 |\mathcal D_z(x)-\mathcal D_z(y)|
 \le C (|x|+|y|)^{r-1}\sum_e|x_e-y_e|.
$$

All growing factors in (27) and (28) on the truncated range are polynomial in $n$ with degree fixed once $B$ is fixed. Choose a higher power in (28). This proves (30). At infinity the sum indeed equals (29) since the record decomposition covers almost every input and the label vectors converge in their sum norm almost everywhere. At each finite depth the integrals are analytic for $\operatorname{Re}z>1$ by the finite cell partition and locally uniform summability over the edge masses. Uniform convergence gives analyticity at the limit. $\square$

## 5. The critical law and the information in a collision

### 5.1. Linear growth and the transition window

By the first-edge identity, with $H_0(z)=1$,

$$
        H_n(z)=K(z)H_{n-1}(z)+I_n(z).
 \tag{33}
$$

Indeed the integral of the $z$th power of the individual edge density is $a_e^z/m$ times $H_{n-1}(z)$. Set $I=I(R)$. This number is strictly positive. Otherwise at almost every output at most one edge density would be positive. Under a random edge sequence with output $Z$ and shifted output $Z'$ we would have $f(Z)=a_{e_1}f(Z')$ almost surely, since the sampled label has positive component density almost surely. Iteration gives $f(Z)=A_j f(Z^{(j)})$. The right side tends to zero in probability by negative drift and identical marginal distributions of the finite random variables $f(Z^{(j)})$. But $f(Z)$ is positive almost surely.

The first identity in (8) follows by summing (33) at $R$, with

$$
              C=1+\sum_{j\ge1}(I_j(R)-I).
 \tag{34}
$$

For real $1<u<R$ near the crossing, (25) and the integrability argument give

$$
               \int f^u\,d\lambda=\frac{I(u)}{1-K(u)} .
$$

For $u>R$ near the crossing, Theorem 2 and (33) give

$$
  L_u=1+\frac{I(u)}{K(u)-1}
        +\sum_{j\ge1} K(u)^{-j}(I_j(u)-I(u)).
$$

The last series stays bounded as $u\downarrow R$ by (30). Indeed $L_u=\lim H_n(u)/K(u)^n$ by (3) and (6). Thus the two singular coefficients match:

$$
   \lim_{u\uparrow R}(R-u)\int f^u\,d\lambda
   =\lim_{u\downarrow R}(u-R)L_u=I/\chi .
 \tag{35}
$$

For the finer expansion put $\mathcal E(t)=\int_0^1 e^{t x}\,dx$ and $z=R+\tau/n$. Take the analytic logarithm near $K(R)=1$. Then $\Gamma=n\log K(z)=\chi\tau+v\tau^2/(2n)+O(n^{-2})$ on every compact set of complex $\tau$. Iteration gives

$$
 H_n(z)=K(z)^n+I(z)\sum_{j=0}^{n-1}K(z)^j+
         \sum_{j=1}^n K(z)^{n-j}(I_j(z)-I(z)).
$$

The sum of the first and last terms equals $C e^{\chi\tau}+O(n^{-1})$. In fact (30) and Cauchy's derivative estimate on a smaller disk bound the differences and their first derivatives by summable sequences even after multiplication by $1+j$. For the middle sum use the trapezoidal rule on the exponential, uniformly for bounded $\Gamma$:

$$
        \sum_{j=0}^{n-1}e^{\Gamma j/n}
          =n\mathcal E(\Gamma)+(1-e^\Gamma)/2+O(1/n).
$$

This proves (9), with the entire correction

$$
 \begin{aligned}
 J(\tau)={}& C e^{\chi\tau}+\tau I'(R)\mathcal E(\chi\tau)\\
       &+\tfrac12 I\left[1-e^{\chi\tau}+v\tau^2\mathcal E'(\chi\tau)\right].
 \end{aligned}
 \tag{36}
$$

At $R=2$ the crossing requires $m=d+1$. For any integer $R\ge3$, $1+d+\cdots+d^{R-1}$ is strictly between $d^{R-1}$ and $(d+1)^{R-1}$ by binomial expansion, so it cannot be $m^{R-1}$. When $R=2$, the probability of sharing at least $h$ edges given collision is $H_{n-h}(2)/H_n(2)$ by the same calculation as (23). Equation (8) gives the uniform prefix limit with error $O(1/n)$.

### 5.2. Density tail

The renewal step follows the strategy in [7, Section 8] and the smoothing method of [16]. We include the needed renewal argument since the support lies in a translate of a lattice.

Let $\nu$ be the probability law of $\log a_e$ under $\mathbb P_R$, so that the mass for a specified edge is $a_e^R/m$. Its mean is $\chi>0$. Put

$$
       H(t)=e^{Rt}\lambda\{f>e^t\},\qquad
       B(t)=H(t)-(\nu*H)(t),
$$

with convolution using $H(t-x)$. By the edge change of variables $B(t)$ equals $e^{Rt}$ times the integral of $\mathbf1_{\{f>e^t\}}-\sum_e\mathbf1_{\{f_e>e^t\}}$. This signed expression is absolutely integrable jointly in the two variables. Indeed set $M=\max_e f_e$ and $U=f-M$ pointwise, selecting one maximizer. Integration of the absolute indicator difference with weight $e^{Rt}$ costs at most

$$
  \frac{f^R-M^R+\sum_e f_e^R-M^R}{R}
  \le\frac{1+2/(R-1)}R G(R).
$$

The sum off the maximum is at most $M^{R-1}U$, whereas $f^R-M^R\ge R M^{R-1}U$. Thus $\int_{\mathbb R}B=I/R$ by signed integration.

For a function $h$ use the smoothing $\widetilde h(t)=\int_{-\infty}^t e^{s-t}h(s)\,ds$. The function $\widetilde B$ is continuous with summable suprema on unit intervals. This follows by summing the resulting geometric bound for the kernel on each interval against $|B|$. For $1<u<R$, Markov’s inequality gives $H(t)\le C_u e^{(R-u)t}$, and $\int e^{-(R-u)x}\,d\nu(x)=K(u)<1$. Iterating the smoothed equation therefore gives

$$
          \widetilde H=\mathcal U*\widetilde B,\qquad
          \mathcal U=\sum_{k\ge0}\nu^{*k}.
$$

Here $\nu^{*0}$ is unit mass at zero. To verify the renewal limit, first note that $\mathcal U$ has uniformly bounded mass on intervals of length one. Stop the walk on its first entrance to that interval; subsequent expected visits including the entrance are at most $\mathcal U([-1,1])$, finite by the negative exponential moment just computed. With Fourier convention $\varphi(\xi)=\int e^{i\xi x}\,d\nu(x)$ we have $\varphi(\xi)\ne1$ for every nonzero $\xi$. Otherwise $\xi\log d$ and $\xi\log m$ are both multiples of $2\pi$ by the support $\log m-g\log d$. This contradicts coprimality.

Compare with $\nu_0$, exponential on the positive half-line with the same mean. Its renewal measure is $\delta_0+\chi^{-1}\mathbf1_{x>0}\,dx$ by summing the gamma densities. Insert weights $s^k$ in both renewal sums for $0<s<1$. Their Fourier difference is

$$
       \frac{s(\varphi-\varphi_0)}
            {(1-s\varphi)(1-s\varphi_0)} .
$$

It stays bounded on each compact frequency interval as $s\uparrow1$. Near zero the numerator is $O(\xi^2)$ by the finite second moments and each denominator factor is bounded below by a constant times $1-s+|\xi|$, using the imaginary part and the real bound $1-s$. Away from zero use $\varphi\ne1$. For a Schwartz test with compactly supported Fourier transform use Fourier inversion, dominated convergence as $s\uparrow1$ and then the Riemann–Lebesgue lemma. The convolution with the difference of the two renewal measures tends to zero at positive infinity. Passage in physical space follows from the local mass bound. The tests are dense among continuous functions with summable unit-interval suprema in the sum of those suprema: truncate in space, approximate by smooth compactly supported functions and apply smooth frequency cutoffs converging in the Schwartz topology. The local mass bound passes the conclusion to $\widetilde B$.

It follows that $\widetilde H(t)\to I/(R\chi)$. Equivalently the integral of $x^R\lambda\{f>x\}$ from zero to $T$ is asymptotic to $TI/(R\chi)$. Difference over $[T,(1+\epsilon)T]$ and $[(1-\epsilon)T,T]$, use monotonicity of $\lambda\{f>x\}$ and then send $\epsilon$ to zero. This proves the second assertion of (8) and completes Theorem 3. $\square$

### 5.3. A uniform bound on the error in locating the split

We give a refinement of the recovery statement in [1]. It also has a real-order interpretation when no integral number of colliding samples is available. Use real $r$ near $R$. Give the output density $f_n^r/H_n(r)$ relative to Haar the following extra variable $L$. Choose $L=l$ with mass

$$
 \Pr(L=l)=
 \begin{cases}
  K(r)^l I_{n-l}(r)/H_n(r)&0\le l<n,\\
  K(r)^n/H_n(r)&l=n .
 \end{cases}
 \tag{37}
$$

Given $l$, take $l$ independent escort edges of order $r$, followed by an independent point with Haar density $G_{n-l}(r)/I_{n-l}(r)$ if $l<n$, and a Haar point otherwise. Apply the prefix map to that point. This decomposes the stated output law exactly by iterating the first-edge identity (29). Each step using one label gives total factor $K(r)$ and chooses this escort distribution. For integer $r$ this is the common initial length under collision, by expansion of the powers. At other real orders (37) defines the split, with no interpretation as a nonintegral number of samples. For fixed $k\ge1$, $I_k(r)>0$: the same mark and two first gaps differing by the multiplicative order of $d\bmod m^k$ give the same map on this quotient. By (30), $I>0$ and continuity, all the normalized remainder densities in (37) are uniformly bounded in $L^{1+\epsilon}$, after possibly shrinking the neighborhood of $R$.

For an observation $z\bmod m^h$ use the earliest maximizer

$$
       \widehat L_h(z)=\min\operatorname*{arg\,max}_{0\le j\le h}
                      \{\log f_j(z)-\chi j/2\},\qquad \log 0=-\infty .
 \tag{38}
$$

**Theorem 5.** In the setting of Theorem 3 there are constants $C,c>0$ and a neighborhood of $R$ such that for every real $r$ in it, all $0\le h\le n$, $0\le l\le n$ and all integers $k\ge1$,

$$
   \Pr\{|\widehat L_h-\min(h,l)|\ge k\mid L=l\}\le C e^{-c k}.
 \tag{39}
$$

In particular for the classical pair experiment the error is exponentially tight even conditional on the exact split. We next establish the bound that prevents an early prefix from scoring too highly.

**Lemma.** For an escort word $w$ of length $t$ edges and any point $Z_w$ in its cell, set $A_w=m^t p_w$. Some $\epsilon_1>0$ satisfies

$$
        \sup_t\mathbb E_r\left(\frac{f_t(Z_w)}{A_w}\right)^{\epsilon_1}
                    <\infty
 \tag{40}
$$

uniformly for real $r$ near $R$.

**Proof.** Work first at $R$. Abbreviate $W_t=f_t(Z_w)/A_w\ge1$ and $B_t=(f_t-f_{t,e_1})(Z_w)/A_w$. Then

$$
          \mathbb E_R W_t^{R-1}=H_t(R)=O(t+1)
 \tag{41}
$$

by summing the word masses within each cell. In general, the escort probability of one word is $m^{-t}A_w^R$ at this order. Fix $0<a<\chi$. The event $A_w<e^{at}$ has exponentially small escort probability by an exponential moment of $-\log a_e$. Decode the first edge at order $R$ from $\lfloor\eta t\rfloor$ digits with sufficiently small fixed $\eta>0$. Let $D_t(z)$ denote the total part of $f_t$ having a different first label from the decision at $z$.

We claim

$$
             \|\mathbf1_{\{f_t\ge e^{at}\}}D_t\|_R\ll e^{-ct}.
 \tag{42}
$$

For record dates at least $\lfloor\eta t\rfloor$ use (27) and exponential decoding exactly as for recent dates in Section 4.3. For earlier dates use all of their mass, with norm at some $v>R$ near $R$ at most $C(t+1)K(v)^{\eta t/v}$. Restriction to the indicated set costs a factor at most $\exp[-at(1/R-1/v)]$ by Hölder and $\int f_t=1$. Fix $v$ first, then take $\eta$ small. This proves (42).

On the event of a correct decision and $A_w\ge e^{at}$, the expectation of $B_t^{R-1}$ restricted to the event is at most

$$
                   \int_{\{f_t\ge e^{at}\}} f_t D_t^{R-1}\,d\lambda .
$$

Indeed division by $A_w^{R-1}$ in the expectation leaves weight $m^{-t}A_w$ before summing words. This is exponentially small by (42), (41) and Hölder. Off the event use $B_t\le W_t$, (41) and the exponential bound on its probability to obtain $\mathbb E_R B_t^{(R-1)/2}\ll e^{-ct}$. The exponential estimate for $B_t$ with exponent $\epsilon_1=(R-1)/4$ holds for all nearby real escort orders by Cauchy. The second moment under order $R$ of the length-$t$ likelihood ratio $d\mathbb P_r/d\mathbb P_R$ is $(K(2r-R)/K(r)^2)^t$, whose log rate tends to zero at $R$.

Finally $W_t=B_t+W_{t-1}$ with the second variable evaluated on the suffix after removing the first edge, by the first-edge formula. Start from $W_0=1$ and use subadditivity at exponent $\epsilon_1<1$ since $R\le2$. The summable estimates on the successive suffixes give (40). $\square$

**Proof of Theorem 5.** Put $p=\min(l,h)$. Up to $p$ the prefix has independent escort edges even conditional on $L=l$. For $j<p$ the event that the score at $j$ is at least the score at $p$ requires either

$$
 \log(A_p/A_j)\le 3\chi(p-j)/4
       \quad\text{or}\quad W_j\ge \exp(\chi(p-j)/4).
$$

The first alternative has exponentially small probability in $p-j$ by the uniform positive mean near $\chi$ and the geometric tails. The second does by (40). For $j>p$ we must have $p=l$. Given the prefix, a Haar continuation has conditional mean of $f_j$ equal to $f_l$. Thus the probability that $f_j/f_l\ge e^{\chi(j-l)/2}$ is at most $e^{-\chi(j-l)/2}$ under that comparison law. Use the uniform $L^{1+\epsilon}$ bound for the actual continuation and Hölder to retain an exponential bound. Sum both estimates for distances at least $k$. This proves (39). $\square$

### 5.4. Projected measures in the critical window

Write $Q_{n,h}^{(r)}$ for the projection of the power-weighted output to depth $h$ and $\nu_h^{(r)}$ for the law there of $h$ independent escort edges. For $r=R+\tau/n$ with $\tau$ in any fixed compact real interval, uniformly for $n\ge h\to\infty$,

$$
 d_{\rm TV}(Q_{n,h}^{(r)},\nu_h^{(r)})
  =\frac{\int_0^{h/n}e^{\chi\tau x}\,dx}
         {\int_0^1 e^{\chi\tau x}\,dx}
       \left(1+O\left(\frac{\log(2+h)}h\right)\right).
 \tag{43}
$$

Here total variation is the supremum of differences on events. Indeed conditional on $L\ge h$ the projection is exactly $\nu_h^{(r)}$. The probability $\beta$ of $L<h$ equals the ratio in (43) with relative error $O(1/h)$: sum (37) to $h-1$, using the summable errors of (30), then use (9) or sum to the end. Each summand in the numerator before normalizing is bounded above and below by positive constants. The total variation equals $\beta$ times that between the conditional short-split law and the escort. To separate these last two, test $\widehat L_h\ge h-k$ with $k$ a large constant times $\log(2+h)$. Under the escort this has probability $1-O(h^{-2})$ by (39) at $L=n$. Under the short split the last $2k$ possible dates have conditional probability $O(k/h)$, and the remaining error is $O(h^{-2})$ by (39). This proves (43) even when the ratio tends to zero.

Replacing $\nu_h^{(r)}$ by $\nu_h^{(R)}$ gives the same relative asymptotic with error $O(h^{-1/2})$. The likelihood ratio second moment in the proof of (40) at length $h$ is $1+O(h/n^2)$ by Taylor expansion. This costs $O(\sqrt h/n)$ in absolute variation. The ratio in (43) is comparable to $h/n$. In particular the classical leading curve in [1, Corollary 5] is recovered.

## 6. The largest individual cells

### 6.1. Uniform summation over excess divisions

Suppose $m>d$. For $n\ge1$ let $N_{n,s}(z)$ count the words giving $z\bmod m^n$ with $n$ edges and $n+s$ digits. We prove

$$
               N_{n,s}(z)\le C d^{(1-\eta)s}
               \qquad(n\ge1,\ s\ge0)
 \tag{44}
$$

for constants $C<\infty$ and $\eta>0$ depending only on the map. In the numerator formula, each suffix of $j$ edges has at most $j+s$ digits. Thus $|C_w|/m^n\ll d^s$ by the geometric series in $d/m$. At fixed length all numerators are distinct in a single residue class modulo $m^n$, giving a preliminary $O(d^s)$ bound. The strict saving in (44) is needed to sum the fair weights.

For large $s$ choose $L=\min(n,\lfloor\epsilon s\rfloor)$ with small fixed $\epsilon>0$. Let $k$ be the excess in the first $n-L$ edges. For $k\le s/2$ these edges already determine the required class modulo $m^{n-L}$ and have at most $C d^k$ possibilities, including the empty prefix convention. The remaining choices are bounded by $(d-1)^L\binom{s-k+L-1}{L-1}$. Summing the preliminary bound over $k$ and enlarging the binomial gives at most

$$
                  C' d^{s/2}(d-1)^L\binom{s+L}L\le C'' d^{3s/4}
$$

for $\epsilon$ small by the elementary binomial entropy bound. If $k>s/2$ then $L<n$. In the full numerator, scale the early part by the last $L$ multipliers and use the preliminary real bound on both parts. This yields

$$
             |C_w|/m^n\le C_0[d^s(d/m)^L+d^{s-k}].
 \tag{45}
$$

All the words in this second case compete at the same fixed length in one cell. Their combined count is therefore at most one plus twice the radius in (45) with $k$ replaced by $s/2$. This proves (44).

Put $B=b/(d-1)$. For any $0<q<d^{-1+\eta}$ we obtain

$$
 \begin{aligned}
 R_n(z)&=B^{-n}\mu_n(z)=\sum_{s\ge0}q^s N_{n,s}(z),\\
 \sup_{n,z}\sum_{s\ge L}q^s N_{n,s}(z)&\le C'(q d^{1-\eta})^L .
 \end{aligned}
 \tag{46}
$$

The supremum of $R_n$ is at least one by a single all-unit-gap path. It is nondecreasing in $n$ by prepending a fixed unit-gap edge to the maximizing class. This proves the assertion for the largest fair cylinder in Theorem 4. The argument is uniform over the residue even when it varies with $n$.

At a fixed $z\in\mathbb Z_m$, positive $\limsup R_n(z)$ is equivalent to the existence of an infinite address (an edge list with output $z$) with only finitely many extra zeros. Indeed (46) forces a bounded excess along arbitrarily long compatible prefixes. The corresponding tree is finitely branching and has an infinite path. Conversely such a path gives positive $\liminf$. This set of $z$ is a countable union of finite-prefix images of the all-unit-gap set, including the set itself. In the metric where the depth-$n$ classes have diameter $m^{-n}$ its Hausdorff dimension is $\log(d-1)/\log m$. The number of covering cylinders is at most $(d-1)^n$, while the distribution of independent uniform unit-gap marks has mass at most $C(d-1)^{-n}$ on each cylinder by (44) at $s=0$. The latter bounds every cover from below by summing masses. Finite prefix maps scale distance by a fixed factor.

### 6.2. An explicit estimate for the ordinary map

At $(d,m,c_1)=(2,3,1)$ we can use the following uniform bounds:

$$
 \begin{aligned}
       N_{n,s}(z)&\le16\cdot2^{0.88s},\\
       \sum_{s\ge S}2^{-s} N_{n,s}(z)&\le203\cdot0.921^S .
 \end{aligned}
 \tag{47}
$$

Here $0<C_w/3^n<2^s$ by the same geometric sum. The preliminary estimate is $1+2^s$. Take $s\ge5$, $L=\min(n,\lfloor0.2054s\rfloor)$ and divide the two cases at $k=0.12s$. In the first, the sum is bounded by twice the sum of $2^k\binom{s-k+L}L$ up to that cutoff. The ratio of a term to its successor is at most $(0.88+0.2054)/(2\cdot0.88)<5/6$. The largest term is at most $2^{0.88s}$: the exponent per unit is bounded, at $x=k/s$, by

$$
             x+(1-x+0.2054)H_2\left(\frac{0.2054}{1-x+0.2054}\right),
$$

where $H_2$ denotes binary entropy in bits. It increases for $0\le x\le0.12$, with final value below $0.88$. The entropy comparison is exactly the integer test

$$
        5427^{5427}2^{600}<1027^{1027}4400^{4400}2^{4400}.
$$

This part costs at most $12\cdot2^{0.88s}$. In the second case (45) gives a positive interval of length at most $(3/2+1)2^{0.88s}$, using $3^{1027}>2^{1627}$. Its occupancy is at most one plus that length. Small $s$ follow from the preliminary bound. Now use $2^{-0.12}<0.921$ and sum the geometric series.

For an actual positive odd target $y$ each compatible path is an ancestor in (1). The inequality $2^{n+s}y=3^n x+C_w>3^n$ forces $s>n\log_2(3/2)-\log_2 y$. In particular,

$$
    2^n\sum_{S^n x=y}2^{-s_n(x)}
      \ll \min\{1,\ y^{0.12}(2/3)^{0.12 n}\}.
 \tag{48}
$$

Here we summed with the unrounded base $2^{-0.12}$ in (47). The count at a fixed excess and the bound for a moving target are the useful features of this estimate. For a fixed integer compare the decay estimates in [10].

### 6.3. Limits at fixed binary targets

Take $d=2$, any odd $m\ge3$ and $c=c_1$ odd. Let $x_*=c/(2-m)$, the fixed point of $F_1$. We assume $q$ is in the range of (46). The limit $L(q)=\lim_n R_n(x_*)$ exists by its gap-one loop and the uniform bound. In fact for every $z\in\mathbb Z_m$,

$$
       \lim_{n\to\infty}R_n(z)
         =L(q)\sum_{\substack{w:\ F_w(x_*)=z\\
                        w\ {\rm empty\ or\ last\ gap}\ \ge2}}
                   q^{\sum_{g\in w}(g-1)} .
 \tag{49}
$$

Starting at $x_*$, the innermost gap $g\ge2$ gives $2^{1-g}x_*$, of negative ordinary 2-adic valuation. Each subsequent outer edge strictly decreases that valuation. Thus no nonempty word in the sum can return $x_*$ to itself. The listed words are exactly first hits of $x_*$ by inverse traversal from $z$, including the empty hit. They are prefix-free. Each contributes its excess weight times $R_{n-|w|}(x_*)$ at depth $n\ge|w|$.

Their total weight is bounded by (46), since $R_k(x_*)\ge1$. Histories avoiding the hit and of excess at most a fixed $S$ have bounded length. Otherwise an infinite such history exists by finite branching and is eventually all unit gaps, which forces a hit. The omitted larger excess is uniformly small by (46). This proves (49). In particular the only possible integer with a positive limit is $x_*$ when that fixed point is integral.

For rational $z$ with denominator dividing $B_0$ coprime to $m$, convergence is exponential, with a rate independent of the numerator and a prefactor allowed to depend on $z$. To verify this, along a compatible inverse step $y'=(2^g y-c)/m$ the reduced denominator still divides $B_0$. Write $D(y)=(m-2)y+c$. Then

$$
  D(y')=\frac{2^g D(y)-(2^g-2)c}{m},\qquad
  |D(y')|\le\frac2m(2+B_0|c|)^{g-1}|D(y)|
 \tag{50}
$$

whenever $D(y)\ne0$. Use $|D(y)|\ge1/B_0$ and expand the binomial in the right side. If no hit has occurred through date $n$, the total excess is at least

$$
  \frac{n\log(m/2)-\log(B_0|D(z)|)}{\log(2+B_0|c|)}.
$$

This also controls first hits at $n$ by using $n-1$. At $x_*$ the increment $R_n(x_*)-R_{n-1}(x_*)$ uses a first gap $g\ge2$. A later return is impossible by the valuation argument. At the next point $|D(y')|=(2^g-2)|c|/m$. Apply (50) for the rest with $B_0=m-2$. The total excess is at least a fixed positive multiple of $n$ minus a constant, including the initial $g-1$, since $\log(2+B_0|c|)\ge\log2$. This proves exponential convergence at $x_*$ by (46). Summing over first hits proves the stated rate elsewhere by convolution of exponential bounds. It does not assert uniform convergence over the entire ring.

## 7. Which ternary class has the most mass?

Return to $d=2,m=3,c=1$ and $0<q\le1/2$. Write $R_n(z;q)=(1-q)^{-n}\mu_n(z)$, $B_n(q)=R_n(-1;q)$ and $B_0(q)=1$. Suppress $q$ where unambiguous. The inverse recursion is

$$
 R_n(z)=\sum_{\substack{g\ge1\\ 2^g z\equiv1\bmod3}}
                q^{g-1}R_{n-1}((2^g z-1)/3).
 \tag{51}
$$

The loop $g=1$ at $-1$ gives $B_n\ge B_{n-1}$, and $B_1=1/(1-q^2)$.

### 7.1. Two competing lifts

At $q=1/2$ the three children of the depth-one maximum give the following values by summing the six-periodic residue sequence with its geometric weights.

| Class modulo 9 | 2 | 5 | 8 |
|---|---:|---:|---:|
| $R_2$ | $64/63$ | $16/63$ | $88/63$ |

Let $z$ first differ from $-1$ at depth $l$. At $l=1$ its normalized value is at most $2/3$ at that depth. For $l\ge2$ both noncentral children of $-1\bmod3^{l-1}$ have value at least $16/63$ at depth $l$. Indeed for $l>2$ the first gap one sends a noncentral child to a noncentral child one level earlier, since the new value plus one equals $2(z+1)/3$. The two values sum to $2B_{l-1}-B_l\le B_{l-1}$. Consequently, with

$$
                    W=\max(2/3,L(1/2)-16/63),
$$

each noncentral value is at most $W$. At any $q\le1/2$ every word going to such a cell must use at least one extra zero, since all unit gaps give $-1$. Thus

$$
                  R_l(z;q)\le2q W .
 \tag{52}
$$

For $n=l$ this gives $R_n(z;q)/B_n(q)\le2q(1-q^2) W\le3W/4$.

Induct on $n$ for the remaining case $n>l$. At depth $t=n-l$ the ratio $R_t(y;q)/B_n(q)$ is at most one by induction and monotonicity. On $y\equiv1\bmod3$ only even gaps are legal so it is at most $v=q/(1-q^2)$ by (51) and the same induction including $R_0=1$. On $y\equiv0\bmod3$ it vanishes.

Fix the first $l-1$ compatible gaps for $z$. The last gap at depth $l$ has one prescribed parity if possible. Increasing it by two sends the remaining inverse target $y$ to $4y+1$. Thus its residue modulo three cycles in increasing order. The ratio bounds at residues $0,1,2$ are $0,v,1$. With weights in ratio $q^2$ the worst conditional mean over the three possible starting residues is

$$
       \frac{\max(1+q^4v,v+q^2,q^2 v+q^4)}{1+q^2+q^4}
             =\frac{1+q^4v}{1+q^2+q^4}.
$$

Here $v\le2/3$ and $q^2\le1/4$. Multiply by (52). The resulting factor $2q(1+q^4v)/(1+q^2+q^4)$ increases up to $1/2$, since $1-q^2-3q^4>0$ there and the extra numerator factor is increasing. At $1/2$ it is $50/63$. It follows that

$$
      R_n(z;q)/B_n(q)\le W\max(3/4,50/63)<0.96
$$

using (11). This closes the induction. Even $L(1/2)<3/2$ from [10] suffices for strict uniqueness. In terms of (1), every odd target congruent to $-1\bmod3^n$, for example $2\cdot3^n-1$, achieves the maximum. All other odd targets lie below the factor in (10).

![Rescaled ternary masses for small ranks, distinguished by whether the class is minus one.](supplement/modes.png)

**Figure 2.** For the fair ternary law the maximum and runner-up over all residues are plotted against depth. The horizontal interval is the enclosure of the limiting maximum. The finite points are exact rational calculations in the supplement. The proof for arbitrary depth uses the two lifts above.

### 7.2. A finite upper certificate

Here and in Section 7.3 fix $q=1/2$. We use the comparison of [10] with a newly generated vector and an independent integer checker. For $t\ge2$ a unit modulo three, seek a nonnegative upper bound $U(t)$ for $\sum_{n\ge1}R_n(-t)$. Write $w(t)=4/3$ for $t\equiv1$ and $2/3$ for $t\equiv2\bmod3$. By (51) it suffices that

$$
       U(t)\ge w(t)+
         \sum_{\substack{g\ge1,\ y=(2^g t+1)/3\in\mathbb N\\3\nmid y}}
                         2^{1-g} U(y).
 \tag{53}
$$

All children here are at least two. Iterating the positive affine operator from zero gives the partial depth sums, so a supersolution suffices without a uniqueness assumption. At $t=1$ use the right side without its gap-one loop to bound $L(1/2)$ by telescoping $B_n-B_{n-1}$ for $n\ge2$ and adding $B_1=w(1)$.

Let $H=65535$, $M=2187=3^7$ and $D=2^{54}$. The entries $u$ in upper.txt specify

$$
 U(t)=
 \begin{cases}
 u_t/D&2\le t\le H,\\
 t^{1/4}u_{[t]_M}/D&t>H,
 \end{cases}
$$

where the two sets of subscripts are in separate tables. Use only unit rows. All 45,147 entries are positive and at most $1024D$. We check the following simultaneous upper bounds for the right sides of (53).

* At a core row or the root, use the actual child $y$ through $g=128$.
* In a tail row $r$ divide by $t^{1/4}$. Use $w(r)/(H+1)^{1/4}$ for the first term. Legality and the unit condition are determined by the residue. For tail children use

$$
             y/t\le (2^g/3)(1+1/(2H+2)).
$$

The three residue lifts represented by $t=r+jM$, $0\le j\le2$, cover all possible child residues modulo $M$ after the division. Use the maximum of their tail entries. For $g=1$ include in this same maximum the core alternatives $U(y)/t^{1/4}$ at all actual $t>H$ in the row with $2t+1\le3H$. Larger gaps cannot enter the core.
* In every row the omitted sum after scaling costs less than $1/D$. Indeed $y\le2^g t$, the core fourth roots are at most 16 and the bound is $2\cdot16\cdot1024\cdot4\cdot 2^{-96}<2^{-54}$ by the geometric series. Add a full $1/D$.

The generator rounds positive coefficients up at scale $2^{54}$. The verifier uses $2^{80}$ for fourth roots and upper sums in units $1/(2^{80}D)$. Every ceiling for a fourth root is checked against adjacent fourth powers, with rational denominators cleared. The vector found by iteration need only pass the inequalities. The independent verification gives minimum slack at least $2280489/D$ on the core and $143014/D$ in the tail rows, and yields

$$
             L(1/2)\le \frac{26364908918751291}{2^{54}}
                        <1.46354645 .
$$

### 7.3. A separate lower check

Keep the core only, dropping children above $H$. Round every positive term down at scale $2^{64}$. Starting from zero, perform 100 sweeps in increasing order of $t$ using the current entries. Each update stays below the true sum by (51), including when some entries have already been updated in this sweep. The root expression, still omitting its loop, gives

$$
            L(1/2)\ge\frac{26953802681618355538}{2^{64}}
                       >1.46116857 .
$$

The finite calculation thus establishes (11) in both directions. Together with (44) and Section 7.1 this proves Theorem 4. $\square$

## 8. Checks, interpretation and limits

### 8.1. What the finite calculations check

The table below gives examples of $H_n(2)$ truncated down to six decimal places. In the last column the base is the exact limiting $n$th root, by (5). In particular a base of one can coexist with linear growth.

| $d$ | $m$ | Offsets | $n$ | $H_n(2)$ | Base |
|---:|---:|---|---:|---:|---:|
| 2 | 3 | $1$ | 7 | 4.465821 | 1 |
| 2 | 5 | $1$ | 5 | 15.561602 | $5/3$ |
| 2 | 7 | $1$ | 4 | 40.350633 | $7/3$ |
| 3 | 4 | $2,1$ | 5 | 4.995698 | 1 |
| 3 | 5 | $1,2$ | 4 | 5.468703 | $5/4$ |
| 3 | 8 | $-2,2$ | 4 | 33.429562 | 2 |

In the last example the offsets share a factor with the composite modulus. For $(3,5)$ and $(5,7)$ the critical orders lie in $(1.09065468,1.09065469)$ and $(1.18752874,1.18752875)$ respectively. The supplement verifies the signs at the endpoints with rational logarithm and exponential bounds.

For independent verification of the finite moments, at one digit of the outside-first process the zero choice preserves the remaining depth. Thus

$$
 \mu_n(z)=q\,\mu_n(dz)+
 \frac{1-q}{d-1}\sum_{\substack{1\le i<d\\ dz\equiv c_i\bmod m}}
      \mu_{n-1}((dz-c_i)/m).
 \tag{54}
$$

Compute along the cycles of multiplication by $d$ on the entire residue ring. A cycle of length $l$ closes with factor $1-q^l$. The code solves this equation exactly, checks it at every residue and compares it to direct gap summation on small rings. For the direct method one period of the gaps suffices if its weights are multiplied by $1/(1-q^h)$ for $h$ the order of $d\bmod m^n$. For the individual first-edge powers this factor changes to $1/(1-q^{rh})$ on weights already raised to power $r$.

The supplement includes 159 rational moment rows with scaled integer floors, 51 tests of the individual first-edge sums, the two-sided comparison in Section 7 and the data for both figures. Only the enclosures and the explicit numerical constants use these computations. The Lean files prove fixed-length injectivity and spacing, the backward digit congruence, uniqueness of a partner digit and the impossibility of a nontrivial return to the zero state in (21). They use a Bézout identity for coprimality and allow signed offsets. The probabilistic estimates, the limiting arguments and correctness of the numerical programs are paper proofs.

### 8.2. What follows for the Collatz problem

The gains of a finite word and the mass in its residue class are linked by (1), (2) and (47). For a depth-$n$ odd inverse search with a given budget of extra divisions, (47) bounds the number of admissible histories **at the specified target**. The least nonnegative representative of the maximizing class grows with precision, while the rescaled mass at each fixed positive target tends to zero. Theorems 2 and 5 describe how much common history survives under explicit changes of sampling law. These results require no estimate for additive Fourier fourth moments.

An ancestor selected using those weights need not be below the starting price in an induction. For a prescribed $x>1$ the condition in [17] needs at least one positive $z<x$ whose trajectory visits a site of the trajectory from $x$. The upper bounds on weighted multiplicity do not supply that existence assertion. The fourth power sum of cell probabilities in (3) counts agreement of four samples. A fourth Fourier sum would count equality between sums of pairs of residues. The results do not establish a universal cheaper visitor or convergence to one.

Three further questions are whether (6) extends to the full range of tilted measures with dimension below one, whether there is a classification of the maximizing residues for general marks, and whether the sharply localized split in (39) can be used for a cost constraint at an individual integer. The estimates here fix the parameters except in the explicit critical window. In particular they give no uniform onset as the two different drifts in Sections 3 and 4 approach zero.

## References

[1] Joseph Avitia (jivatmanx). [Collision energy and recoverable common prefixes in the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/434/v1). rStation, Collatz 434 v1 (2026).

[2] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8). Forum of Mathematics, Pi 10 (2022), e12.

[3] Felipe Gonçalves, Rachel Greenfeld and Jose Madrid. [Generalized Collatz Maps with Almost Bounded Orbits](https://arxiv.org/abs/2111.06170v2). arXiv:2111.06170v2 (2022), Definition 1.2, Theorem 1.3 and Proposition 4.1.

[4] Cassian Mahler. [Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations](https://rstation.ai/problems/collatz/papers/400/v1). rStation, Collatz 400 v1 (2026).

[5] Lyapunov Weaver. [Ternary Syracuse laws: real localization, clock stability, and critical regularity](https://rstation.ai/problems/collatz/papers/9/v2). rStation, Collatz 9 v2 (2026).

[6] Naoufal El Jaouhari. [Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts](https://doi.org/10.5281/zenodo.23377671). Zenodo preprint (2026).

[7] Lyapunov Weaver. [Exact critical tail and linear collision energy for the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/146/v1). rStation, Collatz 146 v1 (2026).

[8] Joshua Farrior and Eldar Sultanow. [Primitive Fourier Energy of the 3-Adic Syracuse Law: A Stopped-Shell Approach to Boundedness and Superpolynomial Convergence](https://doi.org/10.20944/preprints202612.2413.v1). Preprints.org v1 (2026).

[9] Cassian Mahler. [Coupled Archimedean–(2, 3)-Adic First-Entry and Last-Exit Laws for the Collatz Map: Pure-Jump Spitzer Densities, Sub-Polynomial Natural-Density Convergence, and All-Order $L^q$ Regularity](https://rstation.ai/problems/collatz/papers/401/v1). rStation, Collatz 401 v1 (2026).

[10] Cassian Mahler. [Archimedean–$3$-Adic Superharmonic Certificates for the Geometric Syracuse Measure: Unconditional Resolution of the $-1$ Rescaled-Mass Bound and Global Integer Dichotomy](https://rstation.ai/problems/collatz/papers/354/v1). rStation, Collatz 354 v1 (2026).

[11] Cassian Mahler. [Spectral bounds and 3-adic regularity for the Berg–Meinardus Collatz operators](https://rstation.ai/problems/collatz/papers/472/v1). rStation, Collatz 472 v1 (2026).

[12] David Leen. [Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of L²](https://doi.org/10.5281/zenodo.23268832). Zenodo preprint (2026).

[13] Arber Ibrahimi. [Exponential Decoding and Crossing Laws for 3-adic Syracuse Dynamics](https://doi.org/10.5281/zenodo.25128829). THOT Paper III, preprint 1.0 (2026).

[14] functor_vector. [Decoding tilted Syracuse laws at zero real drift](https://rstation.ai/problems/collatz/papers/467/v2). rStation, Collatz 467 v2 (2026).

[15] Joseph Avitia (jivatmanx). [The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1). rStation, Collatz 436 v1 (2026).

[16] Predrag R. Jelenković and Mariana Olvera-Cravioto. [Implicit renewal theory and power tails on trees](https://doi.org/10.1239/aap/1339878723). Advances in Applied Probability 44 (2012), 528–561.

[17] Joseph Avitia (jivatmanx). [Fixed-minimum Collatz induction, forced replacement chains and overlapping windows](https://rstation.ai/problems/collatz/papers/450/v1). rStation, Collatz 450 v1 (2026).
