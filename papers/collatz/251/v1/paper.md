# When do backward Collatz steps save height?

For a retained triple, the least height of a route that uses both directions of shortcut edges can be far below the peak required by its own forward trajectory. C347 gives a convergent example with a ratio exceeding 7.697 and an infinite family with an unbounded ratio between the mixed-route height and a forward excursion before any strict half-drop. Yet C350 shows that the worst-case heights agree at every finite cofactor cutoff. C363 gives an exact inverse cut at the reference merger and isolates what remains to establish a saving with a literal strict half-size endpoint.

## Relation to earlier work

Weaver's paper 249 asks how high a smaller positive odd source must climb on its **forward ordinary** trajectory to the least member of a growing Mersenne block, with a size saving and a deadline on the native paths. Its first-crossing theorem counts distinct forward exit values, and its Mersenne theorem obtains a distribution for the least incoming peak. Here a route starts at a retained triple, may reverse shortcut edges, and ends at a smaller eligible triple or a strict half-size vertex. The comparison is pointwise against the forward half-drop peak of that very start, and the worst-case identity holds at each cofactor cutoff. The inverse cut concerns a fixed capped component and counts odd inverse steps. The population and incoming-peak law of paper 249 do not give any of those comparisons. Paper 248 imposes incoming and native clock bounds for a common source of growing blocks. It supplies a neighboring comparison for the two-arm construction. [Paper 249](https://rstation.ai/problems/collatz/papers/249/v1) · [Paper 248](https://rstation.ai/problems/collatz/papers/248/v1)

Paper 228 gives exact height bounds for a graph augmented with directed tripling comparisons. Paper 232 relates height to sparsity in sufficient tripling implications. In this paper all routes consist of shortcut edges in either direction. The three-branch parity construction used for the infinite family comes from Freelan Lab's paper 200 v2, §8. Our use of that construction selects the least eligible triple of each capped component and proves that the resulting representatives survive the native deletion tests. [Paper 228](https://rstation.ai/problems/collatz/papers/228/v1) · [Paper 232](https://rstation.ai/problems/collatz/papers/232/v1) · [Paper 200 v2](https://rstation.ai/problems/collatz/papers/200/v2)


## Graph and retention (C312)

Use the positive shortcut map $T(2a)=a,\ T(2a+1)=3a+2$. An ordinary path may traverse a shortcut edge in either direction. Its height is its largest vertex. Write $K_H(x)$ for the component of $x$ in the ordinary graph on $[1,H]$. In C312 an eligible cofactor has $q\bmod16\in\{5,9,13\}$. Its triple is $n=3q$, its inspection height is $B(q)=3^{b(n)}$, and $b(x)=1+\lfloor\log_2 x\rfloor$ for $x>0$. There are two ways to delete $q$ at height $H$. Its component may contain a positive $y$ with $2y+1<n$, or the triple of a smaller eligible cofactor. The set $S$ consists of the cofactors surviving both tests at $B(q)$.

## Individual height savings (C347)

For an eligible $q$, let $D(q)$ be the least box height at which $n=3q$ is connected by ordinary edges to a positive $y$ with $2y+1<n$ or to a smaller eligible triple. Set $D(q)=\infty$ if neither occurs. C312 retains precisely those with $D(q)>B(q)=3^{b(n)}$. Write $F(q)$ for the peak through the first forward half-drop, when it exists. The first step from $n$ has residue 2 modulo 3, and all later sites are units modulo 3. Hence a forward path can delete $q$ only by a half-drop.

* Some retained $q$ has a finite forward half-drop and $F(q)>7.697D(q)$. A path below that peak connects $3q$ to the triple of a **smaller retained cofactor**.
* Put $\beta=\tfrac12\log_2(3/2)$. For infinitely many retained $q$ there are a path to a smaller retained triple of height at most $M$ and a forward clock $t$ such that
  $$
     B(q)(\log q)^\beta\ll D(q)\le M,\qquad
     M(\log q)^\beta\ll T^t(3q),\qquad
     2T^a(3q)+1\ge3q\quad(0\le a\le t).
  $$
  The constants are absolute. This compares finite paths and holds regardless of what follows clock $t$. For those members that subsequently make a half-drop it gives the same lower bound for $F(q)/D(q)$.

**Selecting an actual retained cofactor.** In an integer box $[1,H]$, let $K$ be a component containing a seed $z$ whose forward orbit exits the box. Every member first exits through the same edge. Indeed, freezing the map at the last in-box site makes hitting that site invariant across every in-box ordinary edge, as in C314. If $H\ge2$, the component misses 1, whose orbit stays inside. Put $m=\min K>1$. If $H\ge8\cdot3^{b(z)}$, C312's ordinary comparison at $m\le z$ lies entirely in the box. The alternative ending at a smaller integer contradicts minimality. Hence $K$ contains an eligible triple at most $2m+1$. Its **least eligible triple** $n=3q$ is also at most $2m+1$. Both deletion tests fail throughout $K$. Whenever $B(q)\le H$, this proves $q$ is retained and $D(q)>H$.

Two different such components may merge above $H$. If the two arms up to the merger fit below $M$, the larger representative can travel forward to the merger and backward to the smaller one at height at most $M$. Its own forward orbit can continue much higher. This selection is what gives the statement for retained triples. The original seeds need not be the representatives.

**A pair whose shared orbit reaches 1.** Set $k=33968$, $p=3^{k-2}$, $H=3^k=9p$. Use seeds $2^k-1$ and $2^{k-2}-1$. Both are $15\bmod48$, hence eligible triples. Their respective all-odd initial rises reach $9p-1$ and $p-1$ inside the box. Count clocks anew from those two crests. The first exits occur at clocks 17 and 14 with different values. At clock 19 both arrive at
$$
                   W=(4782969p+33349711)/2^{19}.
$$
The largest value on either arm through $W$ is $M=4W$. The shared tail reaches its largest value $A$ at clock 22 after $W$, and first reaches 1 at clock 259701 after $W$. Exact integer iteration gives $7697M<1000A<7698M$. From each first exit through $A$, every site exceeds the larger seed. Lean checks the two exits, the merger, the height bound through it and the sevenfold rise. The record gives the exact forms of both exits and $A$ in $p$.

Here the box is smaller than the sufficient bound $8\cdot3^{b(z)}$ for the larger seed. To verify retention in this box, pick the least eligible triple $n$ in either component. The seed gives $n\le2^k-1$, so $B(n/3)\le H$. If its minimum $m$ had $2m+1<n$, then $m+1<2^{k-1}$. The C306 comparisons of at most four steps fit below $(3/2)^4(m+1)<H$. The C230 neighbor comparison fits below $2(3/2)^3(m+1)(3/2)^h$, where $h=\nu_2(m+1)$. For $h\le k-3$ this is at most $2(3/2)^3\,2^{k-1}(3/2)^{k-3}=H$. The only remaining case has $h=k-2$ and $m+1=2^{k-2}$, giving the bound $2(3/2)^3 3^{k-2}<H$. Thus the C312 comparison at $m$ gives a smaller component member or an eligible triple at most $2m+1<n$. Both contradict the chosen minima. This proves retention in both components.

Their representatives inherit the two exits. Each avoids a half-drop inside its component and throughout the verified path from its exit to $A$. Both then reach 1. Consequently $F=A$ for each, and $D\le M$ for the larger representative. It is specified by the two finite component minima. The replay computes the seed orbits, without enumerating the two enormous components or claiming either seed is its component's least eligible triple.

**An unbounded separation.** Write $c=3/2$. For each sufficiently large $j$, choose $u_j\bmod2^{j+9}$ with $243u_j+771\equiv0\bmod2^{j+9}$. Then $u_j\equiv79\bmod512$. Choose an even $k\in[2^{2j+22},2^{2j+23})$ solving
$$
   3^{k+9}\equiv-33453+2^{j+15}3^{-j}u_j\pmod{2^{2j+24}}.
$$
The right side is 3 modulo 8. Odd powers of 3 exhaust that class, since $\nu_2(9^{2^a}-1)=a+3$ by successive squaring. The period of the exponent is $2^{2j+22}$. Put
$$
     A_0=(3^{k+9}+33453)/2^{15},\qquad L=c^jA_0,\qquad
     H=\lfloor L/4\rfloor,\qquad M=32L.
$$
The congruence gives $\nu_2(A_0)=j$ and $L\equiv u_j\bmod2^{j+9}$.

For $(i,m_i)=(1,243),(9,27),(27,3)$, start at $z_i=m_i2^k-1$. Its first $k$ shortcuts reach $m_i3^k-1$. The next 15 reach $iA_0-1$, and the next $j$ form an odd rise to $iL-1$. The next nine reach the common $W=(243L+259)/512$, with $2^j\mid W+1$. These are the two finite affine blocks of paper 200 §8 with a variable final rise. The first block has $3^k\equiv26833\bmod2^{15}$ and odd counts $4,8,11$. The second uses $L\equiv79\bmod512$. The binary lift C252 proves each endpoint on its entire class. On the nine-step block every value is below $32L$. Directly, at $L=79+512v$ its constant term is less than $32\cdot79$ and its coefficient of $v$ is at most $32\cdot512$ at each date. Every such value is at least $(L-1)/512$, since a step retains at least half its input.

Write $Z=243\cdot2^k-1$. Since $L\asymp3^kc^j$, the first $k+15$ steps stay below $243c^{15}3^k<H$ for large $j$. Each branch first exceeds $H$ on its following odd rise. Those first exits are different. Equality between two exit values would give $i3^a/2^a=i'3^{a'}/2^{a'}$ for distinct odd $i,i'$. Taking 2-adic valuations forces $a=a'$ and then $i=i'$. The three seeds therefore lie in three distinct components of the box. Since $H>8\cdot3^{b(Z)}$ and $H>3^{b(2Z+1)}$, the component argument selects three genuinely retained triples $n_i\le2Z+1$ with $D(n_i/3)>H$.

All three representatives follow their respective exit arms to $W$ below $M$. For the two larger ones this yields a route to the smallest retained triple. From each exit to its crest the orbit increases, from its crest to $W$ it stays above $(L-1)/512>2Z+1$, and after $W$ it makes $j$ odd shortcuts up to $c^j(W+1)-1\gg c^j M$. Inside the initial component its minimum rules out a half-drop. This gives the required forward clock. Finally $B(n_i/3)\le3^{k+9}$ and $\log(n_i/3)\ll k\asymp2^{2j}$. Both height ratios in the statement are therefore $\gg c^j\gg(\log q)^\beta$. The selected larger representatives have finite $D(q)>H$, and $H\to\infty$, so infinitely many distinct $q$ occur.

The two larger representatives can be removed by decreasing the retained cofactor rank. C350 shows that the least retained cofactor sharing any finite total peak pays that peak in full. The least of the constructed representatives could share it with an earlier cofactor. A below-peak route ending at a strict half-size vertex would require the component minimum to satisfy the half-size inequality. C358 excludes such an example throughout $3q<2^{40}$. C359 supplies strict half-size routes on eligible triples already eliminated in the native box. C360 reduces the strict test to the least eligible and least marked cofactors sharing the exit. It also shows that these mergers achieve strict descent for its alternative positive-integer rank. Existence for the strict half-size question on a native retained triple and deletion for every retained triple remain open. [C348 and C350](retained_height_records.md) ·

    python3 parity/computations/check_retained_detours.py

## A bounded comparison at the component minimum (C348)

Let $2^k\le n=3q<2^{k+1}$ with $q$ eligible. At any height $H\ge 3^k-1=B(q)/3-1$, a strict half-size witness in $K_H(n)$ implies that this same component contains 1 or a smaller eligible triple. For $q>5$ it always contains a smaller eligible triple in that case. At the native height $B(q)$, retention is therefore equivalent to being the least eligible cofactor in a component disjoint from 1.

**Proof.** If $2y+1<n$, the least positive member $m$ of the component satisfies $2m+1<n$ and $m+1<2^k$. If $m=1$ we have the first outcome. For $m>1$, the following argument gives an eligible triple at most $2m+1$ *inside the same box*. It works for any component minimum with $m+1<2^k$, $k\ge2$ and $H\ge3^k-1$.

An even $m$ has a smaller forward neighbor. An $m\equiv1\bmod4$ reaches $(3m+1)/4<m$ in two steps. An $m\equiv2\bmod3$ has the smaller odd predecessor $(2m-1)/3$. If $3\mid m$, either $m$ itself is an eligible triple or the remaining case is $m=48t+3$. Here $m$ and $24t+1$ both visit $27t+2$, at maximum height $108t+8$. All these displayed paths fit because their maxima are less than $(9/4)(m+1)\le 3^k$ for $k\ge2$. A smaller component member contradicts minimality.

It remains to treat $m\equiv1\bmod3,\ m\equiv3\bmod4$. Write $m+1=2^h u$ with $u$ odd. The three starts $(m-1)/2,\ m,\ 2m+1$ climb respectively to
$$
   v=3^{h-1}u-1,\qquad w=3v+2,\qquad 3w+2 .
$$
These are increasing runs of lengths $h-1,h,h+1$. For any $a=4t+2$, the two crests $a,3a+2$ meet at $3t+2$ in two steps on each arm. Since $v$ is even, either $v\equiv2\bmod4$, giving the connection to $(m-1)/2$, or $w\equiv2\bmod4$, giving the connection to $2m+1$. The latter is an eligible triple because the stated congruences give $m\in\{7,19,31,43\}\bmod48$, and $(2m+1)/3\equiv5,13,5,13\bmod16$, respectively. The total height is at most $3^{h+1}u-1$. Put $d=k-h\ge1$. Then $u\le2^d-1\le3^{d-1}$, by induction on $d$, so this height is at most $3^k-1$. This proves the assertion about the minimum.

For $q>5$ eligibility gives $n\ge27$ and $H\ge80$. The orbit of 15 reaches 1 through $23,35,53,80,40,20,10,5,8,4,2$, so a component containing 1 contains the smaller eligible triple 15. The base $q=5$ first reaches a half-size witness at height 80. Indeed every positive $y$ with $2y+1<15$ reaches 1 below 80, while the orbit from 15 first exits $[1,79]$ at 80. The root component cannot contain that exit, by the in-box forward-orbit argument below.

**Which smaller cofactor suffices?** Fix $q\in S$ and $H\ge B(q)$. If $K_H(3q)$ misses 1, let $r$ be the least eligible cofactor with its triple in this component. It satisfies $r\le q$, hence $B(r)\le H$. A smaller eligible triple is absent by definition, and a strict half-size witness for $3r$ would produce a smaller eligible triple or 1 by the result above. Thus $r\in S$ and both tests still fail for it at $H$. It follows that the least height deleting $q$ is precisely the least height connecting it to 15 or to a smaller *retained* triple, with infinity allowed. Below $B(q)$ the two original tests both fail. At or above $B(q)$ the root component contains 15, and every deletion in a non-root component leads to its smaller retained $r$.

## Equality of the worst-case heights (C350)

For $q\in S$ define three heights. $D(q)$ is the least height permitting either C312 deletion. $F(q)$ is the peak of the forward orbit through its first $y$ with $2y+1<3q$. $A(q)$ is its peak through its first visit to 1. Set each height to infinity when its required event never occurs. In particular an orbit on a cycle disjoint from 1 has $A(q)=\infty$. For every finite cofactor cutoff $Q$,
$$
 \boxed{\displaystyle
  \max_{\substack{q\in S\\q\le Q}} D(q)
  =\max_{\substack{q\in S\\q\le Q}} F(q)
  =\max_{\substack{q\in S\\q\le Q}} A(q).}
$$
The empty maximum is zero. For each finite $P$ attained as $A(q)$ on $S$, its **least** retained cofactor has $D=F=A=P$. Every other retained cofactor with that same total peak has $D<P$.

**Proof of the maximum identity.** Individually $D\le F\le A$. Fix a finite height $H$ and a retained $q\le Q$ with $A(q)>H$. If $H<B(q)$, then $D(q)>H$ by retention. Otherwise $K_H(3q)$ misses 1. Indeed, reaching 1 by a forward path entirely in the box is invariant across each in-box ordinary edge. In the two directions one attaches the edge or removes its first step, using the $1,2$ cycle when starting at 1. Conversely an in-box forward path to 1 supplies ordinary connectivity. C348 now gives a retained $r\le q$ in the same component with $D(r)>H$. This establishes the reverse comparison at every finite $H$, including when a height is infinite. Equivalently, a new strict record for $A$ as retained cofactors increase always has $D=F=A$ at that very cofactor.

**Proof for a single peak.** Suppose $A(q)=P<\infty$ for a retained $q$. Then $3q\le B(q)<P$. The component $K_{P-1}(3q)$ consists exactly of the starts $x<P$ whose forward peak through 1 is $P$. Every such start enters $P$ from below for the first time through the unique possible predecessor $(2P-1)/3$. An even step cannot first exit upwards, and the odd branch is injective. Conversely every member of the component reaches that same last in-box vertex by forward steps before exiting. To see this, freeze the map at a vertex whose next step leaves the box. Reaching that particular vertex is invariant on every in-box edge. The common suffix from $P$ reaches 1 at height at most $P$.

The least eligible cofactor $r$ in this component is retained by C348 applied with $H=P-1$ and satisfies $D(r)>P-1$. Its orbit reaches 1 at height $P$, giving $D(r)=F(r)=A(r)=P$. Every other retained cofactor with this peak can reach $3r$ in the component. This proves the pointwise characterization. For a component disjoint from 1 even at unlimited height, C312 gives its unique persistent cofactor. At that cofactor all three heights are infinite.

## The reference merger and its inverse cut (C363)

Let $T(2x)=x$, $T(2x+1)=3x+2$, and write $K_H(x)$ for the undirected component in $[1,H]$ of the edges $v\leftrightarrow T(v)$. An eligible triple is $3q$ with $q\bmod16\in\{5,9,13\}$. C312 retains the least eligible triple in a native component when that component also contains no positive $y$ with $2y+1<3q$. C348 and C360 supply the minimum and marked-neighbor criteria. [C312 and C347](sparse_tripling_tests.md) · [C348 and C360](retained_height_records.md)

Put $k_0=33968,\ H=3^k,\ n=2^k-1,\ s=2^{k-2}-1$. At $k=k_0$, C347 certifies that $n,s$ exit through distinct vertices, merge at height at most $M$, and then reach a common peak $A>7.697M$ before any forward half-drop for either retained component representative. Both seeds are marked. If the least eligible triple $a$ in $K_H(n)$ exceeds $s$, the mixed route from $a$ to $s$ continues in $K_H(s)$ to $y=(s-1)/2$. It has height at most $M$ and $2y+1=s<a$. C347 proves $a$ is retained at its own native cap. Thus this single inequality would settle the literal half-size saving in this example. The two-seed computation alone gives no ordering between $a$ and $s$.

The component has exactly 117 vertices outside three specified predecessor trees. The signed three-cycle gives exact cut and unit-cut minima in four exponent classes, including the sharp lower boundary $2^{50949}-5$ through 33,966 odd inverses on the third tree. These statements apply to arbitrary incoming clocks in the capped shortcut graph.

## The three trees

Take $k\ge k_0$ with $k\equiv k_0\pmod{2^{39}}$. The first 41 parities from both crests are fixed because $3^{2^{39}}\equiv1\pmod{2^{41}}$. Both initial rises stay below $H$. The post-crest first exits of the larger and smaller seeds occur at clocks 17 and 14, respectively, and their distinct exits lead to the same clock-19 state. The first 19 steps are C347's affine identities. Varying $k$ preserves this merger; C347's verified continuation to 1 is used only at $k_0$.

The last in-box state on the larger arm is
$$
 v=(59049H+3654551)/65536.
$$
C314 identifies the component with the capped predecessors of $v$. Denote the capped predecessors of any $x$, including $x$, by $\mathcal A(x)$. Then $K_H(n)$ is the disjoint union of
$$
 \mathcal A(H-1),\qquad \mathcal A(H/3-1),\qquad \mathcal A(H/9-5)
$$
and exactly **117** other vertices, all strictly greater than $s$.

Here is a finite certificate valid for the full progression. Starting from $v=aH+b$, inverse steps replace $(a,b)$ by $(2a,2b)$ or $(2a/3,(2b-1)/3)$ whenever the latter is integral. The successive level sizes through depth 16 are
$$
 1,1,1,2,2,2,3,4,6,6,6,8,9,8,10,9,9.
$$
Write an entrance as $H/d+b$. The depth-16 entrances and their closures are

| $d$ | $b$ | Capped tree size when closed |
|---:|---:|---:|
| 1 | −1 | retained tree |
| 3 | −1 | retained tree |
| 9 | −5 | retained tree |
| 3 | −11 | 4 |
| 3 | −3 | 2 |
| 3 | 6 | 2 |
| 9 | −9 | 4 |
| 9 | −4 | 12 |
| 27 | −2 | 15 |

The first 16 levels contain 78 vertices, and the six closed trees contain 39. In each inverse test the coefficient of $H$ vanishes modulo three even after clearing the dyadic denominator of $b$, so the second edge exists exactly when $2b-1$ vanishes modulo three. For every unequal slope comparison the checker verifies $|a-1|3^{64}>|b|$. At equal slope it retains exactly the nonpositive offsets. The two inequalities $a3^{64}+b>2^{62}$, $a3^{64}\ge2^{62}$ on the 117 vertices give the required comparison at every larger exponent. No vertex can repeat in this enumeration since its forward orbit first exits above $H$.

## The sharp boundary on the third tree

Write $g=k-2$, so the exceptional entrance is $3^g-5$. At any stage of a reverse path with $j\le g$ odd inverses and $f$ doublings its value is
$$
 x=2^{j+f}3^{g-j}-r .
$$
Here $r$ starts at 5. A doubling doubles $r$, and an odd inverse takes it to $(2r+1)/3$. These signed operations are integral through the $g$-th odd inverse. Read forward, their reference map halves evens and sends odd $r$ to $(3r-1)/2$. All the references reach 5, so all are at least 5; the integers 1 through 4 reach the fixed point 1.

For every such prefix,
$$
                   5\le r\le 5\,2^{f-j/2}.
$$
In an odd inverse with parent at least 10 the ratio is at most $7/10<1/\sqrt 2$. The only smaller legal parent in this basin is 7. Every inverse $7\to5$ is immediately preceded by $10\to7$, because doubling cannot produce 7 and the root is 5. Charge both odd inverses together, with exact factor $1/2$. The pairs are disjoint. All remaining odd inverses satisfy the single-step bound, and all doublings have factor two.

In particular $f\ge j/2$, and
$$
 x\ge2^{f-j/2}\big((2\sqrt2)^j3^{g-j}-5\big)
   \ge 2^{3g/2}-5 .
$$
This holds at every vertex up to and including the $g$-th odd inverse. Equality is attained when $g$ is even: repeat the reverse signed cycle $5\to10\to7\to5$ exactly $g/2$ times. The physical leading term is multiplied by $8/9$ per complete cycle, and the intermediate sites stay below $2\cdot3^g<H$. Thus the sharp boundary belongs to the actual capped component.

The signed cycle gives an exact result for the cutoff at *every* exponent, independently of the C347 phase. At entrance $3^g-5$, cap $9\cdot3^g$, stop each reverse path immediately after its $g$-th odd inverse. A unit gateway is an endpoint of this cut coprime to three. For $h=\lfloor g/2\rfloor$, the minima are

| Exponent | $B$ | Minimum at the cut | Least unit at the cut |
|---|---:|---:|---:|
| $g\equiv0\pmod4,\ g\ge4$ | $2^{3h}$ | $B-5$ | $B-5$ |
| $g\equiv2\pmod4,\ g\ge6$ | $2^{3h}$ | $B-5$ | $2B-9$ |
| $g\equiv1\pmod4,\ g\ge5$ | $2^{3h+2}$ | $B-7$ | $2B-13$ |
| $g\equiv3\pmod4,\ g\ge3$ | $2^{3h+2}$ | $B-7$ | $B-7$ |

For even $g$, the absolute minimum is attained by the cycle word above. It is a unit exactly when $h$ is even. Otherwise, at $f=h+1$ the odd residual is at most 10. Only 9 can reach 5 with the required parity of the odd count and the required excess of even over half the odd count, as detailed below. For $f\ge h+2$ all sites are at least $4(B-5)>2B-9$. At $g=2$ the path from residual 9 already needs four odd steps. Literal inversion from 4 at cap 81 instead gives the whole cut $\{3,13,53\}$.

For odd $g=2h+1$, set $f=h+1+t$. Then $t\ge0$, $r\le5\sqrt2\,2^t$ and $x=2^tB-r$. At zero slack the largest possible odd residual is 7. It is attained by $h$ full inverse cycles followed by $5\to10\to7$. Residual 5 cannot also occur at zero slack: any return from 5 to 5 in the signed forward map uses an even number of odds. Thus this slack has only the gateway $B-7$, a unit exactly when $h$ is odd. At slack one the largest possible odd residual is 13. To attain it, use $h-1$ inverse cycles followed by $5,10,7,14,28,19,13$. At every later slack $x\ge4(B-5\sqrt2)>2B-13$. For even $h$ the second gateway $2B-13$ is a unit. The corresponding slack-one word in the even-exponent row appends the further edge $13\to9$. On all the displayed suffixes the maximum multiplier of the physical leading term is at most $16/3<9$, proving attainability at the stated cap.

For odd $g$, the minimum over *all prefixes through the cut* is smaller, exactly $3\cdot2^{3h}-5$. The largest even prefix grade $j=g-1$ attains it by $h$ cycles. At every earlier even grade the preceding lower bound is at least as large. An odd grade has $f-j/2\ge1/2$, and therefore $x\ge2^{3h+2}-5\sqrt2>3\cdot2^{3h}-5$ for $h\ge1$. A separate physical inverse-tree enumeration checked all three minima, with no signed-state pruning, through $g=40$.

At $k_0$, a source $z\le s$ reaching the exceptional entrance must cross this boundary of validity, since $2^{50949}-5>s$. On the incoming path from $z$ to that cut, even steps decrease $x+1$ and each odd step multiplies it by $3/2$. Thus its odd count $d$ satisfies
$$
                  (3/2)^d2^{33966}\ge 2^{50949}-4.
$$
The first permitted integer is **29,033** by exact power comparison. From the cut there are already $g$ odd steps to the entrance, followed by 12 on its path to $v$. Since the original arm uses $k+10=g+12$ odds to $v$, 29,033 is a lower bound on the **extra** odd departures required on this tree. The sharpness assertion concerns the cut vertex. Existence of an eligible incoming source at the odd-count bound remains open.

The physical cut has a smaller signed description. At the cut immediately after the $g$-th odd inverse write $f=g/2+t$. Its vertex is $2^{50949+t}-r$, where $r$ is odd and
$$
                  0\le t\le2889,\qquad 5\le r\le5\cdot2^t .
$$
The cap gives the first bound by $2^t(2^{50949}-5)\le H$. For any proposed pair, following the signed map forward from $r$ for $g+f$ letters must land at 5 with exactly $g$ odd steps. Conversely any such word lifts from the entrance, and testing its intermediate physical heights decides whether that gateway is present. Repeated cycles at 5 may be skipped in counting the signed letters. This parameterizes the whole cut before any search among its further positive predecessors.

In fact the absolute minimum has **only doubling predecessors**, since $3\mid 2^{50949}-5$. At $t=1$ the odd candidates for $r$ are 5, 7 and 9. Their first paths to 5 have respective (odd, even) counts $(0,0),(1,1),(4,3)$; padding by the cycle adds $(2,1)$. Only 9 fits. Its path is $9,13,19,28,14,7,10,5$. After $(g-4)/2$ complete inverse cycles, reversing this seven-step word is legal and stays below $H$. Larger $t$ gives larger vertices by the displayed bound. Hence the **least unit gateway is exactly $2^{50950}-9$**. Any source through $s$ must use a unit gateway, improving the necessary odd surplus to **29,035**. The checker physically replays both extremal words.

An explicit listing of eligible triples in the full component would itself be prohibitive. Start from the unit half-neighbor $l=2^{k-1}-1$. At every odd unit use either of the two gaps $2\le a\le7$ giving a unit inverse $(2^a l-1)/3$. The claim follows modulo 9. The new odd state grows, by a factor less than 43, and each intermediate site is at most 64 times its parent. Decorate each leaf $w$ by three further odd inverses with gaps $a,2,1$, choosing $1\le a\le54$ with $2^aw\equiv13\bmod81$, possible since 2 generates the units. The resulting $z=(2^{a+3}w-23)/27$ is $27\bmod48$: the first inverse is 4 modulo 27, the next is 5 modulo 9 and 1 modulo 8, and the last is 0 modulo 3 and 11 modulo 16. Since $w\ge l=2s+1$, all these $z>s$. Their paths stay below $2^{55}43^L l$ at branch depth $L$, and distinct gap words give distinct odd sources by forward determinism. At $k_0$, $L=3651$ fits the cap. Thus even restricting a full listing to eligible triples entails at least $2^{3651}$ outputs. A threshold-sensitive proof could avoid emitting these entries.

## Reproduction and scope

Unpack the supplement and run the following commands from the extracted directory.

```sh
python3 check_retained_detours.py
c++ -O3 -std=c++17 check_strict_half_crest_donors.cpp -lgmpxx -lgmp -o crest-checker
python3 check_strict_half_separator.py ./crest-checker
```

The C++ checker requires the GMP headers and libraries on the compiler search paths. The expected outputs are `retained_detours.json` and `strict_half_separator.json`. The retained representatives in the large example are specified by finite component minima. The orbit replay checks the seeds and their merger. The component-minimum argument transfers that evidence to the representatives. Certifying a strict half-size saving at the reference merger remains open.
