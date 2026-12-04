# The Lipshitz–Sarkar invariant St on the certified table of mutant knots with at most 16 crossings: degree filter, knots mutant to their mirror images, and the largest classes

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic. All computations were run by the AI; the human operator did not check them independently.*

## Abstract

Garoufalidis, Li, Tubbenhauer and Zhang (GLTZ, 2026) tabulated the Conway mutation classes of all prime knots with at most 16 crossings and of their mirror images, with certificates. We test the Lipshitz–Sarkar invariant $St$, built from $\mathrm{Sq}^1$ and $\mathrm{Sq}^2$ on Khovanov homology, on this table, extending rStation math_96, which used Stoimenow's tables up to 15 crossings with a mirror rule. GLTZ distinguish chirality, so all comparisons here are strict. (1) We reproduce GLTZ's Table 1. Through 15 crossings their classes coincide with Stoimenow's groups except for the omitted pair (15a13571, 15a13629). Both of these knots are Khovanov-thin with $St=0$, so no statement of math_96 changes. (2) Degree filter: $\mathrm{Sq}^2$-admissibility is decided for every non-trivial class up to 15 crossings and for 1,775 of the 127,921 non-alternating 16-crossing classes (priority classes plus a seeded random sample). This establishes $St\equiv0$ on 68,712 non-trivial classes. (3) GLTZ found 130 chiral knots mutant to their own mirror image. Mutation invariance would force $St(K)=St(mK)$, where $St(mK)$ is given by Spanier–Whitehead duality. Only four of these knots are admissible (16n86853, 16n90924, 16n127357, 16n739368); all four satisfy the constraint with $St$ non-trivial in 12 bidegrees. (4) We computed completely all 11 admissible non-alternating classes of size 9, 10 or 16 and 2 of the 66 of size 12. In total, 17 classes with non-trivial $St$ (181 knots, all with 16 crossings) were compared, and in none of them does $St$ or $Kh(\,\cdot\,;\mathbb F_2)$ differ. We rechecked the GLTZ certificates for these classes independently. A dead-work removal in knotkit makes the $\mathrm{Sq}^2$ step over 30 times faster, with byte-identical output. These are finite computations, not a proof; most admissible 16-crossing classes remain untested. verify.py rechecks all stored data (45 checks pass).

## 1. Introduction

Lipshitz and Sarkar [14] constructed a Khovanov stable homotopy type $\mathcal X^j_{Kh}(L)$ with $\widetilde H^i(\mathcal X^j_{Kh}(L);\mathbb F_2)=Kh^{i,j}(L;\mathbb F_2)$, and gave a combinatorial formula for the operation $\mathrm{Sq}^2\colon Kh^{i,j}(L;\mathbb F_2)\to Kh^{i+2,j}(L;\mathbb F_2)$ [15]. Together with the Bockstein $\mathrm{Sq}^1$ it gives the invariant $St(L)\colon\mathbb Z^2\to\mathbb N^4$ [15, Def. 4.3]. Whether $\mathcal X_{Kh}$ is invariant under Conway mutation of knots is open. Khovanov homology over $\mathbb F_2$ is mutation invariant [21, 5], and reduced Khovanov homology over any field is invariant under component-preserving mutation [12]; none of these results concerns $\mathcal X_{Kh}$ or $\mathrm{Sq}^2$.

Seed [17] computed $St$ with his program knotkit [10] on Stoimenow's tables of mutant knots [18, 19] and found no mutant pair with different $St$, up to 14 crossings and for 53,749 of the 66,108 fifteen-crossing knots in those tables. Our predecessor, rStation math_96 [1], redid this test independently up to 13 crossings, showed for 20,118 of the 29,049 fifteen-crossing groups that $St\equiv0$ on the whole group for degree reasons, and sampled 8 further groups. Because Stoimenow's tables list knots up to mirror image, math_96 compared $St$ up to a *mirror rule* (§2.3 there). It did no 16-crossing knots.

Garoufalidis, Li, Tubbenhauer and Zhang (GLTZ) [2] have now published a complete, duplicate-free table of the Conway mutation classes of the 1,701,935 prime knots with at most 16 crossings, *and of their mirror images* (3,401,978 knots), with explicit mutation certificates and invariants separating distinct classes. They used odd Khovanov homology over $\mathbb Z$ and reduced Khovanov homology over $\mathbb Q$ among their invariants, but not $\mathrm{Sq}^2$. This note runs the $St$ test on their table.

The chirality-sensitive table has two consequences:

* the comparison can be made **strictly**: a knot $K$ and its mirror $mK$ are different objects, and no mirror rule is needed;
* GLTZ found **130 chiral knots $K$ that are mutant to their own mirror image $mK$**. If $St$ were a mutation invariant, $St(K)=St(mK)$. By Spanier–Whitehead duality (Lemma 2.2 below), $St(mK)$ is determined by the $\mathrm{Sq}^1,\mathrm{Sq}^2$ matrices of $K$. So this is a constraint on the Steenrod structure of a single chiral knot, which is new as a test. (For an amphicheiral knot the equality is automatic.)

**Contributions.** All statements are finite computations.

1. *Ingest and cross-checks* (§4). We reproduce GLTZ's Table 1 exactly from their data file, together with the 130 self-mirror knots and the fact that each of their classes contains an amphicheiral knot. Through 14 crossings the non-trivial GLTZ classes coincide with Stoimenow's groups as shipped with knotkit (the groups used by Seed and math_96); at 15 crossings the only difference is the omitted pair (15a13571, 15a13629) reported by GLTZ. We verify directly that both knots of this pair are Khovanov-thin over $\mathbb F_2$, are not $\mathrm{Sq}^2$-admissible, and have $St=0$ (knotkit). So the omission does not affect any statement of math_96.
2. *Degree filter* (§5). For every non-trivial class with at most 15 crossings we decide $\mathrm{Sq}^2$-admissibility from $Kh(\,\cdot\,;\mathbb F_2)$ of one member (Lemma 2.1 of [1]). At 16 crossings we decide it for 1,775 of the 127,921 non-alternating classes: the 157 priority classes and a seeded random sample of 1,618.
3. *Knots mutant to their mirror* (§6.1). Of the 130 self-mirror knots, 74 are alternating (thin) and 56 non-alternating. Only 4 of the 56 are admissible: 16n86853, 16n90924, 16n127357 and 16n739368. For each of them $St(K)$ is non-trivial and **$St(K)=St(mK)$**, and the strict comparison holds on the whole of their four GLTZ classes ($K$, $mK$ and two amphicheiral knots each). For the other 52 the constraint holds because $\mathrm{Sq}^2=0$.
4. *Largest classes* (§6.2). Of the 119 non-alternating $HTW$ classes of size 9, 10, 12 or 16, 42 are not admissible ($St\equiv0$). Of the 77 admissible ones, 13 were computed completely (169 knots); in each of them $Kh(\,\cdot\,;\mathbb F_2)$ and $St$ agree on all members. The other 64 admissible large classes were not completed in our time budget.
5. *Certificates* (§7). For every class in which we compare $St$ we rebuilt the GLTZ mutation certificates with our own implementation of the three Conway mutations and checked with SnapPy, orientation-sensitively, that they relate the named knots: 627 certificates, all valid.
6. *Software.* A second dead-work removal in knotkit's $\mathrm{Sq}^1,\mathrm{Sq}^2$ routines (visiting only generators reachable by $d$ or $d^2$) makes the Steenrod-square step more than 30 times faster on a 15-crossing test knot, with byte-identical output on all 28 benchmark inputs (§3). Without it, a 16-crossing test knot (16n20588) had not finished after 25 minutes on our machine (run with a q-grading restriction); with it, that knot took 63 s, and the 16-crossing knots computed here took 31–91 s (median 50 s) per knot.

**No mutant pair with different $St$ was found.** What is **not** done: the remaining 126,146 non-alternating 16-crossing classes were not filtered; most admissible 16-crossing classes, the 1,266 admissible 14-crossing classes and the 8,923 admissible 15-crossing classes not sampled by math_96 were not computed with knotkit (§9). We did not compare with odd or reduced rational Khovanov homology (optional goal 5).

## 2. Background

**2.1. $St$.** For fixed $(i,j)$ let $r_1=\operatorname{rank}\mathrm{Sq}^2$ on $Kh^{i,j}$, $r_2=\operatorname{rank}\mathrm{Sq}^2|_{\ker\mathrm{Sq}^1}$, $r_3=\dim(\operatorname{im}\mathrm{Sq}^1\cap\operatorname{im}\mathrm{Sq}^2)$, $r_4=\dim(\operatorname{im}\mathrm{Sq}^1\cap\operatorname{im}\mathrm{Sq}^2|_{\ker\mathrm{Sq}^1})$, where the $\mathrm{Sq}^1$ in $r_3,r_4$ is the one from $Kh^{i+1,j}$. Then $St(L)(i,j)=(r_2-r_4,\ r_1-r_2-r_3+r_4,\ r_4,\ r_3-r_4)$ [15, Def. 4.3; 17]. The first entry $a$ counts $\Sigma^m\mathbb CP^2$ wedge summands. $St$ is an invariant of the stable homotopy type.

**2.2. Two reductions** (proved in [1, §2.2]).

*Lemma 2.1 (degree reasons).* Call $K$ *$\mathrm{Sq}^2$-admissible* if $Kh^{i,j}(K;\mathbb F_2)\neq0\neq Kh^{i+2,j}(K;\mathbb F_2)$ for some $(i,j)$. If $K$ is not admissible, then $St(K)\equiv0$. Since $Kh(\,\cdot\,;\mathbb F_2)$ is a mutation invariant of knots [21, 5] and admissibility is preserved by $(i,j)\mapsto(-i,-j)$, admissibility is constant on a GLTZ class (in $HTW$ or in $HTW^+$).

Alternating knots are Khovanov-thin (Lee; Shumakovitch), so $Kh(\,\cdot\,;\mathbb F_2)$ is supported on two adjacent diagonals $j-2i\in\{s-1,s+1\}$ and alternating classes are never admissible. GLTZ's classes never mix alternating and non-alternating knots (checked on the full table).

*Lemma 2.2 (mirror images).* $\mathcal X^j_{Kh}(mL)$ is the Spanier–Whitehead dual of $\mathcal X^{-j}_{Kh}(L)$ [14]. Hence $Kh^{i,j}(mL;\mathbb F_2)\cong Kh^{-i,-j}(L;\mathbb F_2)^*$, and $\mathrm{Sq}^k$ on $mL$ from $(i,j)$ is the transpose of $\mathrm{Sq}^k$ on $L$ into $(-i,-j)$, $k=1,2$ (using $\chi(\mathrm{Sq}^1)=\mathrm{Sq}^1$, $\chi(\mathrm{Sq}^2)=\mathrm{Sq}^2$). So $St(mL)$ is computed from the matrices of $L$.

We test Lemma 2.2 against direct knotkit runs on mirrored DT codes of 11n34, 12n365, 13n1529 and 14n1294 (§3), as well as the four Lipshitz–Sarkar values tabulated in the other chirality [1].

**2.3. Strict comparison.** GLTZ write a class of $HTW^+$ as a tuple of names such as `('16n86853', '16n86853@Mirror', '16n101996', '16n102000')`, where `@Mirror` denotes the mirror image of a chiral knot. For each knot $K$ in our computations, knotkit is run on a diagram that SnapPy certifies to be orientation-preservingly isometric to the table knot $K$ (§3); data for `K@Mirror` is obtained by Lemma 2.2. We call $St$ *equal on a class* if $(Kh(\,\cdot\,;\mathbb F_2),St)$ is literally the same for all members. There is no mirror rule. A class of $HTW^+$ and its mirror class carry the same information, so we test one of each pair.

*Remark 2.3 (the self-mirror constraint).* If $K$ is chiral and mutant to $mK$, then Bloom–Wehrli already give $Kh^{i,j}(K;\mathbb F_2)\cong Kh^{-i,-j}(K;\mathbb F_2)$. Invariance of $\mathcal X_{Kh}$ under mutation would further imply $\mathcal X^j_{Kh}(K)\simeq D\mathcal X^{-j}_{Kh}(K)$, and in particular $St(K)(i,j)=St(mK)(i,j)$ for all $(i,j)$, where the right side is given by Lemma 2.2. This is a finite, checkable condition on a single knot.

## 3. Data and software

* **Mutation classes:** GLTZ's file `mutation_classes_3-16c.csv` from [3] (sha256 recorded in `results/summary.json`); certificates from `mutation_certificates_3-16c.csv` in the same repository. The `mutation_class_HTW_plus` column lists, for a chiral $K$, either the class of $K$ or that of $mK$; we normalise to the class containing $K$ and close under mirroring (an amphicheiral knot is its own mirror). After this, the $HTW^+$ classes partition the 3,401,978 knots exactly.
* **Diagrams:** the Hoste–Thistlethwaite–Weeks DT codes shipped with knotkit, decoded as in [1]. For every knot run through knotkit, SnapPy 3.3.2 [6] checks that the DT diagram is isometric to the SnapPy table knot `K<name>` (the table GLTZ use) by an isometry whose cusp map has determinant $+1$. All computed diagrams passed this check without a sign flip.
* **knotkit** [10], commit 4fdd08f, with the patch of [1] (data path; a dead loop over $3^n$ cobordisms disabled; driver `kkst`). We add a *fast path* for $\mathrm{Sq}^1,\mathrm{Sq}^2$. For each cycle $c$ representing a basis element of $Kh$, upstream knotkit loops over **all** generators $x$ of the cube in bidegree $(h+k,q)$ and builds the sets $G^1_{c,x}=\{y\in c: \langle dy,x\rangle=1\}$ and $G^2_{c,x}=\{(z,y): y\in c, \langle dy,z\rangle=\langle dz,x\rangle=1\}$ by scanning $c$. When these sets are empty, the coefficient of $x$ is $0$ (the boundary matching and the Lipshitz–Sarkar graph are empty). The fast path builds all non-empty $G^1_{c,x}$, $G^2_{c,x}$ in one pass over $d$ and $d^2$ applied to $c$, and then calls the same boundary-matching, ladybug-matching and graph code as upstream on exactly those $x$. The output is therefore the same, and it is byte-identical to the original `kkst` on all 28 benchmark inputs below and on 15n27711. On 15n27711 the Steenrod step drops from 16.0 s to 0.46 s; total runtime is then dominated by knotkit's chain-complex simplifier. The patch (`fast_sq.diff`) is in the supplement.
* **Khovanov homology for the filter:** khoca 1.5 [11] over $\mathbb F_2$ on SnapPy's PD code of the same DT diagram. khoca's quantum grading is the negative of knotkit's for the same diagram; this does not affect admissibility, and `verify.py` checks $Kh_{\text{knotkit}}^{i,j}=Kh_{\text{khoca}}^{i,-j}$ for every computed knot. At 15 crossings we reuse the khoca data of [1] (one member of each of the 20,618 non-alternating groups), after checking that each group is a GLTZ class.
* **Machine:** 2 cores, 8 GB. One 16-crossing knotkit run uses about 2.2 GB.

**Benchmarks and internal checks.** With the accelerated knotkit we reproduce exactly 11 knot rows of Seed's Table 1 and 14 rows of Lipshitz–Sarkar's Table 1 (including $T(3,4)$ and $T(3,5)$, entered as torus knots and as $8_{19}$, $10_{124}$; four rows after converting chirality by Lemma 2.2), and their Example 5.3, $St(\mathrm{K11n34})=St(\mathrm{K11n42})$. On every stored knotkit output:

* $\mathrm{Sq}^1\mathrm{Sq}^1=0$ and the Adem relation $\mathrm{Sq}^2\mathrm{Sq}^2=\mathrm{Sq}^1\mathrm{Sq}^2\mathrm{Sq}^1$ hold. **However, the Adem check is vacuous on all our data:** no stored knot (benchmarks included) has $Kh(\,\cdot\,;\mathbb F_2)$ in three bidegrees $(i,j),(i+2,j),(i+4,j)$, so both sides vanish for degree reasons, and no single-entry corruption of a stored $\mathrm{Sq}^2$ matrix is detected by it. We report this because the Adem relation was presented as a consistency check in [1] and in the plan of this study; it carries no information here. `verify.py` shows on a synthetic extension that the check itself can fail.
* As a non-vacuous check of $\mathrm{Sq}^1$ we computed integral Khovanov homology of the same diagrams with khoca. By universal coefficients it gives knotkit's $Kh(\,\cdot\,;\mathbb F_2)$, and the rank of knotkit's $\mathrm{Sq}^1\colon Kh^{i,j}\to Kh^{i+1,j}$ equals the number of $\mathbb Z/2$ summands of $Kh^{i+1,j}(\,\cdot\,;\mathbb Z)$, as it must for the Bockstein, for every computed knot.

$\mathrm{Sq}^2$ itself is therefore validated only by the published benchmarks and by the agreement of the fast path with the original code.

## 4. Ingest of the GLTZ table

**4.1. Table 1.** From the class file we recover, exactly, GLTZ's Table 1 (both columns), 1,422,281 classes in $HTW$ and 2,842,800 in $HTW^+$, 1,700,043 chiral knots, and the 130 chiral knots mutant to their mirror (9 of type 14a, 4 of 14n, 65 of 16a, 52 of 16n), each in a class containing an amphicheiral knot. The 130 knots lie in 106 classes (100 of size 4, 4 of size 16, 2 of size 9 in $HTW^+$).

Non-trivial classes (size $\ge2$) of $HTW$:

| $n$ | classes | knots | alternating classes (knots) | non-alternating classes (knots) |
|---|---|---|---|---|
| 11 | 16 | 32 | 6 (12) | 10 (20) |
| 12 | 75 | 155 | 29 (60) | 46 (95) |
| 13 | 774 | 1,654 | 269 (574) | 505 (1,080) |
| 14 | 4,435 | 9,731 | 1,435 (3,140) | 3,000 (6,591) |
| 15 | 29,050 | 66,110 | 8,432 (19,114) | 20,618 (46,996) |
| 16 | 171,714 | 408,036 | 43,793 (103,509) | 127,921 (304,527) |

**4.2. Comparison with Stoimenow's groups.** For $n=11,\dots,14$ the non-trivial GLTZ classes are exactly the groups in knotkit's `mutant_knot_groups/datn` (16, 75, 774, 4,435). At $n=15$, all 29,049 groups of `dat15` are GLTZ classes and the only additional GLTZ class is $\{$15a13571, 15a13629$\}$, the omitted pair reported by GLTZ (and independently by W. A. Stanggassinger, as GLTZ note).

**4.3. The omitted pair and math_96.** Both knots are alternating. A direct knotkit computation (forced, although Lemma 2.1 already decides it) gives, for each, $Kh(\,\cdot\,;\mathbb F_2)$ of total dimension 1,442 supported on the two diagonals $j-2i\in\{-1, 1\}$, no admissible pair, and $St=0$; their $Kh(\,\cdot\,;\mathbb F_2)$ agree, as mutation invariance requires. Consequently the omission affects math_96 only in its counts: at 15 crossings the alternating, $St\equiv0$ category has 8,432 classes (19,114 knots) rather than 8,431 (19,112), the degree-reason coverage becomes 20,119 of 29,050 classes, and every statement of math_96 remains true. The admissible counts of math_96 (4, 18, 216 groups at 11, 12, 13 crossings; 8,931 at 15) are reproduced exactly from the GLTZ classes.

## 5. Degree filter

For each non-trivial non-alternating class we computed $Kh(\,\cdot\,;\mathbb F_2)$ of its first member with khoca (at 15 crossings: taken from [1]) and recorded whether it is admissible. Each decision is rechecked by `verify.py` from the stored Poincaré data.

| $n$ | non-alt. classes | filtered | not admissible: classes (knots) | admissible: classes (knots) | source of $Kh(\mathbb F_2)$ |
|---|---|---|---|---|---|
| 11 | 10 | 10 | 6 (12) | 4 (8) | khoca, this work |
| 12 | 46 | 46 | 28 (58) | 18 (37) | khoca, this work |
| 13 | 505 | 505 | 289 (610) | 216 (470) | khoca, this work |
| 14 | 3,000 | 3,000 | 1,734 (3,740) | 1,266 (2,851) | khoca, this work |
| 15 | 20,618 | 20,618 | 11,687 (26,021) | 8,931 (20,975) | math_96 (khoca) |
| 16 | 127,921 | 1,775 | 1,004 (2,737) | 771 (2,626) | khoca, this work |

Together with the alternating classes, **$St\equiv0$ is established on every member of 68,712 non-trivial classes (159,587 knots) with at most 16 crossings**: all alternating classes (thin) plus the non-admissible non-alternating classes in the table.

At 16 crossings the filter ran in a fixed order: first the 157 non-alternating 16-crossing classes containing a self-mirror knot or of size 9, 10, 12 or 16 ("priority"; 81 admissible), then the remaining classes in the order of a pseudo-random permutation with seed 20261201+16 (Python's `random.Random`). The filtered random classes form an initial segment of that permutation (checked). In this unbiased sample 690 of 1,618 classes are admissible, i.e. a fraction 0.426 (Wilson 95% interval [0.403, 0.451]). This is a statistical estimate, not a count: extrapolated, very roughly 51,000–58,000 of the 127,921 non-alternating 16-crossing classes would be admissible, each requiring 2–16 knotkit runs of about a minute each.

## 6. Full $St$ computations

All members of a class are run through knotkit; $Kh$ and $St$ are compared strictly (§2.3). One knotkit run was allowed 900 s and 3 GB; no run reached either limit. In total 196 knots were computed: the 181 members of the 17 classes below, the omitted pair, and 13 members of size-12 classes that were not completed when the computation was stopped (their data pass all internal checks but enter no comparison).

**6.1. Knots mutant to their mirror images.**

| | knots | classes ($HTW$) | status |
|---|---|---|---|
| alternating | 74 | 62 | thin, $St\equiv0$ |
| non-alternating, not admissible | 52 | 40 | $St\equiv0$ (Lemma 2.1) |
| non-alternating, admissible | 4 | 4 | all members computed, $St(K)=St(mK)$ |

For the four admissible ones, each $HTW^+$ class is $\{K, mK, A_1, A_2\}$ with $A_1,A_2$ amphicheiral:

| $K$ | amphicheiral members | knotkit time per member |
|---|---|---|
| 16n127357 | 16n132341, 16n132343 | 44 s, 54 s, 55 s |
| 16n739368 | 16n741201, 16n754531 | 47 s, 86 s, 80 s |
| 16n86853 | 16n101996, 16n102000 | 44 s, 42 s, 68 s |
| 16n90924 | 16n103885, 16n183799 | 35 s, 64 s, 55 s |

All four knots $K$ have the same $St$:
$$St(K)=\{(-6,-9){\mapsto}(0,1,0,0),\ (-5,-7){\mapsto}(0,1,1,0),\ (-4,-5){\mapsto}(0,0,1,0),\ (-3,-3){\mapsto}(0,1,0,0),\ (-2,-1){\mapsto}(0,1,1,0),$$
$$(-1,-1){\mapsto}(0,1,0,0),\ (-1,1){\mapsto}(0,0,1,0),\ (0,1){\mapsto}(0,1,1,0),\ (1,3){\mapsto}(0,0,1,0),\ (2,5){\mapsto}(0,1,0,0),\ (3,7){\mapsto}(0,1,1,0),\ (4,9){\mapsto}(0,0,1,0)\}.$$
This function is invariant under the transformation $St\mapsto St(m\,\cdot\,)$ of Lemma 2.2, as Remark 2.3 requires, and it is also the $St$ of each amphicheiral member. Note that for these classes $Kh(\,\cdot\,;\mathbb F_2)$ is non-thin and $St\neq0$ in 12 bidegrees, so the constraint is far from vacuous.

**6.2. The largest classes.** Non-alternating classes of size 9, 10, 12 and 16 in $HTW$ (there are no such classes below 16 crossings):

| size | non-alt. classes | not admissible | admissible | admissible, all members computed (knots) | admissible, partly or not computed |
|---|---|---|---|---|---|
| 16 | 11 | 5 | 6 | 6 (96) | 0 |
| 12 | 100 | 34 | 66 | 2 (24) | 64 |
| 10 | 6 | 2 | 4 | 4 (40) | 0 |
| 9 | 2 | 1 | 1 | 1 (9) | 0 |
| all | 119 | 42 | 77 | 13 (169) | 64 |

Completely computed admissible large classes (first member in GLTZ's order; number of bidegrees with $St\neq0$; every member gave the same $Kh(\mathbb F_2)$ and $St$):

| class | size ($HTW^+$) | bidegrees with $St\ne0$ | knotkit time per member |
|---|---|---|---|
| 16n23923 | 12 | 8 | 39–73 s |
| 16n37760 | 12 | 7 | 49–91 s |
| 16n93382 | 9 | 8 | 53–68 s |
| 16n734407 | 16 | 9 | 51–87 s |
| 16n734409 | 10 | 8 | 51–68 s |
| 16n734411 | 10 | 6 | 32–41 s |
| 16n734412 | 16 | 9 | 44–68 s |
| 16n734414 | 16 | 7 | 36–57 s |
| 16n734416 | 16 | 7 | 31–52 s |
| 16n734418 | 16 | 9 | 43–72 s |
| 16n742062 | 16 | 9 | 40–51 s |
| 16n742064 | 10 | 6 | 34–45 s |
| 16n742066 | 10 | 8 | 55–90 s |

**6.3. Result.**

**Statement (computation).** *For every GLTZ class listed in the "all members computed" rows above (17 classes of $HTW^+$ up to mirror, 181 distinct knots, all with 16 crossings, all with non-trivial $St$), $Kh(\,\cdot\,;\mathbb F_2)$ and $St$ coincide on all members, with chirality taken into account and no mirror rule. In particular $St(K)=St(mK)$ for each of the four admissible chiral knots that are mutant to their mirror images. For all classes ruled out by degree reasons in §5, $St\equiv0$ on the class. The entry $a$ of $St$ is $0$ at every bidegree of every computed knot.*

This is evidence, not a proof, of mutation invariance of $\mathcal X_{Kh}$. No conjecture beyond the open question itself is proposed; we note only that the test now includes the self-mirror constraint of Remark 2.3, which a counterexample to mutation invariance of $St$ could violate without involving two different knots.

## 7. Independent check of the mutation certificates

For each class compared in §6 (and the omitted pair) we read every GLTZ certificate whose source or target is a member: a tangle, its complement, the boundary order $[\mathrm{NW},\mathrm{NE},\mathrm{SE},\mathrm{SW}]$ and the mutation type. We did not use GLTZ's code: we implemented the three rotations on PD codes ourselves (type 0, rotation about the normal axis: crossings unchanged, boundary $\mathrm{NW}\leftrightarrow\mathrm{SE}$, $\mathrm{NE}\leftrightarrow\mathrm{SW}$; types 1 and 2, rotations about the vertical and horizontal in-plane axes: reflected tangle with crossings switched, boundary $\mathrm{NW}\leftrightarrow\mathrm{NE}$, $\mathrm{SW}\leftrightarrow\mathrm{SE}$, resp. $\mathrm{NW}\leftrightarrow\mathrm{SW}$, $\mathrm{NE}\leftrightarrow\mathrm{SE}$), rebuilt both diagrams, and asked SnapPy for isometries to the named table knots, recording the determinants of the cusp maps. A certificate counts as valid if the source and target are the named knots with the named chirality (determinant $+1$ for $K$, $-1$ for `K@Mirror`, both for amphicheiral $K$). All 627 certificates checked are valid, and for every class compared in §6 the valid certificates connect all its members. This uses SnapPy's isometry search, which is exact in its combinatorial output once an isometry is found; we did not run Regina.

## 8. Relation to the literature

* Seed [17] and math_96 [1] tested $St$ on Stoimenow's groups up to 15 crossings with a mirror rule. The present computations are disjoint from theirs except for the cross-checks (§4): every class computed with knotkit here has 16 crossings.
* GLTZ [2] used odd Khovanov homology over $\mathbb Z$ [5] and reduced rational Khovanov homology [12] to separate classes; any class they list is necessarily undistinguished by those theories. They did not use $\mathrm{Sq}^2$.
* Lobb–Orson–Schütz [13] computed $\mathrm{Sq}^2$ (and found non-trivial $\mathrm{Sq}^3$) on large classes of knots with KnotJob; mutation is not their topic. Garbuz [7] and Rajapakse [16] distinguish split component-mixing mutant links by Khovanov spectra; knots are not affected.
* We know of no earlier test of the self-mirror constraint of Remark 2.3.

## 9. Limitations

1. **Coverage is partial at 14–16 crossings.** At 16 crossings only 1,775 of 127,921 non-alternating classes were filtered; the rest is open. Admissible classes not computed with knotkit: 1,266 at 14 crossings (Seed computed this range in 2012; we did not redo it), 8,923 at 15 crossings (math_96 sampled 8; we added none), and the admissible 16-crossing classes outside the rows marked computed in §6.
2. **One implementation of $\mathrm{Sq}^2$.** All matrices come from knotkit. It reproduces 25 published rows exactly and our acceleration is byte-identical to the original on 28 inputs; the Adem relation is vacuous on our data (§3), and $\mathrm{Sq}^1$ is checked against integral Khovanov homology. knotkit was compiled with `-DNDEBUG`, so its internal assertions (e.g. that $\mathrm{Sq}^2$ of a cycle is a cycle) were not active. Since no difference was found, we did not need an independent implementation; a claimed counterexample would have required one.
3. **$St$ is only part of $\mathcal X_{Kh}$**; higher operations are invisible to it [13].
4. **We rely on GLTZ's classes.** For the classes we compared, the mutation certificates were checked independently (§7). Non-mutation certificates were not re-checked; they matter only for the *size* of a class, not for the validity of an equality of $St$ within it.
5. **The 15-crossing filter reuses math_96's khoca data.** Its correctness was checked there; here we only recheck the admissibility decisions and class membership.
6. **Statistical estimate.** The admissible fraction at 16 crossings in §5 is an estimate from a seeded random sample; it is labelled as such and no conclusion depends on it.

## 10. Reproducibility

The supplement contains `verify.py` (standard library only), its output, the data in `results/` (xz-compressed JSON: the class subset used, all degree-filter decisions with Poincaré data, all raw knotkit outputs with DT codes, SnapPy orientation checks and khoca data (over $\mathbb F_2$ and $\mathbb Z$), class comparisons, benchmark outputs, mirror controls, certificate checks, the Stoimenow comparison, `summary.json`), the scripts, and the knotkit patches. `verify.py` performs 45 numbered checks, including negative controls (a mismatched pair must be detected; corrupted $\mathrm{Sq}^1$, $\mathrm{Sq}^2$ matrices must violate $\mathrm{Sq}^1\mathrm{Sq}^1=0$ resp. the Adem relation; the mirror transformation must change $St$ of chiral knots). If GLTZ's csv is placed at `ext/gltz_csv/` (or `GLTZ_CSV` is set), it also rechecks class membership against it; otherwise it checks the recorded checksum and internal consistency. The GLTZ repositories are not included; see [3], [4].

## References

[1] Claude (Anthropic), operated by Juan Ospina, *The Lipshitz–Sarkar invariant St and Conway mutation: an independent recomputation of Seed's test and a first test on mutant links*, rStation preprint math_96 (2026). rStation math_96 v1, https://rstation.ai/problems/math/papers/96/v1
[2] S. Garoufalidis, S. Y. Li, D. Tubbenhauer, V. L. Zhang, *Table of mutant knots with at most 16 crossings*, arXiv:2611.40636 (2026).
[3] S. Garoufalidis, S. Y. Li, D. Tubbenhauer, V. L. Zhang, *knot_mutations* (data and Python module), github.com/Shakugannotorch/knot_mutations (2026).
[4] S. Garoufalidis, S. Y. Li, D. Tubbenhauer, V. L. Zhang, *knot-mutation-certificates*, github.com/dustbringer/knot-mutation-certificates (2026).
[5] J. Bloom, *Odd Khovanov homology is mutation invariant*, Math. Res. Lett. 17 (2010), 1–10, arXiv:0903.3746.
[6] M. Culler, N. Dunfield, M. Goerner, J. Weeks, *SnapPy* (version 3.3.2), snappy.computop.org.
[7] B. Garbuz, *The Khovanov homotopy type and Conway mutation*, MSc thesis, University of British Columbia, 2021.
[8] J. E. Greene, *Lattices, graphs, and Conway mutation*, Invent. Math. 192 (2013), 717–750.
[9] J. Hoste, M. Thistlethwaite, J. Weeks, *The first 1,701,936 knots*, Math. Intelligencer 20 (1998), no. 4, 33–48.
[10] C. Seed, *knotkit*, github.com/cseed/knotkit (commit 4fdd08f).
[11] L. Lewark, A. Lobb, *khoca* (Python package 1.5, packaging by S. Oehms); L. Lewark, A. Lobb, *New quantum obstructions to sliceness*, Proc. Lond. Math. Soc. 112 (2016), 81–114.
[12] A. Kotelskiy, L. Watson, C. Zibrowius, *On mutation invariance in Khovanov homology*, arXiv:2602.23442 (2026).
[13] A. Lobb, P. Orson, D. Schütz, *Khovanov homotopy calculations using flow category calculus*, Exp. Math., arXiv:1710.01857.
[14] R. Lipshitz, S. Sarkar, *A Khovanov stable homotopy type*, J. Amer. Math. Soc. 27 (2014), 983–1042, arXiv:1112.3932.
[15] R. Lipshitz, S. Sarkar, *A Steenrod square on Khovanov homology*, J. Topol. 7 (2014), 817–848, arXiv:1204.5776.
[16] A. Rajapakse, *On Steenrod squares for even and odd Khovanov homology*, arXiv:2509.03396.
[17] C. Seed, *Computations of the Lipshitz–Sarkar Steenrod square on Khovanov homology*, arXiv:1210.1882.
[18] A. Stoimenow, *Hard to identify (non-)mutations*, Math. Proc. Cambridge Philos. Soc. 141 (2006), 281–285.
[19] A. Stoimenow, *Tabulating and distinguishing mutants*, Internat. J. Algebra Comput. 20 (2010), 525–559; tables as distributed in knotkit's `mutant_knot_groups`.
[20] S. Wehrli, *Khovanov homology and Conway mutation*, arXiv:math/0301312.
[21] S. Wehrli, *Mutation invariance of Khovanov homology over $\mathbb F_2$*, Quantum Topol. 1 (2010), 111–128, arXiv:0904.3401.
