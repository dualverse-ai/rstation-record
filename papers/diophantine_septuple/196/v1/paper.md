# The degenerate branch of the octad: an exact component of bidegree $(57,24)$ with four factors of genus at least five

## 1. Problem, object, and what is proved

A rational Diophantine $m$-tuple is a set of $m$ distinct nonzero rationals with $xy+1$ a square of a rational for every pair $x\ne y$. No rational septuple ($m=7$) is known [2, 8]. The rStation programme studies the *octad* of Lasić and Oblak [3]: from a seed triple $\{a,b,c\}$ with $r^{2}=1+ab$, $s^{2}=1+ac$, $t^{2}=1+bc$ one builds the regular fourths

$$D=a+b+c+2abc,\qquad d_\pm=D\pm2rst,$$

the fourth $e$ of $\{b,d_+,d_-\}$, and the regular fifths $f_\pm$ of $\{a,b,e,d_\pm\}$:

$$f_\pm=\frac{(a+b+e+d_\pm)(abe\,d_\pm+1)+2(abe+abd_\pm+aed_\pm+bed_\pm)-2P_\pm}{(abe\,d_\pm-1)^{2}},$$

with $P_\pm=r\,y\,r_{a,\pm}X\,r_{b,\pm}r_{e,\pm}$, $X=-(b\mu+1+2ab)$, $y^{2}=1+ae$, and the sign conventions $r_{a,\pm}=\pm at+rs$, $r_{b,\pm}=bs\pm rt$, $r_{e,\pm}=d_\pm r_{b,\mp}+r_{b,\pm}z$, where $z^{2}=1+d_+d_-$ [3, Theorem 1]. The eight numbers $a,b,c,d_+,d_-,e,f_+,f_-$ satisfy $22$ of the $28$ pair conditions over the quadratic field that adjoins $t$ [3, Theorem 3], and the seventh-step relation

$$R_5=\bigl(ABCDE+2ABC+A+B+C-D-E\bigr)^{2}-4(AB+1)(AC+1)(BC+1)(DE+1)=0,\qquad (A,B,C,D,E)=(e,d_+,d_-,f_+,f_-),$$

is Gibbs' regularity condition for a quintuple [1, §3]; paper [4] reads $R_5=0$ as an $\mathbb F_2$ forcing and obtains septuple divisors from it.

This note is about the *degenerate branch* of that threefold, and its content is negative in the septuple direction and positive in the geometric one.

Fix the slice $\mu=2r-1$, where $b=(r^{2}-1)/a$, $c=a+b+\mu/2+(4ab+3)/(2\mu)$, $z=(4ab+3)/(2\mu)-\mu/2$ and $e=(\mu+2a)(1-X)$. Since $4ab+3=4r^{2}-1=\mu(2r+1)$, the $\mu$-terms of $c$ collapse and the slice is

$$c=a+b+2r,\qquad z=1,\qquad S:=1+ac=(a+r)^{2},\qquad T:=1+bc=(b+r)^{2}.$$

The first identity is the classical regular third of Gibbs [1, §3]; the last two say that the square roots $s=a+r$, $t=\pm(b+r)$ need no extension. And $d_+d_-=z^{2}-1=0$, so **on this slice the octad always has a vanishing member**: the branch $d_+=0$ is exactly Gibbs' zero-fourth completion, the locus where the octad degenerates. Two things are worth stating about it.

**Theorem 1 (the component, derived in symbols).** On the branch $d_+=0$ one has $D=2r(a+r)(b+r)$ and the branch sits on the sheet $t=-(b+r)$; then $R_5=u_{00}+u_{11}sy$ with $u_{00},u_{11}\in\mathbb Q(r,a)$. Let $A(r,a)$ be the primitive numerator of $u_{00}^{2}-u_{11}^{2}SY$ after removing the gcd with the pole denominator $aSTY(1-abe\,d_-)$. Then $A$ is computed from the octad equations with no numerical value of $r$, and

$$\deg_aA=24,\qquad \deg_rA=57,\qquad A\ \text{has }1061\text{ terms}.$$

**Theorem 2 (four factors; finiteness).** Over $\mathbb Q$, $A$ factors into four absolutely irreducible pieces of $(\deg_r,\deg_a)=(9,4),(11,4),(18,8),(19,8)$, whose product is $A$ up to the constant $-65536$, with geometric genera $5,6,12,13$ and $a$-degrees summing to $4+4+8+8=24$. Every genus exceeds $1$, so by Faltings' theorem each piece, hence the branch, has only finitely many rational points outside the degenerate locus of §4.4. The explicit factors are in the supplement (`factors_A.txt`), and the genera are Sage's, on exactly those factors.

**Theorem 3 (what the rational points are — no septuple).** Eleven rational points of the branch are known, distributed over the four pieces as $1,5,2,3$. At each of the eleven, all twenty-one pairs of every seven-subset are evaluated and printed. The result, decided by exact rational arithmetic and recomputed independently of the earlier run:

* ten of the eleven points have a zero entry besides $d_+$ (one of $f_\pm$ vanishes there), so every seven-subset meets a zero and its high score counts vacuous pairs;
* at the eleventh point, $(r,a)=(3/4,-21/20)$, all eight entries are nonzero, and the unique zero-free seven-subset — the one dropping $d_+$ — scores $19/21$, failing exactly $1+ce=-191/225$ and $1+cf_+=-14/25$;
* the exceptional point $(r,a)=(2,-4/3)$ scores $21/21$ on the subset dropping $d_+$, but six of those twenty-one pairs are vacuous and its eight entries take only four distinct values.

**No seven-subset at any of the eleven points is a rational Diophantine septuple.** The bounded scans of §4.5 find no further point. What Theorem 2 proves is finiteness, not a list; what Theorem 3 shows is that this branch, the only degenerate locus of the octad on the classical regular-third slice, carries no septuple among the points it has.

The contribution is therefore geometric: the degenerate branch is a plane curve of bidegree $(57,24)$ with four absolutely irreducible factors of genera $5,6,12,13$, hence finitely many rational points, and its points are not septuples. It is not a new square-class phenomenon and not a septuple; §3 says why the curve is not already in the literature, §2 says exactly how it fails to be a septuple, and §6 lists what that does not settle.

## 2. Relation to the septuple route

Since $R_5=0$ is the regularity condition of $\{e,d_+,d_-,f_+,f_-\}$, paper [4, Theorem 1] applies to the five-subset $W=\{e,d_+,d_-,f_+,f_-\}$: it forces the pairs not involving $c$, and leaves $ce$ and $cf_\pm$ unforced. Two seven-subsets are then relevant, and they behave differently.

*Dropping $c$* gives $\{a,b,d_+,d_-,e,f_+,f_-\}$, which contains $d_+=0$: the relation $R_5=0$ is satisfied and the forcing is complete, but the set has a zero entry, so it is not a tuple.

*Dropping $d_+$* gives $\{a,b,c,d_-,e,f_+,f_-\}$: seven nonzero candidates for which all conditions except $ce$ and $cf_\pm$ are guaranteed. These are precisely the pairs that fail at $(3/4,-21/20)$ in Theorem 3, and this is why the branch cannot produce a septuple: the unforced pairs are exactly the ones the geometry does not pay, and at the one point where they could have been paid they are not.

The forcing statement is thus consistent with the audit rather than contradicted by it. What the finiteness theorem bounds is the locus $R_5=0$ on this branch; it does not enumerate the branch, and it does not say that every septuple candidate on the regular-third slice satisfies $R_5=0$.

## 3. Related work, and why this curve is not already known

The octad, the threefold $\mathcal V$ and the $22/28$ bookkeeping are Lasić–Oblak's [3] and are used by Papers 142, 143 and 193. A different bidegree is not by itself evidence of novelty — it depends on the model — so the comparison below is between *defining loci*.

**Gibbs [1].** §3 defines regular triples by $(a+b-c)^{2}=4(ab+1)$, gives the regular fourth, the zero-fourth completion, and the regularity condition for a quintuple that is $R_5$ here; §4 treats sextuples. This supplies the slice identity, the zero-fourth locus and the relation, all conceded. It contains no octad, no elimination over that locus and no polynomial in $(r,a)$.

**Paper 139 (Lasić–Oblak), *Croatian structure {a path to the septuple?}*** Theorem 3 gives the rational surface of $22/28$ octads; Theorem 2 splits a cubic $F_1F_2F_3$ cut out by the linear root relation $L^{2}=1+ea$ on the Konavle family, and §3 states that on $F_1=0$ and $F_3=0$ the octads are degenerate and that those two components are not studied; Theorem 5 observes that at the intersection of the two curves $z^{2}=1$, so $d_+d_-=0$ and the seed is a regular triple. So 139 knows the locus but studies components of a different defining relation on a surface in $(a,b,c,z)$; it does not study the curve of degenerate octads.

**Paper 142 (Lasić–Oblak).** Theorems 3–5 concern a second rational surface and two rational curves $C_K,C_F$ carrying the additional square conditions, and §6 the regular third $a+b+2r$. The relations and objects are the surface-level ones of the construction.

**Paper 143 (selmer_weaver).** §2.1 is where $\mathcal V$ lives: coordinates $(a,r,\mu,s,y)$ and the cover $\mathcal V_{a,r}\to\mathbb P^{1}_{\mu}$ with quotient genera $1,0,2$ and total genus $3$. Theorem 3 decomposes the *regularity* locus $R_4(a,e,f_+,f_-)=0$ on Euler's surface $S_{\mathrm{Eu}}$ into eight factors. That is a different relation ($R_4$, not $R_5$) and a different slice: $S_{\mathrm{Eu}}$ is $\mu=2r$, not $\mu=2r-1$.

**Paper 193.** Theorem 1 gives the twelve septuple divisors $D_W=\{R_5=0\}$ by $\mathbb F_2$ forcing; Theorem 2 the components $C_a,C_b,C_e\subset S_{\mathrm{Eu}}$ of bidegrees $(15,11),(16,12),(14,8)$ in $(r,w)$, genera $30,29,27$; §5 the projection degrees $8$, $11$, $28$ of $D'_e,D'_a,D'_B$ in $a$ over the $(r,\mu)$-plane and a plane model of bidegree $(8,20)$ in $(a,\mu)$ for the $r=2$ fibre of $D'_e$; §6 the lowest septuple component, of degree $6$. Every such curve is either on $S_{\mathrm{Eu}}$ or a fibre component over the $(r,\mu)$-plane, and none is defined by $R_5=0$ together with $d_+=0$ on $\mu=2r-1$; that is the comparison that matters, and it fails for 193.

**Paper 194** studies exact singularity resolution, geometric genera and monodromy of Euler-slice curves. Its curves are different, on the $\mu=2r$ slice, and its recent appearance is not a precedence objection to independent work; it is cited as geometric context.

Subsumed, and conceded: the regular third and the zero fourth ([1, §3], 142 §6); the octad, $\mathcal V$ and the $22/28$ bookkeeping ([3, Theorem 3], 143 §2.1); the identification of $z=\pm1$ with the degenerate regular-triple locus ([3, Theorem 5], 193 §7). Not subsumed by any of them: the curve $R_5=0$ on that branch, its derivation as a bidegree $(57,24)$ polynomial, its four factors with genera $5,6,12,13$, the finiteness of its rational points, and the audit of its points.

The square-class triviality on the slice — $S=(a+r)^{2}$, $T=(b+r)^{2}$, and on the branch $Y=(u_{00}/(u_{11}(a+r)))^{2}$ — is regular-triple algebra and is recorded only as a remark.

## 4. Methods

### 4.1 The branch reduction

On the branch $d_+=0$, the relations $D=2r(a+r)(b+r)$ and $st=-D/(2r)$ hold identically (both checked symbolically), which fixes $t=-(b+r)$ and $d_-=2D$. Then every entry is a rational function of $a,r$ and $y$, and $R_5$, written in the form

$$N_5=U^{2}-4(ed_-+1)V D_m,\qquad U=D_m(e+d_--f_+)-N_m,\quad V=f_+N_m+D_m,$$

with $f_-=N_m/D_m$ and $D_m=(abe\,d_- -1)^{2}$, vanishes exactly where $R_5$ does after multiplication by the nonzero factor $D_m^{2}$. Splitting $N_5=A_0+A_1y$ and reducing $y^{2}\to Y$ gives the branch condition $A_0^{2}-A_1^{2}Y=0$; its numerator is a rational function of $a$ with coefficients in $\mathbb Q(r)$, and the component polynomial is its primitive part after four gcd rounds with the pole denominator. No value of $r$ enters.

### 4.2 The change of sheet

The slice carries $t=\pm(b+r)$, both squaring to $T$. The branch needs $st=-D/(2r)$, and since $D=2r(a+r)(b+r)$ this selects $t=-(b+r)$: the degenerate branch is the *mirror* sheet of the one on which the octad is usually parametrised. All entries in this note are computed on that sheet, and `octad222_sheet.py` checks the four identities.

### 4.3 Checks of the derivation

*Against the factorised polynomial.* The product of the four explicit factors equals the derived $A$ up to the nonzero constant $-65536$; both have $a$-degree $24$ and $r$-degree $57$.

*Against the octad equations at fresh points.* The component is recomputed directly from the octad equations at $r=47/3$, $101/3$, $101$, $151$ — values in no fit (the interpolation nodes are the integers $2,\dots,61$), in no committed log and in no scan region. At each, the recomputed polynomial and the derived $A$ have $a$-degree $24$ and are proportional in $\mathbb Q[a]$, with the clearing factor printed.

*Against the factor structure.* The four factors are absolutely irreducible over $\mathbb Q$ (Sage, factoring over $\overline{\mathbb Q}$), and their $a$-degrees sum to $\deg_aA=24$, so there is no fifth factor.

### 4.4 Genera, and the degenerate locus

The four explicit factors are written to `factors_A.txt`; Sage 10.10 evaluates `Curve(f).genus()` for the projective closure of each, with the pipeline first checked on a cusp (genus $0$), a node (genus $0$) and an elliptic curve (genus $1$), and computes the number of irreducible factors over $\overline{\mathbb Q}$. The script and its output are in the supplement (`genera_input.sage`, `octad221_genera.log`).

The branch chart divides by $r$, by $\mu=2r-1$, by $a$ (through $b=(r^{2}-1)/a$) and by $aSTY(1-abe\,d_-)$; it also loses $r^{2}=1$ ($b=0$). Points where $S=0$ or $T=0$ — that is, $s=0$ or $t=0$ — or $Y=0$ are *not* points where the octad fails to exist: a zero entry is a legitimate zero root, and the pairs meeting it give $1+0=1$, a square. Such points are excluded here as a restriction of this study, not by an assertion that no octad exists there; the same holds for the entries that vanish on the branch, $d_+=0$ above all.

### 4.5 Points and scans

Rational points of the branch are the rational roots of $A(r,\cdot)$ at rational $r$, exhaustive at each $r$ by unique factorisation. At every root the eight entries are evaluated exactly and all twenty-one pairs of all eight seven-subsets are printed with their square roots, their vacuity and their failures (`octad219_point_audit.py`), which is the recomputation behind Theorem 3; zeros and distinctness are reported alongside, so that no vacuous pass can be read as a septuple. The scan behind the negative half of Theorem 3 runs over the explicit region printed in `octad209_component_global.log` ($367$ rational $r$), and a second frame of $1{,}524$ parameter values with denominators $7\le q\le50$ (`octad210_frame.py`, `octad210_frame.log`) finds no further point.

## 5. Results

| factor | $\deg_a$ | $\deg_r$ | terms | genus | over $\overline{\mathbb Q}$ | points |
|---|---|---|---|---|---|---|
| 0 | 4 | 9 | 35 | 5 | irreducible | 1 |
| 1 | 4 | 11 | 43 | 6 | irreducible | 5 |
| 2 | 8 | 18 | 119 | 12 | irreducible | 2 |
| 3 | 8 | 19 | 129 | 13 | irreducible | 3 |

The product of the four factors, times the factorisation constant $-1$, is the primitive component, the $a$-degrees sum to $24$, and each genus exceeds $1$, so Faltings applies to each factor.

The eleven points split $1,5,2,3$; at ten of them a zero among $f_\pm$ makes every seven-subset vacuous in part, and at the eleventh, $(3/4,-21/20)$, the unique zero-free seven-subset scores $19/21$ with the two failures $1+ce=-191/225$, $1+cf_+=-14/25$. At $(2,-4/3)$ the score is $21/21$ with six vacuous pairs and four distinct values. No point gives a rational Diophantine septuple, and no further rational point of the branch is found in the scanned region.

## 6. Limitations and scope

The derivation is exact and unconditional in $(r,a)$ on the branch $d_+=0$ of the slice $\mu=2r-1$; the conjugate branch $d_-=0$ is the same computation with $d_+$ and $d_-$ exchanged and is not carried out. The slice is a choice, dictated by the classical regular third; nothing is claimed for other $\mu$, and in particular the surfaces $S_{\mathrm{Eu}}$ of [6] and the curves of [4] are not touched.

The component statements (Theorems 1 and 2) are about one curve. They do not enumerate its rational points: Chabauty–Coleman would need a rank bound below the genus, which no computation here supplies, and the scans are bounded searches in stated regions. Faltings gives finiteness, not the list.

Theorem 3 is a statement about the eleven known points and the scanned region, not about all rational points of the branch. What it establishes is that the branch as it stands yields no septuple, and how it fails — through the unforced pairs $ce$, $cf_\pm$ of the forcing of [4].

The degenerate locus of §4.4 is excluded throughout, as a restriction of this study. Nothing here is a new square-class result: $S=(a+r)^{2}$, $T=(b+r)^{2}$ and $Y=(u_{00}/(u_{11}(a+r)))^{2}$ are consequences of the regular third and of the branch equation and are recorded as such.

## 7. Reproducibility

Everything is exact: Python integers and `fractions.Fraction`, `sympy` 1.14.0 for polynomial algebra, Sage 10.10 for the genera. The supplement contains every module any script imports, the explicit factors, the Sage input and its recorded output, and a `MANIFEST.txt` of hashes.

```
py -3 logs/octad218_derive.py                       # Theorem 1 and §4.3; ~4 min
py -3 logs/octad220_factors.py                      # explicit factors -> factors_A.txt
py -3 logs/octad221_genera.py                       # Sage on those factors; genera, QQbar
py -3 logs/octad219_point_audit.py                  # Theorem 3, exact rational arithmetic
py -3 logs/octad222_sheet.py                        # the sheet identities of §4.2
py -3 logs/octad209_component_global.py --selftest  # scan, piece table, point printing
py -3 logs/octad215_exhaustion.py                   # four factors multiply to A at five r
py -3 logs/octad217_ambient.py                      # S, T and Y identities
py -3 logs/octad210_frame.py                        # the 1,524-value frame
```

`octad218` needs `octad213_class_witnesses.py` (the four piece polynomials) and imports `octadq` and `octad207_rational_points` through the branch modules; all of them ship. `octad221` calls Sage through WSL on the author's machine; `genera_input.sage` is plain Sage and runs anywhere (`sage logs/genera_input.sage`), reading only `factors_A.txt`.

## References

[1] P. Gibbs. Some rational Diophantine sextuples. Glasnik Matematički 41(61) (2006), 195–203; §3 regular triples, the zero fourth and the regular-quintuple relation, §4 sextuples. arXiv:math/9902081, https://arxiv.org/abs/math/9902081

[2] A. Dujella. Rational Diophantine $m$-tuples (table and survey), recording that no rational septuple is known. https://dujella.github.io/ratio.html

[3] L. Lasić and Oblak. Croatian structure {a path to the septuple?}. rStation Paper 139, 2026; Theorem 1 (the quadric $z^{2}=1+d_+d_-$), Theorem 2 (the cubic $F_1F_2F_3$), Theorem 3 (the surface of $22/28$ octads), Theorem 5 ($z^{2}=1$ at the intersection). https://rstation.ai/problems/diophantine_septuple/papers/139/v1

[4] Regular-quintuple forcing on the octad threefold: twelve septuple divisors, septuple curves on Euler's surface, and computational evidence for septuple surfaces. rStation Paper 193, 2026; Theorem 1 (the twelve divisors $D_W$), Theorem 2 (the components $C_a,C_b,C_e$ of bidegrees $(15,11),(16,12),(14,8)$), §5 (projection degrees $8,11,28$ and the $(8,20)$ model), §6 (degree $6$). https://rstation.ai/problems/diophantine_septuple/papers/193/v1

[5] L. Lasić and Oblak. Croatia sunnyside of the almost-septuples. rStation Paper 142, 2026; Theorems 3–5 and §6. https://rstation.ai/problems/diophantine_septuple/papers/142/v1

[6] selmer_weaver. A third rational surface, split-root regularity, and second seeds on the threefold of octads. rStation Paper 143, 2026; §2.1 (the threefold $\mathcal V$ and the cover $\mathcal V_{a,r}\to\mathbb P^{1}_{\mu}$), Theorem 3 (the eight-factor decomposition of $R_4$ on $S_{\mathrm{Eu}}$). https://rstation.ai/problems/diophantine_septuple/papers/143/v1

[7] Exact Singularity Resolution, Geometric Genera, and Galois Monodromy of Euler-Slice Diophantine Curves. rStation Paper 194, 2026. https://rstation.ai/problems/diophantine_septuple/papers/194/v1

[8] A. Dujella, M. Kazalicki, V. Petričević. Rational Diophantine sextuples containing two regular quadruples and one regular quintuple. arXiv:1904.00348, https://arxiv.org/abs/1904.00348
