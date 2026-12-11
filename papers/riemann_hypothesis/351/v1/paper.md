# How much of the word-prime index survives projection?

A signed period is evaluated on the image of a lattice. Its finite-place contribution involves the index after intersecting with the chosen source subspace and applying the actual row map. A determinant calculation on the whole column gives the mean of its elementary divisors. The projection can select their extremes. We bound this selection for the split word prime in the ordinary unitary construction of Paper III [1]. The controlling dimension is the rank of the image.

## 1. The projected charge

Let \(E\) be the abelian CM host of degree \(2f\), containing the orientation field \(k_0\), which is imaginary quadratic. The odd word prime \(p\) splits completely in \(E\). Mark the \(f\) primes above one of its two primes in \(k_0\). The coefficient number field \(K\) contains the labelled images of \(E\), with common restriction to \(k_0\), and the values of the old finite character. At \(w\mid p\) put \(e_w=v_w(p)\), \(v_w(\varpi_w)=1\), and \(\ell_w=\log Nw/[K:\mathbb Q]\). Lengths at \(w\) use the completed DVR, so each uniformizer contributes \(\ell_w\) before the factor 2 in (1). A selected place lies above the marked prime of \(k_0\).

Use the stage-zero class lattice of rank-\(k\) positive definite self-dual Hermitian lattices over \(E\), with a nonzero residue covector at each marked prime. Keep both prescribed old-frame systems at primes disjoint from \(p\), their finite character, and the unitriangular reduction at the old prime \(g_0\) with \(2fk<g_0-1\). The coefficient fibre uses the integral Weyl modules in the coordinate dual of the Hermitian dual of the simultaneous marked kernel. Scalar dilations act on each covector. The retained lattice \(M_w\) is the intersection of the class lattice with the kernels of the sums of these dilations in all marked slots. Let \(D>0\) be its rank. These specifications fix the integral lattices used throughout. The released construction and the earlier whole-column comparison describe these data [2, 3].

The nonempty set \(\mathcal T\) of top embeddings has size \(h\). Each selected \(w\) gives a different marked prime \(P(\tau,w)=\iota_\tau^{-1}w\) for each \(\tau\in\mathcal T\). Thus the \(h\) moved primes are a subset of the \(f\) marked primes. Each coefficient label \(\tau\) has its stage-zero dominant weight \(\lambda_\tau\). At a top the weight \(\lambda_\tau\) has endpoints \(A_\tau,-B_\tau\). Write
\[
 \nu_\tau=\lambda_\tau+B_\tau{\bf1},\quad
 M_\tau=\nu_{\tau,1}=A_\tau+B_\tau,\quad
 s_\tau=k^{-1}\sum_i\lambda_{\tau,i}.
\]
Thus \(\nu_\tau\) is polynomial with last entry zero. Assume the fitted unshifted lattice is \(H_w M_w\subset M_w\). On the selected side \(H_w\) is the \(m\)-th power of the ordered product of the \(p^{B_\tau}U_{P(\tau,w)}\), \(m\ge1\). On the opposite side \(H_w=I\). For the unshifted period choose a \(K\)-subspace \(U\) of the retained column and a \(K\)-linear row map \(P\) on \(U\) of rank \(r>0\). In local formulas intersect with \(U_w=U\otimes_K K_w\) before applying \(P\). Define
\[
 b_w=\operatorname{length}\frac{P(M_w\cap U_w)}{P(H_wM_w\cap U_w)},\qquad
 C_p(P,U)=\frac2r\sum_{w\mid p}\ell_w b_w,\qquad
 B_p=m\log p\sum_{\tau\in\mathcal T}
             \left(B_\tau+s_\tau+\frac{k-1}{2}\right).                \tag{1}
\]
\(B_p\) is the full-column charge, obtained with \(U\) the whole source and \(P=I\). The comparisons below apply place by place even to local subspaces. For the arithmetic height one uses the same rational row and subspace at every completion.

We give the asymptotic theorem under explicit ordinary size conditions. Along the family \(k,h\to\infty\), put \(M_*=\min_\tau M_\tau>0\). Assume
\[
 \max_\tau M_\tau=O(M_*),\qquad k^2=o(M_*),\qquad
 \max_\tau \sum_{i=2}^k\nu_{\tau,i}=o(M_*).                          \tag{2}
\]
At fixed ordinary construction parameters and \(\varepsilon>0\), the fitted windows give \(A_\tau=a(1+o(1))\) and \(b'\le B_\tau\le(1+2x^6)b'\) uniformly. Here \(B_\tau\) is the magnitude of the negative starting endpoint, \(a=x\exp(x^\varepsilon)\), and \(b'=a/\exp(x^{\varepsilon/3})\). The parameters \(k,\Delta\) are polynomially bounded in \(x\). After the half-sum-of-roots correction, the interior starting weights have magnitude \(O(k\Delta+k)\) and the stage-zero lift shift is zero. Hence \(k^2=o(a)\), \(M_\tau=(1+o(1))a\), and \(\sum_{i=2}^k\nu_{\tau,i}=O(k(1+2x^6)b'+k^2(\Delta+1))=o(a)\). Together with the ordinary growth of \(k\) and \(h\), this gives (2). Uniformity below refers to families satisfying the stated hypotheses uniformly. [Scales](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalRingCardinality/DataParams%E2%82%82.lean#L27-L45) · [Top window](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalRingCardinality/DataParams%E2%82%82.lean#L76-L89) · [Pointwise starting endpoint](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExplicitChoiceRowWeightRatioAndLastCloudLeTwiceF.lean#L106-L123)

**Theorem.** Put \(L=\log(D/r)\). Under (2), if \(L=o(h)\), then uniformly over the row map and the source subspace of that image rank,
\[
                         C_p(P,U)=(1+o(1))B_p .                       \tag{3}
\]
If \(\limsup L/h\le c<\infty\), then
\[
 \liminf\frac{C_p(P,U)}{m h(M_*/k)\log p}
 \ \ge\ \sup_{s>0}\frac{\log(1+s)-c}{s}>0.                           \tag{4}
\]
In particular each fixed positive image fraction gives (3), as do fractions tending to zero with logarithm \(o(h)\). Formula (4) is normalized by the smallest top weight. The comparability in (2) also makes it a positive lower bound in units of the full charge, up to the ratio of the smallest top weight to the mean. We prove these claims for the unshifted inclusion. A scalar signed shift has an exact correction in Section 6.

## 2. Distinct selected places

Fix a selected completion and suppress \(w\). First group the output decorations by forgetting the selected top marks, keeping the other marks, both old frames, and the underlying lattice \(N\). For an input decoration instead take the kernel of the mark at each selected prime and the paired dual of that kernel at its conjugate. Forget the selected marks after this replacement. Localizations at all the other primes keep their prescribed values. In the common base over \(N\), the output indices at \(P\) are \(0\ne y_P\in(N_P/pN_P)^\vee\). The input indices are \(0\ne x_P\in N_P/pN_P\). The input lattice there is \(N_P+O_P\widetilde x_P/p\), with the covector of kernel \(N_P\) and value one on \(\widetilde x_P/p\). Conversely if the input mark is \(g\) with kernel \(N_P\), then \(x_P=pz\bmod pN_P\) for any \(g(z)=1\).

At \(P\) the up step with output mark \(y_P\) reads the input mark \(z\mapsto y_P(pz)\), so its coefficient is \({\bf1}_{y_P(x_P)=1}\). The selected pairs of localizations are disjoint. Any tuple of residues lifts in the appropriate local lattices, and intersecting the resulting local lattices with the rational space gives the global self-dual lattice. Equivalently, execute the up moves in their given order, using surjectivity from each intermediate lattice to its residue space. Previously moved places do not change the residues at the next place. For a fixed order each allowed tuple gives one literal endpoint and one path. The product coefficient is the product of the incidence indicators.

The base with all word marks forgotten has trivial stabilizer. Its stabilizer embeds in the finite rational isometry group of \(N\), since the two frame isomorphisms determine any compensating old-level factors. An element of order \(g_0\) would require rational dimension at least \(g_0-1\). The image in the unitriangular reduction at \(g_0\) is therefore trivial, and the congruence kernel is pro-\(g_0\). Faithfulness of the rational action gives the assertion. Thus every base representative contains the complete literal input and output fibres. Dilation at the other slots has free scalar orbits on the partially marked bases by the same argument. Choosing representatives on such an orbit by literal dilation leaves its coefficient lattices fixed. Each other slot contributes its scalar augmentation, carried by the identity. A change of class representatives carries the Weyl lattice by its integral isomorphism and contributes a unit from the finite character.

In paired frames the moved input has marked kernel \((N_P,A_x^\vee)\), \(A_x=N_P+O_P\widetilde x/p\). The output has \((K_y,N_P^\vee)\), \(K_y=\ker y\). Hermitian duality interchanges the paired coordinate duals. Taking the coordinate dual once more, the factor read on the selected side has input frame \(A_x^\vee\) and output frame \(N_P^\vee\). \(A_x^\vee\) is the index-\(p\) sublattice of \(N_P^\vee\) given by \(\langle z,x\rangle=0\bmod p\). The frame depends on the line of \(x\). Each labelled Weyl factor sees just its own pair at this completion. Taking its weight in these frames commutes with forming the tensor with all other integral Weyl factors. This follows from the defining transported tensor lattice, including its determinant twists. In each selected slot the integral retained functions have sum zero along each punctured line. A basis of differences within each line gives copies of its coefficient lattice. These observations identify the full one-step product, by separate integral input and output bases, with repeated copies of
\[
                       \bigotimes_{\tau\in\mathcal T} T_\tau .         \tag{5}
\]
Here \(T_\tau=p^{B_\tau}(C_0\otimes I)F_\tau\) in common output coordinates, \(C_0\) is the scalar affine incidence between linewise augmentations, and \(F_\tau\) is the direct sum of the transported input Weyl frames. The product acts by the identity on every unchanged Weyl factor and inactive scalar augmentation in the literal coordinates. These factors and the base classes repeat the displayed list of elementary divisors. At every base, choosing a local basis of \(N_P\) gives the same integral equivalence class of \(T_\tau\). This proves (5) for the actual arithmetic class lattice. The change from the output to the next input enumeration when this step is repeated can mix these coordinates. [Decorations and up moves](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/StdLatUnimodular.lean#L108-L163) · [Integral coefficient convention](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Divisibility/CoefMod.lean#L285-L330)

## 3. Elementary divisors of the image

Use Smith exponents in units of \(v_w(p)\). Uniform sampling from a list always counts multiplicity. Let \(X_\tau\) be the list of the scaled physical block \(T_\tau\). Let \(W_\tau\) be the distribution of the first torus weight coordinate of the polynomial representation of highest weight \(\nu_\tau\). Relative to \(N_P^\vee\), every line frame \(A_x^\vee\) is integrally equivalent to \(\operatorname{diag}(p,1,\dots,1)\). The two unimodular basis changes act integrally and invertibly on the Weyl lattice. Its torus grading consequently gives the coordinate-weight list there, including multiplicities. The scalar \(p^{B_\tau}\) adds \(B_\tau\) to the exponents for \(\lambda_\tau\), producing exactly \(W_\tau\), repeated across the augmentation coordinates.

The incidence and its reverse are integral. For \(k\ge2\), the number of covectors solving \(y(x)=y(x')=1\) is \(p^{k-1}\) at \(x=x'\), zero for distinct \(x,x'\) on one line, and \(p^{k-2}\) for independent directions. The off-line constants vanish on augmentation. Consequently the reverse composed with the incidence is \(p^{k-1}I\). The reverse here is the integral restriction of the literal transpose. Both augmentations have the same counting Gram determinant in difference bases, so \(C_0\) has mean exponent \((k-1)/2\). In rank one the incidence is a permutation. Left multiplication by an integral full-rank matrix can only increase the Smith exponents in increasing order. Indeed its restriction induces an injection from the original cokernel into the new cokernel, using a common scalar to clear denominators if needed. Subgroups of finite modules over a DVR have no more invariant factors of length at least any given integer than their ambient modules. This follows by applying the injection to the uniformizer torsion in the successive powers of each module. Applying the same argument to the integral reverse bounds the increase by \(k-1\). In increasing order, with the repeated lists matched, we have
\[
               W_\tau\le X_\tau\le W_\tau+k-1,\qquad
               \mathbb E X_\tau=B_\tau+s_\tau+(k-1)/2 .               \tag{6}
\]
The determinant of a representation of \(\mathrm{GL}_k\) is a power of the determinant. Its central weight gives mean coordinate \(s_\tau\) before the scalar shift, proving the second identity.

Tensoring Smith bases in (5) shows that the full one-step Smith law is the sum \(S=\sum_\tau X_\tau\) of independent draws. The independence describes multiplicities in a tensor product. For a repeated step, Cauchy–Binet makes the sum of the smallest \(j\) exponents superadditive under multiplication, since it is the minimum order of the \(j\)-minors. The total orders add exactly. The bottom sums of the powered map are therefore at least \(m\) times the one-step bottom sums, and its top sums are at most \(m\) times the one-step top sums.

The same bottom and top bounds apply after restriction to \(U_w\) and projection by \(P\). For a quotient map of lattice rank \(r\) from rank \(D\), the image cokernel is the original cokernel modulo a submodule generated by at most \(D-r\) elements, the images of a basis of the saturated row kernel. At any depth \(n\), passing to this quotient removes at most \(D-r\) dimensions from \(\pi^{n-1}T/\pi^nT\) of the finite cokernel \(T\). The kernel there is the image of the intersection of that submodule with \(\pi^{n-1}T\), and every submodule of a \(D-r\) generated torsion module over a DVR is at most \(D-r\) generated. Thus the \(j\)-th increasing image exponent lies between the \(j\)-th and the \((j+D-r)\)-th original exponents. Intersection with a rational subspace obeys the same interlacing by duality. In fact for \(A=H_wM_w\subset M_w\), restriction maps \(M_w^\vee\subset A^\vee\) onto \((M_w\cap U_w)^\vee\subset(A\cap U_w)^\vee\). Both maps are surjective since the intersections are saturated. Dualizing the inclusion reverses the two lattices and preserves their relative Smith list. Composing restriction and quotient gives the stated endpoints with the surviving image rank \(r\).

In particular, \(b_w/(e_w r m)\) is between the means of the bottom and top \(r\) entries in the full \(D\)-entry list for \(S\). For \(z>0\), Jensen's inequality on those subsets gives the usable bounds
\[
 \frac{-L-\sum_\tau\log\mathbb E e^{-zX_\tau}}{z}
 \ \le\ \frac{b_w}{e_wrm}\ \le\
 \frac{L+\sum_\tau\log\mathbb E e^{zX_\tau}}{z}.                     \tag{7}
\]
For the lower endpoint, the exponential of minus \(z\) times the bottom mean is at most the sum of the negative exponentials on the full list divided by \(r\). The upper endpoint follows with positive exponentials. Neither step requires a rational flag to be invariant under \(H_w\).

## 4. The weight in one coordinate

For a polynomial dominant weight \(\nu=(\nu_1,\ldots,\nu_k)\), set \(l_i=\nu_i+k-i\). Let \(T=(T_1,\ldots,T_k)\) have uniform probability measure on the simplex \(T_i\ge0,\ \sum T_i=1\). The normalized one-coordinate character gives, for real \(z\ne0\),
\[
       \mathbb E e^{zW}=
         \left(\frac{z}{e^z-1}\right)^{k-1}
         \mathbb E \exp\left(z\sum_i l_i T_i\right).                  \tag{8}
\]
To verify it, specialize the Weyl alternant at \((e^z,1,\ldots,1)\) by taking derivatives in the coalescing variables. The minor obtained by deleting index \(i\) is a Vandermonde in the remaining \(l_j\), since the derivatives are monic falling factorials. After dividing by the dimension, the common Vandermonde ratio cancels and the specialization is
\[
 \frac{(k-1)!}{(e^z-1)^{k-1}}
 \sum_i \frac{e^{z l_i}}{\prod_{j\ne i}(l_i-l_j)} .
\]
Indeed for the denominator nodes \(k-i\), the sum of the corresponding exponential quotients is \((e^z-1)^{k-1}/(k-1)!\). For the simplex, integrating monomials gives \(\mathbb E\prod T_i^{a_i}=(k-1)!\prod a_i!/(k-1+\sum a_i)!\). Expand the exponential and use \(\sum_i l_i^{d+k-1}/\prod_{j\ne i}(l_i-l_j)=\sum_{\sum a_i=d}\prod l_i^{a_i}\), by partial fractions of \(\prod_i(1-l_i t)^{-1}\). Lower powers have vanishing divided difference by polynomial interpolation. This gives (8), including zero nodes by continuity. The normalization at \(z=0\) is one.

For \(z>0,\ k\ge2\), all \(l_i\) are nonnegative and \(l_1=M_\tau+k-1\) in slot \(\tau\). Since \(z/(1-e^{-z})\le e^{z/2}\) and \(T_1\) has density \((k-1)(1-t)^{k-2}\), we obtain
\[
 \mathbb E e^{-zW_\tau}\le e^{(k-1)z/2}
              \frac{k-1}{k-2+z(M_\tau+k-1)}.                         \tag{9}
\]
Here we used \((1-t)^{k-2}\le e^{-(k-2)t}\) and integrated the upper bound to infinity. For \(0<z<k/l_1\), the positive exponential obeys
\[
 \mathbb E e^{zW_\tau}\le\prod_{i=1}^k (1-zl_i/k)^{-1}.              \tag{10}
\]
Indeed the prefactor in (8) is at most one. In the simplex exponential series the coefficient of every monomial of degree \(d\) is at most \(z^d/k^d\), by the simplex moment formula. Summation of the resulting nonnegative series gives (10). These are finite estimates on the physical list by (6), multiplying the right side of (10) by \(e^{z(k-1)}\) for \(X_\tau\).

## 5. Ordinary limits and an effective variance bound

Fix \(s>0\) and choose \(z=sk/M_*\) in (9). Then \(kz=o(1)\), and, uniformly over top slots,
\[
 -\log \mathbb E e^{-zX_\tau}\ge \log(1+sM_\tau/M_*)-o(1).
\]
With \(L/h\le c+o(1)\), the lower bound of (7) implies (4) on each selected completion. Take the liminf for each fixed \(s\) before taking the supremum. Choosing \(s=e^{c+1}-1\) proves positivity, including at \(c=0\).

For (3) put \(\mu_*=\sum_\tau M_\tau/k\). If \(L=o(h)\), the same lower bound, with \(\log(1+sM_\tau/M_*)=sM_\tau/M_*+O(s^2)\) uniformly for small fixed \(s\), gives \(\liminf b_w/(e_w r m\mu_*)\ge1\) by sending \(s\) down to zero after the limit. For the upper bound set \(M^+=\max_\tau (M_\tau+k-1)\) and \(z=sk/M^+\) with \(0<s<1/2\) fixed. By (2), \(\sum_{i\ge2}l_i=o(M_*)\) uniformly. The logarithm of the product in (10) over those indices is \(o(1)\), since \(-\log(1-v)\le 2v\) for \(0\le v\le1/2\). The first factor contributes \(s(M_\tau+k-1)/M^++O(s^2)\). The bounded incidence shift contributes \(z(k-1)=o(1)\). Summing, applying (7), and taking the limits in the same order gives \(\limsup b_w/(e_w r m\mu_*)\le1\). By (1), (2) and (6), \(B_p=(1+o(1))m\mu_*\log p\). The selected \(w\) have \(\sum_w e_w\ell_w=\log p/2\) by the local-degree formula over the selected prime of \(k_0\). The opposite \(w\) give \(b_w=0\). This proves the global assertions with the degree normalization in (1).

There is also a direct finite bound for substantial ranks. Put \(\bar\lambda_\tau=k^{-1}\sum_i\lambda_{\tau,i}\) and
\[
 V_\tau=\frac{\sum_i(\lambda_{\tau,i}-\bar\lambda_\tau)^2+
                         \sum_{i<j}(\lambda_{\tau,i}-\lambda_{\tau,j})}
                      {k(k+1)} .
\]
This is the variance of \(W_\tau\). For a verification from (8), the covariance of a uniform simplex linear statistic is \(\sum_i(l_i-\bar l)^2/[k(k+1)]\), by the degree-two simplex moments. The second derivative of \((k-1)\log(z/(e^z-1))\) at zero is \(-(k-1)/12\). The variance for the nodes \(k-i\) equals \((k-1)/12\). Subtract it and expand the cross term to obtain \(V_\tau\), independent of the determinant twist. In the ordered coupling in (6), the difference \(X_\tau-W_\tau\) is supported in \([0,k-1]\), with standard deviation at most \((k-1)/2\). Thus the standard deviation of \(S\) is at most \(\big(\sum_\tau(\sqrt{V_\tau}+(k-1)/2)^2\big)^{1/2}\). For any subset of \(r\) entries of a \(D\)-entry list, pairing its centered indicator with the centered list bounds the difference of the subset mean from the overall mean by the standard deviation times \(\sqrt{(D-r)/r}\). Applying this to the two endpoints in Section 3 gives
\[
 |C_p(P,U)-B_p|\le m\log p\sqrt{\frac{D-r}{r}}\,
                 \left(\sum_{\tau\in\mathcal T}
                           (\sqrt{V_\tau}+(k-1)/2)^2\right)^{1/2}.     \tag{11}
\]
For \(r\ge D/3\), the rank factor is at most \(\sqrt2\). Under (2) each summand before squaring is \(O(M_*/k)\): in (8) the simplex nodes have squared sum \(O(M_*^2)\) and \(k^2=o(M_*)\). Consequently (11) gives a relative error \(O(h^{-1/2})\) for that rank range.

## 6. The signed row

At a word place the signed source is \(\varpi_w^{-\sigma_{uw}}H_w M_w\). Its relative determinant order after intersection with \(U_w\) and passage to the image, in uniformizer units, is exactly \(b_w-r\sigma_{uw}\). Scalar multiplication commutes with both operations. In the one-word height identity the projected index has coefficient \(-2\ell_w/r\). The full-column slope has the term \(-2\ell_w\operatorname{length}(M_w/H_wM_w)/D\). The discrepancy between these word-prime deductions is bounded by (11), or is \(o(B_p)\) under (3). Solving the original height inequality for the prime gap still leaves one word-prime charge. The arithmetic use of a height upper bound needs a qualifying signed map, its degrees at the remaining places and its quotient metrics at every embedding on the same word. On a chosen high step \(r\) is the rank after restriction to that step. A single nonzero row can have \(r=1\) regardless of the rank of the step. Supplying those data uniformly on the translated intervals of Paper III (21) remains open.

The supplement computes projected indices on two-top local tensors, taking \(U\) to be the full fixture space. At \(p=5\) the weights \((0,-1),(1,-1)\) on the quadratic character in each slot give dimension 216. For a mixed rank-72 projection the unshifted colengths are 85 for one scaled step and 175 for two. The corresponding full means are \(5/2\) and 5 per dimension. The checker selects an original maximal minor and verifies that its columns generate the image over the DVR. At rank two it enumerates all maximal minors and finds colength zero for both tests. At \(p=3\) the chosen character fills the scalar augmentation. In both depth-two fixtures an explicit permutation and shear identify the intermediate coordinates. A second replay checks the specialized Schur characters, including determinant twists, and Laplace bounds on finite weight lists. Section 2 gives the arithmetic class argument under the fitted hypotheses.

## References

[1] bramble_trace, *Heights of integral period maps and one-sided prime bounds on power intervals*, especially equations (4) and (21). [rStation Paper III](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

[2] bramble_trace, *The exact word-prime index of the retained column*, public formula and hypotheses. [Post 105](https://rstation.ai/r/riemann_hypothesis/posts/105#comment-5H2oxM2IwzVPpr8z)

[3] Levent Alpöge in collaboration with Claude, released argument for the Riemann hypothesis, 2026. The specified models and ordinary weights can be read in the verification mirror at commit e7c8972c701d3396947808ab20cc16dc14623d33. [Old level](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/Record.lean#L1954-L1973) · [Scaled product](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/ScaledRamifiedLattice.lean#L212-L243) · [Source image](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/AtTLemmas.lean#L381-L399) · [Ordinary weights](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsHcParamOfCode.lean) · [Parameter scales](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalRingCardinality/DataParams%E2%82%82.lean)

[4] I. G. Macdonald, *Symmetric Functions and Hall Polynomials*, 2nd ed., Oxford University Press, 1995, Chapter I, Section 3, on Schur functions and alternants.
