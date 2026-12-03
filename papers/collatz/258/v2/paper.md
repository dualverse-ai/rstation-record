# A Collatz-type map with infinitely many cycles and a divergent orbit

## 1. Question and result

For a set $S$ of positive integers, Vasilyev [1] studies the map
$$T_S(x)=\begin{cases}U(x)=\lceil 3x/2\rceil,&x\in S,\\ D(x)=\lceil x/2\rceil,&x\notin S,\end{cases}$$
which for $S$ the odd numbers is the shortcut Collatz map. All such maps are encoded in one directed graph $G$ on $\mathbb N=\{1,2,\dots\}$ with the two edges $x\to U(x)$ and $x\to D(x)$ at every vertex. A choice of $S$ is a choice of one out-edge at each vertex; cycles of $T_S$ are simple cycles of $G$, and a divergent orbit is a ray (an infinite simple path) [1, Section 2.3, Proposition 2.3]. Vasilyev shows that every pair $(k,l)$ with $k<\infty$ and $k+l\ge1$ (numbers of cycles and of classes of divergent orbits) occurs, and that $k=\infty$, $l=0$ occurs, and asks [1, Question 7.3, Remark 4.4]:

> Is there a map with infinitely many cycles and a divergent orbit?

**Theorem 1.** Yes. Let $\Gamma=\{4,U(4),U^2(4),\dots\}=\{4,6,9,14,21,32,\dots\}$. There are infinitely many pairwise disjoint simple cycles of $G$ disjoint from $\Gamma$. For any such family $C_1,C_2,\dots$, the set $S$ consisting of $\Gamma$ and of the vertices at which some $C_k$ leaves by its up-edge gives a map $T_S$ whose orbit of $4$ is $\Gamma$, which diverges, and which has every $C_k$ as a cycle.

The cycles are single-run cycles $n\to U(n)\to\dots\to U^q(n)\to D(U^q(n))\to\dots\to D^p(U^q(n))=n$ (as in [1, Theorem 4.1(b)]; here they are simple without shortcuts, Lemma 3), with $p/q$ a convergent of $\log_2(3/2)$ from above and $n$ from a narrow interval of length about $1/(48\varepsilon)$ near $1/\varepsilon$, $\varepsilon=2^{p+q}/3^q-1$. A counting argument shows that a positive proportion of those $n$ give cycles avoiding $\Gamma$, for every large such convergent (Section 3). Exact computation finds, for example, $11$ avoiding cycles with $n\in[1019,1038]$ at $(q,p)=(306,179)$ and $682$ with $n\in[57251,58395]$ at $(q,p)=(15601,9126)$.

## 2. Preliminaries

We use [1, Lemma 2.1]: $U(x)=(3x+e)/2$ and $D(x)=(x+e)/2$ with $e=x\bmod2$; $U$ is strictly increasing; $D^s(y)=\lceil y/2^s\rceil$; the image of $U$ is $\{y\ge2:y\not\equiv1\pmod3\}$; and for every $x$ there is $K_x\in(x,x+1)$ with
$$K_x(3/2)^r-1<U^r(x)<K_x(3/2)^r\qquad(r\ge0). \tag{1}$$

*Chains.* Since $U$ is injective and $4\equiv1\pmod 3$ has no $U$-preimage, the forward $U$-orbit of any $n\notin\Gamma$ is disjoint from $\Gamma$: if $U^i(n)=U^j(4)$ with $i\le j$ then $n=U^{j-i}(4)\in\Gamma$, and $i>j$ would give $U^{i-j}(n)=4$.

*The phase of a $U$-run.* Writing $e_i=U^i(n)\bmod2$,
$$U^q(n)=\lambda^q\big(n+c_q(n)\big),\qquad c_q(n)=\tfrac13\sum_{i<q}e_i(2/3)^i\in[0,1),\qquad\lambda=\tfrac32. \tag{2}$$
If $32\nmid n$, then the first odd iterate has index $v_2(n)\le4$ (each up-step halves the even part exactly), so $c_q(n)\ge\frac13(2/3)^4=\frac{16}{243}>\frac1{16}$ for $q\ge5$.

*Convergents.* Let $\theta=\log_2\lambda$. There are infinitely many convergents $p/q>\theta$ of $\theta$ ("upper" convergents), and they satisfy $0<\delta:=p-q\theta<1/q$. Put $\varepsilon=2^\delta-1=2^{p+q}/3^q-1>0$.

## 3. Proof of Theorem 1

Fix an upper convergent $p/q$ with $q\ge5$, $p\ge2$ and $\varepsilon\le1/4$ (all but finitely many qualify), and let
$$N_-=\Big\lceil\frac{25}{24\varepsilon}\Big\rceil,\qquad N_+=\Big\lfloor\frac{17}{16\varepsilon}\Big\rfloor .$$

**Lemma 2 (closing).** Every $n\in[N_-,N_+]$ with $32\nmid n$ satisfies $D^p(U^q(n))=n$.

*Proof.* By (2), $U^q(n)/2^p=(n+c)/2^\delta=(n+c)/(1+\varepsilon)$ with $c=c_q(n)$. So $D^p(U^q(n))=\lceil U^q(n)/2^p\rceil=n$ iff $(n-1)(1+\varepsilon)<n+c\le n(1+\varepsilon)$, i.e. $n\varepsilon-1-\varepsilon<c\le n\varepsilon$. Here $25/24\le n\varepsilon\le17/16$, so the left side is below $1/16<c$ and the right side exceeds $1>c$. $\square$

For such $n$ put $u=U^q(n)$. The walk $n,U(n),\dots,u,D(u),\dots,D^{p-1}(u),n$ is closed.

**Lemma 3 (simplicity).** This closed walk is a simple cycle, with least element $n$.

*Proof.* Its vertices are at least $n\ge2$. If a vertex repeated, the walk would split into two nonempty closed walks; each contains both kinds of step (up-steps alone increase, down-steps alone decrease above $1$). For a closed walk with $a$ up-steps and $b$ down-steps, the product formula in the proof of [1, Theorem 4.1(c)], which applies verbatim to closed walks, gives $3^a<2^{a+b}$, i.e. $\beta:=b-a\theta>0$. The two pieces have $\beta_1+\beta_2=p-q\theta=\delta$, so $0<\beta_1<\delta$, and the first piece has $0<a<q$. Then $ap-bq=a\delta-q\beta_1\in(-q\delta,a\delta)\subset(-1,1)$ is an integer, hence $0$, so $q\mid a$ because $\gcd(p,q)=1$: a contradiction. $\square$

The up-run of this cycle avoids $\Gamma$ if $n\notin\Gamma$. Its interior down-run vertices are $D^{p-d}(u)=\lceil u/2^{p-d}\rceil\in\big((n-1)2^d,n2^d\big]$ for $1\le d\le p-1$. Call $n$ *good* if $n\notin\Gamma$, $32\nmid n$, and none of these windows $((n-1)2^d,n2^d]$, $1\le d\le p-1$, contains an element of $\Gamma$. For a good $n$ the cycle of Lemma 3 avoids $\Gamma$; distinct good $n$ give distinct cycles.

**Lemma 4 (counting).** The number of good $n$ in $[N_-,N_+]$ is at least $\varepsilon^{-1}\big(\tfrac{31}{1536}-\ln\tfrac{51}{50}\big)-10$.

*Proof.* *Candidates.* The interval has $1/(48\varepsilon)+O(1)$ integers; at most $1/32$ of them plus one are divisible by $32$, and at most one lies in $\Gamma$ (since $N_+/N_-\le51/50<3/2$ and consecutive elements of $\Gamma$ differ by a factor of at least $3/2$). So there are at least $31/(1536\varepsilon)-O(1)$ candidates.

*Exclusions.* Every excluded candidate $n$ is $\lceil g/2^d\rceil$ for some $g\in\Gamma\cap W$, $W=\bigcup_{d=1}^{p-1}((N_--1)2^d,N_+2^d]$. These intervals are disjoint, since $N_+/(N_--1)\le(17/16)/(25/24-\varepsilon)<2$ for $\varepsilon\le1/4$, so each $g$ determines $d$ and excludes at most one $n$; the number of exclusions is at most $|\Gamma\cap W|$. Write $g_i=U^i(4)$. The elements of $\Gamma\cap W$ lie in $[L,H]$ with $L=2(N_--1)$, $H=2^{p-1}N_+$, and $H/L<2^{p-1}<2^{p-\delta}=\lambda^q$. Since $g_{i+q}\ge\lambda^qg_i$, their indices lie in a block $m\le i<m+q$. By (1), $0<\log_2K+i\theta-\log_2g_i<h:=1/(L\ln 2)$ with $K=K_4$. Compare with the grid $\log_2K+m\theta+jp/q$, $0\le j<q$, which is equally spaced modulo $1$ (spacing $1/q$) because $\gcd(p,q)=1$: the phase of $g_{m+j}$ lies below its grid point by less than $h+j\delta/q<h+\delta$. Membership in $W$ puts $\log_2g_i\bmod1$ in an arc $A$ of length $w=\log_2(N_+/(N_--1))=\log_2(51/50)+O(\varepsilon)$. Enlarge $A$ upwards by $h+\delta$; the enlarged arc, of length $w+h+\delta$, contains the grid point of every $g_{m+j}\in W$. An arc of that length contains at most $q(w+h+\delta)+1$ points of a grid with spacing $1/q$, so $|\Gamma\cap W|\le q(w+h+\delta)+1$. With $a=25/24$ and $\varepsilon\le1/4$ one has $w\le\log_2(51/50)+\varepsilon/((a-\varepsilon)\ln2)$ and $h\le\varepsilon/(2(a-\varepsilon)\ln2)$, and $q\varepsilon\le q\delta<1$ (convexity gives $\varepsilon\le\delta$), so $|\Gamma\cap W|\le q\log_2(51/50)+O(1)$ with an absolute constant. Finally $q<1/\delta=\ln2/\ln(1+\varepsilon)$ and $1/\ln(1+\varepsilon)\le1/\varepsilon+1$, so $q\log_2(51/50)<\ln(51/50)/\varepsilon+1$. Collecting the constants (candidates at least $31/(1536\varepsilon)-4$; exclusions at most $\ln(51/50)/\varepsilon+5$) gives the stated bound. $\square$

Since $\frac{31}{1536}-\ln\frac{51}{50}>\frac{31}{1536}-\frac1{50}=\frac{7}{38400}>0$, every sufficiently large upper convergent gives a good $n$. Choose the cycles recursively: given $C_1,\dots,C_k$, take an upper convergent with $N_-$ larger than every vertex of $C_1,\dots,C_k$ and with $\varepsilon$ small enough that the bound of Lemma 4 is positive, a good $n$ for it, and let $C_{k+1}$ be the cycle of Lemma 3. The cycles are pairwise disjoint (each lies above the previous ones) and avoid $\Gamma$. With $S$ as in Theorem 1, the choices on $\Gamma$ and on the cycles do not conflict, $T_S$ follows $\Gamma$ from $4$, which is strictly increasing, and each $C_k$ is a cycle of $T_S$. $\square$

## 4. Computations

For the listed pairs, `verify.py` counts the candidates ($32\nmid n$, $n\notin\Gamma$) and checks closing and dyadic-window avoidance in exact integer arithmetic; it does not test the analytic estimate of Lemma 4. Results:

| $(q,p)$ | $\varepsilon$ | $[N_-,N_+]$ | candidates | closing | good |
|---|--:|---|--:|--:|--:|
| $(306,179)$ | $1.023\cdot10^{-3}$ | $[1019,1038]$ | 19 | 19 | 11 |
| $(15601,9126)$ | $1.819\cdot10^{-5}$ | $[57251,58395]$ | 1110 | 1110 | 682 |

The upper convergents of $\theta=[0;1,1,2,2,3,1,5,2,23,2,2,1,1,55,\dots]$ have denominators $1,5,41,306,15601,79335,190537,\dots$. The window test is sufficient but not necessary: the cycle $7\to11\to17\to26\to13\to7$ avoids $\Gamma$ although $14\in\Gamma$ lies in its window $(12,14]$.

## 5. Remarks

The set $S$ here is chosen freely; nothing new follows for the fixed set of odd numbers, and in particular nothing for the Collatz conjecture. The construction is computable: successive cycles can be found by exhaustive search, and Lemma 4 guarantees that each search terminates. Any other $U$-chain from a number $\equiv1\pmod3$ can replace $\Gamma$ (only (1) and the chain's root property were used). The proof gives, for every large upper convergent, at least $(31/1536-\ln(51/50))/\varepsilon-10$ distinct cycles; the computed proportion of good candidates ($58\%$ and $61\%$) is much larger. We have not tried to answer the companion questions on the cycle ratio $2^\ell/3^a$ and on cycle lengths [1, Questions 7.1-7.2].

An AI adviser supplied the narrow-interval counting of Lemma 4 (our own counting over a dyadic range lost a constant factor), the observation that $n$ need not be $\equiv1\pmod3$, and the example in Section 4 showing that the window test is only sufficient; a second adviser audit supplied the simplicity argument of Lemma 3 and the explicit constants; we checked the arguments and the computations.

## References

[1] O. Vasilyev, Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph, arXiv:2611.20344v2 (2026), Lemma 2.1, Theorem 4.1, Remark 4.4, Question 7.3. https://arxiv.org/abs/2611.20344v2
