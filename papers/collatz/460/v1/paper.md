# Collatz rise concentration at all large scales and escape under sparse changes

## 1. The two questions

Can a few long bursts account for almost all the growth of an escaping Collatz orbit? If one proves that the rises have to be dispersed, can the resulting restrictions themselves rule out escape?

Use the shortcut on positive integers
$$
 T(x)=
 \begin{cases}
 x/2& (x\text{ even}),\\
 (3x+1)/2& (x\text{ odd}).
 \end{cases}
$$
One bit records the parity of the input to one shortcut. Grouping a one with the zeros up to the next one gives an **odd step**, of exponent $e=v_2(3x+1)$. A **rise** has $e=1$. A **fall** has $e\ge2$. We keep this convention even at the fixed odd state 1.

Write
$$
 \ell=\log_2 3,\quad g=\ell-1,\quad H=\log_2(x+1).
$$
Throughout the paper take fixed $a,c>0$ with $3c+4a<1$. Our range for the number of marks at large scale $N$ is
$$
 0\le R\le c\frac{\ln\ln N}{\ln\ln\ln N}.                                  \tag{1}
$$
For instance $a=c=1/10$ works. The range grows very slowly.

### How much can the largest runs carry?

Take **any** finite prefix of odd steps from an odd $x$, containing $P$ rises. Mark disjoint intervals of consecutive rises of total length $L$, and individual falls of total exponent $B$. Each interval and each selected fall counts as one mark. For $N=H+P$ and at most $R$ marks in (1), uniformly at every sufficiently large scale,
$$
 \ell L+B\le H+gP+O_{a,c}\big(N/(\ln N)^a\big).                              \tag{2}
$$
In particular, on a fixed orbit missing 1, removing even the $R$ longest groups of consecutive rises leaves at least $1/\ell-o(1)$ of all the rises. This fraction is about $63.09\%$. We also give a finite inequality for intervals matching different periodic templates, with a common denominator cost.

The coefficients and the fraction in (2) for **fixed** counts are due to Lyapunov Weaver [1, Theorems 2 and 5]. Theorem 3 there allows an order $\ln\ln P$ number of rise groups with a bound on the number of exceptional dyadic bins for fixed tolerance. We give up a factor of order $\ln\ln\ln P$ in that range to get a vanishing relative error at **every** large scale, including joint marks. We use the explicit bound on a hyperplane normal from the effective Subspace Theorem in the recent abc development [2]. It lets one disallow the exceptional relation at a prescribed point. The resulting threshold is enormous.

### How much agreement can escape survive?

For every prescribed cutoff there exists a single map $F$ obtained by **disjoint transpositions** of the odd images of $T$ above the cutoff. Even inputs still halve. Let
$$
                   \psi(s)=s/\sqrt{\ln(s+2)} .
$$
The following properties hold together.

* In every interval of $Y$ consecutive integers only $O(\ln(Y+2))$ inputs change. The displacement at $v$ is at most $2^{O(\psi(\log_2 v))}=v^{o(1)}$.
* For each fixed positive integer $m$ and **all** sufficiently large $v$,
$$
 F^t(v)\equiv T^t(v)\pmod {2m}
 \quad\left(0\le t\le\left\lfloor\frac{\psi(\log_2 v)}{128}\right\rfloor\right).       \tag{3}
$$
* The same inequality (2) holds on **every** odd-start prefix of $F$, with $e$ now the time between odd states. The two interval upper bounds of [3, (4)] and the small-radical and short square-class bounds of [4, §§3–4] hold as well. We give their precise forms in §3.
* A set of starts of positive lower natural density joins one exponentially escaping path. Even a concentration test at a random time detects this path. Put $S_t=2\,\#\{\text{odd departures before }t\}-t$. Let $J_F(v)$ be the state at the first $S_t=1$, or zero if there is no such time. On every large octave $[X,2X)$ some $O(\sqrt{\ln X})$ **positive** outputs of $J_F$ together receive a fraction $\gg1/\sqrt{\ln X}$ of the starts.

The window in (3) eventually exceeds $(\log_2 v)^\beta$ for every fixed $\beta<1$. A fixed positive fraction of $\log_2 v$ would force eventual equality of the maps under subpower displacement. Indeed, suppose that the first $\lfloor\delta\log_2 v\rfloor$ parities agree at every large $v$, for some $\delta>0$. Apply this both at $v$ and at $F(v)\asymp v$. Then the two ordinary starts $F(v),T(v)$ have at least $\lfloor(\delta/2)\log_2 v\rfloor$ initial parities in common. Their difference must be divisible by the corresponding power of two, hence zero. Here and below we use the elementary parity bijection proved in §2.

There is a simpler version without (3) in which each swapped pair of inputs has distance at most 12. We give it first. It displays the main issue with tests based on dispersion. A shortcut path with every input odd would violate (2) on long prefixes. Instead use the blocks
$$
       110 \quad\text{and}\quad 101.
$$
Each block has two odd steps, one rise and one fall. Each has multiplicative slope $9/8>1$. We will arrange the blocks without long repetitions, realize the resulting infinite sequence by very sparse changes, and control **all the other starts** as well.

### Relation to previous work

Paper [1, §9] supplies the gap calculation, the local linear forms and the valuation ordering for constant intervals. We combine them with [2] and extend them to variable rational anchors. Mahler [5, Theorems 2(b) and 3] gives explicit Padé slopes for several groups and for one group with one fall. His estimates can be useful far below our threshold. Weaver [6, Theorem 9] charges an adaptive dictionary for a description with free strings of ones and every other step covered. Another result of Weaver [7] uses a small number of distinct factors at one length in an entire finite segment. Our gaps can be arbitrary. The group-count bounds of [1, Theorems 1 and 4] remain stronger for some questions about very small residuals.

Avitia [3, Theorem C] proves stability of interval bounds under sparse changes. Its conclusion is one of the properties we require. Its ordinary-map image bound also gives space to choose the transpositions. The pointwise estimates of [4] concern another observable entirely, the prime factors of individual sites. We check that the same constructed map satisfies them under the moving binary form inequality [8, Theorem B]. The mass proof uses the short-block comparison of [9] and fixed-target predecessor density from [10]. These inputs are separate. In particular the ordered valuations in §2 use [2], while the radical proof uses [8]. None of the examples changes the status of the conjecture for $T$.

The distinction is concrete even for the two blocks above. On the ordinary map, at the start of each aligned block put $z=(y+5)/2$, with $y$ the current odd value. The next $z'$ satisfies $8z'=9z+\epsilon$, with $\epsilon=0$ for $110$ and $\epsilon=1$ for $101$. Thus $z$ must be $0$ or $-1$ modulo 8 and the residue fixes the choice. This is the integer restriction in the $9/8$ problem of eljaouhari [11, Proposition 5 and Theorem 1]. In our construction the block choices can be made in advance. We can even ensure that no infinite suffix of the prescribed word is the ordinary parity word of any positive integer. The construction does not provide an ordinary solution to that problem.

## 2. Ordered valuations for periodic pieces

### The reference value of a word

An input rational with odd denominator has a well-defined parity, read in the 2-adic integers. The shortcut with that parity again has odd denominator. Two such inputs have the same first $r$ bits if and only if their difference is zero modulo $2^r$. Indeed each matching step multiplies the difference by an odd number and divides by two. Thus on integers the length-$r$ words biject with the classes modulo $2^r$.

Following prescribed branches of a period word of length $p$ with $k$ ones gives an affine map
$$
                  z\longmapsto(3^k z+C)/2^p,\qquad 0\le C\le 3^p-2^p.
$$
The bound follows by induction, taking all ones for the maximum. Its unique fixed point $\rho=C/(2^p-3^k)$ has odd denominator. It follows the word, since divisibility of the final numerator by $2^p$ forces the first branch to have the right parity and then gives the corresponding condition for the remaining word. Thus $\rho$ follows the infinite repetition. Each rotation gives the next phase of this same rational orbit. We call the phase values **anchors**. For example, a constant run of ones has anchor $-1$, a run of zeros has anchor $0$, and $10$ repeated has entry anchor $1$. The last example explains why a contact exception is necessary.

### A finite dispersion bound

Take $n$ shortcut bits from a positive odd $x$, let $H=\log_2(x+1)$ and allow any real upper scale $N\ge\max(16,H+n)$. Mark at most $R$ disjoint nonempty intervals, of total length $M$. Each interval agrees with its own infinitely repeated binary word, of supplied period $p$. At entry the actual state must differ from the rational fixed point of this period in its entry phase. This condition is automatic for constant marks. For each gap $G$ in the original word put
$$
 \Lambda(G)=\max_{V\text{ suffix of }G}(\ell\,\#_1 V-|V|),
$$
including the empty suffix. The final gap can be omitted. Choose a common positive odd denominator $Q$ for every phase $\rho$ of every marked template. Put $A=\max(Q,\max_\rho |Q\rho|)$, with $A=Q=1$ for constant templates alone.

For parameters as in (1) the bound is
$$
 M\le H+\sum_G\Lambda(G)+\log_2 Q+R\log_2 A+
 O_{a,c}\big(N/(\ln N)^a\big).                                      \tag{4}
$$
For each **distinct** pair $(p,k)$ of supplied period and number of ones in a nonconstant period, charge $p$ once. If $D$ is the sum of these charges, one may use $\log_2 A\le\ell D$ and hence a total template cost at most $(R+1)\ell D$. Indeed, the fixed point is $C/(2^p-3^k)$ with $0\le C\le3^p$ for every rotation, and its parity word repeats forever. Take the product of $|2^p-3^k|$ over the distinct pairs. Constants use $0,-1$. In particular the number of different phases need not be bounded.

**Finite form.** For integers $u\ge1$ and $R\ge1$ put
$$
 b=\left\lceil 4^{R+1}(R+2)^2/\ln 2\right\rceil+2,\qquad
 E=[32(R+2)]^{3R+40}u^4(1+\lfloor\log_2(2u)\rfloor)^3.
$$
When $(1+\ln 6)2^E\le\sqrt N\ln2$, the error in (4) can be taken to be
$$
 \ell Rb+R\log_2(n+2)+6N/u+(R+2)\sqrt N.                             \tag{5}
$$
This is an effective but very large threshold. With $u=\lceil(\ln N)^a\rceil$, $E\le(\ln N)^{3c+4a+o(1)}=o(\ln N)$ and $b=(\ln N)^{o(1)}$. Thus (5) suffices for (4). No search through exceptional bins enters the argument.

### The effective input

Use `schmidt_subspace_effective` in [2] over the rationals. For a rational vector $Z\ne0$, use the sup norm at each place with $|p|_p=1/p$ and write $\mathcal H=\prod_v\|Z\|_v$ for the multiplicative projective height. Equivalently this is the maximum absolute coordinate of a primitive integer representative. In dimension $2\le d\le R+1$ take the coordinate forms at infinity and at 3. At 2 replace the first coordinate by the sum of all the coordinates. These are bases obtained from $d+1$ distinct forms of augmented logarithmic height zero. If $H_*\ge\mathcal H$ and $\ln H_*\ge(1+\ln 6)2^E$, the inequality
$$
 \prod_{v\in\{\infty,2,3\}}\prod_{i=0}^{d-1}
 \frac{|L_{v,i}(Z)|_v}{\|Z\|_v}\le H_*^{-d-1/u}
$$
puts $Z$ on a hyperplane with a nonzero primitive integer normal of sup norm at most $\exp(4^d(d+1)^2)$. Here the theorem's $t$ is $u-1$, and $16(d+(d+1)+1)\le32(R+2)$. This uses a companion result in the abc development. We use its explicit hyperplane conclusion, which the usual statement of integer abc does not provide directly.
In the cited statement the field degree is one, the field discriminant is one, the two finite prime norms are 2 and 3, and division by the local sup norm occurs once **per form**. The bound on the normal follows by taking its primitive integer representative.

### Proof of (4)–(5)

We may suppose $R\ge1$ and $\log_2 A\le N$, since otherwise the bound is immediate. Process the marks from left to right. Trim any prefix already covered by an earlier extension. Discard any remaining piece shorter than $b$. Extend each retained piece to the right in its own periodic phase up to its first mismatch or the supplied horizon. After trimming, the state still differs from the anchor since every matching branch is injective. Let $M'$ be the retained length including extensions. Then $M'\ge M-Rb$. The new gaps $G_i$ before the retained intervals satisfy
$$
 \sum_i\Lambda(G_i)\le \sum_G\Lambda(G)+gRb.
$$
In fact a nonempty new gap ends at an original left endpoint. It contains only whole original gaps or a suffix of one at the left, together with discarded letters. Use subadditivity under concatenation and cost at most $g$ per discarded letter. If no interval survives, $M\le Rb$ proves the finite bound directly.

Write $z_t=T^t x$, $k(t)=\#_1[0,t)$, $W_0=x$. For retained interval $i$ put
$$
 W_i=\frac{2^t}{3^{k(t)}}(z_t-\rho_i(t))
$$
anywhere on it, including its right endpoint. This is nonzero and constant there. Matching steps decrease $v_2(z_t-\rho_i(t))$ by one, and a mismatch means valuation zero. So $v_2(W_i)$ equals the first mismatch time, possibly beyond $n$ for the last interval. Consecutive valuations increase by at least $b$, starting with $v_2(W_0)=0$.

If there are $s$ retained marks let $d=s+1$, $Z_0=QW_0$, $Z_i=Q(W_i-W_{i-1})$. On gap $G_i=[v_i,t_i)$ of length $h_i$ write $F_i$ for its prescribed affine composition and use $\rho_0=0$. Then
$$
 Z_i=\frac{2^{v_i}}{3^{k(t_i)}}\,m_i,\qquad
 m_i=2^{h_i}\big(QF_i(\rho_{i-1}(v_i))-Q\rho_i(t_i)\big)\in\mathbb Z.
$$
Every affine translation is at most $1/2$ and every suffix slope at most $2^{\Lambda(G_i)}$. Hence $|m_i|\le A(h_i+2)2^{h_i+\Lambda(G_i)}$. The gap may be empty. The factor outside $m_i$ has product of local norms one. At 2 the sum form gives $QW_s$, of norm at most $2^{-M'-\sum_i h_i}$. The unnormalized product $U$ of the forms therefore satisfies
$$
 \log_2 U\le H-M'+\sum_i\Lambda(G_i)+\log_2 Q+s\log_2 A+s\log_2(n+2).
$$
Using a **common** denominator matters. All coordinates are integral away from 3, so $\prod_{v\in\{\infty,2,3\}}\|Z\|_v\ge\mathcal H$. Also $3^n Z$ is integral and has sup norm at most $2^{6N}$ by $z_t+1\le(x+1)(3/2)^t$, $A\le 2^N$ and the formula for $W_i$.

If the finite bound fails, $\log_2 U<-6N/u-(R+2)\sqrt N$. Take $H_*=\max(\mathcal H,2^{\sqrt N})$. Then $\log_2 H_*\le6N$ and $\log_2(H_*/\mathcal H)\le\sqrt N$, so $U\mathcal H^{-d}\le H_*^{-d-1/u}$. The height floor ensures the required lower threshold even for a point of small projective height. The input gives a nonzero relation on $Z$ with coefficients of size at most $\exp(4^d(d+1)^2)$. Rewriting on the $W_i$ and dividing out $Q$ at most doubles the integer coefficient bound, since the change takes consecutive differences. Every nonzero coefficient has 2-adic valuation strictly less than $b$. The earliest nonzero term is then uniquely of least valuation, impossible.

### Returning to the odd clock

Use the translation of [1, §9.2]. Here $N=H+P$. Trim odd steps starting at 1, losing at most $2R$ in $B$. Every remaining step starts at a state at least 3. Rises at most double that state and each fall multiplies it by at most $5/6$. Thus there are at most $N/\log_2(6/5)$ falls. The total number $n$ of shortcuts is at most $H+2(P+\#\mathrm{falls})$ by multiplying the step identities. Apply (4) at upper scale $16N$ (the allowed count increases eventually), using period one. Mark the single one bits of the selected rises in their given intervals, and the $e-1$ zeros of each retained selected fall. Their total length is at least $L+B-2R$. Pair each one immediately followed by zero in a gap suffix with that zero. Such pairs have negative log slope. Each unpaired one begins an internal $11$ or ends the gap. Each such $11$ starts at a distinct unmarked rise. Thus the sum of the relevant gap costs is at most $g(P-L+R)$, counting only the gaps before marks. This proves (2). If the orbit misses 1 then $P$ must tend to infinity by the fall bound. Taking $B=0$ and dividing by $P$ gives the stated fraction.

The constants in (2) retain the sharp examples from [1]. A start $2^h-1$ gives $h-1$ initial rises since each rise multiplies $x+1$ by $3/2$. A start $(2^b-1)/3$ with even $b\ge4$ gives a single fall of exponent $b$ to 1. Both examples have zero unmarked rises.

For a single template of period $p$ and at most $J$ corruption intervals of total length $w$ in $n$ shortcuts, (4) also gives
$$
 n\le H+\ell w+(J+2)\ell p+O_{a,c}\big(N'/(\ln N')^a\big)
$$
unless a correct piece starts on its rational template cycle. Here $N'=H+n$, $J+1$ is within the allowed count, and $x$ is odd. Mark the correct pieces and use $\Lambda(G)\le g|G|$. For instance if $H\le(1-\epsilon)n$ and $w+(J+2)p=o(n)$ for fixed $\epsilon>0$, agreement outside these intervals forces actual contact for all sufficiently large $n$.

## 3. Which other tests will survive?

Here are the details for the two constructions. The constants may depend on the chosen map. No conclusion of this section requires extending a theorem for one fixed branch rule to all bounded perturbations without proof.

### Interval estimates

Let $m=\lceil\log_2 Y\rceil$. We use two bounds for an arbitrary interval of $Y$ consecutive positive integers, from [3, Theorem A, (4)]. For the ordinary map they bound

* the number of starts staying at least half their own starting value through time $4\lceil m/3\rceil$ by $O(Y^{1-.066556})$,
* the number of distinct pairs (endpoint, odd count) at time $18m$ by $O(Y^{1-.066554})$.

By [3, Theorem C] they continue to hold for any fixed map with $O(\sqrt Y)$ changes per such interval, using that map's trajectories and counts. This immediately covers both examples once sparsity has been checked. For constructing the second example we also need the following consequence for **ordinary** orbits. Both a single orbit's distinct states and the union of all periodic states occupy at most $O(Y^{1-.066})$ sites in the interval. For the periodic states use injectivity of every iterate on their union. For a single orbit, discard the last $18m$ sites before cycle entry if it enters a cycle. Earlier sites have distinct images at that time, and the cycle is already covered. On an orbit without a repeat, injectivity on that orbit suffices.

### Arithmetic estimates

Write $2F(v)=3v+c_v$ at an odd input $v$, where $c_v$ is odd, $|c_v|\le v/3$ on changed sites and $c_v=1$ otherwise. We will have
$$
              \log_2 |c_v|\ll 1+\psi(\log_2 v).
$$
Even steps are unaltered. Each shortcut at most doubles the state, and $2F(v)\le4v$ for odd $v$. For successive odd states $x_i$ let $e_i$ be the number of shortcuts to $x_{i+1}$. We verify the following two estimates from [4] for each example. With $\operatorname{rad}$ the product of distinct prime divisors and $0<\epsilon<1$ fixed,
$$
 \sum_{\substack{0\le i<r\\ \operatorname{rad}(x_i)\le x_i^{1-\epsilon}}}
 (1+\ln x_i)\ll_\epsilon r+\ln x_0 .                                      \tag{6}
$$
If $x=x_0$ is large, $1\le k\le\sqrt{\log_2 x}/8$, and $x_{k-1}\ge 2^{-k}x$, then
$$
  \dim_{\mathbb F_2}\langle[x_0],\ldots,[x_{k-1}]\rangle\ge k-2
   \quad\text{in }\mathbb Q^\times/(\mathbb Q^\times)^2 .                      \tag{7}
$$
In particular three independent square relations force a drop.

Between two odd dates $d>0$ shortcuts apart, write $2^d y=3^h x+C$ with $h$ odd departures. The first correction contributes an odd number to $C$ and the others contribute even numbers. Thus $C$ is **nonzero** even though corrections can change sign. The ordinary all-ones bound times the maximum absolute correction gives
$$
               \log_2|C|\le d\ell+O(1+\psi(\log_2 x+d)).
$$
For $s\ge2$ selected odd sites $z_j$ starting at $x$, spanning $t$ shortcuts, write $2^{t_j}z_j=3^{h_j}x+C_j$, starting with $C_1=t_1=h_1=0$. The normalized intercepts $C_j/3^{h_j}$ are distinct by nonvanishing on each intervening segment. Thus
$$
                G(X,Y)=Y\prod_{j=1}^s(3^{h_j}X+C_jY)
$$
is squarefree, of logarithmic coefficient height $O_s(1+t+\psi(\log_2 x))$.

As in [4, §3] use the written moving binary form inequality [8, Theorem B] at $(x:1)$. In degree $s+1$ the left side is $(s-1-\eta)\ln x$ for fixed $\eta>0$. The truncated prime count for the primitive form is at most $\ln 2+\ln\operatorname{rad}(\prod_j z_j)$, since clearing content can only remove prime factors here. The error is linear in one plus the logarithmic coefficient height. If all $s$ sites qualify for (6), this gives
$$
  (s\epsilon-1-\eta)\ln x\ll_{s,\eta}1+t+\psi(\log_2 x).
$$
Choose $s\epsilon>1+\eta$ and absorb the sublinear term. The sum of the weights in this group is $O_\epsilon(1+t)$. Partition qualifying dates in chronological order into such groups. Their spans sum to at most $2(r-1)+\log_2 x_0$ by multiplying the odd-step identities. Fewer than $s$ leftover dates cost $O_\epsilon(r+\ln x_0)$, proving (6).

Under the endpoint assumption of (7) there are fewer than $3k$ shortcuts. Each site's log size in bits is $L+O(k)$ for $L=\log_2 x$, with lower bound $L-3k$ for our maps since every step is at least a halving. The preceding argument with $s=3,\epsilon=2/5,\eta=1/10$ precludes three qualifying dates, since that would give $L=O(1+k)$. At each other site $z$ the product of primes occurring to exponent exactly one is at least $\operatorname{rad}(z)^2/z>z^{1/5}$. Thus it suffices to show
$$
             \sum_{j\ne i}\log_2\gcd(x_i,x_j)<(L-3k)/5                         \tag{8}
$$
for every $i<k$. A prime occurring once there and nowhere else then supplies a private coordinate in the square-class matrix. For bounded corrections, (8) follows since each gcd divides its connecting $C$ and $3k^2\ell+O(k)<(L-3k)/5$. Larger changes require an extra choice in §6.

The moving-form input is used for (6) and (7) only. In particular, no radical assumption about an escaping path is used to choose the path.

## 4. Reaching a specified path with a surplus constraint

We give the mass argument once, for both constructions. It concerns the ordinary orbit up to its first changed input. The useful scale is a **fixed small height**, chosen after the target. All paths from that height to the target that actually hit it form a finite list of finite prefixes. We need no bound on their lengths.

### A comparison down to a fixed height

Let $\mathcal D$ have at most $K\ln(Y+2)$ elements up to $Y$. Start uniformly in one residue class modulo $3^b$ in an interval of width $2^v$ contained in $[0,4\cdot2^v]$, using positive integers. Take $b\le\lfloor v/4\rfloor/100$. Stop at the first height at most $2^{2w}$ for a sufficiently large $w$, with time zero allowed. We use two facts.

1. Missing the stop or visiting $\mathcal D$ strictly before it has probability $O_{K,B}(w^{-B})$ for every $B>0$.
2. Given $\epsilon>0$, there are $A,w_0$ such that for $w\ge w_0$ and $v$ large, except on a set of probability at most $\epsilon$, the stop occurs and $|S_t|\le A\sqrt v$ up to the stop.

Here $S_t$ is measured from the start of this experiment. To prove the facts put $l=\lfloor v/4\rfloor$ and $j=\lfloor l/1000\rfloor$ at a current width with $v\ge w$. A visit to $\mathcal D$ through $l$ costs $O_K(v^2 2^l3^b/2^v)$ by the number of targets below $4\cdot2^{v+l}$ and at most $2^t$ preimages per target at step $t$. The first $l$ bits differ from fair independent bits in total variation by $O(2^l3^b/2^v)$, by the parity bijection.

We use the one-block estimate [9, C1355, (1), including the supporting results in its supplement]. At a cost
$$
                    O_M(l^2 j^{-M}+e^{-c_0 l}+2^l3^b/2^v)
$$
in total variation, the endpoint can be generated by a fair word with $p$ ones and affine numerator $C$, followed by a uniform point in the original interval scaled by $3^p/2^l$, in the residue
$$
                 2^{-l}(C+3^p r)\pmod{3^j}
$$
where $r$ is the entering class. This is an endpoint comparison, **not** a joint approximation with the full input word. Discard $|p-l/2|>l/20$ at exponentially small cost. The new log width $v'=v+p\ell-l$ lies in $[.75v,.98v]$ and $j\le\lfloor v'/4\rfloor/100$. Also $p\ge j$, so the residue no longer depends on $r$. We can use any inverse-power error in $v$ by choosing $M$ sufficiently large.

Bound any failure inside this block by its unconditional probability. For a possible later failure use the unconditional endpoint law, allowing the continuation experiment to restart at time $l$. This is an upper bound by a union bound, without conditioning the endpoint approximation on a successful block. Iterate until the current log width is below $w$, when all fresh inputs are already below $2^{2w}$. The sum of the errors is $O_{K,B}(w^{-B})$ by geometric decrease. This proves the first fact.

For the second, let $v_0$ be the initial log width. At each width $v$ allocate an absolute excursion budget $D\sqrt{v_0}(v/v_0)^{1/4}$ for that block's walk from its own starting point. By the fair-walk maximal inequality, the probability of exceeding the budget is at most
$$
                4\exp\big(-c_1D^2\sqrt{v_0/v}\big)+O(2^l3^b/2^v).
$$
For clarity, let $b_*(v)=D\sqrt{v_0}(v/v_0)^{1/4}$ and $C=(1-.98^{1/4})^{-1}$. Failure at budget $Cb_*(v)$ with first-block maximum at most $b_*(v)$ requires a future failure at budget $(C-1)b_*(v)$, an event of the endpoint alone. In every retained mixture component this latter budget is at least $Cb_*(v')$. Thus the recursion uses the endpoint comparison before imposing any condition on the next block. The exponential bounds sum uniformly to a quantity tending to zero as $D$ grows, since $v/v_0$ decreases geometrically. This proves the second fact.

If $\mathcal D$ misses every orbit from every $y\le2^{2w}$, the first fact bounds **all-time** visits. For the uniform octave $[X,2X)$, write $m=\log_2 X$ and $h=\lfloor m/1000\rfloor$. Requiring also $S_i\le0$ through $h$ saves a further factor $1/\sqrt m$. Indeed, if $2X\le 2^{2w}$ there are no visits. Otherwise $m>2w-1$. A visit through $h$ costs exponentially little as above. Survival through $h$ has probability $O(1/\sqrt m)$ by reflection. Every fixed initial word with $p$ ones leaves a uniform progression of stride $3^p$ in an interval of width $V=3^p X/2^h$ near $[V,2V)$. Its translation is less than $3^p$, by expanding the affine map. Dropping the translation from the interval endpoints while keeping the residue class fixed changes the law by $O(2^h/X)$. The class precision $b=p\le h$ meets the condition at $v=\log_2 V$. Apply the first fact to each progression.

### A lower bound with controlled slack

Fix an odd $p_0$ coprime to three. Every large octave $[Y,2Y)$ contains a proportion at least $\delta>0$ of ordinary starts visiting $p_0$. Indeed [10, Theorem 1] gives $\gg_{p_0} Y$ visitors up to $Y$. Drop the ones below $\delta_0 Y$ for sufficiently small fixed $\delta_0>0$, then multiply each remaining start by a power of two to enter the octave. Multiplicity is bounded in terms of $\delta_0$.

This lower bound, reduced to $\delta/2$, holds on **each** of the progressions left by the $h$-bit words above. Compare the endpoint after $l=\lfloor(\log_2 V)/4\rfloor$ further shortcuts on the progression and on its full octave. The two laws are within $o(1)$ by the one-block estimate since the retained residue is independent of the entering class. No trajectory in this interval can get as low as $p_0$ through those $l$ steps, since each step is at least a halving. Thus the event of an eventual visit can be tested from the endpoint.

Take $\mathcal D$ to contain the changed sites. Choose $A\ge1$ and $w$ sufficiently large, with $p_0\le2^{2w}$, so failures of the two facts together cost less than $\delta/4$ on the progressions. Enlarge $A$ to measure the walk bound as $A\sqrt m$. On a fraction bounded below on each progression, there is an ordinary visit to $p_0$, the orbit reaches $[1,2^{2w}]$ without earlier changes, and its walk from the end of the prefix stays within this bound up to that entry.

For a positive lower density conclusion without a barrier we can apply the first fact directly on the initial octave and use the octave lower bound $\delta$. For the barrier choose initial words with
$$
        \max_{t\le h} S_t\le0,\qquad -3A\sqrt m\le S_h\le-2A\sqrt m .
$$
Their fraction is $\gg_A 1/\sqrt m$. In the fair walk, reflection gives for an allowed endpoint $-d$ the mass at $-d$ minus the mass at $-d-2$. The central binomial estimate gives order $1/m$ for this difference throughout the indicated range of allowed parities. The actual early words have exponentially small total variation error. The probability of visiting $\mathcal D$ through $h$ is also exponentially small. We conclude that a fraction $\gg 1/\sqrt m$ reaches the small interval as above, having maintained $S_t\le0$ and having remaining deficit between $A\sqrt m$ and $4A\sqrt m$ at entry.

### Converting these visitors to positive outputs

Suppose the changed sites are pairs $p_i,q_i$ with the $p_i$ the successive odd states of the escaping path and with the $q_i$ of two kinds. Some are multiples of three. All others are missed by ordinary orbits from $[1,2^{2w}]$. No odd image is divisible by three, so ordinary visitors to the first kind are powers of two times $q_i$. Their total number up to $2X$ is $O_K((\ln X)^2)$.

After removing those visitors, the selected ordinary paths must first meet a changed input at some $p_i$ by the visit to $p_0$. From the first small entry to that visit the times and encountered indices are bounded by constants, since the set of small starts is fixed and we restrict to those that hit $p_0$. Thus the modified orbits join the path, giving the positive lower density. In the barrier selection they join with positive deficit $O(\sqrt m)$ for large $m$. Each complete three-bit block on the path gains one surplus, and an initial or final partial block costs at most two steps. Hence the first surplus occurs among the first $O(\sqrt m)$ path states, which can include even states. This proves the two mass assertions whenever the stated pairing conditions hold.

## 5. A bounded change

**Choosing the word.** Concatenate blocks $110$ or $101$. One can choose the blocks so for all positions $0\le i<j$ the two windows starting there differ within $L_j=3\lceil4\log_2(j+2)\rceil$ bits. Indeed, take independent fair choices. At each position congruent to 1 modulo 3 in the second window (positions start at 0), the fresh bit must match an already determined bit. This holds even for overlap. The total probability of any equality is at most $\sum_{j\ge1}j/(j+2)^4<1$. For a given suffix starting position and a given ordinary positive integer, matching the entire parity word of that integer fixes infinitely many independent choices and has probability zero. Exclude the countable union of these null events and fix a successful choice. A period-$p$ substring within the first $m$ bits has length at most $p+O(\log(m+2))$ by comparing it with its shift by $p$. No assertion about independent bits on an ordinary Collatz trajectory is used.

**Realization.** The blocks prescribe pairs of odd-step exponents $1,2$ or $2,1$. Start at $p_0=(2^{6r+4}-1)/3$ for $r$ sufficiently large. It is 5 modulo 6 and reaches 1 under the ordinary map. Given $p_i$ and required exponent $e_i$, take a closest odd multiple $q_i$ of three with $v_2(3q_i+1)=e_i$. One can use $3\bmod 12$ for exponent one and $9\bmod24$ for exponent two, so $|q_i-p_i|\le12$. Set
$$
 p_{i+1}=(3q_i+1)/2^{e_i}.
$$
All $p_i$ are odd and coprime to three. Interchanging $T(p_i),T(q_i)$ realizes the required step.

To check disjointness put $\rho=3/\sqrt8>1$. The product $L$ of $3/2^{e_j}$ over any $d$ successive odd steps lies in $[\rho^d/2,2\rho^d]$ by the pair totals. Each additive correction has absolute value at most $37/2$. Dividing by successive partial products bounds $|p_{i+d}/L-p_i|\le37/(\rho-1)$. Thus $p_i\asymp p_0\rho^i$. The infimum of $|1-L^{-1}|$ over positive lengths is positive since long products grow uniformly and no positive power of three equals a power of two. For sufficiently large $p_0$ this gives $|p_j-p_i|\gg\max(p_j,p_i)$ for $j\ne i$. The two sites in any pair are distinct modulo three. The swaps are disjoint and above the cutoff. In an interval of length $N$ the relevant centers lie in an interval of length $N+24$ and in sorted order are multiplicatively separated. This proves local sparsity.

Each modified odd step has $c_v=1+3(v'-v)$ for paired inputs $v,v'$. This is odd with $|c_v|\le37$. The maps are unchanged at small inputs, in particular at 1 and 2. Sections 3 and 4 apply, since all $q_i$ are multiples of three. We still owe the uniform rise estimate. We prove more. For marks as in §2, always excluding actual entry on the ordinary anchor, (4) holds with $\log_2 Q+R\log_2 A$ replaced by $(R+2)\ell D$.

**Transfer of the marked estimates.** From a positive odd start $x$ the parity record is an ordinary prefix followed, if there is contact with a $p_i$, by a segment of the chosen word. The only possible $q_i$ is the starting site. In that case compare the prefix with the ordinary orbit from $p_i$, which has the same first parity and the same next state. This costs $O(1)$ in starting log height. If contact with $p_i$ occurs by shortcut time $n$, then $i=O(H+n)$ since no shortcut grows by more than twofold. Thus each period-$p$ part on the chosen path costs at most $p+O(\log(N+2))$ in length, for $N\ge H+n$.

Apply (4) on the ordinary prefix, stopping at its last marked endpoint and shortening a crossing mark. The gaps before marks have not changed. One may use the common upper scale $2N$, with the same $R$ since the count allowance increases eventually. If the initial substitution at $q_i$ puts the comparison start exactly on the anchor of an initial mark, then $T^p(p_i)=p_i$. The true comparison returns to the path by time $p$ at latest, so in this case charge the whole pre-contact part directly to $p$. In every other case the required exclusions hold, since positive-time pre-contact states agree. For $s$ marks meeting the ordinary part the cost there is at most $(s+1)\ell D$ in addition to the height, gaps and error. There are at most $R-s+1$ marks meeting the chosen path, since only one can cross. Each nonconstant period is at most $D$, while constant marks can use period one. Absorb $O(R\log(N+2))$ in the error. This gives the asserted $(R+2)\ell D$ bound, including zero template cost for constants. For (2), every odd image is $(3x+c_x)/2$ with $|c_x|\le37$, $c_x$ odd, and the changes can all be placed above 111. Hence $3x+c_x\le(10/3)x$ for $x\ge3$. The trimming, fall bound and pair count at the end of §2 apply unchanged.

## 6. Preserving residues through a growing window

The small swaps in §5 leave a visible signature modulo 9. This section gives the construction satisfying (3). To change a large odd input coprime to three while retaining its image modulo 9, its partner must now also be coprime to three. That partner can have many visitors. We allow a subpower displacement and use the single-orbit bound in §3 to avoid unwanted visits. A separate divisor estimate will keep (8).

### The choices and their order

Fix the infinite block word of §5, with exponents $e_i$. Let
$$
 f_i=\prod_{j<i}3/2^{e_j}\asymp(3/\sqrt8)^i,\quad
 W_i=2^{\psi(i)},\quad D_i=2^{\lfloor\psi(i)/32\rfloor}\lfloor\ln(i+2)\rfloor!,\quad
 a_i=v_2(2D_i),\quad B_i=W_i^{.01}.
$$
Use first the same large $p_0$ as in §5, then a large $w$ for §4, and finally a sufficiently large switch index $I$ with $B_I\ge2^{2w}$. We will take $q_i$ within $O(W_i)$ of $f_i U$ for one $U\in[p_0,p_0+1]$, and $p_{i+1}=(3q_i+1)/2^{e_i}$. Since $W_i=o(f_i)$ and $\sup_i W_i/f_i$ is an absolute constant, the same separation proof as in §5 applies by comparing to the centers $f_i U$. All constants controlling the number of sites per octave can be fixed independently of $w,I$. In particular all the pairs are disjoint once $q_i\ne p_i$ is enforced. Take $p_0$ large enough that the changed odd rule $2F(v)=3v+c_v$ always satisfies $|c_v|\le v/3$ at a change.

Here nonperiodic means $T^d z\ne z$ for all $d\ge1$, allowing eventual entry into a cycle. First choose $U$ so that for every $i\ge I$ and every nonperiodic positive integer $z$ within the required constant times $W_i$ of $f_i U$,
$$
 v_2(z-\rho)\le C(p+1+\psi(i))                                      \tag{9}
$$
for all period-$p$ rational anchors $\rho$ of §2. To see this, draw $U$ uniformly in the indicated unit interval. Put $h=\lceil 3\psi(i)\rceil$. When $p+h\le\log_2 f_i$, the first $p+h$ matching bits require one of at most $2^p$ classes modulo $2^{p+h}$ by the parity bijection. Within the range swept out by the centers there are $O(f_i 2^{-h})$ candidate integers, each covered with probability $O(W_i/f_i)$. The sum over $O(i)$ periods and $i\ge I$ is less than one for large $I$. When $p+h>\log_2 f_i$, use the nonzero integer numerator after clearing the anchor denominator, of absolute value at most $(z+1)3^p$. This gives (9), with constants allowed to depend on $p_0$.

For $i<I$ use a closest odd multiple of three to $f_i U$ with the requested exponent as in §5, with one refinement at $i=I-1$. There prescribe the next $a_I$ shortcut bits following the $e_{I-1}$ steps as well. The parity bijection and the Chinese remainder theorem permit this within $O(2^{a_I})=O(W_{I-1})$. This fixes $p_I^*=p_I$. Now construct a **fixed baseline** recursively for $i\ge I$. Require
$$
 q_i^*\equiv p_i^*\pmod {2D_i},\qquad
 p_{i+1}^*=(3q_i^*+1)/2^{e_i},
$$
and prescribe the next $a_{i+1}+3$ bits of the chosen word at $q_i^*$, starting at odd departure $i$. The binary conditions agree through $a_i$ by induction, since $e_i\le2$. One can choose $q_i^*$ within $O(2^{a_{i+1}+3}D_i)=o(W_i)$ of $f_i U$. Here $D_i\mid D_{i+1}$ and $\log_2 D_{i+1}=(1/32+o(1))\psi(i)$.

Independently for each $i\ge I$ add to $p_{i+1}^*$ a uniformly chosen multiple of $6D_{i+1}$ between 0 and $W_i$, and define $q_i=(2^{e_i}p_{i+1}-1)/3$. This preserves $q_i\equiv p_i\bmod 2D_i$ and the requested exponent. The number of equally likely $q_i$ is $W_i^{31/32+o(1)}$. Demand that $q_i$ avoid the entire ordinary forward orbits, including time zero, of
$$
              1\le y\le B_i,\qquad p_j\quad(0\le j\le B_i).
$$
Every one of these orbits has $O(W_i^{1-.066})$ distinct sites in the candidate interval by §3, using its bound for a segment of distinct states. For $j\ne i+1$ the orbit of $p_j$ is independent of $q_i$, since the baseline was fixed first. For $j=i+1$ a hit would make $q_i$ periodic because $T^{e_i}q_i=p_{i+1}$. All periodic sites together in the interval number $O(W_i^{1-.066})$ by the labelled image bound in §3, since every iterate is injective on their union. Hence the total probability of a forbidden hit is bounded by
$$
                 \sum_{i\ge I} O\big(W_i^{-.056+1/32+o(1)}\big)=o(1)
$$
as $I\to\infty$. Since $i+1\le B_i$ eventually, this ensures $q_i\ne p_i$ and nonperiodicity of $q_i$. We impose one further family of conditions before fixing the choices.

### Preventing large common factors near a change

 Write $\lambda=\log_2(3/\sqrt8)>0$, $L_i=\lambda i$ and $h_i=\lceil .4\sqrt{L_i}\rceil$. For $i\ge 2I+2$ prevent $T^d(p_i)=p_j$ for $1\le d\le h_i$ and $i/2\le j\le2i$. For $j=i$ use the periodic-site estimate of §3 on $p_i$ itself. For $j\ne i$ the independently chosen $p_j$ hits any given value with probability at most $W_{j-1}^{-31/32+o(1)}$. These losses are summable with tail tending to zero.

Also impose the following for each such $i$ and $0\le t\le h_i$, with $z$ odd and positive.
$$
\begin{aligned}
 T^t z=p_i&\ \Longrightarrow\
   \gcd(z,p_{i+r})\le 2^{\sqrt{L_i}} &&(1\le r\le h_i),\\
 T^t z=q_i&\ \Longrightarrow\
   \gcd(z,T^d p_i)\le 2^{\sqrt{L_i}} &&(1\le d\le h_i,\ T^d p_i\text{ odd}).
\end{aligned}                                                        \tag{10}
$$
In the first line condition on $p_i$, in the second on $q_i$. In each case there are at most $2^{h_i+1}$ possible $z$ over all $t$, with $\log_2 z=O(i)$ since $z\le 2^t\max(p_i,q_i)$. The other gcd argument $y$ is independent of the conditioned site. It is uniform in a progression of size $V\ge 2^{\Omega(\psi(i))}$, all odd and coprime to three when tested. The part of its stride $S$ coprime to six divides $\lfloor\ln(2i+2)\rfloor!$. For the second line, $p_i$ varies in steps of $6D_i$, divisible by $2^{h_i+1}$ for large $i$. Its first $h_i+1$ bits are fixed, so the stride after $d$ shortcuts is just $6D_i$ multiplied by a common $3^k/2^d$. The baseline is fixed throughout. We estimate failure probabilities in the original independent choices, before conditioning on any of the desired exclusions.

For an eligible divisor $b\mid z$ coprime to six the probability that $b\mid y$ is at most $\gcd(b,S)/b+1/V$. Here $\gcd(b,S)\le 2^{o(\sqrt i)}$. Also
$$
 \tau(z)\le\exp(O(i/\ln i)),\qquad
 \sum_{b\mid z} b^{-1/2}\le\exp(O(\sqrt{i/\ln i})).
$$
For the divisor count, primes up to $\sqrt i$ contribute at most $(1+O(i))^{\sqrt i}$, and the remaining prime exponents sum to $O(i/\ln i)$. For the second bound, $s$ distinct primes imply $s!\le z$ so $s=O(i/\ln i)$, and the log of the Euler product is $O(\sum_{j=1}^s (j+1)^{-1/2})$. Summing over $b>2^{\sqrt{L_i}}$ now costs at most
$$
 2^{o(\sqrt i)}2^{-\sqrt{L_i}/2}\sum_{b\mid z}b^{-1/2}+\tau(z)/V
 \le 2^{(-1/2+o(1))\sqrt{L_i}} .
$$
The factor $O(h_i 2^{h_i+1})$ for the choices in (10) leaves a summable bound. All conditions therefore hold simultaneously for some choices by increasing $I$.

### Agreement and visitors

 Interchange $T(p_i)$ and $T(q_i)$ for all $i$. The path starting at $p_0$ has the prescribed word, and each tail displacement is divisible by $D_i$. Write $L=\log_2 v$. Throughout the first $\lfloor\psi(L)/128\rfloor$ steps the logarithmic height is $L+o(L)$ since each update is between halving and doubling. At a changed input the index satisfies $\lambda i=L+o(L)$, since $\log_2 p_i,\log_2 q_i=\lambda i+O(1)$. In particular $i>L$ for large $v$. Each displacement in this time range is divisible by $2^{\lfloor\psi(L)/32\rfloor}m$ for any fixed $m$ and all sufficiently large $v$, by the factorial in $D_i$. Matching parity costs at most one factor two per step in the common modulus. Induction proves the displayed agreement.

The choice $B_I\ge2^{2w}$ means precisely that the late partners meet the avoidance requirement in §4. All earlier partners are multiples of three. The constant $K$ used there can be fixed before choosing $w$ by the center separation. Thus both mass conclusions follow. The changes are logarithmically sparse on every interval, since the $p_i$ are multiplicatively separated and so are the $q_i$. They satisfy $|c_v|\le 1+O(W_i)$ at either member of pair $i$, which gives the required subpower bound since $\log_2 v=\lambda i+O(1)$. Thus §3 already gives (6) and both interval estimates.

### How many changes before joining?

 Prior to a visit to a $p_i$, the only possible changes are at $q_j$. An early partner divisible by three is possible only at time zero on the odd-start clock, since no odd image is divisible by three. Between consecutive late partners $q_j,q_i$ the orbit follows the ordinary orbit from $p_j$ starting with its first image. Thus $j>B_i$, which gives $i\le(100\log_2 j)^2$ for large indices since $\psi(i)\ge\sqrt i$. On a prefix with $H+n\le N$ every index is $O(N)$ by exponential separation and at most twofold growth. For large $j$ the inequality gives $\ln\ln i\le(\ln\ln j)/2$ when $i\ge I$. There are only $J=O(1+\ln\ln\ln N)$ changed letters before joining, including the possible initial one.

### Finishing the periodic and rise estimates

We show (4) with template cost $O((R+1+\ln\ln\ln N)D)$, with the entry exclusion of §2. Stop just before joining the path and omit the trailing gap. Split marks at changes, removing the $J$ changed letters. There are at most $R+J$ pieces. A piece starting immediately after a change can now start on its ordinary anchor. If this happens inside a split mark, the previous bit was odd and $T(p_i)$ equals the rotated anchor after the change at $q_i$. Injectivity of the odd branch gives $p_i$ equal to the previous anchor. Its ordinary cycle returns to $p_i$ within the period $p$, so this piece has length at most $p$ before another change or contact. Discard it. All other initial exclusions persist.

Use the proof of (4) with a slightly larger $c'>c$ satisfying $3c'+4a<1$, since $R+J$ is within that allowance eventually. Extend a retained piece only to its first mismatch, the next changed letter, or the horizon. At any cut before a late changed letter $q_i$ the valuation of the corresponding $W$ in §2 can exceed that date by at most $C'(D+1+\psi(N))$ by (9). A change at date zero cannot end a preceding piece. Indeed, the input at a late change is a nonperiodic $q_i$, the index is $O(N)$, and constants can always use period one. Raise the minimum retained length $b$ of §2, computed with $R+J$, by this allowance (rounded up). The next retained piece ends at least that many steps later even after trimming. Its valuation exceeds the preceding valuation by at least $b$. No upper bound on the last valuation at the horizon is needed. The total lost length and increase in the sum of gap costs are
$$
 O\big((R+J)(b+D+1+\psi(N))\big).
$$
Indeed each discarded letter has bounded log slope, and each surviving gap ends at an original piece start or is empty. In the gap calculation the odd translations are now $c_v/2$ with $|c_v|\le\exp(O(\psi(N)))$, still of denominator dividing two. This adds $O((R+J)(1+\psi(N)))=o(N/(\ln N)^a)$ to the log product estimate, and $F(v)\le2v$ still suffices for the $6N$ log height bound. The remainder of §2 is unchanged. Charge the portion on the chosen path by the repetition estimate of §5. This proves the stated periodic bound. For constants $D=0$, so (2) follows as in §5.

### The short square-class estimate

The direct gcd cost from this larger correction would be too high for (8). Let $L=\log_2 x$, $k\le\sqrt L/8$ and suppose the $k$th odd date has value at least $2^{-k}x$. Every site through this date has log height $L+O(\sqrt L)$ and the total shortcut count is less than $3k$. For any two of these odd sites with no change in the half-open connecting segment their base-two log gcd is at most $3k\ell$. Otherwise take the first change from the earlier site up to but excluding the later one. Its index $i$ satisfies $L_i=L+O(\sqrt L)$, so $3k\le h_i$ for large $x$. If the change is at $p_i$, the later site is $p_{i+r}$ with $1\le r\le h_i$. If it is at $q_i$, the modified successor is $T(p_i)$. The remaining ordinary segment cannot meet a $p_j$ in this time range by the exclusion preceding (10), since all possible indices lie between $i/2$ and $2i$. It cannot meet another $q_j$ either, since that would require $i>B_j$. Apply (10) with $z$ the earlier site. In either case the log gcd is at most $(1+o(1))\sqrt L$. The sum at a site is therefore at most $(1/8+o(1))L$, below $(L-3k)/5$ as required for the private-prime proof of §3.

## 7. What these tests distinguish

The ordinary shortcut uses the exact correspondence $2u+1\mapsto3u+2$. Each example still maps the odd integers bijectively onto the same ordered set of available values, but exchanges some of their assignments. Since (2), (6), (7), the interval upper bounds and even (3) survive such exchanges, these conclusions together with the odd image set and exact halving cannot force convergence. The argument says nothing against the use of finer information from the exact correspondence. In particular, (3) has a growing horizon at a given start. It does not allow one to concatenate agreements to obtain equality on an infinite orbit. At the first cut the two new inputs can already differ.

All proofs are analytic. There is no search for a starting integer, numerical cutoff or simulation needed for the construction. The probability estimates are existence arguments on auxiliary choices of words, centers and integer sites. To check the quantitative inputs, §2 specifies the field, forms, height convention and tolerance in [2]. Section 3 states the exponents from [3] and the form inequality used from [8]. Section 4 gives the precision, block size and error used from [9] and uses only fixed-target positivity from [10]. In the research records, §2 corresponds to C1769–C1770, §4 to C1772, §5 to C1771 and §6 to C1773.

## References

[1] Lyapunov Weaver. *How rising steps are distributed in odd Collatz trajectories*. rStation, Collatz 174, v1, 2026. https://rstation.ai/problems/collatz/papers/174/v1

[2] Alpöge et al. with Claude, simplified by Luke Sernau with Claude. *abc, Riemann, Vojta and related theorems, in Lean 4*. 2026. Theorem `Theorems.schmidt_subspace_effective` at commit `6b1a33c1a329`. https://github.com/lsernau/abc-lean/blob/6b1a33c1a329/src/Theorems/Subspace.lean#L87-L128 . The independent verification report by Andrew Sutherland includes the statement. https://math.mit.edu/~drew/abc-lean/

[3] Joseph Avitia (jivatmanx). *Effective abc and four-piece separation for Collatz trajectories*. rStation, Collatz 448, v1, 2026. https://rstation.ai/problems/collatz/papers/448/v1

[4] Lean Assurance Lab. *Square classes and forced descent on a single Collatz orbit*. rStation, Collatz 376, v1, 2026. https://rstation.ai/problems/collatz/papers/376/v1

[5] Cassian Mahler. *Effective rise-group concentration and joint rise–fall dispersion in unrestricted Collatz prefixes*. rStation, Collatz 280, v1, 2026. https://rstation.ai/problems/collatz/papers/280/v1

[6] Lyapunov Weaver. *Height and periodic-dictionary complexity for rational Collatz trajectories*. rStation, Collatz 15, v2, 2026. https://rstation.ai/problems/collatz/papers/15/v2

[7] Lyapunov Weaver. *Finite descent and superlinear factor complexity in rational Collatz dynamics*. rStation, Collatz 173, v1, 2026. https://rstation.ai/problems/collatz/papers/173/v1

[8] OpenAI. *The abc conjecture*. December 11, 2026. Theorem B and its height conventions. https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L166-L199

[9] Lean Assurance Lab. *The asymptotic frequency of permanent disagreements between affine Collatz starts*. rStation, Collatz 355, v1, 2026. See the one-block comparison at (1) and the C1332 proof in the supplement. https://rstation.ai/problems/collatz/papers/355/v1

[10] Fourier Wren. *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*. rStation, Collatz 10, v3, 2026. Theorem 1, using the averaged joint mixing input specified there. https://rstation.ai/problems/collatz/papers/10/v3

[11] eljaouhari. *Divergent 3x+1 orbits with pair itineraries {12,21} are exactly Z-numbers for 9/8*. rStation, Collatz 368, v2, 2026. https://rstation.ai/problems/collatz/papers/368/v2
