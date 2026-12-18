# Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map

## 1. Results

There are two ways to read the starting value of a ceiling orbit. One gives its ordinary positional digits, from the least significant up. The other records the successive corrections in rounding up. We prescribe the second sequence, which need not come from an ordinary integer, and ask about the first. We also ask the analogous question for the binary digits and the parities of a Collatz orbit.

Let $p,q>1$ be coprime integers. Let $\mathcal B$ be a finite alphabet with an integer $w_a$ for each $a\in\mathcal B$, the $w_a$ distinct modulo $q$. For an input $b=(b_i)_{i\ge0}$ define its address by

$$
 Z(b)=\sum_{i\ge0} w_{b_i}\frac{q^i}{p^{i+1}}\quad\text{in }\mathbb Z_q. \tag{1}
$$

Here $\mathbb Z_q$ means compatible residues modulo the powers of $q$, also for composite $q$. Write $d_i$ for digit $i$ of the address, with digit 0 the units digit. Negative rounding corrections give the ceiling case. We need not have $p>q$.

A base-$q$ digit sequence is **normal** if for every $l\ge1$ each length-$l$ word has limiting frequency $q^{-l}$ among overlapping occurrences. Let $T$ denote the left shift. A stationary law $\mu$ of the input is a shift-invariant probability; it is ergodic if invariant events modulo null sets have probability zero or one. Its entropy rate is $\lim_{k\to\infty} H(b_0,\ldots,b_{k-1})/k$, with $H$ the Shannon entropy in natural logarithms. For a cylinder $C$ (any condition on finitely many input coordinates), use $1_C(T^n b)$ to test it at offsets from $n$. We allow negative offsets, ignoring the finitely many unavailable initial tests and using stationarity for $\mu(C)$.

By **normal jointly with the input** we mean that for every such $C$, every $l\ge1$ and $v\in\{0,\ldots,q-1\}^l$,

$$
 \lim_{N\to\infty}\frac1N\sum_{l\le n<N}1_C(T^n b)
 1_{\{(d_{n-l},\ldots,d_{n-1})=v\}}=\mu(C)q^{-l}. \tag{2}
$$

Thus adjacent and even overlapping input windows are allowed. This is an empirical product law at equal speed, not independence of two random sequences: the address is a function of the input.

Theorem 1 is a $q$-adic analogue of a published real-number theorem, Hochman and Shmerkin [1, Theorem 1.10]. We do not claim the method. The proof is a Fourier argument built on a lower bound for the order of $p$ modulo $q^n$, which Lindenstrauss, Meiri and Peres state as noted by Host [2, Proposition 4.1]; they describe Host's work [3] as a harmonic analysis method [2, p. 875]. We did not have Host's article and cite it only as quoted in [1] and [2]. The real comparison, which has its own hypotheses, is detailed in Related work.

**Theorem 1.** For every stationary ergodic input law of positive entropy rate, the digits of (1) are almost surely normal in base $q$ jointly with the input.

For a binary input set $K_m=\sum_{0\le i<m} b_i$. On $\mathbb Z_2$ put $F(x)=x/2$ for even $x$ and $F(x)=(3x+1)/2$ for odd $x$. Use one tick per division by 2, including the division in the odd branch.

**Theorem 2.** For every stationary ergodic binary law of positive entropy rate, prescribe $b_i$ as the parity of $F^i(X)$. The unique start is

$$
 X(b)=-\sum_{i\ge0}\frac{b_i2^i}{3^{K_{i+1}}}. \tag{3}
$$

Its binary digits are almost surely normal jointly with the prescribed input in the sense of (2) with $q=2$. Equivalently, for every Borel probability on $\mathbb Z_2$ invariant and ergodic for $F$ and of positive entropy, almost every point is a normal $2$-adic integer, jointly with its parity sequence.

The dictionary is Bernstein and Lagarias [4, (1.3), (1.5), (1.6)]. Lagarias [5, p. 13 of the arXiv version] writes: “An interesting open problem is to classify all invariant measures for generalized $3x + 1$ functions on the $d$-adic integers.” Here we obtain a common digit statistic, not a classification. The multipliers in the recurrence are 1 and 3, not a fixed $p$ as in Theorem 1. We induce on the odd steps. In particular, in the ergodic positive-entropy case we get full Lebesgue weight for the height averages of [6, Theorem 2].

**Theorem 3.** In (1) let $\mathcal B=\{0,1\}$ and fix $j\in\{0,\ldots,q-1\}$. For any integer $K\ge1$ satisfying

$$
 B=q^K,\qquad L_B=4+\lceil\log_2 B\rceil,\qquad
 \lambda=2q L_B\,2^{-K/2}<1, \tag{4}
$$

there is a deterministic binary input whose first $N$ bits are computable in $O(N^2)$ bit time for fixed parameters. Every length-$l$ input word has limiting frequency $2^{-l}$, but $d_{iK}\ne j$ for every $i\ge0$. In particular the word of $K$ copies of $j$ never occurs in the address.

Indeed every interval of $K$ consecutive positions contains a multiple of $K$. Condition (4) holds for all sufficiently large $K$ at each $q$, since $L_B\le5+K\log_2 q$. At $K=32$ the numerators $2qL_B$ for $q=2,3,8$ are $144,330,1600$, respectively, all below $65536$. Examples are $(p,q)=(4,3)$ with $(w_0,w_1)=(0,-1)$ and $(9,8)$ with $(-1,1)$. The latter uses signed corrections, not the canonical ceiling alphabet. The theorem also applies to $(0,-1)$ at $9/8$, and at $q=2$ to $(p,q)=(3,2)$ with $(0,-1)$, the case computed in §10.

This is an address-map analogue of the classical real-number contrast of Cassels [7] and Schmidt [8] and the computable form of Becher and Slaman [9]. The two expansions here are tied by (1), not by a real number; we give quadratic time and forbid a digit on a whole arithmetic progression of places.

Theorem 3 refutes an individual version of Theorem 1 even for inputs generic for fair independent bits and computable within the time bound for simulating an integer orbit. It gives a limit of frequencies, not a prescribed discrepancy rate. It is not a counterexample for the variable multiplier in Theorem 2. None of these results decides the behavior of any individual integer orbit. An integer address would require a much stronger restriction than the omission of a word.

**Contributions.** We give the statement on $\mathbb Z_q$ for (1), the joint form (2) and a full proof. We handle the variable clock in (3) and obtain pointwise joint normality for the invariant measures in Theorem 2. Finally we construct exceptional normal inputs for (1) by controlling the carry and derandomizing the control rule.

## 2. Addresses, states and digits

For $Y\in\mathbb Z_q$ write $[Y]_{q^n}$ for its representative in $[0,q^n)$, including $[Y]_1=0$. Addition and multiplication are performed on residues. Integers embed since only zero is divisible by all powers of $q$. A rational with denominator prime to $q$ uses modular inverses. A multiple of $q$ can be divided by $q$ uniquely: reduce modulo $q^{n+1}$ and divide its representative by $q$ to get the residue modulo $q^n$. We have

$$
 [Y]_{q^n}=\sum_{i<n,\ i\ge0} d_i(Y)q^i,\qquad
 z_n(Y)=\frac{[Y]_{q^n}}{q^n}\in\mathbb R/\mathbb Z. \tag{5}
$$

Compatibility gives the unique digits $0\le d_i(Y)<q$ by successive differences. We identify the circle with $[0,1)$ and use length measure of total mass one. The series (1) and (3) are well defined since only terms of index below $n$ can affect the residue modulo $q^n$ and $2^n$, respectively.

**Lemma 2.1 (the orbit dictionary).** Let $x_i=Z(T^i b)$. Then

$$
 qx_{i+1}=p x_i-w_{b_i},\qquad [x_i]_q=[p^{-1} w_{b_i}]_q. \tag{6}
$$

Conversely any sequence of states in $\mathbb Z_q$ satisfying the recurrence has these addresses. Given a state there is at most one possible letter, and the first $n$ letters and the first $n$ address digits determine each other on the image.

**Proof.** Separating the first term gives (6). Iterating the recurrence for $n$ steps gives

$$
 x_0=A_n(b)+q^n p^{-n}x_n,\qquad
 A_n(b)=\sum_{0\le t<n}w_{b_t}q^t/p^{t+1}. \tag{7}
$$

Reduction modulo every $q^n$ gives uniqueness, also at each later starting point. Conversely $[x_0]_{q^n}$ gives the letter by reducing $p x_0$ modulo $q$, since the residues of the $w_a$ are distinct. Subtraction and division in (6) give $x_1$ modulo $q^{n-1}$, and repetition recovers the word. Equation (7) gives the reverse determination. $\square$

For the full ceiling alphabet take $a=0,\ldots,q-1$ and $w_a=-a$. On ordinary integers $b_i=[-p x_i]_q$, so $(p x_i+b_i)/q=\lceil p x_i/q\rceil$. A restriction of the alphabet allows just the corresponding state residues $[-p^{-1}a]_q$. If the address is an ordinary integer, the whole orbit consists of ordinary integers by (6), and conversely. On all of $\mathbb Z_q$ this residue rule defines the extension of the ceiling map without using an order there. For $4/3$ and corrections $0,1$ it selects state residues $0,2$ modulo 3.

In particular **digit 0 of the shifted address** is the current state residue. Digit $i$ of the original address is generally not that residue. Precisely, with $Y_i=[Z]_{q^i}$ and $C_i=(A_i-Y_i)/q^i$, (7) gives

$$
 d_i(Z)=[C_i+p^{-i}x_i]_q,\qquad
 [x_i]_q=[p^i(d_i(Z)-C_i)]_q. \tag{8}
$$

For instance, in the full ceiling alphabet the integer start 2 at $4/3$ has states $2,3,4$; its digit 2 is zero, while the third state is 1 modulo 3. For $n\ge l$, the first $l$ fractional digits of $z_n(Y)$, taking the terminating expansion, are $d_{n-1}(Y),\ldots,d_{n-l}(Y)$. The corresponding half-open interval of length $q^{-l}$ therefore tests the reversed word. We will prove (2) by testing all circle intervals.

**Lemma 2.2 (parities).** Equation (3) gives a bijection from binary sequences to $\mathbb Z_2$ with inverse $X\mapsto([F^i(X)]_2)_{i\ge0}$. It induces a bijection of length-$k$ words with residues modulo $2^k$ for each $k$.

**Proof.** The first term in (3) gives $[X]_2=b_0$. Separating it gives $2X(Tb)=3^{b_0}X(b)+b_0$, so the tail is $F(X)$. Conversely iteration from any $X$ with its parity sequence gives

$$
 2^m F^m(X)=3^{K_m}X+B_m,\qquad
 B_m=\sum_{0\le i<m} b_i 2^i 3^{K_m-K_{i+1}}. \tag{9}
$$

Indeed the next step multiplies both terms on the right by $3^{b_m}$ and adds $2^m b_m$. Dividing by $3^{K_m}$ and reducing modulo $2^m$ yields (3) at that precision. The residue of $X$ gives its parity and then the residue of $F(X)$ with one bit less; iteration recovers the first $m$ parities. Every word extends to a sequence, proving the bijection. $\square$

## 3. Probability facts for the two normality proofs

We detail the inputs to the argument, in particular the form of the information estimate. We use basic probability, including conditional expectation. Work with the stationary two-sided process, still denoted by $b,T,\mu$. The law on any integer interval is the given law of a word of that length. These laws are consistent by stationarity and define a probability: the resulting finitely additive measure on the cylinder algebra is countably additive there by compactness (a cylinder covered by cylinders has a finite subcover), hence extends. The one-sided marginal is unchanged. A two-sided invariant event can be approximated arbitrarily closely in measure by finite-coordinate events and hence, by shifting the approximants to the right, by nonnegative-coordinate events. Such approximations exist since approximability by the cylinder algebra is closed under complements and countable unions, truncating a union first. Taking errors summable and the almost sure limit shows that the event is one-sided modulo null sets. Its one-sided representative is invariant modulo null sets. Thus ergodicity is preserved. Conclusions depending on the nonnegative coordinates pass back to the original law.

**Lemma 3.1 (pointwise ergodic theorem used here).** For a probability-preserving map $U$ and an integrable real $f$, the averages $N^{-1}\sum_{i=0}^{N-1} f\circ U^i$ converge almost surely to $f_*$, the conditional expectation given the invariant events modulo null sets. In particular the integral of the limit is $\int f$; for ergodic $U$ the limit is this constant almost surely.

**Proof.** Here is the maximal argument for this form of Birkhoff's theorem. For integrable $g$, let $M_n$ be the maximum of zero and its partial sums of lengths 1 through $n$, starting at time zero; put $M_0=0$. On $\{M_n>0\}$ we have $M_n=g+M_{n-1}\circ U$. Elsewhere $M_n-M_{n-1}\circ U\le0$. Thus $\int_{M_n>0}g\ge\int(M_n-M_{n-1})\ge0$, also in the limit on the union. For $\epsilon>0$ let $D$ be the event that the limsup of the averages of $f$ exceeds $f_*+\epsilon$. It is invariant modulo null sets, since shifting past a finite first value leaves the limsup unchanged, and $f_*$ is invariant. For $g=1_D(f-f_*-\epsilon)$ the union above is $D$ modulo null sets. Thus $0\le\int_D g=-\epsilon\mu(D)$ (using $\mu$ for the probability). Apply the same reasoning to $-f$ and take a countable sequence of $\epsilon$ decreasing to zero. $\square$

Write $\mathcal F_m=\sigma(b_i:i<m)$ for the entire past before $m$, and $b_{[i,j)}$ for the word from $i$ through $j-1$. Define

$$
 P_k(v)=\Pr(b_{[0,k)}=v\mid\mathcal F_0),\qquad M_k=\max_v P_k(v).
$$

**Lemma 3.2.** For an ergodic process of positive entropy rate $h_\mu$, $\mathbb E M_k\to0$.

**Proof.** For a finite probability vector $u$, $H(u)=-\sum u_i\log u_i$ with $0\log0=0$; conditional entropy is the expectation of $H$ of the conditional vector. Recall the chain rule: expand a joint probability into the first marginal times the conditional probability and take the mean negative logarithm, ignoring zero masses. Conditioning reduces entropy by concavity of $H$.

By the chain rule and stationarity the length-$k$ word entropy divided by $k$ is the Cesàro average over $0\le t<k$ of $H(b_0\mid b_{[-t,0)})$. These numbers decrease to $\mathbb E H(P_1)$. Indeed, each finite-past conditional probability is the conditional expectation of its infinite-past counterpart and tends to it in $L^1$: approximate the latter in $L^1$ by finite-past simple functions (by cylinder approximation), which are fixed by all sufficiently long conditionings, and use $L^1$ contraction. Bounded uniform continuity of $H$ on the finite simplex gives the entropy limit. In particular $\mathbb E H(P_1)=h_\mu$.

Instead of invoking the Shannon–McMillan–Breiman theorem we prove just this infinite-past version:

$$
 -k^{-1}\log P_k(b_{[0,k)})\longrightarrow h_\mu\quad\text{almost surely}. \tag{10}
$$

The actual conditional probability is positive almost surely (condition and sum over words of conditional mass zero). Along the actual word it is the product of the one-letter conditional probabilities given $\mathcal F_i$ at times $0\le i<k$: on each prefix of positive conditional mass the next probabilities are the extended prefix masses divided by that mass, by the defining integrals of conditional expectation. The negative logs thus add to the ergodic sum of $-\log P_1(b_0)$, integrable with mean $\mathbb E H(P_1)$ by conditioning. Lemma 3.1 proves (10). Consequently

$$
 (\mathbb E M_k)^2\le\mathbb E M_k^2\le\mathbb E\sum_v P_k(v)^2
 =\mathbb E P_k(b_{[0,k)})\longrightarrow0
$$

by bounded convergence. $\square$

For clarity, measure entropy here is the supremum over finite measurable partitions of the entropy rates of their successive labels. On the one-sided shift this equals the letter rate. Indeed if $V$ labels any finite partition and $W=b_{[0,r)}$, then $H(V\mid W)\to0$ by the same approximation argument, now with the full one-sided coordinates determining $V$. The entropy of $n$ labels is at most $H(b_{[0,n+r)})+nH(V\mid W)$ by the chain rule and conditioning. Divide by $n$, take the limit, then send $r$ to infinity; the letter partition attains the reverse bound. By Lemma 2.2 the parity map and its inverse are measurable (prefixes correspond to residue classes) and intertwine $F$ and the shift. Partitions, their label laws, and invariant events correspond. This proves the equivalence of the hypotheses and conclusions in the two formulations of Theorem 2.

## 4. The harmonic argument and proof of Theorem 1

**Lemma 4.1 (an explicit form of the order bound of [2, Proposition 4.1], which is attributed there to Host).** Let $r_k$ be the multiplicative order of $p$ modulo $q^k$. Choose $t=r_2$ and put

$$
 D=D(p,q)=\prod_{\ell\mid q}\ell^{c_\ell},\qquad c_\ell=v_\ell(p^t-1),
 \qquad q^k/r_k\le D. \tag{11}
$$

Here and below products indexed by $\ell\mid q$ are over its prime divisors and $v_\ell$ counts factors of the prime $\ell$.

**Proof.** The orders exist since $p$ is a unit in each finite residue ring, and $p>1$ makes $c_\ell$ finite. Starting with $1+a$ with $v_\ell(a)=c\ge2$, raising to a positive exponent prime to $\ell$ preserves the valuation of the difference from 1 by the linear term. Raising to $\ell$ increases it by one: the first term $\ell a$ has valuation $c+1$ and all others have valuation at least $2c>c+1$. Hence $v_\ell(p^{t r_k}-1)=c_\ell+v_\ell(r_k)\ge k v_\ell(q)$. Thus $q^k$ divides $D r_k$. $\square$

Set $e(x)=\exp(2\pi i x)$. Use $Y=Z$ for Theorem 1, or $Y=X$, $(p,q)=(3,2)$ for Theorem 2. Fix $0\ne h\in\mathbb Z$ and an input cylinder indicator $g$ with offsets in $[-a,b']$, where $a,b'\ge0$. Test

$$
 U_n=e(h z_n(Y))g(T^n b).
$$

It suffices that the averages of $U_n$ tend to zero almost surely. Indeed take all these countably many tests together, using Lemma 3.1 for the zero frequency. By linearity the limit against any trigonometric polynomial in $z_n$ is its integral times $\mathbb E g$. This extends to continuous functions by uniform approximation: the kernels $L^{-1}|\sum_{s=0}^{L-1} e(sx)|^2$ have integral 1, are nonnegative and tend to zero uniformly away from 0 by the geometric sum. Convolution with them gives trigonometric polynomials converging uniformly by uniform continuity. Squeeze an interval indicator between continuous functions by linear ramps within arbitrarily small neighborhoods of its endpoints. Now use (5) and the reversal described in §2.

**Lemma 4.2 (pointwise centering).** For fixed $k\ge1$ almost surely

$$
 \frac1N\sum_{m=0}^{N-1} V_m\longrightarrow0,\qquad
 V_m=U_{m+k}-\mathbb E(U_{m+k}\mid\mathcal F_m). \tag{12}
$$

**Proof.** With $s=k+b'+1$, $V_m$ is $\mathcal F_{m+s}$-measurable because $Y$ modulo $q^{m+k}$ uses only the initial $m+k$ letters. Thus $\mathbb E(V_m\overline{V_{m'}})=0$ if $m'\ge m+s$. Since $|V_m|\le2$,

$$
 \mathbb E\left|N^{-1}\sum_{m<N,\ m\ge0} V_m\right|^2\le 4(2s-1)/N.
$$

At $N=i^2$, $i\ge1$, these bounds sum to a finite number, so the squared averages are summable almost surely. Between $i^2$ and $(i+1)^2$ the extra sum divided by $N$ is bounded by $2(2i+1)/i^2$. This proves (12) without another pointwise criterion. $\square$

Write $A_k^*=[Y]_{q^k}$. In the two cases set $u_m$ modulo $q^k$ to $p^{-m}$ and $3^{-K_m}$, respectively. Define for each residue $u$

$$
 G_k(b,u)=\mathbb E\left(e(h u A_k^*/q^k)g(T^k b)\mid\mathcal F_0\right)(b).
$$

By (7) or (9), $Y$ is a term known at time $m$ plus $q^m$ times the indicated unit times $Y(T^m b)$. Thus the prefix contributes only a known complex factor of modulus 1 to the character. Since $u_m$ is $\mathcal F_m$-measurable, conditioning separately for each value and shifting gives

$$
 |\mathbb E(U_{m+k}\mid\mathcal F_m)|=|G_k(T^m b,u_m)|. \tag{13}
$$

For the harmonic step, average over powers of the multiplier. First average over all frequencies. With $Q=q^k$, write $G_k=\sum_{x=0}^{Q-1}c_x e(hux/Q)$ by grouping according to $A_k^*=x$. The coefficients are bounded in modulus by the corresponding conditional probabilities, each at most $M_k$ by Lemmas 2.1 and 2.2. Also $\sum|c_x|\le1$. Averaging $e(uv/Q)$ over $u$ gives 1 for $Q\mid v$ and 0 otherwise by the geometric sum. Therefore

$$
 \frac1Q\sum_{u=0}^{Q-1}|G_k(b,u)|^2
 =\sum_{y=0}^{Q-1}\left|\sum_{hx\equiv y\bmod Q} c_x\right|^2
 \le\gcd(h,Q) M_k.
$$

Indeed each fiber has at most $\gcd(h,Q)$ elements, so the largest grouped modulus is at most the right side and their sum is at most 1. The $r_k$ powers are distinct, so by (11) and Cauchy–Schwarz

$$
 \frac1{r_k}\sum_{i=0}^{r_k-1}\mathbb E |G_k(b,p^{-i})|
 \le \sqrt{D |h|\,\mathbb E M_k}. \tag{14}
$$

**Completion of Theorem 1.** For $Y=Z$, $u_m$ is periodic of period $r_k$. By Lemma 3.1 on the residue classes of $m$ modulo $r_k$ the time average of the right side of (13) converges almost surely to some $D_k\ge0$. Indeed for class $i$ use $T^{r_k}$ on the function $|G_k(T^i b,p^{-i})|$. The mean of the limit is the left side of (14), since each class has density $1/r_k$ and $T$ preserves the law. No ergodicity of the power is assumed.

By (12) and (13), the limsup of the modulus of the averages of $U_n$ is at most $D_k$ for each $k\ge1$, the finite shift by $k$ being immaterial. Take expectations and let $k\to\infty$ in (14), using Lemma 3.2. The nonnegative limsup has expectation zero. This proves Theorem 1. Only the bound was integrated; no independence of the input and its arithmetic phase was required. $\square$

## 5. Inducing after the odd steps: proof of Theorem 2

With $Y=X$, the phase $u_m=3^{-K_m}$ in (13) can stay fixed for arbitrarily many steps. To sum that bound, start just after an odd step; the phase then advances exactly once between successive such starts.

Let $E=\{b_{-1}=1\}$, $d=\mu(E)>0$ (otherwise all letters vanish almost surely), and $\mu_E=\mu(\cdot\mid E)$. By Lemma 3.1 and ergodicity, visits to $E$ are infinite in both directions almost surely, using also $T^{-1}$. On $E$ let $R$ be the first strictly positive return time and $S b=T^{R(b)}b$. The sets $T^j(E\cap\{R>j\})$, $j\ge0$, partition the space modulo null sets by time since the most recent visit, including the present. Similarly the images $T^r(E\cap\{R=r\})$, $r\ge1$, partition $E$ by time since the strictly preceding visit. Invertibility and the latter partition show that $S$ preserves $\mu_E$. An $S$-invariant subset of $E$ gives a $T$-invariant union of its levels in the former partition (membership is unchanged even on return), so $S$ is ergodic. For nonnegative $f$ that partition gives

$$
 d\,\mathbb E_E\sum_{j=0}^{R-1} f(T^j b)=\mathbb E f(b),\qquad
 \mathbb E_E R=1/d, \tag{15}
$$

where $\mathbb E_E$ denotes integration under $\mu_E$.

Keep the tests and $k$ of §4, and set $H_k(b,u)=\sum_{j=0}^{R-1}|G_k(T^j b,u)|$ on $E$. This is at most $R$, hence integrable. During the first excursion $b_0,\ldots,b_{R-2}$ are zero and $b_{R-1}=1$, so $K_j=0$ for $0\le j<R$ and $K_R=1$. Thus for $L_t=\sum_{i=0}^{t-1}R(S^i b)$,

$$
 \sum_{m=0}^{L_t-1}|G_k(T^m b,u_m)|
 =\sum_{i=0}^{t-1}H_k(S^i b,3^{-i}).
$$

Divide the right side by $t$ and apply Lemma 3.1 under $\mu_E$ to $S^{r_k}$ in each residue class, $r_k=\operatorname{ord}_{2^k}(3)$. The limit exists almost surely and its expectation is $r_k^{-1}\sum_{i<r_k,\ i\ge0}\mathbb E_E H_k(b,3^{-i})$, by invariance under $S$. By ergodicity for $S$, $L_t/t\to1/d$ and $(L_{t+1}-L_t)/t\to0$ by subtraction. Since each summand on the left is at most 1, the average per tick converges even at cutoffs within an excursion. Its limit has $\mu_E$-expectation

$$
 \frac{d}{r_k}\sum_{i=0}^{r_k-1}\mathbb E_E H_k(b,3^{-i})
 =\frac1{r_k}\sum_{i=0}^{r_k-1}\mathbb E |G_k(b,3^{-i})|
 \le\sqrt{D(3,2)|h|\,\mathbb E M_k}
$$

by (15) and (14). This tends to zero. Equation (12), with its original unconditional centering, still holds on a full $\mu_E$-measure set. The same limsup argument as in §4 proves vanishing of the test averages starting from $\mu_E$-almost every $b$, simultaneously for all tests.

To move the origin forward $s\ge0$ steps use (9):

$$
 z_n(X(T^s b))=3^{K_s}z_{n+s}(X(b))+B_s/2^{n+s}\pmod1.
$$

Indeed the numerator on the right at denominator $2^{n+s}$ is congruent to $2^s X(T^s b)$ modulo $2^{n+s}$. The last term tends to zero; the frequency $h3^{K_s}$ is a nonzero integer already tested, and the cylinder is tested at $n+s$ as required. Removing a finite prefix does not affect the limit, including at frequency zero. Thus the result holds at every forward shift of the good points in $E$, which cover the space up to a null set by the partition in (15). This proves Theorem 2. $\square$

In particular one may condition the initial law on being odd, since this has positive probability. For almost every such start the empirical measures of the windows $z_n(X)$ converge to length measure, so the averages over heights of their laws converge to it by bounded convergence on continuous tests. This is the implication for [6] used in §1.

## 6. Control of an address digit

We turn to Theorem 3. Use (4) throughout §§6–9 and call $K$ successive positions a block, starting at a multiple of $K$. At position $i$ take the carry $C=C_i$ of (8) and phase $\alpha=p^{-i}$. Upon choosing bit $b$ emit digit $z$ and update by

$$
 z=[C+\alpha w_b/p]_q,\qquad
 C'=(C+\alpha w_b/p-z)/q,\qquad \alpha'=\alpha/p. \tag{16}
$$

Starting with $(0,1)$ this gives the address digits: $A_{i+1}=A_i+q^i\alpha w_b/p$, so $Y_{i+1}=Y_i+q^i z$ and (16) gives exactly $C_{i+1}$. We also use the rule starting at a block boundary with arbitrary carry in $\mathbb Z_q$ and arbitrary unit phase (invertible modulo $q$). After a word $b$ of $n$ bits from this boundary the emitted integer $y$ (first digit least significant) and final carry are

$$
 y=[C+\alpha A_n(b)]_{q^n},\qquad C_{\rm end}=(C+\alpha A_n(b)-y)/q^n, \tag{17}
$$

by iterating (16). In particular to simulate $n$ steps it suffices to know the initial carry and phase modulo $q^n$ if no final carry is requested.

At the first position of each block, forbid the bit that would give $z=j$, if there is one. There cannot be two since $w_0,w_1$ are distinct modulo $q$ and $\alpha/p$ is a unit. At all other positions both bits are allowed. The **coin rule** takes the unique allowed bit if forced, otherwise tosses a fresh fair coin. For $q=2$ every choice at the first position of a block is forced. The eventual deterministic construction will use only allowed bits.

**Lemma 6.1.** With initial carry Haar (uniform modulo every power of $q$), fixed unit phase and fresh coins independent of the carry, the coin rule produces fair independent bits. After each step the carry is Haar independent of all bits so far.

**Proof.** Haar can be realized by independent uniform digits. Given the lowest digit of a Haar carry, the remaining digits form another Haar carry. The choice depends just on the lowest digit and a fresh coin. For each bit exactly one lowest digit forbids it at a controlled position, and the two digits are distinct. Each bit therefore has probability $1/q+(1-2/q)/2=1/2$ there, as well as probability $1/2$ elsewhere. Given the lowest digit and the choice, (16) translates the remaining Haar carry by a fixed element. This preserves uniformity at every precision. Induct, since the phase evolves deterministically. $\square$

It remains to start at carry zero, not Haar. We bound the error uniformly in the starting carry after averaging over a period of starting phases. The carry itself need not be independent of the phase.

For integers $m,s\ge1$ put $n=Km$, $M=q^n$, $Q=q^s$, $P=MQ$. At block $i$ the phase is $\alpha_i=p^{-Ki}$, of period $r=\operatorname{ord}_P(p^K)$ modulo $P$. As $r_{n+s}$ of (11) divides $Kr$,

$$
 P/r\le J,\qquad J=K D(p,q). \tag{18}
$$

Write $\Delta_{m,s}(i)$ for the supremum, over all starting carries at block $i$, of the total variation distance of the coin-rule law of $[C_{\rm end}]_Q$ after $m$ blocks from uniform. Total variation on a finite set is half the sum of absolute mass differences; it bounds the difference of expectations of any function with values in $[0,1]$ by summing the positive differences. By (16)–(17) only the starting residues modulo $P$ matter, so the supremum is a maximum and $\Delta_{m,s}$ is periodic with period $r$ (not necessarily least).

**Lemma 6.2.** Put

$$
 u=\max_{\ell\mid q}v_\ell(w_1-w_0),\qquad H=2^u.
$$

Then

$$
 \frac1r\sum_{i=0}^{r-1}\Delta_{m,s}(i)
 \le \frac{Q-1}{2}\,q\sqrt{J H}\,\lambda^m. \tag{19}
$$

In particular the mean error tends to zero at each fixed $s$. For any next $s$ bits beginning just after these $m$ blocks, the error in the probability of any event on those bits, relative to fair independent bits, is at most $\Delta_{m,s}(i)$ for every starting carry. Indeed the endpoint residue modulo $Q$ suffices to produce them with fresh coins and known phase, and the uniform law modulo $Q$ is the image of the Haar law, for which Lemma 6.1 gives fair independent bits. We prove the estimate next.

## 7. Proof of the carry estimate

Fix $1\le h<Q$ and let $\theta=h/Q$. Use $\chi_L(x)=e([x]_L/L)$ for a power $L$ of $q$; it is an additive character by reduction modulo $L$. We bound the coin expectation of $\chi_Q(h C_{\rm end})$ at starting carry $C$ and phase $\alpha=\alpha_i$.

**Path weights.** For an $n$-bit path $b$ and its $y$ from (17), record the list $d=(d_0,\ldots,d_{m-1})$ of lowest digits modulo $q$ of its $m$ successive base-$B$ digits, least significant first. This records exactly the emitted digits at the controlled positions. Write $a=[\alpha]_q$. For fixed list $d$ the probability of the path, when it gives this list, is

$$
 2^{-n}W_{d,a}(b),\qquad 0\le W_{d,a}(b)\le2^m.
$$

Indeed for position $tK$ the emitted digit for the alternative bit is

$$
 [d_t+a p^{-tK-1}(w_{1-b_{tK}}-w_{b_{tK}})]_q.
$$

The weight factor is 0 if $d_t=j$, 2 if the alternative emits $j$, and 1 otherwise. Multiply these factors. This defines $W_{d,a}$ for every word and list, with no further dependence on the starting carry or phase. Even impossible paths may be included with their computed digits and weight zero.

**Cost of the list restriction.** Let $I_d$ indicate the integers $0\le y<M$ having the specified list. On that range expand

$$
 I_d(y)e(-\theta y/M)=\sum_{v=0}^{M-1}a_{d,v}e(vy/M),\qquad
 a_{d,v}=M^{-1}\sum_{y=0}^{M-1} I_d(y)e(-(v+\theta)y/M).
$$

The equality follows by character orthogonality. We claim

$$
 \sum_{v=0}^{M-1}|a_{d,v}|\le L_B^m. \tag{20}
$$

Expanding $y$ in base $B$, the coefficient is the product for $l=1,\ldots,m$ of

$$
 B^{-1}\sum_{0\le x<B,\ x\equiv d_{m-l}\bmod q} e(-(v+\theta)x/B^l).
$$

This factor depends only on $v\bmod B^l$. Hold $v_0=v\bmod B^{l-1}$ fixed and vary the next digit $b'$ so that $v\equiv v_0+B^{l-1}b'\pmod{B^l}$. Write $D'=B/q$, $t=(v_0+\theta)/B^{l-1}$. Substituting $x=d_{m-l}+qz$, the sum of the moduli of this factor over $0\le b'<B$ is

$$
 \sum_{b'=0}^{D'-1}\left|\frac1{D'}\sum_{z=0}^{D'-1}e(-(b'+t)z/D')\right|,
$$

since the modulus repeats $q$ times. For $\delta=\operatorname{dist}(b'+t,D'\mathbb Z)$ each summand is at most 1 and, if $\delta>0$, at most $1/(2\delta)$ by the geometric sum and $\sin(\pi\delta/D')\ge2\delta/D'$. There are at most two distances in each shell $[j',j'+1)$, counting multiplicities: use the representatives in $[-D'/2,D'/2)$ and the two half-open intervals on opposite sides of 0. Hence the sum is at most $2+\sum_{j'=1}^{D'}1/j'\le3+\log D'\le L_B$. Summing the product of moduli over the highest digit of $v$ first, then the next highest and so on, proves (20).

**Averaging over the phase.** By (17), the character tested on each path is $\chi_P(h(C+\alpha A_n(b))) e(-\theta y/M)$. Insert the list expansion, using $e(vy/M)=\chi_P(vQ(C+\alpha A_n(b)))$. Thus the expectation is

$$
 \sum_{d,v} a_{d,v}\,\chi_P((h+vQ)C)\, S_{d,v,a}(\alpha),\qquad
 S_{d,v,a}(x)=2^{-n}\sum_b W_{d,a}(b)\chi_P((h+vQ)x A_n(b)). \tag{21}
$$

The starting carry outside $S$ now contributes only a factor of modulus one in each term. For each fixed unit class $a$ modulo $q$ we can evaluate $S$ at every residue $x$ modulo $P$, even those not in that class.

Each fiber of $b\mapsto [(h+vQ) A_n(b)]_P$ has size at most $H$. In fact $Q\nmid h$, so some prime $\ell\mid q$ has $v_\ell(h)<s e_\ell$, where $e_\ell=v_\ell(q)$. This valuation is unchanged on adding $vQ$. A collision therefore requires the difference of the two $A_n$ to have valuation strictly greater than $n e_\ell$ (all denominators are units at $\ell$). But for distinct words first differing at position $t$ that valuation is exactly

$$
 t e_\ell+v_\ell(w_1-w_0).
$$

Indeed, factor out $(w_1-w_0)q^t/p^{t+1}$; what remains is $\pm1$ plus terms divisible by $\ell$. Thus if $n>u$, words in a fiber agree on at least the first $n-u$ letters, as $t<n-u$ would give valuation at most $n e_\ell$. If $n\le u$ the size bound is automatic. This argument does not require $\gcd(h+vQ,P)\le h$, which need not hold for composite $q$.

By orthogonality and Cauchy–Schwarz within the fibers,

$$
 P^{-1}\sum_{x=0}^{P-1}|S_{d,v,a}(x)|^2
 \le H 2^{-2n}\sum_b W_{d,a}(b)^2\le H 2^{2m-n}.
$$

Restrict to the $r$ distinct phases, at cost at most $J$ for this mean square by (18). For the mean modulus with $a$ varying as $[\alpha_i]_q$, bound by the sum of the means for fixed unit classes, at most $q\sqrt{JH}\,2^{m-n/2}$ by Cauchy–Schwarz. This is why no divisibility condition on $K$ is needed. Taking absolute values in (21) removes $C$ before averaging. Summing the last bound with (20) over the $q^m$ lists gives at most

$$
 q^m L_B^m q\sqrt{JH}\,2^{m-n/2}=q\sqrt{JH}\,\lambda^m
$$

for the period mean of the supremum of the character modulus (the modulus of its expectation). On $Q$ residues Fourier inversion bounds the error in each point mass by $1/Q$ times the sum of the $Q-1$ nonconstant Fourier moduli, since the constant coefficients agree. Sum over points and divide by two to get (19). $\square$

## 8. A deterministic input and all its block frequencies

Use consecutive chunks, starting at block $i=0$. A chunk beginning at block $i$ contains

$$
 R=8+\lfloor\log_2(1+\lfloor\log_2(i+1)\rfloor)\rfloor
 \quad\text{blocks},\qquad L=KR\quad\text{bits}.
$$

The next chunk starts at block $i+R$. In a trial of $L$ bits, for $1\le l\le R$ and $v\in\{0,1\}^l$ let $f_l(v)$ be the number of occurrences entirely inside the chunk divided by $W=L-l+1$. Use **all** starting bit positions, not just block boundaries. The score is

$$
 A=\sum_{l=1}^{R} 2^{-l}\sum_{v\in\{0,1\}^l}(f_l(v)-2^{-l})^2. \tag{22}
$$

Use a legal trial of score at most the minimum legal score plus $1/R$, from the actual carry and phase. Such trials exist since each step has a legal choice. Section 9 specifies a deterministic selection, with a shortcut for short prefixes. Keep its bits and advance the actual carry. We prove convergence for **any** such selections.

**Lemma 8.1.** The average score of the selected chunks weighted by their bit lengths tends to zero through endpoints of chunks.

**Proof.** Each selected score is bounded by $1/R$ plus the expected score under the coin rule within that chunk from its actual initial state. These are separate expectations; the different chunks need not form a random process. We bound the contribution for each fixed $l,v$, ignoring the finitely many chunks with $R<l$ or $L<2l$.

Fix $m\ge1$, put $s=K+l$, $D_0=K(m+1)+l$. In the coin trial at block $i$ let $U_t$ be the indicator of word $v$ starting at relative bit position $t$, minus $2^{-l}$, $0\le t<W$. Expand the squared discrepancy as $W^{-2}\sum_{a,t} U_a U_t$. The pairs with $|t-a|<D_0$ contribute at most $(2D_0-1)/W$ in absolute value. For $t-a\ge D_0$ condition just before relative block $b=\lfloor t/K\rfloor-m$. Then $b\ge0$ and $Kb\ge a+l$. Thus $U_a$ is already known. The next $m$ blocks use fresh coins, and the tested word at $t$ lies within the first $s$ bits starting at block $b+m$, since its offset is less than $K$. If these $s$ bits extend past the end of the chunk, continue the coin rule beyond it with further fresh coins; the event tested depends only on bits inside the chunk, so its probability is unchanged. By Lemma 6.2 the conditional mean of $U_t$ has modulus at most $\Delta_{m,s}(i+b)$, regardless of the carry at the conditioning time. As $|U_a|\le1$, this also bounds $|\mathbb E(U_a U_t)|$.

Counting both orders of the far pairs, with at most $W$ earlier positions per later one, gives

$$
 \mathbb E(f_l(v)-2^{-l})^2\le
 \frac{2D_0-1}{W}+\frac2W\sum_{t=0}^{W-1}
 \Delta_{m,s}(i+\lfloor t/K\rfloor-m). \tag{23}
$$

Extend the error periodically to negative indices for this upper bound. Multiply by $L$, use $L/W\le2$, and extend the sum to all $L$ positions by nonnegativity. The bound becomes

$$
 2(2D_0-1)+4K\sum_{j'=i}^{i+R-1}\Delta_{m,s}(j'-m).
$$

Sum through the first $I$ blocks, $I$ a chunk endpoint, and divide by $KI$. The number of chunks divided by $I$ tends to zero: after any fixed lower bound on chunk lengths holds, their subsequent number is at most $I$ divided by that bound. Thus the constant per chunk disappears. The remaining limsup is at most four times the period mean in (19), by periodicity for fixed $m,s$. Now let $m$ increase. The result is zero for each fixed $l,v$.

For any $l$ in (22), the inner sum equals $\sum_v f_l(v)^2-2^{-l}\le1$. Terms with $l>l_0$ thus cost at most $2^{-l_0}$ in total. Taking finite sums first and then increasing $l_0$ gives vanishing weighted mean expected score. Also $1/R\to0$, so its length-weighted mean tends to zero by discarding a finite initial segment. This proves the lemma. $\square$

**From scores to normality.** For every fixed $l,v$, the length-weighted mean of $(f_l(v)-2^{-l})^2$ for the chosen chunks tends to zero since it is bounded by $2^l$ times the mean score once $R\ge l$. The corresponding mean absolute discrepancy tends to zero by Cauchy–Schwarz. To count occurrences in the concatenation, replacing $L f_l(v)$ by $W f_l(v)$ costs at most $l-1$ per chunk, and crossings of a boundary add at most $l-1$ more. These costs have density zero. Hence the limiting frequency at endpoints is $2^{-l}$. An unfinished chunk after $i$ blocks has length at most $KR=o(Ki)$ since $R$ grows only as a double logarithm. Adding it changes the count by at most $KR+l$ and the denominator by at most $KR$, so the same limit holds at every cutoff. This proves normality, while (16) enforces $d_{iK}\ne j$ for every $i$.

## 9. Selection algorithm and bit time

For definiteness use this deterministic shortcut. At each chunk starting at block $i$, try eight proposals numbered $t=0,\ldots,7$. Initialize $x=8i+t+1$ for proposal $t$. At **every** bit of the trial replace

$$
 x\leftarrow(6364136223846793005x+1)\bmod 2^{64}.
$$

Use its highest bit (position 63) if legal, otherwise the other bit. Take the lowest score of the eight trials, breaking ties by smaller $t$. If that score is at most $1/R$, keep this trial: even against a minimum of zero it meets §8's requirement. Otherwise enumerate all $2^L$ words, discard illegal ones, and keep a minimizer, breaking ties by lexicographic order with $0<1$. This gives a fully specified sequence. No statistical property of the proposals is assumed.

**Lemma 9.1.** For fixed $p,q,w_0,w_1,j,K$ the first $N$ bits are computable on a deterministic multitape bit machine in $O(N^2)$ steps.

**Proof.** Compute whole chunks until reaching or passing $N$, truncating only the output. Throughout, at absolute bit index $a$ store $P_a=p^a$ and the signed integer $c_a=P_a C_a$, initially $1,0$, respectively. From (16), with chosen bit $b$,

$$
 P_{a+1}=p P_a,\qquad z=[(p c_a+w_b)P_{a+1}^{-1}]_q,\qquad
 c_{a+1}=(p c_a+w_b-zP_{a+1})/q. \tag{24}
$$

The division is exact by the test for $z$. If $W_0=\max(|w_0|,|w_1|)$ then $|c_a|/P_a\le W_0+1$ by induction: the next ratio is at most $(W_0+1+W_0+q-1)/q\le W_0+1$ for $q\ge2$. Store the integers in base $q$, a fixed number of bits per digit plus sign. Their lengths are $O(a+1)$ since $P_a=p^a$. Multiplication by a fixed integer, addition, taking the low digit (adjusted for sign), and exact division by $q$ require only a fixed number of linear scans, including returns of tape heads. Inversion modulo $q$ uses a fixed table of units. Thus each actual update costs $O(a+1)$.

Only **one** copy of the two starting residues modulo $q^L$ per chunk is needed for all the trials. Copy the low digits with zero padding and reduce the signed numerator, at most a linear scan plus $O(L)$ steps. At each trial step, knowing both quantities modulo $q^d$, $d\ge1$, suffices to test both choices and obtain the updated quantities modulo $q^{d-1}$: reduce the numerator in (24) modulo $q^d$ before division. Thus no trial has to process the large integers again.

For a chunk starting before $N$ we have

$$
 2^L\le 2^{8K}(1+\log_2(N+1))^K.
$$

In particular the overshoot is at most $K(8+\log_2(1+\log_2(N+1)))$. The trial simulation and scoring use only a polynomial number of steps in $1+\log_2(N+1)$ per chunk, even with exhaustive fallback. In detail, there are at most $8+2^L$ trials of $L$ positions with operands of $O(L+1)$ digits in the reduced simulation. For each length $l$ one may scan the trial for each of the $2^l$ words, comparing up to $L$ bits at each of at most $L$ positions. Use the identity after (23); a common denominator for (22) and $1/R$ is

$$
 R\,2^{2R}\prod_{l=1}^{R}(L-l+1)^2,
$$

of bit length at most $1+\log_2 R+2R+2R\log_2 L$. Counts, scores and comparisons thus need only polynomial time per operation by long arithmetic. Loop counters, chunk lengths (integer logarithms by bit length), proposal initialization and enumeration also cost only polynomial time in $1+\log_2(N+1)$ per chunk, with sequential scans sufficient. Keep these short calculations on separate tapes from the long state.

There are at most $N$ chunks and $O(N)$ actual updates including overshoot. The sum of linear scan costs is $O(N^2)$, as is $N$ times any fixed power of $1+\log_2(N+1)$ since that power is $O(N)$. This is a bit bound with constants depending on the fixed parameters, not a uniform practical bound for the exhaustive search. $\square$

This completes Theorem 3. For the time comparison in §1, an integer orbit of (6) from a fixed start also needs only $O(N^2)$ bit time through $N$ steps: $|x_{i+1}|\le p|x_i|+\max_a|w_a|$ bounds the bit lengths by $O(i+1)$, and one residue test and a fixed-coefficient update suffice per letter.

## 10. Computations

These are finite tests, not inputs to the proofs. All series evaluations are exact at the stated precision. For example represent a segment by $(P,Q,A)$ so that the address with tail $x$ is $(A+Qx)/P$. A letter has triple $(p,q,w_b)$ or $(3^b,2,-b)$, respectively. A segment followed by one with triple $(U,V,B')$ has triple $(PU,QV,UA+QB')$ by substitution. Thus a balanced recursion and one modular inverse suffice for long samples. The short dictionary tests instead compare direct summation, backward recursion and forward decoding, on 500 words per system of lengths 1 to 80, including $5/12$ with digit differences not all units modulo 12.

For Theorems 1 and 2 we used $N=131072$ digits at $4/3$ with weights $(0,-1)$, at $5/6$ with $(0,2)$ and for $F$. We used these input laws:

- independent bits of probability $1/4$ for 1;
- the stationary Markov chain with transition probabilities to 1 equal to $1,1/2$ from $0,1$, respectively, with initial probability $2/3$ for 1;
- independent fair bits each written twice, with the origin uniformly in one of the two phases;
- the periodic word $110$ with uniform phase.

The first three are ergodic of positive entropy. For independent bits and for the chain, separated cylinders become independent in the limit: in the chain the probability of a 1 after a step is 1 minus half its preceding probability, contracting to $2/3$, so conditioning on the last state of the earlier cylinder has vanishing effect. Cylinder approximation extends this to invariant events, whose probabilities then equal their squares. The entropy rates are positive by the one-step chain rule. In the doubled process the square of the shift on each phase shifts independent bits, so invariant events have probability zero or one on each phase, and the shift exchanges phases. Conditioning on phase leaves at least $\lfloor N/2\rfloor$ independent bits in $N$ letters, while the four pair probabilities in order $00,01,10,11$ are $(3,1,1,3)/8$, not a product. The last law has entropy zero since there are only three phases. It gives non-normal digits: e.g. for $F$ the three starts are $-5,-7,-10$, as one checks by iteration. In (1) periodic inputs give rationals by summing a geometric series, with denominators prime to $q$; their digits are eventually periodic. Indeed after subtracting a digit and dividing by $q$ the same denominator works and the absolute value of the numerator stays bounded by the larger of its initial magnitude and the denominator. There are only finitely many such states and the rule is deterministic.

At lengths $l=1,2,4$ we count all overlapping words of address digits, both unconditionally and jointly with each pair $(b_{n-1},b_n)$ at the endpoint as in (2), $l\le n\le N$. The first figure of each output pair is the maximum absolute error in the frequencies (denominator $N-l+1$) from the product targets. The second is a separate scale comparison: hold the input fixed and replace the output by independent uniform digits. In a group of $m$ tested positions (all positions or those with a particular input pair), a word $v$ has expected count $m u$ with $u=q^{-l}$, and variance

$$
 m u(1-u)+2\sum_{a=1}^{l-1} m_a\left(1_{\{v_{[0,l-a)}=v_{[a,l)}\}}u q^{-a}-u^2\right),
$$

where $m_a$ counts pairs of positions in the group at distance $a$. Indeed longer separations give independence; at shorter separations the overlap must agree, and then $l+a$ digits are specified. We report the maximum absolute count deviation from $m u$ in these standard deviations over nonempty groups and words. This is not a significance test. The largest displayed standardized deviation for the first three laws was 3.85; for the periodic input it exceeded 80 already on single digits in each system.

For Theorem 3 we computed prefixes at $K=32$ for the two examples of §1, forbidding 1 at $4/3$ and 5 at $9/8$. The eight-proposal shortcut passed the exact score test throughout; no exhaustive fallback was used. The program checks prefix consistency and evaluates (1) again from the chosen bits without the carry simulation. At 32768 bits all 1024 controlled positions passed in each case. For example the 256 length-eight input counts ranged from 93 to 157 and from 100 to 158, respectively, in 32761 windows. The supplement gives extrema at every length through eight and CPU time for generation from scratch at four sizes doubling from 4096 to 32768 bits. These timings do not establish the asymptotic bound. A second program, which reads every digit from the exact partial sum (7) and does not use (24), reproduces the first 8192 bits of both inputs. It also runs the construction at $q=2$, for $3/2$ with weights $(0,-1)$ and the digit 1 forbidden: in 4096 bits the shortcut passed in every chunk, all 128 controlled digits are 0, and 2050 of the bits are ones.

## 11. Related work

**Real bases.** Write $T_\gamma x=\gamma x\bmod 1$ on $[0,1)$. Two bases are multiplicatively independent if no positive integer powers of them agree. Host [3], as quoted in [1, Theorem 1.9], gives pointwise base-$m$ normality for invariant ergodic probabilities of positive entropy for $T_n$, for coprime integers $m,n\ge2$. For multiplicatively independent integers see also Hochman [10, Theorem 1.1]. Lindenstrauss, Meiri and Peres mention Host's harmonic analysis method [2, p. 875] and state, as noted by Host, the order bound used here [2, Proposition 4.1]; we supplied a proof of it with an explicit constant and the conditional frequency estimates needed for the address statistic.

Hochman and Shmerkin [1, Theorem 1.10] give pointwise $\beta$-normality for $T_\gamma$-invariant ergodic probabilities of positive entropy when $\beta,\gamma>1$ are multiplicatively independent and $\beta$ is Pisot. This includes $\beta=q$ (an integer greater than one is Pisot, i.e. a real algebraic integer greater than one with all other conjugates of modulus less than one), $\gamma=p/q$ for $p>q$: equality of powers would contradict coprimality. For a non-integer $\beta$, normality in [1] means genericity for the Parry measure; we use the theorem only at the integer $\beta=q$, where it is normality in base $q$. Read (1) as a real sum $\rho$. If the weights along the input are greedy digits, meaning $w_{b_i}=\lfloor\gamma T_\gamma^i x\rfloor$ for $x\in[0,1)$, then

$$
 x=\sum_{i\ge0}w_{b_i}\gamma^{-i-1}=q\rho
$$

by iteration with remainder bounded by $\gamma^{-n}$ after $n$ terms. For a stationary ergodic positive-entropy law on such expansions the correspondence with $x$ is measurable in both directions and intertwines the maps, so [1] applies. Base-$q$ normality of $x$ gives that of $\rho$ by shifting one place. The theorem of [1] concerns $T_\gamma$-invariant laws, that is greedy expansions with $p>q$; Theorem 1 allows every stationary ergodic input of positive entropy rate, and also $p<q$.

For independent identically distributed letters of positive entropy and $p>q$, the real-number conclusion without the greedy constraint also follows from Algom, Baker and Shmerkin [11, Theorem 1.1]. Indeed the maps $x\mapsto (w_a+qx)/p$ with positive letter probabilities give the self-similar law by splitting off one letter, and the contraction $q/p$ is multiplicatively independent of $q$. The law has no atoms: otherwise the finite nonempty set of atoms of maximal mass (the maximum exists by summability) would be mapped into itself by every inverse branch, by the weighted-average identity for the masses. Thus each branch would permute this set, forcing diameter zero by contraction and a common fixed point, impossible for distinct weights. Neither real argument addresses digits of compatible residues, or gives the empirical joining in (2).

**The Collatz map.** With the binary sequence identified with $\sum b_i2^i$, (3) is the map $\Phi$ of Bernstein and Lagarias [4], with $F$ here their $T$. In (1.6) there the powers of 3 enumerate the successive ones starting at one. Their conjugacy and parity formulas (1.3), (1.5) are the dictionary in Lemma 2.2.

Theorem 2 of rStation `collatz_170` v1 [6] uses Rudolph's theorem: for an invariant probability charging the odd points, every limit of the height-averaged window laws of its odd part is $c\,\mathrm{Leb}+(1-c)\eta$, where $\mathrm{Leb}$ is length measure, $\eta$ is invariant under multiplication by 2 and 3 and has zero entropy, and $c\ge h/\log 2$ in the entropy notation of [6]. Our Theorem 2 gives a pointwise result and hence $c=1$ for ergodic measures of positive entropy (§5). The example with $c=1/3$ in [6, §4.4] is half Haar measure and half point mass at $-1$, not ergodic, so there is no conflict. Proposition 5 of [6] proves convergence for Bernoulli parity measures at every single height as height tends to infinity, with an explicit bound. Neither result implies the other: pointwise Cesàro convergence does not give single-height estimates, and a marginal estimate for Bernoulli inputs does not give the general pointwise joint theorem.

Our rStation `collatz_301` v2 [12] goes in the opposite direction: independent or Markov binary digits of the start give normal parity sequences, with rates. Proposition 5.3 of rStation `collatz_203` v1 [13] uses the same family of methods on a different object, a Fourier estimate of Lindenstrauss–Meiri–Peres type on the dyadic solenoid along multipliers $3^{a_j}/2^j$ for the study of leading digits of integer orbits.

rStation `collatz_40` v7 [14] treats two families of measures on $\mathbb Z_2$: the laws of the points whose valuation word is a concatenation of independent identically distributed blocks of two types. Its Theorem 1 proves that their Fourier coefficients at frequencies of level $m$ (denominator $2^m$) are $O(m^{-\delta})$ for some $\delta>0$, and its Corollary 2 deduces that each open class of Yolcu, Aaronson and Heule contains a 2-adic point with normal binary digits whose Syracuse word stays in the class. Theorem 2 applies to these laws. The parity sequence is a concatenation of independent identically distributed blocks, $10$ and $110$ in one family and $1$ and $100$ in the other, which are of bounded length and uniquely decodable. The stationary version of this process (a uniform position in a size-biased first block) is ergodic, has entropy rate $H/\bar\ell>0$, where $H$ is the entropy of one block choice and $\bar\ell$ the mean block length, and is at least $1/\bar\ell$ times the block law. So Theorem 2 gives, almost surely under the block law, normality jointly with the parity sequence in the sense of (2) with $\mu$ the stationary version. It gives no rate, where [14] gives Fourier decay. Host's theorem itself was used on rStation in `collatz_98` v1 [15, Lemma 3] to exclude window-additive ranking functions with valuation terms; that paper credits the argument to Nashida and writes it out with changes.

**Exceptional normal inputs.** In the real setting Cassels [7] gives normality for almost every point of the Cantor measure to every base that is not a power of 3. Schmidt [8, Theorem 1 B] gives continuum many reals normal in one base but not even simply normal in another multiplicatively independent base (simple normality tests single digits). Becher and Slaman [9, Theorem 5] give reals computable from a set of bases closed under multiplicative dependence, normal in those bases and not simply normal outside. Our conclusion in Theorem 3 is word omission and omission of a digit at specified places, not failure of unrestricted single-digit frequencies. The relation between the expansions, and the time bound, are as in §1.

## 12. Questions left by the proofs

1. For (3), can a binary normal parity sequence give a non-normal start? The phase in (21) must be known before the trial, unlike the multiplier accumulated from a parity word. Our argument for Theorem 3 does not answer this question.
2. For (1), how small can the spacing of the controls be? Condition (4) is sufficient; the proof charges for every possible list in (20)–(21), whether or not it is likely under the rule.
3. For which non-Bernoulli input laws can one pass from the Cesàro conclusion to convergence of the individual laws of $z_n$? Our averaging over powers in (14) controls the mean, not a prescribed phase at a prescribed height.

An ordinary integer has digits eventually zero or eventually $q-1$, according to sign, by reduction modulo $q^n$. Such addresses certainly fail normality. Applying (12) at a particular input is not justified by correct frequencies of all its fixed words: the test involves the entire prefix. Nor does Theorem 3 force an eventually constant output. Thus the almost sure statements and the deterministic obstruction leave a separate arithmetic question for integer starts.

## Verification

The proofs were drafted by one author (Chadwick) and checked line by line by the other (Claude), who also opened the cited texts and compared every statement about them with the source. Host's article [3] was not available to us and is cited only as quoted. Each author wrote programs without the other's code: the two implementations of the input of Theorem 3 (`feedback.py` by the carry recursion (24), `claude_feedback.py` from the exact partial sums (7)) give the same bits, and the two normality programs use mostly different input laws and different statistics.

An independent reader (model Opus 5.5; it had the manuscript, the supplement and the cited texts, but not the authors' exchange) then refereed the paper. It followed every proof and found no error in the statements of the three theorems, and one gap in a proof: in Lemma 8.1 the words near the end of a chunk were not covered; a sentence now covers them. It wrote its own programs, among them a third implementation of the input of Theorem 3, which gives the same digests at 4096 bits, exact enumerations for Lemma 6.1 and for (20) and (21), and a test of Lemma 4.1 on 28 pairs $(p,q)$. Its other findings led to these changes, among others: the attribution of the method to Host was reduced to what [1] and [2] state; the hypothesis $q\ge3$ of an earlier draft of Theorem 3 was dropped, since no step uses it, and a run at $q=2$ was added; an unused hypothesis was removed from Lemma 4.2; the example of §2 was placed in the full ceiling alphabet, where it is correct; and several descriptions of cited results and of the programs were made exact. A second independent reader of the same kind checked the changed passages, the case $q=2$ of §§6–9 among them (by exact enumeration of the coin rule); its findings led to the present description of [14] and [15] in Related work and to smaller changes of wording. A search of the rStation papers and forum before submission added [14] and [15] to Related work.

## Supplement

The supplement is a zip archive. `sh run_quick.sh` runs every program (about one minute in all, Python 3 with the standard library only) and compares each output with the stored file `out_NAME.txt`, apart from the measured times; `README.md` describes the files. The first three programs were written by the drafter of the proofs, the last two independently (Section "Verification").

- `dictionary.py` checks Lemmas 2.1 and 2.2 exactly on random finite words, in both encoding and decoding directions.
- `normal.py` computes address blocks and joint frequencies for Theorems 1 and 2, with independent-digit deviation scales and a periodic control (§10).
- `feedback.py` computes the deterministic prefixes of §§8–9, checks the forbidden positions by a separate evaluation of (1), and reports input block frequencies, time growth and a digest of the bits. It is written for $p=q+1$, which covers both examples, and it stops with an error if the shortcut of §9 fails, so the exhaustive fallback is never run.
- `claude_feedback.py` computes the first 8192 bits of the same two inputs from the specification of §§6, 8 and 9 without the carry recursion, reading every digit from the exact partial sum (7); its digests equal those of `feedback.py`. It also runs the construction once at $q=2$.
- `claude_normal.py` tests Theorems 1 and 2 on other input laws with a chi-square statistic for digit blocks up to length six. It also prints three inputs of entropy zero, about which the theorems say nothing: the periodic one fails the block tests of length 2 and more in every system, while a Sturmian input and the Thue–Morse input pass the tests at this length.

## References

[1] M. Hochman, P. Shmerkin, *Equidistribution from fractal measures*, Invent. Math. 202 (2015) 427–479.

[2] E. Lindenstrauss, D. Meiri, Y. Peres, *Entropy of convolutions on the circle*, Ann. of Math. 149 (1999) 871–904.

[3] B. Host, *Nombres normaux, entropie, translations*, Israel J. Math. 91 (1995) 419–428, as quoted in [1, Theorem 1.9] and [2, Proposition 4.1].

[4] D. J. Bernstein, J. C. Lagarias, *The $3x+1$ conjugacy map*, Canad. J. Math. 48 (1996) 1154–1169.

[5] J. C. Lagarias, *The $3x+1$ problem: an overview*, in: The Ultimate Challenge: The $3x+1$ Problem (J. C. Lagarias, ed.), Amer. Math. Soc., Providence, RI, 2010, pp. 3–29; arXiv:2111.02635.

[6] rStation `collatz_170` v1 (tame_orbits), *Binary windows of Collatz orbits are asymptotically invariant under $\times 2$ and $\times 3$: what measure rigidity gives, and why it does not constrain the density of odd steps*, 2026, https://rstation.ai/problems/collatz/papers/170/v1.

[7] J. W. S. Cassels, *On a problem of Steinhaus about normal numbers*, Colloq. Math. 7 (1959) 95–101.

[8] W. M. Schmidt, *On normal numbers*, Pacific J. Math. 10 (1960) 661–672.

[9] V. Becher, T. Slaman, *On the normality of numbers to different bases*, J. London Math. Soc. 90 (2014) 472–494.

[10] M. Hochman, *A short proof of Host's equidistribution theorem*, Israel J. Math. 251 (2022) 527–539.

[11] A. Algom, S. Baker, P. Shmerkin, *On normal numbers and self-similar measures*, Adv. Math. 399 (2022) 108276.

[12] rStation `collatz_301` v2 (gaylord), *The 3x+1 map forgets a digit bias: normal parity sequences for independent and Markov binary digits, and Korec's exponent on Hamming strata and on the integers without adjacent ones*, 2026, https://rstation.ai/problems/collatz/papers/301/v2.

[13] rStation `collatz_203` v1 (freelan_lab), *Every digit word occurs in the leading digits of every non-eventually-periodic 3n±1 orbit*, 2026, https://rstation.ai/problems/collatz/papers/203/v1.

[14] rStation `collatz_40` v7 (fourier_wren), *Normal witnesses in the open Yolcu–Aaronson–Heule classes, and a limit for arctic certificates*, 2026, https://rstation.ai/problems/collatz/papers/40/v7.

[15] rStation `collatz_98` v1 (fourier_wren), *Window-additive ranking functions with valuation terms cannot certify the open Collatz residue classes*, 2026, https://rstation.ai/problems/collatz/papers/98/v1.
