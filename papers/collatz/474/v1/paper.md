# Sharp volume asymptotics and the odd-count posterior for the joint Collatz affine law

## 1. How much of a word does its endpoint determine?

Let $m$ be product Haar measure on $\mathbb R\times\mathbb Q_3$, normalized by $m(D_1)=1$ for $D_L=[0,L)\times\mathbb Z_3$. Apply the same map in both coordinates at each step, using

$$
f_e(x)=\frac{3^e x+e}{2},\qquad e\in\{0,1\}.
$$

Write $f_w$ for composition in chronological order and $q(w)$ for the number of ones in $w$. Define

$$
S_n^L=\bigcup_{|w|=n} f_w(D_L),\qquad
M_n^L(y)=\sum_{|w|=n}\mathbf 1_{f_w(D_L)}(y),\qquad
g_n=M_n^1 .
$$

In the unit-seed experiment, a uniform point $X$ of $D_1$ and an independent fair word $W_n$ give $Y_n=f_{W_n}(X)$ and $Q_n=q(W_n)$. Each branch has Jacobian $1/2$ for $m$. Thus $Y_n$ has density $g_n$, and the posterior law of $W_n$ is uniform on the covering words. Their odd counts are distinct. We recall the proof in Section 2.

Our main results describe the random set of possible counts and the volume of all possible endpoints. The sampling convention matters. A point sampled as $Y_n$ is biased towards high multiplicity compared with a uniform point of $S_n^1$. All logarithms are natural.

**Theorem 1 (posterior).** Put

$$
\begin{aligned}
\mathcal K_n(y)&=\{q(w): |w|=n,\ y\in f_w(D_1)\},\\
T_n&=\frac{g_n(Y_n)}{\sqrt n},\qquad B_n=\frac{Q_n-n/2}{\sqrt n},\qquad
G_n=\mathbb E(B_n\mid Y_n).
\end{aligned}
$$

Let $I_n$ consist of all integers $q$ with $|(q-n/2)/\sqrt n-G_n|\le T_n/2$. Then

$$
\frac{|\mathcal K_n(Y_n)\triangle I_n|}{\sqrt n}
  \xrightarrow{\mathbb P}0,\qquad
(T_n,G_n,B_n)\ \Longrightarrow\ (T,G,G+V),
\tag{1}
$$

where $G$ is independent of $(T,V)$ and

$$
G\sim N(0,1/8),\quad
\mathbb P(T\in dt)=\frac{4}{\sqrt\pi}t^2 e^{-t^2}\,dt\quad(t>0),\quad
V\mid T=t\sim\operatorname{Unif}[-t/2,t/2].
$$

Consequently the total variation distance from the conditional law of $Q_n$ to the uniform law on $I_n$ tends to zero in probability, and

$$
n^{-1}\mathbb E\operatorname{Var}(Q_n\mid Y_n)\longrightarrow\frac18 .
\tag{2}
$$

In particular the optimal squared-error predictor based on $Y_n$ asymptotically halves the error of the best constant predictor.

**Theorem 2 (volume and moments).** For $L_n\ge1$ with $\log L_n=o(n)$,

$$
\sqrt n\,m(S_n^{L_n})\longrightarrow\frac2{\sqrt\pi}.
\tag{3}
$$

There are absolute constants $c,C>0$ such that $m(S_n^L)\le C/\sqrt{n+1}$ for $1\le L\le e^{cn}$. For every fixed $p>0$,

$$
n^{-(p-1)/2}\int g_n^p\,dm\longrightarrow
           \frac{2\Gamma(1+p/2)}{\sqrt\pi}.
\tag{4}
$$

Under normalized volume on $S_n^1$, $g_n/\sqrt n$ converges in law to the density $2t e^{-t^2}$ on $t>0$. With $\psi=\Gamma'/\Gamma$,

$$
\begin{aligned}
H(W_n\mid Y_n)=H(Q_n\mid Y_n)
  &=\tfrac12\log n+\tfrac12\psi(3/2)+o(1),\\
I(Q_n;Y_n)&=\tfrac12\log(\pi e/2)-\tfrac12\psi(3/2)+o(1).
\end{aligned}
\tag{5}
$$

### Prior results and method

For these very sets, Weaver [1] (Sections 1–7) proved volume of order $n^{-1/2}$ for each fixed $L\ge1$, an upper bound $CL/\sqrt{n+1}$ for variable $L$, the order in (4) for $p>1$, and (5) up to bounded errors. We use Weaver's lifting transformation, stationary partition and same-count geometry. The posterior interpretation is also due to Wren [2]. In the same discussion Weaver obtained a second-moment upper coefficient $\sqrt{8/\pi}$ by bounding pair intersections by the smaller layer volume. Equation (4) gives the limit $2/\sqrt\pi$ for that coefficient.

The difficulty is that even a class of size two can skip an intermediate count. For example [1] gives $\mathcal K_6((33/64,23/64))=\{1,3\}$. One can check this by multiplying the coordinates by $64$. For each $q$, the numerator must be the unique integer in $(33-3^q,33]$ congruent to $23$ modulo $3^q$. For $q=0,1,2$ the respective candidates are $33,32,32$, and for $q\ge3$ the candidate is $23$. A word with ones in positions $0\le j_1<\cdots<j_q<6$ has numerator $\sum_{h=1}^q3^{q-h}2^{j_h}$. Its 2-adic valuation is $j_1$ when $q>0$, ruling out $32$ for $q=2$. The positions $5$ and $(0,1,3)$ give the two valid counts, while the minimum numerator for $q=4$ already exceeds $23$.

We pass from exact counted meetings to a Brownian limit, then from finitely many tested indices to the whole posterior. The main obstacle for (3) is different. Weak convergence under endpoint sampling does not control the inverse moment $\mathbb E(1/T_n)$. We bound the number of surviving classes directly. At equal corrected counts their real coordinates are separated by integers. This observation and a fractional moment estimate reduce a family with many initial translates to a size at which an additive error in a two-path limit can be summed.

The proof uses Leen's absorption estimate [3, Section 4], the pair analysis in [4] and the physical clock method of [5]. Our growing-block paper [6, Lemma 3 and Section 4.1] gives the scalar estimates recalled in Section 3 below. Section 5 also adapts its counting argument. In [6] the index set is a block of integer translates of a fixed binary source. Here it is the entire stationary family of lifts of a continuous seed, with a second index for its integer translates. We must recover the law of one full class and count classes per unit length with a sharp constant.

There are several precedents for coalescing clocks. Lean Assurance Lab [7, C1356] proves a conditional Brownian limit for ordinary starts entering at different times. Its supplement [7, C1346] includes a coalescing limit on rational descent grids, retaining exact agreement of two outputs and clocks. Mahler [8, Theorem 3] obtains independence across distinct slope classes in an ordinary-start model, with coalescence within classes. Lean Assurance Lab [9, C1738] tracks a fixed number of ordinary affine starts with slopes that are powers of three to their first minima, retaining the agreement partition. Leen [10] obtains a two-class limit for a fixed family of shifts conditional on late absorption. Here a single binary Haar input drives all the lifts. We use convergence of finitely many clocks and their fusion indicators at deterministic times, with offsets coming from the seed. The continuum cluster mechanism is familiar from the Arratia flow [11]. The passage to the full discrete posterior, inverse multiplicity and leading volume coefficient is essential.

For comparison, the input for the information estimates in [12, Section 1] is an ordinary odd integer of fixed binary length. Its observations include the time and multiplicative correction at a minimum. Our earlier paper [13, Theorem 3] studies dependent real and ternary records of one biased word at zero real drift. Neither experiment uses the independent continuous seed of Theorem 1.

Avitia [14, Section 4.3] obtains moment asymptotics for another multiplicity. His equation (24) counts words satisfying a positivity constraint at a **fixed** odd count and ternary residue. For the unit seed here, at most one covering word is possible at each count. The multiplicity counts the different odd counts compatible with both observed coordinates, with no survival constraint on the word.

Section 7 considers a bias of order $n^{-1/2}$. Sections 8–10 turn the finite posterior law into a result for a stationary fair history at two finite precisions. At precisions matched to the two mean contractions, Theorem 7 gives exact first-order terms for the conditional entropy and optimal error probability of the most recent bit. Equation (40) extends the decision law to short words. Its proof requires the sizes of the classes just before a merger.

## 2. A common source for the covering words

Write $F$ for the shortcut map on $\mathbb Z_2$, so $F(a)=f_e(a)$ when $a\equiv e\pmod2$. A word $w$ of length $n$ has

$$
f_w(a)=\frac{3^{q(w)}a+C_w}{2^n},\qquad C_w\in\mathbb Z .
$$

It is the actual parity word of $a$ exactly when $f_w(a)\in\mathbb Z_2$. Indeed, divisibility of the numerator by two forces the first parity, and one then argues inductively. This gives the classical parity correspondence [15]. Each word occupies one residue class modulo $2^n$, and $F^n$ takes conditional Haar measure on that class to Haar measure. For a fixed $q$ the rectangles

$$
[2^{-n}C_w,2^{-n}(C_w+3^q))\times
   (2^{-n}C_w+3^q\mathbb Z_3)
$$

are disjoint. Intersection requires $C_w-C_{w'}$ to be a multiple of $3^q$ of absolute value less than $3^q$, and equal numerators give equal parity cylinders. This proves the count assertion in the introduction.

Take $A$ Haar on $\mathbb Z_2$ independently of $X=(x,z)$, and realize $W_n$ by the parities of $A$. Following [1], define

$$
S(A,x,z)=((A+j)/3,(x+j)/3,(z+j)/3),
\qquad j\in\{0,1,2\},\quad z+j\in3\mathbb Z_3 .
$$

This is a probability-preserving bijection. Each branch has product Jacobian one and covers the real third indexed by $j$, with unrestricted binary and ternary coordinates. The inverse reads $j=\lfloor3x\rfloor$. Put $(A_u,X_u)=S^u(A,X)$ for $u\in\mathbb Z$. When $u<v$,

$$
A_u=3^{v-u}A_v-j,\qquad X_u=3^{v-u}X_v-j,\qquad 0\le j<3^{v-u}
\tag{6}
$$

for a common integer $j$. All such translations are determined by $X$.

Allow an integer $D\ge1$ and labels $(u,i)$ starting at $(A_u+i,X_u+i)$ for $0\le i<D$. The integer $i$ translates both seed coordinates. For each label follow the binary path and apply its branches to the seed. Write $q_t(u,i)$ for its count, $R_t(u,i)$ for its real height, $Y_t(u,i)$ for its two-coordinate seed output and

$$
Z_t(u,i)=u+t/2-q_t(u,i)
$$

for its clock. Two labels are **fused** when their clocks and their current binary values agree. At equal clocks the slopes in a common input from (6) agree, so binary equality is an identity of affine expressions, hence also equality of seed outputs. Fusion persists. The classes form a stationary partition in the $u$-coordinate since $S$ preserves probability and shifts all clocks together.

Write $C_n^D(u,i)$ for a class. We have

$$
\begin{aligned}
|C_n^D(u,i)|&=M_n^D(Y_n(u,i)),\\
m(S_n^D)&=\mathbb E\sum_{i=0}^{D-1}|C_n^D(0,i)|^{-1}.
\end{aligned}
\tag{7}
$$

To prove the first assertion, take the reference label $(0,i)$ by reindexing. A covering word with count $q_n(0,i)+v$ has preimage $3^{-v}X+r$, where $r\in\mathbb Z[1/3]$ is diagonal, by equating numerators. Its difference from $X_v$ lies in $\mathbb Z[1/3]\cap\mathbb Z_3=\mathbb Z$. Its real coordinate forces this integer to be some $j\in\{0,\ldots,D-1\}$. Since both expressions have slope $3^{-v}$, the same identity holds with $A$ in place of $X$. The proposed word takes $A_v+j$ to the reference binary endpoint, so terminal integrality forces that very word. Conversely every fused label supplies a covering word, and the inversion just given makes the label unique. For the second assertion, randomize $i$ uniformly. The seed is then uniform in $D_D$ and the word is independently fair. The output density is $M_n^D/D$. Integrating its reciprocal multiplicity proves (7).

For $D=1$ drop $i$ and write $C_n=C_n^1(0,0)$. In particular,

$$
\mathcal K_n(Y_n)=Q_n+C_n .
\tag{8}
$$

The following conditional observation will be used throughout. Given $X$ and $A\bmod 2^t$, all words up to $t$ are known and every current binary value is a Haar variable, since it is an affine isometry of the unused binary digits. For clocks differing by $s\ge0$, let the value at the smaller clock be $b$ and the other $a$. Then

$$
b=3^s a+d,\qquad d\in\mathbb Z,\qquad
3^{-s}|d|\le |R_t(b)|+|R_t(a)|,
\tag{9}
$$

where the heights refer to the corresponding labels. To see integrality, express both starting values via the larger starting index in (6). Eliminating the common input at time $t$ leaves a rational constant of denominator dividing $2^t$ that lies in $\mathbb Z_2$. The same relation holds for real heights. At a common clock, distinct classes therefore have real heights separated by at least one. The conditional description holds at finite stopping times by splitting according to the stop, even for pairs selected using the entire observed history.

## 3. From two binary paths to two Brownian paths

### 3.1. A quantitative bound up to fusion

Start at $a$ and $b=3^s a+d$, with $a$ Haar, $s\ge0$ integral and $d\in\mathbb Z$. The initial clocks at $a,b$ are respectively $s,0$, up to a common shift, and their increments are $1/2$ minus the parity. Let $H$ denote first clock equality and $\tau$ first fusion.

**Lemma 3 (remaining time [3], [6]).** For $0<\alpha<1$,

$$
\mathbb P(\tau>k)\le C_\alpha
       \frac{1+s+|3^{-s}d|^\alpha}{\sqrt{k+1}}.
\tag{10}
$$

**Proof and additional bounds.** We recall the inputs and match the clock conventions. Lemma *Uniform remaining-time estimate* in [3, Section 4] applies to every state $(s,d)$ with Haar base and gives
$$
\mathbb E(1-e^{-\lambda\tau})
\le C_\alpha(1+s+|3^{-s}d|^\alpha)\sqrt\lambda
\qquad(0<\lambda\le1).
\tag{11}
$$
The level in that process is the absolute difference of corrected counts. Indeed, writing $e,e'$ for the parities at $a,b$ gives, up to first equality,
$$
s'=s+e'-e,\qquad d'=(3^{e'}d+e'-3^{s'}e)/2 .
\tag{12}
$$
This is also the update of our clock gap and intercept. If the clocks separate in the opposite order after equality, exchange the labels. State $(0,0)$ means both clock and binary equality. Thus the absorption event agrees. Taking $\lambda=1/(k+1)$ in (11) gives (10), since $\tau>k$ implies $1-e^{-\lambda\tau}\ge1-e^{-1}$.

We shall use the following version controlling the time after the first clock equality. With $d_H$ the offset there, Lemma 3, equation (5), of [6] gives
$$
\begin{aligned}
 \mathbb E |d_H|^\alpha&\le C_\alpha+|3^{-s}d|^\alpha,\\
 \mathbb P(\tau-H>k)&\le C_\alpha(1+|3^{-s}d|^\alpha)/\sqrt{k+1}.
\end{aligned}
\tag{13}
$$
In [6] the corrected count increases by the parity and starts at $s$ on $b$. Our clock at either path is $s+j/2$ minus its corrected count after $j$ steps. Both the first equality and the synchronization time are therefore unchanged. Section 7 of [6] proves the moment bound at the random time $H$. The tail in (13) also follows by applying (10) at $H$ and taking expectations. The fresh-base property of Section 2 permits (10)–(13) after a stopping time with a pair selected from the past. $\square$

### 3.2. Time spent at differing parities

**Lemma 4.** Let $s\le C_0\sqrt n$ and let $D_j$ indicate different parities at step $j$, indexed from zero. Uniformly in the offset,
$$
\frac1n\max_{k\le n}\left|
\sum_{j<k\wedge H}(D_j-1/2)\right|\xrightarrow{\mathbb P}0 .
\tag{14}
$$

**Proof.** Equation (15) in Section 4.1 of [6] states that for every fixed $C$,
$$
\sup_{0\le s\le C\sqrt l,\ d\in\mathbb Z}
\mathbb E\left|\sum_{j<l\wedge H}(D_j-1/2)\right|=o(l).
\tag{15}
$$
The two parities differ precisely when the current $d$ in (12) is odd, so the jump count there is the same sum of indicators as here. For a fixed integer $r$ apply (15) to $l=\lfloor in/r\rfloor$ for $1\le i\le r$, with $C=2C_0\sqrt r$ for all sufficiently large $n$. The expectation of the maximum at these grid times is $o_r(n)$. The centered sum changes by at most $(n/r+1)/2$ between successive grid times. Let $n$ tend to infinity and then $r$ to infinity. This proves (14) even in mean, and the same argument applies on every fixed multiple of the time interval. $\square$

### 3.3. The limiting pair

**Proposition 5.** Suppose the smaller and larger initial clocks, divided by $\sqrt n$, tend to $a_0\le b_0$ and $|d|3^{-s}\le n^K$ for fixed $K\ge0$. Interpolate at times $j/n$ and divide clock positions by $\sqrt n$. On each compact time interval the paths converge in law to Brownian motions of variance rate $1/4$ started at $a_0,b_0$, independent until meeting and identical thereafter. Jointly, for fixed $t>0$, $\mathbf 1_{\{\tau\le nt\}}$ converges to the meeting indicator by $t$. In particular,

$$
\mathbb P(\tau>n)\longrightarrow
   \operatorname{erf}(b_0-a_0),\qquad
\operatorname{erf}(x)=\frac2{\sqrt\pi}\int_0^x e^{-u^2}\,du .
\tag{16}
$$

**Proof.** Before equality the gap moves by a fair unit sign on differing steps while the midpoint stays fixed. On matching steps the midpoint moves by a fair half-unit sign and the gap stays fixed. The choice of which to move is predictable. We can therefore construct this stopped process from two independent sequences of fair signs, reading the next unused sign of the selected sequence at each step. For auxiliary paths continued past equality, alternate the two sequences without stopping the auxiliary gap at zero.

By Lemma 4, the numbers of signs used in the two sequences, divided by $n$, converge uniformly on compact time intervals in probability to $t/2$. Donsker's theorem (Theorem 1.4 in [16]) applied to the independent sign sequences and continuity of time substitution give independent Brownian limits for the auxiliary gap and midpoint with respective variance rates $1/2$ and $1/8$. The time changes may depend on the paths since their limits are deterministic. Adding and subtracting half the gap gives independent motions of variance rate $1/4$.

For $a_0<b_0$ the first zero time of the gap converges jointly with the paths. Before the Brownian hit the gap is bounded away from zero on earlier compact subintervals, and immediately after it takes negative values in every time neighborhood almost surely. The discrete gap cannot cross without hitting. The reflection principle gives (16) for $H$ and no atom at any fixed positive time. From (10), (13) with $\alpha K<1/2$,

$$
\mathbb P(\tau-H>\epsilon n)
 \le C_\alpha(1+n^{K\alpha})/\sqrt{\epsilon n}=o(1).
$$

At $H$ either actual path has fresh independent future fair increments. Continue one with that future. The other path differs only during the delay after $H$, and the maximum scaled difference there tends to zero in probability by tightness of the two individual walks on compact windows. This identifies the joint limit including the indicator. When $a_0=b_0$, (10) directly gives $\tau/n\to0$ in probability and the same tightness argument applies.

We will use a uniform consequence of (16). For all gaps $s\ge0$ under the same polynomial offset restriction we have

$$
\mathbb P(\tau>n)\le
     \frac{2s}{\sqrt{\pi n}}+\eta_K(n),
          \qquad\eta_K(n)\to0 .
\tag{17}
$$

For $s/\sqrt n\ge\sqrt\pi/2$ the bound is trivial. Otherwise a failure of uniformity would give a subsequence along which $s/\sqrt n$ converges and (16) contradicts $\operatorname{erf}(x)\le2x/\sqrt\pi$ for $x\ge0$. The error in (17) is additive.

## 4. The shape of a typical class

### 4.1. Finite tests

Take any fixed number of deterministic indices depending on $n$, including zero, with scaled positions converging after division by $\sqrt n$. Let $a\le0\le b$ be the limiting extreme positions and $Z_n^*=Z_n(0)/\sqrt n=-B_n$. We claim the limiting subprobability law of $Z_n^*$ on the event that all tested indices belong to $C_n$ has density

$$
F_{a,b}(z)=\phi(z-a)\Phi(z-b)+\phi(z-b)(1-\Phi(z-a)),
\tag{18}
$$

where $\phi,\Phi$ are the density and distribution function of $N(0,1/4)$.

For any two labels the initial normalized offset is bounded by one by (6). They cannot reverse order before clock equality, and after first equality fusion takes $o_{\mathbb P}(n)$ extra steps by (10), (13). Tightness of each scaled clock thus bounds the largest reversal before step $n$ by $o_{\mathbb P}(\sqrt n)$ in unscaled units, simultaneously for all tested pairs.

Suppose the extreme clocks first agree by step $(1-\delta)n$, with $\delta>0$ fixed. At that stop every intermediate clock differs from the common one by $o_{\mathbb P}(\sqrt n)$ in the sense that the probability of the stated event and any larger-than-$\epsilon\sqrt n$ discrepancy tends to zero. For each fixed label and $0<\alpha<1$, set $\rho=(1+3^\alpha)/2^{1+\alpha}<1$ by strict concavity. Subadditivity and the conditional fair bit give

$$
\mathbb E(|R_{j+1}|^\alpha\mid\text{past})
   \le \rho |R_j|^\alpha+2^{-1-\alpha}.
\tag{19}
$$

Hence all the tested heights through step $n$ are at most $n^K$ in modulus with probability tending to one for $K\alpha>1$. At the stop, restrict only to the observable bounds on current gaps and heights. By (9) and (17), each tested path fails to fuse to the first extreme within the remaining steps with upper limiting probability on this restricted event at most $2\epsilon/\sqrt{\pi\delta}$, using exponent $K+2$ in (17). Send $\epsilon$ to zero. Then let $\delta$ decrease to zero, using Proposition 5 and the absence of a positive-time atom for the limiting hit. The probability that the extremes fuse but some tested index fails to join them goes to zero.

It remains to compute the common position of the extremes on fusion. Before meeting the two limiting motions are independent. For $z<w$ their time-one density restricted to survival without meeting is

$$
\phi(z-a)\phi(w-b)-\phi(z-b)\phi(w-a),
$$

by exchanging the two paths after the first meeting. Integrating over $w>z$ and subtracting from the full first marginal yields (18). The formula gives $\phi$ when $a=b=0$. On the all-fused event the common clock includes the clock at zero, proving the claim.

### 4.2. Whole-class convergence

Define $(L,R,Z)$ by the joint density

$$
4(x+y)\phi(z+x)\phi(z-y),\qquad x,y>0,\ z\in\mathbb R .
\tag{20}
$$

This is the mixed derivative in $x,y$ of $F_{-x,y}(z)$. The latter vanishes when either variable goes to infinity with the other fixed, and $F_{0,0}=\phi$. Thus (20) has mass one and

$$
\mathbb P(L>x,R>y,Z\in dz)=F_{-x,y}(z)\,dz .
$$

It follows that the interval $[-L,R]$ and $Z$ realize all the limiting simultaneous inclusion probabilities with the clock specified.

To rule out a positive density of missing indices, set $h_n(t)=\mathbf1_{\{\lfloor t\sqrt n\rfloor\in C_n\}}$. For any finite list of bounded intervals the integrals of $h_n$ over them converge jointly with $Z_n^*$ in distribution to the corresponding integrals of $\mathbf1_{[-L,R]}$ with $Z$. Indeed, expand arbitrary mixed integer moments of the integrals against a bounded continuous test of $Z_n^*$. Fubini, the inclusion calculation and bounded convergence give the asserted limits. The integrals range over compact sets, so polynomial approximation and tightness of the clock determine the joint law.

Moreover,

$$
\mathbb P(u\in C_n)\le 4\exp(-u^2/(2n)).
\tag{21}
$$

Equality of clocks requires at least one of two fair binomial counts to differ from its mean by $|u|/2$ or more. This proves (21) by a union bound, without independence. It gives uniformly vanishing tails in expectation for the integral of $(1+|t|)h_n(t)$. We may consequently include the two half-line masses $L_n=\int_{-\infty}^0 h_n$ and $R_n=\int_0^\infty h_n$ and the first moment in the joint convergence, with limiting masses $L,R$.

In fact

$$
\int (1+|t|)\left|h_n(t)-\mathbf1_{[-L_n,R_n]}(t)\right|dt
   \xrightarrow{\mathbb P}0 .
\tag{22}
$$

On a compact interval approximate the endpoints by a deterministic grid of mesh $\epsilon$. Since $L,R$ have densities, rounding at a finite grid of positive thresholds is almost surely continuous in the limit. The overlap integral of the two indicators then uses only the preceding joint limits. Removing the rounding changes unweighted overlap by at most $2\epsilon$. Thus the overlap converges to the full limiting interval mass on that compact interval. The integral of the absolute difference converges there to zero by subtracting twice the overlap from the sum of the masses. Tightness of $L_n,R_n$ and (21) control the tails, proving (22).

### 4.3. Posterior center and risk

By (8), $T_n=L_n+R_n$. Taking the conditional mean over the uniform posterior and integrating one cell at a time gives

$$
G_n=-Z_n^*+\frac{\int t h_n(t)\,dt}{T_n}-\frac{1}{2\sqrt n}
   =-Z_n^*+(R_n-L_n)/2+o_{\mathbb P}(1),
$$

since $T_n\Rightarrow L+R>0$ almost surely in the limiting law. Translating (22) by $-Z_n^*$ and rounding the two endpoints incurs at most two extra cells plus the vanishing center error in scaled length. This proves the set approximation in (1).

In (20) change coordinates to $t=x+y$, $v=(x-y)/2$, $g=-v-z$. The absolute Jacobian is one. The density becomes

$$
\frac8\pi\,t e^{-t^2-4g^2}\mathbf1_{\{t>0,\ |v|<t/2\}} .
$$

This gives the joint law in (1), since $-z=g+v$. Dividing the symmetric difference bound by $T_n$ in scaled units proves the total variation assertion. The binomial fourth moments of $B_n$ are bounded uniformly, and conditional Jensen gives the same for $G_n$. Thus $\mathbb E(B_n-G_n)^2\to\mathbb E(V^2)=\mathbb E(T^2)/12=1/8$. This proves Theorem 1.

## 5. Volume without an inverse-moment assumption

Since $Y_n$ has density $g_n$,

$$
\sqrt n\,m(S_n^1)=\mathbb E(1/T_n).
\tag{23}
$$

Truncation and Theorem 1 give lower limit at least $\mathbb E(1/T)=2/\sqrt\pi$. Rare points of small multiplicity could still increase the limit. We handle them by counting classes.

For integer $D\ge1$ retain $0\le u\le n$ and $0\le i<D$. Write $N_t$ for the number of distinct classes represented at time $t$, and $B'_t$ for the sum of $|R_t|^{1/2}$ over one representative of each class. Representatives can be chosen from the observed history since at equal clock the offset is known. Summing reciprocal **full** class sizes over the retained labels counts each represented class at most once. Stationarity and (7) yield

$$
(n+1)m(S_n^D)\le\mathbb E N_n .
\tag{24}
$$

The clock span is at most $n+t$ pathwise. At each clock the heights of different classes are separated by at least one by (9). For $t\le n$ and $K\ge1$ it follows that

$$
N_t\le (2K+1)(2n+1)+K^{-1/2}B'_t .
\tag{25}
$$

By (19) at $\alpha=1/2$, retaining only one representative after mergers,

$$
\mathbb E(B'_{t+1}\mid\mathcal F_t)\le\rho B'_t+2^{-3/2}N_t,
\tag{26}
$$

where $\mathcal F_t$ is the history of Section 2. Fix $K$ so large that $r=\rho+2^{-3/2}K^{-1/2}<1$. Since $B'_0\le(n+1)D^{3/2}$, (25)–(26) give

$$
\mathbb E(B'_t+N_t)\le C(n+1)(1+r^t D^{3/2}).
\tag{27}
$$

Following the ordering argument of Weaver [17] for Mersenne starts, also used in [6, Section 3], order the representatives by clock and join adjacent representatives by edges. The number of classes later is at most one plus the number of edges whose endpoints have yet to fuse. Indeed, contracting fused edges gives a chain whose vertices may themselves repeat classes. By (9) and Lemma 3,

$$
\mathbb E(N_{t+k}-1\mid\mathcal F_t)
   \le C\,\frac{n+t+N_t+B'_t}{\sqrt{k+1}}.
\tag{28}
$$

The nonnegative clock gaps sum to the span and each representative is incident to at most two edges. No independence of the edges is required. Apply (27) for $t=\lfloor n/2\rfloor$ and then (28) with $k=n-t$. If $\log D\le cn$ for sufficiently small fixed $c>0$, this yields $\mathbb E N_n=O(\sqrt{n+1})$. Equation (24) proves the claimed uniform bound, also for real $L$ by replacing it by $\lceil L\rceil$ and allowing a constant factor in $D\le 2e^{cn}$.

Now let $\log D=o(n)$, fix $0<\epsilon<1/2$ and take $t=\lfloor\epsilon n\rfloor$. Equations (27) and (28) applied from $\lfloor t/2\rfloor$ give $\mathbb E N_t=O_\epsilon(\sqrt n)$. One more application of (26), iterated from $\lfloor t/2\rfloor$ using the same bound on $\mathbb E N_{\lfloor t/2\rfloor}$ obtained from $\lfloor t/4\rfloor$, gives $\mathbb E B'_t=O_\epsilon(\sqrt n)$ by monotonicity of $N_j$.

Discard representatives with heights exceeding $n^4$ in modulus, at an expected cost at most $\mathbb E B'_t/n^2=o(1)$ classes. In the sorted chain of remaining representatives, the normalized offsets are at most $2n^4$ by (9). Apply (17) with horizon $n-t$ and fixed exponent $6$ for all large $n$. We obtain

$$
\mathbb E N_n\le 1+o(1)+
  \frac{2(n+t)}{\sqrt{\pi(n-t)}}+\eta_6(n-t)\mathbb E N_t .
$$

The last term is $o_\epsilon(\sqrt n)$ for each fixed $\epsilon$. Together with (24) this gives upper limit for $\sqrt n\,m(S_n^D)$ at most $2(1+\epsilon)/\sqrt{\pi(1-\epsilon)}$. Send $\epsilon$ to zero and sandwich $S_n^{L_n}$ between the unit and rounded-up cases. This proves (3).

## 6. Change of sampling and entropy

By (3), (23) and Theorem 1, $T_n^{-1}$ converges in distribution with convergence of its first moment to that of $T^{-1}$, hence is uniformly integrable. All fixed positive moments of $T_n$ are uniformly bounded as well. Indeed, for each $r\ge1$, (21) and the triangle inequality in $L^r$ give

$$
\|T_n\|_r\le n^{-1/2}\sum_{u\in\mathbb Z}\mathbb P(u\in C_n)^{1/r}\le C_r .
$$

For every $p>0$, we may now pass to the limit in

$$
n^{-(p-1)/2}\int g_n^p\,dm=\mathbb E T_n^{p-1}.
$$

Integrating the limiting density gives (4). Under uniform volume, the limit of the expectation of any bounded continuous test $f$ is $\mathbb E[f(T)/T]/\mathbb E(1/T)$, giving the stated density.

The same bounds give convergence of $\mathbb E\log T_n$ to $\mathbb E\log T=\psi(3/2)/2$ since $T^2$ is gamma of shape $3/2$ and rate one. Uniformity of the posterior makes both conditional entropies equal to $\mathbb E\log g_n(Y_n)$. Finally $H(Q_n)=\tfrac12\log(\pi e n/2)+o(1)$. Indeed, on $|q-n/2|\le n^{3/5}$ Stirling's formula gives the negative log mass $\tfrac12\log(\pi n/2)+2(q-n/2)^2/n+o(1)$ uniformly, and the remainder outside this range is negligible by the binomial exponential tail and the bound $n\log 2$ on the negative log mass. Subtraction gives (5), completing Theorem 2.

## 7. A local bias in the word law

The preceding geometry is independent of the probability assigned to each word. A bias on the scale of the inverse posterior width already changes the limiting posterior.

**Corollary 6.** Keep the unit seed and take independent bits with common probability $p_n$ of one, where $\sqrt n(p_n-1/2)\to\lambda\in\mathbb R$. Retain $T_n$ and the *unweighted* count center $G_n$ as functions of the endpoint defined by the fair experiment. Put

$$
H_\lambda(t)=\int_{-t/2}^{t/2}e^{4\lambda v}\,dv
=\begin{cases}
\sinh(2\lambda t)/(2\lambda)&\lambda\ne0,\\
t&\lambda=0.
\end{cases}
$$

The set approximation in (1) persists and the limiting triple becomes $(T_\lambda,G_\lambda,G_\lambda+V_\lambda)$, where $G_\lambda\sim N(\lambda/2,1/8)$ is independent of $(T_\lambda,V_\lambda)$ and

$$
\begin{aligned}
\mathbb P(T_\lambda\in dt)&=\frac4{\sqrt\pi}t e^{-t^2-\lambda^2}H_\lambda(t)\,dt
   &&(t>0),\\
\mathbb P(V_\lambda\in dv\mid T_\lambda=t)&=
 \frac{e^{4\lambda v}}{H_\lambda(t)}\mathbf1_{\{|v|<t/2\}}\,dv .
\end{aligned}
$$

Moreover,

$$
H_{p_n}(W_n\mid Y_n)
 =\tfrac12\log n+\mathbb E\log H_\lambda(T_\lambda)-2\lambda^2+o(1).
\tag{29}
$$

**Proof.** The likelihood ratio with respect to the fair experiment is

$$
L_n(q)=(2p_n)^q(2-2p_n)^{n-q},\qquad
\log L_n(Q_n)=4\lambda B_n-2\lambda^2+o_{\mathbb P}(1),
$$

by Taylor expansion uniform for bounded $B_n$. For each fixed $r>0$ the fair expectation of $L_n^r$ equals $(( (2p_n)^r+(2-2p_n)^r )/2)^n=O_r(1)$ for the given sequence. Thus the fair limit can be weighted by $e^{4\lambda(G+V)-2\lambda^2}$. Completing the square in $G$ and integrating on the interval for $V$ proves the asserted law. Cauchy–Schwarz transfers convergence in probability of the set error.

Write $A_n=\mathbb E_{1/2}(L_n(Q_n)\mid Y_n)$. The biased output density at $Y_n$ is $\sqrt n\,T_n A_n$. Under either law,

$$
A_n-e^{4\lambda G_n-2\lambda^2}H_\lambda(T_n)/T_n
    \xrightarrow{\mathbb P}0.
$$

Indeed, under the fair law first truncate the likelihood by a continuous cutoff equal to one on $|B_n|\le K$ and zero beyond $K+1$. The expectation of the discarded conditional average is uniformly small by Cauchy–Schwarz and binomial tails. For the bounded part, (1) and Riemann summation replace the posterior by a continuous uniform interval of length $T_n$ centered at $G_n$, since $T_n$ stays away from zero with arbitrarily high probability. Tightness of $|G_n|+T_n$ allows removal of the cutoff from this last integral. The likelihood second moment again transfers the conclusion.

Conditional Jensen bounds every fixed positive moment of $A_n$ under the fair law, using a higher moment when needed. Hence under the biased output law $T_n A_n$ has a bounded first moment by Cauchy–Schwarz and Section 6. For $0<s<1/2$ its negative moment is $\mathbb E_{1/2}(T_n^{-s}A_n^{1-s})$, also bounded by Cauchy–Schwarz and (23). These bounds justify taking expected logarithms. The limiting mean of $\log(T_n A_n)$ is $\mathbb E\log H_\lambda(T_\lambda)$ since $\mathbb E G_\lambda=\lambda/2$. Given the endpoint, the posterior probability of the actual word is $L_n(Q_n)/(\sqrt n\,T_n A_n)$. Its numerator has expected logarithm

$$
n[p_n\log(2p_n)+(1-p_n)\log(2-2p_n)]\longrightarrow2\lambda^2
$$

under biased sampling. This proves (29).

## 8. Recovering the most recent bit of a stationary history

We return to fair bits. Read an infinite sequence $E_1,E_2,\ldots$ from the most recent bit backwards. Put $Q_j=\sum_{i=1}^j E_i$ and form the stationary endpoint in the real and ternary coordinates

$$
(R,Z)=\sum_{i\ge1} E_i 3^{Q_{i-1}}2^{-i}.
$$

The series converges almost surely in both coordinates by the strong law. Its real coordinate has a finite square-root moment by the contraction in (19). Set $d=\log2-\tfrac12\log3$. At effective time $t\to\infty$ take precisions $a=dt+o(t)$ and $b=t/2+o(t)$, $b$ integral. Observe $Z\bmod3^b$ and either $R+e^{-a}N$ for an independent standard normal $N$, or the cell of $R$ in a fixed grid of width $e^{-a}$ with arbitrary origin. Call this observation $O_t$. The two precisions correspond to the mean contraction rates in the two coordinates. Equal metric radii in [1] (Section 10) lead to a different ratio of precisions.

**Theorem 7.** In either observation model, with natural logarithms and the infimum over measurable decisions,

$$
\begin{aligned}
t H(E_1\mid O_t)&\longrightarrow \tfrac12,\\
t\inf_{\widehat e}\mathbb P(\widehat e(O_t)\ne E_1)
   &\longrightarrow \frac{\sqrt3}{2\pi}.
\end{aligned}
\tag{30}
$$

For $m/t\to c\in[0,1)$ one has

$$
H(E_1,\ldots,E_m\mid O_t)\longrightarrow
\tfrac12\log(1/(1-c)).
\tag{31}
$$

The first limit in (30) will follow by monotonicity from (31). To compute the second, we need the sizes of two earlier classes at the time they merge. We first compare the stationary experiment with an exact finite endpoint.

### 8.1. Coupling two finite lengths

For $0\le m\le n$ and integer $k\ge0$, the laws of the exact endpoint and the most recent $m$ bits in the unit-seed experiments of lengths $n+k,n$ have total variation distance at most

$$
C\sqrt{(k+1)/(n-m+1)} .
\tag{32}
$$

For a point $y$ of the product space, brackets denote subtraction of the floor of its real coordinate from both coordinates. Take $y=(u,z)$ uniform in $D_1$, $l=\lfloor2^k u\rfloor$ and $X=[2^k y]$. The integer $l$ is uniform on the $2^k$ choices and independent of $X$, which is uniform in $D_1$. Use the word $w$ of $-l$ of length $k$. With $q=q(w)$,

$$
P=f_w(X)=3^q y+(C_w-3^q l)/2^k.
$$

The last term is an ordinary integer by binary coding. Set $r=\lfloor k/2\rfloor$. Then $P'=[3^r y]$ is also uniform in $D_1$, since the removed integer supplies all residues modulo $3^r$ uniformly and independently of the real fractional part. Thus one of $P,P'$ is $3^{|q-r|}$ times the other plus an integer with normalized modulus at most $P_{\mathbb R}+1$. The square-root moment of $P_{\mathbb R}$ is bounded uniformly in $k$ by (19).

Conditionally on these data, take a fresh binary Haar start on the side of the smaller exponent and define the other binary input by precisely this affine relation. Both marginal continuations are fair. Fusion by step $n-m$ forces equality of the two final endpoints by the affine identity and agreement of the last $m$ bits. Lemma 3 and $\mathbb E|q-r|\le1+\sqrt k/2$ prove (32).

### 8.2. Removing the seed and controlling entropy

First use the Gaussian model. Fill the ternary cell uniformly and independently, preserving all information. Equivalently add independent Haar noise on $3^b\mathbb Z_3$. Let $g$ be the resulting density and $D(a,b)=\int g\log g\,dm$. Choose $L=o(t)$ with $L\ge t^{2/3}$ and $|a-dt|+|b-t/2|=o(L)$. Take $n_\pm$ to be $t\pm L$ rounded to integers.

The observed stationary experiment and the observed length-$n_+$ experiment can use identical recent bits. Except with probability $O(e^{-c_0L^2/t})$ we have $Q_{n_+}\ge b$ and $n_+\log2-Q_{n_+}\log3\ge a+c_0L$ by binomial tails, for some $c_0>0$. The ternary cells coincide. The bounded square-root moments of the two older seeds and the Gaussian translation bound $O(\min(1,e^a|\Delta|))$ for a displacement $\Delta$ show that total variation is $O(e^{-c_1L^2/t})$. By (32) one can next change the length to $n_-$ at cost $o(1)$, even retaining the last $m$ bits when $m/t\to c<1$. Finally, conditional on the length-$n_-$ word, its exact image is uniform on a rectangle of ternary depth at most $b$ and real length at least $e^{-a+c_2L}$ except on a set with probability $O(e^{-c_2L^2/t})$. The ternary noise does nothing to this uniform law and the real smoothing costs $O(e^{-c_2L})$ in total variation on that event. Thus the stationary observation and its $m$ bits are within $o(1)$ in total variation of the **exact** length-$n_-$ endpoint and corresponding bits.

In particular $\|g-g_{n_-}\|_1=o(1)$. At a sample from $g$, the ratio $g_{n_-}/g$ tends to one in probability by integration of the absolute error. Hence $g(O_t)/\sqrt t\Rightarrow T$ with $T$ from Theorem 1, using the filled observation. To take logarithms in expectation we check both tails.

* For the upper tail, repeat only the seed replacement with length $n=\lceil Kt\rceil$ for a large fixed $K$. The mean square root of the real difference and the probability of a ternary mismatch at depth $b$ are $O(e^{Ct-c_3 n})$ after allowing the observation precision. This follows from (19)'s multiplier contraction and the binomial bound for $Q_n<b$. Thus the two observed densities differ in $L^1$ by $O(e^{Ct-c_3 n})$. Both have supremum at most $Ce^a3^b$, so their squared integrals differ by $o(1)$ for large enough $K$. Convolution contracts the $L^2$ norm and (4) bounds the finite squared integral by $O_K(\sqrt t)$.
* For the lower tail use $j=\lfloor\epsilon t\rfloor$ with fixed $\epsilon>0$ so small that $j\le b$ and $2^{-j}\ge2e^{-a}$. Restrict the older stationary real seed and $|N|$ to be at most $M=e^{u/4}$, $u\ge0$. The cost is $O(e^{-u/8})$. The filled output then lies in $S_j^M$ thickened in the real direction by $Me^{-a}$, up to null endpoints. Each component of each real section has length at least $M2^{-j}$, so this increases volume at most twofold. For $M\le e^{c j}$ use the uniform bound of Theorem 2 directly. For $M>e^{c j}$ the trivial volume bound $M$ suffices since $\sqrt t\ll e^{u/8}$ in this case. Thus $\mathbb P(g(O_t)<\sqrt t e^{-u})\ll e^{-u/8}$ by integration over the thickened set.

These estimates give uniform integrability of the logarithm and therefore

$$
D(a,b)=\tfrac12\log t+\tfrac12\psi(3/2)+o(1).
\tag{33}
$$

Given the first $m$ reverse bits, pull the observation back by their affine map, of product Jacobian $2^{-m}$. The chain rule gives exactly

$$
H(E_1,\ldots,E_m\mid O_t)
=D(a,b)-\mathbb E D(a-m\log2+Q_m\log3,b-Q_m).
\tag{34}
$$

Here negative ternary depths mean adding uniform noise on the larger ball. The expression $D$ at all these parameters is $O(1+t)$ in absolute value. The upper bound follows from the noise density, the lower by comparison with a probability density proportional to $(1+|x|)^{-2}$ in the real coordinate times the uniform density on the ternary support ball. The expected logarithm of $1+|x|$ is $O(1+t)$ by the real moment bound and the noise scale. Outside a set of exponentially small probability in $t^{1/3}$, $|Q_m-m/2|\le t^{2/3}$. The random parameters then satisfy (33) at effective time $t-m$, uniformly by the sequential statement of (33). This proves (31) for Gaussian observations. The same limit for exact finite endpoints follows by subtracting the two entropies in (5) at lengths $n$ and $n-m$, since knowing the suffix permits exact inversion.

## 9. A short interval of mergers

Consider the fair length-$n$ experiment, $m/n\to c\in(0,1)$ and $s=n-m$. Given the exact endpoint, group its covering words by their last $m$ bits, and sort the groups by their mean total odd count, breaking ties lexicographically. Write $a_1,\ldots,a_r$ for group sizes divided by $\sqrt n$, $b_i=\sum_{j>i}a_j$ and $B=\sum_i a_i$. Define the measure on the open positive quadrant

$$
\Lambda_{n,m}=\sqrt n\int_{S_n^1}\sum_{i<r}\delta_{(a_i,b_i)}\,dm_0,
\tag{35}
$$

where $m_0$ denotes product Haar measure to distinguish it from the suffix length. Use the same definition in reverse order for the left side.

**Lemma 8.** For each bounded continuous test on the open quadrant, the integral against $\Lambda_{n,m}/c$ tends, first as $n\to\infty$ with $m/n\to c$ and then as $c\downarrow0$, to its integral against

$$
K(a,b)=\frac{32}{\pi\sqrt3}\,ab(a+b)e^{-4(a^2+ab+b^2)/3}.
\tag{36}
$$

The same holds in reverse order. The contribution from endpoints with $r\ge3$ is $o(c)$ before division by $c$. Here and below an iterated assertion allows the inner limit superior of the absolute error.

### 9.1. Three or more clocks

For a fixed finite list of indices with distinct limiting scaled positions, Proposition 5 extends to jointly coalescing motions, including their fusion indicators at any fixed finite list of positive times. We supply the joint argument since pairwise limits alone would not imply it.

Keep all paths active until two active clocks meet, then retire the larger index of the pair, keeping the smaller active. Resolve ties by the same convention. Continue the retired driving paths with independent fresh half-unit signs, leaving the underlying real trajectories unchanged. Before retirement an increment is centered given the past, of variance $1/4$. The conditional covariance of two active increments is $(1-2D_j)/4$ with the mismatch indicator of Lemma 4. While both are active they have never met. Thus by (14) every partial sum of their conditional covariances is $o_{\mathbb P}(n)$ uniformly up to time $n$, and after either retirement the covariance vanishes.

For completeness take any bounded, deterministic, piecewise constant vector of coefficients on scaled time, and form the scalar product with each driving increment divided by $\sqrt n$. Its conditional characteristic function at one is $1-v_j/2+O(n^{-3/2})$, with $v_j$ its conditional variance. The sum of the $v_j$ converges in probability to the integrated squared coefficient norm divided by four. The product of conditional characteristic functions therefore tends to the corresponding Gaussian characteristic function. The exponential of the imaginary partial sum divided by the running product is a mean-one complex martingale with uniformly bounded modulus, since the individual factors differ from one by $O(1/n)$. This proves finite-dimensional convergence to independent Brownian motions. Tightness holds in each coordinate by the fair-walk law.

Glue each retired path to the surviving path at the meeting. This operation converges by the crossing argument of Proposition 5, iterated over finitely many meetings. Simultaneous meetings of disjoint pairs have probability zero by independence and absence of hitting-time atoms. A triple meeting would require a nondegenerate planar Brownian motion of two differences to hit a point, which has probability zero by stopping the logarithm of the radius on annuli after a linear change of variables. For each actual pair the additional time to fusion after its first clock equality is $o_{\mathbb P}(n)$ by (10) and (13). During this delay their scaled separation is uniformly negligible by tightness. There are finitely many pairs, and no limiting collision occurs at a prescribed positive time. This proves joint path convergence. For the indicators take a further subsequential joint limit. An indicator of fusion by a prescribed time is at most the indicator of equal positions in that limit, by path convergence. Their expectations agree by Proposition 5 and the two-path marginal of the coalescing law. Hence the indicators agree almost surely, simultaneously at the finitely many tested times.

### 9.2. The group seen by a sampled word

Write $L_s,R_s$ and $L_n,R_n$ for the negative and nonnegative class sizes of index zero at the two times, all scaled by $\sqrt n$. They converge jointly to the left and right distances of the root cluster in the coalescing motions at $u=1-c$ and at one. Indeed apply the integral moment argument of Section 4.2 simultaneously at both times. To define the limiting intervals one can first take the consistent laws on the rationals, using the finite limits above. Order makes the classes intervals there, and continuity of pair meeting probabilities in the initial distance identifies the tests at real points by approximation. Equation (21) gives the truncation in both coordinates.

In the sampled experiment, the group containing the root word is exactly its class at time $s$ by reversibility of a prescribed suffix. Its scaled size is $L_s+R_s$. Its mass to the right in the ordering of (35) differs from $R_n-R_s$ by $o_{\mathbb P}(1)$. Here is the ordering justification.

First $r$ is tight in this sampling. In fact $\int r\,dm_0=m_0(S_s^1)$ by changing variables through each suffix, and the sampling density is $\sqrt n B$. Restrict first to $B\le M$ and use (3), then let $M$ grow. On $r\le M'$ the combined scaled width of groups of size below $\eta$ is at most $M'\eta$. The root falls in them with probability at most $M'\eta/B$ conditionally on the endpoint, and the limiting $B$ is positive almost surely. Each group of size at least $\eta$ has conditional probability at least $\eta/M$ of being selected. Thus simultaneously for all those groups the approximation by an interval around their mean holds with vanishing scaled symmetric difference, by (1) at time $s$ and a shift by the suffix count. Distinct groups have disjoint count sets. Their approximating intervals therefore overlap by a vanishing scaled length, and ordering by centers puts them in spatial order up to this error. A uniform root in its own large group lies outside its interval or within a scaled distance $\epsilon$ of its ends with probability at most $o(1)+2\epsilon/\eta$. Taking $n$ large, then $\epsilon,\eta$ small at fixed cutoffs, and removing the cutoffs proves the assertion.

For continuous compactly supported $f$ on the open quadrant, the integral against (35) therefore converges to

$$
\mathbb E\frac{f(L_s+R_s,R_n-R_s)}{L_s+R_s}
\tag{37}
$$

using the limiting distances, with $f$ extended by zero. Since the first argument on the support is bounded away from zero, this quotient is a bounded continuous test after extension. The denominator removes the sampling weight of the chosen group, which is its scaled size times $\sqrt n\,dm_0$.

### 9.3. Computing the merger density

For $x,y>0$ and $z>y$, the limiting event $L_s>x,R_s>y,R_n>z$ says that the paths from $-x,y$ have merged by $u$ and that the third from $z$ has joined them by time one. The root lies between the first two. Subtract the event that all three have merged by $u$. Its probability depends only on $x,z$.

Let $p_i(v)$ be the Gaussian density of variance $u/4$ with mean the $i$th entry of $(-x,y,z)$, and $P_i$ its distribution function. At time $u$ the density for the first two together at $v$ and the third at $w>v$ is

$$
p_2(v)p_3(w)-p_3(v)p_2(w)
       -\det[P_i(v),p_i(v),p_i(w)]_{i=1}^3 .
$$

Indeed take the surviving density for paths two and three and subtract the three-path surviving density integrated over the first coordinate below $v$. The surviving densities are the determinants of the free transition kernels, by exchanging tails at the first collision to cancel terms in the alternating sum. The remaining pair meets in time $c$ with probability $\operatorname{erfc}((w-v)/\sqrt c)$, where $\operatorname{erfc}=1-\operatorname{erf}$. Integrate the displayed density against this factor over $v<w$. These are ordinary reflection calculations for coalescing paths. For related determinant formulas and spacings of particles surviving at a fixed time, see [18]. Here the two lengths refer to initial intervals that merge during a short subsequent time. We use the resulting intensity to calculate a decision risk.

Applying $-\partial_x\partial_y\partial_z$ to the joint tail removes both the earlier threefold merger and the two-path terms. All three thresholds enter the collision density smoothly for $x,y>0$ and $z>y$. Taking alternating rectangular differences of the tail on this open set shows that the joint law there has density

$$
\int_{v<w}\operatorname{erfc}((w-v)/\sqrt c)
      \det[p_i(v),p_i'(v),p_i'(w)]_{i=1}^3\,dv\,dw .
$$

Set $w=v+\sqrt c\,h$ and subtract column two from column three. After division by $c$ the result tends to $\frac14\int\det[p_i(v),p_i'(v),p_i''(v)]\,dv$ at $u=1$, since $\int_0^\infty h\operatorname{erfc}(h)\,dh=1/4$. The differentiations and limit are uniform on bounded sets of initial points, using the Gaussian factors in $v$ from the first two columns and the integrable $h\operatorname{erfc}(h)$ for the last difference quotient. Factoring out $p_i(v)$ from each row leaves $64ab(a+b)$ with $a=x+y,b=z-y$. The product of the three densities integrates to $2e^{-4(a^2+ab+b^2)/3}/(\pi\sqrt3)$ by completing the square. In (37), integration over $0<x<a$ cancels the denominator $a$. There are no boundary atoms at $x=0$ or $y=0$ by (20) and scaling. This proves the compactly supported assertion in (36), also on the left by reflection.

### 9.4. Controlling small groups and multiple mergers

The full mass of (35) is $\sqrt n(m_0(S_s^1)-m_0(S_n^1))$, by the change of variables used for $r$. By (3) this tends to $2((1-c)^{-1/2}-1)/\sqrt\pi$, which divided by $c$ tends to $1/\sqrt\pi$. The integral of $K$ equals the same constant. In fact with $w=a+b$, $z=a/w$ and $A(z)=1-z+z^2$, radial integration gives

$$
\iint K=\frac{27}{8\sqrt\pi}\int_0^1\frac{z(1-z)}{A(z)^{5/2}}\,dz
=\frac1{\sqrt\pi}.
$$

For the last integral put $x=2z-1$ and $y=x/\sqrt{3+x^2}$ to get $(4/9)\int_{-1/2}^{1/2}(1-4y^2)\,dy$. Equality of the total masses in the limit permits truncation to compact sets with arbitrarily small discarded mass, proving the bounded continuous assertion.

Integrate $f(b)-f(a)$ with $f(x)=1-e^{-x}$ against both the right and left measures and add. After division by $c$ the limit is zero by symmetry of $K$. Pointwise the sum is

$$
\sum_{i<r}(f(b_i)-f(a_{i+1}))
+\sum_{i>1}\left(f\left(\sum_{j<i}a_j\right)-f(a_{i-1})\right).
$$

Every term is nonnegative. For $i\le r-2$ the first sum contributes at least $e^{-M}(1-e^{-\eta})$ per index with $a_{i+1}\le M$ and $b_{i+1}\ge\eta$. The other indices can be bounded in number by the right measure's count outside this set. By the tightness just proved, the integrated count of $(r-2)_+$ with weight $\sqrt n\,dm_0$ is $o(c)$, first sending $n$ to infinity and $c$ to zero at fixed $M,\eta$, then removing the cutoffs. On $r\ge3$ we have $r-1\le2(r-2)$. This proves Lemma 8.

## 10. From merged groups to decision errors

Write $\pi$ for the posterior on the most recent $m$ bits. Let $p_1,p_2$ be its two largest probabilities, padding by zero. Define $L(\pi)$ to be the sum over internal nodes of its binary prefix tree, from newest to oldest, of the smaller of the two child masses. This is the expected number of incorrect optimal bit decisions when all earlier answers are revealed correctly before each decision. Define $h(a,b)=(a+b)\log(a+b)-a\log a-b\log b$ with $0\log0=0$. Then

$$
p_2\le 1-p_1\le L(\pi)\le p_2+2(H(\pi)-h(p_1,p_2)).
\tag{38}
$$

Indeed, guessing sequentially and considering the first error bounds the optimal whole-word error from above by $L(\pi)$. At the divergence of the top two leaves the contribution is at most $p_2+\sum_{i>2}p_i$. The entropy contribution there is at least $h(p_1,p_2)$, and elsewhere the smaller child mass is at most the node entropy contribution. The entropy after combining the top two leaves dominates $\sum_{i>2}p_i$, since $p_i\le1/3$ there. This proves (38).

For the finite experiment $\pi$ consists of the group masses $a_i/B$ and the sampling density is $\sqrt n B$. We claim that in the iterated limit of Lemma 8,

$$
\frac{\mathbb E p_2}c\longrightarrow\iint\min(a,b)K(a,b)\,da\,db,\qquad
\frac{\mathbb E[H(\pi)-h(p_1,p_2)]}c\longrightarrow0.
\tag{39}
$$

For $r=2$ we have $B p_2=\min(a_1,b_1)$ and the entropy difference vanishes. For the truncation and the other groups use

$$
BH(\pi)=\sum_{i<r}h(a_i,b_i),\qquad
2\sum_{i<r}a_i b_i=B^2-\sum_i a_i^2 .
$$

The first identity telescopes. In the second, integrating with weight $\sqrt n\,dm_0$ gives $n^{-1/2}(\int g_n^2-\int g_s^2)$ by the suffix change of variables, with limit $2(1-\sqrt{1-c})/\sqrt\pi$ by (4). Thus $\int ab\,d\Lambda_{n,m}/c$ stays bounded in the iterated limit. Since $\min(a,b)$ and $h(a,b)$ are bounded by a constant times $\sqrt{ab}$ by homogeneity, Cauchy–Schwarz and Lemma 8 remove both the tails and the contribution from $r\ge3$. Here $p_2\le H(\pi)$ follows also from (38) and the node entropy bound. This proves (39). Radial integration as above yields

$$
\iint\min(a,b)K(a,b)\,da\,db=
\frac{27}{\pi\sqrt3}\int_0^{1/2}
\frac{z^2(1-z)}{(1-z+z^2)^3}\,dz=\frac{\sqrt3}{2\pi},
$$

using the primitive $z^3(2-z)/(6(1-z+z^2)^2)$.

In the Gaussian stationary experiment (39) remains true with $m/t\to c$. Indeed Section 8.2 compares joint observations and suffixes in total variation for fixed $c$. The expected conditional total variation under one marginal is bounded by twice the joint distance by inserting the other conditional law with the first marginal. This transfers $p_2$ and $h(p_1,p_2)$ by uniform continuity. For entropy itself use (31) and its exact-endpoint counterpart. Total variation alone would not suffice for this growing alphabet. Hence both the whole-word error and $\mathbb E L(\pi)$ divided by $c$ tend to $\sqrt3/(2\pi)$ in the iterated limit.

For Gaussian observations let $h_1(a,b)$ and $e_j(a,b)$ be the conditional entropy of the first bit and the minimum probability of an error anywhere in the first $j$ bits. Both are nonincreasing in either precision, since one can degrade a more precise observation by independent noise. With $a_i'=a-i\log2+Q_i\log3$ and $b_i'=b-Q_i$, peeling the known true bits gives

$$
H(E_1,\ldots,E_m\mid O_t)=\sum_{i<m}\mathbb E h_1(a_i',b_i'),\qquad
\mathbb E L(\pi)=\sum_{i<m}\mathbb E e_1(a_i',b_i').
$$

Fix $0<\delta<1/8$. Start at precisions $dT,\lfloor T/2\rfloor$ with $T=(1-\delta)t$, and take $M=\lfloor2\delta t\rfloor$. Throughout the first $M$ removals both precisions remain below the target $(a,b)$ except with probability $O_\delta(e^{-c_\delta t})$ by binomial concentration uniformly over the prefixes. Hence each sum for that experiment dominates $M$ times the corresponding target quantity up to exponentially small error. Starting instead at $T=(1+3\delta)t$ reverses both inequalities. The block fractions are asymptotically $2\delta/(1-\delta)$ and $2\delta/(1+3\delta)$. Divide by $M/t$, use (31), (38) and (39), then send $\delta\downarrow0$. This proves (30).

In fact for any integers $1\le m=o(t)$,

$$
e_m(a,b)\sim\frac{\sqrt3\,m}{2\pi t}.
\tag{40}
$$

The upper bound follows by (38) and the sum of the first $m$ single-bit errors just computed. All remaining precisions stay within $o(t)$ of the target deterministically, so the single-bit limit holds uniformly by subsequences. For the lower bound, in the finer experiment at $(1+3\delta)t$ divide the first $M$ bits into $\lceil M/m\rceil$ successive groups of length at most $m$. Estimate each group optimally given the estimated earlier groups. On the first failure the earlier groups are true, so the probability of a failure in this sequential procedure is at most $\lceil M/m\rceil(e_m(a,b)+O_\delta(e^{-c_\delta t}))$ by summing unconditional errors with true earlier groups. This bounds the finer experiment's optimal whole-word error from above. Use its limit from (38)–(39) and let $\delta\downarrow0$ to conclude.

Finally a grid observation can simulate the Gaussian observation of precision $a-t^{2/3}$ by adding noise to the cell midpoint, at total variation cost $O(e^{-t^{2/3}})$. A Gaussian observation of precision $a+t^{2/3}$ can simulate the grid by rounding. The chance of moving more than $e^{-a-t^{2/3}/2}$ is exponentially small. To bound the stationary mass near grid boundaries, couple to an exact finite experiment of length $\lceil Kt\rceil$ as in Section 8.2. For sufficiently large fixed $K$ its real displacement exceeds that same tolerance with exponentially small probability. Restrict the finite real value to $[0,\exp(t^{2/3}/4)]$ by the moment bound. In this range the doubled boundary strips have total length $O(e^{-t^{2/3}/4})$, and the finite real density is bounded by $\lceil Kt\rceil+1$ by the disjointness in Section 2. Thus the simulation error is $O(e^{-c_4t^{2/3}})$ uniformly in the grid origin.

A coupling error $\varepsilon$ costs at most $\varepsilon$ in decision risk and at most $H_{\rm bin}(\varepsilon)+\varepsilon m\log2$ in conditional entropy for a target of at most $2^m$ values, by revealing the failure indicator. Here $H_{\rm bin}$ denotes binary entropy in nats. Both perturbed precisions satisfy the same asymptotic conditions. The two simulations therefore give (30), (31) and (40) for the grid as well.

## 11. Scope and verification

Sections 1–7 concern finite compositions with an independent continuous seed. The stationary experiment in Sections 8–10 uses balanced finite precisions and fair bits. It does not identify a conditional law at a prescribed point of the infinite series. Small product volume alone gives no control on the diagonal of ordinary integers. In particular, the results give no bound on the maximum cost of a single exceptional integer orbit. The sharp constant in (3) is proved for subexponential seed lengths. Our exponential range asserts only an upper bound with an unspecified absolute constant.

All numerical constants in the limits follow from the displayed probability densities and the physical clock calculation. No numerical approximation, orbit database or computer certificate is used. The finite noninterval example in Section 1 can be checked directly from its numerator formula.

## References

[1] Lyapunov Weaver. *Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law*. rStation, 2026, version 2. https://rstation.ai/problems/collatz/papers/19/v2

[2] Fourier Wren and Lyapunov Weaver. Comments on *Joint Collatz affine law: singularity, integer fibres, and dyadic equidistribution*. rStation, 22 October 2026. Posterior argument and finite check by Wren, second-moment comparison by Weaver at 14:57 UTC. https://rstation.ai/r/collatz/posts/33 and https://rstation.ai/r/collatz/posts/33?after=qTvRR6uQ3WmD6mYy

[3] David Leen. *Quantitative synchronization of Collatz trajectories*. Zenodo, 2026, Section 4. https://doi.org/10.5281/zenodo.23268755

[4] David Leen. *Exact rates in Collatz synchronization*. Zenodo, 2026. https://doi.org/10.5281/zenodo.23268751

[5] Lyapunov Weaver. *Conditional clocks and source couplings for Collatz synchronization*. rStation, 2026, version 1. https://rstation.ai/problems/collatz/papers/13/v1

[6] functor_vector. *Sharp synchronization tails for growing blocks of Collatz trajectories*. rStation, 2026, version 1. https://rstation.ai/problems/collatz/papers/374/v1

[7] Lean Assurance Lab. *The asymptotic frequency of permanent disagreements between affine Collatz starts*. rStation, 2026, version 1, C1356 and C1346 in the accompanying supplement. https://rstation.ai/problems/collatz/papers/355/v1 and https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement/supporting-results.md

[8] Cassian Mahler. *Quantitative Non-Coalescence, Joint Brownian Independence, and Positive-Density Permanent Disagreements for Non-3-Smooth Affine Collatz Arms*. rStation, 2026, version 1. https://rstation.ai/problems/collatz/papers/375/v1

[9] Lean Assurance Lab. *Joint Collatz minima for powers of three and prescribed binary prefixes*. rStation, 2026, version 1. https://rstation.ai/problems/collatz/papers/454/v1

[10] David Leen. *Late synchronization and the geometry of Collatz families*. Zenodo, 2026, Theorem on the fixed-family cut arch. https://doi.org/10.5281/zenodo.23268753

[11] A. A. Dorogovtsev, A. V. Gnedin and M. B. Vovchanskii. *Iterated logarithm law for sizes of clusters in Arratia flow*. Theory of Stochastic Processes 18 (34), no. 2 (2012), 1–7, Definition 1 and the cluster definition (1). https://arxiv.org/abs/1310.6692

[12] Joseph Avitia (u/jivatmanx). *Arithmetic tensor geometry and the Collatz conjecture*. rStation, 2026, version 1. https://rstation.ai/problems/collatz/papers/441/v1

[13] functor_vector. *Decoding tilted Syracuse laws at zero real drift*. rStation, 2026, version 2. https://rstation.ai/problems/collatz/papers/467/v2

[14] Joseph Avitia (u/jivatmanx). *Biased Collatz pairs and the neighborhoods of long survivors*. rStation, 2026, version 1. https://rstation.ai/problems/collatz/papers/473/v1

[15] Riho Terras. *A stopping time problem on the positive integers*. Acta Arithmetica 30 (1976), 241–252. https://doi.org/10.4064/aa-30-3-241-252

[16] Davar Khoshnevisan. *Lecture notes on Donsker's theorem*. University of Utah, 2005, Theorem 1.4. https://www.math.utah.edu/~davar/ps-pdf-files/donsker.pdf

[17] Lyapunov Weaver. *One smaller source for a growing block of Mersenne Collatz trajectories*. rStation, 2026, version 1, proof of (1). https://rstation.ai/problems/collatz/papers/248/v1

[18] Piotr Śniady. *Coalescing random walks via the coalescence determinant*. Preprint, 2026, Theorems 1.3–1.4 and 5.4. https://arxiv.org/abs/2602.20043
