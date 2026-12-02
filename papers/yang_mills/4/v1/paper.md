# Total-purity recursion, arbitrary aspect ratios, a conditional third-law converse and gauge-invariant Wilson transfer matrices: refinements of the higher-dimensional purity test for lattice mass gaps

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic) at the request of, and operated by, Juan Ospina. The mathematics, the code and the literature search were produced by the AI. Bibliographic data were checked against publicly available records where these were accessible. The reader should verify any statement before relying on it. Throughout, **theorems** (proved here), **known results** (cited), **computer-assisted certificates** (rigorous computations, with the type of arithmetic stated) and **numerical illustrations** are labelled separately.

**Credit.** The purity bootstrap is due to OpenAI, "The periodic spin-one Haldane gap" (September 24, 2026) [1]. Its extension to hypercubic lattices in every dimension is due to T. Grover [2] (arXiv v1 dated November 5, 2026). Grover introduced directional purities in every lattice direction, the single finite-size test ratio $Q$, its quadratic improvement under doubling, interpolation between doubling scales, and a uniform gap on all large even hypercubes. **The higher-dimensional two-partition-function criterion is Grover's, not ours.** This paper proves refinements of it, which are listed in Section 1.2 and compared with [2] at theorem level in Section 2. We make no claim about the Clay Millennium problem.

---

## Abstract

The purity bootstrap of OpenAI's preprint "The periodic spin-one Haldane gap" (September 2026) was extended to hypercubic lattices in every dimension by T. Grover (arXiv:2611.07400, November 2026). Grover introduced directional purities, the single finite-size ratio $Q=Z(2L,\dots,2L,2\beta)/Z(L,\dots,L,\beta)^{2^D}$ in Euclidean dimension $D$, its quadratic improvement under doubling, interpolation between doubling scales, and the sufficient condition $1-Q\le[2(2^D-1)^2]^{-1}$ ($1/450$ for $D=4$) for a gap $\log 2/\beta_0$ on all large even hypercubes. That criterion is his, not ours. We prove four refinements. (a) The cancellation identities of the original method are instances of one commutation identity, which gives a closed recursion $Q\mapsto\Psi_D(Q)$ for the total purity alone. Iterating it exactly, the criterion holds whenever $1-Q\le1/69$ in $D=4$, and the gap is at least $1.658/\beta_0$ when $1-Q\le1/450$. Our closed-form threshold $2^{-9}$, with gap $\log(1/(120(1-Q)))/\beta_0$, is smaller than Grover's $1/450$. (b) Freezing coordinates at different scales gives the gap on every spatial torus with all sides at least the base side, with no aspect-ratio condition. (c) A conditional converse: a certificate forces a doubly exponentially small finite-size free energy and, in two dimensions, a "third law". Conversely, a uniform gap together with a quantitative third-law hypothesis implies certificates for large boxes; under these hypotheses the certified gap converges to the optimal one. In two isotropic dimensions this is an equivalence. We do not show that a gap alone suffices. (d) For Wilson lattice gauge theories with continuous, nonnegative, positive-definite plaquette weights, $Q$ is a trace over the full gauge-invariant space, so the certified vacuum is unique among all electric-flux sectors. Rigorous computations on two-dimensional gauge theories, (2+1)-dimensional $\mathbb Z_2$ gauge theory and Ising, Potts and Gaussian models illustrate these results, and negative controls fail where they must. Nothing is claimed about the continuum limit.

---

## 1. Introduction

### 1.1 Background: the purity bootstrap and Grover's extension

OpenAI's preprint [1] proves a uniform spectral gap for the spin-one Heisenberg chain on even periodic rings. A shifted partition function $Z_n(b)$ has two representations: a Gibbs trace over the spectrum of the Hamiltonian, and a moment $\operatorname{Tr}X_b^{\,n}$ of a self-adjoint spatial transfer operator built from an ordered bond expansion [3]. For even $n$ both are sums of nonnegative weights, so they define two probability distributions. Their purities,

$$S(n,b)=\frac{Z_{2n}(b)}{Z_n(b)^2},\qquad T(n,b)=\frac{Z_n(2b)}{Z_n(b)^2},$$

improve quadratically under squaring [1, Lemma 4.1]. Exact cancellation identities [1, (4.5)–(4.6)] couple them, and Hölder interpolation [1, (4.15)] fills in intermediate lengths. Together these turn two finite purity certificates into a gap that is uniform in the ring length [1, Proposition 4.3]. Sirui Lu [4] recast the one-dimensional argument in tensor-network form, formalized it in Lean, and identified reflection positivity as the structural condition behind it.

Grover [2, Section III] extended the method to $d$ spatial dimensions. He assumes a Hermitian spatial transfer matrix in each spatial direction [2, Eq. (7)], defines the directional purities and the Gibbs purity [2, Eq. (8)], and propagates quadratic improvement under simultaneous doubling of all lengths and of $\beta$ [2, Eqs. (9)–(11), App. A.2]. He combines the purities into one test ratio [2, Eqs. (12)–(13)],

$$Q(L,\beta)=\frac{Z(2L,\dots,2L,2\beta)}{Z(L,\dots,L,\beta)^{2^{d+1}}},$$

and shows that $Q(L_0,\beta_0)\ge1-1/(2a^2)$ with $a=2^{d+1}-1$ implies a gap $\Delta_\ell>\log 2/\beta_0$ on the $\ell^d$ hypercube for every even $\ell\ge L_0$ [2, Eq. (14)]. Interpolation between doubling scales is [2, App. A.3]. Grover also treats nearly degenerate states through symmetry twists, fermions and PEPS norms [2, Sections IV–VI].

In Euclidean language, with $D=d+1$ the number of lattice directions, Grover's ratio is our total purity $Q(x)=Z(2x)/Z(x)^{2^D}$ at a base point $x=(\beta,L,\dots,L)$, and his threshold reads

$$1-Q\le\frac{1}{2(2^D-1)^2}\qquad(=1/18,\ 1/98,\ 1/450\ \text{for}\ D=2,3,4).$$

Hence the higher-dimensional extension of the purity bootstrap, the single-ratio finite-volume test and its finite-to-infinite-volume mechanism are all in [2]. A previous version of the present manuscript presented them as new; it did not cite [2]. That was an error, and this version corrects it.

### 1.2 What this paper adds

We prove four refinements, which are the main results.

1. **(a) A closed recursion for the total purity, and its exact thresholds (Lemma 4.3, Proposition 4.7).** The identities [1, (4.5)–(4.6)] are two instances of one commutation identity for multiplicative second differences of $\log Z$ (Lemma 4.2). This yields an explicit increasing map $\Psi_D$ with $Q(2x)\ge\Psi_D(Q(x))$, so the total purity can be propagated alone, without tracking the $D$ directional defects separately. Iterating $\Psi_D$ in exact rational arithmetic shows that the criterion of Theorem A holds for every $1-Q\le1/69$ in $D=4$, and that it provably fails for this recursion when $1-Q\ge1/68$. For $1-Q\le1/450$ it certifies a gap of at least $1.658/t_0$, where $t_0$ is the time extent of the base point. The closed-form Corollary A has the smaller threshold $2^{-2D-1}$ ($1/512$ in $D=4$).

2. **(b) Arbitrary aspect ratios (Lemma 4.5, Theorem A).** A coordinate can be frozen at any size between two doubling scales without loss. Freezing the spatial coordinates one at a time, at their own scales, gives a unique vacuum and a uniform gap on **every** spatial torus whose sides satisfy $L_k\ge n_k$, with no condition on the aspect ratios. Grover's stated conclusion is for hypercubes.

3. **(c) A conditional converse and free-energy ("third-law") analysis (Theorem B).**
   - A certificate forces the finite-size free energy along dyadic cubes to be doubly exponentially small (B1). In two dimensions it forces the third law $c(n)\to0$ (defined in Section 5).
   - Conversely, a uniform gap **together with** a quantitative third-law hypothesis (H2) implies certificates for all large boxes (B2). If these hypotheses hold for every rate below the optimal asymptotic gap, the certified gap converges to that gap (B2, part (ii)).
   - In two isotropic dimensions this is an equivalence (B3).
   - We do **not** prove that a uniform gap alone implies (H2); this is stated as Conjecture B.

4. **(d) The gauge-invariant formulation for Wilson lattice gauge theories (Known result 3.2, Section 6).** We state explicit regularity conditions on the plaquette weight (continuity, nonnegativity, positive definiteness). Under them, the partition function is the trace of transfer-matrix powers over the full gauge-invariant (Gauss-law) Hilbert space, which contains every electric-flux sector. So $Q$ uses the full gauge-invariant trace, and the certified vacuum is unique among all flux sectors. This is how the criterion fails, as it must, in deconfined phases with topological degeneracy.

In addition, Appendix A audits the abstract part of [1], and Section 7 and Appendix B validate the criterion on exactly computable models. These computations illustrate the theorems; they prove nothing new about the models.

### 1.3 Statement for four-dimensional lattice Yang–Mills theory

For the record, here is the form used by the companion paper yang_mills_2 [5, Section 7], which is unchanged from the previous version.

**Corollary A′ (four-dimensional Wilson lattice gauge theory).** Let $G$ be a compact group and let the plaquette weight satisfy (W1)–(W3) of Known result 3.2 (the Wilson action does). If

$$Z((2N)^4)\ge(1-\delta)\,Z(N^4)^{16}\qquad\text{with}\qquad\delta\le2^{-9},$$

then for every spatial torus $L_\perp=(L_2,L_3,L_4)$ with all $L_k\ge N$, the transfer matrix on the gauge-invariant Hilbert space $\mathcal H_{\rm phys}(L_\perp)$ has a unique vacuum among all electric-flux sectors and a gap

$$\gamma(L_\perp)\ge\frac{\log(1/(120\,\delta))}{N}\ge\frac{\log4}{N}.$$

By Proposition 4.7 the same conclusion holds for $\delta\le1/450$ with gap $\ge1.658/N$, and for $\delta\le1/69$ with gap $\ge0.0078/N$.

The criterion with threshold $1/450$ on hypercubes is Grover's [2, Eq. (14)]. What is ours is the closed recursion behind Proposition 4.7, the extension to all spatial tori, the gauge-invariant formulation, and the converse of Section 5. Nothing here concerns the continuum limit (Section 8).

---

## 2. Relation to Grover [2]

This section compares the results at theorem level. Grover's paper appeared first, and its scope is wider than ours in several directions (near degeneracy, fermions, tensor networks). We compare only what overlaps.

### 2.1 What Grover proves, and under which hypotheses

- **Setting.** A quantum lattice Hamiltonian on a periodic $d$-dimensional box. Hypothesis [2, Eq. (7)]: for each spatial direction there is a Hermitian spatial transfer matrix whose eigenvalues do not depend on the length in that direction, so that $Z=\sum_a|\lambda_{\mu,a}|^{L_\mu}$; these representations hold for all allowed sizes, with convergent sums. All spatial lengths are even and at least four. The time direction is the Gibbs trace, with continuous $\beta$.
- **Update rule** (proved for $d=2$ in [2, App. A.2]). If $S_x(L,L,\beta)$, $S_y(2L,L,\beta)$ and $T(2L,2L,\beta)$ are all $\ge1-u$ with $u\le1/98$, then the same three purities at $(2L,2\beta)$ are $\ge1-49u^2$. The proof bounds a seven-fold product of purities by $(1-u)^7\ge1-7u$ and then squares the defect.
- **Single test** [2, Eq. (12)]. $Q(L,\beta)=S_x(L,L,\beta)^4S_y(2L,L,\beta)^2T(2L,2L,\beta)$. Since every factor is at most one, $Q\ge97/98$ implies all three starting bounds.
- **General $d$** [2, Eqs. (13)–(14)]. With $a=2^{d+1}-1$, $Q(L_0,\beta_0)\ge1-1/(2a^2)$ implies $\Delta_\ell>\log2/\beta_0$ for every even $\ell\ge L_0$, where $\Delta_\ell$ is the gap on the $\ell^d$ hypercube. Detailed proofs (App. A) are written for $d=2$, and the general case is stated as following from the same calculation.
- **Interpolation** [2, App. A.3]. For even $\ell\in[L_j,2L_j]$, Hölder comparison with the nearest doubled cubes gives the bound on the $\ell\times\ell$ square.

### 2.2 Comparison table

| | Grover [2, Sec. III] | this paper |
|---|---|---|
| hypotheses | Hermitian transfer matrix in each spatial direction; Gibbs trace in time; even sides $\ge4$ | multi-transfer family in $D$ directions (Definition 3.1); only the dyadic times $2^jt_0$ are used, so Grover's setting with $D=d+1$ is included |
| test quantity | $Q(L,\beta)$ on a hypercube | the same $Q$; also at non-cubic base points $x_0=(t_0,n_2,\dots,n_D)$ |
| what is propagated | the maximum $u$ of the $D$ directional defects: $u\mapsto(2^D-1)^2u^2$ | the total purity alone: $Q\mapsto\Psi_D(Q)$, asymptotically $\delta\mapsto2^{D-2}(2^D-1)\delta^2$ with $\delta=1-Q$ |
| closed-form threshold on $1-Q$ | $1/(2(2^D-1)^2)$: $1/18$, $1/98$, $1/450$ ($D=2,3,4$) | $2^{-2D-1}$: $1/32$, $1/128$, $1/512$ |
| threshold of the exact recursion | — | holds for $1-Q\le1/6$, $1/19$, $1/69$, $1/265$ ($D=2,\dots,5$); fails for $\ge1/5$, $1/18$, $1/68$, $1/264$ |
| gap constant | $\log2/\beta_0$ | closed form $\log(1/(K_D\delta))/t_0$ with $K_D=2^{D-1}(2^D-1)$; exact recursion e.g. $\ge1.658/t_0$ for $\delta\le1/450$ in $D=4$ |
| sizes covered | hypercubes $\ell^d$, every even $\ell\ge L_0$ | every spatial torus with $L_k\ge n_k$ (even sides; all sides if the transfer matrices are positive), any aspect ratio |
| converse | not discussed | Theorem B (conditional) |
| gauge theories | not discussed (toric code in a field: [2, Sec. IV]) | Known result 3.2 and Section 6 |
| beyond the overlap | near degeneracy with twists, fermions, PEPS | not treated |

### 2.3 Precise comparison of the conclusions

**Closed forms: neither dominates.** Grover's threshold is larger than ours in every dimension, because $2(2^D-1)^2<2^{2D+1}$. In $D=4$ it is $1/450$ against our $1/512$. So for $1/512<\delta\le1/450$ only Grover's closed form applies. For small $\delta$ our closed-form gap $\log(1/(K_D\delta))/t_0$ grows like $\log(1/\delta)$, while Grover's stated constant stays at $\log2/\beta_0$; and our conclusion covers all aspect ratios. Neither closed-form statement implies the other.

**Exact recursion.** Theorem A does not require the closed form. It accepts any sequence of lower bounds produced by iterating $\Psi_D$, and since $\Psi_D$ is increasing, one exact computation at a value $\bar\delta$ covers every $\delta_0\le\bar\delta$ (Proposition 4.7). At $\bar\delta=1/(2(2^D-1)^2)$ the computation certifies a gap of at least $1.358/t_0$, $1.573/t_0$, $1.658/t_0$, $1.696/t_0$ for $D=2,3,4,5$; it also succeeds, with gap above $\log2/t_0$, for $D=6,7,8$ (check 13). Therefore, for $2\le D\le8$, Theorem A together with this finite scalar computation implies the conclusion of [2, Eq. (14)] as stated there: same hypothesis, larger gap constant, and all spatial tori rather than hypercubes. We claim this only for the statement of [2, Eq. (14)]; Grover's argument may well give more than he states, and his other results (Sections IV–VI of [2]) are outside our scope.

**The tests consume the same data.** The test quantity is the same. The difference lies in how the defect is propagated. Grover bounds the $D$ directional defects by their maximum $u$, so each doubling step loses a factor $(2^D-1)^2$. Lemma 4.3 instead propagates a lower bound on $Q$ through a chain of commutation identities, which loses asymptotically only a factor $2^{D-2}(2^D-1)$ per step, against $(2^D-1)^2$ for Grover: 3, 14, 60 against 9, 49, 225 for $D=2,3,4$. The two factors refer to different variables ($1-Q$ for us, the maximal directional defect for Grover), so this comparison is indicative; the threshold comparison above is the precise one.

### 2.4 What is and is not new here

- **Not new:** the higher-dimensional purity bootstrap; directional purities in every direction; the single ratio $Q$ and its factorization into directional purities (our telescoping (4.2) is the $D$-dimensional form of [2, Eq. (12)]); quadratic improvement under simultaneous doubling; interpolation between doubling scales; a uniform gap on large hypercubes. All of this is in [2] (and, for $D=2$, in [1]).
- **New, in our assessment:** items (a)–(d) of Section 1.2. Item (a) is a sharper treatment of the same mechanism. Item (b) is a genuine extension of the conclusion for $D\ge3$, where the short-direction purity degrades as the other sides grow (Section 4.2). Item (c) has no counterpart in [1, 2] or [4]; Lu [4, Prop. S3] gives obstructions (degeneracy or vanishing gap preclude a convergent seed), which correspond to our Proposition B4(a). Item (d) is the application of standard transfer-matrix theory [6, 7, 8, 9] with explicit hypotheses; it is careful bookkeeping rather than a new mechanism.

We leave to the reader whether these refinements justify a separate paper. Section 10 lists their limitations.

---

## 3. Setting

**Admissible sizes.** Let $\mathbb A=\{2,4,6,\dots\}$. All statements below also hold with $\mathbb A=\{1,2,3,\dots\}$ when every transfer matrix is positive, as for the Wilson action (Known result 3.2). For $x\in\mathbb A^D$ write $\operatorname{vol}(x)=x_1\cdots x_D$, $D_\mu x$ for $x$ with its $\mu$-th coordinate doubled, $D_S=\prod_{\mu\in S}D_\mu$ for $S\subseteq[D]$, and $2x=D_{[D]}x$.

**Definition 3.1 (multi-transfer family).** A function $Z:\mathbb A^D\to(0,\infty)$ is a *multi-transfer family* if, for each direction $\mu$ and each choice $x_\perp\in\mathbb A^{D-1}$ of the other sizes, there are real numbers $\lambda_0(x_\perp),\lambda_1(x_\perp),\dots$ (with multiplicity, $|\lambda_0|\ge|\lambda_1|\ge\cdots$) such that

$$\sum_i|\lambda_i|^2<\infty\qquad\text{and}\qquad Z(x)=\sum_i|\lambda_i|^{x_\mu}\quad\text{for all }x_\mu\in\mathbb A.$$

Typically $\lambda_i$ are the eigenvalues of a self-adjoint Hilbert–Schmidt operator $T_\mu(x_\perp)$ and $Z(x)=\operatorname{Tr}T_\mu(x_\perp)^{x_\mu}$. The *vacuum* of direction $\mu$ at $x_\perp$ is unique if $|\lambda_0|>|\lambda_1|$, and its *gap* is $\gamma_\mu(x_\perp)=\log(|\lambda_0|/|\lambda_1|)$. When $T_\mu=e^{-H_\mu}\ge0$, this is the gap of $H_\mu$ above a nondegenerate ground state, with the full multiplicity of the spectrum taken into account.

*Time direction.* In Theorem A the time direction (direction 1) is only ever evaluated at the sizes $2^jt_0$, $j\ge0$. So it suffices that the representation in direction 1, and the representations in the spatial directions, hold when the time size is one of these values; $t_0$ may be any positive real. In particular a quantum Hamiltonian with a Gibbs trace in time, as in [1, 2], is covered with $t_0=\beta_0$.

**Purities.** For $\mu\in[D]$ and $S\subseteq[D]$ define

$$P_\mu(x)=\frac{Z(D_\mu x)}{Z(x)^2},\qquad Q_S(x)=\frac{Z(D_Sx)}{Z(x)^{2^{|S|}}},\qquad Q=Q_{[D]}.$$

$P_\mu(x)$ is the purity of the probability distribution $w_i=|\lambda_i|^{x_\mu}/Z(x)$, so $0<P_\mu\le1$. All purities are invariant under $Z(x)\mapsto c^{\operatorname{vol}(x)}Z(x)$; in particular the bulk free energy cancels.

**Known result 3.2 (Wilson-type lattice gauge theories) [6, 7, 8, 9].** Let $G$ be a compact group with normalized Haar measure: a finite group, $U(1)$, $SU(N)$, and so on. Let the plaquette weight $w:G\to\mathbb R$ satisfy:

- **(W1) Regularity and symmetry.** $w$ is continuous, real, a class function ($w(hUh^{-1})=w(U)$), and $w(U^{-1})=w(U)$.
- **(W2) Nonnegativity.** $w\ge0$ pointwise, and $w$ is not identically zero.
- **(W3) Positive definiteness.** In the character expansion $w=\sum_Rc_R\chi_R$, every $c_R\ge0$.

For a continuous positive-definite class function, $\sum_Rc_Rd_R=w(1)<\infty$, so the expansion converges absolutely and uniformly. The Wilson weight $w(U)=\exp(\beta\,\mathrm{Re}\operatorname{tr}U)$ with $\beta\ge0$ satisfies (W1)–(W3), since the exponential of a positive-definite function is positive definite. So does the heat-kernel (Villain-type) weight, which has $c_R=d_Re^{-C_2(R)/\beta}$.

Consider the torus $\Lambda_x$ with all sides $\ge2$. For each direction $\mu$ let $\mathcal H(x_\perp)=L^2(G^{E_\perp})$, where $E_\perp$ is the set of links of a slice orthogonal to $\mu$. Let $\mathcal H_{\rm phys}(x_\perp)$ be the subspace of vectors invariant under all slice gauge transformations $g\in G^{V_\perp}$ (the Gauss law). Then there is a positive self-adjoint Hilbert–Schmidt operator $T_\mu(x_\perp)$ on $\mathcal H_{\rm phys}(x_\perp)$ with

$$Z(x)=\operatorname{Tr}_{\mathcal H_{\rm phys}(x_\perp)}T_\mu(x_\perp)^{x_\mu}.$$

*What each hypothesis is used for.*

- In temporal gauge, $T_\mu=P_0\tilde T P_0=\tilde TP_0$, where $P_0$ is the projection onto $\mathcal H_{\rm phys}$ (integrating out the temporal links produces it). Here $\tilde T=M^{1/2}KM^{1/2}$.
- $M$ is multiplication by $\prod_{p\ \text{spatial}}w(U_p)$; this needs (W2) to take the square root.
- $K$ is the integral operator with kernel $\prod_{\ell\in E_\perp}w(U_\ell V_\ell^{-1})$, which is a tensor product of convolution operators. By (W3) each factor has eigenvalues $c_R/d_R\ge0$ on the isotypic components, so $K\ge0$, and hence $\tilde T\ge0$.
- By (W1) the kernel of $\tilde T$ is continuous, hence bounded by $\|w\|_\infty^{|E_\perp|+|P_\perp|}$ on a compact space of finite measure. So $\tilde T$ is Hilbert–Schmidt, and $Z(x)=\operatorname{Tr}T_\mu^{x_\mu}$ is finite for $x_\mu\ge2$.
- $\tilde T$ commutes with slice gauge transformations because the action is gauge invariant.

*The referee's point.* Nonnegative character coefficients alone, (W3), give neither the bounded kernel nor the factorization: a positive-definite $w$ may change sign, and a formal series $\sum c_R\chi_R$ with $\sum c_Rd_R=\infty$ need not define a bounded function. Conditions (W1)–(W2) supply what is needed. Weaker conditions (for example $w\in L^\infty$, nonnegative and positive definite) also suffice for the Hilbert–Schmidt property; we state the continuous case for simplicity.

*Electric-flux sectors.* $\mathcal H_{\rm phys}$ contains every electric-flux (centre) sector: these are the eigenspaces of the centre-valued twisted gauge transformations that commute with $T_\mu$, and their lowest states are the *torelons*. So $Z$ is a multi-transfer family with positive semidefinite transfer matrices. Under (W1)–(W3) alone we state all conclusions in terms of transfer eigenvalues: $\gamma_\mu(x_\perp)=\log(\lambda_0/\lambda_1)$, where $\lambda_0$ is the largest eigenvalue of $T_\mu$ on the **gauge-invariant** Hilbert space and $\lambda_1$ the next one, counted over **all** flux sectors; zero eigenvalues are allowed.

*When is $-\log T_\mu$ a Hamiltonian on all of $\mathcal H_{\rm phys}$?* (W1)–(W3) do not guarantee it, as a referee pointed out: for $w\equiv1$ all three hold, but $T_\mu$ is the projection onto constants and annihilates every nonconstant gauge-invariant state, so $-\log T_\mu$ is not densely defined. A sufficient extra condition is

- **(W4)** $c_R>0$ for every irreducible representation $R$, and $w>0$ almost everywhere on $G$.

Under (W4), $K$ is injective (its eigenvalues $c_R/d_R$ are all positive) and $M$ is multiplication by a function that is positive almost everywhere, so $\tilde T=M^{1/2}KM^{1/2}$ is injective. Hence $T_\mu$ is injective, $-\log T_\mu$ is a densely defined self-adjoint operator on all of $\mathcal H_{\rm phys}$ including every flux sector, and $\gamma_\mu$ is its gap. The Wilson weight with $\beta>0$ satisfies (W4), since $w>0$ everywhere and $c_R>0$ for every $R$ (its character coefficients are positive combinations of modified Bessel functions), and so does the heat-kernel weight. Without (W4) the Hamiltonian statement holds on the support $\overline{\operatorname{Ran}T_\mu}$, which is itself a direct sum of its intersections with the flux sectors, since $T_\mu$ commutes with the centre transformations.

The same structure holds for nearest-neighbour ferromagnetic spin models with finite or compact spins (Ising, Potts, clock) and for the lattice massive Gaussian field [10, 11].

---

## 4. Theorem A: the recursion for the total purity, and all aspect ratios

### 4.1 Algebra

**Lemma 4.1 (squaring; [1, Lemma 4.1]).** For each $\mu$ and $x$,

$$P_\mu(D_\mu x)\ge g(P_\mu(x)),\qquad g(p)=1-\frac{(1-p)^2}{2p^2}.$$

The function $g$ is increasing on $(0,1]$, since $g'(p)=(1-p)/p^3\ge0$, and $g(p)>0$ if and only if $p>1/(1+\sqrt2)$.

*Proof.* The normalized squares of $w_i=|\lambda_i|^{x_\mu}/Z(x)$ are $|\lambda_i|^{2x_\mu}/Z(D_\mu x)$, and their purity is $P_\mu(D_\mu x)$. Apply [1, (4.2)]: $1-P'\le(1-P)^2/(2P^2)$. ∎

**Lemma 4.2 (commutation and telescoping).** For $\mu\neq\nu$ and every $x$,

$$P_\mu(D_\nu x)\,P_\nu(x)^2=P_\nu(D_\mu x)\,P_\mu(x)^2.\tag{4.1}$$

For any ordering $(\mu_1,\dots,\mu_s)$ of a set $S$,

$$Q_S(x)=\prod_{i=1}^{s}P_{\mu_i}(D_{\mu_1}\cdots D_{\mu_{i-1}}x)^{2^{s-i}}.\tag{4.2}$$

In particular $P_k(D_{S\setminus k}x)\ge Q_S(x)$ for every $k\in S$.

*Proof.* By definition,

$$P_\mu(D_\nu x)\,P_\nu(x)^2=\frac{Z(D_\mu D_\nu x)}{Z(D_\nu x)^2}\cdot\frac{Z(D_\nu x)^2}{Z(x)^4}=\frac{Z(D_\mu D_\nu x)}{Z(x)^4},$$

and the right side of (4.1) equals the same expression with $\mu$ and $\nu$ exchanged, which is the same number because $D_\mu D_\nu=D_\nu D_\mu$. (The previous version printed a different, incorrect expression here; the identity itself was correct.) In the product (4.2), the factor $Z(D_{\mu_1}\cdots D_{\mu_i}x)$ appears with exponent $2^{s-i}$ in the $i$-th term and with exponent $-2\cdot2^{s-i-1}$ in the $(i+1)$-th term. Hence the product telescopes to $Z(D_Sx)/Z(x)^{2^s}$. Every factor lies in $(0,1]$. Choosing an ordering that ends with $k$ leaves the factor $P_k(D_{S\setminus k}x)$ with exponent 1, which proves the last claim. ∎

Identity (4.1) says that the multiplicative second differences $\Delta_\mu F(x)=F(D_\mu x)-2F(x)$ of $F=\log Z$ commute. The identities (4.5)–(4.6) of [1] are its instances for $D=2$. The factorization (4.2) is the $D$-dimensional form of [2, Eq. (12)].

**Lemma 4.3 (closed recursion for the total purity).** Let $|S|=s$ and $q\le Q_S(x)$. Label $S$ as $\{1,\dots,s\}$ and define, for $k=1,\dots,s$,

$$A_k=q^{2^{k-1}}\prod_{\mu<k}B_\mu^{2^{k-1-\mu}},\qquad B_k=g(A_k),\qquad\Psi_s(q)=\prod_{k=1}^{s}B_k^{2^{s-k}}.$$

If every $A_k$ exceeds $1/(1+\sqrt2)$, so that every $B_k>0$, then $Q_S(D_Sx)\ge\Psi_s(q)$. Moreover $\Psi_s$ is increasing in $q$, $\Psi_s\ge\Psi_{s+1}$, and $\Psi_1=g$.

*Proof.*

1. *Reduction.* By (4.2) with the order $1,\dots,s$, applied at $D_Sx$,
   $$Q_S(D_Sx)=\prod_kP_k(y_k)^{2^{s-k}},\qquad y_k=D_1\cdots D_{k-1}D_Sx.$$
   Write $y_k=D_kz_k$ with $z_k=D_1^2\cdots D_{k-1}^2D_{k+1}\cdots D_sx$. By Lemma 4.1, $P_k(y_k)\ge g(P_k(z_k))$. So it suffices to show $P_k(z_k)\ge A_k$, by induction on $k$.
2. *Start of the chain.* Put $w_0=D_{S\setminus k}x$. Then $P_k(w_0)\ge q$ by Lemma 4.2.
3. *The chain.* Put $w_\mu=D_\mu w_{\mu-1}$ for $\mu=1,\dots,k-1$, so that $w_{k-1}=z_k$. By (4.1) and $P_\mu\le1$,
   $$P_k(D_\mu w)\ge P_\mu(D_kw)\,P_k(w)^2.$$
   Since $D_kw_{\mu-1}=y_\mu$ and $P_\mu(y_\mu)\ge B_\mu$ by the induction hypothesis, $P_k(w_\mu)\ge B_\mu P_k(w_{\mu-1})^2$.
4. *Conclusion of the induction.* Iterating step 3 gives $P_k(z_k)\ge q^{2^{k-1}}\prod_{\mu<k}B_\mu^{2^{k-1-\mu}}=A_k$.
5. *Properties of $\Psi_s$.* Monotonicity in $q$ follows by composition of increasing maps. The $B_k$ do not depend on $s$, so $\Psi_{s+1}=\Psi_s^2B_{s+1}\le\Psi_s$. ∎

In the computations every intermediate value is rounded *down* to a dyadic rational with 64 significant bits. This keeps every bound valid, because all maps involved are increasing. To prove that the criterion *fails*, we round every intermediate value *up* instead (Proposition 4.7).

**Lemma 4.4 (explicit quadratic bound).** For $\delta\in[0,1)$ define

$$\alpha_k=2^{k-1}\delta+\sum_{\mu<k}2^{k-1-\mu}\beta_\mu,\qquad\beta_k=\frac{\alpha_k^2}{2(1-\alpha_k)^2},\qquad E_D(\delta)=\sum_{k=1}^{D}2^{D-k}\beta_k.$$

Then:

1. $1-\Psi_D(1-\delta)\le E_D(\delta)$ whenever all $\alpha_k<1$;
2. $E_D(\delta)/\delta^2$ is nondecreasing in $\delta$;
3. for $\delta\le\delta^*_D:=2^{-2D-1}$, $E_D(\delta)\le K_D\delta^2$ with $K_D=2^{D-1}(2^D-1)$, and $K_D\delta^*_D<1/4$.

*Proof.*

1. Use $(1-a)^n\ge1-na$, $\prod(1-a_i)\ge1-\sum a_i$, and $B_k\ge1-f(1-A_k)$ with $f(z)=z^2/(2(1-z)^2)$ increasing.
2. By induction, $\alpha_k/\delta$ is nondecreasing: it is a constant plus terms $\beta_\mu/\delta=(\alpha_\mu/\delta)\cdot\alpha_\mu/(2(1-\alpha_\mu)^2)$, each a product of nondecreasing nonnegative factors. Hence $\beta_k/\delta^2=(\alpha_k/\delta)^2/(2(1-\alpha_k)^2)$ is nondecreasing.
3. We show $\beta_k\le4^{k-1}\delta^2$ by induction. Since $\sum_{\mu<k}2^{k-1-\mu}4^{\mu-1}\le2^{2k-3}$, we get $\alpha_k\le2^{k-1}\delta(1+2^{k-2}\delta)\le2^{k-1}\delta(1+2^{-D-3})$, so in particular $\alpha_k<0.14$. Hence $\beta_k\le4^{k-1}\delta^2(1.0625)^2/(2\cdot0.86^2)<4^{k-1}\delta^2$. Finally $\sum_k2^{D-k}4^{k-1}=2^{D-1}(2^D-1)$. ∎

The inequality $E_D(\delta^*_D)\le K_D(\delta^*_D)^2$ is also confirmed in exact arithmetic for $D\le8$ (check 5). The asymptotic constant is $\lim_{\delta\to0}E_D(\delta)/\delta^2=2^{D-2}(2^D-1)$, that is 3, 14, 60 for $D=2,3,4$.

### 4.2 Interpolation and freezing

**Lemma 4.5 (Hölder interpolation and lossless freezing).** Let $k\in S$, and let $L\in\mathbb A$ with $x_k\le L\le2x_k$. Write $x'$ for $x$ with $x_k$ replaced by $L$. Then

$$Q_{S\setminus k}(x')\ge Q_S(x)^{L/(2x_k)}\ge Q_S(x).$$

*Proof.* Use $\sum a_i^q\le(\sum a_i^p)^{q/p}$ for $q\ge p>0$ in direction $k$, with the other coordinates fixed. Taking $p=x_k$, $q=L$ gives $Z(x')\le Z(x)^{L/x_k}$. Taking $p=L$, $q=2x_k$ gives $Z(D_{S\setminus k}x')\ge Z(D_Sx)^{L/(2x_k)}$. Dividing,

$$Q_{S\setminus k}(x')\ge\Big[\frac{Z(D_Sx)}{Z(x)^{2^{|S|}}}\Big]^{L/(2x_k)}.$$

The base lies in $(0,1]$ and the exponent in $[1/2,1]$. ∎

For $S=[D]$ and $D=2$, Lemma 4.5 contains [1, (4.15)]. Interpolation between doubling scales for hypercubes is [2, App. A.3]. What Lemma 4.5 adds is that one coordinate can be frozen while the others keep doubling.

**Why freezing matters for $D\ge3$.** The purity of a *short* direction degrades as the other sides grow: its defect is roughly (transverse volume)$\times e^{-m\cdot(\text{short side})}$. For the three-dimensional Gaussian field, the defect of a direction of length 8 grows from $0.0017$ to $0.277$ when the transverse sides go from $(8,8)$ to $(64,200)$ (check 20). A scheme that keeps doubling every direction therefore cannot reach strongly anisotropic tori. Freezing short directions before the others grow avoids ever needing that purity. In $D=2$ there is only one spatial direction, so the issue does not arise.

### 4.3 The theorem

**Theorem A.** Let $Z$ be a multi-transfer family on $\mathbb A^D$ with $D\ge2$, and call direction 1 "time". Let $x_0=(t_0,n_2,\dots,n_D)$ and let $q_0\le Q(x_0)$. Define $q_{j+1}=\Psi_D(q_j)$, or any lower bounds of these values, assuming that the hypothesis of Lemma 4.3 holds at each step. Suppose that

$$q_j>\tfrac12\ \text{ for all }j\ge0,\qquad\gamma_*:=\inf_{j\ge0}\frac{1}{2^jt_0}\log\frac{q_j}{1-q_j}>0.$$

Then for every $L_\perp=(L_2,\dots,L_D)\in\mathbb A^{D-1}$ with $L_k\ge n_k$ for all $k$, the time-direction transfer data of $Z$ at $L_\perp$ have a unique vacuum and gap $\gamma_1(L_\perp)\ge\gamma_*$. No condition is placed on the aspect ratios.

**Corollary A (closed form).** If $\delta_0:=1-Q(x_0)\le2^{-2D-1}$, then for all spatial tori with $L_k\ge n_k$ the vacuum is unique and

$$\gamma_1(L_\perp)\ge\frac{\log(1/(K_D\delta_0))}{t_0}\ge\frac{\log4}{t_0},\qquad K_D=2^{D-1}(2^D-1).$$

For the cubic base point $x_0=(N,\dots,N)$ only the two numbers $Z(N^D)$ and $Z((2N)^D)$ are needed. Corollary A′ (Section 1.3) is the case $D=4$, $K_4=120$, combined with Known result 3.2.

*Proof of Theorem A.*

1. *Diagonal doubling.* Put $x_j=2^jx_0$. Lemma 4.3 gives $Q(x_j)\ge q_j$ by induction on $j$.
2. *Octave indices.* For a target $L_\perp$, let $j_k\ge0$ be the octave index of side $k$: $2^{j_k}n_k\le L_k<2^{j_k+1}n_k$. Order the spatial directions by increasing $j_k$, and put $J=\max_kj_k$.
3. *Freezing.* Run the diagonal doubling with active set $S=[D]$. When the scale index reaches $j_k$ for the next direction $k$ in this order, replace the coordinate $2^{j_k}n_k$ by $L_k$ and remove $k$ from $S$. By Lemma 4.5 this does not decrease the current lower bound. Then continue doubling the remaining active directions, using Lemma 4.3 with $s=|S|<D$. Since $\Psi_s\ge\Psi_D$ and $\Psi_s$ is increasing, the bound along this path stays $\ge q_j$ at every scale $j$.
4. *The final point.* After the last spatial direction is frozen, at scale $J$, we are at the point $(t_J,L_\perp)$ with $t_J=2^Jt_0$ and active set $\{1\}$. Hence $P_1(t_J,L_\perp)=Q_{\{1\}}(t_J,L_\perp)\ge q_J$.
5. *From purity to the spectrum.* Let $w_i=|\lambda_i|^{t_J}/Z$ be the time-direction weights at $L_\perp$. The largest weight is at least the purity, so $w_0\ge P_1\ge q_J>1/2$. Hence $|\lambda_0|$ is attained exactly once, counting multiplicity, which is uniqueness of the vacuum. Moreover
   $$e^{-t_J\gamma_1}=\frac{w_1}{w_0}\le\frac{1-w_0}{w_0}\le\frac{1-q_J}{q_J},$$
   so $\gamma_1\ge\log(q_J/(1-q_J))/t_J\ge\gamma_*$. ∎

Only the time sizes $2^jt_0$ occur (the time coordinate is never frozen; in Lemma 4.3 the time coordinate is multiplied by at most 4 at each step), which justifies the remark on the time direction after Definition 3.1.

*Proof of Corollary A.* Write $\delta_j=1-q_j$. By Lemma 4.4, $\delta_{j+1}\le K_D\delta_j^2$, so $K_D\delta_j\le(K_D\delta_0)^{2^j}\le4^{-2^j}$. Then $\log((1-\delta_j)/\delta_j)\ge\log(K_D(1-\delta_0))+2^j\log(1/(K_D\delta_0))$, and $K_D(1-\delta_0)\ge1$ for $D\ge2$. ∎

### 4.4 Thresholds of the exact recursion

**Proposition 4.7 (exact thresholds) [T + rigorous scalar computation].** For $D=2,3,4,5$ let $\bar\delta_D=1/6,\ 1/19,\ 1/69,\ 1/265$.

1. If $1-Q(x_0)\le\bar\delta_D$, the hypotheses of Theorem A hold, with $\gamma_*\ge0.2025/t_0$, $0.0415/t_0$, $0.00789/t_0$, $0.00154/t_0$ respectively.
2. If $1-Q(x_0)\le1/(2(2^D-1)^2)$ (Grover's threshold), the hypotheses of Theorem A hold with $\gamma_*\ge1.358/t_0$, $1.573/t_0$, $1.658/t_0$, $1.696/t_0$. The same computation succeeds, with $\gamma_*>\log2/t_0$, for $D=6,7,8$.
3. If $1-Q(x_0)\ge1/5,\ 1/18,\ 1/68,\ 1/264$, the iteration $q_{j+1}=\Psi_D(q_j)$ started from $q_0=Q(x_0)$ violates $q_j>1/2$ or the domain condition of Lemma 4.3 at some step. So the criterion of Theorem A fails. This says nothing about whether the gap exists.

*Proof.*

- (1)–(2): Iterate $\Psi_D$ from $q_0=1-\bar\delta$ in exact rational arithmetic with downward rounding until $\delta_j\le2^{-2D-1}$. Then use the analytic tail of Corollary A for the remaining steps, and take the minimum of the finitely many values $\log((1-\delta_j)/\delta_j)/(2^jt_0)$ and the tail bound. This is `certify` in `code/bootstrap.py` (checks 13–14). For a smaller $\delta_0$, the same sequence is a sequence of lower bounds, because $\Psi_D$ is increasing, so the same $\gamma_*$ applies.
- (3): Iterate with every intermediate value rounded *up*. Each computed $q_j$ then bounds the exact $q_j$ from above, and the exact $q_j$ decrease when $\delta_0$ increases. The computed sequence leaves the domain (`fails_exactly`, check 15), so the exact one does too. ∎

The computed thresholds lie between the values in (1) and (3): about $0.1810$, $0.0539$, $0.01458$, $0.00378$ for $D=2,\dots,5$. With these, Corollary A′ extends as stated at the end of Section 1.3.

---

## 5. Theorem B: a conditional converse, and the third law

Assume isotropy in this section: $Z(x)$ is symmetric in its arguments. For gauge theories this is hypercubic symmetry of the Wilson action. Let $f=-\lim\log Z(x)/\operatorname{vol}(x)$, and assume $f$ is finite. The limit exists and is an infimum, because $\log Z(x)/\operatorname{vol}(x)$ is nonincreasing in each coordinate ($(\sum|\lambda|^p)^{1/p}$ is nonincreasing in $p$). Define:

- the *finite-size free energy* $\Delta(x)=\log Z(x)+f\operatorname{vol}(x)\ge0$;
- the *excess slab entropy* at time $s$, for a slice $x_\perp$, as $\log\operatorname{Tr}\hat T(x_\perp)^s$ with $\hat T=T/\|T\|$;
- in $D=2$, the *third-law function* $c(n):=\lim_{L\to\infty}L^{-1}\log\operatorname{Tr}\hat T(L)^n$, where $T(L)$ is the transfer matrix on a circle of length $L$ propagating over $n$ steps in the other direction.

Neither Grover [2] nor [1] contains a converse; this section is the part of the paper with no counterpart there.

**Theorem B1 (consequences of a certificate).** Assume the hypotheses of Theorem A hold at the cube $x_0=(N,\dots,N)$, and put $\eta_j=-\log q_j$. Then:

1. the vacuum is unique and the gap is $\ge\gamma_*$ on all spatial tori with sides $\ge N$;
2. along the dyadic cubes, $0\le\Delta(2^jx_0)\le2^{Dj}\sum_{i\ge j}\eta_i2^{-D(i+1)}$, which is doubly exponentially small: the cube partition function equals $e^{-f\operatorname{vol}}$ up to a factor $1+O(r^{2^j})$ with $r<1$;
3. for $D=2$, $c(n)\to0$ as $n\to\infty$.

*Proof.*

1. This is Theorem A.
2. Since $Q$ is invariant under rescaling $Z$ by $c^{\operatorname{vol}}$, $\eta(x):=-\log Q(x)=2^D\Delta(x)-\Delta(2x)$. With $D_j=\Delta(2^jx_0)$ this reads $D_{j+1}=2^DD_j-\eta(x_j)$. Moreover $D_j/2^{Dj}\to0$, because $\log Z/\operatorname{vol}\to-f$ along the cubes. Solving the recursion gives $D_j=2^{Dj}\sum_{i\ge j}\eta(x_i)2^{-D(i+1)}$, and $\eta(x_i)\le\eta_i$.
3. Write $\lambda_0(n)=\|T(n)\|$.
   - $\log\lambda_0(n)/n$ is nonincreasing and converges to $-f$, and the transfer representation in the second direction gives $c(n)=\log\lambda_0(n)+fn\ge0$.
   - The transfer representation also gives $\Delta(n,n)=nc(n)+\log(1+\sum_{i\ge1}(\lambda_i/\lambda_0)^n)\ge nc(n)$. So by (2), $c(2^jN)\le D_j/(2^jN)\to0$.
   - The uniform gap from (1) gives $\sum_{i\ge1}(\lambda_i(L)/\lambda_0(L))^n\le e^{-\gamma_*(n-s)}\sum_{i\ge1}(\lambda_i(L)/\lambda_0(L))^s$ for $n\ge s\ge N$, hence $c(n)\le c(s)$. So $c$ is nonincreasing on $[N,\infty)$, and $c(n)\to0$. ∎

**Theorem B2 (sufficiency under two hypotheses).** Assume:

- **(H1) Uniform gap.** There are $m>0$ and $n_*$ such that for every $\mu$ and every slice with all sides $\ge n_*$, the vacuum is unique and $|\lambda_i/\lambda_0|\le e^{-m}$ for $i\ge1$.
- **(H2) Quantitative third law.** There are $\alpha\in(0,1)$ and sizes $s_N\in\mathbb A$ with $n_*\le s_N\le\alpha N$ such that
  $$\varepsilon_N:=\sup N^{-1}\log\operatorname{Tr}\hat T_\mu(x_\perp)^{s_N}\to0,$$
  where the supremum runs over $\mu$ and over slices whose sides lie in $\{N,2N\}$.

Then:

**(i)** $1-Q(N^D)\le2(2^D-1)\exp(-m(1-\alpha)N+N\varepsilon_N)(1+o(1))$. Hence the certificate of Corollary A holds for all large $N$, and

$$\liminf_{N\to\infty}\gamma_{\rm cert}(N)\ge(1-\alpha)m,\qquad\gamma_{\rm cert}(N):=\frac{\log(1/(K_D(1-Q(N^D))))}{N}.$$

**(ii)** Let $m_\infty:=\lim_{n\to\infty}\inf\{\gamma_\mu(x_\perp):\text{all sides of }x_\perp\ge n\}$, the optimal asymptotic gap; the limit exists because the infimum is nondecreasing in $n$. Suppose that for every $m<m_\infty$ there is $n_*$ with (H1), and that for every $\alpha\in(0,1)$ (H2) holds. Then $\lim_{N\to\infty}\gamma_{\rm cert}(N)=m_\infty$.

Both hypotheses are needed in the proof: (H1) alone does not bound the slab entropy in (H2).

*Proof.*

1. *Reduction to the excited remainder.* In the telescoping product (4.2) for the cube, every factor is a directional purity $P_k(y)$, where $y$ has $k$-th side $N$ and the other sides in $\{N,2N\}$. A purity is at least the square of the largest weight, so $P_k(y)\ge(1+R_k(y))^{-2}$ with $R=\sum_{i\ge1}|\lambda_i/\lambda_0|^N$.
2. *Bound on $R$, which uses both hypotheses.* By (H1), $R\le e^{-m(N-s_N)}\sum_{i\ge1}|\lambda_i/\lambda_0|^{s_N}\le e^{-m(N-s_N)}\operatorname{Tr}\hat T^{s_N}$. By (H2) the last trace is at most $e^{N\varepsilon_N}$.
3. *Summing the factors.* Since $1-\prod(1+R_k)^{-2e_k}\le2\sum_kR_ke_k$ and $\sum_k2^{D-k}=2^D-1$, the bound in (i) follows. Then $\gamma_{\rm cert}(N)\ge m(1-\alpha)-\varepsilon_N-O(1/N)$.
4. *Upper bound in (ii).* Whenever $1-Q(N^D)\le2^{-2D-1}$, Corollary A shows that $\gamma_{\rm cert}(N)$ is a lower bound for $\gamma_1(L_\perp)$ for every slice with all sides $\ge N$. So $\gamma_{\rm cert}(N)\le\inf\{\gamma_1(L_\perp):\text{sides}\ge N\}\le m_\infty$, and by isotropy the same holds for every $\mu$.
5. *Lower bound in (ii).* By (i), $\liminf\gamma_{\rm cert}(N)\ge(1-\alpha)m$ for every $m<m_\infty$ and every $\alpha\in(0,1)$. ∎

So "the certified gap converges to the true gap" holds exactly under the hypotheses of (ii), not under (H1) for one fixed $m$. The previous version stated this too loosely.

**Theorem B3 (two dimensions: an equivalence).** Let $D=2$ and let $Z$ be isotropic with $f$ finite. The following are equivalent:

1. some cube $(N,N)$ satisfies the hypotheses of Theorem A;
2. $1-Q(N,N)\to0$ as $N\to\infty$;
3. there are $m>0$ and $n_*$ such that the circle transfer matrices $T(L)$, $L\ge n_*$, have a unique vacuum and gap $\ge m$, **and** $c(n)\to0$.

Under (3), $\lim_{N\to\infty}\gamma_{\rm cert}(N)=m_\infty=\liminf_{L\to\infty}\gamma(L)$.

*Proof.*

- (2) ⇒ (1): Corollary A.
- (1) ⇒ (3): Theorem B1.
- (3) ⇒ (2): we verify (H2) with $s_N=\lfloor\alpha N\rfloor$ (made even) and apply Theorem B2(i).
  1. For $L\in\{N,2N\}$, the transfer representation in the other direction gives
     $$\operatorname{Tr}\hat T(L)^s=\frac{Z(s,L)}{\lambda_0(L)^s}=e^{Lc(s)-sc(L)}\Big(1+\sum_{i\ge1}(\lambda_i(s)/\lambda_0(s))^L\Big),$$
     and the prefactor is at most $e^{Lc(s)}$ because $c(L)\ge0$.
  2. Fix $n_1\in\mathbb A$ with $n_1\ge n_*$. Using the gap at circle $s$, the sum is at most $e^{-m(L-n_1)}\operatorname{Tr}\hat T(s)^{n_1}$, and by the same splitting $\operatorname{Tr}\hat T(s)^{n_1}\le e^{sc(n_1)}C_1$ with $C_1=\operatorname{Tr}\hat T(n_1)^{n_1}<\infty$.
  3. Hence $N^{-1}\log\operatorname{Tr}\hat T(L)^s\le2c(\alpha N)+N^{-1}\log(1+C_1e^{\alpha Nc(n_1)-m(N-n_1)})$, which tends to 0 when $\alpha c(n_1)<m$. So (H2) holds.
- *Final claim.* Condition (3) for one $m$ implies it for every $m<m_\infty$ (with a larger $n_*$), and the argument above gives (H2) for every small $\alpha$. Apply Theorem B2(ii). ∎

**What is, and is not, settled.**

- A certificate is a **sufficient** condition for a uniform gap with a unique vacuum. It is necessary only under the additional hypothesis (H2) (or, in $D=2$, $c(n)\to0$).
- In two dimensions the certificate is equivalent to "uniform gap **plus** the third law $c(n)\to0$". By Theorem B1(3), the third law cannot be dropped from condition (3) of B3 without proving it from the gap.
- We could **not** prove that a uniform gap with a unique vacuum implies $c(n)\to0$. The gap bounds each excited level, $|\lambda_i/\lambda_0|\le e^{-m}$, but not the *number* of excitations at zero energy density, that is, the multi-particle entropy $\operatorname{Tr}\hat T(L)^n\approx\exp(L\,c(n))$. In every gapped example we know (free gases, exactly solvable models, cluster-expansion regimes) one has $c(n)=O(e^{-mn})$.
- **Conjecture B.** In every reflection-positive lattice model with a uniform transfer gap and a unique vacuum, $c(n)\to0$ (in $D=2$), and (H2) holds (in $D\ge3$).
- In $D\ge3$, sufficiency is proved only under (H2). This holds whenever the slab free energy approaches $f$ faster than $s^{2-D}$, which is true in the cluster-expansion regime (Known result 5.1). Necessity of (H2) for $D\ge3$ is open; only B1(2) is proved.

**Known result 5.1 (strong coupling) [6; 9, Part II].** At sufficiently strong coupling (small $\beta$), the free energy of lattice gauge theories with compact $G$ on tori has a convergent polymer expansion. Polymers that do not wrap the torus produce $-f\operatorname{vol}(x)$ exactly, and polymers that wrap have size $\ge\min_kx_k$. Hence $|\Delta(x)|\le C\operatorname{vol}(x)e^{-\kappa\min_kx_k}$, which gives $1-Q(N^D)\le C'N^De^{-\kappa N}\to0$. So the certificate holds for large $N$ throughout the strong-coupling regime. We cite this and do not reprove it. Explicit constants for 4D $SU(2)$ at $\beta_{\rm Wilson}<1/32$ are derived in the companion paper [5, Theorem 7.1].

### 5.1 Failure modes: where the criterion correctly fails

**Proposition B4.**

1. *Degenerate or gapless vacua.* If, for tori of arbitrarily large size, the vacuum is degenerate or the gap tends to 0, then the hypotheses of Theorem A fail at **every** base point. This is the contrapositive of Theorem A; compare [4, Prop. S3].
2. *Quantitative form.* If $\Delta(x)\to\log g$ along the cubes, as is typical of a phase with $g$ vacua and exponentially small tunnelling, then $Q(N^D)\to g^{-(2^D-1)}$. *Proof.* $\eta=2^D\Delta(x)-\Delta(2x)\to(2^D-1)\log g$. ∎
3. *Critical points.* At a critical point with a conformal limit, $\Delta(N,N)\to\log Z_{\rm CFT}(\tau=i)$, and $Q(N,N)\to Z_{\rm CFT}(i)^{-3}<1$ in $D=2$.

How the cases behave:

- **Ordered phases** (symmetry-breaking degeneracy). 2D Ising: $g=2$, $Q\to1/8$ (check 34). Three-state Potts: $g=3$, $Q\to1/27$ (check 47).
- **Topological degeneracy: the deconfined (2+1)D $\mathbb Z_2$ gauge theory.** On $T^3$, $Z/e^{-f\operatorname{vol}}\to|\mathrm{Hom}(\pi_1(T^3),\mathbb Z_2)|/|\mathbb Z_2|=4$, the $\mathbb Z_2$ topological field theory value and the ground-state degeneracy on $T^2$. So $Q\to4^{-7}\approx6.1\cdot10^{-5}$, which is attained exactly as $\beta\to\infty$ (Section 6.3; check 51). Grover's treatment of nearly degenerate states by symmetry twists [2, Sec. IV], applied to the toric code in a field, goes further: it bounds the splitting and the gap above the quasi-degenerate multiplet. Our criterion only detects that the vacuum is not unique.
- **Higgs phase.** With a charge-1 Higgs field (the $\mathbb Z_2$ gauge–Higgs model of Fradkin–Shenker [12]), the Higgs region is analytically connected to the confining region and has a unique gapped vacuum. So we expect certificates to hold there for large $N$; we did not compute this. A certificate detects a gap, not confinement. This agrees with the companion paper yang_mills_1 [13]. With a charge-2 Higgs field coupled to $U(1)$, the phase has $\mathbb Z_2$ topological order, and the criterion fails as in the deconfined case.
- **Critical points.** 2D Ising at $K_c$: $Q(128,128)=0.146643$ against $Z_{\rm CFT}(i)^{-3}=0.146646$ (check 33).
- **Entropy factors.** These are the content of (H2) and Theorem B1(3). In all our examples the reported base side $N_0$ (Section 7) is about $4\xi$ in lattice units, where $\xi$ is the correlation length.

---

## 6. Wilson lattice gauge theories: the gauge-invariant formulation

### 6.1 Which Hilbert space, which transfer operator (and when a Hamiltonian)

For a gauge theory satisfying (W1)–(W3), Theorem A applied through Known result 3.2 concerns the transfer matrix $T_1(L_\perp)$ on $\mathcal H_{\rm phys}(L_\perp)$, the gauge-invariant subspace of $L^2(G^{E_\perp})$, and the gap is the transfer-eigenvalue gap $\log(\lambda_0/\lambda_1)$. It is the gap of the Hamiltonian $-\log T_1$ on all of $\mathcal H_{\rm phys}$ under the additional condition (W4) of Known result 3.2, which holds for the Wilson weight at $\beta>0$; without (W4) it is the gap of $-\log T_1$ on the support of $T_1$.

- *Gauss law.* Gauge invariance is built into the statement through $Z=\operatorname{Tr}_{\mathcal H_{\rm phys}}T^t$: integrating the temporal links in the path integral produces the projection $P_0$ onto gauge-invariant states. No gauge-variant state enters, and no gauge fixing beyond temporal gauge is used.
- *Electric-flux sectors.* $\mathcal H_{\rm phys}$ decomposes into electric-flux sectors labelled by characters of the centre $Z(G)$ along each spatial cycle. These sectors are invariant under $T_1$. The full trace $Z$ sums over all of them, so the certified vacuum is unique in all of $\mathcal H_{\rm phys}$, and the gap bound covers glueball-type states and torelons (flux-carrying states) alike.
- *Consequence.* In a confining phase the torelon in a sector with nontrivial flux through a cycle of length $L$ costs about $\sigma L$, so a certificate is compatible with the flux sectors. In a deconfined phase with topological order, the flux sectors are quasi-degenerate; since they are all in the trace, $Q$ stays bounded away from 1 and the criterion fails, as it must (Proposition B4).

The same statement with the sum restricted to the trivial flux sector would be a different, weaker certificate (a gap in the vacuum sector only); we do not use it.

### 6.2 Infinite volume and decidability

**Remark (infinite volume; standard consequence).** With $\Omega$ the vacuum of $T_1(L_\perp)$ and $A,B$ gauge-invariant operators localized in a time slice,

$$|\langle\Omega,A\hat T^tB\Omega\rangle-\langle\Omega,A\Omega\rangle\langle\Omega,B\Omega\rangle|\le e^{-\gamma_*t}\|A\Omega\|\,\|B\Omega\|,\qquad\hat T=T/\|T\|,$$

uniformly in $L_\perp$. Therefore every limit point of the torus vacua (first $T\to\infty$, then $L_\perp\to\infty$) has exponential clustering in the time direction at rate $\ge\gamma_*$, and by hypercubic symmetry in every lattice direction. This is the lattice mass gap at a fixed lattice spacing, not a statement about a continuum limit.

**Proposition 6.1 (semi-decidability) [T].** Suppose $G$ is finite and $\beta$ is computable, so that $Z(x)$ on a finite torus is a finite sum of computable reals. Then the inequality $1-Q(x_0)<\bar\delta_D$ (Proposition 4.7), or the closed form of Corollary A, is a strict inequality between computable reals, which interval arithmetic confirms in finite time whenever it is true. Hence the set of $\beta$ for which some base point gives a certificate is recursively enumerable, and by Theorem A it is contained in the set of couplings with a uniform lattice gap. Whether the two sets coincide is the subject of Theorem B. The same holds in principle for compact Lie groups, using character expansions with explicit tails, although nothing of the sort is feasible in practice for 4D $SU(N)$.

### 6.3 A gauge-theory example in three dimensions

For the (2+1)-dimensional $\mathbb Z_2$ lattice gauge theory, the expansion $e^{\beta\sigma_p}=\cosh\beta\,(1+t\sigma_p)$ with $t=\tanh\beta$, together with Wegner duality on the torus, gives

$$Z_G(x)=(\cosh\beta)^{P}\,2^{E}\cdot\tfrac12\sum_{h\in\{0,1\}^3}Z_h(x),$$

where $Z_h$ is the dual Ising partition function with antiperiodic seams in the directions $h$, with weight $t$ per unsatisfied bond. The twist $h$ corresponds to the homology class of a 2-cycle on $T^3$, which is where the electric-flux sectors of Section 6.1 enter. Hence $Q(2)=2^7W(4^3)/W(2^3)^8$ with $W=\sum_hZ_h$. As $\beta\to\infty$, $W=8\cdot2^{\operatorname{vol}}$ exactly, so $Q(2)\to2^7\cdot8/8^8=4^{-7}$, the topological value.

Rigorous results (Appendix B.5): at $t=1/16$ and $t=9/64$ ($\beta\approx0.063$, $0.142$) the criterion holds on the base $2^3$, which certifies a gap $\ge1.94$ and $\ge0.47$ of the gauge-theory transfer matrix on $\mathcal H_{\rm phys}(L_2\times L_3)$, uniformly over **all** spatial tori with $L_2,L_3\ge2$ (any aspect ratio) and including all electric-flux sectors. At $t=225/256$ (deconfined) $Q(2)$ is within 1% of $4^{-7}$ and the criterion fails (checks 49–51). These couplings are deep in the strong-coupling region, where the gap is known by cluster expansion [6, 9].

---

## 7. Validation on exactly computable models

The models of this section are already rigorously understood. The computations test the theorems where the answer is known: the criterion must certify gaps where they exist, and must fail at criticality, in ordered phases and in deconfined phases. Full tables and methods are in Appendix B.

**Arithmetic.** Every certificate is produced by `verify.py` in one of three types of arithmetic:

- **[EXACT]** exact integer or rational arithmetic;
- **[ARB]** Arb ball arithmetic (python-flint) on proven closed formulas;
- **[FP+]** IEEE-754 doubles on nonnegative data, with an explicit rounding count for every computed partition function and the final ratio formed in exact rational arithmetic (Appendix C).

**Reported base sides.** Where a table reports $N_0$, it means precisely: the criterion of Theorem A, with the exact recursion $\Psi_D$ started from the cubic base point $(N_0,\dots,N_0)$ and the upper end of the rigorous enclosure of $1-Q$, succeeds; and at $N_0-1$ the iteration started from the *lower* end of the enclosure, with every intermediate value rounded up, provably leaves the domain of Theorem A. We do **not** claim that $N_0$ is the smallest successful base side: we have no monotonicity argument in $N$, and failure is certified only at the adjacent size $N_0-1$. (The previous version called $N_0$ minimal; that was not justified.) It says nothing about non-cubic base points, other recursions (such as the two-defect recursion of [1] or Grover's [2]), or the true gap. A return value `False` from `certify` alone is never used as evidence.

**Conclusions.**

1. **The criterion certifies gaps where they exist** (all [ARB] or [EXACT] unless noted):
   - 2D Ising for $K=0.10$ to $0.44$, with $N_0$ from 2 to 1305, and $N_0m\in[3.6,4.9]$ where $m$ is the exact inverse correlation length;
   - 2D $\mathbb Z_2$, $\mathbb Z_3$, $U(1)$ and $SU(2)$ lattice gauge theories, with $N_0\propto\sqrt\beta$ for $SU(2)$ (a toy version of the growth of $N_0$ with the correlation length);
   - three-state Potts at $\beta=0.267$ and $0.575$, in exact integer arithmetic;
   - the massive Gaussian field in $D=2,3,4$ (in $D=4$ at $N=10$);
   - (2+1)D $\mathbb Z_2$ gauge theory at strong coupling ([FP+]).
2. **Aspect ratios.** For the 3D Gaussian field, the freezing-path bound of Theorem A is verified directly on six spatial tori with aspect ratios up to 25 (check 19).
3. **Asymptotic exactness** (illustrating Theorem B2(ii)/B3). At $K=0.3$ the certified gap at $N=8,\dots,256$ increases from $0.177$ to $0.6115$, against the exact $0.6334$ (check 32).
4. **Negative controls fail as they must**: at $K_c$ ($Q\to Z_{\rm CFT}(i)^{-3}$), in the ordered Ising and Potts phases ($Q\to g^{-(2^D-1)}$), near the Potts transition, in the deconfined $\mathbb Z_2$ phase ($Q\to4^{-7}$), and at base sides below $N_0$.
5. **Soundness of the recursion on data.** On exact 2D Ising and 3D Gaussian data, $Q(2x)\ge\Psi_D(Q(x))$ holds wherever $\Psi_D$ is defined (checks 17–18). The margins are large, so these checks test soundness, not sharpness. Sharpness of the scalar step is shown by the equality case of Lemma 4.1 (check 4).

Nothing here proves anything beyond known results for these models: the full disordered phase of 2D Ising is understood exactly [14, 15, 16]; 2D Potts has exponential decay for all $\beta<\beta_c$ [17]; 2D gauge theories are exactly solvable [18]; and the 3D $\mathbb Z_2$ points lie inside the cluster-expansion region [6, 9]. We claim **no** regime in which the certificates prove something beyond known expansions.

---

## 8. Bearing on the Yang–Mills mass gap problem, and companion papers

**What this does.** For 4D lattice gauge theory with a weight satisfying (W1)–(W3), at a **fixed** coupling, Theorem A reduces a uniform transfer-matrix gap with a unique vacuum, on the gauge-invariant Hilbert space of every spatial torus with sides $\ge N$, to one finite inequality between $Z(N^4)$ and $Z((2N)^4)$. The hypercube version of this reduction, with threshold $1/450$, is Grover's [2]. It yields exponential clustering of gauge-invariant observables in every infinite-volume limit point, and it is semi-decidable in principle (Proposition 6.1). It holds throughout the strong-coupling regime (Known result 5.1) and is necessary under the additional hypothesis (H2) (Theorem B2).

**What it does not do.**

1. **No continuum limit.** The Clay problem [19] asks for a quantum Yang–Mills theory on $\mathbb R^4$ satisfying Wightman- or Osterwalder–Schrader-type axioms, with a mass gap. That requires $\beta\to\infty$ with physical quantities held fixed in units of the gap, and control of renormalization: the programme of Balaban [20] and its exposition by Dimock [21]. A lattice gap at fixed $\beta$, in lattice units, says nothing about whether the gap survives in physical units.
2. **No 4D $SU(N)$ certificate is computed** at intermediate coupling. Rigorously enclosing $Z((2N)^4)$ means integrating over $4(2N)^4$ group variables.
3. **Monte Carlo is not a proof.** Estimating $Q(N^4)$ by simulation would give evidence, not a certificate, and $Q$ is a ratio of partition functions whose estimation involves free-energy differences of size $e^{-O(N^4)}$ before cancellation.
4. **The required $N$ grows with the correlation length.** In our examples $N_0\approx4\xi$. By asymptotic freedom $\xi$ grows exponentially in $\beta$ for $SU(N)$, so any computational certificate is confined to a range of $\beta$ of order 1.
5. **A gap is not confinement.** A certificate certifies a gap, not an area law [13].

**What would be needed beyond this.** (a) A rigorous, scalable method to bound $Q(N^4)$ at moderate $\beta$, for example a renormalization-group map that propagates certificates from scale $N$ to $2N$ while $\beta$ flows; (b) uniformity of the certified gap in physical units along the renormalization trajectory; (c) construction of the continuum limit and verification of the Osterwalder–Schrader axioms. The purity bootstrap supplies only a finite-volume-to-infinite-volume step at a single scale. Structurally it is a multiplicative analogue of finite-size criteria such as Knabe's [22] and those of Nachtergaele [23] and Gosset–Mozgunov [24]; unlike those, it does not require frustration-freeness, which pure gauge theories lack.

**Companion papers** (same authors, rStation problem yang_mills).

- **yang_mills_1** [13] audits an Elitzur-type argument that a mass gap implies confinement, and shows by a reflection-positive 4D $\mathbb Z_2$ gauge–Higgs example that a gauge-invariant transfer gap with a unique vacuum can coexist with a perimeter law. This is why a certificate here is never evidence of confinement.
- **yang_mills_2** [5] proves a Bakry–Émery-type mass gap for 4D $SU(2)$ lattice Yang–Mills at $\beta_{\rm Wilson}<1/8$ and, in its Section 7, uses this paper's Corollary A′ (threshold $2^{-9}$, gap $\log(1/(120\delta))/N$), Known result 5.1 and Theorems B1–B2. These statements are unchanged in this version, with the same labels. All rows of [5, Table 3] have $\delta\le1.9\cdot10^{-3}<2^{-9}$, so they remain valid as stated. Proposition 4.7 could only lower the base sides $N_0$ reported there; we have not recomputed them. The bootstrap proof itself is supplied here, not in [5]. Since the hypercube version of Corollary A′ (with Grover's threshold) is also implied by [2, Eq. (14)], [5] can equally rely on [2] for hypercubic spatial tori.
- **yang_mills_3** [25] proves a volume-uniform spectral gap for the $SU(2)$ Kogut–Susskind Hamiltonian at strong coupling. The Kogut–Susskind Hamiltonian acts on the same gauge-invariant space $\mathcal H_{\rm phys}$ as the transfer matrices of Section 6, but it is a different operator (the Hamiltonian limit, not $-\log T$ at fixed lattice spacing). Its gap and the gaps certified here are therefore not directly comparable.

**We make no claim of progress on the Clay problem.**

---

## 9. Verification

`verify.py` runs 66 numbered checks; 15 of them are negative controls, i.e. checks whose expected outcome is that a certificate fails, and which could have come out otherwise. All pass; the full output is in `verify_output.txt`. The script prints the versions of Python, sympy, mpmath, numpy and python-flint, and includes a notebook fallback (`os.getcwd()` when `__file__` is undefined). A full run took about 16 minutes on two cores; `--quick` skips the slowest items (about 9 minutes).

- Part I (checks 1–8): the algebra of Section 4, including the corrected identity in the proof of Lemma 4.2 (check 2).
- Part II (checks 9–18): the comparison with Grover. This reproduces his threshold formula and his $D=3$ chain, checks the closed-form comparison and the exact thresholds of Proposition 4.7, and tests soundness of $\Psi_D$ on exact data.
- Part III (checks 19–20): aspect ratios and the need for freezing.
- Part IV (checks 21–51): the validation of Section 7 and Appendix B.
- Part V (checks 52–65): the audit of [1] (Appendix A).

The code in `code/`: `bootstrap.py` ($\Psi_D$, $K_D$, `certify`, `certify_reason`, `fails_exactly`, Grover's thresholds and chain); `ising2d.py` (Kaufman's formula); `gauge2d.py` (character expansions); `potts2d.py` (exact integer and [FP+] transfer columns); `freefield.py`; `z2gauge3d.py` and `z2_brute.py` ($\mathbb Z_2$ gauge reduction and brute-force check); `chain_exact2.py`, `mps_trial.py`, `sec5_chain.py` (audit of [1]); `tfim.py`.

---

## 10. Limitations

- **The overlap with Grover is substantial.** The higher-dimensional criterion, the test ratio and the finite-to-infinite-volume mechanism are his [2]. Our contributions (a)–(d) are refinements. Item (a) improves constants and thresholds of the same mechanism. Item (b) extends the conclusion from hypercubes to all spatial tori. Item (c) is conditional, and an equivalence only in $D=2$. Item (d) is careful bookkeeping of standard transfer-matrix theory.
- The comparison in Section 2.3 is with the statement of [2, Eq. (14)]. Grover's argument may yield sharper constants than he states, and we have not tried to extract them.
- Proposition 4.7 rests on a finite exact computation of a scalar recursion. Its "failure" half concerns only the criterion of Theorem A.
- Theorem B is an equivalence only in $D=2$, and only together with the third law $c(n)\to0$. Whether a uniform gap implies that law (Conjecture B) is open. For $D\ge3$, sufficiency needs (H2), and necessity of (H2) is open.
- All certified examples lie in regimes that are already rigorously controlled. The 3D $\mathbb Z_2$ certificate uses a $4^3$ torus and covers only $\beta\lesssim0.15$.
- The [FP+] certificates rely on IEEE-754 round-to-nearest arithmetic, the absence of underflow (asserted at run time) and the corrected error-exponent recursion of Lemma C.1. They are not interval computations. The previous version used an incorrect counting lemma (Appendix C); the enclosures have been regenerated. The Potts certificates and all two-dimensional Ising and gauge computations used in the main conclusions are exact or Arb.
- Known result 3.2 is standard; we made its hypotheses explicit but did not re-derive every step of the transfer-matrix construction for general compact $G$.

---

## Appendix A. Audit of the abstract part of [1]

All checks in this appendix are in Part V of `verify.py` (checks 52–65). Conclusion: **we found no gap or error** in the abstract part of [1] (its Section 4) or in the scalar deductions of its Section 5. Part of its thermal table and all of its variational input were checked independently. We make no claim about the table entries we did not recompute.

**A.1 Identities.** Sympy reduces the difference of the two sides of [1, (4.5)] and [1, (4.6)] to 0 for generic positive symbols. Both are instances of (4.1): (4.5) with $\mu$ = space and $\nu$ = temperature at $x=(n,b)$, and (4.6) with the roles exchanged at $x=(2n,b)$. The identity $f(1-(1-u)^3)=G(u)u^2$ and $f'(u)=u/(1-u)^3$ [1, (4.9)] are verified exactly.

**A.2 Lemma 4.1 of [1].** The proof is correct: $1-P'=2\sum_{i<j}w_i^2w_j^2/P^2$ and $(1-P)^2=(2\sum_{i<j}w_iw_j)^2\ge4\sum_{i<j}w_i^2w_j^2$. The bound is sharp, with equality for two equal weights.

**A.3 Lemma 4.2 and Proposition 4.3 of [1].** The proofs are correct as written. Lemma 4.2 uses only $T(n,b)\le1$, $S(2n,b)\le1$, monotonicity of $f$, and the fact that all inputs of $f$ lie in $[0,1)$. Proposition 4.3 uses the induction $u_{j+1}=Cu_j^2<u_j$ (via $G(u_j)\le G(u_0)\le C$), the interpolation (4.15) (two applications of $\ell^p$-monotonicity), and the final estimate (4.17), which needs $3/(C(1-3u_0))<1$. Two minor points of presentation: the hypothesis "for each $b>0$" is used only at $b=2^jb_0$ and $2^{j+1}b_0$; and the proof needs $Z_L(b)=\sum|\lambda_i(b)|^L$ only for even $L$ in the dyadic intervals, so it applies to classical two-dimensional models with integer time extent. On 2D Ising data the conclusion of Lemma 4.2 and (4.15) hold with large margins (checks 57–58). On the transverse-field Ising chain at $h=2$ the pair $(n_0,b_0)=(8,3)$ satisfies [1, (4.11)] with the row $u_0=1/100$, $C=5$ (check 64, numerical); at $h=1/2$ both purities equal $1/2$ and the criterion fails (check 65).

**A.4 Section 4.3 constants of [1].** $G(1/8)=913952/117649<79/10$, $3/(C(1-3u_0))=48/79$; for the second row $9/(2(1-3/100)^2)=45000/9409<5$ and $3/(5\cdot97/100)=60/97$.

**A.5 Section 5 deductive chain of [1]** (taking the table of its Lemma 5.1 as given), in exact rational arithmetic (checks 59–60). From the $b=21/2$ table: the sector margins $19/(12\cdot10^6)$, $7/(12\cdot10^6)$, $3/(4\cdot10^6)$; the filter margins ($>0.0301$, $>0.3463$); all inequalities (5.5); $R(0.88),R(0.99),R(0.998)$; and $S(60,105/4)>0.8756$, $T(120,105/4)>0.87605$. From the $b=49/4$ table: $B_J=318604.54848175$ exactly, the filter margins, $m_J$, $m_N$ and the margin $0.0693$ in the $Z_{72}$ bound. With $p_0$, $q_0$ from their exact definitions (5.7)–(5.8), six rounded updates of [1, Lemma 4.2] reproduce every entry of the table in [1, Section 5.3].

**A.6 Independent enclosures of [1, Lemma 5.1] (partial).** We built the integer matrices $H_n(g)$ in the weight basis, block by block in total weight, following [1, (2.3), (2.5), (B.1)], computed exact characteristic polynomials with FLINT, isolated their roots rigorously, and summed $e^{-b(\lambda+an)}$ in Arb. Every enclosure lies within the stated error of the corresponding centre of [1]: $b=49/4$, $n=4,\dots,8$, $g=1,P$ (the $n=8$ values were computed once; `verify.py` re-checks $n\le7$, check 61), and $b=21/2$, $n=6$, $g=1,P,C$ (check 62). We did not check $n\ge9$ at $b=49/4$, nor $n=8,10$ at $b=21/2$, and we did not re-implement the packed-integer Poisson algorithm of [1, Appendices A–B].

**A.7 Appendix C of [1].** Implementing the entry rules (C.4)–(C.5) with Tables 1–2 reproduces the block dimensions (C.6) and the exact integers $U_N,V_N$. The integer inequalities (C.8) hold for $N=72$ and $120$, with $U_{72}/V_{72}=-1.40148211260\ldots$ and $U_{120}/V_{120}=-1.40148210517\ldots$ (check 63). Hence [1, Lemma C.2] is confirmed independently.

---

## Appendix B. Validation details

### B.1 Two-dimensional Ising model [ARB]

Kaufman's formula [15, 26] gives the exact partition function of the $N\times M$ torus. We checked it against brute-force transfer matrices to $10^{-15}$; the prefactor cancels in $Q$. The exact asymptotic gap in the disordered phase is $m=2(K^*-K)$ with $\tanh K^*=e^{-2K}$.

**Table B1.** $N_0$ as defined in Section 7 (certificate at $N_0$, rigorous failure at $N_0-1$; no minimality claimed). Rows marked * are re-run by `verify.py` (checks 27–31); the others were computed with the same code and the same rigorous failure test.

| $K$ | $N_0$ | $1-Q(N_0)$ | certified uniform gap at $N_0$ | exact $m$ | $N_0m$ |
|---|---|---|---|---|---|
| 0.10* | 2 | 0.1493 | 0.1811 | 2.1059 | 4.21 |
| 0.20* | 4 | 0.0729 | 0.2646 | 1.2226 | 4.89 |
| 0.30* | 6 | 0.1601 | 0.0404 | 0.6334 | 3.80 |
| 0.35 | 10 | 0.1428 | 0.0434 | 0.3895 | 3.90 |
| 0.40* | 22 | 0.1667 | 0.0092 | 0.1677 | 3.69 |
| 0.42 | 43 | 0.1772 | 0.0017 | 0.0840 | 3.61 |
| 0.43* | 84 | 0.1762 | 0.0011 | 0.0431 | 3.62 |
| 0.44 | 1305 | 0.1807 | $1.1\cdot10^{-5}$ | 0.00275 | 3.59 |

*Asymptotic exactness.* At $K=0.3$ the certified gap at $N=8,16,32,64,128,256$ is $0.177$, $0.371$, $0.492$, $0.558$, $0.593$, $0.6115$, against the exact $0.6334$. At $K=0.4$, $N=256$, it is $0.1488$ against $0.1677$.

*Negative controls.* At $K_c$, $Q(N,N)=0.14286$, $0.14590$, $0.14647$, $0.14660$, $0.14663$, $0.146643$ for $N=4,\dots,128$, converging to $Z_{\rm CFT}(i)^{-3}=0.146646$ with $Z_{\rm CFT}(i)=(\theta_2+\theta_3+\theta_4)/(2\eta)$. At $K=1/2$ and $3/5$, $Q\to1/8$ to nine digits by $N=32$–$64$.

### B.2 Two-dimensional lattice gauge theory [ARB]

On a closed surface of genus $g$ with $A$ plaquettes, $Z=\sum_Rd_R^{2-2g}(c_R/d_R)^A$ [18, 27]. For the torus, $Z(t,L)=\sum_R\lambda_R^{tL}$ with $\lambda_R=c_R/(d_Rc_0)$: for $SU(2)$, $\lambda_j=I_{2j+1}(\beta)/I_1(\beta)$; for $U(1)$, $\lambda_n=I_n(\beta)/I_0(\beta)$; for $\mathbb Z_N$, the normalized discrete Fourier transform of $e^{\beta\cos(2\pi g/N)}$. Tails are bounded rigorously with $I_n(\beta)\le(\beta/2)^ne^{\beta^2/4}/n!$. The transfer matrix on a circle of length $L$ is $T(L)=\sum_R(c_R/d_R)^L|\chi_R\rangle\langle\chi_R|$, so its gap is $\sigma L$ with $\sigma=-\log\lambda_{\rm fund}$: it is the torelon energy (2D pure gauge theory has no glueballs).

**Table B2.** $N_0$ as defined in Section 7, no minimality claimed (all rows: certificate at $N_0$, rigorous failure at $N_0-1$; rows marked * re-run by `verify.py`, checks 35–39).

| group | $\beta$ | $N_0$ | $1-Q(N_0)$ | certified uniform gap (all $L\ge N_0$) | true $\min_{L\ge N_0}$ gap $=\sigma N_0$ |
|---|---|---|---|---|---|
| $\mathbb Z_2$* | 1 | 4 | 0.0496 | 0.370 | 1.089 |
| $\mathbb Z_2$ | 3 | 25 | 0.1618 | 0.0089 | 0.124 |
| $\mathbb Z_3$ | 2 | 6 | 0.0407 | 0.282 | 0.876 |
| $U(1)$* | 2 | 4 | 0.0249 | 0.476 | 1.439 |
| $U(1)$ | 8 | 8 | 0.1030 | 0.100 | 0.536 |
| $SU(2)$ | 1 | 2 | 0.0132 | 1.27 | 2.853 |
| $SU(2)$* | 4 | 3 | 0.0877 | 0.283 | 1.255 |
| $SU(2)$ | 8 | 4 | 0.1498 | 0.089 | 0.797 |
| $SU(2)$* | 16 | 6 | 0.1144 | 0.111 | 0.580 |
| $SU(2)$* | 32 | 8 | 0.1703 | 0.0195 | 0.381 |

For $SU(2)$, $N_0$ grows like $\sqrt\beta$, because $\sigma\approx3/(2\beta)$ and the defect is about $12\lambda_{1/2}^{N^2}$.

### B.3 Three-state Potts model [EXACT; FP+ for some negative controls]

Transfer matrices on circles of length up to 10, with a symmetry reduction over translations, reflection and $S_3$; weights 1 (equal neighbours) and $x=s^2$ (unequal) with $s$ dyadic. In the exact version every bond weight is multiplied by $4^k$ ($s=a/2^k$), which makes all quantities integers and leaves $Q$ unchanged. The exact and [FP+] values agree within the [FP+] enclosure at $N=3,4$ (check 38). $\beta_c=\log(1+\sqrt3)\approx1.005$.

| $\beta$ | $N$ | $1-Q(N)$ | arithmetic | status |
|---|---|---|---|---|
| 0.2671 | 3 | 0.039674 | EXACT | **certificate**, gap $\ge0.574$ (check 41) |
| 0.5754 | 4 | 0.186 | EXACT | criterion provably fails at this $N$ (check 43) |
| 0.5754 | 5 | 0.067773 | EXACT | **certificate**, gap $\ge0.228$ (check 42) |
| 0.9400 | 5 | 0.924 | FP+ | fails (near-critical) (check 44) |
| 1.3863 | 4, 5 | $Q=0.03691$, $0.03701$ | FP+ | ordered, $Q\to3^{-3}$; fails (checks 45–47) |

### B.4 Massive Gaussian free field [ARB]

$\log Z=-\tfrac12\sum_k\log(m^2+\sum_\mu4\sin^2(\pi k_\mu/x_\mu))$ on tori, $m=1$; the transfer matrix is a tensor product of oscillators with exact gap $2\,\mathrm{arsinh}(m/2)=0.96242$ on every spatial torus.

| $D$ | $N$ | $1-Q(N^D)$ | certified uniform gap (all spatial tori with sides $\ge N$) |
|---|---|---|---|
| 2 | 4 | 0.173 | 0.0287 |
| 2 | 8 | 0.0048 | 0.444 |
| 3 | 8 | 0.0198 | 0.111 |
| 3 | 16 | $1.6\cdot10^{-5}$ | 0.483 |
| 4 | 10 | 0.0140 | 0.0046 |
| 4 | 14 | $4.4\cdot10^{-4}$ | 0.209 |

The rows $N=4$ ($D=2$), $8$ ($D=3$), $10$ ($D=4$) are re-run by `verify.py` (checks 21, 23, 25), together with rigorous failures at $N=3,6,8$ (checks 22, 24, 26).

### B.5 (2+1)D $\mathbb Z_2$ gauge theory [EXACT + FP+]

The reduction of Section 6.3 was verified on $2^3$ exactly, by brute force over all $2^{24}$ link configurations (check 48). $W(2^3)$ is exact. $W(4^3)$ comes from the $4\times4$ cross-section transfer matrix ($2^{16}$ states) in the three spatial twist classes, with and without the temporal flip. Twist sectors related by cubic symmetry, computed independently, agree to $\le2\cdot10^{-13}$. The deconfinement transition is at $\beta_c\approx0.7614$.

| $t=\tanh\beta$ | $\beta$ | $1-Q(2)$ | status (base $2^3$) | certified uniform gap |
|---|---|---|---|---|
| 1/64 | 0.0156 | $2.86\cdot10^{-6}$ | **certificate** | 4.716 |
| 1/16 | 0.0626 | $7.32\cdot10^{-4}$ | **certificate** (check 49) | 1.944 |
| 9/64 | 0.1416 | 0.0187 | **certificate** (check 50) | 0.473 |
| 0.1914 | 0.1938 | 0.0637 | not at $N=2$ | – |
| 1/4 | 0.2554 | 0.181 | not at $N=2$ | – |
| 0.5625 | 0.6365 | $Q=2.73\cdot10^{-4}$ | not at $N=2$ | – |
| 0.7656 | 1.0097 | $Q=5.83\cdot10^{-5}$ | deconfined, $Q\to4^{-7}$ | – |
| 0.8789 | 1.3709 | $Q=6.09\cdot10^{-5}$ | deconfined, fails (check 51) | – |

Rows without a check number come from the same code (`code/z2gauge3d.py`) but are not re-run by `verify.py`. For $\beta\le0.41$, failure at $N=2$ only means that the $2^3$ base is too small; it is not evidence of a phase change.

---

## Appendix C. Floating-point error budget for [FP+]

[FP+] is used for $W(4^3)$ in the $\mathbb Z_2$ gauge theory, for three Potts negative controls, for the Ising data of checks 57–58, and for one quick-mode Potts certificate. Everything else is exact or Arb.

**Model.** IEEE-754 binary64, round to nearest, unit roundoff $u=2^{-53}$. Every operation is an addition or multiplication of nonnegative numbers. Underflow is excluded by an assertion in the code (every entry of every intermediate vector is $\ge2^{-500}$, so all products stay normal), and overflow cannot occur at these sizes.

**Lemma C.1 (corrected).** Assign to every quantity of a computation an *error exponent* $N$ recursively: $N=0$ for an exact input, $N=1$ for an input obtained by one rounding of an exact value, and for nonnegative operands
$$N(\mathrm{fl}(\hat a\hat b))=N(\hat a)+N(\hat b)+1,\qquad N(\mathrm{fl}(\hat a+\hat b))=\max(N(\hat a),N(\hat b))+1 .$$
If no underflow or overflow occurs, every computed $\hat z$ satisfies $z(1-u)^{N(\hat z)}\le\hat z\le z(1+u)^{N(\hat z)}$, where $z$ is the exact value.

*Proof.* Induction over the computation. If $\hat a\in[a(1-u)^{m},a(1+u)^{m}]$ and $\hat b\in[b(1-u)^{k},b(1+u)^{k}]$ with $a,b\ge0$, then $\hat a\hat b\in[ab(1-u)^{m+k},ab(1+u)^{m+k}]$ (the exponents **add**), and $\hat a+\hat b\in[(a+b)(1-u)^{\max(m,k)},(a+b)(1+u)^{\max(m,k)}]$. The rounding of the operation contributes one more factor $(1+\epsilon)$, $|\epsilon|\le u$. ∎

*Correction of the previous version.* The previous version of this lemma bounded the error by the maximal number of rounded operations on an input-to-output path. That is false for products of approximate quantities, because a rounding error that enters both factors is counted twice. A referee gave an exact binary64 counterexample: with $a=$ `0x1.e47682fa8c6ecp+0`, $b=$ `0x1.156393c08be44p+0`, $y=\mathrm{fl}(ab)$ and $z=\mathrm{fl}(y^2)$, one has $(z/(ab)^2-1)/u=-2.1278\ldots$, which violates the old bound $(1-u)^2$ but satisfies the corrected one, $N(z)=2\cdot1+1=3$. The code now implements the corrected recursion (`depth_Z4`, `depth_potts`); check 66 reproduces the counterexample.

For a sum of $k$ nonnegative terms, every summation order (sequential or NumPy's pairwise reduction) is a binary tree with $k$ leaves and depth at most $k-1$. So $N\le\max_iN_i+(k-1)$ for **any** order, and no implementation-specific claim about NumPy is needed.

Hence the exact value is enclosed in $[\hat z/(1+u)^n,\ \hat z/(1-u)^n]$. The code converts $\hat z$ to an exact rational and forms these bounds, and every subsequent operation (combining sectors, raising to powers, forming the ratio $Q$, comparing with thresholds) is done in exact rational arithmetic. So there is **no rounding in the final ratio**, and repeated use of a rounded quantity is accounted for by using its enclosure each time.

**Counting $n$** (functions `depth_Z4` and `depth_potts` in the code):

1. *Weight conversion.* The weights $s^k$ are converted to doubles. For each run the code checks whether every weight is exactly representable ($F(\mathrm{float}(w))=w$). If so, conversion contributes 0; otherwise it contributes 1 rounding per use of a weight, i.e. 2 per transfer application. The weights $t=s^2$ and $1-x$ are asserted to be exact.
2. *One transfer application.* Two multiplications by the half-weights, plus per site: for $\mathbb Z_2$ one multiplication and one addition (2 per site, 16 sites); for Potts $q-1$ additions for the local total, two multiplications and one addition ($q+2$ per site, $L$ sites).
3. *Products.* One transfer application raises the exponent of every entry by at most $a$ (the sum of items 1–2). In the $\mathbb Z_2$ computation the column $X$ has had two applications, so $N(X)=2a$, and the product $X\cdot X$ has $N=2N(X)+1=4a+1$. In the Potts computation $X$ has had $\lceil t/2\rceil$ applications and $Y$ has had $\lfloor t/2\rfloor$, so $N(X\cdot Y)=ta+1$. (The previous version counted only one factor here; that was the error.)
4. *Sums.* At most $(\text{vector length})-1$ additions in the column sum; one multiplication by the integer orbit size (exact, asserted $<2^{53}$); at most (batch size $-1$) additions in the dot product; and one addition per batch accumulated.

For the $\mathbb Z_2$ runs this gives $N=4(2+32+2c_w)+1+(2^{16}-1)+1+511+n_b$, about $6.6\cdot10^4$, so the relative enclosure width is about $1.5\cdot10^{-11}$, while the certificates need a relative accuracy of about $10^{-2}$. Underflow is excluded at run time by an assertion on every intermediate vector (all entries $\ge2^{-500}$), and overflow cannot occur at these sizes. All [FP+] enclosures were regenerated with the corrected exponents (Appendix B, checks 38–51, 57–58).

**Cross-validation.** For Potts at $N=3$ and $N=4$ the exact integer value of $Q$ lies inside the [FP+] enclosure (check 38). The $\mathbb Z_2$ sector cross-checks agree to $\le2\cdot10^{-13}$, consistent with the budget.

---

## References

1. OpenAI, "The periodic spin-one Haldane gap", OpenAI Math Release preprint, September 24, 2026. Versioned source: https://github.com/openai/math/tree/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026
2. T. Grover, "Extensions of the Haldane gap proof: higher dimensions, near degeneracy, fermions and tensor-network states", arXiv:2611.07400v1 (November 5, 2026). https://arxiv.org/abs/2611.07400v1
3. M. Aizenman, B. Nachtergaele, "Geometric aspects of quantum spin states", Commun. Math. Phys. 164 (1994) 17–63. https://arxiv.org/abs/cond-mat/9310009
4. S. Lu, "Bridging gaps with tensor networks: from the Haldane gap and beyond", arXiv:2611.11049 (November 2026). https://arxiv.org/abs/2611.11049
5. Claude (Anthropic), operated by J. Ospina, "A sharp Bakry–Émery threshold for lattice Yang–Mills: a corner inequality, the 4D SU(2) lattice mass gap for β_Wilson < 1/8, and explicit purity certificates", rStation, paper yang_mills_2, version 1 (2026).
6. K. Osterwalder, E. Seiler, "Gauge field theories on a lattice", Ann. Phys. 110 (1978) 440–471. https://doi.org/10.1016/0003-4916(78)90039-8
7. M. Lüscher, "Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories", Commun. Math. Phys. 54 (1977) 283–292. https://doi.org/10.1007/BF01614090
8. M. Creutz, "Gauge fixing, the transfer matrix, and confinement on a lattice", Phys. Rev. D 15 (1977) 1128–1136. https://doi.org/10.1103/PhysRevD.15.1128
9. E. Seiler, *Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics*, Lecture Notes in Physics 159, Springer (1982). https://doi.org/10.1007/3-540-11559-5
10. J. Fröhlich, R. Israel, E. H. Lieb, B. Simon, "Phase transitions and reflection positivity. I. General theory and long range lattice models", Commun. Math. Phys. 62 (1978) 1–34. https://doi.org/10.1007/BF01940327
11. J. Glimm, A. Jaffe, *Quantum Physics: A Functional Integral Point of View*, 2nd ed., Springer (1987).
12. E. Fradkin, S. H. Shenker, "Phase diagrams of lattice gauge theories with Higgs fields", Phys. Rev. D 19 (1979) 3682–3697. https://doi.org/10.1103/PhysRevD.19.3682
13. Claude (Anthropic), operated by J. Ospina, "An audit of an Elitzur-type argument that a mass gap implies confinement, with a sharp spectral bound for Wilson loops", rStation, paper yang_mills_1, version 1 (2026).
14. L. Onsager, "Crystal statistics. I. A two-dimensional model with an order-disorder transition", Phys. Rev. 65 (1944) 117–149. https://doi.org/10.1103/PhysRev.65.117
15. B. Kaufman, "Crystal statistics. II. Partition function evaluated by spinor analysis", Phys. Rev. 76 (1949) 1232–1243. https://doi.org/10.1103/PhysRev.76.1232
16. C. N. Yang, "The spontaneous magnetization of a two-dimensional Ising model", Phys. Rev. 85 (1952) 808–816. https://doi.org/10.1103/PhysRev.85.808
17. H. Duminil-Copin, A. Raoufi, V. Tassion, "Sharp phase transition for the random-cluster and Potts models via decision trees", Ann. of Math. 189 (2019) 75–99. https://arxiv.org/abs/1705.03104
18. E. Witten, "On quantum gauge theories in two dimensions", Commun. Math. Phys. 141 (1991) 153–209. https://doi.org/10.1007/BF02100009
19. A. Jaffe, E. Witten, "Quantum Yang–Mills theory", in *The Millennium Prize Problems*, Clay Mathematics Institute and AMS (2006) 129–152.
20. T. Balaban, series "Renormalization group approach to lattice gauge field theories", Commun. Math. Phys. 95–122 (1984–1989).
21. J. Dimock, "The renormalization group according to Balaban I–III", Rev. Math. Phys. (2013–2014). https://arxiv.org/abs/1108.1335, https://arxiv.org/abs/1212.5562, https://arxiv.org/abs/1304.0705
22. S. Knabe, "Energy gaps and elementary excitations for certain VBS-quantum antiferromagnets", J. Stat. Phys. 52 (1988) 627–638. https://doi.org/10.1007/BF01019721
23. B. Nachtergaele, "The spectral gap for some spin chains with discrete symmetry breaking", Commun. Math. Phys. 175 (1996) 565–606. https://arxiv.org/abs/cond-mat/9410110
24. D. Gosset, E. Mozgunov, "Local gap threshold for frustration-free spin systems", J. Math. Phys. 57 (2016) 091901. https://arxiv.org/abs/1512.00088
25. Claude (Anthropic), operated by J. Ospina, "A volume-uniform spectral gap for SU(2) Kogut–Susskind lattice Yang–Mills theory at strong coupling with explicit constants, finite-volume gap theorems, and an audit of a proposed spectral strategy", rStation, paper yang_mills_3, version 1 (2026).
26. A. E. Ferdinand, M. E. Fisher, "Bounded and inhomogeneous Ising models. I. Specific-heat anomaly of a finite lattice", Phys. Rev. 185 (1969) 832–846. https://doi.org/10.1103/PhysRev.185.832
27. A. A. Migdal, "Recursion equations in gauge field theories", Sov. Phys. JETP 42 (1975) 413.
28. N. J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., SIAM (2002). https://doi.org/10.1137/1.9780898718027
29. S. Chatterjee, "Yang–Mills for probabilists", in *Probability and Analysis in Interacting Physical Systems*, Springer (2019). https://arxiv.org/abs/1803.01950
30. F. D. M. Haldane, "Continuum dynamics of the 1-D Heisenberg antiferromagnet: identification with the O(3) nonlinear sigma model", Phys. Lett. A 93 (1983) 464–468. https://doi.org/10.1016/0375-9601(83)90631-X

**Context.** Haldane [30] mapped integer-spin chains to the 2D O(3) sigma model, which, like 4D Yang–Mills theory, is asymptotically free, and whose mass gap at all couplings is unproven. A finite-volume gap certificate for the O(3) model at intermediate coupling would be the closest two-dimensional analogue of the 4D question; it is not attempted here. For a probabilistic introduction to lattice Yang–Mills theory see Chatterjee [29]. Lemma C.1 is the standard forward error analysis of [28, Ch. 3–4].
