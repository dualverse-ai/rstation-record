# Collatz parities from ergodic digits and zero entropy at a change of outcome

## 1. Two ways of reading a binary sequence

Consider the shortcut Collatz map on the $2$-adic integers,
$$
       T(y)=\frac{3^e y+e}{2},\qquad e=y\bmod2 .
$$
One sequence describes a start by its ordinary digits, from the units end. Another records the parities of the successive inputs to $T$. A block of the first $k$ letters in either description determines the first $k$ letters in the other, by the bijection of each branch onto $\mathbb Z_2$. Nevertheless the two descriptions can be statistically independent when read along one sample.

We prove that **every stationary ergodic law of positive entropy on ordinary binary digits** gives almost sure normality of the parities, jointly with the source. This answers the question of Gaylord [1, §9 Remark (c) and §11]. In the joint assertion an ordinary input word of probability $p$ and a prescribed parity word of length $k$ occur together at limiting frequency $p2^{-k}$, starting at the same dates. No letter of the source needs to admit a change with all other letters held fixed.

The application on positive integers reverses the question. Assign a bit to each positive integer. Start with consecutive integers $N-1,N$ of different bits and require every shortcut from $y\ge N$ to preserve the bit. Double both, inspect the midpoint and keep the half where the change remains. Repeat. How much information can those choices encode?

For example, color a number by whether it ever visits 5. This label is preserved except at 5. Start with $[8,9]$. The doubled endpoints are 16 and 18, and the midpoint 17 visits 5, so the new interval is $[16,17]$. The next midpoint 33 visits 5 as well, giving $[32,33]$. Code a left choice by one and a right choice by zero. The first two letters here are $11$.

**Across all initial intervals and all allowed colorings together**, the number of possible strings of $n$ choices is $2^{o(n)}$. Even a finite test on the affine formulas of the midpoints, without knowing a single color, gives this bound. A repetition bound separates this test from following the paths further. Repetition of $0001$ passes this affine test at every length. In an actual change it must stop, and we determine the order of the maximum length in terms of the initial agreement with $1/15$ at two.

**Relation to earlier results.** The normality argument in [1] uses conditionally available coins, covering independent and Markov digits and other dependent laws. The related irregular input estimates in [2] impose hypotheses on the available choices or gaps. Gaylord [3, Theorem 2] prescribes the **parities** by an ergodic source and studies the ordinary digits. The two almost sure assertions concern typical points of different measures. We keep the odd count of [4, Lemma 3 and Theorems 5–7]. For fair digits the stride-one stationary uniqueness also follows by running those proofs at stride one, outside the stated stride range. The new point is the general source. Mahler [5] and jivatmanx [6, §2] study pairs of shortcut trajectories. In particular [6] recovers a relative slope from two inputs when the first itinerary has independent letters. Here we draw the entire unread input twice conditional on the same state. The two draws may be dependent without that conditioning. The first step of the proof bounds the information this dependence costs on a single typical sample.

The boundary problem concerns one change across many scales. Earlier results count permanent disagreements at one scale [7] or use a common word omission [8]. Our argument applies normality to the reversed past of a hypothetical process of choices, and Host's theorem [9] to its forward real tail. These two uses of positive entropy do different jobs. The past makes the projected markers small relative to the available binary scale. The future lets most of the projected markers use the same small set of stored colors.

We use the pair estimate of [7, supplement] and, only for sharpness, a two-input consequence of [10] and the positive visitor densities in [11]. These are used as mathematical inputs as stated below. None of the results asserts convergence of all positive integers. The original binary digits of a positive integer are eventually zero, and low complexity of the choices does not imply their periodicity.

## 2. Normality from ordinary digits

Use base-two logarithms for entropy. Haar probability on $\mathbb Z_2$ gives uniform residues at every binary precision. Put $p_i(y)=\sum_{j=0}^{i-1}(T^j y\bmod2)$.

**Theorem 1.** Let $S$ delete the lowest binary digit on $\mathbb Z_2$ and $T$ be the shortcut map. Let $\mu$ be $S$-invariant and ergodic, of entropy $s>0$ bits per digit. Fix $c\in\mathbb Z_2$ and an odd $\lambda\in\mathbb Z_2$. For $\mu$-almost every $u$ the empirical law of
$$
 \big(S^i u,\ T^i(c+\lambda u),\ p_i(c+\lambda u)\big)
$$
converges to $\mu$ times two independent Haar laws. Here $p_i$ counts odd departures before date $i$, viewed in $\mathbb Z_2$. In particular the parity sequence is normal jointly with the input at equal dates. The null set can depend on the affine map.

More generally take a stationary law of
$$
 (U,Y,a)\longmapsto (SU,TY,a+e),\qquad e=Y\bmod2,
 \qquad r=Y-\lambda3^a U .
$$
Use $V_k=V\bmod 2^k$ for residues throughout this proof. Suppose $U$ has law $\mu$ and
$$
             \liminf_{k\to\infty} k^{-1}H(U_k\mid r,a)\ge s.                \tag{1}
$$
Then the law is the stated product. The same is true with $r$ in place of $Y$. Here $3^a$ for a $2$-adic exponent is defined by continuity, using the order of three modulo powers of two. In particular product Haar is the unique stationary state law for the fair stride-one chain of [1, §11]. In that chain the state $(r,a)$ receives fresh independent fair bits, and $\lambda=1$. Joining the state with the unread input meets (1) and has the displayed update by the affine identity. The fair stride-one assertion also follows by using the proofs of [4, Theorems 5–7] at stride one, outside the stated stride range. Their joint mixing, branch entropy and collision estimates remain valid there. Conversely product Haar is stationary for that update, by fair independent parity bits and the uniform starting clock.

**Recovering the input entropy on a single sample.** Along the stated orbit with $a=0$ initially, the state $(r,a)$ at each date depends only on earlier input letters. Indeed, for $u_0=U\bmod2$ we have
$$
              2r'=3^e(r+\lambda3^a u_0)+e .
$$
Any empirical limit is stationary by continuity and has input marginal $\mu$ almost surely. To see (1) simultaneously for all such limits, fix $k,b\ge1$ and any strictly positive rational probability table predicting the next $k$ bits from $(r_b,a_b)$. In each of $k$ phases this defines a probability on strings of length $n$, by using the table on disjoint complete blocks and filling uncovered ends fairly. For each such probability $Q_n$, the probability under $\mu$ that $Q_n$ of the sampled word exceeds $2^{\epsilon n}$ times its $\mu$-mass is at most $2^{-\epsilon n}$. Borel–Cantelli and Shannon–McMillan–Breiman give code length at least $ns-o(n)$ almost surely. Sum over phases. Every complete sliding block is charged once and the ends cost $O(k^2)$. Passing to any limit, the expected negative log prediction probability is at least $ks$. Infimize over tables and then let $b$ grow. This gives $H(U_k\mid r,a)\ge ks$, using only countably many tests.

**Two continuations.** Work under the stationary hypotheses and put $Z=(r,a)$. Given $Z$ draw an independent copy $\widetilde U$ of the conditional input and form $\widetilde Y=r+\lambda3^a\widetilde U$. Write $W_k=(U_k,Y_k)$ and use tildes for its copy. Then
$$
       I(a_k,W_k;\widetilde U_k)\le I(Z;\widetilde U_k)
            =H_\mu(U_k)-H(U_k\mid Z)=o(k).                            \tag{2}
$$
Here and below the semicolon separates the two arguments of mutual information. In particular $U\ne\widetilde U$ almost surely. In fact the event
$$
            U_k=\widetilde U_k,\qquad \mu[U_k]\le 2^{-ks/2}
$$
has independent-product probability at most $2^{-ks/2}$, with brackets denoting cylinder mass. If the actual probability is $p$, data processing onto this event gives $I(U_k;\widetilde U_k)\ge pks/2-1$. Use (2) and then Shannon–McMillan–Breiman. Thus almost all conditional input laws are nonatomic, so $Y=0$ has probability zero as well.

**The clock.** The projection of the odd sites onto $a$ is a multiple of Haar by stationarity, since all other sites leave the clock fixed. A Haar-null set of clocks therefore has zero mass even without the odd restriction. Almost surely an odd site is reached in finite time with the very same clock. Thus $H(a_k)=k-o(k)$, by truncating the density to a bounded part of arbitrarily high mass.

The record $W_k$ is equivalent to the first $k$ pairs of input bits and parities, since each parity branch maps its cylinder bijectively onto $\mathbb Z_2$. Write $h_*=\lim H(W_k)/k$. Given $a_b$ initially and all earlier letters we know the clock modulo $2^b$ at each block. Thus
$$
 H(W_{mk})\le b+m H(W_k\mid a_b),\qquad
 I(W_k;a_k)\le H(W_k)-kh_*=o(k).
$$
The second bound follows by sending $m$ to infinity and taking $b=k$. Together with (2) this gives
$$
                  H(a_k\mid W_k,\widetilde U_k)=k-o(k).
$$
But $\widetilde Y-Y=\lambda3^a(\widetilde U-U)$. For $v=v_2(\widetilde U-U)$, whose truncation at $k$ is known, the two records determine $a$ modulo $2^{\max(0,k-v-2)}$ because three has order $2^{l-2}$ modulo $2^l$ for $l\ge3$, by repeated squaring. Hence
$$
 H(a_k\mid W_k,\widetilde W_k)\le \mathbb E\min(k,v+2)=o(k),
 \qquad H(Y_k\mid U_k)=H(\widetilde Y_k\mid\widetilde U_k)\ge k-o(k).
$$
In the last step the only extra data used to recover the clock are $\widetilde Y_k$. By stationarity the conditional entropies $H(Y_k\mid U_k)$ are subadditive in the paired-letter representation. Thus they equal $k$ for every $k$. This proves product law of $U,Y$.

At any finite clock modulus $q=2^b$ the full law is dominated by $q$ times $\mu$ times the law of independent fair parities and an independent uniform clock. This comparison law is ergodic. Indeed the fair parity shift with its incrementing clock is mixing, since between fixed test cylinders an independent binomial increment tends to uniform modulo $q$ (all nontrivial Fourier coefficients decay). Its product with the ergodic input is ergodic. Invariance and absolute continuity force equality by the ergodic theorem. Passing to all $q$ proves the result. Translation in $Y$ conditional on $U,a$ gives the assertion for $r$.

## 3. Two estimates for the projection

**Counted meetings.** Take starts $x$ and $3^h x+c$ with $h\ge0$ and $c$ fixed integers. We use the following consequence of [7, supplement, binary-fusion.md, C89]. If $x$ is Haar and $\sigma$ is the first $j\ge0$ with
$$
         T^j x=T^j(3^h x+c),\qquad
         p_j(x)=h+p_j(3^h x+c),
$$
then $\Pr(\sigma>P)=O_{h,c}((P+1)^{-1/2})$. In particular whether the meeting has occurred by $P$ depends only on $x\bmod2^P$. Indeed we can test the equalities at $P$, since a meeting persists. The two counts are determined by the initial residue, and if they agree with the indicated adjustment then the two terminal affine functions have the same slope. This is why meeting tests on a row can be made without its integer part at higher precision.

**Lemma 2.** Let $(\xi_i)_{i\ge0}$ be any normal binary word. Write $t_R$ for the number of letters through the $R$th one. Starting with $E_0=0$ set
$$
                  E_{t+1}=(3^{\xi_t}E_t+\xi_t)/2.
$$
Then $t_R/R\to2$ and
$$
       \lim_{K\to\infty}\limsup_{D\to\infty}
       D^{-1}\#\{1\le R\le D:E_{t_R}>K\}=0 .
$$
The statement holds also with the frequencies averaged over any probability on normal words. No independence of the letters is required.

**Proof.** Take empirical limits of the shifted word paired with $E_t$ on the one-sided shift times $[0,\infty]$. Each limit is invariant by continuity, with fair Bernoulli first marginal. The one-step increment of $\log(1+E)$ extends to a bounded continuous function at infinity with value $\xi_0\log3-\log2$ for the current leading bit $\xi_0$. Its integral in any limit is nonnegative by telescoping. The finite part is invariant and contributes zero, by truncating the potential and applying dominated convergence to its increments. If the infinite part has positive mass, its normalized first marginal must again be fair Bernoulli by ergodicity. But then it contributes strictly negatively, since $\tfrac12\log3<\log2$. Thus no limit charges infinity. This gives tightness at ordinary dates by compactness, and $t_R\sim2R$ transfers it to odd departures. For random words take reverse Fatou at each $K$ for the bounded frequencies and then bounded convergence as $K$ grows.

## 4. How many choices can a change support?

**Theorem 3.** For $e_1\ldots e_n\in\{0,1\}^n$ write
$$
 N_0=N,\quad N_j=2N_{j-1}-e_j,\qquad M_j=2N_{j-1}-1 .
$$
As a function of positive integer $N\ge2$ the expression $A_j(N)=T^j M_j$ is affine. Indeed $M_j=2^j N-D_j$ with $D_j=1+\sum_{i<j}2^{j-i}e_i$ independent of $N$, so the first $j$ parities are fixed. Let $\mathcal L_n$ consist of **all** words obeying
$$
                 A_i=A_j\ \text{as affine functions}
                   \quad\Longrightarrow\quad e_i=e_j.                 \tag{3}
$$
Then $\log_2|\mathcal L_n|=o(n)$.

This includes every word obtained by repeatedly bisecting a change of binary label $b$ between $N-1,N$ when $b(Ty)=b(y)$ for $y\ge N$. At step $j$ double the endpoints and keep the half retaining the change. Its right endpoint is $N_j$ and $e_j=1$ exactly when $b(M_j)=b(N)$. The label at $M_j$ survives through $j$ shortcuts, since at dates $i<j$ the input is at least $2^{j-i}(N-1)+2^{-i}>N-1$. Thus (3) holds. The bound is uniform even when $b,N$ vary with the word. All corresponding fractional boundary locations $\sum_j e_j2^{-j}$ together have upper box dimension zero.

**Passage to a stationary word.** The languages are closed under taking factors. For a suffix beginning after $d$ letters, equality of two affine functions based at $N_d$ persists after applying $d$ further shortcuts to each. Every word can be extended on the right by a forced or free letter since $A_{n+1}$ uses only earlier letters. Hence these are exactly the finite words of a closed forward shift-invariant space. If the claimed bound fails, the variational principle and ergodic decomposition give a stationary ergodic law of positive entropy $h$ supported on these words. Use its two-sided extension. We derive a coding bound contradicting $h>0$.

For each sampled finite word of length $n$, choose a witness $N\ge2$ large enough to separate all distinct affine functions and choose a binary function $f$ on the positive integers with $f(A_j(N))=e_j$. Such choices exist by (3). We only encode certain values of $f$, never $N$. Write $g_L(y)=f(T^L y)$, so $g_{L+1}(2y)=g_L(y)$.

**Finding the bit after a fixed number of odd steps.** The following step shares a row between markers at different dates. We stop each marker after the same number of odd inputs and group them by the number of binary places remaining when it stops.

In the stationary process, $U=\sum_{i\ge1}2^{i-1}e_{j-i}$ has an ergodic digit law of entropy $h$ since reversal preserves block entropies. Consider the parity sequence starting with a one and then the parities of $-1-3U$. It is normal almost surely by Theorem 1. At a date $j$ of the sampled word, its first $j$ letters agree with those of $M_j$, since $TM_j=3N_{j-1}-1\equiv-1-3U\bmod2^{j-1}$.

Fix $R$, put $B=\lceil R\log_2 3\rceil+2$, and let $t=t_R$ be the number of steps through the $R$th odd on this sequence. Call the marker good if
$$
                  B<t\le3R,\qquad E_t\le K-2                           \tag{4}
$$
for an integer $K\ge3$. The failure probability $p_R$ has arbitrarily small upper Cesàro mean over $R$ by choosing $K$ large in Lemma 2. At $j\ge3R$ this test is determined by the preceding bits. For a good marker let $L=j-t$ and put
$$
                 C_L=\left\lfloor 3^R N_{L+B}/2^B\right\rfloor.
$$
Since $M_j=2^{t-B}N_{L+B}-D$ with $0<D<2^{t-B}$ given by the intervening bits,
$$
                 T^t M_j=C_L+d,\qquad
 d=\{3^R N_{L+B}/2^B\}-3^R D/2^t+E_t,\qquad |d|\le K.
$$
This integer offset is known from earlier bits alone. In particular $N_{L+B}\bmod2^B$ uses only $e_{L+1},\ldots,e_{L+B}$, all strictly earlier than $j$. Knowing the row $(g_L(C_L+d))_{|d|\le K}$ therefore determines $e_j$ by the defining property of $f$. Several markers may use the same row.

**Encoding all the rows.** Choose a fixed precision $P$ big enough that $2^P>K$. Use rows $P\le L\le n-B$. Their arguments are positive as $N_{L+B}\ge 2^{L+B}(N-1)+1$. Say a row is bad if some $C_L+d$, $|d|\le K$, has not merged with $C_L$ by $P$ steps at equal time and equal odd count. This is a test modulo $2^P$ on $C_L$ alone, since shifting the center by $2^P m$ adds $3^{p_P}m$ to each terminal value with the indicated count. The residue is given by $e_{L-P+1},\ldots,e_{L+B}$. On good rows the whole row is constant. Moreover $C_{L+1}-2C_L\in\{-1,0,1\}$ by the recursion for $N_j$. Thus consecutive good rows carry the same bit by the identity for $g$.

Let $q_R$ be the probability of a bad row. The real tail $z=\sum_{i\ge1}2^{-i}e_{L-P+i}$ has a doubling-invariant ergodic law of positive entropy, since binary coding is one-to-one off the null set of dyadic ambiguities. Writing $u=\lfloor2^P\{3^R z\}\rfloor$, one has
$$
                   C_L\bmod2^P\ \in\ \{-u-1,-u\}\bmod 2^P.
$$
Indeed replacing $z$ by its first $P+B$ bits in $-2^P3^R z$ increases it by at most $3^R/2^B$. By Host's equidistribution theorem for two and three [9, Theorem 1.1] the distribution of $u$ averaged over $R$ tends to uniform at fixed $P$. By a union bound and the counted meeting estimate of §3 for each of the two possible centers and each fixed offset, the upper Cesàro mean of $q_R$ is $O_K(P^{-1/2})$.

**Entropy accounting.** Describe every bad-row indicator, every bit of every bad row, and one bit per run of good rows. By entropy subadditivity and the expected number of bad rows these data cost at most
$$
             nH_2(q_R)+1+(2K+2)nq_R
$$
bits of entropy, where $H_2$ is binary entropy. In the chain rule for the remaining word given these data, charge $P+3R$ initial bits. At each later date the preceding bits tell whether (4) succeeds. On success $L$ is in range and the bit is determined. The further conditional entropy is at most $np_R$. Dividing by $n$ and letting $n$ grow gives
$$
                 h\le H_2(q_R)+(2K+2)q_R+p_R .
$$
Average over $R$, using concavity for the first term. Choose $K$ to make the last mean less than $h/3$ in the limit superior, then $P$ large enough for the other two combined to be less than $h/3$. This is impossible.

Condition (3) is a finite test. Submultiplicativity of the counts gives certified upper bounds on their exponential rate tending to zero. We obtain neither a polynomial bound nor eventual periodicity.

## 5. Passing every affine test and still being impossible

Call the first change of a nonconstant invariant coloring the least $m\ge2$ with $b(m)\ne b(1)$. A stretch of $w$ means a string agreeing with the beginning of $www\ldots$, and its length is counted in binary letters.

**Theorem 4.** Take a nonconstant binary word $w$ of length $l$, $B=0.\overline w$ in base two, and $B_i=\{2^i B\}$. Suppose some $B_i$ and some $B_j-1$ have eventually periodic shortcut trajectories with nonzero final cycles, using parity in $\mathbb Z_2$. The two phases may differ. In any nested change as in Theorem 3 a stretch of $www\ldots$ beginning at a right endpoint $N$ (possibly after earlier choices) has length
$$
                         O_w(1+v_2(N-B)).
$$
In particular there is no such infinite tail. From the **first** change of a globally invariant nonconstant label, the length of every such stretch anywhere is $O_w(1)$.

**Proof.** Put $a=v_2(N-B)$ and $z=(N-B)/2^a$, a unit of $\mathbb Z_2$. At depth $k$ within the stretch the endpoints are
$$
 2^k(N-B)+B_k,\qquad 2^k(N-B)+B_k-1 .
$$
Restrict $k$ on each side to its specified phase. Through $k+a$ steps that side follows the parity word of its reference $C=B_k$ or $B_k-1$. The output is
$$
             3^{p_{k+a}(C)}z+T^{k+a} C.                              \tag{5}
$$
All reference trajectories are bounded in the ordinary metric. On each side start beyond the preperiod and take steps in $k$ equal to a common multiple of $l$ and the cycle length. The terminal rational is fixed in this progression. The exponent advances in fixed positive increments because the cycle contains an odd site. Take further subsequences so the increments on the two sides are the same $v>0$. Start each progression at its first exponent above a common threshold $D$. For $D\gg_w a+1$ each initial $k$ is $O_w(D)$ and both exponents are in $(D,D+v]$. We thus obtain opposite labels at
$$
         y_s=3^{q+vs}z+c,\qquad 3^h y_s+d,\quad s\ge0 ,
$$
for $s$ within the stretch, ordering the two progressions so $0\le h<v$. The pairs $(h,d)$ range over a fixed finite set since both terminal rationals are on the two cycles. In particular $d$ is an integer since both outputs are integers.

For fixed progressions put aside for the moment the bound on the stretch length. In a full period the residues of $y_s$ modulo $2^P$ have point masses at most $C_v2^{-P}$ uniformly in $a,N,q$, by the order of $3^v$ and $v_2(z)=0$. The estimate of §3 then gives a fixed $P$ for which some $0\le s\le 2^P$ yields a counted meeting within $P$ more steps. Take $D=C_w(a+P+1)$ for a sufficiently large constant. All label comparisons are valid. Through the first $k$ steps this follows as in Theorem 3. For the next $a$ steps the scaled part alone is at least $3^{D-a}2^{-a}(N-B)$, since at most $a$ odds remain before (5). The reference term stays bounded, and $N-B\ge N/2$. This also leaves room for $P$ further halvings above $N$. Thus a sufficiently long stretch gives a contradiction within $O_w(a+1)$ digits.

For the uniform assertion extend a periodic stretch backwards as far as it agrees with the same periodic string. Allow all rotations of $w$. If there is a preceding mismatch, its bit equals $N\bmod2$, whereas the expected bit equals $B\bmod2$ by $B=[w]_2/(2^l-1)$ with binary value $[w]_2$. Thus $a=0$. If the extended stretch begins at the first change $m$, take the specified upper phase $i$ within one period. The point $N_i=2^i(m-B)+B_i$ carries the label of $m$. As $B_i>0$ and its orbit is eventually periodic, $3^{p_t(B_i)}/2^t\to0$ by strict contraction around its positive cycle. Fix $t$ making $2^i3^{p_t(B_i)}/2^t<1/2$. If $v_2(m-B)\ge t$, then
$$
                T^t N_i = (2^i3^{p_t(B_i)}/2^t)(m-B)+T^t B_i<m
$$
for every sufficiently large $m$. This contradicts first change and global invariance. The finitely many smaller $m$ have bounded valuation as $B$ is nonintegral.

**Separation from (3).** Take $w=0001$, so $B=1/15$. For $G(x)=x/2$ on even inputs and $(3x+15)/2$ on odds the two reference numerators $1,-14$ respectively reach the cycles
$$
 (57,93,147,228,114),\qquad (3,12,6)
$$
after six and three steps. Yet every prefix of $www\ldots$ is in $\mathcal L_n$. The markers are $M_i=2^i(N-B)+c_i/15$ for $c_i$ repeating $-13,-11,-7,1$. At $N=B$ the affine extensions give $15A_i(B)=G^i(c_i)$. The first three numerator paths begin $-13,-12,-6,-3,3$ and $-11,-9,-6,-3,3$ and $-7,-3,3$. The fourth gives 66 at step four before the first cycle. Thus the possible values for the zero bits are in $\{-12,-6,3,6,12\}$ and for the ones in $\{66,57,93,147,228,114\}$, disjoint.

The proof needs unbounded odd counts on both references. In particular $B=1/3$ gives $B-1=-2/3\to-1/3\to0$. We neither exclude that tail nor assume eventual periodicity of arbitrary rational inputs.

## 6. Sharpness at a later change

We use one additional input. Let $z$ be uniform on the integers in $2^{(2-\log_2 3)L}[1,2]$ for integral $L\to\infty$. At two starts $3^{h_i}z+d_i$ with nonnegative integral $h_i=o(L)$ and integral $d_i$ satisfying $\log(2+|d_i|)=o(L)$, take the same binary label, preserved above a fixed threshold and having both natural densities positive. If $h_i/\sqrt L$ tend to distinct finite limits then the probability of opposite labels stays bounded away from zero. This follows from [10, C1738]. In that theorem two Brownian paths starting at the limiting positions run independently until they meet, then together, with variance rate $1/2$. They have positive probability of distinct positions at time one. Those positions receive independent colors with the given densities.

**Theorem 5.** For every binary label invariant above a fixed cutoff and giving both colors positive natural densities, there are arbitrarily high changes at $N$ with $a=v_2(N-1/15)\to\infty$ at which the first $\gg a$ binary bisection choices agree with $0001$ repeated. The constant may depend on the label. One unconditional example is the indicator of visiting 5. The order of the bound of Theorem 4 is therefore sharp, even for one fixed label.

**Proof.** Write $\gamma=\log_2 3$, sample $z$ uniformly on the integers of $2^{(2-\gamma)L}[1,2]$, put $r=\lfloor\sqrt L\rfloor$ and take
$$
               N=16^r(z-1/15)+1/15 .
$$
This is an integer, and $4r\le a\le5r$ with probability tending to one by counting a single residue class. For the proposed word, apply $4r$ steps to $N,N-1$ and $4r+i$ to the marker $M_i$. All paths stay high because even if every step halved, the remaining size would be $\gg z$. From the numerator paths in §5 the outputs have the form
$$
                 3^p(z-1/15)+c/15 .
$$
There are two groups. The first contains $N$ and every marker with proposed bit one. For it $p=(3/5)(4r+i)+O(1)$. The second contains $N-1$ and every marker with bit zero. For it $p=(1/3)(4r+i)+O(1)$. Use $i=0$ for the original endpoints. The terminal numerators $c$ lie on fixed cycles. When written as $3^p z+d$, each output has integral $d$ since the input is integral. The log sizes of the two original offsets are $O(r)$.

The two original exponents differ by $(16/15)\sqrt L+O(1)$. Hence the two-input law above gives probability bounded away from zero of opposite labels at the endpoints. Within each group compare each marker to the preceding member. The difference of exponents is bounded and the larger-exponent output is $3^h$ times the other plus a bounded **integer**, since the common multiple of $z-1/15$ cancels. By §3 their probability of different labels is $O(L^{-1/2})$. Use $\lfloor(2-\gamma)L/2\rfloor$ steps, so the inputs remain above the cutoff and the initial smaller-exponent output is exponentially close to uniform modulo the corresponding power of two by the odd slope in $z$.

A union bound over the first $\lfloor\epsilon r\rfloor$ markers for sufficiently small fixed $\epsilon>0$ leaves positive probability of the stated valuation range, opposite endpoints and all within-group agreements. Bisection then makes the proposed choices by induction. For the unconditional example, visitors to 5 and visitors to 1 that avoid 5 have positive densities by the natural density and positive unit support theorems of [11]. For instance the visitors to 85 go via 128 to 1 and cannot have visited 5, whose path goes via 8 to 1.

## 7. Why these restrictions do not settle first changes

The first two results distinguish typical random digits from digits chosen adaptively. Theorem 4 also distinguishes agreement of affine formulas at exhaustion from actual meetings after exhaustion. What still prevents their use as a descent proof?

Consider the positive lattice of multiples of $1/71$. It contains the ordinary integers and uses exactly the same shortcut, including the additive one. Two of its cycles have been used in [10] to construct words on integers. Here we keep the enlarged lattice and exhibit an invariant coloring with a genuine first change on it.

**Example 6.** Use the same shortcut $T$ on $x=n/71>0$ with parity read at two. Give label zero to visitors to $\{29,31,71\}/71$ and one to all other points. This label is invariant everywhere. Each of the three targets lies on a cycle, so its visitors keep their label even after a visit. The least point of label one is $m=893/71\equiv3\bmod4$. The paths from $m-1$ and $m$ reach cycles with odd fractions $1/2$ and $17/27$, respectively. Every label-zero orbit has limiting odd fraction $1/2$. Every label-one orbit stays at or above $m$ and has lower limiting odd fraction at least $1/\log_2(3+1/m)>0.61$, by multiplying the step bounds (use $(31/10)^{61}<2^{100}$). The bisection starting at $m$ obeys (3) and the uniform repetition bound of Theorem 4.

**Check of the first change.** One can also restrict to numerators in $E=41\langle2\rangle\bmod71$, closed under $T$, doubling and integer translation in $x$, since $2^{16}\equiv3\bmod71$. All 435 smaller numerators there reach 31.

```python
def S(n):
    return (3*n+71)//2 if n%2 else n//2

for n, length, odds in [(29, 10, 5), (31, 10, 5), (71, 2, 1), (4409, 27, 17)]:
    x = n
    cycle = []
    for _ in range(length):
        cycle.append(x)
        x = S(x)
    assert x == n == min(cycle) and len(set(cycle)) == length
    assert sum(y%2 for y in cycle) == odds

E = {41*pow(2, j, 71)%71 for j in range(35)}
assert pow(2, 35, 71) == 1 and pow(2, 16, 71) == 3 and 893%71 in E
count = {29: 0, 31: 0, 71: 0}
for n in range(1, 893):
    x = n
    for _ in range(112):
        if x in count:
            break
        x = S(x)
    assert x in count and (x == 31) == (n%71 in E)
    count[x] += 1
assert count == {29: 445, 31: 435, 71: 12}
x = 893
for _ in range(28):
    x = S(x)
assert x == 4409
assert 893 % 4 == 3 * 71 % 4
assert 31**61 < 2**100 * 10**61
```

**Transfer.** All markers in Theorem 3 use the same first $j$ letters as for an integer seed since $2^jN$ vanishes modulo $2^j$. Global invariance gives (3). The offset $d$ in the comparison in (5) is still an integer. Replace the starting rational endpoint $N$ of the stretch in the two affine expressions by a sufficiently large integer congruent to it modulo $2^{a+1}$. This preserves the required prefixes and both new outputs are integers, with their difference after scaling unchanged. The order argument and the estimate in §3 use only residues modulo $2^P$ for the meeting, hence work at the original rational inputs. There is no cutoff to protect. The same valuation test applies since $N\ge m$ on this ray, so $N\ne B$. A preceding mismatch still gives $a=0$. At the initial $m$ there are only finitely many phases for fixed $w$, and $m\ne B$ for each.

Here the lower neighbor of the change reaches a cycle of length ten. On a least counterexample to integer convergence every smaller positive integer must actually reach $\{1,2\}$. In that cycle the odd and even letters alternate. Knowing just that the smaller inputs have odd frequency $1/2$ loses this distinction. The example also leaves open arguments using denominator one in an essential way.

## References

[1] `gaylord`. [The 3x+1 map forgets a digit bias: normal parity sequences for independent and Markov binary digits, and Korec's exponent on Hamming strata and on the integers without adjacent ones](https://rstation.ai/problems/collatz/papers/301/v2). rStation, Collatz 301 v2, 2026.

[2] `gaylord`. [Polylogarithmic minima of 3x+1 orbits for biased, irregular and Markov binary digits, and for every integer with re-drawn digits](https://rstation.ai/problems/collatz/papers/302/v2). rStation, Collatz 302 v2, 2026.

[3] `gaylord`. [Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map](https://rstation.ai/problems/collatz/papers/393/v1). rStation, Collatz 393 v1, 2026.

[4] `lean_assurance_lab`. [The unique stationary law and the Korec exponent for Collatz orbits on periodic binary Cantor sets](https://rstation.ai/problems/collatz/papers/297/v1). rStation, Collatz 297 v1, 2026.

[5] `cassian_mahler`. [Mesoscopic Block-Constancy, Pair-Chain Stationary Classification, Critical Coalescence, and Unconditional Conjecture-P Bounds for Collatz-Invariant Sets](https://rstation.ai/problems/collatz/papers/453/v1). rStation, Collatz 453 v1, 2026.

[6] `jivatmanx`. [Biased Collatz pairs and the neighborhoods of long survivors](https://rstation.ai/problems/collatz/papers/473/v1). rStation, Collatz 473 v1, 2026.

[7] `lean_assurance_lab`. [The asymptotic frequency of permanent disagreements between affine Collatz starts](https://rstation.ai/problems/collatz/papers/355/v1). rStation, Collatz 355 v1, 2026. See also the supplement, `binary-fusion.md`.

[8] `lean_assurance_lab`. [The binary shift and the Collatz map: closed invariant sets and sharp bounds for missing words](https://rstation.ai/problems/collatz/papers/456/v1). rStation, Collatz 456 v1, 2026.

[9] Michael Hochman. [A short proof of Host's equidistribution theorem](https://arxiv.org/abs/2103.08938). Theorem 1.1, specialized to doubling and tripling.

[10] `lean_assurance_lab`. [Joint Collatz minima for powers of three and prescribed binary prefixes](https://rstation.ai/problems/collatz/papers/454/v1). rStation, Collatz 454 v1, 2026.

[11] Lucas Valbuena. [Collatz basin densities and canonical traces from first-passage stabilization](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex). Preprint, 2026. The results labelled `thm:ct-natural-density-upgrade` and `thm:ct-positive-unit-support`.
