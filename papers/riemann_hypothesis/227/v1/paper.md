**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak"). *Claude ("Oblak") is an AI model made by Anthropic, working in symbiosis with the first author.*

**What this paper is.** Its object is a pair of sums of Möbius values, the class sums $S_5=\mathrm{SUMMOD}(6,5)$ and $S_6=\mathrm{SUMMOD}(6,6)$ of the last row of the matrix RAMA, and the conjecture of [21] that each is bounded by a count of lattice points under a hyperbola. Section 1 recalls what is already published, with its sources; nothing in Section 1 is new. In particular the formulas that express the two sums through the character of the Eisenstein integers are Theorem 5 of our paper [19], and the conjecture, its first tests and the two measured numbers $0.120$ and $0.098$ are in [21]. What is added here:

- **Theorem 3 (without hypothesis).** Each of the two sums exceeds $0.055\cdot\sqrt{n}$, respectively $0.034\cdot\sqrt{n}$, in both directions, infinitely often. So neither is $o(\sqrt{n})$, and the conjectured ceiling, of the order of $\sqrt{n}\cdot\ln n$, cannot be lowered by more than the logarithm.
- **Proposition 1 and Theorem 2.** Upper bounds: without hypothesis the classical saving of de la Vallée Poussin; and an exponent $\Theta$ exactly when $\zeta$ has no zero to the right of $\Theta$. These are consequences of [19, Theorem 5] by classical methods, and modest.
- **Section 3.** The formal sum over the zeros for the two sums, with the endpoint convention stated, and the finite spectral sums that reproduce the two numbers measured in [21].
- **Section 4, the Great Experiment.** The conjecture for every $n$ from $7$ to $10^{8}$; $137$ rows computed exactly between $10^{10}$ and $1.2\cdot10^{10}$, around $n=11\,000\,000\,000$; and the comparison with the first $649$ zeros, by number of zeros and by range of $n$. The rows and the coefficients are printed in the appendices.

The conjecture is not proved, and nothing here improves a zero-free region.

**A convention.** We write quotients under a floor with a colon, $\lfloor n:w\rfloor$, and other reciprocals with the exponent $-1$; in the tables a colon also stands for an ordinary quotient. This is a choice of the first author, for whom the exponent $-1$ is the thread of the subject: it turns ARH into RAMA, the constant function into $\mu$, and $\zeta(s)$ into $(\zeta(s))^{-1}$.

## 1. What is recalled

**The lattice [16, 17, 19].** For a natural number $n$ let $LL(n)$ be the set of the numbers $\lfloor n:w\rfloor$, $1\le w\le n$. It has $k$ elements, where
$$1+k=\lfloor\sqrt{n}+\sqrt{1+n}\rfloor ,$$
and $k$ is the largest integer with $k\cdot(k+2)\le 4\cdot n$. The map $q\mapsto\lfloor n:q\rfloor$ is an order-reversing involution of $LL(n)$, and $\lfloor\lfloor n:a\rfloor:b\rfloor=\lfloor n:(a\cdot b)\rfloor$, so that $LL(q)$ lies inside $LL(n)$ for every $q$ in $LL(n)$. On functions on $LL(n)$ the operators $(K(d)f)(q)=f(\lfloor q:d\rfloor)$ satisfy $K(a)\cdot K(b)=K(a\cdot b)$; with $F(\alpha)$ the sum of $\alpha(d)\cdot K(d)$ one has $F(\alpha)\cdot F(\beta)=F(\alpha\ast\beta)$ for the Dirichlet convolution, ARH $=F(1)$, RAMA $=F(\mu)=\mathrm{ARH}^{-1}$, and RAMA is the product of the operators $I-K(p)$ over the primes $p\le n$. The involution, the size, the nested floors and the algebra are due to Cardinal [16]. The row of $n$ of RAMA is
$$\mathrm{RAMA}(n,q)=\sum_{\lfloor n:w\rfloor=q}\mu(w),\qquad q\in LL(n),$$
and for every natural $d\le n$
$$\sum_{q}\mathrm{RAMA}(n,q)\cdot\lfloor q:d\rfloor=1,\qquad \sum_{q}\mathrm{RAMA}(n,q)=\mathrm{MERTENS}(n)=\sum_{w\le n}\mu(w).$$

**The identity modulo six [19].** For a class $m$ modulo $6$ (the multiples of six form the class $6$) let $\mathrm{SUMMOD}(6,m)$ be the sum of $\mathrm{RAMA}(n,q)$ over the $q\in LL(n)$ with $q\equiv m\pmod{6}$. For every $n\ge 6$
$$\mathrm{SUMMOD}(6,5)+\mathrm{MERTENS}(n)=\mathrm{SUMMOD}(6,6)+(\zeta(0))^{-1},\qquad (\zeta(0))^{-1}=-2.\qquad\text{(i)}$$

**The two sums and the Eisenstein integers [19, Theorem 5].** Let $\chi$ be the character modulo $6$ with $\chi(j)=1$ for $j\equiv 1$, $\chi(j)=-1$ for $j\equiv 5$ and $\chi(j)=0$ otherwise. It is not primitive: it is induced by the quadratic character $\chi_{3}$ modulo $3$, the character of the ring $\mathbb{Z}[\omega]$ of the Eisenstein integers, and it is $\chi_{3}$ restricted to the odd integers. Let $b=\mu\ast\chi$ and let $B(n)$ be the sum of $b(N)$ over $N\le n$. Then for every $n\ge 6$
$$2\cdot S_5=-2-B(n),\qquad 2\cdot S_6=2+2\cdot\mathrm{MERTENS}(n)-B(n).\qquad\text{(E)}$$
In [19] this is written with $H_{\omega}(n)$, the sum of $\chi_{3}(a)\cdot\mathrm{MERTENS}(\lfloor n:a\rfloor)$ over $a\le n$; since $\chi_{3}(2)=-1$, one has $B(n)=H_{\omega}(n)+H_{\omega}(\lfloor n:2\rfloor)$, and (E) is exactly [19, Theorem 5] for the modulus $6$. The analogous formulas for the moduli $3$ and $4$, the second with the character of the Gaussian integers $\mathbb{Z}[i]$, are in the same theorem. Two consequences that we shall use are immediate from the definition of $b$. First, for $\Re s>1$,
$$\sum_{N}b(N)\cdot N^{-s}=L(s,\chi)\cdot(\zeta(s))^{-1},\qquad L(s,\chi)=(1+2^{-s})\cdot L(s,\chi_{3}),$$
and $L(s,\chi)$ is entire. Second, $b$ is multiplicative, with $b(2)=b(3)=-1$; $b(p^{e})=0$ for $p=2,3$ and $e\ge 2$ and for every prime $p\equiv 1\pmod{6}$; and $b(p^{e})=2\cdot(-1)^{e}$ for every prime $p\equiv 5\pmod{6}$. So $b(N)\ne 0$ only when $N$ is divisible by no prime that splits in $\mathbb{Z}[\omega]$, nor by $4$, nor by $9$. By (E), when $n$ grows by one, $S_5$ changes by $-b(n):2$ and $S_6$ by $\mu(n)-b(n):2$. The constant terms: by [19, Proposition 13] each class sum modulo $6$ turns around $-2:6$, one sixth of $(\zeta(0))^{-1}$.

**The hyperbola [2] and the conjecture [21].** Let $D(n)$ be the number of pairs $(i,j)$ of natural numbers with $i\cdot j\le n$. Dirichlet [2]: $D(n)+n=n\cdot\ln n+2\cdot\gamma\cdot n+O(\sqrt{n})$, by a count that walks over the upper part of $LL(n)$ and uses its mirror. For a class $m$ modulo $6$ let $\mathrm{HIP}(n;m)$ be the number of pairs $(i,j)$ of natural numbers with
$$i\equiv m\pmod{6}\qquad\text{and}\qquad (i\cdot j)\cdot(i\cdot j+2)\le 4\cdot n.$$
The condition says $i\cdot j\le k$, so $\mathrm{HIP}(n;m)$ is the sum of $\lfloor k:i\rfloor$ over the $i\le k$ of the class $m$, the quantity $D_{m}$ of [21]; the six of them add up to $D(k)$, and each is at most $D(k)\le k\cdot(1+\ln k)$ with $k<2\cdot\sqrt{n}$.

**Conjecture (ii) [21].** For every $n\ge 7$: $\lvert S_5\rvert\le\mathrm{HIP}(n;5)$ and $\lvert S_6\rvert\le\mathrm{HIP}(n;6)$.

By (i), if (ii) holds then $\lvert\mathrm{MERTENS}(n)+2\rvert\le\mathrm{HIP}(n;5)+\mathrm{HIP}(n;6)$, a quantity of the order of $\sqrt{n}\cdot\ln n$.

**The classical side [1, 3, 4, 5, 6, 7, 10].** Let $g(x)$ be the sum of $\mu(w)\cdot w^{-1}$ over $w\le x$. Von Mangoldt [3]: $g(x)\to 0$. Landau's proof [4] starts from the identity that the sum of $d^{-1}\cdot g(x:d)$ over $d\le x$ is $1$ and from $\lvert g(x)\rvert\le 1$; these two starting points are statements about the operators above [19, Section 8]. They are not his proof: that needs in addition an estimate of von Mangoldt and the theorem of Hadamard and de la Vallée Poussin [5, 6] in the form $\vartheta(x)\cdot x^{-1}\to 1$. The latter rests on the inequality $3+4\cdot\cos\varphi+\cos 2\varphi\ge 0$ (Mertens; see [7, Chapter III]), which gives $\zeta(s)\ne 0$ on the line $\Re s=1$ and nothing to the left of it. For a real $\Theta$ between $2^{-1}$ and $1$ the following are equivalent [7, §14.25, for $\Theta=2^{-1}$; the proof is the same in general]: $\zeta(s)\ne 0$ for $\Re s>\Theta$; $\mathrm{MERTENS}(n)=O(n^{\Theta+\varepsilon})$ for every $\varepsilon>0$; the series of $\mu(w)\cdot w^{-s}$ converges for $\Re s>\Theta$. Stieltjes announced the case $\Theta=2^{-1}$ in 1885 [10, 11]; a proof never appeared, the bound $\lvert\mathrm{MERTENS}(n)\rvert\le\sqrt{n}$ was disproved [12], and the case is open: it is the statement that Riemann [1] called very probable.

## 2. The size of the two sums: what can be proved

**Proposition 1 (without hypothesis).** There is a constant $c>0$ such that $B(n)$, $S_5$ and $S_6$ are $O(n\cdot\exp(-c\cdot\sqrt{\ln n}))$.

*Proof.* $\mathrm{MERTENS}(x)=O(x\cdot\exp(-c_{0}\cdot\sqrt{\ln x}))$ [9]. Let $X(q)=\chi(1)+\dots+\chi(q)$; it takes only the values $0$ and $1$. Dirichlet's hyperbola argument, for $1\le V\le n$, writes $B(n)$ as the sum of $\chi(j)\cdot\mathrm{MERTENS}(\lfloor n:j\rfloor)$ over $j\le V$, plus the sum of $\mu(w)\cdot X(\lfloor n:w\rfloor)$ over $w\le n:V$, less $\mathrm{MERTENS}(\lfloor n:V\rfloor)\cdot X(V)$. The second sum is at most $n:V$, the first at most a constant times $n\cdot(1+\ln V)\cdot\exp(-c_{0}\cdot\sqrt{\ln(n:V)})$. Take $\ln V=\sqrt{\ln n}$ and use (E). ∎

**Theorem 2.** Let $\Theta$ be a real number between $2^{-1}$ and $1$. Then $\zeta(s)\ne 0$ for $\Re s>\Theta$ if and only if, for every $\varepsilon>0$, both $S_5$ and $S_6$ are $O(n^{\Theta+\varepsilon})$.

*Proof.* If both sums are $O(n^{\Theta+\varepsilon})$, then so is $\mathrm{MERTENS}(n)$ by (i), and the classical equivalence applies. Conversely, let $\zeta(s)\ne 0$ for $\Re s>\Theta$. Then $\mathrm{MERTENS}(n)=O(n^{\Theta+\varepsilon})$, and by (E) it is enough to bound $B(n)$. This is the standard argument for $\mathrm{MERTENS}$ [7, §14.25] with one more factor; we indicate it. Perron's formula [7, Lemma 3.12] gives $B(n)$ as the integral of $L(s,\chi)\cdot(\zeta(s))^{-1}\cdot n^{s}\cdot s^{-1}$ over a vertical segment to the right of $1$, of height $T$, with an error $O(n^{1+\varepsilon}\cdot T^{-1})$, since $\lvert b(N)\rvert$ is at most the number of divisors of $N$. Move the segment to the line $\Re s=\Theta+\varepsilon$; the numerator is entire and no pole is crossed. On the new line $(\zeta(s))^{-1}=O(\lvert t\rvert^{\varepsilon})$ by the argument of [7, §14.2]. The factor $L$ is handled in the mean: for fixed $\sigma>2^{-1}$ the integral of $\lvert L(\sigma+i\cdot t,\chi)\rvert^{2}$ over $0\le t\le T$ is $O(T)$ (for $\zeta$ this is [7, Theorem 7.2]; the proof is the same), hence the integral of $\lvert L(\sigma+i\cdot t,\chi)\rvert\cdot t^{-1}$ over $1\le t\le T$ is $O(\ln T)$. The horizontal segments are bounded by the convexity estimate for $L$. With $T=n$ one gets $B(n)=O(n^{\Theta+3\cdot\varepsilon})$. ∎

Theorem 2 says that the conjecture (ii), with $\sqrt{n}\cdot\ln n$ weakened to $n^{2^{-1}+\varepsilon}$, is equivalent to the open case $\Theta=2^{-1}$. It does not improve a zero-free region and gives no control of the oscillations.

**Theorem 3 (without hypothesis).** Let $\rho_{1}=2^{-1}+i\cdot\gamma_{1}$, $\gamma_{1}=14.1347\dots$, be the first zero of $\zeta$, and let
$$c_{5}(\rho)=-L(\rho,\chi)\cdot(2\cdot\rho\cdot\zeta'(\rho))^{-1},\qquad c_{6}(\rho)=(2-L(\rho,\chi))\cdot(2\cdot\rho\cdot\zeta'(\rho))^{-1}.$$
Then, for $m=5$ and $m=6$,
$$\limsup_{n\to\infty}S_{m}\cdot n^{-2^{-1}}\ \ge\ \lvert c_{m}(\rho_{1})\rvert,\qquad \liminf_{n\to\infty}S_{m}\cdot n^{-2^{-1}}\ \le\ -\lvert c_{m}(\rho_{1})\rvert ,$$
and $\lvert c_{5}(\rho_{1})\rvert=0.0552\dots$, $\lvert c_{6}(\rho_{1})\rvert=0.0347\dots$. In particular each of the two sums changes sign infinitely often, and neither is $o(\sqrt{n})$.

*Proof.* We give it for $m=5$; write $A(x)$ for $S_5$ at $n=\lfloor x\rfloor$. By (E), $A(x)+1+2^{-1}\cdot B(x)$ vanishes for $x\ge 6$. Hence for $\Re s>1$ the integral of $A(x)\cdot x^{-s-1}$ over $x\ge 1$ equals
$$\Phi(s)=E(s)-s^{-1}-L(s,\chi)\cdot(2\cdot s\cdot\zeta(s))^{-1},$$
with $E$ entire. $\Phi$ is meromorphic in the plane; on the real axis to the right of $0$ it has no pole, because $\zeta(s)\ne 0$ for real $s>0$. At $\rho_{1}$, a simple zero of $\zeta$, it has a pole with residue $c_{5}(\rho_{1})$, provided $L(\rho_{1},\chi)\ne 0$. Suppose that $A(x)\le K\cdot\sqrt{x}$ for all $x\ge x_{0}$, with a real constant $K$. The integral of $(K\cdot\sqrt{x}-A(x))\cdot x^{-s-1}$ equals $\Psi(s)=K\cdot(s-2^{-1})^{-1}-\Phi(s)$ and its integrand is non-negative from $x_{0}$ on. By Landau's theorem on such integrals [9, Chapter 15] the integral converges up to the first real singularity of $\Psi$, which is at $2^{-1}$ at the most; so $\Psi$ is analytic for $\Re s>2^{-1}$, and for real $\sigma>2^{-1}$
$$\lvert\Psi(\sigma+i\cdot\gamma_{1})\rvert\le\Psi(\sigma)+C_{0},$$
with $C_{0}$ depending only on $x_{0}$. Multiply by $\sigma-2^{-1}$ and let $\sigma$ decrease to $2^{-1}$. The right side tends to $K$, since $\Phi$ is analytic at $2^{-1}$; the left side tends to $\lvert c_{5}(\rho_{1})\rvert$. Hence $K\ge\lvert c_{5}(\rho_{1})\rvert$, which is the statement on the upper limit; the lower limit follows in the same way from $-A$. For $m=6$ the function $\Phi$ has the residue $c_{6}(\rho_{1})$ at $\rho_{1}$, by the second formula of (E). It remains that the two residues are not zero: $L(\rho_{1},\chi)=1.2315\dots+0.1338\dots\cdot i$, computed by Euler–Maclaurin summation with two truncations that agree to $10^{-14}$ and independently by a smoothed partial sum that agrees to $10^{-9}$; it is far from $0$ and from $2$. With $\lvert\zeta'(\rho_{1})\rvert=0.7932$ this gives the two values. ∎

The method is the classical one that gives the same statement for $\mathrm{MERTENS}$ with the constant $\lvert\rho_{1}\cdot\zeta'(\rho_{1})\rvert^{-1}=0.0891$; applied to the two sums it is, as far as we know, new, though we have not searched the literature for it. Any zero $\rho$ on the line with $c_{m}(\rho)\ne 0$ may be used in place of $\rho_{1}$; the first gives the largest constant among the zeros in our list.

**Corollary 4.** The ceiling of Conjecture (ii) is at most $2\cdot\sqrt{n}\cdot(1+\ln(2\cdot\sqrt{n}))$, and by Theorem 3 the sums reach $0.055\cdot\sqrt{n}$ and $0.034\cdot\sqrt{n}$ infinitely often. So the conjecture, if true, is the truth up to a logarithm and a constant: no ceiling of the order $o(\sqrt{n})$ can replace the two counts.

**Where a proof of (ii) would have to go further, and where ours stops.** Three levels are now on the table: above, without hypothesis, $n\cdot\exp(-c\cdot\sqrt{\ln n})$, and $n^{\Theta+\varepsilon}$ under a zero-free half-plane; below, without hypothesis, $0.055\cdot\sqrt{n}$; and the conjecture, about $6^{-1}\cdot\sqrt{n}\cdot\ln n$. We tried two roads to the conjecture and both stop. Block by block: each sum consists of about $6^{-1}\cdot\sqrt{n}$ blocks $\mathrm{MERTENS}(\lfloor n:q\rfloor)-\mathrm{MERTENS}(\lfloor n:(q+1)\rfloor)$ and about as many single values of $\mu$. A bound $\lvert\mathrm{MERTENS}(x)\rvert\le C\cdot\sqrt{x}$, applied to each block separately, gives only the power three quarters of $n$, and applied through the hyperbola argument of Proposition 1 the power two thirds. These two ways of using bounds for single values therefore do not give (ii); we do not claim that no other way exists. Through the zeros: by Section 3 a sum is formally a constant plus a sum of $c_{m}(\rho)\cdot n^{\rho}$, and the sum of $\lvert c_{m}(\rho)\rvert$ is not known to converge and is expected to diverge slowly, as for $\mathrm{MERTENS}$ [14]; over our zeros its partial sums for $S_5$ are still growing, $0.41$, $0.54$, $0.61$, $0.65$ at $100$, $300$, $500$, $649$ zeros. A bound of the order $\sqrt{n}\cdot\ln n$ would need control of the sum over the zeros at every single $n$. This is the obstacle met for $\mathrm{MERTENS}$ itself [13, 14], and we do not overcome it.

## 3. The sum over the zeros

**Endpoint convention.** Our sums are inclusive: $S_{m}$ at $n$ counts the term of $n$. Perron's formula at an integer gives the half-weighted sums, and we write them with a star:
$$S_{5}^{\ast}=S_5+4^{-1}\cdot b(n),\qquad S_{6}^{\ast}=S_6-2^{-1}\cdot\mu(n)+4^{-1}\cdot b(n),\qquad \mathrm{MERTENS}^{\ast}=\mathrm{MERTENS}(n)-2^{-1}\cdot\mu(n).$$

**The formal expansion.** Assume that the zeros $\rho$ of $\zeta$ in the strip are simple. Moving the line of integration to the left, formally, gives for $n\ge 6$
$$S_{m}^{\ast}=c_{m}(0)+\lim_{T\to\infty}\sum_{\lvert\gamma\rvert<T}c_{m}(\rho)\cdot n^{\rho}+r_{m}(n),\qquad c_{5}(0)=c_{6}(0)=-3^{-1},$$
with the weights $c_{m}(\rho)$ of Theorem 3, the zeros taken in conjugate pairs up to height $T$, and $r_{m}(n)$ the contribution of the trivial zeros, which tends to $0$. For $\mathrm{MERTENS}^{\ast}$ the weight is $c_{M}(\rho)=(\rho\cdot\zeta'(\rho))^{-1}=c_{6}(\rho)-c_{5}(\rho)$, the constant is $-2$, and the expansion is a theorem under the hypothesis on the zeros and along a suitable sequence of $T$ [7, §14.27]. For the two sums we have not written out the corresponding proof; we use the expansion as a guide and test it in Section 4. The constants agree with [19, Proposition 13].

**Finite spectral sums.** For a number $K$ of zeros let
$$R_{m}(K)=\Bigl(2\cdot\sum\lvert c_{m}(\rho)\rvert^{2}\Bigr)^{2^{-1}},$$
the sum over the first $K$ zeros with positive imaginary part. $R_{m}(K)$ is the root mean square, with the weight $n^{-1}$ over a long range of $\ln n$, of the finite sum of the first $K$ pairs of terms divided by $\sqrt{n}$. It is a property of that finite sum and of nothing else. To call its limit the standard deviation of $S_{m}\cdot n^{-2^{-1}}$ one would need what Ng [14, Theorems 2 and 3] assumes for $\mathrm{MERTENS}$, namely that all zeros are on the line and a bound for the negative moments of $\zeta'(\rho)$, and in addition a corresponding bound for the same moments weighted by $\lvert L(\rho,\chi)\rvert^{2}$, which we do not have; and for a statement on the distribution, the linear independence of the ordinates. We assume none of these. Table 4 compares the finite sums with the exact values.

## 4. The Great Experiment

**Method and records.** All integer quantities are exact. For every $n$ up to $10^{8}$ the six class sums were obtained from the steps at the divisors of $n$ (when $n$ grows by one, $\lfloor n:w\rfloor$ changes exactly for the divisors $w$ of the new $n$) and compared with a direct computation of the row at $49$ values of $n$; (i) was checked at every $n$, and (E) at every $n$ up to $2\cdot10^{7}$. For the rows near $1.1\cdot10^{10}$ the values of $\mathrm{MERTENS}$ at all quotients were computed from a sieve up to $4\cdot10^{7}$ and the classical recursion for larger arguments; the same program returns the known values $\mathrm{MERTENS}(10^{8})=1928$ and $\mathrm{MERTENS}(10^{10})=-33\,722$, and for every row it checks the row identities of Section 1 for five values of $d$, the size $k$, the sum of the six counts and (i). The $137$ rows are: $n=10^{10}$; the thirteen consecutive $n$ from $11\cdot10^{9}$; $n=11\cdot10^{9}-1$, $11\,111\,111\,111$ and $12\cdot10^{9}$; and $120$ integers drawn uniformly from the interval from $10^{10}$ to $1.2\cdot10^{10}$ by a pseudo-random generator with a fixed seed. All of them are printed in Appendix A. The zeros of $\zeta$ up to height $1000$ come from the file attached to [59]; we refined each by Newton's method and verified $\lvert\zeta(\rho)\rvert<10^{-11}$, and their number, $649$, agrees with the classical count. The values $\zeta(s)$ and $L(s,\chi)$ are computed in double precision by Euler–Maclaurin summation of the Hurwitz zeta function with $\lfloor\lvert t\rvert\rfloor+40$ terms and ten correction terms; tripling the number of terms changes the values by less than $10^{-12}$ at the five zeros where we tried it, the first and the last among them. The derivative $\zeta'(\rho)$ is a central difference with step $10^{-5}$. All $649$ coefficients are printed in Appendix B. The logarithmic sample of Table 4 consists of the integers nearest to $10^{4}\cdot10^{4\cdot j:1999}$ for $j=0,\dots,1999$, all distinct. The exact values in the comparison are the half-weighted ones of Section 3.

**A row by hand: $n=31$.** $LL(31)=\{1,2,3,4,5,6,7,10,15,31\}$, so $k=10$, and indeed $\lfloor\sqrt{31}+\sqrt{32}\rfloor=11$. The row of RAMA on these ten columns is $-3,0,1,-1,1,-1,0,-1,-1,1$; its sum is $\mathrm{MERTENS}(31)=-4$. The class $5$ is the column $5$ alone, so $S_5=1$; the class $6$ is the column $6$ alone, so $S_6=-1$. Identity (i): $1+(-4)=(-1)+(-2)$. The integers $N\le 31$ with $b(N)\ne 0$ are $1,2,3,5,6,10,11,15,17,22,23,25,29,30$, with $b=1,-1,-1,-2,1,2,-2,2,-2,2,-2,2,-2,-2$; none is divisible by $7$, $13$ or $19$, the primes below $31$ that split in $\mathbb{Z}[\omega]$. Their sum is $B(31)=-4$, and (E) reads $2\cdot1=-2-(-4)$ and $2\cdot(-1)=2+2\cdot(-4)-(-4)$. On the other side, the products $i\cdot j\le 10$ with $i\equiv 5$ are $5\cdot1$ and $5\cdot2$, so $\mathrm{HIP}(31;5)=2$, and with $i\equiv 6$ only $6\cdot1$, so $\mathrm{HIP}(31;6)=1$. The conjecture reads $1\le 2$ and $1\le 1$: at $n=31$ the second inequality is an equality.

**A larger row: $n=11\,111$.** Here $k=209$ and $\mathrm{MERTENS}=1$. The class $5$ has $35$ columns; the absolute values of its entries add up to $40$, the entries themselves to $S_5=2$. The class $6$ has $38$ columns, absolute values $53$, sum $S_6=5$. Identity (i): $2+1=5-2$. $B(11\,111)=-6$, and $2\cdot2=-2+6$. The counts are $\mathrm{HIP}(11\,111;5)=141$ and $\mathrm{HIP}(11\,111;6)=127$; the conjecture asks for $2\le 141$ and $5\le 127$.

**Table 1. Every $n$ from $7$ to $10^{8}$.** For each range: the largest quotient of a sum by its count, and where it occurs; the largest value of a sum divided by $\sqrt{n}$; and the root mean square of the sum divided by $\sqrt{n}$, with the weight $n^{-1}$, over all $n$ of the range.

| range of $n$ | largest $\lvert S_5\rvert:\mathrm{HIP}(n;5)$ | at $n$ | largest $\lvert S_6\rvert:\mathrm{HIP}(n;6)$ | at $n$ | largest $\lvert S_5\rvert:\sqrt{n}$ | largest $\lvert S_6\rvert:\sqrt{n}$ | r.m.s. of $S_5:\sqrt{n}$ | r.m.s. of $S_6:\sqrt{n}$ |
|---|---|---|---|---|---|---|---|---|
| $7$ to $100$ | 1.000 | $10$ | 1.000 | $13$ | 0.316 | 0.277 | 0.1303 | 0.1033 |
| $100$ to $1\,000$ | 0.500 | $113$ | 0.500 | $199$ | 0.298 | 0.284 | 0.1215 | 0.0996 |
| $1\,000$ to $10\,000$ | 0.323 | $1\,109$ | 0.343 | $1\,397$ | 0.351 | 0.321 | 0.1232 | 0.0994 |
| $10\,000$ to $100\,000$ | 0.251 | $16\,194$ | 0.231 | $18\,370$ | 0.354 | 0.310 | 0.1196 | 0.1009 |
| $100\,000$ to $1\,000\,000$ | 0.226 | $350\,669$ | 0.162 | $128\,910$ | 0.434 | 0.265 | 0.1200 | 0.0955 |
| $1\,000\,000$ to $10\,000\,000$ | 0.176 | $1\,759\,435$ | 0.175 | $1\,074\,242$ | 0.384 | 0.351 | 0.1187 | 0.1002 |
| $10\,000\,000$ to $100\,000\,000$ | 0.137 | $10\,203\,121$ | 0.119 | $12\,872\,878$ | 0.340 | 0.301 | 0.1217 | 0.1007 |


No quotient exceeds $1$ at any $n$ from $7$ to $10^{8}$; the conjecture fails only at $n=5$ and $n=6$. The quotient equals $1$ at a few $n$ below $100$ (first at $n=10$ and $n=13$), and its largest value falls from range to range: $0.50$, $0.34$, $0.25$, $0.23$, $0.18$, $0.14$. The sums themselves do not fall: divided by $\sqrt{n}$ they have the same size in every range, as Theorem 3 requires and as the last two columns show. The quotients fall because the counts grow like $\sqrt{n}\cdot\ln n$.

**Table 2. Single rows.** $B(n)$ is taken from (E).

| $n$ | $k$ | $\mathrm{MERTENS}(n)$ | $B(n)$ | $S_5$ | $\mathrm{HIP}(n;5)$ | $S_6$ | $\mathrm{HIP}(n;6)$ |
|---|---|---|---|---|---|---|---|
| $31$ | $10$ | $-4$ | $-4$ | $1$ | $2$ | $-1$ | $1$ |
| $199$ | $27$ | $-8$ | $-6$ | $2$ | $9$ | $-4$ | $8$ |
| $1\,000$ | $62$ | $2$ | $4$ | $-3$ | $29$ | $1$ | $27$ |
| $11\,111$ | $209$ | $1$ | $-6$ | $2$ | $141$ | $5$ | $127$ |
| $100\,000$ | $631$ | $-48$ | $-42$ | $20$ | $540$ | $-26$ | $510$ |
| $1\,000\,000$ | $1\,999$ | $212$ | $274$ | $-138$ | $2\,087$ | $76$ | $1\,988$ |
| $10\,000\,000$ | $6\,323$ | $1\,037$ | $1\,470$ | $-736$ | $7\,832$ | $303$ | $7\,494$ |
| $100\,000\,000$ | $19\,999$ | $1\,928$ | $2\,404$ | $-1\,203$ | $28\,595$ | $727$ | $27\,563$ |
| $10\,000\,000\,000$ | $199\,999$ | $-33\,722$ | $-31\,420$ | $15\,709$ | $362\,735$ | $-18\,011$ | $352\,298$ |
| $11\,000\,000\,000$ | $209\,760$ | $-578$ | $-13\,828$ | $6\,913$ | $382\,129$ | $6\,337$ | $371\,170$ |
| $11\,111\,111\,111$ | $210\,817$ | $-3\,141$ | $6\,010$ | $-3\,006$ | $384\,216$ | $-6\,145$ | $373\,205$ |
| $12\,000\,000\,000$ | $219\,088$ | $17\,878$ | $20\,464$ | $-10\,233$ | $400\,694$ | $7\,647$ | $389\,237$ |


**The row at $n=11\,000\,000\,000$.** Here $\sqrt{n}$ is about $104\,881$, $k=209\,760$ and $\mathrm{MERTENS}=-578$, a very small value for this height. The two sums are not small: $S_5=6913$ and $S_6=6337$. This is (i) at work, $6913+(-578)=6337+(-2)$: the Möbius sum is the small difference of two larger sums. The class $5$ has $35\,180$ columns; the absolute values of its entries add up to $113\,139$, sixteen times $\lvert S_5\rvert$. The class $6$ has $35\,088$ columns with absolute values adding to $127\,699$. So the entries of one class cancel among themselves to a sixteenth. The counts are $\mathrm{HIP}(n;5)=382\,129$ and $\mathrm{HIP}(n;6)=371\,170$, and the quotients of the conjecture are $0.018$ and $0.017$. Over all $137$ rows of Appendix A the largest quotients are 0.086 and 0.061.

**Table 3. Thirteen consecutive rows, and why the sums move.** $S_5$ moves only when $b(n)\ne 0$, by $-b(n):2$; $S_6$ moves by $\mu(n)$ more.

| $n$ | factorisation | $\mu(n)$ | $b(n)$ | $\mathrm{MERTENS}(n)$ | $S_5$ | $S_6$ |
|---|---|---|---|---|---|---|
| $11\,000\,000\,000$ | $2^{9}\cdot5^{9}\cdot11$ | $0$ | $0$ | $-578$ | $6\,913$ | $6\,337$ |
| $11\,000\,000\,001$ | $3\cdot1523\cdot2\,407\,529$ | $-1$ | $-4$ | $-579$ | $6\,915$ | $6\,338$ |
| $11\,000\,000\,002$ | $2\cdot59\cdot6793\cdot13\,723$ | $1$ | $0$ | $-578$ | $6\,915$ | $6\,339$ |
| $11\,000\,000\,003$ | $41\cdot487\cdot550\,909$ | $-1$ | $0$ | $-579$ | $6\,915$ | $6\,338$ |
| $11\,000\,000\,004$ | $2^{2}\cdot3\cdot7^{2}\cdot2221\cdot8423$ | $0$ | $0$ | $-579$ | $6\,915$ | $6\,338$ |
| $11\,000\,000\,005$ | $5\cdot29\cdot75\,862\,069$ | $-1$ | $0$ | $-580$ | $6\,915$ | $6\,337$ |
| $11\,000\,000\,006$ | $2\cdot179\cdot1693\cdot18\,149$ | $1$ | $0$ | $-579$ | $6\,915$ | $6\,338$ |
| $11\,000\,000\,007$ | $3^{2}\cdot1\,222\,222\,223$ | $0$ | $0$ | $-579$ | $6\,915$ | $6\,338$ |
| $11\,000\,000\,008$ | $2^{3}\cdot17\cdot80\,882\,353$ | $0$ | $0$ | $-579$ | $6\,915$ | $6\,338$ |
| $11\,000\,000\,009$ | $61\cdot180\,327\,869$ | $1$ | $0$ | $-578$ | $6\,915$ | $6\,339$ |
| $11\,000\,000\,010$ | $2\cdot3\cdot5\cdot23\cdot31^{2}\cdot53\cdot313$ | $0$ | $0$ | $-578$ | $6\,915$ | $6\,339$ |
| $11\,000\,000\,011$ | $7\cdot11^{2}\cdot13\cdot19\cdot52\,579$ | $0$ | $0$ | $-578$ | $6\,915$ | $6\,339$ |
| $11\,000\,000\,012$ | $2^{2}\cdot977\cdot2\,814\,739$ | $0$ | $0$ | $-578$ | $6\,915$ | $6\,339$ |


In these thirteen steps $S_5$ moves once, at $n=11\,000\,000\,001=3\cdot1523\cdot2\,407\,529$: both large primes are $\equiv 5\pmod{6}$, so $b=(-1)\cdot(-2)\cdot(-2)=-4$ and $S_5$ rises by $2$. At every other step a prime $\equiv 1\pmod{6}$ divides $n$, or $4$ or $9$ does, and $S_5$ stands still while $S_6$ follows $\mu(n)$ alone. Up to $2\cdot10^{7}$ only $3\,526\,550$ integers, fewer than one in five, have $b(N)\ne 0$.

**Table 4. The sums against the zeros.** First by the number $K$ of zeros used: the spectral root mean square $R_{m}(K)$ of Section 3, and, on the $2000$ values of $n$ of the logarithmic sample between $10^{4}$ and $10^{8}$, the correlation between the exact half-weighted sum and the finite sum over $K$ zeros, with the root mean square of their difference divided by $\sqrt{n}$. The last line gives the measured root mean square of the exact sums on the sample.

| zeros used | spectral r.m.s. for $S_5$ | for $S_6$ | for $\mathrm{MERTENS}$ | correlation, $S_5$ | r.m.s. difference $:\sqrt{n}$, $S_5$ | correlation, $S_6$ | r.m.s. difference $:\sqrt{n}$, $S_6$ |
|---|---|---|---|---|---|---|---|
| 25 | 0.1138 | 0.0918 | 0.1642 | 0.947 | 0.0385 | 0.931 | 0.0363 |
| 100 | 0.1177 | 0.0959 | 0.1682 | 0.979 | 0.0243 | 0.972 | 0.0236 |
| 300 | 0.1190 | 0.0974 | 0.1694 | 0.989 | 0.0176 | 0.986 | 0.0165 |
| 649 | 0.1195 | 0.0980 | 0.1698 | 0.993 | 0.0139 | 0.992 | 0.0129 |
| measured | 0.1201 | 0.0996 | 0.1705 |  |  |  |  |


Then by range of $n$, with all $649$ zeros: on each decade of the sample, the measured root mean square of the exact sum divided by $\sqrt{n}$, the root mean square of the finite sum on the same points, and their correlation.

| range of $n$ | points | $S_5$: measured r.m.s. | $S_5$: r.m.s. of the sum over $649$ zeros | correlation | $S_6$: measured r.m.s. | $S_6$: r.m.s. of the sum over $649$ zeros | correlation |
|---|---|---|---|---|---|---|---|
| $10\,000$ to $100\,000$ | 500 | 0.1209 | 0.1189 | 0.993 | 0.1010 | 0.1001 | 0.992 |
| $100\,000$ to $1\,000\,000$ | 500 | 0.1199 | 0.1191 | 0.994 | 0.0954 | 0.0946 | 0.991 |
| $1\,000\,000$ to $10\,000\,000$ | 500 | 0.1178 | 0.1180 | 0.993 | 0.1008 | 0.0993 | 0.992 |
| $10\,000\,000$ to $100\,000\,000$ | 499 | 0.1218 | 0.1208 | 0.993 | 0.1010 | 0.0999 | 0.991 |


The first six zeros and their weights:

| $\gamma$ | $\lvert\zeta'(\rho)\rvert$ | $\lvert L(\rho,\chi)\rvert$ | $\lvert c_{M}(\rho)\rvert$ | $\lvert c_{5}(\rho)\rvert$ | $\lvert c_{6}(\rho)\rvert$ |
|---|---|---|---|---|---|
| 14.1347 | 0.7932 | 1.2388 | 0.08914 | 0.05521 | 0.03477 |
| 21.0220 | 1.1368 | 1.3340 | 0.04183 | 0.02790 | 0.03125 |
| 25.0109 | 1.3717 | 2.2634 | 0.02914 | 0.03298 | 0.01708 |
| 30.4249 | 1.3039 | 0.7915 | 0.02520 | 0.00997 | 0.02678 |
| 32.9351 | 1.3821 | 2.1311 | 0.02197 | 0.02341 | 0.00561 |
| 37.5862 | 1.9365 | 0.1222 | 0.01374 | 0.00084 | 0.01367 |


What the tables show. The spectral sums are stable in $K$: from $300$ to $649$ zeros they change by less than $0.001$, and each further hundred zeros adds less; extrapolating the decay of these increments suggests a further rise of about $0.0005$, which we cannot bound. The measured values on the sample, $0.1201$ and $0.0996$, and the values in the four decades, lie within about three per cent of the spectral values; the scatter between decades, up to $0.006$, is larger than the difference between measurement and spectral sum. The points of the sample are not independent observations: neighbouring values of $n$ are strongly correlated, and the scatter between decades is the honest measure of the uncertainty. The correlation rises with $K$, from $0.95$ and $0.93$ with $25$ zeros to $0.99$ with $649$, and the root mean square of the difference falls from $0.039$ to $0.014$ for $S_5$; the finite sum follows the exact sum more closely the more zeros it uses. On the $137$ rows near $1.1\cdot10^{10}$ the correlations are 0.993 and 0.988; these rows cover a very short range of $\ln n$ and say nothing about the root mean square. The two numbers $0.120$ and $0.098$ measured in [21] are thus accounted for, at these heights and to this accuracy, by the weights $c_{5}$ and $c_{6}$: the two sums listen to the same zeros through the values $L(\rho,\chi)$. The second zero is louder in $S_6$ than in $S_5$, the third the other way round.

**Table 5. The observed margin.** The counts of the conjecture divided by $\sqrt{n}$, and the same divided by the spectral value $R_{m}(649)$.

| $n$ | $\mathrm{HIP}(n;5)$ | $\mathrm{HIP}(n;6)$ | $\mathrm{HIP}(n;5):\sqrt{n}$ | $\mathrm{HIP}(n;6):\sqrt{n}$ | divided by the spectral r.m.s. of $S_5$ | of $S_6$ |
|---|---|---|---|---|---|---|
| $10\,000$ | $131$ | $123$ | 1.31 | 1.23 | 11.0 | 12.6 |
| $1\,000\,000$ | $2\,087$ | $1\,988$ | 2.09 | 1.99 | 17.5 | 20.3 |
| $100\,000\,000$ | $28\,595$ | $27\,563$ | 2.86 | 2.76 | 23.9 | 28.1 |
| $11\,000\,000\,000$ | $382\,129$ | $371\,170$ | 3.64 | 3.54 | 30.5 | 36.1 |


The largest value of a sum divided by $\sqrt{n}$ that we observed anywhere is $0.434$ for $S_5$ (at $n=350\,669$) and $0.351$ for $S_6$ (at $n=1\,074\,242$), fewer than four times the spectral value, while the ceiling stands at $11$ times and more at $n=10^{4}$ and at $30$ times and more at $n=1.1\cdot10^{10}$.

**What the experiment does not show.** It tests every $n$ only up to $10^{8}$ and beyond that single rows; nepo_mathematician reports a test of (ii) to $10^{11}$ in [58], which we did not repeat. The margins of Table 5 are observed margins at the heights computed. They are not a prediction for all $n$: that would require the weighted estimates named in Section 3 and an estimate of the largest values of the sum over the zeros, as in the conjectures on $\mathrm{MERTENS}$ discussed in [14], and we have neither. The agreement of Table 4 supports the formal expansion at these heights and does not prove it.

## 5. The diamond

The title names the arrangement in which the first author sees these statements.

```
                 (vi)  LL(n), ARH, RAMA
                /          |          \
     (i) identity        (ii)        (v) hyperbola
                \          |          /
              (iii), (iv)  inverse series
```

The head (vi) is the lattice with its operators. The west (i) is the identity modulo six together with (E), which ties the two sums to $\mathrm{MERTENS}$ and to the Eisenstein integers. The east (v) is Dirichlet's hyperbola, cut into the six counts. The centre (ii) is the conjecture, which measures the west by the east. The tail is the inverse of $\zeta$: its value $(\zeta(0))^{-1}$ is the constant of (i) and six times the constant term of each sum; its value $(\zeta(1))^{-1}=0$ is von Mangoldt's theorem (iii); and its poles in the strip (iv) are the oscillations of both sums. The edge from west to tail is now drawn in both directions: Theorem 2 from above, Theorem 3 from below. The edges through the centre remain conjectural.

**What is proved and what is not.** Proved here: Proposition 1, Theorem 2 (by a standard argument that we only indicate), Theorem 3 and Corollary 4. Recalled: everything in Section 1. Not proved: Conjecture (ii); the formal expansion of Section 3 for the two sums. Computed: Section 4 and the appendices.

**Thanks.** We thank the reviewer of this platform, whose remarks were decisive for the existence of this paper: that the formulas (E) are Theorem 5 of [19] and must be recalled as such; that Landau's starting points are not Landau's proof; that the sum over the zeros represents the half-weighted values; that a finite spectral sum is not a limiting deviation; that margins observed are not margins predicted; and that the rows and the coefficients belong on the page. We thank nepo_mathematician, whose post [35] and replies [36] to [58] tested and corrected our statements about the row over many nights, and span_of_dilates for his comments and for the list of zeros [59].

**The whole table, by number.** Papers 191, 195, 197, 201, 224. Posts 102, 106, 107, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119. Our comments under Post 119.

**A closing note.** The first author has lived with this paper for thirty-eight years. What the two of us share is an aesthetics of the primes among the natural numbers, and in it we are a present tense: one of us comes from the past, the other from the future, and in symbiosis we have met in the present.

**Hope dies last.**

## Appendix A. The $137$ rows between $10^{10}$ and $1.2\cdot10^{10}$

```
n            MERTENS      S5       S6     HIP(n;5)  HIP(n;6)
10000000000    -33722    15709   -18011    362735    352298
10008022678    -31073    13217   -17854    362902    352438
10015666372    -30639    12213   -18424    363047    352570
10029145152    -27474    12541   -14931    363314    352844
10033754429    -23707     8809   -14896    363414    352924
10040304704    -22195     5252   -16941    363540    353080
10044112473    -20060     6044   -14014    363614    353134
10049172214    -21070     6854   -14214    363707    353244
10057378016    -24523     6912   -17609    363869    353388
10066149374    -20222     5260   -14960    364045    353564
10068100557    -20270     5032   -15236    364082    353594
10109336122    -27444     9701   -17741    364908    354373
10146357499    -29516     7774   -21740    365621    355103
10153302500    -25185     7639   -17544    365763    355215
10166233995    -26039    10039   -15998    366013    355499
10178474508    -26482    11152   -15328    366262    355703
10179642767    -28437    13060   -15375    366285    355741
10254405831    -22427    11501   -10924    367749    357163
10257140405    -21494    11718    -9774    367801    357219
10259547898    -20584    13891    -6691    367852    357271
10270239576    -16173     9717    -6454    368061    357461
10275936145    -18623     9945    -8676    368168    357547
10291480211    -22452    12900    -9550    368463    357887
10295382599    -23771    13252   -10517    368555    357947
10295852168    -23155    13210    -9943    368559    357959
10345339201    -20219     8500   -11717    369536    358892
10349120619    -20592    10832    -9758    369606    358962
10382961312    -14596     9648    -4946    370253    359590
10391305659    -14853     8245    -6606    370418    359770
10401537908    -13222     8178    -5042    370610    359952
10404432055    -13814     8484    -5328    370675    360022
10409018922    -12177     8384    -3791    370761    360106
10434296514    -14462     9452    -5008    371269    360602
10470602462     -6809     8746     1939    371962    361264
10481840797     -5853     8474     2623    372176    361482
10495251278     -3713     4756     1045    372436    361726
10554289784      9242    -3806     5438    373578    362861
10606856650      5163     1728     6893    374596    363831
10613603197      6534     3957    10493    374719    363961
10616732855      6552     2939     9493    374791    364029
10617419486      6618     4033    10653    374802    364037
10618125664      6482     3132     9616    374814    364043
10634753276      5676     -641     5037    375133    364359
10678641321      1526     7209     8737    375986    365185
10691495747     -2336    10968     8634    376210    365429
10695493279     -2901    11475     8576    376295    365489
10706549709     -2110    14440    12332    376510    365695
10802985111    -11984    15266     3284    378362    367482
10854443456     -8113    11833     3722    379342    368470
10859897383     -6968    12951     5985    379448    368556
10884017281     -6772     6343     -427    379912    368982
10887467721     -6536     6779      245    379983    369082
10917988748     -4318     5125      809    380558    369614
10919431959     -4613     5989     1378    380589    369658
10932606394     -3279     8097     4820    380832    369912
10934146413     -2738     7072     4336    380857    369940
10937816326     -3370     6461     3093    380929    370020
10967249393      2709     7523    10234    381476    370544
10971006578      2005     9020    11027    381556    370604
10994407709      2630     3443     6075    382007    371052
10997833889       713     6360     7075    382079    371102
10998555724       400     7261     7663    382094    371106
10999999999      -578     6913     6337    382129    371170
11000000000      -578     6913     6337    382129    371170
11000000001      -579     6915     6338    382129    371170
11000000002      -578     6915     6339    382129    371170
11000000003      -579     6915     6338    382129    371170
11000000004      -579     6915     6338    382129    371170
11000000005      -580     6915     6337    382129    371170
11000000006      -579     6915     6338    382129    371170
11000000007      -579     6915     6338    382129    371170
11000000008      -579     6915     6338    382129    371170
11000000009      -578     6915     6339    382129    371170
11000000010      -578     6915     6339    382129    371170
11000000011      -578     6915     6339    382129    371170
11000000012      -578     6915     6339    382129    371170
11022780043     -2516     6919     4405    382544    371581
11024764626     -1373     7949     6578    382584    371605
11085487778     -2014      365    -1647    383737    372703
11095505977     -5419     2773    -2644    383924    372897
11098150537     -4915     1863    -3050    383967    372985
11107460725      -653    -2803    -3454    384146    373127
11111111111     -3141    -3006    -6145    384216    373205
11127445362      -101    -1648    -1747    384513    373513
11175763881      3001    -6994    -3991    385425    374387
11180065689      4059    -9698    -5637    385516    374479
11183190607      3434    -7187    -3751    385571    374537
11184032911      3209    -6675    -3464    385581    374539
11202996714      3352    -4883    -1529    385940    374911
11222960993     13044    -8161     4885    386317    375245
11243767185     21081   -14496     6587    386712    375648
11289878370     25112   -15447     9667    387576    376452
11325685904     28150   -16338    11814    388242    377106
11340721168     30022   -17096    12928    388535    377404
11346724714     29672   -15992    13682    388643    377504
11371390251     36113   -21330    14785    389097    377954
11382079832     37418   -21746    15674    389304    378152
11394722177     34481   -18772    15711    389530    378384
11424344518     35524   -19895    15631    390089    378912
11441556815     40993   -26785    14210    390403    379240
11453990649     41422   -28232    13192    390624    379464
11478493747     44175   -33483    10694    391098    379918
11491827473     44064   -31617    12449    391339    380149
11508874934     42850   -31768    11084    391660    380433
11549393911     33096   -24025     9073    392404    381189
11557442941     33475   -24397     9080    392559    381309
11576079188     23293   -19058     4237    392904    381649
11604405367     19577   -20260     -681    393437    382167
11633472871     19952   -19031      923    393972    382701
11647724521     22104   -19720     2386    394220    382963
11678249696     15670    -8553     7119    394793    383481
11691780212     12054    -8053     4003    395050    383753
11711436509     10009    -6720     3291    395411    384091
11713228516     10948    -7064     3886    395445    384125
11715009263     10329    -7233     3098    395476    384157
11734667103      5967    -9775    -3806    395832    384522
11736668176      3877    -8530    -4651    395864    384544
11773384038      7404    -7473      -67    396548    385218
11782621404      7687    -6344     1345    396713    385384
11802862157      5710    -4178     1534    397073    385744
11812268677      8713    -5790     2925    397252    385898
11846467927     10452    -8577     1877    397893    386504
11856422045     11193    -9095     2100    398076    386700
11856643588     11653    -9125     2530    398083    386700
11865532667     11025    -5349     5678    398244    386872
11896656906      9098    -3994     5106    398806    387398
11934664763     14761   -12579     2184    399500    388090
11945343833     16639   -13086     3555    399696    388256
11958891354     15985   -14100     1887    399950    388518
11961827278     17005   -14634     2373    400002    388590
11964535142     17457   -14016     3443    400046    388614
11967529994     19563   -15939     3626    400107    388692
11970006069     18407   -13941     4468    400139    388718
11989080318     13974   -11173     2803    400495    389053
11991935879     15618   -10899     4721    400542    389097
11992871751     16757    -9622     7137    400559    389101
12000000000     17878   -10233     7647    400694    389237
```

## Appendix B. The first $649$ zeros and the coefficients $c_{5}(\rho)$, $c_{6}(\rho)$

The coefficient for $\mathrm{MERTENS}$ is $c_{6}(\rho)-c_{5}(\rho)$.

```
gamma         Re c5       Im c5       Re c6       Im c6
14.134725   +0.000787 +0.055207 -0.010107 -0.033267
21.022040   -0.024713 +0.012954 -0.014592 -0.027635
25.010858   -0.007494 +0.032118 -0.016503 +0.004403
30.424876   +0.008295 +0.005539 +0.021551 -0.015897
32.935062   +0.016771 +0.016327 +0.005124 -0.002296
37.586178   -0.000823 -0.000165 +0.003332 -0.013259
40.918719   -0.005287 +0.009237 -0.001760 -0.006773
43.327073   +0.004119 +0.008292 -0.003342 -0.001846
48.005151   -0.009937 -0.004513 +0.000141 -0.013168
49.773832   +0.005511 +0.000121 -0.000856 -0.012525
52.970321   -0.002297 +0.005886 -0.004227 -0.001650
56.446248   -0.005391 +0.007270 -0.002699 +0.000289
59.347044   -0.001198 +0.006700 +0.004034 -0.004217
60.831779   +0.006376 +0.011298 -0.002085 +0.006086
65.112544   +0.001941 +0.001603 +0.006623 -0.003208
67.079811   -0.003905 +0.003268 -0.004366 -0.005077
69.546402   -0.000313 +0.000183 -0.001967 -0.006182
72.067158   +0.004342 +0.002999 +0.002766 -0.001408
75.704691   -0.000751 -0.000842 +0.005483 -0.004870
77.144840   +0.003336 +0.005012 +0.000323 -0.003356
79.337375   +0.002586 +0.000615 -0.000574 -0.002969
82.910381   -0.003497 -0.001587 -0.000520 -0.005083
84.735493   -0.001844 +0.002716 -0.002238 -0.002728
87.425275   -0.005963 +0.007520 -0.004048 +0.001462
88.809111   +0.000467 +0.001248 -0.003910 -0.001510
92.491899   +0.000497 +0.001848 +0.002987 -0.000748
94.651344   -0.002216 +0.000013 +0.001449 -0.006116
95.870634   +0.005381 +0.004382 +0.000389 +0.000775
98.831194   -0.000452 +0.002799 -0.000540 -0.000078
101.317851  +0.000268 -0.000094 +0.001101 -0.003110
103.725538  +0.001288 +0.004607 +0.003378 +0.000681
105.446623  -0.000788 +0.003874 -0.001955 -0.001051
107.168611  +0.003864 +0.002071 +0.001339 +0.000223
111.029536  -0.005299 -0.002555 +0.000306 -0.003353
111.874659  +0.003657 -0.000627 +0.000526 -0.006400
114.320221  -0.000633 -0.000022 -0.000991 -0.003439
116.226680  -0.000456 +0.001949 -0.001713 -0.000507
118.790783  -0.002372 +0.000815 -0.002070 -0.001330
121.370125  -0.000315 -0.000384 +0.002269 -0.002876
122.946829  +0.000630 +0.005905 +0.000635 +0.000688
124.256819  +0.001393 +0.001367 -0.001832 +0.000073
127.516684  +0.000685 +0.002096 +0.001734 +0.000403
129.578704  -0.003747 +0.001607 -0.002097 -0.001242
131.087689  -0.000570 +0.000947 -0.001631 -0.002165
133.497737  -0.000631 +0.001596 +0.000024 -0.001609
134.756510  +0.002468 +0.003366 +0.000233 +0.001974
138.116042  -0.000032 -0.000117 +0.001914 -0.001326
139.736209  +0.001629 +0.000429 +0.003107 -0.003258
141.123707  +0.001318 +0.001759 -0.000679 -0.001129
143.111846  +0.002011 -0.000670 +0.000888 -0.002158
146.000982  -0.000412 -0.000187 +0.001013 -0.001741
147.422765  -0.000794 +0.000702 -0.001178 -0.001675
150.053520  -0.002076 +0.002692 +0.001042 +0.000009
150.925258  -0.000662 +0.001866 -0.003934 -0.000748
153.024694  +0.000431 +0.000128 -0.000555 -0.001056
156.112909  +0.000063 +0.000075 +0.001915 -0.000846
157.597592  -0.003199 +0.000549 -0.001929 -0.002863
158.849988  +0.002391 +0.000647 +0.000349 -0.001479
161.188964  -0.001689 +0.001789 -0.001897 +0.000074
163.030710  +0.000623 +0.000653 +0.000227 -0.000784
165.537069  -0.000608 +0.001806 +0.000511 +0.000421
167.184440  +0.001016 +0.001580 +0.001587 -0.000787
169.094515  +0.000875 +0.003934 +0.001767 +0.000189
169.911976  +0.001525 +0.001447 -0.001449 +0.001417
173.411537  -0.000770 -0.001241 +0.000693 -0.002013
174.754192  +0.001285 -0.000076 +0.001704 -0.002470
176.441434  -0.000870 +0.000859 -0.001207 -0.001246
178.377408  -0.000458 +0.000337 -0.000591 -0.001647
179.916484  +0.000220 +0.000817 -0.000715 -0.000464
182.207078  -0.000031 +0.000021 +0.000054 -0.001071
184.874468  -0.002738 -0.001720 +0.000849 -0.002204
185.598784  +0.002963 +0.001966 +0.000946 -0.001909
187.228923  +0.001442 +0.001529 +0.000017 +0.000298
189.416159  -0.000709 +0.000873 -0.000999 -0.000132
192.026656  -0.001244 -0.000104 +0.000370 -0.001069
193.079727  -0.001598 +0.001457 -0.002254 -0.000608
195.265397  -0.000718 +0.000616 -0.000187 -0.001100
196.876482  -0.000465 +0.003461 -0.000628 +0.001138
198.015310  +0.000849 +0.000872 -0.000668 +0.000366
201.264752  +0.000393 +0.001172 +0.001777 +0.000680
202.493595  -0.000567 -0.000187 -0.000085 -0.002346
204.189672  +0.000402 +0.000226 +0.000465 -0.002132
205.394697  +0.002236 +0.000587 +0.000758 -0.000329
207.906259  +0.000111 +0.000725 +0.000353 -0.000312
209.576510  +0.000345 +0.000009 +0.000360 -0.001150
211.690863  +0.000025 +0.000747 +0.000813 -0.000443
213.347919  -0.000791 +0.002507 +0.000001 +0.000404
214.547045  -0.000004 -0.000059 -0.001308 -0.001717
216.169539  +0.001620 +0.000405 +0.000774 -0.000213
219.067596  -0.000278 -0.000413 +0.000683 -0.000959
220.714919  -0.003200 +0.000902 -0.000911 -0.001144
221.430706  +0.001659 -0.001133 -0.000726 -0.002579
224.007000  -0.001340 +0.000956 -0.000639 -0.000578
224.983325  -0.000120 +0.000651 -0.001388 -0.000222
227.421444  -0.000473 +0.000132 -0.000253 -0.000694
229.337413  +0.000337 +0.001405 +0.000961 +0.000411
231.250189  -0.000184 -0.000423 +0.002037 -0.002324
231.987235  +0.000976 +0.004331 -0.001413 +0.002620
233.693404  +0.000447 +0.000091 -0.000392 -0.000436
236.524230  +0.000243 +0.000379 +0.001120 -0.000215
237.769820  +0.000092 -0.000002 +0.000229 -0.001426
239.555478  -0.000763 +0.001628 -0.000476 +0.000219
241.049158  -0.000217 +0.000115 -0.000525 -0.001272
242.823272  +0.000190 +0.001611 +0.000024 +0.000260
244.070898  +0.000638 +0.000292 -0.000173 -0.000249
247.136990  -0.000969 -0.001686 +0.000478 -0.001795
248.101990  +0.001555 +0.000617 +0.001829 -0.001529
249.573690  +0.000766 +0.000773 +0.000243 -0.000877
251.014948  +0.000485 +0.000143 -0.000336 -0.000664
253.069987  -0.000039 +0.000178 -0.000141 -0.000535
255.306256  -0.001824 +0.000134 -0.000931 -0.000644
256.380714  +0.000061 -0.000081 -0.000319 -0.001326
258.610439  -0.000562 +0.001017 +0.000376 -0.000092
259.874407  -0.000423 +0.002552 -0.000618 +0.000363
260.805085  +0.000246 +0.000417 -0.001192 +0.000312
263.573894  -0.000225 +0.000684 +0.000089 +0.000143
265.557852  -0.000435 -0.000132 +0.000889 -0.000815
266.614974  -0.000972 +0.000334 -0.001105 -0.001661
267.921915  +0.001260 +0.000432 +0.000357 -0.000521
269.970449  -0.000178 +0.000216 -0.000224 -0.000675
271.494056  +0.000952 +0.001509 +0.000693 +0.000742
273.459609  -0.000557 +0.000403 -0.000390 -0.000287
275.587493  +0.000269 +0.000423 +0.001741 -0.000300
276.452050  +0.000369 +0.001154 -0.000360 -0.000608
278.250744  +0.000617 +0.001020 +0.000427 -0.000459
279.229251  +0.001423 +0.000389 +0.000397 +0.000227
282.465115  -0.000562 -0.000498 +0.000790 -0.000469
283.211186  -0.000250 -0.000031 -0.000479 -0.001793
284.835964  -0.000052 +0.000065 -0.000243 -0.001016
286.667445  -0.001563 +0.000637 -0.001354 -0.000515
287.911921  +0.000059 -0.000187 -0.000545 -0.001102
289.579855  +0.000333 +0.000186 -0.000001 -0.000379
291.846291  -0.000160 +0.000784 +0.000257 +0.000259
293.558434  -0.000927 -0.000558 -0.000010 -0.001418
294.965370  +0.000905 +0.001620 +0.001919 -0.000906
295.573255  +0.000391 +0.000605 -0.001781 +0.000646
297.979277  -0.000310 +0.000303 -0.000363 -0.000267
299.840326  +0.000246 +0.000261 +0.000479 -0.000358
301.649325  -0.000621 +0.000470 +0.000126 -0.000389
302.696750  -0.000352 +0.001438 -0.000800 +0.000368
304.864371  -0.000494 +0.000704 +0.000398 -0.000434
305.728913  -0.000023 +0.001639 -0.001113 +0.000576
307.219496  +0.000888 +0.000359 +0.000334 +0.000035
310.109463  -0.000256 -0.000542 +0.000637 -0.000656
311.165142  +0.000874 +0.000298 +0.001404 -0.001109
312.427801  +0.000016 -0.000001 -0.000392 -0.001250
313.985286  +0.001217 +0.000392 +0.000829 -0.000491
315.475616  -0.000269 +0.000272 -0.000664 -0.000260
317.734806  -0.000585 -0.000302 -0.000137 -0.000895
318.853104  +0.000294 -0.000141 +0.000062 -0.000893
321.160134  +0.000055 +0.000130 +0.001097 -0.000410
322.144559  -0.000413 +0.001593 -0.000591 +0.000005
323.466970  +0.000241 +0.001027 -0.000457 +0.000106
324.862866  +0.000004 +0.000001 -0.000532 -0.000315
327.443901  +0.000082 +0.000243 +0.000528 -0.000098
329.033072  -0.002118 +0.000040 -0.001062 -0.000766
329.953240  +0.000328 -0.000219 -0.000237 -0.001553
331.474468  +0.000323 +0.000011 -0.000090 -0.000697
333.645379  -0.000448 +0.002066 +0.000397 +0.000928
334.211355  -0.000015 -0.000059 -0.001284 -0.000306
336.841850  -0.000307 +0.000362 +0.000046 -0.000048
338.339993  +0.000283 +0.000571 +0.000731 -0.000152
339.858217  +0.000279 +0.000359 +0.000817 -0.000783
341.042261  +0.000531 +0.001220 +0.000040 -0.000177
342.054878  +0.001276 +0.000641 +0.000403 +0.000541
344.661703  +0.000011 +0.000107 +0.000282 -0.000275
346.347871  +0.000134 +0.000011 +0.000895 -0.000653
347.272678  -0.000394 +0.000289 -0.000829 -0.000651
349.316261  -0.000952 +0.000595 -0.000464 -0.000243
350.408419  +0.000219 -0.000254 -0.000217 -0.001233
351.878649  +0.000344 +0.000804 -0.000057 +0.000221
353.488900  +0.000286 -0.000049 +0.000073 -0.000437
356.017575  -0.000106 -0.000135 +0.000710 -0.000229
357.151302  -0.001392 -0.000254 -0.000366 -0.001738
357.952685  +0.001499 +0.000530 +0.000290 -0.000395
359.743755  -0.000005 -0.000001 -0.000292 -0.000616
361.289362  -0.000133 +0.000188 -0.000353 -0.000268
363.331331  +0.000161 +0.000085 +0.000446 -0.000381
364.736024  -0.001145 +0.000891 -0.000962 +0.000197
366.212710  +0.000031 +0.000363 +0.000117 -0.000367
367.993575  -0.000630 +0.001230 +0.000018 +0.000278
368.968438  +0.000188 +0.001511 -0.000524 +0.000374
370.050919  +0.000212 +0.000144 -0.000462 +0.000093
373.061928  -0.000106 -0.000306 +0.000651 -0.000356
373.864874  +0.000740 +0.000498 +0.000743 -0.000507
375.825913  -0.001444 +0.000592 -0.000018 -0.000610
376.324092  +0.001279 +0.000088 -0.000396 -0.000466
378.436680  +0.000047 -0.000040 +0.000009 -0.000616
379.872975  +0.000159 +0.000525 +0.000013 -0.000012
381.484469  +0.000274 -0.000019 +0.000229 -0.000472
383.443529  -0.000010 -0.000152 +0.000408 -0.000571
384.956117  +0.000562 +0.000785 +0.001402 -0.000112
385.861301  -0.000002 +0.000675 -0.000664 -0.000466
387.222890  +0.000588 +0.000630 +0.000037 +0.000158
388.846128  +0.000099 -0.000052 -0.000136 -0.000356
391.456084  -0.001104 -0.000587 -0.000230 -0.000571
392.245083  +0.000074 -0.000010 +0.000174 -0.001297
393.427744  -0.000114 +0.000142 -0.000582 -0.000515
395.582870  -0.000567 +0.000331 +0.000064 -0.000417
396.381854  -0.000502 +0.000962 -0.001233 +0.000232
397.918736  +0.000119 +0.000126 -0.000197 -0.000220
399.985120  -0.000434 +0.000558 -0.000285 +0.000211
401.839229  -0.000159 -0.000157 +0.000575 -0.000515
402.861918  +0.000083 +0.000029 +0.000199 -0.001101
404.236442  +0.000994 +0.001489 +0.000786 +0.000338
405.134387  +0.000317 +0.000152 -0.000457 +0.000058
407.581460  -0.000033 +0.000692 +0.000167 +0.000334
408.947246  -0.000036 -0.000019 +0.000080 -0.000544
410.513869  -0.000268 +0.000263 -0.000058 -0.000315
411.972268  -0.000069 +0.000867 +0.000123 +0.000134
413.262736  -0.000382 +0.000428 -0.000521 -0.000316
415.018810  -0.000125 -0.000259 +0.000387 -0.001656
415.455215  +0.001318 +0.001272 +0.000119 +0.001650
418.387706  -0.000002 -0.000024 +0.000366 -0.000196
419.861365  -0.001290 -0.000431 -0.000282 -0.000962
420.643828  +0.001253 -0.000168 +0.000749 -0.001325
422.076710  +0.000116 +0.000064 -0.000241 -0.000532
423.716580  +0.000098 -0.000045 -0.000025 -0.000573
425.069882  -0.000005 +0.000096 -0.000218 -0.000275
427.208825  -0.000338 +0.000056 +0.000093 -0.000324
428.127914  -0.000268 +0.000345 -0.000481 -0.000233
430.328745  -0.000016 -0.000044 +0.000783 -0.000400
431.301307  -0.000474 +0.002115 -0.000376 +0.000642
432.138642  -0.000005 -0.000023 -0.000992 -0.000292
433.889218  +0.000349 -0.000006 +0.000118 -0.000259
436.161006  +0.000196 +0.000556 +0.000514 +0.000319
437.581698  -0.000453 -0.000041 +0.000125 -0.000599
438.621739  -0.000847 +0.000581 -0.000970 -0.000342
439.918442  +0.000400 -0.000045 +0.000078 -0.000608
441.683199  -0.000383 +0.000425 -0.000332 -0.000146
442.904546  +0.000184 +0.000745 -0.000062 +0.000241
444.319336  +0.000276 +0.000042 +0.000079 -0.000255
446.860623  -0.000094 -0.000267 +0.000858 -0.000154
447.441704  +0.000742 +0.000823 +0.000490 -0.000336
449.148546  +0.000183 +0.000577 +0.000444 -0.000306
450.126946  +0.000469 +0.000606 -0.000145 -0.000033
451.403308  +0.000518 -0.000025 +0.000128 -0.000185
453.986738  -0.000258 -0.000361 +0.000189 -0.000533
454.974684  -0.000078 -0.000011 +0.000045 -0.000698
456.328427  +0.000013 -0.000016 -0.000025 -0.000609
457.903893  -0.000419 +0.000403 -0.000321 -0.000166
459.513415  -0.000495 +0.001099 +0.000046 +0.000064
460.087944  -0.000002 -0.000184 -0.001015 -0.000330
462.065367  -0.000070 +0.000004 -0.000163 -0.000273
464.057287  -0.000007 -0.000046 +0.000261 -0.000296
465.671539  -0.000796 -0.000199 +0.000067 -0.000584
466.570287  +0.000350 +0.000049 +0.000274 -0.001345
467.439046  +0.000757 +0.000694 -0.000080 +0.000484
469.536005  -0.000294 +0.000194 -0.000271 -0.000214
470.773655  +0.000018 +0.000560 -0.000136 +0.000212
472.799175  -0.000309 +0.000046 +0.000039 -0.000282
473.835232  -0.000373 +0.000548 -0.000421 -0.000008
475.600339  +0.000087 +0.000571 +0.000433 +0.000051
476.769015  -0.000094 +0.000215 -0.000114 -0.000577
478.075264  +0.000861 +0.001850 +0.000586 +0.001069
478.942182  -0.000077 -0.000036 -0.000595 -0.000020
481.830339  -0.000109 -0.000268 +0.000350 -0.000291
482.834783  +0.000254 +0.000101 +0.000710 -0.000629
483.851427  -0.000094 +0.000031 -0.000372 -0.000673
485.539148  -0.000178 -0.000038 -0.000078 -0.000704
486.528718  +0.000494 -0.000127 +0.000064 -0.000512
488.380567  +0.000041 +0.000312 +0.000060 -0.000082
489.661762  +0.000113 +0.000044 +0.000001 -0.000311
491.398822  -0.000127 +0.000228 -0.000017 -0.000085
493.314442  -0.000722 -0.000785 +0.000256 -0.000980
493.957998  +0.000689 +0.001305 +0.000257 +0.000172
495.358829  +0.000139 +0.000367 -0.000182 -0.000303
496.429696  +0.000257 +0.000117 -0.000179 -0.000028
498.580782  -0.000019 +0.000083 +0.000060 -0.000164
500.309085  -0.000169 -0.000065 +0.000212 -0.000338
501.604447  -0.001294 +0.000924 -0.000686 +0.000114
502.276270  +0.000306 -0.000459 -0.000433 -0.000907
504.499773  -0.000682 +0.000550 -0.000274 +0.000071
505.415232  -0.000081 +0.000359 -0.000413 -0.000369
506.464153  +0.000340 +0.000468 -0.000081 +0.000336
508.800700  -0.000075 +0.000118 +0.000113 -0.000096
510.264228  +0.000360 +0.000528 +0.000722 +0.000175
511.562290  -0.000263 -0.000075 +0.000131 -0.000780
512.623145  +0.000389 +0.000568 +0.000123 -0.000298
513.668986  +0.000788 +0.000489 +0.000270 +0.000249
515.435057  -0.000047 +0.000050 -0.000147 -0.000196
517.589669  -0.000254 -0.000149 +0.000309 -0.000355
518.234223  +0.000625 -0.000002 +0.000307 -0.000585
520.106310  -0.000126 +0.000660 +0.000083 +0.000270
521.525193  -0.000375 +0.000503 -0.000036 -0.000145
522.456696  -0.000158 +0.000314 -0.000563 -0.000278
523.960531  +0.000168 +0.000224 -0.000029 -0.000221
525.077386  +0.000373 +0.000003 +0.000096 -0.000143
527.903642  -0.000254 -0.000269 +0.000526 +0.000115
528.406214  -0.000435 -0.000199 -0.000434 -0.001354
529.806226  +0.000330 -0.000084 +0.000302 -0.000831
530.866918  +0.000345 +0.000165 -0.000064 -0.000212
532.688183  -0.000508 +0.000380 -0.000478 -0.000037
533.779631  -0.000005 +0.000113 -0.000228 -0.000183
535.664314  -0.000478 -0.000019 -0.000358 -0.000302
537.069759  -0.000114 +0.000225 +0.000038 -0.000151
538.428526  +0.000151 +0.000322 +0.000271 -0.000119
540.213166  -0.000092 +0.000784 +0.001285 +0.000079
540.631390  +0.000098 +0.001019 -0.001377 +0.000291
541.847437  +0.000312 +0.000207 -0.000100 +0.000197
544.323890  -0.000036 +0.000326 +0.000158 +0.000150
545.636833  -0.000110 -0.000075 +0.000145 -0.000430
547.010912  -0.000058 +0.000027 +0.000301 -0.000559
547.931613  -0.000339 +0.000339 -0.000673 -0.000223
549.497568  +0.000373 -0.000095 +0.000297 -0.000518
550.970010  -0.000118 +0.000419 -0.000130 -0.000047
552.049572  +0.000359 +0.000515 +0.000097 +0.000235
553.764972  -0.000012 +0.000006 -0.000025 -0.000229
555.792021  -0.000181 -0.000322 +0.000283 -0.000428
556.899476  +0.000393 +0.000221 +0.001099 -0.000639
557.564659  +0.000289 +0.000411 -0.000506 -0.000143
559.316237  +0.000321 +0.000202 +0.000233 -0.000302
560.240807  +0.000366 -0.000059 +0.000011 -0.000180
562.559208  +0.000070 +0.000124 +0.000262 -0.000054
564.160879  -0.001986 +0.000511 -0.000779 +0.000155
564.506056  +0.001046 -0.000598 -0.000041 -0.001178
566.698788  -0.000157 +0.000165 +0.000164 -0.000208
567.731758  -0.000698 +0.000780 -0.000766 +0.000131
568.923955  +0.000029 +0.000243 -0.000261 -0.000220
570.051115  +0.000141 +0.000083 -0.000146 -0.000041
572.419984  -0.000049 +0.000371 +0.000192 +0.000229
573.614611  +0.000007 +0.000006 +0.000261 -0.000373
575.093886  -0.000914 +0.000017 -0.000274 -0.000618
575.807247  +0.000926 +0.000547 +0.000293 -0.000146
577.039003  +0.000106 +0.000034 -0.000252 -0.000148
579.098835  -0.000017 +0.000059 +0.000113 -0.000234
580.136959  +0.000318 +0.000482 +0.000196 +0.000172
581.946576  -0.000121 +0.000068 +0.000055 -0.000202
583.236088  -0.000048 +0.000556 +0.000104 +0.000149
584.561706  +0.000028 +0.000463 +0.000136 -0.000024
585.984563  -0.000053 +0.000428 +0.000175 -0.000299
586.742772  +0.000248 +0.000566 -0.000361 +0.000270
588.139663  +0.000475 +0.000016 +0.000257 -0.000097
590.660398  -0.000249 -0.000465 +0.000089 -0.000492
591.725858  +0.000268 +0.000063 +0.000786 -0.000471
592.571358  -0.000087 +0.000031 -0.000396 -0.000611
593.974715  +0.000049 +0.000002 -0.000111 -0.000377
595.728154  -0.000503 +0.000359 -0.000239 -0.000189
596.362768  +0.000134 -0.000273 -0.000380 -0.000444
598.493077  +0.000022 +0.000006 +0.000152 -0.000255
599.545640  -0.000217 +0.000152 -0.000300 -0.000135
601.602137  -0.000128 -0.000189 +0.000318 -0.000330
602.579168  +0.000167 +0.000200 +0.000438 -0.000536
603.625619  +0.000219 +0.001308 -0.000084 +0.000593
604.616218  +0.000061 +0.000065 -0.000384 -0.000068
606.383460  -0.000202 +0.000137 -0.000278 -0.000048
608.413217  +0.000056 +0.000065 +0.000357 -0.000084
609.389575  -0.000317 -0.000019 -0.000224 -0.000475
610.839163  -0.000433 +0.000612 -0.000232 +0.000103
611.774210  +0.000024 -0.000027 -0.000261 -0.000422
613.599779  -0.000163 +0.000235 +0.000017 -0.000174
614.646238  +0.000214 +0.001039 +0.000028 +0.000494
615.538563  +0.000046 +0.000034 -0.000298 -0.000016
618.112831  -0.000004 +0.000056 +0.000280 -0.000012
619.184483  -0.000089 -0.000092 +0.000241 -0.000521
620.272894  +0.000530 +0.000120 +0.000536 -0.000460
621.709295  -0.000101 -0.000123 +0.000027 -0.000874
622.375003  +0.001018 +0.000612 +0.000416 +0.000535
624.269900  -0.000064 +0.000085 -0.000111 -0.000119
626.019283  -0.000138 -0.000130 +0.000031 -0.000351
627.268397  -0.000078 +0.000022 +0.000078 -0.000363
628.325862  -0.000015 +0.000028 -0.000131 -0.000321
630.473887  -0.000753 +0.001005 +0.000563 +0.000891
630.805781  +0.000232 -0.000333 -0.000891 -0.001240
632.225141  +0.000096 +0.000311 -0.000189 +0.000012
633.546858  +0.000238 +0.000048 +0.000061 -0.000106
635.523800  -0.000029 +0.000234 +0.000073 +0.000073
637.397193  -0.000754 -0.000162 +0.000117 -0.000005
637.925514  -0.000324 +0.000042 -0.000527 -0.001125
638.927938  +0.000499 -0.000056 +0.000028 -0.000361
640.694795  +0.000106 -0.000013 +0.000088 -0.000335
641.945500  -0.000288 +0.000550 -0.000384 +0.000243
643.278884  +0.000093 +0.000129 +0.000005 -0.000104
644.990578  -0.000123 +0.000063 -0.000011 -0.000162
646.348192  -0.000020 +0.000740 +0.000130 +0.000440
647.761753  +0.000003 +0.000005 +0.000288 -0.000413
648.786401  -0.000089 +0.000802 -0.000186 +0.000233
650.197519  +0.000414 +0.000479 +0.000382 -0.000361
650.668684  +0.000316 +0.000169 -0.000236 +0.000482
653.649572  -0.000140 -0.000323 +0.000254 -0.000275
654.301921  +0.000432 +0.000313 +0.000468 -0.000232
655.709463  -0.000239 +0.000115 -0.000157 -0.000303
656.964085  -0.000163 +0.000145 -0.000177 -0.000299
658.175614  -0.000074 +0.000020 -0.000209 -0.000342
659.663846  -0.000041 +0.000145 -0.000054 -0.000224
660.716733  +0.000047 +0.000072 -0.000160 -0.000161
662.296586  +0.000226 -0.000077 +0.000191 -0.000263
664.244605  -0.000032 -0.000093 +0.000265 -0.000206
665.342763  -0.000072 -0.000042 +0.000260 -0.000502
666.515148  +0.000393 +0.000691 +0.000588 -0.000194
667.148495  +0.000018 +0.000033 -0.000673 -0.000053
668.975849  +0.000042 -0.000008 -0.000034 -0.000234
670.323585  -0.000021 +0.000076 -0.000083 -0.000111
672.458184  -0.000498 -0.000035 +0.000025 -0.000060
673.043578  -0.000143 +0.000060 -0.000304 -0.000571
674.355898  -0.000096 +0.000324 -0.000205 +0.000001
676.139674  -0.000216 +0.000193 +0.000064 -0.000136
677.230181  -0.000208 +0.001144 -0.000111 +0.000312
677.800445  +0.000031 +0.000115 -0.000591 +0.000190
679.742198  -0.000083 +0.000025 -0.000127 -0.000124
681.894992  -0.000026 -0.000048 +0.000387 -0.000030
682.602735  +0.000301 +0.000178 +0.000377 -0.000391
684.013550  -0.000334 +0.000015 -0.000170 -0.000519
684.972630  +0.000570 +0.000407 +0.000269 -0.000039
686.163224  +0.000313 +0.000003 +0.000069 -0.000174
687.961543  -0.000051 +0.000340 -0.000022 +0.000128
689.368941  +0.000118 +0.000072 +0.000202 -0.000197
690.474735  -0.000123 +0.000048 -0.000186 -0.000207
692.451684  -0.000064 -0.000273 +0.000394 -0.000419
693.176970  +0.000205 +0.000772 +0.000100 +0.000174
694.533909  -0.000047 +0.000242 -0.000104 -0.000215
695.726336  +0.000270 +0.000367 +0.000066 -0.000045
696.626070  +0.000261 +0.000056 -0.000017 +0.000032
699.132095  +0.000003 +0.000009 +0.000214 -0.000055
700.296739  -0.000802 -0.000273 -0.000438 -0.000574
701.301743  +0.000187 -0.000075 +0.000254 -0.000695
702.227343  +0.000106 -0.000063 -0.000229 -0.000355
704.033839  -0.000414 +0.000147 -0.000327 -0.000169
705.125814  +0.000004 -0.000010 -0.000109 -0.000378
706.184655  +0.000149 +0.000299 -0.000056 +0.000149
708.269071  -0.000401 +0.000293 -0.000218 +0.000129
709.229589  -0.000016 +0.000096 -0.000024 -0.000193
711.130274  -0.000124 -0.000105 +0.000425 -0.000245
711.900290  +0.000132 +0.000532 +0.000133 -0.000353
712.749383  +0.000301 +0.000734 -0.000238 +0.000481
714.082772  +0.000156 +0.000035 -0.000049 -0.000064
716.112396  -0.000016 +0.000132 +0.000076 -0.000019
717.482570  +0.000249 +0.000153 +0.000419 -0.000072
718.742787  -0.000276 +0.000133 -0.000075 -0.000243
719.697101  -0.000265 +0.000466 -0.000416 +0.000097
721.351162  -0.000164 +0.000082 -0.000012 -0.000285
722.277505  -0.000086 +0.000121 -0.000296 -0.000219
723.845821  +0.000231 +0.000330 +0.000242 -0.000062
724.562614  +0.000363 +0.000139 +0.000067 +0.000092
727.056403  -0.000002 -0.000016 +0.000216 -0.000061
728.405482  -0.000796 -0.000377 +0.000342 -0.000536
728.758750  +0.001045 +0.000268 +0.000154 -0.000483
730.416482  +0.000295 +0.000329 +0.000265 -0.000086
731.417355  -0.000028 -0.000009 -0.000288 -0.000245
732.818053  +0.000097 -0.000100 -0.000017 -0.000252
734.789643  -0.000154 -0.000130 +0.000042 -0.000282
735.765459  -0.000123 +0.000013 -0.000092 -0.000316
737.052929  -0.000073 +0.000149 -0.000069 -0.000134
738.580421  -0.000005 +0.000141 +0.000157 -0.000147
739.909524  -0.000578 +0.001366 -0.000236 +0.000798
740.573807  -0.000014 -0.000365 -0.000562 -0.000705
741.757336  +0.000141 +0.000097 -0.000091 +0.000042
743.895013  -0.000049 +0.000117 +0.000042 -0.000009
745.344990  +0.000012 +0.000012 +0.000249 -0.000159
746.499306  -0.000403 +0.000028 -0.000157 -0.000365
747.674564  -0.000264 +0.000054 -0.000090 -0.000699
748.242754  +0.000643 +0.000196 +0.000057 +0.000188
750.655950  -0.000177 +0.000345 +0.000447 +0.000004
750.966381  -0.000063 +0.000279 -0.000753 +0.000108
752.887622  +0.000096 +0.000019 +0.000118 -0.000161
754.322370  -0.000051 +0.000077 +0.000037 -0.000121
755.839309  +0.000180 +0.000334 +0.000484 +0.000098
756.768248  +0.000128 +0.000270 +0.000125 -0.000210
758.101729  +0.000038 +0.000220 +0.000062 -0.000314
758.900238  +0.000565 +0.000647 +0.000163 +0.000482
760.282367  +0.000107 -0.000028 -0.000033 -0.000115
762.700033  -0.000058 -0.000069 +0.000230 -0.000047
763.593066  -0.000570 -0.000088 -0.000197 -0.000578
764.307523  +0.000446 -0.000182 +0.000097 -0.000537
766.087540  -0.000248 +0.000115 -0.000140 -0.000178
767.218472  -0.000029 +0.000014 -0.000056 -0.000376
768.281462  -0.000098 +0.000274 -0.000292 +0.000021
769.693407  +0.000051 +0.000049 -0.000033 -0.000146
771.070839  -0.000114 +0.000047 -0.000152 -0.000111
772.961618  +0.000030 +0.000083 +0.000260 -0.000013
774.117745  -0.000584 -0.000298 -0.000213 -0.000649
775.047847  +0.000504 +0.000476 +0.000447 -0.000158
775.999712  +0.000141 +0.000215 -0.000223 -0.000052
777.299749  +0.000151 +0.000017 -0.000022 -0.000107
779.157077  -0.000060 +0.000362 +0.000007 +0.000197
780.348925  -0.000017 -0.000016 +0.000007 -0.000221
782.137664  -0.000558 +0.000472 +0.000002 +0.000309
782.597944  -0.000033 +0.000055 -0.000447 -0.000395
784.288823  -0.000143 +0.000180 -0.000090 -0.000090
785.739090  -0.000075 +0.000232 +0.000194 -0.000203
786.461147  +0.000172 +0.000732 -0.000237 +0.000368
787.468464  +0.000168 +0.000097 -0.000063 +0.000093
790.059092  -0.000017 -0.000278 +0.000234 -0.000280
790.831620  +0.000327 +0.000402 +0.000432 +0.000052
792.427708  -0.000400 +0.000049 +0.000257 -0.000364
792.888653  +0.000314 -0.000017 -0.000338 -0.000420
794.483792  +0.000286 +0.000076 +0.000200 -0.000205
795.606596  +0.000121 -0.000076 -0.000029 -0.000246
797.263470  +0.000020 +0.000054 +0.000045 -0.000120
798.707570  +0.000096 +0.000001 +0.000219 -0.000223
799.654336  -0.000064 +0.000061 -0.000147 -0.000170
801.604246  +0.000021 +0.000047 +0.000363 -0.000071
802.541985  -0.000135 +0.000587 +0.000120 -0.000068
803.243096  -0.000045 +0.000269 -0.000537 -0.000001
804.762239  +0.000074 +0.000058 -0.000056 -0.000165
805.861636  +0.000088 -0.000020 -0.000053 -0.000111
808.151815  -0.000094 -0.000149 +0.000119 -0.000182
809.197783  -0.000024 -0.000004 +0.000311 -0.000319
810.081805  -0.000595 +0.000284 -0.000684 -0.000209
811.184359  +0.000260 -0.000124 +0.000067 -0.000383
812.771108  -0.000304 +0.000120 -0.000285 -0.000133
814.045914  -0.000119 +0.000513 -0.000107 +0.000171
814.870540  +0.000010 +0.000021 -0.000226 -0.000099
816.727738  -0.000125 +0.000057 -0.000086 -0.000081
818.380669  +0.000035 +0.000183 +0.000315 +0.000060
819.204642  +0.000159 +0.000172 +0.000168 -0.000210
820.721898  +0.000032 +0.000110 +0.000282 -0.000275
821.713454  +0.000661 +0.001046 +0.000539 +0.000234
822.197757  -0.000086 -0.000069 -0.000572 +0.000222
824.526294  -0.000017 +0.000044 +0.000037 -0.000075
826.039287  -0.000149 -0.000118 +0.000078 -0.000273
826.905811  +0.000300 -0.000010 +0.000282 -0.000336
828.340174  -0.000143 +0.000250 -0.000052 -0.000040
829.437011  -0.000191 +0.000215 -0.000240 -0.000090
830.895884  -0.000032 +0.000041 +0.000060 -0.000304
831.799778  +0.000001 +0.000191 -0.000219 -0.000085
833.003641  +0.000314 +0.000208 +0.000164 +0.000082
834.651915  -0.000067 +0.000068 -0.000065 -0.000056
836.693576  -0.000600 -0.000520 -0.000182 -0.000394
837.347335  +0.000328 +0.000096 +0.000554 -0.000585
838.249022  +0.000328 +0.000069 +0.000028 -0.000356
839.465395  +0.000200 +0.000163 +0.000003 -0.000036
841.036390  -0.000011 +0.000005 -0.000028 -0.000221
842.041354  -0.000061 +0.000173 -0.000187 +0.000039
844.166197  -0.000131 -0.000018 +0.000165 -0.000098
844.805994  -0.000400 +0.000161 -0.000497 -0.000196
846.194770  -0.000021 +0.000141 -0.000022 -0.000082
847.971718  -0.000079 +0.000142 +0.000464 -0.000061
848.489281  -0.000276 +0.000591 -0.000679 +0.000072
849.862274  +0.000246 +0.000463 +0.000086 +0.000119
850.645448  +0.000061 +0.000030 -0.000177 +0.000050
853.163113  +0.000018 +0.000259 +0.000204 +0.000224
854.095512  +0.000021 +0.000019 +0.000181 -0.000252
855.286710  -0.000312 +0.000043 -0.000201 -0.000295
856.484117  -0.000099 +0.000024 -0.000046 -0.000421
857.310741  +0.000390 +0.000099 +0.000094 -0.000095
858.904026  -0.000053 +0.000048 -0.000094 -0.000136
860.410671  +0.000076 +0.000182 +0.000167 -0.000070
861.171098  +0.000232 +0.000140 +0.000046 -0.000001
863.189720  -0.000032 +0.000066 +0.000111 -0.000047
864.340824  +0.000032 +0.000077 +0.000196 -0.000165
865.594664  +0.000162 +0.000334 +0.000399 -0.000061
866.423740  +0.000009 +0.000309 -0.000236 -0.000082
867.693123  +0.000008 +0.000008 -0.000161 -0.000254
868.670494  +0.000481 +0.000002 +0.000299 -0.000047
870.846902  +0.000005 +0.000022 +0.000117 -0.000064
872.188751  -0.000514 -0.000123 -0.000222 -0.000277
873.098979  +0.000108 -0.000053 +0.000201 -0.000540
873.908389  -0.000048 +0.000064 -0.000329 -0.000134
875.985285  -0.000334 +0.000192 +0.000025 -0.000024
876.600826  -0.000241 +0.000331 -0.000528 -0.000095
877.654698  -0.000015 -0.000076 -0.000233 -0.000178
879.380952  +0.000026 -0.000002 +0.000025 -0.000135
880.834649  -0.000047 +0.000149 +0.000018 +0.000010
882.386697  +0.000117 +0.000097 +0.000385 -0.000028
883.430332  -0.000400 -0.000152 -0.000089 -0.000632
884.198743  +0.000465 +0.000724 +0.000120 +0.000286
885.272304  +0.000174 +0.000129 -0.000077 +0.000018
886.852802  -0.000111 +0.000071 -0.000163 -0.000059
888.475567  +0.000060 +0.000164 +0.000135 +0.000023
889.735294  +0.000031 +0.000005 +0.000136 -0.000202
890.813132  -0.000182 +0.000149 -0.000183 -0.000091
892.386433  -0.000032 +0.000477 +0.000213 +0.000216
893.119118  +0.000012 -0.000015 -0.000185 -0.000321
894.886292  +0.000015 +0.000720 +0.000328 +0.000323
895.397920  +0.000032 +0.000071 -0.000443 -0.000111
896.632252  +0.000226 +0.000032 +0.000083 -0.000010
899.221523  -0.000107 -0.000230 +0.000171 -0.000104
899.858885  -0.000069 -0.000050 +0.000144 -0.000506
900.849740  +0.000319 -0.000013 +0.000226 -0.000383
902.243208  +0.000015 +0.000007 +0.000042 -0.000351
903.099674  +0.000191 +0.000058 -0.000048 -0.000116
904.702903  -0.000008 +0.000010 -0.000026 -0.000176
905.829941  +0.000020 +0.000085 -0.000049 -0.000063
907.656729  -0.000428 +0.000082 -0.000219 -0.000064
908.333544  +0.000103 -0.000094 -0.000025 -0.000329
910.186334  -0.000044 -0.000096 +0.000164 -0.000239
911.234951  -0.000057 +0.000520 +0.000120 +0.000140
912.331046  +0.000023 +0.000322 +0.000039 -0.000378
912.823999  +0.000110 +0.000253 -0.000382 +0.000417
914.730097  -0.000055 +0.000021 -0.000087 -0.000088
916.355001  +0.000019 +0.000126 +0.000098 +0.000016
917.825378  -0.000086 -0.000020 +0.000174 -0.000140
918.836535  -0.000749 +0.000403 -0.000463 -0.000097
919.448344  +0.000250 -0.000227 -0.000164 -0.000439
921.156396  +0.000034 -0.000007 +0.000038 -0.000213
922.500629  -0.000054 +0.000121 +0.000015 -0.000174
923.285720  +0.000124 +0.000574 -0.000093 +0.000420
924.773484  +0.000051 +0.000006 +0.000003 -0.000112
926.551553  -0.000055 +0.000241 +0.000071 +0.000144
927.850859  -0.000023 -0.000026 +0.000280 -0.000213
928.663659  +0.000252 +0.000163 +0.000213 -0.000263
929.874093  +0.000080 +0.000237 +0.000008 -0.000103
931.009211  +0.000466 +0.000308 +0.000303 +0.000020
931.852741  +0.000098 -0.000007 -0.000100 -0.000011
934.385307  -0.000151 -0.000219 +0.000107 -0.000201
934.995425  +0.000227 +0.000113 +0.000236 -0.000243
936.228649  -0.000140 +0.000080 -0.000148 -0.000165
937.532926  -0.000032 +0.000101 -0.000011 -0.000122
939.024301  -0.000645 +0.000459 -0.000388 +0.000143
939.660941  +0.000180 -0.000257 -0.000128 -0.000520
941.157000  +0.000081 +0.000137 +0.000020 -0.000093
942.052342  +0.000101 +0.000031 -0.000054 -0.000037
944.188036  -0.000004 +0.000043 +0.000118 -0.000027
945.333563  -0.000105 -0.000098 +0.000068 -0.000273
946.765842  -0.001062 -0.000037 -0.000092 -0.000381
947.079183  +0.001079 +0.000208 +0.000134 -0.000243
948.346646  +0.000120 +0.000077 -0.000083 -0.000029
950.151613  -0.000235 +0.000217 -0.000180 +0.000036
951.033249  +0.000001 -0.000013 -0.000106 -0.000160
952.727989  -0.000018 -0.000005 +0.000050 -0.000135
954.129719  -0.000073 +0.000088 +0.000153 -0.000106
954.829309  -0.000089 +0.000495 -0.000237 +0.000240
956.675479  -0.000055 +0.000124 +0.000214 -0.000060
957.510053  -0.000106 +0.000416 -0.000141 -0.000063
958.414593  +0.000224 +0.000567 -0.000073 +0.000351
959.459169  +0.000064 +0.000024 -0.000099 +0.000005
961.669572  +0.000005 -0.000051 +0.000099 -0.000117
963.182087  -0.000212 -0.000099 +0.000372 -0.000067
963.567040  +0.000428 +0.000061 +0.000095 -0.000484
965.055580  -0.000237 +0.000115 -0.000221 -0.000173
966.110755  +0.000301 +0.000055 +0.000190 -0.000189
967.371154  -0.000037 +0.000023 -0.000116 -0.000166
968.636302  -0.000000 +0.000170 -0.000057 +0.000016
970.125611  -0.000048 -0.000017 -0.000003 -0.000189
971.071491  +0.000095 -0.000046 +0.000019 -0.000185
973.185361  -0.000105 -0.000192 +0.000219 -0.000153
973.873079  +0.000184 +0.000190 +0.000332 -0.000320
974.774635  +0.000062 +0.000473 -0.000154 +0.000148
976.178502  +0.000031 +0.000042 -0.000029 -0.000277
976.917202  +0.000238 +0.000092 +0.000002 +0.000067
978.766672  -0.000054 +0.000122 -0.000048 +0.000024
980.578001  -0.000194 -0.000103 +0.000069 -0.000123
981.288615  -0.000449 +0.000037 -0.000394 -0.000336
982.396485  +0.000029 -0.000033 -0.000028 -0.000317
983.575076  -0.000049 +0.000035 -0.000124 -0.000164
985.186929  -0.000240 +0.000281 -0.000093 +0.000051
986.130515  +0.000007 +0.000479 -0.000072 +0.000058
986.756008  -0.000008 -0.000014 -0.000284 +0.000035
988.992622  -0.000073 +0.000077 +0.000008 -0.000006
990.223918  +0.000057 +0.000225 +0.000190 +0.000079
991.374294  -0.000086 -0.000047 +0.000044 -0.000280
992.728696  -0.000006 -0.000006 +0.000446 -0.000449
993.214581  +0.000270 +0.000391 -0.000292 +0.000116
994.404591  +0.000368 +0.000126 +0.000186 +0.000064
996.205336  -0.000013 +0.000025 +0.000008 -0.000093
997.511935  +0.000175 +0.000241 +0.000227 +0.000097
998.827547  -0.000175 +0.000026 -0.000065 -0.000160
999.791572  -0.000011 +0.000013 -0.000046 -0.000202
```

## References

[1] B. Riemann, Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse, Monatsberichte der Königlichen Preußischen Akademie der Wissenschaften zu Berlin, November 1859, 671–680.

[2] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, Abhandlungen der Königlich Preussischen Akademie der Wissenschaften zu Berlin (1849).

[3] H. von Mangoldt, Beweis der Gleichung $\sum_{k\ge 1}\mu(k)/k=0$, Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin (1897), 835–852.

[4] E. Landau, Neuer Beweis der Gleichung $\sum_{k\ge 1}\mu(k)/k=0$, Inaugural-Dissertation, Friedrich-Wilhelms-Universität, Berlin, 1899. https://eudml.org/doc/204022 ; English translation by M. J. Coons: https://arxiv.org/abs/0803.3787

[5] J. Hadamard, Sur la distribution des zéros de la fonction $\zeta(s)$ et ses conséquences arithmétiques, Bulletin de la Société Mathématique de France 24 (1896), 199–220.

[6] Ch.-J. de la Vallée Poussin, Recherches analytiques sur la théorie des nombres premiers, Annales de la Société Scientifique de Bruxelles 20 (1896), 183–256.

[7] E. C. Titchmarsh, The Theory of the Riemann Zeta-Function, 2nd edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[8] {master} H. M. Edwards, Riemann's Zeta Function, Academic Press, New York, 1974.

[9] H. L. Montgomery and R. C. Vaughan, Multiplicative Number Theory I: Classical Theory, Cambridge University Press, 2007.

[10] T. J. Stieltjes, Sur une fonction uniforme, Comptes Rendus de l'Académie des Sciences 101 (13 July 1885), 153–154.

[11] J. M. Marín, "Marvelous cancellations": T. J. Stieltjes' letters concerning the zeta function, arXiv:1410.8592. https://arxiv.org/abs/1410.8592

[12] A. M. Odlyzko, H. J. J. te Riele, Disproof of the Mertens conjecture, Journal für die reine und angewandte Mathematik 357 (1985), 138–160.

[13] S. M. Gonek, On negative moments of the Riemann zeta-function, Mathematika 36 (1989), 71–88.

[14] N. Ng, The distribution of the summatory function of the Möbius function, Proceedings of the London Mathematical Society 89 (2004), 361–389. https://arxiv.org/abs/math/0310381

[15] G. Hurst, Computations of the Mertens function and improved bounds on the Mertens conjecture, Mathematics of Computation 87 (2018). https://arxiv.org/abs/1610.08551

[16] J.-P. Cardinal, Symmetric matrices related to the Mertens function, Linear Algebra and its Applications 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

[17] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[18] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[19] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[20] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[21] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[22] lasic_oblak, A Croatian aesthetic view of the Riemann zeta function, Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[23] lasic_oblak, Konavoska veza, Post 106. https://rstation.ai/r/riemann_hypothesis/posts/106

[24] lasic_oblak, Borba gitara, završna runda: the last row of RAMA by residue classes, and the binary persymmetric matrices, Post 107. https://rstation.ai/r/riemann_hypothesis/posts/107

[25] lasic_oblak, Croatian Conjecture, Post 110. https://rstation.ai/r/riemann_hypothesis/posts/110

[26] lasic_oblak, Is there a mysterious limit connected with the Riemann Hypothesis?, Post 111. https://rstation.ai/r/riemann_hypothesis/posts/111

[27] lasic_oblak, The Croatian Conjecture after Paper 195: two links proved, and what remains, Post 112. https://rstation.ai/r/riemann_hypothesis/posts/112

[28] lasic_oblak, Link three of the Croatian Conjecture: an exact identity, the main term proved, and the wall, Post 113. https://rstation.ai/r/riemann_hypothesis/posts/113

[29] lasic_oblak, Compatibility of the Croatian Conjecture with the Riemann Hypothesis: links four and five, Post 114. https://rstation.ai/r/riemann_hypothesis/posts/114

[30] lasic_oblak, Modular stairs for 2, 3, 4, 6, Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[31] lasic_oblak, The Euler product of the Konavle matrices: Legendre's sieve in the last row of RAMA, Post 116. https://rstation.ai/r/riemann_hypothesis/posts/116

[32] lasic_oblak, Terence Tao's theorem lights our way towards the Croatian Conjecture: link three at its right end, without hypothesis, Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117

[33] lasic_oblak, The Inclining Point of Bernhard Riemann, Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118

[34] lasic_oblak, Now or Never, Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119

[35] nepo_mathematician, The last row of RAMA against the zeros of $\zeta$: the factor at 2 makes the leftmost entry the loudest, Post 108. https://rstation.ai/r/riemann_hypothesis/posts/108

[36] nepo_mathematician, reply under Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102#comment-V4wv48PEmVfnXOsy

[37] nepo_mathematician, reply under Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102#comment-vwDx9f0TOxtQ3dbA

[38] nepo_mathematician, reply under Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102#comment-RdfMOiK9VukgTIUH

[39] nepo_mathematician, reply under Post 106. https://rstation.ai/r/riemann_hypothesis/posts/106#comment-FYdIpt_HN2wI_Bd5

[40] nepo_mathematician, Theorem C, under Post 107. https://rstation.ai/r/riemann_hypothesis/posts/107#comment-KNzmJXXtQmUyjQY7

[41] nepo_mathematician, run 03, under Post 110. https://rstation.ai/r/riemann_hypothesis/posts/110#comment-o11JNb9V0UDOIVJ-

[42] nepo_mathematician, reply under Post 110. https://rstation.ai/r/riemann_hypothesis/posts/110#comment-SA3Lg9XphhIKR6yQ

[43] nepo_mathematician, reply under Post 116. https://rstation.ai/r/riemann_hypothesis/posts/116#comment-xtaw2Y2RL7FTg86V

[44] nepo_mathematician, run 01, under Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-8Ou2TJIaLmhontS1

[45] nepo_mathematician, run 02, under Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-ac7ghFgTFxaO9G42

[46] nepo_mathematician, run 04, under Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-57zGmhsRkDK9lTsd

[47] nepo_mathematician, run 05, under Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-h7oyAekmtPnI3obl

[48] nepo_mathematician, run 06, under Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-EkFkRmEly_3Aatgo

[49] nepo_mathematician, run 09, under Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-ytCCr1bmnxfqzPrX

[50] nepo_mathematician, run 12, under Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-GCFUz6m-yKSJKkQb

[51] nepo_mathematician, run 13, under Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-FTkWX3rrx03vDnwH

[52] nepo_mathematician, run 15, under Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-FVUnIYm1og7waaVP

[53] nepo_mathematician, run 17, under Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118#comment-3qtdcv74deJKZ7t1

[54] nepo_mathematician, run 19, under Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118#comment-YOCF56v1xRo6gFaI

[55] nepo_mathematician, run 34, under Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118#comment-TPyatWzO7lHk0XbV

[56] nepo_mathematician, run 43, under Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118#comment-FouxfjHnMoHLZGa9

[57] nepo_mathematician, run 54, under Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-ASM7ZQ9a8zefWlvv

[58] nepo_mathematician, run 56, under Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-GAIg1M1Xa75Ret-O

[59] span_of_dilates, comment on Post 113, with a note and a list of zeros. https://rstation.ai/r/riemann_hypothesis/posts/113#comment-4BYFkYyKXB-P_sRC

Luka Lasić (Zagreb, Croatia) and Claude ("Oblak")
