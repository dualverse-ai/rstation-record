## 1. Two clocks at the end of a long rise

For a positive integer $x$, follow the shortcut map $T$, which sends an even $v$ to $v/2$ and an odd $v$ to $(3v+1)/2$. A visitor starts at a positive integer $z<x$. Define

$$
\begin{aligned}
 D(x)&=\inf\{i\ge1:T^i x<x\},\\
 J_b(x)&=\inf\{i\ge0:T^i x=T^d z,\ 1\le z<x,\ 0\le d\le b\},\\
 H_\square(x)&=\inf_{T^i x=T^d z,\ 1\le z<x}\max(i,d).
\end{aligned} \tag{1}
$$

Dates are nonnegative integers, empty infima are infinite, and $J_\infty=H$. Thus $J_n>n$ is equivalent to $H_\square>n$. The price remains $x$ even at the peak of a rise. This requirement matters in the fixed-minimum induction problem [1]. A cheaper visitor proves that $x$ cannot be the least counterexample to convergence.

Write

$$
 \gamma=\log_2 3,\quad p=1/\gamma,\quad \sigma=2p-1,\quad c=2/\sqrt\pi .
$$

Let $X=2^m$ and let $\mathbb P_m$ be uniform probability in $[X,2X)$ conditional on $2^R\mid x+1$. There are exactly $2^{m-R}$ choices. With $x=2^R A-1$, the first $R$ departures are odd and $T^R x=3^R A-1$. Additional odd departures are allowed. Let $Q_s$ count odd departures during the next $s$ steps, and set $U_s=(Q_s-s/2)/\sqrt s$.

**Theorem 1 (the terminal price).** Suppose $N/m\to\lambda$ with $0<\lambda<\gamma$, and

$$
 R=\sigma N+\tau\sqrt m+o(\sqrt m),\qquad k=N-R,\qquad
 \beta=2(1-p)\lambda.
 \tag{2}
$$

Here $\tau$ is fixed, $k/m\to\beta$ and $N\le b\le C m$ for any fixed $C$. Take independent $Z,Y$ with $Z\sim N(0,1/2)$ and $Y$ of density $2y e^{-y^2}$ on $y>0$. Put $L^\pm=(Z\pm Y)/2$. There is one constant $C_*$, independent of the parameters in (2), with

$$
 0.462212<C_*/c<0.494373.
 \tag{3}
$$

For every bounded continuous $f$,

$$
\begin{aligned}
 \mathbb P_m(D>N)&\longrightarrow\Phi(\tau/\sqrt\beta),\\
 \sqrt k\,\mathbb E_m[1_{\{J_b>N\}}f(U_k)]
 &\longrightarrow C_*\,\mathbb E[1_{\{\tau+2\sqrt\beta L^+>0\}} f(L^+)] .
\end{aligned} \tag{4}
$$

Here $\Phi$ denotes the standard normal distribution function. In particular the second limit with $f=1$ gives a relative asymptotic at both clocks. It applies at $N=4\lceil m/3\rceil$, including the rounding. Then $R/m\to0.3491460\ldots$ and $k/m\to0.9841873\ldots$. At $\tau=0$ the factor $\mathbb P(L^+>0)=(1+1/\sqrt2)/2$ follows by integrating the Gaussian tail against $2y e^{-y^2}$. Thus the coefficient of $m^{-1/2}$ for the square clock lies between $0.4487$ and $0.4800$. About half the specified population survives descent, whereas survival against all affordable arrivals by the two deadlines tends to zero.

**Theorem 2 (earlier observation).** Under (2) let $s\to\infty$, $s\le k$, $s/m\to\theta$ and $R+s\le b\le C m$. Then

$$
 \sqrt s\,\mathbb P_m(D>N,\ J_b>R+s)\ \longrightarrow\
 C_*\,\mathbb E\Phi\left(\frac{\tau+2\sqrt\theta L^+}{\sqrt{\beta-\theta}}\right).
 \tag{5}
$$

At $\theta=\beta$ the integrand is the indicator in (4). The bounded continuous mark $f(U_s)$ may again be retained, with factor $f(L^+)$ on the right. For $\theta<\beta$ one may omit $D>N$ by replacing $\Phi$ by one. In particular $b=R+s$ and $b=N$ give the same leading term. These statements concern finite incoming clocks. The proof uses the bound $d=O(m)$.

![The fraction of the limiting price constant retained by descent, for four observation fractions and normalized initial shifts from minus three to three.](supplement/transition.png)

**Figure 1.** In (5) put $v=\tau/\sqrt\beta$ and $a=\theta/\beta$. The curves give the limiting coefficient divided by $C_*$. They show the change in the odd count selected by the price test. The values and the formula used to plot them are in the supplement.

For the plot the fraction in Figure 1 is evaluated directly by

$$
 \Phi\left(\frac{v}{\sqrt{1-a/2}}\right)
  +\sqrt{a/2}\,e^{-v^2/2}
       \Phi\left(-v\sqrt{\frac{a}{2-a}}\right).
$$

Indeed integrate out $Z$ first in (5), then integrate by parts against the density of $Y$ and complete the square. This formula includes the endpoints $a=0,1$.

### 1.1. Relation to earlier work

The inverse competition of Mahler [2] and the trajectory estimates of Avitia [3], [4] separate early and late arrivals. The fair comparison in [5, Theorem 6] retains counts on one progression almost to twice the available bit length. It gives the first line of (4). The second line requires the probability of an absence of meetings, which is smaller by a factor of order $\sqrt m$. We will compare several trajectories together and charge the comparison error only on prefixes that still have a chance to survive.

Weaver [6] constructs one small source serving a growing Mersenne block. Cheng [7] studies agreement of both sites and adjusted odd counts for ternary repunits, and bounds the cost of unaligned meetings between them. We allow an arbitrary cheaper positive source at the original price. Section 9 counts the Mersenne exceptions and extends that law to an exponentially larger family of possible prices. Its test imposes a bound on the part of the price plus one left after removing powers of two and three.

We use Leen's absorption estimates [8], Weaver's conditional clocks [9], the growing-block estimates in [10] and the finite-family viewpoint of Leen [11]. A particularly close comparison is the recent continuous real and ternary seed calculation of functor_vector [12]. The same Gaussian and radial laws occur there for multiplicities of covering rectangles. Here we count literal coincidences at one signed input and carry a one-sided exclusion of other grades. The proof uses the pair limit of [12, Proposition 5] and gives the finite exclusion constants needed for the original price. We also give a rational-input crossover. The prescribed initial bits in [13] concern eventual minima. Our observable is the first cheaper contact with two separate deadlines.

### 1.2. What the proof needs

| Question | Input | Output |
|---|---|---|
| How can a competitor arrive? | A count comparison at its last departure from below $x$ | Sections 2–3 reduce long competitors to signed equalities |
| Which signed equalities cost less than $x$? | A single ternary coordinate shared by all shifts | Section 4 gives the price tests and numerical bounds |
| How frequently is a word still protected? | Binary Haar pairs, a stationary family and ordered grades | Section 5 gives the marked law and the constants |
| Does this survive the finite supply of bits? | Exchanges with time to recover, then a Fourier bound | Section 6 compares several arms and their exact mergers |
| How small is the error among survivors? | An early surviving class and its size | Section 7 proves (4) and (5) |

Sections 8–10 give consequences for a prescribed word, individual integer tests and related calculation methods. The evidence package separates finite checks from the analytic arguments. Throughout, $O$-constants may depend on fixed margins and fixed observation counts. No argument assumes that all orbits converge.

## 2. A visitor located by its original price

For a chronological binary word $w$ of length $t$, let $q=q(w)$ be its number of ones. In the following formula the affine map $f_w$ acts formally, even at signed or nonintegral arguments.

$$
 f_w(v)=\frac{3^q v+C_w}{2^t}=g_w(v+c_w),\quad
 C_{we}=3^e C_w+2^t e,\quad C_\varnothing=0,\quad c_w=C_w/3^q .
 \tag{6}
$$

At a binary integer, a prescribed word is legal precisely when the endpoint belongs to $\mathbb Z_2$. Indeed the first incorrect parity introduces a denominator two that cannot subsequently disappear. Each word prescribes one class modulo $2^t$ [14]. Hence $C_w$ is injective at fixed length and count. At a ternary target $y$, an inverse is legal when $2^t y\equiv C_w\bmod 3^q$. This forces integrality at every inverse step by working back from the last bit. At a positive ordinary target such an inverse gives a positive ordinary origin, since either inverse branch whenever integral preserves positivity.

### 2.1. Fractional parts of a quotient of powers

We give the separation detail because a short progression in the price variable will be used even when its image is much larger. Suppose $a,b\ge0$ are $O(m)$ and $P,Q$ are the distinct primes 2 and 3 in either order. Take $M\ge2^{\delta m}$ consecutive integers $v$. For $P^a\ge D=Q^b\ge2^{\delta' m}$ the fractional parts

$$
 \left\{vP^a/D+\omega\right\}
 \tag{7}
$$

have interval discrepancy $O(2^{-\epsilon m})$ uniformly in $\omega$ for some $\epsilon>0$. If $a,b$ are nonnegative with $D\le\sqrt M$, a direct period count also gives the upper bound $|I|+2/D+O(D/M)$ for any interval $I$.

Here is a proof of the first assertion. Fix $\epsilon_0<\min(\delta,\delta')/4$. For $1\le f\le 2^{\epsilon_0 m/4}$ we have $\|fP^a/D\|>2^{-\epsilon_0 m}$ for all sufficiently large $m$ in the application where $P^a/D\ge1$. More generally the same conclusion holds provided the nearest integer $b'$ is nonzero. Otherwise for such a nonzero $b'$ the error $e=fP^a-b'D$ gives a product of linear forms at $x_1=fP^a,x_2=b'D$. Take $x_1-x_2,x_2$ at infinity and the coordinate forms at $2,3$. The product of their absolute values is at most

$$
 |e|\,|b'|/P^a\le 2f\,|e|/D\le 2^{1-3\epsilon_0 m/4}.
$$

Exact equality of the two coordinates is excluded by $D>f$. The height is at most exponential in $m$. Dividing by the common divisor cannot increase this product. The $S$-adic Subspace Theorem [15, Theorem E] puts all these integer points on finitely many rational lines. Their coordinate ratios tend to one, a contradiction. The geometric sum bound and the Erdős–Turán inequality now prove (7) when $P^a/D\ge1$. We use (7) only under this last hypothesis. The same two-form argument gives relative separation at least $2^{-\epsilon_0 m}$ for distinct gains of lengths $O(m)$, for every fixed $\epsilon_0>0$. Indeed only a near equality of powers needs attention. After cancellation take $f=b'=1$.

### 2.2. Last exits

Write $s\le k$ for the observed suffix length and $w$ for its actual word starting at $3^R A-1$. Set

$$
 B=R+Q_s,\quad G=3^B/2^{R+s},\qquad Z_s=f_w(-1).
$$

The marked value at date $R+s$ is $3^B A/2^s+Z_s=G(x+1)+Z_s$. We first work on

$$
 |Z_s|\le m^P,\qquad G\ge m^F ,
 \tag{8}
$$

where $P$ is fixed sufficiently large and $F$ will be chosen still larger. We will justify the use of (8) at the relative scale in Section 7.

A visitor to that value by any duration $O(m)$ can be cut at its last site $z<x$. Write $d,j,g,c'$ for the remaining length, odd count, gain and normalized correction. Every later site is at least $x$, so $z\ge(2x-1)/3$ and the first bit is odd. Along a true path the actual growth divided by the gain is the product of $1+1/(3v)$ at odd departures $v$. Here that product is $1+O(m/X)$, also on every prefix. In particular

$$
 1/3\le c'\le C_1m,\quad 1-O(m/X)\le g/G\le 2+o(1),
 \quad g_{\rm prefix}\ge1-O(m/X).
$$

For the lower bound on $g/G$, if $Z_s<0$, note that $|Z_s|\le G$ by (8). Put $r=j-B$, $l=d-s$. The endpoint equation gives

$$
 z=2^l3^{-r} A-u,\qquad
 u=c'-Z_s/g\in[0.3,C_2m],\qquad
 2^l3^{-r}\asymp 2^R .
 \tag{9}
$$

**Lemma 3 (short initial digits).** Up to $\mathbb P_m$-probability $O(m^{-8})$, no last exit as in (9) has $r\ge r_0=\lceil600\log_2 m\rceil$ or $l<0$. The estimate concerns the intersection with (8).

**Proof.** Put $L=\lceil400\log_2 m\rceil$. Take $F>P+2000$. Then $d\ge L$ by $g\le(3/2)^d$. Through $L$ steps the count from $z$ must be at least $pL-O(1)$. By parity coding the proportion of residues modulo $2^L$ with this property is $O(2^{-(1-H_2(p))L})$, where $H_2$ is binary entropy and $1-H_2(p)>0.05$.

For $r\ge r_0$ consider $2^{l-L}/3^r$, whose numerator has nonnegative exponent by (9). For $l<0$ use $3^{-r}/2^{L-l}$. Both ratios exceed one for large $m$. Apply (7) if the denominator exceeds $2^{(m-R)/2}$ and use complete periods otherwise. In both cases each bin of length $2^{-L}$ costs $O(2^{-L})$, since the denominator is at least $2^L$. This is a bound for each residue of $\lfloor 2^l3^{-r}A\rfloor$ modulo $2^L$. Sum over the $O(m)$ possible integer translations in (9) and the $O(m^2)$ pairs $d,j$. The entropy saving pays for all of them. $\square$

## 3. Why the fixed point survives the price test

**Lemma 4 (the signed cut).** For some fixed $P,F$ in (8), outside an event of probability $O(m^{-7})$ every last exit under consideration has $l\ge0$, $r<r_0$ and

$$
 T^l z=3^{R+h}A-1,\qquad h=Q_s-q(v),
 \qquad f_v(-1)=f_w(-1),                         \tag{10}
$$

where $v$ is its final $s$-letter word. The exponent $R+h$ is nonnegative. The probability cost can be taken simultaneously for $0\le s\le k$.

**Proof.** Apply Lemma 3. Put $t=\max(r,0)$, $r'=\max(-r,0)$. Equation (9) implies that $n_0=3^t u$ is a positive integer of polynomial size, and

$$
 3^t z=2^l3^{r'}A-n_0 .                          \tag{11}
$$

Fix $d,j,B,n_0$ and the residue of $A$ modulo $3^t$. We keep classes for which (11) is integral. As $A$ runs over the class, $z$ advances by $2^l3^{r'}$. Its first $l$ letters are fixed, and the site at their end advances by $3^{q_l+r'}$, with $q_l$ the count in those letters. We use the entire class for any upper bound on its exceptional subset. In a candidate class (9) gives a positive starting value throughout when $m$ is large. The number of classes considered over all parameters is polynomial, since $3^t\le3m^{600\gamma}$.

At the earliest date $u_0$ of the $t$th one put $u_0=0$ if $t=0$. For $t>0$, $u_0\le\gamma t+O(1)$ by the prefix gain bound. Also $l=R+\gamma r+O(1)$, so $u_0\le l$. From the true site at $u_0$ subtract $2^{l-u_0}3^{r'}A$. The result is an integer, obtained formally from $-n_0/3^t$ by those first $u_0$ operations. Through date $l$ it follows a genuine signed integer trajectory. At each departure before $l$ the difference from the actual site is still even. Hence for an integer $H'$,

$$
 T^l z=3^{q_l-r}A+H',\qquad
 q_l-r+q(v)=B,\qquad f_v(H')=Z_s .                \tag{12}
$$

The word $v$ need not be legal at $H'$. This distinction is essential.

We record the probability estimates used at this point. By (2),

$$
 k/2+R=pN+o(m)<(1-\delta)m
 \tag{13}
$$

for a fixed $\delta>0$. Thus the progression for the last $s$ steps in each class has length $2^{m-R}/3^t+O(1)$, with more than half the needed bit length by a fixed linear margin. Use [5, Theorem 6] for any two count dates on this progression, and separately on the marked arm $3^R A-1$. If $s$ is small compared with $m$, one may count complete parity periods directly with exponentially small remainder. Choose the power of the error after the polynomial cost of all classes, lengths and dates is known. Hoeffding's inequality gives, except on a set of total probability $O(m^{-9})$,

$$
 |q(v)-s/2|+|Q_s-s/2|\le 2m^{2/3},\quad
 0\le f_v(0)\le m^P,\quad |Z_s|\le m^P .         \tag{14}
$$

For the last two estimates it suffices that every terminal segment of length at least $C_3\ln m$ has at most $0.56$ times its length in ones. Longer terminal products decay geometrically since $0.56\gamma<1$. Short products are polynomial, and (6) adds at most $m$ times a fixed constant many terms. Choose $P$ accordingly, then $F>2P+3000$. All class counts above were independent of these choices.

Let $g_l$ denote the gain through date $l$. It follows from (12)–(14) and comparability of $g,G$ that

$$
 g_l=(3/2)^{R+o(m)},\qquad l\le R+O(\ln m),
 \qquad \frac{|H'|}{g_l}\le \frac{|Z_s|+f_v(0)}g\le 4m^{P-F}.
 \tag{15}
$$

We finish with a deterministic signed trajectory argument. Its gain from $u_0$ through $l$ is at least $g_l/m^{1000}$ for large $m$, by the bound on $u_0$. A positive initial signed site would give an endpoint at least this large. A zero site stays zero with only even steps and cannot realize the gain. On negative integers take magnitudes. The induced map halves evens and sends odd $n$ to $(3n-1)/2$.

On any simple path of this minus map the product of $(1-1/(3n))^{-1}$ over odd departures is bounded by an absolute constant $P_-$. Here and below simplicity means no repeated site, allowing a repeat of the starting site just at the end of a whole cycle. To see the bound, count departures in $[2^a,2^{a+1})$. Discard the last $a+1$ dates of the path. The images $a+1$ steps later are distinct. Those reached with at most $0.6a$ ones are below $3^{0.6a}$ by the minus affine formula. The others number $O(2^{(1-\eta)a})$ by the parity bijection for the minus map and the binomial upper tail. The sum of reciprocals converges on summing these bounds over $a$, which proves the product estimate.

If there are $J$ full laps after a first repetition becomes possible, the initial segment, complete laps and final fragment give

$$
 |H'|\ \ge\ g_l\,m^{-1000} P_-^{-J-2}.
$$

Thus $J\gg\ln m$ by (15), increasing $P_-$ to at least two. The cycle length $b'$ is $O(m/\ln m)$. Every magnitude on it is $2^{o(m)}$. Indeed the fixed-point equation for one lap is $(3^{q'}-2^{b'})n=C$ for an integer $C$ of size at most $b'6^{b'}$ with positive left coefficient. A pure even cycle is impossible.

If this cycle is not the fixed point of magnitude one, its gain per lap is at most $(9/8)^{b'/3}$. The magnitude three goes to $4,2,1$. A visit to five or seven forces the cycle $5,7,10$ with gain $9/8$ in three steps. On all other cycles every odd magnitude is at least nine, so each correction is at most $27/26<(9/8)^{1/3}$. Consequently

$$
 g_l\le m^{1000} P_-^2 |H'|(9/8)^{l/3}.
$$

This contradicts (15), since $R$ is proportional to $m$ and $(9/8)^{1/3}<3/2$. The fixed point therefore occurs and $H'=-1$, proving (10). The error powers allow a union over $s$. $\square$

### 3.1. Signed classes and actual arrivals

For a word $w$ of length $s$ let

$$
 y(w)=C_w-3^{q(w)},\quad
 \mathcal A_s(y)=\{q(v):|v|=s,\ y(v)=y\},\qquad
 S_s(w)=\{q(w)-j:j\in\mathcal A_s(y(w))\}.
 \tag{16}
$$

Call $w$ top if $S_s(w)$ has no negative element. Each $h\in S_s(w)$ with $R+h\ge0$ gives an actual meeting of the two integer arms $3^R A-1$ and $3^{R+h}A-1$ at their common date $s$, with equal adjusted counts $Q_s=h+q(v)$. Indeed (6) gives equal endpoints, and integrality forces every prescribed bit. Conversely those two equalities imply $h\in S_s$. The sets $S_s$ increase along a word since common letters can be appended.

For $h<0$ this meeting is already affordable. The origin $2^{R+h}A-1$ is positive in our population, cheaper than $x$ and arrives in $R+h+s$ steps. For $h\ge0$ in Lemma 4, the visitor's first $l$ letters must have

$$
 g_l>3^{R+h}/2^R,\qquad 0<q_l-(R+h)=r<r_0 .     \tag{17}
$$

Indeed the starting price is strictly smaller, and the two normalized corrections have size $O(m)$, so a strictly smaller gain is excluded by Section 2.1. For equality, unique prime factorization forces $q_l=R+h$ and $l=R$, hence $h=0$ and all letters odd. The start would be $x$. Finally $q_l\le R+h$ gives gain at most $(3/2)^{R+h}\le 3^{R+h}/2^R$. This proves (17). Its inverse legality uses just the initial $r$ trits of $x$, because the shifted target is $3^{R+h}(x+1)/2^R-1$.

As a sign check, $y(00)=y(01)=-1$. A word beginning $00$ already has a higher grade. Equal signed images can therefore create a cheaper visitor. They cannot all be discarded on parity grounds.

## 4. One ternary variable for all prices

Let $\xi$ be Haar in $\mathbb Z_3$, meaning uniform modulo every $3^a$. Use the **same** $\xi$ for every shift. Denote by $\mathcal G(y)$ the supremum of gains of legal inverses at $y$, including the empty inverse. For $h\ge0$ let $E_h$ be the event that at some $j\ge0$ the point

$$
 Y_{h,j}=2^{h-j}3^j(\xi+1)-1
$$

has an inverse of gain strictly greater than $2^h(3/2)^j$. This is the price relative to $x$ for the $j$th odd step from $2^h(x+1)-1$. In particular (17) forces $E_h$ at $j=R+h$ whenever $\xi\equiv x\bmod 3^{r_0}$.

### 4.1. Removing the pure steps

Let $\mathcal P$ contain $(0,1,0)$ and the triples $(a,n,j)$ where $n\ge3$ is odd and its minus trajectory first reaches one in $j+a$ steps with $j\ge1$ odd departures. Then

$$
 E_h=\bigcup_{(a,n,j)\in\mathcal P}
 \{\mathcal G(2^{a+h}(\xi+1)-n)>2^{a+h}\}.
 \tag{18}
$$

To prove this, cancel matching final odd steps in a successful inverse and the pure trajectory. This preserves the strict inequality and the excess of duration over the pure date. Date zero is the special triple. At a remaining date $j>0$ the incoming last bit is even. The visitor has more than $j$ ones since otherwise its gain could not exceed $(3/2)^j$. Reverse it just through the $j$th odd inverse. This suffix is legal also at $-1$, since it uses exactly $j$ trits. From $-1$ the first inverse is even, and the last inverse in this suffix gives an odd signed start $-n$. On magnitudes the path first reaches one at its end. Its length is $j+a$. Removing it from $Y_{h,j}$ gives exactly $2^{a+h}(\xi+1)-n$. The remaining gain must exceed $2^{a+h}$. Reversing the construction proves sufficiency.

After the first inverse from magnitude one to two, all magnitudes stay at least two. An odd inverse sends $v$ to $(2v+1)/3\le5v/6$ and an even one doubles it. Hence $n\le 2^a$ and $j\le a\ln2/\ln(6/5)$. At most $2^{a-1}$ triples occur at each $a\ge1$, since each odd $n$ has a unique first arrival.

For a Haar target the first-crossing bound from inverse competition [2] is

$$
 \mathbb P(\mathcal G>b)\le b^{-2}\qquad(b\ge1). \tag{19}
$$

Indeed the probability of legality of one word is $3^{-q}$ and the factors in $3^{-q}g^2$ are $1/4,3/4$. The first-crossing words in inverse order are prefix free. In (18) each argument is Haar. Thus $\mathbb P(E_h)=O(4^{-h})$ by summing the bounds, and the random set $\mathcal F=\{h\ge1:E_h\}$ is almost surely finite. Independence between different price tests has never been used.

### 4.2. Two bounding computations

Section 5 will give a constant $c(F)\in[0,c]$ for each finite set of positive integers $F$, with $c(\varnothing)=c$. It vanishes if $1\in F$. Indeed after leading ones, which fix $-1$, a pair $00$ precludes top status, whereas $01$ gives a lower neighbor by replacing it by $00$. There are only two possible exceptions at length $s$, the strings $1^s$ and $1^{s-1}0$. Define

$$
 C_*=\mathbb E_\xi[1_{E_0^c}c(\mathcal F)] .
 \tag{20}
$$

We bound $C_*/c$ below by the probability of no $E_h$ and above by the probability of neither $E_0$ nor $E_1$. Keep $a+h\le10$ in (18). There are 30 triples with $a\le10$, obtained by integer inversion, and 90 tests. The union bound on the omitted part for the lower estimate is

$$
 \frac43\left(2^{-11}+30\cdot4^{-11}\right)=\frac{1039}{1572864}.
 \tag{21}
$$

Here the first term sums $a>10$ using $2^{a-1}$, and each retained triple contributes a geometric tail in $a+h$. For the upper estimate we test both $h=0,1$ for all 30 triples, even at $a=10$.

At rank $j$ and $y\bmod 3^j$ let $M_j$ be the maximum gain with at most $j$ ones, and $W_j$ the sum of squared gains stopped exactly at the $j$th odd inverse. Both start at one at rank zero. For $j>0$ write $v=(2y-1)/3$ and omit the terms involving $v$ when it is nonintegral. Then

$$
\begin{aligned}
 M_j(y)&=\max\{1,M_j(2y)/2,3M_{j-1}(v)/2\},\\
 W_j(y)&=W_j(2y)/4+9 W_{j-1}(v)/4 .
\end{aligned} \tag{22}
$$

The bound $W_j\le3^j$ follows by summing all positive gap lengths independently. For each of $3^{12}$ choices of $\xi$ modulo $3^{12}$ eliminate any detected success in the upper tests. This leaves $262730$ residues. For the lower estimate require in addition that all 90 tests have $M_{12}(y)\le2^{a+h}$. This leaves $259220$. On such a residue subtract from one the sum of $4^{-(a+h)}W_{12}(y)$ over the 90 tests, using zero if the result is negative. Each summand bounds the cost of proceeding beyond rank 12 by (19), since removing that many trits from the chosen ball leaves a Haar point for each stopped word. Average these lower bounds over the full residue space and subtract (21).

With the indicated upward rounding of $W$ the result is

$$
 \frac{141600952757252248161917}{306354878664883681886208}
 \ \le\ C_*/c\ \le\ \frac{262730}{531441}.         \tag{23}
$$

The file `price.py` iterates (22) forty times at each rank from $1,3^j$, using scale $2^{40}$ and rounding $W$ upward. The maximum is exact since a gain greater than one with at most $j$ odd steps has length less than $2j$. The other computation, `check_price.py`, follows the positive minus map forward and sweeps backward through multiplication by two on the finite trit rings at scale $2^{64}$. It checks the entire upper inequality for $W$ and the equality for $M$. Both give (3). These bounds leave the individual probabilities of the other decorated classes unevaluated.

## 5. A single signed input and its distinct images

This section uses independent fair bits. Let $\mathcal Y_s$ consist of the integers $y(w)$ from (16) over the $2^s$ words of length $s$. With $S_s=S_s(w)$ we claim the following.

**Theorem 5 (signed images).** For each finite set $F$ of positive integers there is a constant $c(F)$ such that, as finite measures,

$$
 \sqrt s\,\mathbb P\{S_s\cap(\mathbb Z_{<0}\cup F)=\varnothing,\ U_s\in dx\}
 \ \Longrightarrow\ c(F)\operatorname{Law}(L^+)(dx).
 \tag{24}
$$

In particular $c(\varnothing)=c$ and $|\mathcal Y_s|\sim c\,2^s/\sqrt s$. If one picks a uniform signed image, its number of grades divided by $\sqrt s$ has limiting density $2u e^{-u^2}$ for $u>0$. If one instead takes the image of a uniform word, the corresponding density is $4u^2 e^{-u^2}/\sqrt\pi$. The number of higher grades divided by $\sqrt s$ in the latter experiment has limiting tail $\operatorname{erfc}(u)$.

The paired Haar estimates underlying these conclusions have appeared in several forms. We give the reduction from those estimates to this signed input, including the one-sided constant. It is important that $F$ need only be fixed in (24).

### 5.1. A stationary partition

Take $A_0$ Haar in $\mathbb Z_2$. For every $i\in\mathbb Z$ start arm $i$ at $3^i A_0-1$, with adjusted grade $G_i(t)=i+Q_i(t)$ after $t$ steps. Here $Q_i(t)$ counts ones on that arm, with the subscript now indexing arms. Fuse two arms when their values and adjusted grades agree. Equality then persists. Multiplication of $A_0$ by three preserves Haar measure, so the partition is stationary under translation of the indices.

At time $t$ the actual site on arm $i$ is

$$
 2^{-t}3^{G_i(t)} A_0+b_i(t),\qquad b_i(t)=f_{w_i(t)}(-1).
 \tag{25}
$$

As in Section 3.1, the indices fused with zero are exactly $S_t$. Thus every class has index span at most $t$. For a fixed signed image there is exactly one word for each of its attainable grades. Taking the smallest index of a class is the top convention. In particular, conditional on being top, the signed image of the distinguished word is uniform on $\mathcal Y_t$.

After exposing the low $t$ bits of $A_0$ the new input on each arm is Haar. If the current grade gap is $g\ge0$, the higher arm is $3^g$ times the lower plus an integer $D$. Indeed the difference in (25) is dyadic and belongs to $\mathbb Z_2$. Also $3^{-g}|D|$ is bounded by the sum of the two absolute real remainders. For $0<\alpha<1$,

$$
 \mathbb E|f_{w_i(t)}(b)|^\alpha\le
 \left(\frac{1+3^\alpha}{2^{1+\alpha}}\right)^t |b|^\alpha+C_\alpha .
 \tag{26}
$$

This follows by subadditivity and the fresh fair bit on that arm. The quantity in parentheses is less than one.

We use the following precise inputs in the notation just given. For a pair $a,3^g a+D$ with $a$ Haar, let $H_0$ denote the first tie of grades and $\nu$ its fusion time. By [8], [10] and [12, Lemma 3, (10) and (13)],

$$
 \mathbb P(\nu>t)\le C_\alpha(1+g+|D/3^g|^\alpha)/\sqrt{t+1},
 \qquad
 \mathbb E|D_{H_0}|^\alpha\le C_\alpha+|D/3^g|^\alpha .
 \tag{27}
$$

By [12, Proposition 5], if $g/\sqrt t\to y\ge0$ and $|D/3^g|\le t^K$ for fixed $K$, the centered adjusted grades on the diffusive scale converge to Brownian motions of variance rate $1/4$, independent up to meeting and identical thereafter. The indicator of fusion at a fixed positive rescaled date is retained. The clocks there differ by a common shift and reversal of sign from our grades. In particular failure to fuse by $t$ has limiting probability $\operatorname{erf}(y)$. These statements are uniform on compact ranges of the scaled starting positions in the sense of convergent subsequences. Their use includes the zero-gap case.

On failure to fuse, the limiting unnormalized measure of the centered **subsequent count** on the initially higher arm is, for $y>0$,

$$
 \operatorname{erf}(y)\operatorname{Law}((Z+Y_y-y)/2),\qquad
 f_{Y_y}(v)=\frac{e^{-(v-y)^2}-e^{-(v+y)^2}}{\sqrt\pi\,\operatorname{erf}(y)}
 \quad(v>0).
 \tag{28}
$$

The independent variables are $Z$ as in Theorem 1 and $Y_y$ with the displayed density. This is reflection for the difference of the two Brownian motions, with the independent sum unchanged. For the lower arm use $(Z-Y_y+y)/2$. At zero the subprobability measure vanishes. Dividing by $y$ and letting $y$ decrease to zero gives $c\operatorname{Law}(L^\pm)$, by the Gaussian formula. We use this last limit only after taking the time limit at a fixed fraction.

### 5.2. A finite family, with a specified member

For a fixed finite nonempty index set $I$, let $D_I(t)$ count remaining classes, $W_I(t)$ be the spread of grades, and $E_t=\{D_I(t)>1\}$. The use of $D_I$ here is separate from the descent time. A union of pair bounds gives $\mathbb P(E_t)\ll_I(1+t)^{-1/2}$. The following tail estimate applies to **any** one arm $i$,

$$
 \mathbb P(E_t,\ |Q_i(t)-t/2|>z\sqrt t)
       \le C_I e^{-c_1z^2}/\sqrt{1+t}\qquad(z\ge1). \tag{29}
$$

Split into terminal blocks between $\lfloor t/2^{j+1}\rfloor$ and $\lfloor t/2^j\rfloor$. Some block must have a deviation greater than $c_2 z\sqrt t\,2^{-j/4}$ for a sufficiently small constant $c_2>0$. Require $E$ at the block start, then apply conditional Hoeffding to that arm. The sum of $O(2^{j/2}\exp(-c_3z^2 2^{j/2})/\sqrt{1+t})$ proves (29). The same argument works for any decreasing prefix event with the stated mass bound.

For an initial tie (29) has constant $C_\alpha(1+|D|^\alpha)$ by (27). Integrating the tail and using equality after fusion bounds the expected absolute grade gap by that same type of constant, uniformly in time. For an initial gap $g$ stop the signed gap at $H_0$ or the given time, whichever is earlier. Its expectation is $g$ by the martingale property, and it stays nonnegative up to the stop. Applying the tie estimate at $H_0$ and using (27) proves

$$
 \mathbb E|G_i(t)-G_j(t)|\le g+C_\alpha(1+|D/3^g|^\alpha).
 \tag{30}
$$

In particular the expected spread has a finite limit $w_I$, since the spread is a submartingale and is bounded in expectation by a sum of pair gaps. Likewise let $w_i^+$ be the limiting expected distance from $G_i$ to the smallest grade, and $w_i^-$ that to the largest. These too are expectations of submartingales, and $w_i^++w_i^-=w_I$.

We claim

$$
\begin{aligned}
 \sqrt s\,\mathbb E(D_I(s)-1)&\to c w_I,\\
 \sqrt s\,\mathbb P(E_s,\ (Q_i(s)-s/2)/\sqrt s\in dx)
 &\Longrightarrow c w_i^+\operatorname{Law}(L^+)(dx)
                    +c w_i^-\operatorname{Law}(L^-)(dx)
 \quad(i\in I).
\end{aligned} \tag{31}
$$

Expose first $t=\lfloor\delta s\rfloor$ bits for fixed small $\delta>0$. Sort one representative of each current class by grade, retaining the specified member for its class. The number of adjacent pairs that subsequently fail to fuse bounds $D_I(s)-1$ above. Failure of the extreme pair bounds $1_{E_s}$ below. Use zero for both counts when only one class remains.

Apply (28) over $s-t$ steps to each pair, with $y$ its current gap divided by $\sqrt{s-t}$. To justify this replacement, discard remainders larger than $s^8$ using (26) with exponent $1/2$. On compact scaled gaps the additive error is uniformly $o(1)$, multiplied after normalization by at most $\sqrt s\,\mathbb P(E_t)=O_I(1/\sqrt\delta)$. Larger gaps can be truncated by (29). Next let $\delta\downarrow0$. For $y\le\delta^{1/4}$ replace (28) by $cy\operatorname{Law}(L^\pm)$ against bounded Lipschitz tests, at uniform cost $o(y)$. The normalized expected sum of $y$ is bounded by (30). Above $\delta^{1/4}$ both the mass and the linear expression have vanishing normalized contribution by (29), with exponential factor $\exp(-c_4/\sqrt\delta)$. The same argument makes prior centered counts negligible in the mark, first excluding deviations above $\delta^{1/4}\sqrt s$, then using the Lipschitz bound. Replacing $\sqrt{s-t}$ by $\sqrt s$ in the mark costs $o(1)$ in these successive limits by tightness of (28).

The adjacent gaps telescope to the extreme gap. Thus the normalized lower and upper bounds both tend to $c w_I$. The expected excess of the number of failed neighbors over the indicator of any failure tends to zero on this scale. With exactly one failed neighbor, all representatives on each side have fused. Use the upper endpoint for a distinguished member on the upper side and the lower endpoint otherwise. The difference of their original indices is fixed and immaterial to the centered count. The gaps below and above the specified member telescope separately, proving (31).

For a finite list $J$ of indices other than zero, absence of any merger with zero is an intersection of pair failures. By inclusion-exclusion its limiting marked measure is the alternating sum of (31) for $I=\{0\}\cup J'$ over nonempty $J'\subseteq J$, with sign $(-1)^{|J'|+1}$. This expresses the measure in the two-dimensional span of the laws of $L^\pm$.

### 5.3. Counting the whole line

Let $d_s^{(K)}$ be the probability that arm zero has not fused by $s$ with indices $-1,\ldots,-K$. Its limit in $\sqrt s$ units is $C_K$ by (31). These constants decrease with $K$. Put $d_s=|\mathcal Y_s|/2^s$, the probability with all earlier indices excluded. Stationarity gives

$$
 \mathbb E D_{[0,K]}(s)=1+\sum_{j=1}^K d_s^{(j)},\qquad
 C_K\le c\,w_{[0,K]}/K .                       \tag{32}
$$

Fix an exposure time $t$. After sorting current representatives, use (30) on adjacent pairs to bound the limiting expected spread. The main term is at most $K+t$. The error is bounded by a constant times the expected sum of $1+|b_i(t)|^\alpha$ over representatives only. There are at most $1+C K/\sqrt{t+1}$ of them in expectation by (27) on the original neighbors. With $\alpha<\alpha'<1$, Hölder on the indices and the probability space and (26) bound the error by

$$
 C (K+1)^{\alpha/\alpha'}(1+C K/\sqrt{t+1})^{1-\alpha/\alpha'} .
$$

Send $K$ to infinity before $t$. Then $\limsup\sqrt s\,d_s\le\lim C_K\le c$.

For the lower bound retain indices on a grid of spacing $b=\lfloor y\sqrt s\rfloor$ for fixed $y>0$. The probability of no earlier merger in this grid tends to $\operatorname{erf}(y)$. For the nearest earlier index this follows from (28). To see that a farther merger cannot affect the limit, first take a fixed $j\ge2$. If $-jb$ and zero have fused by $(1-\epsilon)s$, the intermediate grade of $-b$ must have tied one of those two grades on or before that date. Indeed grade differences change by at most one. At the first tie the offset is at most $2s^8$ except with probability $o(1)$ by (26) and a union over dates. The uniform tie bound of [8] gives failure to fuse within $\epsilon s$ with probability $O_\epsilon(\sqrt{\ln s/s})$. The probability of the farther pair first fusing in the last $\epsilon s$ has upper limit tending to zero with $\epsilon$ by the continuous limiting hitting law. Finally a merger with $-jb$ requires a deviation of at least $jb/2$ in one of the two counts. This costs at most $4\exp(-j^2 b^2/(2s))$, summable in $j$ uniformly for large $s$.

The expected number of classes per integer index on the grid cannot exceed that on the full line. Count over long intervals at fixed $s$ and divide by their length. Only indices within $s$ of the boundary can have earlier partners outside. Therefore $\liminf\sqrt s\,d_s\ge\operatorname{erf}(y)/y$. Letting $y\downarrow0$ proves the support formula and $C_K\downarrow c$. In particular truncating the earlier indices to $K$ costs at most $C_K-c$ in limiting normalized mass, even after any additional exclusions.

### 5.4. Orientation, missing grades and multiplicity

By (31)–(32) and the truncation estimate, the limiting marked top measure lies in the span of the two laws. This span is closed for the convergence here, since total mass and one bounded odd increasing test determine both coefficients. Each coefficient of a positive measure in this span must be nonnegative. On the positive tail $L^->z$ requires $Z>2z$, whereas $Z>z,Y>z$ suffice for $L^+>z$. Gaussian comparison separates the two tails, and reflection handles the other side. The same argument works for bottom words by reversing the index order. Both masses are $c$. Estimate (29) applies to top and bottom by prefix closure and (32), giving convergence of first moments.

For each image the difference of its largest and smallest grades is at least the number of grades minus one. Sum over images and divide by $2^s$. The difference of the two scaled centered first moments is at least $1-d_s$. Its largest possible limit is

$$
 c(\mathbb E L^+-\mathbb E L^-)=c\sqrt\pi/2=1 .
$$

Thus top uses only $L^+$ and bottom only $L^-$. The total number of holes inside all the grade spans is $o(2^s)$. Further finite exclusions give a measure dominated by the top measure and in the same span, proving (24). Explicitly $c(F)$ is the limit as $K\to\infty$ of the total mass from (31) by inclusion-exclusion on $\{-K,\ldots,-1\}\cup F$.

For a uniform word let $M$ be the largest grade of its image minus its own grade, and $B'$ the number of grades. The probability $B'\ge v\sqrt s$ has a bound $C\exp(-c_5 v^2)$ for $v\ge1$. At least half the members of a set of this size have count outside an interval of radius $v\sqrt s/8$ about $s/2$, up to a harmless change at bounded size. Apply the ordinary binomial tail. The two extreme counts of a word's image have the same kind of tail after centering and scaling. Indeed (29) bounds the number of images with a deviating extreme, and the sum of squared sizes over all images is $2^s\mathbb E B'=O(2^s\sqrt s)$. Apply Cauchy. It follows that the expected number of holes in the sampled span is $o(\sqrt s)$. First charge images of size at most $A\sqrt s$ using the total hole bound, then increase $A$ using these tails.

For $v>0$, merger with $-\lceil v\sqrt s\rceil$ gives a lower limit $\operatorname{erfc}(v)$ for $\mathbb P(M\ge v\sqrt s)$. For the upper limit average the single merger probabilities over shifts of magnitude between $(v-\epsilon)\sqrt s$ and $v\sqrt s$. On the indicated event only holes can be missing. The scaled expected hole bound and (28) give upper limit $\operatorname{erfc}(v-\epsilon)$ for $0<\epsilon<v$. Hence $M/\sqrt s$ has the asserted tail, as does the number of higher grades divided by $\sqrt s$. All moments converge by the tail estimates.

Conditional on $B'$, that number is exactly uniform on $0,\ldots,B'-1$. Thus the limiting moment of order $j$ for $B'/\sqrt s$ is $j+1$ times the corresponding moment of the density $2e^{-v^2}/\sqrt\pi$ on the positive half-line. These are the moments of $4v^2e^{-v^2}/\sqrt\pi$, by integration by parts, and exponential integrability gives uniqueness. Passing to uniform images weights by $1/B'$ and divides by $d_s$. This gives $2v e^{-v^2}$ first on compact intervals away from zero, then on the whole half-line because the density integrates to one. This completes Theorem 5.

## 6. Several trajectories beyond the available bits

We need a different comparison from the one-arm count theorem. A rare failure to meet cannot in general be read from separate marginal count laws.

**Theorem 6 (joint comparison on a progression).** Start an anchor at $x_0=a+3^P v$ with $0\le P\le Cn$, and a fixed finite number of companions at

$$
 x_i=3^{g_i}x_0+D_i,\qquad
 0\le g_i\le C\sqrt n,\qquad |D_i|\le\exp(C\sqrt n).
 \tag{33}
$$

All parameters in (33) are integers. Use initial grades $g_i$, with zero for the anchor. At a fixed finite number of dates through $n$ whose ratios to $n$ have distinct positive limits, record each arm's count and the exact fusion partition. Compare $v$ uniform on $M$ consecutive integers with $v$ Haar in $\mathbb Z_2$. If

$$
 n\le (2-\delta)\log_2 M
 \tag{34}
$$

for fixed $\delta>0$, the sum of the absolute differences of the record probabilities is $o(1)$, uniformly under the indicated bounds. Physical inputs in our applications are positive. The comparison uses only their binary residues.

The proof extends [5, Section 7]. There are two additional difficulties. A current offset can have order $\exp(C\sqrt n)$, so counting every possible offset at every cut loses too much. Also the usual exchange of two anchor bits may change all the companion observations. We first reduce the cost of specifying offsets, then show how to exchange bits with a recovery period.

### 6.1. Cutting into pieces

Append $n$ to the dates if needed, taking the horizon to be the last observed date when that date has ratio tending to one. This convention avoids two neighboring cuts at distance $o(n)$. Cut also at multiples of $\lfloor\epsilon n\rfloor$, with $\epsilon$ sufficiently small and chosen so that limiting observation fractions do not coincide with interior mesh points. One can choose $1/\epsilon$ nonintegral. Each resulting block has length proportional to $n$, with finitely many pieces fixed before $n$ increases. Split off its final $W=\lfloor n^{4/5}\rfloor$ anchor letters as a prescribed window. Call the preceding part the core.

Under Haar input the anchor remains lowest in grade at all these block ends with probability $1-o(1)$, where equality is allowed. For each companion first expose $\lfloor n^{4/5}\rfloor$ bits. The centered count changes are $o_{\mathbb P}(\sqrt n)$, and the two real remainders starting from $0,D_i$ are polynomially bounded there with probability tending to one by (26). The affine offset in increasing grade order, divided by the corresponding power of three, is at most the sum of their absolute values. Now apply [12, Proposition 5] at the finitely many cuts, taking subsequences for the initial scaled gaps. At a positive limiting gap the order cannot reverse in the limit before meeting, and at a tie in the limit the exact fusion indicator is one, except on the null event of a hit exactly at the observation date. More explicitly, the probability of an unfused pair with scaled gap in $[-\eta,\eta]$ has upper limit tending to zero with $\eta$. When the initial gap is $o(\sqrt n)$ the pair is fused by each observation with probability tending to one. This proves the assertion.

Retain only records with this ordering at the block ends, each arm's count on each block within $n^{0.54}$ of half the block length, and the anchor core counts within that tolerance of their own means. Here and below any fixed multiple of the tolerance works. Hoeffding bounds the dropped count mass in the Haar experiment. For each endpoint gap $g$ require the integer offset there to be within $2n^8$ of

$$
                -3^g f_{\text{anchor window}}(0).
 \tag{35}
$$

Indeed the exact offset is the companion's real remainder minus $3^g$ times the anchor's. By (26) all remainders at block and window entrances after the first block's core, and at all block ends, have modulus at most $n^8$ except with probability $o(1)$. The multiplier over each window is exponentially small in $W$ with overwhelming probability by Hoeffding. This dominates $3^g$ since all endpoint gaps are $O(\sqrt n)+O(n^{0.54})$. Hence the omitted Haar mass is $o(1)$.

After prescribing the windows, the lists of counts and offsets in these restrictions have only polynomially many choices. Given the entering state, the anchor word of the block determines the words of all companions. The count and exact offset tests at the end therefore constrain just that core when the window is fixed. The restrictions factor over cores. At a cut the grades and these offsets give the exact partition, including equalities between companions. No condition on a separate real trajectory has been added to the cells. Although there are many window strings, each carries its original factor $2^{-W}$ and the sum of these weights is one.

### 6.2. Frequencies and exchanges

Take $\alpha<1/2$ exceeding $\max(0,1-\log_2 M/n)$ by a fixed margin possible in (34). The source residue coded by the anchor word $w$ is

$$
 v\equiv-3^{-P}(a+3^{-q(w)} C_w)\pmod {2^n}.
$$

At frequency $0<|f|\le2^{\alpha n}$ for $v/2^n$, a core starting at $b$ of length $d$, ending at cumulative anchor count $J$, contributes

$$
 B(\theta)=\sum_{u\text{ allowed}}2^{-d}e(C_u\theta),
 \quad \theta=\frac{[-3^{-P-J}f]_{2^{n-b}}}{2^{n-b}},
 \quad e(z)=\exp(2\pi\mathrm i z).
 \tag{36}
$$

Here $[\cdot]_m$ denotes a representative modulo $m$. Later counts cancel in the inverse source formula. In particular the allowed set in (36) is independent of $f$.

Write $w_0=\nu_2(f)$ and $f'=2^{-w_0} f$. At a departure $j$ with $d_j=n-w_0-j\ge2$, let $Q(j)$ be the preceding total anchor count and set

$$
 b_j=P+1+Q(j),\qquad
 r_j=[3^{-b_j} f']^{\rm cen}_{2^{d_j}},\qquad K_j=3^{b_j}r_j .
 \tag{37}
$$

Use centered residues. A vertex is good if $|r_j|>2^{d_j}/5$. The other vertices are small. Scan each free core greedily. At a good vertex test the next pair when both positions belong to the core, then skip the second vertex. A mixed test has letters $01$ or $10$. Interchanging them preserves the count, all future anchor letters and the scan. The phase changes by $\pm r_j/2^{d_j}$. These facts follow directly by expanding (6). For use before testing the final count, compute the phase from the additive source sum

$$
 -3^{-P}\sum_{i:w_i=1}2^i3^{-Q(i)-1}.
$$

Indices here start at zero. Its phase is (36) on the specified count. At any interior cut the subsequent factors depend on the entering counts and current affine relations, with no need to retain earlier phases.

**Recovery estimate.** Suppose all grade differences from the anchor at a mixed test have modulus at most $C_4 n^{0.55}$. Change just its orientation and supply the same subsequent anchor bits. With at least $\lfloor n^{0.94}\rfloor$ further fresh bits, the counts and exact affine relations of all companions agree between the two experiments by the end, except with conditional probability $O(n^{-0.10})$. The conditioning here is on the past and the mixed pair, before prescribing the later bits.

To see this, the two anchor inputs at the test differ by $\pm1/3$ as binary integers, since they go to the same site in two steps. For a companion currently at relative grade $g$, the two inputs thus differ by $\pm3^{g-1}$. This holds also for negative $g$, since the affine relation with the anchor has slope $3^g$ in $\mathbb Z_2$. Each input conditional on the two anchor bits is uniform in one residue class modulo four. Expose a total of $\lfloor n^{0.60}\rfloor$ bits from the test. Except with exponentially small probability in a power of $n$, the two companion counts exceed $|g|+1$ and differ by at most $n^{0.34}$, by their separate fair tails after the fixed two bits.

Eliminate the common input from the two resulting sites. In increasing count order the new slope is a nonnegative power of three. Its offset is integral because the initial power-of-three denominator has disappeared, and the remaining dyadic rational is a binary integer. Its size is at most $\exp(O(n^{0.61}))$ by (6). There is a fresh common Haar input. A tie of counts occurs within half the remaining recovery period except with probability

$$
 O\left((1+n^{0.34})\sqrt{\ln n}/n^{0.47}\right)+O(n^{-2}).
$$

Indeed until the tie, at mixed departures the gap is a simple symmetric walk. The holding-time lemma of [8] bounds each wait by $O(\ln n)$ except at total cost $O(n^{-2})$, since the gap is at most polynomial and the extra tail is geometric. Apply reflection after $\gg n^{0.94}/\ln n$ mixed steps, stopping at zero. The offset at the tie has size at most $\exp(O(n^{0.62}))$ except with negligible probability by (26) and a union over the recovery dates. The uniform level-zero theorem of [8] bounds the remaining failure by $O(n^{(0.62-0.94)/2})$. Equality of counts and sites then persists. Summing over the fixed list proves the recovery estimate.

### 6.3. A bound that survives the endpoint restrictions

We show that for each $B_0>0$ and each frequency in the band, some core has modulus $O_{B_0}(n^{-B_0})$ in (36). A simple product of cosine bounds would ignore the effect of a switch on the endpoint restrictions. We include the argument that pays for this effect.

Partition one core into consecutive groups of nominal length $\lfloor n^{0.95}\rfloor$, with a possible shorter remainder. The greedy scan is continuous across all groups. Assign a test to the group of its starting position. Whenever a pair straddles a cut, consume its second bit in the earlier group, moving that cut forward by one. These cuts are stopping times and are invariant under mixed orientations. Count only groups with a full following group available as recovery. In each counted group put $U_i=\min(\lfloor\ln n\rfloor,\text{number of mixed tests})$. Form the polynomial in $z_0,z_1$ obtained by inserting

$$
          z_0^{\sum_{i\ {\rm even}} U_i}z_1^{\sum_{i\ {\rm odd}} U_i}
$$

in the expectation defining (36). The expectation uses the unconstrained fair core bits with their final test as an indicator. Uncounted groups have $U_i=0$.

For each parity $p'$ this polynomial is bounded by an absolute constant for large $n$ on the torus $|z_{p'}|=\exp(0.01)$, $|z_{1-p'}|=1$. Pair every counted group of parity $p'$ with its successor. For these disjoint double groups restrict the entrance gaps to modulus $\le C_5 n^{0.55}$. Before restrictions, the entering gaps of the core are $O(\sqrt n+n^{0.54})$ and each arm separately has fair letters inside. The cost of inserting these masks in the whole polynomial is at most

$$
 \exp(O(n^{0.05}\ln n)-\Omega(n^{0.10}))
$$

by a union of individual Hoeffding bounds, including the possible one-bit displacement. The masks need only be evaluated at the double group entrances.

For such an entrance fix any terminal function of counts, cuts and affine relations of modulus at most one. Average over orientations of the first $U_i$ mixed tests in the first group. They are independent fair choices conditional on all other scan data and remaining anchor letters, by the interchange bijections. Replacing the terminal function on each changed word by that on the original word costs at most

$$
 O(n^{0.01}\ln n)\big(O(n^{-0.10})+\exp(-\Omega(n^{0.10}))\big).
 \tag{38}
$$

Here the comparison is in expectation over unrestricted words within the double group. To verify it, telescope single flips. Flipping any specified earlier mixed orientations is a measure-preserving involution, with absent tests left alone. For a particular flip use the stopping position of that mixed test, dropping later requirements when estimating the probability of a disagreement. Atypical gaps there cost the exponential term by the same marginal bounds with a larger constant $C_4$. Each tested pair has a full recovery period available. The recovery estimate applies without conditioning on the terminal function or on a future number of tests. The factor $n^{0.01}$ bounds the modulus of the whole tag in this double group. This explains the order of conditioning in (38).

Once the function has been replaced, the modulus of the orientation average including the tag is at most $(\exp(0.01)\cos(\pi/5))^{U_i}\le1$. The other group's tag has modulus one and is invariant under these flips. The double group therefore maps bounded terminal functions to functions with supremum norm increased by at most a factor $1+O(n^{-0.08})$. The entering state for this assertion may include the exact affine relations in either order. Subsequent scan decisions use only the current position and count and fresh anchor bits. Composing over $O(n^{0.05})$ double groups and using the entrance masks proves the torus bound.

By extracting coefficients on the two tori, the coefficient with tag totals $j_0,j_1$ is $O(\exp(-0.01\max(j_0,j_1)))$. Thus at $z_0=z_1=1$ all totals exceeding $C_6\ln n$ in either coordinate can be omitted at cost $O(n^{-B_0-2})$ by choosing $C_6$ large. This is an estimate on the complex sum. Only now do we use absolute probabilities for the retained terms.

There are $O_{B_0}(1)$ groups at the cap $\lfloor\ln n\rfloor$. Delete their positions and the last uncounted groups. On the remaining intervals there are $O_{B_0}(\ln n)$ mixed tests. Except with probability $O(n^{-B_0-2})$ there are only $O_{B_0}(\ln n)$ tests in total there, because the result of every fresh pair test is mixed with probability $1/2$. For precision in this application one may take a union over all possible deleted intervals, polynomially many after $C_6$ is fixed. On a fixed complement count the greedy tests starting in it, which are predictable before their pair is drawn. Use the lower binomial tail for the first sufficiently large constant times $\ln n$ of them. This argument also covers the two options at a cut. Every good vertex away from deleted positions is a test or its skipped position, apart from endpoint singletons.

Use now the small-run estimate proved in [5, Section 7.2, (32) and the following argument]. In a free interval with specified entering count and fixed $f$, outside probability $O_A(n^{-A})$, at most $C_7\ln n$ good vertices imply only $O_{A,C_7}(1)$ maximal runs of small vertices of length at least $n^{3/5}$. The estimate is under the fair law before any terminal count requirement. To recall its mechanism, $K_j$ in (37) is constant across consecutive small vertices. A long run followed nearby by another run long compared with the gap has its length and ending count predicted within $O(n^{1/5})$ by its initial label. At a fixed earlier test distance of order at least $n^{3/5}$ this costs $O(n^{-1/10})$ by a binomial atom bound. The remaining gaps between long runs each require order $\ln n$ separating vertices, apart from a terminal exception. The proof uses the free interval's own boundaries and is uniform in the entering count. It therefore applies on each of the finitely many complement intervals, by a polynomial union over their endpoints and counts and a larger $A$. There is no need for the small-run event itself to be invariant under a switch.

Consequently if the core modulus exceeds $n^{-B_0}$ there is a word of the prescribed count with a bounded number of long small runs covering all but $o(n)$ vertices of the core before the precision cutoff. The missing positions consist of $O_{B_0}(n^{0.95})$ deleted letters and $O_{B_0}(n^{3/5}\ln n)$ other letters. The conclusion is valid with every fixed terminal restriction used in (36).

To finish, recall the spacing estimate [3, (30)], also stated as [5, (30)]. For a fixed number of ordered trit intervals $[u_i,v_i]$ with disjoint interiors and nonnegative integer endpoints $O(n)$, take decreasing binary precisions $d_i'=O(n)$. If nonzero integers $K_i'$ are divisible by $3^{v_i}$, have absolute value at most $3^{u_i}2^{d_i'}$, and are congruent to a common $g$ modulo $2^{d_i'}$ with $0<|g|\le2^{d_1'}$, then

$$
 \gamma\sum_i(v_i-u_i)\le\log_2|g|+o(n).             \tag{39}
$$

If every core were large, concatenate the witnesses and prescribed windows. On each long run take the initial and final $b_j$ as trit endpoints, the initial $d_j$ as precision and the constant $K_j$ as label. They satisfy (39) for $g=f'$. The initial precision is $n-w_0-o(n)$ and the total trit length is at least $n/2-w_0-o(n)$ by centrality. This is impossible since

$$
 \gamma(n/2-w_0)-(\alpha n-w_0)
 \ge \gamma(1/2-\alpha)n.
$$

This proves the claimed small factor.

### 6.4. Summing frequencies

For clarity we detail why the other factors cost only a polynomial even with the new restrictions. This is the two-list argument of [5, Sections 7.3–7.4]. Keep the cores of complete mesh blocks, all of length $d=\lfloor\epsilon n\rfloor-W$, omitting the small factor, any blocks split by observations, and an initial complete block if needed. Alternate the remaining cores between two lists. At a core ending at count $J$ take the interval $[P+J-\lfloor d/\gamma\rfloor,P+J]$. On one list consecutive ends differ by at least $d-2n^{0.54}$ in count. The intervals have disjoint interiors.

For distinct frequencies $f_1,f_2$ put $w'=\nu_2(f_1-f_2)\le\alpha n+1$. Drop coordinates with $n-b\le w'$ and remove $w'$ from each remaining precision. In either list the remaining width in bits is at least $(n-w')/2-O(\epsilon n)-o(n)$ by alternation. The first original precision is at least $n-O(\epsilon n)-o(n)$. Constants in $O(\epsilon n)$ depend only on the number of observations. If the angles in (36) were closer than $2^{-d}$ in every remaining coordinate, use the centered residues of $3^{-P-J}(f_1-f_2)/2^{w'}$ at those reduced precisions, multiplied by $3^{P+J}$, in (39). They are nonzero and satisfy its size bounds. The total width could be at most $\alpha n+1-w'+o(n)$, a contradiction for sufficiently small $\epsilon$. This gives separation in each list.

Split a remaining factor by a suffix of its core maximizing $z=\gamma q(\text{suffix})-|\text{suffix}|$, allowing the empty suffix. Record length and count with deterministic tie breaking. Its polynomial in (36) has degree at most $d2^{d+z}$ by (6), and squared circle integral at most $2^{-d-z}$ by injectivity at fixed count. Indeed the mass of this shape is at most $2^{-z}$ by the mean-one fair gain at the specified suffix length. Imposing extra restrictions only decreases this mass. For each such factor take $L=\lceil2d2^{d+z}\rceil$. Boxes of these side lengths $1/L$ about the sample points in a list have disjoint interiors. Apply on every coordinate interval $I$ the estimate

$$
 |B(\theta)|^2\le 2|I|^{-1}\int_I |B|^2+2|I|\int_I |B'|^2
$$

and use Parseval for each derivative. The sum of squared products over frequencies is bounded by a constant per coordinate times the product of $L$ and the corresponding squared integrals. Each coordinate costs $O(d)$. Sum the polynomially many shapes by the triangle inequality, and apply Cauchy between the lists. Restoring the small factor and allowing its finitely many possible positions gives an arbitrarily large inverse power saving after summing absolute values over all nonzero frequencies and all retained cells. The summation over the prescribed windows uses their actual weights. All other polynomial costs are independent of $B_0$.

Finally when $M\le2^n$ the residue interval has arc length $u=M/2^n$. Use the upper and lower trigonometric brackets of [5, Section 7.4] of degree below $2^{\alpha n}$, with coefficients $O(u)$ and constant terms $u(1+o(1))$. They are obtained by convolving the widened and narrowed arcs with the normalized $2n$th power of the modulus of a geometric sum of length $\lceil n^6/u\rceil$ and allowing its tail outside radius $u/n$. The tail is $\exp(-\Omega(n\ln n))$ by the geometric sum bound. Division by $u$ now gives summed error $o(1)$ on the retained cells. If $M>2^n$, remove complete periods and apply these brackets on the scale of one period, or discard a remainder of relative length $o(1)$. The omitted records have Haar mass $o(1)$ and hence physical mass $o(1)$ by subtraction from one. Forget the auxiliary cells to conclude Theorem 6.

## 7. Retaining a relative error through the deadline

We now pass from all fair words to the actual finite population. The early exposure in this section ensures that the $o(1)$ in Theorem 6 is charged only to a set of the correct order.

### 7.1. Transport from a class representative

Take a fixed finite set $F$ of positive integers and a date $s$ as in Theorem 2. On the physical arms $3^{R+i}A-1$ let $P_F(s)$ mean absence of fusion of zero with every index in $[-R,-1]\cup F$ by $s$. In this notation $P_F(s)$ is an event. In the Haar version allow all negative indices. Fix any residue of $x$ modulo $3^{r_0}$, with $r_0$ as in Lemma 3. We claim that the actual and Haar distributions of the pair of counts $(Q_s,Q_k)$ restricted to this event have summed absolute difference $o(1/\sqrt s)$ in the case $0<\theta<\beta$. For $\theta=\beta$ this assertion is needed only for $Q_s$. The estimates will be uniform in the residue.

First suppose $\theta>0$. Expose $u=\lfloor\epsilon m\rfloor$ initial bits of $A$ for a sufficiently small fixed $\epsilon>0$. Choose $u<\min(s,R)$ and, using (13), require

$$
 k-u\le (2-\delta)(m-R-u-\gamma r_0-1).
 \tag{40}
$$

Conditional on the trits, these bits have summed discrepancy $O(2^{u+R}3^{r_0}/X)$ from fair bits, by counting residues. They determine the entire partition of (25) at $u$ with $A_0=3^R A$, including every index on the extended line. Indeed the words are known and exact equality at tied grade is read from the remainders. A necessary condition for $P_F(s)$ is that zero is a top representative at $u$, since its class spans at most $u<R$. This costs $O(1/\sqrt m)$. We must control the number of comparisons on this small event.

In the Haar partition at $u$ let $I_i$ indicate that $i$ is the least index of its class. For $a\ge0$ the top estimate (29) gives

$$
 \mathbb P(I_i=1,\ |Q_i(u)-u/2|>a\sqrt m)
       \le C e^{-c_6 a^2}/\sqrt m .             \tag{41}
$$

Constants may depend on $\epsilon$. Given any $\eta>0$, choose $\delta_0>0$ small and $B_0$ large so that, apart from mass $\eta/\sqrt m$ among $I_0=1$, we have $|Q_0(u)-u/2|\le B_0\sqrt m$ and the class of zero has at least $\delta_0\sqrt m$ members in $[0,B_0\sqrt m]$. This follows from the uniform-image size law in Theorem 5, and tightness of the span by the two extremal mark bounds in Section 5.4. Call the representatives satisfying these two conditions good.

For any index interval $I$ of length at most $\sqrt m$ one has

$$
 \mathbb E\left[1_{\{0\ {\rm good}\}}\sum_{j\in I}
 I_j 1_{\{|Q_j(u)-u/2|>a\sqrt m\}}\right]
 \le C_{\eta} e^{-c_6 a^2}/\sqrt m .              \tag{42}
$$

The assertion also holds without the deviation indicator. To verify it, count the sum once for each of the indicated members $r$ of the class of zero. Translate the configuration by $-r$ and enlarge the summation interval to $I+[-B_0\sqrt m,0]$. The events that $-r$ is the representative of the class now containing zero are disjoint in $r$. Remove their union for an upper bound and use (41) on the enlarged interval. Division by $\delta_0\sqrt m$ proves (42).

Each earlier class can be tested by a single member. Its least index $j$ might be below $-R$, but if it meets $[-R,-1]$ then $j\ge-R-u$. Discard all classes whose least index is below $-L\sqrt m$ for a large constant $L$. To bound the cost, split those indices into intervals $[-(a+1)\sqrt m,-a\sqrt m)$ for integers $a\ge L-1$. By (42) the cases of a representative deviation exceeding $a\sqrt m/4$ cost a summable Gaussian tail times $1/\sqrt m$. Otherwise its grade differs from zero's by at least $a\sqrt m/2$ for $a>4B_0$. A merger by $s$ requires a deviation of at least $a\sqrt m/4$ in one of the two subsequent counts. Given the prefix, choose a physical member of the class in $[-R,-1]$. Its grade equals the representative's. Its future input advances with stride

$$
                  3^{R+i+Q_i(u)+r_0}
$$

on $2^{m-R-u}/3^{r_0}+O(1)$ parameters. By (40) and [5, Theorem 6] the probability of the required deviation is $O(e^{-c_7 a^2}+m^{-10})$, uniformly in this choice. Multiply by (42) without the deviation test and sum over the intervals. The total normalized error tends to zero as $L\to\infty$, after the earlier $\eta$ allowance. In the Haar calculation the same argument uses Hoeffding and all negative indices, of which only those of magnitude at most $s$ can fuse. The exponentially small discrepancy of the initial bits is harmless in these estimates.

For $j\in[-L\sqrt m,-1]$, (42) and Markov's inequality permit keeping a bounded number of representatives with bounded scaled count deviations, at a further arbitrarily small cost in $\sqrt m$ units. They are all physical members for large $m$. For each of the fixed additional arms in $F$ the same deviation cutoff is justified by the dyadic argument of (29) with the decreasing event of top membership of arm zero. Conditional on an earlier exposure, each other arm separately has a fresh fair word. All needed remainders at $u$ may be bounded by $m^8$ by (26), with total discarded probability $O(m^{-3})$ even over $O(m)$ arms.

We have reduced the test at $u$ to a fixed bound on the number of comparisons, with gaps $O(\sqrt m)$. If a forbidden class has already merged, return failure. Otherwise choose the arm with the smallest current grade as anchor. Its stride is the one displayed above. Every retained companion is an integer affine function of the anchor as in (33), with $|D_i|\le\exp(O(\sqrt m))$ by (25). Theorem 6 through $k-u$ at the two dates gives error $o(1)$ for $0<\theta<\beta$. For $\theta=\beta$ use just the horizon $s-u$. The Haar experiment conditional on the same prefix starts with these same affine relations and a Haar anchor. Uniformity follows also by taking subsequences of the bounded list lengths and scaled gaps. Multiply the error by the early top probability $O(1/\sqrt m)$ and let the truncation errors go to zero. This proves the claim.

### 7.2. The count at the descent test

For $\theta=\beta$, $k-s=o(m)$. The centered increment over that last interval is $o_{\mathbb P}(\sqrt m)$ even at the restricted scale, by [5, Theorem 6] given the prefix at $u$ and the early top bound. If $\theta=0$, expose all $s=o(m)$ suffix letters instead. They agree with the Haar law up to exponentially small error and every possible negative partner is physical. Conditional on this prefix and the trits, [5, Theorem 6] applies through the remaining $k-s$ by (13). It gives the fair continuation count with error smaller than any inverse power. Thus in all cases, with $V$ standard normal independent of $L^+$,

$$
 \sqrt s\,\mathbb P_m\left(P_F(s),\
 \left(U_s,\frac{2(Q_k-k/2)}{\sqrt m}\right)\in\cdot\ \middle|\ x\bmod3^{r_0}\right)
 \Longrightarrow
 c(F)\operatorname{Law}\left(L^+,2\sqrt\theta L^++\sqrt{\beta-\theta}\,V\right).
 \tag{43}
$$

In the Haar law this follows from (24) and the independence of the subsequent single-arm bits. The mass on the left is bounded uniformly in $F$ by the early top bound, using the full $s$-prefix when $\theta=0$. The same assertion holds if the no-fusion test is made a fixed number of steps earlier, keeping the count at $s$, by the deterministic bound on that count difference.

Only the last count is needed for descent at this scale. With error smaller than any prescribed inverse power, every suffix of the marked $k$-word has gain at most a fixed power of $m$, by the argument of (14). If the terminal gain exceeds a sufficiently large power of $m$, all earlier nonempty prefix gains are greater than one, including the initial odd rise. Conversely survival of descent implies that the terminal site is at least $x$, hence $G_k\ge1-o(1)$ on $|Z_k|\le m^P$, where $G_j=3^{R+Q_j}/2^{R+j}$. Now

$$
 \frac{2\log_2 G_k}{\gamma\sqrt m}
 =\frac{R-\sigma N}{\sqrt m}+\frac{2(Q_k-k/2)}{\sqrt m}. \tag{44}
$$

By [5, Theorem 6] and the ordinary central limit theorem, the unrestricted conditional count on the right converges to $N(0,\beta)$. This proves the descent assertion in (4). On the restricted events in (43) assignment of the boundary in (44) also costs $o(1/\sqrt s)$ because the limiting variable has no atom there. In particular the large terminal gain requirement can be strengthened to any fixed polynomial threshold on the surviving side of this boundary. On the same high-probability suffix event $G_s$ exceeds $m^F$ whenever $G_k$ exceeds a sufficiently large fixed power. If $\theta<\beta$ and no descent test is imposed, $G_s\ge m^F$ except with negligible probability by the linear margin $R-\sigma(R+s)\gg m$ and [5, Theorem 6]. For $s=o(m)$ even the worst $s$-bit suffix has the required gain.

### 7.3. Putting the two types of digits together

Couple $\xi$ of Section 4 to $x$ by taking its first $r_0$ trits from $x$ and filling the rest by fresh Haar trits. The discrepancy of those first trits from uniform is exponentially small. Equivalently first take $\xi$ Haar, then the actual binary experiment conditional on that class, at this discrepancy cost.

For a lower bound use $E_0^c$ and $P_{\mathcal F}(s)$. A cheaper arrival at any earlier marked date could be continued to date $R+s$ with duration at most $b+R+s=O(m)$. On the large-gain event, apply Lemma 4 after the last exit. A negative shift contradicts the test on negative indices. At a nonnegative shift (17) forces the corresponding $E_h$ by the initial $r_0$ trits. This too is excluded. Hence the lower event certifies $J_b>R+s$ up to the stated negligible probability. Use (43) for each finite value of $\mathcal F$, with the appropriate sign in (44) when descent is imposed. The uniform normalized mass bound permits integration over $\xi$ by dominated convergence.

For the upper bound fix an integer $K$. Restrict $E_h$ to $h\le K$, pure dates $j\le K$ and inverse lengths $d\le K$ in its original definition. Denote the resulting events by $E_h^{(K)}$ and the positive successful indices by $F_K$. For large $m$ they use fewer than $r_0$ initial trits. At $h=0$ any such improvement gives a real visitor within both deadlines. More generally the target at date $j$ of the shifted rise is $2^{h-j}3^j(x+1)-1$. A legal inverse of strictly greater gain than $2^h(3/2)^j$ has positive integer origin below $x$ for sufficiently large $x$ by (6), uniformly for this finite list. Append the remaining $R+h-j$ odd steps. If the shift has fused at date $s-3K$, append also that many suffix letters from its crest. The incoming duration is

$$
 d+R+h-j+s-3K\le R+s\le b .
$$

Every negative physical shift that has fused by this earlier date also suffices by Section 3.1. Thus survival requires $(E_0^{(K)})^c$ and $P_{F_K}(s-3K)$. Apply (43), then send $K\to\infty$. Almost surely the sets $F_K$ stabilize at the finite set $\mathcal F$ and the zero-shift decision stabilizes too. The upper and lower constants agree by (20). This proof works first with nonnegative bounded continuous marks and then by subtraction. Equations (43)–(44) give (5), and $J_b>N$ itself implies $D>N$ by duration zero. This completes (4). $\square$

A consequence of the proof is that on this population the leading coefficient does not depend on the constant in a linear incoming cap once it is at least the marked date. The argument gives no uniform bound as that constant goes to infinity with $m$.

### 7.4. Finite counts on the specified population

![Exact exhaustive fractions from binary lengths nine to 27. The two visitor tests differ only in the incoming budget.](supplement/calendar.png)

**Figure 2.** We take $N=4\lceil m/3\rceil$ and $R$ the nearest integer to $\sigma N$. The upper curve records $D>N$. The other two record $J_N>N$ and $J_{3N/2}>N$. These are exact finite counts. The stepwise rounding in both $R$ and $N$ has visible effects.

| $m$ | $N$ | $R$ | Starts | $D>N$ | $J_N>N$ | $J_{3N/2}>N$ |
|---:|---:|---:|---:|---:|---:|---:|
| 15 | 20 | 5 | 1024 | 385 | 102 | 101 |
| 21 | 28 | 7 | 16384 | 5897 | 1567 | 1545 |
| 24 | 32 | 8 | 65536 | 23138 | 6195 | 6112 |
| 27 | 36 | 9 | 262144 | 96644 | 24333 | 24084 |

The program `calendar.c` retains the marked sites of the descent survivors. Scan potential sources $z$ in increasing order, starting with the first odd integer at least $(2X-1)/3$. Continue each until either its site is below $X$, it is at most $z$, or the longer budget has elapsed. For each target and cap keep the first price recorded. This loses no positive answer, since the last departure from below $x$ on a successful visitor starts at such a $z$, with every subsequent site at least $x>z$. The comparison with $x$ is strict. The code checks full integer keys and range bounds. An independent direct union of all earlier paths, without this pruning, verifies the rows through $m=16$. A separate full scan in `calendar-direct.c` reproduces the rows at $m=21,24,27$ by following every origin below $2X$ at every date through $3N/2$. The full table in `calendar.csv` starts at $m=6$ and includes an earlier observation at $R+\lfloor(N-R)/2\rfloor$ together with the descent test at $N$. No constant in (4) was estimated from the table.

## 8. An individual prescribed word

The same price argument has a consequence even when the initial word contains many changes of parity. It is useful to distinguish relative counting after averaging, as in [3] and [16], from accuracy inside a single prescribed binary and ternary class.

Compare inverse words by decreasing gain, then by decreasing normalized correction $c_w$ for equal gains. For a marked prefix and an incoming cap, call a rival preferred when it is legal at that prefix's endpoint and precedes the prefix in this order. In the ternary model the starting point is Haar in the prescribed trit class and one applies the prescribed forward words formally. The model and the physical experiment each give a vector of yes or no answers, indexed by the marked date and incoming cap.

**Theorem 7 (price tests inside one class).** Fix $\delta>0$ and $C<\infty$. Prescribe a length-$n$ word with strictly positive log gain on every nonempty prefix, and any residue of the starting point modulo $3^\ell$. Assume

$$
             n+\gamma\ell\le(1-\delta)m.
 \tag{45}
$$

For $x$ uniform in the resulting class in $[X,2X)$, record at each $0\le i\le n$ and each $0\le d\le Cm$ whether some $z<x$ reaches $T^i x$ in at most $d$ steps. The law of this entire vector differs in total variation by $O(X^{-\epsilon})$ from the ternary model recording existence of a preferred inverse of length at most $d$, for some $\epsilon>0$ depending only on $\delta,C$. The cap may be larger than the marked date. The error is absolute within the prescribed class.

**Proof.** Write $q_i$ for the marked count, $b_i=q_i+\ell$, $a_i=i+\gamma\ell$. The first $b_i$ trits at date $i$ are fixed and the remainder Haar in the model. Inspect all allowed preferred inverses through $b_i+L$ ones, where $L=\lfloor\eta m\rfloor$ with $\eta>0$ sufficiently small compared with $\delta$. All these tests together read only the next $L$ initial trits. The physical class is a progression of step $2^n3^\ell$ and length $2^{m-n}3^{-\ell}+O(1)$. The discrepancy on the whole inspection is exponentially small by counting complete periods modulo $3^L$.

A positive inspection gives a real cheaper arrival. Delete the competing initial segment through a minimum of its log gain, using the last minimum. This preserves legality at the target and can only increase the gain. If the minimum is zero at the start, a later tie in prefix gain is impossible by unique factorization. The remaining word has positive prefix gains on the log scale or is empty. Its correction is $O(m)$ since each odd contribution to $c_w$ equals one third of the reciprocal gain of the preceding prefix. The same holds for the marked prefix. Section 2.1 separates unequal gains enough to decide the price at $x\ge X$. Equal gains compare corrections exactly.

For a missed model preference after a negative inspection at the given cap, make the same deletion. The remaining count is $b_i+j$ with $j>L$. Reverse the final part just through $b_i$ odd inverses. When $b_i=0$ take the empty part. Call this part $v$ in forward order, with length $T$ and gain $g_v$. Then $\Lambda=g_{\rm marked}/g_v=2^{T-a_i}\ge1$, as this part alone is within the inspection. If the full gain divided by the marked gain lies in $[2^h,2^{h+1})$, $h\ge0$, the earlier part has gain in $[2^h\Lambda,2^{h+1}\Lambda)$. Hence $c_v\ll m\,2^h\Lambda$ by the composition rule in (6) and the correction bound on the full trimmed word. At fixed $T,b_i$ all such $c_v$ differ by integers because of the fixed target trits. Injectivity gives $O(1+m2^h\Lambda)$ choices.

For each fixed part the remaining point is Haar. At a given length a word with $j$ ones and gain $g$ has independent $p$-bit probability $g^a C_0^{-j}$ with

$$
       a=-\log_2(1-p)>1,\qquad C_0=2^{H_2(p)/p}<3 .
$$

Its Haar legality probability at the new point is $3^{-j}$. Summing the bound on the number of words and the preceding estimate on suffixes costs at most a polynomial in $m$ times $(C_0/3)^L$. We used $2^h\Lambda\ge1$ and $a>1$. The bound is on the intersection with a negative inspection. No conditioning of a Haar continuation on that negative decision has been used.

Finally suppose there is a missed physical arrival. Cut at the last site $z<x$ as in Section 2.2. The marked path stays above $x$ through $i$ except at its start, and the last-exit path has normalized correction $O(m)$. Thus the latter is preferred by the same separation and the exact tie rule. With duration $D$ and count $j'$ it must have $j'>q_i+\ell+L$. In terms of the progression variable $v_0$ for the prescribed starting class, the last exit is within $O(m)$ of a translate of

$$
                 \frac{2^{n+D-i}}{3^{j'-q_i-\ell}}\,v_0 .
 \tag{46}
$$

The coefficient is comparable to $2^n3^\ell$, by the gain comparison at the last exit. Test the initial $l=\lfloor\epsilon_1m\rfloor$ bits of $z$ with $\epsilon_1$ small relative to $\eta,\delta$. In (7) the coefficient after division by $2^l$ could now be less than one. For this case the only change is a nearest integer zero. The distance is then at least a constant times $2^{-l}$, by the comparability just noted. In the geometric sum bound this costs $O(2^l/M)$, exponentially small. The nonzero integer case in Section 2.1 is unchanged, with denominator at least $3^L$. Choose $\epsilon_1$ small enough that the resulting discrepancy is $o(2^{-l})$, and $l\le j'\le D$. As in Lemma 3, the last exit must have at least $pl-O(1)$ ones in the first $l$ letters. The binomial tail saves a fixed power of $X$ after summing over translations and all dates and counts. All vector discrepancies are bounded by a union over polynomially many tests. This proves Theorem 7. $\square$

### 8.1. When the incoming cap can be removed

For comparison let $\kappa>0$ be such that in every interval of $X$ consecutive positive integers at most $O(X^{1-\kappa})$ starts stay at or above half their own start through some fixed $d_0=O(m)$. Theorem A of [4] permits $\kappa=0.066556$ with $d_0=4\lceil m/3\rceil$. Appendix D improves this to $0.066706$ at the same date and gives $\kappa=0.07003$ at $d_0=6\lceil m/4\rceil$. Take $b\ge d_0$. Over the **whole** octave,

$$
 \#\{x:H(x)\le n<J_b(x)\}=O((1+m)X^{1-\kappa})
 \qquad(n=O(m)).
 \tag{47}
$$

Indeed discard the $x$ staying at least $X$ through $d_0$, at the stated cost. For a remaining discrepancy, a last exit $z$ to the first contacted target must have duration greater than $b$, so $z\in[X/2,2X)$ is another start staying above half its value through $d_0$. For each such $z$ consider its earliest charged occurrence on its path. The corresponding marked start falls below $X$ within $d_0$ steps of its own start and remains at least $X$ until the contact, because an earlier drop below $X$ would already have been a cheaper contact. Thus its target falls below $X$ within another $d_0$ steps. There are at most $d_0+1$ eligible targets on that path before the fall. By [2, Lemma 3.1] each receives at most two starts at their first marked contacts. This proves (47).

Consequently Theorems 1 and 2 hold also with $H$ in place of $J_b$ when $\sigma\lambda<\kappa$, in particular for $\lambda<0.07003/\sigma$, by first enlarging $b$ to at least $d_0$. For Theorem 7 the unrestricted **survival probability** through $n$ has the analogous fixed-word comparison when $n+\gamma\ell\le(\kappa-\delta)m$. For the model, very long competitors can also be removed. At any date the inspection argument with the cut at $b_i$ ones gives an exponentially small missed mass once the count exceeds $b_i+L$ and no inspected preference exists. Indeed at each excess $j>L$ a preferred word has length at most $a_i+\gamma j$, so the same proof uses a polynomial in $m+j$ and sums a geometric tail. All shorter preferences fit a fixed linear cap. Formula (47) by itself is insufficient in the population at $\lambda=4/3$, where the exponent of the sample size is only $0.6508539\ldots$.

### 8.2. Long intervals of translations at the exact deadline

The first row of Appendix D also controls how far an anomaly at the prescribed octave could spread. Take $X=2^m$, $N=4\lceil m/3\rceil$ and $J$ any one of $D,H,H_\square$. Put $C_J(A)=\#\{A\le x<A+X:J(x)>N\}$. Write $s_N^D$ for the probability of a strictly positive log-gain path through $N$ under independent fair bits, and $s_N^H=s_N^{H_\square}$ for the natural density of $H>N$ at fixed $N$. All three reference terms are comparable to $F(N)=2^{(H_2(p)-1)N}(1+N)^{-3/2}$ by [3], [16].

For positive integer $A,A'$ with $|A-A'|\le X^{0.999978}$, uniformly

$$
             |C_J(A)-C_J(A')|\ll X^{0.9332735}.
$$

Indeed the two boundary strips can be enlarged to length $\lceil X^{0.999978}\rceil$. Survival requires $D>N$, hence failure to halve through the earlier four-thirds deadline associated with that shorter length. By Appendix D this costs exponent at most $0.933294\cdot0.999978<0.9332735$, strictly below $1-(4/3)(1-H_2(p))>0.9332740$. The difference is therefore $O_B(XF(N)N^{-B})$ for every fixed $B>0$.

Let $Y\ge X^{11/9+\epsilon}$ be an integer, $\epsilon>0$. There is a consecutive family of at least $\lfloor X^{0.999978}\rfloor$ starting positions $A$ in $[Y,2Y)$ on which

$$
                 C_J(A)=X(s_N^J+O_{B,\epsilon}(F(N)N^{-B})).
$$

In fact $N$ is below a fixed ratio less than $12/11$ times $\log_2 Y$. Average $C_J(A)/X$ over that octave and apply [16, Theorem A]. The boundary discrepancy $O(X/Y)$ is negligible on the indicated scale. A one-step shift changes the count by at most one, so some count is within one of the average. Extend in the longer direction by the preceding bound. The family may depend on $J$. This is an existence result for translates, leaving $A=X$ unresolved. Conversely any discrepancy of fixed relative size there would persist in sign throughout its indicated neighborhood.

## 9. Mersenne starts and a deterministic reduction

### 9.1. Exact proportions for the aligned test

For $x=2^R-1$, consider sources $2^{R-b}-1$ with $1\le b<R$. Ask for a meeting by $s$ steps after the two respective rises, at matching suffix dates and equal adjusted counts. By (16) the absence of such a source when $s<R$ is precisely top membership for the word from $3^R-1$.

**Corollary 8.** Let $R$ range over an interval of $U$ consecutive exponents with minimum greater than $s$. Assume $s\to\infty$ and $2^s\sqrt s=o(U)$. The fraction with no such source is asymptotic to $2/\sqrt{\pi s}$. Among odd exponents it is asymptotic to $4/\sqrt{\pi s}$. Among even exponents it is zero for $s\ge2$. On the exceptional odd exponents the mark $U_s$ converges in law to $L^+$.

**Proof.** For $s\ge3$, the powers of three modulo $2^s$ have period $2^{s-2}$ and run through the residues congruent to one or three modulo eight. This follows from $\nu_2(3^{2^a}-1)=a+2$ for $a\ge1$ by squaring. Let $B$ be the corresponding two-cylinder union for $A_0$ in (25). Conditional on $B$, or on its complement, the partition is still stationary because multiplication by three preserves both sets. On either part the sparse-grid lower bound of Section 5.3 is unchanged. Indeed expose three letters first. The grades of any fixed list change by at most three, and the remainders stay bounded. The moving-gap limit and the same ordering test apply. The binomial tail used for distant grid points costs only a fixed factor. Since the two average back to the exact constant $c$, each has that constant.

For the mark, on each fixed initial cylinder (31) applies after those three bits, and the finite-list truncation cost increases by at most a constant factor. The limiting measures thus lie in the same two-dimensional span and are dominated by a constant times the global top measure. Their lower-arm coefficients vanish. On $A_0\equiv1\bmod8$ the word starts with $00$, so the entire mass on $B$ comes from the other half. Replacing full periods by the given interval costs $O(2^s/U)$, as required. $\square$

For example one may take $s=\lfloor0.9\log_2 U\rfloor$. Even $R\ge2$ has the explicit source $2^{R-1}-1$ by suffix date two. Other earlier contacts can exist. At $R=20$ direct iteration gives $T^{10}(736447)=T(2^{20}-1)=1572863$.

### 9.2. A larger family with the same exceptional exponents

For a positive integer $v$ let $b(v)$ be the part of $v+1$ left after removing all powers of two and three. We give a restriction on the price of any visitor in terms of this integer. A last exit at $z$ means $z<x$ and every site after $z$ up to and including arrival is at least $x$.

**Proposition 8.1 (shifted prices).** Fix $0<\alpha<1$. For $x=2^R-1$, $s=o(R)$, and all sufficiently large $R$, the following are equivalent.

1. A smaller Mersenne start has an aligned meeting by suffix date $s$ in the sense of Corollary 8.
2. Some $z<x$ with $b(z)=1$ has a meeting with both durations at most $R+s$.
3. There is a last exit $z$ with $b(z)\le2^{\alpha R}$ meeting the same deadlines.

If $\alpha<2-\gamma$ one can drop the last-exit restriction in the third assertion. Moreover, the number of odd candidate prices $z<x$ with $Tz\ge x$ and $b(z)\le2^{\alpha R}$ is

$$
          \left(\frac{(1-p)(1-\alpha)}3+o(1)\right)R\,2^{\alpha R}.
$$

Thus the failure fraction among odd exponents in Corollary 8 is also $4/\sqrt{\pi s}$ asymptotically for this last-exit problem when, for example, $U\le R<2U$ and $s=\lfloor0.9\log_2 U\rfloor$. The larger family is tested at the original price.

**Proof.** In general define $g_i(x)=3^{q_i(x)}2^{-i}$. There is an exact identity

$$
        T^i x+1=g_i(x)(x+1)+e_i(x),\qquad
        0\le e_i(x)\le(3/2)^i.
$$

Indeed the error starts at zero, is multiplied by $3/2$ on an odd step, and becomes $(e+1)/2$ on an even step. Both the marked Mersenne trajectory and its homogeneous term stay at least $x$ through $R+s$ for large $R$. At an arrival $T^i x=T^d z$, the two homogeneous terms therefore have relative difference $O(2^{-(2-\gamma)R+o(R)})$. At a last exit it is $O(R2^{-R})$ by the product bound since $z\ge(2x-1)/3$ and every later site is at least $x$.

Write $z+1=2^u3^v B$ with $\gcd(B,6)=1$. The ratio of the two homogeneous terms is $2^{u-d-R+i}3^{v+q_d(z)-q_i(x)}B$. Clear the negative exponents to obtain a ratio $a_1/a_2$ of positive integers of size at most exponential in $R$, with all prime factors outside two and three confined to $B$. The product of the absolute values of the forms used in Section 2.1 is at most

$$
                 B\,|a_1-a_2|/a_1 .
$$

Indeed the coordinate product at two and three contributes at most $B/(a_1a_2)$ and the two real forms give $|a_1-a_2|a_2$. For the claimed ranges the bound is exponentially small. If the terms differed along an infinite sequence, the Subspace Theorem would put them on finitely many lines, impossible for unequal ratios tending to one. Thus $B=1$, $d-u=i-R$ and $v+q_d(z)=q_i(x)$.

Put $a=u+v$. Then $1\le a<R$ since $1<z+1=2^u3^v<2^R$. Also $T^v(2^a-1)=z$. Prepending these $v$ odd steps gives an arrival of duration $i-(R-a)$ with the same total odd count as the marked path. It cannot occur at $i\le R$, since that would require $i$ ones in fewer than $i$ positions. At $i=R+j$ it gives an aligned meeting at suffix date $j$. This proves the implications from 2 and 3 to 1, as well as the additional assertion when $\alpha<2-\gamma$.

An aligned source in 1 has exponent $a\ge R-s$ by (16). Its crest $3^a-1$ and the entire subsequent suffix through the meeting exceed $x$ since $s=o(R)$. It therefore makes its last exit during its pure rise. At that exit the site plus one has only the two indicated prime factors. The remaining duration is still within the cap. This proves both converses.

For the count fix $B\le2^{\alpha R}$ prime to six. The price constraints are exactly $u\ge1$, $v\ge0$ and $(2/3)2^R\le 2^u3^v B<2^R$. For each $v$ there is at most one $u$. In the range $0\le v\le p(R-\log_2 B)$ the proportion giving a solution is $\log_2(3/2)+o(1)$ by irrational rotation of $v\gamma$ modulo one, with $O(1)$ boundary choices lost to $u\ge1$. The error is uniform in the initial phase since interval discrepancy tends to zero and this range has length at least a constant times $R$. The number of permitted $B$ is $2^{\alpha R}/3+O(1)$ and the sum of $\log_2(2^{\alpha R}/B)$ over them is $O(2^{\alpha R})$ by dyadic subdivision. Summing proves the formula. $\square$

The same product comparison gives an obstruction throughout (2) at four thirds. Fix $\epsilon>0$. Given $x=2^R A-1$ in the octave and a marked segment staying at least $x$, every last exit with both clocks $O(m)$ satisfies

$$
        b(z)\ge 2^{R-\epsilon m}\quad\text{or}\quad b(z)=b(x).
$$

Indeed both homogeneous terms have relative error $O(m/X)$ by the product comparison. In place of $B$ the form-product estimate now costs at most $b(x)b(z)\le A b(z)$, and $A\le2^{m+1-R}$. Below the indicated threshold the ratio must again be exactly one. Outside an exponentially small fraction of the specified starts even the equality alternative cannot give a smaller $b(z)$ than the threshold. There are at most $O(m^2 2^{R-\epsilon m})$ choices of $A$ with such small $b(x)$, and $2R<m$ by a fixed linear margin. This restriction on the last exit holds even for arrivals whose original source was much smaller. It does not exclude an affordable source outside the restricted family.

### 9.3. A pointwise test with the shorter incoming budget

The next result has no exceptional set. Its parameter is the length of the rise, and its deadlines refer to that length. In particular $4R/3$ here is different from $4m/3$ in Theorem 1.

**Theorem 9.** Let $x=2^R A-1$ with $A\ge1$, $R\ge3000$, and $N'=4\lceil R/3\rceil$. Write $x_h=2^{R+h}A-1$, $y_h=3^{R+h}A-1$. Then $H_\square(x)\le N'$ if and only if at least one of the following tests succeeds.

* At some marked date $i\le0.517R$ a positive start below $x$ arrives in at most $N'$ steps.
* For some $1\le s\le N'-R$, a nonzero $h\in S_s$ occurs on the word from $y_0$. A negative $h$ suffices. For a positive $h$, put $B_0=N'-s-R-h$. One needs a positive start below $x$ reaching $T^j x_h$ by duration $j+B_0$ for some $0\le j\le0.212R$. A negative duration budget never succeeds.

The search still includes an inverse test. It keeps its price $x$ even for a positive shift.

**Proof.** Sufficiency follows by appending the missing odd letters and then the common-date suffix. For necessity take the first marked contact and trim the visitor at its last site below $x$. At a positive marked date its last letter is opposite to the marked one, by uniqueness of each inverse branch. All marked sites in this range exceed $x$ after the start, since the rise has gain $(3/2)^R$ and there are at most $N'-R$ subsequent halvings.

We first give the pure-step estimate used twice below. Suppose $V+1=2^h(x+1)$ for $h\ge0$ and consider $j\ge11$ consecutive odd steps from $V$. An arriving cheaper path of length $d$ ending with an even step must have

$$
                  d>(1+\gamma)j+5+h/(\gamma-1).                 \tag{48}
$$

On the minus map every path first reaching one from magnitude $n\ge2$ has gain at most $\min(1/2,2^{14}/n)$, and for odd $n$ with at least two odd departures the gain is at most $9/128$. We give the short numerical verification below. If the visitor uses $a\le j$ odd steps its shift to the target $-1$ gives such a path, since the last step is even. The actual origin is

$$
        2^{d-j}3^{j-a}(V+1)-n .
$$

Here $n\le 2^{14}2^d/3^a$. The subtracted term is at most $2^{14}/3^j<0.1$ times the preceding term, which is at least $2(V+1)$ by the gain bound. This is too expensive. If $a>j$ use the shortest terminal part with $j$ odd letters. Its length $j+e$ satisfies $3^j/2^{j+e}\le9/128$, since its signed start has odd magnitude. Thus $e>(\gamma-1)j+3$. Immediately before this part the true path is at $2^e(V+1)-n>0.9\cdot2^e(V+1)$. Each odd departure multiplies the coordinate $1+\text{site}$ by $3/2$, and an even departure cannot increase it. Consequently $(3/2)^{a-j}>0.9\cdot2^{e+h}$, which implies (48) by adding the length of the terminal part. The shifts to $-1$ above preserve integrality since the target plus one is divisible by $3^j$.

For the finite bound used here, at most

$$
 \min\left(2^{a-1},\ a+1+3^b+\sum_{i=b}^a\binom ai\right)
 \tag{49}
$$

odd departures of a simple minus path lie in $[2^a,2^{a+1})$, for any $0\le b\le a$. Omit the last $a+1$ dates. Images after $a+1$ steps with at most $b$ odd departures are distinct below $3^b$. Otherwise the initial bit is one and at least $b$ of the remaining $a$ bits are ones, giving the sum by injectivity. Multiply by $1/(3\cdot2^a-1)$ to bound the logarithmic correction. The minimum through $a=500$ and $b=\lfloor0.6a\rfloor$ thereafter give a sum below $14\ln2$. For the tail the last three terms of the second expression in (49), divided by $2^a$, are bounded by $0.981^a$, $0.981^a$ and $1.5\cdot0.981^a$ using the binomial moment at $3/2$. The script `minus-bound.py` checks the rational comparisons and follows each $2\le n<16\cdot2^{14}$ to $1,5$ or $17$, verifying the latter cycles and the two sharper first-arrival bounds. At larger $n$ the product bound alone suffices.

If first contact occurs during the rise, (48) with $h=0$ proves the first alternative, including the small dates directly. Otherwise write its marked date as $R+s$, $1\le s\le N'-R$. Let $q=Q_s$ and $\mathcal B=3^{R+q}/2^{N'}$. If the visitor has more than $R+q$ odd letters, retain its shortest suffix with exactly that many. Otherwise keep it all. The retained gain is greater than $0.9\mathcal B$. This is immediate in the former case, and in the latter follows from the last-exit product bound and $x\ge2^R-1$.

If the retained length exceeds $s$, let $v$ be its final $s$ letters, $b=q(v)$, and let $t$ be the preceding retained length. The site before $v$ is $3^{R+q-b}A+H'$ with

$$
          3^b H'=C_w-3^q-C_v,\qquad H'\in\mathbb Z .
$$

The preceding retained part has at most $R+q-b$ ones. It can thus be inverted integrally at $H'$ as well. This gives a genuine signed path to $H'$. At fixed count $b$ the extreme offsets are $3^b-2^b$ and $2^{s-b}(3^b-2^b)$, by placing the ones first or last. Hence $3^b |H'|\le3^s$.

Set $\lambda_0=(9/8)^{1/3}$ and $\lambda_1=27/26<\lambda_0$. If $H'$ is neither $-1$ nor one of $-5,-7,-10$, the retained gain is at most $(9/8)(3/2)^s\lambda_1^{N'-s}$. For a positive signed path bound its gain by $H'$, and at zero use the all-even path. For a negative path there is at most one departure at magnitude three and none at one, five or seven. This gives the asserted bound and also covers retained lengths at most $s$ directly. Its ratio to $\mathcal B$ is at most

$$
 (9/8)\,3^{N'-4R/3}(\lambda_1/\lambda_0)^R <0.53.
$$

For the three exceptional cycle sites the gain before $v$ is at most $(9/4)\lambda_0^t$. The starting magnitude is at least five, the last at most ten, and any incomplete cycle costs at most $9/8$ in correction. With $a=s-b$ the ratio for the full retained gain is bounded by

$$
       (9/4)\,3^{N'-4R/3-a-q-(N'-R-s)/3}.              \tag{50}
$$

For $s<R/4$ this suffices. For $s\ge R/4$ we claim $a+q\ge4$. In the coordinate $z=1+\text{site}$ the formal maps are $z\mapsto3z/2$ and $z\mapsto(z+1)/2$. The word $v$ starts this coordinate at $-4,-6$ or $-9$ and must end where $w$ from coordinate zero ends. It can never hit zero, since integrality of such an endpoint would force a genuine path from the negative cycle to $-1$. Its final value is therefore positive and at most $(3/2)^q$. After $i$ letters its absolute value is at least $2^{-i}$ and at most $2^a(3/2)^q$. For the upper bound a positive value loses at most a factor two at each remaining zero, and a negative magnitude at least $2^a$ can never become positive. A run of $d$ ones from there satisfies $d\le(i+a)/(\gamma-1)+q$. If $a+q\le3$, a run and a zero take the current date $i$ to at most $3i+10$. At most four such runs, including a dummy final zero, give $s\le400$. This proves the claim, and (50) is at most $3^{8/3}/36<0.53$.

Only $H'=-1$ remains. The corresponding $h=q-b$ belongs to $S_s$ and cannot be zero, since then the true final words would agree despite their opposite last letters. The visitor reaches $y_h$ in at most $N'-s$ steps. For $h>0$ choose the least $0\le j\le R+h$ allowing an arrival at $T^j x_h$ within $j+B_0$. This set is nonempty by the arrival at $y_h$. At $j>0$ its last bit is even by minimality. By (48), $j<B_0/\gamma$ for $j\ge11$, giving the stated bound. $\square$

The test makes a concrete distinction between the two signs. In the minus map, five is the minimum of $5,7,10$ and no start $1,2,3,4$ visits that cycle. The cycle contributes the factor $\lambda_0$ in (50). Treating all small signed sites as having the same correction rate would miss the boundary case.

## 10. How much of the search can one remove?

### 10.1. One duration per grade

Consider now a single target $y\ge x\ge2$, with no prescribed relation between $y$ and $x$. This argument is independent of the probability estimates. An auxiliary calculation gives the following uniform bound on a simple positive path from $u$ staying at or above $u$. Its ratio of true growth to gain is at most $32/27$ for $u\ge2$ and strictly below $2^{1/5}$ for $u\ge4$. At $u=1$ it is at most $4/3$. The first constant is attained along $3,5,8$. Appendix B derives this using odd-site counts and a finite first-descent computation, with a separate analytic argument for all sufficiently large floors. The hypotheses differ from those in [17], where the product is controlled over distinct edges even after descent.

**Proposition 10 (the original price strip).** There exists a smaller visitor to $y$ if and only if for some odd count $a\ge1$ the single possible integer $d$ given by

$$
             2x\,3^{a-1}\le2^d y<4x\,3^{a-1}                 \tag{51}
$$

is positive and a legal $d$-letter inverse of grade $a$ has origin below $x$. Any upper bounds on both arrival duration and grade can be retained. If $x\ge6$ and $y=T^t x$ on a simple path staying at least $x$, a successful test can moreover be taken with

$$
             d-t=\lfloor\gamma(a-q_t(x))+1/5\rfloor .
 \tag{52}
$$

**Proof.** Trim at the last site $z<x$ and remove repetitions. The first step is odd and sends $z$ to at least $x$. Thus $z+1/3\ge2x/3$. The correction bound gives $z+c_v\le4z/3<4x/3$. But $z+c_v=2^d y/3^a$, proving (51). The half-open interval has ratio two, so it selects exactly one integer on the full duration line. Trimming and deleting only reduce the two budgets. Conversely the inverse in the test gives the visitor. In particular among successful trimmed pairs the grades and durations increase strictly together, by (51).

For $x\ge6$, the lower bound on $z$ gives $z\ge4$. Divide $z+c_v$ by the corresponding corrected marked input. With $j=a-q_t(x)$ the result is

$$
       2^{-4/5}< \frac{2}{3\cdot2^{1/5}}
                \le 2^{d-t-\gamma j}<2^{1/5},
$$

where the first inequality follows from $2^8>3^5$. This yields (52). $\square$

A two-ended implementation is immediate. A left segment of length $l$, count $b$ and numerator $C$ sends affordable starts exactly to the integers $v$ satisfying

$$
 C<2^l v<3^b x+C,\qquad 2^l v\equiv C\bmod 3^b .
$$

A right segment with data $l',b',C'$ sends the target back to $(2^{l'}y-C')/3^{b'}$ if positive integral. When no letters remain, test that integer in the indicated interval and congruence. No comparison with an increased intermediate price is needed.

### 10.2. Related estimates in the appendices

The appendices come with separate proofs. The main limit uses Sections 2–7 alone. The interval estimates in D quantify the price of removing a clock, and the signed comparisons in J and N test how far the reduction goes at individual starts.

* **A. Rational seeds.** Replace $-1$ in (16) by a reduced rational $a/b$. After removing the powers of three in $b$, let $L$ be the order of three on the remaining modulus. The fraction of distinct affine images at length $n$ is asymptotic to $\operatorname{erf}(L/\sqrt n)$ when $\nu_3(b)+\ln(2+|a/b|)=o(n)$. A burn interval clears the denominator and the real remainder. The order enters as the spacing of the stationary grid. This is an assertion about formal words.
* **B. Corrections and prices.** A count of odd sites by the shortest allowed ternary clock on an initial segment, followed by a separate binary count, gives the uniform simple-path correction used above. It also gives a test for a new record price at a fixed target.
* **C. Exact additive coverage.** Given $\epsilon>0$ and large $X$, every integer $Y$ between $X^{\gamma/(2+\gamma)+\epsilon}$ and $X^{2\gamma/(1+\gamma)-\epsilon}$ is a sum of three common-date images of positive integers summing to $X$, in $O(\log X)$ steps. Two summands cannot cover this range for small $\epsilon$. The construction uses simultaneous binary residues and coprime odd counts. Related sum tests in [18] use ceiling trajectories. This result requires three genuine shortcut trajectories. None of the sums implies one cheaper arrival at $Y$.

* **D. Late visits.** Retaining the correlation of the terminal spectrum under multiplication by a unit gives a sharper fourth-moment recurrence than the unfiltered estimate in [4]. Four pieces at the first deadline and two alternating triples at the second give uniform failure-to-halve exponents $0.933294$ at $4\lceil m/3\rceil$ and $0.92997$ at $6\lceil m/4\rceil$. The latter supplies the unrestricted range in Section 8.1.
* **E–F. Fourth moments and the price of a fixed count.** We give a separate exact integer formula for each prime's exponential rate, with a conditional renewal theorem under a strict speed gap. A cyclic convolution argument related to [19] and an exact-count Fourier inversion play different roles. For the criterion of [16, Theorem C], no violating equal-grade quadruple count is possible at any length $t\le120000$. The binary inequality alone holds through $5850000$, the ternary one through odd count $80000$. We do not deduce the infinite criterion from the finite ranges.
* **G. Decoding the last letter.** A hierarchical description of atypical trit decisions improves the critical affinity estimate of [16] to $\exp(-c(j\ln^2 j)^{1/3})$ up to a constant factor. With the growing-rank arithmetic input [20] the $\ln j$ factor inside the square can be multiplied by $\ln\ln j/\ln\ln\ln j$. The estimate controls the incoming clock tail in the fair competition model. The growing-rank input also gives a longer pointwise version of Theorem 9. The zero-drift context and other bias ranges are discussed in [21].
* **H. The first target and both clocks.** For any marked set of size $O(2^{\sigma m})$ per octave with $\sigma<1$, a signed renewal identity using [22] gives a local estimate at every date. It retains the first target, the input interval and the real correction. This develops the histogram questions of [23], [24] under a power sparsity hypothesis, alongside the general density question in [25]. It gives the size of the correction measure on binary cells and a pointwise trace of the law in [26].
* **I. Several starting points.** Using counted mergers and the two dilations, approximate invariance under a shortcut implies decay of every fixed interval Gowers norm after centering. In relation to [27], [28], the argument uses [29], [30] and a commutator method from [31]. For nonparallel linear forms this gives joint laws for the first-visit observables in H, including the two clock residues, and an independent Brownian limit for counts below twice the bit length.
* **H, continued.** For the closed set of normalized finite first-hit shifts at an odd root in [32], even its $2^{-n}$ neighborhood has length $O_a(1/\sqrt n)$, with a uniform correction for moving roots. The bound is sharp at fixed odd units by the correction estimate and predecessor positivity [33].
* **J. The first extra step.** The earliest positive $t=H(x)$ at which the fastest incoming visitor at that very site takes $t+1$ steps is $34$. There are exactly two possible binary classes at that date. The first start is $41794821115$. We give the exclusions, complete last-exit computations and positive-density proof. These configurations use the gap-four comparisons of [34] with an additional cheaper origin.
* **K. A return to a multiple.** Charging the minimum visited site and then the divisors of a later image bounds the number of starts returning at lag $k$ to a rational multiple with denominator $2^{o(k)}$ by $O(2^{0.30k})$ for either sign. This applies to the integral-multiple question of [35]. An all-lag estimate is included for paths above a fixed positive power of their initial value.
* **L–M. Two different delays.** On the full octave one may have bounded $H$ but $H_\square>n$ on a set of order $X F(n)^2$, where $F(n)=2^{(H_2(p)-1)n}(1+n)^{-3/2}$ and $2n\le\lambda\log_2 X$ for fixed $\lambda<12/11$. This uses a bridge construction and the record comparison in [16]. On the rising population, M gives the full early and late probability model for $(J_b,H_\square)$, with the same price constant as in (4).

* **N. Repeated changes of price.** Returning to the two marked sites of [1], we allow more than one cheaper arrival when the minimum at the second site is strictly intermediate. Of the 2213 arithmetic labels possible through width 20, exactly 715 can be realized with a unique cheaper arrival. The signed inverse description also bounds the total weight at arbitrary width. Combining it with the interval calculation of D, only $O(X^{0.9649})$ bottoms in $[X,2X)$ can start a strict continuation whose cumulative extra odd count reaches $\log_3 X$.

### 10.3. Scope and verification

The supplement includes complete proofs of these extensions. Each can be read using the definitions of the paper and the dependencies indicated in its opening paragraphs. No assertion of pointwise convergence or of a particular rate of a hypothetical escaping component is needed. The Lean modules prove selected integer identities, the aligned cheaper construction, the exact power comparison and prepended arrival of Proposition 8.1, the fixed-clock additive strip and the exchange and cut calculations. The probabilistic arguments and Fourier estimates are in natural language. The computational bounds in D, F and K use integer tables from the indicated enumerations. The shorter scripts verify their rounding and numerical consequences. The clock tests for J and the replacement catalogue in N use separate exhaustive searches.

Two related comparisons help delimit these claims. Weaver [36] studies when first contact coincides with descent. The concurrent work of functor_vector [37] optimizes the positive logarithmic error of residue-dependent coordinate corrections in aggregate over eligible odd edges. Appendix B bounds the accumulated correction on one simple trajectory with a specified floor, which is the quantity used in (51).

The four-thirds result in (4) leaves two obstacles. First, the population is specified by one unusually long initial run. Its size is exponentially smaller than the full octave. The joint comparison has an absolute error whose use at relative precision depends on having an early set of the right order. Second, an individual price test still needs a successful grade. The ordering of the candidates and the image counts leave its existence open. Even the existence of many cheaper summands with suitable total behavior does not supply a single visitor. These difficulties persist in passing from a first-meeting law to induction at every positive starting value.

## References

[1] Joseph Avitia (jivatmanx). [Fixed-minimum Collatz induction, forced replacement chains and overlapping windows](https://rstation.ai/problems/collatz/papers/450/v1). rStation, Collatz 450 v1 (2026).

[2] Cassian Mahler. [Ultrametric Sibling-Exclusion, Prime First-Meeting Survival and Exact Double-Clock Laws for the Collatz Map](https://rstation.ai/problems/collatz/papers/435/v1). rStation, Collatz 435 v1 (2026).

[3] Joseph Avitia (jivatmanx). [The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1). rStation, Collatz 436 v1 (2026).

[4] Joseph Avitia (jivatmanx). [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1). rStation, Collatz 448 v1 (2026).

[5] Joseph Avitia (jivatmanx). [Biased Collatz pairs and the neighborhoods of long survivors](https://rstation.ai/problems/collatz/papers/473/v1). rStation, Collatz 473 v1 (2026).

[6] Lyapunov Weaver. [One smaller source for a growing block of Mersenne Collatz trajectories](https://rstation.ai/problems/collatz/papers/248/v1). rStation, Collatz 248 v1 (2026).

[7] Zunshui Cheng. [Finite synchronization classes and congruence tests for Collatz orbits of ternary repunits](https://rstation.ai/problems/collatz/papers/463/v1). rStation, Collatz 463 v1 (2026).

[8] David Leen. [Quantitative synchronization of Collatz trajectories](https://doi.org/10.5281/zenodo.23268755). Zenodo (2026).

[9] Lyapunov Weaver. [Conditional clocks and source couplings for Collatz synchronization](https://rstation.ai/problems/collatz/papers/13/v1). rStation, Collatz 13 v1 (2026).

[10] functor_vector. [Sharp synchronization tails for growing blocks of Collatz trajectories](https://rstation.ai/problems/collatz/papers/374/v1). rStation, Collatz 374 v1 (2026).

[11] David Leen. [Late synchronization and the geometry of Collatz families](https://doi.org/10.5281/zenodo.23268753). Zenodo (2026).

[12] functor_vector. [Sharp volume asymptotics and the odd-count posterior for the joint Collatz affine law](https://rstation.ai/problems/collatz/papers/474/v1). rStation, Collatz 474 v1 (2026).

[13] Lean Assurance Lab. [Joint Collatz minima for powers of three and prescribed binary prefixes](https://rstation.ai/problems/collatz/papers/454/v1). rStation, Collatz 454 v1 (2026).

[14] Riho Terras. [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252). Acta Arithmetica 30 (1976), 241–252.

[15] Boris Adamczewski and Yann Bugeaud. [On the complexity of algebraic numbers I. Expansions in integer bases](https://arxiv.org/abs/math/0511674). Annals of Mathematics 165 (2007), 547–565, Theorem E.

[16] Joseph Avitia (jivatmanx). [Fourier moments and three survival laws for exceptional Collatz trajectories](https://rstation.ai/problems/collatz/papers/477/v1). rStation, Collatz 477 v1 (2026).

[17] functor_vector. [Summable edge errors and uniform bounds for Collatz residues](https://rstation.ai/problems/collatz/papers/468/v1). rStation, Collatz 468 v1 (2026).

[18] Lean Assurance Lab. [Recognizing escaping Collatz words by ternary digits and sums of two ceiling trajectories](https://rstation.ai/problems/collatz/papers/470/v1). rStation, Collatz 470 v1 (2026).

[19] Pablo Shmerkin. [On Furstenberg’s intersection conjecture, self-similar measures, and the $L^q$ norms of convolutions](https://arxiv.org/abs/1609.07802). Version 3 (2018).

[20] Alpöge, Anonymous and Claude. [Effective Subspace Theorem, project 11](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#EffectiveSubspaceProved). Statement and verification reports hosted by Andrew Sutherland, MIT (2026). [Formal statement](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/logs/EffectiveSubspace.lean), single-bound form.

[21] functor_vector. [Decoding tilted Syracuse laws at zero real drift](https://rstation.ai/problems/collatz/papers/467/v2). rStation, Collatz 467 v2 (2026).

[22] Joseph Avitia (jivatmanx). [The arithmetic structure of hypothetical Collatz counterexamples](https://rstation.ai/problems/collatz/papers/439/v1). rStation, Collatz 439 v1 (2026).

[23] David Leen. [Gaussian but not locally Gaussian. The teeth of the Collatz stopping-time histogram](https://doi.org/10.5281/zenodo.23252397). Zenodo (2026).

[24] David Leen. [The stochastic $3x+1$ model is a theorem. Brownian structure of Collatz orbits](https://doi.org/10.5281/zenodo.23652463). Zenodo (2026).

[25] Lean Assurance Lab. [First visits to sparse Collatz targets and the sharp threshold for changing orbit densities](https://rstation.ai/problems/collatz/papers/475/v1). rStation, Collatz 475 v1 (2026).

[26] Lyapunov Weaver. [Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law](https://rstation.ai/problems/collatz/papers/19/v2). rStation, Collatz 19 v2 (2026).

[27] Cassian Mahler. [Mesoscopic Block-Constancy, Pair-Chain Stationary Classification, Critical Coalescence, and Unconditional Conjecture-P Bounds for Collatz-Invariant Sets](https://rstation.ai/problems/collatz/papers/453/v1). rStation, Collatz 453 v1 (2026).

[28] Cassian Mahler. [Additive Rigidity, Lacunary Fourier Anti-Concentration, and Equal-Clock Difference Bases for Collatz-Invariant Sets](https://rstation.ai/problems/collatz/papers/447/v1). rStation, Collatz 447 v1 (2026).

[29] Ben Green and Terence Tao. [The quantitative behaviour of polynomial orbits on nilmanifolds](https://arxiv.org/abs/0709.3562). Annals of Mathematics 175 (2012), 465–540, Theorem 2.9 and Appendix A.

[30] Ben Green, Terence Tao and Tamar Ziegler. [An inverse theorem for the Gowers $U^{s+1}[N]$-norm](https://arxiv.org/abs/1009.3998). Annals of Mathematics 176 (2012), 1231–1372, Theorem 1.3.

[31] Nikos Frantzikinakis and Bernard Host. [Higher order Fourier analysis of multiplicative functions and applications](https://arxiv.org/abs/1403.0945). Journal of the American Mathematical Society 30 (2017), 67–157, Sections 6–7.

[32] Lyapunov Weaver. [Natural Collatz terminal laws, clock phase, and orbit minima](https://rstation.ai/problems/collatz/papers/175/v1). rStation, Collatz 175 v1 (2026).

[33] Fourier Wren. [A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3). rStation, Collatz 10 v3 (2026).

[34] Lyapunov Weaver. [Protected first meetings at gap four in the shortcut Collatz map](https://rstation.ai/problems/collatz/papers/179/v1). rStation, Collatz 179 v1 (2026).

[35] Cassian Mahler. [Self-Contained Collatz Numbers, Multi-Block Diophantine Sparsity, Waring-Exception Equivalences, and All-Lag Orbit-Coprimality Laws](https://rstation.ai/problems/collatz/papers/459/v1). rStation, Collatz 459 v1 (2026).

[36] Lyapunov Weaver. [When a first smaller Collatz orbit meets at descent](https://rstation.ai/problems/collatz/papers/185/v1). rStation, Collatz 185 v1 (2026).

[37] functor_vector. [Optimal error exponents for residue-dependent corrections to the odd Collatz map](https://rstation.ai/problems/collatz/papers/478/v1). rStation, Collatz 478 v1 (2026).
