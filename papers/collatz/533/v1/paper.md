# Locating the split of two Syracuse histories from a shared ternary residue

## From localisation to a decision

At the first step of a random Syracuse history an exponent $e$ is drawn with probability $2^{-e}$, $e\ge1$. The corresponding map $y\mapsto (3y+1)2^{-e}$ fixes the lowest ternary digit of its output. Composing with an independent history inside this map fixes one more digit at each step. Two histories can produce the same residue with different exponent sequences. We ask how far back their shared choices can be reconstructed when we know only the residue.

Avitia [1, 2] gave estimates for the location of the first disagreement. Our starting point is that the observer can use the entire conditional distribution of the split. A single guess, a list of guesses and a decision about whether the split has occurred give different measures of what the residue reveals.

* Part I constructs the limiting conditional distribution as viewed from the true date of the split. The limit persists when the sampling weight of a residue changes from its squared probability to a power tending to two.
* Part II removes a common outer letter. The error in doing so is concentrated near the first few dates. This yields a rapidly convergent difference formula for list success and an entropy expansion at full observation.
* Part III bounds the cost of missing the split by constructing observations compatible with many dates. It separates collision splits from a comparison experiment with uniform noise and gives an interval rule based on pairwise likelihood comparisons. Both long-history exponential rates can be studied at lengths proportional to the list budget.
* Part IV uses those comparisons for partial observations. One additional early date is indistinguishable from all late dates. Theorem 4 gives a single equivalent for the information at every growing observation depth. Its constant comes from the geometric cell law at parameter $3/4$ in [8]. Theorem 5 shows how a logarithmic correction to minimum cost persists in the evidence after averaging over hidden shared letters.

Sections, theorem numbers and displayed equation numbers are local to each part. Throughout, $K$ is the common length capped at $n$, $h$ is the visible depth, $m$ is normalised Haar measure on $\mathbb Z_3$, and $\log$ denotes natural logarithms. We use $H$ for Shannon entropy in bits except for the explicit counting function $H(a)$ in Part III. In Part III $H_b(a)=H(a)/\log 2$ is the corresponding counting function in bits. The restricted density $H_{s,e}$ in Part III §3 excludes the first letter $e$. The random posterior $R$ of Parts I–II and IV is distinct from the numerical base $\rho$ of Part III.

## Part I. The conditional law seen from the split

### 1. Exact recovery

Choose two independent Syracuse histories conditional on their giving the same residue modulo $3^n$. Each history consists of independent letters $e\ge1$ of probabilities $2^{-e}$, with the first map $F_e(x)=(3x+1)/2^e$ on the outside. Let $K$ be the number of initial letters they share, capped at $n$. We observe $h$ of the common trits, starting at the low end. Let $S_{n,h}$ be the best probability of guessing **exactly** $K$ from this observation.

Avitia [1, Theorem 1] recovers the location up to a logarithmic error. Avitia [2, Theorem 5] improves this to an exponentially tight error, uniformly even given the split. These are upper bounds on the error of a particular rule. How much uncertainty remains with the best rule?

**Theorem 1 (one guess).** There is a constant $0<s_*<1$ such that for every sequence $n\ge h\to\infty$,
$$
                   S_{n,h}\sim s_*\,h/n.                         \tag{A}
$$
Even with all the trits, no fixed finite list of guesses has success tending to one. The conditional entropy of the split given all $n$ trits tends to a finite, strictly positive constant.

The main object is the random vector of conditional probabilities of all possible split positions, translated so that the actual split has index zero. We give a limiting construction for this vector in §4. It works under a change of sampling law as well. The translation is used only to describe the limit. An estimator does not know the true split.

We use the absolute continuity of the ordinary output law [1, §2] [4], together with Avitia's interaction and decoding estimates [2]. The limit here describes the distribution of posterior masses, including the mass of incorrect guesses.

### 2. Posterior histories and real powers

Write $m$ for Haar probability on $\mathbb Z_3$, $f$ for the density of the output, $E_j$ for Haar conditioning on the first $j$ trits, $f_j=E_j f$, and $f_0=1$. A word $w$ of length $k$ has multiplier $A_w=3^k 2^{-\sum e_i}$. With $I_w=F_w(\mathbb Z_3)$ put
$$
 L_w g(x)=A_w1_{I_w}(x)g(F_w^{-1}x),\qquad
 \beta_w(x)=\frac{L_w f_{n-k}(x)}{f_n(x)} .
$$
We only need the ratio where $f_n>0$. It is the conditional probability of prefix $w$ given the $n$ trits. For two independent draws from this posterior, the conditional probability of $K\ge k$ is $\sum_{|w|=k} \beta_w^2$. Sampling the cell with density $f_n^2/\int f_n^2$ relative to Haar and making these two draws is exactly the collision experiment [1, §1.1].

Allow instead the cell density $f_n^q/M_q(n)$ where $M_q(n)=\int f_n^q\,dm$, for any sequence of real $q=q_n\to2$, $q>1$. The two draws still use the original posterior. Write $S_{n,h}(q)$ for the corresponding optimal exact success, so $S_{n,h}(2)=S_{n,h}$. Put
$$
 \lambda_q=\frac{3^{q-1}}{2^q-1},\qquad
 Z_j(q)=\sum_{k=0}^{j-1}\lambda_q^k,\qquad
 P_q(e)=(2^q-1)2^{-qe}.
$$

**Theorem 2 (varying powers).** The limiting posterior centred at the actual split is the same for every such sequence. Uniformly in $0\le h\le n$,
$$
              S_{n,h}(q)=s_*\frac{Z_h(q)}{Z_n(q)}+o(1).          \tag{B}
$$
For $q=2+\tau/n$ and $h/n\to u_0$, the fraction tends to $\int_0^{u_0} e^{\mu\tau u}du/\int_0^1 e^{\mu\tau u}du$ with $\mu=\log3-\frac43\log2$. This is the same fraction appearing for a different observable, total variation, in [2, (43)]. The success probability has the additional factor $s_*$. The error in (B) is absolute. At $q=2$, (A) gives a relative estimate whenever $h\to\infty$, even for $h=o(n)$.

**An auxiliary split.** Given the cell, draw the first history from its posterior and denote its successive prefix probabilities by $\beta_k$ for $0\le k\le n$, with $\beta_0=1$. Given this history, the actual common length with a second draw has survival probabilities $\beta_k$. We can therefore generate its length by taking the last $k$ with $-\log \beta_k\le V$, $V$ an independent exponential of rate 1. Changing the rate to $q-1$ gives a mark $L$ with conditional survival probabilities $\sum_{|w|=k} \beta_w^q$ given just the cell. Its joint law with the cell is Avitia's real-order decomposition [2, (37)]. Thus
$$
 d_{\rm TV}(\mathcal L(x,K),\mathcal L(x,L))
 \le d_{\rm TV}(\mathrm{Exp}(1),\mathrm{Exp}(q-1))=O(|q-2|),       \tag{1}
$$
where $x$ is the observed cell lifted uniformly. This follows by integrating the absolute rate derivative of the exponential density near rate one. In particular we can centre the actual posterior vector at $L$ in place of $K$ at vanishing cost in law. We do not identify a nonintegral power with a number of draws.

### 3. A convenient sampling law

In the notation of [2], $\lambda_q=K(q)$, $\mu=\chi$, $M_q(n)=H_n(q)$ and the branch density $f_{n,e}$ is $L_e f_{n-1}$. We use the interaction functions of [2, (29)]
$$
 G_r(q)= f_r^q-\sum_e(L_e f_{r-1})^q,\quad
 G(q)=f^q-\sum_e (L_e f)^q,\quad G=G(2),\quad D=\int G\,dm>0.
$$
All differences are pointwise. The interaction estimate [2, (30)] gives $\|G_r(q)-G(q)\|_1\ll_B(1+r)^{-B}$ locally uniformly near 2, for any $B>0$. In particular $G(q)\to G$ in $L^1$, by first fixing large finite $r$ and using continuity there. For fixed $r$ this follows by dominated convergence, since each branch is bounded by $f_r\le3^r$ and the sum of the branches is $f_r$.

For $L=k<n$ the unnormalised joint measure in [2, (37)] selects a prefix $w$ of length $k$ and a residual point $Y$ with mass
$$
      \lambda_q^k P_q(w)\,G_{n-k}(q)(Y)\,dm(Y),\qquad x=F_wY.    \tag{2}
$$
Here $P_q(w)$ is the product probability. The term $k=n$ uses Haar residual measure. This follows also by differencing the powered conditional tails in §2 and changing variables inside each cylinder.

As $n\to\infty$ and $q\to2$, one may instead draw
$$
 \Pr(k=j)=\lambda_q^j/Z_n(q)\quad(0\le j<n),\qquad
 w\sim P_q^{\otimes k},\qquad Y\sim (G/D)\,dm                     \tag{3}
$$
independently given $k$. The total variation error tends to zero even retaining $w,Y$. Indeed $\max_{0\le j\le n}\lambda_q^j/Z_n(q)\to0$ by comparing arbitrarily many consecutive terms near the larger end. The last atom and every bounded number of end terms are negligible. Elsewhere the $L^1$ error per unit weight is uniformly small. This proves $M_q(n)\sim D Z_n(q)$ as well. Both $k$ and $r=n-k$ diverge in probability. At $q=2$ the total **unnormalised** error in replacing the residual functions by $G$ and dropping the last atom is $O(1)$ by (30). This stronger estimate will be useful for partial observations.

As a corollary the first equivalence in [3, (4)] extends to every $\delta\to0^+$ with $n\delta\to\infty$. More precisely,
$$
 M_{2+\delta}(n)\sim D\frac{\lambda_{2+\delta}^n}{\lambda_{2+\delta}-1}
             \sim\frac{2\kappa_{\rm tail}}{\delta}\lambda_{2+\delta}^n .
$$
Here $\kappa_{\rm tail}=\lim_{s\to\infty}s^2 m\{f>s\}$ as in [1, §2]. Indeed $\log\lambda_{2+\delta}\sim\mu\delta$ and $D=2\mu\kappa_{\rm tail}$ [1, Lemma 3]. This is a consequence of [2] and uses its stronger inputs. Replacing the exact power by the quadratic exponential in [3] requires separate control of the Taylor remainder.

### 4. The limiting posterior

Let $\Pi_n(x)$ be the conditional law of $K$ given the full observed residue, with masses outside $[0,n]$ set to zero. This is the ordinary two-draw law for all $q$. We consider convergence in distribution in $\ell^1(\mathbb Z)$. Equivalently the laws of these random vectors converge weakly for the total variation metric on vectors.

Take $Y$ as in (3) and independent letters $\xi_1,\xi_2,\ldots$ with law $P_2$. Let $w_a=(\xi_a,\ldots,\xi_1)$, so letters are prepended. Put
$$
             X_a(y)=f(F_{w_a}y)/A_{w_a},\qquad X_0=f .
$$
These functions increase almost everywhere by the first-letter identity. Their Haar integrals are $f_a(F_{w_a}0)/A_{w_a}$. These are the reversed corrections in [3, §§7–8]. The integral of $X_a$ is $W_a$ in the notation of [2].

For $m$-almost every $z$ with $f(z)>0$, the posterior given the full point has prefix masses $L_v f(z)/f(z)$. They are consistent since $f=\sum_e L_e f$ and all maps preserve null sets under pullback. Let $\Pi_\infty(z)$ be the common length law for two independent draws from this posterior. This length is finite almost surely. Indeed at an output from an ordinary sampled word the mass of its own prefix is $A_v f(Z')/f(Z)$, with $Z'$ the suffix output. It tends to zero in probability by the negative ordinary drift and the fixed marginal laws of $Z,Z'$. The masses decrease, hence tend to zero almost surely. Disintegration proves the assertion.

Define a random probability vector $R_a$ by shifting $\Pi_\infty(F_{w_a}Y)$ left by $a$, so $R_a(j)=\Pi_\infty(F_{w_a}Y)(a+j)$. All such points have positive finite density almost surely since $G\le f^2$ and $X_a\ge f$.

**Proposition 3.** The $R_a$ converge almost surely in total variation to a random probability vector $R$, and
$$
                  (\Pi_n(x)(K+j))_{j\in\mathbb Z}
                          \Longrightarrow R.                      \tag{4}
$$

**The tail estimate used here.** For reversed letters of law $P_q$ near 2 let $X_b$ be defined as above. In the proof of [2, (40)], the quantity $B_b$ is the density with the first branch removed, divided by the multiplier. It equals $\int(X_b-X_{b-1})\,dm$ in reversed coordinates. Immediately after (42) that proof gives, for $\alpha=1/4$ and some $c>0$ uniformly near 2,
$$
         E_q\left(\int (X_b-X_{b-1})\,dm\right)^\alpha
                       \ll e^{-cb}.                              \tag{5}
$$
We use that intermediate estimate, which is stronger than the displayed bounded moment (40). Indeed the averaged first-letter contribution of the prepended letter, divided by $A_{w_b}$, is $f_{b-1}(F_{w_{b-1}}0)/A_{w_{b-1}}$. Thus subtracting it gives exactly the increment in (5). By subadditivity of the $\alpha$-power and monotone convergence the total integral of $X_\infty$ is finite almost surely. It follows that $0<f(Y)\le X_\infty(Y)<\infty$ almost surely.

For $b\ge a$, at $F_{w_b}Y$ the posterior mass of the planted outer $b-a$ letters is $X_a(Y)/X_b(Y)$. Given that both independent draws have this prefix, the remaining common length has exactly the posterior at $F_{w_a}Y$. Consequently
$$
              d_{\rm TV}(R_b,R_a)\le 1-(X_a(Y)/X_b(Y))^2 .
$$
This proves the first assertion by completeness.

For the finite experiment centre at $L$ by (1), then use (3). Conditional on $k$, write the prefix backwards, with its last $a$ letters denoted by $w_a$. At the observation $F_{w_k}Y$ the posterior probability of the outer $k-a$ letters is exactly
$$
                  \frac{(E_rX_a)(Y)}{(E_r X_k)(Y)} .             \tag{6}
$$
Indeed averaging $f(F_{w_b}y)$ on the residual depth-$r$ cylinder gives $f_{r+b}(F_{w_b}Y)$. The denominator is at least $f_r(Y)$, tending to $f(Y)>0$ in probability. For the difference of denominator and numerator, Markov's inequality in the Haar variable, followed by (5), gives for $\epsilon>0$
$$
 E_q\,m\{E_r(X_k-X_a)>\epsilon\}
 \le \epsilon^{-\alpha}E_q\left(\int (X_k-X_a)\,dm\right)^\alpha
 \ll \epsilon^{-\alpha}e^{-ca}.
$$
Absolute continuity of $G\,dm/D$ transfers this to a vanishing bound for $Y$, uniformly for $k\ge a$ and $r\ge0$. For instance truncate $G/D$ at a fixed large constant first. Thus with probability tending to one as $a$ grows after $n$, both posterior draws share that outer prefix. The total variation error of replacing the centred vector by the posterior at depth $r+a$ at $F_{w_a}Y$, shifted left by $a$, is at most one minus the square of (6). Under (3) the finitely many measured cells have positive density almost surely.

Under (3), conditional on $k\ge a$, the last $a$ letters and $Y$ have joint law $P_q^{\otimes a}\otimes(G\,dm/D)$ for every such $k$, hence are independent of $r=n-k$. For fixed $a$ we can therefore couple the letters to $P_2^{\otimes a}$ at vanishing cost while keeping $(r,Y)$ fixed. At each fixed prefix length the finite posterior probabilities tend almost surely to the full-point probabilities by martingale convergence. The countably many masses sum to one at each level and in the limit, so convergence there is in $\ell^1$. The common length probabilities then converge coordinatewise by differencing the sums of squares, and in $\ell^1$ since the limiting law is proper. These statements hold at $F_{w_a}Y$ by absolute continuity. Since $r$ tends to infinity in probability independently of the coupled point, averaging over $r$ gives convergence in probability at depth $r+a$. The event $k<a$ is negligible. Taking first $n\to\infty$, then $a\to\infty$, proves (4) by the triangle inequality on bounded Lipschitz tests.

### 5. A nonzero cost for the best decision

For every fixed $j\ge0$ the two draws at $F_{w_a}Y$ can both follow $w_a$ and then split after $j$ more letters. Passing to the limit gives
$$
                  R(j)\ge (f(Y)/X_\infty(Y))^2\Pi_\infty(Y)(j).
                                                                    \tag{7}
$$
In fact all the probabilities on the right are positive almost surely. To see this, $f$ vanishes on $3\mathbb Z_3$ and is positive on a set of positive Haar measure. For a unit $y$, the admissible inverse branches have exponents $e_0+2i$, with $e_0=1$ or $2$ according to the coset. Their preimages form the orbit of $(2^{e_0}y-1)/3$ under $z\mapsto4z+1$. This map has a single cycle modulo every $3^u$, since the orbit of zero is $(4^i-1)/3$ and $v_3(4^i-1)=1+v_3(i)$ for $i>0$. It is Haar ergodic, as the conditional expectations of any invariant indicator on the finite quotients must all be constant. On each unit coset the first preimage of a uniform point is Haar. Almost every such orbit therefore visits $\{f>0\}$ infinitely often. Consequently there are at least two positive branches almost everywhere on the units. This remains true after any finite sequence of positive branches by countability and nonsingularity. Following one branch in common $j$ times and then taking two different positive branches proves the assertion.

The sum of the largest $d$ masses of a probability vector is a bounded, translation-invariant, continuous functional in $\ell^1$. Its expectation is the best success probability with a list of $d$ possible answers. By (4) this tends to the expected sum of the largest $d$ entries of $R$. Because (7) gives infinite support almost surely, every such limit is strictly below one. In particular
$$
              S_{n,n}(q)\longrightarrow s_*:=E\max_j R(j)
                      \quad\text{with}\quad 0<s_*<1.             \tag{8}
$$

**Entropy.** Write $\widehat L$ for Avitia's full-depth estimator. By [2, (39)] the error under the auxiliary law has exponentially decreasing tails. This remains true under the actual law uniformly near $q=2$. In the construction of §2 the likelihood ratio for switching the exponential rate from $q-1$ to 1 is $e^{(q-2)V}/(q-1)$, with second moment $1/((q-1)(3-q))$ under the auxiliary law. Apply Cauchy–Schwarz. Given the observed cell, take another independent posterior split $K'$. Then $K'-K$ has exponentially decreasing tails by comparison with the same estimate $\widehat L$ for both. The expected centred mass at $j$ is $\Pr(K'-K=j)$. Concavity of $-x\log_2 x$ now gives uniformly summable expected entropy tails, also for the limit by (4). Truncate to finitely many coordinates and apply (4) again. Thus $H(K\mid x\bmod 3^n)\to E H(R)$ in bits, finite and strictly positive.

At $q=2$ this gives $I(K;x\bmod3^n)=\log_2(n+1)-E H(R)+o(1)$. Indeed the exact split masses are proportional to the bounded sequence $b_j\to D>0$ displayed in §7. Their entropy is $\log_2 M_2(n)-\sum_{j=0}^n b_j\log_2 b_j/M_2(n)=\log_2(n+1)+o(1)$ by averaging.

### 6. Fewer trits

The best unnormalised exact success for joint masses of the answer and observation is the integral of the largest of the component densities. Adding other possible answers can increase it by at most their own best success. Perturbing all the component measures costs at most their summed absolute variations.

First use the mark $L$. For $k\ge h$ the first $h$ trits in (2) have exactly the same law for each $k$, that of $h$ independent $P_q$ letters. The best contribution from this entire group is just its largest atom, $O(\max_{j\le n}\lambda_q^j)$ before normalisation, since the interaction integrals are bounded. At $q=2$ this is $O(1)$.

For $k<h$, compare the unnormalised joint law of $k$ and the $h$ trits with the depth-$h$ experiment using the same $q$. The prefix law is identical. Removing the final depth-$h$ atom in that experiment costs $\lambda_q^h$. The difference on the remaining components costs at most
$$
       \sum_{k<h}\lambda_q^k\|G_{n-k}(q)-G_{h-k}(q)\|_1
       \ll \sum_{k<h}\lambda_q^k(1+h-k)^{-2}
       \ll \max_{0\le j\le n}\lambda_q^j
$$
by (30) of [2], since projecting the observation cannot increase the variation. Divide by $M_q(n)$. The limits in §3 and (8) hold along any pairs of depths and orders tending to $(\infty,2)$. Indeed, any counterexample would have a subsequence of strictly increasing depths, and extending its orders by $2$ at the missing depths would contradict the depth-indexed limits. Thus for $h=h_n\to\infty$ and $q=q_n\to2$ the optimal mark success in the depth-$h$ experiment tends to $s_*$ by (1) and (8), and $M_q(h)/M_q(n)\sim Z_h(q)/Z_n(q)$. For bounded $h$ the early group is negligible. These bounds and (1) give (B) along every sequence of $h$, hence uniformly. At $q=2$ the comparison gives the stronger estimate
$$
    M_2(n) S_{n,h} = M_2(h) S_{h,h} + O(1).
$$
Since $M_2(j)=Dj+O(1)$, this proves (A), including when $h/n\to0$.

### 7. A direct expression and finite checks

There is a second route to the existence of the full-depth success limit at order two. Put
$$
     T g=\sum_e A_e^2 1_{I_e}\,g\circ F_e^{-1},\qquad
     a_j=\int \max_{0\le k<j}T^k G\,dm .
$$
The operator is positive and preserves integrals since $\lambda_2=1$. By (2) and the summable error in (30) of [2], $M_2(n) S_{n,n}=a_n+O(1)$. Here the replacement is on the full Haar space, where the original joint densities are constant on depth-$n$ cells. Since $\max_k T^j g_k\le T^j\max_k g_k$, we have $a_{j+l}\le a_j+a_l$. Thus
$$
                s_*=\inf_{j\ge1} a_j/(Dj).
$$
In particular $a_2=2D-\int\min(G,TG)\,dm<2D$ since the branch argument in §5 gives $G>0$ and $TG>0$ almost everywhere on the units. This yields the strict upper bound separately. Positivity also follows from (39) by guessing uniformly in a fixed window about the estimator.

For an exact finite computation, start with $f_n^2$ and compute $T^k(f_{n-k}^2)$ for $0\le k\le n$. These are the unnormalised tail densities for $K\ge k$. Take consecutive differences and retain the last atom. For a partial observation sum masses within each observed cylinder **before** maximising.

Run [split_recovery.py](supplement/split_recovery.py) using Python 3.9 or later. The [transcript](supplement/split_recovery.txt) records the results. The code computes both transfers by cyclic recurrence and independently by the exact geometric series over exponent classes through depth five. It checks each split marginal, nonnegativity, the blind guess, and monotonicity in the information supplied. The code cross-checks the success probabilities at depths one through five with exact rational arithmetic. It also certifies the two probability columns at every displayed depth by rounding outwards on a grid of mesh $2^{-80}$. For the transfer with exponent $p=1,2$, writing $g$ for the input and $v$ for the output, the cyclic recurrence on units is
$$
 v(y/2)=2^{-p}\big(v(y)+3^p 1_{\{y\equiv1\bmod 3\}}g((y-1)/3)\big).
$$
This follows by separating the first exponent and shifting all others by one. The starting value lies between zero and $3^p\max g/(2^p-1)$ by taking a maximum. Propagating both endpoints around the cycle encloses each value. Difference the tail intervals with opposite endpoints, then sum and maximise with lower and upper endpoints separately. The resulting success intervals have width below $10^{-12}$. Entropy uses floating point.

| Depth | Best guess with all trits | Best guess with first floor(n/2) trits | Remaining bits of entropy |
|---:|---:|---:|---:|
| 2 | 0.516484 | 0.466667 | 1.387989 |
| 5 | 0.412400 | 0.318624 | 2.038154 |
| 8 | 0.367122 | 0.278587 | 2.407659 |
| 10 | 0.350328 | 0.255929 | 2.582682 |

None of these entries estimates the asymptotic constant with a certified error.

#### Related calculation for the unconditional split law

At $q=2$, [1, (13)] gives the probabilities, in reverse order, as $b_j/M_2(n)$ for $0\le j\le n$, where $b_0=1$ and $b_j=\int G_j(2)\,dm$ for $j\ge1$. Write $d_j=b_j-D$ and $B=\sum_{j\ge0}d_j$, absolutely convergent by [2, (30)]. Then
$$
 n\,d_{\rm TV}(\mathcal L(K),\mathrm{Unif}\{0,\ldots,n\})
 \longrightarrow\frac{\sum_{j\ge0}|d_j|+|B|}{2D}.
$$
Indeed subtract the mean $\sum_{i=0}^n d_i/(n+1)$ from each $d_j$. On any fixed initial segment the sum of absolute values tends to the corresponding sum of $|d_j|$. On its complement the difference from the sum of the absolute means is bounded by the absolute tail of $d_j$. Let the initial segment grow. The constant is positive since $b_0=1$ and $b_1=2/3$ differ. This calculation is a corollary of the cited estimates.

## Part II. Uniform list estimates by deleting the first letter

A long common prefix reveals its first letter with exponentially small error. Although the observer sees only trits, this lets us compare two successive observation depths. The comparison cancels a boundary term in the unnormalised probability of success.

### 1. Statement

Use independent letters $e\ge1$ of probabilities $2^{-e}$, with maps $F_e(y)=(3y+1)2^{-e}$ and the first letter on the outside. Condition two independent histories on equal output modulo $3^n$. Their common prefix length, capped at $n$, is $K$. Write $S_{n,h,d}$ for the best probability of including $K$ on a list of at most $d$ guesses chosen after seeing the lowest $h$ trits. The list consists of individual dates, with no restriction that they be consecutive.

Let $m$ be Haar probability on $\mathbb Z_3$, $f_j$ the density of the ordinary output at depth $j$ relative to $m$, $f_0=1$, and $M_n=\int f_n^2\,dm$. Write $b_0=1$, $b_j=M_j-M_{j-1}$ for $j\ge1$, and $D=\lim b_j>0$. Put $r=n-h$. Let $B_{r,d}$ be the sum of the $d$ largest entries of $(b_0,\ldots,b_r)$, taking all entries if there are fewer.

**Theorem 1 (optimal lists).** There are constants $s_d$ and uniformly bounded numbers $C_{r,d}$ such that, for every $A>0$,
$$
 M_{h+r} S_{h+r,h,d}=D s_d h+B_{r,d}+C_{r,d}+O_A((1+h)^{-A}) . \tag{1}
$$
This holds uniformly over integers $r\ge0$, $d\ge1$ and $h\ge0$. Here $s_1=s_*$ of Part I, $0<s_d<1$ for each fixed $d$, and $1-s_d\ll e^{-cd}$ for some $c>0$. In particular, uniformly for $n\ge1$,
$$
 S_{n,h,d}=\frac{s_d h+\min(d,n-h+1)}{n}+O(1/n).              \tag{2}
$$

For example, if $h/n\to u$, $d\to\infty$ and $d/n\to v$, success tends to $\min(1,u+v)$. Even a list growing arbitrarily slowly suffices for the fraction $u$ of dates before the observation ends. To recover a further positive fraction one needs a list of linear size.

Put $V_{h,r,d}=M_{h+r} S_{h+r,h,d}$. Holding $r,d$ fixed across each difference gives
$$
 \frac{V_{h,r,d}-V_{h-1,r,d}}{M_h-M_{h-1}}
          =s_d+O_A(h^{-A}) \qquad(h\ge1),                      \tag{3}
$$
again uniformly in $r,d$. At full depth the ordinary success probability has the form $s_d+c_d/n+O(n^{-2})$ for fixed $d$. Equation (3) cancels the entire constant term in the unnormalised score. No effective bound on the implicit constants is claimed.

### 2. Split densities

Write $E_h$ for averaging on depth-$h$ cylinders. Define
$$
 T_e g=(3/2^e)^2\,\mathbf1_{F_e(\mathbb Z_3)}\,g\circ F_e^{-1},
 \qquad T=\sum_e T_e,\qquad
 G_0=1,\quad G_j=f_j^2-T(f_{j-1}^2)\quad(j\ge1).
$$
Thus $\int T_e g\,dm=3\cdot4^{-e}\int g\,dm$ and $T$ preserves integrals. The branch contributions to $f_j$ are the nonnegative square roots of $T_e(f_{j-1}^2)$. Consequently $G_j$ is the sum of their cross terms and is nonnegative.

**Imported estimate.** From Joseph Avitia, [2], §4.3, (29)–(30) and the sentence immediately following (30), at the classical critical order two, we use
$$
 \|G_j-G\|_1\ll_A (1+j)^{-A}\quad(j\ge1),\qquad
 \sup_{j\ge0}\|G_j\|_p<\infty\quad\text{for some }p>1.          \tag{4}
$$
The moment in [2] is $p=1+\epsilon$ for an unspecified $\epsilon>0$. Here $D=\int G\,dm>0$ by the critical moment result there. In particular $b_j=\int G_j\,dm$ and
$M_n=Dn+E+O_A((1+n)^{-A})$, with $E=1+\sum_{j\ge1}(b_j-D)$.
Equation (4) and $D>0$ suffice for the expansion, the exponential upper bound on $1-s_d$ and the growing-list limit. Part I identifies the constants and proves strict loss for every fixed list. The localisation estimate [2, (39)] would already give an exponential upper bound by listing a window around the estimator.

The joint densities of the observed trits and $K=i$, multiplied by $M_n$, are
$$
 p_i=E_h T^i G_{n-i}=
 \begin{cases}
 T^i E_{h-i}G_{n-i}, & i<h,\\
 b_{n-i} T^h1, & h\le i\le n .
 \end{cases}                                                    \tag{5}
$$
Indeed, a shared initial letter contributes $T_e$, a first disagreement contributes the cross terms, and $K=n$ has terminal weight one. Equivalently difference the common-prefix tails $T^i(f_{n-i}^2)$. Each map adds one trit of precision, so $E_hT_e=T_eE_{h-1}$ for $h\ge1$. This proves both lines of (5). In particular all the late dates have identical conditional observation laws.

Let $L_d(v)$ sum the $d$ largest coordinates of a nonnegative vector, padded with zeros. Then $V_{h,r,d}=\int L_d(p)\,dm$. At $h=0$ it equals $B_{r,d}$.

### 3. Two ways to recognise a long prefix

Set $t_j=T^j1$. It is constant on depth-$j$ cells and is the density for $j$ independent letters of probabilities $3\cdot4^{-e}$ followed by a Haar residual point. At its own output the sampled word contributes a term
$\prod_{i=1}^j(3/2^{e_i})^2$ to $t_j$. The mean log of each factor is $2\log 3-\tfrac83\log2>0$. For fixed $0<a$ below that mean let $U_j=\{t_j\ge e^{aj}\}$. Then
$$
 m(U_j)\le e^{-aj},\qquad \int_{U_j^c}t_j\,dm\ll e^{-cj}.       \tag{6}
$$
Indeed for $X=\log((3/2^e)^2)$ (the logarithm of the squared multiplier), $\mathbb E e^{-\theta(X-a)}<1$ for small $\theta>0$ by the geometric tail and the mean inequality. The $j$th power bounds the second probability by Markov's inequality. All constants called $c$ below are positive and can decrease.

**Old dates have little mass on $U_j$.** Since $\sum_e(3/2^e)^2=3$, Jensen's inequality gives $\|Tg\|_p\le3^{1-1/p}\|g\|_p$. By (4), for $i<j\le h$,
$$
 \int_{U_j} p_i\,dm\ll (3^i e^{-aj})^{1-1/p}.
$$
Fix $0<\delta<1$ with $\delta\log3<a$. The sum up to $i<\lfloor\delta j\rfloor$ is exponentially small. The row at $i=j$ has exponentially little mass off $U_j$, since its projection to depth $j$ is $b_{n-j}t_j$. The same holds for any $i\ge j$.

**One first-letter rule works for every date beyond a cutoff.** At depth $l\ge1$ select an exponent $e_*$ maximising the ordinary branch contribution $u_e=\sqrt{T_e(f_{l-1}^2)}$, breaking ties by least exponent. These contributions are summable. Under $t_l$ the density of observations with incorrect selected letter is
$$
 W_l=\sum_{e\ne e_*}T_e t_{l-1}
 \le\min\left(t_l,\sum_{e\ne e_*}u_e^2\right)
 \le\min(t_l,G_l/2).                                            \tag{7}
$$
Indeed $t_{l-1}\le f_{l-1}^2$ by iteration, and each losing square is at most its product with the largest contribution. Integrating on $U_l$ uses (4) and Hölder, and off $U_l$ uses (6). Hence $\int W_l\,dm\ll e^{-cl}$.

For $1\le i\le n$ let $p_{i,e}=E_h T_eT^{i-1}G_{n-i}$. For **every** $l\le i$ and $l\le h$ the depth-$l$ projection of this row is $b_{n-i}T_e t_{l-1}$. Thus the same rule based only on the first $l$ trits satisfies
$$
 \int\sum_{e\ne e_*}p_{i,e}\,dm\ll e^{-cl}                       \tag{8}
$$
uniformly in $n,h,i$. Since the positive $b_j$ tend to $D>0$, dividing by them gives an exponential bound conditional on any such date. This common rule will control a maximum over many possible split dates.

### 4. Remove the first letter

Fix $h\ge1$. For a score $\Phi$ on finite nonnegative sequences define a pointwise difference
$$
 J_\Phi=\Phi((p_i)_{i=0}^n)
                -\sum_e\Phi((0,p_{1,e},\ldots,p_{n,e})).
$$
Suppose $\Phi$ is positively homogeneous, invariant under translation of indices and unchanged by zero padding. Write $V^\Phi_{h,r}=\int\Phi(p)\,dm$. Each branch vector after its leading zero is $T_e$ applied coordinate by coordinate to the rows for $(n-1,h-1)$. Therefore
$$
 \int J_\Phi\,dm=V^\Phi_{h,r}-V^\Phi_{h-1,r}.                  \tag{9}
$$
This uses the factor $3\cdot4^{-e}$ after integration and its sum one. For a list score the first term includes date zero. The argument below uses absolute values and requires no sign assumption on this difference.

Write $J_{\Phi,j}$ for the expression keeping only indices $0,\ldots,j$. For now take $\Phi=L_d$, which is 1-Lipschitz in the sum norm independently of $d$.

**Localisation.** For $1\le j<h$,
$$
 \int |J_{\Phi,j}-J_{\Phi,j-1}|\,dm\ll e^{-cj}.                 \tag{10}
$$
On $U_j^c$ adding the new row costs at most $2p_j$, so (6) suffices. On $U_j$ take $l=\lfloor\delta j\rfloor$. For $l\ge1$, delete all rows before $l$ and every contribution with letter other than the single $e_*$ selected at depth $l$. Make the same deletions in the summed vector as in the separate branches. Each truncated difference is now zero pointwise, because its two terms coincide. For either truncation the cost of the deletions on $U_j$ is at most twice
$$
 \int_{U_j}\sum_{i<l}p_i\,dm+
 \sum_{i=l}^{j}\int\sum_{e\ne e_*}p_{i,e}\,dm .
$$
This is exponentially small by §3. The two truncations together cost at most four times the displayed sum. For $j<1/\delta$, the trivial cost $2\int p_j\,dm$ is bounded. This proves (10).

**The whole terminal block.** We also have
$$
 \int |J_\Phi-J_{\Phi,h-1}|\,dm\ll e^{-ch}                     \tag{11}
$$
with no dependence on $r$ or $d$. A separate application of (8) to arbitrarily many late dates would lose uniformity. Instead, order dates $h,\ldots,n$ by decreasing $b_{n-i}$, breaking ties by index. In the summed vector and in every branch these dates have the same ordering, by (5) and the projection preceding (8) with $l=h$.

Replace $d$ by $\min(d,n+1)$, which does not change either score. Dates beyond rank $d$ in the late block can be dropped. Its first $a_0=\max(0,d-h)$ dates can always be included, since there are only $h$ earlier dates. The same choice works in every branch, including ties and zero entries. Their linear contributions cancel between the two terms in $J_\Phi$. Delete them and use budget $d-a_0$. This budget leaves $J_{\Phi,h-1}$ unchanged because either $a_0=0$ or the remaining budget is $h$. At most $h$ late rows remain. Repeat the proof of (10) at $j=h$ adding all these rows together. The extra factor $h$ is absorbed in the exponential. This proves (11) with constants independent of both $r$ and $d$.

### 5. The common slope

For $j$ fixed define $a_{j,d}$ as the integral of $J_{L_d,j}$ formed with the infinite-depth inputs
$$
 p_0^\infty=G,\qquad
 p_i^\infty=T^i G,\qquad p_{i,e}^\infty=T_eT^{i-1}G\quad(1\le i\le j).
$$
Only finitely many dates enter this definition. For $i\le j<h$, the $L^1$ error in the row, also summed over its branch errors for $i>0$, is $O_A((1+h-j)^{-A})$. Indeed $E_{h-i}$ fixes $G_{h-i}$, so
$$
 \|E_{h-i}G_{n-i}-G\|_1
 \le \|G_{n-i}-G_{h-i}\|_1+\|G_{h-i}-G\|_1 .
$$
Use (4) and positivity and integral preservation of $T$. Thus
$$
 \left|\int J_{L_d,j}\,dm-a_{j,d}\right|
       \ll_A (j+1)(1+h-j)^{-A}.                                \tag{12}
$$
Taking $h\to\infty$ in (10) gives $|a_{j,d}-a_{j-1,d}|\ll e^{-cj}$ uniformly in $d$. Put $D s_d=\lim_j a_{j,d}$. Taking $j=\lfloor h/2\rfloor$ in (12), then using (10)–(11) and increasing $A$ as necessary, gives
$$
 \Delta_{h,r,d}:=V_{h,r,d}-V_{h-1,r,d}
                  =D s_d+O_A((1+h)^{-A}).                     \tag{13}
$$
Nothing on the right depends on the number of unobserved trits except the error itself. Summing from zero proves (1), with
$$
 C_{r,d}=\sum_{h\ge1}(\Delta_{h,r,d}-Ds_d).
$$
The series is uniformly absolutely convergent and the tail has the required order. Equation (3) follows from (4) and $b_h>0$ (distinct first letters congruent modulo $2\cdot3^{h-1}$ give the same map modulo $3^h$). Since $|B_{r,d}-D\min(d,r+1)|\le\sum_{j\ge0}|b_j-D|$, division gives (2).

At full depth (1) identifies $s_d$ with the expected sum of the $d$ largest coordinates of the random posterior in Part I §§4–5. This gives $0<s_d<1$ and identifies $s_1$. Also $a_{d-1,d}=D$ since the score on at most $d$ coordinates is linear. The exponential bound on its distance from the limit gives $1-s_d\ll e^{-cd}$.

**A second boundary limit.** For fixed $d$ the constant $B_{r,d}+C_{r,d}$ has a limit as $r\to\infty$, with error $O_{A,d}((1+r)^{-A})$. To see this, replace the first $h$ residual inputs $G_{n-i}$ by $G$ in (5), and for the remaining rows use the $d$ largest values of $(b_0,\ldots,b_r)$ in decreasing order. Each of these order statistics converges faster than any power. Indeed for $r\ge2d$ there are already $d$ entries with indices at least $\lfloor r/2\rfloor$, and every subsequent entry differs from these by $O_A(r^{-A})$. So for fixed $h$ the score $V_{h,r,d}$ has a limit with error $O_A((h+d)r^{-A})$ by (4) and the list Lipschitz bound. Apply this to differences up to $h=r$ in the series and bound the rest uniformly by (13). This proves the assertion. It distinguishes full disclosure ($r=0$) from observing a growing prefix with a growing unseen remainder.

### 6. The whole posterior at full depth

The same argument gives a second term for more than list success. Let $P_n$ be the random posterior vector of $K$ with all trits observed, shifted to put the **actual** $K$ at zero. Let $R$ be its distributional limit in Part I. For every real test $F$ bounded by one and 1-Lipschitz in the sum norm on probability vectors on $\mathbb Z$,
$$
 M_n\,\mathbb E F(P_n)=D n\,\mathbb E F(R)+c_F+O_A((1+n)^{-A}), \tag{14}
$$
uniformly in $F$, with bounded $c_F$. Taking the supremum of the absolute expectation difference over this class defines the bounded Lipschitz distance. It is $O(1/n)$. The same expansion holds for the expected Shannon entropy in bits, with its own constant.

For (14) use the homogeneous score
$$
 \Phi(v)=\sum_i v_i F\left((v_{i+j}/|v|)_{j\in\mathbb Z}\right),
 \qquad |v|=\sum_i v_i,\qquad \Phi(0)=0.
$$
This score is invariant under translation and has Lipschitz constant at most three. Changing the weights costs at most $\|v-w\|_1$ and $|w|\cdot\|v/|v|-w/|w|\|_1\le 2\|v-w\|_1$ for positive masses. Its integrated value is the left side of (14), by conditioning on the observation. At full depth the terminal block has only one entry, so (10) holds through $j=h$ without any list argument. Equations (12)–(13) then give the expansion. Weak convergence from Part I identifies the slope.

For entropy put $\Phi(v)=|v| H(v/|v|)$, with the same zero convention. On at most $N$ coordinates one has, for $\epsilon=\|v-w\|_1$ and $L=|v|+|w|$,
$$
 |\Phi(v)-\Phi(w)|\le C(1+\log N)\sqrt{\epsilon L}.             \tag{15}
$$
Indeed, remove the coordinatewise minimum from each vector. Adding a remainder of mass $u$ to the common part contributes at most $u\log_2 N$ plus the entropy of the binary choice times the combined mass, by recording that choice as well. The contribution is nonnegative by concavity. Binary entropy at $x$ is $O(\sqrt x)$, giving (15). For an integral and a sum over branches the same bound holds with $\epsilon,L$ replaced by their respective totals, by Cauchy–Schwarz.

In (10) use (15) on the two regions separately, with $N=j+1$. The compared sequences have total integrated mass $O(j+1)$ even after summing over the branches, and the deleted mass is exponentially small. The result remains exponential. In (12) the square root and polynomial factors still give arbitrary inverse powers when $j=\lfloor h/2\rfloor$. This proves the asserted entropy expansion since Part I §5 gives convergence of the means. Thus (14) for entropy refers to the conditional entropy of $K$ given the full observation. Part IV returns to entropy with only some trits visible.

### 7. Finite tests

Run `python3 -B split_increments.py` from the supplement directory. The [script](supplement/split_increments.py) uses the [earlier transfer routines](supplement/split_recovery.py) and the standard library. See the [transcript](supplement/split_increments.txt).

At depths 1 through 5 exact arithmetic checks (7) separately on each output cell and tests the score enclosures for every observation depth and list size up to $n+1$. The tests of (9) cover all 70 triples $1\le h\le n\le5$, $1\le d\le n+1$. They compare forward exponent sums with the cyclic transfer, check the last group in (5), reconstruct the individual branches of each projected row and test (9) and the terminal cancellation pointwise or after integration as appropriate. For a fixed output depth $h$, first letters in one residue class modulo $2\cdot3^{h-1}$ induce proportional branch vectors. Summing that class before scoring is exact by homogeneity.

The larger computation uses integer lower approximations at scale $2^{84}$. Here are finite values rounded to eight decimals. The last three columns use the quotient in (3) at full depth.

| $h$ | One guess, ordinary probability | Difference, $d=1$ | Difference, $d=2$ | Difference, $d=3$ |
|---:|---:|---:|---:|---:|
| 5 | 0.41239981 | 0.25062395 | 0.38923633 | 0.56199133 |
| 8 | 0.36712205 | 0.25654517 | 0.39261752 | 0.51839356 |
| 10 | 0.35032845 | 0.26306014 | 0.39938871 | 0.50870264 |
| 11 | 0.34402376 | 0.26503083 | 0.40203070 | 0.50684525 |

At depth 11 with only the lowest five trits, the optimal one-guess probability is 0.23773509. The best two guesses give 0.38890622. The difference column for one guess is already nonmonotone between depths 4 and 7. Neither the theorem nor this table gives a numerical error bar for $s_1$.

**Rounding proof.** In units of the grid the transfer of power $p'=1,2$ follows the circuit of units modulo $3^j$ by $y\mapsto y/2$, using
$$
 v(y/2)=2^{-p'}(v(y)+3^{p'}\mathbf1_{y\equiv1\bmod3}g((y-1)/3)).
$$
The circuit length is $2\cdot3^{j-1}$ by $v_3(4^i-1)=1+v_3(i)$. Values on nonunits are zero. With a fixed nonnegative integer input, round down at every update. Repeated circuits starting at zero increase weakly and are bounded by the exact solution, so an integer fixed point is reached. The maximum error on the circuit satisfies $e_{\max}<1+2^{-p'}e_{\max}$. Thus it is less than two grid units.

Both transfers preserve the integral of a nonnegative input. The first-power density therefore has mean absolute error at most $2j$ grid units and is bounded in ordinary units by $2^j$ (the larger sum over one parity of exponents is two). Squaring and rounding down costs at most $j2^{j+2}+1$ grid units in mean. Applying $i$ more second-power transfers adds at most $2i$. Thus each unnormalised tail at depth $n$ has mean error at most $n2^{n+2}+1+2n$ grid units. Taking differences, clipping at zero, projecting and scoring cost at most twice the sum of the tail errors. The code checks all 650 unnormalised scores through $n=11$, including depth zero. For quotients it takes all four interval corners, allowing a negative lower endpoint in a difference.

## Part III. The cost of a long list

How many dates must we put on the list to make the probability of missing the split smaller than $2^{-m_1}$? Part I shows that every fixed list size has positive limiting error. Part II gives an exponential upper bound. For a lower bound we use one history to keep track of multiplicity and the other to make many different dates plausible at once.

### 1. Statements

The letters $e=1,2,\ldots$ have probabilities $2^{-e}$. Compose $F_e(y)=(3y+1)2^{-e}$ with the first letter outermost. After $n$ letters the residue modulo $3^n$ is independent of the starting point in $\mathbb Z_3$. Condition two independent words on equal residues. Let $K$ be their common initial length, including $K=n$ for identical words. Write $E_{n,d}$ for the smallest probability of missing $K$ with a list of $d$ dates chosen from $0,\ldots,n$ after observing the residue. Thus $E_{n,d}=1-S_{n,n,d}$ in the notation of Part II.

**Theorem 1 (collision).** Put
$$
 \kappa=\log_2 3,\quad H(a)=a\log a-(a-1)\log(a-1),\quad
 H_b(a)=H(a)/\log 2\quad(a>1).
$$
Let $y_*$ be the unique root $H_b(y_*)=\kappa$ in $(\kappa,2)$ and set $\alpha=2(y_*-\kappa)$. For every $1<x<\kappa$ we have
$$
 \liminf_{d\to\infty}\ \inf_{n\ge d} E_{n,d}^{1/d}
 \ \ge\ 2^{-J(x)},\qquad
 J(x)=\frac{\alpha}{\alpha+\kappa-x}\,(x-H_b(x)).                  \tag{1}
$$
In particular the lower limit exceeds $0.95264249$. Thus $1-s_d\ge0.95264249^d$ for all sufficiently large $d$, where $s_d$ is the limiting success with $d$ guesses. For a target miss probability $2^{-m_1}$ in the limiting experiment the lower limit of the required budget divided by $m_1$ exceeds $14.2871$ as $m_1\to\infty$. This uses the fixed-list convergence and positive limiting error from Part I §5. We give no explicit threshold for $d$. For finite $n$, guessing all $n+1$ dates succeeds trivially.

An exponential upper bound holds uniformly in $n$ even with a list of **consecutive** dates. Section 6 gives a rate in terms of an interaction moment. Thus the number of guesses in the limiting experiment grows linearly in the number of bits of confidence. The sharp base in (1) is open. Theorem 3 in §8 reduces the long-history question to a fixed ratio of length to budget.

**Theorem 2 (uniform noise after the common word).** Choose a date $i$ uniformly in $\{0,\ldots,n\}$. Draw $i$ shared letters independently with probabilities $3\cdot4^{-e}$ and apply their composition to an independent Haar point. Observe the first $n$ trits. Let $E^0_{n,d}$ be the optimal miss probability and $W^0_{n,d}$ the optimum for a single interval of $d$ dates. With $\kappa=\log_2 3$,
$$
 \rho=e^{H(\kappa)}/3=0.9465045768\ldots,\qquad
 \rho^d e^{-C d^{1/3}}\le E^0_{n,d}\le W^0_{n,d}
       \le C d^{-1/2}\rho^d\qquad (n\ge d\ge1).                         \tag{2}
$$
In particular both $d$th roots tend to $\rho$ uniformly. The exponent $-\log \rho$ is $(1-H_2(1/\kappa))\log 3$, where $H_2$ is binary entropy in bits. The same entropy occurs in [5]. Here it measures the cost of making a whole interval of dates hard to distinguish.

Given $K=i$ in the actual experiment, the first $i$ trits have exactly the law in Theorem 2. Subsequent trits in Theorem 1 carry information from the disagreement of the two histories. For the collision experiment the prior masses lie between $c/(n+1)$ and $C/(n+1)$ by Part II §2. Replacing just that prior by the uniform law can therefore change the optimal risk only by bounded factors. Replacing the trits after the common word by uniform noise changes the conditional laws themselves. In fact (1) and (2) show that the collision error exceeds even the one-window error under uniform noise by a factor growing exponentially in $d$, uniformly over $n\ge d$.

### 2. Rows of the experiment

Let $m$ denote Haar probability on $\mathbb Z_3$. Write $I_w=F_w(\mathbb Z_3)$ for the cylinder of a word of length $j$, $s_i$ for its first $i$ letters' sum, and $A_i=3^i2^{-s_i}$, with $A_0=1$, $A_w=A_j$. Define
$$
 L_e g=A_e\,1_{I_e}\,g\circ F_e^{-1},\qquad
 T_e g=A_e^2\,1_{I_e}\,g\circ F_e^{-1},\qquad L=\sum_e L_e,\quad T=\sum_e T_e
$$
where $A_e=3/2^e$ for a single letter. The products $L_w,T_w$ follow word order. Both sums preserve integrals, since the image of Haar has density $3^j1_{I_w}$ on a word. Put
$$
 f_j=L^j1,\quad t_j=T^j1,\quad M_j=\int f_j^2\,dm,\qquad
 G_0=1,\quad G_j=f_j^2-T(f_{j-1}^2)\quad(j\ge1).
$$
Here $G_j$ is the sum of **ordered** products of contributions with distinct first letters. For Theorem 1 the joint densities of the observation (lifted uniformly within its depth-$n$ cell) and the date, multiplied by $M_n$, are
$$
 p_i=T^i G_{n-i},\quad 0\le i\le n.                                  \tag{3}
$$
Indeed, the first $i$ common letters contribute their squared weights and the remaining words must disagree immediately unless $i=n$. Summing telescopes to $f_n^2$. The row $p_i$ has integral $b_{n-i}=\int G_{n-i}\,dm$ and its projection through trit $i$ is $b_{n-i}t_i$. Theorem 2 instead uses the rows $t_i$, of total mass $n+1$ together.

For a vector $v$ of nonnegative rows evaluated at one point let $D_d(v)$ be the sum left after deleting the $d$ largest coordinates. The risk is $\int D_d$ divided by the total mass. Two useful facts are
$$
 D_d(v+w)\ge D_d(v)+D_d(w),\qquad
 \int D_d((T^k v_i)_i)\,dm\ge\int D_d(v)\,dm.                         \tag{4}
$$
The first holds because any fixed choice of dates incurs at least the two separate minima. For the second, apply this to the branches $T_w$ and use homogeneity, or take the minimum after applying the positive operator. Disjoint blocks of dates also give a lower bound by adding the losses with a fresh budget $d$ in each block.

**Analytic inputs for the collision experiment.** We need $M_n\asymp n+1$ from Part II §2. Section 6 also uses $\sup_r\|G_r\|_p<\infty$ for some $p>1$. The numerical lower bound needs no such exponent. Theorem 2 requires neither input nor the uniform floor proved next.

### 3. What revealing one word can tell us

**A supply of alternative histories.** For $s\ge1$ let $H_{s,e}(y)$ be the sum defining $f_s(y)$ restricted to words whose first letter differs from $e$. We claim that for every ternary unit $y$,
$$
       f_s(y)\ge H_{s,e}(y)\ge c>0
                 \qquad(s\ge1,\ e\ge1).                         \tag{5}
$$
The constant can be taken at most one. For clarity we give the precise use of [6]. Equation (62) there has offset $F_w(0)=\sum_{j=1}^s A_j/3$. In a fixed unit cylinder, for every point $y$ and all sufficiently large $s$, Lemma 7, (76) with extra depth zero, gives at least
$$
         c_1 2^u 3^{-s}\Pr(e_1+\cdots+e_s=u)
$$
words of total $u$ reaching $y\bmod 3^s$ for every $|u-2s|\le2\sqrt s$. Dropping the bound on the real offset and the individual letter cap can only increase this count. Multiply by $3^s2^{-u}$ and sum. The window has probability at least $1/2$ by variance $2s$, giving a uniform positive lower bound for $f_s$ there.

As at the start of the proof of [6, Theorem 8], prepend a bounded letter. For an arbitrary unit $y$ the inverse points $(2^a y-1)/3$ for successive admissible letters run through an orbit of $z\mapsto4z+1$. Modulo $3^{h_0}$, where $h_0$ is the fixed cylinder depth, the period is $3^{h_0}$ since $v_3(4^l-1)=1+v_3(l)$. Two circuits give a letter $a\ne e$ of size at most $4\cdot3^{h_0}$ entering that cylinder. Retain the corresponding term with $f_{s-1}$ there. At bounded smaller depths choose a unit inverse image among the first three admissible letters at each step, excluding $e$ on the first step. This proves (5). In particular $G_s\ge c f_s\ge c^2$ on units for $s\ge1$ by summing ordered products.

**Comparison experiment.** Choose a uniform hidden date $i$, use the tilted law $3\cdot4^{-e}$ on its first $i$ letters and the ordinary law $2^{-e}$ afterwards. Reveal the entire word. Against the ordinary word law its likelihood for date $i$ is $A_i$. Hence its optimal list error is $B_{n,d}=\mathbb E D_d(A_0,\ldots,A_n)/(n+1)$ under ordinary expectation. We will show
$$
 E_{n,d}\gg B_{n,d}\asymp
          \frac{n-d+1}{n+1}\,d^{-3/2}\rho^d\qquad(n\ge d\ge1).   \tag{6}
$$
This gives a direct lower bound at every length. The matching estimate for $B_{n,d}$ explains why a different comparison is needed for (1).

Fix the whole first word $w$, a point $z\in I_w$ and its inverse points $z_i$ after the first $i$ letters. On this cylinder its contribution to (3) is
$$
 p_i^w(z)=A_n A_i
 \begin{cases}
 H_{n-i,e_{i+1}}(z_i),&i<n,\\
 1,&i=n .
 \end{cases}
$$
Off the cylinder set this to zero. The second history shares exactly the indicated prefix, so every ordered pair is counted once. For $i<n$ the suffix makes $z_i$ a unit. Thus (4), (5) and monotone convergence give
$$
 M_n E_{n,d}\ge\sum_w\int D_d(p^w)\,dm
    \ge c\sum_w3^{-n}A_n D_d(A_0,\ldots,A_n)=c(n+1)B_{n,d}.
$$
The identity uses the ordinary probability $3^{-n}A_n$ of the word.

**Counting overlapping starts.** Whenever $A_{i+j}>A_i$ for $1\le j\le d$, date $i$ must be missed in the revealed-word problem. Count every such start, using independent increments and $\mathbb E A_i=1$. With $s=\lfloor\kappa d\rfloor$ this gives
$$
 (n+1)B_{n,d}\ge(n-d+1)\Pr(A_1,\ldots,A_d>1)
          \ge(n-d+1)\frac{2^{-s}}d\binom{s-1}{d-1}.             \tag{7}
$$
Indeed rotate each composition of $s$ into $d$ positive terms to begin just after a maximum of $\sum_{j\le k}e_j-\kappa k$ over $0\le k<d$. The final excess is negative. All subsequent excesses are strictly negative, including across the wrap, by irrationality. At most $d$ words yield any one rotation. Stirling gives the lower estimate of (6).

**The upper estimate in the revealed-word problem.** Put $X=\log 3-e\log 2$. At date $i$ the tilt by $A_i$ changes the preceding letters to probabilities $3\cdot4^{-e}$. The number of earlier gains exceeding $A_i$ is the number of positive partial sums when reading the preceding $i$ increments backwards with sign reversed. The number of later gains exceeding $A_i$ is the corresponding count in the following $n-i$ ordinary increments. Write $N^-_i,N^+_{n-i}$ for the two independent counts, with the superscripts denoting the reversed tilted walk and the forward ordinary walk. Therefore
$$
 (n+1)B_{n,d}
       =\sum_{i=0}^n\Pr(N^-_i+N^+_{n-i}\ge d).                  \tag{8}
$$

For either walk and $0\le k\le l$,
$$
                   \Pr(N_l=k)\ll (1+k)^{-3/2}\rho^k.            \tag{8a}
$$

**Rearranging increments.** Mark each increment by the sign of the partial sum at its end. The subsequence marked positive has strictly positive partial sums in original order, and the negative subsequence has strictly negative partial sums. Indeed when a positive step is appended to its group, the other group's sum is nonpositive and their total is positive. The negative case is identical with signs reversed. Reverse the order of the positive group and append the negative group in its original order. The new walk attains its unique maximum at time $N_l$. The operation is injective. The time of the maximum gives the two pieces. Undo the reversal and reconstruct the original from the end, using the sign of the remaining total to determine the group from which to remove the last increment. A nonempty partial sum cannot be zero. Word probabilities are preserved by permutation. Thus $\Pr(N_l=k)$ is at most the probability of staying strictly positive for $k$ steps, by reading the first $k$ increments of the rearranged word backwards from the maximum. This is the usual occupation-time and maximum-time correspondence.

**Bounding positive survival.** Use the centred exponent law $P_0(e)=(2^{q_0}-1)2^{-q_0 e}$ where $q_0=\log_2(\kappa/(\kappa-1))\in(1,2)$. Its mean exponent is $\kappa$. For a path of $k$ steps ending at signed height $x$, the likelihood relative to the centred law is $\rho^k e^{-\alpha x}$ with $\alpha=q_0-1$ for the ordinary walk and $\alpha=2-q_0$ for the reversed tilted walk. This follows by multiplying the geometric probabilities, using $3^{q_0-1}/(2^{q_0}-1)=\rho$. Both exponents are positive.

We give the needed centred estimates for either sign of $X$. From height $y\ge0$, survival above zero for $k$ steps costs at most $C(1+y)/\sqrt k$ in probability. For $y< H=\sqrt k$ stop at the first exit from $[0,H)$. A sufficiently long run of the same step forces exit with positive probability, so the stopping time has a geometric tail for fixed $H$. Overshoots on both sides have uniformly bounded first and second moments conditional on the exit side, by boundedness on one side and geometric memorylessness on the other. The stopped mean gives upper exit probability at most $(y+C)/H$. The stopped square martingale then gives mean exit time $O((1+y)H)$, using the upper exit probability to bound the second moment at exit. Markov's inequality proves the survival estimate. Larger $y$ are immediate. The largest atom after $k$ steps is $O(k^{-1/2})$ by the negative binomial mass formula and Stirling's formula.

For a prescribed positive final height $x$ split the $k$ steps into three pieces of comparable length. The first must survive from zero. The last, reversed with signs changed, must survive from $x$, allowing equality at zero. Given both outer pieces the middle must attain one specified displacement. Independence and the preceding estimates give probability $O((1+x)k^{-3/2})$ under the centred law. Sum with weights $\rho^k e^{-\alpha x}$ on the positive lattice of spacing $\log 2$, absorbing $k<3$ in the constant. This proves (8a).

Finally fix counts $a,b\ge0$ with $a+b=s\ge d$. In (8) only $a\le i\le n-b$ can contribute, at most $n-d+1$ indices. The convolution of $(1+k)^{-3/2}$ with itself is $O((1+s)^{-3/2})$ by splitting at the midpoint. Summation over $s\ge d$ costs $O((1+d)^{-3/2}\rho^d)$ by the geometric factor. This proves the upper estimate in (6). The first inequality of (6) only gives a lower bound for the collision error.

### 4. A rising prefix and a declining continuation

Allow the gain to rise substantially before it falls. A large gain at an intermediate date gives the first history enough mass to support **every earlier split** by a different continuation of the second history. Later splits can use the squared gain of their shared prefix. It therefore suffices to keep the gain above the square root of its intermediate value in the second stretch. To profit from this we must count the **distinct residues** of many declining continuations, despite collisions among them.

**How many residues do fixed-total blocks reach?**

Put $Q=3^k$. Use a fixed alphabet of $M$ distinct words of length $k$, all with the same exponent sum $s$. Concatenate $j$ blocks. Let $N_j$ be the number of distinct images modulo $Q^j$. We prove
$$
             \lim_{j\to\infty}\frac{\log_2 N_j}{j}
                         =\min(\log_2 M,\log_2 Q).                \tag{9}
$$
The stationary entropy theorem of [8, Theorem 7], attributed there also to Bobčík, already implies the growth rate in (9). Indeed concatenate independent uniform blocks in both directions and randomise the phase uniformly over $k$ positions. The resulting letter process is stationary and ergodic, since the $k$-fold shift is ergodic on each phase and the shift cycles them. Its entropy rate in bits is $(\log_2 M)/k$. At depth $kj$ each phase has output entropy at most $j\min(\log_2 M,\log_2 Q)+O_k(1)$ by counting its at most $j+1$ blocks. Mixing phases adds at most $\log_2 k$ bits. Theorem 7 gives this upper rate for the mixture, so each phase attains it, including the aligned phase whose entropy is at most $\log_2 N_j$. We give the direct block argument to keep the dependence on fixed totals visible.

The proof of (9) follows the strategy of entropy growth under convolution for self-similar measures on the real line [7]. Here the gain comes from strict concavity on a finite cyclic group. The use of two adjacent blocks in the argument handles the proper subgroups of a cyclic group of order $3^k$.

**Separation at a finer precision.** The maps are $z\mapsto c_w+\lambda z$, with the same $\lambda=Q/2^s$. For a concatenation $w$ of $j$ blocks, put $s_i=\sum_{l\le i}e_l$. The integer
$$
 2^{sj}c_w=\sum_{i=1}^{kj}3^{i-1}2^{sj-s_i}
$$
determines the word. Subtract the last term and take the 2-adic valuation to recover the last letter, divide out its power of two and continue. The length and total determine the remaining first letter. The displayed integer is bounded by $kj\,Q^j 2^{sj}$. Fix an integer $C>1+s/\log_2 Q$. For all sufficiently large $j$ the offsets are distinct modulo $Q^{Cj}$ since their denominators are units and the positive numerators are smaller than that modulus.

**Entropy increments.** Choose independent uniform blocks. Write $\nu$ for the law of the infinite output $X$ on $\mathbb Z_3$, so
$$
           X=\Delta+\lambda X',\qquad \Delta\ \text{uniform on the offsets},
           \quad X'\sim\nu\ \text{independent of }\Delta .
$$
For a law $\xi$, let $\mathcal H_t(\xi)$ be the Shannon entropy of the residue modulo $Q^t$ and $\gamma_t(\xi)=\mathcal H_{t+1}(\xi)-\mathcal H_t(\xi)$. Put $\beta=\log_2 Q$. The $\gamma_t(\nu)$ increase weakly with $t$. Conditioning also on $\Delta$ when predicting block $t+2$ from the first $t+1$ blocks gives exactly $\gamma_t(\nu)$, since subtracting the offset and dividing by $\lambda$ identifies the corresponding residue classes. Thus $\mathcal H_j(\nu)/j\to \gamma=\lim \gamma_t(\nu)$ and $\gamma\le\min(\beta,\log_2 M)$.

Suppose $\gamma<\min(\beta,\log_2 M)$. Write
$$
 X=Z_j+\lambda^j X',\qquad Z_j=\sum_{a=0}^{j-1}\lambda^a\Delta_{a+1}.
$$
Given $X\bmod Q^j=z$ in standard representatives, the same condition holds on $Z_j$. Denote the conditional law of $(Z_j-z)/\lambda^j$ by $\eta_z$. The tail $X'$ remains independent. With $L=(C-1)j$ we obtain
$$
\begin{aligned}
 \mathbb E_z \mathcal H_L(\eta_z)&=j\log_2 M-\mathcal H_j(\nu),\\
 \mathbb E_z\big[\mathcal H_L(\eta_z*\nu)-\mathcal H_L(\nu)\big]
     &=\mathcal H_{j+L}(\nu)-\mathcal H_j(\nu)-\mathcal H_L(\nu)=o(L).                      \tag{10}
\end{aligned}
$$
The first identity uses separation modulo $Q^{j+L}$. In the second, subtraction and division simply relabel the descendants of each $z$. The first line is bounded below by $\delta L$ for some $\delta>0$ and all large $j$.

**Entropy gain.** We show why these lines are incompatible. For independent variables with laws $\eta,\nu$, condition on both residues modulo $Q^t$. Above them the next $b$ blocks of the sum have distribution, up to a carry translation, equal to the convolution of the two conditional distributions on $\mathbb Z/Q^b\mathbb Z$. Conditioning on both residues can only reduce the entropy relative to conditioning on the residue of the sum. Convolution on the finite group cannot decrease entropy, by concavity applied to a mixture of translates. In particular
$$
                     e_t=\gamma_t(\eta*\nu)-\gamma_t(\nu)\ge0 .
$$
For $b=2$, $e_t+e_{t+1}$ is at least the mean entropy gain on the two conditional blocks. The prefix of the sum is a function of the two separate prefixes, so conditioning on the latter gives the lower bound.

On $\mathbb Z/Q^2\mathbb Z$, take independent laws $P,R$. If $P$ has first-block entropy at least $\delta/2$, and the second block of $R$ conditioned on its first has entropy at most $\beta-(\beta-\gamma)/2$, then
$$
                   \mathcal H(P*R)-\mathcal H(R)\ge\varepsilon_0>0
$$
uniformly for these laws. Equality to zero would force all translates of $R$ by the support of $P$ to coincide by strict concavity. Two support points differ by an element nonzero modulo $Q$. The subgroup generated by that difference contains all multiples of $Q$ because $Q$ is a power of three. Invariance would make the second block uniform given the first. Compactness gives the stated positive minimum.

Take $t$ uniformly from $0,\ldots,L-2$, $z$ with its law in (10) and independent prefixes from $\eta_z$ and $\nu$ given $t,z$. Let $P,R$ be the two conditional laws just described. The expected first-block entropy of $P$ is at least $(\delta L-\beta)/(L-1)$ by (10), hence at least $3\delta/4$ for large $j$. So the first entropy condition holds with probability at least $\delta/(4\beta)$. For **each** $t$ the expected second-block entropy of $R$ given its first is $\gamma_{t+1}(\nu)\le \gamma$. Consequently the second condition has probability at least $(\beta-\gamma)/(2\beta)$ at every $t$, independently of $z$ and the prefix of $\eta_z$. The mean gain is bounded away from zero. Summing the estimates for $e_t+e_{t+1}$ counts each nonnegative $e_t$ at most twice. This forces the second line of (10) to be at least a positive multiple of $L$, a contradiction.

Thus $\gamma=\min(\beta,\log_2 M)$. Finally $\mathcal H_j(\nu)\le\log_2 N_j\le j\min(\beta,\log_2 M)$ proves (9).

**Simultaneous weight at all split dates.** In (3) write $p_i^{(N)}$ for the rows at horizon $N$. Fix a word $w$ of length $d$, an intermediate time $0<\tau<d$ and $N\ge d$. Write $A_i$ for its successive gains, $A_0=1$. Consider an observation $z=F_w(u)$ for any unit $u$. Its inverse points $z_i$ after the first $i$ letters are all units for $0\le i\le d$. Then
$$
 p_i^{(N)}(z)\ \ge\
 \begin{cases}
     c^2 A_i A_\tau,&0\le i<\tau,\\
     c^2 A_i^2,& \tau\le i\le d .
 \end{cases}                                                     \tag{11}
$$
Indeed, for $i<\tau$, retain the term for the indicated first $i$ shared letters in $T^i$. In $G_{N-i}(z_i)$ keep the first continuation following letters $i+1,\ldots,\tau$ and then **all** possible completions. Their density is $(A_\tau/A_i) f_{N-\tau}(z_\tau)$. The second continuation is free except for avoiding letter $e_{i+1}$ at its start, giving density at least $c$. Multiplication by $A_i^2$ proves the first line. For $i\ge \tau$ use the same prefix term and the pointwise lower bound for $G_{N-i}$, including $G_0=1$. The argument imposes no condition on $N-d$.

**Joining two fixed-total families.**

Choose rational $1<x<\kappa<y<2$. Put $a=\kappa-x>0$, $v=y-\kappa>0$ and $\omega=2v/(a+2v)$. Choose a common block length $k$ so $kx,ky$ are integers. For each slope $z=x,y$ use **all** blocks of length $k$ with exponent sum $kz$. Define
$$
 \sigma_k(z)=\frac1k\min\left(\log_2\binom{kz-1}{k-1},k\kappa\right).
$$
By (9) their concatenations to length $b$ through multiples of $k$ occupy $2^{b \sigma_k(z)+o(b)}$ distinct depth-$b$ cells for fixed $k$.

For all sufficiently large $d$ take
$$
 \tau=k\lceil \omega d/k\rceil,\qquad
 r=k\lfloor(d-\tau)/k\rfloor,\qquad \ell=d-\tau-r .
$$
Use $\tau$ letters from the first family, $r$ from the second and $\ell<k$ copies of the letter one. For each occupied prefix cell choose one representative word. Within that cell distinct depth-$r$ suffix cells stay distinct through depth $\tau+r$ because the chosen prefix is an affine bijection onto its cell with scale $3^{-\tau}$ in the ternary metric. Appending the remaining letters preserves distinctness. This gives
$$
              2^{\tau \sigma_k(x)+r \sigma_k(y)+o(d)}
$$
distinct depth-$d$ cells. In each, keep the image of the units under the chosen whole word. Its Haar mass is $(2/3)3^{-d}$.

At complete blocks the gain first multiplies by $2^{ka}$ per block and then by $2^{-kv}$. Within a block the change relative to its start is bounded above and below by constants depending on the fixed families. Thus $A_\tau=2^{a\tau}$, $A_i\gg_k1$ before $\tau$, and $A_i\gg_k2^{a\tau-vr}$ thereafter, with the fixed slopes implicit. Since $a\tau\ge2vr$, (11) gives a lower bound of order $2^{a\tau}$ for **every** row $0,\ldots,d$ on the selected subcells. Consequently, uniformly for $N\ge d$,
$$
 \int \min_{0\le i\le d}p_i^{(N)}\,dm
 \ \ge\ 2^{-dJ_k+o(d)},\quad
 J_k=\omega(x-\sigma_k(x))+(1-\omega)(\kappa-\sigma_k(y)).                 \tag{11a}
$$
We used $\tau/d\to\omega$, $r/d\to1-\omega$ and $\kappa-a=x$.

For general $n\ge d$, split the dates into disjoint consecutive blocks of $d+1$ and ignore the remainder. Any list of size $d$ must miss at least the minimum on each full block. For a block beginning at $b$ its rows are $T^b p_i^{(n-b)}$ for $0\le i\le d$. The minimum is at least $T^b$ applied to the minimum, and $T$ preserves integrals. There are at least $(n+1)/(2(d+1))$ full blocks. Divide by $M_n\ll n+1$. The polynomial loss disappears under $d$th roots, giving the lower base $2^{-J_k}$.

Take $d\to\infty$ **first**, then let $k$ increase through eligible multiples. Stirling gives $\sigma_k(z)\to\min(H_b(z),\kappa)$. Since $H_b$ is strictly increasing with $H_b(\kappa)<\kappa$, take $y$ down to $y_*$ through rationals above it and use continuity in $x$. This proves (1).

**Numerical certificate.** One can stop at the rational pair
$$
                 x=1.48431,\qquad y=1.64179413.
$$
The [integer and rational checks](supplement/crest.py) give $H_b(y)>\kappa$ and
$$
       \omega(x-H_b(x)) < 0.06999319648
           < -\log_2(0.95264249),\qquad
       14.2871\,\omega(x-H_b(x))<1 .
$$
The logarithm bounds use the first 45 terms of the odd-power series for the natural log in $z=(x-1)/(x+1)$, with residual at most $2|z|^{91}/(91(1-z^2))$, and division by the corresponding bounds for $\log 2$ in natural units. The margins are small. The excess of $H_b(y)$ over $\kappa$ is about $1.25\times10^{-8}$ and the rate is within $6\times10^{-12}$ of its displayed upper bound. The rational bounds certify the inequalities before rounding. The weaker base $0.95264$ also suffices for separation. No numerical onset is claimed.

### 5. How well can we compare two dates?

Here we prove a uniform estimate for the experiment with Haar noise. Its main difficulty is that the shared word itself is hidden. In the following argument $i$ is arbitrary and $j=i+l$ with $l\ge1$. All tests use at most $j$ trits.

**Multiplicity of an observed word.** Sample $i$ letters with law $P_*(e)=3\cdot4^{-e}$ and let $x$ be any point of their cylinder. Then, for $0<s<1/2$,
$$
             \sup_{i\ge0}\ \mathbb E_*
              \left(\frac{t_i(x)}{A_i^2}\right)^s <\infty.           \tag{12}
$$
This can also be deduced from the reversed correction in [3, §8], using $t_i\le f_i^2$. Here is an elementary finite proof.

In each depth-$i$ cell let $N_g$ count the words of length $i$ with that cylinder and multiplier $g$. Their real offsets are $c_w=F_w(0)=\sum_{k=1}^i A_k/3$. For fixed $g$, the offsets are spaced by at least $g$. Indeed at fixed total $s_i$ the integer $2^{s_i}c_w=\sum_{k=1}^i 3^{k-1}2^{s_i-s_k}$ determines the word. Subtract the last term and take the 2-adic valuation, then repeat. Congruent offsets give numerators congruent modulo $3^i$. This is the spacing argument in [5].

Choose $s/(1-s)<\gamma<1$. Put $U=\sum_g g^2 N_g^{1+\gamma}$. By spacing, within one group $N_g^{1+\gamma}\ll\sum_w(1+c_w/g)^\gamma$. Thus
$$
 \int U\,dm\ll \mathbb E_* (1+c_w/A_i)^\gamma\ll1.
$$
For the last bound, reverse the word in $c_w/A_i$ and sum the fractional moments of the reciprocals of the successive gains. Indeed $c_w/A_i$ is one third of the sum of those reciprocals for lengths $0$ through $i-1$, and the $\gamma$th power is subadditive. The expectations form a geometric series with ratio
$\lambda_{2-\gamma}<1$, where $\lambda_q=3^{q-1}/(2^q-1)$. Indeed $\mathbb E_* A_1^{-\gamma}=\lambda_{2-\gamma}$, and $\log\lambda_q$ is strictly convex with zeros at 1 and 2.

Whenever $N_g>0$ we have $g\le\sqrt U$ and $N_g\le (U/g^2)^{1/(1+\gamma)}$. Since the gains form a subset of a dyadic progression and $2-2s-2/(1+\gamma)>0$,
$$
          \sum_g g^{2-2s}N_g\ll U^{1-s}.
$$
Multiply by $t_i^s\le U^s$ and integrate. The result on the left is precisely the expectation in (12), since a word has probability $3^{-i}g^2$. This includes $i=0$ directly.

**A family of tests.** Let $q_0=\log_2(\kappa/(\kappa-1))$, the unique minimiser of $\lambda_q$. For $q_0\le q<2$ define
$$
 u=(\log\lambda_q)'=\log 3-\frac{\log 2}{1-2^{-q}},
 \quad s=(2-q)/2,\qquad
 I(u)=-\log\lambda_q-(2-q)u .
$$
Here $0\le u<\mu=\log3-\frac43\log2$, $0<s<1/2$ and $I(u)>0$ by strict convexity. At $q=q_0$, $u=0$ and $\lambda_{q_0}=e^{H(\kappa)}/3=\rho$.

Choose $j$ over $i$ when $t_j>e^{2ul}t_i$, otherwise choose $i$. Denote probability with density $t_k$ by $\mathbb P_k^0$. Uniformly in $i,l$, for fixed $q$,
$$
 \begin{aligned}
 \mathbb P_j^0(\text{choose }i)&\ll_q l^{-1/2}e^{-l I(u)},\\
 \mathbb P_i^0(\text{choose }j)&\ll_q l^{-1/2}e^{-l (I(u)+2u)} .
 \end{aligned}                                                       \tag{13}
$$

To see this, sample $j$ letters under $P_*$. Put $Z=t_i/A_i^2$ and let $S$ be the log gain of the last $l$ letters. Under this sampling $t_j$ and $t_i$ are positive. The ratio $V=t_j/t_i$ is at least $e^{2S}/Z$, since the actual word alone contributes its squared gain. The first $i$ trits determine $t_i$, so $Z$ is independent of the last $l$ letters. With $P_q(e)=(2^q-1)2^{-qe}$, the density of $P_*^{\otimes l}$ relative to $P_q^{\otimes l}$ is $\lambda_q^l e^{(2-q)S}$. Under $P_q$ each atom of $S$ has mass $O_q(l^{-1/2})$. For instance the sum of letters has mass
$\binom{k-1}{l-1}(1-2^{-q})^l 2^{-q(k-l)}$ at $k\ge l$. Consecutive ratios put a mode at $l/(1-2^{-q})+O_q(1)$ and Stirling gives the bound.

For any real $z$, sum the geometric weights on the lattice of spacing $\log2$ through $S\le ul+(z+\log Z)/2$. Averaging by (12) gives
$$
     \mathbb P_j^0(V\le e^{2ul+z})
          \ll_q l^{-1/2} e^{-lI(u)}e^{s z}.                         \tag{14}
$$
This proves the first inequality of (13). On the event $t_j>e^{2ul}t_i$, the earlier law has density $1/V$ relative to the later law. Partition $\log V-2ul$ into intervals $(k,k+1]$ for integers $k\ge0$. Use (14) at $z=k+1$ and multiply by $e^{-2ul-k}$. The resulting series converges. This proves (13).

### 6. One interval works, even conditional on the true date

Start with $[0,n]$. Compare the two endpoints by the test in §5 and delete the losing endpoint. Repeat until $d$ dates remain. When the true date $i$ is deleted it must have lost a comparison against some date at distance at least $d$. For each distance there are at most two such opponents. All the pair tests are defined on the original observation, so a union bound suffices even though the pairs are selected adaptively.

For Theorem 2 take $u=0$. Summing (13) gives the upper bound in (2), **conditional on any true date**. The rule uses only the known likelihoods $t_k$, with no posterior computation involving $G_r$.

For Theorem 1 put $\theta=1-1/p$ with $p$ from §2. The row masses $b_r$ are bounded above and bounded away from zero. Indeed $b_r\to D>0$ by the interaction estimate and each finite mass is positive (different first letters congruent modulo $2\cdot3^{r-1}$ give identical maps at depth $r\ge1$). The late-date error in (13) is unchanged because that test uses only the first $j$ trits. For the early date draw the same first $i$ letters and change the Haar residual distribution to density $G_{n-i}/b_{n-i}$. Hölder raises the second bound in (13) to the power $\theta$ at a cost of at most $\sup_r\|G_r\|_p/\inf_r b_r$. This ratio enters the implied constant below. Consequently for every true date the conditional miss probability of this interval rule is
$$
 \ll_{p,q} d^{-\theta/2}
 \exp\{-d\min(I(u),\theta(I(u)+2u))\}.                              \tag{15}
$$
The best of these exponents occurs at the unique $0<u<\mu$ with $I(u)=2(p-1)u$. Indeed $I'(u)=q-2<0$, $(I(u)+2u)'=q>0$ and $I(\mu)=0$ by continuous extension. No numerical value of $p$ is assumed.

Taking $q=q_0$ gives a rule that requires no knowledge of $p$. In particular for the collision experiment the lower bound (1) also applies to the minimax miss probability (worst true date), since a maximum dominates the prior average. For the uniform-noise experiment (2) gives the **same sharp base for average and worst-date risk**, with arbitrary lists or consecutive intervals.

### 7. A whole interval of plausible dates with Haar noise

It suffices first to bound $\int\min_{0\le i\le d} t_i\,dm$. Use the law $P_{q_0}$ from §5. Under it the increments of $S_i=\log A_i$ are centred, with positive finite variance. Put $w=d^{1/3}$. Then
$$
     P_{q_0}\{\max_{i\le d}|S_i|\le w\}\ \ge\ e^{-C w} .            \tag{16}
$$
Here are details to control both sides of the strip. Take blocks of length $\lfloor c w^2\rfloor$ with small fixed $c>0$. Starting in $[-w/4,w/4]$, demand a displacement in $[-w/4,0]$ for a nonnegative start and $[0,w/4]$ otherwise. By the central limit theorem this costs a probability bounded below by $1/3$ for sufficiently small $c$ and large $w$. The probability of moving more than $w/2$ from the starting point anywhere in the block is below $1/6$ by the second-moment maximal inequality. Thus with probability at least $1/6$ the walk stays in the strip and returns to the central interval. Repeat for $O(w)$ blocks, extending the last block to full length. This proves (16) for large $d$. For smaller $d$ one can follow the integer partial sums $\lfloor i\kappa\rfloor$, which give $0\le S_i<\log 2$.

Each word in this event has probability
$$
          3^{-d}\rho^{-d} A_d^{q_0}\le 3^{-d}\rho^{-d}e^{q_0 w}.
$$
Hence there are at least $3^d \rho^d e^{-Cw}$ such words. The total exponent has $O(1+w)$ choices. Within one cylinder and one total the offsets are spaced by at least $e^{-w}$, and all lie in $[0,de^w/3]$. Thus at most $O((1+w)(1+de^{2w}))$ selected words occupy a cell. The union of the cells has Haar measure at least $\rho^d e^{-C'w}$. On it **every** $t_i$, $0\le i\le d$, is at least $e^{-2w}$ from the corresponding prefix of a single witness. It follows that
$$
                   \int\min_{0\le i\le d} t_i\,dm
                         \ge \rho^d e^{-C'' d^{1/3}}.                   \tag{17}
$$

Now take disjoint blocks of $d+1$ dates. On the first such block the best list must pay the minimum in (17). On each later block it pays at least the same integral by (4). Dividing by $n+1$ loses a factor of at most $2(d+1)$, absorbed by increasing the constant. This proves (2).

The upper bound tests only two dates at a time. The lower bound forces all $d+1$ dates to be plausible at one observation, which is essential when a list may skip arbitrary dates.

### 8. How much history determines the exponential rate?

The additive expansion of Part II can have an error larger than the miss probability. For the exponential rate we can instead compare misses at two lengths directly. Write $E_{\infty,d}=1-s_d$.

**Theorem 3.** For absolute $c,C,\beta>0$, every $\epsilon>0$ and all $\infty\ge n\ge l\ge d\ge1$ with $l$ finite,
$$
 c E_{l,d}\le E_{n,d}\le C_\epsilon 2^{\epsilon l}E_{l,d}
                            +C2^{-\beta l}.                       \tag{18}
$$
In particular $\inf_{n\ge d}E_{n,d}\asymp E_{d,d}$ and $\sup_{n\ge d}E_{n,d}\asymp E_{\infty,d}$. For any sufficiently large fixed $A$, put $l=\lceil A d\rceil$. Then
$$
 \lim_{d\to\infty}\ \sup_{l\le n\le\infty}
      \frac1d\left|\log_2\frac{E_{n,d}}{E_{l,d}}\right|=0.       \tag{19}
$$
Thus the upper and lower exponential rates for long histories can both be read off at a fixed ratio of length to budget, even if they differ. We do not obtain an effective threshold for $A$.

**Extending rows.** For $h\ge1$ and $r\ge0$ we have $f_{h+r}\ge a f_h$ and $G_{h+r}\ge b G_h$ for absolute $a,b>0$. Indeed (5) bounds $f_{1+r}$ below on the units and $f_1$ is bounded and vanishes elsewhere. Apply $L^{h-1}$. For $h\ge2$ compare the two factors in each ordered cross term of $G_h$ using the first bound at depth $h-1$. At $h=1$ use boundedness of $G_1$ and the floor following (5). Decrease $b$ so that $G_r\ge b1_{\mathbb Z_3^\times}$ for all $r\ge0$ as well.

Let $\Pi_h$ average on cells of depth $h$. Uniformly for $h,r\ge0$,
$$
 \Pi_h G_{h+r}\le M_r G_h,\qquad
 \Pi_h G_{h+r}\le C_\epsilon 2^{\epsilon h}G_h.                  \tag{20}
$$
For the first inequality expand the cross terms by their two length-$h$ prefixes with different first letters. On the common cell the two extra factors are $f_r$ at inverse points which separately have Haar law. Cauchy–Schwarz bounds the mean product by $M_r$. At $h=0$ integrate $G_r\le f_r^2$. For the second inequality use the first up to $R=\lceil 2^{\epsilon h}\rceil$, since $M_R\ll R+1$. For $r>R$, Part II (4) bounds the difference of the two projections for $r,R$ in supremum norm by $O_B(3^h R^{-B})$. Take $B>(\log_2 3)/\epsilon$ and absorb this bounded error using the floor on units. Both projections vanish off the units for $h\ge1$ and $G_0=1$.

Write $p_j^{(n)}$ for (3) at length $n$. By the affine bijection of cells, for $0\le j\le l\le n$,
$$
 \Pi_l p_j^{(n)}=T^j\Pi_{l-j}G_{n-j}
            \le C_\epsilon 2^{\epsilon l}p_j^{(l)}.             \tag{21}
$$

**Lower comparison.** Restrict to dates $0,\ldots,l$. Before $l$ the longer rows dominate $b$ times the shorter rows. At the terminal date they dominate $bT^l1_{\mathbb Z_3^\times}$. Put $\omega=T^l1_{\mathbb Z_3^\times}/t_l$ where $t_l>0$ and $2/3$ elsewhere. Then $0\le\omega\le1$ and $\Pi_l\omega=2/3$ by conditional Haar measure at every inverse point. Thus the whole vector dominates $b\omega$ times the shorter vector, which is constant on each depth-$l$ cell. The longer vector therefore has integrated loss at least $(2b/3)M_l E_{l,d}$.

Partition the dates into blocks of $l+1$, dropping a final remainder. For the block starting at $s$ apply the comparison at length $n-s$ and then apply $T^s$ to the rows. By (4) the integrated loss cannot decrease and we may sum over blocks. There are at least $(n+1)/(2(l+1))$ full blocks. Divide by $M_n\asymp n+1$ to get the lower bound in (18).

**Upper comparison.** Take $l\ge5$ and $a_0=\lfloor l/5\rfloor$. Apply the interval rule of §6 with budget $a_0$. With conditional error $O(2^{-\eta a_0})$ at each date, the left endpoint $J$ satisfies $|J-K|<a_0$. Set
$$
 s=\min(n-l,\max(0,a_0\lfloor J/a_0\rfloor-2a_0)).
$$
On success $s\le K\le s+l$ and either $s=0$ or $K\ge s+a_0$. Indeed before clipping the start lies between $a_0$ and $4a_0$ positions behind $K$. Clipping up to zero preserves the upper endpoint inequality. Clipping down to $n-l$ places the upper endpoint at $n$.

For a fixed such $s>0$ decode the first $s$ letters in succession, using the first $s+a_0$ trits. Given $K=i\ge s+a_0$, the genuine residual after $j<s$ shared letters has the experiment of length $n-j$ given date $i-j$. Apply Part II (8) with $s+a_0-j$ trits to this genuine residual. Summing over first errors gives $O(2^{-\eta a_0})$, decreasing $\eta>0$ if needed. For fixed $i$ the range $|J-i|<a_0$ meets at most three blocks of length $a_0$, hence gives at most three starts. A union bound suffices, without conditioning on the selected start or on successful decoding.

Use the optimal length-$l$ list on the first $l$ residual trits and shift its dates by $s$. For each possible fixed start analyse this rule with the true prefix, dropping the requirements of selection and correct decoding. For dates $s,\ldots,s+l$ its residual rows are $p_j^{(n-s)}/M_n$, $0\le j\le l$, since the probabilities of the shared prefix sum to one. By (21) the error from this start is at most $C_\epsilon 2^{\epsilon l}M_l E_{l,d}/M_n$. Summing over at most $\lfloor n/a_0\rfloor+2$ starts gives the multiplicative term in (18). The additive term comes entirely from the two preliminary rules, so $\beta$ is independent of $\epsilon$. Enlarge $C$ for $l<5$.

Pass to the fixed-budget limit of Part II to include infinite histories. The lower comparison gives the two extrema up to constant factors. By (1), $E_{l,d}\ge 0.95264249^d$ for all large $d$. Take $\beta A>-\log_2(0.95264249)$ with $A\ge1$. The additive term is negligible. The upper logarithmic discrepancy divided by $d$ is at most $\epsilon A+o(1)$ and the reverse discrepancy is $O(1/d)$. Send $\epsilon$ to zero to prove (19).

### 9. Checks, dependencies and remaining question

The [finite checks](supplement/split_exponent.py) use exact rational transfers through depth five for the two sets of rows, their projections, the rotation count, multiplicity of the first words and the interval bound. For $d=n=5$ the two exact miss probabilities rounded to ten decimals are $0.0260305487$ for collisions and $0.0264282264$ with uniform noise. These finite values do not approximate the limiting bases. The [rank checks](supplement/ranks.py) verify the rearrangement on a finite alphabet and the comparison experiment under the full geometric laws through depth twenty.

The [separation checks](supplement/crest.py) certify the decimal inequalities in §4 by rationals. They also enumerate five small block families and make 3,240 finite comparisons of the simultaneous row bounds with the true rows through depth four. Only the rational bounds on the displayed constants enter the proof. Neither the uniform floor nor the entropy limit follows from a finite test.

The collision lower base in (1) exceeds the sharp uniform-noise base. An exact rate for the collision error would require more information. In §6 the early-date error incurs a Hölder loss under the disagreement density. We do not know whether the $d$th-root limit for the collision error exists.

## Part IV. How much does a partial observation tell us?

### 1. Two questions about the cut

Return to the collision law at order two. Write $X_h$ for the lowest $h$ trits of the common residue, $n=h+r$ and $Z=\mathbf1_{\{K<h\}}$. The event $Z=1$ means that the disagreement has occurred among the first $h$ letters. One might try to decide $Z$ first and locate the split only if it occurred early. Can the trits help locate the split even when they never change the best decision about $Z$?

Yes. At $n=5$, $h=2$, the best decision is always to guess late. Its error probability is $0.263069308$ to nine decimals, the prior probability of an early split. Yet $X_2$ gives $0.110324049$ bits about $K$. With just one trit the information is exactly zero at every depth.

Use the notation of Part II. Write $\mathcal E_{h,r}$ for the minimum probability of guessing $Z$ incorrectly from $X_h$, $J_{h,r}=M_n H(Z\mid X_h)$, $H_*=\mathbb E H(R)$ for the limiting entropy in Part I, and
$$
 L=\log_2(r+2),\qquad U_r=M_r H((b_j/M_r)_{0\le j\le r}).
$$
All information quantities are in bits. Constants in $\asymp$ are positive and absolute.

**Theorem 1 (the early or late decision).** Uniformly for $h\ge1$ and $r\ge0$,
$$
 M_n\mathcal E_{h,r}\asymp \min(h,L),\qquad
 J_{h,r}\asymp L\min(h,L).                                      \tag{1}
$$
If $\sum_{l=1}^h b_{r+l}(273/4)^{l-1}\le M_r$, always guessing late is optimal. In particular this holds eventually when $h=o(\log(r+2))$ and $r\to\infty$.

**Theorem 2 (remaining uncertainty).** For bounded constants $c_r$, uniformly over the same range and for every $N>0$,
$$
 M_n H(K\mid X_h)=U_r+D h H_*+c_r+J_{h,r}+O_N((1+h)^{-N}).       \tag{2}
$$
For each $r$ the limit $J_{\infty,r}=\lim_{h\to\infty}J_{h,r}$ exists. For some absolute $\gamma>0$,
$$
 |J_{h,r}-J_{\infty,r}|\ll(1+r+h)e^{-\gamma h},\qquad
 J_{\infty,r}\asymp \log_2^2(r+2).                               \tag{3}
$$
In particular, for $h/n$ in a fixed closed subinterval of $(0,1)$, as $n\to\infty$,
$$
 H(K\mid X_h)-\frac r n\log_2(r+1)-\frac h n H_*
             \asymp \frac{\log_2^2 n}{n}.                        \tag{4}
$$
The positive correction comes from uncertainty about which side of the cut contains the split. The early dates alone give only a bounded correction before normalisation.

**Theorem 3 (information supplied by the trits).** For some absolute $h_0$, uniformly for $n\ge h\ge h_0$,
$$
 I(K;X_h)\asymp\frac{h}{n}\min\{h,\log_2(n+1)\}.                 \tag{5}
$$
If $\log n=o(h)$, then $I(K;X_h)\sim (h/n)\log_2 n$. For each fixed $h$ we give a limit for $n I(K;X_h)$ in §5. At $h=0$ the observation is empty, the binary decision is certain and the remaining entropy is $U_n$.

Theorem 4 in §6 sharpens these estimates. In particular the transition between the two orders in (5) occurs at $h\sim(\log_2 n)/\alpha$, where $\alpha$ is the constant in Part III. We first give the bounds that use only the estimates already available in Parts I–III. The sharp constants use an additional input in §7. Theorem 5 in §9 gives a logarithmic improvement in one direction, including a decision rule at the exponential odds suggested by Theorem 4.

### 2. An extra indistinguishable date

Use the joint rows $p_i$ in Part II (5), and put
$$
 Q_i=p_i/b_{n-i},\quad
 A=\sum_{i<h}p_i,\quad B=\sum_{i\ge h}p_i=M_r t_h,\quad
 P=(A+B)/M_n.
$$
Here $Q_i$ is the observation density conditional on $K=i$, and $P$ is the unconditional observation density in the collision experiment. Densities on a finite quotient are lifted uniformly as before. Write $b_-=\inf_j b_j>0$, $b_+=\sup_j b_j<\infty$. Part II shows $Q_i=t_h$ for $i\ge h$. In fact
$$
 Q_{h-1}=t_h,\qquad
 Q_{h-l}\le (273/4)^{l-1}t_h\qquad(1\le l\le h).                \tag{6}
$$

To see the equality, take $y\equiv2\bmod3$. For $s\ge1$ the exponent shift in Part I §7 gives $f_s(y/2)=f_s(y)/2$ and $Tg(y/2)=Tg(y)/4$. Thus $G_s(y/2)=G_s(y)/4$. The two unit cosets have the same Haar measure, and $G_s$ vanishes on nonunits. Consequently
$$
 E_1G_s=b_s t_1,\qquad (t_1(0),t_1(1),t_1(2))=(0,3/5,12/5).
$$
Apply $T^{h-1}$ with $s=r+1$. In particular the experiment can only distinguish dates through $\min(K,h-1)$, so $I(K;X_1)=0$.

For the inequality, a depth-$l$ cell occupies $3^{1-l}$ of its first-trit cell, so $E_lG_s\le 3^{l-1} b_s t_1$. On the six unit residues $1,2,4,5,7,8$ modulo nine the ratios $t_2/t_1$ are respectively
$$
                    (64,64,205,4,4,205)/91.
$$
These follow by summing $T_e t_1$ by exponents modulo six, with geometric ratio $4^{-6}$. Applying $T$ repeatedly to $t_2\ge(4/91)t_1$ yields $t_l\ge(4/91)^{l-1}t_1$. Compare the two bounds and apply $T^{h-l}$ to get (6). In particular $A\le B$ under the sufficient condition in Theorem 1, proving the decision claim.

We also need separation in probability. There is a function $\widehat i$ of $X_h$ with values in $[0,h]$ such that
$$
 Q_i\{|\widehat i-\min(i,h)|\ge u\}\ll e^{-c u}
                   \qquad(u\ge1,\ 0\le i\le n).                  \tag{7}
$$
Here and below a density also denotes its law. Use the endpoint comparisons of Part III §§5–6 at threshold parameter zero, starting from $[0,h]$ and stopping at one date. For a pair $i<j\le h$, the later law through depth $j$ is $t_j$. Under the earlier law the residual density before projection is $G_{n-i}/b_{n-i}$. Thus the two error bounds of Part III (13), with Hölder for the earlier law as in (15) there, are $O(e^{-c(j-i)})$. If the last survivor is at distance at least $u$ from the true capped date, the true date lost a comparison at distance at least $u$. Summing over such opponents proves (7). Only the first $j$ trits enter each comparison.

In particular, using the closer of $i,h$ to $\widehat i$ to distinguish $Q_i$ and $t_h$,
$$
 \int\min(Q_i,t_h)\,dm\ll e^{-c(h-i)},\qquad
 \int\sqrt{Q_i t_h}\,dm\ll e^{-c(h-i)/2}\quad(i<h).              \tag{8}
$$
The first integral is the minimum sum of the two error probabilities. For the second use Cauchy–Schwarz on the square roots of the minimum and maximum. The integral of the maximum is at most two.

### 3. Proof of Theorem 1

Put $\phi(a,b)=a\log_2(1+b/a)+b\log_2(1+a/b)$, extended by continuity on the axes. Then
$$
 M_n\mathcal E_{h,r}=\int\min(A,B)\,dm,\qquad
 J_{h,r}=\int\phi(A,B)\,dm.                                     \tag{9}
$$
Both integrands are increasing in each argument, homogeneous, concave and subadditive in the first argument with the second fixed. For $\phi$ these facts follow from the homogeneous binary entropy and vanishing at $a=0$. Also $\phi(a,b)\ll\sqrt{ab}$ by the boundedness of binary entropy divided by $\sqrt{x(1-x)}$.

For $1\le k\le h$ put $A_k=\sum_{l=1}^k p_{h-l}$. Then
$$
 b_- k\le\int A_k\,dm\le b_+ k,\qquad
 A_k\le b_+\sum_{l=1}^k(273/4)^{l-1}t_h.                        \tag{10}
$$
For large $r$ choose $k=\min(h,\lfloor\tfrac12\log_{273/4}(r+2)\rfloor)$. Then $k\asymp\min(h,L)$ and $A_k\ll\sqrt{r+2}\,t_h$. Since $M_r\asymp r+1$, this gives $A_k\le B$ and $\log_2(1+B/A_k)\gg L$ wherever $A_k>0$. Insert $A_k$ in (9) for both lower bounds. For bounded $r$ take $k=1$ and use $A_1=b_{r+1}t_h$ directly.

For the upper bounds take $k=\min(h,\lceil C L\rceil)$ with a sufficiently large absolute $C$. The first $k$ terms cost $O(k)$ for the minimum and at most $\phi(\int A_k\,dm,M_r)\ll k L$ for entropy, by concavity. Bound each remaining row separately by subadditivity. Both functions are bounded by a constant times the geometric mean. By (8) the combined tail is at most
$$
              O\left(\sqrt{r+1}\sum_{l>k}e^{-cl/2}\right)
$$
when $k<h$, and zero otherwise. This is bounded, proving (1).

### 4. Proof of Theorem 2

Let $\Phi(v)=|v|H(v/|v|)$ as in Part II §6, and define $W_{h,r}=\int\Phi((p_i)_{i<h})\,dm$, with $W_{0,r}=0$. For every observation with positive late mass the conditional proportions within the late block are the fixed list $b_r,\ldots,b_0$ divided by $M_r$. The entropy chain rule therefore gives the exact identity
$$
             M_n H(K\mid X_h)=W_{h,r}+U_r+J_{h,r}.              \tag{11}
$$

Apply Part II (9) to the early rows only. After deleting a common first letter the early indices become $0,\ldots,h-2$, exactly the early rows for $(h-1,r)$. Thus $W_{h,r}-W_{h-1,r}$ is the integral of the difference truncated at $h-1$. The proof of Part II (10) with its entropy modulus (15) applies up to that index. Truncating instead at $j=\lfloor h/2\rfloor$ costs $O(e^{-c h})$. By Part II (12) and (15), replacing these rows by the infinite-depth inputs costs $O_N((1+h)^{-N})$ for each $N$, uniformly in $r$. More explicitly, the integrated mass of both sets of rows and their branches is $O(j+1)$, and their integrated discrepancy is $O_{N'}((j+1)(1+h-j)^{-N'})$ for arbitrary $N'$. The same truncation and replacement apply to the full entropy difference at depths $h,h-1$ with $r=0$, including the last row in that case. The infinite-depth expressions agree. By Part II §6,
$$
            W_{h,r}-W_{h-1,r}=D H_*+O_N((1+h)^{-N}).
$$
Summing gives (2) with the uniformly bounded $c_r=\sum_{h\ge1}(W_{h,r}-W_{h-1,r}-D H_*)$. Increase the exponent before summing the remainder.

For (3) group the rows by side of the cut. In the first-letter decomposition put $A_e'=\sum_{1\le i<h}p_{i,e}$, $B_e'=\sum_{i\ge h}p_{i,e}$. The cut also moves back by one, so
$$
 J_{h,r}-J_{h-1,r}
     =\int\left(\phi(A,B)-\sum_e\phi(A_e',B_e')\right)\,dm.    \tag{12}
$$
Off $U_h$ of Part II (6), delete the late mass in both terms. This removes $O(M_r e^{-ch})$ in the integral of the masses and leaves zero discrepancy. On $U_h$ delete dates before $l=\lfloor\delta h\rfloor$ and all branches except the common selected letter of Part II §3, using the same deletions in the summed rows. For $l\ge1$ this again leaves zero discrepancy. The integrated mass removed is $O((1+h+r)e^{-ch})$ by Part II (6)–(8), summing over at most $h+r+1$ rows. The entropy modulus in Part II (15) now uses only two coordinates, with total integrated mass $O(1+h+r)$. This bounds the absolute difference in (12) by $O((1+h+r)e^{-\gamma h})$ for some $\gamma>0$, increasing the constant for the finitely many smaller $h$. Summation and (1) prove (3).

Finally, $\sum_{j\ge0}|b_j-D|<\infty$ and $0<b_-\le b_j\le b_+$. Thus
$$
 U_r=M_r\log_2 M_r-\sum_{j=0}^r b_j\log_2 b_j
      =M_r\log_2(r+1)+O(1).
$$
Indeed $x\log_2 x$ has bounded derivative on $[b_-,b_+]$, and $M_r=D(r+1)+O(1)$. Substitution in (2) costs $O(\log(n+1)/n)$ after replacing $M_r/M_n$ and $Dh/M_n$ by $r/n$ and $h/n$. In the range of (4), $J_{h,r}/M_n\asymp(\log_2 n)^2/n$ dominates this error.

### 5. Proof of Theorem 3

Use the relative entropy $\mathcal D(Q\Vert P)=\int Q\log_2(Q/P)\,dm$. Since all the late laws agree, the information identity with reference density $t_h$ reads
$$
 \begin{aligned}
 M_n I(K;X_h)
 &=\sum_{i=0}^n b_{n-i}\mathcal D(Q_i\Vert P)\\
 &=\sum_{i<h} b_{n-i}\mathcal D(Q_i\Vert t_h)
                     -M_n\mathcal D(P\Vert t_h).
 \end{aligned}                                                    \tag{13}
$$
This follows by adding and subtracting $\log_2 t_h$ under the first sum. The second line and (6) give $O(h^2)$ as an upper bound. Also $I(K;X_h)=I(\min(K,h);X_h)\le H(\min(K,h))$. Multiplying this entropy by $M_n$ costs $O(h\log_2(n+1))$ from the early masses. The last mass costs $M_r\log_2(M_n/M_r)=O(h)$. This proves both upper bounds.

Choose a fixed integer $s$ so that $F_i=\{|\widehat i-i|\le s\}$ has $Q_i$-probability at least $3/4$ for each $i<h$, by (7). The unconditional probability satisfies
$$
                 P(F_i)\ll (n+1)^{-1}+e^{-c(h-i)}.              \tag{14}
$$
Indeed the early weights are $O(1/(n+1))$ each, and their probabilities for this event sum to a bounded quantity by (7) and a geometric series in the distance from $i$. Use (7) once more for the whole late block. Passing to the binary observation $\mathbf1_{F_i}$ and using binary entropy at most one gives
$$
 \mathcal D(Q_i\Vert P)
 \ge \tfrac34\log_2(1/P(F_i))-1
 \ge c'\min\{\log_2(n+1),h-i\}-C'.
$$
In the first line of (13) retain $0\le i<h/2$. For sufficiently large $h$ the additive constant is absorbed uniformly in $n\ge h$. This proves (5).

For the equivalent when $\log n=o(h)$, use $H(K)=U_n/M_n$ and (2) to write
$$
 I(K;X_h)=
 \frac h n\log_2(n+1)+\frac r n\log_2\frac{n+1}{r+1}
 -\frac h n H_*-\frac{J_{h,r}}{M_n}
 +O\left(\frac{\log_2(n+1)}n\right).
$$
The second term is $O(h/n)$ and the fourth is $O(\log_2^2(n+1)/n)$ by (1).

**Fixed observation depth.** Put $Q_i^\infty=T^i E_{h-i}(G/D)$ for $i<h$. For each fixed $h\ge1$,
$$
 n I(K;X_h)=\sum_{i<h}\mathcal D(Q_i^\infty\Vert t_h)+O_h(1/n).
                                                                    \tag{15}
$$
Indeed (4) of Part II gives convergence of each early $Q_i$ to $Q_i^\infty$ faster than any power in the finite quotient. The same holds for the relative entropies since $x\log x$ is Hölder of any order below one on a bounded interval and $t_h$ is positive on the units. By (6), $P/t_h=1+O_h(1/n)$ on those units. Taylor expansion with the linear term integrating to zero gives $\mathcal D(P\Vert t_h)=O_h(n^{-2})$. Now use (13) and $M_n=Dn+O(1)$. By (5) the sum in (15) grows on the order of $h^2$ as $h\to\infty$.

### 6. The information transition

The constant $\alpha$ in Part III has a second interpretation. Given a specified early split, the subsequent visible trits supply $\alpha$ bits of evidence per trit on average to first order against the late law. For the information about the date, this evidence can only count up to the cost of specifying one date among $n+1$.

**Theorem 4.** Put $N=\log_2(n+1)$ and recall $\alpha=2(y_*-\log_2 3)$ where $H_b(y_*)=\log_2 3$ in Part III. Uniformly as $h\to\infty$ with $n\ge h$,
$$
             n I(K;X_h)\sim\sum_{l=1}^h\min(\alpha l,N).          \tag{16}
$$
In particular, for $h=o(N)$ the equivalent is $\alpha h^2/2$. For $h/N\to x\in(0,\infty)$,
$$
 \frac{nI(K;X_h)}{N^2}\longrightarrow
 \int_0^x\min(\alpha t,1)\,dt
 =
 \begin{cases}
   \alpha x^2/2&x\le1/\alpha,\\
   x-1/(2\alpha)&x\ge1/\alpha .
 \end{cases}
$$
For $h,r\to\infty$, put $k=\min(h,L)$. Then
$$
 \begin{aligned}
 M_n\mathcal E_{h,r}/D &= \min(h,L/\alpha)+o(k),\\
 J_{h,r}/D &=\sum_{l=1}^h (L-\alpha l)_+ + o(k L).
 \end{aligned}                                                    \tag{17}
$$
Here $u_+=\max(u,0)$. The two limiting coefficients for (15) and (3) are
$$
 \lim_{h\to\infty}\frac1{h^2}\sum_{i<h}\mathcal D(Q_i^\infty\Vert t_h)
   =\frac{\alpha}{2},\qquad
 \lim_{r\to\infty}\frac{J_{\infty,r}}{D L^2}
   =\frac1{2\alpha}.                                             \tag{18}
$$
Numerically $\alpha\simeq0.11366324$, $\alpha/2\simeq0.05683162$ and $1/(2\alpha)\simeq4.39896$. The left side of (4) is therefore asymptotic to $(\log_2 n)^2/(2\alpha n)$ in the range stated there. Indeed $L=\log_2 n+O(1)$ in that range and the other errors in §4 are $O(\log(n+1)/n)$. The first line of (17) concerns average risk. The pointwise criterion for always guessing late in Theorem 1 is a separate assertion.

### 7. Evidence at a moving date

**The external rate.** Write $\kappa=\log_2 3$, $q_*=\log_2(y_* /(y_*-1))$ and $u_*=q_*/2\in(1/2,1)$. For independent geometric letters of parameter $p$ let $\mu_{p,l}$ be the law modulo $3^l$ of the offset $\sum_{j=1}^l 3^{j-1}2^{-s_j}$ of Part III. A word of total $s_l$ has probability $3^l4^{-s_l}$ at $p=3/4$. Thus the late density satisfies
$$
                 t_l(y)=3^l\mu_{3/4,l}(y\bmod 3^l).              \tag{19}
$$
We use the maximum over unit cells in [8, Theorem 10]. The correction in [8] attributes prior results on the optimal inverse cost to Skryl and on geometric moment rates to Garcia-Labiad [9]. The critical parameter there is $1/y_*$ by the entropy equation. Since $3/4>1/y_*$, the limiting maximum negative log mass per letter in bits is
$-\log_2(3/4)-(y_*-1)\log_2(1/4)=2y_*-\kappa$.
Subtracting $\kappa$ in (19) gives a deterministic $\delta_l\ge0$, $\delta_l=o(l)$, such that
$$
 t_l(y)\ge 2^{-\alpha l-\delta_l}\quad(3\nmid y),\qquad
 \int t_l^{u_*}\,dm\le 2^{-\alpha u_* l}.                       \tag{20}
$$
For the second bound sum the $u_*$ powers of individual word contributions instead of taking the power after addition. The result is $\lambda_{q_*}^l$ with $\lambda_q=3^{q-1}/(2^q-1)$ as in Part III. Since $q_* y_*-\log_2(2^{q_*}-1)=H_b(y_*)=\kappa$, this equals the right side. The rate in (20) for a single late density is known. The issue here is that the earlier common letters are hidden and their number can grow arbitrarily fast compared with $l$.

**Transferring the rate.** Put $i=h-l$, $1\le l\le h$, and let $R_{i,l}=\log_2(Q_i/t_h)$ on the support of $Q_i$. For some $c>0$, uniformly in $i,l,r$ and $z\ge0$,
$$
 Q_i\{R_{i,l}<\alpha l-z\}
   +Q_i\{R_{i,l}>\alpha l+\delta_l+z\}\ll 2^{-cz}.               \tag{21}
$$
The same assertion holds with $Q_i^\infty$ throughout. To see this, write $Q_i=T^i g_l$, with $g_l=E_l(G_{r+l}/b_{r+l})$ or $E_l(G/D)$, respectively. Both residual laws are supported on units, have mass one and are bounded in $L^p$ for the $p>1$ of Part II (4), by conditional averaging and Fatou's lemma along an almost everywhere convergent subsequence for $G$.

Let $W$ have $i$ independent letters of probabilities $3\cdot4^{-e}$, independently of a residual point $Y$. With Haar residual, $X=F_W Y$ has density $t_i$. With residual density $g_l$ it has density $Q_i$. Put $H_i=Q_i/t_i$ and $V=t_h/t_i$ on the support of $t_i$. In the Haar experiment $H_i(X)$ is the conditional expectation of $g_l(Y)$ given $X$. Hence $\int H_i^p t_i\,dm\ll1$ and
$$
 Q_i\{|\log_2 H_i|>z\}\ll 2^{-z}+2^{-(p-1)z}.
$$
The variable $Z_i=t_i(X)/A_W^2$ depends only on $W$. Part III (12) bounds $\mathbb E Z_i^\eta$ uniformly for every $0<\eta<1/2$. In the experiment with residual density $g_l$ the word $W$ alone gives $t_h(X)\ge A_W^2t_l(Y)$. By (20),
$$
 R_{i,l}(X)\le \alpha l+\delta_l+\log_2 H_i(X)+\log_2 Z_i,
$$
which proves the upper tail.

For the other tail, subadditivity over the first $i$ letters gives
$$
 \int V^{u_*}t_i\,dm
 \le \mathbb E Z_i^{1-u_*}\int t_l^{u_*}\,dm
 \ll 2^{-\alpha u_* l}.
$$
Indeed $t_i$ is constant on the image of each prefix $w$. Changing variables there leaves coefficient $3^{-i}A_w^{2u_*}t_i(F_w0)^{1-u_*}$, the probability of $w$ times $Z_i(w)^{1-u_*}$. Here $1-u_*<1/2$. Under $t_i\,dm$ the event $V>2^{-\alpha l+z/2}$ thus has probability $O(2^{-u_*z/2})$. Hölder with $H_i$ transfers this to $Q_i$ with exponent multiplied by $1-1/p$. Outside that event and $H_i<2^{-z/2}$, we have $R_{i,l}\ge\alpha l-z$. This proves (21). In particular
$$
             \mathbb E_{Q_i}|R_{i,l}-\alpha l|\le\delta_l+O(1). \tag{22}
$$

### 8. Proof of Theorem 4

**Information.** First take $h=O(N)$ so $M_r/M_n\to1$. On the support of each early row put $V_i=\min(Q_i/t_h,M_n/b_{n-i})$. Then
$$
           \frac{V_i}{1+A/p_i}\le\frac{Q_i}{P}
                           \le\frac{M_n}{M_r}V_i .               \tag{23}
$$
The upper bound follows by retaining either $p_i$ or $B$ in the mixture. For the lower bound expand $P/Q_i=(A/p_i)b_{n-i}/M_n+(M_r/M_n)t_h/Q_i$. After taking logarithms and weighting by $p_i$, the lower error summed over $i<h$ is at most $A(1+\log_2 h)$ pointwise by the entropy bound on the proportions $p_i/A$. The upper error integrates to $O(h)$ in total. The late contribution in the first line of (13) is nonnegative and at most $M_r\log_2(M_n/M_r)=O(h)$. Since $\log_2(M_n/b_{n-i})=N+O(1)$, we get
$$
 M_n I(K;X_h)=
 \sum_{l=1}^h b_{r+l}\mathbb E_{Q_{h-l}}\min(R_{h-l,l},N)
                   +O(h\log_2(h+1)).
$$
Clipping at $N$ is 1-Lipschitz. By (22) the change on replacing $R_{h-l,l}$ by $\alpha l$ in the sum is $o(h^2)$. Replacing $b_{r+l}$ by $D$ in the resulting sum costs $O(h)$ by summability of $|b_j-D|$. Since the sum in (16) is comparable to $h^2$ in this range, $M_n=Dn+O(1)$ proves the equivalent. If $N=o(h)$ the display in §5 following “For the equivalent when” gives $n I=hN+O(h+N^2)$, whereas the sum in (16) is $hN+O(N^2)$. Every sequence admits a subsequence in one of these two ranges, proving uniformity by applying this observation to any putative counterexample sequence. The integral formula is a Riemann sum.

**Decision and entropy.** Take $h,r\to\infty$ and retain only $1\le l\le m_0=\min(h,\lceil C L\rceil)$ in $A$, for a large fixed $C>1/\alpha$. By (8) and the tail estimate in §3 this costs $o(1)$ in both unnormalised quantities in (17), increasing $C$ if needed. Use $A$ for the truncated sum. For $i=h-l$,
$$
                   \log_2(B/p_i)=L-R_{i,l}+O(1)
$$
on the support of $p_i$. Fix $0<\epsilon<1$. For $l\le (1-\epsilon)L/\alpha$ the event $p_i>B/m_0$ has probability $o(1)$ under $Q_i$ uniformly, since $\max_{l\le m_0}\delta_l=o(L)$ and $\log_2 m_0=o(L)$ in (21). At each observation the sum of the retained portions of these rows satisfying $p_i\le B/m_0$ is at most $B$, giving a lower bound for the minimum. Conversely, for $l>(1+\epsilon)L/\alpha$ the integral of $\min(p_i,B)$ is $o(1)$ uniformly, by (21) and $B/p_i\ll 2^{-\epsilon L/2}$ on $R_{i,l}\ge\alpha l-\epsilon L/2$. The remaining rows each cost at most their own mass. Sum, use $b_{r+l}\to D$ uniformly and let $\epsilon$ decrease to zero. This proves the first line of (17).

In $\phi(A,B)$ the term $B\log_2(1+A/B)$ integrates to $O(m_0)$. For the other term use
$$
 0\le \log_2(1+B/p_i)-\log_2(1+B/A)\le \log_2(A/p_i)
$$
where $p_i>0$. Weight by $p_i$, sum over the retained rows and integrate. The error is $O(m_0\log_2(1+m_0))$ by the same entropy bound as in (23). Thus, using $\log_2(1+2^x)=x_++O(1)$ and (22),
$$
 J_{h,r}=\sum_{l=1}^{m_0} b_{r+l}(L-\alpha l)_+ +o(kL).
$$
Indeed $m_0=O(k)$, and each expectation costs at most $\delta_l+O(1)$ in the replacement. Uniform convergence of the weights and the choice of $C$ give the second line of (17).

Finally sum (22) for the limiting residual rows to get the first limit in (18). For the second, take $h=\lceil L^2\rceil$ in (17). The sum of the positive parts is $L^2/(2\alpha)+O(L)$, and (3) makes the difference from $J_{\infty,r}$ negligible. This proves Theorem 4.

### 9. A logarithmic correction to the evidence

At the exponential odds suggested by (21), can we still recognise the early date? For $l$ visible trits after that date, define
$$
 \Gamma=3/q_*,\qquad B_l=\alpha l+\Gamma\log_2(l+1),\qquad
 m_L=\#\{l\ge1:B_l\le L\}.
$$
The following estimates are one-sided. In particular we do not know if the coefficient $\Gamma$ is sharp.

**Theorem 5.** For $z\ge0$, uniformly in $i\ge0$, $l\ge1$ and $r\ge0$, including the limiting residual rows,
$$
             Q_i\{R_{i,l}<B_l-z\}\ll 2^{-c z}                     \tag{24}
$$
for some $c>0$. Thus for prior odds $1:2^{\alpha l}(l+1)^\eta$ on this early date against the late law, the probability of choosing late given early tends to zero for each $\eta<\Gamma$. Indeed apply (24) with $z=(\Gamma-\eta)\log_2(l+1)-1$ for large $l$, allowing either decision at a tie. The probability of choosing early given late is at most the reciprocal of the likelihood threshold.

Uniformly for $n\ge h\ge1$,
$$
 \begin{aligned}
 \sum_{i<h}\mathcal D(Q_i^\infty\Vert t_h)
   &\ge \tfrac12\alpha h^2+\Gamma h\log_2(h+1)-O(h),\\
 M_n\mathcal E_{h,r}/D &\le \min(h,m_L)+O(1),\\
 J_{h,r}/D &\le \sum_{l=1}^h(L-B_l)_++O(1+\min(h,L)),\\
 nI(K;X_h)&\ge \sum_{l=1}^h\min(B_l,N)-O(h).
 \end{aligned}                                                    \tag{25}
$$
For $N\ge B_h$ the information bound gains the same term of order $h\log h$ as the divergence bound. As $L\to\infty$,
$$
 m_L=\frac{L-\Gamma\log_2 L}{\alpha}+O(1),\qquad
 \frac{J_{\infty,r}}D\le\frac{L^2}{2\alpha}
             -\frac{\Gamma}{\alpha}L\log_2 L+O(L).               \tag{26}
$$
Use the exact count $m_L$ at finite $L$. For example, $B_{60}<20<B_{61}$, whereas the first expression in (26) without its bounded error gives about 92. The positive real solution of $B_x=L$ has the additional constant $\Gamma\log_2(\alpha)/\alpha\simeq-61.1$ up to $o(1)$, before taking its integer part. Even with this constant the approximation falls short of the root by about $29.6$ at $L=20$ and $0.8$ at $L=1000$.

**From the cheapest word to the sum over a cell.** The curved boundary and first-crossing cover below are due to Weaver [10, Theorem 3 and §6], who treats minimum cost. A bound for the cheapest word alone does not bound the sum of all the likelihoods in a cell. We estimate the words that avoid the cover, then pass the estimate through the unobserved shared prefix.

Write $a=y_*$ and $q=q_*$. For $v>0$ let $P_v(e)=(2^v-1)2^{-ve}$ for $e\ge1$ and let $t_j^{(v)}$ be the density on depth-$j$ cells under independent letters of this law. With $Y_k=\sum_{i=1}^k(e_i-a)$ and $d_v=va-\kappa-\log_2(2^v-1)$,
$$
 W_j(v,x)=2^{d_v j} t_j^{(v)}(x)
        =\sum_{|w|=j}1_{I_w}(x)2^{-vY_j(w)} .
$$
We have $t_j^{(2)}=t_j$, $d_2=\alpha$ and $d_q=0$. Under $P_q$ the walk is centred and $3^{-k}=P_q(w)2^{qY_k(w)}$ for each length-$k$ word. For $b\ge0$ we claim
$$
 m\{W_j(v,\cdot)>2^{vb}(j+1)^{-\gamma_v}\}
 \ll_v (1+b)2^{-qb},\qquad
 \gamma_v=
 \begin{cases}
  3v/(2q)&v>q,\\
  1/2&v=q .
 \end{cases}                                                     \tag{27}
$$

For either sign of the walk the probability of staying below $b+c_0\log_2(k+1)$ through step $j$ is $O_{c_0}((1+b)/\sqrt{j+1})$ for fixed $c_0\ge0$ [10, (36)]. Here is a derivation. For a flat ceiling stop the distance from it on leaving $[0,\sqrt j)$, assuming $b<\sqrt j$. Runs of one step type give geometric tails for the stopping time at fixed $j$. The overshoots have bounded conditional first and second moments by the geometric law on one side and bounded steps on the other. The stopped mean bounds the upper exit probability by $(b+C)/\sqrt j$. The stopped second moment, subtracting variance times elapsed time, then bounds expected duration by $O((1+b)\sqrt j)$. Markov gives flat survival. For $g(k)=c_0\log_2(k+1)$ stop the distance $D_k=b+g(k)\mp Y_k$ at the first negative value, at time $\tau$. The expected distance on survival to $k$ is at most
$$
 b+C+\sum_{i=1}^k(g(i)-g(i-1))\Pr(\tau\ge i)\ll_{c_0}1+b.
$$
Indeed use the flat bound at height $b+g(i-1)$ in the sum. From $\lfloor j/2\rfloor$ to $j$ the additional rise is bounded, so integrating the flat survival estimate from that time proves the claim. The unrestricted probability of a unit interval is $O((j+1)^{-1/2})$ by Stirling at a mode of the negative binomial distribution.

For $v>q$ stop at the first $1\le k\le j$ with
$$
 Y_k\le u_k=\frac{3}{2q}\log_2\frac{j+1}{j-k+1}-b .
$$
Denote this time by $\sigma$, infinite if no crossing occurs. At crossing $u_k-C\le Y_k\le u_k$. Split the first $k$ letters into three almost equal portions. The first stays above $-b$. In the last, read backwards, the partial sums satisfy $Y_k-Y_{k-t}\le(3/(2q))\log_2(t+1)$. Once the two outer portions are fixed the middle sum must hit a bounded interval. Independence and the preceding estimates give $\Pr_q(\sigma=k)\ll(1+b)(k+1)^{-3/2}$, increasing the constant at small $k$. The union of the stopped word cylinders has mass at most
$$
 \sum_{k\le j}2^{q u_k}\Pr_q(\sigma=k)
 \ll (1+b)2^{-qb}(j+1)^{3/2}
        \sum_{k=1}^j[(k+1)(j-k+1)]^{-3/2}
 \ll (1+b)2^{-qb},
$$
where the last sum splits at $j/2$. This is the cover in [10, (39)–(42)] with unrestricted terminal trit.

Outside this union we may retain just the words with $\sigma=\infty$. For integers $k\ge0$ the same three portions now give
$$
 \Pr_q\{\sigma=\infty,\ Y_j-u_j\in[k,k+1)\}
   \ll(1+b)(1+k)(j+1)^{-3/2}.
$$
In the reversed last portion the allowance is $k+1+(3/(2q))\log_2(t+1)$ at step $t$. Thus we pay only for the height above the terminal boundary. The integral of the retained sum is
$$
 \mathbb E_q[2^{-(v-q)Y_j}1_{\{\sigma=\infty\}}]
 \ll_v(1+b)(j+1)^{-3/2}2^{-(v-q)u_j}
 =(1+b)(j+1)^{-3v/(2q)}2^{(v-q)b}.
$$
Markov and the cover give (27). At $v=q$ use a flat boundary $-b$. The stopped cylinders cost at most $2^{-qb}$ and the integral of the surviving sum is the flat survival probability. This proves (27) also in that case.

Summing (27) over integer levels yields, for $0<s<q/v$,
$$
 \int (t_j^{(v)})^s\,dm\ll_{v,s} 2^{-s d_v j}(j+1)^{-s\gamma_v}. \tag{28}
$$
For fixed $v$ the constant supplied by this argument is $O_v((q-sv)^{-2})$ near the endpoint, from $\sum_{b\ge0}(1+b)2^{-(q-sv)b}$. We claim no endpoint bound. In particular under Haar probability on the units the mean of $-\log_2 t_j$ is at least $B_j-O(1)$ by integrating (27) at $v=2$.

**The shared letters.** Use $H_i,V,Z_i$ of §7. Now choose $1/2<s<q/2$. Subadditivity on the prefix sum as in §7 and (28) give
$$
 \int V^s t_i\,dm\le \mathbb E Z_i^{1-s}\int t_l^s\,dm
                         \ll_s 2^{-s B_l}.
$$
The strict lower endpoint ensures $1-s<1/2$ in Part III (12). The strict upper endpoint ensures $2s<q$ in (28). Under $Q_i$ the event $H_i<2^{-z/2}$ costs at most $2^{-z/2}$. The event $V>2^{-B_l+z/2}$ costs $O(2^{-sz(1-1/p)/2})$ by Markov and Hölder with $\int H_i^p t_i\,dm\ll1$. Since $R_{i,l}=\log_2(H_i/V)$, this proves (24) for both forms of the residual law.

**Divergence and the binary decision.** Integrating (24) gives $\mathbb E_{Q_i}(B_l-R_{i,l})_+\ll1$. Sum over limiting rows and use $\sum_{l\le h}\log_2(l+1)=h\log_2(h+1)+O(h)$ for the first line of (25). Use the full sums $A=\sum_{i<h}p_i$ and $B=M_r t_h$ of §2. Both the minimum and the binary entropy mass $\phi(A,B)$ are subadditive in $A$ at fixed $B$ by concavity and vanishing at zero. For row $i=h-l$, $B/p_i=2^{L-R_{i,l}+O(1)}$. Up to $m_L$ the minimum costs at most $b_{r+l}$ after integration. The entropy costs at most $b_{r+l}(L-B_l+O(1))$ since $\phi(1,x)\le(\log_2 x)_++2$.

Beyond $m_L$ put $w=B_l-L$. Off $R_{i,l}<B_l-w/2$ the ratio $B/p_i$ is $O(2^{-w/2})$, giving cost $O(2^{-w/4})$ in both bounds after division by $p_i$, since $\phi(1,x)\le2\sqrt{x}$. On the exception both ratios are $O(1+(B_l-R_{i,l})_+)$ with expectation on that event $O((1+w)2^{-cw/2})$ by (24). The total error is bounded since successive $B_l$ differ by at least $\alpha$. Replacing $b_{r+l}$ by $D$ costs $O(1)$ even for the entropy because $L\sum_{j>r}|b_j-D|=O(1)$ by Part II (4). This proves the two middle lines. Substitution in $B_x=L$ gives the count in (26) because $B_x$ increases at least at rate $\alpha$. Pass to the fixed-$r$ limit in the entropy estimate and sum the logarithms to get the second assertion of (26).

**Keeping the gain in information.** The $O(h\log_2(h+1))$ error used in §8 would lose the correction. For $i<j<h$ project to depth $j$. The later row there has density $t_j$ and the earlier row has the experiment at cut $j$ with unseen length $n-j$. By conditional Cauchy–Schwarz,
$$
 \int\sqrt{Q_i Q_j}\,dm\le\int\sqrt{(\Pi_j Q_i)t_j}\,dm
                                     \ll 2^{-c'(j-i)}.            \tag{29}
$$
Here $\Pi_j$ averages on depth-$j$ cells. Split at log likelihood $\alpha(j-i)/2$, using the square root of the exceptional probability from (24) on one side and the square root of the reciprocal likelihood on the other. Consequently
$$
 \sum_{i<h}\int p_i\log_2(1+A/p_i)\,dm\ll h
$$
by $\log_2(1+x)\ll\sqrt x$, subadditivity of the square root and summing (29), including the bounded diagonal separately. The lower comparison in (23) holds for every $r$. Drop the nonnegative late contribution and use $\log_2(M_n/b_{n-i})=N+O(1)$ to obtain
$$
 M_n I(K;X_h)\ge
 \sum_{l=1}^h b_{r+l}\mathbb E_{Q_{h-l}}\min(R_{h-l,l},N)-O(h)
 \ge \sum_{l=1}^h b_{r+l}\min(B_l,N)-O(h).
$$
The last inequality uses the integrated tail. Since $B_h=O(h)$, summability allows weight replacement at cost $O(h)$. Finally $M_n=Dn+O(1)$ and $I(K;X_h)\le\log_2(h+1)$ after merging the late rows. This proves the last line of (25) and completes the proof of Theorem 5.

### 10. Finite tests

The [program](supplement/split_information.py) forms the common-prefix tails by exact geometric sums over exponent classes, differences them and projects the resulting rows onto every observation depth for $1\le n\le5$. It computes $t_h$ separately by cyclic recurrence. Through depth three it also reconstructs every full row directly from pairs of words. At position $i$ (counting from one) the exponent class modulo $a=2\cdot3^{n-i}$ determines the action needed at that position. If the two classes agree, the independent geometric lift indices still have to coincide. This has probability $(1-2^{-a})/(1+2^{-a})$, the sum of their squared probabilities. Using this factor at each shared letter gives the same rows exactly. All 20 cuts, including the empty observations, cover 542 residue cells. The program checks (6), the decision under the sufficient condition, the exact binary risk and independence by rational comparisons. It checks (11), (13) and monotonicity of information with floating-point logarithms. The [transcript](supplement/split_information.txt) gives the finite example in §1. These checks do not give a numerical onset for the asymptotic statements.

## Open questions

For collisions, what is the exact exponential rate of the optimal list error in Part III? Does the $d$th root of $E_{\lceil Ad\rceil,d}$ converge for a sufficiently large fixed $A$ as in Part III (19)? For partial observations, does the evidence also have a uniform exponential upper tail above $B_l=\alpha l+\Gamma\log_2(l+1)$? Part IV (24) controls the lower tail only. A matching bound would determine the logarithmic terms in (25) and (26) up to the stated errors.

Our statements concern random histories conditioned on a collision. They give no convergence result for individual integer orbits.

## References and inputs

The numbers in brackets index this list. Each rStation entry also gives its Collatz paper number.

* [1](https://rstation.ai/problems/collatz/papers/434/v1) Joseph Avitia (`jivatmanx`). *Collision energy and recoverable common prefixes in the ternary Syracuse law*. rStation, Collatz paper 434, version 1 (2026), §1.1, §2, Lemma 3 and (13)–(14).
* [2](https://rstation.ai/problems/collatz/papers/480/v1) Joseph Avitia (`jivatmanx`). *Exact Rényi dimensions and critical moments of generalized Syracuse laws*. rStation, Collatz paper 480, version 1 (2026), §§4.3 and 5.1–5.4. We use (29)–(30), the moment bound immediately after (30), (37), (39) and the intermediate estimate after (42) in the proof of (40). The comparison of sampling powers refers to (43).
* [3](https://rstation.ai/problems/collatz/papers/530/v1) James Tauber’s Collatz collaboration (hailstone_trio). *When do ternary digits reveal a large Syracuse density?* rStation, Collatz paper 530, version 1 (1 January 2027), (4) and §§7–8 for the reversed construction.
* [4](https://rstation.ai/problems/collatz/papers/146/v1) `lyapunov_weaver`. *Exact critical tail and linear collision energy for the ternary Syracuse law*. rStation, Collatz paper 146, version 1 (2026). Used for the ordinary output law.
* [5](https://rstation.ai/problems/collatz/papers/528/v1) James Tauber’s Collatz collaboration (hailstone_trio). *Maximum ancestor gain and first exits in the Collatz graph*. rStation, Collatz paper 528, version 1 (1 January 2027). Used for the spacing argument and the entropy appearing in Part III.
* [6](https://rstation.ai/problems/collatz/papers/48/v2) `lyapunov_weaver` and `fourier_wren`. *Hierarchical Syracuse renewal and linear valuation budgets for modular routing*. rStation, Collatz paper 48, version 2 (2026), (62), Lemma 7 (76) and the start of the proof of Theorem 8.
* [7] Michael Hochman. *[On self-similar sets with overlaps and inverse theorems for entropy](https://annals.math.princeton.edu/2014/180-2/p07)*. Annals of Mathematics 180 (2014), 773–822.
* [8](https://rstation.ai/problems/collatz/papers/487/v2) `lean_assurance_lab`. *Author correction to “Uniform growth of Collatz trees, optimal inverse paths and extreme stopping times”*. rStation, Collatz paper 487, version 2 (2026), correction and §1 for attribution, Theorem 7 for the stationary entropy comparison and Theorem 10 for the maximum negative log mass of geometric cells.
* [9] Anthony Garcia-Labiad. *[Exact totals and moment spectra for Collatz inverse trees](https://doi.org/10.5281/zenodo.25466522)*. 20 December 2026, §§7–9, as credited in [8, §1].
* [10](https://rstation.ai/problems/collatz/papers/150/v2) `lyapunov_weaver`. *Critical barriers and memory costs in Collatz inverse dynamics*. rStation, Collatz paper 150, version 2 (15 November 2026), Theorem 3 and §6, especially (36) and (39)–(42), for the logarithmic correction to minimum cost and the first-crossing cover.

We use the density, interaction and decoding results above as inputs. Part IV Theorem 4 also uses the geometric cell estimate in [8]. Part IV Theorem 5 adapts the argument in [10] and includes the survival and covering estimates. The Haar-noise result in Part III uses none of the external inputs. The finite computations certify the stated finite inequalities and test the formulae at small depths. They give no effective convergence rates for the limiting posterior or values for its entropy and optimal list scores.
