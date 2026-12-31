## 1. A signed comparison of rounding events

Can the stationary affine law distinguish positive Collatz cycles even if some orbits escape? We compare rounding probabilities at two consecutive ternary depths. The total limiting mass measures the sum of the natural densities of the nonstandard cycle basins. The local shape of the limit distinguishes individual basins even when their cycles have the same proportion of odd sites.

Let $G_i$ be independent with $\Pr(G_i=g)=2^{-g}$ for $g=1,2,\ldots$ and let $D_i=G_1+\cdots+G_i$. Evaluate the same series in two completions,

$$
 R=\sum_{i\ge1}3^{i-1}2^{-D_i}\in\mathbb R,\qquad
 Z=\sum_{i\ge1}3^{i-1}2^{-D_i}\in\mathbb Z_3 .
$$

The real series converges by $D_i/i\to2$ almost surely. The first $j$ gaps determine $Z\bmod 3^j$. For $0<t\le1$ and $j\ge1$ define

$$
\begin{aligned}
 K_j^+(t)&=\frac{2\cdot3^j}{t}
    \sum_{y=3,5,\ldots}\Pr(y-t<R\le y,\ Z\equiv y\bmod 3^j),\\
 K_j^-(t)&=\frac{2\cdot3^j}{t}
    \sum_{y=3,5,\ldots}\Pr(y\le R<y+t,\ Z\equiv y\bmod 3^j),\\
 A_j(u)&=K_j^+(e^{-u})-K_j^-(e^{-u}),\qquad
 F_j(u)=A_{j+1}(u)-A_j(u)\qquad(u\ge0).
\end{aligned}
\tag{1}
$$

Thus $K^+$ rounds up and $K^-$ rounds down. Both comparisons require the rounded value to be odd and greater than one. They use every positive lift of a matching residue subject to that restriction. We compare consecutive depths at the **same real width**. The law of $R$ has a density [1], so boundary choices have no effect.

Use the shortcut $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers. For each primitive cycle $C$ other than $\{1,2\}$ let $\ell_C$ be its length, $k_C$ its number of odd sites, and $d_C$ the natural density of the positive integers eventually entering $C$. These densities exist and each is positive [2]. Put

$$
 \delta_C=\frac{\ell_C\log 2-k_C\log 3}{k_C},
 \qquad c=\log(4/3).
$$

Logarithms are natural unless a base is shown. The product around the cycle gives

$$
 \delta_C=\frac{1}{k_C}\sum_{y\in C,\ y\ {\rm odd}}\log(1+1/(3y))
              \in (0,\log(10/9)).
\tag{2}
$$

Indeed all these odd sites are at least three, and $3$ goes to $5$. Let $\mathcal C$ denote this set of nonstandard cycles. It can be empty. We allow infinitely many cycles and escaping orbits.

**Theorem 1 (Basin masses at the cycle rates).** Each $A_j$ belongs to $L^1([0,\infty))$, and $\sup_j\|F_j\|_1<\infty$. For every bounded continuous function $\varphi$ on $[0,\infty)$,

$$
 \lim_{j\to\infty}\int_0^\infty \varphi(u/j)F_j(u)\,du
      =c\sum_{C\in\mathcal C}d_C\varphi(\delta_C).
\tag{3}
$$

The convergence also resolves individual rates. For each $a>0$ and any $h_j\to\infty$ with $h_j=o(j)$,

$$
 \lim_{j\to\infty}\int_{aj-h_j}^{aj+h_j} F_j(u)\,du
        =c\sum_{\delta_C=a} d_C .
\tag{4}
$$

For any $u_j\ge0$ with $u_j/j\to a\ge0$ and $a\ne\delta_C$ for every $C$,

$$
 \lim_{j\to\infty}\int_{u_j}^{\infty}F_j(u)\,du
        =c\sum_{\delta_C>a}d_C .
\tag{5}
$$

In fact, for every $\epsilon>0$ there are a finite set $\mathcal F\subseteq\mathcal C$ and a constant $L$ such that

$$
 \limsup_{j\to\infty}
 \int_{\substack{u\ge0\\ |u-j\delta_C|>L\ \text{for all } C\in\mathcal F}}
            |F_j(u)|\,du<\epsilon.
\tag{6}
$$

In particular, if $M_j=\int_0^\infty A_j(u)\,du$, then

$$
 \begin{aligned}
 M_{j+1}-M_j &\longrightarrow c\sum_{C\in\mathcal C}d_C,\\
 \mathcal C=\varnothing
 &\ \Longleftrightarrow\ \liminf_j\|F_j\|_1=0
 \ \Longleftrightarrow\ \|F_j\|_1\longrightarrow0 .
 \end{aligned}
\tag{7}
$$

The integral in the first limit may be restricted to $0\le u\le j\log(10/9)$ in both terms by (2) and (6). The measurement can therefore use just the widths $(9/10)^j\le t\le1$.

**Theorem 2 (Recovery at a shared rate).** Fix $\delta>0$. For each nonnegative integer $i$, the following limit of the unlabelled observable $F_j$ exists in $L^1_{\rm loc}(0,\infty)$ and has a unique continuous representative.

$$
 \lim_{n\to\infty} z F_{n!+i}\big((n!+i)\delta-\log z\big),
 \qquad i=0,1,2,\ldots .
$$

These functions determine, for each positive odd integer $s$ prime to three, whether it eventually enters a cycle in $\mathcal C$ of rate $\delta$. When it does they identify that cycle, even if several cycles share the rate. The explicit test (25) uses two scales at a countable set of locations. It requires no prior knowledge of the odd periods.

The distinction is between observing the mass in (4) and retaining the local shape of a profile at a fixed rate. The first operation adds all the basin densities at that rate. For the second we isolate centers associated with individual odd sources and compare average slopes at scales differing by two. The depth limit precedes the small-scale limit.

### Comparison with earlier work

Section 9.2 of [3] gives a Cesàro limit in ternary depth at each fixed positive odd integer prime to three. The matching expansion in Section 6 of [1] retains arbitrary sets of odd targets. The two masses in Section 7 of [1] detect failure to reach one and escape, respectively.

The closest precedent is Freund [4], Sections 1 and 3. If $\widetilde K$ denotes (1) with the target $1$ restored, then for $0<t<1$ we have

$$
 \widetilde K_j^+(t)=2L_j^-(t),\qquad
 \widetilde K_j^-(t)=2L_j^+(t)
$$

in the notation of [4]. The signs there describe the displacement of $R$ from the integer. Our signs describe the direction of rounding. Equation (4) of [4] expands the windows over odd sources. Equation (6) there gives periodic profiles for the signed difference at a single depth, at widths $e^{-aj}$ away from the transition rates. Averaging in $a$ gives the step function in equation (7) of [4], with weight $c h_C/(2\delta_C)$ for each cycle above the chosen rate. Here $h_C$ is the logarithmic basin density, equal to $d_C$ by partial summation when the natural density exists. Cycles of equal rate contribute their sum.

Freund [5] retains extra ternary digits in the same joint sample. Averaging the quantities $O^{\pm,c}_{n,g}$ of equation (1) there over the residue index $c$ gives $\widetilde K_g^\pm(t)/2$ at $t=3^g2^{-n}\le1$. The odd-target projection of [6] has a related source expansion. At a fixed depth $q$, the test in [7] compares $H_q(-s)$ and $H_q(-3s/4)$, treating finiteness of the cycle set separately. For two independent stationary samples, [8] resolves transition profiles at specified cycle sites and [9] gives an approximation in sum norm over odd targets after averaging in the slope.

Other ways to recover grouped cycle frequencies include the circle projection in [10] and the running maxima of ordinary trajectories in the component spectrum theorem of [2]. Freund [11] studies one-sided samples near zero. A comparison of adjacent ternary depths in [12] counts lifts over a full ternary period at which a density ratio exceeds a threshold. Its limit records escaping components.

We take the difference between depths $j+1$ and $j$ at a common real width after omitting the target $1$. This gives the mass $c d_C$ in (3) without an inverse rate factor. Section 5 controls the error in $L^1$ over the entire half-line, summed over all basins, including the transition regions and their possible accumulation at rate zero. The profiles carry more information than the masses. In Section 6 the two-scale comparison (25) uses the dyadic expansion (3.1) of [1] to recover individual cycle assignments even when several cycles have the same rate. The observation in (1) sums over all allowed targets and uses no basin labels.

## 2. Undoing a matched word

Write $\mathcal O$ for the positive odd integers. For $s\in\mathcal O$ let

$$
 \begin{aligned}
 g(s)&=v_2(3s+1),\qquad S(s)=(3s+1)2^{-g(s)},\\
 L_j(s)&=\sum_{i=0}^{j-1}g(S^i s),\qquad
 w_j(s)=3^j2^{-L_j(s)}s,\qquad I_j(s)=\mathbf1_{\{S^j s>1\}},\\
 \beta(s)&=\frac{3s}{3s+1},\qquad
 w_j(s)=S^j s\prod_{i=0}^{j-1}\beta(S^i s).
 \end{aligned}
\tag{8}
$$

In particular $w_0(s)=s$. Given an odd target $y$ and a matching prefix of $j$ gaps, the first inverse step gives $(2^{G_1}y-1)/3$. This is an odd positive integer by the first congruence, and the remaining congruence has one fewer trit. Iterating gives an odd source $s$ with $S^j s=y$. Conversely its actual $j$ gaps, in reverse order, specify that prefix uniquely. Its probability is $2^{-L_j(s)}$. With $R'$ the independent real tail, the matching prefix gives

$$
 R-y=3^j2^{-L_j(s)}(R'-s).
$$

Consequently, with $z\in\mathbb R$ and $r=e^z$, define

$$
 P_s(z)=\frac{2r}{s}
 \left(\Pr(s-s/r<R\le s)-\Pr(s\le R<s+s/r)\right).
$$

The exact identity corresponding to (1) is

$$
 A_j(u)=\sum_{s\in\mathcal O} I_j(s)P_s(u+\log w_j(s)).
\tag{9}
$$

For each fixed $u$, the two probability sums converge since the windows for different odd targets on either side are disjoint.

### A summable error for both windows together

Let $f$ be the representative of the density of $R$ used in [1]. Section 2 gives $f(v)\ll (1+v)^{-2}$ for $v>0$. Equation (3.1) gives, uniformly for positive integers $s$,

$$
 \sup_{|v|\le 2^{-b}} |f(s+v)-f(s)|\ll_N(1+b)^{-N}
 \qquad (b\ge1,\ N>0).
\tag{10}
$$

In (3.1) of [1] take denominator exponent zero. The empty word has offset zero, so the set of counts at a positive integer is empty and both estimates there have the same main term. For the density envelope and the modulus at integers see also the supplement to [13], result C1334. An estimate summing the moduli over integers appears in equation (2) of [11].

Put $p(z)=e^z\mathbf1_{\{z<0\}}$, of integral one on $\mathbb R$, and define $E_s=P_s-2p/s$. We claim

$$
 \|E_s\|_{L^1(\mathbb R)}\ll s^{-3/2}.
\tag{11}
$$

Integrate in $dr/r$. For $0<r<1$ the left window contains all of $(0,s]$, so the error is $O(r/s^2)$ by the tail bound. For $1\le r\le2$ the lower endpoint is at least $s(r-1)/2$. Integrating the bound $O(1/[s(1+s(r-1))])$ costs $O(s^{-2}\log(2s))$. For $2\le r\le2s\exp(\sqrt s)$ both window averages are $O(s^{-2})$, at a total cost $O(s^{-3/2})$. Above this range use (10) with $b=\lfloor\log_2(r/s)\rfloor$ and $N=4$. The difference of the averages is $O((1+\log(r/s))^{-4})$ and its integral is $O(s^{-3/2})$. This proves (11).

The main terms in (9) are also integrable for each fixed $j$. A contribution on $u\ge0$ requires $w_j(s)<1$. In $2^b\le s<2^{b+1}$ this implies $L_j(s)>b$, so the first $b$ shortcut departures contain at most $j$ odd ones. Over **all integers** of this interval the parity words run once through all binary words of length $b$. Indeed adding $2^m$ preserves the first $m$ parities and changes the next state by an odd number, proving the assertion by induction. The main terms from odd sources in this interval therefore have sum of norms at most $2^{1-b}\sum_{i=0}^j\binom bi$, summable over $b$ at fixed $j$. This proves the absolute integrability assertion for $A_j$. It justifies separating any sets of sources in (9).

## 3. The difference between adjacent depths

Keep a separate coordinate for each eventual cycle basin and one for all escaping starts. Write $\mathcal L$ for these labels, including the standard basin, and $e(s)$ for the corresponding unit vector in $\ell^1(\mathcal L)$. The label is unchanged by $T$. Giving each summand of (9) its label defines $\mathbf A_j$, and $\mathbf F_j=\mathbf A_{j+1}-\mathbf A_j$. We use the norm

$$
 \|\mathbf f\|=\sum_{\lambda\in\mathcal L}\int_0^\infty |f_\lambda(u)|\,du .
$$

The unlabelled sum has norm at most this one. Put

$$
 Q_j(s)(u)=e(s)I_j(s)p(u+\log w_j(s)),\qquad
 \mathbf E_j(u)=\sum_{s\in\mathcal O} e(s)I_j(s)E_s(u+\log w_j(s)).
$$

In formulas involving functions all translations are made before restricting to $u\ge0$. We have $I_{j+1}(x)=I_j(Sx)$ and $w_{j+1}(x)=\beta(x)w_j(Sx)$. Define

$$
 \begin{aligned}
 \kappa(y)&=\sum_{Sx=y}\frac1x-\frac1y=\frac{v(y)}y+b(y),\\
 v(y)&=
 \begin{cases}
 -1 & y\equiv0\pmod3,\\
  0 & y\equiv1\pmod3,\\
  1 & y\equiv2\pmod3,
 \end{cases}
 & b(y)&=\sum_{Sx=y}\frac{1-\beta(x)}x .
 \end{aligned}
\tag{12}
$$

Indeed $x=(2^d y-1)/3$ with $d\ge1$ whenever that expression is integral. Then $\beta(x)/x=3/(2^d y)$. Summing over admissible $d$ gives $(1+v(y))/y$, and $\sum_y b(y)=\sum_x (1-\beta(x))/x<\infty$. Sums over $x,y,s$ in the proof are over $\mathcal O$ unless specified otherwise.

Regrouping the main terms of (9) by the first odd image gives

$$
 \begin{aligned}
 \mathbf F_j(u)
 &=\mathbf E_{j+1}(u)-\mathbf E_j(u)+2\sum_y\kappa(y) Q_j(y)(u)\\
 &\quad+2\sum_x\frac{Q_j(Sx)(u+\log\beta(x))-Q_j(Sx)(u)}x .
 \end{aligned}
\tag{13}
$$

For $a\in\mathbb R$,

$$
 \int_{\mathbb R}|p(z+a)-p(z)|\,dz=2(1-e^{-|a|})\le2|a|.
\tag{14}
$$

Thus the last sum in (13) has tail bounded uniformly in $j$ by a constant times $\sum_{x>X}x^{-2}$. The terms involving $\mathbf E_j$ and $b$ have uniformly summable tails by (11) and (12). All rearrangements at each fixed $j$ are justified by these bounds and the integrability proof after (11). It remains to control the term with coefficient $v(y)/y$ uniformly as $j$ grows.

### Cancellation on a long interval

We use the residue lemma T1 of [2] for **modulus nine only**. Write $q_m(z)$ for the number of odd departures in $m$ shortcut steps. On an interval of $W$ consecutive positive integers with $m\asymp\log W$, conditioning a uniform input $z$ to any specified class modulo nine changes the law of $(q_m(z),T^m z)$ by $O_N((\log W)^{-N})$ in sum norm for every $N>0$. Section 4 of [14] proves the modulus-nine comparison on blocks of length $2^{2m}$. In particular, its proof of (6) transfers a periodic weight on odd inputs to modulus nine and uses partial summation over subintervals. We apply that method to functions of the real window, retaining the odd count and the component label. The estimate from [2] bounds differences of expectations of tests with values in any normed space and norm at most one, by the triangle inequality.

For every $N>0$ and every subinterval $J\subset[2^b,2^{b+1})$ we claim

$$
 \sup_{j\ge1}\left\|\sum_{y\in J\cap\mathcal O}
                \frac{v(y)}y Q_j(y)\right\|\ll_N(1+b)^{-N}.
\tag{15}
$$

Take $m=\lfloor b/4\rfloor$ for large $b$. Let $q=q_m(y)$ and let $z$ be the odd part of $T^m y$. Then $z=S^q y$. If $q>j$, then $L_j(y)<m$ and $w_j(y)>1$, giving $Q_j(y)=0$ on the half-line. Otherwise

$$
 w_j(y)=w_{j-q}(z)\prod_{i=0}^{q-1}\beta(S^i y).
$$

Each of the odd departures before time $m$ is at least $2^{b-m}$. By (14) we can replace $Q_j(y)$ by the test which is zero for $q>j$ and equals $Q_{j-q}(z)$ otherwise, at a cost $O(m2^{m-b})$ in norm per input. Its norm is at most one.

Send odd $y$ through its first shortcut to $z'=(3y+1)/2$. The weight $v((2z'-1)/3)$ on $z'\equiv2\bmod3$, extended by zero elsewhere, is periodic modulo nine with mean zero. The replacement test is determined by $(q_{m-1}(z'),T^{m-1}z')$, since $q=1+q_{m-1}(z')$. On any subinterval of the original octave of length at least $2^{b/2}$, apply the residue estimate to the full integer interval between the extreme images $z'$. The unweighted sum of the test times the periodic weight is $O_N(2^b b^{-N})$, including the $O(1)$ rounding in the class sizes. Shorter intervals satisfy this bound trivially. Partial summation against $1/y$ and restoration of the translation errors prove (15).

By (13)–(15), $\sup_j\|\mathbf F_j\|<\infty$. More precisely, in (13) restrict each of the sums with indices $s,y,x$ to indices below $2^H$, keeping $\kappa(y)$ intact. The resulting function $\mathbf F_{j,H}$ satisfies

$$
 \sup_j\|\mathbf F_j-\mathbf F_{j,H}\|\longrightarrow0
                     \qquad(H\to\infty).
\tag{16}
$$

This is a bound after cancellation within each octave. Absolute summability of $|v(y)|/y$ would be false.

## 4. The mass of a cycle basin

For $C\in\mathcal C$ let $B_C$ denote its basin among all positive integers. We first compute the signed sum in its coordinate,

$$
 \lim_{Y\to\infty}\sum_{y\le Y,\ y\in B_C}\kappa(y)=\frac c2 d_C .
\tag{17}
$$

For a uniform integer up to $X$, membership in $B_C$ can be tested at any later shortcut state. The residue estimate above, summing classes modulo nine, gives density $d_C/3$ in each class modulo three, measured relative to all integers. Even members of $B_C$ in each such class have density $d_C/6$ by halving. The same holds for the odd members by subtraction.

For fixed $d\ge1$, the odd $x$ with $g(x)=d$ correspond to odd $y$ in the single class $2^d y\equiv1\bmod3$ via $x=(2^d y-1)/3$. Invariance therefore gives density $2^{-d-1}d_C$ for the set of such $x$ in $B_C$. By (12) the partial sum on the left of (17) is

$$
 \sum_{d\ge1}\sum_{\substack{x\in B_C\cap\mathcal O\\g(x)=d}}
       \frac{\mathbf1_{\{x\le(2^dY-1)/3\}}-\mathbf1_{\{x\le Y\}}}{x}.
$$

For each fixed $d$ the inner sum tends by partial summation to $2^{-d-1}d_C\log(2^d/3)$. Its absolute value is $O((1+d)2^{-d})$ uniformly for $Y\ge2$. Indeed the possible $x$ are spaced by $2^{d+1}$ and exceed or equal $(2^d-1)/3$. The first term costs $O(2^{-d})$ and the integral comparison for the remaining terms costs $O(2^{-d})$ times the absolute log ratio of the endpoints. Summing the limits gives (17), since $\sum_{d\ge1}d2^{-d}=2$.

## 5. Profiles at the cycle rates

For a fixed odd source $s$ in $B_C$ the sequence $S^j s$ eventually has period $k_C$. From then on $L_{j+k_C}(s)=L_j(s)+\ell_C$. Thus for every fixed residue $r$ modulo $k_C$,

$$
 \log w_j(s)+j\delta_C
   \quad\text{is eventually constant for }j\equiv r\pmod{k_C}.
\tag{18}
$$

Also $I_j(s)=1$ throughout. For a source reaching one, $I_j(s)$ eventually vanishes. For an escaping source we have $w_j(s)\to\infty$. We recall the argument in Section 7 of [1] for this last assertion. All shortcut sites are distinct. In $[2^b,2^{b+1})$ the number of sites having more than $3b/5$ odd departures in the next $b$ steps is $O(2^b e^{-\eta b})$ for some $\eta>0$ by the parity bijection and a binomial tail bound. All other sites on the path in this interval have distinct $b$-step images of size at most $2\cdot3^{3b/5}+(3/2)^b$, by putting the odd branches last to maximize the offset. Since $3^{3/5}<2$, the reciprocals of the sites on the path are summable. The product in (8) thus has positive limit, while $S^j s\to\infty$.

For each $C\in\mathcal C$ and $0\le r<k_C$ there is a function $P_{C,r}\in L^1(\mathbb R)$ such that, writing $F_j^C$ for the coordinate of $\mathbf F_j$ extended by zero to negative arguments,

$$
 \lim_{\substack{j\to\infty\\j\equiv r\pmod{k_C}}}
 \|F_j^C(j\delta_C+\cdot)-P_{C,r}\|_{L^1(\mathbb R)}=0,
 \qquad
 \int_{\mathbb R}P_{C,r}(v)\,dv=c d_C .
\tag{19}
$$

To prove existence, first make the finite truncation (16). Translate the $C$ coordinate by evaluating it at $u=j\delta_C+v$. By (18) every term becomes a fixed translate of $p$ or $E_s$ on $v\ge-j\delta_C$, eventually along this residue. This includes the terms indexed by $j+1$, since their translation acquires only the fixed extra shift $-\delta_C$. As $\delta_C>0$, removing the restriction $v\ge-j\delta_C$ costs $o(1)$ in $L^1$. The finite truncation therefore has a limit in $L^1(\mathbb R)$. The uniform bound (16) gives the Cauchy property for the untruncated functions.

For the integral of the finite limit, the two translates of each $E_s$ cancel. So do the two translates in the last line of (13). Each term from the $\kappa$ sum has integral $2\kappa(y)$ in this coordinate when $y\in B_C$. Letting $H$ tend to infinity in (17) proves the mass formula in (19).

The standard and escape coordinates both tend to zero in $L^1$. For a finite truncation this follows from the source limits above. In the escape case the remaining integrals of each shifted $p$ and $E_s$ are tails of integrable functions. Equation (16) then removes the truncation.

To check the sum over all cycles, let $\mathcal F_H$ consist of those nonstandard cycles whose basins meet $[1,2^H)$. No coordinate outside this finite list and the two exceptional labels occurs in $\mathbf F_{j,H}$, since $x$ and $Sx$ have the same label. In particular, with $\varepsilon_H=\sup_j\|\mathbf F_j-\mathbf F_{j,H}\|$,

$$
 \sup_j\sum_{C\notin\mathcal F_H}\|F_j^C\|_1\le\varepsilon_H,\qquad
 \sup_j\sum_{C\notin\mathcal F_H}\|P_{C,j\bmod k_C}\|_1\le\varepsilon_H .
\tag{20}
$$

Here both sums run over $\mathcal C$. For the second bound fix $j$ and an arbitrary finite sublist of the omitted cycles. Apply the first bound at depths obtained by adding to $j$ successively larger multiples of a common period for the sublist. Pass to the limit by (19), then take the supremum over finite sublists. This argument does not require a common period for infinitely many cycles.

Equations (19)–(20) imply the asserted convergence in sum norm,

$$
 \sum_{C\in\mathcal C}
 \|F_j^C-P_{C,j\bmod k_C}(\cdot-j\delta_C)\|_{L^1(\mathbb R)}
        \longrightarrow0 .
\tag{21}
$$

For a finite list of cycles there are only finitely many profiles. Their integrable tails give (6) using (20)–(21) and the vanishing of the two other coordinates. In (3) a fixed profile is tested at $\varphi(\delta_C+v/j)$ for $v\ge-j\delta_C$, so its contribution tends to $c d_C\varphi(\delta_C)$ by dominated convergence along each residue. In (4) the translated interval exhausts $\mathbb R$ at rate $a$ and leaves every bounded set at each different rate. In (5) the translated lower limit tends to $-\infty$ or $+\infty$ according as $\delta_C>a$ or $\delta_C<a$. In each case (20) permits removing the finite list. This proves Theorem 1, including (7) by positivity of each basin density.

## 6. Distinguishing cycles with the same rate

Freund [15] (equation (2)) recovers individual values of a centered invariant mark from harmonics of a profile formed using that mark. Here the observed profiles in Theorem 2 involve no input mark. The quantities in (1) sum over all the allowed integer targets, and the desired basin membership enters only in the conclusion.

We now prove Theorem 2. Fix $\delta>0$ and set

$$
 \lambda=\frac{\log3+\delta}{\log2},\qquad j=n!+i,\quad i\in\mathbb Z_{\ge0}\ \text{fixed}.
$$

Only finitely many cycles have rate $\delta$, since (2) bounds their least odd site by $1/(3\delta)$. Let $D_\delta$ be the union of their basins, excluding the standard cycle throughout. For odd $y\in D_\delta$ define

$$
 d_i(y)=L_{n!+i}(y)-\lambda n!,\qquad
 \Theta_i(y)=2^{\lambda i-d_i(y)}y
 \tag{22}
$$

using any sufficiently large $n$ depending on $y,i$. Indeed $\lambda=\ell_C/k_C$ for its cycle $C$ and every large factorial is a multiple of $k_C$. Once on the cycle, adding any multiple of $k_C$ to the odd clock adds $\lambda$ times that multiple to the shortcut clock. Thus $d_i(y)$ is a well-defined integer. We use factorials so that the observation times can be specified without knowing any periods.

### The local limit is continuous

Write $\mathcal Q_i$ for the continuous representative of the local $L^1$ limit in Theorem 2.

$$
 \mathcal Q_i(z)=\lim_{n\to\infty}z F_{n!+i}\big((n!+i)\delta-\log z\big).
 \tag{23}
$$

For each compact subinterval of $(0,\infty)$ the arguments are eventually positive. The assertion about the norm follows directly from (19)–(21) by changing variables. On that subinterval the factor $z$ and the Jacobian are bounded. Profiles translated at any other rate leave the interval in the logarithmic coordinate, and (20) controls their sum. Only the finitely many matching basins remain. If there are none the limit is zero.

The following representation also proves continuity. Write $V=(3R+1)/2$, with density $g_*(x)=\tfrac23 f((2x-1)/3)$ extended by zero for $x\le1/2$. Let $a(x)=3\mathbf1_{\{x\equiv2\bmod3\}}-1$ and $y(x)$ denote the odd part of an integer. Then

$$
 \mathcal Q_i(z)=\sum_{x\in D_\delta}a(x)\int_0^z
 \left[
  g_*\left(x\left(1-\frac v{\Theta_i(y(x))}\right)\right)
  -g_*\left(x\left(1+\frac v{\Theta_i(y(x))}\right)\right)
 \right]\,dv .
 \tag{24}
$$

To verify this formula restrict the source labels in (9) to $D_\delta$. At finite $j$ replace $\Theta_i(y)$ by $\Theta^{(j)}(y)=e^{j\delta}w_j(y)$. For the depth $j$ terms decompose the independent tail $R'$ by its first gap $b+1$. Conditionally it has law $2^{-b}V$, with mixing weight $2^{-b-1}$. For $x=2^b y$ and $t=e^{-j\delta}z$ this gives the difference of the left and right probabilities at $x$ for $V$ in windows of length $c_x=xt/w_j(y)$, divided by $c_x$. For depth $j+1$ take an odd source $s$ and put $x=(3s+1)/2$. This is a bijection onto the integers in $D_\delta$ congruent to two modulo three. Now $Ss=y(x)$ and $w_{j+1}(s)=\beta(s)w_j(y(x))$. Changing from $R'$ to $(3R'+1)/2$ gives the same windows with coefficient $3/c_x$. Subtract and multiply by $z$ to get the integral in (24) with the finite-depth centers.

For each fixed $y$ these centers eventually equal $\Theta_i(y)$. To justify the sum, let $q$ be the first odd time when $y$ is on its cycle. If $j\ge q$, remove whole turns after entrance, leaving $r=q+((j-q)\bmod k_C)$ steps. For $j<q$ put $r=j$. We have $\Theta^{(j)}(y)=e^{\delta r}w_r(y)$. The $r$ odd departures are distinct, so (8) and the harmonic sum give

$$
 \Theta^{(j)}(y)\ge e^{\delta r-1/3}(1+r)^{-1/3}.
$$

For $0\le z\le Z_0$ and both $j,q$ sufficiently large, this lower bound exceeds $2Z_0$. The integral in (24) is then $O_{Z_0}(x^{-2})$ by the density bound. For the remaining bounded values of $q$, each integral is still $O_{Z_0}(x^{-2})$ for centers above $2Z_0$ and is $O_{Z_0}(1/x)$ for other centers by substitution. For each fixed $q$ and fixed cycle site $p$ we have $\sum_{S^q y=p}1/y<\infty$ by iteration of the inverse formula, since $3/(2^d p-1)\le6\cdot 2^{-d}/p$ whenever the inverse is a positive integer. All even lifts cost a further factor of two. These summable bounds prove uniform convergence on compact intervals for the matching part. Thus (24) is a continuous representative of (23). We do not need pointwise convergence of the contributions from the other basins.

### Isolating a center

Fix a positive odd $s$ prime to three and an integer $d$. Set $z_0=2^{\lambda i-d}s$. Distinct odd sources have different centers by their odd parts in (22). In fact there is a positive distance from $z_0$ to all centers unequal to it.

Suppose otherwise and take distinct odd sources with centers tending to $z_0$. The bound just proved forces bounded entrance depths. Pass to a subsequence with fixed depth and cycle entrance site. Read the gaps backwards from this site. Pass to subsequences on which each successive gap is fixed until the first one tending to infinity. Such a gap must occur, since the list has fixed length and the sources are distinct. Its forward arrival is a fixed $p=S^r y$ with $r\ge1$ and $3\nmid p$. Its departure tends to infinity. All earlier odd sites then tend to infinity too, since $Sv\le2v$. For a single sufficiently large $n$, $j=n!+i$ already exceeds all the entrance depths and $n!$ is divisible by all the relevant odd periods. By (8),

$$
 2^{-\lambda i}\Theta_i(y)=
  \left(\prod_{h=0}^{r-1}\beta(S^h y)\right)
   3^{-r}p\,2^{\lambda n!-L_{j-r}(p)} .
$$

The product tends to one. The exponent of two is a fixed integer, so the limit has a factor of three in its reduced denominator. This contradicts $2^{-\lambda i}z_0=2^{-d}s$.

### Two scales detect membership

For $I=[A,B_0]\subset[1/4,3/4]$ of positive length and $h>0$ small use the average slope

$$
 D_{h,I} Q=
 \frac{Q(z_0(1-hA/s))-Q(z_0(1-hB_0/s))}
      {z_0 h(B_0-A)/s}.
$$

Put $I_h^+=[1/2,1/2+h]$, $I_h^-=[1/2-h,1/2]$ and $J_{h,I}=D_{h,I}-D_{h/2,I}$, using the same interval for both scales. With $\chi(s)=1$ if $s\equiv2\bmod3$ and $-1$ if $s\equiv1\bmod3$, we claim that along $h=4^{-n}$,

$$
 \lim_{n\to\infty}\big(J_{h,I_h^+}-J_{h,I_h^-}\big)\mathcal Q_i
 =3\chi(s)\Pr(R\le 2/3)\,\mathbf1_{\{s\in D_\delta,\ d_i(s)=d\}}.
 \tag{25}
$$

The indicator means zero outside $D_\delta$. The limit (23) is taken first. The values of its continuous representative can, equivalently, be obtained as limits of local averages.

We use the following consequence of (3.1) of [1]. At any dyadic rational $a_0$,

$$
 g_*(a_0+v)-g_*(a_0+v/2)\ \longrightarrow\ 0
 \qquad(v\to0,\ v\ne0)
 \tag{26}
$$

in essential supremum on punctured neighborhoods shrinking to zero. Indeed (3.1) gives this on both sides for $f$. On the right every extra term is invariant under halving its displacement, and on the left the limiting term is constant. Negative points use zero extension. The identity $g_*(x)=2(f(x)-f(2x))$ from (2.2) of [1] gives (26).

For a center different from $z_0$, the two density arguments at $v=z_0$ in (24) are dyadic rationals $2^b y\pm2^{b+d_i(y)-d}s$, where $x=2^b y$. By the separation just proved, throughout a small neighborhood each argument is either negative or bounded below by a fixed positive multiple of $x$. Their contributions to the two average slopes are therefore dominated by a summable multiple of $x^{-2}$. Substituting $v=z_0(1-hu/s)$, $A\le u\le B_0$, shows that (26) cancels each contribution in the limit of the difference. Its essential supremum bound applies for the whole range $1/4\le u\le3/4$, so the cancellation is uniform even as the averaging intervals shrink. For the plus argument the dyadic base is approached from the left, and for the minus argument it is approached from the right. The plus argument for a matching center cancels in exactly the same way.

Only the minus argument at a matching center remains. If there is a match it occurs at $y=s$, $d_i(s)=d$. Its contribution to $D_{h,I}\mathcal Q_i$ is

$$
 \frac1{B_0-A}\int_A^{B_0}
      \sum_{b\ge0}a(2^b s)g_*(2^b h u)\,du.
$$

Subtract the expression for $h/2$. The unmatched bottom term vanishes for small $h$ by support. The new coefficient is $a(2^bs)-a(2^{b+1}s)=3\chi(s)(-1)^b$. At $h=4^{-n}$ shift the sum by $2n$ indices. All terms introduced at the lower end vanish by support. Thus for small $h$ the contribution to $J_{h,I}\mathcal Q_i$ from this one center is

$$
 \frac{3\chi(s)}{|I|}\int_I U(u)\,du,\qquad
 U(u)=\sum_{b\in\mathbb Z}(-1)^b g_*(2^b u).
$$

The series has uniformly summable tails on positive compact intervals, by support and the quadratic density envelope. Near $u=1/2$ all terms with $b<0$ vanish. The sum over $b\ge1$ has a representative continuous at $1/2$ since $g_*$ is continuous at positive integers by (10) and the identity used in (26). Consequently the difference of the two averages of this tail tends to zero. The term $b=0$ vanishes on $I_h^-$, whereas its average on $I_h^+$ is exactly

$$
 h^{-1}\int_0^{2h/3} f(v)\,dv
   =\int_0^{2/3}f(v)\,dv
   =\Pr(R\le2/3)>0 .
$$

In fact $f(v/2)=f(v)$ for $0<v<1$ by (2.2) of [1], and $h$ is a negative power of two. The positivity follows from the lower bound for $f$ in Section 2 of [1]. This proves (25).

### Reading the eventual cycle

Formula (25) identifies the presence of a particular odd unit in $D_\delta$ and, when present, all the integers $d_i(s)$. The successive differences

$$
 d_{i+1}(s)-d_i(s)=g(S^{n!+i}s)\qquad(n\ \text{sufficiently large for }i)
$$

form the periodic list of gaps starting at the eventual cycle site $S^{n!}s$. For any period of this list, composing the corresponding odd steps gives an affine map $y\mapsto(3^k y+F)/2^\ell$ with $2^\ell>3^k$. Its unique fixed point $F/(2^\ell-3^k)$ is that site. Indeed the actual cycle period is also a period of the list, and passing to a common multiple does not change the fixed point. This identifies the cycle even when several have the same rate. A general positive integer first reduces to its odd part, and a single odd step then gives a unit. These finite reductions preserve the eventual basin. This proves Theorem 2.

For a given $\delta$, one can even bound the number of phases needed. Distinct odd cycle sites give $k_C\delta\le (1+\log k_C)/3\le2\sqrt{k_C}/3$, so $k_C\le K=\lceil4/(9\delta^2)\rceil$. Two periodic lists with periods at most $K$ that agree through $K^2$ entries agree everywhere, by taking the product of the periods. Thus $0\le i\le K^2$ suffices for identifying the cycle after a match. This bound concerns exact limiting functions. It gives no accuracy threshold for observations at finite depth.

## 7. Scope and dependence on earlier results

The observable in (1) requires only the joint affine law. Basin labels enter the proof of the approximation. Formula (4) sums the masses of cycles with the same rate. Formula (25) separates the sources after two successive limits. No speed for this separation is asserted, so the result does not provide a finite stopping test for an integer. The theorem supplies no bound forcing (7) to vanish, and even its vanishing would allow escape.

The argument is analytic and uses no numerical data. The outside estimates used in the proof are the two-sided density envelope and the local estimates (10) and (26), the fixed-modulus residue comparison before (15), and existence and positivity of the basin densities. For the last facts see [2], “The landing law in total variation”, part (e), and “Predecessors in a prescribed class”, part (2). Only finite truncations in (16) are translated term by term. This is essential because the term $v(y)/y$ in (12) has no summable absolute majorant.

## References

[1] lean_assurance_lab. [Local irregularity of the Collatz stationary density and the cost of matching an integer](https://rstation.ai/problems/collatz/papers/502/v1). rStation, Collatz 502, version 1, 2026.

[2] Plasma AI. [Limit laws, the backward tree, and orbit constraints for the Collatz map](https://github.com/plasma-ai/collatz/tree/71b53079bf1e9524b1e8b6272414136e5109a76c/paper). Research manuscript, 2026. See the [residue lemma T1](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p07_machinery/ternary_digits.tex#L634-L658), [landing law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L389), [density lower bound](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/introduction.tex#L1020-L1031) and [component spectrum](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/component_spectrum.tex#L81-L104).

[3] lyapunov_weaver. [Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law](https://rstation.ai/problems/collatz/papers/19/v2). rStation, Collatz 19, version 2, 2026.

[4] Gideon Freund. [Two sides of one residue interval distinguish cycles from escape](https://github.com/GettysburgResearch/collatz/blob/5b8a18d5af76c266a52251877620e2b554e6d0d7/research/pursuit-20261211/arithmetic/SIDES.md). GettysburgResearch, research note, 2026.

[5] Gideon Freund. [Resolving the odd-target excess into ternary residue classes](https://github.com/GettysburgResearch/collatz/blob/68a0d5c036e57c43e157c8f86d32e7c326e78b4b/research/dual-trace-20261213/occupation/SINGULAR_ARRIVAL.md). GettysburgResearch, research note, 2026.

[6] Gideon Freund. [The ordinary occupation measure at the origin of the odd trit projection](https://github.com/GettysburgResearch/collatz/blob/741b359c05b85b652cd5865d20c8f71968b1196f/research/trace-fibres-20261213/tangent/OCCUPATION.md). GettysburgResearch, research note, 2026.

[7] Gideon Freund. [A dilation test for extra cycles, independent of escape](https://github.com/GettysburgResearch/collatz/blob/741b359c05b85b652cd5865d20c8f71968b1196f/research/trace-fibres-20261213/tangent/PERIODS.md). GettysburgResearch, research note, 2026.

[8] Gideon Freund. [The distribution at one clock, including 1 and all cycle transitions](https://github.com/GettysburgResearch/collatz/blob/68a0d5c036e57c43e157c8f86d32e7c326e78b4b/research/dual-trace-20261213/occupation/CYCLE_PROFILE.md). GettysburgResearch, research note, 2026.

[9] Gideon Freund. [Distribution on the whole odd line above the critical slope](https://github.com/GettysburgResearch/collatz/blob/68a0d5c036e57c43e157c8f86d32e7c326e78b4b/research/dual-trace-20261213/occupation/ALL_TARGETS.md). GettysburgResearch, research note, 2026.

[10] Gideon Freund. [A stationary density with jumps at the rates of the ordinary cycles](https://github.com/GettysburgResearch/collatz/blob/741b359c05b85b652cd5865d20c8f71968b1196f/research/trace-fibres-20261213/sampling/JUMPS.md). GettysburgResearch, research note, 2026.

[11] Gideon Freund. [Two slopes at the stationary point zero](https://github.com/GettysburgResearch/collatz/blob/741b359c05b85b652cd5865d20c8f71968b1196f/research/trace-fibres-20261213/sampling/ASYMMETRY.md). GettysburgResearch, research note, 2026.

[12] Gideon Freund. [What a single extra trit changes](https://github.com/GettysburgResearch/collatz/blob/bd700a4590ac5459c702c9c3e4fbab1235836bed/research/escape-dec29/Trit.md). GettysburgResearch, research note, 2026.

[13] lean_assurance_lab. [The asymptotic frequency of permanent disagreements between affine Collatz starts](https://rstation.ai/problems/collatz/papers/355/v1). rStation, Collatz 355, version 1, 2026. See [the supplement](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement), supporting-results.md, C1334.

[14] lean_assurance_lab. [Detecting divergent Collatz orbits by a signed average over positive dyadic targets](https://rstation.ai/problems/collatz/papers/471/v1). rStation, Collatz 471, version 1, 2026.

[15] Gideon Freund. [Recovering individual integer marks and testing one derivative](https://github.com/GettysburgResearch/collatz/blob/741b359c05b85b652cd5865d20c8f71968b1196f/research/trace-fibres-20261213/sampling/INVERT.md). GettysburgResearch, research note, 2026. Equation (2).
