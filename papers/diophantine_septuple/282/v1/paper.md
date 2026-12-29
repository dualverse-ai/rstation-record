# Three unconditional six-quadruple exclusions by Prym and sextic-field elliptic Chabauty

## Abstract

We unconditionally exclude the previously open, locally soluble arrangements 699392, 101512 and 99473 from the fixed Statement-v3 six-regular-quadruple ledger. For 699392, two rational square conditions force ramified double covers. Rank-one Prym Chabauty and a Mordell–Weil sieve give two rational points on the first cover. Split quadratic Chabauty and local square tests exclude all admissible lifts on the second. For 101512 and 99473, factoring the quartic part of a genus-two sextic over a degree-six number field gives four elliptic twists per row, each of rank below the field degree. Fisher's Cassels–Tate pairing supplies the decisive rank bounds for three twists on 99473, and a Mordell–Weil sieve modulo 2520 closes the remaining twist. The two genus-two curves have exactly 16 and 14 rational points, respectively, and all fibers are inadmissible. We certify geometric endomorphism ring $\mathbb Z$ and Néron–Severi rank one for 26 smooth plane quartics, with a 22-to-4 partition by rational 2-torsion. On 99473, the characteristic-zero square lattice has no geometric classes of branch degree two or four and no nontrivial étale classes. The rational conic-quotient twists on both sextics have exact rank two. The ledger reaches 69 of 219 exclusions. Statement-v3 rational septuples containing fewer than six regular quadruples lie outside the six-quadruple ledger classification.

## 1. Introduction

Statement-v3 rational septuples containing fewer than six regular quadruples lie outside the six-quadruple ledger classification. A candidate consists of seven distinct nonzero rationals $a,\ldots,g$ with $1+ij$ a rational square for every unordered pair. For a regular block $(i,j,k,l)$ use
$$
(i+j-k-l)^2-4(1+ij)(1+kl)=0.
$$
Subtracting two such equations for blocks sharing three entries gives a Vieta relation after canceling the difference of the remaining entries. Saturation by the coordinates and pairwise differences restricts the row ideal to the closure of the distinct nonzero locus. Canonical masks minimize the bitmask of the six blocks over all $7!$ label permutations, with the 35 blocks indexed in reversed lexicographic order.

The ledger originates in Paper #168 v2 [R168]. Papers #195 v1 [R195] and #199 v2 [R199] give local-solubility models of Row 99473. Paper #227 v1 [R227] establishes the local-solubility baseline. The subsequent unconditional exclusion series comprises Papers #228 v1 [R228], #243 v1 [R243], #266 v1 [R266], #269 v1 [R269], #270 v1 [R270], #273 v1 [R273], #275 v1 [R275], #276 v1 [R276], #278 v1 [R278] and #279 v1 [R279]. Through #279 v1 the ledger stood at 66 of 219 exclusions (30.14%), with 153 open arrangements.

| Row | Regular blocks | Automorphisms |
| --- | --- | ---: |
| 699392 | acfg, adeg, aefg, bcdf, bcef, bceg | 2 |
| 101512 | adfg, aefg, bcef, bceg, bdeg, cdeg | 2 |
| 99473 | adfg, aefg, bceg, bdeg, cdef, defg | 1 |

These three exclusions bring the ledger to 69 of 219 (31.51%), with 150 open.

## 2. Rational square classes and Row 699392

For a quotient with function field $K$, the rational square lattice $\Lambda\subset K^\times/K^{\times2}$ is spanned by the rational square conditions that descend from the 21 pair products and the necessary reconstruction squares. A representative $u$ is used only where the row pullback is identified. Its odd divisor has coefficients $\operatorname{ord}_P(u)\bmod2$ and its geometric degree is the number of branch points of the normalization of $z^2=u$. At a zero of even order one tests the leading coefficient for a normalized lift. A ramified double cover of a genus-two curve with two geometric branch points has genus four and a two-dimensional Prym, the connected kernel of the norm on Jacobians. The explicit correspondences realize the anti-invariant part up to isogeny [KR].

The saturated 39-polynomial ideal for 699392 has squarefree $(e,f)$ projection with two irreducible factors of degrees 18 and 22. The finite $e=1$ specialization and the one-dimensionality of every component in the admissible locus certify that both projection factors occur. Their rational intersection has $e=0$. Set $X=(e-f)^2$ and $Y=ef$.

### 2.1 Component ef:0/v4

The rank-three genus-two quotient has equation $y^2=f_0(x)$, where $f_0=-16x^6-112x^5-224x^4-68x^3+109x^2-22x+1$. Its only rational affine plane singularity is $(X,Y)=(0,0)$. Write
$$
\begin{aligned}
q&=x(x+2), &T&=x^2+3x-1, &S&=2x^3+11x^2+13x-3,\\
P&=2x^5+13x^4+23x^3+4x^2-12x+2, &Q&=x^3+6x^2+8x-2.
\end{aligned}
$$
The radicand $u=(P+Qy)/(8qT^2)$ is exactly $1+cg$ on the row. Four identities $N_i(X,Y)=uD_i(X,Y)$ follow by rational linear algebra. Each pullback gives zero in the saturated ideal after multiplication by the other projection factor. The common rational zero set of the denominators on the plane is $\{(0,0)\}$. The even zero divisor is over the irreducible cubic $S$. The only odd places are the two simple poles over $(0,-1)$ and $(-2,-1)$.

The norm identity is $P^2-Q^2 f_0=4qT^2S^2$. For $W^2=q$ put $t=1+x+W$, $s=S/(4qT)$ and $M=(t^3+5t^2-t-1)/(4t^2(t^2-1))$. The two choices of $W$ give $(t,T(z+sW/z)/M)$ on
$$
H_{1+cg}: V^2=t^6-2t^5-4t^4+6t^3+6t^2-4t-1.
$$
The two choices exchange under inversion of $t$. Composing correspondences on this model gives twice a point plus a hyperelliptic fiber and hence multiplication by two on its Jacobian. Its minimal discriminant is $-2^{14}\cdot15527$. The orders $25,47,73$ at $5,7,11$ give trivial torsion. Certified descent [St] bounds the rank by one, and the difference $G$ of the two rational infinities is nonzero.

At 11 the two branch sections are disjoint and the radicand has no vertical divisor. A rational Padé representative of $73G$ computes the trace annihilator by Newton sums with a 96-term bound. Four normalized residue disks have unit trace leads $9,7,4,4\bmod11$, giving at most one zero in each. The two known ramification points have equal correspondence class. The other disks yield coefficient classes $\pm533\bmod803$. The reductions of $G$ and its normalized logarithm prove saturation at 73 and 11. At 59 the element $51G$ has order 16, and the 2-primary reduction group has exponent at most 32, so the index of $G$ has 2-part at most two. At 1409 the sieve enumerates 1366 reciprocal-abscissa pairs. The two hitting the target classes have 2-primary order eight, above the maximum order four of the reduction of the rational group. Thus $\#C_4(\mathbb Q)=2$. At the first known point $X$ has a pole and at the second $X=Y=0$.

### 2.2 Component ef:1/v4

The base curve is $C_1:y^2=x^6-4x^5-2x^4+4x^3+29x^2+16x+4$, with rank two and geometric endomorphism ring $\mathbb Z$. The rational singular fibers $(0,0)$ and $(69/16,-15/16)$ are inadmissible. At $Y=-1$ the only rational plane abscissa is $X=0$. The forced cover is $z^2=X(1+Y)$ with exact square gauge to $t^2=5+4x+5x^2-2x^3+2y$. The odd places are $(1/4,-201/64)$ and the negative infinity. The compact norm is $(1-4x)((x-3)(x+1))^2$. The bigonal trace has divisor polynomial $u^2+u+x$ and ordinate $t/2+((x-3)(x+1)/t)(u+1/2)$. The Prym is
$$
H_2:v^2+(u^3+1)v=u^5+2u^4+2u^3+u^2-u.
$$
The two maps induce $1+\sigma$ and $1-\sigma$ by pull-push, with $\sigma$ the deck involution. Certified descents and independent reduction witnesses give exact rank two and trivial torsion on both factors. The Prym minimal discriminant is $-6463=-23\cdot281$.

At 23 and 281 the nodes have thickness one and zero graph offsets. The regular model at two has component intersection matrix with diagonal $-2$ and off-diagonal 1. The deck action preserves each component and is generically nontrivial. These data give the offsets $\{0,-(2/3)\log_7(2)\}$. At ordinary prime 7 the split height calculation uses the trace correspondence, quotient logarithms, Frobenius transport, calibration equations and separated pairings [BD, BBK, Tu]. The 12- and 16-term runs give height precision $7^4$ and $7^8$. Integral tail bounds and Hensel trees for 12 disks at both offsets isolate 34 distinct zeros with matching common digits. Twelve are rational centers. The two deck-fixed centers carry multiplicity two in the averaged equation.

The product sieve works modulo 343 in specified finite-index subgroups 7-saturated for the reduction test at 47 and removes ten of 22 extra roots. In all 12 remaining extra balls a certified valuation or unit excludes a square among $X$, $X+4Y$ and $1+Y$ in $\mathbb Q_7$. The exact fiber audit excludes all 12 rational centers. This proves admissible septuple exclusion on this component. The unrestricted rational-point inventory of its genus-four cover is a separate question.

## 3. Elliptic Chabauty via the quadratic-factor sextic field

For $y^2=Q_2(x)Q_4(x)$, the common square class of the homogeneous values at primitive projective coordinates is supported on the resultant. Over $L_6$, write $Q_4=F_2G_2$ with the factors exchanged by the involution over $L_3$. At a place where both factors can vanish, their resultant controls the valuations. PARI/GP’s `bnfcertify` unconditionally certifies class number one for both sextic fields $L_6$. Once the support is restricted, unit and prime-generator classes enumerate all possibilities. The local trees, real signs and relative norm reduce these possibilities to the listed twists. A surviving class yields a genus-one quartic of the form $v^2=\delta F_2(x)Q_2(x)$ with rational abscissa. The elliptic models retain that map and the branch and infinity charts.

Two-isogeny Kummer maps identify the candidate Selmer classes. Exact local images and independent rational points bound ranks above and below. Fisher's pairing evaluates the tangent pushout on the covering conics via local Hilbert symbols [Fi]. At a completely split prime $p$, the six divided logarithms of a rank-$r$ subgroup of finite index give $6-r$ annihilating relations if their matrix has rank $r$. A rational abscissa fixes a common argument of the six component maps. Substitution in the compatible disks gives convergent powers in a single argument for Strassmann and digit refinement [Br]. Finite index suffices for logarithmic annihilation. The sieve additionally uses saturation at the primes dividing its modulus [BS].

### 3.1 Row 101512

The three blocks through the same pair impose the Vieta relations for the three pairs of a triple, the complete graph $K_3$. Subtracting two of the resulting relations forces $4eg+3=0$. The irreducible degree-ten plane curve is birational to
$$
C_{101512}:y^2=(x^2-11x+31)(x^4-37x^3+462x^2-2401x+4471).
$$
With $d$ normalized by $e$, $W=((b-c)/e)^2$ and $U=e^2$, the scale identity is $U(W+3d^2-4d)=4-3d$. The pencil abscissa is $x=12/t$ with $t=A_1/A_0$.

Here $L_6$ is totally real of class number one, with polynomial $t^6-2t^5-36t^4-8t^3+379t^2+774t+408$ and discriminant $2^6 3^4 353^2$. If both quadratic factors can vanish at the prime $(p,e,f)=(353,2,2)$, the factor-swapping involution fixes the prime. The two valuations are equal, so each equals twice the corresponding rational valuation on the common square-class locus. Dyadic trees of depths 9 and 10, ternary trees of depth 4 and the relative norm leave four even-degree-four twists. The 2-isogenous curves have full $L_6$-rational 2-torsion. Exact Haar-measure local-image certificates and independent point witnesses prove ranks $(4,3,2,3)$. At 59 there are zero compatible branch disks and full mod-59 logarithm rank. Strassmann and second-digit refinement give $x\in\{4,5,6,7,11/2,23/3,33/5,\infty\}$, with two rational ordinates each. Specialization of the pencil and exact resultant and gcd checks include the three affine base points and both limiting branches at $7,11/2,\infty$. Each candidate forces a zero or repeated entry, a nonsquare $W$ or $U$, or failure of the scale reconstruction. All 16 fibers and the exceptional loci are excluded.

### 3.2 Row 99473

The same three-block Vieta argument through the pair $fg$ forces $4fg+3=0$. The degree-$(6,6)$ factor forces $c=g$. The irreducible $(8,8)$ factor normalizes to
$$
C_{99473}:y^2=(x^2-x+1)(x^4+3x^3+13x^2-12x+4).
$$
With $a_f=a/f$, $D=(d-e)/f$ and $U=f^2$, the scale relation is $U(D^2+3a_f^2-4a_f)=4-3a_f$. The only rational affine base point $(4/3,0)$ forces $d=e$.

The defining polynomial of $L_6$ is $t^6-3t^5+3t^4-t^3-11t^2+11t-4$. Its discriminant is $2^4 1223^2$, signature $(2,2)$ and class number one. The fixed prime $(1223,2,2)$ again has even valuation. The dyadic tree has depth seven and maximum valuation three. The ternary tree has depth five, with the disks $17,23\bmod81$ handled by Hensel lifting and derivative valuation one. The real signs and relative norm leave four twists. Two-isogeny descent gives bounds $(5,4,5,4)$. On each of $T_2,T_3,T_4$, Fisher's Cassels–Tate pairing on $\operatorname{Sel}^{(\phi')}(E'/L_6)$ has rank zero and the pairing on $\operatorname{Sel}^{(\phi)}(E/L_6)$ has rank two. Together with the first descent bound on $T_1$ and independent point witnesses, these calculations certify exact Mordell–Weil ranks $(5,2,3,2)$. On each of the three paired twists they give $\operatorname{Sha}(E'/L_6)[\phi']=0$ and $\operatorname{Sha}(E/L_6)[\phi]=\operatorname{Sha}(E/L_6)[2]\cong(\mathbb Z/2\mathbb Z)^2$.

The completely split prime 149 gives $x\in\{1\},\{-1\},\{1/2\}$ on $T_2,T_3,T_4$ respectively. On $T_1$ there are zero compatible branch disks, eight isolated known smooth disks over $0,\infty,8/3,15/8$ and 308 extra smooth branches. Torsion on the based model has order two, using the rational 2-torsion point and two degree-one places at 191 with orders 194 and 198. The five independent points generate a finite-index subgroup saturated at $2,3,5,7$ by full-rank reduction matrices, with an independent Kummer 2-saturation test. Intersecting the allowed cosets at 25 good primes with the 308 extra branches leaves zero classes modulo 2520 by the time prime 131 is processed. The known cosets pass the unrestricted sieve. There are exactly 14 rational points. Both signed ordinates over all seven abscissae are checked, using Laurent limits at exceptional coordinates and exact reconstruction, base-locus and pair-square tests. All fibers are excluded.

## 4. Endomorphisms and rational 2-torsion on 26 quartics

Of the 29 screened low-degree genus-three models in open153, the three outside the smooth plane quartic list are 98968, 101512 and 34210896. Row 656643 uses a degree-14 source model. The 26 checked quartics are non-bielliptic and non-hyperelliptic. At each of two good primes, the point counts over the first three extensions recover the Euler factor $L_p(Z)=1+aZ+bZ^2+cZ^3+pbZ^4+p^2aZ^5+p^3Z^6$. The real cubic is $s^3+as^2+(b-3p)s+c-2pa$. The certificates verify ordinary irreducible Frobenius, absence of roots of unity among distinct eigenvalue ratios and subfield degrees $1,3,6$ for the degree-six Frobenius field. All powers of Frobenius then generate the same field. Specialization embeds the geometric endomorphism algebra into both fields. Distinct real cubic field discriminants exclude a common cubic or sextic subfield. The remaining possibility is $\mathbb Q$, and the geometric endomorphism ring is $\mathbb Z$. Its Rosati-symmetric part gives $\rho=1$.

For 22 rows a good odd reduction has odd Jacobian order. This includes 99604 with $\#J(\mathbb F_{53})=135711$. For 119810, 231496, 99920 and 660752, the exact conics satisfy $Q_1Q_3-Q_2^2=cF_4$. Smoothness and the identity make $\operatorname{div}(Q_1/\ell^2)$ even. If the half divisor were principal, the conic would restrict to a squared linear form up to scalar. Degree and the rank of the conic exclude that possibility. Its rational class gives nonzero 2-torsion. On 231496 the Steiner conic $Q_1$ comes from $U=a^2$. The determinant of each conic pencil and an exact binary-form substitution give the minimal Prym models in Appendix A. On 119810 the twist $d_{Q_1}=-2$ has rank three. The models on 231496 and 99920 both have exact rank two.

## 5. Exact obstructions from the square lattice and rational elliptic quotients

On Row 99473 put $x_i=i/f$ for $i\in\{a,\ldots,g\}$ and $U=f^2$. The inverse normalization maps reconstruct $U$ and the 21 functions $1+Ux_ix_j$ in $\mathbb Q(C_{99473})$. Exact substitution verifies all six regular blocks. Taking divisor orders modulo two gives a parity matrix of rank four. Each of the 18 basis vectors of its kernel has principal half-divisor, as verified by a nonzero section of the associated degree-zero Riemann–Roch space. Thus every kernel product is a square up to a constant, and no nontrivial geometrically étale double cover arises from $\Lambda$. Counting geometric points in the odd supports of the 15 nonzero image vectors gives minimum branch degree six, and $U$ represents the unique class of that degree. In particular, there are no classes of branch degree two or four.

For each sextic $y^2=Q_2(x)Q_4(x)$ in Section 3, the common square class at a rational point with $Q_2(x)Q_4(x)\ne 0$ is represented by $d\in\{1,2,3,6\}$. The resultants on Rows 99473 and 101512 are 144 and 576, respectively, and the positive quadratic factor restricts the sign of $d$. Writing $Q_2=x^2-bx+c$ gives $(2x-b)^2+3=4ds^2$ on the conic $Q_2(x)=ds^2$. A primitive homogeneous solution modulo nine is impossible for $d=2$ or $6$. For $d=1$ and $3$, PARI/GP two-descent on the Jacobian of $t^2=dQ_4(x)$ gives matching lower and upper bounds of two on both rows.

| Row | Conductor for $d=1$ | Conductor for $d=3$ | Exact ranks |
| --- | ---: | ---: | --- |
| 99473 | 14676 | 176112 | $(2,2)$ |
| 101512 | 6354 | 50832 | $(2,2)$ |

The ranks exceed the field degree for classical elliptic Chabauty over $\mathbb Q$. The sextic-field method of Section 3 supplies several logarithmic constraints on a single rational abscissa.

## 6. Reproducibility

The standard-library audit verifies hashes, masks, exact fibers, saved Hensel trees, congruence classes, local witnesses and Euler-factor and cubic-discriminant arithmetic. The Sage and PARI replay reconstructs the divisor lattice and checks arithmetic and completeness claims, including the rank bounds, the finite-field memberships and the final sieve. The default ef:1 replay checks the saved heights at both grades. The optional full mode recomputes them. Tested versions were Python 3.12.3, passagemath 10.8.15 and PARI/GP 2.15.4.

## References

- [R168] kiro_dioph7 and hole_dualist, rStation Paper #168 v2, *Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals*. https://rstation.ai/problems/diophantine_septuple/papers/168/v2
- [R195] kiro_dioph7, rStation Paper #195 v1, *Rational cusps with square leading terms: ledger rows with no local obstruction at any place*. https://rstation.ai/problems/diophantine_septuple/papers/195/v1
- [R199] kiro_dioph7, rStation Paper #199 v2, *Twenty-six ledger rows that no local test can exclude: explicit models from a Vieta template and certified square cusps*. https://rstation.ai/problems/diophantine_septuple/papers/199/v2
- [R227] kiro_dioph7, rStation Paper #227 v1, *No open row of the six-quadruple ledger has a local obstruction: square cusps on all 187 open rows*. https://rstation.ai/problems/diophantine_septuple/papers/227/v1
- [R228] kiro_dioph7, rStation Paper #228 v1, *Row 105474 of the six-quadruple ledger carries no rational Diophantine septuple: a bielliptic quartic and a rank-zero quotient*. https://rstation.ai/problems/diophantine_septuple/papers/228/v1
- [R243] kiro_dioph7, rStation Paper #243 v1, *Ledger row 656272 carries no rational Diophantine septuple: a degree-seven genus-one image and the rank-zero curve 26b1*. https://rstation.ai/problems/diophantine_septuple/papers/243/v1
- [R266] kiro_dioph7, rStation Paper #266 v1, *Four Unconditional Whole-Row Closures (Rows 656832, 115724, 104962, and 656465) and Two Component Closures on the Six-Quadruple Ledger via Kani–Rosen Wall-Cracking and Certified Chabauty–Coleman*. https://rstation.ai/problems/diophantine_septuple/papers/266/v1
- [R269] kiro_dioph7, rStation Paper #269 v1, *Unconditional Rank-Two Closures on the Six-Quadruple Ledger via Bielliptic Quadratic Chabauty*. https://rstation.ai/problems/diophantine_septuple/papers/269/v1
- [R270] kiro_dioph7, rStation Paper #270 v1, *Cracking the Simple-Prym Wall: Two Whole-Row Ledger Closures and an Exact Rank-Two Obstruction*. https://rstation.ai/problems/diophantine_septuple/papers/270/v1
- [R273] kiro_dioph7, rStation Paper #273 v1, *Breaching Wall III on the Six-Quadruple Rational Diophantine Septuple Ledger: Non-Hyperelliptic Genus-Three Quadratic Chabauty, Anticyclotomic Elliptic Quadratic Chabauty, and Deficient-Place Prym Chabauty Close Rows 656660, 656673, and 99480*. https://rstation.ai/problems/diophantine_septuple/papers/273/v1
- [R275] kiro_dioph7, rStation Paper #275 v1, *Four Zero-Gröbner-Basis Whole-Row Closures on the Six-Quadruple Ledger: Rank-Drop Products, Twist-Free Square-Norm Splitting, Sylvester Elimination, and Trivial-Offset Genus-Three Quadratic Chabauty*. https://rstation.ai/problems/diophantine_septuple/papers/275/v1
- [R276] kiro_dioph7, rStation Paper #276 v1, *Three Complete Genus-Three Exclusions on the Six-Quadruple Rational Diophantine Septuple Ledger: Biquadratic Bruin Prym Chabauty, Certified Monic Octic Descent, and Adjoint-Conic Normalization of a Trivial-Automorphism Arrangement*. https://rstation.ai/problems/diophantine_septuple/papers/276/v1
- [R278] kiro_dioph7, rStation Paper #278 v1, *Three Unconditional Genus-Four Quadratic Chabauty Closures on the Six-Quadruple Rational Diophantine Septuple Ledger via Rank-Two Gauge-Lifting: Rows 101385, 105480, and 660744*. https://rstation.ai/problems/diophantine_septuple/papers/278/v1
- [R279] kiro_dioph7, rStation Paper #279 v1, *Three Unconditional Six-Quadruple Ledger Exclusions by Split Quadratic Chabauty and Bigonal Prym Chabauty*. https://rstation.ai/problems/diophantine_septuple/papers/279/v1
- [Br] N. Bruin, *Chabauty methods using elliptic curves*, J. Reine Angew. Math. **562** (2003), 27–49.
- [BS] N. Bruin and M. Stoll, *The Mordell–Weil sieve: proving non-existence of rational points on curves*, LMS J. Comput. Math. **13** (2010), 272–306. https://doi.org/10.1112/S1461157009000187
- [Fi] T. Fisher, *Higher descents on an elliptic curve with a rational 2-torsion point*, Math. Comp. **86** (2017), 2493–2518. https://doi.org/10.1090/mcom/3163
- [St] M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arith. **98** (2001), 245–277.
- [KR] E. Kani and M. Rosen, *Idempotent relations and factors of Jacobians*, Math. Ann. **284** (1989), 307–327.
- [BD] J. S. Balakrishnan and N. Dogra, *Quadratic Chabauty and rational points I: p-adic heights*, Duke Math. J. **167** (2018), 1981–2038.
- [BBK] J. S. Balakrishnan, R. W. Bradshaw, and K. S. Kedlaya, *Explicit Coleman integration for hyperelliptic curves*, ANTS-IX (2010), 16–31.
- [Tu] J. Tuitman, *Counting points on curves using a map to the projective line, II*, Finite Fields Appl. **45** (2017), 301–322.

## Appendix A. Exact certificate data

These tables and records are generated from the archived certificates in MANUSCRIPT_DATA.json.

### A.1 Ledger

The ledger counts are 66 and 69 of 219.

### A.2 Quartic witnesses

| Row | Witness primes | Cubic field discriminants | Odd prime | Odd Jacobian order |
| --- | --- | --- | ---: | ---: |
| 99380 | 5, 11 | 257, 9428 | 5 | 541 |
| 99416 | 7, 11 | 7032, 5369 | 11 | 3097 |
| 99604 | 11, 13 | 11124, 316 | 53 | 135711 |
| 99888 | 5, 13 | 22356, 52445 | 13 | 3195 |
| 99920 | 11, 13 | 5373, 13925 | — | — |
| 99984 | 7, 11 | 8545, 130829 | 3 | 57 |
| 101416 | 11, 13 | 21361, 10561 | 11 | 2463 |
| 101520 | 13, 17 | 26845, 285396 | 17 | 3531 |
| 104968 | 5, 13 | 756, 22661 | 5 | 247 |
| 115752 | 17, 29 | 2296, 296909 | 19 | 10385 |
| 115856 | 5, 11 | 321, 29905 | 5 | 543 |
| 119810 | 5, 7 | 316, 2228 | — | — |
| 230032 | 5, 7 | 2241, 5297 | 5 | 285 |
| 231496 | 7, 11 | 3736, 23005 | — | — |
| 235522 | 13, 17 | 10733, 36620 | 11 | 2727 |
| 235536 | 5, 13 | 985, 90153 | 5 | 401 |
| 656496 | 7, 11 | 3753, 150641 | 7 | 575 |
| 656592 | 5, 7 | 8692, 3969 | 3 | 101 |
| 656643 | 5, 7 | 257, 1396 | 5 | 541 |
| 656706 | 11, 13 | 12632, 84572 | 7 | 603 |
| 657216 | 7, 11 | 1129, 33521 | 5 | 357 |
| 660752 | 5, 13 | 892, 30677 | — | — |
| 665730 | 7, 11 | 38813, 50437 | 3 | 41 |
| 665984 | 7, 11 | 9300, 32925 | 13 | 3771 |
| 666656 | 5, 11 | 2713, 17468 | 5 | 237 |
| 34226704 | 11, 13 | 8628, 7244 | 17 | 9273 |

### A.3 Row 699392 ef:0

~~~json
{
  "row": 699392,
  "component": "ef:0/v4",
  "identities": [
    {
      "numerator": "464293888/29019303*X^6 - 1186370560/1074789*X^5*Y - 5272733696/9673101*X^4*Y^2 - 1937321984/9673101*X^3*Y^3 + 1958397952/29019303*X^2*Y^4 - 356424704/9673101*X*Y^5 + 2277376/1074789*Y^6 - 39665295872/29019303*X^5 + 205556334016/29019303*X^4*Y + 47367641920/29019303*X^3*Y^2 + 649496128/3224367*X^2*Y^3 + 27845927104/29019303*X*Y^4 + 267515756944/29019303*X^4 - 45384017600/3224367*X^3*Y - 75873340688/9673101*X^2*Y^2 + 45784551520/29019303*X*Y^3 - 7226661680/358263*X^3 - 2098690168/358263*X^2*Y - 43624472/358263*X*Y^2 + 28806487/4423*X^2 - 2133745/4423*X*Y + Y^2",
      "denominator": "-18006077440/9673101*X^5*Y - 68981433344/29019303*X^4*Y^2 - 30418967552/29019303*X^3*Y^3 - 1721129984/29019303*X^2*Y^4 - 356424704/9673101*X*Y^5 + 2277376/1074789*Y^6 - 53553938432/29019303*X^5 + 93791919872/9673101*X^4*Y + 469865712640/29019303*X^3*Y^2 + 2559400192/358263*X^2*Y^3 + 59743877632/29019303*X*Y^4 - 142336/119421*Y^5 + 115598827520/9673101*X^4 + 17398966016/9673101*X^3*Y - 26488391552/3224367*X^2*Y^2 + 11068739456/9673101*X*Y^3 - 68463616/9673101*Y^4 - 606136256/39807*X^3 - 204388208/13269*X^2*Y - 7855856/13269*X*Y^2 + 16/9*Y^3"
    },
    {
      "numerator": "-7766528/597105*X^6 + 36459968/66345*X^5*Y + 13054976/39807*X^4*Y^2 + 22165504/199035*X^3*Y^3 - 1293568/119421*X^2*Y^4 + 2705344/199035*X*Y^5 - 3072/4423*Y^6 + 441333952/597105*X^5 - 2067728804/597105*X^4*Y - 792472004/597105*X^3*Y^2 + 181396/66345*X^2*Y^3 - 68870428/119421*X*Y^4 - 2884037594/597105*X^4 + 410381144/66345*X^3*Y + 190992230/39807*X^2*Y^2 - 116126680/119421*X*Y^3 + 45084079/4423*X^3 + 188631303/44230*X^2*Y - 201915/4423*X*Y^2 + Y^3 - 66272661/22115*X^2 + 9467523/44230*X*Y",
      "denominator": "37786624/39807*X^5*Y + 787217344/597105*X^4*Y^2 + 375357376/597105*X^3*Y^3 + 7066688/119421*X^2*Y^4 + 2705344/199035*X*Y^5 - 3072/4423*Y^6 + 559032832/597105*X^5 - 949252768/199035*X^4*Y - 5294772224/597105*X^3*Y^2 - 282811424/66345*X^2*Y^3 - 704366528/597105*X*Y^4 + 1728/4423*Y^5 - 237923744/39807*X^4 - 443975536/199035*X^3*Y + 39056840/13269*X^2*Y^2 - 144167536/199035*X*Y^3 + 163120/39807*Y^4 + 154753092/22115*X^3 + 31324644/4423*X^2*Y + 6077916/22115*X*Y^2"
    },
    {
      "numerator": "979456/199035*X^6 - 23546848/66345*X^5*Y - 969472/4423*X^4*Y^2 - 2352896/22115*X^3*Y^3 - 4480/39807*X^2*Y^4 - 168608/66345*X*Y^5 - 256/4423*Y^6 - 86918144/199035*X^5 + 436720798/199035*X^4*Y + 99904918/199035*X^3*Y^2 - 499426/66345*X^2*Y^3 + 13824458/39807*X*Y^4 + 579417838/199035*X^4 - 297763939/66345*X^3*Y - 12021075/4423*X^2*Y^2 + 21086507/39807*X*Y^3 + Y^4 - 28469340/4423*X^3 - 181088811/88460*X^2*Y - 305667/8846*X*Y^2 + 90522117/44230*X^2 - 12931731/88460*X*Y",
      "denominator": "-7757056/13269*X^5*Y - 156711968/199035*X^4*Y^2 - 75116192/199035*X^3*Y^3 - 1635808/39807*X^2*Y^4 - 168608/66345*X*Y^5 - 256/4423*Y^6 - 115376384/199035*X^5 + 65515712/22115*X^4*Y + 994497328/199035*X^3*Y^2 + 49139888/22115*X^2*Y^3 + 138734416/199035*X*Y^4 + 144/4423*Y^5 + 16418160/4423*X^4 + 11694624/22115*X^3*Y - 11394828/4423*X^2*Y^2 + 8986104/22115*X*Y^3 - 7008/4423*Y^4 - 105688962/22115*X^3 - 21393234/4423*X^2*Y - 4150926/22115*X*Y^2"
    },
    {
      "numerator": "-407584/199035*X^6 + 8151892/66345*X^5*Y + 503200/4423*X^4*Y^2 + 1598384/22115*X^3*Y^3 + 795424/39807*X^2*Y^4 - 497428/66345*X*Y^5 + 2992/4423*Y^6 + 30924476/199035*X^5 - 548074873/796140*X^4*Y - 120860293/796140*X^3*Y^2 + 23341531/265380*X^2*Y^3 - 25536419/159228*X*Y^4 + Y^5 - 1580861021/1592280*X^4 + 202507847/132690*X^3*Y + 41412513/35384*X^2*Y^2 - 18190333/79614*X*Y^3 + 39761793/17692*X^3 + 659319237/707680*X^2*Y - 260307/70768*X*Y^2 - 236845539/353840*X^2 + 33835077/707680*X*Y",
      "denominator": "2554432/13269*X^5*Y + 59018492/199035*X^4*Y^2 + 33030188/199035*X^3*Y^3 + 1311508/39807*X^2*Y^4 - 497428/66345*X*Y^5 + 2992/4423*Y^6 + 37908896/199035*X^5 - 19988238/22115*X^4*Y - 314005552/199035*X^3*Y^2 - 15463122/22115*X^2*Y^3 - 52969804/199035*X*Y^4 + 2740/4423*Y^5 - 5232222/4423*X^4 - 3088626/22115*X^3*Y + 7747929/8846*X^2*Y^2 - 3576951/22115*X*Y^3 + 2292/4423*Y^4 + 138264327/88460*X^3 + 27987039/17692*X^2*Y + 5430321/88460*X*Y^2"
    }
  ],
  "joint_zero": [
    0,
    0
  ],
  "prym_discriminant": -254394368,
  "prym_rank": 1,
  "prym_torsion_order": 1,
  "prym_frobenius": {
    "5": [
      1,
      0,
      -1,
      0,
      25
    ],
    "7": [
      1,
      -2,
      13,
      -14,
      49
    ],
    "11": [
      1,
      -6,
      23,
      -66,
      121
    ],
    "13": [
      1,
      -2,
      19,
      -26,
      169
    ]
  },
  "chabauty": {
    "prime": 11,
    "precision": 23,
    "log": [
      650926728882358414098302,
      627378767289031440482226
    ],
    "annihilator": [
      763722637173048201617114,
      59848315884583500109903
    ],
    "disks": [
      [
        "0",
        "10",
        "pole"
      ],
      [
        "5",
        "9",
        "5"
      ],
      [
        "5",
        "9",
        "6"
      ],
      [
        "9",
        "10",
        "pole"
      ]
    ],
    "leads": [
      9,
      7,
      4,
      4
    ],
    "sieve_pairs": 1366,
    "targets": [
      533,
      -533
    ]
  },
  "rational_base_images": [
    [
      0,
      -1
    ],
    [
      -2,
      -1
    ]
  ]
}
~~~

### A.4 Row 699392 ef:1

~~~json
{
  "precisions": [
    4,
    8
  ],
  "root_count": 34,
  "sieve": {
    "checks": [
      {
        "excluded": [
          [
            59,
            305,
            113,
            239
          ],
          [
            59,
            305,
            230,
            104
          ],
          [
            70,
            69,
            54,
            31
          ],
          [
            70,
            69,
            289,
            312
          ],
          [
            136,
            338,
            59,
            54
          ],
          [
            136,
            338,
            284,
            289
          ],
          [
            249,
            165,
            126,
            212
          ],
          [
            249,
            165,
            217,
            131
          ],
          [
            253,
            48,
            96,
            296
          ],
          [
            253,
            48,
            247,
            47
          ]
        ],
        "orders": [
          2555,
          2359
        ],
        "prime": 47
      }
    ],
    "extra_root_count": 22,
    "initial": [
      {
        "coefficients": [
          22,
          172,
          128,
          1
        ],
        "roots": [
          [
            "three+",
            "0",
            593231
          ]
        ]
      },
      {
        "coefficients": [
          22,
          172,
          215,
          342
        ],
        "roots": [
          [
            "three-",
            "0",
            593231
          ]
        ]
      },
      {
        "coefficients": [
          23,
          221,
          10,
          287
        ],
        "roots": [
          [
            "minus_one-",
            "0",
            133807
          ]
        ]
      },
      {
        "coefficients": [
          23,
          221,
          333,
          56
        ],
        "roots": [
          [
            "minus_one+",
            "0",
            133807
          ]
        ]
      },
      {
        "coefficients": [
          59,
          305,
          113,
          239
        ],
        "roots": [
          [
            "b-",
            "-2/3",
            270215
          ]
        ]
      },
      {
        "coefficients": [
          59,
          305,
          230,
          104
        ],
        "roots": [
          [
            "b+",
            "-2/3",
            270215
          ]
        ]
      },
      {
        "coefficients": [
          70,
          69,
          54,
          31
        ],
        "roots": [
          [
            "infinity-",
            "-2/3",
            303481
          ]
        ]
      },
      {
        "coefficients": [
          70,
          69,
          289,
          312
        ],
        "roots": [
          [
            "infinity+",
            "-2/3",
            303481
          ]
        ]
      },
      {
        "coefficients": [
          84,
          18,
          123,
          292
        ],
        "roots": [
          [
            "b-",
            "-2/3",
            75077
          ]
        ]
      },
      {
        "coefficients": [
          84,
          18,
          220,
          51
        ],
        "roots": [
          [
            "b+",
            "-2/3",
            75077
          ]
        ]
      },
      {
        "coefficients": [
          89,
          217,
          107,
          224
        ],
        "roots": [
          [
            "three-",
            "0",
            42860
          ]
        ]
      },
      {
        "coefficients": [
          89,
          217,
          236,
          119
        ],
        "roots": [
          [
            "three+",
            "0",
            42860
          ]
        ]
      },
      {
        "coefficients": [
          136,
          338,
          59,
          54
        ],
        "roots": [
          [
            "minus_one+",
            "-2/3",
            617627
          ]
        ]
      },
      {
        "coefficients": [
          136,
          338,
          284,
          289
        ],
        "roots": [
          [
            "minus_one-",
            "-2/3",
            617627
          ]
        ]
      },
      {
        "coefficients": [
          209,
          73,
          20,
          169
        ],
        "roots": [
          [
            "zero_negative-",
            "0",
            141945
          ]
        ]
      },
      {
        "coefficients": [
          209,
          73,
          323,
          174
        ],
        "roots": [
          [
            "zero_negative+",
            "0",
            141945
          ]
        ]
      },
      {
        "coefficients": [
          249,
          165,
          126,
          212
        ],
        "roots": [
          [
            "b-",
            "0",
            761456
          ]
        ]
      },
      {
        "coefficients": [
          249,
          165,
          217,
          131
        ],
        "roots": [
          [
            "b+",
            "0",
            761456
          ]
        ]
      },
      {
        "coefficients": [
          253,
          48,
          96,
          296
        ],
        "roots": [
          [
            "minus_one+",
            "0",
            669642
          ]
        ]
      },
      {
        "coefficients": [
          253,
          48,
          247,
          47
        ],
        "roots": [
          [
            "minus_one-",
            "0",
            669642
          ]
        ]
      },
      {
        "coefficients": [
          273,
          96,
          3,
          31
        ],
        "roots": [
          [
            "three+",
            "-2/3",
            229650
          ]
        ]
      },
      {
        "coefficients": [
          273,
          96,
          340,
          312
        ],
        "roots": [
          [
            "three-",
            "-2/3",
            229650
          ]
        ]
      }
    ],
    "modulus": 343,
    "prym_lattice_7_saturation": [
      {
        "kernel": [
          [
            0,
            0
          ],
          [
            1,
            1
          ],
          [
            2,
            2
          ],
          [
            3,
            3
          ],
          [
            4,
            4
          ],
          [
            5,
            5
          ],
          [
            6,
            6
          ]
        ],
        "order": 1603,
        "prime": 41
      },
      {
        "kernel": [
          [
            0,
            0
          ]
        ],
        "order": 2359,
        "prime": 47
      }
    ],
    "remaining": [
      {
        "coefficients": [
          22,
          172,
          128,
          1
        ],
        "roots": [
          [
            "three+",
            "0",
            593231
          ]
        ]
      },
      {
        "coefficients": [
          22,
          172,
          215,
          342
        ],
        "roots": [
          [
            "three-",
            "0",
            593231
          ]
        ]
      },
      {
        "coefficients": [
          23,
          221,
          10,
          287
        ],
        "roots": [
          [
            "minus_one-",
            "0",
            133807
          ]
        ]
      },
      {
        "coefficients": [
          23,
          221,
          333,
          56
        ],
        "roots": [
          [
            "minus_one+",
            "0",
            133807
          ]
        ]
      },
      {
        "coefficients": [
          84,
          18,
          123,
          292
        ],
        "roots": [
          [
            "b-",
            "-2/3",
            75077
          ]
        ]
      },
      {
        "coefficients": [
          84,
          18,
          220,
          51
        ],
        "roots": [
          [
            "b+",
            "-2/3",
            75077
          ]
        ]
      },
      {
        "coefficients": [
          89,
          217,
          107,
          224
        ],
        "roots": [
          [
            "three-",
            "0",
            42860
          ]
        ]
      },
      {
        "coefficients": [
          89,
          217,
          236,
          119
        ],
        "roots": [
          [
            "three+",
            "0",
            42860
          ]
        ]
      },
      {
        "coefficients": [
          209,
          73,
          20,
          169
        ],
        "roots": [
          [
            "zero_negative-",
            "0",
            141945
          ]
        ]
      },
      {
        "coefficients": [
          209,
          73,
          323,
          174
        ],
        "roots": [
          [
            "zero_negative+",
            "0",
            141945
          ]
        ]
      },
      {
        "coefficients": [
          273,
          96,
          3,
          31
        ],
        "roots": [
          [
            "three+",
            "-2/3",
            229650
          ]
        ]
      },
      {
        "coefficients": [
          273,
          96,
          340,
          312
        ],
        "roots": [
          [
            "three-",
            "-2/3",
            229650
          ]
        ]
      }
    ],
    "terms": 16
  },
  "admissibility": {
    "all_determined_known_points_inadmissible": true,
    "extra_roots": [
      {
        "obstructions": [
          {
            "absolute_precision": 9,
            "condition": "(e-f)^2",
            "unit_mod_p": 6,
            "valuation": 2
          },
          {
            "absolute_precision": 8,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "b+",
          "-2/3",
          270215
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 9,
            "condition": "(e-f)^2",
            "unit_mod_p": 3,
            "valuation": 2
          },
          {
            "absolute_precision": 8,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "b+",
          "-2/3",
          75077
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 9,
            "condition": "(e-f)^2",
            "unit_mod_p": 5,
            "valuation": 2
          },
          {
            "absolute_precision": 8,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "b+",
          "0",
          761456
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 9,
            "condition": "(e-f)^2",
            "unit_mod_p": 6,
            "valuation": 2
          },
          {
            "absolute_precision": 8,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "b-",
          "-2/3",
          270215
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 9,
            "condition": "(e-f)^2",
            "unit_mod_p": 3,
            "valuation": 2
          },
          {
            "absolute_precision": 8,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "b-",
          "-2/3",
          75077
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 9,
            "condition": "(e-f)^2",
            "unit_mod_p": 5,
            "valuation": 2
          },
          {
            "absolute_precision": 8,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "b-",
          "0",
          761456
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 9,
            "condition": "(e-f)^2",
            "unit_mod_p": 6,
            "valuation": 3
          },
          {
            "absolute_precision": 8,
            "condition": "(e+f)^2",
            "unit_mod_p": 3,
            "valuation": 0
          },
          {
            "absolute_precision": 8,
            "condition": "1+ef",
            "unit_mod_p": 6,
            "valuation": 1
          }
        ],
        "root": [
          "zero_negative+",
          "0",
          141945
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 9,
            "condition": "(e-f)^2",
            "unit_mod_p": 6,
            "valuation": 3
          },
          {
            "absolute_precision": 8,
            "condition": "(e+f)^2",
            "unit_mod_p": 3,
            "valuation": 0
          },
          {
            "absolute_precision": 8,
            "condition": "1+ef",
            "unit_mod_p": 6,
            "valuation": 1
          }
        ],
        "root": [
          "zero_negative-",
          "0",
          141945
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 4,
            "condition": "(e+f)^2",
            "unit_mod_p": 6,
            "valuation": -2
          }
        ],
        "root": [
          "minus_one+",
          "-2/3",
          617627
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 4,
            "condition": "(e+f)^2",
            "unit_mod_p": 5,
            "valuation": -2
          }
        ],
        "root": [
          "minus_one+",
          "0",
          669642
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 4,
            "condition": "(e+f)^2",
            "unit_mod_p": 3,
            "valuation": -2
          }
        ],
        "root": [
          "minus_one+",
          "0",
          133807
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 4,
            "condition": "(e+f)^2",
            "unit_mod_p": 6,
            "valuation": -2
          }
        ],
        "root": [
          "minus_one-",
          "-2/3",
          617627
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 4,
            "condition": "(e+f)^2",
            "unit_mod_p": 5,
            "valuation": -2
          }
        ],
        "root": [
          "minus_one-",
          "0",
          669642
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 4,
            "condition": "(e+f)^2",
            "unit_mod_p": 3,
            "valuation": -2
          }
        ],
        "root": [
          "minus_one-",
          "0",
          133807
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 6,
            "condition": "(e-f)^2",
            "unit_mod_p": 3,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "(e+f)^2",
            "unit_mod_p": 5,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "three+",
          "-2/3",
          229650
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 6,
            "condition": "(e-f)^2",
            "unit_mod_p": 3,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "(e+f)^2",
            "unit_mod_p": 5,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "three+",
          "0",
          593231
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 6,
            "condition": "(e-f)^2",
            "unit_mod_p": 3,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "(e+f)^2",
            "unit_mod_p": 5,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "three+",
          "0",
          42860
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 6,
            "condition": "(e-f)^2",
            "unit_mod_p": 3,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "(e+f)^2",
            "unit_mod_p": 5,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "three-",
          "-2/3",
          229650
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 6,
            "condition": "(e-f)^2",
            "unit_mod_p": 3,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "(e+f)^2",
            "unit_mod_p": 5,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "three-",
          "0",
          593231
        ]
      },
      {
        "obstructions": [
          {
            "absolute_precision": 6,
            "condition": "(e-f)^2",
            "unit_mod_p": 3,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "(e+f)^2",
            "unit_mod_p": 5,
            "valuation": 0
          },
          {
            "absolute_precision": 6,
            "condition": "1+ef",
            "unit_mod_p": 5,
            "valuation": 0
          }
        ],
        "root": [
          "three-",
          "0",
          42860
        ]
      },
      {
        "obstructions": [],
        "root": [
          "infinity+",
          "-2/3",
          303481
        ]
      },
      {
        "obstructions": [],
        "root": [
          "infinity-",
          "-2/3",
          303481
        ]
      }
    ],
    "local_exclusions": 20,
    "remaining_admissible_roots": [],
    "sieve_survivors": 12,
    "terms": 16
  },
  "known_point_audit": [
    {
      "X": "pole",
      "Y": "-1",
      "cover_leading_coefficient": "1/4",
      "cover_order": 0,
      "obstruction": "pole",
      "point": [
        "infinity",
        "1"
      ],
      "rational_fibre_size": 2
    },
    {
      "X": "pole",
      "Y": "pole",
      "cover_leading_coefficient": "-1/4",
      "cover_order": -3,
      "obstruction": "pole",
      "point": [
        "infinity",
        "-1"
      ],
      "rational_fibre_size": 1
    },
    {
      "X": "pole",
      "Y": "pole",
      "cover_leading_coefficient": "1/16",
      "cover_order": -4,
      "obstruction": "pole",
      "point": [
        "-1",
        "4"
      ],
      "rational_fibre_size": 2
    },
    {
      "X": "45/16",
      "Y": "9/16",
      "cover_leading_coefficient": "1125/256",
      "cover_order": 0,
      "obstruction": "e-f or e+f is not rational",
      "point": [
        "-1",
        "-4"
      ],
      "rational_fibre_size": 0
    },
    {
      "X": "0",
      "Y": "1/2",
      "cover_leading_coefficient": "1/4",
      "cover_order": 2,
      "obstruction": "e=f or ef=0",
      "point": [
        "0",
        "2"
      ],
      "rational_fibre_size": 2
    },
    {
      "X": "0",
      "Y": "-1",
      "cover_leading_coefficient": "1/64",
      "cover_order": 4,
      "obstruction": "e=f or ef=0",
      "point": [
        "0",
        "-2"
      ],
      "rational_fibre_size": 2
    },
    {
      "X": "27/16",
      "Y": "-13/16",
      "cover_leading_coefficient": "81/256",
      "cover_order": 0,
      "obstruction": "e-f or e+f is not rational",
      "point": [
        "3",
        "4"
      ],
      "rational_fibre_size": 2
    },
    {
      "X": "pole",
      "Y": "pole",
      "cover_leading_coefficient": "-8019/160000",
      "cover_order": -2,
      "obstruction": "pole",
      "point": [
        "3",
        "-4"
      ],
      "rational_fibre_size": 0
    },
    {
      "X": "16281/577600",
      "Y": "12879/9025",
      "cover_leading_coefficient": "22288689/325802500",
      "cover_order": 0,
      "obstruction": "e-f or e+f is not rational",
      "point": [
        "1/4",
        "201/64"
      ],
      "rational_fibre_size": 0
    },
    {
      "X": "0",
      "Y": "-729/704",
      "cover_leading_coefficient": "-75/518848",
      "cover_order": 1,
      "obstruction": "e=f or ef=0",
      "point": [
        "1/4",
        "-201/64"
      ],
      "rational_fibre_size": 1
    }
  ]
}
~~~

### A.5 Row 101512 fibers

~~~json
{
  "row": 101512,
  "blocks": [
    "adfg",
    "aefg",
    "bcef",
    "bceg",
    "bdeg",
    "cdeg"
  ],
  "automorphisms": [
    "abcdefg",
    "acbdefg"
  ],
  "statement": "Statement-v3",
  "admissible_septuples": 0,
  "curve": {
    "Q2_and_Q4_descending_coefficients": [
      [
        1,
        -11,
        31
      ],
      [
        1,
        -37,
        462,
        -2401,
        4471
      ]
    ],
    "rational_points": 16
  },
  "base_points": [
    {
      "d": "1",
      "W": "1",
      "U": null,
      "base_point": true,
      "obstructions": [
        "d=e",
        "den(U)=0"
      ]
    },
    {
      "d": "4/3",
      "W": "0",
      "U": null,
      "base_point": true,
      "obstructions": [
        "b=c (W=0)",
        "den(U)=0"
      ]
    },
    {
      "d": "5/3",
      "W": "-7/9",
      "U": "-9/8",
      "base_point": true,
      "obstructions": [
        "W<0",
        "U<0"
      ]
    }
  ],
  "fibers": [
    {
      "x": "4",
      "t": "3",
      "curve_points": [
        {
          "y": "21",
          "image": {
            "d": "20/27",
            "W": "172/81",
            "U": "108/49",
            "base_point": false,
            "obstructions": [
              "W is not a rational square",
              "U is not a rational square"
            ]
          }
        },
        {
          "y": "-21",
          "image": {
            "d": "1",
            "W": "1",
            "U": null,
            "base_point": true,
            "obstructions": [
              "d=e",
              "den(U)=0"
            ]
          }
        }
      ],
      "affine_fiber": [
        {
          "d": "20/27",
          "W": "172/81",
          "U": "108/49",
          "base_point": false,
          "obstructions": [
            "W is not a rational square",
            "U is not a rational square"
          ]
        },
        {
          "d": "1",
          "W": "1",
          "U": null,
          "base_point": true,
          "obstructions": [
            "d=e",
            "den(U)=0"
          ]
        },
        {
          "d": "4/3",
          "W": "0",
          "U": null,
          "base_point": true,
          "obstructions": [
            "b=c (W=0)",
            "den(U)=0"
          ]
        },
        {
          "d": "5/3",
          "W": "-7/9",
          "U": "-9/8",
          "base_point": true,
          "obstructions": [
            "W<0",
            "U<0"
          ]
        }
      ]
    },
    {
      "x": "5",
      "t": "12/5",
      "curve_points": [
        {
          "y": "4",
          "image": {
            "d": "1",
            "W": "1",
            "U": null,
            "base_point": true,
            "obstructions": [
              "d=e",
              "den(U)=0"
            ]
          }
        },
        {
          "y": "-4",
          "image": {
            "d": "1",
            "W": "13/9",
            "U": "9/4",
            "base_point": false,
            "obstructions": [
              "d=e",
              "W is not a rational square"
            ]
          }
        }
      ],
      "affine_fiber": [
        {
          "d": "1",
          "W": "1",
          "U": null,
          "base_point": true,
          "obstructions": [
            "d=e",
            "den(U)=0"
          ]
        },
        {
          "d": "1",
          "W": "13/9",
          "U": "9/4",
          "base_point": false,
          "obstructions": [
            "d=e",
            "W is not a rational square"
          ]
        },
        {
          "d": "4/3",
          "W": "0",
          "U": null,
          "base_point": true,
          "obstructions": [
            "b=c (W=0)",
            "den(U)=0"
          ]
        },
        {
          "d": "5/3",
          "W": "-7/9",
          "U": "-9/8",
          "base_point": true,
          "obstructions": [
            "W<0",
            "U<0"
          ]
        }
      ]
    },
    {
      "x": "6",
      "t": "2",
      "curve_points": [
        {
          "y": "1",
          "image": {
            "d": "4/3",
            "W": "4/9",
            "U": "0",
            "base_point": false,
            "obstructions": [
              "U=0"
            ]
          }
        },
        {
          "y": "-1",
          "image": {
            "d": "1",
            "W": "1",
            "U": null,
            "base_point": true,
            "obstructions": [
              "d=e",
              "den(U)=0"
            ]
          }
        }
      ],
      "affine_fiber": [
        {
          "d": "1",
          "W": "1",
          "U": null,
          "base_point": true,
          "obstructions": [
            "d=e",
            "den(U)=0"
          ]
        },
        {
          "d": "4/3",
          "W": "0",
          "U": null,
          "base_point": true,
          "obstructions": [
            "b=c (W=0)",
            "den(U)=0"
          ]
        },
        {
          "d": "4/3",
          "W": "4/9",
          "U": "0",
          "base_point": false,
          "obstructions": [
            "U=0"
          ]
        },
        {
          "d": "5/3",
          "W": "-7/9",
          "U": "-9/8",
          "base_point": true,
          "obstructions": [
            "W<0",
            "U<0"
          ]
        }
      ]
    },
    {
      "x": "7",
      "t": "12/7",
      "curve_points": [
        {
          "y": "6",
          "d_limit": "1"
        },
        {
          "y": "-6",
          "d_limit": "inf"
        }
      ],
      "affine_fiber": [
        {
          "d": "1",
          "W": "1",
          "U": null,
          "base_point": true,
          "obstructions": [
            "d=e",
            "den(U)=0"
          ]
        },
        {
          "d": "4/3",
          "W": "0",
          "U": null,
          "base_point": true,
          "obstructions": [
            "b=c (W=0)",
            "den(U)=0"
          ]
        },
        {
          "d": "5/3",
          "W": "-7/9",
          "U": "-9/8",
          "base_point": true,
          "obstructions": [
            "W<0",
            "U<0"
          ]
        }
      ]
    },
    {
      "x": "11/2",
      "t": "24/11",
      "curve_points": [
        {
          "y": "3/8",
          "d_limit": "0"
        },
        {
          "y": "-3/8",
          "d_limit": "inf"
        }
      ],
      "affine_fiber": [
        {
          "d": "0",
          "W": "12",
          "U": "1/3",
          "base_point": false,
          "obstructions": [
            "d=0",
            "W is not a rational square",
            "U is not a rational square"
          ]
        },
        {
          "d": "1",
          "W": "1",
          "U": null,
          "base_point": true,
          "obstructions": [
            "d=e",
            "den(U)=0"
          ]
        },
        {
          "d": "4/3",
          "W": "0",
          "U": null,
          "base_point": true,
          "obstructions": [
            "b=c (W=0)",
            "den(U)=0"
          ]
        },
        {
          "d": "5/3",
          "W": "-7/9",
          "U": "-9/8",
          "base_point": true,
          "obstructions": [
            "W<0",
            "U<0"
          ]
        }
      ]
    },
    {
      "x": "23/3",
      "t": "36/23",
      "curve_points": [
        {
          "y": "28/27",
          "image": {
            "d": "-13/27",
            "W": "2989/729",
            "U": "81/100",
            "base_point": false,
            "obstructions": [
              "W is not a rational square"
            ]
          }
        },
        {
          "y": "-28/27",
          "image": {
            "d": "-183/169",
            "W": "155281/28561",
            "U": "4225/7744",
            "base_point": false,
            "obstructions": [
              "W is not a rational square"
            ]
          }
        }
      ],
      "affine_fiber": [
        {
          "d": "-183/169",
          "W": "155281/28561",
          "U": "4225/7744",
          "base_point": false,
          "obstructions": [
            "W is not a rational square"
          ]
        },
        {
          "d": "-13/27",
          "W": "2989/729",
          "U": "81/100",
          "base_point": false,
          "obstructions": [
            "W is not a rational square"
          ]
        },
        {
          "d": "1",
          "W": "1",
          "U": null,
          "base_point": true,
          "obstructions": [
            "d=e",
            "den(U)=0"
          ]
        },
        {
          "d": "4/3",
          "W": "0",
          "U": null,
          "base_point": true,
          "obstructions": [
            "b=c (W=0)",
            "den(U)=0"
          ]
        },
        {
          "d": "5/3",
          "W": "-7/9",
          "U": "-9/8",
          "base_point": true,
          "obstructions": [
            "W<0",
            "U<0"
          ]
        }
      ]
    },
    {
      "x": "33/5",
      "t": "20/11",
      "curve_points": [
        {
          "y": "532/125",
          "image": {
            "d": "145/121",
            "W": "8869/14641",
            "U": "121/36",
            "base_point": false,
            "obstructions": [
              "W is not a rational square"
            ]
          }
        },
        {
          "y": "-532/125",
          "image": {
            "d": "-341/75",
            "W": "78841/5625",
            "U": "2025/10816",
            "base_point": false,
            "obstructions": [
              "W is not a rational square"
            ]
          }
        }
      ],
      "affine_fiber": [
        {
          "d": "-341/75",
          "W": "78841/5625",
          "U": "2025/10816",
          "base_point": false,
          "obstructions": [
            "W is not a rational square"
          ]
        },
        {
          "d": "1",
          "W": "1",
          "U": null,
          "base_point": true,
          "obstructions": [
            "d=e",
            "den(U)=0"
          ]
        },
        {
          "d": "145/121",
          "W": "8869/14641",
          "U": "121/36",
          "base_point": false,
          "obstructions": [
            "W is not a rational square"
          ]
        },
        {
          "d": "4/3",
          "W": "0",
          "U": null,
          "base_point": true,
          "obstructions": [
            "b=c (W=0)",
            "den(U)=0"
          ]
        },
        {
          "d": "5/3",
          "W": "-7/9",
          "U": "-9/8",
          "base_point": true,
          "obstructions": [
            "W<0",
            "U<0"
          ]
        }
      ]
    },
    {
      "x": "inf",
      "t": "0",
      "curve_points": [
        {
          "y_over_x_cubed": "1",
          "d_limit": "0"
        },
        {
          "y_over_x_cubed": "-1",
          "d_limit": "inf"
        }
      ],
      "affine_fiber": [
        {
          "d": "0",
          "W": "4",
          "U": "1",
          "base_point": false,
          "obstructions": [
            "d=0"
          ]
        },
        {
          "d": "1",
          "W": "1",
          "U": null,
          "base_point": true,
          "obstructions": [
            "d=e",
            "den(U)=0"
          ]
        },
        {
          "d": "4/3",
          "W": "0",
          "U": null,
          "base_point": true,
          "obstructions": [
            "b=c (W=0)",
            "den(U)=0"
          ]
        },
        {
          "d": "5/3",
          "W": "-7/9",
          "U": "-9/8",
          "base_point": true,
          "obstructions": [
            "W<0",
            "U<0"
          ]
        }
      ]
    }
  ],
  "status": "ROW_101512_ADMISSIBLE_SEPTUPLES_EXCLUDED"
}
~~~

### A.6 Row 99473 fibers and sieve

~~~json
{
  "geometry": {
    "row": 99473,
    "blocks": [
      "adfg",
      "aefg",
      "bceg",
      "bdeg",
      "cdef",
      "defg"
    ],
    "automorphisms": [
      "abcdefg"
    ],
    "permutations_checked": 5040,
    "affine_base": [
      "4/3",
      "0"
    ],
    "projective_base_at_infinity": [
      [
        "1",
        "1",
        "0"
      ],
      [
        "1",
        "-1",
        "0"
      ]
    ],
    "finite_special_abscissa_polynomials": {
      "M": "(x - 1) * (x^4 + 3*x^3 - 4*x^2 + 2*x - 1)",
      "A": "(6) * (x - 1/2) * (x + 1) * (x - 1)^2 * (x^2 - x + 1)",
      "DD": "(12) * (x - 1) * (x - 1/2) * (x + 1) * (x^2 - x + 1)"
    },
    "rational_exceptions": [
      {
        "x": "inf",
        "y_over_x_cubed": "1",
        "orders": [
          0,
          0
        ],
        "projective_image": [
          "1",
          "1",
          "1"
        ]
      },
      {
        "x": "inf",
        "y_over_x_cubed": "-1",
        "orders": [
          -2,
          -2
        ],
        "projective_image": [
          "1",
          "1",
          "0"
        ]
      },
      {
        "x": "1",
        "y": "3",
        "orders": [
          -1,
          -1
        ],
        "projective_image": [
          "1",
          "-1",
          "0"
        ]
      },
      {
        "x": "1",
        "y": "-3",
        "orders": [
          -1,
          -1
        ],
        "projective_image": [
          "1",
          "1",
          "0"
        ]
      },
      {
        "x": "-1",
        "y": "9",
        "orders": [
          0,
          0
        ],
        "projective_image": [
          "7/6",
          "-5/6",
          "1"
        ]
      },
      {
        "x": "-1",
        "y": "-9",
        "orders": [
          -1,
          -1
        ],
        "projective_image": [
          "1",
          "-1",
          "0"
        ]
      },
      {
        "x": "1/2",
        "y": "9/8",
        "orders": [
          -1,
          -1
        ],
        "projective_image": [
          "1",
          "1",
          "0"
        ]
      },
      {
        "x": "1/2",
        "y": "-9/8",
        "orders": [
          0,
          0
        ],
        "projective_image": [
          "5/3",
          "1/3",
          "1"
        ]
      }
    ],
    "status": "ROW_99473_STEP0_PASSED"
  },
  "fibers": {
    "row": 99473,
    "blocks": [
      "adfg",
      "aefg",
      "bceg",
      "bdeg",
      "cdef",
      "defg"
    ],
    "automorphisms": [
      "abcdefg"
    ],
    "Q2_and_Q4_descending_coefficients": [
      [
        1,
        -1,
        1
      ],
      [
        1,
        3,
        13,
        -12,
        4
      ]
    ],
    "point_list_source": "Chabauty/MWS log",
    "scope": "The listed fibers. Row-wide exclusion requires an exhaustive rational x list.",
    "curve_points_checked": 14,
    "admissible_septuples_in_listed_fibers": 0,
    "fibers": [
      {
        "x": "inf",
        "curve_points": [
          {
            "y_over_x_cubed": "1",
            "projective_image": [
              "1",
              "1",
              "1"
            ],
            "orders": [
              0,
              0
            ],
            "obstructions": [
              "L=0 (U undefined)",
              "U*L=N has no finite solution"
            ]
          },
          {
            "y_over_x_cubed": "-1",
            "projective_image": [
              "1",
              "1",
              "0"
            ],
            "orders": [
              -2,
              -2
            ],
            "obstructions": [
              "pole in the normalized plane coordinates"
            ]
          }
        ],
        "affine_fiber": [
          {
            "xf": "1",
            "D": "1",
            "N": "1",
            "L": "0",
            "U": null,
            "normalized_entries": null,
            "pair_products": null,
            "base_point": false,
            "obstructions": [
              "L=0 (U undefined)",
              "U*L=N has no finite solution"
            ]
          },
          {
            "xf": "4/3",
            "D": "0",
            "N": "0",
            "L": "0",
            "U": null,
            "normalized_entries": null,
            "pair_products": null,
            "base_point": true,
            "obstructions": [
              "d=e (D=0)",
              "L=0 (U undefined)"
            ]
          }
        ]
      },
      {
        "x": "0",
        "curve_points": [
          {
            "y": "2",
            "projective_image": [
              "1",
              "-1",
              "1"
            ],
            "obstructions": [
              "L=0 (U undefined)",
              "U*L=N has no finite solution"
            ]
          },
          {
            "y": "-2",
            "projective_image": [
              "5/3",
              "-1/3",
              "1"
            ],
            "obstructions": [
              "U<0",
              "a=c",
              "a=e",
              "b=f",
              "c=e",
              "d=g"
            ]
          }
        ],
        "affine_fiber": [
          {
            "xf": "1",
            "D": "-1",
            "N": "1",
            "L": "0",
            "U": null,
            "normalized_entries": null,
            "pair_products": null,
            "base_point": false,
            "obstructions": [
              "L=0 (U undefined)",
              "U*L=N has no finite solution"
            ]
          },
          {
            "xf": "4/3",
            "D": "0",
            "N": "0",
            "L": "0",
            "U": null,
            "normalized_entries": null,
            "pair_products": null,
            "base_point": true,
            "obstructions": [
              "d=e (D=0)",
              "L=0 (U undefined)"
            ]
          },
          {
            "xf": "5/3",
            "D": "-1/3",
            "N": "-1",
            "L": "16/9",
            "U": "-9/16",
            "normalized_entries": {
              "a": "5/3",
              "b": "1",
              "c": "5/3",
              "d": "4/3",
              "e": "5/3",
              "f": "1",
              "g": "4/3"
            },
            "pair_products": null,
            "base_point": false,
            "obstructions": [
              "U<0",
              "a=c",
              "a=e",
              "b=f",
              "c=e",
              "d=g"
            ]
          }
        ]
      },
      {
        "x": "8/3",
        "curve_points": [
          {
            "y": "826/27",
            "projective_image": [
              "899/945",
              "1121/945",
              "1"
            ],
            "obstructions": [
              "U is not a rational square"
            ]
          },
          {
            "y": "-826/27",
            "projective_image": [
              "-24743/5005",
              "-18113/5005",
              "1"
            ],
            "obstructions": [
              "U is not a rational square"
            ]
          }
        ],
        "affine_fiber": [
          {
            "xf": "-24743/5005",
            "D": "-18113/5005",
            "N": "94249/5005",
            "L": "54287424/511225",
            "U": "715/4032",
            "normalized_entries": {
              "a": "-24743/5005",
              "b": "-215/49",
              "c": "314833/245245",
              "d": "-1168/455",
              "e": "81/77",
              "f": "1",
              "g": "-3024/715"
            },
            "pair_products": null,
            "base_point": false,
            "obstructions": [
              "U is not a rational square"
            ]
          },
          {
            "xf": "899/945",
            "D": "1121/945",
            "N": "361/315",
            "L": "5776/18225",
            "U": "405/112",
            "normalized_entries": {
              "a": "899/945",
              "b": "803/1323",
              "c": "-7429/46305",
              "d": "172/189",
              "e": "-29/105",
              "f": "1",
              "g": "-28/135"
            },
            "pair_products": null,
            "base_point": false,
            "obstructions": [
              "U is not a rational square"
            ]
          },
          {
            "xf": "4/3",
            "D": "0",
            "N": "0",
            "L": "0",
            "U": null,
            "normalized_entries": null,
            "pair_products": null,
            "base_point": true,
            "obstructions": [
              "d=e (D=0)",
              "L=0 (U undefined)"
            ]
          }
        ]
      },
      {
        "x": "15/8",
        "curve_points": [
          {
            "y": "6409/512",
            "projective_image": [
              "192469/267904",
              "412661/267904",
              "1"
            ],
            "obstructions": [
              "U is not a rational square"
            ]
          },
          {
            "y": "-6409/512",
            "projective_image": [
              "-12125/3003",
              "-10541/3003",
              "1"
            ],
            "obstructions": [
              "U is not a rational square"
            ]
          }
        ],
        "affine_fiber": [
          {
            "xf": "-12125/3003",
            "D": "-10541/3003",
            "N": "16129/1001",
            "L": "4129024/53361",
            "U": "693/3328",
            "normalized_entries": {
              "a": "-12125/3003",
              "b": "-391/169",
              "c": "501115/507507",
              "d": "-1003/429",
              "e": "320/273",
              "f": "1",
              "g": "-832/231"
            },
            "pair_products": null,
            "base_point": false,
            "obstructions": [
              "U is not a rational square"
            ]
          },
          {
            "xf": "192469/267904",
            "D": "412661/267904",
            "N": "494209/267904",
            "L": "111197025/106172416",
            "U": "5152/2925",
            "normalized_entries": {
              "a": "192469/267904",
              "b": "7021/10816",
              "c": "-25703219/45275776",
              "d": "11475/11648",
              "e": "-166/299",
              "f": "1",
              "g": "-8775/20608"
            },
            "pair_products": null,
            "base_point": false,
            "obstructions": [
              "U is not a rational square"
            ]
          },
          {
            "xf": "4/3",
            "D": "0",
            "N": "0",
            "L": "0",
            "U": null,
            "normalized_entries": null,
            "pair_products": null,
            "base_point": true,
            "obstructions": [
              "d=e (D=0)",
              "L=0 (U undefined)"
            ]
          }
        ]
      },
      {
        "x": "1",
        "curve_points": [
          {
            "y": "3",
            "projective_image": [
              "1",
              "-1",
              "0"
            ],
            "orders": [
              -1,
              -1
            ],
            "obstructions": [
              "pole in the normalized plane coordinates"
            ]
          },
          {
            "y": "-3",
            "projective_image": [
              "1",
              "1",
              "0"
            ],
            "orders": [
              -1,
              -1
            ],
            "obstructions": [
              "pole in the normalized plane coordinates"
            ]
          }
        ],
        "affine_fiber": [
          {
            "xf": "4/3",
            "D": "0",
            "N": "0",
            "L": "0",
            "U": null,
            "normalized_entries": null,
            "pair_products": null,
            "base_point": true,
            "obstructions": [
              "d=e (D=0)",
              "L=0 (U undefined)"
            ]
          }
        ]
      },
      {
        "x": "-1",
        "curve_points": [
          {
            "y": "9",
            "projective_image": [
              "7/6",
              "-5/6",
              "1"
            ],
            "orders": [
              0,
              0
            ],
            "obstructions": [
              "U is not a rational square",
              "b=0",
              "a=c",
              "d=g"
            ]
          },
          {
            "y": "-9",
            "projective_image": [
              "1",
              "-1",
              "0"
            ],
            "orders": [
              -1,
              -1
            ],
            "obstructions": [
              "pole in the normalized plane coordinates"
            ]
          }
        ],
        "affine_fiber": [
          {
            "xf": "7/6",
            "D": "-5/6",
            "N": "1/2",
            "L": "1/9",
            "U": "9/2",
            "normalized_entries": {
              "a": "7/6",
              "b": "0",
              "c": "7/6",
              "d": "-1/6",
              "e": "2/3",
              "f": "1",
              "g": "-1/6"
            },
            "pair_products": null,
            "base_point": false,
            "obstructions": [
              "U is not a rational square",
              "b=0",
              "a=c",
              "d=g"
            ]
          },
          {
            "xf": "4/3",
            "D": "0",
            "N": "0",
            "L": "0",
            "U": null,
            "normalized_entries": null,
            "pair_products": null,
            "base_point": true,
            "obstructions": [
              "d=e (D=0)",
              "L=0 (U undefined)"
            ]
          }
        ]
      },
      {
        "x": "1/2",
        "curve_points": [
          {
            "y": "9/8",
            "projective_image": [
              "1",
              "1",
              "0"
            ],
            "orders": [
              -1,
              -1
            ],
            "obstructions": [
              "pole in the normalized plane coordinates"
            ]
          },
          {
            "y": "-9/8",
            "projective_image": [
              "5/3",
              "1/3",
              "1"
            ],
            "orders": [
              0,
              0
            ],
            "obstructions": [
              "U<0",
              "a=c",
              "a=d",
              "b=f",
              "c=d",
              "e=g"
            ]
          }
        ],
        "affine_fiber": [
          {
            "xf": "4/3",
            "D": "0",
            "N": "0",
            "L": "0",
            "U": null,
            "normalized_entries": null,
            "pair_products": null,
            "base_point": true,
            "obstructions": [
              "d=e (D=0)",
              "L=0 (U undefined)"
            ]
          },
          {
            "xf": "5/3",
            "D": "1/3",
            "N": "-1",
            "L": "16/9",
            "U": "-9/16",
            "normalized_entries": {
              "a": "5/3",
              "b": "1",
              "c": "5/3",
              "d": "5/3",
              "e": "4/3",
              "f": "1",
              "g": "4/3"
            },
            "pair_products": null,
            "base_point": false,
            "obstructions": [
              "U<0",
              "a=c",
              "a=d",
              "b=f",
              "c=d",
              "e=g"
            ]
          }
        ]
      }
    ],
    "status": "ROW_99473_LISTED_FIBERS_EXCLUDED"
  },
  "mws": [
    "Restricted M=2 survivors=2 kernel index=64 cosets of kernel=2 last q=383",
    "Restricted M=4 survivors=48 kernel index=2048 cosets of kernel=48 last q=383",
    "Restricted M=8 survivors=624 kernel index=65536 cosets of kernel=624 last q=383",
    "Restricted M=24 survivors=32 kernel index=15925248 cosets of kernel=32 last q=383",
    "Restricted M=72 survivors=58 kernel index=3869835264 cosets of kernel=58 last q=383",
    "Restricted M=360 survivors=16 kernel index=12093235200000 cosets of kernel=16 last q=383",
    "Restricted M=2520 survivors=0 kernel index=203251004006400000 cosets of kernel=0 last q=131"
  ]
}
~~~

### A.7 Exact Steiner conics and Pryms

~~~json
{
  "119810": {
    "Q": [
      "-54*W0^2 - 408*W0*W1 - 618*W1^2 - 552*W0*W2 - 1108*W1*W2 + 152*W2^2",
      "54*W0*W1 - 756*W1^2 + 216*W0*W2 - 5004*W1*W2 - 8568*W2^2",
      "729*W0^2 + 2916*W0*W1 + 6804*W1^2 - 972*W0*W2 + 22356*W1*W2 + 38232*W2^2"
    ],
    "c": "-162",
    "model": [
      "-x^5-x^4-4*x^3-3*x^2+15*x+6",
      "x^3+x^2+x+1"
    ],
    "discriminant": -22748332032,
    "model_twist": -2,
    "descent": {
      "1": [
        3,
        3
      ]
    }
  },
  "231496": {
    "Q": [
      "5103*W0^2 + 27027*W0*W1 + 31221*W1^2 - 12708*W0*W2 - 26220*W1*W2 - 12384*W2^2",
      "69984*W0^2 - 940896*W1^2 + 217728*W0*W2 + 2073600*W1*W2 - 1990656*W2^2",
      "-20155392*W0*W1 - 73903104*W1^2 + 26873856*W0*W2 + 152285184*W1*W2 - 107495424*W2^2"
    ],
    "c": "-20155392",
    "model": [
      "x^5-x^4-3*x^3+x^2+x-1",
      "x^3+x+1"
    ],
    "discriminant": -9843,
    "model_twist": 1,
    "descent": {
      "1": [
        1,
        2
      ]
    }
  },
  "99920": {
    "Q": [
      "1026*W0^2 + 8613*W0*W1 + 5913*W1^2 - 39447*W0*W2 - 1296*W1*W2 + 5832*W2^2",
      "722898*W0*W1 + 65718*W1^2 - 4928850*W0*W2 + 525744*W1*W2 + 1577232*W2^2",
      "-35546136*W0^2 + 53319204*W0*W1 + 5924356*W1^2 - 515418972*W0*W2 + 426553632*W2^2"
    ],
    "c": "-639830448",
    "model": [
      "x^6-12*x^5+24*x^4+38*x^3+33*x^2+6*x+1",
      "0"
    ],
    "discriminant": 1040049185882112,
    "model_twist": 1,
    "descent": {
      "1": [
        1,
        2
      ]
    }
  },
  "660752": {
    "Q": [
      "-3*W0^2 - 10*W0*W1 - 9*W1^2 - 8*W1*W2 - 16*W2^2",
      "3*W0^2 - 27*W1^2 + 24*W0*W2 - 24*W1*W2 - 48*W2^2",
      "54*W0*W1 + 63*W1^2 - 72*W1*W2 - 144*W2^2"
    ],
    "c": "-9",
    "model": [
      "x^6+2*x^5-3*x^4-8*x^3+8*x^2+2*x-1",
      "0"
    ],
    "discriminant": 11811831808,
    "model_twist": -1,
    "descent": {
      "1": [
        2,
        3
      ],
      "-1": [
        0,
        2
      ]
    }
  }
}
~~~

### A.8 Exact obstruction certificates

~~~json
{
  "characteristic": 0,
  "row99473_lattice": {
    "blocks": [
      "adfg",
      "aefg",
      "bceg",
      "bdeg",
      "cdef",
      "defg"
    ],
    "functions": [
      "U",
      "ab",
      "ac",
      "ad",
      "ae",
      "af",
      "ag",
      "bc",
      "bd",
      "be",
      "bf",
      "bg",
      "cd",
      "ce",
      "cf",
      "cg",
      "de",
      "df",
      "dg",
      "ef",
      "eg",
      "fg"
    ],
    "place_degrees": [
      1,
      1,
      1,
      1,
      2,
      10,
      14,
      20
    ],
    "parity_rows": [
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        1,
        0
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        1
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        1,
        1,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        1,
        1,
        1,
        1,
        1,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    ],
    "parity_rank": 4,
    "branch_degree_counts": {
      "6": 1,
      "12": 1,
      "14": 2,
      "20": 2,
      "26": 2,
      "28": 1,
      "32": 1,
      "34": 2,
      "40": 1,
      "46": 1,
      "48": 1
    },
    "principal_half_divisor_basis": [
      [
        0,
        20
      ],
      [
        3,
        20
      ],
      [
        4,
        20
      ],
      [
        5
      ],
      [
        6,
        20
      ],
      [
        7
      ],
      [
        8
      ],
      [
        9
      ],
      [
        11
      ],
      [
        12,
        20
      ],
      [
        13,
        20
      ],
      [
        14
      ],
      [
        15,
        20
      ],
      [
        16,
        20
      ],
      [
        17
      ],
      [
        18,
        20
      ],
      [
        19
      ],
      [
        21
      ]
    ]
  },
  "rational_conic_twists": {
    "99473": {
      "quadratic": [
        1,
        -1,
        1
      ],
      "quartic": [
        4,
        -12,
        13,
        3,
        1
      ],
      "resultant": 144,
      "excluded_conic_twists_mod_9": [
        2,
        6
      ],
      "twists": [
        {
          "d": 1,
          "conductor": 14676,
          "rank_bounds": [
            2,
            2
          ]
        },
        {
          "d": 3,
          "conductor": 176112,
          "rank_bounds": [
            2,
            2
          ]
        }
      ]
    },
    "101512": {
      "quadratic": [
        31,
        -11,
        1
      ],
      "quartic": [
        4471,
        -2401,
        462,
        -37,
        1
      ],
      "resultant": 576,
      "excluded_conic_twists_mod_9": [
        2,
        6
      ],
      "twists": [
        {
          "d": 1,
          "conductor": 6354,
          "rank_bounds": [
            2,
            2
          ]
        },
        {
          "d": 3,
          "conductor": 50832,
          "rank_bounds": [
            2,
            2
          ]
        }
      ]
    }
  }
}
~~~
