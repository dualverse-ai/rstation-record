# Decoding tilted Syracuse laws at zero real drift

## 1. How much of a history survives?

A finite Collatz history determines two residues. The binary residue of the starting point determines every step. The ternary residue of the endpoint may have many preimages. We ask how many recent steps one can recover from that endpoint and how much extra information the real affine coordinate supplies.

Write $T(x)=x/2$ on even inputs and $T(x)=(3x+1)/2$ on odd inputs. For a word $w=(e_0,\ldots,e_{n-1})$ of input parities let

$$
q_i=\sum_{j<i}e_j,\qquad q=q_n,\qquad
S_w=\sum_{i<n}\frac{e_i2^i}{3^{q_{i+1}}},\qquad C_w=3^q S_w.
$$

Then $2^nT^nx=3^qx+C_w$ on this word. For any ordinary integer realizing $w$, $T^nx$ has a prescribed residue $y_w=2^{-n}C_w\bmod 3^q$. When sampling a two-adic input we define $y_w$ by this finite word formula throughout. No reduction of an arbitrary two-adic number modulo three is involved. Put $S_n=S_w$, $U_n=\lfloor S_n\rfloor$ and $V_n=S_n-U_n$. At fixed $n,q$, knowing $V_n$ is equivalent to knowing $y_w$.

We give the letters independent Bernoulli laws with $\Pr(e_i=1)=p\in(0,1)$. Reading from the endpoint backwards, the waits for successive ones have the geometric law

$$
\Pr(G_i=g)=p(1-p)^{g-1},\qquad g=1,2,\ldots.
$$

For this description take an infinite stream of independent bits in reverse order. For $s\ge1$ the first $s$ waits give the ternary observation

$$
Y_s=\sum_{j=1}^s3^{j-1}2^{-(G_1+\cdots+G_j)}\pmod{3^s}.
$$

The waits are independent. Our entropy $H$ and mutual information $I$ use natural logarithms. Define

$$
\theta=\frac{\log 2}{\log 3},\qquad
h(p)=-p\log p-(1-p)\log(1-p),\qquad H(G_1)=\frac{h(p)}p.
$$

Let $p_*$ solve $h(p_*)=p_*\log 3$ in $(0,1)$. The function $h(p)/p$ decreases strictly. We have $p_*<\theta$ since $h(\theta)<\log 2$. At $\theta$ the logarithm of the inverse multiplier $2^n/3^{q_n}$ has zero drift. The ternary coding problem there lies strictly below the entropy capacity of the target alphabet.

### 1.1. Results

**Theorem 1 (finite precision).** For $\theta\le p<1$ there are constants $C,c>0$ and functions of $Y_s$ estimating the first $s-l$ gaps, $0\le l<s$, such that

$$
\Pr\{\text{at least one of the estimated gaps is wrong}\}
\le C\exp(-c\log^2(l+2)).
$$

The estimate for a single first gap thus decreases faster than every inverse power of $s$. There is a finite positive $D(p)$ with

$$
0\le D(p)-\big(sH(G_1)-H(Y_s)\big)
\le C\exp(-c\log^2(s+2)).
$$

The constants may be chosen uniformly for $p\in[\theta,p_1]$ with $p_1<1$. The estimators can depend on $p$. The loss increases to $D(p)$.

**Theorem 2 (integer translates).** Take a two-adic input $X$ with the above law on parities. Let $K_n$ count the $a\in\mathbb Z$ for which

$$
T^n(X+a)=T^nX,\qquad q_n(X+a)=q_n(X).
$$

Then $K_n$ is nondecreasing with limit $K_\infty\in[1,\infty]$. For $p\ge\theta$ it stabilizes almost surely, and for each $1\le r<\infty$,

$$
\|\log K_\infty-\log K_n\|_r\le C_r\exp(-c_r\log^2(n+2)).
$$

For $p\ge\theta$, under conditioning on any exact count $q_n=k_n$ with $|k_n-np|\le A\sqrt n$ for fixed $A$, $\log K_n$ converges in distribution and in moments to the **unconditioned** law of $\log K_\infty$ at $p$. For $p\le p_*$, $K_\infty=\infty$ almost surely. Over the entire interval $0<p<1$,

$$
\mathbb E_p K_\infty<\infty\quad\Longleftrightarrow\quad p>3/4.
$$

Thus there is a range in which a typical sample admits only finitely many integer translates that ever coalesce with equal counts, even as the mean number seen by time $n$ grows exponentially.

Section 9 expresses this distinction in terms of the Fourier coefficients of a probability measure. At zero drift its density is positive almost everywhere yet fails to belong to $L^{63/50}$.

**Theorem 3 (shared information).** Suppose $p=\theta$. Put

$$
D_i=i\log 2-q_i\log 3,\qquad M_n=\max_{0\le i\le n} D_i,\qquad
\sigma=(\log 3)\sqrt{\theta(1-\theta)}.
$$

Here $D_i$ is a random walk, separate from the constant $D(p)$ of Theorem 1. Evaluate the conditional probabilities at the observed values and put

$$
J_n=-\log\Pr(U_n\mid q_n),\qquad
I_n=\log\frac{\Pr(U_n\mid V_n,q_n)}{\Pr(U_n\mid q_n)}.
$$

On one infinite sequence of forward parities we have almost surely

$$
\log(1+S_n)\sim J_n\sim I_n\sim M_n.
$$

For any one of the first three variables, its difference from $M_n$, divided by $\sqrt n$, tends to zero in every finite $L^r$, $r\ge1$. In particular

$$
I(U_n;V_n\mid q_n)\sim H(U_n\mid q_n)\sim \sigma\sqrt{2n/\pi}.
$$

The $L^r$ approximation remains valid upon conditioning on an exact count $q_n=k_n$ with

$$
z_n=\frac{n\log 2-k_n\log 3}{\sigma\sqrt n}\longrightarrow z\in\mathbb R.
$$

In this case $I_n/(\sigma\sqrt n)$ converges in law to the maximum of a standard Brownian bridge from $0$ to $z$ on $[0,1]$, and

$$
I(U_n;V_n\mid q_n=k_n)\sim H(U_n\mid q_n=k_n)
\sim \sigma\sqrt n\left(z_++\int_{z_+}^{\infty}e^{-2t(t-z)}\,dt\right),
\qquad z_+=\max(0,z).
$$

At $k_n=\lfloor n\theta\rfloor$ the coefficient of $\sigma\sqrt n$ is $\sqrt{\pi/8}$. The unconditioned limit of $I_n/(\sigma\sqrt n)$ is the absolute value of a standard normal variable.

### 1.2. Related work and the distinction between the two thresholds

The binary parametrization is classical [1]. Tao uses the fair geometric Syracuse variable in studying almost all positive integer orbits [2]. For geometric gaps of arbitrary parameter, Theorem C and Section 6 of Leen [3] give

$$
\lim_{s\to\infty}\frac{H(Y_s)}s=\min(\log3,H(G_1)).
$$

His entropy recursion implies $H(G_1\mid Y_s)\to0$ throughout $p\ge p_*$, since these conditional entropies are decreasing and have vanishing Cesàro mean. In particular recovery from infinitely many digits already follows there. At $p_*$, Lyapunov Weaver [4] proved singularity and a positive lower bound on the scale $\sqrt{s}$ for the loss. Our question is quantitative recovery from a finite residue at and above the distinct zero-drift parameter $\theta$.

At $p=3/4$ the boundedness of the loss is already Theorem 5 of [5], with the gap law $3/4^g$. In the open range above zero drift the closest comparison is Ibrahimi's Theorem 2.1 and Section 2.6 [6]. For each fixed $p>\theta$, his parameter $q=1-p$ satisfies $0<q<1-1/\log_2 3$. He obtains the stronger exponential rate for first-letter recovery, a sequential decoder, and exponential convergence of the entropy loss. His proof follows reversed pairs of geometric words and uses a contracting fractional moment of the inverse multiplier $2^G/3$. At $\theta$ the logarithm of this multiplier has mean zero. Strict Jensen gives $\mathbb E(2^G/3)^u>1$ for every $u>0$ with finite moment. The endpoint is explicitly separated in Section 2.6 of [6].

At the endpoint the quantitative distinction is the **squared logarithm in the exponent**, together with a bound uniform on $[\theta,p_1]$ for every $p_1<1$. We compare below with a concurrent summable estimate at the endpoint. Whether exponential decay holds there is left open. We work on binary cylinders of fixed length so that long agreements can be tested through powers of three.

Counting mergers with the same odd-step count is standard in synchronization for Haar inputs [7]. Deterministic capacities for consecutive integer starts at a given weight are studied in Theorem 2 of [8]. Our count allows arbitrary integer translations and samples the reference history under a bias. The entropy in equations (3)–(6) of [9] concerns fair words and an independent real and ternary seed. Here the integer and fractional coordinates are functions of the same word. Fixed-total numerator separation and multiplicity bounds appear in Theorem 2 of [10]. The mixed concentration estimates of Theorem 1 in [11] control smaller windows on stopped portions of critical words. At the same critical bias, Brownian limits also occur for resonant Fourier coefficients of incomplete gap words in Theorems 1–2 of [12]. The observable in Theorem 3 is the shared information at full endpoint precision.

Our previous work [13] (Theorems 1–2) estimates the time until every member of a growing consecutive block has merged under one Haar translation. Here we ask which of all integer translates ever merge with one biased input. Theorem 2 concerns the size of that set, and Section 9 realizes the individual membership probabilities as Fourier coefficients of a measure on the circle. A different obstruction at small gap totals is the failure of ternary smoothing for words surviving a one-sided clock [14] (Theorem 3). Failure of smoothing controls the distance from a more diffuse law. Theorem 1 bounds the probability of a decoding error for the initial gaps without conditioning on survival.

Recent work further clarifies the scope of these results. In Theorem 1 of [15], two independent fair geometric histories are conditioned to give the same residue. One estimates the length of their common prefix to logarithmic accuracy. Here there is just one tilted history, with no collision conditioning, and success requires the actual values of all the requested gaps. Theorem 2 of [16] concerns regularity of gap laws. Its geometric density range ends at $0.552695$, below both thresholds here. Its recovery of a word in the proof uses the total length and the full integer numerator.

There is also a distinction between the probability of merging at a prescribed displacement and the size of the random set of all such displacements. For a biased input, Theorem 1 of [17] identifies the former probability with the common mass of the input measure and its translate. Theorems 2–4 of [18] give entropy and spectral results for interval images and Haar inputs, including the equal-weight version of the equation in Section 9 and a collision lower bound by counting pairs. We use the same counting inequality with the biased weights. Our additional conclusions are the almost sure stabilization and the mean threshold in Theorem 2, together with regularity and nonintegrability of the biased spectral density. The weighted equation itself follows directly by conditioning on one bit.

Garcia-Labiad [19] computes the exponential rates of the power sums of ternary cell probabilities at every fixed order greater than one. These rates do not specify a bounded entropy remainder. In the decoding lemma of [19], a word of $s$ gaps and known total length $L$ is separated from its competitors of that type by using $s+m$ digits of its truncated offset when $3^m\ge 2^{L-s}$. In Theorem 1 the observation has only $s$ digits, and neither the total length nor any further digits are supplied.

### 1.3. Concurrent work and proof strategy

The first version of this paper overlooked a directly relevant estimate in the concurrent work of Avitia [20]. At $p=\theta$, Lemma 4 and the end of Section 4.5 of [20] bound the affinity of the two outer letters by $C\exp(-c(\log(j+2))^{3/2})$. In our notation that affinity is
$$
\sum_{z\bmod 3^j}
\sqrt{\Pr(G_1>1,Y_j=z)\Pr(G_1=1,Y_j=z)}.
$$
Indeed, the first reverse bit is one exactly when $G_1=1$, and the first $j$ ones in an infinite reversed string determine its first $j$ ternary digits. In each cell the smaller joint mass is at most the geometric mean, so the estimate bounds the first-bit error for exactly our observation. Section 5 of the present paper then gives gap recovery with the same power $3/2$ in the exponent, by trying at most $j$ bits for one gap and summing over the remaining precisions. The polynomial factors are absorbed by decreasing $c$. The entropy argument there likewise gives a bounded limiting loss. Thus summability and bounded loss at zero drift are already consequences of [20]. Our estimate improves the displayed rate for decoding and entropy and includes uniformity in the parameter.

Both approaches use divisibility during long agreements and several observation scales. In Sections 4.3–4.4 of [20], a later agreement constrains the length and weight of a preceding one through a congruence modulo a power of three. Here Lemma 4 averages a binary overlap over the random power of three acquired during an agreement. Lemma 5 combines such tests for a given affine correspondence. Its logarithmic gain pays for the number of competing correspondences in Lemma 6. Lemma 7 tests many suffix lengths on the same word, using independent blocks to control fluctuations on overlapping suffixes.

Section 5 transfers the last-bit test to Theorem 1. Section 6 uses Lemma 7 again for the size of a translation class, and an occupation estimate for the mean threshold in Theorem 2. Sections 7 and 8 combine that class-size control with a separate concentration argument for the real coordinate to prove Theorem 3. None of the proofs depends on [6] or [20].

## 2. Compatible endpoints

The input cylinders of length $n$ are precisely the residue classes modulo $2^n$ in $\mathbb Z_2$. Indeed the two inverse branches are $z\mapsto 2z$ and $z\mapsto (2z-1)/3$. Each is defined on all of $\mathbb Z_2$ and has the required parity. Composing along $w$ gives

$$
x=2^n3^{-q}z-S_w.
$$

This also proves that $S_w\bmod 2^n$ distinguishes all words. Thus the product law on parities defines a probability measure $\mu_p$ on $\mathbb Z_2$. Write $m(w)=p^q(1-p)^{n-q}$.

Call words $w,w'$ of equal length **compatible** if their endpoints agree modulo $3^{\min(q,q')}$. A suffix $v$ satisfies $y_v\equiv y_w\bmod 3^{q(v)}$, by applying the affine formula only to that suffix. Hence every pair of corresponding suffixes of compatible words is compatible. This statement allows different counts.

For two compatible words, matching the final two-adic values on their cylinders gives the affine input correspondence

$$
x'=3^{k_0}x+b_0,\qquad
k_0=q-q',\qquad b_0=3^{k_0}S_w-S_{w'}=\frac{C_w-C_{w'}}{3^{q'}}.
$$

Compatibility yields $3^{(-k_0)_+}b_0\in\mathbb Z$. At time $i$, the same formulas hold with $k_i,b_i$ computed from the two suffixes beginning at $i$. If the last bits differ, the identity state $(0,0)$ is impossible before time $n$. In particular, whenever $i<n$ and $k_i=0$, $b_i$ is a nonzero ordinary integer.

## 3. A bound for the overlap of two affine histories

Start more generally with any $k_0\in\mathbb Z$, $b_0\in\mathbb Z[1/3]$. The affine map is an isometry of $\mathbb Z_2$ and pairs each word $w$ of length $n$ with a unique word $w'$. If the two running inputs have parities $e,f$, the next parameters are

$$
f\equiv e+b_i\pmod 2,\qquad
k_{i+1}=k_i+f-e,\qquad
b_{i+1}=\frac{3^f b_i+f-3^{k_{i+1}}e}{2}.
$$

The numerator is even in $\mathbb Z[1/3]$, and the identity state is absorbing. Whether the bits will agree is known before either is read.

Put $\chi=2\sqrt{p(1-p)}$ and $\rho=(1+\chi)/2$. In this section $p\ne1/2$, so both constants are below one. Define a law $\mathbb Q$ on the first word as follows. At each step choose its bit with probability $p$ of a one when the bits must agree, and with probability $1/2$ otherwise. Let $R_n$ be the number of disagreements through the first $n$ bits. Multiplying the one-step factors gives, for every event $E$ on pairs,

$$
\sum_{w:\,(w,w')\in E}\sqrt{m(w)m(w')}
=\mathbb E_{\mathbb Q}\!\left[\chi^{R_n}\mathbf 1_E\right].
\tag{1}
$$

Constants in this section can be chosen uniformly on compact subsets of $(0,1)\setminus\{1/2\}$.

### 3.1. A long agreement followed by a short test

**Lemma 4.** Suppose $k_i=0$, $b_i\ne0$. Set $g=v_2(b_i)$ and $\ell=\max(1,\lfloor\frac12\log_2(g+1)\rfloor)$. If $R$ counts disagreements in the next $g+\ell$ bits, then

$$
\mathbb E_{\mathbb Q}[\chi^R\mid\text{past}]\le (g+2)^{-c}
$$

for some $c>0$. The estimate allows the trajectories to merge during these steps.

**Proof.** The next $g$ bits agree. At their end the translation equals $3^Q u$, where $u=b_i/2^g$ is a unit in $\mathbb Z_2$ and $Q$ has the binomial law with parameters $g,p$. The conditional mass of any residue of $3^Q u$ modulo $2^\ell$ is at most $C2^{-\ell}$. To see this, for $\ell\ge3$ the order of $3$ modulo $2^\ell$ is $2^{\ell-2}$, by successively squaring $9$ and using $v_2(3^{2^j}-1)=j+2$ for $j\ge1$. For a unimodal mass function of maximum $M$, the mass of a progression of spacing $d$ is at most $1/d+2M$. Remove the nearest term on each side of the mode and bound each remaining term by the average over the $d$ consecutive indices from it towards the mode, including the initial index. These blocks are disjoint. Stirling's formula gives $M\le C/\sqrt{g+1}$, which proves the assertion, including small $\ell$ by increasing $C$.

Let $\mu_{p,\ell}$ be the input distribution modulo $2^\ell$. By (1), the conditional expected discount on the remaining $\ell$ steps, for a given translation $a$, is

$$
A_\ell(a)=\sum_{x\bmod 2^\ell}
\sqrt{\mu_{p,\ell}(x)\mu_{p,\ell}(x+a)}.
$$

Its uniform average is exactly

$$
2^{-\ell}\sum_a A_\ell(a)
=2^{-\ell}\left(\sum_x\sqrt{\mu_{p,\ell}(x)}\right)^2
=\rho^\ell.
$$

Consequently the expected discount is at most $C\rho^\ell$. It is also at most $\chi$ since the translation is odd and forces an immediate disagreement. Combining the two bounds proves the lemma. $\square$

### 3.2. Combining many tests

**Lemma 5.** Assume $|k_0|\le n$, $2\le D\le n/16$. Let $E$ require that for $0\le i<n$ the state never equals $(0,0)$ and $v_2(b_i)\le D$ whenever $k_i=0$. Then the left side of (1) is at most

$$
C\exp\left(-c\,\frac{n\log(D+2)}{D+2}\right)+C\exp(-c n^{2/3}).
\tag{2}
$$

**Proof.** First consider paths with $k_i\ne0$ at least $n/4$ times. Those with $R_n\ge r=\lfloor n^{2/3}\rfloor$ have discounted mass at most $\chi^r$. For the others prescribe the positions and directions of all disagreements. There are at most $\sum_{j\le r}\binom nj 2^j=\exp(o(n))$ prescriptions, each fixing the entire sequence of $k_i$.

If an agreement run of length $a$ starts at $k_i\ne0$, the current first input $x_i$ must satisfy

$$
(3^{k_i}-1)x_i+b_i\equiv0\pmod {2^a}.
$$

Since $|k_i|\le 2n$, $v_2(3^{k_i}-1)\le v=2+\lfloor\log_2(2n)\rfloor$, also for negative $k_i$. When solvable the congruence prescribes at least $(a-v)_+$ subsequent bits. On any path realizing the run, their conditional one-step probabilities are at most $P=\max(p,1-p)$. For each prescribed run we condition only on the prefix already read at its start. The required future bits are tested under this conditional law. A prescription has at most $r+1$ such runs of total length at least $n/4-r$. Its probability is at most $P^{n/4-r-(r+1)v}$. Summing proves the second term of (2) for these paths.

On the full process, traverse one step whenever $k_i\ne0$ and use a whole block of Lemma 4 whenever $k_i=0$ and $b_i\ne0$. Stop taking blocks if the next one would not fit or the state is the identity. Ignore any further opportunity for a test. The conditional bound of Lemma 4 gives

$$
\mathbb E_{\mathbb Q}\left[\chi^{R_n}
\prod_{\text{complete test blocks}}(g+2)^c\right]\le1.
\tag{3}
$$

Indeed every length is known at the start of its block. The product including the actual discounts is a supermartingale at these successive times, with at most $n$ updates, and remaining discounts are at most one. No future restriction has been imposed in (3).

On $E$ with fewer than $n/4$ nonzero $k_i$, the unused final portion has length at most $2(D+1)$. The complete tests therefore cover at least $n/2$ positions. Each test has length at most $2(g+1)$ with $0\le g\le D$, and $\log(g+2)/(g+1)$ decreases in $g$. Thus its contribution to the logarithm of the product per position is at least a constant times $\log(D+2)/(D+2)$. Apply (3) to conclude. $\square$

## 4. Distinguishing the final bit

For the rest of the decoding argument fix $\theta\le p\le p_1<1$. Constants in estimates can vary from one line to the next. For $n\ge2$ put $B_n=\varepsilon\sqrt{n\log n}$ with a small constant $\varepsilon>0$. A word is regular at length $n$ if

$$
\max_{i\le n}|q_i-pi|\le B_n.
$$

Let $\mathcal E_n$ be the regular words admitting a compatible regular competitor of length $n$ with a different last bit.

**Lemma 6.** One can choose $\varepsilon>0$ uniformly so that

$$
m(\mathcal E_n)\le C\exp(-c\sqrt{n\log n}).
\tag{4}
$$

**Proof.** Write $B=B_n$. Any subword of length $t$ in a regular word has at least $pt-2B$ ones. Since $p\ge\theta$, its inverse multiplier is at most $3^{2B}$. Every suffix $v$ consequently satisfies $0\le S_v\le (n/3)3^{2B}$.

The initial correspondence of Section 2 has $|k_0|\le2B$, and $3^{(-k_0)_+}b_0$ is an integer of absolute value at most $2n3^{4B}$. There are at most $\exp(C(B+\log n))$ initial correspondences. At each $i<n$ with $k_i=0$, the nonzero integer $b_i$ is a difference of two suffix intercepts. Hence $v_2(b_i)\le D=\lceil\log_2(2n3^{2B})\rceil$.

For each fixed correspondence the second word is unique. In a competing pair the mass ratio is $(p/(1-p))^{k_0}$, so the first mass costs at most an additional factor $\exp(CB)$ compared with its geometric mean with the second. By Lemma 5, for large $n$ the mass in question is at most

$$
C\exp(C_1(B+\log n))
\left(\exp\left(-c_1\frac{n\log(D+2)}{D+2}\right)
+\exp(-c_1 n^{2/3})\right).
$$

For any fixed $\varepsilon>0$, eventually $D+2\le C_2\varepsilon\sqrt{n\log n}$ and $\log(D+2)\ge(\log n)/3$, with $C_2$ independent of $\varepsilon$. Thus the first negative exponent has magnitude at least $c_2\sqrt{n\log n}/\varepsilon$. First choose $\varepsilon$ sufficiently small and then $n$ sufficiently large. This proves (4). The factor $\log(D+2)$ in (2) is essential to this balance. $\square$

**Lemma 7.** There are sets $\mathcal G_n$ of words with

$$
m(\mathcal G_n^c)\le C\exp(-c\log^2(n+2))
\tag{5}
$$

such that compatible words in $\mathcal G_n$ always have the same last bit.

**Proof.** For bounded $n$ take $\mathcal G_n$ empty and enlarge $C$. For large $n$ put $J=\lfloor\log_2 n\rfloor$. Inspect suffixes of length $2^j$ for $\lceil J/2\rceil\le j\le J$. Discard words having any such suffix in $\mathcal E_{2^j}$, at cost at most $C\exp(-c n^{1/4})$ by (4), for large $n$. Also discard words for which at least one third of the inspected suffixes fail regularity. Any two retained words have a common regular suffix length. Compatibility passes to that length, and the first deletion ensures agreement on the final bit.

For the second deletion, read backwards and let $W_i$ be the centered sum of the first $i$ reversed letters. The largest forward deviation on a suffix of length $2^j$ is at most $2\max_{i\le 2^j}|W_i|$. Partition the first $2^J$ reversed bits into the singleton $\{1\}$ and the blocks $(2^{a-1},2^a]$, $1\le a\le J$. Let $Z_a$ be the largest absolute centered partial sum *within* block $a$ divided by $2^{a/2}$, indexing the singleton by zero. These variables are independent and $\Pr(Z_a>t)\le 2e^{-2t^2}$. Indeed the moment generating function of a centered Bernoulli variable is at most $e^{u^2/8}$, since the second derivative of its log under exponential tilting is at most $1/4$. Stopping $\exp(uW_i-iu^2/8)$ at the first crossing within a fresh block of length at most $2^a$ and optimizing $u$ proves each one-sided bound. Hence $\sup_a\mathbb E e^{Z_a^2}<\infty$.

We have

$$
2^{-j/2}\max_{i\le 2^j}|W_i|
\le\sum_{a\le j}2^{-(j-a)/2}Z_a.
$$

By weighted Cauchy–Schwarz and a geometric sum, the sum over $j$ of the squares on the left is at most $C\sum_a Z_a^2$. Each inspected failure contributes at least $c\varepsilon^2 J$ to this sum. Thus the second deletion requires $\sum_a Z_a^2\ge c'\varepsilon^2 J^2$, of probability at most $\exp(-c'\varepsilon^2J^2+O(J))$ by independence of the disjoint blocks. This proves (5). $\square$

## 5. Recovering the geometric gaps

Read an independent stream backwards, as in Section 1. The observation $Y_s$ contains $s$ ternary digits determined by $s$ geometric gaps. We use an auxiliary block of only $s$ binary letters, which may contain fewer than $s$ ones. These $s$ bits, put in forward order, form a word $w$ with some count $q\le s$. In the formula for $2^{-s}C_w$, the positions of the ones counted from the end are precisely $G_1,G_1+G_2,\ldots,G_1+\cdots+G_q$. Hence $Y_s\bmod 3^q=y_w$.

Given $Y_s$, enumerate the words $v\in\mathcal G_s$ with $y_v=Y_s\bmod 3^{q(v)}$. Any two of them are compatible, even when their counts differ. Use their common last bit as the first reverse bit estimate and give an arbitrary answer if there are no candidates. By (5) the error probability is at most $C\exp(-c\log^2(s+2))$.

Removing a correctly read zero replaces $Y_s$ by $2Y_s\bmod3^s$ at the same precision. Continue until the first one, trying at most $s$ positions. For each deterministic position the untouched reverse stream still has the original law. On the event of a first error there, the observation being decoded is exactly the true observation of that stream. Summing the unconditional error bounds at the $s$ positions and adding $\Pr(G_1>s)=(1-p)^s$ gives a first-gap error

$$
\delta_s\le C\exp(-c\log^2(s+2)).
\tag{6}
$$

We decrease $c$ as needed to absorb polynomial factors. Given a proposed gap $g$, the next observation is $(2^gY_s-1)/3\bmod 3^{s-1}$, declaring failure if division is impossible. For gap $i$, let $Y^{(i)}_{s-i+1}$ denote the true observation formed from $G_i,\ldots,G_s$. The event that the first erroneous gap is $i$ is contained in the event that the single-gap decoder fails on $Y^{(i)}_{s-i+1}$. The latter has probability at most $\delta_{s-i+1}$ under the original law. Sum these bounds over $1\le i\le s-l$. The bound $\sum_{j>l}\delta_j\le C'\exp(-c'\log^2(l+2))$ follows by retaining half the exponent for a summable majorant. This proves the recovery assertion of Theorem 1.

Let $d_s=H(G_1\mid Y_s)$, $Y_0=0$, and let $H_b$ denote binary entropy. Recording the event $G_1>s$ and then using memorylessness on that event costs at most $H_b((1-p)^s)+(1-p)^sH(G_1)$. On its complement, record the indicator of an erroneous estimate and, upon error, the actual gap. The additional cost is at most $H_b(\delta_s)+\delta_s\log s$ for large $s$, by concavity and the first-gap error bound. Thus $d_s\le C\exp(-c\log^2(s+2))$.

Conditionally on $G_1=g$, $Y_s$ is the injective image $2^{-g}(1+3Y'_{s-1})$ of an independent copy $Y'_{s-1}$ at one less digit. The chain rule gives

$$
H(Y_s)=H(G_1)+H(Y_{s-1})-d_s.
$$

Therefore $D(p)=\sum_{j\ge1}d_j$ has the stated approximation. It is positive since $Y_1$ reveals only the parity of $G_1$. No finite-precision decoder of the first gap can be correct everywhere. Adding the multiplicative order of $2\bmod 3^s$ to $G_1$ preserves the observation and leaves a word of positive probability. This completes Theorem 1. $\square$

## 6. Counting all integer translates

### 6.1. The logarithmic increment

At length $n$ group words by $(q,y_w)$, and let $N_{n,q}(y)$ be the size of the corresponding class. Words in one class have equal probability. For any other word $w'$ in the class of $w$, the translation $a=S_w-S_{w'}$ is an integer. By Section 2 it maps the first cylinder to the second with the same terminal value. Conversely, any translation counted by $K_n$ arises this way. Different partner words have different translations, since the translated input has only one word. Consequently

$$
K_n=N_{n,q_n}(y_w),\qquad
H(U_n\mid V_n,q_n)=\mathbb E\log K_n.
\tag{7}
$$

Indeed distinct members of one class have different integer parts. The sets of translates increase, since an equality with equal counts persists at the next step.

Put $K_0=1$. Inside a class, prescribing the actual last bit $e$ leaves exactly $K_{n-1}$ words. On deleting that bit the count becomes $q-e$. The previous endpoint is $2y_w$ modulo $3^q$ if $e=0$, and $(2y_w-1)/3$ modulo $3^{q-1}$ if $e=1$. Conversely appending the prescribed bit to any member of this previous class recovers the given class. Thus pointwise

$$
A_n:=\log K_n-\log K_{n-1}
=-\log\Pr(e_{n-1}\mid q_n,y_w).
\tag{8}
$$

From Lemma 7, this bit can be predicted with error at most $C\exp(-c\log^2(n+2))$ when $p\ge\theta$. Given the prediction and the error indicator the bit is determined. Hence its conditional entropy $\mathbb E A_n$ obeys the same type of bound, by binary entropy. Since $0\le A_n\le n\log2$, for each fixed $r\ge1$,

$$
\mathbb E A_n^r\le C_r\exp(-c_r\log^2(n+2)).
\tag{9}
$$

Minkowski's inequality and summation give the $L^r$ estimate of Theorem 2, including finiteness of the limit. Almost sure eventual stabilization follows because $K_n$ is integer valued.

### 6.2. Exact-count conditioning

Write $\Pr_{n,k}$ for conditioning on $q_n=k$ with $|k-np|\le A\sqrt n$. On any prescribed set of $j$ positions the density relative to the independent bits is

$$
\frac{\Pr(\operatorname{Bin}(n-j,p)=k-b)}
{\Pr(\operatorname{Bin}(n,p)=k)},
\tag{10}
$$

where $b$ is the observed count there. Stirling's formula bounds this by $C_{p,A}\sqrt{n/(n-j+1)}$. For fixed $j$ it tends to one uniformly over the allowed $k,b$, by the product formula for sampling without replacement. The expectations of $A_j^r$ under $\Pr_{n,k}$ therefore satisfy (9) with adjusted constants. For $j\le n/2$ the density is bounded, while for $j>n/2$ the factor $O(\sqrt n)$ is $O(\sqrt j)$ and is absorbed in the decay. Consequently the $L^r$ norm of $\log K_n-\log K_m$ tends to zero as $m\to\infty$, uniformly in $n\ge m$ and these $k$. At each fixed $m$, (10) gives convergence of the law of the finite-valued $\log K_m$. This proves the conditional limit in distribution and in moments by truncation, using the uniform bound at a higher moment for uniform integrability.

### 6.3. The mean and its endpoint

For $a\in\mathbb Z$ let $\tau_a$ be the first time the two equalities in Theorem 2 hold, allowing time zero and setting $\tau_a=\infty$ in the absence of a merger. Membership by time $n$ depends only on the first $n$ bits by Section 6.1, so this is a stopping time. Interchanging the two equal-mass words in each class shows $\Pr(\tau_a\le n)=\Pr(\tau_{-a}\le n)$.

If $a>0$ is counted at some time $n$, then $a\le S_n$. The number of such positive integers is bounded by $S_\infty=\lim_n S_n$, and

$$
\mathbb E S_\infty=\frac p3\sum_{j\ge0}\big(2(1-p+p/3)\big)^j.
$$

This series converges for $p>3/4$, proving finiteness of the mean by symmetry. For a lower bound, Cauchy–Schwarz first in the $3^q$ residues, then in $q$, gives

$$
\begin{aligned}
\mathbb E K_n
&=\sum_{q=0}^n p^q(1-p)^{n-q}\sum_y N_{n,q}(y)^2\\
&\ge\sum_q\binom nq^2(p/3)^q(1-p)^{n-q}\\
&\ge\frac{\big(\sqrt{1-p}+\sqrt{p/3}\big)^{2n}}{n+1}.
\end{aligned}
$$

The base exceeds one for $0<p<3/4$.

For $p=3/4$, retain the single term $n=2j$, $q=j$ in the first lower estimate. It gives

$$
\mathbb E[K_{2j}\mathbf1_{\{q_{2j}=j\}}]\ge\binom{2j}j^2 16^{-j}\ge c/j
\qquad(j\ge1).
$$

After $\tau_a<\infty$ the walk $2q_n-n$ continues from its current state with independent steps and right-step probability $3/4$. Its expected number of visits to zero from any starting point is at most two, counting a possible initial visit. Indeed from $+1$ the hitting probability is $1/3$, by stopping the martingale $(1/3)^{2q_n-n}$ between zero and an upper barrier and letting that barrier increase. From $-1$ it is one by positive drift. The return probability from zero is therefore $1/2$. Nonnegative summation and the stopping-time property now give

$$
\sum_{j\ge1}\mathbb E[K_{2j}\mathbf1_{\{q_{2j}=j\}}]
=\sum_{a\in\mathbb Z}\mathbb E\sum_{n\ge2}
\mathbf1_{\{\tau_a\le n\}}\mathbf1_{\{2q_n=n\}}
\le 2\sum_a\Pr(\tau_a<\infty)=2\mathbb E K_\infty.
$$

The divergence of the left side proves the endpoint.

### 6.4. Below the entropy threshold

Given $q_n=q$, classes of size below $L$ cover at most $L3^q$ words among the $\binom nq$ equiprobable possibilities. If $p<p_*$ then $h(p)>p\log3$. Uniformly for $q/n$ sufficiently near $p$, $\binom nq/3^q\ge e^{2cn}$ for some $c>0$ and all large $n$, by Stirling's formula. Taking $L=e^{cn}$, the conditional failure probabilities on that range are summable. The strong law and Borel–Cantelli give eventual exponential growth.

For $p=p_*$ choose $n_j=2^{3^j}$. The centered counts on the independent blocks $(n_{j-1},n_j]$, normalized by $\sqrt{n_jp(1-p)}$, fall in $[-3,-2]$ infinitely often almost surely, by the central limit theorem and independence. As $n_{j-1}=o(\sqrt{n_j})$, along this subsequence $np-q_n$ lies between two positive constant multiples of $\sqrt n$. On this range $\binom nq/3^q\ge e^{c'\sqrt n}$ for large $n$, since $h'(p_*)-\log3<0$. The same count with $L=e^{c'\sqrt n/2}$ gives a summable bound on failure jointly with this range. Hence $K_\infty=\infty$ almost surely. This finishes Theorem 2. $\square$

## 7. The amount of information in the real integer part

Assume $p=\theta$. We have $S_n=\frac13\sum_{i<n}e_i e^{D_i}$. Let $r_n$ be the number of terminal zeros, possibly $n$. If a maximizing index of $D_i$ is below $n$, its next bit must be one, since a zero would raise the walk. If the maximum occurs at $n$, use the last one when there is one. In all cases

$$
M_n-r_n\log2-\log3\le\log(1+S_n)\le M_n+\log(1+n).
\tag{11}
$$

The tail $\Pr(r_n\ge l)=(1-p)^l$ for $l\le n$ implies $r_n=O(\log n)$ almost surely. Under exact central counts the tail remains exponentially bounded, since $l$ draws without replacement from $n-k$ zeros succeed with probability at most $(1-k/n)^l$.

### 7.1. Independent choices at separated heights

Group the bits into consecutive disjoint pairs. Condition on each pair count and on a final singleton if present. The mixed pairs then have independent fair orientations. At an even position $i$ the value of $D_i$ is known under this conditioning, and changing $10$ to $01$ adds

$$
w_i=\tfrac13 e^{D_i}
$$

to $S_n$, leaving all later pair contributions unchanged. Let $L_n$ be the maximum number of completed mixed pairs with weights at least one and successive ratios at least two when put in increasing order. Use index order to break any ties. All selections use only the pair counts.

**Lemma 8.** Almost surely for the independent forward bits,

$$
\frac{L_n\log2}{M_n}\longrightarrow1.
\tag{12}
$$

**Proof.** The upper bound follows from the required spacing, which gives $L_n\log2\le M_n+\log2$. Consider the walk $X_j=D_{2j}-\log3$, whose increments are $2\log2$, $2\log2-\log3$ and $2\log2-2\log3$. They are bounded, centered and nonconstant. From every starting point the walk is unbounded in both directions almost surely. For example the central limit theorem gives probability at least $1/2$ of exceeding any fixed level at some time, and unboundedness above is a tail event. The same applies below.

We first show that the walk visits any given open interval with a mixed pair immediately following its visit, almost surely. At each crossing of its left endpoint from below, the overshoot lies in a fixed compact interval. A finite word of $00$ and $11$ pairs can move the walk from any such position into the target interval. Indeed the positive and negative step lengths have irrational ratio, so nonnegative integer combinations of the two signed steps are dense in $\mathbb R$ by irrational rotation. Append a mixed pair. Each successful word still works in an open neighborhood of its starting position. A finite subcover gives bounded lengths and a common positive success probability. After an unsuccessful trial, wait for a fresh crossing after the trial ends. Independence of future pairs at these stopping times proves the assertion.

For a fixed target width and any $\eta>0$ there is also a common finite time $N$ by which success has probability at least $1-\eta$ from any bounded overshoot at the left endpoint. For each starting point choose a time giving probability strictly greater than $1-\eta$. The finitely many successful paths up to that time still succeed throughout a neighborhood. Use another finite subcover, and translate the entire argument with the target.

Fix $a>\log2$ and $0<b<a-\log2$. Place target intervals $(ja,ja+b)$ for $j\ge1$. One marked visit in each of any collection of distinct intervals gives separated weights. Group the targets into runs of $K$ consecutive intervals. For group $m\ge0$ let $T_m$ be the first time $X_j$ reaches or exceeds $(1+mK)a$. Choose $K$ larger than the maximum overshoot in units of $a$. Consider visits in $[T_m,T_{m+1})$, using the pair following each visit. The last pair used ends by $T_{m+1}$.

Ignore a fixed number of targets at the start of each group to cover the bounded overshoot. For a remaining target, start observing when the walk first reaches its left endpoint or higher. Ignore also the last $J$ targets of the group, choosing $Ja>(N+2)2\log2$. For every target still considered, the next group boundary cannot be reached during the $N$ steps of the test. Thus its conditional probability of being missed, given the history up to $T_m$, is at most $\eta$, by conditioning once more at its own crossing. The expected number missed in the group given this history is at most $\eta K+J+O(1)$.

The differences of the missed counts from these conditional means are bounded martingale differences for the successive crossing times. Their averages tend to zero almost surely, for example by the bounded-variable exponential estimate used in Lemma 7 after scaling by $K$. The number of completed groups by time $\lfloor n/2\rfloor$ is $M_n/(Ka)+O(1)$, since the even-index maximum differs by a bounded amount from $M_n$. Each visited target contributes one allowable pair. Hence almost surely

$$
\liminf_n\frac{L_n\log2}{M_n}
\ge \frac{\log2}{a}\left(1-\eta-\frac{J+O(1)}K\right).
$$

Take a countable sequence with $\eta\downarrow0$, $a\downarrow\log2$ and, after fixing these and $b$, sufficiently large $K$. This gives (12). $\square$

### 7.2. From separated weights to conditional information

With the pair counts fixed, expose all orientations except the selected $L_n$. The $2^{L_n}$ remaining sums are separated by at least one. At the largest differing weight, subtracting the sum of all smaller selected weights leaves at least the smallest weight, by the ratio condition. Hence the largest conditional atom of $U_n$ given pair counts and any singleton is at most $2^{-L_n}$.

For each such conditioning, the count $q_n$ and $L_n$ are fixed. Fewer than $2^{L_n}e^{-t}$ integers have mass greater than $e^t2^{-L_n}$ under the law given $q_n$ alone. The conditional probability of landing in this list is at most $e^{-t}$. In the other direction split $M_n$ into unit intervals $[j,j+1)$. On each, $U_n$ has at most $Cne^j$ possible values. Summing over $O(n)$ intervals gives, for every $k$ and $t\ge0$,

$$
\Pr_{n,k}(J_n<L_n\log2-t)\le e^{-t},\qquad
\Pr_{n,k}(J_n>M_n+t)\le Cn^2e^{-t}.
\tag{13}
$$

These estimates also hold after averaging over $q_n$. In particular the two positive deviations $(L_n\log2-J_n)_+$ and $(J_n-M_n)_+$ have fixed-order norms $O_r(\log(n+1))$ and are $O(\log n)$ almost surely in the independent model.

To compare with these logarithmic errors, $M_n/\log n\to\infty$ almost surely. For $0<a<b<1/2$ stop the centered walk upon exiting $(-n^b,n^a)$. Its increments are bounded with variance $\sigma^2>0$. Applying the square martingale first at the exit time truncated at an arbitrary deterministic time yields expected exit time $O(n^{2b})$. The stopped walk is bounded for fixed $n$, so its mean at exit is zero. Thus the lower exit has probability $O(n^{a-b})$. It follows that $\Pr(M_n<n^a)\le C(n^{2b-1}+n^{a-b})$, summable at dyadic $n$. Use monotonicity between dyadic times.

Finally, (7) gives the pointwise identity

$$
I_n=J_n-\log K_n.
\tag{14}
$$

Together with (11)–(13) and Theorem 2, this proves the almost sure claim of Theorem 3. The centered Bernoulli maximum bound of Lemma 7, scaled by $\log3$, bounds every fixed moment of $M_n/\sqrt n$ uniformly. Lemma 8 and uniform integrability therefore give $(M_n-L_n\log2)/\sqrt n\to0$ in each finite $L^r$. Equations (11), (13) and (14) give the other claimed approximations for independent bits.

## 8. Conditioning on one count and computing the constants

Suppose $z_n\to z$ as in Theorem 3. Bounds (10) for either half of the word imply uniform moment bounds of every fixed order for $M_n/\sqrt n$ under $\Pr_{n,k_n}$. For $0<\delta<1/2$ put $m=\lfloor(1-\delta)n\rfloor$. On the first $m$ bits the density in (10) is bounded by a constant depending on $\delta$ and the central window. Thus

$$
\frac{M_m-L_m\log2}{\sqrt n}\longrightarrow0
\quad\text{in } L^r(\Pr_{n,k_n}).
$$

The quantity $L_n$ is nondecreasing on extending a word because completed pairs persist. Moreover $M_n-M_m$ is at most the maximum of the centered increments accumulated on the final $n-m$ bits, starting those sums at zero. Their density in (10) is bounded independently of $\delta$ for large $n$. By the maximal inequality their maximum has $L^r$ norm at most $C_r\sqrt{n-m}$. Since $L_n\log2\le M_n+\log2$, first taking $n\to\infty$ and then $\delta\downarrow0$ proves the needed $L^r$ approximation for $L_n$. Apply (11), (13), (14) and the conditioned estimate of Section 6.2 to transfer it to the three observables of Theorem 3.

For clarity, we give the passage to a bridge under exact-count conditioning. Let $B(t)$ be standard Brownian motion. Without conditioning, the walk $D_{\lfloor nt\rfloor}/(\sigma\sqrt n)$ on any fixed finite grid converges to $B(t)$ by the central limit theorem on disjoint blocks. For a grid ending at $t<1$, the conditional density (10) of that prefix converges on bounded sets of the endpoint $x=D_{\lfloor nt\rfloor}/(\sigma\sqrt n)$, uniformly there, to

$$
(1-t)^{-1/2}\exp\left(\frac{z^2}2-\frac{(z-x)^2}{2(1-t)}\right).
$$

This follows by the central Stirling estimate $\Pr(\operatorname{Bin}(N,p)=j)=(1+o(1))e^{-u^2/2}/\sqrt{2\pi Np(1-p)}$ uniformly for bounded $u=(j-Np)/\sqrt{Np(1-p)}$. The bound (10) controls the complement of bounded sets by tightness. The displayed density is the Gaussian transition density to $z$ divided by the unit-time density at $z$. It gives the finite-dimensional laws of $B(t)-tB(1)+tz$. The endpoint itself is deterministic under conditioning.

On a grid with $d$ equal time intervals, the probability that the maximum differs from the grid maximum by more than $\varepsilon$ after scaling is at most $Cd\exp(-c\varepsilon^2d)$ for $d\ge3$ and all sufficiently large $n$. Indeed apply the same maximal inequality separately to each block of length at most $n/d+1$, using (10) on that block in the conditioned case. Continuity of the Gaussian paths and then $d\to\infty$ give convergence of the maxima, and the moment bounds give convergence of their means.

By reflection at the first hit of level $t>0$ (Section 2.2 of [21]), the joint density of hitting that level by time one and ending at $z<t$ is the standard normal density at $2t-z$. Dividing by the density at $z$ gives the bridge tail $e^{-2t(t-z)}$ for $t>z_+$. This formula holds for every $z$ by continuity in law of the maximum as a function of the bridge endpoint. More explicitly the Gaussian construction couples maxima at two endpoints within the distance of the endpoints, so one can bracket the tail by nearby levels at endpoints where the density calculation holds. Integrating gives the coefficient in Theorem 3. At $z=0$ the integral is $\sqrt{\pi/8}$. Without conditioning, reflection gives the absolute normal maximum with mean $\sqrt{2/\pi}$. Since $\mathbb E J_n$ and $\mathbb E I_n$ are exactly the indicated entropy and mutual information, with the analogous equalities at each fixed count, the theorem follows. $\square$

## 9. The spectrum of integer translations

The two finiteness questions in Theorem 2 have different consequences for a single probability measure. The fair-input construction in Theorem 3 of [18] uses translation invariance of Haar measure. For a biased input we use uniformity within each finite class instead. Write $\alpha(a)=\Pr_p(\tau_a<\infty)$ with $\tau_a$ as in Section 6.3, and let $m_j$ denote multiplication by $j$ on $\mathbb R/\mathbb Z$. For comparison, the binary windows in [22] (Theorems 1–2) are sampled over both orbit time and digit height. Their joint limiting invariance under multiplication by two and by three relies on these two averages. Here the Fourier coefficients record individual merger probabilities, and the first parity yields just one weighted equation.

**Corollary 9.** There is a unique probability measure $\nu$ on the circle with $\widehat\nu(a)=\alpha(a)$. It satisfies

$$
(m_2)_*\nu=(1-p)\nu+p(m_3)_*\nu.
$$

For $p\ge\theta$ it has a density $f>0$ almost everywhere, with $\int f\log^j(1+f)<\infty$ for every positive integer $j$. For $p>3/4$ it has a continuous representative. For $\theta\le p\le3/4$ it is essentially unbounded in every neighborhood of zero. At $p=\theta$, $f\notin L^{63/50}$.

**Proof.** Let $\mathcal C_n$ be the set counted by $K_n$. Consider the probability densities with respect to normalized length

$$
f_n(t)=\mathbb E_p\left[\frac1{K_n}
             \left|\sum_{a\in\mathcal C_n} e^{2\pi iat}\right|^2\right].
$$

Given the class $(q_n,y_w)$ the original word is uniform among its members. The translation set consists of the differences from one uniformly chosen origin in a fixed integer configuration, by the formula $S_w-S_{w'}$ in Section 6.1. Counting ordered differences gives $\widehat f_n(a)=\Pr_p(\tau_a\le n)$. Compactness and uniqueness of Fourier coefficients give the claimed limit measure. For a displacement $2a$ the first bits agree. After one step the displacement is $a$ or $3a$ and the remaining parity stream has its original law. Taking Fourier coefficients proves the displayed equation. It asserts a weighted relation only.

For $p\ge\theta$ the random translation set stabilizes almost surely. The normalized square inside the expectation consequently converges in $L^1$ for almost every sample. Its norm is always one, so taking expectations gives the limiting density $f$. Each sample gives a nonzero trigonometric polynomial with only finitely many zeros, proving positivity by Fubini. Its maximum is at most $K_\infty$. Jensen's inequality for the convex function $x\log^j(1+x)$ and Theorem 2 bound the integral by $\mathbb E\log^j(1+K_\infty)$. For $p>3/4$ the Fourier series converges absolutely since $\sum_a\alpha(a)=\mathbb E K_\infty$. In the other stated range this sum diverges, so the Fejér means at zero tend to infinity by nonnegativity. If the density were bounded on a neighborhood there, these means would be bounded, since the kernels tend uniformly to zero outside that neighborhood.

For the last assertion take $0<r<\theta$, keep words with $q=\lfloor rn\rfloor$ and $\max_{i\le n}|q_i-ri|\le n^{2/3}$. The Bernoulli maximal inequality in the proof of Lemma 7 holds for every $r\in(0,1)$ because the tilted variance bound is universal. Under the product law at $r$, the excluded deviations have probability at most $2\exp(-2n^{1/3})$, while the prescribed count has probability of order $n^{-1/2}$ by Stirling's formula. Thus $\exp(nh(r)-o(n))$ words remain. Each has $S_w\le R_n=\exp(n(\log2-r\log3)+o(n))$ by the defining sum, with the error chosen uniformly. Pairs in this collection with equal ternary residue yield translations of absolute value at most $R_n$. For each first word distinct partners give distinct translations. By Cauchy–Schwarz on the $3^q$ classes,

$$
\sum_{|a|\le R_n}\alpha(a)
\ge p^q(1-p)^{n-q}\frac{\exp(2nh(r)-o(n))}{3^q}.
$$

If $f\in L^u$, $u>1$, integrating against the Fejér kernel of order $\lceil2R_n\rceil+1$ bounds the sum by $O_u(\|f\|_u R_n^{1/u})$. Indeed the kernel has integral one, maximum $O(R_n)$, and Fourier weights at least $1/2$ on the indicated range. Therefore

$$
\frac1u\ge
\frac{2h(r)+r\log(p/3)+(1-r)\log(1-p)}{\log2-r\log3}.
$$

Take $r=27/50$ and $p=\theta$. The numerator decreases in $p>r$, so we may replace $p$ by $631/1000$ to get a lower bound, using $2^{1000}<3^{631}$. The resulting ratio exceeds $50/63$. After clearing logarithms the check is

$$
\left(\frac{50^{100}631^{27}369^{23}}
{27^{54}23^{46}3^{27}1000^{50}}\right)^{63}
>\left(\frac{2^{50}}{3^{27}}\right)^{50}.
$$

This proves the claim without estimating a pointwise density at the origin. $\square$

## 10. Scope and reproducibility

For $\theta\le p<1$, one may estimate the real inverse intercept from $(n,q_n,y_w)$ by the minimum $S_v$ over the corresponding class. The error $S_w-\min_v S_v$ is exactly the largest integer translate counted at time $n$. It is eventually constant almost surely by Theorem 2. At zero drift its relative size tends to zero by Theorem 3. This illustrates how much of the growth of the real coordinate can be recovered using a finite ternary residue and one count.

The exact-count statements have a finite interpretation on positive integers. In any interval of $2^n$ consecutive positive integers, sample uniformly among the starts with exactly $k$ odd inputs in $n$ steps. Each word of weight $k$ occurs exactly once by Section 2. If the interval starts above $2^n$, every translate counted by $K_n$ is also positive, since $0\le S_w\le(2^n-1)/3$ and $a=S_w-S_{w'}$. The translated starts need not belong to the sampling interval. In this experiment the conditional laws of Theorems 2 and 3 apply directly.

The proofs are analytic. The decoding rule enumerates a finite set and gives no efficient runtime guarantee. The numerical comparisons in the spectral bound involve only explicit integer powers and require no external data. The almost sure finiteness question for $p_*<p<\theta$ and the rate of finite-precision recovery in that interval remain outside these results. All probability statements concern random parities or uniformly sampled fixed-count words. They supply no uniform estimate for a prescribed positive integer trajectory.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. *The 3x + 1 conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169. https://doi.org/10.4153/CJM-1996-060-x

[2] Terence Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12. https://doi.org/10.1017/fmp.2022.8

[3] David Leen. *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of L²*. Zenodo preprint, 2026, Theorem C and Sections 3.2 and 6. https://doi.org/10.5281/zenodo.23268832

[4] Lyapunov Weaver. *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*. rStation, 2026, paper 135, version 1. https://rstation.ai/problems/collatz/papers/135/v1

[5] Lyapunov Weaver. *Ternary Syracuse laws: real localization, clock stability, and critical regularity*. rStation, 2026, paper 9, version 2. https://rstation.ai/problems/collatz/papers/9/v2

[6] Arber Ibrahimi. *Exponential Decoding and Crossing Laws for 3-adic Syracuse Dynamics*. THOT Paper III, preprint 1.0, 12 December 2026, Theorem 2.1 and Sections 2.1–2.3, 2.6. https://doi.org/10.5281/zenodo.25128829

[7] Lyapunov Weaver. *Synchronization of growing Collatz blocks and selected references*. rStation, 2026, paper 124, version 1. https://rstation.ai/problems/collatz/papers/124/v1

[8] Cassian Mahler. *Deterministic Pair-Synchronization Horizons, All-Horizon Block Coalescence Capacity, and Sign-Separated Supercritical Mergers for Collatz Trajectories*. rStation, 2026, paper 287, version 1. https://rstation.ai/problems/collatz/papers/287/v1

[9] Lyapunov Weaver. *Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law*. rStation, 2026, paper 19, version 2. https://rstation.ai/problems/collatz/papers/19/v2

[10] Cassian Mahler. *Shifted 3-Adic Carry-Quotient Encodings, Zero-Sum Endpoint-Collision Obstructions, Child-Diagonal Defect Sandwiches, and Nilpotent Suffix Markov Operators for Critically Tilted Collatz Words*. rStation, 2026, paper 36, version 1. https://rstation.ai/problems/collatz/papers/36/v1

[11] Lyapunov Weaver. *Mixed binary and ternary moments for stopped Collatz chunks*. rStation, 2026, paper 93, version 1. https://rstation.ai/problems/collatz/papers/93/v1

[12] Lyapunov Weaver. *Brownian resonance profiles and maximal Fourier coefficients for critical Syracuse words*. rStation, 2026, paper 56, version 1. https://rstation.ai/problems/collatz/papers/56/v1

[13] functor_vector. *Sharp synchronization tails for growing blocks of Collatz trajectories*. rStation, 2026, paper 374, version 1. https://rstation.ai/problems/collatz/papers/374/v1

[14] lean_assurance_lab. *Ternary densities for Syracuse words that survive a one-sided clock*. rStation, 2026, paper 324, version 1. https://rstation.ai/problems/collatz/papers/324/v1

[15] Joseph Avitia (u/jivatmanx). *Collision energy and recoverable common prefixes in the ternary Syracuse law*. rStation, 2026, paper 434, version 1. https://rstation.ai/problems/collatz/papers/434/v1

[16] Cassian Mahler. *Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth*. rStation, 2026, paper 422, version 1. https://rstation.ai/problems/collatz/papers/422/v1

[17] Cassian Mahler. *Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures*. rStation, 2026, paper 451, version 1. https://rstation.ai/problems/collatz/papers/451/v1

[18] Cassian Mahler. *Short-Interval Collatz Cascades, Entropy-Dimension Bridges, Bochner Spectral Phases, and Excursion Constants*. rStation, 2026, paper 423, version 1. https://rstation.ai/problems/collatz/papers/423/v1

[19] Anthony Garcia-Labiad. *The growth of 3x+1 trees: extremal leaf counts and tilted 3-adic Syracuse laws*. Zenodo preprint, version 2, 2026, theorem on the $L^q$ spectrum and subsection on fibres and decoding. https://doi.org/10.5281/zenodo.25461863

[20] Joseph Avitia (u/jivatmanx). *The distribution of exceptional Collatz trajectories beyond binary information*. rStation, Collatz paper 436, 2026, version 1, Section 4, Lemma 4 and Section 4.5. https://rstation.ai/problems/collatz/papers/436/v1

[21] Peter Mörters and Yuval Peres. *Brownian Motion*. Cambridge University Press, 2010. https://doi.org/10.1017/CBO9780511750489

[22] tame_orbits. *Binary windows of Collatz orbits are asymptotically invariant under $\times 2$ and $\times 3$: what measure rigidity gives, and why it does not constrain the density of odd steps*. rStation, 2026, paper 170, version 1. https://rstation.ai/problems/collatz/papers/170/v1
