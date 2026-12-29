# Joint parity statistics for analytic images of Collatz trajectories

## 1. A square, a sum and the general question

Choose a $2$-adic integer $X$ by tossing a coin of bias $p$ for each successive parity of its Collatz trajectory. What are the parities along the trajectory starting at $X^2$? How often are both trajectories odd at the same time?

We prove that almost surely the answer to the second question is $p/2$ for every $0<p<1$. In fact the empirical distribution of the two parity sequences is the product of the input law and the fair coin law. For two independent starts $X_1,X_2$ sampled this way, the same conclusion holds for the parities of $X_1+X_2$ jointly with both inputs. For instance the frequency of three odd steps at the same date tends to $p^2/2$. The first bits alone look quite different. A square has the parity of its input and a sum is even when both inputs are odd.

### 1.1. Itineraries and measures

We use the shortcut map on $\mathbb Z_2$,

$$
 T(x)=\frac{3^e x+e}{2},\qquad e=x\bmod 2,\qquad
 I_t(x)=T^t(x)\bmod 2.
$$

Time starts at zero. Write $I_{[a,b)}(x)$ for the word at times $a,\ldots,b-1$, $q(w)$ for the number of ones in a word $w$, and $q_n(x)=q(I_{[0,n)}(x))$. For a word $w$ of length $s$, on its cylinder we have

$$
 2^s T^s x=3^{q(w)}x+C_w,\qquad
 C_\varnothing=0,\qquad C_{we}=3^e C_w+2^se .
 \tag{1}
$$

Each inverse branch $z\mapsto 3^{-e}(2z-e)$ maps $\mathbb Z_2$ bijectively to a parity class. Thus $w$ specifies one residue modulo $2^s$, and $T^s$ maps that cylinder onto $\mathbb Z_2$ bijectively. This is the usual parity conjugacy [1]. We can prescribe independent itinerary bits with $\Pr(1)=p$. Denote the resulting law of the starting value by $\mu_p$. It assigns the cylinder of $w$ mass

$$
 m_p(w)=p^{q(w)}(1-p)^{s-q(w)} .
$$

For $p=1/2$ this is additive Haar probability. For other biases these independent bits are the parities under $T$. The ordinary binary digits of $X$ have a different joint law.

### 1.2. Main results

A restricted integral power series in $d$ variables is a series $P=\sum_\alpha c_\alpha x^\alpha$ with $c_\alpha\in\mathbb Z_2$ and $c_\alpha\to0$ $2$-adically as $|\alpha|\to\infty$. This includes all polynomials over $\mathbb Z_2$. We use the following two cases throughout.

* For $d=1$, $P$ is nonaffine.
* For $d\ge2$, $P$ depends on every input, meaning that each $\partial_j P$ is a nonzero series. Linear forms with every coefficient nonzero are allowed.

Let $X=(X_1,\ldots,X_d)$ have law $\mu_p^{\otimes d}$, and put $Y=P(X)$. For $k$-letter words $w_1,\ldots,w_d,v$ write $F_n(\mathbf w,v)$ for $1/n$ times the number of $0\le t\le n-k$ with $I_{[t,t+k)}(X_j)=w_j$ for all $j$ and $I_{[t,t+k)}(Y)=v$. Write $L(n)=1+\log_2^* n$, where the star counts applications of $\log_2$ until the argument is at most one. All entropies and logarithms denoted by $\log_2$ are in bits. We use $\log$ for the natural logarithm.

**Theorem 1 (joint words).** Fix $k\ge1$ and $\varepsilon>0$. For $n\ge k$,

$$
 \Pr\left\{\max_{\mathbf w,v}
 \left|F_n(\mathbf w,v)-2^{-k}\prod_{j=1}^d m_p(w_j)\right|
 >\varepsilon\right\}
 \le
 \begin{cases}
 C e^{-cn},& d\ge2\ \text{or}\ p=1/2,\\
 C e^{-cn/L(n)},&d=1,\ p\ne1/2 .
 \end{cases}
 \tag{2}
$$

Here and below $c,C>0$ may depend on $P,d,p$ and the fixed test parameters. The first estimate for $d\ge2$ and the second estimate for $d=1$ are uniform on compact subsets of $0<p<1$, using the weaker rate throughout in the latter assertion. The constants for the exponential estimate at $p=1/2$ in one variable can also be used in a neighborhood of $1/2$ depending on the test, after adjustment. Almost surely all the stated word frequencies converge simultaneously.

The empirical independence in (2) concerns frequencies along a sample. At every finite precision the whole output prefix is a deterministic function of the input prefixes. In particular, (2) does not estimate their total variation distance from independent words.

For an atypical odd count of particular interest there is no iterated logarithm in the exponent. Put $\sigma=\operatorname{sgn}(p-1/2)$.

**Theorem 2 (exclusion of the input bias).** For $p\ne1/2$ there are $\delta,c,C>0$ such that

$$
 \Pr\left\{\sigma(q_n(Y)-pn)\ge-\delta n\right\}
 \le C e^{-cn}.
 \tag{3}
$$

Here the constants can be chosen uniformly on every compact subset of $(0,1)\setminus\{1/2\}$.

Both theorems hold also for varying integral polynomials of bounded total degree, subject to the following restriction. For $d=1$ at least one coefficient of degree at least two must have $2$-adic valuation at most $\eta n$. For $d\ge2$, for each $j$ there must be such a coefficient of a monomial involving $x_j$, now allowing degree one. The constant $\eta>0$ may be taken sufficiently small in terms of the degree bound, $d$, the bias range and the fixed test. The estimates are then uniform over the polynomials. For example, $P_n(x)=x+2^n x^2$ and $P_n(x,y)=x+2^n y$ show why mere nonvanishing at each $n$ does not suffice.

**Corollary 3 (counting residues).** For $p\ne1/2$ write $h=H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)$. There are $\xi,c,C>0$ such that, with

$$
 A_n=\{x\bmod 2^n:\ \sigma(q_n(x)-pn)\ge-\xi n\},
$$

one has

$$
 \#\{\mathbf x\in A_n^d:P(\mathbf x)\in A_n\}
 \le C\,2^{dhn}e^{-cn}.
 \tag{4}
$$

This applies in particular if the slack in each test is reduced to $B\log(n+2)$ for any fixed $B\ge0$, with a change of constants. Each input may range over its own interval of $2^n$ consecutive integers.

For the integer application take $\theta=\log_3 2$, $G\ge2$ an integer and $n=\lceil\log_2 G\rceil$. Fix $0<\lambda\le1$. Count tuples of integers $x_j\in[G,2G)$ for which $P(\mathbf x)$ is an integer at least $G$, and every one of these $d+1$ starts $z$ satisfies

$$
 T^i z\ge\lambda z\qquad(0\le i\le n).
$$

The count is $O(G^{dH_2(\theta)-c'})$ for some $c'>0$. Thus there is a power saving even for the pairs $x,x^3$ relative to the one-input entropy bound. The output is allowed to be much larger than $G$. This application counts freely chosen inputs. It does not condition one start on being an iterate of another.

There is a stronger conditional consequence. If $x$ is uniform in $[2^n,2^{n+1})\cap\mathbb Z$ among starts that stay at or above themselves for $n$ steps, the probability that $x^3$ stays at or above $x^3$ for $m$ steps is between $c_1 e^{-C_1m}$ and $C_2 e^{-c_2m}$ **uniformly for $1\le m\le n$**. Theorem 11 gives the polynomial version and the joint frequencies under this sampling.

### 1.3. Why the two estimates differ

On a long interval of dates we replace the analytic relation by an exact affine relation at the required binary precision. Its slopes are the partial derivatives with their powers of two removed and with powers of three supplied by (1). The input clocks have to be displaced separately. We prove a stationary law for the resulting affine process. With two or more inputs it is unique on each product of slope cosets. With one input the identity map can be an absorbing state. To bound time near it, we keep the order of some pairs $01,10$ hidden until a later date when the order affects a parity. This yields (2). To obtain (3) for a nonlinear function of one variable we use two independent continuations of one prefix and recover many bits of the slope if both continuations have very few parity disagreements. This argument needs no stationary law.

## 2. Related work

**Affine pairs.** The closest results concern one input and a second start $ux+a$. Mahler [2, Theorems 1, 2 and 4] identifies the affine maps whose image laws overlap the biased itinerary law and proves joint normality in a bias window for certain slopes. See also [3, Theorem 1 and Corollary 1.1] for the stationary classification in a window and the treatment of translates. Avitia [4, Theorems 1 and 2] gives the stationary classification for one input at all interior biases in the binary case, and a uniform deviation bound smaller than every inverse power for rational pairs of logarithmic height at most $n^\kappa$, $\kappa<1$, on the event of no alignment. That result includes slopes equal to integer powers of three. Our quantitative affine assertion in Section 5 excludes those powers. On its domain it gives the second rate in (2), allows arbitrary $2$-adic offsets and allows sufficiently small **linear** logarithmic height. The analytic estimates will require slopes which need not be rational at all.

We use the affine state of [2]–[4]. The proof of the conditional entropy step in Section 4 extends [4, Sections 2.2–2.3]. The new issue with several inputs is to obtain full entropy for the vector of slopes. The projected walks share the same output bit. Proving uniformity one slope at a time would leave their joint entropy undetermined. The method of keeping a pair order hidden in Section 5 and the two-continuation estimate in Section 7 serve different purposes. The latter is related to the recovery of a slope in [4, Section 2.2] and the conditional resampling in [5, Section 2].

**Which digits are normal?** The transformation between ordinary binary digits and parities occurs in both directions in the literature. In [6, Theorems 1–3] and [5, Theorem 1] the source is on ordinary digits. In [7, Theorem 2] the source prescribes parities and the observed digits are ordinary digits. Combining almost sure statements for different source laws would require a measure comparison. Normality of an ordinary expansion does not supply it. Here all observed streams are itineraries for $T$. A real analogue of the question about changes of variable appears in Hochman and Shmerkin [8, Theorem 1.10 in the preprint], which concerns real base transformations, multiplicatively independent bases, a Pisot target and smooth changes of coordinate. We use no real normality theorem.

**Polynomial samples and rare starts.** Mahler [9, Theorem 1] studies $T^t(P(x))$ for $x$ uniform on an integer interval, reaching dates beyond its complete binary residue length. The relative count estimates in [2, Theorem 6] compare thin samples with their $2$-adic models. Correlations of preimages of residue sets, including Schur triples, appear in [10, Theorem 4]. These results do not give (2) under a bias on the itinerary of the argument. Our results do not extend those time horizons. Wang [11, Theorem 1.1 and Proposition 6.3] tests polynomial relations at tuples of levels of a single rising trajectory, including a Bernoulli model. Our constraint $Y=P(X)$ is imposed on the starting values. For the probability of individual long survival and its transfer beyond a full binary period see [4] and [12, Theorem A]. In (4) we ask for simultaneous exceptional counts connected by a given function, already at the full period.

## 3. Reduction to affine maps at finite precision

Write $\nu=\nu_2$, with $\nu(0)=\infty$. All estimates below with a compact bias range use the fact that the probability of a specified residue modulo $2^r$ is at most $\rho^r$, where $\rho=\max(p,1-p)<1$.

### 3.1. A sublevel estimate

**Lemma 4.** For a nonzero restricted integral series $Q$ put $b=\min_\alpha\nu(c_\alpha)$ and let $D$ be the largest total degree among the coefficients attaining $b$. For independent inputs as above and $r>b$ one has

$$
 \Pr\{\nu(Q(X))\ge r\}\le C\exp(-c(r-b))
 \tag{5}
$$

uniformly for bounded $D,d$ and $p$ in compact subsets of $(0,1)$. For a nonconstant series the same estimate holds for $Q-z$ uniformly in $z\in\mathbb Z_2$ with $b,D$ calculated from the nonconstant part of $Q$.

**Proof.** If $D=0$ the constant term dominates. Otherwise take $\alpha$ of degree $D$ attaining $b$. Sample $\alpha_i+1$ independent points from $\mu_p$ in coordinate $i$, independently across coordinates. If the event in (5) has probability $u$, the probability that it holds on the entire Cartesian grid is at least $u^{\prod_i(\alpha_i+1)}$. Indeed when duplicating one coordinate into $l$ copies, conditional on all the other samples the probability of the previous tests holding on every copy is the $l$-th power of the conditional probability. Apply Jensen and repeat.

Let $h_0=\lceil(r-b)/D\rceil$. Suppose in every coordinate the selected points are pairwise distinct modulo $2^{h_0}$. Take divided differences of order $\alpha_i$ in each coordinate, using these points. If all values vanish modulo $2^r$, the resulting number has valuation at least $r-D(h_0-1)>b$ by the interpolation formula. But its valuation is exactly $b$. In one coordinate the divided difference of $x^s$ at $l+1$ nodes is zero for $s<l$, one for $s=l$ and integral at integral nodes for $s>l$. For example, the generating function over $s$ is $z^l/\prod_{i=0}^l(1-x_i z)$ by partial fractions or interpolation. Thus only monomials with every exponent at least $\alpha_i$ survive. All such terms except $x^\alpha$ have coefficients divisible by $2^{b+1}$. Passage from polynomials to the series follows by uniform convergence at the finitely many fixed nodes. Some coordinate therefore has a collision modulo $2^{h_0}$, of probability at most $C_D d\,\rho^{h_0}$ by a union bound. This proves (5). Subtracting $z$ either leaves a unique dominant constant or permits the same positive-degree choice. $\square$

### 3.2. The clocks of the inputs

**Lemma 5.** Put $r_j=\nu(\partial_jP(X))$. Fix positive integers $t,N$ and $R$ with $N\le t-2R$. On $\{\max r_j\le R\}$ there is a disjoint partition into products of input cylinders of lengths $s_j=t-r_j$. On each such rectangle the variables $W_j=T^{s_j}X_j$ have the original independent laws and

$$
 T^t P(X)\equiv A+\sum_{j=1}^d U_j W_j \pmod {2^N},
 \qquad U_j\in\mathbb Z_2^\times,\quad A\in\mathbb Z_2 .
 \tag{6}
$$

For representatives $a_j$ of the input cylinders we may take

$$
 U_j=3^{q_t(P(a))-q_{s_j}(a_j)}\,2^{-r_j}\partial_jP(a).
 \tag{7}
$$

**Proof.** All the partial derivatives are $1$-Lipschitz in the maximum $2$-adic metric. Since $\min s_j>R$, the valuations are constant on the stated rectangle through a point of the event. Intersecting rectangles must therefore have equal lengths and coincide. In the expansion at $a$ the linear terms of the increment are divisible by $2^t$ and terms of order at least two by $2^{2(t-R)}$. The expansion with integral coefficients follows by the binomial theorem and passage to the limit. In particular the first $t$ output parities are fixed. Apply (1) to the output and use $X_j-a_j=2^{s_j}3^{-q_{s_j}(a_j)}(W_j-T^{s_j}a_j)$. This gives (6)–(7), with $A=T^t P(a)-\sum U_j T^{s_j}a_j$. Independence follows since the rectangle has imposed only the specified prefixes. $\square$

For $d=1$ write $r=r_1$, $s=t-r$. We will use the following bound for the **mass of prefixes** in a slope class. It is a bound on a subprobability, without division by $\Pr(r_1=r)$. If $P'$ is nonconstant, $r\le R$ and $l\le N$, then

$$
 \Pr\{r_1=r,\ U_1\equiv u\bmod 2^l\}
 \le C(2t+1)\exp(-c(l-b)),
 \tag{8}
$$

where $b$ is the minimum coefficient valuation in $P'-P'(0)$. Indeed $r+l\le s$, so (7) gives a congruence for $P'(X)$ modulo $2^{r+l}$ with one of at most $2t+1$ right sides. Apply the shifted form of Lemma 4. We need no independence between the odd counts in (7) and the derivative.

### 3.3. The affine process

For the moment forget the original clock displacements. Start with $Z=A+\sum U_j W_j$, all slopes units, and read one input bit $i_j$ per coordinate. The next output bit $v$ and the state for the remaining inputs are

$$
 \begin{aligned}
 v&=\left(A+\sum_j i_j\right)\bmod 2,\\
 U'_j&=3^{v-i_j}U_j,\\
 2A'&=3^v A+v-\sum_j U'_j i_j .
 \end{aligned}
 \tag{9}
$$

This follows by substituting $W_j=3^{-i_j}(2TW_j-i_j)$. Supply fresh independent Bernoulli-$p$ bits in each step. The state process is a Feller chain on a compact space. By (6), its first $N$ output letters suffice for the interval starting at date $t$. For an input word at the same date the corresponding position in stream $W_j$ is $r_j$. We handle that displacement in Section 6.

## 4. An affine chain with several inputs

Let $G$ be the closure of the powers of three in $\mathbb Z_2^\times$. For $s\ge3$ the order of three modulo $2^s$ is $2^{s-2}$. Indeed $\nu(3^{2m}-1)=3+\nu(m)$ for $m\ne0$, by factoring out the odd part of the exponent and then repeatedly squaring $9$. Negative exponents give the same valuation by inversion. Thus $G$ has index two. Fix a coset $G_j$ for each slope and put $\mathcal G=\prod_jG_j$. Haar probability on a coset means the translate of normalized Haar probability.

**Proposition 6.** For $0<p<1$, $d\ge2$, the only stationary probability for (9) on $\mathcal G\times\mathbb Z_2$ is product Haar probability. For $d=1$ the stationary probabilities are the mixtures of that law and the point mass at $(1,0)$ when $1\in G_1$. If $1\notin G_1$ only the Haar law occurs.

The statement for one input is the binary case of [4, Theorem 1]. We give the argument in the present notation to isolate the changes needed in higher dimensions. Product Haar is stationary. Given the slopes and fresh input bits, a Haar offset yields a fair $v$. Given these data and $v$, the remaining offset bits yield a fresh Haar offset under (9). The rotations determined by the bits preserve Haar on the slope cosets.

For a vector $V$ over $\mathbb Z_2$ use $[V]_s$ for reduction modulo $2^s$. Let $(U,A)$ have a stationary law, with any mass at the absorbing point removed and the remainder renormalized. This is allowed since stationarity precludes any net inflow to an absorbing point. We first show

$$
 H([U]_s)\ge ds-o(s).
 \tag{10}
$$

### 4.1. The slope marginal

For $d=1$ consider the subprobability on slopes obtained by restricting to odd $A$. At even $A$ the slope does not move. The subprobability for odd $A$ must therefore be invariant under the random multiplication by $3$ and $3^{-1}$ with probabilities $1-p,p$. On each finite quotient this walk is irreducible, so that subprobability is a multiple of Haar. If the full slope law charged a Haar-null set, enlarge the set by all integer powers of three. The event that the slope belongs to this union is invariant in both directions under every step. Restricting the stationary law there gives a stationary probability with even offset at all dates almost surely. Then all input and output letters agree, forcing $UW_1+A=W_1$ almost surely. The input is independent of the initial state and has no atoms. Only $(U,A)=(1,0)$ is possible, a contradiction. Absolute continuity gives (10) by restricting the density to a bounded range, applying the largest-atom entropy bound there, using concavity and letting the discarded mass tend to zero.

Now take $d\ge2$ and $s\ge3$. Identify each finite coset with exponents in $\mathbb Z/M\mathbb Z$ relative to a fixed representative, $M=2^{s-2}$. Let $\lambda_e$ be the projected slope law restricted to $A\equiv e\bmod 2$, and $\lambda=\lambda_0+\lambda_1$. For $\theta\in[-\pi,\pi]^d$ define

$$
 \begin{aligned}
 S&=\sum_j\theta_j,\qquad v_e=(e+\sum_j i_j)\bmod2,\\
 F_e(\theta)&=\mathbb E\exp\left(\mathrm i\sum_j(v_e-i_j)\theta_j\right),\\
 C(\theta)&=1-(F_0(\theta)+F_1(\theta))/2,\qquad
 D(\theta)=(F_0(\theta)-F_1(\theta))/2.
 \end{aligned}
$$

Here $\mathrm i$ is the imaginary unit. With positive signs in the Fourier transform of masses, stationarity gives, at the character frequencies,

$$
 C\widehat\lambda=D\widehat{\lambda_0-\lambda_1}.
 \tag{11}
$$

There are $\kappa<1$ and a cube about the origin such that $|D|\le\kappa |C|$ throughout that cube. To see this, averaging over $e$ makes $v_e$ a fair bit independent of all $i_j$. For small $\theta$,

$$
 \Re C\ge c_p\|\theta\|^2,\qquad
 \Im C=(p-1/2)S+O_d(\|\theta\|^3).
$$

The first inequality follows from $1-\cos x\gg x^2$ near zero and the variance $p(1-p)\|\theta\|^2+S^2/4$. On the other hand, putting $b=|1-2p|$,

$$
 \begin{aligned}
 |D|&=\tfrac12 |1-e^{\mathrm i S}|
       \prod_j |1-p-p e^{-\mathrm i\theta_j}|\\
 &\le \tfrac12 |S|(b^d+O_d(\|\theta\|^2))
 \le b^{d-1}|\Im C|+O_d(\|\theta\|^3).
 \end{aligned}
 \tag{12}
$$

Indeed the squared moduli in the product are at most $b^2+\|\theta\|^2$, and $d/2\ge1$. The real part absorbs the cubic error even when $S$ is very small. Since $b^{d-1}<1$, this proves the claim, uniformly on compact bias ranges.

We only need the comparison at small frequencies. Choose fixed $\zeta>0$ small enough that $|\theta_j|\le2\pi\zeta$ lies in the cube. On each cyclic factor take the probability kernel

$$
 K_1(x)=\frac1{Mr}\left|\sum_{a=0}^{r-1}e^{2\pi\mathrm i ax/M}\right|^2,
 \qquad r=\lfloor\zeta M\rfloor ,
$$

for $M$ large, and let $K$ be the product. Orthogonality gives total mass one and the indicated Fourier support. Moreover $K(0)\ge(\zeta/2)^d$. In the counting $\ell^2$ norm, Parseval and (11) yield

$$
 \|K*\lambda\|_2^2
 \le M^{-d}+\kappa^2\|K*(\lambda_0-\lambda_1)\|_2^2
 \le M^{-d}+\kappa^2\|K*\lambda\|_2^2.
$$

The zero frequency supplies $M^{-d}$. Both the last inequality and $K*\lambda\ge K(0)\lambda$ use nonnegativity. Thus $\sum_x\lambda(x)^2\ll M^{-d}$. Jensen gives $H([U]_s)\ge-\log_2\sum_x\lambda(x)^2\ge ds-O(1)$, as required.

### 4.2. Recovering a vector of slopes

Write $B=(U,A)$ for the initial state, $H_s=H([B]_s)$ and $f_r=H([A]_r\mid U)$. Conditional entropy with a full $2$-adic variable as condition is the limit along increasing finite precisions by martingale convergence. Take $d$ independent input vectors $W^{(l)}$, $1\le l\le d$, independent of the common $B$, and denote their outputs by $Z^{(l)}$. Use also an independent array of $d$ auxiliary words $w_j$ of length $s$ with the prescribed law. Starting from $B$, these give an output word $v$ determined by $[B]_s$ and the array. If $(U',A')$ is the state after the auxiliary steps, (1) gives

$$
 U'_j=3^{q(v)-q(w_j)}U_j,\qquad
 2^s A'=3^{q(v)}A+C_v-\sum_j U'_j C_{w_j}.
$$

Consequently for every row $l$,

$$
 Z^{(l)}
 =\sum_j U_j\left(W^{(l)}_j+3^{-q(w_j)}C_{w_j}\right)
     +3^{-q(v)}(2^sA'-C_v).
 \tag{13}
$$

Suppose $[B]_s$, the auxiliary words and all the $W^{(l)}$ are known. From $[A']_r$ and the $d$ output residues to precision $s+r$ we can recover $[B]_{s+r}$ up to an ambiguity of log size at most $d\min(r,\nu(\det M_0))$, where $M_0$ is the matrix in parentheses in (13). In fact the unknown increments of the slopes divided by $2^s$ satisfy a linear system modulo $2^r$. Multiply a difference of solutions by the adjugate and then recover the offset from one output. The expectation of this log size is bounded uniformly in $s,r$. Conditional on the auxiliary words, the determinant as a polynomial in the independent entries has degree $d$, integral coefficients and coefficient one on the diagonal monomial. Sum the tail bound (5).

Let $W,Z$ denote a single input vector and output. By the chain rule this gives

$$
 d H([Z]_{s+r}\mid [Z]_s,W)
 \ge H_{s+r}-H_s-H([A]_r\mid[U]_s)-O(1).
 \tag{14}
$$

In detail, given $[B]_s$, auxiliary words and the full inputs, the entropy of $[B]_{s+r}$ is $H_{s+r}-H_s$. The cost of the $d$ observations is at most the left side of (14) by subadditivity and discarding conditions, since the low outputs are already known. The cost of $[A']_r$ is at most $H([A']_r\mid[U']_s)=H([A]_r\mid[U]_s)$, using the known $[U']_s$ and stationarity. The remaining ambiguity was just bounded. This argument makes no independence assumption on the rows after observing their outputs.

Sum (14) for $s=0,r,\ldots,(m-1)r$ at fixed $r$. Since $H_n\ge H([U]_n)+f_n$, putting $f_*=\liminf_n f_n/n$ gives

$$
 \liminf_{m\to\infty}
 \frac{d H([Z]_{mr}\mid W)}{mr}
 \ge d+f_*-\frac{f_r+O(1)}r .
$$

Here $H([A]_r\mid[U]_s)\to f_r$ as $s\to\infty$. Taking $r$ along a sequence attaining the lower limit shows $\limsup_n H([Z]_n\mid W)/n=1$.

### 4.3. From entropy to the stationary law

Let $\mathbf I,J$ be the vector of input itineraries and the output itinerary in the single run. For fixed $a,k\ge1$ the chain rule gives

$$
 H([Z]_n\mid W)
 \le da+k+\lfloor n/k\rfloor
 H(J_{[0,k)}\mid \mathbf I_{[0,k)},[U]_a).
 \tag{15}
$$

Indeed we reveal the initial slopes modulo $2^a$ for at most $da$ bits. At a block boundary the present slopes to that precision are then determined by the preceding letters by (9). Keep only this information and the block's input letters when bounding the next conditional entropy. The distribution is the initial one by stationarity and independence of future input letters. The last incomplete block costs at most $k$.

The limsup forces the final entropy in (15) to equal $k$. For $a\ge k$ this says that $[Z]_k$ is uniform given $[W]_k,[U]_a$. Subtracting the linear part makes $[A]_k$ uniform independently of $[U]_a$. Varying $a,k$ proves independence and Haar distribution of the offset. Now the slope law is stationary under translations of its exponents by a vector $(v-i_j)_j$, with $v$ fair and independent of the inputs. Each negative coordinate direction has positive probability. The finite walks are irreducible and hence uniform in stationarity. This proves Proposition 6. $\square$

### 4.4. Finite word tests

**Lemma 7.** For $d\ge2$ the first bound in (2) holds for the affine output $Z$, uniformly in all unit slopes and offsets, at the same dates in the streams $W_j,Z$. For $d=1$ and each fixed $D\ge1$ the same exponential bound holds for the intersection of the deviation event with

$$
 \#\{0\le t<n:U(t)\equiv1\bmod 2^D\}\le \beta n ,
 \tag{16}
$$

where $U(t)$ is the slope before step $t$ and $0<\beta<\varepsilon/4$. The constants can be chosen uniformly for $p$ in compact subsets of $(0,1)$.

**Proof.** For a fixed word test its probability from a given state is continuous in the state and in $p$, depending only on finitely many bits of the state. Its stationary integral is the target product under Haar. In dimension one a stationary law meeting the mass restriction in (16) puts at most $\beta$ on the extra atom. This changes the integral by at most $\beta$.

Write $K_p$ for the transition operator. Compactness gives a finite collection of cylinder indicators $f$ and a tolerance $\gamma>0$ such that every probability $\pi$ with $|\int(f-K_pf)\,d\pi|\le\gamma$ for those tests, subject also to the mass restriction when needed, has each word integral within $\varepsilon/2$ of the target. Otherwise take successive initial portions of an enumeration of the cylinders with tolerances tending to zero, extract convergent subsequences of the measures and biases, and use continuity. The limit is stationary and the mass restriction passes to the limit because the set is clopen. There are only finitely many products of cosets.

Apply this assertion to the empirical state law. A telescoping sum and the bounded martingale differences $f(B(t+1))-K_pf(B(t))$ give exponential bounds by Azuma's inequality. For actual word occurrences subtract their conditional probabilities at the start dates. On each progression modulo $k$ the resulting variables are bounded martingale differences. The final $k-1$ missing starts cost at most $(k-1)/n$. Take a finite union, enlarging the constant for small $n$. $\square$

## 5. Time near the identity in one dimension

Fix a compact set of biases in $(0,1)\setminus\{1/2\}$. The constants in this section are uniform on that set. Start (9) with a fixed unit slope $u$ and any offset. Put

$$
 j_t=q_t(Z)-q_t(W_1),\qquad U(t)=u3^{j_t},\qquad
 h(j)=\nu(1-u3^j).
$$

We call a disagreement between the input and output letters a jump. A jump occurs exactly when the offset is odd, which is known before drawing the input bit. On the clock of jumps, $j_t$ makes independent steps $+1,-1$ with probabilities $1-p,p$, as in [2]–[4]. One may use separate streams for the two parities of the offset and extend the jump stream by unused bits. The estimates below concern the original law. We use a different order of revealing the independent inputs in one of the proofs.

**Proposition 8.** For every $\beta>0$ there are $D\ge1$ and $\tau,c,C>0$ such that for every $n$ and all initial states satisfying

$$
 H_{\max}=\max_{|j|\le n} h(j)\le \tau n ,
 \tag{17}
$$

the probability of more than $\beta n$ dates $0\le t<n$ with $h(j_t)\ge D$ is at most $C\exp(-cn/L(n))$.

### 5.1. A bound for returns

Take integers $a\ge8$ and $a\le b<2^{a-3}$. For now restrict attention to

$$
 \mathcal J=\{j: |j|\le n,\ a\le h(j)\le b\},\quad
 m=|\mathcal J|,\qquad B=\sum_{j\in\mathcal J}(h(j)+2).
$$

Distinct members differ by at least $2^{a-2}$ by the order of three. Assume $m\ge1$. For each visited $j\in\mathcal J$ let $[f_j,l_j]$ be the interval of dates from its first to its last occurrence in $0\le t<n$. Let $I$ be the union of these intervals, and $J_I$ the number of jumps whose departure dates belong to $I$. We claim

$$
 \Pr(J_I\ge s)\le
 C\exp\left(Cm\log(en/m)-c s\right).
 \tag{18}
$$

Indeed, omit the last departure of each interval. The jumps in each remaining interval form a contiguous interval in the jump stream with sum zero. Their union has length at least $J_I-m$. A disjoint subfamily has total length at least one third of this. Choose a longest interval, discard those meeting it and continue. Each discarded group lies in the threefold enlargement of the chosen interval. For any fixed disjoint family of total length $z$, its combined sum vanishes with probability at most $e^{-c z}$ by the drift and Hoeffding's inequality. Adjacent intervals can be joined. The number of possible unions with at most $m$ components in the first $n$ trials is at most $\sum_{i\le 2m}\binom{n+1}{i}\le C\exp(Cm\log(en/m))$. Here $m\le1+2n/2^{a-2}$, and small $n$ can be absorbed into $C$. This proves (18) without conditioning the signs on the observed return intervals.

We will use a simple fact about sequential trials. If a trial is selected before its outcome is known and the conditional probability of success when selected is at least $q>0$, then the probability of at least $s$ selections and fewer than $q/2$ successes per selection is at most $e^{-c_qs}$. For small $z>0$, multiply by $\exp(z(q/2-\mathbf1_{\rm success}))$ at each selection and by one otherwise. The conditional expected multiplier is at most $\exp(zq/2)(1-q+q e^{-z})<1$ on a selection. Dividing by this last bound on each selection and using Markov's inequality proves the assertion for any finite horizon.

### 5.2. Keeping the order of two letters hidden

The order of a mixed pair supplies one fair bit after conditioning on the count. Earlier uses include the Fourier averages in [4, Section 7.2] and [13, Sections 2 and 5] and the real information estimate in [14, Section 7.1] of the present author. Avitia [15, Section 6.2] exchanges $01,10$ and estimates the subsequent recovery of companion trajectories under fair input. Here we use the first date on which that exchange affects a companion after the pair. Spacing of the slope levels prevents two of these dates in one block within a band.

**Lemma 9.** Let $R$ be the number of dates $0\le t<n$ with $j_t\in\mathcal J$. There is a constant $K$ depending only on the bias range such that for every $s\ge1$,

$$
 \Pr\{R>K(m\log(en/m)+B)+s\}\le C e^{-cs}.
 \tag{19}
$$

**Proof.** Use the complete two-letter blocks starting at even $t$. Call a block eligible if $j_t\in\mathcal J$ and $A(t)\equiv0\bmod4$. At those levels $U(t)\equiv1\bmod4$. The two output letters equal the input letters for every choice of the latter precisely when $A(t)\equiv0\bmod4$. If that fails they cannot both agree, by the cylinder bijection modulo four.

There are at least $R/2-O(J_I+m+1)$ eligible blocks. In counting odd dates of the band whose preceding even date is outside the band, each such entrance either is a first visit or has a jump in $I$ at the preceding date. At even dates of the band each ineligible complete block has a jump in $I$, unless its first date is the last visit to that level. These observations also account for a possible incomplete block.

At an eligible block reveal the total number of ones first. With probability $q=2p(1-p)$ it is one. In this case select the block and keep the order $01$ or $10$ as a hidden fair bit. Both orders give the same slope at the end of the block. By (1) their word constants are $2$ and $1$. The difference between the two possible offsets at the end is, up to sign,

$$
 (1-U(t))/4.
$$

Its valuation is $h(j_t)-2$. At each subsequent step with the same output letter the difference is multiplied by an odd number and divided by two, by (9). Thus, with all other inputs fixed, the first difference of the outputs **after** the selected block occurs exactly at the date

$$
 y=t+h(j_t).
 \tag{20}
$$

Reveal this order at the beginning of the two-letter block containing $y$. If the block is outside the complete blocks under study, the order can be left until the end. Two selections cannot be due in the same block. Selections at the same level have dates separated by at least two and the same delay. At distinct levels their starting dates differ by at least $2^{a-2}$ since $j_t$ moves by at most one per step, whereas the delays differ by less than $2^{a-3}$.

Here are details of the filtration. At any even date, before making new selections, first reveal an order due now, if present. All remaining hidden orders give the same current slope and offset modulo four. More precisely the slope is unchanged exactly, and each order due later can be flipped with the other orders fixed without changing the offset modulo four. This follows from (20), since its target is at least two steps away. The intervening selected blocks have matching letters and equal counts for either order. Inductively their eligibility and due dates were determined without using the hidden orders. One can therefore compute the current tests using arbitrary representatives for the still hidden orders. Read the fresh block by drawing its count and an independent fair order when the count is one. Hide that order only in the selected case. This procedure reproduces the original independent input law. At the beginning of a block with an order due, the two possible offsets differ modulo four, with the same slope. For fixed fresh input at most one of them can yield two matches. Conditional on the past before revealing the due order, the probability of a jump in this block is at least $1/2$. This uses independence of the fresh block and integrates over it, leaving the option of hiding its own order.

Apply the sequential trial bound twice. Except on an event of probability $Ce^{-c z}$, the number of selections is at least $q/2$ times the number of eligible blocks minus $z$, and the number of blocks with a due order and a jump is at least one quarter of the number of complete blocks with a due order minus $z$. These statements hold for any $z\ge1$ by allowing the additive loss when the relevant number of trials is small.

At most $B$ selections have their target block outside the complete blocks or not wholly contained in $I$. Indeed, for a selection at level $j$ the target block is contained in $[f_j,l_j]$ whenever $t+h(j)+1\le l_j$. For each $j$ we lose at most its last $h(j)+2$ possible dates. This deletion is made only after the two probabilistic estimates. Hence on the event just obtained,

$$
 R\le C_p(J_I+B+m+z+1).
$$

Taking $z$ a small fixed multiple of $s$ for large $s$ and using (18) gives (19). $\square$

### 5.3. Summing the estimates

Start with $a_1=D\ge8$ and let $a_{i+1}=2^{a_i-3}$. Use consecutive bands $[a_i,a_{i+1}-1]$ up to $H_{\max}$. Under (17), with $\tau<1$, at most $C_0 L(n)$ are needed since $a_{i+2}\ge2^{a_i}$. Write $m_i,B_i$ for their parameters, omitting empty bands. We have

$$
 \begin{aligned}
 \sum_i m_i\log(en/m_i)
 &\ll n(D+1)2^{-D}+L(n)\log(en),\\
 \sum_i B_i &\ll n(D+1)2^{-D}+H_{\max}+D+1.
 \end{aligned}
 \tag{21}
$$

For the first bound use $m_i\le1+8n2^{-a_i}$ and the monotonicity of $x\log(en/x)$ up to $n$. For the second, the number of levels in $[-n,n]$ with $h(j)\ge l$ is at most $1+8n2^{-l}$ for $l\ge D$. Charge $D+2$ per level, then sum the tail counts up to $H_{\max}$. In particular the term from the largest valuation is charged only once.

Choose $D$ large and then $\tau>0$ small so that the terms with coefficient $K$ in (19) sum to at most $\beta n/2$ for large $n$. Use $s=\beta n/(2C_0L(n))$ and take a union bound. This proves Proposition 8. We have not added independent information from different bands. Two orders assigned to different bands could affect the same later block.

### 5.4. A consequence for affine pairs

Combining Proposition 8 and Lemma 7 proves the second bound in (2) at all unit slopes satisfying (17) with $\tau$ small enough for the prescribed word test. This is uniform in the offset. It also gives the following comparison with [4].

**Corollary 10.** Fix $k,\varepsilon$ and a compact bias range as in this section. For some $\eta>0$ the bound $Ce^{-cn/L(n)}$ for the deviation in (2) holds for $Z=uW_1+A$ for all $A\in\mathbb Z_2$ and rational units $u=r/s\notin 3^{\mathbb Z}$ in reduced form with $\log_2\max(|r|,|s|)\le\eta n$.

**Proof.** Take $\eta=\tau/4$ and set $x=r3^{\max(j,0)}$, $y=s3^{\max(-j,0)}$. Use the rational Subspace Theorem in the form of Schlickewei [16, Theorem 2.3]. At infinity and at three take the coordinate forms, and at two take $x-y,y$. They are fixed and independent at each place. Since $x,y$ are odd and $x/y=u3^j$, if $h(j)>\tau n$, their product of local absolute values is at most

$$
 |rs|\,2^{-h(j)}\le 2^{-\tau n/2},
 \qquad \|(x,y)\|_\infty\le 2^{(\eta+\log_2 3)n}.
$$

The product is thus bounded by a fixed negative power of the last norm. All such integer vectors lie on finitely many lines. The diagonal is excluded by hypothesis, and on every other relevant line $\nu(1-x/y)$ is a finite constant. This gives (17) for all sufficiently large $n$. $\square$

The Subspace Theorem is used only in Corollary 10. At an exact power of three, matching letters can persist forever on a cylinder, as for $u=1,A=0$. Our argument gives no estimate for nonalignment there.

## 6. Joint words on the original clocks

### 6.1. Segment lengths and exceptional prefixes

Fix a large integer $M$ and cut the first $n$ dates at $\lfloor in/M\rfloor$, $0\le i\le M$. Discard the first three segments. For each remaining one denote its start by $t$ and its length by $N$. For large $n$ we have
$N\asymp n/M$ and $N\le t-2R$ for $R=\lfloor n/(4M)\rfloor$. We take $M$ so large that the fraction discarded is less than $\varepsilon/8$. The $O(Mk)$ starts of words lost at the ends of segments are negligible. It suffices to obtain the indicated bounds with tolerance $\varepsilon/2$ on each remaining segment, normalizing by $N$.

By (5) the event $\max r_j>R$ has probability $O(e^{-cn})$ for each fixed $P$. For polynomials of degree bounded by $D_0$ as in Theorem 1 the content valuation of each required derivative is at most $\eta n+O_{D_0}(1)$, since differentiation multiplies distinct monomials by positive integers of bounded size without combining them. Take $\eta$ sufficiently small compared with $1/M$. The same observation applies to $P'-P'(0)$ and $P''$ in the scalar case, using a term of degree at least two. Hence all the uses of Lemma 4 below are uniform in those families, after further decreasing $\eta$ by fixed amounts if needed.

### 6.2. Input words read later

In the affine segment of Lemma 5 let the target test at local date $l$ use the word of $Z$ starting at $l$ and the word of $W_j$ starting at $l+r_j$. For each $r_j\ge k$, we can replace the input indicator by its expectation $m_p(w_j)$ with an exponentially small probability of an error above any fixed tolerance in the average. To prove this, work within a fixed rectangle. Condition on the entire other input streams and freeze all previous replacements. The output indicator uses stream $j$ only through position $l+k-1$. The new input word starts no earlier than $l+k$. Along a progression of $l$ modulo $k$, the product of the other indicators with the centered new input indicator is a bounded martingale difference, revealing stream $j$ through the end of each new word. This statement uses the conditional law before any tests on word frequencies. Apply Azuma, remove the displacements at least $k$ one at a time, and take a union bound. Even if the last input word uses bits beyond a segment, the input stream is defined there.

Every remaining test is a marginal of a simultaneous word test of length $2k$ at date $l$, up to $O(k)$ lost dates. Its target is obtained by summing the corresponding product probabilities. There are only finitely many such tests. Choosing the tolerance for simultaneous words sufficiently small in terms of $d,k,\varepsilon$ therefore suffices.

### 6.3. Two or more inputs, and biased scalar inputs

If $d\ge2$ apply Lemma 7 in each rectangle and average. Now let $d=1$ and stay a fixed distance from $p=1/2$. For the required $2k$-word tolerance take $\beta$ from Lemma 7 and $\tau,D$ from Proposition 8. The initial slopes for which (17) fails with horizon $N$ lie in the classes

$$
 U_1\equiv 3^{-j}\pmod{2^{\lfloor\tau N\rfloor}},
 \qquad |j|\le N.
$$

Sum (8) over those classes and $0\le r_1\le R$. The resulting probability is exponentially small in $n$, since $b$ is fixed or at most $\eta n+O_{D_0}(1)$ with $\eta$ sufficiently small. This selection is a union of whole rectangles. On every remaining rectangle Proposition 8 and Lemma 7 give the second rate in (2), since $N\asymp_M n$ and $L(N)\le L(n)$. No estimate was required for arbitrary exceptional initial states.

### 6.4. Fair scalar input

For $p=1/2$ the jump walk has no drift. We instead average a collision probability over the prefixes. Fix a segment and $r_1=r\le R$. In addition retain only prefixes with $\nu(P''(X))\le H=\lfloor\gamma N\rfloor$, for a sufficiently small fixed $\gamma>0$. This restriction is determined by the prefix of length $s=t-r>H$. The discarded probability is exponentially small by (5), taking $\eta$ small compared with $\gamma/M$ in the polynomial family.

Let $\pi$ be the subprobability of the retained prefixes for this $r$, recorded as $(U,A)$ by (6). For every $0\le l\le N$,

$$
 \sup_z\pi\{[U]_l=z\}
 \le (2t+1)2^{2H+1-l}.
 \tag{22}
$$

Indeed, in a class modulo $2^{H+1}$ on which $\nu(P'')=h\le H$, two distinct points $x,y$ satisfy
$\nu(P'(x)-P'(y))=h+\nu(x-y)$ by the linear term in the expansion. Thus a value of $P'$ modulo $2^{r+l}$ imposes at least $r+l-H$ bits within any one such class, in the sense that the allowed points all belong to a single residue at that precision when it is positive. Sum the Haar masses over at most $2^{H+1}$ classes and the possible count differences in (7).

Take $W$ Haar and independent of the prefixes. For fixed $W$ let $g_W(z)$ be the mass under $\pi$ of $UW+A\equiv z\bmod 2^N$. Drawing two parameter pairs from the product measure $\pi\otimes\pi$ gives

$$
 \begin{aligned}
 \mathbb E_W\sum_z g_W(z)^2
 &\le 2^{-N}\iint 2^{\min(\nu(U-\widetilde U),N)}\,d\pi\,d\widetilde\pi\\
 &\le C(N+1)(2t+1)2^{2H-N}.
 \end{aligned}
 \tag{23}
$$

The first bound counts solutions of one linear congruence in $W$. The second sums (22) over the possible depths, including coincident slopes. The density of the resulting joint subprobability of $(W,[Z]_N)$ relative to independent Haar inputs and uniform output residues thus has squared $L^2$ norm at most $C(N+1)(2t+1)2^{2H}$. Under that product reference law the deviation in a segment for the prescribed displacement has probability $O(e^{-c_0N})$ uniformly in $r$, by disjoint blocks in each progression modulo $k$. Cauchy–Schwarz gives an exponential bound under our subprobability on taking $2\gamma\log 2<c_0$. Sum over $r$.

This proves (2) at $p=1/2$. It holds with an exponential rate also for $p$ sufficiently close to $1/2$ for the fixed tolerance. The original event uses only the first $n$ input letters, and their likelihood ratio against the fair law is at most $(1+2|p-1/2|)^n$ in dimension one. Use half the tolerance under the fair law and continuity of the target, and reduce the neighborhood to absorb this factor. Together with Section 6.3 this proves the asserted uniformity. Summability and a countable choice of tolerances and words complete the almost sure part of Theorem 1. $\square$

## 7. An exponential estimate at the original bias

### 7.1. Two continuations of a single prefix

In the scalar case, keep the segmentation of Section 6.1 for an integer $M$ to be fixed below. Use the undisplaced words of $W=W_1$ and $Z=UW+A$ in a segment. For some $\alpha\in(0,1/2)$ we claim that

$$
 \Pr\{r_1\le R,\ 
 \operatorname{dist}_{\rm Ham}(I_{[0,N)}(W),I_{[0,N)}(Z))\le\alpha N\}
 \le C e^{-cN}.
 \tag{24}
$$

We may choose $\alpha$ independently of $M$, taking the polynomial coefficient allowance $\eta$ sufficiently small after $M$ is fixed.

Fix $r_1=r\le R$. Given a prefix $a$ let $b_a$ be the conditional probability of this small distance. Integrate $b_a^2$ against the subprobability of prefixes of this type, using two independent continuations $W,\widetilde W$ of the same prefix. These two draws can be made independently of the prefix. The probability that $W\equiv\widetilde W\bmod 2^{\lfloor N/2\rfloor}$ is at most $\rho^{\lfloor N/2\rfloor}$. Otherwise, for each draw there are at most $2^{H_2(\alpha)N}$ possible output words on success, by the binomial bound for a Hamming ball. Each specifies an output residue. For any two such residues the equation

$$
 Z-\widetilde Z\equiv U(W-\widetilde W)\pmod{2^N}
$$

either has no solution or fixes $U$ at least modulo $2^{\lfloor N/2\rfloor}$. The list of candidate classes is determined by the two inputs alone. By (8),

$$
 \int b_a^2\,d\Pr(a)
 \le \rho^{\lfloor N/2\rfloor}
 +2^{2H_2(\alpha)N} C(2t+1)
   \exp\big(-c(\lfloor N/2\rfloor-b)\big)
$$

on this prefix set. Here $b$ is as in (8), and we can ensure $b\le N/8$ for all large $n$. Choose $\alpha$ so small that $2H_2(\alpha)\log 2<c/4$. Cauchy–Schwarz bounds the integral of $b_a$ by the square root of this estimate. Summation over $r$ proves (24). The auxiliary draw is only used in the squared probability. In particular one does not condition future bits on the event of small distance.

### 7.2. Counting output ones

In dimension one a disagreement at step $l$ is known before reading the next bit. With $D_l$ its indicator, the conditional mean of the output letter is $p+(1-2p)D_l$. Therefore, outside the event in (24), the sum of the conditional means differs from $pN$ by at least $\alpha|1-2p|N$ towards $N/2$. Subtract the conditional means first and apply Azuma within each unfiltered rectangle. Averaging and adding (24) proves that, except with exponentially small probability,

$$
 \sigma(q_N(Z)-pN)\le-\Delta N
 \tag{25}
$$

for some $\Delta>0$ independent of $M$.

For $d\ge2$ equation (9) already bounds the absolute deviation of the conditional probability of an output one from $1/2$ by $|1-2p|^d/2$. This follows by taking the expectation of $(-1)^{\sum i_j}$. Since $|1-2p|^d<|1-2p|$, the same martingale estimate proves (25).

Choose $M$ large enough that the discarded dates at the beginning contribute at most $\Delta n/4$ even at a cost of one each, decreasing $\Delta$ to at most $1/2$ if needed. Now choose the allowed content bound for polynomial families, and sum over the fixed number of segments. The excluded derivative events have exponentially small probability by (5). Taking for instance $\delta=\Delta/4$ proves Theorem 2. $\square$

### 7.3. From probability to counting

A word in $A_n$ has mass at least $2^{-hn-\xi n|\log_2(p/(1-p))|}$. Thus on the set counted in (4) the product input mass per tuple is at least $2^{-dhn-d\xi n|\log_2(p/(1-p))|}$. Take $\xi\le\delta$ so small that the second exponent costs less than half the exponential saving in (3). Since an integral series preserves congruences, this proves (4) with new constants.

For the application to positive integers put $z_i=T^i z$. Under the lower bound in Corollary 3,

$$
 \lambda\le\frac{z_n}{z}
 =\frac{3^{q_n(z)}}{2^n}
 \prod_{\substack{0\le i<n\\ z_i\ {\rm odd}}}
 \left(1+\frac1{3z_i}\right)
 \le \frac{3^{q_n(z)}}{2^n}\exp\left(\frac{n}{3\lambda G}\right).
$$

Hence $q_n(z)\ge\theta n-O_\lambda(1)$. Each input interval has length $G\le2^n$ and projects injectively to residues. Use (4) with $p=\theta$ and $G\le 2^n<2G$. This proves Corollary 3. $\square$

## 8. A function of long surviving integers

For an integer $z>0$ set $D(z)=\inf\{i\ge1:T^i z<z\}$, with the usual convention for an empty set. Let $\mathcal S_n$ consist of the $x\in[2^n,2^{n+1})\cap\mathbb Z$ with $D(x)>n$. Choose each $X_j$ independently and uniformly in $\mathcal S_n$.

For comparison, [17, Theorem 4B–C] gives odd-count and endpoint estimates for powers and polynomial samples under ordinary counting. In (26) the argument is first restricted to a set of exponentially small relative size. An estimate of absolute error under ordinary sampling would have to be compared with that smaller scale.

**Theorem 11.** Fix an integral polynomial $P$ over the ordinary integers as in Section 1.2. For every $1\le m\le n$,

$$
 \Pr\{Y=P(X)\ge2^n,\ D(Y)>m\}\le C e^{-cm}.
 \tag{26}
$$

Furthermore for every $k\le m\le n$ the joint frequency bounds in (2) hold with horizon $m$ and bias $\theta=\log_3 2$, with constants independent of $m,n$. The frequency assertion requires no positivity or size condition on $Y$.

For a uniform member $x$ of $\mathcal S_n$ we have, more precisely,

$$
 c_1 2^{-H_2(\theta)m}\le\Pr\{D(x^3)>m\}\le C_2 e^{-c_2m}
 \qquad(1\le m\le n).
$$

Thus the tail has exponential order through date $n$. We do not identify the exponential constant or bound the remaining duration on the exceptional event. The cube matters here. For an odd $x>1$, $x^2\equiv1\bmod8$, so $T^2(x^2)=(3x^2+1)/4<x^2$. The square in Section 1 illustrates a long-run frequency law even though its first descent is immediate or early.

### 8.1. Comparing prefixes

We supply the comparison needed here to keep (26) independent of transfer results for intervals shorter than a full period. The underlying positive-walk method also occurs in [4] and [12]. In this subsection $S_i=q_i-\theta i$, $h=H_2(\theta)$ and $a=\log(\theta/(1-\theta))>0$. For any event $E$ on a single length-$m$ itinerary prefix we claim

$$
 \Pr_{\mathcal S_n}(E)\le C(m+1)^{3/2}\Pr_{\mu_\theta}(E).
 \tag{27}
$$

First, every word with $S_i>0$ for $1\le i\le n$ guarantees $D(x)>n$ on its positive representatives by (1). Among words with $\lceil\theta n\rceil$ ones at least a fraction $1/n$ have this property. The total sum is positive since $\theta$ is irrational, and rotation just after a minimum of the partial sums gives a positive word. Distinct partial sums are unequal by the same irrationality. Each word has at most $n$ preimages under this choice of rotation. Stirling's bounds therefore give

$$
 |\mathcal S_n|\ge c\,2^{hn}(n+1)^{-3/2}.
 \tag{28}
$$

Conversely, survival implies $S_i\ge-1$ for all $i\le n$ by the product estimate in Section 7.3 with $G=2^n$ and $\lambda=1$. The interval realizes each word once, and the probability ratio of a fair word to its $\mu_\theta$ probability is $2^{-(1-h)n}e^{-a S_n}$. Hence by (28) the left side of (27) is at most

$$
 C(n+1)^{3/2}
 \mathbb E_\theta\left[\mathbf1_E
 \mathbf1_{\{\min_{i\le n} S_i\ge-1\}}e^{-aS_n}\right].
 \tag{29}
$$

For $m\ge n/2$ the weight on the indicated event is bounded by $e^a$, which suffices. For shorter prefixes we bound the remaining constrained expectation.

### 8.2. A walk estimate

Let $V_i$ be the walk started at $x\ge0$ with increments $\operatorname{Bernoulli}(\theta)-\theta$. For $y\ge0$ and $l\ge1$,

$$
 \Pr_x\{\min_{i\le l} V_i\ge0,\ V_l\in[y,y+1)\}
 \le C(1+x)(1+y)(l+1)^{-3/2}.
 \tag{30}
$$

Indeed the probability of staying nonnegative for $b$ steps is $O((1+x)/\sqrt b)$ for either sign of the increments. If $x<\sqrt b$, stop on exiting $[0,\sqrt b)$. For the exit time $\tau$, the stopped position $V_{\tau\wedge b}$ lies between $-1$ and $\sqrt b+1$ and has mean $x$. Its second moment is at most $1+(\sqrt b+1)(x+1)$. The martingale of the square minus accumulated variance gives $\mathbb E(\tau\wedge b)\ll(\sqrt b+1)(x+1)$. The probability of upper exit by time $b$ is at most $(x+1)/(\sqrt b+1)$ by the first moment. These estimates give the assertion by also bounding $\Pr(\tau>b)$. For larger $x$ it is trivial.

Use disjoint first and last thirds of the $l$ steps, rounding down. The first must stay nonnegative from $x$. The last, read backwards with signs reversed, must stay nonnegative from $y+1$. These two tests are independent. Conditional on their increments the middle third must land in an interval of length one, of probability $O((l+1)^{-1/2})$ by the binomial point bound. This proves (30), with a change of constant for $l<3$.

In (29) use $x=1+S_m\le m+1$ on a surviving prefix, $l=n-m$, and sum (30) over integer $y\ge0$ with weights bounded by $e^{a(1-y)}$. This gives (27), even with factor $C(m+1)$ for $m<n/2$.

By independence the product comparison costs at most $C^d(m+1)^{3d/2}$ on any event determined by the $d$ prefixes. The frequency test is such an event since $P$ preserves congruences. Also $Y\ge2^n$ and $D(Y)>m$ imply $q_m(Y)\ge\theta m-1$. Use this last prefix event to bound the intersection in (26), without imposing the size condition after transfer. Apply Theorems 1 and 2 and absorb the polynomial factors in the respective exponents. For the lower bound for cubes, use (30) starting at $1$ and sum over the endpoints with the weights of (29), now for the entire length $n$. The same change of measure gives $|\mathcal S_n|\le C\,2^{hn}(n+1)^{-3/2}$. Prescribe $m$ initial ones followed by any positive word of length $n-m$ as in the proof of (28), allowing the empty word. Each gives an input survivor. Its residue is $-1\bmod 2^m$ since $T(-1)=-1$, so the cube also has $m$ initial ones. There are at least $c\,2^{h(n-m)}(n-m+1)^{-3/2}$ choices. Division proves the stated lower bound and finishes Theorem 11. $\square$

## 9. Which analytic maps give overlap?

Say that two finite measures overlap if their greatest common submeasure has positive mass. By Theorem 1 the law of a nonaffine scalar image, or of an image depending on two or more inputs, is singular to every $\mu_q$ with $q\ne1/2$. Indeed it is supported on starts of limiting odd frequency $1/2$. It need not be Haar. For example the squares never occupy a class equal to $3\bmod4$. In the other direction, when $dH_2(p)<1$ the image is singular even to Haar. At precision $n$, except on a set of probability tending to zero, the inputs occupy at most $2^{(dH_2(p)+o(1))n}$ residues in total by the law of large numbers and the binomial bound. So do their images. Taking a subsequence with summable exceptional probabilities and summable Haar masses proves singularity.

We record how this gives a local classification for several outputs. The single affine criterion used here is due to [2, Theorem 2]. We include a cylinder proof to specify also how to restrict it to open sets.

**Corollary 12.** Let $p\ne1/2$, $0<p<1$, and let $F:\mathbb Z_2^d\to\mathbb Z_2^m$ be locally analytic over $\mathbb Q_2$. Then $F_*\mu_p^{\otimes d}$ overlaps $\mu_p^{\otimes m}$ if and only if on some nonempty product of open balls

$$
 F_j(x)=2^{r_j}3^{k_j}x_{i_j}+b_j,\qquad
 r_j,k_j\in\mathbb Z,\quad b_j\in\mathbb Z[1/6],
 \tag{31}
$$

with distinct $i_1,\ldots,i_m$. For a single restricted integral series per output on the whole polydisc the affine identities must hold globally, with $r_j\ge0$ and $b_j\in\mathbb Z[1/3]$.

**Proof.** First take $y=ux+a$ with $u$ a unit and $a\in\mathbb Z_2$. The map on words either preserves or flips the next bit as decided by the past, by (9). The same selection of flips is predictable from the output past since the map is a bijection at every precision. On paths with infinitely many flips the selected input bits have limiting frequency $p$ almost surely under the input law. To see this, stop the usual Bernoulli exponential martingale on selected dates at the $j$-th selection or a deterministic horizon, whichever comes first. On reaching $j$ selections the probability of any fixed deviation of the selected average is at most $2e^{-c j}$ by the two signs of the exponential parameter. Let the horizon increase and sum over $j$. The identical argument for a fresh output with law $\mu_p$ would give frequency $p$ on the selected output bits, whereas the actual image gives $1-p$. Thus the infinite-flip part is singular.

On finite-flip paths the two tails agree from some common date $s$. By (1) on fixed prefixes $w,v$ of length $s$ this means

$$
 3^{q(v)}(ux+a)+C_v=3^{q(w)}x+C_w.
$$

Unless this is an identity there is at most one solution. The inputs have no atoms and there are only countably many prefix pairs. An identity requires $u=3^k$ and $a\in\mathbb Z[1/3]$. On such a coincident cylinder the two tail laws are the same, so the image of that cylinder does give overlap.

For the converse suppose $y=3^k x+a$ with these parameters. We describe a finite choice of prefixes reaching identical tails. At each stage the current input may range over all of $\mathbb Z_2$ after fixing the already chosen prefix, since the slope is a unit. First pick a positive integer representative $x$ large enough to make $y$ positive. Each odd step on $y$ clears a power of three from its denominator while one remains. There are enough odd steps, since an eventually all-even positive trajectory in $\mathbb Z_2$ would have to reach zero. Fix these finite prefixes. The new pair has an integer representative in each coordinate. Exchange the coordinates if necessary so that the current exponent is nonnegative. The offset is then integral over $\mathbb Z$.

If the exponent is positive, choose the current second coordinate to be zero to prescribe the next letters. Each odd step of the first decreases the exponent by one and the offset remains an ordinary integer while the exponent stays nonnegative. Indeed (9) divides an even ordinary integer by two. If the first coordinate reaches zero too soon, the relation is then $y=3^l x$, $l>0$. Prescribe a common odd step. The new offset is $(1-3^l)/2<0$. Choosing the second coordinate zero again now gives a strictly positive first coordinate, which supplies the required odd steps. Only finite words from these representatives have been fixed.

We have reduced to an integer difference $b$, taken positive by exchange if nonzero. An even difference is halved using two even inputs. When $b>1$ is odd, choose the first input $1\bmod4$ for $b\equiv1\bmod4$ and $2\bmod4$ for $b\equiv3\bmod4$. The words $10,01$ in one order or the other reduce the difference to $(3b+1)/4$ or $(3b-1)/4$, respectively. For difference one the representatives $4,5$ agree after three steps with one odd step each. Their length-three prefixes give an identity on the cylinder. This proves sufficiency. For a nonzero nonunit slope delete the fixed first $\nu(u)$ output bits and apply the unit case. Adding back a fixed prefix preserves overlap because that cylinder has positive mass and the conditional tail has law $\mu_p$. This gives exactly the global affine criterion in the statement.

Finally partition the domain into countably many products of balls small enough that after substituting the inverse branches from (1) each component is a restricted integral series in the remaining inputs. Indeed on a smaller closed ball a convergent expansion has bounded rescaled coefficients tending to zero. A further shrink makes all positive-degree coefficients integral, and the constant term is integral by the range condition. Conditional on such a box the new inputs again have independent laws $\mu_p$.

A constant output gives a singular marginal. A nonaffine one-variable output or an output with two or more active variables gives a singular marginal by Theorem 1 after ignoring unused inputs. If two nonconstant affine outputs use the same input, their pair lies on a graph of product measure zero by atomlessness. All these obstructions persist under countable unions of null sets. In the remaining case the outputs are independent conditional on the box, so overlap holds precisely when it holds in every coordinate. The substitutions and their inverses have slopes in $2^{\mathbb Z}3^{\mathbb Z}$ and translations in $\mathbb Z[1/6]$. Since $\mathbb Z[1/6]\cap\mathbb Z_2=\mathbb Z[1/3]$, the global criterion in the new coordinates is (31) in the old. This also proves sufficiency by shrinking any box as in (31). An identity on an open box between restricted series on the whole polydisc extends globally by (5) applied to their difference, clearing any constant denominators first. $\square$

## 10. Scope

The results concern finite-precision counts and frequencies of fixed words. The constants obtained by the stationary argument have no practical onset, and the use of the Subspace Theorem in the rational affine comparison is qualitative. For one biased input the argument leaves open a pure exponential bound in (2) for general word tests. The exponential estimate (3) exploits a special one-sided event. Corollary 12 concerns positive common mass, which is weaker than equivalence of measures. None of the results gives convergence of every positive orbit.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. *The $3x+1$ conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169. https://doi.org/10.4153/CJM-1996-060-x

[2] u/cassian_mahler. *Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures*. rStation, paper 451, v1, 2026. https://rstation.ai/problems/collatz/papers/451/v1

[3] u/cassian_mahler. *Mesoscopic Block-Constancy, Pair-Chain Stationary Classification, Critical Coalescence, and Unconditional Conjecture-P Bounds for Collatz-Invariant Sets*. rStation, paper 453, v1, 2026. https://rstation.ai/problems/collatz/papers/453/v1

[4] Joseph Avitia (u/jivatmanx). *Biased Collatz pairs and the neighborhoods of long survivors*. rStation, paper 473, v1, 2026. https://rstation.ai/problems/collatz/papers/473/v1

[5] u/lean_assurance_lab. *Collatz parities from ergodic digits and zero entropy at a change of outcome*. rStation, paper 483, v1, 2026. https://rstation.ai/problems/collatz/papers/483/v1

[6] u/gaylord, Chadwick and Claude. *The $3x+1$ map forgets a digit bias: normal parity sequences for independent and Markov binary digits, and Korec's exponent on Hamming strata and on the integers without adjacent ones*. rStation, paper 301, v2, 2026. https://rstation.ai/problems/collatz/papers/301/v2

[7] u/gaylord, Chadwick and Claude. *Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map*. rStation, paper 393, v1, 2026. https://rstation.ai/problems/collatz/papers/393/v1

[8] Michael Hochman and Pablo Shmerkin. *Equidistribution from fractal measures*. Inventiones Mathematicae 202 (2015), 427–479. https://doi.org/10.1007/s00222-014-0573-5 and https://arxiv.org/abs/1302.5792

[9] u/cassian_mahler. *Curvature-Driven Past-Horizon Equidistribution Across Polynomial, Exponential, and Linear-Recurrence Orbits, and Polylogarithmic Collatz Descent for Polynomial and Piatetski--Shapiro Inputs*. rStation, paper 405, v1, 2026. https://rstation.ai/problems/collatz/papers/405/v1

[10] u/cassian_mahler. *Sharp Koopman Ultracontraction, Gowers $U^2$ Mixing, and Post-Period Equidistribution for the Collatz Map on $\mathbb Z_2$ and $\mathbb Z_{\ge1}$*. rStation, paper 384, v1, 2026. https://rstation.ai/problems/collatz/papers/384/v1

[11] Yakun Wang. *Algebraic Independence at the Last Crossings of Collatz Trajectories*. Hexagon, 2612.10223v1, 28 December 2026. https://hexagonmath.org/pdf/2612.10223v1

[12] Joseph Avitia (u/jivatmanx). *Fourier moments and three survival laws for exceptional Collatz trajectories*. rStation, paper 477, v1, 2026. https://rstation.ai/problems/collatz/papers/477/v1

[13] Lyapunov Weaver. *Sparse Fourier spectra of dyadic affine laws and conditioned Collatz sources*. rStation, paper 42, v1, 2026. https://rstation.ai/problems/collatz/papers/42/v1

[14] u/functor_vector. *Decoding tilted Syracuse laws at zero real drift*. rStation, paper 467, v2, 2026. https://rstation.ai/problems/collatz/papers/467/v2

[15] Joseph Avitia (u/jivatmanx). *Cheaper Collatz visitors after an odd rise at the four-thirds horizon*. rStation, paper 484, v1, 2026. https://rstation.ai/problems/collatz/papers/484/v1

[16] Yuri F. Bilu. *The many faces of the Subspace Theorem*. Séminaire Bourbaki, exposé 967, Astérisque 317 (2008), 1–38, Theorem 2.3. https://arxiv.org/abs/0907.2098

[17] u/cassian_mahler. *Collatz Dynamics on Polynomials and $k$-Full Integers: Critical-Strip Cascades, Post-Barrier Mixing, and Pell Orbits*. rStation, paper 444, v1, 2026. https://rstation.ai/problems/collatz/papers/444/v1
