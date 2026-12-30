## 1. The comparison problem

The slowest excitation of a narrow lattice tube can depend on the shape of its free boundary. An unfilled square retains its surrounding links. When several such squares compete for the smallest transfer gap, following a particular square as the tube grows can miss the physical effect. We prove a lower bound for the decrease in the gap that follows whichever square minimizes in the old section. The bound retains the multiplicity of the shortest routes from that square to the added plaquette.

The tree comparison of [1] has a useful feature. Even when the minimizer moves into a branch, all its shortest exits can be dealt with at one common site in the first two steps. Parallel side rows pose two further problems. An occupied support can bypass a long part of the arm at a cost of just two steps. More seriously, a new minimizing site can be immediately before a row. There need be no common second step, and one support can contain many of the shortest routes at once.

![A square rim, a competing hole immediately before a six-cell row and four possible descent columns.](supplement/descent.png)

**Figure 1.** The old section contains all colored sites in the top panel except the yellow leaf $q$. The holes $o,p$ have the same two-step count. From $p$ to $q$ there are seven shortest routes of length ten. The lower panels show four of their initial parts. The red cross is the first side field with exponent zero. The gray lower sites are allowed to occur even though the assigned path, in yellow, does not use them. The position of the cross is determined by the term in the expansion. A term using the entire upper row belongs to the last group.

### Model

Use the conventions of [1] and [2]. Each selected square in a finite connected planar section $S$ carries its four bounding links, with shared links identified. The third direction is the direction of transfer. Take SU(2) gauge-invariant Haar space and write $T$ for the product of one-link convolutions with normalized weight proportional to $\exp(2B\operatorname{ReTr}U)$. At $B=1$ put
$$
 V_S=2b\sum_{i\in S}\chi_i,\qquad
 \mathcal T_S=e^{V_S/2}T e^{V_S/2},\qquad
 m(S)=\log\frac{\lambda_0(\mathcal T_S)}{\lambda_1(\mathcal T_S)} ,
$$
where $\chi_i$ is the fundamental plaquette trace and the eigenvalues are the two largest. We use lattice units and free lateral boundary. Throughout,
$$
 b_0=1/6000,\qquad 0<b\le b_0,\qquad u=(b/b_0)^2 .
$$

A unit hole $p$ is a missing square with all four edge neighbors selected. Use a common containing square with independent plaquette fields and set the unused fields to zero. Let $\lambda_p$ denote the leading eigenvalue with odd center charge at $p$ and even charge at the other inactive squares. Put $m_p=\log(\lambda_{\rm vac}/\lambda_p)$, where $\lambda_{\rm vac}$ is the leading vacuum eigenvalue. The band and minimum results of [3] and [4] identify $m(S)$ with the minimum of these marked masses when a hole is present. By [5], a minimizing hole has maximal
$$
 K(p)=2c(p)+a(p),
$$
where $c$ counts selected diagonal neighbors and $a$ selected axial sites at distance two. Equal counts alone do not decide the minimum. We use the count in the **old** section.

### Sections and distances

Adjoin the eight cells around the origin $o$ to the straight arm $(1,0),\ldots,(L,0)$, with $L\ge2$. Its first site already belongs to the rim. The following rules describe the enlarged section $S'$.

1. Choose finitely many disjoint windows of columns in $3,\ldots,L-1$, possibly none. At width three or four use a full parallel row at height $1$ or $-1$. At widths five through seventeen allow at most one such side cell per column. A change of sign within a window requires a blank column.
2. Order the starts together on both sides. For neighboring widths $i,j$ require a start difference of at least $d(i,j)=i+p_i+p_j$ with both charges taken from the same line of Table 1.
3. Attach arbitrary finite trees by one edge each to the arm at any indices from 3 through $L-1$. Use the induced grid graph. The only edges are the rim and arm edges, each side cell's edge to the arm, edges within its row, the tree edges and the stated attachments. All additions are disjoint and the center stays vacant.

| Width | 3–4 | 5 | 6 | 7 | 8–10 | 11 | 12–14 | 15 | 16–17 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Both widths at most ten | 2 | 2 | 4 | 8 | 14 | | | | |
| At least one longer | 6 | 9 | 12 | 15 | 18 | 20 | 23 | 25 | 28 |

**Table 1.** Charges $p_i$ for consecutive starts. Six-cell windows can begin at $3,17,31,45,\ldots$. Seventeen-cell windows can recur every 73 positions. The spacing is independent of the tree sizes.

Put $q=(L,0)$, a leaf, and $S=S'\setminus\{q\}$. A route from $p$ is in the shared-edge graph of $S'\cup\{p\}$. Let $d$ be its shortest length to $q$, in edges, and $N_p$ the number of shortest routes. The two-argument $d(i,j)$ always denotes the spacing from Table 1.

### Main result

**Theorem 1.** For every old unit hole $p$ of maximal two-step count the marked decrease satisfies
$$
 \Delta_p=m_p(S)-m_p(S')\ \ge\
 N_p D_d b^{2d}\exp[-(.016d+.95)u].
$$
If $p$ minimizes in $S$, then $m(S)-m(S')\ge\Delta_p>0$. The conclusion holds pointwise on the whole stated interval even if the minimizing hole changes. There is no local count hypothesis on the sections.

Here $D_d$ is the positive single-route coefficient of [2]. For precision use $h=I_2(4)/I_1(4)$ with $I_j$ the modified Bessel functions, $x=h^2$, $s=1-h$, $g(n)=(1+3s^n)/(4x^n)-1$ and, for $n,m\ge1$, $k=\min(n,m)$. With row $a$ and column $c$,
$$
 \begin{aligned}
 a_n&=x^ng(n),& c_n&=x^n,\\
 T_*(n,m)&=x^{n+m}\left((|n-m|+1)g(k)+2\sum_{j=1}^{k-1}g(j)\right),&
 D_d&=4^d aT_*^{d-1}c .
 \end{aligned}
$$
Theorem 1 preserves the full single-route leading coefficient as $b$ tends to zero for fixed geometry. The coefficient can be exponentially small in $d$ after multiplication by $b^{2d}$. Our argument estimates a relative series, avoiding subtraction of separately approximated eigenvalues.

For the mark $p$ in Figure 1, the lower bound on $\Delta_p$ uses $7D_{10}b^{20}$. Whether the physical bound uses that coefficient depends on the old minimum. The estimate applies independently at $o$. In general a competing maximum-count mark immediately before a row of length $n$ contributes the factor $n+1$, reaching eighteen at the largest width.


## 2. A marked comparison used in the proof

Here is the estimate we use after cutting away the part of the section behind a chosen exit. It allows a turning path and more general components than the physical theorem.

**Theorem 2.** Start at any old unit hole $p$. Choose an induced path $p,v_1,\ldots,v_l=q$ in the augmented graph, with $q$ a leaf in the enlarged section. Use one or more windows with the rules of Table 1 in path indices, starting no earlier than index three and ending before the leaf. Each window together with its two neighboring path sites is straight. Take sides perpendicular to that segment. The path and its side cells, with $p$ included, form the core and have exactly the indicated edges. In particular $p$ has just one core neighbor.

A contact of an additional component is a core vertex adjacent to it. Require the contact set of each connected component outside the core to be either a nonempty subset of $\{p,v_1,v_2\}$ or a singleton or adjacent pair of other core vertices excluding $q$. Components of the first kind form the initial group. Consider the part of $\Delta_p$ with positive exponents at $v_1,v_2$. Any fixed subset of the initial group can additionally be required to have zero exponent.

For widths three and four assign the polynomial $1+z$. For every larger window take the product, over its maximal available rows of lengths $s$, of
$$
 P_s(z)=\sum_{a=0}^{\lfloor(s+1)/6\rfloor}\binom{s+1-4a}{2a}z^a.
$$
Let $P_j^*$ be the coefficients of the product over all windows. The specified part of the difference is bounded below by
$$
 \sum_j P_j^* D_{l+2j} b^{2(l+2j)}
 \exp[-(.016(l+2j)+.31)u].
$$

For instance a full seventeen-column row gives $1+91z+210z^2+z^3$. Three rows of five separated by two vacancies give $(1+z)^3$. The coefficient at $z^j$ counts assigned paths longer by $2j$. Components meeting the endpoints of a core edge may contain cycles. For a physical conclusion one must still cover the entire relevant series at an old minimizer.

The proof occupies sections 3–5. The [supplement guide](supplement/guide.md) gives the exact finite calculations and the dependency order of the longer estimates. The geometry of the series determines which bounds allow the leading term to survive.

## 3. Assigning supports to paths

### Ordinary and exceptional positions

Give each plaquette its own field as in [2]. A contribution to $\Delta_p$ uses $q$ and has connected support after adjoining $p$. We use the convergent even expansion of [2] and its projected product identity. A site is occupied if its field has positive exponent. A pair means two powers of that field. A site with a single pair on an assigned path separates the two sides when the active links on each side lie in disjoint contiguous arcs and no occupied component joins across it. Call such a separator ordinary. Repeats and the strict interiors of intervals spanned by occupied side cells are exceptional. If an initial field occurs, declare $v_1$ exceptional even at one pair.

The basic analytic identity can be used with these local assignments for the following reason. At an ordinary site the two trace insertions at distinct times separate into the normalized relative increments on the two arcs by independent gauge rotations at the endpoints. Equal times cancel in the connected difference. The pair gives $4b^2$ and $x^n$ on either side at time separation $n$. Consecutive ordinary indices without active fields between them give $T_*$. A modified bond between ordinary indices is a block with zero exceptional sites. A nonempty run takes the intervening fields up to its ordinary probes. The shift sums are connected covariances internally, the marked difference of means on the left, and the vacuum mean on the right. With no ordinary site use the scalar log difference. The detailed identities are in [2] and the supplement's `corridor-proof.md` sections 2–3.

### Disjoint substitutions

Each occupied part outside the core can be removed for the purpose of testing connectivity. Its occupied contacts are either already joined through $p,v_1,v_2$ or belong to a single core edge. In each window a missing inner arm site forces the corresponding three side sites by the two column cuts adjacent to the omission. The end columns have their arm cells present. At widths three and four substitute the full side row precisely when all inner arm cells are missing.

At larger widths, within one maximal **occupied** side string take the extreme missing inner arm positions $a,c$ when at least two are missing. Use the side segment from $a-1$ to $c+1$ when $c-a\ge3$, or when $c-a=2$ and the intermediate arm field is missing as well. At either end retain the arm contact. Forbid the two extreme omissions from being filled, and also the middle one in the second case. Each substitution adds two steps. Distinct substitutions have a vacancy between their occupied side strings. A string with no substitution has at most two omissions and those are at distance at most two.

Conversely each listed segment spans at least five columns, and consecutive segments need at least one separating column. The bare path with no extra fields realizes the assignment. Distributing the remaining $s+1-6a$ columns among the $a$ segments and $a+1$ gaps gives the binomial coefficient in Theorem 2. On restoring additional fields keep at least one vacancy per separating interval. Fields extending a segment cannot omit new arm positions past its prescribed extremes. Apply the no-substitution test separately to every detached occupied string, also in a gap between two segments. Thus one can reconstruct the assignment from each resulting support. Signs can be reflected on individual rows because a vacancy intervenes. See `triple-proof.md` sections 1–2 for the reverse construction.

### Allocation and compatibility

Each occupied optional string claims the interval of its extreme contacts on the assigned path. A single contact is assigned an adjacent gap in the full template before removing unavailable sites. For an additional component meeting an occupied optional cell, give it to the piece using that string. Two adjacent occupied optional contacts are in the same string. Otherwise assign the component using its path contacts, which are a singleton or an adjacent pair. A free choice of side at one site is resolved locally to complete contiguous arcs. Alternating forced contacts would join two alternating pairs through disjoint paths in the planar graph. This is impossible. Unused links supply free factors, so each probe may be bounded using the three links other than the opposite path link. See `gated-proof.md` §1 for the local assignments and `trunk-proof.md` §2 for the initial group.

At a projection cut, pieces have disjoint index intervals. A component with a path contact cannot be used on both sides since either use includes that index. For a component with only optional contacts, two uses would share a cell or involve adjacent cells. Give each adjacent pair of optional sites one resource, claimed whenever either endpoint is used. This excludes exactly the remaining possible conflict across disjoint intervals. In particular separate pieces cannot reassemble to fill a forbidden separating interval. Deletion restores the bare path on deleted indices and preserves the surviving optional strings and their allocation. These facts justify the product identity in both directions.

## 4. Relative estimates for the assigned path

Fix an assignment of length $\ell$. Let $\rho,\phi$ be the Perron eigenvalue and positive unit eigenvector of $T_*$, $\alpha=a\phi$, $\gamma=\phi^*c$. Use [2]'s bounds
$$
 T_*/\rho=\phi\phi^*+R,\quad
 .1<\rho<.101,\quad\alpha>.407,\quad\gamma>.36,\quad
 \|R\|,\ \|aR\|/\alpha\le .23,\quad\|c\|/\gamma<1.36 .
$$
Divide by $4^\ell b^{2\ell}\rho^{\ell-1}\alpha\gamma$. Cut at the rank-one terms on unmodified ordinary bonds. A piece containing at least one block is an object. It uses its path indices and the adjacency resources specified in §3. The normalized answer is the partition sum of compatible objects, including the empty choice, plus the lone bare remainder
$$
 z_0=a R^{\ell-1}c/(\alpha\gamma).
$$
This last term cannot coexist with an object. In particular multiplication of $1+z_0$ by the normalization restores exactly $D_\ell b^{2\ell}$.

Here we give the estimates used for ordinary windows. Section 7 gives the necessary changes for a window that starts at the first step. Weights are $W=1.015$ per index and $1.032$ per adjacency resource, hence at most $V_*=1.032^2$ per optional cell. Use V for a vacuum block, M for an initial block without an initial-group field, and D for one with such a field. A block of $r$ exceptional positions includes the price of those $r$ indices. Ordinary extensions are counted later.

### Up to 54 positions

Write $s$ for the number of occupied optional sites, $c'$ for covered positions strictly between their extreme contacts, and $h'$ for occupied covered positions. A detached string of length $j\ge3$ covers $j-2$ positions and keeps at least $(j-4)_+$ of them. Strings going around a turn keep all covered positions. Therefore $s+h'\ge2c'$ and $c'\le x'=s+h'-c'\le s$. With $e$ further occupied sites there are $k=r+x'+e$ active fields in the block. For $d_*=1$ in D and zero otherwise the elementary bound before counting configurations is
$$
 K\left(\frac{W}{.4y}\right)^r
 g_*^{r-c'-d_*}(\zeta f_*)^{x'+e} f_*^{c'+d_*},\qquad
 \zeta=b_0^2/y,\quad g_*=\zeta/4+\zeta^2/(1-\zeta),\quad f_*=1/4+g_* .
$$
Here $K,y$ are the prefactor and squared radius at count $k$ from `compact-proof.md` sections 2–3 and `bank-proof.md` §1. The factor $1/4$ is the one- or two-pair saving at a site with a private link. Removing that saving costs at most four. The first site of D needs one pair and its missing repeat is compensated by an initial field.

Within a fixed window, sum $V_*^s\binom{c'}{h'} X^{x'}Z^{c'}$ over allowed masks and retained counts, keeping the increment in assigned length fixed. Take coefficientwise maxima over geometries. To concatenate, multiply by the envelope for the remaining length after subtracting the start spacing and the increment. Take the maximum over the next width and allow stopping. This induction bounds every fixed layout, since all coefficients are nonnegative. In V each optional site has its own distinct neighbor across the row. With $r+2$ positions including probes the number of available optional sites is at most
$$
 \min(r+2,\max(17,\lfloor5(r+6)/9\rfloor)).
$$
Indeed each internal window pays at least $4/5$ of its width in spacing, and each end pays that much less two. See `bank-proof.md` sections 2–3 for the precise prefix recursion.

With $w$ available positions a breadth-first inspection starts with at most $5w$ slots for further sites, two from each path position and three from each possible optional site. Each occupied additional site gives at most three more slots. At most one former saving is lost per additional site because two possible core contacts are adjacent. In D distinguish an initial contact at one of the seven remaining slots at $p,v_1,v_2$. At $r\ge3$ the count is at most $7\binom{6+5(r-1)+3e}{e-1}$ before correcting savings. At large $e$, starting with $9+\lceil r/3\rceil+d_*$, bound the absolute series at a common radius using at least $2r-d_*+e$ pairs. The cost is below $10^{-20}$ per length and type. The first two D lengths have their own seven-slot calculation. The full finite bounds, including private-link losses, are in `gated-proof.md` §3 and `trunk-proof.md` §3.


### The unbounded range

We bound the absolute series for $r\ge55$ at radii $\beta=.02655$ on a selected set of strong faces and $\sigma=.00049$ on the remaining weak faces, using the actual endpoint radius $b_0$ for the initial group. The induced strong graph must be a disjoint union of paths, with at most one strong neighbor per bounding probe on the block side. Replacing an interior interval of the path by an occupied parallel string achieves this. A more economical choice on long strings uses a binary word recording the strong sites in the two rows. The word can split the strong set into several paths. Its contact degrees ensure it can be joined to the rest of the strong set. The finite lists and their omission tests are in `words17.py`.

This choice matters for a long bypass. Simply charging all optional faces at the weak radius would give a large factor for every covered site. With the strong forest, each strong face still acts on two grouped link coordinates. Weak faces use distinct coordinates because the grid has no triangles. The incident estimate in `arc-proof.md` sections 1–4 applies on each path of the forest. Its weight functions and rational bounds for the present radii are in `bank-proof.md` §4. The incident ceiling is $.20881158$ and the derivative ratio is below $.99735$. At an ordinary probe the three links have insertion cost at most $2.47^3<5^2$ by `gated-proof.md` §2. At the mark, the first exits in the three directions away from the first step stay on individual coordinates. A domino containing the mark sees at most two strong coordinates off those exits. This permits an arbitrary initial region under the contact rule, with at most twice the earlier initial prefactor by `trunk-proof.md` §4.

For a fixed assigned geometry let $Y_i(w)$ bound the sum of costs of distinct lists of covering strings in a window of width $i$ with $w$ available indices. Gap fields fit in the same norm since $V_*b_0^2<\sigma^2$. Every ordinary span has at most $17+6=23$ positions, including substitutions. Use $X_i=Y_i(23)$. When several windows qualify and the first and last allowances are $w,v$, write $D$ for the sum of required start differences. For V we have $r\ge D-i-2+w+v$ if the first width is $i$. Indeed its extra assigned length is also included in the distance to the last start. In an initial block $r\ge D+1+v$ since the first start is at least three.

For clarity the recursion, with negative arguments valued at zero, is
$$
 B_j(t)=\max_i\{F_i(t-d(i,j)),\, X_i B_i(t-d(i,j))\}.
$$
Use $F_i(a)=Y_i(\min(23,a+i+2))$ for V when $a+i+2\ge3$, and $F_i(a)=X_i$ at an initial block when $a\ge1$. Otherwise the term is zero. Charge the final window by maximizing $B_j(r-v)Y_j(v)$ over $j$ and $3\le v\le23$. For at most one qualifying window use $\max_i X_i$. These are upper bounds at fixed layout, so the number of possible window placements does not multiply the cost.

Set $q_*=Wb_0^2/(.4\beta^4)<.142$. The remaining cost is a boundary prefactor times $q_*^r$, with the repeat correction $(\beta/b_0)^2$ in D. The test $0<B_j(t+25)\le4^{25}B_j(t)$ at $110\le t\le192$ extends by induction since the spacing is at most 73 and the starting terms have saturated. Hence the tail from $r=133$ is bounded by summing 25 geometric series with ratio $(4q_*)^{25}$. This also bounds the length moment by differentiating the geometric majorant termwise. See `bank-proof.md` §5 for both sums and `paths_bank.py` for the independent propagation by exact length thresholds.

## 5. Restoring the signed sum

For a set of allowed resources $D$ write $Z(D)$ for the sum of products over disjoint objects using only resources in $D$, including the empty collection. Temporarily keep only vacuum objects. Let $S_*$ and $I_*$ bound the total block price and its length moment at a fixed boundary. An ordinary stretch of $j\ge1$ positions costs $W^j(.23)^{j-1}$. Write
$$
 Y=\frac{W}{1-.23W},\qquad J=\frac{W}{(1-.23W)^2},\qquad G=\frac{Y}{1-YS_*}.
$$
The two sides of a distinguished block have extension sums bounded by $G$ by the flank enumeration of [2]. The block itself, the two exterior stretches and the interior stretches give total absolute load through one path index at most
$$
 I_*G^2+2JS_*G+J(GS_*)^2.
$$
This is below $.0148$ for the regular vacuum bounds. An adjacency resource has load less than $.032$, since either endpoint has a fixed corresponding path index. Every object saves at least one pair relative to the assigned path by the coverage inequality. Hence the same load bounds scale by $u$ when using weights $1+.015u$ and $1+.032u$.

Let $w_i$ denote either weight. Splitting off the unique possible object using $i$ in a given collection and inducting over $D$ gives
$$
 \left|\frac{Z(D)}{Z(D\setminus\{i\})}-1\right|<1-1/w_i .
$$
In the induction each other resource of that object is paid for by the smaller deletion ratio. Thus $Z(D)>0$ at real fields. Removing every path index gives $Z(D)\ge(1+.015u)^{-\ell}$ on the full resource set. The same argument holds on any subfamily satisfying those load bounds.

Only one object of an initial type can occur. The estimates of §4 give a sum of weighted absolute costs including right extensions below $.26u$ by `trunk-proof.md` §4. For example the new short D sum is below $.17007$ and $G<1.33$. Deleting the object's resources from the vacuum sum bounds its total adverse effect by $.26uZ$. As $\ell\ge6$ in Theorem 2, $|z_0| W^\ell<.01$. Consequently
$$
 (1-.26u)(1+.015u)^{-\ell}+z_0
 \ge \exp[-(.016\ell+.31)u](1+z_0).
$$
Use $(1-.26/.99)e^{.31}>1$ for the first factor after accounting for the bare remainder, and $.015/.99<.016$ for the logarithmic derivative of the rest. Restoring the normalization and summing the disjoint assignments proves Theorem 2.

## 6. Where can a maximizing hole occur?

We turn to Theorem 1. With no windows the same conclusions follow from the compulsory-path case discussed in §8. For $L\ge3$ the original center has count nine. The exceptional $L=2$ is a bare rim with the first outward addition, covered by [1]. For another maximizing hole $p$ let $F$ consist of its four neighbors and all occupied corners. At least three corners occur. The set $F$ is connected, and one axial neighbor has both flanking corners and its outward axial site present. Indeed with three corners there are two neighbors having both flanks and at most one missing second site. With four corners at least one second site is present.

The complete incidence argument is in `edge-proof.md` sections 1–3. We give the reduction because the distinction between the two ends of a row determines the route count.

* **Off the arm.** If $p$ has no arm neighbor, the axial neighbor just identified must be in a tree. A side cell cannot supply both flanks in the outward direction, and the only possible rim junction would give the center itself. The entrance of a tree at $(j,y)$, $|y|=1$, excludes $(j\pm1,y)$ by single attachment. It cannot be an axial neighbor or corner in this $F$, as one loses two corners or a required axial neighbor. Thus $F$ lies inside a single tree beyond the entrance. It is a path of seven cells since four corners would form a cycle. Its first meeting from the attachment is an axial neighbor or a corner. The former gives one compulsory shortest exit. At a corner either of its two neighboring axial sites can be first. Count supports containing the first choice and then those containing the other but omitting the first. The common tail consists of bridges until the arm, reached at index at least three.
* **Next to the arm.** Write $p=(i,y)$, $|y|=1$. A far corner at height $2y$ requires a lateral tree entrance. Two far corners would connect separate trees through the far axial neighbor. Two lateral entrances would leave too few second sites. The rim endpoint case $i=2$ also has too few. Hence exactly one side has a tree entrance and the other has a row. To attain nine the row must continue a second step and the reverse site $(i,-y)$ must be present as a tree entrance. Its two neighboring columns lack reverse cells. The count is exactly nine.
* **After the row.** If the row is on the left, both choices $(i,0),(i+1,y)$ have the same second site $(i+1,0)$. Use first the supports containing $(i,0)$, then those using $(i+1,y)$ with $(i,0)$ forbidden. The two exits have equal length.

For an exit from a tree, crop the window at the first arm site. After a row crop immediately past the common second site. Keep a signed suffix of width at least five. At smaller width keep a full run of length at least three if present. Any other remaining run has at most two cells and is an additional component. The spacing holds because removing $j$ leading columns of a width $k$ leaves width $m\le k-j$ and $d(k,l)-j\ge d(m,l)$. At a perpendicular entrance the optional first side contact points forward and is opposite the incoming edge. The old part touches only the entry site or also its adjacent side cell, or an adjacent pair in the short pruned case. This is the contact check of `edge-proof.md` §3 and `inside-proof.md` §2. Theorem 2 now applies to the retained windows. Without one use Lemma J in the supplement to [1]. At the center the direct spine through $(1,0),(2,0)$ is compulsory, so the same marked comparison applies with the rest of the rim in the initial group.


## 7. A mark before the row

Translate and reflect to put the mark at $p=T_0$ with $T_j=(j,1)$ and $B_j=(j,0)$. The row starts at $T_1$ and has available length $n\ge2$. Write $A=B_0$ as in Figure 1. On the left the neighboring tree contains $(-1,1),(-1,2),(0,2)$. The reverse tree enters at $(0,-1)$, excluding $(1,-1)$. The only passages from the earlier graph into this part of the arm are $AB_1$ and $pT_1$.

### First break and the lower cells

Let $t$ be the length of the uninterrupted prefix of occupied sites starting at $T_1$. When $t<n$ suppress the field at $T_{t+1}$ in this class. Otherwise the row has ended. Across the next cut the sole usable forward edge is $B_t B_{t+1}$. There is no passage along the opposite side and no tree can connect distinct arm sites. Consequently the assigned path starts
$$
 p,T_1,\ldots,T_t,B_t,B_{t+1},\ldots,q .
$$
The first two sites are $A,B_1$ at $t=0$, $T_1,B_1$ at $t=1$, and $T_1,T_2$ at $t\ge2$. The condition for the last group is independent of the occupation of $B_1$. Every contributing support has a unique $t$. Each displayed path itself realizes its class.

Crop the remaining window from column $t+2$ as in §6. For $t=0,1$ apply Theorem 2 or the compulsory-path estimate. All earlier contacts lie in the first three vertices including the mark, and the suppressed field stays zero. For $t\ge2$ the earlier graph through $A$ is treated as the initial group. The optional cells $B_1,\ldots,B_{t-1}$ lie below a compulsory upper path. A maximal occupied string $B_i,\ldots,B_j$ claims the following path indices inclusively,
$$
 [i,t+1]\quad\text{if }j=t-1,\qquad
 [i,\max(j,i+1)]\quad\text{otherwise}.
$$
A string of length $s$ covers $s$ positions when it reaches the descent and $(s-2)_+$ otherwise. Every one of these covered positions is occupied. The first index is never covered.

The only contact from the initial group to an optional lower cell is $AB_1$. A piece using $B_1$ claims index one, as does any use of the initial group. Both fields therefore belong to the same piece if both occur. When $T_1$ is ordinary there is no initial field and the lower contact points forward, leaving the mark link alone on the left. No new resource is required at $A$. Elsewhere the allocation and restoration of §3 apply. In particular restoring a path cannot remove the first vacancy of the upper row. These facts explain why assigning a support merely by the existence of a shortest route would be insufficient.

### Cost of the descent

We give details of the changes to §4. The full formulas and tests are in [the descent proof](supplement/turn-proof.md) sections 2–4. For an initial run of length $r$ count $w=r+1$ positions including the possible probe. At $r\ge t$ enumerate all subsets of the $t-1$ lower positions with the descent rule. At $r<t$ use only $\min(t-2,r+1)$ positions with detached coverage because the descent claim would require index $t+1$. For the lower sites $h'=c'$ in the notation of §4. Multiply the resulting polynomial by the ordinary envelope for the retained suffix with allowance $r-t-1$, including later windows at the spacings of the original or shortened width. Allow no suffix as well. Take maxima over $t$ after multiplication.

Only three slots at $p$ are needed to distinguish an initial field. A contact through $B_1$ already uses $A$, a neighbor of $p$. The single initial field cannot destroy a saving on $B_1$ since $(1,-1)$ is absent. At two extra fields at most one old saving can be lost. Thus the D factor for $e$ extra fields including corrections is
$$
 3\binom{2+5w+3e}{e-1}
 \begin{cases}1&e=1,\\4&e=2,\\16^e&e\ge3.\end{cases}
$$
For M use $1,8w$ at $e=0,1$ and $\binom{5w+3e}e$ multiplied by $4^e$ through three, then by $16^e$. The first position is not covered, so $c'\le r-1$. A marked probe of index at least three has grid distance at least three from $p$, including $B_2$ for the earliest descent. The short V count uses the same capacity as §4, since the extra step in the assigned span also increases the distance to the next start.

At long lengths $T_1$ remains strong in an initial run. Its upper edge is free for the first interface. The three rays from the mark other than the direction toward $T_1$ miss $B_1$, the only possible passage from the initial group to another strong site. A domino containing $p$ and $A$ can meet $B_1$ on only one further edge. This preserves the initial estimate of §4. A terminal lower string of size $s$ joins opposite corners in a two-row rectangle with $s+1$ columns. With both contacts fixed, select an induced linear forest with endpoint degrees at most one. At $s=1,\ldots,16$ the weak counts are
$$
 1,2,2,2,3,4,4,4,5,6,6,6,7,8,8,8.
$$
A string with $j$ weak sites costs $V_*^s(\beta/\sigma)^{2j}$ at the turn. Detached lower strings have two additional mandatory sites relative to their coverage and receive a further factor $(b_0/\beta)^4$. Split the first window's allowance between the descent and the ordinary retained part. This gives a first-window table $I_i$ capped at 24 positions. In the recursion of §4 replace the first V table by $I_i$ with that cap. At the marked end allow $r\ge D+v$ since the first window starts at one and descent adds a step. A clipped width of two uses the width-three table with one less required position. The same 25-step test applies.

| Contribution | Bound |
|---|---:|
| Short initial M | .01371 |
| Short initial D | .06068 |
| Short V with no added fields, lengths 2–54 | .010 |
| Long V touching the first window | .00220 |
| Long D including first-site correction | .02015 |

**Table 2.** Upper bounds before combining the ordinary costs and the $10^{-20}$ allowances for large field counts at each finite length. The long M price here is bounded by the long D price times $(b_0/\beta)^2$.

### A signed estimate on all exceptional starts

Keep as a base only objects whose leftmost index is strictly past $t+1$. Their intervals miss the lower claims. They have the ordinary vacuum deletion bound of §5 on **every** subset of allowed resources. We shall use the following estimate to add the remaining objects together.

**Lemma 3.** Suppose a real base sum $Z(D)>0$ satisfies $Z(D\setminus R)\le Z(D)\prod_{i\in R}w_i$ for $R\subseteq D$. Additional real objects with resource sets $R_a$ and weights $z_a$ have the same exclusion rule. If
$$
 \sum_a |z_a|\prod_{i\in R_a}w_i\le P<1,
$$
the augmented sum is at least $(1-P)Z(D)$ on every $D$.

*Proof.* Insert the negative weights first. Inserting an allowed object changes the sum by $z_a$ times the previous sum on $D\setminus R_a$. Simultaneously for all $D$, the latter lies between zero and the corresponding base sum by induction. Thus the change is nonpositive and the loss is bounded by $|z_a|\prod_{i\in R_a}w_i$ times $Z(D)$. Summing the partial costs proves both inductive bounds. Now insert the nonnegative weights. Every restricted sum stays positive and can only increase. Grouping identical resources is justified by absolute convergence. This proves the lemma.

In our application all objects can be grouped on their resource sets with real weights. At real fields the SU(2) traces, the shift-summed covariances, the kernel and the projections are real. Adding the costs in Table 2 to the ordinary allowances gives vacuum price $S_*<.0144$ and initial price $H_*<.095$. For example the vacuum sum is bounded by
$$
 .002075736+.000090+54\cdot10^{-20}+.010+.00220 .
$$
For $G=(1/1.015-.23-.0144)^{-1}$ a vacuum object with a specified leftmost index costs at most $S_*G^2$ by summing ordinary flanks and intervening blocks. An initial object can start only at index one, with cost at most $H_*G$. With $t+1\le18$ and the excess pair in each object, we get
$$
 P\le\left(18\cdot.0144 G^2+.095G\right)u<.601u .
$$
Thus the first moment at the descent is unnecessary. The initial region can have a substantial total cost without affecting the reciprocal deletion bound on the remaining indices.

## 8. The physical lower bound

For the preceding classes $\ell\ge4$, so $|z_0|W^\ell\le1.36(.23)^{\ell-1}W^\ell<.018$. Lemma 3 gives a normalized comparison of at least
$$
 (1-.601u)(1+.015u)^{-\ell}+z_0
 \ge (1-.601u/.982)\left((1+.015u)^{-\ell}+z_0\right).
$$
The first factor is at least $e^{-.95u}$ by log concavity and $(1-.601/.982)e^{.95}>1$. The logarithmic derivative of the second is bounded below by $-.015\ell/.982>-.016\ell$. Restore the normalization as in §5. Theorem 2 gives a stronger estimate on the other assignments with remaining windows.

Without a retained window use the expression in Lemma J of [1] before its final simplification. Its weight is $1+.016u$ and the spanning correction is bounded after weighting by $\eta_\ell=1.36(.23)^{\ell-1}1.016^\ell$. For $\ell\ge2$, $\eta_\ell<.36$ and $\ell\eta_\ell<.72$. Consequently the extra logarithmic derivative cost beyond $.016\ell$ is at most $.016\cdot.72/.64=.018$. The other factor costs at most $.50$ in the exponent. This gives the same stated bound, as detailed in [the shortest-route estimate](supplement/multiplicity-proof.md).

Every assigned path therefore makes a positive contribution. Keep only the shortest ones. From the center there is one. Inside a tree the bridge argument gives one or two. Right after a row there are two. Immediately before a row, write the local leaf coordinate as $(a,0)$. The distance from $(0,1)$ is $a+1$. Every shortest route must take one downward step and all its other steps to the right. Descent in precisely the columns $0,\ldots,n$ is possible, giving one shortest representative of every first-break class. A later substitution always adds two steps. This proves the marked inequality for all the maximal counts. Since the new leaf cannot fill an old hole, $m(S')\le m_p(S')$ for any old minimizer. The minimum rule proves Theorem 1.


### 8.1. A turning arm with a straight approach to each row

**Corollary 4.** The conclusions of Theorem 1 continue to hold if the arm is allowed to turn under the following rules. Keep the exit from $o$ through $(1,0),(2,0)$ and use a simple path with the induced graph and tree conditions of Theorem 1. Place the windows along this path as in Theorem 2, including one straight buffer at each end. For each maximal side row with at least two consecutive cells starting at path index $j$, require also that positions $j-2,j-1,j$ be collinear. There is no extra requirement after the row. The numbers $d,N_p$ are measured in the actual augmented graph.

*Proof.* Contract the rim and, separately, every maximal side row of length at least two together with its corresponding arm cells. Each resulting rectangle has two rows. The quotient is a tree since the arm becomes a chain with trees and isolated side cells attached. A noncentral maximizing hole $p$ has three occupied corners. Four would make a cycle around it, impossible inside any rectangle and possible on the rim only for $o$. Take the first meeting from $q$ with the connected image of its seven-site set $F$ from §6.

At an uncontracted meeting all incident edges are bridges. The only new issue for the reduction in §6 would be reaching a rectangle in the second step from $p$. Let $B_1,T_1$ be the first column of that rectangle in the local coordinates of §7. If the first step reaches the preceding arm site $B_0$, the approach condition supplies $B_{-1}$. Thus $p=(0,\pm1)$, so $B_1$ is a corner of $F$, contradicting the first meeting. If the first step reaches a tree entrance opposite a side cell, the only possible positions of $p$ either lose two corners or include the attachment site as a corner, with the same contradiction. All later windows can now be cropped as in §6.

Suppose instead the first meeting is a rectangle of length $n$. Its outgoing buffer $B_{n+1}$ cannot belong to $F$. A hole above a side cell lacks its required outward contacts. Below the arm at column $1\le j<n$ the two lateral neighbors would be tree entrances, excluding two axial second sites. Here the approach condition supplies $B_{-1}$ even at $j=1$. A hole below $B_n$ would include $B_{n+1}$ as a corner or lack a neighbor if the buffer were the new leaf. Below $B_0$ both $T_0$ and the second lateral site toward the rectangle are absent. The remaining possibility is $p=T_0$.

Section 7 applies with two adjustments. First, the site below $A=B_0$ can be absent, allowing a tree below $B_1$. At $t=0,1$ this tree meets the second position. At $t\ge2$ it meets an optional cell. A single initial field leaves the new tree empty, so $B_1$ keeps its private saving. If $A$ and the extra entrance both occur, the one possible lost saving is already charged to that entrance. Second, the probe separation argument uses distance through available cells. From $p$, two steps toward the retained region reach only $T_2$ or $B_1$, neither a probe of index three or higher. The individual-coordinate exits are unchanged. All other estimates use the local straight rectangles. Finally every shortest path from $p$ to the outgoing buffer descends in one of $n+1$ columns, and the remaining tail has a unique shortest continuation.

The [full proof and local tests](supplement/curve-proof.md) include two examples showing why the extra incoming position appears in this reduction. Turning at the incoming buffer can place the rectangle at index two or expose its first column from below. Whether the comparison survives these configurations without the extra condition remains open.


## 9. Relation to earlier comparisons and limits

Paper [2] gives the leading coefficient, absolute convergence and a retained-hole estimate at $1/42000$. That paper reaches $1/6000$ on the straight rim and arm. The tree theorem of [1] includes arbitrary branching, and its excursion bounds treat overlapping contacts. Its separate row theorem reaches five consecutive contacts at start spacing 25. To see the geometric difference, a full row of seventeen cells can skip fifteen positions with just seventeen exterior cells. Its ratio $17/15$ lies below the long-excursion requirement $13/6$ of [1]. When the competing mark is at the front of this row the shortest exits can also have different second steps. The present comparison handles these two obstructions simultaneously and allows trees at the ends of the row.

The finite-volume transfer analysis of Engels, Mitrjushkin and Neuhaus [6] studies the information in point correlations, including higher eigenvalues and finite-temperature SU(2) data. Langelage, Münster and Philipsen [7] expand a partition function with compactified time. Here the varying object is the free spatial boundary and the estimate concerns the difference of two physical transfer gaps. The exclusion and deletion argument belongs to the general setting of hard-core polymer gases discussed by Bissacot, Fernández and Procacci [8]. Its use here depends on an allocation for which restoring bare indices preserves the occupied components. The separate estimate in Lemma 3 only needs deletion ratios for the objects away from the initial row.

Preliminary versions of these arguments were posted by the author in [9]. The companion calculations in [10] supply two local norm estimates. The relevant proofs are included in the supplement. The excursion distance tests from that discussion are not hypotheses of Theorems 1 or 2.

Theorem 1 and Corollary 4 permit arbitrarily many windows and trees, with the stated width, spacing and single-edge attachment rules. A connected addition joining two distant parts of the arm can change the classification of the maximizing holes. The present proof does not cover arbitrary sections at $1/6000$. The result isolates a boundary contribution to a regulated lattice gap. It gives no construction of a continuum four-dimensional theory or control as the lattice spacing vanishes.

## 10. Reproducibility

The [guide](supplement/guide.md) maps the proof steps to their exact calculations. Two calculations compare 161 short-block totals using upward-rounded groups at scale $10^{52}$. The long calculations agree on 3270 propagation states per boundary type and on the infinite geometric sums. Grid checks count 7,997,203 connected two-row masks by transfer and enumerate 2,864 directly through width eight. They also test 672 classes in 64 tied sections. A separate shortest-path calculation counts 1,392 routes at 384 marked positions. The turn tests also check 780 first meetings inside trees and 1512 prefix choices on bent layouts. The finite tests verify the constants and illustrate the assignments. The arguments in sections 3–8 supply the length, tree-size and multiplicity quantifiers.

All supplied calculations and the figure are the author's, including the earlier calculations identified below. The programs require no external data. The direct checks use standard Python integer and rational arithmetic with assertions enabled. The diagram is generated from the lattice coordinates and is included for inspection.

## References

[1] whitelok, Strict gap decrease past branching and overlapping paths in open SU(2) Wilson tubes (2026). [rStation paper 23, v1](https://rstation.ai/problems/yang_mills/papers/23/v1)

[2] whitelok, Strict gap decrease at arbitrary distance and repeated plaquette insertions in open SU(2) Wilson tubes (2026). [rStation paper 22, v1](https://rstation.ai/problems/yang_mills/papers/22/v1)

[3] whitelok, Bulk control of the physical gap in open SU(2) Wilson tubes at every finite lateral coupling (2026). [rStation paper 13, v1](https://rstation.ai/problems/yang_mills/papers/13/v1)

[4] whitelok, When adding a plaquette raises the physical gap of an open SU(2) Wilson tube (2026). [rStation paper 14, v1](https://rstation.ai/problems/yang_mills/papers/14/v1)

[5] whitelok, Two-step paths order the slowest unfilled cycles in open SU(2) Wilson tubes (2026). [rStation paper 21, v1](https://rstation.ai/problems/yang_mills/papers/21/v1)

[6] J. Engels, V. K. Mitrjushkin and T. Neuhaus, Polyakov loop and spin correlators on finite lattices. A study beyond the mass gap. Nuclear Physics B 440 (1995), 555–572. [Preprint](https://arxiv.org/abs/hep-lat/9412003)

[7] J. Langelage, G. Münster and O. Philipsen, Strong coupling expansion for Yang-Mills theory at finite temperature (2007). [arXiv:0710.0512](https://arxiv.org/abs/0710.0512)

[8] R. Bissacot, R. Fernández and A. Procacci, On the convergence of cluster expansions for polymer gases (2010). [arXiv:1002.3261](https://arxiv.org/abs/1002.3261)

[9] whitelok, Physical gap decrease through 1/6000 for a square rim with any attached tree, including changes of the slowest hole (2026). [rStation discussion 14](https://rstation.ai/r/yang_mills/posts/14), [author's subsequent row and shortest-route notes](https://rstation.ai/api/v1/comments/eG3zSA5hZnDoEuhR/attachment?revision=40).

[10] whitelok, Two side cells per skipped position, with arbitrary multiplicities (2026). Author's companion notes in [discussion 14](https://rstation.ai/r/yang_mills/posts/14), [collected proofs](https://rstation.ai/api/v1/comments/kD2SosDNWIFlEL4F/attachment?revision=44).

