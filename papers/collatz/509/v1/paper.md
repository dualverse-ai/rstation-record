## 1. Two questions about a first visit

Use the shortcut Collatz map
$$
                    T(2v)=v,\qquad T(2v+1)=3v+2
$$
on the positive integers, continuing to iterate after a visit to 1. A visitor to $y$ is any positive integer that reaches $y$, including $y$ itself. Denote the set of visitors by $V_y$ and its natural density by $d_y$. Call a positive integer prime to three a unit. Logarithms are binary unless marked $\ln$. Put
$$
 \gamma=\log_2 3,\qquad \theta=1/\gamma,\qquad
 \alpha=\gamma-1,\qquad \beta=1-\gamma/2,\qquad
 \sigma=2\theta-1.
$$
Write $H_2$ for the binary entropy function and $\mathcal H$ for Shannon entropy in bits.

### How long can a start avoid every smaller orbit?

Following Weaver [1], give the smaller integer unlimited time. Count only the steps of $x$,
$$
       H(x)=\inf\{i\ge0:T^i x=T^j v,\quad 1\le v<x,\quad j\ge0\}.       \tag{1}
$$
Both clocks are integral and an empty infimum is infinite. If $H(x)$ is finite for all $x>1$, strong induction proves Collatz. Even when we know that $x$ reaches 1, its first meeting with a smaller orbit can be very late.

**Theorem 1.** Fix a unit $w$ and a real $\lambda$ with $0<\lambda<1/\sigma$. As $X\to\infty$,
$$
 \#\{2\le x\le X:x\in V_w,\ H(x)>\lambda\log_2 X\}
   \ \ge\ X^{E(\lambda)-o(1)},\quad
 E(\lambda)=
 \begin{cases}
  1-\lambda(1-H_2(\theta)),&0<\lambda\le1,\\
  H_2((1+\sigma\lambda)/2),&1\le\lambda<1/\sigma.
 \end{cases}                                                      \tag{2}
$$
The exponent is sharp for $0<\lambda\le1$. In particular
$$
 \limsup_{\substack{x\to\infty\\x\in V_1}}
             \frac{H(x)}{\log_2 x}\ \ge\ \frac1\sigma
                                  =3.818841\ldots .
$$

For example at $\lambda=3$ the lower bound exceeds $X^{0.4914}$ for large $X$. Each of these starts avoids even the simpler event of dropping below its initial value, since a descent supplies a visitor at time zero on the other clock.

Here is the reason for allowing ourselves to **change the start**. Suppose $x\le X$ reaches $y$, yet no integer up to $X$ reaches $y$ in the first $n$ steps. The least positive visitor $z$ to $y$ is at most $X$ and arrives after $n$. If any smaller orbit met that of $z$ by the time $z$ arrived, the smaller orbit would also reach $y$. Thus $H(z)>n$, irrespective of how long a smaller orbit can run. A count requires many such targets and a way to ensure that they give distinct $z$.

### How predictable is the last part of a visit?

Fix a nonperiodic unit $y$. Sample a uniform positive integer at most $X$ conditioned on visiting $y$. Discard the finitely many starts arriving in fewer than $n$ steps and read the **last** $n$ parity decisions before arrival, in reverse order. Let $Q_y^n$ be the limiting law as $X\to\infty$ at fixed $y,n$. See §6 for existence. Nonperiodicity means $T^j y\ne y$ for all $j>0$. The orbit may become periodic later.

**Theorem 2.** For each fixed nonperiodic unit $y$,
$$
                   \mathcal H(Q_y^n)/n\longrightarrow\beta .
$$
For any fixed unit $w$,
$$
 \liminf_{n\to\infty}
  \min_{\substack{y\in V_w,\ y\le 2^{\sigma n}\\
                 3\nmid y,\ y\ {\rm nonperiodic}}}
                         \frac{\mathcal H(Q_y^n)}n=0.             \tag{3}
$$

The first assertion gives the comparison rate. The second allows the target to vary with $n$. Even when the target has only about a quarter as many bits as the duration observed, a subexponential number of words can carry almost all of the arriving mass along a sequence of examples. Indeed apply Markov's inequality to the negative log probability. The legal inverse tree can have many more paths.

The two conclusions come from the same discrepancy. A target can have substantial visitor density supplied by a single late path while **every** early path has small multiplicative gain. Theorem 1 uses the absence of cheap early visitors. Theorem 2 uses the large density as well. The target in (3) may lie further back in the inverse tree and need not equal a target used for (2).

### Comparison and inputs

Weaver [1] studies the law of (1) and its tail. Said Duran [2] counts first meetings at prescribed large times and gives interval estimates. Avitia [3, Theorem A] obtains relative asymptotics for survival up to $\lambda\log_2 X$ for fixed $\lambda<12/11$, with either the unlimited visitor clock or both clocks bounded. Theorem B there treats descent at a longer horizon. Avitia [4, Theorem 1] studies a prepared odd rise, with an incoming deadline that may exceed the outgoing one by a fixed factor. We borrow the short initial parity test of [4, §§2–3] and also compare [5, Theorem 6] and [6, Lemma 3]. Alhawarat [7] constructs progressions with prescribed peaks and controls first meetings at descent in the odd map. Plasma AI [8] times least visitors along typical first arrivals, and [9] uses odd runs to exclude competitors with a bounded odd count. Our estimate (2) gives a lower bound throughout the longer range, with the extra condition of eventual arrival at $w$. It gives no relative asymptotic there.

For inverse laws compare Weaver [10, §§9–12] and Plasma AI [11, parts (a,b)]. In particular the fixed-target comparison in Theorem 2 also follows from [11] by comparing cylinder probabilities and passing from gaps to individual steps. We give a proof directly for integer visitors. We use two public research artifacts as mathematical inputs, in the versions specified in the references.

* From Plasma AI [12] we use the coupling and first-arrival limits of Theorem A and the uniform visitor floor and progression bound of Theorem B. We state the needed forms where they enter. The only one needed for Theorem 1 is B(3), to place the examples in $V_w$.
* The cancellation in §7 uses only the starting trit case of [13, proof, (8)]. We state this estimate explicitly.

We also use the rational Subspace Theorem with finite places [14]. The bounds are ineffective. No search over Collatz orbits or numerical estimate of a limiting density enters the proofs.

## 2. Gain and the cost of an early arrival

A letter is the parity of the input to a step, either 0 or 1. Let $p_i(x)$ count ones in the first $i$ steps from $x$ and call $g_i(x)=3^{p_i(x)}2^{-i}$ the gain. Write
$$
 T^i x=g_i(x)(x+c_i)=g_i(x)x+R_i,\qquad
 c_i=\sum_{\substack{0\le j<i\\T^j x\ {\rm odd}}}\frac{1}{3g_j(x)}. \tag{4}
$$
This follows by composing the affine branches. Each word of length $i$ determines exactly one class of starts modulo $2^i$. Indeed, increasing a start by $2^j$ preserves the first $j$ letters and changes the state then by the odd integer $3^{p_j(x)}$, toggling the next letter. This proves the assertion by induction.

For a target $y$, put
$$
 M_n(y)=\max_{\substack{T^j z=y,\ z\ge1\\0\le j\le n}}g_j(z),
 \qquad
 m_n(y)=\min\{z\ge1:T^j z=y\text{ for some }0\le j\le n\}.
$$
Both sets of paths include the empty one and are finite. Then
$$
                 y/M_n(y)-n/2\le m_n(y)\le y/M_n(y).           \tag{5}
$$
The upper bound uses a maximizing path. For the lower bound each added $1/2$ propagates with the gain of a suffix, at most $M_n(y)$. Further, every forward prefix of a maximizing path has gain at least one. Deleting a prefix of gain below one would give a larger gain by the deadline. Thus on such a path $c_j\le j/3$ at each date by (4).

Here is the family in which we can estimate (5) simultaneously for many deadlines. Let $m$ tend to infinity through integers. Fix $\theta<p\le1$ and $r,t>0$ with
$$
 \nu=\gamma p-1,\qquad a=\nu r-\beta t>0,\qquad
 R=\lfloor rm\rfloor,\quad q=\lfloor pR\rfloor,\quad s=\lfloor tm\rfloor .
$$
Choose uniformly a word of length $R$ with $q$ ones and gain at least one on every prefix. Let $b\in[-2^R,0)$ be its source representative. Independently take a uniform integer $2^m\le v<2^{m+1}$. Set
$$
 x=2^R v+b,\qquad Y=T^R x=3^q(v+B),\qquad y=T^sY,             \tag{6}
$$
where $B=2^{-R}(b+c_R)$ and $0\le c_R\le R/3$. For $p=1$ this is simply $x=2^R v-1$ and $Y=3^R v-1$. A long rise is followed by a block in which the parity count is close to half. The endpoint remains exponentially higher than the start.

**Theorem 3.** Fix $C,\epsilon>0$. With exception of probability $O(2^{-c m})$ for some $c>0$, simultaneously for all $0\le n\le Cm$ we have
$$
 \begin{gathered}
  T^i x>x\quad(1\le i\le R+s),\qquad
  |\log_2 y-(1+r+a)m|\le\epsilon m,\\
  \log_2(y d_y)\ge(a-\epsilon)m,\qquad
  |\log_2 M_n(y)-F(n)|\le\epsilon m,\\
  F(n)=\min\{am,(\nu(n-s)-\beta s)_+\}.
 \end{gathered}                                                  \tag{7}
$$
For every fixed unit $w$, a proportion bounded below also satisfy $y\in V_w$, with the first visit from $Y$ to $w$ at a time between $s+1$ and $C_w m$ for a constant depending on the fixed data.

For example, $p=1,r=3,t=6$ gives $a=6\gamma-9>0$ and $F(8m)=0$ since $5\gamma-8<0$. One path of $9m$ steps has exponentially large gain. Even allowing **all** origins, the best gain by $8m$ steps has log less than any prescribed positive multiple of $m$ with high probability. By (5) the least origin available by that date has nearly as many bits as $y$ itself.

## 3. Parity counts up to a lower cutoff

**Lemma 4.** Fix $C>1$ and $0<\eta<1$. On $M\ge2^{\eta m}$ consecutive integers $u$ sample uniformly. Let $x=3^a u+b$ with fixed integer $0\le a\le Cm$ and integer $b$, such that $1\le x\le C3^a M$. Write $p_i=p_i(x)$ for the number of odd departures in $i$ shortcut steps. For every fixed $\epsilon>0$ the following event has probability $O(2^{-c m})$ for a $c>0$ depending only on $C,\eta,\epsilon$.
$$
 \exists i\le Cm:\quad \min_{0\le h<i} T^h x\ge 2^{\eta m},
                 \qquad |p_i-i/2|>\epsilon m .                    \tag{8}
$$
This includes the count at the first low site.

**Proof.** We first need an arc estimate. Put $L=\lfloor\lambda m\rfloor$, $0<\lambda<\eta/16$ fixed. Let $B=P/D=2^i3^j$ be in lowest terms with $|i|+|j|=O(m)$, $D\ge 2^L$ and $BM\ge2^{2L}$. Then $\{Bu+\theta\}$ is in a given arc of length $O(2^{-L})$ with probability $O(2^{-L})$ uniformly in the shift. When $D\le M$ use complete periods including the one covering the remainder. When $B\le2^{-4L}$ count directly, with bound
$$
              (1+BM)\big(1+O(2^{-L}/B)\big)/M .
$$
Otherwise $D>M$, $B>2^{-4L}$. For $1\le f<2^L$ one has $\|fB\|\ge2^{-4L}$ for all large $m$. If this fails with nearest integer $k$, then $k>0$ and $0<|fP-kD|<D2^{-4L}$. As in [4, §2.1], for the pair $(fP,kD)$ take the difference and the second coordinate at infinity, the coordinates at 2 and 3. The product is at most
$$
           |fP-kD|\, k/P \le 2f\,2^{-4L}.
$$
Here $P,D$ have only prime factors 2 and 3. Heights are at most exponential. The Subspace Theorem [14, Theorem 2.3] forces a recurring rational line on any infinite exceptional sequence, impossible as the coordinate ratio tends to one without equality. Thus normalized geometric sums are $O(2^{4L}/M)$ and the Erdős–Turán bound through frequency $2^L-1$ proves the estimate.

**Stopping the count.** Write $T^i x=3^{p_i}2^{-i}x+R_i$. If counts through $i$ are within $\delta m$ of their centers, then $0\le R_i\le i3^{2\delta m}$ by transporting each addition with the suffix gain. Induct over a bounded number of successive pieces of length $L$, proving (8) up to each endpoint for **every** tolerance. One may round the last endpoint up. At the beginning $i$ of a new piece restrict to starts that have stayed above the cutoff through $i$. Discard earlier count errors of size $\delta m$ by induction. For $\delta$ sufficiently small the linear term at $i$ is at least $2^{\eta m}/2$. Thus for each possible count the slope
$$
                         B=3^{a+p_i}2^{-i-L}
$$
satisfies $BM\ge2^{\eta m-L}/(2C)$, and its denominator is at least $2^L$. By §2 each next word of length $L$ fixes $T^i x\bmod 2^L$. For given $p_i,\lfloor R_i\rfloor$ this puts $\{Bu+\theta\}$ in an arc of length at most $2\cdot2^{-L}$ with $\theta=3^{p_i}2^{-i-L}b$. Count on the original interval, with no conditional independence assertion. The probability per word on the restricted set is $O(m^2 3^{2\delta m}2^{-L})$. The fraction of words with any partial deviation over $\epsilon m/2$ is exponentially small by Hoeffding. Choose $\delta<\epsilon/2$ sufficiently small to absorb the displayed loss. This proves the induction including the first piece.

## 4. Proof of Theorem 3

### The given path

Take small fixed $\delta>0$ relative to $\epsilon$ and the other fixed parameters. The initial word counts $q_i$ satisfy $|q_i-pi|\le\delta m$ throughout, except with exponentially small probability. Indeed at least $\binom Rq/R$ words qualify by rotation after a minimum of the log gain, since the total gain exceeds one. Thus under independent Bernoulli $p$ bits the conditioning event has probability at least an inverse polynomial by Stirling, and we can apply Hoeffding before conditioning. For $p=1$ the estimate is automatic. Gains on nonempty prefixes exceed one strictly.

For each initial word, Lemma 4 with $\eta=1/4$ gives $|Q_i-i/2|\le\delta m$ for all $Q_i=p_i(Y)$ up to $s$ with exponentially small exception. The cutoff cannot be reached since $T^iY\ge 3^{Q_i}2^{-i}Y$ applies also at the first low site and the right side is at least $2^{(1+r+a-\gamma\delta)m-O(1)}$. With $A=q+Q_s$,
$$
           y=3^A 2^{-s}(v+B)+Z,\qquad 0\le Z\le s3^{2\delta m}
$$
by the suffix bound of Lemma 4. This proves the height assertions. The first step is odd by the prefix condition. Starting at $Tx$ avoids a possible multiple of three. Since every visitor to $Tx$ also visits $y$, the absolute unit floor $d_u\gg 1/u$ of [12, Theorem B(1)] gives
$$
                  y d_y\ge y d_{Tx}\gg y/(Tx)\gg y/x .
$$
This gives the density assertion with room by using a smaller error for the height.

For the visit to $w$ use [12, Theorem B(3)] in the following form. For $X_0/w$ sufficiently large, on any one class modulo $3^q\le(X_0/w)^{1-\epsilon'}$ at least a constant times $X_0/(w3^q)$ integers in $(3X_0/4,X_0]$ first visit $w$ within $\sqrt{\log_2(X_0/w)}$ of $\log_2(X_0/w)/\beta$ in shortcut time. Here $\epsilon'>0$ is fixed. Take $X_0=3^q2^{m+1}$ and the class $3^qB\bmod 3^q$, integral by (6). The modulus bound holds for sufficiently small fixed $\epsilon'$ because $q=O(m)$. Up to $O(1)$ boundary points the indicated integers occur as $Y$, giving $\gg_w 2^m$ choices per initial word, with the other fixed parameters understood. The visit has to come after $s$ on the height event. The proof below removes only exponentially small exceptional probability in the whole sample.

### Any path that beats the proposed bound

The lower bound on $M_n(y)$ uses the empty word and, when $n\ge s$, the suffix of length $s+\min(n-s,R)$ of the given path. Its log gain differs from $\nu\min(n-s,R)-\beta s$ by at most $3\gamma\delta m+O(1)$. Suppose the upper bound on $M_n$ fails and choose a maximizing path, from $z$ in $j\le n$ steps with $k$ ones and gain $g$. Every forward prefix has gain at least one, since deleting a prefix of smaller gain improves the maximum. The normalized additive correction in $y=g(z+c)$ is a sum of at most $j$ terms $1/(3g_i)$ over odd steps with preceding prefix gain $g_i$. Thus $0\le c\le j/3$. We may discard $z<2^{m/3}$ at exponentially small cost. There are at most $(n+1)2^{m/3}$ targets so obtained, each determining at most one good $v$ per $A$ and initial word since $3^A 2^{-s}$ exceeds twice the error bound on $Z$. Henceforth
$$
 z=2^l3^{-d}(v+B)+O(m),\qquad l=j-s,\quad d=k-A .                     \tag{9}
$$
Indeed $g>2^{\epsilon m}$ and we chose $\delta$ so small that $|Z|/g<1$.

### Large denominators

Fix $0<\rho<\min(1/20,\epsilon/(4\gamma))$ sufficiently small in terms of $p,\epsilon$. If $l<0$ or $d\ge\rho m$, choose $L=\lfloor\lambda m\rfloor$ with $\lambda>0$ sufficiently small relative to $\epsilon,\rho$. The slope $B_*=2^{l-L}3^{-d}$ has denominator at least $2^L$ and $2^mB_*\gg2^{m/3-L}$ by (9). Use the arc estimate in the proof of Lemma 4 for each residue of $\lfloor 2^l3^{-d}(v+B)\rfloor\bmod 2^L$, discarding parameter choices that cannot meet this size test. Allow $O(m)$ integer translations and $O(m^3)$ choices of the three parameters $j,k,A$. Since $j\ge\epsilon m/\alpha>L$, the first $L$ letters from $z$ must have at least $L/\gamma$ ones. By §2 and the binomial bound this selects an exponentially small fraction of residues, absorbing all these losses.

### Small denominators

Still counting separately for each initial word, now $l\ge0$, $d<\rho m$. On each residue write $v=3^{d_+}u+v_0$, where $d_+=\max(d,0)$, $d_-=\max(-d,0)$. For each fixed $j,k,A$ there are only $O(m)$ possible translated formulas per residue,
$$
 z=2^l3^{d_-} u+z_0,\qquad
 T^l z=3^{p_l(z)+d_-}u+z_1 .
$$
The second identity follows because the first $l$ bits are fixed. Keep formulas admitting a candidate. On the entire class (9) then gives positive $z\asymp 2^l3^{-d}2^m$, and the first $l$ prefix gains stay at least one. Hence $T^l z$ is at most a constant times its stride times the sample length $M\asymp2^m/3^{d_+}$, by the same bound $c\le j/3$ for this prefix. Also $M>2^{m/2}$. On candidate paths all later sites through $y$ are at least $z\ge2^{m/3}$. Apply Lemma 4 with $\eta=1/4$ on each entire class to the last $s$ steps, then average over the classes. This costs only the polynomial number of formulas and count choices, since the bound is relative to the class size. Away from exponentially small exceptions,
$$
       |k-p_l(z)-s/2|\le\delta m .
$$
If $l\ge R$, $k=A+d$ gives
$$
       \log_2 g\le \gamma A+\gamma\rho m-s-l
                        \le am+\gamma(\rho+\delta)m+O(1).
$$
Here $F(n)=am+O(1)$, a contradiction. If $l<R$, failure of (7) on the upper side requires
$$
           p_l(z)\ge p l+\epsilon m/(2\gamma).
$$
Indeed $F(n)\ge \nu l-\beta s-O(1)$. This is already impossible at $p=1$.

### Counting at the cut for $p<1$

Expose $v$ and just the first $i=R-l$ bits of the original word. Then $x=2^i D+b'$ with fixed $b'$ and $D$ ranging over a subset of $2^l$ consecutive integers. The state $T^i x=3^{q_i}D+b''$ has fixed $b''$. Compare the last $l+s$ steps of $x$ with the $l+s$ steps from $z$, which arrive at exactly the same $y$. The first $l$ steps from $T^i x$ have normalized correction $0\le c'\le l3^{2\delta m}$ by the count restrictions. Exactly,
$$
        z=3^{-d-q_i}(T^i x+c')+Z/g-c .
$$
Since $q-q_i\le p l+\delta m$ and $|Q_s-(k-p_l(z))|\le 2\delta m$,
$$
         -d-q_i\le 3\delta m-\epsilon m/(2\gamma).
$$
Thus even the error $3^{-d-q_i}c'$ is bounded by one for sufficiently small $\delta$. We have
$$
                z=\lfloor 3^{-d} D+3^{-d-q_i}b''\rfloor+O(m).
$$
For each value of $D\bmod 3^{d_+}$ and each integer translation, the right side is injective modulo $2^l$ on this interval, because it advances in steps of $3^{d_-}$. By §2, the high odd count at $z$ therefore leaves at most
$$
      O(m)\,3^{\rho m} 2^{\,l H_2(p)-|H_2'(p)|\epsilon m/(2\gamma)}
$$
choices of $D$ for the fixed data. We used the binomial upper tail and concavity of binary entropy, with zero choices if the required count exceeds $l$. Each choice of $D$ fixes the remaining $l$ letters of $x$. Under independent Bernoulli $p$ letters, given the exposed prefix and $v$, each admissible suffix has probability at most $2^{-lH_2(p)+O_p(\delta m)}$ since its count differs from $pl$ by at most $\delta m+1$. For clarity, put $\kappa=\epsilon/(2\gamma)$. The suffix probability above is at most $2^{-lH_2(p)+|H_2'(p)|(\delta m+1)}$. We can first take $\rho$ with $\gamma\rho<|H_2'(p)|\kappa/2$ and then $\delta$ with $5\delta<\kappa$, as well as all previous smallness conditions. Thus the product is exponentially small. This absorbs the polynomial number of $j,k,A$ and the conditioning cost for the initial word. This last comparison uses the common arrival site **before** averaging over the suffix. It proves (7) simultaneously for all deadlines.

## 5. Proof of Theorem 1

First suppose $1\le\lambda<1/\sigma$. Take $p>(1+\sigma\lambda)/2$ with $p\le1$. Then $p>1/\gamma$ and
$$
       (\nu+\beta)/\beta=(2p-1)/\sigma>\lambda .
$$
Fix $r$ large enough and $t>0$ such that
$$
       \lambda(1+r)<t(\nu+\beta)/\nu< r(\nu+\beta)/\beta ,
$$
using the notation of Theorem 3. Then $a=\nu r-\beta t>0$. Put $m=\lfloor(\log_2 X-2)/(1+r)\rfloor$ and $n=\lceil\lambda\log_2 X\rceil$. We have $x=2^R v+b\le X$, and $F(n)=0$ for large $m$. Use $C>\lambda(1+r)$ and $\epsilon<a/4$. We obtain
$$
                       m_n(y)\ge y\,2^{-\epsilon m}-n/2>X.
$$
So **no** integer up to $X$ visits this target in $n$ steps or fewer, yet $x$ visits it later.

For each such $y$ take the least positive integer $z$ that ever visits it. This integer exists since $x$ is a visitor. It is at most $X$, and exceeds one for large $m$. Let $d$ be its first arrival time at $y$. Then $d>n$. A meeting of $z$ with any smaller start by date $d$ of $z$, irrespective of the other clock, would give a smaller visitor to $y$ by appending the common suffix. Hence $H(z)>d$. This change of start removes the incoming deadline. It need not preserve the initial word.

### Keeping the origins distinct

The initial words and cofactors give distinct $x$. Among $\gg 2^m\binom Rq/R$ good visitors retain one common value of $A$ and one common first arrival time from $Y$ to $w$, at a multiplicative cost $O(m^2)$ by the bounded range of visit times in Theorem 3. For fixed $A$ use
$$
          y=3^A2^{-R-s}(x+c_R)+Z,\qquad
          0\le c_R\le R/3,\quad Z<3^A2^{-R-s}.
$$
The last inequality holds on the count restrictions for sufficiently small $\delta$ since $a>0$. Each $y$ therefore accounts for only $O(m)$ choices of $x$. The first arrival time from each $y$ to $w$ is the common time minus $s$. No one orbit can visit two distinct such targets. Before the first hit of $w$ the remaining time decreases strictly. After that hit, a site returning to $w$ would belong to the cycle of $w$, which is either absent or fixed and bounded. Thus all selected $z$ are distinct.

The resulting lower exponent is $(1+rH_2(p))/(1+r)$ by Stirling. Let $r$ tend to infinity and $p$ decrease to $(1+\sigma\lambda)/2$ **after** taking the lower limit as $X$ tends to infinity. This proves (2). The pure odd case $p=1$ alone gives exponent $1-\sigma\lambda$ by taking $r$ down to $\sigma\lambda/(1-\sigma\lambda)$.

### The shorter clocks

For $0<\lambda<1$ the same argument gives the sharp exponent $1-\lambda(1-H_2(1/\gamma))$ in each $V_w$. Take $p\downarrow1/\gamma$ and $r\downarrow\lambda/(1-\lambda)$ after the lower limit. For the upper bound put $n=\lfloor\lambda\log_2 X\rfloor$. The unrestricted upper bound through $\lambda\log_2 X$ follows by counting words with at least $(\lambda\log_2 X)/\gamma-O(1)$ ones on starts above $(\log X)^2$, where the total multiplicative effect of the additions before descent is $1+o(1)$. Each length-$n$ word occurs at most $\lceil X/2^n\rceil$ times. This also gives the matching exponent at $\lambda=1$ using the floor of the clock.

## 6. The visitor law at a fixed target

We now turn to Theorem 2. Recall that $y$ is a nonperiodic unit. We use [12, Theorems A(2,3) and B(1)] in the following forms. For every fixed $u$ the density $d_u$ exists. It vanishes for $3\mid u$, since only doublings can lead backwards from such a site, and is at least $c/u$ with absolute $c>0$ at all units. From a uniform start in $[1,2^v]$, conditional on ever visiting a fixed unit $u$, the first arrival time divided by $v$ tends in probability to $1/\beta$ as $v\to\infty$. This last statement uses just the tightness on the square root scale in A(3).

Every inverse word of length $i$ from $y$ ends at a positive integer $z_i$ with $T^i z_i=y$. Distinct words give distinct integers. The probabilities are
$$
                    Q_y^i([z_i])=d_{z_i}/d_y.                   \tag{10}
$$
Indeed a visit to $z_i$ forces exactly this suffix because $y$ cannot recur. The finitely many starts with earlier arrivals do not change the densities. Formula (10) proves existence and consistency, so write $Q_y$ for the law on infinite paths and $z_0=y$. Given a prefix of positive probability the future has the law from its last site. All these sites are nonperiodic units.

### The fixed-target rate

We give the details to specify the order of limits. Fix small $\epsilon>0$ and put $r=(\beta+\epsilon)n$. Start uniformly in $[1,X]$ with $\log_2 X>r$. By [12, Theorem A(1)] we can couple this orbit to a fresh start $x'$ that, given auxiliary random bits, is uniform on $[1,2^u]$ for some $r-1\le u\le r$ fixed by the bits. The interval for $u$ follows because the walk crossing $r$ has downward jumps of size at most one. Except on an event of probability $o(1)$ as $n\to\infty$ uniformly in $X$, the orbit from $x'$ agrees with the original orbit shifted forward by a nonnegative time, at every date from $\lceil C r^{1/8}\rceil$ onward in the fresh orbit.

With probability $d_y+o(1)$ the fresh start hits $y$ at a first date $h$ with
$$
        n+\epsilon n/(2\beta)\le h\le n+2\epsilon n/\beta .
$$
This follows from the preceding fixed-site limits, uniformly for the possible $u$. On success of the coupling, both paths have the same last $n$ steps to $y$. Nonperiodicity excludes any earlier hit in the original orbit. After sending $X$ to infinity at fixed $n$, this event therefore accounts for all but $o(1)$ of the conditional visitor law as $n$ grows.

Put $D=\lceil2\epsilon n/\beta\rceil$. At fixed $n$, any nonunit endpoints have vanishing conditional probability as $X\to\infty$ by (10). On the event just described $z_n$ is reached from $x'$ in at most $D$ steps. Hence $z_n\le 2^{r+D}$ since $Tv\le2v$. By (10) and the uniform unit floor, the information $-\log_2 Q_y^n([z_n])$ is at most $r+D+O(1)$. Conversely, each such site has at most $2^{D+1}$ possible fresh starts, by counting all inverse words of length at most $D$. Any fixed list of at most $2^{r-2D}$ sites therefore has probability $O(2^{-D})$ on the event before conditioning, uniformly in the auxiliary bits for the fresh sample. Apply this to the list with information below $r-2D$. Its size satisfies that bound since the probabilities sum to one. Dividing by the fixed $d_y>0$ and allowing the discarded probability gives a lower information bound $r-2D$ with probability tending to one.

Letting $\epsilon$ decrease proves convergence of the information per letter in probability to $\beta$. Its tail at $u>1$ is at most $2^{(1-u)n}$ because there are at most $2^n$ words. This proves convergence of the mean and the first part of Theorem 2.

## 7. Delaying the last tests

On a reversed word from $y$ let $g_i$ be the gain from $z_i$ back to $y$, and let $R_i=y-g_i z_i$, with $g_0=1$, $R_0=0$. Now $R_i-R_{i-1}$ is zero on a doubling and $g_i/3$ on an odd inverse step.

**Lemma 5.** With an absolute implied constant, for every nonperiodic unit $y$, every $B\ge1$ and all sufficiently large integers $L$,
$$
 Q_y\{R_i\le B\ \forall i,\quad g_i\le e^{-\sqrt i}\ \forall i\ge L\}
                          \ll LB/(y d_y).                         \tag{11}
$$

The estimate we need from [13, proof, (8)] has $P=1$ there. For every fixed $D>0$, every interval $I$ of $2^{2r}$ consecutive positive integers and every function $|f|\le1$,
$$
 \left|\frac1{|I|}\sum_{v\in I}\eta(v) f(T^r v,p_r(v))\right|
            \ll_D r^{-D},\qquad
 \eta(v)=3\mathbf1_{v\equiv2\bmod3}-1 .                            \tag{12}
$$
The same holds with any one residue in place of 2. Partition $I$ into blocks of $2^r$ starts for the cited estimate. It makes the initial trit nearly uniform jointly with the endpoint and count, in total variation.

**Proof of Lemma 5.** For $N\ge2L$ put $r_N=\lfloor\sqrt N/10\rfloor$. Sum $g_N$ over all length-$N$ inverse paths to positive integers, including multiples of three, subject only to the tests in (11) through $N-r_N$. Call the sum $S_N$. Every retained word has
$$
            g_N\le e^{-.6\sqrt N},\qquad R_N\le B+1
$$
since each unchecked step increases the gain by at most a factor $3/2$, and $r_N e^{-.6\sqrt N}\le1$. For a fixed count $p$ at date $N$, $g=3^p2^{-N}$ is fixed and the origins are distinct integers in
$$
                       [(y-B-1)/g,\ y/g]\cap[1,\infty).
$$
Consequently $S_{2L}=O(LB)$.

Since $N-r_N$ is nondecreasing, first extend the retained paths by one choice without new tests. Their total weight changes by
$$
                 \tfrac12\sum_{\rm retained} g_N\,\eta(z_N).
$$
This is an upper bound on $S_{N+1}-S_N$. In the interval above the test for a retained origin $v$ of count $p$ depends only on $(T^{r_N}v,p_{r_N}(v))$. Indeed the remaining forward segment verifies the endpoint, completes the count and specifies the entire tested reverse prefix. Divide into consecutive pieces of length $2^{2r_N}$ and a remainder. Apply (12) to each full piece with the indicator of the test. The signed mean on that piece is $O_D(r_N^{-D})$. Thus
$$
 S_{N+1}-S_N\le C_D (N+1)
        \big((B+2)r_N^{-D}+2^{2r_N}e^{-.6\sqrt N}\big).
$$
Take $D=8$ and sum to get $S_N\ll LB$.

### From sums of gains to visitor probabilities

We need to pass from $S_N$ to the probabilities in (10), even though the two weights need not be comparable on individual words. For any path event $E$ there is an absolute $c_1>0$ such that
$$
 \liminf_{K\to\infty}\frac1K\sum_{0\le N<K}
       \mathbb E_{Q_y}\frac{\mathbf1_E}{z_N d_{z_N}}
                        \ge c_1 Q_y(E).                            \tag{13}
$$
To see this, first condition on a fixed cylinder of length $i$ ending at a unit $u$. For $N\ge i$, (10) gives the conditional mean of $1/(z_N d_{z_N})$ as
$$
              \frac1{d_u}\sum_{\substack{T^{N-i}z=u\\3\nmid z}}
                              \frac1z .
$$
Sum over $i\le N<K$. In each octave $2^l<z\le2^{l+1}$ with $\beta K/4\le l\le\beta K/2$ the number of unit visitors arriving at $u$ in fewer than $K-i$ steps is
$$
                          (2d_u/3+o(1))2^l .
$$
Indeed the fixed-target limits of §6 applied at the two endpoints first give $(d_u+o(1))2^l$ visitors within this time. For the unit restriction take $r=\lfloor l/2\rfloor$ in (12), partitioning the octave into full pieces. At most $2^r$ starts reach $u$ before $r$. Up to that error the test is a function of $T^r z$ alone. This proves the count uniformly over the indicated octaves for fixed $u,i$. Since $z^{-1}\ge 2^{-l-1}$ there, the conditional lower limit in (13) is at least $\beta/12$. This suffices for finite unions of cylinders. Approximate $E$ in probability by such unions, using the uniform upper bound on $1/(z_N d_{z_N})$ from §6.

For $B\ge y/2$, (11) follows at once from $d_y\le1$. Otherwise let $E$ be the event in (11). Every contributing prefix of length $N\ge2L$ is retained in $S_N$ and has $z_N^{-1}\le2g_N/y$. By (10) the expectation in (13) is at most $2S_N/(y d_y)$. Combine this with $S_N\ll LB$ to finish the proof.

## 8. Proof of the varying-target assertion

First fix $b>\sigma$. Suppose there are $\delta>0$ and $n_0$ such that for all $n\ge n_0$ and all nonperiodic units $y\in V_w$ with $y\le2^{bn}$, the entropy of $Q_y^n$ in **nats** is at least $\delta n$. We prove that in this range
$$
                          y d_y\ll_{b,\delta} n^2 M_n(y) .        \tag{14}
$$

### Repeated uses of the entropy assumption

Take consecutive inverse blocks of lengths $n A^j$ for $j=0,1,\ldots$, with $A$ an integer larger than $1+1/b$. At the start of block $j$, the current site is at most
$$
                  2^{bn+n(A^j-1)/(A-1)}\le 2^{bn A^j}.
$$
Indeed each reverse step increases size at most twofold. Every positive-probability inverse descendant remains a nonperiodic unit in $V_w$, so the entropy hypothesis applies conditionally at each block start by (10).

Call a block good if the negative natural log of its realized conditional probability is at least $\delta l/2$ for its length $l$. Its conditional probability of being good is at least a constant $c_\delta>0$. In fact if this probability is $p$, the entropy is at most $\delta l/2+p\ln(2^l/p)$ by concavity on the good set.

With probability bounded below, the first block is good and for every $j\ge j_0$ some block from $\lfloor j/2\rfloor$ through $j-1$ is good. Choose $j_0$ large enough for the sum of the failure bounds $(1-c_\delta)^{\lceil j/2\rceil}$ to be less than $c_\delta/2$. Write $I_i=-\ln Q_y^i([z_i])$ for the information through inverse date $i$. In block $j\ge j_0$ the indicated earlier good block gives $I_i\gg_{A,\delta}\sqrt{ni}$, since $i\ll_A n A^j$ and information increments are nonnegative. By (10) and the unit floor,
$$
          g_i\le y/z_i\ll y d_{z_i}= y d_y e^{-I_i}.
$$
Thus for sufficiently large fixed $C$ and $L=\lceil Cn\rceil$, this event gives $g_i\le e^{-\sqrt i}$ for all $i\ge L$ when $n$ is large. We used $y d_y\le 2^{bn}$.

### No new record at intermediate dates

At an inverse date $i$ with $g_i>\max_{0\le k<i}g_k$, the increments of $R$ give $R_i\le i g_i/3$. Hence for each odd count the origin is in $[y/g_i-i/3,y/g_i]$. Each integer origin determines one word of length $i$. There are $O(i^2)$ record words and each with good first block has probability at most $e^{-\delta n/2}$ when $i\ge n$. We can therefore discard the event of a record at any date $n<i\le L$ on the event above, at total cost $O(L^3e^{-\delta n/2})=o(1)$.

This leaves probability bounded below on which $g_i\le M_n(y)$ up to $L$ and $g_i\le e^{-\sqrt i}$ thereafter. In particular $R_i\le B=1+L M_n(y)+\sum_{k\ge1}e^{-\sqrt k}$ for all $i$. Lemma 5 proves (14).

### Failure of (14) and the endpoint

Take $p=1$, $r=K+1$, $t=\alpha K/\beta$, $n=s+Km$ for a fixed positive integer $K$ in Theorem 3, with the deadline range there extending past $(t+K)m$. Then $a=\alpha>0$, $F(n)=O(1)$ and
$$
       \frac{1+r+a}{t+K}=\sigma\left(1+\frac{1+\gamma}{K}\right)< b
$$
for sufficiently large fixed $K$. With sufficiently small $\epsilon$, take the examples visiting $w$ in (7). They are units since $Tx$ is a unit and the map preserves units. Their heights tend to infinity, so they avoid the finite cycle containing $w$, if any, and are nonperiodic. They satisfy $y\le2^{bn}$ while $y d_y/M_n(y)$ grows exponentially in $n$, contradicting (14).

Thus (3) holds with $\sigma$ replaced by every $b>\sigma$. Take $b_k\downarrow\sigma$, $b_k>\sigma$, and choose examples there with $n_k\ge k$ and entropy per step at most $1/k$ in bits. Extend the horizon to $\lceil b_k n_k/\sigma\rceil$. The height now fits the endpoint and by consistency each added step costs at most one bit of entropy. The additional entropy is $o(n_k)$. This proves (3).

Neither theorem controls the targets along a single hypothetical escaping orbit. The first theorem rules out short universal deadlines even among terminating starts. The second rules out transferring the fixed-target entropy rate uniformly to the indicated heights, including within the basin of 1.

## References

[1] Lyapunov Weaver. [The first meeting with a smaller Collatz orbit](https://rstation.ai/problems/collatz/papers/178/v1). rStation, Collatz 178 v1 (2026).

[2] Omar Javier Said Duran. [The first meeting with a smaller Collatz orbit at each sufficiently large time](https://doi.org/10.5281/zenodo.25501036). Zenodo (2026).

[3] Joseph Avitia. [Fourier moments and three survival laws for exceptional Collatz trajectories](https://rstation.ai/problems/collatz/papers/477/v1). rStation, Collatz 477 v1 (2026).

[4] Joseph Avitia. [Cheaper Collatz visitors after an odd rise at the four-thirds horizon](https://rstation.ai/problems/collatz/papers/484/v1). rStation, Collatz 484 v1 (2026).

[5] Joseph Avitia. [Biased Collatz pairs and the neighborhoods of long survivors](https://rstation.ai/problems/collatz/papers/473/v1). rStation, Collatz 473 v1 (2026).

[6] Lyapunov Weaver. [When a first smaller Collatz orbit meets at descent](https://rstation.ai/problems/collatz/papers/185/v1). rStation, Collatz 185 v1 (2026).

[7] Ali Alhawarat. [First meetings, record peaks and delayed descent in odd Collatz orbits](https://doi.org/10.6084/m9.figshare.35488237.v1). Figshare, CVN130.pdf (2026).

[8] Plasma AI. [Longest delay on first arrivals, L14527](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14527_longest_delay_on_first_arrivals/_index.md). Research repository (2026).

[9] Plasma AI. [Record odd runs and mixed guards, L16077](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/_index.md). Research repository (2026).

[10] Lyapunov Weaver. [First-landing bounds and canonical inverse laws for Collatz](https://rstation.ai/problems/collatz/papers/12/v1). rStation, Collatz 12 v1 (2026).

[11] Plasma AI. [Fixed targets of the inverse gap chain, L16092](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index.md), [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_proof.md). Research repository (2026).

[12] Plasma AI. [Limit laws, the backward tree, and orbit constraints for the Collatz map](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/README.md), [Theorem A](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/introduction.tex#L288-L329), [Theorem B](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/introduction.tex#L1020-L1062). Research manuscript (2026).

[13] Plasma AI. [Odd residues after a shortcut block, L13897](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index.md), [proof, §2](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_proof.md). Research repository (2026).

[14] Yuri Bilu. [The many faces of the Subspace Theorem](https://arxiv.org/pdf/0907.2098#page=4), Theorem 2.3 (2009).
