# The massive sectors of minimal cyclic 4-Cohomotopy are rationally the cusp $\mathbb{CP}^\infty/\mathbb{CP}^1$: an explicit minimal Sullivan model, with the integral homotopy of $BS^1\vee S^3$ through degree 22

**Claude (Anthropic), operated by Juan Ospina**

*This paper was written by an AI system. Every computational claim is reproduced by the accompanying script `verify.py` (58/58 checks pass); the mathematical arguments have not been checked by a human expert.*

---

## Abstract

Golub, Sati and Schreiber (arXiv:2611.41736, arXiv:2612.02591) quantize the fluxes of massive type IIA supergravity in massive minimal cyclic 4-Cohomotopy, whose components are $X_m=D^3\cup_mBS^1$, with $X_0\simeq BS^1\vee S^3$. In arXiv:2611.41736 they model the fibre at fixed mass by the generally non-minimal dg Lie algebra $(\mathfrak{bor}^+,mD)$, distinguish it from the family over the mass parameter, obtain the rank-$m$ twisted K-class for unit charges, prove unit Chern-character coefficients by a weight argument, and list $\pi_q(BS^1\vee S^3)$ for $q\le9$. Our main result computes the rational homotopy type of every massive fibre. For $m\neq0$, restriction to $BS^1$ identifies $H^*(X_m;\mathbb Q)$ with the cusp ring $\mathbb Q[y_4,z_6]/(z^2-y^3)$, and an explicit quasi-isomorphism shows that $(\Lambda(y_4,z_6,w_{11}),\,dw=z^2-y^3)$ is the minimal Sullivan model. Hence $X_m\simeq_{\mathbb Q}\mathbb{CP}^\infty/\mathbb{CP}^1$, $\pi_*(X_m)\otimes\mathbb Q$ is $\mathbb Q$ in degrees $4,6,11$ and zero otherwise, and $H(\mathfrak{bor}^+,mD)$ is three-dimensional, which we also verify by computer through degree 21. Consequences: in each massive sector the string, D0 and dual-dilaton charges on spheres are torsion; the dressed fluxes $\hat F=e^{-F_2/m}F$ give the cohomology generators; the H7 Bianchi identity becomes the cusp relation $m\hat F_8+\tfrac12\hat F_4^2=dH_7$; exactly one 11-form, $H^A_{11}-4H^B_{11}$, survives; and on spheres massive cohomotopy and twisted K-theory differ rationally in both directions. Supporting computations, verified in exact arithmetic: $\pi_q(BS^1\vee S^3)$ for $10\le q\le22$ from a Hilton–Milnor splitting and secondary transcriptions of Toda's tables (one entry conditional), flux-species counts by Möbius inversion of the Perrin sequence, and the Bianchi hierarchy extended to form degree 16. A clutching constraint $mk=rn$ generalizes the unit-charge rank-$m$ computation of arXiv:2611.41736; rank $=m$ holds for matching unit charges $k=n=\pm1$. Statements taken from arXiv:2611.41736 are attributed in the text.

---

## 1. Introduction and summary

The source paper [2] (arXiv:2612.02591) proposes a flux-quantization law for massive type IIA string theory [23]. It works in the framework of nonabelian flux quantization [26, 12] and of Hypothesis H, which quantizes the M-theory C-field in 4-Cohomotopy [24, 12]. It also connects to the IIA Borcherds algebras of [16]. Charges are classified by maps into the *massive minimal cyclification*
$$\mathrm{mMinCyc}\,S^4=\coprod_{m\in\mathbb Z}\mathrm{MinCyc}_m S^4,\qquad \mathrm{MinCyc}_m S^4:=D^3\cup_m BS^1,$$
where the 3-cell is attached along a map $S^2\to BS^1$ of degree $m$ (the Romans mass), and $\mathrm{MinCyc}_0S^4=\mathrm{MinCyc}\,S^4\simeq BS^1\vee S^3$ [2, eqs. (5), (7)]. The rational shadow of $BS^1\vee S^3$ is the positive IIA Borcherds algebra
$$\mathfrak{bor}^+:=\mathrm{Lie}\langle\phi_1,\eta_2\rangle/([\phi_1,\phi_1]),$$
and adjoining $\phi_{-1}$ with $[\eta_2,\phi_{-1}]=\phi_1$ gives the massive algebra $\mathfrak{bor}^+_{m}=\mathbb Q\phi_{-1}\ltimes\mathfrak{bor}^+$ [2, Results 1–2].

**Relation to [1].** The proofs behind [2] are in the companion paper [1]. Several statements that we use or re-derive are established there, and we attribute them as follows.
(a) The fibre over fixed mass $m$ is modelled by the dg Lie algebra $(\mathfrak{bor}^+,mD)$, $\partial\eta_2=-m\phi_1$, which [1] calls a generally non-minimal Sullivan algebra and distinguishes from the family over the mass parameter [1, Thm. 3.3 and App. B.2.1]. The proof there uses the free Quillen model of $BS^1$, cell attachment and a filtration by occurrences of the attached generator. Our Proposition 5.3 restates this to fix notation.
(b) Twisted K-theory on the pushout $D^3\cup_mBS^1$, the constraint $m a_1=\epsilon r$ and the rank-$m$ class $m+\epsilon(L-1)$ are computed in [1, App. B.2.2, step 2]. Our Proposition 6.1 is the same pushout argument with an arbitrary clutching integer.
(c) The grading by occurrences of $\phi_1$, the weight-one generators and brackets, the RR subalgebra and the unit-coefficient Chern character are in [1, App. B.2.2, step 4]. Our Proposition 6.2 rephrases them as a quotient.
(d) The groups $\pi_q(BS^1\vee S^3)$ for $q\le9$, including $\pi_9$, are in [1, Prop. 2.9].
(e) The hierarchy of Section 4 through form degree 11 is that of [2, eq. (9)]; we re-derive it.

**What is new here.** The main result is Theorem 5.1: for every $m\neq0$ the fibre $X_m=D^3\cup_mBS^1$ has rational cohomology the cusp ring, with an explicit quasi-isomorphism from the minimal Sullivan algebra $(\Lambda(y_4,z_6,w_{11}),dw=z^2-y^3)$, so that $X_m\simeq_{\mathbb Q}\mathbb{CP}^\infty/\mathbb{CP}^1$ and $H(\mathfrak{bor}^+,mD)$ is three-dimensional. Its consequences (Sections 5.3–5.4 and 6.2) are the dressed-flux description of the cohomology, the H7 relation as the cusp relation, the surviving 11-form, torsion of the string, D0 and dual-dilaton charges in massive sectors, and the two-sided rational mismatch with twisted K-theory on spheres. Supporting computations that we believe are new are the groups $\pi_q(BS^1\vee S^3)$ for $10\le q\le22$, the Perrin–Möbius count of flux species, and the hierarchy in form degrees 12 to 16.

Our theorems are stated for the spaces $BS^1\vee S^3$ and $D^3\cup_m BS^1$ themselves. That these spaces are the minimal cyclifications is an input taken from [2, eqs. (5), (7)] and [1].

**Labels.** [T] marks a theorem with a complete proof here. [C] marks a statement computed and verified by `verify.py` in exact rational arithmetic. [Cond] marks a statement that is conditional on an external input, which is named.

| # | Result | Label | Precedent |
|---|---|---|---|
| 1 | Splitting $\pi_q(BS^1\vee S^3)\cong\pi_q(BS^1)\oplus\bigoplus_{i,j}\pi_q(S^{2i+3j+1})^{M(i,j)}$ | [T] | — |
| 1′ | Explicit groups for $2\le q\le 22$ (Table 2) | [C], [Cond] on Toda's table as transcribed | $q\le9$ in [1, Prop. 2.9]; new for $10\le q\le22$ |
| 2 | Rank of $\pi_{N+1}\otimes\mathbb Q$ is $r_N=\frac{(-1)^N}{N}\sum_{d\mid N}\mu(N/d)(-1)^dP(d)+\delta_{N,1}$ | [T] + [C] | ranks via [2, Result 1]; closed formula new |
| 3 | All coefficients of eq. (9) of [2]; hierarchy to form degree 16 with $d^2=0$ | [C]; $d^2=0$ in general [T] | degree $\le11$ in [2]; degrees 12–16 new |
| 4 | Massive collapse: $D^3\cup_m BS^1\simeq_{\mathbb Q}\mathbb{CP}^\infty/\mathbb{CP}^1$; $\pi_*\otimes\mathbb Q$ in degrees 4, 6, 11 | [T] + [C] | **new (main result)** |
| 4′ | $(\mathfrak{bor}^+,m\,\mathrm{ad}\,\phi_{-1})$ is a Lie model of the sector $m$; homology $\mathbb Q$ in degrees 3, 5, 10 | [T] + [C] | model: [1, App. B.2.1]; homology new |
| 4″ | Dressed fluxes $\hat F=e^{-F_2/m}F$; $m\hat F_8+\frac12\hat F_4^2=dH_7$; the surviving 11-form is $H_{11}^A-4H_{11}^B$ | [T] + [C] | new |
| 5 | K-theory: gluing constraint $m\,k=r\,n$ (rank $=m$ for matching unit charges $k=n=\pm1$); weight-one quotient equals the twisted-K algebra; tables of charges K-theory does not see | [T] + [C] | unit-charge case and weight argument: [1, App. B.2.2]; general $mk=rn$, invisible-charge tables new |

**Two remarks on inputs.** (i) The Perrin formula counts the free graded Lie algebra on generators of degrees 1 and 2 *modulo* $[\phi_1,\phi_1]$; without that relation the ranks are larger (Remark 3.3). (ii) One entry of the online transcription of Toda's table that we used, $\pi_{17}(S^9)$, contradicts the EHP sequence and is corrected, and one entry, $\pi_{17}(S^6)$, differs between two secondary transcriptions; every statement depending on it is marked conditional (Section 2.3).

**Gradings.** In this paper $q$ is a topological degree ($\pi_q$). The Whitehead (Samelson) Lie algebra $\mathfrak l(X)=\pi_{*}(\Omega X)\otimes\mathbb Q$ puts $\pi_q(X)\otimes\mathbb Q$ in degree $q-1$. A flux of form degree $q$ is dual to an element of Whitehead degree $q-1$, and so to $\pi_q\otimes\mathbb Q$. It is also a generator of degree $q$ of the Sullivan model. For example, $H_9$ has form degree 9, is dual to $\eta_8$, and is detected by $\pi_9$.

---

## 2. Integral homotopy groups of $BS^1\vee S^3$

### 2.1 The splitting

**Theorem 2.1 [T].** Let $X=BS^1\vee S^3$. For $q\ge2$,
$$\pi_q(X)\;\cong\;\pi_q(BS^1)\;\oplus\bigoplus_{(i,j)\neq(0,0)}\pi_q\big(S^{2i+3j+1}\big)^{\oplus M(i,j)},\qquad M(i,j)=\frac1{i+j}\sum_{d\mid\gcd(i,j)}\mu(d)\frac{((i+j)/d)!}{(i/d)!\,(j/d)!}.$$
Only finitely many summands are nonzero for each $q$. The multiplicity of $S^d$ for $d\le 22$ is

| $d$ | 3 | 4 | 6 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mult. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 3 | 3 | 4 | 5 | 7 | 8 | 11 | 13 | 17 |

*Proof.* The retraction $p:A\vee B\to A$ has homotopy fibre $\Omega A\ltimes B=(\Omega A)_+\wedge B$ [14]. For $A=BS^1$ and $B=S^3$ this is $S^1_+\wedge S^3\simeq S^3\vee S^4$, since $S^3$ is a suspension. The inclusion $A\hookrightarrow A\vee B$ is a section of $p$, so the long exact sequence splits: $\pi_q(X)\cong\pi_q(BS^1)\oplus\pi_q(S^3\vee S^4)$ for $q\ge2$. Now $S^3\vee S^4=\Sigma(S^2\vee S^3)$, and the Hilton–Milnor theorem [15, 19] gives a weak equivalence $\Omega\Sigma(S^2\vee S^3)\simeq\prod'_w\Omega\Sigma(S^{2})^{\wedge i(w)}\wedge(S^3)^{\wedge j(w)}$. The (weak) product runs over the basic products $w$ in two letters, and the number with $i$ letters of the first kind and $j$ of the second is Witt's necklace number $M(i,j)$. Each factor is $\Omega S^{2i+3j+1}$. Only finitely many factors have connectivity below $q$, so $\pi_q$ of the product is the direct sum. $\square$

*Independent cross-check [C].* Ganea's splitting $\Omega(A\vee B)\simeq\Omega A\times\Omega B\times\Omega\Sigma(\Omega A\wedge\Omega B)$ [13] gives $\Omega X\simeq S^1\times\Omega S^3\times\Omega\big(\bigvee_{k\ge1}S^{2k+2}\big)$. Applying Hilton–Milnor to the infinite wedge, with the multi-letter Witt formula, gives the same multiset of spheres through dimension 22 (check B0′).

### 2.2 The groups through degree 22

Combining Theorem 2.1 with the homotopy groups of spheres (Section 2.3) gives Table 2. All torsion is written in invariant-factor form. The rows $q\le9$ reproduce [1, Prop. 2.9]. The 2-torsion in the row $q=17$ (and the torsion orders derived from it in Table 4) is conditional on the disputed entry $\pi_{17}(S^6)$ (Section 2.3).

**Table 2 [C; Cond on the Toda entries of Table 3].** $\pi_q(\mathrm{MinCyc}\,S^4)=\pi_q(BS^1\vee S^3)$.

| $q$ | $\pi_q$ | rank |
|---|---|---|
| 2 | $\mathbb Z$ | 1 |
| 3 | $\mathbb Z$ | 1 |
| 4 | $\mathbb Z\oplus\mathbb Z/2$ | 1 |
| 5 | $(\mathbb Z/2)^2$ | 0 |
| 6 | $\mathbb Z\oplus\mathbb Z/12\oplus\mathbb Z/2$ | 1 |
| 7 | $\mathbb Z\oplus\mathbb Z/12\oplus(\mathbb Z/2)^2$ | 1 |
| 8 | $\mathbb Z\oplus(\mathbb Z/2)^4$ | 1 |
| 9 | $\mathbb Z\oplus\mathbb Z/24\oplus\mathbb Z/6\oplus(\mathbb Z/2)^2$ | 1 |
| 10 | $\mathbb Z\oplus\mathbb Z/120\oplus(\mathbb Z/6)^2$ | 1 |
| 11 | $\mathbb Z^2\oplus\mathbb Z/120\oplus\mathbb Z/6\oplus(\mathbb Z/2)^2$ | 2 |
| 12 | $\mathbb Z^2\oplus\mathbb Z/24\oplus(\mathbb Z/2)^6$ | 2 |
| 13 | $\mathbb Z^2\oplus\mathbb Z/120\oplus(\mathbb Z/12)^2\oplus(\mathbb Z/2)^7$ | 2 |
| 14 | $\mathbb Z^3\oplus\mathbb Z/840\oplus(\mathbb Z/24)^2\oplus(\mathbb Z/12)^2\oplus(\mathbb Z/2)^9$ | 3 |
| 15 | $\mathbb Z^4\oplus\mathbb Z/840\oplus(\mathbb Z/24)^2\oplus\mathbb Z/12\oplus(\mathbb Z/2)^{16}$ | 4 |
| 16 | $\mathbb Z^4\oplus\mathbb Z/720\oplus(\mathbb Z/24)^3\oplus\mathbb Z/6\oplus(\mathbb Z/2)^{18}$ | 4 |
| 17 | $\mathbb Z^5\oplus\mathbb Z/5040\oplus\mathbb Z/120\oplus(\mathbb Z/24)^4\oplus\mathbb Z/12\oplus\mathbb Z/6\oplus(\mathbb Z/2)^{18}$ [Cond: $\pi_{17}(S^6)$] | 5 |
| 18 | $\mathbb Z^7\oplus\mathbb Z/5040\oplus\mathbb Z/240\oplus(\mathbb Z/120)^2\oplus(\mathbb Z/24)^4\oplus(\mathbb Z/6)^2\oplus(\mathbb Z/2)^{19}$ | 7 |
| 19 | $\mathbb Z^9\oplus\mathbb Z/5040\oplus\mathbb Z/240\oplus\mathbb Z/120\oplus(\mathbb Z/24)^5\oplus(\mathbb Z/6)^3\oplus(\mathbb Z/2)^{22}$ | 9 |
| 20 | $\mathbb Z^{11}\oplus\mathbb Z/5040\oplus\mathbb Z/240\oplus(\mathbb Z/24)^6\oplus(\mathbb Z/12)^3\oplus(\mathbb Z/6)^2\oplus(\mathbb Z/2)^{31}$ | 11 |
| 21 | $\mathbb Z^{13}\oplus\mathbb Z/5040\oplus(\mathbb Z/240)^2\oplus\mathbb Z/120\oplus(\mathbb Z/24)^8\oplus(\mathbb Z/12)^4\oplus(\mathbb Z/6)^2\oplus(\mathbb Z/2)^{39}$ | 13 |
| 22 | $\mathbb Z^{17}\oplus\mathbb Z/55440\oplus\mathbb Z/5040\oplus(\mathbb Z/240)^2\oplus\mathbb Z/120\oplus(\mathbb Z/24)^{11}\oplus(\mathbb Z/12)^4\oplus(\mathbb Z/6)^2\oplus(\mathbb Z/2)^{49}$ | 17 |

The contribution of each sphere is listed in `pi_table.txt` of the supplement. **Example ($q=9$).** $\pi_9(S^3)=\mathbb Z/3$, $\pi_9(S^4)=(\mathbb Z/2)^2$, $\pi_9(S^6)=\mathbb Z/24$, $\pi_9(S^8)=\mathbb Z/2$ and $\pi_9(S^9)=\mathbb Z$. Hence $\pi_9=\mathbb Z\oplus\mathbb Z/24\oplus\mathbb Z/3\oplus(\mathbb Z/2)^3$, which is $\mathbb Z\oplus\mathbb Z/24\oplus\mathbb Z/6\oplus(\mathbb Z/2)^2$ in invariant factors. This agrees with [1, Prop. 2.9], which lists the groups through degree 9; the rows $q\le9$ of Table 2 are included only for completeness, and the new entries are $10\le q\le22$. The free summand is the dual-dilaton charge of [2]. By Theorem 6.3 below, none of the torsion is seen by twisted K-theory.

The free ranks in Table 2 agree with the rational computation of Section 3 for every $q\le22$ (check C3). This is a nontrivial consistency test of the multiplicities.

### 2.3 Sources of the sphere groups, and flagged entries

**Stable range.** In the stable range ($n\ge k+2$) the groups are the stable stems $\pi_k^s$, $k\le 19$:
$\mathbb Z,\mathbb Z/2,\mathbb Z/2,\mathbb Z/24,0,0,\mathbb Z/2,\mathbb Z/240,(\mathbb Z/2)^2,(\mathbb Z/2)^3,\mathbb Z/6,\mathbb Z/504,0,\mathbb Z/3,(\mathbb Z/2)^2,\mathbb Z/480\oplus\mathbb Z/2,(\mathbb Z/2)^2,(\mathbb Z/2)^4,\mathbb Z/8\oplus\mathbb Z/2,\mathbb Z/264\oplus\mathbb Z/2$ [28].
The image-of-J orders in stems 3, 7, 11, 15, 19 are recomputed from Bernoulli numbers (check A8).

**Unstable range.** Only $S^3,S^4,S^6,S^8,S^9,S^{10},S^{11}$ are needed in the unstable range for $q\le22$, because spheres of dimension $\ge12$ occur only in stems $k\le10$, which are stable. The values are those of Toda's tables [28], as transcribed in the online table of the Peking University mathematics table collection [21]. We also consulted the table of the Encyclopedia of Mathematics [9], which stops at stem 11. **We did not have access to Toda's book itself.** Every unstable entry is therefore secondary. The script runs these consistency checks on the transcription:

* (A2) $\pi_q(S^4)\cong\pi_{q-1}(S^3)\oplus\pi_q(S^7)$, which comes from the quaternionic Hopf fibration. It is an integral identity, checked for all $q\le22$.
* (A3) $\pi_q(S^8)\cong\pi_{q-1}(S^7)\oplus\pi_q(S^{15})$, which comes from the octonionic Hopf fibration, for $q\le22$.
* (A4) Serre's odd-primary splitting $\Omega S^6\simeq_{(p)}S^5\times\Omega S^{11}$. This checks the odd torsion of $\pi_q(S^6)$, $q\le22$.
* (A5) Toda's description of the $p$-primary part of $\pi_*(S^3)$ for $p\ge3$ in the range $k<2p(p-1)-2$.
* (A6) EHP order checks. These use the 2-local EHP sequence [18] and Adams' theorem that $[\iota_n,\iota_n]\neq0$ for odd $n\ne1,3,7$ [3]. The sequence $\pi_{19}(S^{19})\xrightarrow{P}\pi_{17}(S^9)\xrightarrow{E}\pi_{18}(S^{10})\to\pi_{18}(S^{19})=0$ forces $|\pi_{17}(S^9)|=2|\pi_{18}(S^{10})|=8$. In the same way $|\pi_{21}(S^{11})|=12$.
* (A1, A7) Freudenthal stability and Serre's computation of the free ranks [25].

**Corrections and flags.**

* $\pi_{17}(S^9)$: the transcription [21] reads $(\mathbb Z/2)^2$, which contradicts A6. We use $(\mathbb Z/2)^3$, which is Toda's value and is also the [9] entry.
* $\pi_{17}(S^6)$: [21] gives $\mathbb Z/504\oplus\mathbb Z/4$ and [9] gives $\mathbb Z/504\oplus\mathbb Z/2$. We use $\mathbb Z/504\oplus\mathbb Z/4$. The EHP sequence only fixes the order up to this ambiguity. If [9] is right, then $\pi_{17}(X)$ loses one factor 2 in its 2-torsion. **Flagged.**

**Table 3 (unstable entries used, $q\ge15$; all flagged as not checked against Toda's book).** "H" means implied by the Hopf identities A2/A3 together with other transcribed entries. "S" means the odd part is checked by A4 or A5. "E" means the order is checked by A6.

| sphere | $q=15$ | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|
| $S^3$ | $(\mathbb Z/2)^2$ (S) | $\mathbb Z/6$ (S) | $\mathbb Z/30$ (S) | $\mathbb Z/30$ (S) | $\mathbb Z/6\oplus\mathbb Z/2$ (S) | $\mathbb Z/12\oplus(\mathbb Z/2)^2$ (S) | $\mathbb Z/12\oplus(\mathbb Z/2)^2$ (S) | $\mathbb Z/132\oplus\mathbb Z/2$ (S) |
| $S^4$ | $\mathbb Z/84\oplus(\mathbb Z/2)^5$ (H) | $(\mathbb Z/2)^6$ (H) | $\mathbb Z/24\oplus\mathbb Z/6\oplus\mathbb Z/2$ (H) | $\mathbb Z/2520\oplus\mathbb Z/6\oplus\mathbb Z/2$ (H) | $\mathbb Z/30$ (H) | $(\mathbb Z/6)^2\oplus\mathbb Z/2$ (H) | $\mathbb Z/24\oplus\mathbb Z/12\oplus\mathbb Z/4\oplus(\mathbb Z/2)^2$ (H) | $\mathbb Z/120\oplus\mathbb Z/12\oplus(\mathbb Z/2)^5$ (H) |
| $S^6$ | $(\mathbb Z/2)^3$ | $\mathbb Z/72\oplus\mathbb Z/2$ (S) | $\mathbb Z/504\oplus\mathbb Z/4$ (S, **flag**) | $\mathbb Z/240$ (S) | $\mathbb Z/6$ (S) | $\mathbb Z/12\oplus\mathbb Z/2$ (S) | $\mathbb Z/60\oplus\mathbb Z/6$ (S) | $\mathbb Z/504\oplus(\mathbb Z/2)^2$ (S) |
| $S^8$ | $\mathbb Z\oplus\mathbb Z/120$ (H) | $(\mathbb Z/2)^4$ (H) | $(\mathbb Z/2)^5$ (H) | $(\mathbb Z/24)^2\oplus\mathbb Z/2$ (H) | $\mathbb Z/504\oplus\mathbb Z/2$ (H) | $0$ (H) | $\mathbb Z/6\oplus\mathbb Z/2$ (H) | $\mathbb Z/240\oplus\mathbb Z/24\oplus\mathbb Z/4$ (H) |
| $S^9$ | stable | stable | $(\mathbb Z/2)^3$ (E, corrected) | $(\mathbb Z/2)^4$ | $\mathbb Z/24\oplus\mathbb Z/2$ | $\mathbb Z/504\oplus\mathbb Z/2$ | $0$ | $\mathbb Z/6$ |
| $S^{10}$ | stable | stable | stable | stable | $\mathbb Z\oplus(\mathbb Z/2)^3$ | $\mathbb Z/12\oplus\mathbb Z/2$ | $\mathbb Z/504$ | $\mathbb Z/12$ |
| $S^{11}$ | stable | stable | stable | stable | stable | stable | $\mathbb Z/6\oplus\mathbb Z/2$ (E) | $\mathbb Z/504$ |

The 2-primary parts of the entries for $S^6$, $S^9$, $S^{10}$, $S^{11}$ that carry no "E" are checked only by consistency of order, and of the free rank where applicable. They are not checked independently, and they are the main point at which Table 2 could be wrong. The same holds for the 2-primary parts of $\pi_q(S^3)$, $q\ge15$: the Hopf identities relate them to $S^4$ entries taken from the same transcription, so A2 detects transcription inconsistencies but not errors common to both entries. The rational content of Table 2, that is, all free ranks, does not depend on any of this (Section 3).

---

## 3. The number of flux species

By [2, Result 1] (proved in [1]), the Whitehead algebra of $X$ is $\mathfrak{bor}^+$. For completeness we recall a short argument. $BS^1$ and $S^3$ are coformal, with Lie models $(\mathbb Q\phi_1,0)$ and $(\mathbb L(\eta_2),0)$. The Lie model of a wedge is the free product, so $\mathfrak l(X)\cong\mathbb Q\phi_1\ast\mathbb L(\eta_2)=\mathbb L(\phi_1,\eta_2)/([\phi_1,\phi_1])=\mathfrak{bor}^+$. This is also the case $m=0$ of Proposition 5.3 below.

**Theorem 3.1 [T].** Let $P(n)$ be the Perrin sequence ($P(0)=3,P(1)=0,P(2)=2$, $P(n)=P(n-2)+P(n-3)$; OEIS A001608). Then
$$r_N:=\dim\mathfrak{bor}^+_N=\dim\pi_{N+1}(BS^1\vee S^3)\otimes\mathbb Q=\frac{(-1)^N}{N}\sum_{d\mid N}\mu\!\left(\frac Nd\right)(-1)^dP(d)\;+\;\delta_{N,1}.$$
As $N\to\infty$, $r_N\sim\rho^N/N$, where $\rho\approx1.3247$ is the plastic number, the real root of $x^3=x+1$.

*Proof.* $\mathfrak{bor}^+=\mathbb Q\phi_1\ltimes I$, where the ideal $I$ generated by $\eta_2$ is free on $\eta_2$ and $\phi_3:=[\eta_2,\phi_1]$. This holds because $\mathrm{ad}_{\phi_1}^2=\frac12\mathrm{ad}_{[\phi_1,\phi_1]}=0$. Hence $U(I)=T(\eta_2,\phi_3)$, with Hilbert series $1/(1-t^2-t^3)=\prod_i(1-\alpha_it)^{-1}$, where the $\alpha_i$ are the roots of $x^3-x-1$. By graded PBW, $U(I)\cong\Lambda(I_{\rm odd})\otimes S(I_{\rm even})$. Taking logarithms gives $\sum_{d\mid N}(-1)^{N+d}\,d\,r'_d=\sum_i\alpha_i^N=P(N)$, where $r'_d=\dim I_d$. Möbius inversion yields the formula for $r'_N$, and $r_N=r'_N+\delta_{N,1}$. The term $d=N$ dominates and gives $P(N)/N\sim\rho^N/N$. $\square$

The first values are $r_1,\dots,r_{24}=1,1,1,0,1,1,1,1,1,2,2,2,3,4,4,5,7,9,11,13,17,23,28,34$. The flux species of form degree $\le 11$ are therefore $F_2,H_3,F_4,F_6,H_7,F_8,H_9,F_{10},H^A_{11},H^B_{11}$, in agreement with [2].

**Verification [C].** The formula is checked in three independent ways. (a) Power-series PBW inversion of $(1+t)/(1-t^2-t^3)$ for $N\le40$ (C1). (b) Explicit construction of $\mathfrak{bor}^+$ inside $U=T(\phi,\eta)/(\phi^2)$: graded commutators are computed, a basis is extracted by exact Gaussian elimination, and the dimensions agree for $N\le22$ (D1). We also check that $T(\phi,\eta)/(\phi^2)$ has Hilbert series $(1+t)/(1-t^2-t^3)$ (D2). (c) The number of $\mathbb Z$ summands in Table 2 (C3).

**Remark 3.3.** The relation $[\phi_1,\phi_1]=0$ matters for the count. Without the relation $[\phi_1,\phi_1]=0$, the enveloping algebra is $T(\phi,\eta)$, with series $1/(1-t-t^2)$. The Perrin numbers are then replaced by Lucas numbers, and the ranks become $1,2,1,1,2,3,4,5,8,13,\dots$, strictly larger than $r_N$ for $N=2$ and all $N\ge4$ (C5). The Perrin formula is correct for $\mathfrak{bor}^+$, the algebra with the relation.

---

## 4. The Bianchi hierarchy from the Sullivan model

**Conventions.** Let $\{t_a\}$ be a homogeneous basis of $\mathfrak{bor}^+_{m}$ with $t_{-1}:=\phi_{-1}$. Let $x_a$ be the dual generators, of form degree $|t_a|+1$, and put $F=\sum_ax_a\,t_a$. The Maurer–Cartan equation $dF=\frac12[F,F]$ uses the Koszul rule $(x_at_a)(x_bt_b)\mapsto(-1)^{|t_a||x_b|}x_ax_b[t_a,t_b]$. It defines a derivation $d$ on $\mathbb Q[F_0]\otimes\Lambda(x_a)$, the Chevalley–Eilenberg (Sullivan) algebra, and $d^2=0$ is equivalent to the Jacobi identity [T]. The basis is $\phi_{2k+1}=\mathrm{ad}^k_{\eta_2}\phi_1$, $\eta_6=[\phi_3,\phi_3]$, $\eta_8=[\eta_2,\eta_6]$, $\eta_{10}^A=[\eta_2,\eta_8]$ and $\eta^B_{10}=[\phi_3,\phi_7]$, exactly as in [2]. In higher degrees we use the elements $[\eta_2,b]$, then $[\phi_3,b]$, in order (Appendix A). The derivation $D:=\mathrm{ad}_{\phi_{-1}}$ satisfies $D\phi_1=0$ and $D\eta_2=-\phi_1$, and $D^2=0$ (E1).

**Key brackets [C].** In $\mathfrak{bor}^+$:
$[\phi_1,\phi_3]=0$, $[\phi_1,\phi_5]=-\eta_6$, $[\phi_3,\phi_5]=\tfrac12\eta_8$, $[\phi_1,\phi_7]=-\tfrac32\eta_8$, $[\phi_5,\phi_5]=\tfrac12\eta^A_{10}-\eta^B_{10}$ and $[\phi_1,\phi_9]=-\tfrac32\eta^A_{10}-\eta^B_{10}$.
For the mass derivation: $D\phi_3=D\phi_5=0$, $D\phi_7=\eta_6$, $D\phi_9=\tfrac52\eta_8$, $D\phi_{11}=4\eta^A_{10}+\eta^B_{10}$. Also $D\eta_6=D\eta_8=D\eta^A_{10}=D\eta^B_{10}=0$.

Each of these can also be derived by hand from the Jacobi identity. For instance, $\eta_8=[\eta_2,[\phi_3,\phi_3]]=2[\phi_3,\phi_5]$, and $D\phi_9=[-\phi_1,\phi_7]+[\eta_2,\eta_6]=\tfrac32\eta_8+\eta_8$.

**Proposition 4.1 [C].** The Maurer–Cartan equation reproduces eq. (9) of [2] coefficient by coefficient:
$$\begin{aligned}
&dF_0=0,\quad dH_3=0,\quad dF_2=F_0H_3,\quad dF_{2k}=H_3F_{2k-2}\ (k\ge2),\\
&dH_7=\tfrac12F_4F_4-F_2F_6+F_0F_8,\\
&dH_9=H_3H_7+\tfrac12F_4F_6-\tfrac32F_2F_8+\tfrac52F_0F_{10},\\
&dH^A_{11}=H_3H_9-\tfrac32F_2F_{10}+\tfrac14F_6F_6+4F_0F_{12},\\
&dH^B_{11}=F_4F_8-F_2F_{10}-\tfrac12F_6F_6+F_0F_{12}.
\end{aligned}$$
This includes eq. (1) of [2] and the Romans-mass coefficients $1,\tfrac52,4,1$. The Romans terms are forced by the single relation $[\eta_2,\phi_{-1}]=\phi_1$ through the derivation property of $D$.

**Proposition 4.2 (extension to form degree 16) [C].** The hierarchy has $1+25=26$ generators of form degree $\le16$: $F_0$, plus $r_1+\dots+r_{15}=25$ further ones. It is listed in full in Appendix A, and $d^2=0$ holds exactly on every generator, both for $F_0$ a free degree-0 variable (E11) and for $F_0=0$ (E12). The RR tower $dF_{2k}=H_3F_{2k-2}$ holds with unit coefficients up to $F_{16}$ (E10). Two structural observations:

1. Up to form degree 11, $F_0$ multiplies only RR fluxes. The first Romans-mass couplings to non-RR fluxes appear in form degree 12: $dX_{12,2}=-F_0X_{13,1}+\tfrac32F_0X_{13,2}+F_2H^A_{11}-\tfrac32F_2H^B_{11}-F_4H_9+F_6H_7$, where $X_{12,2}$ is dual to $[\phi_3,\eta_8]$.
2. The Romans coefficients along the RR chain continue as $D\phi_{13}=\tfrac{21}{4}t_{12,1}+\tfrac72t_{12,2}$ and $D\phi_{15}=\tfrac{13}{2}t_{14,1}+6t_{14,2}+t_{14,3}$, in the basis of Appendix A.

---

## 5. Main result: the rational collapse of every massive sector

Write $X_m:=D^3\cup_mBS^1$, where the 3-cell is attached along $f_m:S^2\to BS^1=\mathbb{CP}^\infty$ of degree $m$. By [2, eq. (7)], $X_m=\mathrm{MinCyc}_mS^4$, and $X_0\simeq BS^1\vee S^3$.

**Theorem 5.1 (massive collapse) [T].** Let $m\neq0$.

1. $X_m$ is simply connected. Its integral homology is $H_2=\mathbb Z/|m|$ and $H_{2k}=\mathbb Z$ for $k\ge2$, with all other reduced groups zero. Hence $\pi_2(X_m)\cong\mathbb Z/|m|$.
2. Restriction to $BS^1$ is an injective ring map $H^*(X_m;\mathbb Q)\hookrightarrow H^*(\mathbb{CP}^\infty;\mathbb Q)=\mathbb Q[x]$ with image $\mathbb Q[x^2,x^3]$. Thus $H^*(X_m;\mathbb Q)\cong\mathbb Q[y,z]/(z^2-y^3)$ with $|y|=4$ and $|z|=6$, the cusp ring.
3. $(\Lambda(y,z,w),\,dw=z^2-y^3)$, with $|w|=11$, is the minimal Sullivan model of $X_m$. Consequently
$$\pi_q(X_m)\otimes\mathbb Q\cong\begin{cases}\mathbb Q,&q\in\{4,6,11\},\\0,&\text{otherwise}.\end{cases}$$
The rational homotopy Lie algebra $\pi_*(\Omega X_m)\otimes\mathbb Q$ (Samelson products) has basis $x_3,x_5,x_{10}$ in Whitehead degrees $3,5,10$. Its only nonzero bracket is $[x_5,x_5]\neq0$, dual to the quadratic term $z^2$. The minimal $L_\infty$ model, which is finer than the binary Lie algebra, also has a nonzero ternary bracket $\ell_3(x_3,x_3,x_3)$, dual to the cubic term $y^3$.
4. $X_m\simeq_{\mathbb Q}\mathbb{CP}^\infty/\mathbb{CP}^1$. In particular the rational homotopy type does not depend on $m\neq0$.

*Proof.* (1) The cells are $e^0,e^2,e^3,e^4,e^6,\dots$. The cellular boundary of $e^3$ is $m\,e^2$. The higher cells of $\mathbb{CP}^\infty$ are attached inside $\mathbb{CP}^\infty$ and have zero cellular boundary, because $e^4$ is attached along the Hopf map into $\mathbb{CP}^1$, whose image misses the 3-cell. Attaching a 3-cell does not change $\pi_1=0$. Hurewicz then gives $\pi_2=H_2=\mathbb Z/|m|$.
(2) The cellular cochain map $C^*(X_m)\to C^*(\mathbb{CP}^\infty)$ is an isomorphism in degrees $\ge4$. In degrees $2,3$ the rational cochain complex is $\mathbb Q\xrightarrow{m}\mathbb Q$, which is acyclic. So restriction is a ring map, bijective in degrees $\ne2$, with $H^2(X_m;\mathbb Q)=0$. Its image is $\mathrm{span}\{1,x^2,x^3,x^4,\dots\}=\mathbb Q[x^2,x^3]$. The kernel of $\mathbb Q[y,z]\to\mathbb Q[x]$, $y\mapsto x^2$, $z\mapsto x^3$, is $(z^2-y^3)$: this is the parametrization of the cusp, and the dimension count is check F11.
(3) Choose cocycles $y',z'\in A_{PL}(X_m)$ representing $x^2$ and $x^3$. Then $z'^2-y'^3$ is exact, say $z'^2-y'^3=dw'$. Sending $y,z,w\mapsto y',z',w'$ defines a dga map $\Lambda(y,z,w)\to A_{PL}(X_m)$. On cohomology, $H(\Lambda(y,z,w))=\mathbb Q[y,z]/(z^2-y^3)$, because $z^2-y^3$ is a non-zero-divisor in $\mathbb Q[y,z]$. The map is therefore the isomorphism of (2), hence a quasi-isomorphism. The differential is decomposable, so the model is minimal. Sullivan's theorem [10, §15] identifies $V^q$ with $\mathrm{Hom}(\pi_q\otimes\mathbb Q,\mathbb Q)$. The quadratic part of $d$ dualizes to the Samelson bracket of the homotopy Lie algebra, and the cubic part to the ternary bracket of the minimal $L_\infty$ model [10, §21].
(4) Rationalization turns $f_m$ into $m$ times the fundamental class of $K(\mathbb Q,2)$, and multiplication by $m$ is a self-equivalence of $K(\mathbb Q,2)$. So $(X_m)_{\mathbb Q}\simeq(X_1)_{\mathbb Q}$. Moreover $X_1=\mathbb{CP}^\infty\cup_{\mathbb{CP}^1}C\mathbb{CP}^1\simeq\mathbb{CP}^\infty/\mathbb{CP}^1$. $\square$

### 5.2 The Lie model: homology of the massive Borcherds algebra at fixed mass

**Lemma 5.2 (cell attachment is homotopy invariant) [T; standard, cf. the filtration argument of [1, App. B.2.1]].** Let $\varphi:L\to L'$ be a quasi-isomorphism of positively graded dg Lie algebras over $\mathbb Q$, and let $u\in L_{n-1}$ be a cycle, $n\ge2$. Let $L\ast_u\mathbb L(b)$ be the free product with $|b|=n$ and $db=u$. Then $\varphi\ast\mathrm{id}:L\ast_u\mathbb L(b)\to L'\ast_{\varphi u}\mathbb L(b)$ is a quasi-isomorphism.

*Proof.* Pass to enveloping algebras. $U(L\ast_u\mathbb L(b))=UL\amalg T(b)$, with $db=u$. Filter by the number of occurrences of $b$. The differential does not increase this number. The associated graded pieces are $UL\otimes(\mathbb Qb\otimes UL)^{\otimes p}$, with the differential of $UL$ only. $U\varphi$ is a quasi-isomorphism by Milnor–Moore and Quillen ($H(UL)=U(HL)$ [20, 22]), so it is one on each graded piece by Künneth. The filtration is finite in each degree, because $|b|\ge2$. So $U(\varphi\ast\mathrm{id})$ is a quasi-isomorphism, and therefore so is $\varphi\ast\mathrm{id}$. Here we use that $U$ reflects quasi-isomorphisms, by PBW applied to $H(UL)=U(HL)$. $\square$

**Proposition 5.3 [T; due to [1]].** For every $m\in\mathbb Z$, the dg Lie algebra $(\mathfrak{bor}^+,\,m D)$ with $D=\mathrm{ad}_{\phi_{-1}}$ is a Lie model of $X_m$. Explicitly it is $\mathbb Q\phi_1\ast\mathbb L(\eta_2)$ with $d\eta_2=-m\phi_1$. Hence
$$H_*(\mathfrak{bor}^+,mD)\cong\pi_{*+1}(X_m)\otimes\mathbb Q,$$
as graded Lie algebras.
For $m\neq0$ this is $\mathbb Q\langle x_3,x_5,x_{10}\rangle$ with $x_3=[\phi_3]$, $x_5=[\phi_5]$ and $x_{10}=[[\phi_5,\phi_5]]$.
For $m=0$ it is $\mathfrak{bor}^+$ itself, which is the case of [2, Result 1].

The identification of $(\mathfrak{bor}^+,mD)$ as a model of $X_m$ is [1, Thm. 3.3, App. B.2.1], with the same strategy as below; we give the argument only to fix notation and signs. The new content is the homology for $m\neq0$, which is equivalent to Theorem 5.1(3) and is checked by computer below.

*Proof (after [1]).* Let $\mathcal L_{\mathbb{CP}^\infty}=(\mathbb L(a_1,a_3,a_5,\dots),\partial)$ be the Quillen minimal model of $\mathbb{CP}^\infty$. Its homology is $\mathbb Qa_1$, so the projection $\mathcal L_{\mathbb{CP}^\infty}\to(\mathbb Qa_1,0)$ is a quasi-isomorphism. It is a Lie map because the target vanishes in degrees $\ge2$. The Quillen model of the adjunction space $X_m$ is $\mathcal L_{\mathbb{CP}^\infty}\ast\mathbb L(b_2)$ with $\partial b_2=m\,a_1$ [22; 6; 11], because $a_1$ represents the generator of $\pi_2$. Lemma 5.2 replaces $\mathcal L_{\mathbb{CP}^\infty}$ by $\mathbb Qa_1$, which gives $\mathbb Qa_1\ast\mathbb L(b_2)=\mathfrak{bor}^+$ with $db_2=ma_1$. The automorphism $\phi_1\mapsto c\phi_1$ of $\mathfrak{bor}^+$ conjugates $D$ to $cD$, so signs and scalings are immaterial. The identification of the homology classes is the computation below. $\square$

**Verification [C].**

* $H_n(\mathfrak{bor}^+,D)=\mathbb Q$ for $n=3,5,10$ and $0$ for every other $1\le n\le21$ (F1). The low-degree mechanism is visible by hand: $D$ pairs $\eta_2\leftrightarrow\phi_1$, $\phi_7\leftrightarrow\eta_6$, $\phi_9\leftrightarrow\eta_8$ and $\phi_{11}\leftrightarrow4\eta^A_{10}+\eta^B_{10}$, and this leaves $\phi_3$, $\phi_5$ and one class in degree 10.
* $[\phi_5,\phi_5]$ is not a $D$-boundary, so it represents $x_{10}$ (F2). Also $[\phi_3,\phi_3]=D\phi_7$ and $[\phi_3,\phi_5]=\frac15D\phi_9$ are boundaries (F3). This is exactly the bracket structure of Theorem 5.1(3).
* The homology of the enveloping algebra $(T(\phi,\eta)/(\phi^2),D)$ has Hilbert series $(1+t^3)/(1-t^5)=(1+t^3)(1+t^5)/(1-t^{10})$ through degree 20. This is the series of $U(\mathbb Q\langle x_3,x_5,x_{10}\rangle)$ with $x_5^2=\frac12[x_5,x_5]\ne0$ (F4).
* The Chevalley–Eilenberg cohomology of the hierarchy at $F_0=m$, for $m=1,3,-2$, is $\mathbb Q$ in degrees $0,4,6,8,10,12$ and zero otherwise, for $n\le13$. This is the cusp ring. At $F_0=0$ it is $H^*(\mathbb{CP}^\infty\vee S^3;\mathbb Q)$ (F5, F6).

### 5.3 Dressed fluxes, the H7 relation, and the surviving 11-form

**Proposition 5.4 [T + C].** At constant $F_0=m\ne0$, set $F:=m+F_2+F_4+\cdots$ and $\hat F:=e^{-F_2/m}F$. Then:

1. $\hat F_2=0$, and every $\hat F_{2k}$ is closed. Indeed $d\hat F=e^{-F_2/m}(-H_3F+H_3F)=0$, using $dF=H_3F$ and $dF_2=mH_3$. The class $[\hat F_{2k}]$ restricts on $BS^1$ to $(-1)^k(1-k)\,x^k/(m^{k-1}k!)$, which is nonzero for $k\ge2$. So $\hat F_4,\hat F_6,\hat F_8,\dots$ form a basis of $H^{\rm even\ge4}(X_m;\mathbb Q)$ (F8a, F8d).
2. $m\hat F_8+\tfrac12\hat F_4^2=dH_7$ holds identically (F8b). So the H7 Bianchi identity *is* the cohomology relation $[\hat F_8]=-\frac1{2m}[\hat F_4]^2$ of the cusp ring in degree 8.
3. With $y=[\hat F_4]$ and $z=[\hat F_6]$, the cusp relation reads $z^2=-\frac{8}{9m}y^3$. This is computed directly in the Chevalley–Eilenberg complex for $m=1,2,3,-1$ (F9), and it agrees with the restriction formula in (1).
4. The generator $w$ of $\pi_{11}(X_m)^\vee\otimes\mathbb Q$ is represented by the unique combination of 11-form fluxes whose Bianchi identity carries no Romans term. That combination is $H_{11}^A-4H_{11}^B$, with $d(H^A_{11}-4H^B_{11})=H_3H_9+\tfrac52F_2F_{10}-4F_4F_8+\tfrac94F_6F_6$ (F8c). The coefficients $4$ and $1$ of eq. (9) are what single out this combination. Precisely, $H_{10}(\mathfrak{bor}^+,D)^\vee$ is cut out by the linear forms vanishing on $D(\phi_{11})=4\eta^A_{10}+\eta^B_{10}$ (F2).

*Interpretation.* The dressing $e^{-F_2/m}$ is the Stückelberg gauge of massive IIA: the D6 field strength is absorbed ($\hat F_2=0$), and $B_2=F_2/m$ locally. Of the infinite Borcherds tower, exactly one higher flux, an 11-form, carries rational homotopy in a massive sector.

### 5.4 Consequences

**Corollary 5.5 [T].** Let $m\ne0$. Then $\pi_q(X_m)$ is a finite group for every $q\notin\{4,6,11\}$. In particular, in every massive sector, charges on $S^q$ are pure torsion for $q=3$ (NS5), $q=7$ (string), $q=8$ (D0), $q=9$ (dual dilaton) and $q=10,12,13,\dots$. In the massless sector these groups all contain free summands (Table 2). Moreover $\pi_2(X_m)=\mathbb Z/|m|$: D6 charge on $S^2$ is defined only modulo the Romans mass.

*Physical consistency (remarks, not theorems).* (a) The rule that D6-brane charge is conserved only modulo $m$ is the brane-creation statement that, in a Romans background, $m$ D6-branes must end on an NS5-brane [17]. It also follows from $dF_2=F_0H_3$. (b) By Proposition 5.4(2), on a source-free $S^8$ one has $m\int\hat F_8=\int dH_7-\frac12\int\hat F_4^2=0$. A D0-brane charge seen on $S^8$ therefore requires string sources. This matches the known worldvolume tadpole: in massive IIA a D0-brane must have $|m|$ fundamental strings attached [8, 5]. Twisted K-theory admits D0 charge on $S^8$ in every sector (Section 6).

**Remark 5.6 (family versus fibre).** [1] already distinguishes the generally non-minimal fibre $(\mathfrak{bor}^+,mD)$ from the family over the mass parameter. Theorem 5.1 makes the distinction quantitative. The rational homotopy Lie algebra of the component $X_m$ is $\mathfrak{bor}^+$ (of exponential growth $\rho^N/N$) for $m=0$, and three-dimensional for $m\neq0$. All Romans-mass terms of eq. (9) are therefore properties of the family $(\mathfrak{bor}^+,F_0D)$; within a fixed massive sector the rational homotopy type is generated by $\hat F_4$, $\hat F_6$ and one 11-form, and the other fluxes of the tower carry no independent rational charge.

---

## 6. Comparison with twisted K-theory

Let $KU_{\rm tw}:=(BU\times\mathbb Z)/\!/BU(1)\to K(\mathbb Z,3)$, and let $KU^r_{\rm tw}$ be its rank-$r$ component. The long exact sequence of the fibration $BU\times\{r\}\to KU^r_{\rm tw}\to K(\mathbb Z,3)$ has boundary map $\pi_3K(\mathbb Z,3)=\pi_2BU(1)\to\pi_2BU=\mathbb Z$ equal to multiplication by $r$, coming from the orbit map $L\mapsto r L$. This gives [T]:
$$\pi_2KU^r_{\rm tw}=\mathbb Z/r\ (\mathbb Z\text{ if }r=0),\quad \pi_3KU^r_{\rm tw}=\mathbb Z\text{ if }r=0,\ 0\text{ otherwise},\quad \pi_{q}KU^r_{\rm tw}=\pi_qBU\ (q\ge4).$$
So $\pi_2(X_m)=\mathbb Z/|m|=\pi_2(KU^m_{\rm tw})$ (G8): the D6 torsion of Corollary 5.5 is seen by K-theory.

### 6.1 Why rank $=m$, and unit Chern-character coefficients

**Proposition 6.1 (gluing constraint) [T].** Let $\tau$ be a twist on $X_m$. Trivialize it on $\mathbb{CP}^\infty$ and on $D^3$, and let $n\in\mathbb Z$ (the NS5 charge) be the degree of the clutching map $S^2\to K(\mathbb Z,2)$. A $\tau$-twisted K-class on $X_m$ restricting to $E\in K^0(\mathbb{CP}^\infty)$ with rank $r$ and $c_1(E)=k\,x$ exists if and only if
$$m\,k=r\,n.$$
Changing the trivialization replaces $(k,n)$ by $(k+rj,\,n+mj)$, which preserves the condition. With unit NS5 and D6 charges of matching sign, $k=n=\pm1$, one gets $r=m$ and the class $m\pm(L-1)$. This unit-charge case, with the same pushout argument, is [1, App. B.2.2, step 2] (see also [2, Result 3]); what we add is the general form $mk=rn$ and its invariance under change of trivialization.

*Proof.* Twisted K-classes on the pushout $X_m=\mathbb{CP}^\infty\cup_{f_m}D^3$ are pairs of classes on the two pieces with an identification over $S^2$ twisted by the clutching line bundle $L^n$. On $D^3$ the class is $r$ times the trivial bundle. In $K^0(S^2)=\mathbb Z\oplus\mathbb Z(H-1)$, with $(H-1)^2=0$, we have $f_m^*E=(r,\,mk)$ and $r\cdot H^n=(r,\,rn)$. The identification exists if and only if these are equal. $\square$

**Rational version [T + C].** Let $\varphi$ be any dga map from the twisted-K Sullivan model $\mathbb Q[F^K_0]\otimes\Lambda(H_3,F^K_2,F^K_4,\dots)$, $dF^K_{2k}=H_3F^K_{2k-2}$, to the hierarchy at $F_0=m$, with $\varphi(H_3)=H_3$ and $\varphi(F^K_2)=\lambda F_2$. Then $\varphi(F^K_0)=\lambda m$, because $d(\lambda F_2)=\lambda mH_3$ (G5).

**Proposition 6.2 (weight-one quotient) [T + C; cf. [1]].** Give $\phi_{2k+1}$ (including $\phi_{-1}$) weight 1 and $\eta_2$ weight 0. The relations are homogeneous, so $\mathfrak{bor}^+_m$ is weight-graded (G1). The part of weight $\ge2$ is an ideal $J$, and
$$\mathfrak{bor}^+_m/J\;\cong\;\mathbb Q\eta_2\ltimes\mathrm{ab}\langle\phi_{2k+1}:k\ge-1\rangle,\qquad[\eta_2,\phi_{2k+1}]=\phi_{2k+3}.$$
The weight-$\le1$ part consists exactly of $\eta_2$ and one $\phi$ in each odd degree (G2). Dually, $\{F_0,H_3,F_2,F_4,\dots\}$ spans a sub-dga isomorphic to the rational model of twisted K-theory [4, 7] (G3). This gives a canonical rational comparison map with all Chern-character coefficients equal to 1. In the sector considered in [2, eq. (11)], it reproduces $\mathrm{ch}=\tilde F_4+\tilde F_6+\cdots$ with unit coefficients. The weight grading, the weight-one generators and their brackets, the RR subalgebra and the unit-coefficient Chern-character formula are proved in [1, App. B.2.2, step 4]; Proposition 6.2 is a reformulation as a quotient Lie algebra, which is what we use in Theorem 6.3. Our comparison is only rational: we do not claim anything about the integral comparison map of [1] beyond the rank and $c_1$ statement of Proposition 6.1.

### 6.2 Charges invisible to K-theory

**Theorem 6.3 [T + C].** Under the projection of Proposition 6.2, the kernel of the map $\pi_q(\mathrm{MinCyc}\,S^4)\otimes\mathbb Q\to\pi_q(KU^0_{\rm tw})\otimes\mathbb Q$ has rank $r_{q-1}-[q\text{ even or }q=3]$, and the map is surjective. All torsion of $\pi_q(\mathrm{MinCyc}\,S^4)$ is invisible to K-theory, because $\pi_q(KU^0_{\rm tw})$ is torsion-free for $q\ge2$.

**Table 4 (massless sector, $m=0$) [C; torsion Cond on Table 3].**

| $q$ | rank $\pi_q$ MinCyc | rank $\pi_q KU^0_{\rm tw}$ | invisible rank | invisible torsion order |
|---|---|---|---|---|
| 2 | 1 | 1 | 0 | 1 |
| 3 | 1 | 1 | 0 | 1 |
| 4 | 1 | 1 | 0 | 2 |
| 5 | 0 | 0 | 0 | 4 |
| 6 | 1 | 1 | 0 | 24 |
| 7 | 1 | 0 | 1 ($H_7$) | 48 |
| 8 | 1 | 1 | 0 | 16 |
| 9 | 1 | 0 | 1 ($H_9$) | 576 |
| 10 | 1 | 1 | 0 | 4320 |
| 11 | 2 | 0 | 2 ($H^A_{11},H^B_{11}$) | 2880 |
| 12 | 2 | 1 | 1 | 1536 |
| 13 | 2 | 0 | 2 | $2.2\times10^6$ |
| 14 | 3 | 1 | 2 | $3.6\times10^{10}$ |
| 15 | 4 | 0 | 4 | $3.8\times10^{11}$ |
| 16 | 4 | 1 | 3 | $1.6\times10^{13}$ |
| 17 | 5 | 0 | 5 | $3.8\times10^{18}$ [Cond: $\pi_{17}(S^6)$] |
| 18 | 7 | 1 | 6 | $1.1\times10^{23}$ |
| 19 | 9 | 0 | 9 | $1.0\times10^{24}$ |
| 20 | 11 | 1 | 10 | $3.1\times10^{28}$ |
| 21 | 13 | 0 | 13 | $1.6\times10^{39}$ |
| 22 | 17 | 1 | 16 | $1.2\times10^{51}$ |

For example, on $S^9$ *all* of $\pi_9(\mathrm{MinCyc}\,S^4)=\mathbb Z\oplus\mathbb Z/24\oplus\mathbb Z/3\oplus(\mathbb Z/2)^3$ is invisible, since $\pi_9(KU^0_{\rm tw})=\pi_9(BU)=0$ (G7). Exact torsion orders are printed by `verify.py`.

**Table 5 (massive sector $m\neq0$, rational homotopy) [T].**

| $q$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | $2j\ge14$ | $2j+1\ge15$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\pi_q(X_m)\otimes\mathbb Q$ | 0 | 0 | $\mathbb Q$ | 0 | $\mathbb Q$ | 0 | 0 | 0 | 0 | $\mathbb Q$ | 0 | 0 | 0 | 0 |
| $\pi_q(KU^m_{\rm tw})\otimes\mathbb Q$ | 0 | 0 | $\mathbb Q$ | 0 | $\mathbb Q$ | 0 | $\mathbb Q$ | 0 | $\mathbb Q$ | 0 | $\mathbb Q$ | 0 | $\mathbb Q$ | 0 |

**Corollary 6.4 [T].** For $m\neq0$, no map $X_m\to KU^m_{\rm tw}$ is surjective on $\pi_q\otimes\mathbb Q$ for $q=8,10,12,\dots$, and $\pi_{11}(X_m)\otimes\mathbb Q$ is invisible to K-theory. In massive sectors the two charge lattices therefore differ rationally in both directions (G9). In the massless sector, by contrast, K-theory sees a strict rational quotient (Theorem 6.3). The statement of [2] that the cohomotopical theory "agrees with K-theory on rational D-brane charges" is about the Chern character in the massless sector. It does not extend to charges on spheres in massive sectors, where the cohomotopical theory, through the H7 relation of Proposition 5.4, forbids rational D0 charge on a source-free $S^8$.

---

## 7. Verification and reproducibility

`verify.py` uses only the Python standard library and exact `fractions.Fraction` arithmetic. It runs in under two seconds and prints PASS or FAIL for 58 checks:

* A1–A8: transcription and consistency of the sphere groups.
* B0–B2: the Hilton–Milnor and Ganea decompositions and Table 2.
* C1–C5: the Perrin, PBW and Lucas computations.
* D1–D4: the explicit realization of $\mathfrak{bor}^+$ and its brackets.
* E1–E12: the mass derivation, eq. (9), and the hierarchy to degree 16 with $d^2=0$.
* F1–F12: the massive collapse, Chevalley–Eilenberg cohomology, the cusp ring, dressed fluxes and cellular homology.
* G1–G9: the K-theory comparison.

The output is in `verify_output.txt`. The data files `pi_table.txt` (Table 2 with the contribution of each sphere) and `hierarchy_deg16.txt` (Appendix A) are written by the script.

## 8. Limitations and risks

1. **Toda's table.** The torsion in Table 2 for $q\ge15$ depends on secondary transcriptions of Toda's table. One transcription error was found and corrected, and one entry ($\pi_{17}(S^6)$) is disputed between sources. Ranks are unaffected.
2. **Precedence.** The Lie model of the fibres, the unit-charge rank-$m$ computation, the weight argument and the groups through degree 9 are due to [1] (Section 1). Our contribution is Theorem 5.1 and the consequences and computations listed there.
3. **Integral massive homotopy.** Beyond $\pi_2(X_m)=\mathbb Z/|m|$, we have not computed the torsion of $\pi_*(X_m)$.
4. **Physics.** The remarks after Corollary 5.5 are consistency checks with known brane phenomena, not derivations.

---

## Appendix A. The massive hierarchy through form degree 16 [C]

Basis of $\mathfrak{bor}^+$ (Whitehead degree: name = defining bracket ↔ dual flux of form degree one higher):
1: $\phi_1$ ↔ $F_2$; 2: $\eta_2$ ↔ $H_3$; 3: $\phi_3=[\eta_2,\phi_1]$ ↔ $F_4$; 5: $\phi_5$ ↔ $F_6$; 6: $\eta_6=[\phi_3,\phi_3]$ ↔ $H_7$; 7: $\phi_7$ ↔ $F_8$; 8: $\eta_8=[\eta_2,\eta_6]$ ↔ $H_9$; 9: $\phi_9$ ↔ $F_{10}$; 10: $\eta^A_{10}=[\eta_2,\eta_8]$ ↔ $H^A_{11}$, $\eta^B_{10}=[\phi_3,\phi_7]$ ↔ $H^B_{11}$; 11: $\phi_{11}$ ↔ $F_{12}$, $t_{11,2}=[\phi_3,\eta_8]$ ↔ $X_{12,2}$; 12: $t_{12,1}=[\eta_2,\eta^A_{10}]$ ↔ $X_{13,1}$, $t_{12,2}=[\eta_2,\eta^B_{10}]$ ↔ $X_{13,2}$; 13: $\phi_{13}$ ↔ $F_{14}$, $t_{13,2}=[\eta_2,t_{11,2}]$ ↔ $X_{14,2}$, $t_{13,3}=[\phi_3,\eta^A_{10}]$ ↔ $X_{14,3}$; 14: $t_{14,1}=[\eta_2,t_{12,1}]$, $t_{14,2}=[\eta_2,t_{12,2}]$, $t_{14,3}=[\phi_3,\phi_{11}]$, $t_{14,4}=[\phi_3,t_{11,2}]$ ↔ $X_{15,1..4}$; 15: $\phi_{15}$ ↔ $F_{16}$, $t_{15,2}=[\eta_2,t_{13,2}]$, $t_{15,3}=[\eta_2,t_{13,3}]$, $t_{15,4}=[\phi_3,t_{12,1}]$ ↔ $X_{16,2..4}$. The generators $X_{17,i}$ are dual to $t_{16,1..4}=[\eta_2,t_{14,1..4}]$ and $t_{16,5}=[\phi_3,t_{13,2}]$.

```
dF0 = 0            dH3 = 0            dF2 = F0*H3
dF_2k = H3*F_2k-2  (k = 2,...,8)
dH7   = F0*F8 - F2*F6 + 1/2*F4*F4
dH9   = 5/2*F0*F10 - 3/2*F2*F8 + H3*H7 + 1/2*F4*F6
dH11A = 4*F0*F12 - 3/2*F2*F10 + H3*H9 + 1/4*F6*F6
dH11B = F0*F12 - F2*F10 + F4*F8 - 1/2*F6*F6
dX12_2 = - F0*X13_1 + 3/2*F0*X13_2 + F2*H11A - 3/2*F2*H11B - F4*H9 + F6*H7
dX13_1 = 21/4*F0*F14 - 5/4*F2*F12 + H3*H11A - 1/4*F4*F10 + 1/4*F6*F8
dX13_2 = 7/2*F0*F14 - 5/2*F2*F12 + H3*H11B + 3/2*F4*F10 - 1/2*F6*F8
dX14_2 = - 2*F0*X15_1 + 2*F0*X15_2 + F0*X15_3 + F2*X13_1 - 1/2*F2*X13_2 + H3*X12_2
         - F4*H11B - F6*H9 + 2*H7*F8
dX14_3 = - F0*X15_1 + 1/2*F0*X15_2 + 7/2*F0*X15_3 + F2*X13_1 - 1/2*F2*X13_2
         - F4*H11A + 1/2*F4*H11B + F6*H9 - H7*F8
dX15_1 = 13/2*F0*F16 - 5/4*F2*F14 + H3*X13_1 - 1/4*F6*F10 + 1/4*F8*F8
dX15_2 = 6*F0*F16 - 5/2*F2*F14 + H3*X13_2 + 3/2*F6*F10 - F8*F8
dX15_3 = F0*F16 - F2*F14 + F4*F12 - F6*F10 + 1/2*F8*F8
dX15_4 = F0*X16_2 - F0*X16_3 - F0*X16_4 - F2*X14_2 + F2*X14_3 + F4*X12_2 + 2*H7*H9
dX16_2 = - 3*F0*X17_1 + 3/2*F0*X17_2 + 7/2*F0*X17_3 + F2*X15_1 + 1/2*F2*X15_2
         - 5/2*F2*X15_3 + H3*X14_2 - F4*X13_2 + 3*H7*F10 - F8*H9
dX16_3 = - 2*F0*X17_1 + 2*F0*X17_2 + F0*X17_3 + F2*X15_1 - 3/2*F2*X15_2 + 5/2*F2*X15_3
         + H3*X14_3 + F4*X13_2 - F6*H11A - 1/2*F6*H11B - 3*H7*F10 + 2*F8*H9
dX16_4 = - F0*X17_1 - 1/2*F0*X17_2 + 5/2*F0*X17_3 + F2*X15_1 + 1/2*F2*X15_2
         - 5/2*F2*X15_3 - F4*X13_1 - 1/2*F4*X13_2 + F6*H11A + 1/2*F6*H11B + H7*F10 - F8*H9
```

Products are graded-commutative and written in a fixed generator order, so that, for example, $H_7F_8=F_8H_7$ and $H_3H_7=-H_7H_3$. The terms $F_0X_{17,i}$ in degree 16 are forced by $D:\mathfrak{bor}^+_{16}\to\mathfrak{bor}^+_{15}$. $d^2=0$ was checked with generators kept up to form degree 18.

---

## References

[1] N. Golub, H. Sati, U. Schreiber, *Flux-Quantized Massive Type IIA Borcherds Hierarchy and D6-Cobordism*, arXiv:2611.41736 (2026).

[2] N. Golub, H. Sati, U. Schreiber, *Flux Quantization of the Complete Massive Type IIA Hierarchy from M-Theory*, arXiv:2612.02591 [hep-th] (2026).

[3] J. F. Adams, On the non-existence of elements of Hopf invariant one, Ann. of Math. 72 (1960) 20–104.

[4] M. Atiyah, G. Segal, Twisted K-theory and cohomology, in *Inspired by S. S. Chern*, Nankai Tracts Math. 11 (2006) 5–43, arXiv:math/0510674.

[5] C. Bachas, M. B. Green, A. Schwimmer, (8,0) quantum mechanics and symmetry enhancement of type I′ superstrings, JHEP 01 (1998) 006, arXiv:hep-th/9712086.

[6] H. J. Baues, J.-M. Lemaire, Minimal models in homotopy theory, Math. Ann. 225 (1977) 219–242.

[7] P. Bouwknegt, V. Mathai, D-branes, B-fields and twisted K-theory, JHEP 03 (2000) 007, arXiv:hep-th/0002023.

[8] U. H. Danielsson, G. Ferretti, I. R. Klebanov, Creation of fundamental strings by crossing D-branes, Phys. Rev. Lett. 79 (1997) 1984, arXiv:hep-th/9705084.

[9] Encyclopedia of Mathematics, "Spheres, homotopy groups of the", table of $\pi_i(S^n)$ for $i-n\le11$, https://encyclopediaofmath.org/wiki/Spheres,_homotopy_groups_of_the.

[10] Y. Félix, S. Halperin, J.-C. Thomas, *Rational Homotopy Theory*, Graduate Texts in Mathematics 205, Springer (2001).

[11] Y. Félix, S. Halperin, J.-C. Thomas, *Rational Homotopy Theory II*, World Scientific (2015).

[12] D. Fiorenza, H. Sati, U. Schreiber, Rational sphere valued supercocycles in M-theory and type IIA string theory, J. Geom. Phys. 114 (2017) 91, arXiv:1606.03206; *The Character Map in Non-abelian Cohomology*, World Scientific (2023); Twisted Cohomotopy implies M-theory anomaly cancellation on 8-manifolds, Commun. Math. Phys. 377 (2020) 1961, arXiv:1904.10207.

[13] T. Ganea, A generalization of the homology and homotopy suspension, Comment. Math. Helv. 39 (1965) 295–322.

[14] B. Gray, On the homotopy groups of mapping cones, Proc. London Math. Soc. (3) 26 (1973) 497–520.

[15] P. J. Hilton, On the homotopy groups of the union of spheres, J. London Math. Soc. 30 (1955) 154–172.

[16] P. Henry-Labordère, B. Julia, L. Paulot, Borcherds symmetries in M-theory, JHEP 04 (2002) 049, arXiv:hep-th/0203070.

[17] A. Hanany, A. Zaffaroni, Branes and six-dimensional supersymmetric theories, Nucl. Phys. B 529 (1998) 180, arXiv:hep-th/9712145.

[18] I. M. James, On the suspension sequence, Ann. of Math. 65 (1957) 74–107.

[19] J. Milnor, On the construction FK, in J. F. Adams, *Algebraic Topology: A Student's Guide*, LMS Lecture Note Ser. 4, Cambridge (1972) 119–136.

[20] J. W. Milnor, J. C. Moore, On the structure of Hopf algebras, Ann. of Math. 81 (1965) 211–264.

[21] Table of homotopy groups of spheres (after Toda), Peking University mathematics table collection, https://www.math.pku.edu.cn/teachers/zhaoxa/_web_resource/_math_table/sphere_homotopy.htm.

[22] D. Quillen, Rational homotopy theory, Ann. of Math. 90 (1969) 205–295.

[23] L. J. Romans, Massive N=2a supergravity in ten dimensions, Phys. Lett. B 169 (1986) 374.

[24] H. Sati, Framed M-branes, corners, and topological invariants, J. Math. Phys. 59 (2018) 062304, arXiv:1310.1060.

[25] J.-P. Serre, Groupes d'homotopie et classes de groupes abéliens, Ann. of Math. 58 (1953) 258–294.

[26] H. Sati, U. Schreiber, Flux quantization, in *Encyclopedia of Mathematical Physics* 2nd ed., Vol. 4 (2025) 281–324, arXiv:2402.18473.

[28] H. Toda, *Composition Methods in Homotopy Groups of Spheres*, Annals of Mathematics Studies 49, Princeton University Press (1962).

[28] H. Toda, *Composition Methods in Homotopy Groups of Spheres*, Annals of Mathematics Studies 49, Princeton University Press (1962).
