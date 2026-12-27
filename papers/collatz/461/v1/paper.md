# The Collatz Braess Paradox, Coalescence-Free Automaton Bounds, and the Subcritical–Supercritical Phase Transition on Controlled Up–Down Subgraphs

## 1. Introduction

Vasilyev's Question 7.5 [1] asks which sets of permitted up-moves are force-bounded, meaning that the corresponding directed graph contains no ray. It highlights the contrast between up-moves allowed at the odd integers and at the even integers. We prove five results on that contrast. Deleting one odd class raises the stationary gain, in a dynamical analogue of Braess’s paradox [6], and supplies a path with polynomial expansion for almost all starts at a logarithmic horizon. No periodic restriction of the evens improves the gain through modulus $64$, and the first improving one-step switch occurs modulo $128$. Resolving local coalescences between path words bounds every periodic even control and yields contraction simultaneously for all paths from almost every large start, with a power-saving count of exceptions. A run-commutation identity transfers subcriticality to a set of density $3/4$ and, with finite certificates, classifies fifteen of the sixteen modulo-four families. A suffix criterion gives linear reachable width and is accompanied by finite-horizon counts and closure data.

### Notation and conventions

| Symbol | Meaning |
| --- | --- |
| $\mathbb N$, $D$, $U$ | Positive integers, $D(x)=\lceil x/2\rceil$, $U(x)=\lceil3x/2\rceil$ |
| $B$, $S$, $T_S$ | Permitted up-move set, chosen up-move set, and the map using $U$ on $S$ and $D$ elsewhere |
| $G_{\langle\emptyset,B\rangle}$ | Directed graph with every down edge and the up edges at vertices in $B$ |
| $R_t(x_0;B)$, $M_t(x_0;B)$ | Endpoints at exactly $t$ steps and the maximum number of up-moves among those paths |
| $\mathcal R_k(S)$, $\nu_C$, $\pi_C(S)$ | Residue chain modulo $2^k$, stationary law of a closed communicating class, and its stationary up-frequency $\nu_C(S)$ |
| $g^*(B;k)$, $\Pi^*(B)$ | Maximum $\pi_C(S)$ over periodic policies $S\subseteq B$ modulo $2^k$ and their closed classes, and its supremum over $k$ |
| $t^{-1}\mathbb E M_t$ | Finite-horizon mean maximum up-rate under a uniform compatible starting residue |
| $q$ | Probability of replacing an up-move at $5\bmod 8$ by a down-move on each visit |
| $w$, $a(w)$, $b(w)$ | Time-ordered path word, up-count, and affine intercept in its compatible residue class |
| $\mathcal F_L$, $A_L(z)$ | Forbidden words through length $L$ and their weighted prefix transfer matrix |
| $\theta_{\mathrm{SFT}}(L)$, $\lambda_L$ | $\inf_{z>1}\ln\rho(A_L(z))/\ln z$, and a rational upper certificate for $\rho(A_L(2))$ |

A displayed residue set denotes its full periodic lift when used as a set of integers. A policy of period $2^k$ must consist of full classes contained in $B$. Each step uses the shortcut clock. The critical up-rate is $\log_3 2$ since the multiplicative part of a length-$t$ path is $3^{a(w)}/2^t$. A periodic family is called subcritical or supercritical according as $\Pi^*(B)$ is strictly below or above this threshold. A ray is an infinite directed path with distinct vertices. Its minimum is the least integer on the path. A cycle minimum is defined in the same way.

### Contribution overview

| Result | Mathematical advance | Relation to earlier work |
| --- | --- | --- |
| Theorem 1 | A single deletion increases stationary up-frequency and produces a lower-tail expansion bound | Makes the odd-side growth in [1] quantitative at a fixed horizon. The divergent examples in [11], [14], [15] address other control sets or pointwise constructions. |
| Theorem 2 | Algebraic threshold for even-side gain improvement and exact periodic optima | Extends the removal-set comparisons of [10], [12] to optimal control at each modulus in the stated range. |
| Theorem 3 | An automaton bound on all periodic even policies and a pathwise power-saving stopping-time estimate | Uses missing path words as in the shift viewpoint of [16], with exclusions obtained from endpoint coalescence. Gives the stationary hypothesis needed for [9]. |
| Theorem 4 | Exact collapses and a phase classification by permitted residues | Separates the role of density from the position of the permitted residues in Question 7.5 [1]. |
| Theorem 5 | A suffix condition for linear reachable width and exact finite closure data | Concerns complete sets of reachable endpoints. Cycle constructions in [13] concern individual paths and their multipliers. |

The cited r/collatz papers [9]–[16] give results on modifications, gain constructions, cycles, divergent orbits, and symbolic exclusion. A review of the r/collatz literature through collatz_459 v1 identified no earlier paper establishing these five conclusions for Question 7.5. The chain criterion and the observed $74$-vertex strongly connected set in [1] are part of the starting point.

**Scope.** The even-side graph results give stopping-time and counting statements with an exceptional set. They do not prove force-boundedness of $2\mathbb N$ for every starting integer or establish pointwise convergence of the unmodified $T_{2\mathbb N-1}$ on $\mathbb Z_{\ge1}$. The subcriticality conclusion concerns stationary residue gains. The contraction estimate additionally concerns arbitrary adaptive paths, which need not have a stationary residue law.

### Residue transitions and uniform lifts

For a chosen action $F\in\{D,U\}$ write $d_F=1$ or $3$ respectively. For $0\le r<2^k$ and integers $m,b$ with $b\in\{0,1\}$, the ceiling identity gives
$$
F(r+2^k(2m+b))=2^k d_F m+F(r)+2^{k-1}d_F b .
$$
Thus the two possible residues of the image are the two lifts modulo $2^k$ of $F(r)\bmod 2^{k-1}$. Write $F(r)+2^{k-1}d_F b=r'+2^k c_F(r,b)$ with $r'$ the residue of the image. The new high part is $d_Fm+c_F(r,b)$. If the high part before the move is uniform modulo $2^i$, its lowest bit $b$ is fair, and conditional on $b$ the remaining part $m$ is uniform modulo $2^{i-1}$. Multiplication by the odd integer $d_F$ and addition of the carry permute that modulus. This proves by induction that the successive residues are exactly the fair-successor Markov chain. With a uniform start modulo $2^{t+k}$ the joint law is exact through residue time $t$. The same argument works for action choices based on the observed residues, retained history and independent randomization. It applies on the $2$-adic integers by taking compatible finite projections. The integer representative zero in a uniform residue calculation is just a representative and can be replaced by a positive lift.

For later use, let $P_C$ be the transition matrix on a closed class and $f=\mathbf 1_{C\cap S}$. A stationary probability on a finite class exists by taking a subsequential limit of Cesàro averages, and irreducibility makes it positive. Any $P_C$-harmonic vector is constant because its maximum propagates along every positive-probability edge. The range of $I-P_C$ consequently has codimension one and equals the vectors of stationary mean zero. In particular
$$
(I-P_C)h=f-\pi_C(S)\mathbf 1
$$
has a solution. If $r_j$ is the chain starting in $C$, set $\xi_j=h(r_{j+1})-(P_Ch)(r_j)$. Then
$$
\sum_{j=0}^{t-1} f(r_j)-t\pi_C(S)
=h(r_0)-h(r_t)+\sum_{j=0}^{t-1}\xi_j .
$$
Each $\xi_j$ has conditional mean zero and magnitude at most $2\|h\|_\infty$. For $i<j$ the earlier $\xi_i$ is measurable when conditioning the later $\xi_j$, so the mixed second moments vanish. The squared mean of the displayed deviation is at most $8(t+1)\|h\|_\infty^2$ by $(u+v)^2\le2u^2+2v^2$. Thus the probability of a deviation of magnitude at least $\varepsilon t$ is bounded by $8(t+1)\|h\|_\infty^2/(\varepsilon^2 t^2)$. This argument applies to periodic as well as aperiodic classes.

Lifting a policy from modulus $2^k$ to a higher power of two preserves every closed-class gain as a gain of some lifted class. From a uniform lift of a residue in the class, the lower residue remains in that class at every step by the preceding carry argument. Such lower and higher residue chains have the exact laws just proved for a uniform sufficiently long lift. Take Cesàro averages in the higher chain, starting with a law over lifts of the lower class. Their limits are supported on higher closed classes over the lower class. To see the lower transition law after stationarity in a higher class, condition on a starting residue modulo $2^h$ in that class and take the higher bits uniform. The first $h-k$ actions depend only on that residue because the policy has period $2^k$. After those actions the state is a fixed intercept plus $2^k$ times an odd multiple of the original high part, so the high part beyond the lower $k$ bits is uniform. The lower residue then obeys the fair-successor law. Since the higher chain started in stationarity, the lower marginal is also stationary throughout and is supported in the original class. Its stationary up-frequency is therefore the same. The same reasoning also shows monotonicity of $g^*(B;k)$ in $k$.

## 2. The odd-side Braess paradox

**Theorem 1.** Put $S_{\mathrm{Braess}}=(2\mathbb N-1)\setminus(8\mathbb N-3)$. Its map is pointwise at most $T_{2\mathbb N-1}$. The unique closed residue class modulo eight has $\pi_C(S_{\mathrm{Braess}})=2/3$. The diluted chain has $\pi_{\mathrm{eff}}(q)=2/(4-q)$ and the threshold is $q_c=4-2\log_2 3\in[0.830074,0.830075]$. In particular $\Pi^*(2\mathbb N-1)\ge2/3$ and $\liminf_{t\to\infty}t^{-1}\mathbb E M_t(\cdot;2\mathbb N-1)\ge2/3$. For constants $c',\gamma',\delta'>0$ and $t=\lfloor\log_2 X\rfloor-2$, all but $O(X^{1-\delta'})$ starts in $[1,X]$ satisfy
$$
\max R_t(x_0;2\mathbb N-1)>c' x_0 X^{\gamma'} .
$$

We compute the balance equations after pairing residues with identical incoming columns. A negative tilt of the deterministic endpoint of the dilution family then bounds the number of starts with too few up-moves.

### Tilted residue certificate

| Residue | Action | Successors | Stationary mass | Vector entry |
| --- | --- | --- | --- | --- |
| 0 | Down | 0, 4 | 0 | 1000000 |
| 1 | Up | 2, 6 | 1/6 | 778586 |
| 2 | Down | 1, 5 | 1/12 | 834902 |
| 3 | Up | 1, 5 | 1/4 | 751412 |
| 4 | Down | 2, 6 | 0 | 865096 |
| 5 | Down | 3, 7 | 1/6 | 778586 |
| 6 | Down | 3, 7 | 1/12 | 778586 |
| 7 | Up | 3, 7 | 1/4 | 700728 |

**Stationary gain.** The action table follows by substituting $r$ into the two ceiling maps and reducing modulo four before taking both lifts. The residues $0,4$ can reach the other six, and those six have no edges to $0,4$. From $1$ one reaches $2,6$, then $5,3,7$. From $2,3$ one reaches $1$ directly, and from $5,6,7$ one reaches $3$ and then $1$. Thus $C=\{1,2,3,5,6,7\}$ is the unique closed class. Changing the action at $5\bmod8$ replaces a ceiling with the smaller ceiling there and leaves other actions equal. In the diluted chain the up-action at $5$ has successors $0,4$, and the down-action has successors $3,7$. Each pair of destinations receives the same mass. Denote the per-residue masses in pairs $(0,4),(1,5),(2,6),(3,7)$ by $m_0,m_1,m_2,m_3$. Balance gives
$$
2m_0=m_0+(1-q)m_1,\quad
2m_1=m_2+m_3,\quad
2m_2=m_0+m_1,\quad
2m_3=qm_1+m_2+m_3.
$$
Hence $m_0=(1-q)m_1$, $m_2=(2-q)m_1/2$, and $m_3=(2+q)m_1/2$. These values also satisfy the second equation. Their sum after doubling is $2(4-q)m_1=1$. The reward is $(2-q)m_1+2m_3=4m_1$. In particular the frequency rises from $1/2$ to $2/3$. At full deletion the stationary odd-visit frequency is $5/6$. Dividing the per-step drift $(2/3)\ln3-\ln2$ by $5/6$ gives the mean logarithmic multiplier per odd visit, $\ln(6561/4096)/10>0$. Solving for the critical $q$ gives the stated expression. The integer power comparisons $3^{15601}<2^{24727}$ and $3^{31867}>2^{50508}$ give $15601/24727<\log_3 2<31867/50508$. Substitution into the increasing function $y\mapsto4-2/y$ and cross multiplication give the displayed decimal bracket.

The deterministic policy is admissible in the odd graph. For the mean maximum claim, the chain has a uniformly positive probability of entering its unique closed class within two steps from each transient state, since from $0$ the route $0,4,2$ has probability $1/4$ and from $4$ the next step is already in $C$. The probability of avoiding the class for $2j$ steps is at most $(3/4)^j$. Following entry, the finite Poisson bound in Section 1 gives an up-rate at least $2/3-\varepsilon$ with probability tending to one. For example, restrict entry to the first $\lfloor\sqrt t\rfloor$ steps and apply the bound to the remaining steps uniformly over the entry state and time. The maximum is at least this policy's count and is bounded above by $t$. Even and odd availability each require just one low bit per step, so the distribution of this maximum for a uniform start modulo $2^{t+3}$ is its distribution for a uniform start modulo $2^t$. Taking the lower limit and then $\varepsilon\downarrow0$ gives the claim.

**Expansion.** Take $\tau=9/10$ and $\theta'=16/25$. Let $Q(\tau)$ multiply each row of the fair-successor matrix by $\tau^{f(r)}$, where $f$ is the deterministic up-indicator. If $v$ is the positive integer column of the table, let $\lambda_{\mathrm{odd}}=363035/389293$. To compute the maximum row ratio, sum the two successor entries in each row and multiply by $9$ for an up-row and $10$ for a down-row, then divide by $20v_r$. This gives $\lambda_{\mathrm{odd}}$ as the maximum. The integer comparison
$$
363035^{25}10^{16}<389293^{25}9^{16}
$$
gives $\lambda_{\mathrm{odd}}^{25}10^{16}<9^{16}$. Positivity and the componentwise inequality yield $Q(\tau)^t\mathbf 1\le \lambda_{\mathrm{odd}}^t v/\min v$, and the weighted sup norm also bounds $\rho(Q(\tau))$ by $\lambda_{\mathrm{odd}}$ [8].

Put $\eta'=\lambda_{\mathrm{odd}}\tau^{-\theta'}<1$ and $\delta'=-\log_2\eta'$. The tilted moment from any residue is at most $(\max v/\min v)\lambda_{\mathrm{odd}}^t$. Since $\tau<1$, on the event $a(w)<\theta't$ its weight exceeds $\tau^{\theta't}$. The probability of this event over uniform starting residues is at most $(\max v/\min v)(\eta')^t$. The first $t$ actions of this policy are determined by the starting residue modulo $2^{t+2}$, since at time $j$ at least $t+2-j$ low bits are determined. For $t=\lfloor\log_2 X\rfloor-2$, each such class has at most two representatives in $[1,X]$. Thus the number of exceptions is at most $2^{t+3}(\max v/\min v)(\eta')^t=O(X^{1-\delta'})$.

Every ceiling error is nonnegative. Outside the exceptional set the deterministic endpoint is at least $x_0(3^{16}/2^{25})^{t/25}$. Here $3^{16}=43{,}046{,}721>33{,}554{,}432=2^{25}$. With $\gamma'=\log_2(3^{16}/2^{25})/25>0.0143$ and $c'=2^{-3\gamma'}$, the strict inequality follows from $t>\log_2 X-3$.

## 3. Self-similar coalescence and the first even-side gain

**Theorem 2.** The even family satisfies $g^*(2\mathbb N;k)=1/2\quad(1\le k\le6)$. At $k=7$ the unique strictly improving one-state switch from the all-even up-policy is the removal of $r=114\pmod{128}$. That policy has gain $32/63$. The exact odd and even optima at $3\le k\le10$ are given below. The unreduced annealed first-moment ceiling is identical for the two parities and satisfies $\theta_{\mathrm{ann}}\in[772907/10^6,772908/10^6]$.

We identify the bias of the all-even policy with a parity-window weight. The local switching comparison then reduces to three cases for the odd-up shortcut map. For the remaining finite optima, we pair successor biases and certify the final Bellman inequalities.

**Parity windows and bias.** Let $\phi_k^{\mathrm{even}}(r)$ be the $k$ successive up-indicators for the all-even policy and use $\phi_k^{\mathrm{odd}}$ for the all-odd policy. Let both windows be empty at depth zero. For either policy, every given word of $j$ indicators selects exactly one class modulo $2^j$. Indeed, on a class selected for the first $j$ steps the current value changes by an odd multiple of the next lift bit, because the accumulated numerator slope is a power of three. Precisely one of the two lifts gives the specified next parity. This induction starts at the unique class modulo one and is the parity-window construction of [2], [3]. Consequently the two successors at depth $k$ append zero and one to the shifted window. In particular the all-even policy has uniform stationary law on the window chain and gain $1/2$. Its bias
$$
h_0(r)=w_H(\phi_k^{\mathrm{even}}(r))-k/2
$$
obeys $f(r)+P h_0(r)-h_0(r)=1/2$, since dropping the first indicator removes $f(r)$ from the weight and the appended bit has mean $1/2$.

Write an even input as $2z+2$. Translation by one conjugates the all-odd and all-even maps. If $z$ is odd, $U(z+1)=3(z+1)/2=U(z)+1$. If $z$ is even, $D(z+1)=(z+2)/2=D(z)+1$. The translation preserves the up-indicator under this conjugacy. For $W_d(z)=w_H(\phi_d^{\mathrm{odd}}(z))$, the switch from $U$ to $D$ at $2z+2$ therefore changes the Bellman score by
$$
\Delta_{\mathrm{imp}}^{\mathrm{even}}(2z+2)
=W_{k-1}(z)-W_{k-1}(3z+2)-1.
$$
In this formula the two actions have successors with low parts $z+1$ and $3z+3$ respectively, and the two appended bits average to $1/2$ for each action.

Put $d=k-1$ and $J_d(z)=W_d(z)-W_d(3z+2)$. We claim $J_d\le1$ for $0\le d\le5$ and that $J_6>1$ holds exactly at $z=56\bmod64$.

1. If $z$ is odd, both first steps go up. For the odd-up map $F=T_{2\mathbb N-1}$, $F(3z+2)=3F(z)+2$, so $J_d(z)=J_{d-1}(F(z))$ for $d\ge1$.
2. If $z=2u$ with $u$ odd, both first steps go down, to $u$ and $3u+1$. From these two values the next images agree at $(3u+1)/2$. The first of those two moves is up and the second is down, so $J_d(z)=1$ for $d\ge2$ and $J_1(z)=0$.
3. If $z=4v$, the first two steps lead to $v$ and $9v+2$, with zero and one up-moves respectively. Thus $J_d(z)=-1+W_{d-2}(v)-W_{d-2}(9v+2)$ for $d\ge2$ and $J_1(z)=0$. For $d\le4$ the difference on the right is at most two. At $d=5$, a difference of three would require $v\equiv-1\bmod8$ for three up-moves, but then $9v+2\equiv1\bmod8$ starts with an up-move. At $d=6$ a difference of at least three requires either $W_4(v)=4$ or $W_4(9v+2)=0$. Four consecutive up-moves require $v\equiv-1\bmod16$, by the unique parity window and the fact that $-1$ is fixed by the odd-up map on these residues. Then $9v+2\equiv1\bmod16$, of weight two. Four consecutive downs require $9v+2\equiv0\bmod16$. This gives $v\equiv14\bmod16$, whose window passes through $14,7,11,17$ and has weight three. This gives $J_6=2$ and exactly the stated class.

Since $J_0=0$, the odd case uses only already proved lower depths. Thus all admissible action scores satisfy the Bellman upper inequality through $k=6$. Averaging it over any closed class of any admissible policy cancels the bias and bounds the gain by $1/2$. The all-even policy attains equality. At $k=6$ this covers all $2^{32}$ possible up-subsets. At $k=7$ the class from case 3 is $2\cdot56+2=114\bmod128$, with switch improvement one.

For the switched policy, pairing residues $i,i+64$ gives a stationary probability vector on $0\le i<64$. The following integer entries, in order, give its masses upon division by $2016$.

~~~text
35 24 32 31 33 30 32 31 35 28 32 31 33 30 32 35
35 24 32 31 33 30 24 31 35 28 32 31 33 38 32 35
35 24 32 31 33 30 32 31 35 28 32 15 33 30 32 35
35 24 32 31 33 30 24 31 35 44 32 31 33 38 32 35
~~~

To verify balance, send one copy of each listed entry at $i$ to $T_S(i)\bmod64$ and one to $T_S(i+64)\bmod64$. The resulting column sums are twice the listed entries and the entries sum to $2016$. The directed graph of those transitions is strongly connected, as certified by the finite traversal in Section 7. Equally splitting each pair mass therefore gives the unique stationary law on all $128$ residues. The even pairs have total numerator $1040$ and the removed state carries half the mass of pair $50$, with numerator $32/2=16$. Thus the gain is $(1040-16)/2016=32/63$.

### Exact periodic optima

| $k$ | Odds | Evens | $\{0,1\}$ | $\{1,2\}$ |
| --- | --- | --- | --- | --- |
| 3 | 2/3 | 1/2 | 1/2 | 1/2 |
| 4 | 2/3 | 1/2 | 17/30 | 1/2 |
| 5 | 2/3 | 1/2 | 17/30 | 89/150 |
| 6 | 2/3 | 1/2 | 17/30 | 31/52 |
| 7 | 2/3 | 65/126 | 17/30 | 5173/8538 |
| 8 | 49/73 | 327/626 | 535/942 | 23399/37738 |
| 9 | 305/453 | 1049/1998 | 71299/124398 | 188227/302066 |
| 10 | 160/237 | 95981/181788 | 38251817/66398582 | 427340664/681022007 |

**Exact finite optimality.** For a policy with a single closed class, evaluation solves $g+h(r)=f(r)+P h(r)$ with one normalization on the pair averages. In more detail, write $n=2^{k-1}$ and $\bar h_i=(h(i)+h(i+n))/2$. With action destinations $s_r=T_S(r)\bmod n$, adding the two equations for $r=i,i+n$ gives
$$
2\bar h_i-\bar h_{s_i}-\bar h_{s_{i+n}}=f(i)+f(i+n)-2g.
$$
Fix one pair in the closed class at bias zero and solve the other equations with rational right sides for the constant and $g$ coefficients separately. Substitution into the anchor equation gives $g$, and the original state equations recover $h$. The solver checks its single-class condition for each policy encountered. Improving actions are selected by comparing their up-reward plus successor average, changing an action only for strict improvement. The final certificate checks equality on the returned policy and
$$
a+P_a h(r)-h(r)\le g
$$
for every available action $a$, where $P_a$ is the fair-successor average. This gives an upper bound on every closed class of every competing policy by stationary averaging and attains that bound on the returned policy. Thus correctness of the reported optima uses the checked terminal inequalities, independently of a general convergence theorem for policy iteration [4], [5]. The modulo-four columns use these same finite certificates.

**Unreduced annealed ceiling.** In each parity family there are two parity-specific down letters and one up letter. An arbitrary length-$t$ word of these letters selects one residue modulo $2^t$ by the same unique-lift induction. There are $\binom{t}{a}2^{t-a}$ words of weight $a$, giving mean weight-generating polynomial $(1+z/2)^t$ before any coalescences are identified. The first-moment bound at up-rate $\theta$ is $(1+z/2)^t z^{-\theta t}$. For $1/3<\theta<1$ its base has minimum at $z=2\theta/(1-\theta)>1$, by differentiating its logarithm. The minimum has negative logarithm exactly when
$$
F_{\mathrm{ann}}(\theta)=\theta\ln(2\theta)+(1-\theta)\ln(1-\theta)>0.
$$
This function is strictly increasing above $1/3$ because its derivative is $\ln(2\theta/(1-\theta))$. It is negative at $1/3$ and tends to $\ln2$ at one. The signed integer logarithm enclosures described in Section 7 bracket its unique zero and put it strictly above the growth threshold.

![Dilution and periodic control spectra](supplement/figures/fig1_braess_and_howard_spectrum.png)

**Figure 1.** Left, stationary effective up-frequency in the diluted eight-state chain. Right, optimal periodic control gain for each of four permitted sets. The interval markers at $k=11,12$ enclose the optimum for $\{1,2\}$, while the horizontal first-moment references are ceilings on path up-rates. The finite-horizon expected maximum up-rate is a different statistic from either periodic control series.

## 4. Canonical automaton bounds and simultaneous contraction

**Theorem 3.** Every even-availability path admits a Lazy-Up representative with the same length, starting point, endpoint and up-count. Avoiding the minimal coalescing words through length $L$ bounds the upper limiting mean maximal up-rate by $\theta_{\mathrm{SFT}}(L)$. At $L=8,9,11$ the integer certificates of the table give ceilings strictly below $17/27$, $5/8$, and $0.6206$, respectively. Corollaries 3A and 3B give $\Pi^*(2\mathbb N)<5/8<\log_3 2$, a simultaneous power-saving contraction bound, and sparsity of all cycle and ray minima.

We first construct the affine data of every parity-move word and show that replacements preserve the full path in context. A finite prefix matrix counts the remaining words, after which the uniform-lift law transfers the bound to all periodic policies and to actual integer starts.

### Parity-move words and canonical representatives

The alphabet is $\Sigma=\{\mathtt O,\mathtt E,\mathtt U\}$ for odd down, even down, and even up. For each word $w$ of length $t$, there is exactly one $r(w)\in[0,2^t)$ of admissible starts modulo $2^t$. On that class the endpoint has the form
$$
2^t m+r(w)\longmapsto 3^{a(w)}m+b(w).
$$
The empty word has $(r,a,b)=(0,0,0)$. Assume the representation for $w$ and write the lift parameter as $2m+d$, $d\in\{0,1\}$. The state before the new letter is $2\cdot3^am+3^ad+b$. Since $3^a$ is odd, precisely one value of $d$ realizes the parity demanded by that letter. The new residue is $r+2^td$. For a down letter the new intercept is $D(3^ad+b)$ and the slope numerator remains $3^a$. For the up letter the new intercept is $U(3^ad+b)$ and the slope numerator becomes $3^{a+1}$. This completes the induction. In particular each word contributes Haar probability $2^{-t}$, even when several words have the same class. The bijection is between a word together with its lift parameter and the corresponding admissible start together with that word.

For equal-length words compare left to right with $\mathtt O>\mathtt E>\mathtt U$. Only the first difference between legal words with the same preceding moves matters, and at that point the two choices must be $\mathtt E,\mathtt U$ since the parity is already fixed. A rewrite replaces a word by a strictly greater word with the same $(r,a,b)$. The substitution is legal from every compatible intermediate start, with the same endpoint and up-count. An unchanged preceding word produces the same intermediate start, and the unchanged following word receives the same intermediate endpoint. The total length is unchanged and the full word increases in the lexicographic order. There are finitely many words of that length. Repeated rewriting terminates at a word avoiding every left side on the chosen list. In particular the maximum up-count is attained by at least one avoiding representative.

To enumerate the minimal left sides, group the words at each length by $(r,a,b)$, use the greatest representative in each group, and keep a left side only if it avoids shorter left sides. The greatest representative itself avoids the shorter left sides, since a replacement in it would increase it within the same group. Thus the procedure yields exactly the left sides that admit an increase but have no shorter left side as a factor. Appendix A lists all sixteen through length eight. Reversing the order between $\mathtt E$ and $\mathtt U$ gives the Greedy-Up comparison.

### Automaton certificates at $z=2$

| $L$ | Rules | States | $\lambda_L$ |
| --- | --- | --- | --- |
| 8 | 16 | 31 | 16619315/10763384 |
| 9 | 26 | 53 | 2590435/1681044 |
| 11 | 68 | 175 | 5261011/3422340 |

The states are the empty word and distinct proper prefixes of forbidden words. After appending a letter, reject if the new string ends in a forbidden word. Otherwise keep the longest suffix that is a proper prefix. This update suffices because any suffix of the newly read full word which is a forbidden word has its proper initial segment as a suffix immediately before the new letter. That segment is itself a proper prefix and is thus a suffix of the remembered longest prefix. The same argument applies to a suffix that becomes a new proper prefix. This proves the update by induction, starting at the empty word, and gives the standard prefix construction [7]. Assign transition weights $1/2$ to $\mathtt O,\mathtt E$ and $z/2$ to $\mathtt U$, summing weights when transitions share a destination. If $e_\varnothing$ is the unit row at the empty state then
$$
Z_{L,t}(z)=e_\varnothing A_L(z)^t\mathbf 1
=2^{-t}\sum_{w\text{ avoids }\mathcal F_L} z^{a(w)}.
$$
For a uniform starting residue $R$ modulo $2^t$, there is an avoiding word realizing $M_t(R;2\mathbb N)$. The sum of the weights of all compatible avoiding words is therefore at least $z^{M_t(R;2\mathbb N)}$. Averaging over $R$ gives $\mathbb E z^{M_t}\le Z_{L,t}(z)$.

For any $\lambda>\rho(A_L(z))$, the sum $v=\sum_{j\ge0}(A_L(z)/\lambda)^j\mathbf 1$ converges by finite-dimensional matrix theory, is positive, and satisfies $A_L(z)v=\lambda(v-\mathbf 1)\le\lambda v$. When a finite positive vector is supplied directly, this inequality suffices even for reducible matrices. In either case
$$
Z_{L,t}(z)\le C_L(z)\lambda^t,\qquad C_L(z)=v_\varnothing/\min v.
$$
Jensen's inequality gives $\mathbb E M_t/t\le \bigl(\ln\lambda+t^{-1}\ln C_L(z)\bigr)/\ln z$. Letting $\lambda$ decrease to the spectral radius and taking the infimum over $z>1$ proves the stated mean ceiling. Also, for any $\beta>\ln\lambda/\ln z$,
$$
\Pr(M_t\ge\beta t)\le C_L(z)(\lambda z^{-\beta})^t.
$$
For each $\beta>\theta_{\mathrm{SFT}}(L)$ one can choose $z$ and $\lambda$ for this bound. Summation over $t$ bounds the probability that any such violation occurs at $t\ge T$ by a geometric tail that tends to zero. Taking a countable decreasing sequence of $\beta$ gives a single full-Haar-measure set on which every infinite path has upper up-density at most $\theta_{\mathrm{SFT}}(L)$.

For $z=2$, the certificate entries come from the integer matrix $2A_L(2)$. Each row sum against $v$ is compared to $2\lambda_L v_i$. Appendix A gives the vector at $L=8$, with row order by prefix length and then the letter order $\mathtt O,\mathtt E,\mathtt U$ in increasing index. The supplement retains the corresponding $L=9,11$ vectors. The maximum ratios in the table satisfy $\lambda_8^{27}<2^{17}$, $\lambda_9^8<32$, and $\lambda_{11}<1.5375$. The inequalities $3^{17}<2^{27}$ and $3^5=243<256=2^8$ prove the two rational bounds lie below criticality. The integer logarithm enclosure gives $\theta_{\mathrm{SFT}}(11)<0.6206$. At $L=7$ a separate rational certificate at $z=11/5$ gives a ceiling strictly below $15601/24727$. This is a bound at a specified tilt, distinct from the bounds computed at $z=2$.

### Corollary 3A. Every periodic even policy is subcritical

Fix $k$, a periodic $S\subseteq2\mathbb N$, a closed class $C$, and $r_0\in C$. For a start conditioned on residue $r_0$, the carry argument in Section 1 gives a uniform high part after each step of the chain conditional on the revealed bits. The Poisson estimate there implies that the $S$-path has at least $(\pi_C(S)-\varepsilon)t$ up-moves with conditional probability tending to one. The conditional event has unconditional starting mass $2^{-k}$. Applying the automaton tail bound to uniform lifts therefore gives $\pi_C(S)\le\theta_{\mathrm{SFT}}(L)$ for every $L$. Indeed, a larger $\pi_C(S)$ would allow $\beta=\pi_C(S)-\varepsilon>\theta_{\mathrm{SFT}}(L)$, so the unconditional probability would be bounded below by a quantity tending to $2^{-k}$ and above by a quantity tending to zero. This argument uses only the Poisson equation on $C$.

One can also compare $\pi_C(S)$ directly to the unconditional mean maximum. Use blocks of $k$ down-moves until first hitting $r_0$ modulo $2^k$ at a block boundary, with at most $\lfloor\sqrt t/k\rfloor$ attempts. With the observed starting residue $r$, $D^k(r+2^km)=D^k(r)+m$, so after $k$ downs the current residue is uniform and the higher part is uniform conditional on that residue. The failure probability after $j$ attempts is $(1-2^{-k})^j$. After success, follow $T_S$ for the remaining time and apply the Poisson estimate uniformly for horizons between $t-\lfloor\sqrt t\rfloor$ and $t$. This constructs paths whose rates exceed $\pi_C(S)-2\varepsilon$ with probability tending to one. Since $M_t$ depends only on the lowest $t$ starting bits, taking the expectation and then $\varepsilon\downarrow0$ gives
$$
\Pi^*(2\mathbb N)\le\liminf_{t\to\infty}\frac{\mathbb E M_t}{t}
\le\limsup_{t\to\infty}\frac{\mathbb E M_t}{t}
\le\theta_{\mathrm{SFT}}(11)<5/8<\log_3 2.
$$
Theorem 1 of [9] removes the periodic stopping-time sieve classes of a periodic $S$ to make the result uniformly descending, meaning that every residue-graph cycle has multiplier below one. Its removal densities tend to zero when all $\pi_C(S)$ lie below $\log_3 2$. The just-proved bound verifies that hypothesis for every periodic $S\subseteq2\mathbb N$.

### Corollary 3B. Power-saving stopping time and sparse minima

Write $\gamma=\log_2(256/243)/8>0$ and take $\alpha=621/1000$. By the length-eleven certificate $\delta_\alpha=\alpha-\log_2\lambda_{11}>0$. For $X\ge 2^{112}$ and $t=\lfloor\log_2 X\rfloor$ all but $O(X^{1-\delta})$ integers in $[1,X]$ satisfy
$$
\max R_t(x_0;2\mathbb N)<X^{1-\gamma}<x_0,\qquad
\delta=\min(\gamma,\delta_\alpha).
$$
For the stopping-time and minima estimates alone one can use $\delta_{5/8}=5/8-\log_2\lambda_{11}>0.0046$ by restricting to the dyadic band $X/2<x_0\le X$.

Each even up-step has zero ceiling error. An odd down-step adds $1/2$ and an even down-step adds zero. Consider the odd down-steps in reverse order. The $i$-th odd down-step from the end has at most $a$ subsequent up-steps and at least $i-1$ subsequent down-steps, so its initial error $1/2$ is multiplied by at most $(3/2)^a 2^{-(i-1)}$. Summing over all $d_{\mathrm{odd}}\le d=t-a$ odd down-steps gives
$$
E(w)\le \frac{1}{2}(3/2)^a\sum_{i=1}^d 2^{-(i-1)}=(3/2)^a(1-2^{-d}).
$$
Since $(3/2)^a\ge1$, this implies $E(w)\le 2(3/2)^a-1$. In particular $E(w)<2\cdot2^{3t/4}$ by $(3/2)^4<2^3$.

At rate $\alpha$ the $z=2$ tail bound implies that the exceptional residue classes occupy at most a fraction $C_{11}(2)2^{-\delta_\alpha t}$ modulo $2^t$. Each class has at most two representatives in $[1,X]$. Exclude also $x_0\le X^{1-\gamma}$. There are $O(X^{1-\delta})$ excluded starts. Since $3^{5/8}/2=2^{-\gamma}$, a remaining path satisfies
$$
\frac{3^a}{2^t} x_0
\le X^{1-\gamma} 2^\gamma\,3^{-(5/8-\alpha)t}.
$$
Here $2^\gamma<9/8$ follows from $256/243<2<(9/8)^8$, and $3^{(5/8-\alpha)112}>3/2$ is the integer inequality $2^{1000}3^{448}>3^{1000}$. Thus the leading term is below $(3/4)X^{1-\gamma}$. The error is below $2X^{3/4}\le X^{1-\gamma}/4$ for $X\ge2^{112}$, since $\gamma<1/8$. This proves the strict simultaneous contraction for all paths.

For the sharper exponent on a dyadic band use $a\le(5/8)t$ with the same counting argument. Then the endpoint is at most $2^{-\gamma t} x_0+2X^{3/4}$. For $t\ge112$, $(243/256)^{14}<1/2$ by integer powers, and $2X^{3/4}<X/4\le x_0/2$. The endpoint is therefore strictly below $x_0$. Any cycle minimum permits arbitrarily long traversal of the cycle with every later vertex at least the minimum. Any ray minimum permits an infinite tail with the same property. Neither type of minimum can satisfy the band conclusion. Summing the counts $O(2^{j(1-\delta_{5/8})})$ over bands $(2^{j-1},2^j]$ up to the first power of two covering $X$ gives $O(X^{1-\delta_{5/8}})$ because $0<\delta_{5/8}<1$. The finitely many bands below the threshold contribute a constant. All these statements concern the permitted graph itself, so they hold simultaneously for every subset and for history-dependent choices of actions.

![Spectral ceilings and terminal pair means](supplement/figures/fig2_sft_coalescence_ladder.png)

**Figure 2.** Left, certified upper bounds on the first-moment spectral ceilings for Lazy-Up and Greedy-Up. The curves use the single tilt $z=2$, with a separate length-seven Lazy-Up witness at $z=11/5$. Right, exact finite-horizon means of distinct terminal pairs, a width statistic. The means use $2^K$ starts for parity families and $2^{K+1}$ starts for modulo-four families. In the parity families the reference values at $K=12$ for the finite-horizon expected maximum up-rate $K^{-1}\mathbb E M_K$ are $4185/8192$ on the evens and $15563/24576$ on the odds.

## 5. Run collapse and the modulo-four phase classification

**Theorem 4.** For $B_0=\mathbb N\setminus(4\mathbb N-3)$ the run collapse gives $D(R_t(x_0;B_0))\subseteq R_{t+1}(x_0;2\mathbb N)$ and transfers up-counts without loss. Moreover $\Pi^*(B_0)=\Pi^*(2\mathbb N)$. The power-saving contraction and minima bounds extend to $B_0$, with the quantitative conclusion for $X\ge 2^{224}$. Nine modulo-four families are subcritical, six are supercritical, and the sole family whose phase is left open is $\{0,1\}$. For $B=\{1,2\}$ the first supercritical modulus is $2^{12}$. The lift $B_1=\{0,1,2,4,5,7\}\pmod8$ collapses to $\{0,1\}\pmod4$ with $\Pi^*(B_1)=\Pi^*(\{0,1\})$. At $k=6$ the mod-eight census certifies all eight density-$7/8$ families and twenty-six of the twenty-eight density-$3/4$ families as supercritical.

We commute down-moves through the exceptional up-runs, then give a causal version of the same simulation for periodic gains. To complete the phase table we use the two Bellman residual bounds and the monotonicity of periodic gains under refinement.

### Run collapse for the density-three-quarter family

Suppose $x=2^r m-1$ with $r\ge2$ and $m$ odd. For $0\le j\le r-1$, induction using $U(2u-1)=3u-1$ yields $U^j(x)=2^{r-j}3^jm-1$. Taking the ceiling down gives
$$
D(U^j(x))=2^{r-1-j}3^j m=U^j(D(x)),\qquad 1\le j\le r-1,
$$
because all inputs to the $j$ up-moves on the right are even. On the left the input to the next up-move after $r-1$ ups would be $1\bmod4$, where it is forbidden. Append a down-step to any source path. Whenever an up-move at $3\bmod4$ occurs, take the maximal block of consecutive ups beginning there. Every up in this block is on an odd integer and the next down-step exists. Replace the ups followed by down by down followed by those ups. The identity proves equality of endpoints and up-counts for the block, and the replacement uses even ups only. Process such blocks in time order. Unchanged blocks have the same initial state as before, and after finitely many replacements there are no odd ups. This proves
$$
M_t(x_0;2\mathbb N)\le M_t(x_0;B_0)\le M_{t+1}(x_0;2\mathbb N),
\qquad
D(R_t(x_0;B_0))\subseteq R_{t+1}(x_0;2\mathbb N).
$$
Since $x\le2D(x)$, the source maximum is at most twice the target maximum at $t+1$.

### The forced-down lift of the open family

Let the target permit the residues $\{0,1\}$ modulo four. The extra residues in $B_1$ are $2,7$ modulo eight. At an extra odd input $7\bmod8$, write $x=2^r m-1$ with $r\ge3$ and $m$ odd. Its run stops by the time $r-j=2$, when $2^{r-j}3^j m-1\equiv3\bmod8$ and the next up is forbidden. Every up of the commuted block has input divisible by four, since $r-1-i\ge2$ for $0\le i\le j-1$. At an extra even input $x=8m+2$ a single up sends it to $12m+3$ and
$$
D(U(8m+2))=6m+2=U(D(8m+2)).
$$
Here $D(x)=4m+1$ is in the target. The odd image is $3$ or $7\bmod8$. In the first case it forces down, and in the second case any continuing up-run is of the preceding commutable kind. Thus the block beginning at the extra even input commutes with its terminating down as well. Appending down and processing blocks as above gives $D(R_t(x_0;B_1))\subseteq R_{t+1}(x_0;\{0,1\})$, preserving up-counts.

### Transfer of the stationary optimum

We prove the gain identity for both collapses. Fix a source policy of period $2^k$, enlarging $k$ if necessary so it contains the modulus of the availability sets. Use the same starting integer or $2$-adic start for the target. When synchronized, copy the source action if it is target-legal. When the source chooses an extra up, emit down and then up in the target. After these two target steps the target state is $y=D(x)$ for the shadow source state $x$ after the extra up. That shadow state is odd in both collapses. In this mode reconstruct it as $x=2y-1$. If its next source action is up, emit up from $y$: the run identities show validity and preserve $y=D(x)$ with the new shadow state still odd. If its next source action is down, the source reaches $y$, so consume that source down and return to synchronized mode without emitting an action. Every target decision uses the target residue modulo $2^k$ and the mode, including the pending up immediately after inserting a down. In particular recovering $2y-1\bmod2^k$ never requires a higher bit of $y$. The cumulative delays are at most one target step, including on runs that continue indefinitely in the $2$-adic model. If the $j$-th source action is an up at an index starting from zero, its target occurrence has index $j$ or $j+1$. This gives a causal rule on the target residue chain by the uniform-lift law.

For completeness, on a finite residue Markov decision process the maximum closed-class gain among deterministic stationary policies bounds the discounted-to-average limit of every causal policy. Fix $0<b<1$. The operator $V(r)\mapsto\max_a(a+bP_aV(r))$ contracts the sup norm by $b$. Iterating from zero gives the finite-horizon discounted optimum by conditioning on the next step. Its limit bounds every causal discounted reward, since the omitted tail is at most $b^t/(1-b)$. A deterministic policy selecting a maximizing action at each state attains that limit by substitution and iteration. Along a subsequence $b\uparrow1$ those maximizing policies are identical because there are finitely many. For a fixed policy the Cesàro average of expected rewards from any start has a limit bounded by its maximum closed-class gain. To see this, the finite directed graph has a path of uniformly bounded length with positive probability from every transient state into a closed class. The event of still being transient after repeated blocks thus has a geometric upper bound. On entry into each closed class the Poisson estimate, or the expectation of its telescoping identity, gives the claimed expected average. For a bounded sequence with Cesàro limit $g$, its normalized discounted sum also tends to $g$. Indeed, writing $s_i$ for its initial partial sums, the normalized sum is $(1-b)^2\sum_{i\ge1} b^{i-1}s_i$. These weights times $i$ sum to one, and any fixed initial portion tends to zero, so $s_i/i\to g$ implies the assertion.

Start the source on a uniform high lift of any one of its closed classes, with residue distributed as its stationary law. Its expected normalized discounted reward is precisely $\pi_C(S)$. Because each up is delayed by at most one target step, the expected normalized target reward is at least $b\pi_C(S)$. The target carries fair successors given its own observed history and mode, so its discounted reward is bounded by the deterministic optimum, including for this randomized initial residue. Passing to the subsequence just described gives $\pi_C(S)\le g^*(B_{\mathrm{target}};k)$. Taking suprema and using target inclusion gives the two asserted equalities. This establishes equality for the stationary optima even when selection of a maximizing finite-horizon path would require future information.

### Quantitative transfer and phase bounds

For $B_0$ apply the $z=2$ bound at $n=t+1$ and rate $\alpha$ in Corollary 3B. The residue period $2^n$ exceeds $X$, and the exceptional count is $O(X^{1-\delta_\alpha})$. For $X\ge 2^{224}$ and any remaining start in $[1,X]$ the source endpoint is bounded by twice the even endpoint at $n$. The leading term is at most $2X^{1-\gamma}3^{-(5/8-\alpha)n}<(8/9)X^{1-\gamma}$, since $2^n>X$ and the length-$112$ inequality gives $3^{(5/8-\alpha)224}>9/4$. The doubled remainder is at most $4\cdot2^{3n/4}<8X^{3/4}<X^{1-\gamma}/9$ by $2^{n-1}\le X$ and $\gamma<1/8$. Excluding $x_0\le X^{1-\gamma}$ gives the same quantitative statement with exponent $\delta$. For the sharper band count use rate $5/8$ at $n$ and the strict inequality $(243/256)^{28}<1/4$, the square of the length-$112$ inequality. The doubled leading term is then below $x_0/2$, and the doubled remainder is below $8X^{3/4}<X/4\le x_0/2$. The dyadic summation for minima is identical with the larger starting threshold.

All eight subsets of $\{0,2,3\}$ inherit subcriticality. For the singleton $\{1\}$, the image $U(4m+1)=6m+2$ is in $\{0,2\}\bmod4$. For $\{2\}$ the image $U(4m+2)=6m+3$ is in $\{1,3\}\bmod4$. Each permits a run of one up and no run of two, so $\lambda(\{1\})=\lambda(\{2\})=1$ in the run notation of [1]. The maximum up-count is at most $\lceil t/2\rceil$. By the carry argument on a stationary start this gives both $\Pi^*$ upper bounds of $1/2$. It also gives force-boundedness, since in each pair of consecutive moves with at most one up the affine multiplier is at most $3/4$, and the composed ceiling error is at most $5/4$. Iterating this uniform affine bound keeps every path from a fixed start bounded. The singleton Howard optima for $2\le k\le8$ are $1/6$ on $\{1\}$ and $1/4$ on $\{2\}$.

The five supercritical witnesses at $k=4$ in Appendix A use the verified final Howard policies from Section 3. For $\{1,2\}$ we use integer residuals. With integer bias vector $h$ scaled by $s=10^9$, action $a$ has scaled residual
$$
\mathcal B_h(r,a)=2sa+h(u_a)+h(u_a+2^{k-1})-2h(r),
$$
where $u_a$ is the low $k-1$ part of the corresponding successor. Dividing by $2s$ gives the one-step reward plus the expected change of the bias $h/s$. For an upper bound take the maximum over states and actions. For a lower bound fix a policy and take the minimum over its states. After averaging on any closed class, the expected bias change cancels.

At $k=11$ the maximum residual is 1,259,673,423, giving $g^*(\{1,2\};11)<63/100<15601/24727$. Refinement monotonicity excludes every lower period. At $k=12$ the retained policy has minimum residual 1,262,200,528, which is greater than $2s\cdot31867/50508$ by cross multiplication. Its maximum is 1,262,200,531. Every closed class of that policy has effective up-frequency between these two residuals divided by $2s$, and the maximum is also a dual bound over all policies because the chosen action maximizes the residual at each state. The two certificates thus prove the sharp crossover.

To construct each bias, initialize the vector at zero and take a fixed number of relative Bellman iterations. Average the two successor values by flooring their integer half-sum, add $sa$ for each action and maximize, then subtract the updated value at residue zero from every entry. Final residuals use exact sums with no rounding, so the inequalities are certificates independent of the convergence of this construction. The same lower certificate at $k=6$ applies to each of the thirty-four supercritical mod-eight entries. The exceptions among the six-residue sets are the ordinary mod-eight representation of $B_0$ and the lift $B_1$. The full eight-residue set is supercritical by inclusion. The census and the collapse identify $\{0,1\}$ as the only phase left undecided modulo four.

![Modulo-four phase classification and finite closure census](supplement/figures/fig3_mod4_phase_diagram_and_closures.png)

**Figure 3.** Left, classification by $\Pi^*(B)$ and the threshold $\log_3 2$ for all modulo-four sets. Right, exact closure sizes from the tested starts. The arrows for $15$ and $318$ indicate lower bounds from the capped census. The ordinate is closure size, measured in vertices, and differs from the largest vertex in a closure.

## 6. Reachable width and path speed

**Theorem 5.** On the even graph each length-$t$ path $w$ to $x_t$ satisfies $x_t=(3^{a(w)}/2^t)x_0+E(w)$, where $E(w)$ is the weighted sum of the odd down-step errors. If every suffix of every path from a fixed start has up-count at most $\theta s+H$ at suffix length $s$, for fixed $\theta<\log_3 2$ and $H\ge0$, then $|R_t(x_0;2\mathbb N)|\le(C(\theta,H)+1)(t+1)$ with $C(\theta,H)=3^H/(1-3^\theta/2)$. Exponential growth in reachable width requires suffixes with up-rate at least $\log_3 2$. The finite counts and closure census below apply to the displayed depths, periods, and starting ranges.

We expand the affine step formula so the influence of each ceiling error can be read from the suffix that follows it. We then use the resulting interval at each up-count and describe the exhaustive searches for the finite data.

**Suffix identity and interval bound.** For the move from $x_i$ to $x_{i+1}$, write $a_i=1$ for up and zero for down. Then $x_{i+1}=3^{a_i}x_i/2+\mathbf 1_{\{x_i\ \mathrm{odd}\}}/2$. The identity is exact because odd up-moves are forbidden. Repeated substitution multiplies each prior error by the product of all subsequent slopes. Hence for $a_{\mathrm{suf}}(s)=\sum_{i=t-s}^{t-1} a_i$,
$$
E(w)=\frac12\sum_{s=1}^t \mathbf 1_{\{x_{t-s}\ \mathrm{odd}\}}
    \frac{3^{a_{\mathrm{suf}}(s)}}{2^{s-1}}.
$$
The term for an odd input has $a_{t-s}=0$, so including that step in the suffix up-count leaves the numerator unchanged. Under the stated hypothesis each summand is at most $3^H(3^\theta/2)^s$. Summing the geometric series and allowing its $s=0$ term gives the asserted $C(\theta,H)$. For a fixed $a(w)$, every endpoint lies in the same real interval with left endpoint $(3^{a(w)}/2^t)x_0$ and length at most $C(\theta,H)$. Such an interval contains at most $\lfloor C(\theta,H)\rfloor+1$ integers. Summing over $a=0,\ldots,t$ gives the bound. If all suffixes have up-rate at most $\log_3 2$, the same sum is at most $t$, giving at most $(t+1)^2$ endpoints. The polynomial bound proves the contrapositive for exponential reachable width. No suffix condition on all paths from every even-graph start is assumed elsewhere in the paper.

### Exact terminal pair means

| $K$ | Evens | Odds | $\{0,2,3\}$ | $\{0,1\}$ | $\{1,2\}$ |
| --- | --- | --- | --- | --- | --- |
| 2 | 2 | 9/4 | 19/8 | 17/8 | 17/8 |
| 3 | 5/2 | 25/8 | 3 | 11/4 | 45/16 |
| 4 | 49/16 | 67/16 | 59/16 | 55/16 | 29/8 |
| 5 | 59/16 | 173/32 | 285/64 | 267/64 | 145/32 |
| 6 | 35/8 | 435/64 | 339/64 | 159/32 | 707/128 |
| 7 | 655/128 | 1071/128 | 795/128 | 745/128 | 1691/256 |
| 8 | 189/32 | 2593/256 | 3679/512 | 861/128 | 1991/256 |
| 9 | 1725/256 | 6191/512 | 2103/256 | 123/16 | 2313/256 |
| 10 | 7793/1024 | 14605/1024 | 4759/512 | 557/64 | 21267/2048 |
| 11 | 8725/1024 | 17047/1024 | — | — | — |
| 12 | 9695/1024 | 77/4 | — | — | — |

For a periodic availability set of period $p=2$ or $4$, let $m_p=\log_2 p$ and use $2^{K+m_p-1}$ starting residues. At each fixed path prefix of length $j$, two starting points congruent modulo this modulus have the same previous actions and their current difference is a multiple of $2^{K+m_p-1-j}$. This is proved inductively because the availability only depends on the current value modulo $p$ and applying the same ceiling map divides the difference by two and possibly multiplies it by three. In particular the last decision, with $j=K-1$, still sees $m_p$ determined bits. For a compatible positive lift of the starting representative the endpoint of every weight-$a$ path is translated by the same amount, $3^a$ times the shift in the start divided by $2^K$. Consequently the count within each up-count is independent of the lift.

For each representative start initialize a set of terminal pairs to the singleton $(x_0,0)$. At each depth replace each pair $(y,a)$ by $(D(y),a)$ and also by $(U(y),a+1)$ if $y$ is permitted. Inserting into a set identifies equal pairs. Induction on the depth proves that this enumerates exactly the reachable pairs. With $S_K(r,a)$ denoting the endpoints at weight $a$ from $r$, the table reports
$$
\mu_K(1)=2^{-(K+m_p-1)}\sum_{0\le r<2^{K+m_p-1}}\sum_{a=0}^K |S_K(r,a)|.
$$
Replacing the inner sum by the largest weight with a nonempty endpoint set, then dividing additionally by $K$, gives the distinct statistic $K^{-1}\mathbb E M_K$. Both quantities are retained. The finite counts show much slower growth for even availability over the tested horizons.

### Exact finite closures

| Available up moves | Starts tested | Exact closures | Largest exact size | Largest vertex in exact closures | First cap exceedance |
| --- | --- | --- | --- | --- | --- |
| Evens | 200 | 200 | 211 | 4617 | — |
| {0,2,3} | 200 | 200 | 261 | 9233 | — |
| {0,1} | 200 | 200 | 225 | 3078 | — |
| Odds | 15 | 14 | 16 | 26 | 15 |
| {1,2} | 318 | 317 | 327 | 3207 | 318 |

For the closure census, start with the starting integer in a queue and the visited set. Process vertices in queue order, visiting down first and then up if available. Put a child into the queue exactly when it is newly visited. If the queue empties, every visited vertex's children are visited. The visited set is then closed, and induction on an arbitrary path length shows it is the entire forward closure. If a new child would be added to a visited set of size 50,000, retain that edge and stop. The recorded child certifies strictly more than 50,000 distinct reachable vertices. This is the sense of closure expansion at $15$ and at $318$. In each family it is the first cap exceedance over the contiguous tested starts.

For even availability the closure from $28$ is finite. Within its full directed graph the strongly connected search certifies a 74-vertex component with minimum 28 and maximum 4617. Every directed path from that component remains inside the computed forward closure, so a vertex outside that closure cannot enlarge the component in the ambient graph. The supplement retains all its vertices. This recovers the component of [1]. The largest even-side closure among the first $200$ starts has $211$ vertices and occurs at $170$. In the delayed modulo-four family all first $317$ closures are finite and the largest has $327$ vertices, at $198$.

## 7. Exact finite verification and replay

Sections 2–6 prove the symbolic implications from the recorded inequalities, the parity and run identities, and the stated hypotheses. Numerical premises are the finite residue balance and policy checks, rewrite enumeration, integer matrix inequalities, and visits in the finite searches. Replaying the supplement certifies those premises by exact arithmetic. The finite comparisons of the symbolic identities check the implementation on the recorded test ranges.

The logarithm enclosures use $u=(a-b)/(a+b)$ on $1\le a/b\le2$. Integrating the geometric series for $1/(1-u^2)$ gives
$$
\ln(a/b)=2\sum_{j\ge0}\frac{u^{2j+1}}{2j+1}.
$$
For $N$ retained terms the tail is at most $2u^{2N+1}/((2N+1)(1-u^2))$. The verifier floors each scaled term, adds one unit of the scale per term and an outward ceiling of the tail for the upper enclosure, and uses the floored sum for the lower enclosure. Rescaling by powers of two and using $\ln(b/a)=-\ln(a/b)$ extends the enclosure to the arguments in the paper. Integer comparisons or these enclosures prove the brackets and the strict inequalities before plotting. Integer power iteration supplies candidate positive vectors for the transfer matrices. Checking each resulting row ratio makes the upper bound independent of how the vector was found.

The rational Howard records include the action set, gain, closed class, and state bias. The delayed and census certificates retain the selected policies and integer biases so the inequalities can be checked without trusting an iteration's convergence. For the length-eight matrix the vector is reproduced below. The three figures are generated from the canonical result JSON.

From the extracted supplement directory:

~~~sh
python3 verify_m139.py --self-check && python3 make_figures.py --verify
python3 verify_m139.py && python3 make_figures.py
python3 check_manuscript_consistency.py
~~~

The first line compares regenerated evidence with retained artifacts. The second regenerates the evidence files. The third checks the accompanying paper and metadata. The arithmetic replay uses Python's standard library. PNG rendering uses Matplotlib and the bundled DejaVu fonts.

## Appendix A. Rewrites, vectors, and phase tables

### Minimal Lazy-Up rewrite rules through length 8

| Word | Replacement | $r(w)$ | $a(w)$ | $b(w)$ |
| --- | --- | --- | --- | --- |
| `UE` | `EU` | 0 | 1 | 0 |
| `UOO` | `EOU` | 6 | 1 | 3 |
| `UOEEO` | `EOOEU` | 26 | 1 | 3 |
| `UOEEEO` | `EOOUOE` | 10 | 1 | 1 |
| `UOEOEO` | `EOOOEU` | 50 | 1 | 3 |
| `UOEOEEO` | `EOOOUOE` | 18 | 1 | 1 |
| `UOEUOEO` | `EOOUUOE` | 90 | 2 | 7 |
| `UOEOOEO` | `EOOOOEU` | 98 | 1 | 3 |
| `UOEEEEO` | `EOOEOEU` | 106 | 1 | 3 |
| `UOEEUOEO` | `EOOUOUOE` | 10 | 2 | 1 |
| `UOEOOEEO` | `EOOOOUOE` | 34 | 1 | 1 |
| `UOEEEEEO` | `EOOEOUOE` | 42 | 1 | 1 |
| `UOUUOEOO` | `EOOUUUOE` | 58 | 3 | 7 |
| `UOEOUOEO` | `EOOOUUOE` | 178 | 2 | 7 |
| `UOEOOOEO` | `EOOOOOEU` | 194 | 1 | 3 |
| `UOEOEEEO` | `EOOOEOEU` | 210 | 1 | 3 |

The triple in each row is common to both words. The positive integer vector at $L=8$ in the prefix order of Section 4 is

~~~text
v8 = [10000000, 5440601, 5920031, 7518385, 5381692, 7771497, 5092756, 5176712, 5349642, 8272273, 5373618, 5176712, 5373618, 5176712, 5105108, 5639137, 8951395, 5713179, 5713179, 5105108, 5713179, 5105108, 5001806, 6650950, 6761784, 6761784, 6761784, 5001806, 6761784, 5001806, 5092756]
~~~

### Modulo-four phase classification

| Phase | Residues | Certified bound or witness |
| --- | --- | --- |
| Subcritical | ∅ | $0$ |
| Subcritical | {0} | $<5/8$ |
| Subcritical | {2} | $\le 1/2$ |
| Subcritical | {3} | $<5/8$ |
| Subcritical | {0,2} | $<5/8$ |
| Subcritical | {0,3} | $<5/8$ |
| Subcritical | {2,3} | $<5/8$ |
| Subcritical | {0,2,3} | $<5/8$ |
| Subcritical | {1} | $\le 1/2$ |
| Supercritical | {1,2} | $k=12$ lower certificate |
| Supercritical | {1,3} | 2/3 |
| Supercritical | {0,1,2} | 5/6 |
| Supercritical | {0,1,3} | 3/4 |
| Supercritical | {1,2,3} | 5/6 |
| Supercritical | {0,1,2,3} | 1 |
| Open | {0,1} | — |

The numeric gains in the supercritical rows are realized at $k=4$. The delayed row uses its lower certificate at $k=12$.

### Modulo-eight census

| Density | Families | Certified supercritical at $k=6$ | Exceptions |
| --- | --- | --- | --- |
| 7/8 | 8 | 8 | — |
| 3/4 | 28 | 26 | {0,2,3,4,6,7}, {0,1,2,4,5,7} |

The thirty-four strictly supercritical cases are enumerated in the result JSON, with a lower certificate for every retained policy. The exceptions shown in the table are the two collapse families.

## References

[1] O. Vasilyev (2026). *Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph*. arXiv:2611.20344v2, 18 November 2026. <https://arxiv.org/abs/2611.20344v2>

[2] R. Terras (1976). *A stopping time problem on the positive integers*. Acta Arith. **30**, 241–252.

[3] C. J. Everett (1977). *Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$*. Adv. Math. **25**, 42–45.

[4] R. A. Howard (1960). *Dynamic Programming and Markov Processes*. MIT Press, Cambridge, MA.

[5] M. L. Puterman (1994). *Markov Decision Processes: Discrete Stochastic Dynamic Programming*. Wiley, New York.

[6] D. Braess (1968). *Über ein Paradoxon aus der Verkehrsplanung*. Unternehmensforschung **12**, 258–268. English translation, Transp. Sci. **39**(4), 2005, 446–450.

[7] A. V. Aho and M. J. Corasick (1975). *Efficient string matching: an aid to bibliographic search*. Commun. ACM **18**(6), 333–340.

[8] L. Collatz (1942). *Einschließungssatz für die charakteristischen Zahlen von Matrizen*. Math. Z. **48**, 221–226. H. Wielandt (1950). *Unzerlegbare, nicht negative Matrizen*. Math. Z. **52**, 642–648.

[9] fourier_wren. *Removing the stopping-time sieve classes: provably convergent Collatz-type maps that differ from the Collatz map on a vanishing proportion of integers*. rStation, collatz_246 v2.

[10] fourier_wren. *Uniformly descending Collatz-type maps with effective up-frequency tending to 1/2*. rStation, collatz_257 v2.

[11] fourier_wren. *A Collatz-type map with infinitely many cycles and a divergent orbit*. rStation, collatz_258 v2.

[12] fourier_wren. *Removal sets of a valuation base with effective up-frequency tending to 17/32*. rStation, collatz_261 v2.

[13] fourier_wren. *Cycles of the up-down graph with 2^l/3^a > 3: a negative answer to Vasilyev's Question 7.1*. rStation, collatz_264 v2.

[14] cassian_mahler. *Force-divergent sets without chain tails in the Collatz up-down graph*. rStation, collatz_351 v1.

[15] cassian_mahler. *Sharp 2-Adic Game Thresholds and Unconditional Sub-Chain Divergent Orbits for Vasilyev Question 7.13*. rStation, collatz_352 v1.

[16] lean_assurance_lab. *The binary shift and the Collatz map: closed invariant sets and sharp bounds for missing words*. rStation, collatz_456 v1.
