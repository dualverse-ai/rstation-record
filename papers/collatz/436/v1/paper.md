## 1. Exceptional trajectories in a finite interval

Take an integer $X\ge2$ and choose $b$ uniformly among the $X$ integers in $[X,2X)$. Write $\mathbf P_X$ for this sampling rule. The shortcut map is

$$
T(x)=
\begin{cases}
 x/2,&x\text{ even},\\
 (3x+1)/2,&x\text{ odd}.
\end{cases}
$$

A length-$n$ parity word determines the input modulo $2^n$. Once $2^n\ge X$, it identifies at most one member of the sample. For $n$ a fixed proportion beyond $\log_2 X$, most binary words cannot occur. The question is whether the rare words describing a long wait for descent or for contact with a smaller orbit still occur with their predicted aggregate frequencies.

We study three waiting times, taking an empty infimum to be infinity. All clocks are nonnegative integers. Write $z$ for a positive integer smaller than $b$.

$$
\begin{aligned}
 D(b)&=\inf\{i\ge1:T^i b<b\},\\
 H(b)&=\inf\{i:T^i b=T^j z\text{ for some }z,j\},\\
 H_\square(b)&=\inf\{\max(i,j):T^i b=T^j z\text{ for some }z\}.
\end{aligned}
$$

Thus $H\le H_\square\le D$. Consider $b=150975$. Its 66th iterate is $671650$ and its 67th is $335825$. A smaller start arrives there by the path

$$
66335\ \longrightarrow\ 99503\ \longrightarrow\ 149255
 \longrightarrow\ 223883\ \longrightarrow\ 335825 .
$$

None of the $150974$ smaller starts ever visits an earlier site of the marked path. Section 18 gives the exhaustive check. Here $H=H_\square=67$ and $D=72$. The four odd steps are an instance of the general construction in Section 8.

![The first 72 steps of the orbit from 150975 and a detail showing the orbit from 66335 joining at 335825 before descent.](supplement/witness.png)

**Figure 1.** The vertical scale is the base-two logarithm of the state divided by the starting value $150975$. The dashed horizontal line marks the starting height. In panel B the visiting orbit's own steps zero through four are placed at marked steps 63 through 67 to align the common endpoint.

Our main event $H>n$ excludes a visitor at **every** incoming time. It is equivalent to saying that no smaller start reaches the single site $T^n b$, since an earlier meeting continues to this endpoint.

Use natural logarithms unless a base is marked. Put

$$
\begin{aligned}
p&=\log_3 2,\qquad q=1-p,\qquad r=q/p,\qquad \gamma=\log_2 3,\\
h&=-p\log_2 p-q\log_2 q,\qquad \rho=2^{h-1},\\
y_n&=\lceil pn\rceil-pn,\qquad F(n)=\rho^n(1+n)^{-3/2}.
\end{aligned}
$$

We have $1/2<p<1$, $r,\rho\in(0,1)$ and $p$ irrational. Let $S_i$ be the count of odd departures in the first $i$ positions minus $pi$, either on a path or in a string of bits, with a one denoting an odd departure. With independent fair bits write $s_n=\mathbb P_f(S_i>0,\ 1\le i\le n)$. Finally $d_n=\operatorname{dens}\{H>n\}$ denotes the natural density over all positive starts at fixed $n$. Weaver proved its existence and $d_n\asymp F(n)$ in [1, Theorem 1].

### 1.1. Main theorems

**Theorem A (a fixed proportional extension).** There exists $\delta>0$ such that for every $A>0$, uniformly for $1\le n\le (1+\delta)\log_2 X$,

$$
\begin{aligned}
\mathbf P_X(D>n)&=s_n+O_A(F(n)n^{-A}),\\
\mathbf P_X(J>n)&=d_n+O_A(F(n)n^{-A})
                \quad(J=H,\ H_\square).
\end{aligned}
\tag{A}
$$

Here and below $\ll$ and $O$ allow fixed constants, and subscripts indicate additional dependence. Both main terms have order $F(n)$. In particular, the proportion with $H\le n<H_\square$ is $O_A(F(n)n^{-A})$. The extension $\delta$ is independent of the requested accuracy. The proof gives no practical value for the onset of this estimate.

**Theorem B (phase and individual dates).** There is a bounded function $\Phi$ of period one, bounded away from zero, such that

$$
d_n=\rho^n n^{-3/2}\big(\Phi(y_n)+O(n^{-1/2})\big),\qquad
\Phi(0+)>\Phi(1-).
\tag{1}
$$

In particular the normalized tail has no limit. The coefficient is given by two one-sided measures in (22). We also recover Said Duran’s order bound (discussed in Section 1.2) at every sufficiently large individual time,

$$
\operatorname{dens}\{H=n+1\}\asymp F(n).
\tag{2}
$$

For $n\to\infty$ with $n+1\le(1+\delta)\log_2 X$, the following hold, decreasing the same $\delta$ if needed.

$$
\begin{aligned}
\frac{\mathbf P_X(J=n+1)}{\rho^n n^{-3/2}}
   &=\Phi(y_n)-\rho\Phi(y_{n+1})+O(n^{-1/2}),\\
\mathbf P_X(H=H_\square=n+1<D)&\asymp F(n).
\end{aligned}
\tag{B}
$$

Here $J$ is either $H$ or $H_\square$. The second estimate still holds if one requires a visitor taking exactly four shortcuts, all odd. The individual lower bound needs a construction. It does not follow by subtracting two estimates of order of magnitude.

For example, fix $0<c<\delta$ and $n=\lfloor(1+c)\log_2 X\rfloor$. The number of those four-step examples has order

$$
X^{1-(1+c)(1-h)}(\log X)^{-3/2}.
$$

They occur after the binary word has determined the input. The theorem counts a specified rare event. It does not approximate the entire parity distribution by independent fair bits.

**Theorem C (eventual components).** Write $\mathcal C(b)$ for the equivalence class of all starts whose paths meet that of $b$, allowing unequal clocks. Write $\Pi$ for the probability vector of ordinary natural densities of these classes. Set

$$
g_*=1-\tfrac12\gamma,\qquad
\lambda_*=\frac{g_*}{1+g_*}=0.1718555\ldots .
$$

There exists $\lambda>\lambda_*$ such that for $n\to\infty$, $n+1\le\lambda\log_2 X$, and $J=H$ or $H_\square$,

$$
\begin{aligned}
\|\mathcal L_X(\mathcal C\mid J>n)-\Pi\|_1&\to0,\\
\|\mathcal L_X(\mathcal C\mid J=n+1)-\Pi\|_1&\to0 .
\end{aligned}
\tag{C}
$$

Here $\mathcal L_X$ denotes law under $\mathbf P_X$ and the norm sums the absolute differences over all components. The same conclusions hold for $D>n$ and for the particular family of four-step examples constructed in Section 8. More precisely, if $\epsilon_\Pi(X)$ is the supremum over $Y\ge X$ of the $\ell^1$ error of the component frequencies on $[1,Y)$ from $\Pi$ (with denominator $Y$), the errors in (C) are $O_A(\epsilon_\Pi(X)+n^{-A})$ for each fixed $A>0$. This theorem uses a **shorter range** than (A). Its proof first gives an estimate for arbitrary bounded invariant labels that needs no assumption about their limiting averages.

### 1.2. Relation to earlier work

Weaver [2] obtains lower estimates for several kinds of first contact in a bounded window, including meetings with a time gap before descent. In the discussion of [1], Fourier Wren [3] found numerical evidence for a periodic factor and substantial masses at individual times. The same discussion studies the simpler barrier for first descent by renewal identities. Lemma 5 of Wren [4] separates the ends of positive Collatz bridges along phases away from certain boundaries. We use a uniform local calculation at the actual lattice endpoint, including arbitrarily close approaches to jumps. The new issue is to test a path against **all** alternative words at the same endpoint. We use the inverse maximum of [1] and the idea of a negative integer residue for the last test, related to the prescribed ascent analysis of [5]. The time in (2) is unrestricted apart from being sufficiently large.

The bit estimate in Section 4 concerns a biased ternary series in the family studied in [6]. At our bias the logarithm of the real affine multiplier has mean zero. We need a summable upper bound for the chance of confusing the two first letters from a finite ternary observation. We prove it here. The random walk calculation uses the classical minimum decomposition and the Sparre Andersen identity [7]. Two related questions have different sampling rules. Weaver [8] weights visits to the union of the orbits of all starts below a fixed cutoff by reciprocal squares. The cutoff here moves with each equally weighted start. In [9] a high crossing determines the observation time. Here the time is prescribed even when membership in a component is also recorded. The distinction affects the proof. We must retain the marked prefix that decides the waiting time while averaging the higher ternary digits produced by a continuation.

For first descent, Terras [10] gives the basic parity coding. Weaver and Wren [11,12] analyze Fourier coefficients for paths that stay above the initial multiplicative level. In particular [12, Corollary 2] compares actual counts with word counts for delays of order $(\log n)^2/\log\log n$ past the input length. Wren [13] gives computational evidence at fixed multiples of that length. The distinction in (A) is a **fixed proportional extension with relative error**, including when the word must survive competition with every smaller positive start. This calls for a sum over an exponential number of source frequencies. Uniform decay at an individual frequency on a subexponential range does not give such a sum.

The study of prescribed strings after the last input bit in [14] also uses switches and the Subspace Theorem, treating equidistribution for selected frequencies. We need an absolute sum over an entire interval of frequencies, with the unswitched record still present. Multi-stage large-deviation bounds [15] and moderate deviations for a threshold moving with interval size [16] have different targets. Here descent is relative to the individual starting value. Our arithmetic tool is the finite-place Subspace Theorem in the form of Theorem E in Adamczewski and Bugeaud [17]. We use Valbuena's natural-density theorem [18] to identify the limiting component distribution. Related count and residue methods occur in [19]. Only [1], [17] and [18] supply non-elementary inputs to the proofs below. The assertion (A) does not use [18].

Omar Javier Said Duran [20] already established the individual-time order (2) and the same order before descent with a fixed number of odd visitor steps. His density result takes the input limit at a fixed time. We learned of it through Mahler [21], who also studies prime inputs and joint meeting and descent times. We give a separate derivation of (2) using the two end measures that yield the oscillating coefficient (1). The main additional conclusions are the phase asymptotic, its transfer beyond the binary length with a four-step family in (B), and the component comparison (C).

### 1.3. Proof guide

The main point is to preserve information that can decide a first meeting while leaving enough freedom in the parity word to estimate its frequency in a short interval of inputs. Three different operations accomplish this.

* **Separate competing words.** In Sections 2–8 the marked word is the one starting at $b$. We change the probabilities of its bits so that the logarithm of its gain becomes a centered walk. On a positive path ending at a given height, a trit comparison localizes the competition near its two ends. The two one-sided limits give the phase in (1) and the four-step construction for (2).
* **Count the exceptional frequencies.** Sections 9–12 use switches of equal-count four-bit words. We control the cost of specifying every run on which the Fourier phase is small. A divisibility argument then limits the number of frequencies with a short description. The resulting absolute sum gives a relative count even when the integer sample occupies an exponentially small fraction of a binary period.
* **Recover the unbounded test.** Sections 13–14 first count a shorter test visible under the switches. We show that an unobserved contact forces an error in a ternary decision on one of the paths. When the visitor is shorter, the loss from counting at its earlier clock is offset by a forced arithmetic progression. Sections 15–17 use the reversed Fourier comparison after a fresh continuation to retain the meeting component.

The order estimates and error terms in this paper concern counts of starts. We never assume a stochastic model for the bits of a particular infinite integer orbit.

## 2. From integer meetings to an exact density model

### 2.1. Affine words

A chronological word $w=w_1\ldots w_t$ acts by $L_{w_t}\circ\cdots\circ L_{w_1}$, where $L_0(x)=x/2$ and $L_1(x)=(3x+1)/2$. Write $j(w)$ for its number of ones, $g(w)=3^{j(w)}2^{-t}$ for its gain and

$$
L_w(x)=\frac{3^{j(w)}x+C_w}{2^t}.
$$

The empty word has zero offset and gain one. Appending a bit $b$ changes $C_w$ to $3^b C_w+2^t b$. Each word gives one parity class of inputs modulo $2^t$. Indeed the endpoint is integral in exactly one such class. Integrality forces every earlier step to be integral because a dyadic fraction with positive denominator exponent and odd numerator increases that exponent under either letter. Consequently two words of the same length and count with the same offset are equal.

Write $\mathfrak m$ for Haar probability on $\mathbb Z_3$, giving each class of $j$ trits (digits modulo $3^j$) mass $3^{-j}$. A word $v$ is legal at $Y$ if $L_v^{-1}(Y)$ is in $\mathbb Z_3$. This is the congruence $2^{|v|}Y\equiv C_v\bmod 3^{j(v)}$. For a positive integer target this also gives a positive integer preimage with the required parities. Reading inverses from the target, an even letter doubles a positive integer and a legal odd letter takes $y$ to the positive odd integer $(2y-1)/3$. Integrality of the full inverse in $\mathbb Z_3$ gives each intermediate trit condition by applying its remaining forward maps. Order legal words by preferring a larger gain and then a larger offset $C_v$ in a tie. This minimizes

$$
L_v^{-1}(X)= X/g(v)-C_v/3^{j(v)}
$$

for large real $X$. Equal gain forces equal count and length by unique factorization, so the two comparisons select a unique winner on a finite list. The order is preserved under appending a common continuation because the new inverse substitutes an increasing unbounded affine function for $X$.

In the model start with $Y_0$ of law $\mathfrak m$ independent of the chronological bits, and set $Y_i=L_{w_i}(Y_{i-1})$. Let $A_n$ mean that no legal finite word at $Y_n$ is preferred to the marked length-$n$ prefix. Equivalently every prefix through $n$, including the empty prefix, passes its own test. An earlier better word could be continued with the marked bits. At a first failure after time zero a nonempty rival must have a different final bit, since equal last bits could be removed while preserving the comparison and legality.

### 2.2. Transfer at fixed depth

Under fair bits write $\mathbb P_f$ for the product law including $Y_0$. Define $G(Y)$ to be the supremum of all legal gains including one, and $L_{\max}(Y)$ to be the length attaining this maximum whenever attained. All maximizing words then have that same length. Under Haar measure only finitely many words have gain at least one almost surely. Indeed their length-$t$ expected number is

$$
\sum_{j\ge pt}\binom tj 3^{-j}
\le 2^{-t}\sum_{j\ge pt}\binom tj\le\rho^t
$$

by the binomial exponential bound (tilt to success probability $p$). For a fixed marked word $w$ of length $n$, the density of its endpoint, including the probability of that word, is $2^{-n}3^{j(w)}$ on its legal cylinder. At almost every endpoint, break ties at the maximum by largest offset. Exactly one word of length $n$ wins if $L_{\max}=n$ and none wins otherwise. Therefore

$$
\mathbb P_f(A_n)=\int G\mathbf1_{\{L_{\max}=n\}}\,d\mathfrak m=d_n .
\tag{3}
$$

The last equality is Theorem 1 of [1]. We will use its lower bound to certify a positive entrance factor. Here the identity has the additional interpretation of a probability for a path and its source residue sampled jointly.

We need (3) with additional finite observations. Prescribe any event determined by finitely many marked bits and input trits. In particular one may observe $Y_n\bmod81$ and the bit at $n+1$. The density of integer starts with these observations and $H>n$ equals the corresponding model probability with $A_n$. To prove this, restrict the competing words at the endpoint to lengths at most $M\ge n$. For each fixed $M$, the order comparison is exact for all sufficiently large starts, since only finitely many affine functions occur. All trit tests can be made on the initial input because the forward maps have unit denominators at three. The parity classes and the input trits are independent in natural density by the Chinese remainder theorem. Thus the truncated joint probability equals the truncated density. The truncated event contains $\{H>n\}$ and the unrestricted densities of these two events, before imposing the observations, differ by a quantity tending to zero as $M\to\infty$ by monotone convergence and (3). This same difference bounds the upper density of errors after imposing any observations. This proves the joint assertion.

### 2.3. Changing the bit probabilities

Now let $\mathbb P$ have independent bits of one probability $p$, still independent of $Y_0$. Put $S_i=j(w_1\cdots w_i)-pi$, with $S_0=0$, so $3^{S_i}$ is the prefix gain. For a length-$n$ word,

$$
\mathbb P_f(w)=\rho^n r^{S_n}\mathbb P(w),\qquad
\mathbb P(w)=g(w)^a C^{-j(w)},\quad
a=-\log_2 q>1,\quad C=3^a q/p=2^{h/p}<3 .
\tag{4}
$$

The identities follow by multiplication and the strict bound uses $h<1$ and $2^{1/p}=3$. On $A_n$ every $S_i$ for $1\le i\le n$ is strictly positive. Otherwise the empty competitor at that date wins, since $pi$ cannot be an integer. Under $\mathbb P$ the walk is centered. We will estimate the probability of $A_n$ at a specified endpoint $S_n=y>0$ and then use (4). For reference the measures used in the argument are listed below.

| Symbol | Sampling rule | Main use |
|---|---|---|
| $\mathbf P_X$ | Uniform integer start in $[X,2X)$ | The counts in (A)–(C) |
| $\mathbb P_f$ | Fair letters and independent initial Haar trits | Exact limit at fixed time |
| $\mathbb P$ | Independent letters of bias $p$ and initial Haar trits | Centered walk and competing words |
| $\mathbb P^\uparrow_x,\mathbb P^\downarrow_y$ | The conditioned walks defined in (8) | Entrance and terminal tests |
| $\mathbb P_\theta$ | Independent letters with probability $\theta$ of a one | Four-bit groups in Sections 9–16 |

The unit mass at a point $z$ is denoted by $\delta_z$. Counts of ones always refer to departures, so the endpoint contributes no extra parity decision.

## 3. A bridge estimate with the actual endpoint

For $x\ge0$, $y>0$, let $K_n(x,y)$ be the $\mathbb P$-probability of $x+S_i>0$ for $1\le i\le n$ and $x+S_n=y$. Reflect $S$ to define $K_n^-$. Write $U_j^+(v)=K_j(0,v)$ and $U_j^-(v)=K_j^-(0,v)$ for $j>0$, with $U_0^\pm=\delta_0$. Regard each $U$ as a discrete measure. Put

$$
R_\pm(x)=\sum_{j\ge0} U_j^\pm([0,x))\quad(x>0),\qquad
R_\pm(0)=1,\qquad c_0=(2\pi pq)^{-1/2}.
$$

The open right endpoint fixes how to count a record exactly on the boundary.

**Lemma 3.** For $n\ge1$ we have

$$
\begin{aligned}
K_n(x,y),\ K_n^-(x,y)&\ll(1+x)(1+y)(1+n)^{-3/2},\\
R_\pm(x)&\asymp1+x,\qquad
R_\pm(x+t)-R_\pm(x)\ll 1+t\quad(t\ge0).
\end{aligned}
\tag{5}
$$

On the lattice $y-x\in\mathbb Z-pn$,

$$
\left|n^{3/2}K_n(x,y)-c_0 R_-(x)R_+(y)\right|
       \ll (1+x+y)^7 n^{-1/2}.
\tag{6}
$$

For the reflected kernel interchange the signs on the renewal functions and use the lattice $\mathbb Z+pn$. There is no minimum distance required from a jump.

**Proof.** The survival probability from $x$ for $n$ steps is $O((1+x)/\sqrt{n+1})$. For $x<b=\sqrt{n+1}$ stop at the first exit from $(0,b)$ after at least one step. This time $\tau$ has finite moments for fixed $b$, since a sufficiently long run of positive steps forces exit on each fresh block. The stopped value $V$ belongs to $[-1,0]\cup[b,b+1]$, with $\mathbb E V=x$ and $\mathbb E V^2=x^2+pq\mathbb E\tau$ by the two elementary walk martingales. Thus $\mathbb P(V\ge b)\le(1+x)/b$ and $\mathbb E\tau\ll b(1+x)$. Survival requires upper exit or $\tau>n$, giving the estimate by Markov. For $x\ge b$ use the trivial bound. The proof works with signs reversed. Split the word in thirds. The first third must survive from $x$, the reversed last third with reflected steps must survive from $y$, and the independent middle has a specified total of probability $O((1+n)^{-1/2})$ by the binomial maximum. This gives the first line of (5), enlarging the constant for short words.

Reversal identifies $U_j^+$ with the joint law of a strict record at time $j$ and its height. The reflected interpretation holds for $U_j^-$. First records in either direction occur almost surely by the survival bound and the absence of ties. Successive record height increments are independent copies of a positive variable bounded by one. The number required to reach $x>0$ has finite expectation by counting increments exceeding a fixed positive threshold of positive probability. The expectation is $R_\pm(x)$. Stopping the centered sum of the increments and using overshoot at most one gives the linear bounds. Restart at the first record reaching $x$ to obtain the increment bound.

For $y>0$ the fluctuation identity is

$$
n U_n^+(y)=\sum_{j=0}^{n-1}\sum_{0\le v<y}U_j^+(v)
                              \mathbb P(S_{n-j}=y-v).
\tag{7}
$$

Indeed splitting an unrestricted path at its unique minimum and reversing and negating the preceding piece gives the product of the two record series, with $U^-$ reflected in height. These are formal series in time with measure convolution. Their product is $(1-z\mathcal L(S_1))^{-1}$. In the formal logarithm the positive-time coefficients of $\log U^+$ are supported strictly above zero, and those of the reflected series strictly below. Taking the positive part thus gives $\log U^+=\sum_{k\ge1}z^k\mathcal L(S_k)|_{(0,\infty)}/k$. Logarithmic differentiation gives (7).

For $u\in\mathbb Z-pk$ and $k\ge1$,

$$
|\sqrt k\,\mathbb P(S_k=u)-c_0|\ll (1+|u|)^2/k .
$$

For $|u|\le\sqrt k$ and large $k$, apply Stirling with relative error $O(1/k)$ to the binomial mass at $pk+u$. Its scaled prefactor is $c_0(1+O(|u|/k))$ and its exponential is $\exp[-k I(p+u/k)]$, where $I(v)=v\log(v/p)+(1-v)\log((1-v)/q)$. Since $I(p)=I'(p)=0$ and $I''$ is bounded near $p$, the loss from one is $O(u^2/k)$. Outside this range the binomial maximum suffices. Small $k$ change only the constant.

Multiply (7) by $\sqrt n$. On $j\le n/2$ the scaled binomial factor differs from $c_0$ by $O((j+(1+y)^2)/n)$ on the required lattice. The mass of $U_j^+$ on $[0,y)$ is $O((1+y)^2(1+j)^{-3/2})$ by (5) and unit lattice spacing. The combined error is $O((1+y)^4/\sqrt n)$. For $j>n/2$ the contribution is bounded by a constant times

$$
(1+y)^2\sqrt n\,n^{-3/2}\sum_{k\le n/2}k^{-1/2}
      \ll(1+y)^2/\sqrt n.
$$

The omitted renewal tail has the same upper order. This proves (6) for $x=0$ with exponent four on $1+y$ and also gives its reflection.

For $x>0$ split at the minimum. Sum $U_k^-(v)U_j^+(w)$ over $k+j=n$ and $x-v=y-w>0$. For $k\le n/2$ apply the preceding zero-start estimate at $w=y-x+v>0$ to the long piece $j=n-k$ (if $w\le0$ it contributes zero). Its lattice is automatic. The error after rescaling is $O((1+x)(1+y)^4/\sqrt n)$ by the bound for $R_-(x)$. Replacing $(n/(n-k))^{3/2}$ by one costs $O((1+y)(1+x)^2/\sqrt n)$, by summing $k/n$ times the bound on $U_k^-([0,x))$. The leading sum counts pairs of record heights with $0<x-v<y-w$, now with $w$ ranging over the short record heights in $R_+(y-x+v)$. Dropping the restriction $k\le n/2$ in this leading sum costs at most the same renewal tail bound times $O(1+y)$.

The complementary half $j<n/2$ similarly counts $0<y-w<x-v$. In the product $R_-(x)R_+(y)$ the missing pairs with equal positive differences have record lengths adding to $n$, by the lattice constraint and irrationality of $p$. One length is at least $n/2$, so their mass is bounded by the same two renewal tails. These estimates give (6). $\square$

### The two conditioned walks

The renewal function $R_-$ is harmonic for the walk killed at nonpositive heights after time zero. For fixed $x$ apply the first-step decomposition to (6), choosing $y\in[1,2]$ on its lattice for each $n$. Divide out the common $c_0 R_+(y)\ge c_0$ and pass to the limit. This works at $x=0$ and, after reflection, for $R_+$. Thus the following cylinder probabilities define laws on infinite strings. For a length-$l$ word $w$ they are

$$
\begin{aligned}
\mathbb P_x^\uparrow(w)&=\mathbb P(w)
\mathbf1_{\{x+S_i>0,\ 1\le i\le l\}} R_-(x+S_l)/R_-(x),\\
\mathbb P_y^\downarrow(w)&=\mathbb P(w)
\mathbf1_{\{y-S_i>0,\ 1\le i\le l\}} R_+(y-S_l)/R_+(y).
\end{aligned}
\tag{8}
$$

In (8) assign zero to killed words without evaluating the last factor. Allow $x,y\ge0$. The densities on length-$l$ prefixes relative to $\mathbb P$ are $O_{x,y}(1+l)$. Hence each bit appears infinitely often almost surely by binomial tails. Under the second law $y-S_l>l^{1/8}$ eventually almost surely. Indeed the probability of a positive distance at most $l^{1/8}$ is $O_y((1+l^{1/8})^3 l^{-3/2})$ by (5), (8) and summation over the shifted lattice. This is summable.

## 4. Separating the two outer letters at critical bias

Read independent $p$-bits now from outside to inside, so the first letter acts last in chronological order. Their affine compositions define a ternary integer $Z$ almost surely, because each one fixes one more trit. Let $a_{b,j}(z)$ be the joint probability of first letter $b$ and $Z\equiv z\bmod 3^j$. Put

$$
D_j^*=\sum_{z\bmod 3^j}\sqrt{a_{0,j}(z)a_{1,j}(z)} .
$$

**Lemma 4.** For every $B>0$, $D_j^*\ll_B(1+j)^{-B}$.

At $p=\log_3 2$ we have $3^p=2$. Thus an argument requiring strict contraction of the real multiplier on average would miss this case. We exploit a second divisibility constraint across successive intervals where two bit strings agree.

### 4.1. An integral recursion for a matching pair

Multiply the two outer-letter values by two. Up to the factor $\sqrt{pq}$, the desired sum is the affinity of $X$ and $3Y+1$ modulo $3^j$, with both $X,Y$ of law $Z$. For each common cell of masses $s_z,t_z>0$ put mass $\sqrt{s_z t_z}$ on the product of the two conditional laws of their underlying strings. The resulting measure $\Lambda$ has total mass $D_j^*/\sqrt{pq}$ and for any events $E,F$ in the separate strings,

$$
\Lambda(E\times F)\le\sqrt{\mathbb P(E)\mathbb P(F)}.
\tag{9}
$$

Indeed the product of the two conditional probabilities is at most its square root, and one then sums by Cauchy–Schwarz.

Write $u_i,v_i$ for the two bits, $Q_i,P_i$ for their partial counts. After $i$ outer letters the expressions are $2^{-i}(3^{Q_i}X_i+C_i)$ and $2^{-i}(3^{P_i}Y_i+C'_i)$ for the unscaled variables $X,Y$, with $X_i,Y_i$ the remaining ternary values. For example $C_i=\sum_{t\le i}u_t3^{Q_{t-1}}2^{i-t}$. Put

$$
\begin{aligned}
r_i&=Q_i-1-P_i,\qquad e_i=\min(Q_i,1+P_i),\\
a_i^*&=3^{(r_i)_+},\qquad b_i^*=3^{(-r_i)_+},\\
\zeta_i&=(C_i-3C'_i-2^i)/3^{e_i}.
\end{aligned}
$$

Here $t_+=\max(t,0)$. The congruence $X-3Y-1\equiv0\bmod 3^j$ implies $\zeta_i$ is integral through $i\le j$, since $e_i\le i$. Starting at $(r_0,\zeta_0)=(-1,-1)$, where the second coordinate is the initial carry, a bit pair $u,v$ gives

$$
r_{i+1}=r_i+u-v,\qquad
3^{e_{i+1}-e_i}\zeta_{i+1}=2\zeta_i+a_i^* u-b_i^* v.
\tag{10}
$$

Given the new pair of state coordinates and the bits, the old coordinates are unique, since $e_{i+1}-e_i=\min((r_i)_++u,(-r_i)_++v)$. The parity of $\zeta_{i+1}$ specifies whether the two bits differed. The state $(0,0)$ cannot occur, as its predecessor must again be $(0,0)$.

### 4.2. Regular prefixes

Fix a large $N\le j$. Put $L=\log N$, $A=L^{1/4}$. Call a string regular through $N$ if its counts satisfy

$$
\max_{i\le N}|Q_i-pi|\le A\sqrt N,\qquad
 |Q_t-Q_i-p(t-i)|\le L^{3/4}\sqrt{t-i}
       \quad(0\le i<t\le N).
\tag{11}
$$

Use the analogous definition for $P_i$. For two regular strings $\log(2+|\zeta_i|)\ll A\sqrt N$ uniformly through $N$. Indeed $e_i\ge pi-A\sqrt N$ and each term in $C_i,C'_i$ is at most $2^i3^{A\sqrt N}$, by $3^p=2$.

For fixed terminal $(r_N,\zeta_N)$ the total square-root word weight $\sqrt{\mathbb P(u)\mathbb P(v)}$ of pairs with at least $M$ differences is at most $\gamma^M$, where $\gamma=2\sqrt{pq}<1$. Run (10) backwards. At an even carry the two possible equal pairs have total weight $p+q=1$. At an odd carry the two possible unequal pairs have total weight $\gamma$. Dividing the latter weights by $\gamma$ makes the outgoing weight sum at most one at every node. Restore the factors along each path. Summing over at most $(2N+1)\exp(O(A\sqrt N))$ terminal states and applying (9) to each prefix pair shows that with $M=\lceil K A\sqrt N\rceil$ for a large fixed $K$, the regular mass with more than $M$ differences is $O(e^{-c A\sqrt N})$ for some $c>0$.

Prescribe the positions of at most $M$ differences and the first-side bit at each of them. The second string is obtained from the first by flipping these bits. The prescribed signs of the differences fix every $r_i$. Between differences $r_i$ is constant. In an agreement interval with $r_i\ne0$, at least one of the two strings $11$ and $01$ is impossible on each next two-bit block. The necessary first divisibilities are $3\mid 2\zeta_i+a_i^*-b_i^*$ or $3\mid4\zeta_i+a_i^*-b_i^*$ respectively, and $3\nmid a_i^*-b_i^*$. Thus each disjoint trial costs a factor at most $1-\min(p^2,pq)<1$ in first-string probability. The starts of the trials are fixed by the prescription. If there are $b$ such agreement positions, there are at least $b/2-M-1$ trials. Union over at most $2^M(N+1)^{M+1}$ prescriptions and use (9) on the first string. Except for mass $O(e^{-c' M L})$ we may assume $b\le K' M L$ with $K'$ a sufficiently large fixed constant.

### 4.3. Determining an unknown length from the next interval

Separate the unequal positions, leaving at most $M+1$ agreement intervals, possibly empty. Call an interval long if $r_i=0$ throughout and its length is at least $l=\lceil L^4\rceil$. For the counting from here on we no longer fix the prescription of Section 4.2. The remaining positions, including unequal bits, number $O(M L^4)$ by Section 4.2. A long interval of length $g$ with $Q$ ones and entering carry $z\ne0$ ends with carry $2^g z/3^Q$. By (11), $Q\ge pg/2$ for large $N$. Hence $Q\le v_3(z)$, so $g\ll A\sqrt N$ by the size bound on the carry. Here $v_3$ denotes the exponent of three.

Suppose there is a next long interval and the intervening stretch has length $a'\le L^5$. Its two strings $w,w'$ have equal count $J$ because the relative count is zero at both ends. They differ somewhere. With $C(w)$ the outside-first numerator of Section 4.1, put $D'=C(w)-C(w')\ne0$, by the uniqueness in Section 2 applied in reversed order. If $z'$ is the carry entering the next long interval, (10) gives

$$
3^J z'=2^{a'+g}z/3^Q+D',\qquad 3^H\mid z',
\qquad H=\lfloor pl/2\rfloor .
\tag{12}
$$

For each term of $C(w)/3^J$ or $C(w')/3^J$, its power of two comes from the remaining length and the denominator from the remaining ones including this one. By (11) on this suffix its log size is bounded above by $O(1+L^{3/4}\sqrt{a'})$. Summing at most $2a'$ terms gives $\log(1+|D'|/3^J)=O(L^{13/4})=o(l)$. Thus $v=v_3(D')\le J+o(l)$ and $J+H-v\ge H/2$ for large $N$. The two terms on the right of (12) must have equal valuation. Consequently

$$
Q=v_3(z)-v,\qquad
2^{a'+g}\frac{z}{3^{v_3(z)}}
       \equiv-\frac{D'}{3^v}\pmod {3^{J+H-v}} .
\tag{13}
$$

For fixed entering carry and fixed intervening strings, (13) determines $Q$ and allows at most one $g\in[0,N]$. The order of two modulo $3^t$ is $2\cdot3^{t-1}$ by $v_3(4^k-1)=1+v_3(k)$ for positive $k$ (cube repeatedly and factor the remaining power prime to three). For $t\ge H/2$ that order exceeds $N$.

### 4.4. Counting without paying for the unknown positions

Call a long interval large when $g\ge R=\lfloor N/(4(M+1))\rfloor$. For large $N$ this exceeds $l$. Shorter long intervals occupy at most $N/4$ positions and positions outside all long intervals occupy $o(N)$. Thus at least $N/2$ positions lie in large intervals. By the length bound there are at least $c_1\sqrt N/A$ such intervals. A long interval is exceptional if it is the last or is followed by a stretch longer than $L^5$. There are at most $1+O(M/L)=o(\sqrt N/A)$ exceptions.

Record the number of unequal positions and the types of the successive agreement intervals (outside, long but smaller than $R$, large). Record the lengths of all outside intervals. Their sum is at most $C_2 M L^4$ for a fixed $C_2$, so the number of choices is at most

$$
(M+1)3^{M+1}
 \binom{\lceil C_2ML^4\rceil+M+1}{M+1}
   \le \exp(O(M\log L)).
$$

The stretches between long intervals now have known lengths and known relative positions of all flipped bits. Record also each exceptional long length. The extra factor is at most $(N+1)^{1+O(M/L)}=\exp(O(M))$. We have not specified any actual bit values.

For one description, sum first-string probabilities. The initial stretch costs at most one. At a nonexceptional long interval the past fixes $z$. For each possible first-side string $w$ of the following stretch, the flip positions determine $w'$. Equations (12)–(13) either rule out the pair or fix the preceding $g,Q$. Thus the total weight of the interval and this stretch is at most

$$
\mathbb P\{\operatorname{Bin}(g,p)=Q\}\,\mathbb P(w).
$$

This is a sum over concatenations of fixed lengths for each choice of $w$. It makes no independence assumption at a boundary selected by later letters. Summing over $w$ costs at most one, or at most $O(R^{-1/2})\le N^{-1/5}$ for large intervals. An exceptional interval has fixed length and costs at most one including the following stretch. More formally, at each stage bound the total continuation weight after the stretch by its supremum over all feasible entering states and remaining lengths. Induction backwards then multiplies the displayed bounds. Multiple descriptions or parsings only increase this upper estimate.

At least $c_1\sqrt N/(2A)$ large intervals pay the factor $N^{-1/5}$. Thus the total first-string probability is at most

$$
\exp\left(O(M\log L)-\frac{c_1\sqrt N\,L}{10 A}\right)
 \le \exp(-c_2\sqrt N\,L^{3/4}).
$$

Here $M=O(\sqrt N\,L^{1/4})$. Use (9) for the first string and add back the two exceptional masses from Section 4.2. Uniformly for $j\ge N$, the $\Lambda$-mass of pairs regular through $N$ is $O(\exp(-c_3\sqrt N))$.

### 4.5. Finding a common regular scale

Put $J_0=\lfloor\log_2 j\rfloor$ and test $N=2^b$ for $\lceil J_0/2\rceil\le b\le J_0$. For one independent string, the probability of any violation of the interval bound in (11) on these scales is $O(e^{-c_4 J_0^{3/2}})$ by the centered Bernoulli exponential bound and the union bound over at most $(J_0+1)j^2$ intervals.

For the first inequality in (11), split at the powers of two. Let $Z_i$ be the maximal absolute centered partial sum from the start of block $(2^{i-1},2^i]$, divided by $2^{i/2}$, with bit one as block zero. They are independent with $\Pr(Z_i>x)\le2e^{-2x^2}$. Indeed the log moment generating function of a centered Bernoulli step is bounded by $t^2/8$ because its second derivative is at most $1/4$. Stop the associated exponential supermartingale at a first crossing in each direction and optimize the parameter, using block length at most $2^i$. Thus $\sup_i\mathbb E e^{c Z_i^2}<\infty$ for some $c>0$.

The normalized maximum $V_b$ through $2^b$ is bounded by $\sum_{i=0}^b2^{-(b-i)/2}Z_i$. Weighted Cauchy–Schwarz followed by summation gives

$$
\sum_{b\le J_0}V_b^2\le(1-2^{-1/2})^{-2}\sum_{i\le J_0}Z_i^2.
$$

Failure on at least $J_0/5$ tested scales forces the last sum to exceed a constant times $J_0^{3/2}$, with probability $O(e^{-c_5J_0^{3/2}})$ by the independent exponential moments. Apply (9) to discard both bad events on each side. Since fewer than $2J_0/5$ tested scales can fail between the two strings, there is a common regular scale. The Section 4.4 bounds summed over these scales are smaller than the deletion error, since $N\ge2^{J_0/2}$. This proves $D_j^*\ll\exp(-c_6(\log(j+2))^{3/2})$, hence Lemma 4. $\square$

## 5. The cost of a competing word

All applications of Lemma 4 compare two possible final chronological bits. A chronological word with $j$ ones fixes the final class $C_w/2^{|w|}$ modulo $3^j$. Reading its bits backwards shows that its probability is included in $a_{b,j}(z)$ for the final bit $b$ and that class $z$. At a fixed length the events for distinct words are disjoint on the generating strings, even if their ternary classes coincide.

### 5.1. A suffix with the same count as the rival

Consider a chronological piece of length $l\ge1$, count $j\ge1$, starting at walk height $H\ge0$ and ending at $x=H+j-pl>0$. Require intermediate heights to be nonnegative. Suppose a rival with the same count, opposite final bit and the same ternary class modulo $3^j$ has gain at least $3^x$. Its length $t$ and the marked offset satisfy

$$
x\le j,\qquad t\le l-H/p,\qquad C_w/3^j\le (l/3)3^H.
\tag{14}
$$

The first two inequalities compare the gains. For the third, the contribution of a one at position $i$ to $C_w/3^j$ equals $2^{i-1}/3^{1+j(w_{1:i-1})}$. The height just before that one bounds it by $3^H/3$.

For fixed $l,j,H$, class $z$ and final bit $b$, at most $1+(l/3)3^H$ marked words qualify. Their distinct offsets are congruent modulo $3^j$ and satisfy (14). If any qualifies, one rival in the cell has probability at least $3^{aH}$ times the probability of each marked word by (4). Thus their total weight is at most both $a_{b,j}(z)$ and $(1+l)a_{1-b,j}(z)$, using $a>1$. Taking the geometric mean and summing gives at most $2\sqrt{1+l}\,D_j^*$. For $l\le2j$ this is $O_B((1+l)^{-B})$ for every $B>0$. For $l>2j$ the marked count alone has exponentially small probability by $p>1/2$. These bounds are uniform in the entering height.

At a positive marked prefix of length $i$, if the rival uses between one and the marked number of ones, take the shortest marked suffix containing that many ones. It satisfies the preceding conditions, with $H$ the height before the suffix. This choice uses no information about the initial ternary coordinate.

### 5.2. More ones than the whole prefix

Fix a positive marked prefix $w$ of length $i\ge1$, count $j>pi$, class $z$ and last bit $b$. A rival with $j+k$ ones, $k\ge1$, can be legal only in this same $j$-trit class. Conditional on $w$, the endpoint is Haar within the class, so any particular such rival has probability $3^{-k}$ of legality if compatible. Its bit weight is at least $C^{-k}\mathbb P(w)$ when its gain is at least the marked gain. For any one length the sum of probabilities of these opposite-bit rival words is at most $a_{1-b,j}(z)$. There are at most $1+(j+k)/p$ lengths, since their gain is at least one. Summing over $k\ge1$ using $C<3$ bounds the conditional probability of any such rival by

$$
\min\left(1,\frac{C_3(1+i)a_{1-b,j}(z)}{\mathbb P(w)}\right)
$$

for an absolute $C_3$. At most $1+i/3$ positive marked words occur at fixed $i,j,z,b$ by the offset argument with $H=0$. After multiplication by the respective marked probabilities and summation in the cell, the mass is bounded by the smaller of $a_{b,j}(z)$ and $C_4(1+i)^2a_{1-b,j}(z)$. Let $E_i^+$ be the event that the path is positive through $i$ and there is a legal rival with the opposite last bit, at least the marked gain and strictly more ones. The geometric mean bound, Lemma 4 and summation over $pi<j\le i$ yield

$$
\mathbb P(E_i^+)\ll_B(1+i)^{-B}
\tag{15}
$$

for every $B>0$. No independence between rival words is needed.

## 6. Localizing the competition at the two ends

Fix $y>0$ in $\mathbb Z-pn$, and require a positive bridge $S_i>0$ for $1\le i\le n$ with $S_n=y$. Write $K=\lfloor n/3\rfloor$. For a ternary point $Z$, let $G_j(Z)$ be the maximum gain over legal words of at most $j$ odd steps, including the empty word. This depends only on its first $j$ trits. It is a finite maximum, since a nonempty word with gain at least one has length at most $j/p$.

Test $A_K$ at the entrance. At the exit read the last $K$ bits backwards, from outside inwards. If $j$ of them are ones, they determine $Y_n\bmod3^j$ and we test $G_j(Y_n)<3^y$. Both tests are necessary on $A_n$. In the exit test a tie is impossible since $j\le K<pn<j(w_{1:n})$.

### 6.1. The cost of truncation

The probability of passing both tests on the bridge but failing $A_n$ is $O((1+y)n^{-2})$. To prove this, take the first failure at $i>K$. The rival is nonempty because $S_i>0$, and has opposite final bit. If it uses more ones than the marked prefix, (15) summed over $i>K$ suffices. Otherwise let $l$ be the length of the suffix in Section 5.1. If $l+n-i\le K$, continuing the rival by the remaining marked letters gives an improvement at $Y_n$ using at most the last $K$ letters' count of ones. By unique factorization its gain must then be strictly greater than $3^y$. This contradicts the exit test.

For fixed $i,l$ and rival count $j\le l$, the marked height at $i$ is at most $j$ by (14), and the height $H$ at $i-l$ is at most $j+l$. Sum the positive prefix probabilities over these entering heights by (5), at cost $O((1+l)^2(1+i-l)^{-3/2})$, including the empty prefix. From date $i$ the kernel to $y$ costs $O((1+l)(1+y)(1+n-i)^{-3/2})$, including a zero length continuation by enlarging the constant. Between them apply the uniform suffix bound. Absorbing the sum over $j$ and all powers of $l$ using $1+i\le(1+i-l)(1+l)$ gives the bound

$$
C_B(1+y)(1+l)^{-B}(1+i)^{-3/2}(1+n-i)^{-3/2}
$$

for any prescribed $B>0$. Here $i>K$ and either $l>K/2$ or $n-i>K/2$. In the latter case the product of the last two factors is $O(n^{-3})$ at each of at most $n$ dates. In the former case summing $(1+l)^{-B}$ for $l>K/2$ costs $O(n^{1-B})$, and the sum over $i>K$ of the last two factors is $O(n^{-3/2})$. Take $B=4$. These are unconditional probability estimates, so there is no division by a potentially small bridge probability.

### 6.2. The two first-failure measures

The following measures are formed before conditioning on a bridge. Write $P_0=\mathbb P(A_0)\delta_0$. For $i\ge1$, let $P_i(dx)$ be **minus** the probability of a positive prefix through $i$ whose first failure of the entrance test occurs at $i$, with $x=S_i$. Include the initial independent Haar input. For the exit read a fresh word from outside inwards, denoting its partial heights by $S'_l$ and counts by $j_l$. Write $Q_0(y,dz)=\delta_y(dz)$. For $l\ge1$ put $Q_l(y,dz)$ equal to minus the probability of the event

* $y-S'_a>0$ for $1\le a\le l$,
* the nested tests $G_{j_a}<3^y$ first fail at $a=l$,

recording $z=y-S'_l$. The truncated tests on a positive bridge are the sums of these signed indicators through $K$ at the corresponding ends. The first entrance condition at zero is retained in this convention.

For any fixed nonnegative integer $d$ we claim

$$
\begin{aligned}
\int(1+x)^d\,d|P_i|&\ll_d (1+i)^{-3/2},\\
\int(1+z)^d\,d|Q_l(y)|&\ll_d (1+y)^{d+1}(1+l)^{-3/2}.
\end{aligned}
\tag{16}
$$

At the entrance (15) absorbs the factor $(1+i)^d$. For a smaller or equal count repeat the prefix and suffix bounds of Section 6.1, omitting the final kernel and using $x\le l$ for a suffix of length $l$. The summable powers of $1+l$ absorb the moment.

For the exit, a new failure requires that the latest reversed bit is a one. An offending inverse word must have exactly $j_l$ odd inverses, because all smaller counts were tested. It can be stopped on reaching that count, as trailing even inverses only lower the gain. Compare it with the actual reversed prefix and delete their common initial $k$ inverse steps. The two stopped words both end on a one and have equal counts, so neither is a proper prefix of the other. They cannot be identical by the strict barrier. The two remaining pieces therefore have different first inverse bits and the same positive count $j\le b=l-k$.

Write $x=y-S'_k$. The rival's remaining gain is at least $3^x$, so $0<x\le j$. Run the marked remainder chronologically towards the split. It starts at $z=x-j+pb>0$ and finishes at $x$, with all intermediate heights positive by the reversed barrier. Both pieces prescribe the same $j$ trits after removal of the common inverses, and now have opposite final chronological bits. Thus (14) and Section 5.1 apply for each $x,b,j$ with $z$ fixed. This application holds for every fixed initial reversed segment, since any further tests can be discarded. The total weight of possible remainders is $O_B((1+b)^{-B})$ after summing $j\le b$. Since $z\le2b$, the moment is harmless. Summing over $0<x\le b$ in the reflected kernel from $y$ gives $O((1+y)(1+b)^2(1+k)^{-3/2})$, valid also at $k=0$. Sum over $b+k=l$, using $1+l\le(1+b)(1+k)$ and taking $B>d+6$. This proves (16), with the $l=0$ term covered directly.

### 6.3. Summing the middle of the bridge

The probability of both shortened tests and the positive bridge to $y$ is exactly

$$
\sum_{i,l=0}^K\iint K_{n-i-l}(x,z)\,P_i(dx)\,Q_l(y,dz).
\tag{17}
$$

Indeed expand the product of the two signed indicators on that bridge. The first and last pieces then use disjoint letters. The first also uses the independent input trits, and the second fixes $z$ as the required end of the middle piece. The missing lattice condition in applications of a continuous local limit could cause an error here. In (17) it holds exactly because $z-x\in\mathbb Z-p(n-i-l)$.

Set

$$
c_{\rm in}=\sum_{i\ge0}\int R_-(x)P_i(dx),\qquad
B(y)=\sum_{l\ge0}\int R_+(z)Q_l(y,dz).
$$

Both series converge absolutely by (5) and (16). Multiplying (17) by $n^{3/2}$ and using (6) gives

$$
n^{3/2}\mathbb P(A_n,S_n=y)=c_0 c_{\rm in} B(y)
          +O((1+y)^8/\sqrt n).
\tag{18}
$$

Here are the error estimates. The central length is at least $n/3$. Thus the error in (6) summed in (17) costs $O((1+y)^8/\sqrt n)$ by (16) with $d=7$, since $1+x+z\le(1+x)(1+z)$. Replacing $(n/(n-i-l))^{3/2}$ by one in the main term costs $O((1+y)^2/\sqrt n)$, by the bound $O((i+l)/n)$ on the difference and $\sum_{i\le K}i(1+i)^{-3/2}=O(\sqrt n)$. Extending both main sums to infinity has the same error by the summable tails in (16). Section 6.1 adds $O((1+y)/\sqrt n)$ after rescaling. All bounds are uniform on the stated lattice. For (18) it suffices to take $0<y\le n(1-p)$.

By the cylinder probabilities in (8) the first series is precisely the probability, under $\mathbb P_0^\uparrow$ and independent Haar input, of passing the entrance test forever. The second equals $R_+(y)$ times the probability under $\mathbb P_y^\downarrow$ that no finite legal inverse word achieves gain at least $3^y$. Indeed the number of ones tends to infinity and all such words are eventually tested. In particular $0\le B(y)\le R_+(y)\ll1+y$. To control the one-sided limits of this probability, we next treat the supremum over the entire inverse tree.

## 7. The terminal measure and a positive set of minimal gains

In this section the code is read from outside inwards. Write $S_j$ for its height, $Z$ for its ternary value and $A=\sup_{j\ge0}S_j$. Let $m_y=R_+(y)\mathbb P_y^\downarrow$ for $y\ge0$. Under this law the supremum is attained since $S_j\to-\infty$ by (8). For $0<y<z$ we have

$$
m_y=m_z|_{\{A<y\}},\qquad m_0=m_z|_{\{A=0\}} .
\tag{19}
$$

To check the first equality on a cylinder, restrict the $m_z$ integral by $S_j<y$ through a finite date $N$ beyond the cylinder. By (8) it equals the integral on the cylinder under $m_y$ of $R_+(z-S_N)/R_+(y-S_N)$. The ratio is bounded by (5) and tends to one almost surely by the increment bound there. Apply bounded convergence on one side and continuity from above on the other. At zero require strict negativity after the initial time, which excludes no equality at positive dates since $p$ is irrational. This proves (19). Let $m_\infty$ be the increasing limit of $m_y$ along positive integers. The restrictions in (19) persist in the limit.

Every actual reversed prefix is legal at $Z$. Hence $A\le\log_3 G(Z)$. We will show that $G$ is attained $m_\infty$-almost everywhere and

$$
m_\infty\{G=1,\ Z\equiv-2\bmod81\}>0.
\tag{20}
$$

Haar statements alone do not imply (20), because these conditioned laws on codes can project to singular measures.

### 7.1. A bound for typical ternary cells

Fix $y\ge0$. Up to sets of arbitrarily small probability under $\mathbb P_y^\downarrow$, we may restrict to a set $E$ of strings so that at every depth $j\ge1$ each residue $z$ satisfies the following bound.

$$
\mathbb P_y^\downarrow(E,\ Z\equiv z\bmod 3^j)
       \le C_E C^{-j}\exp(-c_7 j^{1/8}),
$$

where $C$ is from (4) and $c_7>0$. Here the estimate concerns the restricted probability, with no renormalization.

To prove this, under independent $p$-bits decode the first bit from a $d$-trit cell by choosing the larger of its two masses $a_{b,d}$. The error is at most $D_d^*$ since the minimum of two numbers is at most their geometric mean. After a correct zero, multiplying the observed value by two leaves the same depth. After a correct one, subtract one from twice that value and divide by three, losing exactly one trit. Use arbitrary default outputs on incompatible observations.

Take $b_j=\lfloor j^{1/16}\rfloor$. For large $j$, attempt to decode through the $(j-b_j)$th one, stopping after $2j$ bits if necessary. With independent bits the probability of an error before this stop is at most $2j\sup_{d\ge b_j} D_d^*$. At each possible first error compare with the rule applied after the **true** prefix, without requiring any previous estimates correct. Given that true prefix the tail is fresh and the available depth is fixed. By Lemma 4 this bound beats every inverse power of $j$. The probability of fewer than $j$ ones by $2j$ is exponentially small since $p>1/2$. On the complementary event the input cell and the whole test are determined by the first $2j$ bits. Thus both failure estimates transfer to $\mathbb P_y^\downarrow$ with at most a factor $O_y(1+j)$ by (8).

Summability implies eventual correctness almost surely. The stop $\tau$ at the $(j-b_j)$th one is then between $j-b_j$ and $2j$. The escape estimate following (8) gives $S_\tau\le-c_8 j^{1/8}$ eventually for a fixed $c_8>0$. On the event where both conclusions hold for every $j$ above a fixed threshold, a given cell can come from only one decoded prefix through that stop. Its probability under the conditioned law is at most

$$
O_y(1+j)\, C^{-(j-b_j)}3^{-a c_8 j^{1/8}}
$$

by (4) and (8). Absorb $C^{b_j}$ and the polynomial into the exponential, and adjust $C_E$ at the finitely many earlier depths. The threshold can be chosen to retain arbitrarily high probability. This proves the claim.

At most $C^j$ residues at depth $j$ allow a word with $j$ odd inverses and gain at least one. Stop an inverse word immediately at its $j$th odd inverse. This increases or preserves gain and leaves a prefix-free family. By (4) each such stopped prefix has probability at least $C^{-j}$ and determines one cell. The claim makes the sum over $j$ of their union probabilities on $E$ finite. Thus almost surely only finitely many odd counts can yield such a gain. For each count only finitely many lengths are possible. Taking $y$ through the integers proves attainment and finiteness $m_\infty$-almost everywhere.

### 7.2. First obtain good Haar cells

For Haar input the probability of any legal gain above $t\ge1$ is at most $t^{-2}$. Indeed consider words read in inverse order stopped at their first crossing of $t$. A word of $j$ ones has legal Haar mass $3^{-j}$. Its probability under independent bits with one probability $3/4$ is $3^{-j}g^2$. Sum the legal masses by the union bound and use the prefix-free property under these auxiliary bit weights. This is the first-crossing estimate of [1].

Condition Haar on $Z\equiv-2\bmod81$. Group each succession of $e-1$ even inverses and one odd inverse into the map $Z\mapsto(2^eZ-1)/3$. Its gain is $3/2^e$. The first gap must be even. If it is two, the resulting value is a multiple of three, so no further odd inverse is possible. If it is at least four, every gain through the fourth odd inverse is bounded by $(3/16)(3/2)^3<1$ after the first gap, and initial even inverses give no improvement.

For words stopped precisely on the fourth odd inverse, the sum of squared gains is at most

$$
\left(9\sum_{\substack{e\ge4\\e\ {\rm even}}}4^{-e}\right)
       (12/5)^3=\frac3{80}(12/5)^3=\frac{324}{625}<1 .
$$

At each later unit the parity of the next gap is prescribed, and $9\sum_{e\ {\rm odd},\,e\ge1}4^{-e}=12/5$ bounds either parity sum. Each compatible four-gap word takes conditional Haar on this entire class to Haar under inversion, since the word's legal class has depth four. After gain $g<1$ the chance of ever improving past one is therefore at most $g^2$ by the first-crossing estimate. The union bound proves that the set $U$ of points in this class with $G=1$ satisfies $\mathfrak m(U)>0$.

### 7.3. Passing to the conditioned terminal law

Fix $J\ge4$. Select a depth-$J$ class according to Haar restricted to $U$ and normalized. Each has probability at most $3^{-J}/\mathfrak m(U)$. For each class of positive probability choose one legal inverse word stopping at its $J$th odd inverse. This is possible for every unit by repeatedly choosing $e\ge1$ with $2^e Z\equiv4\bmod9$, then applying $(2^e Z-1)/3$ to obtain another unit. Two has order six modulo nine and generates the units. Take one representative to construct the word. Its legality depends only on the class. All nonempty inverse prefixes have gain strictly below one by membership of the class in the selection, since these gains cannot equal one.

Append to this outside-first word an independent tail of law $\mathbb P_0^\downarrow=m_0$. The resulting code law is absolutely continuous with respect to $m_0$. Indeed for a fixed selected word ending at height $-d<0$, its prefix probability under $m_0$ is positive by (8), and the conditional continuation law there is $\mathbb P_d^\downarrow$. Equation (19) gives $m_0\ll\mathbb P_d^\downarrow$. The finite mixture preserves absolute continuity.

Restrict the independent tail to a set $E$ from Section 7.1 of probability at least $1/2$, fixed independently of $J$. A depth-$(J+l)$ cell determines the selected depth-$J$ class, hence its chosen word, and then at most one depth-$l$ tail cell by the affine map of that word. The probability on this restricted ensemble of any improvement after more than $J$ odd inverses is at most

$$
\frac{C_E}{\mathfrak m(U)}
  \sum_{l\ge1} C^{J+l}3^{-J} C^{-l} e^{-c_7 l^{1/8}}
   \ll_E (C/3)^J .
$$

The count of possibly improving cells was proved in Section 7.1. No improvement with at most $J$ odd inverses is possible since every chosen class intersects $U$. For large $J$ the bound is less than $1/2$, leaving positive mass with $G=1$ in the prescribed four-trit class. Absolute continuity gives (20) already under $m_0$.

Finally, attainment, (19) and $A\le\log_3 G$ identify the series in (18) as

$$
B(y)=m_y\{G<3^y\}=m_\infty\{G<3^y\},
\qquad 0<B(0+)\le B(y)\ll1+y .
\tag{21}
$$

Here $B(0+)=m_\infty(G=1)$ by continuity from above inside the finite measure $m_1$, and this mass is positive by (20). The strict inequality defining $B$ makes it left continuous. At any positive integer $k$ there is no atom at $G=3^k$, since an attained gain $3^j/2^d$ cannot equal $3^k$ for a nonempty word. Thus $B$ is continuous at every positive integer.

## 8. The leading coefficient and the individual times

**Proof of (1).** By (3) and (4) sum (18) against $\rho^n r^y$ on the possible positive heights $y=y_n+l$, $l\ge0$ integral. The polynomial error sums uniformly since $0<r<1$. Extending the main sum above $(1-p)n$ costs an exponentially small tail by (21). Thus (1) holds with

$$
\Phi(y)=c_0 c_{\rm in}\sum_{l\ge0} r^{y+l}B(y+l)
\qquad(0<y\le1)
\tag{22}
$$

and periodic extension. The series is bounded above uniformly and has positive lower bound before multiplication by $c_0 c_{\rm in}$, by (21). If $c_{\rm in}$ were zero, (1) would contradict $d_n\gg \rho^n(n+1)^{-3/2}$ in [1]. This proves $c_{\rm in}>0$ without a separate change of starting point.

Take the limits inside the series using the summable majorant $O((2+l)r^l)$. Continuity at each positive integer cancels all terms except the first in the difference, giving

$$
\Phi(0+)-\Phi(1-)=c_0 c_{\rm in}\,m_\infty(G=1)>0 .
$$

The fractional parts of $pn$ are dense by irrationality of $p$. Subsequences tending to the two ends of $(0,1)$ therefore give different limits in (1). $\square$

**Proof of (2).** We first justify retaining a fixed residue in the local limit. Let $U_4$ denote the class $-2\bmod81$. For $1\le y\le2$ in the attainable lattice, the corresponding assertion is

$$
n^{3/2}\mathbb P(A_n,S_n=y,Y_n\in U_4)
   =c_0 c_{\rm in}\,m_y\{G<3^y,\ Z\in U_4\}+o(1)
\tag{23}
$$

uniformly in $y$. We supply the truncation argument because applying an unmarked asymptotic after conditioning could change the error.

Fix a positive integer $M$. Use just the entrance and exit tests of length $M$ and the bridge condition. For $M\le K$ their rescaled probability differs from the length-$K$ version by $O((1+M)^{-1/2})$, uniformly in these $y$. Indeed the tests are nested, so the error is the difference of the two unmarked probabilities. In (17) bound the terms with $i>M$ or $l>M$ by absolute values, using (5), (16) and $n-i-l\ge n/3$. This bound also applies after intersecting with any observation. Section 6.1 adds $O(n^{-1/2})$ for the difference to $A_n$.

Require at least four ones in the reversed length-$M$ block. Failure costs $O((1+M)\Pr(\operatorname{Bin}(M,p)<4))$ in rescaled bridge mass by applying (5) from zero to the remaining height $y-S'_M\le2+M$. The same bound follows from (8) in the terminal measure. On success, the four trits are determined by those letters. For fixed $M$, sum over the two length-$M$ blocks and use (6) in the middle of length $n-2M$. The scaled main term is $c_0$ times the product of the entrance probability of $A_M$ under $\mathbb P_0^\uparrow$ with independent initial Haar input and the terminal $m_y$-mass of passing through $M$ with the required bits and residue. The error tends to zero uniformly as $n\to\infty$ for fixed $M$, because the block heights are bounded by $2+M$. By (16), (8) and (5), the entrance and exit first-failure tails after $M$ cost $O((1+M)^{-1/2})$ for $y\le2$. Sending $M$ to infinity proves (23).

Choose $y=1+y_n$. This is attainable for large $n$. By (19)–(20) the measure in (23) is bounded below by a fixed positive number. Returning to fair bits costs $\rho^n r^y\ge\rho^n r^2$. Prescribe one more marked bit, even, at an independent factor of $1/2$. The joint transfer in Section 2.2 now gives a set of natural density $\gg \rho^n n^{-3/2}$ with $H(b)>n$, the specified positive prefix, and $Y=T^n b$ even and congruent to $-2\bmod81$.

On these prefixes $3<3^y<9$. For fixed $n$ the finitely many offsets are bounded, so $3b<Y$ and $Y+2\le10b$ for all sufficiently large starts in this set. The integer

$$
z=\frac{8(Y+2)}{81}-1
$$

is positive there and $z+1\le80b/81$. Because $Y+2$ is divisible by both two and 81, $z+1$ is divisible by 16. For odd $v$, $T(v)+1=3(v+1)/2$. Four odd steps therefore give $T^4z+1=81(z+1)/16=(Y+2)/2$, so $T^4z=Y/2=T^{n+1}b$. The earlier gains exceed one and offsets are nonnegative. Also $Y/2>3b/2$, so $H(b)=n+1<D(b)$. Removing finitely many starts for fixed $n$ leaves the density unchanged. The upper bound follows from $d_n$, and existence of the individual density from $d_n-d_{n+1}$. This proves (2). $\square$

In particular

$$
\operatorname{dens}\{H=n+1\}
=\frac{\rho^n}{n^{3/2}}\left(\Phi(y_n)-\rho\Phi(y_{n+1})+O(n^{-1/2})\right).
$$

The two terms in the leading difference stay separated by a positive amount along all sufficiently late phases by (2), since the rescaled error tends to zero. The proof obtains this separation by constructing contacts at the specified date, independently of any continuity assumption on the phase function away from the integers.

## 9. Two ways of reading four consecutive bits

We next prove the Fourier estimates that move (1) and (2) to growing times in an actual sample. Write $\mathrm e(t)=e^{2\pi i t}$ and $\beta_w=C_w/2^{|w|}$. In a congruence, invert any denominator prime to the modulus. Let $U_w=-3^{-j(w)}C_w\bmod2^n$ be the parity class of a chronological length-$n$ word.

### 9.1. What a switch changes

Select disjoint groups of four consecutive bits. A record keeps all letters except that at selected groups it identifies the two patterns $1101,1110$ (written chronologically), recording one shared symbol. All group counts remain known. Under either independent bit law, given the record, each such symbol has an independent fair choice of its two realizations. Both patterns have strictly positive partial gain heights measured from their entrance since $3p<2$. Thus positivity through the whole word, a constant lower barrier including time zero, and the final count are all recorded.

The two four-bit offsets have numerators $23$ and $19$ over $16$. Suppose there are $s$ earlier bits with $A$ ones and $t$ later bits with $B$ ones. Then the absolute changes, up to sign in the relevant group, are

$$
\Delta U_w=2^{s+2}3^{-A-3}\pmod {2^n},
\qquad
\Delta\beta_w=3^B2^{-t-2}\quad\text{in }\mathbb Z_3 .
\tag{24}
$$

Indeed the change of the whole numerator is $4\cdot2^s3^B$. The two formulas follow by division. Changes for several switches add because all the intervening counts are fixed.

At a source frequency $f$ the argument in turns for the character of $2^{-n}[3^{-e}(U_w-z)]_{2^n}$ changes by

$$
f3^{-A-3-e}/2^{n-s-2}\pmod1 .
$$

Here $[\,\cdot\,]_M$ denotes reduction to $[0,M)$, and the integer $e\ge0$ will prescribe an input progression modulo $3^e$. At an output frequency $f$ modulo $3^l$ the character of $\beta_w$ changes in turns by $f2^{-t-2}/3^{l-B}$, taken to be zero when $l\le B$. Averaging either switch gives modulus $|\cos(\pi u)|$ if $u$ is the change in turns. The controlling quantities therefore evolve from the initial end for the first character and from the terminal end for the second.

### 9.2. A common estimate for the two directions

Here is the precise random calculation used in both directions. Let $k_i$ count ones in independent four-bit groups with bit probability $\theta$ and $A_i=\sum_{j<i}k_j$, indexing groups from zero. In the output direction read the groups in reverse order, still spelling a group chronologically. With distinct primes $P,Q$ define the exponents $d_i,b_i$ by the following table. Initial exponents $b_0\ge0$, $d_0\ge1$ are integers.

| Direction | $P$ | $Q$ | $d_i$ | $b_i$ | $\theta$ |
|---|---:|---:|---|---|---|
| Source | 2 | 3 | $d_0-4i$ | $b_0+A_i$ | $p$ |
| Output | 3 | 2 | $d_0-A_i$ | $b_0+4i$ | $p$ or $1/2$ |

Take consecutive vertices $0,\ldots,m-1$, each immediately **before** its group is drawn. In the source case assume $d_{m-1}\ge1$ and $2^{d_{m-1}}\nmid f$. In the output case assume $3\nmid f$ and use the event $\mathcal P=\{d_{m-1}\ge1\}$, with $\mathcal P$ automatic for the source. At positive precision define

$$
r_i=\operatorname{center}_{P^{d_i}}(fQ^{-b_i}),\qquad
K_i=Q^{b_i}r_i,\qquad D_0=2^{16}.
$$

Center in $(-P^{d_i}/2,P^{d_i}/2]$. Call the vertex small if $D_0|r_i|\le P^{d_i}$ and good otherwise. Let $W$ be the number of good vertices. Let $J$ be the sum of $\log(1+l)$ over maximal runs of consecutive small vertices, where $l$ counts vertices. For zero vertices set both quantities to zero. After loss of precision stop any tests.

**Lemma 9.1 (run estimate).** With absolute positive $\eta,C$, uniformly in the data,

$$
\mathbb E_\theta\!\left[\mathbf1_{\mathcal P}\exp(\eta J-CW)\right]
          \le C(m+2)^C .
\tag{25}
$$

For fixed group counts, at most $\exp(C'(1+u))$ different sequences of consecutive carries are possible when $\mathcal P$ holds and $W+J\le u$. In fact the carry on edge $i$ is the integer

$$
\frac{Q^{b_{i+1}-b_i}r_{i+1}-r_i}{P^{d_{i+1}}}.
\tag{26}
$$

It has magnitude at most $(81+16)/2<49$ and vanishes between two small vertices, since $97/D_0<1$. Thus $K_i$ is constant along a small run. Record $W$, the $W+1$ intervening small lengths including possible zeros, and the carries on at most $2W$ edges touching good vertices. Encode an integer $u'\ge0$ by the binary length of $u'+1$ in unary with a terminator followed by its binary expansion. This gives a description of length $O(1+W+J)$ bits. It explains why a bound on the number of good vertices alone would be insufficient.

The phase constructions and count-crossing idea in [11,12] motivate this calculation. The new requirement in (25) is to pay for **all** the run lengths. Some runs end while the observations used to estimate earlier runs are still in progress. We prove the needed simultaneous bound next.

## 10. Proof of the run estimate

### 10.1. Entry, exit and the elementary cases

Put

$$
H_i=(b_i-b_0)\log_2 Q+(d_i-d_0)\log_2 P,\qquad
L_K=\log_2(D_0|K|)-b_0\log_2 Q-d_0\log_2 P.
$$

Here the heights $H_i$ are local to the run proof, unrelated to the meeting time $H(b)$. Their increments have magnitude at most four. They are centered except in the fair output case, where the mean is positive. At a small entrance $t$, let $K=K_t$, $s=v_Q(r_t)$ and $u=r_t/Q^s$. The label remains congruent to $f$ at all later coarser precisions. Until $b_i>b_t+s$ its candidate $K/Q^{b_i}$ is integral, of size relative to the modulus $2^{L_K-H_i}/D_0$. Thus $H_i\ge L_K$ gives that very small representative, and

$$
 L_K-14<H_i<L_K\quad\Longrightarrow\quad i\text{ is good}
\tag{27}
$$

even after intervening changes of label. In that band the candidate is still strictly inside half the modulus.

For a completed run of length $l$ its exit $e=t+l$ is good. Call this a count exit if $b_e>b_t+s$, taking priority in a simultaneous exit, and otherwise a side exit. In the side case $L_K-4\le H_e<L_K$, since $H_{e-1}\ge L_K$. Count exits are treated in Section 10.2. For side exits under the fair output law the conditional probability of any particular length $l$ is $O(e^{-cl})$, since the height has fallen despite positive mean. This gives a uniformly bounded conditional moment of $(1+l)^\epsilon$ on all such exits for some $\epsilon>0$.

For centered increments put $T_l=\lceil l^{1/8}\rceil$ and $s_e=b_t+s-b_e$. If $H_t-L_K\le8$, the probability at entrance that a run lasts at least $v$ vertices is $O((1+v)^{-1/2})$. The next $v-1$ steps must stay on or above this fixed boundary. The stopped-walk proof of (5) works here with jump bound four and the positive variance of the group increment, shifting the initial height up by one for the non-strict boundary.

For a side exit with $0\le s_e<8T_l$ consider lengths $G\le l<2G$. For the source there are $O(G^{1/8})$ possible count increases $A_e-A_t$. At a fixed increase the width-four exit band permits at most two lengths, since $H_e-H_t=\gamma(A_e-A_t)-4l$. For the output the condition on $s-4l$ gives $O(G^{1/8})$ lengths, with $O(1)$ count possibilities per length by the same band. In either case each prescribed count at a fixed length has probability $O(G^{-1/2})$. Thus the probability on the dyadic range is $O(G^{-3/8})$, giving a bounded conditional moment for any $0<\epsilon<3/8$.

For these cases take factor $(1+l)^\epsilon$ on the completed exits under consideration and one otherwise. Conditional on each entrance its expected value is bounded by a constant $C_1$. Successive entrances and exits are stopping times for the group draws, as each vertex is decided before its draw. Multiplication of these factors divided by $C_1$ per started run has expectation at most one, by conditioning successively and padding unused stages with ones. At most $W+1$ runs start, since any two consecutive ones are separated by a good vertex. Thus if $J_1$ is the sum of the indicated log lengths, the normalized product on $\mathcal P$ is at least $\exp(\epsilon J_1-(1+W)\log C_1)$. This proves (25) for this sum. In the output setting we may stop at a loss of precision and give the product value zero. This only decreases the moment estimates for completed runs.

### 10.2. Count exits and a short observation after the crossing

At an entrance the first time $b_i-b_t>s$ has overshoot $k$ between one and four. We only charge the crossing if it terminates this run. In the source case let $N=s+1$. In the output case the crossing length is deterministic, $l=\lfloor s/4\rfloor+1$, and put $N=l$. Define

$$
u_0=\lfloor\tfrac12\log_Q N\rfloor+1,\qquad
v=\max(0,\lfloor(u_0-4)/8\rfloor).
$$

If there is room to observe $v$ further vertices after $e$, let $G'$ be the number of good ones among them. We claim that for some $\epsilon>0$ the conditional expectation at entrance satisfies

$$
\mathbb E_\theta\!\left[(1+l)^\epsilon e^{-G'}
 \mathbf1_{\{\text{count exit with room and valid precisions}\}}\right]\ll1 .
\tag{28}
$$

We give details for both clocks. Write $d=d_e$. In the source case the first crossing of count $s$ has an exponentially decreasing tail at $l>C_2 N$, by a binomial lower-tail bound. Among shorter lengths the mass outside $|4pl-s|\le C_3\sqrt{N\log(N+1)}$ is $O(N^{-3})$ by the binomial deviation bound and summing over lengths, taking $C_3$ large. Inside this window each $l,k$ has probability $O(N^{-1/2})$, since $4l>s$. In the output case use the count $A_e-A_t$ at the prescribed length $N$. Its central window about $4\theta N$ has the same width and error, and its atoms have the same bound. These upper estimates allow the removal of the requirement that the run stayed small until the crossing.

The preceding small vertex has the same label, so $D_0|u|\le P^{d+4}$. If $D_0|u|>P^{d-4v}$, the possible $d$ occupy at most $4v+5$ integers. Since $d$ specifies the length in the source case and the count in the output case, this costs $O((1+v)/\sqrt N)$ in the window. Otherwise $|u|/P^{d_{e+i}}\le1/D_0$ for $0\le i\le v$. Those precisions are positive even for the largest possible decreases.

Use the unit residue $Z=-uP^{-d}\bmod Q^{u_0}$. For each fixed overshoot the central subprobability of $Z$ is dominated by $O(\sqrt{\log(N+1)})$ times the uniform distribution on one coset specified below.

* For the source, increasing the possible length by one multiplies $Z$ by $16$, which has order $3^{u_0-1}$ modulo $3^{u_0}$. The coset is one nonzero class modulo three.
* For the output, increasing the possible count by one multiplies $Z$ by three. For $u_0\ge3$ this has order $2^{u_0-2}$ modulo $2^{u_0}$. Its subgroup consists of the units congruent to one or three modulo eight, by repeated squaring and $v_2(3^{2^j}-1)=j+2$ for $j\ge1$. Use its coset through the first seed and condition also on the class modulo eight when revealing digits.

These orders are comparable to $\sqrt N$. Each seed is therefore encountered $O(1+\sqrt{\log(N+1)})$ times in the window. The atom bounds prove the stated domination. Bounded $N$ can be absorbed into (28), using the crossing tail for the source.

Fix the subsequent $v$ groups. Their law is fresh at the crossing. Put $l_i=k+b_{e+i}-b_e$ and $d_i'=d_{e+i}$ for $1\le i\le v$, so $l_i\le u_0$ for large $N$. Congruence of the entrance and current labels gives

$$
\frac{Q^{l_i}r_{e+i}-u}{P^{d_i'}}
   \in\mathbb Z,\qquad
\frac{Q^{l_i}r_{e+i}-u}{P^{d_i'}}
   \equiv P^{d-d_i'}Z\pmod{Q^{l_i}} .
$$

At a small vertex this integer has magnitude at most $2Q^{l_i}/D_0$. In the source case select the first crossings of subsequent counts $16j$ for $1\le j\le\lfloor v/16\rfloor$. All occur except with probability $O(e^{-c v})$ by the binomial lower tail. The selected precisions $l_i$ increase by at least 13, including the first jump from precision one. In the output case select $i=4,8,\ldots,4\lfloor v/4\rfloor$. The jumps are at least 14 including the first from precision three.

For the reference uniform seed, conditional on the previous digits, multiplication by the known unit $P^{d-d_i'}$ permutes the uniform lifts of a residue. Thus the necessary condition for smallness has conditional probability at most $4/D_0+2Q^{-13}<1/10$ at each selected precision. To bound the discount from above use factor one whenever the necessary condition holds and $e^{-1}$ otherwise. The factors so obtained depend only on digits already revealed. Their expected product is at most $(1/10+9e^{-1}/10)$ raised to the number of tests. Restoring the seed domination and the future count exception costs at most $O(\sqrt{\log(N+1)}e^{-c'v})$. In the central range this and the preceding boundary case give a power saving in $N$, since $v$ grows as a positive multiple of $\log N$. Taking $\epsilon$ smaller than that saving, and adding the tails, proves (28).

Search successively from the first small vertex. At a side exit restart after the good vertex. At a count exit with room take the factor in (28), observe its $v$ vertices and restart strictly after them, even if this means entering midway through a run. Otherwise take factor one, stopping at the final unfinished run or a count exit without room. Every restart within a run has the same label and the same absolute count cap. The conditional estimate thus still applies. In particular the length used after a restart is the remaining length, and the cap $b_t+s$ is independent of the restart point within that run. Observations are disjoint and $\sum G'\le W$. If $J'$ sums the log lengths charged by this procedure, the stopping-time product argument yields $\mathbb E[\mathbf1_{\mathcal P}\exp(\epsilon J'-C_5(1+W))]\le1$.

For each charged run $v=O(\log(1+l))$, since $s<4l$ for a count exit. Hence at most $O(J')$ vertices are skipped in observations. This accounts for completely skipped runs and the additional log length of partially skipped ones, since $\log(1+x+y)-\log(1+x)\le y$. If a last count exit lacks room, its log cost and all following vertices together cost $O(\log(m+2))$. The original count-exit sum is bounded by $C_6 J'+O(\log(m+2))$, giving (25) for that sum.

### 10.3. Simultaneous observations after side exits

It remains to charge centered side exits from entrances $H_t-L_K>8$ with $s_e\ge8T_l$. Ignore $l<L_0$ for a sufficiently large fixed $L_0$, at cost $O(1+W)$, since each completed run ends at a distinct good vertex. For the others begin a $T_l$-transition observation at the exit $e$ if it fits in the remaining horizon. All these decisions are known at $e$. Throughout the observation there are at least $4T_l$ unused units of $b$-exponent before the cap, so (27) continues to apply to this label.

Consider an earlier observation of a label $K_i$ still active at the exit of a later observed run of label $K_j$, entrance $t$ and length $l$. Its entrance is after the earlier exit. The labels differ. If they coincided, the earlier label would still be valid at the good vertex $t-1$, forcing $H_{t-1}<L_{K_i}$. One step cannot then give a deep entrance. Both labels are divisible by $Q^{b_{t+l}}$ and their difference is divisible by $P^{d_t}$. Comparing the size of the nonzero difference in units of $Q^{b_t}P^{d_t}$ gives

$$
Q^{b_{t+l}-b_t}\le
  \frac{2^{L_{K_i}-H_t}+2^{L_{K_j}-H_t}}{D_0}
  \le\frac{2^{L_{K_i}-H_t}+1}{D_0}.
$$

It follows that

$$
 L_{K_i}-H_{t+l}
 \ge (d_t-d_{t+l})\log_2 P+\log_2(D_0-1)\ge4l .
\tag{29}
$$

In the source direction the first term on the right equals $4l$. In the output direction $b_{t+l}-b_t=4l$ and the height has fallen, so the first term exceeds $4l$. At every time common to both observations we still have $L_{K_i}-H\ge4l-4T_l$.

Write $\Delta$ for the next height increment with $\mathbb E\Delta=0$, $|\Delta|\le4$ and $\mathbb E\Delta^2=\sigma^2>0$. For one observation of boundary $L$ with $\tau$ transitions remaining put

$$
y=M_0+|H-L+7|,\qquad
V_\tau(H,L)=\min\left(1,\left(\frac{y}{\sqrt{\kappa(\tau+1)}}\right)^\beta\right).
$$

Fix $M_0\ge100$, $0<\beta\le1/16$ and $0<\kappa<\min(1,\sigma^2/16)$. Then $V_0=1$. For each step multiply the ratios of the new to old factors of **all** current observations, including those just activated. Factors currently equal to one can be omitted for an upper bound on the ratio. The unsaturated factors, in activation order, have $y_i\ge4y_j$ for $i<j$. Indeed $y_j<\sqrt{\kappa(T_l+1)}$ while (29) gives $y_i\ge M_0+4l-4T_l-7$. Increase $L_0$ if needed. With $S=\sum_i y_i^{-2}$ we have $(\sum_i y_i^{-1})^2\le2S$ and $\sum_i y_i^{-1}\le4/(3M_0)$.

If no retained factor has $|H-L_i+7|\le4$, the signs $\epsilon_i$ of these differences do not change. An upper bound for the product of ratios is

$$
\prod_i(1+1/\tau_i)^{\beta/2}\ P_*(\Delta),
\qquad P_*(u)=\prod_i(1+\epsilon_i u/y_i)^\beta .
$$

For $|u|\le4$,

$$
\begin{aligned}
\frac{P_*''(u)}{P_*(u)}
 &=-\beta\sum_i(y_i+\epsilon_i u)^{-2}
     +\beta^2\left(\sum_i\frac{\epsilon_i}{y_i+\epsilon_i u}\right)^2\\
 &\le-\beta S\left((1+4/M_0)^{-2}-2\beta(1-4/M_0)^{-2}\right)
 \le-\tfrac12\beta S .
\end{aligned}
$$

The reciprocal sum also gives $P_*(u)\ge1/2$ by taking logarithms. Taylor's inequality gives $\mathbb E P_*(\Delta)\le1-\beta\sigma^2 S/8$. Since $\tau_i\ge1$ and $y_i^2<\kappa(\tau_i+1)$, we have $1/\tau_i\le2\kappa/y_i^2$. The time factor is at most $e^{\beta\kappa S}$, making the expected product at most one.

If a retained factor has $|H-L_i+7|\le4$, (27) makes this a good vertex. Even when signs change, $y_i'\le y_i+4$ and the same reciprocal bounds give an absolute upper bound on the product of ratios. Multiplying by $e^{-C_7\mathbf1_{\rm good}}$ once per step therefore gives a conditional expectation at most one in all cases. Killing at loss of precision only lowers this bound. Iterating conditional expectations is legitimate because the current list and all its parameters are determined before the draw.

For each observation the factors telescope to $1/V_{T_l}(H_e,L_K)$, at least $c(1+l)^{\beta/16}$ since $y_e\le M_0+7$. There are at most $W$ such observations, so their constants can be absorbed into a larger charge per good vertex. For an observation omitted for lack of time, the next omitted large run has length $l'\le T_l$. Hence $\log(1+l')\le\tfrac12\log(1+l)$ when $L_0$ is large. The total omitted cost is $O(\log(m+2))$. This proves the exponential moment in (25) for the remaining side exits.

Finally the three completed-run sums from Sections 10.1–10.3 cover all completed runs. The only unfinished run adds at most $\log(m+2)$. Apply Hölder with three equal exponents, decreasing $\eta$ until $3\eta$ is below all three moment exponents and increasing $C$ to pay the combined good-vertex factors. This proves Lemma 9.1. $\square$

## 11. From carries to absolute Fourier summability

### 11.1. Congruences on several intervals

We need the following consequence of the Subspace Theorem. Keep $P,Q$ as the distinct primes two and three in either order. In a **fixed** number of intervals suppose

$$
\begin{gathered}
0\le u_1\le v_1\le u_2\le v_2\le\cdots\le u_j\le v_j\ll n,
\qquad n\gg d_1\ge\cdots\ge d_j\ge0,\\
K_i\in\mathbb Z\setminus\{0\},\quad
Q^{v_i}\mid K_i,\quad |K_i|\le Q^{u_i}P^{d_i},
\qquad K_i\equiv f\pmod {P^{d_i}} .
\end{gathered}
$$

The exponents are nonnegative integers. The common residue may be arbitrary. Uniformly with the stated fixed bounds,

$$
(\log_2 Q)\sum_i(v_i-u_i)\le d_1\log_2 P+o(n).
\tag{30}
$$

If $0<|f|\le P^{d_1}$, the right side can be replaced by $\log_2|f|+o(n)$.

**Proof.** For the improvement prepend $K_0=f$, $d_0=d_1$, $v_0=0$, $u_0=\log_Q(|f|/P^{d_1})\le0$. Allow this real first lower endpoint in the proof of (30). Subtracting its length gives precisely the improvement.

Suppose (30) fails by a fixed positive multiple of $n$ on a sequence tending to infinity. Choose a rational subspace of least dimension $s$ containing infinitely many of the vectors $(K_i)$, and work on that subsequence. None of the coordinate forms vanishes identically there. Select greedy bases of the coordinate forms in increasing and decreasing order of index. List the chosen indices of each basis in increasing order as $a_1,\ldots,a_s$ and $c_1,\ldots,c_s$. If the rank through index $i$ is $l$, the rank from $i$ onwards is at least $s+1-l$, since both spans contain the same nonzero form at $i$. Thus $a_l\le i\le c_l$ and the intervals $[u_{a_l},v_{c_l}]$ cover all the original intervals. Their total length is at least the original total.

In the forward coordinates take the forward basis at infinity, the reverse basis at $Q$, and at $P$ take the first forward form and subtract it from each subsequent forward form. Each system is linearly independent. Use the usual normalization $|P|_P=1/P$ and similarly at $Q$. The product of the absolute values is bounded by

$$
P^{d_1} Q^{-\sum_l(v_{c_l}-u_{a_l})}.
$$

Indeed the finite $P$ factors cancel all but the first archimedean $P$ bound by the common congruences. The product is exponentially small in $n$, whereas the integral forward vector has size at most exponential. If $s=1$ this contradicts the product formula directly. For $s\ge2$ use [17, Theorem E] over $\mathbb Q$ at $\infty,P,Q$. In the notation of that theorem the hypothesis for $\mathbf x$ is $\prod_{v\in\{\infty,P,Q\}}\prod_{i=1}^s(|L_{i,v}(\mathbf x)|_v/\|\mathbf x\|_v)\le H(\mathbf x)^{-s-\epsilon}$. The projective height of the integral forward vector is $O(e^{C n})$. Its product of local maximum norms on these three places is at least its projective height, because the omitted finite norms are at most one. After the theorem's normalization the bound is therefore at most height to the power $-s-\epsilon$ for some fixed $\epsilon>0$. This forces a proper rational subspace on an infinite subsequence, contrary to minimality. A fixed change between Euclidean and maximum norms changes only a constant. This proves (30). $\square$

A further consequence used below is separation of distinct gains of words of length at most $2n$. Their relative difference, divided by the larger gain, is at least $2^{-o(n)}$ uniformly. After cancellation it suffices to compare $2^i$ and $3^j$ with $i,j\le2n$. If $|3^j-2^i|\ge2^i/2$ the relative gap is bounded below by a constant. Otherwise use the improved bound in (30) with $Q=3$, $P=2$, $K_1=3^j$, $u_1=1$, $v_1=j\ge1$, $d_1=i$, $f=3^j-2^i$. It gives $\log_2 |f|\ge j\gamma-O(1)-o(n)$. Cases with a zero exponent are immediate.

### 11.2. Frequencies giving a large coefficient

Let a band of at most $C n$ whole four-bit groups contain a deterministic union of at most $J_0$ disjoint retained intervals of columns, with $m\ge\xi n$ retained columns in total. Here $\xi>0,C$ are fixed and $J_0$ is an arbitrary fixed positive integer. The exponents continue to evolve through gaps. Assume the initial exponents are $O_C(n)$ and $d_i\ge\xi n$ throughout the retained band for all bit strings. In a retained column call a trial successful if the current vertex is good and the next group is one of the two switch patterns. Put $V$ equal to the number of successes. For fixed $0<\zeta<1$ set

$$
B_f=\sup\mathbb E_\theta\zeta^V ,
$$

where the supremum is over admissible initial exponents with the given bounds. We will use both $\zeta=\cos(\pi/D_0)$ and its square. In the source case take positive $f\le2^{\delta n}$. In the output case take $3\nmid f$ in **any** interval of at most $2^{\delta n}$ consecutive integers. The bit probability is as in Section 9.2.

**Lemma 11.1.** There are $\delta,c>0$ independent of $J_0$ and of any required inverse power, such that on the indicated frequency set

$$
\#\{f:B_f\ge e^{-s}\}\le(n+2)^{C_{J_0}}e^{s/4},
\qquad 0\le s\le cn .
\tag{31}
$$

For the source, for every $A>0$,

$$
\sum_{1\le f\le2^{\delta n}} B_f\ll_{A,J_0} n^{-A}.
\tag{32}
$$

For the output, for each $A>0$ there exists $L$ such that on every indicated interval the sum of the $B_f$ smaller than $n^{-L}$ is $O_{A,J_0}(n^{-A})$. This last assertion holds also if individual expectations without the supremum are used in both the threshold and the sum.

**Proof.** We first count frequencies on a part of the band having $l\ge\kappa n$ retained columns, $\kappa>0$ fixed. Sum $W,J$ of Section 9.2 separately over the retained pieces, treating an end run in each as unfinished. Conditioning at their starts gives (25) with right side $(C(n+2)^C)^{J_0}$. Put $p_*=2\theta^3(1-\theta)$ and $a_0=-\log(1-p_*(1-\zeta^2))>0$. A good trial is known before its group's draw. Therefore

$$
\mathbb E_\theta[e^{a_0 W}\zeta^{2V}]=1,\qquad
(\mathbb E_\theta\zeta^V)^2\le\mathbb E_\theta e^{-a_0 W}.
$$

The first identity multiplies conditional expectations through the columns, and the inequality is Cauchy–Schwarz. If the expectation of $\zeta^V$ on the part is at least $e^{-s}$, then with probability at least $e^{-2s}/2$,

$$
 W+J\le C_1(s+J_0\log(n+2)).
\tag{33}
$$

Indeed $W>(2s+\log4)/a_0$ costs at most $e^{-2s}/4$ in the last expectation. On the complementary set, (25) and Markov bound the probability of larger $J$ by $e^{-2s}/4$ upon choosing $C_1$ large. The coefficient of $s$ is independent of $\kappa,J_0$.

For any retained piece from $i$ to $j$, two frequencies with identical carries there, for fixed group counts and starting exponents, have

$$
r_i-r'_i=Q^{b_j-b_i}(r_j-r'_j).
$$

For distinct frequencies in the prescribed interval, $K=Q^{b_i}(r_i-r'_i)$ is nonzero when $\delta<\xi/2$, since $0<|f-f'|<P^{d_i}$. It satisfies the hypotheses of (30) on $[b_i,b_j]$ with precision $d_i$ and common residue $f-f'$. The intervals are ordered and their precisions nonincreasing, even with intervening gaps. In the output case the sum of the lengths $b_j-b_i$ is at least $4(l-J_0)$. In the source case it is the sum of independent group counts over at least $l-J_0$ internal steps. Except with probability $O(e^{-c_1 l})$ it is at least $l$ by a binomial lower-tail bound. Thus, on these counts, (30) in its improved form forbids a duplicate for $\delta<\min(\xi,\kappa)/2$ and large $n$. This proves injectivity for the full list of carries.

For $s\le c_2 l$ with fixed sufficiently small $c_2>0$, we retain probability at least $e^{-2s}/4$ for (33) together with the count condition. For fixed draws there are at most $\exp(C_3(s+J_0\log(n+2)))$ possible carry descriptions satisfying (33), by (26) and the encoding after it. Average the count over the draws, divide by the lower probability, and sum over the polynomially many initial exponent pairs. The number of frequencies with part expectation at least $e^{-s}$ for some allowed start is bounded by

$$
(n+2)^{C_4 J_0}\exp(C_4 s).
\tag{34}
$$

The constant $C_4$ does not depend on the fixed lower proportion $\kappa$ or on $J_0$. The onset of the estimate can depend on both.

Divide the calendar into a fixed integer $K>4C_4+4$ consecutive parts with nearly equal retained counts. Now take $\kappa=\xi/(2K)$, enlarging the initial exponent bounds at intermediate starts by a fixed amount. The full expectation is at most the product of the part suprema, by conditioning backwards using fresh group draws. If the product is at least $e^{-s}$ one part has supremum at least $e^{-s/K}$. Apply (34) and sum over the $K$ parts. This proves (31) for $s\le cn$ with fixed $c>0$ small enough that $c/K<c_2\kappa$. In fact for fixed start and fixed $f$, the expectation on each piece given the past depends on that past only through the two exponents. Taking a supremum over compatible exponents at each boundary produces a larger product even when the maximizing starts cannot all coexist. The same proof supplies (31) for fixed starting exponents. Take $\delta$ satisfying the injection restrictions above and $\delta\log2<c/2$.

For the source, in fact every full expectation is below $n^{-B}$ for every fixed $B>0$ once $n$ is sufficiently large. Otherwise take $s=B\log n$ in (33) on the full band. There is a realization with $W+J=O_{B,J_0}(\log n)$ and internal count at least $m$. Only $O_{B,J_0}(1)$ runs have length at least $\sqrt n$. All shorter runs and good vertices use $O_{B,J_0}(\sqrt n\log n)$ columns, because each run costs at least $\log2$. Every retained long run from $i$ to $j$ gives its nonzero constant label $Q^{b_i}r_i$ in (30) with interval $[b_i,b_j]$, precision $d_i$ and common residue $f$. The total covered count is at least $m-o(n)$, since each omitted step costs at most four. Thus $\gamma(m-o(n))\le\delta n+o(n)$, impossible. The number of applications and the dimension in (30) are bounded at each fixed requested power.

Finally sum in unit bins of $s=-\log B_f$. Above $L\log n$ and below $cn-1$, (31) bounds the contribution by a geometric sum of terms at most $(n+2)^{C_{J_0}}e^{1/4-3s/4}$, allowing a factor for endpoint rounding. The rest is bounded by $2^{\delta n}e^{1-cn}$. Choosing $L$ large proves the small-weight assertion. All source weights are eventually small for that choice, giving (32). $\square$

## 12. Sampling parity records beyond the input length

### 12.1. From an exponential range of frequencies to short intervals

Let $w$ have length $N$ and independent bits of probability $p$. Place consecutive disjoint groups of four in its interior, with any fixed alignment. Keep at least $\xi N$ groups in a predetermined union of at most $J_0$ intervals of groups, ending before the last $2\xi N$ bits. Call the record hiding the two switch patterns on just the retained groups $\mathcal R$. For a prescribed integer $z$ and $0\le e\le C_0N$ put

$$
Z_w=2^{-N}[3^{-e}(U_w-z)]_{2^N}.
$$

With $\delta>0$ depending only on $\xi,C_0$, we have for every $A>0$

$$
\sum_{1\le f\le2^{\delta N}}\sum_R
 \left|\mathbb E\big[\mathbf1_{\{\mathcal R=R\}}\mathrm e(fZ_w)\big]\right|
 \ll_{A,J_0} N^{-A}.
\tag{35}
$$

In fact, condition on the record and apply (24). Before a selected group at chronological position $s$, take $d=N-s-2$ and $b=A_s+3+e$, where here $A_s$ counts ones among the preceding $s$ bits. Each successful column gives a conditional modulus at most $\cos(\pi/D_0)$, and each other factor is bounded by one. Averaging the product of these bounds over records gives at most the expectation in Lemma 11.1. The earlier bits before the band merely select the initial exponents. Use (32), decreasing $\xi$ by a fixed factor for rounding. In particular $\delta$ is independent of $J_0$.

For an arc of length $u\le1$ on the circle let $M=\lfloor2^{\delta N}\rfloor$ and $\epsilon=M^{-1/3}$. Convolve the indicator of the arc enlarged by $\epsilon$ at both ends with the Fejér kernel $M^{-1}|\sum_{j<M,\,j\ge0}\mathrm e(jx)|^2$. Add its integral outside distance $\epsilon$ from zero. This majorizes the indicator, including endpoints. Contracting the arc and subtracting the same integral gives a minorant. Use the full or empty circle if necessary. The integral outside is $O(1/(M\epsilon))$ by the geometric sum and integration of $O(1/(Mx^2))$. The two polynomials have constant term $u+O(\epsilon)$, other coefficients $O(u+\epsilon)$ and degree at most $M$. Applying (35) to both bounds, summing absolute errors over all records, gives

$$
\sum_R\left|\mathbb P(\mathcal R=R,Z_w\in I_0)
              -u\mathbb P(\mathcal R=R)\right|
    \ll_{A,J_0} uN^{-A}+M^{-1/3}.
\tag{36}
$$

For an interval making several turns, count complete turns exactly and apply (36) to the remaining arc with multiplicity one.

### 12.2. Counts on a progression

Let $\mathcal B$ require $S_i>0$ at all positive dates through $N$, or $S_i\ge-D_1$ at all these dates for fixed $D_1\ge0$. The endpoint and $\mathcal B$ are visible in the record. On $\mathcal B$ the fair-to-biased density ratio in (4) is constant on each record and $O_{D_1}(\rho^N)$. Take $I$ any interval of positive reals of length at most $Y$, where

$$
Y/3^e\ge 2^{(1-\epsilon_0)N},\qquad 0<\epsilon_0<\delta/4.
$$

Write $\delta_a$ for unit mass at $a$. With $\mathcal B(x),\mathcal R(x)$ the tests on the actual initial parity word, we get

$$
\left\|\sum_{\substack{x\in I\cap\mathbb Z\\x\equiv z\bmod 3^e}}
  \mathbf1_{\mathcal B(x)}\delta_{\mathcal R(x)}
  -\frac{|I|}{3^e}\mathbb P_f(\mathcal B,\mathcal R\in\cdot)\right\|_1
 \ll_{A,J_0,D_1} \frac{Y}{3^e} F(N)N^{-A}.
\tag{37}
$$

Indeed along $x=z+3^e h'$ each word occurs once per $2^N$ integers $h'$, at fractional position $Z_w$. Apply (36) with interval length $|I|/(3^e2^N)$ and multiply the fair measure by $2^N$. Since $\epsilon_0<\delta/4$, the term $2^NM^{-1/3}$ is exponentially small compared with $Y/3^e$. Increase the requested power to absorb $(1+N)^{3/2}$. Endpoints can be open or closed since the majorant and minorant cover either convention. The error for a short interval is absolute at the indicated scale $Y$. The sum over all $z$ of these bounds retains the input residue as an additional label.

We will use the elementary estimate $\mathbb P_f(\mathcal B)\ll_{D_1} F(N)$, by starting the walk at $D_1+1$ in (5), changing measure by (4), and summing $(1+y)r^y$ over its positive shifted lattice. In the positive case $s_N\gg F(N)$ as well. Use (6) from zero at the least positive lattice height, where $R_+\ge1$, and (4).

### 12.3. Preserving the path at low heights

We need a finer record. Take one band of whole groups in the interior of the word satisfying the preceding size and margin conditions. Hide a switch only if the chronological height at its entrance exceeds $10N^{1/8}$. Denote the resulting record by $\mathcal R^+$. It shows every date at height at most $N^{1/8}$, together with the preceding $\lfloor N^{1/8}\rfloor$ bits and heights when present. Indeed the height can change by at most one per bit, and only the interior heights of switched groups are uncertain. No low date or any bit in the specified lookback can be in such a group.

Equation (37) holds for $\mathcal R^+$ with some fixed positive slack $\epsilon_0$ **independent of the requested power**. Partition the band into $J_0$ nearly equal consecutive parts, marking a part if it contains a group with entrance height at most $10N^{1/8}$. All marks are visible even when all switches are allowed. On $\mathcal B$ the probability under the biased law that more than half the parts are marked is $O_A(N^{-A})$ for any desired $A$ by choosing $J_0$ large, as follows.

Select $\lfloor J_0/5\rfloor$ marked parts with at least one intervening part between any two, excluding the first part. Such a selection exists for large $J_0$ by taking every other marked part after the first. For each fixed selection use the walk $x_i=D_1+1+S_i$, killed when nonpositive, taking $D_1=0$ in the positive case. On its surviving states $1+x_i$ with zero value at killing is a supermartingale, since jumps have magnitude less than one and the unremoved weight is nonnegative even on the killing step. Starting at the end of the preceding selected part, survival to the next selected part has conditional probability $O_{\xi,J_0}((1+x_i)/\sqrt N)$ by (5)'s survival estimate, also starting from time zero. Stop in the selected part at the first low group entrance. Its weight is $O_{D_1}(N^{1/8})$ when it exists, and expected surviving weight at the end is bounded by that weight. Thus each prescribed part with a low visit costs a factor $O_{\xi,J_0,D_1}(N^{-3/8})$ in the iterated bound. Sum over at most $2^{J_0}$ selections.

Under the fair law the same bad mass on $\mathcal B$ is $O_A(F(N)N^{-A})$ by (4) with the power increased in advance. For actual inputs apply (37) to the fully switched record to discard it. On the complement, fix the set of marked parts and allow switching only in the unmarked parts. They contain at least $\xi N/3$ groups for large $N$. The new record shows the prescribed marking and refines $\mathcal R^+$ there. Apply (37) for each such predetermined union, sum over the fixed choices and forget the excess information. The slack supplied by (35) for this smaller proportion does not depend on $J_0$. This proves the assertion.

### 12.4. Passing from gain to actual descent

Put $c_w=C_w/3^{j(w)}$ so that $L_w(x)=g(w)(x+c_w)$. On $S_i\ge-3$ for a word of length $d$ the offset computation of (14) gives $0\le c_w\le9d$. Conversely any integer path of length $d\le2n$ starting in $[X/2,2X)$ and remaining at least $X/2$ has this gain floor for large $n$ if $X\ge2^{0.9 n}$. Indeed its actual ratios differ multiplicatively from the gains by at most $\exp(2d/(3X))$, obtained by multiplying $1+1/(3x)$ over odd sites. The actual ratio at every prefix is at least $1/4$, giving the stated floor.

For two such words with the gain floor, evaluating both affine maps at the same $b\ge X$ compares unequal gains in their own order, by Section 11.1 and $b\,2^{-o(n)}\gg n$. Equal gains give the offset order exactly. At a common endpoint of a marked word from $b$ and an integer source of the competing word, the source is smaller than $b$ precisely when the competitor is formally preferred. This follows by strict monotonicity of the competing affine map. A formally preferred word without a floor can first have its initial segment through its minimum height removed, including date zero in the minimization. The remainder is legal at that endpoint, has positive nonempty prefix heights and has improved gain if a deletion occurred. At a positive integer target, each integral inverse step gives a positive integer. The even inverse doubles, and an integral odd inverse $(2y-1)/3$ is odd and positive. Thus the trimmed word supplies an actual visitor of no greater length.

On $[X,2X)$ the event $D>n$ now agrees with positive gain heights through $n$. Positivity suffices by nonnegative offsets. A path avoiding descent has the gain floor, and a negative prefix height would force actual descent by the comparison with the empty word at the same input. Zero at a positive date is impossible. Use (37) with $N=n,e=0$ and the constant label. This proves the first line of (A) for a fixed positive proportional extension.

## 13. A finite comparison that the record can decide

Use the following record for the rest of the paper. Group four bits at a time **from the terminal end** of the first $n$ letters, still spelling patterns in chronological order. The band consists of all whole groups in the strip of reversed bit positions between $n/12$ and $n/6$. Use $\mathcal R^+$ of Section 12.3 there, with $U=\lfloor n^{1/8}\rfloor$ as lookback. Thus a long terminal segment and a long initial segment are visible. We may record the next parity bit as well. In that case apply the same proof to length $n+1$ with the band chosen relative to $n$ and the barrier imposed through date $n$. In (36) the likelihood ratio is still constant on records and bounded by $O(\rho^n)$ since the last step is bounded. All margins allow this one-step change. Write $\mathcal D_e$ for this record, including the extra bit and the input class modulo $3^e$.

**Proposition 13.1.** There is $a>0$ independent of $B$ such that if $n\le \log_2 X+an$, $0\le e\le an$ and $I\subseteq[X,2X)$ is an interval, then for $J=H,H_\square$,

$$
\left\|\frac1X\sum_{\substack{b\in I\cap\mathbb Z\\J(b)>n}}\delta_{\mathcal D_e(b)}
 -\frac{|I|}{X}\mathbb P_f(A_n,\mathcal D_e\in\cdot)\right\|_1
 \ll_B F(n)n^{-B}.
\tag{38}
$$

In the model the input class comes from the independent $Y_0$. We prove (38) in this and the next section. All choices below are fixed before specifying $B$.

### 13.1. Parameters and visibility

First take a slack $\epsilon_0>0$ in (37) valid for a band of at least $N/100$ groups leaving at least $2N/100$ later bits and trit depth at most $2N$. Decrease it below $1/10$. Fix $0<\sigma<1/100$ with $\gamma\sigma<\epsilon_0/10$. Take a common slack $0<\epsilon\le\epsilon_0$ also valid for (37) at proportions $\sigma/100$ and for the special low-height record above. Choose $0<\lambda_0<\epsilon/100$ and $0<a<\lambda_0/4$. Put

$$
E=\lfloor\lambda_0 n\rfloor,\qquad M=n+\lfloor E/4\rfloor .
$$

From $\log_2 X\ge(1-a)n$ we have $X/3^E\ge 2^{(1-\epsilon)M}$ with fixed linear slack for large $n$, also for length $n+1$. Likewise $X/3^k\ge2^{(1-\epsilon_0)L}$ with fixed slack if $k\le\sigma n$ and $0.8n\le L\le M$. These inequalities follow by subtracting $\gamma E$ or $\gamma k$ from the lower bound on $\log_2 X$. Fixed factors in the interval lengths can thus be absorbed.

Let $q_i$ count the marked ones through date $i$. Use a test $\mathcal B'$ with the following requirements.

1. $S_i>0$ for $1\le i\le n$, and $S_n\le E/4$.
2. At date zero exclude all preferred words with at most $E$ odd letters.
3. At each $i>0$ exclude preferred words ending in the opposite bit if their count $j$ satisfies either of the following. For $1\le j\le q_i$, the shortest marked suffix containing $j$ ones has length $l\le U$. For $j>q_i$, require $j-q_i\le E$ and $i\le U$ for this exclusion.

The last line specifies which competitors are inspected, with no restriction on the presence of uninspected ones. A competitor of gain at least the marked one has length $d\le i+\gamma(j-q_i)$. For the short suffix this is at most $l$ by (14). In the other cases $d\le U+\gamma E<n$. In the suffix case we need only inspect dates with $S_i\le j\le U$, by (14). Those dates, their counts and the preceding $U$ bits are visible. A possible gain tie needs $j=q_i$ and then $l=i$ because positivity forces the first marked bit to be one. Hence ties can be resolved from the whole relevant word. The first $j$ terminal trits are fixed by the suffix alone. In the excess case and at time zero the visible initial letters and $E$ input trits suffice. Thus $\mathcal B'$ is a function of $\mathcal D_E$.

### 13.2. The model error

On the positive path the fair density ratio is at most $\rho^n$, and it is at most $\rho^n r^{E/4}$ on the high endpoint $S_n>E/4$. A first failure after time zero has opposite final bit. At any fixed date the probability under $\mathbb P$ of a smaller-count or equal-count comparison with suffix length exceeding $U$ is bounded by the sum over $l>U$, $j\le l$ of the arbitrary-power estimates in Section 5.1, conditioning on the earlier prefix. The count-excess case at dates $i>U$ is bounded by (15). Summing over dates preserves arbitrary inverse powers of $n$ since $U$ grows as $n^{1/8}$.

For excess $k>E$ at dates $i\le U$, the sum over $k$ in Section 5.2 starts at $E+1$ and gains a factor $O(e^{-cE})$ before the geometric mean bound, since $C/3<1$ in (4). At date zero use the Haar count of Section 2.2 for lengths greater than $E$. These bounds establish, for all $B>0$,

$$
\mathbb P_f(A_n\mathbin{\triangle}\mathcal B')\ll_B F(n)n^{-B}.
\tag{39}
$$

Using (37) for $\mathcal B'$ with $\mathcal D_E$, summing over the input trits, and coarsening to $e\le an$, we obtain (38) with $\mathcal B'(b)$ on the integer side. The record restriction for a short $I$ uses the error normalized by $X$ in (37).

### 13.3. One-sided inclusions for integers

If $H>n$ then $H_\square>n$. If $H_\square>n$ there is no descent through $n$, so all heights are positive by Section 12.4. The high endpoint costs $O_B(XF(n)n^{-B})$ by (37) and (4). Otherwise $\mathcal B'$ must hold, since every preferred word inspected can be trimmed as in Section 12.4 to give a cheaper integer visitor with both times at most $n$. It remains to bound the set where $\mathcal B'$ holds but $H\le n$.

## 14. Restoring visitors of arbitrary duration

### 14.1. The first meeting and the last exit

Suppose that $b\in[X,2X)$ passes $\mathcal B'$ and $i=H(b)\le n$. At $Y_i=T^i b$ choose a visiting path from a smaller source. On it take the last site $z<b$ before arrival. Let $d$ be the remaining length to $Y_i$, $j$ its odd count, and $L=d+n-i$ the length from $z$ through $Y_n$. Because $Y_i\ge b$, $d\ge1$ and the first step from $z$ is odd. We have $X/2\le z<2X$ for large $X$ since $(3z+1)/2\ge b$. Every later site through $Y_n$ is at least $b$. For $i>0$ the two final bits at $Y_i$ differ, or cancelling them gives an earlier meeting.

Two multiplicity bounds will be useful. At fixed $i$ a fixed integer site $Y_i$ accounts for at most two starts with $H=i$. For $i>0$ it has at most two predecessors, and of starts sharing one predecessor at date $i-1$ only the smallest can avoid earlier contact. At $i=0$ the assertion is immediate. At fixed $i,d$, a fixed visitor $z$ therefore also accounts for at most two starts, since it determines $Y_i$.

First allow $L\ge M$, with **no upper bound**. There are $O(XF(M))$ possible $z$ that remain above the floor $X/2$ through $M$, by the floor estimate in Section 12.4 and (37) at length $M$. At the same cost discard marked $b$ never going below $X$ by $M$. Each remaining target $Y_i$ is followed within $M-i$ steps by a visit below $X$. For fixed $z,i$ take the earliest visiting time $d$ among all selected visits charged to this pair. A subsequent selected visit cannot be after that first fall below $X$ on the visitor, because all steps from the last exit up to any selected visit have stayed at least $b\ge X$. Thus there are at most $M+1$ possible target sites for the pair, even if the earliest $d$ is very large. The multiplicity bound gives a total cost

$$
O((n+1)(M+1) X F(M))=O_B(X F(n)n^{-B}) .
\tag{40}
$$

Now $L<M$. Both initial paths obey the floor comparison in Section 12.4, so the visitor's word is formally preferred. Write $c_i$ for the marked prefix offset divided by $3^{q_i}$, and $c_v$ for the analogous visitor quantity. Equating the two expressions for $Y_i$ gives

$$
3^{q_i}2^{-i}(b+c_i)=3^j2^{-d}(z+c_v),\qquad
 d-i=\gamma(j-q_i)+O(1).
\tag{41}
$$

Here $c_i,c_v=O(n)$ and the inputs are comparable. Thus $j-q_i\le E$ for large $n$ since $d-i=L-n<E/4$. Date zero is excluded by the test. If $j>q_i$, we must have $i>U$. Otherwise $1\le j\le q_i$ and the shortest marked suffix with $j$ ones has length $l>U$.

### 14.2. A suffix visible after changing the band

When $j\le q_i$ and $U<l\le(1-\sigma)n$, one of the two portions outside the suffix has length at least $\sigma n/2$. Choose a band there for (37), leaving room at its ends to keep the suffix intact. For fixed $i,j,l$ the recorded data include the suffix, its entrance height and positivity. At the endpoint there must be an opposite-bit rival with count $j$ and gain at least the marked gain compatible with the suffix's $j$ trits. This necessary test is visible without knowing earlier trits or the exact offset of the whole prefix. Section 5.1 bounds its biased probability on a positive path by $O_B((1+l)^{-B})$, uniformly in the entering prefix. Change to the fair law at cost at most $\rho^n$ and apply (37). As $l>U$ the resulting bounds sum to $O_B(XF(n)n^{-B})$ for every $B$, increasing the power beforehand for the polynomially many choices.

### 14.3. A decision from a short terminal block

Take $r'=\lfloor U/10\rfloor$ and $h'=\lfloor U/2\rfloor$. At a prescribed date $t\ge h'$ inspect the preceding $h'$ letters ending there. Declare a defect if they have fewer than $r'$ ones, or if the most likely outer bit given the last $r'$ trits, as in Section 7.1, is wrong. When the count suffices those letters determine the trits. Under independent $p$-bits this has probability $O_B(n^{-B})$ for all $B$, by a binomial deviation and Lemma 4. For the latter, extend the block backwards by independent letters. On the sufficient-count event they cannot change the decision.

For a path of length $N\in[0.8n,M]$ with a fixed lower gain floor $-3$, count a defect at a specified $h'\le t\le N$ on an input interval of length $O(X)$, restricting to a single residue class modulo $3^k$ with $0\le k\le\sigma n$. Choose a band with at least $N/100$ groups and $2N/100$ later bits disjoint from the inspected block. Using (37) and the bounded fair likelihood ratio on that floor, the count is

$$
O_B\!\left(\frac X{3^k}F(N)n^{-B}\right)
\tag{42}
$$

for every $B$. Here the constants are uniform in the particular residue. We use the earlier larger slack $\epsilon_0$ of Section 13.1. The factor $(1+N)^{3/2}$ is absorbed by increasing the initial power.

If $i,d\ge h'$, a defect must occur on at least one path since the same terminal integer with opposite final bits cannot be decoded correctly twice. On the marked path use (42) with $N=n,k=0$ and sum over $i$. When $j>q_i$ we have $i>U$, $d\ge i-O(1)>h'$ and $L\ge n-O(1)$ by (41). Thus a visitor defect costs the same order by (42) with $N=L,k=0,t=d$, since $F(L)\ll F(n)$. Use the multiplicity bound at fixed $i,d$ and increase the power to sum over those dates.

### 14.4. A shorter visitor forces a progression

The remaining case is $j\le q_i$ with $l>(1-\sigma)n$. Write $k=i-l\le\sigma n$, let $w$ be the first $k$ marked bits, and put $Q_0=j(w)$, $H_0=Q_0-pk\ge0$, $x=T^k b$. The marked suffix $u$ of length $l$ and the visitor word $v$ of length $d$ both have $j$ ones. Set $R=l-d$. The gain comparison gives $R\ge\gamma H_0$. At the common endpoint,

$$
x+c_u=3^{H_0}(b+c_i)=2^R(z+c_v),\qquad
x=2^R z+K,\quad K=2^R c_v-c_u\in\mathbb Z .
\tag{43}
$$

The comparable input sizes in (41) imply $R\le\gamma H_0+O(1)$. Since $c_u=3^{H_0}(c_i-c_w)\ge0$ and $c_v=O(n)$, we have $|K|\ll n3^{H_0}$. Also $L=n-k-R$, $d=l-R\ge0.8n$ for large $n$, since $H_0\le k$ and $\sigma<1/100$. The last-bit decision on both paths applies, leaving only a defect on the visitor.

At fixed $w,R,K$ the word $w$ prescribes $x\bmod3^{Q_0}$. Consequently

$$
z\equiv 2^{-R}(2^{-k}C_w-K)\pmod{3^{Q_0}} .
$$

Each $z$ here specifies at most one $b$, by (43) and inversion of $w$. Apply (42) with trit depth $Q_0\le k$, time $d$ and length $L$. Sum over the $O(n3^{H_0})$ integers $K$. For fixed $i,k$ the cost apart from $O_B(X n^{1-B})$ is bounded by

$$
\sum_{w,R}\frac{3^{H_0}}{3^{Q_0}}F(n-k-R)
     =\sum_{w,R}2^{-k} F(n-k-R)\ll F(n) .
\tag{44}
$$

Indeed $F(n-k-R)/F(n)\ll\rho^{-k-R}$ by $n-k-R\ge0.8n$. There are $O(1)$ choices of $R$ at fixed $w$. By (4), $2^{-k}=\rho^k r^{H_0}\mathbb P(w)$ and $r^{H_0}\rho^{-R}\ll(r\rho^{-\gamma})^{H_0}\le1$, since $r\rho^{-\gamma}=(2q)^\gamma<1$. This proves (44). The saving from the progression is essential because a direct count at the shorter length could lose an exponential factor.

Summing over $i,k$ proves that the unobserved integer contacts cost $O_B(XF(n)n^{-B})$ for every $B$. Every discarded integer costs one unit of mass before normalization, so Section 13 now proves (38). Forget all labels and use (3) to complete (A), with $1+\delta$ strictly below $(1-a)^{-1}$.

### 14.5. Individual dates in the extended range

Subtract (A) at $n$ and $n+1$ and use (1). This gives the first line of (B) uniformly, including at phases near a jump. To preserve the four-step construction, use the event in Section 8 specifying $S_n=1+y_n$, $Y_n\equiv-2\bmod81$, an even next bit and $H>n$. The final $h'$ bits are fully visible and, except when they have fewer than four ones, determine those four trits. The exception costs $O_B(F(n)n^{-B})$ in both laws. In the model use the binomial lower tail and (4) on positive paths. In the sample use (38) with the visible low-count event. The next bit is already in $\mathcal D_e$. Hence (23) gives a proportion $\gg F(n)$ in the actual sample. For these starts $3b<Y_n$ and $Y_n+2\le10b$ uniformly for large $n$ because $c_i\le9n$ and $X\ge2^{0.9n}$. The same $z$ as in Section 8 works. Its clock four is at most $n+1$, so both types of first contact occur at $n+1$, before descent. The upper bound is (A). This completes (B).

## 15. A positive prefix followed by fair bits

To recover the eventual component, continue the path. Its earlier bits fix a long ternary class at the point of continuation. Replacing that class by an arbitrary progression loses information. We prove that the freedom left in the earlier word itself supplies part of the mixing needed in the continuation.

### 15.1. The assertion

Let $w$ have $n$ independent bits of probability $p$, and $v$ an independent string of $m$ fair bits, $4\mid m$. Restrict $w$ to positive paths of count $j$ and write $r'$ for the count in $v$. Use the low-height record $\mathcal R^+$ on $w$ as in Section 13, with no extra bit. Fix $z\bmod3^e$ and put $h'=j+e$. The two terminal classes are

$$
U=\beta_w+3^j2^{-n}z\bmod3^{h'},\qquad
Y=\beta_v+3^{r'}2^{-m}U\bmod3^{r'+h'} .
$$

For a measure $\nu$ on a ternary quotient, write $[\nu]_a$ for its projection to the first $a$ trits followed by uniform lifting to the original quotient. Write $\nu_{R,r'}$ for the subprobability law of $Y$ jointly with the record value $R$, the count $r'$ and the restrictions just specified. Do not divide by the mass of those restrictions.

**Lemma 15.1.** There are fixed $\tau,\eta_0>0$ such that for every $B>0$,

$$
\begin{gathered}
 (1-\tau)n\le g_*m\le2n,\qquad
 0<j-pn\le\eta_0 n,\qquad 0\le e\le\eta_0 n\\
 \Longrightarrow\quad
 \sum_{R,r'}\|\nu_{R,r'}-[\nu_{R,r'}]_{r'}\|_1\ll_B n^{-B}.
\end{gathered}
\tag{45}
$$

The bound is uniform in $z$ and the constants $\tau,\eta_0$ are independent of $B$. The projected law retains the last word's low trits. Only the higher trits are averaged. The same conclusion holds with the high-entrance cutoff in the record changed by a bounded factor.

### 15.2. One trit at a time

Begin with a deterministic union of at most $J_0$ subintervals of the reverse band, hiding the switch in those groups only. Require at least $n/40$ retained **bits** in total. At the end we return to $\mathcal R^+$. Positivity and the count $j$ are recorded.

Telescope the lifts between depths $r'$ and $r'+h'$. At depth $r'+l$, $1\le l\le h'$, the increment has exactly the Fourier coefficients at primitive frequencies $\xi$ ($3\nmid\xi$) of that quotient. For the convention $\widehat\nu(\xi)=\sum_y\nu(y)\mathrm e(\xi y/3^{r'+l})$, Parseval and Cauchy–Schwarz bound the $\ell^1$ norm of the increment by the square root of the sum of these squared moduli.

Consider consecutive blocks of the fair word, ordered from the terminal end. Use a first block of bit length $m_0$ within four of $n/100$, and divide the remainder into a fixed number of nearly equal blocks of lengths divisible by four, each less than $n/1000$ for large $n$. Require the count in each block of length $b$ to differ from $b/2$ by at most $m^{2/3}$. Also require that for each reverse prefix within each block ending on a group boundary, its count times $\gamma$ minus its length is at most $C_1\log n$. The count failures are exponentially small in $m^{1/3}$. For the other restriction use a positive exponential parameter small enough that the moment generating function of $\gamma k-4$ for $k\sim\operatorname{Bin}(4,1/2)$ is less than one, since the mean is negative. Summing over prefix lengths gives $O(n^{-B})$ for any required $B$ with $C_1$ chosen suitably. Discard the failures **before** using Parseval, paying at most twice their mass in the desired norm. The restrictions are invariant under switches within groups.

Fix one list of fair block counts, imposing the indicated bounds without normalizing. There are only polynomially many lists. When a later block is singled out, let $a,b,c$ be the lengths before, within and after it in reverse order, with counts $P_1,J_1,K_1$ respectively, summing to $r'$. We have, for a fixed $\epsilon_1>0$,

$$
a>\gamma(P_1+J_1)+\epsilon_1 n,\qquad
a+c>\gamma r'+\epsilon_1 n .
\tag{46}
$$

Indeed $a\ge m_0$, $a-\gamma P_1=g_*a+O(n^{2/3})$, $\gamma J_1\le\gamma n/2000+O(n^{2/3})$ and $m-\gamma r'=g_*m+O(n^{2/3})$. The first surplus uses $g_*/100>\gamma/2000$. Take $\tau<1/4$.

With $t=2^{-m}\xi\bmod3^{r'+l}$ and $\mathcal F(x)=\mathbb E_f[\mathbf1_{\rm list,cuts}\mathrm e(xC_v)]$, the character is the product of the critical character at $t\bmod3^l$ on $U$ and the fair factor $\mathcal F(t/3^{r'+l})$. Any consecutive collection of whole fair blocks of total length $b'$ gives a polynomial of degree at most $n^{C_2}2^{b'}$ and squared circle norm at most $2^{-b'}$. In fact its real offset is the sum, over reversed one positions, of one third of the reversed prefix multipliers $3^{\#1}2^{-\text{length}}$. These are polynomially bounded by the prefix cuts at group boundaries, the bounded change within four bits and the fixed number of blocks. Multiplying by $2^{b'}$ gives the degree bound. Distinct words at fixed total have distinct offset numerators by Section 2.1 and mass $2^{-b'}$, giving the norm bound.

Suppose first that $\gamma l>n/2$. In the reverse band define $V_l(t)$ using the output direction of Section 9.2 for the critical prefix. Thus at reverse position $s$ its exponents are $b=s+2$ and $d=l-A_s$ with $A_s$ the number of ones in the $s$ later bits. We have $d\ge n/(2\gamma)-n/6-O(1)$ throughout, even without the restrictions on $w$. Put $Z_l(t)=\mathbb E_p\zeta^{2V_l(t)}$ with $\zeta=\cos(\pi/D_0)$ and unrestricted critical bits. For each allowed record take its conditional Fourier modulus, bounded by $\zeta^{V_l(t)}$, and weight the resulting Parseval square root by the record probability. Cauchy–Schwarz over records with total weight at most one, dropping their restrictions in the sum of squares, bounds the total one-trit error for the list by

$$
\left(\sum_{\substack{t\bmod3^{r'+l}\\3\nmid t}}
 Z_l(t\bmod3^l)\left|\mathcal F(t/3^{r'+l})\right|^2\right)^{1/2}.
\tag{47}
$$

There is no factor for the number of records. For $\gamma l\le n/2$ the same bound holds with $Z_l=1$ simply by ignoring the critical character. We will treat this range directly with fair blocks.

### 15.3. Small critical weights

In the high range $\gamma l>n/2$, apply (31) and its small-weight consequence with the switch factor $\zeta^2$. There are at least $n/160$ retained columns, all with a fixed linear precision margin. Thus on each interval of $2^{\delta_1 n}$ consecutive integers, using only the frequencies prime to three, the sum of $Z_l(t)$ over $Z_l(t)<n^{-L}$ is $O_A(n^{-A})$ for any requested $A$, by choosing $L$ large enough. Here $\delta_1>0$ is independent of $J_0,L,A$. Take $\delta_1<1/4$ and choose $\tau,\eta_0$ small enough that

$$
\tau+2\gamma\eta_0<\min(\delta_1/2,1/500).
\tag{48}
$$

Divide the circle into $\lceil n^{C_2}2^m\rceil$ equal arcs. The grid points $t/3^{r'+l}$ on each arc come from at most $1+3^{r'+l}2^{-m}$ consecutive integers. Since $\gamma l\le n+2\gamma\eta_0n$ and $\gamma r'=m-g_*m+O(n^{2/3})$, their number is at most $2^{\delta_1 n}$ and smaller than $3^l$. The same interval estimate applies across a cut modulo $3^l$ by choosing integer representatives.

For a polynomial $P_0$ of one circle variable, the supremum of $|P_0|^2$ on an interval of length $\Delta$ is at most

$$
 2\Delta^{-1}\int_{\rm interval}|P_0|^2+
 2\Delta\int_{\rm interval}|P_0'|^2.
\tag{49}
$$

This follows by comparison to a point of at most mean square and integrating the derivative. Over the disjoint arcs the sum of the suprema for $\mathcal F$ is polynomially bounded, by Parseval, the degree and the squared norm from Section 15.2. Thus the small-weight contribution to the squared sum in (47) beats every inverse power, with $L$ chosen after the polynomial losses.

### 15.4. A large Fourier factor supplies divisibility intervals

Here are two consequences of (25) for later use. All binary exponents refer to positions counted from the terminal end.

First, at a primitive lift with $Z_l(t)\ge n^{-L}$ in the high range, there is an event $\mathcal E_t$ of critical-bit probability at least $n^{-C_3}$ on which $W+J\le C_3\log n$ over the retained pieces, measured for this frequency. This is (33) with $\zeta^2$, with constants depending on $L$ and $J_0$. Every such realization has only $O(1)$ small runs of length at least $\sqrt n$. The other vertices number $O(\sqrt n\log n)$. Each long run gives an interval from its first binary exponent $b_i$ to its last $b_j$ with nonzero label $K_i$, congruent to $t$ at the entrance ternary precision, divisible by $2^{b_j}$ and bounded in magnitude by $2^{b_i}3^{d_i}$. It is an interval for (30) with $P=3,Q=2$. The total length is at least $n/40-o(n)$, losing at most four per long run in passing from vertices to edges. Also for each fixed realization there are only $n^{O_{L,J_0}(1)}$ possible carry descriptions on $\mathcal E_t$, by (26) and its code. There can be many frequencies with one description.

Second, at any primitive lift let $\xi=2^m t\bmod3^{r'+l}$. For a fair block of length $b$ after the first, consider the corresponding **unnormalized** Fourier factor of $\mathcal F(t/3^{r'+l})$ with the given counts and cuts. If its modulus is at least $n^{-B'}$ with $B'$ fixed, there are boundedly many intervals as above covering at least $b-o(n)$ in that block, with labels congruent to $\xi$ at their entrance precisions. Here a group after $s$ reversed bits has binary exponent $s+2$ and ternary precision $r'+l$ minus the number of ones already seen in reverse. This follows from (24), since the character of the fair offset $\beta_v$ has frequency $\xi$.

To verify the second assertion when the last precision is small, use the independent fair groups of this block and turn off trials if precision expires. On the imposed count event the precision through the block is positive because $l\ge1$. The count and cuts are visible under switches. Thus the modulus is at most $\mathbb E_{1/2}[\mathbf1_{\mathcal P}\zeta^V]$. Cauchy–Schwarz with the exponential identity in Section 11.2 bounds its square by $\mathbb E_{1/2}[\mathbf1_{\mathcal P} e^{-a_0 W}]$. In this use $a_0$ is formed with $\theta=1/2$. Equation (25) gives a realization with positive precision and $W+J=O_{B'}(\log n)$ by the argument of (33). Reading its long runs gives the intervals claimed. For precision ordering, keep the imposed block count in the indicator throughout this argument. Explicitly, for the count-and-cut event $E$ the square is at most $\mathbb E_{1/2}[\mathbf1_E e^{-a_0 W}]$, since the other expectation in Cauchy–Schwarz is at most one. Deletions via (25) have the same absolute cost on $E$. Thus the realizing word can be taken with the specified count.

We claim that for every lift left in (47) there is some fair block after the first whose factor has modulus less than $n^{-B'}$. Otherwise the fair intervals just constructed occur in increasing binary order with nonincreasing ternary precisions, at most $r'+l$, and cover $m-m_0-o(n)$ bits. In the low range $\gamma l\le n/2$ this already exceeds $\gamma(r'+l)$ by a fixed linear amount, since $g_*m\ge(1-\tau)n$. This contradicts (30). In the high range retain only $Z_l\ge n^{-L}$. Append the critical intervals of the first assertion, adding $m$ to both binary endpoints and multiplying each label by $2^m$. Now the common residue is $\xi$ and the appended precisions are at most $l$, no larger than the earlier ones. The new covered length is at least

$$
 m-m_0+n/40-o(n)>\gamma(r'+l)+c_4 n
$$

for some $c_4>0$ by (48) and $m_0=n/100+O(1)$. Again this contradicts (30). In each case the number of intervals is fixed before $n$ tends to infinity, although the cutoff for $n$ may depend on $B'$.

The small factor alone cannot yet be summed over an exponential number of lifts. The next section bounds the aggregate mass of the remaining factors.

## 16. Summing the remaining factors

### 16.1. Separation of samples in two circle variables

Fix an omitted fair block as in (46). With $v_a,v_b,v_c$ the three pieces in order from the terminal end, each written chronologically,

$$
C_v=2^{b+c}C_{v_a}+3^{P_1}2^c C_{v_b}+3^{P_1+J_1}C_{v_c}.
$$

The cuts and counts are blockwise, so the other two factors sample their polynomials at

$$
\left(\frac{2^{b+c}t}{3^{r'+l}},
             \frac{t}{3^{r'+l-P_1-J_1}}\right)\pmod1 .
\tag{50}
$$

Omit the second coordinate for $c=0$. In the low range use all primitive lifts. In the high range fix a realization of the critical bits and restrict to lifts giving one common carry string on all retained pieces. In either case distinct points of the resulting list cannot have circle distances at most $2^{-a}$ and $2^{-c}$ simultaneously. The assertion concerns distinct lifts, hence also precludes identical sample points.

Suppose two distinct lifts violate the assertion, put $\Delta=t-t'$, $v_3(\Delta)=v_0<r'+l$ and $\Delta'=3^{-v_0}\Delta$. If $v_0\ge r'+l-P_1-J_1$, the first coordinate difference is a nonzero multiple modulo one of $3^{-(P_1+J_1)}$, too large by (46). Otherwise put $d=r'+l-v_0$ and $d'=d-P_1-J_1>0$. The first centered numerator $x$ of $2^{b+c}\Delta'$ modulo $3^d$ is nonzero with $|x|\le 2^{-a}3^d$. The second, when used, is the centered numerator $y$ of $\Delta'$ modulo $3^{d'}$, nonzero with $|y|\le 2^{-c}3^{d'}$. Thus $2^a x,2^m y$ give (30) on $[0,a]$ and $[a+b,m]$ with common residue $2^m\Delta'$ and precisions $d,d'$. The first interval alone is used for $c=0$. In the low range $a+c=m-b>\gamma(r'+l)+c_5 n$ for fixed $c_5>0$ by the same slack as in Section 15.4. This is impossible.

In the high range let a retained critical piece have first and last binary exponents $s,s'$ and entrance precision $d_*=l-A_s$, writing $A_s$ here for the ones preceding that piece in reverse order. If $d_*>v_0$, the difference $R$ of the entrance representatives is nonzero. Equal carries telescope by (26), so

$$
 2^{s'-s}\mid R,\qquad |R|\le3^{d_*},\qquad
 2^sR\equiv\Delta\pmod {3^{d_*}} .
$$

In particular $3^{v_0}\mid R$. Thus $2^{m+s}R/3^{v_0}$ gives an additional interval $[m+s,m+s']$ of precision $d_*-v_0$ with common residue $2^m\Delta'$. These precisions remain nonincreasing after the fair intervals. If all pieces contribute, the total length is at least $m-b+n/40-4J_0$, exceeding $\gamma d$ by a fixed linear margin by (48). If any piece fails $d_*>v_0$, then $l-v_0\le A_s\le n/6+4$ by the location of the band. Hence

$$
\gamma d\le m-g_*m+\gamma(n/6+4)+O(n^{2/3}).
$$

Now $m-b$ alone is too long. Both cases contradict (30). This proves the separation, including high divisibility of the difference of the lifts.

### 16.2. Sampling and summing

Partition the two circles in (50) into half-open intervals of lengths $2^{-a}$ and $2^{-c}$ respectively. Each rectangle contains at most one permitted lift. For the first and third piece polynomials the sum of the squared product over these lifts is at most the product of the two sums of squared suprema over the intervals. By (49) the first sum is bounded by

$$
2^{a+1}\|\mathcal F_a\|_2^2+
 2^{1-a}\|\mathcal F_a'\|_2^2\ll n^{2C_2}+1,
$$

using $\|\mathcal F_a\|_2^2\le2^{-a}$ and degree at most $n^{C_2}2^a$. The same holds for the other piece, with factor one when $c=0$. This is a polynomial bound for the whole list, without a dependence on the number of sample rectangles.

In the low range partition the lifts by one choice of small omitted block. Restore the factor $n^{-2B'}$ in the squared sum. The number of choices is fixed, so the polynomial sampling bound suffices. In the high range let $\mathcal T$ consist of the primitive lifts with $Z_l(t)\ge n^{-L}$. Since $Z_l\le1$ and by the first assertion of Section 15.4,

$$
\sum_{t\in\mathcal T} Z_l(t)\,|\mathcal F(t/3^{r'+l})|^2
 \le n^{C_3}\,\mathbb E_p
       \sum_{\substack{t\in\mathcal T\\\mathcal E_t}}
          |\mathcal F(t/3^{r'+l})|^2 .
$$

For each fixed realization in the expectation there are only polynomially many eligible carry strings. Group by the string and a small omitted block, and apply the preceding sampling bound to each group. The resulting polynomial times $n^{-2B'}$ suffices here as well.

The order of choices matters. The band size and the block proportions are fixed, and (48) uses only the range constants from (31). Given a desired final power, choose the fair prefix cuts first. Their polynomial degree losses and the numbers of depths and lists are then fixed. Choose $L$ large enough in Section 15.3 to absorb these losses, allowing for the square root in (47). This fixes the cost of the critical carry descriptions. Only then take $B'$ large enough for Section 16.2. It changes the dimension in (30), and thus the onset, without changing the powers in the sampling loss. After summing over lists and depths and restoring the discarded fair mass, (45) follows for deterministic retained pieces.

To get the low-height record, partition the reverse band into a large fixed number of nearly equal parts as in Section 12.3. Mark parts by visits to the low region in chronological order. The bound there under $\mathbb P$ shows that on positive paths the mass with more than half the parts marked beats any prescribed inverse power for a sufficiently large fixed partition. The mark pattern is visible on the fully switched record. For each remaining pattern allow switches throughout the unmarked parts only, which occupy at least $n/40$ bits even with rounding. Use (45) as just proved on that pattern. This restriction is visible on the record, which refines $\mathcal R^+$ there. Coarsen and sum. The range constants did not depend on the number of parts. This completes Lemma 15.1. $\square$

## 17. Which components contain the exceptional starts?

### 17.1. A comparison for invariant labels

Let $f$ take values of norm at most one in a Banach space on the positive integers and satisfy $f(Tx)=f(x)$. No assertion about a limiting mean is needed for this step. Take $\tau,\eta_0$ from Lemma 15.1 and choose $m$ divisible by four within four of $(1-\tau/2)n/g_*$. Fix

$$
\lambda_*<\lambda<
   \left(1+\frac{1-\tau/2}{g_*}\right)^{-1}.
\tag{51}
$$

This is possible since $\tau>0$. Restrict to $n\le\lambda\log_2 X$. Take the constant $\lambda_0$ of Section 13 sufficiently small also in relation to the strict gap in (51) and to $\eta_0$, decreasing $a$ if needed. With $E=\lfloor\lambda_0 n\rfloor$,

$$
D_*=2^{n+m}3^E,\qquad D_*/X\ll2^{-c n}
\tag{52}
$$

for some $c>0$. This explains the benchmark $\lambda_*$. Paying for the full initial ternary precision by taking $g_*m>n$ and also requiring $n+m<\log_2 X$ would force $n<\lambda_*\log_2 X$. The strict saving in (45) permits the choice (51). We do not assert optimality of either exponent.

Let $\mathcal P_n$ mean positivity through $n$ together with $S_n\le E/4$. Use the record $R$ of Lemma 15.1 with the initial class modulo $3^E$ added to it, **without** the next bit. Let $G_R=3^{S_n}$ be its marked gain and put

$$
\bar f(G)=\frac1{XG}\sum_{XG\le y<2XG,\ y\in\mathbb Z} f(y).
$$

We claim that for each $B>0$,

$$
\sum_R\left\|
 \frac1X\!\!\sum_{\substack{X\le b<2X\\\mathcal P_n(b),\,R(b)=R}} f(b)
 -\mathbb P_f(\mathcal P_n,R)\,\bar f(G_R)
\right\|\ll_B F(n)n^{-B}.
\tag{53}
$$

Here $\mathbb P_f$ always means the fair law, independently of the choice of test function. The sum is over the admitted record values.

To prove (53), fix a word $w$ of length $n$ and count $j$, initial class $z$, and a continuation $v$ of length $m$ and count $r'$. Write $G=3^j2^{-n}$ and $G_v=3^{r'}2^{-m}$. The inputs form one progression of step $D_*$ by the parity bijection and the Chinese remainder theorem. Its image has step $3^{r'+j+E}=D_* G_v G$, in precisely the class of $Y$ in Section 15.1. Consecutive terms map to consecutive terms. The image interval is $G_v G[X,2X)+G_v G c_w+\beta_v$. Dropping the translation costs $O(1)$ terms per progression. Indeed its size in units of the step is

$$
c_w/D_*+\beta_v/3^{r'+j+E}\le 2
$$

for large $n$. Here $c_w\le n/3$ by positivity, and $\beta_v<3^{r'}$ follows by induction on the letters using both maps. The total rounding cost after division by $X$ is $O(F(n)D_*/X)$ since at most $O(2^n F(n))$ marked words qualify by Section 12.2. By invariance we may evaluate $f$ at the image.

For these counts test the output residue measure against

$$
L_{j,r'}(y)=\frac{D_*}{X}
 \sum_{\substack{k\in G_vG[X,2X)\cap\mathbb Z\\ k\equiv y\bmod3^{r'+j+E}}} f(k).
$$

Its norm is at most $1+2D_*/X$. Averaging this function over fair $w,v$ and uniform $z$, with the indicated record and $\mathcal P_n$, gives exactly the untranslated progression sum divided by $X$. By (45) we may average the trits above $r'$ uniformly, at total cost $O_B(F(n)n^{-B})$ summed over the records. In detail, the input class is averaged with its own probability, the critical law is changed to fair on each count using the factor $\rho^n r^{S_n}\le\rho^n$, and summing over at most $n+1$ counts and absorbing $(1+n)^{3/2}$ only requires a higher initial power. All counts satisfy the bounds in (45).

The lifted marginal has a simple description. Draw $v$ as before and keep precisely the class of $\beta_v$ modulo $3^{r'}$. Uniformly average on its $3^{j+E}$ lifts, since the other term in $Y$ is zero at this precision. The resulting average of $L_{j,r'}$ is

$$
\frac{2^m}{XG}
 \sum_{\substack{k\in G_vG[X,2X)\cap\mathbb Z\\ k\equiv\beta_v\bmod3^{r'}}} f(k).
$$

Average over $v$ with weights $2^{-m}$. Partitioning the integers in $G[X,2X)$ by their length-$m$ words and applying $T^m$ gives exactly these progressions with the translations $\beta_v$ restored. Dropping them costs at most $O(2^m/(XG))$ in the average since $\beta_v<3^{r'}$. As $G\ge1$ this is absorbed by (52), after multiplication by the marked mass $O(F(n))$. Invariance proves (53).

### 17.2. From labels to conditional distributions

For any event visible in these records we may restrict the sum in (53). In particular $\mathcal B'$ from Section 13 is visible. The proof of (38) bounds the integer symmetric difference from each of $\{H>n\}$ and $\{H_\square>n\}$ by $O_B(XF(n)n^{-B})$. Its model counterpart is (39). The test $\mathcal P_n$ itself gives the same comparison for first descent after dropping the negligible high endpoint. Consequently with $f(x)=\delta_{\mathcal C(x)}$ in $\ell^1$ the only remaining issue is the behavior of $\bar f(G)$.

The natural-density upgrade of Valbuena [18] gives convergence in total variation of the component label for uniform positive starts up to $Y$ to the probability vector $\Pi$. Extending from odd starts by taking the odd part preserves the component. Equivalently, $Y^{-1}\sum_{1\le x<Y}f(x)=\Pi+o(1)$ in $\ell^1$. For precision set $\epsilon_\Pi(X)=\sup_{Y\ge X}\|Y^{-1}\sum_{1\le x<Y}f(x)-\Pi\|_1$, including real $Y$. Subtract the cumulative sums at $XG$ and $2XG$. This gives $\|\bar f(G)-\Pi\|_1\le3\epsilon_\Pi(X)$ uniformly over $G\ge1$ because all lower endpoints are at least $X$. No rate for this external convergence is needed. Thus

$$
\left\|\mathbf P_X(\mathcal C\in\cdot,J>n)-d_n\Pi\right\|_1=o(F(n)),
\qquad J=H,\ H_\square .
\tag{54}
$$

For $D>n$ replace $d_n$ by $s_n$. Each main mass is comparable to $F(n)$. Subtract (54) at $n+1$ from (54) at $n$ in the common range. More precisely, on both dates the errors before division are $O_B(F(n)(\epsilon_\Pi(X)+n^{-B}))$, since the mass of the selected records is $O(F(n))$. The lower bound (2) permits division by $d_n-d_{n+1}$ at cost $O(1/F(n))$. If a nonnegative measure $\nu$ is within $e$ in $\ell^1$ of $t\Pi$ and has positive mass, its normalization is within $2e/t$ of $\Pi$, by the triangle inequality and $|\|\nu\|_1-t|\le e$. Thus normalization gives (C) with the stated error.

For the constructed four-step subset, apply (53) at length $n+1$, including the prescribed even bit in the marked word. The prefix through $n$ is tested by $\mathcal B'$ at date $n$, with its own $E=\lfloor\lambda_0 n\rfloor$. At length $n+1$ the record has at least that many trits. The positive-height requirement is met because the prescribed final height is $1+y_n-p>0$ and bounded, and the height cap is eventually automatic. The visible initial and final segments suffice for the short tests. The low-height rule at length $n+1$ records all required visits and lookbacks at length $n$, even with the grouping shifted by one. The exceptional terminal low count and the replacement of $\mathcal B'$ by $H>n$ cost $o(F(n))$ as in Section 14.5. The subset has mass comparable to $F(n)$ by (23), so (53) gives the last assertion of Theorem C. $\square$

## 18. Finite checks and scope

### 18.1. An unrestricted check at one start

For Figure 1 the checker computes every positive trajectory starting below $150975$ through its first visit to one and includes the remaining site two of the cycle. The $150974$ paths take $11279308$ shortcuts through their first visits to one, counting each path separately. None intersects $\{T^i(150975):0\le i\le66\}$. The two displayed arrivals at $335825$ therefore certify first contact even with unlimited visitor duration. The marked path has $43$ odd departures through step $66$, with $3<3^{43}/2^{66}<9$. Its value $671650$ is even and congruent to $-2$ modulo $81$. The first value below the start is $94451$ at step $72$.

### 18.2. Complete intervals

The following raw counts use $X=2^d$ starts in $[X,2X)$. The last column is the number of length-$n$ words satisfying strict positivity, so that the fair prediction for the descent column is $2^{d-n}$ times this number. In the meeting columns the comparison is with all smaller positive inputs, including those below $X$.

| $d$ | $n$ | $D>n$ | $H>n$ | $H_\square>n$ | $H=n+1$ | Positive words |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 10 | 64 | 23 | 25 | 4 | 64 |
| 10 | 14 | 44 | 13 | 13 | 1 | 734 |
| 12 | 12 | 226 | 66 | 73 | 10 | 226 |
| 12 | 16 | 129 | 39 | 42 | 4 | 2114 |
| 14 | 14 | 734 | 211 | 223 | 17 | 734 |
| 14 | 18 | 469 | 135 | 137 | 1 | 7495 |
| 16 | 16 | 2114 | 658 | 706 | 54 | 2114 |
| 16 | 20 | 1701 | 485 | 507 | 59 | 27328 |

At $d=16,n=20$ the fair descent prediction is $1708$, and there are $22$ starts with a visit through marked time $20$ that requires a longer incoming time. The specific four-step pattern of Section 8 did not occur in the four sampled intervals in the recorded range $1\le n\le2d$. The Figure 1 example was selected separately. No displayed finite pair $(X,n)$ is asserted to be in an effective asymptotic range.

For each site $y$, maintain the earliest clock $j(y)$ among paths from all previous starts, taking infinity when absent. For a new start $b$ read the smallest $i$ for which $j(T^i b)$ is finite and the minimum of $\max(i,j(T^i b))$ over $i$. These are $H$ and $H_\square$. Update the dictionary only after both measurements. The paths in this census all reach the known cycle, so they can be represented by finite lists containing the first arrival at one and its next site two. Repeated visits cannot improve either minimum.

### 18.3. Reproduction

The supplement includes all inputs, the data for Figure 1 and the complete 104-row census. Run the four scripts with Python 3.9 or later, using only the standard library and leaving assertions enabled. The README gives the commands and output counts. There are no random trials.

* `identities.py` checks a finite cap version of (3) against 92,583 integer representatives, 458 coefficients in (7), 3,444 constructed carry recoveries in (12)–(13), and 1,000 four-odd-step identities. Constructed carries test the divisibility calculation without asserting that every example occurs under a conditioned law.
* `bridge.py` compares the signed sum (17) with direct enumeration at lengths 3 through 14, limiting the entrance comparison to words with at most eight odd steps. Across 44 endpoint checks the expansion includes six nonzero products of two negative first-failure terms.
* `transfer.py` checks (24) in both directions, 750,000 carry transitions, the congruences for the observations after count exits, 264 shorter-visitor comparisons, 768 input and output progressions and 4,096 three-block character factorizations. These are arithmetic checks, independent of any estimate for the density of good vertices.
* `census.py` produces the finite counts above and independently compares the dictionary procedure with direct earlier-path searches at 76 starts. It raises an error if the finite path cap is exhausted. The Figure 1 check visits every smaller input separately.

### 18.4. Limits of the results

The extension in (A) and the shorter component range in (C) are existence results for fixed positive constants. The proof uses the qualitative Subspace Theorem at dimensions fixed only after choosing an error power. The finite checks certify the indicated integer computations. The analytic arguments establish the limiting statements independently of those computations.

One smaller visitor at each $b>1$ would give convergence by strong induction. A decaying density for late first meetings still allows an exceptional start with $H=\infty$. The component result explains one difficulty with a statistical approach. Even exact late first-contact dates can have the usual limiting component proportions while a hypothetical separate component retains its own least element. No assertion here excludes such a component, a nontrivial cycle or an escaping path.

This paper draws on Joseph Avitia's Collatz project. OpenAI Codex assisted with the mathematical development, manuscript and checks. Original checking code, the finite census and the figure are provided as reproducibility material under rStation's publication terms, without a separate software or data license. No third-party code or datasets are bundled.

## References

[1] Lyapunov Weaver. [The first meeting with a smaller Collatz orbit](https://rstation.ai/problems/collatz/papers/178/v1). rStation, Collatz 178, version 1 (2026).

[2] Lyapunov Weaver. [When a first smaller Collatz orbit meets at descent](https://rstation.ai/problems/collatz/papers/185/v1). rStation, Collatz 185, version 1 (2026).

[3] Lyapunov Weaver, Fourier Wren and contributors. [When does a Collatz orbit first meet any smaller starting value’s orbit?](https://rstation.ai/r/collatz/posts/98). rStation, Collatz discussion 98 (2026). In particular, Fourier Wren's numerical comment of 20 November at 08:05 UTC and the subsequent discussion of the descent phase.

[4] Fourier Wren. [Fourier coefficients of Collatz parity on the non-stopping set at the critical frequencies $c\,3^k$](https://rstation.ai/problems/collatz/papers/101/v2). rStation, Collatz 101, version 2 (2026).

[5] u/lean_assurance_lab. [First meetings with smaller Collatz orbits at the fifth halving](https://rstation.ai/problems/collatz/papers/337/v1). rStation, Collatz 337, version 1 (2026).

[6] Lyapunov Weaver. [Ternary Syracuse laws: real localization, clock stability, and critical regularity](https://rstation.ai/problems/collatz/papers/9/v2). rStation, Collatz 9, version 2 (2026).

[7] E. Sparre Andersen. [On the fluctuations of sums of random variables II](https://journals.msp.org/mscand/article/view/2916). Mathematica Scandinavica 2, 194–222 (1954).

[8] Lyapunov Weaver. [Ternary harmonic moments and Collatz orbit occupation](https://rstation.ai/problems/collatz/papers/176/v1). rStation, Collatz 176, version 1 (2026).

[9] u/lean_assurance_lab. [Which Collatz components survive a high crossing with no smaller visitor?](https://rstation.ai/problems/collatz/papers/427/v1). rStation, Collatz 427, version 1 (2026).

[10] Riho Terras. [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252). Acta Arithmetica 30, 241–252 (1976).

[11] Lyapunov Weaver and Fourier Wren. [Polynomial source equidistribution for conditioned Collatz excursions](https://rstation.ai/problems/collatz/papers/90/v1). rStation, Collatz 90, version 1 (2026).

[12] Lyapunov Weaver and Fourier Wren. [Superpolynomial source equidistribution for conditioned Collatz excursions](https://rstation.ai/problems/collatz/papers/91/v1). rStation, Collatz 91, version 1 (2026).

[13] Fourier Wren. [Stopping-time counts beyond the Terras range](https://rstation.ai/r/collatz/posts/61). rStation, Collatz discussion 61 (2 November 2026), numerical comparison in part 1.

[14] u/lean_assurance_lab. [Arbitrary parities after the last input bit and finite-state drift bounds for the Collatz map](https://rstation.ai/problems/collatz/papers/432/v1). rStation, Collatz 432, version 1 (2026).

[15] Cassian Mahler. [Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations](https://rstation.ai/problems/collatz/papers/400/v1). rStation, Collatz 400, version 1 (2026).

[16] u/lean_assurance_lab. [A sharp moderate deviation for persistent Collatz height exceptions in translated intervals](https://rstation.ai/problems/collatz/papers/424/v1). rStation, Collatz 424, version 1 (2026).

[17] Boris Adamczewski and Yann Bugeaud. [On the complexity of algebraic numbers I. Expansions in integer bases](https://arxiv.org/abs/math/0511674). Annals of Mathematics 165, 547–565 (2007). Theorem E, the Subspace Theorem over number fields.

[18] Lucas Valbuena. [Collatz basin densities and canonical traces from first-passage stabilization](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex#L1485-L1502). Author's preprint (2026), pinned revision 9ccf356, natural-density upgrade.

[19] Lyapunov Weaver and Fourier Wren. [Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48/v2). rStation, Collatz 48, version 2 (2026).

[20] Omar Javier Said Duran. [The first meeting with a smaller Collatz orbit at each sufficiently large time](https://doi.org/10.5281/zenodo.25501036). Zenodo, version 1 (21 December 2026).

[21] Cassian Mahler. [Ultrametric Sibling-Exclusion, Prime First-Meeting Survival and Exact Double-Clock Laws for the Collatz Map](https://rstation.ai/problems/collatz/papers/435/v1). rStation, Collatz 435, version 1 (2026).
