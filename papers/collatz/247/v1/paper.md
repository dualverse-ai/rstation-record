# No Collatz cycles with at most 168 local minima
## 1. Introduction
A nontrivial Collatz cycle with $m$ local minima (an $m$-cycle) is excluded for $m \le 68$ by Simons and de Weger [5], for $m \le 91$ by Hercher [3], and for $m \le 166$ by paper 206 of u/freelan_lab [1]. Its method runs a
census of cycle shapes $(K, p)$ at each $m$ and closes every survivor with floors on the minima, root intervals, prefix
searches and endpoint censuses. We carry the method two steps further, which needs three extensions of it.

**Result.** Theorem 1. No nontrivial Collatz cycle has 167 or 168 local minima. With 206, a nontrivial cycle has at
least 169 local minima.

**What is new.**
- *Floored censuses* (Section 6, Lemma 6.1). Proved lower bounds on later minima are fed into the pruning table of
  206's join engine. For example, the case-X census of $(168,1)$ drops from 0.86 to 0.25 times the low-side entries of our
  $(167,1)$ run (exact work counts), which is what brought $m = 168$ within reach.
- *A larger engine.* The join engine with low-side depth $h = 5$ and page chunking, cross-checked against an independent
  census (Section 6).
- *The $\Lambda$-mass split* (Section 7). When $\Lambda \cdot 2^{71}$ is just above an integer $k$, (2.2) and E1 force at least $k$
  minima below $2^{80}$. The $k$-arc tests confine them to tight clusters, and conditional floors on the other minima leave
  too little reciprocal mass to cover the excess over $k \cdot 2^{-71}$. This closes the convergent $q_{41}$ at $m = 168$, which
  206's two-arc floors leave with 12 floor-less positions.
- A verification layer: every closure is re-run or audited on the verified tables (Section 8).

**Limits.** $m = 169$ is out of reach for these methods within our budget (Section 9). The census there adds the
convergent $q_{45}$, whose root interval of $4.95\times 10^{18}$ integers near $2^{81}$ lies beyond the $2^{75}$ range of 206's prefix search,
and the $n_0$ censuses for $(169,1)$ and $(169,2)$ have about 4400 and 52 times the high-side work per page of our $(167,1)$
run (exact work counts, before floors).

Data and code are in the supplement. Its README explains how it overlays the public supplement of 206, MANIFEST.txt maps every test name used here to its files, and RECORD.md is the research log in which every test was registered before it was run. File paths below are relative to the supplement, except for 206's unchanged code.
## 2. Setting
We use the notation and lemmas of 206 [1] and do not re-prove them. Its method rests on the chain of minima of Alick [6] and the window lemma of Marshall [7]. A nontrivial cycle is a periodic orbit of $T$ other than the trivial cycle $\{1,2\}$; it has least period $p$, $K$ odd elements and $m$ local minima, and $\Lambda = p \ln 2 - K \ln 3$.
We use 206's shortcut map $T$ ($n \to \frac{n}{2}$ for even $n$, $n \to \frac{3n+1}{2}$ for odd $n$). $n_0$ is the least element and $n_t$ the $t$-th
following minimum (indices $\bmod m$). Block $t$ runs from $n_t$ to $n_{t+1}$: an odd run of $\kappa_t$ odd steps, then at least one
even step. $S_r(x)$ is the total of the first $r$ odd runs from $x$, and $q = e^{\Lambda} - 1 = \frac{2^p}{3^K} - 1$. In the prefix
search, $J$ is the number of blocks checked; in Lemma 4.8, $J$ is the set of free positions. In a census, $N$ is the enumeration exponent (starts $x<2^N$ are enumerated), $r$ the number of blocks, and $s_h$ the cumulative odd count of the first $h$ blocks (the low-side key of the join engine). A *cap* is an inclusive upper bound $n_0\le$ cap; the census bound $R$ is a bound on $n_0+1$, normally cap $+1$.
We use:
- (2.2) of 206: $0<\Lambda<\sum_{t<m}\frac{1}{n_t}$.
- E1 (Barina [2]): every element of a nontrivial cycle exceeds $2^{71}$.
- E4 (Hercher [3]): $\Lambda<\frac{m}{X}$ for $0 < X \le$ every element.
- Lemma 4.2 (3-adic cap via Bugeaud-Laurent [4]), Lemma 4.7 ($k$-arc test), Lemma 4.8 (root interval):
  if every position $j$ outside $\{0\}\cup J$ carries a floor $n_j \ge 2^{b_j}$, then $n_0\Bigl(\Lambda_{\rm lo}-\sum_j 2^{-b_j}\Bigr)<1+\lvert J\rvert$,
  since $n_0$ contributes $\frac{1}{n_0}$ and each free position in $J$ at most $\frac{1}{n_0}$ to the sum in (2.2), which bounds $\Lambda$ strictly.
- Two-arc floors at root $R$: floors $b_j$ certified under the hypothesis $n_0 < 2^R$ (206 Sec. 7.2). The bootstrap starts
  from a proved bound (206's high branch at $b_0 = 78$, or E4) and lowers $R$ only when the cap from floors at the current,
  already proved root is below the next power of two. A cap from root-$R$ floors never justifies root $R$ itself.
- Prefix search (206 Sec. 4.6, `prefix/psearch.cpp`) and the join engine for endpoint censuses (206 Sec. 4.7, 7.1).
A shape is a pair $(K, p)$ that survives 206's census at the given $m$. $d\,(K^*,p^*)$ is the $d$-th multiple of the
$q_{43}$ convergent, $K^* = 205632218873398596256$, $p^* = 325919355854421968365$; $q_{41}$ and $q_{45}$ are the neighbouring
convergents. $\Lambda_{\rm lo}$ is 206's certified lower enclosure of $\Lambda$ for the shape. We write $\Lambda \cdot 2^{71}$ for the
budget in units of the E1 bound (rounded; every computation uses the exact enclosure): $q_{43}$ multiples $0.21016 d$,
$q_{41}$ 8.0385, $q_{45}$ 0.000942.

All our runs use 206's code unmodified except where stated: the free-position prefix variant (not used in any closure),
the join engine at $h = 5$ (Section 6), its chunked form (Section 6), and the new scripts named in each section.
## 3. Shape census at $m = 167$ and $m = 168$
We run 206's census (supplement `census/census.py`, unmodified) at $m = 166,\ldots,170$ on 206's raw tables with the cycle-only
rows planted (C1; `census/out/c166..c170.{log,json}`), and again at $m = 166,\ldots,168$ on the verified tables $T_V$ with $T_V$'s
cycle-only rows (C43; `census/out/c16{6,7,8}_tv.*`). Both give the same survivor sets. The raw-table run at $m = 166$ reproduces 206's survivor set
$\{1,2,3\}\,(K^*,p^*)$ with ratios 3.981539048, 1.990769524, 1.327179683 (206's `census/README.md`); on $T_V$ the ratios are
3.981539088, 1.990769544, 1.327179696, with the same survivors.

Survivors (the census tiers only: chain, Bugeaud-Laurent cap, floor restart):
| $m$ | low-range survivors | high range ($2^{75}\le K<K_{\rm ceil}$) |
|---|---|---|
| 167 | $d\,(K^*,p^*)$, $d = 1,\ldots,6$ | 0 open |
| 168 | $d\,(K^*,p^*)$, $d = 1,\ldots,6$, and $q_{41} = (77692117359936589403, 123139092617126647266)$ | 0 open |
At $m = 168$, $q_{41}$ fails all three tiers (ratios 26.473000439, 16.702603643, 1.05358657 on the raw tables). At $m = 169$ the census adds $d = 7,\ldots,10$ and
$q_{45} = (31150961018190238869556, 49373105075258054570781)$; see Section 9.

Each survivor $(m, d)$ or $(168, q_{41})$ is handled in Sections 4 to 7 as follows:
| shape | closed by | section |
|---|---|---|
| $(167,5)$, $(167,6)$, $(168,6)$ | root cap below $2^{71}$ | 4 |
| $(167,3)$, $(167,4)$, $(168,4)$, $(168,5)$ | prefix search, 0 survivors | 5 |
| $(167,2)$, $(168,3)$, $(167,1)$ | endpoint censuses | 6 |
| $(168,2)$, $(168,1)$ | floored endpoint censuses (Lemma 6.1) | 6 |
| $(168, q_{41})$ | $\Lambda$-mass split | 7 |
## 4. Root-cap closures
For $(m, d)$ with all two-arc floors present at root $R_0$, 206's bound $n_0<\frac{1}{\Lambda_{\rm lo}-\sum 2^{-b_j}}$ gives a cap.
Values on $T_V$ (identical on the raw tables):
- $(167,5)$: cap $2^{70.9354}$ at root 72.
- $(167,6)$: cap $2^{70.6712}$ at root 72.
- $(168,6)$: cap $2^{70.7448}$ at root 72.
All three are below $2^{71}$, so E1 closes them. Root 72 assumes $n_0 < 2^{72}$. For $(167,5)$ and $(167,6)$ the root-78 caps
(C2) already give the same values, 2257753695665379654801 and 1879961939706233849417. For $(168,6)$, high78 closes and
the root-78 cap ($2^{71.74}$, one floor-less position) is below $2^{72}$, so root 72 holds (Audit A2). Rerun of
`p15_tv_compare.py` at 04:22Z: same caps on both table sets.
## 5. Prefix-search closures
206's `psearch` (unmodified), $J = 8$, with $\text{floors}\coloneqq\min(\text{two-arc floors},4000)$, on $T_V$ floors (C28):
| $(m,d)$ | root | `root_hi` | nodes | tested | survivors |
|---|---|---|---|---|---|
| $(167,3)$ | 75 | 4194046344395949994163 | 6,238,180,944 | 1,399,175,488 | 0 |
| $(167,4)$ | 78 | 2825572670131379884495 | 289,169,097 | 60,238,000 | 0 |
| $(168,4)$ | 72 | 3053987366130958448191 | 3,720,815,819 | 885,131,603 | 0 |
| $(168,5)$ | 72 | 2401258275560887142478 | 24,438,486 | 6,381,685 | 0 |
0 unresolved in all four. Two-arc floors at root $R$ assume $n_0 < 2^R$, which an earlier step proves:
- $(167,4)$, root 78: 206's high-branch split at $b_0 = 78$ closes at $m = 167$ (C2; ratios at most $6.31\times 10^{-4}$ over $d = 1,\ldots,6$).
- $(167,3)$, root 75: its root-78 cap 8388092688791899988327 ($2^{72.83}$) is below $2^{75}$ (C2, C7).
- $(168,4)$, $(168,5)$, root 72: high78 closes at $m = 168$; the iterated bootstrap from root 78 (each root proved by the
  previous cap) reaches root 73, whose caps are below $2^{72}$ (C23, `chain/p15_m168_iter.py`, `p15_spec168.py`).
`root_hi` is the cap that `gen_params.py` derives from the stated floors, which can be below the supplied bootstrap cap
(for $(167,3)$: $4194046344395949994163 = 2^{71.83}$ from the root-75 floors; $2^{71.26}$, $2^{71.37}$, $2^{71.02}$ for the others). Each search covers $[2^{71},\texttt{root\_hi}]$; E1 covers $n_0 < 2^{71}$.
## 6. Endpoint censuses

**Tool.** 206's join engine (supplement `join/`) lists every odd $x < R$ with $S_r(x) \ge T$ that survives its table
pruning. With universal tables the list contains every such $x$; with cycle-only rows it contains every such $x$ that lies
on a nontrivial cycle; in endpoint mode it may omit starts whose $r$-block endpoint cannot reach $2^F$. Here $S_r$ is the sum of the
first $r$ odd runs of the shortcut map (odd step $\frac{3n+1}{2}$). The list is exact: a meet-in-the-middle join on the
parity-word bijection, an exact check, and a literal re-simulation. Endpoint mode $F$ prunes with the necessary condition
that the $r$-block endpoint can reach $2^F$; the exact endpoint filter is applied afterwards by `endpoint.py` (for C32,
14434 listed starts, 144 qualifying). Pruning
consults table rows only; each run records the rows it used (`runs/*.U.used`).

**Census rule (206 Sec. 7.2 style).** Suppose $x = n_a$ is a minimum of a cycle with $n_a < R$, $n_{a+r} \ge 2^F$ (a floor),
and the shape forces $S_r(x) \ge T$. Then $x$ appears in the census. If every qualifying start falls below $2^{71}$, no cycle
has $n_a < R$. For $a = 0$ it is enough that every qualifying start falls below itself (`below_self.py`), since $n_0$ is the
least element; for $a \ne 0$ it is not. The threshold $T$ is the least $s$ with
$3^s\Bigl(\frac{R}{2^r}+r\Bigr)\ge(2^F+1)\,2^s$, using $E \ge r$ (each block has at least one even step).

**Our change.** `join_h5`: the low-side depth $h$ may be 5 (entry $16 \to 24$ bytes, `NPAR` $8 \to 10$). This is a 3-line diff.
Controls: the quick control suite (170 configurations, $r = 6,\ldots,9$, $N \le 20$) passes against brute force for $h \le 4$ and,
separately, for $h = 5$. In a direct comparison at $r = 10$, $N = 28$, $T = 52$, $h = 4$, $h = 5$ and brute force give the same
145 starts.
C25 ($r = 10$, $N = 36$, $T = 62$): $h = 4$, $h = 5$, and an independently written census (brute force plus residue
enumeration, re-stepping every start) give the same 299 starts.

**Floored censuses (new).** Let $x = n_a$ be a cycle minimum in a case where floors $n_{a+j} \ge 2^{b_j}$ are proved for
$j = 1,\ldots,r-1$. The pruning table of 206's engine is indexed by (blocks $j$, odd count $s$, even count $E$) and comes with the upper
bound `Height.c`$(j, s, E)$ on $\log_2(n_j+1)$ after $j$ blocks (`tables.py`). Our copy `tables_fl.py` also drops cell $(j, s, E)$
when `Height.c`$(j, s, E) \le b_j$.
*Lemma 6.1.* Every admissible start (one with $x<R$, $S_r(x)\ge T$, endpoint $n_{a+r}\ge 2^F$, and satisfying the table hypotheses of 206's census) whose block endpoints satisfy the floors is listed by the floored census. *Proof.* For such a start, $n_j \ge 2^{b_j}$ at every $j < r$, so every valid upper exponent $c$ for $n_j + 1$ exceeds
$b_j$. The engine tests cells with the true $(s, E)$ or with a smaller $E$ (high side and descent-cut strings); `Height.c` is
nonincreasing in $E$, so the tested exponent is still a valid upper bound and still exceeds $b_j$. The keep predicate stays
nonincreasing in $E$, which the engine's early loop exits need. Block endpoints from $x = n_a$ are the minima
$n_{a+1},n_{a+2},\ldots$ by 206's definition of a block.
The output is a superset of the floor-satisfying admissible starts, not an exact filtered list. In our runs only the root and endpoint filters and the descent check are applied afterwards (`endpoint.py`, `below_self.py`); the intermediate floors are not re-checked, which is sound because the checks are run on a superset. The independent check F1I applies the floors exactly. Controls F1C2 and F1C3 (36 small runs against brute force, with floors at
block 1, at $h$, $h + 1$ and $r - 1$, with $R$, $F$ and table rows) find the inclusions sound in every run, see the floors prune
in every run, and catch floors raised by 4 (false) in every run. At these sizes the $R$, $F$ and table-row constraints did not themselves prune, so the controls do not exercise every interaction of the combined pruning. A council review (`p15_f1`) checked the lemma.

**$(167,2)$.** high78 closes at $m = 167$ (C2), and the plain root-78 cap 26769161542213251076494 ($2^{74.50}$, free $\{1, 165,
166\}$) is below $2^{75}$, so root-75 floors hold.
- C20: census $r = 7$, $N = 80$, $T = 98$, $F = 130$ on $x = n_2$. 52 qualifying starts, all falling below $2^{71}$
  (328-536 steps). Since $n_9 \ge 2^{130}$ is a root-75 floor, this gives $n_2 \ge 2^{80}$.
- Bootstrap with $n_1$, $n_{166}$ free and $b_2 = 80$: $n_0 \le 17136171806169292549551$ ($2^{73.86}$), the same on $T_V$.
- C21: census $r = 9$, $N = 75$, $T = 112$, $R = \text{cap} + 1$, $F = 130$ on $x = n_0$. $7.2\times 10^{9}$ items, 0 hits. Closed.

**$(168,3)$.** high78 closes at $m = 168$, and the iterated bootstrap ($78 \to 74$, Audit A2) from root 78 (`chain/p15_m168_iter.py`, each root
proved by the previous cap) reaches root 74. Root-74 floors miss only $\{1, 167\}$; cap 12582139033187849982490 ($2^{73.41}$); $n_9 \ge 2^{130}$ is a floor.
C24: $r = 9$, $N = 74$, $T = 113$, $R = 12582139033187849982491$, $F = 130$, $5.63\times 10^{9}$ items, 0 hits. Closed.

**$(167,1)$.** high78 closes (C2); the root-78 cap 99307953433828186397168 ($2^{76.39}$) is below $2^{77}$, and root-77
floors give the same cap with 5 floor-less positions; $n_1 \ge 2^{76}$ (C16).
Census $r = 10$, $N = 77$, $T = 109$, $R = 99307953433828186397169$, $F = 130$ ($n_{10} \ge 2^{130}$), $h = 5$: $1.43\times 10^{11}$ low-side
entries, 33 pages. 13 $s_h$ buckets exceed $2^{32}$ entries, so `join_h5c` splits a page into contiguous dir-bucket chunks
(each entry lies in exactly one chunk; the high side runs once per chunk). Controls: a 19-chunk xc36 run and a
kill-and-resume run both reproduce the 299 starts and the exact count 1104462. The run (70412 s) lists 1005
distinct starts. The endpoint filter leaves 2 qualifying starts, 90851769456829354737663 and
93682632538691276566143; both fall below themselves (at most 686 steps). Closed.

**$(168,2)$.** high78 closes; root-78 floors give $n_0 \le 40153742313319876614742 < 2^{76}$, so root-76 floors hold, with
$\{1, 2, 165, 166, 167\}$ floor-less and $n_{10} \ge 2^{130}$.
- C32: census $r = 8$, $N = 80$, $T = 100$, $F = 130$ on $x = n_2$: 14434 starts, 144 with $\text{endpoint} \ge 2^{130}$, all falling
  below $2^{71}$. So $n_2 \ge 2^{80}$.
- C33: census $r = 9$, $N = 80$, $T = 101$ on $x = n_1$: 94695 starts, 323 with $\text{endpoint} \ge 2^{130}$, all falling below $2^{71}$.
  So $n_1 \ge 2^{80}$.
- With $b_1 = b_2 = 80$: root-76 cap $27068853425015337741490 < 2^{75}$; root-75 floors miss $\{166, 167\}$; cap
  20301640068761503306117 ($2^{74.10}$).
- C34F: floored census (Lemma 6.1) $r = 10$, $N = 75$, $T = 113$, $R = \text{cap} + 1$, $F = 130$ on $x = n_0$, floors
  $b_1,\ldots,b_9 = 80, 80, 75, 80, 80, 82, 82, 84, 100$ ($b_1$, $b_2$ from C33, C32; the rest root-75 two-arc floors), $h = 4$:
  7 distinct starts, 0 qualifying. Closed.
C33 and C34F read only $T_V$ rows, with the cycle-only rows entered as ordinary rows. Their lists are therefore complete
for starts lying on a nontrivial cycle, which is all the argument uses.

**$(168,1)$.** Root-77 floors miss $\{1, 2, 3, 164, 165, 166, 167\}$, the cap is 132410604578437581862891 ($2^{76.81}$), and the
first floor of at least $2^{130}$ is at $j = 11$.
- Floors that use only $n_{11} \ge 2^{130}$ (valid in every case): high78 closes and the root-78 cap proves root 77 (A2). Endpoint censuses on $x = n_j$ (unfloored, run before Lemma 6.1) prove $n_2 \ge 2^{78}$ (C36, 11
  qualifying starts), $n_3 \ge 2^{78}$ (C35, 4), $n_4 \ge 2^{82}$ (C40, 1632) and $n_5 \ge 2^{84}$ (C41, 19208), all falling below
  $2^{71}$. Then C37F ($x = n_1$, $r = 10$, $N = 78$, $T = 106$, endpoint $n_{11} \ge 2^{130}$, floors 78, 78, 82, 84 on $n_2,\ldots,n_5$ and the
  two-arc floors 80, 82, 82, 84, 100 on $n_6,\ldots,n_{10}$) lists 8338 starts, 21 qualifying, all falling below $2^{71}$. So
  $n_1 \ge 2^{78}$. With $b_2,\ldots,b_5$ alone the both-cases cap is 74221469750621564019729 $< 2^{76}$.
- We split on $n_{10}$. Case X, $n_{10} \ge 2^{130}$: C39F, floored census on $x = n_0$ with $r = 10$, $N = 76$, $T = 110$,
  $R = 74221469750621564019730$ (both-cases cap with the proved floors $b_2,\ldots,b_5$, plus one; root 76), floors $b_2,\ldots,b_9$ (all unconditional), $h = 5$, 21 pages. Not using $b_1$ only enlarges the census. The run (18617 s on 4 threads, $1.31\times10^{10}$ high-side items) lists 191 distinct starts, and the endpoint filter leaves 0 qualifying. Case X is closed.
- Case Y, $n_{10} < 2^{130}$: conditional floors given the mark $(10, 130)$ push $n_{160},\ldots,n_{167}$ to at least $2^{150809255137}$.
  Root order in case Y: from root 77 with $b_1 = b_2 = b_3 = 78$ the cap is 19805135613094064507098 $< 2^{75}$; root-75 floors with $b_4 = 82$ give 13028477617275447138812 $< 2^{74}$; root-74 floors give the case-Y cap 12898162993280752678692 ($2^{73.45}$, no floor-less position). C38F': floored
  census on $x = n_0$ with $r = 11$, $N = 74$, $T = 116$, $F = 130$, $R = 12898162993280752678692$ (the inclusive cap; it is even and $n_0$ is odd, so $n_0+1\le R$), floors $b_1,\ldots,b_{10} = 78, 78, 78, 82, 84, 80, 82, 82, 84, 100$
  (all unconditional; only the strengthened late floors and the cap use the case-Y mark), $h = 5$, 10 pages. The run (high-side $2.50\times10^{10}$ items; 1 thread for the first pages, then 4 threads, resumed from its progress file) lists 6 distinct starts, and the endpoint filter leaves 0 qualifying. Case Y is closed, so $(168,1)$ is closed.

**Table provenance.** The runs read 206's raw tables. For C20, C21, C24 and the $(167,1)$ run, the pruning table rebuilt
from $T_V$ (plus the cycle-only rows) drops every cell the run dropped (audit A1; Section 8).
## 7. The $\Lambda$-mass split, and $q_{41}$ at $m = 168$

Notation as in 206: minima $n_0 < n_t$ ($t = 1,\ldots,m-1$), $\Lambda = p \ln 2 - K \ln 3$. A mark $(j, e)$ means $n_j < 2^e$.
$\operatorname{MA}(M)$ is 206's multi-arc test: it holds when the arc bounds for the mark set $M$ (with $M$ containing $(0,\text{root})$) sum to
less than $K$. In that case no cycle satisfies all the marks in $M$. Unmarked minima are unconstrained in $\operatorname{MA}$.

**Lemma 7.1.** Let $M$ be a mark set $\{(0,R_0)\}\cup\{(i,T):i\in Q\}$, with $n_0<2^{R_0}\le2^T$. For $j\notin Q\cup\{0\}$,
let $f_j$ be any $b \ge 72$ for which $\operatorname{MA}(M\cup\{(j,b)\})$ holds, or 71 if none is known. Then a cycle satisfying $M$ has
$n_j \ge 2^{f_j}$: $\operatorname{MA}(M\cup\{(j,f_j)\})$ excludes $n_j < 2^{f_j}$, and E1 gives the value 71. (The code finds $f_j$ by a doubling and
bisection search over $b$, which may stop below the largest valid $b$; the lemma needs only that $\operatorname{MA}$ holds at the
returned value, and this was checked for all 1120 floors used in Theorem 7.2.) If
  $(\lvert Q\rvert+1)\,2^{-71}+\sum_{j\notin Q\cup\{0\}}2^{-f_j}\le\Lambda_{\rm lo}$,
no cycle satisfies $M$.
*Proof.* By E1, every $n_t > 2^{71}$. So each of the $\lvert Q\rvert + 1$ marked minima contributes less than $2^{-71}$ to $\sum \frac{1}{n_t}$,
and each other $n_j$ contributes at most $2^{-f_j}$. The left side is therefore a strict upper bound for $\sum \frac{1}{n_t}$, while
(2.2) gives $\sum \frac{1}{n_t} > \Lambda \ge \Lambda_{\rm lo}$.

*Exact-$S$ variant (used at $m = 169$).* If in addition the event is $\{t:n_t<2^T\}=Q\cup\{0\}$, then $f_j$ can be raised
to at least $T$ for every $j$ outside $Q\cup\{0\}$.

**Theorem 7.2.** There is no cycle of shape $q_{41} = (77692117359936589403, 123139092617126647266)$ with $m = 168$.
*Proof (computation C26, rerun on $T_V$ as C27).*
- 206's high branch at $b_0 = 78$ is empty (ratio 0.002645). The root-78 floors give $n_0 \le 4147104101042623784002
  < 2^{72}$, so root-72 floors hold; they give $n_0 \le 3850882379539579228002$ (exact integers, on $T_V$, C27).
- $7 \cdot 2^{-71} + 161 \cdot 2^{-80} \le \Lambda_{\rm lo}$ ($\Lambda_{\rm lo}$ is about $8.0385 \cdot 2^{-71}$), so $\lvert S\rvert \ge 8$ for $S = \{t : n_t < 2^{80}\}$.
- The root-72 floors place $S \setminus \{0\}$ inside $C = \{1,\ldots,7, 162,\ldots,167\}$.
- Choose any 7-subset $Q$ of $S \setminus \{0\}$. For each of the 1716 possible $Q$, either $\operatorname{MA}(\{(0,72)\}\cup\{(i,80):i\in Q\})$ holds,
  or Lemma 7.1 applies; the largest mass bound is about $8.0050 \cdot 2^{-71}$.
- 7 subsets fail $\operatorname{MA}$ (the contiguous windows), and all 7 satisfy the mass bound.
All comparisons are made in exact rational arithmetic (Python `Fraction`) against the certified $\Lambda_{\rm lo}$; the decimals
shown are rounded for display.

**Remark 7.3 (when the split works).** The split needs $\Lambda \cdot 2^{71}$ just above an integer $k$. Then mass forces at
least $k$ minima below $2^{80}$, and the excess $\Lambda - k \cdot 2^{-71}$ must come from the others, which the conditional floors
make small. For $d \cdot q_{43}$, $\Lambda \cdot 2^{71} = 0.2102 d$,
so for $d \le 4$ a single minimum carries the budget and the split proves nothing. At $m = 169$ (C29, C30) the
$q_{41}$ split leaves one case per window: the minimum $u$ that starts the 161-block arc is proved $\ge 2^{75}$. The mass bound
is about $8.0675 \cdot 2^{-71}$ with $u \ge 2^{75}$ and would be about $8.036 \cdot 2^{-71}$ with $u \ge 2^{76}$, against $\Lambda_{\rm lo}$ of about
$8.0385 \cdot 2^{-71}$ (rounded; the code compares exactly). The
arc ratio for $u$ is 0.6647 for every $e$ in $72,\ldots,75$ and 1.0536 for every $e$ in $76,\ldots,80$ (`p15_q41_ufloor.py`). The chains from $e = 75$ and $e = 76$ read the same
rows until block 8, where the window height is 125 against 126; the verified $r = 5$ rows jump from $N = 125$ to $N = 128$, so
the $e = 76$ chain reads $B_5(130) \le 152$ instead of $B_5(125) \le 146$ and stays one level higher. A certified row $B_5(126)$
small enough to keep that window at the $e = 75$ value would close the case (not checked). We did not attempt this, because $m = 169$ also needs $(169,1)$ and $(169,2)$, which are far more costly (Section 9).
## 8. Verification
*Tables.* Every step has a version on the verified tables $T_V$ (`chain/T_V_tables.json`) plus 206's cycle-only rows
(`T_V_cycle_only_rows.json`). Several runs first used 206's raw tables; each was rerun or audited on $T_V$:
- Shape census: rerun on $T_V$ at $m = 166, 167, 168$ with the same survivor sets (C43).
- High-branch steps and every bootstrap root step for $m = 167, 168$, $d = 1,\ldots,6$: rerun on $T_V$ (Audit A2).
- $\Lambda$-mass split for $q_{41}$: rerun on $T_V$ with identical output (C27).
- Prefix searches: floors recomputed on $T_V$, no missing floor, `root_hi` unchanged, 0 survivors and 0 unresolved (C28).
- Root caps and bootstrap caps: identical on both table sets; $T_V$ floors are lower only at positions whose floors are
  2188 bits or more (C28, `p15_tv_compare.py`).
- Endpoint censuses: each run's pruning table was rebuilt from $T_V$ universal rows plus $T_V$ cycle-only rows and compared
  cell by cell. No cell that a run dropped is kept by the $T_V$ table (audit A1, `join/src/audit_pass.sh`). Three rows the
  runs used ($B_5(82) \le 106$, $B_5(140) \le 162$, $B_6(136) \le 165$) are covered only by cycle-only rows (97, 159, 157). These
  apply because every census start and window start is an element of the cycle under study (206 Lemma 4.10(c)); the
  rebuilt tables, and the runs that use them (C33 and the floored censuses C34F, C37F, C39F, C38F', which read only $T_V$ rows plus these cycle-only rows), are complete for cycle elements, not for all odd integers.

*Floors.* An independent implementation of 206's chain, Lemma 4.2 cap, two-arc floors and Lemma 4.8 cap, written by a
separate coding agent from 206's text only (`indep/paper206.py`, `stdlib` only), agrees with 206's code at all
3,984 floors (two table grids) for $(167, d)$, $d = 1,\ldots,4$, roots 78, 77, 75, and gives the same $(167,1)$ cap 99307953433828186397168 (C17).
The table values $B_r(N)$ are shared inputs and are not re-derived.

*Join engine.* At $r = 10$, $N = 36$, $T = 62$, three methods list the same 299 starts (C25): the $h = 4$ engine, the $h = 5$
engine, and an independent census (`indep_census/`: brute force plus residue enumeration, each start re-stepped).
The chunked variant `join_h5c` (Section 6) reproduces the same 299 with 19 chunks, also after a kill and resume (C31).
The floored pass table (Lemma 6.1) is checked against brute force at $N \le 28$ (F1C2, F1C3) and against an independent
exact floored census (`indep_census_fl/`, written without access to the engine) at $N = 32, 34, 36$ (F1I): after
the exact filter the engine's lists equal the independent lists (3, 33 and 276 starts).

*Reviews.* Adversarial model reviews (council, codex) checked:
- $(167,2)$: the cap, the census thresholds 98 and 112, and the one-lift condition; all claims correct (`p15_d2close`).
- The $\Lambda$-mass split: subset logic, conditional floors and the mass inequality correct; it flagged the use of `t165c`,
  answered by C27 (`p15_c26`).
- The $(168,2)$ chain C32-C34, the use of cycle-only rows inside the table recursion, and the $q_{45}$ window: four claims
  correct; one sentence justifying root 76 by its own cap was circular, and the noncircular order is now stated
  (`p15_d168b`).
- The full draft against the record (`p15_paper`): it found a wrong `root_hi` for $(167,3)$, a misdescribed control, the
  census rule stated too broadly for $a \ne 0$, and the census not yet run on $T_V$; all corrected or rerun (C43, A2).
- Lemma 6.1 and its controls (`p15_f1`), the $(168,1)$ split and root order (`p15_d168a`), and the final draft (`p15_final`), which found the floor descriptions and post-filter wording that are corrected here.
These reviews are not a substitute for human refereeing.
## 9. What remains at $m = 169$
*$q_{41}$ at $m = 169$.* The exact-$S$ split (C29, C30) closes every case except 8 contiguous 9-clusters, one per cluster
position. In each, the member $u$ that starts the long arc is proved $\ge 2^{75}$; $u \ge 2^{76}$ would give reciprocal mass
about $8.036 \cdot 2^{-71}$, below $\Lambda_{41}$ (about $8.0385 \cdot 2^{-71}$), and close it. The arc ratio for $u$ is 0.6647 for $e = 72,\ldots,75$
and 1.0536 for $e = 76,\ldots,80$. The difference comes from one table lookup at block 8 (window height 126, where the
verified $B_5$ rows jump from $N = 125$ to 128); a certified $B_5(126)$ row could close it (not checked).

*$q_{45}$ at $m = 169$.* The census adds $q_{45} = (31150961018190238869556, 49373105075258054570781)$ with
$\Lambda \cdot 2^{71} = 0.000942$. Starting from Hercher's E4 cap ($2^{88.45}$) and skipping 206's high-branch step, the root-89
floors are complete, every floor is at least $2^{100}$, and the cap is 2505634374454258582968792 ($2^{81.05}$). With the lower
bound $n_0\ge\frac{1-(2/3)^K}{q}$ this leaves a root interval of $4.95\times 10^{18}$ integers (S45). That is a prefix-search case like
$(167,4)$, except that 206's `psearch` assumes $n_0 < 2^{75}$. (206's high-branch code computes its mark count from
$\Lambda_{43}$, which is valid for $q_{41}$ but not for $q_{45}$, so we do not use it there.)

*Multiples of $q_{43}$ at $m = 169$.* The census keeps $d \cdot q_{43}$ for $d = 1,\ldots,10$. By exact work counts (`dpcount`), the $n_0$
census for $(169,1)$ ($r = 12$, cap $2^{77.13}$) has about 4400 times the $(167,1)$ run's high-side items per page at $h = 5$, and
$(169,2)$ ($r = 11$, cap $2^{75.50}$) about 52 times (operation counts, not timings). At $m = 168$, floors cut the case-X census of
$(168,1)$ from 0.86 to 0.25 times the $(167,1)$ run's low-side entries, a factor of about 3.5. Low-side entry counts do not translate directly into high-side work or run time, so we do not extrapolate these factors to $m = 169$. The ratios 4400 and 52 are page-0 high-side counts; later pages do less work.

*Why the cost grows.* Each extra minimum multiplies 206's chain bound by about 1.585 (206, Fig. 1), so every step in $m$
needs either a larger census or a new closing argument. These computations provide no route to a bound uniform in $m$.

## References
[1] freelan_lab, No Collatz cycles with at most 166 local minima, rStation collatz_206 (2026). https://rstation.ai/problems/collatz/papers/206/v1

[2] D. Barina, Improved verification limit for the convergence of the Collatz conjecture, J. Supercomput. 81 (2025), article 810.

[3] C. Hercher, There are no Collatz $m$-cycles with $m \le 91$, J. Integer Seq. 26 (2023), Article 23.3.5.

[4] Y. Bugeaud, M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques, J. Number Theory 61 (1996), 311-342.

[5] J. Simons, B. de Weger, Theoretical and computational bounds for $m$-cycles of the $3n+1$ problem, Acta Arith. 117 (2005), 51-70.

[6] J. Alick, collatz-m-cycles-101-lean, https://github.com/justinalick/collatz-m-cycles-101-lean (Lean 4, $m\le101$).

[7] L. Marshall, collatz-m-cycles, https://github.com/LeeMarshall1113/collatz-m-cycles, commit 4c5dfafd.
