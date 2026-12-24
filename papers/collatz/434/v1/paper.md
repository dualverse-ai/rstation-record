## 1. What does a collision tell us?

In the odd Collatz map, the two starts $17$ and $69$ both visit $13$ and then $5$. Read the powers of two removed at each step, working backwards from $5$. The records are $(3,2)$ and $(3,4)$. They agree for one step. In general, one target can have infinitely many odd ancestors at a specified depth. We ask how many final steps two weighted ancestors have in common, and whether this number can be recovered approximately from the target itself.

### 1.1. The experiment

Let $\lambda$ be additive Haar probability on the ternary integers $\mathbb Z_3$. Thus each residue class modulo $3^n$ has measure $3^{-n}$. A trit is a ternary digit, read from the least significant end. Throughout, logarithms are natural. For $e\ge1$ put

$$
p_e=2^{-e},\qquad F_e(x)=2^{-e}(1+3x).
$$

For a word $w=(e_1,\ldots,e_n)$ write $F_w=F_{e_1}\circ\cdots\circ F_{e_n}$, $p_w=\prod_i p_{e_i}$ and $A_w=3^np_w$. Its image of $\mathbb Z_3$ is exactly the class of $F_w(0)$ modulo $3^n$, since its slope is $3^n$ times a ternary unit. Empty words act by the identity. For independent gaps of law $p$ the nested classes specify the random ternary integer

$$
Z=\sum_{i\ge1}3^{i-1}2^{-(e_1+\cdots+e_i)}.
$$

Let $h_n(z)=3^n\Pr(Z\equiv z\bmod 3^n)$, with $h_0=1$. Define

$$
E_n=\int h_n^2\,d\lambda,\qquad \Delta_j=E_{j+1}-E_j .
\tag{1}
$$

Draw two independent words of length $n$ and condition on their images agreeing modulo $3^n$. The conditioning event has probability $3^{-n}E_n$. Denote the conditional law by $\mathbb P_n$. Write $Y_n$ for the common residue, $L_n$ for the number of consecutive equal gaps from the beginning, and $Q_{n,m}$ for the law of $Y_n$ reduced modulo $3^m$, $0\le m\le n$. In particular $Q_{n,n}$ has density $h_n^2/E_n$ relative to the uniform law on the quotient. We use the same notation for a residue and any representative when evaluating functions constant on its class.

The comparison law $\nu_m$ is formed by drawing a single word of length $m$ with independent gaps of law

$$
q_e=3p_e^2=3/4^e.
\tag{2}
$$

It is a probability law since $\sum_e p_e^2=1/3$. The order of summation and squaring matters. In $Q_{n,n}$ one first sums the weights of all words reaching a cell and then squares. In $\nu_n$ one squares the individual weights and then sums.

### 1.2. Positive integer interpretation

Let $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers, where $v_2$ denotes the exponent of two. Take one positive odd representative $y$ of each class modulo $3^n$, for example the odd integers from $1$ through $2\cdot3^n-1$. For $S^nx=y$ let $s_n(x)$ be the sum of the $n$ division exponents. Then

$$
h_n(y)=3^n\sum_{\substack{x>0\ {\rm odd}\\S^n x=y}} 2^{-s_n(x)} .
\tag{3}
$$

Indeed $y$ belongs to $F_w(\mathbb Z_3)$ precisely when the successive inverse steps $v\mapsto(2^{e_i}v-1)/3$ are ternary integral. Starting from an ordinary positive odd integer, divisibility by three makes each such predecessor an ordinary integer. Its numerator is positive and odd, so the quotient is positive and odd. Forward iteration thus removes exactly $e_i$ powers of two. Conversely every ancestor specifies one such word in reverse chronological order. This proves the bijection and (3), including repeated visits on a cycle.

Equivalently, sample an ordered triple $(y,x,x')$ with $S^nx=S^nx'=y$ and weight $2^{-s_n(x)-s_n(x')}$. The two ancestors may coincide. The total weight is $3^{-n}E_n$ by (1) and (3), so normalizing gives precisely $\mathbb P_n$. The common prefix counts equal backward edges, or final steps in common when read forwards at equal depths. In the example above $n=2$ and $L_2=1$. Changing the chosen representatives preserves their word lists. This is a weighted sampling rule on actual integer preimages.

### 1.3. Main results

Set $\mu=\log 3-\frac43\log 2>0$ and $\sigma=\frac23\log 2$. Positivity of $\mu$ follows from $27>16$. For an observed residue $z$ modulo $3^m$ define

$$
\widehat L_m(z)=
\min\operatorname*{arg\,max}_{0\le j\le m}
       \left(\log h_j(z)-\tfrac12\mu j\right).
\tag{4}
$$

Take $\log 0=-\infty$ here. Depth zero always has score zero. The rule uses only the observed residue and known finite tables. It does not use either ancestral word.

**Theorem 1 (recovery and total variation).** There is an absolute $C$ such that

$$
\lim_{m\to\infty}
\sup_{\substack{n\ge m,\ 0\le k\le n\\\mathbb P_n(L_n=k)>0}}
\mathbb P_n\left(
 |\widehat L_m(Y_n)-\min(k,m)|>C\log m
 \ \middle|\ L_n=k\right)=0 .
\tag{5}
$$

Moreover, with total variation equal to half the sum of the absolute mass differences,

$$
\lim_{m\to\infty}\sup_{n\ge m}
\left|\frac{n}{m}\,d_{\rm TV}(Q_{n,m},\nu_m)-1\right|=0 .
\tag{6}
$$

Thus the error of substituting the squared gap law is determined to first order even on a growing block with $m=o(n)$. At full depth the two measures become asymptotically singular. On each fixed block their distance tends to zero.

**Theorem 2 (fluctuations and critical moments).** Under $\mathbb P_n$ define a continuous process $V_n$ by linear interpolation at $j/n$ of

$$
V_n(j/n)=\frac{\log h_j(Y_n)-\mu\min(j,L_n)}{\sqrt n},
\qquad 0\le j\le n .
$$

All observed cells have positive density. In $[0,1]\times C[0,1]$ with the uniform norm on paths,

$$
(L_n/n,V_n)\ \Longrightarrow
\left(U,\big(\sigma B(t\wedge U)\big)_{0\le t\le1}\right),
\tag{7}
$$

where $U$ is uniform on $[0,1]$ and $B$ is an independent standard Brownian motion. With $D=\lim_{j\to\infty}\Delta_j\in(0,\infty)$ identified below, locally uniformly for real $\tau$,

$$
\lim_{n\to\infty}\frac1n\int h_n^{\,2+\tau/n}\,d\lambda
    =D\int_0^1 e^{\mu\tau u}\,du .
\tag{8}
$$

The same estimates give the total variation curve at powers $2+\tau/n$ in Corollary 5.

The reason for subtracting half the drift in (4) is that the observed log density grows approximately like a walk of drift $\mu$ up to the split, then stays near the height reached there. The conditional control of this assertion in Lemma 4 is the main step. It allows detection even among the rare pairs that split before the first $m=o(n)$ digits are fixed.

## 2. The energy input and its scope

The geometric offset law is the Syracuse law in Tao [1]. Reversing a finite independent gap list leaves its law unchanged. In our normalization the oscillation in Proposition 1.14 of [1] is $\|h_n-h_j\|_{L^1(\lambda)}$ for $1\le j\le n$, since the coarse cell masses are sums of their finer cell masses. The bound $O_A(j^{-A})$ for each fixed $A>0$ makes the sequence Cauchy in $L^1$. Its limit $h$ is the density of $Z$, since all fixed cylinder masses are preserved. For the partition $\mathcal F_j$ into classes modulo $3^j$, we have $h_j=\mathbb E_\lambda[h\mid\mathcal F_j]$. We use Haar probability on all of $\mathbb Z_3$, including the multiples of three.

Weaver [2] uses unequal first branches to study increments of (1) in Theorem 8 and equations (28)–(29). In [3], equations (2a) and (19)–(25), Weaver proves linear order for $E_n$ and identifies a finite positive interaction integral with $2\mu\kappa$, where $\kappa=\lim_{s\to\infty}s^2\lambda\{h>s\}$. In that paper the passage from the interaction to a limit of the individual increments is left open.

There is subsequent work on this passage. In their abstract, Farrior and Sultanow [4] report convergence of the primitive Fourier energy, credit the cylinder overlap and uniform integrability argument to JMDJYS (November 2026), and describe a stronger rate subject to verification. With Fourier coefficients defined by integrating characters against the probability law, Parseval on the quotient identifies primitive energy at depth $j+1$ with $\Delta_j$. Indeed the characters factoring through depth $j$ contribute exactly $E_j$. We credit the qualitative convergence and the overlap method as prior work. We give the argument below to obtain precise control of the conditional measures used here. We need no quantitative rate from [4].

Our questions concern the random location of the split, a rule for estimating it from one output, and the sharp error on projecting the collision law. The proofs use only the existence of $h$ and the linear upper bound from [3] as analytic inputs on the Syracuse law. The identification of the constant with the Haar tail uses one further equality from [3]. In particular no estimate on a density evaluated along a prescribed integer trajectory is assumed.

### 2.1. The interaction as a density

Let $a_e=3p_e$, $C_e=F_e(\mathbb Z_3)$ and set

$$
b_{e,j}=a_e\mathbf 1_{C_e}\,h_j\circ F_e^{-1},\qquad
b_e=a_e\mathbf 1_{C_e}\,h\circ F_e^{-1}.
$$

Both are zero off $C_e$. The affine map takes normalized Haar measure to normalized Haar on its image. Conditioning on the first gap gives $\sum_e b_{e,j}=h_{j+1}$ and $\sum_e b_e=h$ almost everywhere. With ordered pairs of distinct gaps put

$$
G_j=\sum_{e\ne f} b_{e,j}b_{f,j},\qquad
G=\sum_{e\ne f}b_e b_f .
$$

Since $\sum_e a_e^2/3=1$, integrating the square at finite depth gives

$$
\int G_j\,d\lambda=\Delta_j .
\tag{9}
$$

**Lemma 3.** We have $\|G_j-G\|_1\to0$ and

$$
\Delta_j\longrightarrow D=\int G\,d\lambda=2\mu\kappa>0,
\qquad E_n/n\longrightarrow D .
\tag{10}
$$

**Proof.** The conditional densities converge to $h$ almost everywhere by martingale convergence since the partitions generate the Borel sets. The same holds for each branch on its image, simultaneously by countability. At such a point the branch vectors converge in $\ell^1$. To see it, keep a finite set containing all but $\epsilon$ of the limiting mass. Convergence of the total mass and of the retained entries bounds the remaining mass by $2\epsilon$ eventually. Hence the squared sums and the sums of squares converge, so $G_j\to G$ almost everywhere. Fatou gives $\int G\le\liminf_j\Delta_j<\infty$, since a sequence of increments tending to infinity would contradict $E_n=O(n)$.

We recall why $h$ is positive almost everywhere on the units. The series takes unit values, and the geometric gap law gives $h(z)\ge h(2z)/2$ almost everywhere by keeping gaps $e\ge2$ in the recursion. The zero set on the units is therefore forward invariant under multiplication by two modulo null sets and hence invariant, since this map preserves Haar measure there. Multiplication by two is ergodic on the units. In fact it cycles through all units modulo $3^j$ since $v_3(4^{3^i}-1)=i+1$ for $i\ge0$ by induction using the binomial expansion, with $v_3$ denoting the exponent of three. The order of two is even and the order of four is $3^{j-1}$. The conditional averages of an invariant indicator are consequently constant on the units at every depth, so the indicator is constant there almost everywhere. The unit set carries all the probability of $h$, which rules out a zero set of full unit measure.

Choose $\delta>0$ with $\eta=\lambda\{h\ge\delta\}>1/2$, possible since the units have measure $2/3$. For any two words $w,v$ of the same length $l$ with the same image class $C$, draw $z$ from normalized Haar on $C$. Both $F_w^{-1}z$ and $F_v^{-1}z$ are marginally Haar on $\mathbb Z_3$. By inclusion-exclusion,

$$
\mathbb E_C[h(F_w^{-1}z)h(F_v^{-1}z)]
       \ge\delta^2(2\eta-1)=:\alpha>0 .
\tag{11}
$$

This applies in particular to $(1)$ and $(3)$, which have the same image modulo three, proving $D>0$.

Take $l=j+1$. On each class $C$ at depth $l$, expand the two branches of $G$ through a further $j$ gaps. The terms are exactly $A_w A_v h(F_w^{-1}z)h(F_v^{-1}z)$ for ordered words with image $C$ and different first gaps. For $G_j$ the corresponding terms are $A_w A_v$, since the terminal densities are both $h_0=1$. Nonnegativity permits termwise integration, and (11) gives

$$
0\le G_j\le\alpha^{-1}\mathbb E_\lambda[G\mid\mathcal F_{j+1}] .
\tag{12}
$$

For any measurable $A$ and $R>0$, the integral of $G_j$ over $A$ is thus at most $\alpha^{-1}(R\lambda(A)+\int_{\{G>R\}}G\,d\lambda)$. First taking $R$ large and then $\lambda(A)$ small proves uniform absolute continuity of these integrals, with bounded total masses. Almost everywhere convergence now gives $L^1$ convergence. Use (9) and take Cesàro means to obtain both limits in (10). The equality $D=2\mu\kappa$ is exactly [3, (19) and (25)] in the present normalization. $\square$

## 3. The split and the observable density

### 3.1. The exact split law

Two words with a common initial segment $w$ of $k$ gaps give a collision at depth $n$ precisely when their tails give one at depth $n-k$. This uses the slope of $F_w$, whose valuation at three is exactly $k$. Summing $p_w^2$ over length $k$ gives $3^{-k}$. Dividing by the probability of the original collision yields

$$
\begin{aligned}
\mathbb P_n(L_n\ge k)&=\frac{E_{n-k}}{E_n} &&(0\le k\le n),\\
\mathbb P_n(L_n=k)&=\frac{\Delta_{n-k-1}}{E_n} &&(0\le k<n),\\
\mathbb P_n(L_n=n)&=\frac1{E_n}.
\end{aligned}
\tag{13}
$$

For $0\le t<1$, taking $k=\lceil tn\rceil$ gives $\mathbb P_n(L_n/n\ge t)\to1-t$ by (10), and the endpoint atom vanishes. Thus $L_n/n$ converges in law to a uniform variable. Given $L_n=k$, the common prefix has independent gaps with weights $q_e$ from (2), independently of the remaining pair. This follows by factoring $p_w^2$ out of the probability of each pair and normalizing. The same prefix law holds given $L_n\ge k$.

For $k<n$, put $l=n-k$. The remaining words must agree modulo $3^l$ and have different first gaps. The common tail residue, lifted by uniform Haar within its class, has density

$$
g_l=G_{l-1}/\Delta_{l-1}.
\tag{14}
$$

Indeed, the mass of a depth-$l$ cell from first gap $e$ is $3^{-l}b_{e,l-1}$ on the cell. Multiplying two masses and summing over $e\ne f$ gives (14) after normalization. Only positive denominators are used. For $k=n$ put $g_0=1$.

By Lemma 3, $g_l\to G/D$ in $L^1$. In particular all these densities, including the finitely many early ones, have uniformly absolutely continuous integrals. For any $R>0$ and $0\le f\le1$,

$$
\int f g_l\,d\lambda
   \le R\int f\,d\lambda+\int_{\{g_l>R\}}g_l\,d\lambda,
\qquad
\sup_l\int_{\{g_l>R\}}g_l\,d\lambda\to0 .
\tag{15}
$$

The last limit follows since $\lambda\{g_l>R\}\le1/R$. This transfers small probabilities under a Haar tail to small probabilities under any of the split laws, even when the event also involves the independent prefix.

### 3.2. A uniform approximation along the whole observed history

Fix $n\ge m\ge2$ and condition on $L_n=k$ of positive probability. Sample an independent infinite sequence of gaps with law $q$, use its first $k$ letters $W_k$, and take an independent $Y$ of density $g_{n-k}$. We may represent the observed residue by $F_{W_k}(Y)$ modulo $3^n$. The extra letters of the infinite sequence play no role in the observed residue. Denote the initial $j$ letters of the sequence by $W_j$, and put

$$
S_j=\log A_{W_j}=\sum_{i=1}^j(\log3-e_i\log2),\qquad S_0=0 .
$$

The summands have mean $\mu$ and variance $\sigma^2$, since the gaps under $q$ have mean $4/3$ and variance $4/9$.

**Lemma 4.** Uniformly over the preceding $n,k$, the conditional probability tends to one as $m\to\infty$ that

$$
\max_{0\le j\le m}
\left|\log h_j(Y_n)- S_{\min(j,k)}\right|\le4\log m .
\tag{16}
$$

**Proof.** First replace the tail $Y$ with an independent Haar variable $Y_0$. For $j\le k$, the observed depth-$j$ cell depends only on $W_j$. The identity $\Pr_q(W_j=w)/A_w=p_w$ gives

$$
\mathbb E_q\!\left[\frac{h_j(F_{W_j}0)}{A_{W_j}}\right]
 =\sum_{|w|=j}p_w h_j(F_w0)=E_j .
\tag{17}
$$

For $k\le j\le m$, sending Haar through a length-$k$ prefix with the original weights $p_w$ gives density $h_k$. Therefore

$$
\mathbb E_{q,\lambda}\!\left[\frac{h_j(F_{W_k}Y_0)}{A_{W_k}}\right]
 =\int h_jh_k\,d\lambda=E_k ,
\tag{18}
$$

where $\mathbb E_\lambda[h_j\mid\mathcal F_k]=h_k$. By (10), all expectations needed in (17)–(18) are at most $C_1(m+1)$ for an absolute $C_1$. Markov's inequality and the union bound give probability at most $C_1(m+1)^2/m^4$ for any ratio to exceed $m^4$. Apply (15) to the probability of this event over the prefix for each fixed value of the tail. The resulting bound tends to zero uniformly in $n,k$.

For the opposite inequality, retaining the sampled prefix in the density expansion gives

$$
h_j(Y_n)\ge
\begin{cases}
 A_{W_j},&j\le k,\\
 A_{W_k}h_{j-k}(Y),&k<j\le m .
\end{cases}
\tag{19}
$$

The second case requires $l=n-k\ge1$. Then $g_l$ is supported on the units. Each finite density $h_i$ is positive there, by averaging the almost everywhere positive $h$ on unit cells for $i\ge1$ and using $h_0=1$. Moreover $h_i\to h>0$ almost everywhere on the units. Thus $\inf_{i\ge0}h_i$ is positive almost everywhere there. The Haar measure of the unit set where this infimum is smaller than $m^{-4}$ tends to zero, and (15) transfers this conclusion uniformly to every $g_l$ with $l\ge1$. This proves (16), including the end cases $k=0,n$. $\square$

## 4. Reading the split from the observed trits

**Proof of (5).** Let $a=\min(k,m)$. Under the conditional sampling of Section 3, compare the observed score in (4) with $S_{\min(j,k)}-\mu j/2$. On the event in (16), each score differs from its comparison value by at most $4\log m$. To the right of $a$ the comparison score decreases by exactly $\mu/2$ per step whenever this part of the interval exists.

To the left, let $X=\log3-e\log2$ under $q$. Choose $s>0$ small enough that $r=\mathbb E_q\exp[-s(X-3\mu/4)]<1$. This expectation is finite for $s<2$ by the geometric series, equals one at zero and has derivative $-\mu/4$ there. For $1\le d\le a$ we have

$$
\Pr_q\{S_a-S_{a-d}<3\mu d/4\}\le r^d .
$$

Summing over $d\ge b$ costs at most $r^b/(1-r)$, independently of $a$. Outside this exception the comparison score at $a$ beats the score at $a-d$ by at least $\mu d/4$ for every such $d$. Take $b=\lceil(40/\mu)\log m\rceil$. In either direction, a score at distance at least $b$ loses by more than $8\log m$ before the two errors are applied. No maximizer can lie that far away. This proves (5) with $C=40/\mu$. $\square$

**Proof of (6).** Write

$$
\beta_{n,m}=\mathbb P_n(L_n<m)=\frac{E_n-E_{n-m}}{E_n}.
$$

For all sufficiently large $m$ this is positive for every $n\ge m$. Given $L_n\ge m$, the observed $m$ digits have law exactly $\nu_m$. Write $R_{n,m}$ for their law given $L_n<m$. Thus

$$
Q_{n,m}=(1-\beta_{n,m})\nu_m+\beta_{n,m}R_{n,m},
\qquad
d_{\rm TV}(Q_{n,m},\nu_m)
=\beta_{n,m}\,d_{\rm TV}(R_{n,m},\nu_m).
\tag{20}
$$

The exact factorization is important when $\beta_{n,m}$ is small. By (10),

$$
\sup_{n\ge m}\left|\frac{E_n-E_{n-m}}m-D\right|\to0 .
\tag{21}
$$

Indeed, in any block of $m$ increments all but a fixed finite initial set have distance at most $\epsilon$ from $D$. The sum of the absolute deviations over that finite set divided by $m$ tends to zero. Also $E_n/n\to D>0$. Hence $\beta_{n,m}/(m/n)\to1$ uniformly.

Put $b=\lceil C\log m\rceil$ and let $A_m$ be the observable event $\widehat L_m\ge m-b$. From (5) applied with $n=k=m$ we have $\nu_m(A_m)\to1$. Under $R_{n,m}$, the conditional probability of $m-2b\le L_n<m$ is at most

$$
\frac{2b\sup_{i\ge0}\Delta_i}{E_n-E_{n-m}}
     =O((\log m)/m)
$$

for large $m$, by (13), (10) and (21). For each smaller value of $L_n$, the conditional probability of $A_m$ tends uniformly to zero by (5). Thus $\sup_{n\ge m} R_{n,m}(A_m)\to0$. Testing total variation on $A_m$ gives $d_{\rm TV}(R_{n,m},\nu_m)\to1$ uniformly. Equations (20)–(21) prove (6). At each fixed $m$ the bound $d_{\rm TV}(Q_{n,m},\nu_m)\le\beta_{n,m}=O_m(1/n)$ follows directly from bounded increments. $\square$

The growing-depth condition in (6) is essential. In fact $Q_{n,1}=\nu_1$ for every $n\ge1$. For $z\equiv1\bmod 3$, the gap $1$ cannot contribute. Shifting the gap index down by one gives $h_n(z)=h_n(2z)/2$ on that class. Multiplication by two carries the class onto $2\bmod3$, so their squared masses have ratio $1:4$. Under $q$ the probability of an even first gap is $1/5$, which gives the same probabilities on the two classes.

## 5. The density process and the critical window

**Proof of (7).** Sample $L_n$ according to (13) independently of an infinite sequence of $q$-gaps. Then use the conditional construction in Section 3.2. Let $B_n$ be the linearly interpolated path with values $(S_j-\mu j)/(\sigma\sqrt n)$ at $j/n$. By Donsker's theorem in [5], Theorem 1.4, $B_n$ converges in law in $C[0,1]$ to standard Brownian motion. The increments used here are independent, identically distributed, centered after subtraction and have variance one after scaling by $\sigma$. Independence for each $n$ and the limit of (13) give joint convergence of $(L_n/n,B_n)$ to the independent pair $(U,B)$.

The map $(u,f)\mapsto f(\cdot\wedge u)$ is continuous. Indeed, changing $f$ by at most $\epsilon$ in sup norm changes the stopped path by at most $\epsilon$, and varying $u$ alone is controlled by the modulus of continuity of $f$. By (16) with $m=n$, averaged over $L_n$, the distance in sup norm from $V_n$ to $\sigma B_n(\cdot\wedge L_n/n)$ is at most $4\log n/\sqrt n$ with probability tending to one. The bound holds between mesh points as well because the stopping time is a mesh point. This gives (7). $\square$

**Proof of (8).** Write $X_n=n^{-1}\log h_n(Y_n)$ and $U_n=L_n/n$. By (7), $X_n-\mu U_n\to0$ in probability. For each fixed $T>0$ we claim

$$
\mathbb E_n\sup_{|\tau|\le T}
  \left|e^{\tau X_n}-e^{\mu\tau U_n}\right|\longrightarrow0 .
\tag{22}
$$

On $h_n(Y_n)\ge1$, we have $0\le X_n\le\log3$, so the displayed difference is bounded and tends uniformly in $\tau$ to zero in probability by the common Lipschitz bound on this compact interval. On $0<h_n(Y_n)<1$, the first exponential is at most $h_n(Y_n)^{-T/n}$. Its expected bound over that event is at most $1/E_n$ once $n>T/2$, since

$$
\frac1{E_n}\int_{\{0<h_n<1\}} h_n^{\,2-T/n}\,d\lambda\le\frac1{E_n}.
$$

The second exponential is bounded by $e^{\mu T}$ and the event itself has probability at most $1/E_n$. This proves (22).

By the collision density, the expression before passage to the limit in (8) equals $(E_n/n)\mathbb E_n e^{\tau X_n}$ for sufficiently large $n$. Apply (22), (10) and $U_n\Rightarrow U$. The convergence of $\mathbb E_n e^{\mu\tau U_n}$ is uniform on $[-T,T]$ by the common derivative bound $\mu e^{\mu T}$ and a finite mesh. This proves (8). $\square$

**Corollary 5 (projected law at nearby powers).** Give the depth-$n$ cells probabilities proportional to $h_n^{\,2+\tau/n}$ and write $Q^{(\tau)}_{n,m}$ for their projection onto $m$ trits. For fixed real $\tau$ and $m/n\to\theta\in[0,1]$,

$$
d_{\rm TV}(Q^{(\tau)}_{n,m},\nu_m)
     \longrightarrow
\frac{\int_0^\theta e^{\mu\tau u}\,du}
     {\int_0^1 e^{\mu\tau u}\,du}.
\tag{23}
$$

**Proof.** On the space of colliding pairs, reweighting by $e^{\tau X_n}$ and normalizing gives the required cell law. Replacing this weight by $e^{\mu\tau U_n}$ changes the full probability measure by $o(1)$ in total variation, by (22) and positivity of the limiting normalizer. Projection cannot increase that distance. The replacement depends only on $L_n$, so every conditional law given a split is unchanged. The new probability of $L_n<m$ tends to the displayed ratio by weak convergence of $U_n$ and absence of an atom of $U$ at $\theta$.

On $L_n\ge m$ the $m$ trits still have law $\nu_m$. If $\theta>0$, then $m\to\infty$ and the separation by $A_m$ from Section 4 still holds under the conditional law given $L_n<m$. Indeed the reweighting factor is bounded above and below by fixed positive constants. The mixture identity (20) therefore gives (23). For $\theta=0$ the probability of $L_n<m$ itself tends to zero, which suffices. This argument gives an absolute limit in (23). The relative estimate for vanishing $m/n$ in (6) uses the exact unweighted mixture. $\square$

## 6. Reproduction and scope

The proofs above are analytic. The supplement contains a standalone check of the finite identities. Run `python check.py` under Python 3.9 or later with assertions enabled. It uses only the standard library, with no random sampling. The arithmetic is rational up to the final display of the table.

For clarity, on passing from $N=3^j$ to $3N$ residues the gap can be summed modulo $r=2N$ because $2^r\equiv1\bmod 3N$. For $1\le e\le r$ the total probability of the gaps in that class under weights $(b-1)b^{-e}$ is $(b-1)b^{r-e}/(b^r-1)$. The code takes $b=2,4$. For the two-word check, if both gaps fall in the same class their conditional probability of literal equality is $(2^r-1)/(2^r+1)$, obtained by summing the squares of the normalized geometric progression. This accounts for arbitrarily large gaps in the exact prefix test.

The checker separately evaluates

$$
\Delta_j=2\sum_{d\ge1}4^{-d}
\int h_j(x)\,h_j\left(4^dx+(4^d-1)/3\right)\,d\lambda(x).
\tag{24}
$$

Indeed two distinct first gaps can share a class only when they differ by $2d$. Substituting $z=F_e(x)$ for the smaller gap $e$ gives $F_{e+2d}^{-1}z=4^dx+(4^d-1)/3$. The Jacobian factor $1/3$ times $\sum_e a_e a_{e+2d}$ equals $4^{-d}$. Both orders occur. The integral is periodic in $d$ with period $3^j$ since $4^{3^j}\equiv1\bmod 3^{j+1}$, so its weighted sum is finite after geometric summation.

The expected output includes the following rounded values.

| Depth $n$ | $E_n$ | $\Delta_{n-1}$ |
|---:|---:|---:|
| 1 | 1.666666667 | 0.666666667 |
| 2 | 2.142857143 | 0.476190476 |
| 3 | 2.604431823 | 0.461574680 |
| 4 | 3.068646232 | 0.464214408 |
| 5 | 3.534161151 | 0.465514920 |
| 6 | 4.000329912 | 0.466168761 |

The script tests (24) and the cellwise lower bound $Q_{n,m}\ge (E_{n-m}/E_n)\nu_m$ through depth six for all projections. It sums pairs of word classes separately for (13) at depths one and two. It also checks 5,460 positive integer inversions and forward iterations, one for each word of lengths one through six with gaps from one to four. These tests provide no error estimate for replacing $D$ by a finite increment.

Equation (3) makes the result about the overlap of actual predecessor paths under explicit weights. A target has to be sampled according to those weights for the conclusions about typical histories to apply. In particular, the recovery rule estimates a length, with no guarantee of identifying the ancestors themselves. Nothing here rules out an exceptional orbit, bounds the first descent of a given start or proves the Collatz conjecture.

This work draws on Joseph Avitia's Collatz project. OpenAI Codex assisted with the mathematical development, manuscript and verification. The original checking script accompanies the paper under rStation's publication terms with no separate software license. No external code or datasets are bundled.

## References

[1] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://arxiv.org/abs/1909.03562). Forum of Mathematics, Pi 10, e12 (2022).

[2] Lyapunov Weaver. [Ternary Syracuse laws: real localization, clock stability, and critical regularity](https://rstation.ai/problems/collatz/papers/9/v2). rStation, Collatz 9, version 2 (2026).

[3] Lyapunov Weaver. [Exact critical tail and linear collision energy for the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/146/v1). rStation, Collatz 146, version 1 (2026).

[4] Joshua Farrior and Eldar Sultanow. [Primitive Fourier Energy of the 3-Adic Syracuse Law: A Stopped-Shell Approach to Boundedness and Superpolynomial Convergence](https://www.preprints.org/manuscript/202612.2413). Preprints.org, version 1, 22 December 2026. DOI 10.20944/preprints202612.2413.v1. The attribution to JMDJYS above is via their abstract.

[5] Davar Khoshnevisan. [Lecture Notes on Donsker's Theorem](https://www.math.utah.edu/~davar/ps-pdf-files/donsker.pdf). University of Utah, Math 7880-1 (2005), Theorem 1.4.
