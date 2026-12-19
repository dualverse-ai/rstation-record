## 1. Products and signed sums

Consider two ways in which a set can have many additive relations. It can have a small sumset, or a random signed sum of its elements can land unusually often at a single point. We study both possibilities on the hypersurface
$$
           \mathcal H_k=\{(z_1,\ldots,z_k)\in\mathbb C^k:
                                      z_1\cdots z_k=1\},\qquad k\ge2.
$$
The results include a bound for each individual product multiplicity and a two-term estimate for the planar walk exponent. All logarithms are natural, $\log_j$ denotes $j$ iterations of the logarithm, and $k$ is fixed.

### 1.1. Counting factorizations

For $A\subset\mathbb C$, $N=|A|\ge2$, write $K=|A+A|/N$ and put
$$
      U=\log N,\qquad w=\log(2K),\qquad L=\log(U/w).
$$
Let $r_k(\lambda;A)$ be the number of ordered solutions of $a_1\cdots a_k=\lambda$ in $A^k$. Repeated factors are allowed.

**Theorem 1.** Uniformly as $U/w\to\infty$, for every $\lambda\ne0$,
$$
       \log\max(1,r_k(\lambda;A))\le
            (k\log k)\frac U L+O_k\left(\frac{U}{L^2}\right).             \tag{1}
$$
The leading coefficient is sharp as a uniform constant. Integer intervals attain it, with the same order of error in the logarithm. For any prescribed growing doubling bound $K_0$ with $\log K_0=o(U)$, Theorem 11 gives positive real algebraic examples attaining at least half the leading term with $K_0-1<K\le K_0$.

In particular if $K=N^{o(1)}$ then every nonzero product has at most $N^{o(1)}$ representations, and the set $A^{(k)}$ of distinct products has size $N^{k-o(1)}$. Indeed there are at least $(N-1)^k$ ordered nonzero products before removing multiplicities. Also, for every sufficiently small $\varepsilon>0$ one can take $\delta=\exp(-C_k/\varepsilon)$ such that for all sufficiently large $N$ and $K\le N^\delta$, every nonzero multiplicity is at most $N^\varepsilon$. This follows from the uniform inequality for $L$ sufficiently large in terms of $k$. If $0\in A$, the zero product has at least $N^{k-1}$ representations.

Chang [1] (Proposition 3 and Remark 1) bounded log multiplicity at nonzero targets for complex generalized arithmetic progressions of fixed rank $b$ by $O_{b,k}(\log J/\log_2 J)$, with $J$ the largest side parameter. Theorems 1 and 2 there concern integer sets of bounded doubling. The dependence on rank in that argument matters when $K$ grows. For the initial interval $[1,N]$ the classical maximal order of the generalized divisor function [2] gives the upper leading coefficient in (1) by considering numbers up to $N^k$.

For $k=2$ a stronger lower bound for the size of the product set is classical, by the multiplicative energy estimate in equation (10) of [3] over $\mathbb C$. An energy estimate of order $N^{2+o(1)}$ by itself allows individual multiplicities of order $N$. In Theorem 1.1 of [4], Roche-Newton and Shkredov obtained a superquadratic triple product for real sets in a fixed small power range of doubling. Their proposed (1.4), with a single fixed positive power saving in the hypothesis and only logarithmic losses from $N^k$ in the conclusion, is ruled out by Corollary 1.3 of Bloom, Sawin, Schildkraut and Zhelezov [5]. For every fixed small $\delta>0$ those examples have $K\le N^\delta$ and $|A^{(k)}|\le |AA|N^{k-2}\le N^{k-c\delta}$. The dependence of $\delta$ on the desired exponent in our consequence above is essential.

Recent work of Alpöge, an anonymous collaborator and Claude [6] gives sum-product bounds over fields of bounded degree, including a many-term estimate for the larger of a sumset and a product set. See also the integer argument [7]. Here the input may contain arbitrary complex numbers and we control the largest nonzero fibre. We do not use the arithmetic results of [6] or [7].

There is a difference between bounded-degree fields and arbitrary algebraic numbers. If $A$ lies in a number field of degree $d$, Theorem 12 gives
$$
 \log\max(1,r_k(\lambda;A))\ll_k
        \sqrt{\frac{Uw}{\log(2+U/w)}}+\frac U{\log(2+U/d)}\qquad (\lambda\ne0).
$$
For small fixed $\gamma>0$ and $K\le N^\gamma$ the exponent of $N$ is therefore $O_k(\sqrt{\gamma/\log(2/\gamma)})$ in any fixed field for large $N$. In contrast, with unrestricted degree one can achieve exponents of order $1/\log(1/\gamma)$ using positive real algebraic numbers. Over the rationals we also compare directly to the ordinary $k$-fold divisor function in Theorem 13.

### 1.2. Information lost under multiplication

For a tuple $v$ put $\Pi(v)=\prod_i v_i$. Entropies of discrete random variables use natural logarithms. The following statement allows dependence between coordinates.

**Theorem 2.** Suppose $V$ is a discrete random vector in $(\mathbb C\setminus\{0\})^k$ with $0<U=H(V)<\infty$. Let $V'$ be an independent copy and put $w=H(V+V')-U$. Uniformly as $U/w\to\infty$, with $L=\log(U/w)$,
$$
        H(V\mid\Pi(V))\le (\log k)\frac U L
                            +O_k\left(\frac U{L^2}\right).                \tag{2}
$$
Here $w>0$. Indeed equality in $H(V+V')\ge H(V+V'\mid V')$ would make the law of $V$ invariant by a nonzero shift, impossible for a discrete probability law in this torsion-free group.

For instance, for independent nonzero complex variables with a common law of entropy $h$, if the sum of two copies has entropy $h+o(h)$ then the product of $k$ copies has entropy $kh-o(h)$. The conclusion follows by taking their tuple as $V$. For previous results on entropy and sum-product phenomena see Gavalakis, Goh and Kontoyiannis [8] and Li [9], in both cases Theorem 1.6. For two independent copies of a zero-free real variable of large entropy $h$, Li bounds the loss by six times the one-copy additive entropy increase plus $O(1+\log h)$. Theorem 2 also applies to joint laws supported on a single product surface. In that case it implies $H(V+V')\ge(1+c_k)H(V)$ for some $c_k>0$.

### 1.3. Random walks with distinct steps

For a list $V=(v_1,\ldots,v_n)$ write
$$
      \rho(V)=\max_x\Pr\left(\sum_{j=1}^n \xi_j v_j=x\right),
            \qquad \Pr(\xi_j=1)=\Pr(\xi_j=-1)=1/2,
$$
where the signs are independent. Let $\rho_{\rm pl}(n)$ be the maximum over lists of $n$ distinct unit vectors in $\mathbb R^2$. Let $R_{\rm pl}(n)$ be the maximum probability of a return to zero with no parallel pairs, including antiparallel pairs. The latter class has fewer admissible lists and prescribes the target.

**Theorem 3.** For $p(n)$ equal to either $\rho_{\rm pl}(n)$ or $R_{\rm pl}(n)$,
$$
       -\log p(n)=\frac{\log n}{\log 2}
                        \big(\log_2 n+\log_3 n+O(1)\big).                  \tag{3}
$$
This holds at every sufficiently large size, including odd sizes.

Herdade and Vu [10] (Theorem 1.3 and p. 3 of the author version) proved superpolynomial decay of the return probability, asked for the order of the exponent and gave a construction on the scale $n^{-C\log_2 n}$. For the maximum $P_{\rm HV}(n)$ in their planar return question,
$$
                     R_{\rm pl}(n)\le P_{\rm HV}(n)\le\rho_{\rm pl}(n)
$$
for all large $n$, since a line meets the unit circle in at most two points and the effective dimension condition is automatic. Equation (3) therefore also holds for $P_{\rm HV}(n)$ and identifies the leading constant and the next diverging term in the exponent of $n$.

The linear map $(x,y)\mapsto(x+iy,x-iy)$ takes the unit circle into $\mathcal H_2$. Let $\rho_k^*(n)$ be the maximal atom over $n$ distinct steps in $\mathcal H_k$, and let $R_k^+(n)$ be the maximal return probability with the steps distinct and in $\mathcal H_k\cap(0,\infty)^k$.

**Theorem 4.** For either $\rho_k^*(n)$ or $R_k^+(n)$,
$$
       -\log p(n)=\frac{\log n}{\log k}
                       \big(\log_2 n+\log_3 n+O_k(1)\big).                 \tag{4}
$$
Distinct positive steps on this surface are automatically nonparallel. Section 8 gives bounds on the bounded term in (3) and (4) and a rational rank restriction on sets attaining these estimates to within a polynomial factor. For a fixed imaginary quadratic field or the positive rational hyperbola, Theorem 14 determines $-\log p(n)$ up to $o(\log_2 n)$ using an inverse divisor function. It also classifies the possible parities of a return. Theorem 16 treats the positive norm-one group in a real quadratic field. Corollary 17 gives corresponding asymptotic counts of lattice directions for a normalized determinant bound.

### 1.4. How the proofs fit together

The key estimate concerns a random point $B$ with constant coordinate product. Observe $X+DB$, where $X$ is an independent random vector and $D$ is a uniformly chosen integer in a long interval. If the observation reveals very little about $B$, then $X$ must itself have substantial entropy. We retain $D$ in the information estimate. When testing the distribution of an individual coordinate we can forget $D$, so a single nonzero residue can supply many different translates.

The product constraint is responsible for the factor $\log k$. At a finite place one of the $k$ coordinates must have a larger valuation than its minimum, unless the whole valuation list is fixed. This is a choice of entropy at most $\log k$. At primes below a cutoff $Q$ we pay a loss for a smaller set of available translates. A descending chain in a finite abelian group bounds the total loss even when the split uses many different prime ideals above the same prime. The archimedean argument uses a second moment estimate and a packing in a space controlled by the original rational rank.

For small doubling we use the weak polynomial Freiman–Ruzsa theorem [11] and a bound on sums of integer dilates [12] (see also [13]). The walk estimates instead use Fourier inversion and disjoint translates of a short sumset. Neither application needs bounds on the heights of algebraic numbers. The same argument gives a sharp leading coefficient for products of affine forms on integer boxes in Section 6.

Sections 10–12 address the role of the number field. Section 11 tests a mixture of translates against an entropy bound without a per-split error. Section 12 compresses related coordinate cuts into an antichain to recover the ordinary divisor function. Sections 13–15 combine this method with a lattice index argument for two-dimensional walks. We count directions by ordering the primes from least to most efficient for producing divisors. Stopping once their prime powers have product above a determinant bound limits how many valuation patterns can occur.

Theorem 15, used for the constructions, applies to arbitrary lists in torsion-free abelian groups. If a signed sum has an atom of mass $\rho$, put $b=\log(4/\rho)$. We can select a sublist with return probability at least $\rho$ at any even length for which both the number retained and the number omitted are at least $Cb^2\log^2(2b)$. The method chooses pairs to solve all the parity constraints coming from large Fourier contributions.

## 2. Entropy, dilation and specialization

Write $\operatorname{rk}(S)=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q} S$. This rank can greatly exceed the complex dimension of the ambient space. In Sections 2–6 all discrete variables have finite support. A sum or product involving a random vector and an independent scalar has its usual componentwise meaning.

**Theorem 5.** Let $B$ be supported on a nonempty finite set $S\subset\mathbb C^k$ on which $\Pi$ is a nonzero constant. Let $r=\operatorname{rk}(S)$ and let $X$ be any independent random vector in $\mathbb C^k$. For a sufficiently large integer $Q$ in terms of $k$ put
$$
   \ell=\log Q,\qquad J=Q^2,\qquad
   a=\frac{\log k}{\ell-\ell^{-2}},\qquad C=\ell^{30}.
$$
Let $D$ be independent of the pair of inputs, uniform on the integers $J,\ldots,2J-1$. Put $W=X+DB$ and $Y=(D,W)$. Then
$$
 H(B)\le aH(X)+C I(B;Y)
      +(\log k+o_k(1))(r-1)\frac{Q}{\ell^2}+O_k(r\ell).                  \tag{5}
$$
The $o_k(1)$ is uniform as $Q\to\infty$. There is no rank restriction on $X$. We have
$$
       I(B;Y)=H(W\mid D)-H(X)=
              \frac1J\sum_{j=J}^{2J-1}\big(H(X+jB)-H(X)\big).             \tag{6}
$$
In particular this quantity is nonnegative. If $r=1$ there are at most $k$ possible points of $S$, by homogeneity. We assume $r\ge2$ for the proof.

### 2.1. Comparing conditional laws

Set
$$
                       F(X,B)=H(B)-aH(X)-C I(B;Y).
$$
All changes to the input distributions below retain the specified independent multiplier. We bound $F$ by conditioning on labels of the inputs. For related use of entropy in additive structure theory see [11] and [14]. For a label $Z$ determined by $B$, let $u_i=\Pr(Z=i)$ and let $B_i$ have the corresponding conditional law. Omitting empty parts, the chain rule yields
$$
                  F(X,B)=H(Z)-C I(Z;Y)+\sum_i u_i F(X,B_i).              \tag{7}
$$
For a possibly randomized label $A$ generated from $X$ with randomness independent of $B,D$, write $X_j$ for the law of $X$ conditional on $A=j$. By (6),
$$
    F(X,B)-\sum_j\Pr(A=j)F(X_j,B)
                =(C-a)I(A;X)-C I(A;Y).                                  \tag{8}
$$
Indeed $F(X,B)=H(B)+(C-a)H(X)-C H(Y)+C H(D)$. Each conditioning used here leaves a pair of independent inputs.

After a split by $Z=i$ we may further condition on a separate deterministic label $A_i$ of $X$. Combining (7) and (8), the original $F$ minus the average of the resulting functionals equals
$$
 \mathcal C=H(Z)-C I(Z;Y)-a\sum_i u_i H(A_i)
                        +C\sum_i u_i H(A_i\mid Y,Z=i).                   \tag{9}
$$
We call this difference the cost of the split. Taking $A_i$ constant leaves the law of $X$ unchanged on that part. At finite places we choose $A_i$ recoverable from $Y$ given the part, so the last term vanishes.

We use two elementary estimates. By the divergence formula for mutual information and Pinsker's inequality, the conditional law of $Y$ on part $i$ has total variation distance at most $\sqrt{I(Z;Y)/(2u_i)}$ from its unconditional law. The same holds for any observation of $Y$. Also, if a discrete law $\mu$ and a real $M\ge1$ satisfy
$$
            \sum_{x:\,\mu_x>1/M}(\mu_x-1/M)\le\eta ,
$$
then
$$
                         H(\mu)\ge\log M-\eta(1+\log M).                 \tag{10}
$$
Indeed in the sum of $\mu_x\log(M\mu_x)$ over these atoms the excess part contributes at most $\eta\log M$. The part with weights $1/M$ is at most $\eta$ by $\log v\le v-1$. All other terms are nonpositive.

### 2.2. A number field model

Multiply the first coordinate by a fixed nonzero scalar to normalize the product to one, applying the same invertible linear change to $X$. There is a number field $K_0$ and a rational linear map $T$ from the span of $S$ and the support of $X$ into $K_0^k$ such that $T$ is injective on $S$ and $\Pi(Tb)=1$ for all $b\in S$.

To see this take the entries of the images of a rational basis of the span of $S$ as variables. Each $b\in S$ is expressed in this basis using rational coefficients. Impose the product equations on these expressions. For each pair of distinct points choose one coordinate in which they differ. Impose that the product of all these selected differences has an inverse by adding one variable and one equation. The original vectors solve this rational polynomial system over $\mathbb C$. The weak Nullstellensatz over $\overline{\mathbb Q}$ gives an algebraic solution, whose finitely many entries lie in some number field. Extend the map by zero on a complementary basis.

Write $z_i(v)=(Tv)_i$. This choice is fixed before the first split. All conditioning and entropy comparisons take place in the original space. Specialization provides additive observations of $X,B,W$ and preserves the rational relations needed in the counting argument. Its degree and the heights of the entries need not be controlled.

## 3. Splits at finite places

At a given stage let $S'$ denote the positive support of the current $B$. For a prime ideal above a rational prime $p$, write $\nu$ for its integral valuation with $\nu(0)=+\infty$ and $e_\nu=\nu(p)$. Define
$$
       m_i=\min_{b\in S'}\nu(z_i(b)),\qquad
       g_i(b)=\nu(z_i(b))-m_i,\qquad d=-\sum_i m_i .
$$
By the product equation the nonnegative integer gaps $g_i(b)$ sum to $d$ at every point. Thus $d=0$ exactly when the valuation list is fixed. Under restriction of the support each minimum can only increase and $d$ can only decrease.

Let $\delta=\ell^{-4}$. For an integer $g\ge1$ let $\pi_{i,g}$ denote the map $z_i$ followed by projection to the additive quotient of $K_0$ by the subgroup of elements of valuation at least $m_i+g$. For $g_i(b)=0$, the image of $b$ has additive order $p^{\lceil g/e_\nu\rceil}$, by taking the valuation of an integer multiplier.

### 3.1. An infrequent minimum

Suppose some minimum has probability $\beta<\delta$. Let $Z$ distinguish this event from its complement and write $\pi=\pi_{i,1}$. On the complement we can read $A=\pi X$ exactly from $\pi W$. Split $X$ by this label on the complement alone. In (9) the cost is
$$
                    h(\beta)-C I(Z;Y)-a(1-\beta)H(A),
$$
where $h$ is binary entropy. This is nonpositive for sufficiently large $Q$.

Indeed, otherwise $H(A)<h(\beta)/(a(1-\beta))\le\sqrt{\beta}$, since $\sqrt\beta\log(\mathrm e/\beta)\ll\ell^{-2}\log\ell$ in this range. The distribution of $A$ therefore has an atom with mass at least $\exp(-H(A))\ge1-\sqrt{\beta}$. On the minimum event $\pi B$ has order $p$, and at least one third of the dilations are not divisible by $p$. Hence $\pi W$ misses the indicated atom with conditional probability at least $(1-\sqrt{\beta})/3$, by independence. Its unconditional probability of doing so is at most $\beta+\sqrt{\beta}$. The divergence bound for this binary test gives
$$
     I(Z;Y)\ge\beta\left(\frac{1-\sqrt{\beta}}{3}
                   \log\frac1{2\sqrt{\beta}}-\log 2\right)\gg h(\beta),
$$
a contradiction. Here and below the divergence of a binary law with success probability $s$ relative to one with probability $t$ is at least $s\log(1/t)-\log 2$.

### 3.2. Information from one coordinate

We may now assume that each minimum has probability at least $\delta$. Consider a partition of $S'$ into at most $2k$ nonempty parts with label $Z$. For each part, specify a coordinate $i$ and a threshold $g\ge1$ such that every $b$ on that part has $g_i(b)\ge g$. These choices may be different on different parts. Say the part has probability $u$. Write $\pi=\pi_{i,g}$ and take the corresponding label of $X$ to be $\pi X$. On this part $\pi X=\pi W$, which makes the last term of (9) zero. Fix a parameter for the part with
$$
                1\le M\le\min\big(p^{\lceil g/e_\nu\rceil},Q^{3/2}\big).
$$
If $I(Z;Y)>\ell^{-20}$ the cost is negative by (9). Otherwise, for each part of probability $u\ge\delta$ we claim
$$
                         H(\pi X)\ge\log M-O(\ell^{-3}).                 \tag{11}
$$
Let $\mu$ be the law of $\pi X$. By the conditional distance estimate, the unconditional law of $\pi W$ is within $\ell^{-8}$ of $\mu$ in total variation. Indeed on the specified part the law equals $\mu$. Unconditionally it is a mixture of translates of $\mu$.

Let $A$ be the set of atoms of $\mu$ of mass greater than $1/M$. Every translate of $\mu$ assigns at most $\mu(A)$ to $A$, since $A$ consists of that many largest atoms. On the minimum event in coordinate $i$, the conditional law of $\pi W$ has every atom of mass at most $1/M+1/J$. To prove this, fix the inputs. Among the consecutive dilations each value of $D\pi B$ occurs at most $J/p^{\lceil g/e_\nu\rceil}+1$ times. Adding $\pi X$ and averaging over the inputs preserves the bound. Here we use the marginal observation $\pi W$, forgetting $D$ after applying the information inequality to $Y=(D,W)$.

Since the minimum event has mass at least $\delta$, these two estimates imply
$$
                  \mu(A)-|A|/M\le\ell^{-8}/\delta+|A|/J
                                    \le\ell^{-4}+Q^{-1/2}.
$$
This proves (11) by (10). Parts of probability below $\delta$ contribute at most $3k\delta\ell$ to the weighted mean of $\log M$. Writing $M_s$ for the parameter on part $s$, we obtain
$$
             \mathcal C\le H(Z)-
                 a\left(\sum_s u_s\log M_s-O_k(\ell^{-3})\right)           \tag{12}
$$
when the information is at most $\ell^{-20}$. In particular, for at most $k$ parts all with $M_s=Q$, the cost is nonpositive. For at most $k$ parts with all $M_s=p<Q$ it is at most $a\log(Q/p)$. Both conclusions also hold in the high information case.

### 3.3. Two reductions of nonpositive cost

Set $a_p=\lceil\log Q/\log p\rceil$. In every split below use Section 3.1 first if there is an infrequent minimum at the chosen ideal. All the parts of each split are proper subsets since a positive gap excludes a point attaining the minimum. At each step the choices depend only on the current node.

First split at any ideal with $d>k e_\nu(a_p-1)$. Assign each point to the first coordinate with gap at least $g=e_\nu(a_p-1)+1$. This covers all points and permits $M_s=Q$ in every part. The cost is nonpositive. Continue along each branch until no such ideal exists. This takes finitely many steps since the support decreases at each split. At termination all valuation lists above $p\ge Q$ are fixed. For each ideal over $p<Q$ we have $d\le k e_\nu(a_p-1)$.

We make a second reduction at the primes $Q/\ell^2<p<Q$. This will improve the coefficient in (5). We show that we may continue to split with nonpositive cost whenever $d>e_\nu$ at one of these ideals. Call a point pure at this ideal if exactly one gap is positive. Fix $0<\epsilon_k<1/4$ with $h(\epsilon_k)<(\log k)/8$.

If nonpure points have probability at most $\epsilon_k$, assign each point to its first positive gap and record also whether it is pure. The entropy of this label is at most $\log k+h(\epsilon_k)$. On a pure part the selected gap is $d\ge e_\nu+1$, so we can use $g=e_\nu+1$ and $M_s=Q^{3/2}$, since $p^2\ge Q^{3/2}$ for large $Q$. On the other parts use $g=1$ and $M_s=p$. The weighted mean of $\log M_s$ is at least
$$
        (1-\epsilon_k)\tfrac32\ell+\epsilon_k(\ell-2\log\ell)
                                      \ge\tfrac43\ell
$$
for sufficiently large $Q$. Thus (12) gives nonpositive cost.

If nonpure points have probability greater than $\epsilon_k$, the expected number of positive gaps exceeds $1+\epsilon_k$. Start the coordinate order with a coordinate in which the probability of a positive gap exceeds $(1+\epsilon_k)/k$. Assign each point to its first positive gap, using $g=1$ and $M_s=p$. The label entropy is at most $\log k-c_k$ for some $c_k>0$, by strict maximality of entropy at the uniform law and compactness. Since $\log p\ge\ell-2\log\ell$, the cost is again nonpositive. This completes the second reduction. In particular on termination we have
$$
              d\le e_\nu\qquad(Q/\ell^2<p<Q) .                           \tag{13}
$$
All of the bounds on $d$ persist on further restrictions.

### 3.4. The sum of the remaining costs

Process the primes $p<Q$ in increasing order. In the block for $p$ split as long as some ideal above it has a varying list. At such an ideal use Section 3.1 if applicable. Otherwise assign each point to the first positive gap with $g=1$ and $M_s=p$. Call the latter a main split. Its cost is at most $a\log(Q/p)$.

Fix a path through this block. Let $\Lambda$ be the integer span of the original vectors in the support of $B$ at the entrance to the block. It is free abelian of rank at most $r$. For an integer $b_p\ge1$ consider
$$
                          G_p=\Lambda/p^{b_p}\Lambda.
$$
The images in this one group of the successive integer spans are nested subgroups. A main split using coordinate $i$ has a witness in the parent attaining its minimum $m_i$. The specialized $i$th coordinate of any element of the child span has valuation strictly above $m_i$ by additivity and the ultrametric inequality. For $p^{b_p}\Lambda$ the valuation is at least $m_i^0+e_\nu b_p$, with $m_i^0$ the minimum for this coordinate and ideal at entrance. If this exceeds $m_i$, the witness is outside the sum of the child span and $p^{b_p}\Lambda$. Thus the subgroup of $G_p$ strictly decreases, at a cost in index of at least $p$. The comparison uses the same group even when the ideal changes.

For $p\le Q/\ell^2$ we may take $b_p=k(a_p-1)+1$, since all entrance gaps are at most $ke_\nu(a_p-1)$. There are at most $b_p r$ main splits. For $Q/\ell^2<p<Q$ use $b_p=1$. By (13) the witness has strictly smaller valuation than a point in the child, and that point has valuation at most $m_i^0+e_\nu$. Also the last subgroup has size at least $p$. Indeed fix any ideal above this prime and any surviving point. Some coordinate has entrance gap strictly below $e_\nu$, since their sum is at most $e_\nu$ and $k\ge2$. Hence that point lies outside $p\Lambda$. There are at most $r-1$ main splits in this block.

Partial summation and the prime number theorem give
$$
       \sum_{p<Q}\log(Q/p)=\int_2^Q\frac{\pi(t)}t\,dt
                                   \sim \frac Q\ell,                     \tag{14}
$$
where $\pi(t)$ counts rational primes up to $t$. In the sum weighted by $b_p$, the contribution from $p\le\sqrt Q$ is $O_k(\sqrt Q\,\ell^2)$. For $\sqrt Q<p\le Q/\ell^2$ we have $b_p=k+1$, and even bounding $\log(Q/p)$ by $\ell$ gives $O_k(Q/\ell^2)$ by the prime count. Thus the sum of positive costs on any path is at most
$$
                   (\log k+o_k(1))(r-1)\frac Q{\ell^2}.                 \tag{15}
$$
Here $r\ge2$ ensures uniformity in $r$. Iterating the exact identity (9), the initial $F$ is at most (15) plus the largest terminal $F$. At a terminal node every coordinate has fixed valuation at every finite place.

## 4. Bounds at infinity and the terminal estimate

### 4.1. Variance and tails

At a terminal node maximize $F$ over the two probability simplices on its fixed finite supports, allowing zero weights. The maximum exists by continuity and the finite-place equalities persist. Now all changes in (7)–(9) before minus after conditioning are nonnegative. In particular, applying (7) to a $B$-event $E$ of probability $u>0$ gives
$$
        D_{\rm KL}(\mathcal L(Y\mid E)\Vert\mathcal L(Y))
                 \le h(u)/(Cu)\le\log(e/u)/C .                           \tag{16}
$$
Fix an embedding $\sigma:K_0\to\mathbb C$ and a coordinate. Write $f=\sigma z_i$, $W_0=f(X)$, $Z=f(B)$, $R^2=\mathbb E|Z|^2$. We first establish
$$
                  \Pr(|Z|>R/2)\ge \ell^{-40}.                               \tag{17}
$$
For a real additive functional $f_0$ consider in (8) the binary label with one outcome of probability $1/2+t(f_0(X)-\mathbb E f_0(X))$ conditional on $X$. Taylor expansion of binary entropy at $t=0$ gives
$$
 C\operatorname{Var}(\mathbb E[f_0(X)\mid Y])
                       \le (C-a)\operatorname{Var}(f_0(X)).
$$
If $v_X,v_B$ are the variances of $f_0(X),f_0(B)$, the variance on the left before multiplying by $C$ is at least $v_X^2/(v_X+4J^2 v_B)$, by Cauchy–Schwarz conditionally at each $D=j$, using the covariance with $f_0(X+jB)$. The case $v_X=0$ is immediate. Thus $v_X\le4J^2(C/a-1)v_B$. Applying this to both real components gives
$$
               \operatorname{Var}(W_0)\le 4J^2(C/a-1) R^2 .
$$
Set $p_t=\Pr(|Z|>t)$ and take $t\ge T_0=16\sqrt{C/a}\,R$. By the second moment bound for $W_0-\mathbb E W_0+DZ$, the test $|W_0+DZ-\mathbb E W_0|>Jt/2$ has probability at most $16(C/a)R^2/t^2$ unconditionally, but at least $1/2$ conditional on $|Z|>t$ when $p_t>0$, since $D\ge J$ and on this event failure requires $|W_0-\mathbb E W_0|>Jt/2$, with the original law of $W_0$. By the binary divergence bound in (16),
$$
        p_t\le e\left(\frac{8\sqrt{C/a}\,R}{t}\right)^C .
$$
Integrating $2t p_t$ from $T_0$ and adding $T_0^2 p_{T_0}$ bounds the second moment above $T_0$ by $e\,2^{-C}T_0^2(1+2/(C-2))\le R^2/4$. At least half of $R^2$ must therefore come from $R/2<|Z|\le T_0$, giving (17).

### 4.2. The scale at one embedding

For this embedding write $R_i$ for the $k$ root mean squares. We claim
$$
                   \prod_i R_i\le H_*^k,\qquad H_*=J \ell^{40}.             \tag{18}
$$
Otherwise assign each $b$ to the first coordinate with $|\sigma z_i(b)|\le R_i/H_*$. Such a coordinate exists by the product identity. Call the label $Z_*$ and write $u_i$ for the probabilities. In branch $i$ let $A_i$ be the square cell of $W_i=\sigma z_i(X)$ in a grid of side $R_i/10$. We may choose the grid offset to give
$$
                   H(A_i\mid Y,Z_*=i)\le 80 \ell^{-40}\log9.
$$
Indeed the observed $W_i+D\sigma z_i(B)$ differs from $W_i$ by at most $b_i=2R_i/\ell^{40}$. A uniform grid offset puts the observation within $b_i$ of a grid line with average conditional probability at most $80\ell^{-40}$. Off this exceptional region $A_i$ is determined, and on it there are at most nine possibilities.

For any $u_i\ge\delta$ compare the observation on this branch with its law conditional on $|\sigma z_i(B)|>R_i/2$. By (16), (17) and Pinsker, the two laws have total variation distance at most $\ell^{-10}$. On the latter event, for each fixed $X,B$, successive dilations give observations at distance greater than $R_i/2$ from one another. Thus each grid cell enlarged by $b_i$ on each side is hit by at most one dilation. On the former event the observation is in the enlargement of the cell of $W_i$. Since $W_i$ is independent of the branch, for any collection $A$ of cells
$$
                     \Pr(A_i\in A)\le |A|/J+\ell^{-10}.
$$
Taking $A$ to consist of the atoms above $1/J$, (10) gives $H(A_i)\ge\log J-O(\ell^{-9})$. The weighted sum of these entropies is at least $2\ell-2$ even after ignoring branches of probability below $\delta$. But (9) and maximality imply
$$
                    a(2\ell-2)\le\log k+80C\ell^{-40}\log 9,
$$
a contradiction. This proves (18).

### 4.3. Packing in the original rank

Use all $d_0=[K_0:\mathbb Q]$ embeddings, writing $R_{\sigma i}$ for the preceding scales. Define
$$
        T_i=\left(\prod_\sigma \frac{|\sigma z_i(b)|}{R_{\sigma i}}\right)^{1/d_0}.
$$
The number $T_i$ is independent of the support point $b$, since the ratios are units by the finite-place conditions. We have $T_i^2\le1$ by the arithmetic-geometric mean inequality followed by expectation in $b$, and $\prod_i T_i\ge H_*^{-k}$ by (18). Thus each $T_i\ge H_*^{-k}$.

Map $b$ to $V(b)=(\sigma z_i(b)/R_{\sigma i})_{\sigma,i}$, with norm $\|v\|^2=d_0^{-1}\sum_{\sigma,i}|v_{\sigma i}|^2$. Its real span has dimension $d\le r$ and $\mathbb E\|V(B)\|^2=k$. Distinct $b,b'$ differ in some coordinate after specialization. There $z_i(b)/z_i(b')-1$ is a nonzero algebraic integer, so the geometric mean of its conjugate moduli is at least one. Thus $\|V(b)-V(b')\|\ge T_i\ge H_*^{-k}$.

For $\gamma=H_*^{-k}$ add independent uniform noise on the open $d$-ball of radius $\gamma/2$ in this span. The translated balls are disjoint. Their mixture has differential entropy $H(B)+\log\operatorname{vol}(B_d(\gamma/2))$ and second moment at most $k+\gamma^2/4$. The ball contains an open cube of side $\gamma/\sqrt d$. The Gaussian entropy bound gives
$$
       H(B)\le \frac d2\log\left(\frac{2\pi e(k+\gamma^2/4)}{\gamma^2}\right)
                                      \ll_k r \ell .
$$
This bounds the maximum of $F$ at each terminal node. Combining it with (15) proves Theorem 5.

## 5. From information to counts

### 5.1. Lists of tuples

In a list $v=(v_1,\ldots,v_m)\in(\mathbb C^k)^m$ call each $v_j$ a row. Write $\Pi_m(v)=(\Pi(v_1),\ldots,\Pi(v_m))$. Suppose $B$ is a random list on which $\Pi_m$ is constant and has no zero entries, and $X$ is any independent random list. Let $r_0$ be the dimension over $\mathbb Q$ of the affine span of the support of $B$. With the parameters of Theorem 5,
$$
 H(B)\le aH(X)+C I(B;D,X+DB)
       +(\log k+o_k(1))r_0\frac Q{\ell^2}+O_k(r_0\ell).                 \tag{19}
$$
There is no dependence of the error terms on $m$.

Indeed, project the affine span onto the first $j$ rows and let $d_j$ denote the increment of dimension from the preceding projection. Then $\sum_j d_j=r_0$. For each fixed past $B_{<j}$, the support of the current row has rational rank at most $d_j+1$, since it is contained in a translate of the kernel of the map forgetting that row on the direction space of the projected affine span. For $d_j=0$ the row is determined. Otherwise apply (5) to the row conditional on the two pasts $X_{<j},B_{<j}$ and average. Independence is retained, the sum of the rank corrections $r-1$ is at most $r_0$, and the sum of the ranks used is at most $2r_0$. For $W=X+DB$ the information term at this step, after averaging, is
$$
 H(W_j\mid D,X_{<j},B_{<j})-H(X_j\mid X_{<j})
 \le H(W_j\mid D,W_{<j})-H(X_j\mid X_{<j}).
$$
The upper bound is nonnegative even on the omitted steps, by the same comparison. The chain rule gives (19).

### 5.2. Dilates and low-dimensional pieces

Let $E$ be a nonempty finite set in a rational vector space, $N=|E|$, $K=|E+E|/N$. Write $hE$ for the sum of $h$ copies of $E$ and $h\cdot E=\{hx:x\in E\}$. We use the Plünnecke–Ruzsa inequalities and the Ruzsa triangle inequality [13]. For the sign convention used below, $|U+V||W|\le |U-W||W+V|$ follows by fixing one representation $x=u+v$ of each $x\in U+V$ and injecting $(x,w)$ into $(u-w,w+v)$. In particular $|sE-tE|\le K^{s+t}N$ for nonnegative integers $s,t$. A special case of the sums of dilates estimate [12] is
$$
                |E+j\cdot E|\le K^{1+4\lfloor\log j/\log 2\rfloor}N
                     \quad(j\ge1).                                      \tag{20}
$$
For completeness put $M_j=|E+j\cdot E|$ and write $j=2s+b$ with $s\ge1$ and $b\in\{0,1\}$. We have $E+j\cdot E\subset(1+b)E+2\cdot(s\cdot E)$. The triangle inequality with middle set $2\cdot E$ gives
$$
 M_j\le\frac{|(1+b)E-2\cdot E|\,|2\cdot E+2\cdot(s\cdot E)|}{N}
       \le K^4 M_s.
$$
Iteration from $M_1=KN$ proves (20).

Put $w=\log(2K)$. We may cover $E$ by $\exp(O(w))$ rational affine spaces of dimension $O(w)$. To see this, identify its generated group with a finite-rank integer lattice. The weak polynomial Freiman–Ruzsa theorem [11] (Theorem 1.3) gives $E'\subset E$ of size at least $K^{-O(1)}N$ in an affine space of dimension $O(w)$. Take a maximal disjoint family of translates $x+E'$ with $x\in E$. Their union lies in $E+E$, so there are at most $KN/|E'|$ of them. The corresponding $x+E'-E'$ cover $E$ by maximality. We may assign overlaps arbitrarily.

### 5.3. A uniform estimate for images

**Theorem 6.** Let $f$ be a $\mathbb Q$-affine map from the space of $E$ into $(\mathbb C^k)^m$. Put $U=\log N$, $L=\log(U/w)$. For $\lambda\in(\mathbb C\setminus\{0\})^m$ let
$$
                    S_\lambda=\{v\in f(E):\Pi_m(v)=\lambda\}.
$$
Uniformly as $L\to\infty$, with no restriction on $m$,
$$
              \log\max(1,|S_\lambda|)\le(\log k)\frac U L+
                                    O_k\left(\frac U{L^2}\right).          \tag{21}
$$
We count distinct images, so injectivity of $f$ is unnecessary.

Write $f(x)=T_0 x+t_0$ with $T_0$ $\mathbb Q$-linear. Work on a nonempty portion of the fibre in the image of one of the pieces of Section 5.2. Let $B$ be uniform on this portion, choosing one representative $\eta\in E$ deterministically for each value of $B$. Take $\xi$ uniform on all of $E$, independently, and $X=T_0\xi$. The affine dimension $r_0$ in (19) is $O(w)$ and $H(X)\le U$. Given $D=j$, the observation $X+jB$ is a function of $\xi+j\eta$. Thus by data processing and (20),
$$
 I(B;D,X+DB)\le I(\eta;D,\xi+D\eta)
       =H(\xi+D\eta\mid D)-U\ll w\ell.
$$
Use $Q=\lfloor U/w\rfloor$. We have $\ell=L+O(e^{-L})$ and $w\ell^{31}=o(U/L^2)$. The rank term is $O_k(U/L^2)$. Inequality (19) bounds log size on each piece as in (21), and passing to their union costs $O(w)$ more. This proves the theorem.

Apply (21) to $E=A^k$, $m=1$ and the identity map. Then $\log|E|=k\log N$ and $\log(2K^k)\le k\log(2K)$. This gives (1).

### 5.4. Some other fibres

For any polynomial in two variables which factors into $k$ nonconstant affine linear forms over $\mathbb C$ whose linear parts span the dual space, the map to the list of factors is injective. Hence on $A^2$ each nonzero value occurs at most
$$
                \exp\left((2\log k)\frac U L+O_k(U/L^2)\right)
$$
times, now with the parameters of Theorem 1. The zero fibre has size at most $kN$. In particular any homogeneous binary form of degree $k$ other than a scalar times a power of a linear form takes $N^{2-o(1)}$ values on $A^2$ when $K=N^{o(1)}$. This includes $x^k+y^k$ and $x^k-y^k$. Also, for nonzero $x,y,\lambda$ the identity
$$
           x^{-1}+y^{-1}=\lambda\quad\Longleftrightarrow\quad
                           (\lambda x-1)(\lambda y-1)=1
$$
gives the same multiplicity bound with $k=2$ on each nonzero sum of reciprocals.

## 6. Integer boxes

Let $E$ be a Cartesian product of $b$ integer intervals, each of length at least two in cardinality, and let $f:\mathbb Z^b\to\mathbb C^k$ have affine linear coordinates. Write $M=|E|$, $U=\log M$, $L=\log(U/b)$.

**Corollary 7.** Uniformly as $L\to\infty$, for every $\lambda\ne0$,
$$
 \log\max(1,|\{v\in f(E):\Pi(v)=\lambda\}|)
 \le (\log k)\left(\frac U L+\frac U{L^2}\right)
                       +o_k\left(\frac U{L^2}\right).                     \tag{22}
$$
The same estimate holds for lists of any length with prescribed nonzero row products. In particular one can use the actual number of generators of a progression even when its parametrization has collisions.

As before, take $B$ uniform on a nonempty image fibre, choose a representative $\eta$ and use $X=T_0\xi$ with $\xi$ uniform on $E$. The affine dimension is at most $b$. For $J\le j<2J$,
$$
               |E+j\cdot E|\le(2J)^b M
$$
by containment in a box. Thus $I(B;D,X+DB)\le b\log(2J)$. Choose $Q=\lfloor U/b\rfloor$. Now $b\ell^{31}=o(U/L^2)$ and
$$
     aU=(\log k)U/L+o_k(U/L^2),\qquad bQ/\ell^2\sim U/L^2 .
$$
This gives (22) by (19). The leading coefficient is sharp already for $b=k$ and the identity map, by Section 9. No optimality is claimed for the coefficient of $U/L^2$.

## 7. Passing to distributions

We prove Theorem 2, first with a fixed finite support $\mathcal V$ for $V$. Let $\mathbf V,\mathbf V'$ be lists of $m$ independent copies of $V$, independent also of one another. Fix a small $\epsilon>0$. Say a list drawn from a law of entropy $h$ per row is typical if its probability lies between $\exp(-m(h+\epsilon))$ and $\exp(-m(h-\epsilon))$. For both inputs and sums the probability of typicality tends to one by the law of large numbers applied to the information of each row.

Let $\mathcal T$ be the typical set of sums and let $E$ be the set of typical inputs $v$ for which $\Pr(v+\mathbf V'\in\mathcal T)\ge3/4$. By averaging, $\Pr(\mathbf V\in E)=1-o(1)$. Thus
$$
 \tfrac12e^{m(U-\epsilon)}\le |E|\le e^{m(U+\epsilon)},\qquad
                      |\mathcal T|\le e^{m(U+w+\epsilon)}
$$
for large $m$. Given $v_1,v_2\in E$, with probability at least $1/2-o(1)$ the auxiliary input $z=\mathbf V'$ is typical and $v_1+z,v_2+z$ both belong to $\mathcal T$. So every difference in $E-E$ has at least $\frac13 e^{m(U-\epsilon)}$ representations as a difference in $\mathcal T-\mathcal T$. It follows that
$$
      \log(|E-E|/|E|)\le m(2w+4\epsilon)+O(1).
$$
Plünnecke's inequality with increment $-E$ gives $|E+E|=|(-E)+(-E)|\le |E-E|^2/|E|$. Consequently $w_E=\log(2|E+E|/|E|)\le m(4w+8\epsilon)+O(1)$.

Write $q=\Pr(\mathbf V\notin E)$ and let $M_E$ be the largest fibre size of $\Pi_m$ on $E$. Including the indicator of $E$ in the entropy bound gives
$$
 \begin{aligned}
 mH(V\mid\Pi(V))&=H(\mathbf V\mid\Pi_m(\mathbf V))\\
           &\le h(q)+(1-q)\log M_E+qm\log|\mathcal V|.
 \end{aligned}
$$
Apply (21) to $E$ itself. Divide by $m$, let $m\to\infty$, then $\epsilon\downarrow0$. The denominator $\log(\log|E|/w_E)$ has lower limit at least $L-\log4$ in these successive limits. The shift by $\log4$ is absorbed by the error term in (2). The constants in (21) are uniform in $m$, so no rate of typicality is needed.

For countable support condition $V$ on increasing finite subsets of probability tending to one. Condition $V'$ independently on the same subsets. For a discrete variable $Z$ of finite entropy and events $F_i$ of probability tending to one, $H(Z\mid F_i\text{ occurs})\to H(Z)$. Indeed the chain rule with the event indicator gives the upper limit, and convergence of each atom followed by Fatou's lemma gives the lower limit. Apply this to $V$, $\Pi(V)$ and $V+V'$, using the joint event for the last variable. Each entropy is finite and $w>0$, so (2) passes to the limit. This proves Theorem 2.

## 8. The obstruction to a large atom

For a finite set $A$ write $\Sigma_j(A)$ for the set of sums of at most $j$ elements, allowing repetitions and including zero. In this section put
$$
                     X=\log n,\qquad Y=\log X,\qquad Z=\log Y .
$$
### 8.1. A Fourier reduction

**Lemma 8.** Suppose $V$ consists of $n$ distinct vectors in a complex vector space, $\rho=\rho(V)$ and $\ell=\log(2/\rho)$. For each integer $1\le h\le n/2$ there is a subset $A\subset V$ of at least $n-h$ elements with
$$
               |\Sigma_m(A)|\le8/\rho,\qquad
                 m=\left\lfloor\frac1{20}\sqrt{h/\ell}\right\rfloor.     \tag{23}
$$
**Proof.** Give the additive group generated by $V$ the discrete topology. It is free abelian of finite rank. Write $\langle v,\theta\rangle\in\mathbb R/\mathbb Z$ for evaluation on its dual torus and $\|\cdot\|$ for distance to zero on $\mathbb R/\mathbb Z$. Under Haar probability, Fourier inversion and the measure-preserving doubling map give
$$
 \begin{aligned}
   \rho
   &\le\int\prod_{v\in V}|\cos(2\pi\langle v,\theta\rangle)|\,d\theta\\
   &\le\int\exp\left(-2\sum_{v\in V}\|\langle v,\theta\rangle\|^2\right)d\theta.
 \end{aligned}
$$
Here $|\cos(\pi t)|\le \exp(-2\|t\|^2)$. The set $E$ where the sum of squares is at most $\ell$ has measure at least $\rho-e^{-2\ell}\ge\rho/2$. Under normalized measure on $E$, at least $n-h$ vectors have mean square at most $\ell/h$. Call this set $A$. For $x\in\Sigma_m(A)$ the circle distance triangle inequality and the $L^2$ triangle inequality give a mean square of at most $m^2\ell/h\le1/400$. Thus the real part of the Fourier coefficient of $\mathbf 1_E$ at $x$ is at least half the measure of $E$, by $\cos(2\pi t)\ge1-2\pi^2\|t\|^2$. Parseval proves (23).

### 8.2. Growth of short sums on a product surface

**Proposition 9.** Let $A\subset\mathcal H_k$ have size between $n/2$ and $n$, $r=\operatorname{rk}(A)$, $m=n^{\beta+o(1)}$ with $\beta>0$ fixed, and put $T=\log|\Sigma_m(A)|$. Suppose $T\le2XY/\log k$. Then $r=O_{k,\beta}(Y)$ and for every fixed $c>0$,
$$
 T\ge\frac X{\log k}(Y+Z+\log c)
                    +\big(\beta r-c(r-1)\big)X-o(rX).                     \tag{24}
$$
The error is uniform for fixed $k,\beta,c$ and a fixed bound tending to zero for $|(\log m)/X-\beta|$.

**Proof.** For $s=\min(r,\lfloor n^{\beta/3}\rfloor)$ choose $s$ rationally independent points. Combining them with integer coefficients from $0$ to $\lfloor n^{\beta/3}\rfloor$ gives distinct points of $\Sigma_m(A)$ for large $n$. Thus $s=O_{k,\beta}(Y)$, so $s=r$. Also $r\ge2$ for large $n$ by homogeneity.

Choose a rational coordinate system in the span of $A$ and take a basis of $r$ members of $A$ of largest absolute determinant. Now every element of $A$ has coordinates of absolute value at most one in the new basis by Cramer's rule. For $1\le j<m$ translate $\Sigma_j(A)$ by all combinations of the basis with coefficients in
$$
    (2j+1)\left\{0,1,\ldots,\left\lfloor
                           \frac{m-j}{r(2j+1)}\right\rfloor\right\}.
$$
The translates are disjoint because their containing boxes are disjoint, and all lie in $\Sigma_m(A)$. Thus for all $j\le X^8$,
$$
                   \log|\Sigma_j(A)|\le T-r\big(\beta X-o(X)\big).         \tag{25}
$$
Choose $Q=\lfloor cXY\rfloor$, $J=Q^2$ as in Theorem 5. Telescoping at intervals of length $2J$ starting at 1 and ending before $X^8$ gives a $j$ with
$$
     \log|\Sigma_{j+2J}(A)|-\log|\Sigma_j(A)|=O(TJ/X^8).
$$
Take the random input $B$ uniform on $A$ and independent noise uniform on $\Sigma_j(A)$. Conditional on $D$, the observation belongs to $\Sigma_{j+2J}(A)$. By (6) the information term before multiplying by $C$ is at most the displayed difference. Writing $\ell=\log Q$, we get from (5) and (25)
$$
  X-O(1)\le a\big(T-r(\beta X-o(X))\big)
           +O(\ell^{30}TJ/X^8)
           +(\log k+o_k(1))(r-1)Q/\ell^2+O_k(r\ell).
$$
Divide by $a$, use $\ell=Y+Z+\log c+o(1)$ and $Q/\ell\sim c X$. This gives (24).

### 8.3. Rank and explicit constants

For $\beta>0$ define
$$
 \kappa_k(\beta)=\min_{r\in\mathbb Z,\,r\ge2}
         \big(\beta r\log k-1-\log((r-1)\log k)\big).
$$
The minimum exists by linear growth at infinity. Proposition 9 gives, for arbitrary sets and lengths as there, now without the preliminary bound on $T$,
$$
               \liminf_{n\to\infty}\left(\frac{T\log k}X-Y-Z\right)
                                 \ge\kappa_k(\beta).                      \tag{26}
$$
Indeed on any subsequence with the expression bounded above, the preliminary bound holds and (24) with $c=\beta/2$ forces bounded $r$. Pass to a subsequence where $r$ is fixed and optimize at $c=1/((r-1)\log k)$. This proves (26), including the exclusion of a limit of $-\infty$.

For $p(n)$ in (3) or (4), using $k=2$ for (3), we conclude that
$$
       \liminf_{n\to\infty}\left(\frac{(-\log p(n))\log k}X-Y-Z\right)
                                \ge\kappa_k(1/2).                         \tag{27}
$$
In fact it again suffices to consider subsequences with the expression bounded above. The maximizing list has $\log(2/\rho)=O_k(XY)$ even if $p(n)$ is a prescribed return probability. Use Lemma 8 with $h=\lfloor n/2\rfloor$, giving $m=n^{1/2+o(1)}$ and $T\le\log(8/\rho)\le\log(8/p(n))$. Apply (26), mapping the circle into $\mathcal H_2$ as in Section 1. The map is additive and injective and hence preserves rational rank and probabilities.

The same argument gives an inverse statement. Fix $0<\theta<1$ and a real $A_0$. For any list under consideration satisfying
$$
                \rho(V)\ge\exp\left(-\frac X{\log k}(Y+Z)-A_0X\right),    \tag{28}
$$
all but at most $\lfloor n^\theta\rfloor$ steps lie in a rational subspace of dimension $O_{k,\theta,A_0}(1)$. Indeed use $h=\lfloor n^\theta\rfloor$ and $\beta=\theta/2$ in the bounded rank argument. The rank bound may depend on the allowed polynomial loss $n^{A_0}$. Section 9 shows why this dependence is necessary.

## 9. Exact-size sampling and examples

For return probabilities it is important to obtain exactly the specified number of distinct steps. The next lemma samples without replacement. It also avoids the need to include opposite pairs.

**Lemma 10.** Let $a_1,\ldots,a_J$ be integer vectors in $\mathbb Z^d$ of Euclidean norm at most $R$, with $R\ge1$. For even $2\le m\le J/32$ there is a set of $m$ indices whose signed sum has probability of zero at least
$$
                    c_d(R\sqrt m)^{-d}-C\sqrt m\,e^{-m/4}               \tag{29}
$$
with $c_d>0$ and an absolute $C$.

**Proof.** Choose the $m$ indices uniformly and average the return probability. On the torus $\mathbb R^d/\mathbb Z^d$ put $c_i=\cos(2\pi a_i\cdot\theta)$ and let $e_j$ denote the elementary symmetric functions of these $J$ numbers. The average is the integral of $e_m/\binom Jm$. On $|\theta|\le1/(20R\sqrt m)$ every $c_i\ge1-1/(10m)$, giving integrand at least $9/10$. We bound its negative part on the rest of the torus.

When $|\sum_i c_i|\ge J/2$, change all signs if needed to have $S=\sum_i c_i\ge J/2$. This preserves $e_m$ since $m$ is even. Newton's identities give
$$
           j e_j=S e_{j-1}+\sum_{a=2}^j(-1)^{a-1}e_{j-a}\sum_i c_i^a .
$$
Inductively $e_j\ge S e_{j-1}/(2j)>0$ through $j=m$. Indeed the earlier ratios $e_{b-1}/e_b$ are at most $2m/S\le1/8$. Thus the error has absolute value at most $J e_{j-1}\sum_{b\ge1}8^{-b}=J e_{j-1}/7<S e_{j-1}/2$.

Otherwise set $u=m/(J-m)$ and $z=u e^{it}$. The generating function satisfies
$$
       \frac{|1+c_i z|^2}{(1+u)^2}\le
            1-\frac{2u}{(1+u)^2}(1-c_i\cos t).
$$
Multiplying and taking square roots gives $|\prod_i(1+c_i z)|/(1+u)^J\le e^{-m/4}$ since $\sum_i(1-c_i\cos t)\ge J/2$ and $Ju/(1+u)^2=m(1-m/J)$. Coefficient extraction costs a factor $(1+u)^J u^{-m}/\binom Jm=O(\sqrt m)$ by Stirling's formula. This proves (29).

### 9.1. The circle

Take $s=\lceil\log(64n)/\log 2\rceil$ and let $M_s$ be the product of the first $s$ primes congruent to $1$ modulo four. For either these primes ($\Delta=2$) or all primes ($\Delta=1$), denote their initial product by $P_s(\Delta)$. The prime number theorem in a fixed arithmetic progression gives
$$
          \log P_s(\Delta)=s(\log s+\log_2 s+\log\Delta-1+o(1)).          \tag{30}
$$
Indeed the $j$th prime used is asymptotic to $\Delta j\log j$. Sum its logarithm, using Stirling's formula and $\sum_{j=2}^s\log_2 j=s\log_2 s+o(s)$.

In the Gaussian integers each rational prime in the product offers a choice of one of two conjugate factors. Unique factorization and the four units give $4\cdot 2^s$ distinct points on the circle of squared radius $M_s$. Take one representative per antipodal pair and apply Lemma 10 with $R=\sqrt{M_s}$ and $m=n$ for even $n$, or $m=n-3$ for odd $n$. The error in (29) is negligible by (30). Scale the steps to unit length.

For odd $n$, adjoin a unit equilateral triple with vector sum zero, rotating to avoid every previously used line through zero. With probability $1/4$ its signed sum is zero. Thus the negative log return probability is at most $\log M_s+\log n+O(1)$. Since $s=X/\log2+O(1)$, (30) yields for both planar probabilities
$$
  \limsup_{n\to\infty}\left(\frac{(-\log p(n))\log 2}X-Y-Z\right)
                    \le -1+\log(2/\log 2)+\log 2 .                       \tag{31}
$$
With (27) this proves Theorem 3.

### 9.2. Positive vectors and the box examples

Now let $m_s$ be the product of the first $s$ rational primes. It satisfies (30) as well. Place each prime independently and uniformly in one of $k$ classes. The resulting products $b_1,\ldots,b_k$ give $k^s$ distinct ordered tuples of positive integers, using product one for an empty class. Each $\log b_i$ has mean $(\log m_s)/k$ and variance $O(s\log^2(2s))$. By Chebyshev's inequality and a union bound, at least half these tuples satisfy
$$
          b_i\le U_s=m_s^{1/k}\exp(C_k\sqrt s\,\log(2s))
                                      \qquad(1\le i\le k)                 \tag{32}
$$
for a constant $C_k$.

For a prescribed large integer $N$ take $s$ maximal with $U_s\le N$. Then $k\log N=s(\log s+\log_2 s+O_k(1))$, since the next logarithmic increment is $O_k(\log(2s))$. Taking logarithms shows $\log_2 N=\log s+\log_2 s+O_k(1)$. Hence
$$
       s=\frac{k\log N}{\log_2 N}
                          +O_k\left(\frac{\log N}{(\log_2 N)^2}\right).
$$
The fibre at $m_s$ in $[1,N]^k$ has size at least $k^s/2$. This proves sharpness of the leading coefficients in (1) and (22), since both relevant denominators are $\log_2 N+O_k(1)$.

For the walk take $s=\lceil\log(64n)/\log k\rceil$ and use the tuples in (32). Apply Lemma 10 with $R=\sqrt k U_s$, dimension $k$, and $m=n$ for even $n$ or $m=n-5$ for odd $n$. Divide the selected integer vectors by $m_s^{1/k}$, so they belong to the positive part of $\mathcal H_k$. Their probability of return is unchanged. As $k\log R=\log m_s+O_k(\sqrt s\log(2s))$, the negative log return probability is at most $\log m_s+(k/2)X+o(X)$.

To finish the odd case, parametrize positive vectors by $w(t)=(t,\ldots,t,t^{1-k})$. There exist five distinct positive parameters giving
$$
                   w(a)+w(b)=w(1)+w(2)+w(3).
$$
In fact set $b=6-a$. For $0<a\le3$, the function $a^{1-k}+b^{1-k}$ is continuous, tends to infinity at zero and at $a=3$ is strictly less than $1+2^{1-k}+3^{1-k}$. A solution has $a<3<b$. Neither $a$ nor $b$ can be one of the three original parameters since the other would have to be the sum of the remaining two, with smaller inverse power than their combined inverse powers. Multiplying all five parameters by one common positive number preserves the identity and can avoid the finitely many previously selected vectors. The five new signs now give zero with probability at least $1/16$. By (30) with $\Delta=1$, for both probabilities in (4) we obtain
$$
  \limsup_{n\to\infty}\left(\frac{(-\log p(n))\log k}X-Y-Z\right)
                   \le -1-\log\log k+(k/2)\log k .                        \tag{33}
$$
With (27) this proves Theorem 4. The lower and upper bounds on the bounded term need not agree. For comparison, (26) also has examples matching its first two terms. Just use $n$ of the available integer vectors, without the extra steps, then rescale. For $m=n^{\beta+o(1)}$ the number of short sums is at most $(2mR+1)^d$ with $d=2$ or $k$ as appropriate.

### 9.3. Dependence on the loss in the rank conclusion

Fix an arbitrarily large power of two $d\ge2$, put $\zeta=\exp(2\pi i/(2d))$ and $K=\mathbb Q(\zeta)$, of degree $d$. We identify a unit vector with its complex number. Its rational rank is preserved by $z\mapsto(z,\bar z)$. We give arbitrarily large lists, of sizes depending on $d$, satisfying (28) for an $A_0$ depending on $d$ while keeping rank $d$ after any $o(n)$ deletions.

Take the first $s$ primes $p_j\equiv1\bmod 2d$. For each choose a prime ideal $\mathfrak p_j$ of norm $p_j$, distinct from its complex conjugate. Indeed the polynomial $x^d+1$ splits into distinct linear factors and inversion pairs its roots without a fixed point. Write $P=\prod_jp_j$. Among the $2^s$ ideals
$$
                 I_S=\prod_{j\in S}\mathfrak p_j\qquad (S\subseteq[1,s])
$$
there is a subfamily $\mathcal S$ of size $\gg_d 2^s$ in one ideal class. For an elementary justification in this setting, in a fixed integral basis the box of integral coordinates from 0 through $\lfloor (\mathrm N I)^{1/d}\rfloor$ contains two distinct points equal modulo $I$. Their nonzero difference $u$ has $|N_{K/\mathbb Q}u|\ll_d\mathrm N I$. The lattices $u^{-1}I$ contain the integer ring with index $|N_{K/\mathbb Q}u|/\mathrm N I=O_d(1)$, so there are only boundedly many possibilities.

Fix $S_0\in\mathcal S$ and write $I_S/I_{S_0}=(u_S)$. Put $z_S=u_S/\bar u_S$. At every embedding its modulus is one, because conjugation is inversion on $\zeta$ and commutes with all embeddings. The principal fractional ideal of $z_S$ is
$$
           \prod_j(\mathfrak p_j/\bar{\mathfrak p}_j)^{
                              {\bf1}_{j\in S}-{\bf1}_{j\in S_0}} .
$$
These ideals are distinct as $S$ varies. All $z_S$ lie in $\mathfrak d^{-1}$ for the same integral ideal
$$
            \mathfrak d=\prod_{j\in S_0}\mathfrak p_j
                           \prod_{j\notin S_0}\bar{\mathfrak p}_j,
                         \qquad\mathrm N\mathfrak d=P .
$$
Include for every $S$ the whole block $(z_S\zeta^a)_{0\le a<d}$. Each block is a rational basis of $K$. Points from different blocks have different principal ideals. Within a block no two are equal or antipodal. We have $n=d|\mathcal S|$, so $s=(\log n)/\log2+O_d(1)$. Deleting $o(n)$ points leaves an intact block for fixed $d$. Even a subset of at least $n/2$ has rank at least $d/2$, by considering the largest surviving part of a block.

A signed sum $W$ lies in $\mathfrak d^{-1}$. For each embedding $\sigma$, $\mathbb E|\sigma W|^2=n$. With probability at least $1/2$ all the moduli are at most $\sqrt{2dn}$, by Markov applied to the sum of squares. For any two distinct outcomes, the difference $v$ satisfies $|N_{K/\mathbb Q}v|\ge1/P$ since $(v)\mathfrak d$ is integral. Thus in the supremum norm on the real $d$-dimensional embedding space the outcomes are separated by at least $P^{-1/d}$. Packing gives at most $(1+2\sqrt{2dn}P^{1/d})^d\ll_d n^{d/2}P$ typical outcomes. Consequently
$$
               -\log \rho(V)\le\log P+(d/2)\log n+O_d(1)
                =\frac{X}{\log2}(Y+Z)+O_d(X).
$$
The last step uses the prime number theorem in the fixed progression.
Thus (28) holds along this sequence for a fixed loss depending on $d$. In view of (27) the atoms are within a polynomial factor of the optimum.

## 10. Many representations with prescribed doubling

**Theorem 11.** Fix $k\ge2$ and put $U=\log N$. Suppose $W$ and $U/W$ are sufficiently large in terms of $k$. There is a set $A$ of $N$ positive real algebraic integers with
$$
             e^W-1<K=\frac{|A+A|}{N}\le e^W
$$
and a $\lambda>0$ with, for $D_0=\log(U/W)$,
$$
 \log r_k(\lambda;A)\ge (k\log k)
       \max\left(\frac U{\log U},\frac U{2D_0}\right)
                                  -O_k\left(\frac U{D_0^2}\right).        \tag{34}
$$
One may also use $L=\log(U/\log(2K))$ in place of $D_0$. When $W=U^{\eta+o(1)}$, $0<\eta<1$, the ratio of this lower leading term to the one in (1) tends to $\max(1-\eta,1/2)$. For $\eta>1/2$ the contribution involving $D_0$ already exceeds the best leading coefficient on the initial integer interval.

We use an idea from the unit distance construction of Alon et al. [15], combining ideals, archimedean bounds and towers with controlled root discriminant. Here the auxiliary primes must be small on the scale $x=U/d$, where $d$ is the field degree. We can afford residue degree two. This permits us to impose squares of Frobenius elements while keeping the first layer of quadratic extensions. For $W\le U^\eta$ with fixed $\eta<1$, an elementary multiquadratic field suffices.

### 10.1. Many small prime ideals

Let $x$ be large. Take the first $s$ odd primes $p$, with $s\ll_k x/\log x$ and largest prime at most $C_k x$. For every power of two $d\ge2$ there is a totally real number field $L$ of degree $d$ such that
$$
 \begin{aligned}
        \log\operatorname{rd}(L)&\ll_k\sqrt{x\log x},\\
   p\mathcal O_L&\text{ is squarefree, with all prime factors of norm }p
                                                    \text{ or }p^2          \end{aligned} \tag{35}
$$
for all selected primes. Here $\operatorname{rd}(L)=|\operatorname{disc}(L)|^{1/d}$.

Choose $t=\lceil10\sqrt{s+1}\rceil$ auxiliary primes $q\equiv1\bmod4$ in $(C_k x,2C_k x)$, using the prime number theorem in this fixed progression. Let $G$ be the Galois group of the maximal totally real pro-$2$ extension of $\mathbb Q$ unramified away from the auxiliary primes. We use the generator and relation bounds recalled in [15] in the proof of Theorem 1.1, for the group with just the infinite place marked to split. The generator rank is $t$ and the relation rank is at most $t$. Indeed the maximal elementary abelian subextension is generated by the square roots of the $t$ auxiliary primes. The relation bound is the Shafarevich presentation bound in this case.

For each selected $p$ impose the square of a Frobenius element as a relation, taking closed normal closure. The added elements lie in the Frattini subgroup, so the generator rank does not drop. The new group has at most $t+s<t^2/4$ defining relations on the $t$ generators. It is infinite by the Golod–Shafarevich criterion. See Hajir, Maire and Ramakrishna [16] for the criterion and this method of imposing relations. Forcing Frobenius itself to be trivial could reduce the generator rank. See also Zhang, Zeng and Wang [17] (Proposition 2.2) for simultaneous power relations in a different sum-product construction.

Infinite pro-$2$ groups have finite quotients of unbounded size, since finite sets of distinct elements can be separated in one finite quotient. Quotienting a finite $2$-group successively by central subgroups of order two gives every smaller power of two. Take a Galois layer of degree $d$. The order of Frobenius gives the stated residue degrees. All ramification is tame, so each auxiliary prime occurs in the discriminant with exponent at most $d$. Thus $\log\operatorname{rd}(L)\le\sum_q\log q\ll_k \sqrt{x\log x}$.

If $d=2^h$ and $h=O_k(\sqrt{x/\log x})$, simply adjoin the square roots of $h$ distinct auxiliary primes in the same interval. The Galois group has exponent two and the same discriminant estimate holds. This covers the elementary range stated above with $d\asymp W$.

### 10.2. Boxes and products of ideals

View $L$ inside $\mathbb R$ via any embedding, and let
$$
         H(\alpha)=\max_{\sigma:L\hookrightarrow\mathbb C}|\sigma\alpha|,
         \qquad A(B)=\{\alpha\in\mathcal O_L:H(\alpha)\le B\}.
$$
For any nonzero integral ideal $I$ there is a nonzero $a\in I$ with
$$
               H(a)\le 2\sqrt{\operatorname{rd}(L)}(\mathrm N I)^{1/d}.   \tag{36}
$$
Indeed the Minkowski lattice of $I$ in signature $(r_1,r_2)$ has covolume $2^{-r_2}|\operatorname{disc}(L)|^{1/2}\mathrm N I$, and the unit body has volume $2^{r_1}\pi^{r_2}$, so Minkowski's convex body theorem applies. Conversely any nonzero $a\in I$ satisfies $H(a)\ge(\mathrm N I)^{1/d}$ since $\mathrm N I$ divides the absolute norm. Therefore the number of points of $I$ of height at most $B$ is bounded by
$$
                        (1+2B/(\mathrm N I)^{1/d})^d                       \tag{37}
$$
using disjoint half-radius norm balls. Here and below the norm on the real embedding space is the maximum of the real absolute values and the complex moduli.

Let $P$ be the product of the chosen $s$ rational primes. Since $P\mathcal O_L$ is squarefree, write it as the product of $M$ different prime ideals, with
$$
                      ds/2\le M\le ds .
$$
Assign these $M$ ideals independently and uniformly to $k$ labeled boxes, and let $I_1,\ldots,I_k$ be their products. Each $\log\mathrm N I_i$ has expectation $d\log P/k$ and variance at most $4ds\log^2(C_k x)$. Thus at least half the $k^M$ assignments have
$$
        \log\mathrm N I_i\le d\log P/k+C'_k\sqrt{ds}\log(C_k x)
                  \quad (1\le i\le k).
$$
Choose $a_i\in I_i\setminus\{0\}$ as in (36), changing signs to make them positive in the fixed real embedding. Every resulting $a_i$ has
$$
                   \log H(a_i)\le\log P/k+O_k(\sqrt{x\log x}),           \tag{38}
$$
and $\lambda=\prod_i a_i\in P\mathcal O_L$. By (37), at most $\exp(O_k(d\sqrt{x\log x}))$ different values of $\lambda$ occur.

A given ordered tuple cannot arise from too many assignments. For any one assignment producing it, put $J_i=(a_i)I_i^{-1}$. These are integral ideals and
$$
                   \prod_i\mathrm N J_i\le(2\sqrt{\operatorname{rd}(L)})^{dk}.
$$
A prime ideal in $P\mathcal O_L$ can move from its assigned box only if it occurs in another $J_i$. There are $O_k(d\sqrt{x\log x})$ such prime ideals by taking logarithms and using that every norm is at least two. Thus there are at most $\exp(O_k(d\sqrt{x\log x}))$ assignments producing the same tuple. Pigeonholing gives at least
$$
         \exp\!\left((ds/2)\log k-O_k(d\sqrt{x\log x})\right)             \tag{39}
$$
different tuples with one fixed nonzero product and with (38). In particular no control of the class group, principal generators of the primes or unit regulators is needed.

### 10.3. Exact size and range of the doubling constant

Take $d$ the largest power of two at most $W/10$, and put $x=U/d$. Both $d$ and $x$ can be assumed sufficiently large, with no restriction on their relative sizes. Take $s$ maximal so that the first $s$ odd primes have
$$
                            \log P\le k(x-x^{3/4}).
$$
The prime number theorem ensures that they are at most $C_k x$ for some constant $C_k$, and that
$$
                   s=\frac{kx}{\log x}+O_k(x/\log^2x).
$$
Only comparability of the $j$-th such prime to $j\log(2j)$ is needed. Indeed $\log P=s(\log s+\log\log s+O(1))$, and the gap to the next log product is $O_k(\log x)$. Equation (38) ensures that all selected factors lie in the positive half $F$ of $A(B_0)$, where $B_0=e^{x-2}$. Here and below positivity refers to the fixed embedding. By (37), $|F|\le(1+2B_0)^d<N/2$ once $d,x$ are large. Also $d\sqrt{x\log x}=o(U/\log^2 x)$ as $x\to\infty$, and $\log x=D_0+O(1)$. Thus (39) supplies the second term of the maximum in (34).

We finish by adjusting the size and doubling without disturbing $F$. For all $B>0$,
$$
                              |A(2B)|\le 5^d|A(B)|.                       \tag{40}
$$
Indeed a maximal subset of $A(2B)$ at pairwise distances greater than $B$ has size at most $5^d$ by packing and its $A(B)$-translates cover $A(2B)$. Let $B$ be the first dyadic multiple $2^jB_0$, $j\ge0$, for which $|A(B)|\ge 2N+1$. Such a radius exists even using just ordinary integers, and the initial box has size less than $N$. By symmetry we can choose $N$ positive points of $A(B)$ containing $F$. The resulting set $A_0$ has
$$
                 K(A_0)\le |A(2B)|/N\le 2\cdot25^d< e^W
$$
by (40) and $d\le W/10$.

Put $h=\lceil 2e^W\rceil$, which is less than $N/2$ for the parameters under consideration. Replace $h$ distinct points of $A_0\setminus F$, one at a time, by $t,2t,\ldots,ht$ for a positive integer $t>4B$. In the final set, the translates of the $N-h$ old points by the $h$ new ones are disjoint, giving doubling at least $h(N-h)/N>e^W$. At one replacement at most $N$ new sums can appear. The set just before the first strict crossing therefore has $e^W-1<K\le e^W$ and still contains $F$. This argument does not require monotonicity.

Finally the first term of the maximum in (34) follows by the same replacement argument on the initial interval of $N$ integers, protecting its first $\lfloor N/2\rfloor$ elements and applying Section 9.2 there. Choosing the better construction proves Theorem 11.

## 11. A bound in one number field

**Theorem 12.** Suppose the set $A$ in Theorem 1 lies in a number field of degree $d$. For every nonzero target and every real $P$ sufficiently large in terms of $k$, with $\ell=\log P$,
$$
 \log\max(1,r_k(\lambda;A))
    \le \frac{k\log k}{\ell}U
                + O_k\left(\frac{w\ell}{\log\ell}+\frac{dP}{\ell^2}\right).   \tag{41}
$$
In particular,
$$
 \log\max(1,r_k(\lambda;A))
 \ll_k \sqrt{\frac{Uw}{\log(2+U/w)}}+\frac{U}{\log(2+U/d)} .               \tag{42}
$$
Only the degree of a field containing the entire set occurs in this assertion.

For each sufficiently small fixed $\gamma>0$ and $K\le N^\gamma$, the exponent of $N$ in this upper bound is $O_k(\sqrt{\gamma/\log(2/\gamma)})$ for all large $N$ in any fixed field. On the other hand Theorem 11 with $W=\gamma U$ gives positive real algebraic integers with log multiplicity at least
$$
        \left(\frac{k\log k}{2\log(1/\gamma)}
                -O_k\left(\frac1{\log^2(1/\gamma)}\right)\right)\log N .    \tag{43}
$$
Thus allowing the degree to grow makes a difference even among positive real numbers. Here all constants in (42) are uniform in the field. The size threshold in the fixed-field consequence can depend on its degree.

### 11.1. An entropy test for translates

We return to (6)–(9), this time in the given field and with no specialization. Write $V$ for the noise called $X$ there. The signal $B$ has fixed nonzero product, $W=V+DB$ and $Y=(D,W)$. The inputs $B,V,D$ are independent, with $D$ uniform on $J,\ldots,2J-1$. Use
$$
             J=\lceil P^{2k+40}\rceil,\qquad a=\frac{\log k}{\ell}.
$$
We first allow any fixed $0<\sigma<1$ and take $C$ sufficiently large in terms of $k,\sigma$. Later we also vary $C$ with $\ell$.

For finite probability laws $\mu,\lambda$ on an additive group put $h^2(\mu,\lambda)=\sum_x(\sqrt{\mu(x)}-\sqrt{\lambda(x)})^2$. Suppose $\lambda$ is a mixture of translates of $\mu$ and a submixture of weight $\beta>0$, as a normalized law, has every atom at most $1/M$ where $M\ge1$. Then
$$
       H(\mu)\ge\log M-C_0(1+\log M)\beta^{-2} h^2(\mu,\lambda)            \tag{44}
$$
for an absolute constant $C_0$.

To prove this, write $\lambda=(1-\beta)\lambda_0+\beta\lambda_1$, where $\lambda_0$ is a mixture of translates and $\|\lambda_1\|_\infty\le1/M$. If $\beta=1$ take $\lambda_0=\mu$. Work on the finite union of the supports and, if necessary, extra zero-mass positions. Construct a probability law $\eta$ by $\eta_x=\min(M^{-1},c\mu_x)$ with $c\ge1$ chosen to make total mass one. If there are fewer than $M$ positive atoms, give each mass $1/M$ and distribute the rest on zero positions subject to the cap. If exactly $M$ are positive, we can choose $c$ large enough.

Set $f_x=(\mu_x-\eta_x)/(\mu_x+\eta_x)$ on the nonempty positions. In the first case extend it to zero positions by $(1-c)/(1+c)$, in the case of fewer than $M$ atoms by $-1$. Then $f$ is increasing as a function of $\mu_x$, bounded by one in absolute value, and constant at its minimum off the capped positions. Consequently
$$
           \sum f\lambda_0\le\sum f\mu,\qquad
           \sum f\lambda_1\le\sum f\eta .
$$
The first inequality is rearrangement, the second holds because $\eta$ fills every position above the minimum of $f$ to capacity. Write $\Delta=\sum f^2(\mu+\eta)=\sum f(\mu-\eta)$. We have
$$
 \beta\Delta\le\sum f(\mu-\lambda)
     \le h(\mu,\lambda)\big(2\sqrt{\Delta}+h(\mu,\lambda)\big)
$$
by Cauchy–Schwarz, writing $\sqrt\mu+\sqrt\lambda=2\sqrt\mu+(\sqrt\lambda-\sqrt\mu)$. Hence $\Delta\ll\beta^{-2}h^2(\mu,\lambda)$. Finally $\mu_x/\eta_x\le M$ on the support, so
$$
 \log M-H(\mu)\le D_{\rm KL}(\mu\Vert\eta)
        \ll(1+\log M)\Delta .
$$
The last estimate follows pointwise from $t\log t-t+1\ll(1+\log M)(t-1)^2/(t+1)$ for $0\le t\le M$, using $\log t\le t-1$ for $t\le2$ and the trivial bound for $t>2$. This proves (44).

Apply (44) as follows. On part $i$ of a label $Z$ of $B$, suppose $\pi_i$ is an additive projection with $\pi_i B=0$ there and use $A_i=\pi_i V$ in (9). Then $\mu=\mathcal L(\pi_i V)$ is the conditional law of $\pi_i W$ on that part. Let $\lambda$ be its unconditional law. If the order of $\pi_i B$ is at least $M_i$ on an event of probability at least $\beta$ and $1\le M_i\le J$, the mixture has a component of weight at least $\beta/2$ capped at $1/M_i$. Indeed for fixed $B$ of order $m\le J$ use the first $m\lfloor J/m\rfloor\ge J/2$ dilations. For larger order all dilations are distinct. Convolution with $\mu$ preserves the cap. Thus if the probability lower bound $\beta$ applies on every branch (possibly with different witness events), the cost of (9) is at most
$$
                   H(Z)-a\sum_i\Pr(Z=i)\log M_i                           \tag{45}
$$
for $C\ge C_0 a(1+\max_i\log M_i)\cdot4\beta^{-2}$. Here we used $h^2(\mu,\lambda)\le D_{\rm KL}(\mu\Vert\lambda)$ by Jensen, data processing, and the divergence formula for information summed over the branches. There is no exception for light parts and no rounding error.

One can also use repeated independent draws from the marginal law $\nu=\mathcal L(D\pi_i B)$. In (44) replace $\lambda=\mu*\nu$ by $\mu*\nu^{*t}$. The squared distance is at most $t^2 h^2(\mu,\mu*\nu)$, by the triangle inequality and contraction under convolution. The latter follows from Cauchy–Schwarz for the affinity $\sum_x\sqrt{\mu(x)\lambda(x)}$. Thus a capped component of mass $\alpha$ in the new mixture suffices for (45) when $C\ge C_0a(1+\max_i\log M_i)t^2/\alpha^2$. This comparison uses a single observation in (9).

### 11.2. The finite places

Suppose the signal vanishes under an additive projection $\pi$ except on an event of probability $\beta$, where $\pi B$ has order at least $P^\sigma$. For $\beta>0$ sufficiently small depending only on $k,\sigma$, split off that event. On its complement use $\pi V$ as the noise label. This costs at most zero.

Indeed positive cost would force $H(\pi V)<h_{\rm bin}(\beta)/(a(1-\beta))$ for binary entropy $h_{\rm bin}$. Let $A$ be the atoms of $\pi V$ of mass greater than $P^{-\sigma/2}$. Then $\Pr(\pi V\notin A)\ll_{k,\sigma}h_{\rm bin}(\beta)$ by Markov applied to the information. On the event, the conditional law of $\pi W$ hits $A$ with probability at most $|A|(P^{-\sigma}+1/J)=o(1)$ by the uniform dilation. Unconditionally $\pi W$ misses $A$ with probability at most $\beta+O_{k,\sigma}(h_{\rm bin}(\beta))$. As in (9), binary divergence now gives $I(Z;Y)\gg\beta\log(1/\beta)$ uniformly for sufficiently small $\beta$. This contradicts positive cost for $C$ sufficiently large. Fix a common constant $\delta>0$ so that all events of probability in $(0,\delta)$ admit this reduction.

Use the gaps of Section 3 with $z_i(b)=b_i$. Denote their sum by $d'=\nu(\Pi(B))-\sum_i m_i$ to allow unnormalized products. Only finitely many prime ideals have varying valuations on the original finite support.

Process all ideals of residue characteristic $p\ge P^\sigma$. At an ideal with varying list, peel off any minimum of probability below $\delta$ by the preceding argument using the projection of threshold one, with order $p$ on that minimum. If no such minimum occurs, write $e$ for the ramification index, $b_p=\lceil\log P/\log p\rceil$, and retain $d'$ for the gap sum. If $d'>ke(b_p-1)$ use the first qualifying coordinate with gap at least $e(b_p-1)+1$. The projection at this threshold vanishes on the branch. On the corresponding minimum it has order $p^{b_p}\ge P$. Thus this split costs at most zero by (45) with $M_i=P$ on every branch. After these splits every varying processed ideal has $p<P$ and $d'\le ke(b_p-1)$.

For $P^\sigma\le p<P$ continue at any varying ideal with rare reductions or with the first positive gap and $M_i=p$. The last split costs at most $a\log(P/p)$. The coordinate at its minimum has image of order $p$. Each use decreases the gap sum by at least one on every child. As $\sum_{\mathfrak p\mid p}e_{\mathfrak p}\le d$ and $b_p\le\lceil1/\sigma\rceil$, on any path the total charge is at most
$$
                O_{k,\sigma}\left(da\sum_{p<P}\log(P/p)\right)
                           = O_{k,\sigma}(dP/\ell^2).
$$
This last bound uses only the usual upper bound on the prime counting function. All the splits decrease the signal support. Indeed in a first-qualifying-coordinate split no single coordinate qualifies everywhere, as it attains its minimum. For (41) take $\sigma=1/2$.

### 11.3. The remaining places

At a leaf let $S$ be the set of prime ideals above $p<P^\sigma$, so $|S|\le d\,\pi(P^\sigma)$, where here $\pi(x)$ counts primes. Each coordinate has fixed valuation at every other finite place. For $h\ge2$ an integer and independent copies $B_1,\ldots,B_h$ of the current signal, we claim
$$
  H(B_1+\cdots+B_h)\ge hH(B)-O_k(h(|S|+d)\log(2h)).                       \tag{46}
$$
We use Chang's moment argument for the finite places, as in [18] (Proposition 6.1), together with bins at infinity. Work on the dual torus of the group generated by the finite support and put $F=\sum_b c_b\chi_b$, $c_b\ge0$, where $\chi_b$ is its character at $b$. For any valuation in $S$ and coordinate, partition the frequencies into classes according to that valuation. In the expansion of the integral of $|F|^{2h}$ only equalities of two $h$-fold sums contribute. In such an equality the minimum valuation occurs at least twice. Summing over the pair of positions and its common class $i$, and dropping the remaining restrictions, gives by Hölder
$$
               \|F\|_{2h}^{2h}\le
        \binom{2h}{2}\sum_i\|F_i\|_{2h}^2\|F\|_{2h}^{2h-2}.
$$
Here $F_i$ denotes the restriction of $F$ to class $i$. Dropping restrictions is valid since each surviving term is nonnegative after integration.

At an infinite embedding partition by the bin of the modulus of this coordinate, using powers of $2h$. In a contributing equality the two largest moduli differ by a factor at most $2h-1$, so the corresponding bins differ by at most one. The same argument gives the last inequality with an extra factor three by $2uv\le u^2+v^2$. Iterate these inequalities in squared-norm form through every coordinate, relevant ideal and embedding. In each final part, divide each coordinate by a fixed reference value in that part. The ratios are algebraic units with all conjugate moduli at most $2h$. Algebraic integers are separated by at least one in the sup norm in the embedding space, by the norm of their difference. Hence there are at most $(1+4h)^{kd}$ points per part by packing. Cauchy–Schwarz there gives
$$
                  \|F\|_{2h}^{2h}\le
             (2h)^{O_k(h(|S|+d))}\left(\sum_b c_b^2\right)^h .
$$
Set $c_b=\sqrt{\Pr(B=b)}$. For $T=B_1+\cdots+B_h$ write $q_x=\Pr(T=x)$ and $s_x$ for the sum of square roots of tuple probabilities over tuples with sum $x$. Orthogonality gives $\sum s_x^2=\|F\|_{2h}^{2h}$. Jensen applied conditionally at each $x$ gives $H(B_1,\ldots,B_h\mid T=x)\le 2\log(s_x/\sqrt{q_x})$, and averaging with another application of Jensen gives the upper bound $\log\sum s_x^2$ for the conditional entropy. This proves (46).

For each fixed nonzero integer $j$, the chain rule and data processing give
$$
 H(T)\le H(V+jT)\le H(V)+h\big(H(V+jB)-H(V)\big).
$$
Indeed the entropy increment from adding the next copy is a mutual information, which only decreases on adding the preceding independent noise terms. Average over $j$ in the dilation interval. Taking $h=\lceil1/a\rceil$ and using (46) yields
$$
         H(B)-aH(V)-CI(B;Y)\ll_k (|S|+d)\log(2\ell)
$$
for every leaf, since $C\ge1$. This is negligible in comparison with the medium-prime bound. For $\sigma=1/2$ the initial $H(B)$ is therefore at most $aH(V)+CI(B;Y)+O_k(dP/\ell^2)$.

### 11.4. Averaging the dilations

An application of (20) with $V$ uniform on $A^k$ would cost $O_k(Cw\ell)$. To gain a logarithm we allow the noise to include earlier dilates. We give the argument also for $1\le C\le\ell^{30}$, for use in Section 12.

Let $B$ be uniform on the nonempty product fibre in $A^k$. Use independent copies $B_i,D_i$ of the two respective variables, all independent of $V_0$, uniform on $A^k$. Put
$$
    m=\lceil C\ell\rceil,\qquad
    V_i=V_0+\sum_{j=1}^iD_jB_j,\qquad H_i=H(V_i\mid D_1,\ldots,D_i).
$$
Theorem 3 of Bush and Zhao [13], applied to each coordinate at fixed dilations, gives
$$
             kU=H_0\le H_i\le H_m\le
                       kU+O_k\left(\frac{mw\ell}{\log\ell}\right).
$$
Indeed there are $m+1$ nonzero coefficients including 1, each at most $2^r$ with $r=\lceil\log(2J)/\log 2\rceil$. The minimum of $r+1,m+1$ is larger than ten times the squared logarithm of their maximum for all large $\ell$. The theorem bounds the cardinality of the sum of dilates by $N K^{7r(m+1)/\log(r+m+1)}$. Monotonicity of $H_i$ follows by conditioning on the added summand.

Choose $i$ with $H_i-H_{i-1}\le(H_m-H_0)/m$. Apply the functional bound with noise $V_{i-1}$ conditional on fixed past dilations, then average. Independence is preserved and the mean information is exactly $H_i-H_{i-1}$ by (6). Thus the cost of the two terms together satisfies
$$
           a H_{i-1}+ C(H_i-H_{i-1})
                  \le akU+O_k(Cw\ell/\log\ell).                            \tag{47}
$$
The constant choice of $C$ for $\sigma=1/2$ proves (41). Take
$$
       \ell=\min\left(\log(U/d),\sqrt{(U/w)\log(2+U/w)}\right)
$$
when the minimum is large. Then $dP\le U$ and $w\ell/\log\ell\ll\sqrt{Uw/\log(2+U/w)}$ by monotonicity at large $\ell$. If the minimum is bounded above, either $U/d$ or $U/w$ is bounded above and (42) follows from the trivial bound. This completes the proof.

## 12. The ordinary divisor function for rational inputs

Write $d_k(m)$ for the number of ordered factorizations of the positive integer $m$ into $k$ positive integers. Put
$$
 \begin{aligned}
    \mathcal D_k(R)&=\max_{1\le m\le R}d_k(m),\qquad
         c_k(j)=d_k(p^j)=\binom{j+k-1}{k-1},\\
    \Psi_k(s)&=\sum_p \max_{j\ge0}\big(\log c_k(j)-sj\log p\big)
                                                          \quad (s>0).
 \end{aligned}
$$
The sum is over rational primes and the maximum is over nonnegative integers. Only primes $p<k^{1/s}$ contribute.

**Theorem 13.** For $A\subset\mathbb Q$ with the parameters of Theorem 1, put $R=\log(3+U)$. Uniformly for $\lambda\ne0$,
$$
      \log\max(1,r_k(\lambda;A))\le\log\mathcal D_k(N^k)
                              +O_k\left(\frac{wR^3}{\log R}\right).       \tag{48}
$$
For each $0<\epsilon<1$ the error can also be taken to be $O_{k,\epsilon}(wR/\log R+U^\epsilon)$.

If a rational affine map $f$ takes an integer box $E$ of $M$ points, with $b$ nonconstant sides, into $\mathbb Q^k$, then
$$
              |\{v\in f(E):\Pi(v)=\lambda\}|
                       \le\exp(O_k(1+b))\mathcal D_k(M).                   \tag{49}
$$
All assertions concern nonzero products. In particular for bounded doubling in $\mathbb Q$ we have $r_k(\lambda;A)\ll_{k,K}\mathcal D_k(N^k)$.

The main issue is that rational linear relations between the coordinates can reduce the size of a joint projection of the noise. We show that they also restrict the possible valuations. An antichain inequality compares the two effects.

### 12.1. The choice of split parameters

Keep $P,\ell,J,a$ and the independent inputs of Section 11, here in $\mathbb Q^k$. We will prove
$$
 H(B)\le aH(V)+C I(B;D,V+DB)+\Psi_k(a)+E_0 .                             \tag{50}
$$
We process primes $p\ge p_0$ by splitting, with a rare-event threshold $\delta$. We use three choices. Constants denoted by $C_*$ below are sufficiently large, depending only on $k$ and, in the first case, $\epsilon$.
$$
 \begin{array}{c|c|c|c}
      p_0&\delta&C&E_0\\ \hline
      P^{\epsilon/2}&\delta_{k,\epsilon}& C_*&
                  O_{k,\epsilon}(P^{\epsilon/2}\log(2\ell))\\
      \ell&c/\ell&C_*\ell^2&O_k(\ell)\\
      2&\ell^{-4}&\ell^{30}&O_k(1)
 \end{array}
$$
For a projection under which the signal vanishes except on an event of probability $0<\beta<\delta$, with order at least $p$ there, we split off that event as in Section 11.2. This has nonpositive cost in the first row by that section, taking $\sigma=\epsilon/2$ and the corresponding small constant $\delta_{k,\epsilon}$. In the third row Section 3.1 applies unchanged, since the dilation length has only increased and at least a third of the dilations avoid any given order of at least two.

Here are the details for the middle row. Take $c=\min(1,(\log k)/1000)$. Write $Z$ for the binary label and $\pi$ for the projection. Positive cost would give
$$
      H(\pi V)<\frac{\ell h_{\rm bin}(\beta)}{(1-\beta)\log k},
           \qquad C I(Z;Y)<h_{\rm bin}(\beta).
$$
For $\beta<\ell^{-2}$ the first bound is at most $\beta^{1/3}$ eventually, since $\ell\beta^{2/3}\log(e/\beta)=o(1)$ uniformly. A largest atom of $\pi V$ has mass at least $1-\beta^{1/3}$. The unconditional probability that $\pi W$ misses this atom is at most $2\beta^{1/3}$. On the exceptional event the miss probability is at least $1-1/p-1/J$, by averaging at each fixed input pair. Binary divergence gives $I(Z;Y)\gg\beta\log(1/\beta)$.

For $\ell^{-2}\le\beta<c/\ell$ the noise entropy bound is at most $(3c/\log k)\log\ell$ eventually. The set of atoms of mass greater than $\ell^{-1/2}$ misses at most $6c/\log k$ of the noise by Markov. On the exceptional event $\pi W$ hits this set with probability at most $\sqrt\ell(1/p+1/J)=o(1)$, and unconditionally misses it with probability at most $\delta+6c/\log k$. Thus $I(Z;Y)\gg\beta$ while $h_{\rm bin}(\beta)\le\beta(1+2\log\ell)$. Both cases contradict the second bound.

For all three choices apply the first stage of Section 11.2 at every processed prime with gap sum $d>k(b_p-1)$, where $b_p=\lceil\ell/\log p\rceil$. Here the ramification index is one. After the rare minima test we can use (45) at threshold $b_p$, since $C$ is at least a sufficiently large multiple of $\delta^{-2}$. Hence this reduction still has nonpositive cost. At the remaining varying processed primes,
$$
                         p<P,\qquad 1\le d\le k(b_p-1),\qquad p^d<P^k .
$$
### 12.2. Simultaneous cuts

At one such prime scale each coordinate by $p^{-m_i}$, placing the signal in $\mathbb Z_{(p)}^k$, where $\mathbb Z_{(p)}$ consists of the rationals integral at $p$. Write $b$ for the reduction of the signal modulo $p^d$ and $L$ for the subgroup generated by its support in $G=(\mathbb Z/p^d\mathbb Z)^k$. All reductions act on the noise as well, via the same scaling and the additive quotient of $\mathbb Q^k$ by $p^d\mathbb Z_{(p)}^k$, which contains $G$ as a subgroup. Integrality of the noise is unnecessary.

If a proper subgroup $L'<L$ misses a probability below $\delta$, that probability is positive. Project further modulo $L'$ and use the rare-event split of Section 12.1, since the order off $L'$ is at least $p$. Restart at this prime with the new minima on both children. The support strictly decreases.

Otherwise split by the entire vector $u$ of gaps, retaining every occurring value. Put
$$
    L_u=\{z\in L:z_i\equiv0\bmod p^{u_i}\ \text{for all }i\},
                \qquad [L:L_u]=p^{t(u)}.
$$
The noise label is the joint projection $\pi_u V$ at these cuts after scaling. It is recoverable on this part. The signal projects to zero there.

We claim the split has cost at most
$$
                        H(u)-a\sum_u\Pr(u)\,t(u)\log p.                    \tag{51}
$$
The dimension of $L/pL$ over $\mathbb F_p$ is at most $k$, since $|L/pL|=|L[p]|\le p^k$ by counting the kernel of multiplication by $p$. Spanning this quotient suffices to generate $L$. Indeed $L=L'+pL$ implies $L=L'+p^jL$ for every positive $j$, and $p^dL=0$.

Take $k$ blocks each of $\lceil\log(4k)/\delta\rceil$ independent draws of $b$. While the span modulo $pL$ is proper, its preimage is proper and a block fails to enlarge it with conditional probability at most $1/(4k)$. Hence the $t=O_k(1/\delta)$ draws generate $L$ with probability at least $3/4$. In each of $t$ independent dilations use the longest initial segment of length divisible by $p^d$. All these events occur together with probability at least $1-tp^d/J=1-o(1)$, independently of the draws.

Given a generating list and these segments, the sum of the dilated residues is uniform on $L$, by surjectivity of the coefficient map. Its image under the cuts is uniform on a group of order $p^{t(u)}$. Thus in the repeated-convolution test of Section 11.1 we have mass at least $1/2$ capped at $p^{-t(u)}$. Since $t(u)\le\sum u_i=d$ and $d\log p<k\ell$, the needed coefficient is $O_k(\delta^{-2})$. This proves (51).

### 12.3. Compressing successive cuts

To each occurring $u$ associate $w(u)\in\mathbb Z_{\ge0}^k$. Starting at $L$, impose the cuts in coordinate order. Before cut $i$, let the projection of the current subgroup to coordinate $i$ be the multiples of $p^{h_i}$, with $h_i=d$ for the zero projection. Put $w_i(u)=(u_i-h_i)_+$. The index of cut $i$ is $p^{w_i(u)}$ and its effective threshold is $h_i+w_i(u)$. Thus $|w(u)|_1=t(u)$.

If $w(u)\le w(v)$ componentwise, the successive subgroups for $u$ contain the corresponding ones for $v$. Indeed inclusion before a step implies $h_i(u)\le h_i(v)$, hence the same ordering of the effective thresholds and inclusion after the step. Consequently $L_u\supseteq L_v$. A representative in $L$ of gap vector $v$ belongs to $L_v$, forcing $v_i\ge u_i$ for every $i$. Since both sums are $d$, we have $u=v$. This proves that the compressed vectors are distinct and form an antichain.

One can also define $w_i$ by counting the distinct valuation levels below $u_i$ attained just before that cut, with valuations capped at $d$. This gives the same number. Each such level costs an index at least $p$, since the first $p$ multiples of a witness occupy different cosets after passing to the next level. Under inclusion all levels attained in the smaller subgroup occur in the larger one. If the claimed inclusion failed after a step, a witness in the smaller subgroup would supply a level below $u_i$ in the larger subgroup in addition to all the counted levels below $v_i$ in the smaller one. This would give $w_i(u)>w_i(v)$. This proof by levels is the one used in the Lean supplement.

For an antichain in $\mathbb Z_{\ge0}^k$ one has
$$
                     \sum_{u}\frac1{c_k(t(u))}\le1 .
$$
For completeness start at zero and, from $w$ of sum $j$, increment coordinate $i$ with probability $(w_i+1)/(j+k)$. The state is uniform at each level by induction, since the total incoming probability at $w'$ of sum $j+1$ is $(j+1)/((j+k)c_k(j))=1/c_k(j+1)$. An increasing path visits at most one of the compressed vectors. Equivalently one may start at $x$ and use the hitting probability of $y$,
$$
          \frac{\prod_i\binom{y_i}{x_i}}{\binom{|y|_1+k-1}{|x|_1+k-1}}
                    \quad(x\le y),
$$
and zero otherwise. The formula follows by summing over all orders of the increments, and is used for finite induction in the supplement. It follows that
$$
            \sum_{u}p^{-a t(u)}
                         \le\max_{j\ge0} c_k(j)p^{-a j}.
$$
For the distribution $q$ on the occurring labels, the log-sum inequality now gives
$$
               H(q)-a\sum_u q_u t(u)\log p
               \le\log\left(\sum_{u}p^{-a t(u)}\right).
$$
Consequently the cost in (51) is at most $\max_j(\log c_k(j)-aj\log p)$. The valuations are now fixed at that prime. Thus each prime can incur such a charge at most once on a path.

At a leaf use Section 11.3 for the primes below $p_0$, with the terminal loss $O_k((1+\pi(p_0))\log(2\ell))$. In the second row of Section 12.1 this is $O_k(\ell)$ by the prime counting bound. In the third row all valuations are fixed, so the signal has at most $2^k$ possible sign patterns and no other freedom. This gives the bounded error in that row and proves (50).

### 12.4. The fractional threshold

Regard each copy $j\ge1$ of a prime $p$ as an item of value $v_j=\log(1+(k-1)/j)$ and cost $\log p$. Use decreasing order of $v_j/\log p$, breaking ties arbitrarily. This is locally finite above any positive ratio. For a large cost budget $T$, take the initial segment, using a fraction of the last item as necessary. Let $a$ be the ratio at the cutoff, with the next item used to specify it if the cutoff is exact. Its total value satisfies
$$
        \log\mathcal D_k(e^T)\le aT+\Psi_k(a)
                           \le\log\mathcal D_k(e^T)+\log k.                \tag{52}
$$
Indeed $\Psi_k(a)$ sums the positive differences $v_j-a\log p$, giving the first inequality and the fractional value. Dropping the last fraction gives a valid integer since copies are in increasing index order for each prime. This proves the second inequality.

Putting $P=\exp((\log k)/a)$, we have $P\sim T$. The first copies are those with $p<P$ up to one boundary ambiguity. Further copies have $p\le P^\alpha$, where $\alpha=\log((k+1)/2)/\log k<1$, with $O_k(\log P)$ copies per prime by the bound $v_j\le(k-1)/j$. They cost $O_k(P^\alpha\log^2P)$. The assertion follows by the prime number theorem.

Take $T=kU$. Apply (50) with each of the first two parameter choices, using (47). Since $P\sim kU$, (52) proves (48) and its stated alternative, after enlarging constants for bounded sizes.

For (49) take $T=\log M$ and use the last parameter choice. Translate the box to start at zero, adjusting the affine constant, and take $B$ uniform on a nonempty image fibre with a chosen representative per value. Use the linear part of $f$ on independent uniform noise from the box enlarged in each nonconstant side by an integer factor $H=\lceil P^{2k+50}\rceil$. The noise entropy is at most $T+b\log H$. Adding a dilated representative at the source increases the available box size by a factor at most $(1+2J/H)^b$. As in Section 5.3, data processing bounds the information by $O(bJ/H)$. Its product by $C$ is $O_k(b)$ and $ab\log H=O_k(b)$. Thus (52) proves (49), also for small $M$ by increasing the constant.

Finally clear denominators and apply the fixed-doubling Freiman theorem in the integers, in the progression form used in [1]. The set lies in a progression of rank $O_K(1)$ and box size $O_K(N)$. Use its $k$-fold Cartesian power in (49). Enlarging $N^k$ by a bounded factor increases the log maximum by at most $O_{k,K}(1)$, by using the same upper supporting line of (52) at the increased budget. This finishes the proof of Theorem 13.

## 13. Inverse divisor functions and two families of walks

We now determine the loss inside the bounded term of the walk exponent for two families. The finite-place inequality gives a common first approximation. To improve it we pass from a large atom to a lattice of controlled area. A congruence argument and a divisor concentration bound will give the remaining terms.

Fix a positive squarefree $D_0$ and write $K=\mathbb Q(\sqrt{-D_0})$ in its complex embedding. Consider
$$
    U_K=\{z\in K:z\bar z=1\},\qquad
    U_{\rm rat}=\{(x,x^{-1}):x\in\mathbb Q,\ x>0\}.
$$
For $U_K$ let $\mathcal P$ consist of the rational primes splitting in $K$, and for $U_{\rm rat}$ take all primes. Put
$$
 m_{\mathcal P}(u)=\min\{m\ge1:\ p\mid m\Rightarrow p\in\mathcal P,\
                                      \tau(m)\ge u\}
$$
for the ordinary divisor count $\tau=d_2$. Write $X=\log n$, $Y=\log X$, $Z=\log Y$. All estimates involving $K$ below are for a fixed field.

For either family let $\rho(n)$ be the largest atom among $n$ distinct steps and let $R(n)$ be the largest return probability with $n$ pairwise nonparallel steps. Call a size admissible for return if $R(n)>0$. For the imaginary quadratic case let $g_K$ be the order of the subgroup of squares in the ideal class group. Put $b_K=|\mathcal O_K^\times|$ for the atom problem and $b_K=|\mathcal O_K^\times|/2$ for the return problem.

**Theorem 14.** For $p(n)=\rho(n)$, or $p(n)=R(n)$ at admissible sizes, we have
$$
    -\log p(n)=X+\log m_{\mathcal P}(n)+\frac{\Theta}{a}+o(Y),            \tag{53}
$$
where the parameters, with $\delta$ the prime density, are given by
$$
 \begin{aligned}
        a^{-1}&=\frac{Y+Z-\log(\delta\log 2)}{\log 2},\\
   (\delta,\Theta)&=
   \begin{cases}
      (1/2,\log(g_K/b_K)) & \text{for }U_K,\\
      (1,Y/2+1+\tfrac12\log(\pi\log 2/2)) & \text{for }U_{\rm rat}.
   \end{cases}
 \end{aligned}
$$
Equivalently, $-\log p(n)=X+\log m_{\mathcal P}(ne^\Theta)+o(Y)$. In particular for the rational hyperbola,
$$
 -\log p(n)=X+\log m_{\mathcal P}(n)
            +\frac{Y^2+YZ+(2+\log(\pi/2))Y}{2\log 2}+o(Y).
$$
All sufficiently large even sizes are admissible. All sufficiently large odd sizes are admissible for $U_{\rm rat}$, and for $U_K$ when $D_0\equiv3\bmod4$. No odd size is admissible for $U_K$ otherwise. The atom estimate has no parity restriction. A common rotation of $U_K$ makes no difference.

In both cases
$$
  \lim_{n\to\infty}\left(\frac{(-\log p(n))\log 2}{X}-Y-Z\right)
                  =\log 2-1-\log(\delta\log 2),                           \tag{54}
$$
with the limit along admissible sizes in the return problem. This does not determine the constant for unrestricted planar directions.

### 13.1. The fractional inverse

Order copies of the primes in $\mathcal P$ as in Section 12.4 with $k=2$ and stop at total value $X$, using a fraction of the last item if necessary. From now on replace $a$ by the exact ratio at the threshold, writing $P=\exp((\log 2)/a)$. Put
$$
 \Psi(a)=\sum_{p\in\mathcal P}\max_{j\ge0}(\log(j+1)-aj\log p),
                 \qquad L_*=\frac{X-\Psi(a)}a .
$$
The fractional cost is $L_*$. By the prime number theorem in fixed progressions $\mathcal P$ has counting function asymptotic to $\delta u/\log u$. Indeed splitting is determined by the quadratic character of the field discriminant, apart from the finitely many ramified primes. First copies extend to $P$ up to one boundary ambiguity. Higher copies have $p\le P^\alpha$ with $\alpha=\log(3/2)/\log2<1$ and contribute $O(P^\alpha\log^2 P)$ in cost or value. Hence
$$
       P\sim\frac{XY}{\delta\log2}.
$$
In particular the exact $1/a$ differs from the expression in Theorem 14 by $o(1)$, harmless in (53). The fractional cost differs from the log product of the first $\lceil X/\log 2\rceil$ primes of $\mathcal P$ by $O_K(P^\alpha\log^3P+\log P)=o(X)$, by moving $O(P^\alpha\log^2 P+1)$ first copies. As in (30) this gives
$$
       L_*=\frac X{\log2}\big(Y+Z-1-\log(\delta\log 2)+o(1)\big),
$$
which will give (54).

We need accuracy beyond simply rounding up the last item. Uniformly for $q=O(Y)$ we have
$$
               \log m_{\mathcal P}(ne^q)=L_*+q/a+o(Y).                    \tag{55}
$$
The lower bound without error follows from the supporting line of slope $a$. For the upper bound, the fractional budget at value $X+q$ differs from $L_*$ by $q/a+o(Y)$, because the inverse slopes throughout this interval differ from $1/a$ by $o(1)$ by the same prime count. It remains to lose $o(Y)$ in the integer rounding at the new target.

Call the new threshold $P'$, and let $r\in[0,1]$ be the value still needed after whole items, divided by $\log 2$. For fixed $\epsilon>0$ choose bounded integers $b\ge1,c\ge0$ with
$$
                  r<b\alpha-c<r+\epsilon .
$$
This is possible by irrationality of $\alpha$ and density modulo one, using a finite subcover of $[0,1]$ for uniform bounds. Irrationality follows by unique factorization. Delete first copies at $c$ distinct primes of $\mathcal P$ in $[P'/2,3P'/4]$ and add second copies at $b$ such primes in $[2(P')^\alpha,3(P')^\alpha]$. The prime number theorem supplies the choices. In both intervals exactly the first copies were present. We gain $(b\alpha-c)\log 2$ in value at cost $(b\alpha-c)\log P'+O_\epsilon(1)$. This suffices after letting $\epsilon$ tend to zero. The proof also covers real thresholds $ne^q$ without any convention about integer rounding.

### 13.2. A lower bound for short sumsets

For either family and any subset $A$ of size between $n/2$ and $n$, put $j=\lfloor X^{80}\rfloor$. Then
$$
                         \log|\Sigma_j(A)|\ge L_*-O(Y).                  \tag{56}
$$
We can assume $\log|\Sigma_j(A)|=O(XY)$.

Use the third row of Section 12.1 with $k=2$, $\ell=\log P$, $J=\lceil P^{44}\rceil$ and $C=\ell^{30}$. For the hyperbola (50) gives
$$
             H(B)\le aH(V)+C I(B;D,V+DB)+\Psi(a)+O(1).                  \tag{57}
$$
We prove the same for $U_K$, using the map $z\mapsto(z,\bar z)$ and noise in this rational linear space. At a nonsplit prime conjugation fixes the place, so the two valuations are zero. For a split prime use one of its two places since the other interchanges the two coordinates. Their valuations are $u,-u$. The gap sum $d=\max u-\min u$ gives pairs of gaps $i,d-i$. The ramification index is one.

Use the rare minima and large gap reductions in Section 12.1. At each remaining varying split prime $p$ we have $p^d<P^2$. If either extreme of the current $u$ is rare, split it off as before. Otherwise split by all occurring pairs $i,d-i$ and use the two joint cuts with those gaps as in Section 12.2. On each branch the projected signal vanishes. At the left extreme its projection lies on the first axis and has order $p^i$. At the right extreme it lies on the second axis and has order $p^{d-i}$. This includes a trivial axis at the endpoints.

Use two independent draws in the convolution test of Section 11.1. With probability at least $\ell^{-8}$ they have these two extremes in the indicated order. For each dilation use the initial segment of length a multiple of the corresponding order, retaining at least half the mass. Given the draws and the segments, the shift is uniform on a subgroup of order $p^d$, since the axes intersect trivially. Hence a component of mass at least $\ell^{-8}/4$ has cap $p^{-d}$. The required coefficient in (45) is $O(\ell^{16})$. The cost is at most $\log(d+1)-ad\log p$, and this prime then has fixed valuations. At a leaf quotients of surviving elements are units in the imaginary quadratic field, giving at most six possibilities. This proves (57).

Telescope as in Section 8.2 to find $1\le i\le j-2J$ such that $\log|\Sigma_{i+2J}(A)|-\log|\Sigma_i(A)|\ll XYJ/j$. Take $B$ uniform on $A$ and $V$ uniform on $\Sigma_i(A)$. By (6) the information term including $C$ is $o(1)$. Thus (57) gives (56).

### 13.3. From a large atom to an area bound

Let $\Lambda(A)$ be the integer span of $A$, and define
$$
             V(A)=\frac{\max_{u,v\in A}|\det(u,v)|}
                                    {\operatorname{covol}\Lambda(A)} .
$$
When $|A|>2$ this is a positive integer. In either family $A$ spans the plane over the reals and is contained in a lattice, by clearing rational coordinates in a fixed real basis.

For any list subject to the corresponding restrictions let $\rho$ be its largest atom. A return probability is at most this atom. To bound either probability from above we may restrict attention to lists satisfying
$$
                -\log\rho\le X+L_*+\Theta/a+Y .
$$
Outside this range the required upper bound already holds. Inside it we show that on some subset $A$ of size $(1-o(1))n$ we have
$$
                     -\log\rho\ge X+\log V(A)-o(Y).                     \tag{58}
$$
We use a level choice in the proof of Lemma 8. If $F$ is the sum of squared circle distances there and $E_t=\{F\le t\}$, then
$$
                 \rho\le\int_0^\infty 2e^{-2t}|E_t|\,dt .
$$
Some $t\ge1$ satisfies $|E_t|\gg\rho e^t$. Indeed the part below one is at most $|E_1|$ and the rest is at most $2e^{-1}\sup_{t\ge1}e^{-t}|E_t|$. Necessarily $t=O(XY)$. As in Lemma 8 take $h=\lfloor n/Y\rfloor$, to obtain $A$ with $|A|\ge n-h$ and
$$
          |\Sigma_m(A)|\ll e^{-t}/\rho,\qquad
          m=\left\lfloor\frac1{20}\sqrt{h/t}\right\rfloor .
$$
Let $\Lambda_0$ be generated by two members of $A$ attaining the largest absolute determinant. The finite quotient $G=\Lambda(A)/\Lambda_0$ has order $V(A)$. Write $S_i$ for the image of $\Sigma_i(A)$ in $G$. For the length $j$ in (56),
$$
       \log|S_j|\ge L_*-O(Y),\qquad
       |S_{\lfloor m/2\rfloor}|\ll e^{-t}/(\rho m^2).
$$
Indeed by Cramer's rule every member of $A$ has coordinates in $[-1,1]$ in this basis. Each coset contains at most $(2j+1)^2$ sums of length at most $j$. For the second bound add the two basis members with independent multiplicities between zero and $\lfloor m/4\rfloor$ to one representative of each coset reached by length $\lfloor m/2\rfloor$.

We claim $S_{\lfloor m/2\rfloor}=G$. Otherwise put $s=\lfloor m/(2j)\rfloor$. Then $sS_j\ne G$. For the stabilizer $H$ of $sS_j$ Kneser's addition theorem [19] gives
$$
       |sS_j|\ge s|S_j+H|-(s-1)|H|\ge s|S_j|/2.
$$
For the first inequality one can apply the two-set theorem repeatedly in the quotient by $H$, since any period of an intermediate sum is a period of the final sum. The second holds because $S_j$ contains zero and generates $G$, hence meets at least two $H$-cosets. But $\log s=X/2-O(Y)$, whereas the upper bound for $\log|S_{\lfloor m/2\rfloor}|$ is $L_*+O(Y^2)$. This contradiction proves the claim. Thus
$$
            \rho V(A)\ll e^{-t}/m^2\ll Yt e^{-t}/n ,
$$
giving (58).

## 14. Lattice indices and the number of directions

We prove the estimate needed in (58). For either family, with the corresponding restrictions on parallel pairs, if $|A|=(1-o(1))n$ then
$$
                   \log V(A)\ge L_*+\Theta/a-o(Y).                        \tag{59}
$$
Throughout we may assume $T=\log V(A)\le L_*+\Theta/a+C Y$, for any fixed positive $C$, so $T=O(XY)$. The structural conclusions below hold throughout this wider range with constants allowed to depend on $C$.

### 14.1. Valuation patterns and determinants

We will apply the following argument both to $A$ and to sublists $A'$ of size $n'$ with $\log n'\ge X-O(Y)$. Write $T'=\log V(A')$, so $T'\le T$. A determinant divided by the covolume of the generated lattice will be called normalized. It is an integer, unchanged up to sign by applying the same real linear isomorphism to the whole list.

For $U_{\rm rat}$ rescale each axis separately so that the points in $A'$ become positive integer pairs $(u,v)$ with the gcd in each coordinate equal to one. The product $uv=M$ is constant. Take $\Omega=\mathbb Z^2$. For $U_K$ let $\Omega$ be the fractional ideal generated by the elements of $A'$. At each split prime $p$ the valuations in the two places are a pair $w,-w$. The exponents of $\Omega$ are the two minima, summing to $-d_p$ where $d_p=\max w-\min w$. All other valuations vanish. Then
$$
              \mathrm N\Omega=1/M,\qquad M=\prod_{p\in\mathcal P}p^{d_p}.
$$
In the rational case also put $d_p=\operatorname{ord}_p M$. In either case let $J_0$ be the index in $\Omega$ of the integer lattice generated by the points, in the new coordinates when a rescaling has been used.

For each $p\mid M$ the local coordinate valuations after subtracting the two minima are $i_p,d_p-i_p$. The two extremes occur. In the rational case the points span both axes modulo $p$, so $J_0$ is coprime to $p$. This also holds in the quadratic case. Indeed in the two factors of $\mathcal O_K\otimes\mathbb Z_p=\mathbb Z_p\times\mathbb Z_p$ scale by the two powers of $p$ corresponding to the minima to identify $\Omega\otimes\mathbb Z_p$ with $\mathbb Z_p^2$. The extreme points again span modulo $p$. In particular
$$
              (J_0,M)=1,\qquad
          p^{\,d_p-|i_p-i'_p|}\ \text{divides the normalized determinant} \tag{60}
$$
for any two points with first labels $i_p,i'_p$. This follows from the two terms of the local determinant. A basis change over $\mathbb Z_p$ only multiplies it by a unit. The full set of first labels determines a point up to a unit, with no ambiguity in the positive rational case.

### 14.2. Truncation in order of increasing efficiency

Put $c_p=d_p\log p$ and $v_p^*=\log(d_p+1)$ for $p\mid M$. We have $c_p\le T'$. Otherwise equal labels imply parallel points by (60), and distinct labels differ by at least $d_p-T'/\log p$. At least $n'/2$ distinct labels then occur. Using just three of them gives $d_p\le 2T'/\log p$, incompatible with $d_p+1\ge n'/2$. Thus $v_p^*=O(Y)$.

Order the primes of $M$ by increasing ratio $v_p^*/c_p$. If the sum of the costs exceeds $T'$, let $F$ end at the first prime where its cost $T_F$ strictly exceeds $T'$. Otherwise take all primes. In the crossing case, two points with identical labels on $F$ have normalized determinant divisible by $\prod_{p\in F}p^{d_p}>e^{T'}$, so they are parallel. Thus in either case
$$
              \log n'\le\sum_{p\in F}v_p^*+O(1).
$$
For any set $E$ of these primes put
$$
       \Delta(E)=\Psi(a)-\sum_{p\in E}(v_p^*-ac_p).
$$
This is a sum of nonnegative deficits, with exponent zero used outside $E$. We claim
$$
  T_F\le T'+O(Y),\quad
  \Delta=\Delta(F)=O(Y),\quad
  \sum_{p\mid M,\,p\notin F}c_p\ll (Y/\log Y)\Delta.                       \tag{61}
$$
With no crossing these follow from $\log n'\ge X-O(Y)$ and $aT'+\Psi(a)\le X+O(Y)$. With a crossing remove its last prime $p_*$ to form $E$. Since $v_{p_*}^*=O(Y)$ and $T_E\le T'$, the same comparison gives $\Delta(E)=O(Y)$.

Among the primes of $\mathcal P$ between $Y^2$ and $2Y^2$, at least one has deficit at most one for $E$, by the prime number theorem in fixed progressions. Write $t=a\log p\asymp(\log Y)/Y$ there. At deficit at most one the chosen exponent $d$ satisfies $d+1\asymp1/t$. Indeed
$$
      \log(d+1)-td=\log(1/t)+t+\log(t(d+1))-t(d+1),
$$
and the last two terms have bounded maximum attained to within a constant near $t(d+1)=1$. Thus this prime lies in $E$, with ratio $v_p^*/c_p\gg(\log Y)/Y$.

Consequently the crossing prime and all omitted primes have ratios at least a constant times $(\log Y)/Y$. In particular $c_{p_*}\ll(Y/\log Y)\log(d_{p_*}+1)$. Since $c_{p_*}\ge d_{p_*}\log 2$ and the log factor is initially $O(Y)$, this first gives $d_{p_*}=O(Y^2)$, then $c_{p_*}=O(Y)$. Hence $T_F\le T'+O(Y)$ and $\Delta=O(Y)$. Each omitted prime contributes at least $v_p^*-ac_p\gg c_p(\log Y)/Y$ to $\Delta$, proving (61).

### 14.3. The width on the hyperbola

For $U_{\rm rat}$ put $S=\max_A\log x-\min_A\log x$. The absolute determinant of two points with log difference $s$ before rescaling is $2\sinh |s|$. Two consecutive values differ by at most $S/2$, so $V(A)\ge\sinh S/\sinh(S/2)\ge e^{S/2}$ and $S\le 2T$.

Partition the range into $\lceil S/Y\rceil$ intervals of width at most $Y$. Take the most populated as $A'$, so $n'\ge |A|/(1+S/Y)$ and $\log n'\ge X-O(Y)$. Since the covolume can only increase on restricting the list,
$$
                  T'\le T-S+Y+O(1).
$$
This follows by the ratio of the hyperbolic sines for $S\ge Y$, and from $T'\le T$ otherwise.

At primes $P/3<p<P/2$ the maximizing exponent in $\Psi(a)$ is one for large $n$. Missing the first copy costs at least $a\log 2\gg 1/Y$, and using any further copy costs at least $a\log(P/3)-\log(3/2)\gg1$. Thus by (61) all but $O(Y^2)$ of those primes belong to $F$ with $d_p=1$, leaving $\gg X$ such primes.

For a uniform choice among the $\prod_{p\in F}(d_p+1)$ label vectors, the partial log divisor $\sum_{p\in F}i_p\log p$ must, to come from $A'$, lie in an interval of width at most
$$
            Y+\sum_{p\mid M,\,p\notin F}c_p\ll Y(1+\Delta/\log Y).
$$
Condition on the labels except for the indicated first copies. Their weights are at least $Y/2$. Subsets giving sums in a fixed interval of width $Y/3$ form an antichain of probability $O(1/\sqrt X)$. Indeed a random permutation chain meets it at most once and the largest binomial probability has this order. Hence
$$
 \begin{aligned}
   \log n' &\le aT_F+\Psi(a)-\Delta-Y/2+\log(1+\Delta/\log Y)+O(1)\\
           &\le aT'+\Psi(a)-Y/2-\Delta/2+O(1).
 \end{aligned}                                                            \tag{62}
$$
Since $aT+\Psi(a)\le X+Y/2+O(1)$, we get $aS\le\log(1+S/Y)+O(1)$, so $S=O(Y)$.

Now take $A'=A$ and repeat (61) and (62). The width bound $O(Y)$ works just as well in (62), with constants changed. We obtain $\Delta=O(1)$. For $U_K$ take $A'=A$ directly. There $aT+\Psi(a)\le X+O(1)$ and the bound on $\log n'$ in Section 14.2 gives $\Delta=O(1)$ without the width argument.

### 14.4. Bounding the residual index

For the full list $A$ no prime of $M$ can be omitted from $F$ for large $n$. Indeed by (61) an omitted prime would have $a\log p=O(1/\log Y)$ and its omitted maximum in $\Psi(a)$ would tend to infinity. We have proved
$$
      \log M\le T+O(Y),\qquad
      \Psi(a)-\big(\log\tau(M)-a\log M\big)=O(1).                         \tag{63}
$$
For any fixed $p_0\in\mathcal P$ we have $d_{p_0}\asymp Y$ by the calculation with $t$ in Section 14.2, now using bounded deficit. More generally $d_p\log p=O(Y)$ for every $p\mid M$. Indeed for $t=a\log p\le1$ the same calculation gives $t(d_p+1)=O(1)$, and for $t>1$ bounded deficit implies $td_p-\log(d_p+1)=O(1)$ and so $td_p=O(1)$.

In the quadratic case $\tau(M)=O_K(n)$ by (63) and the bound on $T$. Thus, fixing all labels other than that of $p_0$, some choice leaves $\gg_K Y$ points, since there are at most $\tau(M)/(d_{p_0}+1)$ choices. In the rational case $\tau(M)=O(n\sqrt X)$. But the remaining labels can occur only when their partial log divisor lies in an interval of width $S+d_{p_0}\log p_0=O(Y)$. As in Section 14.3 only an $O(1/\sqrt X)$ fraction of them can occur. So the same conclusion holds.

Since all labels together determine a point up to at most six choices, there are two points differing only at $p_0$, with label difference nonzero and bounded. In the rational case the ratio of their first coordinates is $p_0^h$ with $0<|h|=O(1)$. Their determinant after the rescaling is $M(p_0^h-p_0^{-h})$ up to sign. Thus $J_0$ is bounded by (60), since it is coprime to $M$ and the determinant divided by $J_0$ is an integer. In fact $J_0=1$ eventually, since every fixed prime eventually divides $M$. Also $S\ge\log2$, and
$$
               T=\log(2M\sinh S/J_0)=\log M+S+O(1).                     \tag{64}
$$
For $U_K$ the quotient of the two points is a norm-one element with valuations fixed outside the pair above $p_0$ and bounded at that pair. Thus it lies in a finite set depending only on $K$ and the bounds, since units are finite. It is not real. With $c_K=\operatorname{covol}\mathcal O_K$, the absolute normalized determinant of this pair is
$$
              \frac{M}{J_0}\,\frac{|\operatorname{Im}(z/z')|}{c_K}.
$$
The last ratio ranges over a finite set of positive rationals, by integrality of the normalized determinant, or by using an integral basis. Since $(M,J_0)=1$, this gives $J_0=O_K(1)$ and $T\ge\log M-O_K(1)$.

### 14.5. The class constraint

For $U_K$ each point $z$ gives an integral ideal $(z)\Omega^{-1}$ of norm $M$ in a single class. There are $\tau(M)$ integral ideals of this norm in all, by distributing prime factors between the two places at each split prime. Their classes belong to one coset of the subgroup of squares. Within that coset the fractions in each class are $1/g_K+o(1)$ under (63).

To see this, the squares of the classes of prime ideals above split primes generate the subgroup of squares. Inert prime ideals are principal and the squares of ramified prime ideals are principal. Use finitely many split primes that suffice to generate, with one chosen place per prime. At each, the exponent assigned to this place under uniform counting is uniform from zero to $d_p$, independently of the other primes, and $d_p\to\infty$. Varying it by one multiplies the class by the chosen square. Reduction modulo the corresponding order gives asymptotic uniformity on that cyclic subgroup. Products of the independent uniform measures are uniform on the subgroup they generate. All other choices only translate this distribution inside the common coset.

At most $b_K$ points give the same ideal under the applicable parallelism restriction. Thus
$$
          X\le\log\tau(M)+\log(b_K/g_K)+o(1)
             \le aT+\Psi(a)+\log(b_K/g_K)+o(1),
$$
where $a\,O_K(1)=o(1)$. This gives (59) for $U_K$.

### 14.6. The divisor interval

Return to all primes. We need a local estimate for a uniform positive divisor $U_0$ of any integer $M$ satisfying the bounded deficit in (63) and $\log M\sim L_*$. Write $W=(\log U_0-\tfrac12\log M)/Y$. For bounded $q\ge0$ and any interval $I$ of length $q$,
$$
       \Pr(W\in I)\le \frac{C_0 q+o(1)}{\sqrt X},
            \qquad C_0=\sqrt{2\log2/\pi}.                                \tag{65}
$$
There is equality to this precision for intervals of bounded location. The estimate is uniform for bounded $q$ and a fixed bound on the deficit.

At each prime the log divisor uses an independent uniform exponent from zero to $d_p$. Each summand of $W$ has range $O(1)$ by Section 14.4. For any fixed $\log(3/2)/\log2<\eta<1<\eta'$ the total log cost at primes below $P^\eta$ is $O(P^\eta Y)=o(X)$. Above $P^{\eta'}$ all increments incur a deficit at least a fixed positive multiple of $a\log p$ each, so the total cost there is $O(Y)$. At primes between these cutoffs any copies after the first incur such a deficit as well. Thus apart from $o(X)$ in cost the factors are first powers with $\log p/Y$ between $\eta+o(1)$ and $\eta'+o(1)$. Since $\log M\sim XY/\log2$, letting the cutoffs tend to one gives
$$
         \frac{\operatorname{Var}(W)}X\longrightarrow\frac1{4\log2}.
$$
Indeed the first powers give variance $(\log p/Y)^2/4$ each and the exceptional summands have negligible total variance by boundedness. For the characteristic function $\varphi$ this proves $\varphi(t/\sqrt X)\to e^{-t^2/(8\log2)}$ at each fixed $t$ by expansion of the independent centered factors, since the sum of third absolute moments is $O(X)$.

There are $\gg X$ first powers in $(P/3,P/2)$ as in Section 14.3. Their cosine factors give $|\varphi(t)|\le e^{-cXt^2}$ for $|t|\le1$. For $1\le|t|\le X^{1/4}$ put $u=|t|/(2\pi Y)$, $\epsilon=Y^{-4}$. Only
$$
           O\big((1+u)(1+P\epsilon/u)\big)=o(X)
$$
integers $m$ in that interval of primes satisfy $\|u\log m\|\le\epsilon$, by the number of possible nearest integers and the derivative. Therefore $|\varphi(t)|\le\exp(-cX/Y^8)$ in this range.

For a fixed smooth compactly supported nonnegative function $f$, Fourier inversion now gives
$$
  \sqrt X\,\mathbb E f(W-v)\le C_0\int f+o(1)
$$
uniformly in $v$, with equality to this precision for bounded $v$. Indeed use the rapid decay of $\widehat f$ beyond $X^{1/4}$ and the last exponential estimate down to one. Below one change variables to $t\sqrt X$ and apply dominated convergence to the Fourier integral, taking absolute values for arbitrary $v$. The integral of $e^{-t^2/(8\log2)}$ divided by $2\pi$ is $C_0$. Smooth upper and lower approximations to an interval give (65), with uniformity in length by a finite mesh.

Here $\log M\sim L_*$ follows from (63), the bound on $T$ and $\log\tau(M)\ge \log|A|=X-o(1)$ by the supporting line. The first coordinates after rescaling form divisors of $M$ in a log interval of width $S$. Put $q=S/Y=O(1)$. By (64) and (65),
$$
 \begin{aligned}
   n(1-o(1))
      &\le \exp(aT+\Psi(a)-aS+O(a))\,(C_0 q+o(1))/\sqrt X\\
      &\le \exp(aT+\Psi(a))\,
                          \big(C_0/(e\log2)+o(1)\big)/\sqrt X .
 \end{aligned}
$$
We maximized $q e^{-q\log 2}$ using $aY\to\log2$. Now $\log(e\log 2/C_0)=1+\tfrac12\log(\pi\log2/2)$. This proves (59) also for $U_{\rm rat}$ and completes the upper bounds on probabilities in (53).

## 15. Sampling close to the full set

A loss by a fixed factor in the number of available indices could change (53) at order $Y$. We give a general way to turn a large atom into a return by sacrificing few indices. The proof uses entropy to control the rank of a binary linear system. Solving it makes the Fourier integrand nonnegative simultaneously at all significant phases.

### 15.1. A return from a large atom

**Theorem 15.** Let $v_1,\ldots,v_J$ be a list in a torsion-free abelian group, with repetitions allowed. For any set $Q$ of indices write
$$
 F_Q=\int\prod_{i\in Q}|\cos(2\pi\langle v_i,\theta\rangle)|\,d\theta,
       \qquad R_Q=\Pr\left(\sum_{i\in Q}\xi_i v_i=0\right)
$$
with independent fair signs and Haar probability on the dual torus of the group generated by the list. Put $F=F_{[J]}$ and $B=\log(4/F)$. For any $t\ge B$ and even $n$ with
$$
                \min(n,J-n)\ge C Bt\log^2(2B)
$$
for an absolute constant $C$, there are $n$ indices $Q$ with
$$
                        R_Q\ge F,\qquad R_Q\ge F_Q-2e^{-4t}.
$$
In particular this gives a return at least as large as the largest atom of the original list.

If $d\ge1$ and $v_j\in\mathbb Z^d$ have coordinate bounds $R_i\ge1$, put $B_0=\log(4n\max_i R_i)$. For positive even $n$ we get
$$
 \begin{gathered}
       n+C_d B_0^2\log^2(2B_0)\le J\le2n\\
       \Longrightarrow\quad
       \text{some }n\text{ indices give a return of probability }
                  \gg_d n^{-d/2}\big/\prod_{i=1}^dR_i .                   \tag{66}
 \end{gathered}
$$
Indeed on $|\theta_i|\le1/(100dR_i\sqrt n)$ the product of the $J$ cosines is bounded below by an absolute positive constant. Here one can integrate on the ambient torus since its restriction to the generated group has Haar law. Use $t=B=O_d(B_0)$.

**Proof.** Write $\theta v$ for evaluation modulo one. We first prove the second inequality for $J\le2n$. Put
$$
          r=\lceil100 B\rceil,\qquad L=1000t,\qquad
          \gamma=\frac1{20\log(2r)},\qquad p=\frac{\gamma^2}{100L}.
$$
**A random subset as noise.** For independent fair bits $X_i$ put $T_I=\sum_{i\in I}X_i v_i$. We have $H(T_I)\le4B$ for every $I$. Indeed entropy cannot decrease on adding the independent remaining terms. By Jiange Li [20], Theorem 1.4, the full entropy is at most twice the negative log largest atom $\rho$. His real-valued result applies since the finitely generated group embeds in the reals. The largest atom is unchanged on passing to signs, and $F^2\le\rho$ by Cauchy–Schwarz and Parseval.

For completeness the Shannon case follows directly from the coupling of [20]. Take a uniform bit string $U$ in a largest fibre and a uniform independent mask $Z$. Then $X=U\oplus Z$ is uniform on the cube and $I(X;Z)=-\log\rho$. Conditional on $Z$ the weighted sum of $X$ is determined by the sum of $U$ on the flipped coordinates. This last sum is also determined by the complementary coordinates of $U$, since the total is fixed. Its entropy is at most the mutual information of the two parts of $U$, which is at most $J\log2-H(U)=-\log\rho$. This proves the bound.

For a set of indices $A$ let $h(A)$ be the mean of $H(T_I)$ when $I$ includes each index of $A$ independently with probability $p$. For $j\in A$,
$$
 h(A)-h(A\setminus\{j\})
        =p\, I(X_j;T_{I\cup\{j\}}\mid I)
$$
where on the right $I$ is sampled on $A\setminus\{j\}$. This follows by conditioning on $X_j$. Start with all indices and remove $j$ whenever this difference is at least $p/10$. At most $40B/p=O(Bt\log^2(2B))$ indices are removed. On the remaining set $A$, no bit $X_j$ can be estimated from $I,T_{I\cup\{j\}}$ with error probability at most $1/4$, since that would give information at least $\log2-h_{\rm bin}(1/4)>1/10$ by encoding the error indicator.

**Controlling individual phases.** Suppose $\sum_{i\in A}\|\phi v_i\|^2\le L$ for a character $\phi$. Then every $\|\phi v_j\|<\gamma$. Otherwise apply $\phi$ to the observed sum in the preceding test at $j$. Subtract half the sum of the phases on $I$, using representatives of smallest absolute value. The possible signals $0,\phi v_j$ have distance at least $\gamma$. The centered real noise from $I$ has second moment at most $pL/4=\gamma^2/400$ after averaging over $I$. Nearest-signal decoding errs with probability at most $0.01$, a contradiction.

**The space of sign patterns.** Call $\theta$ significant if $\sum_{i\in A}\|2\theta v_i\|^2\le L$. Choose a real lift $a_i$ of $\theta v_i$ before doubling. Write
$$
                  2a_i=m_i+e_i,\qquad
                    m_i\in\mathbb Z,\quad |e_i|<\gamma
                           \quad (i\in A).
$$
Changing the lift changes $m_i$ by an even integer. The sign of the cosine at $i$ is $(-1)^{m_i}$. We claim the rows $(m_i\bmod2)_{i\in A}$ have binary rank less than $r$. If not, choose $r$ independent rows and form the matrix $M$ of these rows with columns $M_i$. We can recover the corresponding parities for any bit sum on an independently sampled subset, with small probability of even one error.

In detail, for a random subset $I$ of $A$ with inclusion probability $p$, apply each of the $r$ characters to $T_I$ and use the map $\mathbb R/\mathbb Z\to\mathbb R/2\mathbb Z$ taking $[x]_1$ to $[2x]_2$. For each row subtract $\sum_{i\in I}e_i/2$ modulo two. What remains is the corresponding parity of the bits with centered real noise
$$
               U=\sum_{i\in I} e_i(X_i-1/2).
$$
For either choice of sign,
$$
 \mathbb E e^{\pm U/\gamma}
       =\prod_{i\in A}\big(1+p(\cosh(e_i/(2\gamma))-1)\big)
                  \le \exp(pL/\gamma^2)=e^{1/100},
$$
using $\cosh(x/2)-1\le x^2$ on $[-1,1]$. Rounding to the nearest integer gives all parities correctly except with probability at most $2r e^{1/100-1/(2\gamma)}<0.01$. The same conclusion holds for a sample on $A\setminus\{j\}$ with $j$ added for certain. The extra noise has absolute value at most $\gamma/2$, so the same bound with an extra factor $e^{1/2}$ suffices.

Since $T_I$ has entropy at most $4B$ at every fixed $I$, the mean rank of the sampled columns is small. Indeed the parity vector is uniform on their span given $I$. Its conditional entropy given also $T_I$ is at most $\log 2+0.01r\log2$, by recording the error event and, on error, the full vector. Thus
$$
        (\log2)\,\mathbb E\operatorname{rank}(M_I)
                   \le4B+\log2+0.01r\log2<0.1r\log2 .
$$
Of any fixed $r$ basis columns, at most $\operatorname{rank}(M_I)$ can belong to this span. Hence some $M_j$ is outside it with probability at least $0.9$. Omitting $j$ from the sampling can only increase this probability. Now estimate $X_j$ in the test defining $h$ by decoding the parities on $I\cup\{j\}$. If $M_j$ is outside the span on $I$, the parity vector determines $X_j$ by reduction modulo that span. The probability of failure is at most $0.1+0.01<1/4$. This contradiction proves the rank claim.

**Choosing pairs.** Label each remaining index by its column on a basis of the rows. For an even-sized sublist the product of cosines is positive at every significant character if the selected labels sum to zero over $\mathbb F_2$. Set aside one unused index if necessary to leave an even number $2m$ of indices. Taking $C$ large ensures $2m\ge n+2r$ and $m>r+1$.

There is a pairing whose label differences span all differences. Indeed choose a pairing $(a_i,b_i)$ of the labels maximizing the rank of the matrix $D$ with columns $a_i+b_i$. Take a nonconstant $c$ in the kernel of $D$, possible since the nullity exceeds one. If $c_i\ne c_j$ then $b_i+b_j$ is in the column space. Otherwise interchange $b_i$ and $b_j$. The new matrix maps $c$ to $b_i+b_j$ and so its image contains this vector and every old column, contradicting maximality. Differences with $c_i=c_j$ follow by using a third index with the other value. This proves the pairing claim.

Reserve $s<r$ pairs whose differences are a basis. Choose $n-s$ of the other $2m-2s$ indices uniformly, and one member of each reserved pair. The sum of these $n$ labels lies in the difference space since $n$ is even. Switching the choices within reserved pairs now makes the sum zero, for every outcome of the uniform sampling.

**Integrating.** Throughout the significant set the chosen product equals its absolute value. For each nonsignificant character the $2m-2s$ indices used for uniform sampling have sum of squared distances at doubled phase greater than $L-(2s+1)/4\ge L/2$. Write $z_j=|\cos(2\pi\theta v_j)|$. Then $1-z_j\ge2\|2\theta v_j\|^2$. By the elementary symmetric mean inequality the expected absolute product on the uniformly sampled indices is at most
$$
          \left(\frac{\sum z_j}{2m-2s}\right)^{n-s}
                       \le \exp\left(-\frac{(n-s)L}{2m-2s}\right)
                       \le e^{-L/2},
$$
where $2m\le J\le2n$. Completing with the reserved indices can only decrease this absolute value. By Fourier inversion the mean of $F_Q-R_Q$ is at most $2e^{-L/2}$, since the pointwise gap is at most twice the absolute product. Some choice therefore satisfies $R_Q\ge F_Q-2e^{-4t}$.

**Removing the error relative to the original list.** If every vector is zero the result holds trivially. Otherwise discard one nonzero $v_i$. The absolute integral increases by at least $F^3/16$. Indeed the set $\|2\theta v_i\|<F/4$ has measure $F/2$, since evaluation at $2v_i$ is uniform by torsion-freeness. On its complement the original absolute product integrates to at least $F/2$ and $1-|\cos(2\pi\theta v_i)|\ge F^2/8$. If necessary discard further indices arbitrarily, leaving $\min(2n,J-1)$. This only increases the integral and decreases the parameter $B$. Apply the preceding second inequality to that list with the original $t$, increasing the absolute constant in the length hypothesis to absorb the one extra deletion. Since $2e^{-4t}\le F^4/128$, this proves both conclusions for the same choice.

### 15.2. Lattice constructions

Take any small fixed $\epsilon>0$. For $U_K$ put $M=m_{\mathcal P}(ne^{\Theta+\epsilon})$. There are $\tau(M)$ integral ideals of norm $M$ in at most $g_K$ classes, as in Section 14.5. Choose the largest class among them. Divide the ideals in it by one of them, $I_0$, and take generators of the principal quotients. They have norm one and lie in $I_0^{-1}$. Take $b_K$ generators per quotient, including all unit multiples for the atom problem and one from each pair of opposites for returns. We obtain at least $e^\epsilon n$ distinct steps, nonparallel when required. Different principal ideals cannot give parallel steps.

Every fractional ideal in a fixed class is similar as a planar lattice to a fixed representative, and there are only finitely many classes. Since $I_0^{-1}$ has covolume $c_K/M$, the unit vectors have integer coordinates of size $O_K(\sqrt M)$ in a basis chosen by this similarity. Equation (66) gives a return of probability $\gg_K 1/(nM)$ for even $n$, after retaining at most $2n$ candidate indices. By (55) this is sufficient up to $\epsilon/a+o(Y)$ in the negative logarithm.

For $U_{\rm rat}$ put $q=1/\log2$ and
$$
              M=m_{\mathcal P}\big(n\sqrt X\,e^\epsilon/(C_0q)\big),
            \qquad C_0=\sqrt{2\log2/\pi}.
$$
By (55), $\log M\sim L_*$ and the deficit in (63) is $o(1)$, since $\log\tau(M)$ is at least the log target and at most $a\log M+\Psi(a)$. Take the divisors $u$ with $|\log u-\tfrac12\log M|\le qY/2$. By (65) there are at least $(e^\epsilon-o(1))n$ of them. Both coordinates of $(u,M/u)$ are at most $\sqrt M\, e^{qY/2}$. Equation (66) gives return probability $\gg1/(nM e^{qY})$ at even sizes. Dividing the second coordinate by $M$ gives the hyperbola. Since $aqY=1+o(1)$,
$$
     \log M+qY=L_*+\big(Y/2+\log(e/(C_0q))+\epsilon\big)/a+o(Y),
$$
as needed. The even constructions also apply at lengths $n-O(1)$ using the same target parameters. We may let $\epsilon$ tend to zero in the bounds on the limiting errors divided by $Y$.

### 15.3. Parity

For a largest atom an odd length is handled by adding a fresh step and prescribing its sign. For returns the following observation will be useful. Both families are multiplicative groups, with multiplication acting by invertible real linear maps on the additive vectors. Given any finite forbidden set of ratios other than the identity, one can express the identity as a signed sum of an odd number of units in the family, pairwise nonparallel and avoiding those ratios as individual summands before signs. Indeed take arbitrarily large lists from the above bounded-lattice constructions. Discard elements greedily, retaining at least a constant fraction so that all ratios of distinct elements avoid the forbidden list and its inverses. All subset sums belong to an integer box of size $\exp(O_K(XY))$ in the indicated lattice coordinates. Two distinct subsets of the same parity must therefore have equal sum. Cancel the intersection and divide the remaining relation by one of its terms, moving that term across the equality. The other terms are as claimed.

Consequently any odd signed zero relation with repetitions in one of the families can be converted to an odd signed zero relation with pairwise nonparallel terms. Replace each occurrence in turn by a fresh copy of its product with the preceding identity representation. Avoid ratios to all previously selected terms and their negatives when these lie in the group. If one of the forbidden ratios equals the identity, the construction already avoids it since all ratios used are between distinct nonparallel terms. The new relation has fixed length independent of $n$. It can be translated multiplicatively to avoid parallelism with any finite list, since there are only finitely many forbidden multipliers and the groups are infinite. Thus it can be appended to an even construction of boundedly smaller size at a constant probability cost.

For $U_{\rm rat}$ one can use the following five distinct terms directly, writing $u(t)=(t,t^{-1})$.
$$
                   u(15)+u(20)+u(45)=u(8)+u(72)=(80,5/36).
$$
For $D_0\equiv3\bmod4$ put $a=(D_0-1)/2$, $b=(D_0+1)/2$, $z=(a+\sqrt{-D_0})/b$. Then $z\bar z=1$ and $(b/2)(z+\bar z)=a$ is a relation of odd length $a+b=D_0$. For $D_0\equiv1,2\bmod4$ the prime above two is ramified, with residue field $\mathbb F_2$. Every norm-one element is a unit at that prime and reduces to one, so no odd signed sum is zero. This completes Theorem 14.

## 16. Real quadratic fields and a geometric extremum

### 16.1. The effect of the unit group

The same argument gives a third answer on the positive hyperbola. Now take $K=\mathbb Q(\sqrt D)$ for a fixed squarefree integer $D>1$, and
$$
           U_K^+=\{(z,\bar z): z\in K,\ z>0,\ z\bar z=1\}.
$$
Use the split primes for $\mathcal P$. Let $g_K$ be the order of the subgroup of squares in the **narrow** ideal class group and $h_K$ the logarithm of the least totally positive unit greater than one at the first embedding. Thus these units have logarithms $h_K\mathbb Z$, by the unit theorem.

**Theorem 16.** For $U_K^+$ formula (53) and the limit (54) hold with
$$
            \delta=1/2,\qquad
            \Theta=-Z+\log(e g_K h_K\log 2).                              \tag{67}
$$
All sufficiently large even sizes are admissible. For odd sizes this holds if $D\equiv1\bmod4$, and otherwise no odd size is admissible.

**Proof.** We verify the changes to Sections 13–15. In (57) the split-prime argument is identical, but the leaf error has to change. For the same $j=\lfloor X^{80}\rfloor$ we will use
$$
                 \log|\Sigma_j(A)|\ge L_*-Z/a-O_K(Y)
$$
in place of (56). The term $-Z/a$ is essential.

At a leaf the first coordinates are $c\varepsilon^b$, where $b\in\mathbb Z$, $c>0$ is fixed and $\varepsilon=e^{h_K}$. Since $\varepsilon+\varepsilon^{-1}$ is an integer greater than two, $\varepsilon>2$. Any sum of $m$ such first coordinates has fewer than $4^m m!$ ordered representations. To prove this divide by $c$ and sort the exponents $b_1\ge\cdots\ge b_m$. Write
$$
      s_i=\sum_{h=i}^m\varepsilon^{b_h},\qquad
      d_i=\lfloor\log(s_i)/\log\varepsilon\rfloor,\qquad
      e_i=d_i-b_i,\quad e_0=0.
$$
We have $e_i\ge0$ and $e_m=0$. If $e_i\ge1$ then $s_{i+1}\ge\varepsilon^{d_i}-\varepsilon^{d_i-1}\ge\varepsilon^{d_i-1}$, so $e_{i+1}\ge e_i-1$. The same last inequality holds for $e_i=0$. Thus $1+e_i-e_{i-1}$ for $1\le i\le m$ are nonnegative integers summing to $m$. There are at most $\binom{2m-1}{m-1}<4^m$ such strings. Each determines the sorted list given $s_1$, by successively recovering $b_i=d_i-e_i$ and subtracting the corresponding power.

The first coordinate determines the vector. Thus for independent copies of the leaf signal,
$$
          H(B_1+\cdots+B_m)\ge mH(B)-m\log 4-\log(m!).
$$
Apply the noise comparison of Section 11.3 with $m=\lceil1/a\rceil$. The leaf cost is at most $\log4+\log m=Z+O(1)$. Hence (57) holds with error $Z+O(1)$ and telescoping as before gives the asserted short-sum bound after division by $a$. In the quotient argument of Section 13.3 a proper long sumset would then have log size at least $L_*+X/2-O_K(Y\log Y)$, still contradicting the upper bound $L_*+O_K(Y^2)$. Thus (58) holds with the same precision.

For the proof of (59) again suppose $T\le L_*+\Theta/a+CY$ with $C$ fixed, so
$$
                       aT+\Psi(a)\le X-\log Y+O_K(1).
$$
Use the ideal $\Omega$ of Section 14.1, now in the two real embeddings. The local argument for (60) is unchanged. For any list of log width $S'$ each full label occurs at most $1+S'/h_K$ times. Indeed elements with the same valuations differ by a totally positive unit.

Apply the interval selection in Section 14.3 with width at most $Y$. Its determinant and covolume arguments apply verbatim on the hyperbola. For the chosen sublist the estimate $\log n'\ge X-O(Y)$ holds and $T'\le T-S+Y+O(1)$. In Section 14.2 allow the label multiplicity $O_K(Y)$, giving
$$
                \log n'\le\sum_{p\in F}v_p^*+\log Y+O_K(1).
$$
In the crossing case labels on $F$ already determine the point, by (60). The proof of $c_p\le T'$ also uses only that no two distinct points are parallel. Thus (61) holds unchanged. It follows that
$$
        X-\log(1+S/Y)-o(1)\le aT'+\Psi(a)+\log Y+O_K(1)
                                      \le X-aS+O_K(1).
$$
Hence $S=O_K(Y)$. Applying the same estimates to the full list now gives $\Delta=O_K(1)$, since $T_F\le T+O_K(Y)$ and the log multiplicity is still at most $\log Y+O_K(1)$. No prime can be omitted from $F$, as in Section 14.4. We recover (63).

In particular $\tau(M)\ll_K n/Y$. Some full label therefore occurs $\gg_K Y$ times. This gives $S\gg_K Y$, and two elements of this label differ by a ratio $\varepsilon$ in a fixed finite set of totally positive units other than one. With $c_K$ the covolume of the ring of integers, the absolute normalized determinant for this pair is
$$
              \frac{M}{J_0}\,\frac{|\varepsilon-\bar\varepsilon|}{c_K}.
$$
The last ratio is a positive integer by using an integral basis. Coprimality in (60) gives $J_0=O_K(1)$. Taking the pair of maximum width then gives
$$
             T=\log\big(2M\sinh S/(c_KJ_0)\big)=\log M+S+O_K(1).
$$
The ideals $(z)\Omega^{-1}$ lie in one narrow class. The proof in Section 14.5 applies to narrow classes, since rational primes are totally positive generators and conjugation inverts the class. Each of the $\tau(M)$ ideals of norm $M$ has a fraction $1/g_K+o(1)$ of the full collection in its class. For $q=S/Y$ this yields
$$
 \begin{aligned}
 n(1-o(1))
    &\le \tau(M)(1/g_K+o(1))(1+S/h_K)\\
    &\le \exp(aT+\Psi(a))Y\left(\frac{q e^{-q\log2}}{g_K h_K}+o(1)\right).
 \end{aligned}
$$
Taking the maximum at $q=1/\log2$ proves (59) with (67).

For the construction use that maximizing $q$ and
$$
                 M=m_{\mathcal P}\left(\frac{n g_K h_K e^\epsilon}{qY}\right).
$$
Choose a largest narrow class among the ideals of norm $M$ and a member $I_0$ of that class. For every member $I$ take all totally positive generators of $II_0^{-1}$ with $|\log z|\le qY/2$. There are $qY/h_K+O(1)$ per ideal, giving at least $(e^\epsilon-o(1))n$ vectors. They lie in $I_0^{-1}$ and both coordinates are bounded by $e^{qY/2}$.

This lattice has a basis in which the vectors have integer coordinates $O_K(\sqrt M e^{qY/2})$. In fact write it as $\lambda$ times one of finitely many fixed narrow class representatives and multiply the totally positive $\lambda$ by a unit to make its two embeddings comparable within a fixed factor. Both are then of order $M^{-1/2}$ by covolume. In particular these $n$-point selections have $\log|\Sigma_j(A)|\le\log M+qY+2\log j+O_K(1)=L_*-Z/a+O_K(Y)$ by (55), matching the short-sum bound above. Apply (66) as in Section 15.2. By (55) and $aqY=1+o(1)$ the negative log probability for even sizes is at most $X+L_*+(\Theta+\epsilon)/a+o(Y)$, as required.

For $D\equiv1\bmod4$ put $a_0=(D+1)/2$, $b_0=(D-1)/2$ and $z=(a_0+\sqrt D)/b_0$. Then $z$ is totally positive of norm one and $(b_0/2)(z+\bar z)=a_0$ gives an odd relation of length $D$. Section 15.3 applies, since the same subset-sum box bound holds. For $D\equiv2,3\bmod4$ the obstruction at the ramified prime above two applies. This proves the theorem.

### 16.2. Counting directions at bounded determinant

The geometry in these estimates gives a separate extremal result. For comparison, Cilleruelo and Jiménez-Urroz [21] used ideal factorizations to bound the number of integer points on short hyperbolic arcs. Here the constraint is a determinant divided by the covolume of the lattice generated by the points. This permits the lattice and the position of the interval to vary.

For a family above let $N(R)$ be the largest cardinality of a finite subset $A$ spanning the plane with $V(A)\le R$. In the imaginary quadratic case take either the distinct or the pairwise nonparallel convention, with the corresponding $b_K$. Write
$$
    D_{\mathcal P}(R)=\max\{\tau(m):1\le m\le R,\ p\mid m\Rightarrow p\in\mathcal P\},
               \qquad T_0=\log R.
$$
**Corollary 17.** As $R\to\infty$,
$$
 \frac{N(R)}{D_{\mathcal P}(R)}\sim
 \begin{cases}
 b_K/g_K &\text{on the imaginary quadratic circle},\\
 \displaystyle\frac{\sqrt{2/\pi}}{e\log 2}
         \sqrt{\frac{\log T_0}{T_0}} &\text{on the rational hyperbola},\\
 \displaystyle\frac{\log T_0}{e g_K h_K\log 2}
                                   &\text{on the real quadratic hyperbola}.
 \end{cases}                                                             \tag{68}
$$
In either hyperbolic case any sequence with $V(A)\le R$ and $|A|\sim N(R)$ has
$$
              S\sim\frac{\log T_0}{\log 2},\qquad
                   \tau(M)\sim e^{-1}D_{\mathcal P}(R)
$$
for the width in the first coordinate and the integer $M$ of Section 14.1. In the rational case $J_0=1$ eventually even if $|A|\gg N(R)$ is the only size assumption.

**Proof.** The minimum log determinant parameter $\log V$ for $n$ points is
$$
                         L_*+\Theta/a+o(Y).                              \tag{69}
$$
Indeed (59) is the lower bound. For the upper bound simply retain $n$ points in the respective constructions, without sampling for a return. In the imaginary case $V\le M/c_K$, since the points are unit vectors in $I_0^{-1}$. On the rational hyperbola use the scaled integer pairs to get $V\le M e^{qY}$. In the real quadratic case $V\le M e^{qY}/c_K$. Equations (55) and $aqY=1+o(1)$ in the two hyperbolic constructions give the claim upon letting $\epsilon$ tend to zero. This argument has no parity restriction. In particular the minimum tends to infinity, proving finiteness of $N(R)$ for large $R$.

Let $X_0$ be the fractional value at cost $T_0$ on the chosen primes, and $a_0$ a threshold ratio there. Then $X_0\sim(\log 2)T_0/\log T_0$ by Section 13.1. Write $Y_0=\log X_0$. We have
$$
                   \log D_{\mathcal P}(R)=X_0+o(1).
$$
The fractional optimum gives the upper bound. For the lower, use the rounding argument (55) at value $X_0$ with shift $-\eta$ for fixed $\eta>0$. The required log cost is $T_0-\eta/a_0+o(Y_0)<T_0$. Then let $\eta$ tend to zero.

Evaluate $\Theta_0$ using $X_0$ instead of $X$. Test sizes with log cardinalities $X_0-\Theta_0\pm\eta+o(1)$, rounding to integers. Then $\Theta=\Theta_0+o(1)$. By (55) and (69) their minimum log costs are $T_0\pm\eta/a_0+o(Y_0)$. Here (55) applies to real base values by its proof. Thus
$$
                       \log N(R)=X_0-\Theta_0+o(1).
$$
This gives (68).

For either hyperbola and $|A|\gg N(R)$ the hypothesis $T\le L_*+\Theta/a+CY$ holds with a fixed $C$, by the same comparison. This includes the conclusion on $J_0$ from Section 14.4. For $|A|\sim N(R)$ use $aT+\Psi(a)\le X_0+o(1)$, since $T\le T_0=L_*+\Theta/a+o(Y)$. The final bound in Section 14.6 or Section 16.1 must be sharp to relative error $o(1)$. The maximum of $q e^{-q\log2}$ is unique, so $S/Y\to1/\log2$. The multiplicative factor $\tau(M)/\exp(aT+\Psi(a)-aS)$ is at most $1+o(1)$ and must also tend to one. This proves both assertions.

In particular the list fills a fraction $1-o(1)$ of the allowed log interval in the following counting sense. In the rational case take all divisors of $M$ in the observed first-coordinate interval after normalization. In the real quadratic case take all ideals $I$ of norm $M$ in the narrow class of $\Omega^{-1}$ and every totally positive generator of $I\Omega$ in the interval. Each enlarged set contains the original list, and the same final counting bound with the observed $S,M$ is at most $(1+o(1))|A|$.

For rational pairs the interval center also satisfies
$$
          \frac{\log u_{\min}+\log u_{\max}-\log M}{2Y\sqrt X}\to 0.
$$
Indeed the bound in (65) for an interval centered at $v$ can retain a factor $\exp(-2(\log2)v^2/X)$ multiplying $C_0q$. In the proof the scaled low-frequency integrand converges in $L^1$ to the Gaussian times $\int f$ before insertion of the translation phase. Thus the error remains uniform in $v$ after inserting that phase. The Fourier transform of the Gaussian gives this factor and the same interval approximation applies. Sharpness requires the factor to tend to one.

### 16.3. Rational rank two

The three cases have a simple interpretation. Suppose a list on the real unit circle or the positive hyperbola has rational rank two and contains three pairwise nonparallel points. In a rational basis with the first vector a point of the list, the equation of the conic becomes
$$
                          x^2+2bxy+cy^2=1.
$$
The other two nonparallel points determine $b,c\in\mathbb Q$, since their directions are distinct from each other and the first. Completing the square gives $(x+by)^2-(b^2-c)y^2$. For the circle the discriminant parameter $b^2-c$ is negative, giving the imaginary quadratic case after an invertible real linear map. On the hyperbola this parameter is positive, giving the rational hyperbola when it is a rational square and the real quadratic case otherwise. Both factors are positive on the chosen branch, since they are one at the first point. The linear maps preserve signed relations, parallelism and $V$. Thus these are precisely the three possible types in rank two. The estimates for a fixed field do not assert uniformity when the square class changes with the list.

## 17. Scope and checks

Theorem 5 is independent of the degree and heights in a specialization. Its rank bound uses the original vectors. Theorems 12–14 and 16 retain more arithmetic data, including the actual number field. They use the same information comparison, with a test that avoids an additive error at each prime.

It remains to determine the best coefficient for each prescribed growth of $\log K$ in (1). For planar walks, the gap between (27) and (31) concerns the coefficient of $\log n$ in the negative logarithm of a probability. Our more precise results for a fixed quadratic field do not close that gap when directions are unrestricted. In particular neither the class group argument nor the supply of split primes in Sections 13 and 16 is uniform in a varying field.

The supplement includes Lean proofs of finite lemmas from Sections 3.2, 3.4 and 12.3. These cover the top-atom estimate and the entropy deduction with an input comparison of laws, and the subgroup-chain bound with its valuation hypotheses. For Section 12.3 the proofs give the finite antichain inequality, compression by strict cuts, the index comparison, the cut law for prime-power residues and the local entropy estimate under the specified hypotheses. The file guide states the inputs and gives reproduction commands. The analytic, probabilistic and number-theoretic arguments and the main theorems are proved in the text.

**Research process.** Alswek directed and organized the research. OpenAI Codex developed the arguments, conducted mathematical checks, wrote the Lean modules and prepared the manuscript. We do not claim full formalization or independent human verification.

## References

[1] Mei-Chu Chang. [Factorization in generalized arithmetic progressions and application to the Erdős–Szemerédi sum-product problems](https://doi.org/10.1007/s00039-003-0428-5). Geometric and Functional Analysis 13 (2003), 720–736. See [Proposition 3 and Remarks 1–2](https://math.ucr.edu/~mcc/paper/110%20Factor.pdf#page=4).

[2] Gergely Harcos. [On the hybrid moments of the generalized divisor function](https://users.renyi.hu/~gharcos/wigert4.pdf#page=3). Author's notes, accessed 2026. See Theorem 3.

[3] S. V. Konyagin and M. Rudnev. [On new sum-product type estimates](https://arxiv.org/pdf/1207.6785#page=5). SIAM Journal on Discrete Mathematics 27 (2013), 973–990. See (10).

[4] O. Roche-Newton and I. D. Shkredov. [If A+A is small then AAA is superquadratic](https://arxiv.org/pdf/1810.10842#page=2). Journal of Number Theory 201 (2019), 124–134. See Theorem 1.1 and (1.4).

[5] Thomas F. Bloom, Will Sawin, Carl Schildkraut and Dmitrii Zhelezov. [The sum-product conjecture is false for real numbers](https://arxiv.org/pdf/2605.28781#page=2). Preprint, 2026. See Corollary 1.3.

[6] Levent Alpöge, an anonymous collaborator and Claude. [Sum-product statements over fields of bounded degree](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/ErdosSzemeredi.lean#L43-L61). Lean repository, 2026. See the [Lean proof wrapper](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/03-effective-mordell-skolem-ridout/src/Statements/ErdosSzemerediProved.lean#L16-L21) and [verification record](https://math.mit.edu/~drew/alpoge-anon-claude/).

[7] Anonymous. [The sum–product conjecture for the integers](https://hexagonmath.org/pdf/2612.03037v1#page=1). Hexagon 2612.03037v1 (2026).

[8] Lampros Gavalakis, Marcel K. Goh and Ioannis Kontoyiannis. [Entropy lower bounds and sum-product phenomena](https://arxiv.org/pdf/2604.20233#page=5). Preprint, 2026. See Theorem 1.6.

[9] Rupert Li. [The Entropic Sum-Product Phenomenon](https://arxiv.org/pdf/2607.29042#page=3). Preprint, 2026. See Theorem 1.6.

[10] Simão Herdade and Van Vu. [Random walks with different directions](https://doi.org/10.1007/s00440-015-0635-7). Probability Theory and Related Fields 164 (2016), 1071–1078. See [the planar question in the author version](https://arxiv.org/pdf/1409.7991#page=3).

[11] W. T. Gowers, Ben Green, Freddie Manners and Terence Tao. [On a conjecture of Marton](https://arxiv.org/pdf/2311.05762#page=2). Annals of Mathematics 201 (2025), 515–549. See Theorem 1.3 in the linked version.

[12] Boris Bukh. [Sums of dilates](https://doi.org/10.1017/S096354830800919X). Combinatorics, Probability and Computing 17 (2008), 627–639.

[13] Albert Bush and Yi Zhao. [New upper bound for sums of dilates](https://arxiv.org/pdf/1607.04888#page=2). Electronic Journal of Combinatorics 24 (2017), P3.37. See Theorems 1–4.

[14] Rushil Raghavan. [Improved Bounds for the Freiman-Ruzsa Theorem](https://arxiv.org/abs/2512.11217). Preprint, 2025.

[15] Noga Alon, Thomas F. Bloom, W. T. Gowers, Daniel Litt, Will Sawin, Arul Shankar, Jacob Tsimerman, Victor Wang and Melanie Matchett Wood. [Remarks on the disproof of the unit distance conjecture](https://cdn.openai.com/pdf/00191fd2-3b93-47a3-aff3-6e8bcf787959/unit-distance-proof.pdf#page=5). Research note, 2026. See Section 2.

[16] Farshid Hajir, Christian Maire and Ravi Ramakrishna. [Cutting towers of number fields](https://arxiv.org/pdf/1901.04354#page=11). Annales mathématiques du Québec 45 (2021), 321–345. See also [the presentation criterion](https://arxiv.org/pdf/1901.04354#page=4).

[17] Kaiqiang Zhang, Yuanguo Zeng and Yuyu Wang. [Ideal-Smooth Sets and an Explicit Upper Bound for the Real Sum-Product Exponent](https://arxiv.org/pdf/2610.05725#page=3). Preprint, 2026. See Proposition 2.2.

[18] Dmitrii Zhelezov and Dömötör Pálvölgyi. [Query complexity and the polynomial Freiman–Ruzsa conjecture](https://arxiv.org/pdf/2003.04648#page=11). Advances in Mathematics 392 (2021), 108043. See Proposition 6.1.

[19] Matt DeVos. [A short proof of Kneser's addition theorem for abelian groups](https://arxiv.org/pdf/1303.3539#page=1). Preprint, 2013.

[20] Jiange Li. [Multiplicative comparisons of Rényi entropies for weighted Bernoulli sums](https://arxiv.org/pdf/2609.01529#page=2). Preprint, 2026. See Theorem 1.4.

[21] Javier Cilleruelo and Jorge Jiménez-Urroz. [Lattice points on hyperbolas](https://doi.org/10.1006/jnth.1997.2051). Journal of Number Theory 63 (1997), 267–274.
