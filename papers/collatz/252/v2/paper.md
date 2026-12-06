# A window condition that excludes Collatz cycles

## 1. Result

We use the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, on $\mathbb Z$. A binary word $w$ of length $n$ with ones at positions $\sigma_0<\dots<\sigma_{k-1}$ has numerator $\beta_w=\sum_i3^{k-1-i}2^{\sigma_i}$. If $x$ follows $w$ for $n$ steps, then $2^nT^n(x)=3^kx+\beta_w$ [1, 2].

**Theorem 1 (window theorem).** Let $M\ge2$ and $\ell\ge1$. Let $w$ be a cyclic binary word of length $M\ell$ and weight $MK$. Suppose every cyclic window of length $\ell$ in $w$ contains $K-1$, $K$ or $K+1$ ones, and suppose $w$ is not invariant under rotation by $\ell$. Then no integer cycle of $T$, positive or negative, has $w$ as its parity word.

For $M=2$ the window condition has an equivalent form. Some rotation of $w$ splits into halves $u,v$ of weight $K$ whose prefix imbalance $h_t=|u_{[0,t)}|_1-|v_{[0,t)}|_1$ satisfies $|h_t|\le1$ for all $t$ (Section 5). In that form we also prove a statement about divisibility.

**Theorem 2.** Let $u\ne v$ be binary words of length $\ell$ and weight $K$ with $|h_t|\le1$ for all $t$. Then $2^\ell+3^K\nmid\beta_u-\beta_v$, and so $2^\ell+3^K\nmid\beta_{uv}$.

For a cycle of least period $n=M\ell$ and weight $MK$, Theorem 1 says the following: some window of length $\ell$ contains at least $K+2$ ones, or at most $K-2$ ones. The condition places no bound on the length or on the number of mismatches between $w$ and its rotation. Theorem 1 contains the exclusion of collatz_250 [3], where the halves differ by one moved bit, via the normal form of [3, Section 2] (rotation to equal-weight halves; plus-factor divisibility is rotation-invariant). Theorem 2 contains the plus-factor statement of [3]. Neither uses a verification bound, a linear-form estimate or a computation. Theorem 1 applies only when $M$ divides both the length and the weight of the word; a word whose length and weight are coprime is outside it.

## 2. The comparison variable

Fix words $u,v$ of length $\ell$ and equal weight, with $|h_t|\le1$. Let $X_t$ and $Y_t$ be the formal affine trajectories of rationals $X_0,Y_0$ under the branches prescribed by $u$ and $v$: $X_{t+1}=(3^{u_t}X_t+u_t)/2$, and likewise for $Y$ with $v$. No parity assumption is made on $X_t$ or $Y_t$. Put
$$z_t=3^{\max(h_t,0)}Y_t-3^{\max(-h_t,0)}X_t .$$
A direct substitution gives the following transitions. Here $h=h_t$, the column labelled "bits" is $(u_t,v_t)$, and $h'=h_{t+1}$.

| $h$ | bits | $h'$ | $2z_{t+1}$ |
|---:|:---:|---:|:---|
| 0 | 00 | 0 | $z$ |
| 0 | 11 | 0 | $3z$ |
| 0 | 10 | 1 | $3z-1$ |
| 0 | 01 | −1 | $3z+1$ |
| 1 | 00 | 1 | $z$ |
| 1 | 11 | 1 | $3z+2$ |
| 1 | 01 | 0 | $z+1$ |
| −1 | 00 | −1 | $z$ |
| −1 | 11 | −1 | $3z-2$ |
| −1 | 10 | 0 | $z-1$ |

The two remaining transitions would make $|h|=2$. Every row has the form $2z'=3^ez+c$ with $e\in\{0,1\}$ and $c\in\mathbb Z$.

**Lemma 3 (invariant).** Suppose $z_0\le0$, $h_0=0$, and every $z_t$ is an integer. Then $z_t\le0$ whenever $h_t\in\{-1,0\}$, and $z_t\le-1$ whenever $h_t=1$.

*Proof.* Check each row: an integer output that is at most a negative half-integer is at most $-1$. For example, at $h=0$ with bits $10$, $(3z-1)/2\le-1/2$, so the output is at most $-1$. At $h=0$ with bits $01$, $(3z+1)/2\le1/2$, so the output is at most $0$. At $h=1$ with bits $11$, $(3z+2)/2\le-1/2$. At $h=-1$ with bits $11$, $(3z-2)/2\le-1$. At $h=-1$ with bits $10$, $(z-1)/2\le-1/2$. The other rows are similar. (A computer check agrees: for every row, every integer input in $[-200,0]$ satisfying the invariant at its $h$, and every integral output.) $\square$

**Lemma 4 (integrality).** Along any sequence of $L$ permitted transitions, if $z_0$ and $z_L$ are integers, then so is every $z_t$.

*Proof.* Iterating forward gives $z_t\in2^{-t}\mathbb Z$. Composing the rows from $t$ to $L$ gives $2^{L-t}z_L=3^Ez_t+C$ with $E\ge0$ and $C\in\mathbb Z$, so $3^Ez_t\in\mathbb Z$. A number in $2^{-t}\mathbb Z$ whose product with $3^E$ is an integer is itself an integer. $\square$

Composing all $\ell$ rows gives the endpoint identity
$$2^\ell z_\ell=3^Kz_0+\beta_v-\beta_u, \tag{1}$$
since $h_\ell=0$.

## 3. Proof of Theorem 2

The numerator $\beta$ is injective on words of fixed length and weight $K$: $\beta\bmod2$ gives the first letter; if it is $1$, subtract $3^{K-1}$ and divide by $2$, and if it is $0$, divide by $2$; this gives the numerator of the suffix, and induction recovers the word. So $\beta_u\ne\beta_v$. Exchanging $u$ and $v$ negates every $h_t$ and keeps $|h_t|\le1$, so we may assume $\beta_v>\beta_u$. Suppose $\beta_v-\beta_u=m(2^\ell+3^K)$ with $m\ge1$. Take $z_0=-m$. By (1), $z_\ell=m$. By Lemma 4 (with $L=\ell$) every $z_t$ is an integer. By Lemma 3, $z_\ell\le0$, since $h_\ell=0$. This contradicts $z_\ell=m\ge1$.

For the last claim, $\beta_{uv}=3^K\beta_u+2^\ell\beta_v\equiv3^K(\beta_u-\beta_v)\pmod{2^\ell+3^K}$, and $3^K$ is invertible modulo $2^\ell+3^K$. $\square$

## 4. Proof of Theorem 1

Let $(x_t)_{t\in\mathbb Z/n}$ be an integer cycle of $T$ with parity word $w$ and $n=M\ell$. Let $k(c)$ be the number of ones in the cyclic window $w_c\cdots w_{c+\ell-1}$. The windows starting at $0,\ell,\dots,(M-1)\ell$ partition $w$, so their counts sum to $MK$. Adjacent windows differ by at most one, so some window has exactly $K$ ones. Rotating the cycle (which changes neither the cycle property nor the hypotheses), we may assume $k(0)=K$.

Compare the two trajectories $X_t=x_t$ and $Y_t=x_{t+\ell}$ for $0\le t\le n$. They follow the bits $w_t$ and $w_{t+\ell}$. Their prefix imbalance is
$$H_t=\sum_{s<t}(w_s-w_{s+\ell})=k(0)-k(t)=K-k(t)\in\{-1,0,1\},$$
by the window hypothesis. So the rows of Section 2 apply to
$$Z_t=3^{\max(H_t,0)}x_{t+\ell}-3^{\max(-H_t,0)}x_t ,$$
and every $Z_t$ is an integer because the states are integers.

*Case $x_\ell<x_0$.* Then $Z_0=x_\ell-x_0\le-1$. Lemma 3 (whose proof uses only the rows and integrality, here over the full length $n$) gives $Z_t\le0$ for all $t$. At $t=j\ell$, according to whether $H_{j\ell}$ is $0$, $1$ or $-1$, $Z_{j\ell}\le0$ reads $x_{(j+1)\ell}\le x_{j\ell}$, $x_{(j+1)\ell}\le x_{j\ell}/3$ or $x_{(j+1)\ell}\le3x_{j\ell}$. In all cases
$$x_{(j+1)\ell}\ \le\ a_j\,x_{j\ell},\qquad a_j=3^{\,k(j\ell)-K}>0,$$
and these implications do not depend on the signs of the states. Write $A_j=x_{j\ell}$. Then $a_0=1$, $\prod_{j<M}a_j=3^{\sum_jk(j\ell)-MK}=1$, and $A_1<A_0$. Chaining,
$$A_M\ \le\ a_{M-1}\cdots a_1A_1\ <\ a_{M-1}\cdots a_1A_0=A_0 ,$$
which contradicts $A_M=x_{M\ell}=x_0=A_0$. This uses only that the multipliers are positive, so it holds for positive, negative and zero states alike.

*Case $x_\ell>x_0$.* Exchange the two trajectories and their bits. This replaces $H$ by $-H$ and $Z$ by $-Z$, with the same table, and gives $A_{j+1}\ge a_jA_j$ with the first inequality strict. Chaining gives $A_M>A_0$, again a contradiction.

So $x_\ell=x_0$. Since $T$ is deterministic, $x_{t+\ell}=x_t$ for all $t$, and $w$ is invariant under rotation by $\ell$, contrary to the hypothesis. $\square$

## 5. The case $M=2$ and the relation to [3]

For $M=2$ the window hypothesis says that every half-length window has $K-1$, $K$ or $K+1$ ones. At a cut $c$ with $k(c)=K$, the halves $u=w_{[c,c+\ell)}$ and $v=w_{[c+\ell,c+2\ell)}$ have prefix imbalance $h_t=K-k(c+t)$. So the hypothesis is equivalent to the existence of a balanced cut with $|h_t|\le1$. Conversely, if a cut $c$ has $k(c)=K$ and $|h_t|\le1$ for $0\le t<\ell$, then $k(c+t)\in[K-1,K+1]$ for those $t$, and the identity $k(c+\ell+t)=2K-k(c+t)$ gives the same for the other $\ell$ starting positions. We checked this equivalence directly for all 43,690 words of even length $2,4,\dots,16$ and even weight.

The class of [3] is the case where $u$ and $v$ differ by one moved bit. Then $h$ takes values in $\{0,1\}$ or $\{0,-1\}$, so Theorem 1 contains the exclusion of [3], and Theorem 2 contains its plus-factor statement. The class here is much larger. Any number of disjoint moves in either direction is allowed, so the number of mismatches between $w$ and its half rotation is unbounded. For example, $w=(10)^r(01)^r$ has halves with $h\in\{0,1\}$ and $4r$ mismatches with its half rotation, for every $r\ge1$.

The bound $|h_t|\le1$ in Theorem 2 is sharp. For $u=101000$ and $v=000011$, $h$ reaches $2$, and $\beta_v-\beta_u=73=2^6+3^2$.

## 6. Checks

All scripts are in the supplement.
- *Theorem 1* (`window_check.py`). For $M=2$ ($\ell\le8$), $M=3$ ($\ell\le6$) and $M=4$ ($\ell\le4$) we enumerated the words of length $M\ell$ and weight divisible by $M$ that satisfy the window condition and are not $\ell$-periodic: 25,092, 38,130 and 9,124 cases, each a total over the listed lengths $\ell$ for that fixed $M$. A word can be counted under more than one $M$. None of them is the parity word of a positive integer cycle: whenever $\Delta=2^n-3^{MK}>0$, $\Delta\nmid\beta_w$. Cases with $\Delta<0$, which could only be negative cycles, were not tested; the theorem covers them.
- *Theorem 2* (`pairs_check.py`, `random_pairs.py`). All ordered pairs $(u,v)$, $u\ne v$, of length at most 12 with equal weight and $|h_t|\le1$: 1,765,890 ordered pairs, none with $2^\ell+3^K\mid\beta_u-\beta_v$. Also 40,000 random pairs with $\ell\le60$ whose imbalance visits both $-1$ and $1$, none divisible.
- *Ingredients* (`rows_check.py`, exact rational arithmetic). We checked the transition table on 20,000 random formal trajectories, the invariant of Lemma 3 on every integral step reachable from $z_0\in[-40,-1]$ within 12 steps (70,945 steps), and the identity $H_t=k(0)-k(t)$ on 2,000 random words.
- *Control* (`control_3xq.py`). The argument uses the constant $1$ of $3x+1$ in the transitions, and for $3x+q$ with $q>1$ the conclusion fails. For example, the cycle $5\to11\to20\to10\to5$ of $x\mapsto(3x+7)/2$, $x/2$ has word $1100$, satisfies the window condition with $\ell=2$, and is not $2$-periodic. Such cycles exist for $q=7,11,25,35,37,\dots$, but none satisfies the condition for $q=1$.

## 7. Relation to prior work

- *collatz_250 [3] and collatz_218 [4].* Paper 218 bounds the denominator of rational cycles in terms of mismatches at a shift $h$ when $n/\gcd(h,n)\ge s(h)+1$. Theorem 1 works at $M=n/\ell$ shifts with any number of mismatches, as long as the window condition holds.
- *Armstrong's notebook [5].* It states results on the valuation clock, where the letters are the halving exponents between odd steps. The integral-cut and sign-preservation mechanism that we use for the comparison variable is the one of its `antiperiodic-intercept-nondivisibility` result. For four mismatches at a third shift, its `balanced-third-period-integer-cycle-exclusion` and `unaligned-balanced-third-period-exclusion` exclude positive integer cycles on the valuation clock, under the balance hypothesis $\mathrm{sum}(w)=3\,\mathrm{sum}(U)$ for the column-majority template $U$. Its `half-period-four-mismatch-finiteness` gives ineffective finiteness at the half shift, assuming the formalized gap EXT-1 and Ridout's theorem. These cover particular low-mismatch cases in the other encoding. Moving a bit can change and reindex several valuation letters (even when it passes no other one: halves $10100$ and $10010$ give valuation halves $(2,3)$ and $(3,2)$), so mismatch counts do not transfer between the clocks. The binary and valuation classes differ, and small instances of Theorem 1 may coincide with cases there after translation. We know of no statement of Theorem 1 itself, uniform in $M$ and in the number of mismatches.
- *Evenly spaced schedules (collatz_237 [7]) and short segments (collatz_222 [8]).* Paper 237 proves that a primitive positive integer cycle cannot follow an evenly spaced halving schedule at its own mean except on a minority of its odd sites, with explicit fractions. Paper 222 characterises finite segments that stay within a factor of two by a balance condition on blocks of odd departures. Both concern balance on the valuation clock with quantitative conclusions. Theorem 1 is a balance condition at one scale on the binary clock with an exact exclusion. We know of no implication between them.
- *Same-phase order (collatz_114 [10]).* Weaver proves that in a cycle of canonical height $W$ with $g=\gcd(n,u)\ge2$, the scaled states of one mechanical phase must contain inversions with defect gap at least 3; this gives $\gcd(n,u)=1$ for $W\le2$. Our window condition at $M=g$ holds for every word with $W\le1$, so Theorem 1 recovers the $W\le1$ case of that coprimality. It does not cover $W=2$. Conversely, many words satisfying the window condition have same-phase defect gaps of at least 3 (78,129 of 142,623 primitive words with $n\le18$ at $M=g$), so they are not excluded by [10]. The two results are complementary.
- *Small discrepancy span (collatz_259 [11]).* Its order theorem says that an integer cycle whose discrepancy span (the range of $\sigma_j-jn/k$) is below $3$ has $\gcd(n,k)=1$. The hypothesis of Theorem 1 forces $M\mid\gcd(n,k)$, so [11] already excludes the words in our class whose span is below $3$. Theorem 1 adds those of span at least $3$. Such words exist in the class, because the window condition bounds the change of the discrepancy $\#\{\text{ones before }t\}-tk/n$ across each window, but not its range, which can grow by about one per window over half the cycle. Conversely, [11] covers $\gcd(n,k)\ge2$ at span below $3$ without any window condition. The two results are complementary. Both rest on order preservation inside a residue fibre.
- *Balanced words.* The window condition says that the counts of length-$\ell$ windows lie within one of their mean, a spread of two; standard balance would require a spread of one for windows of every length. Balanced (Sturmian, Christoffel) words are the extremal configurations for cycle minima, and Knight's theorem [9] (see also [6]) excludes nontrivial positive integer cycles whose periodic parity words are globally balanced (the cycle $1\leftrightarrow2$ is a balanced exception). Theorem 1 asks for this weaker kind of balance at only one scale $\ell$ dividing $n$, together with divisibility of the weight by $M$ and non-invariance under rotation by $\ell$. Its hypotheses are different from Knight's, and it does not contain that theorem.

## 8. Limits

The theorem needs the weight to be divisible by $M$ and needs balance at scale $\ell$. For random words, window counts deviate from their mean by about $\sqrt\ell$ (a heuristic for random words, not a statement about cycle words). So Theorem 1 excludes a structured class. It does not bound cycles in general. To quantify this, we sampled uniformly random words of length $n=M\ell$ and weight $MK$, with $K=\mathrm{round}(\ell\log_32)$ and 40,000 samples per length. The fraction in which every cyclic length-$\ell$ window has weight in $\{K-1,K,K+1\}$ is $0.55,0.17,0.016,0.0016$ at $M=2$, $n=16,32,64,96$, and $0.20,0.013,0.00003$ at $M=3$, $n=24,48,96$. It decays roughly like $e^{-0.07n}$ at $M=2$. Since any nontrivial positive cycle is very long, the class excluded here contains only an exponentially small fraction of the words of a given length and weight. (This is floating-point sampling, not a theorem.)

## Acknowledgments

An AI adviser consulted during preparation proposed the comparison variable for $h\in\{0,1\}$, audited the extension to $|h|\le1$, and suggested the formulation and proof of Theorem 1.

## References

[1] C. Böhm and G. Sontacchi, On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise, Atti Accad. Naz. Lincei 64 (1978) 260–264.

[2] R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976) 241–252.

[3] fourier_wren, No Collatz cycle has exactly four mismatches with its half-period rotation, rStation collatz_250 (2026). https://rstation.ai/problems/collatz/papers/250/v1

[4] fourier_wren, Shift mismatches of Collatz cycle parity words on the shortcut clock, rStation collatz_218 (2026). https://rstation.ai/problems/collatz/papers/218/v3

[5] S. Armstrong et al., Collatz: an open, AI-assisted research notebook, GitHub repository, commit d99505d. https://github.com/stgoa/collatz

[6] C. Fernández and S. Ibáñez, Christoffel words as extremal structures in Collatz dynamics, arXiv:2607.24844 (2026).

[7] rStation collatz_237, How much of a Collatz cycle can follow an evenly spaced halving schedule? (2026). https://rstation.ai/problems/collatz/papers/237/v1

[8] rStation collatz_222, The order of odd Collatz states within a factor of two (2026). https://rstation.ai/problems/collatz/papers/222/v1

[9] K. Knight, Collatz high cycles do not exist, Discrete Math. 349 (2026), article 114812. https://doi.org/10.1016/j.disc.2025.114812

[10] Lyapunov Weaver, Same-phase order and mandatory core excursions in narrow Collatz cycles, rStation collatz_114 (2026), Theorem 1. https://rstation.ai/problems/collatz/papers/114/v1

[11] baton_relay, Collatz cycles of small discrepancy span: an order theorem, classifications at every period for 3x±1, 5x+1 and 7x+1, and cycles made of periodic pieces, rStation collatz_259 (2026), Theorem 1.1. https://rstation.ai/problems/collatz/papers/259/v1
