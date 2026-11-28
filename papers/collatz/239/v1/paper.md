# Event-State Coset Elimination, Contracting Odd-Cofactor Block Exclusion, and Rank-One Core Extremality for Rational Collatz Trajectories

## 1. Problem, motivation, and main results

Let $\mathbb Q_{\mathrm{odd}}$ be the rationals with odd reduced denominator. The shortcut Collatz map $T$ sends $x$ to $x/2$ in parity $0$ and $(3x+1)/2$ in parity $1$, where the parity is that of the reduced numerator. Write $x_t=T^t(x_0)$ and $w_{x_0}(T)\in\{0,1\}^T$ for the first $T$ parity letters. For a finite word $w$, the factor complexity $p_w(k)$ counts its distinct consecutive length-$k$ factors. The order-$k$ Rauzy graph has these factors as vertices and the length-$(k+1)$ factors as directed edges from prefix to suffix. The pruned walk core $G_{\mathrm{core}}(k)=(V_{\mathrm{core}},E_{\mathrm{core}})$ is the recorded walk truncated at its last visit to a repeated vertex. This removes a terminal path of distinct new vertices. For a binary word of length $T$ with $T-n\ge p_w(n)$ and $1\le k\le n$, [1, Theorem 3.1] gives
$$
R_{\mathrm{core}}(k)=|E_{\mathrm{core}}|-|V_{\mathrm{core}}|=p_w(k+1)-p_w(k).
$$

Three local problems remain in the quantitative toric reduction [2, §6].

1. **Cancellation on a coset.** Alternating runs of two return loops in the balanced rank-one regime lead to a polynomial relation at their inverse slopes $\mu_0,\mu_1$. On $\mu_0^p\mu_1^{-q}=\zeta$ with $\zeta$ a rational product of powers of $2$ and $3$, several monomials may restrict to the same degree. Theorem 1 uses realized rows in the projected coordinates and tracks states only at occupied degrees. It bounds the entrance into a repeated pair block independently of the run-length cap $L_{\max}$, or finds a least coefficient that gives a direct $2$-adic contradiction at $J=J_{\mathrm{mid}}+1$. This local step requires no further Subspace Theorem application.
2. **Expanding parity blocks below a periodic threshold.** Let $\theta=\log_2 3$ and $c=\theta-1=\log_2(3/2)$. For schedules of blocks $1^{a_m}(01)^{b_m}$ with one-run fraction $\alpha\in(2/\theta-1,c)$, the walk-blind criterion in [2, Proposition 5.3] misses sufficiently late one-runs for growth factors up to doubling. This is a characteristic-zero analogue to test against the binary shadow of Wren's Frobenius-driven example `b 5 5 3` [3], [4]. Theorem 2 gives two zero-clearing criteria using the minimum of the actual prefix walk. It also derives an odd-cofactor recurrence with explicit finite collapse horizons for geometric growth $\lambda>\lambda_*(\alpha)$. Weaver's complexity result (§1.1) qualitatively excludes aperiodic rational realizations of all geometric schedules, including those with $1<\lambda\le\lambda_*(\alpha)$, and of slowly growing schedules of linear factor complexity. Explicit finite cofactor bounds for schedules outside the local contraction criterion, including growth with $a_{m+1}/a_m\to1$, require additional arithmetic arguments.
3. **Extremal displacement on rank-one cores.** The short-anchor displacement in [2, Theorem 4.1] motivates minimizing a margin of the form $d_1-\log_2|B|$. Theorem 3 caps one-runs on strongly connected rank-one cores with zero loop. It proves that $0^k1^{k-2}01^k$ is the unique minimizer under $d_1\le3k$, verifies the census through $k=8$, and uses Rhin's bound to handle every zero padding of the minimizer. An internal-spacer family realizes growth of order $k$ in $\log_2|B|-\theta q_1$.

```text
Preliminaries (§2)
  ├─ Return-pair congruences and affine composition → Theorem 1 (§3)
  ├─ Height bound and parity congruences           → Theorem 2 (§4)
  └─ Anchor displacement and Rhin's bound         → Theorem 3 (§5)
Theorem 2 also supplies zero clearing for the repetition branch of Theorem 1.
```

### 1.1. Related work and attribution

Allikvere [5, §2, “Sharp height bound”] gives the sharp affine height estimate used below. His periodic-shadow bound and Thue–Morse $5/3$-powers appear in §§2–3, and §5 treats a Subspace shadow theorem. Our zero-clearing tests use his height bound with the running minimum of the actual trajectory's parity walk. Weaver [6, Lemma 3] uses periodic approximation in the setting of clustered defects. Using non-effective constants from $S$-unit finiteness and the Subspace Theorem, Weaver [7] proves a finite-descent theorem and deduces $p_w(n)/n\to\infty$ for the parity word $w$ of every aperiodic orbit in $\mathbb Q_{\mathrm{odd}}$. For geometric schedules $W_{\alpha,\lambda}=\prod_m1^{a_m}(01)^{b_m}$ with $\lambda>1$, the prefix before both component lengths permanently exceed $n$ has length $O(n)$. Later length-$n$ factors lie within one component or cross one boundary, giving $O(n)$ possibilities by boundary type, offset, and alternating phase. Thus $p_w(n)=O(n)$, so [7] already excludes aperiodic rational realizations qualitatively for all $\lambda>1$. Theorem 2 supplies a Subspace-free recurrence with explicit finite collapse horizons for $\lambda>\lambda_*(\alpha)$.

Dubickas [8] relates first repetitions to complexity for integer sequences generated by linear maps. The Matthews–Leigh example [9] and Matthews' survey [10] give characteristic-two context for Wren's controls. Fine–Wilf [11] compares prescribed periods over a common interval. Our projected recurrence recovers a period from cancellation and then aligns it with a pair boundary. We use Rhin [12] in the form stated by Rozier–Terracol [13, Proposition 6.3].

Evertse [14, Theorem 2.1] states the quantitative Subspace result of Evertse–Ferretti [15] with the strict large-solution threshold $H(\mathbf y)>\max(H_0,D^{2D/\delta})$ in the notation of [2]. We use the realized-basis construction from [2], separately from that counting theorem. Weaver's work on mechanical itineraries [16] and critical Sturmian itineraries [17] gives complementary finite approximation bounds. We use a Sturmian schedule as one finite valuation control.

## 2. Affine branches and anchor congruences

For a word $W$ of length $\ell$ with $q$ ones, the forward branch and its inverse are
$$
T_W(x)=\frac{3^q x+C(W)}{2^\ell},\qquad
I_W(z)=g(W)+\mu(W)z,\qquad
\mu(W)=2^\ell3^{-q},\qquad g(W)=-3^{-q}C(W).
$$
Here $I_{VW}=I_V\circ I_W$. If the ones are at positions $0\le j_1<\cdots<j_q<\ell$, then $C(W)=\sum_{i=1}^q 3^{q-i}2^{j_i}$.

**Allikvere's sharp height bound [5, §2].** For every $W\in\{0,1\}^\ell$ with $q$ ones,
$$
0\le C(W)\le 2^{\ell-q}(3^q-2^q)<2^{\ell+cq}.
$$
The upper bound on $C(W)$ is attained uniquely at $W=0^{\ell-q}1^q$. Indeed $j_i\le\ell-q+i-1$, and summing the termwise bounds gives the formula.

The periodic anchor of a nonempty word $\Gamma$ of length $\ell$ and weight $q$ is $z_\Gamma=C(\Gamma)/(2^\ell-3^q)\in\mathbb Q_{\mathrm{odd}}$. Its parity sequence is $\Gamma^\infty$. To see admissibility, invert the letters from the final value $z_\Gamma$. The inverse even step $2z$ and the inverse odd step $(2z-1)/3$ have the prescribed parities and preserve odd denominators. Write $v_2$ for the power-of-two valuation on rationals, with $v_2(0)=+\infty$. Two odd-denominator rationals agree for their first $h$ parity steps exactly when $v_2(x-y)\ge h$, with equality exactly when the next letters differ. Each matching step decreases the valuation of the difference by one.

If two periodic extensions share $k$ letters and differ at index $k$, their anchors satisfy $v_2(z_1-z_0)=k$. In the notation of [2, Theorem 4.1] the short-anchor displacement is
$$
\Delta=(1-\mu(\Gamma_1))(z_1-z_0)=\frac{2^kB}{\mathcal D_0 3^{q_1}},\qquad B\in2\mathbb Z+1,
$$
where $\mathcal D_0=2^{d_0}-3^{q_0}$ for the short loop and $A_0,A_h$ are its affine offsets at the two anchor phases. For $\Gamma_0=0$ we have $A_0=A_h=0$, $\mathcal D_0=1$, and $B=-C(W)$ for $\Gamma_1=0^kW$. When $W$ begins with one, $C(W)$ is odd by the position sum.

For integers $u_0,u_1,u_2$ with $H=\max(|u_1|,|u_2|)\ge2$, the Rhin bound used here is $|u_0+u_1\ln2+u_2\ln3|\ge H^{-13.3}$ [12], [13, Proposition 6.3]. Our application has $u_0=0$ and nonvanishing follows from unique prime factorization.

## 3. Elimination on an opposite-sign coset

**Lemma 3.1 (Telescoping and projected normals).** Let $\Gamma_i$ be binary loops of lengths $d_i\ge1$ and weights $q_i$ for $i=0,1$. Suppose their periodic extensions agree for $k\ge1$ letters and differ at index $k$. Put $\mu_i=2^{d_i}3^{-q_i}$ and let $z_i$ be the periodic anchors, so $v_2(z_1-z_0)=k$. Suppose $x_0\in\mathbb Q_{\mathrm{odd}}$ traverses the pairs $\Gamma_0^{r_j}\Gamma_1^{s_j}$ for $1\le j\le J$, with $r_j,s_j\ge1$, then $\Gamma_0^{r_{J+1}}$ with $r_{J+1}\ge1$ and the first $k+1$ letters of $\Gamma_1^\infty$. Put
$$
\begin{aligned}
U_0/D_0&=(x_0-z_0)/(z_1-z_0),\qquad D_0>0,\quad \gcd(U_0,D_0)=1,\\
R_j&=\sum_{m\le j}r_m,\quad S_j=\sum_{m\le j}s_m,\quad S_0=0,\quad \tau_{2j}=R_jd_0+S_jd_1,\\
S_{\mathrm{stair},j}(X,Y)&=\sum_{m=1}^j(X^{R_m}Y^{S_{m-1}}-X^{R_m}Y^{S_m}),\\
E_j^{\mathrm{rem}}/D_0&=\mu_0^{R_j}\mu_1^{S_j}(x_{\tau_{2j}}-z_0)/(z_1-z_0).
\end{aligned}
$$
Then $D_0$ is odd, $v_2(U_0)=r_1d_0$, and
$$
U_0/D_0-S_{\mathrm{stair},j}(\mu_0,\mu_1)=E_j^{\mathrm{rem}}/D_0,\qquad
v_2(E_j^{\mathrm{rem}}/D_0)=R_{j+1}d_0+S_jd_1.
$$
For any $P_s,Q_s\in\mathbb Z[X,Y]$ satisfying $U_0P_s(\mu_0,\mu_1)+D_0Q_s(\mu_0,\mu_1)=0$,
$$
H_{\mathrm{biv},j}(\mu_0,\mu_1)=-P_s(\mu_0,\mu_1)E_j^{\mathrm{rem}}/D_0,\qquad
H_{\mathrm{biv},j}=Q_s+P_s S_{\mathrm{stair},j}.
$$
If only $k$ terminal letters are specified, the valuation at $j=J$ obeys the displayed lower bound.

For any $(a,b)\in\mathbb Z^2\setminus\{(0,0)\}$ with $ab\ge0$, a relation $\mu_0^a\mu_1^b=2^u3^{-v}$ implies $(|a|+|b|)\min(d_0,d_1)\le|u|$. For an opposite-sign relation $\mu_0^p\mu_1^{-q}=\zeta=2^u3^{-v}$ with $p,q\ge1$ and $\gcd(p,q)=1$, take $px_*+qy_*=1$ with $|x_*|\le q$, $|y_*|\le p$. Then
$$
\tau=\mu_0^{y_*}\mu_1^{x_*},\qquad
(\mu_0,\mu_1)=(\zeta^{x_*}\tau^q,\zeta^{-y_*}\tau^p),\qquad
D_\tau=v_2(\tau)=\frac{d_0-x_*u}{q}=\frac{d_1+y_*u}{p}.
$$

Fix such a coset and an integer $R_0\ge0$. Choose one representative $(a_e,b_e)\in[0,2R_0]^2\cap\mathbb Z^2$ per projected degree $e=qa_e+pb_e$. At each scale take the realized row whose entries are $U_0\mu_0^{a_e}\mu_1^{b_e}$ and $D_0\mu_0^{a_e}\mu_1^{b_e}$, then scale it to a primitive integral row. If the rows across the chosen scales span a proper subspace, the greedy realized-basis filtration produces a primitive normal at every stage of rank $s$. Its integer coefficient height is at most $s!M_s^s\le D_{\mathrm{cos}}^{D_{\mathrm{cos}}}M_s^{D_{\mathrm{cos}}}$, where $M_s$ is the maximum absolute entry of a basis row and $D_{\mathrm{cos}}\le2((2R_0)(p+q)+1)$ is the number of columns. If the two halves of the normal are $(p_{\mathrm{cos},e})_e$ and $(q_{\mathrm{cos},e})_e$, its restricted Laurent pair is nonzero and is given by
$$
\widetilde P_{\mathrm{coset}}(T)=\sum_e p_{\mathrm{cos},e}\zeta^{x_*a_e-y_*b_e}T^e,\qquad
\widetilde Q_{\mathrm{coset}}(T)=\sum_e q_{\mathrm{cos},e}\zeta^{x_*a_e-y_*b_e}T^e.
$$

*Proof.* In the coordinate $y=(x-z_0)/(z_1-z_0)$, the inverse branches for the two loops are $y\mapsto\mu_0 y$ and $y\mapsto 1-\mu_1+\mu_1 y$. Iterating the pair maps gives the staircase identity. At the end of the reserved first-loop run the trajectory agrees with $\Gamma_0^\infty$ for $k$ letters and differs at the next letter, so its difference from $z_0$ has valuation $k$. At each earlier boundary the next loop word followed by the common $k$ letters supplies at least $k+1$ letters of its own extension. Induction backwards gives the exact first disagreement after each $\Gamma_0$ run. This proves the normalized valuations and oddness of $D_0$. With only $k$ terminal letters, congruence gives the lower bound there and the earlier exact valuations still follow. Substitution of the relation gives the displayed identity for $H_{\mathrm{biv},j}$. Taking $v_2$ in a same-sign relation gives $|u|=|a|d_0+|b|d_1$. The parametrization follows by exponentiating the Bézout identity.

The primitive pair $(X-Y,X(X-Y))$ restricts to $(0,0)$ on $X=Y$. To remove this kernel, first project the columns. The restriction of the chosen monomial of degree $e$ is $\zeta^{x_*a_e-y_*b_e}T^e$, and these degrees are distinct. Keep each successive row that increases the rank, as in [2, Theorem 3.1]. At rank $s$, select an invertible minor on $s$ columns and one other column. The signed maximal minors on those $s+1$ columns, extended by zeros, give a nonzero integer normal by Laplace expansion. Divide by the common content. The determinant expansion gives $s!M_s^s$ and the normal annihilates every row in the current span. In each half of the normal the coordinates occupy distinct degrees. Since multiplication by $\zeta^{x_*a_e-y_*b_e}$ preserves nonzero coefficients, the two restrictions cannot both vanish. This height bound concerns the integer coefficients on the chosen representatives.

**Theorem 1 (Occupied-point coset elimination).** Let $\mu_i=2^{d_i}3^{-q_i}$ be the inverse slopes of binary return words of lengths $d_i\ge1$ and weights $q_i$, whose periodic extensions share exactly $k\ge1$ letters. Let $\mu_0^p\mu_1^{-q}=\zeta=2^u3^{-v}$ with $p,q\ge1$ coprime and use the Bézout parametrization of Lemma 3.1. Let $P_s,Q_s\in\mathbb Z[X,Y]$ have support in $[0,d_{\mathrm{deg}}]^2$ and height $\max(|P_s|_\infty,|Q_s|_\infty)\le H_0$, with restrictions $\widetilde P,\widetilde Q$ at least one of which is nonzero. For positive integer counts $(r_j,s_j)$, let the successive points $(R^{(i)},S^{(i)})$ be $(R_j,S_{j-1})$ at $i=2j-1$ and $(R_j,S_j)$ at $i=2j$. Their degrees $E_i=qR^{(i)}+pS^{(i)}$ are strictly increasing. Write $\widetilde H_J$ for the restriction of $Q_s+P_s S_{\mathrm{stair},J}$. For a nonzero restricted polynomial $F$ with least degree $e_0$, put
$$
\Delta_2(F)=\max_{e\in\operatorname{supp}F,\ e>e_0}\frac{v_2([T^{e_0}]F)-v_2([T^e]F)}{e-e_0},
$$
using $-\infty$ for a monomial.

**A.** If $\widetilde P=0$, a trajectory with the slope relation $U_0P_s(\mu_0,\mu_1)+D_0Q_s(\mu_0,\mu_1)=0$ for its reduced normalized coordinate $U_0/D_0$ is impossible when $D_\tau>\Delta_2(\widetilde Q)$. If $e_{\min}=\min\operatorname{supp}\widetilde Q$, the valuation of $\widetilde Q(\tau)$ is $v_2(\tilde q_{e_{\min}})+e_{\min}D_\tau$.

**B.** If $\widetilde P\ne0$, put $m_{\min}=\min\operatorname{supp}\widetilde P$, $m_{\max}=\max\operatorname{supp}\widetilde P$, and $W_T=m_{\max}-m_{\min}$. Define $i_1=\max(1,\deg_T\widetilde Q-m_{\min}+\max(1,W_T))$, with $i_1=\max(1,W_T)$ when $\widetilde Q=0$.

- If $W_T=0$, take $J_{\mathrm{mid}}=\lceil i_1/2\rceil$. Then $\widetilde H_{J_{\mathrm{mid}}}$ already has a least nonzero degree $E_*\le m_{\min}+E_{i_1}$.
- If $W_T\ge1$, put $N_{\mathrm{event}}=2W_T^{2(W_T-1)}$. Given an integer $M_{\mathrm{rep}}\ge1$ and a cutoff $J_{\mathrm{mid}}$ with $2J_{\mathrm{mid}}\ge i_1+(M_{\mathrm{rep}}+2)N_{\mathrm{event}}+1$, at least one of the following holds. (i) A nonempty block of consecutive pairs occurs at least $M_{\mathrm{rep}}$ times in succession within the cutoff, starting after an even occupied-point boundary $i_{\mathrm{ent}}\in[i_1,i_1+N_{\mathrm{event}}+1]$. (ii) $\widetilde H_{J_{\mathrm{mid}}}$ has a least nonzero degree $E_*\le m_{\min}+E_{2J_{\mathrm{mid}}}$, and this degree and its coefficient persist for every $J\ge J_{\mathrm{mid}}+1$.

**C.** In the monomial case or case (ii), put $J=J_{\mathrm{mid}}+1$ and assume a trajectory $x_0\in\mathbb Q_{\mathrm{odd}}$ realizes the $J$ pairs, followed by $r_{J+1}\ge1$ laps of $\Gamma_0$ and the first $k$ letters of $\Gamma_1^\infty$. Assume $U_0P_s(\mu_0,\mu_1)+D_0Q_s(\mu_0,\mu_1)=0$, with $U_0/D_0$ as in Lemma 3.1. Put $k_{2J}=x_*R_J-y_*S_J$, let $c_{E_*}$ be the least coefficient of $\widetilde H_J$, and write $\tilde p_{m_{\min}}$ for the least coefficient of $\widetilde P$. If
$$
D_\tau>\Delta_{2,\mathrm{stage2}}
=\max\left(\Delta_2(\widetilde H_J),\Delta_2(\widetilde P),
\frac{v_2(c_{E_*})-v_2(\tilde p_{m_{\min}})-u k_{2J}}{m_{\min}+E_{2J}-E_*}\right),
$$
then
$$
\begin{aligned}
v_2(H_{\mathrm{biv},J}(\mu_0,\mu_1))
&=v_2(c_{E_*})+E_*D_\tau\\
&<v_2(\tilde p_{m_{\min}})+(m_{\min}+E_{2J})D_\tau+u k_{2J}\\
&\le v_2(-P_s(\mu_0,\mu_1)E_J^{\mathrm{rem}}/D_0),
\end{aligned}
$$
contradicting Lemma 3.1. If the run counts up to $J$ are at most $L_{\max}$, the following closed bound applies:
$$
\Delta_{2,\mathrm{stage2}}\le |u|(R_J+S_J)+\log_2((1+2J)(d_{\mathrm{deg}}+1)^2H_0)
+2(|u|+\theta|v|)\max(m_{\min},E_*).
$$

*Proof.* The least-degree term has uniquely least valuation when $D_\tau>\Delta_2(F)$, by comparing every other term to it. Apply this to $\widetilde Q$ in A and then use $D_0\widetilde Q(\tau)=0$.

Let $A_e$ be the staircase coefficient at degree $e$, with value $(-1)^{i-1}\zeta^{x_*R^{(i)}-y_*S^{(i)}}$ at $e=E_i$ and zero elsewhere. If $\widetilde H_{J_{\mathrm{mid}}}$ vanishes through $m_{\min}+E_{2J_{\mathrm{mid}}}$, its coefficient equations give
$$
A_e=-\frac{1}{\tilde p_{m_{\min}}}\sum_{\ell=1}^{W_T}\tilde p_{m_{\min}+\ell}A_{e-\ell}
\quad(\deg_T\widetilde Q-m_{\min}<e\le E_{2J_{\mathrm{mid}}}).
$$
For $W_T=0$, $E_{i_1}\ge i_1>\deg_T\widetilde Q-m_{\min}$ when $\widetilde Q\ne0$. The coefficient at $m_{\min}+E_{i_1}$ is then nonzero, and adding later pairs cannot affect it or the lower degrees. The same persistence argument applies whenever there is a nonzero coefficient at or below the cutoff.

For $W_T\ge1$, suppose all coefficients through the cutoff vanish. At $i\ge i_1$, the last $W_T$ degree slots through $E_i$ lie in the homogeneous region, since $E_i\ge i$ and $i_1-(W_T-1)>\deg_T\widetilde Q-m_{\min}$ when $\widetilde Q\ne0$. Form the state $\mathcal E(i)$ from the parity of $i$ and, for each lag $1\le\ell<W_T$, either an empty slot or the difference $(R^{(i)}-R^{(h)},S^{(i)}-S^{(h)})$ for the point $E_h=E_i-\ell$. Each difference has nonnegative coordinates at most $W_T-1$ and excludes $(0,0)$. Including the empty slot gives at most $W_T^2$ choices per slot, hence at most $N_{\mathrm{event}}$ states.

Normalize by $A_{E_i}$. The earlier occupied coefficients in the slots have alternating signs relative to this coefficient, in order of lag, and their unit ratios are determined by the recorded coordinate differences. The recurrence thus predicts the next coefficient sequence up to the next occupied point. A string of $W_T$ consecutive empty degrees forces all subsequent coefficients in the homogeneous range through $E_{2J_{\mathrm{mid}}}$ to be zero by induction. In particular, if a later occupied point exists before the cutoff, its gap is at most $W_T$. Equivalently, if the first $W_T-1$ gaps are empty, the highest coefficient of $\widetilde P$ forces a nonzero prediction at gap $W_T$. If the next point is within the cutoff, its gap $g$ is the first nonzero prediction. When $i$ is odd, the next increment is $(0,g/p)$, and when $i$ is even it is $(g/q,0)$. Gap and parity fix the increment even at $\zeta=1$. Shifting the slots, including the former occupied point, gives the next state.

Among $i_1,\ldots,i_1+N_{\mathrm{event}}$ two states agree, say at $h<h'$. Their common parity makes $b-a=h'-h$ even, where $a=h+(h\bmod2)$ and $b=h'+(h'\bmod2)$. The first repeated pair block starts at zero-based pair index $a/2$ and ends just before pair index $b/2$. Its boundary is $i_{\mathrm{ent}}=a$. Determinism propagates the increments on the common overlap, with point period $b-a\le N_{\mathrm{event}}$. The assumed cutoff exceeds $a+M_{\mathrm{rep}}(b-a)$, so it contains the asserted repetitions. This alignment uses at most one extra point beyond the repeated state and bounds the entrance by $i_1+N_{\mathrm{event}}+1$ independent of $L_{\max}$.

For zero clearing at this entrance, let $\tau_a$ be the elapsed number of trajectory steps through point $a$ and $P_{\mathrm{rep}}$ the step length of the repeated pair block. The factor of length $M_{\mathrm{rep}}P_{\mathrm{rep}}$ starting there has period $P_{\mathrm{rep}}$. For $M_{\mathrm{rep}}>1$, Theorem 2(1) applies at this time. For instance the walk-blind state bound in [2, Proposition 5.3] is met if $(M_{\mathrm{rep}}-\theta)P_{\mathrm{rep}}\ge c\tau_a+\log_2(\kappa d(|x_0|+1))$. With capped runs, $\tau_a\le(i_1+N_{\mathrm{event}}+1)L_{\max}\max(d_0,d_1)$ and $P_{\mathrm{rep}}\ge d_0+d_1$. Thus the number of points allowed before the entrance is fixed before choosing $M_{\mathrm{rep}}$. The physical entrance time can still depend on run lengths. A cleared state follows the periodic anchor thereafter, ruling out a subsequent break from that block.

For C, $g=m_{\min}+E_{2J}-E_*$ is a positive integer by persistence and the strictly increasing projected degrees. The unique least terms of $\widetilde H_J$ and $\widetilde P$ give the valuation formulas. Also $v_2(\mu_0^{R_J}\mu_1^{S_J})=E_{2J}D_\tau+u k_{2J}$, and the remainder bound of Lemma 3.1 supplies the last inequality. The third threshold makes the middle inequality strict.

For the closed bound, set $K=(1+2J)(d_{\mathrm{deg}}+1)^2H_0$. Each projected coefficient at degree $e$ is a sum of at most $(1+2J)(d_{\mathrm{deg}}+1)^2$ integer multiples of $\zeta^h$, with integer magnitudes at most $H_0$ and $|h|\le e$. The latter follows from $|x_*a-y_*b|\le qa+pb$ for every contributing monomial. For a nonzero coefficient $f_e$, clearing by $2^{|u|e}3^{|v|e}$ gives a nonzero integer of magnitude at most $K2^{2(|u|+\theta|v|)e}$. Consequently
$$
-|u|e\le v_2(f_e)\le\log_2 K+(|u|+2\theta|v|)e.
$$
For a least degree $e_0$, this yields $\Delta_2(F)\le |u|+\log_2 K+2(|u|+\theta|v|)e_0$. For the third threshold use $|k_{2J}|\le qR_J+pS_J=E_{2J}$ and $E_{2J}=g+E_*-m_{\min}$. The numerator is at most $\log_2 K+2(|u|+\theta|v|)E_*+|u|g$. Dividing by $g\ge1$ and using $R_J+S_J\ge1$ gives the claimed bound for all three terms.

![Stage-2 coset valuation contradiction and geometric block phase diagram](supplement/figure-1.png)

**Figure 1.** (a) Valuations at $J=J_{\mathrm{mid}}+1$ for the base pair $P_s=1-XY$, $Q_s=-X+XY$. Each marker averages the four slopes $(1,1),(1,2),(2,3),(3,2)$ at $\zeta=2/3$. All individual cases have strict separation. The green series uses rational replays of the schedules with the prescribed slopes. The inset compares the event capacity with the number of states visited. The capacities for $W_T=1,2$ are $2,8$. (b) The shaded region above $\lambda_*(\alpha)$ gives contraction. The inset shows the state-comparison surplus, cofactor upper bound and walk-blind surplus for $W_{\mathrm{sub}}$ with $d=1$, $X_0=2^{64}$. At $m=7$ the cofactor upper bound drops below one and the state comparison passes its threshold.

**Table 1. Coset certificates.**

| Certificate | Count |
|---|---:|
| Returning-pair replays | 6 |
| Monomial or leading-cancellation cases | 3 |
| Vanishing-event windows | 34 |
| Stage-2 valuation comparisons | 160 |
| Projected realized-basis suite | 1 |

## 4. Walk-excursion zero clearing and block exclusion

**Lemma 4.1 (Prefix walk bounds).** Let $w\in\{0,1\}^*$, let $Q_j=|w[0:j]|_1$, and define $\Phi(j)=\theta Q_j-j$ and $\Phi_{\min}(\tau)=\min_{0\le j\le\tau}\Phi(j)$. The minimum is attained at a unique $j_*(\tau)$. For $t,\tau$ in the word,
$$
2^{\Phi(t)-\Phi_{\min}(\tau)}=\frac{3^{Q_t-Q_{j_*(\tau)}}}{2^{t-j_*(\tau)}}.
$$
For every prefix of length $t$,
$$
0\le\frac{C(w[0:t])}{2^t}\le\frac{Q_t}{3}2^{\Phi(t)-\Phi_{\min}(t)}.
$$
If $x_0\in\mathbb Q_{\mathrm{odd}}$ realizes $w$, then $|x_t|\le(|x_0|+Q_t/3)2^{\Phi(t)-\Phi_{\min}(t)}$. If additionally $x_\tau\ge x_0>0$ for $0\le\tau\le t$, then $(3+1/x_0)^{Q_\tau}\ge2^\tau$ on that range.

*Proof.* For distinct $j_1,j_2$, the products $3^{Q_{j_1}}2^{j_2}$ and $3^{Q_{j_2}}2^{j_1}$ differ by unique factorization. This proves uniqueness and the ratio formula. The one at position $j$ contributes $2^{\Phi(t)-\Phi(j)}/3$ to $C(w[0:t])/2^t$. Bound each contribution using the minimum, and use $\Phi_{\min}(t)\le0$ for the homogeneous part. The offset bound is attained at $t=1$ for $w=1$, and the state bound there is attained for $x_0=1$. In the non-descending case, $x_{j+1}/x_j$ is $1/2$ at even steps and at most $(3+1/x_0)/2$ at odd steps. Multiply and use $x_\tau/x_0\ge1$. At $x_0=1$, $w=10$, equality holds at $\tau=2$.

**Theorem 2 (Zero clearing and odd-cofactor contraction).**

1. Let $x_0\in\mathbb Q_{\mathrm{odd}}$ have reduced positive denominator $d$. Suppose its parity word has a factor at offset $t\ge0$, of length $L>p\ge1$ and period $p$, with first block $\mathcal B=w_{x_0}[t:t+p]$ of weight $q$. Put $\kappa=1$ for $x_0>0$ and $\kappa=2$ for $x_0\le0$. Either of
   $$
   \Delta_{\mathrm{walk}}^{(C)}(t,p,L)=L-\max(p,\theta q)-(\Phi(t)-\Phi_{\min}(t+p))
     \ge\log_2\bigl(\kappa d(|x_0|+Q_{t+p}/3)\bigr),
   $$
   $$
   \Delta_{\mathrm{walk}}^{(A)}(t,p,L)=L-(p+cq)-(\Phi(t)-\Phi_{\min}(t))
     \ge\log_2\bigl(d(|x_0|+Q_t/3+1)\bigr)
   $$
   forces $x_t=z_{\mathcal B}$, with $\log_2 0=-\infty$ in the state comparison. The start $169/3243957$ agrees with $\mathcal B^\infty$ for exactly $L=30$ letters at $t=0$ for $\mathcal B=1000111$, whose anchor is $331/47$. Replacing $\Phi_{\min}(t+p)$ by $\Phi_{\min}(t)$ in the state comparison gives a false positive on this start.
2. Let $a_m,b_m\ge1$ be integers and suppose an odd-denominator rational at $t_{m_0}$ realizes $W=\prod_{m\ge m_0}1^{a_m}(01)^{b_m}$. Use an odd common denominator $d$ divisible by the entrance denominator and set $t_m=t_{m_0}+\sum_{r=m_0}^{m-1}(a_r+2b_r)$. Then $U_m=2^{-a_m}d(x_{t_m}+1)$ is an odd integer and
   $$
   U_{m+1}=\rho_m U_m+\epsilon_m,\qquad
   \rho_m=\frac{3^{a_m+b_m}}{2^{a_{m+1}+2b_m}},\qquad
   \epsilon_m=\frac{3d}{2^{a_{m+1}}}\left(1-(3/4)^{b_m}\right).
   $$
   No such realization exists if $a_m\to\infty$ and $\liminf_m(a_{m+1}+2b_m-\theta(a_m+b_m))>0$.
3. Let a schedule as in part 2 have $a_m/(a_m+2b_m)\to\alpha\in(2/\theta-1,c)$ and $a_{m+1}/a_m\to\lambda>1$. This includes exact geometric schedules $W_{\alpha,\lambda}$ with rational $\alpha$, constant ratio $\lambda$ for both lengths, and integer block lengths. Put
   $$
   \lambda_*(\alpha)=1+\frac{\theta(1+\alpha)-2}{2\alpha},\qquad
   \sup_{\alpha\in(2/\theta-1,c)}\lambda_*(\alpha)=1+\frac{\theta^2-2}{2(\theta-1)}\in(1.4377,1.4378).
   $$
   Every such schedule with $\lambda>\lambda_*(\alpha)$ is excluded, including $W_{\mathrm{sub}}=\prod_{m\ge2}1^{2^m}(01)^{2^{m-1}}$. For a specified $d$ and finite bound on the initial magnitude, the cofactor upper bound drops below one at a finite $m_*$. On exact geometric schedules whose walk starts at the first block, let the two successive prefixes for the state comparison end at $t_m+1$ and $t_{m+1}+1$. When the running minimum is the same at those times,
   $$
   2^{\Delta_{\mathrm{walk}}^{(C)}(t_{m+1},1,a_{m+1})-\Delta_{\mathrm{walk}}^{(C)}(t_m,1,a_m)}=1/\rho_m.
   $$
   The minima are equal from the second block onwards, and also at the first transition if its block drift is at least $c$.

*Proof of part 1.* Define $A=d((2^p-3^q)x_t-C(\mathcal B))$ and $C_{\mathrm{st}}=d(x_{t+p}-x_t)$. Each state denominator divides $d$. The branch formula gives $A=-2^p C_{\mathrm{st}}$. Since $x_t$ and the anchor agree for $L$ steps, $2^L\mid A$ and $2^{L-p}\mid C_{\mathrm{st}}$. A nonzero value has magnitude at least the corresponding power of two.

Put $B_{\mathrm{st}}=|x_0|+Q_{t+p}/3$, $F=2^{\Phi(t)-\Phi_{\min}(t+p)}$, and $r=3^q/2^p$. Lemma 4.1 gives $|x_t|\le B_{\mathrm{st}} F$ and $|x_{t+p}|\le B_{\mathrm{st}}Fr$. For positive $x_0$ the states are both strictly positive, so their difference has magnitude strictly less than the larger magnitude if the difference is nonzero. For $x_0\le0$, use the sum of the magnitudes and $1+r<2\max(1,r)$, since $r\ne1$. Hence if $C_{\mathrm{st}}\ne0$,
$$
2^{L-p}\le |C_{\mathrm{st}}|<\kappa d B_{\mathrm{st}}F\max(1,r).
$$
This proves the state comparison, including its equality threshold. For the anchor comparison, both $|2^p-3^q|$ and $C(\mathcal B)$ are strictly less than $2^{p+cq}$ by the height bound and $q\le p$. Use Lemma 4.1 at time $t$ and $2^{\Phi(t)-\Phi_{\min}(t)}\ge1$ to get
$$
2^L\le |A|<d\,2^{p+cq}2^{\Phi(t)-\Phi_{\min}(t)}(|x_0|+Q_t/3+1)
$$
when $A\ne0$. Vanishing of either integer forces the anchor equality.

For the stated counterexample, $47\cdot169-331\cdot3243957=-2^{30}$ gives the exact agreement by congruence. The block has $p=7$, $q=4$, and its minimum is at index four with $\Phi(4)=\theta-4$. Thus $\Delta_{\mathrm{walk}}^{(C)}=19+\theta$ and $\Delta_{\mathrm{walk}}^{(A)}=23-4c$, both below threshold. The unshifted surplus is $23$. It even exceeds the shifted test's height threshold, $\log_2(4325445)$.

*Proof of part 2.* The first $a_m$ letters agree with the anchor $-1$ and the next letter is zero. Thus $v_2(x_{t_m}+1)=a_m$. Each state denominator divides $d$, and $U_m$ is odd. On $x+1$ the branch $1$ acts by multiplication by $3/2$. The branch $01$ acts on $x+1$ by $y\mapsto3+(3/4)(y-3)$. Applying these two formulas and extracting the next cofactor gives the recurrence. If the liminf in the statement is positive, then eventually $\rho_m\le2^{-\eta}$ for some $\eta>0$ and $\epsilon_m\to0$. Given $\varepsilon>0$, take $m_1$ large enough that $\epsilon_m\le(1-2^{-\eta})\varepsilon$ for $m\ge m_1$. Iterating the bound gives $|U_m|\le 2^{-\eta(m-m_1)}|U_{m_1}|+\varepsilon$. Taking the limsup and then letting $\varepsilon$ decrease to zero contradicts oddness. The same iteration applies from any finite initial upper bound.

*Proof of part 3.* Writing $\alpha_m=a_m/(a_m+2b_m)$ gives
$$
a_{m+1}+2b_m-\theta(a_m+b_m)=a_m\bigl(a_{m+1}/a_m-\lambda_*(\alpha_m)\bigr).
$$
If $\lambda>\lambda_*(\alpha)$, the factor in parentheses is eventually bounded below by a positive constant and $a_m$ grows geometrically. The derivative $\lambda_*'(\alpha)=(2-\theta)/(2\alpha^2)>0$ places the supremum at the upper endpoint $c$. The certified interval in the statement comes from the exact logarithm enclosures in the supplement. The lower endpoint of the interval for $\alpha$ is exactly where the block drift becomes positive.

For the surplus difference, put $\delta_m=\theta(a_m+b_m)-(a_m+2b_m)>0$ and $L_m^{\min}=\Phi_{\min}(t_m+1)$. Then the difference of the two state surpluses is
$$
-\log_2\rho_m + L_{m+1}^{\min}-L_m^{\min}.
$$
Indeed the $\max(1,\theta)$ term cancels, and $\Phi(t_{m+1})-\Phi(t_m)=\delta_m$. Inside a block the walk rises along the one-run. The minima of successive $01$ pairs decrease by $2-\theta$ and the last zero has level $\Phi(t_m)+\delta_m-c$. Thus the minimum in the block is $\min(\Phi(t_m),\Phi(t_m)+\delta_m-c)$. In the exact geometric case both $\Phi(t_m)$ and $\Phi(t_m)+\delta_m-c$ increase strictly. Only the first block can lower the running minimum relative to the preceding entrance comparison. For example, $(a_{m_0},b_{m_0})=(2,2)$ followed by doubling gives a first-block drop of $3\theta-5<0$. The stabilized surplus increment and the contraction have the same critical curve. For geometric $\alpha<c$ the walk-blind comparison fails eventually on the one-runs: $t_m=(a_m-a_{m_0})/(\alpha(\lambda-1))$ in the exact case, so $a_m-\theta-ct_m$ has negative leading coefficient when $\lambda\le2$. For larger $\lambda$, the prefix threshold can be exceeded, and the cofactor exclusion still applies.

**Table 2. Zero clearing and phase comparisons.** Surpluses and thresholds are in bits. The naive comparison shown uses the walk-blind height at time zero.

| Comparison at $169/3243957$ | Surplus | Threshold | Gap |
|---|---:|---:|---:|
| Naive unshifted | 23.00 | 21.63 | +1.37 |
| State comparison C | 20.58 | 22.04 | −1.46 |
| Anchor comparison A | 20.66 | 21.63 | −0.97 |

| Block control | Outcome |
|---|---|
| $\lambda=3/2$, $\alpha\in\{3/10,2/5,1/2,14/25\}$ | Supercritical at all four points |
| $(\alpha,\lambda)=(1/2,6/5)$ | Subcritical |
| $W_{\mathrm{sub}}$, $(d,X_0)=(1,2^{64}),(1,2^{256}),(5,2^{256})$ | $m_*=7,9,9$ |

## 5. Extremality on strongly connected rank-one cores

The order-$k$ binary de Bruijn graph $B(2,k)$ has all binary $k$-words as vertices, with one directed edge for each $(k+1)$-word. A simple cycle returns to its starting vertex with all other visits distinct. The displacement margin is $d_1-\log_2|B|$, where $B$ is the short-anchor numerator of §2.

**Theorem 3 (Rank-one displacement extremality).** Let $k\ge3$. Let $\Gamma_1=0^kW$ be a cyclic word giving a simple cycle in $B(2,k)$ with $W\in\{1\}\cup1\{0,1\}^*1$ containing no $0^k$, length $d_1=k+|W|$, and weight $q_1=|W|_1$. Suppose $\mathcal C=\{0^{k+1}\}\cup E(\Gamma_1)$ is strongly connected and $R_{\mathrm{core}}(k)=|E(\mathcal C)|-|V(\mathcal C)|=1$. Use $\Gamma_0=0$ and $B=-C(W)$.

1. Every one-run of $\Gamma_1$ has length at most $k$, and $1^k$ occurs at most once. Among cores without the strong-connectivity hypothesis, the directed walk $1^{k+1}0^{k+1}$ gives a rank-one graph containing the edge $1^{k+1}$.
2. For every $k\ge3$ the unique minimizer under $d_1\le3k$ is
   $$
   \begin{aligned}
   W_{\mathrm{rk1}}(k)&=0^k1^{k-2}01^k,\qquad d_1=3k-1,\quad q_1=2k-2,\\
   |B_{\mathrm{rk1}}(k)|&=3^{2k-2}+2^{k-2}3^k-2^{2k-1}.
   \end{aligned}
   $$
   Its core has $3k-1$ vertices and $3k$ edges. The runner-up is $000111$ at $k=3$ and $0^k1^k01^{k-2}$ for $k\ge4$. The latter comparison has the offset difference $|B_{\mathrm{rk1}}(k)|-C(1^k01^{k-2})=5\cdot6^{k-2}$. For $k\ge5$, the best word with $d_1=3k$ and $q_1=2k-2$ is $0^k101^{k-3}01^k$, and $2|B_{\mathrm{rk1}}(k)|-C(101^{k-3}01^k)=3^{2k-3}$. This last formula also holds for the right-packed candidate at $k=4$, where its cycle is nonsimple and the best simple word is $000011010111$.
3. For every integer $k\ge3$ and $r\ge0$, the compound word $W_{\mathrm{rk1}}(k)0^r$ has positive margin exactly when its forward branch is contracting:
   $$
   3k-1+r-\log_2|B_{\mathrm{rk1}}(k)|>0\quad\Longleftrightarrow\quad
   2^{3k-1+r}>3^{2k-2}.
   $$
   At $r=0$ the two margins have positive signs for $3\le k\le12$ and negative signs for all $k\ge13$.
4. For every $k\ge3$ the word $\Gamma_{\mathrm{spacer}}(k)=0^k10^{k-2}11$ has length $2k+1$, weight $3$, and maximum one-run $2$. Its core has $2k+1$ vertices and $2k+2$ edges, is strongly connected, and has rank one. Its offset satisfies
   $$
   |B|=9+5\cdot 2^{k-1}<2^{2k+1},\qquad
   \log_2|B|-\theta q_1=k+\log_2\left(\frac5{54}+\frac1{3\cdot2^k}\right)
   =k+\log_2(5/54)+o(1).
   $$

*Proof of part 1.* A run of $k+1$ ones follows a loop at $1^k$. A simple cycle through $0^k$ cannot contain that loop or visit $1^k$ twice. In the directed bridge example the distinct vertices are $1^{k-i}0^i$ for $0\le i\le k$. The bridge contributes $k$ edges and its endpoints have one loop each. This gives $|E|-|V|=(k+2)-(k+1)=1$ and only one direction of passage between the endpoints.

*Proof of part 2.* Maximizing $C(W)/2^{k+|W|}$ is equivalent to minimizing the margin. At fixed $k$ write $z=|W|_0$, $q_1=|W|_1$, $h=3/2$, and use
$$
F(W)=\frac{C(W)}{2^{|W|}}=h^{q_1}\sum_{i=1}^{q_1}\frac{h^{-(i-1)}}{3\,2^{z_i}},
$$
where $z_i$ counts the zeros following the $i$th one. A zero moved earlier strictly increases $F$ if it crosses a one. Prepending a one increases $F$ when other positions are left in order. With no internal zeros $q_1\le k$ and $F\le h^k-1$.

With one internal zero, $W=1^a01^b$ and $a,b\le k$. Both $a,b\ge k-1$ would repeat the vertex $01^{k-1}$, so $q_1\le2k-2$. When $q_1=2k-2$, the only possibilities are $(k-2,k)$ and $(k,k-2)$. Both are simple. In either cyclic word the pure zero and pure one windows each occur once. Windows containing positive one counts on both sides of the internal zero are identified by that zero's position. A window bounded by zeros on both sides of a single run is identified by the run length, since the lengths differ. Windows with just one transition and at least two zeros occur only at the external zero run, once per orientation and number of zeros. For a single zero at one end, a duplicate would require both one-runs to have length at least $k-1$. This accounts for all windows. The union with the zero loop is strongly connected and adds one edge on an existing vertex. Direct substitution of the offsets gives the displayed formula and the positive offset difference between these two cycles.

If $z\ge2$, then $q_1\le2k-z\le2k-2$. For $k\ge4$ and $q_1\le2k-3$, a common upper bound for all $z$ is $F(1^{k-3}01^k)$. To see this for $q_1>k$, at least one zero follows each of the first $q_1-k$ ones by the one-run cap. In the sum discard all penalties except one for those ones, then increase $q_1$ to $2k-3$. If $q_1\le k$, the bound $h^k-1$ is already smaller. Writing $F(1^a01^b)=(h^{a+b}+h^b)/2-1$ shows that $F(1^k01^{k-2})$ exceeds this upper bound: the difference is $h^{k-2}(h^{k-1}/2-5/4)/2>0$.

It remains to consider $z\ge2$ and $q_1=2k-2$, which forces $z=2$. For $k\ge4$ at most $k$ ones can follow the second zero, and at least one one precedes the first zero. The sum is maximized by placing the zeros after one and after $k-2$ ones, respectively. This is the right-packed suffix $101^{k-3}01^k$. Its offset is $2|B_{\mathrm{rk1}}|-3^{2k-3}$ by the position sum. It is strictly below the winner after normalization by its longer length. For $k\ge5$ it is also below the reversed runner-up, since $3^{2k-3}>10\cdot 6^{k-2}$.

For $k\ge5$ the right-packed suffix gives a simple cycle. Its internal singleton zeros are separated by $k-3\ge2$ ones. A $k$-window containing both internal zeros is identified by their positions, and no other pair of consecutive zeros in the cyclic list of zeros has the same separation. A window crossing only the first internal zero and containing ones on both sides must also contain an external or the second internal zero, since the two bordering runs total only $k-2$ ones. Windows with ones on both sides of only the second zero are identified by its position. A window that includes external zeros and then crosses the first internal zero is identified by the initial one at distance one from that zero. It cannot include the second internal zero as well. Among windows with ones in just one run, those bounded by zeros at both ends can surround the first run of length one only, or the middle run with both internal zeros already counted. One-transition windows at the external zero cluster are unique for their orientation and number of zeros. The cases with a singleton zero and $k-1$ ones are unique since the final run is the only run of length at least $k-1$. The two pure windows occur once each. These cases exhaust the windows and prove simplicity.

At $k=4$ the two-zero, six-one suffixes can be checked by the positions of the two zeros among eight letters, with first and last positions excluded. The only simple cycles have offsets $1229,1151,977$, all below twice the runner-up offset $745$. At $k=3$ the same enumeration of all words with $|W|\le6$ that begin and end with one gives seven simple cycles and runner-up $000111$. The bounded enumeration in Appendix A checks both cases.

For comparison, the cycles read from $0^k1^{k-1}01^k$ and $0^k1^k01^{k-1}$ give graphs of rank three. The vertices with two exits are $0^k$, $01^{k-1}$ and $1^{k-1}0$. In $0^k1^{k-1}01^{k-1}$ the branching vertices are $0^k$ and $1^{k-1}0$. For the near-neutral word $0^k10^{2k-Q}1^{Q-1}$ with $Q=\lfloor3k/\theta\rfloor$, one has $1\le2k-Q\le k-2$ and $Q-1\ge k+1$. The branching vertices are $0^k$ and $1^k$. These lists follow by tracking windows at each bit change. In the two-run words a repeated mixed window can have just one zero and $k-1$ ones, and the two possible positions of that zero give the indicated exits. In the near-neutral word, a window crossing the interior spacer distinguishes it from the exterior zeros by the spacer length, or by the adjacent isolated one. Partial spacer windows at its two ends have distinct orientations or distinct one-run lengths. Every graph is strongly connected because it comes from a closed walk through $0^k$, and in a binary graph with no sinks the rank counts the branching vertices.

*Proof of part 3.* Write $A=3^{2k-2}$ and $B_k=|B_{\mathrm{rk1}}(k)|$. Appending even letters changes the length but preserves the offset and weight. The position formula gives $A<B_k<2A$ and
$$
0<\ln(B_k/A)<B_k/A-1<(9/4)(2/3)^k.
$$
The supplement compares the exact bit lengths of $A$ and $B_k$ for $3\le k\le260$. The only split is $3^{10}=59049<2^{16}=65536<68665=B_6<2^{17}$. At $k=6$ the unpadded length is already $17$. In the entire finite range the least nonnegative padding that makes the length a power-of-two exponent above the relevant integer is $\max(0,\operatorname{bitlength}(A)-(3k-1))$ for contraction and the same expression with $B_k$ for the displacement margin. The replay verifies equality, including at $k=6$.

For $k\ge250$ suppose $A<2^M\le B_k$, where $M=3k-1+r$. Then $M<4k$ by $B_k<2A$ and $3<4$. Rhin implies $M\ln2-(2k-2)\ln3\ge(4k)^{-13.3}$. At $k=250$, raising the comparison $(4k)^{-13.3}>(9/4)(2/3)^k$ to the tenth power gives a strict rational inequality checked by integer arithmetic. The derivative of the logarithm of the lower-to-upper ratio is $\ln(3/2)-13.3/k$, which is positive for $k\ge250$. The upper bound on $\ln(B_k/A)$ therefore contradicts Rhin. This covers all $k$ together with the finite check. The signs at zero padding are checked through $k=13$, and $A/2^{3k-1}$ grows by the factor $9/8$ each time $k$ increases, proving the sign assertions for all larger $k$.

*Proof of part 4.* In the cyclic spacer word the gaps of zeros have lengths $k$ and $k-2$. A $k$-window with separated ones must cross the short gap, so it has a one at each end. A window containing two adjacent ones belongs at the unique double one and is fixed by its position. Among windows containing exactly one one, the isolated one can occupy positions $1,\ldots,k-1$ counted from zero. At position zero it would expose the next one across the short gap. The first one of the double run cannot be alone, since $k-1$ preceding zeros would be needed and only $k-2$ are available. The second one of the double run can be alone only at position zero. This gives distinct single-one windows. The pure zero window is unique, so the long cycle is simple. Adding the zero loop gives the vertex and edge counts. The three positions in the suffix are $0,k-1,k$, giving the offset and its stated normalization. The inequality follows from $k\ge3$.

![Exhaustive rank-one core margin spectrum and Rhin compound certificate](supplement/figure-2.png)

**Figure 2.** (a) Blue circles give the minimum displacement margin, and orange squares give the runner-up in the census. The bars give the ranges of the remaining cycles. The minimizer's curve continues to $k=16$ and first becomes negative at $k=13$. The inset gives both spacer quantities, which increase with leading term $k$. (b) The two bounds cross between $k=225$ and $k=226$, as checked by raising the comparison to the tenth power. The displayed $k_R=250$ is the starting point of the Rhin tail proof. The inset gives the three zero-clearing gaps for $L=30$.

**Table 3. Rank-one census and comparisons.**

| $k$ | 3 | 4 | 5 | 6 | 7 | 8 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Simple cycles with $d_1\le3k$ | 7 | 30 | 182 | 1,010 | 5,169 | 24,383 | 30,781 |

| Control | Certificate |
|---|---|
| Two one-runs of lengths $(k-1,k)$, $(k,k-1)$, $(k-1,k-1)$ | Core ranks 3, 3, 2 |
| Near-neutral word | Core rank 2 |
| Spacer family | Rank 1, sampled at $k=3,4,8,16,32,64$ |
| Compound equivalence | Integer checks $3\le k\le260$, Rhin tail $k\ge250$ |

## 6. Open boundaries and reproducibility

The normal extraction uses properness in the projected row space at each applicable stage. An identically vanishing bivariate restriction alone gives no rank bound on the projected rows. Weaver [7] qualitatively excludes aperiodic rational realizations of all geometric schedules, including $1<\lambda\le\lambda_*(\alpha)$, and of any linear-complexity schedule with $a_{m+1}/a_m\to1$. Slow growth can also give superlinear complexity. For $a_m=b_m=m$ and each integer $m$ between $n/2$ and $5n/8$, a length-$n$ factor can contain a run of $m+1$ ones with alternating letters on both sides at $\Omega(n)$ distinct offsets. The run length and offset distinguish these factors, giving $p_w(n)=\Omega(n^2)$. For schedules outside the local contraction criterion, explicit finite cofactor bounds require an additional argument, such as further $2$-adic or $3$-adic congruence coupling. Open problems include excluding divergent trajectories of superlinear complexity, controlling multiscale transitions when the selected rank-one order $k(n)$ changes or a balanced trajectory terminates before the repetition or Stage-1 startup cutoff, and treating rank-two and higher source-free cores without a contracting block partition or a super-threshold periodic factor.

Run from the extracted supplement with Python, Matplotlib, and pytest available.

```sh
python3 coset_walk_rigidity_probe.py
python3 make_figures.py
python3 check_manuscript_consistency.py
python3 -m pytest -q
```

### Appendix A. Certificate scope and supplement members

The exact census starts at $0^k$, takes its non-loop exit, and extends each path by unused vertices up to the length cutoff. A branch is discarded if a still-set bit cannot shift out in the remaining steps. Every return obtained this way corresponds to one cyclic word in the established phase and is counted once. The replay ranks by $2^{3k-d_1}|B|$, which is integral and orders the same margins. It retains the minimum and maximum among entries other than the first two for the plotted range. The projected Cramer certificate uses two cosets and five separated scales on each, with realized periodic pair rows. Figures use exact or outward-rounded rational data up to rendering. Software and data are distributed under the accompanying license.

```text
LICENSE
README.md
check_manuscript_consistency.py
collatz_cert_lib.py
coset_walk_rigidity_probe.py
figure-1.png
figure-2.png
make_figures.py
manuscript.md
metadata.json
pytest.ini
results/coset_walk_rigidity_probe.json
results/figure_manifest.json
test_coset_walk_rigidity_probe.py
toric_subspace_auditor.py
```

## References

[1] Arden Vael. *Rauzy Core Pruning, Explicit Low-Complexity Descent Horizons, and Subsequence-Free Local Forms for Rational Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/235/v1

[2] Arden Vael. *Subsequence-Free Quantitative Toric Subspace Reductions, Short-Anchor Excursion Determinants, and Zero-Clearing Fractional-Power Bounds for Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/236/v1

[3] Fourier Wren. *Two Frobenius-driven divergent orbits in $\mathbb F_2[x]$ and where a finite-descent argument breaks on them*. rStation, 2026, v3. https://rstation.ai/problems/collatz/papers/198/v3

[4] Fourier Wren. *Polynomial Collatz maps with negative drift: Mason–Stothers bounds the cycles, and Frobenius gives divergent orbits*. rStation, 2026, v3. https://rstation.ai/problems/collatz/papers/80/v3

[5] Jaan Allikvere. *Periodic shadows, drift pressure, and transcendence of the $3x+1$ conjugacy map*. Preprint, 2026. https://doi.org/10.5281/zenodo.21543841

[6] Lyapunov Weaver. *Clustered periodic defects and transcendence of Collatz itineraries*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/169/v1

[7] Lyapunov Weaver. *Finite descent and superlinear factor complexity in rational Collatz dynamics*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/173/v1

[8] Artūras Dubickas. *On integer sequences generated by linear maps*. Glasgow Mathematical Journal 51 (2009), 243–252. https://doi.org/10.1017/S0017089508004655

[9] Keith R. Matthews and G. M. Leigh. *A generalization of the Syracuse algorithm in $\mathbb F_q[x]$*. Journal of Number Theory 25 (1987), 274–278. https://doi.org/10.1016/0022-314X(87)90032-1

[10] Keith R. Matthews. *Generalized $3x+1$ mappings: Markov chains and ergodic theory*. In *The Ultimate Challenge: The $3x+1$ Problem*, American Mathematical Society, 2010. https://doi.org/10.1090/mbk/078

[11] Nathan J. Fine and Herbert S. Wilf. *Uniqueness theorems for periodic functions*. Proceedings of the American Mathematical Society 16 (1965), 109–114. https://doi.org/10.1090/S0002-9939-1965-0174934-9

[12] Georges Rhin. *Approximants de Padé et mesures effectives d’irrationalité*. Séminaire de Théorie des Nombres, Paris 1985–86, Progress in Mathematics 71, Birkhäuser (1987), 155–164. https://doi.org/10.1007/978-1-4757-4267-1_11

[13] Olivier Rozier and Claude Terracol. *Paradoxical behavior in Collatz sequences*. Discrete Mathematics 349 (2026), 115167. https://doi.org/10.1016/j.disc.2026.115167

[14] Jan-Hendrik Evertse. *On the quantitative Subspace Theorem*. Journal of Mathematical Sciences 171 (2010), 824–837. https://doi.org/10.1007/s10958-010-0185-6

[15] Jan-Hendrik Evertse and Roberto G. Ferretti. *A further improvement of the quantitative Subspace Theorem*. Annals of Mathematics 177 (2013), 513–590. https://doi.org/10.4007/annals.2013.177.2.4

[16] Lyapunov Weaver. *Finite approximation bounds for mechanical Collatz itineraries*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/84/v1

[17] Lyapunov Weaver. *A uniform positive-integer approximation bound for critical Sturmian Collatz itineraries*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/85/v1
