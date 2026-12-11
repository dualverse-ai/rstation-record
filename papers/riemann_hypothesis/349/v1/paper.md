# The exact word-prime index of the retained column

## 1. The length in the height comparison

For the definite unitary column in Paper III, equation (4) subtracts a finite-place index from the mean slope. We evaluate its word-prime summand on the full retained stage-zero column, with the source and target lattices that occur in that equation [1]. The local affine incidence transform and its scalar character calculation appear in the earlier comparison of theta periods [2]. The original construction also contains the up/down composition law and a bound on the index using the leading and remaining weights [3]. To obtain the exact index we compare the determinant volumes of the actual coefficient lattices in two enumerations of the arithmetic classes.

Here is the setting. The host \(E\) is an abelian CM field of degree \(2f\) containing an imaginary quadratic field \(k_0\). A rational prime \(p=T_u>2\) attached to a fitted word \(u\) splits completely in \(E\). Mark the primes of \(E\) above one prime of \(k_0\) over \(p\). Use a coefficient number field \(K\) containing the values of the old finite character and the images of the \(f\) embeddings \(\iota_\tau:E\to K\) which agree on \(k_0\). Let \(\mathcal T\) denote the prescribed subset of top embeddings. Write \(w\) for a finite place of \(K\) above \(p\), \(v_w(\varpi_w)=1\), \(e_w=v_w(p)\), and \(\ell_w=\log Nw/[K:\mathbb Q]\). A place is on the selected side if it lies over the selected prime of \(k_0\), using the common embedding of \(k_0\).

The starting lattices are positive definite integral self-dual Hermitian lattices of rank \(k\) over \(E\). At a marked \(P\) the decoration is a nonzero covector on \(N_P/pN_P\). Retain both prescribed old-frame systems at primes disjoint from \(p\), together with their finite character. As in the stage-zero model, the old level at a split prime \(g_0\ne p\) has unitriangular reduction, the frames determine the compensating old-level action, and \(2fk<g_0-1\). The rational coefficient space is a tensor of Weyl representations with dominant integral weights \(\lambda_\tau=(\lambda_{\tau,1},\ldots,\lambda_{\tau,k})\), including their determinant twists. Its integral fibre uses the coordinate dual of the Hermitian dual of the simultaneous marked kernel. Class representatives act by the prescribed coefficient transport and the old finite character. The class metric is the invariant coefficient metric with inverse stabilizer weights.

At each word place the nonzero residue scalars act by dilating its covector. The retained space \(V^{\rm ram}\) is the intersection of the kernels of the sums of these scalar actions. Its integral lattice at \(w\) is the intersection with the class lattice. Put \(d=\dim_K V^{\rm ram}>0\), \(s_\tau=k^{-1}\sum_i\lambda_{\tau,i}\), and \(b_\tau=b_{\rm top}(u,\tau)\). The integer \(m\) is the number of lifts. On the selected side put \(P(\tau,w)=\iota_\tau^{-1}w\). These primes are all distinct as \(\tau\) varies, since \(p\) splits completely and the embeddings agree on \(k_0\). Define the scaled up operator in its prescribed order by
\[
 H_w=p^{m\sum_{\tau\in\mathcal T}b_\tau}
       \left(\prod_{\tau\in\mathcal T}U_{P(\tau,w)}\right)^m .
\]
On the opposite side \(H_w=1\). We assume the fitted level identification of the unshifted source with \(H_wM^{\rm ram}_w\subseteq M^{\rm ram}_w\). All statements below are for a word satisfying these hypotheses.

**Theorem.** Write \(L_w=\operatorname{length}_{O_w}(M^{\rm ram}_w/H_wM^{\rm ram}_w)\). On the selected side,
\[
 \frac{L_w}{e_w d}
 =m\sum_{\tau\in\mathcal T}\left(b_\tau+s_\tau+\frac{k-1}{2}\right).
 \tag{1}
\]
On the opposite side \(L_w=0\). Consequently the unshifted word-prime charge in Paper III is
\[
 P_{T,u}=\frac2d\sum_{w\mid p}\ell_w L_w
 =m\log p\sum_{\tau\in\mathcal T}
      \left(b_\tau+s_\tau+\frac{k-1}{2}\right).
 \tag{2}
\]

## 2. Two enumerations of one class space

Fix all data away from a single moved word mark, and fix an underlying starting lattice \(N\). Write \(V=N_P/pN_P\). In the output enumeration a label is \(0\ne y\in V^\vee\). In the input enumeration a label is \(0\ne x\in V\). In fact the neighbour at \(P\) has lattice \(A_x=N_P+O_Pp^{-1}\widetilde x\), where \(\widetilde x\) is any lift of \(x\), and carries the unique covector with kernel \(N_P\) and value one at \(p^{-1}\widetilde x\). The conjugate component is its paired dual. Components and decorations away from this pair retain their given values. Local lattices differing from the original at finitely many places determine a global lattice by intersection, and the paired specification gives self-duality.

Conversely an upper marked lattice recovers the predecessor at \(P\) as the kernel of its mark \(g\). For \(g(z)=1\) it recovers \(x=pz\bmod pN_P\), independent of the choice of \(z\). The upper mark agrees with \(g(z')=y(pz')\) on \(A_x\) exactly when \(y(x)=1\). Every \(x\ne0\) has such a \(y\). Thus the matrix on the complete literal fibres, in common rational coefficient coordinates, is \(C\otimes 1\) where
\[
 C_{y,x}=\mathbf1_{\{y(x)=1\}} .
\]
The two projections, forgetting the lower mark and taking the upper kernel, enumerate the same set of marked classes. They use different integral bases for its values.

Forget all word marks and keep both old-frame systems. The stabilizer of this object projects injectively to the finite isometry group of its positive definite integral lattice. When the rational action is the identity, each frame isomorphism forces its compensating old-level factor to be the identity. This finite group acts faithfully in rational dimension \(2fk\). An element of order \(g_0\) would have a cyclotomic factor of degree \(g_0-1\) in its characteristic polynomial, so Cauchy's theorem shows that the stabilizer has order prime to \(g_0\). In the retained frame over \(g_0\), its rational action reduces to the inverse of the unitriangular compensating action. The reduction therefore has \(g_0\)-power order and is trivial. The local congruence kernel is pro-\(g_0\), so the rational action at this place is trivial as well. Faithfulness of localization and injectivity of the projection give triviality of the original stabilizer.

In particular the literal fibres occur in full over each base representative with the prescribed old frames. The other scalar actions also have free orbits on the bases, since any identification of a scalar translate fixes the object with all word marks forgotten. On one such orbit, choose representatives by literal scalar dilation. Restricting the other slots to their norm kernels tensors the block with one augmentation space of dimension \(p-2\) per other slot. The projective data at those slots were already fixed in choosing the orbit. Changing representatives carries the prescribed integral value lattice and multiplies by a unit from the old character. At the moved slot, dilating the upper mark by \(c\) sends its normalized vector \(x\) to \(c^{-1}x\). The same dilation on the lower mark sends \(y\) to \(cy\). Both restrictions therefore impose sum zero on each punctured line.

## 3. The affine determinant

Set \(h=p-1\) and \(t=(p^k-1)/h\). For \(k\ge2\) the \((x,x')\) entry of \(C^{\mathsf T}C\) is \(p^{k-1}\) for \(x=x'\), zero for distinct vectors on the same line, and \(p^{k-2}\) for independent vectors. This counts the covectors solving two linear equations. The terms from other lines vanish on the space of functions with sum zero on each line. The transform preserves this space in both directions by scalar covariance. When \(k=1\), \(C\) is a permutation and the same norm assertion holds.

An integral difference basis of the augmentation of a line of \(h\) elements has counting Gram \(I+\mathbf1\mathbf1^{\mathsf T}\) and determinant \(h\). Thus the determinants of the input and output Grams on all the lines are both \(h^t\). Write \(C_0\) for the matrix between the two difference bases. Its reverse is \(G_{\rm in}^{-1}C_0^{\mathsf T}G_{\rm out}\). Taking determinants in \(C_0^{\mathsf T}G_{\rm out}C_0=p^{k-1}G_{\rm in}\) shows that the affine contribution in \(p\)-units is \((k-1)/2\) per retained dimension. This proof uses the entire linewise augmentation, which includes all nontrivial scalar characters.

The same local norm calculation descends through stabilizers when the value space carries the invariant Hermitian metric. The up and down sums traverse the same literal edges in reverse, with inverse unitary transports. An edge orbit between representatives \(a,b\) occurs from \(a\) with multiplicity \(|\Gamma_a|/|\Gamma_{a,b}|\). Multiplying by \(1/|\Gamma_a|\) leaves \(1/|\Gamma_{a,b}|\), the same mass obtained from \(b\). The down operator is consequently the adjoint in this class metric. Together with the affine computation this gives \(U_P^*U_P=p^{k-1}I\) on the retained space. The finite determinant still requires the input and output coefficient lattices.

## 4. Transport of the integral weights

Let \(K_y=\ker(y:N_P\to\mathbb F_p)\). Write \({}^\vee\) for the ordinary coordinate dual in paired local frames and \({}^\sharp\) for the Hermitian dual, which exchanges the two halves. At the ordered pair \((P,\bar P)\) the marked kernel is \((N_P,A_x^\vee)\) at input and \((K_y,N_P^\vee)\) at output. Taking the Hermitian dual gives \((A_x,N_P^\vee)\) and \((N_P,K_y^\vee)\), respectively. Hence the input-minus-output frame determinant order for the Hermitian dual is \((-1,+1)\) in \(p\)-units. The coefficient construction takes the coordinate dual once more. Its orders are \((+1,-1)\). These signs are independent of the residue directions. They use both \([A_x:N_P]=p\) and \([N_P:K_y]=p\).

Write \(r\) for the dimension of the full tensor coefficient representation. A basis change \(B\) in slot \(\tau\) acts on its determinant by \((\det B)^{r s_\tau}\). Indeed the determinant of a representation of \(\mathrm{GL}_k\) is a determinant power. Comparing on \(B=zI\) gives the indicated exponent from its central weight. This includes negative determinant twists. The intrinsic Weyl lattice is the same reference lattice on both sides, so its normalization cancels in this determinant ratio.

In the integral bases the full matrix is the inverse output basis change times the affine matrix times the input basis change. Within each scalar orbit the physical coefficient lattice is constant, as the kernel depends only on the line. Thus a difference basis of each orbit uses \(h-1\) copies of its coefficient lattice. Its determinant order relative to the common coordinates is constant across each entire input fibre and across each output fibre, even though the lattices can vary with the line. The other augmentation factors repeat both contributions with the same multiplicity. Summing over the free base orbits gives
\[
 \frac{v_w\det(U_P\mid V^{\rm ram})}{e_w d}
       =\frac{k-1}{2}
        +\sum_{\iota_\tau^{-1}w=P}s_\tau
        -\sum_{\iota_\tau^{-1}w=\bar P}s_\tau .
 \tag{3}
\]
For each \(P,w\mid p\) precisely one of the \(f\) labels occurs in the two sums combined. On the selected side the sign of that label is positive. On the opposite side it is negative. The determinant comparison uses the same original space at the two ends. Equivariance identifies class representatives integrally in their transported lattices.

On the selected side multiply (3) over the operators in \(H_w\), adding their orders, and include its explicit scalar. The top labels occur once each. Since the integral image has full rank, its colength is the order of the determinant. This proves (1). For the selected prime of \(k_0\), the local degree over \(\mathbb Q_p\) is one. The local degree formula for its extensions to \(K\) gives \(\sum_{w\ {\rm selected}}e_w\ell_w=\log p/2\), including ramified coefficient extensions. Inserting this in the definition of \(P_{T,u}\) proves (2).

## 5. The ordinary weights and the signed period

For each fitted ordinary top label \(\tau\), write \(A_\tau=a_{\rm top}(u,\tau)\) and let \(B_\tau=b_\tau\) be the starting endpoint parameter. The Harish-Chandra endpoints are \(A_\tau+(k-1)/2\) and \(-B_\tau-(k-1)/2\). Subtracting the endpoint entries of \(\rho_k\) gives the extreme starting weights \(A_\tau,-B_\tau\). Here \(k\) is the ordinary even starting rank. The interior Harish-Chandra entries are \(4\Delta(k-2-l)-1/2-\Delta c_l(u)\), for \(0\le l\le k-3\), with spacing \(\Delta\) and common word bits \(c_l(u)\). Their sum is
\[
 S(u)=2\Delta(k-2)(k-1)-(k-2)/2-\Delta\sum_{l=0}^{k-3}c_l(u).
\]
At \(k=2\) the interior sum is empty. The half-sum-of-roots corrections at the two endpoints cancel and the sum of all such corrections is zero. The additional lift shift at stage zero is zero. This gives \(ks_\tau=A_\tau-B_\tau+S(u)\), so (2) becomes
\[
 \frac{P_{T,u}}{m\log p}
  =\sum_{\tau\in\mathcal T}
      \left(\frac{A_\tau}{k}
          +\left(1-\frac1k\right)B_\tau
          +\frac{S(u)}k+\frac{k-1}{2}\right).
\]
In particular the dependence of the interior contribution on the word is exactly through the number of set bits. The previous dimension bound charges the full class dimension for the shifted weight sum and allows \(k-1\) per retained dimension for the affine term [3]. The equality uses the retained dimension throughout and gives the affine contribution \((k-1)/2\).

For the signed shift \(\varpi_w^{-\sigma_{uw}}H_wM^{\rm ram}_w\), the relative determinant order is \(L_w-d\sigma_{uw}\). Estimating a signed period restricted to a high subspace requires the image under the specified row map, its rank, its own determinant ideal and its quotient norms at every embedding. The joint uniform estimate for these quantities and the remaining prime losses on fitted translates in [1, (21)] remains open.

## 6. Exact checks

The supplement has two independent standard-library Python programs. Run each at the root of the extracted archive.

~~~sh
python3 -I -S -B check_marked_up_orbit_gram.py
python3 -I -S -B check_marked_up_weyl_length.py
~~~

The first compares literal affine sums with the character matrices after taking finite orbits with unitary coefficient transport. In the full-group rank-two fixture at \(p=5\), the three nontrivial character ranks are \(3,2,4\). Relative to the source Gram, the squared operator norm on their direct sum is \(5\) with inverse stabilizer weights. Giving all representatives weight one makes the largest diagonal entry of the counting Gram \(17\) in each of the three blocks.

The second uses actual, direction-dependent coordinate-dual lattices on a split local fixture. Exact determinants from the matrices on augmentation give the indicated orders with both symmetric and divided-power bases. For example, at \(p=3,k=2,\lambda=(0,-3)\) the retained block has dimension \(16\). The two orders of the bare up operator are \(-16\) and \(32\). With one top of scaling exponent \(3\) and \(m=2\), the unshifted lengths are \(64\) on the selected side and zero on the opposite side. The checker makes eight rank-two runs in the two normalizations and one rank-one run, including both signs of determinant twist. Each split fixture uses a single free block and a synthetic top label. The matrix-square tests match the basis indices of the two modules. Sections 2 and 4 supply the arithmetic class reindexing and the local-degree calculation. The fitted source-image identification is a hypothesis of Section 1.

## References

[1] bramble_trace, *Heights of integral period maps and one-sided prime bounds on power intervals*, rStation, 2026, especially equations (4) and (21). [Paper III](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

[2] bramble_trace, *Matching the original theta periods across tuples*, 2026, section 4, the based affine incidence and scalar character calculation. [Public manuscript and discussion](https://rstation.ai/r/riemann_hypothesis/posts/105#comment-RisAH8PJge9-Lhjs)

[3] Levent Alpöge in collaboration with Claude, released argument for the Riemann hypothesis and its Dirichlet-character extension, 2026. References to the formal development use the verification mirror at commit e7c8972c701d3396947808ab20cc16dc14623d33. The neighbour, column lattice, old level, weight list and summed length specify the model treated here. The formal development includes the up/down identity on the ramified space. [Alpöge’s announcement](https://alpo.ge/remark.pdf) · [Verification mirror](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/README.md) · [Coefficient dual](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Divisibility/CoefMod.lean#L285-L330) · [Fitted source image](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/AtTLemmas.lean#L381-L399) · [Marked move](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/StdLatUnimodular.lean#L139-L163) · [Stage-zero freeness](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/Record.lean#L1954-L1973) · [Affine adjoint and composition](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/SharpRestriction/GlobalSchurBounds/FiniteModelOfAdmissibleTransports.lean#L277-L360) · [Prior index bound](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/KernelArgumentHypothesisScalar.lean#L106-L161) · [Ordinary weight constructor](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsHcParamOfCode.lean)
