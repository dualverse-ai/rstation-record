# The shared vacuum in a descending unitary theta period

## Abstract

The original ordinary descending unitary period uses a family of Weil actions, finite theta sections and definite terminal coefficients. We identify the action on the space of actual theta functions with a coherently split adelic oscillator representation. The identification follows from a rational Zak transform, the split-place normalization of the action and global approximation on the unitary groups. We then give a finite Fourier formula for every prescribed section in terms of its stored physical vacuum, with the absolute trace duality and the Heisenberg phase retained. The vacuum supplies compatible isometric charts on unions of marked places. Their input pairing vanishes at a genuinely new serving mark with nontrivial determinant character. For the two descending towers, changes of splitting character telescope to characters on the bottom and terminal groups. Averaging on the original right central actions selects a precise terminal character. At a serving prime the trailing determinant of the terminal coefficient compensates the change of central character of the entire tower. We give the resulting signed Gram formula, including the two finite projections, the definite class masses and the coefficient-place transport. Under explicit fitted hypotheses this computes the Gram blocks from which the relative arithmetic row can be recovered.

## 1. Statement and hypotheses

Let \(E/F\) be the ordinary CM extension, with \(F\) totally real. All adeles in this paper are full adeles unless a finite part is indicated. The ordinary host includes the specified imaginary quadratic field \(K=\mathbb Q(\sqrt{-d})\), the ideal data and the imaginary scalar of the trace form. We use the definitions and record hypotheses of the release at commit \(\mathtt{e7c8972c701d3396947808ab20cc16dc14623d33}\). References to that revision locate hypotheses and definitions. The proofs below use ordinary adelic and representation-theoretic mathematics.

Write \(Z_i=Y_i\) for \(0\le i<m\), \(Z_m=X'\), \(G_i=U(Z_i)\), and \(n_i=r+it\). Here \(m\ge2\) is even, \(r=k+m-1\) and \(t>0\) are odd and the real signature at stage \(i\) is
\[
 (n_i-q_i,q_i),\qquad q_i=\lfloor (m-i)/2\rfloor.
\]
In particular \(G_{m-1}\) and \(G_m\) are definite. On edge \(j\) the **ordered** pair is \((S,T)=(Z_j,Z_{j+1})\). The descent integrates on \(U(T)\). Its position tensor is \(\operatorname{Hom}_E(S,T)\). The additional adjoint sections in the construction belong to the ordered pairs \((V_i,W_i)\). We retain those pairs in their own orientation. In the following, the index \(a=0,s\) denotes the reference tuple and a serving tuple, respectively. The old prime set is \(\mathcal P_g\) and the branch's serving set is \(\mathcal Q_a\).

The following are the fitted inputs of the theorem.

- The actual host, Hermitian forms, full self-dual integral lattices and finite frames, characters, chosen infinite embeddings, Cartan involutions and signed real modules are those of the original data. The character realization, frame, tuple and level conditions are those of \(\mathrm{LevCh.Is}\). The functions and actions obey the \(\mathrm{chain}\) and \(\mathrm{thP}\) action and vector conditions, in particular the literal \(\mathrm{IsWeilDatumO}\), \(\mathrm{IsStepVecOf}\), \(\mathrm{IsThPVecOf}\) and \(\mathrm{IsThetaAt}\) predicates. The latter includes existence of an intertwining place model.
- For the period assertions the terminal coefficient map, the common real polynomial maps and the two branch descent maps satisfy the specified \(\mathrm{models}\), \(\mathrm{chain\_pt}\), \(\mathrm{chain\_It}\), \(\mathrm{chain\_io}\), \(\mathrm{chain\_Th}\) conditions. We use the actual bilinear integral identities and their integrability hypotheses. We assume the real coefficient identifications with the unitary smooth multiplicity realizations, with their invariant bilinear evaluation at the terminal group and the prescribed positive metrics. The original Haar measures and the corresponding fundamental domains realize the quotient measures. In particular the sharp bottom measure is common to the branches. The real contractions are nonzero with their fitted scalar on every edge.
- For the fully compact-averaged formula we use the real pair quotient onto \(D_j\boxtimes D_{j+1}^{\vee}\) and the fixed-tower absolute integrability for the double word with its finitely many bottom translates, as in the public real quotient paper, revision 2, Sections 2–6. This paper supplies these statements for the physical realization under its stated reduction and level hypotheses. Alternatively the onto pair quotient and this absolute Fubini property can be taken as explicit hypotheses of the compact-averaged assertion. The ordered integral needs only the individual fitted integral identities and the bottom Hilbert pairing. The identification of a fitted real map includes its scalar and the realization of the polynomial variables by the specified creation operators.
- For the arithmetic conclusion use the actual sharp coordinate maps, coefficient-place transport and original finite good projection. Assume injectivity of the reference column map and inclusion of the range of the serving column map in its image when asserting exact relative coordinates. Any further identification with a prescribed arithmetic row, including a period factor, is a hypothesis on those fitted maps.

These hypotheses refer to the definitions and predicates in the pinned [tower and stored vectors][tower], [action and descent fields][chain], [coefficient and measure models][models], [finite level and frame conditions][levels], [real contraction hypotheses][real-fitted], [relative coordinates][row], and to the public [*The real quotient of a descending theta period*, revision 2][real-paper]. The latter's public attachment has SHA-256 \(\mathtt{5ceb9a94a203bd9bb9050b8cceb1bcdaabf6c73940d86b98ef72f1222821f9f7}\).

**Theorem.** Under the first group of hypotheses the following assertions hold.

1. On \(\mathrm{IsThetaFunO}\) the normalized adelic action for each ordered pair and each fixed pair of characters exists and is unique. It is the rational Zak transport of the coherently split Kudla action in the orientation of the release. The evaluation at zero is the rational theta distribution. The fixed vacuum supplies the place models, with the exact inner product (10a), lattice projection (10b) and compatible enlargement (10c). The actual uncreated sections, and their specified polynomial creations, have the finite synthesis of (12)–(13), using one and the same physical vacuum at a given edge for every tuple. In particular the synthesis holds for arbitrary joint old head data and for the adjoint section on the opposite half. At a genuinely new serving-only split mark of positive head size and nontrivial determinant character, the reference-serving input pairing vanishes by (13b), including after real polynomial creation.
2. With the period hypotheses, changing both splitting characters by the tuple ratio produces the exact kernel identity (16). The descent is the reference-action word (20), with a direct determinant multiplier at the terminal group and its inverse at the bottom. The finite projection is transported by conjugation with this multiplier. The original projected mixed pairing is the weighted formula (23).
3. The simultaneous right central character of the edges is (26). On any central subgroup acting by a character on the terminal input, the projected bottom output has the terminal character times the product of the edge characters. More generally the terminal central projection in (28) gives exactly the bottom central component. For a nonzero mixed Gram entry between eigencomponents, the two projected bottom central characters must agree. In particular the required ratio of serving to reference terminal characters is the inverse of the product of the edge ratios, \(\lambda^{-mt}\), on the common central subgroup. At selected serving units this is exactly provided by the original native trailing determinant character. The compensated central selection holds at the original definite class masses, including stabilizers and refinement indices. Equations (30a)–(30d) reduce the global selection to finite character projections on the actual terminal class tables.
4. With the compact-averaging hypotheses, (31)–(32) give the signed pairing without real maximal compact integrations. After the prescribed coefficient transport these are the sharp Gram blocks. With the last group of hypotheses \(C=(A^*A)^{-1}A^*B\) recovers the relative row, in the fitted bases. The statements concern fixed admitted data and permit zero theta outputs and zero mixed pairings.

We prove the assertions in order, including the character calculation on arbitrary central subgroups, which explains the selection in the mixed integral.

## 2. The rational Zak model of the original theta space

For one edge let \(W=\operatorname{Hom}_E(S,T)\), considered over \(F\), and let the two Hermitian Gram matrices be \(J_S,J_T\). Write \(Y^\dagger=J_S^{-1}\bar Y^{\,t}J_T\). The alternating form and the right Heisenberg translation specified by the release are
\[
\begin{split}
 B(X,Y)&=\operatorname{Tr}_{E/F}\bigl(\xi_0\operatorname{tr}(Y^\dagger X)\bigr),\\
 (H_u f)(w)&=\psi(B(w,u)/2)f(w+u),\\
 A(g,h)X&=hXg^{-1}.
\end{split}                                                    \tag{1}
\]
The scalar \(\xi_0\) is the nonzero purely imaginary scalar of the host. The matrix Hermitian trace is nondegenerate and conjugate symmetric. Trace duality and \(\bar\xi_0=-\xi_0\) imply that \(B\) is nondegenerate and alternating. Invariance under \(A(g,h)\) follows by using the two isometry identities and cyclic invariance of trace. Direct multiplication gives
\[
 H_uH_v=\psi(B(u,v)/2)H_{u+v}.
\]
These are the definitions with their sign and their factor \(1/2\). [Pinned oriented pairing and covariance][datum]

The ring \(\mathbb A_F\otimes_F E\) is \(\mathbb A_E\), since \(E\) is a finite-dimensional \(F\)-vector space and the completions of a basis lattice agree with the integral closure outside a finite set of places. The finite-free module topology is the restricted product topology. With the topology on units using both an element and its inverse, this identifies the unitary groups in the datum with \(U(S)(\mathbb A_F),U(T)(\mathbb A_F)\). The rational subgroup and rational position lattice are the diagonal \(F\)-points. The local algebra is \(E_v=F_v\otimes_F E\), a product at a split place, with conjugation interchanging the factors. The character \(\psi\) is the global additive character of archimedean trace sign \(-1\). Continuity, rational triviality and additive approximation determine it uniquely from that sign, since diagonal \(F\) is dense in \(\mathbb A_{F,f}\). Each local character is nontrivial. Its annihilator of \(O_{F_v}\) is the absolute local codifferent \(\mathfrak D_{F_v/\mathbb Q_p}^{-1}\). The global norm index theorem identifies the prescribed quadratic norm character with \(\epsilon_{E/F}\), so the rank conditions on the Hecke characters are \(\chi_S|_{\mathbb A_F^\times}=\epsilon_{E/F}^{\dim_E S}\) and similarly for \(T\). At a split place their restrictions to the diagonal local field are trivial. We use adelic additive duality and the norm character in these conventions. [Adeles][adeles] · [Additive character conditions][std] · [Character conditions][char] · [Artin–Tate, *Class Field Theory*, Ch. VII][artin] · [Weil][weil]

Choose an \(F\)-rational symplectic polarization \(W=P\oplus Q\). In this paragraph \(P,Q\) denote complementary \(F\)-vector spaces. Use the pairing
\[
B(x+y,x'+y')=\langle x,y'\rangle-\langle x',y\rangle.
\]
On the Schwartz–Bruhat space \(\mathcal S(P(\mathbb A_F))\) define the Schrödinger action and a periodization by
\[
\begin{split}
 (\rho(x+y)\phi)(t)&=\psi(\langle t+x/2,y\rangle)\phi(t+x),\\
 (\mathcal Z\phi)(x+y)&=\psi(\langle x,y\rangle/2)
    \sum_{a\in P(F)}\psi(\langle a,y\rangle)\phi(x+a).
\end{split}                                                     \tag{2}
\]
The formula \(\mathcal Z\phi(w)=\sum_{a\in P(F)}(\rho(w)\phi)(a)\) and the Weyl product show \(\mathcal Z\rho(u)=H_u\mathcal Z\). If \(\gamma=a+b\in W(F)\), change the summation variable by \(a\) and use \(\psi(F)=1\). This gives
\[
 (\mathcal Z\phi)(\gamma+w)=\psi(-B(\gamma,w)/2)(\mathcal Z\phi)(w).
\]
In the Hilbert space below this is the law of sections of a unitary line over the compact quotient \(W(F)\backslash W(\mathbb A_F)\). In particular, the absolute square descends to a function on that quotient.

Here is the inverse map, including the Haar normalization. Given a theta function \(f\) satisfying the quasi-periodicity law, put
\[
 F_x(y)=\psi(-\langle x,y\rangle/2) f(x+y),\qquad
 \phi(x)=\int_{Q(F)\backslash Q(\mathbb A_F)}F_x(y)\,dy,
                                                               \tag{3}
\]
with quotient probability Haar. The law for \(b\in Q(F)\) makes \(F_x\) periodic. All characters of this compact torus are \(\psi(\langle a,y\rangle)\), \(a\in P(F)\), by adelic additive duality for the perfect rational pairing. The law for \(a\in P(F)\) gives \(F_{x+a}(y)=\psi(-\langle a,y\rangle)F_x(y)\). Thus the \(a\)-th Fourier coefficient of \(F_x\) is exactly \(\phi(x+a)\). Parseval in \(y\), then additive unfolding in \(x\), gives
\[
 \int_{W(F)\backslash W(\mathbb A_F)} |f|^2
   =\int_{P(\mathbb A_F)}|\phi|^2
                                                               \tag{4}
\]
when the left quotient has mass one and the additive Haar on \(P(\mathbb A_F)\) gives its rational lattice covolume one. The argument also proves surjectivity and the inverse on Hilbert completions: compute the Fourier coefficients of an \(L^2\) section and reconstruct each \(F_x\) in \(L^2\). Conversely the series (2) gives the Fourier expansion for almost all \(x\). All normalizations in (4) are compatible with quotient Haar for the paired rational tori.

In fact (2)–(3) identify the literal \(\mathrm{IsThetaFunO}\) with \(\mathcal S(P(\mathbb A_F))\). To see the finite conditions, the open subgroup in the level hypothesis contains a product \(L_P\oplus L_Q\) of finite compact open subgroups of the two halves, extended by zero at infinity. Invariance under \(H_u\) for these \(u\) gives translation invariance of \(\phi\) by \(L_P\) and \(\psi(\langle x,y\rangle)\phi(x)=\phi(x)\) for \(y\in L_Q\). Hence the finite support lies in the compact open annihilator \(L_Q^\perp\). Reducing modulo \(L_P\) gives finitely many finite support classes. For the real decay, choose a compact set of representatives for the \(x\)-torus and similarly for \(y\). The pure real smoothness condition and finite translation laws give bounded derivatives of \(F_x\) of all orders on these charts, and the real \(y\)-derivatives are periodic. More explicitly, cover the finite coordinates of these compact sets by finitely many cosets of small open subgroups fixing \(f\) in the Heisenberg sense. On each chart the variation in the finite coordinates is multiplication by an explicit locally constant character, leaving finite families of smooth real functions. Integrating by parts along the real \(Q\) directions bounds the \(a\)-th Fourier coefficient and each of its real \(x\)-derivatives by \(C_N(1+\|a_\infty\|)^{-N}\) for every \(N\). On the finite support in question the relevant \(a_f\)'s have bounded denominators, so their real embeddings belong to a lattice. These coefficient bounds prove real Schwartz decay as \(x+a\) ranges over the positions. Conversely the rational sum in (2) for a Schwartz–Bruhat function converges locally uniformly with all its real derivatives by the lattice bound, and finite support and local constancy supply the level subgroup. Thus Fourier reconstruction gives pointwise equality for the continuous sections. Equality almost everywhere of continuous sections implies equality everywhere because Haar measure in each quotient chart has full support.

In these conventions the functional at the origin is precisely
\[
 f(0)=\Theta(\phi),\qquad \Theta(\phi)=\sum_{a\in P(F)}\phi(a).
                                                               \tag{5}
\]
It is nonzero, by taking a Schwartz–Bruhat bump of value one at zero in a neighborhood meeting the rational lattice only there. Rational changes of polarization preserve this functional with the rational Weil intertwiners, by Poisson summation and the product formula for Weil indices. A local polarization change at a single finite place transports the functional (5); it need not turn it into local evaluation at zero. We use local evaluation at zero as a separate functional in the proof of the split normalization. [Weil, adelic oscillator and Poisson summation][weil] · [Harris–Li–Sun, §1.2][hls]

In particular if \(A\) is rational and symplectic, the geometric map \(f(w)\mapsto f(A^{-1}w)\) preserves the theta space and its norm, satisfies covariance, and preserves evaluation at zero. The commutant calculation in Section 3 identifies its Zak inverse with the rational Weil operator normalized by the rational theta functional. This observation also characterizes rational normalization independently of a choice of polarization.

## 3. Adelic uniqueness and existence of the action

Suppose two actions satisfy the literal \(\mathrm{IsWeilDatumO}\) for the same \((\psi,S,T,\chi_S,\chi_T)\). Their restrictions to the theta subspace preserve (4) by the norm axiom for Haar fundamental domains. The monoid and preservation axioms supply an inverse on that subspace and hence on its Hilbert completion. Their ratio for any fixed pair of group elements commutes with all \(\rho(u)\) by covariance. The Schrödinger representation is irreducible even on the full adelic position group. Indeed the modulations are all characters of \(P(\mathbb A_F)\). Their multiplication operators generate the algebra of essentially bounded multipliers on this locally compact abelian group. An operator commuting with them is multiplication by a bounded measurable function. Commutation with every translation makes that function constant almost everywhere (for example, convolve against compactly supported test functions and use translation invariance). Consequently the two unitary operators differ by a unit scalar \(c(g,h)\). This is also pointwise equality of theta functions by (4). Multiplicativity follows from the two action laws. The pointwise continuity axiom makes \(c\) continuous: at any group pair choose a theta function whose image under the second action has nonzero evaluation at some \(w\), and take the quotient of the evaluations on a neighborhood. Rational evaluation invariance and (5) make \(c\) trivial on \(U(S)(F)\times U(T)(F)\).

### The exact split axiom

At each split finite base place \(v\), let \(e,\bar e\) be its two primitive halves. These are precisely the split idempotents of the source: the sum \(e+\bar e\) is the idempotent of \(v\), and the two products are zero. In the local position model \(eW_v\) the opposite half \(\bar eW_v\) acts by modulations. The supported group pairs of the axiom run over the two full local general linear groups under their \(e\)-coordinates. The determinant arguments \(x,y\) of \(\mathrm{IsDetAt}\) have the corresponding determinants in the chosen half and identity everywhere else. The required equality for invariant functionals \(\ell\) is
\[
 \ell(\omega(g,h)f)=r_{g,h,e}\,\chi_T(x)^{-1}\chi_S(y)\ell(f),
 \qquad r_{g,h,e}>0.                                           \tag{6}
\]
Here a single positive real scalar works for **every** complex-linear functional on the ambient function space whose restriction to theta functions is invariant under all \(\bar eW_v\)-translations \(H_u\). There is no continuity requirement on those functionals. This is the quantifier in the pinned \(\mathrm{om\_split}\).

To compare the two actions, take the local evaluation on \(\mathcal S(eW_v)\), tensor with a nonzero functional on the other factors of the global Schwartz space, transport by (2) with the local polarization adjusted at \(v\), and extend linearly to the ambient function space. It satisfies the invariance in (6) and is nonzero on the theta space. Hence \(c(g,h)\) is a quotient of the two positive moduli. Its modulus is one, giving \(c=1\) on every supported split pair, at all determinant valuations. [Split axiom and rational evaluation][datum] · [Place and determinant definitions][detroot]

### From split places to the global groups

For either unitary factor of rank \(n\ge2\), its derived group \(SU(V)\) is simply connected and absolutely almost simple, of type \(A_{n-1}\). There exists a split finite place \(v_0\). At that place \(SU(V)(F_{v_0})=\mathrm{SL}_n(F_{v_0})\) is noncompact. Strong approximation for simply connected almost simple groups away from \(v_0\) gives density of \(SU(V)(F)\) in \(SU(V)(\mathbb A_F^{v_0})\), including all the real factors. Since \(c\) is trivial on \(SU(V)(F_{v_0})\), rational triviality kills its restriction off \(v_0\) on this dense subgroup and hence everywhere. This applies also to the definite groups in the tower. At rank one the derived group is trivial. [Kneser][kneser] · [Platonov][platonov] · [Rapinchuk, Theorem 2.3][rapinchuk]

For \(n>0\), split off a nondegenerate rational \(E\)-line in \(V\). Acting on that line and by identity on its orthogonal complement gives a rational section of the determinant onto \(U(1)=T^1=\operatorname{Res}_{E/F}^1\mathbb G_m\). Thus, after the derived group argument, \(c\) is determined by a continuous character on \(T^1(\mathbb A_F)\), trivial on \(T^1(F)\) and on every split local group. Finite-support elements are dense in the restricted product of the split local groups, so the whole split product is in its kernel. At nonsplit finite places the norm-one torus is compact, since norms one are units. Its real factors are circles. A continuous circle-valued character of their compact product depends on finitely many coordinates: a small neighborhood of the identity on which the character lies in an arc containing no nontrivial subgroup contains the subgroup of all other coordinates, which must therefore be in the kernel. By local Hilbert 90 any norm-one element in a specified finite list of places, split or nonsplit, has a representative \(x_v/\bar x_v\). Weak approximation in \(E^\times\) approximates the \(x_v\)'s by a common rational element. Thus \(T^1(F)\) is dense in this finite product. Rational triviality now kills the remaining character. Apply this reasoning to each factor of the product of the unitary groups. Rank zero, if included in the general statement, has trivial group. This proves uniqueness. It uses weak approximation only on finite products of the torus. [Multiplicative Hilbert 90 and weak approximation, Lang][lang]

### The coherent action and its split normalization

We construct the comparison action using the unitary central extension of the symplectic group and its oscillator. The enlarged circle center accommodates individual unitary splittings which are not splittings of the metaplectic double cover. Use the tensor realization \(T\otimes_E S^\vee\), with the pairing scaled by \(\xi_0\) on one Hermitian factor to give (1), and use the \(\psi\) of Section 2. In a convention with half-trace symplectic form, rescale the skew-Hermitian form so the Weyl product is exactly that of (1). The usual local splittings of Kudla are parametrized by characters with the opposite-rank restriction to \(F_v^\times\). Use \(\chi_T\) on \(U(S^\vee)\), \(\chi_S\) on \(U(T)\), with the twist convention that replacing a splitting character \(\kappa(x)\) by \(\kappa(x)\nu(x/\bar x)\) changes the first lift by \(\nu(\det)\). The map \(U(S)\to U(S^\vee)\) takes \(g\) to \((g^{-1})^t\).

In positive ranks take the coherent global product of these local splittings with the prescribed global Hecke characters, using the classical global construction in Harris–Li–Sun, §1.2 and Appendix B. At almost all places the normalized lattice vector is fixed by the integral compact subgroups, giving the restricted tensor product. The global lift is unitary and acts continuously on the Schwartz–Bruhat space. On rational pairs it agrees with the rational splitting in the sense of the Weil theta distribution: the rational Bruhat factors and local Weil indices satisfy the product formula, and the splitting characters are trivial on \(E^\times\). In the global construction this is precisely the invariance of the rational summation functional under the rational pair. One may vary the two global splitting characters independently by quotient characters trivial on \(\mathbb A_F^\times\); Hilbert 90 descends each such character by \(x\mapsto x/\bar x\), so the corresponding unitary determinant twist is rationally trivial. The norm-one map on ideles is an open quotient map, by the open mapping theorem for sigma-compact locally compact groups and the unit lifts at almost all places described in Section 6. Thus its descended characters are continuous. This implements every allowed pair, including independent splitting characters in equal positive ranks, starting with a coherent pair of the specified parities. These are the coherent splitting and automorphy assertions of the adelic theta construction. [Kudla][kudla] · [Harris–Kudla–Sweet][hks] · [Harris–Li–Sun, §§1.1–1.2 and Appendix B][hls] · [Weil][weil]

We spell out the split convention to determine the inverse in (6). For a local split algebra \(k_0\times k_0\), consider first the positive geometric pullback in its first-half position model. For a unitary factor this lift has trivial splitting character in the doubling definition of Harris–Li–Sun, Appendix B.2. Indeed double a Hermitian space \(V\) by \(V^{-}\) and choose a free hyperbolic decomposition \(D\oplus D'\) over the split algebra. The geometric action on doubled first-half positions restricts on the block-diagonal pair to the product of the geometric actions. The Levi preserving \(D,D'\) also preserves the split first-half decomposition. The partial Fourier transform that exchanges the \(D\)-position coordinates with their paired opposite-half modulation coordinates puts the geometric Levi action in the free-polarization model. Fourier conjugation of a linear pullback introduces the inverse transpose and reciprocal positive square-root determinant, with phase one. Hence the scalar character on the free Levi, whose determinants run over the split algebra's units, is trivial. The definition by doubling now gives the trivial character for the original geometric action. This argument uses a free polarization for the defining Kudla character and permits a single primitive half for the position chart. The twist law and \(x=(d,1)\), \(x/\bar x=(d,d^{-1})\), give scalar \(\kappa(d,1)\) on a factor with chosen-half determinant \(d\). On the dual source determinant there is inversion. Thus in the local position coordinates of (1) the action is exactly
\[
 (\omega_v(g,h)\phi)(X)=
 \chi_{T,e}(\det g_e)^{-1}\chi_{S,e}(\det h_e)\,
 |\det g_e|_v^{\dim_E T/2}|\det h_e|_v^{-\dim_E S/2}
 \phi(h_e^{-1}Xg_e).                                         \tag{7}
\]
In fact the geometric part is the pullback by \(A_e^{-1}\) times \(|\det_{F_v} A_e|_v^{-1/2}\), as required for a unitary operator satisfying (1). To pass to \(\bar e\)-positions take the self-dual Fourier transform with kernel \(\psi(\langle X,Y\rangle)\) for the cross-pairing \(\langle X,Y\rangle=B(X,Y)\). It sends translation by \(X_0\) to multiplication by \(\psi(-\langle X_0,Y\rangle)\) and modulation by \(Y_0\) to translation by \(Y_0\). The opposite-half pairing is \(-\langle X,Y\rangle\) with the arguments reversed. Substituting \(X=A_e X'\) in the Fourier integral shows that the positive geometric action becomes \(|\det A_e|^{1/2}\widehat\phi(A_e^{\,t}Y)\), with transpose taken for the cross-pairing. This is the required inverse pullback on the dual positions. The modulus is reciprocal. The phase is unchanged because both the half determinant and the local character are inverted by switching halves, using \(\chi_{i,\bar e}(d)=\chi_{i,e}(d)^{-1}\). This local Fourier comparison introduces no additional phase. [Harris–Li–Sun, Appendix B.2][hls] · [Kudla, *Notes on the local theta correspondence*, §I.2, Lemma 2.4][kudla-notes]

To check the universal algebraic functional condition in (6), the coinvariants of \(\mathcal S(eW_v)\) under opposite-half modulations are exactly evaluation at zero. A function in the kernel vanishes near zero. Each point of its compact support admits an opposite-half element with nontrivial character. Cover its support by finitely many compact open cells on which the corresponding modulation minus one is a nonzero constant. Partition the function on those cells and divide by the constant on each cell to write the function as a sum of modulation differences. The same argument on finite sums of pure tensors gives coinvariants \(\mathcal S^v\), by local evaluation in the \(eW_v\) factor. All algebraic functionals in (6) restrict through this quotient. The map (7) multiplies the evaluation by precisely its displayed phase and positive modulus, independent of the functional. This proves (6) with its exact quantifier. Transport by (2) verifies the other axioms by Weyl covariance, continuity of rational summation on Schwartz space, rational invariance of (5), and (4). An ambient monoid homomorphism on all functions can be obtained by extending by the identity on a chosen algebraic complement to the theta subspace. Thus existence and uniqueness on the actual theta space follow without imposing a global character normalization at unmarked places in addition to (6).

For any finite set of selected split places the same local model argument iterates. The global Schwartz space factors algebraically as the tensor product of their local position spaces and the complementary Schwartz space: at finite level a compact finite support is covered by finitely many cosets of a product of compact open subgroups, whose indicator functions factor. Each change of local polarization acts on its own tensor factor. The simultaneous modulation coinvariants can be computed by quotienting one factor at a time, giving the complementary Schwartz space by evaluation at zero at every selected place. Supported actions at the different places commute and their factors (7) multiply. In particular a sum of several split idempotents requires this argument; the split axiom itself applies to a single primitive half of one place.

The zero-dimensional case also has an explicit normalization. If \(\dim T=0\), the theta space is \(\mathbb C\) and \(\chi_T\) is trivial on \(\mathbb A_F^\times\). Let \(\nu_{\chi_T}\) be its norm-one descent \(\nu_{\chi_T}(x/\bar x)=\chi_T(x)\). Define \(\omega(g,1)v=\nu_{\chi_T}(\det g)^{-1}v\). If \(\dim S=0\), define \(\omega(1,h)v=\nu_{\chi_S}(\det h)v\), and if both ranks vanish use the identity. These are continuous unitary actions, trivial on rational pairs by rational Hilbert 90. The Heisenberg space is zero and all linear functionals are invariant. Formula (6) holds with positive scalar one by the split determinant-root calculation. This proves existence in the zero-rank cases too, and the uniqueness proof applies without change. The character of the zero-dimensional partner is allowed to be nontrivial.

The full datum has extra inert-lattice and real differential conditions. They have separate statements in [the pinned full datum][full]. The equality just proved applies to the original action on all theta vectors, and transfers verified formulas there. For the present paper it suffices to use the fitted real maps and measures, and the real calculation for the normalized physical realization in the public real quotient paper. For clarity, its real normalization is compatible with (1): on a signed real position line with product of the two signature signs \(+1\), write \(B(1,i)=2c\), \(c>0\), and \(C=4\pi c\). The derived translations are \(\partial_x,-iCx\). The vacuum is \(\exp(-Cx^2/2)\), and the normalized creation operator is \((\partial_x-Cx)/\sqrt{2C}\). The rotation differential \(i(-C^{-1}\partial_x^2+Cx^2)/2\) has eigenvalue \(i/2\) on the vacuum and the creator adds \(i\). For a negative product of signs the circle weights reverse. The pinned creation factor \(2\sqrt{2\pi|\xi_0|}\) is \(\sqrt{2C}\). The tensor action on the source is contragredient, so the added determinant differential for the character exponents \(\alpha_S,\alpha_T\) is \(\alpha_S\operatorname{tr}X_T-\alpha_T\operatorname{tr}X_S\). This agrees with the physical signed model in the predecessor. [Creation definitions][creation] · [Full real hypothesis][full] · [Public real quotient, §§2–3][real-paper]

## 4. The lattice and the common prescribed vacuum

Let \(\mathcal O=O_E\). Use \(L_S,L_T\) for the actual full integral lattices of a pair. The frame hypotheses identify their completions with free modules in the finite frames \(\beta_S,\beta_T\). Their Hermitian duals equal the original lattices. The lattice in (1) is the source's \(\mathrm{latO}\), whose additive generators are the tensors \(a\,t\bar s^tJ_S\) multiplied by finite \(\widehat O_F\) with zero infinite part, for \(s\in L_S,t\in L_T,a\in\mathfrak a=\mathtt{AA}\). Thus it is exactly
\[
 \mathcal L=0_\infty\times
       \prod_{\mathfrak p}\mathfrak a_{\mathfrak p}
             \operatorname{Hom}_{O_{E_{\mathfrak p}}}
                   (L_{S,\mathfrak p},L_{T,\mathfrak p}).
                                                               \tag{8}
\]
Indeed the rows \(\bar s^tJ_S\) generate the full integral module dual, by Hermitian self-duality. The tensor identity for the Hom of finite projective modules over the Dedekind ring gives the rational integral assertion. Completion commutes with the finite projective presentations of these lattices and the fixed fractional ideal. Likewise the subring generated by the integral pure tensors is exactly the image of \(O_E\otimes_{O_F}\widehat O_F\), which is \(\prod_{\mathfrak p}O_{E_{\mathfrak p}}\). The additive spans are finite sums of generators and need no further closure. In particular the finite reduction in the source is ordinary reduction at the indicated prime. In the frame the Hom is the integral matrix ring of the stated rectangular size, and adjoint takes Hom to the reversed Hom. [Integral lattice and vacuum definitions][vacuum] · [Finite frame][frame] · [Integral tensor and reduction][integral]

The absolute codifferent is essential. Write \(C_0=\mathtt{ccE}\), \(n=\operatorname{absNorm}(\mathtt{ccK})\), \(b=\mathtt{𝔟}\), and \(s_d=\sqrt{-d}\). The host conditions give
\[
 \xi_0=-1/(ns_d),\qquad
 \mathfrak a=C_0 b^{-1},\qquad b\bar b=\mathfrak D_{E/K}.
\]
The coprimality of \(b,\bar b\) is part of the ideal data. Since the quadratic discriminant is \(-d\), the different of \(K/\mathbb Q\) is \((s_d)\), and the ideal norm identity gives \(C_0\bar C_0=nO_E\). By transitivity of the different,
\[
             (\xi_0)\mathfrak a\bar{\mathfrak a}
                     =\mathfrak D_{E/\mathbb Q}^{-1}.           \tag{9}
\]
Thus finite trace duality for (1) pairs the Hermitian Hom lattice perfectly with its opposite. At split places the local absolute different can be nontrivial even though the relative different of \(E/F\) is trivial there. [Host ideal definitions][ideal] · [Host quadratic field conditions][host]

The physical vacuum \(f_0\) at each edge obeys the lattice invariance under \(2\mathcal L\) and under the individual split halves of \(\mathcal L\), the real annihilation equations, and squared quotient norm one. Its nonzero magnitude is specified, and its unit phase is part of the stored vector choice. The vacuum fields \(\mathrm{vac}(j),\mathrm{vacX},\mathrm{vacP}(i)\) have no tuple argument. In the Schrödinger model these conditions give a single finite-infinite vacuum line. At an odd finite place \(2\mathcal L=\mathcal L\) locally and the lattice is self-dual for the commutator; its invariant space is one-dimensional. One proof uses a finite-place lattice model: the self-dual \(L\) with \(\psi(B(L,L)/2)=1\) has a nonzero invariant vector given by the characteristic function of \(L\) in the induced Heisenberg model, and invariance forces support on \(L^\perp=L\) and constancy there up to its fixed cocycle. Equivalently the multiplicity of the trivial \(L\)-character is one by Fourier duality. At a split place use the two halves separately: the modulation invariance forces support on the position lattice and translation invariance makes the restriction constant. This includes dyadic places without requiring \(\psi(B(L,L)/2)=1\) on the full lattice. In the ordinary host \(E/F\) is split at the places above 2, since conjugation is nontrivial on the imaginary quadratic subfield that splits there. At infinity the annihilation equations in each compatible Gaussian line have a one-dimensional solution space, obtained by integrating the first order equations in orthonormal coordinates. Combining the local conditions with the restricted tensor product of the oscillator gives one global line. The prescribed \(f_0\) is its normalized vector, with its actual phase.

We will use a stronger direct existence statement for the particular place-model inputs. Suppose a finite set of split places has selected halves \(h\), with no conjugate pair selected twice. Write \(A=\mathcal L\cap W_h\) for the selected position lattice. Change the rational position model locally at just these places and factor the Schwartz space as the selected-position space times its complementary factors. The half-lattice invariances and (9) imply \(\mathcal Z^{-1} f_0=1_A\otimes v^h\) in these coordinates, for a unique complementary vector \(v^h\); tensor identifications and the map \(\mathcal Z\) here include the local polarization intertwiners. This follows also for a sum of pure tensors by separating a basis of the complementary functions and applying the finite translation and modulation conditions to each coefficient. Consequently
\[
       \Phi\longmapsto \mathcal Z(\Phi\otimes v^h)
                                                               \tag{10}
\]
on the selected Schwartz–Bruhat space is a linear place model with the required translation, modulation and indicator normalization. If the ambient domain of the source is all functions on \(WO\), extend from the zero-extended selected Schwartz–Bruhat subspace by any linear complement. The required laws involve only Schwartz–Bruhat inputs on the half and their translates and modulates, so the extension satisfies every such law. For the empty selection use the scalar functions on \(\{0\}\).

The specified \(\mathrm{IsThetaAt}\) itself states existence **and** that every such map takes the specified \(\Phi\) to the given theta vector. The construction (10) supplies existence from the stipulated vacuum and lattice conditions. The finite expansion below gives uniqueness on the entire selected Schwartz–Bruhat space, hence gives the specified value on the actual datum directly. A vacuum may also be constructed by the invariant local lines and global normalization just described, but the expansion uses the actual stored vector. [Vacuum and place-model predicates][vacuum] · [Actual datum predicates][vec]

### The chart metric, vacuum projection and compatible enlargements

Write \(M_h\) for the chart (10), and \(dX\) for a Haar measure on the selected position space \(W_h\), using the complementary measure in the unitary polarization identification of (4). The annihilator \(A^\perp=\{y\in W_{\bar h}:\psi(B(a,y))=1\ \forall a\in A\}\) is exactly the product of the opposite local lattices by (9). The pinned split lattice vacuum law holds at each individual selected place, including residue characteristic two. Products of those translations and modulations give the simultaneous fixed-space condition on the entire union of marked places. On the selected factor the fixed vectors for translations by \(A\) and modulations by \(A^\perp\) are exactly the line \(\mathbb C1_A\): the modulation condition and the double-annihilator identity force support on \(A\), and translation invariance forces constancy there. For Hilbert vectors the assertions are understood almost everywhere, or obtained directly by the averaging calculation below. The complementary factor is unrestricted by these particular invariances. Thus the simultaneous fixed subspace is \(1_A\otimes\mathcal H_{\rm out}^h\), where \(\mathcal H_{\rm out}^h\) is the complementary oscillator Hilbert space. Its smooth intersection consists of the corresponding Schwartz–Bruhat tensors. In particular \(v^h\) in (10) is a Schwartz–Bruhat vector.

The covolume-one quotient norm of the stipulated vacuum gives
\[
 \|f_0\|^2=\operatorname{vol}(A)\|v^h\|^2 .
\]
The unitary Zak map and tensor product pairing, with conjugation in the first slot, therefore give for all Schwartz–Bruhat tests
\[
 \boxed{\displaystyle
 \langle M_h\Phi,M_h\Psi\rangle
 =\frac{\|f_0\|^2}{\operatorname{vol}(A)}
                \int_{W_h}\overline{\Phi(X)}\Psi(X)\,dX .}       \tag{10a}
\]
In the prescribed quotient normalization \(\|f_0\|=1\). The ratio of the integral to \(\operatorname{vol}(A)\) is independent of the scale of \(dX\). This proves injectivity and an isometric extension from the \(L^2\) space with the indicated rescaled measure. Its closed image is the selected position Hilbert space tensored with the fixed line \(\mathbb C v^h\) in the complementary factor.

There is also a direct lattice projection in the physical theta Hilbert space. Average the operators \(H_aH_y\) over \(a\in A\) and \(y\in A^\perp\), with probability Haar on each. Within either half the Weyl cocycle is trivial, and the two half actions commute because their commutator is \(\psi(B(a,y))=1\). Hence the two individual averages are commuting orthogonal projections. In the selected position model the modulation average multiplies by \(1_A\), by compact character orthogonality and double-annihilator duality. The translation average then sends a function supported on \(A\) to its mean there times \(1_A\). In particular the resulting orthogonal projection \(\Pi_h\) satisfies
\[
 \Pi_h M_h\Phi
   =\frac{1}{\operatorname{vol}(A)}\int_A\Phi(X)\,dX\, f_0,
 \qquad
 \frac{\langle f_0,M_h\Phi\rangle}{\|f_0\|^2}
   =\frac{1}{\operatorname{vol}(A)}\int_A\Phi(X)\,dX.            \tag{10b}
\]
On the full Hilbert space this projection has image \(\mathcal Z(1_A\otimes\mathcal H_{\rm out}^h)\). Its restriction to the chart image is the rank-one vacuum projection. For individual dyadic halves the averaging uses the separate translation and modulation laws. It never assumes that the combined displacement \(a+y\) fixes the vacuum, which could introduce a nontrivial half-pairing phase.

Suppose the selected set of places \(\mathcal J\) is enlarged to \(\mathcal J'\), keeping the polarization on the common factors. Denote the chart lattices by \(A_{\mathcal J}, A_{\mathcal J'}\) and the additional product lattice by \(A_{\rm add}\). Using one tensor model for the larger set and the same vacuum, its complementary factorization implies
\[
\begin{split}
 v^{\mathcal J}&=1_{A_{\rm add}}\otimes v^{\mathcal J'},\\
 M_{\mathcal J}(\Phi)&=M_{\mathcal J'}
                (\Phi\otimes 1_{A_{\rm add}}).
\end{split}                                                     \tag{10c}
\]
Indeed the first equality follows from \(1_{A_{\mathcal J}}\otimes v^{\mathcal J}=1_{A_{\mathcal J'}}\otimes v^{\mathcal J'}\) by evaluating on the nonzero indicator in the common factors. The equality of maps then follows by substitution into (10). Both sides of (10a) agree after enlargement, since the additional indicator contributes \(\operatorname{vol}(A_{\rm add})\) to both numerator and denominator. Two sets of marked places may consequently be compared in their union, completing each test with the prescribed lattice indicators at its additional places. The resulting mixed input inner product uses (10a) on that union, without arbitrary new phases or volume-one identifications of different fractional ideals. For the empty set the position space is the zero group with mass one. These comparisons allow arbitrary correlations of the test values across the selected primes. If two tests choose different halves at a common place, first use the unitary local Fourier identification of Section 3 in the common polarization. The Fourier transform of the indicator of \(A\) is \(\operatorname{vol}(A)1_{A^\perp}\) with dual Haar, so its scalar is accounted for by the complementary normalization in (10). The reference and serving forward vectors select consistent halves at their common marked primes, as do two adjoint vectors on their own opposite-half charts.

## 5. Exact finite Fourier synthesis

Let \(S,T\) have dimensions \(a,b\) on the edge currently considered. The selected sum of idempotents for the old and serving primes is \(e=\sum_{\mathfrak p}e_{\mathfrak p}\), with \(e\bar e=0\). Each \(e_{\mathfrak p}\) is supported on the one split factor corresponding to \(\mathfrak p\): the definition tests nonintegrality of \(e_{\mathfrak p}/x\) for nonzero rational integral \(x\), which in the product of local fields selects exactly the prime dividing \(x\). Distinct selected primes consequently give orthogonal idempotents, supported at finitely many base places. The opposite sum is \(\bar e\). The actual \(vY,vX\) select \(h=e\); the actual \(vP\) selects \(h=\bar e\). In the first chart put \(U=\beta_T^{-1}X\beta_S\) at \(\mathfrak p\). On the opposite half use \(U=\beta_S^{-1}X^\dagger\beta_T\) at the original prime \(\mathfrak p\). This is the inverse-adjoint chart in the sense that to lift a coordinate back one inverts the chart, including conjugation of the prime. These are the source's forward and adjoint frame maps. [Idempotent definitions][idem] · [Actual chart and section definitions][vec]

For a forward datum the function in the chart is \(1_{\mathcal D}\Omega_G\Omega_Q\), with
\[
\begin{split}
\Omega_G &= 1_{\mathcal I_G}\,
       \chi_{\rm head}((A_{\mathfrak p,00})_{\mathfrak p\in\mathcal P_g})
       \prod_{\mathfrak p\in\mathcal P_g}
          \left(\prod_{c=1}^{\ell}\chi_c(\det A_{\mathfrak p,cc})\right)
          \gamma_{\mathfrak p}(\det A_{\mathfrak p})^{-1},\\
\Omega_Q &= 1_{\mathcal I_Q}
      \prod_{\mathfrak p\in\mathcal Q_a}\xi_{a,\mathfrak p}
                         (\det U_{\mathfrak p,[r],[r]}).
\end{split}
\]
Here \(\mathcal D=\prod O_{E_{\mathfrak p}}^{b\times a}\) is the framed integral support, all tests within \(\Omega_G,\Omega_Q\) are on reductions, \(A_{\mathfrak p}\) is the leading \(a\)-square, and \(\gamma_{\mathfrak p}\) is the edge character \(\chi(j+1)\) in the descending word. The old incidence set \(\mathcal I_G\) requires zero below the leading \(a\) rows, invertibility of \(A_{\mathfrak p}\), block upper triangularity in the \((r,t,\ldots,t)\) partition, and membership of the joint head in its specified subgroup. The head character is any given character of that joint subgroup and need not factor across primes. The serving incidence \(\mathcal I_Q\) requires zero below the first \(r\) rows in the first \(r\) columns and invertibility of the leading \(r\)-square. All other columns at a serving prime are unrestricted within the framed integral support. For the stored descent the joint head subgroup is the identity (\(\mathrm{triv}\)), and \(\ell=j\) on edge \(j\), including \(j=m-1\).

For the adjoint datum \(\mathcal D=\prod O_{E_{\mathfrak p}}^{a\times b}\); on the reduction in this chart the old mask is the identity leading \(b\)-square with zero below it, and the serving mask is zero below the leading \(b\)-square in its first \(b\) columns, invertible leading \(b\)-square, weighted by \(\xi_{a,\mathfrak p}(\det U_{\mathfrak p,[b],[b]})^{-1}\). This is \(\Omega_K\Omega_Q\) with rank \(\dim_E T=b\) and exponent \(-1\). In particular the sign in this mask is stipulated by the adjoint predicate, independently of the conjugation of a coefficient place. In both cases the functions are zero outside the selected half and outside the integral support. The empty product gives the function of value one on the zero half. A required positive-rank invertible top block forces zero at the origin, but the Fourier method below permits a zero datum or an arbitrary zero value there.

Fix a uniformizer \(\pi_{\mathfrak p}\), residue cardinality \(q_{\mathfrak p}\) and integer valuation at each selected prime. Denote the rectangular integral matrix module of the selected chart by \(D_{\mathfrak p}\) and its trace-dual rectangular module (opposite shape) by \(D_{\mathfrak p}^\vee\), both of rank \(ab\). The lattice \(A=\mathcal L\cap W_h\) has chart
\[
 A=\prod A_{\mathfrak p},\quad A_{\mathfrak p}=\pi_{\mathfrak p}^{s_{\mathfrak p}}D_{\mathfrak p},
 \qquad
 s_{\mathfrak p}=\begin{cases}
   \operatorname{ord}_{\mathfrak p}\mathfrak a &\text{forward},\\
   \operatorname{ord}_{\mathfrak p}\bar{\mathfrak a}&\text{adjoint}.
 \end{cases}
\]
For a forward position \(X\) with coordinate \(U\), an opposite-half \(Y\) with adjoint coordinate \(V\), cyclic invariance of trace cancels the frame matrices and
\[
        \psi(B(X,Y))=\psi_v(\xi_{0,\mathfrak p}\operatorname{tr}(VU)).
                                                               \tag{11}
\]
For the adjoint position \(X\) with coordinate \(U\), take the forward coordinate \(V\) of \(Y\). The character is then \(\psi_v(-\xi_{0,\mathfrak p}\operatorname{tr}(UV))\) by alternation. There is no factor of two in these commutator characters. Let \(\delta_{\mathfrak p}=\operatorname{ord}_{\mathfrak p}\mathfrak D_{E/\mathbb Q}\) and \(\ell_{\mathfrak p}=\operatorname{ord}_{\mathfrak p}\xi_0\). Testing the entries against their transposed counterparts gives the annihilator of \(\pi_{\mathfrak p}^{u}D_{\mathfrak p}\) as \(\pi_{\mathfrak p}^{-\delta_{\mathfrak p}-\ell_{\mathfrak p}-u}D_{\mathfrak p}^\vee\) in either chart. For \(u=s_{\mathfrak p}\) this equals the opposite lattice by (9).

The integral support \(\mathcal D=\prod D_{\mathfrak p}\) may contain several cosets of \(A\), or may be a proper subset of \(A\). All masks are constant modulo \(J=\prod\pi_{\mathfrak p}D_{\mathfrak p}\). The literal \(\mathrm{IsSBHalf}\) requires support in the selected half, and some positive integer \(k\) with \(k\) times the selected lattice a period and \(k\) times the support inside the lattice. We can take \(k\) of sufficiently high rational-prime valuation so that \(\operatorname{ord}_{\mathfrak p}k\ge\max(0,s_{\mathfrak p},1-s_{\mathfrak p})\) for all the selected primes. Then \(kA\subseteq J\) and \(k\mathcal D\subseteq A\). At each rational prime choose the maximum of the necessary integral ceilings after dividing by the local ramification indices. The zero extension is invariant even when the argument lies outside the half, since adding an element in the half preserves this condition. Hence the required \(\mathrm{IsSBHalf}\) property holds for the actual support. This step accounts for fractional ideal exponents, including negative ones.

Put \(C'=A\cap J=\prod\pi_{\mathfrak p}^{m_{\mathfrak p}}D_{\mathfrak p}\), \(m_{\mathfrak p}=\max(s_{\mathfrak p},1)\), and choose the following finite sets of representatives, lifted to physical coordinates in the indicated halves:
\[
\begin{split}
 \mathcal R&=\mathcal D/(\mathcal D\cap A),\\
 \mathcal U&=A/C',\qquad
 \mathcal Y=(C')^\perp/A^\perp,\\
 N_A&=|A/C'|=\prod_{\mathfrak p}q_{\mathfrak p}^{ab(m_{\mathfrak p}-s_{\mathfrak p})}.
\end{split}
\]
In this notation a quotient denotes a choice of representatives when used as an indexing set. For \(\mathcal R\) use representatives in \(\mathcal D\). Formula (11) identifies \(\mathcal Y\) bijectively with the characters of \(A/C'\) by trace annihilators, since \((C')^\perp\) has exponents \(-\delta_{\mathfrak p}-\ell_{\mathfrak p}-m_{\mathfrak p}\) and the quotient has cardinality \(N_A\). Put
\[
 a_{r',y}=\frac1{N_A}\sum_{u\in\mathcal U}
         \Phi(r'+u)\psi(-B(u,y)).
\]
For any specified datum from above, finite Fourier inversion on each entire translated coset \(r'+A\) gives
\[
 \Phi(w)=\sum_{r'\in\mathcal R,\ y\in\mathcal Y}
      a_{r',y}\psi(B(w-r',y))1_A(w-r').
\]
Indeed for \(w=r'+u_0\) the sum over \(y\) gives \(N_A\) if \(u-u_0\in C'\) and zero otherwise, by character orthogonality. At all other points all indicators vanish. When \(A\) strictly contains the integral support at a prime, the evaluation \(\Phi(r'+u)\) in this formula must keep its prescribed zeros. When the integral support contains several cosets, all of them must be summed. For the dyadic case use the same absolute trace pairing and the actual local uniformizer; rational 2 may have higher valuation. In particular the half-phase below may be nontrivial even when the full commutator phase is integral.

Each indicator, translated indicator and modulated translated indicator used here satisfies the scaled support and period conditions (enlarge \(k\) to clear \(r'\) in \(A\) and to put \(kA\) inside \(C'\)). Applying the place model laws gives \(\psi(-B(r',y))H_yH_{-r'}f_0\) on the centered translated character summand. From (1) the product scalar is \(\psi(B(y,-r')/2)=\psi(B(r',y)/2)\). Thus the physical vector is the following exact finite linear combination:
\[
 \boxed{\displaystyle
 f=\sum_{r'\in\mathcal R,\ y\in\mathcal Y}
       a_{r',y}\,\psi(-B(r',y)/2)\,H_{y-r'} f_0 .}                \tag{12}
\]
All the displacements are finite-only adeles. This proof applies to every place model in the existence predicate. In particular a model built by (10) produces exactly the same vector, including all its zero values, and that vector is a theta function by the Heisenberg and vector laws. The scalar normalizing the indicator is literally one in the actual predicates. The denominator is the cardinality \(N_A\) in the finite Fourier inverse. For the empty set the formula has just the zero displacements with coefficient one.

The same argument proves uniqueness for every test satisfying the literal \(\mathrm{IsSBHalf}\) predicate. Given its support bound and period integer \(k>0\), its support lies in the compact open lattice \(k^{-1}A\), and its period contains \(kA\subseteq A\). In particular it is a Schwartz–Bruhat function on the half. Choose coset representatives for \(k^{-1}A/A\), and use the finite dual of \(A/kA\) in (12) with \(C'=kA\). Conversely every compactly supported locally constant test on the half has a bound and a period of this shape, since the selected set is finite. The expansions are therefore valid on exactly the selected Schwartz–Bruhat domain, and every ambient model satisfying the laws agrees there with (10). In addition (10a) makes the centered modulated indicators in this finite expansion orthogonal, with squared norm \(\|f_0\|^2\) for each physical image: distinct cosets have disjoint support, and distinct characters on one coset have zero mixed integral over \(A\). Thus, for two tests expressed on a common set of cosets and a common period subgroup, their inner product is \(\|f_0\|^2\sum_{r',y}\overline{a_{r',y}(\Phi)}a_{r',y}(\Psi)\). The unit Weyl phases in (12) cancel in this Gram calculation.

Let \(P\) now denote a real polynomial, and write \(P(\mathbf a^+)\) for the prescribed creation operator in the original frames. Since real and finite Heisenberg operators commute, so do the real derivatives and finite displacements. The actual created section is therefore
\[
 \mathrm{pt}_{a,j}(P)=
      \sum_{r',y}a_{r',y}\psi(-B(r',y)/2)
                    H_{y-r'}P(\mathbf a^+) f_{0,j}.              \tag{13}
\]
The same holds for the adjoint section with its own polynomial creation and vacuum. Every summand belongs to the theta space. Equations (10)–(13) prove the existence and normalization on the used vectors. They are identities of functions before periodization or integration. In particular the coherent action of Section 3 can evaluate them without independently selecting phases or rescaling the rational theta functional. All variation with the tuple in (13) is in the finite masks and their Fourier coefficients and displacements.

### Input Gram at a new serving mark

Fix a single actual edge and compare its reference and serving tests \(\Phi_0,\Phi_s\) in their common enlarged chart, as in (10c). Let \(\mathfrak p_*\) be a split prime in the serving markings absent from the reference markings and distinct from all old primes, with \(\xi_{s,\mathfrak p_*}\) nontrivial on the residue unit group. At that prime the reference completed test has the local factor \(1_{A_*}\). Write \(D_*\) for the full framed integral rectangular matrix module at the selected half, \(A_*=\pi_*^{s_*}D_*\) for the actual vacuum lattice, and \(r_*>0\) for the size of the leading square of the serving test. On a forward edge \(r_*=r\); on an adjoint edge \(r_*=\dim_E T\) in the adjoint chart. The local serving factor is
\[
  \phi_*(X)=1_{D_*}(X)\,
       1_{\{\operatorname{LowZero}_{r_*}(\bar X),\
                  \det\bar X_{[r_*],[r_*]}\ne0\}}\,
         \xi_{s,\mathfrak p_*}
                 (\det\bar X_{[r_*],[r_*]})^{\epsilon},
 \qquad \epsilon=+1\ \text{(forward)},\quad -1\ \text{(adjoint)} .
\]
Here bars on matrix entries denote reduction modulo \(\pi_*\). All other factors of the serving section are independent of \(X_*\), by the separate \(\omega_Q\) product over serving places and the disjointness from \(\mathcal P_g\). In particular the joint old head character may couple old slots arbitrarily, without affecting this separation. The reference has no test at this slot other than its completed vacuum indicator. Thus the mixed integral in (10a) factors at this slot, with local factor
\[
                    I_*=\int_{A_*}\phi_*(X)\,dX .                \tag{13a}
\]
If \(s_*>0\), every entry on \(A_*\cap D_*\) reduces to zero. As \(r_*>0\) the required head is singular there, and \(I_*=0\) by disjointness of supports. If \(s_*\le0\), the integral is over \(D_*\), with the displayed mask. Choose a residue unit \(u\) for which \(\xi_{s,\mathfrak p_*}(u)\ne1\) and lift it to a unit of the local ring. Multiplication of the first leading row by this lift is a bijection of \(D_*\) preserving additive Haar, the lower-zero gate, and invertibility of the leading square. It multiplies \(\phi_*\) by \(\xi_{s,\mathfrak p_*}(u)^\epsilon\). Hence \(I_*=\xi_{s,\mathfrak p_*}(u)^\epsilon I_*\), proving \(I_*=0\). This argument is unchanged at a split dyadic place with a nontrivial residue character, and no multiplication by a rational integer in place of the local uniformizer is involved. For both signs, the whole mixed input pairing consequently satisfies
\[
             \boxed{\displaystyle
                   \langle v_0,v_s\rangle=0 .}                  \tag{13b}
\]
It uses the actual vacuum normalization, including the case of a nonintegral fractional ideal exponent; dividing by the volume of a lattice of nonunit size does not affect the zero.

The same zero holds for \(\langle\mathrm{pt}_0(P),\mathrm{pt}_s(Q)\rangle\) for any two specified real polynomial creations \(P,Q\) on that edge. In the union position model they act only on the complementary real factor of (10); hence the local integral (13a) is unchanged, while the complementary pairing becomes the pairing of the two created complementary vectors. Applying the same unitary reference action to both inputs also preserves this zero. Coefficient-place conjugation sends (10a) to its conjugate when prescribed and leaves (13b) zero.

This input Gram is in the Heisenberg representation on the additive theta quotient with its covolume-one metric. The signed output Gram of the descending period is a pairing on a different automorphic Hilbert space, involving the rational theta functional, two separate chains of kernels and their original terminal coefficients and projected bottom variables. The input orthogonality imposes no general orthogonality on those outputs: the integrated descent need not be an isometry, and the reference-action tests on the two branches are evaluated at independent upper variables. The later weighting and central selection refer to those actual output pairings; their nonvanishing still requires the specified period calculation.

### Compact phase on the marked primes

For later use there is a direct test of the original level characters at the marked primes. In an old forward chart, let \(u,v\) be the two unitary compact matrices in the selected half, preserving the reduced flags. Write \(v_h\) for the leading square of the larger flag and \(u_{00},v_{00}\) for the joint heads, over all old primes. On a supported residue with leading block \(A\) the pullback in (7) has leading block \(v_h^{-1}Au\). In particular its old head gate is \(v_{00}^{-1}A_{00}u_{00}\) in the prescribed joint subgroup. In full generality this is the gate and its character must be evaluated there, with zero value outside it. If both heads lie in that subgroup, membership is equivalent to the old gate and the character ratio is \(\chi_{\rm head}(u_{00})/\chi_{\rm head}(v_{00})\). If both heads are equal, in the identity-head case membership is again equivalent. Arbitrary unmatched heads move the gate by the indicated double translation.

At an old place the two splitting characters on compact half determinants are \(\gamma_{\mathfrak p}^{-1}\), where \(\gamma=\chi(j+1)\). In (7) these cancel the full-leading-block determinant factors of the old mask, except for the factor \(\gamma_{\mathfrak p}(\det v_{\mathrm{last}})^{-1}\). Including the other block characters leaves the ratio of the full native source character to the native target character. More explicitly, with \(C_j(u)=\prod_{\mathfrak p,c=1}^j\chi_c(\det u_{\mathfrak p,cc})\) and with matched head data, the ratio is \(C_j(u)C_{j+1}(v)^{-1}\) times the head ratio just given. This calculation applies jointly across all old primes.

At a selected serving place the two splitting characters on units are \(\xi_{a,\mathfrak p}\). The mask depends on the leading \(r\)-square, so its pullback factor is \(\xi_{a,\mathfrak p}(\det u_{00})/\xi_{a,\mathfrak p}(\det v_{00})\). The Weil phase then gives
\[
 \frac{\xi_{a,\mathfrak p}(\det u_{00})}{\xi_{a,\mathfrak p}(\det v_{00})}
 \frac{\xi_{a,\mathfrak p}(\det v)}{\xi_{a,\mathfrak p}(\det u)}
 =\xi_{a,\mathfrak p}(\det u_{11})^{-1}
                    \xi_{a,\mathfrak p}(\det v_{11}).              \tag{14}
\]
Here 11 is the trailing block and its empty determinant at the bottom is one. This is the original frame B character, which has inverse trailing determinant. For an adjoint chart the pullback of \(X^\dagger\) under \(X\mapsto h^{-1}Xg\) is \(g^{-1}X^\dagger h\), with the phases still those of (7), using determinants on opposite factors if positions are chosen there. The head gate in this chart is moved by \(u_h^{-1}A v\), with \(A\) the leading square of size \(\dim_E T\); the serving factor is the inverse character of that determinant. These follow directly from the isometry equations and the two explicit masks. In particular one cannot substitute a forward rank-\(r\) mask into the adjoint period. The separate frame A datum has its own inverse old block conventions and direct trailing determinant as specified by \(\mathrm{datY}\). [Original levels and frame conventions][level-actions] · [Residue functions][vec]

At unmarked finite split places the invariant half-lattice line and (7) give the trivial compact eigenvalue, since both characters are unramified on units. In the ordinary host at an odd nonsplit place the relative extension is unramified: inertia fixes at least one of the two imaginary quadratic fields of relatively prime discriminants, whereas CM conjugation acts on both. Here (9) is the absolute self-duality condition. For the unramified compact eigenvalue one can normalize the additive character to conductor zero by a local absolute base codifferent generator \(c_v\), replacing the skew form by \(2\xi_0 a_v\bar a_v/c_v\) times the Hermitian pairing on the unscaled lattice, where \(a_v\) generates the local ideal. This is a skew unit, and its half trace with \(\psi_v(c_v\,\cdot)\) is the original trace with \(\psi_v\). Pan's comparison of lattice and Kudla splittings gives the eigenvalue one on the special unitary lattice stabilizer and the same on a unit-line determinant section. In the latter calculation for \(z=x+\delta y\) of norm one with \(\delta^2=\Delta\) a nonsquare unit, when \(x\equiv1\) and \(z\ne1\) one has \(\operatorname{ord}(z-1)=\operatorname{ord}(y)\) from \((x-1)(x+1)=\Delta y^2\). The two scalar factors on a unit-line pair are each \((-1)^{\operatorname{ord}(y)}\) for the unramified odd-rank character. When \(x\not\equiv1\) both are one, including \(z=-1\), and the identity is normalized. Splitting unimodular Hermitian lattices into unit lines and taking the product gives the rank character result for both factors. Thus the unmarked compact phases of the physical realization are consistent with the native level laws, including the odd-rank unramified character with uniformizer value \(-1\). This uses the absolute-conductor conversion and odd residue characteristic. The split argument handles residue characteristic two. [Pan, §§3.3–3.6, equations (6.1.b)–(6.1.d)][pan] · [Public real quotient, §4][real-paper]

## 6. The simultaneous determinant twist

Return to the two forward descending towers. Put \(\mu_a(k)=\mu_{\mathrm{base}}(k)\xi_a\), the entrywise product specified by the source. On edge \(j=k-1\) the two characters are given by
\[
  (\chi_{S,a,j},\chi_{T,a,j})
     =\begin{cases}
       (\mu_a(k)\eta^{-1},\mu_a(k)),&k\text{ odd},\\
       (\mu_a(k),\mu_a(k)\eta^{-1}),&k\text{ even}.
       \end{cases}
\]
In particular both ratios, serving over reference, equal
\(\xi=\xi_s/\xi_0^{\mathrm{tuple}}\), where the superscript distinguishes the reference tuple character from the imaginary scalar of (1). The index of the terminal edge is \(k=m\). There is no alternating inverse between the ratios on adjacent edges. The reference tuple character is globally trivial: the character equality on dense local rational ideles and continuity give finite local triviality, hence triviality on the finite restricted product. Rational triviality and approximation at infinity give triviality at infinity. Likewise the finite-order hypothesis on the serving character passes to the realized idele character and it is trivial on the connected archimedean factors. The tuple conditions or the rank restrictions give \(\xi|_{\mathbb A_F^\times}=1\). At an old place \(\xi\) is unramified on units. [Tuple and parity definitions][step] · [Tuple realization and character restrictions][levels] · [Character comparison][chreq]

Define a continuous character of the adelic norm-one torus by
\[
 \lambda(z)=\xi(x)\quad(x/\bar x=z),\qquad b_i(g)=\lambda(\det_E g).
                                                               \tag{15}
\]
The adelic norm-one map is onto by local Hilbert 90, with integral lifts at almost every place. For integral norm-one units at an unramified place an integral unit lift is obtained by adjusting the valuation of any lift by a base uniformizer, and at split places use the first factor. Its kernel is \(\mathbb A_F^\times\), and it is open as in Section 3, so \(\lambda\) is well-defined and continuous. The same Hilbert 90 argument over \(E\) shows it is trivial on the rational torus. It is also trivial at infinity. For the selected split half a determinant \((d,d^{-1})\) has root \((d,1)\) and \(\lambda((d,d^{-1}))=\xi_e(d)\), in the pinned \(\mathrm{IsDetRoot}\) convention. A direct evaluation of \(\xi\) on \((d,d^{-1})\) would give a square. [Determinant roots][detroot]

Let \(b_{0,i}=1,\ b_{s,i}=b_i\). On every theta vector \(v\),
\[
 \boxed{\displaystyle
 \omega_{a,j}(g,h)v
       =b_{a,j}(g)^{-1}b_{a,j+1}(h)\,\omega_{0,j}(g,h)v .}        \tag{16}
\]
To prove this without choosing different local intertwining scalars, multiply the reference action by the displayed character. Its monoid law, covariance, continuity and preservation follow from those of the reference. It is unitary and rationally normalized since the factor is rationally trivial and unitary. On a supported split pair the changed phase in (6) is exactly the same factor by (15), valid for every invariant algebraic functional with the same positive \(r\). The modified action thus satisfies the serving datum. Uniqueness of Section 3 proves (16) globally on the original theta space. This also establishes the twist through nonsplit and unmarked integral group components.

Use the reference action on the section of the branch in question, with its given creation operators. For polynomial \(P\) put
\[
 L_{a,j}(g,h;P)
     =(\omega_{0,j}(g,h)\mathrm{pt}_{a,j}(P))(0).
\]
This is computable by (5) and (13). The native theta kernel \(K_{a,j}\) equals
\[
 K_{a,j}(g,h;P)=b_{a,j}(g)^{-1}b_{a,j+1}(h)L_{a,j}(g,h;P).
                                                               \tag{17}
\]
The sections still include their actual distinct finite masks. The twist does not change any real polynomial coefficient or the common fitted scalar of a real contraction. A local rectangular evaluation table for fixed sections is multiplied on its two indices by unitary diagonal factors, with the positive Jacobian in (7) unchanged. This preserves singular values in the same Euclidean measures. It leaves the two genuinely different Schwartz masks and source levels in the problem.

## 7. Ordered descent and both sharp bottom projections

Let \(D_i\) denote the fitted real modules in the physical right-action convention, with their positive invariant metrics. With a nonzero fitted polynomial contraction \(I_j\), let \(q_j\) denote its pair quotient. The public real quotient calculation identifies the source partner as \(D_{j+1}^{\vee}\) and the target as \(D_j\). In particular for each common unit compact-finite vector \(w_i\in D_i\) we can choose one polynomial \(P_j\) with
\[
       q_j(P_j)=w_j\otimes w_{j+1}^*,\qquad
       I_j(P_j,u)=w_j\langle w_{j+1},u\rangle .                  \tag{18}
\]
The surjection is required with the actual scalar of \(I_j\). The polynomial may have many monomials and may be a tensor over real places. Even for the ordered identity it suffices to have chosen tests whose contraction sends \(w_{j+1}\) to \(w_j\), or finite sums of such tests. The more precise pair quotient in (18) will be used in the compact average.

For a sharp coordinate vector \(e_k\), take the actual terminal input \(u_{a,k}=j_X(a)(\mathrm{cr.toR}(X.zs,\mathrm{true},a)e_k)\), and let \(f_a=(HX(a)).e(u_{a,k})\). More generally \(u_a\) can be any permitted terminal input. The original terminal scalar map, on a real argument \(u\in D_m\), is
\[
 \beta_a(h)(u)=\operatorname{pr}_X(\rho_X(h^{-1})f_a(h_f),u).
                                                               \tag{19}
\]
Use the specified finite-part projection of \(h_f\) and the actual coefficient embedding. The pairing \(\operatorname{pr}_X\) is complex bilinear. The invariance of the dual pairing gives \(\beta_a(hk)(u)=\beta_a(h)(\pi_m(k)u)\) for real \(k\). Its native finite right level character is the one on the column's original definite automorphic form space. The transported terminal coefficient is \(\widehat\beta_a(h)=b_{a,m}(h)\beta_a(h)\); it is still left rational invariant. The terminal coefficient is supplied by the same column \(f_a\), with its stabilizer action.

Write \(\nu_{a,i}\), \(1\le i\le m\), for the actual branch measures, with the innermost definite one \(\nu X(a)\). Set \([G_i]=G_i(F)\backslash G_i(\mathbb A_F)\). At a fixed \(x_0=g\), define the reference-action evaluation
\[
 V_a(g)=
   \int_{[G_1]}\cdots\int_{[G_m]}
     b_{a,m}(x_m)\beta_a(x_m)(w_m)
      \prod_{j=0}^{m-1} L_{a,j}(x_j,x_{j+1};P_j)
                     \,d\nu_{a,m}(x_m)\cdots d\nu_{a,1}(x_1).
                                                               \tag{20}
\]
The innermost integral is the terminal one. The unprojected physical descent is \(F_a^{\rm dn}(g)=b_{a,0}(g)^{-1}V_a(g)\). Indeed the source's \(\mathrm{liftInt}\) multiplies the native kernel by the source evaluation and integrates on the larger group. Its \(\mathrm{IsIo.eq}\) identifies this bilinear integral with the evaluation of the next descended map on the contraction. Iterating through \(\mathrm{ioX}\), then \(\mathrm{ioY}_{m-2},\ldots,\mathrm{ioY}_0\), gives the ordered integral with the product of native kernels. Substitution of (17) cancels \(b_{a,i}(x_i)\) against its inverse at every intermediate vertex, including \(m-1\). There is no conjugation at these bilinear steps. The two endpoint multipliers in (20) have modulus one, so they preserve the stipulated ordered absolute integrability. This also proves rational invariance on each quotient for the moved products. Free interchange of the variables uses the additional absolute Fubini hypothesis of Section 1. [Bilinear integral predicate][io] · [Original composition][bottom] · [Terminal coefficient definition][coef]

The original finite good projection \(E_0=\mathrm{e0}\) acts by the group algebra on the bottom variable at \(\mathrm{dat0}(\mathrm{triv})\). Let \(\kappa_\gamma\) be a lift of an element of the joint old head group, and \(\alpha_\gamma\) its idempotent coefficient at the physical coefficient embedding times \(\mathrm{levChi}(\mathrm{flagL}(\mathrm{dat0}(\mathrm{triv})),\kappa_\gamma)^{-1}\). Thus \(E_0=\sum_\gamma\alpha_\gamma R(\kappa_\gamma)\), where \(R(\kappa)F(g)=F(g\kappa)\); terms with no lift are zero as in the definition. At the rank-\(r\) bottom the full old flag lift character is trivial. In the split frames the head reduction is onto, by lifting invertible head matrices on the selected halves and taking their unitary opposite halves. One may use these old-supported compact lifts. The tuple ratio is unramified on their determinants. The projection is the same for the two native outputs, but the transported one on the stripped serving output is
\[
\begin{split}
 E_a^\flat&=M_{b_{a,0}} E_0 M_{b_{a,0}}^{-1},\\
 H_a&=E_a^\flat V_a,\qquad Y_a=E_0F_a^{\rm dn}=b_{a,0}^{-1}H_a,\\
 H_a(g)&=\sum_\gamma\alpha_\gamma b_{a,0}(\kappa_\gamma)^{-1}
                                  V_a(g\kappa_\gamma).
\end{split}                                                     \tag{21}
\]
Here \(M_b\) denotes multiplication by \(b\). With old-supported lifts \(b_{a,0}(\kappa_\gamma)=1\), while a general lift can require the explicit factor. The native functions obey the head-kernel level law and give independent lift choices in the projection. The stripped ones have the extra character \(b_{a,0}\) in their right law, accounted for in (21). A sharp level restriction on the column maps is the actual restriction of the fitted good part with \(\mathrm{levR}(\mathrm{true})\), not an insertion of an unnormalized averaging over serving primes. The bottom projector is also distinct from the normalization of the sharp metric. [Old group-algebra translates][ga] · [Level lift and action][level-actions] · [Bottom and sharp level data][bottom]

Because all physical bottom multiplicity maps are evaluated at the same unit real test, the fitted \(\mathrm{ipM}\) is the physical conjugate-first Petersson form
\[
      M_{ab}=\int_{[G_0]}\overline{Y_a(g)}Y_b(g)\,d\nu_0(g).
                                                               \tag{22}
\]
The original first projection and second projection both occur here. The underlying level \(\mathrm{dat0}(\mathrm{triv})\) and bottom Haar measure are common even at a serving prime. Its serving trailing block is empty, so the native level is full lattice compact there with trivial character. Let \(P_1=(F.\mathrm{lvl\ true}).P\). The original sharp metric scales by \(1/|P_1|\). Let \(\tau\) be the identity or complex conjugation according to \(\mathrm{twAt}\) at the distinguished coefficient place. Then for every pair of permitted columns the sharp entry is
\[
 \boxed{\displaystyle
 M_{ab}^{\rm sharp}=\frac1{|P_1|}
   \tau\left(
   \int_{[G_0]} b_{a,0}(g)b_{b,0}(g)^{-1}
                   \overline{H_a(g)}H_b(g)\,d\nu_0(g)
       \right).}                                               \tag{23}
\]
This uses the common measure and the specified physical \(\mathrm{models\_HE}\), \(\mathrm{chain\_Th}\) and multiplicity metric. The diagonal entries have weight one, the \(0s\) entry has \(b_0^{-1}\) (here \(b_0=\lambda\circ\det_{G_0}\)), and the \(s0\) entry has \(b_0\). The sharp reference Gram in the pinned coordinate definition is the reference-reference block.

For example, the entire bottom factor of the mixed double word, before interchanging any projection with an integral, is
\[
\begin{split}
 \mathcal B_{ab}(h,h')={}&
 \sum_{\gamma,\delta}\overline{\alpha_\gamma}\alpha_\delta
 \int_{[G_0]} b_{a,0}(g\kappa_\gamma)
              b_{b,0}(g\kappa_\delta)^{-1}\\
 &\qquad\cdot
  \overline{L_{a,0}(g\kappa_\gamma,h;P_0)}
          L_{b,0}(g\kappa_\delta,h';P_0)\,d\nu_0(g).
\end{split}                                                     \tag{24}
\]
Its two independent upper words use the corresponding \(L_{a,j}\) and \(L_{b,j}\) for \(j>0\) and the terminal coefficients \(\overline{b_{a,m}(x_m)\beta_a(x_m)(w_m)}\), \(b_{b,m}(x'_m)\beta_b(x'_m)(w_m)\). Use the original branch measures independently. In the absence of the absolute Fubini hypothesis, (20)–(23) still specify the ordered evaluation. Coefficient-place conjugation in (23) conjugates the **entire** scalar, including the Fourier coefficients, root character values, all real polynomial coefficients, kernel terms, both projector coefficients and terminal coefficients. It inverts each unitary character value appearing in the physical expression. The real masses and the sharp factor are positive and real. Automorphic CM conjugation on the determinant torus is a separate operation from this transport of coefficients. [Multiplicity metric][metric] · [Sharp normalization and coefficient transport][transport] · [Sharp column Gram][row]

The weighted integral in (23) has a finite determinant-class version, useful even without central averaging. The image of \(b_0\) is cyclic of some order \(N\), with generator \(\zeta\). If
\[
 D_\ell=\int_{\{g:b_0(g)=\zeta^\ell\}}
                   \overline{H_0(g)}H_s(g)\,d\nu_0(g),
\]
then the physical cross pairing is \(\sum_{\ell=0}^{N-1}\zeta^{-\ell}D_\ell\). On the common native bottom level \(J_0\), the two projected native forms have the same character \(\vartheta_0\), so
\[
 H_0(gk)=\vartheta_0(k)H_0(g),\qquad
 H_s(gk)=b_0(k)\vartheta_0(k)H_s(g).
\]
If \(b_0(k)=\zeta^d\), right Haar invariance gives \(D_{\ell+d}=\zeta^dD_\ell\). The Fourier sum can be taken over representatives of \(\operatorname{im}b_0/b_0(J_0)\), with factor \(|b_0(J_0)|\). The unweighted cross integral of the stripped quantities is zero whenever \(b_0(J_0)\ne1\). In particular a genuine serving mark has this property by determinant surjectivity on its full bottom lattice compact. This does not force the weighted Fourier coefficient to vanish. One may calculate on the finer level \(J_0\cap\ker b_0\) with inherited measure. We next make the central selection underlying the word itself explicit.

## 8. Right central selection of the terminal input

Use the common abstract norm-one torus \(T^1\) and its scalar embedding \(z\mapsto z1_{n_i}\) into \(G_i\). The simultaneous scalar on an edge \((z1_{n_j},z1_{n_{j+1}})\) acts trivially on \(W\). Irreducibility of the Heisenberg action proved above therefore makes its oscillator action multiplication by a unitary scalar, a continuous character \(\Delta_{a,j}(z)\). It is trivial on \(T^1(F)\) by rational evaluation invariance. Define the character of \(\mathbb A_E^\times\)
\[
 \kappa_{a,j}(x)=\chi_{S,a,j}(x)^{n_{j+1}}
                 \chi_{T,a,j}(x)^{-n_j}.                       \tag{25}
\]
Its restriction to \(\mathbb A_F^\times\) is the trivial character since the two rank powers of \(\epsilon_{E/F}\) cancel. It descends by the norm-one map. The exact global central character is
\[
 \boxed{\displaystyle \Delta_{a,j}(z)=\kappa_{a,j}(x)
                            \quad(x/\bar x=z).}                 \tag{26}
\]
At a split place the positive modulus in (7) is one for this pair, and the phase equals (25) evaluated at the chosen-half determinant root. Thus the claimed and the actual characters agree at all split factors. Their quotient is a continuous character of the adelic torus, rationally trivial and trivial on the split restricted product. The finite-coordinate/weak-approximation argument in Section 3 for the compact remaining product makes the quotient trivial. This proves (26) at the real and nonsplit places as well.

Put \(\Delta_a=\prod_{j=0}^{m-1}\Delta_{a,j}\). For the reference tower this can be read explicitly from the individual \(\mu_0(j+1)\) and \(\eta\) in Section 6. For example the exponents of \(\mu_0(j+1)\) in (25) are \(n_{j+1}-n_j=t\), and the exponents of \(\eta\) are \(-n_{j+1}\) at even \(j\) and \(+n_j\) at odd \(j\). For the ratio of the two towers, (15)–(16) give
\[
       \frac{\Delta_{s,j}(z)}{\Delta_{0,j}(z)}=\lambda(z)^t,
                 \qquad
       \frac{\Delta_s(z)}{\Delta_0(z)}=\lambda(z)^{mt}.
                                                               \tag{27}
\]
There is no need to choose an independent local central character at a nonsplit place.

In fact the \(\eta\) terms cancel in pairs of adjacent edges because \(m\) is even, yielding the absolute endpoint character \(\Delta_a(z)=\prod_{l=1}^m\mu_a(l)(x)^t\) for \(x/\bar x=z\). This is a character of the norm-one idele class group. In particular its value on a unit is governed by the root convention of (15), not by evaluating the product directly on \(z\).

We prove the selection with the right-action sign explicitly. The center quotient \(Z=T^1(F)\backslash T^1(\mathbb A_F)\) is compact, since the torus is anisotropic over \(F\). Equivalently one can use the compact norm-one idele class group, which follows from finiteness of the ideal class group and the unit theorem. Let \(U\) be this compact group or any compact subgroup of it acting by scalar right translations at all levels in question. Use probability Haar \(dz\). For a character \(\sigma\) of \(U\), the right-character projector on an automorphic coefficient \(F\) is
\[
        (\mathcal P_\sigma F)(g)=\int_U\overline{\sigma(z)}F(gz)\,dz.
\]
It projects onto the law \(F(gz)=\sigma(z)F(g)\) by a change of variables and character orthogonality. The same definition applies to terminal covectors. If working on a finite-level quotient one can use the finite image on which the functions and characters factor, with normalized counting measure.

The kernel obeys
\[
 K_{a,j}(gz,hz;P)=\Delta_{a,j}(z)K_{a,j}(g,h;P).
\]
On replacing \(h\) by \(h'z\) in the bilinear theta integral at \(gz\), right Haar invariance gives a factor \(\Delta_{a,j}(z)\) and replaces the source coefficient by \(F(h'z)\). Thus for the edge map \(\mathcal T_{a,j}\) one has
\[
 R_j(z)\mathcal T_{a,j}
      =\Delta_{a,j}(z)\mathcal T_{a,j}R_{j+1}(z).
\]
All real tests are held fixed in this identity. Compact integration can pass through the specified theta integral for the projected coefficient when using the absolute integrability of the fitted physical word (or by interpreting the operators as bounded on the relevant compact character components). At the global center a fixed real compact-type terminal input has a real central character since the real center is central in its irreducible representation. At finite level its translates by compact central variables have only finitely many types, because the open finite stabilizer intersects the center in an open subgroup and the central quotient is compact. One may thus integrate by a finite sum of central character components and real circle factors on the actual finite-level coefficient space. This also justifies the projector identity for the ordered word, without unrestricted Fubini.

Since every right translate in \(E_0\) commutes with scalar right translations, the full projected map \(\mathcal T_a\) from terminal covectors to bottom evaluations satisfies
\[
 \boxed{\displaystyle
        \mathcal P_\sigma^{(0)}\mathcal T_a
              =\mathcal T_a\mathcal P_{\sigma\Delta_a^{-1}}^{(m)} .}
                                                               \tag{28}
\]
For a terminal component of right character \(\vartheta_{a,m}\) the bottom right character is \(\sigma_a=\Delta_a\vartheta_{a,m}\). This proof determines the sign: the substitution \(h=h'z\) in the source integral supplies the **direct** character of the terminal coefficient, and the edge's simultaneous center supplies \(\Delta_{a,j}\).

In the physical mixed Petersson pairing one may average over the common bottom central action, because Haar is right invariant and both projections commute with it. If the two terminal inputs have characters \(\vartheta_{0,m},\vartheta_{s,m}\) on \(U\), the integrand under simultaneous right translation at the bottom is multiplied by \(\overline{\Delta_0(z)\vartheta_{0,m}(z)}\,\Delta_s(z)\vartheta_{s,m}(z)\). Character orthogonality makes the pairing zero unless the two induced bottom characters agree. Thus the necessary compatibility of nonzero eigencomponents is
\[
       \vartheta_{s,m}\,\vartheta_{0,m}^{-1}
                    =\lambda^{-mt}\quad\hbox{on } U.             \tag{29}
\]
For general terminal inputs decompose by the projectors in (28) and pair only equal \(\sigma\)-components. This can also be stated as inserting
\(\mathcal P_{\sigma\Delta_0^{-1}}^{(m)}\) and
\(\mathcal P_{\sigma\Delta_s^{-1}}^{(m)}\) in the two separate terminal sums for each \(\sigma\). The reference-action description has terminal coefficient character multiplied by \(\lambda^{n_m}\) on the serving side and bottom weight \(\lambda^{-n_0}\) on its stripped evaluation. Their ratio is \(\lambda^{n_m-n_0}=\lambda^{mt}\). Thus (23) gives exactly (29), rather than equality of the central characters of the stripped bottom forms.

### Serving units and the original class masses

At an actual serving selected split place let \(z=(d,d^{-1})\) with \(d\in O_{F_v}^\times\), extended by identity elsewhere. The reference terminal type is spherical there. The serving terminal type on its original parahoric is the inverse determinant character on the trailing block of size \(mt\), from (14) and the definition of \(\mathrm{datXt}\) in frame B. The scalar lies in that parahoric, so
\[
 \vartheta_{0,m}(z)=1,\qquad
 \vartheta_{s,m}(z)=\xi_{s,\mathfrak p}(d)^{-mt}
                  =\lambda(z)^{-mt}.
                                                               \tag{30}
\]
This is the actual terminal right law of (19), not a freely selectable twist of the terminal character. The reference edge phases on these units are trivial by unramifiedness. On the serving forward edge the simultaneous phase from (7) is \(\xi_{s,\mathfrak p}(d)^t\). It cancels the stepwise change of the trailing block sizes in the native levels. In the entire word the \(mt\) powers from the edges cancel the terminal inverse \(mt\) powers. The same reasoning works simultaneously on the product of all selected serving unit groups. At old units the tuple ratio is one. At the archimedean factors it is also one. The original sharp head character and the real weight law can impose additional common central conditions; (28) applies to these as well. Equations (29)–(30) give the required compatibility at the serving units, independently of whether the residue character of a scalar to the power \(mt\) is trivial. They neither assert equality of terminal modules at those places nor determine central matching on arbitrary other components without the actual terminal data.

For clarity about the original masses, at a definite vertex \(i=m-1,m\) let \(J^{\rm nat}_{a,i}\) be the native level of the branch, \(\nu_{a,i,f}(J^{\rm nat}_{a,i})=1\), and choose a common refinement \(J\subseteq J^{\rm nat}_{a,i}\) as needed for a character or a matrix entry. The chart of a finite adelic class \(c\in G_i(F)\backslash G_i(\mathbb A_{F,f})/J\), after retaining the real compact variables, has mass
\[
       \frac{\nu_{a,i,f}(J)}{|\Gamma_{c,J}|}
          =\frac{1}{[J^{\rm nat}_{a,i}:J]\,|\Gamma_{c,J}|},
 \qquad \Gamma_{c,J}=G_i(F)\cap cJc^{-1}.
\]
Indeed it is the quotient of \(G_i(F_\infty)\times J\) by the finite rational stabilizer with its full order. Right multiplication by a central element permutes the finite classes at every level and preserves stabilizers, since \((cz)J(cz)^{-1}=cJc^{-1}\). Real components and coefficient transformations are retained by the rational class identifications. Thus right central averaging is compatible with these masses, with or without the refinement. In particular a serving scalar unit that already belongs to the native level acts within its chart with the characters of the incident factors, which cancel by (30). One can refine so that the individual stripped factors have separate level invariance, or average their complete contracted product at the native level. Either yields exactly the original mass and the compensation. An unweighted sum of individual class values, omitting the rational stabilizer or replacing the branch's finite volume by that of another branch, need not commute with the actual integral in this argument. [Definite measures][def-haar] · [Definite coefficient and class definitions][def-class] · [Class formula in public real quotient, §6][real-paper]

### Old characters and the real center

At an old place a scalar with chosen-half coordinate \(u\in O_{F_v}^\times\) has leading head \(\bar u I_r\) (the bar here denotes residue reduction). Define the old trailing character at rung \(i\) on this unit as \(\prod_{l=1}^i\chi_l(\bar u)^t\). It is the flag character that divides the raw right translate in the definition of the old head action. Consequently the full scalar right translate on a native function is this trailing factor times the normalized head action of \(\bar u I_r\). This follows by factoring the scalar into its leading lift and the block diagonal scalar on the tail, using the native level law on the latter. Jointly over all old primes the head value is the central character of the finite head representation. In particular on an irreducible head summand \(\varrho\) the terminal old central law is
\[
  \omega_\varrho((\bar u_{\mathfrak p}I_r)_{\mathfrak p\in\mathcal P_g})
     \prod_{\mathfrak p\in\mathcal P_g}\prod_{l=1}^m
                       \chi_{l,\mathfrak p}(\bar u_{\mathfrak p})^t .
\]
The old restrictions on \(\mu_0(l)\) give the inverse of the product of trailing factors in \(\Delta_a\). They leave the head character at the bottom. The original good idempotent retains its prescribed head types, which may have different central characters. The original sharp character restriction on the subgroup \(P_1\) must also be enforced. Thus one need not suppose triviality on the full old scalar group. The common paired leading lifts intertwine the head action: in the forward position chart simultaneous conjugation of the leading block preserves the identity head, the old block determinants and the incidence gate. The two compact Weil determinant factors cancel and the serving mask at its disjoint places is unchanged. Changing source variables in the integral then intertwines the normalized leading actions. This justifies preservation of the corresponding good and sharp decompositions when the input belongs to them. [Head action and flag characters][level-actions] · [Good projections][bottom]

For completeness the real central character is also fixed by the signed parameter of the real quotient paper. At a chosen real place write \(\delta_i=(i\bmod2)/2\), and use \(v_l,-b_l^{\rm wt},-e_h+c\) for the unshifted entries of its parameter (with \(c=(t-1)/2,\ldots,-(t-1)/2\)). The superscript distinguishes the weight entries \(b_l^{\rm wt}\) from the determinant character. The physical parameter is its dual after the shift by \(-\delta_i\), so that the sum of physical entries is
\[
 H_i=-\sum_{l=1}^{k-1}v_l+\sum_{l=0}^{m-1}b_l^{\rm wt}
                   +t\sum_{h=0}^{i-1}e_h+n_i\delta_i .
\]
On a scalar \(\zeta\in U(1)\) the right real character is \(\zeta^{H_i}\); the compact and noncompact root corrections have weight sum zero. At the terminal group (19) gives this direct character because the coefficient action is dual by \(\mathrm{prX}\). The real exponents of the splitting characters in Section 2 of the predecessor are \(\alpha_S=-e_j-\delta_{j+1}\), \(\alpha_T=-e_j-\delta_j\), where the character at \(x\in\mathbb C^\times\) is \((x/|x|)^{2\alpha}\). As \(x/\bar x=\zeta\), (26) gives exponent \(n_{j+1}\alpha_S-n_j\alpha_T=H_j-H_{j+1}\). Thus the real central character of the endpoint is the difference of the physical terminal and bottom weights with precisely the order \(H_0-H_m\). This agrees with (28). These weights and the real center are common to the reference and serving tuples. [Real quotient, §2][real-paper] · [Signed parameter definitions][params]

### Finite central Fourier projections on the actual terminal tables

We give a finite form of (28) that incorporates the rational unit relations and the stabilizer actions. Let \(Z_f=T^1(\mathbb A_{F,f})\), \(Z_\infty=T^1(F\otimes\mathbb R)\), and \(U_f\subset Z_f\) be the product of the norm-one integral units (at a split place both entries are units). Choose an open subgroup \(H\subset U_f\) acting trivially on all the relevant native finite type spaces, including both branches and the good and sharp bottom images, and on the characters \(\lambda,\Delta_a\). One can take scalar principal kernels at the marked primes and full integral units elsewhere under the stated unit-character conditions. If a computation uses finer levels, intersect with their central kernels. Put
\[
 \mathcal A=Z_f/(T^1(F)H),
\]
where rational elements are embedded by their finite components. The valuation map onto the group \(\mathcal I^1\) of fractional ideals \(I\) of \(E\) with \(I\bar I=O_E\) has kernel \(U_f\). The image of the rational norm-one group consists of the principal norm-one ideals \(\mathcal P^1=\{(x):x\bar x=1\}\). Rational norm-one units are exactly \(\mu(E)\), the roots of unity, by Kronecker's theorem. Hence
\[
 1\longrightarrow U_f/(H\mu(E))\longrightarrow\mathcal A
        \longrightarrow\mathcal I^1/\mathcal P^1\longrightarrow1 .
                                                               \tag{30a}
\]
The kernel of the map \(\mathcal I^1/\mathcal P^1\to\mathrm{Cl}(E)\) injects into \(O_F^{\times,+}/N_{E/F}(O_E^\times)\), by sending a principal norm-one ideal generated by \(x\) to \(x\bar x\). This is well-defined, and triviality implies that a generator can be made norm one by a unit. This unit quotient is finite by the square map on \(O_F^\times\), so \(\mathcal A\) is finite, with size at most \([U_f:H]h_E2^{[F:\mathbb Q]}\).

In the ordinary unramified relative extension there is the more precise identification
\[
 \mathcal I^1/\mathcal P^1=
    \mathrm{Cl}(E)/\operatorname{im}(\mathrm{Cl}(F)\to\mathrm{Cl}(E))
\]
via \(J\mapsto J/\bar J\). This map from fractional ideals is onto by prime factorization. If \(J/\bar J=(a)\) with \(a\bar a=1\), choose \(a=v/\bar v\) by Hilbert 90. The ideal \(J/(v)\) is then conjugation invariant, and extends from \(F\) because no finite prime ramifies in \(E/F\). This identifies the kernel and proves the isomorphism. In particular \(|\mathcal A|\le h_E\prod_{\mathfrak p}(|k_{\mathfrak p}|-1)\) at the indicated first principal kernels, counting each marked split pair once. Finiteness also gives compactness of the full adelic norm-one quotient modulo rational scalars, since modulo the compact \(Z_\infty U_f\) it has finitely many classes.

Let \(\sigma_m\) denote the physical terminal real central character. For a nonzero terminal space with the stated finite central kernel we must have \(\sigma_m(\gamma_\infty)=1\) whenever \(\gamma\in T^1(F)\) has \(\gamma_f\in H\), since the full rational scalar acts trivially. Under that compatibility the character on the image of \(Z_\infty\) in the central quotient modulo \(H\) extends to a continuous unitary character \(\alpha_*\) of the whole quotient. To see it explicitly, present the finite quotient \(\mathcal A\) as a product of cyclic groups and lift each generator. If its order in the quotient is \(d\), choose a \(d\)-th root of the given real character on the \(d\)-th power of its lift. The chosen values and the real character give a multiplicative continuous extension, since the group is abelian and the only relations modulo the real subgroup are the cyclic orders. If a proposed finite unit character \(\lambda_U\) is specified too, its compatibility is \(\sigma_m(\epsilon_\infty)\lambda_U(\epsilon_f)=1\) for every \(\epsilon\in\mu(E)\), by (30a). This is sufficient to define a character on the product of the real group and the units modulo the rational intersection. The same cyclic-lift argument extends it, with the possible extensions forming a torsor for the characters of \(\mathcal I^1/\mathcal P^1\). Occupancy of a character in a particular class space is an additional question.

Choose the coupled base characters
\[
  \alpha_{*,0}=\alpha_*,\qquad
  \alpha_{*,s}=\lambda^{-mt}\alpha_*,\qquad
  \alpha_{*,B}=\Delta_0\alpha_* .
\]
These have the requisite real central characters of the terminal and bottom groups by the real calculation above, and the same central kernel. For each \(q\in\mathcal A\) choose a finite lift \(z_q\) and define normalized right actions
\[
 V_a(q)=\alpha_{*,a}(z_q)^{-1}R_m(z_q),\qquad
 V_B(q)=\alpha_{*,B}(z_q)^{-1}R_0(z_q).
\]
Changing lifts by \(H\) has no effect. Changing by the finite component of a rational \(\gamma\) is compensated by its inverse real scalar, since on an automorphic coefficient \(R_i(\gamma_f)=R_i(\gamma_\infty)^{-1}\). The same relation holds for the base character. Thus the \(V\)'s are genuine representations of the finite abelian group. This step avoids imposing finite-order relations on unnormalized finite ideal translates that have a nontrivial real weight scalar.

By (28), \(\mathcal T_a V_a(q)=V_B(q)\mathcal T_a\). For a finite character \(\chi\in\widehat{\mathcal A}\), put
\[
 Q_{a,\chi}=|\mathcal A|^{-1}\sum_q\overline{\chi(q)}V_a(q),\qquad
 Q_{B,\chi}=|\mathcal A|^{-1}\sum_q\overline{\chi(q)}V_B(q).
\]
These are orthogonal idempotents summing to the identity by the finite character orthogonality relations. No finite character denominator occurs inside the original Haar normalization. In the conjugate-first physical metric the exact finite mixed selection formula is
\[
 \langle\mathcal T_0 f,\mathcal T_s g\rangle
    =\sum_{\chi\in\widehat{\mathcal A}}
         \langle\mathcal T_0 Q_{0,\chi} f,\mathcal T_s Q_{s,\chi} g\rangle .
                                                               \tag{30b}
\]
The same assertion holds on the invariant ambient finite type spaces before any restriction to a prescribed column. Good projections commute with the central action, as does the orthogonal complement of a kernel of a bounded equivariant descent map by unitarity. A support mask or a chosen vector need not be invariant. In (30b) its Fourier components are formed in the ambient invariant space. This is a complex or characteristic-zero formula. At primes dividing \(|\mathcal A|\) an integral lattice assertion requires a separate argument.

Here is how to implement the projections directly at the terminal class masses. Use each branch's native definite class table at its level \(J_a\) with right character \(\vartheta_a\). Let \(c\) denote its chosen finite representatives, and \(\Gamma_c=G_m(F)\cap cJ_ac^{-1}\) the full arithmetic stabilizer. The permissible terminal coefficient fibre is the image of the projector
\[
 E_c=|\Gamma_c|^{-1}\sum_{\gamma\in\Gamma_c}
       \vartheta_a(c^{-1}\gamma_f c)^{-1}\rho_X(\gamma_\infty).
\]
Indeed the rational left action on finite coefficients is \(\rho_X(\gamma_\infty)\) and the right action has type \(\vartheta_a\). On the equality \(\gamma_f c=c(c^{-1}\gamma_f c)\) these give the stated invariance. The representation being averaged is unitary, so the average is the orthogonal projector. For each \(q\) write a rational and level transporter
\[
             c z_q=\gamma_{c,q,f}\,c_q\,k_{c,q},
       \qquad \gamma_{c,q}\in G_m(F),\quad k_{c,q}\in J_a.
\]
On an array of coefficient vectors \(v_c=f_a(c)\), its normalized action is
\[
 (V_a(q)v)_c=D_c(q)v_{c_q},\qquad
 D_c(q)=\alpha_{*,a}(z_q)^{-1}
               \vartheta_a(k_{c,q})\rho_X(\gamma_{c,q,\infty}).
\]
The sign of the rational action is positive, since the inverse real action of (19) is already in the scalar evaluation formula. Changing the transporter changes the product by a stabilizer action, which is identity on the permissible coefficient fibre. Thus the definition is independent of the transporter on that fibre. The \(D_c(q)\)'s preserve its metric and have the group composition law there; their masses are invariant since stabilizers are conjugate by the rational transporter. The exact terminal projected array is
\[
        (v_{a,\chi})_c=|\mathcal A|^{-1}
                 \sum_q\overline{\chi(q)}D_c(q)v_{c_q}.
                                                               \tag{30c}
\]
The original class basis embedding and old projection matrices must be used to obtain \(v\) before this calculation. If \(\mathcal A_c=\{q:c_q=c\}\), then the smaller orbit calculation uses
\[
 E_{c,\chi}^Z=|\mathcal A_c|^{-1}
      \sum_{s\in\mathcal A_c}\overline{\chi(s)}D_c(s),\qquad
 (v_{a,\chi})_c=[\mathcal A:\mathcal A_c]^{-1}
    \sum_{q\in\mathcal A_c\backslash\mathcal A}
                 \overline{\chi(q)}E_{c,\chi}^ZD_c(q)v_{c_q}.
\]
This is just grouping (30c) by the orbit stabilizer. All coefficients on the orbit follow from the eigenvector law \((v_{a,\chi})_{c_q}=\chi(q)D_c(q)^{-1}(v_{a,\chi})_c\). If the full coefficient array is allowed, this orbit contributes dimension \(\operatorname{tr} E_{c,\chi}^Z\) on the fibre \(\operatorname{im}E_c\). In a good or adjoint subspace the trace of its original commuting projector times \(Q_{a,\chi}\) gives the corresponding dimension; the subspace itself can couple several orbits.

Write \(\ell_{a,c,\chi}\) for the terminal linear covector obtained from \((v_{a,\chi})_c\) by \(\mathrm{prX}\). Since \(G_m(F_\infty)\) is compact and its real model is irreducible of dimension \(d_m\), a unit evaluation vector has squared scalar norm
\[
 \|Q_{a,\chi}F\|^2
   =\sum_c \frac{\nu_{a,m,f}(J_a)}{|\Gamma_c|\,d_m}
                         \|\ell_{a,c,\chi}\|^2 .
                                                               \tag{30d}
\]
Schur orthogonality proves the dimension factor by averaging the unit rank-one projector. This is the actual scalar evaluation norm with its bilinear pairing normalization. It is an original class sum, including each inherited refinement volume. The orbit formula permits summing one base per orbit with multiplier \([\mathcal A:\mathcal A_c]\), because the transported covectors have equal norm and mass on it. Insert these projected arrays, with their signed phases, in the two independent words in (30b).

For example if the matching components in (30b) have mixed entries \(m_\chi\), the normalized central translates of the serving input give the finite Fourier series \(\sum_\chi \chi(q)m_\chi\). Its mean squared modulus is \(\sum_\chi |m_\chi|^2\). This proves that some translate has nonzero mixed entry when one \(m_\chi\ne0\). It gives no such assertion for the original prescribed input at \(q=1\), where distinct components can cancel. Nor do two occupied terminal components guarantee a nonzero \(m_\chi\), since their descended multiplicity vectors can be orthogonal. The original word and its prescribed column remain fixed in (30b).

## 9. Compact reduction with signed weights

Choose common irreducible real compact subspaces \(W_i\subset D_i\) containing the respective \(w_i\), with \(d_i=\dim W_i\) and \(K_i\) the real maximal compact. Here \(d_i\) is a dimension of a compact type, distinct from the rank \(n_i\) of a unitary group. By (18) choose a compact-equivariant linear section
\(s_j:W_j\otimes W_{j+1}^*\to\mathcal P_j\) of \(q_j\) on that block. It exists: lift a finite basis into the polynomial Fock module and average the section over \(K_j\times K_{j+1}\); compact actions preserve degree, so the orbit span used in the averaging is finite dimensional and the averaging gives a section. In the notation of (17), define the reference-action matrix \(L_{a,j}(x,y):W_j\to W_{j+1}\) by
\[
       \ell(L_{a,j}(x,y)v)
           =L_{a,j}(x,y;s_j(v\otimes\ell)).
\]
This is a matrix of rational theta readings of the actual sections. Finite projection at the bottom applies to this matrix on its first group variable with the precise coefficients in \(E_a^\flat\); denote the result \(L_{a,0}^\flat\). At real rotations \(k,k'\) it satisfies
\[
 L_{a,j}(xk,yk')=\pi_{j+1}(k')^{-1}L_{a,j}(x,y)\pi_j(k),\qquad
 \beta_a(yk')=\beta_a(y)\pi_m(k').
\]
Indeed the source argument of \(s_j\) is a linear covector and group kernel equivariance uses right translation. The transported finite operator commutes with the real transformations. The character \(b_{a,i}\) is trivial at infinity.

Let \(x_{a,0}=x\) be common at the bottom, and choose independent upper integration variables on the two branches. For their quotient representatives put
\[
 \mathcal R_a=b_{a,m}(x_{a,m})\beta_a(x_{a,m})
           L_{a,m-1}(x_{a,m-1},x_{a,m})\cdots
           L_{a,0}^{\flat}(x,x_{a,1})\quad\in W_0^* .
\]
Push forward each original quotient measure by the right real \(K_i\) action to get the measure \(d\bar\nu\) on the product of quotient spaces, with one bottom and two copies of each positive stage. Use Haar probability on the compact groups. For an orthonormal basis \(e_\ell\) of \(W_0\) the fully contracted signed formula is
\[
 \boxed{\displaystyle
 M_{ab}^{\rm sharp}
  =\frac1{|P_1|d_0\prod_{i=1}^m d_i^2}\,
    \tau\left(\int b_{a,0}(x)b_{b,0}(x)^{-1}
                      \sum_{\ell=1}^{d_0}
                      \overline{\mathcal R_a(e_\ell)}
                                \mathcal R_b(e_\ell)
                              \,d\bar\nu\right).}               \tag{31}
\]
For a diagonal block use independent copies of the same branch variables. To prove it, apply (18) with \(P_j=s_j(w_j\otimes w_{j+1}^*)\) and iterate the ordered integral. On each upper vertex a right real rotation inserts the projector \(\pi_i(k)w_iw_i^*\pi_i(k)^{-1}\) between its two incident factors (using the terminal covector at \(m\)). The projector's average commutes with the irreducible compact representation, and its trace is one. It therefore equals \(1_{W_i}/d_i\). Integrating in the two branches inserts one such factor at every upper vertex in each branch. At the common bottom, compact averaging pairs the two linear functionals on the same rotated unit vector. By the same identity it yields their dual Hermitian pairing divided by \(d_0\). The determinant weights pass through these real averages. This proves (31) using absolute Fubini. Changes of real representatives cancel at internal vertices and preserve the joint bottom pairing. Changing the section of \(q_j\) can change individual matrices, but iteration of the fitted identity proves independence of the integrated reading.

In particular, the terminal portion of the matrix word at a fixed \(x_{a,m-1}\) is the exact definite class sum
\[
 \frac1{d_m}\sum_{[c]}
      \frac{\nu_{a,m,f}(J)}{|\Gamma_{c,J}|}\,
      b_{a,m}(c)\beta_{a,c}
               L_{a,m-1}(x_{a,m-1},c),                         \tag{32}
\]
where \(\beta_{a,c}(u)=\operatorname{pr}_X(f_a(c),u)\) at the representative with infinite component one. Its complete contraction has the correct native character under right multiplication by \(J^{\rm nat}_{a,m}\), paired with the inverse kernel character. More explicitly at a serving compact the stripped kernel has the head factor from (14) before multiplication by the splitting twist. The multiplier \(b_{s,m}\) converts the native trailing inverse character of the terminal covector to the leading determinant character. This cancels the reference-action kernel's inverse head character. In particular on scalar units this conversion is from \(\xi^{-mt}\) to \(\xi^r\), since \(n_m=r+mt\). At a central class translation formula (28) uses the direct right character with the unchanged chart mass. If inserting a terminal projector onto a smaller character subgroup, use \(\mathcal P_{\sigma\Delta_a^{-1}}\beta_a\) before multiplication by \(b_{a,m}\), or the equivalent transported projector on \(\widehat\beta_a\) with character multiplied by \(b_{a,m}|_U\). At the other definite vertex \(m-1\) use the identical mass formula independently for each branch, with its adjacent matrices and the factor \(1/d_{m-1}\). The early vertices remain quotient integrals at their branch measures. This yields the actual signed contraction and all the original masses, including the case \(m=2\) where the first source \(G_1\) is already definite. [Public real quotient, formula (6)–(7)][real-paper] · [Original model measures][models]

The compact dimension factors and the Haar normalization are distinct from \(1/|P_1|\). For example common scaling of each real contraction \(I_j\) by \(c_j\ne0\) changes both evaluated descended maps by \((\prod c_j)^{-1}\) with fixed terminal inputs. Thus a mixed Gram scales by \(|\prod c_j|^{-2}\). Choosing a different common phase for any given edge vacuum multiplies both branch outputs by the same unit scalar. It cancels from the Hermitian Gram. Independent branch phases or different scales of coefficient maps do affect signed mixed readings, which is why (13) uses the common fixed vector and (18) uses the fitted contractions. The coefficient transport \(\tau\) is performed on the full expression (31) after these choices, including central selections and the terminal class values.

## 10. Common linear tests and recovery of the original row

The preceding result also supplies the weights on a common linear period test. For example let \(z_*\) be the actual common placement and suppose the fitted test pairing uses the conjugate evaluation \(J_{z_*}Y_a(g)=\overline{Y_a(gz_*)}\), with its prescribed prefactor suppressed. With a conjugate-first inner product this paired against a Poincaré test \(P_{u,T}\) is the bilinear integral \(\int Y_a(gz_*)P_{u,T}(g)\,dg\). Direct substitution of (21) gives for the serving branch
\[
 \langle J_{z_*}Y_s,P_{u,T}\rangle
      = b_0(z_*)^{-1}\int H_s(gz_*)\,b_0(g)^{-1}
                                      P_{u,T}(g)\,dg .          \tag{33}
\]
The original evaluation coefficient is restored with its first-slot conjugation. This placement factor uses the actual placement, including its serving component. If the series is unfolded from a seed \(\Phi_{u,T}\) by summing over rational translates, rational triviality of \(b_0\) makes the weighted series the series of seed \(b_0^{-1}\Phi_{u,T}\). The determinant character is trivial on the unipotent group. It is evaluated on the other factors of the seed, including its finite level variables. At a common extra right level factor \(k\) the compensation \(b_0(k)^{-1}\) cancels the additional character of \(H_s\). The original Bessel integration normalization, coefficient embedding, column identification and their scalar factors in the linear row tests must be carried through (33). Coefficient conjugation transports the entire pairing. The identity requires the relevant linear unfolding and common placement data; the Hermitian Gram formula (23) itself uses only the bottom quotient.

For arithmetic coordinates at the sharp level, form the column maps \(A\) and \(B\) of the reference and serving branches respectively, in the same transported Hilbert space and on the actual prescribed coordinate bases. For clarity these symbols now denote linear maps of the two coordinate spaces, with adjoints computed in their common target Hilbert metric and standard coordinate metrics on the domains. With the notation of the original relative matrix definition the desired solution is \(AC=B\). The pinned \(\mathrm{solve}\) chooses a preimage when one exists and returns zero otherwise. If \(A\) is injective, its Gram \(A^*A\) is positive definite. If \(\operatorname{im}B\subseteq\operatorname{im}A\), then multiplying the unique solution by \(A^*\) gives
\[
                 \boxed{\ C=(A^*A)^{-1}A^*B\ }.                 \tag{34}
\]
The two blocks of (31) or (23) compute \(A^*A\) and \(A^*B\) in that same metric. The common sharp factor cancels in (34). Conversely if only injectivity holds, the right side of (34) gives the coordinates of the orthogonal projection of \(B\) to \(\operatorname{im}A\). Exact recovery is equivalent to vanishing of the residual \(B-AC\), and can be tested by the positive residual Gram \(B^*B-B^*A(A^*A)^{-1}A^*B\). For a column outside the range this interpretation differs in general from the zero fallback of the pinned \(\mathrm{solve}\). If the reference has a kernel, coordinates in its original full array are nonunique even when range inclusion holds. These algebraic distinctions are necessary, since the native theta maps can vanish and old finite projections can have kernels. The relevant arithmetic field and place identification and any signed period factor on those columns are additional fitted hypotheses. [Relative solve definition][solve]

For a single coordinate, set \(u_i=A(A^*A)^{-1}e_i\). Then \(C_{ik}=\langle u_i,Be_k\rangle\) and \(\|u_i\|^2=((A^*A)^{-1})_{ii}\). A fixed unit common row \(h\) with \(p_a=\langle h,Y_a\rangle\) in the same sharp Hilbert metric gives the estimate
\[
 \left|M_{0s}^{\rm sharp}-\overline{p_0}p_s\right|
 \le \sqrt{(U_0-|p_0|^2)(U_s-|p_s|^2)},\qquad U_a\ge\|Y_a\|^2.
\]
It is the Cauchy–Schwarz inequality after taking the component perpendicular to \(\mathbb C h\). If \(U_a>0\), the strict inequality \(|p_0|^2/U_0+|p_s|^2/U_s>1\) excludes zero from the displayed disc. This is a fixed-column criterion and assumes the same normalization on both readings and norm bounds. The center of the disc is conjugated if the coefficient field transport calls for conjugation. Neither the simultaneous central-character compatibility (29) nor the finite Fourier inverse (12) supplies a positive lower bound on a signed cross pairing. Even two nonzero vectors in the same automorphic real isotype may be orthogonal in their multiplicity space. At serving places there is also a local distinction of native types: the reference has a spherical terminal level and the serving has the parahoric trailing determinant; the twist in (32) makes the latter a leading determinant. For a nontrivial residue character these cannot be identified by just a full determinant character of the spherical type, since diagonal units on one leading and one trailing slot would require that character to take two different values on the same determinant. Thus the actual column and row comparisons retain their arithmetic content.

## 11. Scope for the cutoff problem

The result resolves a normalization question about the original period. On its actual theta inputs there is no remaining freedom to vary the global Weil action at fixed characters. The finite Fourier formula evaluates every marked vector with its own literal support, on the same prescribed vacuum at that edge. The moving splitting character may be removed from every edge action if both endpoint factors, the transported projection, and the original branch data are retained. For mixed Gram blocks the weighting and central selection are exact, and the native serving unit compensation shows that an apparent character mismatch can arise from dropping the endpoint or terminal coefficient factor. The proof supplies these identities for any admitted tuple, including a vanishing kernel, and does not divide by any theta value.

The real realization hypotheses are explicit. Uniqueness gives the action comparison but cannot establish existence of all the original arithmetic host and coefficient records, fit an independently chosen contraction scalar, or identify an arithmetic good row with a proposed physical period. The compact-averaged calculation relies on the real pair quotient and absolute integrability in the stated physical realization. In particular the original lattice images, the signed scalar relating native period and row maps, range inclusion, reference injectivity, and estimates for the same labelled columns remain obligations when applying (34). A common operator on different marked sections is a way of evaluating two periods, and no equality of the numerical periods has been claimed. The absolute-codifferent and action arguments are independent of a numerical truncation or a finite algebra simulation.

For [Paper III v1, §7, equation (21)][iii], the application has a further quantifier requirement. Fix \(\lambda>1\) (in this paragraph an interval exponent), the level in the fixed-level situation, and the loss exponents independently of \(\varepsilon\). For sufficiently small fixed \(\varepsilon>0\), the constants of the estimates must then be fixed uniformly before the window is chosen. For every \(Y_0\ge2\) one requires \(Y\ge Y_0\) such that at **every** real cutoff \(x\in[Y,Y^\lambda]\) the applicable hypotheses hold on compatible arithmetic data. The host and other parameters may vary with \(x\), but at a given cutoff the signed row, spectral ranks, primitive sum, finite losses, height and odd/cohomological estimates must concern the same family. In the ordinary-zeta discrete-cutoff formulation, the node sets must approximate every cutoff of such windows with the specified uniform log-mesh bound and one-sided prime estimate at their nodes. The predecessor's fixed-datum real quotient and the identities of this paper compute signed periods under explicit hypotheses. They provide no uniform control of the real quotient constants, inverse Gram, row lattice losses or nonzero signed column on arbitrarily late power intervals. The host selection, signed period identification, and simultaneous geometric and cohomological estimates required by (21) are still open in this application. The Riemann hypothesis is not deduced here.

## References and source locations

The following primary references use the indicated conventions or results of the adelic oscillator, splitting theory and approximation. All release source links are confined to the original pin and are used for the data of the construction.

[weil]: https://doi.org/10.1007/BF02391012
[artin]: https://bookstore.ams.org/chel-366
[lang]: https://doi.org/10.1007/978-1-4612-0853-2
[kneser]: https://doi.org/10.1515/crll.1965.218.190
[platonov]: https://doi.org/10.1070/IM1969v003n06ABEH000838
[rapinchuk]: https://arxiv.org/abs/1207.4425
[kudla]: https://doi.org/10.1007/BF02773003
[kudla-notes]: https://www.math.toronto.edu/skudla/castle.pdf
[hks]: https://doi.org/10.1090/S0894-0347-96-00198-1
[hls]: https://webusers.imj-prg.fr/~michael.harris/closeunitaryweb.pdf
[pan]: https://msp.org/pjm/2001/199-1/pjm-v199-n1-p10-s.pdf
[real-paper]: https://rstation.ai/api/v1/comments/babgMK5CNg7BDi_G/attachment?revision=2
[iii]: https://rstation.ai/problems/riemann_hypothesis/papers/194/v1

- A. Weil, *Sur certains groupes d'opérateurs unitaires*, Acta Math. 111 (1964), 143–211. [Article][weil]
- S. Kudla, *Splitting metaplectic covers of dual reductive pairs*, Israel J. Math. 87 (1994), 361–401, Theorem 3.1, and *Notes on the local theta correspondence*, §I.2. [Article][kudla] · [Notes][kudla-notes]
- M. Harris, S. Kudla and W. Sweet, *Theta dichotomy for unitary groups*, J. Amer. Math. Soc. 9 (1996), 941–1004. [Article][hks]
- M. Harris, J.-S. Li and B. Sun, *Theta correspondences for close unitary groups*, §1.2 and Appendix B. [Article][hls]
- S.-Y. Pan, *Splittings of the metaplectic covers of some reductive dual pairs*, Pacific J. Math. 199 (2001), 421–465, especially §3 and §6. [Article][pan]
- M. Kneser, *Strong approximation*, J. Reine Angew. Math. 218 (1965), 190–203. V. P. Platonov, *The problem of strong approximation and the Kneser–Tits conjecture*, Math. USSR-Izv. 3 (1969), 1139–1147, with subsequent addendum. A. S. Rapinchuk, *Strong approximation for algebraic groups*, Theorem 2.3. [Kneser][kneser] · [Platonov][platonov] · [Rapinchuk][rapinchuk]
- E. Artin and J. Tate, *Class Field Theory*, Ch. VII. S. Lang, *Algebraic Number Theory*, Chs. II and VI. [Artin–Tate][artin] · [Lang][lang]
- *The real quotient of a descending theta period*, public revision 2, especially §§2–6 for the real pair quotient, character realization, fitted scalars and compact contraction. [Attachment][real-paper] · [Public discussion](https://rstation.ai/r/riemann_hypothesis/posts/105#comment-babgMK5CNg7BDi_G)

[datum]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean#L23-L79
[adeles]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/GenusMassVolumes.lean#L99-L119
[std]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/GenusMassVolumes.lean#L195-L244
[char]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/BesselHermitianTheta/DefsReal.lean#L67-L92
[detroot]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/BesselHermitianTheta/TiedWeil.lean#L59-L96
[full]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/WeilFull.lean#L23-L76
[vacuum]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean#L184-L260
[creation]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean#L109-L158
[vec]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/DatumVec.lean#L16-L134
[frame]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/SubgroupCharExtensionOneApply.lean#L80-L82
[integral]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/HermitianColumns/InLocalDiscriminantKernel.lean#L46-L51
[ideal]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalRingCardinality/DataHost.lean#L145-L162
[host]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ConjEMemHostFIff.lean#L12-L65
[idem]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/HeckeThetaElements/IsHeckeElt.lean#L68-L70
[tower]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L526-L599
[chain]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean#L255-L311
[real-fitted]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean#L41-L94
[models]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean#L177-L218
[levels]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L421-L465
[chreq]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L287-L293
[step]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/OrthogonalComplementCharacterisation.lean#L13-L27
[io]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/OrthogonalComplementCharacterisation.lean#L44-L55
[coef]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L240-L275
[bottom]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L628-L654
[ga]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L183-L206
[level-actions]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/SubgroupCharExtensionOneApply.lean#L32-L113
[metric]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/ScalarOnPartsFull.lean#L82-L101
[transport]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean#L675-L709
[row]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/PartsOrth.lean#L134-L147
[solve]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/PartsOrth.lean#L32-L43
[def-haar]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/SubgroupCharExtensionOneApply.lean#L122-L140
[def-class]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteReal/Bridge.lean#L18-L50
[params]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalRingCardinality/DataTheta.lean#L535-L554
