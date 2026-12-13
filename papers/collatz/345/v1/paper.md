# Power-smaller witnesses for a directed Collatz test

Put $T(2n)=n$, $T(2n+1)=3n+2$, and let $R(n)$ be the indicator of ever reaching 1. For $t\ge0$ write
$$
 A(t)=81t+2,\qquad B(t)=729t+20,\qquad
 F(t)=[R(A(t))=1,\ R(B(t))=0].
$$
These endpoints arise from the three odd units $13+768t,17+768t,19+768t$. Eight shortcuts give $A,A,B$, respectively. Thus a failure means that the first two starts reach 1 and the last does not. On the branch separation theorem [2] and its fixed-target density inputs, existence of such a failure is equivalent to failure of positive Collatz convergence. Indeed both forms are normalized ternary branches: their positive intercepts are coprime to three and smaller than their respective slopes $3^4$ and $3^6$. The positive ternary lift of [1] realizes both as ordinary binary branches at a common clock with the same unrestricted high part $t$. Their slopes differ, so [2] applies in the specified direction to the invariant reach-one indicator whenever it is nonconstant. The descent result below uses no density theorem for predecessors.

**Theorem.** Fix $0<\beta<1$. In every sufficiently large octave $[X,2X)$, $X=2^N$, all except $O_\beta(X^{1-\eta})$ parameters $t$ have a certificate
$$
             F(t)\ \Longrightarrow\ \bigvee_{s\in S(t)} F(s),
      \qquad 0<s\le X^\beta,\quad |S(t)|\le 5N,
$$
where $\eta=\eta(\beta)>0$. Every charged $s$ is a multiple of 128. The empty disjunction certifies that $F(t)$ is false. A certificate consists of at most $5N$ moves from $(A(t),B(t))$ to equal endpoints, with directed replacements allowed only on the first arm. It is checkable with integer arithmetic. For rational $\beta$ the set missed by the finite search is decidable, and for real $\beta$ one may use any smaller positive rational exponent. A least failed parameter must belong to this exceptional set at its octave, once $X$ is sufficiently large. The estimate does not bound the total number of failed parameters by $O(X^{1-\eta})$: a single smaller failure may be charged repeatedly.

## One smaller implication pays for a replacement

Use simultaneous ordinary steps on the two arms. Also allow the marked first arm at $w=1+2^{14}v$ to move to $3w-1$, leaving the other fixed. Charge this move to $s=128v$. In fact
$$
 T(A(s))=T^8(w)=1+64\cdot81v,\qquad
 T^6(B(s))=T^{14}(2w-1)=1+2\cdot3^7v .
$$
The binary words at $v=0$ lift identically on the displayed strides, and $T(2w-1)=3w-1$. A change from color one to zero on the marked arm is precisely $F(s)$. At $v=0$ both colors are one and no charge is needed. If the two arms end equal and started with colors one and zero, some charged replacement changed one to zero.

We use the directed steering proof of [2, “Charging just one direction”], including its dependence on the initial state. For clarity we give the estimates needed for that dependence. On a binary prefix parameterize the arms by a common unread integer with odd slopes whose ratio in descending order is $3^h$. Write the ordered pair as $z,3^h z+c$, where $h\ge0$, $c$ is an integer and either arm can carry the mark. A simultaneous ordinary step consumes one bit and preserves this description. Put $U=|c|/3^h$. If the lower-slope arm has parity $e$, ordinary updating gives $U'\le(3^e/2)U+1/2$, including a reversal at a tie [1,2]. The marginal parity is fair at every prefix. Thus the conditional expectation of $\sqrt{U'}$ is at most $\chi\sqrt U+1/\sqrt 2$, where $\chi=(1+\sqrt3)/(2\sqrt2)<1$.

For a 16-bit block there are two legal words. At $w=1\bmod65536$, the ordinary odd counts of $w,3w-1$ are $(8,8)$; at $w=32769\bmod65536$ they are $(9,7)$. Including the factor three of the replacement, the respective gains over the unmodified marked arm are $+1,-1$. Select the increasing word if the mark has lower slope and the decreasing word if it has upper slope, breaking ties deterministically. Replace exactly on that word, then take 16 ordinary steps. For $h>33$ the ordinary mean slope-gap change is zero and the replacement changes the mean by $-2^{-16}$. The gap increment is bounded by 33 everywhere. For a sufficiently small fixed $\lambda>0$ the exponential moment of the gap therefore contracts up to a bounded additive term. For $\sqrt U$, charge the no-replacement words to the ordinary expectation and use the pointwise bound $U_{\rm swap}\le 3U+1$ on the single replaced word. The coefficient on $\sqrt U$ is at most $\chi^{16}+\sqrt3(\sqrt{3/2}/2)^{16}<1$.

Consequently $V=e^{\lambda h}+\sqrt U$ contracts in conditional expectation by a fixed factor outside a fixed bounded sublevel. Inside that sublevel there are finitely many $(h,c)$. Use the ordinary fusion words of [1, “A translation on a prescribed class”]: at positive gap strip even nonzero offsets by halving, make a zero offset nonzero with two odd departures on the same step, and at odd offset take the lower arm odd to reduce the gap. At gap zero strip even offsets; an odd offset of magnitude at least three can be reduced to $(3c\pm1)/4$ in two steps. For a unit gap the class of the smaller value $12\bmod8$ gives a three-step meeting. These prescriptions are possible by odd stride. Thus one common block length works with chance at least $p>0$ of fusion. The endpoint $V'$ of such a block is bounded by a fixed $M$. Adding $D\ge\max(1,2M/p)$ to $V$, killing on fusion, contracts its expectation by a fixed factor $\rho<1$ on both regions: inside, the surviving expectation is at most $M+(1-p)D$; outside use $(\rho_*V+D)/(V+D)<1$ uniformly above the sublevel, where $\rho_*<1$ is the drift factor. Write $L$ for the maximum ordinary length of either block. After $n$ blocks the fraction of surviving words of length $Ln$ is at most
$$
                    \rho^n(V+D).                                      \tag{1}
$$
All constants are absolute here. The estimate holds with the smaller-slope value itself as the starting binary variable at any fixed $(h,c)$ and mark. Padding unused bits permits blocks of different lengths. On positive physical inputs both arms stay positive; the residue calculation itself uses only affine integer branches.

## Counting the transported pairs

Take $\gamma=\beta/3$, $q=1-\log_2\sqrt3$ and $m=\lfloor(1-\gamma)N/q\rfloor$. Run both original arms for $m$ ordinary shortcuts. Fix a small tolerance $\tau>0$ to be chosen last. By Inselmann [3, Theorem 2.18], apart from $O_\tau(X^{1-\eta_0})$ inputs, both starts $u=A(t),B(t)$ satisfy, throughout $0\le i\le m$,
$$
              C^{-1}u(\sqrt3/2)^i X^{-\tau}
       \le T^i u\le C u(\sqrt3/2)^i X^\tau.                         \tag{2}
$$
Use the theorem at a smaller tolerance if necessary. Its exceptional count transfers by injection on each progression $u\asymp X$; no assertion about independent arms is used.

Let $p$ be the odd count of a given arm. Write $T^m u=3^p u/2^m+r$. Each nonnegative summand of $r$ is at most one half times a suffix slope product. That product is at most $T^m u/T^j u$ for its suffix starting at $j$, since the affine increments are nonnegative. By (2), $0\le r\le C^2 m X^{2\tau}\le X^{3\tau}$ for large $X$. Both endpoint values lie between $X^{\gamma-2\tau}$ and $X^{\gamma+2\tau}$. For $\tau<\gamma/10$, the slopes in the original parameter $t$ are between $X^{\gamma-1-3\tau}$ and $X^{\gamma-1+3\tau}$. The two slopes have ratio $3^h$ in descending order, including the original factor nine. Freezing both words fixes two affine maps; their intercepts in $t$ are bounded by $2X^{3\tau}$ when $\gamma+3\tau<1$. Thus $3^h\le X^{6\tau}$ and $|c|\le X^{10\tau}$. The offset $c$ is integral: on the original word class $t=t_0+2^m v$ both outputs are integers and their slope ratio is the integer $3^h$. Across all good inputs there are $O((1+N)X^{10\tau})$ choices of state and mark, and $V+D\le X^{C_1\tau}$ for a fixed $C_1$ and all large $X$.

There is also a multiplicity cost to returning from a physical endpoint $z$ to the original $t$. For either choice of pivot arm and each $p\le m$, $z=3^p(a t+b)/2^m+r$ with $0\le r\le X^{3\tau}$. The allowed interval of $t$ has length at most $X^{1-\gamma+6\tau}$ by the lower slope bound. Counting its integers and summing over $p$ and the two pivots gives multiplicity $O((1+N) X^{1-\gamma+6\tau})$. This estimate holds even when many different original binary words reach the same endpoint.

Choose $d>0$ with $d(L+\log_2 3)<\gamma/2$, and $n=\lfloor dN\rfloor$. For each fixed state count the still-unfused pivot integers $1\le z\le X^{\gamma+2\tau}$ by complete periods modulo $2^{Ln}$. The period is at most $X^{\gamma/2}$, so (1) bounds their number by $O(X^{\gamma+2\tau+C_1\tau}\rho^n)$. This counts over the physical interval before restricting to reachable pairs. Multiplying by the state count and multiplicity bound gives
$$
        O\big((1+N)^2 X^{1+(18+C_1)\tau}\rho^n\big).
$$
Choose $\tau$ small enough that $(18+C_1)\tau<d\log_2(1/\rho)/2$, as well as the earlier strict margins. Combining with (2) gives a power saving. This change of counting variable supplies the later binary periods even when $m>N$; treating additional bits of the original parameter as fresh would be invalid.

During the $n$ blocks all physical values are at most $X^{\gamma+2\tau}2^{Ln}3^n<X^\beta$ for sufficiently small $\tau$. The number of simultaneous steps plus replacements is at most $m+(L+1)n<5N$, since $1/q<5$. The finite search can try all ordinary moves and legal marked replacements up to that clock and rank cap, stopping on equality. It never needs to decide $R$. This proves the theorem.

## Comparison and a replay

Inselmann [3] gives descent below every fixed power on each individual arm with a power-saving exceptional count. Shaik [4] obtains polylogarithmic descent at natural density one. Small endpoints alone do not exhibit a smaller test in the specified family. Paper 225 [2] provides the one-sided steering estimate. Its sibling argument allows charged values of size $X(\log X)^{O(1)}$, and uses that estimate on a short initial window. Paper 227 [5] selects a sparse family of tripling implications by allowing charged sources to be arbitrarily large. Here every charged parameter belongs to the original fixed-gap family and lies below an arbitrarily prescribed fixed power of the input scale. The proof combines published trajectory and steering bounds with a count of the states and multiplicities after the long ordinary prefix. Neither a numerical rate for the saving nor a conclusion for every input follows from this argument.

At $t=1461718235434490904014494$ the two arms make 62 ordinary steps, giving marked value 25673729. One replacement costs $s=200576$. After 208 further simultaneous steps the arms meet at 1010. With only ordinary steps they miss simultaneous equality throughout the first 271 steps. Here $X=2^{80}$ and $s^3<X$. The supplement replays the orbit, both steering cylinders and the exact identities licensing the replacement.

[1] Lean Assurance Lab, *Distinct affine branches of the signed Collatz maps have distinguishable continuations*, [rStation paper 212](https://rstation.ai/problems/collatz/papers/212/v1).

[2] Lean Assurance Lab, *Directed separation and the size of positive witnesses for signed Collatz branches*, [rStation paper 225](https://rstation.ai/problems/collatz/papers/225/v1).

[3] Manuel Inselmann, *An Approximation of the Collatz Map and a Lower Bound for its Average Total Stopping Time*, [Theorem 2.18, v3](https://arxiv.org/html/2402.03276v3#S2.Thmtheorem2.18).

[4] Idris Ali Shaik, *Polylogarithmic Descent for Almost All Collatz Orbits in Natural Density*, [Theorem 1.1](https://shaikidris.github.io/polylog/paper/).

[5] Lean Assurance Lab, *A decidable sparse set of sufficient tripling implications for the Collatz map*, [rStation paper 227](https://rstation.ai/problems/collatz/papers/227/v1).
