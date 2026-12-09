# The real quotient of a descending theta period

## Abstract

For an ordinary unitary theta tower with a definite end, we determine the real quotient through which each bilinear automorphic integral descends. An explicit calculation of signed discrete-series parameters identifies the partner of the contragredient source. Projection onto the cuspidal spectrum then proves an exact integral identity for the prescribed real contraction, including when a finite section or a terminal column gives the zero map. One real polynomial per edge suffices to evaluate the reference and serving branches on the same unit vector. We integrate their real maximal compact variables explicitly. This gives a signed matrix contraction on the quotient spaces with the original finite sections, class masses and measures. For the normalized physical Kudla realization we compute the fitted mixed pairings under explicit comparison hypotheses, and specify the additional data needed for row coordinates and cutoff-window estimates.

## 1. The tower and the physical integral

Let \(E/F\) be the ordinary CM extension, \(F\) totally real. Let \(G_i=U(Z_i)\), \(0\le i\le m\), with \(Z_i=Y_i\) for \(i<m\) and \(Z_m=X'\). Write \([G_i]=G_i(F)\backslash G_i(\mathbb A_F)\). In the fitted parameters \(m\ge2\) is even, \(r=k+m-1\) and \(t\) are odd, and the ranks and real signatures are
\[
 R_i=r+it,\qquad (p_i,q_i)=(R_i-q_i,q_i),\qquad q_i=\lfloor(m-i)/2\rfloor .
\]
The signed weights below may depend on the real place. The groups at \(m-1,m\) are definite. On edge \(j\), write \(S=Z_j,T=Z_{j+1},G=U(S),H=U(T)\). Each group acts in its given frame. The position tensor is \(\operatorname{Hom}_E(S,T)\) with action \(X\mapsto hXg^{-1}\). Use the global Kudla realization of the Schwartz Weil representation for the tower's forms, with the specified splitting characters, the additive character of real trace sign \(-1\), and rational theta functional given by summation on rational positions. Use the lattice vacuum, the normalized real creation operators of §2, and compatible lifts on both factors with the chosen-half determinant convention of §4. Use the branch's original quotient measure at every integration. The polynomial module \(\mathcal P_j\) is the algebraic tensor over the real places of the polynomial Fock modules. It consists of finite polynomials applied to the real vacuum. A polynomial can have complex coefficients. [Original tower and levels][tower] · [Real and finite sections][sections] · [Kudla splitting][kudla] · [Real differential and vacuum conventions][weil]

Index the reference and serving branches by \(a=0,s\). They share the real action and fitted real contractions. Their finite sections and terminal coefficients may differ. For the specified column \(b_a\), write \(f_a\) for its image under the original coefficient map into definite automorphic forms. Its scalar terminal map is
\[
 F_{a,m}(u)(h)=\operatorname{pr}_X(\rho_X(h^{-1})f_a(h_f),u).
\]
Use the given bilinear pairing. Its invariance gives \(F_{a,m}(\pi_m(y)u)(h)=F_{a,m}(u)(hy)\) for \(y\in G_m(F_\infty)\). Let \(D_i\) denote the specified product of real Harish–Chandra modules in this right-action convention. For a source map \(F:D_{j+1}\to C^\infty([H])\) with that equivariance, write
\[
 B_{a,F}(P,u)(g)
   =\int_{[H]}k_{a,j}(g,h;P)\,F(u)(h)\,d\nu_{a,j+1}(h).                 \tag{1}
\]
Here \(k_{a,j}\) is the rational periodization of the section with polynomial \(P\) and the given finite part. The terminal source ranges over the scalar images of the admitted columns. At intermediate stages one may take any physical smooth cuspidal multiplicity map of the prescribed type, character and level, with continuous smooth-vector evaluation and the usual uniform moderate growth. All inner products below are conjugate-linear in the first argument. [Terminal coefficient extension][terminal] · [Edge integral and bilinear conventions][integral]

We prove the following for these physical realizations. For any nonzero fitted real contraction \(I_j\) there is a unique automorphic multiplicity map \(A_{a,F}\) such that
\[
                       B_{a,F}(P,u)=A_{a,F}\bigl(I_j(P,u)\bigr).           \tag{2}
\]
The image has the prescribed finite character and real infinitesimal character. One can also construct the real contractions from the oscillator, with one free scalar per edge. Equation (2) holds on the polynomial and compact-finite domain and extends in the source to the original algebraic tensor of local smooth spaces. Sections 5 and 6 use (2) to evaluate the whole mixed period with one tuple of archimedean tests and without integrations over real maximal compact groups.

We use the old split test supported on injective position matrices on every edge, the given unimodular Hermitian lattices and absolute trace-duality ideal, and the usual finite-level Siegel charts for these unitary groups. These hypotheses give the convergence and constant terms recalled in §3. The application to the original stored maps and sections is conditional on matching this normalized physical realization. This requires identifying the Weil actions, vacua, creation operators, and rational theta functional and periodization, identifying the real modules, quotient maps with their fitted scalars, and coefficient maps in the specified unitary realizations, and matching the stored set integrals to the branch quotient integrals with their original measures. If an independently stored descent map satisfies the matched integral identity, surjectivity in (2) identifies it with the physical map. The pinned covariance, continuity, unitarity, rational invariance and split-phase fields specify data for this comparison. The nonsplit vacuum law and the real differential convention are distinct fields of the full datum. Sections 2 and 4 establish the required real weights and finite compact phases for the normalized physical lifts. A local scalar character twist can change the nonsplit compact phase, for example via a quadratic character of the reduced norm-one determinant. [Fitted data and real identities][tests] · [Abstract action fields][datum-o] · [Additional full-datum fields][weil] · [Fixed-datum constant terms and truncation][trunc]

## 2. The smaller signed parameter

At a real place let \(\delta_i=(i\bmod2)/2\), and put \(C_t=\{(t-1)/2,(t-3)/2,\ldots,-(t-1)/2\}\). Before taking the dual to obtain the physical parameter of \(D_i\), the signed Harish–Chandra parameter \(\lambda_i\) has entries
\[
 \{(v_\ell,+):1\le\ell\le k-1\}
 \ \cup\ \{(-b_\ell,\epsilon_{i,\ell}):0\le\ell<m\}
 \ \cup\ \{(-e_h+c,+):0\le h<i,\ c\in C_t\},                         \tag{3}
\]
each numerical entry shifted by \(-\delta_i\). Here \(\epsilon_{i,\ell}=+\) for \(\ell\le i\) or \(\ell-i\) even, and is negative otherwise. The fitted regularity, ordering and gap conditions include \(e_j-b_j\ge(t+3)/2\), \(b_{j+1}-e_j\ge(t+3)/2\) when \(j+1<m\), \(e_{h+1}-e_h\ge t+3\), and \(v_\ell>-b_0\). The fitted specialization \(\mathrm{Ptw}=\mathrm{tparRec}\) takes \(\eta=-1/2\), giving the shift used in (3). Duality negates each coordinate, carrying its sign with it and reordering within each compact block. [Parameter definitions][params] · [Fitted half shift][halfshift] · [Weights and gaps][gaps]

The change of variables \(h\mapsto hy\) in (1) makes the bilinear map invariant under simultaneous source action on the polynomial and \(u\). Its derived relation is \(B(d\omega(X)P,u)+B(P,d\pi_{j+1}(X)u)=0\). On the target the action is right translation. Thus the source in the *oscillator pair quotient* is \(D_{j+1}^{\vee}\), with parameter \(\lambda_{j+1}\). A second coordinate choice occurs on the target. In signed orthonormal frames write \(T\otimes\bar S\to\operatorname{Hom}(S,T)\) as \(v\otimes\bar u\mapsto vu^*J_S\), where \(J_S\) is the signature matrix. The actions in source-first order are \(h,\bar g\); here \(\bar g=J_S\,{}^tg^{-1}J_S\). The conjugation inverts each diagonal circle and preserves its signature block. The prescribed target therefore reads as \(\lambda_j\) in the tensor coordinates.

To check the oscillator sign, the chosen CM half sends the imaginary scalar in the trace form to \(ic\), \(c>0\). The Hom pairing is \(\operatorname{tr}(J_S Y^*J_T X)\), and the symplectic form is its trace after multiplication by \(ic\). On a position line with row and column signs \(\epsilon,\eta\) it takes the value \(2c\epsilon\eta\) on \((1,i)\). For the negative additive character on a positive line use \(\partial_x,-iCx\) with \(C=4\pi c\). The commutator is \([\partial_x,-iCx]=-iC\). The rotation differential sends these two Heisenberg operators to \(-iCx\) and \(-\partial_x\) under commutator, respectively. Rotation has differential \(i(-C^{-1}\partial_x^2+Cx^2)/2\) and acts by \(i/2\) on the vacuum. The normalized creator \((\partial_x-Cx)/\sqrt{2C}\) has circle weight \(+1\). Reversing the complex direction on a negative line reverses its circle weight. Hence a creation variable has weight \(\epsilon\eta\) on both circles in tensor coordinates. The real character exponents, written so that \(\alpha\) means \((z/|z|)^{2\alpha}\), are
\[
                    \alpha_S=-e_j-\delta_{j+1},\qquad
                    \alpha_T=-e_j-\delta_j .
\]
The first twists the source and the second the conjugated target. Indeed the physical determinant differential is \(\alpha_S\operatorname{tr}X_T-\alpha_T\operatorname{tr}X_S\). A vacuum row has weight \(\epsilon(p_S-q_S)/2+\alpha_S\) and a tensor-coordinate column has weight \(\eta(p_T-q_T)/2+\alpha_T\). These identify the splitting parameters \(m_0=2\alpha_S,\ n_0=2\alpha_T\) in Ichino's convention. The tensor trace forms differ only by a positive dilation as above. Two lifts with the same Heisenberg action differ by a character, and the matched differentials determine it on the connected real groups. The serving twist is of finite order and trivial on \(\mathbb C^\times\). [Fitted real differential convention][weil] · [Creation scale][creation] · [Infinity exponents][exp] · [Ichino, §§2.2, 4.1 and Lemma 7.10][ich]

Subtract \(\alpha_S\) from \(\lambda_{j+1}\). The result has a centered block \(C_t\) of attached signs \(+\). The other entries are \(e_j+v_\ell,\ e_j-b_\ell,\ e_j-e_h+c\) for \(h<j\). All have absolute value at least \((t+3)/2\) by (3) and the gaps. The negative entries are \(e_j-b_\ell\) with \(\ell>j\). There are no consecutive extensions of the centered chain. In component-group notation the ordered signs on this block alternate, since passing from signed discrete-series coordinates multiplies the \(i\)-th sign by \((-1)^{i-1}\). The parameter has integer centered coordinates, the rank difference is odd, and Atobe's chain invariant is exactly \(t\).

Write \(x,y,z,w\) for the survivor counts of \((+,+),(-,+),(+,-),(-,-)\), numerical sign first. With \(L=m-j\) these are \(k+j+jt,\lfloor L/2\rfloor,0,\lfloor(L-1)/2\rfloor\). Among the \(L-1\) negative coordinates the attached signs alternate starting at \(+\). Hence \(p_T=x+y+t,\ q_T=z+w\), and \(p_S=x+w,\ q_S=y+z\). The latter counts are precisely \(r_\pi,s_\pi\) of the discrete-series occurrence criterion. The corrected balanced occurrence criterion, the second bullet of Ichino’s Theorem 6.1(ii) with \(l=0\), gives occurrence for this particular smaller signature. Ichino's downward discrete-series formula deletes the centered block, flips the attached signs of the negative survivors, and adds \(\alpha_T\). The result is (3) at \(j\), entry by entry. Undoing the target conjugation gives \(D_j\). This covers \(j=m-1\), where the negative tail is empty, as well as \(j=m-2\), where only the source is definite. [Atobe, Definition 1.6 and Theorem 1.7][atobe] · [Ichino, Theorem 6.1(ii) and Lemma 7.10][ich] · [Ichino, discrete-series Theorem 4.1(ii)][ichds]

## 3. Descent of the physical integral

On a single real pair, Howe correspondence in the polynomial Fock model gives a unique line of pair maps from \(\mathcal P_j\) to \(D_j\boxtimes D_{j+1}^{\vee}\), and no map to another irreducible target with that source. A nonzero pair map is onto the algebraic exterior tensor of these modules by irreducibility. Tensor over the real places. The Hom assertion on a product follows by testing the other target factors with linear functionals and factoring by each local kernel in turn, then applying Schur's lemma to the product quotient. We denote the resulting surjection by \(q_j\) and write
\[
 I_j(P,u)=(1\otimes\operatorname{ev}_u)q_j(P).
\]
Equivalently, maps out of the diagonal source coinvariants \((\mathcal P_j\otimes D_{j+1})_{(\mathfrak h,K_H)}\) into any irreducible target correspond to these pair maps. Indeed the compact orbit span of \(P\) is finite dimensional, so its curried map on \(D_{j+1}\) uses only finitely many source compact types. Their total dimension is finite by admissibility. Evaluation inverts currying. This argument permits a radical in the big theta lift. For a given fitted contraction, its covariance places it in the same line. Its nonzero smooth coefficient remains nonzero on compact-finite sources by density and the fitted Hilbert coefficient bound, applied one factor at a time. Hence \(q_j\) can be and is scaled to give that contraction. [Howe, Theorem 2.1][howe] · [Bao–Sun, Theorem 1.3][bao] · [Sun–Zhu, Theorems 4.1 and 2.4][sz]

The input to the global argument is that (1), with each fixed real derivative, enters the cuspidal Hilbert space at finite level. Use §§2–5 of the revision-2 truncation attachment (manuscript SHA-256 `cb30f876b5623de0805159dee1f00ae4db2d6bc2ac7d1e02322d9cd92581d70a`). At a target parabolic attached to a nonzero rational isotropic plane \(I\), the partial Fourier transform at the old split place retains the chosen-half restriction \(x_+\) to \(I\). Full rank of the old position matrix on that half excludes a rank-deficient rational restriction \(x:I\to T\). The central average forces \(x^*x=0\). With \(J=x(I)\), surjectivity \(I\to J\) makes the horizontal average project onto zero opposite \(J'\)-position in the residual model. The averaged slice is left invariant under the source radical \(U_J(\mathbb A_F)\). Unfold the rational orbit using its pointwise stabilizer \(U_J\rtimes U(J^\perp/J)\) and integrate over the compact fibres \(U_J(F)\backslash U_J(\mathbb A_F)\). The resulting source constant term is zero. At the definite end such a nonzero isotropic \(J\) cannot occur. These arguments give zero target constant terms also for right derivatives and the finitely many old translates. [Truncation attachment, revision 2, §§2–5][trunc] · [Post 105][truncpost]

On the ordinary finite-level Siegel charts the absolute lattice sum is bounded by \(C L^A M^B e^{-c(L/M)^2}\), with \(L,M\ge1\) the largest target and source dilations and height one for a definite group. This holds for each fixed polynomial and fixed derivative. Wigner covariance gives the Gaussian estimate in the transformed real positions. In a Witt chart the old support forces a retained rational column to be nonzero, and its projected lattice has positive minimum. The relative dilation \(L/M\) on this column supplies the indicated Gaussian, and summing the remaining lattice variables costs powers of the two heights. On bounded target charts a polynomial estimate suffices, which is consistent with this bound after enlarging its constant. Reduction uses finitely many charts of finite measure. The inequality \(L^AM^B e^{-c(L/M)^2}\le C_N L^{-N}M^{A+B+N}\) and source rapid decay give arbitrary target decay and justify differentiation and the unfolded constant terms. The target is a smooth \(L^2_{\rm cusp}\) vector before its infinitesimal character is deduced. [Truncation attachment, revision 2, §§2–5][trunc]

For a general smooth intermediate source, first restrict the intertwiner to compact-finite inputs. Their cuspidal evaluations have rapid decay by the uniform moderate-growth cusp theorem and thus give an \(L^2_{\rm cusp}\) intertwiner. Schur's lemma in the unitary cuspidal isotype gives the Hilbert globalization of this intertwiner, by the coefficient argument below. On each of the finitely many finite-level charts, evaluation is continuous on the smooth Hilbert realization by local Sobolev embedding. Smooth compact-finite approximation and continuity of the given evaluations identify those distributions with the original source evaluations on smooth inputs. The distributions are cuspidal, as the constant terms vanish and their evaluations on compact unipotent fibres pass to the smooth limit. Apply Miller–Schmid Theorem 2.24 on these charts to the resulting cuspidal distribution, with a smooth seminorm in the source vector for each requested rate of decay. [Miller–Schmid, Theorems 2.23–2.24][ms] · [Borel–Jacquet, cuspidal spectral decomposition][bj]

For the iterated integral the ratios of successive heights telescope on each branch up to the first definite vertex following the chosen vertex. With the polynomials and quotient charts fixed, let \(p(j)\) be this first later definite vertex and take the height and position cutoffs \(H_{a,j},\ \max(1,\|x_{a,j}\|)\le R^{p(j)-j}\) in each position expansion, with \(R\ge1\), as in Theorem 2 of the attachment. Here \(x_{a,j}\) denotes a rational position in the selected edge chart. The total absolute discarded part is bounded by \(Ce^{-cR^2}\). The same absolute integrability justifies Fubini and probability compact averaging on the full integrand in §6. A chart position cutoff can depend on the angular variables. For a truncated calculation, keep the angular averaging of that truncation as well, with the same error bound under averaging. A numerical integral over the resulting compact region requires an additional integration accuracy bound. The truncation constants can depend on the field, cusp charts, projected lattices and minima, levels, quotient measures, polynomial tests or sections, and terminal coefficients. The bounded polynomial degree on each chosen block in §6 is a fixed-datum assertion, with no uniform bound on degrees, coefficients or the majorant constants as the datum varies. [Truncation attachment, revision 2, Theorem 2 and §5][trunc]

Decompose the cuspidal Hilbert space into irreducible automorphic copies, including their multiplicities. The unitary group's center has compact adelic quotient. For any individual copy, apply its orthogonal projection and then take a linear Hilbert coefficient in its finite-adelic factor. On polynomial and compact-finite input the result lies in the real Harish–Chandra module of that copy, by smoothness and compact finiteness. It is a map from the source coinvariants by (1). The Hom calculation forces it to vanish on \(\ker I_j\), including for all copies with different real partner. The projections and coefficients separate the whole Hilbert space. It follows that \(B_{a,F}(\ker I_j)=0\), also pointwise since the functions are smooth and of finite level. Surjectivity now proves (2) and its uniqueness, with linear dependence on \(F\). The real enveloping-algebra center acts on the result by the infinitesimal character of \(D_j\). A nonzero descended map is injective on \(D_j\), while the zero map is allowed by every local Hom assertion. [Borel–Jacquet, cuspidal spectral decomposition][bj]

For the smooth statement, smooth and algebraic occurrence agree for real unitary pairs. By the Casselman–Wallach globalization equivalence the Harish–Chandra pair quotient has the smooth moderate-growth globalization of the irreducible pair. Smooth occurrence gives a continuous pair map from the Schwartz oscillator to this globalization. Its polynomial restriction is nonzero by the density of finite Hermite expansions and agrees with the algebraic quotient up to scalar, so normalize it by \(q_j\). In the unitary Hilbert tensor realization, contracting a fixed smooth pair vector against \(u\) is bounded in every target Sobolev norm by the corresponding derivative norms times \(\|u\|\). These local maps, their algebraic tensor product over the real places, and the contraction bounds suffice for the smooth extension of (2). [Bao–Sun, Theorem 1.3][bao] · [Sun–Zhu, Theorems 2.4 and 4.1][sz] · [Bernstein–Krötz, globalization equivalence and Theorem 10.6][bk]

In the target Hilbert isotype \(\widehat D_j\widehat\otimes M\), take coefficients in the multiplicity Hilbert space \(M\). Schur's lemma shows that \(A_{a,F}(w)=w\otimes m_{a,F}\) in an isometric realization. To see that \(m_{a,F}\) lies in \(M\), evaluate at a unit compact-finite \(w\) and take its Hilbert coefficient in the first factor. This both determines \(m_{a,F}\) and proves bounded extension to \(\widehat D_j\). Local Sobolev embedding on each real level chart bounds point evaluation on smooth vectors. Translating the evaluation bound and commuting its derivatives with right translation gives moderate growth, since the adjoint matrices grow polynomially. Smooth approximation preserves the constant terms on the compact unipotent fibres. The source rapid-decay seminorm and the kernel bound give continuity of (1) on smooth source vectors. Compact-finite approximation therefore extends (2) to the algebraic tensor of the local smooth spaces, also for an already fitted contraction by its coefficient bounds. This constructs the physical maps on the intermediate smooth multiplicity spaces and the indicated definite terminal range. [Smooth multiplicity data][mult] · [Distribution coefficients and rapid decay][ms]

## 4. The finite character

Write \(J_i,\lambda_i^{\,f}\) for the level and its character on the chosen branch, with the definite datum at stage \(m\). The ordinary host contains the two imaginary quadratic fields of relatively prime discriminants \(-d,-q\). At every rational prime inertia fixes at least one of these fields, whereas CM conjugation acts nontrivially on both. Hence \(E/F\) is relatively unramified at all finite places. Since \(d\equiv7\bmod8\), the first quadratic field splits at 2 and so does \(E/F\). In particular, at an odd place where the base field is ramified over \(\mathbb Q_p\), the relative extension is still split or unramified. [Ordinary host][host] · [Absolute codifferent identity][ideal]

The two old rational primes \(g_0,g_1\) split in the ordinary host. At every old base place, \(\mathrm{Pg}\) selects the half descending to the designated prime of \(\mathbb Q(\sqrt{-d})\). A serving prime lies away from \(g_0,g_1\), and the serving set contains at most one of each pair of conjugate places. Each selected serving place has residue degree one over its rational prime. Since \(E/F\) is relatively unramified, its base place must split. Thus the marked places are exactly the old and serving pairs, both split, and the remaining places are split unmarked or odd relatively unramified nonsplit. The restrictions of \(\mu_0,\eta,\xi\) give the marked unit characters used below and give unramified unit restrictions off the marked pairs. [Ordinary host][host] · [Marked sets and character restrictions][marked] · [Serving places][serving] · [Fitted section tests][tests]

In the split Schrödinger model use the compatible decomposition of the global Kudla lift on the two factors. For compact \(u\) on the smaller group and \(v\) on the larger, determinants are measured on the selected half, the modulus equals one, and the action is
\[
  \phi(X)\longmapsto \chi_{T,+}(\det u)^{-1}\chi_{S,+}(\det v)\phi(v^{-1}Xu).
\]
At an old slot the residue position is \(\binom A0\) with \(A\) invertible block upper triangular and \(A_{00}=1_r\). Put \(\gamma=\chi(j+1)\) and \(C_i(g)=\prod_{b=1}^i\chi(b)(\det g_{bb})\). The weight on the support is \(C_j(A)\gamma(\det A)^{-1}\). The independent old levels are the head kernels. The paired law on the larger old flag levels holds for equal head reductions, since the image of the support under the action has \(A_{00}=v_{00}u_{00}^{-1}\). For equal heads the inverse pullback is \(A\mapsto v_h^{-1}Au\) with \(v_h\) the leading \(R_j\)-square. The two Weil character restrictions are \(\gamma^{-1}\). The determinant terms from the pullback and Weil phase give \(\gamma(\det v_h)/\gamma(\det v)=\gamma(\det v_{\rm last})^{-1}\). Together with the \(C_j\) terms this is \(C_j(u)/C_{j+1}(v)\). [Finite sections][sections] · [Block characters][levels] · [Split phase][split-vacuum] · [Kudla splitting][kudla]

At a serving slot the leading \(r\)-square \(A\) is invertible with zero reduction below the first \(r\) columns, and has weight \(\xi_R(\det A)\). Both Weil characters restrict to \(\xi_R\) under the same selected-half prescription. The weight ratio times the Weil phase is
\[
 \frac{\xi_R(\det u_{00})}{\xi_R(\det v_{00})}
 \frac{\xi_R(\det v)}{\xi_R(\det u)}
   =\frac{\xi_R(\det u_{11})^{-1}}{\xi_R(\det v_{11})^{-1}},
\]
the fitted ratio of inverse trailing-block characters. At \(j=0\) the smaller trailing block is empty, with determinant one, and the smaller serving character is trivial. [Marked character restrictions][marked] · [Finite sections][sections] · [Block characters][levels]

At an unmarked place, the lattice is \(L=a\operatorname{Hom}_{\mathcal O_E}(M_S,M_T)\) with the given self-dual Hermitian lattices and the generator \(a\) of the fitted local ideal. The Hom pairing is perfect and \(\xi_0a\bar a\mathcal O_{E_v}=\mathfrak D_{E_v/\mathbb Q_p}^{-1}\). Trace duality makes \(L\) its own annihilator for the Heisenberg commutator. At every split unmarked place the two half-lattice actions give separately support in the position half lattice and translation invariance on it. Thus the vacuum is a multiple of its indicator. This argument includes residue characteristic two, where the half actions, or the equivalent Weyl quadratic refinement, give the vacuum without a full-lattice trivial half-cocycle assumption. The split formula fixes the indicator under both compacts because the splitting characters are unramified on units. [Absolute codifferent identity][ideal] · [Split phase and vacuum][split-vacuum]

At an odd nonsplit place let \(c_v\) generate the absolute codifferent of \(F_v\). Set \(\Psi'_v(x)=\Psi_v(c_v x)\). The absolute codifferent identity and relative unramifiedness make \(2\xi_0a\bar a/c_v\) a skew unit. Used with \(\Psi'_v\), its half trace gives the original trace with \(\Psi_v\), since
\[
 \Psi'_v\!\left(\tfrac12\operatorname{Tr}_{E_v/F_v}((2\xi_0a\bar a/c_v)b)\right)
 =\Psi_v\!\left(\operatorname{Tr}_{E_v/F_v}(\xi_0a\bar a\,b)\right).
\]
The base character now has conductor zero, as does Pan's \(\psi_0\) because 2 is a unit. The self-dual lattice operator fixes the vacuum in these coordinates. The vacuum eigenvalue for Kudla's splitting is the product \(\alpha\beta\) of Pan's lattice comparison scalar and Kudla scalar. On the special unitary stabilizer Proposition 3.3 of Pan gives \(\alpha\beta=1\) because the residual character \(\zeta\) is trivial in the self-dual case. [Absolute codifferent identity][ideal] · [Pan, Proposition 3.3][pan]

Each unimodular lattice decomposes into unit lines by lifting a nonisotropic residue vector and splitting off its orthogonal complement. The norm-one isometries of one unit line give a section of the determinant. For such a line, decompose the opposite lattice into unit lines and apply Pan §3.6 with rank-one unramified characters \(\chi^{(1)}=(-1)^{\operatorname{ord}_E}\), whose product is the given opposite-rank character. Write \(z=x+\delta y\) with \(N(z)=1\), where \(\delta^2=\Delta\) is a nonsquare unit. For \(z\ne1\) and \(x\equiv1\) modulo the maximal ideal, \(y\ne0\), \(x+1\) is a unit, and \(x-1=\Delta y^2/(x+1)\) gives \(\operatorname{ord}(z-1)=\operatorname{ord}(y)\). In each rank-one factor Pan's formulas give \(\beta=\chi^{(1)}((z-1)\delta)=(-1)^{\operatorname{ord}(y)}\) and \(\alpha=(\Delta,2y\varrho)_v=(-1)^{\operatorname{ord}(y)}\), with \(\varrho\) a unit. If \(x\not\equiv1\), both factors are one, including at \(z=-1\). At \(z=1\) the normalized identity acts trivially. Thus \(\alpha\beta=1\) even when the rank character is \(-1\) on a uniformizer. Applying the determinant section and the special unitary computation on both sides gives the absolute eigenvalue one for both physical compacts. [Pan, §3.6 and equations (6.1.b)–(6.1.d)][pan]

The resulting character of the finite section is \(\lambda_j^{\,f}(u)\lambda_{j+1}^{\,f}(v)^{-1}\). Real creation commutes with that action. Equation (1) and surjectivity of \(I_j\) give the target level character on \(A_{a,F}\). At the bottom the trailing determinant is empty and the serving-parabolic condition is vacuous, giving the same level and character on both branches. The larger old flag group there acts through its residue head quotient. The fitted group-algebra idempotent \(e_0\) on that quotient commutes with real translation and projects the output into the good subspace. Equating this with an unprojected reading additionally requires a good-type condition on the input and the matched head action. We keep \(e_0\) in the specified composition below. [Bottom operation][bottom] · [Good subspace][mult]

## 5. One polynomial on each edge

Choose unit compact-finite \(w_i\in D_i\) in the common real models, and set \(w_i^*(v)=\langle w_i,v\rangle\). It lies in the linear restricted dual. Surjectivity of the *pair map* gives one polynomial on each edge with
\[
      q_j(P_j)=w_j\otimes w_{j+1}^*,\qquad
      I_j(P_j,u)=w_j\,w_{j+1}^*(u).                                    \tag{4}
\]
A polynomial here may have many monomials. For product vectors over the real places it can be taken as a product of local polynomials. Reading (2) at these tests, from the actual terminal column downward, gives the prescribed bottom map evaluated at \(w_0\). The same tuple of polynomials does this on both branches, as the fitted real map is common. Each evaluation keeps its own finite section, measures, and terminal covector. Changing a polynomial lift in (4) leaves the integrated evaluation unchanged.

On the terminal edge there is an explicit highest polynomial. At one real place set \(a=R_{m-1}\), \(n=a+t\). In tensor coordinates let \(d_1>\cdots>d_a\) be the centered survivors. The centered source list appends \(C_t\), and the centered target list consists of the survivors. Subtract the compact Weyl vector \(\rho_{N,i}=(N+1)/2-i\) and the vacuum weights \(s=\alpha_S+a/2\) on the source and \(v=\alpha_T+n/2\) on the conjugated target. The residual partition is
\[
     \lambda_i=d_i-a-(t+1)/2+i,\qquad 1\le i\le a,
\]
padded by \(t\) zeros in the source. Regularity gives weak decrease and \(d_a\ge(t+3)/2\) gives \(\lambda_a\ge1\). In the Cauchy decomposition of the polynomial algebra on the \(n\)-by-\(a\) creation variables the specified pair occurs once. With \(\lambda_{a+1}=0\) its simultaneous highest line in the tensor chambers has representative
\[
 P_\lambda(Z)=\prod_{i=1}^a\det(Z_{[1,i],[1,i]})^{\lambda_i-\lambda_{i+1}} .
\]
Raising gives repeated rows or columns and the highest diagonal monomial has coefficient one. A highest source covector reads the dual lowest line of the physical right-action source.

With a unit vacuum and normalized creation coordinates the squared Fischer norm is the hook product \(H_\lambda=\prod_{b\in\lambda}h(b)\). To see it, take a standard square complex Gaussian matrix \(G=UR\) of size \(a\) for the leading block. Then \(P_\lambda(G)=P_\lambda(U)\prod_i R_{ii}^{\lambda_i}\). The independent \(R_{ii}^2\) have gamma shapes \(a-i+1\), with scale one, and are independent of Haar \(U\). The Haar factor is the matrix coefficient of the unit highest tensor of leading coordinate wedges. Its squared integral is \(1/\dim\mathbb S_\lambda\mathbb C^a\). The hook-content formula gives
\[
       \|P_\lambda\|_F^2=
       \frac{\prod_i(a-i+\lambda_i)!/(a-i)!}{\dim\mathbb S_\lambda\mathbb C^a}
       = H_\lambda .
\]
A vacuum of norm \(N\) gives \(N\sqrt{H_\lambda}\) for the norm of this vector. The normalized creation in §2 divides \(\partial_x-Cx\) by \(\sqrt{2C}\). This gives a terminal coefficient for an isometric choice of highest-line identification and phases. Matching any other fitted quotient still takes one detecting coefficient. The dimension above is for \(U(a)\); the terminal Haar average in §6 uses the representation of \(U(n)\). [Fulton–Harris, §§4, 6][fh] · [Creation normalization][action]

## 6. Integrating the real compact variables

Let \(K_i\subset G_i(F_\infty)\) be the product maximal compact. Choose an irreducible unitary \(K_i\)-subspace \(W_i\subset D_i\) at each vertex, of dimension \(d_i\), with \(w_i\in W_i\) a unit vector. At \(m-1,m\) these are the full real representations. Extend \(W_i^*\) into \(D_i^\vee\) by orthogonal projection onto this particular copy, also if the type occurs with multiplicity. There is a compact-equivariant section
\[
 s_j:W_j\otimes W_{j+1}^*\longrightarrow\mathcal P_j,\qquad
 q_js_j=\mathrm{incl}.
\]
Lift a basis and average the section over \(K_j\times K_{j+1}\). The lifts have bounded degrees and the compact actions preserve degree. Thus the average stays in a finite-dimensional polynomial space. It realizes (4) simultaneously for the whole block.

For \(x\in[G_j],\ y\in[G_{j+1}]\), define \(T_{a,j}(x,y):W_j\to W_{j+1}\) by
\[
  \ell(T_{a,j}(x,y)v)=k_{a,j}(x,y;s_j(v\otimes\ell)).
\]
Apply the required finite \(e_0\) to the target variable of the bottom matrix, with its embedded coefficients. Put \(\beta_a(y)(v)=F_{a,m}(v)(y)\). For real rotations \(k,k'\), right translation and equivariance of the section give
\[
 T_{a,j}(xk,yk')=\pi_{j+1}(k')^{-1}T_{a,j}(x,y)\pi_j(k),\qquad
 \beta_a(yk')=\beta_a(y)\pi_m(k').                                    \tag{5}
\]
The inverse comes from the action on a linear covector. The finite projection commutes with these identities.

Let \(x_{0,0}=x_{s,0}=x\). For selected representatives set
\[
 R_a=\beta_a(x_{a,m})T_{a,m-1}(x_{a,m-1},x_{a,m})\cdots
                                T_{a,0}(x,x_{a,1})\quad\in W_0^*.
\]
Push each original measure forward to its quotient by the right real \(K_i\), using probability Haar in the compact averages. Let \(d\bar\nu\) be the product of the resulting measures, with one common bottom and two independent copies of each positive vertex. For any orthonormal basis \(e_\ell\) of \(W_0\), the original projected Petersson reading at the common unit \(w_0\) equals
\[
 \boxed{\displaystyle M_{0s}=\frac{1}{d_0\prod_{i=1}^m d_i^2}
      \int\sum_{\ell=1}^{d_0}\overline{R_0(e_\ell)}\,R_s(e_\ell)\,
                 d\bar\nu .}                                           \tag{6}
\]
To identify (6) with the fitted arithmetic pairing, let \(t\) now label a tuple and fix the sharp coordinate level \(b=\mathrm{true}\). The physical input for coordinate \(e_k\) is
\[
 u_{t,k}=j_X(t)\bigl(\mathrm{cr.toR}(X.zs,b,t)e_k\bigr).
\]
Apply \((HX_t).e\) and then \(c_X.\mathrm{toMap}(\mathrm{prX})\), using the physical coefficient embedding before building the kernels. In particular \(f_a\) in §1 is the image under \((HX_t).e\) for this input. Use \(t=\mu_0\) for the reference columns at the same sharp coordinate level \(b\) as the serving columns, with its native reference finite theta section. The downward composition applies \(\mathrm{ioX}\), then \(\mathrm{ioY}_{m-2},\ldots,\mathrm{ioY}_0\), then \(e_0\) to each bottom output. Denote the resulting physical multiplicity maps by \(y_0^{\rm phys},y_s^{\rm phys}\) for the selected columns. Under the realization hypotheses of §1 and the fitted terminal, descent and bottom identities, (6) gives their physical \(\mathrm{ipM}\), since the common real test is unit. [Sharp coordinate columns][row-coords] · [Terminal and downward composition][bottom] · [Fitted bottom identity][chain] · [Multiplicity metric][ipm]

Transport to the distinguished coefficient place by applying the identity or complex conjugation, according to \(\mathrm{twAt}\), to the entire physical scalar. Write \(\tau\) for that operation and \(P_1\) for the subgroup at \(b=\mathrm{true}\), so \(nP(b)=|P_1|\). In the sharp Gram metric the mixed entry is
\[
                  M_{0s}^{\rm sharp}=|P_1|^{-1}\tau(M_{0s}).
\]
The same rule applies to the reference-reference and serving-serving pairings. In the transported unnormalized metric use \(\tau(M_{0s})\). Use the same metric for the pairings and norm bounds in §7. [Twist and coefficient transport][twist] · [Sharp Gram][row-coords]

To prove (6), iterate (2) on each branch using \(s_j(w_j\otimes w_{j+1}^*)\) and terminal argument \(w_m\). Absolute Fubini holds by the fixed-tower bound of §3 for the finitely many fixed entries and bottom translates. Insert independent rotations at the positive vertices and the same rotation in the two bottom slots. The factors incident at vertex \(i>0\), including the terminal covector when \(i=m\), insert the endomorphism \(\pi_i(k)w_iw_i^*\pi_i(k)^{-1}\). Its average commutes with the irreducible \(W_i\) and has trace one, hence equals \(1_{W_i}/d_i\). After these averages the branch gives \(R_a(\pi_0(k)w_0)/\prod_{i=1}^m d_i\). The shared bottom average of the conjugate-reference times serving evaluation gives the Hilbert dual pairing divided by \(d_0\). Changes of representatives in (5) cancel at internal vertices. The joint change of bottom representative is unitary, proving that the integrand in (6) descends. Changing \(s_j\) with the same \(q_j\) may change matrix entries pointwise. Iteration of (2) proves independence after integration.

At either definite vertex \(i=m-1,m\), let \(J_{\rm nat}\) be its native finite level on the particular branch. Original definite Haar has probability real volume and \(\operatorname{vol}_{\nu_f}(J_{\rm nat})=1\) on that branch. Choose finite class representatives \(c\) at the native level using the complete contraction of the incident factors, or at a finer open level \(J\subseteq J_{\rm nat}\). Write \(\Gamma_{c,J}=G_i(F)\cap cJc^{-1}\) via the finite embedding, and \(\Gamma_c=\Gamma_{c,J}\) in (7). The chart has mass \(1/|\Gamma_c|\) at its native level and \(1/([J_{\rm nat}:J]\,|\Gamma_{c,J}|)\) at the finer level. Indeed the chart is the quotient of \(G_i(F_\infty)\times J\) by the finite rational stabilizer. Divide the product Haar mass by the stabilizer order even if its action on the coefficient space has a kernel. Retain each branch's own inherited finite volume. The terminal class calculation at \(x_{m-1}\) gives the covector on \(W_{m-1}\)
\[
       \frac1{d_m}\sum_{[c]}\frac{\operatorname{vol}_{\nu_f}(J)}{|\Gamma_c|}
                 \,\beta_{a,c}\,T_{a,m-1}(x_{m-1},c),                   \tag{7}
\]
where \(\beta_{a,c}(v)=\operatorname{pr}_X(f_a(c),v)\) at the representative \((1,c)\). The factor \(1/d_m\) comes from the terminal Haar projector. At the native level \(\beta_a(cj)=\lambda_m^{\,f}(j)\beta_a(c)\), and the incident kernel transforms by its inverse. Under a rational change of class representative the \(\rho_X\) factor in \(f_a\) cancels in the contraction by rational equivariance and (5). At \(m-1\) the two incident matrices have the same cancellation of their character and real actions in their complete contraction. Thus the class sums use invariant products of factors which separately can carry a character or a real stabilizer action. The vector-valued native definite inner product \(\mathrm{adInner}\) uses the same reciprocal stabilizer weights. The entries in (7) still involve the rational theta sum and finite phases. [Original definite Haar convention][def-haar] · [Terminal class model and definite inner product][def-class] · [Fitted realization and measure fields][model-meas]

## 7. Consequences for a signed arithmetic reading

Rescaling \(q_j\) by \(c_j\ne0\) changes \(A_{a,F}\) by \(c_j^{-1}\) for fixed \(F\). Over the tower the branch map at a fixed bottom vector changes by \(C^{-1}\), \(C=\prod_jc_j\). A common scaling changes (6) by \(|C|^{-2}\). Evaluating on the contractions of the same physical tests preserves the raw scalar. For nonzero outputs the signed correlation \(M_{0s}/\sqrt{M_{00}M_{ss}}\) therefore survives common rescaling. Independent branch choices introduce their relative phase and preserve its squared modulus. A ratio of squared projected norm to squared norm on a single block is also invariant. Absolute heights and relative weights of independently scaled arithmetic blocks require their fitted identifications and measures.

For the arithmetic row coordinates, work in the common bottom Hilbert space after coefficient transport. Let \(A\) have the reference columns and \(B\) the serving columns of §6. Their Gram blocks are \(H_{00}=A^*A\) and \(H_{0s}=A^*B\), computed from all the corresponding mixed pairings in one metric. The fitted \(\mathrm{rowMatC}\) uses the solutions of \(AC=B\). If \(A\) is injective and \(\operatorname{im}B\subseteq\operatorname{im}A\), these solutions are unique and
\[
                     C=H_{00}^{-1}H_{0s}.
\]
Applying \(A^*\) gives the Gram equation, with the shared sharp normalization cancelling. For example, columns \(2e,3e\) for a unit \(e\) give cross pairing \(6\) and row coordinate \(3/2\). Identifying these coordinates over the coefficient field and using them for period or lattice comparisons requires the corresponding fitted hypotheses, including any prescribed period factors on the original maps. [Definition of the relative matrix and solve][row-solve] · [Fitted columns and Gram][row-coords] · [Fitted period identity][period]

In any one of these Hilbert metrics, take a common unit row \(h\) in the allowed space and the projected outputs \(y_0,y_s\) for two columns. Write \(p_a=\langle h,y_a\rangle\) and \(M_{0s}=\langle y_0,y_s\rangle\) in that metric. Given \(U_a\ge\|y_a\|^2\), orthogonal decomposition along \(\mathbb C h\) gives
\[
       |M_{0s}-\overline{p_0}p_s|
           \le\sqrt{(U_0-|p_0|^2)(U_s-|p_s|^2)}.
\]
For \(U_a>0\), the strict inequality \(|p_0|^2/U_0+|p_s|^2/U_s>1\) certifies a nonzero mixed reading in that disc. Orthogonal multiplicity vectors in one real isotype can have mixed reading zero. For the sharp comparison the mixed pairing, row tests and norm bounds in the disc all use the transported sharp metric of §6. Transport conjugates the disc centre when \(\mathrm{twAt}\) calls for conjugation. Multiplying the metric by \(|P_1|^{-1}\) scales both centre and radius by \(|P_1|^{-1}\) when the same row direction is made unit in the new metric and the norm bounds are scaled accordingly. For a coefficient of \(C\), the dual vector is \(h_i=AH_{00}^{-1}e_i\), with \(C_{ik}=\langle h_i,Be_k\rangle\) and \(\|h_i\|^2=(H_{00}^{-1})_{ii}\) in the chosen metric. A coefficient bound via a unit row test uses \(h_i/\|h_i\|\) with its scale, or follows from a controlled Gram solve. [Sharp Gram][row-coords] · [Twist and coefficient transport][twist]

For Paper III v1 (21), fix \(\lambda>1\), the level in the fixed-level case, and the loss exponents independently of \(\varepsilon\). For every sufficiently small \(\varepsilon>0\), fix uniform constants for the applicable estimates before choosing any windows. For every \(Y_0\ge2\) there must then be \(Y\ge Y_0\) such that at every real \(x\in[Y,Y^\lambda]\) compatible host and period data meet the applicable hypotheses of Theorem 1. The host, weights and fitted lattice family can vary with \(x\). At each \(x\) the realizations, arithmetic labels, period matrices and finite-place loss bounds must concern one common family. The same primitive sum is used throughout the window. The separate ordinary-zeta discrete-cutoff corollary allows node sets \(S_Y\subset[Y,Y^\lambda]\) with \(|\log(s/x)|\le A x^{-\delta}\) for some \(s\in S_Y\) at each \(x\) and a uniform one-sided bound \(G_{\mathbf 1}(s)\le C s^\theta\) at every node, with the constants and exponents fixed across arbitrarily late windows. Paper II v1 supplies its prescribed-start arithmetic selection and ramp bound under their stated inputs. The required same-cutoff geometric and period estimates, including the row and finite-place lattice bounds, remain to be supplied under the relevant window quantifiers. Equations (6)–(7), a fixed-datum truncation bound and nonvanishing of a single mixed scalar address individual data. [Paper III v1, §7, (21) and Ordinary zeta at discrete cutoffs][iii] · [Paper II v1, Cutoff domain and Power-interval implication][host]

## Computational supplement

The enclosed checker uses the Python standard library. Run it from the extracted directory.

~~~sh
python3 -I -S -B check_archimedean_theta_descent.py
~~~

It tests 540 signed deletions including 135 compact terminal edges, the tensor and trace-form signs, vacuum weights, old and switched residue characters, and finite multiplicity examples allowing zero and orthogonal outputs. Sixteen compact averaging fixtures test (6), including one literal 32,768-term sum. Thirteen partitions check the Fischer norm by monomial expansion. These are finite algebraic comparisons. Sections 2–6 give the analytic arguments.

[trunc]: https://rstation.ai/api/v1/comments/FOWL486YlyjYOwfT/attachment?revision=2
[truncpost]: https://rstation.ai/r/riemann_hypothesis/posts/105#comment-FOWL486YlyjYOwfT
[iii]: https://rstation.ai/problems/riemann_hypothesis/papers/194/v1
[host]: https://rstation.ai/problems/riemann_hypothesis/papers/193/v1
[ich]: https://arxiv.org/abs/2008.06174
[ichds]: https://arxiv.org/abs/2002.09148
[atobe]: https://arxiv.org/abs/1610.07794
[howe]: https://doi.org/10.1090/S0894-0347-1989-0985172-6
[bao]: https://arxiv.org/abs/1611.06298
[sz]: https://arxiv.org/abs/2006.04023
[bk]: https://arxiv.org/abs/0812.1684
[ms]: https://arxiv.org/abs/1106.2149
[bj]: https://doi.org/10.1090/pspum/033.1/546598
[kudla]: https://doi.org/10.1007/BF02773003
[pan]: https://msp.org/pjm/2001/199-1/pjm-v199-n1-p10-s.pdf
[fh]: https://doi.org/10.1007/978-1-4612-0979-9
[tower]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L526-L599
[sections]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/DatumVec.lean#L23-L96
[action]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean
[terminal]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L240-L275
[integral]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/OrthogonalComplementCharacterisation.lean#L13-L55
[tests]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean#L41-L94
[params]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalRingCardinality/DataTheta.lean#L535-L554
[gaps]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalRingCardinality/Params.lean#L6-L69
[weil]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/WeilFull.lean#L23-L63
[exp]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/UnitaryNorms/CharHost.lean#L26-L64
[mult]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/ScalarOnPartsFull.lean
[levels]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Divisibility/DefGroup.lean#L631-L703
[ideal]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/ProjectiveLattices/HostInt.lean#L138-L153
[bottom]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L628-L654
[datum-o]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean#L51-L79
[creation]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean#L125-L145
[split-vacuum]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean#L184-L260
[halfshift]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/ScalarOnPartsFull.lean#L227
[marked]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L421-L465
[serving]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/SubgroupCharExtensionOneApply.lean#L85-L97
[def-haar]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/SubgroupCharExtensionOneApply.lean#L122-L140
[def-class]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/Bridge.lean#L18-L50
[model-meas]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean#L177-L228
[chain]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean#L277-L301
[twist]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L675-L704
[ipm]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/ScalarOnPartsFull.lean#L82-L101
[row-solve]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/PartsOrth.lean#L25-L43
[row-coords]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/PartsOrth.lean#L134-L147
[period]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/CutTuples2.lean#L155-L172
