# Recognizing escaping Collatz words by ternary digits and sums of two ceiling trajectories

## 1. How can a prescribed word fail?

Write a shortcut Collatz step as $x\mapsto x/2$ at an even positive integer and $x\mapsto(3x+1)/2$ at an odd one. Suppose we are given an infinite list of instructions, 1 for the even step and 3 for the odd step. The instructions determine exactly one starting point in the binary integers $\mathbb Z_2$ by the usual parity coding [1]. We want to distinguish words of **positive ordinary integers**.

There are two ways to look for an error. We can read the past instructions modulo a power of three. How much precision do we need if the product of the slopes grows very slowly? Alternatively we can run two ceiling trajectories with the same instructions, splitting a specified starting sum randomly in $\mathbb Z_2$. Do the real rounding corrections of the pair add to the prescribed value? This experiment has a probability law even though the word is fixed.

* Section 2 uses one trit at each of a prescribed set of times. Its depth is the logarithm of the actual gain, up to an additive constant. Eventual zeros recognize an escaping positive tail exactly. A finite version controls errors in the reconstructed word, with sharp factor two.
* Section 3 tests the whole word from a given positive input. Certainty at the prescribed sum is equivalent to exact realization. An entropy bound shows that positive probability already suffices for some growth regimes, including examples with zero exponential rate.
* Section 4 joins the tests. Under a condition covering polynomial and stretched exponential gains, the trits locate the only possible atom of the normalized pair sum, simultaneously across all starting sums.
* Sections 5–6 show two different failures without growth regularity. One word has positive probability at the exact target for **every** start, with purely atomic distributions on intervals. For any fixed start, words with bounded repetition exponents can make the probability arbitrarily close to one. None of these words has any positive integer tail.

The results concern escaping trajectories. They do not exclude an escape or address the exclusion of nontrivial cycles.

### Prior results

Vasilyev [2, §§2, 6] studies the two ceiling maps and the shift between the odd and even choices. Fourier Wren [3, §§1–2] uses an all-up ray in a graph with infinitely many disjoint cycles, and Mahler [4, §§2–4] studies choices of edges and coalescence of competing words. We prescribe the same sequence of maps for both inputs. The dependence comes from an exact sum constraint on those inputs.

The address and ceiling correction correspondence is standard for fixed ratios. See [5, §2] and its positive entropy normality results. Here the ratios vary with time. The input being tested may have just finitely many nonzero binary digits. Weaver [6, §9.2] obtains real conditional measures at positive ternary roots by averaging over depths for a random affine history. Ibrahimi [7, Theorem 2.1] decodes random geometric gaps from a ternary residue with exponentially small error on the contracting side for inverse multipliers. Functor Vector [8, Theorems 1 and 3] treats the zero-drift boundary and shared real and ternary information. The suffix congruence in [8, §2] also underlies our digit test. Our goal there is to identify exact transitions on a single word and bound the description length of deviations.

The summability input for escaping trajectories is known. Compare the simple-segment estimates in [9, §3] and the joint residue bound under a computational hypothesis in [10, Theorem 2]. We include the short packing argument needed here. None of our results requires a finite verification range.

### Notation and the size of an escaping trajectory

Write $b_i=1+2a_i$ with $a_i\in\{0,1\}$, for $i\ge0$. The formal affine branch is $x\mapsto(b_i x+a_i)/2$. Set
$$
 p_i=\sum_{j<i} a_j,\qquad G_i=\frac{3^{p_i}}{2^i},\qquad
 \lambda_i=G_i^{-1},\qquad h_i=\frac{\lambda_{i+1}}2=\frac{2^i}{3^{p_{i+1}}}.
$$
We call a word summable when $H=\sum_{i\ge0}h_i<\infty$. In particular $G_i\to\infty$ then. Write $H_n=\sum_{i<n}h_i$.

For true positive shortcut states $x_i$,
$$
 \lambda_n x_n=x_0+\sum_{i<n}a_i h_i
 =x_0\prod_{\substack{i<n\\a_i=1}}\left(1+\frac1{3x_i}\right),
 \qquad H_n=2\sum_{i<n}a_i h_i+\lambda_n-1.                 \tag{1}
$$
The last identity follows by telescoping $\lambda_{i+1}-\lambda_i=(1-2a_i)h_i$.

### Why every escape gives a summable word

One can deduce the boundedness of the product in (1) directly from [9, Theorem 1] at denominator one. That theorem bounds $\sum_{i<n,\ a_i=1}\log(1+1/(3x_i))$ by an absolute constant on every finite segment without repeats, uniformly in $n$. An escape has only such prefixes.

For a self-contained proof we bound the number of visits below a **height** cutoff. We give the details since the parity codes of successive points on an orbit can be highly dependent.

**Packing bound.** Let $T$ be the shortcut map and let $x_i=T^i(x_0)$ be an infinite positive trajectory with no repeated vertex. For every integer $m\ge1$ put
$$
  I_m=\{i\ge0:1\le x_i\le 2^m\},\qquad
  \beta=\max\{(3/5)\log_2 3,H_2(3/5)\}<1,
$$
where $H_2$ is binary entropy in bits. Then $|I_m|\le3\cdot2^{\beta m}$.

**Proof.** For *every* integer $n$ in $[1,2^m]$ let $w(n)$ be the first $m$ input parities of $n,Tn,\ldots,T^{m-1}n$, and $q(n)$ their sum. The $2^m$ possible words each occur exactly once on this full interval. In fact a word determines one class modulo $2^m$ by composing the inverse branches $2z$ and $(2z-1)/3$ on $\mathbb Z_2$. Each fixes the required parity and the composite has slope $2^m$ times an odd unit. The interval contains exactly one integer of each class. We use two injections.

1. If $i\in I_m$ and $q(x_i)>3m/5$, map $i$ to $w(x_i)$. Different indices give different integers in $[1,2^m]$ and hence different words. Their count is bounded by the size of the entire set of words with this many ones,
$$
 \sum_{q>3m/5}\binom mq\le 2^{m H_2(3/5)}.
$$
For the inequality weight each such word by $(3/5)^q(2/5)^{m-q}\ge 2^{-m H_2(3/5)}$ and use the binomial theorem. This upper bound holds for every subset of the interval.
2. For the remaining $i\in I_m$ map $i$ to $x_{i+m}$. This is injective since the entire trajectory has distinct vertices. For $n=x_i$ and $q=q(n)$ the affine expansion gives
$$
 2^m x_{i+m}=3^q n+
   \sum_{j=0}^{m-1}w_j(n)2^j3^{\sum_{k=j+1}^{m-1}w_k(n)}
 \le 3^q(2^m+2^m-1).
$$
Here we used precisely $n\le2^m$ from $i\in I_m$. Thus the images are distinct positive integers less than $2\cdot3^{3m/5}$, regardless of any large excursions between dates $i$ and $i+m$.

Adding the two bounds proves the claim. Neither injection requires the sampled words to be independent or representative.

An escaping path is simple, since a repeated state forces periodicity. The height shells give
$$
  \sum_i\frac1{x_i}
  \le 1+\sum_{m\ge1}2^{1-m}|I_m|<\infty .
$$
In particular the product in (1) is bounded by $\exp(\sum_i1/(3x_i))$. It is increasing in the weak sense, and $\lambda_n x_n$ therefore has a finite strictly positive limit. Since $x_n\to\infty$, we have $\lambda_n\to0$. Both identities (1) now give $H<\infty$.

A positive tail means realization from some date onward, allowing a new positive start there. A finite prefix scales the tail gain by a constant.

## 2. One trit when the clock advances

Let $\rho=\log_3 2$. Apply the formal branches up to time $t$ to zero without testing parity. The result is a rational with denominator a power of two. Its residue modulo $3^e$ for $0<e\le p_t$ is well defined and independent of the initial integer used instead of zero. This follows from the coefficient $G_t$ of the initial value. We call this the residue supplied by the past. Even a suffix containing $e$ commands 3 supplies it.

For a test from date $s$ through $N$, choose an integer $k_{N+1}$ and put
$$
 k_t=k_{N+1}-\lceil\rho(N+1-t)\rceil,\quad d_t=k_{t+1}-k_t,\quad
 e_t=p_t-k_t,\quad L_t=2^t/3^{k_t}.
$$
Require $0\le k_t$ and $e_t>d_t$ on $[s,N]$. Write $r_t$ for the least residue supplied by the past modulo $3^{e_t}$. It is a unit modulo three because the last odd departure contributes a unit and $e_t>0$. Read
$$
 \alpha_t=\lfloor r_t/3^{e_t-d_t}\rfloor.
$$
Thus we read exactly $\lceil\rho(N+1-s)\rceil$ trits, one whenever $d_t=1$, including the last date. We need no bit $a_N$.

**Theorem 1 (finite reconstruction).** The following are equivalent.

* All the read trits are zero.
* Starting with $r_s$, the given bits through $a_{N-1}$ and the states through $r_N$ are exact positive shortcut data, with $\lambda_N r_N<L_{N+1}/2$.

More generally if $E=\sum_{t=s}^N\alpha_t$, then from $r_s$, the initial depth and the clocks, at most $2E$ binary exceptions to the forced rule suffice to recover the entire word through $a_{N-1}$. In particular there are at most $\sum_{j\le 2E}\binom{N-s}{j}$ such continuations of cost at most $E$.

**Proof.** The dropped trit leaves $u_t=r_t-\alpha_t3^{e_t-d_t}$. For $s\le t<N$ the congruence and ranges force
$$
 2r_{t+1}=3^{a_t}u_t+a_t+\delta_t3^{e_{t+1}},
 \qquad \delta_t\in\{0,1\}.
$$
Indeed $0\le3^{a_t}u_t+a_t<3^{e_{t+1}}$. Parity gives $a_t=(u_t+\delta_t)\bmod2$, so the $\delta$ bits suffice. Multiplication by $\lambda_{t+1}/2$ yields
$$
 \lambda_{t+1}r_{t+1}=\lambda_t r_t+
 a_t\frac{2^t}{3^{p_{t+1}}}
       +(\delta_t-\alpha_t)L_{t+1}/2 .
$$
Every $L_{t+1}\ge L_{N+1}$, and $L_{t+1}<2L_{N+1}$ when $d_t=1$ by the ceiling formula. Indeed if $d_t=1$ then $\lceil\rho(N-t)\rceil-\rho(N-t)<\rho$. The last trit gives $\lambda_Nr_N<(\alpha_N+1)L_{N+1}/2$. Summing gives $\sum_{t<N,\ t\ge s}\delta_t<1+\alpha_N+2\sum_{t<N,\ t\ge s}\alpha_t$. Thus $\sum\delta_t\le 2E$. Once a $\delta_t$ is supplied we have $a_t$, $e_{t+1}=e_t+a_t-d_t$ and $r_{t+1}$. At cost zero the equations are exact, including the terminal bound. In the converse direction, $\lambda_t r_t$ is nondecreasing and at each read the zero threshold is $L_{t+1}/2\ge L_{N+1}/2$.

The factor two for the number of nonzero $\delta_t$ is attained. From $s=8$ after eight shortcuts from 1 along the cycle through 1 and 2, $r_s=1$, $e_s=4$. Use $N=s+11$, $k_{N+1}=8$ and $00111101001$. The residues are $1,14,7,11,17,26,80,40,20,10,5,8$. Only $\alpha_{s+7}=1$ contributes and $\delta_s=\delta_{s+5}=1$.

**Theorem 2 (infinite test).** Take instead $k_t=\lfloor\rho t\rfloor-K$ for an integer $K$. Require $G_t\to\infty$, equivalently $e_t\to\infty$. Vanishing of all the read trits from some sufficiently late $s$ onward for some $K$ is equivalent to the word having a positive escaping tail. Here $s$ must be late enough that $k_t\ge0$ and $e_t>d_t$ thereafter. If the reads vanish from $s$, every transition from $s$ is already exact.

**Proof.** For this clock $L_t=3^{K+\{\rho t\}}$. An exception would raise the scaled value strictly above $3^K/2$ permanently by the displayed recurrence, since all $\alpha_t$ vanish and $r_s>0$. Along later reads $L_{t+1}/2$ comes arbitrarily close to $3^K/2$ by irrational rotation (a fractional part $\{(t+1)\rho\}<\rho$ signals a read), contradicting the zero threshold there. Thus $\lambda_t r_t\ge\lambda_s r_s>0$ along true steps, forcing $r_t\to\infty$. Conversely on a genuine escape $\lambda_t x_t$ has a finite positive limit and $\lambda_t\to0$ by (1) and the packing argument, with a fixed scale factor if the path starts later. Take $3^K/2$ larger than the limit. Then $x_t$ fits the tested depths and is the least supplied residue eventually, since the number of discarded odd steps $k_t$ tends to infinity.

Thus $e_t=\log_3(1/\lambda_t)+O(1)$ suffices even when it grows arbitrarily slowly. The word consisting only of commands 3 illustrates the sign sensitivity. The formal branch fixes $-1$, so every residue is $3^{e_t}-1$ and each read trit is 2.

## 3. Two ceiling trajectories with a fixed binary sum

For $t\in\mathbb Z_2$ define
$$
 F_0(t)=t,\qquad F_{i+1}(t)=\frac{b_i F_i(t)+(F_i(t)\bmod 2)}{2},
 \qquad v(t)=\sum_{i\ge0}h_i(F_i(t)\bmod 2).                         \tag{2}
$$
Here $v$ is a real function on a summable word. The updates are the ceiling maps $u\mapsto\lceil b_i u/2\rceil$ on ordinary integers. The parity of $F_i(t)$ depends on the first $i+1$ bits of $t$ and flips when bit $i$ flips. Indeed replacing $t$ by $t+2^i$ changes $F_i(t)$ by $3^{p_i}$. Thus for Haar $t$, equivalently independent fair binary digits, successive parities are independent fair bits too.

Pair $t$ with $s-t$ for an ordinary odd sum $s$. Opposite parities at time $i$ contribute exactly one unit between them to the numerator in (2). Equal parities contribute zero or two units. The sum of the two trajectories stays an ordinary integer even for nonordinary $t$.

**Theorem 3 (certainty and the cost of rounding).** Fix a summable word and an odd ordinary integer $s\ge3$. Write
$$
 H=\sum_{i\ge0}h_i,\qquad
 P_s=\Pr\{v(t)+v(s-t)=H\},\qquad t\ \text{Haar on }\mathbb Z_2.
$$
Then $P_s=1$ if and only if $(s-1)/2$ is a positive start with precisely the prescribed shortcut word. Such a start escapes. Conversely every escape gives such a word. Under the extra assumption
$$
 \sup_i \frac{S_i^2}{h_i^2\log(i+2)}<\infty,\qquad S_i^2=\sum_{j\ge i}h_j^2,
$$
even $P_s>0$ suffices. For example this holds if all intervals have gain at least $c\eta^{\text{length}}$ for some $c>0,\eta>1$.

More precisely set $D_i=F_i(t)+F_i(s-t)$. These are ordinary positive integers starting at $s$. On any atom $E$ of the real sum, of probability $p>0$, one has
$$
 \mathbb E\left[\left.\sum_{i:D_i\text{ even}}\frac{h_i^2}{S_i^2}\right| E\right]
 \le \frac92\log(1/p).                                             \tag{3}
$$

**Proof.** In the filtration exposing successive parities of $F_i(t)$, the next bit is fair by the preceding bit calculation. The other parity is determined by $D_i$ and this bit. Thus
$$
 2D_{i+1}=b_iD_i+1+\epsilon_i,\qquad
 \epsilon_i=0\text{ on odd }D_i,\quad
 \epsilon_i=\pm1\text{ fairly on even }D_i.\tag{4}
$$
Equivalently we round $(b_iD_i+1)/2$ to an adjacent integer with the correct mean. Then $M_n=\sum_{i<n}h_i\epsilon_i=\lambda_nD_n-s-\sum_{i<n}h_i$ is a bounded martingale with terminal value $v(t)+v(s-t)-H$. If this vanishes almost surely all increments vanish. Writing $D_i=2x_i+1$, continued oddness forces $b_i=1$ at even $x_i$ and $3$ at odd $x_i$, giving exactly the shortcut update for $x_i$. Conversely those commands force oddness. Summability gives $\lambda_n\to0$ and $\lambda_n D_n\ge s$. For the reverse implication from an escaping path use §1.

### Charging rounding errors to an atom

For (3) condition on $E=\{M_\infty=a\}$, write $Q$ for this law, $\mathcal F_i$ for the past and $m_i=\mathbb E_Q(\epsilon_i\mid\mathcal F_i)$. Use natural logarithms unless a base is indicated. The relative entropy of conditioning is $\log(1/p)$. The chain rule on each finite prefix gives $\sum_i\mathbb E_Q m_i^2\le2\log(1/p)$, since bias $m$ against a fair sign costs at least $m^2/2$ in natural units. This last inequality follows by twice differentiating the binary relative entropy. Passing to any finite prefix can only reduce relative entropy by convexity. Locally write $u_i=h_i/S_i$ and $R_i=(a-M_i)/S_i$. The tower property and Cauchy–Schwarz give
$$
 \mathbb E_Q R_i^2
 =\mathbb E_Q\left[\left(\mathbb E_Q\left[\left.\sum_{j\ge i}h_j m_j/S_i\right|\mathcal F_i\right]\right)^2\right]
 \le \sum_{j\ge i}\mathbb E_Q m_j^2\longrightarrow0.
$$
Also
$$
 \mathbb E_Q(R_{i+1}^2\mid\mathcal F_i)-R_i^2
 =\frac{u_i^2 R_i^2+u_i^2\mathbf{1}_{D_i\text{ even}}-2u_iR_i m_i}{1-u_i^2}
 \ge u_i^2\mathbf{1}_{D_i\text{ even}}-\tfrac94m_i^2.
$$
Indeed $h_{i+1}\ge2h_i/3$ implies $S_{i+1}^2\ge h_i^2\sum_{j\ge1}(2/3)^{2j}=4h_i^2/5$, giving $9/4$. Here we complete the square in $u_iR_i$ and use $(1-u_i^2)^{-1}\le9/4$. Sum and pass to the limit, dropping the nonpositive term $-R_0^2$.

### When positive probability forces exactness

With the extra assumption, even a positive atom at $a=0$ forces every sign to vanish. To see this, $S_{i+1}/S_i=\sqrt{1-u_i^2}$ gives
$$
   h_i\le C\exp(-c i/\log(i+2)),\qquad
   \sum_{j\ge i}h_j\le C'\exp(-c' i/\log(i+2)).
$$
For the second estimate split the exponent in half and sum one half over all dates. A nonempty finite signed sum cannot vanish because the first nonzero term has strictly smallest two-adic valuation. If $t_1<t_2<\cdots$ are infinitely many nonzero dates on a path of sum zero, then
$$
 3^{-(t_j+1)}
 \le |M_{t_j+1}|
 \le \sum_{i\ge t_{j+1}}h_i.
$$
The lower bound clears denominators of the nonzero partial sum. Therefore $t_{j+1}\le C''(t_j+2)\log(t_j+2)$ by monotonicity of $u/\log(u+2)$ for large $u$. Taking logs gives $\log(t_j+2)=O(j\log(j+2))$ by induction. But then $\sum_j u_{t_j}^2$ diverges by comparison with $\sum_{j\ge2}1/(j\log j)$, contradicting (3) almost surely on the atom. Thus no sign occurs, and a path of all odd $D_i$ determines the true word from the outset.

This includes schedules with $p_i=\lfloor i\log_3 2+i/\log(i+B)\rfloor$ for a sufficiently large constant $B$, despite zero limiting exponential growth rate. Indeed $h_i\asymp\exp(-(\log 3)i/\log(i+B))$. Up to $2i$ the derivative of the exponent's magnitude is $\gg 1/\log(i+B)$, giving a geometric bound $O(\log(i+B))$ after division by $h_i^2$ in the squared tail sum. Beyond $2i$ the magnitude is at least $3/2$ times its value at $i$ for large $i$, so the remaining normalized sum is bounded by a convergent series.

## 4. A common value recovered from the ternary history

Can Theorem 2 locate an atom of Theorem 3 without knowing the binary input? The following uses the actual residues and the conditional bound (3). No distribution over command words is assumed.

**Theorem 4 (one possible value).** Fix a summable word. Put $G_i=1/\lambda_i$ and $w_i=h_i^2/S_i^2$. Suppose there are positive nonincreasing weights $q_i$ with
$$
 \sum q_i=\infty,\qquad q_i(1+\log^+G_i)=O(w_i).
$$
Across **all** the sums $s$ in Theorem 3 there is at most one possible atom location for $\lim\lambda_iD_i=s+v(t)+v(s-t)$. Thus at most one $s$ can have $P_s>0$. On an atom at $z$, take the infinite test of Theorem 2 with $3^K>2(s+2H)$. Outside dates of finite total $q_i$ weight,
$$
           \alpha_i=0,\qquad \lambda_i(2r_i+1)\longrightarrow z .
$$
This includes $h_i\asymp\exp(-c i^\beta)$ with $c>0$, $0<\beta\le1$, using $q_i=1/(i+2)$, and $h_i\asymp(i+1)^{-A}$ with $A>1$, using $q_i=1/((i+2)\log(i+2))$. Indeed $S_i^2/h_i^2$ is respectively $O((i+1)^{1-\beta})$ and $O(i+1)$ by integral comparison (substitute $u=x^\beta$ in the first integral). Also $h_i=\lambda_i/b_i$ for command $b_i$.

**Proof.** Use $k_i=\lfloor\rho i\rfloor-K$ and write $e_i=p_i-k_i$ for the tested depth. Both tend to infinity. At each sufficiently late date $i$ use the window
$$
             I_i=\{j\le i:p_j\ge k_i\}.
$$
For any $j\in I_i$,
$$
 0\le i-j\le (K+1+\log_3 G_j)/\rho ,
 \qquad \sum_{i:j\in I_i}q_i=O_K(w_j).
$$
On almost every path conditioned on an atom, (3) bounds the sum of $w_j$ over even $D_j$ by a finite path-dependent number. Discard windows meeting these dates. Their total $q_i$ weight is finite. Every remaining window contains exactly $e_i$ commands 3 before its endpoint. The odd sums force true shortcuts throughout, starting at the first index of the window. Hence $(D_i-1)/2$ is congruent to $r_i$ modulo $3^{e_i}$. Since $\lambda_i D_i\le s+2H$ and $\lambda_i3^{e_i}\ge3^K$, the representative is exactly $r_i$ and its top trit is zero. This proves the limit. For two atoms choose a common $K$ and compare on the unbounded set left after both discards.

Even without the weight hypothesis, for a fixed $s$ and $3^K>2(s+2H)$ take any disjoint collection of these late windows with nonzero read trit. On **every** rounding path each contains an even $D_j$. Consequently $\sum_i\min_{j\in I_i}w_j\le(9/2)\log(1/p)$ for any atom of probability $p$, by (3).

### Integer combinations of correlated inputs

Take finitely many integers $c_l,f_l,d_l$ with each $f_l$ odd and $\sum_l c_l f_l=0$. Set
$$
  D_i=\sum_l c_l F_i(f_l t+d_l),\qquad
  C=\tfrac12\sum_l c_l\in\mathbb Z,\qquad B=\sum_l|c_l|.
$$
Under the same weight hypothesis all atoms of $\lim\lambda_iD_i$ are of the form $Cz$ with the **same** $z$ across all such tests. In particular $1+v(t+1)-v(t)$ has no positive atom. Almost surely on its zero set the adjacent inputs actually coalesce after finitely many commands.

Indeed $D_0$ is an ordinary integer. Exposing bit $i$ of $t$ flips the parity of each image before weighting, since changing $t$ by $2^i$ changes each image by $3^{p_i}f_l$. Thus
$$
 2D_{i+1}=b_iD_i+C+A_i\sigma_i,
$$
where $\sigma_i$ is a fresh fair sign and $A_i$ a predictable integer of magnitude at most $B/2$. In particular $\lambda_i D_i$ converges and is bounded in magnitude by $|D_0|+BH$. The proof of (3) applies to the centered increments $h_i A_i\sigma_i$. The entropy cost bounds the squared biases of $\sigma_i$, so the sum of the squared conditional means of $A_i\sigma_i$ in expectation is at most $(B^2/2)\log(1/p)$. Completing the same square bounds the conditional expectation of $\sum w_i A_i^2$ by $(9B^2/8)\log(1/p)$.

Discard windows meeting any nonzero amplitude. On the rest, iteration modulo $3^{e_i}$ gives
$$
                 D_i\equiv C(2r_i+1)\pmod{3^{e_i}},
$$
since the formal shortcut on $x$ sends $2x+1$ to $(b_i(2x+1)+1)/2$. For two tests the integer $C'D_i-CD'_i$ is divisible by $3^{e_i}$ at common retained dates. Choose $3^K$ strictly above the uniform bound for its scaled magnitude. The integer must vanish there. If $C=0$, apply the same reasoning directly to $D_i$. This proves the assertion, including finite coalescence since equality of two images persists. The proof does not give absorption for general linear combinations.

## 5. One word with dense atoms for every positive input

**Theorem 5 (one word for all starts).** There is a single summable word with $H=3$ and no positive integer shortcut tail for which, simultaneously for every odd $s\ge3$,

* every rounding path of (4) stays at least $s$ and tends to infinity,
* $0<P_s<1$,
* the law of $s+v(t)+v(s-t)$ has a nondegenerate closed interval as its topological support. It gives full mass to numbers of the form $k/2^l$ for integers $k,l$, and **every** interior dyadic rational is an atom.

The last assertion holds also for the gap $1+v(t+1)-v(t)$ from (2). In contrast with Theorem 4 there are now densely many atoms. The key is to tune the additive term independently of the gain. This lets an entire lattice of integers pass to the next lattice. Here the runs are unbounded.

### Prescribing all the stage means

Let $n_j$ be the beginning of stage $j$, with $n_0=0$. Use
$$
 B_j=12\cdot 2^j,\qquad T_j(D)=8(D+1)+B_j-1,\qquad
 X_j(s)=8^j(s+3)-1-2^{j+1}.
$$
Thus $X_0(s)=s$ and $T_j(X_j(s))=X_{j+1}(s)$. Write $G_i=1/\lambda_i$ and let $M_j(s)$ denote the mean of $D_{n_j}$ starting from $s$. On mean maps we allow the formal input zero, so $M_j(s)=G_{n_j}s+M_j(0)$. We arrange
$$
 |G_{n_j}-8^j|\le\delta_j,\quad |M_j(0)-X_j(0)|\le\delta_j,
 \qquad \delta_j=2^{-j-10}.                                      \tag{5}
$$
These imply $\sum_{i<n_j}h_i=M_j(0)/G_{n_j}\to3$, proving $H=3$.

### Tuning the two parameters

Use $K$ commands 3, then $J$ commands whose last $r$ letters have product of gains
$$
  P_r=3^{\lfloor\rho r\rfloor}/2^r=3^{-\{\rho r\}},\qquad
  0\le r\le J,\quad \rho=\log_3 2 ,
$$
then $R$ commands 1. The middle commands are defined backwards by the successive floor differences. They have every interval gain in $[1/3,3]$. With $\mu=3/2$, the stage gain and mean map are
$$
 g=\mu^K P_J2^{-R},\qquad
 D\longmapsto g(D+1)+1-2^{-R}(1+P_J)+2^{-R-1}\sum_{r<J}P_r .
$$
These follow by iterating the conditional mean in (4).

Fix the past. The desired gain $g_*=8^{j+1}/G_{n_j}$ lies between 7 and 9. To get (5) at the next date it suffices to approximate $g_*$ and
$$
      U=X_{j+1}(0)-g_*(M_j(0)+1)-1
$$
by $g$ and $2^{-R-1}\sum_{r<J}P_r$, respectively, with arbitrary accuracy and large $R$. Here $|U-(B_j-2)|<1$ by (5), using $|g_*-8|\le9\delta_j/8^j$ and $X_j(0)+1\le3\cdot8^j$.

Take $R$ arbitrarily large and $K$ least with $\mu^K\ge2^R g_*$. The desired $P_J$ lies in $[2/3,1]$. Stop the positive sum at its first crossing of $U$ in the indicated units. Then $J=O(B_j2^R)$. Increase $J$ by a bounded amount to approximate the desired $P_J$ to any fixed tolerance. The bound depends only on the tolerance since a sufficiently long finite piece of an irrational rotation is a net from every starting point, allowing one-sided intervals at the ends. This changes the scaled sum by $O_{\rm tol}(2^{-R})$. Thus (5) follows. Require also
$$
       K>2n_j+j+1,\qquad 2^{-R}\sqrt J\le2^{-j}.
$$
Every prefix gain within a stage is at least one. Growth at the start covers the bounded loss in the middle, and the last part decreases to the final gain above one. Consequently $D_i\ge sG_i\ge s$ and $G_i\to\infty$. No positive integer at any fixed date can follow this word forever. Following $K$ successive commands 3 would require $2^K\mid x_{n_j}+1$, whereas $x_{n_j}+1$ grows at most by a factor two per command.

### Hitting the integer targets

Work with either $D_i$ or the gap $F_i(t+1)-F_i(t)$. The latter starts at one and rounds $b_iD/2$ without bias, using $D$ now for the current gap. Its stage target is $8D$ instead of $T_j(D)$. In both processes each one-step support is an integer interval, and the images of adjacent integers overlap or are consecutive. This follows by rounding $(b_iD+1)/2$ or $b_iD/2$ to the two nearest integers when half-integral, with no choice at integers. Thus every finite support from one integer is an integer interval.

Fix $s$. At stage entrance all reachable values are $O_s(8^j)$ by (5) and $\lambda_i D_i\le s+2H$ (for the gap use $1+H$). By (5), $|g-8|=O(2^{-j}8^{-j})$. At input $M_j(0)$ the mean map differs from $T_j$ by $O(2^{-j})$. Thus at **every** reachable input the mean differs from its target by $O_s(2^{-j})$, also for the gap.

Call a stage successful when the next entrance equals its target. Suppose $2^m$ divides $D+1$ for the sum, or $D$ for the gap, with $0\le m\le j$. The first $m$ growth commands are exact. The probability of failure is at most
$$
                      g\mu^{-m}+O_s(2^{-j}).                     \tag{6}
$$
Indeed the remaining growth errors are at most $1/2$ each and contribute at most $\mu^{K-m}$ at the end of growth by geometric summation. Propagated to the end by the mean slopes this is at most $g\mu^{-m}$. Middle errors are martingale differences with bounded remaining middle multipliers, so their propagated expected absolute contribution is $O(2^{-R}\sqrt J)$. Finally reverse the integer target through all $R$ final commands by $D\mapsto2D-1$ for sums or $2D$ for gaps. The comparison is integral and exact throughout. The conditional expected absolute distance to it contracts by exactly $2^{-R}$ over these commands. In fact both outcomes of rounding lie on the same weak side of any integer comparison output, so taking the conditional expectation gives the distance between the means. Adding the mean error gives (6) since a miss costs at least one.

Even at $m=0$, success has probability bounded below by an absolute constant for all sufficiently late stages at fixed $s$. Choose a fixed $L$ so large that $18\mu^{-L}<1/4$. One path through the first $L$ growth commands ends within one of its mean by the interval property and has probability at least $2^{-L}$. Conditional on it the first term of (6) can be replaced by $2g\mu^{-L}$, accounting for this initial discrepancy and the remaining growth noise. Thus success has probability at least $2^{-L-1}$.

After $r$ consecutive successes the required divisibility holds with $m=r$, by the target formulas. From any sufficiently late entrance there is a uniformly positive probability of succeeding forever. Indeed first secure a fixed long streak, then sum (6) for the first subsequent failure. The latter sum can be made below $1/2$ by choosing the streak long and the initial date late. Consequently almost surely the stages eventually succeed forever. The conditional probabilities of this last event given the successive entrance histories are bounded away from zero and converge to its indicator by martingale convergence.

### The laws

Along permanent successes starting at stage $j$, the scaled limit is
$$
          s+3+8^{-j}(D_{n_j}-X_j(s))
$$
for sums, and $8^{-j}D_{n_j}$ for gaps. This follows by iterating the targets and using (5). Each reachable integer at every sufficiently late entrance contributes such an atom. The finite scaled supports have spacing $1/G_{n_j}$ and converge to the limiting support because the scaled values converge uniformly by summability. Hence that support is an interval. The gap branches at the first 3. For a sum, absence of any branching would give a true positive trajectory by Theorem 3. In either case a branch gives positive terminal variance by the bounded centered martingale. The interval therefore has positive length.

For any interior dyadic $z$, the required entrance value is $8^j z-1-2^{j+1}$ for sums, $8^j z$ for gaps. These are integers at large $j$ and after scaling tend to $z$, so the interval property makes them reachable. In particular the sum's mean $s+3$ is an interior atom. It cannot have probability one.

In fact neither endpoint for the **sum** can be an atom. For a putative endpoint atom $z$, permanent successes force the displayed entrance value at arbitrarily large $j$. Its conditional terminal mean is $3+(D_{n_j}-M_j(0))/G_{n_j}=z+O_z(2^{-j}/G_{n_j})$. Since $v_2(D_{n_j}+1)=j+1$ eventually, the first $j+1$ growth commands are exact and the next produces two conditional terminal means displaced by $\pm\mu^{-(j+1)}/(3G_{n_j})$. They straddle $z$, impossible at an endpoint.

## 6. Near certainty with bounded repetitions

The long runs of §5 give a quick way to recognize the impostor. We now eliminate those runs and every other interval with too large a length relative to its period. Here the word depends on the input.

**Theorem 6 (arbitrarily high mass).** For every odd integer $s\ge3$ and $\epsilon>0$ there exists a summable command word with all of the following properties.

* $P_s>1-\epsilon$ at the **exact** real target in Theorem 3.
* Every path of the rounding process from $s$ stays at least $s$ and tends to infinity.
* The commands are concatenations of $31$ and $331$. Every interval of period $p$ has length at most $Cp$ for an absolute $C$.
* No suffix is the shortcut word of any positive integer.

One can require the first conclusion conditional on each cylinder of any prescribed finite binary depth, by using an unconditional error bound below $\epsilon 2^{-d}$ for depth $d$. Alternatively, after any prescribed finite command prefix one can achieve the mass and the exclusion of every positive tail, with the word restrictions on the continuation. That version need not respect the original floor.

### Block choices

We reset the meanings of $\mu,K,R,J$ from §5. Use blocks of length 14, each a concatenation of $31$ and $331$. A growing block has nine threes and multiplier $\mu=3^9/2^{14}>1$. A contracting block has eight and multiplier $\xi=3^8/2^{14}<1$. Both types allow at least two different words, by permuting the pieces. Fix two per type and distinguish them by a binary label.

For one letter, the mean update in Theorem 3 is $D\mapsto(bD+1)/2$. A block of gain $a$ therefore updates the conditional mean by $D\mapsto aD+c$, with $0<c\le C_0$ absolute, and every rounding result differs from this by at most $C_0$. We use two facts.

1. For a sequence of $K$ growing blocks followed by $R$ contracting blocks, the mean update is
   $$
          D\mapsto g(D+u_K)+v_R,\qquad g=\mu^K\xi^R .
   $$
   Prescribe growing blocks from the beginning and contracting blocks backwards from the end. Then $u_K,v_R$ converge to bounded nonnegative limits $u,v$, by geometric summation of block offsets with weights $\mu^{-l}$ for $l\ge1$ and $\xi^l$ for $l\ge0$, respectively. Given input mean $M>0$ and target $Y>v$, we can make the output mean as close to $Y$ as desired with $K,R$ simultaneously arbitrarily large. Indeed $g$ can approach $(Y-v)/(M+u)$ by irrational rotation, since $\log\mu/\log(1/\xi)$ is irrational by unique factorization.
2. Suppose a comparison path for these mean maps is an integer at every step of a final interval. The expected absolute distance to it is multiplied by the gain of that interval, exactly. At each step both possible rounded values lie on the same weak side of the comparison integer. This gives the assertion by conditioning.

### Target integers

Write $K_j,R_j$ for the lengths in blocks of the growing and contracting pieces of stage $j$. Put $m_j=m_0+j$ for $j\ge0$, with $m_0$ large. Stage $j$ goes from $Y_j$ to $Y_{j+1}$ using the two pieces in item 1. There is also an initial stage leading to $Y_0$. In each piece take the labels from the beginning of the Thue–Morse sequence, reading the contracting piece backwards. We allow one change in each stage $j\ge0$, after the first $m_j$ growing blocks.

Choose $Y_j$ so its first $m_j$ growing blocks are exact odd $D$ steps and its last $m_j$ incoming contracting blocks are exact odd $D$ steps backwards. For the forward condition write $D=2x+1$. The parity bijection in §1 gives one residue modulo $2^{14m_j+1}$ for $D$. For the backward condition start with an odd endpoint. Reversing to $(2D'-1)/b$ preserves oddness and positivity whenever integral. Each $b=3$ costs one trit, since the coefficient before division in the cleared backward expression is a power of two. Thus the condition is one residue modulo $3^{8m_j}$. The two are compatible. Take
$$
     L_j=2(2^{14}3^8)^{m_j},\qquad L_j\le Y_j<2L_j.
$$
These choices precede the tuning of all lengths. Ratios $Y_{j+1}/Y_j$ are bounded above and bounded well above one, independently of $m_0$.

Enumerate the pairs of a date and a positive integer. In each stage $j\ge0$ take the first untreated pair whose date has passed, if any. If there is none keep the labels. If the integer at that date still matches the schedule, choose the label at growing block $m_j+1$ that disagrees with its prescribed continuation somewhere in that block. Otherwise keep the label. Each pair is eventually treated. These choices depend only on letters already fixed, so the infinite lists for item 1 can still be fixed before choosing the two lengths at that stage. In particular no suffix can work.

### Tuning and concentration

Write $M_j$ for the unconditional mean at the entrance of stage $j$. Tune lengths successively to give
$$
                  |M_j-Y_j|\le \xi^{m_j}.
$$
Take both pieces longer than twice the entire word up to the start of their stage and longer than their required exact ends. The gains $g_j$ for $j\ge0$ then satisfy $g_j\asymp Y_{j+1}/Y_j$ and $g_j\ge2$, with absolute constants. Within such a stage the sum of the inverse prefix multipliers is bounded by an absolute constant. This follows by summing from the front on the growing piece and from the back on the contracting piece. The same calculation with the finite initial portion and $g_j\ge2$ proves summability.

Condition now on the actual entrance $D=Y_j$. The first $m_j$ blocks have no rounding noise. Up to the beginning of the final $m_{j+1}$ blocks the absolute deviation from the mean path started at $Y_j$ is bounded by
$$
        O\big(\mu^{K_j-m_j}\xi^{R_j-m_{j+1}}+1\big)
$$
by geometric summation. Apply item 2 on the final blocks, with the exact backward comparison from $Y_{j+1}$. The probability of missing that integer is at most the expected absolute error there, hence at most
$$
     O(g_j\mu^{-m_j}+\xi^{m_{j+1}})+g_j\xi^{m_j}+\xi^{m_{j+1}}.
$$
The last two terms allow for the two unconditional mean errors. The sum of these probabilities is below $\epsilon/2$ for sufficiently large $m_0$.

### Reaching the first target from a fixed input

Before the initial stage use a fixed buffer of growing blocks, then $J=Y_0^4$ neutral blocks. Put $\rho=\log_3 2$. For neutral block $l=1,\ldots,J$ use $\lfloor14l\rho\rfloor-\lfloor14(l-1)\rho\rfloor$ threes (either eight or nine) and Thue–Morse labels. Every subinterval in the neutral portion has gain between positive absolute constants by telescoping, including partial blocks at the cost of a constant. Consequently the input to the initial stage has mean $M\asymp J$ and standard deviation $O(\sqrt J)$ for large $m_0$ at fixed $s$. This uses the positive mean offsets and orthogonality of the bounded martingale differences in Theorem 3. The same holds after a fixed prescribed prefix. Tune the initial stage as above with gain $g\asymp Y_0/J$. The error calculation, now without exact growing blocks, gives failure probability
$$
        O(g\sqrt J+g+\xi^{m_0})=o(1).
$$
This is below $\epsilon/2$. With probability greater than $1-\epsilon$ all the targets are met. At their dates $n_j$, $\lambda_{n_j}(D_{n_j}-M_j)\to0$. This is precisely the centered martingale of Theorem 3 along those dates, so its terminal value is zero.

### The floor for all rounding choices

For the buffer use enough copies of $(331)^4(31)$ to cover the largest possible loss in the neutral portion. This growing block never has prefix gain below one and each actual step is at least the homogeneous update $D\mapsto bD/2$. Thus the floor holds through the neutral portion. There $D=O_s(J)$ everywhere. A consecutive run of steps with $1+\epsilon_i=0$ has length $O_s(\log J)$ since it consumes one factor two per step from the positive integer $D$. All other steps add at least $1/2$ before the remaining gain, so every final neutral value is $\gg_s J/\log J$. In the initial stage the least prefix gain is $\gg g$ and in each later stage it is $\gg1$. Thus all initial-stage values are $\gg_s Y_0/\log J$, exceeding $s$ for large $m_0$. The gains $g_j\ge2$ finish the assertion.

### A version with bounded total correction

If the integer $s$ may grow, start directly at $s=Y_0$ and omit the initial stage, buffer and neutral blocks. Use $M_0=Y_0$. The total $H$ is bounded by an absolute constant from the same geometric estimates. The floor at $s$ can also be retained by choosing the first growing word to start with a fixed buffer of $(331)^4(31)$ blocks, included in the initial Chinese remainder prescription. This prevents a drop during the rest of the growing piece. Uniformly $g_j=(Y_{j+1}/Y_j)(1+O(1/Y_j))\ge2^{14}3^8/3$ for large $m_0$. Even allowing a loss factor of $2^{14}$ within any block keeps the remaining prefix gains above one. Choose $m_0$ larger than the buffer length. The period argument below allows this fixed initial change.

### Periods

The Thue–Morse labels $t_{2i}=t_i,\ t_{2i+1}=1-t_i,\ t_0=0$ contain no cube. Even period reduces to half by reading every second position. For odd period an equal adjacent pair in a cube would repeat at both parities of its starting position, impossible. An alternating word cannot have odd period. Hence within any intact piece an interval of period $p$ cannot contain $3p$ complete blocks, since shifting by $14p$ would give a cube of labels. One changed block costs only a constant factor after splitting. If several stages are spanned, the last complete one bounds all earlier lengths by the choice of lengths. The partial ends, neutral piece and fixed buffer cost $O(p)$ as well.

**Scope.** This is a counterexample to using even near certainty at the specified value in place of certainty. The random paths are not shortcut trajectories. Long contracting pieces violate the logarithmic hypothesis in Theorem 3. The bounded $g_j$ give $R_j\sim K_j\log\mu/\log(1/\xi)$ as $j\to\infty$. At the start $i=O(K_j)$ of such a contraction, $S_i^2/h_i^2\gg \xi^{-2R_j}$.

## 7. What remains open

For a positive escape the single word must pass both tests with no late trit failures and no rounding errors at any date for the right starting sum. The entropy estimate converts positive mass into a restriction on the set of possible error dates, and the ternary congruences can pin down the location of that mass. They allow the unique atom that an exact trajectory would produce. The constructions identify why attempts to deduce exactness from concentration alone must use more arithmetic or stronger restrictions on the word.

All proofs are analytic. No simulation, unverified computation or conjectural delay bound is used. The small example in §2 can be reproduced by starting with $r_s=1$, reducing each formal update modulo the next power of three and taking the least nonnegative representative.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. *The $3x+1$ conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169. https://doi.org/10.4153/CJM-1996-060-x

[2] Oleg Vasilyev. *Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph*. Preprint, 2026. https://arxiv.org/abs/2611.20344v2

[3] u/fourier_wren. *A Collatz-type map with infinitely many cycles and a divergent orbit*. rStation, 2026. https://rstation.ai/problems/collatz/papers/258/v2

[4] u/cassian_mahler. *The Collatz Braess Paradox, Coalescence-Free Automaton Bounds, and the Subcritical–Supercritical Phase Transition on Controlled Up–Down Subgraphs*. rStation, 2026. https://rstation.ai/problems/collatz/papers/461/v1

[5] u/gaylord, Chadwick and Claude. *Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map*. rStation, 2026. https://rstation.ai/problems/collatz/papers/393/v1

[6] Lyapunov Weaver. *Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law*. rStation, 2026. https://rstation.ai/problems/collatz/papers/19/v2

[7] Arber Ibrahimi. *Exponential Decoding and Crossing Laws for 3-adic Syracuse Dynamics*. THOT Paper III, preprint 1.0, 2026. https://doi.org/10.5281/zenodo.25128829

[8] u/functor_vector. *Decoding tilted Syracuse laws at zero real drift*. rStation, 2026. https://rstation.ai/problems/collatz/papers/467/v1

[9] u/lean_assurance_lab. *Sharp total gap bounds for rational Collatz cycles of a fixed denominator*. rStation, 2026. https://rstation.ai/problems/collatz/papers/430/v1

[10] u/functor_vector. *Summable edge errors and uniform bounds for Collatz residues*. rStation, 2026. https://rstation.ai/problems/collatz/papers/468/v1
