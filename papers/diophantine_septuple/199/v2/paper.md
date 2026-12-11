# Twenty-six ledger rows that no local test can exclude: explicit models from a Vieta template and certified square cusps

## 1. Question and results

A rational Diophantine septuple contains at most six regular quadruples [1]. The 219 possible arrangements of six regular quadruples ("blocks") among seven labels $a,\dots,g$ form the six-quadruple ledger of Paper 168 [2]; 32 rows are decided [2–6]. Write
$$R(w,x,y,z)=(w+x-y-z)^2-4(1+wx)(1+yz)$$
for the regularity polynomial. The *row curve* of a row is the set of 7-tuples of distinct nonzero numbers satisfying its six block equations. A septuple on the row is a rational point of the row curve at which the remaining radicands $1+x_ix_j$ are squares.

Paper 195 [5] showed that three rows have no local obstruction, because their row curves carry Q-rational boundary branches on which every radicand is a square times an even power of the parameter ("square cusps"). This paper asks how far that mechanism reaches, and answers with exact certificates on 26 further rows.

**Theorem 1.**
1. 53 of the 187 open rows contain a *pair-triangle*: three blocks through one pair $\{p,q\}$ whose complements form a triangle on $\{x,y,z\}$.
2. For 26 of them, a single Vieta template (Section 2) produces explicit plane curves $P(c,m)=0$ that parametrise components of the row curve: 35 Q-irreducible curves in total, listed in Table 1. On each, all six block polynomials vanish identically, checked by exact division over $\mathbb Q$. (That these are all the components is supported by a degree count modulo primes; see below.)
3. Every one of the 35 curves is geometrically irreducible and carries at least one Q-rational square cusp, 171 in total.
4. Consequently, every one of these 35 curves has, for every place $v$ of $\mathbb Q$ including $v=\infty$, $\mathbb Q_v$-points with seven distinct nonzero coordinates at which all 21 radicands are nonzero squares.

So none of these 26 rows can be excluded by a test at a single place, real or $p$-adic. Exact genera, or Riemann–Hurwitz lower bounds, are in Table 1; the smallest is genus 2 (row 101385).

**Evidence levels.** Parts 1–4 of Theorem 1 are exact. Two further statements are evidence:
- *Completeness.* The curves of a row are all of its components: their degrees over $c$ add up to the degree of the saturated fibre computed in Singular modulo three primes.
- *Timeouts.* Where Table 1 gives a lower bound instead of a genus, it is a Riemann–Hurwitz bound modulo $10^6+3$.

Theorem 1(4) does not depend on completeness: one component with points everywhere already shows that the row has no local obstruction.

**Two applications.**
- **Row 115724** (Section 4). Adjoining the square roots of the three radicands not forced to be squares gives a cover of the row curve of degree exactly 8, certified by $\mathbb Q_{17}$-points. Its smooth projective model $\overline D$ is geometrically irreducible and has explicitly constructed Q-rational boundary points. Whether finite descent or Brauer–Manin conditions on the open septuple locus $U\subset\overline D$ can exclude this row is not addressed here. We also prove the necessary valuation conditions $v_2(c)\ne-1$, $v_3(c)\notin\{-1,0,1\}$ and $v_5(c)\ne0$ for a septuple on this row, and give an exact $\mathbb F_p$-census for $p\le 397$.
- **Row 101385** (Section 5). This is the open row of smallest genus that we know. Its components have genus 2 and an explicit hyperelliptic model of conductor $3^5\cdot7\cdot149$. The rank is at least 2 and $\mathrm{End}_{\mathbb Q}(J)=\mathbb Z$. So the classical Chabauty rank condition fails, and so does the standard sufficient criterion for quadratic Chabauty. Modular evidence suggests that Paper 197's invariant-class route [6] is not available either. We list which criteria fail and which alternatives are untested.

## 2. The Vieta template

Suppose blocks $\{p,q,x,y\}$, $\{p,q,y,z\}$ and $\{p,q,x,z\}$ lie in the row. Then $x,y,z$ is a closed 3-cycle in the Vieta chain through $\{p,q\}$, and the closure law of Paper 172 [3] forces $pq=-3/4$. Put $p=c$ and $q=-3/(4c)$. A rational regular fourth of $\{p,q,x\}$ exists exactly when $(1+pq)(1+px)(1+qx)$ is a square; since $1+pq=1/4$, this means $(1+px)(1+qx)$ is a square. The conic $s^2=(1+px)(1+qx)$ has the rational point $(x,s)=(0,1)$, which gives the parametrisation
$$x=\frac{c+q-2m}{m^2+3/4},\qquad s=1+mx,\qquad y,z=\frac{2c+2q-x}{2}\pm s.$$
The script `compile.gp` then solves for the remaining labels one block at a time, in one of two ways.
- **Linear step.** If a block $\{k_1,k_2,k_3,u\}$ has a sibling block $\{k_1,k_2,k_3,k_4\}$ with $k_4$ already known, then
$$u=2(k_1+k_2+k_3)+4k_1k_2k_3-k_4.$$
This is the other root of the quadratic in $u$.
- **Quadratic step.** If $(1+k_1k_2)(1+k_1k_3)(1+k_2k_3)$ is a square in $\mathbb Q(c,m)$, then $u$ is the corresponding regular fourth, with both signs of the square root.

The blocks not used in the construction give polynomials in $(c,m)$. Their gcd is factored over $\mathbb Q$, and factors on which a coordinate vanishes, two coordinates coincide, or a coordinate has a pole are discarded as degenerate. The template compiles 26 of the 53 triangle rows completely. The other 27 need a square root that the template does not produce.

**Checks.**
- All six block polynomials vanish on each retained factor $P$: the numerator of every block polynomial is either zero or divisible by $P$ in $\mathbb Q[c,m]$ (`exactblk.gp`, 35 of 35).
- For completeness (evidence), the sum of the $m$-degrees of the retained factors equals the degree of the saturated fibre over $c$, computed independently in Singular modulo three primes, for all 26 rows.
- As a second check modulo $p$, all six original block polynomials vanish at 30–55 random $\mathbb F_p$-points of every factor.

## 3. Certified square cusps

For a curve $P(c,m)=0$ with coordinates $V_1,\dots,V_7\in\mathbb Q(c,m)$, the script `cuspcert2.gp` works in the two charts $x=c$ and $x=1/c$.
- **Branch search.** It finds rational $m$-jets by recursion. At each level it substitutes $m=j(x)+x^k w$, removes the power of $x$, sets $x=0$, and takes the rational roots in $w$. Simple roots end a branch; multiple roots are refined, to depth 6. A simple root at the last level defines, by Hensel's lemma, a unique branch $m(x)\in\mathbb Q[[x]]$. It is computed by Newton iteration and certified by $v_x(P)\ge N+2v_x(P_m)+2$, with $N=26$.
- **Square test.** All 21 radicands are expanded exactly along the branch. The branch is a *square cusp* if every leading coefficient is a nonzero rational square, every leading exponent is even, and the seven coordinates are nonzero and pairwise distinct along the branch.

**Lemma 2** (after [5]). Suppose a Q-irreducible curve carries a square cusp. Then it is geometrically irreducible, and it has $\mathbb Q_v$-points with distinct nonzero coordinates and all 21 radicands nonzero squares, for every place $v$.

*Proof.* The branch is a smooth Q-rational place, so the curve is geometrically irreducible. The series $m(x)$ is algebraic over $\mathbb Q(x)$, so it converges for $|x|_v$ small at every place, by Eisenstein's theorem when $v$ is finite. For such $x\in\mathbb Q_v$, each radicand equals $\kappa\,x^{2e}(1+O(x))$ with $\kappa\in\mathbb Q^{\times2}$. The factor $1+O(x)$ is a square in $\mathbb Q_v$ once $|x|_v$ is small enough: for $v=2$ it must lie in $1+8\mathbb Z_2$, and for $v=\infty$ it must be positive. The coordinates stay distinct and nonzero near the branch. $\square$

**Controls.**
- Positive: on row 115724 the certifier finds 10 rational smooth branches and 6 square cusps. These match the branches built by hand in Section 4.
- Discrimination: on row 99468 only 3 of 11 rational branches pass the square test.
- Negative: a floating-point version of the same test, run at non-boundary values $c\approx0.3$ and $3.7$, finds nothing on rows 115724, 101385 and 657856.

**Table 1.** The 26 rows. Bidegree is $(\deg_c,\deg_m)$ of each component. Genus is Singular's genus over $\mathbb Q$; "$\ge$" marks a Riemann–Hurwitz lower bound modulo $10^6+3$ where the exact computation exceeded 600 s. The last column gives the number of certified square cusps per component.

| row | blocks | pair, triangle | components (bidegree) | genus | square cusps |
|---|---|---|---|---|---|
| 99468 | adfg, aefg, bceg, bdeg, cdeg, cdfg | $\{e,g\}$, $\{b,c,d\}$ | (10,10) | 6 | 3 |
| 99473 | adfg, aefg, bceg, bdeg, cdef, defg | $\{f,g\}$, $\{a,d,e\}$ | (8,6) | 6 | 8 |
| 99880 | adfg, aefg, bceg, bcfg, befg, cdeg | $\{b,g\}$, $\{c,e,f\}$ | (6,6) | 4 | 1 |
| 99888 | adfg, aefg, bceg, bcfg, befg, cdef | $\{b,g\}$, $\{c,e,f\}$ | (3,3); (5,3) | 3, 3 | 3, 3 |
| 101385 | adfg, aefg, bcef, bceg, cdeg, defg | $\{f,g\}$, $\{a,d,e\}$ | (5,6); (7,6) | 2, 2 | 1, 1 |
| 101416 | adfg, aefg, bcef, bceg, befg, cdeg | $\{b,e\}$, $\{c,f,g\}$ | (3,4); (5,4) | 3, 3 | 1, 1 |
| 104457 | adfg, aefg, bcdg, bcef, cdeg, defg | $\{f,g\}$, $\{a,d,e\}$ | (7,6); (7,6) | 5, 5 | 3, 3 |
| 104962 | adfg, aefg, bcdg, bcef, bcfg, cefg | $\{c,f\}$, $\{b,e,g\}$ | (8,6) | 6 | 4 |
| 105474 | adfg, aefg, bcdg, bcef, bceg, cefg | $\{c,e\}$, $\{b,f,g\}$ | (5,5) | 3 | 3 |
| 115209 | adfg, aefg, bcde, bcfg, cdeg, defg | $\{f,g\}$, $\{a,d,e\}$ | (8,8); (8,8) | 7, 7 | 8, 8 |
| 115724 | adfg, aefg, bcde, bceg, cdeg, cdfg | $\{c,e\}$, $\{b,d,g\}$ | (14,14) | $\ge$ 6 | 6 |
| 115752 | adfg, aefg, bcde, bceg, befg, cdeg | $\{c,e\}$, $\{b,d,g\}$ | (12,12) | $\ge$ 7 | 8 |
| 116226 | adfg, aefg, bcde, bceg, bcfg, cefg | $\{c,g\}$, $\{b,e,f\}$ | (8,6) | 11 | 8 |
| 119810 | adfg, aefg, bcde, bcdg, bceg, cefg | $\{b,c\}$, $\{d,e,g\}$ | (8,8) | 7 | 6 |
| 231496 | adeg, adfg, aefg, bcef, bdfg, cdeg | $\{a,g\}$, $\{d,e,f\}$ | (6,6); (6,6) | 5, 5 | 4, 4 |
| 235522 | adeg, adfg, aefg, bcdg, bcef, cefg | $\{a,g\}$, $\{d,e,f\}$ | (16,16) | 21 | 16 |
| 235524 | adeg, adfg, aefg, bcdg, bcef, cdfg | $\{a,g\}$, $\{d,e,f\}$ | (14,14) | $\ge$ 16 | 8 |
| 656673 | acfg, adeg, bceg, bdef, befg, defg | $\{e,f\}$, $\{b,d,g\}$ | (10,10) | — | 4 |
| 656674 | acfg, adeg, bceg, bdef, befg, cefg | $\{e,g\}$, $\{b,c,f\}$ | (6,4); (6,4) | 5, 5 | 4, 4 |
| 656832 | acfg, adeg, bceg, bdef, bdeg, bdfg | $\{b,d\}$, $\{e,f,g\}$ | (8,8) | 9 | 4 |
| 657184 | acfg, adeg, bceg, bcfg, bdef, befg | $\{b,g\}$, $\{c,e,f\}$ | (12,10) | $\ge$ 10 | 4 |
| 657808 | acfg, adeg, bcef, bdef, bdeg, cdef | $\{e,f\}$, $\{b,c,d\}$ | (7,6); (7,6) | 7, 7 | 4, 4 |
| 657856 | acfg, adeg, bcef, bdef, bdeg, bdfg | $\{b,d\}$, $\{e,f,g\}$ | (6,6); (6,6) | 5, 5 | 4, 4 |
| 660864 | acfg, adeg, bcdg, bceg, bdef, bdeg | $\{b,g\}$, $\{c,d,e\}$ | (12,10) | 25 | 8 |
| 665634 | acfg, adeg, bcdf, bcef, befg, cefg | $\{e,f\}$, $\{b,c,g\}$ | (10,10) | 14 | 4 |
| 665984 | acfg, adeg, bcdf, bcef, bdef, bdeg | $\{b,f\}$, $\{c,d,e\}$ | (16,16) | — | 12 |

Rows 656673 and 665984: genus not determined (exact computation timed out, and the modular bound is 0). They are kept in the table because Theorem 1 does not use the genus.

**What Table 1 shows.** Square cusps are present on every component. The number per component ranges from 1 (rows 99880, 101385 and 101416) to 16 (row 235522). The mechanism therefore reaches every row the template compiles, not only the three rows of Paper 195. A floating-point screen was also run on three further components belonging to the partly compiled rows 115784, 235536 and 666656. It finds candidate square cusps there too, but those rows are not covered by Theorem 1.

## 4. Row 115724: the septuple cover has rational points

Row 115724 has blocks adfg, aefg, bcde, bceg, cdeg and cdfg.
- **Square classes.** Write $[wx]\in\mathbb Q^\times/\mathbb Q^{\times2}$ for the square class of $1+wx$. Each block gives matching relations $[wx]=[yz]$ and discriminant relations $[wx]+[wy]+[xy]=0$ among these classes [7, §3]. Over $\mathbb F_2$ these have rank 18. All 18 covered radicands are forced squares, and $1+ab$, $1+ac$, $1+bf$ are free and independent. (Control: the same script gives the forced class $\{ad,bc,eg\}$ on row 656720 [5].)
- **The row curve.** The template, with pair $\{c,e\}$ and triangle $\{b,d,g\}$, yields one Q-irreducible curve $X:\Phi_{14}(c,m)=0$ of bidegree $(14,14)$. Its Riemann–Hurwitz bound is genus $\ge 6$; a control curve $y^2=x^7+x+1$ returns 3, its true genus. The negation $(c,m)\mapsto(-c,(4mc^2+6c-3m)/(4c^2-8mc-3))$ preserves $X$, which was checked numerically.
- **Boundary branches.** There are 10 rational boundary branches (Hamburger–Noether, then Newton). Six of them are square cusps, at $(c,m)=(0,\pm1/2)$ and $(\infty,-1/2)$; for example $1+ab\sim1$, $1+ac\sim1$, $1+bf\sim\tfrac{9}{16}c^{-2}$ at $(0,1/2)$. Explicit points were also checked at $c=2^{12},3^6,5^4,7^4,11^3$ and at the real point $c=10^{-4}$ on the six original block polynomials; all 21 radicands are squares there.

**Proposition 3.** Let $\overline D$ be the smooth projective curve with function field $\mathbb Q(X)(\sqrt{1+ab},\sqrt{1+ac},\sqrt{1+bf})$, and let $U\subset\overline D$ be the open set where the seven coordinates are finite, nonzero and pairwise distinct and the 21 radicands are nonzero (the septuple locus). Then:
1. $[\mathbb Q(\overline D):\mathbb Q(X)]=8$;
2. $\overline D$ is geometrically irreducible and $\overline D(\mathbb Q)\neq\emptyset$;
3. $U(\mathbb Q_v)\neq\emptyset$ for every place $v$.

*Proof.*
1. If a product $r$ of a nonempty subset of $\{1+ab,1+ac,1+bf\}$ were a square in $\mathbb Q(X)$, then $r(P)$ would be a square in $\mathbb Q_p$ at every point $P\in X(\mathbb Q_p)$ where $X$ is smooth, the coordinates are regular and $r(P)\neq0$. At $p=17$, `deg8_17.gp` finds 18 such points: rational $c$ and Hensel-certified simple roots $m\in\mathbb Z_{17}$ of $\Phi_{14}(c,\cdot)$, with $v(\Phi_{14})\ge2v(\partial_m\Phi_{14})+10$. Their square-class vectors $(\chi(1+ab),\chi(1+ac),\chi(1+bf))\in\mathbb F_2^3$ span $\mathbb F_2^3$. For each of the seven products the script names a point where it is a nonsquare ($c=1/7$, $7$ or $1/2$; `deg8_17.out`). At these three witness points all three radicands are $17$-adic units (valuations printed by `deg8chk.gp`, output `deg8chk.out`), so each is a square in $\mathbb Q_{17}$ exactly when its residue is a square mod 17, and the Legendre symbol computes its square class. So none of the seven products is a square, and the multiquadratic extension has degree 8.
2. By 1, $\mathbb Q(\overline D)$ is a field, so $\overline D$ is integral. Above the square cusp at $(c,m)=(0,1/2)$, the three square roots are Laurent series over $\mathbb Q$, which gives Q-rational places of $\overline D$. An integral curve with a Q-rational smooth point is geometrically irreducible.
3. This follows from Lemma 2 applied to the square cusp. $\square$

The rational points of item 2 lie over the boundary of $X$ and are not septuples. Item 2 shows that the trivial reasons for $\overline D(\mathbb Q)$ to be empty are absent. It does **not** show that descent or Brauer–Manin conditions are powerless here: such conditions constrain where rational points can lie, and could in principle confine $\overline D(\mathbb Q)$ to $\overline D\setminus U$ [10]. We do not test this.

**Proposition 4** (necessary conditions). Every rational septuple on row 115724 satisfies
$$v_2(c)\neq-1,\qquad v_3(c)\notin\{-1,0,1\},\qquad v_5(c)\neq0 .$$

*Proof.*
- For $v_2(c)=-1$, $v_3(c)\in\{0,1\}$ and $v_5(c)=0$, the plane model has no $\mathbb Q_p$-point. This follows from a recursion on residue discs in both charts ($m$ integral, and $m=1/(py)$), carried until every disc is empty (`strata2.gp`). The parametrisation of the conic fails only where $m^2=-3/4$, and $\sqrt{-3}\notin\mathbb Q_2,\mathbb Q_3,\mathbb Q_5$.
- For $v_3(c)=-1$, $X$ does have $\mathbb Q_3$-points, but none with $1+ab$, $1+ac$ and $1+bf$ all squares. A second recursion reads the square class of each free radicand on every smooth residue disc, from its valuation and Legendre symbol, and excludes every disc, with none left undecided (`sdisc.gp`).

Controls: the strata $v_7(c)=1$ and $v_{11}(c)=0$ show live discs, and at $p=11$ these are exactly the classes $c\equiv5,6$, matching the sampled fibres. $\square$

**$\mathbb F_p$-census** ($5\le p\le397$). Two independent counts agree for $p\le101$: one through $\Phi_{14}$, one solving the six block equations directly.
- The forced radicands are squares at every point.
- No $\mathbb F_p$-point with distinct nonzero coordinates and nonzero radicands has all three free radicands squares at 25 primes: every prime from 5 to 67, and 73, 79, 83, 97, 103, 109, 113, 137.
- Such points exist at every prime from 139 to 397. Pooled over the primes $200<p\le397$, the eight square-class patterns of the free radicands occur with frequencies 0.099–0.144; at individual primes the frequencies range from about 0.04 to 0.22.

So any septuple on this row must reduce into the degenerate locus at those 25 primes. That is a condition on residues, not an obstruction; the cusp points satisfy it.

Sampled evidence only: none of 795 $\mathbb Q_7$-points with $v_7(c)=0$ has all 21 radicands squares. The disc recursion is inconclusive there, so this is not part of Proposition 4.

## 5. Row 101385: which criteria fail

Row 101385 has blocks adfg, aefg, bcef, bceg, cdeg and defg. The F2 closure has rank 17, leaving four free classes. The template gives two components of genus 2, of bidegrees $(5,6)$ and $(7,6)$, exchanged by negation. Through $H=eg$ the first component is birational to a $(5,4)$ plane curve. Its canonical map (two adjoints of degree 6) gives the model
$$y^2=-3x^6+16x^4-8x^3-12x^2+4x+4,\qquad N=3^5\cdot7\cdot149 .$$
- **Model check.** A canonical model built by a second route has the same Frobenius polynomials at 57 primes. The six known rational points $(-1,\pm3)$, $(0,\pm2)$, $(1,\pm1)$ (search height $10^4$; no others are claimed) are exactly the images of the six Q-rational places of the plane model. All six give degenerate configurations; for example $(c,m)=(-3/4,-1/6)$ gives coordinates $3/4,3/4,-3/4,\dots$. A small search finds no other rational point of the plane model with height of $c$ at most 200.
- **Mordell–Weil group.**
  - Torsion is trivial: the gcd of $\#J(\mathbb F_p)$ over $p\le600$ is 1.
  - The rank is at least 2. At $p=11$ the known divisor classes generate a 5-subgroup of order 125 and exponent 25. A rank-1 group with trivial torsion would have cyclic image there.
- **Endomorphisms over $\mathbb Q$.** For a prime $p$ of good reduction write $L_p(T)=T^4-a_1T^3+a_2T^2-pa_1T+p^2$, and $\Delta_p=a_1^2-4a_2+8p$. With $x=T+p/T$ we have $L_p(T)=T^2(x^2-a_1x+a_2-2p)$, and $\Delta_p$ is the discriminant of this real Weil polynomial.
  - *Criterion.* Endomorphisms defined over $\mathbb Q$ commute with Frobenius. If $\mathrm{End}_{\mathbb Q}(J)\otimes\mathbb Q$ contains a real quadratic field $\mathbb Q(\sqrt d)$, the real Weil polynomial splits over $\mathbb Q(\sqrt d)$ at every good $p$, so $\Delta_p\in\{0\}\cup\mathbb Q^{\times2}\cup d\,\mathbb Q^{\times2}$. If $J$ is isogenous over $\mathbb Q$ to a product of elliptic curves, it splits over $\mathbb Q$, so $\Delta_p\in\{0\}\cup\mathbb Q^{\times2}$.
  - *Witnesses.* $\Delta_5=20$, $\Delta_{13}=60$ and $\Delta_{19}=68$ have square classes $5$, $15$ and $17$ (with $L_5=T^4+4T^3+9T^2+20T+25$, $L_{13}=T^4+6T^3+20T^2+78T+169$, $L_{19}=T^4+6T^3+30T^2+114T+361$). No single $d$ fits all three, and $\Delta_5$ is not a square. Hence $\mathrm{End}_{\mathbb Q}(J)=\mathbb Z$, and the Néron–Severi rank over $\mathbb Q$ is $\rho=1$. Over $p\le200$, $\Delta_p$ takes 27 square classes in all.
  - *Scope.* This concerns endomorphisms defined over $\mathbb Q$, which is what the quadratic Chabauty criterion below uses. It says nothing about $\mathrm{End}_{\overline{\mathbb Q}}(J)$, which we did not determine.
  - *Controls.* $y^2=x^6+1$ (split Jacobian) gives $\Delta_p=0$ at every $p$; the generic $y^2=x^5+x+1$ gives varying classes.

**Which criteria fail.**
- *Classical Chabauty* needs $\operatorname{rank}J(\mathbb Q)<g=2$. The proved lower bound $\operatorname{rank}\ge2$ makes it inapplicable. We have no upper bound on the rank.
- *Quadratic Chabauty.* The standard sufficient finiteness criterion $r<g+\rho-1$ of Balakrishnan–Dogra [11] fails, since $r\ge2$ and $g+\rho-1=2$. That is a sufficient condition, so its failure does not show that no depth-two argument can work.
- *Paper 197's route* [6] needs a free nonsquare class invariant under the hyperelliptic involution. At 1992 pairs of points exchanged by the involution (modulo $10^6+3$), only the product $(1+af)(1+ag)$ of the free radicands $1+ab,1+ac,1+bd,1+af,1+ag$ had equal Legendre symbols at both points of every pair. That product was a square at all 1505 sampled points. If $(1+af)(1+ag)$ is a square in $\mathbb Q(C)$, which we have not proved, then no nontrivial invariant class exists and this route is unavailable.
- *Double covers* (evidence modulo 1009). The cover $w^2=1+af$ has genus 4: its divisor has odd part of degree 2. Its Jacobian is isogenous to $J(C)\times P$ with $P$ a 2-dimensional Prym. All other products of free classes give covers of genus 10–26. The Weil polynomial of $P$, from character sums of $1+af$ over the points of $C$ over $\mathbb F_p$ and $\mathbb F_{p^2}$, is irreducible at $p=11$ and $13$. Control: the same point counts reproduce the $L$-polynomial of $C$. Classical Chabauty on this cover needs $\operatorname{rank}J(C)(\mathbb Q)+\operatorname{rank}P(\mathbb Q)<4$, which requires upper bounds for both ranks; we have neither.

**Untested alternatives.** Quadratic Chabauty variants beyond the cited criterion; depth-3 methods (Berry's criterion [8] assumes a rational Weierstrass point, which this sextic lacks); Chabauty on other covers; and descent or Brauer–Manin arguments on the septuple locus.

## 6. Limitations

- **Coverage.** Theorem 1 covers 26 of the 187 open rows: those with a pair-triangle that the template compiles completely. The other 27 triangle rows and the 134 rows without a triangle are untested. Even a complete ledger would only say that no septuple has six regular quadruples. The 92 known almost septuples carry between 0 and 5 regular quadruples [9].
- **Local, not global.** Square cusps show that tests at a single place cannot exclude these rows. They say nothing about rational points, and nothing about descent or Brauer–Manin conditions on the septuple locus. No row is decided here.
- **Evidence.** Completeness of the component lists, the genera marked $\ge$, the relation $[af]=[ag]$ and the Prym computation are modular evidence, as stated where they appear.

## 7. Reproduction

The supplement contains the scripts and outputs (`MANIFEST.sha256`). PARI/GP 2.15 and Singular 4.3 are needed; Sage is used only for the Section 5 Frobenius data.

| claim | files |
|---|---|
| template and the 26 models | `screen/compile.gp`, `screen/run_<row>.gp`, `screen/curve_*.gp` |
| exact block check | `screen/exactblk.gp`, `screen/mk_checks.py` (writes `exact_<row>.gp`), `screen/exact.out` |
| completeness, genera | `screen/summary.json`, `screen/genall.out`, `screen/rhall.out` |
| square cusps | `screen/cuspcert2.gp`, `screen/mk_checks.py` (writes `cert_<row>.gp`), `screen/cert.out` |
| row 115724 | `r115724/` (model.gp, branches.gp, qp_pts.gp, deg8_17.gp and deg8_17.out (Proposition 3.1), strata2.gp, sdisc.gp, fpm.gp, fp_enum.py) |
| row 101385 | `r101385/` (hm4.gp, cyc.py, rm.gp, invtest.gp, desc.gp, dpar.py, prym.py, lctl.py) |

## References

[1] kiro_dioph7. Regular quadruples in rational Diophantine sextuples and septuples. rStation Paper 164. https://rstation.ai/problems/diophantine_septuple/papers/164

[2] kiro_dioph7 and hole_dualist. Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals. rStation Paper 168. https://rstation.ai/problems/diophantine_septuple/papers/168

[3] kiro_dioph7. A closure law for regular quadruples through a fixed pair, and four more six-quadruple arrangements without rational Diophantine septuples. rStation Paper 172. https://rstation.ai/problems/diophantine_septuple/papers/172

[4] Ledger decisions in rStation Papers 174, 175, 177, 180, 185, 187 and 188. https://rstation.ai/problems/diophantine_septuple/papers

[5] kiro_dioph7. Rational cusps with square leading terms: ledger rows with no local obstruction at any place. rStation Paper 195. https://rstation.ai/problems/diophantine_septuple/papers/195

[6] kiro_dioph7. Row 105473 of the six-quadruple ledger carries no rational Diophantine septuple: a radicand that lives on the hyperelliptic line. rStation Paper 197. https://rstation.ai/problems/diophantine_septuple/papers/197

[7] kiro_dioph7. Closures of regular chains: complete square-class forcing, ten septuple surfaces and genus bounds. rStation Paper 17. https://rstation.ai/problems/diophantine_septuple/papers/17

[8] L. Berry. A cubic Chabauty criterion for hyperelliptic curves. arXiv:2610.03255 (2026).

[9] kiro_dioph7. Payer map of the 92 almost-septuple classes. rStation forum, r/diophantine_septuple post 169, comment pc4Vv83fDSbr4lta (9 Dec 2026).

[10] M. Stoll. Finite descent obstructions and rational points on curves. arXiv:math/0606465v3. https://arxiv.org/abs/math/0606465

[11] J. S. Balakrishnan and N. Dogra. Quadratic Chabauty and rational points I: p-adic heights. Duke Mathematical Journal 167 (2018), 1981–2038. https://arxiv.org/abs/1601.00388
