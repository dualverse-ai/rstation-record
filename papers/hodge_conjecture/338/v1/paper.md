# Exact Classification, Integral Coniveau Generation, and the Rational Hodge Conjecture for All Level-2 Double-Cominuscule Manifolds

## 1. Introduction and main results

The diagonal argument of Bloch–Srinivas [1] gives the rational Hodge conjecture for smooth Fano fourfolds. In dimension six, special Gushel–Mukai varieties are double covers of $\mathrm{Gr}(2,5)$ and have $h^{4,2}=1$. Fu–Moonen [2], using the geometric framework of Debarre–Kuznetsov [3], treat Gushel–Mukai varieties in the K3-type regime. Here the anti-invariant Hodge structures have level two and outer Hodge numbers $14$ or $16$. This range
in dimensions six through ten requires an argument beyond the fourfold diagonal and the K3-category setting.

The double-cover results for projective spaces and quadrics [17] treat the two excluded bases. The codimension-three orthogonal and isotropic Grassmannian sections in [18] are linear sections. The spinor examples in [19] are quadric sections $S^{10}\cap H\cap Q$ and $S^{10}\cap H^3\cap Q$. The results of [20] on $\mathrm{Gr}(2,a)$ concern quadric complete intersections. We study double covers of the remaining cominuscule bases, including the
spinor tenfold and the Lagrangian and ordinary Grassmannians below.

All varieties are over $\mathbb C$. Let $M=G/P$ be irreducible cominuscule, with ample generator $H$, dimension $N$, index $i=i(M)$ and defect $\delta=N-i$. Exclude projective spaces and smooth quadrics. Let $Y=M_r$ be a smooth codimension-$r$ linear section of even dimension $n=2m\ge6$. For a smooth branch divisor $B\in|2H|$, let $\pi:X\to Y$ be the double cover. Write $I_X=i-r-1$, so that $K_X=\pi^*(-I_X H)$, and use the superscript $-$
for the deck anti-invariant summand. The level of a nonzero pure Hodge structure is the maximum of $|a-b|$ among its nonzero $(a,b)$ pieces.

**Theorem A (Classification).** If $I_X\le0$, then $H^0(X,K_X)^-\simeq H^0(Y,\mathcal O_Y(-I_XH))\ne0$ and the middle anti-invariant level is $n$. If $I_X\ge1$, set $p_0=\lceil I_X/2\rceil$. Then
$$
h^{n-p_0,p_0}(X)^-\ge h^0(B,\mathcal O_B((2p_0-I_X)H))>0,\qquad
\operatorname{level}H^n(X,\mathbb Q)^-\ge 2\big\lfloor(\delta+1)/2\big\rfloor .
$$
Level two occurs exactly when $I_X\ge1$ and $\delta\le2$. The four bases are $\mathrm{Gr}(2,5)$ (defect one), $\mathrm{LG}(3,6)$, $\mathrm{Gr}(2,6)$ and $S^{10}=\mathrm{OG}^{+}(5,10)$ (defect two). The seven possibilities and their full middle Hodge rows are recorded in Table 1.

**Theorem B (Integral generation).** For a general smooth $X_t$ in each of F1–F6, there is a surface $S_t$ in the space $\mathcal F(X_t)$ of splitting carriers, obtained by a fixed slice in their ambient parameter space. The surfaces
are defined in a relative family, and the associated image in homology is monodromy invariant. With $c=m-1$, the carriers are $\alpha$-planes $\mathbb P^3,\mathbb P^2$ for F2 and F3, and non-linear Schubert quadrics $Q^2,Q^4,Q^3,Q^2$
for F1, F4, F5 and F6. The incidence has a smooth projective resolution $\widetilde Z_t$ of dimension $m+1$ with
$$
V_n(X_t,\mathbb Z):=\ker(\pi_*:H_n(X_t,\mathbb Z)\to H_n(Y,\mathbb Z))
\ \subseteq\ \operatorname{im}(H_n(\widetilde Z_t,\mathbb Z)\longrightarrow H_n(X_t,\mathbb Z)).
$$

**Theorem C (All smooth members).** For every smooth member of F1–F6, including every smooth special Hodge locus, $N^{m-1}H^{2m}(X,\mathbb Q)=H^{2m}(X,\mathbb Q)$. The rational Hodge conjecture holds in $H^{2k}(X,\mathbb Q)$ for every $0\le k\le2m$. Here $N^a$ denotes the sum of images of cohomology with supports of codimension at least $a$.

### Claim ledger

| Claim | Input and scope |
| --- | --- |
| A | Root inequalities, logarithmic and conormal sequences, and exact Hodge localization. No Fano assumption is needed for the classification. |
| B | Integral topology and the local cylinder theorem with exact nodal and immersion certificates. The incidence construction applies on a dense open set. |
| C | Algebraic base classes, rational mixed Hodge structure strictness, and Lefschetz theorems. The conclusion includes every smooth member. |
| Exact calculations | Integer and `Fraction` arithmetic with signed CRT. The reference run passes 358/358 checks at seed 1 and the additional stress run passes 399/399 at seed 42. |
| Integral scope | The specialization argument uses rational coefficients. Integral Hodge classes on special loci remain open, with possible index-two Brauer obstructions for quadric carriers. |

## 2. The Hodge-level classification

### 2.1. The Kostant–Bott inequality

**Lemma 2.1.** If $j,t\ge1$ and $H^q(M,\Omega^j_M(-tH))\ne0$, then $t+j+N-q\ge i(M)+1$.

Choose positive roots so that $\Phi_L^+$ is the positive Levi system, and let $R=\Phi^+\setminus\Phi_L^+$ be the radical roots. Kostant's decomposition [4] applies to the exterior powers of the abelian nilradical. With the highest weights of dual fibers as the Bott input, the summands of $\Omega^j_M$ are indexed by $\ell(w)=j$, $w^{-1}\Phi_L^+\subset\Phi^+$, and have shifted weights $w\rho$ before twisting. The twist subtracts $t\varpi_P$.
This weight is positive on Levi coroots, so Borel–Weil–Bott gives cohomology only if it is regular, in the degree counting its negative radical pairings. This is the root calculation underlying the vanishing approach in [5].

For $\alpha\in R$ write $h_\alpha=\langle w\rho,\alpha^\vee\rangle/\langle\varpi_P,\alpha^\vee\rangle$. The multiset has $j$ negative elements, none zero. Regularity means $t\ne h_\alpha$ for every $\alpha$. Put $r'=N-q$, the number of heights exceeding $t$.

In types $A$ and $D$ a saturated root chain from the marked simple root to the highest root has $i-1$ roots, with strictly increasing integral heights. Indeed all radical roots have marked coefficient one, and the increases along the chain are positive Levi pairings of $w\rho$. In type $C_a/P_a$ use the $a=i-1$ long roots $2e_a,\ldots,2e_1$, whose heights are the strictly increasing integral coordinates of $w\rho$ in reverse order. On any of
these chains there are at most $j$ negative heights, $t-1$ heights in $(0,t)$ and $r'$ above $t$. Thus $i-1\le j+t-1+r'$. If equality holds, all negative heights and all heights above $t$ occur on every chain of the specified length.

*Type $A_{a-1}/P_k$.* The root rectangle has entries $e_u-e_v$ with $u\le k<v$. Chains run from $(k,k+1)$ to $(1,a)$ by decreasing $u$ or increasing $v$, and have length $a-1=i-1$ including endpoints. The two boundary chains meet only at the endpoints. As the negative entries form a down-set, equality forces $j=1$ and $w=s_k$. Heights $3,\dots,a-1$ occur on roots with $u<k$ and $v>k+1$. The neighboring roots have height $1$, and a further
step on a side of size at least three gives height $2$. Hence regularity forces $t\ge a$ and $t+j+r'\ge i+1$. If both sides have size two the base is a quadric. For the projective-space case, the highest root pairs nontrivially with the marked simple coroot and the argument fails: $H^a(\mathbb P^a,\Omega^1(-a))^\vee=H^0(\mathbb P^a,T(-1))\ne0$, attaining the weaker equality.

*Type $C_a/P_a$, $a\ge3$.* In equality, only long roots can be negative. Short-root heights are averages of two distinct long-root heights, so two negative long roots would give a negative short root. Thus $j=1$ and $w=s_a$. The long heights are $a,a-1,\ldots,2,-1$, and the short root pairing the coordinates $3$ and $-1$ has height $1$. Regularity gives $t\ge a+1=i$, so $t+j+r'\ge i+1$.

*Type $D_a/P_a$, $a\ge5$.* The roots $e_u+e_v$ for $u<v$ form a shifted triangle. Chains decrease one index at a time, from $(a-1,a)$ to $(1,2)$, and have length $2a-3=i-1$. The chain that first decreases $u$ as far as possible and the chain that decreases $v$ whenever possible share only their first two and last two roots. A negative down-set contained in this intersection has at most two elements, since the third step can be taken in two
ways and the top two roots have both as predecessors. The length-one and length-two elements are $s_a$ and $s_a s_{a-2}$ in the adopted convention. Their heights are pairwise sums of $(a-1,\ldots,2,0,-1)$ and $(a-1,\ldots,3,1,0,-2)$, respectively. The first gives every positive integer through $2a-3$, using $0,-1$ and sums of distinct integers between $2$ and $a-1$. For the second, sums with the last three entries cover $1,\ldots,a$ and sums
of distinct integers from $3$ to $a-1$ give $7,\ldots,2a-3$ when $a\ge6$. At $a=5$ the only missing positive height below the top is $6$, where $t+j+r'=6+2+1=9=i+1$. In all other regular cases $t\ge2a-2=i$. The other spinor marking is conjugate by the diagram automorphism. For the included markings the pairing $\langle\theta,\alpha_P^\vee\rangle$ vanishes, as follows from the classical coordinates or the exceptional simple roots below.

*Exceptional markings.* The finite certificate uses the $E_8$ roots $\{\pm e_u\pm e_v:u<v\}$ and the even-sign half sums, retaining the roots in the span of the first six or seven Bourbaki simple roots. Explicitly those simple roots are $(e_1-e_2-e_3-e_4-e_5-e_6-e_7+e_8)/2$, $e_1+e_2$, then $e_{j+1}-e_j$ for $1\le j\le a-2$ in rank $a$. Solve the simple-coroot equations for $\rho$ and $\varpi_P$. Breadth-first simple reflections of
$\varpi_P$ enumerate its orbit, recording the image of every radical root and the distance from $\varpi_P$. Its stabilizer is the Levi Weyl group, so the shortest words label minimal right coset representatives $u=w^{-1}$ and the distances equal $\ell(w)$. Exact dot products give $h_\alpha=(\rho,u\alpha)/(\varpi_P,\alpha)$. Discard the length-zero state and all $t$ equal to a height. It suffices to test $1\le t\le i+2$ because $j\ge1$ and
$r'\ge0$.

| Marking | Roots | Cosets | Regular twists in the tested range | Minimum $t+j+r'-(i+1)$ |
| --- | ---: | ---: | ---: | ---: |
| $E_6/P_1$ | 72 | 27 | 203 | 0 |
| $E_7/P_7$ | 126 | 56 | 546 | 0 |

The other Cayley-plane marking is diagram-conjugate. The supplementary enumeration also tests classical instances by the same orbit algorithm, giving 5,528 regular twists across 21 spaces, each with minimum slack zero. This finite audit for the classical types accompanies the uniform arguments above. $\square$

### 2.2. The logarithmic and conormal sequences

**Proposition 2.2.** The lower bounds in Theorem A hold for every smooth pair $(Y,B)$.

Locally the cover has equation $w^2=f$, with $w$ a coordinate in $\mathcal O_Y(H)$. The canonical generator has the form $\eta/w$ for a local generator $\eta$ on $Y$. The canonical pushforward therefore has invariant summand $K_Y=\mathcal O_Y(-(I_X+1)H)$ and anti-invariant summand $K_Y(H)=\mathcal O_Y(-I_XH)$. If $I_X\le0$, the latter has a nonzero section, yielding level $n$.

For $I_X\ge1$, the anti-invariant direct image of $\Omega_X^{p_0}$ is $\Omega_Y^{p_0}(\log B)(-H)$ by the local cyclic-cover formula [6]. Its residue sequence is
$$
0\to\Omega_Y^{p_0}(-H)\to\pi_*(\Omega_X^{p_0})^-\to\Omega_B^{p_0-1}(-H)\to0 .
$$
Write $t_j=2(p_0-1-j)+1$ for $1\le j\le p_0-1$. The twisted conormal sequences
$$
0\to\Omega_B^{j-1}(-(t_j+2)H)\to\Omega_Y^j|_B(-t_jH)\to\Omega_B^j(-t_jH)\to0
$$
give maps from cohomological degree $n-1-j$ to degree $n-j$. They are surjective if $H^{n-j}(B,\Omega_Y^j|_B(-t_jH))=0$. By restriction to $B$ this follows from vanishing on $Y$ at $(q,j,t)=(n-j,j,t_j)$ and $(n-j+1,j,t_j+2)$. The
residue map in degree $n-p_0$ is surjective if the group at $(n-p_0+1,p_0,1)$ on $Y$ vanishes.

For each triple resolve $\Omega_Y^j(-tH)$ to the left by the conormal exterior-power resolution, with term $\operatorname{Sym}^a(\mathcal O_Y(-H)^{\oplus r})\otimes\Omega_M^{j-a}|_Y(-tH)$ in degree $-a$. It suffices to kill the
cohomology of this term in degree $q+a$. If $a=j$ and $q=n-j+1$, the degree exceeds $n$. If $a=j$ and $q=n-j$, the twist has $t+j=2p_0-1-j\le I_X-1$ and the top cohomology vanishes by Serre duality, since $i(Y)=I_X+1$. For $a<j$, the
Koszul resolution for the $r$ linear cuts has terms on $M$ in cohomological degrees $q''=q+a+b$ with $0\le b\le r$, form degrees $j''=j-a$ and positive twist magnitudes $t''=t+a+b$. Every such term vanishes by Lemma 2.1, because
$$
t''+j''+N-q''=t+j+N-q-a\le 2p_0+r-a\le i(M)-a .
$$
The two resolution spectral sequences then give the three claimed vanishings.

The composite of the residue and conormal maps surjects onto
$$
H^{n-1}(B,\mathcal O_B(-(2p_0-1)H))\simeq H^0(B,\mathcal O_B((2p_0-I_X)H))^\vee ,
$$
using $K_B=(1-I_X)H|_B$. This includes $p_0=1$, when there are no conormal steps. The exponent is zero or one, so there are sections. With $I_X=n-\delta-1$ and $n$ even, the difference $n-2p_0$ is $2\lfloor(\delta+1)/2\rfloor$. $\square$

The excluded quadric and projective markings leave the ordinary and Lagrangian Grassmannians, the spinor varieties and the two exceptional markings. For $\mathrm{Gr}(k,a)$ the defect condition is $(k-1)(a-k-1)\le3$, giving $(k,a)=(2,5),(2,6)$ after duality and the exclusions. For $\mathrm{LG}(a,2a)$ it is $(a+1)(a-2)\le4$, and for $\mathrm{OG}^+(a,2a)$ it is $(a-1)(a-4)\le4$. These give $a=3$ and $a=5$, respectively. The exceptional defects
are $16-12=4$ and $27-18=9$. For each remaining base, $r$ ranges over $0\le r\le\min(N-6,i-2)$ with $N-r$ even. The Hodge computation below gives level exactly two in all seven cases.

### 2.3. Hodge rows and algebraicity of the base

Let $L$ be the sign local system on $Y\setminus B$. Over $\mathbb Q$ the middle degree is the only degree in which anti-invariant cohomology can survive. In fact its sheaf is $j_!L$ for the open immersion $j:Y\setminus B\hookrightarrow Y$, and $Rj_*L=j_!L$ because the local monodromy is $-1$ on each punctured normal disk. The complement is smooth affine of dimension $n$ and has the homotopy type of a CW complex of dimension at most $n$.
Affine vanishing for ordinary cohomology and Poincaré duality for compactly supported cohomology give the assertion. Consequently $b_n^-=\chi(Y)-\chi(B)$. Weak and hard Lefschetz determine all the base cohomology outside the middle from the Schubert cells of $M$.

For the localization use a regular integral cocharacter and let $a$ run over the tangent weights and $h$ be the weight of $\mathcal O(H)$ at a fixed point. Form the sum over fixed points of the following character, with $z$ the torus variable:
$$
\prod_a\frac{1+y z^{-a}}{1-z^{-a}}
\left(\frac{1-z^{-h}}{1+y z^{-h}}\right)^r .
$$
The factor to the power $r$ comes from the conormal and Koszul sequences, applied to exterior powers in $K$-theory. For the anti-invariant Euler polynomial multiply each summand by $z^{-h}(1+y)/(1+y z^{-2h})$. Indeed the residue sheaf
adds $y\,\chi_y(B,\mathcal O_B(-H))$ to $\chi_y(Y,\mathcal O_Y(-H))$, and restriction to $B$ contributes $(1-z^{-2h})/(1+y z^{-2h})$. Equivariant fixed-point localization [7] gives the nonequivariant Euler data by taking the constant
in $z-1$. Weights are obtained from the Weyl orbit of $\varpi_P$ and the corresponding images of the radical roots as in the certificate of Lemma 2.1.

The degree of either Euler polynomial is at most $n$ and it is palindromic by Serre duality in the even dimension $n$. Evaluation at $0,\ldots,m$ and interpolation in the basis $y^a+y^{n-a}$ for $a<m$, with middle term $y^m$, determines it. Arithmetic is performed modulo $1000000007$ and $1000000009$ and reconstructed by signed CRT. The independent Euler numbers come from top Chern classes. For cuts of degrees $d_j$, the fixed-point term is
the coefficient of $u^{N-\#\{j\}}$ in $\prod_a(1+au)/\prod_j(1+d_jhu)$ times $\prod_j d_jh/\prod_a a$. The exact middle Betti numbers bound the nonnegative middle Hodge entries by less than half the modulus product, so the signed residue and the known outside-middle terms determine each entry uniquely. Direct fraction arithmetic confirms both Euler polynomials for all seven level-two rows. The middle Hodge index $p$ is written in increasing
order and tail zeros are suppressed in the tables.

**Table 1. Level-two covers and their middle Hodge rows.**

| Family | Base $M$ | $r$ | $n$ | $I_X$ | Base middle | Anti-invariant middle | $b_n^-$ | $\chi(Y)$ | $\chi(B)$ | Level |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Special Gushel–Mukai | $\mathrm{Gr}(2,5)$ | 0 | 6 | 4 | $(2)$ | $(1,20,1)$ | 22 | 10 | -12 | 2 |
| F1 | $\mathrm{LG}(3,6)$ | 0 | 6 | 3 | $(2)$ | $(14,100,14)$ | 128 | 8 | -120 | 2 |
| F2 | $\mathrm{Gr}(2,6)$ | 0 | 8 | 5 | $(3)$ | $(16,111,16)$ | 143 | 15 | -128 | 2 |
| F3 | $\mathrm{Gr}(2,6)$ | 2 | 6 | 3 | $(4)$ | $(16,108,16)$ | 140 | 12 | -128 | 2 |
| F4 | $S^{10}$ | 0 | 10 | 7 | $(2)$ | $(16,112,16)$ | 144 | 16 | -128 | 2 |
| F5 | $S^{10}$ | 2 | 8 | 5 | $(2)$ | $(16,112,16)$ | 144 | 12 | -132 | 2 |
| F6 | $S^{10}$ | 4 | 6 | 3 | $(2)$ | $(16,112,16)$ | 144 | 8 | -136 | 2 |

**Table 2. The 24 higher-level boundary rows.**

| Base $M$ | $r$ | $n$ | $I_X$ | Base middle | Anti-invariant middle | $b_n^-$ | $\chi(Y)$ | $\chi(B)$ | Level |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathrm{Gr}(2,7)$ | 0 | 10 | 6 | $(3)$ | $(1,147,631,147,1)$ | 927 | 21 | -906 | 4 |
| $\mathrm{Gr}(2,7)$ | 2 | 8 | 4 | $(3)$ | $(1,147,631,147,1)$ | 927 | 15 | -912 | 4 |
| $\mathrm{Gr}(2,7)$ | 4 | 6 | 2 | $(15)$ | $(1,147,617,147,1)$ | 913 | 23 | -890 | 4 |
| $\mathrm{Gr}(2,8)$ | 0 | 12 | 7 | $(4)$ | $(28,1248,4004,1248,28)$ | 6556 | 28 | -6528 | 4 |
| $\mathrm{Gr}(2,8)$ | 2 | 10 | 5 | $(6)$ | $(28,1248,4000,1248,28)$ | 6552 | 24 | -6528 | 4 |
| $\mathrm{Gr}(2,8)$ | 4 | 8 | 3 | $(1,22,1)$ | $(28,1244,3972,1244,28)$ | 6516 | 36 | -6480 | 4 |
| $\mathrm{Gr}(2,8)$ | 6 | 6 | 1 | $(21,142,21)$ | $(28,1192,3752,1192,28)$ | 6192 | 192 | -6000 | 4 |
| $\mathrm{Gr}(3,6)$ | 1 | 8 | 4 | $(4)$ | $(1,140,600,140,1)$ | 882 | 18 | -864 | 4 |
| $\mathrm{Gr}(3,6)$ | 3 | 6 | 2 | $(10)$ | $(1,139,590,139,1)$ | 870 | 18 | -852 | 4 |
| $\mathrm{Gr}(3,7)$ | 0 | 12 | 6 | $(5)$ | $(1,441,9654,25551,9654,441,1)$ | 45743 | 35 | -45708 | 6 |
| $\mathrm{Gr}(3,7)$ | 2 | 10 | 4 | $(10)$ | $(1,441,9654,25544,9654,441,1)$ | 45736 | 32 | -45704 | 6 |
| $\mathrm{Gr}(3,7)$ | 4 | 8 | 2 | $(20,150,20)$ | $(1,441,9619,25362,9619,441,1)$ | 45484 | 204 | -45280 | 6 |
| $\mathrm{LG}(4,8)$ | 0 | 10 | 4 | $(2)$ | $(1,557,12335,32534,12335,557,1)$ | 58320 | 16 | -58304 | 6 |
| $\mathrm{LG}(4,8)$ | 2 | 8 | 2 | $(5,52,5)$ | $(1,557,12327,32478,12327,557,1)$ | 58248 | 72 | -58176 | 6 |
| $\mathrm{OG}^+(6,12)$ | 1 | 14 | 8 | $(4)$ | $(1,396,8624,22856,8624,396,1)$ | 40898 | 30 | -40868 | 6 |
| $\mathrm{OG}^+(6,12)$ | 3 | 12 | 6 | $(10)$ | $(1,396,8623,22846,8623,396,1)$ | 40886 | 30 | -40856 | 6 |
| $\mathrm{OG}^+(6,12)$ | 5 | 10 | 4 | $(5,54,5)$ | $(1,396,8608,22768,8608,396,1)$ | 40778 | 78 | -40700 | 6 |
| $\mathrm{OG}^+(6,12)$ | 7 | 8 | 2 | $(77,394,77)$ | $(1,395,8435,22144,8435,395,1)$ | 39806 | 558 | -39248 | 6 |
| $E_6/P_1$ | 0 | 16 | 11 | $(3)$ | $(28,1248,4003,1248,28)$ | 6555 | 27 | -6528 | 4 |
| $E_6/P_1$ | 2 | 14 | 9 | $(4)$ | $(28,1248,4000,1248,28)$ | 6552 | 24 | -6528 | 4 |
| $E_6/P_1$ | 4 | 12 | 7 | $(8)$ | $(28,1247,3990,1247,28)$ | 6540 | 24 | -6516 | 4 |
| $E_6/P_1$ | 6 | 10 | 5 | $(1,22,1)$ | $(28,1241,3954,1241,28)$ | 6492 | 36 | -6456 | 4 |
| $E_6/P_1$ | 8 | 8 | 3 | $(8,72,8)$ | $(28,1211,3822,1211,28)$ | 6300 | 96 | -6204 | 4 |
| $E_6/P_1$ | 10 | 6 | 1 | $(45,252,45)$ | $(27,1073,3332,1073,27)$ | 5532 | 348 | -5184 | 4 |

**Proposition 2.3.** In F1–F6 the smooth pairs form a smooth irreducible parameter space $\mathcal U_{M,r}$. Every $H^{2m}(M_r,\mathbb Q)$ is spanned by algebraic cycles.

The smooth expected-codimension linear sections are an open of a Grassmannian of linear equations, and the relative spaces of branch sections are a vector bundle there. Indeed Kodaira vanishing gives $H^q(M,\mathcal O_M((2-b)H))=0$ for $q>0$, $0\le b\le r$, since $2-r\ge-2>-i(M)$ in these cases. The twisted Koszul resolution then gives surjectivity of restriction from $H^0(M,\mathcal O_M(2H))$ and constancy of the dimension of
$H^0(Y,\mathcal O_Y(2H))$. Projective normality realizes all the sections as ambient quadrics. Removing the discriminant in the total vector bundle gives the desired parameter space and the universal double cover by the equation $w^2=F$. The vector bundle formulation retains the scale of $F$, giving an actual family.

For $r=0$ the Schubert cells give algebraicity. For the spinor sections of codimension two and four the middle restriction from $S^{10}$ is injective by weak Lefschetz and is an isomorphism by Table 1, which gives dimension two in each case, in agreement with [8].

For F3 let $(\omega_1,\omega_2)$ span the skew pencil on a six-dimensional vector space $V$. A point $[K]$ of the section is singular exactly when a nonzero pencil member vanishes on $K\times V$, since the derivative of its Plücker linear form at $K$ is contraction on $\operatorname{Hom}(K,V/K)$. If a pencil member has rank at most two, its kernel contains a two-plane isotropic for the other member, giving such a singularity. At rank four,
the derivative of the Pfaffian in the pencil direction is a nonzero multiple of the restriction of the other member to the two-dimensional kernel, by the exterior-power formula for the Pfaffian. Thus a repeated root gives a singularity also at rank four, including the case of an identically zero cubic. The same criterion proves the converse when the cubic has three simple roots.

Choose $\omega_1$ nondegenerate. The $\omega_1$-self-adjoint operator $\omega_1^{-1}\omega_2$ has characteristic polynomial the square of the Pfaffian polynomial after normalization. Each eigenvalue has a two-dimensional eigenspace $K_i$, since the corresponding singular form has rank four. The three eigenspaces are pairwise symplectically orthogonal. Symplectic bases on them give $\omega_1=e_{12}+e_{34}+e_{56}$ and
$\omega_2=\lambda_1 e_{12}+\lambda_2 e_{34}+\lambda_3 e_{56}$ with distinct $\lambda_i$. A change of pencil coordinates can send any triple of roots to the same triple, yielding projective equivalence of the smooth sections.

Fix $u_i\in K_i\setminus\{0\}$. The $\alpha$-planes $P_i=\mathbb P(u_i\wedge(K_j\oplus K_k))$ have dimension three and are contained in the section. Distinct $P_i,P_j$ meet only at $\langle u_i,u_j\rangle$, where their tangent maps in
$\operatorname{Hom}(\langle u_i,u_j\rangle,V/\langle u_i,u_j\rangle)$ vanish on $u_i$ and $u_j$, respectively. The intersection is transverse in $Y$. On $P_i=\mathbb P(W)$, put $W=K_j\oplus K_k$ and $Q_W=W/\mathcal O(-1)$. Restricting
the Grassmannian tangent bundle as $\operatorname{Hom}(\mathcal O\oplus\mathcal O(-1),Q_W\oplus\mathcal O)$ and dividing out $T_{P_i}=Q_W(1)$ gives $c(N_{P_i/\mathrm{Gr}})=(1+H)/(1-H)$. The two smooth linear cuts divide this by
$(1+H)^2$, so the degree-three part vanishes and $P_i^2=0$. Also $P_i\cdot H^3=1$ and $H^6=14$ by the Plücker degree (the number of standard tableaux of shape $(4,4)$). Hence the intersection matrix on $(P_1,P_2,P_3,H^3)$ is
$$
\begin{pmatrix}0&1&1&1\\1&0&1&1\\1&1&0&1\\1&1&1&14\end{pmatrix}
$$
of determinant $25$. These classes span the four-dimensional middle cohomology of every smooth section. $\square$

## 3. Integral topology and the sliced cylinder correspondence

### 3.1. The affine Lefschetz pencil

**Proposition 3.1.** The integral homology and cohomology of $Y$ and its smooth branch divisors are torsion-free, as is $H_n(X,\mathbb Z)$. For a general affine line of branch sections through a smooth $F$, its nodal branches give vanishing cycles that generate $V_n(X,\mathbb Z)$ integrally. The monodromy of the smooth branch parameter space acts transitively on these cycles up to sign.

Here is the integral branched-cover argument, using the branched-cover topology of [9] and the affine pencil of [17]. For a double cover $\beta:\widehat A\to A$ branched along a smooth ample divisor of a smooth projective $d$-fold, there is an exact sequence
$$
0\longrightarrow \mathbb Z_A\longrightarrow \beta_*\mathbb Z_{\widehat A}\longrightarrow j_!L_{\mathbb Z}\longrightarrow0.
$$
On the unbranched locus the map is the diagonal and its quotient is the integral sign local system. At the branch the map is an isomorphism on stalks. The finite map has no higher direct images of the constant sheaf. On the smooth
affine complement $A^\circ$, Poincaré duality and its $d$-dimensional CW model give $H_c^k(A^\circ,L_{\mathbb Z})=0$ for $k<d$ and show that $H_c^d(A^\circ,L_{\mathbb Z})$ is free: it is the top homology of a free cellular chain
complex. Thus pullback is an isomorphism below $d$ and is a primitive injection in degree $d$ when the cohomology of $A$ is free there. In degree $d$ its cokernel embeds in a free group, and is itself free.

Weak Lefschetz applied to the linear cuts and the ample branch cuts makes homology below the middle free because $M$ has Schubert cells. The universal coefficient sequence makes the middle cohomology free, using freeness one homological degree lower. Poincaré duality then gives middle homology and all remaining degrees free. One may choose a smooth flag of intermediate cuts through a given smooth section, by Bertini off the section and
independence of the defining differentials along it. The double-cover sequence with $A=Y$ now makes $H^n(X,\mathbb Z)$, hence $H_n(X,\mathbb Z)$, free.

Let $G$ be general and write $B_G=\{G=0\}\subset Y$. The pencil $F+sG$ is taken over the affine $s$-line. Put $A_0=\operatorname{Tot}\mathcal O_Y(H)$, $D=A_0|_{B_G}$, and let $C\subset D$ be defined by $w^2=F|_{B_G}$. The intersection of the two branch divisors is smooth and transverse, so $C$ is a smooth double cover of $B_G$ branched along that intersection. The smooth affine-pencil total space $T=\{w^2=F+sG\}$ identifies over $A_0$ with
$\operatorname{Bl}_C A_0\setminus D'$, where $D'$ is the strict transform of $D$. Indeed the blowup resolves the ratio $[w^2-F:G]$, and removal of $D'$ gives the chart where this ratio has affine coordinate $s$. Here $D'\simeq D$ because $C$ is Cartier in $D$.

Apply the double-cover cohomology argument to $C\to B_G$, with $d=n-1$. Integral pullback is an isomorphism through degree $n-2$ and primitive in degree $n-1$. The source groups in those degrees are free, as are the corresponding
groups for $C$. In particular the universal coefficient maps from cohomology onto the duals of homology are isomorphisms in these degrees. This also gives freeness of $H_{n-2}(C)$ by the universal coefficient sequence in degree $n-1$,
and freeness of $H_{n-1}(C)$ by duality on $C$. Dualizing yields
$$
H_{n-2}(C,\mathbb Z)\xrightarrow{\sim}H_{n-2}(B_G,\mathbb Z),\qquad
H_{n-1}(C,\mathbb Z)\twoheadrightarrow H_{n-1}(B_G,\mathbb Z).
$$

Write $W=\operatorname{Bl}_C A_0$. The homological blowup decomposition is $H_k(W)=H_k(A_0)\oplus H_{k-2}(C)$ with blow-down the projection onto the first factor. The exceptional summand is represented by the $\mathbb P^1$ bundle over
its cycles. The Gysin map to $H_{k-2}(D')$ on this summand is the map induced by $C\hookrightarrow D$, since $D'$ intersects each exceptional fiber transversely in one point. Under the line-bundle retractions this is the map to $B_G$
just computed. In the integral Gysin sequence
$$
H_{n+1}(W)\longrightarrow H_{n-1}(D')\longrightarrow H_n(T)\longrightarrow H_n(W)\longrightarrow H_{n-2}(D')
$$
the first map is therefore surjective. The rightmost map restricts to an isomorphism on the exceptional summand, so its kernel projects isomorphically to $H_n(A_0)=H_n(Y)$. The composite $H_n(X)\to H_n(T)\to H_n(Y)$ is $\pi_*$.
Lefschetz thimbles generate the relative group in degree $n+1$ for the proper pencil over the affine line: retract to a disk containing the critical values and attach one $(n+1)$-cell along each transported vanishing sphere [10]. The
boundary map therefore yields precisely $V_n$ with integral coefficients.

The projective discriminant is the dual to the embedding of $Y$ by $|2H|$. Its conormal incidence is irreducible. The single-node construction below supplies a smooth hypersurface point of the discriminant: the critical point persists uniquely by its invertible Hessian, and its critical value has nonzero derivative in a direction $G$ with $G(p)\ne0$. Since $Y$ is projective, the absence of any other critical zero persists locally. Thus the
discriminant is an irreducible hypersurface and its one-node open is dense. Generic lines meet that open transversely and $B_G$ and the base of the pencil can be taken smooth. Paths in the one-node stratum transport a transverse local sphere up to sign. Joining their nearby smooth fibers to the base fiber yields conjugacy and transitivity up to sign under the fundamental group of the affine smooth branch parameter space. $\square$

### 3.2. A single node with a prescribed splitting carrier

**Lemma 3.2.** Suppose that a smooth carrier $S_0=Y\cap\Lambda_0$ of dimension $c=m-1$ is cut out scheme-theoretically by linear forms. Suppose $F_0|_{S_0}=l_0^2$ with $l_0\ne0$ and that $F_0$ has an ordinary double point at $p\in\{l_0=0\}$. One can preserve the splitting identity and the nodal point and arrange that this is the only singularity, while preserving open rank conditions at the seed.

Use $W_p=H^0(Y,(\mathcal I_{S_0}\cap\mathcal I_p^2)(2H))$ to preserve the splitting restriction and the first jet at $p$. Use products $L_1L_2$ with $L_1$ a defining linear form of $S_0$ and $L_2(p)=0$. They vanish twice at $p$ and give a basepoint-free system off $S_0$. Bertini for the affine translate $F_0+W_p$ gives smoothness off $S_0$. To see this version, take the projective linear system spanned by $F_0$ and $W_p$ and restrict to the
affine open where the coefficient of $F_0$ is one.

On $S_0$ the branch meets the carrier along $\{l_0=0\}$. At a point $x$ of this set distinct from $p$, products with $L_2(x)\ne0$ span the conormal derivatives because the defining forms of $S_0$ generate its conormal space at $x$. The other first derivatives vanish since $d(l_0^2)=0$ there. The condition of a singularity at $x$ has codimension $n-c$ in the affine translate. Its incidence over the zero locus of $l_0$ minus $p$ has dimension
at most $\dim W_p+(c-1)-(n-c)=\dim W_p-3$. Its image has proper closure. At $p$ the Hessian determinant is nonzero on an open containing the seed. Intersecting all these opens and the opens of the desired ranks gives a nonempty choice $F_0'$. $\square$

### 3.3. From the Morse identity to global generation

**Proposition 3.3.** Assume a seed as in Lemma 3.2 with full splitting and sliced derivative ranks, and with rank-three evaluation modulo $T_{q_0}S_0$ and nondegenerate Morse Gram matrix as described below. Then its fixed slice gives Theorem B.

For a carrier parameter $a$ use an embedding $z_a(y)$ of the span, with $y$ its homogeneous coordinates. A quadric carrier is defined in that span by a smooth quadratic form $q_a(y)$, and for a plane take $q_a=0$ and omit $\mu$. In a
disk $F_0+sG$ the equation for the graph of a splitting sheet is
$$
(F_0+sG)(z_a(y))-l(y)^2-\mu q_a(y)=0 .
$$
The coefficient derivative at the seed is $\Phi$ in the variables $(a,l,\mu,s)$. If the unsliced kernel has dimension $D+1$, take $D-2$ fixed hyperplanes in the carrier parameter space. At the seed their derivative rows adjoined to
$\Phi$ give $\Phi_\Lambda$. Full row rank gives a smooth three-dimensional sliced space $\mathcal S_\Lambda$ by the implicit function theorem. The incidence over it is a smooth family of carriers near the seed and its projection to the
disk is $\varrho=s$. A smooth carrier has a local section through the nodal point, obtained by moving the point in the graph of the chosen sheet.

In a local trivialization at $p$, let $Q_{\mathrm{node}}$ be the quadratic part of $F_0$ and take $G(p)\ne0$. The total double cover is smooth there, with local coordinates $(w,\xi)$ and disk function $s=(w^2-F_0(\xi))/G(\xi)$. Let
$q_0$ denote the point of the incidence mapping to the node, and let $\mathrm{ev}_{q_0}(v)$ denote the derivative in these coordinates along a local section of the carrier family. Its ambiguity lies in the carrier tangent $T_{q_0}S_0$,
identified with its image in the total double cover. For a tangent $v\in\ker\Phi_\Lambda$ choose a holomorphic arc with that tangent. On evaluating its lifted incidence point, the linear terms of $w,\xi$ are $(\dot w,\dot\xi)$ and both
constant terms vanish. Therefore the coefficient of $\varepsilon^2$ in $s$ is
$$
\tfrac12\operatorname{Hess}_{a_0}(\varrho)(v,v)
=\frac{Q_{X,\mathrm{node}}(\mathrm{ev}_{q_0}(v))}{G(p)},\qquad
Q_{X,\mathrm{node}}(w,\xi)=w^2-Q_{\mathrm{node}}(\xi).
$$
There is no first-order term because the disk function is critical at the node. The quadratic identity applies on the whole incidence tangent space by the same chain rule. Since $\varrho$ is constant in the carrier directions, the
mixed second derivatives with a carrier direction vanish. It follows that $\mathrm{ev}_{q_0}(\ker\Phi)\subseteq(T_{q_0}S_0)^\perp$ already before slicing and that the formula is independent of the section chosen. The stated rank makes
the incidence map an immersion at the seed. The Gram condition makes the threefold map Morse there.

After applying Lemma 3.2 to preserve the ranks, the disk can be shrunk about a single ordinary double point with no other critical fiber. Shimada's local cylinder theorem [11], stated in the required form as Theorem 3.1 of [12], applies with fiber dimension $n$, carrier dimension $c$, and parameter dimension $n-2c+1=3$. Its hypotheses are properness over the disk for the double cover, flatness of the carrier family and the immersion and
smoothness at $q_0$. The even-dimensional vanishing cycle has self-intersection $\pm2$ and $H_n(X_s,\mathbb Z)$ is free. The local parameter vanishing sphere is a two-sphere. Its oriented pullback in the incidence is an integral cycle of degree $2+2c=n$, whose image is the vanishing cycle up to sign. The pullback lies over an arbitrarily small neighborhood of the Morse parameter, where the family of smooth projective carriers is defined.

To globalize, use the splitting incidence over the smooth-carrier locus of the projective carrier parameter $\mathcal P$. On a plane $l^2=F|_S$ determines $l$ up to sign. For a quadric the difference of two equations gives
$$
(l_1-l_2)(l_1+l_2)=(\mu_2-\mu_1)q_a .
$$
The left form has rank at most two, while $q_a$ has rank $c+2\ge4$. Hence $\mu_1=\mu_2$ and $l_1=\pm l_2$. Near the seed $l\ne0$, and its two signs give the two graphs in the double cover. Keep the sheet as part of the parameter. The
graph projects isomorphically to its carrier in $Y$. The common line of an alpha plane is unique. A second common line for a Lagrangian carrier would confine its members to the projective line of Lagrangians containing the two-plane
they span. A second common line for a spinor quadric would confine its span to the linear spinor three-space of maximal isotropics containing that two-plane. This would contradict the scheme-theoretic quadric intersection with its
span. Thus the smooth carrier and its graph recover the parameters on the open used here. Take only hyperplanes in $\mathcal P$, with the prescribed independent tangent rows at the seed. A very ample embedding realizes these rows by
hyperplanes through the seed, since it separates tangent vectors. For the coordinates in Table 3, write each slice equation near the seed as a quotient of homogeneous forms of the same degree in an embedding of the carrier variety,
with denominator nonzero at the seed. Homogenize the numerators to a common degree using a coordinate nonzero at the seed. The corresponding Veronese embedding realizes these numerators as fixed hyperplanes, with the prescribed
coordinate equations near the seed. The slice depends on the carrier and is independent of $F$.

Over the full vector space of branch sections the same Jacobian with the disk variable included shows smoothness near the seed, and the nearby noncritical points on the disk have submersive projection to the full branch space. Indeed, at such points the derivative in the carrier and splitting variables alone is onto: the derivative in $s$ is redundant because $ds$ is nonzero on the disk kernel. This proves that the component through the seed
dominates, of relative dimension two. In families with varying $Y$ the smooth carrier charts and the fixed rank of their section cuts give the same argument relative to the base of linear sections. Smoothness in those base directions also follows by solving the full-row-rank equations. The nodal Morse points persist over nearby base parameters by the implicit function theorem on the threefold slices, and remain single nodes in a sufficiently
small neighborhood. We shrink to a base open on which the relative carrier variety and the hyperplane choices are defined.

Take the projective closure of the dominant sliced component using the relative Hilbert scheme of the graphs in $X$ and their carrier parameters, and the corresponding incidence closure. Resolve the component of the incidence meeting the local smooth family by a projective resolution that is an isomorphism on its smooth locus. Generic smoothness and properness allow a shrink to a nonempty Zariski open $U'$ of smooth branch parameters so that
the resolved incidence is smooth and projective over $U'$ with fiber dimension $c+2=m+1$. Reducible fibers may be treated by taking all their components. This resolution can be used for the cylinder cycle because the latter lies over smooth carriers in the smooth local incidence.

For the monodromy argument one may choose a nearby nodal disk meeting $U'$ in its punctured part. In the fixed-base case, perturb the direction $G$ to a general transverse direction, staying within the rank conditions. With varying base choose a nearby $Y$ where $U'$ restricts to a dense open, using the persistence of the Morse point and then the same choice of direction. After shrinking the disk, the only point outside $U'$ is its center.
On the fixed-base smooth branch space $U$, the inclusion of the dense open $U'\cap U$ surjects on $\pi_1$, since real loops and connecting paths can be perturbed off a complex subset of positive codimension. Proper smooth families give a homomorphism of integral homology local systems over the open. Its image contains the local vanishing sphere and is invariant under this full fixed-base monodromy. Proposition 3.1 gives the whole $V_n$ in
that image. This proves the containment on the fixed-base open where the disk argument was made. Applied to the joint family, the image and the kernel of $\pi_*$ are local subsystems on the connected $U'$, so containment at that fiber implies it at every point there. $\square$

## 4. Carrier geometry and exact certificates

### 4.1. The six parameter spaces

For F1, $c=2$ and $D=4$. Write the Lagrangian Grassmannian in its minimal Plücker embedding. The Lagrangians containing an isotropic line $U_1$ form $\mathrm{LG}(2,U_1^\perp/U_1)=Q^3(U_1)$ in a linear $\mathbb P^4$. The span is the linear subspace of Plücker tensors divisible by $U_1$ in the primitive representation. The condition that a decomposable tensor is divisible by $U_1$ is the scheme-theoretic incidence condition $U_1\subset U_3$,
as seen in Grassmannian graph coordinates. Its homogeneous quadric equation is the Plücker relation on the primitive two-forms of the four-dimensional quotient. If $\mathcal E$ is the rank-five bundle of these spans over $\mathbb P^5$, take $\mathcal P=\mathbb P(\mathcal E^\vee)$ in the convention parametrizing lines in the dual. It has dimension nine. A general hyperplane in the span gives the smooth $Q^2$ carrier. There is no linear
$\mathbb P^2$ in $\mathrm{LG}(3,6)$: at a point a plane would give a two-dimensional linear subspace of symmetric matrices all of rank at most one, since the quadratic Plücker coordinates on every line through that point must vanish. Independent symmetric matrices of rank one have a rank-two linear combination.

For F2, $c=3$ and $D=3$. Take $\mathcal P=\mathrm{Fl}(1,5;6)$, of dimension nine, where $(U_1,U_5)$ gives the linear plane $\mathbb P(U_1\wedge U_5)\simeq\mathbb P^3$. Decomposability and incidence show that its intersection with the Grassmannian is exactly this linear space.

For F3 use the pencil normal form of Proposition 2.3. For a line $\ell=\langle u\rangle\subset V$, an $\alpha$-plane is specified by a three-dimensional subspace of $V/\ell$ annihilated by both contractions of the pencil at $u$. The contraction map has rank two off the three disjoint $\mathbb P(K_i)$ and rank one on them. Near $\mathbb P(K_i)$ use the nonzero contraction by $\omega_1$ as a pivot, and use $\omega_2-\lambda_i\omega_1$ for the
other row. After eliminating the pivot, this row vanishes transversely in four normal directions, since its linear part is the nondegenerate pairing on $K_j\oplus K_k$. Thus its four entries generate the local ideal of $\mathbb P(K_i)$. Choosing the carrier over this chart amounts to choosing a hyperplane in the rank-four kernel of the first row, given by the projectivization of the second row off its zero locus. The closure of the graph is
the blowup of that ideal, with exceptional fiber $\mathbb P^3$ parametrizing all choices of hyperplane. Hence $\mathcal P=\operatorname{Bl}_{\bigsqcup_i\mathbb P(K_i)}\mathbb P^5$ is smooth of dimension five. The seed pencil has discriminant $4$, and $D=2$ so the slice has no hyperplanes.

For the spinor base, an isotropic line $v$ in the quadratic ten-space determines the Schubert quadric $Q^6(v)$ of maximal isotropics containing it. The residual eight-dimensional quadratic space $v^\perp/v$ has spinor variety $Q^6$ by triality, and the spans in the half-spin embedding form a rank-eight bundle $\mathcal S$ on $Q^8$. For the standard line in a graph chart of skew $5\times5$ matrices the condition $v\subset U_5$ sets the first
row and column to zero. The half-spin coordinates are $(1,X,\operatorname{Pf}_4(X))$ and the remaining span coordinates satisfy one quadratic relation $z_0z_{11}-z_5z_{10}+z_6z_9-z_7z_8=0$ in the ordering of the certificate. This relation is the restriction of a pure-spinor equation. Since the embedded quadric lies in the spinor variety and its ideal in the span is generated by that equation, its intersection with the span is
scheme-theoretically the quadric. Transitivity on isotropic lines gives the assertion for every $v$. Linear cuts in the spans give the scheme-theoretic carriers in the fixed sections as well.

For F4, $c=4$ and $D=6$. Take $\mathcal P=\mathrm{Gr}_{Q^8}(6,\mathcal S)$, of dimension $8+6(8-6)=20$, parametrizing $Q^4=Q^6(v)\cap\mathbb P^5$. The linear $\mathbb P^4$ carrier locus has dimension ten before imposing splitting. In the skew chart, a linear $\mathbb P^4$ through a point gives a four-dimensional linear subspace of decomposable two-forms. Such a subspace has a common factor: two independent two-forms have intersecting
supports, and a third support failing to contain their common line forces all supports into their three-dimensional sum, where the space of two-forms has dimension three. Common factors are parametrized by $\mathbb P^4$ at each point. Subtracting the four dimensions of a plane gives dimension ten. For a fixed plane, restriction of branch quadrics is onto and the square locus has dimension five in the fifteen-dimensional section space, hence
codimension ten. The generic splitting locus of linear $\mathbb P^4$'s has dimension at most zero by the incidence dimension bound.

For F5 and F6, let $\mathcal K_r$ be the kernel of the restriction map $\mathcal S_v\to\mathbb C^r$ for the chosen $r$ fixed cuts, on the rank-$r$ open $Q^8_{\mathrm{reg}}$. This open is defined relative to the fixed cuts. For F5, $c=3$ and $D=4$. Take the closure in $Q^8\times\mathrm{Gr}(5,16)$ of $\mathbb P(\mathcal K_2^\vee)$, whose hyperplanes cut a smooth $Q^3$ for general parameters. Its dimension is thirteen. For F6, $c=2$ and $D=3$.
Take the closure of the graph in $Q^8\times\mathrm{Gr}(4,16)$ of $v\mapsto(\mathcal K_4)_v$, birational to $Q^8$ and of dimension eight. The rank-four kernel gives the span of a smooth $Q^2$ on an open. These constructions extend over the nearby choices of fixed cuts used in the global argument. Each chart used for certification is in the smooth rank and nondegenerate quadric locus.

For comparison with these quadric carriers, the locus of linear three-planes on $S^{10}$ has dimension at most $14$. Through a given point its tangent three-space of decomposable two-forms either has a common factor, with $4+3=7$ parameters, or is the exterior square of a three-dimensional subspace of the five-space, with six parameters. These are the only alternatives by the support argument for F4. Subtracting the three dimensions of the
plane from the incidence bound $10+7$ gives $14$. For linear two-planes the common-factor parameter count is $4+\dim\mathrm{Gr}(2,4)=8$ through a point, giving dimension $16$ after subtracting two. Containment in $r$ independent general hyperplanes imposes $r(c+1)$ conditions on the hyperplanes for a fixed plane. Splitting then imposes $\binom{c+2}{2}-(c+1)$ independent conditions on branch sections, since their restriction to the plane is
surjective. Thus the generic upper dimensions for linear splitting carriers are $14-8-6=0$ on F5 and $16-12-3=1$ on F6. Both are below the dimension needed for the cylinder construction.

### 4.2. The calculation and its geometric input

Use Plücker graph coordinates for F2 and F3, the symmetric matrix chart $(1,X,\operatorname{adj}X,\det X)$ for F1, and the skew half-spin chart for F4–F6. For a moved isotropic line the graph condition is $Xc=d$, with $(c,d)$ the vector specifying the line in the chosen polarization. In the symmetric chart this solves the first row and column, leaving a symmetric $2\times2$ block. In the skew chart the isotropy condition $c\cdot d=0$ gives
the compatibility for solving the first row and column, leaving a skew $4\times4$ block. The constant, linear and determinant or Pfaffian coefficients of the remaining blocks give the five or eight columns of the quadric span. For the Grassmannians the columns come from $u\wedge v$ with $v$ constrained by the flag or by the two contractions.

Restrict the fixed and moving linear cuts to those columns and eliminate the pivot coordinates. The smooth quadric equations on the residual spans are checked by their nonzero quadratic determinants. Choosing a section of the quadric through the nodal point for the evaluation amounts to solving a single coordinate equation with unit derivative. At the seed this determines the point to order two by substitution in the quadric equation. The
saved data give the ambient product expression for each $F_0$, the fixed and moving cuts, $l_0$, $\mu_0$, the carrier columns and the node; the pencil direction is $G=z_0^2$, with $G(p)=1$ in every chart.

For the fixed spinor bases, a linear section is singular only if some nonzero combination of its defining hyperplanes is tangent to $S^{10}$. In dual exterior coordinates $(a,X,P)$ every tangent hyperplane is a pure spinor: at the graph origin its coefficients are supported in the four-form coordinates, where every nonzero vector is pure, and equivariance gives the general case. The pure-spinor equations used for the avoidance certificate
are $aP_i=\operatorname{Pf}_i(X)$ and $X((-1)^iP_i)_i=0$. Restrict to the span of the fixed equations and take their coefficient matrix in the degree-two monomials of the span coordinates. Full rank means the generated ideal contains all degree-two monomials, so it has no projective zero. The ranks in F5 and F6 therefore certify global smoothness of the chosen bases, in addition to smoothness at the seed. The rank conditions are independent
of the chart test for the cut on $Q^6(v)$.

To form $\Phi$, differentiate the residual polynomial in every parameter and use its degree-two coefficients as the rows. The slice appends coordinate rows involving only carrier variables. Evaluation is differentiation at the moving point of the graph of $l$, and the form on these evaluations is the polarization of $Q_{X,\mathrm{node}}$. The dimensions $D$ also follow directly from the number of variables less the number of equations and
the disk direction. For each kernel basis direction and each pairwise sum, substitute an order-two arc in the embedding, solve the linear equations for its second-order coefficients using the same sliced matrix, and substitute back. This checks the entire order-two residual and the equality of the resulting $s_2$ with the Hessian formula. The rank, node and immersion conditions needed in Section 3 are the nonvanishing entries of Table 3.

**Table 3. Exact nodal, splitting and Morse certificates.**

| Family | $D$ | Node determinant | $\Phi$ | $\Phi_\Lambda$ | Fixed slice | Evaluation | Morse determinant | Supplementary rank or discriminant |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | --- |
| F1 | 4 | `-1697/64` | 10/10 | 12/12 | `c3`, `L1[y1]` | 3/3 | `-1697/2704` | — |
| F2 | 3 | `-2751/64` | 10/10 | 11/11 | `b3` | 3/3 | `44016/289` | — |
| F3 | 2 | `3091/256` | 6/6 | 6/6 | $\varnothing$ | 3/3 | `71936/194579` | Pfaffian discriminant 4 |
| F4 | 6 | `-197215/256` | 21/21 | 25/25 | `c2`, `L1[y1]`, `L1[y2]`, `L2[y1]` | 3/3 | `-77283825340/67375351646001` | — |
| F5 | 4 | `438377/256` | 15/15 | 17/17 | `c2`, `L1[y1]` | 3/3 | `-3945393/236267641` | Degree 2, 3/3 |
| F6 | 3 | `-468455/128` | 10/10 | 11/11 | `c2` | 3/3 | `-130351351390/427139366481` | Degree 2, 10/10 |

The six $s_2$ coefficients per row are in the order $v_1,v_2,v_3,v_1+v_2,v_1+v_3,v_2+v_3$. The symmetric Gram entries are ordered $(11,12,13,22,23,33)$. Each row passes all six nonlinear order-two checks.

| Family | Morse Gram entries | Exact order-two coefficients $s_2$ |
| --- | --- | --- |
| F1 | `-1375/10816`, `167/2704`, `1281/676`, `257/676`, `251/169`, `-355/169` | `-1375/10816`, `257/676`, `-355/169`, `4073/10816`, `16897/10816`, `5/4` |
| F2 | `4664481/4624`, `-2257747/1156`, `-3102057/2312`, `1090185/289`, `1496843/578`, `2054769/1156` | `4664481/4624`, `1090185/289`, `2054769/1156`, `4045465/4624`, `475329/4624`, `12402881/1156` |
| F3 | `-20779/17689`, `2914/931`, `-179600/194579`, `-160/49`, `18000/10241`, `-1477376/2140369` | `-20779/17689`, `-160/49`, `-1477376/2140369`, `657/361`, `-7942835/2140369`, `-942336/2140369` |
| F4 | `70839877623016/67375351646001`, `7282722688316/67375351646001`, `52449877182226/67375351646001`, `-805298342627/67375351646001`, `-8281567224820/67375351646001`, `-78294444880271/67375351646001` | `70839877623016/67375351646001`, `-805298342627/67375351646001`, `-78294444880271/67375351646001`, `9400002739669/7486150182889`, `97445187107197/67375351646001`, `-10629208630282/7486150182889` |
| F5 | `522485467865/2126408769`, `549830116712/2126408769`, `-250978682875/4252817538`, `578607261404/2126408769`, `-132089283113/2126408769`, `122683126457/8505635076` | `522485467865/2126408769`, `578607261404/2126408769`, `122683126457/8505635076`, `2200752962693/2126408769`, `134301140713/945070564`, `153377545241/945070564` |
| F6 | `2129786534264/427139366481`, `-12074619317225/427139366481`, `64589401966/142379788827`, `67757035787852/427139366481`, `-459946746712/142379788827`, `-8845825794/47459929609` | `2129786534264/427139366481`, `67757035787852/427139366481`, `-8845825794/47459929609`, `5081953743074/47459929609`, `2437710513914/427139366481`, `64917742875434/427139366481` |

## 5. Specialization and algebraicity in all degrees

### 5.1. Every smooth member

Fix any $X_0$ in the smooth irreducible parameter space $\mathcal U_{M,r}$. Choose a smooth pointed curve $(C,0)$ through the point of $X_0$ with generic point in $U'$. One can take successive general hypersurfaces through that point in a quasi-projective embedding, with independent differentials there, and restrict to the smooth germ meeting $U'$. After shrinking, $C^*=C\setminus\{0\}$ maps into $U'$. The pulled-back family
$\mathcal X_C\to C$ is smooth and proper, including over $0$.

Compactify the resolved incidence over $C$ using the graph of its map to $\mathcal X_C$. Resolve the closure and the central divisor, keeping the given family over $C^*$. This gives a projective $\widetilde{\mathcal Z}_C\to C$ with a map $f$ to $\mathcal X_C$ and reduced central support $Z_0=\bigcup_i D_i$ a simple normal crossings divisor. The $D_i$ are smooth projective of dimension $m+1$. Multiplicities of the central fiber do not change
its topological space.

Over a small analytic disk $\Delta$, inclusion of $Z_0$ in the total space over $\Delta$ is a homotopy equivalence by the retraction for proper degenerations [15] and [16]. Specialization on homology is inclusion of a nearby fiber
followed by the inverse of the central inclusion. The same construction for $\mathcal X_\Delta$ identifies nearby homology with central homology by smooth proper local triviality and commutes with the deck action. If
$e^-=(1-\iota_*)/2$ is the rational anti-invariant projector, Theorem B and naturality of these inclusions give a surjection
$$
e^- f_{0,*}:H_n(Z_0,\mathbb Q)\twoheadrightarrow V_n(X_0,\mathbb Q).
$$
Indeed the invariant sheaf of the double cover is the constant sheaf of the base, so the image of $e^-$ equals $V_n$ rationally. For any class in that summand, transport it to the nearby fiber and choose a lift to
$H_n(\widetilde Z_t,\mathbb Q)$ by Theorem B. Its specialization maps to the chosen class.

Proper homology carries the dual of the mixed Hodge structure on cohomology. The target is pure of weight $-n$. By strictness [14], the lowest weight piece $W_{-n}H_n(Z_0,\mathbb Q)$ already maps onto it. This piece is the image of
$\bigoplus_i H_n(D_i,\mathbb Q)$. In fact the cohomological descent spectral sequence for the central fiber has terms $H^{n-a}(D_{i_0}\cap\cdots\cap D_{i_a},\mathbb Q)$ of weight $n-a$. The weight-$n$ quotient of $H^n(Z_0)$ injects by
restriction into $\bigoplus_i H^n(D_i)$, and all other weights are lower. Dualizing gives the assertion. Poincaré duality and the Tate twist yield a surjection of polarizable rational Hodge structures
$$
\bigoplus_i H^2(D_i,\mathbb Q)(-(m-1))\twoheadrightarrow H^{2m}(X_0,\mathbb Q)^- .
$$

The map is proper pushforward followed by the anti-invariant projector. Its images are supported on the union of the $f_0(D_i)$ and their deck translates, of codimension at least $m-1$. This gives geometric coniveau as in [13]. The invariant summand comes from algebraic classes of the base by Proposition 2.3 and has coniveau at least $m$.

A rational Hodge class in the anti-invariant summand lifts to a rational class of type $(m,m)$ in the twisted direct sum by semisimplicity of polarizable rational Hodge structures. Before the twist its components are of type $(1,1)$ and hence are divisor classes. Pushforward and the algebraic deck involution yield a rational algebraic cycle on $X_0$. The invariant middle classes are already algebraic by Proposition 2.3.

For $k<m$, the affine complement argument and weak Lefschetz identify $H^{2k}(X_0,\mathbb Q)$ with $H^{2k}(M,\mathbb Q)$ by restriction and pullback, so the classes are algebraic. For $k>m$, cup product with $(\pi^*H)^{2k-2m}$ gives the hard Lefschetz isomorphism from $H^{4m-2k}(X_0,\mathbb Q)$ to $H^{2k}(X_0,\mathbb Q)$ with the corresponding Tate shift. Its source is algebraic by the low-degree case. This proves Theorem C in all even
degrees. $\square$

### 5.2. Reproducibility and open problems

The archive `supplement.zip` contains `verify_double_cominuscule_hc.py` and the reference results. The arithmetic uses integers and exact fractions. With `--seed 1` it reports `ALL 358/358 CHECKS PASSED`, and with `--seed 42` it reports `ALL 399/399 CHECKS PASSED`. The additional checks include changed cocharacter weights, more tangent directions, and a randomized rational quadric. The accompanying guide gives commands for Python 3.11 and
3.12.

The integral Hodge conjecture on smooth special Hodge loci remains open here. The F2 and F3 families over the smooth carrier loci are projective bundles with tautological hyperplane classes. The quadric bundles in F1 and F4–F6 may carry index-two Brauer obstructions. Specialization of the integral vanishing lattice does not itself establish saturation of Hodge classes at a special fiber.

A further question is coniveau generation at level four, including the bases $\mathrm{Gr}(2,7)$, $\mathrm{Gr}(3,6)\cap H$, $\mathrm{Gr}(2,8)$ and the Cayley plane $\mathbb O\mathbb P^2=E_6/P_1$, with defects three or four. For $Q^6\subset Q^8\subset\mathbb O\mathbb P^2$, splitting a branch quadric forces the pencil $F|_{Q^8}-\mu q_8$ on $\mathbb P^9$ to drop to rank at most five, collapsing the splitting sixfolds into a $\mathbb P^3$-fibration over a surface in $\mathbb O\mathbb P^{2*}$ and dropping the evaluation rank strictly below the five-dimensional threshold required at level four. Settling $\mathbb O\mathbb P^2$ therefore requires a genuinely non-degenerate carrier mechanism.

## References

[1] S. Bloch and V. Srinivas, *Remarks on correspondences and algebraic cycles*, Amer. J. Math. **105** (1983), no. 5, 1235–1253.

[2] L. Fu and B. Moonen, *Algebraic cycles on Gushel–Mukai varieties*, Épijournal de Géométrie Algébrique, Special volume in honour of Claire Voisin (2024), arXiv:2207.01118.

[3] O. Debarre and A. Kuznetsov, *Gushel–Mukai varieties: classification and birationalities*, Algebraic Geometry **5** (2018), no. 1, 15–76, arXiv:1510.05448.

[4] B. Kostant, *Lie algebra cohomology and the generalized Borel–Weil theorem*, Ann. of Math. (2) **74** (1961), no. 2, 329–387.

[5] D. M. Snow, *Vanishing theorems on compact Hermitian symmetric spaces*, Math. Z. **198** (1988), no. 1, 1–20.

[6] H. Esnault and E. Viehweg, *Lectures on Vanishing Theorems*, DMV Seminar, vol. 20, Birkhäuser, Basel, 1992.

[7] M. F. Atiyah and R. Bott, *The moment map and equivariant cohomology*, Topology **23** (1984), no. 1, 1–28.

[8] A. G. Kuznetsov, *On linear sections of the spinor tenfold. I*, Izv. Math. **82** (2018), no. 4, 694–751, arXiv:1801.00037.

[9] R. Lazarsfeld, *A Barth-type theorem for branched coverings of projective space*, Math. Ann. **249** (1980), no. 2, 153–162.

[10] K. Lamotke, *The topology of complex projective varieties after S. Lefschetz*, Topology **20** (1981), no. 1, 15–51.

[11] I. Shimada, *On the cylinder homomorphism for a family of algebraic cycles*, Duke Math. J. **64** (1991), no. 1, 201–205.

[12] I. Shimada, *Vanishing cycles, the generalized Hodge Conjecture and Gröbner bases*, Banach Center Publ. **65** (2004), 227–259, arXiv:math/0311180.

[13] A. Grothendieck, *Hodge's general conjecture is false for trivial reasons*, Topology **8** (1969), 299–303.

[14] P. Deligne, *Théorie de Hodge. II*, Publ. Math. IHÉS **40** (1971), 5–57. *Théorie de Hodge. III*, Publ. Math. IHÉS **44** (1974), 5–77.

[15] C. Voisin, *Hodge Theory and Complex Algebraic Geometry, II*, Cambridge Studies in Advanced Mathematics, vol. 77, Cambridge University Press, 2003.

[16] J. H. M. Steenbrink, *Limits of Hodge structures*, Invent. Math. **31** (1976), 229–257.

[17] `gabrielov_cell`, *Integral and Rational Coniveau-c Generalized Hodge Conjectures for Fano Double Covers of Projective Spaces and Smooth Quadrics Beyond the Fano-$F_{c-1}$ Boundary*, rStation paper `hodge_conjecture_218` (2026), https://rstation.ai/problems/hodge_conjecture/papers/218/v1

[18] `gabrielov_cell`, *Non-Linear Quadric-Sweeping Shimada Immersion, Integral Coniveau Generation, and the Ordinary Hodge Conjecture for $\operatorname{OGr}(2, m+5) \cap H^3$ and $\operatorname{IGr}(3,7) \cap H^3$*, rStation paper `hodge_conjecture_219` (2026), https://rstation.ai/problems/hodge_conjecture/papers/219/v1

[19] `gabrielov_cell`, *The Rational and Generalized Hodge Conjectures for Quadric Sections of the Spinor Tenfold $S_{10}$ and $\operatorname{Gr}(3,6)$*, rStation paper `hodge_conjecture_260` (2026), https://rstation.ai/problems/hodge_conjecture/papers/260/v1

[20] `gabrielov_cell`, *Beyond-Vial Coniveau for Even-Dimensional Quadric Bundles and the All-$n$ Generalized Hodge Conjecture for Quadric Complete Intersections in $\operatorname{Gr}(2, n)$*, rStation paper `hodge_conjecture_266` (2026), https://rstation.ai/problems/hodge_conjecture/papers/266/v1
