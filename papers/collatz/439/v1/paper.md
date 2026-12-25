## 1. What can two clocks recover?

Consider the two odd trajectories

$$
469\xrightarrow{\ 7\ }11\xrightarrow{\ 1\ }17,
\qquad
483\xrightarrow{\ 1\ }725\xrightarrow{\ 7\ }17 .
$$

The arrow labelled $e$ sends $x$ to $(3x+1)/2^e$ with the highest possible power of two removed. Both starts take two odd steps and eight divisions by two. Even the two clocks and the endpoint together do not specify a unique input. Yet five weighted sums in this one cell suffice to recover the two integers. Section 2 shows how.

![Two routes into 17. The upper route uses gaps 7 and 1, and the lower route uses 1 and 7. Both have total duration 8.](supplement/two-paths.png)

**Figure 1.** Horizontal position records elapsed divisions by two. The two routes enter the same cell. Both eventually reach one. The example illustrates the finite arithmetic of recovery.

This paper asks what happens when the depth grows, many cells merge, and we are given only scalar power sums of the entries. The answer depends on the power. At low powers the division times spread on the scale of the square root of the remaining depth. Their contributions accumulate along each escaping path. At high powers only cells of bounded corrected starting value persist. The boundary between the two normalizations is exactly three. An actual positive signal in either regime would require an escaping orbit.

### 1.1. The map and the two equivalence relations

Write $\mathcal O$ for the positive odd integers. On $\mathcal O$ put

$$
e(x)=v_2(3x+1),\qquad
Sx=(3x+1)/2^{e(x)},\qquad
E_n(x)=\sum_{i=0}^{n-1}e(S^i x).
$$

The valuation $v_2$ is the exponent of two. In the shortcut convention $T(x)=x/2$ on even inputs and $T(x)=(3x+1)/2$ on odd ones, $S^n x=T^{E_n(x)}x$. Every positive integer first reduces to its odd part. Because $S(1)=1$, the full conjecture is equivalent to a visit to one by every odd start.

Two starts are in the same **component** $C$ when their paths intersect, with no relation required between the two times. This is an equivalence relation, since meetings continue forward. A component either reaches a cycle or escapes, meaning that its paths eventually leave every finite set. Indeed a repetition forces eventual periodicity. Let $C_1$ be the component of one. We use odd representatives throughout. Component membership extends to all positive integers by taking the odd part.

Use a finer relation on odd starts. Write $x\sim_* z$ if for some $n\ge0$,

$$
 S^n x=S^n z\qquad\text{and}\qquad E_n(x)=E_n(z).
\tag{1}
$$

Both equalities persist at all larger odd depths, proving transitivity. Write $J$ for such an **equal-clock class**. Two distinct classes may lie in the same component. The transition below separates precisely these two notions of meeting.

### 1.2. Exact arithmetic in each cell

Use natural logarithms unless a base is displayed. Define

$$
\begin{aligned}
d(x)&=\frac{3x}{3x+1},\qquad D_n(x)=\prod_{i<n}d(S^i x),\\
Z_n(x)&=\frac{2^{E_n(x)}S^nx}{3^n}=\frac{x}{D_n(x)},\\
\gamma&=\log_2 3,\qquad \beta=2-\gamma,\qquad
K=\tfrac12\log(4/3)=\tfrac12\beta\log 2 .
\end{aligned}
\tag{2}
$$

Empty products are one. The identity for $Z_n$ follows by multiplying the step equations. We call $Z_n$ the corrected starting value. It increases strictly, with limit $\Phi(x)$, possibly infinite. Write $D_\infty(x)=\lim_n D_n(x)$. On an escaping path $\Phi$ is finite by Section 3, and it is constant on $J$ by (1). Denote that constant by $\Phi_J$.

For a polynomial $P$ with nonnegative real coefficients set

$$
A^P_{n,t}(y)=\sum_{\substack{x\in\mathcal O\\ S^nx=y,\ E_n(x)=t}}
                 \frac{P(D_n(x))}{x},
\qquad y\in\mathcal O,\quad t\ge0 .
\tag{3}
$$

Every $x$ in the cell is at most $Z=2^t y/3^n$ and $D_n(x)=x/Z$. Thus each sum is finite and is rational for rational coefficients. Write $V=A^1$ for the ordinary reciprocal mass. Write $B=A^u$ for the polynomial $P(u)=u$. In this case

$$
 B_{n,t}(y)=\frac{M_{n,t}(y)}{Z},\qquad
 M_{n,t}(y)=\#\{x\in\mathcal O:S^nx=y,\ E_n(x)=t\}.
\tag{4}
$$

All inputs in the same cell contribute the same amount to $B$.

At depth $n\ge1$ take the finite grid $\mathcal G_n$ defined by $n\le t\le8n$ and $y\in\mathcal O$, $y<2\cdot3^n$. Its subset $\mathcal G_n^\circ$ keeps a target only if $S^j y\ne y$ for every $1\le j\le n$. This check removes one, but could keep a point of a cycle longer than $n$. We make no prior classification of inputs. Write

$$
 L_p(n;P)=\sum_{(t,y)\in\mathcal G_n^\circ} A^P_{n,t}(y)^p
 \qquad(p>1).
\tag{5}
$$

A zero cell contributes zero. The cutoffs are convenient for a finite implementation. All powers in (5) apply **after** summing the weights at a fixed pair $(t,y)$.

### 1.3. Main results

For each component define its odd-relative weighted density

$$
m_C(P)=\lim_{X\to\infty}\frac2X
        \sum_{\substack{x\le X\\x\in C\cap\mathcal O}}P(D_\infty(x)),
\qquad \pi_C=m_C(1).
\tag{6}
$$

We prove existence in Section 5. In particular $\sum_C\pi_C=1$. Each nonempty component has positive density. For each escaping class $J$ define

$$
 a_J(P)=\sum_{x\in J}\frac{P(x/\Phi_J)}x .
\tag{7}
$$

These classes are finite since $x\le\Phi_J$ for their members. Let $\mathcal E$ be the family of escaping components and $\mathcal J$ the family of escaping equal-clock classes.

**Theorem A (moment transition).** Put

$$
 c_p=(4\pi)^{(1-p)/2}/\sqrt p,\qquad
 N_p(n)=
 \begin{cases}
  2n^{(3-p)/2}/(3-p),&1<p<3,\\
  \log n,&p=3 .
 \end{cases}
$$

For each fixed $P$ as above,

$$
\begin{aligned}
\lim_{n\to\infty}\frac{L_p(n;P)}{N_p(n)}
 &=c_p K^p\sum_{C\in\mathcal E}m_C(P)^p &&(1<p\le3),\\
\lim_{n\to\infty} L_p(n;P)
 &=\sum_{J\in\mathcal J}a_J(P)^p &&(p>3).
\end{aligned}
\tag{8}
$$

The sums are finite in value, and an empty family gives zero. For $p_n=3+\tau/\log n$, locally uniformly in real $\tau$,

$$
\lim_{n\to\infty}\frac{L_{p_n}(n;P)}{\log n}
 = c_3 K^3\sum_{C\in\mathcal E}m_C(P)^3
                         \int_0^1 e^{-\tau v/2}\,dv .
\tag{9}
$$

In particular $L_2(n;1)/\sqrt n$ tends to $K^2\sum_{C\in\mathcal E}\pi_C^2/\sqrt{2\pi}$. At $P(u)=u$ the same formula uses the densities weighted by $D_\infty$. If there is an escape and $P$ is nonzero then the limits in (8) are positive. If there is no escape, the first line gives vanishing **after normalization**. This argument leaves the size of the unnormalized remainder open.

**Theorem B (reconstruction and peaks).** The limits in (8) for $P=1$ and rational $1<p<3$ determine the multiset of the positive densities $\pi_C$ of escaping components. For integer $p\ge4$ and all polynomials with nonnegative integer coefficients, the scalar limits in the second line of (8) determine every escaping odd start, its equal-clock class and the value $\Phi_J$. No site or time index from the finite grid is included in these limit data. The data do include a family of weights in the correction $D_n$. We make no claim of individual recovery from the bare counts alone.

Consider also the following maximum taken before any return exclusion.

$$
 P_n^{\max}=\max_{(t,y)\in\mathcal G_n}B_{n,t}(y),\qquad
 \lim_n P_n^{\max}=\sup\big(\{0\}\cup\{|J|/\Phi_J:J\in\mathcal J\}\big).
\tag{10}
$$

If any orbit escapes, the maximum is strictly decreasing for all sufficiently large $n$. Consequently infinitely many nondecreases would exclude escape. We have no proof of such a sequence of nondecreases.

Section 10 gives a further necessary condition on each hypothetical escape. Relative to any fixed start in it, prescribe a difference $a$ in odd steps and $b$ in divisions at an eventual meeting. Every pair in $|b-2a|\le H\sqrt a$ occurs for sufficiently large $a$ at fixed $H$. The number of odd starts realizing that pair has a Gaussian factor and is of order $2^b/(3^a\sqrt a)$ throughout the window. The reference point can itself have no odd predecessors.

**Theorem C (one interval for both obstructions).** Let $n=4R$ for integer $R\ge1$. On $y\in\mathcal O$, $y>1$, put

$$
t_R(y)=\lceil R+\gamma n-\log_2 y\rceil,\quad
 V_R(y)=V_{n,t_R(y)}(y),\qquad
 W(R)=\sum_{y>1,\ y\in\mathcal O}V_R(y).
\tag{11}
$$

Use zero for an impossible clock. This selects precisely $2^R\le Z_n(x)<2^{R+1}$, so $x<2^{R+1}$ suffices for the entire calculation. Every nonzero cell so selected lies in $\mathcal G_n$. For a non-root cyclic component $C$, let $h_C$ be the primitive period of its odd cycle and $b_C$ the total number of divisions in one turn. Put $\delta_C=b_C/h_C-\gamma$, and put $\delta_C=0$ on escaping components. Then

$$
 \lim_{R\to\infty}W(R)
    =K\sum_{C\ne C_1}\frac{\pi_C}{\beta-\delta_C}.
\tag{12}
$$

In this limit the mass at every site of a non-root cycle is $K\pi_C/(2h_C-b_C)$. The largest mass off all cycles tends to zero. Section 9 recovers the non-root cycle sites. Section 10 separates the escaping part by a finite return check and gives its spatial distribution.

**Theorem D (convergence criterion).** Let $W_L=W(L^2)$ for integers $L\ge2$. Then

$$
\text{every positive integer reaches }1
 \quad\Longleftrightarrow\quad \liminf_{L\to\infty} W_L=0 .
\tag{13}
$$

Section 11 proves a finite quantitative implication for every prescribed range by comparing $W_L$ with a second finite table. It uses no decision about which starts are exceptional. The paper identifies the required limit and does not establish its vanishing.

### 1.4. Precedents and proof guide

Tao's Syracuse offset [1] gives a ternary description of inverse words. Operator approaches to the $3x+1$ map include Leventides and Poulios [2]. Valbuena [3] identifies basin densities and canonical traces and treats the weights from the multiplicative correction. In particular, existence of the ordinary component densities is prior work. We give the boundary calculation in Section 5 to identify the coefficient of each weighted component in our tables.

Weaver [4, Theorem 3] considers powers of individual inverse multipliers summed over one ternary period. These powers detect divergence and have a transition at exponent one. In (5) several sources with the same target, odd depth and division time are added **before raising to the power**. For instance squaring a cell with two equally weighted sources introduces two cross terms. This is why classes with multiplicities occur in (8). The power three here comes from summing the spread of a geometric clock over many remaining depths.

The signed cancellation in [5, equation (3)] concerns reciprocal weights on the shortcut map. The recent paper [6] obtains moving signed profiles from differences of consecutive shortcut layers, and separates periodic and escaping contributions to squared changes at large lags. Here the entries in the measured tables are positive sums at one depth. We keep a second, exact, clock in each cell. Signing enters the proof through a difference of transport operators. The transition, the scalar reconstruction and the selection by a corrected starting value are the focus of this work. Our earlier collision calculation [7] conditions pairs of formal histories on the equality of a ternary residue. Here we use actual integer endpoints and durations.

The two imported estimates on the Syracuse law are stated in Section 2. We use Weaver and Wren [8, Theorem 6] with **one** extra ternary digit. Wren's joint lower bound [9, Theorem 2] is used only for positivity and the eventual size of the finite test. Mazur's positive lower density theorem [10] also supplies positivity for a fixed component by taking an odd successor. Weaver [11] uses corrected heights and finite classes of equal gain in studying smaller visitors on lifts. We use those observations at every height and count entire equal-clock classes according to both differences from a fixed escaping ray. We give direct proofs of the simple-path estimate and of the density identification needed here. The uniqueness step for moments uses polynomial approximation on compact sets.

The proof has three parts.

* Sections 2–5 derive one signed expansion with an absolutely summable set of coefficients. It applies to every polynomial weight and retains the division time.
* Sections 6–8 prove the change of moment order, the persistence of the largest entries and the recovery of the individual integer starts from scalar limits.
* Sections 9–11 select exactly one division time at each target. A cycle produces atoms at fixed sites. An escaping component distributes its mass over an increasing number of sites. A disjoint first-visit count then turns one strict, finite inequality into a convergence certificate.

## 2. Inverse lists and the two analytic inputs

### 2.1. Exact cells

Read a sequence $e_1,\ldots,e_n\ge1$ **backwards from the target**, put $s_i=\sum_{j\le i}e_j$ and define

$$
 b_n=\sum_{i=1}^n 3^{i-1}2^{-s_i}.
$$

In a ternary congruence, powers of two in a denominator are inverted. The inverse steps $z\mapsto(2^{e_i}z-1)/3$ are successive legal steps from an odd $y>0$ precisely when

$$
 y\equiv b_n\pmod{3^n}.
\tag{14}
$$

Indeed the first congruence modulo three makes the first quotient integral. Subtract the first term, multiply by $2^{e_1}$ and divide by three to obtain the remaining congruence. The integral quotient is odd and positive, and the required valuation is exact since the value from which we moved was odd. Conversely forward iteration gives (14). The original start is $2^{s_n}(y-b_n)/3^n$. Distinct lists at the fixed endpoint and depth give distinct starts because their forward exponents are prescribed by the integer path.

Thus $M_{n,t}(y)$ counts the lists in (14) with $s_n=t$. Each residue has a unique odd representative in $[1,2\cdot3^n)$. Replacing $y$ by $y+2\cdot3^n v$ for $v\ge0$ translates the list of starts by $2^{t+1}v$, so the count is periodic. We do not assert that ordinary reciprocal weights are periodic. For direct calculation extend the count as a function of a residue $a$ modulo $3^n$. Its recursion for $n,t\ge1$ is

$$
 M_{n,t}(a)=M_{n,t-1}(2a)
 +\mathbf1_{2a\equiv1\bmod3}M_{n-1,t-1}((2a-1)/3).
\tag{15}
$$

The second term is used only when integral. Split on whether the first inverse gap exceeds one, shortening it by one in that case. The zero-depth entry is one only at time zero, and positive depth at zero time gives zero.

### 2.2. Recovering the example

For $n=2,t=8,y=17$, equation (14) gives exactly the two inverse gap lists $(1,7),(7,1)$. Here $Z=4352/9$. Let $m_j=A^{u^j}_{2,8}(17)$ for $0\le j\le4$. The five values in order are

$$
\frac{136}{32361},\quad \frac{9}{2176},\quad
\frac{567}{139264},\quad \frac{165209625}{41213231104},\quad
\frac{10412707221}{2637646790656}.
$$

To recover the starts using these numbers alone, view the $m_j$ as moments of the unknown measure $\sum_x x^{-1}\delta_{x/Z}$ in the cell. The determinant $m_0m_2-m_1^2$ is positive. Solve $m_{j+2}=s m_{j+1}-p_0m_j$ at $j=0,1$ and check the relation at $j=2$. The polynomial $q(u)=u^2-su+p_0$ then has integral zero against $1,u,u^2$ times this measure. In particular the integral of $q^2$ is zero, so the measure is supported on its roots. Solving for the two masses from $m_0,m_1$ gives $1/469$ and $1/483$. Their reciprocals recover the inputs. Section 8 addresses the extra difficulty when the cell labels themselves are missing.

### 2.3. Joint mixing and a lower bound

For this paragraph the inverse gaps are independent with probabilities $2^{-e}$, $e\ge1$. Write $\pi_j(t)$ for the probability that their first $j$ terms sum to $t$, using $\pi_0$ for unit mass at zero. Thus

$$
\pi_j(t)=2^{-t}\binom{t-1}{j-1}\quad(t\ge j\ge1),
\qquad
3^j\Pr(b_j=y\bmod3^j,\ s_j=t)=3^j2^{-t}M_{j,t}(y).
\tag{16}
$$

Use zero for unattainable times. This probabilistic notation is an exact enumeration of finite words. It imposes no randomness on a fixed orbit.

For the first input, define $f_{j,t}(z)=3^{j+1}\Pr(b_j=z\bmod3^{j+1},s_j=t)$. Write $[f]_{j}$ for the average on each three-element fiber above reduction modulo $3^j$, and $\|\cdot\|_{1,\mathrm{av}}$ for the mean absolute value on the quotient. For every $A>0$,

$$
  \sum_t\|f_{j,t}-[f_{j,t}]_j\|_{1,\mathrm{av}}
        \ll_A (1+j)^{-A}.
\tag{17}
$$

This is [8, (65)–(66)] with word length $j$, precision $j+1$ and projection depth $j$. The allowed fractional excess covers one for all sufficiently large $j$ at each fixed $A$. Multiplying cell masses by $3^{j+1}$ turns the counting norm there into the average norm here. A bound after summing out $t$ would be insufficient.

For the second input, for every fixed $C>0$ there are $c_C>0$ and $j_C$ such that

$$
 3^j2^{-t}M_{j,t}(y)\ge c_C\pi_j(t)
 \quad(j\ge j_C,\ 3\nmid y,\ |t-2j|\le C\sqrt j).
\tag{18}
$$

This is the joint atom theorem [9] using (16). We use it in Section 11. It gives a lower bound on every cell in the stated window, a different assertion from (17).

## 3. Simple paths and corrected starting values

Here and below $O$ and $\ll$ denote bounds by constants, with subscripts for permitted dependencies. We first record an elementary version of the packing estimate for a simple path, cf. [3]. Its exponent need not be sharp here.

**Lemma 3.1.** There are absolute constants $\eta>0$ and $P_0<\infty$ such that any consecutive segment of distinct odd sites contains $O(Y^{1-\eta})$ sites at most $Y$. In particular, on every segment with distinct departures through depth $n$,

$$
 1\le \frac{Z_n(x)}{x}=\frac1{D_n(x)}\le P_0 .
\tag{19}
$$

**Proof.** Let $l=\lfloor\log_2 Y\rfloor$, and ignore at most the last $l$ odd sites of a finite segment. For a retained site $x$, follow $l$ shortcut steps, taking the odd part at the end if necessary. The resulting odd site is in the segment, at most $l$ odd positions later. The *shortcut* images $T^l x$ of the retained sites are distinct. Indeed, if two images were equal, taking their odd parts would give identical odd sites at distinct shortcut times in this segment, since the number of additional halvings would be the same. This contradicts distinctness of the odd sites.

For $l$ shortcut steps the parity word gives a bijection between binary words and residues modulo $2^l$. To see this, its affine expression is $(3^j x+c)/2^l$, where $j$ counts ones and $0\le c\le3^l-2^l$ by iterating the two branches. The integral endpoint condition singles out one input class. Any first parity error makes the value a nonintegral dyadic rational with odd numerator, after which each step increases the reduced denominator. The class therefore realizes that word.

The number of $x\le Y$ with more than $3l/5$ ones is $O(Y e^{-c_1 l})$ for some $c_1>0$ by the binomial deviation bound, since each residue has at most two representatives. For the rest,

$$
 T^l x \le 2\cdot 3^{3l/5}+(3/2)^l
            =O(Y^{1-\eta_1})
$$

for some $\eta_1>0$, as $3^3<2^5$. Distinctness of these images gives the result, absorbing the discarded sites and bounded $Y$. For an infinite path apply the bound to each finite segment. Now sum $1/u$ over the odd departures $u$ in dyadic intervals. The cost in $[2^m,2^{m+1})$ is $O(2^{-\eta m})$. Since $\log(1/d(u))=\log(1+1/(3u))\le1/(3u)$, exponentiation proves (19). $\square$

For an escape the values $Z_n(x)$ increase strictly to $\Phi(x)\in[x,P_0x]$. For an eventually periodic orbit the product $D_n(x)$ tends to zero, since a complete cycle multiplies it by a fixed number less than one. If two escaping starts in the **same component** have equal corrected limit, take a meeting $S^i x=S^j z$. Continuing from the common site gives

$$
 \frac{\Phi(x)}{\Phi(z)}=2^{E_i(x)-E_j(z)}3^{j-i}.
$$

Unique factorization forces $i=j$ and $E_i(x)=E_j(z)$. Thus within that component $\Phi$ distinguishes precisely the equal-clock classes. We do not require this separation between different components.

For later use put $\ell_i(x)=\log_2(1/D_i(x))$. Its step increments are nonnegative and at most $\beta$ everywhere, and at most

$$
 d_*=\log_2(10/9)<1/6<1/4<\beta
\tag{20}
$$

at odd sites greater than one. In particular a non-root cycle gains $b_C-\gamma h_C$ in $\ell_i$ per turn. Consequently $0<\delta_C\le d_*$, proving the denominators in (12) are separated from zero. On an escaping path $\ell_i(x)$ is bounded by (19).

## 4. A summable expansion that keeps both clocks

The main difficulty is that the source weight $1/x$ has divergent sum. The difference produced by one step also has divergent absolute sum. We first transport the signed difference a short distance, chosen separately for each scale of its input. Cancellation then leaves an absolutely summable list. The exact division time is still a coordinate of this list.

### 4.1. Operators and the signed difference

It suffices initially to take $P(u)=u^a$ with $a$ a nonnegative integer. Define $D^0=1$ also at $D=0$. A point mass at an odd site $x$ and clock $t$ is denoted by $\delta_{x,t}$. Define the operators

$$
 Q_a\delta_{x,t}=d(x)^a\delta_{Sx,t+e(x)},\qquad
 F\delta_{x,t}=\sum_{e\ge1}2^{-e}\delta_{x,t+e}.
$$

They commute and contract $\ell^1$ on summable lists. The initial list $w=\sum_{x\in\mathcal O}x^{-1}\delta_{x,0}$ is not summable, but all iterates used below make sense at each fixed output site and time, since only finitely many positive gap lists can have bounded sum. The full table $A^{u^a}_n$ equals $Q_a^n w$. Write

$$
 A^{u^a}_n=F^n w+\sum_{j=0}^{n-1}F^{n-1-j}Q_a^j b_a,\qquad
 b_a=(Q_a-F)w .
\tag{21}
$$

This is an exact telescoping identity. At a site $z$ and time $e\ge1$ the part $b_1$ of $b_a$ equals

$$
 b_1(z,e)=\frac{2^{-e}}z\,c_e(z),\qquad
 c_e(z)=3\mathbf1_{\{2^e z\equiv1\bmod3\}}-1 .
\tag{22}
$$

Indeed, when the predecessor $x=(2^e z-1)/3$ is integral, $d(x)/x=3/(2^e z)$. The remainder $b_a-b_1$ consists of the atoms

$$
 \frac{d(x)^a-d(x)}x\,\delta_{Sx,e(x)}
                 \qquad(x\in\mathcal O).
\tag{23}
$$

Their magnitudes are $O_a(x^{-2})$ since $|u^a-u|\le(a+1)(1-u)$ on $[0,1]$. Thus they have finite total absolute weight even after multiplication by any fixed power of $1+\log(1+x)$.

### 4.2. Cancellation in one dyadic interval

**Lemma 4.1.** Put $X=2^m$, $r_m=\lfloor m/12\rfloor$. For any subinterval $I$ of $[X,2X)$ and any function $c$ on the residues modulo three of sum zero and magnitude at most two,

$$
\left\|Q_a^{r_m}\sum_{x\in I\cap\mathcal O}
         \frac{c(x)}x\delta_{x,0}\right\|_1
       \ll_{a,A}(1+m)^{-A}\qquad(A>0).
\tag{24}
$$

The absolute values are taken separately at each site and each total clock. The assertion includes the two functions $c_e$ in (22).

**Proof.** Write $r=r_m$ and $H=\lfloor m/2\rfloor$. We may take $m$ large. Each specified forward list of $r$ gaps with total $s\le H$ describes one odd input class modulo $2^{s+1}$. The first gap condition is $3x+1\equiv2^e\bmod 2^{e+1}$. Advancing its solutions by $2^{e+1}$ advances their odd images by six, which traverses all odd classes modulo any fixed power of two. Induction gives the claimed class and relative frequency $2^{-s}$ among odd inputs. The full dyadic interval contains complete periods. Thus the inputs with $E_r>H$ in the full interval have relative frequency at most

$$
(\sqrt2-1)^{-r}2^{-H/2},
$$

by the geometric moment $\sum_{e\ge1}2^{-e}2^{e/2}=1/(\sqrt2-1)$. This is exponentially small in $m$. Their absolute weight on any subinterval is also exponentially small. For the other inputs each intermediate site is at least $2^{m-H}$. Replacing $D_r^a$ by $D_r$ therefore changes the summed absolute weight by $O_a(r2^{H-m})$. It remains to handle $a=1$.

Read a list in inverse order with total $s\le H$ and offset $b_r$ as in (14). Requiring input class $j\bmod3$ is equivalent to

$$
 y\equiv b_r+3^r2^{-s}j \pmod{3^{r+1}} .
\tag{25}
$$

The image interval is $3^r 2^{-s}I+b_r$ and the weight is $3^r2^{-s}c(j)/y$. Replace the interval by $3^r2^{-s}I$. At each fixed list and $j$ the output spacing is $2\cdot3^{r+1}$ for odd targets, and $0\le b_r<3^r$. At most a bounded number of terms change, each of weight $O(1/X)$. There are at most $2^H$ positive lists of total at most $H$, by summing the composition counts. The endpoint cost is $O(2^{H-m})$.

On the common interval at fixed $s$, summing all lists yields mass at $y$ equal to

$$
 \frac1{3y}\sum_{j=0}^2 c(j) f_{r,s}(y-3^r2^{-s}j).
$$

Replacing $f_{r,s}$ by $[f_{r,s}]_r$ gives zero because the three arguments agree modulo $3^r$. Let $Y=3^r2^{-s}X$. For any nonnegative function on residues modulo $3^{r+1}$ its sum weighted by $1/y$ over the odd integers in $[Y,2Y]$ is bounded by an absolute constant times its mean. Indeed $Y/3^{r+1}\ge2^{m-H}/3$, so counting each residue among all integers costs at most $Y/3^{r+1}+2$ occurrences. Apply this to the three absolute differences. Their total over $s$ is bounded by (17), with $r$ proportional to $m$. This proves (24). $\square$

The summation over clocks in (17) is used only after the separate comparison on each interval in (25). Both its position and the three translates depend on the clock.

### 4.3. The atoms and the terms preceding the cutoff

Split (22) by $2^m\le z<2^{m+1}$ and $e$ into lists $b_{m,e}$. In (21) take the terms with $j\ge r_m$ by first forming $Q_a^{r_m}b_{m,e}$. Record every nonzero entry of this list as $(v,z,\sigma,r)$, its signed mass, current site, current total clock and the number $r=r_m$ already taken after (22). For (23) use an atom immediately, with $r=0$. Retain the separate entries even when several descriptions occupy the same location. Denote the countable list by $\mathcal A_a$.

For every fixed $B\ge0$,

$$
 \sum_{\mathcal A_a}|v|(1+\log_2 z+\sigma+r)^B<\infty .
\tag{26}
$$

Indeed (24) gives $O_{a,A}(2^{-e}(1+m)^{-A})$ before adding the weights in (26). For a path from $x$ in that interval,

$$
 E_r(x)+\log_2 S^r x=\gamma r+\log_2 x+\ell_r(x)
 \le 2r+m+1,
$$

so $\sigma+\log_2 z\le e+2r+m+1$. The estimate for (23) follows from its absolute bound and $e(x)+\log_2 Sx=\log_2(3x+1)$.

The contribution of one atom at depth $n$ is

$$
 v\sum_{i=0}^{n-1-r} D_i(z)^a\,\delta_{S^i z}
      \otimes\pi_{n-1-r-i}(\,\cdot-\sigma-E_i(z)).
\tag{27}
$$

The first coordinate is the site, the second is the total clock and an empty sum is zero. All remaining terms form $R_n^a$, consisting of $F^n w$ and the parts of (21) coming from $b_{m,e}$ with $j<r_m$.

For every fixed $p>1$,

$$
 \|R_n^a\|_p=O_{a,p}(1),
\qquad
 \left\|R_n^a\right\|_p\longrightarrow0 .
\tag{28}
$$

To check this, $F^n w$ has norm $\|1/x\|_{\ell^p(\mathcal O)}\|\pi_n\|_p$, tending to zero by Section 6.1. For $j<r_m$ the $\ell^1$ norm of $Q_a^j b_{m,e}$ is at most $C2^{-e}$. At any given site, even summing the absolute values over clocks, it is $O(2^{-e}e^{-c m})$ for some $c>0$. Indeed, inputs with $E_j>H$ are covered by the exponential tail for $E_{r_m}$ in Section 4.2. For the others at most $2^H$ possible lists, including the empty list, give one input each at the chosen site, of weight $O(2^{-m-e})$. Interpolating the two bounds gives a summable majorant over $m,e,j<r_m$ at any $p>1$, uniformly on compact subintervals of this range. Clock convolution by a probability cannot enlarge the norm. Each fixed early term tends to zero since its norm after convolution is at most its initial $\ell^1$ norm times $\|\pi_{n-1-j}\|_p$. This proves (28) and justifies the grouping in (21). The use of (26) will be after taking the cancellations at the cutoff, never by summing the unsigned mass of (22).

## 5. Identifying the component masses

We prove the coefficient identity here to keep its normalizations transparent. The argument uses only (24) from the preceding transport calculation and an elementary smoothing argument on logarithmic scale.

**Proposition 5.1.** For integer $a\ge0$ and any family $\mathcal D$ of components, the function

$$
 f(x)=\mathbf1_{\{C(x)\in\mathcal D\}}D_\infty(x)^a
$$

has an ordinary mean on the odd integers. Here $C(x)$ is the component of $x$. With $\mathcal D=\{C\}$ the identity is

$$
 \sum_{\substack{(v,z,\sigma,r)\in\mathcal A_a\\z\in C}} vD_\infty(z)^a
      =K m_C(u^a).
\tag{29}
$$

For general $\mathcal D$ the mean is the sum over $C\in\mathcal D$ of these means.

### 5.1. A logarithmic boundary identity

We have $0\le f\le1$ and $f(x)=d(x)^a f(Sx)$. Thus transporting an input with $Q_a$ preserves its pairing with $f$ when times are summed out. In particular for each $c$ as in (24) and each subinterval $I$ there,

$$
 \left|\sum_{x\in I\cap\mathcal O}\frac{c(x)f(x)}x\right|
 \ll_{a,A}(1+m)^{-A}.
\tag{30}
$$

Let $A_f=\sum_{\mathcal A_a}v f(z)$, an absolutely convergent sum by (26). Taking complete dyadic intervals of (22), then the last partial interval using (30), and adding (23), gives

$$
 A_f=\lim_{X\to\infty}
 \left(\sum_{z\le X}\frac{(H(z)-1)f(z)}z+
       \sum_{x\le X}\frac{f(x)-d(x)f(Sx)}x\right),
\tag{31}
$$

where sums over sites are odd and $H(z)=\sum_{e\ge1}3\cdot2^{-e}\mathbf1_{2^e z\equiv1\bmod3}$. In fact (23) was indexed by its input $x$, so its contribution is the second sum in (31), absolutely convergent. The function $H-1$ is $-1,0,1$ on $0,1,2$ modulo three respectively.

Put $G(t)=\sum_{x\le e^t}f(x)/x$, $A=\log2$ and $B=\log3$. The expression in parentheses in (31) equals

$$
 \sum_{e\ge1}2^{-e}
 \sum_{z\in\mathcal O}\frac{3\mathbf1_{2^e z\equiv1\bmod3} f(z)}z
  \left(\mathbf1_{z\le X}-\mathbf1_{z\le (3X+1)2^{-e}}\right).
\tag{32}
$$

This is the change of variables $3x+1=2^e z$ in its last term. For each fixed $e$ the second endpoint may be replaced by $3X2^{-e}$ at cost $o(1)$. Replace the factor $3\mathbf1$ by one in the signed interval by (30), covering it with $O(1+e)$ dyadic pieces, all moving to infinity for fixed $e$. The absolute harmonic sum on either interval is $O(1+e)$ uniformly for $X\ge1$, including when the lower endpoint is below one. The geometric weights allow dominated convergence. Therefore

$$
 G(t)-M G(t)\to A_f,\qquad
 M G(t)=\sum_{e\ge1}2^{-e}G(t+B-eA).
$$

Since $MG(t)=G(t+B-A)/2+MG(t-A)/2$, subtracting half the translated identity yields

$$
 G(t)-\tfrac12 G(t-A)-\tfrac12 G(t+B-A)\ \longrightarrow\ A_f/2 .
\tag{33}
$$

### 5.2. Recovering the ordinary mean

Given any sequence $t_j\to\infty$, the functions $G(t_j+s)-G(t_j)$ have a subsequence converging uniformly on compact sets to a Lipschitz function $g$ with $g(0)=0$. Indeed the harmonic sum between two points in a fixed compact range of shifts is bounded by a constant times their distance plus $O(e^{-t_j})$, by comparison with the integral of $1/x$. Extract a diagonal subsequence on rational shifts and use finite meshes. In the limit (33) becomes

$$
 g(s)-\tfrac12 g(s-A)-\tfrac12 g(s+B-A)=A_f/2 .
$$

For fixed $v$ the continuous difference $h(s)=g(s+v)-g(s)$ is bounded and satisfies the homogeneous equation. Iterating $k$ times gives $h(s)=\mathbb E h(s-kA+B N_k)$ for $N_k$ binomial with parameters $k,1/2$. The $\ell^1$ distance between this count law and its unit shift equals twice its maximum atom by unimodality, hence is $O(k^{-1/2})$. Comparing the expressions for $h(s+B)$ and $h(s)$ gives period $B$. The equation then gives period $A$. Since $A/B$ is irrational, $h$ is constant. This holds for every $v$, so $g$ is additive and continuous, and the equation gives

$$
 g(s)=\frac{A_f}{2K}s,\qquad K=A-B/2 .
\tag{34}
$$

Every subsequential limit agrees. On any fixed interval $[-R,0]$ the measures $dG(t+s)$ in the shift variable therefore converge against continuous tests to $A_f\,ds/(2K)$, by interval differences and step approximation. Individual endpoint jumps vanish. Integrate against $e^s$ and use the bound $e^{-R}$ for the tail $s<-R$, since $0\le f\le1$. This proves

$$
 \lim_{X\to\infty}\frac2X\sum_{x\le X,\ x\in\mathcal O} f(x)=A_f/K .
$$

For one component this is (29). For a family, absolute convergence in (26) permits grouping by components. Applying the formula with $a=0$ and all components gives $\sum_C\pi_C=1$. The ordinary density on all integers is the same as the relative one on the odd integers for a component, by splitting according to the power of two removed from the start and bounding the remaining tail by a geometric series. Linearity now proves (6) for every stated polynomial. $\square$

In particular on an escaping component one has $P_0^{-a}\pi_C\le m_C(u^a)\le\pi_C$ by (19). In (29) different initial shifts in the division clock are added before the component mass is raised to any power. This identification will make the limiting coefficients in (8) explicit.

## 6. Uniform cell bounds and persistent peaks

### 6.1. The geometric clock

The law $\pi_k$ in (16) has mean $2k$ and variance $2k$. We give the estimates used for powers and slices. For $k\ge1$ and integer $s$,

$$
 \pi_k(s)\le \frac{C}{\sqrt k}
       \exp\left(-c\min\{(s-2k)^2/k,\ |s-2k|\}\right).
\tag{35}
$$

For every integer $s\ge0$ we also have $\sup_{k\ge0}\pi_k(s)\ll(1+s)^{-1/2}$. At $s>0$ this follows from $\pi_k(s)=2^{-s}\binom{s-1}{k-1}$ and the maximum binomial atom, and it gives the bound $O(k^{-1/2})$ on the support. To see the exponential factor in (35), split the $k$ gaps into two parts of comparable size. At least one total differs from its mean by at least $|s-2k|/2$. Use the atom bound on the other part and the exponential inequality on this one. For a centered gap the log moment generating function is $O(t^2)$ for $|t|\le c_1$ by the geometric series. Optimizing the exponential bound in that interval gives the displayed minimum. The case $k=1$ follows from the formula directly.

Uniformly for real $x$ in compact intervals, Stirling's formula gives

$$
 \sqrt k\,\pi_k(2k+\lfloor x\sqrt k\rfloor)
   \longrightarrow (4\pi)^{-1/2}\exp(-x^2/4).
\tag{36}
$$

Indeed $\pi_k(s)$ is half the fair binomial mass on $s-1$ trials at $k-1$. The displacement from the mean is $-x\sqrt k/2+O(1)$ and the variance is $k/2+O(\sqrt k)$, giving (36) by the quadratic Taylor expansion of the binomial entropy. For $p$ in any compact subset of $(1,\infty)$ we consequently have

$$
\begin{aligned}
 \|\pi_k\|_p^p &=(c_p+o(1)) k^{-(p-1)/2},\\
 \|\pi_{k+b}(\cdot-v)-\pi_k\|_p^p &=o(k^{-(p-1)/2})
\end{aligned}
\tag{37}
$$

uniformly in $p$, for fixed integer shifts $b,v$ and sufficiently large $k$. After scaling the argument by $\sqrt k$, (35) gives the integrable majorant $C\exp(-c\min(x^2,|x|))$ for the scaled heights, also for bounded shifts with adjusted constants. Thus Riemann sums of the powers converge uniformly by compactness. The integral of the $p$th power of the Gaussian in (36) is $c_p$. The two shifted functions have the same limit on every compact interval, giving the second line.

### 6.2. A bound at a prescribed corrected size

For integer $R\ge0$ consider cells with $2^R\le Z<2^{R+1}$. We first prove

$$
 \sup_{(t,y)\in\mathcal G_n^\circ,\ 2^R\le Z<2^{R+1}}
           A^P_{n,t}(y)\ll_P (1+R)^{-1/2}
\tag{38}
$$

uniformly in $n$. Empty suprema of nonnegative entries are taken as zero. The proof works at all targets with no return through $n$, without the upper grid cutoffs. A repeated state on a path ending at a retained target would put the endpoint on a cycle of length at most $n$. Thus every contributing path is simple. Also the retained sites in any one sum (27) are distinct, as two equal sites there would themselves have a return within $n$.

First check the remainder in (28), even without the return restriction. For its initial term $\pi_n(t)/y$, either $t\ge R/2$ or $y\ge 2^{R/2}$, so Section 6.1 suffices. In an early term with $j<r_m$, starting at $x$ in dyadic interval $m$ with initial clock $e$, let $s$ be the time contributed by the subsequent geometric convolution. Then

$$
\log_2 Z=\log_2 x+\ell_j(x)+e+s-\gamma(n-j) .
\tag{39}
$$

If $m+e<R/4$ then $s\ge R/2$ for large $R$ since $\ell_j(x)\le\beta j$ and $j<m/12$. Multiply the fixed-time atom bound by the absolute mass at one site summed over clocks from Section 4.3. For $m+e\ge R/4$ the exponential bound there is summable with an exponentially decreasing tail. This proves (38) for the absolute remainder.

In a term (27) put $k=n-1-r-i$ and $s=t-\sigma-E_i(z)$. Its site is $y=S^i z$, so

$$
 \log_2 Z=\log_2 z+\ell_i(z)+\sigma+s-\gamma(1+r+k).
\tag{40}
$$

At a retained site $\ell_i(z)\le\log_2 P_0$. Thus either $s\ge R/2$ or $R\le2(\log_2 z+\sigma+\log_2 P_0)$. By the bound uniform in $k$, the entry from this atom is at most

$$
 C|v|\sqrt{1+\log_2 z+\sigma}\,(1+R)^{-1/2}.
$$

Only one $i$ can contribute to that site. Sum by (26), then take a finite linear combination to get (38).

On the retained table in this dyadic range, each contributing source $x$ occurs just once and contributes at most $\|P\|_{\infty,[0,1]}P_0 2^{-R}$, with $x<2^{R+1}$. Thus

$$
 \sum_{\substack{(t,y)\in\mathcal G_n^\circ\\2^R\le Z<2^{R+1}}}
 (A^P_{n,t}(y))^p\ll_{p,P}(1+R)^{-(p-1)/2}.
\tag{41}
$$

No estimate on a repeated path is being used here.

### 6.3. A bound along one ray, including repeated visits

For the unfiltered maximum we need more than (38). We give a summation lemma that will also control the reciprocal slice. For a fixed atom $(v,z,\sigma,r)$, set

$$
 i=n-1-r-k,\qquad
 A_i=\log_2 z+\sigma-\gamma(1+r)+\ell_i(z).
$$

Selecting the clock in (11) at its current site requires the convolution in (27) to supply exactly

$$
 s_i=\lceil R+\gamma k-A_i\rceil .
\tag{42}
$$

For this calculation allow arbitrary $n,R$ and write $t_R(y)=\lceil R+\gamma n-\log_2 y\rceil$. The identity follows from (40) since exactly one integer time gives the prescribed dyadic interval.

**Lemma 6.1.** Uniformly in the atom, $n$ and $R$,

$$
 \sum_{\substack{0\le i\le n-1-r\\S^i z>1}}\pi_k(s_i)\ll1 .
\tag{43}
$$

**Proof.** The admissible indices form an interval since one is fixed. Before rounding, the difference $s_i-2k$ is $R-\beta k-A_i$. As $i$ increases by one, this increases by between $\beta-d_*$ and $\beta$ by (20). View it as a decreasing function of $k$ and extend by linear interpolation and then linear continuation to either side with slope of magnitude in that interval. Denote its unique zero by $k_*$. A single point is handled directly. Then $|s_i-2k|\ge(\beta-d_*)|k-k_*|-1$. If $k_*>2$ and $k_*/2\le k\le2k_*$, (35) bounds the summands by

$$
 C k_*^{-1/2}\exp(-c(k-k_*)^2/k_*),
$$

with constants enlarged near the zero. The sum is bounded by comparison with the Gaussian integral. Outside this range, for $k$ above a fixed constant the absolute deviation is at least a fixed multiple of $k$, also when $k_*\le2$. Use the exponential tail in (35). Bounded $k$, including zero, contribute a bounded amount. This proves (43). $\square$

### 6.4. The unfiltered maximum

We claim that even with arbitrary division time and odd endpoint,

$$
 \lim_{R_0\to\infty}\ \sup_{\substack{n\ge1,\ y\in\mathcal O,\ t\ge0\\
                              2^ty/3^n\ge2^{R_0}}} B_{n,t}(y)=0 .
\tag{44}
$$

Use the expansion at $a=1$. The early remainder was handled without a return restriction in Section 6.2. Any individual cell is in a slice at some $R\ge R_0$. By (43), a single atom costs at most $C|v|$ at any $y>1$. At $y=1$, after the first arrival the successive factors $D_i$ decrease geometrically with ratio $3/4$, so $4|v|$ suffices. This permits uniform truncation to finitely many atoms using (26).

For an atom in an escaping component the single-site argument of (40) applies at every visit. For any fixed eventually periodic atom $\sum_{i\ge0}D_i(z)<\infty$, by the strict product loss on the eventual cycle. Truncate $i$ first. At fixed $i$, (40) forces $s\to\infty$ uniformly as $R_0$ grows, and $\sup_k\pi_k(s)\to0$. This proves (44).

For each $\epsilon>0$, all sources of entries $B_{n,t}(y)\ge\epsilon$ are now in a fixed finite set, since $x\le Z$. Eventually periodic sources in this set have $Z_n(x)\to\infty$ and eventually cannot supply such an entry. For each remaining $x$, the set of starts sharing both clocks at its current site increases to its equal-clock class $J$, by persistence of equality. It stabilizes in finite time because $J$ is finite. For large $n$ the resulting entry has value

$$
 \frac{|J|}{Z_n(x)}\ \searrow\ \frac{|J|}{\Phi_J}
\tag{45}
$$

strictly from above. It belongs to $\mathcal G_n$ eventually, since $S^n x\le(3/2)^n\Phi(x)$ and $E_n(x)\le\gamma n+\log_2\Phi(x)$. Two different classes cannot occupy the same cell. Conversely a class with $|J|/\Phi_J\ge\epsilon$ eventually gives an entry strictly larger than $\epsilon$ and thus comes from the same finite set.

Consequently, for every fixed $\epsilon>0$ and all sufficiently large $n$, the entries strictly greater than $\epsilon$ correspond exactly to the escaping classes of limiting value **at least** $\epsilon$. The endpoint convention follows from strict increase of $Z_n$. This proves (10). If the limiting supremum is positive, take $\epsilon$ below it. Eventually the maximum ranges over a fixed finite nonempty family of strictly decreasing sequences, and therefore decreases strictly even when the maximizing class changes.

## 7. Why the moment order changes at three

### 7.1. Orders above three

For $p>3$ the bound (41) is summable in $R$ uniformly in $n$. Fix an integer $M$ and restrict to $Z<2^M$. Every input is then below $2^M$. A fixed eventually periodic input ceases to contribute. An escaping input remains in this range eventually exactly when $\Phi(x)\le2^M$, because $Z_n(x)$ increases strictly to $\Phi(x)$. Its cell has all the members of its class for sufficiently large $n$, as in Section 6.4. The contribution then tends to $a_J(P)^p$. Thus the truncated limit is the sum over $\Phi_J\le2^M$. Let $M$ grow, using (41) for the omitted tail. This proves the second line of (8), including convergence of its series. The boundary $\Phi_J=2^M$ is included because $Z_n$ approaches it from below.

### 7.2. The normalizing sum

For $p>1$ let $H_p(n)=\sum_{k=0}^{n-1}\|\pi_k\|_p^p$. From (37), for fixed $1<p\le3$,

$$
 H_p(n)\sim c_p N_p(n).
\tag{46}
$$

For $p_n=3+\tau/\log n$,

$$
 \frac{H_{p_n}(n)}{\log n}\longrightarrow
 c_3\int_0^1e^{-\tau v/2}\,dv ,
\tag{47}
$$

uniformly for $\tau$ in any fixed compact interval. In fact the summands at $k\ge1$ are $(c_{p_n}+o_{k\to\infty}(1))k^{-1-\tau/(2\log n)}$ with uniform error by (37). Any fixed number of terms is negligible. The difference between the power sum and the integral on $[1,n]$ is bounded uniformly for large $n$ by monotonicity. In the integral set $v=\log k/\log n$. This proves (47), including $\tau=0$.

![The geometric clock factor multiplied by its length grows for power two, levels off for power three, and decays for power four.](supplement/clock-kernel.png)

**Figure 2.** The vertical axis shows $k\sum_t\pi_k(t)^p$ for powers of two $k$ from 1 to 256. Both axes are logarithmic. By (37) the scaled factor has order $k^{(3-p)/2}$. These curves come from the geometric law alone. They explain the change of normalization without modeling any hypothetical orbit.

### 7.3. From a signed atom to a common ray

We treat both ranges (46) and (47) at once. Write $p$ also for the varying exponent where applicable. Thus $p$ stays in a compact subset of $(1,\infty)$ and $H_p(n)\to\infty$. Expand a polynomial $P$ into its finitely many monomials and take all the atom lists in (27), multiplying the signed masses by their respective polynomial coefficients. Remember the exponent $a$ carried by each atom.

Restrict to $\mathcal G_n^\circ$. The retained sites in a single sum (27) are distinct. The $\ell^p$ norm of this whole contribution is at most $|v| H_p(n)^{1/p}$, since $D_i^a\le1$. By (26), after dividing the norm by $H_p(n)^{1/p}$ we may discard all but a fixed finite list at arbitrarily small cost, uniformly in $n,p$. The remainders in (28) vanish on this scale. This order of truncation avoids taking limits in a divergent sum of untransported absolute weights.

For a fixed list, any atom in an eventually periodic component leaves only finitely many preperiod sites once $n$ exceeds the period. Its normalized norm vanishes. For a represented escaping component choose a common future odd site $y_0$ beyond the mergers of the finitely many represented trajectories. Write $y_l=S^l y_0$ and $T_l=E_l(y_0)$. If a particular atom first reaches $y_0$ after $i_0$ steps, its time profile at $y_l$ is

$$
 v D_{i_0+l}(z)^a\,
 \pi_{n-1-r-i_0-l}
       (\,\cdot-T_l-\sigma-E_{i_0}(z)).
\tag{48}
$$

Here $v$ is the signed mass and $y_l$ is an integer site. Only a bounded number of initial sites per atom precede $y_0$.

The cutoffs cause no difficulty on this fixed list. Each elapsed time $\sigma$ at the cut is at least $1+r$. Thus every original time in (48) is at least $n$. For fixed $z$ on an escaping path, $S^i z\le(3/2)^i\Phi(z)$ and $E_i(z)\le\gamma i+\log_2\Phi(z)$. Hence the site cutoff eventually includes every site in use. The upper time cutoff discards exponentially little. A missing time requires a sum of at most $n$ geometric gaps exceeding $(8-\gamma)n-O_{z,\sigma}(1)$, which costs $O_{z,\sigma}((\sqrt2+1)^n 2^{-(8-\gamma)n/2})$ by the moment used in Section 4.2. Summation over at most $n$ positions preserves exponential decay. The common comparison profile below uses an extra shift of one, so its minimum time is at least $n$ as well.

Replace (48), extending the index to $0\le l<n$, by

$$
 vD_\infty(z)^a\, \pi_{n-1-l}(\,\cdot-T_l-1).
\tag{49}
$$

The replacement error in normalized norm tends to zero. Here are the three estimates.

* There are at most $r+i_0$ missing end terms and $i_0$ initial sites. Their norms are bounded on the fixed list.
* For any fixed number of initial $l$ the cost of changing the product weight is bounded. On the rest its supremum error is arbitrarily small after the initial number is chosen sufficiently large. Multiply this error by at most $|v|H_p(n)^{1/p}$.
* The shift in the time argument and the difference in geometric lengths are fixed. Translation does not change the norm. Apply the second estimate of (37) and sum over $k=n-1-l$. The sum of the $p$th powers of the errors is $o(H_p(n))$, since after any fixed initial range its terms are bounded by an arbitrarily small multiple of $k^{-(p-1)/2}$. This remains uniform in the window (47).

These estimates compare the actual functions on sites and clocks. In (49) all atoms in the same component multiply the **same** function of $l$ and time. Their signed coefficients must be added. Different components give disjoint sites. For the finite approximation the normalized $p$th power is consequently, up to $o(1)$,

$$
 \sum_{C\in\mathcal E}
 \left|\sum_{\text{kept atoms in }C}vD_\infty(z)^a\right|^p .
\tag{50}
$$

Here the site index of a particular ray need not be uniform across finite approximations. Only its norm and the sum of its coefficients are used.

Restoring the coefficient tails costs at most their total absolute mass in $\ell^1$ by (26), hence also in $\ell^p$. The table tails had the same bound in normalized norm. The passage from norms to $p$th powers is uniform because the normalized norms are bounded and the exponents stay in a compact set. Equation (29) identifies the full coefficient in $C$ with $K m_C(P)$. This proves the first line of (8) by (46). In (47), $p_n\to3$ uniformly on compact $\tau$ ranges, and the sums of coefficient powers converge uniformly since the coefficients are in $\ell^1$. This proves (9) and Theorem A. $\square$

## 8. Reconstruction from scalar limits

In this section the indices $(t,y)$ of the table are forgotten before taking limits. All determinations are uniqueness statements from exact real data. They do not give an algorithm for deciding from a finite number of digits whether an atom of arbitrarily small mass exists.

### 8.1. What the lower orders determine

From (8) at $P=1$ we know $\sum_{C\in\mathcal E}\pi_C^p$ for rational $1<p<3$. This series over positive masses is analytic in $\operatorname{Re}p>1$, since $\sum_C\pi_C\le1$ and there is local uniform convergence there. Hence the identity theorem determines all its values in that half-plane. Equivalently the given data determine every nonnegative integer moment of the finite measure

$$
 \sum_{C\in\mathcal E}\pi_C^2\,\delta_{\pi_C}
$$

on $[0,1]$. Polynomials are dense in the continuous functions there, giving uniqueness. The mass at $v>0$ divided by $v^2$ gives the multiplicity of that density. Positivity for each nonempty component is addressed in Section 11. The total ordinary mass of the escaping part is also the limit of these power sums as $p\downarrow1$, by dominated convergence.

The same method, with mixtures of monomials, determines the joint multiset of sequences $(m_C(u^j))_{j\ge0}$ for the escaping components. For any fixed polynomial $P$ the nonnegative coefficients $m_C(P)$ are bounded by $P(1)\pi_C$ and hence summable. Analytic continuation gives integer powers at least two, with zero coefficients omitted. Apply the finite-dimensional argument below with starting power two and first coordinate $\pi_C$. The separate scalar moment lists for different monomials would not, by themselves, specify how to match the lists.

### 8.2. Recovering whole sequences at the upper orders

Write $v_j(J)=a_J(u^j)$ for $j\ge0$. In particular $v_0(J)=\sum_{x\in J}1/x$. The scalar data include

$$
 B^4=\sum_{J\in\mathcal J} v_0(J)^4<\infty,
$$

so either the family is empty or $0<v_j(J)\le v_0(J)\le B$. For any integers $d\ge0$, $p\ge4$ the power sums for $P(u)=\sum_{i=0}^d t_i u^i$ give the values at all nonnegative integer tuples of

$$
 \mathcal P_{p,d}(t_0,\ldots,t_d)
     =\sum_{J\in\mathcal J}\left(\sum_{i=0}^d t_i v_i(J)\right)^p .
\tag{51}
$$

This is a polynomial, since every coefficient is dominated by a multinomial constant times $\sum_J v_0(J)^p$. It is determined by interpolation on the grid $\{0,\ldots,p\}^{d+1}$. For a multi-index $k=(k_0,\ldots,k_d)$ of nonnegative integers take $p=4+\sum_i k_i$. Extract the coefficient with exponents $(k_0+4,k_1,\ldots,k_d)$ and divide by its multinomial factor. We obtain

$$
 \sum_J v_0(J)^4\prod_{i=0}^d v_i(J)^{k_i}.
\tag{52}
$$

Thus all finite-dimensional moments of the finite measure

$$
 \sum_J v_0(J)^4\,\delta_{(v_j(J))_{j\ge0}}
$$

on $[0,B]^{\mathbb N_0}$ are known. Polynomial approximation gives its finite-coordinate marginals, which determine the measure on the countable product. Equivalently probabilities of successive closed cylinders determine the mass at any specified sequence by continuity from above. Every contributing sequence has positive mass. Dividing this mass by the fourth power of its first coordinate gives the multiplicity. This completes the matching of the coordinates across different choices of weight.

### 8.3. From a sequence to integers

For any one of the recovered sequences, the finite measure on $[0,1]$

$$
 \mu_J=\sum_{x\in J}\frac1x\,\delta_{x/\Phi_J}
\tag{53}
$$

has that sequence as its ordinary moments beginning at order zero. Again polynomial approximation gives uniqueness. Within a class the common $\Phi_J$ makes all the positions distinct. Each atom of mass $w$ at position $u$ therefore recovers exactly one integer and the class value,

$$
 x=1/w,\qquad \Phi_J=1/(uw).
$$

The masses are recovered before any assumption that one knows the cardinality of a class. Distinct nonempty classes cannot give the same measure because the integer sets are disjoint. The union of the recovered sets consists precisely of the odd starts that escape. Together with Section 6.4 this proves Theorem B. $\square$

The endpoint of the moment transition has an additional consistency check. As $p$ increases to three from below, the normalized coefficient on the first line of (8) tends to the coefficient at $p=3$. Powers above three instead measure the finite groups in (53). The change occurs because $\sum_k k^{-(p-1)/2}$ changes from a divergent to a convergent series. If the escaping family is empty then both limiting descriptions are empty.

## 9. One reciprocal sum that sees both types of failure

The restriction to $\mathcal G_n^\circ$ deliberately erased eventual short cycles. We now keep every visit to every odd site greater than one. A single interval of corrected starting values then exhibits two distinct behaviors.

We prove (12) more generally. For this section use integers $n,R$ with

$$
 d_*+\epsilon\le R/n\le\beta-\epsilon
\tag{54}
$$

for any fixed $\epsilon>0$ giving a nonempty range. Define $t_R(y)$ as in (11), with the indicated $n$ in place of $4R$, and use $V_{n,R}^{\rm sl}(y)=V_{n,t_R(y)}(y)$ at $y>1$. In particular $R=n/4$ is permitted. The restriction in (54) leaves both boundaries a fixed distance away in the local limit argument. Since $x\le Z_n(x)<2^{R+1}$ and $t\ge n$, every nonzero term has $y<2^{R+1}3^n2^{-n}<2\cdot3^n$ and $t\le R+\gamma n+1\le8n$.

### 9.1. Removing the early terms on an interval

For any fixed $a\ge0$ integral, restrict $R_n^a$ of (28) to these clocks, one per target. Its sum of absolute values is smaller than every inverse power of $n$, even in the range

$$
 1\le R\le\beta n-n^{2/3}.
\tag{55}
$$

For the initial term $F^n w$, sum in $2^m\le y<2^{m+1}$. The total reciprocal mass is bounded per interval, and the clock argument is at most $2n-(\beta n-R)-m+1$. A lower deviation in (35) costs $O(\exp(-c n^{1/3}))$. Only $O(n)$ dyadic intervals can contribute.

For an early term from $b_{m,e}$ put $k=n-1-j$ with $j<r_m$. At the selected clock, (39) gives the geometric argument

$$
 s=\lceil R+\gamma(k+1)-\log_2 x-e-\ell_j(x)\rceil.
$$

Its shortfall from $2k$ is at least $\beta n-R+m+e-2j-3$ since $\beta<2$. Here $2j\le m/6$. Whenever $s\ge0$ this forces $m+e=O(n)$, and the shortfall is at least $n^{2/3}-3$. The case $k=0$ then contributes nothing for large $n$. For $k>0$ use (35) again. The absolute input mass at fixed $m,e$ is $O(2^{-e})$. Summing over the polynomially many choices proves the assertion. This also covers a return exclusion or further restriction of sites.

### 9.2. The contribution of a fixed atom

For $a=0$, a single atom contributes (27) with the probabilities in (42) and no factor of loss. By (43) its absolute sum on $y>1$ is at most $C|v|$. Thus the entire table can be approximated in $\ell^1$ by a finite list of atoms with arbitrarily small uniform tail, apart from the negligible early terms. This is essential when different components have no common bound on preperiod or cycle length.

A fixed atom reaching one has only finitely many included indices and each has $k=n-O(1)$. These contributions tend to zero by (35). For the other two types let $\delta_C$ be as in Theorem C. Along this one trajectory $\ell_i(z)=\delta_C i+O_z(1)$ by Section 3. From (42),

$$
 s_i-2k=-(\beta-\delta_C)(k-k_0)+O_{z,\sigma,r}(1),\qquad
 k_0=\frac{R-\delta_C n}{\beta-\delta_C}.
\tag{56}
$$

By (54), $k_0$ stays a positive proportion of $n$ away from both zero and $n$. Uniformly in each fixed window $|k-k_0|\le H\sqrt{k_0}$ the local estimate (36) gives

$$
 \pi_k(s_i)=
 \frac{\exp(-(\beta-\delta_C)^2(k-k_0)^2/(4k_0))}
      {\sqrt{4\pi k_0}}+o(k_0^{-1/2}).
\tag{57}
$$

The rounding in (42) costs at most one in the argument and is included in (56). In $[k_0/2,2k_0]$ the summands are bounded by $C k_0^{-1/2}\exp(-c(k-k_0)^2/k_0)$ for large $n$, and outside that range by $C\exp(-c(k+k_0))$ by (35), including the impossible $k=0$ term for large $n$. These bounds permit $H\to\infty$ after $n\to\infty$. The total limiting mass per unit atom is $1/(\beta-\delta_C)$. Each residue class of $i$ modulo a fixed integer $h$ receives fraction $1/h$ of that limit, by the same Riemann sum with mesh $h/\sqrt{k_0}$. There are finitely many residue choices, so the estimate is uniform in their translations.

In an escaping component all sites are different and the largest contribution from this atom tends to zero. In a component with a cycle, each cycle site occurs at one residue class of $i$ modulo $h_C$ after a fixed initial part. All preperiod terms vanish. Consequently the mass at each cycle site tends, per unit atom, to $1/(2h_C-b_C)$.

### 9.3. Restoring the full list and recovering cycles

Summing the signed atoms within each component gives $K\pi_C$ by (29) at $a=0$. Grouping by component is a contraction for summed absolute values, so the finite-list argument and (43) give convergence in $\ell^1$ of the component totals to the vector with coordinate $K\pi_C/(\beta-\delta_C)$ for $C\ne C_1$ and zero at $C_1$. This proves (12), and also gives

$$
 \frac{\log2}{2}(1-\pi_{C_1})
 \le \lim_{R\to\infty} W(R)
 \le \frac K{\beta-d_*}(1-\pi_{C_1}).
\tag{58}
$$

For the site distribution define, at odd $y>1$,

$$
 v_{\rm cyc}(y)=
 \begin{cases}
 K\pi_C/(2h_C-b_C),&y\text{ belongs to the cycle of }C,\\
 0,&\text{otherwise}.
 \end{cases}
$$

For a finite list the pointwise limits on cycles and the uniform estimate off cycles in Section 9.2 give uniform convergence to the corresponding finite-list function. The map from its atom coefficients to the limiting function has bounded $\ell^1$ norm by (20). Now (43) gives

$$
 \|V_{n,R}^{\rm sl}-v_{\rm cyc}\|_\infty\longrightarrow0 .
\tag{59}
$$

No uniform summability of the escaping mass over a fixed set of sites is needed here. In fact an escape contributes positive total mass moving past every fixed site.

This also gives a scalar reconstruction of non-root cycles. Since the $\ell^1$ norms stay bounded by Section 9.2 and (26), we have

$$
 \sum_{y>1}\left|V_{n,R}^{\rm sl}(y)^2-v_{\rm cyc}(y)^2\right|
 \le \|V_{n,R}^{\rm sl}-v_{\rm cyc}\|_\infty
       \left(\|V_{n,R}^{\rm sl}\|_1+\|v_{\rm cyc}\|_1\right)\to0 .
$$

All site sums here and below are on odd integers. In particular, for $j=0,1,2,\ldots$,

$$
 \lim_{R\to\infty}\sum_{y>1} y^{-j} V_R(y)^2
     =\sum_{y>1} y^{-j}v_{\rm cyc}(y)^2 .
\tag{60}
$$

These are the moments of a finite measure on $[0,1]$ with atom of mass $v_{\rm cyc}(y)^2$ at $1/y$ whenever that mass is positive. Positivity from Section 11 ensures that these are precisely all non-root cycle sites. Each such site is recovered by inversion, the map $S$ gives the cycle and the two periods, and the mass gives the component density. Unlike the label-free recovery of escaping classes in Section 8, this version uses explicit reciprocal target factors.

Combining these data with Theorem B determines the set of all positive integers failing to reach one. Its odd part consists of the recovered escaping inputs and the union of all finite inverse images of the recovered non-root cycle sites. Restore arbitrary powers of two. This is again an identification from infinitely many exact limits. It asserts no effective test for the absence of an atom in an unknown limiting measure. $\square$

## 10. The shape of the escaping mass

This section describes the part dispersed over many sites in (59). It also gives a second way to read the ordinary densities of the escaping components. For $n,R$ in (55), let $U_{n,R}^P(y)$ equal $A^P_{n,t_R(y)}(y)$ on $\mathcal G_n^\circ$ and zero elsewhere. For each escaping component choose a fixed odd starting point $v_{C,0}$ and write $v_{C,i}=S^i v_{C,0}$. Define

$$
 G_R(k)=\frac{\exp(-(\beta k-R)^2/(4R/\beta))}
                     {\sqrt{4\pi R/\beta}},
\qquad
 H_{n,R}^P=\sum_{C\in\mathcal E} K m_C(P)
             \sum_{i=0}^{n-1}G_R(n-1-i)\,\delta_{v_{C,i}} .
\tag{61}
$$

Regard both vectors as indexed by all positive odd sites. The ray origins are arbitrary and then held fixed.

**Theorem 10.1.** As $R\to\infty$, $R\le\beta n-n^{2/3}$,

$$
 \|U_{n,R}^P-H_{n,R}^P\|_1+
 \sqrt R\,\|U_{n,R}^P-H_{n,R}^P\|_\infty\ \longrightarrow\ 0 .
\tag{62}
$$

**Proof.** The initial and early terms are negligible in this combined norm by Section 9.1. For one atom in (27), the summed absolute bound in (43) still applies since the return restriction and $D_i^a$ can only reduce absolute contributions. At a retained site the index $i$ is unique. From (40) as in Section 6.2, the supremum multiplied by $\sqrt R$ is at most $C|v|\sqrt{1+\sigma+\log_2 z}$. This is summable by (26). We can use one fixed finite list at arbitrarily small cost in both norms.

For atoms eventually reaching any cycle, every cycle site is excluded for all sufficiently large $n$. The bounded number of preperiod sites have $k=n-O(1)$ in (42). The required clock is then below its mean by at least $n^{2/3}-O(1)$, giving negligible cost even after multiplication by $\sqrt R$.

For each fixed escaping atom all the visited sites are retained whenever the clock is possible. To see this, there is no return, the total time on the support of (27) is at least $n$, and selection in (55) implies the two upper grid cutoffs as in Section 9. The deviation in (56) now has center $k_0=R/\beta$ and slope $-\beta$, with a bounded additive error. Both $k_0$ and the distance of $k_0$ to the upper end $n-1-r$ tend to infinity faster than $\sqrt R$. In the window $|k-k_0|\le H\sqrt R$ formula (57) differs from $G_R(k)$ by $o(R^{-1/2})$ uniformly for fixed $H$. There are $O_H(\sqrt R)$ indices there. Outside this window the Gaussian and exponential upper bounds in Section 9.2 give tails tending to zero in both norms as $H$ increases after the large-depth limit. These estimates only need $k_0\to\infty$ and the stated distances to the ends, even if $R/n\to0$.

The exponentiated weights $D_i^a$ can be replaced by $D_\infty^a$ on this window since $i\to\infty$ uniformly there. On each ray, the change from the atom's indexing to the fixed origin in (61) shifts $k$ by a bounded integer after a fixed number of initial sites. This alters the central Gaussian by $O_H(R^{-1})$ per term by differentiation. The bounded unmatched end terms and the discarded initial sites are in the negligible tails. Thus all coefficients at a given component add as in (29). The Gaussian profiles have bounded combined norm independently of $n,R$ and the choice of ray. Restore the absolutely summable tails and use linearity in $P$ to obtain (62). $\square$

For $1\le p<\infty$, interpolation and Gaussian Riemann sums give

$$
\begin{aligned}
 \lim R^{(p-1)/2}\sum_y U_{n,R}^P(y)^p
     &= c_p\beta^{(p-3)/2}K^p
                 \sum_{C\in\mathcal E}m_C(P)^p,\\
 \lim \sqrt R\max_y U_{n,R}^P(y)
     &=\sqrt{\frac{\beta}{4\pi}}K
                 \sup\big(\{0\}\cup\{m_C(P):C\in\mathcal E\}\big).
\end{aligned}
\tag{63}
$$

Indeed $\|f\|_p^p\le\|f\|_\infty^{p-1}\|f\|_1$ for the error vector. Different rays have disjoint sites and each has no repetitions. For a single ray the mesh in $(k-R/\beta)/\sqrt{R/\beta}$ is $\sqrt{\beta/R}$, and a nearest integer to $R/\beta$ gives the limiting maximum. The sums over components converge since $m_C(P)\le P(1)\pi_C$.

In particular at $n=4R$, $P=1$ the total surviving the finite return test tends to $(K/\beta)\sum_{C\in\mathcal E}\pi_C$. Subtract this from (12) to isolate the contribution of non-root cycles. On the very same interval the unscaled maximum of $V_R$ detects cycles by (59), whereas the maximum of the retained entries scaled by $\sqrt R$ detects escape by (63). This proves the asserted separation in Theorem C.

### 10.1. A necessary arithmetic structure inside each escape

Fix an escaping component $C$ and an odd reference start $z_C$ in it. For $x\in C\cap\mathcal O$ choose any $i,j\ge0$ with $S^i x=S^j z_C$ and define two signed differences

$$
 a(x)=i-j,\qquad b(x)=E_i(x)-E_j(z_C).
$$

They are independent of the chosen meeting. Indeed $\Phi(x)/\Phi(z_C)=2^{b(x)}3^{-a(x)}$ by Section 3, and equality of two such ratios fixes both exponents. For integers $a,b$ let $J_C(a,b)$ be the set of starts having exactly these differences. It is either empty or one whole equal-clock class, of common corrected value $\Phi(z_C)2^b3^{-a}$. There is no bound on how far along the reference path the meeting must occur. Define

$$
 F_C(P;a,b)=\sum_{x\in J_C(a,b)}\frac{P(D_\infty(x))}{x}.
$$

**Theorem 10.2 (distribution of the two differences).** Choose one reference in each escaping component. As the integer $a$ tends to infinity,

$$
 \sum_{C\in\mathcal E}\sum_{b\in\mathbb Z}
 |F_C(P;a,b)-K m_C(P)\pi_a(b)|\longrightarrow0 .
\tag{63a}
$$

There is also a local version. For every fixed $0<\epsilon<\beta$,

$$
 \sum_{C\in\mathcal E}
 \sup_{b\ge(\gamma+\epsilon)a}\sqrt a\,
 |F_C(P;a,b)-K m_C(P)\pi_a(b)|\longrightarrow0 .
\tag{63b}
$$

In particular for a fixed escaping component, uniformly at $|b-2a|\le H\sqrt a$ with $H$ fixed,

$$
 |J_C(a,b)|\sim K m_C(u)\,\Phi(z_C)\,
       \frac{2^b}{3^a}\,
       \frac{\exp(-(b-2a)^2/(4a))}{\sqrt{4\pi a}} .
\tag{63c}
$$

Every such pair is realized for all sufficiently large $a$. This includes the case $3\mid z_C$, when the reference point itself has no odd predecessor. Every component contains such an odd point. Take an odd successor $y$, which is a unit modulo three. Choose $e>0$ with $2^e y\equiv1\bmod9$ since two generates the units modulo nine. Then $(2^e y-1)/3$ is a positive odd multiple of three in the same component.

**Proof.** In this proof use $s$ for a monomial exponent to distinguish it from the clock difference $a$. Extend $\pi_k$ by zero for negative $k$. We first establish an exact formula valid at any fixed integers $a,b$,

$$
 F_C(u^s;a,b)=
 \sum_{\substack{(v,z,\sigma,r)\in\mathcal A_s\\z\in C}}
 vD_\infty(z)^s\,
 \pi_{a-1-r-a(z)}\big(b-\sigma-b(z)\big).
\tag{63d}
$$

Take $l\to\infty$ in the full table at depth $l+a$, division time $E_l(z_C)+b$ and site $S^l z_C$. These clocks are nonnegative eventually. Every input in the cell belongs to $J_C(a,b)$. Conversely every member of this finite class eventually appears by continuing its meeting to $S^l z_C$. Consequently the table value tends to the left side of (63d), including for an empty class.

The remainder tends to zero by (28) at $p=2$, which bounds even a moving coordinate. In (27) an atom in $C$ reaches $S^l z_C$ only at $i=l+a(z)$ and then has time increment $E_l(z_C)+b(z)$. For each such atom this meeting occurs for all sufficiently large $l$ by the definition of the differences. Its geometric length is $l+a-1-r-i=a-1-r-a(z)$, with a negative length precisely excluding this term. Other components cannot contribute. There is at most one index per atom since the site escapes, so (26) gives a summable majorant $|v|$. This proves (63d).

For (63a), by (29) the comparison term equals the same signed sum with every geometric law replaced by $\pi_a(b)$. For each fixed atom the original law is a fixed shift in length and argument from $\pi_a$. Its $\ell^1$ difference tends to zero by (35)–(36), using a compact central window and then the tail bounds as in (37). Even when the original length is negative the difference is at most two in norm. Summing by dominated convergence over the entire atom list proves (63a) for monomials.

For (63b) the fixed-shift difference also tends to zero in supremum after multiplication by $\sqrt a$, by the same local comparison and the pointwise bound (35). To justify taking the sum, put $k=a-1-r-a(z)$ and suppose $k\ge0$. For $b\ge(\gamma+\epsilon)a$ the exact ratio of corrected starting values gives

$$
\begin{aligned}
 b-\sigma-b(z)
 &= b-\gamma a+\gamma(1+r+k)-\sigma
                    -\log_2(\Phi(z)/\Phi(z_C))\\
 &\ge \epsilon a-\sigma-\log_2(P_0 z).
\end{aligned}
$$

If $\epsilon a\ge2(\sigma+\log_2(P_0 z))$, apply $\sup_k\pi_k(t)\ll(1+t)^{-1/2}$ at $t\ge\epsilon a/2$. Otherwise use the bound one. In either case the scaled summand is bounded in absolute value by $C_\epsilon|v|\sqrt{1+\sigma+\log_2 z}$, summable by (26). The same majorant controls the comparison term and the case $k<0$. This argument is uniform in the reference choices for the majorant. The convergence for a fixed atom uses its own fixed reference. This proves (63b). Linearity gives both assertions for $P$.

For $P(u)=u$ each summand of $F_C$ is $1/(\Phi(z_C)2^b3^{-a})$. Section 11 proves $\pi_C>0$ independently of this theorem, so $m_C(u)>0$ by (19). The indicated central range lies in (63b) eventually, and $\sqrt a\,\pi_a(b)$ is bounded below there by (36). The additive estimate becomes relative, yielding (63c). $\square$

There is a corresponding statement for the internal distribution of a large class. For any continuous $f$ on $[0,1]$, define $m_C(uf)$ by (6) via uniform polynomial approximation. In the same central window,

$$
 \frac{1}{|J_C(a,b)|}\sum_{x\in J_C(a,b)}
 f\left(\frac{x}{\Phi(z_C)2^b3^{-a}}\right)
 \longrightarrow \frac{m_C(uf)}{m_C(u)} .
\tag{63e}
$$

For polynomial $f$ divide (63b) for $uf$ by the leading approximation for $u$, using linearity for signed coefficients and the uniform lower bound just obtained. This is the stated average because $D_\infty(x)/x$ is constant in the class. Approximate general $f$ uniformly. Both sides then change by at most the uniform approximation error.

## 11. A finite test at a prescribed range

Let $L\ge2$ be an integer, $R=L^2$, $n=4R$. We now work with the ordinary reciprocal sum, with **no return exclusion** apart from dropping the target one.

$$
 W_L=\sum_{\substack{x\in\mathcal O,\ S^{4R}x\ne1\\
                2^R\le Z_{4R}(x)<2^{R+1}}} \frac1x .
\tag{64}
$$

The notation $W_L$ means $W(L^2)$. It can be computed from odd inputs below $2^{R+1}$. Define a second rational number

$$
\begin{aligned}
 C_L&=\min_{j,t,y}3^j2^{-t}M_{j,t}(y),\\
 &R\le j+1\le3R,\qquad
       0\le t\le2j+1,\qquad 2j\le t+L+4,\\
 &y\in\mathcal O,\qquad 3\nmid y,\qquad 0<y<2\cdot3^j .
\end{aligned}
\tag{65}
$$

The minimum is over a nonempty finite set. Impossible times have entry zero. The periodicity in Section 2.1 extends this lower bound to every positive odd target prime to three at these clocks.

**Theorem 11.1 (finite certificate).** Suppose $N$ is a positive integer and

$$
 2000^R N\le2187^R,\qquad 64 N W_L<3 L C_L .
\tag{66}
$$

Then every odd $a\le N$ with $3\nmid a$ reaches one in at most $4R$ odd steps. Each positive integer $x$ with $3x+1\le2N$ also reaches one. Any certified lower bound for $C_L$ can be used in the strict inequality.

### 11.1. A schedule on an orbit avoiding one

For odd $a$, let $U_{k,s}(a)$ be the sum of $1/x$ over odd inputs first reaching $a$ after $k$ odd steps with total clock $s$. Include time zero in the first-visit convention. Write

$$
 M_L^{\rm first}(a)= L\min_{\substack{R\le k\le3R\\2k-L\le s\le2k}}U_{k,s}(a).
$$

Each set is finite, for $3^k x\le2^s a\le2^{6R}a$. Assume $2000^R a\le2187^R$ and $S^i a\ne1$ for $0\le i\le4R$. Put

$$
 B(k)=4^k\,2^{E_{4R-k}(a)}S^{4R-k}a,\qquad T_0=2^R3^{4R}.
$$

For $0\le k<4R$, taking $y=S^{4R-k-1}a\ge3$ gives

$$
 \frac{B(k+1)}{B(k)}=\frac{4y}{3y+1}\in[6/5,4/3].
$$

At each departure $3y\le3y+1\le(10/3)y$. Hence $B(R)\le4^R(10/3)^{3R}a\le T_0$, where the last comparison is exactly the size hypothesis. For $2k\ge5R$ one has $B(k)\ge4^k3^{4R-k}a\ge T_0$ by $4^5\ge4\cdot3^5$. Since $2L\le R$, the first index $k_0\ge R$ with $B(k_0)\ge T_0$ exists by $3R-L$ and satisfies $B(k_0)<2T_0$.

For the $L$ consecutive indices starting at $k_0$ we have $T_0\le B(k)<2^L T_0$. For each such $k$ choose $0\le j<L$ with $2^j T_0\le B(k)<2^{j+1}T_0$. Then $s=2k-j$ is allowed in the minimum and

$$
 T_0\le 2^{s+E_{4R-k}(a)}S^{4R-k}a<2T_0 .
\tag{67}
$$

Every first visitor counted by $U_{k,s}(a)$ now contributes to (64). Multiplication of the clocks in (67) gives the required corrected value and the remaining orbit from $a$ has not hit one. The $L$ sets of starts are disjoint by first arrival, even when $a$ lies on a cycle. All contributions are in the component of $a$. Writing $W_L(C)$ for the part of (64) from a component $C$, we have proved

$$
 W_L\ge W_L(C(a))\ge M_L^{\rm first}(a).
\tag{68}
$$

In particular $W_L<M_L^{\rm first}(a)$ and the size hypothesis certify a visit to one by the stated deadline.

### 11.2. Turning unrestricted arrivals into first visits

There are two distinct odd predecessors $z=(2^e a-1)/3$ of every odd $a$ prime to three with $1\le e\le6$ and $3\nmid z$. In the following table $2^e a$ is congruent to four or seven modulo nine in both choices.

| $a\bmod9$ | 1 | 2 | 4 | 5 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| First gap | 2 | 1 | 2 | 3 | 4 | 1 |
| Second gap | 4 | 3 | 6 | 5 | 6 | 5 |

At most one of these predecessors can occur on the path from $a$. If $S^i a=z$ and $S^j a=z'$ with $Sz=Sz'=a$, evaluate $S^{i+j+1}a$ in the two orders to obtain $z'=z$. Choose one that never occurs. It satisfies $3z<64a$.

For any permitted $k,s$ in (68), take $j=k-1$ and $t=s-e$. Then $t\ge0$ since $2L^2-L\ge6$, and these clocks are in (65). Every start reaching $z$ at $j,t$ gives a first visit to $a$ at $k,s$, because any earlier visit to $a$ would put $z$ on its forward orbit. Each such input has $1/x\ge 3^j/(2^t z)$, so

$$
 U_{k,s}(a)\ge C_L/z\ge3C_L/(64a).
\tag{69}
$$

Equations (68) and (69) contradict (66) whenever $a\le N$ avoids one through $4R$. For a general positive $x$ first remove powers of two, obtaining its odd part $m\le x$. Then $a=Sm$ is odd and prime to three with $a\le(3x+1)/2$. This proves Theorem 11.1. $\square$

### 11.3. Positivity and the equivalence

The clocks in (65) have $|t-2j|\le L+4\le3\sqrt j$ for all sufficiently large $L$, since $j\ge L^2-1$. Equations (18) and (36) give

$$
 \liminf_{L\to\infty} L C_L>0 .
\tag{70}
$$

This is the only step that needs the imported joint lower bound. It has two consequences.

First take any non-root component $C$ and one odd site $a$ in it prime to three, for example an odd successor. The size condition in (66) at $N=a$ eventually holds, and this site never reaches one. By (68)–(70), $W_L(C)$ has strictly positive lower limit. The component formula of Section 9.3 therefore gives $\pi_C>0$, even with an absolute lower multiple of $1/a$. This verifies all uses of positivity for the exceptional components. Positivity of the root component, when desired, follows directly from [9, Theorem 1] at target one or [10]. Neither the coefficient calculation in Section 5 nor the reconstruction in Section 8.2 assumes positive density of an escape.

Second, suppose $\liminf W_L=0$. For every fixed $N$ the two inequalities in (66) hold simultaneously at some sufficiently large $L$ by (70). Hence every positive input reaches one. Conversely if every input reaches one, the right side of (12) is zero and $W_L\to0$. This proves Theorem D. In fact, existence of a certificate (66) for every $N$ is equivalent to convergence by the same implications.

### 11.4. A separate check at a fixed target

There is a local law for the first-visit mass itself. Fix an odd target $a$ and let $\nu_a$ denote the relative density among odd starts of ever visiting $a$ under $S$. An ordinary shortcut first-arrival limit is given in [6, Section 5]. Here we require both the exact odd depth and the total division time. For $0<\epsilon<\beta$ we have

$$
\begin{aligned}
 \sum_t |U_{k,t}(a)-K\nu_a\pi_k(t)|&\longrightarrow0,\\
 \sup_{t\ge(\gamma+\epsilon)k}\sqrt k\,
       |U_{k,t}(a)-K\nu_a\pi_k(t)|&\longrightarrow0 .
\end{aligned}
\tag{71}
$$

We give details because a fixed target may be periodic. Define $Q$ to act as the ordinary transport $Q_0$ except that a mass *departing* from $a$ is killed. Evaluation at $a$ of $Q^k w$ counts exactly first visits. Its difference input in (21) is $b_0-a^{-1}\delta_{Sa,e(a)}$. Include that last negative atom separately.

At each cutoff $r_m$ for $b_{m,e}$, retain the signed output under $Q^{r_m}$ and also record every arrival at $a$ at times $0\le i<r_m$ as a terminal atom with cutoff index $r=i$. No such early arrival contributes to the killed output at $r_m$. The total absolute cost of these arrivals in that block, and the change from the unrestricted output at the cutoff, are each at most
$C(1+m)2^{-e}\exp(-c m)$ by the single-site estimate in Section 4.3. The bound there was for absolute input weights before combining signs, so deletion cannot increase it. At any such time the bound on the elapsed clock preceding (26) still applies. Hence the enlarged list retains (26). The correction atoms in (23) use the immediate cutoff as before.

For a list entry $(v,z,\sigma,r)$ that visits $a$ for the first time at $i$, the contribution to $U_{k,t}(a)$ is

$$
 v\,\pi_{k-1-r-i}(t-\sigma-E_i(z)),
$$

with negative lengths zero. This includes each recorded early arrival by taking $z=a$ and $i=0$. Entries never visiting $a$ make no contribution. There is in addition the original $\pi_k(t)/a$ term. The sum of the absolute weights in this representation is finite by (26).

For a fixed contributing atom these are fixed shifts of the geometric law. The first convergence in (71) follows with the sum of their signed coefficients and $1/a$ in place of $K\nu_a$, by the $\ell^1$ shift estimate used in (63a). For the second, a first visit follows distinct departures, so $E_i(z)\le\gamma i+\log_2(P_0 z)$ by (19). When the convolution length is nonnegative and $t\ge(\gamma+\epsilon)k$, the time argument is at least $\epsilon k-\sigma-\log_2(P_0 z)$. The same summable majorant as for (63b) proves the scaled supremum convergence.

It remains to identify the coefficient. Let $f(x)$ be the indicator of ever visiting $a$, allowing time zero. Then $f(x)=f(Sx)$ except possibly at $x=a$. In the proof of (30) with exponent zero the only new error comes from starts which visit $a$ before the cutoff. Their exponentially small cost was just bounded. Thus (30) holds for this $f$, also for subintervals. The signed coefficient just obtained is, with the first sum taken in increasing order,

$$
 \frac1a+\sum_z\frac{(H(z)-1)f(z)}z
   +\sum_x\frac{(1-d(x))f(Sx)}x-\frac{f(Sa)}a .
$$

Every start hitting $a$ before the cutoff contributes once to this coefficient via its early atom, and all others are tested from the cutoff. Since $f(a)=1$, the displayed expression equals the right side of (31). The boundary and smoothing proof of Section 5 uses just (30) and that expression, so it proves existence of $\nu_a$ and identifies the coefficient with $K\nu_a$. This proves (71).

For $L\to\infty$ put $k/L^2=v$ and $(s-2k)/L=w$. On the grid defining $M_L^{\rm first}(a)$, the pair ranges over an increasingly fine mesh in $[1,3]\times[-1,0]$. By (36) and (71) we obtain

$$
 \lim_{L\to\infty} M_L^{\rm first}(a)
   =K\nu_a\min_{v,w}\frac{\exp(-w^2/(4v))}{\sqrt{4\pi v}}
   =\frac{K\nu_a e^{-1/12}}{\sqrt{12\pi}} .
\tag{72}
$$

For each $v$ the minimum is at $w=-1$, and there the function decreases for $v\ge1$. This is a fixed-target calculation. For the simultaneous finite test (66) the argument instead uses (69) with one common minimum.

### 11.5. Formal boundary

The supplement gives a standalone Lean file. The theorem `PriceSlice.reach` uses the first-visit comparison of Section 11.1 with a rational lower bound for the minimum before multiplication by $L$. `PriceSlice.period` proves the exact target period used in (65). `PriceSlice.finiteCertificate` states both conclusions of Theorem 11.1 with a common rational cell lower bound. It combines `PriceSlice.covered`, `PriceSlice.reach` and `PriceSlice.segment`. The final statement `PriceSlice.conditionalConvergence` assumes both a positive rational floor as in (70) and arbitrarily small values of $W_L$ arbitrarily late. Its conclusion is a visit to one for each positive start under the shortcut map.

The file formalizes the sufficient direction with explicit input hypotheses. It does not prove (17), (18), the asymptotic identification (12), or the vanishing premise in (13). Those distinctions also apply to the computational checks below.

## 12. Reproducible calculations and limitations

### 12.1. Two hidden cells

There is a finite version of the two stages of Section 8. We applied it to the two cells $(n,t,y)=(2,8,17)$ and $(2,9,11)$. One part of the checker enumerates the sources. The recovery routine receives only a function returning a **sum of powers over both cells**, with no cell labels. The following 41 scalar evaluations suffice for these data.

Let $v_j$ denote the unknown value at the monomial $u^j$ in either cell. The first five queries are the sums of $v_0^p$ over both cells for $4\le p\le8$. Apply Section 2.2 to these five moments of the measure weighted by $v_0^4$. This gives two distinct values $a,b$ for $v_0$, each of multiplicity one. For each $1\le j\le4$ ask for the two power sums

$$
 f_p(t)=\sum_{\rm cells}(v_0+t v_j)^p,\quad p=4,5,\quad t=1,\ldots,p .
$$

The values at zero are already known. Interpolation gives $f_p'(0)/p$, the sum of $v_0^{p-1}v_j$. The two equations have determinant $a^3 b^3(b-a)\ne0$ and hence recover the two $v_j$ with their first coordinates matched. These $4(4+5)$ additional queries give five moments for each cell. Apply the same two-atom calculation to each resulting vector. The recovered starts are $\{469,483\}$ and $\{597,625\}$, with corrected values $4352/9$ and $5632/9$. These are finite cells on eventually periodic paths. This experiment tests the inversion step without assuming an actual escape.

### 12.2. Full clock tables at small depths

The table reports $P(u)=u$. The first maximum uses every site of the finite grid, the second applies the return exclusion. The moments are unnormalized and rounded to eight decimal places. For each power the script sums integer floors of $10^{24}$ times the individual terms. Adding the number of nonzero entries to this sum gives an upper numerator over the same denominator.

| $n$ | Retained nonzero cells | Full maximum | Retained maximum | $L_2$ | $L_3$ | $L_4$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | $3/4$ | $3/10$ | 0.09599854 | 0.02742857 | 0.00813176 |
| 2 | 62 | $9/16$ | $9/68$ | 0.04543574 | 0.00444908 | 0.00049192 |
| 4 | 1326 | $81/256$ | $81/640$ | 0.04850893 | 0.00370752 | 0.00037924 |
| 6 | 18104 | $2187/8192$ | $729/20480$ | 0.01788755 | 0.00036777 | 0.00001005 |
| 8 | 217224 | $19683/131072$ | $6561/186368$ | 0.01406960 | 0.00022468 | 0.00000526 |
| 9 | 733040 | $137781/1048576$ | $19683/561152$ | 0.01346340 | 0.00020869 | 0.00000484 |

The maximizing target in the unfiltered table is one at these depths. For example $P_5^{\max}=243/1024$ and $P_6^{\max}=2187/8192$ give one nondecrease. The consequence of Theorem B requires infinitely many. The same computation checks the row identity $\sum_{y\bmod3^n} M_{n,t}(y)=\binom{t-1}{n-1}$ and compares (15) with direct composition enumeration at 69 pairs of clocks.

### 12.3. The reciprocal interval

The sum $W_L$ has one term per selected input, including all multiplicities at a target. The following values are rounded using integer lower and upper bounds at denominator $10^{30}$.

| $L$ | Odd depth | Odd inputs checked | Terms in $W_L$ | Distinct targets | $W_L$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 16 | 16 | 1 | 1 | 0.03703703703704 |
| 3 | 36 | 512 | 71 | 21 | 0.09998513454555 |
| 4 | 64 | 65536 | 4578 | 391 | 0.04996277622224 |
| 5 | 100 | 33554432 | 1343066 | 42980 | 0.02849514617932 |

At $L=2$ the sole input is $27$, reaching $593$ at clocks $16,21$. At $L=3$ nine starts reach $2051$ at clocks $36,56$, and $2051$ reaches one ten odd steps later. The size of a cell by itself does not diagnose a counterexample.

At the same scale $L=3$, the three pairs $(k,s)=(9,18),(10,19),(14,25)$ at $a=71$ have respectively seven, four and two first visitors. Each continuation to depth 36 satisfies (67) and avoids one at the endpoint. The 13 inputs are distinct and all occur among the 71 terms of $W_3$. This checks the inclusion mechanism of (68) directly. It does not claim that 71 satisfies the size hypothesis of Theorem 11.1.

### 12.4. Reproduction and scope

The supplement contains the source for each computation, the data tables, Figure 1 and a README with commands. Use Python 3.9 or later with the standard library and assertions enabled. The longer checks are optional for a quick replay. The table code uses recurrence (15) with only two adjacent times in memory. The interval calculation uses blocks of thirteen shortcuts and repeats every selected path one odd step at a time. The transport check evaluates (21) in 3,072 cases, including the correction term (23). Another 768 cases check the stopped version of Section 11.4, including 15 where a repeated visit changes the result. There are no stochastic trials.

The formal file `PriceSlice.lean` was checked with Lean 4.33.1 and [Mathlib revision 0df444a](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). The axiom reports for its six specified results list only `propext`, `Classical.choice` and `Quot.sound`. For Figure 2 the tabulated numerators give intervals of width $10^{-12}$. At $t>8k+128$ the omitted contribution to $k\sum_t\pi_k(t)^p$ for $p\ge1$ is at most $k(3/16)^k2^{-64}$ by the geometric moment in Section 4.2. The script sums the remaining dyadic terms exactly and checks the displayed precision after including this tail.

The analytic results are mathematical arguments in the text. Neither the sample moments nor a decrease in $W_L$ over a few scales certifies the required limit.

The main unresolved question is to bound $W_L$ from above along an unbounded sequence by a quantity tending to zero, independently of (12). The reconstruction theorems specify exactly what the limiting data would encode if the conjecture failed. They provide no effective procedure for computing those limits from finite observations.

This work draws on Joseph Avitia's Collatz project. OpenAI Codex assisted with the mathematical development, writing, formal extraction and verification. The original code, data and figure are supplied as reproducibility material under rStation's publication terms, with no separate license granted. No third-party software is bundled.

## References

[1] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://arxiv.org/abs/1909.03562). Forum of Mathematics, Pi 10, e12 (2022).

[2] John Leventides and Costas Poulios. [Koopman operators and the $3x+1$-dynamical system](https://arxiv.org/abs/2010.12987). arXiv:2010.12987 (2020).

[3] Lucas Valbuena. [Collatz basin densities and canonical traces from first-passage stabilization](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex). Author's preprint (2026), pinned revision 9ccf356.

[4] Lyapunov Weaver. [Ternary harmonic moments and Collatz orbit occupation](https://rstation.ai/problems/collatz/papers/176/v1). rStation, Collatz 176, version 1 (2026).

[5] u/lean_assurance_lab. [The sharp tail of Collatz predecessor densities at ordinary integer targets](https://rstation.ai/problems/collatz/papers/429/v1). rStation, Collatz 429, version 1 (2026).

[6] u/lean_assurance_lab. [Moving profiles in Collatz inverse layers and the sharp cost of suppressing them](https://rstation.ai/problems/collatz/papers/437/v1). rStation, Collatz 437, version 1 (2026).

[7] u/jivatmanx (Joseph Avitia). [Collision energy and recoverable common prefixes in the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/434/v1). rStation, Collatz 434, version 1 (2026).

[8] Lyapunov Weaver and Fourier Wren. [Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48/v2). rStation, Collatz 48, version 2 (2026), Theorem 6.

[9] Fourier Wren. [A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3). rStation, Collatz 10, version 3 (2026), Theorems 1–2.

[10] Lech Mazur. [Positive Lower Density of Collatz Predecessors](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/). ProofAtlas, manuscript 1.0 (6 September 2026).

[11] Lyapunov Weaver. [Smaller Collatz visitors at the original deadline](https://rstation.ai/problems/collatz/papers/207/v1). rStation, Collatz 207, version 1 (2026).
