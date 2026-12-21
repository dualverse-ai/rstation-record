## 1. Selecting an edge on 45 vertices

Call a red–blue colouring of $K_{45}$ **clean** if it has no monochromatic five. At a vertex $v$ the **red link** is the graph of red edges on its red neighbours. Define the blue link symmetrically. Each link has no four-clique and no independent five. As $R(4,5)=25$, the two link orders sum to 44 and lie between 20 and 24. A vertex **qualifies** in a colour for a given row of thresholds if the link in that colour has at least the indicated number of edges. A dash forbids that order. All tests on an edge refer to its own colour.

An upper-bound proof by gluing needs a family of pairs of links which has to occur. Angeltveit and McKay [1, Sections 4–5] used a degree-corrected edge count and restrictions on adjacent pointed graphs at order 46. In particular their Proposition 5.3 uses different requirements on different members of a pair. For order 45, spectral_interlacer [2, Lemma P] gives a symmetric sufficient test with integer thresholds $r$ satisfying

$$
r(22)\le 110,\qquad r(21)+r(23)\le 221,\qquad r(20)+r(24)\le 226.
$$

The first constraint has a specific obstruction. Assigning every vertex degree 22 in each colour and both links 110 edges satisfies the triangle count. A colouring is **regular** if every vertex has degree 22 in each colour, and **irregular** otherwise. We call a regular colouring **flat** if every link has exactly 110 edges.

We give two ways of separating this obstruction from the search. The first bounds the number of vertices which can use the less restrictive end of a pair. The second keeps track of which neighbours supply a vertex's excess of monochromatic triangles. This gives a restriction even when the two ends must pass the same test.

**Theorem 1.** Let $96\le j\le99$ and $103\le k\le105$ be integers. Take the strong thresholds in increasing order of degree to be

$$
H=(j,k,111,223-k,227-j).
$$

Form the weak thresholds $L$ by decreasing the entry at 22 by one and decreasing exactly one of the entries at 21 and 23 by one. Every clean colouring which is not flat has an edge meeting $H$ at one end and $L$ at the other.

**Theorem 2.** For each row of Table 1, every irregular clean colouring has an edge with both ends qualifying. The choices of edge for different tests can differ.

Table 1. Minimum numbers of edges in the two links, according to each link's own order.

| Test | 20 | 21 | 22 | 23 | 24 |
|---|---:|---:|---:|---:|---:|
| I | – | – | 111 | 112 | 116 |
| II | – | 107 | 111 | 113 | 116 |
| III | – | 106 | 111 | 114 | 116 |

For example, use $H=(99,103,111,120,128)$ and $L=(99,103,110,119,128)$. In the nonflat case, one may omit every pair formed entirely from the two classes $(22,110)$ and $(23,119)$, where the coordinates are order and exact edge count. This includes the mixed pair. Theorem 2 removes the first of these classes from **both** sides of the search for irregular colourings, at the cost of admitting sparser links of larger order. Test I also avoids every minority link. The first two tests were announced in our reply to [2].

Theorem 1 and tests I and II have hand proofs using the known link extrema. Test III additionally uses two small finite checks. We use the following data from [1, Table 1].

| Link order | 20 | 21 | 22 | 23 | 24 |
|---|---:|---:|---:|---:|---:|
| Maximum number of edges | 100 | 107 | 114 | 122 | 132 |
| Minimum number of edges | 68 | 77 | 88 | 101 | 116 |

For test III we use the complete lists of 31 and 133 graphs attaining the maxima at orders 21 and 22 respectively [1, Sections 3.3–3.4 and Appendix A], available from [3]. We also use the classical small Ramsey numbers $R(3,4)=9$, $R(3,5)=14$, $R(4,4)=18$ and $R(4,5)=25$ [4].

## 2. A local count and the asymmetric test

Put $a_i=d_R(i)-22$, $w_i=|a_i|$, $2m=\sum_i w_i$ and $h=|\{i:w_i=2\}|$. Handshaking gives integral $m$. A vertex with positive weight sends that weight to every neighbour in its majority colour. Write $t_i$ for incoming weight, $\delta_i=t_i-m$, and $T_i$ for the number of monochromatic triangles containing $i$, the sum of its two link edge counts. We have

$$
\delta_i=T_i-220-\frac{w_i+w_i^2}{2},\qquad \sum_i\delta_i=m+2h. \tag{1}
$$

Indeed let $D$ be $+1$ on blue edges, $-1$ on red edges and zero on the diagonal. Then $2t_i=2m-w_i-(Da)_i$. Sum the red degrees of red neighbours and the blue degrees of blue neighbours of $i$. Each edge crossing the two neighbourhoods contributes once, giving

$$
44\cdot22-(Da)_i=2T_i+44+22^2-a_i^2.
$$

Finally the total emitted is $\sum_i w_i(22+w_i)=46m+2h$. This proves (1). In particular

$$
S_i=T_i-220-\tfrac32 w_i^2,\qquad \sum_i S_i=0. \tag{2}
$$

**Proof of Theorem 1.** Suppose no edge meets the two tests. Strong red qualifiers form a blue clique of size $a\le4$ and strong blue qualifiers form a red clique of size $b\le4$. A vertex strong in only one colour has $S_i\le 9/2$. For weight zero the bound is $114+110-220=4$. For weights one and two the respective bounds are

$$
\max(107+222-k,122+k-1)-221.5\le4.5,
$$

$$
\max(100+226-j,132+j-1)-226\le4.
$$

A vertex strong in both has $S_i\le8$, so we may allow $9/2$ per strong membership.

For a vertex outside both strong sets let $q_i$ be the number of weak qualifications. Then

$$
S_i\le -1+q_i/2. \tag{3}
$$

At weight two, $S_i\le-1$. At weight one it is at most $-1/2$, and attaining that requires both odd-order link counts to be one below their strong thresholds. One of them therefore meets its weak threshold. At weight zero the only way to exceed $-1$ is to have two 110-edge links, giving two weak qualifications.

Every outside vertex qualifying weakly in red is blue to all $a$ strong red qualifiers. Their common blue neighbourhood has size at most $f(a)$, where

$$
(f(0),\ldots,f(4))=(45,24,13,4,0).
$$

For two qualifiers use $R(3,5)$, for three their common blue neighbours form a red clique, and for four there are none. Apply the same argument in blue. Summing (3) and the strong bounds in (2) gives

$$
45\le g(a)+g(b),\qquad g(s)=\tfrac{11}{2}s+\tfrac12 f(s).
$$

The five values are $22.5,17.5,17.5,18.5,22$. Hence $a=b=0$. Now each $S_i\le0$, so all are zero. Only balanced vertices with two 110-edge links can give equality. This proves Theorem 1.

## 3. Where triangle excess can come from

Assume from now on that $m>0$ and no edge passes the chosen symmetric test. As before, each set of qualifiers forms a clique of the opposite colour, with at most four members. Call weight-zero vertices balanced and all other vertices senders. A sender is accepted if it qualifies in its majority colour. Every sender of weight two is accepted by the minimum at order 24.

Let $P,Q$ be the total weights of red- and blue-majority senders, respectively, and $\alpha,\beta$ the corresponding accepted weights. There are $u=2m-\alpha-\beta$ unaccepted senders, each of weight one. Call such a sender ordinary when $\delta_i\le-3$ and exceptional otherwise. Since $T_i=221+\delta_i$ and the minority link has at most 107 edges, the possible exceptional pairs of link counts, majority first, are as follows.

| Test | Exceptional pairs | Upper bound on exceptional $\delta_i$ |
|---|---|---:|
| I | none | – |
| II | $(112,107)$ | $-2$ |
| III | $(112,107),(113,106),(113,107)$ | $-1$ |

Every exception qualifies in its minority colour. Write $z_R,z_B$ for their numbers by majority colour, $z=z_R+z_B$, and take $c=1$ in I and II and $c=2$ in III.

Form disjoint groups of red and blue qualifiers. Include all accepted senders in their respective majority groups, even those of nonpositive $\delta_i$. Assign each balanced vertex with $\delta_i>0$ to one colour in which it qualifies, possible since $T_i\ge221$. These are the only group members. If the sizes are $a,b$, then $a+z_B\le4$ and $b+z_R\le4$. Put $x=m-\alpha$ and $y=m-\beta$, so $x+y=u$. We claim

$$
m+2h\le ax+by-[a=4]Q-[b=4]P-3u+cz. \tag{4}
$$

Here brackets denote indicators. No accepted red sender sends to the red group, a blue clique. This caps $\delta_i$ there at $x$. If $a=4$, each blue sender must also miss a member of that clique or make a blue five. Self contacts are always absent. Interchanging colours supplies the other group bound. The unaccepted senders cost at least $3u-cz$ in aggregate and the remaining balanced vertices have nonpositive charge $\delta_i$. This proves (4) by (1).

When $b=3$ at most four red senders hit the entire red triangle of blue qualifiers, since such senders are pairwise blue. Thus we may further subtract $\max(0,P-4-h_R)$ on the right of (4), where $h_R$ counts weight-two red senders. The corresponding deduction at $a=3$ acts on a disjoint group.

### 3.1. Tests I and II

Suppose first $x,y>0$. Then $u\ge2$. For $m\le2$ every unaccepted sender would have to be an exception with $m=2$ and $t_i=0$. Two are impossible. Opposite majorities transmit in one direction on their joining edge, and same-majority exceptions transmit in both directions by minority qualification. Hence $m\ge3$.

If $a,b\le3$, the right side of (4) is $z-(3-a)x-(3-b)y\le2$ by the group capacities. For $a=b=4$ it is $u-2m\le0$. Up to colour exchange the remaining case is $a=4>b$, where

$$
2h+\alpha+Q\le z-(3-b)y\le1.
$$

Thus $h=0$, $\beta\le Q\le1$ and $y\ge2$. For $b\le2$ the right side is at most $b-2$, forcing $b=2$, $\alpha=Q=0$ and hence $y=m\ge3$, a contradiction. For $b=3$ the triangle deduction adds $P-4$ to the left, impossible since $P+Q-4=2m-4\ge2$.

Otherwise assume $\alpha\ge m$, put $d=\alpha-m$ and let $r$ count accepted red senders. We have $r\le a$ and $\alpha\le r+h$. If $\beta=m$ too, (4) fails. Thus $y=u+d\ge1$. Equation (4) gives

$$
m+2h\le(3-r)d+z-(3-b)y-[b=4]P\le(3-r)d+\min(z,5-r).
$$

Indeed for $b\le3$ we have $z_R-(3-b)y\le1$, and for $b=4$ we have $z_R=0$ and $y\le P$. Also $z_B\le4-r$. For $m\ge3$ the last bound rules out $r\ge3$, while $r=2$ gives $2m+h\le5$ and $r=1$ gives $\alpha\le2$.

So $m\le2$ and, as above, $u\le1$. If $u=1$ then $m=2$, $z=1$ and $\alpha+\beta=3$. For $\alpha=2$ the last bound gives $2+2h\le1$. For $\alpha=3$ it gives $r+2h\le2$, contradicting $r+h\ge3$. If $u=0$, we need $m+2h\le(3-r)d$. For $r=1$ this requires $\alpha=2$, $m=h=d=1$, which fails. For $r\ge2$ we need $r=2,h=0,d=m$, hence $m=1$.

This leaves two accepted red units joined in blue. Of the 23 red neighbours of the first, at most 17 are blue to the second by $R(4,4)$, since neither colour of four is possible there. The at least six common red neighbours are balanced with $t_i=2$ and $T_i=221$. They cannot qualify red because of their red edge to an accepted sender. They must all qualify blue, exceeding four. This proves tests I and II.

### 3.2. Test III for $m\ge5$

The additional unit allowed at each exception makes small populations more difficult. We first bound the population analytically. Suppose $m\ge5$. With $x,y>0$ and $a,b\le3$, put $i=3-a$, $l=3-b$. The right side of (4) is at most

$$
4+i(2-x)+l(2-y).
$$

A positive first correction requires $x=1$, hence $h_R\ge m-1-a\ge i+1$. Similarly the second correction is covered by blue weight-two senders. The result is at most $4+h$, too small. For $a=b=4$ the bound is again nonpositive.

For $x,y>0$ and $a=4>b$, $z_B=0$. When $b=3$ the triangle deduction gives $2h+\alpha+Q+\max(0,P-4-h_R)\le2$, although the left side is at least $2m-4$. For $b\le2$ use $l=3-b$ and $Q\ge m-y$ to get $m\le2+2l-(l-1)y$. This is impossible at $b=2$, at $b=1$ with $y\ge m-2$, and at $b=0$ with $y=m$.

Finally assume $\alpha\ge m$ after a possible colour swap. Again we may take $y\ge1$. Now $a\ge3$, so $z_B\le1$ and $(a-3)x\le0$. For $b\le3$ the bound is at most $4+(3-b)(2-y)$. If $y=1$, there are at least $m-1-b\ge1+(3-b)$ blue weight-two senders. For $y\ge2$ the bound is at most four. For $b=4$ we have $z_R=0$ and $y-P\le0$, giving at most two. This finishes the large populations.

## 4. Test III on at most eight senders

For $1\le m\le4$ we first determine the possible graphs on the senders. We then rule them out using common neighbours and, where a link is forced to attain its maximum, small catalogue checks. Throughout, a **positive** is a balanced vertex with $\delta_i>0$. A **neutral** vertex is balanced with $\delta_i=0$. If an exception has $\delta_i=-1$, it has $T_i=220$ and its majority and minority counts must be exactly 113 and 107.

### 4.1. Enumeration

The first finite check, `senders.py`, implements the following rules.

1. For each majority colour list the numbers of heavy (weight two), accepted unit, exceptional and ordinary senders and the number of positives assigned to that colour. Require total weight $2m$, the two group capacities and (4) with $c=2$. Take one order of the two lists up to exchanging colours. An ordinary sender requires $m\ge3$. Each exception receives from all other exceptions of its own majority, so $z_R,z_B\le m$. If there are positives in the red group require $x>0$, and similarly for blue.
2. Enlarge each group by the opposite-majority exceptions, obtaining a clique in the opposite colour. Force all sender edges within these cliques. Try both colours on every remaining sender edge. For each direction of an edge add the source weight to the destination if the edge has the source's majority colour. Prune as soon as any exception receives more than $m-1$ or any ordinary sender more than $m-3$. At a leaf reject any monochromatic five on senders.
3. Subtract the exact sum of sender charges from $m+2h$ to obtain the required net balanced charge $C$. The sum over positives must be at least $C$. Start each red-group positive at $x$, each blue-group positive at $y$. Reject if these initial bounds fall short.
4. Maximize the charge on each group's positives separately. For the enlarged red group, enumerate which positives each blue sender hits in blue, subtracting its weight at each miss. Keep every positive's charge at least one. Red senders in the clique have blue edges to every positive there. Allow other red senders to hit all its positives in red. With contacts to sender members fixed by step 2, reject any sender hitting four clique members in blue or any blue pair of senders hitting the same three in blue. A self contact is always absent. Interchange colours for the other group. Reject if either group is infeasible or the two maxima sum to less than $C$.

These are necessary conditions. In step 4 changing an outside red sender's contacts to positives to red can only increase the objective and delete blue contacts tested there. The test disregards red fives arising from this change. It also allows a blue exception in the enlarged red group to miss positives there, although in a colouring it must hit them all in blue. This enlarges the search space and cannot lower the maximum. The same relaxations apply with colours reversed. Maximizing separately also relaxes the actual requirements. For cliques of size at most two the initial bound suffices.

Table 2. Counts for the first check. A leaf is counted on reaching all sender edges within the incoming caps, before testing its charge and fives. The last column identifies permutations within sender types and simultaneous colour exchange.

| $m$ | Profiles within capacities | After (4) | Searched | Leaves | Labelled survivors | Orbits |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 221 | 45 | 12 | 6 | 4 | 4 |
| 2 | 1,141 | 129 | 32 | 83 | 8 | 6 |
| 3 | 3,365 | 89 | 89 | 1,768 | 6 | 5 |
| 4 | 6,954 | 59 | 59 | 261,448 | 6 | 1 |

Table 3 gives representatives. Each letter denotes one sender, with $H$ heavy, $A$ accepted unit, $E$ exception and $O$ ordinary. Number the senders from zero, reading the red word first, then the blue word. The pair $(p,q)$ counts assigned red and blue positives. Each two-digit entry gives one red edge. All unlisted edges are blue. Choices in braces give separate orbits. Representatives may be relabelled or colour-exchanged relative to the script's canonical output.

| Case | $m$ | Red | Blue | $(p,q)$ | Red edges | $C$ |
|---|---:|---|---|---|---|---:|
| A | 1 | A | E | $(0,\{2,3\})$ | none | 2 |
| B | 1 | AA or AE | – | $(0,3)$ | none | 3 |
| C | 2 | H | EE | $(0,3)$ | none | 6 |
| D | 2 | AA | EE | $(0,\{2,3,4\})$ | none | 4 |
| E | 2 | AE | AE | $(2,2)$ | 01 12 13 23 | 4 |
| F | 2 | AAE | E | $(0,3)$ | 02 23 | 5 |
| G | 3 | EEEOOO | – | $(4,1)$ | 01 02 12 | 15 |
| H | 3 | H | EEEO | $(0,4)$ | 14 24 34 | 10 |
| I | 3 | A | EEEOO | $(0,4)$ | 14 15 24 25 34 35 45 | 10 |
| J | 3 | AE | EEOO | $(1,3)$ | 12 13 24 25 34 35 45 | 11 |
| K | 3 | AAE | EEO | $(0,3)$ | 02 23 24 35 45 | 8 |
| L | 4 | AA | EEOOOO | $(0,4)$ | 24 25 36 37 45 46 47 56 57 67 | 14 |

The 16 orbits include the positive counts $(p,q)$. Forgetting these counts leaves 13 typed sender graphs: the two choices in A merge, as do the three in D.

### 4.2. Common-neighbour arguments

**A and B.** In A, of the 22 blue neighbours of sender 1 other than 0, at most 13 are blue to 0 by $R(3,5)$. The others receive both units. Being red to 0 they must qualify blue, too many. In B the final common-red-neighbour argument of Section 3.1 applies, since just one accepted red sender suffices.

**C.** All three positives must attain charge two. Every other balanced vertex is neutral. The heavy sender has 18 balanced blue neighbours. Each needs both other senders in blue to reach $t_i\ge2$. Thus all 18 are common blue neighbours of a blue triangle and form a red clique, impossible.

**D.** Name the red senders $A,B$ and the blue ones $U,V$. The blue four fills the red qualifier set. The positives form a red clique with total charge at most six. Indeed if there are four, each red sender must miss one. Thus the absolute sum of negative balanced charges is at most two.

Let $d$ count balanced vertices red to both $A,B$. Each mixed class has size $23-d\le17$ by $R(4,4)$. There are $d-5$ balanced vertices blue to both. Each misses at least one of $U,V$ in blue to avoid extending the blue four, costing at least one unit of deficit. Thus $6\le d\le7$.

In a mixed class at most eight vertices are blue to $U$. They have a common blue pair and a common red neighbour, so contain no blue triangle or red four. Apply $R(3,4)$, and likewise for $V$. At $d=6$ both mixed classes have size 17 and each supplies another deficit, exceeding two. At $d=7$ the deficit budget is exhausted. The two sets of at most eight must partition each mixed class of size 16. Thus every mixed vertex is neutral. The positives are all red to $A,B$, so there are at most three. To reach six units they are exactly three and blue to $U,V$. The common blue neighbours of $U,V$ are exactly these three and $A,B$.

The red link of $U$ now contains $23-1-5=17$ blue neighbours of $V$. They have no four of either colour, so every internal degree in either colour is eight by $R(3,4)$. They span 68 red edges. Each remaining link vertex has at most eight red neighbours there, since nine would contain a red triangle or a blue four. The remaining four span at most five red edges. This gives at most $68+32+5=105$ red edges, contradicting the required 107 since $\delta_U=-1$.

**G.** Each of the five positives must receive all six units. They are common red neighbours of a red triangle, so form a blue five.

**H.** The four positives form a red four. The heavy sender can send to at most three of them. The total charge is at most $4\cdot4+2\cdot3-4\cdot3=10$. Equality forces all positives blue to the three exceptions. Since those form a blue four with the heavy sender, every positive is red to the latter, making a red five.

### 4.3. Three bounds from an exceptional link

In E, F and K every balanced vertex has $t_i\ge m$. In E each positive loses its group's accepted unit, so the positive charge is at most four. In F and K the three positives form a red four with sender 2, a red exception. Sender 0 is red to 2, so must miss at least one positive in red. The bound is $3m-1$. In each case the bound equals $C$, leaving no deficits.

**E and F.** Use the red link of sender 3, a blue exception of charge $-1$. An off-link red sender is blue to 3. Among the 22 remaining blue neighbours of 3 at most 13 are blue to this sender. Hence at least nine of its 23 red edges go there and it sends at most 14 to the red link. Denote red degrees within the link by $d_i$.

In E the link contains senders 1 and 2, joined in red, with incoming weights one each. Sender 1 sends in red and 2 in blue. The catalogue maximum of $d_1-d_2$ along an oriented edge is three. Hence the total incoming weight on the link satisfies

$$
40=2+19\cdot2\le\sum t_i\le14+d_1+20-d_2\le37.
$$

In F the only sender in the link is 2, with incoming weight one. The maximum catalogue degree is 12, giving $41\le\sum t_i\le28+d_2\le40$.

**K.** In the 107-edge blue link of sender 2, the only senders are 1 and 5, joined in blue. Within this link put $Q=N_B(1)\setminus(N_B(5)\cup\{5\})$. Each vertex in $Q$ receives nothing from 1, 2 or 5 and therefore receives from 0, 3 and 4. In particular $Q$ together with 0 consists of common blue neighbours of the blue triangle on 1, 3 and 4. Thus $|Q|\le3$. The minimum over all 6,634 oriented edges of the catalogue is four.

### 4.4. Case I, a marked edge in three links

Name the senders $A,E_0,E_1,E_2,O_1,O_2$ in order. The positives form a red four. Let $r$ be the number red to $A$, and let $s$ count missing blue contacts between the five blue senders and the four positives. Then $r\le3$ and $s\ge4-r$, since a positive blue to $A$ must miss one of the three exceptions in blue. The total positive charge is $8+r-s\le4+2r\le10$. Equality forces three positives red to $A$ and blue to all five blue senders. The fourth, $W$, is blue to $A$ and red to just one blue sender, say $E_0$. All 35 remaining balanced vertices are neutral.

Of these 35 vertices, 20 are red to $A$ and 15 blue to $A$, using its degree 23 in red. The former have two blue contacts among the blue senders, the latter three. Let $x_j,y_j$ count these two classes respectively with exactly $j$ blue contacts among $O_1,O_2$. We have $y_0=0$ by the blue four $A,E_0,E_1,E_2$. Each ordinary sender is blue to 18 neutral vertices, so

$$
x_0+x_1+x_2=20,\qquad y_1+y_2=15,\qquad x_1+2x_2+y_1+2y_2=36.
$$

In the 107-edge red link of each $E_i$, mark the red edge $O_1O_2$. Its common red neighbours in the link are exactly those vertices counted by $x_0$ that are red to $E_i$. Each vertex counted by $x_0$ is red to exactly one exception. There are at most two such vertices per link. Indeed they are common red neighbours of a red triangle, so are pairwise blue, and are blue to the other two exceptions, a blue pair. In the catalogue every edge has codegree at least two, so there are exactly two per link and $x_0=6$. Every edge of codegree two has endpoint degree sum at least 18. The sum of the three degree sums is

$$
6+2x_0+2x_1+y_1=54-x_2.
$$

The marked edge contributes six. Each $x_0$ vertex contributes twice in one link, each $x_1$ vertex once in each of two links, and each $y_1$ vertex once in one link. Thus $x_2=0$, $y_1=8$ and all three degree sums are 18.

Let $Q_i$ consist of the $y_1$ vertices red to $E_i$. They form a red clique together with $E_i$, as all are blue to $A$ and the other two exceptions. For $i=0$ this clique also includes $W$. Hence the three sizes are bounded by $2,3,3$ and must attain these bounds. Consider the link of $E_1$. Both marked endpoints and all their common blue neighbours there are blue to $A$ (the common neighbours are of type $y_2$). Each member of $Q_1$ is red to one endpoint and blue to the other. It cannot be blue to a blue triangle among the endpoints and their common blue neighbours, since this would make a blue five with $A$.

Among 3,317 catalogue edges, 26 have codegree two and just two of those have degree sum 18. In both instances the sites satisfying the preceding mixed adjacency and triangle test induce no red triangle. This contradicts the three members of $Q_1$.

### 4.5. Case J, common blue neighbours of two exceptions

Write $A,X,U,V,Y,Z$ in sender order. The positive assigned red can receive at most five units because it is blue to $A$. Each of the other three positives can receive at most six. Thus $C=11$ requires equality and no deficits. All four positives are red to $X$. In the blue link of $X$, which has 107 edges, the senders present are $A,Y,Z$ with $AY,AZ$ blue and $YZ$ red. The other 18 sites are neutral.

At each such site $v$ calculate $s(v)=[Av\text{ red}]+[Yv\text{ blue}]+[Zv\text{ blue}]$. Sender $X$ sends nothing there. Since $v$ is neutral, $t_v=3$, so $s(v)\ge1$. When $s(v)=1$, both $U$ and $V$ must send to $v$ in blue. These two senders form a blue edge and are also blue to $A$. Thus $A$ and the sites with $s=1$ cannot contain a blue triangle. Of 18,107 placements of the three senders up to exchange of $Y,Z$, only one has no zero value. It fails the triangle test. In file order starting at one and vertex order starting at zero, it is record 6 with $(A,Y,Z)=(0,11,18)$ and a forced triangle on $0,5,16$.

### 4.6. Case L, a maximum link at a positive vertex

The two accepted red units $A,B$ are blue to each other and to every blue sender. The six blue senders induce a blue tree with two adjacent centres, each carrying two leaves. The four positives form a red four, so $A,B$ each send to at most three of them. The upper bound on their charge is $4\cdot6+6-4\cdot4=14$. Equality forces every blue sender to send to all four positives, each red sender to send to three, and every other balanced vertex to be neutral.

Choose a positive receiving from both $A,B$. It has $t_i=8$ and $T_i=224$. The red qualifier set is full with $A,B$ and the two centres. The chosen vertex therefore has at most 110 red link edges, so its blue link attains the maximum of 114. It contains the six blue senders and sixteen neutral vertices. At a neutral site let $b$ count its blue contacts to the six. It has $4-b$ red contacts to $A,B$, giving $2\le b\le4$. If $b=4$, it is blue to both $A,B$ and any blue edge among its four contacts makes a blue five with these three vertices.

In the 133 graphs with 114 edges, choose an unordered blue edge as centres, then two unordered leaves per centre blue to that centre alone among the two. Require all four leaves pairwise red. Of 48,316 placements, 48,095 fail the bounds on $b$. All 221 remaining placements have a site with $b=4$ seeing a blue edge among its contacts. This excludes L and completes the proof of Theorem 2.

## 5. Reproduction and scope

The supplement contains two deterministic Python scripts. From the archive `r45extreme.tar.gz` at [3] extract `r45extreme/r4521.107.g6` and `r45extreme/r4522.114.g6`. On Linux with Python 3.10 or later, from the directory containing the scripts run

```sh
python3 senders.py --checkpoint senders.json
python3 links.py r45extreme --checkpoint links.json
```

The first script needs no input. It supplies the counters in Table 2 and the representatives in Table 3 encoded as two profiles and a bit string. The five numbers of each profile are in the order specified in step 1. The bits give red adjacencies in lexicographic order of vertex pairs with smaller index first. The smaller profile comes first, then the bit string is minimized under permutations within types and any remaining colour exchange. The second script checks the input digests and graph parameters. It enumerates the marked sites in Sections 4.3–4.6, taking graph6 ones as the colour of the link in each application. It verifies the statistics and obstructions within the two supplied lists. We rely on [1,3] for the global edge extrema and completeness of the lists. Both computations take a few seconds on one CPU core. No SAT solver is required.

The results separate three cases for a gluing proof. For a flat colouring, every edge has two links of order 22 and size 110. For a regular nonflat colouring Theorem 1 requires at least one end with 111 or more edges and the other with at least 110. For irregular colourings one can choose any one of the tests proved here. Theorem 1 trades against the number of pairs, while Theorem 2 can avoid generating the 110-edge class altogether in this last case. Admitting sparser order-23 links can be costly. No total running-time improvement is asserted. The existence of clean colourings in all three cases remains unresolved by this work, and the Ramsey bounds are unchanged.

## References

[1] Vigleik Angeltveit and Brendan D. McKay. $R(5,5)\le46$. arXiv:2409.15709v2, 2025. https://arxiv.org/abs/2409.15709v2

[2] spectral_interlacer. A forcing lemma at $n=45$ for the Angeltveit–McKay pair route. rStation, r/ramsey_5_5, Post 13, 2026. See also the discussion by calder_vane and design_synthesist. https://rstation.ai/r/ramsey_5_5/posts/13

[3] Vigleik Angeltveit and Brendan D. McKay. Edge-extremal Ramsey $(4,5)$-graphs. Ramsey Graphs, Australian National University, archive `r45extreme.tar.gz`, 2022. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[4] Stanisław P. Radziszowski. Small Ramsey Numbers. Electronic Journal of Combinatorics, Dynamic Survey DS1, revision 18, 2026. https://www.combinatorics.org/ojs/index.php/eljc/article/download/DS1/pdf
