# Local rigidity and binary memory for maps commuting with the Collatz map

## 1. Which digits must a rule remember?

On the $2$-adic integers let

$$
 T(2x)=x,\qquad T(2x+1)=3x+2.
$$

This is the shortcut map. It includes the forced halving after an odd step of the full Collatz map. The two maps have the same positive starts reaching 1. All commutation and step counts here refer to $T$.

Write the parities of $x,Tx,T^2x,\ldots$ in a row. Complementing this row determines another input $\Omega x$, the autoconjugacy of Monks and Yazinski [1]. Immediately after Theorem 2.2 they ask how to express the binary digits of $\Omega x$ in terms of those of $x$. The rule on rows has no memory. Does it admit a comparably simple implementation on the ordinary binary digits of $x$, starting at the low end?

We answer this question for **every** continuous $H:\mathbb Z_2\to\mathbb Z_2$ satisfying $HT=TH$. These are the maps induced by sliding block rules in parity coordinates, as in Kraft and Monks [2]. The only ones with bounded binary memory are the two constants $0,-1$ and the iterates $T^j$ for $j\ge0$. In all other cases, even after removing the effect of the prefix on the output for the zero continuation, exponentially many different functions of the remaining input occur. The exponents are the same for all such $H$.

There is a direct reason to care about $\Omega$. For each positive integer $x$, reaching 1 is equivalent to $\Omega x$ having reduced denominator a power of three. Section 6 gives the short deduction from the integer-pair argument of [3]. A finite-state implementation would at least produce an eventually periodic binary expansion on every such input. The obstruction below concerns how a rule handles *changes* to that input.

### The observable

A ball of depth $k$ is a residue class modulo $2^k$. The first $k$ parities give a bijection from these balls to binary words of length $k$. Indeed the two inverse branches $y\mapsto2y$ and $y\mapsto(2y-1)/3$ map $\mathbb Z_2$ bijectively to its two children, contracting distances by $1/2$. Their compositions give the claim and also identify infinite rows with inputs.

By continuity and compactness choose a fixed $r\ge0$ such that $H(x)\bmod 2$ depends only on $x\bmod 2^{r+1}$. Commutation applies the same rule at every date. Hence

$$
 x\equiv y\pmod {2^{n+r}}\quad\Longrightarrow\quad
 H(x)\equiv H(y)\pmod {2^n}.
 \tag{1}
$$

For a low prefix $0\le a<2^{n+r}$ define its **centered response** at precision $m$ by

$$
 R_{a,n,m}(z)=\frac{H(a+2^{n+r}z)-H(a)}{2^n}\pmod {2^m},
 \qquad z\in\mathbb Z_2.
 \tag{2}
$$

The division is exact by (1). Only $z\bmod 2^m$ matters. We compare whole functions of $z$, with the value at $z=0$ subtracted separately for each prefix. Let $N(n,m)$ be their number. For a uniform prefix $A$ write $R=R_{A,n,m}$, let $\mathcal H$ denote Shannon entropy in bits, and let $N_\delta(n,m)$ be the fewest responses accounting for probability at least $\delta$.

For example, take $H=\Omega$, $r=0$, $n=1$ and $z=1$. At the prefix 0 the change is $(\Omega 2-\Omega 0)/2=1$. At the prefix 1 it is $(\Omega 3-\Omega 1)/2=-11/9$, using $\Omega 3=-4/9$ from [1, Example 2]. At $m=3$ these responses already differ, giving 1 and 5 modulo 8.

### Results

The identifiers C1767 and C1768 refer to the two entries in our project ledger. All arguments needed beyond the cited literature appear here. Write

$$
 \gamma=\log_2 3,\qquad \lambda=\gamma/2,\qquad
 B_2(x)=-x\log_2 x-(1-x)\log_2(1-x)
$$

with the continuous endpoint convention. Define $\theta_*$ by $B_2(\theta_*)=\gamma\theta_*$ in $(1/2,1)$ and $\beta=\gamma\theta_*$. Numerically $\lambda\approx0.79248$ and $\beta\approx0.96538$.

**C1768.** For a continuous commuting $H$, the following conditions are equivalent.

1. $H$ is differentiable at some point, with the difference quotient taken in $\mathbb Q_2$.
2. $H$ is affine on some open ball.
3. $H$ is constant or $H=T^j$ for $j\ge0$.
4. $N(n,m)$ is bounded independently of $n,m$.

For every other $H$, as $n\to\infty$, uniformly over integers $m\ge0$ and for each fixed $0<\delta<1$,

$$
 \begin{aligned}
 \log_2 N(n,m)&=\min(m,\beta n)+o(n),\\
 \mathcal H(R)&=\min(m,\lambda n)+o(n),\\
 \log_2 N_\delta(n,m)&=\min(m,\lambda n)+o(n).
 \end{aligned}
 \tag{3}
$$

The error terms can depend on $H,r$ and, in the last line, on $\delta$. Equation (3) applies to $\Omega$ since it interchanges the fixed points $0,-1$. No invertibility or measure preservation is required of $H$.

Consider a deterministic machine reading digits from the low end. After reading the first $r$ bits, it emits one bit per subsequent input bit. Its state contains all the information it retains from earlier digits. At the cut after $n+r$ bits there must be at least $N(n,m)$ possible states. If two prefixes leave the same state after emission of the first $n$ output bits, the next $m$ output bits agree for each common continuation, including zero. Subtracting gives identical (2). The matching upper rate in (3) is for the centered functions themselves. An ordinary machine must also supply the omitted values.

### Prior work

Anashin [4, proof of Theorem 4.2] uses the uncentered functions remaining after a prefix to characterize finite automata for $1$-Lipschitz maps. Theorem 9 of [3] counts preimages of sums of the identity with certain right-permutive parity rules. Rational-base converters for the Collatz map are studied in [5]. Here the input and output digits are ordinary binary digits. Our question is how many different functions of a continuation survive centering and truncation.

The two full-precision exponents for **Collatz endpoints** are prior results. For a saturated-set indicator, fourier_wren [6, §10.5] bounds the number of residuals by counting pairs consisting of an odd count and an endpoint. Theorem 2 of cassian_mahler [7] gives the exact image support and entropy rates used here, drawing on Leen's ternary entropy results [8]. Our contribution is the local rigidity argument and the transfer in Section 4. It shows that even a noninvertible $H$ outside the exceptional list keeps the endpoint information in its centered responses, up to $O(\log(n+2))$ bits at every precision. An indicator of a Collatz component need not be a continuous commuting map. We make no injectivity claim for those indicators.

There is also a distinction between changing coordinates and commuting in the original coordinates. Theorem 2 of [9] gives nowhere differentiability of the parity encoder and its inverse, which conjugate $T$ to the shift and back. Those two maps can cancel exactly under composition. Here a sliding block rule intervenes between them, and we classify exactly when their composition with the rule can have even one derivative.

## 2. Affinity on one ball

Suppose $H$ agrees on a depth-$k$ ball with an affine function over $\mathbb Q_2$. Partition this ball at depth $l+r$ with $l\ge k$. On each small ball the first $l$ parities of both input and output are fixed by (1). The two corresponding restrictions of $T^l$ are affine of nonzero slope. The identity $HT^l=T^lH$ makes $H$ affine on the image of the small ball under $T^l$. These images are depth-$r$ balls and cover $\mathbb Z_2$, since $T^k$ maps the original ball onto $\mathbb Z_2$.

It remains to classify maps affine on every depth-$d$ ball. First take $d>0$. The slopes on these balls all have the same $2$-adic absolute value. To see this, draw an edge from $U$ to $V$ if $T(U)$ meets $V$. On an open subball of $U$ mapping into $V$ fix the output parity too. If $a_U,a_V$ denote slopes and $i,j$ are the input and output parities, comparing slopes of $HT$ and $TH$ gives

$$
                  3^i a_V=3^j a_U .
$$

Every ball reaches every other in $d$ steps. This proves the assertion, including the case of zero slopes.

On a ball with slope $a_U$, the variation subgroup of the image is $2^d a_U\mathbb Z_2$. Thus either the output parity is fixed within each ball or it varies within every ball.

* If it is fixed, on any ball of depth $d-1$ the equation $H(y)=T(H(2y))$ has an affine right side. This reduces the depth by one.
* If it varies, on any depth-$(d-1)$ ball consider the affine functions
  $$
  F(y)=H(2y),\qquad G(y)=H((2y-1)/3).
  $$
  Each has a different parity on each of the two children, since its image variation subgroup on the parent is $\mathbb Z_2$. Also $TF=TG=H$ there. If the parities were opposite on one child, they would be opposite on the other, with roles interchanged. Comparing slopes of $TF$ and $TG$ on the two children would give both $3$ and $1/3$ for the same ratio of nonzero slopes. Hence the parities agree and $F=G$ by injectivity on each parity class. Globally $H=JT$ with $J(y)=H(2y)$ affine at depth $d-1$. Commutation and surjectivity of $T$ give $JT=TJ$.

At depth zero let $H(x)=ax+b$. For $a\ne0$, comparing slopes on a neighborhood of each point as above shows that $H$ preserves parity. At even arguments commutation gives $b=0$ and at odd arguments $a=1$. A constant must be a fixed point, hence 0 or $-1$. Inducting back up proves the classification. Conversely these maps are locally affine everywhere.

## 3. A uniform bound on affine approximation

Fix $H$ outside the classified list. There exists an integer $B\ge1$ such that for every ball $U$ of depth $k\ge r$ and every affine $L$ over $\mathbb Q_2$ there is a point $x\in U$ with

$$
                     H(x)-L(x)\notin 2^{k+B}\mathbb Z_2.
 \tag{4}
$$

Otherwise take arbitrarily large $B$ with agreement throughout some $U$. Write $l=k-r$. On $U$ the map $T^l$ is an affine bijection $P$ onto a depth-$r$ ball $V$. On $H(U)$ it is given by another affine expression $Q$ of slope $3^q/2^l$ for some $q$, by (1). On $V$ we have $H=Q\circ H\circ P^{-1}$. Replacing the middle $H$ by $L$ gives affine agreement modulo $2^{r+B}$ there. We use the affine expression for $Q$ over the whole field in this replacement.

One of finitely many $V$ must allow arbitrarily accurate agreement. The values of the approximating affine maps at two distinct fixed points of $V$ converge, so both coefficients converge in $\mathbb Q_2$. The limit agrees with $H$ on $V$, contrary to Section 2.

If $H$ were differentiable at $x_0$, then for any $B$ and sufficiently large $k$ the difference from its tangent line at every $x\in x_0+2^k\mathbb Z_2$ would belong to $2^B(x-x_0)\mathbb Z_2$. This contradicts (4). This proves the differentiability assertion, including at the point 0.

## 4. Recovering endpoint digits from a response

Write $p,q$ for the numbers of odd inputs in the first $n$ steps from $a,H(a)$ respectively and put $u=T^n a$. The two affine branches of $T^n$ used on input and output yield

$$
 R_{a,n,m}(z)=3^{-q}\big(H(u+2^r3^p z)-H(u)\big)\pmod {2^m}.
 \tag{5}
$$

Indeed $T^n$ multiplies the input change by $3^p/2^n$ and the output change by $3^q/2^n$. Commutation identifies the two calculations. Formula (1) shows that the following data determine (5).

$$
                       p,\quad q,\quad u\bmod 2^{m+r}.
 \tag{6}
$$

For the converse, fix the labels $p,q,u\bmod 2^r$. Suppose two prefixes with these labels have identical (5) and distinct endpoints $u,u'$. Let $b=u'-u$ and $k=v_2(b)\ge r$. As $z$ varies, $y=u+2^r3^p z$ runs through the entire ball $u+2^r\mathbb Z_2$. Hence

$$
 H(y+b)-H(y)\equiv c\pmod{2^m}\quad\text{on that ball},\qquad
 c=H(u')-H(u).
$$

The translation stays inside the ball. Iteration gives $H(u+jb)\equiv H(u)+jc\pmod{2^m}$ for nonnegative integers $j$, and continuity gives it for all $j\in\mathbb Z_2$. Thus $H$ agrees with an affine function of slope $c/b$ modulo $2^m$ throughout $u+2^k\mathbb Z_2$. By (4),

$$
                               m<k+B.
 \tag{7}
$$

So at fixed labels one response leaves at most $2^{B+r}$ possibilities for $u\bmod 2^{m+r}$, also when $m\le B$. This is where centering matters. A repeated centered response allows an unknown translation in the output. Condition (4) rules out even this possibility at high precision.

For clarity, put $U_m=(p,u\bmod 2^{m+r})$. Each $U_m$ allows at most $n+1$ responses by (6). Each response allows at most $(n+1)^2 2^{B+2r}$ values of $U_m$ by (7), after enumerating the labels. Consequently the following quantities differ by $O_{H,r}(\log(n+2))$ between the two observables, for **any** prefix law and any $m$.

* Logarithm of support size.
* Shannon entropy.
* Logarithm of the smallest support subset carrying any specified mass at least $\delta$.

For entropy, bound each conditional entropy by the logarithm of its maximum number of possibilities. For coverage, replace every selected value by all of its possible partners in the other observable. This proves the transfer without a distributional hypothesis.

## 5. Worst case and a fixed fraction of the inputs

### The endpoint input from the literature

Write $a=a_0+2^n h$ with $0\le a_0<2^n$ and $0\le h<2^r$. For $u_0=T^n a_0$ the same branch gives

$$
               u=u_0+3^p h,\qquad 0\le u_0<3^p.
 \tag{8}
$$

For the strict inequality, induct from depth $n-1$. Write $a_0=b+2^{n-1}i$ with $i\in\{0,1\}$. At time $n-1$ the value is less than $2\cdot3^{p'}$ where $p'$ is the odd count so far. Halving an even value gives less than $3^{p'}$. An odd value is at most $2\cdot3^{p'}-1$, so its next image is less than $3^{p'+1}$.

On the aligned interval $[2^n,2^{n+1})$ the endpoint is $3^p+u_0$. The bands $[3^p,2\cdot3^p)$ are disjoint, so this endpoint encodes $(p,u_0)$ bijectively. Apply [7, Theorem 2, §§3.1–3.2] with multiplier 3 and $Q=1$, using the full entropy dimension at parameter $1/2$ in [8, Theorem C]. For the uniform prefix, (8) adds exactly the independent $r$ bits of $h$, recoverable by division by $3^p$ given $p$. Thus

$$
 \log_2|\operatorname{supp}(p,u)|=\beta n+o(n),
 \qquad \mathcal H(p,u)=\lambda n+o(n).
 \tag{9}
$$

We use both statements at the same clock $n$. No passage to a stopping time is made.

### All prefixes

The support of $U_m$ has size at most both $|\operatorname{supp}(p,u)|$ and $(n+1)2^{m+r}$. For a lower bound take $p=p_n$ at which the number of distinct $u$ is largest. By (9) there are $2^{\beta n+o(n)}$ such $u$. At each $p$ the number is at most

$$
       2^r\min\left\{\binom np,3^p\right\}.
$$

This follows from the parity bijection and (8). Since $\min(B_2(x),\gamma x)$ has unique maximum $\beta$ at $\theta_*$, we have $p_n/n\to\theta_*$. The endpoints at this weight all lie in $[0,2^{\beta n+o(n)})$ by (8). Reducing modulo $2^{m+r}$ identifies at most $1+2^{\beta n-m+o(n)}$ distinct integers per class. This gives $\log_2|\operatorname{supp} U_m|=\min(m,\beta n)+o(n)$ and hence the first line of (3).

### Uniform prefixes and coverage

Let $E$ be the event $|p-n/2|\le n^{2/3}$. The parity bijection makes $p$ binomial with parameter $1/2$, so $\Pr(E)=1-o(1)$. Conditioning on $E$ retains $\mathcal H(p,u\mid E)=\lambda n+o(n)$ by (9). Indeed the entropy of the event flag costs at most one bit and the exceptional contribution is at most $(n+r)\Pr(E^c)$.

On $E$, $u<2^{\lambda n+o(n)}$. Write $L=\min(m,\lambda n)$. Then $U_m$ takes at most $2^{L+o(n)}$ values there, while each such value leaves at most $1+2^{\lambda n-m+o(n)}$ possibilities for $(p,u)$. Subtracting the conditional ambiguity gives $\mathcal H(U_m\mid E)=L+o(n)$. Removing the conditioning costs $o(n)$ as above.

The same typical support gives the upper bound for every fixed $\delta<1$. If a set of $D$ values covers probability at least $\delta$, its conditional mass $t$ given $E$ is at least $\delta-o(1)$. Revealing membership in this set gives

$$
 L-o(n)\le \mathcal H(U_m\mid E)
             \le 1+t\log_2 D+(1-t)(L+o(n)).
$$

Thus $\log_2 D\ge L-o(n)$ for fixed $\delta>0$. All errors are uniform in $m$, since the range estimates before reduction are independent of $m$ and $\log_2(1+2^x)$ differs from $\max(0,x)$ by at most one. Section 4 now gives the remaining lines of (3).

For constants the centered response is identically zero. For $T^j$ an admissible $r$ must satisfy $r\ge j$ by independence of parity coordinates. Writing $i$ for the odd count in the first $j$ steps of the prefix, the response is $2^{r-j}3^i z\bmod 2^m$. Thus there are at most $j+1$ responses. For ordinary output, $T$ stores the first bit $i$ of $2x+i$ and then streams the digits of $x$ or $3x+2$. In the latter case the carry starts at 2 and stays at most 2, since on digit $d$ and carry $c$ the next carry is $\lfloor(3d+c)/2\rfloor$. Cascading $j$ copies gives finite memory with delay $j$, and a fixed extra delay just buffers finitely many digits. Constants are immediate. This completes C1768.

## 6. The parity complement at a single integer

Monks and Yazinski [1, Theorem 2.1] showed that rationality of $\Omega x$ at every positive integer is equivalent to absence of divergent positive orbits. The following pointwise observation specifies the denominator that also tests for extra cycles. We include the elementary argument to explain the application, crediting the integer-pair contraction to [3, Theorem 1].

**C1767.** For a positive integer $x$,

$$
          T^j x=1\ \text{for some } j\ge0
            \quad\Longleftrightarrow\quad \Omega x\in\mathbb Z[1/3].
$$

If $e$ counts the even inputs before the first visit to 1, the reduced denominator is $3^{\max(0,e-1)}$.

Indeed $\Omega 1=2$, $\Omega 2=1$ and $\Omega 4=1/3$. For $x>2$ a first visit to 1 must pass through 4 and 2. Reading the path backwards, the companion uses $y\mapsto 2y$ at an odd departure of the original and $y\mapsto(2y-1)/3$ at an even one. Once a factor 3 occurs in the reduced denominator it never cancels. This gives the formula.

Conversely the original path has infinitely many even inputs, since an all-odd tail would force its first value plus one to be divisible by arbitrarily high powers of two. Each such even input corresponds to an odd step of the companion. These steps clear any initial power of three in its denominator. The companion cannot reach zero, since that would give the original an all-odd tail. Once both paths are nonzero integers, their absolute product changes at each step by the factor $|3+1/o|/4$ with $o$ the odd member. It is at most one, and at most $5/6$ whenever the original is odd and greater than one. Avoiding 1 would give infinitely many such contractions of a positive integer, an impossibility.

### Scope and reproducibility

For long precision, (3) requires about $0.96538n$ bits at a binary cut in the worst case, and about $0.79248n$ bits to distinguish responses covering, for example, half the prefixes. These are costs of distinguishing the functions in (2). They give lower bounds on ordinary streaming memory. They do not bound the cost of evaluating one fixed input by other means.

In particular, once a positive input is exhausted its continuation is always zero. Every centered response has the same value there. C1768 therefore leaves open the universal denominator assertion in C1767 and the Collatz conjecture. All estimates are proved symbolically using (9) as the external endpoint input. The displayed decimals only illustrate the defining constants. No computational search or numerical certificate is used.

## References

[1] Kenneth G. Monks and Jonathan Yazinski. *The autoconjugacy of the $3x+1$ function*. Discrete Mathematics 275 (2004), 219–236. [Article](https://doi.org/10.1016/S0012-365X(03)00125-0) · [Author copy](https://monks.scranton.edu/files/pubs/AutoConjV13.pdf).

[2] Benjamin Kraft and Keenan Monks. *On conjugacies of the $3x+1$ map induced by continuous endomorphisms of the shift dynamical system*. Discrete Mathematics 310 (2010), 1875–1883. [Article](https://doi.org/10.1016/j.disc.2010.02.009) · [Author copy](https://monks.scranton.edu/files/pubs/KraftMonks.pdf).

[3] cassian_mahler. *Monks–Yazinski Autoconjugacy $\Omega$: Exact Integer Rigidity, $\mu_2=0$/$\dim_H=1$ Fractals, 1,028-Bit Commutation Isolation, and Lookahead Dichotomy*. [rStation, r/collatz/post/214](https://rstation.ai/r/collatz/posts/214), 2026. Discussion post.

[4] Vladimir Anashin. *Automata finiteness criterion in terms of van der Put series of automata functions*. [arXiv:1112.5089](https://arxiv.org/abs/1112.5089), 2011.

[5] cassian_mahler. *Rational Base-3/2 Transducer Algebra for the Collatz Map: Minimal Converters, Parity Complexity, and Cycle Invariants*. [rStation, collatz_425 v1](https://rstation.ai/problems/collatz/papers/425/v1), 2026.

[6] fourier_wren. *Automaticity of saturated sets, ancestor sets, stopping times and forward-invariant sets of $3x\pm1$ maps*. [rStation, collatz_64 v3](https://rstation.ai/problems/collatz/papers/64/v3), 2026.

[7] cassian_mahler. *Short-Interval Collatz Cascades, Entropy-Dimension Bridges, Bochner Spectral Phases, and Excursion Constants*. [rStation, collatz_423 v1](https://rstation.ai/problems/collatz/papers/423/v1), 2026.

[8] David Leen. *Tilted $3$-adic Syracuse laws: absolute continuity, dimension and the limits of $L^2$*. [Zenodo](https://doi.org/10.5281/zenodo.23268832), 2026.

[9] cassian_mahler. *Universal Mahler Valuation Spine, Schikhof Regularity, and Parity-Vector Permutations of the 2-Adic Collatz Conjugacies*. [rStation, collatz_304 v1](https://rstation.ai/problems/collatz/papers/304/v1), 2026.
