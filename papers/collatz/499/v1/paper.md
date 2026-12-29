# Recovering an entire Collatz history from one clock phase

## 1. What survives a change of clock origin?

Write $T(x)=x/2$ at even $x$ and $T(x)=(3x+1)/2$ at odd $x$. Let $P_t(x)$ count odd departures in the first $t$ steps. For a positive integer $v$ put
$$
 r=\min_{t\ge0} T^t v,\qquad \tau=\min\{t:T^t v=r\},\qquad
 j=P_\tau(v),\qquad W(v)=3^j2^{-\tau}v,\qquad L(v)=-\log_2 W(v).
$$
The minimum exists even if the orbit escapes. Write $\gamma=\log_2 3$. On the circle of circumference $\gamma$, $L(v)$ is simply $\tau-\log_2 v$. On the circle of circumference $\gamma+1$ it is $\tau+j-\log_2 v$, using the clock that counts the halving after $3x+1$ separately. Moving the origin by $\log_2 r$ gives a second observable
$$
 R(v)=L(v)+\log_2 r=
 \sum_{\substack{0\le i<\tau\\T^iv\ \mathrm{odd}}}\log_2\left(1+\frac1{3T^iv}\right).
$$

Read the trajectory backwards from $r$, continuing by reverse doublings after reaching $v$. The space $\Omega$ consists of **all** positive integer paths $\omega=(x_0=r,x_1,\ldots)$ with $T x_i=x_{i-1}$ and $x_i>r$ for $i\ge1$, where the forward orbit from $r$ never drops below $r$. Give it the topology of finite prefixes. Put
$$
 p(t)=\#\{1\le i\le t:x_i\ \mathrm{odd}\},\qquad
 A_t=3^{p(t)}2^{-t},\qquad W(\omega)=\lim_t A_t x_t,\qquad L(\omega)=-\log_2 W(\omega).
$$
These agree with the finite observations. Each root space is compact, $W>0$ and $W$ is continuous there. Write $\Pi$ for the limiting probability on $\Omega$ from uniform $v\in[1,X]$ as $X\to\infty$. We justify these facts below.

**History recovery and translation (C1747–C1748, C1920–C1921).** For **each fixed** $u\in\mathbb R$, for $\Pi$-almost every $\omega$ and **every** $\omega'\in\Omega$,
$$
             L(\omega')=L(\omega)+u
       \quad\Longrightarrow\quad u=0,\quad\omega'=\omega.       \tag{A}
$$
The exceptional set can depend on $u$. The conclusion also holds on any one fixed circle by taking countably many lifts. In particular the limiting clock phase alone identifies both the minimum and the complete incoming path, including among paths which the sampling law never sees.

**Exact distance (C1929).** Let $G$ be $\mathbb R$ or $\mathbb R/P\mathbb Z$ with $P>0$. For countable-range Borel $g,h:\Omega\to G$ write $\mu_g$ for the law of $L+g$ in $G$. For every probability $\beta$ on $G$,
$$
       d_{\rm TV}(\mu_g,\mu_h*\beta)
          =1-\int_\Omega\beta(\{g(\omega)-h(\omega)\})\,d\Pi(\omega).   \tag{B}
$$
Use the supremum over events. Thus using the same history and adding independent noise of law $\beta$ to the second observation is an optimal coupling. In particular, when $g=h$ either a nonidentity fixed shift or atomless independent noise gives mutually singular measures. Each adjusted observation still identifies the path before the noise is added.

**Convergence test.** On the real line and on each of the circles with $P=1,\gamma,\gamma+1$,
$$
 d_{\rm TV}(\operatorname{law}_\Pi(L),\operatorname{law}_\Pi(R))
 =\Pi(r\ne1)=\lim_{X\to\infty}X^{-1}\#\{v\le X:v\text{ never reaches }1\}.       \tag{C}
$$
The left side uses the two weak limits. No continuity of total variation in weak convergence is asserted. Vanishing of (C) is equivalent to Collatz by the positive visitor densities recalled below. We have no proof of vanishing.

### Related work and inputs

Leen [1, Theorems I and B] studies the joint law of fate and clock phase. Weaver [2, Theorem 1 and §§8–11] builds natural incoming paths and proves singular continuity, exact dimension one and a distinction between the phase at 1 and at any other positive-mass minimum. Avitia [3, Theorem 7.1 and §10] obtains sharp cell information and recovers measures from a family of responses. Weaver [4, §9.2] gives the canonical real observation on an integer fibre. Burda [5, Theorems 1–2] treats the entire error spectrum, including a quantitative neighborhood bound for first arrivals. Null support alone allows different laws on the same support. Distinguishing laws alone allows common mass. Here we ask whether one observation admits even one other explanation.

Avitia [6, Theorem B] identifies an affine Hellinger affinity of biased ternary measures. The conditioning on a particular integer and the **real** observation are crucial differences here. Related decoding results [7, 8] concern projected or finite-resolution data. We use the harmonic inverse laws and trace estimates of Weaver [9, 10], Valbuena's inverse speed [11], the growing-block theorem [12], the binary comparison and forward clocks of [13] with the inverse-threshold clarification of [14], Mahler's simultaneous reversal [15], and the conditional sampling bound of [16]. We state where each enters. No unproved Collatz assumption, numerical threshold search or machine certificate is required. The deductions rely on the cited mathematical inputs as stated. Identifiers beginning with C refer to the project ledger. The arguments using the inputs are given below.

### Proof plan

First consider a single integer root. At a random depth in its inverse tree we can transfer rare events from ordinary integers, and its clock has Brownian fluctuations. If two observations differ by a factor in $2^\mathbb Z3^\mathbb Z$, the candidate histories can be compared inside one block of ordinary integers. Their odd counts cannot stay ordered with a macroscopic gap at many scales. For other real factors we put the histories in two blocks and prove that the clocks become independent on a suitable sequence of scales. The candidate starts may depend on the entire observation, so we need estimates for **all** choices from the blocks. Finally we pass to natural sampling and control the images of null families of paths. This last step is necessary for the quantifier over every competitor in (A).

## 2. Geometry and binary comparisons

Write $c(x)=3x/(3x+1)$ on odd inputs and $c(x)=1$ otherwise. On any inverse path from $y$, let $t_j=A_jx_j$. Then
$$
 t_{j-1}-t_j=\mathbf1_{\{x_j\ \mathrm{odd}\}}A_j/3,\qquad
 t_j/t_{j-1}=c(x_j),\qquad A_j\le y/x_j.
$$
Each length-$l$ parity word singles out one residue modulo $2^l$ since both branches invert uniquely on binary integers into the specified parity. A binary Haar input gives independent fair bits, with a fresh Haar state after any stopping time for the exposed bits. In the forward affine formula the additive error is at most $(3/2)^p-1$ for $p$ odd departures by dropping all even halvings.

We use the packing bound (C140) that the sum of reciprocals above $B$ on any distinct-state segment is $O(B^{-\eta})$ for some absolute $\eta>0$. To recall the argument, take $1/2<r<\log_3 2$ and $l=\lfloor\log_2 X\rfloor$. Starts at most $X$ with more than $rl$ odd departures in $l$ steps number $O(X^{H_2(r)})$ by the parity bijection and binary entropy $H_2$. All others go below $3X^{r\log_2 3}$ by the affine formula. Their images on a distinct segment are distinct, apart from at most $l$ terminal sites where the segment ends too soon. Iteration bounds the count by $O(X^\beta)$ for any $H_2(r)<\beta<1$, giving the claim by summing octaves.

For nonperiodic $y$, the rays are distinct-state paths. For any fixed $B$ each $x\le B$ can occur at only one depth, so the product tails are uniformly small beyond a fixed depth. For periodic $y$ the ray may first follow the cycle backward. Each whole lap multiplies $t$ by a fixed $\lambda<1$, and after leaving the cycle the ray cannot return. Thus long initial cycling makes the remaining absolute change small, and there are only finitely many ways to exit within any bounded initial time. This proves uniform convergence on the compact space of paths of the finitely branching inverse tree. In $\Omega$ a cycle return is forbidden. Each path there has distinct states, the product stays positive by packing and the real observation has a positive lower bound at each root.

We use counted fusion, meaning equality of both state and odd count with any specified initial count offsets. For $X$ binary Haar and $Y=3^a X+b$ with integer $a\ge0,b\in\mathbb Z$, give $Y$ initial count $a$ and $X$ count zero. The probability of failure by time $n$ is at most
$$
      C\sqrt{\frac{1+a^2+\log(2+|b|/3^a)}{n+1}} .                  \tag{D}
$$
This is C89 in the public supplement to [13]. Here is also a derivation from [12, Lemma 3]. Keep the state of greater count on the left in the affine relation, reordering after each step, and let $d=b/3^a$ for the current relation. Before reordering the update is $(3^e d-e+3^{-a'}e')/2$ where $e,e'$ are the next bits of the lower and higher states and $a'=a+e'-e$. At a crossing from $a=0$ to $a'=-1$, reordering gives an integral intercept and divides the absolute normalized difference by three. Each marginal bit is conditionally fair. Thus the conditional expectation of $\sqrt{|d_{\rm new}|}$ is at most $\rho\sqrt{|d|}+2$ with $\rho=(1+\sqrt3)/(2\sqrt2)<1$. After $m=\lceil C_0\log(2+|d_0|)\rceil$ steps its expectation is bounded for a sufficiently large absolute $C_0$. The signed count difference is a martingale of increments bounded by one, so the expected absolute gap is at most $a+\sqrt m$. For $n\ge 2m$ apply [12, Lemma 3] with exponent $1/2$ to the fresh pair for the remaining steps. For $n<2m$ increase $C$.

## 3. A Brownian clock on a single inverse tree (C1341)

Use the odd map $Sx=(3x+1)/2^{g(x)}$, $g(x)=v_2(3x+1)$, for odd $x$. Unit means prime to three. We recall the harmonic trace and give the approximation needed to cut the path. On the ternary integers with probability Haar measure $\lambda_3$ use
$$
 (\mathcal L f)(a)=\sum_{e\ge1:\,2^e a\equiv1\ (3)}3\,2^{-e} f((2^e a-1)/3).
$$
Let $W_n^*=\mathcal L^n1$. The inputs [9, Input D and §§8–10] and [10, (7) and Theorem 2] give the following facts. The stationary probability has integrable density $H$ with a positive uniform lower bound almost everywhere on the units $V$. Its cylinder averages of depth $n$ are $W_n^*$, which at every positive odd integer converge to a finite harmonic trace $h$, positive on units and zero on nonunits. For the cylinder statement and uniqueness, the forward maps $(3x+1)/2^e$ chosen with probabilities $2^{-e}$ forget the initial value modulo $3^n$ after $n$ steps. Their transfer is $\mathcal L$, preserving integrals.

From any fixed positive odd $a$ prime to three, take the canonical path with harmonic profile $h$, choosing each odd unit parent $x$ of $y=Sx$ with probability
$$
       3\cdot 2^{-g(x)}h(x)/h(y),\qquad g(x)=v_2(3x+1).
$$
Insert all the intermediate reverse doublings. Write $X(t)$ for the site at reversed shortcut time $t$, $p(t)$ for the number of odd sites among $X(1),\ldots,X(t)$, and $s_i$ for the time of the $i$th odd parent. Thus $p(s_i)=i$. In the uniform topology, with linear interpolation,
$$
        \left(\frac{2p(Nu)-Nu}{\sqrt N}\right)_{0\le u\le1}
            \Longrightarrow (B(u))_{0\le u\le1}
$$
for standard Brownian motion $B$. In particular on any fixed compact time range the rescaled processes are tight with continuous limits.

**A cut estimate (C165).** Here are details since the trace can be unbounded. Put $f_0=1_V$, $f_{j+1}=\max(f_j,\mathcal Lf_j)$, $q_j=\int f_j\,d\lambda_3$, $M=\operatorname{ess\,sup}_V 1/H$. The $f_j$ are locally constant and bounded by $MH$ almost everywhere. Their increasing limit $F$ satisfies $F\ge\mathcal LF$, with equal integrals. Uniqueness gives $F=q_\infty H$ almost everywhere. Since $F\ge1_V$ we have $q_\infty=M$. Average $f_j\le MH$ on arbitrarily deep cylinders to obtain $f_j(a)\le Mh(a)$ at each positive odd integer.

For any locally constant $v$,
$$
  \frac1N\sum_{n<N}(\mathcal L^n v)(a)
       \longrightarrow h(a)\int v\,d\lambda_3 .                  \tag{E}
$$
Indeed the numerator is $\sum_{x\ {\rm odd}}(a/x)v(x) Z_N(x)$ where $Z_N$ sums the products $w_n(x)=\prod_{i<n}c(S^ix)$ over visits $S^nx=a$, $n<N$. This sum of products is bounded in terms of $a$, even for periodic $a$ by geometric discount around each lap. The contribution beyond $2^{CN}$ is exponentially small for large fixed $C$. In the expansion of $\mathcal L^n$, the total gap must be at least $CN-\log_2 a$, and the weight is bounded using $3^n$ times the corresponding probability for independent gaps with masses $2^{-e}$. Their exponential moment near zero suffices.

For $v$ of period $Q=3^b$, compare $x,x+2l$ for $0\le l<Q$ in an octave $[2^k,2^{k+1})$. Outside $O_Q(2^k/\sqrt k)$ starts, (D) gives counted fusion by $\lfloor k/4\rfloor$ shortcuts by counting binary periods. All sites to that time are above $a$ for large $k$, and the products accumulated differ from one by $O(k2^{-3k/4})$. From fusion onward the visit indices match. Thus translating $v$ in the numerator costs $O_{a,Q,v}(k^{-1/2})$ per octave including boundary and reciprocal-weight errors. Sum and average over the translates, which average $v$ exactly to its integral. The unmarked average converges to $h(a)$, proving (E).

**Removing the harmonic weights.** Write $\gamma=\log_2 3$, $d=2-\gamma$. Let $i$ be independent uniform among the integers in $[cN,c'N]$, for any fixed $0<c<c'$. The locally constant functions $f_j$ satisfy $0\le f_j\le M h$ at every positive odd unit and have ternary Haar integrals $q_j\uparrow M$, with $0<M<\infty$. By (E) and subtraction,
$$
 \lim_{N\to\infty}\mathbb E_a\frac{f_j(X(s_i))}{M h(X(s_i))}
                  =q_j/M.
$$
Consequently weighting by the fraction on the left costs arbitrarily little mass by first choosing $j$ large and then $N$ large. For fixed $j$ the new weight on the prefix with $X(s_i)=x$, **before** the uniform factor for $i$, is
$$
 \frac{a f_j(x)}{M h(a)x}\,
       w_i(x)\mathbf1_{\{S^ix=a\}},\qquad
 w_i(x)=\prod_{v=0}^{i-1}\frac{3 S^v x}{3 S^v x+1}.
$$
This follows by telescoping. For each $x$ the sum of the indicated $w_i$ at visits is bounded by a constant depending only on $a$, by a geometric series if $a$ is periodic. In particular for **any** such $[c,c']$, events about the cut integer that have vanishing mass under $N^{-1}\sum_x x^{-1}\delta_x$ on octaves of ranks in $[\epsilon N,CN]$ transfer there to the path. More generally an upper bound $\rho$ on this mass costs at most $1-q_j/M+O_{a,c,c',j}(\rho)+o(1)$.

**Forward input on a large octave.** For a uniform start $x$ with $2^k\le x<2^{k+1}$, let $m$ be its shortcut time to its minimum and $P(l)$ the number of odd departures by time $l$. Interpolate the displayed process linearly on the time mesh and define it as zero on the vanishing event $m=0$. Leen's passage theorem [1] with progressions and terminal data gives
$$
 \frac m k\to\frac2d,\qquad
 \left(\frac{2P(\lfloor um\rfloor)-\lfloor um\rfloor}{\sqrt m}\right)_{u\in[0,1]}
       \Longrightarrow B .
$$
Indeed before the minimum the log height in base two is $\log_2 x+\gamma P(l)-l+O(1)$ by §2, and the Brownian height normalization in base two is asymptotic to $\gamma\sqrt m/2$. The result holds jointly with, and the Brownian motion is independent of, the initial residue modulo any fixed integer and the first site at or below any fixed bound (including a cemetery value). This last site is a terminal label in Leen's theorem. The same conclusion holds for weights proportional to $1/x$ on each octave by taking differences of initial intervals and partial summation.

To see the count statement directly use [1, Theorem I and the terminal-label proposition after Theorem B]. His normalized first-passage process has a continuous limit, so the largest gap in shortcut times between successive strict running minima up to the first overall minimum is $o_P(\sqrt k)$. Each gap occurs as a one-sided jump of the passage times, including the first and last gaps. At a record time $l$ the passage clock evaluated at $s=\log(x/T^l x)/\log x$ is $l$. Subtracting its centering gives $l-\log_2(x/T^l x)/(d/2)=\gamma(P(l)-l/2)/(d/2)+O(1)$. Its normalization is asymptotic to $\gamma\sqrt m/d$ and the uniform time error gives $s=l/m+o_P(1)$ uniformly on the records. Use asymptotic equicontinuity, then fill the gaps by the increment bound.

For starts visiting $a$, their first visit and their minimum are separated by $O_a(1)$ steps. If the minimum precedes that visit there are just finitely many possible minima at most $a$ from which $a$ is reached. Otherwise use the minimum of the future of $a$. The minimum is odd, and for an odd start hitting $a$ the first visit therefore occurs at odd index $k/d+o_P(k)$ and shortcut time $2k/d+o_P(k)$, where exceptional probabilities are measured in the whole octave. A bounded number of additional laps makes no difference. The mark of hitting $a$ and the weight at the first hit can be approximated using just the first entrance at or below a fixed $L\ge a$. The mark is exact, and omitting the initial product above $L$ costs $O(L^{-\eta})$ by §2 on a simple path. Later laps multiply by the same fixed discount, so truncating their number also has uniformly small cost. These facts allow the forward limit with each of the displayed visit weights.

**Reversing the prefix.** Use $[c,c']=[2,3]$, so $s_i\ge N$. At any counted visit the reverse process for times through $N$ is obtained by taking differences of the forward counts from the end of the path. For $k/N\to z$ strictly between $2d$ and $3d$, the cut restriction on $i$ costs $o(1)$ in octave averages after truncating the laps. The reversed centered process converges under the forward input to
$$
     \sqrt{2z/d}\,\big[B(1)-B(1-ud/(2z))\big],\qquad 0\le u\le1,
$$
which has the standard Brownian law independently of $z$. For $z>0$ outside the closed interval the weighted visits in the cut range have vanishing octave average. In these statements one can test with any bounded continuous functional, subtracting its Brownian expectation. This avoids dividing by a possibly small mass of marks. The errors tend to zero uniformly for ratios on compact subsets avoiding the two endpoints, by taking subsequences.

The discarded strips of relative width $\epsilon$ and the ranks below $\epsilon N$ cost $O_{a,j}(\epsilon)+o(1)$ by the uniform visit bound. Beyond $2^{CN}$ use $x\le a2^{s_i}/3^i$ and sum $w_i(x)/x=3^i2^{-s_i}/a$ over all gap words with $s_i\ge CN-\log_2 a$. Independent gaps of law $2^{-g}$ have finite exponential moments near zero, so this is exponentially small for sufficiently large $C$. Summing the octave estimates with the uniform factor for $i$, then removing the strips, proves the assertion with the weight. Let $j\to\infty$ to remove it.

**Tail on the real axis.** Put $A_t=3^{p(t)}2^{-t}$ and $W=\lim_t A_t X(t)$. Then $W>0$ almost surely by §2, since any initial cycling ends almost surely by the lap discount. Uniformly for integer $0\le t\le3N$,
$$
 E_t=X(t)-W/A_t\ge0,\qquad
 \max_{t\le3N}\log_2(1+E_t)=o_P(\sqrt N).
$$
Indeed $E_t$ is the sum of $A_v/(3A_t)$ over $v>t$ with $X(v)$ odd. Valbuena [11, An almost-sure clock for the actual inverse law] gives $\log_2 X(s_i)/i\to d$ almost surely for nonperiodic roots. For a periodic root discard the almost surely finite initial part before leaving the cycle. Since $A_{s_i} X(s_i)\to W>0$, this gives $s_i/i\to 2$, hence $p(v)/v\to1/2$. Thus $A_v\le 2^{-0.08v}$ eventually almost surely. Terms beyond $100N$ are negligible since $A_t\ge2^{-3N}$. Up to $100N$ the logarithm of $A_v/A_t$ has negative linear drift $-d(v-t)/2$ and a fluctuation bounded in probability on the $\sqrt N$ scale. For $v-t>N^{3/4}$ the drift wins. On shorter intervals the fluctuation is $o_P(\sqrt N)$ uniformly by tightness and continuity. Summing at most $100N$ terms gives the claim.

## 4. Comparing powers of two and three (C1342)

At each positive odd unit $y$ use the inverse law of C1341. Let $\nu_y$ be the law of $W$, equal to $y$ minus the real observation in [4, §9.2]. For positive odd units $y,z$ and integers $a,b$ with $a\ge0$, the measures
$$
              (D_{2^{-a}3^b})_*\nu_z,\qquad \nu_y
$$
are mutually singular unless $T^a z=y$ with exactly $b$ odd departures. Here $D_c$ denotes multiplication by $c$. In the visit case the part of $\nu_y$ carried by the first law is exactly $2^{-a}3^b h(z)/h(y)$ times that law. On one full set at each root the real observation $W$ uniquely determines the whole inverse path at that root. Thus two roots have a common future if and only if their laws after suitable dilations by powers of two and three are both absolutely continuous with respect to the law at some one root.

The next comparison must allow a whole interval of errors and a count difference of either sign.

**Two facts about blocks.** Use a block of $D$ consecutive starts with left endpoint uniform in binary Haar measure. Count both state and odd departures when merging paths. Write $K_t$ for the number of classes still distinct at clock $t$. We use
$$
       \mathbb E(K_t-1)\ll (1+\log D)/\sqrt t
                \qquad(t\ge C(1+\log D)).
$$
This is the expectation assertion of [12, Theorem 1].

If $\log D=O(\sqrt N)$, then with probability tending to one **every pair** with equal counts at some date in $[0.02N,0.13N]$ has fused by $0.17N$. Rounding dates inward has no effect. Indeed at $\epsilon N$ for a sufficiently small absolute $\epsilon>0$ retain one representative per class. Their number is tight by the preceding estimate. On any binary prefix at this date the affine contribution of the starting offset from the left endpoint plus the nonnegative additive correction is at most $(D+1)(3/2)^{\epsilon N}$. For a representative fixed at this time the next bits are fair, and the conditional expectation of the square root of that contribution contracts by $(\sqrt{1/2}+\sqrt{3/2})/2<1$, up to an additive one at each step. By the choice of $\epsilon$, from $0.02N$ onward this expectation is bounded by an absolute constant. Restrict to at most $K$ representatives and use Markov's inequality over the dates to bound all contributions by $N^6$ with probability tending to one at fixed $K$. For each pair stop at the first count equality in the indicated interval. At equality the common coefficient cancels, so the state difference is an integer of size at most $2N^6$ on the good event. Conditional on the prefix at the stop the base state is fresh Haar. (D) bounds the cost of nonfusion from a stop with such a difference by $O(\sqrt{\log N/N})$. This does not condition on later size bounds. Sum over the bounded list and then send $K$ to infinity.

**A common interval for all slopes.** Suppose one can couple paths from $y,z$ with marginals dominated by fixed multiples of their laws and with
$$
                 W'=2^a3^{-b}W.
$$
Use primes for the path from $z$. Suppose the claimed visit fails, or that the path from $y$ fails to begin with the prescribed reverse segment from $y$ to $z$ followed by the full primed path, almost surely. For $t\ge a$ put
$$
                 d_t=p(t)-p'(t-a)-b .
$$
Choose the odd-step index $i$ independently and uniformly among **all** integers between $N$ and $1.01N$, and put $\tau=s_i$, $x=X(\tau)$, $x'=X'(\tau-a)$. With probability tending to one
$$
       1.99N<\tau<2.03N,\qquad 2^{0.32N}<x<2^{0.55N}.
$$
This follows from C1341, $p(\tau)=i$ and $A_\tau x\to W>0$. The observation identity gives
$$
       x'-E'_{\tau-a}=3^{d_\tau}(x-E_\tau).
$$
Both cut states are positive units at three, including any intermediate even states.

Let $J\ge1$ be an integer and suppose $|d_\tau|\le J$ and both errors are at most $2^J$. Put $L=8J$. Every positive unit $v$ has a positive ancestor at clock $L$ with any prescribed integer $0\le q\le2J$ odd departures. Indeed at each odd inverse choose $g\in\{1,2,3,4\}$ with $(2^g v-1)/3$ an odd unit. The two choices of the required parity give distinct residues of $2^g v$ modulo nine, both one modulo three. Pad with doublings. The ancestor is $2^L3^{-q}(v-R)$ where the forward additive correction satisfies $0\le R\le(3/2)^q-1$ by dropping all even halvings.

Use $q=J$ for $x$ and $q'=J+d_\tau$ for $x'$. The two ancestors are in one interval of radius $B=2^{L+J+4}$ about $2^L3^{-J}x$, by the error formula. At forward clock $L+\tau-t$ the second ancestor's count minus the first's equals $d_t$. Counted fusion by $0.17N$ forces agreement of the inverse paths back toward the roots, including the visit and both clocks, through a prefix of length tending to infinity. Its probability therefore tends to zero under the supposition about the coupling.

**Using binary estimates at a selected cut.** The comparison must work even if the second path is chosen using all the first path's digits. Apply the block facts to the *entire* interval. For uniform integer $x$ on an octave $[P,2P)$ of the displayed sizes, $J=O(\sqrt N)$, either exceptional probability for this interval costs at most a constant times the corresponding Haar bound for a block of length $6B+5$. Indeed add independent integer jitter uniform in $[-B,B]$ to the rounded center and use a block of radius $3B+2$ about the result. This contains the interval for every jitter. The jittered center has point masses $O(1/(P2^L3^{-J}))$, by counting possible $x$, and range of length $O(P2^L3^{-J})$. Its residues modulo $2^{\lceil0.18N\rceil}$ therefore have bounded density relative to uniform. The tests use at most these bits, since at equal counts the initial coefficient cancels. The cut transfer in C1341 now applies by summing the reciprocal weights over these octaves. In particular a vanishing Haar cost remains vanishing, and a cost tending to zero with a fixed parameter can be made arbitrarily small by first fixing the weight approximation in C1341. Domination of the path marginal costs only its fixed factor.

Take $J=\lceil K\sqrt N\rceil$. The two errors and $|d_\tau|$ obey the assumed bounds outside a probability tending to zero as first $N$ and then $K$ tend to infinity, by C1341. Any zero of $d_t$ on $[1.92N,1.96N]$ would give a count equality in the block comparison interval, hence fusion except at vanishing cost. Thus the probability of a zero anywhere on that interval tends to zero. Since $d_t$ changes by at most one, its sign is constant with probability tending to one there. Finitely many overlapping rescalings give the same for $[\alpha N,\beta N]$ at arbitrary fixed $0<\alpha<\beta$.

Alternatively take $J=\lceil\delta\sqrt N\rceil$ for fixed small $\delta>0$. The errors still obey the bounds with probability tending to one. The first block fact gives complete fusion except at Haar cost $O(\delta)+o(1)$. Thus for some fixed $\delta>0$,
$$
          \limsup_{N\to\infty}\Pr(|d_\tau|\le\delta\sqrt N)<1/4 .
$$

**Incompatibility of the clocks.** For fixed $k$ repeat the random sampling at $N_r=\lfloor N2^{-r}\rfloor$, $0\le r<k$, using independent indices $i_r$ and dates $\tau_r=s_{i_r}$. With probability tending to one all $d_{\tau_r}$ have the same sign. The small-gap estimate and Markov's inequality imply with probability bounded away from zero that
$$
       \left|\frac1k\sum_{r<k}d_{\tau_r}/\sqrt{N_r}\right|\ge\delta/2 .
$$
But the two centered clocks in this average can be evaluated at $2i_r$ in place of $\tau_r,\tau_r-a$, with $o_P(1)$ error for fixed $k$, by C1341 and tightness. The deterministic centering contributes $O_{a,b}(1/\sqrt{N_{k-1}})$. Under each original marginal the centered average converges in law to a mixture of centered normals of variance $O(1/k)$. Indeed conditional on the limiting index fractions, the Brownian terms at scales $r,l$ have covariance $O(2^{-|r-l|/2})$ after normalization. The independent index choices and bounded marginal densities transfer the resulting probability upper bounds to the coupling. Sending $k\to\infty$ contradicts the lower bound.

**Separation and the visit mass.** For $a=b=0$ and the same root, apply the coupling contradiction to restrictions to disjoint finite path cylinders. Any nonzero common part would give the forbidden coupling by conditioning both paths on the shared observation. Countably many separations give recovery almost surely. For the general comparison the same argument excludes the complement of the prescribed prefix. The prefix, when possible, has probability $2^{-a}3^b h(z)/h(y)$ by telescoping, with the primed path law after it and observation multiplied by $2^{-a}3^b$. This proves the asserted decomposition. For the common-future assertion consider either sign of $a$, reversing the comparison if necessary. Each overlap puts the two roots on orbits with a common future. Conversely take any common future odd unit and use the two visit laws.

This comparison identifies the mass in case of a visit. It gives no guarantee of a visit.

## 5. Two clocks with a general real ratio (C1919)

For the other multipliers one block is no longer enough. We use the coalescing clock limits of [13, C1355–C1356] and [15, §4]. A coalescing Brownian flow means that a finite family runs as independent Brownian motions until meeting and then stays together within its class. Here the paths travel from higher levels down to lower levels. Position is the odd count relative to half the elapsed time, plus a starting index.

Let $d=\log_2(4/3)$, $\gamma=\log_2 3$, $r_k=\lfloor\gamma k/d\rfloor$ and take $\lambda>0$ outside $2^\mathbb Z3^\mathbb Z$. Fix $0<\eta<1/10$. There is a sequence $N\to\infty$ such that the following limit holds. Use $U$ uniform on an interval of length bounded below in a fixed compact subinterval of $(0,\infty)$. For $a=1,\lambda$ start an ordinary shortcut path at
$$
 X_l^a(k)=\lfloor 2^{dl}aU\,3^k(4/3)^{-r_k}\rfloor
$$
at decreasing date $D_0=2(l-r_k)$ with position $k$. At date $D_0-t$ its position is $k+P_t(X_l^a(k))-t/2$, using odd departure counts. For integers
$$
 \eta N\le s<l\le 3N,\qquad l-s\ge\eta N,\qquad |k_a|\le C\sqrt N ,
$$
the two positions at date $2s$, minus their respective starting positions and divided by $\sqrt{(l-s)/2}$, tend jointly to **independent standard normals**, uniformly on these ranges. For rational $\lambda$ the limit holds along all integers.

We use [13, C1355–C1356] and the simultaneous reversal in [15, §4]. We detail the extension since closeness to powers of two and three prevents a casual passage from rational ratios by continuity.

**On a short interval of levels.** Take $[m,m+q]\subset[s,l]$ with $q/N$ bounded below by a fixed positive number and $q\le m/40$. We can pass to subsequences with limiting ratios. At its lower level use the conditioning $\mathcal D_m$ on the integer part and first $\lfloor dm+m^{4/5}\rfloor$ binary places of $U$. For two fixed starts at the upper level, one per multiplier, the changes of positions at the lower level divided by $\sqrt{q/2}$ have the independent standard normal limit in mean conditional law. That is, the conditional expectation of each bounded continuous test converges in $L^1$ to its product-normal integral. Read at date $2(m-r_k)$ for each entry or at common date $2m$. The discrepancy in time is $O(\sqrt N)$ with displacement $o_P(\sqrt N)$ by the scalar fair-bit estimate. For rational $\lambda$ this follows as in [15, Theorem 3], absorbing a common denominator in $U$. For ratios below $m/100$ and to condition on the original $U$-cells use the scalar argument below. For $q<m/100$ in the rational case, include the window in $[m,m+\lceil m/100\rceil]$ and take the needed entries and cuts at intermediate levels of the unconditioned finite-list construction in [15, §4]. This uses its proof, since Theorem 3 there states the endpoint conclusion. After a common rescaling of $U$ the two multipliers are positive integers with distinct prime-to-six parts. The $O(1)$ calendar corrections for powers of two in those integers have vanishing rescaled effect. For a single class in a short window the same embedding works with [13, C1356]. We restore conditioning in the original variable below.

For irrational $\lambda$, take convergents with denominators $Q\to\infty$ and $N=\lfloor100\log_2 Q/(d\eta)\rfloor$. Require additionally $10q\le\log_2 Q$. First we prove the **unconditioned** finite-list flow convergence to separate independent coalescing Brownian flows. Include arbitrary finitely many entries at intermediate levels with indices $O(\sqrt N)$ and their cuts. As in C1356 put $D_*=\max D_0$, $e_*=\min(k-D_0/2)$ over entries, and $V=2^{D_*}3^{e_*}U$. The length $H$ of its interval is $\gg 2^{dm}$ by considering the entry attaining $e_*$. All starts have the form
$$
                 \lfloor3^e2^{-b}aV\rfloor,\qquad
       0\le b\le 2q+O(\sqrt N),\quad 0\le e\le q+O(\sqrt N).
$$
Through the required cuts it suffices to read $R=3q$ low integer bits and $T'=2q$ fractional bits of each of $V,\lambda V$. Indeed $b$ plus the time used by each start is at most $2q+O(\sqrt N)$. Truncation affects a floor with probability $O(3^{q+O(\sqrt N)}2^{-T'}+2^{-dm})$ by counting boundary strips.

The two finite readings have vanishing total variation distance from independent uniform readings. Conditional on $u=\{2^{-R}V\}$, the integer part ranges uniformly over $\asymp H/2^R$ consecutive integers. Thus $\{2^{-R}\lambda V\}$ has interval discrepancy $O(Q^{-1}+Q2^R/H)$ uniformly in $u$. Each complete block of length $Q$ differs from a translated uniform grid by at most $1/Q$ pointwise after permutation, by the convergent inequality. Sum the error over just the $2^{R+T'}$ cells of the second coordinate and use the $O(2^R/H)$ error from uniformity of the first. This tends to zero by the choices above. Compare with readings made from two independent full copies of $U$. Each marginal reading differs from uniform by $O_\lambda(2^R/H)$ in total variation. The joint comparison therefore holds for all required cuts, and C1356 applies to the independent full inputs without any restriction on how many further bits its proof uses. This proves the finite-list assertion with variance $1/2$ per level, including all the intermediate maps needed below.

**Restoring conditioning.** The two truncated readings need not be independent inside a $\mathcal D_m$ cell. We use the order argument of [15]. On any subinterval of levels with positive limiting relative length, a single displacement obeys the mean conditional scalar estimate of C1356 given the bits at its lower level. In fact the input interval at the upper level given a full cell below has binary log length $d$ times the level difference minus the lower level to the power $4/5$, up to $O(1)$ for either fixed multiplier. For a level difference $q'$ use C1355 through $2(q'-\lceil(q')^{9/10}\rceil)$ steps. The width required for $t$ steps in C1355 is $2^{dt/2+t^{3/4}}$. The shortfall relative to $dq'$ bits for the full window is only $O(m^{4/5}+1)$, so the remaining margin above the required width is of order $(q')^{9/10}$. Rounding the two interval endpoints costs exponentially little. Partial cells at the endpoints of the original interval have vanishing total probability. The omitted centered terminal increment is $o_P(\sqrt N)$ by the unconditional fair-bit bound, as in C1356.

Take a joint limit on dense countable times and positions in the window with any extra bounded $\mathcal D_m$-measurable weight. Use levels divided by $N$ and positions by $\sqrt N$. All lower maps starting at or below a level $i$ are $\mathcal D_i$-measurable up to negligible initial floor errors on any fixed list. Thus each forward map $\Phi_{t,u}^a(z)$ down from $t>u$ at deterministic $z$ has law $N(z,(t-u)/2)$ given the weight and all maps starting at or below $u$, by the scalar estimate. The unconditioned flows are ordered and compose as in [13, C1356] and [15, §4]. Here we use only the following countable version of composition. For $t>u>v$ and a deterministic starting position, bracket the image at $u$ between dense deterministic grid points. At $v$ the two continuations bracket the direct path by order. To justify order from the finite lists, use the joint coalescing limit including the direct path and each test entry at $u$. Ordered paths cannot cross there. These comparisons hold simultaneously over the countable grids. This argument needs no continuity at random jumps, as in [14, level transitions]. At a fixed lower target take one inverse threshold per class, the infimum of starting positions mapped at or above the target. Write $G_t^a$ for its value at upper time $t$. Then $G_t^a>z$ is tested by $\Phi_{t,u}^a(z)<G_u^a$ up to null endpoints. Indeed if the intermediate image is strictly on one side of the threshold, choose a dense point strictly between them and use the bracketing above. Equality at the intermediate time has probability zero by the conditional scalar law. Equality of an inverse threshold with a deterministic $z$ at positive time is also null, by squeezing the probabilities for the adjacent deterministic starting positions using the continuous Gaussian kernel. This gives Gaussian increments for each inverse threshold relative to the joint increasing filtration. The continuous versions are martingales. Their mutual quadratic variation is zero as a path property of the two unconditioned independent flows. Joint Lévy characterization now gives independent Brownian motions independent of the weight. This proves independence of the two forward terminal tests from the weight by reversing again. Use arbitrary target rectangles with continuous marginals, then bounded continuous tests and the sign of their conditional error as weight. This proves the stated mean conditional claim.

**Iteration.** Divide $[s,l]$ into a bounded number (depending on $\eta$) of such intervals, with lengths bounded below by a positive multiple of $N$. Induct from the bottom on the position law for any deterministic pair of entries. At the first cut down from the top, level $m$, use a deterministic grid of indices with mesh $\rho\sqrt N$ rounded to integers inside a large fixed multiple of $\sqrt N$. The incoming positions are tight on this scale. Replace each by the entry at level $m$ for the lower endpoint of its grid cell. The error in this replacement through the bottom date can be made arbitrarily small in probability, in the sense of **actual fusion on common dates**, when there is a further interval to traverse.

Here are details justifying selection. In each class separately use C1356's local binary calendar for the upper interval, extended by a small fixed fraction of $m$ steps less than the remaining distance. At a common date $2m-O(\sqrt N)$ after all grid entries have started, the original position and all grid positions have changed by $o_P(\sqrt N)$ from their respective cuts or entries. The grid selection at date $2m$ is already known. The intercept in the relation $Y_H=3^hY_L+c$ between higher and lower positions has $|c|/3^h$ polynomially bounded with high probability by cancellation of the unrounded terms and the marginal error bounds of C1356. The gap is at most $\rho\sqrt N+o_P(\sqrt N)$. (D) with the fresh lower state gives failure $O_\eta(\rho)+o(1)$ per class, with constants also depending on the fixed partition. This uses no joint conditioning of the two classes. For fixed grids, all later tests on the replacements are $\mathcal D_m$-measurable up to negligible floor errors. Hence the rectangle giving the two selections can be factored from the corresponding pair of lower tests by the mean conditional law above. Apply the induction hypothesis to each deterministic grid pair. Taking the mesh to zero and range to infinity adds independent Gaussian increments of the required variances in each class. Subsequence compactness of all scaled parameters gives uniformity. This proves C1919.

## 6. Real multipliers outside the group (C1920)

Use C1341's canonical reverse shortcut path at a positive odd unit $y$. Write $\nu_y$ for the law of
$$
 W=\lim_{t\to\infty}3^{p(t)}2^{-t}X(t)>0 ,
$$
with $X(t)$ the reversed site and $p(t)$ its odd count back to $y$. For **every** fixed $\lambda>0$ outside $2^\mathbb Z3^\mathbb Z$ and every pair of positive odd units $y,z$, the laws of $\lambda W_y$ and $W_z$ are mutually singular.

**Cutting at an actual site.** Otherwise, condition on a normalized common part to get coupled paths with $W'=\lambda W$ whose marginals are dominated by fixed multiples of the canonical probabilities. Put $\Delta_t=p(t)-p'(t)$. Use an independent uniform odd index $i\in[N,1.01N]$ (index among odd arrivals, with **all** integer indices in this range allowed), date $\tau=s_i$ on the first path, $x=X(\tau)$, $x'=X'(\tau)$. By C1341 and its tail bound,
$$
  1.99N<\tau<2.03N,\quad 2^{.32N}<x<2^{.55N},\qquad
  x'-E'_\tau=\lambda3^{\Delta_\tau}(x-E_\tau)
$$
with probability tending to one, where $E_t=X(t)-W2^t3^{-p(t)}$. With $J=\lceil C\sqrt N\rceil$ we may require $|\Delta_\tau|\le J$ and $E_\tau,E'_\tau\le2^J$ at arbitrarily small loss by taking $C$ large. Both sites are units at three.

Take $L=8J$. By C1342's elementary ancestor construction, lift $x,x'$ by $L$ shortcuts with $J,J+\Delta_\tau$ odd departures respectively. Indeed each odd parent costs at most four steps if chosen to remain a unit, and we may pad with reverse doublings. The resulting two starts $v,v'$ satisfy
$$
 |v-2^L3^{-J}x|,\quad |v'-\lambda2^L3^{-J}x|\ \le\ 2^{O_\lambda(J)}
$$
because for $q$ odd departures the ancestor at $u$ has form $2^L3^{-q}(u-R)$ with $0\le R\le(3/2)^q-1$. For $L\le t\le\tau+L$,
$$
                  P_t(v')-P_t(v)=\Delta_{\tau+L-t}.                 \tag{F}
$$
For the octave $P\le x<2P$, $P$ a power of two, put $n=\lfloor\log_2(2^L3^{-J}P)/d\rfloor$, with $d=\log_2(4/3)$. Thus $.7N\le n\le1.4N$ for large $N$ and $\tau+L=2n+O_P(\sqrt N)$ in probability by C1341 and $3^{p(\tau)}2^{-\tau}x\to W$ almost surely. Here the subscript in $O_P$ denotes tightness.

Take $t_0=2\lfloor n/100\rfloor$, $s=\lfloor\epsilon n\rfloor$ with $0<\epsilon<1/10$, $t=2(n-s)$. On the coupled paths, with arbitrarily high probability for sufficiently large fixed $K$,
$$
 \max_{u=v,v'}|P_{t_0}(u)-t_0/2|\le K\sqrt N,\qquad
 |P_t(v')-P_t(v)|\le K\sqrt{\epsilon N}.                            \tag{G}
$$
In fact the first bound uses the two suprema of the centered clocks up to $3N$ and $L=O(\sqrt N)$. For the second, for fixed $\epsilon$ the remaining date in (F) lies in $[0,4\epsilon N]$ with probability tending to one. Apply C1341 to both suprema there. Thus $K$ may be fixed **before** $\epsilon$ as $N\to\infty$ first.

**Allowing every choice from both intervals.** We will contradict the second bound even if $v,v'$ are chosen with full knowledge of the paths. By C1341's random cut estimate it suffices to bound the probability of existence of any such pair for uniform integer $x$ on each octave above. Indeed after sacrificing an arbitrarily small mass the transferred cost is bounded by a constant times $N^{-1}\sum_x 1_{\rm event}/x$ there, plus $o(1)$. This uses only the first marginal and there are $O(N)$ octaves. Add independent uniform jitter in $[0,1)$ to $x$ inside the centers and enlarge the two radii to $B=\lceil2^{C_1\sqrt N}\rceil$ for a large fixed $C_1$. This retains the original intervals for every jitter. The new centers are $a2^{dn}U$, $a=1,\lambda$, with $U$ uniform on an interval $[u,2u]$, $1\le u\le 4/3$.

Fix one multiplier $a$. Put $V=a2^{dn}U$ and take all inputs $\lfloor V\rfloor+i$, $|i|\le B+1$. Through the first $t_0+\lfloor n/20\rfloor$ steps we can use uniform low bits of $\lfloor V\rfloor$ independently of its fractional part at exponentially small cost by counting periods. By [12, Theorem 1] the expected number of different pairs (odd count, current state) at $t_0$ in this experiment is $O(1+\log B/\sqrt{t_0})=O(1)$. Class membership is determined by the exposed bits since the coefficient in the unread quotient cancels at equal counts. Discard the event of more than $M_0$ classes at cost $O(1/M_0)$ and keep one representative of each meeting the first bound in (G).

**Attaching to finitely many entries.** Use C1919's starts in the same class with indices $k$ on a deterministic mesh of width $\rho\sqrt N$ rounded to integers spanning $[-K\sqrt N,K\sqrt N]$. Put
$$
             l=n-t_0/2+\lceil M\sqrt N\rceil
$$
with $M$ fixed large enough that all entries occur by $t_0$ on the calendar starting at date $2n$. Indeed their delays are $b=2(n-l+r_k)\in[0,t_0]$ and their inputs are
$$
             \lfloor 3^{k+b/2}2^{-b}V\rfloor,
$$
with $k+b/2\ge0$ for large $N$. Thus through $t_0$ each is driven by the same low bits already exposed and after activation its coefficient in the unread quotient is odd. At $t_0$ each grid position is $k+o_P(\sqrt N)$ by the fair-bit bound on $O(\sqrt N)$ steps. Match each retained class to the grid entry nearest its centered count. The gap is at most $\rho\sqrt N+o_P(\sqrt N)$.

For a position $h$ at $t_0$ the unrounded propagated term is $2^{-t_0}3^{h+t_0/2}V$. The expected absolute error is at most $B+2+O(n)$ per input by the fair-bit expectations of the gain and offset, $1$ and $O(n)$. This bound includes grid entries with initial rounding error below one. The errors depend only on the exposed bits and fraction. By a union bound and Markov they are all at most $(B+n+2)^3$ with probability tending to one. Between the higher and lower of a matched pair at gap $g$ the exact relation is $Y_H=3^gY_L+c$, $c$ a known integer with $\log(2+|c|/3^g)=O(\sqrt N)$ there. The lower state has fresh Haar continuation. By (D) the probability that any retained representative fails to fuse, with position and value, to its grid entry within the next $\lfloor n/20\rfloor$ steps is $O(M_0\rho)+o(1)$. Once fused equality persists on the common calendar. This comparison is made **separately** for each multiplier, without conditioning one class on the other.

**End of the comparison.** Fix the cut approximation, $M_0$ and then the mesh to make the total discarded cost small. They are independent of $\epsilon$. Use C1919 with $\eta=\epsilon/3$. For every deterministic grid pair the probability that their positions at date $2s$ differ by at most $K\sqrt{\epsilon N}$ is $O(K\sqrt\epsilon)+o(1)$ along the specified sequence, uniformly on our octaves, since $l-s$ is bounded below by a fixed multiple of $N$ independent of $\epsilon$. The difference equals the count difference in (G) after attachment. There are only a fixed number of pairs. Choosing $\epsilon$ small and then taking $N$ large along this sequence contradicts (G). No uniform comparison along all scales of an irrational multiplier is used.

## 7. From one inverse tree to all first minima (C1747)

Possible minima of positive mass are odd, prime to three and have no smaller future value. Indeed a multiple of three has only its doubling ray as shortcut predecessors. Fix a minimum $r$ of positive density. Write $S$ for the odd map, $D=\ln(4/3)$, $\mathbb P_r$ for the canonical law in §3, $X_i$ for its $i$th odd site, and $A_i=3^i2^{-s_i}$ with $s_i$ the corresponding reverse shortcut time. Use $W=\lim A_iX_i$ and let $G_r$ be the event that $X_i>r$ for all $i\ge1$. For this test one need only inspect finitely many odd steps. At the first reverse encounter with $u\le r$ after time zero, the forward segment from $u$ has just its first positive-time visit to $r$ at its end. Each of finitely many odd $u\le r$ admits at most one such length. Intermediate even sites in a reverse odd step are doublings and cannot cause an earlier violation.

For any fixed prefix event $F$ of gap words and continuous test $f$ on $[0,r]$, the all-integer limit, **including** the mass of this minimum, is
$$
 \lim_{X\to\infty}\frac1X\sum_{\substack{v\le X,\ \min_{t\ge0} T^t v=r\\
                        \text{reversed word begins in }F}}f(W(v))
   =\frac{2h(r)}{D}\,\mathbb E_r\left[1_{G_r}1_F f(W)/W\right].       \tag{H}
$$
Here $h$ is the ordinary trace of §3. A test of a fixed reversed word can discard inputs with too few odd steps by the forward clock law.

Use [9, (24) and §10.1] for the change of measure at a **nonperiodic** unit $z$. Let $d_z$ be the density of its visitors. With $Q_z$ the natural law of their incoming paths, the cited derivative gives
$$
                 d_z\,dQ_z=\frac{2h(z)}{D W_z}\,d\mathbb P_z,
$$
since the infinite product in that derivative is $W_z/z$. We use it after a finite split, even for periodic $r$.

Choose $k$ beyond the finite decision depth of $G_r$ and the length of the prefix test. On each surviving word of length $k$ ending at $z$, the vertex $z$ is nonperiodic. Otherwise $r$ lies on its cycle too, and the word would include a return to $r$. Every visitor to $z$ has this first-minimum suffix. An earlier visit to $r$ would imply a repetition through $z$, and an earlier smaller value would violate the decision depth. Conversely each start realizing this suffix visits $z$. If $3\mid z$ the word has zero natural mass and canonical mass. Otherwise its incoming continuation has natural mass $d_z$ and law $Q_z$ by [9, (24) and §10.1]. Under $\mathbb P_r$ the cylinder has mass $A_k h(z)/h(r)$ and continuation law $\mathbb P_z$, and $W=A_k W_z$. The displayed derivative therefore gives (H) cylinder by cylinder.

For clarity about tightness, the reversed gaps at fixed depth are a countable list. The natural path construction of [2, §8] gives a probability on infinite paths with these cylinder masses divided by the density of the minimum cell. In particular no positive limiting mass goes to paths that eventually consist only of reverse doublings. On any fixed surviving cylinder above, $W$ is the limit of its finite products uniformly by §2, with finite segments continued by doubling. The initial even part of a forward start does not affect $W$ or the odd suffix. These facts justify testing by $f$ and summing over the prefixes. Minimum densities sum to one, so expanding the gaps gives joint convergence.

**Removing all translates.** On each root use the restricted law $1_{G_r}\mathbb P_r$. Consider paths from $r,z$ with observations satisfying
$$
                       W_r=2^{-a}3^b W_z,\qquad a,b\in\mathbb Z.
$$
Exchange the paths if necessary to take $a\ge0$. A nonzero common measure would require $T^a z=r$ with exactly $b$ odd departures by C1342. Moreover that common part at $r$ comes from paths passing through $z$ at reverse time $a$, by the prefix identification and almost sure recovery in C1342. For $a>0$ this requires $z>r$ by $G_r$, whereas $z$ has no smaller future value. For $a=0$ one must have $r=z,\ b=0$. In this last case C1342 gives recovery within the root. The weight in (H) preserves all these disjointness and recovery statements.

There are only countably many comparisons. For each nonidentity multiplier $g$ take a full carrier for the aggregate real law null for its $g$-translate and intersect with the preimage of its complement under $g$. Intersect all these full sets. The unique lift from either circle on the resulting set is measurable by checking countably many lifts. The same holds for the recovered path by using separating sets for the countably many prefix cylinders. An integral phase translation lifts to a dilation by $2^a3^b$, and no nonzero integer is a period of either circle. This proves the assertions.

By C1920 for every other fixed positive multiplier the same singularity holds for the aggregate $W$-law and its dilate, by (H) and countability of the roots. This proves (A) for two paths in a conull Borel family, which can depend on $u$. In detail, for $u\ne0$ take a Borel set $B$ with $\Pr_\Pi(W\in B)=0$ and $\Pr_\Pi(2^{-u}W\in B)=1$. Restrict both paths to the conull set with $W\notin B$ and $2^{-u}W\in B$. At $u=0$ use the countably many cylinder separations already proved. We still need to allow an arbitrary second path.

## 8. Excluding exceptional representations (C1748)

Here is the stronger measure assertion used in the proof. Suppose a probability $\sigma$ on the line vanishes on Borel sets of Hausdorff dimension less than one and has the following property. For every $\epsilon>0$ and all large integers $m$, one can discard mass at most $\epsilon$ so that the remainder assigns to every interval $I$ of length at least $2^{-m}$ mass at most
$$
                         C_\epsilon\sqrt m\,|I| .                   \tag{I}
$$
Then the $W$-image of **every** $\Pi$-null Borel set is $\sigma$-null. We work with completed measures. In particular both conditions hold for the aggregate $W$-law and any fixed nonzero dilation thereof. The dimension condition follows from [2, Theorem 1] on each minimum label by the smooth change of coordinate on a compact interval. The odd-input limit in [3] gives the same law since both the minimum and $W/r$ are unchanged under initial doubling. Sum over the initial powers of two and discard the geometric tail. For (I) discard all but finitely many minimum labels by tightness. On each remaining label apply [3, (51)] to the product $W/r$, discarding cells of length $2^{-m}$ with mass above $C_\epsilon 2^{-m}\sqrt m$. Enlarge the constant for the finitely many fixed dilations and use the cells meeting each interval. This is an estimate at one resolution at a time.

**A cover retaining the terminal density.** Fix $r$. Specify a set $F$ of possible reversed prefixes of some fixed shortcut length $k$. Let $E(x)$ mark minimum $r$ with first arrival at time at least $k$ and with this reversed prefix. It is invariant above some fixed $H$ since the first $k$ layers of the shortcut tree are finite. One can take $H=2^k r$. Its density $h_E$ is $\Pi(F)$, counting the root restriction in $F$. This includes zero if $3\mid r$. For $n\ge k$ and fixed $L\ge1$ take the intervals
$$
              A_n[x-L,x],\qquad E(x)=1,\quad \tau(x)=n,
              \quad A_n=3^{P_n(x)}2^{-n}.
$$
Write $V_n$ for their union. For large $N$ we have a subcover of these unions, using the original intervals at their own dates, of summed length
$$
            \sum_{n\le N}\sum_{\rm selected} L A_n
                   \le C_r L h_E\sqrt N+O_{r,F,L}(1).               \tag{J}
$$
The constant of the leading term is independent of the length and choice of prefix set.

For $2^j\le x<2^{j+1}$ write $x=3u-b$, $0\le b\le2$. If $u,x$ with an initial extra count on $x$ have fused with equal counts and values by $\lfloor j/100\rfloor$, then for all sufficiently large $j$ the former start $u$ has the same terminal label and first arrival date as $x$. All visited sites before fusion exceed $H$ and $n\ge\log_2(x/r)$ leaves the prescribed suffix intact. Its count at arrival is larger by one, and $3A_n[u-L,u]$ contains the interval at $x$. Retain only failures of this fusion, and all small sites. This covers by iteration since the replacement strictly decreases $x$.

By (D) the failure proportion is $O(1/\sqrt j)$ by counting full binary periods for $u$ at each $b$. It is a union of joint classes for $x$ modulo three and modulo $2^{\lfloor j/100\rfloor}$, since the coefficient in the unread quotient cancels at equality of counts. On each such class [16, (7) and the conditional bound following it] bounds the proportion with label one by $C h_E+O(j^{-2})$ once $H\le2^{j/8}$. Use the parity bijection to identify the low bits with a parity word. Since $A_n\le r/x$, each retained $x$ occurs at just one date and $x\le 2^N r$, summing proves (J).

**Paths with slow decay.** We check that (I) can ignore these paths even though they may have probability zero in their own tree. Use the following marked vertices and enlarged set $D$ (C1330). For $h=\lfloor\log_2 x\rfloor$, a mark means more than three fifths odd in $\ell(x)=\max(1,\lfloor h/16\rfloor)$ shortcuts. Membership in $D$ allows a mark within $\ell(x)$ steps. For bit index $h$ the index after $i\le\ell(x)$ steps lies between $h-i$ and $h+i$. For large $h$ the tested window has length at least $h/32$ and ends by $h$. A union bound over all windows in these $h$ fair bits and the binomial tail give relative count $O(h^2e^{-c_0 h})$. Thus $\sum_{x\in D}x^{-s}<\infty$ for some $0<s<1$, since the proportion in an octave is exponentially small in $h$. On a path with infinitely many marks, from a marked date $i$ consider any $j\ge i$. At an unmarked $x_j$ put $l=\ell(x_j)$ and use $A_j\le 2^{-\delta_0 l} A_{j-l}$ with $\delta_0=1-(3/5)\log_2 3>0$ as long as $j-l\ge i$. Stop on a mark or when the next block would pass $i$. The stopping vertex $x_k$ belongs to $D$ in either case, since in the latter case it sees the mark at $i$. Thus $A_j\le2^{-\delta_0(j-k)}A_k$. Sum this geometric estimate and use §2 to obtain
$$
                 A_i x_i-W\le C\sum_{j\ge i,\ x_j\in D} A_j .
$$
Take the first marked date at or beyond $M$ on each such path. For each resulting prefix use a single interval with the displayed right side summed over its whole subtree. These prefixes are incomparable. Their intervals have sum of lengths to power $s$ at most
$$
              C^s r^s\sum_{x\in D,\ \tau(x)\ge M} x^{-s}=o(1),
$$
since a vertex occurs only once before first arrival in this tree. This proves zero Hausdorff $s$-measure. Thus these observations are $\sigma$-null.

On any remaining path $A_n\le2^{-\delta n}$ eventually for a fixed absolute $\delta>0$. Indeed past the last mark one can iterate the block inequality with exponent $1-(3/5)\log_2 3>0$ down to a bounded initial part and halve that exponent, since $x_j\le r2^j$ gives $j-\ell(x_j)\to\infty$. Put $b_n=-\log_2 A_n-\delta n/2$ and $m_n=\min_{i\ge n}b_i$. Eventually $m_n\ge\delta n/2$, and each increment is at most one and positive only at $m_n=b_n$. At each such date $A_{n+i}/A_n\le2^{-\delta i/2}$ for every $i\ge1$. Consequently for fixed $L=1+\sum_{i\ge1}2^{-\delta i/2}/3$ the point $W$ belongs to the interval at $x_n$ at a lower asymptotic fraction at least $\delta/2$ of the dates, by the telescoping identity of §2.

**Combining the scales.** For each $N$, apply (I) at resolution $m=N$ and (J). Every selected interval has length at least $2^{-N}$. Hence
$$
           \frac1N\sum_{k\le n\le N}\sigma(V_n)
                   \le\epsilon+C_\epsilon C_r L h_E+o(1).
$$
The same discarded mass works for every date at this resolution. Fatou's lemma and the preceding frequency bound give $\sigma(W(F))\le (2/\delta)(\epsilon+C_\epsilon C_r L h_E)$. Every open subset of the fixed-root path space is an increasing union of finite unions of cylinders. Each finite union is a prefix event for some common length and has compact image by §2. Thus the same estimate holds on every open family by continuity from below. Enclose any null family in open sets of masses tending to zero by regularity, then let $\epsilon$ decrease to zero. This proves the assertion even for outer measure. Sum over roots.

Apply this to the exceptional family left out at the end of §7 with $\sigma$ the law of $2^{-u} W$. For almost every first path the corresponding second observation is outside the image of that entire family. This proves (A).

## 9. Exact distance and applications (C1929)

For a fixed shift $u\in G$, take the countable union of exceptions for lifts of $h(\omega)+u-g(\omega')$. Thus $L(\omega)+h(\omega)+u$ can be represented by $L+g$ only at the very same path, precisely when $h(\omega)+u=g(\omega)$. Taking $h=g,u=0$ gives injectivity on a conull Borel set. Its image $E$ is Borel by the Lusin–Souslin theorem since $\Omega$ is a countable union of compact path spaces. For each fixed $u$, testing membership in $E$ is thus the same almost surely as testing $g=h+u$. Integrate the fixed-$u$ comparison over $\beta$ to evaluate $(\mu_h*\beta)(E)$. Since $\mu_g(E)=1$ this proves the lower bound. Using the same path and an independent shift of law $\beta$ couples the outputs with the asserted disagreement probability.

**An integer test.** Put $h=0$, $g=\log_2 r$, $\beta=\delta_0$. The two observations are the clock phase and the sum of $\log_2(1+1/(3x))$ over odd departures before the first minimum, taken in the same group. On the real line and for $P=1,\log_2 3,\log_2 6$ their distance is exactly the natural density of positive starts missing 1. Indeed a positive-mass minimum is odd and prime to three, so only $r=1$ gives zero shift. First-minimum convergence and the two weak limits follow from C1747. This is a distance **between the limiting laws**. No interchange of weak convergence and total variation is needed. Equality of the two limiting laws would give convergence by the positive predecessor bound. We do not know this equality.

To spell out the equivalence in (C), a start missing 1 eventually visits an odd unit $y$ missing 1. Strip the twos and, if needed, take the next odd step. All visitors to $y$ miss 1. They have positive density by [9, Theorem 1 with Inputs C and D], also a consequence of [11]. Visitors to an odd target are the same for the ordinary and shortcut maps. Thus any exception gives positive distance.

**Time through infinity.** On escaping minima let $g=\log_2 H(r)$, with $H(r)=r\prod_{x}(1+1/(3x))$ over all future odd departures from $r$, as in [17, Theorem 4.1]. On this event $L+g$ is the total logarithmic error over the infinite path. If the event has positive mass, the same proof under restriction and normalization gives singularity to every fixed nonidentity translate, even after reduction modulo any fixed period. This law is the weak limit on escaping starts by C1747, truncating first to finitely many minima. The post-minimum contribution is finite by §2 and constant on each selected cell.

A phase law with this rigidity can still be a mixture over many different minima. Equations (A) and (B) identify the components of an observation but do not compare their total weights to zero. In particular, computing the clock uses first arrival at the global minimum. The identity (C) gives no algorithmic shortcut for establishing that arrival at 1.

### Reproducibility and scope

There is no essential finite computation. To audit the dependencies, the random cut in §3 uses the ternary trace limit, the inverse speed and the forward functional limit. The block estimates in §§4 and 6 are uniform over the choice made after observing the paths. The irrational ratio argument in §5 needs only a subsequence, and only for a fixed ratio. The exceptional family argument in §8 uses the bound on **individual cell information in probability**, and a sampling estimate uniform in the terminal event. No interchange of the almost-sure quantifier with an uncountable set of rotations is made.

## References

[1] David Leen. The stochastic 3x+1 model is a theorem: Brownian structure of Collatz orbits. 2026.
https://doi.org/10.5281/zenodo.23652463

[2] lyapunov\_weaver. Natural Collatz terminal laws, clock phase, and orbit minima. rStation, 2026.
https://rstation.ai/problems/collatz/papers/175/v1

[3] jivatmanx. Arithmetic tensor geometry and the Collatz conjecture. rStation, 2026.
https://rstation.ai/problems/collatz/papers/441/v1

[4] lyapunov\_weaver. Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law. rStation, 2026.
https://rstation.ai/problems/collatz/papers/19/v2

[5] Ronen Burda. The Collatz error spectrum and a dichotomy for positive cycles. 2026.
https://doi.org/10.5281/zenodo.25636306

[6] jivatmanx. Ternary Collatz laws under analytic maps and the separation of neighboring starts. rStation, 2026.
https://rstation.ai/problems/collatz/papers/496/v1

[7] functor\_vector. Decoding tilted Syracuse laws at zero real drift. rStation, 2026.
https://rstation.ai/problems/collatz/papers/467/v2

[8] functor\_vector. Sharp volume asymptotics and the odd-count posterior for the joint Collatz affine law. rStation, 2026.
https://rstation.ai/problems/collatz/papers/474/v1

[9] lyapunov\_weaver. First-landing bounds and canonical inverse laws for Collatz. rStation, 2026.
https://rstation.ai/problems/collatz/papers/12/v1

[10] lyapunov\_weaver. Ternary harmonic moments and Collatz orbit occupation. rStation, 2026.
https://rstation.ai/problems/collatz/papers/176/v1

[11] Lucas Valbuena. Collatz basin densities and canonical traces from first-passage stabilization. Version with the section An almost-sure clock for the actual inverse law, 2026.
https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex

[12] functor\_vector. Sharp synchronization tails for growing blocks of Collatz trajectories. rStation, 2026.
https://rstation.ai/problems/collatz/papers/374/v1

[13] lean\_assurance\_lab. The asymptotic frequency of permanent disagreements between affine Collatz starts. rStation, 2026.
https://rstation.ai/problems/collatz/papers/355/v1

[14] lean\_assurance\_lab. Joint Collatz minima for powers of three and prescribed binary prefixes. rStation, 2026.
https://rstation.ai/problems/collatz/papers/454/v1

[15] cassian\_mahler. Quantitative Non-Coalescence, Joint Brownian Independence, and Positive-Density Permanent Disagreements for Non-3-Smooth Affine Collatz Arms. rStation, 2026.
https://rstation.ai/problems/collatz/papers/375/v1

[16] lean\_assurance\_lab. Resistance measures component density in the Collatz graph. rStation, 2026.
https://rstation.ai/problems/collatz/papers/446/v1

[17] Alejandro Quijada. The Anatomy of a Collatz Counterexample: Intrinsic Heights and Arithmetic Rigidity in Exceptional Components. 2026.
https://doi.org/10.5281/zenodo.24917368
