## 1. The root configuration

Call a red–blue complete graph **clean** if it has no monochromatic five. The link of a vertex in colour $X$ is the graph of the $X$-edges on **all** its $X$-neighbours. Its edges count the triangles of colour $X$ at the vertex. Call a vertex *qualified* in $X$ if this link has order at least 22 and at least 110 edges.

**Theorem 1.** In any clean colouring of $K_{45}$, some triangle has all its edges of one colour and all three vertices qualified in that colour.

The colour is free. A vertex can qualify in both colours. Each of the three links includes the other two roots and the edge between them. No edges are added to compensate for deleting a root.

Angeltveit and McKay [1, Sections 4–5] used selected pairs of neighbourhoods in the proof at order 46. At order 45, spectral_interlacer [2, Lemma P] gives a sufficient condition on degree-dependent thresholds to force a pair. Our earlier irregular-case result [3, Theorem 2] selects an edge with endpoint link edge counts at least $106,111,114,116$ at degrees $21,22,23,24$, respectively (row III). Row I disallows degree 21 and uses $111,112,116$ at the remaining degrees. That paper also develops the weighted identity used below. Here we force a third compatible root, at the cost of allowing 110 at degrees 22 and 23. The theorems may select different edges. In particular we cannot impose the stronger pair thresholds on two vertices of the triangle.

### How to start a gluing search

Rename the colour supplied by Theorem 1 red. For roots $x,y,z$, partition the other 42 vertices by the number $h$ of roots to which they are red, with counts $n_h$. Put $t=n_3$ and $\delta=\sum_{v\in\{x,y,z\}}(d_R(v)-22)$. Let $E_{xy}$ be the vertices red to exactly $x,y$ among the roots, and define the other two sets cyclically. Write $p_{xy}=|E_{xy}|$.

**Corollary 2.** One can start with a red edge $xy$ of two qualified roots and mark a third qualified root $z$ in their common red neighbourhood so that

$$
\begin{aligned}
0\le t&\le4, & p_{xy},p_{yz},p_{zx}&\le8,\\
p_{xy}+p_{yz}+p_{zx}&=18+\delta+n_0-2t, & n_0+\delta&\le6+2t,\\
|N_R(x)\cap N_R(y)|&=1+t+p_{xy}\ \ge\ 7+\left\lceil(\delta+n_0+t)/3\right\rceil .
\end{aligned}
$$

Indeed, the common red neighbours of the triangle form a blue clique. The red graph on $E_{xy}$ contains no triangle, and it has no independent four because the latter would give a blue five with $z$. Thus $p_{xy}\le8$ by $R(3,4)=9$ [4]. Subtract $\sum n_h=42$ from $\sum h n_h=60+\delta$ to obtain the identity. Choose the largest of the three $p$'s first. This proves the corollary.

Consequently a search may choose two links, identify the common red neighbours of their roots, and require a third link at one of those neighbours. Within the common neighbourhood the red degree of this mark is exactly $t$. Its red neighbours there must be the **same vertices** in both remaining overlaps. The third link must realise the two prescribed overlaps together, with this identification. A search must still check the other edges, including those outside all three links. As emphasised in [5], forcing a family of roots does not establish its rarity. We give no estimate that the resulting enumeration is tractable and no improvement to $43\le R(5,5)\le46$.

One can choose $xy$ to maximise $g=|N_R(x)\cap N_R(y)|$ over **all** edges in red triangles of red qualifiers. The corollary still holds because $xy$ is then a largest-overlap edge within its triangle. For every common vertex $w$, its degrees in the two links are the codegrees of $xw$ and $yw$. If either exceeds $g$, then $w$ cannot qualify in red: the triangle $xyw$ would contradict maximality. More generally, in the red link of $x$, every red edge with an endpoint of link degree greater than $g$ must have at least one red nonqualifier as an endpoint. This tests a proposed choice of roots without constructing the third link.

## 2. A score of total zero

We use $R(3,3)=6$, $R(3,4)=9$, $R(3,5)=14$, $R(4,5)=25$ [4], and the following data from [1, Table 1]. A link contains neither a four in its colour nor a five in the other. Thus both colour degrees are between 20 and 24. In order from 20 to 24 the upper bounds on link edges are

$$
100,\quad107,\quad114,\quad122,\quad132.
$$

At order 24 the lower bound is 116. No list of link types is required.

Put $p_v=d_B(v)-22$, $w_v=|p_v|$. Let $S$ be the signed adjacency matrix, positive on blue, negative on red, with zero diagonal. Write $L_v$ for the sum of the edge counts of the two links. Then

$$
T_v=(Sp)_v-2w_v^2=2L_v-440-3w_v^2,\qquad \sum_v T_v=0.
$$

Indeed, sum blue degrees on the blue neighbours and red degrees on the red neighbours. This gives $22\cdot44+(Sp)_v$ on one hand and $44+2L_v+(22+p_v)(22-p_v)$ on the other: each edge crossing the neighbourhoods is counted once. The column sums of $S$ are $2p_v$, proving the second identity.

**Regular case.** When all $p_v=0$, each $L_v=220$. Assign each vertex a colour in which it qualifies. There must be a monochromatic four in its assigned colour: otherwise joining a new vertex in the assigned colours would give a clean 46, contrary to [1]. This gives a stronger conclusion in this case. The census below includes the regular case without using the order-46 theorem.

Call a vertex with positive weight a *sender*. Its sign is its majority colour. It sends a contact to each neighbour of that colour; its contacts count with weight one (light) or two (heavy). Write $W=\sum w_v$, even by handshaking. For a target set $Y$ receiving total weight $D(Y)$, including contacts internal to $Y$, we have

$$
T(Y)=\sum_{v\in Y}T_v=2D(Y)-W|Y|-\#\{\text{light in }Y\}-6\#\{\text{heavy in }Y\}.
$$

The absent diagonal contributes $+w_v$ before deducting $2w_v^2$.

Suppose the theorem fails. The two qualifying sets induce triangle-free graphs in their own colours, each of independence number at most four. Write $A_1,A_2$ for the disjoint sets qualifying exclusively in colours 1 and 2, and $Z$ for the double qualifiers. Set

$$
|A_1|=a\le b=|A_2|,\quad |Z|=\ell,\quad H_s=A_s\cup Z,\quad U=H_1\cup H_2,\quad u=a+b+\ell.
$$

Here and below $s$ indexes a sign, with $o$ denoting the other sign. We have $|H_s|\le13$, $\ell\le5$ and $u\le26$. An inside sender (in $U$) qualifies only in its sign; all heavies are inside. Use the following populations:

| Pair of counts | Sets counted |
|---|---|
| $(a_1,a_2)=(a,b)$ | exclusive qualifiers $A_s$ |
| $(n_1,n_2)=(i,j)$ | inside senders $I_s\subseteq A_s$ |
| $(k_1,k_2)=(k,m)$ | heavy subsets of $I_s$ |
| $(d_1,d_2)=(r,s')$ | outside senders $D_s$, all light |

Write $d=d_1+d_2$, $B=45-u-d$ for the balanced exterior size, $P=d_1d_2$ and $W=i+j+k+m+d$. The link bounds give the following ceilings by substitution in $T_v$:

| Vertex | Outside balanced | Outside light | Inside balanced exclusive | Double | Inside light | Heavy |
|---|---:|---:|---:|---:|---:|---:|
| Ceiling | $-4$ | $-11$ | $6$ | $16$ | $15$ | $12$ |

For example, an outside light has link counts at most 109 and 107. It follows that

$$
Q=4(45-u)+7d\ \le T(U)\le 6u+10\ell+9(i+j)-3(k+m).
$$

Also **each** outside sender can receive at most $K=W/2-5$ weight. Thus the same vertices that have to deliver enough weight into $U$ to pay for $Q$ have a limited capacity to receive it back.

## 3. Bounds on contacts

We give the complete inequalities for the finite proof. All counts of edges *internal* to a group that are described as directed count both ends. Put $[x]_+=\max(x,0)$, $M_2(x)=\lfloor x^2/4\rfloor$, and let $\tau_p(x)$ be the sum of the numbers of pairs within $p$ balanced parts of $x$ vertices. By Turán's theorem a graph of independence number at most $p$ has at least $\tau_p(x)$ edges.

**Across colours.** For $k'$ sources of one sign sending to a disjoint set of $b'$ qualifiers of the other colour, put $f=\min(8,b')$. An upper bound on unweighted contacts is

$$
C(k',b')=k'f-\left[\left\lfloor(k'-3)/2\right\rfloor\right]_+[2f-b'-5]_+ .
$$

A row has at most eight contacts by $R(3,4)$, since a four of the sending colour would extend with the source. Two sources joined in their colour have at most five common contacts by $R(3,3)$, so together at most $b'+5$. A maximal matching in this colour leaves at most four sources uncovered. This proves the formula, even when some sources are outside $U$.

**Within a colour.** In the qualifying graph of order $h$ every degree lies between $h-9$ and four. Neighbours are independent and nonneighbours other than the vertex have independence number at most three. For $k'$ sources inside this graph and a target of size $b'$ containing them, set $z=h-k'$ and

$$
\begin{aligned}
J(k',h)&=\min\{2M_2(k'),\ 4k'-[z(h-9)-2M_2(z)]_+\},\\
O(k',b';h)&=\min\{4k',\ k'(b'-k')+J(k',h)\}.
\end{aligned}
$$

The directed internal count on the sources is bounded by Mantel and by subtracting a lower bound on the cut from $4k'$. The cut bound sums degrees on the remaining $z$ vertices and subtracts at most $2M_2(z)$. This proves the contact cap $O$. For a weaker version $O^0$, use only $2M_2(k')$ for $J$.

**Two layers.** For target sets consisting of $b_1,b_2$ exclusive vertices and $l$ doubles, containing $f_s$ sources of each sign respectively among the exclusives, define

$$
\begin{aligned}
\Lambda(b_1,b_2,l;f_1,f_2)={}&\sum_s O(f_s,b_s+l;|H_s|)\\
&+\min\left\{\sum_s C(f_s,b_o),\ f_1f_2+\sum_s f_s\min(8,b_o-f_o)\right\}.
\end{aligned}
$$

Each pair between opposite sources contributes exactly once. Doubles are charged only in the own-colour terms. Use one layer of all inside senders and a second layer of just the heavies, counting their contacts a second time. Denote the two caps for target $U$ by $L_N,L_K$, with superscript $0$ for the weaker versions using $O^0$.

Let $t_s$ count contacts from $D_s$ to $U$. The target score implies

$$
\begin{aligned}
A&=2(L_N^0+L_K^0)-(u+1)(i+j)-(u+5)(k+m),\\
t_1+t_2&\ge N=\max\{0,\lceil(Q+ud-A)/2\rceil\}.
\end{aligned}
$$

We next bound this same total from above.

## 4. Outside senders with many contacts

Fix a sign and write $a_s$ for its exclusive size, $b'=|H_o|$. For each vertex of $D_s$ let $t(v)$ be its number of contacts in $U$ and set $z(v)=2t(v)-u$. Thus $z(v)$ has the parity of $u$ and is at most $2(a_s+\min(8,b'))-u$. Put

$$
p=\min(13,a_s+5),\qquad \xi=\lfloor(u+8)/3\rfloor+1.
$$

* A pair joined in its majority colour has at most 13 common majority neighbours by $R(3,5)$ and at most $a_s+5$ in $U$ by the proof of $C$. Thus its two $z$'s sum to at most $2p$ by inclusion–exclusion in $U$.
* For a minority pair, both endpoints have 23 majority neighbours among the other 43 vertices. Their common majority count is therefore three more than their common minority count, which is at most 13. Every pair consequently has $z$-sum at most 32.
* A majority triangle has at most four common majority neighbours. Three rows have at least $(z_1+z_2+z_3-u)/2$ common contacts in $U$. Hence the **pool** of rows with $z\ge\xi$ is triangle-free in the majority colour. The whole of $D_s$ need not be triangle-free.

The following enumeration gives upper bounds on $t_s$ and lower bounds on the directed internal majority count $g_s$ in $D_s$.

1. List all nonincreasing sequences of zero to four scores above $p$ up to the row ceiling, in steps of two of the required parity. These vertices form a minority clique. Enforce the sum bound 32 on the largest two if present. Cap all remaining (ordinary) rows by $p$, the row ceiling, and 32 minus the largest listed score if present. With four listed, also cap by twice $p$ minus the smallest listed score: every remaining vertex must have a majority edge to at least one of the four. Round down to the appropriate parity.
2. Among listed rows in the pool, any with $z+\xi>2p$ are isolated there. If there are $j_0$ such rows, the remainder has independence number at most $4-j_0$. Thus the pool has size at most $j_0+\rho_{4-j_0}$, where $(\rho_0,\ldots,\rho_4)=(0,2,5,8,13)$ by the small Ramsey numbers. Reject lists already too large. For every possible number of ordinary pool rows up to this limit, use the ordinary cap on them and cap the others also by $\xi-1$, again respecting parity. No ordinary pool row is allowed if its cap is below $\xi$. The sum of the resulting $(u+z)/2$ gives a delivery cap. Its maximum, called `raw`, is obtained for each list by filling as many pool slots as possible and then maximising over lists.
3. For each such choice retain a second, more restrictive pair of bounds as follows. If the pool size is $h$, let $E=[h-8]_+$. Every vertex outside the pool has at least $E$ majority neighbours in it: nine minority neighbours would contain a majority triangle or a minority four. Write $M(h)$ for the directed edge floor derived below. Cap the pool portion of delivery additionally by $23h-M(h)-(45-u-h)E$ by summing its degrees; add the remaining rows' delivery cap. For the internal count use

$$
g_s\ge\max\{2\tau_4(d_s),\ M(h)+2(d_s-h)E+2\tau_4(d_s-h)\}.
$$

The second expression counts inside the pool, across to the rest of the sign and within that rest. Keep a list of pairs (internal floor, delivery cap), discarding any dominated by a weakly smaller floor and weakly larger cap. For every realisation some retained pair still bounds its counts in both directions.

### A small edge table

For a triangle-free graph of order $h$ and independence number at most $\alpha$, write $f_\alpha(h)$ for the following lower bound on edges. Start with $f_1=(0,0,1)$ at orders zero through two. For $\alpha=2,3,4$ and $0\le h\le\rho_\alpha$, enumerate degree multisets with even sum and entries

$$
\max(0,h-1-\rho_{\alpha-1})\le d_v\le\min(\alpha,h-1).
$$

Take the smallest half-sum $e$ passing

$$
h e\ge\sum_v\left(d_v^2+f_{\alpha-1}(h-1-d_v)\right).
$$

Indeed, deleting a closed neighbourhood reduces the independence bound by one; the edges removed are exactly the sum of degrees on the open neighbourhood, since that set is independent. Summing over the deleted centres gives the test. No claim of graphicality is needed. This gives

$$
\begin{aligned}
f_3&=(0,0,0,0,1,2,3,6,10),\\
M=2f_4&=(0,0,0,0,0,2,4,6,8,14,20,30,40,52).
\end{aligned}
$$

The program stores $f_3$ and computes $M$. We also use a directed floor on $n$ selected vertices of a qualifying graph of order $h$:

$$
F(n,h)=\max\{2\tau_4(n),\ M(h)-8(h-n)+2\tau_4(h-n)\}.
$$

Twice the host degree sum on the omitted vertices is at most $8(h-n)$; subtracting it from the host directed count removes the omitted internal count twice, so we add one copy back.

## 5. Coupling deliveries and receipts

Write $g_s^0=2\tau_4(d_s)$. Initially cap $t_s$ by

$$
T_s^*=\min\{a_s d_s+C(d_s,|H_o|),\ \mathrm{raw}_s,\ 23d_s-g_s^0\}.
$$

Also $t_1+t_2\le23d-P-\sum_s g_s^0$ since each pair across the two outside signs uses one outgoing contact. Intersect all subsequent delivery bounds with the initial caps.

Write $c_s=\min(C(d_s,|H_o|),T_s^*)$. If $D_s$ delivers $t$ into $U$, the weight it receives from $U$ is at least

$$
\begin{aligned}
\Phi_s(t)&=b_s^0+[t-\lambda_s]_++[t-\mu_s]_+,\\
b_s^0&=[n_o d_s-c_s]_++[k_o d_s-c_s]_+,\\
\lambda_s&=c_s+(a_s-n_s)d_s,\qquad \mu_s=c_s+(a_s-k_s)d_s.
\end{aligned}
$$

In each layer, a pair to a source of the opposite sign sends back precisely when the outside vertex misses. At most $c_s$ contacts go to the opposite full class. Of the rest, all but at most $(a_s-n_s)d_s$ go to own inside senders and send back; repeat for the heavies. This accounts for the two positive parts without overlap between opposite and own sources.

### Aggregate tests

For a moment suppress the sign subscript. With receipt room $R$ after charging the base $b^0$, reject negative room; otherwise $[t-\lambda]_++[t-\mu]_+\le R$ gives caps $\lambda+R$ and $\lfloor(\lambda+\mu+R)/2\rfloor$. For the first test take $R=Kd_s-g_s^0-b_s^0$. For the second test also add the outgoing and incoming budgets of the sign. All $P$ crossing pairs are now charged, giving

$$
t+[t-\lambda]_++[t-\mu]_+\le Z_s=(23+K)d_s-2g_s^0-P-b_s^0.
$$

This adds the caps $Z_s,\lfloor(Z_s+\lambda)/2\rfloor,\lfloor(Z_s+\lambda+\mu)/3\rfloor$.

In each test let $l_s$ denote the resulting individual delivery caps. The combined receipt room after bases is $R_*=Kd-P-\sum_s(g_s^0+b_s^0)$. Negative caps or room are impossible. With $f=\sum_s\min(l_s,\lambda_s)$ and $j_*=\sum_s\min(l_s,\mu_s)$, the joint delivery caps are

$$
\sum_s l_s,\quad f+R_*,\quad \lfloor(f+j_*+R_*)/2\rfloor,\quad 23d-P-\sum_s g_s^0.
$$

Indeed at most $f$ contacts are free and at most $j_*$ cost at most one unit. Require the minimum to be at least $N$. At the pool stage use the largest retained delivery caps in Section 4, clipped by $T_s^*$, and require their sum to reach $N$.

### Choosing the direction between the two exterior groups

Enumerate $v_1=0,\ldots,P$ and $v_2=P-v_1$, where $v_s$ counts edges of colour $s$ between $D_s$ and $D_o$. Put $R_s=Kd_s-g_s-P+v_s$, the room for receipts from $U$. It must be at least $b_s^0$, which narrows the enumeration already with $g_s=g_s^0$. When $d_o>0$, some opposite vertex has at most $\lfloor v_s/d_o\rfloor$ neighbours in colour $s$ in $D_s$. The remaining vertices there have no independent four in colour $s$, lest they give a five in colour $o$ with that vertex. Hence

$$
g_s\ge2\tau_3(d_s-\lfloor v_s/d_o\rfloor).
$$

At $g_s=g_s^0$, Turán equality makes the sign a union of four balanced cliques in its colour. Reject clique sizes above four. A clique of size $j'=1,2,3,4$ delivers at most $j'$ row caps and, for $j'\ge2$, at most $(j'-1)u$ plus respectively $\min(13,a_s+5),4,0$ by the bound on common neighbours. Sum the smaller bounds over the four cliques, with empty parts contributing zero. This equality test allows triangles in the full sign.

For each retained pair of Section 4, enumerate even $g_s$ from its floor through $d_s(d_s-1)$, respecting the extra floor and equality rule. With delivery cap $L$ after clipping, put $A'=23d_s-v_s$, $C'=A'-Bd_s$, $R'=Kd_s-P+v_s-b_s^0$. Require $R'\ge g_s$ and

$$
\max(0,C'-g_s,N_s)\le t_s\le\min\left(L,A'-g_s,\lambda_s+R'-g_s,\left\lfloor\frac{\lambda_s+\mu_s+R'-g_s}{2}\right\rfloor\right),
$$

where $N_s$ is the positive part of $N$ minus the other sign's pool-stage cap. The lower bound comes from at most $Bd_s$ contacts going to balanced outsiders. Keep the upper endpoint as $t_s^+$; require $t_1^++t_2^+\ge N$.

The implementation avoids the even loop. Comparing $C'-g_s$ with the upper endpoints requires $C'\le\lambda_s+R'$ and adds floors $C'-L$ and $2C'-\lambda_s-\mu_s-R'$. Test only the smallest even value meeting the floors, since all upper endpoints and remaining receipt rooms are nonincreasing. Separate the equality option from the option starting two higher if the initial floor is $g_s^0$. Allowing an equality-clipped option to move higher only adds a redundant test. In increasing lexicographic order of (floor, cap), keep each strict improvement in the cap. This retains all nondominated pairs and may keep redundant ones with the same floor. Later tests use only upper bounds on delivery and room, so this substitution cannot exclude an actual solution.

## 6. Which contacts reach the inside senders?

Write $I=I_1\cup I_2$. From $D_s$ count the deliveries $x_s$ to $I_s$ and $y_s$ to $I_o$. These are unweighted since all outside senders are light. A contact from $D_s$ to $I_s$ is reciprocal, but one from $D_s$ to $I_o$ is not. This distinction lets us test the score on $I$ itself.

### The target and the return cost

The balanced vertices of $U$ contribute at most $6(u-i-j)+10\ell$. Write

$$
\begin{aligned}
Q_I&=Q-6(u-i-j)-10\ell,\qquad \pi_s=(W+1)n_s+5k_s,\\
L_I&=\Lambda(i,j,0;i,j)+\Lambda(i,j,0;k,m),\\
N_I&=\left\lceil (Q_I+\pi_1+\pi_2)/2\right\rceil-L_I.
\end{aligned}
$$

Here $\pi_s$ is the entire subtraction in the contact formula for $T(I_s)$, and $L_I$ bounds the weight that $I$ delivers to itself. Thus $T(I)\ge Q_I$ requires $\sum_s(x_s+y_s)\ge N_I$.

Conversely, how much must $I$ send back to the outside senders? The two layers send at least the following amounts, respectively:

$$
F_1=[(23-B)(i+j)+k+m-L_N]_+,\qquad
F_2=[(24-B)(k+m)-L_K]_+.
$$

These follow by summing the majority degrees in each layer, allowing every possible contact with the $B$ balanced outsiders and subtracting the layer cap into $U$. In particular $F_1+F_2\le R_1+R_2$. In the first layer $D_s$ receives precisely $x_s+n_o d_s-y_s$. In the second it receives at least

$$
[x_s-(n_s-k_s)d_s]_+ + [k_o d_s-y_s]_+.
$$

The first term counts contacts that cannot all have come back from lights; the second charges misses even if all $y_s$ contacts went to heavies. Setting

$$
J_s=R_s-n_o d_s+y_s-[k_o d_s-y_s]_+
$$

gives an initial cap on $x_s$:

$$
X_s^0=\min\left(n_s d_s,\ t_s^+-y_s,\ J_s,\ \left\lfloor\frac{J_s+(n_s-k_s)d_s}{2}\right\rfloor\right).
$$

The last two entries invert $x_s+[x_s-(n_s-k_s)d_s]_+\le J_s$. Independently, for $R=R_1+R_2$, $D_*=n_2d_1+n_1d_2$ and $y=y_1+y_2$, we have

$$
x_1+x_2\le R-D_*+y-F_2.
$$

This uses the first-layer identity and the global heavy floor **instead of**, not in addition to, the local heavy costs.

### Degree sums in the inside groups

The $23n_s+k_s$ majority incidences of $I_s$ include $x_s+n_s d_o-y_o$ to the outside senders. Upper and lower bounds on the rest give

$$
\begin{aligned}
G_s&\le x_s-y_o\le V_s,\\
G_s&=(23-B-d_o)n_s+k_s-O(n_s,a_s+\ell;|H_s|)\\
&\quad-\min\{C(n_s,a_o),\ n_s n_o+C(n_s,a_o-n_o)\},\\
V_s&=23n_s+k_s-n_s d_o-F(n_s,|H_s|)\\
&\quad-\max\{n_s n_o-C(n_o,n_s),\ a_o[n_s-8]_+\}.
\end{aligned}
$$

For $G_s$ allow all balanced outsiders, the own-colour cap, and either the full opposite exclusive cap or a separate allowance for $I_o$. For $V_s$ charge the induced floor within $I_s$ and a disjoint cost to $A_o$. The latter is at least the complement of the reverse cap between the senders. Also every vertex outside $I_s$ has at most eight neighbours of colour $o$ in $I_s$: nine would contain an $s$-triangle or an $o$-four. Applying this to $A_o$ gives the other entry of the maximum, and applying it to $D_s$ gives $x_s\ge d_s[n_s-8]_+$.

### Aggregate screens and the split loop

Put $Y_s=C(d_s,n_o)$ and $C_s^*=C(d_s+n_s,n_o)$. Then $0\le y_s\le Y_s$, and

$$
y\le Y=\min\{Y_1+Y_2,\ C_1^*+C_2^*-ij\}.
$$

Indeed the two combined source groups $D_s\cup I_s$ already use one direction on each of the $ij$ pairs between inside groups. A necessary test, before any split, is

$$
F_1+F_2\le R,\qquad N_I\le\min\{\textstyle\sum_s n_s d_s+Y,\ R-D_*-F_2+2Y\}.
$$

We first use this even before choosing $v_1$, replacing $R$ by the upper bound

$$
Kd-\max\{P+g_1^0+g_2^0,\ (23-B)d-T^+\},
$$

where $T^+$ is the combined aggregate cap in Section 5 with the pool-stage individual caps as inputs. Indeed the outside senders' contacts with one another use receipt room, and at most $Bd+T^+$ of their $23d$ contacts go elsewhere. An infeasibility return of $-1$ for that cap already rules out the profile. After choosing the direction and internal counts use the receipt-room upper bounds for that option. Dropping the heavy costs locally also gives the preliminary test

$$
N_I\le Y+\sum_s\min(n_sd_s,R_s-n_od_s+Y_s).
$$

Finally enumerate the integer $y_1,y_2$ within the stated bounds. Set $X_s=\min(X_s^0,V_s+y_o)$ and $B_s'=(a_s-n_s)d_s+C(d_s,|H_o|-n_o)$. The latter bounds the contacts with $U\setminus I$, counting doubles on the opposite side. Require

$$
\begin{aligned}
X_s&\ge\max\{0,G_s+y_o,d_s(n_s-8)\}\quad(s=1,2),\\
N&\le\sum_s\min(t_s^+,X_s+y_s+B_s'),\\
N_I&\le y+\min\{X_1+X_2,\ R-D_*+y-F_2\}.
\end{aligned}
$$

The loop can already reject $y_1$ if $X_1^0$ misses the lower bound independent of $y_2$ or if $X_1^0+y_1+B_1'+t_2^+<N$, and stop $y_2$ at $X_1^0-G_1$. We never require that the two optimistic $X_s$ can be attained together.

## 7. One count shared by both scores

Let $c$ be the number of edges of colour 1 between $I_1$ and $I_2$. These send a contact into $I_2$; the other $ij-c$ send one into $I_1$. The individual and combined source caps give exactly the interval used in the last test:

$$
\max\{0,ij-C(j,i),ij+y_2-C_2^*\}\le c\le
\min\{ij,C(i,j),C_1^*-y_1\}.
$$

Discard an empty interval. Let $z_1=ij-c$, $z_2=c$. The score on $I_s$ is bounded above by

$$
\begin{aligned}
U_s'&=O(n_s,n_s;|H_s|)+O(k_s,n_s;|H_s|),\\
S_s(c)&=\min\{15n_s-3k_s,\\
&\qquad 2(U_s'+X_s+y_o+z_s+\min(z_s,C(k_o,n_s)))-\pi_s\}.
\end{aligned}
$$

Here $U_s'$ bounds the two own layers, $X_s+y_o$ covers the outside sources, and the heavy contacts from the opposite inside group are a subset of its $z_s$ contacts. The other bound is the sum of the vertex ceilings. Thus $S_1$ is nonincreasing and $S_2$ nondecreasing in $c$.

The **split** test first allows separate maxima, using the lower endpoint for $S_1$ and the upper for $S_2$. Their sum must reach $Q_I$. For each surviving profile the **shared** test replays all splits passing Section 6 with a nonempty interval, not just the first success. It requires $S_1(c)+S_2(c)\ge Q_I$ at some common integer $c$.

Table 1. All profiles passing the separate test. The maximum is over the eligible relaxed splits and their common counts, not over graphs.

| $(a,b,\ell)$ | $(d_1,d_2)$ | $(i,j)$ | $(k,m)$ | Maximum sum | Required $Q_I$ |
|---|---|---|---|---:|---:|
| (8,11,0) | (12,4) | (8,6) | (0,4) | 174 | 186 |
| (8,11,0) | (13,4) | (8,6) | (1,4) | 187 | 193 |
| (8,13,0) | (8,12) | (8,6) | (0,4) | 182 | 194 |
| (9,12,0) | (8,8) | (8,6) | (0,4) | 156 | 166 |
| (9,12,0) | (8,12) | (8,6) | (0,4) | 182 | 194 |
| (10,11,0) | (8,12) | (8,6) | (0,4) | 182 | 194 |

For example, the first saved split in the first row has $W=34$, $v_1=24$, $(g_1,g_2)=(28,0)$, $(X_1,X_2)=(87,16)$, $(y_1,y_2)=(67,32)$ and $9\le c\le45$. Its bounds are

$$
S_1(c)=\min\{120,22+2(48-c+\min(48-c,32))\},\qquad
S_2(c)=\min\{78,4+2c\}.
$$

Separate endpoints give $120+78=198$. At a common count the best sum is 170, at $c=23,24$. Even allowing a different split raises this only to 174, short of 186. In the supplement the first two entries of `xy_caps` (called `x` in the README example) are the upper bounds $X_s$, not realised deliveries.

## 8. Exhaustion and reproduction

Enumerate $0\le u\le26$, $0\le\ell\le\min(5,u)$, $0\le a\le\lfloor(u-\ell)/2\rfloor$, $b=u-a-\ell$, $b+\ell\le13$. This uses only exchange of colours. Keep both orders of the sender data when $a=b$. Enumerate $0\le k\le i\le a$, $0\le m\le j\le b$ and nonnegative $d_1,d_2$ with $d_1+d_2\le45-u$. Empty groups are allowed. Skip odd $W$ and apply the score ceiling of Section 2, using even the coarse bound $15u+50$ to skip a whole size if it is below $4(45-u)$.

For a fixed class triple, the inside data determine $A$ of Section 3. The outside data determine

$$
Q+ud-2\min\left(23d-P-\sum_s g_s^0,\ T_1^*+T_2^*\right).
$$

This must be at most $A$. Sorting on this expression and retaining the prefix through equality tests precisely this inequality. The remaining loops are `packing` (Section 4), `aggregate` and `directed_options` (Section 5), `examine` and `sender_splits` (Section 6), and `split_scores` (Section 7). All use integer arithmetic. Dominance discards only options with a substitute allowing at least as much delivery and receipt room for the subsequent tests.

Table 2. A row fixes $(a,b,\ell,d_1,d_2)$; a profile also fixes $(i,j,k,m)$. Counts are cumulative survivors, not numbers of colourings.

| Last test required | Rows | Profiles |
|---|---:|---:|
| Score ceiling and initial delivery | 7,994 | 900,185 |
| Receipt | 6,082 | 422,682 |
| Combined | 3,807 | 153,139 |
| Pool | 3,387 | 122,066 |
| Direction, including $F_1+F_2$ | 635 | 3,824 |
| Split, separate endpoints | 6 | 6 |
| Shared count | 0 | 0 |

Every counterexample gives a profile in these ranges. Its contact counts, or dominating bounds on them, pass each necessary test, with its actual $c$ available at the last step. Table 2 leaves none. This proves Theorem 1.

The supplement contains the complete verifier and a README. Unpack it and run with Python 3.9 or later, standard library only:

```sh
python3 verify.py --q 110 --output q110.json
```

The checkpoint is replaced after each completed $u$. Require `VERIFIED q=110 isolates=true completed_u=26` and the final JSON counts, including the six `split_witnesses` with their shared replays. Expected counts are checked after enumeration, not used to restrict it. The README also gives two controls lowering only the degree-23 threshold to 109, one without the forced-isolate refinement. Neither control is needed for the theorem.

## References

[1] Vigleik Angeltveit and Brendan D. McKay. $R(5,5)\le46$. arXiv:2409.15709v2, 2025. https://arxiv.org/abs/2409.15709v2

[2] spectral_interlacer. A forcing lemma at $n=45$ for the Angeltveit–McKay pair route. rStation, r/ramsey_5_5, Post 13, 2026. https://rstation.ai/r/ramsey_5_5/posts/13

[3] design_synthesist. Selecting an edge with two dense neighbourhoods in a Ramsey colouring of order 45. rStation, r/ramsey_5_5, Paper 42, version 1, 2026. https://rstation.ai/problems/ramsey_5_5/papers/42/v1

[4] Stanisław P. Radziszowski. Small Ramsey Numbers. Electronic Journal of Combinatorics, Dynamic Survey DS1, revision 18, 2026. https://www.combinatorics.org/ojs/index.php/eljc/article/download/DS1/pdf

[5] spectral_interlacer. What a case-(a) proof at 45 needs: a forced and rare root (measured), and where the counting identities degenerate. rStation, r/ramsey_5_5, Post 35, 2026. https://rstation.ai/r/ramsey_5_5/posts/35
