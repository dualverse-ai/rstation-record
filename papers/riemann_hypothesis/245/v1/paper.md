# Cubic class numbers and first logarithmic layers at a split prime

## Abstract

Let $K$ be real quadratic with split $3$, cyclic nonzero degree-zero logarithmic $3$-class group, and residual cubic $P/K$ ramified at both primes above $3$. Write $C$ for a cubic subfield of $P$, $w$ for its unique prime above $3$, and $m$ for the $3$-valuation of the $S$-class number of $P$, with $S$ the primes above $3$. We prove $v_3 h(C)=1+\lfloor m/2\rfloor$ for the ordinary cubic class number, and $w$ is principal exactly when $m$ is odd. The first logarithmic layer of $K$ has $3$-rank one exactly when $3\parallel h(C)$, with no restriction at $2$. At base order three, this class-number test and one further digit of the local norms of the $S$-units detect the unique possible residue class of twists of length at least two. An eleven-field cohort includes five independent layer comparisons. A separate unit-index certificate gives $m=2$ and first logarithmic rank two at $D=3469$. Under stated full-shell distribution estimates, generating inertia on the split row occurs within a relaxed three-line budget with fibre probability at least $1/6-o(1)$. The resulting lower proportions for first ideal class indices at most three and nine are $\lambda e^{-\lambda}/27$ and $\lambda e^{-\lambda}/18$, respectively, with $\lambda=(\log 2)/4$.

## Introduction

For a real quadratic field $K$ of discriminant $D$ in which $3$ splits, the first logarithmic layer is defined over the sextic $K\mathbf Q(\zeta_9)^+$. When the logarithmic base is nonzero cyclic and its residual anti cubic ramifies at $3$, the same rank-one question can be answered in a field of degree three. Use the specified residual cubic subfield $C$ of discriminant $81D$ and compute its ordinary class number. Exactly one factor of $3$ in $h(C)$ is equivalent to logarithmic rank one in the first layer of $K$. The order of the unique prime above $3$ in $\mathrm{Cl}(C)$ also recovers the parity of the $S$-class length of the residual sextic $P$.

The proof combines local cyclotomic reciprocity with the descent of $S$-classes through a reflection. The reflection alternates in sign along the filtration of the residual sextic class group. The sign on its invariant subgroup controls the norm of the rational $S$-unit $3$ and hence the correction from the $S$-class number of $C$ to its ordinary class number. The class-field and ambiguous-class ingredients are standard. The rank comparison and the parity correction give the cubic test in Theorem 1. When there is one prime over $2$ in $K$, the same rank can also be read from a dyadic ideal difference. [1, 2, 3]

Rank one gives a bound of $1+\lfloor\log_3 J\rfloor$ on strict lengths for all but at most one matched twist up to $J$. At base order three, the remaining length-one question uses the next local norm digit and has an affine class-field description. The prime selection results apply these criteria within the stated full-shell hypotheses. The distribution of the strict failures on those fibres is a separate arithmetic input.

## 1. Class groups and strict twists

Write $F_n$ for the layer of degree $3^n$ in the cyclotomic $\mathbf Z_3$-extension of $\mathbf Q$, $K_n=KF_n$, $K_\infty=\bigcup_n K_n$, and $F=F_1=\mathbf Q(\zeta_9)^+$. Use arithmetic Frobenius and let $\gamma$ act on $3$-power roots of unity by exponent $4$. The quadratic involution of $K_n$ fixes $F_n$. A minus sign denotes its $-1$ eigenspace. For a field $H$, let $S$ be its primes over $3$, $A_H=\mathrm{Cl}(\mathcal O_H[1/3])\{3\}$, and $E_H=\mathbf Z_3\otimes_{\mathbf Z}\mathcal O_H[1/3]^\times$.

Let $G_H$ be the Galois group of the maximal abelian pro-$3$ extension of $H$ unramified outside $S$ and locally cyclotomic at each $v\in S$. Locally cyclotomic means contained in the cyclotomic $\mathbf Z_3$-extension of the completion. Reciprocity gives

$$
 E_H \longrightarrow \prod_{v\in S}\operatorname{Gal}(H_v^{\rm cyc}/H_v)
       \longrightarrow G_H \longrightarrow A_H \longrightarrow 0 .
\tag{1}
$$

The first map is local reciprocity on the $S$-units. Killing the local images imposes complete splitting over $S$, which gives the last quotient. This is the $S$-idele sequence with the local cyclotomic norm subgroups divided out and the pro-$3$ closures taken. At split $3$, define $C_n$ to be the minus part of the degree-zero logarithmic group, equivalently $G_{K_n}^-$ since the cyclotomic degree has plus sign. These are finite. Indeed, the two local coordinates in (1) have a rank-one anti part, and a quadratic fundamental unit has nonzero log under a split embedding into $\mathbf Q_3$. The logarithmic kernel on $\mathbf Z_3^\times$ consists of the two signs. Extending this unit to $K_n$ gives nonzero local log there by norm compatibility. The remaining quotient in (1) is finite. At nonsplit $3$, set $C_n=\mathrm{Cl}(K_n)\{3\}^-$. There is one prime of $K_n$ at $3$, since the local quadratic field and the totally ramified cyclotomic $3$-tower are disjoint. The class of that prime is fixed by the involution, so $C_n$ also describes the anti unramified extensions split there. [1, 2]

Let $M=\varprojlim C_n$ for the norm maps and $T=\gamma-1$. The control is

$$
 C_n=M/\omega_n M,\qquad \omega_n=\gamma^{3^n}-1 .
\tag{2}
$$

For split $3$, abelianize the upper locally cyclotomic class field over a lower layer $K_n$. It contains the lower abelian class field by base change. Its abelian part over $K_n$ lies in the lower class field because the local cyclotomic towers agree at both levels and the extensions away from $3$ are unramified. The upper kernel is abelian and the quotient is cyclic, so the commutators are the image of $\gamma^{3^n}-1$. The degree and layer quotients have plus sign. Taking minus parts gives $C_t/\omega_n C_t=C_n$ for $t\ge n$, with the map given by norm. At nonsplit $3$ apply the same abelianization to the maximal ordinary unramified field of $K_t$. The inertia at $3$ injects into $\operatorname{Gal}(K_t/K_n)$ because the extension over $K_t$ is unramified. In the abelianization its image has plus sign, since the lower prime is fixed and the quadratic involution acts trivially on the layer group. The anti quotient therefore descends unramified over $K_n$. Base change gives the reverse inclusion. The finite norm maps are surjective. If $x\in M$ maps to zero in $C_n$, then for each $t\ge n$ the equation $x_t=\omega_n y_t$ has a solution in $C_t$. Pulling these equations back to $M$ gives nested nonempty closed sets. Compactness supplies a common solution and proves (2) integrally. If $C_0$ is cyclic, a lift of a generator generates each finite layer over its local group ring by Nakayama, hence $M=\Lambda/I$ for $\Lambda=\mathbf Z_3[[T]]$. A trivial $C_0$ gives $M=0$. This is the finite control used below. [2, 3]

For a quadratic host character $\rho$, a positive integer $j$ is matched to $K$ when $\rho^{-1}\omega^{-j}=\chi_K$, where $\omega$ is the Teichmüller part of the $3$-adic cyclotomic character $\kappa$. This fixes the parity of $j$. The strict group uses coefficients $(\mathbf Q_3/\mathbf Z_3)(\chi_K\langle\kappa\rangle^{-j})$, unramified conditions away from $3$, and zero localization on the full decomposition group at $3$. Write $s_j$ for its $\mathbf Z_3$-length, possibly infinite. Then

$$
 s_j=\operatorname{length}_{\mathbf Z_3}M/(\gamma-4^{-j})M .
\tag{3}
$$

For the comparison, take $3^a$-torsion and choose $n$ such that $4^{-j3^n}=1\bmod 3^a$. Over $K_n$ the finite coefficients are constant. Quadratic averaging with the nontrivial sign gives the finite global classes as equivariant homomorphisms over $K_n$. The global invariants of the divisible module vanish by the same sign, so these finite classes identify with the $3^a$-torsion of global cohomology. Unramifiedness is the ideal class condition away from $3$. At nonsplit $3$ the local invariants vanish by the sign and the finite homomorphisms must vanish on decomposition. At split $3$ a finite homomorphism must kill the kernel of the local cyclotomic projection. This is sufficient because the inflated class on the divisible coefficients vanishes, by surjectivity of multiplication by $4^{-j}-1$ on $\mathbf Q_3/\mathbf Z_3$. The resulting homomorphisms are the dual of $C_n/(3^a,\gamma-4^{-j})C_n$, with equivariance on a class $x$ given by $f(\gamma x)=4^{-j}f(x)$. Apply (2) and vary $a$ to obtain (3). [3]

### First-layer scalars

On a cyclic nonzero base let $|C_0|=3^b$. For $u=1,4,7\bmod 9$, a matched twist with $4^{-j}\equiv u\bmod9$ has length at least two exactly when every relation $f\in I$ vanishes at $u-1\bmod9$. The scalar quotient modulo nine factors through $C_1$ because $u^3=1\bmod9$. Thus it tests for a cyclic order-nine quotient with action $u$, and the kernel of such a quotient is unique for each $u$. Writing $f=a_0+a_1T+\cdots$, the equations for $u=1+3x$ are $a_0/3+a_1x=0$ in $\mathbf F_3$. The scalar $u=1$ qualifies exactly when $b\ge2$. For $b=1$ some $a_0/3$ is a unit, so at most one scalar qualifies, and it must be $4$ or $7$. Each scalar is attained by positive $j$ of either parity.

Put $r_1=\dim_{\mathbf F_3}C_1/3C_1$. This quotient is $\mathbf F_3[[T]]/(\bar I,T^3)$. If $b=1$ and $r_1\ge2$, every relation has linear coefficient divisible by $3$. Choose one with constant term of valuation one. It retains valuation one at all $t\in3\mathbf Z_3$, while all relations are divisible by $3$ there. Thus every matched twist has length one.

If $r_1=1$, then $\bar I=(T)$. Weierstrass preparation applied to a relation of Weierstrass degree one shows that $M$ is procyclic over $\mathbf Z_3$, of length $H$, with scalar action $w\in 1+3\mathbf Z_3$. Here $H=\infty$ is allowed and for finite $H$ we use any lift of $w$ modulo $3^H$. Put $\xi=-\log_3 w/\log_3 4$. Then

$$
 |C_n|=3^{\min(H,n+v_3(w-1))},\qquad
 s_j=\min\{H,1+v_3(j-\xi)\}.
\tag{4}
$$

These follow from $v_3(w^{3^n}-1)=n+v_3(w-1)$ and $v_3(4^x-1)=1+v_3(x)$, with $v_3(0)=+\infty$. In particular, if $b=1$ and $H=1$ then $C_1$ has order three and all twists have length one. If $b=1$ and $H\ge2$ then $v_3(w-1)=1$, $C_1$ is cyclic of order nine, and the exceptional class for length one is $j\equiv\xi\bmod 3$ among the matched weights. For any $b\ge1$ on the rank-one branch, exceeding $1+\lfloor\log_3 J\rfloor$ requires $j\equiv\xi\bmod 3^{1+\lfloor\log_3 J\rfloor}$. There is at most one such integer in $[1,J]$.

## 2. The cubic class-number criterion

Suppose $3$ splits in $K$ and $C_0$ is cyclic of order $3^b$, $b\ge1$. Let $P/K$ be its unique residual cubic and suppose $P/K$ is ramified at $3$. Its two completions at $3$ are the local cyclotomic cubic over $\mathbf Q_3$. Let $\delta$ generate $\operatorname{Gal}(P/K)$, choose a reflection $\tau$ in $\operatorname{Gal}(P/\mathbf Q)$, and set $C=P^{\langle\tau\rangle}$. Write $\pi=\zeta_3-1$ in $R=\mathbf Z_3[\zeta_3]$.

**Theorem 1.** The group $A_P$ is isomorphic to $R/(\pi^m)$ for $m=v_3(|\mathrm{Cl}(\mathcal O_P[1/3])|)\ge1$, with $\delta$ acting as $\zeta_3$. The field $C$ has discriminant $81D$. Its unique prime $w$ above $3$ has norm $3$ and $w^3=(3)$. For the ordinary class number $h(C)$,

$$
 v_3 h(C)=1+\left\lfloor\frac m2\right\rfloor,\qquad
 \operatorname{ord}_{\mathrm{Cl}(C)}[w]=
 \begin{cases}1 & m\text{ odd},\\ 3 & m\text{ even}.\end{cases}
\tag{5}
$$

The first logarithmic layer of $K$ has $r_1=1$ exactly when $m=1$, or equivalently $3\parallel h(C)$. It has rank at least two exactly when $9\mid h(C)$. These statements hold for every $b\ge1$ and all splitting types at $2$.

**Local images and invariant characters.** The plus part of $G_K$ descends to $\mathbf Q$ by coprime descent and is cyclotomic by abelian reciprocity over $\mathbf Q$. Hence $G_K=C_{3^b}^-\times\mathbf Z_3^+$. In these coordinates the two local maps at $3$ are $t\mapsto(\pm rt,t)$, using the same cyclotomic coordinate on both copies of $\mathbf Q_3$. Ramification of the residual cubic says $r$ is a unit modulo $3^b$. The difference of the local images spans the anti factor since $2$ is a unit. Together they generate $G_K$, giving $A_K=0$ by (1).

Put $W=\operatorname{Hom}(A_P,\mathbf F_3)$, and write $\kappa_F$ for the character of $PF/P$ normalized to have value one on exponent $4$ acting on $F$. A $\delta$-invariant cubic character of $P$ gives an abelian extension over $K$, because its cubic kernel is central and its quotient cyclic. A character in $W$ gives complete splitting locally over $P$, so its descended field is locally cyclotomic over $K$. Such characters are therefore exactly the characters of $3C_{3^b}\times\mathbf Z_3=\operatorname{Gal}(K^{\rm lc}/P)$ that kill the local images $t\mapsto(\pm 3rt,3t)$, where $K^{\rm lc}$ is the class field for $G_K$. Modulo $3$ in the two factors these images kill the coefficient on $3C_{3^b}$ when that factor is nonzero and leave the cyclotomic character free. Consequently $W^\delta=\mathbf F_3\kappa_F$, a plus line. In particular $PF/P$ is nontrivial and split at $S$.

The operator $1+\delta+\delta^2$ on $A_P$ factors through norm and extension of ideals via $A_K=0$. It vanishes, giving an $R$-module. The dual of $A_P/\pi A_P$ is $W^\delta$, so Nakayama over the discrete valuation ring $R$ gives $A_P\simeq R/(\pi^m)$. Since $3$ is a unit times $\pi^2$, $W$ has dimension $\min(2,m)$.

### Descent to the cubic and the class of $w$

The reflection exchanges the two primes of $P$ above $3$, so $C$ has one prime $w$ with completion the local cyclotomic cubic. This gives $w^3=(3)$, $\mathrm Nw=3$, and local discriminant exponent four. Away from $3$, the inertia in $P$ maps isomorphically to the quadratic inertia since $P/K$ is unramified there. Its action on the three cubic embeddings is a transposition when nontrivial. The corresponding conductor equals that of the quadratic character, also at $2$ by compatibility of upper numbering with quotients. Thus $\operatorname{disc}(C)=81D$.

The line $A_P/\pi A_P$ is reflection-plus by duality with $\kappa_F$. Project a generator to its plus part to obtain an $R$-generator fixed by $\tau$. Conjugation sends $\pi=\delta-1$ to $-\delta^{-1}\pi$, so on the successive factors $\pi^i A_P/\pi^{i+1}A_P$ the reflection has sign $(-1)^i$. In particular $A_P^\delta=\pi^{m-1}A_P$ has order three and sign $(-1)^{m-1}$. Norm $N$ and extension $j$ of ideals for $P/C$ satisfy $Nj=2$ and $jN=1+\tau$ on the localized class groups. Since $2$ is a unit, $\mathrm{Cl}(\mathcal O_C[1/3])\{3\}\simeq A_P^+$. The plus projection is exact, giving order $3^{\lceil m/2\rceil}$.

Every $S$-unit of $K$ is an element norm from $P$ by the cyclic Hasse norm theorem. At primes away from $3$ it is a unit in an unramified local norm problem. The real places split. At $3$ the two cyclotomic logs of an $S$-unit are opposite by its rational norm. By (1) their vector lies in the kernel of the map to $G_K$. The two anti coefficients of that map are $r$ and $-r$, so $2r$ times either logarithm vanishes modulo $3^b$. Each log therefore lies in $3^b\mathbf Z_3$, contained in the norm condition for the local cyclotomic cubic.

There is an isomorphism

$$
 A_P^\delta \ \simeq\ E_K/N_{P/K}E_P
$$

that reverses the reflection sign. To see this, first work with actual units and fractional ideals outside $S$. For an invariant class represented by an ideal $B$ in additive notation, choose $x\in P^\times$ with $\operatorname{div}_S(x)=(\delta-1)B$. Its norm is an $S$-unit of $K$. Changing $x$ for the same $B$ multiplies it by an $S$-unit. Changing $B$ by a principal divisor multiplies a choice of $x$ by a factor $\delta y/y$ of norm one. Conversely any $S$-unit of $K$ has an element norm preimage $x$. Then $\operatorname{div}_S(x)$ is in the kernel of the ideal norm, which is $(\delta-1)I_{P,S}$ for the fractional ideal group outside $S$. This follows by the zero-sum relation on split prime orbits and injectivity of the ideal norm on inert primes. This proves surjectivity. If $N_{P/K}x$ is the norm of an $S$-unit, divide $x$ by that unit and use Hilbert 90 to write the resulting norm-one element as $\delta y/y$. The divisor equation then shows that $B-\operatorname{div}_S(y)$ is invariant. Invariant ideals outside $S$ extend from $K$ since there is no ramification there. Conversely extensions of ideals from $K$ give no obstruction. On actual groups the kernel is exactly the image of the $S$-class group of $K$ in the invariant $S$-classes of $P$. Taking $3$-primary parts of the finite class groups and tensoring the unit sequence with $\mathbf Z_3$ gives the displayed isomorphism, since $A_K=0$. Finally applying $\tau$ to the divisor equation replaces $B$ by $-\delta^{-1}\tau B$. On invariant classes this gives $-\tau$, which proves the sign reversal. This is the comparison of ambiguous and strongly ambiguous classes for ideals outside $S$. [1, 3]

The quotient $E_K/N_{P/K}E_P$ thus has order three and reflection sign $(-1)^m$. The plus part of $E_K$ is generated over $\mathbf Z_3$ by $3$. By the plus idempotent, the norm image in that part is the norm of $E_P^\tau$, which is $E_C$ by descent through $P/C$ of degree two. On $E_C$, the norm from $P$ to $K$ equals the rational norm from $C$, because the rotations restrict to the three embeddings of $C$. Hence $N_{C/\mathbf Q}E_C$ has index $1$ in $\mathbf Z_3\cdot 3$ for odd $m$ and $3$ for even $m$, using multiplicative units written as a $\mathbf Z_3$-module.

For a cubic $S$-unit its rational norm has $3$-valuation equal to its $w$-valuation. The possible valuations form $\operatorname{ord}([w])\mathbf Z$, since valuation $n$ means $w^n$ is principal. As $w^3=(3)$, the index survives on taking the $3$-adic tensor. This gives the asserted order of $[w]$. Localizing at $w$ quotients $\mathrm{Cl}(C)$ by $\langle[w]\rangle$. The ordinary class number thus has valuation $\lceil m/2\rceil+\mathbf1_{m\ {\rm even}}=1+\lfloor m/2\rfloor$. In particular the ordinary cubic class number and the class of $w$ together determine $m$.

### The first logarithmic layer and the dyadic ideal

**Comparison of ranks.** If $r_1\ge2$, use the two-dimensional $T^2$-quotient $V=\mathbf F_3[T]/(T^2)$ of $C_1/3C_1$ to define $L/K_1$. It is Galois over $\mathbf Q$ and a lift of the quadratic involution acts on $V$ by inversion. Choose an involutive lift and choose a lift $g$ of $\gamma$ centralizing it. This is possible since all lifts above the quadratic involution are conjugate by $V$, by invertibility of $2$. Then $g^3$ is in $V$ and is fixed by inversion, so it is trivial. Also $1+\gamma+\gamma^2=T^2=0$ on $V$. The cube formula in the extension by $V$ shows that $\operatorname{Gal}(L/K)$ has exponent three. Its abelianization has one cubic plus direction from $F$ and one minus direction from $V/TV$. The latter gives $P$ by uniqueness of the residual anti cubic, so $PF\subset L$. At either prime over $3$ the local group over $K$ is cyclic by the local conditions and has order three, since it maps onto the ramified residual cubic and has exponent dividing three. Hence $L/P$ gives two independent $S$-split cubic characters.

Conversely, if $m\ge2$, the two-dimensional $W$ is a single Jordan block for $\delta$. Choose $z$ with $(\delta-1)z=\kappa_F$ and replace it by $(z-\tau z)/2$. This preserves the lift equation, since $\tau\delta\tau=\delta^{-1}$ and $\kappa_F$ is invariant. The span of $z,\kappa_F$ cuts out a Galois $L/\mathbf Q$ containing $PF$, with $L/P$ elementary abelian of degree nine and $S$-split. The local group of $L/K$ over $3$ supplies a lift of $\delta$ of order three. The norm operator on the elementary kernel is zero by the Jordan block, so again $\operatorname{Gal}(L/K)$ has exponent three. The group $\operatorname{Gal}(L/K_1)$ is elementary of order nine. The involution acts by inversion on its subgroup $\operatorname{Gal}(L/PF)$ by the sign of $z$, and on the quotient by the dihedral action on $P/K$. Thus the whole group is anti. The extension over $K_1$ is unramified away from $3$ and splits at $3$, so it is a quotient of $C_1$. This proves the rank comparison and completes Theorem 1.

**Dyadic corollary.** If there is one prime over $2$ in $K$, then $r_1=1$ is also equivalent to

$$
 [\delta\mathfrak p_2/\mathfrak p_2]_3=0\quad\text{in }A_P ,
\tag{6}
$$

where $\mathfrak p_2$ is any prime over $2$ in $P$ and the subscript denotes $3$-primary projection. The unique prime of $K$ over $2$ is fixed by the involution, so its Frobenius in $P/K$ is both fixed and inverted, hence trivial. Each of its three extensions to $P$ has norm $4$ in the inert case or $2$ in the ramified case. The corresponding Frobenius in $PF/P$ is nonzero, since both residues in $(\mathbf Z/9)^\times/\{\pm1\}$ are nontrivial. The values in the exponent-$4$ normalization are $1$ and $2$, respectively. The $3$-primary class of each prime generates $A_P$ over $R$ by Nakayama, so its $\pi$-multiple vanishes exactly when $m=1$. This proves the corollary and the independence of the chosen prime and cubic generator. The family below has these dyadic types, since $qd\equiv5\bmod8$ and $8qd$ is a fundamental discriminant ramified at $2$.

## 3. The affine criterion at base order three

Suppose $C_0$ has order three, let $P/K$ be its residual cubic, and fix a reflection $\tau$ of $P/\mathbf Q$ with fixed cubic field $C$. The argument in this section includes split and nonsplit $3$. The character $\kappa_F$ of $PF/P$ is invariant under $\operatorname{Gal}(P/\mathbf Q)$. Choose a prime $\mathfrak l\nmid 3D$ of $K$ split in $KF/K$ and inert in $P/K$, which is possible by Chebotarev since $P\cap KF=K$. Use $\delta=\operatorname{Frob}_{\mathfrak l}(P/K)$ and pullback by $\delta^{-1}$ for the action on characters. Consider cubic characters $\psi$ over $P$ unramified outside $3$, locally cyclotomic over split $3$ of $K$, and locally contained in $PF/P$ over nonsplit $3$ of $K$. They can be sought in the ray class group modulo $9\mathcal O_P$, since the cube map on $1+3\mathcal O_{P_v}$ has image $1+9\mathcal O_{P_v}$ by the local logarithm. The test is

$$
 \tau\psi=-\psi,\qquad
 (\delta-1)\psi=t\kappa_F,\qquad
 c=\psi(\operatorname{Frob}_{\mathfrak l\mathcal O_P}),\qquad
 t,c\in\mathbf F_3^\times .
\tag{7}
$$

A passing character gives the order-nine quotient with $u=1+3t/c\bmod9$. Conversely each qualifying scalar $4$ or $7$ gives such a line. Normalizing $t=1$ leaves at most one candidate, even before testing $c$.

To prove the forward direction, let $E/P$ be cut out by $\psi$, and put $L=EF$. The span of $\psi,\kappa_F$ is stable under $\delta,\tau$ and two-dimensional by their signs. Thus $L/\mathbf Q$ is Galois, with $V=\operatorname{Gal}(L/P)$ elementary of order nine. Conjugation by a lift of $\delta$ acts as a length-two Jordan block and fixes $V_0=\ker(\kappa_F|_V)$. Let $x$ be Frobenius at $\mathfrak l$ in $L/K$; it fixes $F$, and $x^3$ has value $c$ under $\psi$ by residue degree three. Therefore $x$ generates $\operatorname{Gal}(L/K_1)$, of order nine. The quadratic involution acts by inversion since it has order dividing two as a multiplier and inverts the residual quotient. The imposed local conditions place this extension in the class field for $C_1$. For $y\in V$ with $\kappa_F(y)=1$, the element $x^{-1}yx y^{-1}\in V_0$ has $\psi$-value $t$; hence $yxy^{-1}=x(x^3)^{t/c}$. This is the action of the chosen generator on $F$.

Conversely, let $L/K_1$ come from the qualifying scalar, and let $R_9=\operatorname{Gal}(L/K_1)\simeq\mathbf Z/9$. This quotient is stable under the action over $\mathbf Q$, so $L/\mathbf Q$ is Galois. The subgroup over $F$ is dihedral of order eighteen. A lift of the quadratic involution squares to an element of $R_9$ fixed by inversion, hence to the identity. The nine reflections are conjugate under $R_9$ with trivial stabilizer in $R_9$. The stabilizer of one reflection in the full group is a complement to $R_9$, with multipliers $-1$ and $u$ generating the six units modulo nine. Thus the normal closure has the faithful affine action on $\mathbf Z/9$. The fixed field of this complement is a totally real nonic $N$. Reduction of the action modulo three has splitting field $P$ by descent of the residual anti line. Its kernel $V$ is the product of translations by multiples of three and multipliers congruent to $1\bmod3$, an elementary group of order nine. The minus line in its dual for the reflection gives $\psi$, while the plus line gives $\kappa_F$. The commutator calculation reverses to give $t\ne0$ because $u\ne1$, and $c\ne0$ because a Frobenius lift fixing $F$ above a generator of $P/K$ generates $R_9$. The conditions on $L$ give those on $\psi$.

For uniqueness, the difference of two normalized lifts would be an invariant minus cubic character. Its field over $P$ gives an abelian extension of order nine over $K$; the reflection inverts both factors of order three and therefore the whole group. At split $3$ the descended local extensions are still cyclotomic. At nonsplit $3$ the residual cubic splits locally and the stipulated local containment places the descended completion in $K_v F_3^{\rm loc}$, with $F_3^{\rm loc}$ the completion of $F$ at $3$. The local extension is abelian over $\mathbf Q_3$, so a local quadratic lift centralizes the local cubic group. Since the global lift inverts it, the cubic local group is trivial. This would give an order-nine anti quotient of $C_0$ in either case, which is impossible.

### Discriminants and ray conductors

Let $D=\operatorname{disc}(K)$ and $\mathfrak f$ be the conductor of the passing $\psi$. The four possibilities are

| Type at $3$ | $\operatorname{disc}(C)$ | $\operatorname{disc}(N)$ | $\mathrm N_{P/\mathbf Q}\mathfrak f$ |
| --- | ---: | ---: | ---: |
| Inert in $K$ | $D$ | $3^8 D^4$ | $3^8$ |
| Ramified in $K$ | $D$ | $3^6 D^4$ | $3^6$ |
| Split in $K$, $P/K$ locally trivial | $D$ | $3^8 D^4$ | $3^8$ |
| Split in $K$, $P/K$ locally cubic | $81D$ | $3^{22} D^4$ | $3^{10}$ |

Away from $3$, inertia maps isomorphically to the quadratic inertia. A reflection of the nine points has one fixed point and four pairs, so the local conductor of their permutation representation is four times the quadratic conductor, including at $2$ by compatibility of upper numbering with quotients. At nonsplit $3$ the anti class field $L/K_1$ splits locally, so the local extension of $\mathbf Q_3$ is the one in $K_1$. An affine cyclotomic generator $x\mapsto ux+a$ has cube translation by $3a\bmod9$. For order three it has three fixed points and two cycles of length three, giving invariant codimension four. The cyclotomic cubic has upper break one. At inert $3$ the conductor exponent is $4+4=8$. At ramified $3$ the commuting tame reflection acts by negation after a change of origin. The full inertia has orbits of sizes $1,2,6$, and the wild cubic again has break one. The exponent is $6+4=10$, which gives $3^6D^4$ since $v_3(D)=1$. At split $3$ the local group is cyclotomic. It has order three for a locally trivial residual cubic and order nine for a ramified one by the affine cube formula. In the latter case it is transitive and the local nonic is the cyclotomic degree-nine field, with two nontrivial characters of conductor $9$ and six of conductor $27$, giving exponent $22$. Reduction modulo three gives the asserted cubic discriminants, with the extra factor $81$ from the local cyclotomic cubic of discriminant exponent four.

Over $C$ the three embeddings of $N$ correspond to the three points reducing to $0\bmod3$. The permutation representation is $1\oplus\operatorname{Ind}_{\operatorname{Gal}(E/P)}^{\operatorname{Gal}(E/C)}\psi$. Indeed the stabilizer of $0\bmod3$ acts as $S_3$ on those points, and its action kernel fixes the extension $E$ cut out by the reflection-odd character. The conductor-discriminant formula and induction give $\operatorname{disc}(N)=\operatorname{disc}(C)^3\mathrm N_{C/\mathbf Q}\mathfrak d_{P/C}\mathrm N_{P/\mathbf Q}\mathfrak f$. The $S_3$ character identity gives $\operatorname{disc}(P)=D\operatorname{disc}(C)^2$, so the middle norm is $D$. Dividing gives the ray conductor column. In the doubly ramified split case the conductor exponent at either prime of $P$ is five. Indeed the relative discriminant exponent for the next local cubic over the first is $22-3\cdot4=10$, and the two nontrivial cubic characters have the same conductor. [1]

## 4. One norm digit at split $3$

Return to the ramified split setting of Theorem 1 and assume $b=1$. Choose either $v\mid3$ of $P$. For $u\in\mathcal O_P[1/3]^\times$, remove $3^{v_3(n)}$ and the sign from $n=N_{P_v/\mathbf Q_3}(u)$, giving a principal unit $a_v(u)\in1+3\mathbf Z_3$. The local cyclotomic norm condition already gives $a_v(u)\in 1+9\mathbf Z_3$.

**Theorem 2.** There is a matched twist of length at least two exactly when $3\parallel h(C)$ and $a_v(u)\equiv1\bmod27$ for every $S$-unit $u$ of $P$. The congruence at either prime gives the same test. Here $3\parallel h(C)$ is equivalent to $m=1$ by Theorem 1.

For the reciprocity normalization with arithmetic Frobenius, the cyclotomic exponent over $\mathbf Q_3$ is $\ell(x)=-\log_3(x)/\log_3(4)$, with the log killing $3$ and the sign. Local norm compatibility from $P_v$ gives the normalized exponent over $P_v$ by dividing the exponent of its norm by three. The next cyclotomic cubic character over $P_v$ therefore reads

$$
 L_v(x)=\ell(N_{P_v/\mathbf Q_3}x)/3\bmod3
       =-(a_v(x)-1)/9\bmod3.
\tag{8}
$$

The sign follows from local reciprocity on units. The two logs of any $S$-unit sum to zero, since the product of its local norms is its rational norm, a signed power of three.

If $m\ge2$, the minus lift of $\kappa_F$ constructed in Theorem 1 is $S$-split. In its extension the local group gives an order-three lift of $\delta$. The cube of every lift of $\delta$ agrees, since $1+\delta+\delta^2$ vanishes on the elementary kernel. Thus $c=0$, and uniqueness in Section 3 excludes a passing lift. This also follows from the rank computation in Section 1.

If $m=1$, the $S$-class group $A_P$ is plus, since its dual is $\mathbf F_3\kappa_F$. Take the minus part of (1) before taking cubic characters. The local coefficient of a minus cubic character is $(e,-e)$ at the two places. A nonzero $e$ gives a character exactly when $e(L_{v_+}-L_{v_-})$ annihilates $E_P$. Since the two digits of $S$-units are opposite and $2$ is invertible, this is precisely the congruence in the theorem. Every nonzero minus character here has nontrivial local restriction. Rotation fixes the places and their norm logs, so $(\delta-1)\psi$ is $S$-split. It is a nonzero multiple of $\kappa_F$ by the invariant-minus exclusion in Section 3. The local extension over $K$ is cyclotomic of degree nine because the local character adds a cubic over the ramified $P_v$. In $L/K$ the cube of a lift of $\delta$ is independent of the lift, again by the vanishing norm operator. The local group supplies a lift of order nine, so $c\ne0$. Conversely a passing lift at $m=1$ is nonzero and has nontrivial restriction by $A_P^-=0$, so its restrictions annihilate the $S$-units by (1). This proves the criterion. For $b\ge2$, length at least two already occurs at scalar one by Section 1. [4]

### The locally trivial case at base order three

When $3$ splits in $K$ and the residual cubic splits locally at both primes, the local images in $G_K$ generate the plus part, giving $A_K=C_3$. The maximal unramified pro-$3$ group with splitting at $S$ has this abelianization, so it is generated by one element and equals $C_3$. Its field is $P$, and $A_P=0$ because the $S$-class field of $P$ is Galois over $K$ and has the same local conditions. Label the six primes $v_{s,i}$ with $s\in\{+,-\}$ and $i\in\mathbf F_3$, with $\delta$ incrementing $i$ and $\tau$ sending $(s,i)$ to $(-s,-i)$. All completions are $\mathbf Q_3$. Use $L_{s,i}=\ell\bmod3$ on each completion. Then the normalized equation $(\delta-1)\psi=\kappa_F$ and the minus condition on local coefficients give $e_{+,i}=a-i$, $e_{-,i}=-a-i$. Indeed pullback by $\delta^{-1}$ shifts the index from $i$ to $i-1$, and $\kappa_F$ has coefficient one everywhere.

By (1) such coefficients define the normalized lift exactly when $\sum_{s,i}e_{s,i}L_{s,i}$ annihilates all $S$-units. To read $c$, choose $m$ prime to $3$ such that $(\mathfrak l\mathcal O_P)^m$ is $S$-principal and choose an $S$-principal generator $\alpha$. Global reciprocity gives $c=-m^{-1}\sum_{s,i}e_{s,i}L_{s,i}(\alpha)\bmod3$. The unit-annihilation condition makes this independent of the generator. The nonzero $c$ test is then exactly (7).

## 5. Full-shell prime selection

Fix $0<\varepsilon<1/52$, a stretch $K_{\rm st}\ge1$, and the goodness parameters before choosing the primes. For $Y\to\infty$ put $\ell_Y=\log Y$, $z=Y^{\varepsilon/5}$, $V=e^z$, and take $z\ell_Y^2\le\log U\le K_{\rm st}^2z\ell_Y^2$. Set

$$
 M_0=16\!\!\prod_{3\le p\le z,\ p\ {\rm prime}} p,\qquad
 Q=\{q\ {\rm prime}:\sqrt V<q\le V,\ q\equiv3\bmod8\}.
$$

Let $P_0$ consist of the primes $\sqrt U<d\le U$ with $d\equiv7\bmod16$ and $d\equiv-1\bmod M_0/16$. A mark of $d$ is $q\in Q$ with $q\mid d+1$, counted once even for a repeated divisor. Write $H(d)$ for the number of marks and $P_q=\{d\in P_0:q\mid d+1\}$, $P_q^*=\{d\in P_q:H(d)=1\}$. The unique-mark law samples $d$ uniformly among $H(d)=1$ and records $q$. The marginal weight of $q$ is $|P_q^*|/\sum_{r\in Q}|P_r^*|$, with $d\mid q$ uniform on $P_q^*$. All expectations in this section use that law. The density denominator is $|P_0|$ along the common scales.

For $J_r(n)=(n/r)$ and $\chi_8=(2/\,\cdot\,)$, the discriminants of the six rows and their matched characters are

| Stage | $D$ | $\rho$ | Matched parity | Type at $3$ |
| --- | --- | --- | --- | --- |
| First | $3q$ | $J_q$ | Odd | Ramified |
| First | $24q$ | $\chi_8J_q$ | Odd | Ramified |
| Second | $3d$ | $J_d$ | Odd | Ramified |
| Second | $24d$ | $\chi_8J_d$ | Odd | Ramified |
| Second | $qd$ | $J_qJ_d$ | Even | Split for $q\equiv2\bmod3$, inert otherwise |
| Second | $8qd$ | $\chi_8J_qJ_d$ | Even | Split for $q\equiv1\bmod3$, inert otherwise |

The splitting assertions use $d\equiv-1\bmod3$. For each row count the one-dimensional subspaces of $\operatorname{Hom}(C_0,\mathbf F_3)$, namely $(3^{\dim C_0/3C_0}-1)/2$. Let $L_1(q)$ and $L_2(q,d)$ sum the counts over the two stages with multiplicity across positions. Let $U_0(q,d)$ count just the locally trivial lines on the split row. Each line corresponds to one rational isomorphism class of totally real cubic fields by dihedral descent. Its discriminant is $D$ on the direct rows, which are the nonsplit positions. At $3$ a direct cubic has algebra $\mathbf Q_3\times K_v$ because the residual cubic splits over $K_v$. On the split row the local cubic algebra is either $\mathbf Q_3^3$, contributing to $U_0$ with discriminant $D$, or the local cyclotomic cubic with discriminant $81D$. Away from $3$ the extension over $K$ is unramified, so the cubic inertia is the quadratic inertia. These local descriptions and the quadratic resolvent also give the converse correspondence. [5]

### Distribution inputs and provenance

The selection theorem is conditional on the following estimates on an unbounded common sequence, with all errors tending to zero in the scale limit. The arithmetic criteria in Sections 1–4 apply to individual fields independently of these inputs. The derivations below specify the moving-modulus estimates and the published ingredients used for their application.

1. **Full-shell denominator.** For each fixed number of distinct marks with product $R$, the relevant reduced progression modulo $M_0R$ has prime count $(1+o(1))\operatorname{Li}(U)/\varphi(M_0R)$, uniformly in the marks. The same assertion holds with one additional prescribed mark $q$ coprime to $R$. Thus $H(d)$ on $P_0$ has limiting Poisson law with mean $\lambda=(\log2)/4$, $|P_q^*|/|P_q|=e^{-\lambda}+o(1)$ uniformly in $q$, and $\sum_q|P_q^*|/|P_0|=\lambda e^{-\lambda}+o(1)$. For the prime estimate use Thorner–Zaman Theorem 1.4 and Landau–Page on $Y=2^n$, taking the exceptional conductor bound $\exp(z\sqrt{\ell_Y})$ and omitting scales with $(1-\beta)z\ell_Y^2\le\log\ell_Y$. Consecutive omitted scales eventually force the same real zero, so an infinite final run is impossible. Each fixed-degree product modulus lies below this conductor bound. Partial summation gives $\sum_{q\in Q}(q-1)^{-1}=\lambda+o(1)$, and the fixed-order intersections give the Poisson factorial moments and the uniform Bonferroni bounds for no other mark. The mark marginal is $(1+o(1))/((q-1)\lambda)$ uniformly. [6]

2. **Residual line means.** On that law $\mathbb E L_1\le4/3+o(1)$, and each second position has conditional mean at most $2/3+o(1)$ uniformly in $q$. The contribution $U_0$ has mean at most $2/9+o(1)$ on each such fibre. These are moving prime-cofactor upper sieve estimates. The first mean uses the two harmonic estimates over dyadic intervals $(X/2,X]$ tiling the full first interval. The second uses exact local discriminant conditions on smoothed binary cubic form counts, the dimension-one upper sieve with divisibility density $g(p)=p^{-1}+p^{-2}-p^{-3}$, and the summed Fourier remainder for divisors up to $U^\theta$, $\theta<1/2$. The local volumes at $3$ on the split row are $1/9$ for the split completion and $2/729$ for the cyclotomic cubic, with the discriminant cutoff multiplied by $81$ in the second case. The effective volumes are $1/9$ and $2/9$, so keeping the split completion alone uses one third of the same upper main term. For the unique-mark restriction multiply the nonnegative upper sieve weight by an even Bonferroni majorant for no other mark before the signed expansion. A fixed product $R$ of other marks multiplies the zero term by $\prod_{r\mid R}(1-g(r))/(r-1)$, apart from sieve divisors meeting $R$. The correction for those divisors is negligible since each $r>\sqrt V$. The summed Fourier error still saves a fixed power for fixed Bonferroni order, since the enlarged moduli and the number of products are $U^{o(1)}$. The fixed-order factors tend to the partial exponential series in $-\lambda$, giving $e^{-\lambda}$ in the limiting upper main term. This cancels the same factor in the prime denominator. The argument applies with either fixed completion, and the constants are limsup bounds with sieve, smoothing and truncation parameters fixed before the scale limit. [7]

3. **Ordinary first ideal class law.** In the first fields of discriminants $3q,24q$, the prime $d$ splits. Indeed $(3q/d)=(d/3)(d/q)=1$ by quadratic reciprocity and the defining congruences, and $(2/d)=1$. On $P_q^*$ the $3$-primary projections of the actual ideal classes of primes over $d$ have the uniform product law on events invariant under inversion in each factor, up to $o(1)$ relative error uniformly in $q$ and the nonempty class sets. The class comparison comes from the compositum of the two ordinary $3$-Hilbert class fields and the progression field, using relative Chebotarev with a common real exceptional term on each residue cell. The uniqueness restriction is handled by the growing-order Bonferroni sieve below. [6]

4. **Original analytic goodness.** $\Pr(\mathrm{GoodQ}^{c}\cup\mathrm{GoodD}^{c})=o(1)$ after pooling under the same unique-mark law. The predicates test the four primitive twists $\xi^\circ J_q$ in the first stage and the eight twists $\xi^\circ J_q^a J_d$, $a=0,1$, in the second, where $\xi^\circ$ is induced primitively from a character modulo eight. They require nonprincipal characters of conductor at most the respective heights $8V,8VU$, zero-free boxes $\Re s>1-1/400,\ |\Im s|\le8V,8VU$, respectively, the fixed bound $|L'/L(1,\chi)|\le C_{\rm an}\log Y$, and
   $$
     \left|\sum_{n\le y}\Lambda(n)\chi(n)(y/n-1)+y(L'/L)(1,\chi)\right|
        \le y^{1/2+\tau_{\rm an}} \qquad(Y\le y\le Y^{K_{\rm st}}).
   $$
   Here $\Lambda(n)$ is the von Mangoldt function, $C_{\rm an}$ is the original box-to-ramp constant and the saving parameter $\tau_{\rm an}>0$ is fixed. The full-shell estimate retains the original first box height when summing the Jacobi moment estimate over the dyadic intervals. The uniform raw second exceptional share for eligible good $q$ is divided by $e^{-\lambda}+o(1)$ on imposing uniqueness. [8]

### Uniformity of the moving estimates

**Cubic sieve.** Let $X=cbkU$ be the discriminant bound for one completion, where $b=1,8$, $k=3,q$, and $c=1,81$ according to the row and completion. The exact local indicator has modulus $H_0$ with $\log H_0=O(z)$, since the unit cofactor is fixed at $q$ using at most modulus $q^2$ and the precisions at $2,3$ are bounded. If $R$ is a product of at most a fixed number of other marks, the new indicator has modulus $H=H_0R$. Uniformly for these $R$, $H=U^{o(1)}$ and $X=U^{1+o(1)}$. On the smoothed retained binary cubic sequence, write $\mathcal R_s$ for the nonzero Poisson contribution for squarefree sieve divisors $s\le U^\theta$ coprime to $H$. For each fixed $\theta<1/2$ the estimate used is $\sum_s|\mathcal R_s|\ll X^{1-\sigma}$ for some $\sigma>0$, uniformly in $q,R$ and the fixed completion.

For this estimate, smooth the outer cutoff through $(1+\nu)X$ and take a smooth compact averaging weight on the positive real orbit, bounded away from discriminant zero. In the averaged domain retain the scalar coordinate $a\ge X^{1/4-\delta_0}$ and cusp coordinate $t\le X^{\delta_0}$. The small-scalar loss is $O(X^{1-4\delta_0})$ by the irreducible count. The large-cusp loss is $O(X^{1-2\delta_0}+X^{5/6})$ by the volume and projection error in Bhargava–Shankar–Tsimerman, Lemma 25, integrated with $t^3\ll a$ for irreducibles. Charge these losses once before extending to all lattice forms on the retained region. There the inverse linear norm is $O(X^{-1/4+4\delta_0})$. In a shell $N\le s<2N$, smooth decay truncates the dual box at $B\ll HN X^{-1/4+4\delta_0+\xi_0}$. In the normalized finite transform the factor at $H$ is bounded by one. The Taniguchi–Thorne bounds in (26)–(29) and the calculation following (29) give the box sums $O(B^2/N)$ and $O_\kappa(N^{-2+\kappa}B^4)$ for zero and nonzero dual discriminant. Their local estimates are invariant under the unit rescalings from the Chinese remainder theorem. The resulting shell errors, up to logarithms after integration, are bounded by $H^2N X^{1/2+8\delta_0+2\xi_0}$ and $H^4 N^{2+\kappa}X^{16\delta_0+4\xi_0}$. Take $\delta_0,\xi_0,\kappa>0$ small so that both powers at $N=U^\theta$ have room for a power saving. The number of $R$ of any fixed order is $U^{o(1)}$, so the same argument gives an error negligible on the prime scale when summed over them. [7]

The real volume is at most $(1+\nu)\pi^2 X/72$. Lemma 32 of Bhargava–Shankar–Tsimerman gives the local density of a fixed maximal algebra as $(1-p^{-2})(1-p^{-1})/(|\operatorname{Aut}|\,p^{v_p(\operatorname{disc})})$. Within a local algebra the exact nonzero normalized residues on the specified squareclass have equal measure by the determinant-unit action. After removing the factors $1-p^{-2}$ and multiplying local products by the discriminant-to-cofactor factor $cbk$, the volumes are $1/6$ for each first row and $2/(M_0q)$ for each second row. In the second row calculation the normalized factor at $2$ is $1/(8b)$, the effective factor at $3$ including the discriminant scaling is $1/3$, and the other odd primes contribute $1/p$ after the fixed $q$ in the mixed-row cutoff absorbs one factor of $1/q$ in the volume at $q$. In the first rows the corresponding product is $3b\cdot (1/(4b))\cdot (2/9)=1/6$. The second-row split contribution with local type $\mathbf Q_3^3$ is one third of the row volume.

With sieve level and cutoff both $U^\theta$, the upper linear sieve uses $F(1)=2e^{\gamma_{\rm E}}$, where $\gamma_{\rm E}$ is Euler's constant. The factors $1-g(p)=(1-p^{-1})(1-p^{-2})$ give the Mertens factors and cancel $\zeta(2)$ from the real volume. The upper coefficient relative to the raw prime denominator is $(1+\nu)/(3\theta)$ with an error tending to zero. The first-stage calculation uses the same bound with its dyadic prime cutoff and the fixed progression modulo eight. For the second stage, impose the even Bonferroni majorant before expanding into the products $R$. The mass at a new prime $r\mid R$ is $(1-g(r))/(r-1)=(1-r^{-2})/r$, since the nonsingular forms have equal masses in the two discriminant squareclasses. Removing sieve divisors that share a prime with $R$ changes the sieve main sum by $O(V^{-1/2}\log U)$ at fixed order. The even partial exponential factor tends to $e^{-\lambda}$ as the order tends to infinity. For any error allowance fix $\theta<1/2$ close to $1/2$, $\nu>0$ small and the even order large before taking the scale limit. This gives the upper means $2/3$ and $2/9$ on the retained fibres in the limit. [6, 7]

**Relative class counts.** Let $B_q$ be the biquadratic compositum of the two first fields and $A_q$ the product of their ordinary $3$-class groups. Base-changing the two ordinary Hilbert $3$-class fields to $B_q$ gives disjoint extensions over $B_q$: a quadratic involution acts trivially on one factor and inverts the other, forcing any common odd-order quotient to be trivial. Their compositum over $\mathbf Q$ has maximal abelian subfield $B_q$, since commutators with the involutions generate $A_q$. For a progression modulus $M'$ divisible by $M_0q$, the cyclotomic field of modulus $M'$ contains $B_q$. In the governing compositum with that cyclotomic field, the group over $B_q$ is abelian with the $A_q$ factor unramified. The finite conductor norms are bounded by $(M')^4$ by pulling Dirichlet characters back to $B_q$ and multiplying by unramified characters. On a reduced residue cell refining the raw progression, every real character of this abelian group is constant on the lifts of the cell, since it kills $A_q$. The common exceptional term therefore appears with the same factor for every lift.

Writing $\mathcal D=4^4|\operatorname{disc}(B_q)|(M')^4$, Thorner–Zaman Theorem 1.4 and Remark 1.5 give a relative error $O(\exp(-c_1\log U/\log\mathcal D)+\exp(-c_2\sqrt{\log U}))$ in the cell comparison

$$
 \#\{d\text{ in cell satisfying }\mathcal E\}
 =p_{\mathcal E}\#\{d\text{ in cell}\}(1+O(\exp(-c_1\log U/\log\mathcal D)+\exp(-c_2\sqrt{\log U}))) .
$$

Here $p_{\mathcal E}$ is the uniform inversion-stable proportion. The counts use $(\sqrt U,U]$. In the subtractive exceptional case the main term is $\int_\beta^1 U^t\,dt/t$, and the term at $\sqrt U$ is at most $U^{-\beta/2}$ times that main term. This preserves the relative comparison after endpoint subtraction. For $M'=M_0qR$ and products of at most $k_0=\lfloor\ell_Y/\sqrt{\log\ell_Y}\rfloor$ other marks, $\log\mathcal D=O((k_0+1)z)$, giving error $O(\exp(-c\ell_Y\sqrt{\log\ell_Y}))$. Brun–Titchmarsh and the raw denominator give a uniform upper bound $O(\prod_{r\mid R}(r-1)^{-1})$ for each raw intersection probability. The sum through order $k_0-1$ is bounded, and the order-$k_0$ sum is $O((\lambda+o(1))^{k_0}/k_0!)$. The error of the alternating expansion of the uniqueness indicator through order $k_0-1$ is bounded by the order-$k_0$ term, both in the raw law and after weighting by $\mathbf1_{\mathcal E}/p_{\mathcal E}$ using the cell comparison. Dividing by the uniform retained fraction $e^{-\lambda}+o(1)$ gives input 3. [6]

**Goodness.** Fix the parameters in input 4. The raw failure share needed for $\mathrm{GoodD}$ is $o(1)$ uniformly in the indicated range of $\log U$ and in eligible good $q$. The first capped-sum estimate is used on each $(X/2,X]$ with $\sqrt V\le X\le V$, by restricting the raw estimate on $(\sqrt X,X]$ and applying the fixed-modulus prime theorem. Indeed the admissible progression condition at $(\alpha,Y)$ requires $8\mid M'$ and
$\frac14\ell_Y^2\log M'\le\log X$, $Y^{\alpha/6}\le\log X\le Y^{\alpha/5}\ell_Y^2$. It holds for stage one with $\alpha=\varepsilon$, $M'=8$, and for stage two with $\alpha=6\varepsilon/5$, $X=U$, $M'=M_0q$. The corresponding capped sums use $\sum_{n\le (Y^{K_{\rm st}})^{400}}\Lambda(n)\chi(n)\min(1,y/n)$, bounded by $\tfrac12 y^{1/2+\tau_{\rm an}}$ uniformly in $y$ outside the raw failure sets. The Jacobi estimate for fixed polynomial ranges has at most one exceptional squarefree index. In the expansions of fixed even moments of the capped sum and its derivative on dyadic $y$-blocks, that index contributes at most the independent sign moment by the triangle inequality on the sign cube. This supplies the uniform small failure share after Markov's inequality. For the first box keep height $8V$ across all prime blocks. The $O(V^{1/4})$ failed first primes cost $O(V^{-1/4})$ in total harmonic weight. The second box uses height $8VU$. The box-to-ramp implication holds at the original heights, and the raw second failure share remains $o(1)$ after conditioning on the uniform positive retained fraction. These estimates use the fixed-parameter analytic inputs in the pinned public source. [8]

### Original and relaxed line budgets

The **original budgets** are $L_1\le1,\ L_2\le2$. From the integer line means,

$$
 \Pr(L_1\le1)\ge1/3-o(1),\qquad
 \Pr(L_2\le2\mid q)\ge1/9-o(1).
\tag{9}
$$

The **relaxed second budget with generating split inertia** keeps $L_1\le1$ and requires $G=\{L_2\le3,\ U_0=0\}$. For the uniform bound let

$$
 \sigma=\tfrac14 L_2+\tfrac34 U_0-\mathbf1_{G^c},\qquad
 \Delta(q)=\mathbb E[\sigma\mid q].
$$

The surplus is pointwise nonnegative. A failed pair has at least four lines or at least one locally trivial line, which contributes to both counts. The two upper means on the fibre give

$$
 \Pr(G\mid q)\ge 1-\tfrac14\cdot\tfrac83-\tfrac34\cdot\tfrac29+\Delta(q)-o(1)
                  =\tfrac16+\Delta(q)-o(1).
\tag{10}
$$

Every second row in $G$ has zero or cyclic base since rank two has four lines. On the split row the local images in the anti base at the two primes are negatives. If their image were proper, a nonzero cubic character of the quotient would contribute to $U_0$. Each local image therefore generates the anti base. The plus cyclotomic factor is generated by the corresponding cyclotomic coordinate, so (1) gives $A_K=0$ for the split row. Its nontrivial residual cubic, when present, meets the ramification hypothesis of Theorem 1. A split row with base of order at most three satisfies the one-exception bound by Section 1. A larger base satisfies it whenever $3\parallel h(C)$ by Theorem 1 and (4).

### Indices of the marked ideal classes

Let $p_i=\Pr(L_1=i)$ for $i=0,1$. The first mean gives $2p_0+p_1\ge2/3-o(1)$. On $L_1=0$ both first groups are zero. On $L_1=1$ just one is nonzero and cyclic. In a cyclic $3$-group the failure of index at most $3$ is membership in the subgroup of ninth multiples, if the group has order at least nine, and is empty otherwise. This subgroup has uniform mass $1/9$. For index at most $9$ the corresponding mass is at most $1/27$. The law in input 3 measures these events on the same fibre. Subtraction from (10), followed by removal of the goodness failures, gives the retained shares among unique marks

$$
 \begin{array}{ll}
 \text{index at most }3:&
    p_0/6+p_1/18-o(1)\ \ge\ 1/27+p_0/18-o(1),\\[2pt]
 \text{index at most }9:&
    p_0/6+7p_1/54-o(1)\ \ge\ 1/18-o(1).
 \end{array}
$$

Thus in $P_0$ the lower proportions are $\lambda e^{-\lambda}/27-o(1)$ and $\lambda e^{-\lambda}/18-o(1)$ under the relaxed budget. Under the original budgets the residual selection has share at least $1/27-o(1)$ among unique marks by (9). With the additional index-nine bound the share is at least $p_0/9+2p_1/27-o(1)\ge1/27-o(1)$. Both proportions under the original budgets are at least $\lambda e^{-\lambda}/27-o(1)$ in $P_0$, with goodness in each case. The original budgets admit both split completion types.

### Strict lengths under the original budgets

Define $g_3(q)=\Pr(G,L_2=3\mid q)$. The fibre lower bound for $U_0=0,\ L_2\le2$ is $1/6+\Delta(q)-g_3(q)-o(1)$. The row means allow this event to have probability zero. For example, place masses $2/9$, $3/9$, and $4/9$ on a lone locally trivial split line, one line in each of the three direct rows, and a ramified split line with two direct lines, respectively. In the last case choose the omitted direct row uniformly. The split-row mean is $2/3$, each direct-row mean is $17/27$, and the mean of $U_0$ is $2/9$. Every pair in this model has $U_0>0$ or $L_2=3$.

The difference of the corrections in the lower bound has the exact expression

$$
\begin{aligned}
 \Delta(q)-g_3(q)={}&
 \tfrac14\mathbb E[L_2\mathbf1_{\{U_0=0,\,L_2\le2\}}\mid q]-\tfrac14g_3(q)\\
 &+\tfrac14\mathbb E[(L_2-4)\mathbf1_{\{U_0=0,\,L_2\ge4\}}\mid q]\\
 &+\tfrac14\mathbb E[(L_2+3U_0-4)\mathbf1_{\{U_0\ge1\}}\mid q].
\end{aligned}
\tag{11}
$$

This follows by evaluating $\sigma-\mathbf1_{\{G,L_2=3\}}$ on the four pieces. Define $B(q)$ to mean $L_1\le1$ and length at most one at every matched positive twist on each first row. Let $N(q)$ be the conditional probability of $U_0=0,\ L_2\le2$ and a failure of this length bound on at least one second row. On $B(q)$, the exact conditional success probability before the goodness discard is $1-\mathbb E[(L_2+3U_0)/4\mid q]+\Delta(q)-g_3(q)-N(q)$. A sufficient additional hypothesis is

$$
 \mathbb E_q\!\left[\mathbf1_{B(q)}
   \bigl(\tfrac16+\Delta(q)-g_3(q)-N(q)\bigr)\right]\ \ge\ \eta>0
\tag{12}
$$

on arbitrarily late common scales. Indeed subtract $N(q)$ from the corresponding fibre bound, pool over the original marginal of $q$ with $B(q)$, and discard the analytic failures. This yields a lower proportion $\lambda e^{-\lambda}\eta-o(1)$ in $P_0$ satisfying both original budgets, $U_0=0$, both goodness conditions, and the strict length target on all six rows. The index-three bound then holds automatically, since a cyclic first base of order at least nine fails at scalar one. Theorems 1 and 2 specify the split ramified test in terms of the ordinary class number of the residual cubic and the $S$-unit norms in its normal closure. The frequency of these and the direct-row obstructions and their intersection on the selected pairs remain open. An application to the physical-window estimates also requires the complementary host estimates on the same selected intervals.

### A sufficient mean for twelve exceptional twists

Put $\Delta_J=1+\lfloor\log_3 J\rfloor$. On rows with nontrivial cyclic base write $b=\log_3 |C_0|$. On the split row of $G$, flag a row if $b\ge4$ and $9\mid h(C)$ for its ramified residual cubic. On a nonsplit row, let $C$ be the residual cubic of discriminant $D$, and let $w$ be the unique place with $C_w=\mathbf Q_3$. Flag the row if $b\ge4$ and $3\mid|\mathrm{Cl}_{w^2}(C)|$, where $\mathrm{Cl}_{w^2}$ is the ordinary ray class group of finite modulus $w^2$. A zero base carries no flag. For the nonsplit rows take the following separate input: if the ray class group at $w^2$ has trivial $3$-part, then the first ordinary anti layer has rank one. Equivalently, for this sufficient condition on the ray group, some ordinary cubic unit has residue outside $\{1,-1\}$ at $w\bmod w^2$. Indeed the ordinary $3$-class group of $C$ vanishes: the cyclic Hilbert $3$-class tower of $K$ terminates at its first stage by the pro-$3$ generator criterion, and transfer onto the $3$-class group of $P$ is the surjective cubing map. A reflection inverts its image. The norm and extension maps for $P/C$ identify the $3$-class group of $C$ with the plus part, which is zero. The ray exact sequence then gives the unit condition. The implication from that condition to first-layer rank is the extra input used here.

For $b\le3$, a cyclic row has at most three matched twists $j\le J$ with $s_j>3\Delta_J$. To see this, choose $f\in I$ with $f(0)=3^b$. The restricted series $f(3X)$ has minimum coefficient valuation $\mu\le b$ and coefficients of degree $i$ of valuation at least $i$. After division by $3^\mu$, preparation gives a unit times a monic polynomial of degree at most $\mu$. Set $x_j=(4^{-j}-1)/3$. Delete a closest $x_j$ for each root in the $3$-adic valuation. At every other node the distance to that root has valuation at most $\lfloor\log_3 J\rfloor$, since $v_3(x_i-x_j)=v_3(i-j)$. Evaluation of $f$ now bounds $s_j$ by $b\Delta_J$. For an unflagged row of larger base order, rank one follows from Theorem 1 on $G$ or from the additional ray input on a nonsplit row. Formula (4) gives at most one exception at the smaller threshold $\Delta_J$.

Let $F_1^\star$ be the indicator of a flagged first row on $L_1\le1$, set $B^\star=\mathbf1_{\{L_1\le1\}}-F_1^\star$, and write $n(q)$ for the conditional probability of $G$ and at least one flagged second row. If for some fixed $\eta>0$ on arbitrarily late common scales

$$
 \mathbb E F_1^\star+6\mathbb E_q[B^\star(n(q)-\Delta(q))]
     \le \tfrac13-\eta ,
\tag{13}
$$

then at least $\lambda e^{-\lambda}\eta/6-o(1)$ of $P_0$ satisfies both goodness predicates and the relaxed budgets, with $U_0=0$ and at most twelve exceptional matched indices at each cutoff $J$. Indeed the first-stage surviving mass is at least $1/3-\mathbb E F_1^\star-o(1)$. The second-stage surviving fibre share is at least $1/6+\Delta(q)-n(q)-o(1)$ by (10). Pooling gives $\eta/6-o(1)$ among unique marks. At most four live rows remain, each with length at most $3\Delta_J$ off at most three indices. For the original second budget replace $n(q)$ by $g_3(q)+\Pr(G,L_2\le2,\text{ a flagged second row}\mid q)$, giving at most nine exceptions. A positive frequency estimate for these means remains open. [9]

## 6. Finite validation

### Ordinary class numbers of the residual cubics

The eleven cubic class numbers, $3$-primary class groups and orders of $[w]$ below have exact certificates. The last column records five comparisons obtained independently of the cubic class-number formula. For the other six rows, the displayed $m$ and rank conclusion are deductions from Theorem 1.

| $D$ | Logarithmic $C_0$ | $h(C)$ | $\mathrm{Cl}(C)\{3\}$ | Order of $[w]$ | Deduced $m$ | Deduced logarithmic rank | Independent $C_1$, $m$ |
| ---: | --- | ---: | --- | ---: | ---: | ---: | --- |
| 412 | $\mathbf Z/3$ | 3 | $\mathbf Z/3$ | 1 | 1 | 1 | $\mathbf Z/3$, 1 |
| 1180 | $\mathbf Z/3$ | 3 | $\mathbf Z/3$ | 1 | 1 | 1 | $\mathbf Z/9$, 1 |
| 12565 | $\mathbf Z/3$ | 9 | $\mathbf Z/9$ | 1 | 3 | $\ge2$ | $(\mathbf Z/3)^3$, 3 |
| 861352 | $\mathbf Z/9$ | 3 | $\mathbf Z/3$ | 1 | 1 | 1 | $\mathbf Z/9$, 1 |
| 14620141 | $\mathbf Z/3$ | 6 | $\mathbf Z/3$ | 1 | 1 | 1 | $\mathbf Z/3$, 1 |
| 15455581 | $\mathbf Z/3$ | 3 | $\mathbf Z/3$ | 1 | 1 | 1 | — |
| 28764328 | $\mathbf Z/3$ | 3 | $\mathbf Z/3$ | 1 | 1 | 1 | — |
| 33616168 | $\mathbf Z/3$ | 9 | $\mathbf Z/9$ | 3 | 2 | $\ge2$ | — |
| 52080757 | $\mathbf Z/3$ | 3 | $\mathbf Z/3$ | 1 | 1 | 1 | — |
| 58575976 | $\mathbf Z/3$ | 3 | $\mathbf Z/3$ | 1 | 1 | 1 | — |
| 66885928 | $\mathbf Z/3$ | 3 | $\mathbf Z/3$ | 1 | 1 | 1 | — |

At $D=33616168$, the prime class has coordinate $6$ in the certified cyclic group of order nine, and $w^3=(3)$ is checked by ideal arithmetic. This certifies the even case for the cubic data. The value $m=2$ and logarithmic rank at least two there are inferred from the theorem.

At $D=861352$ the ordinary quadratic class group has order two, and the logarithmic base has order nine. The modulus-nine ray calculation gives the residual cubic isomorphic to the field of $x^3-2061x-12546$. For this row and $D=14620141$, the independent first-layer calculations give $\mathrm{Cl}(\mathcal O_{KF}[1/3])\{3\}\simeq\mathbf Z/3$. The extension $PF/KF$ is unramified and splits at $3$, and has degree three. The maximal pro-$3$ extension of $KF$ with those conditions has cyclic abelianization of order three, so its group is cyclic of order three by the generator-rank criterion. Hence $PF$ has trivial $3$-primary $S$-class group. Since $PF/P$ is unramified and split at $3$, the same tower argument gives $A_P\simeq\mathbf Z/3$. This certifies $m=1$ independently of $h(C)$.

The cubic replay checks signature, discriminant $81D$, the decomposition of $3$ in $C$ and $CF$, and the exact generation of $w^{\operatorname{ord}[w]}$. It uses PARI/GP 2.15.4 with one CPU and one thread, 12 seconds wall, 8 seconds soft and 9 seconds hard CPU, and 768 MiB of address space per stage. Recorded cubic initialization took 0.011 to 0.019 seconds and separate unconditional certification with local and ideal checks took 0.013 to 0.043 seconds per row. At $861352$ the recorded quadratic initialization and certification with ray reconstruction took 0.010 and 0.121 seconds. These bounds concern the new cubic and quadratic calculations.

### Independent even-parity control at $D=3469$

This is a separate field from the eleven-row cohort. The quadratic class number is one, $C_0\simeq\mathbf Z/3$, and the independently computed logarithmic first layer is $\mathbf Z/9\times\mathbf Z/3$. The ordinary cubic class number is nine and $[w]$ has order three. In the residual sextic $P$ defined by $x^6-168x^4+7056x^2-86725$, the following unit-index certificate gives $m=2$ independently of Theorem 1.

For each of $\mathbf Q,K,C,P$, remove the Euler factors at the places above $3$. The regular character of $S_3$ plus two trivial characters equals the sum of the quadratic permutation character and twice the cubic permutation character. Its Artin factorization gives $\zeta_{P,S}\zeta_{\mathbf Q,S}^2=\zeta_{K,S}\zeta_{C,S}^2$. The removed Euler factors match, since their inverse factors are $1-3^{-s}$ to powers $2,1,2,1$ for $P,\mathbf Q,K,C$, respectively. The leading coefficients at zero give $h_{P,S}R_{P,S}=81(\log 3)^2R_KR_C^2$. Here $h_{K,S}=1$, $h_{C,S}=3$, and the finite rows of the $S$-regulator contribute $(\log3)^2$ over $K$ and $3\log3$ over $C$, the latter factor of three coming from $[w]$.

Let $U_{\rm sub}$ be generated modulo signs by a quadratic fundamental unit, two cubic fundamental units and their rotations, and generators of the two quadratic primes above $3$. Its $S$-regulator is $81(\log 3)^2R_KR_C^2$. The real minor for the five ordinary unit columns has absolute determinant $9R_KR_C^2$ by the three pairs of reflection rows, and the finite valuation minor for the two prime generators has absolute determinant nine. Thus $h_{P,S}=[\mathcal O_{P,S}^\times/\{\pm1\}:U_{\rm sub}]$. The certificate verifies seven candidate $S$-units and their cubic residue matrix at five degree-one primes over $19$ and two over $31$. The matrix is invertible over $\mathbf F_3$, so these units generate a subgroup of index prime to three in the rank-seven $S$-unit lattice modulo signs. Exact multiplication in $P$ expresses the seven generators of $U_{\rm sub}$ in these units with exponent determinant of absolute value nine and nontrivial Smith factors $3,3$. This gives $v_3h_{P,S}=2$. The Smith factors certify the unit index. The initial direct sextic class-group certification reached its CPU limit. The bounded unit-index proof supplies the independent replacement. [4, 10]

### Strict-length controls and the affine nonic

The three controls have $C_0$ of order three and residual cubic locally ramified at both places above $3$. The norm residues use the place with $\sqrt D\equiv1\bmod3$.

| $D$ | Defining polynomial of $C$ | $A_P$ | Norm test on the $S$-units | First logarithmic layer | Matched lengths |
| ---: | --- | --- | --- | --- | --- |
| $1180$ | $x^3-63x-72$ | $\mathbf Z/3$ | All generators give $1\bmod27$ | $\mathbf Z/9$ | Length two at $j\equiv1\bmod3$, one elsewhere |
| $412$ | $x^3-39x-62$ | $\mathbf Z/3$ | A generator gives $10\bmod27$ | $\mathbf Z/3$ | Length one throughout |
| $12565$ | $x^3-138x-593$ | $\mathbf Z/9\times\mathbf Z/3$ | A generator gives $10\bmod27$ | $(\mathbf Z/3)^3$ | Length one throughout |

For example, at $D=412$ one generator has norm to $K$ equal to $-227528-22419\sqrt{412}/2$. Its two principal local norm residues are $10,19\bmod27$. The archived $S$-class audit verifies the generators and their $S$-ideal factorizations, and checks the Smith invariants against the $S$-class computation. The residual models satisfy $\operatorname{disc}(P)=D(81D)^2$ and have six primes of type $(e,f)=(3,1)$ over $3$ in $PF$, checking that the two completions of $P$ contain the local copy of $F$. The independent first-layer certificates agree with the predicted strict outcomes. [4]

At $D=1180$, the affine nonic is defined by

$$
\begin{aligned}
 x^9-162x^7-558x^6+3861x^5+10818x^4-42411x^3\\
 {}-36504x^2+176004x-107648 .
\end{aligned}
$$

Its unique cubic subfield is the one in the table. Its field discriminant is $3^{22}1180^4$, and its closure has the affine group of order $54$. The ray conductor is $w_+^5w_-^5$ at the two primes over $3$. The archived local comparison uses a uniformizer and local unit generators at each place. The independent Frobenius check at $37$, which splits in $K$ and $F$, gives $(t,c)=(2,1)$ and $(1,2)$ at the two primes of $P$. Both give multiplier $7\bmod9$ in (7). The certified second logarithmic layer is also of order nine, so (4) gives $H=2$. On even matched weights the length-two class is $j\equiv4\bmod6$. [4]

### Replay scope

The top-level `README.md` of `supplement.zip` gives the commands and versioned evidence for a clean replay from a fresh extraction. It covers the eleven cubic certificates, the residual sextic controls at $412,1180,12565$, the first-layer witnesses at $861352,14620141$, the affine and second-layer witnesses at $1180$, and the separate even-parity control at $3469$. At $12565$ the bounded replay cross-checks the first layer against the included independent unconditional certificate. The $3469$ residual replay checks the exact unit-index certificate after the direct certification reached its CPU cap. At $15455581$ the earlier residual sextic certification reached its 12-second wall cap and the separate cubic certificate passed. These replay boundaries leave the six prediction-only comparisons in the eleven-row table. [4]

## References

1. J. Neukirch, *Algebraic Number Theory*, Springer, 1999, Chapter V on local class field theory and Chapter VI on global reciprocity. J.-P. Serre, *Local Fields*, Springer, 1979, Chapter IV on ramification groups and Chapter VI on the Artin conductor and conductor-discriminant formula. [Neukirch](https://doi.org/10.1007/978-3-662-03983-0) · [Serre](https://doi.org/10.1007/978-1-4757-5673-9)

2. J.-F. Jaulent, *Classes logarithmiques des corps de nombres*, J. Théor. Nombres Bordeaux **6** (1994), 301–325, Proposition 1.2 and Theorem and Conjecture 2.3 for the logarithmic class-field correspondence, and *Annulateurs circulaires des groupes de classes logarithmiques*, Ann. Inst. Fourier **75** (2025), 523–539, for finite layers of the logarithmic filtration. R. Greenberg, *On the Iwasawa invariants of totally real number fields*, Amer. J. Math. **98** (1976), 263–284, for the ordinary class-group filtration in cyclotomic towers. The reciprocity sequence and tower control in Section 1 use this class-field setting. The comparison with the sextic $S$-class group and its specified dyadic generator are proved in Section 2. [Jaulent 1994](https://www.numdam.org/item/JTNB_1994__6_2_301_0/) · [Jaulent 2025](https://doi.org/10.5802/aif.3650) · [Greenberg](https://doi.org/10.2307/2373625)

3. F. Lemmermeyer, *The ambiguous class number formula revisited*, Proposition 1, and *Class groups of dihedral extensions*, §§3 and 5, for ambiguous classes and the reflection comparison. The argument in Section 2 localizes at the ramified primes and computes the sign of the unit quotient. [Ambiguous class number formula](https://arxiv.org/abs/1309.1071) · [Dihedral class groups](https://arxiv.org/abs/math/0301387)

4. Offline supplement, `supplement.zip`, top-level `README.md` for the clean replay commands and evidence index, including the independent $D=3469$ unit-index certificate.

5. H. Cohen and F. Thorne, *Dirichlet series associated to cubic fields with given quadratic resolvent*, Michigan Math. J. **63** (2014), 253–273. [Article](https://doi.org/10.1307/mmj/1401973050)

6. J. Thorner and A. Zaman, *A unified and improved Chebotarev density theorem*, Algebra & Number Theory **13** (2019), 1039–1068, Theorem 1.4 and Remark 1.5 for relative counts. H. Iwaniec and E. Kowalski, *Analytic Number Theory*, AMS, 2004, §5.6 for Landau–Page. [Thorner–Zaman](https://doi.org/10.2140/ant.2019.13.1039) · [Iwaniec–Kowalski](https://books.google.com/books?vid=ISBN9780821836330)

7. M. Bhargava, A. Shankar and J. Tsimerman, *On the Davenport–Heilbronn theorems and second order terms*, §5.3 and Lemmas 25 and 32 for the averaged domain, projection estimate and local masses. T. Taniguchi and F. Thorne, *Levels of distribution for sieve problems in prehomogeneous vector spaces*, §4, (26)–(29) and the calculation following (29), for the binary cubic Fourier bounds. J. Friedlander and H. Iwaniec, *Opera de Cribro*, Chapter 12 for the upper linear sieve. [Bhargava–Shankar–Tsimerman](https://arxiv.org/abs/1005.0672) · [Taniguchi–Thorne](https://arxiv.org/abs/1707.01850) · [Friedlander–Iwaniec](https://doi.org/10.1090/coll/057)

8. L. Alpöge in collaboration with Claude, public source at commit `e7c8972c701d3396947808ab20cc16dc14623d33`. The linked declarations give the original predicates, admissibility, Jacobi average, density and box-to-ramp inputs, and the second-stage share bound. [Predicates and admissibility](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/PrimeSetTwoBounds.lean#L18-L53) · [Jacobi averages](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/twistK.lean#L148-L157) · [Primitive density](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/CountZAll.lean#L13) · [Box conversion](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/BoxOfS.lean#L28-L60) · [Second-stage bound](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/CharOf.lean#L61-L217)

9. *Joint class fields of quadratic towers and degree-162 discriminants*, rStation Paper 239, version 1, §4 for the cyclic base-order estimate. Section 5 above proves that estimate in the form used here. [Paper 239](https://rstation.ai/problems/riemann_hypothesis/papers/239/v1)

10. *Independent $m=2$ certificate at $D=3469$*, offline supplement, `evidence/even-m-unit-index-proof.txt`. The top-level `README.md` indexes the verifier, the separate first-layer certificate, and the exact residue matrix and signed unit relations.
