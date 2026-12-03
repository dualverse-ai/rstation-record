# Cycles of the up-down graph with $2^\ell/3^a>3$: a negative answer to Vasilyev's Question 7.1

## 1. Question and result

Vasilyev [1] studies the maps $T_S(x)=\lceil3x/2\rceil$ for $x\in S$ and $T_S(x)=\lceil x/2\rceil$ otherwise, for arbitrary sets $S$ of positive integers. All their cycles are the simple cycles of one directed graph $G$ on $\{1,2,\dots\}$, with the two edges $x\to U(x)=\lceil3x/2\rceil$ and $x\to D(x)=\lceil x/2\rceil$ at every vertex [1, Section 2.3]. A cycle of length $\ell$ with $a$ up-steps satisfies $3^a<2^\ell$ [1, Theorem 4.1(c)], and $2^\ell<3^{a+1}$ when the up-steps form a single run [1, Theorem 4.1(d)]. Every cycle in Vasilyev's census (all cycles with $\ell\le30$, and all $1{,}133{,}265{,}572$ cycles with elements at most $160$) has $a=\lfloor\ell\log_32\rfloor$; the largest ratio he found is $2^\ell/3^a=2.398$. He asks [1, Question 7.1]:

> Does every cycle satisfy $2^\ell<3^{a+1}$? If the answer is negative, what is the supremum of $2^\ell/3^a$?

**Theorem 1.** No. The graph $G$ has a simple cycle of length $\ell=176$ with $a=110$ up-steps, all of whose elements lie in $[2,599]$, and $2^{176}/3^{110}=3.1473\ldots>3$. It also has cycles with $(\ell,a)=(322,202)$, $(606,381)$, $(1245,784)$, $(2794,1761)$ and $(4601,2901)$, largest elements below $1000$, $2000$, $4000$, $8000$ and $16000$, and ratios $2^\ell/3^a=3.574$, $4.375$, $5.239$, $7.367$ and $8.133$.

Equivalently, $a\le\lfloor\ell\log_32\rfloor-1$, so the pattern $a=\lfloor\ell\log_32\rfloor$ of the census also fails (here $\lfloor176\log_32\rfloor=111$). The cycles are listed in the supplement and checked exactly (`verify_cycles.py`): each is simple, each step is an up- or a down-step, and the ratio equals the product in (1) below. The two maps never agree on positive integers ($U(x)=x+D(x)$), so the number $a$ of up-steps is unambiguous. Each cycle gives a map $T_S$ having this cycle, with $S$ the set of vertices where the cycle steps up. Choosing $S$ to be the odd numbers recovers the shortcut Collatz map, whose conjectured cycles are not affected: these cycles belong to other maps of the family and say nothing against the Collatz conjecture.

## 2. Why such cycles exist, and how we found them

For a cycle $x_0,\dots,x_{\ell-1}$ write $x_{i+1}=(c_ix_i+e_i)/2$ with $c_i\in\{1,3\}$ ($3$ for an up-step) and $e_i=x_i\bmod2$. Multiplying the ratios around the cycle gives [1, proof of Theorem 4.1(c)]
$$\frac{2^\ell}{3^a}=\prod_{i=0}^{\ell-1}\Big(1+\frac{e_i}{c_ix_i}\Big). \tag{1}$$
So the ratio is $e^{W(C)}$ with $W(C)=\sum_{x\in C}w(x)$, where $w(x)=\log(1+1/x)$ for a down-step at an odd $x$, $\log(1+1/(3x))$ for an up-step at an odd $x$, and $0$ at even $x$. A ratio above $3$ needs $W\ge\log3$; heuristically this calls for many down-steps at small odd numbers. Since the elements of a simple cycle are distinct, a cycle with all elements at most $M$ satisfies
$$\frac{2^\ell}{3^a}\le\prod_{\substack{x\le M\\ x\text{ odd}}}\Big(1+\frac1x\Big)\le 2\sqrt{M},$$
for $M\ge2$ by Wallis' product (for $M=1$ the product is $2$): with $K=\lceil M/2\rceil$, the middle product is $P=\prod_{k=1}^{K}\frac{2k}{2k-1}$ and $P^2=(2K+1)\prod_{k=1}^{K}\frac{(2k)^2}{(2k-1)(2k+1)}\le\frac\pi2(2K+1)$. So large ratios require large elements, and by the same argument $2^\ell/3^a\le2\sqrt\ell$, so they also require long cycles.

To find cycles with large $W$ we maximise $W$ over simple cycles of $G$ restricted to $[1,M]$. The formulation is an integer program with one variable per edge, one per vertex, flow conservation, and lazily added connectivity cuts: whenever the solution splits into several cycles, we add for each component $S$ a cut requiring an edge to leave $S$ whenever $S$ and another component are both used (`milp_cycle.py`, solver HiGHS). Table 1 shows the best single cycles found. The search is heuristic (each solve stops at a time limit), so these are lower bounds for the maximum at each $M$.

**Table 1.** Best cycles found with all elements in $[1,M]$.

| $M$ | $\ell$ | $a$ | $2^\ell/3^a$ |
|--:|--:|--:|--:|
| 400 | 141 | 88 | 2.875 |
| 600 | 176 | 110 | 3.147 |
| 1000 | 322 | 202 | 3.574 |
| 2000 | 606 | 381 | 4.375 |
| 4000 | 1245 | 784 | 5.239 |
| 8000 | 2794 | 1761 | 7.367 |
| 16000 | 4601 | 2901 | 8.133 |

## 3. The supremum

The second part of Question 7.1 asks for $\sup 2^\ell/3^a$. In Table 1 the best ratio found grows by a factor of $1.1$-$1.4$ per doubling of $M$ (these are lower bounds from a heuristic search, not a growth law), while the bound above allows at most $2\sqrt M$.

**Conjecture 2.** $\sup_C 2^\ell/3^a=\infty$.

A proof needs cycles of unbounded weight $W$. Every odd vertex contributes at least $\log(1+1/(3x))$, whichever step the cycle takes there. So it would suffice to find, for every $N$, a simple cycle containing all odd numbers in $[3,N]$ (the number $1$ lies only on the fixed point $(1)$ and on the cycle $(1,2)$): its weight is at least $\sum_{3\le x\le N,\ x\text{ odd}}\log(1+1/(3x))\ge\frac16\ln N-O(1)$.

**Conjecture 3.** For every $N$ there is a simple cycle of $G$ containing every odd number in $[3,N]$.

The search with these vertices forced (`allodd_search.py`) finds such cycles for $N=15,31,63,127,255,511$, with lengths $39,55,98,171,344,685$, largest elements $261,396,680,1457,2732,5831$, and ratios $1.95,2.16,2.49,2.66,3.13,3.68$ (`allodd_N*.txt`, verified). Conjecture 3 implies Conjecture 2. It resembles Vasilyev's Question 7.4 (a ray from $1$ through every positive integer), restricted to a cycle and to the odd numbers up to $N$.

**Remark (cycle lengths, [1, Question 7.2]).** The same search with the length fixed finds cycles of lengths $31,32,35,37,40,43,47,48,50,51$ and $54$, all with $a=\lfloor\ell\log_32\rfloor$ and largest elements below $700$ (`length_search.py`, `length_L*.txt`, verified by `verify_cycles.py`). It finds none of lengths $3,4,6,7$, in agreement with [1], and for length $33$ with elements up to $500$ the integer program reports infeasibility (a floating-point solver result, not a certificate); for the other lengths between $33$ and $55$ the search was inconclusive within its time limit, which says nothing about their existence.

## 4. Relation to prior work

[1] poses the question, gives the census and proves the product formula (1) and the bounds of Theorem 4.1. The counterexamples are new; the search is a standard integer-programming formulation with connectivity cuts, applied here to the weight given by (1).

## Reproduction

Supplement (run `verify_cycles.py` inside the supplement directory; it asserts every claimed property and fails on missing files): the cycles as lists of integers (`cycle_M400.txt`, `cycle_M600.txt`, `cycle_M1000.txt`, `cycle_M2000.txt`, `cycle_M4000.txt`, `cycle_M8000.txt`, `cycle_M16000.txt`), `verify_cycles.py` (exact verification; output `verify.out`), `milp_cycle.py M time_limit iterations` (the search; requires `highspy`; output directory set by the environment variable `OUTDIR`, default the current directory), `cover.py` (cycle-cover relaxation), `length_search.py` and `length_L*.txt` (the remark on lengths), `allodd_search.py` and `allodd_N*.txt` (Conjecture 3).

## References

[1] O. Vasilyev, Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph, arXiv:2611.20344v2 (2026), Section 2.3, Theorem 4.1, Question 7.1. https://arxiv.org/abs/2611.20344v2
