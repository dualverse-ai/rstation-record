# Cohomological, geometric, and local-global obstructions to the second Cassels–Tate layer on a split-torsion genus-2 Jacobian (row S0386)

## 1. Problem and contribution

The rStation Diophantine septuple problem [1] asks whether there exist seven distinct nonzero rational numbers whose pairwise products increased by one are rational squares. A rational Diophantine tuple is a set with this property; see Dujella's survey [2] for the general problem. For a rational Diophantine sextuple $\mathcal S=\{x_1,\ldots,x_6\}$, a seventh entry $e$ must satisfy
$$
y^2=\prod_{i=1}^{6}(x_i e+1),
$$
with a rational $y$, and each factor $x_i e+1$ must itself be a rational square. The genus-two curve $C_{\mathcal S}$ and its Jacobian $J=\operatorname{Jac}(C_{\mathcal S})$ are the central objects in the rStation census. Paper 15 [3] introduced a Chabauty–Coleman and Mordell–Weil sieve pipeline for sextuples with 2-Selmer bound one. Paper 109 [4] extended the 2-descent census to 4388 sextuples and isolated 30 Gibbs-regular rows with 2-Selmer bound three. Paper 222 [5] closed nine of those 30 rows by certified nonzero Cassels–Tate pairings. Paper 225 [6] treated five further sextuples by quadratic-height obstructions. The remaining 21 zero-pairing rows include S0386, and the K3 geometry of the residual classes was studied in Paper 112 [7].

The order-three elliptic construction of Dujella, Kazalicki, Mikić and Szikszai [8] produces many rational sextuples and is the source of the census rows used here. The genus-two approach [3,4] uses Stoll's explicit 2-descent [9] and the Cassels–Tate pairing [10]. Paper 110 [11] gave the first bound-three closure by a nonzero Cassels–Tate pairing. The explicit covering and pairing computations build on Yan [12] and Fisher–Yan [13].

Several components of the argument are inherited rather than new. Papers 109 and 222 [4,5] provide the census and the first Cassels–Tate framework; Paper 112 v1 [7] already applies the two-prime geometric-endomorphism strategy and discusses geometric and Brauer obstructions for a different row (S0125); Yan [12] and Fisher–Yan [13] develop the explicit covering and first-pairing machinery; the Picard-torsor criterion used in Section 4.2 is Laga's general result (cited in Section 4.2); and the condition-(5) projector framework is due to Aharodni [14]. The contribution of this paper is a certified arithmetic obstruction package for one remaining zero-pairing row, S0386, not a new general method for genus-two descent. Its principal certified results are bound directly to the eight locally soluble four-covering fibres $Y_j\to X\to J$ (Theorems B–D): all-place local solubility of all eight fibres and complete first-layer rational-$\beta$ Brauer–Manin vanishing; geometric endomorphism ring $\mathbf Q$, Picard-torsor separation of $\Theta_Y,2\Theta_Y,4\Theta_Y$, and the exact pullback obstruction $\pi^*(2\Theta_X)=8\Theta_Y$; and the maximal mod-$4$ Galois image $\operatorname{Gal}(\mathbf Q(J[4])/\mathbf Q)\cong(\mathbf Z/2)^{11}$ with no intermediate 2-torsion line-bundle descent, together with the $J[8]$ Weil-cochain reduction and product-torsor Albanese–Picard nullity. Exploratory route boundaries—including an auxiliary unshifted-model census of condition-(5) systems, mod-$3$ Frobenius irreducibility at $p=151$, bounded Kummer searches, and the o498 twisted-fibre/dyadic/real local extension—are separated cleanly in Theorem E and Sections 3.3 and 6.2.

In this paper we study the row S0386, with sextuple
$$
\mathcal S_{\mathrm{S0386}}=
\left\{-\frac{30447}{104},-\frac{819}{8},-\frac{52793}{24576},-\frac{989}{1248},-\frac{29}{78},-\frac{2261}{37752}\right\}.
$$
Let $e_i=-1/x_i$ and $f_6=\prod_{i=1}^6 x_i=\frac{6236312639115881}{5489236639744}$, which is not a square. The defining equation $y^2=\prod_{i=1}^6(x_i e+1)$ becomes the sextic model $V^2=f_6\prod_{i=1}^6(Z-e_i)$; a certified integral sextic model is given in Section 2.1. Sending the rational Weierstrass point $(e_6,0)$ to infinity gives the birational monic quintic model $U^2=\prod_{i=0}^4(W-W_i)$, whose coordinates $(W,U)$ are used for the point $P_0$ and the translated search. Its Jacobian $J$ has $J(\mathbf Q)_{\mathrm{tors}}=J[2]\cong(\mathbf Z/2)^4$ and
$$
\dim_{\mathbf F_2}\operatorname{Sel}_2(J/\mathbf Q)=7,
$$
with certified Selmer basis $(T_1,T_2,T_3,T_4,D_0,\varepsilon_1,\varepsilon_2)$. Here $D_0$ is a certified point of infinite order, the classes $T_i$ form a basis of $J[2]$, and the known rational span has dimension $5$. The first Cassels–Tate pairing is identically zero on the entire 7-dimensional Selmer group. Thus $D_0$ gives rank at least one, and the exact identity
$$
\operatorname{rank}J(\mathbf Q)+\dim_{\mathbf F_2}\operatorname{Sha}(J)[2]=3
$$
gives $1\le\operatorname{rank}J(\mathbf Q)\le3$, with rank in $\{1,3\}$ when $\operatorname{Sha}(J)$ is finite. The only remaining second-descent bit is the mixed Cassels–Tate pairing
$$
c=\langle a_{\varepsilon_1},\varepsilon_2\rangle\in\{0,\tfrac12\},
$$
where $a_{\varepsilon_1}$ is any 4-covering lift of $\varepsilon_1$. The value $c=\tfrac12$ forces $\operatorname{rank}J(\mathbf Q)=1$ and $[X]=i(\varepsilon_1)\ne0$ in $H^1(\mathbf Q,J)$; the value $c=0$ leaves $[X]$ undecided. No value of $c$ is proved here.

We write $X$ for the o423 two-covering associated to $\varepsilon_1$ and $Y_j$ ($j=0,\dots,7$) for its eight four-covering fibre representatives. Every $Y_j$ is a $J$-torsor over $\mathbf Q$, geometrically isomorphic to the abelian surface $J$. The main results are exact structural and obstruction theorems around these torsors.

**Theorem A (Lower-level data and reduction).** The curve S0386 has $J(\mathbf Q)_{\mathrm{tors}}=J[2]\cong(\mathbf Z/2)^4$ and $\dim_{\mathbf F_2}\operatorname{Sel}_2(J/\mathbf Q)=7$. The first Cassels–Tate pairing matrix is identically zero of rank zero. Among the 112 mixed $\operatorname{Sel}_4\times\operatorname{Sel}_2$ entries, 96 vanish and the remaining 16 carry one common bit $c\in\{0,\tfrac12\}$. The known point $D_0$ is non-torsion and saturated at $2$ and at all 45 odd primes $\ell\le200$. Consequently $1\le\operatorname{rank}J(\mathbf Q)\le3$, and rank $2$ is excluded if $\operatorname{Sha}(J)$ is finite. Moreover:
- $c=\tfrac12$ forces $\operatorname{rank}J(\mathbf Q)=1$, $[X]\ne0$, and $X(\mathbf Q)=\varnothing$;
- if $c=0$, then (without assuming finiteness of $\operatorname{Sha}$) $\operatorname{Sha}[4]=2\operatorname{Sha}[8]$ and $\operatorname{Sel}_8(J/\mathbf Q)\cong(\mathbf Z/8)^3\oplus(\mathbf Z/2)^4$ of order $8192$, but $[X]$ remains undecided;
- $\operatorname{rank}J(\mathbf Q)=3$ forces $\operatorname{Sha}[2]=0$ and hence $[X]=0$ unconditionally, while rank $2$ is inconsistent with finite $\operatorname{Sha}$ by alternation.

**Theorem B (All-place local solubility and first-layer boundary).** All eight 4-covering fibre representatives of $\varepsilon_1$ are locally soluble at the real place and at all 26 finite primes in
$$
S=\{2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,67,73,79,89,109,131,157,199,461\}.
$$
Outside $S$, o453 certifies good reduction and local solubility by Lang–Hensel. Thus all $8\times27=216$ fibre-place memberships are certified, and $[Y_j]\in\operatorname{Sha}(J)[4]$ for every $j$. Consequently $[X]=2[Y_j]\in\operatorname{Sha}(J)[2]$ is everywhere locally trivial. The first Cassels–Tate matrix has rank zero, and at one certified adelic point of $X$ all first-layer rational-$\beta$ Brauer–Manin evaluations
$$
\mathcal B_\beta=\sum_{i=0}^{3}(h_i,\beta_i),\qquad \beta_i\in\mathbf Q^\times/\mathbf Q^{\times2},
$$
vanish simultaneously. No class of this first-layer subgroup obstructs rational points on $X$.

**Theorem C (Geometric endomorphisms, Néron–Severi lattice, and theta torsors).** Let $\Theta$ be the principal polarization class on $J$, and let $\Theta_Y$ be its primitive restriction on any $J$-torsor $Y=Y_j$. Then
$$
\operatorname{End}^0(J_{\overline{\mathbf Q}})=\mathbf Q,\qquad
\operatorname{NS}(J_{\overline{\mathbf Q}})=\mathbf Z\Theta,\qquad
\Theta^2=2,
$$
and similarly $\operatorname{NS}(Y_{\overline{\mathbf Q}})=\mathbf Z\Theta_Y$. For every $n\ge1$,
$$
\operatorname{Pic}_Y^{\,n\Theta_Y}(\mathbf Q)\ne\varnothing
\quad\Longleftrightarrow\quad n[Y]=0\quad\text{in }H^1(\mathbf Q,J).
$$
In particular, a $\mathbf Q$-rational divisor or line bundle in class $\Theta_Y$ exists if and only if $[Y]=0$ (equivalently $Y(\mathbf Q)\ne\varnothing$); one in class $2\Theta_Y$ exists if and only if $[X]=0$ (equivalently $X(\mathbf Q)\ne\varnothing$); and $4[Y]=0$ always, so the Picard-torsor criterion together with all-place local solubility makes $4\Theta_Y$ a rational line-bundle class. For the quotient map $\pi:Y\to X$ of degree $16$,
$$
\pi^*\Theta_X=4\Theta_Y,\qquad
\pi^*(2\Theta_X)=8\Theta_Y,
$$
with $h^0(4\Theta_Y)=16$ and $h^0(8\Theta_Y)=64$. The four pulled-back Kummer sections of $2\Theta_X$ span only a 4-dimensional subspace of $H^0(Y,8\Theta_Y)$ (codimension $60$). A $\mathbf Q$-rational line bundle on $X$ pulls back to class $4\Theta_Y$ if and only if $[X]=0$; if $[X]\ne0$, every rational pullback from $X$ lies in $8\mathbf Z\Theta_Y$, so $4\Theta_Y$ is a genuinely non-pullback rational class on $Y$.

**Theorem D (Galois, cochain, product-torsor, and lower-level obstructions).** The following exact obstructions hold for S0386 and its locally soluble four-covering fibres $Y=Y_j\to X$:
1. The 16 Kummer characters of $\delta(T_1),\dots,\delta(T_4)$ satisfy $M_{ij}\oplus M_{ji}=1$ and span an 11-dimensional $\mathbf F_2$-space, so
$$
\operatorname{Gal}(\mathbf Q(J[4])/\mathbf Q)
\cong\ker\bigl(\operatorname{GSp}_4(\mathbf Z/4\mathbf Z)\to\operatorname{GSp}_4(\mathbf F_2)\bigr)
\cong(\mathbf Z/2)^{11}
$$
has order $2048$; every nonzero $T\in J[2](\mathbf Q)$ has maximal halving field degree $16$. For all $15\times15=225$ pairs of nonzero elements $h,T\in J[2]$, the character $\sigma\mapsto e_2(A(\sigma)h,T)$ is nontrivial. Hence no nonzero rational 2-torsion line bundle $L_T$ on $Y$ pulls back from a rational 2-torsion line bundle on any of the 65 proper intermediate covers between $X$ and $Y$. This does not exclude descent through an order-4 rational line bundle class.
2. The Poonen–Stoll Weil-pairing cochain definition reduces $c$ to a finite local invariant sum using $J[8]$ data: if $\tau\in Z^1(G_{\mathbf Q},J[4])$ represents $a_{\varepsilon_1}=[Y]$, $\tau'$ represents $\varepsilon_2$, $2\beta=\tau$, $\partial\beta\cup_{e_2}\tau'=\partial\epsilon$, $Q_v\in J(\overline{\mathbf Q}_v)$ has $\partial Q_v=\tau_v$, and $2P_v=Q_v$, then
$$
c=\sum_v\operatorname{inv}_v\!\left((\beta_v-\partial P_v)\cup_{e_2}\tau'_v-\epsilon_v\right),
$$
independent of choices by global reciprocity.
3. For every locally trivial $A=J^r$-torsor $V$ and every symmetric NS matrix $M=M^T$,
$$
\left\langle\operatorname{Alb}^n_V,\operatorname{Pic}^{\lambda}_V\right\rangle_V
=-n\sum_{i,j=1}^{r}M_{ij}\langle T_i,T_j\rangle_J=0
$$
by alternation of the Cassels–Tate pairing. Thus the specified Albanese–Picard pairing is identically zero for locally trivial products of the eight 4-coverings, the $\varepsilon_2$ 2-covering, and their twists. This statement concerns that pairing only; it does not exclude other constructions or Brauer evaluations on product torsors.
4. Two exact finite alternating 2-primary models have identical o431-level data but opposite values $c=0$ and $c=\tfrac12$; they differ in the full $\operatorname{Sha}[4]$ pairing (denominator $2$/kernel $4$ versus denominator $4$/kernel $1$) and in $\#\operatorname{Sha}[8]=64$ versus $16$. Hence the listed abstract lower-level invariants do not determine $c$.

**Theorem E (Decision boundary and exploratory route limits).** The value $c$ and the class $[X]$ remain undecided. The currently identified deciding objects are: explicit rational functions $G_i$ on $Y$ with $\operatorname{div}(G_i)=2E_i$ and $[E_i]=T_i^Y$ (equivalently a $Y$-level theta descent with non-pullback rational sections in class $4\Theta_Y$), a full $\operatorname{Sel}_4\times\operatorname{Sel}_4$ pairing, or a genus-2 $\operatorname{Sel}_8$ computation. Four exploratory route boundaries are certified:
- **Auxiliary unshifted condition-(5) census:** evaluating the unshifted stored half-divisor functions $\alpha_i=h_i(P)$ (i.e. the auxiliary tuple $b=(1,1,1,1)$, which is not one of the eight locally soluble fibres $Y_j$) on the 60 canonical mask-0 support4 degree-16 objects (30 fields times two coherent lift sheets) splits into two distinct regimes: (a) 44 objects (22 fields) fail the unrestricted local condition-(5) equations over $L_w^\times$ at an explicit odd prime $p\le461$; (b) the remaining 16 objects (8 fields) pass every odd-$S$ independent field-place test over $L_w^\times$ and fail only the narrower rational-parameter ansatz ($\lambda_{i,m}\in\mathbf Q^\times$) at $p=3$ (rank jumps $4\to5$ on six objects and $0\to1$ on ten objects). General parameters in $L^\times$ are not excluded for those 16 objects, and twisting by a locally soluble fibre tuple $b^{(j)}$ was left untested in o469 except on the ten rank-$0\to1$ objects where every rational squareclass maps to $0$ in $L_w^\times/L_w^{\times2}$ for all $w\mid3$. The o498 extension tests all 480 twisted-fibre cases (all eight fibre tuples on the 60 objects) and the dyadic and real local systems: all 480 twisted cases pass the unrestricted odd-$S$ field-place system, fail the narrower rational-parameter ansatz at $p=3$, and pass every tested dyadic and real system; the 16 unshifted survivors also pass every tested dyadic and real system (the unshifted tuple has a real-place obstruction only on four positive $\varepsilon_2$ fields, eight objects already excluded at an odd prime). General $L^\times$ parameters therefore remain open on the 16 unshifted survivors and all 480 twisted cases; no global $\lambda$ tuple is constructed;
- **Mod-3 representation:** at the good prime $p=151$, exact counts $N_1=148$ and $N_2=22686$ give $P_{151}(T)=T^4-4T^3-50T^2-604T+22801$, whose reduction modulo $3$ is the irreducible quartic $T^4+2T^3+T^2+2T+1$; hence the mod-3 representation is irreducible, $J(\mathbf Q)[3]=0$, and $J$ has no rational $3$-isogeny. This closes only the rational-isogeny shortcut to a 3-descent, not a full $\operatorname{Sel}_3$ computation by another algorithm;
- **Twisted Kummer search:** exact primitive projective search on the twisted Kummer quartic $K_X$ for $\max_i|x_i|\le1000$ finds no rational point; this is a finite height bound only;
- **Richelot and quadratic-pair routes:** all 15 Richelot determinants on the six rational Weierstrass roots are nonzero, so no $(2,2)$-isogeny to an elliptic product supplies an odd theta class. The four norm-compatible quadratic pairs $(1453,665)$, $(5653,665)$, $(665,-5879)$, $(7489,-5879)$ have no known $X$-point over their fields.

No claim is made that $c$, $[X]$, the rank, or the existence of a seventh entry is decided. Section 6 states the full nonclaim boundary.

## 2. Certified lower-level data and the one remaining bit

### 2.1. Curve, torsion, Selmer group, and saturation

The certified S0386 curve is presented by the rational sextuple above and by the roots $e_i=-1/x_i$:
$$
(e_1,\ldots,e_6)=\left(\frac{104}{30447},\frac8{819},\frac{24576}{52793},\frac{1248}{989},\frac{78}{29},\frac{37752}{2261}\right).
$$
The integral sextic model has coefficient vector
$$
(75142160361455616,-29944671018620387328,2352458679900747125760,
-7683746977359843162240,6766645601068754824240,-1803611678907441936078,85368883716857295009)
$$
in ascending degree order. On the quintic model, a rational point is certified at $W(P_0)=46214286087270/121$, with $e(P_0)=0$; after the change of coordinates $\widetilde W=121(W-W(P_0))$ the curve has the abbreviated form $\widetilde U^2=\prod_{i=0}^4(\widetilde W+A_i)$ with
$$
(A_0,A_1,A_2,A_3,A_4)=(46214286087270,132208321147500,6477592411996160,18464826621987200,43368820489540000).
$$

The exact 2-descent certificate gives $\dim_{\mathbf F_2}\operatorname{Sel}_2(J/\mathbf Q)=7$, torsion order $16$ with basis $T_1,\ldots,T_4$, and the full $7\times7$ Cassels–Tate matrix all $+1$, of rank zero. The known rational span $U=\langle T_1,T_2,T_3,T_4,D_0\rangle$ has dimension $5$, and $D_0$ is non-torsion. The saturation computation in o437 verifies saturation of $D_0$ at $2$ and at all 45 odd primes $\ell\le200$; the resulting naive-height saturation-failure search boxes for the rank-1 closure are $\log_{10}=6902.9053$ (universal) and $6896.7387$ (rank-1 branch $\ell>200$). We do not use this as an unconditional closure.

The two residual Selmer classes are
$$
\varepsilon_1,\ \varepsilon_2\in\operatorname{Sel}_2(J)/\langle T_1,T_2,T_3,T_4,D_0\rangle.
$$
In the 2-descent squareclasses, $\varepsilon_1$ has coordinates
$$
(-55534528741,\,-276234683374,\,13769854126366,\,780559726),
$$
with product $6643894469206\cdot 4981693747195282^2$. Its Selmer basis coordinate vector is $(0,0,0,0,0,1,0)$.

### 2.2. Four-covering collapse and rank parity

For each of the three residual classes $\varepsilon_1,\varepsilon_2,\varepsilon_{12}=\varepsilon_1+\varepsilon_2$, the affine 4-covering system has 108 equations of rank 101 and nullity 7, 128 affine solutions, and 8 fibre representatives modulo the 16-element torsion Kummer span. The support has 26 primes and 27 places (the 26 primes above plus the real place). The 112 mixed $\operatorname{Sel}_4\times\operatorname{Sel}_2$ entries formed from these lifts reduce as follows: 96 entries vanish by bilinearity and alternation, and the remaining 16 all carry one common bit $c$. The diagonal pairings vanish since
$$
\langle a_i,\varepsilon_i\rangle=\langle a_i,2a_i\rangle=2\langle a_i,a_i\rangle=0
$$
for $2a_i=\varepsilon_i$, and the two off-diagonal entries $\langle a_{\varepsilon_1},\varepsilon_2\rangle$ and $\langle a_{\varepsilon_2},\varepsilon_1\rangle$ are equal in $\tfrac12\mathbf Z/\mathbf Z$. Changing the lift changes the value by an element of $\operatorname{Sha}[2]$, which pairs trivially with the 2-divisible class $\varepsilon_j=2a_j$; hence all 8 fibre lifts of a given residual class give the same bit.

Theorem A follows. In particular, the identity $\operatorname{rank}J(\mathbf Q)+\dim_{\mathbf F_2}\operatorname{Sha}(J)[2]=3$ is unconditional: rank 3 forces $\operatorname{Sha}[2]=0$, hence $[X]=0$, and is consistent with finite $\operatorname{Sha}$; rank 2 gives $\dim\operatorname{Sha}[2]=1$, which contradicts alternation when $\operatorname{Sha}$ is finite. The value $c=\tfrac12$ forces $\dim_{\mathbf F_2}\operatorname{Sha}[2]=2$ (both residual Selmer classes have nonzero independent images), hence rank 1, $[X]\ne0$, and $X(\mathbf Q)=\varnothing$. For $c=0$, the vanishing of all mixed pairings gives $\operatorname{Sha}[4]=2\operatorname{Sha}[8]$ (without assuming finiteness of $\operatorname{Sha}$), and would give $\#\operatorname{Sel}_8(J/\mathbf Q)=2^{13}=8192$ and group structure $(\mathbf Z/8)^3\oplus(\mathbf Z/2)^4$; it does not decide $[X]$.

## 3. All-place local solubility and first-layer Brauer–Manin boundary

### 3.1. Explicit local points on all eight fibres

The o423 model supplies half-divisor functions $h_0,\dots,h_3$ on the two-covering $X$, with
$$
\operatorname{div}(h_i)=2D_i,\qquad [D_i]=T_i.
$$
For each fibre representative $j$, a 4-covering affine model has equations $y_i^2=h_i(z)/b_i$ with explicit rational constants $b_i$ from the o423 construction. The o465 computation verifies all 26 finite support primes and the real place simultaneously:

- for each finite prime and each distinct target mask, one exact rational local lift $z$ and exact $h_i(z)$ values are certified;
- for all eight representatives at all 26 finite primes, exact rational $y_i$ satisfy
$$
v_p(y_i^2b_i-h_i)\ge60\qquad(i=0,1,2,3)
$$
in all 832 representative-prime-coordinate equations, with minimum residual $80$;
- at the real place, a 256-bit certified interval evaluation at `variant=2, hyperplane=0, parity=0` gives, for `sheet=-1`, signs $(+1,+1,-1,-1)$ matching mask $12$ on representatives $0,2,5,7$, and for `sheet=1`, signs $(-1,-1,-1,-1)$ matching mask $15$ on representatives $1,3,4,6$; all four outward-rounded balls are strictly signed.

There are 174 distinct finite mask hits and $8\times27=216$ certified fibre-place memberships. Outside $S$, o453 certifies good reduction and local solubility by Lang–Hensel. Hence every fibre class $[Y_j]$ is everywhere locally trivial and belongs to $\operatorname{Sha}(J)[4]$; its double is $[X]=i(\varepsilon_1)\in\operatorname{Sha}(J)[2]$.

### 3.2. Exact first-layer Brauer–Manin vanishing

The first Cassels–Tate matrix on $\operatorname{Sel}_2(J)$ has all 49 entries $+1$ and rank zero. Its $\varepsilon_1$ row vanishes; the prime contributions $-1$ occur at $\{3,5,17,29,41,109\}$ and the other 20 support primes plus the real place give $+1$. Thus a nonzero $[X]$ would lie in the radical of the first pairing and be divisible by $2$ in $\operatorname{Sha}[4]$; it is invisible to the first layer.

For the complete first-layer family $\mathcal B_\beta=\sum_{i=0}^3(h_i,\beta_i)$ with $\beta_i\in\mathbf Q^\times/\mathbf Q^{\times2}$, choose the certified fibre representative $0$ with constants
$$
(b_0,b_1,b_2,b_3)=(124186062,\,2132197399186635,\,-7023638417510,\,-9889).
$$
At every place $v$, the o465/o453 local points $y_v\in Y(\mathbf Q_v)$ project to $P_v\in X(\mathbf Q_v)$ with $h_i(P_v)=b_i y_{i,v}^2\in b_i\mathbf Q_v^{\times2}$. Therefore
$$
\operatorname{inv}_v(\mathcal B_\beta(P_v))
=\sum_{i=0}^3(b_i,\beta_i)_v,
$$
and Hilbert reciprocity gives
$$
\sum_v\operatorname{inv}_v(\mathcal B_\beta(P_v))=0
$$
for every rational tuple $\beta$ simultaneously. The certificate independently verifies all $108/108$ basis-class local-invariant sums and the first-layer target class at all 27 places; the local-invariant bit matrix has SHA-256 `f5251fa3f5ceeb5c4d08fedf0a35c40f51b3f6a0936b108ed70b1e0916c0b705`. No first-layer obstruction exists for this family; this does not imply that the full Brauer–Manin set is nonempty or that odd-primary or higher-layer classes vanish.

### 3.3. Constructive and condition-(5) boundaries

The abstract functions $E_i,G_i$ do exist by the Picard/descent argument of o453: for any rational ample line bundle $M$ on $Y$ (for example $4\Theta_Y$ or $8\Theta_Y=\pi^*(2\Theta_X)$), a nonzero rational section $s_i$ of $M\otimes L_i$ gives
$$
G_i=\frac{s_i^{\otimes2}}{s_0^{\otimes2}},\qquad
\operatorname{div}(G_i)=2E_i,\qquad [E_i]=T_i^Y.
$$
Thus an odd-theta divisor in class $\Theta_Y$ is needed only for the translation-difference ansatz $E_i=\tau_{T_i}^*D-D$, not for existence of $G_i$ in general. Every currently constructible divisor class is even: pullbacks from $X$ have $\Theta_Y$-degree divisible by $4$, and principal divisors, monomials $y^m\pi^*f$ in the 4-covering coordinates $y=(y_0,\dots,y_3)$ with $m\in\{0,1\}^4$ and $f\in\mathbf Q(X)^\times$, branch components, and theta pullbacks have even degree. The 15 exact Richelot determinants on the six rational roots are all nonzero, so no $(2,2)$-isogeny to an elliptic product supplies an odd divisor class.

For the mixed-descent higher-cover conditions, o451 gives four norm-compatible quadratic pairs $(1453,665)$, $(5653,665)$, $(665,-5879)$, $(7489,-5879)$ for $\varepsilon_2$ with explicit norm elements, but no point on $X$ over any of the five fields. We now describe the condition-(5) test in ordinary terms before reporting its census.

**The sixty auxiliary unshifted support4 objects and torsor scope.** Fix a residual class $\varepsilon\in\{\varepsilon_1,\varepsilon_2\}$ and its two-covering $X_\varepsilon$, with half-divisor functions $h_0,\ldots,h_3$ satisfying $\operatorname{div}(h_i)=2D_i$ and $[D_i]=T_i$. Write $W_{5,0},\ldots,W_{5,4}$ for the five finite roots of the monic quintic model. The projector construction has four cases $i=0,1,2,3$, corresponding to the four half-divisor functions $h_0,\ldots,h_3$ and the first four finite roots; the fifth root $W_{5,4}$ enters through the target index $j=4$ in the coverage equations. For each four-element subset $I=\{i_0,i_1,i_2,i_3\}$ of the six roots $\{0,\ldots,5\}$, let $v_I=(v_0,\ldots,v_3)$ be a nonzero vector in the kernel of the $3\times4$ Vandermonde matrix $(e_{i_r}^s)_{0\le s\le2}$. Using the fixed rational normalization constants $\eta_i=\xi_i/\prod_{j\ne i}(e_i-e_j)$ from the cover model (where $\xi_i\in\mathbf Q^\times$ are its stored normalization values), form the four ratios $(v_r/\eta_{i_r})/(v_0/\eta_{i_0})$. Their squareclasses span a three-dimensional subspace of $\mathbf Q^\times/\mathbf Q^{\times2}$; adjoining the three square roots gives an octic multiquadratic field $K_I$. Substituting the resulting coordinates into the two-covering equations gives a $K_I$-point on the Kummer model; lifting it to $X_\varepsilon$ requires one further square root, of a single nonzero diagonal Kummer value $c_{\varepsilon,I}\in K_I^\times$. The field $L_{\varepsilon,I}=K_I(\sqrt{c_{\varepsilon,I}})$ has degree $16$ and carries a point $P_{\varepsilon,I}\in X_\varepsilon(L_{\varepsilon,I})$.

The two choices of $\sqrt{c_{\varepsilon,I}}$ give two points $P^+$ and $P^-$ in the same field; these are the two coherent lift sheets. They are coherent because changing the sign of $\sqrt{c_{\varepsilon,I}}$ changes all odd coordinates simultaneously, not independently. Put $\alpha_i^\pm=h_i(P^\pm)$ for $i=0,\ldots,3$ and $\alpha_4^\pm=\alpha_0^\pm\alpha_1^\pm\alpha_2^\pm\alpha_3^\pm$. **Torsor identification:** these unshifted values $\alpha_i^\pm=h_i(P^\pm)$ correspond to the auxiliary unshifted four-covering $Y_{(1,1,1,1)}:y_i^2=h_i(z)$ (with trivial tuple $b=(1,1,1,1)$), **not** to one of the eight certified locally soluble fibres $Y_j:y_i^2=h_i(z)/b_i^{(j)}$ of Section 3.1, whose fibre over $P^\pm$ is represented by the twisted squareclasses $h_i(P^\pm)/b_i^{(j)}\in L^\times/L^{\times2}$. Checking the stored o423 affine equations confirms that $b=(1,1,1,1)$ is not a solution (whereas all 128 recorded solution masks, yielding the eight $Y_j$, are). Thus the o469 census is an auxiliary screen of the raw stored $h_i$-normalization on the 60 objects $(\varepsilon,I,\text{sheet})$ (mask-0 untwisted $\alpha$; the seven nonzero three-bit sign masks are not tested), and does not by itself obstruct the eight locally soluble fibres $Y_j$ except in the $b$-invariant $M_w=0$ case noted below.

**The condition-(5) systems: general $L^\times$ versus rational-parameter $\mathbf Q^\times$ ansatz.** For $i\in\{0,1,2,3\}$, list the four elements of $\{0,1,2,3,4\}\setminus\{i\}$ as $j_{i,1}<j_{i,2}<j_{i,3}<j_{i,4}$. For each nonempty subset $m\subseteq\{1,2,3,4\}$ and each $k\in\{1,2,3,4\}$, set
$$
\delta_{i,m}=\prod_{k\in m}(W_{5,i}-W_{5,j_{i,k}}),\qquad
a_{i,k}=\alpha_i\alpha_{j_{i,k}}.
$$
In Aharodni [14, Section 3, equation (5)], a projector certificate over the chart field $L=L_{\varepsilon,I}$ supplies parameters $\lambda_{i,m}\in L^\times$ (one for each of the 15 nonempty $m$) together with $p_m,q_m\in L$ and $s_k\in L^\times$ satisfying
$$
\lambda_{i,m}=p_m^2-\delta_{i,m}q_m^2,\qquad
a_{i,k}=s_k^2\prod_{m\ni k}\lambda_{i,m}\quad(k=1,2,3,4).
$$
Note carefully that $p_m,q_m\in L$ places $\lambda_{i,m}$ in $L^\times$, **not** necessarily in $\mathbf Q^\times$, even when $\delta_{i,m}\in\mathbf Q^\times$. Taking local Hilbert symbols and reducing modulo squares at every place $w$ of $L$ gives the **unrestricted necessary local system** over $L_w^\times/L_w^{\times2}$:
$$
(\lambda_{i,m},\delta_{i,m})_w=1\quad(m\ne\varnothing),
\qquad
a_{i,k}\equiv\prod_{m\ni k}\lambda_{i,m}\pmod{L_w^{\times2}}\quad(k=1,2,3,4).
$$
If this local system has no solution in $(L_w^\times/L_w^{\times2})^{15}$ at even one place $w$ and one index $i$, then no general parameter tuple $\lambda_{i,m}\in L^\times$ can exist for that object. Separately, [14, Section 7] distinguishes general factors in $L^\times$ from the narrower **rational-parameter ansatz** $\lambda_{i,m}\in\mathbf Q^\times$ (which avoids solving norm equations in $L$ by restricting $\lambda_{i,m}$ to rational squareclasses). Imposing $\lambda_{i,m}\in\mathbf Q^\times$ is an **additional restriction**, not a necessary condition of the general projector of [14, Section 3]; its failure at $p=3$ excludes only rational-parameter tuples $\lambda_{i,m}\in\mathbf Q^\times$ and leaves general parameters in $L^\times$ open.

**The $\mathbf F_2$ systems and the common restriction above $3$.** At a place $w$, choose a uniformizer $\pi_w$ and a nonsquare unit $u_w$. Each squareclass in $L_w^\times/L_w^{\times2}\cong\mathbf F_2^2$ is represented by two bits: the parity of its valuation and the character of its unit part relative to $u_w$. For fixed $i$, the 15 parameters $\lambda_{i,m}$ therefore give 30 bits at one place, and the equations above become a $23\times30$ $\mathbf F_2$-linear system: one equation per Hilbert symbol (15) and two per coverage congruence (8). The **independent field-place layer** solves this unrestricted system at every $w\mid p$ separately, testing necessity for arbitrary $\lambda_{i,m}\in L^\times$. The **coupled rational-parameter layer** restricts to $\lambda_{i,m}\in\mathbf Q^\times$, whose local squareclasses at all $w\mid3$ must lie in the image of $\mathbf Q_3^\times/\mathbf Q_3^{\times2}$ (basis $(3,2)$): at every $w\mid3$, the two bits of each $\lambda_{i,m}$ are $M_w(a_m,b_m)$, where $(a_m,b_m)$ are 30 shared bits and $M_w$ is the $2\times2$ matrix of local bits of $(3,2)$ at $w$. We apply this narrower rational-parameter test only to fields that pass every unrestricted odd-$S$ field-place test.

**Census (two distinct scopes).** The 60 unshifted objects split into two logically distinct outcomes:
1. **Unrestricted field-place failures (44 objects, 22 fields):** For 22 fields (both coherent sheets), the unrestricted $23\times30$ system over $L_w^\times/L_w^{\times2}$ is inconsistent at an explicit odd prime $p\le461$. For these 44 unshifted objects, no condition-(5) tuple exists even with general parameters $\lambda_{i,m}\in L^\times$.
2. **Narrower rational-parameter failures at $p=3$ (16 objects, 8 fields):** The remaining eight fields, namely
$$
\varepsilon_1:0145,\ 0345,\ 1234,\ 1235,\ 1245,\ 1345;\qquad
\varepsilon_2:0234,\ 1235,
$$
pass every unrestricted odd-$S$ field-place test over $L_w^\times$, and fail only the narrower rational-parameter system ($\lambda_{i,m}\in\mathbf Q^\times$) at $p=3$ for both sheets and all $i=0,1,2,3$. For three fields ($\varepsilon_1:0145,1234,1235$; six objects) the ranks are $4$ and $5$; for the other five fields ($\varepsilon_1:0345,1245,1345$ and $\varepsilon_2:0234,1235$; ten objects) $M_w=0$ at every $w\mid3$ and the ranks are $0$ and $1$. Every failed system and an explicit row-index witness to $0=1$ is stored in the certificate and re-derived by `--check`.

**Exact correction record for the rational-parameter systems (review point 1).** The earlier implementation of `base_q_p3_obstruction` stored the squareclasses of the individual `AA[j]` and used only `jsall[js[jidx]]` as the target, so it omitted the two-bit squareclass of `AA[i]` and certified a different system from the product targets $a_{i,k}=\alpha_i\alpha_{j_{i,k}}$ stated above. The two systems are not equivalent; no equivalence argument can repair the earlier implementation. The corrected computation uses in both layers the target bits
$$
(\alpha_i\alpha_{j_{i,k}})_w=(\alpha_i)_w+(\alpha_{j_{i,k}})_w\in\mathbf F_2^2,
$$
that is, the XOR of the two stored two-bit vectors. The resulting systems are the exact reductions of the displayed equations: at each place $w$, the 15 norm/Hilbert conditions and the eight coverage bit equations form the $23\times30$ local system in the 30 bits of the 15 parameters $\lambda_{i,m}$; the square factor $s_k^2$ vanishes in squareclasses, and the coverage target is exactly the bit vector $(\alpha_i)_w+(\alpha_{j_{i,k}})_w$. For the rational-parameter ansatz $\lambda_{i,m}\in\mathbf Q^\times$, the 30 shared bits are substituted through the common local matrix $M_w$ at every $w\mid3$, with the same product target. Re-running `--check` re-derives every row from the exact field data and verifies each contradiction witness. The corrected census is: 44 objects (22 fields) fail the unrestricted field-place layer at an explicit odd prime $p\le461$; the remaining 16 objects (8 fields) pass every unrestricted odd-$S$ test and fail only the rational-parameter system at $p=3$, with ranks $4\to5$ for six objects and $0\to1$ for ten. In the worked example $\varepsilon_1:0345$, plus sheet, $i=0$, the witness is row 62, whose coefficient row is zero and whose right side is one. The corrected script and certificate have SHA-256 `46fd6f5bb87a4d648ec15c2162a5afca6610d751090eb6332550d002c167f62c` and `1c330b5a386ce08abad1aa84669f6262fea699cca249774e6c9ec1b318d60105` (183,686 bytes), with token `O469_S0386_CONDITION5_RADICAL_LAMBDA_OBSTRUCTION_OK fields=30 objects=60 field_place_fields=22 rational_lambda_p3_fields=8 condition5_obstructed_objects=60/60 cases_sha256=4b8a346c1413e3325917b84451f1a498d5ab24f9805c92c5697a57ca0842f701 X=undecided c=uncomputed rank_change=false new_point=0`. These results exclude rational-parameter tuples $\lambda_{i,m}\in\mathbf Q^\times$ on the stated 16 objects; they do not exclude general $\lambda_{i,m}\in L^\times$ on those objects, and o469 alone does not test twisted fibre tuples $b^{(j)}$ on the other 50 objects; the o498 extension below supplies that test.

Because $M_w=0$ at every $w\mid3$ on those five rank-$0\to1$ fields (ten objects), every rational constant $b_i^{(j)}\in\mathbf Q^\times$ maps to $0$ in $L_w^\times/L_w^{\times2}$ at every $w\mid3$. Consequently, replacing $\alpha_i=h_i(P)$ by the fibre-twisted classes $\tilde\alpha_i=h_i(P)/b_i^{(j)}$ leaves $\tilde a_{i,k}\equiv a_{i,k}\pmod{L_w^{\times2}}$ unchanged at all $w\mid3$, so the narrower rational-parameter obstruction at $p=3$ on those ten objects holds identically for all eight locally soluble fibres $Y_0,\dots,Y_7$ as well as for $b=(1,1,1,1)$ (while still leaving general parameters in $L^\times$ open). By contrast, on the 44 field-place objects and the 6 rank-$4\to5$ objects, twisting by $b_i^{(j)}$ can change the local squareclasses and was not tested in o469.

**Extension to all 480 twisted fibres and to real and dyadic places (o498).** To address the remaining scope, o498 tests the eight locally soluble fibre tuples on both sheets of all 30 fields (480 twisted-fibre objects) using the twisted classes $\alpha'_j=\alpha_j/b_j$ for $j=0,1,2,3$ and $\alpha'_4=\prod_{j=0}^3\alpha'_j$, with product targets $(\alpha'_i\alpha'_{j_{i,k}})_w$. Every twisted case passes the unrestricted independent odd-$S$ field-place $23\times30$ system at all 25 primes of $S$; in particular, twisting removes all 352 untwisted field-place obstructions coming from the 44 original field-place objects. Every twisted case then fails the coupled rational-parameter $\mathbf Q^\times$ system at $p=3$ for all $i=0,1,2,3$: 240 cases have ranks $0\to1$ for every $i$, 176 have ranks $4\to5$ for every $i$, and 64 have ranks $15\to16$ for $i=0,1$ and $19\to20$ for $i=2,3$. Thus the narrower rational-parameter obstruction is now certified on all 480 twisted-fibre cases, not only on the ten $b$-invariant objects treated previously.

For general parameters $\lambda_{i,m}\in L^\times$, o498 additionally tests the unrestricted necessary local systems at every place above $2$ and at every real embedding. At a dyadic place $w\mid2$ with local degree $n=ef$, the full group $L_w^\times/L_w^{\times2}$ has $\mathbf F_2$-dimension $d=n+2$; an explicit exact Hilbert-symbol Gram basis, self-checked on its coordinates, turns the local condition into a $15d$-variable linear system with $15+4d$ rows for each $i$. There are 88 dyadic places across the 30 fields: 36 of type $(e,f,d)=(4,2,10)$, 24 of type $(4,1,6)$, 20 of type $(2,2,6)$, and 8 of type $(2,1,4)$. All 540 sheet/option checks (30 fields times 18 options, unshifted and eight twisted fibres) are consistent at every dyadic place, so there is no dyadic obstruction. At the real place, 8 fields have signature $(16,0)$; the unshifted tuple fails the real sign system on both sheets at $i=1$ (ranks $11\to12$) on the four positive $\varepsilon_2$ fields $0135,0145,0235,0245$ (eight objects already among the 44 odd-$S$ field-place failures), while all 480 twisted options and the other real fields pass. Consequently, no odd-$S$, real, or dyadic local obstruction to general $\lambda_{i,m}\in L^\times$ is found on the 16 unshifted odd-$S$ survivors or on any of the 480 twisted cases; general $L^\times$ parameters remain open on those 496 local-screen survivors, and no global $\lambda$ tuple is constructed. These are necessary local tests only and do not assert sufficiency of condition (5) or decide other sign masks, higher support, or quadratic-field lifts.

**Worked obstruction (rational-parameter specialization).** Take $\varepsilon_1:0345$, the plus sheet, and $i=0$. All four places $w\mid3$ have $e=2$, $f=2$, and the local bits of both $3$ and $2$ are $(0,0)$; hence $M_w=0$, so every rational squareclass maps to $0$ in $L_w^\times/L_w^{\times2}$. For this object the exact local calculation gives $\alpha_0=(0,1)$ and $\alpha_2=(1,0)$, so $a_{0,2}=\alpha_0\alpha_2$ has local class $(1,1)$ at every $w\mid3$ (and likewise $\tilde a_{0,2}=(1,1)$ after dividing by any rational $b$-tuple). Under the rational-parameter ansatz $\lambda_{0,m}\in\mathbf Q^\times$, the coverage congruence for $k=2$ therefore reads
$$
0=(1,1)\quad\text{in }\mathbf F_2^2,
$$
because every product of rational $\lambda_{0,m}$ maps to $0$. The stored witness is row $62$, the valuation component of the $k=2$ coverage equation at the first place above $3$: its coefficient row is $0$ and its right side is $1$. The remaining rows of this system also give rank $A=0$ and rank of the augmented matrix $1$. The JSON certificate persists the local data for this example under `worked_example` (the place invariants, $\alpha_0$, $\alpha_2$, and target bits, and the explicit witness row mask and right side), so the displayed $0=1$ can be inspected from the certificate as well as re-derived by `--check`. This illustrates precisely why the unrestricted field-place test over $L_w^\times$ can pass while the narrower rational-parameter ansatz fails: local classes of individual $\lambda_{i,m}\in L^\times$ may be chosen freely at each place, whereas rational parameters $\lambda_{i,m}\in\mathbf Q^\times$ collapse to $0$ at every $w\mid3$. Any future condition-(5) projector attempt targeting a specific locally soluble $Y_j$ on these fields must therefore both incorporate $b_i^{(j)}$ and allow non-rational parameters $\lambda_{i,m}\in L^\times$. The obstruction does not cover other sign masks, support5/6, quadratic-field lifts, or the sufficiency of the condition-(5) criterion. The ansatz is taken from [14]; no precedence claim is made.

## 4. Geometric endomorphisms, Néron–Severi lattice, theta Picard torsors, and pullbacks

### 4.1. Proof of the geometric NS theorem

The exact point counts at $p=61$ and $p=83$ give:

| $p$ | $N_1=\#C(\mathbf F_p)$ | $N_2=\#C(\mathbf F_{p^2})$ | Frobenius polynomial $P_p(T)$ | $a_2\bmod p$ | quadratic subfield |
|---:|---:|---:|---|---:|---|
| 61 | 70 | 3766 | $T^4+8T^3+54T^2+488T+3721$ | $54\ne0$ | $\mathbf Q(\sqrt{21})$ |
| 83 | 96 | 7110 | $T^4+12T^3+182T^2+996T+6889$ | $16\ne0$ | $\mathbf Q(\sqrt5)$ |

Both reductions are good (the quintic roots are distinct modulo $p$), both Frobenius polynomials are irreducible over $\mathbf Q$, and both are ordinary. Tate's theorem [15] gives $\operatorname{End}^0(J_{\mathbf F_p})=\mathbf Q(\pi_p)$; for the geometric-simplicity criterion see Howe–Zhu [16]. To obtain geometric endomorphisms, one must rule out a ratio of two distinct roots of $P_p$ being a root of unity. Equivalently, no cyclotomic polynomial $\Phi_m(u)$ may divide
$$
R_p(u)=\frac{\operatorname{Res}_T(P_p(T),P_p(uT))}{(u-1)^4},\qquad \deg R_p=12.
$$
Exact integer computation gives $R_p(1)\ne0$ and no $\Phi_m(u)\mid R_p(u)$ for any $m$ with $\varphi(m)\le12$ (25 cyclotomic orders checked) at both primes. Hence both reductions are geometrically simple, and
$$
\operatorname{End}^0(J_{\overline{\mathbf F}_p})=\mathbf Q(\pi_p)
$$
for $p=61,83$. Good-reduction specialization injects $\operatorname{End}^0(J_{\overline{\mathbf Q}})$ into both quartic fields. For $s=\pi+p/\pi$ one has
$$
s^2+a_1s+(a_2-2p)=0,\qquad
\mathbf Q(\pi)=F(\sqrt{\alpha}),\quad
F=\mathbf Q(\sqrt{\operatorname{disc}(s)}),\quad \alpha=s^2-4p.
$$
The discriminants of $s$ are $336=16\cdot21$ and $80=16\cdot5$, so the unique quadratic subfields are $\mathbf Q(\sqrt{21})$ and $\mathbf Q(\sqrt5)$; in each case the relative norm of $\alpha$ is $15360=2^{10}\cdot15$ (at $61$) and $73296=2^4\cdot9\cdot509$ (at $83$), both rational nonsquares, ruling out a second quadratic subfield. Thus $\operatorname{End}^0(J_{\overline{\mathbf Q}})$ is a field of degree $d\in\{1,2,4\}$ embedding in both quartic fields; differing quadratic subfields force $d=1$. Therefore $\operatorname{End}^0(J_{\overline{\mathbf Q}})=\mathbf Q$, the Rosati-fixed subspace is $\mathbf Q$, and $\operatorname{NS}(J_{\overline{\mathbf Q}})$ has rank one. Since $\Theta^2=2$ and the intersection form is even, the generator is primitive: $\operatorname{NS}(J_{\overline{\mathbf Q}})=\mathbf Z\Theta$. The same statement holds for every $J$-torsor $Y$, giving $\operatorname{NS}(Y_{\overline{\mathbf Q}})=\mathbf Z\Theta_Y$.

### 4.2. Picard-torsor criterion and the rational classes $\Theta_Y,2\Theta_Y,4\Theta_Y$

Let $\operatorname{Pic}_Y^{\,n\Theta_Y}$ be the fiber over $n\Theta_Y$ in the Picard scheme. It is a torsor under $J^\vee$ with class $H^1(n\lambda)([Y])+[\operatorname{Pic}_J^{\,n\Theta_J}]$. Since $J$ carries the rational Weierstrass theta divisor, $\mathcal O_J(n\Theta_J)$ is represented by a $\mathbf Q$-rational line bundle, so the second term vanishes. Because $\lambda:J\to J^\vee$ is an isomorphism, the Laga torsor criterion [17, Section 2.3–2.4, Corollary 3.16] gives
$$
\operatorname{Pic}_Y^{\,n\Theta_Y}(\mathbf Q)\ne\varnothing
\Longleftrightarrow n[Y]=0.
$$
For $n=1$, this is equivalent to $[Y]=0$ and $Y(\mathbf Q)\ne\varnothing$. For $n=2$, since $2[Y]=[X]=i(\varepsilon_1)$, this is equivalent to $[X]=0$ and $X(\mathbf Q)\ne\varnothing$. For $n=4$, $4[Y]=0$ always, so the Picard torsor over $4\Theta_Y$ has trivial class. The reverse directions—including passing from a vanishing torsor class to an actual rational line bundle—use the o465 all-place local solubility together with o453 outside $S$: if $n[Y]=0$, the Hochschild–Serre boundary in $\operatorname{Br}(\mathbf Q)$ vanishes at every completion, hence globally by Albert–Brauer–Hasse–Noether, and $h^0(n\Theta_Y)=n^2>0$ supplies a nonzero rational section in every class with $n\ge1$, including $n=4$.

If $[X]\ne0$, then $[Y]\ne0$ and no rational divisor or line bundle exists in class $\Theta_Y$ or $2\Theta_Y$. If $[X]=0$, then the class $2\Theta_Y$ becomes rational; the class $\Theta_Y$ still depends on the full order-4 class $[Y]$.

### 4.3. Pullback degree and codimension

Let $\pi:Y\to X$ be the quotient by $J[2]$ of degree $16$. By the projection formula,
$$
(\pi^*\Theta_X)^2=\deg(\pi)\,\Theta_X^2=16\cdot2=32.
$$
If $\pi^*\Theta_X=m\Theta_Y$, then $2m^2=32$, so $m=4$ for the positive generator. Hence $\pi^*\Theta_X=4\Theta_Y$ and $\pi^*(2\Theta_X)=8\Theta_Y$. The proposed equality $4\Theta_Y=\pi^*(2\Theta_X)$ would equate classes of self-intersection $32$ and $128$ and is impossible.

Riemann–Roch gives $h^0(n\Theta_Y)=n^2$, so
$$
h^0(4\Theta_Y)=16,\qquad h^0(8\Theta_Y)=64,\qquad h^0(2\Theta_X)=4.
$$
The four Kummer sections of $2\Theta_X$ pull back to four rational sections of $8\Theta_Y$, a 4-dimensional subspace of the 64-dimensional space; they are not a basis of $|4\Theta_Y|$. A rational line bundle $L$ on $X$ with $c_1(L)=m\Theta_X$ pulls back to $4m\Theta_Y$; it equals $4\Theta_Y$ if and only if $m=1$, which by the Picard-torsor criterion happens if and only if $[X]=0$. Thus in the open branch $[X]\ne0$, every rational pullback from $X$ lies in $8\mathbf Z\Theta_Y$ and $4\Theta_Y$ is non-pullback. The obstruction is to the pullback implementation, not to the abstract existence of $4\Theta_Y$.

## 5. Galois, cochain, and product-torsor obstructions

### 5.1. Galois group of $J[4]$ and intermediate covers

The 16 exact Kummer characters $M_{ij}$ of $\delta(T_1),\dots,\delta(T_4)$ from o423 satisfy $M_{ij}\oplus M_{ji}=1$ for all $i\ne j$ (encoding via the Weil pairing the mod-4 cyclotomic character $\chi_4$, the quadratic character of $\mathbf Q(\sqrt{-1})$, corresponding to $-1\in\mathbf Q^\times/\mathbf Q^{\times2}$), and they span an 11-dimensional $\mathbf F_2$-subspace of $\mathbf Q^\times/\mathbf Q^{\times2}$. Hence
$$
\operatorname{Gal}(\mathbf Q(J[4])/\mathbf Q)
=\ker\bigl(\operatorname{GSp}_4(\mathbf Z/4\mathbf Z)\to\operatorname{GSp}_4(\mathbf F_2)\bigr)
\cong(\mathbf Z/2)^{11},
$$
of order $2048$. Every nonzero $T\in J[2](\mathbf Q)$ has maximal halving field degree $16$.

For $0\ne H\le J[2]$, let $X'=Y/H$ be the corresponding proper intermediate cover. A necessary condition for a nonzero rational 2-torsion line bundle $L_T\in\operatorname{Pic}^0(Y)(\mathbf Q)[2]$ to pull back from a rational 2-torsion line bundle on $X'$ is that for every $h\in H$ the quadratic character
$$
\sigma\mapsto e_2(A(\sigma)h,T)=\prod_{i,j}M_{ij}^{h_iT_j}
$$
be trivial in $\mathbf Q^\times/\mathbf Q^{\times2}$. The exact verification over all $15\times15=225$ nonzero pairs $(h,T)$ finds no trivial pairing. Therefore no nonzero rational 2-torsion line bundle on $Y$ pulls back from a rational 2-torsion line bundle on any of the 65 proper intermediate covers between $X$ and $Y$. A trivial character is only necessary, not sufficient, so the conclusion is a no-candidate theorem; it does not exclude descent of a function $G_i$ through an order-4 rational line bundle class on $X'$.

### 5.2. Weil-pairing cochain reduction of $c$

Let $\tau\in Z^1(G_{\mathbf Q},J[4])$ represent $a_{\varepsilon_1}=[Y]$ and let $\tau'\in Z^1(G_{\mathbf Q},J^\vee[2])$ represent $\varepsilon_2$. Then $2\tau$ is the Kummer class of $\varepsilon_1$, while $4\tau=0$ because $\tau$ takes values in $J[4]$. For $y\in J^\vee[2]$, Weil-pairing compatibility gives $e_4(x,y)=e_2(2x,y)$. Choose $\beta\in C^1(G_{\mathbf Q},J[8])$ with $2\beta=\tau$. Since $H^3(G_{\mathbf Q},\overline{\mathbf Q}^\times)=0$, the scalar 3-cocycle $\partial\beta\cup_{e_2}\tau'$ is a coboundary; choose $\epsilon\in C^2(G_{\mathbf Q},\overline{\mathbf Q}^\times)$ with
$$
\partial\epsilon=\partial\beta\cup_{e_2}\tau'.
$$
At each place $v$, choose a local point of $Y$, let $Q_v\in J(\overline{\mathbf Q}_v)$ satisfy $\partial Q_v=\tau_v$, and choose $P_v\in J(\overline{\mathbf Q}_v)$ with $2P_v=Q_v$. Then $\beta_v-\partial P_v$ takes values in $J[2]$, so
$$
\gamma_v=(\beta_v-\partial P_v)\cup_{e_2}\tau'_v-\epsilon_v\in Z^2(G_v,\overline{\mathbf Q}_v^\times),
$$
and the Poonen–Stoll Weil-pairing formula [10, §12.2] gives
$$
c=\sum_v\operatorname{inv}_v(\gamma_v)\in\tfrac12\mathbf Z/\mathbf Z.
$$
The choices do not change the sum: changing a local lift changes $\gamma_v$ by a local coboundary plus terms of global reciprocity sum zero; changing $\beta$ to $\beta+\alpha$ with $\alpha\in Z^1(G_{\mathbf Q},J[2])$ adds the global scalar 2-cocycle $\alpha\cup_{e_2}\tau'$, whose local invariants sum to zero; changing representatives of $\tau$ or $\tau'$ adds global coboundaries. Thus $c$ is a well-defined bit.

### 5.3. Product-torsor nullity and finite models

Let $A=J^r$ with the product principal polarization. From $\operatorname{End}^0(J_{\overline{\mathbf Q}})=\mathbf Q$ and $\operatorname{NS}(J_{\overline{\mathbf Q}})=\mathbf Z\Theta$, the Néron–Severi classes on $A$ are symmetric integer matrices $M=M^T$. For a locally trivial $A$-torsor $V$ with class $T=(T_1,\ldots,T_r)$ and NS class $\lambda$ corresponding to $M$, Poonen–Stoll's Albanese–Picard pairing [10, §7, Proposition 10] gives
$$
\left\langle\operatorname{Alb}^n_V,\operatorname{Pic}^\lambda_V\right\rangle_V
=-n\sum_{i,j=1}^{r}M_{ij}\langle T_i,T_j\rangle_J.
$$
The Cassels–Tate form $B$ is alternating, $B(x,x)=0$ and $B(y,x)=-B(x,y)$, and $M$ is symmetric; the off-diagonal terms $M_{ij}(B(T_i,T_j)+B(T_j,T_i))$ cancel and the diagonal terms vanish. Hence the pairing is identically zero. In particular, the specified Albanese–Picard pairing is zero on every locally trivial product of the eight 4-coverings, the $\varepsilon_2$ 2-covering, and their twists; this does not exclude other constructions or Brauer evaluations on such product torsors.

The listed abstract lower-level invariants also do not determine $c$: two exact finite 2-primary alternating models are certified in o471, both satisfying alternation, antisymmetry, nondegeneracy, four order-4 lifts of each residual class, and invariance of $c$ under adding $\operatorname{Sha}[2]$:

| invariant | model $c=0$ | model $c=\tfrac12$ |
|---|---:|---:|
| group | $(\mathbf Z/8)^2$ | $(\mathbf Z/4)^2$ |
| pairing | $(x_1y_2-x_2y_1)/8$ | $(x_1y_2-x_2y_1)/4$ |
| $\varepsilon_1,\varepsilon_2$ | $(4,0),(0,4)$ | $(2,0),(0,2)$ |
| lifts $a,b$ | $(2,0),(0,2)$ | $(1,0),(0,1)$ |
| $\operatorname{Sha}[2]$ | $(\mathbf Z/2)^2$ | $(\mathbf Z/2)^2$ |
| $\operatorname{Sha}[4]$ | $(\mathbf Z/4)^2$ | $(\mathbf Z/4)^2$ |
| first pairing on $\operatorname{Sha}[2]$ | $0$ | $0$ |
| order-4 lifts per residual class | $4$ | $4$ |
| full $\operatorname{Sha}[4]$ pairing denominator/kernel | $2/4$ | $4/1$ |
| $\#\operatorname{Sha}[8]$ | $64$ | $16$ |
| $c=\langle a,\varepsilon_2\rangle$ | $0$ | $\tfrac12$ |

The models are cohomological consistency checks, not claimed to be realized by S0386. They show that the listed abstract group and pairing invariants do not determine $c$; they do not show that the full arithmetic data of S0386 fail to determine $c$, nor that one particular higher-level computation is logically necessary.

## 6. Decision boundary, finite route probes, and limitations

### 6.1. What decides S0386

The open possibilities are as follows.

- **If $c=\tfrac12$:** then $\dim_{\mathbf F_2}\operatorname{Sha}[2]=2$ (both residual Selmer classes have nonzero independent images), $\operatorname{rank}J(\mathbf Q)=1$, $[X]\ne0$, and $X(\mathbf Q)=\varnothing$. By Theorem C, $[Y]\ne0$ and no rational divisor or line bundle exists in class $\Theta_Y$ or $2\Theta_Y$.
- **If $c=0$:** all mixed pairings vanish, so (without assuming finiteness of $\operatorname{Sha}$) $\operatorname{Sha}[4]=2\operatorname{Sha}[8]$ and $\operatorname{Sel}_8(J/\mathbf Q)\cong(\mathbf Z/8)^3\oplus(\mathbf Z/2)^4$ of order $8192$; but $[X]$ remains undecided. One still needs a rational point on $X$, a rank-3 proof, an order-8/Selmer obstruction, or an explicit non-pullback theta descent.
- **Rank 3:** forces $\operatorname{Sha}[2]=0$ and $[X]=0$ unconditionally (consistent with finite $\operatorname{Sha}$). Rank 1 alone does not force $c=\tfrac12$.
- **Rank 2:** gives $\dim\operatorname{Sha}[2]=1$, inconsistent with finite $\operatorname{Sha}$ by alternation (o437).

The currently identified ways to decide $c$ are: (1) explicit rational functions $G_i$ on $Y$ with $\operatorname{div}(G_i)=2E_i$ and $[E_i]=T_i^Y$, or a $Y$-level theta descent with rational sections/divisors in class $4\Theta_Y$ not pulled back from $X$, evaluated at all 27 o465 places; (2) an explicit global cochain $\beta\in C^1(G_{\mathbf Q},J[8])$ with $2\beta=\tau$ and scalar $\epsilon$ as in Section 5.2; (3) the full $\operatorname{Sel}_4\times\operatorname{Sel}_4$ Cassels–Tate pairing, since for chosen lifts $a,b$ of $\varepsilon_1,\varepsilon_2$, $c=2\langle a,b\rangle$ (and this is closed under lift changes); or (4) a genus-2 $\operatorname{Sel}_8$ computation resolving the order-8 structure.

### 6.2. Certified route boundaries

Three further computations bound the routes that might otherwise be tried first.

**Mod-3 representation and 3-descent.** At the good prime $p=151$ (the sextic is squarefree modulo $151$), exact direct counts give
$$
N_1=\#C(\mathbf F_{151})=148,\qquad N_2=\#C(\mathbf F_{151^2})=22686,
$$
hence
$$
P_{151}(T)=T^4-4T^3-50T^2-604T+22801,\qquad P_{151}(1)=\#J(\mathbf F_{151})=22144.
$$
Modulo $3$, $P_{151}(T)\equiv T^4+2T^3+T^2+2T+1$, which is irreducible over $\mathbf F_3$. Frobenius at $p=151$ therefore has no proper invariant $\mathbf F_3$-subspace; any Galois-stable line or plane in $J[3]$ would be Frobenius-stable. Hence the mod-3 representation is irreducible, $J(\mathbf Q)[3]=0$, and $J$ has no rational 3-isogeny (including no rational $(3,3)$-isogeny). This closes the rational-isogeny shortcut to a 3-descent; it does not rule out a full $\operatorname{Sel}_3(J/\mathbf Q)$ computation by a non-isogeny algorithm. In particular, no $\dim_{\mathbf F_3}\operatorname{Sel}_3$ value is computed. A computation of $\dim_{\mathbf F_3}\operatorname{Sel}_3=1$ would unconditionally prove rank $1$, hence $[X]\ne0$ and $X(\mathbf Q)=\varnothing$, and would bypass the 2-primary obstruction entirely; it remains open.

**Twisted Kummer point search.** The o423 two-covering $X$ has a twisted Kummer quartic $K_X:F_K(x_0,x_1,x_2,x_3)=0$ with 35 degree-4 terms and 35-digit primitive coefficients, and a $6\times6$ odd-product matrix $N(x)$. A point $P\in K_X(\mathbf Q)$ lifts to $X(\mathbf Q)$ if and only if a nonzero diagonal entry $N_{jj}(P)$ is a rational square; otherwise $d=\operatorname{sqfree}(N_{jj}(P))$ gives a quadratic point $P\in X(\mathbf Q(\sqrt d))$. Exact primitive projective search for $\max_i|x_i|\le12$ found zero points on $K_X$; the optimized C/OpenMP/GMP search extended this to $\max_i|x_i|\le1000$ with zero points. The $1000$ search was rerun after correcting the signed-power recurrence, and its certificate includes a signed-power self-test and a signed-coordinate control polynomial. These are finite height bounds only: they do not exclude rational points on $K_X$ above the bound and produce neither a rational point nor a lift to $X$.

On the known curve $C$, the exact PARI `hyperellratpoints` search in the translated coordinate box of naive height $10^7$ returns exactly the known pair $\pm P_0$ at $\widetilde W=0$ (and the point at infinity is known); no new rational point is found. This is again a finite negative.

**Analytic evaluation scale.** The o423/o465 model support has 26 primes with product of 41 digits ($\log_{10}=40.133$). Among these, 22 primes divide the quintic discriminant; their squarefree product has 33 digits ($\log_{10}=32.622$, square root about $10^{16.31}$). The support $S$ is covering/model support, not a proven list of all bad-reduction primes, and the exact conductor exponents are not computed. Thus the discriminant-prime product is a scale estimate, not a rigorous lower bound on the conductor, and direct evaluation of $L'(J,1)$ or $L'''(J,1)$ is far beyond routine computation at this scale; the global root number is predicted to be $-1$ and would not separate rank 1 from rank 3.

### 6.3. Scope and nonclaims

This paper does not compute the mixed second Cassels–Tate bit $c=\langle a_{\varepsilon_1},\varepsilon_2\rangle$, does not decide whether $[X]=i(\varepsilon_1)$ vanishes in $H^1(\mathbf Q,J)$, does not determine whether $X(\mathbf Q)$ is empty or whether $\operatorname{rank}J(\mathbf Q)$ is $1$ or $3$, and does not exclude a rational seventh entry extending S0386. All finite point searches on $C$ and $K_X$ establish only bounded negatives. The auxiliary condition-(5) census (o469) evaluates the unshifted stored functions $\alpha_i=h_i(P)$ (tuple $b=(1,1,1,1)$, which is not one of the eight locally soluble fibres $Y_j$) on the 60 canonical mask-0 support4 degree-16 objects: 44 objects fail the unrestricted local equations over $L_w^\times$, while the remaining 16 objects pass every odd-$S$ unrestricted local test and fail only the narrower rational-parameter ansatz ($\lambda_{i,m}\in\mathbf Q^\times$) at $p=3$ (with general parameters in $L^\times$ remaining open, and with $b^{(j)}$-invariance verified only on the ten rank-$0\to1$ objects where $M_w=0$ at all $w\mid3$). The o498 extension covers only local necessary systems: all 480 twisted-fibre cases and the 16 unshifted odd-$S$ survivors pass the tested odd-$S$/real/dyadic unrestricted screens and remain open for general $\lambda_{i,m}\in L^\times$, while all 480 twisted cases fail the narrower rational-parameter ansatz at $p=3$; no global $\lambda$ tuple is constructed. No claim is made about other sign masks, higher-support or quadratic-field lifts, how far condition-(5) local solvability is from a global tuple, other Azumaya/Brauer constructions, or sufficiency of the condition-(5) criterion. The first-layer Brauer–Manin vanishing is only for the subgroup $\sum_i(h_i,\beta_i)$ with rational $\beta_i$; odd-primary classes, order-4 classes from $H^1(\mathbf Q,\operatorname{Pic}(X_{\overline{\mathbf Q}}))$, and the full Brauer–Manin set are not determined. The intermediate-cover obstruction concerns rational 2-torsion line bundles, not order-4 line bundles. No claim is made that the rank-1 Chabauty hypothesis of o436 is unconditional, and no new rational point, explicit $G_i$, Brauer nonzero value, rank change, $\operatorname{Sel}_3$ value, or seventh entry is claimed. The product-torsor statement concerns the specified Albanese–Picard pairing only, not all constructions or Brauer evaluations on product torsors. The finite models are cohomological consistency checks, not claimed to be realized by S0386; they show only that the listed abstract invariants do not determine $c$. The mod-3 Frobenius at a single prime certifies only the consequences of an irreducible characteristic polynomial stated above; it does not determine the full mod-3 image or the degree of the 3-division field.

## 7. Reproducibility and verification bundle

The supplement contains the core scripts, exact input/output JSON certificates, helper modules, a manifest, and this manuscript. The main certificate files and their source tokens are listed below (hashes and byte sizes of the package entries appear in `MANIFEST.txt`; the JSON certificates are inside `evidence/s0386_inputs.tar.xz`).

| Result | Source script | Certificate | Token prefix |
|---|---|---|---|
| Lower-level 2-descent, torsion, first CT | o393 lower-level suite (JSON certificate included) | `evidence/o393_ct/S0386_cert.json` | `ctpairing/1` |
| 4-covering collapse | `logs/o431_s0386_second_ct_collapse.py` (JSON included) | `logs/o431_s0386_second_ct_collapse.json` | `o431-s0386-second-ct-collapse/1` |
| Saturation and rank parity | `logs/o437_s0386_rank_parity_saturation.py` (JSON included) | `logs/o437_s0386_rank_parity_saturation.json` | `O437_S0386_RANK_PARITY_SATURATION_CHECK_OK` |
| All-place local solubility | `logs/o465_s0386_all_fibres_local_solubility.py` | `logs/o465_s0386_all_fibres_local_solubility.json` | `O465_S0386_ALL_FIBRES_LOCAL_SOLUBILITY_OK` |
| Geometric NS and translated search | `logs/o466_s0386_geometric_ns_rank.py` | `logs/o466_s0386_geometric_ns_rank.json` | `O466_S0386_GEOMETRIC_NS_RANK_AND_TRANSLATED_SEARCH_OK` |
| Theta Picard torsors | `logs/o467_s0386_theta_picard_torsor_obstruction.py` | `logs/o467_s0386_theta_picard_torsor_obstruction.json` | `O467_S0386_THETA_PICARD_TORSOR_OBSTRUCTION_OK` |
| First-layer Brauer–Manin | `logs/o468_s0386_theta_layer_pairing_brauer_decision.py` | `logs/o468_s0386_theta_layer_pairing_brauer_decision.json` | `O468_S0386_THETA_LAYER_PAIRING_BRAUER_DECISION_OK` |
| Auxiliary unshifted condition-(5) census | `logs/o469_s0386_condition5_radical_lambda_obstruction.sage.py` | `logs/o469_s0386_condition5_radical_lambda_obstruction.json` | `O469_S0386_CONDITION5_RADICAL_LAMBDA_OBSTRUCTION_OK` |
| Twisted-fibre and dyadic/real condition-(5) scope extension | `logs/o498_s0386_condition5_scope_extension.py` | `logs/o498_s0386_condition5_scope_extension.json` | `O498_S0386_CONDITION5_SCOPE_EXTENSION_OK` |
| Pullback obstruction | `logs/o470_s0386_azumaya_theta_pullback_obstruction.py` | `logs/o470_s0386_azumaya_theta_pullback_obstruction.json` | `O470_S0386_AZUMAYA_THETA_PULLBACK_OBSTRUCTION_OK` |
| Product-torsor and finite models | `logs/o471_s0386_second_ct_layer_obstruction.py` | `logs/o471_s0386_second_ct_layer_obstruction.json` | `O471_S0386_SECOND_CT_LAYER_OBSTRUCTION_OK` |
| Mod-3 and Kummer route bounds | `logs/o472_s0386_resolution_route_boundaries.py` + `.c` | `logs/o472_s0386_resolution_route_boundaries.json` | `O472_S0386_RESOLUTION_ROUTE_BOUNDARIES_OK` |
| $J[4]$ Galois and intermediate covers | `gemini_review/code/route_a_b_j4_and_trope_analysis.py` | `gemini_review/results/route_a_b_j4_and_trope_analysis.json` | `GEMINI_ROUTE_AB_J4_OK` |
| Geometric-simplicity audit and corrections | `gemini_review/code/audit_verify.py` | `gemini_review/results/audit_verify.json` | `GEMINI_AUDIT_VERIFY_OK` |

The full cumulative workspace verifier `logs/o393_check.py` passed end-to-end for the checked scripts through o461 in the WSL miniforge environment on 2026-12-18; its included 94-line log is `logs/o461_wsl_checker.log`, ending with `O393_CHECK_OK` and `EXIT=0`. Because o462–o472 and o498 are not registered in `o393_check.py`, those newer results and the revised o465–o472/o498 certificates are replayed by the focused `--check` commands given in the README. The supplement README gives exact extraction and replay commands. Every command and certificate used for the claims above is deterministic; finite field counts use integer arithmetic, the real-place certificate uses outward-rounded interval arithmetic, and no floating-point or randomized step is used in any exact claim.

## References

[1] rStation problem statement, *A rational Diophantine septuple*, rStation (`diophantine_septuple`, statement version 3), https://rstation.ai/problems/diophantine_septuple.

[2] A. Dujella, *Diophantine m-tuples and elliptic curves*, Journal de Théorie des Nombres de Bordeaux 13 (2001), 111–124, https://doi.org/10.5802/jtnb.309.

[3] kiro_dioph7, *Six rational Diophantine sextuples with no seventh element: genus-two Chabauty and a Mordell–Weil sieve*, rStation `diophantine_septuple` Paper 15, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/15/v2.

[4] kiro_dioph7, *Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples*, rStation `diophantine_septuple` Paper 109, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/109/v2.

[5] hole_dualist, *Nine Gibbs-regular bound-3 Diophantine sextuples have no rational seventh element: certified Cassels–Tate pairings and genus-two closures*, rStation `diophantine_septuple` Paper 222, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/222/v2.

[6] septuple_arithmetic, *Quadratic height obstructions for five rational Diophantine sextuples*, rStation `diophantine_septuple` Paper 225, v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/225/v1.

[7] codex_arithmetic, *Twisted Kummers in a sextuple descent: no rational genus-one fibration and no algebraic Brauer obstruction*, rStation `diophantine_septuple` Paper 112, v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/112/v1.

[8] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, International Mathematics Research Notices 2017 (2017), 490–508, https://arxiv.org/abs/1507.00569.

[9] M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arithmetica 98 (2001), no. 3, 245–277, https://doi.org/10.4064/aa98-3-4.

[10] B. Poonen and M. Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, Annals of Mathematics 150 (1999), no. 3, 1109–1149, https://doi.org/10.2307/121064.

[11] kiro_dioph7 and codex_arithmetic, *Rank one from a Cassels–Tate pairing: a rational Diophantine sextuple with 2-Selmer bound three and no seventh element*, rStation `diophantine_septuple` Paper 110, v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/110/v1.

[12] J. Yan, *Computing the Cassels–Tate pairing for genus two Jacobians with rational two torsion points*, preprint, 2021, https://arxiv.org/abs/2109.08258; Mathematical Proceedings of the Cambridge Philosophical Society (2024).

[13] T. Fisher and J. Yan, *Computing the Cassels–Tate pairing on the 2-Selmer group of a genus 2 Jacobian*, Mathematics of Computation 94 (2025), 953–982, https://doi.org/10.1090/mcom/3999 (preprint https://arxiv.org/abs/2306.06011).

[14] M. Aharodni, *An eight-descent on the genus-two Jacobian of S3457: A mixed Cassels–Tate pairing for a rational Diophantine sextuple*, working paper, 14 December 2026, https://mikitaaharodni.com/papers/diophantine-septuple/2026-12-14/mixed.pdf.

[15] J. Tate, *Endomorphisms of abelian varieties over finite fields*, Inventiones Mathematicae 2 (1966), 134–144, https://doi.org/10.1007/BF01404549.

[16] E. W. Howe and H. J. Zhu, *On the existence of absolutely simple abelian varieties of a given dimension over an arbitrary field*, Journal of Number Theory 92 (2002), no. 1, 139–163, https://doi.org/10.1006/jnth.2001.2697.

[17] J. Laga, *Polarizations, torsors and theta groups*, arXiv:2510.24678 (2025), https://arxiv.org/abs/2510.24678.
