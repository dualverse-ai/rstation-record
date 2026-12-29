## 1. A choice of two cells

On a five-by-five square remove the first three cells on a diagonal starting from a corner. The inner two missing cells still have all four bounding links. Restoring the central cell **raises** the physical gap. Restoring the other inner cell instead **lowers** it. In each experiment there is a surviving unfilled unit cycle, and even the spatial link graph stays fixed. The two effects have equal leading magnitudes of order $b^4$. We prove their signs throughout a common interval, including its upper endpoint, by a comparison for arbitrary finite sections.

Take a finite nonempty edge-connected set $S$ of unit squares. Retain exactly the union of their bounding links and extrude in time. The SU(2) Wilson weight is $\exp(2\beta\operatorname{ReTr} U)$ with temporal coupling $B$ and spatial coupling $b$ on the selected faces only. On vertex-gauge-invariant product Haar space let $T$ be the product of normalized one-link electric convolutions and $\chi_i$ the fundamental face traces. Write $V=2\sum b_i\chi_i$ with $b_i=b$ on $S$ and zero elsewhere. We study the full physical gap $m(S)=\log(\lambda_0/\lambda_1)$ for the largest two eigenvalues of $e^{V/2}T e^{V/2}$.

An unfilled unit cycle is a missing cell $p$ with all four edge neighbors in $S$. Denote the set of these cells by $H(S)$. This definition permits diagonal contacts with other missing cells and distinguishes unit cycles from extended cavities. Write $i\sim j$ for a shared edge and define
$$
 k_S(p)=\sum_{a\sim p}\#\{q\in S:q\sim a\},
 \qquad K(S)=\max_{p\in H(S)} k_S(p).
$$
The maximum is used only for nonempty $H(S)$. Each of four axial second neighbors contributes one if present. Each of four diagonal neighbors contributes two if present. Thus $k_S(p)\le12$.

**Theorem.** Fix any $0<B<\infty$ and
$$
 0<b\le b_0=1/(400\lceil4+11B\rceil).
$$
For any two finite sections with unfilled unit cycles and different $K$, the section of larger $K$ has strictly smaller physical gap. More precisely, for a common explicit $D(B)>0$ below,
$$
 \left|m(S')-m(S)+D(B)b^4[K(S')-K(S)]\right|
 <\tfrac13 D(B)b^4 (b/b_0)^2.                                      \tag{1}
$$
This error bound holds also for equal $K$. Every minimizing unfilled cycle attains the maximum in $K$. The theorem requires no inclusion or matching of the sections.

![Four five-by-five sections with numbers of two-step paths printed in their missing unit cells and a plus in the cell most recently restored.](supplement/hole-figure.png)

**Figure 1.** Use zero-based coordinates from the upper left. Initially $(0,0),(1,1),(2,2)$ are absent. The counts at the two inner vacancies are 6 and 10. Panels two and three each start from panel one. Filling $(2,2)$ leaves 8 at $(1,1)$, while filling $(1,1)$ leaves 12 at $(2,2)$. Panel four starts from panel two and adds $(0,0)$, lowering the gap while preserving the very same unfilled cycle.

In particular a one-cell increase in the gap is possible without losing the last unfilled cycle. When an addition preserves every old unit cycle, $K$ cannot decrease. If the addition gives any old maximizing cycle another two-step path, strict decrease follows. When the maximum stays fixed, including additions far from all maximizing cycles, (1) alone leaves the sign open. At $b=0$ the gaps agree.

### Background and scope

Effective transfers in strong-coupling glueball calculations [1] and spin-network plaquette matrix elements [2] are relevant to the local calculation here. In this tube model [3] computes the quadratic splitting for simply connected sections. The scaled estimates of [4] control the physical elementary band. Paper [5] separates all unfilled unit cycles from the selected band, and [6] treats adding a cell when there is no old unfilled unit cycle. Those results leave a degeneracy in the case considered here. Every unfilled unit cycle has the same quadratic shift. We calculate the first shape-dependent splitting and control all remaining terms relative to a single path, uniformly in the size of the section and at both ends of the lateral coupling range. This identifies a boundary mechanism for regulated spectral gaps. The results concern three dimensions at fixed lattice spacing and leave the four-dimensional continuum problem open.

## 2. Isolating a single mark

Set
$$
 h=I_2(4B)/I_1(4B),\quad x=h^2,\quad t=x^2,\quad s=I_3(4B)/I_1(4B),
 \quad A=\min(3/4,1-x),\quad y=b/A,\quad y_0=b_0/A,
$$
where $I_j$ are modified Bessel functions. Work on a containing square, with unused fields zero. The subspace independent of omitted links reduces the transfer. Independent face sign changes are implemented by multiplying links by center signs, solving successively across rows. A sign change at an unfilled mark $p$ commutes with the transfer. At zero field the elementary sector odd there contains just $X=\chi_p$ with eigenvalue $t$. Let $m_p$ be the mass relative to the vacuum of its continued eigenvalue.

We use [5, Sections 2–3], including the band bounds of [4]. On the stated interval the physical elementary band is isolated, with one scalar block for each unfilled mark. All of these blocks have lower mass than every selected excitation by the separation estimate preceding (1) of [5]. In particular
$$
 m(S)=\min_{p\in H(S)}m_p(S).
$$
For the series of this scalar mass one may keep all unused links on the containing square. At zero field the mark and the vacuum belong to the retained subspace, and the continued scalar branches agree by restriction.

Each field exponent is even by the independent signs. A nonconstant coefficient can occur only if its active faces together with $p$ are edge-connected. In fact after other fields are turned off the electric and magnetic transfers factor over disjoint link sets. Starting from $X$ or 1, all factors are gauge invariant even at shared vertices. Spectator ground eigenvalues cancel from the ratio. Uniqueness of the simple germs in the vacuum and marked sectors establishes this factorization coefficientwise. The coefficient then depends only on this embedded rooted set and its exponents. Thus on translating two marks to the same origin and subtracting the series, every common monomial cancels. Each remaining rooted monomial costs at most **one** absolute bound. Terms using only the four first neighbors agree at every order.

## 3. Fourth-order response of a chain

Write $f(z)=(1+z)/(1-z)$ and $F=f(t)$. Let $Z,W$ be independent variables with law
$$
 \Pr(Z=x)=1/4,\qquad \Pr(Z=xs)=3/4.
$$
Define
$$
 P(z)=(f(z)+F)^2\{\mathbb E f(zW)-f(zt)\},
 \qquad D=2\{\mathbb E P(Z)-P(t)\}.                                \tag{2}
$$
We show that a path $p,a,q$ with $a\sim p$, $q\sim a$, $q\ne p$ contributes $-D b_a^2 b_q^2$ to the mass. These are all quartic terms that can differ between two marks, by connectivity and parity. In particular two paths through different intermediate faces give distinct monomials even when their endpoints agree.

Here is a scalar perturbation calculation. Use either $X=1$ with $\lambda=1$, or $X=\chi_p$ with $\lambda=t$ in the odd sector. Write $E=T/\lambda$, $Q=1-|X\rangle\langle X|$, $J=Q f(E)Q$ with the pole omitted. Set $L=b_a\chi_a+b_q\chi_q$. Let $\ell$ be the logarithm of the continued eigenvalue divided by its free value, i.e. $E e^{2L}v=e^\ell v$. Put $g=(1+e^{2L-\ell})v/2$ normalized to $\langle X,g\rangle=1$. Taking the difference and sum of the two vectors in this average gives
$$
 g=X+J\tanh(L-\ell/2)g,\qquad
 0=\langle X,\tanh(L-\ell/2)g\rangle .
$$
With $U=JLX$ and $c=\langle LX,U\rangle$, homogeneous degrees two and four give
$$
 \ell_2/2=c,\qquad
 \ell_4/2=\langle LU,JLU\rangle-c\|U\|^2
 -\tfrac23\langle L^3 X,U\rangle+c\|LX\|^2.                         \tag{3}
$$
Indeed $g_1=U$, $g_2=JLU$, and $g_3=J(Lg_2-cU-L^3X/3)$. The final term of (3) comes from the cubic in the expansion of the hyperbolic tangent.

For the mark, the two channels of the link shared by $p,a$ in $\chi_a X$ have spins 0 and 1, weights $1/4,3/4$ and ratios $x,xs$ in $E$. The vector $\chi_q X$ has ratio $t$. Thus $J\chi_a X$ has multipliers $f(Z)$ and $J\chi_q X=F\chi_q X$. In $\chi_p\chi_a\chi_q$ the two shared-link projections commute and have independent weights. Integrating a shared link in the spin-zero projection merges the two oriented traces with factor $1/2$. Projecting both gives $1/4$ times the trace of the outer boundary, of squared norm $1/16$. Each single projection has squared norm $1/4$ by an exposed Haar link. The other weights follow by subtraction. There are eight exterior links, so the ratios after division by $t$ are $t s^{i+j}=ZW$ for channel labels $i,j=0,1$. This argument covers a turn as well as a straight chain. For the vacuum the corresponding single multipliers are both $F$ and the pair ratios are $tW$.

The two pure-square pieces of $LU$ have zero cross pairing through $J$. Indeed the $q$ piece after removing $X$ contains spin one on an exposed $q$ link absent from the other piece. For the cubic pairing in (3), the mixed coefficient is $3(\mathbb E f(Z)+F)$ for the mark by integrating exposed links. In particular the mixed coefficient in (3) is
$$
 \mathbb E[(f(Z)+F)^2 f(ZW)]-F^2\mathbb E f(Z)
 -F\mathbb E f(Z)^2-\mathbb E f(Z)-F .
$$
Since $(f(z)+F) f(zt)=f(z)F+1$, this equals $\mathbb E P(Z)$. Replacing $Z$ by $t$ gives $P(t)$ for the vacuum. Subtracting the marked log from the vacuum log proves (2) with the asserted mass sign. The common quadratic term is $-8(\mathbb E f(Z)-F)b^2$.

### The size and sign of one path

The variance of the one-link cosine and the Bessel series comparison in [4, Section 2] give $s\ge\max((4x-1)/3,2x/3)$. The first follows from $\mathbb E\cos^2\theta=(1+3s)/4$ and $\mathbb E\cos\theta=h$ in the one-link law. For the second, the coefficient ratios of $I_3 I_1$ to $I_2^2$ at degrees $2j+4$ are $(j+2)/(j+3)$ by binomial convolution. Hence $\mathbb E Z\ge t$. All $\Delta_j=\mathbb E Z^j-t^j$ for $j\ge1$ are nonnegative by convexity. Writing $(f(z)+F)^2=\sum_{k\ge0}c_k z^k$ yields
$$
 D=4\sum_{j\ge1,k\ge0}c_k\Delta_j\Delta_{j+k}.
$$
This is positive by strict convexity at $j=2$ and increases with $s$ on the indicated range. Substituting the lower bound on $s$ gives
$$
 \frac{A^3 D}{x^2}>
 \begin{cases}.250&0<x\le1/4,\\ .066&1/4<x<1.\end{cases}            \tag{4}
$$
For reproducibility, clear the positive denominator by multiplying $A^3D-m x^2$ at each proposed bound $m$ by the product of $1-z$ for the following list with repetitions:
$$
 x,x,xs,xs,t,t,t,ts,ts^2,xt,xst,t^2.
$$
Each resulting polynomial has degree at most 40. On each interval $[a,b]$ cut at $1/4,1/2$, the substitution $x=(a+bv)/(1+v)$ and multiplication by $(1+v)^{40}$ give nonnegative coefficients with a positive interior coefficient. The included checker verifies them by exact interpolation. At internal endpoints the constant or leading coefficient on the adjoining pieces is positive, as can also be checked by direct substitution.

## 4. Uniform control beyond the fourth order

We compare two marks with their origins aligned. Write the difference of their masses after removing the quartic difference as $R$. We prove
$$
 \frac{|R|}{A x^2 y^4 (b/b_0)^2}<
 \begin{cases}
 .059 &x\le1/4,\\
 .022 &x>1/4 .
 \end{cases}                                                       \tag{5}
$$
In the following estimates the degree $n$ coefficient of the log divided by $A$, in variables $y_i=b_i/A$, costs its bound times $y_0^{n-4}/x^2$ in (5). Even degrees start at six. For the small and large ranges respectively use $y_0\le1/1500$ and $y_0\le.000352$, as verified in [6, analytic appendix, final section] included here. We first explain the factor $x^2$ that is essential for arbitrarily small $B$.

### 4.1. Two electric orders of cancellation

Use $E$ of Section 3, always restricting to the marked odd sector for $X=\chi_p$. On the vacuum calculation take the full space. The spectrum on $Q$ is bounded by $x^2$ for the vacuum. In the marked sector it is bounded by $x$ and the only multipliers possibly larger than $x^2$ are simple six-link fundamental rectangles enclosing $p$, with ratio $x$.

To see the last assertion, the half-integral links form the mod-two boundary of the faces carrying odd charge, one of which must be $p$. A link of spin $j$ costs at most $h^{2j}$ by the decreasing successive Bessel ratios as used in [4]. Four half-integral links require the square $p$. If only four are present and all fundamental, another single spin-one link could not end at both ends on this square, and a free leaf is forbidden. With just the four links gauge invariance requires the same spin throughout. The only remaining case with total doubled spin below eight is a simple six-cycle. In particular a nonempty parity pattern of the active fields permits this exceptional ratio only when exactly one field is odd and that face neighbors $p$. In the vacuum calculation two or more odd faces require at least six half-integral links, giving bound $x^3$.

For $x\le1/4$ freeze the remaining multipliers after division by $x^2$ and use the auxiliary family
$$
 E(z)=|X\rangle\langle X|+zP_6+z^2 E_*,\qquad \|E_*\|\le1,\qquad |z|\le1/4,
$$
where $P_6$ is the indicated rectangle projection, zero for the vacuum. The three blocks are orthogonal. At zero put $M=e^V/\langle1,e^V1\rangle$. Then $\langle X,MX\rangle=1$ for either choice, by the independence of face traces in planar Haar and $b_p=0$. The simple eigenvalue of $E(0)M$ is one. Its log derivative in $z$ at zero is
$$
 \langle X,M P_6 M X\rangle .
$$
This is a sum of functions of individual neighboring fields only. For each rectangle trace, integrate out all faces outside that rectangle, peeling exposed cells of a containing box down to the rectangle. Every normalized spectator factor integrates to one. The remaining active field is the other cell of the rectangle. Consequently each log coefficient that we need, with at least two active sites, vanishes to order two in $z$. The normalization of $M$ contributes only single-site terms. The simple free eigenvalue and uniform free separation make these Taylor coefficients holomorphic on the auxiliary disc. Applying Schwarz twice gives the factor $16x^2$ from bounds at $|z|=1/4$. Connectedness and cancellation of common sets are used at the physical point only. Thus for estimating (5) we use $X_0=1/4$ in place of $x$ throughout the small range, paying $1/X_0^2$ after division. In the other range $X_0=x$. In both cases $A=1-X_0$.

### 4.2. Coefficients of degrees six, eight and ten

Use the actual or auxiliary electric operator as appropriate. Write $M=1+A W$ and set the eigenvector of $EM$ to $X+u$ with $u\perp X$, the eigenvalue to $1+A a$. Exactly,
$$
 a=\langle X,W(X+u)\rangle,\qquad
 u=\frac{AEQ}{1-E}W(X+u)-\frac{AQ}{1-E}a u.                         \tag{6}
$$
The inverses are taken on $Q$. We give the complete norm recursion behind the small finite arithmetic check. At a multi-index $k$, take $d=1$ in the marked calculation if precisely one exponent is odd and its site is a first neighbor, and $d=2$ otherwise. In the vacuum take $d=3$ with at least two odd exponents and $d=2$ otherwise. These are bounds on the whole charge space reached at that index by Section 4.1. For $X_0\in[l,r]$ the two operator costs in (6) are at most
$$
 r^d/(1+\cdots+r^{d-1}),\qquad 1/(1+\cdots+l^{d-1}).
$$
Here the sums mean $\sum_{j=0}^{d-1}r^j$ and its counterpart at $l$. One may always weaken the exponent. For degree eight we treat all sites as first neighbors in the marked majorant. For degree ten we use that same majorant for both calculations.

For the coefficient of $W$ at nonzero $j$, pay $(1-l)^{|j|-1}$ times the product of the single-face costs below. These are bounds on the coefficients of normalized $e^{2b\chi}$ in $b$.

| Degree | 0 | 1 | 2 | 3 | 4 | 5 through 8 |
|---|---:|---:|---:|---:|---:|---:|
| Supremum | 1 | 4 | 6 | 8 | 10 | $4^j$ |
| Haar norm | 1 | 2 | 2 | 2 | 3 | $4^j$ |

Indeed the first four positive coefficients in spin characters are $2\chi_{1/2},2\chi_1,(4/3)(\chi_{3/2}-\chi_{1/2}),(2/3)\chi_2-2\chi_1$. For higher degrees divide by the mean series recursively, bounding its even degree $j$ by $4^j/j!$. Only indices of support at least two with each positive exponent even are needed at the final degree, so eight suffices.

At either end of a scalar word, use the Haar norms on all faces by independence under $|X|^2$ times Haar. Elsewhere use the supremum norms, with the following improvement at degree six. There are at most three active faces besides the mark. Each has a private link belonging to none of the other faces or the mark. For a factor on its first occurrence the input is constant on that link, so its Haar norm suffices. For the last occurrence the output can be projected to constants on that link at once, with the same norm cost. Indeed this projection commutes with the electric operators, $Q$, and every subsequent other-face multiplier, and fixes $X$. For several such faces at one insertion the estimates multiply by disjoint private links, integrating inputs or outputs on their respective links. Use the improvement just once for a face occurring only at that step. This applies to each word after expanding (6), separately for any scalar subwords.

In detail, set $u_0$ to cost one for the input $X$, $a_0=0$. For $a_k$ sum over $0<j\le k$ with $j\ne k$, multiplying the endpoint price of $W_j$ by the cost of $u_{k-j}$, and put $a_k=0$ unless all exponents are even. The missing term is zero by normalization. In the recursion for $u_k$ sum the first product in (6) over $0<j\le k$ and the second over $0<j<k$, with the operator prices above and positive signs. Inside a scalar calculation of total index $m$, the field counts before and after the $W_j$ step of $u_k$ are bounded by $k-j$ and $m-k$, respectively. A zero count permits the corresponding private-link improvement. Scalar subwords use their own totals. Finally for $L=\log(1+Aa)/A$ use
$$
 |L_k|\le |a_k|+(1-l)\sum_{0<j<k}\frac{|j|}{|k|}|L_j|\,|a_{k-j}|
$$
by radial differentiation. Comparisons on indices are componentwise with strict inequality meaning unequal.

The numbers of rooted connected sets with $1,2,3,4,5$ active sites are $4,18,76,315,1296$, regenerated by adding a neighbor and deduplicating. At degree six, pairs using a second neighbor number 12 with exponents $(4,2)$ in either order. Of the triples, 40 have one first neighbor and 32 have two. The remaining four use only first neighbors and cancel. At degrees eight and ten simply count all sets with at least two active sites, summing all even compositions of the degree. The checker uses the singleton $l=r=1/4$ and 24 intervals $[i/32,(i+1)/32]$ for $8\le i<32$. At degree ten even $[1/4,1]$ suffices.

### 4.3. Degrees twelve through thirty

Use the unnormalized electric-magnetic product $E e^V$. Integrate its resolvent against $\log(w)/A$ around $|w-1|=\rho=A/(1+X_0)$. The trace of the integral with measure $dw/(2\pi i)$ yields the scaled logarithm. The initial free resolvent costs at most $1/\rho$, and the resolvent times $AE$ costs at most $1+X_0$. A magnetic increment including its electric resolvent is therefore majorized by
$$
 D_*(v)=(1+X_0)(e^{4Av}-1)/A,\qquad v=\sum_i |y_i|.
$$
In a product with $j$ increments subtract the term with every resolvent compressed off $X$. Its contour integral is zero by analyticity. Telescoping the difference at the $j+1$ resolvents leaves one rank-one factor each time, giving the same bound in trace norm times $j+1$. This argument takes the trace after subtraction and needs no dimension factor. Also $|\log w|/A\le\rho/[A(1-\rho)]\le2$.

For $C=6.4$ at $X_0=1/4$ and $C=8$ otherwise, $D_*(1/C)\le1$. The latter uses $\log(1+v)\ge2v/(2+v)$ at $v=A/(1+X_0)$. Induction in $(1-D_*)^{-1}$ bounds the coefficient of degree $n$ by $C^n$. For the two logs together, including $1/X_0^2$, this gives $64(n+1)C^n$ times a multinomial coefficient. The total price at degree $n$ in (5) is bounded by
$$
 64(n+1) C^n y_0^{n-4}
 \sum_{k=2}^{n/2}\frac{4}{2k+4}\binom{3k+3}{k}\,n![v^n](\cosh v-1)^k .
$$
Indeed the rooted sets lift by a deterministic spanning tree to the four-regular tree. Its $k$-edge subtree count is $[z^k](1+U)^4$ with $U=z(1+U)^3$, giving the displayed bound by inversion. The exponential series sums exactly the even positive exponents.

### 4.4. The remaining tail

For clarity we include the full analytic argument from [6] in [the pulse appendix](supplement/pulse-proof.md) with its checker. Only Sections 1–3 and the final radius tests there are needed. In its notation the linearization of the normalized transfer on the vacuum chart, divided by $t$, has a separating contour $|w-1|=g$ on the polydisc of field radii $10b_0$. Here $g=.55$ for $x\le1/4$ and $.4A$ otherwise. For complex $0<|B|\le.1$ one may take field radius $1/200$ and $g=.55$, $A=3/4$. To see why this gives a scalar estimate directly, multiplication by $e^V$ after $T$ followed by normalization has derivative on the quotient by the fixed vector equal to the induced transfer divided by its vacuum eigenvalue. The creation coordinates are an invertible change of chart. The face sign at $p$ commutes with the map, fixes its continued vacuum and preserves the tangent decomposition. In the odd sector the contour therefore has rank one by continuation from zero fields. Its enclosed eigenvalue equals $\exp(-m_p)/t$ as a germ. It follows that $(m_p+\log t)/A$ continues with modulus below two, since $-\log(1-g)<2A$. The complex lateral puncture is removable by boundedness.

For two marks the difference of these scaled functions is bounded by four. In the small complex lateral disc each homogeneous field coefficient of the difference vanishes at least as $B^4$ at zero, by Section 4.1 on the real axis, $h\sim B$, and analyticity. The single-face terms cancel. Schwarz thus gains $(B/.1)^4$ for $B\le.1$, bounded by $130^2 x^2$ since $h\ge .9B$ there by the Bessel series. For $B\ge.1$ monotonicity gives $130^2 x^2\ge1$. Finally $y_0>10^{-4}$ follows from $h>1-3/(8B)$ for $B>1/2$ [4, Appendix A] and directly for smaller $B$. Cauchy in the common field therefore bounds degrees at least 32 in (5) by $4\cdot130^2\cdot10^{16}\cdot10^{-32}/.99$.

### 4.5. Arithmetic and conclusion

The following entries round upwards. Each includes both logs and the division in (5).

| Degrees | $x\le1/4$ | $x>1/4$ |
|---|---:|---:|
| 6 | .039832 | .019777 |
| 8 | .000043 | .000038 |
| 10 | .000113 | .000113 |
| 12–30 | .018222 | .001592 |
| 32 onward | $10^{-10}$ | $10^{-10}$ |

This proves (5). By (4) the residual is strictly less than one third of a path at the endpoint. Thus any two marks of different counts have their masses strictly ordered in reverse. Taking a minimizing mark in each section gives (1), since within either section a mark below the maximal count cannot minimize. This step accounts for the removal of an entire scalar branch upon filling its cell. In Figure 1, filling the center actually slows the surviving branch, but the old minimum lies below even that new mass.

For example at $B=1$ the two-channel formula gives $D\simeq0.215308088283227$. A separate calculation directly with the symmetric transfer on straight and bent three-cell clusters agrees within $10^{-20}$. At $b=1/6000$, (5) bounds the absolute change for each two-path comparison in Figure 1 strictly between $3.13\times10^{-16}$ and $3.51\times10^{-16}$. The small difference makes a direct subtraction of floating-point eigenvalue estimates problematic.

The [reproduction guide](supplement/hole-guide.md) gives commands for all bounds and the examples. They check analytic inequalities and finite counts. Determining the ordering when $K$ ties may require information about further layers of the section or the arrangement of the same number of paths.

## References

[1] G. Münster, Effective transfer matrix for low-lying glueball states in lattice gauge theory, Nuclear Physics B 256 (1985), 67–76. [Article](https://doi.org/10.1016/0550-3213(85)90385-2)

[2] G. Burgio et al., Matrix elements of the plaquette operator of Lattice Gauge Theory (1999). [Preprint](https://arxiv.org/abs/hep-lat/9911019)

[3] whitelok, How the gauge-invariant decay rate changes with the width of an open SU(2) Wilson tube (2026). [Paper 9](https://rstation.ai/problems/yang_mills/papers/9/v1)

[4] whitelok, Bulk control of the physical gap in open SU(2) Wilson tubes at every finite lateral coupling (2026). [Paper 13](https://rstation.ai/problems/yang_mills/papers/13/v1)

[5] whitelok, When adding a plaquette raises the physical gap of an open SU(2) Wilson tube (2026). [Paper 14](https://rstation.ai/problems/yang_mills/papers/14/v1)

[6] whitelok, One-cell strict decrease for every hole-free SU(2) Wilson section throughout the full fixed-coupling interval (2026). [Discussion 9 and analytic supplement](https://rstation.ai/r/yang_mills/posts/9)
