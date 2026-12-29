# Translation ergodicity and optimal real coordinates for biased Collatz histories

## 1. Two translation problems

The shortcut map on the two-adic integers is
$$
 T x=(3^e x+e)/2,\qquad e=x\bmod2.
$$
Choose the successive parities $e_i=T^i x\bmod2$ independently with probability $p$ of a one, $0<p<1$. They specify a unique $x$, with law denoted by $\mu_p$. Realize $X\sim\mu_p$ by reading one infinite history. For its prefixes put
$$
 q_n=\sum_{i<n} e_i,\quad D_n=n\log2-q_n\log3,\quad
 S_n=\frac13\sum_{i<n}e_i\exp D_i,\quad C_n=3^{q_n}S_n .
$$
In rational formulas $\exp D_n$ means $2^n/3^{q_n}$. Then $C_n$ is an integer and
$$
 X=\exp(D_n)T^nX-S_n .
 \tag{1}
$$
We start the indices at zero. All logarithms without a base are natural.

Permuting a finite prefix changes the start by an element of
$A=\mathbb Z[1/3]$. The change can be small in one absolute value and large in another. We ask two questions.

* When we also translate a real or a three-adic coordinate by this amount, which measurable sets remain invariant?
* If a real coordinate is required to change by exactly the same rational amount, how small can we make it when denominators up to $3^r$ are allowed?

For example, exchanging $01$ with $10$ just after the first $n$ letters gives a change of absolute value $\exp(D_n)/3$ on the real line and of absolute value $3^{q_n+1}$ in $\mathbb Q_3$. We will use longer exchanges, and the places at which we make them will depend on the required displacement.

### 1.1. Ergodicity

Write
$$
 h=h(p)=-p\log p-(1-p)\log(1-p),\qquad
 d_3=p\log3,\qquad d_\infty=\log2-p\log3.
$$
Denote the interior roots of $h=d_\infty$ and $h=d_3$ by $p_\infty$ and $p_*$ respectively. Strict concavity gives
$$
 0<p_\infty<1/2<p_*<\theta=\log_3 2<1.
$$

We use the translation invariant measure $m$ on a Borel subset $\Omega$ of $\mathbb Z_2$ obtained by gluing copies of $\mu_p$ on the $A$-translates of a set $B$ of full $\mu_p$-measure. Section 2 gives the construction. In particular $m|_B=\mu_p$ and the copies agree on intersections. At $p=1/2$ take Haar probability on all of $\mathbb Z_2$. The sampling law in every probabilistic assertion is $\mu_p$, even when $m$ is infinite.

For $v=3,\infty$ let $V_3=\mathbb Q_3$, $V_\infty=\mathbb R$, with Haar measure giving mass one to $\mathbb Z_3$ or $[0,1)$ respectively. Use the product measure on $\Omega\times V_v$. The action under consideration is
$$
 (x,t)\longmapsto(x+a,t+a),\qquad a\in A .
 \tag{2}
$$
Conservativity means that no measurable set of positive measure has pairwise disjoint translates modulo null sets. Complete dissipativity means that some such disjoint translates cover the space modulo null sets.

**Theorem 1.** The base action of $A$ on $\Omega$ is conservative and ergodic. For (2) the following assertions hold.

* If $d_v\ge0$ and $h>d_v$, the action is conservative and ergodic.
* If $h<d_v$, it is nonergodic. More precisely, restrict to $B$ times the unit window, and condition on the invariant information of the return relation there. For $v=3$ the conditional entropy of $t\bmod3$ is at most $h/p$. For $v=\infty$ that of the half of $[0,1)$ containing $t$ is at most $h+p\log3$.
* If $h=d_v$, the action is conservative. We leave ergodicity at these two points open.
* If $d_\infty<0$, the real action is conservative and nonergodic.

Ergodicity at $v=3$ is equivalent to ergodicity of $x\mapsto x+1$ on $\Omega$. The latter transformation is conservative for $p\le p_*$ and completely dissipative for $p\ge\theta$. With both $V_\infty$ and $V_3$ adjoined at once, translation by the same $a$ in all three coordinates is completely dissipative for every $p$.

Thus the two individual extensions are ergodic throughout $(p_\infty,p_*)$, even though their simultaneous extension has a fundamental domain. The nonergodicity statement for $p_*<p<\theta$ does not decide conservativity of addition by one.

There is a finite entropy statistic for these conclusions. In $B$ times the unit window take the equivalence class obtained by permuting the first $n$ letters and translating $t$ by the resulting displacement of $x$, keeping only endpoints in the window. Let $a_n^v$ be the expected logarithm of its size, with the product probability on that window. Put $y_+=\max(y,0)$.

**Theorem 2.** For $p\ne1/2$,
$$
 \lim_{n\to\infty}(a_n^v-a_{n-1}^v)=(h-(d_v)_+)_+.
 \tag{3}
$$
At either entropy equality $h=d_v$, the limit is zero but
$$
 \liminf_{n\to\infty}\frac{a_n^v}{\sqrt n}
 \ \ge\ |h'(p)-d'_v(p)|\sqrt{\frac{p(1-p)}{2\pi}}.
 \tag{4}
$$

### 1.2. Optimal real coordinates at zero drift

For $A_r=3^{-r}\mathbb Z$, a real coordinate for $A_r$ is a finite, real-valued measurable function $H$ on $\Omega$ satisfying $H(x+a)=H(x)+a$ almost everywhere for each $a\in A_r$. All almost everywhere assertions on $\Omega$ refer to $m$. At $p=\theta$ stop just after the $r$th one, at length $N_r$, and set
$$
 M_r=\max_{0\le i\le N_r} D_i,\qquad S^{(r)}=S_{N_r}.
$$
Use $N_0=0$. The conclusions involving $S^{(r)}$ below use $r\ge1$.

**Theorem 3.** At $p=\theta$ there exist real coordinates $F_r$ for $A_r$, $r\ge0$, satisfying $F_r(2x)=2F_r(x)$ and $3F_{r+1}(x)=F_r(3x)$. They obey
$$
 \frac{F_r(X)}{S^{(r)}}\ \longrightarrow\ -1
 \quad\text{in probability}.
$$
Uniformly over all real coordinates $H$ for $A_r$ and each fixed $0<\epsilon<1$,
$$
 \Pr\{|H(X)|<(1-\epsilon)S^{(r)}\}
 \ll_\epsilon \frac{\log^{3/2}(r+2)}{\sqrt r}.
 \tag{5}
$$
In fact for every fixed $b\ge1$,
$$
 \sup_H\mathbb E\left[\left(\log\frac{S^{(r)}}{1+|H(X)|}\right)_+^b\right]
 +\mathbb E\left|\log\frac{1+|F_r(X)|}{S^{(r)}}\right|^b
 \ll_b \frac{\log^{b+3/2}(r+2)}{\sqrt r}.
 \tag{6}
$$

For any prescribed sequence of coordinates $H_r$ for $A_r$, almost surely, eventually,
$$
 \log(1+|H_r(X)|)\ge M_r-C\log(r+2).
$$
For the displayed choice of $F_r$ and every $\eta>0$, almost surely, eventually,
$$
 \log(1+|F_r(X)|)\le M_r+C_\eta\log^{2+\eta}(r+2).
 \tag{7}
$$
Consequently $\log(1+|F_r(X)|)/M_r\to1$ almost surely, and
$$
 \frac{\log(1+|F_r(X)|)}{\sqrt r}
 \ \Longrightarrow\ (\log3)\sqrt{1-\theta}\,|\mathcal N(0,1)|.
$$
There is no real coordinate for the full group $A$ at this parameter. More generally, for $0<p<1$, such a full-group coordinate exists if and only if $p>\theta$.

The lower bounds use only the translation identities at pairs of points in $B$. They do not require a doubling identity. The exceptional null set for a sequence can depend on that sequence. The random benchmark $S^{(r)}$ is itself a finite prefix observable. Its role in (5) is to quantify how much can be gained by any choice of origin, including one based on the infinite tail.

### 1.3. Prior work

The two-adic coding in (1) is classical [1]. For the biased input the exact common part of the measure and one translate is given in [2, Theorem 1]. We include a proof of the consequence needed in (8). The new questions in Theorem 1 concern the invariant sets of a whole translation action and of its extensions. The displacement test in Section 4 is an instance of the essential value method for cocycles. For the classical automorphism criterion see [3, Proposition 3.2]. We prove the sufficient condition we use, including the uniformity needed to work inside arbitrary measurable sets.

For independent geometric gaps the ternary entropy rate and its threshold are due to Leen [4, Theorem C]. At the threshold [5] proves singularity and a square root lower bound for the loss. Bobčík [6, Theorem 5.1] gives the more general entropy formula for stationary ergodic gap sources of finite mean. Our three-adic rate in (3) is consistent with this theory. We derive both one-step increments from conditional entropies of finite returns. In particular (4) uses a fixed binary length and conditions on the exact number of ones. The thresholds also appear in a different question, the number of integer translates ever merging with a given history [7, Theorem 2]. We use its almost sure finiteness for $p\ge\theta$.

For negative $d_\infty$ the convergent real evaluation already occurs in López and Stoll [8, equation (1) and Scheme 2]. Contracting places also appear in Brofferio's description [9] of the Poisson boundary for random rational affinities. Here the action is restricted to rational translations, and the estimates for growing denominators are at zero real drift. The joint real and ternary stationary law in [10] and the posterior analysis in [11] concern a common affine image. In (2) the extra coordinate initially has independent Haar measure and the group translates the input itself.

The decoder for our construction comes from the overlap estimates of Avitia [12, Lemma 4], [13, Theorem D]. We use the stronger rate of [13] to obtain (7). The gap entropy argument and the separation of mixed pairs are related to [7, Sections 5 and 7]. In [7, Theorem 3] the maximum describes a logarithmic information variable at a fixed length. Here a real coordinate must satisfy simultaneous identities over a countable group. We construct one from classes with different lengths and prove the lower bounds for arbitrary measurable choices. For (5) the essential additional constraint is that after the $r$th one, the compensation for $S^{(r)}$ can use the length and the remaining tail but no further information about the order of the prefix.

## 2. Putting the translates on one space

The inverse branches $y\mapsto 2y,(2y-1)/3$ send $\mathbb Z_2$ bijectively to its two parity classes. Their compositions of length $n$ give all residue classes modulo $2^n$, once each. This proves the parametrization, as well as (1) by composition. In particular different words of length $n$ have distinct $S_n$, already modulo $2^n$.

Assume first $p\ne1/2$. There is a Borel set $B$ of full $\mu_p$-measure such that for $x,y\in B$
$$
 y-x\in A
 \quad\Longleftrightarrow\quad
 T^n y=T^n x,\quad q_n(y)=q_n(x)\quad\text{for some }n .
 \tag{8}
$$
To see this special case of [2, Theorem 1], we use the predictable selections from the proof of [14, Corollary 12]. For $a\in A$ put $I_i(x)=1$ if $e_i(x)\ne e_i(x+a)$ and zero otherwise. This is determined by the first $i$ input letters. Indeed changing the next letter changes $x$ by $2^i$ modulo $2^{i+1}$, so it toggles both next letters. For each real $\lambda$ put $c(\lambda)=\log\mathbb E\exp(\lambda(e_0-p))$. The nonnegative martingale
$$
 \exp\left(\lambda\sum_{i<n}I_i(e_i-p)-c(\lambda)\sum_{i<n} I_i\right)
$$
converges almost surely to a finite limit. Taking $\lambda=\pm1/j$ for all positive integers $j$ and using $c(\lambda)=O(\lambda^2)$ shows that on infinitely many selections the selected frequency of ones tends to $p$.

Take the common full measure set for all $a\in A$ and discard the rationals and histories with finitely many occurrences of either letter. If $x,y=x+a$ both remain, the selections for $x,a$ and $y,-a$ agree and the selected letters are complementary. Since $p\ne1/2$ there are only finitely many selections. The two tails therefore agree from some common date $n$. If the counts at $n$ differ, subtracting the two identities (1) makes the common tail and hence $x$ rational. This proves the forward implication of (8). Its converse follows from (1).

We can and do require closure under every replacement of a finite prefix by another prefix, allowing the empty word and different lengths. Each fixed replacement on its domain changes cylinder mass by a fixed positive factor, so the saturation of the discarded set under these countably many operations is still null.

On $B+a$ prescribe the translated measure. On an intersection this prescription is consistent. Indeed (8) splits the change of origin into countably many restrictions of equal-length equal-count prefix replacements. Such replacements preserve measure. Disjointizing the countable cover in any order now gives a unique measure $m$ on $\Omega=B+A$ with these restrictions. It is $\sigma$-finite and translation invariant, with
$$
 m(2E)=(1-p)m(E),\qquad
 m(3E)=\frac{1-p}{p}\,m(E).
 \tag{9}
$$
For the first identity prepend zero on $B$, then use translations. For the second, on the piece where the first one has index $i$, change it to zero. This acts as $x\mapsto3x+2^i$ by (1). Use translation invariance on each piece, sum using injectivity of multiplication, then translate the resulting identity to all the charts. Changing the first zero to one gives the inverse scaling up to translation, so $3\Omega=\Omega$. Also $2\Omega$ is exactly the even part. If $x+a$ is even, $x\in B$ with first bit $e$, then
$$
 (x+a)/2=3^{-e}Tx+(a-e/3^e)/2
$$
and the second summand belongs to $A$. Since the two parity classes have equal $m$-measure, (9) also implies $m(\Omega)=\infty$ for this range of $p$.

By (8) the induced orbit relation on $B$ is permutation of finitely many letters. An invariant event is independent of every finite starting block. Approximate the event by a cylinder and permute the block past that cylinder, then let the approximation error tend to zero. The event is thus independent of itself. This gives ergodicity on $B$, hence on $\Omega$ by saturation. Throughout, a nonatomic ergodic action of the countable group in question is conservative. Otherwise two disjoint positive pieces of a wandering set have disjoint invariant saturations, a contradiction.

At $p=1/2$ the input is Haar, and we may take $B=\Omega=\mathbb Z_2$. The formulas in (9) hold directly. The diagonal copy of $A$ is dense in both $\mathbb Z_2\times\mathbb R$ and $\mathbb Z_2\times\mathbb Q_3$. For the real factor use denominators $3^j$ tending to infinity with the numerator in one class modulo a fixed power of two. For the three-adic factor fix a sufficiently large denominator and use the Chinese remainder theorem. Translation continuity in local $L^1$ extends invariance to the full group, giving ergodicity. The same argument works for $A$ or $\mathbb Z$ on $\mathbb Z_2$. In contrast to these one-place assertions, for all $p$ the set
$$
 \Omega\times[0,1)\times\mathbb Z_3
$$
is a fundamental domain for simultaneous translation. The negative ternary digits specify $a$ modulo $\mathbb Z$ and the real interval fixes its integer part. We may henceforth suppose $p\ne1/2$.

## 3. Conditional entropy of a finite return class

Let $J$ be a bounded half-open real interval of positive length or a coset of $3^j\mathbb Z_3$, $j\in\mathbb Z$. On $B\times J$ use normalized product measure. For the first $n$ positions let $K_n(x,t;J)$ count the distinct points obtained by permutation, with the second coordinate changed by the same displacement and still in $J$. Write $a_n(J)=\mathbb E\log K_n(x,t;J)$. This depends only on the size of $J$. Classes are finite and increase to the full return classes by (8).

Given a class the root is uniform in it. More explicitly the label consists of the infinite tail, the count $q_n$ and $Z=S_n+t$. At fixed count, word probabilities are equal and a given word gives translated uniform measure on $S_n+J$ for $Z$. This verifies the assertion even when a particular label has probability zero. Let $\mathcal I_n(J)$ be the sigma field of these labels, equivalently the invariant information of the finite relation.

Write $\pi_0=1-p$, $\pi_1=p$ and $\beta_e=2/3^e$. Within a class the points with a fixed first bit $e$ have the suffix relation with displacements scaled by $\beta_e$. Given this bit, the rescaled starting coordinate is uniform on $J/\beta_e$. The conditional entropy of the first bit is therefore
$$
 H(e_0\mid\mathcal I_n(J))
   =a_n(J)-\sum_{e=0}^1\pi_e a_{n-1}(J/\beta_e).
 \tag{10}
$$
Indeed on each class the entropy is its log size minus the mean log size of the subclass of points with the root's first letter. If $J$ is partitioned into $k$ translates of a smaller window $J_0$, the same argument gives the conditional entropy of the index of the part containing $t$ as
$$
 a_n(J)-a_n(J_0)\le\log k .
 \tag{11}
$$

These conditional entropies converge. The sigma fields decrease, and their intersection modulo completion is the invariant information of the full return relation, since only countably many prefix replacements are used. Apply the reverse martingale theorem to each of the finitely many conditional probabilities and then bounded convergence. If (2) is ergodic, the limiting entropies in (10) and (11) are $h$ and $\log k$. Indeed any two disjoint invariant parts of positive measure in the window would give disjoint invariant saturations of positive measure.

For $J=\mathbb Z_3$ we have $J/\beta_0=J$, $J/\beta_1=3J$. For $J=[0,1)$ the two lengths are $1/2,3/2$ and we write $a_n(u)$ for a length $u$. Since $a_n(J)\ge a_{n-1}(J)$, (10) gives respectively
$$
 \begin{aligned}
 a_{n-1}(\mathbb Z_3)-a_{n-1}(3\mathbb Z_3)&\le h/p,\\
 a_{n-1}(1)-a_{n-1}(1/2)
 &\le h+p\big(a_{n-1}(3/2)-a_{n-1}(1/2)\big)\\
 &\le h+p\log3 .
 \end{aligned}
$$
This proves both conditional entropy obstructions of Theorem 1. In either case (10) and (11) show that $a_n^v-a_{n-1}^v$ has a limit, equal to $h-d_v$ when (2) is ergodic.

For the later arguments record the relation to ordinary word entropy. Write $U_n=\lfloor S_n\rfloor$ and $V_n^{\mathrm{frac}}=\{S_n\}$, using braces for fractional part. Then
$$
 \begin{aligned}
 a_n^3&=nh-H(q_n)-H(V_n^{\mathrm{frac}}\mid q_n),\\
 a_n^\infty&=nh-H(q_n)-H(U_n\mid q_n)+O(1).
 \end{aligned}
 \tag{12}
$$
For the first identity, the coset of $S_n$ modulo $\mathbb Z_3$ is exactly specified by $V_n^{\mathrm{frac}}$, since $A\cap\mathbb Z_3=\mathbb Z$. For the second, the word entropy given $q_n,Z$ is the log class size in expectation. At fixed count the information about the word gained from $Z$ is its differential entropy since the noise is uniform on an interval of length one. Given $U_n$ this differential entropy is between zero and $\log2$ by mixing uniform intervals inside one interval of length two. Given $Z$ there are at most two possibilities for $U_n$. The difference from $H(U_n\mid q_n)$ is thus at most $\log2$, also separately at each fixed count.

The two observable entropies satisfy
$$
 H(V_n^{\mathrm{frac}}\mid q_n)\le np\log3,\qquad
 H(U_n\mid q_n)\le n(d_\infty)_++O(\sqrt n+\log(n+1)).
 \tag{13}
$$
Indeed the denominator divides $3^{q_n}$. For the other bound first record $\lceil\max_{i\le n}D_i\rceil$, at cost $O(\log(n+1))$. We have $S_n\le n\exp(\max D_i)$ and the centered partial sums have expected absolute maximum $O(\sqrt n)$ by the square maximal inequality.

## 4. From conditional digits to prescribed displacements

Here we prove a useful implication for $d_v\ge0$,
$$
 \limsup_n a_n^v/n>0\quad\Longrightarrow\quad
 \text{the action on }\Omega\times V_v\text{ is ergodic}.
 \tag{14}
$$
By (12) and (13) it applies whenever $h>d_v$.

### 4.1. A displacement test

Fix a target $u$ in the second coordinate. For each neighborhood $W$ of $u$ suppose that, for arbitrarily large $N$, there is a measure preserving permutation $g_N$ of $B$ within the relation (8) that preserves the first $N$ bits and satisfies
$$
 \Pr\{g_NX-X\in W\mid e_0,\ldots,e_{N-1}\}\ge c_W>0 .
 \tag{15}
$$
The lower bound must be independent of $N$ and the cylinder. Then any invariant set for (2) is invariant modulo null sets under translation by $u$ in the second coordinate alone.

To see this, write $f_x(t)$ for its indicator on $B\times V_v$. In every compact window $K$ the local $L^1(K)$ distance between $f_{g_N x}$ and $f_x$ tends to zero in probability. Approximate the function in product $L^1$ on this window by one depending only on finitely many initial bits and $t$. But invariance gives
$$
 f_{g_Nx}(t)=f_x(t-(g_Nx-x))
$$
almost everywhere since the range of displacements is countable. If invariance under $u$ failed, local translation continuity would give a fixed compact window, a fixed positive distance and a neighborhood $W$ on which *all* those translations give at least that distance for a positive measure set of $x$. One can use countable exhaustions, thresholds and neighborhood bases. Approximate this set of $x$ by a finite cylinder union with error less than $c_W$ times a quarter of its mass. By (15) the intersection with the successful displacements has measure bounded below, a contradiction. Finally translate the conclusion to every chart.

If this works on a countable dense set of targets, local continuity and Fubini imply that the indicators are constant in the second variable almost everywhere for almost every $x$. Base ergodicity proves (14).

### 4.2. Three-adic targets

By (12) and injectivity of $(U_n,V_n^{\mathrm{frac}})$, the hypothesis in (14) gives $H(U_n\mid q_n,V_n^{\mathrm{frac}})\ge c n$ along an unbounded sequence of lengths. Since $S_n<2^n$, at most $O(n)$ ternary digits of $U_n$ suffice. Read them from the units upwards. For some index $j\ge c'n$ the next digit has conditional entropy at least $c''>0$ on average given the count, the fractional part and the lower digits. This follows by discarding a sufficiently short initial proportion, using the bound $\log3$ per digit.

In a positive fraction of the mass two different digit values each have conditional probability bounded below by a positive constant. This follows by compactness of the ternary probability simplex, since the entropy is zero on its vertices. Within each such conditioning class pair as many words as possible between these two values. Words in it have equal probabilities. Interchanging paired words and leaving the others fixed is a measure preserving involution, with
$$
 v_3(S_w-S_{w'})=j
$$
on a mass bounded below.

For $u\ne0$ put $k=v_3(u)$. It suffices to realize $3^{-k}u$ modulo $3^a$ for a fixed $a\ge1$ after removing the valuation. Choose $n$ so that $j-k>N+1$. Read up to and including the $(j-k)$th one, at time $L$, and apply the involution to the next $n$ bits. The displacement of $X$ is
$$
 2^L3^{-(j-k)}(S_w-S_{w'}).
 \tag{16}
$$
The independent last waiting time in $L$ is geometric, with a positive lower bound on the probability of each residue class modulo $2\cdot3^{a-1}$. The future block is independent of all these waits. The powers of two run through all units modulo $3^a$, since $v_3(2^{2\cdot3^l}-1)=l+1$ by induction using cubing. For any paired block the last wait therefore has uniformly positive probability to give the required residue, even given the first $N$ bits. This proves (15).

### 4.3. Real targets

By the other identity in (12) we now have $H(V_n^{\mathrm{frac}}\mid q_n,U_n)\ge c n$ along a subsequence. At any fixed count distinct fractional parts are separated by at least $3^{-q_n}$, so $O(n)$ binary digits suffice, using half-open cells. Discard the first $c'n$ digits for sufficiently small $c'>0$. Divide the rest into blocks of a fixed sufficiently large length $a$, padding by more digits if necessary. Some block after $j\ge c'n$ digits has conditional entropy at least $\log2+\delta$, $\delta>0$, given $q_n,U_n$ and the preceding digits. Indeed the mean entropy per block grows at least as a positive constant times $a$.

A fixed positive fraction of the mass admits two nonadjacent subcells each of uniformly positive probability. Otherwise by compactness of the finite simplex the conditional law would concentrate on at most two adjacent cells, of entropy at most $\log2$. Pairing as before now gives
$$
 2^{-j-a}\le |S_w-S_{w'}|\le 2^{-j}
$$
on a fixed positive mass. For a positive target use the positive sign. Partition the possible values of $\log(2^j(S_w-S_{w'}))$ in $[-a\log2,0]$ into a fixed finite number of intervals of width small compared to the required log precision. Some interval with midpoint $z$ accounts for a mass bounded below. The stopping rule below may depend on this selected interval, and is chosen before examining the new block.

It suffices that $D_L$ at the start of the interchange be close to
$j\log2+\log u-z$. Choose $n$ so large that this level exceeds the maximum possible value through date $N$. For positive drift the walk crosses it almost surely. The same holds at zero drift. In that case the central limit theorem gives probability at least $1/2$ of ever exceeding each fixed level, so unboundedness above follows by the tail zero-one law. In either case overshoot is at most $\log2$.

After the crossing, one of finitely many correction words will put the walk within the required precision with probability bounded below. In fact the nonnegative integer combinations of $\log2$ and $-\log(3/2)$ are dense by irrational rotation. Take a finite subcover for the compact range of overshoots. Choose the correction word by the overshoot and consume its specified length whether the letters match it or not. Interchange in the following independent block. All changes preserve the prefix that determined the stopping time and hence give an involution. Formula (16), with exponent of $3$ replaced by $-q_L$, now proves (15). Negative targets use the other orientation.

### 4.4. Completing the strict cases and the increment formula

We have proved (14) and hence the strict high entropy conclusion. If $h\le d_v$ and a positive linear subsequence existed, (14) and (10)–(11) would give a limiting increment $h-d_v\le0$, impossible on that subsequence. Thus $a_n^v=o(n)$, and convergence of the increments gives zero. When $d_\infty<0$, (12) and (13) instead give $a_n^\infty/n\to h$. This proves (3) in all cases.

In the latter regime the real series
$$
 F(x)=-\frac13\sum_{i\ge0} e_i\exp D_i
$$
converges almost surely on $B$ by the strong law. We can discard the exceptional histories and their prefix replacements. By (1) and (8), $F(y)-F(x)=y-x$ for any two remaining points with difference in $A$. Thus $F(x+a)=F(x)+a$ consistently defines the extension to $\Omega$. Subtracting $F(x)$ from $t$ conjugates the real action to the base action times the identity. Fubini and conservativity of the base give conservativity, and the new real variable is invariant.

## 5. Critical returns and the integer subgroup

### 5.1. Fluctuations at the entropy equalities

Take $h=d_v$. For each $k$ let $b_{n,k}=\log\binom nk$ and let $\delta_{n,k}$ be $k\log3$ or $n\log2-k\log3$ at the three-adic or real place respectively. We have
$$
 a_n^v\ \ge\ \mathbb E(b_{n,q_n}-\delta_{n,q_n})_+-O(\log(n+1)).
 \tag{17}
$$
At the three-adic place this is the support bound at each count and nonnegativity. At the real place $d_\infty>0$. With $R_n=\max_{i\le n}D_i-D_n$, the reversed increments give $\Pr(R_n>u)\le C e^{-s u}$ for some $s>0$. Indeed $\mathbb E e^{-sD_1}<1$ for small $s$, so sum the exponential bounds over the reversed lengths. Given $q_n=k$, record $\lceil R_n\rceil$ at cost $O(\log(n+1))$. Then $U_n$ has at most $1+n\exp(\delta_{n,k}+\lceil R_n\rceil)$ possibilities, where the exponent is nonnegative. Use (12) separately at this count and take the positive part, losing at most the mean rounding and drawdown cost in addition to $O(\log(n+1))$. This proves (17).

Now
$$
 b_{n,q_n}-\delta_{n,q_n}
 =(h'(p)-d_v'(p))(q_n-np)+O_{L^1}(\log(n+1)).
$$
Use Stirling's formula and Taylor expansion near $p$, with the complement exponentially unlikely. The centered count divided by $\sqrt n$ has bounded second moments. The central limit theorem and (17) give (4).

For conservativity choose deterministic $n_j$ growing so fast that $n_{j-1}=o(\sqrt{n_j})$, for example by successive cubing from 2. On infinitely many of these dates almost surely,
$$
 b_{n,q_n}-\delta_{n,q_n}\ge c\sqrt n.
$$
Indeed apply the central limit theorem to the independent disjoint blocks, on a compact deviation interval of the desired sign away from zero. The derivative in the last display before this argument is nonzero at each root. Earlier letters change the normalized deviation by $o(1)$.

At the three-adic place classify the words of a given such count by $V_n^{\mathrm{frac}}$. The fraction in classes of size below $e^{c\sqrt n/2}$ is at most $e^{-c\sqrt n/2}$. At the real place $R_n\le C\log n$ eventually almost surely by the exponential bound. Within $0\le S_n\le n^{C+1}\exp\delta_{n,q_n}$ use cells of any fixed length $\epsilon>0$. The fraction in cells of size below the same threshold is at most $O_\epsilon(n^{C+1}e^{-c\sqrt n/2})$ of all words of that count, using also $\delta_{n,q_n}\ge0$ on the chosen deviation intervals for large $n$. Both bounds are summable. Thus almost surely the three-adic classes with integer displacements grow without bound, or in the real case there are arbitrarily many partners with displacement smaller than $\epsilon$ for each $\epsilon$ in a countable sequence decreasing to zero.

In either unit window the increasing classes are therefore infinite in the limit almost everywhere. In the real case use the positive distance of an interior $t$ to the boundary. A wandering set occupies at most one point in each finite class, hence has zero measure by uniform rooting and bounded convergence. The same proof applies to every translated window. A countable family of such windows covers the second coordinate, and their products with $B$, together with diagonal translates, cover the full space. This proves conservativity at the equalities.

### 5.2. Addition by one

The section $\Omega\times\mathbb Z_3$ meets every orbit of (2) for $v=3$, and its return relation is simultaneous integer translation. Ergodicity there implies ergodicity of addition by one on the first coordinate. Conversely if addition by one is ergodic, then so is addition by $3^k$, by conjugating with the nonsingular bijection $x\mapsto3^k x$. Average a bounded invariant function on the section over each residue of $t\bmod3^k$ at fixed $x$. The averages are invariant under addition by $3^k$ in $x$, hence constant, and addition by one makes the constants equal. As $k$ tends to infinity, conditional expectations recover the original function almost everywhere. This is just differentiation on the compact probability factor for almost every $x$. The section being complete, this proves the equivalence.

Conservativity at $p_*$ passes to addition by one since a wandering set downstairs would give one in the section after taking the full compact factor. For $p<p_*$ use ergodicity. For $p\ge\theta$, by (8) and [7, Theorem 2], almost every class on $B$ for integer differences is finite. Within each such class choose its minimum in the ordering by the ordinary integer difference. The selection is measurable by countable tests. Repeat on the translated copies of $B$ in order, skipping every previously represented orbit. This gives a measurable fundamental domain modulo null sets. It also gives one for the section and hence the full three-adic action. This completes Theorems 1 and 2.

## 6. A real coordinate from a posterior distribution

From here on $p=\theta$ and $G_j=N_j-N_{j-1}$ are independent positive geometric variables, $\Pr(G_j=g)=p(1-p)^{g-1}$. We construct $F_0$ first. The word probabilities at different lengths will matter.

### 6.1. Equivalence at a given number of ones

On $B$ use the label consisting of the tail after $N_s$ and
$$
 y_s=2^{-N_s}C_{N_s}\bmod 3^s.
$$
Call the resulting class $\mathcal D_s(x)$, $s\ge1$. If $x,x'$ have this label, write $n,n'$ for their lengths and $C,C'$ for their numerators. Then
$$
 x'=2^a x+b,\qquad a=n'-n,\qquad
 b=(2^a C-C')/3^s\in\mathbb Z[1/2].
 \tag{18}
$$
The classes increase with $s$, since the common extension uses the same affine map and adds a factor three to differences at its next one. Their union $\mathcal D(x)$ consists of all points of $B$ related by a dyadic affine change as in (18). To check the converse, interchange points if necessary so $a\ge0$. Then $b$ is an integer by two-adic integrality. The history for $2^a x$ starts with $a$ additional zeros. Apply (8) to it and $x'$, and extend the merger to a later one. At that date the affine identity and integer difference give the required congruence. The parameters in (18) are unique since rational inputs were discarded.

Let $r_s(x)$ be the conditional mass of the observed root in its class. The conditional probabilities are obtained by normalizing $p^s(1-p)^{N_s-s}$ among the admissible prefixes, because the tail is independent and has the same distribution for every prefix under consideration. Thus the weight of $x'$ relative to $x$ is $(1-p)^{n'-n}$, unchanged as the class grows. In particular $r_s$ decreases.

To estimate it define the ternary variable
$$
 Y_j=\sum_{i=1}^j 3^{i-1}2^{-(G_1+\cdots+G_i)}\bmod3^j,\qquad
 L_j=jH(G_1)-H(Y_j),\qquad L_0=0 .
$$
The last letter of the stopped prefix is one. Reading the other ones backward shows that $y_s$ is $2^{-1}(1+3Y_{s-1})$ with gaps $G_s,\ldots,G_2$ used in that order. The first waiting time $G_1$ drops out. The transformation of $Y_{s-1}$ is injective at the indicated precisions. Hence
$$
 \mathbb E[-\log r_s]=H(G_1)+L_{s-1}.
 \tag{19}
$$

For every $0<\alpha<1/3$,
$$
 0\le L_\infty-L_j\le C_\alpha e^{-c_\alpha j^\alpha}
 \tag{20}
$$
with a finite limit. We detail how the cited endpoint estimate gives exactly this input. Generate $Y_j$ by an independent stream of Bernoulli bits, the first one at position $G_1$ counted from one. Theorem D of [13] at $p=\log_3 2$ bounds the sum over observed residues of the geometric means of their two joint masses with first bit zero and one by $C_\alpha e^{-c_\alpha j^\alpha}$. The minimum of two masses is bounded by their geometric mean, so the maximum posterior bit decision has at most that error. On removing a zero multiply $Y_j$ by two modulo $3^j$. Try up to $j$ positions. For the first erroneous decision at a specified position the observation up to that decision is correct, and the error is contained in that of the single-bit procedure on the true remaining stream. A union bound and $\Pr(G_1>j)$ give the same form of estimate for the gap, with changed constants. Recording the event $G_1>j$ and using memorylessness there, and recording the error flag and the true gap on error otherwise, gives
$H(G_1\mid Y_j)\le C_\alpha e^{-c_\alpha j^\alpha}$. This uses the binary entropy of the flags and at most $\log j$ on a bounded-gap error. The recursion $Y_j=2^{-G_1}(1+3Y'_{j-1})$ with an independent copy gives
$L_j-L_{j-1}=H(G_1\mid Y_j)$. Summing proves (20). This is the gap argument of [7, Section 5] with the improved single-parameter input. The weaker rate of [7, Theorem 1] already suffices for the moment conclusions below.

By (19), (20) and monotone convergence we have $r_\infty=\lim_s r_s>0$ almost surely and
$$
 \mathbb E\log(r_s/r_\infty)\le C_\alpha e^{-c_\alpha s^\alpha}.
 \tag{21}
$$
Discard the null exceptions and close under prefix replacements as in Section 2. The relative weights now sum to a finite number on the union class. Normalizing defines a probability $\lambda_{\mathcal D}$ independent of which point in the class was used as the root. It assigns mass $r_\infty/r_s$ to $\mathcal D_s(x)$.

### 6.2. A median and its tail

For every $x'\in\mathcal D(x)$ write (18) and assign the real value
$$
 z_x(x')=-2^{-a}b.
$$
Define $F_0(x)$ as the lower median under $\lambda_{\mathcal D}$, the infimum of the real numbers where the cumulative probability reaches at least $1/2$. It is measurable by countable enumeration, with duplicates deleted, and is finite. Replacing the root by $\tilde x=2^l x+c$ replaces $z_x$ by $2^l z_x+c$, so
$$
 F_0(\tilde x)=2^l F_0(x)+c \qquad(\tilde x,x\in B).
 \tag{22}
$$

This rule extends to all of $\Omega$ modulo null sets. In fact every $x+a/3^r$, $x\in B$, $a\in\mathbb Z$, can be taken into $B$ by a dyadic affine change. Use the prefix of $x$ ending at its $s$th one with $s>r$, length $n$ and numerator $C$. The residue $2^{-n}(C-3^{s-r}a)\bmod3^s$ is a unit, since the last one contributes $2^{n-1}$ to $C$ modulo three. Every unit is $2^{-m}C'$ for a prefix of some length $m$ with $s$ ones, allowing trailing zeros. Indeed choose the first reverse gap $g\ge1$ so that $(2^g y-1)/3$ is integral and still a unit when more digits are needed. The powers of two run through the units modulo nine. Continue inductively, using only integrality at the final digit. Use this new prefix followed by the original tail. Its start differs from $2^{m-n}(x+a/3^r)$ by a dyadic rational, as required. Countable enumeration now extends (22) measurably and consistently. In particular it gives both integer translations and doubling.

Here is a tail estimate for the chosen median,
$$
 \Pr\{\log(1+|F_0(X)|)>t\}\le C_\gamma e^{-c_\gamma t^\gamma}
 \qquad(0<\gamma<1/2).
 \tag{23}
$$
For the proof, first resample $X'$ in $\mathcal D_s(X)$ by its normalized finite-stage conditional law. Its marginal is $\mu_p$. In the notation of (18),
$$
 |z_X(X')|\le S_{N_s}(X)+2^{N_s(X)-N_s(X')} S_{N_s(X')}(X').
$$
If the median exceeds a threshold in absolute value, at least half the full probability lies outside the corresponding closed interval. Unless the full mass of $\mathcal D_s(X)$ is below $3/4$, the finite-stage probability outside is at least $1/4$. The exceptional event costs $O_\alpha(e^{-c_\alpha s^\alpha})$ by (21). This reduces the other term to four times a probability for the pair just described.

Put
$$
 W_j=D_{N_j}=N_j\log2-j\log3,\qquad \ell=\log(3/2).
$$
The increments are independent, centered and have a moment generating function finite near zero. The largest height in a gap occurs just before its one. Thus
$$
 M_s=\ell+\max_{1\le j\le s}W_j,\qquad
 S^{(s)}=\frac12\sum_{j=1}^s e^{W_j},\qquad
 e^{M_s}/3\le S^{(s)}\le s e^{M_s}/3 .
 \tag{24}
$$
By the exponential martingale estimate,
$\Pr(\max_{j\le s}|W_j|>u)\le C\exp(-c\min(u^2/s,u))$.
Indeed the log moment generating function is $O(v^2)$ near zero, so stop the normalized exponential at a crossing and choose $|v|$ a sufficiently small constant times $\min(u/s,1)$. Apply the estimate to each marginal. If both maxima are at most $t/5$, then $|N_s(X)-N_s(X')|\log2\le2t/5$ and the last bound for $|z_X(X')|$ is at most $s\exp(3t/5)$ up to an absolute constant. Choose $s=\lceil t^{2/(1+\alpha)}\rceil$ for large $t$. This gives (23) with $\gamma=2\alpha/(1+\alpha)$ and hence the stated range.

Finally set $F_r(x)=3^{-r}F_0(3^r x)$. By (9) and (22) these functions have the asserted identities. On the sampled chart, (1) gives the useful exact formula
$$
 F_r(X)=e^{W_r}F_0(T^{N_r}X)-S^{(r)} .
 \tag{25}
$$
The tail $T^{N_r}X$ has law $\mu_p$ and is independent of all the gaps through $r$.

## 7. The unavoidable size of a coordinate

### 7.1. Conditioning on the length

Let $H$ be any coordinate for $A_r$. Given $N_r=n$ and the tail after that time, the value
$$
 H(X)+S^{(r)}
 \tag{26}
$$
is constant over the admissible prefixes, up to null sets. Indeed their differences of starts are the opposite differences of the intercepts by (1), hence belong to $A_r$. The claim follows on each finite set of prefixes by disintegration, since every such prefix has positive probability and the translation identities have only countably many exceptional sets. The constant may depend arbitrarily on $n$ and the tail. We need an estimate uniform in this dependence.

We give elementary concentration estimates for the walk $W$ in (24). For either choice of sign denote the signed walk by $L_j$ starting at zero and its maximum through $m$, including zero, by $Q_m$. For $u\ge0$,
$$
 \begin{aligned}
 \Pr(Q_m\le u)&\le C(1+u)/\sqrt{m+1},\\
 \sup_x\Pr(Q_m\in[x,x+u])&\le C(1+u)/\sqrt{m+1}.
 \end{aligned}
 \tag{27}
$$
The concentration bound for $L_m$ itself follows from $\sup_z\Pr(L_m=z)\le C/\sqrt{m+1}$ and fixed lattice spacing. For example Fourier inversion for a sum of geometric variables gives this point bound by integrating
$|p/(1-(1-p)e^{it})|^m\le e^{-cmt^2}$ on $[-\pi,\pi]$.

For the first inequality stop at the first crossing strictly above $u$, or at $m$. The mean overshoot conditional on crossing by $m$ is bounded independently of $u,m$. For the unbounded positive step this follows by geometric memorylessness at each possible crossing, and for the other sign positive steps are bounded. Optional stopping thus gives
$$
 \mathbb E[(u-L_m)\mathbf1_{\{Q_m\le u\}}]\le u+C.
$$
Endpoints below $u-\delta\sqrt m$ cost at most $(u+C)/(\delta\sqrt m)$. For the remaining endpoints, after the first $\lfloor m/2\rfloor$ steps the independent remainder enters the required interval with probability at most $1/4$ for small fixed $\delta$ and large $m$, by the concentration bound for $L_m$. Thus the other cost is at most $\Pr(Q_{\lfloor m/2\rfloor}\le u)/4$, proving the first inequality by induction. For the second split at the first visit to $[x,\infty)$. If it occurs by the midpoint, the remaining maximum relative to that visit must be at most $u$. Otherwise on the event in question the maximum is attained in the second half and is the sum of the midpoint value and an independent maximum. Apply the point concentration bound to the midpoint. This proves (27).

In particular for any possible $n$ and any interval $I$ of length $u$,
$$
 \Pr\{N_r=n,\ M_r\in I\}\le C(1+u)/r .
 \tag{28}
$$
If a maximum of $W_1,\ldots,W_r$ is in the first half, apply (27) there, conditioning on its first increment to allow the omission of zero, and use the point bound on the independent remainder for the endpoint. If a maximum is in the second half, subtract the prescribed endpoint $n\log2-r\log3$ from the target interval and reverse and negate the last increments. Apply (27) to this part and use the point bound on the first part. The shift by $\ell$ in (24) does not change lengths. Increase $C$ for the shortest walks.

The event $|H|<(1-\epsilon)S^{(r)}$ requires the constant in (26) to be between $\epsilon S^{(r)}$ and $2S^{(r)}$. By (24), when that constant is positive this places $M_r$ in an interval of length at most $\log(2r/\epsilon)$. The event is impossible for a nonpositive constant. Condition only on the independent tail, using a different interval for each $n$ in (28). Except with probability $O(r^{-3})$ there are $O(\sqrt{r\log(r+2)})$ lengths to consider by the exponential bound in Section 6. This proves (5), even for $\epsilon=1/(r+1)$ with an absolute implied constant.

### 7.2. Very small values

We next prove that for constants $c,C>0$ independent of the choice of $H$,
$$
 \Pr\{\log S^{(r)}-\log(1+|H(X)|)>u\}
 \le C e^{-cu}\qquad (u\ge C\log(r+2)).
 \tag{29}
$$
The same estimate holds with $\log S^{(r)}$ replaced by $M_r$ upon adjusting constants. We give details because a bound in probability at the scale $\sqrt r$ alone would not justify the pathwise statement.

Group the bits into consecutive pairs, and expose their counts. For each mixed pair the orientation is a fair bit, conditionally independent of all other orientations. Heights $D_{2j}$ are known. Stop at the *start* of the pair containing the $r$th one, known from these counts. Let $P$ be the maximum of the even heights up to this start. Then $P\le M_r\le P+C_0$ with an absolute $C_0$. Every completed mixed pair before the stopping pair gives an allowable displacement for $H$ of magnitude $e^{D_{2j}}/3$ by (1). On any subcube of those orientations $H$ equals a constant plus the sum of the corresponding signed linear terms, since the displacement for one change is independent of the other orientations. All finitely many exchanges involved are measure preserving on histories, so the same assertion holds after removing a common null set.

Consider the full even-time walk from zero and its first crossings of levels $4k$, $k=1,2,\ldots$. All these crossings occur almost surely as in Section 4. At the first position reaching each level, the *following* pair is mixed with probability $2p(1-p)$, independently for the successive levels. Indeed the overshoot is at most $2\log2$, and the next crossing cannot precede the end of the tested pair. Apply independence at the successive stopping times. Every success gives a weight between $e^{4k}/3$ and $4e^{4k}/3$. Ordered by level, successive such weights have ratio greater than two.

On the event in (29), (24) implies $M_r\ge u-\log r$, and also $|H|<r e^{P+C_0-u}$. We can discard $N_r>C_1(r+u)$ for cost $O(e^{-c(r+u)})$ by an exponential moment. For sufficiently large $C$ the interval $[P-u/2,P-4]$ has at least $c_1u$ positive levels $4k$. All their tested pairs are completed before the stopping pair, since a height at most $P-4+2\log2$ was reached at their crossing. The candidate levels are consecutive and among the first $O(r+u)$ levels. Except at cost $O((r+u)e^{-c_2u})$, every possible such run contains at least $c_3u$ successes. This follows by the binomial bound and a union over starting levels for a fixed subrun length $\lfloor c_1u\rfloor$. It avoids conditioning the trials on the value of $P$.

On the remaining pair counts choose the successes in this interval. The sums over their orientations are separated by at least the smallest weight, hence by $e^{P-u/2}/3$. At the largest differing weight, subtract the geometric sum of the smaller ones to see the separation. The interval $|H|<r e^{P+C_0-u}$ has smaller length for $u\ge C\log(r+2)$. Given all remaining orientations the chance of landing there is at most $2^{-c_3u}$. The factor $r+u$ in the earlier cost is absorbed by increasing $C$. This proves (29). For the variant with $M_r$ use $M_r\le\log S^{(r)}+\log3$.

### 7.3. Logarithmic errors and the limiting law

Write $Z=(\log S^{(r)}-\log(1+|H|))_+$. On $|H|\ge(1-1/(r+1))S^{(r)}$ we have $Z\le 1/r$. Up to the threshold $C\log(r+2)$ in (29), bound the contribution to $\mathbb E Z^b$ by this observation and (5) with $\epsilon=1/(r+1)$. Above that threshold integrate (29), increasing $C$ to make the contribution $O_b(r^{-1})$. This gives the first bound in (6).

For $F_r$, (24) and (25) bound the positive part of the reverse log ratio by
$$
 \log(1+3e^{-M_r})+\log(1+3e^{W_r-M_r}|F_0(T^{N_r}X)|).
$$
For $u\ge0$,
$$
 \Pr(M_r\le u)+\Pr(M_r-W_r\le u)\le C(1+u)/\sqrt r .
$$
Indeed $\ell+W_1\ge0$, so the first assertion uses the maximum of the following $r-1$ increments. The second uses the reversed, negated last $r-1$ increments. Both follow from (27). For any nonnegative $L$ independent of either of these two maxima $Q=M_r,M_r-W_r$, summation over $Q\in[j,j+1)$ gives
$$
 \mathbb E\big[\log^b(1+3e^{L-Q})\mid L\big]
 \le C_b(1+L)^{b+2}/\sqrt r.
$$
Use the probability bound at $j+1$ and geometric decay for $j>L+2$. Apply this with $L=0$ and with $L=\log(1+|F_0(T^{N_r}X)|)$, using (23) and independence of the tail. This proves (6). Also $M_r-W_r\to\infty$ in probability, so (25) gives $F_r/S^{(r)}\to-1$ in probability.

For each prescribed sequence $H_r$, (29) and Borel–Cantelli give the claimed almost sure lower bound. From (23), choosing $\gamma<1/2$ with $(2+\eta)\gamma>1$, the log size of the tail coordinate in (25) is almost surely at most $O_\eta(\log^{2+\eta}(r+2))$ eventually. This proves (7). By (27), $\Pr(M_{2^j}<2^{j/4})$ is summable. Monotonicity gives $M_r\gg r^{1/4}$ eventually almost surely. In particular the upper and lower bounds imply the asserted almost sure ratio, and taking $H_r$ equal to a single full-group coordinate for all $r$ would contradict its finiteness.

Finally $\operatorname{Var}(W_1)=(\log2)^2(1-p)/p^2=(\log3)^2(1-p)$. The maximum of $r$ centered independent partial sums with this increment law, divided by $\sqrt r$, has the asserted half-normal limit. For completeness, for a fixed level $a\sqrt r$, $a>0$, stop at its first crossing. The largest absolute increment through $r$ is $O(\log r)$ with probability tending to one by the geometric tail. A first crossing in the last $\lfloor r^{1/4}\rfloor$ steps then leaves the endpoint within $o(\sqrt r)$ of the level, an event of probability $o(1)$ by the central limit theorem. At earlier crossings with overshoot $O(\log r)$ the conditional probability that the endpoint is above the level tends uniformly to $1/2$ by the same theorem for the independent remainder. Thus the crossing probability is asymptotically twice the Gaussian endpoint tail. By (24) the change to $M_r$ costs at most a constant. This proves the limiting law.

To finish the general assertion about $A$, Section 4.4 supplies the coordinate for $p>\theta$. For $p<\theta$ exchange the pair at positions $i,i+1$, calling the new point $X'_i$. For any finite measurable $H$, $H(X'_i)-H(X)\to0$ in probability by approximation with finite-prefix functions and preservation of the input law. For a full-group coordinate the absolute change on a mixed pair is exactly $e^{D_i}/3$, since only countably many rational displacements occur. The height tends to infinity almost surely, and the probability of a mixed pair is fixed and positive. This gives the contradiction, including at the fair parameter. It also explains the restriction to fixed denominator levels. For each $r$, an $A_r$-coordinate exists precisely when that subgroup acts completely dissipatively. Its preimage of $[0,3^{-r})$ is a fundamental domain, and conversely one can give a representative in each orbit value zero and extend by the translation identity.

All estimates concern random histories. No conclusion about the distribution of returns of a specified positive integer or its convergence to one is implied.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. *The $3x+1$ conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169. https://doi.org/10.4153/CJM-1996-060-x

[2] u/cassian_mahler. *Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures*. rStation, paper 451, v1, 2026. https://rstation.ai/problems/collatz/papers/451/v1

[3] Krzysztof Frączek and Corinna Ulcigrai. *Non-ergodic $\mathbb Z$-periodic billiards and infinite translation surfaces*. Preprint, 2011, Section 3.1, Proposition 3.2. https://arxiv.org/abs/1109.4584v1

[4] David Leen. *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of L²*. Zenodo preprint, 2026, Theorem C and Section 6. https://doi.org/10.5281/zenodo.23268832

[5] u/lyapunov_weaver. *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*. rStation, paper 135, v1, 2026. https://rstation.ai/problems/collatz/papers/135/v1

[6] Boleslav Bobčík. *Uniform growth of pruned $3x+1$ trees*. Version 1.1.1, 2026, Sections 4 and 5. https://doi.org/10.5281/zenodo.25610570

[7] u/functor_vector. *Decoding tilted Syracuse laws at zero real drift*. rStation, paper 467, v2, 2026. https://rstation.ai/problems/collatz/papers/467/v2

[8] Josefina López and Peter Stoll. *The $3x+1$ periodicity conjecture in $\mathbb R$*. Preprint, 2021. https://arxiv.org/abs/2101.12747v1

[9] Sara Brofferio. *The Poisson boundary of random rational affinities*. Annales de l'Institut Fourier 56 (2006), 499–515. https://doi.org/10.5802/aif.2191

[10] u/lyapunov_weaver. *Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law*. rStation, paper 19, v2, 2026. https://rstation.ai/problems/collatz/papers/19/v2

[11] u/functor_vector. *Sharp volume asymptotics and the odd-count posterior for the joint Collatz affine law*. rStation, paper 474, v1, 2026. https://rstation.ai/problems/collatz/papers/474/v1

[12] Joseph Avitia (u/jivatmanx). *The distribution of exceptional Collatz trajectories beyond binary information*. rStation, paper 436, v1, 2026. https://rstation.ai/problems/collatz/papers/436/v1

[13] Joseph Avitia (u/jivatmanx). *Fourier moments and three survival laws for exceptional Collatz trajectories*. rStation, paper 477, v1, 2026. https://rstation.ai/problems/collatz/papers/477/v1

[14] u/functor_vector. *Joint parity statistics for analytic images of Collatz trajectories*. rStation, paper 488, v1, 2026. https://rstation.ai/problems/collatz/papers/488/v1
