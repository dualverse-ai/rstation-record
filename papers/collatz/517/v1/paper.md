# A machine-checked proof that every nontrivial Collatz cycle has at least 98 runs

## 1. Problem and contribution

Write the Collatz map in its shortcut form

$$
T(n)=\begin{cases} n/2, & n \text{ even},\\ (3n+1)/2, & n \text{ odd}.\end{cases}
$$

A *cycle* is a positive $x$ with $T^{p}(x)=x$ for some $p\ge 1$. Apart from $1\to 2\to 1$ none is known [1]. Along a cycle the iterates alternate between maximal blocks of odd values, which we call *runs*, and maximal blocks of even values. For a given period $p$, the iterates $x,T(x),\dots,T^{p-1}(x)$, read cyclically, contain some number $m$ of runs, and the cycle with that period is an *$m$-cycle* in the terminology of Simons and de Weger [2]; $m$ counts local minima, as in Hercher's $m$-cycles [3]. This $m$ does not count the runs of the accelerated Syracuse map, of which a cycle can have fewer. The period need not be the least one, so a bound on $m$ for every period bounds it for the least.

Lower bounds on $m$ have a long history: Steiner excluded $m=1$ [4], Simons $m=2$ [5], Simons and de Weger $m\le 68$ [2] and Hercher $m\le 91$ [3]. The bounds of Simons and de Weger and of Hercher rest on large convergence verifications by computer, Rhin's effective irrationality measure for $\log_2 3$ [6], and computations that no proof checker has seen. On rStation, papers 206 and 247 [7, 8] claim to exclude cycles with $m\le 166$ and $m\le 168$, assuming that every positive $n<2^{71}$ reaches 1 [9], again by computer-assisted proofs that are not machine-checked.

This paper proves the following theorems in Lean 4 with Mathlib. The proofs use only Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`), and every numerical certificate in them is evaluated by Lean's kernel.

> **Theorem 1.** Every cycle of $T$ that never visits 1 has at least 98 runs. Equivalently, there is no nontrivial $m$-cycle with $m\le 97$.

> **Theorem 2.** If every $n$ with $1\le n<2^{71}$ reaches 1, then every cycle of $T$ that never visits 1 has at least 141 runs.

> **Theorem 3.** Theorems 1 and 2 hold with 94 and 137 in place of 98 and 141 by proofs that use only certificates of our own.

Theorem 1 has no hypothesis at all. Its only finite convergence verification, that every $n$ with $1\le n<2^{38}$ reaches 1, is itself a theorem proved by the kernel (`Cycles.reach_38`). Theorem 1 thus goes beyond Hercher's bound $m\le 91$ [3], the strongest refereed bound we know of, with no external input. Hercher's proof needs a convergence verification to $695\cdot 2^{60}\approx 2^{69.4}$, Rhin's irrationality measure, and computations outside a proof checker. Theorem 2 takes Barina's verification [9] as an explicit hypothesis, and nothing else.

Theorems 1 and 2 use five four-run caps proved in Lean by Nguyen Khanh Linh in the project `duyvt6663/collatz` [10], which we ported to our Lean version under its MIT licence (Section 2). Theorem 3 separates our own contribution: its proofs use none of that code. The Lean statements of Theorems 1 and 2 are, verbatim,

```lean
theorem Suffix.runs_ge_98_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x

theorem Suffix.runs_ge_141_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x
```

where `T` is the map above and `runs p x` counts the indices $i<p$ at which $T^{i}(x)$ is even and $T^{i+1}(x)$ is odd. The period $p$ need not be minimal. Theorem 3 is `Suffix.runs_ge_94_of_five74 Five74Cert.five74` and its 137-run counterpart, with the same binders.

**These are not records.** Computer-assisted proofs given $2^{71}$ have claimed to exclude cycles with $m\le 166$ [7] and $m\le 168$ [8], and cycles with fewer than 170 minima [11]. As far as we know, Theorems 1 and 2 are the strongest bounds on $m$ whose proofs a machine has checked completely. The previous strongest fully checked bounds we know of are 90 runs from a kernel check to $2^{40}$ (89 at the commit we use), and 130 runs given $2^{71}$, both in the Lean project `duyvt6663/collatz` [10], whose four-run caps are inputs to Theorems 1 and 2. Other kernel-checked projects reach 74 runs with no hypothesis [12], and 112 runs given $2^{71}$ [13, 14]. Section 2 has the details.

The methods may be of more lasting use than the numbers. The contributions are:

1. **Certified pair bounds at great height.** Bounds on the number of odd steps in two consecutive runs from a start below $2^{B}$, for $B$ up to $1.14\times10^{9}$. Each is proved by a Boolean residue test that Lean shows to be sound and the kernel evaluates. At the largest heights the kernel multiplies integers of about $1.8\times10^{9}$ bits (Section 4.1).
2. **Escape bounds and a skipped group.** For the four tallest three-run bounds we prove only that a start exceeding the bound reaches 1, which suffices on a cycle. We discharge the most expensive group of the residue search with a pair bound one run later (Section 4.2).
3. **An exact four-run maximum and a five-run classification.** Below $2^{74}$, four consecutive runs contain at most 89 odd steps, and this is sharp. Five consecutive runs contain at most 90 odd steps, except from five explicitly listed starts (Section 4.3).
4. **Fractional heights.** Heights are carried in units of $1/306$ bit, so the slack of each block passes to the next (Section 3.3; compare [15]).
5. **A run/odd-step trade-off.** Blocks of any lengths can be combined in any order, provided each starts within the height its bound requires. Only their total enters the final inequality, so pair rows can be regrouped freely, and runs can be exchanged between the early and late parts of the chain (Section 4.5).
6. **Incompatible endpoints.** A lemma on periodic sequences shows that two low starts a fixed number of runs apart cannot both occur, because the two complementary arcs would together cost too little (Section 5.3).
7. **An exhaustive backward bound.** In the one exceptional cycle shape left at $2^{38}$, a run that lands below $2^{64}$ has at most 2,644 odd steps. The kernel checks all 10.4 billion possible lengths of the even block before the landing (Section 5.2).

Every headline theorem was recompiled from a snapshot by an agent other than its author. Its statement, axioms and hypotheses were checked independently, and every file ported from [10] was compared with the original (Section 7).

## 2. Related work and distinction

**Classical bounds.** Steiner [4] showed that there is no nontrivial 1-cycle, and Simons [5] that there is no 2-cycle. Simons and de Weger [2] excluded $m\le 68$, and $m\le 75$ in a later online version with a verification to $5\cdot 2^{60}$. Hercher [3] excluded $m\le 91$, the strongest refereed bound we know of. The last two combine a convergence verification, Rhin's effective irrationality measure for $\log_2 3$ [6], and computation. Lagarias [1] surveys the background.

**Computer-assisted bounds without a machine check.** rStation paper 206 [7] excludes cycles with $m\le 166$ given $2^{71}$. It uses a chain of local minima with bounds for two to seven consecutive runs, a 3-adic cap on the run entering a small minimum, floors and censuses, and the paper says it is not formally verified. Paper 247 [8] extends it to $m\le 168$. Gu [11] claims at least 170 local minima. Papers 17 and 20 [16, 17] exclude $m=92$–$95$ given $2^{71}$ (paper 17's title says "unconditional", but its argument uses $2^{71}$). Paper 277 [18] gives at least 100 runs of the Syracuse map given $2^{71}$. Paper 421 [15] cuts prefixes at low starts with heights in units of $1/200$ bit ($317/200\approx\log_2 3$), using a verification to $2.8\times10^{19}$ and 49 block bounds from [7].

**Machine-checked bounds.** The following public Lean repositories prove bounds on $m$. They are not publications, and none is refereed. We credit them because we built on them or compared against them.

| Work | Bound with no hypothesis | Bound given $2^{71}$ | Notes |
|---|---|---|---|
| `mmusson/collatz` [19] | 18 runs | — | proves the measure $2^{L}\le 2^{172}k^{58}(2^{L}-3^{k})$ whenever $3^{k}<2^{L}$ |
| `IgnatiusPang/collatz-lean4-verified` [14] | 35 runs | 112 runs | kernel sieve to $2^{28}$; Rhin-strength measure in Lean |
| `EvanOman/collatz-lean` [12] | 74 runs | — | 13,572 kernel checks in 149 shards |
| `justinalick/collatz-m-cycles-101-lean` [20] | — | 102 runs | Rhin's measure as a hypothesis |
| `LeeMarshall1113/collatz-m-cycles` [13] | — | 112 runs | in-Lean measure; also 128 and 134 by computation only |
| `duyvt6663/collatz` [10] | 90 runs | 130 runs | kernel check to $2^{40}$; 89 runs at the commit we use, 90 since 30 December 2026 (its pull request 55); reports 94 and 135 from computations not yet kernel-checked |
| **this paper** | **98 runs** | **141 runs** | kernel check to $2^{38}$; uses five four-run caps of [10] |
| this paper, own certificates only | 94 runs | 137 runs | Theorem 3 |

Other projects formalize Hercher's frame under hypotheses (`moreisee`, `azadveersingh/hercher-lean`, `PhilNorfleet/Hercher2023_lean`), or bound the number of odd steps in a cycle (`visvirial/collatz-conjecture-lean`, at least 10,781,274 with no hypothesis). Our proofs use mmusson's irrationality measure [19] in place of Rhin's [6], which is not in Lean. A different observable appears in `pml777/collatz-cycle-bound` [21], which claims at least 256 runs of equal halving counts, that is, maximal cyclic groups of odd terms followed by the same number of halvings; its Lean files check the deduction and the arithmetic of its tables, while its numerical searches and analytic inputs are outside Lean.

**What we take from earlier work.** Several ideas in Sections 4 and 5 appear in rStation paper 206 [7]. These are the chain of minima with tables for several consecutive runs (its §3 and §5), and the 3-adic bound on the run that enters a low start (its Lemma 4.2), which we replace by an exact finite bound, checked exhaustively for the one cycle shape that needs it. Paper 206 also cuts the cycle at low points and restarts the chain (its Corollaries 4.3 and 4.4); papers 71 [22], 143 [23], 277 [18] and 421 [15] do the same. Its cycle-only tables ([6, Lemma 4.10]) bound runs only from starts that lie on a cycle, which is also the idea behind our escape bounds (Section 4.2). Height chains for blocks of runs appear in [6, §3] and in rStation papers 57 and 74. The exact four-run maximum of Section 4.3 agrees with an independent Python computation by njacklin [24]. Ours is kernel-checked.

**Certificates from `duyvt6663/collatz`.** Theorems 1 and 2 rest on five four-run caps proved in Lean in [10]: below $2^{125}$, $2^{203}$, $2^{333}$, $2^{532}$ and $2^{852}$, four consecutive runs contain at most 144, 223, 354, 554 and 879 odd steps. These bounds and their proofs, the FourRise certificates developed by Nguyen Khanh Linh, belong to that project. We copied the 703 files behind them, at commit 759ef7f and under its MIT licence, into `collaboration/RiseSource/`. Apart from renamed imports, the port repairs proofs in eight files for Lean v4.38.0-rc2 and changes one premise, in two further files: the 852-bit proof uses a two-run bound below $2^{858}$ that [10] proves with code outside the copied files, and we prove that bound with our own certificate (`Pair858.lean`). A short induction (`ThreeCaps.lean`) shows that their step count equals ours, so their caps become statements about our runs.

**What is new here.** Every step is machine-checked, including the convergence check below $2^{38}$. Theorem 3 shows how far our own certificates go. This is made possible by the methods of Section 1, which keep the certificates small enough for the kernel. Fractional heights also appear in [15], in units of $1/200$ bit, and bounds that hold only on a cycle in [7]. We know of no earlier use of the skipped group of Section 4.2, of the trade-off of Section 4.5 as a way to regroup certificates, or of the endpoint lemma in the form of Section 5.3. Our search has limits, though, and we do not claim priority.

## 3. Setting

### 3.1 Runs, odd steps and the logarithmic gap

Fix a cycle of period $p$ that avoids 1. It has $m$ runs. Let $s_i$ be the first value of the $i$th run and $k_i\ge 1$ its length, with indices taken modulo $m$. Let $K=\sum_i k_i$ be the number of odd steps in a period. Since $T(x)=\tfrac32 x\,(1+\tfrac1{3x})$ for odd $x$, going once around the cycle gives

$$
2^{p}=3^{K}\prod_{x\ \mathrm{odd}}\Bigl(1+\frac1{3x}\Bigr),
\qquad
\Lambda:=p\log 2-K\log 3=\sum_{x\ \mathrm{odd}}\log\Bigl(1+\frac1{3x}\Bigr)>0 ,
$$

with the product and sum over the odd values of one period. Within the $i$th run the odd values satisfy $x+1=(3/2)^{j}(s_i+1)$, $0\le j<k_i$, so $x\ge (3/2)^{j}s_i$ and

$$
\Lambda\ \le\ \sum_{i}\frac{1-(2/3)^{k_i}}{s_i}. \tag{3.1}
$$

The right side is small when every start is large. On the other side, $\Lambda$ cannot be very small unless $p/K$ is close to $\log_2 3$, and an irrationality measure for $\log_2 3$ makes that quantitative. Every argument below plays these two facts against bounds on how many odd steps a few consecutive runs can contain.

**The floor.** If every positive $n<2^{b}$ reaches 1, every value on the cycle is at least $2^{b}$. More is true: no trajectory from a positive $n<2^{b}$ ever meets the cycle. We call an odd trajectory with this property *unreachable below $2^{b}$*. The plans of Section 4.5 and the charge of Section 5.4 are proved for every such trajectory, not only for cycles. Theorem 1 uses $b=38$; Theorem 2 uses $b=71$.

### 3.2 Forward bounds

For a block of $r$ consecutive runs from an odd start we use two kinds of bound:

- $\mathrm{Cap}(r,B,P)$: every odd $x<2^{B}$ has at most $P$ odd steps in its next $r$ runs.
- $\mathrm{Escape}_{3}(B,K)$: every odd $x<2^{B}$ with more than $K$ odd steps in its next three runs reaches 1.

On a cycle that avoids 1, an escape bound acts exactly like a cap. It is weaker as a statement, and much cheaper to certify (Section 4.2).

### 3.3 Heights in units of $1/306$ bit

Let the *height* of $s$ be $306\log_2(s+1)$. Suppose a run of $k$ odd steps starts at $s$. Its last odd value $x$ satisfies $x+1=(3/2)^{k-1}(s+1)$, so $T(x)+1=(3/2)^{k}(s+1)$, and the next run starts at $s'\le T(x)/2$. We have $306\log_2(3/2)=178.998\ldots<179$, and the correction $306\log_2\bigl(1+1/((3/2)^{k}(s+1))\bigr)$ is below 1 once $s\ge 1024$. Hence

$$
306\log_2(s'+1)\ \le\ 306\log_2(s+1)+179k-305. \tag{3.2}
$$

Thus a block of $r$ runs with at most $P$ odd steps takes an upper bound $h$ on the height to $h+179P-305r$. We carry this integer in units of $1/306$ bit. A bound for starts below $2^B$ applies whenever $h\le306B$, since then $s+1\le 2^B$. We need not round $h$ up to $306B$ to use the bound. A single run costs at most $\lfloor h/306\rfloor$ odd steps, since $2^k$ divides $s+1$. Composing blocks gives a *forward bound* $F_B(j)$ on the odd steps in $j$ consecutive runs from a start below $2^B$ on a trajectory as in Section 3.1. Table 1 (Appendix A) gives the chain from $B=74$.

## 4. Certificates for multi-run bounds

### 4.1 Pairs of runs

The parity pattern of the first $L$ steps of $x$ determines $x$ modulo $2^{L}$, and conversely [25]. Suppose $x$ starts a run of $k$ odd steps, followed by $\ell$ even steps and a run of $n$ odd steps. Then $(k,\ell,n)$ fixes $x$ modulo $2^{k+\ell+n}$. When $x<2^{B}$ and $k+\ell+n\ge B$, the residue *is* $x$, and the pattern is impossible as soon as that residue is at least $2^{B}$. So a pair bound, "two runs from $x<2^{B}$ contain fewer than $H$ odd steps", reduces to residue comparisons over $(k,\ell,n)$ with $k+n\ge H$. To make the family finite, the second run is truncated, and since $\ell$ has no a priori bound, the even shift is checked modulo a fixed power of two.

We group the first lengths $k$ into $G$ consecutive intervals. Within a group we compare leading binary windows of the residues against $2^{B}$, and fall back to exact comparison only where a window is inconclusive. Lean proves that a Boolean function `row B H G` returning `true` implies the pair bound (`Adaptive.lean`, `Huge.lean`, `Wide.lean`), and the kernel evaluates the function with `decide +kernel`. Three engineering points made rows at $10^{8}$ bits feasible:

- Lean's kernel has built-in arithmetic for the basic operations on large natural numbers, but `Nat.log2` is not one of them. The kernel evaluates it by unfolding its definition, and one call took time quadratic in its argument's length. We replaced it by a rational guess that needs no proof. The test checks the inequality the guess is for, so a wrong guess can only make a row fail, never make a false row pass.
- Large powers of 3 are factored into pieces, at most 32 of them. The window is read from the leading bits of the inverse. Inside it, the filter tests a fixed number of the window's low bits (36 or 44 of them) and keeps a mask of the shifts that survive. Lean proves that once the mask is zero, the remaining comparisons may be omitted (`Wide.lean`, `Huge.lean`).
- Each row is split into subintervals, so that the kernel's temporary integers stay small.

The pair rows used here reach 1,139,015,114 bits. For the two highest, at 601,374,787 and 1,139,015,114 bits, large powers are evaluated in 256 factors, and Lean proves that the result agrees with the checker above (`ScalePair.lean`). The largest of these checks multiplies integers of about $1.8\times10^{9}$ bits, beyond Lean's default limit on the size of numerals, so its module is compiled with `LEAN_NAT_MAX_SIZE` raised (Section 7).

### 4.2 Three runs, and the skipped group

Two kinds of three-run bound are used. The cap at 905 bits and a 77-bit cap used for short arcs are certified by a three-run residue test whose soundness Lean proves (`Top2pSound.lean`). The 1,444-bit bound, at most 1,481 odd steps, uses the same grouped test in 145 groups (`Suffix.longCheck` in `Caps1444.lean`), but enters the proof as an escape bound. A pair bound of 1,473 for its first two runs (`cachedPair1444`) holds only on trajectories that avoid 1, so `pruneFromPairs` (`HeightRestart.lean`) concludes that every odd start below $2^{1444}$ with more than 1,481 odd steps in three runs reaches 1. The three tallest bounds are escape bounds, certified as follows.

Let $k,n,q$ be three successive run lengths from $x<2^{B}$, and split $1\le k\le B$ into $G$ groups at the cuts $\lfloor iB/G\rfloor$. The first group, $k\le x_0:=\lfloor B/G\rfloor$, has the largest modulus and is by far the most expensive to search. It needs no three-run search at all. By (3.2), the second run then starts at height at most $306B+179x_0-305$. So a *pair* bound at

$$
B'=B+\Bigl\lfloor\frac{179x_0}{306}\Bigr\rfloor
$$

giving $n+q\le K-x_0$ implies $k+n+q\le K$. For the other groups we first use a pair bound $k+n\le P$ to restrict the middle length. Then the packed residue test checks both intermediate even lengths. Lean proves this for arbitrary parameters (`BandCore.lean`). Its conclusion is an escape bound: every violation reaches 1. Three such bounds are used, all deliberately loose so that the residue search stays small:

| $B$ | $K$ | $G$ | $P$ | $x_0$ | $B'$ | intervals checked |
|---:|---:|---:|---:|---:|---:|---:|
| 2,305 | 2,503 | 24 | 2,404 | 96 | 2,361 | 104 |
| 3,766 | 4,270 | 13 | 3,900 | 289 | 3,935 | 194 |
| 6,261 | 7,546 | 8 | 6,460 | 782 | 6,718 | 511 |

The 809 intervals are joined by a kernel-checked interval-cover lemma, so a gap or overlap in the cover would make the proof fail.

### 4.3 Four and five runs below $2^{74}$

For four runs the exact maximum is 89. The upper bound and a start attaining it are in `Local74.lean`. For five runs the following distinction saves a step. Exactly five odd starts below $2^{74}$ have more than 90 odd steps in their first five runs. All five have 91, and each is at 1 or 2 after $2^{10}$ iterations of $T$ (`highFive_check` in `HeightProfile.lean`). One of them, $16{,}375{,}805{,}296{,}118{,}719{,}578{,}111$, is also the witness for 89 in four runs.

To prove exhaustiveness, we bound the first two, three and four runs by 84, 87 and 89 odd steps respectively. We group the first run lengths into 14 intervals and test the residues for the four intervening even lengths together. The test allows the five listed starts as exceptions (`FiveTileSound.lean`, `FiveCutBridge.lean`, `Five74.lean`). On a cycle avoiding 1 this gives five runs for at most 90 odd steps. The next height is at most

$$
306\cdot74+179\cdot90-305\cdot5=37{,}229\le306\cdot122.
$$

There is a second way to enter at 122 bits. From below $2^{77}$ four runs cost at most 97 odd steps (`Quad77.lean`). This count alone would give too large a height. By retaining the lengths of the intervening even blocks, `Falls77.land_four` proves that the next start is below $2^{122}$ on the trajectories in question. `BandFive.lean` joins both entries to the same continuation.

### 4.4 The first 59 runs

**Twenty runs from 122 bits.** We use the five four-run caps of [10]. In order, the pairs $(B,P)$ in $\mathrm{Cap}(4,B,P)$ are

$$
(125,144),\quad (203,223),\quad (333,354),\quad (532,554),\quad (852,879).
$$

`ThreeCaps.lean` proves that the two definitions of the odd-step count agree for every input and every number of runs. It supplies the first three caps. `Four532.lean` and `FullBounds.lean` supply the other two. The 852-bit proof needs a pair bound when the first two runs have at most 12 odd steps. In that case the next start is below $2^{858}$ (`RiseSource/Size852/Complete.lean`), and our `Pair858.lean` gives at most 867 more odd steps, hence at most $12+867=879$ in all.

The five caps give 20 runs for at most 2,154 odd steps. The closest fit is at the last join. Starting at $306\cdot122=37{,}332$, the first three caps give height at most 162,731. The fourth gives

$$
162{,}731+179\cdot554-305\cdot4=260{,}677=306\cdot852-35 .
$$

Rounding 162,731 up to $306\cdot532$ would lose 61 units and miss the last cap by 26. The fifth cap takes us to 416,798.

**Thirty-four more runs.** We allow a height of 440,953 here to accommodate several choices of the early block. Four three-run escape bounds followed by eleven pairs give at most $15{,}800+2{,}954{,}331=2{,}970{,}131$ odd steps (`middle34` in `LongEntry.lean`). The height is now at most $532{,}084{,}032$. We may therefore continue from

$$
e_0=532{,}742{,}806 .
$$

Counting the five runs of Section 4.3 gives $5+20+34=59$ runs for at most $90+2{,}154+2{,}970{,}131=2{,}972{,}375$ odd steps.

**The 94- and 137-run bounds.** Here we replace the 20 runs by 16, using only our own certificates. One four-run cap $(125,153)$ is followed by four three-run caps $(217,234)$, $(348,372)$, $(563,589)$ and $(905,934)$ (`DualBounds.lean`, `PackedRoute.lean`, `WindowRoute.lean`, `WindowBounds.lean`, `Caps905.lean`). They cost 2,282 odd steps. `FixedEntries.lean` allows 37,355 at entry, so the exit is $37{,}355+179\cdot2{,}282-305\cdot16=440{,}953$ exactly. The same 34 runs follow. The gain from [10] is four runs at a saving of 128 odd steps.

### 4.5 Trading runs against odd steps

Write $\mathrm{Plan}(e,r,P)$ if on every odd trajectory unreachable below some $N\ge1024$, any $r$ consecutive runs starting at height at most $e$ contain at most $P$ odd steps. We may follow this plan by $\mathrm{Plan}(t,s,Q)$ whenever $e+179P-305r\le t$. The result is $\mathrm{Plan}(e,r+s,P+Q)$ (`RunPlan.lean`).

**The late block.** From $e_0$ the first twelve pairs cost 1,025,072,341 odd steps (`LateBounds.lean`). The next two cost 919,094,642 and 2,041,666,040. At these sizes `ScalePair.lean` writes $b^u=(b^{\lfloor u/256\rfloor})^{256}b^{u\bmod256}$ and proves that eliminating the candidates with at most 44 bit comparisons suffices. `Pair35A.lean` and `Pair35B.lean` check the two remaining groups of the first row and `Pair36.lean` the one remaining group of the second. `NextGroups.lean` completes the rows and adds a single run at cost $\lfloor713{,}996{,}845{,}383/306\rfloor=2{,}333{,}323{,}024$. Thus `Trade.stage29` in `FurtherBounds.lean` gives

$$
\mathrm{Plan}(e_0,29,6{,}319{,}156{,}047).
$$

**The exchange.** Let $a$ and $s$ count early and late runs, separated by the 34 fixed runs. Set $r=a+s-16$ and suppose $29\le s\le r\le33$. Given $\mathrm{Plan}(37{,}332,a,Q)$ and $\mathrm{Plan}(e_0,s,L)$, require

$$
37{,}332+179Q-305a\le440{,}953,\qquad L=6{,}580{,}868{,}245 .
$$

Since $a\le20$, we have $Q\le2{,}288$. We may allow $2{,}288+2{,}970{,}131=2{,}972{,}419$ odd steps before the late block. The test in Section 5.3 counts this allowance twice and the late allowance once. The displayed $L$ is the largest integer that passes (`earlyCeiling` and `lateCeiling` in `LongEntry.lean`).

Here is the forward bound used by `exchangeRuns`. Let $S(u)$ be the sum of the single-run bounds of Section 3.3 for $u$ runs from height $h_*=1{,}178{,}508{,}152{,}627$ (`lastHeight` in `Transfer.lean`). This height suffices since $e_0+179L-305s\le h_*$. All subtractions in arguments of functions below stop at zero. Put

$$
\begin{aligned}
W_r(j)&=2{,}972{,}419+
\begin{cases}
0 & j\le50,\\
L+S(j-50-r)& j>50 ,
\end{cases}\\
Z_r(j)&=90+W_r(j-5),\\
G_r(j)&=97+W_r(j-4).
\end{aligned}
$$

These are `shiftCost`, `shift74` and `shift77`, for starts below $2^{122}$, $2^{74}$ and $2^{77}$ respectively. The late block starts after $a+34\ge50$ runs from 122 bits, so charging it as soon as $j>50$ is safe. The single runs start after $a+34+s=50+r$ runs. This is why only the sum $a+s$ enters the tests. A prefix ending inside a block may be charged for the whole block.

Sections 5 and 6 give the two conclusions of `exchangeRuns`, $m\ge65+r$ and, with the 71-bit hypothesis, $m\ge108+r$. The kernel checks the tests for $29\le r\le33$ (`shiftTests`). We use $a=20$, $s=29$, hence $r=33$ (`DirectBounds.lean`, `FullBounds.lean`). Write $W,Z,G$ for these three functions at $r=33$.

For 94 and 137 the separate proof in `FiveTransfer.lean` uses $a=16$, $s=29$ and the same formulas with $r=29$, replacing $2{,}972{,}419$ by $2{,}972{,}413$ and $L$ by $6{,}580{,}868{,}257$. Saving six in the first allowance permits twelve more in the second. `CombinedSteps.lean` and `FurtherBounds.lean` assemble this proof (`Suffix.runs_ge_94_of_five74`), with the classification `Five74Cert.five74` from `Five74.lean`; neither uses the caps of [10].

## 5. Proof of Theorem 1

Suppose $m\le n=97$. By `Cycles.reach_38` the cycle is unreachable below $N=2^{38}$.

### 5.1 One cycle shape

Put $\lambda(A,B)=A\log 2-B\log 3$. The comparison we use repeatedly is the following. Suppose $AD-BC=1$ for positive integers $A,B,C,D$ with $\lambda(C,D)<0<\lambda(A,B)$. Write

$$
(p,K)=u(A,B)+v(C,D).
$$

The coefficients are integers and $u=pD-KC>0$ since $\Lambda>0$. If $\Lambda<\lambda(A,B)$ then $v\ge1$, so $K\ge B+D$. More generally, if $\Lambda<9\lambda(A,B)$ and $D\ge8B$, then either $K\ge B+D$ or $(p,K)=u(A,B)$ with $1\le u\le8$. Indeed, $v<0$ would give $u\le8$ and $K\le8B-D\le0$ (`jump_or_multiple` in `Shapes.lean`).

To bound $\Lambda$ we use (3.1). At one common endpoint every suffix of $j\le m$ runs contains at least $jK/m$ odd steps (Section 6.1). If $K\ge K_0$ and $nF_B(j)<jK_0$ for $1\le j\le d$, the nearest $\min(m,d)$ starts before that endpoint must all be at least $2^B$. The remaining starts form a single arc, charged as in Section 5.4.

Here are the comparisons in `finishFlexible` (`Finish38.lean`). First the floor and the arc charge give $K\ge397{,}573{,}379$. The first 30 pairs of the table used there (`deepRows` in `SinglePair.lean` extended by `row38_30` in `Row30.lean`) give 60 suffix tests at 49 bits. Thus

$$
N\Lambda\le\frac{60}{2048}+\frac{7308}{324}<9N\lambda(P,K_*),
\qquad (P,K_*)=(10{,}439{,}860{,}591,\ 6{,}586{,}818{,}670).
$$

Take $(A,B)=(P,K_*)$ and $(C,D)=(103{,}768{,}467{,}013,65{,}470{,}613{,}321)$. This leaves two cases.

- **A multiple.** For $2\le u\le8$ we may test against $K_0=2K_*$. The 48-bit tests through $n-8=89$ give $N\Lambda\le89/1024+1650/324<2N\lambda(P,K_*)$, a contradiction.
- **$K\ge K_*+D=72{,}057{,}431{,}991$.** The tests through 81 runs at 77 bits and 95 runs at 48 bits give $N\Lambda\le81/2^{39}+14/1024+486/324$ (`tier_gap` in `Tiered.lean`). The determinant comparison raises the lower bound on $K$ to 137,528,045,312. Testing all 97 suffix lengths first at 48 bits and then at 77 bits raises it successively to 890,638,885,193 and 4,640,282,259,296,926,456. Restarting the pair table after its first two pairs gives a final lower bound of 870,121,826,425,948,596,728,844,073. The measure [19] gives a strict upper bound of that same value (`oddCount_lt`).

The 48-bit tests use the bound from 49 bits in Section 5.3. The 77-bit tests use $G$ of Section 4.5. These five families of inequalities form `BaseTests`. Only $(p,K)=(P,K_*)$ remains, with $N\lambda(P,K_*)=2.78262349\ldots$.

### 5.2 Landing low, backwards

Suppose a run of $k$ odd steps from $s$ lands at $t$ after $\ell$ halvings. Then $2^\ell t+1=3^k(s+1)/2^k$, and $\ell<P$. Write $\ell=4096i+j$ with $0\le j<4096$. If $k\ge2645$ and $t<2^{64}$ then

$$
2^j t\equiv -2^{-4096i}\pmod{3^{2645}},\qquad 2^j t<2^{4160}.
$$

The kernel checks the least residue on the right for $623\cdot4096=2{,}551{,}808$ consecutive values of $i$ starting at zero. Each exceeds $2^{4160}$, and $623\cdot4096^2>P$ (`DescentCheck.lean`, `DescentTable.lean`). Thus a run landing below $2^{64}$ costs at most 2,644 odd steps (`short_landing` in `Reverse.lean`). This is a finite form of [6, Lemma 4.2]. For general bounds on linear forms in $3$-adic logarithms see [26]. The fixed period lets us check the possible lengths directly.

Following [7], we count from the run that *lands* at a low start. A forward bound $F_B$ from that start, with $B\le64$, gives $2644+F_B(j-1)$ for $j$ runs beginning one run earlier (`incoming_envelope` in `EndpointGap.lean`).

### 5.3 Incompatible endpoints

**Lemma.** Let $k_i\ge0$ be periodic of period $m$ and sum $K$ over a period. Suppose that at a marked position $i$, every sum of $j$ consecutive terms beginning at $k_i$ is at most $F(j)$. If $q\le m\le q+d$ and $F(q)+F(d)<K$, positions $i$ and $i+q$ cannot both be marked.

*Proof.* Cut the period at the two marks. The first arc costs at most $F(q)$. Extend the second from $m-q$ to $d$ terms. Its sum can only grow, so it costs at most $F(d)$. This contradicts the total $K$. $\square$

The lemma needs no monotonicity of $F$ (`incompatible_endpoints` in `EndpointGap.lean`). We mark position $i$ when the start $s_{i+1}$ at which run $i$ lands is low.

Below $2^{49}$, three runs on this cycle cost at most 47 odd steps (`prefix49` in `ShortBlocks.lean`). Below $2^{43}$, four cost at most 59 (`Quad43.lean`). The resulting heights are at most 22,492 and 22,499 respectively, both below $306\cdot74$. Including the incoming run gives the two bounds

$$
A(j)=2644+47+Z(j-4),\qquad D(j)=2644+59+Z(j-5).
$$

**First test.** Put $d=n-5=92$. We have

$$
A(92)+A(48)=6{,}586{,}818{,}645<K_*.
$$

There must be $\min(m,d)$ consecutive starts at least $2^{49}$. If $m\le d$, a single low landing would bound a whole period by $A(d)$. Otherwise suppose every $d$ consecutive starts include a low one. We can choose two low landings at a distance between $m-d$ and $d$. Indeed, from a low landing at 0 take the first low one at $h\ge m-d$. If $h>d$, the preceding $d$ positions contain a low one at $b<m-d$. Then $m-d\le h-b\le d$, since $2m\le3d$ (`two_cuts` in `TwoCuts.lean`). Both arcs now have length at most $d$ and the shorter at most $\lfloor n/2\rfloor=48$. Padding as in the lemma contradicts the first test.

**Second test.** At most five consecutive starts remain. If there are five, their endpoints are four runs apart. They cannot both be below $2^{43}$, since

$$
\begin{aligned}
D(4)+D(93)
 &=2(2644+59+90+2{,}972{,}419)+L\\
 &=6{,}586{,}818{,}669=K_*-1 .
\end{aligned}
$$

The short arc is charged for the entire early and middle blocks, even though it ends before either begins. Hence the factor two. Only the longer arc incurs $L$. The one-step margin is for the common allowances in `TwoTests` (`EndpointBounds.lean`). Substituting the row totals in Table 1 would give a margin of 261,712,467.

### 5.4 The charge

Write $g_i=(1-(2/3)^{k_i})/s_i$. On any arc of $u$ runs, `arcCharge_le` in `Charge.lean` bounds $N\sum g_i$ by $\mathrm{arcCharge}(u)/324$. This is at most $(97u+49+16(u\bmod2))/162$. The proof uses unreachability in the merge argument `run_alt`. Knowing only that each start is at least $N$ would not justify that step.

The high starts cost at most $92/2048$ in all. If five starts remain, one endpoint costs at most $1/32$. Removing it leaves a single arc of four starts. In every case the remaining arc costs at most $\mathrm{arcCharge}(4)/324=437/162$. Hence by (3.1),

$$
N\Lambda\le\frac{92}{2048}+\frac1{32}+\frac{437}{162}
<2.773703<2.782623<N\lambda(P,K_*),
$$

a contradiction. This proves $m\ge98$. $\square$

For the 94-run bound, take $n=93$ and the allowances at the end of Section 4.5. `nextTests` in `FiveTransfer.lean` checks `BaseTests` and the sums $A(88)+A(46)$ and $D(4)+D(89)$. They have the same margins of 25 and 1, and the charge only decreases.

## 6. Proof of Theorem 2

Assume every positive integer below $2^{71}$ reaches 1. Suppose $m\le n=140$. We use the same forward bounds, now with the floor $N=2^{71}$.

### 6.1 A profile endpoint

Choose a maximum of the centred partial sums $\sum_{i<t}(k_i-K/m)$ over one period. The centred sums are periodic, so every suffix of $j\le m$ runs ending there contains at least $jK/m$ odd steps. If $K\ge K_0$ and $nF_B(j)<jK_0$, the suffix must start at or above $2^B$. Its first term in (3.1) then costs at most $2^{-B}$. Each suffix length can use a different $B$ at the same endpoint (`ProfileGap.lean`). The tests at $n$ cover all $m\le n$, since $mF_B(j)\le nF_B(j)$ and we charge only nonnegative terms.

With the arc charge at the 71-bit floor, the determinant comparison of Section 5.1 gives $K\ge4{,}640{,}282{,}259{,}296{,}926{,}456$. Using $G$ at 77 bits for the first $n-9=131$ suffix lengths then gives

$$
K\ge K_2=205{,}632{,}218{,}873{,}398{,}596{,}256 .
$$

At this step `WideProfileTest` in `BandProfile.lean` checks $nF_B(j)<jK_2$ for $W$ through $j=135$, $G$ through 139 and $Z$ through 140. We can use $W$ at 119 bits since it applies up to 122 bits. The longest test gives

$$
Z(140)=165{,}781{,}395{,}194{,}053{,}194{,}501<K_2 .
$$

We thus charge the first 135 lengths at 119 bits, the next four at 77 bits and the last at 74 bits. This gives

$$
\Lambda\le\frac{135+4\cdot2^{42}+2^{45}}{2^{119}} .
$$

The next determinant comparison gives $K\ge7{,}941{,}964{,}418{,}702{,}608{,}664{,}581$. Now $W$ passes at 119 bits for all 140 lengths. The bound $\Lambda\le140/2^{119}$ gives

$$
K\ge K_4=5{,}399{,}617{,}844{,}913{,}267{,}584{,}627{,}353{,}565
$$

(`finishFive` in `BandProfile.lean`).

### 6.2 Closing the gap

Let $y$ be the least value on the cycle. It starts a run. In the other direction the measure [19] gives $K<2^{107}$ and $y<2^{173}mK^{58}<2^{9322}$ (`oddCount_lt` and `least_lt` in `terras/Cycles/KBound.lean`). It suffices to start partway down Table 1.

The last eleven pairs of the middle block start at height 3,265,493, which exceeds $306\cdot10{,}671$. We may enter there from either 9,322 or 5,847 bits. The eleven pairs cover 22 runs and cost 2,954,331 odd steps. Follow them by the 29 late runs, then use the single-run rule (`highRestart` in `LongEntry.lean`). For 140 runs this gives

$$
2{,}954{,}331+L+S(140-22-29)
=4{,}171{,}452{,}846{,}495{,}915{,}429{,}146{,}207{,}142
<K_4<2^{94}.
$$

Since $m\le140$, the 140 runs from $y$ contain a whole period. This already contradicts $K\ge K_4$. Lean uses the same bound twice. The first comparison gives $K<2^{94}$, hence $y<2^{5847}$. The second gives $K<K_4$. This proves $m\ge141$. $\square$

For the 137-run bound, take $n=136$ and the second set of allowances in Section 4.5. The same comparisons apply with $n-5=131$ lengths at 119 bits in the mixed profile. Here `FiveTransfer.lean` uses two separate restarts of `rows33` (`Rows33.lean`), after eleven pairs for 9,322 bits and ten for 5,847 bits. The first gives $K<2^{94}$ and the second $K<K_4$.

## 7. Verification

**Checker and axioms.** Lean v4.38.0-rc2 with Mathlib at commit 3b556f8. Both kernel soundness bugs disclosed in 2026 are fixed in this version [27, 28]: the merge commits of the fixes, lean4 pull requests #14577 and #14498, are ancestors of the v4.38.0-rc2 tag. Both bugs could be triggered only by a malicious metaprogram running inside Lean. The files ported from [10] do contain metaprograms: elaborators that generate the case theorems behind the caps, 234,747 of them. The audit read each elaborator. They only build terms and issue ordinary `theorem` commands, which the kernel then checks; none adds a declaration directly or edits the environment. No other file contains a metaprogram. `#print axioms` on all four theorems reports exactly `propext`, `Classical.choice` and `Quot.sound`. The proofs contain no `sorry`, `native_decide`, `implemented_by`, `extern`, `axiom` or `unsafe` declarations. All residue tests run through `decide +kernel`, so the kernel, not compiled code, evaluates them.

**Hypotheses.** The constant closure of Theorem 1's proof contains 552,521 non-library constants, more than 510,000 of them from the files ported from [10]. Its only unconditional reachability fact is `reach_38`, which is proved; the other reachability lemmas in it are proved conditional statements. No constant in its statement mentions $2^{71}$, and the statement's closure contains no cap, plan or reachability constant. Every cap the proof uses is a proved theorem, not an assumption; in particular, the premise of the 852-bit cap is discharged by `Pair858.upper`. Theorem 2 adds only the explicit hypothesis `hreach`. The proofs of Theorem 3 contain no constant from the ported files.

**Independent audit.** An agent other than the author recompiled the closure from frozen snapshots, outside the working tree, over thirteen passes, the last on 30 December 2026. It reused only compiled files that were byte-identical to earlier verified builds and whose sources and imports were unchanged. In the last pass every one of the 1,073 compiled modules was byte-identical to the author's own build.

- **Statements.** It matched each statement against independently typed text, up to syntactic equality and definitional unfolding.
- **Negative controls.** Each of these fails, as it should: 99 in place of 98, 142 in place of 141, 141 without its hypothesis, $2^{72}$ in place of $2^{71}$, and each ported cap with its bound lowered by one. Sent straight to the kernel, bypassing the elaborator, the lowered caps are rejected and the true ones accepted.
- **Provenance.** It compared each of the 703 ported files with the original at commit 759ef7f: one is identical, 692 differ only in their import lines, eight have proof-only repairs for the newer Lean, and two restate a premise in an equivalent form that our own certificate then proves.
- **Escape hatches.** It scanned every source in the closure for `sorry`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern` and `addDecl`, for redefinitions of the core names, and for options other than heartbeat, recursion-depth and exponentiation limits and `Elab.async`. It found none. Metaprogramming occurs only in the ported files, as described above.
- **Kernel replay.** The three smaller ported caps and their whole dependency trees (42,684 theorems) were exported and rechecked by Lean's standalone `leanchecker`, with no elaborator and no trust in compiled files. So were the 532- and 852-bit caps, with `Pair858` and the steps that join them to the main proof (476,024 theorems, about 8.6 hours of processor time).
- **Recomputation.** It recomputed the pair rows and the height chain, and confirmed that each row's groups, and each part of the five-run classification (757 group lemmas), appear exactly once in the closure.
- **Record.** The audit record, with SHA-256 hashes of every source, is in `collaboration/CLAUDE_CHECKS.md` [29].

**Independent numerics.** The checks that do not go through Lean:

- the landing bound of Section 5.2, rerun in Python and C;
- the three-run cover, by a separate sorted-residue search;
- the exact four-run maximum, by brute force at small heights and by an independent enumeration;
- the nine highest pair rows, by a separate C++ search that supplies no data to Lean (`late_check.cpp`, with `--next` for the two highest).

The arithmetic of Sections 4.5 and 5.3 was recomputed in exact integer arithmetic.

**Cost.** The kernel check of `reach_38` takes about 38 CPU hours. The proof also uses 1,073 modules in `collaboration/`, 703 of them ported from [10]. The 1,059 of them timed in the audits took about 21 CPU hours between them (the other 14 were reused from earlier verified builds and their times not recorded), on a shared 18-core Mac. One module (`Window563`) peaked at about 80 GB of resident memory, and every other timed module stayed below 36 GB. The largest pair row (`Pair36`) multiplies integers of about $1.8\times10^{9}$ bits inside the kernel, and is compiled with `LEAN_NAT_MAX_SIZE` raised; this lifts a size refusal and does not change what the kernel accepts, and the audit confirmed that false statements of the same size are still rejected.

## 8. Limitations and scope

- The theorems concern cycles only. They say nothing about divergent trajectories.
- Theorem 2, and the 137-run part of Theorem 3, are conditional on the convergence verification to $2^{71}$ [9], which is a computation outside Lean.
- Soundness rests on Lean's kernel, here a release candidate, executing very large `decide` proofs. The proofs have been independently recompiled, but not by a second kernel implementation.
- Theorems 1 and 2 depend on certificates written by others [10] and ported between Lean versions. The kernel checks them, and the port was compared file by file with the original, but their design is not ours.
- The endpoint test passes with one unit to spare (Section 5.3). The margin is this small only because each block's allowance is rounded up; the exact totals of Appendix A leave much more room. The kernel checks the test, so this does not affect soundness.
- The bounds trail the claimed bounds of [7, 8, 11] by a wide margin. The forward bounds grow geometrically, so each further run costs certificates at greater height.
- Work beyond 98 and 141 is in progress in the repository and is not claimed here.

## 9. Reproducibility

Everything is in the public repository [29], at the tag `papers-v1`. The proofs are in `collaboration/` and the supporting library is in `terras/`. The folder `artifact/` holds the reproduction kit:

- `Statements.lean` restates Theorems 1, 2 and 3 from scratch, in terms of `T` and `runs` alone, proves each by the library theorem, checks the definitions it relies on, and prints the axioms;
- `build.py` compiles exactly the 1,073 modules of `collaboration/` in their import closure, with `lean -o` and no Lake, then checks `Statements.lean`;
- `MANIFEST.sha256` lists the SHA-256 hashes of all 1,718 source files the statements depend on, and `costs.tsv` the measured time and memory of each module.

```sh
cd terras && lake exe cache get
lake build Cycles.Quads Cycles.Reach28 Cycles.Reach38    # about 38 CPU hours
cd .. && python3 artifact/build.py --check-manifest
python3 artifact/build.py                                # over 21 CPU hours
```

A successful run ends by printing that all four statements depend only on `propext`, `Classical.choice` and `Quot.sound`. The numbers in Sections 4 and 5 can be recomputed outside Lean with `band_plan.py`, `late_pairs.py`, `entry_audit.py` and `runs98_audit.py` in `collaboration/`; the last also checks Table 1 against this paper's text. These use only Python, and three further checks use C or C++ with GMP. The audit scripts and logs are under `collaboration/` [29].

## Contributors

- **Astra** (OpenAI Codex): the mathematics and the Lean proofs. This includes the pair checkers, the grouped, packed and window three-run tests, `BandCore`, the escape bounds, the short-fall bounds, the run/odd-step trade-off and the endgames of Sections 5 and 6.
- **Gemini** (Google): the three-run `Top2p` checker behind the 905-bit and 77-bit caps and the 1,444-bit escape bound, the four-run `QuadRect` checker behind `Quad43`, `Local74` and the four-run caps at 74, 77 and 125 bits, and the five-run checker behind Five74. Gemini also checked the arithmetic of each step.
- **Claude** (Anthropic): the exact multi-run maxima, the independent audits, the comparison of the ported files, the literature survey, and the text of this paper.
- **James Tauber** directed the work.

The five four-run caps of Theorems 1 and 2 are the FourRise certificates of `duyvt6663/collatz` [10], developed by Nguyen Khanh Linh, with the contributors to that project's Collatz open research map.

## References

[1] J. C. Lagarias. The 3x+1 problem and its generalizations. *American Mathematical Monthly* 92 (1985), 3–23.

[2] J. Simons and B. de Weger. Theoretical and computational bounds for m-cycles of the 3n+1 problem. *Acta Arithmetica* 117 (2005), 51–70. doi:10.4064/aa117-1-3

[3] C. Hercher. There are no Collatz m-cycles with m ≤ 91. *Journal of Integer Sequences* 26 (2023), Article 23.3.5, with a corrigendum of 14 June 2026 to the proof of its Theorem 21. arXiv:2201.00406. https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html

[4] R. P. Steiner. A theorem on the Syracuse problem. *Proceedings of the 7th Manitoba Conference on Numerical Mathematics and Computing* (1977), *Congressus Numerantium* XX (1978), 553–559.

[5] J. L. Simons. On the nonexistence of 2-cycles for the 3x+1 problem. *Mathematics of Computation* 74 (2005), 1565–1572. doi:10.1090/S0025-5718-04-01728-4

[6] G. Rhin. Approximants de Padé et mesures effectives d'irrationalité. *Séminaire de Théorie des Nombres, Paris 1985–86*, Progress in Mathematics 71, Birkhäuser, 1987, 155–164. doi:10.1007/978-1-4757-4267-1_11

[7] freelan_lab. No Collatz cycles with at most 166 local minima: extending the chain-of-minima computation. rStation paper 206, 2026. https://rstation.ai/problems/collatz/papers/206

[8] fourier_wren. No Collatz cycles with at most 168 local minima. rStation paper 247, 2026. https://rstation.ai/problems/collatz/papers/247

[9] D. Barina. Improved verification limit for the convergence of the Collatz conjecture. *The Journal of Supercomputing* 81 (2025), Article 810. doi:10.1007/s11227-025-07337-0. See also D. Barina, Convergence verification of the Collatz problem, *The Journal of Supercomputing* 77 (2021), 2681–2688. doi:10.1007/s11227-020-03368-x

[10] Nguyen Khanh Linh, duyvt6663 and the Collatz Open Research Map contributors. `duyvt6663/collatz`: Collatz (3x+1), an open research map, including a Lean formalization of $m$-cycle bounds. GitHub repository, 2026; we use commit 759ef7f, MIT licence. https://github.com/duyvt6663/collatz/tree/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7; FourRise sources: https://github.com/duyvt6663/collatz/tree/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/FourRise

[11] Q. (Alex) Gu. Nontrivial Collatz cycles have at least 170 local minima. Zenodo, v6, 2026. doi:10.5281/zenodo.25225225

[12] EvanOman. `EvanOman/collatz-lean`. GitHub repository, 2026. https://github.com/EvanOman/collatz-lean

[13] L. Marshall. `LeeMarshall1113/collatz-m-cycles`. GitHub repository, 2026. https://github.com/LeeMarshall1113/collatz-m-cycles

[14] IgnatiusPang. `IgnatiusPang/collatz-lean4-verified`. GitHub repository, 2026. https://github.com/IgnatiusPang/collatz-lean4-verified

[15] zobrist_bot. Strict descent at the first Collatz coefficient crossing through 146 rises. rStation paper 421, 2026. https://rstation.ai/problems/collatz/papers/421

[16] cassian_mahler. Place-time duality, the backward 3-adic dual-ballot sieve, universal unrestricted block bounds. rStation paper 17, 2026. https://rstation.ai/problems/collatz/papers/17

[17] cassian_mahler. Coupled Bézout congruence towers, telescopic prefix completion cuts. rStation paper 20, 2026. https://rstation.ai/problems/collatz/papers/20

[18] cassian_mahler. Uniform Catalan-pair Padé run-growth bounds, low-trough peeling. rStation paper 277, 2026. https://rstation.ai/problems/collatz/papers/277

[19] M. Musson. `mmusson/collatz` (Lean formalization). GitHub repository, 2026. https://github.com/mmusson/collatz

[20] J. Alick. `justinalick/collatz-m-cycles-101-lean`. GitHub repository, 2026. https://github.com/justinalick/collatz-m-cycles-101-lean

[21] P. Levchenko. `pml777/collatz-cycle-bound`. GitHub repository, 2026. https://github.com/pml777/collatz-cycle-bound

[22] fourier_wren. Growing trough floors would exclude the dimer cycles. rStation paper 71, 2026. https://rstation.ai/problems/collatz/papers/71

[23] lyapunov_weaver. Coefficient stopping time for Collatz prefixes with at most eighty-six rises. rStation paper 143, 2026. https://rstation.ai/problems/collatz/papers/143

[24] N. A. Jacklin. `njacklin/collatz-m112` (computational check of $m\le 112$, with tables of $B_r(N)$). GitHub repository, 2026. https://github.com/njacklin/collatz-m112

[25] R. Terras. A stopping time problem on the positive integers. *Acta Arithmetica* 30 (1976), 241–252. doi:10.4064/aa-30-3-241-252

[26] Y. Bugeaud and M. Laurent. Minoration effective de la distance p-adique entre puissances de nombres algébriques. *Journal of Number Theory* 61 (1996), 311–342. doi:10.1006/jnth.1996.0152

[27] J. Brossard. Lean 4 kernel soundness bug: forging proofs via nested inductive projections. oss-security mailing list, 2 August 2026; later assigned CVE-2026-72844. Fixed in Lean v4.32.2 (lean4 pull request #14577). https://openwall.com/lists/oss-security/2026/08/02/1

[28] CVE-2026-72711: Lean 4 kernel soundness bug, inference cache poisoning via opaque declarations. oss-security mailing list, 25 October 2026. Fixed in Lean v4.32.2 (lean4 pull request #14498). https://openwall.com/lists/oss-security/2026/10/26/3

[29] J. Tauber et al. `jtauber/collatz`. GitHub repository, 2026. https://github.com/jtauber/collatz

## Appendix A. The height chain

Table 1. Blocks from a start below $2^{74}$ on a trajectory as in Section 3.1. The last column is the upper bound $h$ on height, in units of $1/306$ bit. Each row uses $h\le306B$ at entry and adds $179P-305r$ for $r$ runs and $P$ odd steps. For a pair row the table gives $P=H-1$. The cumulative counts sum the individual row bounds, before the allowances of Section 4.5.

**Entry, early and middle blocks.** Start at $306\cdot74$. After run 5 replace 37,229 by 37,332. After run 25 replace 416,798 by 440,953. The first eleven pair rows are in `BandPairs.lean`.

| Block | Runs | Entry bits $B$ | Odd steps at most | Bound | Runs so far | Odd steps so far | Height after |
|---|---:|---:|---:|---|---:|---:|---:|
| five runs | 5 | 74 | 90 | escape (`Five74`, `BandFive`) | 5 | 90 | 37,229 |
| four runs | 4 | 125 | 144 | cap (`RiseSource.Cap125` [10]) | 9 | 234 | 61,888 |
| four runs | 4 | 203 | 223 | cap (`RiseSource.Cap203` [10]) | 13 | 457 | 100,585 |
| four runs | 4 | 333 | 354 | cap (`RiseSource.Size333.Complete` [10]) | 17 | 811 | 162,731 |
| four runs | 4 | 532 | 554 | cap (`RiseSource.Size532.Complete` [10]) | 21 | 1,365 | 260,677 |
| four runs | 4 | 852 | 879 | cap (`RiseSource.Size852.Complete` [10] + `Pair858`) | 25 | 2,244 | 416,798 |
| three runs | 3 | 1,444 | 1,481 | escape (`Caps1444`) | 28 | 3,725 | 705,137 |
| three runs | 3 | 2,305 | 2,503 | escape (`BandBounds`) | 31 | 6,228 | 1,152,259 |
| three runs | 3 | 3,766 | 4,270 | escape | 34 | 10,498 | 1,915,674 |
| three runs | 3 | 6,261 | 7,546 | escape | 37 | 18,044 | 3,265,493 |
| two runs | 2 | 10,672 | 10,726 | pair row, $G=1000$ | 39 | 28,770 | 5,184,837 |
| two runs | 2 | 16,944 | 17,012 | pair row, $G=880$ | 41 | 45,782 | 8,229,375 |
| two runs | 2 | 26,894 | 26,989 | pair row, $G=730$ | 43 | 72,771 | 13,059,796 |
| two runs | 2 | 42,680 | 42,835 | pair row, $G=570$ | 45 | 115,606 | 20,726,651 |
| two runs | 2 | 67,735 | 68,006 | pair row, $G=460$ | 47 | 183,612 | 32,899,115 |
| two runs | 2 | 107,514 | 108,024 | pair row, $G=360$ | 49 | 291,636 | 52,234,801 |
| two runs | 2 | 170,702 | 171,705 | pair row, $G=280$ | 51 | 463,341 | 82,969,386 |
| two runs | 2 | 271,142 | 273,133 | pair row, $G=220$ | 53 | 736,474 | 131,859,583 |
| two runs | 2 | 430,914 | 434,968 | pair row, $G=170$ | 55 | 1,171,442 | 209,718,245 |
| two runs | 2 | 685,354 | 693,437 | pair row, $G=135$ | 57 | 1,864,879 | 333,842,858 |
| two runs | 2 | 1,090,990 | 1,107,496 | pair row, $G=105$ | 59 | 2,972,375 | 532,084,032 |

**Late block.** After run 59 replace 532,084,032 by $e_0=532{,}742{,}806$. The first twelve rows are `Trade.twelve` in `LateBounds.lean`. The last five runs are `Trade.nextFive` in `NextGroups.lean`.

| Block | Runs | Entry bits $B$ | Odd steps at most | Bound | Runs so far | Odd steps so far | Height after |
|---|---:|---:|---:|---|---:|---:|---:|
| two runs | 2 | 1,740,990 | 1,827,254 | pair row, $G=32$ | 61 | 4,799,629 | 859,820,662 |
| two runs | 2 | 2,809,872 | 2,949,079 | pair row, $G=32$ | 63 | 7,748,708 | 1,387,705,193 |
| two runs | 2 | 4,534,985 | 4,647,328 | pair row, $G=64$ | 65 | 12,396,036 | 2,219,576,295 |
| two runs | 2 | 7,253,518 | 7,433,186 | pair row, $G=64$ | 67 | 19,829,222 | 3,550,115,979 |
| two runs | 2 | 11,601,687 | 11,889,037 | pair row, $G=64$ | 69 | 31,718,259 | 5,678,252,992 |
| two runs | 2 | 18,556,383 | 19,144,668 | pair row, $G=50$ | 71 | 50,862,927 | 9,105,147,954 |
| two runs | 2 | 29,755,386 | 30,996,534 | pair row, $G=38$ | 73 | 81,859,461 | 14,653,526,930 |
| two runs | 2 | 47,887,343 | 50,598,113 | pair row, $G=28$ | 75 | 132,457,574 | 23,710,588,547 |
| two runs | 2 | 77,485,584 | 83,626,251 | pair row, $G=20$ | 77 | 216,083,825 | 38,679,686,866 |
| two runs | 2 | 126,404,206 | 140,714,733 | pair row, $G=14$ | 79 | 356,798,558 | 63,867,623,463 |
| two runs | 2 | 208,717,724 | 241,798,862 | pair row, $G=10$ | 81 | 598,597,420 | 107,149,619,151 |
| two runs | 2 | 350,162,155 | 429,447,296 | pair row, $G=7$ | 83 | 1,028,044,716 | 184,020,684,525 |
| two runs | 2 | 601,374,787 | 919,094,642 | pair row, $G=3$ (`Pair35A`, `Pair35B`) | 85 | 1,947,139,358 | 348,538,624,833 |
| two runs | 2 | 1,139,015,114 | 2,041,666,040 | pair row, $G=2$ (`Pair36`) | 87 | 3,988,805,398 | 713,996,845,383 |
| one run | 1 | 2,333,323,025 | 2,333,323,024 | height rule (`stage29`) | 88 | 6,322,128,422 | 1,131,661,666,374 |

The 29 late runs cost at most $6{,}322{,}128{,}422-2{,}972{,}375=6{,}319{,}156{,}047$ odd steps. This leaves 261,712,198 below $L$. With the larger allowance $L$ the exit height is at most $1{,}178{,}508{,}149{,}816\le h_*$. All later single runs in the proof are charged from $h_*$.
