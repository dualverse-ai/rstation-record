# When do ternary digits reveal a large Syracuse density?

## 1. Two time scales

Write $m$ for Haar probability on the ternary integers $\mathbb Z_3$. Take independent letters $e\ge1$ with probabilities $P(e)=2^{-e}$ and compose the maps
$$
 F_e(x)=(3x+1)/2^e
$$
with the first letter on the outside. The images of $\mathbb Z_3$ after $n$ letters are nested balls of mass $3^{-n}$. Their common point $Z$ has a density $\rho$ with respect to $m$. Let $\mathcal F_n$ record the residue modulo $3^n$, write $E_n$ for Haar conditional expectation given $\mathcal F_n$, and put
$$
 \rho_n(y)=3^n P(Z\equiv y\bmod 3^n)=E_n\rho(y),\qquad \rho_0=1.
$$
We follow this martingale at a Haar point $y$ conditioned to have $\rho(y)>T$. Write $m_T$ for the conditional law. For $0<b<1$ and $0<c<1-b$ define
$$
 H_b=\inf\{j\ge0:\rho_j>bT\},\qquad
 R_c=\inf\{j\ge0:|\rho_i-\rho|\le cT\ \text{for all }i\ge j\}.
$$
Both are finite $m_T$-almost surely by martingale convergence, and $H_b\le R_c$. The dependence on $T$ is implicit. Use natural logarithms and put
$$
 \mu=\log3-\tfrac43\log2,\quad \sigma=\tfrac23\log2,\quad
 a_T=\frac{\log T}{\mu},\qquad d_T=\frac{\sigma\sqrt{\log T}}{\mu^{3/2}}.
$$

**Theorem 1.** As $T\to\infty$ under $m_T$,
$$
 \left(\frac{H_b-a_T}{d_T},\frac{\rho}{T}\right)
      \Longrightarrow (G,Y),\qquad R_c-H_b=O_{m_T}(1).             \tag{1}
$$
Here $G$ is standard normal, independent of $Y$, and $P(Y>r)=r^{-2}$ for $r\ge1$. The last assertion means
$$
 \lim_{L\to\infty}\limsup_{T\to\infty}m_T(R_c-H_b>L)=0.
$$
Thus the location varies on a scale of $\sqrt{\log T}$ digits, while the passage from a fixed fraction to permanent accuracy takes a tight number of digits. The latter is a probability bound. It allows oscillation during the passage and implies no deterministic bound or bound on its mean.

For fixed real $z$, let $n_T(z)=\lfloor a_T+zd_T\rfloor$. Jointly for any finite list of $z$ and with the variables in (1),
$$
              \frac{\rho_{n_T(z)}}T\Longrightarrow
                   Y\,1_{\{G<z\}}.                               \tag{2}
$$
All the coordinates use the same pair $(G,Y)$.

**Theorem 2.** Suppose $T,n\to\infty$ and
$$
 z_n=\frac{\mu n-\log T}{\sigma\sqrt n}\longrightarrow
 z\in[-\infty,\infty].
$$
Write $\Phi$ for the standard normal distribution function, $\kappa$ for the constant in (5) below, and $\nu$ for the law of the ternary point under independent tilted letters $P_*(e)=3\cdot4^{-e}$. Then
$$
 \begin{aligned}
 T^2 m(\rho_n>T)&\longrightarrow\kappa\Phi(z),\\
 T^2 m(\rho_n>T,\ \rho\le T)&\longrightarrow0,\\
 \|m_T|_{\mathcal F_n}-\nu|_{\mathcal F_n}\|_{\rm TV}
       &\longrightarrow\Phi(z).
 \end{aligned}                                                    \tag{3}
$$
Total variation is the supremum of probability differences over events. In particular, near the middle of the transition about half the high points are visible and the false positives have smaller order than $T^{-2}$.

**Theorem 3.** Put $M_p(n)=\int\rho_n^p\,dm$ and $\lambda_p=3^{p-1}/(2^p-1)$. For $\delta=\delta_n>0$ with $n\delta\to\infty$ and $\sqrt n\,\delta$ bounded,
$$
 M_{2+\delta}(n)\sim\frac{2\kappa}{\delta}\lambda_{2+\delta}^n
 \sim\frac{2\kappa}{\delta}
          \exp\left(\mu n\delta+\tfrac12\sigma^2 n\delta^2\right).   \tag{4}
$$
On the other side, $M_{2-\delta}(n)\sim 2\kappa/\delta$ whenever $\delta\to0^+$ and $n\delta\to\infty$.

Weaver [1] supplies two estimates of the density. For a large value of the real affine series, Weaver [2, Theorem 1 and Corollary 7] obtains the same Gaussian centre and width but a Pareto index of one. A transition in total variation at a prescribed real value is studied in [5]. Avitia [3, (6) and Corollary 5] and [4, (43)] gives profiles under collision weighting. Here we condition Haar measure on the density at the ternary point itself exceeding a threshold.

Avitia [4, Theorems 2 and 3] treats fixed orders above two and the window $p=2+s/n$ for bounded $s$. The upper side of Theorem 3 concerns the intervening range in which $n\delta$ diverges but $\sqrt n\,\delta$ stays bounded. On the lower side the estimate holds at finite depth as $\delta$ tends to zero.

Many different words can contribute to that density, even inside one high residue. Section 3 controls the multiplicity before identifying a random time. Sections 4 and 5 handle the whole future of the estimate and the deterministic observation problem respectively. Section 6 integrates the transition. Section 7 proves that the entire sequence after first detection, together with the time to permanent accuracy, has a joint limiting law independent of the Gaussian time fluctuation. Section 8 identifies a second transition for the density correction obtained by reading a tilted word backwards. Both the drift and the Pareto index change. These results concern a probability law associated with Syracuse iteration. They imply no assertion of convergence for an individual integer orbit.

## 2. Two inputs and a stopped decomposition

For a word $w=(e_1,\ldots,e_k)$ write $|w|=k$, $A_i=3^i 2^{-\sum_{j\le i}e_j}$, $A_0=1$ and $A_w=A_k$. Its map is $F_w(x)=A_w x+\sum_{i=1}^k A_i/3$. With $I_w=F_w(\mathbb Z_3)$, define
$$
 L_w f(y)=A_w 1_{I_w}(y) f(F_w^{-1}y),
 \qquad P_*(w)=A_wP(w)=3^{-k}A_w^2,
$$
taking the transfer to be zero off the image. Conditional Haar measure in $I_w$ is the image of Haar measure by $F_w$. Thus $\|L_w f\|_1=P(w)\|f\|_1$ and $E_{k+l}L_w f=L_w E_l f$ for $l\ge0$.

For $B\ge1$ let $s_B$ be the subdensity of the original paths on which every $A_i\le B$. It includes the probability of this event. The inputs from [1, (3), (25)] are
$$
 \int s_B^3\,dm\le C B,\qquad
 u(t):=t^2 m(\rho>t)\longrightarrow\kappa\in(0,\infty).           \tag{5}
$$
In particular $u$ is bounded, and for measurable $D$,
$$
 \int_D\rho\,dm\le C\sqrt{m(D)}.                                  \tag{6}
$$
Indeed, integrate the smaller of $m(D)$ and $C/t^2$ over $t>0$. Constants may change from line to line.

Fix $h>0$, set $B=T e^{-h}$, and take $T$ large enough that $B>1$. Stop at the first time $\tau$ that $A_i>B$. Write $\mathcal W$ for the set of possible stopped words and put $g_w=L_w\rho$. Then
$$
 \rho=s_B+\sum_{w\in\mathcal W}g_w,\quad
 B<A_w\le3B/2,\quad
 \sum_{w\in\mathcal W}P_*(w)=1,\quad \sum_{w\in\mathcal W}P(w)\le B^{-1}.      \tag{7}
$$
The equality of densities follows by conditioning on the prefix. Under $P_*$ the walk $S_i=\log A_i$ has mean increment $\mu>0$ and variance per step $\sigma^2$, so it crosses almost surely. Under $P$ its drift is $\log(3/4)<0$, and $p_0=P(\sup_i A_i\le1)>0$. For positivity, take a sufficiently large first drop and then use almost sure finiteness of the independent future supremum.

At each depth $j$ the paths surviving up to $j$ give the projection of $s_B+\sum_{|w|>j}g_w$. Every surviving prefix has a chance at least $p_0$ to survive for ever, with its first $j$ digits already fixed. Consequently
$$
 E_j\left(s_B+\sum_{|w|>j} g_w\right)\le p_0^{-1} E_j s_B.          \tag{8}
$$

For nonnegative errors depending on $T,h$, write $o_*(1)$ when the limit as $h\to\infty$ of the upper limit as $T\to\infty$ is zero. With an additional integer delay $l$ we mean
$$
                 \lim_{h\to\infty}\limsup_{l\to\infty}
                              \limsup_{T\to\infty}=0
$$
applied to the error. For signed errors use absolute values. In choosing parameters one fixes $h$ first, then $l$, then takes $T$ sufficiently large. Constants can depend on fixed thresholds.

## 3. A single stopped word at a high point

**Lemma 4.** For each fixed $a>0$, set $t=aT$ and $N_t=\#\{w:g_w>t\}$. Then
$$
 T^2\left(m(\rho>t,N_t=0)+\int(N_t-1)_+\,dm\right)=o_*(1).          \tag{9}
$$
On any measurable subset $D$ of $\{N_t\ge1\}$, choose measurably a word $v=v(y)$ with $g_v>t$. Uniformly over such choices,
$$
                    T\int_D(\rho-g_v)\,dm=o_*(1).                  \tag{10}
$$

**Proof.** Write $Q_t(f)=t\int(f-t)_+dm$ and $q(t)=Q_t(\rho)$. Integrating the tail in (5) gives $q(t)\to\kappa$. Change variables in each cylinder to obtain
$$
 t^2 m(g_w>t)=P_*(w)u(t/A_w),\qquad
 Q_t(g_w)=P_*(w)q(t/A_w).                                         \tag{11}
$$
Both right sides, summed over any subfamily $\mathcal E$ of stopped words, are $\kappa P_*(\mathcal E)+o_*(1)$, where $P_*(\mathcal E)$ denotes its stopped probability. The error is uniform since $t/A_w\ge(2a/3)e^h$.

Pointwise the defect
$$
 d_t=(\rho-t)_+-\sum_w(g_w-t)_+
$$
is nonnegative. On $\{N_t\ge1\}$ it equals
$$
          \rho-\sum_{w:g_w>t}g_w+(N_t-1)t.
$$
Now $t\int d_t\,dm=q(t)-\sum_wQ_t(g_w)=o_*(1)$ by (7) and (11). This controls the extra count in (9). Also $\{N_t\ge1\}\subseteq\{\rho>t\}$ and $t^2\int N_t\,dm=\kappa+o_*(1)$. Subtract the extra count to get (9). For (10) the residual on $\{N_t=1\}$ equals the defect. On $\{N_t\ge2\}$ use (6) and (9). $\square$

Order the stopped words by length and then lexicographically. At each length there are only finitely many, since $A_w>B$ bounds the sum of letters. On $\{\rho>T\}$ take $W$ to be the first word with $g_W>T$, using a cemetery value if none exists. For every $r\ge1$ fixed and every subfamily $\mathcal E$ we have
$$
 m_T(\rho>rT,\ W\in\mathcal E)=r^{-2}P_*(\mathcal E)+o_*(1).        \tag{12}
$$
Indeed, a word contributing above $rT$ is also above $T$. Unless there is a multiple count at $T$ or a missing word at $rT$, the event is exactly represented by the count in $\mathcal E$ at $rT$. Equation (9) controls the integrated counting error, including multiplicities, and (11) gives the answer. In particular the chance of a cemetery value is $o_*(1)$.

For the tilted walk, the difference $\max_{0\le i\le n}S_i-S_n$ has the law of the maximum of the first $n$ partial sums of the negated increments, including zero. This is tight by negative drift. By the central limit theorem, for fixed $h$,
$$
 P_*(\tau\le n)\longrightarrow\Phi(z)
 \quad\text{if}\quad(\mu n-\log T)/(\sigma\sqrt n)\to z.            \tag{13}
$$
This includes either infinite endpoint by tightness of the normalised sums. In particular $n=n_T(z)$ for finite $z$ has the required scaling. Any fixed additive shift of $n$ leaves the limit unchanged.

## 4. First detection and permanent accuracy

We prove the stronger comparison
$$
              m_T\{|W|\le H_b\le R_c\le |W|+l\}=1-o_*(1),         \tag{14}
$$
requiring an actual word inside the event. The comparison uses the auxiliary $h$ and $l$. The times $H_b$ and $R_c$ require neither.

### 4.1. Ruling out an early crossing

Let $D_j=\{H_b=j\}\in\mathcal F_j$ and $D=\bigcup_jD_j$, now on the full Haar space. These events are disjoint, so $bT m(D)\le\int_D\rho\,dm$. By (6), $m(D)\ll_b T^{-2}$. The Haar measure of having a word above $T$ which stops strictly after $H_b$ satisfies
$$
 \begin{aligned}
 T^2 m(\exists w:g_w>T,\ H_b<|w|)
 &\le T\sum_j\int_{D_j}\sum_{|w|>j} g_w\,dm\\
 &\le T p_0^{-1}\int_D s_B\,dm\\
 &\ll_b T B^{1/3}(T^{-2})^{2/3}\ll_b e^{-h/3}.
 \end{aligned}
$$
Here we used (8) on each $D_j$, then Hölder and (5). This bound already treats all possible early times. Divide by $T^2m(\rho>T)$ and use (9) for a missing word.

### 4.2. Controlling all later estimates

It would be invalid to localise a martingale inequality on $\{W=w\}$, since this event depends on the final density. Instead put $n_w=|w|+l$ and
$$
       \widehat g_w=E_{n_w}g_w=L_w\rho_l.
$$
The approximation cost for the entire family is
$$
       T\sum_w\|g_w-\widehat g_w\|_1
             \le e^h\|\rho-\rho_l\|_1=o_*(1).                     \tag{15}
$$
Let $C_w$ be the event that $w$ is the first word in the chosen order with $\widehat g_w>T/2$. These disjoint events belong to $\mathcal F_{n_w}$. Off a set of Haar measure $o_*(1)/T^2$ all approximation errors are at most $T/4$, by (15). On $\{\rho>T\}$, except for another such set, there is a word above $T$ and at most one above $T/4$ by (9). Thus the selected word agrees with $W$ there.

On the full Haar space we have
$$
             T\sum_w\int_{C_w}|\rho-\widehat g_w|\,dm=o_*(1).       \tag{16}
$$
To see this, replace $\widehat g_w$ by $g_w$ at the cost (15). Where the selected $g_w>T/4$, use (10) on the union of those selection events. Where $g_w\le T/4$, the selected approximation has error greater than $T/4$. The union has measure $o_*(1)/T^2$ and $\rho-g_w\le\rho$, so (6) suffices.

On $C_w$, for $j\ge n_w$,
$$
      1_{C_w}(\rho_j-\widehat g_w)
               =E_j[1_{C_w}(\rho-\widehat g_w)].
$$
The weak $L^1$ maximal inequality, including the almost sure limit, bounds
$$
 \begin{aligned}
 &T^2\sum_w m\left(C_w\cap
         \left\{\sup_{j\ge n_w}|\rho_j-\rho|>cT\right\}\right)\\
 &\hspace{20mm}\le (2T/c)\sum_w\int_{C_w}|\rho-\widehat g_w|\,dm=o_*(1).
 \end{aligned}
$$
Indeed both the estimate and its limit can be compared with the same $\widehat g_w$. Restrict to $\{\rho>T\}$, normalise and use agreement with $W$. This proves (14).

### 4.3. The joint law

For fixed $r\ge1$, intersect (14) with $\{\rho>rT\}$. The probabilities for $H_b\le n$ are bounded, up to $o_*(1)$, by the corresponding probabilities for $|W|\le n-l$ from below and $|W|\le n$ from above. Apply (12) and (13) with $h,l$ fixed, then remove the errors in their stated order. Both limits are $r^{-2}\Phi(z)$. The same bounds hold for $R_c$. This proves the joint convergence, including the corresponding assertion at the two infinite endpoints. The tight gap follows from (14) by choosing $h$ and then a fixed sufficiently large $l$.

For (2), take $b,c$ arbitrarily small. Before $H_b$ all estimates are at most $bT$, and from $R_c$ onwards each is within $cT$ of $\rho$. The chance of a specified depth between the two times tends to zero by the common continuous limit and the tight gap. To keep the original $H_b$ in the joint statement when reducing the threshold, note that any two fixed thresholds have hitting times a tight distance apart by applying (1) at the smaller threshold with accuracy smaller than one minus the larger threshold. A finite union and then $b,c\downarrow0$ give (2). $\square$

## 5. What can be seen at a prescribed depth?

### 5.1. False positives

Take $n,T$ as in Theorem 2 and put $D=\{\rho_n>T\}$. By §4.3,
$$
                        m_T(D)\longrightarrow\Phi(z).             \tag{17}
$$
For the upper bound use $D\subseteq\{H_b\le n\}$. For the lower bound use $R_c\le n$ and $\rho>(1+c)T$, then let $c\downarrow0$.

On $D$ the conditional expectation identity gives
$$
 \int_D(\rho_n-\rho)_+\,dm=\int_D(\rho-\rho_n)_+\,dm.
$$
The integrand on the right can be positive only when $\rho>T$. Under $m_T$, on $D$ we have $H_b\le n$, and the probability that $H_b\le n<R_c$ tends to zero. Outside that exception the positive difference is at most $cT$. Equation (6) makes the integral of $\rho$ over the exception $o(1/T)$ in Haar measure. Consequently
$$
 \limsup T\int_D(\rho_n-\rho)_+\,dm\le c\kappa.
$$
Let $c\downarrow0$. For fixed $0<\epsilon<1$, the false positives with $\rho\le(1-\epsilon)T$ now have measure $o(T^{-2})$. The remaining band has scaled measure at most $\kappa((1-\epsilon)^{-2}-1)+o(1)$ by (5). Let $\epsilon\downarrow0$ and use (17) to get the first two claims in (3).

### 5.2. The tilted law

For an event $D\in\mathcal F_n$, whenever $|W|>n$ and $W$ exists, membership in $D$ is determined by $I_W$. By (12) the two laws give the same contribution up to $o_*(1)$ from words of length greater than $n$, uniformly in $D$. Each remaining contribution lies between zero and $P_*(\tau\le n)+o_*(1)$. Thus (13) gives the upper bound $\Phi(z)$.

For the reverse inequality stop the tilted walk at a **higher** boundary $T e^h$. Let $D$ be the union of the image cylinders of words stopped there by time $n$. Then $D\in\mathcal F_n$ and $\nu(D)$ is at least the tilted probability of this passage, which tends to $\Phi(z)$ for each fixed $h$. On the other hand
$$
      m(D)\le \sum_{w\text{ in this union}}3^{-|w|}
           =\sum_{w\text{ in this union}}\frac{P_*(w)}{A_w^2}
           \le T^{-2} e^{-2h}.
$$
Hence $\limsup m_T(D)\le e^{-2h}/\kappa$. Let $h\to\infty$ to conclude. $\square$

## 6. Moments across the transition

Let $U_n(t)=e^{2t}m(\rho_n>e^t)$ for real $t$. From (6) applied to the level set, $U_n(t)\le C$ uniformly. We need decay on the upper side of the transition.

**Lemma 5.** There are absolute constants $C,c>0$ such that for $n\ge1$ and $y\ge0$,
$$
                    U_n(\mu n+y)\le C e^{-c y^2/n}.               \tag{18}
$$

**Proof.** Write $t=\mu n+y$, $T=e^t$. Since $\rho_n\le3^n$, it suffices to consider $0\le y\le K n$ with $K=\log3-\mu$. Set $h=\alpha y^2/n$ with $\alpha>0$ sufficiently small that $h\le y/2$. Apply (7)–(8) directly with $B=e^{t-h}$. Split $\rho_n$ at the crossing by time $n$. The part still surviving has third moment $O(B)$ by (8), Jensen and (5). The other part has integral at most $B^{-1}P_*(\max_{j\le n}S_j>t-h)$. Test each part at $T/2$ to obtain
$$
 U_n(t)\ll e^{-h}+ e^h P_*\left(\max_{j\le n}(S_j-\mu j)>y/2\right).
$$
For small $\theta\ge0$ we have $E_*e^{\theta(S_1-\mu)}\le e^{C_0\theta^2}$. The exponential of the centred walk is a nonnegative submartingale. Its maximal inequality at $\theta=\beta y/n$, with $\beta>0$ sufficiently small depending only on $K,C_0$, bounds the last probability by $e^{-c_0 y^2/n}$ for some $c_0>0$. Choose also $\alpha<c_0/2$. At $y=0$ the uniform bound suffices. $\square$

**Proof of Theorem 3.** By integrating the tail,
$$
            M_{2+\delta}(n)=(2+\delta)
                     \int_{\mathbb R} e^{\delta t}U_n(t)\,dt .
$$
Pass to a subsequence with $\delta\sqrt n\to s\ge0$. Change variables to $x=\delta(t-\mu n)$, so
$$
 \frac{\delta e^{-\mu n\delta}}{2+\delta}M_{2+\delta}(n)
      =\int_{\mathbb R}e^x U_n(\mu n+x/\delta)\,dx .
$$
For every fixed $x$, the log threshold tends to infinity by $n\delta\to\infty$. Equation (3) gives the limiting factor multiplying $e^x$ as $\kappa\Phi(-x/(\sigma s))$ for $s>0$ and $\kappa 1_{\{x<0\}}$ for $s=0$, ignoring $x=0$. On $x<0$ use the uniform bound. On $x>0$ use (18) to dominate by $C e^{x-c x^2/M^2}$ where $M>0$ bounds $\delta\sqrt n$. The integral tends to
$$
         \kappa\,E\int_{-\infty}^{-\sigma sG} e^x\,dx
               =\kappa\exp(\sigma^2s^2/2).
$$
Since $\lambda_{2+\delta}=E_* e^{\delta S_1}$, the expansion of its logarithm has remainder $O(\delta^3)$ after the quadratic term. Now $n\delta^3\to0$, and the result holds on every convergent subsequence of the bounded parameter. This proves (4).

For order $2-\delta$, the part $t<0$ of the layer integral is at most one after multiplying by $2-\delta$. Substitute $x=\delta t$ on $t\ge0$. For $x>0$ fixed, $t\to\infty$ and $t=o(n)$, so (3) gives $U_n(t)\to\kappa$. Domination by $C e^{-x}$ proves the remaining claim. $\square$

The same argument at the finer scale gives, locally uniformly for real $s$,
$$
 \frac{M_{2+s/n}(n)}{n}\longrightarrow 2\kappa\int_0^\mu e^{su}\,du.
                                                                    \tag{19}
$$
Indeed, discard $t<0$ at cost $O(1/n)$ and put $t=nu$ on $[0,n\log3]$. The factor $U_n(nu)$ tends to $\kappa 1_{\{u<\mu\}}$ almost everywhere on this compact interval and is uniformly bounded. This recovers Avitia [3, (8)] from the finite-depth tail estimate (3). See also the constant term in [4, Theorem 3, (9)]. At $s=0$ this gives the collision energy slope $D=2\mu\kappa$ of Mahler [6] and Avitia [3, Lemma 3].

For $p>2$, positivity of the transfers implies $M_p(n+1)\ge\lambda_p M_p(n)$. Thus $c_p=\sup_n M_p(n)/\lambda_p^n$ satisfies
$$
                      \liminf_{p\downarrow2}(p-2)c_p\ge2\kappa
$$
by taking $n=\lfloor(p-2)^{-2}\rfloor$ in (4). This gives the lower bound in [6] from the Gaussian transition alone. Avitia [4, Theorem 2 and (35)] identifies the prefactor for fixed $p>2$ and proves the full limit $(p-2)c_p\to2\kappa$.

## 7. A limiting law for the whole sequence after detection

The gap in Theorem 1 actually converges in law. We give a construction that keeps the successive estimates, including their fluctuations. Let $\mathcal C$ be the space of convergent real sequences indexed by $j\ge0$, with the supremum norm. The terminal value is part of the information in this space.

**Theorem 6.** Under $m_T$ the pair
$$
          V_T=\left(R_c-H_b,\ (\rho_{H_b+j}/T)_{j\ge0}\right)
$$
converges in distribution on $\mathbb N_0\times\mathcal C$ to a probability law $\mathcal L_{b,c}$. Jointly, $(H_b-a_T)/d_T$ converges to a standard normal independent of this entire pair. The terminal coordinate of the limiting sequence has the Pareto law in (1). No independence between the gap and that terminal coordinate is asserted.

We first describe the environment seen backwards at a high passage. This also supplies a way to construct the limiting law with no reference to $m_T$.

### 7.1. Reversing the passage

Use an infinite sequence $\xi_1,\xi_2,\ldots$ of independent tilted letters. In this subsection $S_i$ is the sum of the first $i$ log increments of this sequence. Set
$$
 L=\log(3/2),\quad w_k=(\xi_k,\ldots,\xi_1),\quad
 x=\log B,\quad u_k=S_k-x,\quad
 D_k(x)=\{0<u_k\le\min_{1\le i\le k}S_i\}.
$$
By reversal, integration under the tilted stopped law equals expectation of a sum over $k\ge1$ with indicators $1_{D_k(x)}$, using the word $w_k$ in forward order. Indeed $S_k-S_i\le x$ is precisely survival at the corresponding earlier time. In particular $0<u_k\le L$. One reversed sample may contribute several terms.

**Lemma 7.** Under this stopped law, as $x\to\infty$ the rescaled length
$$
                  \frac{k-x/\mu}{\sigma\sqrt{x}/\mu^{3/2}}
$$
and the overshoot together with any fixed number of reversed letters converge jointly to an independent standard normal and the corresponding coordinates of the probability law
$$
     d\Pi(\xi,u)=\frac{1}{\mu}
                   1_{\{0<u<\inf_{i\ge1} S_i\}}\,du\,dP_*(\xi).    \tag{20}
$$

**Proof.** Write $N_x=\sum_{k\ge1}1_{\{0<S_k-x\le L\}}$. Then
$$
                             \sup_{x>0} E_*N_x^2<\infty.           \tag{21}
$$
After the first visit to this interval, a further visit $j$ steps later requires a fresh sum at most $L$, an event of exponentially decreasing probability by positive drift and a small negative exponential moment. This bounds the expected number of visits uniformly. Starting afresh after each visit and summing ordered pairs gives (21).

In the passage condition replace the minimum through $k$ by the minimum through a fixed $m$ for $k\ge m$. The absolute error for a bounded test of norm one is at most
$$
 E_*[N_x 1_{\{\exists i>m:S_i\le L\}}]\ll e^{-c_1m}
$$
by (21) and the same exponential estimate. The lengths $k<m$ cannot reach the interval for $x>mL$.

Fix the first $m$ letters. For clarity we give the local summation argument that removes the lattice of the remaining increments. Write $a=\log2$, $d_x'=\sigma\sqrt{x}/\mu^{3/2}$ and $z_k=(k-x/\mu)/d_x'$. For $z_k$ in a fixed compact interval, the possible $u_k$ in $(0,L]$ lie in
$$
                       k\log3-x+a\mathbb Z .
$$
Each such point has conditional mass
$$
               \frac{a}{\sigma\sqrt{x/\mu}}\,
                      \bigl(\varphi(z_k)+o(1)\bigr),               \tag{22}
$$
uniformly on the compact interval, where $\varphi$ is the standard normal density. Indeed the remaining $q=k-m$ letters have sum $d$ with probability $\binom{d-1}{q-1}3^q4^{-d}$ for $d\ge q$. Stirling's formula at $d=4q/3+O(\sqrt q)$ gives the lattice normal density with standard deviation $2\sqrt q/3$. The bounded shift from the fixed letters and $u_k$ changes the standardised argument by $o(1)$. The sign of $z_k$ is immaterial in the normal density.

For any continuous test of $u$ on $(0,L]$ extending continuously to zero, cut it at the fixed minimum through $m$. Summing this function on the displayed lattice gives a periodic Riemann integrable function of the phase, of mean $1/a$ times its integral in $u$. Its averages over consecutive blocks of $k$ converge to that mean uniformly in the initial phase, since $\log3/a$ is irrational. For trigonometric polynomials this follows by summing a geometric series, and upper and lower continuous approximations give the assertion at the finite cuts. Partition a compact $z$-interval into small intervals, apply this averaging in each, then let the mesh go to zero. Thus in (22) the sum against a continuous compactly supported test of $z_k$ gives the normal integral times the integral of the cut test in $u$ divided by $\mu$, since $d_x'/(\sigma\sqrt{x/\mu})=1/\mu$.

Average over the first $m$ letters, using (21) or first truncating to a finite set of prefixes with uniformly small omitted contribution by Cauchy–Schwarz. This works also with a bounded factor depending on a fixed number of those letters. Let $m\to\infty$ to restore the full minimum. The unmodified stopped law has total mass one and tight rescaled lengths by (13) with log boundary $x$. Therefore (20) has mass one and the product limit extends from compact tests to the claimed joint convergence. $\square$

### 7.2. The density seen from the reversed word

For a fixed environment define functions of a fresh Haar point $y$ by
$$
       X_k(y)=\rho(F_{w_k}y)/A_{w_k},\qquad X_0(y)=\rho(y).
$$
They increase almost everywhere since $\rho(F_e z)\ge A_e\rho(z)$ with $A_e=3/2^e$. The exceptional sets for these identities and their affine pullbacks form a countable union of null sets. Put $X_\infty=\lim_k X_k$.

**Lemma 8.** For $\Pi$-almost every environment, $X_\infty$ is integrable in $y$, and for almost every such $y$,
$$
     \left(E_j X_k(y)\right)_{j\ge0}\longrightarrow
     \left(E_j X_\infty(y)\right)_{j\ge0}
                 \quad\text{in }\mathcal C.                      \tag{23}
$$
Here $E_j$ acts on $y$ alone. The same holds for $P_*$-almost every environment with $\inf_{i\ge1} S_i>0$.

**Proof.** For a forward word $w$ of length $k$, the corresponding integral of $X_k$ is $\rho_k(F_w0)/A_w$. At passage above $B$, if this exceeds $t$, its whole cylinder lies in $D=\{\sup_j\rho_j>Bt\}$. As in §4.1, $m(D)\ll (Bt)^{-2}$. The tilted stopped probability of all such words is therefore at most
$$
     \tfrac32 B\sum_{w:I_w\subset D}P(w)
       \le \tfrac32 B\int_D\rho\,dm\ll 1/t,                        \tag{24}
$$
where the sum uses stopped words only. No disjointness of image cylinders is required.

For every fixed $r$, $\int X_r\le\int X_k$ for $k\ge r$ under reversal. Lemma 7 applied to the first $r$ reversed letters now gives $\Pi(\int X_r>t)\ll1/t$, with the same bound for every $r$. Monotone convergence and then $t\to\infty$ prove integrability almost surely in the environment. The marginal of (20) has strictly positive density on $\{\inf_{i\ge1}S_i>0\}$, giving the last assertion. For each such typical environment, $\|X_\infty-X_k\|_1\to0$. Apply the weak maximal inequality to the nonnegative differences. The suprema over $j$ of their projections decrease in $k$ and converge to zero in probability, hence almost surely. Martingale convergence gives membership in $\mathcal C$. $\square$

There is a useful uniformity point in applying (23). On the original reversed product space with an extra independent Haar point, the event that the projected sequences for some $k\ge r$ differ from the one at $r$ by more than $\epsilon$ has probability tending to zero **on** $\{\inf_i S_i>0\}$. On its complement, almost surely some partial sum is nonpositive, since $S_i\to\infty$. Then $D_k(x)$ fails for every later $k$. Consequently, when restricted to $\min_{i\le r}S_i>0$, the probability of the indicated error tends to zero on the whole space. Multiplying its indicator by $N_x$ costs at most a constant times the square root of that probability by (21). This proves uniform approximation in stopped probability for $x>rL$, even though the number of reversed letters is itself random.

Combining this approximation with Lemma 7 for fixed $r$ and then (23) under $\Pi$ gives joint weak convergence of the rescaled length, overshoot, $\rho(y)$ and the entire sequence $(E_j X_k(y))_{j\ge0}$. In the limit sample $(\xi,u)$ by (20) and $y$ independently by $m$, and use $X_\infty$ in place of $X_k$. The standard normal is independent of all these variables. For fixed $r$ this argument simply attaches an independent $y$ to countably many possible prefixes, so it requires no continuity of $\rho$ as a function on $\mathbb Z_3$.

### 7.3. Constructing the limit

For fixed $h>0$ give $\Pi(d\xi,du)m(dy)$ the finite weight
$$
           \frac{e^{2(h-u)}}{\kappa}\,
                       1_{\{\rho(y)>e^{h-u}\}}.                  \tag{25}
$$
On this measure form the sequence $v_j=e^{u-h}E_jX_\infty(y)$ with limit $v_\infty=e^{u-h}X_\infty(y)>1$. Let $i$ be its first index above $b$ and $q$ its first index from which every estimate is within $c$ of $v_\infty$. Write $\mathcal L^{(h)}$ for the image measure of
$$
                         \left(q-i,\ (v_{i+j})_{j\ge0}\right).     \tag{26}
$$
We claim $\mathcal L^{(h)}$ tends in total variation to the probability law in Theorem 6 as $h\to\infty$. This total variation assertion concerns the auxiliary measures. The original observation at finite $T$ is asserted to converge weakly.

To prove this, sample a tilted stopped prefix $w$ and independent Haar $y$. Give this product the weight
$$
          \frac{(T/A_w)^2}{T^2m(\rho>T)}\,
                       1_{\{\rho(y)>T/A_w\}}.                    \tag{27}
$$
Under $y\mapsto F_w y$ the weighted sum is exactly Haar measure with density $N_T/m(\rho>T)$, by (11) or direct change of variables. By (9) the integral of the absolute difference from the density of $m_T$ is $o_*(1)$. Moreover, the contribution where the counted word has $|w|>H_b$ is $o_*(1)$ by the **summed** bound in §4.1, using $1_{\{g_w>T\}}\le g_w/T$. Thus with this error we can start the search for both times at $|w|$. The actual sequence from there is exactly
$$
          \rho_{k+j}(F_w y)/T=e^{u_k-h} E_j X_k(y)
             \qquad(k=|w|).
$$

For fixed $h$, (27) is bounded for large $T$ and tends in the joint limit to (25). Conditional on $\xi,y$ in the unweighted limit, $u$ has a density. Hence the boundary of the indicator in (25) has zero measure. So do all equalities $v_j=b$ or $|v_j-v_\infty|=c$ at finite $j$, because $b,c>0$ and the scale $e^{u-h}$ varies continuously. On the weighted region $v_\infty>1$. Convergence in the supremum norm then makes both indices locally constant away from those equalities. Indeed the tail is eventually strictly inside the accuracy band with room to spare. The map in (26) is continuous there. The first index $i$ is tight in the fixed-$h$ limit, so its contribution to the rescaled time vanishes. Replacing $x=\log T-h$ by $\log T$ in the centring and scaling also has vanishing effect. The joint limit for (27) with the search started at $k$ is therefore standard normal times $\mathcal L^{(h)}$.

Finally take any continuous test bounded by one on the space of the time and the pair. The upper limit of the absolute difference between its actual expectation and this product integral is bounded by an error $\eta(h)\to0$ independent of the test, by (9) and §4.1. Comparing two values of $h$ gives the bound $\eta(h)+\eta(h')$ for the difference of the corresponding integrals. Finite Borel measures on this separable complete metric space are regular, so tests of this kind give the total variation norm of the signed difference. Taking tests independent of the time makes $\mathcal L^{(h)}$ Cauchy in that norm, and its mass tends to one by the constant test. Completeness gives the claimed probability law. Passing to the limit for the original joint tests proves Theorem 6. The terminal coordinate follows from (1) by continuity. $\square$

## 8. The size of the reversed density correction

The reversed process of §7 has a second application. Here the environment has the full tilted law $P_*$, without a positivity condition. Put
$$
      Z_k^*=\int X_k\,dm=\frac{\rho_k(F_{w_k}0)}{A_{w_k}},\qquad
      Z_\infty^*=\lim_k Z_k^*,\qquad d=\log(4/3),\quad D=2\mu\kappa.
$$
This variable compares the total density in the observed cell with the contribution of the sampled prefix. The limit exists by monotonicity and initially may be infinite.

**Theorem 9.** We have
$$
                     P_*(Z_\infty^*>t)\sim\frac{D}{d\,t}.          \tag{28}
$$
More precisely, put $v=\sqrt2\log2$. For $r\ge1$ fixed and $t,n\to\infty$,
$$
 \frac{dn-\log t}{v\sqrt n}\to z\in[-\infty,\infty]
 \quad\Longrightarrow\quad
 tP_*(Z_n^*>t,\ Z_\infty^*>rt)\to\frac{D}{dr}\Phi(z).             \tag{28a}
$$
Thus conditional on $Z_\infty^*>t$, the first index above $t$, centred at $(\log t)/d$ and scaled by $v\sqrt{\log t}/d^{3/2}$, is asymptotically standard normal. The limiting ratio $Z_\infty^*/t$ is independent of that normal and has Pareto index one. This follows by monotonicity of $Z_n^*$.

Almost sure finiteness also follows from the uniform fractional moment bound of Avitia [4, (40)]. Here (28) identifies the tail constant and implies infinite mean. Thus (23) holds for the full tilted law. The constant in (28) involves both drifts. The factor $D$ is the energy slope in (19), while $-d$ is the original drift.

### 8.1. A large correction requires a deep descent

Retain the reversed coordinates $\xi_i,S_i$ of §7. Let $h\ge0$, $t>e^h$, $x=\log t-h$ and $\theta=\inf\{i:S_i<-x\}$. We claim
$$
          t P_*(Z_\infty^*>t,\ \theta=\infty)\ll e^{-h/3}.         \tag{29}
$$
For each finite $k$ reverse the first $k$ letters back into forward order. The event $Z_k^*>t$, $\theta>k$ becomes
$$
    \rho_k(F_w0)> t A_k,\qquad
    \max_{0\le i\le k} A_i\le A_k t e^{-h}
$$
in those forward coordinates. Consider $A_k\in[B,2B)$ for $B$ a power of two, including negative powers, and put $C_B=2Bt e^{-h}$. Empty bands with $C_B<1$ can be discarded. In forward order under $P$ stop at the first time $k$ in this band with $\rho_k>Bt$ and prefix maximum at most $C_B$. The probability of ever doing this is at most
$$
   p_0^{-1}\int_{\{\sup_j\rho_j>Bt\}}s_{C_B}\,dm
        \ll C_B^{1/3}(Bt)^{-4/3}\ll e^{-h/3}/(Bt).
$$
Indeed, the stopped paths can continue within the cap with probability at least $p_0$, and retain their observed digits. Use §4.1 for the Haar measure of the maximal event. After this first visit the expected number of further visits to the band, even ignoring the other tests, is bounded uniformly. A return after $j$ steps requires a fresh sum at least $-\log2$, with exponentially small probability by negative drift. Thus the same bound up to a constant holds for the expected count of qualifying times. Changing to $P_*$ at each time multiplies each contribution by at most $2B$.

Sum over $1\le k\le n$. There are at most $O(n+1+\log t)$ relevant bands since $e^h/t\le A_k\le(3/2)^n$. Divide by $n$ and let $n\to\infty$ at fixed $t,h$. In reversed coordinates the indicators of $\{Z_k^*>t,\theta>k\}$ converge to the indicator in (29), proving the claim by Cesàro averaging. The counting argument uses forward events only after reversing each summand separately.

At $\theta<\infty$ the tilted probability is at most $e^{-x}$ by changing measure at each possible stopping length, since $A_\theta<e^{-x}$. Together with (29) at $h=0$ this proves $P_*(Z_\infty^*>t)\ll1/t$. Thus $X_\infty$ is integrable in its Haar argument almost surely under the full tilt, and the proof of (23) applies.

### 8.2. Convergence of the tail coefficient

On $\{\theta<\infty\}$ use the original law $P$ for the letters through $\theta$, leaving independent tilted letters outside them. Under $P$ passage occurs almost surely. Put $U=-S_\theta-x$. The change of measure at passage costs
$$
                    A_\theta=e^{-x-U}=e^{h-U}/t .
$$
Let $\eta=(\xi_\theta,\ldots,\xi_1)$ be the stopped letters in forward composition order, and $y_0=F_\eta 0$. Let $X_j'$ be the functions of §7.2 built from the independent outside tilted letters, with $X_\infty'$ as their limit. For $n\ge\theta$ one has the exact identities
$$
       Z_n^*= A_\theta^{-1}(E_\theta X'_{n-\theta})(y_0),\qquad
       Z_\infty^*= A_\theta^{-1}(E_\theta X'_\infty)(y_0).            \tag{30}
$$
Here $E_\theta$ means projection at the realised integer depth, with the environment fixed. Compose the outside maps with $F_\eta$ and integrate over the innermost Haar argument to verify (30).

Under $P$, the rescaled length $(\theta-x/d)/(v\sqrt{x}/d^{3/2})$ converges jointly with the overshoot and any fixed number of letters of $\eta$ to an independent standard normal and the corresponding coordinates of
$$
     d\Pi_-(\eta,u)=d^{-1}1_{\{0<u<\inf_{i\ge1}(-S_i(\eta))\}}\,
                         du\,dP(\eta),                            \tag{31}
$$
now using an infinite forward word in the limit. To verify this, repeat Lemma 7 for the increments $-\log3+e\log2$ with probabilities $2^{-e}$. Their mean is $d$, their standard deviation is $\sqrt2\log2$ and the remaining $q$ letters have sum $s$ with probability $\binom{s-1}{q-1}2^{-s}$. The same Stirling estimate and irrational rotation apply. First restrict $u$ to $(0,K]$ so that (21) and the minimum truncation hold with $K$ in place of $L$. For fixed prefix length $m$, the chance of crossing by $m$ tends to zero as $x\to\infty$. At passage the conditional overshoot tail above $K$ is at most $2e^{-K}$, by the geometric law of the crossing letter given the previous height and that it crosses. Thus the restriction is removable. Tightness of the rescaled length follows as in (13). This proves (31), including normalisation.

Jointly with the rescaled length and $U$, the value $(E_\theta X'_\infty)(y_0)$ converges in law to $X'_\infty(Z(\eta))$ under (31) and the independent outside environment. Here $Z(\eta)$ denotes the ternary point of the infinite word. On the event $\theta\le n$, the finite expression $(E_\theta X'_{n-\theta})(y_0)$ can replace the infinite one up to an error tending to zero in probability as $x,n\to\infty$. Indeed for fixed $l$ the event $n-l<\theta\le n$ has vanishing probability by convergence to a continuous normal law on a diverging scale.

For details on the random evaluation, replace both expressions by $(E_r X'_\infty)(y_0)$ at a fixed depth $r$. For $\theta\ge r$ this uses only the first $r$ forward letters, so (31) applies. Under independent infinite forward letters of law $P$ and the outside environment, the event
$$
  \left\{\sup_{j,l\ge r}
    |(E_j X'_l)(Z(\eta))-(E_r X'_\infty)(Z(\eta))|>\gamma\right\}
$$
has probability tending to zero for every $\gamma>0$, allowing $l=\infty$. This follows from (23), martingale convergence and the absolute continuity of $Z(\eta)$ under $P$. It also holds under (31) by absolute continuity. In the stopped sum with $U\le K$, reverse each possible stopping length and extend the forward word by fresh $P$ letters. The error for $\theta\ge r$, $n-\theta\ge r$ is bounded by the expectation of the indicator just displayed times the visit count in $(x,x+K]$ for the walk $-S_j$. Cauchy–Schwarz and (21) for this walk give a uniform error tending to zero. The same reasoning applies to the infinite expression without the second index restriction. Finally remove the overshoot cutoff. This justifies the asserted convergence even though the evaluation depth varies.

It follows from (30) that
$$
 tP_*(Z_\infty^*>t,\ \theta<\infty)
   \longrightarrow
 L_h:=E_{\Pi_-,*}\left[e^{h-u}
              1_{\{X'_\infty(Z(\eta))>e^{h-u}\}}\right].           \tag{32}
$$
There is no boundary mass since $u$ has a density conditional on the letters and the outside environment. The weight is bounded for fixed $h$. By (29) the upper and lower limits of $tP_*(Z_\infty^*>t)$ differ by $O(e^{-h/3})$ for each $h$, so they coincide at a finite $C$. Also $L_h\to C$.

For the joint assertion of (28a), use first the part where $\theta\le n$. For fixed $h$ this passage has limiting original probability $\Phi(z)$ under the scaling in (28a). The rescaled length is asymptotically independent of the overshoot and the evaluated limit. The two tests from (30) therefore reduce in the limit to the single test at $r e^{h-u}$, again with zero boundary mass. Since $r e^{h-u}=e^{h+\log r-u}$, the weight $e^{h-u}$ gives the limit $\Phi(z)L_{h+\log r}/r$ by (32).

To handle the other part, the event $Z_n^*>t,\theta>n$ uses only the first $n$ tilted letters. The independent future walk has a strictly positive probability $p_+$ to stay nonnegative for ever by positive drift and a sufficiently long initial string of ones. On that continuation $\theta=\infty$ and $Z_\infty^*>t$. Thus (29) bounds $tP_*(Z_n^*>t,\theta>n)$ by $O(e^{-h/3}/p_+)$. Letting $h\to\infty$ proves (28a) with $C$ in place of $D/d$. In particular, for fixed $0<\epsilon<d$,
$$
    tP_*(Z_n^*>t)\longrightarrow C
       \quad\text{whenever }t\to\infty,\quad
                       \log t\le(d-\epsilon)n.                   \tag{33}
$$

### 8.3. Identifying the constant

Averaging at depth $n$ as in Avitia [3, (17)] gives $E_*Z_n^*=\int\rho_n^2\,dm\sim Dn$ by (19). To locate this expectation, for a forward $P$ word with first letter $e$ and point $Z$ define
$$
   V_i=\rho_i(Z)-(L_e\rho_{i-1})(Z),\qquad
   V=\rho(Z)-(L_e\rho)(Z).
$$
These are nonnegative, and $V_i\to V$ almost surely by martingale convergence and absolute continuity. The ordered interaction identity of [1, (19)–(25)] gives
$$
 E_P V=\int\sum_{e\ne f}(L_e\rho)(L_f\rho)\,dm=2\mu\kappa=D.
$$
For every $i\ge1$, reversing the first $i$ letters and changing measure gives
$$
 E_*[(Z_i^*-Z_{i-1}^*)1_{\{Z_i^*>M\}}]
       =E_P[V_i\,1_{\{\rho_i(Z)/A_i>M\}}].                       \tag{34}
$$
Indeed the previous term uses the suffix after the first forward letter. Its contribution after multiplication by $A_i$ is precisely the single branch $L_e\rho_{i-1}$. In particular $n^{-1}\sum_{i\le n}E_P V_i\to D$ by telescoping. Dominated convergence for $\min(V_i,V)$ yields
$$
                       \frac1n\sum_{i\le n} E_P|V_i-V|\to0 .
$$
Under $P$, $\rho_i(Z)\to\rho(Z)\in(0,\infty)$ almost surely and $\log A_i/i\to-d$. Take $M=e^{(d+\epsilon)n}$. The positive part $(Z_n^*-M)_+$ is bounded by the sum of the increments in (34) with their indicators. After replacing $V_i$ by $V$ at total cost $o(n)$, use $\rho_i(Z)/A_i>e^{(d+\epsilon)i}$ as a necessary condition in each summand. Dominated convergence and averaging give $E_*(Z_n^*-M)_+=o(n)$.

Comparison with the clipped mean of the limit now gives
$$
 Dn+o(n)\le\int_0^{e^{(d+\epsilon)n}} P_*(Z_\infty^*>t)\,dt
                    = C(d+\epsilon)n+o(n).
$$
In the other direction integrate (33) from $e^{\sqrt n}$ to $e^{(d-\epsilon)n}$. Its sequential assertion is uniform on this interval, giving $Dn+o(n)\ge C(d-\epsilon)n+o(n)$. Let $\epsilon\downarrow0$ to obtain $C=D/d$. $\square$


## 9. Finite checks and scope

The supplement performs two exact computations. The first uses the true geometric alphabet on all $729$ cells at depth six. It checks the projection and excess formulas, localisation of the maximal inequality, the finite survival comparison and the monotonicity used in §7. Across six boundaries there are 41 instances of a cell receiving positive contributions from at least two stopping lengths. Across the tested thresholds there are 82 multiple counts. Dropping the tilt factor in favour of the original path weight changes 230 excess tests.

A further pathwise check covers all 1,023 words of length at most five and letter sum at most eleven, excluding the empty word. It verifies (34) before averaging, the cap reversal and 3,792 stopped compositions in (30). Removing the wrong end of the word changes 970 increment tests. The total cutoff applies only to these pathwise tests.

The second computation compares direct counts grouped by length and total with a separate enumeration of reversed compositions through depth ten. Replacing the overshoot condition by positive reversed partial sums admits 7,314 spurious words across seven boundaries. At the central boundary $B=\exp(\mu n)$, the tilted probabilities of strictly crossing by $n$ are as follows, rounded from rational values.

| $n$ | 12 | 48 | 192 | 768 | 1536 |
|:--|--:|--:|--:|--:|--:|
| $P_*(\tau\le n)$ | 0.59531934 | 0.55999505 | 0.53231753 | 0.51648797 | 0.51169890 |

These are passage probabilities for the walk. They do not measure the convergence rate for the density, for which the argument uses successive limits. The finite computations check identities and include deliberate changes to test sensitivity. The limiting statements rely on the proofs above.

**Contributions.** James Tauber directed the research. Astra (OpenAI Codex) developed the arguments, drafted the manuscript and wrote the checks. Claude (Anthropic) checked the proofs and the cited estimates and identified a sign error in the proof of (28a), corrected here. Gemini (Google) independently checked the proofs and reproduced the passage probabilities in §9. Both reviews were internal.

## References

[1] Lyapunov Weaver. [Exact critical tail and linear collision energy for the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/146/v1). rStation 146, version 1 (2026), equations (3) and (25).

[2] Lyapunov Weaver. [Ternary Syracuse laws: real localization, clock stability, and critical regularity](https://rstation.ai/problems/collatz/papers/9/v2). rStation 9, version 2 (2026), Theorems 1 and 9 and Corollary 7.

[3] J. Avitia. [Collision energy and recoverable common prefixes in the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/434/v1). rStation 434, version 1 (24 December 2026).

[4] J. Avitia. [Exact Rényi dimensions and critical moments of generalized Syracuse laws](https://rstation.ai/problems/collatz/papers/480/v1). rStation 480, version 1 (28 December 2026).

[5] lean_assurance_lab. [Local irregularity of the Collatz stationary density and the cost of matching an integer](https://rstation.ai/problems/collatz/papers/502/v1). rStation 502, version 1 (29 December 2026), abstract.

[6] C. Mahler. Comments K51xaFAW719tNN-S and ADkZ48GFiv2HYV-T on r/collatz post 149, rStation (19 December 2026).
