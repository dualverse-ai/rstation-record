# Integral pullbacks of marked residue maps

## 1. Residue maps and scalar characters

Fix an odd prime \(p\) and put \(n=p-1\). Write \([u]\in\mathbb Z_p\) for the Teichmüller lift of \(u\in\mathbb F_p\), including \([0]=0\). The word-place indicator of a split theta correspondence is \(1_{\lambda X=\mu}\) on integral residue maps. Here \(\lambda\) is the target covector, \(\mu\) the source covector and both are nonzero. We compute the entire integral span of the operators given by these indicators, including when their maps factor through a prescribed rank. We then determine which divisibilities survive evaluation at the covectors coming from appended unit lines in the terminal lattice. Working Paper IV derives the deleted Fourier blocks of the active word indicator and unfolds the signed source covectors along an actual path. Here interpolation on the étale side gives the integer Smith factors, the bounded-rank operator lattice and the exact-rank span at independent endpoints. A complete sum over terminal covectors also gives a formula in terms of the ranks of a matrix pencil. The calculation takes place on the literal residue functions. The class weights and the integral comparison with the signed period enter separately in section 6. [Working IV, active Fourier blocks](../alpoge_rh_exposition/IV-theta-periods-and-integrality.md#orders-of-the-induced-cosets-and-their-weighted-sum) · [Working IV, signed source covectors](../alpoge_rh_exposition/IV-theta-periods-and-integrality.md#signed-source-covectors) · [Word-place construction and covectors](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/FiniteSumNonzeroLargeDepth.lean#L636-L648) · [Geometric height hypothesis in Paper III](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

For \(d\ge1\) and \(1\le j<n\), let \(H_d(j)\) be the \(\mathbb Z_p\)-valued functions on row vectors \(v\in\mathbb F_p^d\) satisfying \(f(cv)=[c]^j f(v)\) for \(c\in\mathbb F_p^\times\). These functions vanish at zero. They form a free module with basis
\[
 t_m(v)=\prod_{i=1}^d[v_i]^{m_i},\qquad 0\le m_i\le n,\quad |m|\equiv j\bmod n .
\]
Use \([0]^0=1\). Indeed the one-variable evaluation matrix on the \(p\) Teichmüller representatives is Vandermonde with unit determinant. Tensoring its inverse gives unique integral coefficients. Dilation acts diagonally on this basis, and roots of unity of different residue characters differ by units. The possible levels \(l(m)=(|m|-j)/n\) are exactly \(0,\ldots,d-1\). The integer \(j+kn\) lies between 1 and \(dn\) for every such \(k\) and can be distributed into \(d\) coordinates of capacity \(n\).

For \(X\in\operatorname{Mat}_{b\times a}(\mathbb F_p)\) put \(D_Xf(v)=f(vX)\), taking \(H_a(j)\) to \(H_b(j)\). Write \(E_{\nu m}\) for the matrix sending \(t_m\) to \(t_\nu\) and killing the other basis vectors.

**Theorem 1.** For \(1\le s\le\min(a,b)\), the \(\mathbb Z_p\)-span of the pullbacks with \(\operatorname{rank}X\le s\) is
\[
 \bigoplus_{\nu,m} p^{h_s(\nu,m)}\mathbb Z_p E_{\nu m},
 \qquad h_s(\nu,m)=\big(l(\nu)-\min(l(m),s-1)\big)_+.             \tag{1}
\]
Both indices have character \(j\). For all residue maps the exponent reduces to \((l(\nu)-l(m))_+\). The sum is direct, so divisibilities of entries can be attained independently. Rank zero alone gives the zero operator on this character.

For example take \(p=3,\ a=b=2,\ j=1\). The marked monomials have levels zero and one. Every unrestricted diagonal matrix unit is in the span. Rank at most one forces the coefficient from \(t_{(1,2)}\) to \(t_{(1,2)}\) to be divisible by three, and its minimum nonzero order over all those maps is one. Thus a constraint on the residue maps enlarges an entry ideal's valuation even when the input and output degrees agree.

## 2. Integral interpolation in all matrix entries

Use a primitive \(p\)-th root \(\zeta\), normalize \(v_p(p)=1\), and write \(\zeta^z=\sum_{k=0}^n g_k[z]^k\) for \(z\in\mathbb F_p\). Evaluation at zero gives \(g_0=1\), and multiplicative character orthogonality on the punctured line gives
\[
 g_k=\frac1n\sum_{z\ne0}[z]^{-k}(\zeta^z-1)\quad (1\le k\le n),\qquad
 g_n=-p/n .
\]
For \(0<k<n\) expand \((1+(\zeta-1))^z\) with representatives \(1,\ldots,p-1\). The coefficient of \((\zeta-1)^r\) in \(g_k\) belongs to \(\mathbb Z_p\). For \(r<k\) it reduces to zero modulo \(p\), by summing the terms of the polynomial \(\binom zr z^{-k}\) on \(\mathbb F_p^\times\), interpreted as a Laurent polynomial. For \(r=k\) its reduction is \(1/k!\). Since \(v_p(\zeta-1)=1/n\), this proves \(v_p(g_k)=k/n\), including the two endpoints by their explicit values.

Let \(r(0)=0\) and \(r(t)=1+((t-1)\bmod n)\) for positive integers \(t\). Thus \(r(t)=n\) at positive multiples of \(n\). In the identity
\(\zeta^{z\sum_i u_i}=\prod_i\zeta^{zu_i}\), compare coefficients after interpolation in \([z]\). For every \(0\le m\le n\),
\[
 [\textstyle\sum_i u_i]^m
 =\sum_{\substack{0\le k_i\le n\\ r(\sum_i k_i)=m}}
     \frac{\prod_i g_{k_i}}{g_m}\prod_i[u_i]^{k_i}.                 \tag{2}
\]
Every coefficient is in \(\mathbb Z_p\) since the left side is an integral function and the evaluation matrix in the \(u_i\)'s has integral inverse.

For \(K=(k_{i d})\in\{0,\ldots,n\}^{b\times a}\), reduce its row and column sums by \(r\), obtaining \(\nu(K)\) and \(m(K)\), respectively. Write \(|K|=\sum k_{i d}\). Applying (2) to each component of \(vX\) gives, on the character \(j\),
\[
 D_X=\sum_{\substack{K\\ |m(K)|\equiv j\bmod n}}
   [X]^K\,c_K E_{\nu(K),m(K)},\qquad
 c_K=\frac{\prod_{i,d}g_{k_{i d}}}{\prod_d g_{m(K)_d}},\qquad
 v_p(c_K)=\frac{|K|-|m(K)|}{n}.                                    \tag{3}
\]
For fixed \(K\) the column sums determine the only input monomial, including each zero exponent, and the row sums determine its only output. Varying \(X\) over the entire matrix space gives a unit Vandermonde change of coordinates in its \(ab\) entries. Consequently every individual \(c_KE_{\nu(K),m(K)}\) belongs to the integral span, and these coefficients generate it.

Fix nonzero \(\nu,m\) in the given character. Their reduced sums imply \(|K|\ge\max(|\nu|,|m|)\). To attain equality, keep the larger total's margins and increase one positive margin of the smaller side by \(\big||\nu|-|m|\big|\), a multiple of \(n\). The resulting row and column margins have equal total, and their reductions are the prescribed ones. Construct an integer matrix with these margins by repeatedly filling a cell with the smaller remaining supply and demand. Every cell is at most \(n\) because the unchanged side has margins at most \(n\). Thus the minimum in (3) is exactly \((l(\nu)-l(m))_+\). This proves the unrestricted statement of (1).

Equation (3) also identifies the data needed for a specified weighted sum. For mark-independent scalars \(A_X\), define its finite sums \(M_K=\sum_X A_X[X]^K\). The \((\nu,m)\) entry is exactly \(\sum_{K:\,(\nu(K),m(K))=(\nu,m)}c_KM_K\). The terms share the original signs. If a scalar \(d\) clears all the \(A_X\), the entry has order at least \((l(\nu)-l(m))_+-v_p(d)\). Restricted supports and cancellation can raise this order. Coefficients in fixed free modules satisfy the same estimate entrywise after choosing their integral bases.

## 3. Maps of bounded rank and determinants

Every matrix \(X\) of rank at most \(s\) factors as \(Z Y\) with \(Y\) of size \(s\times a\) and \(Z\) of size \(b\times s\). Conversely every such product has rank at most \(s\). Since \(D_ZD_Y=D_{ZY}\), distributivity identifies the integral span for rank at most \(s\) with the span of products of the two unrestricted operator lattices. For fixed \(\nu,m\), multiply the matrix units through an intermediate monomial of level \(w\). All integers \(0\le w\le s-1\) occur. The optimal exponent is
\[
 \min_{0\le w\le s-1} \big((l(\nu)-w)_+ +(w-l(m))_+\big)
 =\big(l(\nu)-\min(l(m),s-1)\big)_+ .
\]
For a lower bound use \((v-w)_++(w-u)_+\ge(v-u)_+\) and \(w\le s-1\). Equality is attained with \(w=\min(l(m),s-1)\). The resulting product is a single matrix unit, proving (1). A chain of unrestricted matrices through several intermediate spaces gives the same rank condition with \(s\) the smallest dimension, including both endpoints. Every matrix of that rank or smaller factors through the chain by choosing bases and padding its rank factorization with zeros.

For several independent places above the same rational prime \(p\), fix a nontrivial character in each slot and take tensor products of pullbacks. If all tuples of maps of the allowed ranks occur independently, tensoring the isolated units proves that the exponents in (1) **add place by place**. For a subset of the product, the same expression gives a lower bound for integral combinations. Over a DVR over \(\mathbb Z_p\), multiply each exponent by the valuation of \(p\). In one slot, write \(v_i\) for selected output levels, \(u_i\) for selected input levels, sorting the two lists separately in nondecreasing order. The minimum possible valuation of this minor over the full operator lattice (1) is
\[
 \sum_i\big(v_i-\min(u_i,s-1)\big)_+.                                \tag{4}
\]
The determinant expansion first gives the minimum assignment cost. For \(c\le d\) the function \(v\mapsto(v-c)_+-(v-d)_+\) is nondecreasing. Swapping an inverted pair therefore never increases the cost, proving the sorted formula. Place \(p^{h_s(\nu_i,m_i)}\) in each sorted matched pair of distinct basis indices and zero elsewhere. The isolated matrix units put this matrix in (1), and its minor has the valuation in (4). For several slots above the same prime, minimize the summed costs over one permutation \(\sigma\) of the input tuples. Put \(p^{\sum_P h_{s_P}(\nu_{i,P},m_{\sigma(i),P})}\) in each matched position and zero elsewhere. The tensor products of the isolated generators give this matrix, and its minor attains the minimum. The minimum for the linear span of maps allows arbitrary integral linear combinations. A single pullback or prescribed theta sum need not attain it.

### The integral indicator table on the étale side

Choose one target covector \(v\) from each punctured line in \(\mathbb F_p^b\). Allow every nonzero source covector \(u\in\mathbb F_p^a\). Let \(B\) be the integer matrix with rows indexed by all \(X\in\operatorname{Mat}_{b\times a}(\mathbb F_p)\), columns by \((v,u)\), and entries \(1_{vX=u}\). This is the unweighted étale word-indicator table in the two fixed frames. It records the finite coordinates before old factors, trace scalars or jets.

**Corollary.** The nonzero Smith factors of \(B\) over \(\mathbb Z\) are
\[
 \left\{p^{((|\nu|-|m|)/n)_+}:
   0\ne\nu\in\{0,\ldots,n\}^{b},\quad
   0\ne m\in\{0,\ldots,n\}^{a},\quad
             |\nu|\equiv |m|\pmod n\right\}.                          \tag{7}
\]
Here \(0\ne m\) means that the multiindex is not identically zero. The rank is the number of columns, \((p^b-1)(p^a-1)/(p-1)\). For rank at most \(s\) with \(1\le s\le \min(a,b)\), the integer Smith factors are \(p^{h_s(\nu,m)}\) with \(h_s\) from (1), now including \(j=n\) for positive degrees divisible by \(n\).

To see the integral comparison at \(p\), take all functions vanishing at the origin. Their monomial basis omits just the zero multiindex. This includes the trivial scalar character extended by zero at the origin. Equations (2) and (3) treat positive multiples of \(n\) with reduced exponent \(n\), and each coefficient operator still belongs to the span by the integral inverse in the \(X\)-variables. The transportation proof applies when both indices are nonzero, including the trivial character. For \(j=n\) the levels again range from zero to \(d-1\) in dimension \(d\). Distinct character blocks can be isolated independently by (3).

Over \(\mathbb Z_p\) the full ambient lattice of scalar-equivariant maps between the two spaces of functions vanishing at zero has coordinates given by **arbitrary** entries in the rows indexed by the chosen target line representatives and columns indexed by all nonzero source vectors. Equivariance fills the other target rows by simultaneous dilation of their source indices. Thus this coordinatization is an integral bijection. Equivalently this ambient lattice is the direct sum of the Hom modules between equal scalar characters. The rows of \(B\), viewed as vectors in this lattice, are precisely the coordinates of the \(D_X\). Formula (1) and its trivial-character extension give the Smith factors at \(p\). This identifies the lattice index for the actual indicator columns by transposition.

To control all other primes, fix a column \((v,u)\) and denote the row indexed by \(X\) by \(R_X\). For column vectors \(z\in\mathbb F_p^b\) take the integer row combination
\[
 \sum_{vz=1} R_{zu}-\sum_{vz=0}R_{zu}=p^{b-1}e_{(v,u)} .
\]
Indeed at the target line \(v\) the first sum selects precisely \(u\) and the second selects no nonzero source. At any different representative \(v'\) the two forms \(v,v'\) are independent. For any prescribed value of \(v'z\), the two slices \(vz=0,1\) contain the same number of solutions. Thus every other coordinate cancels, including those whose source vector is outside \(\mathbb F_p u\). The possible zero matrix has zero row. All other matrices used have rank one, so every positive rank cap contains this certificate. The quotient of the ambient integral coordinate module by the row span is killed by \(p^{b-1}\), proving that no other prime can occur. This proves (7) with the rank refinement.

For \(p=3,\ a=b=2\), the nontrivial character has two monomials each of total degrees 1 and 3. It contributes four factors 3. The positive monomials of trivial character have multiplicities three at degree 2 and one at degree 4, giving three further factors 3. Thus the \(81\times32\) table has 25 unit factors and seven factors 3. At \(p=3,\ a=1,\ b=3\), the multiplicities of the exponents \(0,1,2\) are \(9,13,4\). Both examples keep the trivial character of the punctured source. For several independent split slots above the same rational prime, the full indicator table for product representatives and all matrices is a Kronecker product. Tensor changes of integral bases therefore add the local Smith exponents.

## 4. Evaluation at prescribed marks

**Proposition 2.** Let \(v_1,\ldots,v_h\) be linearly independent covectors in \(\mathbb F_p^b\). For any fixed \(1\le s\le\min(a,b)\), the \(\mathbb Z_p\)-span of
\[
 H_a(j)\longrightarrow\mathbb Z_p^h,\qquad
 f\longmapsto(f(v_i X))_{i=1}^h,\qquad \operatorname{rank}X=s
\]
is the entire integral Hom module.

Indeed evaluations \(\mathrm{ev}_u\) at one representative of every nonzero source line give a basis of \(H_a(j)^\vee\). In target coordinates with \(v_i\) among the coordinate covectors, fix any row \(i\) and any nonzero source covector \(u\). Choose a rank-exactly-\(s\) matrix with \(v_iX=u\), using \(s-1\) further rows to complete its rank. There is an invertible target transformation taking \(v_i\) to \(cv_i\) under right action and fixing all other specified covectors. Left multiplication of \(X\) by this transformation preserves its rank. Subtract the two evaluated pullbacks. The only nonzero output is in row \(i\), equal to \(([c]^j-1)\mathrm{ev}_u\). Choose a generator \(c\in\mathbb F_p^\times\), so this factor is a unit. This produces every row and basis functional independently.

The argument extends to a tuple of independent residue slots with prescribed positive ranks and nontrivial scalar characters in each. It suffices that one slot has independent terminal covectors and that every prescribed slot covector is nonzero. Fix any tuple of source representatives, choose maps of the required ranks sending the marks of row \(i\) to them, and perform the isolating scaling at the independent slot. Products of the evaluations form a basis of the dual tensor module. Proportional marks instead impose the corresponding Teichmüller unit relation in that slot; for tuple rows related by scalars in every slot, the row relation is the product of these units.

For the ordinary terminal markings, choose isometries carrying the underlying unmarked upper lattices to the same integral positive definite self-dual Hermitian lattice over a CM field \(E\). Write \(v_i\) for the images in this common frame of the actual appended norm-one vectors. The form is conjugate-linear in its first variable. The decorated classes retain their transported marks. For \(h(v,v)=h(w,w)=1\), every complex absolute value of \(h(v,w)\) is at most one. If \(h(v,w)\ne0\), its absolute norm is a positive integer at most one. Equality gives equality in Cauchy–Schwarz and hence a common \(E\)-line. Its unit multiplier is integral, has all conjugates on the unit circle and is a root of unity. Distinct unit lines are therefore orthogonal. At \(P\mid\pi_T\) above the split rational prime \(p=T\), the appended mark from \(v_i\) is the form \(\bar\pi_T h(v_i,-)\bmod P\), with \(\bar\pi_T\) a unit. Evaluating these forms on the chosen \(v_j\)'s gives \(\bar\pi_T\delta_{ij}\), so the forms for distinct lines remain independent in every selected slot. Replacing a vector by a unit multiple rescales its mark by the conjugated unit. In the original append construction the selected halves are coprime and the residue fields have degree one over \(\mathbb F_p\). [Definition of the append and the based marking](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/StdLatUnimodular.lean#L165-L186) · [Split primes and norms](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/AbelianHostFieldConditions.lean#L224-L234) · [Transported append](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/TiedXpU.lean#L27-L56) · [Injectivity on decorated classes](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/GlobalTheory/BlockActions/ClassInjectiveOfDegree.lean#L35-L86)

Thus every individual coordinate, and every minor of size at most both source rank and number of independent readings, can be a unit in the evaluated span. For minors this follows by choosing a coordinate projection in the full Hom module. Rank or integrality of the raw residue maps alone forces no positive determinant order on these prescribed endpoints. This conclusion concerns the span of all maps of the indicated ranks with unrestricted integral weights. The actual theta period has specified coefficients.

## 5. The squared norm of a signed sum

Polarizing Working Paper IV’s centered source norm in literal covector coordinates gives the fixed-terminal Gram pairing (5). Summing it over the complete terminal space will give (6). [Working IV, signed source covectors](../alpoge_rh_exposition/IV-theta-periods-and-integrality.md#signed-source-covectors)

Use counting inner products on nonzero covectors. On the source let \(Q\) subtract the average on each punctured scalar line. For delta functions put \(Qe_0=0\). At a fixed terminal \(v\), the inner product of the two projected rows for maps \(X,Y\) is
\[
 k_v(X,Y)=\mathbf1_{vX=vY\ne0}
 -\frac{1}{p-1}\mathbf1_{vX,vY\ne0,\ [vX]_{\rm line}=[vY]_{\rm line}}.   \tag{5}
\]
For a complete terminal sum the squared-norm pairing of \(D_XQ\) and \(D_YQ\) in the Hilbert–Schmidt metric is
\[
 \sum_{c\in\mathbb F_p^\times}
     \left(\mathbf1_{c=1}-\frac1{p-1}\right)
        p^{\,b-\operatorname{rank}(X-cY)} .                            \tag{6}
\]
Indeed (5) is the same weighted sum of the indicators \(v(X-cY)=0\). The coefficients sum to zero when both images vanish. Summing over \(v\), including zero, now counts a vector space. On independent slots the kernels multiply. For a signed sum with scalar or vector coefficients \(A_X\) in a common Hilbert space, the norm squared of \(\sum_X A_X\otimes Qe_{vX}\) is \(\sum_{X,Y}\langle A_X,A_Y\rangle k_v(X,Y)\), with the product of the kernels for tuples. For differing terminal covectors \(v,v'\) in a cross term, use \(vX,v'Y\) in (5). Applying (6) requires the same coefficient family in a complete terminal sum. The original prescribed terminal is governed by (5), with its actual class weights, transports and endpoint coefficients. [Source marking and local-to-global class sums](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/FiniteSumNonzeroLargeDepth.lean#L287-L304)

## 6. The signed period

In a fixed split residue frame the raw word condition in a theta edge is exactly the indicator used here. Along a path with middle marks summed in compatible frames, fixing a terminal mark and the residue maps fixes all earlier marks by successive pullback. A nonzero starting mark in each slot forces each intermediate pullback on that path to be nonzero. For fixed mark-independent coefficients on these full function lattices, (3) computes their integral entry combinations, (4) measures the optimal raw minor, and (5) uses their complex values before taking the norm. A common denominator \(d\) cleared in the input must be subtracted as \(k\,v_w(d)\) on an order of a minor of size \(k\).

The matrices in the signed period carry the old class factors, the normalized theta sections and jets, the intermediate Weyl modules, inverse stabilizers and the terminal lowering map. A coefficient can depend on the transported mark or its line. Even an integral multiplier varying from line to line can change total monomial degree. For example, on \(H_2(j)\) multiplication by \(1_{\{v_2\ne0\}}=[v_2]^{p-1}\) takes \(t_{(j,0)}\) to \(t_{(j,p-1)}\) with coefficient one. It respects scalar dilation but has a unit entry where (1) for raw maps requires a factor \(p\). This supplies a direct test for a proposed transfer of the residue calculation to a marked Weyl lattice.

An application to a fitted word must therefore express its signed coefficient maps in integral frames with their denominators and any change of degree explicitly controlled. For a tested block of positive rank \(k\), one takes all maximal minors on the actual shifted source generators, including any restriction to a saturated high step, in coordinates of its surviving image. The degree comparison also uses the quotient metric at every embedding of the coefficient field. The coordinatewise minimum for one raw operator space supplies divisibility when that space and the physical maps are related by the required integral comparisons. It supplies neither a nonzero signed fitted minor nor its conjugate metrics. The uniform height estimate on one fitted translate per cutoff in the ordinary Riemann-hypothesis argument remains open. [Paper III, sections 2, 3 and 7](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

The supplement uses direct residue arithmetic and integral interpolation modulo prime powers. Its checks include all \(2\times2\) maps at \(p=3,5\), rectangular maps, a two-slot example with opposite total-degree changes, restrictions of rank, and both fixed and complete terminal sums. At \(p=5\) the largest rectangular coefficient replay uses three specified input monomials. The results in (1)–(7) hold by the proofs for every odd prime and all stated dimensions.
