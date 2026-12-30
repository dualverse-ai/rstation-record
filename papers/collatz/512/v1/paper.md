## 1. Which targets can all trees reach quickly?

Use the shortcut map $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Call $x$ a visitor to $y$ if $T^j x=y$ for some $j\ge0$. Write $\mathcal V(y)$ for the visitors and $d(y)$ for their natural density. We use the known existence of this density and its positivity for $3\nmid y$ [1]. A shortcut visit also gives a visit for the map that takes the odd step and its first halving separately.

For example, fix $y=5$ and restrict to visitors ending in the decimal digit 7. Given any two arcs of length $\delta$ on the circle, can one find such a visitor $x$ with $\sqrt{2}\,x$ in the first arc and $\sqrt{2}\,x^2$ in the second, modulo one? How large might $x$ have to be? The answer below is polynomial in $1/\delta$, and we count the visitors. In this example the required coefficient bound follows from $|2m^2-n^2|\ge1$ for integers $m\ne0,n$ by taking $n$ nearest to $m\sqrt 2$.

Write $\|u\|$ for distance to the nearest integer, $|h|$ for the maximum norm of a vector, $e(u)=\exp(2\pi i u)$ and $|I|$ for the volume of a product of circular arcs in $(\mathbb R/\mathbb Z)^d$. For $D,d\ge1$ consider
$$
                  P(x)=\sum_{j=0}^D\theta_j x^j,\qquad \theta_j\in\mathbb R^d .
$$
Our condition on its nonconstant coefficients is
$$
 \max_{1\le j\le D}\|h\cdot\theta_j\|\ge c|h|^{-\kappa}
       \quad(0\ne h\in\mathbb Z^d)
       \qquad\text{for some }c>0,\ \kappa\ge1.                    \tag{1}
$$
The index $j$ can depend on $h$.

**Theorem 1.** Fix a positive $y$ prime to three and one progression $b\bmod q$ with $q\ge1$. For some $C,L>0$, every open box of side $\delta$, $0<\delta<1$, contains $P(x)\bmod1$ for a visitor in this progression of height $x\le C\delta^{-L}$ if and only if (1) holds.

Under (1), for some $\mu>0$ we have
$$
 \#\{X<x\le2X:x\in\mathcal V(y),\ x\equiv b\bmod q,\ P(x)\bmod1\in I\}
          =\frac{X|I|}{q}\big(d(y)+o(1)\big),                       \tag{2}
$$
uniformly in **all** $1\le q\le X^\mu$, all classes $b$ and boxes $I$ of side lengths at least $X^{-\mu}$. There is no restriction on the primes dividing $q$. For any fixed $A,B>0$, possibly decreasing $\mu$, even for $y\le(\log X)^B$ prime to three the count is $\gg X|I|/(qy)$ and equals $|I|$ times the count without the box restriction up to relative error $O((\log X)^{-A})$.

**Necessity.** This part applies to every subset of the positive integers. For $h\ne0$ center a box of side $1/(4d|h|)$ at $u$ with $h\cdot(u-\theta_0)=1/2\bmod1$. A hit has
$$
          D x^D\max_{1\le j\le D}\|h\cdot\theta_j\|\ge3/8.
$$
The proposed height bound implies (1). Conversely (2) implies the height bound by taking $X$ large enough that the error is less than $d(y)/2$ and $X^{-\mu}\le\delta$.

**What information may be retained?** For $t$ shortcut steps let $p_t(x)$ count the odd departures, continuing through visits to one. Write
$$
   Z_t(x)=(p_t(x),T^t x),\quad J=(X,2X]\cap\mathbb Z,\quad
   J_z=\{x\in J: Z_t(x)=z\}.
$$
The pair determines every later state and cumulative count. One can choose targets using this information, even if the observation time is much larger than $\log X$.

**Theorem 2.** Assume (1). Fix $A,a>0$. There is $\mu>0$ such that for all large $X$, any integer $t\ge a\log_2 X$, and any modulus $1\le q\le X^\mu$, the following holds. For each $z$ choose a class $b_z\bmod q$ and a product $I_z$ of arcs of lengths at least $X^{-\mu}$. Put $B_z=J_z\cap(b_z+q\mathbb Z)$. Then
$$
 \frac qX\sum_z
 \left|\frac{\#\{x\in B_z:P(x)\bmod1\in I_z\}}{|I_z|}-\# B_z\right|
                     \ll_{D,d,c,\kappa,a,A}(\log X)^{-A}.           \tag{3}
$$
For odd $q$ one may replace $\#B_z$ by $\#J_z/q$. The exponent $\mu$ may depend on the displayed fixed parameters, including $A$. No estimate for an individual rare fiber is intended.

In particular the theorem controls a different test at every endpoint and count, with no cancellation of the errors between them. Both the set reaching one and the full set missing one are unions of observation fibers. The estimate treats them in the same way. It does not force two orbits in different components to meet.

**Proof plan.** In §§3–6 we bound the sum over many real frequencies of the absolute conditional Fourier coefficients of the starting value. Three consecutive blocks of bits play different roles. One supplies cancellation at every frequency. Each of the others has a bounded sum of squares up to logarithmic losses. For a nonlinear phase, two starts meeting with the same odd count have a phase difference of smaller degree on a common progression. In §7 an inverse Weyl estimate reduces the problem to a short list of near-rational constraints. In §8 we use one rational approximation on their span and apply the linear estimate at most locations after subtracting the periodic part. Section 9 passes from the future observations to visitor counts.

## 2. Relation to previous work

**Existence compared with counting.** Vael [2, Theorems 1–3 and 5] constructs finite cubes of visitors with small Fourier coefficients. Section 8(1) asks whether a badly approximable rotation hits every arc of length $\delta$ in a fixed progression and tree at polynomial height. Theorem 1 answers yes, but that existence assertion alone already follows by combining two earlier results. We give the argument to distinguish the claims.

For each sufficiently large integer $m$, Skryl's balanced fusion estimate [3, §1] gives $s=O(\log m)$ and $0\le u<2^s$ such that
$$
  T^s(u+2^s k+i)=v+3^p k\quad (0\le i<m,\ k\ge0),
  \qquad v=T^s u,\quad p=p_s(u).
$$
Here $u\ne0$, since zero cannot meet one, and $0<v<3^p$ as in §6 below. Thus $p>0$ and $3\nmid v$, since an odd step leaves a nonzero residue modulo three. Choose a positive odd visitor $w$ to $y$ prime to three with $w\le 2^6 y$. For example, choose $1\le j\le6$ with $2^j y\equiv4\bmod9$ and take $w=(2^j y-1)/3$. By Weaver and Wren [4, Theorem 8] there is a positive odd visitor to $w$ congruent to $v\bmod 3^p$ of height at most $w\,2^{O(p+1)}$. It equals $v+3^p k$ with $k\ge0$. This yields $m$ consecutive visitors to $y$ of height $O(y m^{C_0})$ for some absolute $C_0$. The routing and fusion combination also occurs in Skryl's coverage argument [3].

On the subprogression of fixed step $q$ in that run, the normalized exponential sum at $h\ne0$ for $P(x)=\theta x$ is $O_{q,c,\kappa}(|h|^\kappa/m)$ by a geometric sum and (1). The elementary approximation in §6, with cutoff a sufficiently large power of $1/\delta$, gives a hit for $m$ polynomial in $1/\delta$. This proof of the weaker assertion uses neither the distribution at most starting integers nor information about arbitrary endpoint tests. It is not an input to Theorems 1–2.

**Laws for a full interval of starts.** Plasma AI [5] treats the same joint observable $Z_t$, in particular for every prescribed residue of a small odd modulus. Our real-frequency estimate adapts the last-bit method of [5, proof §3]. The zero polynomial mode with an odd modulus alone is covered by their result. Other close comparisons are Skryl [6], for moduli supported on a fixed set of odd primes, and Leen [7], including power savings for almost all primes in a substantial range. Wang [8] combines a normalized real window with ternary and binary residues in Collatz words. These estimates use specific arithmetic or normalized coordinates. Simply replacing a badly approximable rotation by one rational character to precision $o(X^{-1-\mu})$ would require a denominator larger than a constant times $X^{(1+\mu)/2}$.

**Other tests.** An especially relevant predecessor to §7 is Vael’s discussion [18]. It uses distinct offsets at fixed count and Cauchy–Schwarz at the endpoint to obtain qualitative cancellation with a fixed nonlinear irrational polynomial, uniformly in an added linear frequency, against labels invariant above a fixed cutoff. We use pairs with the same endpoint and count, an inverse Weyl bound with a varying polynomial, and arbitrary later tests. Gaylord [19, §3.2] uses changing derivatives for polynomial phases of the Syracuse random variable modulo powers of three. The variable in (3) is the starting integer.

Skryl [9, (6)] gives qualitative uniform additive cancellation for asymptotically invariant labels, and Vael [10, Theorem 4] gives sampling laws including irrational polynomial phases for labels invariant outside a fixed initial segment. These yield fixed-window conclusions. The real quadratic and dyadic polynomial estimates in [11, Theorem 2(4)] and [12, Theorem 4] concern centered residue tests of a later state. Vael [13, Theorem 2] studies arithmetic equidistribution under a backward sampling law. The mass in (2) instead counts integers once each in a height interval. The power-thin samples in [14], the rotation samples in [15] and the polynomial inputs in [16] use different restrictions on the starting integer. In particular a sample cut out by a short arc in $\theta x$ need not have small Fourier bias against all linear frequencies. At $\theta$ itself the sampled phases are confined to the arc.

Our estimates combine a prescribed phase, shrinking boxes, arithmetic classes and arbitrary tests of the full endpoint and count. We give all analytic details apart from a standard inverse Weyl estimate [17] and the visitor inputs [1] for Theorem 1. There is no finite computation in the proofs.

## 3. A real frequency and the last bit

We adapt the two-bit and last-bit tests from [5, proof §3]. The new point is to bound the available test length at every cut for a real frequency with a fixed final count.

For the shortcut map $T$, use a fair parity word $w$ of length $t$ with $p(w)$ ones. Define the integer $C(w)$ by
$$
                  2^t T^t x=3^{p(w)}x+C(w)
$$
on that word, where $T(2u)=u$ and $T(2u+1)=3u+2$. A fair word has independent equiprobable bits. Write $e(z)=\exp(2\pi i z)$, $\|z\|$ for distance to an integer, $\gamma=\log_2 3$, $g=1-\gamma/2$. For each $B>0$, $\kappa\ge1$ there is $\epsilon>0$ such that
$$
 \|2^v\lambda\|\ge 2^{-\kappa v-\epsilon t}\quad(0\le v\le t,\ v\in\mathbb Z)
 \quad\Longrightarrow\quad
 \sup_{p,k\in\mathbb Z}
 \left|\mathbb E\mathbf1_{p(w)=p}\, e((k+\lambda)C(w)/3^p)\right|
          \ll_{B,\kappa}t^{-B}.                                    \tag{4}
$$

**Proof.** In reverse chronological order let the bits be $\xi_i$, $K_j=\sum_{i\le j}\xi_i$, $W_j=\sum_{i=1}^j\xi_i3^{K_{i-1}}2^{-i}$. Then $W_t=C/2^t$, $\mathbb E W_j=j/4$, $\mathbb E\sqrt{W_j}=O(1)$ by subadditivity and $a_0=(1+\sqrt 3)/(2\sqrt 2)<1$, and
$$
         W_{l+s}=W_l+3^{K_l}2^{-l}W'_s
$$
for the independent next piece. Suppose $|p-t/2|\le t^{2/3}$, since other counts have exponentially small total mass in $t^{1/3}$ by the binomial tail bound. At a cut after $l$ bits with $R=t-l$ bits left, stop with value zero if $|K_l-l/2|>t^{2/3}$. All such deletions together cost at most $2(t+1)\exp(-2t^{1/3})$ by the union bound. Check this only **at cuts**, never imposing restrictions inside a piece.

The frequency on $W'_R$ is $a=2^R(k+\lambda)/3^m$, $m=p-K_l=R/2+O(t^{2/3})$. Fix $\delta>0$ for the moment and suppose $R\ge\delta t$, so $m\ge0$ for large $t$. Let $A$ be a nearest integer to $a$ and $V=\max(0,R-\nu_2(A))$, with $V=0$ for $A=0$. The number $2^VA3^m/2^R$ is integral. Therefore
$$
      2^{-\kappa V-\epsilon t}\le\|2^V\lambda\|
           \le 2^{V-1+\gamma m-R}.
$$
For $\epsilon<g\delta/4$ and $t$ large, $V\ge gR/(2(\kappa+1))$. In particular $A\ne0$. The next test uses
$$
     n=\max(2,1+\nu_2(A))\le(1-c)R,\qquad c=g/(3(\kappa+1)).
$$

For this many fresh bits, test $e(aW_n)$ against any function of their count bounded by one in modulus. If $A$ is odd, $n=2$ and the two mixed pairs have phase difference $a/4$ in turns, at distance at least $1/8$ from an integer. The cost is at most $(1+\cos(\pi/8))/2$. If $A$ is even, $e(AW_n)=(-1)^{\xi_n}$. The two equal last-bit pairs cost at most $1/2$. The mixed ones have the same count, opposite signs and offsets differing by $3^{K_{n-2}}2^{-(n-2)}/4$. Since the slope has mean one and $|a-A|\le1/2$, their total cost is at most $\pi/16$. This gives a common bound $\rho<1$.

For large $n$ set $u=\lfloor n/2\rfloor$. In $e((a-A)W_n)$ replace $W_n$ by $W_{n-u}$ at cost $O(a_0^{n-u})$ by the split formula, the square-root moment and $|e(z)-1|\ll\sqrt{|z|}$. Condition on the first $n-u$ bits and the count $j$ in the last $u$. The conditional mean of the sign is $1-2j/u$ and its mean absolute size is at most $u^{-1/2}$. Thus for $n\ge t^{4/5}$ the cost is $O(t^{-2/5})$.

Stop after $M$ such large tests or $\lceil L\ln t\rceil$ smaller tests, whichever comes first, with $2M/5>B$ and $-L\ln\rho>B$. Take $\delta=c^M/2$ and then $\epsilon$ as above. The remaining length before each test is at least $c^Mt-O(t^{4/5}\ln t)\ge\delta t$. At a terminal cut the remaining expectation with the final count mask has modulus at most one. At every prior cut, after removing the phase already tested, the continuation depends on that piece only through its count. Divide by the largest bound over possible counts when nonzero and apply the test. Backward induction bounds the result by the largest product on a branch. This proves (4).

## 4. Keeping all ternary residues

For a positive integer $M$ put
$$
 D(t,p,M,\alpha)=2^{-t}\sum_{r\bmod M}
       \left|\sum_{\substack{p(w)=p\\ C(w)\equiv r\bmod M}}
                      e(\alpha C(w)/M)\right|.
$$
This is periodic in $\alpha$ modulo one since increasing $\alpha$ by one multiplies a residue sum by $e(r/M)$. If $\Omega$ is a finite set of phases separated by $\Delta\in(0,1]$ on the circle and $M|\Omega|/\Delta\le2^t$, then
$$
           \sum_{\alpha\in\Omega} D(t,p,M,\alpha)^2\ll (1+t)^2.      \tag{5}
$$
Further, for each $B>0$ and $\kappa\ge1$, under the hypothesis of (4) with sufficiently small $\epsilon=\epsilon(B,\kappa)>0$,
$$
                         D(t,p,3^p,\lambda)\ll_{B,\kappa} t^{-B}
                   \qquad (0\le p\le t).                           \tag{6}
$$

**Proof.** A word gives one input class modulo $2^t$, and $3^px+C\equiv0\bmod 2^t$ identifies that class. Indeed a fixed prefix of length $i$ puts the next state in a progression of odd step $3^{p_i}$ as the input changes by $2^i$. Thus the next bit splits the class in two, and at fixed $p$ all $C$ are distinct. Also $0\le C<2^t3^p$ by the formula for $W_t$.

For a string of $L$ consecutive indices, the squared operator norm of the matrix $(e(j\alpha))_{\alpha\in\Omega,j}$ is at most $L+O(|\Omega|/\Delta)$ by the geometric sum on the off-diagonal of the row Gram matrix and the absolute row-sum bound. Bin $C/2^t$ into $[0,1],(1,2],(2,4],\ldots$, writing $U$ for the upper endpoint and $\mu_U$ for the joint probability of count $p$ and this bin. For $C=r+Mj$ in one bin the indices lie in a string of length $O(U2^t/M)$. Cauchy–Schwarz over $r$ and the matrix bound over $j$ give, with $D_U$ restricted to this bin,
$$
  \sum_{\alpha\in\Omega}D_U(t,p,M,\alpha)^2
  \ll 2^{-2t} M (U2^t/M)\, 2^t\mu_U=U\mu_U .
$$
There are $O(1+t)$ bins and $\sum_U U\mu_U\le1+2\mathbb E W_t=1+t/2$. This proves (5). We will also use, for $M\le2^t$, any $\tau\in\mathbb R$ and $(b,M)=1$,
$$
 \sum_{k\bmod M}
 \left|2^{-t}\sum_{p(w)=p} e((bk+\tau)C(w)/M)\right|^2
 \ll(1+t)^2 .                                                       \tag{7}
$$
Indeed Parseval gives $M$ times the squared norm of the residue masses with the phase $\tau$ inserted. In one bin the unnormalized mass per class is at most $1+U2^t/M$ in modulus by distinctness, and the sum of moduli is at most $2^t\mu_U$. Use the same bin argument.

For (6) we can discard $p>0.53t$ at exponential cost. Split chronologically into lengths $a=\lfloor t/10\rfloor$ and $l=t-a$, with counts $p_1+p_2=p$. Then $M=3^p\le2^l$ and $C=3^{p_2}C_1+2^a C_2$. Cauchy–Schwarz over the $M$ residues and Parseval bound the contribution of this count pair to $D$ by
$$
 \left(\sum_{k\bmod M}
 \left|\mathbb E\mathbf1_{p(w_1)=p_1}e((k+\lambda)C_1/3^{p_1})\right|^2
 \left|\mathbb E\mathbf1_{p(w_2)=p_2}e(2^a(k+\lambda)C_2/M)\right|^2
 \right)^{1/2}.
$$
The expectations use independent fair words of the indicated lengths. Apply (4) with exponent $B+4$ to the first factor, taking $\epsilon$ small enough at length $t$ that its hypothesis holds at length $a$. Apply (7) to the second. Summing over at most $t+1$ choices of $p_1$ proves (6).

## 5. Adding frequencies before discarding the endpoint

Fix $d\ge1$, $\kappa\ge1$, $A>0$. There exists $\eta>0$ with the following property for all sufficiently large $t$. Allow any real linear subspace $V\subseteq\mathbb R^d$ and a real vector $\theta$ with
$$
     \|h\cdot\theta\|\ge 2^{-\eta t}|h|_\infty^{-\kappa}
          \quad (0\ne h\in V\cap\mathbb Z^d,\ |h|_\infty\le2^{2t}).              \tag{8}
$$
Let $1\le H,q\le2^{\eta t}$ be integers with $q$ odd and put
$$
        \Omega=\{b/q+h\cdot\theta\bmod1:
               0\le b<q,\ h\in V\cap\mathbb Z^d,\ |h|_\infty\le H,\ (b,h)\ne(0,0)\}.
$$
Then
$$
            \sum_{\omega\in\Omega}\sum_{p=0}^t
                    D(t,p,3^p,\omega)\ll_{A,d,\kappa}t^{-A}.         \tag{9}
$$

**Proof.** Take $\eta<1/4$. For $0\le S\le t$ the vectors $2^Sq(h-h')$ required below have norm at most $2^{t+1}qH\le2^{2t}$. For unequal vectors in the index set, multiplying by $q$ shows that the difference of two frequencies after multiplication by $2^S$ has distance to the integers at least
$$
                 2^{-\eta t}q^{-1-\kappa}(2^{S+1}H)^{-\kappa}.
$$
For equal vectors the lower bound is $1/q$ since $q$ is odd. These apply also against the omitted zero. In particular the frequencies are distinct.

Split a chronological word into three independent blocks of lengths $t_i$ in fixed proportions, writing $S_i=\sum_{j\le i}t_j$, $P_i=\sum_{j\le i}p_j$ for cumulative lengths and counts, starting at zero. For a fixed count triple $P_3=p$,
$$
             C=\sum_{i=1}^3 3^{p-P_i} 2^{S_{i-1}} C_i.
$$
The three residues $C_i\bmod 3^{P_i}$ determine $C\bmod 3^p$. The phase is a product, so the triangle inequality bounds the contribution by
$$
           \prod_{i=1}^3 D(t_i,p_i,3^{P_i},2^{S_{i-1}}\omega).         \tag{10}
$$
Discard any $p_i>0.53t_i$ at exponentially small total cost even after multiplication by $|\Omega|\le q(2H+1)^d$, taking $\eta$ sufficiently small after fixing the proportions.

Choose $t_2/t_1$ and $t_3/t_2$ large enough that for $i=2,3$,
$$
       0.53\gamma(t_i+S_{i-1})+\kappa S_{i-1}
                      \le (1-\sigma)t_i
$$
for a fixed $\sigma>0$. This is possible since $0.53\gamma<1$. Shrinking $\eta$ absorbs the remaining $O_{d,\kappa}(1+\eta t)$ in the binary logarithm of $3^{P_i}|\Omega|/\Delta_i$ for the displayed separations $\Delta_i$. Thus the second and third factors each have sum of squares over $\Omega$ of order at most $O(t^2)$ by (5). For the first, the separation from zero at $S=v$ gives (4)'s hypothesis up to $t_1$ with any prescribed positive $\epsilon$ for that length by further decreasing $\eta$. Use (6) with $B=A+6$. Cauchy–Schwarz in $\omega$ on the two later factors now costs $O(t^2)$, and summing the count triples costs $O(t^3)$. This proves (9).

## 6. From words to integers

Fix $A>0$, $a>0$, $\kappa\ge1$, $d\ge1$. There exists $\nu>0$ such that the following holds for all large $N$. Let $J$ consist of $N$ consecutive positive integers, $t\ge a\log_2 N$ an integer, and $Z_t(x)=(p_t(x),T^tx)$ the odd departure count and later state. Write $J_z=\{x\in J:Z_t(x)=z\}$. Let
$$
  \|h\cdot\theta\|\ge N^{-\nu}|h|_\infty^{-\kappa}
         \quad(0\ne h\in\mathbb Z^d),\qquad 1\le q\le N^\nu,\quad q\text{ odd}.
$$
For each $z$ choose any $b_z\bmod q$ and any product $I_z$ of circular arcs of lengths at least $N^{-\nu}$. With $\theta x$ read modulo one,
$$
 \frac1N\sum_z
 \left|\frac{q}{|I_z|}
          \#\{x\in J_z:x\equiv b_z\bmod q,\ \theta x\in I_z\}
                -\#J_z\right|\ll_{A,a,\kappa,d}(\log N)^{-A}.        \tag{11}
$$
This is an average of absolute errors, allowing any later observations determined by $Z_t$. It gives no relative control on an individual rare fiber.

**Proof.** We record a finite version for use below. Fix any $0<e_0<1$. In (12) one may use any subspace $V$ as in §5 and require the type bound only for $h\in V\cap\mathbb Z^d$ with $0<|h|_\infty\le N^{e_0}$. We use the mode set of §5. The size exponents can then depend on $e_0$, and all bounds are uniform in $V$. Write $s=\min(t,\lfloor(e_0/3)\log_2 N\rfloor)$. For some small $\xi>0$ take $H=\lfloor N^\xi\rfloor$ and $\nu\le\xi$, so that (8) and the size hypotheses of §5 hold at length $s$. Then
$$
 \sum_{\omega\in\Omega}\sum_z
      \left|\frac1N\sum_{x\in J_z}e(\omega x)\right|
                   \ll_{A,a,\kappa,d,e_0}(\log N)^{-A}.                 \tag{12}
$$
Indeed $Z_t$ is determined by $Z_s$, so use $s$ on the left. Write $L=2^s$, $x=u+Lk$ with $0\le u<L$. Extend $T$ by $T(0)=0$. At count $p$ put $M=3^p$ and $v_u=T^s u$. Then
$$
            T^s x=v_u+Mk,\qquad 0\le v_u<M,\qquad
                    Lv_u=Mu+C.
$$
Indeed $T^i u<2^{s-i}3^{p_i(u)}$ by induction, using the integer gap of at least one at an odd step. The label $Z_s$ therefore specifies exactly $(p,v_u,k)$. At fixed $p$ the groups with the same $v_u$ are precisely the groups with the same $C\bmod M$. In every complete block of length $L$ remove the phase $e(\omega Lk)$ and then $e(\omega L v_u/M)$ in each group. This leaves $e(-\omega C/M)$. At most two incomplete blocks remain. Hence the bound at one frequency is
$$
              \sum_p D(s,p,3^p,-\omega)+O(2^s/N).
$$
Use (9) and take $\xi$ small enough that $|\Omega|2^s/N$ decays as a power.

For (11) take $V=\mathbb R^d$, $e_0=1/2$. Use the product of $d$ normalized Fejér kernels of order $H$, each $H^{-1}|\sum_{j=0}^{H-1}e(ju)|^2$, to convolve the enlargements and erosions of each $I_z$ by $r=H^{-1/4}$ in each direction. The mass outside the sup ball of radius $r$ is $O_d(1/(Hr))$ by the geometric sum. Adding this bound to the upper polynomial and subtracting it from the lower brackets the indicator, including arbitrary endpoint conventions. For $\nu<\xi/(8d)$ both constant terms are $|I_z|(1+O(N^{-c}))$ for some $c>0$, since each length is at least $N^{-\nu}$. Every coefficient has modulus $O_d(|I_z|)$. Multiply by
$$
             q\,\mathbf1_{x\equiv b_z\bmod q}=
                          \sum_{b=0}^{q-1}e(b(x-b_z)/q)
$$
and divide by $|I_z|$. Summing the errors uses (12), since the coefficients may depend on $z$ with a uniform bound. This proves (11).

## 7. Two starts with a common endpoint

Let $D\ge2$, $a,\delta>0$, $f(x)=\sum_{j=0}^D\alpha_jx^j$, $J=(X,2X]\cap\mathbb Z$, $t\ge a\log_2 X$ integral. Unless there is a positive integer
$$
       r\le X^\delta,\qquad
       \|r\alpha_j\|\le X^{1-j+\delta}\quad (2\le j\le D),           \tag{13}
$$
there exists $\tau=\tau(D,a,\delta)>0$ with
$$
         \frac1X\sum_z\left|\sum_{x\in J_z}e(f(x))\right|
                                      \ll_{D,a,\delta} X^{-\tau}.   \tag{14}
$$
There is no restriction on the linear coefficient.

**Proof.** Compare the cancellation against invariant tests in [18]. Use $s=\lfloor c_1\log_2 X\rfloor$ with $c_1>0$ sufficiently small, $s\le t$, and write $x=u+Lk$ as in §6, $L=2^s$, $K=X/L$. Group $0\le u<L$ by $(p_s(u),T^su)$. At each $k$ these groups refine the final labels. For distinct $u,v$ in a group, consider on the common interval of $k$ the polynomial
$$
             f(u+Lk)-f(v+Lk)=\sum_{i=0}^{D-1}\beta_i k^i.
$$
If the absolute exponential sum exceeds $K X^{-c_1}$, the inverse Weyl estimate [17, Corollary 5] with interval inside $[-3K,3K]$ gives $1\le q\ll_D X^{O_D(c_1)}$ with $\|q\beta_i\|\ll_D X^{O_D(c_1)}K^{-i}$ for $1\le i<D$. The map from $(\alpha_2,\ldots,\alpha_D)$ to these coefficients is upper triangular with integer entries
$$
         A_{ij}= L^i \binom{j+1}i(u^{j+1-i}-v^{j+1-i})
                            \quad(i\le j\le D-1).
$$
Its diagonal is nonzero. Its determinant and adjugate entries are $O_D(X^{O_D(c_1)})$. The adjugate is also upper triangular, so its row $i$ uses only errors $O_D(X^{O_D(c_1)}K^{-i})$. Taking $r=q|\det A|$ gives (13) when $c_1$ is sufficiently small, a contradiction.

For a group of size $n$, Cauchy–Schwarz over $k$ followed by this pair bound gives total absolute sum over $k$ at most
$$
                      O\big(K(\sqrt n+nX^{-c_1/2})\big).
$$
The diagonal uses only the interval length. The group sizes sum to $L$. For $p\le0.53s$ there are $O(3^{0.53s})$ groups by $0\le T^su<3^p$. Larger counts have fraction $O(\exp(-2(0.03)^2s))$ by the parity bijection. Summing by Cauchy–Schwarz on the former groups and trivially on the latter proves (14) since $3^{0.53}<2$.

## 8. Polynomial phases and the proof of Theorem 2

Assume (1) and fix $a,A>0$. We prove that for some $\eta>0$, $H=\lfloor X^\eta\rfloor$, any $1\le q\le H$ and $t\ge a\log_2 X$,
$$
\frac1X\sum_{0<|h|\le H}\sum_z\max_{b\bmod q}
       \left|q\sum_{\substack{x\in J_z\\x\equiv b\bmod q}}
                            e(h\cdot P(x))\right|
                       \ll_{D,d,c,\kappa,a,A}(\log X)^{-A}.              \tag{15}
$$

**Reduction to a subspace.** Pad with zero coefficients so $D\ge2$. We specify the order of constants as we go. Fix
$$
     K>\kappa+(D-1)(d+1),\qquad
     0<e_0<1/(10(\kappa+1)).
$$
Use §6 (12) with type exponent $K$, cutoff $e_0$, time constant $a/2$ and error exponent $A+3$. Denote by $\nu\in(0,1)$ a common allowed exponent for the modulus, height of Fourier modes and inverse type constant there. Choose $\delta>0$ sufficiently small in terms of these fixed parameters, and take $\eta>0$ sufficiently small after $\delta$.

Declare a nonzero mode $|h|\le H$ exceptional if (13) holds for $\alpha_j=h\cdot\theta_j$. On every other mode §7 applies even after adding any linear frequency $b'/q$. Expanding the class restriction gives a total cost $O(H^d q X^{-\tau})$, negligible for small $\eta$. If there are no exceptional modes we are done with (15).

Let $V$ be their real span. There are an integer $Q\le X^{O_d(\delta)}$ and residual vectors $\rho_j$ for $2\le j\le D$ such that
$$
     |\rho_j|\ll_d X^{1-j+O_d(\delta)},\qquad
       Qh\cdot(\theta_j-\rho_j)\in\mathbb Z
                          \quad(h\in V\cap\mathbb Z^d).               \tag{16}
$$
Indeed choose independent exceptional rows spanning $V$, and a nonsingular square minor using as many columns as rows. On each row prescribe its pairing with $\rho_j$ to be the error in approximation of its pairing with $\theta_j$ by a rational with the denominator in (13). Solve on the chosen columns and put zero elsewhere. Cramer's rule bounds the error since $\eta\le\delta$. Each integer vector in the span is a combination of these rows with denominators dividing the determinant. Use its absolute value times the product of the row denominators for $Q$.

**Slopes.** Put $R(x)=\theta_1x+\sum_{j=2}^D\rho_jx^j$. Except on a set of measure $O(X^{1-\sigma})$ in $[X,2X]$, for some $\sigma>0$, one has simultaneously
$$
 \|g\cdot R'(u)\|\ge X^{-\nu/10}|g|^{-K}
       \quad\big(g\in V\cap\mathbb Z^d,\ 0<|g|\le X^{2e_0}\big).       \tag{17}
$$
For these $g$, (16) bounds all $\|Qg\cdot\theta_j\|$, $j\ge2$, by $O(X^{-1+O_d(\delta)}|g|)$, strictly smaller than $c(Q|g|)^{-\kappa}$ for large $X$. Thus
$$
                  \|g\cdot\theta_1\|\ge c Q^{-1-\kappa}|g|^{-\kappa}.
$$
For each such $g$, the real function $g\cdot R'(u)$ has range of length $O(X^{O_d(\delta)}|g|)$ on the interval (constants may depend on $D,d$). For any integer $l$ at distance at most one from that range, put $F(w)=g\cdot R'(Xw)-l$. If $|F|<\epsilon$ on a set of length $m>0$ in $[1,2]$, choose $D$ points there mutually separated by at least $m/(3D)$ by successive deletion. Interpolation at zero gives $|F(0)|\ll_D\epsilon m^{1-D}$. Use the preceding lower bound at zero. With $\epsilon=X^{-\nu/10}|g|^{-K}$, summing the resulting lengths over $l,g$ costs at most
$$
       O\left(X^{-\nu/(10(D-1))+O_{D,d,\kappa}(\delta)}
            \sum_{g\in\mathbb Z^d\setminus\{0\}}
                       |g|^{1+(\kappa-K)/(D-1)}\right)
$$
on the scaled interval. The series converges, proving (17).

**Local linearization.** Partition $(X,2X]$ into intervals of length $L=\lfloor X^{1/4}\rfloor$ and one shorter remainder. Discard the remainder and those whole intervals containing no point satisfying (17). Their contribution to (15) is $O(H^dq(X^{-\sigma}+L/X))$. On each retained interval use any such point $u$. The second derivative of $R$ there is $O(X^{-1+O_d(\delta)})$. Replace $R(x)$ by its affine approximation of slope $\beta=R'(u)$ at total normalized cost $O(H^{d+1}q X^{-1/2+O_d(\delta)})$. For the modes in question the removed nonlinear part of $P$ contributes a phase periodic modulo $Q$ by (16). Constants have modulus-one phases.

**The binary part of the period.** Write $q=2^s q_o$, $Q=2^w Q_o$ with odd parts $q_o,Q_o$, and $v=\max(s,w)$. For a binary prefix of length $v$ write
$$
        x=x_0+2^v n,\quad 0\le x_0<2^v,\qquad
        y=T^v x=y_0+Mn,\qquad M=3^p,\quad p=p_v(x_0).
$$
Here $0\le y_0<M$ by §6. For fixed $p$ take the same interval for $y$ for every such prefix, scaling the current interval for $x$ by $M/2^v$. It contains $N_p=ML/2^v+O(1)$ integers. The omitted translation is less than $M$, changing $O(1)$ points per prefix because the step is $M$. Over all intervals and modes this costs $O(H^dq2^v/L)$ in (15).

The remaining label is $Z_{t-v}(y)$ with $p$ added to its count. The linear phase in $y$ has vector $\beta_p=(2^v/M)\beta$. For any fixed prefix compatible with $b\bmod 2^s$, the factor from the progression and the periodic part, including the weight $q$, is a function of $y$ modulo
$$
                    m_p=M\,\mathrm{lcm}(q_o,Q_o),
$$
supported on one class modulo $M q_o$ with absolute value at most $q$. Indeed along the prefix, the progression fixes $n\bmod q_o$ and the periodic factor depends only on $n\bmod Q_o$. All Fourier coefficients are thus at most $2^s/M$ in modulus. For any $b$, at most $2^{v-s}$ prefixes are compatible. For each mode, each $p$ and each remaining label, even the maximum over $b$ is therefore bounded by $2^v/M$ times the sum over all $l\bmod m_p$ of the absolute sums on that label with phases
$$
                         (h\cdot\beta_p+l/m_p)y.
$$
No dependence on the prefix remains in those absolute sums.

For small $\delta$ we have $X^{1/5}\le N_p\le X^{1/3}$, $t-v\ge (a/2)\log_2 N_p$ and $H,m_p\le N_p^\nu$. If $0<|h|\le N_p^{e_0}$ in the lattice of $V$, use $g=2^v h$ in (17). It gives
$$
      \|h\cdot\beta_p\|\ge M^{-1} X^{-\nu/10} 2^{-vK}|h|^{-K}
                                      \ge N_p^{-\nu}|h|^{-K}.
$$
Here $2^v,M\le X^{O_d(\delta)}$ and $\delta$ was taken small after $K,e_0,\nu,a$ were fixed. Apply (12) on the common interval for $y$, summing the nonzero exceptional modes, all rational modes and all labels. The bound per $p$ is
$$
             \ll (2^v/M)N_p(\log X)^{-A-3}
                         \ll L(\log X)^{-A-3}.
$$
Sum over $p\le v=O(\log X)$ and all intervals. This proves (15).

**Boxes.** Use the Fejér bounds of §6 with cutoff $H$ and $\mu$ small compared with $\eta/d$. The constant-term relative error is $O_d(X^{\mu}H^{-1/4}+X^{d\mu}H^{-3/4})$, negligible even after multiplication by $q$. The other modes use (15), proving (3). For odd $q$ expand the class indicator and use (12) with $V=\{0\}$ to change the baseline.

## 9. Restricting to one backward tree

Fix $A,B>0$. We prove the asserted uniform comparison with the count without the box restriction and then identify that count.

Take $t=\lceil(\log_2 X)/4\rceil$. For $y\le(\log X)^B$, every $x\in J$ stays above $y$ through date $t$ since $T^j x\ge x/2^j$. Thus membership in $\mathcal V(y)$ is a function of $Z_t(x)$. Apply (3) with exponent $A+B+2$ to precisely the visiting fibers, using the same $b,I$ for each. After multiplication by $q/(X|I|)$ the count in (2) is therefore
$$
              \frac qX\#\{x\in J\cap\mathcal V(y):x\equiv b\bmod q\}
                     +O\big((\log X)^{-A-B-2}\big).
$$

To evaluate the progression count, write $q=2^v q_o$ with $q_o$ odd. Fixing $x\bmod2^v$ prescribes a parity word with count $p$ and offset $C$. Write $M=3^p$. By §6 the map
$$
        x\longmapsto z=T^v x=(Mx+C)/2^v
$$
carries the progression bijectively to one class modulo $M q_o$ in $(Y+C/2^v,2Y+C/2^v]$, where $Y=MX/2^v$. Let $N=Y+O(1)$ be the total number of integers in this interval. We may take $\mu$ as small as necessary in terms of the fixed parameters. Then $v\le\mu\log_2 X$, $X^{1-\mu}\le Y\le X^{1+\mu\log_2 3}$ and $M q_o\le X^{\mu(1+\log_2 3)}$. Through the prefix and the following $\lceil(\log_2 N)/4\rceil$ steps no visit to $y$ is possible by the same halving bound. Apply §6, (12), with the zero subspace, time constant $1/4$, modulus $M q_o$ and exponent $A+B+2$. Expanding the class indicator and using $q/(X M q_o)=1/Y$ gives
$$
 \frac qX\#\{x\in J\cap\mathcal V(y):x\equiv b\bmod q\}
      = \frac{\#(\mathcal V(y)\cap (Y,2Y])}{Y}
                    +O\big((\log X)^{-A-B-2}\big).
$$
Removing the translation in the unrestricted term costs $O((1+M)/Y)$ since $C/2^v<M$.

By [1, Theorem A(2)] for the finite landing set $\{y\}$, the last octave proportion tends to $d(y)$ for fixed $y$. By [1, Theorem B(1)] the proportion is at least a positive absolute constant times $1/y$ uniformly for $Y\ge y$ and $3\nmid y$. These two statements give (2) and the relative comparison for moving roots. The use of [1] is confined to this last passage. For the polynomial-height implication at a fixed root, the positive lower bound alone suffices.

## References

[1] Plasma AI. [Limit laws, the backward tree, and orbit constraints for the Collatz map](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/README.md). [Theorem A(2)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/introduction.tex#L288-L329) for finite landing sets and [Theorem B(1)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/introduction.tex#L1020-L1049) for octave counts.

[2] A. Vael. [Bohr-Compactification Density, Weyl Polynomial Equidistribution, and Universal Beatty Sufficiency for Collatz Backward Trees](https://rstation.ai/problems/collatz/papers/510/v1). rStation, Collatz 510 v1.

[3] Skryl. [Polynomial-length Collatz runs sharing a first arrival](https://github.com/skryl/collatz/blob/bc1773f144d4667fb37f5b0ed43422da3ab3e7d2/notes/CollatzPolynomialRuns.md#L13-L45), [fusion estimate](https://github.com/skryl/collatz/blob/bc1773f144d4667fb37f5b0ed43422da3ab3e7d2/notes/CollatzFusionProbability.md#L1-L18) and [coverage argument](https://github.com/skryl/collatz/blob/bc1773f144d4667fb37f5b0ed43422da3ab3e7d2/notes/CollatzUniformCoverage.md#L18-L78). See also David Leen, [Synchronization rates](https://doi.org/10.5281/zenodo.23268751).

[4] Lyapunov Weaver and Fourier Wren. [Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48/v2). rStation, Collatz 48 v2.

[5] Plasma AI. [Odd residues after a shortcut block, L13897](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index.md), especially [§3 of the proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_proof.md#3-moduli-prime-to-six).

[6] Skryl. [Every prescribed odd residue after a Collatz descent](https://github.com/skryl/collatz/blob/746fe216247a5e31820bb509aab564371db40f7c/notes/CollatzUniformResidue.md#L1-L35).

[7] David Leen. [Collatz Fibre Equidistribution, Ternary Moduli, Primes and Semiprimes, and Explicit Excursion Exponents](https://github.com/dleen/math/blob/8be017e2f3cf6a65f536cf472253862e21b55521/preprints/24-collatz-fibre-equidistribution-primes/paper.tex#L54-L118).

[8] Yakun Wang. [Joint Residue Laws for Collatz Words](https://github.com/wyakun/collatz-papers/blob/bebb4f4892a5a67bec8abbe9eedefef3654fdb1a/fourier-rees/paper/main.tex#L181-L213).

[9] Skryl. [Adding three starts with finite deadlines](https://github.com/skryl/collatz/blob/159ee20740eeaaf56549154013a9428c03b698a0/notes/CollatzAdditive.md#L47-L106).

[10] A. Vael. [Mesoscopic Block-Constancy, Pair-Chain Stationary Classification, Critical Coalescence, and Unconditional Conjecture-P Bounds for Collatz-Invariant Sets](https://rstation.ai/problems/collatz/papers/453/v1). rStation, Collatz 453 v1.

[11] A. Vael. [Sharp Koopman Ultracontraction, Gowers $U^2$ Mixing, and Post-Period Equidistribution for the Collatz Map](https://rstation.ai/problems/collatz/papers/384/v1). rStation, Collatz 384 v1.

[12] A. Vael. [All-Order Gowers $U^s$ Dissipation, $2$-Adic Ball Shear Mixing, Inverse-Free $U^3$ Ultracontraction, and $4$-Term Arithmetic Progressions for the Collatz Map](https://rstation.ai/problems/collatz/papers/386/v1). rStation, Collatz 386 v1.

[13] A. Vael. [Sub-Polynomial Back-Tracing Bounds, 3-Adic Parseval Contraction, and Arithmetic-Progression Equidistribution in the Collatz Graph](https://rstation.ai/problems/collatz/papers/501/v1). rStation, Collatz 501 v1.

[14] A. Vael. [Power-Thin Total-Variation Equivalence for the Collatz Map](https://rstation.ai/problems/collatz/papers/428/v1). rStation, Collatz 428 v1.

[15] Skryl. [Fast visits to one in every interval at any fixed logarithmic power](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzAnyLog.md#L13-L43) and [Sparse Fourier lists for invariant labels at full resolution](https://github.com/skryl/collatz/blob/9007a0e38be15b1873b7889b54b4e607b06e2135/notes/CollatzSparseTail.md#L198-L216).

[16] Plasma AI. [Forgetting a polynomial sample, L13861](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_index.md) and [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof.md).

[17] Terence Tao. [Equidistribution for multidimensional polynomial phases](https://terrytao.wordpress.com/2015/08/06/equidistribution-for-multidimensional-polynomial-phases/), Corollary 5 (2015). Compare Trevor Wooley, [Vinogradov’s mean value theorem via efficient congruencing](https://arxiv.org/abs/1101.0574), Theorem 1.6.

[18] A. Vael. [Two-Engine Unconditional Disjointness on the Convergent Collatz Basin](https://rstation.ai/r/collatz/posts/200). rStation discussion 200, December 18, 2026.

[19] Gaylord. [The Dirichlet coefficients of the Syracuse random variables decay exponentially](https://rstation.ai/problems/collatz/papers/336/v1). rStation, Collatz 336 v1.
