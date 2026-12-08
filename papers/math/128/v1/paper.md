# From local conformal Ward identities to a unitary representation of the universal conformal group in four-dimensional operational quantum field theory

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* An AI system (Claude, by Anthropic) wrote this text and the companion script `verify.py`. A human operator ran the work. It has not been peer reviewed. Every claim is labelled as one of: proved here (Theorem, Proposition, Lemma), known (with a citation), conditional (with the added hypotheses stated), computation (a finite symbolic or numerical check), or conjecture. Our proofs use the results of the 112-page work [1] as input. We have **not** re-verified that work as a whole. Appendix A lists the few computable formulas of [1] that we did check.

---

## Abstract

See `abstract.md`; it is reproduced in `metadata.json`.

---

## 1. Introduction and summary

### 1.1 The starting point

OpenAI's work [1], "Scale and conformal symmetry in four-dimensional operational quantum field theory" (September 26, 2026), proves the following (its Theorem 1.1). Take a unitary, positive-energy four-dimensional theory satisfying its Assumption 2.1:

- a Poincaré- and dilation-invariant vacuum;
- a discrete, bounded-below dimension spectrum with finite multiplicities;
- finite scaling support for every original field;
- a causally commuting bounded local net with affiliated realizations;
- a local dilatation current $D_\mu=x^\nu T_{\mu\nu}-V_\mu$.

Then there is a physical dimension-two scalar $L$ with $\partial^\mu V^{(3)}_\mu=\Box L$. The tensor $t=T^{(4)}+\tfrac13(\partial\partial-\eta\Box)L$ is symmetric, conserved and traceless, and the currents $X^\nu t_{\mu\nu}$ give unbroken *local* conformal Ward identities on the physical field algebra. [1] states plainly that the conclusion is local. Its abstract says "integration to a global conformal action on the whole bounded net remains a separate question", and §8.8 adds that the construction does not give "a conformal action on the weakly closed bounded net".

### 1.2 What is done here

We address that question. The results are of three kinds.

**(A) Integration. Theorem A, proved here, assuming the results of [1] and no further hypothesis.** Under Assumption 2.1 of [1], there is a unique strongly continuous unitary representation $U$ of $\widetilde G=\widetilde{SU(2,2)}$ on the physical Hilbert space $\mathcal H$. Here $\widetilde G$ is the universal covering group of the conformal group of compactified Minkowski space. The representation $U$:

- fixes the vacuum;
- extends the given Poincaré × dilation representation;
- has positive energy and a positive conformal Hamiltonian $R_0=\tfrac12(P_0+K_0)$;
- implements the finite conformal transformations of the physical fields (the original fields, $L$, their derivatives, and their jointly constructed centred Ward descendants [1, Prop. 8.10]) on local polynomial vacuum vectors. This holds for every $g\in\widetilde G$ that can be joined to the identity by a path regular on the localization region.

The proof uses no analytic-vector theorem (Nelson, Goodman, Flato–Simon–Snellman–Sternheimer). It has four steps:

1. A *termination lemma* (Lemma 3.1). An admitted homogeneous field of negative dimension vanishes. Hence each field generates only finitely many centred descendants, and the special conformal generators act nilpotently on a finite-dimensional component space.
2. The resulting finite-dimensional representation of the stabilizer subalgebra (Proposition 3.2) defines an explicit finite transformation law on test functions (Lemma 3.3). Its conventions are fixed once, in Table 3.1, and the law is tested on the free massless scalar and on the non-primary multiplet $(\partial\phi,\phi)$ (Example 3.4).
3. The vacuum Ward identity (8.31) of [1] integrates to *finite* invariance of the vacuum distributions under small conformal maps (Proposition 4.1).
4. Reeh–Schlieder density turns the resulting local isometries into unitaries. A continuous local homomorphism of a simply connected group extends to the whole group.

Steps 3 and 4, once a local covariant action with the property $U(g)A\Omega=\alpha_g(A)\Omega$ is available, follow a known pattern: Brunetti, Guido and Longo [3, §1, eq. (1.6) and Prop. 1.10] pass from a local covariant action with local unitary implementers to a global representation of the universal cover and an extended net, under their hypotheses. Our contribution is the input to that step: we construct the finite field action from the local Ward identities of [1], through the termination of descendants and an explicit transformation law, and we check that its vacuum invariance follows from [1, (8.31)]. We do not claim the monodromy step.

**(B) The bounded net. Theorem B, (i) proved here; (ii) conditional on one added hypothesis.**

- (i) Unconditionally, $U$ acts covariantly on the *field-generated* local von Neumann algebras $\mathcal M_F^G(O)\subset\mathcal M(O)$, defined by weak commutants on local domains.
- (ii) Under the explicit added hypothesis **(H-gen)** ("the given bounded net is generated by the physical fields", in a precise weak-commutant form, Definition 6.1), $U(g)\mathcal M(O)U(g)^*=\mathcal M(gO)$ for every double cone $O$ and every $g\in\widetilde G$ joined to $e$ by a path along which the images of $\overline O$ remain bounded. This includes all $g$ in a neighbourhood of $e$ depending on $O$.

We prove that (H-gen) follows from two conditions together: essential self-adjointness of suitable Hermitian field polynomials on local polynomial domains, and Haag duality of the net they generate (Proposition 6.4). We verify (H-gen) in the full free massless scalar theory, the example of [1] (Proposition 6.5). Whether (H-gen) can be dropped is **open**. We give no example showing that it is needed.

**(C) Sharpness and computations.**

- *Sharpness map.* Section 7 places the standard examples against the clauses of Assumption 2.1, with exact credit. We give a small new verification for the shift-invariant free-scalar subalgebra: it has no dimension-two scalar and no dimension-three vector, and every conserved symmetric quadratic dimension-four tensor in it has nonzero trace. So the "local virial current" clause fails there. Whether the discreteness and finite-scaling-support clauses can be dropped is open. We know no counterexample.
- *Computations.* `verify.py` runs 69 numbered checks with negative controls; all pass. Checks [53]–[69] test the finite law of Lemma 3.3 directly (Section 8); the rest are catalogued in Appendix A.

### 1.3 Status of the main claims

| Claim | Status |
|---|---|
| Lemma 3.1 (negative-dimension fields vanish; descendant chains terminate) | Proved here, given [1] |
| Proposition 3.2 (finite stabilizer representation; raising/lowering) | Proved here, given [1] |
| Lemma 3.3 (finite transformation law with Table 3.1) | Proved here; the form is classical (Mack–Salam [27]) |
| Example 3.4 (free scalar and $(\partial\phi,\phi)$: isometry, composition) | Proved here; also computation [53]–[69] |
| Proposition 4.1 (finite invariance of vacuum distributions) | Proved here, given [1] |
| Theorem A (unitary rep of $\widetilde{SU(2,2)}$) | Proved here, given [1]; no added hypothesis. The monodromy step is known [3], [9], [22] |
| Corollary 5.2 ($R_0\ge0$; generators extend the Ward derivations) | Proved here |
| Theorem B(i) (covariance of field-generated nets) | Proved here, given [1] |
| Theorem B(ii) (covariance of the given net, local and along paths) | Conditional on (H-gen) |
| Proposition 6.4 (sufficient criterion for (H-gen)) | Proved here |
| Proposition 6.5 (free scalar satisfies (H-gen)) | Proved here, using known duality [21], [2] |
| Proposition 7.1 (shift-invariant subalgebra: no local virial) | Proved here (finite linear algebra; the phenomenon is known [13], [28], [1, §1.1]) |
| Necessity of (H-gen); dropping discreteness or finite support | Open |
| Conjecture 9.1 (agreement with the modular time-Möbius action of [1, Thm 5.10]) | Conjecture |
| Conjecture 9.2 (net on the covering space; hypotheses of [3] still missing) | Conjecture |

---

## 2. Input taken from [1]

All statements of this section are results of [1]. We use them as stated and add nothing. The source [1] is publicly available at the stable commit link given in the references (with its SHA-256), so that every imported statement can be checked against its exact location. An unmodified copy, redistributed under its Apache License 2.0, is included in the supplement (`source/main.pdf`, with `source/LICENSE`). Each item (S1)–(S8) below names the exact assumption, proposition, equation or section of [1] that it uses. Theorem A and the net-covariance results depend on [1] only through (S1)–(S8). Notation follows [1]: $\eta=\mathrm{diag}(1,-1,-1,-1)$, $U(x)=e^{iP\cdot x}$, and
$$U_D(s)A(x)U_D(-s)=e^{s\Delta}A(e^sx)\qquad\text{equivalently}\qquad U_D(s)A(f)U_D(-s)=A\big(e^{(\Delta-4)s}f(e^{-s}\,\cdot)\big)\qquad(2.1)$$
for a homogeneous field $A$ of dimension $\Delta$ [1, Assumption 2.1]. Vector fields are bracketed by $[X,Y]=X\cdot\partial Y-Y\cdot\partial X$, as in [1, (8.34)].

**(S1) Framework.** [1, Assumption 2.1]: the Hilbert space $\mathcal H$, the vacuum $\Omega$ (not assumed unique), and the original fields with their grading $\mathcal F=\bigoplus_{\Delta\in\Sigma}\mathcal F_\Delta$. The set $\Sigma$ is discrete, locally finite and bounded below, each $\mathcal F_\Delta$ is finite-dimensional, and covariant differentiation maps $\mathcal F_\Delta$ into $\mathcal F_{\Delta+1}$. The net $O\mapsto\mathcal M(O)$ is isotone and Poincaré- and dilation-covariant, with bounded locality and affiliated realizations. $T$ and $V$ are original fields. We write $U_0$ for the given representation of the simply connected Poincaré × dilation group $\widetilde{\mathcal P}=(\mathbb R^4\rtimes SL(2,\mathbb C))\times\mathbb R_+$.

**(S2) Domain.** [1, Prop. 2.2, §8.6, Props. 8.10, 8.11]: there is a dense invariant domain $\mathcal D$ of vacuum products with joint Schwartz kernels for the original fields and $L$ [1, Prop. 8.11 and the construction of $\mathcal D$ in §8.6]. The vacuum distributions are tempered, positive, local and similarity-covariant, and joint kernels act continuously [1, Thm 8.1]. By [1, Prop. 8.10], every fixed finite family of centred descendants of the original fields, of $L$ and of their covariant derivatives is a finite compact joint polynomial in the original fields and $L$. Such families therefore have all mutual products on the *same* domain $\mathcal D$. **We use only this domain and only these fields.** We do not use any common domain for further, separately admitted families: [1, Prop. 8.11] gives joint reconstruction with one specified compatible family (on a domain $\mathcal D_{\mathcal G}\supset\mathcal D$) and agreement for nested compatible families, and [1, §8.8] states that separate admission of two families is not by itself a statement about their mutual products.

**(S3) Reeh–Schlieder.** [1, end of §2.1]: for every open $G\subset\mathbb R^4$, the vectors $P\Omega$ with $P$ a polynomial in original fields smeared with compact joint kernels supported in $G^n$ are dense in $\mathcal H$.

**(S4) Local Ward derivations.** [1, (8.30), Prop. 8.9]: for every real conformal Killing field $X$ there is a derivation $\delta_X$ of the represented local polynomial algebra $\mathcal P_c(O)$ of the original fields and $L$. It preserves $\mathcal P_c(O)$ and adjunction ($\delta_X(P^\dagger)=(\delta_XP)^\dagger$), and satisfies $[\delta_X,\delta_Y]=-\delta_{[X,Y]}$ (8.34). For translations, Lorentz transformations and dilations it is the given physical action; in particular $\delta_dA=(x\cdot\partial+\Delta)A$ [1, proof of Prop. 8.10].

**(S5) Vacuum Ward identity.** [1, (8.31)]: for compact joint products, $\sum_{i=1}^nW(A_1,\dots,\delta_XA_i,\dots,A_n)=0$.

**(S6) Transformation law.** [1, (8.32), (8.33), (8.36), Prop. 8.10]. For a homogeneous finite multiplet $A$ of dimension $\Delta$:
$$\delta_{k_b}A(x)=\big(k_b(x)\cdot\partial+2\Delta(b\cdot x)+2s_{b,x}\big)A(x)+B_{b,A}(x),$$
with $k_b(z)=2(b\cdot z)z-z^2b$. The centred field $B_{b,A}$ is homogeneous of dimension $\Delta-1$, carries one extra vector index, and has the standard affine actions: $U(g)B_{b,A}(x)U(g)^{-1}=\lambda^{\Delta-1}\rho_A(\Lambda)B_{\Lambda b,A}(gx)$ for $g(z)=\lambda\Lambda z+a$. $s_{b,c}$ is the Lorentz component matrix of $m_{b,c}(z)=(b\cdot z)c-(c\cdot z)b$. The iterates $B^{(r)}$ have dimension $\Delta-r$ and at most $4^rN_A$ components. $B_{b,L}=0$, and $t$ is primary.

**(S7) Admission of descendants.** [1, Prop. 8.10]: for $A$ among the original fields, $L$ and their covariant derivatives, every fixed finite family of centred descendants satisfies the intrinsic membership criterion of Assumption 2.1, with joint products, adjoints, locality, covariance, spectrum and affiliated realizations on $\mathcal D$. (S4)–(S6) hold on the polynomial algebra they generate, which is contained in that of the original fields and $L$.

**(S8) Exchange with commutants.** [1, §8.7]: for $P\in\mathcal P_c(O)$ and $C\in\mathcal M(O)'$, $\langle\phi,CP\psi\rangle=\langle P^\dagger\phi,C\psi\rangle$ for $\phi,\psi\in\mathcal D$.

We do **not** use the modular results of [1, §§2.4, 5.6] in the proofs below; see Section 9.

---

## 3. Finite conformal families

### 3.1 Termination

**Lemma 3.1 (fields of negative dimension vanish).** Let $C$ be a finite-component homogeneous field of real dimension $d$, jointly admitted with the original fields in the sense of [1, Assumption 2.1] (for instance a centred descendant, by (S7)).

- (a) If $d<0$ then $C(f)\psi=0$ for all tests $f$ and all $\psi$ in the common domain.
- (b) If $d=0$ then $C(f)\Omega$ is translation invariant for every $f$.

Consequently, for each homogeneous $A$ of dimension $\Delta$, $B^{(r)}_{b_r\dots b_1,A}=0$ for $r>\Delta$, and every nonzero admitted homogeneous field has dimension $\ge0$.

*Proof.* Fix a component $C_j$. By positivity, translation covariance and the spectrum condition (S2), $f\mapsto\|C_j(f)\Omega\|^2$ is a positive-type tempered distribution in the difference variable. By the Bochner–Schwartz theorem,
$$\|C_j(f)\Omega\|^2=\int|\hat f(p)|^2\,d\mu_j(p)$$
for a positive tempered measure $\mu_j$ supported in $\overline{V_+}$.

Dilation covariance and $U_D(s)\Omega=\Omega$ give $W(C_j^\dagger,C_j)(\lambda\xi)=\lambda^{-2d}W(C_j^\dagger,C_j)(\xi)$. Taking Fourier transforms, $\mu_j(\lambda E)=\lambda^{2d}\mu_j(E)$ for Borel $E$ and $\lambda>0$. (Check: for the massless scalar, $d=1$ and $\mu=\delta(p^2)\theta(p^0)d^4p$ scales as $\lambda^2$.) Let $B_r$ be the Euclidean ball of radius $r$ about $0$.

- If $d<0$ and $0<r<1$: $\mu_j(B_r)=r^{2d}\mu_j(B_1)\ge\mu_j(B_1)\ge\mu_j(B_r)$, with strict inequality unless $\mu_j(B_1)=0$. So $\mu_j(B_1)=0$, hence $\mu_j(B_R)=R^{2d}\mu_j(B_1)=0$ for all $R$, and $\mu_j=0$.
- If $d=0$: $\mu_j(B_r)$ is independent of $r$, so $\mu_j$ is carried by $\{0\}$ and $C_j(f)\Omega=\hat f(0)\,\xi_j$ with $\xi_j$ translation invariant.

This proves $C(f)\Omega=0$ when $d<0$. To pass from the vacuum to all of the domain we repeat the argument of [1, proof of Prop. 8.11]. $C(f)$ is a compact joint insertion with densely defined adjoint, hence closable. For a polynomial $P$ localized in a double cone spacelike to ${\rm supp}f$, locality on the common domain gives $C(f)P\Omega=\pm PC(f)\Omega=0$. These vectors are dense by (S3). The closure of the graph of $C(f)$ therefore contains $\mathcal H\times\{0\}$. Since it is an operator graph, $C(f)=0$ on the domain. The statement about chains follows because $B^{(r)}$ is admitted (S7) and has dimension $\Delta-r$ (S6). $\square$

*Remark.* [1] assumes $\Sigma$ bounded below. Lemma 3.1 shows that, in the presence of the other clauses, every nonzero admitted field has dimension $\ge0$. The lemma does not address whether the original labels could have accumulating dimensions.

### 3.2 The stabilizer representation

For an original homogeneous multiplet $A$ (or $A=L$), let $V_A$ be the finite-dimensional space spanned by the components of $A$ and of all its centred descendants $B^{(r)}_{\cdot,A}$, $0\le r\le\lfloor\Delta\rfloor$, modulo linear field identities. By Lemma 3.1 and (S6), $\dim V_A\le\sum_{r\le\Delta}4^rN_A<\infty$. Write $\Phi=(\Phi_1,\dots,\Phi_N)^{\mathsf T}$ for a basis of fields of $V_A$, arranged as a column; each $\Phi_a$ is homogeneous of dimension $\Delta_a$.

The *stabilizer subalgebra* $\mathfrak p_0\subset\mathfrak{so}(4,2)$ consists of the conformal Killing fields vanishing at $0$. It is spanned by $d$, $m_{b,c}$ and $k_b$. For any conformal Killing field $X$ and point $x$, let $Y_X(x)\in\mathfrak p_0$ be the recentred field $z\mapsto X(z+x)-X(x)$. For example, $Y_{k_b}(x)=2(b\cdot x)\,d+2m_{b,x}+k_b$, by the identity $k_b(z-x)=k_b(z)-2(b\cdot x)z-2m_{b,x}(z)+k_b(x)$ (checked in `verify.py` [06]).

**Proposition 3.2.** There is a linear map $d\rho:\mathfrak p_0\to\mathrm{End}(\mathbb C^N)$ such that, for every conformal Killing field $X$,
$$\delta_X\Phi(x)=X(x)\cdot\partial\Phi(x)+M_X(x)\Phi(x),\qquad M_X(x)=d\rho\big(Y_X(x)\big),\qquad(3.1)$$
as an identity of insertions on $\mathcal D$; here $(M\Phi)_a=\sum_bM_{ab}\Phi_b$. Moreover:

- $d\rho([X,Y])=[d\rho(X),d\rho(Y)]$ for the vector-field bracket;
- $d\rho(d)=\mathrm{diag}(\Delta_1,\dots,\Delta_N)$, with eigenvalue $\Delta-r$ on depth-$r$ descendants;
- $d\rho(m_{b,c})$ is the finite-dimensional Lorentz action $s_{b,c}$;
- $(d\rho(k_b)\Phi)_a=B_{b,\Phi_a}$, and $d\rho(k_b)$ is nilpotent.

*Proof.* For translations, Lorentz transformations and dilations, (3.1) is the given affine action on each homogeneous family member (S4, S6), with $d\rho(d)=$ dimension and $d\rho(m)=$ Lorentz matrix. For $k_b$ it is (S6) together with the definition of the next descendant: the centred flux at $x$ of the depth-$r$ field is the depth-$(r+1)$ field [1, §8.8]. Translation covariance of $B$ (S6) makes $d\rho(k_b)$ independent of $x$. By linearity in $X$, (3.1) holds for all $X$.

It remains to check the bracket relation. The Ward variation acts with the coordinates held fixed and commutes with differentiation [1, proof of Prop. 8.9]. Expanding $\delta_X\delta_Y\Phi-\delta_Y\delta_X\Phi$ with (3.1) and comparing with $-\delta_{[X,Y]}\Phi$ (8.34) gives
$$M_{[X,Y]}=X(M_Y)-Y(M_X)+[M_X,M_Y]$$
(the first-order terms cancel by the vector-field bracket). For $X,Y\in\mathfrak p_0$ evaluate at $x=0$, where $X(0)=Y(0)=0$. This gives $d\rho([X,Y])=[d\rho(X),d\rho(Y)]$. Matrix identities are read on $V_A$, where field identities have been divided out; a polynomial-coefficient combination of components that vanishes as an insertion vanishes coefficientwise, by translation covariance.

Nilpotency: $[d,k_b]=k_b$ gives $[d\rho(d),d\rho(k_b)]=d\rho(k_b)$, i.e. $(\Delta_a-\Delta_b-1)\,d\rho(k_b)_{ab}=0$. So $d\rho(k_b)_{ab}\neq0$ only if $\Delta_a=\Delta_b+1$. The $\Delta_a$ take finitely many values, so a product of more than $N$ factors $d\rho(k_{b_i})$ vanishes. $\square$

**Raising and lowering (one matrix, two readings).** The relation $d\rho(k_b)_{ab}\neq0\Rightarrow\Delta_a-\Delta_b=1$ is read in two dual ways.

- *On component columns* $v\in\mathbb C^N$ (the representation space on which the matrices act, $v\mapsto d\rho(k_b)v$): the basis vector $e_b$, a $d\rho(d)$-eigenvector with eigenvalue $\Delta_b$, is sent into the eigenspace with eigenvalue $\Delta_b+1$. This is the raising expressed by $[d\rho(d),d\rho(k_b)]=d\rho(k_b)$.
- *On field labels* (the substitution $\Phi_a\mapsto\sum_bd\rho(k_b)_{ab}\Phi_b=B_{b,\Phi_a}$): the label $\Phi_a$ of dimension $\Delta_a$ is replaced by labels of dimension $\Delta_a-1$. This is the lowering of dimensions by centred descendants.

On test-function coefficients, which pair with the labels (Table 3.1, C5), the transpose $d\rho(k_b)^{\mathsf T}$ acts and again lowers the slot dimension. In the free scalar, `verify.py` [56] checks all three readings: $d\rho(k_b)e_\phi$ lies in the $\partial\phi$ eigenspace (eigenvalue 2), while the label $\partial_\mu\phi$ goes to $2b_\mu\phi$.

In the free scalar, `verify.py` [15]–[22] and [54]–[55] confirm (S6) and Proposition 3.2 explicitly. $B_{b,\phi}=0$ and $B_{b,\partial_\mu\phi}=2b_\mu\phi$. The chains of $\partial^\alpha\phi$ for $|\alpha|\le3$ are nonzero exactly up to depth $|\alpha|$, and $B^{(2)}$ is symmetric (i.e. $[d\rho(k_b),d\rho(k_c)]=0$). Also $B_{b,\phi^2}=0$, and $B_{b,\phi\partial_\mu\phi}=2b_\mu\phi^2$. For the multiplet $(\partial_\mu\phi,\phi)$, $d\rho$ is a homomorphism on all 55 pairs of basis elements of $\mathfrak p_0$ [55].

### 3.3 Conventions and the finite transformation law

**Table 3.1 (conventions, used everywhere below).**

| | Object | Convention |
|---|---|---|
| (C1) | Group action on points | $\widetilde G$ acts locally from the left, $x\mapsto gx$, through $\widetilde G\to SO_0(4,2)$. For a conformal Killing field $X$, $e^{tX}$ is the element whose point map is the time-$t$ flow of $X$. Then $(g_1g_2)x=g_1(g_2x)$, and the group Lie bracket is $-[X,Y]$ in terms of the vector-field bracket. Dilation: $g_sx=e^sx$ is $e^{sd}$. Special conformal: $e^{k_b}x=\sigma_b(x)=(x-bx^2)/(1-2b\cdot x+b^2x^2)$ [53]. |
| (C2) | Ward derivation on fields | $\delta_X\Phi=X\cdot\partial\Phi+M_X\Phi$, $M_X(x)=d\rho(Y_X(x))$, $d\rho$ a homomorphism for the vector-field bracket, $d\rho(d)=+\mathrm{diag}(\Delta_a)$; so $\delta_d=x\cdot\partial+\Delta$ on a primary, as in (2.1). Then $[\delta_X,\delta_Y]=-\delta_{[X,Y]}$, matching [1, (8.34)]. |
| (C3) | Cocycle | $t_a$ is the translation by $a$. For $g$ regular at $x$, $h(g,x):=t_{gx}^{-1}\,g\,t_x\in\widetilde P_0$, i.e. $h(g,x)z=g(z+x)-gx$. It satisfies $h(g_1g_2,x)=h(g_1,g_2x)\,h(g_2,x)$ and $h(e,x)=e$; for $g$ in the affine group, $h(g,x)$ is the linear part of $g$. |
| (C4) | Action on component columns (field labels) | $\tilde\rho:\widetilde P_0\to GL(N)$ is the anti-homomorphism, $\tilde\rho(h_1h_2)=\tilde\rho(h_2)\tilde\rho(h_1)$, with $\tilde\rho(e^{tY})=e^{t\,d\rho(Y)}$. The multiplier is $R(g,x):=\tilde\rho(h(g,x))$, and the intended implementation is $U(g)\Phi(x)U(g)^*=R(g,x)\Phi(gx)$. It satisfies $R(g_1g_2,x)=R(g_2,x)R(g_1,g_2x)$. Dilation: $R(g_s,x)=e^{s\,d\rho(d)}$. |
| (C5) | Dual action on test functions | $\Phi(f)=\sum_a\int f_a\Phi_a$. Then $\rho(h):=\tilde\rho(h)^{\mathsf T}$ is a homomorphism of $\widetilde P_0$, and $(T_gf)(y)=\big|\det\partial(g^{-1})(y)\big|\;\rho\big(h(g,g^{-1}y)\big)f(g^{-1}y)$. This is the *transpose* of the column multiplier; it is not the contragredient. For a scalar primary of dimension $\Delta$, $\rho(h(g,x))=|\det\partial g(x)|^{\Delta/4}$, and $(T_gf)(y)=|\det\partial(g^{-1})(y)|^{1-\Delta/4}f(g^{-1}y)$. |

In (C4) the inversion $h\mapsto h^{-1}$ never enters. The order reversal in $R(g_1g_2,x)=R(g_2,x)R(g_1,g_2x)$ is what an action on operators produces: conjugating $R(g_2,x)\Phi(g_2x)$ by $U(g_1)$ multiplies on the right. Transposition turns the anti-cocycle into a cocycle for the coefficients.

*Dilation check.* For $g_s$, $h(g_s,x)=g_s$, $|\det\partial(g_s^{-1})|=e^{-4s}$ and $\rho(g_s)=e^{s\,d\rho(d)}$. For a primary, (C5) gives $(T_{g_s}f)(y)=e^{(\Delta-4)s}f(e^{-s}y)$, which is (2.1). The contragredient choice $\tilde\rho(h)^{-\mathsf T}$ would give $e^{-(4+\Delta)s}f(e^{-s}y)$, the infinitesimal action $x\cdot\partial-\Delta$, and the norm factor $\|\Phi(T_{g_s}f)\Omega\|^2=e^{-4\Delta s}\|\Phi(f)\Omega\|^2$ by the scaling of Lemma 3.1. `verify.py` [63], [66], [67] confirm all three failures, so the contragredient choice is excluded.

**Lemma 3.3 (finite transformation law).** For every compact $K\subset\mathbb R^4$ there is an identity neighbourhood $N_K\subset\widetilde G$ such that each $g\in N_K$ is regular on a neighbourhood of $K$ and $h(g,x)$ lies in a fixed identity neighbourhood of $\widetilde P_0$ for $x\in K$. For $f\in C_c^\infty(K,\mathbb C^N)$, define $T_gf$ by (C5) and $\alpha_g(\Phi(f)):=\Phi(T_gf)$. Then:

1. $T_{g_1}T_{g_2}=T_{g_1g_2}$ wherever both sides are defined, and $T_e=1$.
2. $(g,f)\mapsto T_gf$ is continuous into $C_c^\infty$ with supports in a fixed compact set.
3. $\frac{d}{dt}T_{e^{tX}}f\big|_{t=0}=\widehat Xf$, where
$$\widehat Xf=-\partial_\mu(X^\mu f)+M_X^{\mathsf T}f,\qquad\text{equivalently}\qquad\Phi(\widehat Xf)=(\delta_X\Phi)(f).\qquad(3.2)$$
In particular $\frac{d}{dt}T_{e^{tX}}=\widehat X\,T_{e^{tX}}$.

For joint kernels, $T_g^{\otimes n}$ acts slotwise.

*Proof.* (1) Put $z=(g_1g_2)^{-1}y$. By (C5), $T_{g_1}T_{g_2}f(y)$ equals
$$|\det\partial g_1^{-1}(y)|\,|\det\partial g_2^{-1}(g_1^{-1}y)|\;\rho(h(g_1,g_2z))\,\rho(h(g_2,z))\,f(z).$$
The chain rule gives $|\det\partial(g_1g_2)^{-1}(y)|$ for the Jacobians. The cocycle (C3) and the homomorphism property of $\rho$ give $\rho(h(g_1g_2,z))$. (2) is clear from smoothness of $(g,x)\mapsto h(g,x)$ on the big cell. (3) For $g_t=e^{tX}$: $\frac{d}{dt}g_t^{-1}y|_0=-X(y)$; $\frac{d}{dt}|\det\partial g_t^{-1}(y)||_0=-(\partial\cdot X)(y)$; and $\frac{d}{dt}h(g_t,x)|_0$ is the flow generator $z\mapsto X(z+x)-X(x)=Y_X(x)$, so $\frac{d}{dt}\rho(h(g_t,x))|_0=d\rho(Y_X(x))^{\mathsf T}=M_X(x)^{\mathsf T}$. This gives the first form of (3.2). Integrating by parts, $\int\big(-\partial_\mu(X^\mu f)+M_X^{\mathsf T}f\big)^{\mathsf T}\Phi=\int f^{\mathsf T}(X\cdot\partial\Phi+M_X\Phi)$, which is the second form by (3.1). The last statement follows from (1): $T_{e^{(t+\epsilon)X}}=T_{e^{\epsilon X}}T_{e^{tX}}$. $\square$

The formula is the classical construction of conformally covariant fields from finite-dimensional representations of the stability group [27]; see also [33]. Since $\tilde\rho(e^{k_c})=e^{d\rho(k_c)}$ is polynomial (by nilpotency), every formula is explicit. For a hermitian structure $\Phi_a^\dagger=\sum_bC_{ab}\Phi_b$, preservation of adjunction by $\delta_X$ (S4) gives $C\overline{M_X}=M_XC$; hence $T_g$ commutes with the conjugation on kernels, and $\alpha_g(P^\dagger)=(\alpha_gP)^\dagger$.

*Explicit factorization.* Near $e$, every $h\in\widetilde P_0$ factorizes as $h=L_\Lambda D_\lambda\sigma_c$ (Lorentz, dilation, special conformal). Hence
$$R(g,x)=\tilde\rho(\sigma_c)\,\tilde\rho(D_\lambda)\,\tilde\rho(L_\Lambda)=e^{d\rho(k_c)}\,\lambda^{d\rho(d)}\,\tilde\rho(L_\Lambda),$$
where $\lambda\Lambda=\partial g(x)$ and $c$ is read from the second-order Taylor term of $h(g,x)$: $\tfrac12\partial^2g(x)[z,z]=\partial g(x)\,k_c(z)$. For the affine group $c=0$, and $R$ is the given similarity action $\lambda^{d\rho(d)}\rho_A(\Lambda)$ of (S6).

**Example 3.4 (free massless scalar; the multiplet $(\partial\phi,\phi)$).** Let $\phi$ be the free massless scalar, $\Delta=1$, and $U$ its known second-quantized conformal representation, with $U(g)\phi(x)U(g)^*=|\det\partial g(x)|^{1/4}\phi(gx)$.

- *Scalar.* (C5) gives $T_gf=|\det\partial g^{-1}|^{3/4}f\circ g^{-1}$, and $\|\phi(T_gf)\Omega\|=\|\phi(f)\Omega\|$ because $\phi(T_gf)=U(g)\phi(f)U(g)^*$ and $U(g)\Omega=\Omega$. Numerically, in momentum space ($\|\phi(F)\Omega\|^2=\int\frac{d^3k}{(2\pi)^32|k|}|\hat F(|k|,k)|^2$), the ratio of the norms is $1$ to ten digits for $e^{0.3d}$, for $\sigma_b$ with $b=(0.3,0,0,0)$, and for their composite [65]. The contragredient choice gives the ratio $e^{-1.2}=e^{-4\Delta s}$ for the dilation and $0.797$ for $\sigma_b$ [66].
- *Multiplet.* Take the column $\Phi=(\partial_0\phi,\dots,\partial_3\phi,\phi)^{\mathsf T}$, dimensions $(2,2,2,2,1)$. Differentiating the scalar law gives the column multiplier
$$R(g,x)=\begin{pmatrix}J^{1/4}(\partial g)^{\mathsf T}&\partial(J^{1/4})\\0&J^{1/4}\end{pmatrix}(x),\qquad J=|\det\partial g|.$$
Here $d\rho(d)=\mathrm{diag}(2,2,2,2,1)$, $d\rho(m_\omega)=\mathrm{diag}(\omega^{\mathsf T},0)$, and $d\rho(k_c)$ has the single nonzero column $2c_\mu$ in the $\phi$ slot, so $d\rho(k_c)^2=0$. `verify.py` checks that $\tilde\rho(h(g,x))$ computed from $d\rho$ alone by the factorization equals this $R(g,x)$ for dilations, special conformal maps, Lorentz transformations and composites (to $10^{-14}$) [58]. Since $\Phi(f)=\phi\big(f_4-\partial_\mu f^\mu\big)$, the column action must commute with this reduction; it does, to $10^{-11}$ [68]. The vacuum norm of $\Phi(T_gf)$ equals that of $\Phi(f)$ for $\sigma_b$ to $2\cdot10^{-10}$, while the contragredient choice changes it by a factor $0.676$ [69].

### 3.4 Targeted checks of Lemma 3.3

`verify.py` [53]–[69] tests Table 3.1 and Lemma 3.3 directly.

- **(a) Infinitesimal action.** For a scalar of symbolic dimension $\Delta$, $\frac{d}{dt}T_{e^{tX}}f|_0=-\partial\cdot(Xf)+\frac\Delta4(\partial\cdot X)f$ for translations, boosts, rotations, the dilation and special conformal fields; this is the smeared form of $X\cdot\partial+\frac\Delta4\partial\cdot X$, i.e. of $x\cdot\partial+\Delta$, $k_b\cdot\partial+2\Delta(b\cdot x)$ (exact, [62]). The contragredient weight gives $x\cdot\partial-\Delta$ [63]. For the multiplet, $\frac{d}{dt}R(e^{tX},x)|_0=M_X(x)$ for $p,m,d,k$ [64], and $M_{k_b}$ reproduces (8.36) with $B_{b,\partial\phi}=2b_\mu\phi$ [54].
- **(b) Composition.** $R(g_1g_2,x)=R(g_2,x)R(g_1,g_2x)$ [59] and $T_{g_1}T_{g_2}=T_{g_1g_2}$ for scalars ($\Delta=1$, $2.3$) and for the multiplet [60], for the pairs (dilation, special conformal), (special conformal, dilation), two special conformal maps, (Lorentz, special conformal), and (special conformal, Lorentz∘dilation). The contragredient formula is a homomorphism for scalars (with the wrong weight) but not for the multiplet: relative defect $8.6\%$ [61].
- **(c), (d)** as in Example 3.4: [65]–[69].

---

## 4. Finite invariance of the vacuum distributions

Let $\mathfrak F$ be the union of the families $V_A$ of Section 3.2, for $A$ ranging over the original homogeneous multiplets, their covariant derivatives, and $L$. By (S2) and (S7), all members of $\mathfrak F$ are compact joint polynomials in the original fields and $L$ and act on the one domain $\mathcal D$. We do **not** add further admitted families. For bounded open $G$, let $\mathcal P_c(G)$ be the polynomials in members of $\mathfrak F$ smeared with compact joint kernels supported in $G^n$; each element involves finitely many members of $\mathfrak F$. Set $\mathcal D_0(G)=\mathrm{span}\{P\Omega:P\in\mathcal P_c(G)\}\subset\mathcal D$. By (S3), $\mathcal D_0(G)$ is dense.

**Proposition 4.1.** Let $G$ be bounded open, and let $g\in\widetilde G$ be joined to $e$ by a $C^1$ path $\gamma$ such that every $\gamma(t)$ is regular on a fixed compact neighbourhood of $\overline G$ and the Lemma 3.3 calculus is defined along $\gamma$ (for instance $g=\exp X$ with $X$ small). Then $W(\alpha_gP)=W(P)$ for all $P\in\mathcal P_c(G)$. Here $W(P)=\langle\Omega,P\Omega\rangle$, and $\alpha_g$ is the composite of the small-step maps of Lemma 3.3 along $\gamma$.

*Proof.* Take first $\gamma(t)=e^{tX}$, $t\in[0,1]$, and put $\varphi(t)=W(\alpha_{e^{tX}}P)$. By Lemma 3.3(1),(3), $\frac{d}{dt}T_{e^{tX}}^{\otimes n}h=\widehat X^{(\Sigma)}T^{\otimes n}_{e^{tX}}h$ in $C_c^\infty(K^n)$ for a fixed compact $K$, where $\widehat X^{(\Sigma)}$ is the slotwise sum. The vacuum distribution is continuous on $C_c^\infty(K^n)$ (S2). So $\varphi$ is $C^1$, and by the second form of (3.2),
$$\varphi'(t)=\sum_iW\big(\dots,\delta_X(\cdot)_i,\dots\big)\big[T^{\otimes n}_{e^{tX}}h\big]=0$$
by the vacuum Ward identity (S5), applied to the compact joint product $\alpha_{e^{tX}}P$. Polynomials are finite sums of words, and words with adjoint slots are covered because $\mathfrak F$ is closed under adjunction (S6, S7). A general path is subdivided into small steps $\gamma(t_{i+1})\gamma(t_i)^{-1}=\exp X_i$. $\square$

The only property of $T_g$ used here is (3.2): the derivative of the finite law must be exactly the smeared Ward derivation of [1]. This is where the convention of (C5) matters. With the contragredient choice, $\widehat X$ would be the smeared form of $X\cdot\partial-\frac\Delta4\partial\cdot X$ (plus the transposed nilpotent part), (S5) would not apply, and the conclusion would be false, as the free scalar shows (Example 3.4).

*Computation.* For two-point functions, Proposition 4.1 contains the identity $(gx-gy)^2=(x-y)^2/(\Omega_x\Omega_y)$ with $|\det\partial g/\partial x|=\Omega_x^{-4}$ for special conformal maps. `verify.py` [24]–[26] checks it, including the negative control that the infinitesimal identity fails for unequal dimensions.

---

## 5. Theorem A: the unitary representation of $\widetilde{SU(2,2)}$

**Theorem A.** Assume [1, Assumption 2.1], and hence the results (S1)–(S8). Let $\widetilde G$ be the universal covering group of $SU(2,2)$ (equivalently of $SO_0(4,2)$). Then there is a unique strongly continuous unitary representation $U$ of $\widetilde G$ on $\mathcal H$ with the following properties.

1. $U(g)\Omega=\Omega$ for all $g$.
2. $U\circ\iota=U_0$, where $\iota:\widetilde{\mathcal P}\to\widetilde G$ is the homomorphism integrating the inclusion of the Poincaré × dilation Lie algebra. So $U$ extends the given representation.
3. (Local field covariance.) If $G$ is bounded open and $g$ is joined to $e$ by a path as in Proposition 4.1, then $U(g)\mathcal D_0(G)=\mathcal D_0(gG)$, and for $P\in\mathcal P_c(G)$
$$U(g)P\Omega=(\alpha_gP)\Omega,\qquad U(g)PU(g)^*=\alpha_g(P)\ \text{ on }\mathcal D_0(gG').\qquad(5.1)$$
The second identity holds whenever $G'\supset G$ is bounded and the same path is admissible for $G'$. On single fields, (5.1) reads $U(g)\Phi(x)U(g)^*=R(g,x)\Phi(gx)$ with $R$ from (C4).
4. The joint spectrum of the translations lies in $\overline{V_+}$.

*Proof.* **Step 1 (local isometries).** Fix a bounded open $G$ and $g$ admissible for $G$. Define $V_G(g)$ on $\mathcal D_0(G)$ by $V_G(g)P\Omega=(\alpha_gP)\Omega$. Since $\alpha_g$ acts slotwise on kernels by $T_g$, it is multiplicative, and it commutes with $\dagger$ (Section 3.3). By Proposition 4.1,
$$\langle\alpha_gP\,\Omega,\alpha_gQ\,\Omega\rangle=W(\alpha_g(P^\dagger Q))=W(P^\dagger Q)=\langle P\Omega,Q\Omega\rangle.$$
So $V_G(g)$ is well defined (zero vectors go to zero vectors) and isometric. Its range is $\mathcal D_0(gG)$, since $\alpha_{g^{-1}}$ inverts $\alpha_g$ on $\mathcal P_c(gG)$ by Lemma 3.3(1). Both domain and range are dense (S3), so $V_G(g)$ extends to a unitary operator.

*Consistency check of Step 1.* For a single primary field and $g=g_s$, Step 1 asserts $\|\Phi(e^{(\Delta-4)s}f(e^{-s}\cdot))\Omega\|=\|\Phi(f)\Omega\|$. This holds: by Lemma 3.1, $\|\Phi(f)\Omega\|^2=\int|\hat f|^2d\mu$ with $\mu$ homogeneous of degree $2\Delta$, and the substitution $p\mapsto e^{-s}p$ gives the factor $e^{2\Delta s}e^{-2\Delta s}=1$ [67]. For special conformal maps the free-field checks [65], [69] confirm it.

**Step 2 (independence of $G$).** If $G_1\subset G_2$ and $g$ is admissible for $G_2$, then $V_{G_2}(g)$ restricts to $V_{G_1}(g)$ on the dense set $\mathcal D_0(G_1)$, so the two unitaries agree. Fix the unit ball $B_1$ and a connected symmetric identity neighbourhood $N$ such that every $g\in N$ is admissible for $B_R$ with $R=4$. Set $U(g)=V_{B_1}(g)=V_{B_R}(g)$ for $g\in N$.

**Step 3 (local homomorphism and continuity).** Choose a connected symmetric $N'\subset N$ such that $N'N'\subset N$ and $g_2B_1\subset B_2$ for $g_2\in N'$. For $g_1,g_2\in N'$ and $P\in\mathcal P_c(B_1)$:
$$U(g_1)U(g_2)P\Omega=U(g_1)(\alpha_{g_2}P)\Omega=(\alpha_{g_1}\alpha_{g_2}P)\Omega=(\alpha_{g_1g_2}P)\Omega=U(g_1g_2)P\Omega.$$
The second equality uses $\alpha_{g_2}P\in\mathcal P_c(B_2)$ and Step 2 with $B_R\supset B_2$. The third uses Lemma 3.3(1), i.e. $T_{g_1}T_{g_2}=T_{g_1g_2}$ (checked for the multiplet in [60]). By density, $U(g_1)U(g_2)=U(g_1g_2)$. On the dense set $\mathcal D_0(B_1)$, $g\mapsto U(g)P\Omega$ is continuous by Lemma 3.3(2) and the continuity of the vacuum map in the kernel (S2). Since the $U(g)$ are uniformly bounded, $U$ is strongly continuous on $N'$.

**Step 4 (extension).** $\widetilde G$ is connected and simply connected. By the monodromy principle (a continuous local homomorphism defined on a connected identity neighbourhood of a simply connected, locally path-connected group extends uniquely to a continuous homomorphism; see e.g. [9, Ch. II, §VII], [22, §9.5]), $U|_{N'}$ extends uniquely to a strongly continuous unitary representation of $\widetilde G$. This is the step that [3, §1, eq. (1.6)] performs in the setting of nets.

**Properties.**

- (1) $\alpha_g(\mathbf 1)=\mathbf 1$ gives $U(g)\Omega=\Omega$ near $e$, hence everywhere.
- (2) For $g(z)=\lambda\Lambda z+a$ in $\iota(\widetilde{\mathcal P})$ near $e$, $h(g,x)=L_\Lambda D_\lambda$ and $R(g,x)=\lambda^{d\rho(d)}\rho_A(\Lambda)$, which is the given similarity action on fields and descendants (S6) [1, Thm 8.1]. With $U_0\Omega=\Omega$ this gives $U_0(g)P\Omega=(\alpha_gP)\Omega$. So $U\circ\iota$ and $U_0$ agree near $e$, hence on the connected group $\widetilde{\mathcal P}$.
- (3) For a path admissible for $G$, subdivide it into steps that lie in identity neighbourhoods adapted to the compact set $\bigcup_t\gamma(t)\overline G$. Apply Step 2 to the translated regions and compose. This gives $U(g)P\Omega=(\alpha_gP)\Omega$, which incidentally shows that the right side depends only on $g$. For the operator identity, if $P\in\mathcal P_c(G)$ and $Q\in\mathcal P_c(G')$, then $U(g)PQ\Omega=\alpha_g(PQ)\Omega=\alpha_g(P)\alpha_g(Q)\Omega=\alpha_g(P)U(g)Q\Omega$.
- (4) The translations are those of $U_0$.
- Uniqueness: any representation satisfying (3) for $g$ near $e$ agrees with $U$ on dense sets near $e$, hence everywhere. $\square$

**Corollary 5.2.**

- (a) For every conformal Killing field $X$ and $P\in\mathcal P_c(G)$, $P\Omega$ is a $C^1$ vector for $U(e^{tX})$ and $\frac{d}{dt}U(e^{tX})P\Omega|_{0}=(\delta_XP)\Omega$. So the self-adjoint generators of $U$ extend the operators defined on $\mathcal D_0(G)$ by the Ward derivations of [1]. In particular the special conformal generators $K_\mu$ are self-adjoint generators of one-parameter subgroups of $U$.
- (b) With $K_0$ normalized so that $P_0,D,K_0$ span the time-Möbius $\mathfrak{sl}(2,\mathbb R)$ with $P_0\leftrightarrow\partial_t$ and $K_0\leftrightarrow t^2\partial_t$, we have $K_0\ge0$ and $R_0=\tfrac12(P_0+K_0)\ge0$.

*Proof.* (a) follows from Lemma 3.3(3), (5.1), and continuity of the vacuum map. (b) In $\widetilde{SL(2,\mathbb R)}\subset\widetilde G$ (the analytic subgroup), $\mathrm{Ad}(\exp\pi R_0)P_0=K_0$ (`verify.py` [14]). So $dU(K_0)=U(r)\,dU(P_0)\,U(r)^*\ge0$ with $r=\exp\pi R_0$. The Gårding space of $U$ is a core for $dU(R_0)$, and on it $\langle\psi,dU(R_0)\psi\rangle=\tfrac12\langle\psi,dU(P_0)\psi\rangle+\tfrac12\langle\psi,dU(K_0)\psi\rangle\ge0$. $\square$

*Remarks.*

1. **What is new, and what is not.** Lüscher and Mack [23] proved that a Wightman theory whose Euclidean Green functions are invariant under the Euclidean conformal group carries a unitary representation of the universal cover of the Minkowski conformal group. Brunetti, Guido and Longo [3, §1] take as *input* a local covariant action $\alpha_g$ on a net together with local unitaries satisfying $U(g)A\Omega=\alpha_g(A)\Omega$ [3, eq. (1.6)], and obtain the global representation and the extended net [3, Prop. 1.10]. Steps 2–4 above are this standard passage, adapted to field polynomials. What we supply is the input: the finite field action $\alpha_g$ (Lemma 3.3), constructed from the *local* Ward identities (S4)–(S6) proved in [1] rather than assumed, and its vacuum invariance (Proposition 4.1) from [1, (8.31)]. Fields need not be quasi-primary: the nilpotent centred descendants are handled by Lemma 3.1 and Proposition 3.2. The key point is the termination Lemma 3.1, which makes the stabilizer representation finite-dimensional, so that the finite law has polynomial dependence on the special conformal parameters.
2. **Decomposition.** Mack's classification [25] of the unitary positive-energy irreducible representations of $\widetilde{SU(2,2)}$ applies to the irreducible constituents of $U$. We do not decompose $U$, which may be a direct integral (compare [1, §5.6] for the time-Möbius subgroup). Unitarity bounds for the primary fields of the theory then follow along the lines of [25], [26]. We use these bounds only as computations in `verify.py` [27]–[29].
3. **Where the clauses of Assumption 2.1 enter.** Finiteness of $V_A$ uses finite scaling support, finite multiplicities and Lemma 3.1. Density uses Reeh–Schlieder, which needs the spectrum condition and locality. Unitarity of $V_G(g)$ uses positivity. No duality, split property, energy bound, additivity, or uniqueness of the vacuum is used.

---

## 6. The bounded net

### 6.1 Field-generated nets and the hypothesis (H-gen)

For a double cone $O$ and a bounded open $G\supset\overline O$, define the *weak commutant on the local domain*
$$\mathcal P_c(O)^\natural_G=\{C\in\mathcal B(\mathcal H):\langle\phi,CP\psi\rangle=\langle P^\dagger\phi,C\psi\rangle\ \ \forall\phi,\psi\in\mathcal D_0(G),\ P\in\mathcal P_c(O)\},$$
and $\mathcal M_F^G(O):=(\mathcal P_c(O)^\natural_G)'$. This is a von Neumann algebra, as the commutant of a $*$-invariant set. By (S8), $\mathcal M(O)'\subset\mathcal P_c(O)^\natural_G$. Hence
$$\mathcal M_F^G(O)\subset\mathcal M(O).\qquad(6.1)$$

**Definition 6.1 (added hypothesis (H-gen)).** For every double cone $O$ and every bounded open $G\supset\overline O$, $\mathcal M_F^G(O)=\mathcal M(O)$.

This is a precise form of "the bounded net is generated by the physical fields" (the original fields, $L$ and their jointly constructed descendants, Section 4). It is in the spirit of the field–algebra correspondence studied by Driessler, Summers and Wichmann [12] and by Fredenhagen and Hertel [16]. It is **not** part of [1, Assumption 2.1], and it is not hidden in any definition below.

### 6.2 Theorem B

**Theorem B.** Assume [1, Assumption 2.1]. Let $U$ be as in Theorem A.

- (i) (Unconditional.) Let $O$ be a double cone and $G\supset\overline O$ bounded open, and let $g\in\widetilde G$ be joined to $e$ by a path admissible for $G$ (Proposition 4.1). Then $U(g)\mathcal M_F^G(O)U(g)^*=\mathcal M_F^{gG}(gO)$, and $gO$ is a double cone.
- (ii) (Conditional on (H-gen).) Under the same conditions, $U(g)\mathcal M(O)U(g)^*=\mathcal M(gO)$. In particular, for every double cone $O$ there is an identity neighbourhood $N_O$ with $U(g)\mathcal M(O)U(g)^*=\mathcal M(gO)$ for $g\in N_O$. On the universal cover, the identity holds for every $g$ reached by a path along which the images of a neighbourhood of $\overline O$ stay bounded.

*Proof.* (i) By Theorem A(3), $U(g)\mathcal D_0(G)=\mathcal D_0(gG)$, and $\alpha_g$ is a bijection $\mathcal P_c(O)\to\mathcal P_c(gO)$ that commutes with $\dagger$. Let $C\in\mathcal P_c(O)^\natural_G$, $\phi'=U(g)\phi$ and $\psi'=U(g)\psi$ with $\phi,\psi\in\mathcal D_0(G)$. By (5.1),
$$\langle\phi',U(g)CU(g)^*\alpha_g(P)\psi'\rangle=\langle\phi,CP\psi\rangle=\langle P^\dagger\phi,C\psi\rangle=\langle\alpha_g(P)^\dagger\phi',U(g)CU(g)^*\psi'\rangle.$$
So $U(g)\mathcal P_c(O)^\natural_GU(g)^*=\mathcal P_c(gO)^\natural_{gG}$, and taking commutants gives the claim. A conformal map regular on a neighbourhood of a closed double cone preserves the causal structure there. It therefore maps the double cone with tips $a,b$ onto the double cone with tips $ga,gb$.

(ii) Combine (i) with (H-gen) for $(O,G)$ and for $(gO,gG)$. A small $g$ is admissible for a fixed $G\supset\overline O$. $\square$

*Remark (what is not claimed).* Without (H-gen) we only know $\mathcal M_F^G(O)\subset\mathcal M(O)\subset\mathcal M_F(O')'$, where $\mathcal M_F(O')$ is generated by the $\mathcal M_F^{G_1}(O_1)$ with $O_1\subset O'$. The right inclusion follows from bounded locality and (6.1). We do not know whether the given net can be strictly larger than a field-generated one in a way that breaks conformal covariance. We give no example, and we regard the necessity of (H-gen) as **open**.

### 6.3 A sufficient criterion and the free scalar

**Proposition 6.4.** Suppose that for every double cone $O$ there is a set $\mathfrak B(O)$ of Hermitian polynomials $P=P^\dagger\in\mathcal P_c(O)$ with two properties:

- (a) $P|_{\mathcal D_0(G)}$ is essentially self-adjoint for every bounded open $G\supset\overline O$;
- (b) the net $\mathcal N(O)=\{e^{i\overline P}:P\in\mathfrak B(O)\}''$ satisfies Haag duality for double cones, $\mathcal N(O)=\mathcal N(O')'$, where $\mathcal N(O')$ is generated by the $\mathcal N(O_1)$ with $O_1\subset O'$.

Then (H-gen) holds, and $\mathcal M(O)=\mathcal N(O)$.

*Proof.* Let $C\in\mathcal P_c(O)^\natural_G$ and $P\in\mathfrak B(O)$. For $\psi\in\mathcal D_0(G)$, the functional $\phi\mapsto\langle P\phi,C\psi\rangle=\langle\phi,CP\psi\rangle$ is bounded on $\mathcal D_0(G)$. So $C\psi\in\mathrm{Dom}((P|_{\mathcal D_0(G)})^*)=\mathrm{Dom}(\overline P)$ and $\overline PC\psi=CP\psi$. Graph-norm approximation gives $C\overline P\subset\overline PC$, so $C$ commutes with $e^{i\overline P}$. Hence $\mathcal P_c(O)^\natural_G\subset\mathcal N(O)'$, i.e. $\mathcal N(O)\subset\mathcal M_F^G(O)$.

Applying the same argument to $C\in\mathcal M(O)'\subset\mathcal P_c(O)^\natural_G$ (S8) gives $\mathcal N(O)\subset\mathcal M(O)$. Bounded locality gives $\mathcal M(O)\subset\mathcal M(O_1)'\subset\mathcal N(O_1)'$ for $O_1\subset O'$, so $\mathcal M(O)\subset\mathcal N(O')'=\mathcal N(O)$. Together with (6.1):
$$\mathcal N(O)\subset\mathcal M_F^G(O)\subset\mathcal M(O)\subset\mathcal N(O).\qquad\square$$

**Proposition 6.5 (the free scalar satisfies (H-gen)).** Take the full free massless scalar of [1, §2.2]: the Fock space, the net $\mathcal M(O)=\{e^{i\phi(f)}:f\in C_c^\infty(O,\mathbb R)\}''$, and Wick monomials as original fields. Then (H-gen) holds. Hence, by Theorem B(ii), $\mathcal M$ is locally conformally covariant under the $U$ of Theorem A.

In this example $U$ is the second quantization of the irreducible positive-energy representation of $\widetilde{SU(2,2)}$ with lowest weight $\Delta=1$, $j_1=j_2=0$ [25]. On single fields it acts by Example 3.4. On scalar primaries of dimension $\Delta$ the quadratic Casimir is $\propto\Delta(\Delta-4)$ (`verify.py` [12]). For this example the result is classical; the content of the Proposition is that our general hypothesis (H-gen) holds there.

*Proof.* Take $\mathfrak B(O)=\{\phi(f):f\in C_c^\infty(O,\mathbb R)\}$.

- (a) The vectors of $\mathcal D_0(G)$ are finite-particle vectors, since Wick monomials change the particle number by a bounded amount. They form a dense set (S3), invariant under $\phi(f)$. For a vector $\psi$ with at most $n$ particles, $\|\phi(f)^k\psi\|\le(\sqrt2\|f\|_1)^k\sqrt{(n+k)!/n!}\,\|\psi\|$, where $\|f\|_1$ is the one-particle norm (as in [32, §X.7, proof of Thm X.41]). So these vectors are analytic for $\phi(f)$ (`verify.py` [52]), and Nelson's analytic-vector theorem [29], [32, Thm X.39] gives essential self-adjointness on $\mathcal D_0(G)$.
- (b) $e^{i\overline{\phi(f)}}$ are the Weyl operators, so $\mathcal N=\mathcal M$. Haag duality for double cones of the free massless scalar net is known: Araki [2], Hislop–Longo [21, §3, Cor. 2]; [1, §2.2] uses the latter.

Proposition 6.4 applies. $\square$

---

## 7. Sharpness: a map against Assumption 2.1

We label the clauses of [1, Assumption 2.1] as follows:

- (a) positivity / unitarity;
- (b) spectrum condition;
- (c) Poincaré covariance and locality of the fields;
- (d) dilation-invariant vacuum;
- (e) discrete, bounded-below $\Sigma$ with finite multiplicities;
- (f) finite scaling support;
- (g) bounded local net with affiliation;
- (h) $T$ and the virial $V$ among the original fields, with the compact-flux Ward identities (local dilatation current).

**Proposition 7.1 (shift-invariant Wick subalgebra).** Let the original fields be the Wick polynomials in derivatives $\partial^\alpha\phi$, $|\alpha|\ge1$, of the free massless scalar.

- (1) This field algebra contains no Lorentz scalar of dimension $2$ and no Lorentz vector of dimension $3$.
- (2) On shell, every symmetric conserved dimension-four tensor in it that is quadratic in $\phi$ is a multiple $aT^{\rm can}$, with trace $-a(\partial\phi)^2$.

Hence clause (h) fails for this list of original fields: there is no traceless conserved $T$ and no original $V$ with $T^\mu{}_\mu=\partial\cdot V$. Clauses (a)–(f) hold.

*Proof.* (1) A dimension-$n$ monomial is a product of blocks $\partial^{\alpha_i}\phi$ of dimension $1+|\alpha_i|\ge2$. In dimension 2 the only block is $\partial_\mu\phi$, with one index. In dimension 3 the only block is $\partial_\mu\partial_\nu\phi$, with two indices. Contractions with $\eta$ remove indices two at a time and $\epsilon$ removes four, so parity forbids a scalar in dimension 2 and a vector in dimension 3.

(2) The only quadratic symmetric dimension-four tensors are $a\,\partial_\mu\phi\partial_\nu\phi+b\,\eta_{\mu\nu}(\partial\phi)^2$. Linear terms are of the form $\partial\partial\Box\phi$ and vanish on shell. Their divergence on shell is $(a+2b)\,\partial^\mu\phi\,\partial_\mu\partial_\nu\phi$, so $b=-a/2$, and the trace is $-a(\partial\phi)^2$. $\square$

(`verify.py` [42]–[46], with the negative control [44]: the full algebra has $\phi^2$ and $\phi\partial\phi$.)

*Credit and caveat.* That the shift-invariant theory lacks the virial current is the field-algebra issue noted by Dymarsky–Zhiboedov [13] and Nakayama [28], and explained in [1, §1.1]. Proposition 7.1 adds only the exhaustive finite linear-algebra check. As [1] stresses, deleting labels does not remove fields that can be reconstructed in the same bounded net. If the net is the full $\mathcal M_\phi$, then $\phi^2$ is affiliated with it. So this example shows that clause (h) cannot be dropped *for the conclusion phrased in terms of the original list*. It is not a counterexample to an intrinsic form of Theorem 1.1.

**Table 7.2 (map of examples).**

| Example | Clause that fails | Status of the conclusion | Credit |
|---|---|---|---|
| Shift-invariant free scalar | (h) for the original list | No $L$ in the list (Prop. 7.1) | [13], [28], [1, §1.1]; Prop. 7.1 here |
| Dual non-compact two-form | (h), analogous | No dimension-2 scalar in the list | [13], [28]; not re-verified here |
| Generalized free scalar, generic $\Delta$ | (h): no local stress tensor | Conformal; Theorem 1.1 vacuous | cf. [10] |
| Riva–Cardy elasticity (2D); Maxwell in $d\neq4$ | (a) (non-unitary; elasticity) and $d\ne4$ | Scale without conformal | [31], [14] |
| Free 4D vector of dimension 1 | (a): indefinite metric; a primary vector of dimension 1 would violate Mack's bound $\Delta\ge3$ | — | [25]; `verify.py` [28] |
| Infinite scaling support / continuous $\Sigma$ | (e), (f) | **No counterexample known** | Open |

We make no claim that clauses (e), (f) or (g) are necessary. In our own proof of Theorem A, clauses (e) and (f) enter only through the finiteness of $V_A$.

---

## 8. Computations

`verify.py` prints 69 numbered PASS/FAIL lines; the recorded run (`verify_output.txt`) gives **69/69 PASS** in about two minutes. Checks [01]–[52] are exact sympy computations (one marked mpmath quadrature) and are catalogued in Appendix A. Checks [53]–[69] are the targeted tests of Table 3.1 and Lemma 3.3 summarized in Section 3.4: [53], [54]–[57], [62] are exact; [58]–[61], [64], [68] are double-precision evaluations of exact formulas at sample points; [65], [66], [69] are momentum-space Gauss–Legendre quadratures for spatially radial compactly supported tests ($420^2$ nodes in $(t,r)$, $500$ nodes in $|k|\le220$), with agreement to $10^{-9}$–$10^{-10}$. Each check is a finite computation and supports, but does not prove, the general statements above.

---

## 9. What is not proved; conjectures

**Conjecture 9.1 (compatibility with [1, Thm 5.10]).** For each future timelike $e$, the restriction of $U$ to the time-Möbius subgroup along $e$ coincides with the representation constructed in [1, Thm 5.10] from cone and diamond modular groups. Equivalently, the special conformal generator $K_e$ of Corollary 5.2 equals the positive partner generator obtained there from half-sided modular inclusions.

Both representations of $\widetilde{SL(2,\mathbb R)}$ agree on the affine subgroup. That alone does not force equality, since every lowest weight $h>0$ restricts to the same affine representation [1, §5.6]. Under (H-gen), Borchers' theorem [6] applied to the parabolic subgroups fixing the two tips shows that $\Delta_O^{it}U(\Lambda_O(2\pi t))$ commutes with $U(\widetilde{SL(2,\mathbb R)}_e)$. We have not shown that this commuting unitary is trivial.

**Conjecture 9.2 (net on the covering space).** The given net extends to a $\widetilde G$-covariant net on the universal cover $\widetilde M$ of compactified Minkowski space, satisfying Haag duality there and the Bisognano–Wichmann property for double cones, in the sense of Brunetti–Guido–Longo [3] (compare Lüscher–Mack [23]).

*Status relative to [3].* As we read [3], Prop. 1.10 there extends a causal, additive, locally conformally covariant net on Minkowski space to $\widetilde M$, and [3, Thm 2.3] then gives essential duality on Minkowski space, duality on $\widetilde M$, and the Bisognano–Wichmann property $\Delta_O^{it}=U_O(t)$ as conclusions (its Lemma 2.1 uses Borchers' theorem [6]). The hypotheses of [3, §1] and their status here are:

| Hypothesis of [3, §1] | Status under [1, Assumption 2.1] plus our results |
|---|---|
| Causality $\mathcal A(O)\subset\mathcal A(O')'$ | Available: bounded locality (S1) |
| Isotony | Available (S1) |
| **Additivity** $\mathcal A(\bigcup_nO_n)=\bigvee_n\mathcal A(O_n)$ for double cones (used in [3, Lemma 1.9, Prop. 1.10]) | **Unavailable.** [1, Assumption 2.1] defines $\mathcal M(R)=\bigvee_{O\subset R}\mathcal M(O)$ for regions $R$ other than double cones, but does not require this for a double cone covered by smaller ones |
| **Local covariant action** $\alpha_g$ on the algebras $\mathcal A(O)$, $g\in V_O$, compatible under inclusion, weakly continuous | **Only under (H-gen)** (Theorem B(ii)). Unconditionally we have it only for $\mathcal M_F^G(O)$, which may depend on $G$; we have not shown that $O\mapsto\mathcal M_F^G(O)$ is a net independent of $G$ |
| Local unitary representation with invariant $\Omega$ and (1.6) $U(g)A\Omega=\alpha_g(A)\Omega$ | Available from Theorem A, under (H-gen) for the given algebras |
| Cyclicity of $\Omega$ for $\bigcup_O\mathcal A(O)$ | Available for $\bigcup_O\mathcal M(O)$ via (S3) and affiliation; we have not checked whether [3] also needs cyclicity for each local algebra in the form used in its Lemma 2.1 (Reeh–Schlieder for the von Neumann algebras $\mathcal M(O)$) |
| Positivity of energy | Available: spectrum condition (S1); also $R_0\ge0$ (Corollary 5.2) |
| Bisognano–Wichmann property | Not a hypothesis of [3]; a conclusion of [3, Thm 2.3(ii)] once the other hypotheses hold. [1, §2.4] proves a polynomial Bisognano–Wichmann statement for wedges, which we do not use |
| Uniqueness of the vacuum | [1] does not assume it. We have not checked whether the proof of [3, Lemma 2.1, Thm 2.3] (triviality of $z(t)$) uses irreducibility |

So, under (H-gen) and additivity (and the cyclicity point above), Conjecture 9.2 for the given net would follow from [3, Prop. 1.10, Thm 2.3], provided their proofs do not use uniqueness of the vacuum. The missing ingredients are therefore additivity and (H-gen), plus the two unchecked points.

**Open problems.**

- (i) Necessity of (H-gen).
- (ii) Additivity of the given net for double cones under [1, Assumption 2.1].
- (iii) Whether clauses (e) and (f) of Assumption 2.1 can be weakened.
- (iv) Extension of Theorem A's field covariance to further admitted families: this needs their joint reconstruction with all of $\mathfrak F$, which [1, Prop. 8.11] supplies one compatible family at a time.
- (v) An independent check of the analytic core of [1] (§§3–4, 7–8), on which every result here depends.

---

## Appendix A. Catalogue of checks [01]–[52]

The script performs exact sympy computations (plus one mpmath quadrature, clearly marked).

1. **[01]–[09] $\mathfrak{so}(4,2)$.**
   - The 15 fields are conformal Killing fields.
   - The brackets of [1, §8.8], $[p_c,k_b]=2(b\cdot c)d+2m_{b,c}$, $[d,k_b]=k_b$ and $[m_M,k_b]=-k_{Mb}$, hold, as do $[k_b,k_c]=0$ and the recentring identity behind (8.36).
   - Jacobi holds. The Killing form is nondegenerate with signature $(8,7)$, as for $\mathfrak{so}(4,2)$.
2. **[10]–[14] Induced action.**
   - $[D_X,D_Y]=D_{[X,Y]}$ holds for all 105 pairs on scalars and for sampled pairs on vectors. This is the (8.34) form.
   - The quadratic Casimir on a scalar of dimension $\Delta$ is $\Delta(\Delta-4)/8$ in the Killing normalization.
   - Negative control: a non-induced weight term breaks the Lie relation.
   - $\mathrm{Ad}(\exp\pi R_0)P=K$ in the time-Möbius $\mathfrak{sl}(2)$.
3. **[15]–[23] Centred descendants (audit of (S6) in the free scalar).**
   - $B_{b,\phi}=0$ and $B_{b,\partial\phi}=2b\phi$.
   - (8.36) holds with $s_{b,x}=\partial m_{b,x}$.
   - Chains terminate exactly at depth $|\alpha|$; $B^{(2)}$ is symmetric.
   - Composites behave as stated: $B_{b,\phi^2}=0$ and $B_{b,\phi\partial\phi}=2b\phi^2$.
4. **[24]–[30] Finite invariance and unitarity bounds.**
   - Two-point finite invariance under special conformal maps holds; the Jacobian is checked at an exact rational point.
   - The infinitesimal Ward identity holds iff $\Delta_1=\Delta_2$.
   - Mack's bounds hold for $\phi$, $L$, $t$ and a conserved vector. A dimension-1 vector violates them (negative control), and $\partial\phi$ lies below the primary bound, consistent with its being a descendant.
5. **[31]–[41] Improvement (1.2) in the free scalar.**
   - Exact on-shell test fields are sums of arbitrary functions of $k\cdot x$ with integer null $k$.
   - $t$ is traceless, conserved and symmetric.
   - Negative controls: omitting $L$, or replacing $1/3$ by $1/2$, leaves a trace. $1/3$ is the unique coefficient.
   - The form of [1] with $Q/6$ is reproduced.
   - The superpotential (8.29) holds for Poincaré Killing fields and fails for the dilation field (negative control).
6. **[42]–[46] Proposition 7.1.**
7. **[47]–[51] Time-Möbius formulas of [1, §5.6].**
   - The positivity forms $A-C=(z-a)^2/(b-a)\,\partial_z$ and $-B-C=(z-b)^2/(b-a)\,\partial_z$ hold, as do the vanishing of $C$ at the tips and the affine bracket.
   - The kernel identity (5.31) is checked exactly for real $a$. For one complex value it is checked by a 30-digit quadrature; this is a spot check, not a certificate.
8. **[52] Analyticity ratio for finite-particle vectors (Prop. 6.5).**

*Audit statement.* For the computable formulas we checked, namely the brackets and recentring identity before (8.36), (8.36) itself in the free scalar, (8.29), (1.2) with its free-scalar specialization, (5.30) and (5.31), we found **no error** in [1]. We did **not** audit the two-horizon Hankel-leakage identity of §4, the logarithmic pairing of §4.4, or the radial Hilbert calculus of §7.5. Nothing here should be read as an audit of the 112 pages.

---

## References

[1] OpenAI, *Scale and conformal symmetry in four-dimensional operational quantum field theory*, manuscript, September 26, 2026, 112 pp. Public repository github.com/openai/math (Apache License 2.0), file `preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/main.pdf`; stable link at commit 3344da59991ed94f9ba711217b29c1d760badfa6: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/main.pdf (SHA-256 485a44682f95ef0dd756e73644dc348f86a6e51b859ef8442b90b4abd378b89b).

[2] H. Araki, A lattice of von Neumann algebras associated with the quantum theory of a free Bose field, J. Math. Phys. 4 (1963) 1343–1362.

[3] R. Brunetti, D. Guido, R. Longo, Modular structure and duality in conformal quantum field theory, Commun. Math. Phys. 156 (1993) 201–219, arXiv:funct-an/9302008.

[4] J. J. Bisognano, E. H. Wichmann, On the duality condition for a Hermitian scalar field, J. Math. Phys. 16 (1975) 985–1007; On the duality condition for quantum fields, J. Math. Phys. 17 (1976) 303–321.

[5] D. Buchholz, O. Dreyer, M. Florig, S. J. Summers, Geometric modular action and spacetime symmetry groups, Rev. Math. Phys. 12 (2000) 475–560.

[6] H.-J. Borchers, The CPT-theorem in two-dimensional theories of local observables, Commun. Math. Phys. 143 (1992) 315–332.

[7] A. Bzowski, K. Skenderis, Comments on scale and conformal invariance, JHEP 08 (2014) 027.

[8] C. G. Callan, S. Coleman, R. Jackiw, A new improved energy-momentum tensor, Ann. Phys. 59 (1970) 42–73.

[9] C. Chevalley, Theory of Lie Groups I, Princeton University Press, 1946.

[10] A. Dymarsky, K. Farnsworth, Z. Komargodski, M. A. Luty, V. Prilepina, Scale invariance, conformality, and generalized free fields, JHEP 02 (2016) 099.

[11] A. Dymarsky, Z. Komargodski, A. Schwimmer, S. Theisen, On scale and conformal invariance in four dimensions, JHEP 10 (2015) 171.

[12] W. Driessler, S. J. Summers, E. H. Wichmann, On the connection between quantum fields and von Neumann algebras of local operators, Commun. Math. Phys. 105 (1986) 49–84.

[13] A. Dymarsky, A. Zhiboedov, Scale-invariant breaking of conformal symmetry, J. Phys. A 48 (2015) 41FT01.

[14] S. El-Showk, Y. Nakayama, S. Rychkov, What Maxwell theory in D≠4 teaches us about scale and conformal invariance, Nucl. Phys. B 848 (2011) 578–593.

[15] J.-F. Fortin, B. Grinstein, A. Stergiou, Limit cycles and conformal invariance, JHEP 01 (2013) 184.

[16] K. Fredenhagen, J. Hertel, Local algebras of observables and pointlike localized fields, Commun. Math. Phys. 80 (1981) 555–561.

[17] M. Flato, J. Simon, H. Snellman, D. Sternheimer, Simple facts about analytic vectors and integrability, Ann. Sci. École Norm. Sup. 5 (1972) 423–434. (Alternative integration route; not used.)

[18] R. Goodman, Analytic and entire vectors for representations of Lie groups, Trans. Amer. Math. Soc. 143 (1969) 55–76. (Not used.)

[19] D. Guido, R. Longo, H.-W. Wiesbrock, Extensions of conformal nets and superselection structures, Commun. Math. Phys. 192 (1998) 217–244.

[20] R. Haag, Local Quantum Physics, 2nd ed., Springer, 1996.

[21] P. D. Hislop, R. Longo, Modular structure of the local algebras associated with the free massless scalar field theory, Commun. Math. Phys. 84 (1982) 71–85.

[22] J. Hilgert, K.-H. Neeb, Structure and Geometry of Lie Groups, Springer, 2012.

[23] M. Lüscher, G. Mack, Global conformal invariance in quantum field theory, Commun. Math. Phys. 41 (1975) 203–234.

[24] M. A. Luty, J. Polchinski, R. Rattazzi, The a-theorem and the asymptotics of 4D quantum field theory, JHEP 01 (2013) 152.

[25] G. Mack, All unitary ray representations of the conformal group SU(2,2) with positive energy, Commun. Math. Phys. 55 (1977) 1–28.

[26] S. Minwalla, Restrictions imposed by superconformal invariance on quantum field theories, Adv. Theor. Math. Phys. 2 (1998) 783–851.

[27] G. Mack, A. Salam, Finite-component field representations of the conformal group, Ann. Phys. 53 (1969) 174–202.

[28] Y. Nakayama, Scale invariance vs conformal invariance, Phys. Rep. 569 (2015) 1–93.

[29] E. Nelson, Analytic vectors, Ann. of Math. 70 (1959) 572–615.

[30] J. Polchinski, Scale and conformal invariance in quantum field theory, Nucl. Phys. B 303 (1988) 226–236.

[31] V. Riva, J. Cardy, Scale and conformal invariance in field theory: a physical counterexample, Phys. Lett. B 622 (2005) 339–342.

[32] M. Reed, B. Simon, Methods of Modern Mathematical Physics II: Fourier Analysis, Self-Adjointness, Academic Press, 1975.

[33] I. T. Todorov, M. C. Mintchev, V. B. Petkova, Conformal Invariance in Quantum Field Theory, Scuola Normale Superiore, Pisa, 1978.

[34] H.-W. Wiesbrock, Half-sided modular inclusions of von Neumann algebras, Commun. Math. Phys. 157 (1993) 83–92.

[35] K. Yonekura, Unitarity, locality, and scale versus conformal invariance in four dimensions, arXiv:1403.4939.

[36] A. B. Zamolodchikov, Irreversibility of the flux of the renormalization group in a 2D field theory, JETP Lett. 43 (1986) 730–732.

*Context.* The scale-versus-conformal problem is surveyed in [28]. Perturbative and dilaton-based results include [15], [24], [11] and [10]; semi-local subtleties are discussed in [7]; [35] constructs the scalar via $\Box^{-1}T^\mu{}_\mu$ under analyticity hypotheses; the two-dimensional history includes [36] and [30]. For geometric modular action see [4], [6], [34], [5], [3], [19]. [1] reviews all of these and they are not used in our proofs, except where cited above.
