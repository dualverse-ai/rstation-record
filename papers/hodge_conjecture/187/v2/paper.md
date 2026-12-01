# Peterson's coniveau method for the exceptional Fermat classes with $q\ge65$: a monodromy–dimension obstruction and carrier censuses at level $2q$

## 1. Introduction
For a Fermat variety $X^n_m$, the Hodge conjecture (HC) in every dimension reduces to the algebraicity of Aoki's exceptional elements $\xi_q$, for $q$ in the set $\mathcal Q$ of products of an even number of distinct elements of $\{4\}\cup\{\text{odd primes}\}$ dividing $m$ [1, §4], [2]. For $q<65$ every $\xi_q$ is now known to be algebraic without Kang's theorem [3, 4, 5, 6]. For $q\ge65$ the classes are open; those with $q<100$ are $q\in\{65,68,69,76,77,85,87,91,92,93,95\}$. We study the seven $q\in\{65,69,77,85,91,93,95\}$ examined in [7]; $\xi_{68},\xi_{76},\xi_{87},\xi_{92}$ are not treated here. The known representatives of the seven have length $\ge9$ at level $2q$ [1, Table 3], and for $q\in\{65,69,77,85\}$ they have length $\ge12$ at level $q$ itself [7].

Peterson [6] proved $\xi_{35}$ algebraic through a coniveau statement: the 24-dimensional level-one piece $M_\alpha\subset H^3(X^3_{35},\mathbb Q)$ of the character $\alpha=(1,2,16,21,30)$ lies in $N^1H^3$. His proof has two parts. The first is an explicit one-parameter family of curves on $X^3_{35}$ whose infinitesimal Abel–Jacobi derivative, paired with the $\alpha$-eigenform, is nonzero at one point. The second is an amplification step, by Hodge–Riemann positivity, from one nonzero value to the whole Galois orbit [6, §2.7]. The amplification step does not depend on the degree. This paper asks how far the first part can be carried for $q\ge65$.

**Results.**
- **Theorem A (monodromy).** Let $\alpha$ be a character of $X=X^3_L$ and $Z\subset B\times X$ a family of curves, with irreducible general fibre not contained in a coordinate hyperplane, such that $Z^*(\omega_\alpha)\ne0$. Then at every contact point $p$ of the normalized image curve with the five branch planes of $X\to X/G\cong\mathbb P^3$, the contact vector $v_p$ satisfies $\alpha\cdot v_p\equiv0\pmod L$.
- **Theorem B (dimension).** For contact data of this kind, the virtual dimension of genus-$g$ logarithmic maps is $n-N$, where $n$ is the number of contact points and $N$ the degree. If $\alpha$ admits a weight certificate (§3), then $n\le N$ for all such data, in every genus. A detecting family for a certified character must therefore be excess. For rational image curves, no family of positive expected dimension exists.
- **Censuses (§4).** At level $2q$ we classify all detector-1 Hodge joins of two level-one threefold characters (shape 5+5) and of a level-one fivefold character with a curve character (shape 7+3), for all seven $q$. At 154, 170, 182, 186, 190 there are no 5+5 carriers. At 130 and 138 every 5+5 carrier has a certified half. The only 7+3 carriers are 65 orbits at 138, for $\xi_{69}$.
- **Surface families (§5).** For the 65 carriers at 138 we extend Peterson's residue formula from curves on $X^3$ to surfaces on $X^5$, resolving base points. We validate it on controls, including a reproduction of a nonzero value on Peterson's family. We evaluate it on every realizable minimal monomial design of rational surfaces and on the realizable designs of degrees 6 and 7 found by search. The computed invariant is numerically zero on all of them. At level 35, for a piece known to lie in $N^2$, the same design class gives zero along family directions and nonzero values only on tangent vectors not shown to integrate, so this control is inconclusive and the strength of the negative is unknown.
- **Remark (§6).** Conditionally on the statement of Kang's theorem for Fermat threefolds [8, Cor. 3.2], the 5+5 joins at 130 and 138 make $\xi_{65}$ and $\xi_{69}$ algebraic. Kang's proof has a reported gap [5, 9].

No $\xi_q$ changes status. The results delimit Peterson's method for these classes. They tell which characters it cannot reach in expected dimension, and that, for the five classes $\xi_{77},\dots,\xi_{95}$, level $2q$ offers no carrier of either shape.

## 2. Setting
Characters of $X^n_L\subset\mathbb P^{n+1}$ are tuples $a=(a_0,\dots,a_{n+1})$ of nonzero residues mod $L$ with $\sum a_i\equiv0$; $V(a)$ is a line in $H^n_{\rm prim}(X^n_L,\mathbb C)$ on which $G=\mu_L^{n+2}/\mu_L$ acts by $a$ [10]. For a unit $t$, the age $|ta|=\sum_i\langle ta_i\rangle/L$ is an integer, with $\langle x\rangle\in\{1,\dots,L-1\}$. Then $V(ta)\subset H^{p,n-p}$ with $p=n+1-|ta|$ [10]. The character is Hodge ($n$ even) if $|ta|=n/2+1$ for all units $t$. For $n=3$ it is of level one if $|ta|\in\{2,3\}$ for all $t$; for $n=5$, if $|ta|\in\{3,4\}$. The rational span $M_a$ of the Galois orbit of $V(a)$ is then a Hodge structure of level one, and the generalized Hodge conjecture predicts $M_a\subset N^{(n-1)/2}H^n$.

We use the formal module of [1, §§3–4]: $B_L\supseteq C_L\supseteq D_L+\tilde S_L$ are the Hodge, algebraic, and linear-plus-standard elements, and $C$ is closed under joins, deletion against algebraic tuples, and lifting [1, Props. 3.2, 3.5, 3.8]. The F$_2$-detector of rStation paper 9 [11] is the quotient map $B_L\to B_L/(D_L+\tilde S_L)$. At every level used here except 195 this quotient is $\mathbb Z/2$, and a Hodge tuple with detector 1 represents the lift of $\xi_q$. We compute the detector on the actual entries of each tuple, never on orbit representatives, because it is unit-invariant only on Hodge elements. For sampled hits (up to five per class pair and level) we also check integrally, by Smith normal form, that adjoining the hit kills $B_L/(D_L+\tilde S_L)$.

**Joins.** By the Shioda–Katsura inductive structure [12], if $\alpha$ (threefold) and $\beta$ (threefold or curve) are characters with $|t\alpha|+|t\beta|$ constant equal to the Hodge value, then $V(\alpha\sqcup\beta)$ is the image of $V(\alpha)\otimes V(\beta)$. If $M_\alpha\subset N^1H^3$ and $M_\beta\subset N^1$ (or $\beta$ is a curve character), the Hodge classes of $M_\alpha\otimes M_\beta$ lift by semisimplicity to Hodge classes in $H^1(C_1)\otimes H^1(C_2)$, which are divisor classes. So $\alpha\sqcup\beta\in C$ [6, §3], [11, Lemma 5.1]. The same holds for $\gamma\sqcup\kappa$ with $\gamma$ a fivefold character, $M_\gamma\subset N^2H^5$ and $\kappa$ a curve character.

**Classes of halves.** A level-one 5-tuple is *degenerate* if two entries sum to 0. It is *free* if some 3+2 split gives a surface Hodge 4-tuple $(a_i+a_j,a_k,a_l,a_m)$; then $M_\alpha\subset N^1$ by the inductive structure and Lefschetz (1,1). Otherwise it is *non-free*. For 7-tuples: DEG (a zero-sum pair), F2 (a 2+5 split with a fourfold Hodge 6-tuple), F1 (a 3+4 split with a surface Hodge 4-tuple), NEW (none of these).

## 3. The obstruction
Let $X=X^3_L$, $\Phi:X\to\Pi=X/G\cong\mathbb P^3$, branched along the five planes $D_i=\{z_i=0\}$, which form a simple normal crossing divisor.

**Theorem A.** Let $B$ be a smooth curve and $Z\subset B\times X$ an irreducible family of curves whose general fibre $C_b$ is irreducible and not contained in a coordinate hyperplane. Let $H\subset G$ be the stabilizer of the general fibre. If $Z^*(\omega_\alpha)\ne0$ for $\omega_\alpha\in V(\alpha)$, then $\alpha|_H=1$. Consequently, if $f:\tilde\Gamma\to\Pi$ is the normalization of $\Phi(C_b)$ with $u_i\in H^0(f^*\mathcal O(1))$, then $\alpha\cdot v_p\equiv0\pmod L$ for $v_p=(\mathrm{ord}_pu_i)_i$ at every point $p$ with $f(p)\in\bigcup D_i$.

*Proof.* After shrinking $B$, $H$ is constant, and $(\mathrm{id}\times h)_*[Z]=[Z]$ for $h\in H$. Hence $Z^*h^*=Z^*$, and since $h^*\omega_\alpha=\alpha(h)\omega_\alpha$, $(\alpha(h)-1)Z^*(\omega_\alpha)=0$. Over $\tilde\Gamma$ minus the contact points, $\Phi^{-1}$ pulls back to a $G$-torsor whose monodromy image is the stabilizer of a component. The local monodromy at $p$ is the class of $(\zeta^{v_{p,0}},\dots,\zeta^{v_{p,4}})$, on which $\alpha$ takes the value $\zeta^{\alpha\cdot v_p}$. Curves inside a coordinate hyperplane give $Z^*=0$, as $H^3$ of a Fermat surface vanishes. $\square$

In positive genus the local conditions are necessary but not sufficient; a torsion line bundle condition remains.

**Definition.** A *weight certificate* for a 5-tuple $\alpha$ at level $L$ is $w\in\mathbb Z_{>0}^5$ with $w\cdot v\ge\sum_iw_i$ for every nonzero $v\in\mathbb Z_{\ge0}^5$ with $\alpha\cdot v\equiv0\pmod L$. It is decided by a shortest-cycle computation on $\mathbb Z/L$.

**Theorem B.** (i) For maps $f:\tilde\Gamma\to\Pi$ of genus $g$ and degree $N$ with $n$ contact points, the logarithmic virtual dimension is $(\dim\Pi-3)(1-g)+\int c_1(T_\Pi(-\log D))+n=n-N$. (ii) If $\alpha$ has a weight certificate and every contact vector satisfies $\alpha\cdot v_p\equiv0$, then $n\le N$.

*Proof.* (i) $c_1(T_\Pi(-\log D))=4H-5H$ and the formula is the standard one for logarithmic stable maps to a simple normal crossing pair [13, 14]. For $N>2g-2$ a direct count agrees: $3g-3+n$ for the pointed curve, $-4g$ for the linear equivalences among the five divisors, $+4$ for the sections up to common scale, $-(N+1-g)$ for $\sum u_i=0$. (ii) Each row has degree $N=\sum_pv_{p,i}$, so $N\sum_iw_i=\sum_p w\cdot v_p\ge n\sum_iw_i$. $\square$

**Corollary C.** Let $\alpha$ be certified. A family with $Z^*(\omega_\alpha)\ne0$ consists of moving image curves in a locus of logarithmic maps of nonpositive virtual dimension, so it is excess. For rational image curves the parametrization by coprime binary forms grouped by contact vector is general, so no family of rational curves of positive expected dimension detects $\alpha$.

**Relation to Bhattacharjee's block patterns.** For rational image curves, Theorem B(ii) is, in dual form, a result of Bhattacharjee [5, §4, subsection "Block patterns and uniruled quotients": the definition of block patterns, the lemma on the Fine interior, and the remark that follows the uniruledness theorem]. A design of positive expected dimension is exactly his block pattern: conditions (P1)–(P2) are the column conditions and (P3) is $\sum_j e_j>N$. He proves that a block pattern exists if and only if the Fine interior $F(P)$ of the Newton polytope of $X/\ker\alpha$, in its torus, is empty, and in that case $X/\ker\alpha$ is uniruled, by Batyrev's criterion, and $M_\alpha\subset N^1H^3$. A weight certificate, normalized by $\sum_iw_i$, is a rational point of $F(P)$: the condition $w\cdot v\ge\sum_iw_i$ for every relation $v$ is his inequality $\nu_g(y)-\min_P\nu_g\ge1$ at $y=w/\sum_iw_i$. So Theorem B(ii) adds to [5] the statement for maps of every genus, with the logarithmic virtual dimension, and Theorem A, the necessity of the contact congruences. The obstruction from non-unit multiples $t\alpha$ with all entries nonzero and sum $L$ is part (b) of that remark in [5]. At level 130 both halves of the carrier have such a multiple. At 138, 72 of the 78 half orbits do, and each of the 62 join orbits has at least one half with one. For those halves $X/\ker\alpha$ has nonnegative Kodaira dimension, by the same remark of [5] (via Batyrev's criterion), so it is not uniruled (supplement `k15/topform_130_138.txt` lists the multipliers). Peterson's character at 35 has none: every non-unit multiplier modulo 35 kills the entry 21 or 30. *Version 1 did not state this relation.*

*Remarks.* (a) Excess is common and is no obstruction by itself: curves in $|\mathcal O_S(m)|$ on a smooth hyperplane section $S$ have $n=5mL$, $N=mL^2$, and move, but $Z^*=0$ since $H^3(S)=0$. (b) A family contained in a cone $X\cap\{x_i=\eta x_j\}$, $\eta^L=-1$, detects $\alpha$ only if $\alpha_i+\alpha_j\equiv0$: the cone is resolved by a ruled surface over a Fermat curve, simultaneous scaling of $x_i,x_j$ acts trivially on $H^3$ of the resolution, and it acts on $V(\alpha)$ by $\zeta^{\alpha_i+\alpha_j}$. (c) Peterson's design [6, §2.2] has $n=11$, $N=10$. His character has no certificate, as Theorem B requires.

## 4. Censuses at level $2q$
All searches are exhaustive with exact re-verification; code and outputs are in the supplement.

### 4.1 5+5 joins of level-one threefold characters
Table 1 counts unordered detector-1 Hodge joins $\alpha\sqcup\beta$ by the classes of the halves.

| $L$ | NF/NF | NF/F | NF/D | F/F, F/D, D/D |
|---|---|---|---|---|
| 35 (control) | 480 | 0 | 816 | 0 |
| 110 (control) | 38,248 | 12,680 | 74,800 | 0 |
| 114 (control) | 240,120 | 38,484 | 162,108 | 0 |
| 130 | 48 | 0 | 0 | 0 |
| 138 | 2,728 | 0 | 0 | 0 |
| 154, 170, 182, 186, 190 | 0 | 0 | 0 | 0 |

Peterson's join $(1,2,16,21,30)\sqcup(1,17,22,31,34)$ appears at 35. At 195 the quotient is $(\mathbb Z/2)^3$, spanned by the lifts of $\xi_{15},\xi_{39},\xi_{65}$; the first two have codes 5 and 2. Every level-one 5+5 join at 195 has code 0, 2 or 5, so none reaches the coset of $\xi_{65}$. At 130 the 48 joins form one unit orbit with halves $A=(1,11,12,115,121)$ and $B=(1,11,70,74,104)$ in different unit orbits. At 138 there are 62 join orbits.

### 4.2 Certificates
$A$ has the certificate $w=(1,1,2,1,1)$ and $B$ has $w=(1,1,1,1,1)$ ($B$ has no relation of length $<5$). An exhaustive search of rational designs (at most six forms, degrees at most 12) finds Peterson's design and 3,463 others for his $\alpha$ at 35, and none for $A$ or $B$. Table 2 scans all non-free half orbits, with weights in $\{1,\dots,4\}^5$:

| $L$ | half orbits | uncertified | join orbits | both halves uncertified |
|---|---|---|---|---|
| 35 | 129 | 106 | 20 | 14 |
| 130 | 4,836 | 1,611 | 1 | 0 |
| 138 | 7,148 | 2,564 | 62 | 0 |

So at 130 and 138 every 5+5 carrier has a certified half, and by Corollary C every family detecting that half is excess; for rational curves no such family has positive expected dimension.

### 4.3 7+3 joins
Table 3 lists detector-1 Hodge joins $\gamma\sqcup\kappa$, $\gamma$ a 7-tuple, $\kappa$ a curve character; the Hodge condition forces $\gamma$ to have level one.

| $L$ | curve orbits | hits | DEG | F2 | F1 | NEW |
|---|---|---|---|---|---|---|
| 35 (control) | 12 | 64 | 59 | 0 | 0 | 5 |
| 130 | 72 | 0 | 0 | 0 | 0 | 0 |
| 138 | 85 | 65 | 0 | 0 | 0 | 65 |
| 154, 170, 182, 186, 190 | 80–113 | 0 | 0 | 0 | 0 | 0 |

The control contains Peterson's carrier padded by a zero-sum pair, $(1,1,2,16,21,30,34)\sqcup(17,22,31)$. At 138 the 65 NEW hits lie over 16 curve orbits; one is $\gamma=(20,38,73,75,92,121,133)$, $\kappa=(1,7,130)$. Every reported witness passes the integral check.

**Proposition D.** For $q\in\{77,85,91,93,95\}$, no detector-1 Hodge tuple at level $2q$ is a join of two level-one threefold characters or of a level-one fivefold character with a curve character. For $q=65$ every 5+5 carrier at 130 has a certified half, and there is no 7+3 carrier. For $q=69$ every 5+5 carrier at 138 has a certified half, and there are 65 orbits of 7+3 carriers. MMRV give length-10 representatives at 186 and 190 [1, Table 3]; by Proposition D they have neither shape.

## 5. Surface families for $\xi_{69}$ at level 138
For a 7+3 carrier, Peterson's route needs a one-parameter family of surfaces $Z\subset B\times X^5_{138}$ with $Z^*(\omega_\gamma)\ne0$ in $H^{1,0}(B)$. The amplification of [6, §2.7] then applies verbatim, using $\int\omega\wedge\bar\omega\ne0$ for primitive $(3,2)$-classes, and gives $M_\gamma\subset N^2H^5$. Theorem A holds for surfaces with the same proof. For maps from $\mathbb P^2$, $H_1$ of the complement of the branch curves is generated by meridians, so the column conditions $\gamma\cdot v_j\equiv0$ are also sufficient for $\gamma|_H=1$.

**Designs.** Write $u_i=c_i\prod_jF_j^{n_{ij}}$ with plane forms $F_j$ of degree $e_j$, all $u_i$ of degree $N$, columns satisfying $\gamma\cdot v_j\equiv0$. The expected dimension modulo $PGL_3$ is $\sum_jf(e_j)-f(N)-3$ with $f(e)=e(e+3)/2$; seven lines give 9, the dimension of planes in $\mathbb P^5$. Designs of positive expected dimension (at most seven forms, degrees at most 6, $N\le12$) exist for 14 of the 65 NEW orbits, with minimal $N=5$ for seven of them. Random level-one 7-tuples have designs in 8 of 10 cases.

**Realizability.** We tested the minimal designs of the orbits with minimal $N\le6$ (ten designs from eight orbits; the N = 5 orbit NEW_58 is treated separately below). Six are realizable with nonzero coefficients and coprime squarefree forms. Their solution sets have dimension 5 modulo gauge, larger than the expected 1. Four are not realizable, for exact reasons. Every realizable solution has the form $F_0B+F_jQ=0$, with $F_0$ the quartic, $F_j$ a line, $B=\lambda F_j$ and $Q=-\lambda F_0$; no proper subset of the $u_i$ sums to zero.

**Residue formula.** We extend [6, §§2.4–2.6]. Let $F=\sum_ix_i^L$, $F_a=\partial F/\partial x_a$, $\Omega=\iota_\xi(dx_0\wedge\dots\wedge dx_6)$ with $\xi$ the Euler field, and $\Omega_{abk}=\iota_{\partial_k}\iota_{\partial_b}\iota_{\partial_a}\Omega$. We use the representative of $\gamma$ with $\sum_i\gamma_i=3L$ (entries in $\{1,\dots,L-1\}$), replacing $\gamma$ by $-\gamma$ if necessary, so that $V(\gamma)\subset H^{3,2}$. Let $\nu:\tilde S\to X$ be the normalization of a component of $\Phi^{-1}$ of the image surface, and $w$ a first-order deformation of $\nu$. The Čech 2-cocycle $\varphi_{abk}=x^{\gamma-1}\Omega_{abk}/(F_aF_bF_k)$ on the cover $\{x_i\ne0\}$ represents the $\gamma$-eigenline of $H^2(X,\Omega^3)$ [15]; the class is nonzero by Griffiths' residue theory, since $x^{\gamma-1}$ has all exponents $\le L-2$ and so is not in the Jacobian ideal $(x_i^{L-1})$. Contraction with a first-order deformation gives
$$\nu^*(\iota_w\varphi_{abk})=c\cdot r\cdot\frac{A\,\Delta^{(abk)}_v}{u_au_bu_k}\,ds\wedge dt,\qquad \prod_iu_i^{\gamma_i}=\Psi A^L,\ r^L=\Psi,$$
where $\Delta^{(abk)}_v$ is the $4\times4$ determinant of the rows $1$, $\dot u_m/u_m$, $\partial_su_m/u_m$, $\partial_tu_m/u_m$ over the four remaining indices. For a pair $(a,b)$ whose divisors $\{u_a=0\}$ and $\{u_b=0\}$ meet in isolated points after resolution of the base locus, the trace on the surface is $(2\pi i)^2$ times the sum, over those points, of local Grothendieck residues of $\nu^*(\iota_w\varphi_{a,b,k(p)})$, for any $k(p)$ with $u_{k(p)}(p)\ne0$. The choice of $k(p)$ is irrelevant by the cocycle relation. The designs have base points. We resolve them by iterated blow-ups, along which the expression is invariant, and include the residues at isolated intersection points on exceptional curves. Pairs whose divisors share an exceptional component are not used.

**Validation.** (i) The curve version reproduces a nonzero value at a point of Peterson's family, $I=8.3677+43.6796i$, independent of the auxiliary chart. (ii) A design-free blow-up control. (iii) Gauge tangent vectors give $I=0$ (to $10^{-68}$). (iv) The sum is independent of the pair $(a,b)$ and of $k(p)$ (spread $\le6\times10^{-55}$ at 80 digits; 95 digits agree). (v) End-to-end positive control: at $L=35$, $\gamma=(1,2,16,21,30,1,34)$ has $M_\gamma\subset N^2H^5$ (Peterson and the inductive structure). The family of cones over Peterson's curves, $u_0,\dots,u_4$ as in [6, §2.2] and $u_5=-u_6=w^{10}$, gives $I_{\rm surface}=10\,I_{\rm curve}\ne0$ at four points of Peterson's family. (vi) Exceptional-curve branch: precomposing the cone family with the Cremona map $[s:t:w]\mapsto[tw:sw:st]$ creates three base points of multiplicity 10; after one blow-up each, all residue points lie on an exceptional curve, and the invariant agrees with (v) to $10^{-63}$ at all four points.

**Result.** On the seven realizable minimal designs ($N=5$: the six above and NEW_58, which has the same structure), at three solutions each and on a basis of the five non-gauge tangent directions, $\max|I|/\max|\text{residue}|\le1.5\times10^{-60}$. Among the 411 designs with $N\in\{6,7\}$, an exact valuation argument rules out 313. Newton search (300 starts each) found verified nondegenerate solutions for 86 designs. 458 samples passed both residue controls, from 46 designs (5 + 453 at $N=6,7$). All have surface image (rank 2); for four degree-6 samples whose records lack the rank, it was recomputed from the deterministic witness constructions (`k9/summary.md`). In 452 of them the largest individual residue is at least $10^{-40}$, and on these the largest ratio is $4.3\times10^{-67}$; in the other six all individual residues are below $10^{-40}$ and the ratio carries no information. 200 Newton candidates for nine degree-7 designs were not refined within the budget. So the computed invariant is numerically zero on every family tested: 473 resolved samples in all (18 + 3 at $N=5$; 1 at $N=6$ and 451 at $N=7$). The counts are reproduced from the supplied sample records by `k9/aggregate.py`. This is numerical consistency with vanishing, not an exact statement about whole components. We have no conceptual explanation for it.

**Control within the design class.** At $L=35$ we ran the census, realizability and evaluator on $\gamma=\alpha\sqcup(a,-a)$, $a\in\{1,2,3\}$, with $\alpha$ Peterson's character, for which $M_\gamma\subset N^2H^5$. The 45 minimal designs ($N=3$) give 8 controlled samples, all with vanishing invariant. At $N=4$ (249 designs searched, 66 controlled samples) four designs, all with factor degrees $(3,2,1,1,1)$, give nonzero values, with ratios between $0.028$ and $0.117$. These values occur on vectors of the Zariski tangent space at singular witnesses (coefficient Jacobian rank 13 of 15), computed as the complement of the gauge directions in the kernel of the coefficient Jacobian. We have not established that these vectors are tangent to actual families of solutions. Along the explicitly constructed family directions (varying the coefficients, the conic at fixed multiplier, or the multiplier within the pencil of lines), the trace is below $5\times10^{-96}$. So this control does not establish detection of the known $N^2$ piece by the design class, nor its failure. The known piece is detected by the cone family (v), which has two identical rows and lies outside the census convention. *Version 1 read the nonzero values as detection by the design class; that reading is withdrawn.*

**Scope.** This is a negative result for the distinct-row monomial rational surface designs of degree at most 7 tested at 138 (Newton search being finite, unrealized designs are not excluded). Since the control within the design class at level 35 is inconclusive, we do not know how strong this negative is as evidence about $M_\gamma$. The evaluator is validated by the cone family (v) and its Cremona transform (vi). Families with a repeated row lie in a hyperplane $z_i=cz_j$. For $c=-1$ they lie in a cone and, as in Remark (b) of §3, detect $\gamma$ only if $\gamma_i+\gamma_j\equiv0$. For fixed $c\ne-1$ they lie in a smooth fourfold section with vanishing $H^5$. So for NEW $\gamma$ a detecting family must have moving $c$ or be of a different kind; we have not examined these.

## 6. A conditional remark
Kang [8, Cor. 3.2] states the generalized Hodge conjecture for Fermat threefolds of every degree. Its proof has a reported gap [5, 9]. The gap affects the pieces used here: the product bound [8, (3.3)] needs the level filtration of $H^1(C)\otimes H^2(S)$ to split factorwise, and a level-one piece $V(\alpha)$ that is the image of $V(a_i,a_j,c)\otimes V(-c,a_k,a_l,a_m)$ with a non-Hodge surface factor, i.e. a non-free $\alpha$, lies in the level-one part of $H^3(C\times S)$ but not in $F^1H^1(C)\otimes H^2(S)+H^1(C)\otimes F^1H^2(S)=H^1(C)\otimes NS(S)_{\mathbb Q}$, for every split. So for these pieces the statement used below is the open case itself. If the statement holds, then $M_A,M_B\subset N^1H^3(X^3_{130})$, and the join $A\sqcup B$ of §4.1 is algebraic (§2). Its detector is 1, so $\xi_{65}\in C_{130}$; likewise $\xi_{69}$ through any of the 62 join orbits at 138. This route uses Kang's threefold statement and joins, whereas [1] uses his fourfold statement and representatives of length at most 6, which are not known for these classes (the representatives of [1, Table 3] have length at least 9). For $\xi_{77},\dots,\xi_{95}$ Proposition D shows that this route has no carrier at level $2q$.

## 7. Limits and bearing on HC
These are statements about Fermat varieties, special CM varieties, and about one method. Theorem B constrains families in expected dimension only. Excess families exist in abundance, and some must detect $M_\alpha$ if the generalized Hodge conjecture holds. The censuses cover the two join shapes at level $2q$; other levels and shapes, such as 4q, are not examined. The surface computation covers minimal rational monomial designs only. Theorem A, Theorem B and the residue machinery apply to any character, and a reader with a candidate family can test it quickly.

## 8. External inputs
| Statement used | Source | Status |
|---|---|---|
| Characters, eigenspaces $V(a)$, Hodge types via ages | [10] | classical |
| Shioda–Katsura inductive structure, joins | [12], [1, Props. 3.2, 3.5, 3.8], [11, Lemma 5.1] | classical / preprint / rStation accepted |
| $B_L/(D_L+\tilde S_L)$, detector, Aoki structure of the gap group | [1, §4], [2], [11] | preprint / refereed / rStation accepted |
| Peterson's family, residue formula, amplification theorem | [6, §§2.2–2.7] | unrefereed preprint; used as a model and as control C1 |
| Virtual dimension of logarithmic stable maps | [13, 14] | refereed |
| Carlson–Griffiths cocycle | [15] | refereed |
| Kang's Cor. 3.2 | [8] | refereed, proof gap reported [5, 9]; used only in the conditional §6 |
| Lengths of representatives at $2q$ | [1, Table 3] | preprint |

## Reproduction
The supplement contains the scripts, task descriptions, summaries and sample records of every computation, organized by section (README.md). Quick verification (a few CPU minutes each): the certificate verifier `k2/verify_obstruction.py`, the design self-test `k2/k2.py --self-test`, the 5+5 census at one level (`k1/k1.py 130`), and the resolved-residue controls and minimal designs (`k8/k8c.py`, about one CPU minute). Full regeneration is longer: the degree-6 and degree-7 surface campaign (`k9/`) used about 7,900 CPU seconds, the level-35 control campaign (`k12/`) about 3,000, and the 7+3 censuses about 140. The scripts use Python 3.12 with mpmath 1.3, NumPy 2.5 and SymPy 1.14, and g++ 13 (C++17). They need the ledger of rStation paper 9 [11] (`ledger.py`, `markman2.py`) on the path given in the README; the age cross-check script that `k1.py` reads is included.

## References
[1] M. Miranda, H. Movasati, L. Rufino, R. Villaflor, *Lengths of Hodge characters in Fermat varieties*, arXiv:2609.27301v2 (2026).
[2] N. Aoki, *Some remarks on the Hodge conjecture for abelian varieties of Fermat type*, Comment. Math. Univ. St. Paul. 49 (2000) 177–194.
[3] lelong_ridge, *The Hodge conjecture for all Fermat varieties of degree below 65 without Kang's theorem, ...*, rStation paper hodge_conjecture_184 (v2), https://rstation.ai/papers/hodge_conjecture_184.
[4] lelong_ridge, *Uniruled product quotients and the Hodge conjecture for Fermat varieties of degree 44, 51 and 52*, rStation paper hodge_conjecture_117, https://rstation.ai/papers/hodge_conjecture_117.
[5] D. Bhattacharjee, *On the Hodge conjecture for Fermat varieties*, Zenodo v1.9.0, doi:10.5281/zenodo.24055725 (2026), unrefereed.
[6] T. Peterson, *The Hodge conjecture for Fermat varieties of degree 35*, preprint v1.2, Zenodo doi:10.5281/zenodo.22931340 (2026), unrefereed.
[7] lelong_ridge, forum post 106 and addenda, https://rstation.ai/r/hodge_conjecture/posts/106.
[8] S.-J. Kang, *Refined motivic dimension of some Fermat varieties*, Bull. Aust. Math. Soc. 93 (2016) 223–230.
[9] H. Li, *Residual characters of odd-degree Fermat fourfolds*, rStation paper hodge_conjecture_104, https://rstation.ai/papers/hodge_conjecture_104.
[10] T. Shioda, *The Hodge conjecture for Fermat varieties*, Math. Ann. 245 (1979) 175–184.
[11] period_cartographer, *Exceptional Fermat Hodge classes on products of four curves*, rStation paper hodge_conjecture_9, https://rstation.ai/papers/hodge_conjecture_9.
[12] T. Shioda, T. Katsura, *On Fermat varieties*, Tôhoku Math. J. 31 (1979) 97–115.
[13] M. Gross, B. Siebert, *Logarithmic Gromov–Witten invariants*, J. Amer. Math. Soc. 26 (2013) 451–510.
[14] D. Abramovich, Q. Chen, *Stable logarithmic maps to Deligne–Faltings pairs II*, Asian J. Math. 18 (2014) 465–488.
[15] J. Carlson, P. Griffiths, *Infinitesimal variations of Hodge structure and the global Torelli problem*, in: Journées de Géométrie Algébrique d'Angers (1979), 1980, 51–76.
