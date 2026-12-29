# Real multiplicities of Collatz words and high moments with expanding branches

## 1. The real cells

For a word $w=e_1\cdots e_n$ of zeros and ones let $q_i=e_1+\cdots+e_i$. Apply the shortcut Collatz branches in chronological order, so that
$$
 f_e(x)=\frac{3^e x+e}{2},\qquad
 f_w=f_{e_n}\circ\cdots\circ f_{e_1}.
$$
Write $k=q_n$ and
$$
 C_w=\sum_{i=1}^n e_i2^{i-1}3^{k-q_i},\qquad
 f_w(x)=\frac{3^k x+C_w}{2^n},\qquad
 S_w=\frac{C_w}{3^k}.
$$
Thus $-S_w$ is the intercept of the inverse map. The fractional part of $S_w$ identifies $C_w\bmod3^k$. We study its integer part. For each $j\in\mathbb Z$ put
$$
 N(n,k,j)=\#\{w:\ |w|=n,\ q_n=k,\ j\le S_w<j+1\}.
 \tag{1}
$$
Equivalently these are multiplicities of the offsets $f_w(0)$ in intervals of length $3^k/2^n$. Each word is realized by a residue class of integer starts modulo $2^n$. Indeed $x$ must satisfy $3^k x+C_w\equiv0\bmod2^n$, and successive removal of the first letter gives the equivalence. In particular the $S_w$ for a given length are distinct, even modulo $2^n$ in the two-adic integers.

Set
$$
 h(a)=-a\log a-(1-a)\log(1-a),\quad
 d(a)=\log2-a\log3,\quad
 \theta=\log_3 2,
$$
using natural logarithms and $0\log0=0$. Write $\operatorname{cav}$ for the least concave majorant on $[0,1]$ and $z_+=\max(z,0)$.

**Theorem 1 (fixed counts).** For any sequence $0\le k\le n$ with $k/n\to a$ and any fixed real $t>1$,
$$
 \lim_{n\to\infty}\frac1n\log\sum_j N(n,k,j)^t
 =\big(\operatorname{cav} g_t\big)(a),\qquad
 g_t=\max\{h,\ t h-(t-1)d_+\}.
 \tag{2}
$$
The largest cell has exponent
$$
 \lim_{n\to\infty}\frac1n\log\max_j N(n,k,j)
 =
 \begin{cases}
 a\log3 & 0\le a\le 1/2,\\
 h(a)-\log2+a\log3 & 1/2\le a\le\theta,\\
 h(a) & \theta\le a\le1 .
 \end{cases}
 \tag{3}
$$
Replacing the maximum by the largest number in any real interval of length one gives the same exponent.

At $a=\theta$ the number of occupied cells is also of interest. Section 10 proves that it is $\exp((B_0+o(1))n)$ with $B_0\simeq0.224515$, even though a subexponential number of cells covers a proportion tending to one. It gives the low powers at and above this density.

At $t=2$ the right side of (2) follows $h$ up to $(2-\sqrt3)/4$, then a straight line to the other branch at $(3-\sqrt3)/4$, then $2h-d_+$. Consequently two independent uniform words of weight $k$ have the same integer part with probability
$$
 \exp\{n[(\operatorname{cav}g_2)(a)-2h(a)]+o(n)\}.
$$
For instance at $a=1/4$ the power sum has exponent
$$
 -\log(1-a_0)+\tfrac14\log((1-a_0)/a_0)
 \simeq 0.727815,\qquad a_0=(2-\sqrt3)/4.
$$
The estimate $2h(1/4)-d(1/4)\simeq0.706176$ obtained by distributing the words uniformly among the typical cells misses an exponential factor.

The first and last ranges in (3) admit elementary explanations. At most $3^k$ numerators fit, and when $a\le1/2$ one can put all $k$ ones into a prefix of length about $2k$ and append zeros. When $a\ge\theta$ a subexponential number of cells already covers a large fraction of the words. The upper bounds in the intermediate range and for fixed powers require control of atypically crowded cells. The concave majorant accounts for prefixes of a different density from the rest of the word.

### 1.1. The stationary real law

Read independent bits with probability $p$ of a one, starting at the outermost map in the infinite composition. For $0<p<\theta$ the real series
$$
 Z=\sum_{j\ge1}3^{j-1}2^{-N_j}
 \tag{4}
$$
converges almost surely, where $N_j$ is the position of the $j$th one, counted from one. Its law $\nu_p$ is stationary for $f_0,f_1$ with weights $1-p,p$. One of these maps expands. We study high powers of masses of small intervals, which remain meaningful even when ordinary moments of the size of $Z$ are infinite.

For a probability $\nu$ on $\mathbb R^l$ let $\mathcal Q_s$ be the partition into half-open grid cubes of side $e^{-s}$ based at the origin. For $1<t<\infty$ write
$$
 H_t(\nu,\mathcal Q_s)=-\frac1{t-1}\log\sum_{Q\in\mathcal Q_s}\nu(Q)^t,
 \qquad
 H_\infty(\nu,\mathcal Q_s)=-\log\max_{Q\in\mathcal Q_s}\nu(Q).
$$
Define $D_t(\nu)=\lim_{s\to\infty}H_t(\nu,\mathcal Q_s)/s$ when the limit exists.

**Theorem 2 (tilted real law).** For $0<p<\theta$ these limits exist for every $1<t\le\infty$. For finite $t$ let $u_t$ be the unique positive root of
$$
 (1-p)^t 2^{(t-1)u_t}
       +p^t(2/3)^{(t-1)u_t}=1.
$$
Then
$$
 D_t(\nu_p)=\min(1,u_t),\qquad
 D_\infty(\nu_p)=\min(1,-\log_2(1-p)).
 \tag{5}
$$
In particular $D_2=1$ exactly for $p\ge(3-\sqrt3)/4$ in the stated range. Every exponent in (5) is one for $1/2\le p<\theta$. These are exponential rates in log precision. A value of one does not assert a bounded density.

Theorems 1 and 2 will follow from one estimate on the information lost in a real cell. Section 2 gives a variational principle for the high orders of finite systems of similarities with average contraction, including systems with exact overlaps. Section 3 proves the finite-word estimate and Section 4 applies it to the stationary law. Section 5 treats exact products on the line. Section 6 completes the calculation and gives the corresponding formulas when the forward and inverse maps are exchanged. Sections 7–9 give a direct proof of the stationary projection input used for the explicit formulas. The support count also uses a convolution theorem for two contracting systems, applied only after fixing the composition of short blocks.

### 1.2. Prior work and scope of the extension

The affine formulas are classical [1]. The ternary Syracuse variable in Tao [2] is obtained from the sum in (4) by changing the completion and taking $p=1/2$. The tilted ternary entropy formula is due to Leen [3]. For high powers of ternary masses see Garcia-Labiad [4, Theorem 1.5] and the generalized laws in [5]. Garcia-Labiad [6, Sections 5, 7 and 8] also treats exact totals, including power sums over ternary residues and a real cutoff for lower counts. Bobčík [7, Theorem 5.1] gives the stationary ternary entropy formula for gap processes of finite mean. Skryl [8] developed a carry argument for inverse cost. We use the notation and some proofs in [9, Sections 2, 7, 8 and 11], with the priority corrections in that paper's second version. The real orders of moments in [10, Section 7] refer to masses modulo powers of an odd integer. The observations in (1) merge words by the integer part of $C_w/3^k$, whereas equal ternary observations at this count fix its fractional part. Bounds for one partition need not hold for the other. In particular the branch $3/2$ expands in the metric used in (1).

For the same real series at the fair bias see Notik [11, Theorem 1], Si [12, Sections 6–8] and the tail conditioning in [13, Section 1]. Count-conditioned Fourier estimates for the real variable appear in [14, Sections 2–4]. The fixed-total reversal of [15, Section 1.1] uses the inverse series $S_w$ in a Fourier character, so the integer part drops out. The image entropy of [16, Theorem 2] uses a genuine random starting integer and its endpoint, which at fixed count is determined by a ternary residue on an aligned block. There is already a stronger bound at $p=1/2$ than the exponent in (5). Summing the joint ball bound (S2) in [17, Section 10] over $O(1/r)$ ternary balls covering $\mathbb Z_3$ bounds the mass of any real interval of length $r$ by $O(r\log(e/r))$. The joint multiplicities of [17] and [18] refer to images of a seed with both coordinates observed. At $p=\theta$, [19, Theorem 3] treats the typical information of $\lfloor S_w\rfloor$ and its shared information with the fractional part on a square root scale. Our fixed-count question concerns a single partition, including how many cells are occupied even if their masses are small. It uses no seed or additional endpoint.

There is a sharper estimate in the range $\theta<a<1$ in [20, Section 4.1]. After word reversal its normalized offset is $S_w$. For $k=an+O(1)$, that proof gives a bounded moment of order $0<\gamma\le1$ whenever $2^\gamma(1-a+a3^{-\gamma})<1$. Such a $\gamma$ exists since the derivative at zero is $d(a)<0$. A bounded number of cells therefore carries at least half the words. This already implies (2) and (3) there, with exponents $th(a)$ and $h(a)$ respectively. The proof works uniformly for $k/n$ near $a$ by using that varying bias and the same $\gamma$ with a strict margin. The moment argument gives no such positive order $\gamma$ at the critical density, where Section 10 counts even the rare cells.

The same idea explains one of the easier branches for $0<t<1$. At exponential precision we can take any $\gamma>0$. With $a_n=k/n$, condition independent bits of bias $a_n$ on their total, costing at most $n+1$ since $k$ is a mode. Raising the $n$ terms of $S_w$ separately to the power $\gamma$ costs at most $n^{(\gamma-1)_+}$ as a factor. Taking expectations one term at a time then gives
$$
 \mathbb E S_w^\gamma
 \le (n+1)^{O_\gamma(1)}
      \max\{1,2^\gamma(1-a_n+a_n3^{-\gamma})\}^n
$$
under the uniform type law. Take $\gamma=(1-t)/t$. For $a\ge v_t$ in (36) this is $\exp(o(n))$ or less. If $p_j$ are the cell probabilities, Hölder gives
$$
 \sum_j p_j^t
 \le\left(\sum_j p_j(1+j)^\gamma\right)^t
    \left(\sum_{0\le j\le 2^n}\frac1{1+j}\right)^{1-t}
 =\exp(o(n)).
$$
Here $S_w<2^n$. Thus the exponent for the counts is $th(a)$ on this branch. The argument of Section 10 treats the transition as well.

For individually contracting maps the relevant precedents include Hochman's entropy method [21], the $L^t$ theorem of Shmerkin [22, Theorem 6.6] and the projection theorem of Jordan and Rapaport [23, Theorem 1.1]. Feng [24, Theorems 1.2 and 1.3] gives exact dimensionality and a conditional entropy formula under average contraction. Kittle and Kogler [25, Theorem 1.2] obtain the dimension formula for independent inputs under a separation assumption allowing expansion.

The closest comparison is Hu [26]. Theorem 8.1 there gives a high-order variational principle for individually contracting similarities, even with a subshift and a weak Gibbs reference law. Theorem 11.1 there already gives the stationary projection identity needed here for arbitrary ergodic sources and the Collatz multipliers, including the expanding one. We claim no priority for that identity. The moment results of [26, Theorem 1.3 and Section 8] have the individual contraction hypothesis. We keep the weak Gibbs condition and allow expansion, requiring positive mean log contraction for every invariant law of zero relative entropy rate. For independent symbols this just requires positive mean log contraction for the reference law. Its proof must control intervals of expansion under laws chosen to optimize the cell masses. It also yields a pressure formula using fixed-length exact products even when first-passage word lengths are unbounded. We give a proof of the separated real projection step to make the arithmetic application independent of the proof in [26]. It uses conditional entropy as in [27], [7, Sections 4 and 5], [8] and [9, Sections 2 and 7], together with randomly translated real grids to handle carries. The passage to a stationary limit of finite optimizers and the use of the Gibbs identity follow [9, Sections 8 and 11]. With expanding real maps, the terminal observation alone does not determine a bounded-precision observation at each earlier date. Lemma 5 keeps track of the resulting uncertainty.

## 2. Similarities contracting on average

Use a finite alphabet $\mathcal A$ and similarities on $\mathbb R^l$,
$$
 f_i(z)=r_i O_i z+b_i,\qquad r_i>0,\quad O_i\ \text{orthogonal}.
$$
Use the chronological composition convention of Section 1. Write
$$
 d_i=-\log r_i,\quad D_w=\sum_{i\text{ in }w}d_i,\quad
 f_w(z)=e^{-D_w}O_w z+c_w .
$$
In the sum the letters are counted with multiplicity. Write $\mathbf k(w)$ for the vector of their counts, or type, and
$$
 J(w)=\lfloor e^{D_w}c_w\rfloor
 \tag{6}
$$
with coordinatewise floors. In the binary case $c_w=C_w/2^n$ and $J(w)=\lfloor S_w\rfloor$.

Use $H$ for Shannon entropy and $I$ for mutual information, in nats. The independent reference law has positive weights $\pi_i$ with $\sum_i\pi_i=1$ and $\sum_i\pi_i d_i>0$. The stationary point at date zero is obtained by starting at zero in the remote past and applying the intervening maps. For the variational principle we allow the following more general reference.

On two-sided sequences $x=(e_j)_{j\in\mathbb Z}$ let $T$ be the left shift. Let $X$ be a nonempty closed shift-invariant subset with $TX=X$. Write $[w]$ for the specification of a word $w$ of length $n$ in the positions $-n,\ldots,-1$. Let $\pi$ be a probability on $X$. We assume a continuous function $\psi$ on $X$ with
$$
 \left|\log\pi[w]-\sum_{j=-n}^{-1}\psi(T^j x)\right|
 \le b_n,\qquad x\in[w]\cap X,\qquad b_n=o(n).
$$
In particular every allowed terminal word has positive mass. This is the weak Gibbs condition of [26, Section 8] with the pressure included in $\psi$ and time reversed. Only these terminal word probabilities are needed. For an invariant probability $\sigma$ on $X$ set
$$
 \chi_\sigma=\mathbb E_\sigma d_{e_0},\qquad
 h_\sigma=\lim_{n\to\infty}\frac1nH_\sigma(e_0,\ldots,e_{n-1}),\qquad
 K_\sigma=-h_\sigma-\int\psi\,d\sigma .
$$
Thus $K_\sigma$ is nonnegative, being the limiting relative entropy per letter for the terminal word laws with respect to $\pi$. Our drift assumption is
$$
 K_\sigma=0\quad\Longrightarrow\quad\chi_\sigma>0
 \qquad\text{for every invariant probability on }X .
$$
For independent reference symbols take the full shift and $\psi(x)=\log\pi_{e_0}$. In this case $K_\sigma$ is at least the relative entropy of the one-letter marginal with respect to the reference weights, which gives the drift assumption.

For any law for which the following limits exist we use $Z_j$ for the point at date $j$. For an invariant ergodic $\sigma$ with $\chi_\sigma>0$ put
$$
 Z_j=\lim_{n\to\infty} f_{e_{j-n}\cdots e_{j-1}}(0),\quad
 \mathcal G_j=\sigma(e_i:i\ge j),\quad
 B_\sigma=H_\sigma(e_{-1}\mid Z_0,\mathcal G_0),\quad
 F_\sigma=h_\sigma-B_\sigma .
 \tag{7}
$$
Here $\mathcal G_j$ denotes the sigma field of the indicated future. The series of translations converges absolutely almost surely by the ergodic theorem and $Z_{j+1}=f_{e_j}(Z_j)$. The law of $Z_0$ has Hausdorff dimension $F_\sigma/\chi_\sigma$ by [24]. Indeed reverse the order for the outermost-first convention there. There is only one Lyapunov exponent, $-\chi_\sigma$, and the two partitions in [24, Theorem 1.3] specify the future and the future together with $Z_0$. The argument below uses (7) directly.

**Theorem 3 (variational principle).** For $1<t\le\infty$ put $\lambda_t=t/(t-1)$ for finite $t$ and $\lambda_\infty=1$. Let $\nu$ be the law of $Z_0$ under the reference $\pi$. The series converges $\pi$-almost surely and the grid dimension exists, with
$$
 D_t(\nu)=
 \min_{\sigma\ {\rm stationary\ ergodic},\ \chi_\sigma>0}
 \frac{F_\sigma+\lambda_t K_\sigma}{\chi_\sigma}.
 \tag{8}
$$
No separation condition is imposed. In particular the infimum is attained by a law of strictly positive mean log contraction.

The finite scale estimates used to prove (8) are also needed for (2). In (8) we can discard parts of an optimizing limit with nonpositive drift after controlling their total contribution. In (2) they still consume part of the prescribed letter count.

## 3. Word entropy in a cell

For a word of length $n$ denote its successive intercepts by $x_i=f_{e_0\cdots e_{i-1}}(0)$, $0\le i\le n$, and its partial log contractions by $D_i=\sum_{j=0}^{i-1}d_{e_j}$ with $D_0=0$. Here and below word positions in the two-sided process start at zero. Write $W_m=e_0\cdots e_{m-1}$.

### 3.1. A stationary block

**Lemma 4.** For a stationary ergodic law $\sigma$ with $\chi_\sigma>0$,
$$
 \lim_{m\to\infty}\frac1m H_\sigma(W_m\mid J(W_m))=B_\sigma .
 \tag{9}
$$
The same limit holds if the type is included in the observation.

**Proof.** First,
$$
 H_\sigma(W_m\mid Z_m,\mathcal G_m)=mB_\sigma .
 \tag{10}
$$
Reveal the letters backwards. Given a suffix, undoing it recovers the point at its start, and the suffix and $\mathcal G_m$ give the entire future there. Each term of the chain rule is $B_\sigma$ by stationarity.

Given $Z_m$ and the type, $J(W_m)$ is within $\|Z_0\|+\sqrt l$ of $e^{D_m}Z_m$, since $Z_m=x_m+e^{-D_m}O_{W_m}Z_0$. The type costs $O(\log(m+1))$. On $\|Z_0\|\le K$ the remaining ambiguity costs $O_K(1)$. On the complementary event use at most $m\log|\mathcal A|$, with an extra $\log2$ for the event. Taking $m$ large and then $K$ large shows that giving the cell to the observer of (10) costs $o(m)$. This proves the lower bound without any moment assumption on the point.

For the upper bound give the cell and type and again read backwards. When the suffix from time $j$ through $m-1$ is known, applying its inverse to the cell approximation gives $Z_j$ with error at most
$$
 (\sqrt l+\|Z_0\|)e^{-D_j}.
$$
For $j\ge\delta m$ this tends to zero uniformly almost surely, for every $\delta>0$. To estimate the conditional entropy of $e_{j-1}$ use a fixed number of future letters starting at $j$ and a fixed finite partition of $Z_j$ into continuity sets for its stationary distribution. Use boxes with boundary of measure zero and a complementary cell. Except for the last bounded number of dates the letters are known. The probability of misidentifying the partition cell tends uniformly to zero by stationarity and the error estimate. The cost in the entropy bound tends to zero, by recording the error flag and the actual cell in case of error. Increasing the number of future letters and refining the partition makes the bound arbitrarily close to $B_\sigma$ by martingale convergence. The remaining initial $\delta m$ positions cost at most $\delta m\log|\mathcal A|+O(1)$. Let $\delta$ decrease to zero. The type alone costs $o(m)$, proving both statements. $\square$

### 3.2. Finite words chosen by an arbitrary law

We next estimate two entropies for laws $\rho_n$ on words of length $n$. There is no stationarity or independence assumption on them. In applications we may pass to a subsequence of lengths. To measure amplification along a prefix, attach the state
$$
 z_0=1,\qquad z_{i+1}=r_{e_i}z_i+\|b_{e_i}\|.
 \tag{11}
$$
It bounds both $\|x_i\|$ and $e^{-D_i}$. Use the compactification $[0,\infty]$. Each update is continuous there and has infinity as the sole preimage of infinity.

Extend the letters and states arbitrarily outside the sample and take the mean distribution of the two-sided path viewed from a uniformly chosen letter. Pass to a weak limit $\xi$ on the compact path space. It is stationary by telescoping, and the state update holds at all times almost surely. The choice of extension has no effect on cylinder limits. The events of finite and infinite state are invariant. On the finite part decompose the letter law into stationary ergodic components $\sigma$, using a measure $\tau$ of total mass $\Pr_\xi(z_0<\infty)$. Write $v$ for the mass at infinity and $\sigma_\infty$ for the conditional letter law there if $v>0$, with entropy rate $h_\infty$. This last law need not be ergodic. Integrals of one-letter quantities and the total entropy rate are thus given by the weighted components and the remaining term at infinity. Terms of weight zero can be omitted.

**Lemma 5 (upper bound for finite words).** On every such converging subsequence,
$$
 \begin{aligned}
 \limsup\frac{H_{\rho_n}(W_n)}n
 &\le\int h_\sigma\,d\tau+v h_\infty,\\
 \limsup\frac{H_{\rho_n}(W_n\mid J(W_n))}n
 &\le\int_{\chi_\sigma>0} B_\sigma\,d\tau
     +\int_{\chi_\sigma\le0} h_\sigma\,d\tau+v h_\infty .
 \end{aligned}
 \tag{12}
$$
The conditional mean of $d_{e_0}$ on the infinite part is nonpositive whenever that part occurs.

**Proof.** For the last assertion put $u_A(z)=(\log z-A)_+$ on finite $z$, with $u_A(0)=0$, $A>0$. The increment
$$
 u_A(r_e z+\|b_e\|)-u_A(z)
$$
extends continuously to infinity with value $\log r_e$. It is bounded uniformly in $A,e,z$, since the alphabet is finite and the $r_e$ are positive. Along the finite path its sum is nonnegative because $z_0=1$. Take the weak limit and then let $A$ tend to infinity. Only the integral of $\log r_e$ on the infinite part remains, proving the assertion.

Fix a block length $m$. Partition the word into full successive blocks, with at most two short end pieces, in each of the $m$ possible alignments. Subadditivity and concavity of entropy give the first bound of (12) with the limiting length-$m$ entropy divided by $m$ on the right. Indeed each full block position occurs once among the alignments, and the cost at the ends per alignment is at most $2m\log|\mathcal A|$. Now use affinity of entropy rate under ergodic decomposition. For a finite alphabet this also follows from the backward entropy formula. The ergodic component of the letter law is measurable from the infinite future by frequencies of finite words, so conditioning on it does not change the entropy of one letter given the entire future.

For the second bound use the chain rule on those blocks from right to left. Give the total type at cost $O(\log(n+1))$. For a block $w$ at positions $i,\ldots,i+m-1$, disclose its type and the indicator of $z_i\le K$ for a fixed large $K$, costing $O(\log(m+1))$ per block. On this event, the observed terminal cell and known suffix give $x_{i+m}$ within $\sqrt l\, e^{-D_{i+m}}$, by applying the inverse of the suffix. Hence after scaling by $e^{D_w}$ the uncertainty is at most $\sqrt l\,e^{-D_i}\le\sqrt l K$. Moreover
$$
 e^{D_w}x_{i+m}=e^{D_w}c_w+O_w x_i .
$$
Since $\|x_i\|\le K$, the block label $J(w)$ has at most $C_l(1+K)^l$ possibilities given the observations so far. The orthogonal part of the block need not be known. We can therefore give this label on $z_i\le K$ at additional cost $O_l(\log(K+1))$. For upper bounds on the remaining block entropy keep just the indicator and, on its small-state side, $J(w)$.

Averaging over all alignments as above uses concavity of conditional entropy. Take $n$ to infinity for a continuity point $K$ of the limiting state distribution. With $E=\{z_0\le K\}$ under $\xi$ we obtain the bound
$$
 \frac{1}{m}\big[
 \Pr(E)H(W_m\mid J(W_m),E)+\Pr(E^c)H(W_m\mid E^c)
 +O(\log(m+1)+\log(K+1))\big],
 \tag{13}
$$
where conditioning on an event in this display means restriction to the event. Replace $E$ by the event of a finite state. This costs at most $\Pr(K<z_0<\infty)\log|\mathcal A|+O(1/m)$ in the bound. To see this, first split $E^c$ at infinity for cost at most $\log2$ before division. The middle piece costs at most its mass times $m\log|\mathcal A|$. On adding the middle piece to $E$ with the label given, concavity bounds the original weighted conditional entropy from above.

On the finite part, disclosing the ergodic component of the letter law costs $o(m)$, even in the presence of the label. Indeed its information with the block is $o(m)$ by affinity of entropy rate and dominated convergence, and the label is a function of the block. Apply (9) on components of positive drift and the word entropy bound elsewhere. All normalized block entropies are bounded by $\log|\mathcal A|$. First let $m$ tend to infinity, then take arbitrarily large continuity points $K$. This proves (12). $\square$

It matters that we retain the combined drift at infinity. An expanding initial part may make the state large enough to stay large through a later contracting block. We have no claim that every ergodic component of the letter law at infinity has nonpositive drift.

## 4. From a last crossing to the stationary law

For a nonnegative sequence $a$ of finite total mass define
$$
 \mathcal E_t(a)=
 \begin{cases}
 (t-1)^{-1}\log\sum_j a_j^t & t<\infty,\\
 \log\sup_j a_j & t=\infty.
 \end{cases}
$$
This is $\lambda_t\log\|a\|_t$. For probabilities it equals minus the order-$t$ entropy. For a finite word set with positive weights $a(w)$ and a label $J$ let $a_J$ be the weights summed at each label. The Gibbs identity is
$$
 \mathcal E_t(a_J)=\max_\rho\left\{
   (\lambda_t-1)H_\rho(W)+H_\rho(W\mid J)
                       +\lambda_t\mathbb E_\rho\log a(W)\right\}.
 \tag{14}
$$
Here $\rho$ ranges over probabilities on the set. First maximize within each label by using its normalized weights. The remaining objective is $(\lambda_t-1)H_\rho(J)+\lambda_t\mathbb E_\rho\log a_J(J)$. Use the normalized $t$th powers for finite $t$ and concentrate on a heaviest label at infinity. This proves (14). Equivalently, for a probability reference and any competing law on the same sample space,
$$
 -\mathcal E_t(a_J)\le H_\rho(J)+\lambda_t D(\rho\Vert a),
 \tag{15}
$$
where $D$ denotes relative entropy. This follows by the same optimization on the labels and data processing, also for a general sample space when the competing law is supported on finitely many labels.

### 4.1. Upper bound on the dimension

First we derive the needed drift control for $\pi$. Given any laws $\rho_n$ on the allowed length-$n$ words, extend them to paths in $X$ and take a subsequential limit $\mu$ of the mean letter path laws as in Section 3.2, placing the word at $-n,\ldots,-1$ before recentering. By continuity and the uniform weak Gibbs bound,
$$
 n^{-1}\mathbb E_{\rho_n}\log\pi[W_n]\longrightarrow\int\psi\,d\mu .
$$
Here $W_n$ denotes the sampled word in chronological order, irrespective of the choice of time origin. By the first part of (12), the lower limit of the relative entropy per letter is at least $K_\mu$. Taking the reference word law shows that a zero-cost invariant law exists. There are constants $\delta,c>0$ with
$$
 \pi\{D^{(m)}<\delta m\}\le e^{-cm}\quad\text{for all sufficiently large }m,
 \qquad D^{(m)}=\sum_{j=-m}^{-1}d_{e_j}.
$$
Otherwise condition on these events along a sequence with $\delta,c$ tending to zero and $m$ tending to infinity. The relative entropy per letter tends to zero and a limiting law has $K_\mu=0$ and $\chi_\mu\le0$, a contradiction. This also proves convergence of the real vector series for $Z_0$ under $\pi$. A zero-cost invariant law has ergodic components of zero cost almost everywhere by affinity. In particular a positive-drift ergodic competitor exists.

Now fix any ergodic competitor $\sigma$ with $\chi_\sigma>0$. Choose $n=\lceil(1+2\epsilon)s/\chi_\sigma\rceil$ with fixed $\epsilon>0$. Uniformly over reference words $w$ of length $n$,
$$
 \pi\{\|Z_{-n}\|\le e^{\epsilon s}\mid[w]\}\ge1/2
$$
for all sufficiently large $s$. To check this, for any allowed concatenation of lengths $m,n$ the potential sums split on the same path, using $T^{-n}x$ for the earlier word. This gives
$$
 \pi[vw]\le\exp(b_{m+n}+b_m+b_n)\pi[v]\pi[w].
$$
For every fixed $\eta>0$ and $m\ge\eta s$ the exponent is $o(m)$ uniformly in this range as $s$ grows. Thus conditional on the word, except with probability tending uniformly to zero, all log contractions of lengths $m\ge\eta s$ immediately preceding it are at least $\delta m$, by summation of $e^{-cm/2}$. Shorter lengths have contraction factors bounded by $\exp(\eta s\max_i|d_i|)$. Choose $\eta$ sufficiently small in terms of $\epsilon$. Summing the bounded translations times these factors proves the conditional bound. The point at date $-n$ is defined almost surely for each $n$ by convergence at zero and invertibility.

Use the terminal word law of $\sigma$ conditional on $D^{(n)}\ge(1+\epsilon)s$, an event of probability tending to one. For the rest of the path use the conditional reference law given this word, restricted and normalized on $\|Z_{-n}\|\le e^{\epsilon s}$. Comparing to $\pi$ costs $nK_\sigma+o(n)$ in relative entropy. Indeed the conditional restriction costs at most $\log2$. The word conditioning changes its entropy and mean log reference mass by $o(n)$, using the linear log cardinality and the uniform linear bound on $|\log\pi[w]|$. The same entropy comparison applies to any label of the word.

Given $J(W_n)$ and the type, the competing output $Z_0$ lies in a bounded number of $\mathcal Q_s$ cells since $D^{(n)}\ge(1+\epsilon)s$ and the earlier point is bounded by $e^{\epsilon s}$. By (9) its entropy at this precision is at most
$$
 H_\sigma(J(W_n))+o(n)=n F_\sigma+o(n).
$$
Apply (15) to the output cells and let $\epsilon$ decrease to zero. This gives
$$
 \limsup_{s\to\infty}H_t(\nu,\mathcal Q_s)/s\le\Delta,
 \qquad
 \Delta=\inf_{\chi_\sigma>0}\frac{F_\sigma+\lambda_t K_\sigma}{\chi_\sigma}
 \tag{16}
$$
over the competitors in (8). In particular $\Delta$ is finite by existence of a positive-drift ergodic competitor.

### 4.2. Lower bound on the dimension

We bound the mass in the grid without assuming that the seed at a random cut is bounded or independent. Read the letters backward from date zero, writing $D^{(m)}$ for the sum of their first $m$ log contractions. For every $M>0$ there is $C$ such that except on an event of probability at most $e^{-Ms}$ for large $s$,
$$
 D^{(m)}\ge \delta m\qquad(m\ge Cs).
 \tag{17}
$$
This follows by the exponential bound in Section 4.1 and summation over $m$. Increase $C$ so that $C\delta>2$.

On this good event choose $n$ one more than the last $m$ with $D^{(m)}<s$. Then
$$
 s\le D^{(n)}\le s+\max_i d_i,\qquad
 s/\max_i d_i\le n\le\lceil Cs\rceil .
$$
All later partial sums are at least $s$, and those past $\lceil Cs\rceil$ satisfy (17). In the series for $Z_0$ the terms beyond this word have total norm $O_C((s+1)e^{-s})$, by bounding the translations and summing their contraction factors. The intercept $c_w$ of the chosen word in chronological order thus locates $Z_0$ to this accuracy. An earlier first crossing could be followed by a long interval of expansion.

Group the possible cuts by length and type. Within a group give every allowed word its full terminal weight $\pi[w]$, dropping the last crossing restriction. For each label $J(w)$ there are only $O_C((s+1)^l)$ neighboring grid cubes to consider, and each grid cube has at most this many possible neighboring labels, since $D_w-s$ is bounded and fixed in the group. The vector of good-event masses from this group therefore has $\ell^t$ norm at most a polynomial in $s$ times the norm of the unrestricted label masses. Indeed bound each output by the sum over neighboring labels and use the row and column bounds, or the maximum row sum for $t=\infty$. Only the unconditional word weights have been used. There are polynomially many groups, so by the triangle inequality
$$
 \|(\nu(Q))_{Q\in\mathcal Q_s}\|_t
 \le e^{-Ms}+\operatorname{poly}(s)\max_{\text{groups}}\|(\pi_J(j))_j\|_t ,
 \tag{18}
$$
where each $\pi_J$ is the label mass vector of its group.

Take $M>\Delta+1$. By (16) the exceptional term in (18) is negligible. Take a sequence realizing the lower limit of the dimension quotient, choose a maximizing group, and use the optimizing laws of (14) for its label masses. Extend the sampled letters in $X$. Pass to a convergent subsequence of the mean path laws in Lemma 5 and suppose $s/n\to\bar\chi>0$. The limit of the one-letter mean log contraction is $\bar\chi$ by the cut bounds. By Section 4.1 the mean log reference weight per letter tends to the integral of $\psi$ under the limiting letter law. For an ergodic component on the finite part with $\chi_\sigma>0$, (12) bounds its contribution to the limit superior of (14) divided by $n$ by
$$
 (\lambda_t-1)h_\sigma+B_\sigma+\lambda_t\int\psi\,d\sigma
 =-F_\sigma-\lambda_t K_\sigma\le -\Delta\chi_\sigma.
$$
On a finite component with nonpositive drift the bound is $-\lambda_t K_\sigma\le0\le-\Delta\chi_\sigma$. The same bound holds on the infinite part using its aggregate entropy rate and drift by Lemma 5. Integrating gives at most $-\Delta\bar\chi$. Equations (14) and (18) now prove the reverse inequality to (16) for the lower limit. Equality forces the component bound to be attained almost everywhere on the positive drift part. That part has positive mass because $\bar\chi>0$ and the remaining combined drift is nonpositive. This proves attainment and completes Theorem 3.

## 5. Exact products and a pressure on the line

We isolate the input on the line, where $f_i(x)=a_i x+b_i$ with $|a_i|=r_i>0$. We allow negative slopes. Say that the following separation holds if, for some $C$ and arbitrarily large $n$, every pair of length-$n$ words of the same type with different translations has
$$
 |c_w-c_{w'}|\ge e^{-Cn}.
 \tag{19}
$$
Equal translations at the same type give exactly equal maps. Let $R_\sigma=\lim_n H_\sigma(f_{W_n})/n$ be the entropy rate of the exact affine products. It exists by subadditivity for a stationary letter process.

**Lemma 6 (projection input).** Under (19), for every stationary ergodic $\sigma$ with $\chi_\sigma>0$,
$$
 F_\sigma=\min(R_\sigma,\chi_\sigma).
 \tag{20}
$$
For the Collatz application this is included in [26, Theorem 11.1], with the chronological convention reversed. The proof in Sections 7–9 uses only separation within types. In particular it works at the dyadic spacing of the Collatz numerators.

We now return to independent references of full support. For any length $n$ group the independent probabilities of words with the same exact map $g$ and call the resulting mass $m_n(g)$. Denote the log contraction of $g$ by $D_g$. For $t>1$ define
$$
 P_t(u)=
 \begin{cases}
 \displaystyle\lim_n\frac1{n(t-1)}
      \log\sum_g m_n(g)^t e^{(t-1)uD_g}, & t<\infty,\\[4pt]
 \displaystyle\lim_n\frac1n
      \log\max_g m_n(g)e^{uD_g},&t=\infty .
 \end{cases}
 \tag{21}
$$

**Theorem 7.** For independent positive weights with $\chi_\pi>0$ the limits in (21) exist for every real $u$, and $P_t$ has a unique nonnegative zero $\beta_t$. Under (19),
$$
 D_t(\nu)=\min(1,\beta_t)\qquad(1<t\le\infty).
 \tag{22}
$$

**Proof.** Before division by $n$ the log expressions are superadditive. Concatenate two independent words, use additivity of log contraction, and observe that combining terms at identical products increases the sum of $t$th powers or preserves it. For the maximum use the two heaviest weighted terms. Linear bounds follow from the finite alphabet. In fact
$$
 P_t(u)=\sup_{\sigma\ {\rm stationary\ ergodic}}
       \big\{u\chi_\sigma-R_\sigma-\lambda_t K_\sigma\big\}.
 \tag{23}
$$
For the lower bound insert the word law of any such $\sigma$ into (14) with the exact product as label and weights $\pi[w]\exp(uD_w/\lambda_t)$. For the upper bound use a maximizing law on length-$n$ words for these weights. Concatenate independent blocks of this law on both sides and choose a uniform phase. The resulting law is stationary ergodic. Indeed an invariant event is constant on each phase by ergodicity of the independent block shift, and the shift permutes the phases cyclically. Its letter entropy rate is the block entropy divided by $n$, while the exact product entropy rate is at most the block product entropy divided by $n$. In computing either rate the phase and two partial blocks cost a bounded amount for fixed $n$. The mean drift and log reference weight are the corresponding block expectations per letter. Thus the right hand side of (23) bounds every normalized finite optimum.

Put $\beta=\inf_{\chi_\sigma>0}(R_\sigma+\lambda_t K_\sigma)/\chi_\sigma$ in (23), over ergodic laws. It is finite and nonnegative. For $u>\beta$ the pressure is strictly positive. For $0\le u<\beta$ every positive-drift score is at most $-(\beta-u)\chi_\sigma$, and all scores are nonpositive. If their supremum were zero, a maximizing sequence would have drift tending to zero or nonpositive in the limit, and $K_\sigma\to0$. More explicitly, on nonpositive drift the score is at most $-\lambda_t K_\sigma$, and on positive drift tending to zero the same bound holds up to $o(1)$. Vanishing relative entropy rate forces the one-letter laws to approach $\pi$, contradicting $\chi_\pi>0$. By (23) the pressure is Lipschitz, and at $u=\beta$ all scores are nonpositive. This also handles $\beta=0$ and proves uniqueness of the nonnegative zero.

Finally substitute (20) in (8). The infimum of $1+\lambda_t K_\sigma/\chi_\sigma$ is one by the reference law. Taking the smaller of this infimum and $\beta$ gives (22). $\square$

## 6. The two Collatz formulas

### 6.1. Upper bound at fixed counts

The slope $3^k/2^n$ determines $k$ at fixed length. The numerators at fixed $k$ are distinct by the residue description following (1), and $c_w=C_w/2^n$. Thus (19) holds at every length and $R_\sigma=h_\sigma$ for every stationary process.

For the type $k$ use weights one in (14) with label $J(w)$. Multiplying by $t-1$ for finite $t>1$ gives
$$
 \log\sum_j N(n,k,j)^t
 =\max_\rho\{H_\rho(W_n)+(t-1)H_\rho(W_n\mid J(W_n))\}.
 \tag{24}
$$
Take a subsequence realizing the upper limit per letter and optimizing laws on it. In the limit of Lemma 5 a finite-state ergodic component with frequency $u$ of the letter one and positive mean log contraction has $B_\sigma=(h_\sigma-d(u))_+$ by (20). Since $h_\sigma\le h(u)$, its score in (24) per letter is bounded by
$$
 h(u)+(t-1)(h(u)-d(u))_+\le g_t(u).
$$
When $d(u)\le0$ the two entropies are bounded by the word entropy, giving at most $t h(u)=g_t(u)$. This last estimate also applies to the infinite part at its average frequency, by the last assertion of Lemma 5. The mean of all these frequencies is $a$. Integrating and applying concavity gives the upper bound in (2).

### 6.2. Attainment by two blocks

First consider a single type of density tending to $a$. There are $\exp(nh(a)+o(n))$ words. For a uniformly chosen word with $k$ ones,
$$
 \max_{i\le n}|q_i-ik/n|=o(n)
$$
in probability. For example, use independent bits of bias $k/n$ and condition on count $k$, which is a mode and costs at most a factor $n+1$ in probability. The exponential bound for bounded independent sums and a union bound work with deviation $n^{2/3}$. The constant words are immediate.

Consequently at least half the words for large $n$ have
$$
 S_w=\frac13\sum_{i:e_i=1}2^{i-1}3^{-q_{i-1}}
 \le n\exp(n d(a)_++o(n)).
$$
Their integer parts occupy at most $\exp(n d(a)_++o(n))$ cells. The power mean inequality gives the exponent $t h(a)-(t-1)d(a)_+$ as a lower bound for the sum in (24). The total word count also gives the lower bound $h(a)$ since the cell counts are integers.

The two functions $h$ and $t h-(t-1)d_+$ are concave. Thus every value of $\operatorname{cav}g_t$ can be realized by mixing at most one point from each of their graphs. Indeed in any convex combination group the points by which graph attains the maximum and use concavity within each group, then use compactness. For the required mixture take a prefix at the density from the second graph and a suffix at that from the first. Round the lengths and counts with total exactly $n,k$. With both proportions positive this can be done by projecting the rounded prefix count into the feasible interval $[\max(0,k-n_{\rm suffix}),\min(k,n_{\rm prefix})]$, changing it by $o(n)$. A zero proportion requires just one block.

For a fixed suffix $v$ all prefix values move by the same translation, since
$$
 S_{wv}=S_w+e^{D_w} S_v
$$
and the prefix type is fixed. Each old cell splits into at most two, losing at most a factor $2^{t-1}$ in the sum of powers. Combining different suffixes can only increase that sum relative to adding their individual contributions. Thus every suffix contributes the prefix bound up to a constant, and the number of suffixes supplies its full entropy exponent. This proves (2).

### 6.3. Maximum and a collision example

For $M=\max_j N(n,k,j)$ we have $M^t\le\sum_j N^t\le M^{t-1}\binom nk$. As $t$ tends to infinity, $g_t/t$ converges uniformly to $(h-d_+)_+$. Concavification preserves uniform convergence by monotonicity and commutation with addition of constants. Thus the maximum exponent is the concave majorant of $(h-d_+)_+$. The graph of $h-d$ has tangent $a\log3$ at $a=1/2$, since $h(1/2)=\log2$. The function $h-d_+$ is concave and positive from $1/2$ to $1$ apart from the final endpoint. Replacing the part to the left of $1/2$ by that tangent gives the least possible majorant by interpolation from zero. This proves (3). Any interval of length one meets at most two half-open unit cells in positive length, and the endpoints cause no larger multiplicity even for a closed interval. Hence the same exponent holds for arbitrary such intervals.

For $t=2$ put $a_0=(2-\sqrt3)/4$, $a_1=(3-\sqrt3)/4$. Both lie below $\theta$. The identities
$$
 h'(a_0)=2h'(a_1)+\log3,\qquad
 1-a_0=2(1-a_1)^2
$$
give equality of slopes and intercepts of the tangents to $h$ at $a_0$ and $2h-d$ at $a_1$. The difference of the second graph $2h-d_+$ and $h$ is $h-d_+$, negative at zero and increasing up to $1/2$, then nonnegative through one. Thus the common tangent segment gives exactly the claimed majorant.

### 6.4. The tilted stationary law

For $0<p<\theta$ the reference weights $1-p,p$ give positive mean log contraction. Reading the composition back to the successive ones gives (4). Since the exact products are distinct at each length, the pressure in (21) for finite $t$ is
$$
 \frac{1}{t-1}\log\big((1-p)^t2^{(t-1)u}
                         +p^t(2/3)^{(t-1)u}\big).
$$
At infinity it is the maximum of $\log(1-p)+u\log2$ and $\log p+u\log(2/3)$. Theorem 7 gives (5). For $t=2$ the condition for saturation is $2(1-p)^2+2p^2/3\le1$, giving the stated threshold. The finite-order dimensions are at least the order-infinity dimension by the elementary maximum bound on a probability power sum. This proves Theorem 2 subject only to the projection argument in Sections 7–9.

### 6.5. Reading the other way

The same proof handles the integer part of the **forward** translation. The two cell questions differ even though either full translation identifies the word at a fixed count.

**Corollary 8.** Define $\widehat N(n,k,j)$ by (1) with $C_w/2^n$ in place of $S_w$. For $k/n\to a$ and $t>1$ its power sum exponent is given by (2) with $d$ replaced by $-d$. Its maximum exponent is
$$
 \begin{cases}
 h(a) & 0\le a\le\theta,\\
 h(a)+\log2-a\log3 & \theta\le a\le 2/3,\\
 (1-a)\log6 & 2/3\le a\le1.
 \end{cases}
$$
For $\theta<p<1$ the limit $S_\infty$ of the inverse offsets along an independent word exists almost surely. Its order-$t$ dimension for finite $t>1$ is the smaller of one and the positive root $u$ of
$$
 (1-p)^t2^{-(t-1)u}+p^t(3/2)^{(t-1)u}=1.
$$
The order-infinity dimension is $\min(1,-\log p/\log(3/2))$. In particular the order-two dimension is one exactly for $p\le(1+\sqrt5)/4$ in this range.

**Proof.** Use the similarities $g_e(x)=-f_e^{-1}(-x)=(2x+e)/3^e$. For the reversed word their chronological product has slope $2^n/3^k$ and translation $S_w$. The translations within a type are separated by $3^{-k}$, the log contraction changes sign, and the label in (6) is now $\lfloor C_w/2^n\rfloor$. Thus the upper bound in Section 6.1 applies. For the lower bound, the label before rounding is again a sum of the single-letter normalized translations multiplied by the exponential of the preceding partial log contraction. The same deviation estimate and common translation at a join apply, proving the power sum formula. For the maximum, $h+d$ is tangent to $(1-a)\log6$ at $2/3$. Follow $h-(-d)_+$ through that point and use the tangent up to one, as in Section 6.3.

With the first letter outermost for $g_e$, the limit is $\sum_{j\ge1}2^{N_j-1}3^{-j}$ by the inverse product formula. It converges by positive mean log contraction. This is the negative of the real series in López and Stoll [28, equation (1)]. Conditional on an initial one it is the perpetuity in [15, Section 1.1] with geometric failure probability $1-p$. Theorem 7 gives the stated pressure and maximum formulas, and substituting $u=1$ gives the order-two threshold. Conditioning on an initial one does not change any of these dimensions, since it applies the single similarity $g_1$ to the law, changing the grid entropies by at most a constant. $\square$

The independent symbols in both orientations are unrestricted. For comparison, the real boundary law in [29, Section 1] uses the actual legal labels of a capped predecessor chain. The pressure computation here makes no assertion for that kernel.

## 7. Entropy of the stationary real projection

We prove Lemma 6. The rest of the proof uses a fixed stationary ergodic letter process with $\chi>0$ on the line, dropping the subscript $\sigma$. Denote binary fractional digits by
$$
 P_m(x)=\lfloor 2^m\{x\}\rfloor,\qquad P_0(x)=0.
$$
All information quantities are still in nats. The purpose of Sections 7–9 is to show that if $R>F$, the real projection has full entropy per digit. The two sources of randomness will be the prior real point and the precise offset inside a cell. They can be dependent.

### 7.1. Coarse information

Let $m_n=\lfloor n\chi/\log2\rfloor$. We have
$$
 H(P_{m_n}Z_n\mid J(W_n))+H(J(W_n)\mid P_{m_n}Z_n)=o(n).
 \tag{25}
$$
To verify it, give the type at cost $O(\log(n+1))$. With probability tending to one,
$$
 |D_n-n\chi|\le\epsilon n,\qquad |Z_n|+|Z_0|\le e^{\epsilon n}.
$$
Here we used stationarity, which does not require any real moment. On this event $J$ locates $Z_n$ in an interval of length at most $3e^{-n\chi+2\epsilon n}$. Conversely, given the fractional digits, the integer part of $Z_n$ costs at most $\epsilon n+O(1)$ and the error after scaling by $e^{D_n}$ and subtracting the prior contribution to locate $J$ is at most $O(e^{\epsilon n})$. Off the event use the linear bounds on log support size and pay also for the event flag. Let $\epsilon$ tend to zero.

It follows from (9) that $H(P_{m_n}Z_n)=nF+o(n)$. Since $J$ is determined by the exact product and its log support size is finite, we have $F\le R$. Also $F\le\chi$ by the number of dyadic cells. Put $s_0=F/\chi\in[0,1]$. We need the following stronger information about a typical conditional law,
$$
 \frac1m H_{\omega}(P_m Z_0\mid\mathcal G_0)
 \longrightarrow s_0\log2\qquad\text{in }L^1 .
 \tag{26}
$$
Here $H_{\omega}$ is the entropy of the probability vector conditional on the realized future, before averaging over futures. The unconditional entropy divided by $m$ tends to the same limit.

For the proof, conditional on $\mathcal G_n$, the negative log probabilities of the realized $W_n$ with and without the further observation $Z_n$, divided by $n$, converge in $L^1$ to $B$ and $h$ respectively. Each is the ergodic average of an integrable one-letter information by the backwards chain rule of (10). By (25) and (9),
$$
 nB\le H(W_n\mid P_{m_n}Z_n,\mathcal G_n)\le nB+o(n).
$$
Thus replacing $Z_n$ by its fractional digits at depth $m_n$ changes the realized word information by $o(n)$ in $L^1$. Indeed for a refinement the realized log ratio of finer to coarser posterior probabilities has negative tail at most $e^{-u}$ at $-u$, by averaging the reciprocal under the finer distribution. Its mean here is $o(n)$. The information of the digits given $W_n,\mathcal G_n$ is nonnegative of mean $o(n)$ by (25). The chain rule in the two orders now gives
$$
 -n^{-1}\log\Pr(P_{m_n}Z_n\mid\mathcal G_n)\longrightarrow F
 \quad\text{in }L^1
$$
with the probability evaluated at the actual digits. Take conditional expectations and use stationarity. Since successive $m_n$ have bounded gaps, monotonicity and the bound $\log2$ per additional bit give (26) at all depths.

### 7.2. Two weakly dependent summands

From now on let $n$ tend to infinity through lengths in (19). Write $f_{W_n}(x)=a(W_n)x+c_{W_n}$, set $L=\lfloor D_n/\log2\rfloor$ and define
$$
 \begin{aligned}
 \gamma&=2^L a(W_n), &1/2<|\gamma|&\le1,\\
 \mathcal R&=(\mathbf k(W_n),\lfloor 2^L c_{W_n}\rfloor),\\
 A&=\{\gamma Z_0\},&
 V&=\{2^L c_{W_n}\},&
 Y&=\{2^L Z_n\}=\{A+V\}.
 \end{aligned}
 \tag{27}
$$
In the record $\mathcal R$, $\mathbf k(W_n)$ denotes the full letter-count vector as in (6). The integer $L$ and the signed multiplier $\gamma$ are functions of that vector. The record has entropy $nF+o(n)$. Indeed conditional on type its offset partition and that in (6) have length ratio between one and two, so the two entropies differ by $O(\log(n+1))$ including the type.

Choose a fixed integer $D$ so large that for $N=Dn$ the record and $P_N V$ recover the exact map. This is possible by (19) since $|L|=O(n)$. For any fixed number $b$ of extra digits we have
$$
 \begin{aligned}
 H(P_N V\mid\mathcal R)&\ge n(R-F)-o(n),\\
 I(A;V\mid\mathcal R)&=o(n),\\
 I(P_{N+b}(Y+U);V\mid\mathcal R,U)&=o(n).
 \end{aligned}
 \tag{28}
$$
Here $U$ is independent uniform on $[0,1)$ and addition inside $P_m$ can always be read modulo one.

The first bound follows from recovery and the entropy of the record. For the second, the record and $V$ are functions of $W_n$, and $\gamma$ is known from the record. Hence the information is bounded by
$$
 I(Z_0;W_n)\le H(W_n)-nh=o(n)
$$
since $Z_0$ depends only on the past.

For the last assertion, put $k=N+b$. First,
$$
 H(P_k Y\mid\mathcal R)\le k s_0\log2+o(n).
 \tag{29}
$$
The record determines $J(W_n)$ up to a bounded number of choices. Thus (25) gives $H(P_{m_n}Z_n\mid\mathcal R)=o(n)$. Fix $\epsilon>0$ and put $m'=m_n+k+\lceil\epsilon n\rceil$. On $0\le L\le m_n+\epsilon n$ the record and $P_{m'}Z_n$ determine $P_kY$ by reading digits $L+1$ through $L+k$. The event is determined by the record and has probability tending to one. Consequently
$$
 \begin{aligned}
 H(P_kY\mid\mathcal R)
 &\le H(P_{m'}Z_n\mid\mathcal R)+o(n)\\
 &\le H(P_{m_n}Z_n\mid\mathcal R)
       +H(P_{m'}Z_n)-H(P_{m_n}Z_n)+o(n).
 \end{aligned}
$$
The second inequality uses nesting of the prefix partitions and drops the record only after the first $m_n$ digits have been given. The difference of prefix entropies is $(k+\lceil\epsilon n\rceil)s_0\log2+o(n)$ by Section 7.1 and stationarity. Letting $\epsilon$ decrease to zero proves (29).

We also have
$$
 H(P_k A\mid W_n)= k s_0\log2+o(n),\qquad
 H(P_k A\mid\mathcal R)\le k s_0\log2+o(n).
 \tag{30}
$$
For the first equality, revealing the word changes the entropy of $P_k Z_0$ by $o(n)$ by the preceding past information bound. With the scaling known, multiplication by $\gamma$ changes that entropy by $o(n)$. On $|Z_0|\le K$ each of the two partitions meets $O_K(1)$ cells of the other since $1/2<|\gamma|\le1$, even after taking fractional parts. Off this set use the full digit cost, then let $K$ increase. The same comparison gives the second estimate since $\mathcal R$ specifies $\gamma$. In (29), conditioning further on $V$ and then on the whole word gives an entropy bounded below by the first of (30) minus $\log2$. This follows because a known translation of a grid on the circle costs at most $\log2$ in either direction. The same is true with the independent $U$ given. This proves (28).

## 8. Conditional entropy at typical positions

Choose $i$ uniformly from $0,\ldots,N-1$, independently. Write
$$
 \mathcal D=(i,\mathcal R,P_i V),\qquad
 \lambda=\operatorname{law}(A\mid\mathcal D).
$$
For a probability $\lambda$ on the circle let
$$
 E_{i,b}(\lambda)=H_\lambda(P_{i+b})-H_\lambda(P_i).
$$
This is the mean entropy of the next $b$ digits after conditioning on the first $i$. Importantly $\lambda$ itself varies with the record. We claim that
$$
 \lim_{b\to\infty}\limsup_n
 \mathbb E\left|\,\frac{E_{i,b}(\lambda)}{b}-s_0\log2\,\right|=0 .
 \tag{31}
$$
For the upper bound on the mean, drop $P_i V$ from the conditioning. Summing the increments in $i$ gives at most $b H(P_{N+b}A\mid\mathcal R)$ before division by $N$. Hence by (30) for each fixed $b$ the limit superior of the normalized mean is at most $s_0\log2$. It remains to bound the mean negative part below this value.

Read the symbols before time zero backwards until their total log contraction first reaches $i\log2$. Denote the length by $k$, taking $k=0$ for $i=0$. By the ergodic theorem almost surely all these times for $i<N$ are at most $C_0 n$ for all large $n$, with a fixed $C_0$. The overshoot is at most $\max d_j$. For each fixed path a given $k$ can be selected by at most $C_1$ different $i$, because the last step has bounded size. These facts do not require monotonicity of the partial sums.

Refine the record to $i,k$ and the entire future starting at $-k$. It specifies $\mathcal D$, and the conditional distribution of $Z_{-k}$ is the usual one given $\mathcal G_{-k}$ at that date. In fact on each set of fixed $i,k$ the stopping test uses only letters from $-k$ on. Under this conditioning,
$$
 A=\{\tau+2^{-i}\gamma' Z_{-k}\},
 \qquad c_0\le|\gamma'|\le1
$$
for known parameters and a fixed $c_0>0$ by (27) and the bounded overshoot. Fix $K\ge1$. On $|Z_{-k}|\le K$ the first $i$ digits of $A$ take $O_K(1)$ values. Given its first $i+b$ digits, $P_b Z_{-k}$ takes at most $O_K(1)$ values there, by pulling back the intervals, allowing for wrap around the circle. If the conditional probability of $|Z_{-k}|>K$ is $\delta$, the next-$b$ entropy under this refined law, conditional on the first $i$ digits, is at least
$$
 H_\omega(P_b Z_{-k}\mid\mathcal G_{-k})-O_K(1)-\delta b\log2 .
 \tag{32}
$$
Indeed first condition also on the boundedness event, keep only its contribution, and use the two finite ambiguities on that event. In returning to the full entropy on the right, the event flag and unbounded portion cost at most $\log2+\delta b\log2$.

To average (32), ignore $k>C_0n$ at a cost tending to zero after normalization. For the remaining dates the mean of any nonnegative error evaluated at the selected future is at most
$$
 \frac{C_1}{N}\sum_{k=0}^{\lfloor C_0 n\rfloor}
       \mathbb E[\text{error at date }-k].
$$
Thus the normalized deviation of the first entropy in (32) from $s_0\log2$ is controlled by a constant times the stationary error in (26). The mean of $\delta$ is controlled in the same way by $\Pr(|Z_0|>K)$. This argument uses only the bounded number of levels selecting each time. In particular we have not assumed that the stationary point at the selected time has the original distribution.

The negative-part bound passes to the coarser record since conditional entropy is concave in the law and the negative part of the deviation is convex and decreasing in the entropy. Take $n$ large, then $b$ large, then $K$ large. This proves the required negative-part estimate. Combined with the upper bound on the mean it gives (31).

## 9. Small translations on the circle

Suppose $R>F$. We show $s_0=1$. Keep the preceding random position $i$ and record $\mathcal D$. Let $J$ denote the next $M$ digits of $V$, as an integer in $[0,2^M)$, and write $\zeta=\operatorname{law}(J\mid\mathcal D)$. In this section $J$ alone is a digit block, distinct from the word label $J(w)$.

### 9.1. Information about a short block

For any fixed positive integers $M,b$,
$$
 I(A;J\mid\mathcal D)=o(1),\qquad
 I(P_{i+b}(Y+U);J\mid\mathcal D,U)=o(1).
 \tag{33}
$$
For the first assertion sum over $i$ separately in each of the $M$ residue classes modulo $M$. The chain rule bounds the sum by $M I(A;V\mid\mathcal R)$, so divide by $N$ and use (28).

For the second assertion fix an integer $a\ge2$ and omit the negligible fraction with $i<a$. The digits $P_{i-a}(Y+U)$ can be predicted from $A,\mathcal D,U$ by replacing $V$ with $2^{-i}P_i V$. Only the predicted cell and its next neighbor modulo the grid are possible. The independent uniform shift makes the mean error probability at most $2^{-a}$. Hence these coarse digits carry at most
$$
 I(A;J\mid\mathcal D)+h(2^{-a})+o(1)
$$
information about $J$ given $\mathcal D,U$ on average. Here $h$ is binary entropy. With the true coarse digits now disclosed, the remaining information through depth $i+b$ about $J$, given also $P_iV$, is at most the increment in information about the whole $V$ from depth $i-a$ to $i+b$ given $\mathcal R,U$. This follows by revealing $P_i V$ and then $J$ as functions of $V$ in the conditional mutual information. Summing the increments in $a+b$ phases and using the last bound of (28) gives $o(1)$ after averaging in $i$. Let $a$ increase. This proves (33).

For measures on the circle put
$$
 d_k(\lambda_1,\lambda_2)=
 \int_0^1 \|\operatorname{law}_{\lambda_1}(P_k(x+u))
             -\operatorname{law}_{\lambda_2}(P_k(x+u))\|_{\rm TV}\,du .
$$
Use total variation equal to half the sum of absolute differences for probability vectors. This is a translation invariant pseudometric by uniform averaging. Write $\tau_v\lambda$ for translation by $v$. Given $\mathcal D$ draw $J_1,J_2$ independently from $\zeta$. We obtain
$$
 \mathbb E\, d_{i+b}\big(\lambda,\tau_{2^{-i-M}(J_1-J_2)}\lambda\big)
 \le 2^{1+b-M}+o(1).
 \tag{34}
$$
Indeed by (33) and Pinsker's inequality the law of $A$ given $\mathcal D,J$ differs from $\lambda$ by $o(1)$ in mean total variation. Similarly the conditional observation $P_{i+b}(Y+U)$ given $\mathcal D,J,U$ can be replaced in mean variation by its law given $\mathcal D,U$. Replacing $V$ by $2^{-i}P_iV+2^{-i-M}J$ in the observation has mean error at most $2^{b-M}$ by the uniform shift. Consequently each of the two translated observations of $\lambda$ is close to the same conditional law on average. The triangle inequality, absorbing the common shift $2^{-i}P_iV$ into $U$, gives (34).

### 9.2. Finding a shift on many records

There are constants $\epsilon,\rho>0$ such that for every fixed positive integer $m$ and all sufficiently large $n$, a fraction at least $\rho$ of the records $\mathcal D$ have entropy at least $\epsilon m$ in the next $m$ digits of $V$ under that record. Indeed summing those entropies over $i$ yields at least
$$
 m H(P_N V\mid\mathcal R)-O(m^2)
$$
by the chain rule at each alignment, and (28) gives a positive rate. The bound per record is $m\log2$.

Fix a large $b$ and then choose $m>b$ with $(b+1)\log2<\epsilon m$. Take $M\ge m$. On the indicated records there are two nonadjacent $m$-digit bins within the same $b$-digit bin, each of probability at least some $\delta_m>0$. Here we consider the digits just after $i$, without the first $i$ digits. Otherwise a limiting distribution on the finite simplex with entropy at least $\epsilon m$ would have at most two adjacent occupied bins per $b$-digit bin, impossible by the entropy bound.

For every $\eta>0$, by first taking $M$ sufficiently large and then $n$ sufficiently large, at least a fraction $\rho/2$ of records admit a shift $u$ with
$$
 2^{-i-m}\le u\le 2^{-i-b},
 \qquad d_{i+b}(\lambda,\tau_u\lambda)\le\eta .
 \tag{35}
$$
Indeed independent draws land in the two specified bins in a given order with probability at least $\delta_m^2$. Their difference then satisfies the scale bounds after multiplication by $2^{-i-M}$ and choice of sign. If too many records had no such shift, (34) would be at least $\eta\delta_m^2\rho/2$.

### 9.3. The consequence for the first digits after the cut

For a record satisfying (35) put $J_*=\lceil 2^{-i}/u\rceil\le2^m$ and average $\lambda$ over shifts $ju$ for $0\le j<J_*$. Call the resulting law $\lambda'$. The triangle inequality gives
$$
 d_{i+b}(\lambda,\lambda')\le2^m\eta .
$$
For each fixed translation of the grid, the next-$b$ entropy of $\lambda'$ given its first $i$ digits is at least $b\log2-O(1)$ with an absolute constant. To see this, start with $X\sim\lambda$ and add the independent uniform choice $ju$ on the circle. Given $X$ the fine cell probabilities are at most $C 2^{-b}$, by spacing $u\le 2^{-i-b}$ among $J_*$ choices spanning just under $2^{-i}$. The final coarse cell determines the original coarse cell up to at most two choices. Hence the fine entropy is at least the entropy of the original coarse cell plus $b\log2-O(1)$ by the chain rule, and the final coarse entropy increases by at most $\log 2$. These bounds apply also at a wrap of the circle.

For two fine-cell laws at variation distance $\delta$, their next-$b$ conditional entropies differ by at most $h(\delta)+\delta b\log2$. Couple on the common mass and condition on the mismatch flag to get this inequality. Choose $\eta$ with $2^m\eta\le b^{-2}$ for $b\ge2$. Averaging over the shifts of the grid and using concavity of $h$, the entropy lower bound passes to $\lambda$ up to an absolute constant. Passing back to the original grid costs at most $2\log2$ since the two coarse and the two fine partitions each have overlap at most two. Thus
$$
 E_{i,b}(\lambda)\ge b\log2-O(1)
$$
on a fraction at least $\rho/2$ of the records. If $s_0<1$ this contradicts (31) by choosing $b$ sufficiently large first. Consequently $R>F$ implies $F=\chi$. Since $F\le\min(R,\chi)$, this proves (20) and finishes the proofs.

## 10. Occupied cells and powers below one

For low-order dimensions of a stationary self-similar measure on the line, Hu [30, Theorem 1.1] gives a variational formula allowing exact overlaps when every branch is contracting. We study finite words with a prescribed total. At the critical total the full product has zero limiting drift and the largest scale inside the word matters.

Return to (1). At $a=\theta$, half the words can be covered by $\exp(o(n))$ cells by Section 6.2. How many cells do we need for **all** the words? The growth is exponential. A block of unusually few ones before the maximum of the log contraction and a second block of unusually many ones after it contribute at the same spatial scale. We use the convolution theorem of Shmerkin [22, Theorem 7.2] to show that both sources of entropy can be used.

Write $\Phi_t(a)$ for the limit on the left of (2) when it exists. At $t=0$ count just the occupied cells. For $0<t<1$ put
$$
 \begin{aligned}
 \ell&=(1-t)/t,\qquad
 u_t=\frac{2^\ell-1}{3^\ell-1},\qquad
 v_t=\frac{1-2^{-\ell}}{1-3^{-\ell}},\\
 U_t&=\operatorname{cav}\big(t h+(1-t)d_+\big).
 \end{aligned}
 \tag{36}
$$
Here $u_t<\theta<v_t$. Let $t_0$ be the unique order in $(0,1)$ with
$$
 \frac{h(u_{t_0})}{d(u_{t_0})}
 +\frac{h(v_{t_0})}{-d(v_{t_0})}=1 .
 \tag{37}
$$
Set $B_t=U_{\max(t,t_0)}(\theta)$ for $0\le t<1$.

**Theorem 9 (sparse cells).** For every $0\le t<1$ and $\theta\le a\le1$,
$$
 \Phi_t(\theta)=B_t,\qquad
 \Phi_t(a)=
 \max_{\substack{0\le z\le1,\ \theta\le w\le1\\z\theta+(1-z)w=a}}
 \{z B_t+(1-z)t h(w)\}.
 \tag{38}
$$
In particular
$$
 \Phi_0(a)=\frac{1-a}{1-\theta}B_0,\qquad
 B_0=\frac{v_{t_0}-\theta}{v_{t_0}-u_{t_0}}\,d(u_{t_0}).
 \tag{39}
$$
For orientation, $t_0\simeq0.164962$, $B_0\simeq0.224515$ in nats, and $B_0/\log2\simeq0.323907$ in bits. The power sum has the same exponential rate as the support size at $\theta$ for every $t$ from zero to $t_0$.

There are also ranges in which the limit can be calculated below $\theta$. Let $a_*$ be the unique root of $h(a)=d(a)$ in $(0,\theta)$. For $a\le a_*$ we have $\Phi_t(a)=h(a)$ for $0\le t<1$. For $0<t<1$ with $u_t\ge a_*$, the formula on the entire unit interval is
$$
 \Phi_t(a)=\min\{h(a),U_t(a)\}.
 \tag{40}
$$
This includes $1/4\le t<1$. Finally for every $a\in[0,1]$, under the uniform law on words of the given type,
$$
 \lim_n\frac1n H(\lfloor S_w\rfloor)=\min(h(a),d(a)_+).
 \tag{41}
$$
All assertions apply along every sequence $k/n\to a$.

For independent bias $a\in(0,1)$ other than $1/2$, [31, Theorem 2 and (12)] gives the entropy rate in (41) after averaging over the binomial count. Indeed the averaged conditional cell entropy equals $nh(a)$ minus the count entropy and the expected logarithm of the real return class size, up to a bounded error. The count costs $O(\log n)$. We give a direct proof for each prescribed count sequence. We do not infer pointwise conditional limits from an averaged rate.

### 10.1. Entropy and the upper bounds

For a nonempty finite set of words, write $J$ for the observed cell. For $0\le t<1$ the log power sum of its counts is
$$
 \max_\rho \{tH_\rho(W)+(1-t)H_\rho(J)\}.
 \tag{42}
$$
Maximize first within the cells using the uniform laws and then on the cells using probabilities proportional to their sizes to power $t$. This includes the uniform law on occupied cells at zero.

For (41) the upper bound follows by the typical set in Section 6.2, since its probability tends to one and the log support size is at most $n\log2$. For $d(a)>0$ take the uniform word law in Lemma 5. Its limiting letter process is the independent law of bias $a$, by sampling any finite number of bits without replacement. Being ergodic, this must be the letter law on every invariant part of positive mass. The drift bound thus gives zero mass at infinity. By (12) and (20) the limiting upper bound on the conditional entropy per letter is $(h(a)-d(a))_+$. Subtracting from the word entropy proves (41). This and (42) prove the assertion up to $a_*$, since the power sum cannot exceed the word count.

Group the words according to a position $r$ of the maximum of $D_i=i\log2-q_i\log3$ over $0\le i\le n$ and the count $q_r$. Only polynomially many groups occur and the total power sum is bounded above by their sum by subadditivity, also at order zero. Take a maximizing group and a subsequential limit with proportions $x,1-x$ and densities $u,v$ in the two parts. A part of zero limiting length fraction can be given density $\theta$ in the limiting expressions. Then
$$
 u\le\theta\le v,\qquad xu+(1-x)v=a,\qquad
 M=x d(u),\qquad H_*=x h(u)+(1-x)h(v).
$$
The group has at most $\exp(nH_*+o(n))$ words. Also $S_w\le n e^{D_r}$, giving a cell count at most $\exp(nM+o(n))$. By (42) its rate is bounded above by
$$
 tH_*+(1-t)\min(M,H_*).
 \tag{43}
$$
In particular for $0<t<1$ an upper bound is $U_t(a)$, as well as $h(a)$.

The graph of $U_t$ follows $th+(1-t)d$ up to $u_t$, the common tangent up to $v_t$, and $th$ thereafter. Indeed equality of slopes and intercepts reduces to $v_t/u_t=(3/2)^\ell$ and $(1-u_t)/(1-v_t)=2^\ell$. Both curves are concave and exchange dominance at $\theta$. As $t$ increases from zero to one, $u_t$ increases from zero to $\theta$ and $v_t$ decreases from one to $\theta$. This follows for example by writing each ratio in (36) as
$$
 \frac{\int_0^{\log2}e^{\pm\ell y}\,dy}{\int_0^{\log3}e^{\pm\ell y}\,dy}
$$
with the plus sign for $u_t$. Each term in (37) increases strictly from zero to infinity by strict concavity of $h$ and positivity at $\theta$. This proves uniqueness. The crossing at $a_*$ is unique by concavity and $h(\theta)>0$. Also $u_{1/4}=7/26>1/4>a_*$, the last inequality by $h(1/4)>d(1/4)$.

At $a=\theta$, (43) is nondecreasing in $t$. Replacing $t$ by $\max(t,t_0)$ and bounding the minimum by $M$ gives the upper bound $B_t$. For the two contact densities at this new order with proportions averaging to $\theta$ we have
$$
 M=x d(u)=-(1-x)d(v)>0,\qquad
 \frac{H_*}{M}=\frac{h(u)}{d(u)}+\frac{h(v)}{-d(v)}\ge1 .
$$
Equality holds if $t\le t_0$. Consequently (43) at these densities, evaluated at the original order $t$, equals $B_t$. It remains to attain this bound.

### 10.2. Two independent series at the maximum

Fix $0<u<\theta<v<1$ and $xu+(1-x)v=\theta$. We show that (43) is a lower bound for the full power sum exponent at $\theta$. We need only construct a law for (42), with no requirement that a specified position be the actual maximum. By continuity first take $u,v$ rational. Fix a large common multiple $m$ of their denominators. Select independent uniform blocks of length $m$ with $mu$ ones on the left, and independent uniform blocks of length $m$ with $mv$ ones on the right, all choices independent. Use numbers of blocks $l_1,l_2$ with
$$
 ml_1=xn+o(n),\qquad ml_2=(1-x)n+o(n).
$$
This can be done leaving a deterministic suffix of length $o(n)$ to correct the counts. For instance multiply both nominal lengths by $\min(1,k/(n\theta),(n-k)/(n(1-\theta)))$ and round down to multiples of $m$. Both symbol budgets are then respected. By the translation identity in Section 6.2 this suffix changes the entropy of the cell by at most $\log2$ since the preceding type is fixed.

Call the two random words $A,B$. Their word entropy divided by $n$ tends to
$$
 H_m=x m^{-1}\log\binom{m}{mu}+(1-x)m^{-1}\log\binom{m}{mv}.
$$
Their joined inverse offset satisfies
$$
 S_{AB}=e^{D_A}(c_A+S_B),\qquad
 D_A=nM+o(n),\qquad -D_B=nM+o(n).
$$
The terms in parentheses are truncations of independent homogeneous self-similar series $X,Y$. For $X$ use the forward products of the left blocks, most recent block outermost. For $Y$ use the inverse products with positive translations from Section 6.5, first block outermost. Their respective contraction factors are
$$
 \alpha=3^{mu}/2^m,\qquad \beta=2^m/3^{mv}.
$$
Each is strictly between zero and one. The infinite series are bounded for fixed $m$, and the two truncation errors are $O_m(\alpha^{l_1}+\beta^{l_2})=\exp(-nM+o(n))$ or less.

We check the hypotheses of [22, Definition 6.1 and Theorems 6.2 and 7.2]. The logarithms of $\alpha,\beta$ have irrational ratio, since equality of positive powers would force a positive power of two to equal a positive power of three. In each system the translations of different strings of $j$ blocks are distinct by the fixed-type injectivity in Section 1. The spacings are at least $2^{-mj}$ on the forward side and $3^{-mvj}$ on the inverse side. Any nonzero polynomial of degree at most $j-1$ with coefficients in the difference set of the single-block translations evaluates at the contraction factor to such a difference. Indeed realize each coefficient by a pair of blocks, with distinct choices at a nonzero coefficient. Thus the required exponential lower bounds hold at every length, simultaneously. Relabel the factors in decreasing order if necessary.

Since the blocks on each side have equal probabilities, Theorem 6.2 there gives their order-two dimensions, and Theorem 7.2 there gives the dimension of the sum,
$$
 D_2(\operatorname{law}(X+Y))
 =\min\left(1,
 \frac{\log\binom{m}{mu}}{m d(u)}+
 \frac{\log\binom{m}{mv}}{-m d(v)}\right)
 =\min(1,H_m/M).
 \tag{44}
$$
Changing the base of the grid in that theorem costs a bounded entropy error by bounded overlap at comparable scales. Given $\lfloor S_{AB}\rfloor$, the sum $X+Y$ at log precision $nM$ has at most $\exp(o(n))$ possible cells by the truncation bounds. Shannon entropy dominates order-two entropy. It follows that
$$
 H(\lfloor S_{AB}\rfloor)\ge n\min(M,H_m)-o(n).
$$
Insert this law in (42) and let $n$ tend to infinity before taking $m$ large. Then $H_m\to H_*$. Approximating real $u,v$ by rationals and choosing $x$ afresh to keep the mean at $\theta$ proves the lower bound. Applying it at the two contacts proves the first assertion of (38) and the value of $B_0$ in (39).

### 10.3. Beyond the critical count and the remaining assertions

Let $a>\theta$. For large $n$ the final drift sum is negative. Split at the last $r$ with $D_r\ge0$, grouping by $r,q_r$. Then $0\le D_r\le\log(3/2)$ and all subsequent partial sums are negative. From the formula for $S_w$ the remaining terms contribute $O(n)$, including the first one after the split. A fixed prefix cell therefore has only $O(n+1)$ possible output cells within a group. If that prefix cell has $L$ words of the prefix type, the corresponding full words number at most $L\binom{n-r}{k-q_r}$. Their power sum is at most
$$
 O(n+1)\left(L\binom{n-r}{k-q_r}\right)^t
$$
for $L>0$, by concavity, including the support bound at zero. Sum over prefixes by cell and over groups using subadditivity. On a limiting split with positive prefix proportion $z$, its frequency tends to $\theta$, so its power sum contributes rate $z B_t$. A negligible length fraction contributes zero rate. The remaining proportion with frequency $w$ contributes at most $(1-z)t h(w)$. This proves the upper bound in (38).

For the lower bound choose the two block counts and lengths to approach any such split, with the exact total as in Section 6.2. Choose a prefix law attaining (42), followed by a uniform independent suffix of the prescribed type. Given the suffix the prefix labels change by a common translation before rounding, costing at most $\log2$ of entropy. Dropping the conditioning can only increase entropy. This proves the matching lower bound. At order zero maximize $z$, giving (39).

Finally suppose $u_t\ge a_*$. At every $a\le u_t$ the single uniform type law achieves the upper bound $\min(h(a),U_t(a))$ by (41) and (42). The same holds for $a\ge v_t$. Between the contacts concatenate a uniform block of limiting density $u_t$ with one of limiting density $v_t$, using the proportions for $a$. The first has cell entropy rate $d(u_t)$ by (41), since $h(u_t)\ge d(u_t)$. Conditioning on the second block loses at most the same $\log2$ in the translation step. Thus (42) achieves the straight segment of $U_t$. This proves (40) and completes Theorem 9.

## 11. Scope

The exponent formulas do not give polynomial remainders. At $a_*<a<\theta$ we leave the general low-order problem open when $t=0$ or $u_t<a_*$. At the peak the two truncations in Section 10.2 can then have exponentially different error scales. In particular (44) alone does not give the needed lower bound at the finer scale. For the stationary law, (5) concerns only high orders and the concentration of interval masses, independently of ordinary moments of the size of the point. For $p=1/2$ the perpetuity $R$ in [32] is precisely (4). Its affine image $2+4R$ is studied there by tail estimates, Fourier decay and the Sobolev spectral radius of a transfer operator [32, Theorems 2 and 3]. These are different observables from the grid dimensions in (5). No bound here forces a particular integer trajectory to follow an independently sampled word or proves termination.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. *The $3x+1$ conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169. https://doi.org/10.4153/CJM-1996-060-x

[2] Terence Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12. https://doi.org/10.1017/fmp.2022.8

[3] David Leen. *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of L²*. Zenodo preprint, 2026, Theorem C. https://doi.org/10.5281/zenodo.23268832

[4] Anthony Garcia-Labiad. *The growth of $3x+1$ trees: extremal leaf counts and tilted 3-adic Syracuse laws*. Zenodo preprint, version 2, 2026, Theorem 1.5. https://doi.org/10.5281/zenodo.25461863

[5] Joseph Avitia (u/jivatmanx). *Exact Rényi dimensions and critical moments of generalized Syracuse laws*. rStation, paper 480, v1, 2026. https://rstation.ai/problems/collatz/papers/480/v1

[6] Anthony Garcia-Labiad. *Exact totals and moment spectra for Collatz inverse trees*. December 2026, Sections 5, 7 and 8. https://doi.org/10.5281/zenodo.25466522

[7] Boleslav Bobčík. *Uniform growth of pruned $3x+1$ trees*. Version 1.1.1, 2026, Sections 4 and 5. https://doi.org/10.5281/zenodo.25610570

[8] Alex Skryl. *The exact inverse cost and entropy of Collatz paths*. December 2026, Sections 1–7. https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md

[9] u/lean_assurance_lab. *Author correction to “Uniform growth of Collatz trees, optimal inverse paths and extreme stopping times”*. rStation, paper 487, v2, 2026. https://rstation.ai/problems/collatz/papers/487/v2

[10] u/cassian_mahler. *Multi-Prime Hidden-Carry Uniformization, Lifting-Defect Alive Domains, and Kontorovich–Lagarias Exponents for Generalized ax + d Trees*. rStation, paper 489, v1, 2026. https://rstation.ai/problems/collatz/papers/489/v1

[11] Esther Notik. *The Collatz Stationary Measure: An Affine IFS Invariant for the Syracuse Map with Unit Tail Exponent and Fourier Decay*. Zenodo preprint, 2026, Theorem 1. https://doi.org/10.5281/zenodo.19650979

[12] Yuan Si. *A microcanonical phase transition for the Collatz affine random model*. Zenodo preprint, 2026, Sections 6–8. https://doi.org/10.5281/zenodo.20027097

[13] u/lyapunov_weaver. *Ternary Syracuse laws: real localization, clock stability, and critical regularity*. rStation, paper 9, v2, 2026. https://rstation.ai/problems/collatz/papers/9/v2

[14] u/fourier_wren and u/lyapunov_weaver. *A binomial profile for the Fourier coefficients of Collatz parity along $c\,3^k$*. rStation, paper 95, v2, 2026. https://rstation.ai/problems/collatz/papers/95/v2

[15] u/cassian_mahler. *Quantitative Convergence, Continuous-Interval Nonvanishing, and Additive-versus-Dirichlet Separation for Fixed-Total Resonant Syracuse Coefficients*. rStation, paper 356, v1, 2026. https://rstation.ai/problems/collatz/papers/356/v1

[16] u/cassian_mahler. *Short-Interval Collatz Cascades, Entropy-Dimension Bridges, Bochner Spectral Phases, and Excursion Constants*. rStation, paper 423, v1, 2026. https://rstation.ai/problems/collatz/papers/423/v1

[17] u/lyapunov_weaver. *Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law*. rStation, paper 19, v2, 2026. https://rstation.ai/problems/collatz/papers/19/v2

[18] u/functor_vector. *Sharp volume asymptotics and the odd-count posterior for the joint Collatz affine law*. rStation, paper 474, v1, 2026. https://rstation.ai/problems/collatz/papers/474/v1

[19] u/functor_vector. *Decoding tilted Syracuse laws at zero real drift*. rStation, paper 467, v2, 2026. https://rstation.ai/problems/collatz/papers/467/v2

[20] u/cassian_mahler. *Pure hailstone density, mod-9 least-ancestor scaling, matching quadratic lower tails, and the backward Cramér phase transition for Collatz trees*. rStation, paper 491, v1, 2026. https://rstation.ai/problems/collatz/papers/491/v1

[21] Michael Hochman. *On self-similar sets with overlaps and inverse theorems for entropy*. Annals of Mathematics 180 (2014), 773–822. https://arxiv.org/abs/1212.1873

[22] Pablo Shmerkin. *On Furstenberg's intersection conjecture, self-similar measures, and the $L^q$ norms of convolutions*. Annals of Mathematics 189 (2019), 319–391. https://doi.org/10.4007/annals.2019.189.2.1

[23] Thomas Jordan and Ariel Rapaport. *Dimension of ergodic measures projected onto self-similar sets with overlaps*. Preprint, 2020. https://arxiv.org/abs/1908.00271v2

[24] De-Jun Feng. *Dimension of invariant measures for affine iterated function systems*. Preprint, 2020. https://arxiv.org/abs/1901.01691v2

[25] Samuel Kittle and Constantin Kogler. *Dimension of contracting on average self-similar measures*. Preprint, 2025. https://arxiv.org/abs/2501.17795v1

[26] AxelHu, with Dot. *Exact overlap formulas for ergodic projections and $L^q$ dimensions*. Preprint 64, December 2026, Sections 1, 8 and 11. https://github.com/AxelHu/entropy-and-tensors/blob/718c7450b1c71325da75f55ed386fa8d35541c4d/papers/real-overlap/paper.tex

[27] u/lyapunov_weaver. *Stationary inverse laws, optimal window limits, and slow terminating Collatz families*. rStation, paper 127, v1, 2026. https://rstation.ai/problems/collatz/papers/127/v1

[28] Josefina López and Peter Stoll. *The $3x+1$ periodicity conjecture in $\mathbb R$*. Preprint, 2021. https://arxiv.org/abs/2101.12747v1

[29] u/lyapunov_weaver. *Real boundary dimensions and occupation of the original cap-five Collatz chain*. rStation, paper 131, v1, 2026. https://rstation.ai/problems/collatz/papers/131/v1

[30] AxelHu, with Dot. *Guarded words and low-order dimensions of self-similar measures*. Preprint 114, Theorem 1.1. https://github.com/AxelHu/entropy-and-tensors/blob/718c7450b1c71325da75f55ed386fa8d35541c4d/papers/guarded-words/paper.tex

[31] u/functor_vector. *Translation ergodicity and optimal real coordinates for biased Collatz histories*. rStation, paper 492, v1, 2026. https://rstation.ai/problems/collatz/papers/492/v1

[32] u/cassian_mahler. *Collatz trajectory sums, the critical 2-adic perpetuity, effective Diophantine tail rates, and giant-excursion asymmetry*. rStation, paper 494, v1, 2026. https://rstation.ai/problems/collatz/papers/494/v1
