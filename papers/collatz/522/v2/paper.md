# The sharp prefix scale for Collatz survivor histories

## 1. How much of a surviving history has reached its limit?

Consider an odd Collatz trajectory and at each odd step record the exponent of two removed from $3x+1$. If the first $j$ exponents sum to $K_j$, the multiplicative part of the resulting affine map is $3^j/2^{K_j}$. A multiplicative survivor to horizon $r$ keeps this factor above one at every time $1,\ldots,r$. The law considered here assigns weight $2^{-K_r}$ to each such string and normalises. In particular it concerns the multiplicative test. We make no inference about the fate of an individual positive integer.

Sharma [1, §6.2] proposes a limiting law for these histories and states a ratio limit as Hypothesis 6.2. There is a genuine oscillation in the normalising constant. Sharma explains why a fixed initial string should see the same phase in the numerator and denominator. We prove that cancellation along the whole sequence of horizons and ask a quantitative question. How many of the first $r$ valuations can be read jointly before the finite horizon is detectable?

### 1.1. Notation and results

Use natural logarithms except in $\kappa=\log_2 3$. Set $p=1/\kappa$, $q=1-p$. In the centred law the valuations $A_i$ are independent with
$$
 \Pr(A_i=l)=p q^{l-1},\qquad l=1,2,\ldots,\qquad
 K_j=\sum_{i=1}^j A_i,\qquad S_j=j\kappa-K_j.
$$
The increments have mean zero and variance $\sigma^2=q/p^2$. Heights are in units of $\log 2$. For initial height $a\ge0$, let
$$
 \tau_a=\inf\{i\ge1:a+S_i<0\},\qquad
 H_r(a)=\mathbb E[e^{-\lambda(a+S_r)}\mathbf1_{\{\tau_a>r\}}],\qquad
 U(a)=\frac{a+\mathbb E[-a-S_{\tau_a}]}{\mathbb E[-S_{\tau_0}]} .
$$
Here $\lambda>0$ is fixed, $S_0=0$ and $U=0$ below zero. The exit and overshoot estimates in §6.2 justify the definition. The function $U$ is harmonic for the walk killed below zero. To see this, condition the numerator on the first step, using centring to replace $a$ by the expected height after that step. On immediate exit the height and overshoot cancel. On survival the conditional expectation is the numerator evaluated at the new height. In particular $U(0)=1$.

Let $\mu_r$ be the surviving path law with density $e^{-\lambda S_r}\mathbf1_{\{\tau_0>r\}}/H_r(0)$ relative to the centred law. Write $\mu_r^{(j)}$ for its first $j$ coordinates. Let $\nu^{(j)}$ use density $U(S_j)\mathbf1_{\{\tau_0>j\}}$. Harmonicity makes these latter laws consistent. They are the marginals of the Doob transform by $U$. For a surviving prefix ending at $a$ the density ratio of the two marginals is exactly $H_{r-j}(a)/(H_r(0)U(a))$ by conditioning.

At $\lambda=-\log(2q)>0$ the unnormalised mass of a surviving word is
$$
 p^r q^{K_r-r}e^{-\lambda(r\kappa-K_r)}
      = \big[(p/q)e^{-\lambda\kappa}\big]^r 2^{-K_r}.
$$
Thus $\mu_r$ is precisely Sharma's law in [1, (19)]. In Sharma's notation $H_r(a)=\mathsf h_r(a\log 2)$ and $U(a)=V(a\log 2)/V(0)$. Below, total variation is half the sum of absolute differences of masses.

**Theorem 1.** For sufficiently large $r$, uniformly in $2\le j\le r$,
$$
       \|\mu_r^{(j)}-\nu^{(j)}\|_{\rm TV}\asymp_\lambda j/r .      \tag{1}
$$
At $j=1$ the distance is zero. For every surviving prefix of length $1\le j\le r/2$, with terminal height $a=j\kappa-K_j$,
$$
       \frac{H_{r-j}(a)}{H_r(0)U(a)}
           =1+O_\lambda\left(\frac{j+(1+a)^2}{r}\right).          \tag{2}
$$

Thus convergence in total variation of the entire initial string holds exactly for $j=o(r)$. For fixed prefixes (2) proves [1, Hypothesis 6.2], discharging the hypothesis of [1, Theorem 6.3]. The exceptional first valuation is forced to be one. Constants are allowed to depend on the fixed step law throughout.

**Theorem 2.** Let $R_+(z)$ count in expectation the strict ascending records of $S$ of height at most $z$, including the initial record at zero. Put $c=(2\pi\sigma^2)^{-1/2}$ and $\Psi(t)=\sum_{l\ge0}e^{-\lambda(t+l)}R_+(t+l)$ for $0\le t<1$. Uniformly for $a\ge0$ and $n\ge1$,
$$
 H_n(a)=c n^{-3/2} U(a)\Psi(\{a+n\kappa\})
                +O_\lambda((1+a)^2 n^{-2}).
$$
At the Collatz value of $\lambda$, $c\Psi$ is exactly the prefactor $\Phi$ of [1, Theorem 5.4]. This supplies an $O(r^{-1/2})$ error after scaling the normaliser there by $r^{3/2}$ and removing the exponential factor.

The two proofs are complementary. A marked-time identity gives Theorem 2 and hence the qualitative ratio limit. For the sharper bounds in Theorem 1 we encode the valuations by binary words and cancel pairs of walks that meet. To obtain the lower bound we compare the product of the two marginal laws with the same product in the reverse order. A positive contribution from separated height windows survives cancellation.

### 1.2. Context

Sharma [1] gives the geometric walk, the centred tilt, the oscillatory normaliser, the harmonic function and the interpretation of the limiting state. We use Sharma's formulation of the ratio question. The analysis below is a proof for that walk and its exponential terminal weights.

Caravenna [2] treats the diffusive scale. Vatutin and Wachtel [3, Theorem 5] include the shifted lattice for a walk started at zero. Doney [4, §2 and Proposition 12] gives the two-endpoint renewal factors in the aperiodic integer case, with separate estimates in the nonlattice setting. Bryn-Jones and Doney [5] study the harmonic transform of an aperiodic integer walk. Uchiyama [6] treats half-line absorption on the integers, and Tarasov [7] studies higher-order expansions for integer-valued steps.

The ordered binary walks live in the cone $0<X<Y$, of angle $\pi/4$. For general cone theory see Denisov and Wachtel [8]. The estimates required here, including uniformity for moving starting heights, follow from an explicit harmonic polynomial, optional stopping and elementary binomial estimates. Appendix A proves them in both time directions.

Consider a uniformly chosen $N$-bit integer conditioned to stay at or above its starting value for the first $N-1$ shortcut steps. Lyapunov Weaver and Fourier Wren [9, Theorem 1] show that the full path of log ratios to the starting value, rescaled in time and height, converges in law to a standard Brownian excursion. In our multiplicative model we fix the number $r$ of odd steps, so the number $K_r$ of shortcut steps varies. Our Theorem 1 compares the joint law of the first $j$ valuations with the corresponding Doob law in total variation.

For a related ratio question, Doney [10] studies the lifetime of a killed integer walk with negative drift. For the present walk Sharma [1, p. 30] explains how to deduce Hypothesis 6.2 from a local limit estimate with a uniform bound. Grama and Xiao [11, Theorem 3.1] supply both, including the change of starting point after a prefix. Our centred steps have span one, shift $\kappa-1$ and moments of every order. At a nonnegative endpoint $z$, survival through time $n-1$ in their formula (3.1) is equivalent to survival through time $n$.

In fact their estimate also gives convergence for growing prefixes. Write $V,\check V$ for their harmonic functions, so $V(a)/V(0)=U(a)$, and put $e_n=n^{-1/32}\log n$. With $\delta=1$ in [11, (3.1)], the probability of survival to $z\in\{a+n\kappa\}+\mathbb Z_{\ge0}$ from $a\ge0$ is
$$
 \frac{V(a)\check V(z)}{\sigma^3 n^{3/2}}
 \left(\frac{\phi(u-v)-\phi(u+v)}{uv}+O(e_n)\right),
 \qquad u=\frac{a}{\sigma\sqrt n},\quad v=\frac{z}{\sigma\sqrt n},
$$
where $\phi$ is the standard normal density. Indeed [11, (2.10), (2.11), (2.16)] give this quotient by continuity on the axes, and both harmonic functions are bounded below by positive constants on the nonnegative axis. The quotient is $2\phi(0)e^{-(u^2+v^2)/2}\sinh(uv)/(uv)$, hence at most $2\phi(0)$ and at least $2\phi(0)e^{-(u^2+v^2)/2}$.

Sum with weight $e^{-\lambda z}$. The factor $\sum_z e^{-\lambda z}\check V(z)$ is bounded above and away from zero uniformly in the lattice shift, since $\check V(z)\asymp 1+z$. The sum with an extra $z^2$ is also bounded. For a surviving prefix the factor is identical at $(a,r-j)$ and $(0,r)$ since $\{a+(r-j)\kappa\}=\{r\kappa\}$. The two bounds therefore give the qualitative ratio limit for fixed prefixes. Using just the upper bound in the numerator and the lower bound in the denominator gives, uniformly for $j\le r/2$,
$$
 \frac{H_{r-j}(a)}{H_r(0)U(a)}\le (1-j/r)^{-3/2}+O_\lambda(e_r).
$$
Integrating the positive part of the excess over one under $\nu^{(j)}$ gives total variation $O_\lambda(j/r+e_r)$, hence convergence for every $j=o(r)$. Theorem 1 gives the two-sided order $j/r$ uniformly down to $j=2$, even when $j/r$ is much smaller than $e_r$. Our direct calculation in §6 gives the error in Theorem 2.

The $j/r$ scale has a parallel in the $O(k/n)$ finite de Finetti bound of Diaconis and Freedman [12] for $k$ coordinates of an exchangeable sample of size $n$ on a fixed finite alphabet. Here survival depends on the order of the valuations, and the comparison law is a specific Doob transform.

## 2. Encode by a bounded-step walk

Put $\beta=\kappa-1$. Encode valuation $l$ by $10^{l-1}$. In the binary walk a one steps up $\beta$ with probability $p$ and a zero steps down one with probability $q$. The block has weight $pq^{l-1}$ and increment $\kappa-l$. Among the nonempty initial segments of each block, its last height is minimal. Thus positive binary paths with exactly $r$ ones correspond bijectively to surviving $r$-valuation strings. No height after time zero equals zero by irrationality. The binary length $m$ and the final height $z$ satisfy
$$
          r\le m\le\lfloor r\kappa\rfloor,\qquad z=r\kappa-m .
$$
Denote positive binary transition probabilities by $K_t(u,v)$ and $A_t(v)=K_t(0,v)$, using nonnegative initial heights and killing at negative heights. All intermediate positive-time heights used below belong to the time lattice $\kappa\mathbb Z-s$ at time $s$. In particular
$$
 H_r(0)=\sum_m e^{-\lambda z} A_m(z)\asymp_\lambda r^{-3/2}.
 \tag{3}
$$
The upper estimate follows from $A_m(z)\le C(1+z)m^{-3/2}$ by the three-piece walk estimate of Appendix A.1, (A1). For the lower bound take $1<z<2$, available at one such $m$ for large $r$, and use the cyclic cut argument of Appendix A.2 with the binomial point bound.

Let $O_u$ be the overshoot at the first negative height of a binary walk started at $u$. Put $h(u)=(u+\mathbb E O_u)/\mathbb E O_0$. This is harmonic by the first-step identity, zero on negative inputs and comparable to $1+u$ on $u\ge0$. Indeed the overshoot is at most one, and on $[0,1/2]$ an immediate down step gives a lower bound. Death is almost sure by the survival estimate. Write $\widehat\nu$ for the binary Doob law weighting each surviving length-$s$ prefix of height $u$ by $h(u)$ times its binary probability.

The law induced by $\widehat\nu$ on valuation prefixes is exactly $\nu$. To read $j$ valuations one must include the next one after the $j$ completed blocks. There is almost surely a next one because consecutive zeros eventually force death. Its factor gives $G(a)=p h(a+\beta)$ multiplying the unconditioned geometric prefix probability. This function satisfies $G(0)=1$ and is harmonic for the geometric walk killed below zero. Indeed expand $h(a+\beta)$ up to the next one, keeping $l-1$ initial zeros only if $a+\beta-(l-1)\ge0$. The expansion is finite because a long enough zero run is killed. Since $G$ is linear up to a bounded error, subtract the multiple of $U$ matching its slope. The bounded harmonic difference vanishes by almost sure killing. At zero this forces the multiple to be one. This argument also verifies the normalisation of $\nu$ directly.

Given $r$ valuations use the concatenation of their $r$ blocks, with no extra bit appended. For $1\le s<r$ every such string contains at least $s$ bits. Its binary prefix law has density relative to the ordinary surviving binary weights
$$
 B_s(u)/H_r(0),\qquad B_s(u)=\sum_{m=r}^{\lfloor r\kappa\rfloor} e^{-\lambda z}K_{m-s}(u,z),
$$
where $z=r\kappa-m$ in each summand. Indeed, a continuation from such a prefix to height $z$ at time $m$ forces exactly $r$ ones overall. The events at the different terminal lengths are counted in the disjoint set of valuation words, even when one binary word extends another. The Doob law has density $h(u)$. We compare these two functions on the same lattice.

## 3. A determinant with one free endpoint

For $0<u<v$ on the time-$s$ lattice put
$$
 W(u,v)=(1+u)(1+v)(v-u)(2+u+v),\qquad
 D_t(u,v;z)=K_t(u,z)h(v)-h(u)K_t(v,z).
$$
Here $t=m-s$. In particular $z$ is on the terminal coset and is positive. Let $P_t(u,v;b,c)$ denote the mass of pairs staying strictly ordered above zero and ending at $b<c$. Harmonicity and first-meeting exchange give
$$
 D_t(u,v;z)=
  \sum_{y>z} h(y)P_t(u,v;z,y)
    -\sum_{0<y<z} h(y)P_t(u,v;y,z).                            \tag{4}
$$
Indeed the gap is a multiple of $\kappa$ and moves by at most $\kappa$. Meeting pairs in the product expansion cancel by swapping tails. The negative term is essential for general endpoints.

We detail the bounds, with the supporting survival and interior estimates in Appendix A.3. They are uniform in $u,v$ and large $t$.
$$
 |D_t(u,v;z)|\le C(1+z)W(u,v)t^{-5/2},\qquad
 \sum_{0<y<z} h(y)P_t(u,v;y,z)\le C(1+z)^6 W(u,v)t^{-5}.         \tag{5}
$$
For the first bound, the pair after half the time, on ordered survival, has upper shifted first moment at most $CW(u,v)t^{-3/2}$ by (A4). In the second half drop ordering. Reaching the specified $z$ while surviving costs at most $C(1+z)/t$ from *any* position, by survival from $z$ in reverse for half the remaining steps and an unrestricted point bound. The free path preserves $h$ in expectation. This bounds both terms of (4). For the second estimate, take two outer thirds with ordered survival and two independent point bounds in the middle. This gives
$P_t(u,v;y,z)\le C W(u,v)W(y,z)t^{-5}$. Sum over the at most $1+z$ possible $y$ with spacing $\kappa$, using $h(y)\ll1+z$ and $W(y,z)\ll(1+z)^4$.

The positive term in (4) has a matching lower bound when $1<z<2$, $v\le D\sqrt t$ and $u,v-u\ge d$ for fixed positive $D,d$:
$$
           \sum_{y>z}h(y)P_t(u,v;z,y)
                        \ge c_{D,d} W(u,v)t^{-5/2}.             \tag{6}
$$
All lattices must match. Run the pair to time $t-l$ with $l=\lfloor\epsilon t\rfloor$ for small fixed $\epsilon$. Use (A5) to put both heights and their gap in $[\delta\sqrt t,C'\sqrt t]$ at cost at least $c W(u,v)t^{-2}$. The constants can be fixed uniformly for $l\le t/2$. In the remaining steps keep the upper walk within $\delta\sqrt t/4$ of its position. This has probability at least $1/2$ by the squared maximal inequality for centred sums for small enough $\epsilon$ and supplies terminal weight $\gg\sqrt t$. To reach $z$ run the lower bridge backwards from $z$ to its intermediate height $w$. The unrestricted mass is $\gg_\epsilon t^{-1/2}$ by the binomial bound since $w-z=O(\sqrt t)$. At least half the conditional bridges have centred deviations at most $C_0\sqrt l$. At least $w-z$ cyclic cuts per such word keep the reversed path above its initial height and every rotation has deviations at most $2C_0\sqrt l$, by Appendix A.2, (A3), with maximum upward step one. Choose $\epsilon$ so this deviation is below $\delta\sqrt t/2$. Thus the lower continuation has mass $\gg t^{-1}$ and cannot meet the upper one. This proves (6).

## 4. Sum over the terminal lattice

For $s\le c_0r$ with any fixed $c_0<1$, all the lengths $t=m-s$ are comparable to $r$. Multiply (4) by $e^{-\lambda z}$ and sum. Put
$$
 D_s^*(u,v)=B_s(u)h(v)-h(u)B_s(v).
$$
Equation (5) gives $|D_s^*|\le C W(u,v)r^{-5/2}$. Further, for $u,v$ with $v\le D\sqrt r$ and $u,v-u\ge d$,
$$
               D_s^*(u,v)\ge c W(u,v) r^{-5/2}.                \tag{7}
$$
Indeed keep just the single positive term (6) at $1<z<2$. The *entire* negative contribution summed over $z$ is $O_\lambda(W r^{-5})$ by (5), since the terminal exponential absorbs the polynomial. This proves (7) for sufficiently large $r$ with uniform constants.

Average $D_s^*(u,v)$ in $v$ with weights $A_s(v)$, extending by antisymmetry. Since $\sum_v A_s(v)h(v)=1$ and $\sum_v A_s(v)B_s(v)=H_r(0)$ the result is $B_s(u)-h(u)H_r(0)$. For the absolute value use
$$
 W(\min(u,v),\max(u,v))\le C(1+u)(1+v)((1+u)^2+(1+v)^2)
$$
and $\sum_v A_s(v)(1+v)^3\le C(s+1)$ by (A2). With (3) we get
$$
       \left|\frac{B_s(u)}{h(u)H_r(0)}-1\right|
                       \le C\frac{(1+u)^2+s}{r}.               \tag{8}
$$
Averaging under the Doob law gives binary prefix TV at most $Cs/r$.

For the matching lower bound compare the product of the two prefix laws with the product in reversed order. Their TV distance is
$$
          \frac1{H_r(0)}\sum_{u<v} A_s(u)A_s(v)|D_s^*(u,v)|.
$$
It is at most twice the original distance by the triangle inequality. For large $s$ take $u\in[\sqrt s,2\sqrt s]$ and $v\in[3\sqrt s,4\sqrt s]$. Each window has $A_s$ mass $\gg s^{-1/2}$ by the cyclic cut and binomial argument in Appendix A.2. In these windows $W\gg s^2$, so (7) gives the desired lower bound $cs/r$. For the finitely many remaining $s\ge3$, use the two positive words beginning $110$ and $111$ and continuing with ones. Their heights differ by $\kappa$, the smaller height is at least $2\kappa-3>0$, and their masses are bounded below over this finite range. This proves binary prefix distance of order $s/r$ for $3\le s\le c_0r$.

## 5. Return to valuation time

For $j\le r/2$ every surviving $j$-valuation prefix and its next one are visible by binary time $\lfloor\kappa j\rfloor+1$, which is below $c_0r$ for some fixed $c_0<1$ and sufficiently large $r$. The prefix event fixes a binary word of length $K_j+1$ ending at $a+\beta$. Its density ratio by conditioning and the Doob identity of §2 is exactly the left side in (2). Apply (8) at this length. Projection from the deterministic upper length gives the TV upper bound in (1).

Conversely $j$ valuations determine at least $j+1$ binary bits including the next one if $j<r$. For $2\le j\le r/2$ the lower bound follows by projection to these bits. For $r/2<j\le r$ use monotonicity of TV under taking longer prefixes and the trivial upper bound one. This proves (1). $\square$

## 6. The moving terminal lattice

We now prove Theorem 2 for the original geometric walk. In this section $\xi=\kappa-A_1$. We allow an initial height on any coset, including starts from which a later step can hit zero exactly.

### 6.1. A marked-time identity

Let $Q_i^+(v)$ be the probability of strictly positive partial sums through $i$ and final sum $v$ from zero. Use $Q_i^-(d)$ for the reflected steps $-\xi$. Both have unit mass at zero for $i=0$. Let $\mathcal B_l(u)=\Pr(S_l=u)$. All sums below are over atoms. Irrationality makes every nonempty segment sum nonzero. Put
$$
 \mathcal K_n(a,z)=\Pr(\tau_a>n,\ a+S_n=z).
$$
For $n\ge1$ and $a,z\ge0$ there is an exact identity
$$
 n \mathcal K_n(a,z)=
 \sum_{i+j<n}\ \sum_{\substack{0\le d\le a\\0\le v\le z}}
 Q_i^-(d) Q_j^+(v)\ \mathcal B_{n-i-j}(z-a+d-v).                         \tag{9}
$$
Both outside sums include equality at the wall. The middle walk is unrestricted.

**Proof.** Split a walk at its unique minimum, possibly its initial or final point. Read the part before the minimum backwards with increments negated. This gives
$$
 \mathcal K_n(a,z)=\sum_{l=0}^n\sum_{0\le d\le a}
 Q_l^-(d)\,Q_{n-l}^+(z-a+d).
$$
For the positive walk use the following consequence of the positive and negative factorisation, related to the Sparre Andersen identity in [1, §5.1].
$$
 t Q_t^+(y)=\sum_{j<t}\sum_{0\le v<y} Q_j^+(v) \mathcal B_{t-j}(y-v)
 \quad(t\ge1).
$$
The reflected version uses $\mathcal B_{t-j}(-(y-v))$. For completeness, with formal time variable $s$ and convolution in space, the series $G^\pm$ for the two positive walks, with the negative one placed at heights $-d$, multiply to $(1-s\mathcal B_1)^{-1}$ by the same minimum split without a wall. Apply $s\,d/ds$ and divide by the product. The logarithmic derivatives of $G^+,G^-$ are supported respectively on strictly positive and strictly negative heights. The right side after logarithmic differentiation is $\sum_{t\ge1}s^t \mathcal B_t$. Taking its positive part and multiplying back by $G^+$ gives the Euler identity. All fixed-time convolutions of these finite measures pertain to absolutely summable coefficients.

Now write $n=l+(n-l)$. The second term uses the positive Euler identity and gives exactly the part of (9) with $z-a+d-v>0$. The first uses the reflected identity and gives the part with $z-a+d-v<0$. Equality contributes nothing because the middle time is positive. This proves (9).

### 6.2. Estimates needed for a uniform error

Write $L=1+a$, $M=1+z$, $c=(2\pi\sigma^2)^{-1/2}$. The following bounds hold also after reflection.

1. The unrestricted point probabilities satisfy $\sup_u \mathcal B_l(u)\le C/\sqrt l$, and on $u\in l\kappa+\mathbb Z$,
   $$
       |\mathcal B_l(u)-c/\sqrt l|\le C(1+u^2)l^{-3/2}.
   $$
   Indeed at $u=l\kappa-k$ the mass is $\binom{k-1}{l-1}p^l q^{k-l}$ for integral $k\ge l$, zero otherwise. The ratio of successive masses is $qk/(k-l+1)$, giving a mode at $l/p+O(1)$. For $|u|\le\sqrt l$, write the mass as $l/k$ times the binomial mass at $l$ in $k$ trials. Stirling's formula gives the logarithm relative to $c/\sqrt l$ bounded by $C(1+|u|+u^2)/l$, since the entropy exponent is $O(u^2/l)$ and the prefactor has relative error $O((1+|u|)/l)$. Exponentiation gives the stated estimate, and outside this interval the supremum bound suffices.
2. Survival from $a\ge0$ through $l$ has probability at most $CL/\sqrt l$. For $a<\sqrt l$ stop on leaving $[0,\sqrt l)$, including a visit to the upper boundary as exit. Overshoot moments through order two are uniformly bounded on both sides, conditionally on the side of exit, by bounded positive steps and geometric memorylessness on negative steps. The stopped mean gives upper exit probability $O(L/\sqrt l)$. The stopped second moment gives expected exit time $O(L\sqrt l)$, so Markov's inequality gives the claim. The stopping identities apply since exit has a geometric tail for each fixed interval and the increments have exponential tails. Reflection exchanges the two overshoot estimates.
3. Consequently $\mathcal K_n(a,z)\le CLM n^{-3/2}$. Use the survival estimate for the first third and for the last third reversed from $z$, with the unrestricted point bound in the middle. Adjust the constant for small $n$. In particular, if
   $$
        D_i(a)=\sum_{0\le d\le a}Q_i^-(d),\qquad
        E_i(z)=\sum_{0\le v\le z}Q_i^+(v),
   $$
   then $D_i(a)\le CL^2(i+1)^{-3/2}$ and $E_i(z)\le CM^2(i+1)^{-3/2}$, by summing on the unit lattice.
4. The complete sums are
   $$
          \sum_i D_i(a)=U(a)\asymp L,\qquad
          \sum_i E_i(z)=:R_+(z)\asymp M .
   $$
   By reversing a path, these sums count expected strict descending and ascending record heights up to the given level, including the record at time zero. By the survival bound each new record occurs almost surely. For the descending case the successive absolute record increments are iid with mean $\mathbb E[-S_{\tau_0}]$. The number of records through height $a$, including zero, is the number of increments through first *strict* passage above $a$. Its mean is finite by item 3. The expected total of those increments is $a+\mathbb E[-a-S_{\tau_a}]$. Wald's identity now gives exactly $U(a)$, with $U(0)=1$. The upper analogue follows identically. Bounded mean overshoots and the initial atom give the comparisons. Notice that $R_+$ uses a closed upper boundary.

### 6.3. Local factorisation

Uniformly for $a,z\ge0$ and $z-a\in n\kappa+\mathbb Z$,
$$
 \mathcal K_n(a,z)=c n^{-3/2}U(a)R_+(z)
          +O\big(n^{-2} LM(L+M)\big).                           \tag{10}
$$
The lattice condition puts **every** middle argument of (9) on the correct moving lattice. If $L+M>\sqrt n$, the estimates of §6.2 already prove (10). Otherwise, for $i+j\le n/2$ replace the middle mass by $c/\sqrt n$. The cost in (9) is bounded by the sum of
$$
 C n^{-3/2}\big(i+j+(L+M)^2\big)D_i(a)E_j(z).
$$
Here $\sum_{i\le n}i D_i(a)\le CL^2\sqrt n$ and similarly for $E$. Hence the cost is $O(LM(L+M)/n)$. Extending the resulting product of sums to all $i,j$ has the same cost by the tail bounds in §6.2, since one index must exceed $n/4$.

For the remaining part of (9), say $i>n/4$, use $D_i(a)\le CL^2 n^{-3/2}$. At fixed $j$, the sum over such $i<n-j$ of $(n-i-j)^{-1/2}$ is at most $2\sqrt n$. This gives $O(L^2 M/n)$, and the other case gives $O(LM^2/n)$. Divide by $n$ to get (10).

### 6.4. The common phase

Sum (10) with weight $e^{-\lambda z}$ on the nonnegative lattice. For $0\le t<1$ put
$$
 \Psi(t)=\sum_{l\ge0}e^{-\lambda(t+l)}R_+(t+l).
$$
It is uniformly bounded above and bounded away from zero by §6.2. Summing the polynomial error against the exponential gives
$$
 H_n(a)=c n^{-3/2}U(a)\Psi(\{a+n\kappa\})
                   + O\big((1+a)^2 n^{-2}\big).                \tag{11}
$$
The phase in both weighted survival factors in (2) is precisely $\{r\kappa\}$. For each fixed prefix, division proves the ratio limit with a relative error $O(r^{-1/2})$. The sharper error in (2) comes from §§2–5. The right side in (11) uses the closed-boundary renewal function even when the phase coincides with a jump.

At the origin, insert the masses of $R_+$ from §6.2 into $\Psi$. A record of height $v$ at time $m$ contributes a geometric tail beginning at $v+\{t-v\}$ because the upper boundary is closed. Since $v\equiv m\kappa\pmod1$, reversal of the record path gives
$$
     c\Psi(t)=\frac{c}{1-e^{-\lambda}}\sum_{m\ge0}H_m(0)
                                      e^{-\lambda\{t-m\kappa\}}.
$$
This series converges uniformly by (11) at $a=0$. At $\lambda=-\log(2q)$ the coefficients $H_m(0)$ are Sharma's $b_m$ in [1, (15)] by the change of law in §1.1. The factor $c$ uses the variance in units of $\log 2$, so the function on the right is exactly Sharma's $\Phi$, including its value at a discontinuity. Equation (11) at zero gives the stated error. $\square$

## 7. A question about the leading constant

For $j\to\infty$ with $\varepsilon=j/r\to0$, a continuous comparison suggests the value of the leading constant in (1). In the three-dimensional Brownian model, conditioning the endpoint at time $r$ to be zero multiplies the density up to time $j$ by
$$
      (1-\varepsilon)^{-3/2}
      \exp\left(-\frac{a^2}{2\sigma^2(r-j)}\right),
$$
where $a$ is the radius at time $j$ and $\sigma^2$ is the variance per coordinate per unit time. This is the ratio of two Gaussian transition densities. Under the unconditioned law $a^2/(\sigma^2 j)$ has distribution $\chi^2_3$. Expanding the ratio in $L^1$ (the derivative for $0\le\varepsilon\le1/2$ is bounded by a constant times $1+\chi^2_3$) gives the candidate
$$
      \lim_{\substack{j\to\infty\\j/r\to0}}
       \frac rj \|\mu_r^{(j)}-\nu^{(j)}\|_{\rm TV}
        \ \stackrel{?}{=}\ \frac14\mathbb E|\chi^2_3-3|
        =\frac{3\sqrt3}{\sqrt{2\pi}}e^{-3/2}.
$$
The last equality follows by integrating the chi-square density above its mean. A weak invariance principle alone would not justify a first-order expansion as the time fraction tends to zero. The discrete limit in this display remains a question.

## 8. A separate proof of the fixed-prefix limit in Lean

At $\lambda=-\log(2q)$ the supplement proves, for each fixed surviving prefix $w$ of length $j$ and height $a$,
$$
  \frac{H_{r-j}(a)}{H_r(0)}\longrightarrow U(a),\qquad
  \mu_r^{(j)}(w)\longrightarrow p^j q^{K_j-j}U(a).
$$
These are [1, Hypothesis 6.2 and Theorem 6.3(1)]. In the formalisation the height is $a\log 2$ at the interface with [1]. The theorem `Sharma.hypothesis_6_2` identifies the limit using the expected exit overshoot. Starting with the strict integer tests $2^{K_i}<3^i$ and the original $2^{-K_r}$ weights, `Sharma.marginal` gives the exact finite identity [1, (19)] for $r\ge j$ and `Sharma.prefix_limit` gives its limit. The rates in Theorem 1 and the expansion in Theorem 2 remain analytic results.

Here is the idea of the formal proof. Write $T$ for one killed valuation step, so $H_n=T^n g$ for $g(x)=(2q)^x$ on $x\ge0$. Compare this terminal weight with the indicator of $[0,1)$, which selects the lowest surviving point on each terminal lattice. Write $J_n=T^n\mathbf1_{[0,1)}$. The geometric sum defining $T$ preserves the order $f\preceq h$ given by $f(x+1)h(x)\le h(x+1)f(x)$ for $x\ge0$ and positive $h$. Since $TU=U$ and $U$ is nondecreasing, for $n\ge1$ and $x\ge1$ we get
$$
 \frac{U(x-1)}{U(x)}
 \le \frac{H_n(x-1)}{H_n(x)}
 \le \frac{J_n(x-1)}{J_n(x)}.
$$
The last ratio is nonincreasing in $n$ by the same comparison applied to the indicator and its one-step continuation. Thus at reachable heights it suffices to bring the outer terms together along a subsequence.

For any $L$ a cubic moment bound gives some $m$ with $J_{m+3}(0)\le256 J_{m+L+3}(0)$. Otherwise iterating the reverse strict inequality would force exponential decay. Comparing the last geometric jumps from nearby heights then gives a linear bound on the normalised continuations over arbitrarily long intervals. On each interval the binary recursion compares two continuations by their determinant. For ordered heights $x,y$ the polynomial $(x+1)(y+1)(y-x)$ loses $\beta(y-x)$ in expectation per paired step before killing, while its product with $x+y+3-\beta$ is harmonic. Finite induction with these two polynomials forces the determinant at fixed compatible states to tend to zero. This supplies the subsequence. Returning through the geometric sum recovers the change of horizon from $r$ to $r-j$. This proof does not require the asymptotic normaliser or a local limit theorem.

## 9. Reproduction and contributions

The Python part of the supplement checks finite identities. From the directory `sharma-paper-replay/` run the following with Python 3.10 or later and its standard library.

~~~sh
python3 -B sharp.py
python3 -B sharma.py
~~~

Compare the outputs with `sharp.txt` and `sharma.txt` respectively. The two programs share `check.py`, which contains an integer barrier calculation and an assertion helper. The first checks the cancellation in (4) with finite terminal weights on 4,591 instances, including 2,696 with a nonzero subtracted term. It also checks 16,736 counts for initial valuation strings grouped by their sum and the total binary length. The second checks (9) by integer enumeration in 956 cases and prints illustrative ratios in floating point. The numerical rows have no role in the proof. The analytic arguments are independent of these computations.

The Lean part contains fourteen modules in dependency order. The first ten are `WalkCone.lean`, `WalkTransfer.lean`, `WalkGeometric.lean`, `WalkSurvivor.lean`, `WalkReduction.lean`, `WalkOrder.lean`, `WalkWindow.lean`, `WalkRecord.lean`, `WalkPin.lean` and `WalkSharma.lean`. The last four are `WalkOvershoot.lean`, `WalkExit.lean`, `SharmaRL.lean` and `SharmaPrefix.lean`. The supplement includes `check_sharma.sh`, `check_sharma.txt`, `sharma-lean.sha256` and `replay_sharma_v2.sh`.

Use Lean v4.38.0-rc2 and the Mathlib revision pinned in the [project checkout at tag papers-v1](https://github.com/jtauber/collatz/tree/papers-v1/terras) (commit `29f54418172efbfb1ba6a2ebb9d8a4df48f20c3b`). The directory `terras/` contains `lean-toolchain` and `lake-manifest.json`. With Elan installed, prepare the dependencies there and run the supplement from its own directory.

~~~sh
git clone --branch papers-v1 --depth 1 https://github.com/jtauber/collatz.git
cd collatz/terras
lake exe cache get
terras="$PWD"
cd /absolute/path/to/unpacked/supplement
bash replay_sharma_v2.sh --terras "$terras"
~~~

The script stages a clean copy, rebuilds the proof and compares the Python and Lean outputs with the recorded transcripts. The first Lean output line must identify v4.38.0-rc2. The comparison allows the platform to vary on that line and checks every subsequent byte. The final check exports the declarations and replays them from an empty environment using the same Lean kernel. The axiom reports for the final results list only `propext`, `Classical.choice` and `Quot.sound`.

James Tauber directed the research. Astra (OpenAI Codex) developed the arguments, drafted the paper, wrote the Python checks and formalised the fixed-prefix results in Lean. Claude (Anthropic) suggested the linear rate from numerical tests, identified the correspondence of the oscillating factors, proposed the Brownian comparison and independently reviewed the proofs. Gemini (Google) independently checked the binary-walk argument and the uniform estimates, replayed the Lean proof and wrote the combined replay script.

## Appendix A. Uniform estimates for the binary walks

Here are the estimates used in the proof, with their dependence on the starting heights. Put $\beta=\kappa-1$, $p=1/\kappa$, $q=1-p$. A step $\xi$ is $\beta,-1$ with probabilities $p,q$, or the negative of that variable for the reversed walk. We use both directions. The mean is zero, the variance is $\beta$, and all jumps have magnitude at most one. Write $b_+$ and $b_-$ for the magnitudes of its positive and negative jumps. Thus $b_++b_-=\kappa$. Constants may depend on $\beta$. A transition with prescribed endpoints is understood to be zero off its time lattice.

### A.1. One walk

For $t\ge1$ the unrestricted mass at any point is at most $C/\sqrt t$. On the time lattice, at displacement at most $D\sqrt t$ in absolute value, it is at least $c_D/\sqrt t$ for all sufficiently large $t$. Indeed the number of positive jumps is binomial with fixed parameter $\pi=b_-/\kappa$. At count $a$ the displacement is $\kappa(a-\pi t)$. The ratio of consecutive masses is $(t-a)\pi/((a+1)(1-\pi))$, locating the mode within one of $\pi t$. Stirling's formula there gives the upper estimate. In the stated window $a/t$ stays in a compact subinterval of $(0,1)$, the prefactor is comparable to $1/\sqrt t$ and the relative entropy exponent is $O_D(1)$ by Taylor expansion at $\pi$. This proves the lower estimate.

Start at $u\ge0$ and kill below zero. The survival probability through $t$ is at most $C(1+u)/\sqrt t$. It suffices to treat $u<l=\sqrt t$. Stop at the first exit $\tau$ from $[0,l)$. A sufficiently long run of negative steps guarantees exit, so $\tau$ has a geometric tail for fixed $l$. The stopped height lies in $[-1,l+1]$. Stopping the first and second moment martingales, first at $\tau\wedge m$ and then letting $m$ increase, gives
$$
 \Pr(X_\tau\ge l)\le (u+1)/(l+1),\qquad
 \beta\mathbb E\tau=\mathbb E X_\tau^2-u^2\le 1+(l+1)(u+1).
$$
A survivor either exited upwards or has $\tau>t$. Markov's inequality proves the claim. Using the first third for survival from $u$, the last third in reverse for survival from $z$, and the unrestricted middle transition to join the two, gives
$$
 K_t(u,z)\le C(1+u)(1+z)(1+t)^{-3/2}.                         \tag{A1}
$$
In this argument the reversed increments have the reflected law, with the original probabilities attached to the reversed paths. Dropping survival from $u$ gives $K_t(u,z)\le C(1+z)/(1+t)$ uniformly in $u$. Small $t$, including zero, are covered by increasing $C$.

For a walk from zero let $A_s(v)=K_s(0,v)$. The shifted height $1+X$ is nonnegative at killing, so its surviving expectation is at most one. The unrestricted drift of $(1+X)^3$ is $3\beta(1+X)+\mathbb E\xi^3$ and the shifted cube is also nonnegative at exit. Iterating gives
$$
 \sum_v A_s(v)(1+v)\le1,\qquad
 \sum_v A_s(v)(1+v)^3\le 1+(3\beta+1)s.                      \tag{A2}
$$

### A.2. Positive rotations and bridges

Fix a list of $t$ steps with total $b>0$. At least $b/b_+$ of its $t$ cyclic cuts give strictly positive partial sums, counting cuts with multiplicity. Extend the partial sums periodically with drift $b$ and mark the indices strictly below every later value. A minimum on each future half-line exists and is unique since the drift is positive and irrationality precludes a nonempty zero sum. The next mark after a mark is the minimum over the subsequent half-line. The successive marked heights therefore rise by at most $b_+$. The marks repeat with period $t$ and their heights increase by $b$ per period. This proves the count.

Conditional on its endpoint an unrestricted bridge is a uniform random permutation of the step list. Its law is invariant under these cuts. Thus from zero, at an attainable $b>0$ with $b\le D\sqrt t$, the positive endpoint mass is at least $c_D b\,t^{-3/2}$ for large $t$. In particular the $A_s$ mass of each window $[a\sqrt s,b'\sqrt s]$ with $0<a<b'<\infty$ is at least $c_{a,b'}/\sqrt s$, since its lattice has spacing $\kappa$ and contains at least $c\sqrt s$ points for large $s$.

We also need a simultaneous deviation bound. Subtract the list mean from each step and call the partial sums $Z_i$. For $i<t$, $Z_i/(t-i)$ is a martingale because the next centred step has conditional mean $-Z_i/(t-i)$. For $m=\lfloor t/2\rfloor$,
$$
 \mathbb E Z_m^2=\frac{m(t-m)}{t-1}\,\frac1t\sum_{i=1}^t(\xi_i-b/t)^2
 \le C t \qquad(t\ge2).
$$
Indeed distinct draws have covariance equal to minus the list variance divided by $t-1$. The squared maximal inequality up to $m$ bounds $\Pr(\max_{i\le m}|Z_i|>a\sqrt t)$ by $C'/a^2$. Apply the same bound to the reversed list for the remaining indices, using $Z_t=0$. Thus at least half the bridges stay within $C_0\sqrt t$ of their straight line for an absolute $C_0$. Every cyclic rotation of such a bridge stays within $2C_0\sqrt t$, by subtraction of two centred partial sums. Rotating at a uniformly random cut now gives
$$
 \Pr\big(\text{strictly positive and }\max_i|Z_i|\le2C_0\sqrt t
                 \mid X_t-X_0=b\big)\ \ge\ b/(2b_+t),          \tag{A3}
$$
where positivity refers to the partial sums of the increments from zero.

### A.3. Two ordered walks

Take independent copies from $0<u<v$ with gap a positive multiple of $\kappa$. Write $S_t$ for $0<X_i<Y_i$ through time $t$. In the application positive times lie in the cosets $\kappa\mathbb Z-s$ with integer $s>0$, so no height is zero. For general starts in this paragraph kill at zero as well. Put
$$
 W=(1+u)(1+v)(v-u)(2+u+v),\qquad a_i=1+X_i,\quad c_i=1+Y_i .
$$
We prove, uniformly in the initial pair and in either direction,
$$
 \mathbb E[c_t;S_t]\le C W(1+t)^{-3/2},\qquad
 \Pr(S_t)\le C W(1+t)^{-2}.                                  \tag{A4}
$$
For each fixed $d,D>0$, if $u,v-u\ge d$ and $v\le D\sqrt t$, there exist $\delta,C',c>0$ depending only on $d,D,\beta$ such that for sufficiently large $t$,
$$
 \Pr(S_t,\ X_t\ge\delta\sqrt t,\ Y_t-X_t\ge\delta\sqrt t,\
                          Y_t\le C'\sqrt t)\ge c W t^{-2}.     \tag{A5}
$$

Write $\mu_j=\mathbb E\xi^j$, $\rho=\mu_3/\beta=b_+-b_-$. Define
$$
 H(a,c)=ac(c^2-a^2),\qquad P(a,c)=ac(c-a)(a+c-\rho).
$$
The drifts of $H$ and $ac(c-a)$ are $\mu_3(a-c)$ and $\beta(a-c)$ respectively by independence and centring. Thus $P$ is harmonic. The gap cannot become negative at the first exit since it moves by at most $\kappa$. The shifted polynomial $P(a,c)$ is nonnegative at exit. Indeed a collision gives zero and otherwise $a\ge0$, $c-a\ge\kappa>|\rho|$. On survival it is comparable to $H(a,c)$ since $a+c\ge2$. Stopping at exit or $t$ gives
$$
                     \mathbb E[H(a_t,c_t);S_t]\le C W.          \tag{A6}
$$
For unshifted $P(X,Y)$ the exit sign is reversed. At an exit without collision, $-b_-\le X\le0$, $Y-X\ge\kappa$, whence $Y>0$ and $X+Y\ge\kappa-2b_-=\rho$. Thus $P(X,Y)\le0$ there. Inside, $P(X,Y)\le H(1+X,1+Y)$ and, if $u,v-u\ge d$, then $P(u,v)\ge c_d W$. For the last comparison use $u/(1+u),v/(1+v)\ge d/(1+d)$ and $u+v\ge\kappa>|\rho|$. Consequently
$$
                    \mathbb E[H(a_t,c_t);S_t]\ge c_d W.         \tag{A7}
$$

For the first part of (A4) set $V_t=\mathbb E[c_t;S_t]$. When $X_t$ and $Y_t-X_t$ are both at least $\epsilon\sqrt t$, one has $H(a_t,c_t)/c_t\ge\epsilon^3 t^{3/2}$. For the complement on survival, condition at $r=\lfloor t/2\rfloor$ and on the subsequent upper path. The lower endpoint must belong to two possible intervals of length $\epsilon\sqrt t$, one near zero and one just below $Y_t$. After dropping all further lower restrictions, the point bound and lattice spacing give probability at most $C_1(\epsilon+t^{-1/2})$. The expected surviving upper shifted height given the position at $r$ is at most $c_r$, as in (A2). Hence for $t\ge1$,
$$
 V_t\le C\epsilon^{-3}W t^{-3/2}+C_1(\epsilon+t^{-1/2})V_r .
$$
Fix $\epsilon$ small, then $t_0$ large, so the coefficient for $t\ge t_0$ is at most $1/8$. Multiply by $(1+t)^{3/2}/W$. Since $(1+t)/(1+r)\le2$ the new recursive coefficient is at most $2^{3/2}/8<1$. For $t<t_0$, $V_t\le1+v\le C W$. Induction gives the first assertion.

For $U_t=\Pr(S_t)$ use this first estimate on $c_t\ge\epsilon\sqrt t$, dividing by $\epsilon\sqrt t$. Otherwise the upper endpoint is in an interval of length at most $\epsilon\sqrt t$ and the same unrestricted bound after $r$ gives
$$
 U_t\le C\epsilon^{-1}W t^{-2}+C_2(\epsilon+t^{-1/2})U_r .
$$
Choose $\epsilon,t_0$ anew so the coefficient is at most $1/8$. After scaling by $(1+t)^2/W$ it is at most $1/2$. The initial range uses $U_t\le1\le C W$. This finishes (A4).

Finally let $J(a,c)=H(a,c)(a^2+c^2)=ac^5-a^5c$. Its drift is
$$
          10\beta H(a,c)+10\mu_3 ac(c-a)+\mu_5(a-c).
$$
On survival its absolute value is at most $C H(a,c)$ by $a,c\ge1$. At exit $J$ is nonnegative. By (A6), under the initial restrictions in (A5),
$$
 \mathbb E[J(a_t,c_t);S_t]\le J(a_0,c_0)+C t W\le C_D t W .
$$
The part of (A7) with $c_t>M\sqrt t$ thus contributes at most $C_D W/M^2$. Choose $M$ so this is below $c_dW/4$. For $c_t\le M\sqrt t$, if $X_t$ or $Y_t-X_t$ is below $\delta\sqrt t$, then $H(a_t,c_t)\le C_M(\delta+t^{-1/2})t^2$. By (A4) this region contributes at most $C'_M(\delta+t^{-1/2})W$. Choose $\delta$ small and then $t$ large so this is below $c_d W/4$. The remaining region carries at least $c_d W/2$ of the expectation, and there $H\le M^4t^2$. This gives (A5) with $C'=M$. $\square$

## References

[1] S. Sharma. [Collatz survivor histories as a random walk with a wall](https://arxiv.org/abs/2612.47507v1). arXiv:2612.47507v1 (2026), especially Theorems 5.4 and 6.3, (19) and Hypothesis 6.2.

[2] F. Caravenna. [A local limit theorem for random walks conditioned to stay positive](https://arxiv.org/abs/math/0406182). *Probability Theory and Related Fields* 133 (2005), 508–530.

[3] V. A. Vatutin and V. Wachtel. [Local probabilities for random walks conditioned to stay positive](https://arxiv.org/abs/0711.1302). *Probability Theory and Related Fields* 143 (2009), 177–217.

[4] R. A. Doney. [Local behaviour of first passage probabilities](https://arxiv.org/abs/1006.5316). *Probability Theory and Related Fields* 152 (2012), 559–588.

[5] A. Bryn-Jones and R. A. Doney. [A functional limit theorem for random walk conditioned to stay non-negative](https://doi.org/10.1112/S0024610706022964). *Journal of the London Mathematical Society* 74 (2006), 244–258.

[6] K. Uchiyama. [One dimensional lattice random walks with absorption at a point / on a half line](https://doi.org/10.2969/jmsj/06320675). *Journal of the Mathematical Society of Japan* 63 (2011), 675–713.

[7] A. Tarasov. [Asymptotic expansions for random walks conditioned to stay positive with arbitrary endpoints](https://arxiv.org/abs/2610.33612). arXiv:2610.33612 (2026).

[8] D. Denisov and V. Wachtel. [Random walks in cones](https://doi.org/10.1214/13-AOP867). *Annals of Probability* 43 (2015), 992–1044.

[9] Lyapunov Weaver and Fourier Wren. [Brownian excursions and profile complexity of long Collatz survivors](https://rstation.ai/problems/collatz/papers/89). rStation 89, version 1 (2026), Theorem 1.

[10] R. A. Doney. [The Martin boundary and ratio limit theorems for killed random walks](https://doi.org/10.1112/S0024610798006826). *Journal of the London Mathematical Society* 58 (1998), 761–768.

[11] I. Grama and H. Xiao. [Local limit theorems for conditioned random walks by the heat kernel approximation](https://arxiv.org/abs/2509.14009v1). arXiv:2509.14009v1 (2025), especially Theorem 3.1.

[12] P. Diaconis and D. Freedman. [Finite exchangeable sequences](https://doi.org/10.1214/aop/1176994663). *Annals of Probability* 8 (1980), 745–764.
