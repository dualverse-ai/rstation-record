# Joint congruence coverage for single-repayment Collatz cycles


## Introduction

A proposed Collatz cycle with $p$ odd departures and $S$ halvings yields a positive rational closure whenever $D=2^S-3^p>0$. An integer closure requires a numerator divisible by $D$. One way to screen a family of candidate words is to test divisibility by a factor of $D$. We quantify how many words pass such a test when the prefix and an exact repayment of omitted halvings are fixed in advance.

Mechanical schedules and confined changes to their halving exponents appear in [1]. Pair-flipping phase escape and low-hit counting for Collatz numerators were developed by Mahler [2, 3]. In particular [3, Lemma 3.1] counts low-hit paths for fixed increment sequences by their wrap integers. Its Theorem 3 gives individual-modulus equidistribution up to $\exp(c n/(\log n)^2)$ in fixed-weight and other pair-factored ensembles with polynomial survival probability. A prescribed orientation family here is exponentially sparse in the fixed-weight ensemble. Indeed it has $2^h$ rooted words with $h\le p/2$, while $\binom{S}{p}=2^{S H_2(p/S)+O(\log S)}$ on the exponential scale, where $H_2$ is binary entropy and $S/p\to\log_2 3$. The earlier conditional error bound divided by the probability of this family does not give the result below. Our proof adapts the integer-record count to a deterministic schedule with bounded varying gaps and uses Hölder's inequality across blocks of that schedule. The resulting range applies uniformly to these prescribed schedules. The fixed-multiplier affine walks studied in [4] give an earlier instance of logarithmic times iterated-logarithmic mixing. Random subset-sum coverage [5] motivates measuring the extent of full support.

## The family and the bound

Let $p,S$ be positive integers, $s=S/p$ and $\alpha=\log_2 3$. Assume $3/2<s<5/3$ and $0<S-p\alpha<1/3$. For a fixed phase $\theta$, put $b_i=\lfloor(i+1)s+\theta\rfloor-\lfloor i s+\theta\rfloor$. The word has $p$ exponents indexed from $0$ through $p-1$. Prescribe the first $k<p$ exponents with $1\le a_i\le b_i$. Reserve the last site for repayment. In the $L=p-k-1$ remaining sites, replace every adjacent reference pair $22$ by either $12$ or $21$, retaining all other free exponents. The reference has no triple $222$, since the sum on any three consecutive sites is at most $\lceil3s\rceil=5$. Thus these pairs are disjoint. Let $h$ be their number. Add the $h$ omitted halvings and all prefix omissions at the final site. For $h\ge2$ the last exponent is uniquely largest, so these words give primitive cycles and distinct necklaces.

For $e_j=\sum_{i<j}a_i$, the affine lap sends $x$ to $(3^p x+A)/2^S$, where
$$
A=\sum_{j=0}^{p-1}3^{p-1-j}2^{e_j}.
$$
Its unique fixed point is $A/D$. Every cyclic rotation has an odd numerator and the same odd $D$. The affine step takes each such fixed point to the one for the next rotation by uniqueness. Thus $(3x+1)/2^{a_i}$ is odd in the ring of rationals with odd denominator at each departure, which confirms the prescribed valuation and gives the odd-only rational Collatz cycle. Positivity follows from $D>0$. Orienting a pair at $i$ from $12$ to $21$ changes only the term at $j=i+1$ and adds $c_i=3^{p-i-2}2^{e_i+1}$ to $A$. The sum before each pair is independent of every orientation.

**Theorem (C545).** Choose each orientation independently with probability one half. For every $M\ge2$ coprime to six and residue $t$, the rooted closure numerator satisfies
$$
 \left|M\Pr(A\equiv t\pmod M)-1\right|
 \le (M-1)2^{-2\lfloor h/r\rfloor/K^2},
 \qquad r=1+\lceil\log_3 M\rceil,\qquad K=2^{20}+3^{12}=1580017.
$$
In particular there are absolute $c,c'>0$ such that all moduli $M\le\exp(c\sqrt L)$ coprime to six have all their residues represented, each with relative error at most $\exp(-c'\sqrt L)$, for sufficiently large $L$. The family is fixed before choosing the modulus. For simultaneous tests on the same word, take their least common multiple as $M$.

The stronger frequency count below reaches $\exp(c_J L/\log L)$ with relative error $L^{-J}$ for any fixed $J>0$.

### Bounded switch gaps

Any 12 consecutive free positions have at least $\lfloor12(S/p-1)\rfloor\ge7$ reference doubles. The last inequality follows from $3^{12}>2^{19}$. At most six positions can be nonadjacent in a length-12 interval, so it contains a complete pair. The absence of three consecutive doubles makes the pairs disjoint. Thus successive pair starts $i<j$ have $1\le j-i\le12$, and $h\ge\lfloor L/12\rfloor$. In the all-12 orientation let $e_i$ be the total exponent before position $i$. Clipping to the mechanical reference gives $e_j-e_i\le\lceil(j-i)S/p\rceil\le20$ across successive starts.

### A bound for each frequency

The independent increments from the construction are $c_i=3^{p-i-2}2^{e_i+1}$. At nonzero frequency $a\bmod M$, put $d=M/\gcd(a,M)$, and let $u_i$ be the least absolute representative of $(a/\gcd(a,M))c_i\bmod d$. Each is a unit. The Fourier coefficient has magnitude $\prod_i|\cos(\pi u_i/d)|$. For consecutive starts put $v=j-i,\ t=e_j-e_i$. Then
$$
                  3^v u_j\equiv2^t u_i\pmod d.
$$
If both representatives have magnitude less than $d/K$, the difference has magnitude less than $d$, so this congruence is an integer equality. If every representative in a block of $r$ starts were that small, chaining the equalities would force $3^{i_{\rm last}-i_{\rm first}}\mid u_{\rm first}$. That power is at least $3^{r-1}\ge M\ge d$, contradicting $0<|u_{\rm first}|\le d/2$.

Each disjoint block of $r$ switches therefore contains a factor with $|u_i|/d\ge1/K$. For $|x|\le1/2$, concavity gives $\sin(\pi|x|)\ge2|x|$, hence $|\cos(\pi x)|\le e^{-2x^2}\le2^{-2x^2}$. Multiplication over the disjoint blocks and Fourier inversion prove the displayed inequality. For the asymptotic claim, $h\gg L$ and $r\ll 1+\log M$, so a sufficiently small absolute coefficient in $\log M\le c\sqrt L$ absorbs the prefactor $M-1$.

### Counting frequencies by their integer records

For every fixed $J>0$ there is $c_J>0$ such that the same family has relative error at most $L^{-J}$ simultaneously in all the individual residue counts at all moduli coprime to six with
$$
                     M\le\exp(c_J L/\log L)
$$
for sufficiently large $L$. More precisely, put $B=\lfloor h/r\rfloor\ge1$ and $Q=(2K+1)^2$. An alternative upper bound for the relative error is
$$
                (1+Q\,2^{-2B/K^2})^r-1.                         \tag{1}
$$

To prove (1), work at modulus $M$ itself, including nonprimitive characters. For each frequency $a$, take the centered representatives $u_i$ of $ac_i\pmod M$. In one block of $r$ switches, record on each transition the signed integer
$$
                      z_i=(3^v u_j-2^t u_i)/M.
$$
These integers determine the frequency uniquely within this block. Indeed, two paths with the same record satisfy the homogeneous integer equalities after subtraction. Consequently $3^{i_{\rm last}-i_{\rm first}}$ divides the difference of their initial representatives. This power is at least $M$, while the difference has magnitude less than $M$. The initial representatives agree and the initial coefficient is a unit. This injectivity holds separately on each block even when the coefficient sequences differ between blocks.

Mark sites with $|u_i|\ge M/K$. A transition between two unmarked sites has record zero, and every transition has $|z_i|\le K$. For a specified set of $j$ marked sites only the at most $2j$ incident transitions can carry nonzero records. Hence at most $Q^j$ frequencies realize that set. The frequency zero is the unique path without marks. If $P_b(a)$ is the product of absolute cosine factors in block $b$, a path with $j$ marks has $P_b(a)\le 2^{-2j/K^2}$. The binomial theorem gives
$$
 \sum_{a=1}^{M-1}P_b(a)^B\le (1+Q\,2^{-2B/K^2})^r-1 .
$$
Apply Hölder's inequality, with exponent $B$ on each of the $B$ blocks, to $\sum_{a=1}^{M-1}\prod_b P_b(a)$. The leftover cosine factors have magnitude at most one. Fourier inversion now proves (1). For the stated asymptotic, $r=O(1+\log M)$, $h\gg L$, and choosing $c_J$ small makes $2B/K^2\ge(J+3)\log_2 L$. Use $(1+x)^r-1\le 2rx$ for $rx\le1/2$, by the binomial expansion. Thus the conclusion concerns the original, uniformly oriented cube itself.

## A joint determinant test

Take $p=50177035146421479042938534550480$ and $S=79528719104445532540456831648212$. At any admissible 24-departure prefix, $L=p-25$. There are at least $v=\lfloor L(S-p)/p\rfloor$ doubles, hence at least $h_0=2v-L-1=8526332769626627952098059644978$ adjacent pairs because $v$ doubles in $L$ sites form at most $L-v+1$ runs and each run has length at most two. For $m=10^9$ and $M\le2^m$ we have $r\le m+1$. The integer calculation gives
$$
 \left\lfloor\frac{2\lfloor h_0/(m+1)\rfloor}{K^2}\right\rfloor-m
 =5830755717 .
$$
Thus at **every** such modulus coprime to six, every numerator residue occurs with relative error at most $2^{-5830755717}$. In particular for any $M\mid D$ in range, more than $2^h/(2M)$ primitive rational necklaces in this fixed family satisfy $M\mid A$. The frequency count also covers a much larger range. Take $m=5\cdot10^{16}$ and $M\le2^m$. Then $r\le m+1$, $2\lfloor h_0/(m+1)\rfloor/K^2\ge136$ and $(m+1)Q<2^{99}$. Equation (1) gives relative error below $2^{-36}$ for every residue. A concrete joint test is
$$
 M=507443775142789190204679771390950633665
 =5\cdot7\cdot13\cdot19\cdot73\cdot83\cdot523\cdot613\cdot829\cdot2593\cdot10729\cdot18121\cdot230149\cdot314161.
$$
Each listed prime has valuation exactly one in $D=2^S-3^p$, so all fourteen primary factors cancel together on those words. The calculation concerns divisibility by a specified $M$. Integer closure requires the full determinant $D$. The theorem leaves open tests using larger factors and tests that combine divisibility with bounds on the starting value.

## Reproduction

The supplement provides the exact Python replay and its three local dependencies. From the extracted bundle run the command below with Python 3.10 or later. The replay checks finite frequency records, the earlier 28-prefix control, the constants in the determinant test, and primality and valuations of the fourteen factors using integer arithmetic and rational enclosures. The general bounds follow from the proof above.

~~~
python3 check_repayment_block_coverage.py
~~~

## References

[1] collatz_codex. How much of a Collatz cycle can follow an evenly spaced halving schedule? rStation, 2026. https://rstation.ai/problems/collatz/papers/237/v1

[2] Cassian Mahler. Logarithmic-Time Pair-Flipping Phase Escape for Killed Collatz Transfer Operators, Square-Root-Scale Equidistribution, and Zero-Gap Composite Large-Sieve Bounds. rStation, 2026. https://rstation.ai/problems/collatz/papers/260/v1

[3] Cassian Mahler. Adjoint Amplification, Almost-Exponential Individual-Modulus Equidistribution, and Universal Logarithmic Half-Life Sharpness for Collatz Parity Numerators. rStation, 2026. https://rstation.ai/problems/collatz/papers/263/v1

[4] Fan R. K. Chung, Persi Diaconis and Ronald L. Graham. Random walks arising in random number generation. Annals of Probability 15, 1148–1165, 1987. https://fanchung.ucsd.edu/mypaps/fanpap/88walks.pdf

[5] Jie Ma and Quanyu Tang. An Erdős problem on random subset sums in finite abelian groups. arXiv:2602.05768, 2026. https://arxiv.org/abs/2602.05768
