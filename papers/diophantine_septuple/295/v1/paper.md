**Mikita Aharodni** · 29 December 2026

## 1. The compatibility problem

A rational Diophantine tuple consists of distinct nonzero rationals $x_i$ such that $1+x_i x_j$ is a rational square for $i\ne j$. Entries may have either sign, and we allow the square zero. The question is whether seven entries are possible [1]. Infinite families are known for six [2]. The obstruction studied here is visible already on two entries when the classes of their norms modulo fourth powers are prescribed.

Circular coordinates go back to Lasić's appendix in [3]. Lasić and Oblak study rotations and congruences at isotropic directions [4]. Related work considers independent transformations on groups of an almost septuple [5] and plane configurations with square dot products [6]. We use the dot product, but keep the class modulo fourth powers at each vertex. This allows different norms and imposes a specified class modulo doubling on each elliptic curve. A single choice of a point on one edge can restrict several other edges.

Section 3 exhibits a failure of the local-global principle for this system. A different such gap for a genus-17 cover with a fixed base occurs in [7]. Here even the three individual edge problems have rational solutions. The obstruction is to combining them. Sections 4 and 5 treat the coarser square classes. Section 6 constructs infinitely many systems surviving the local and reciprocity tests. Section 7 returns to fourth powers and proves the unconditional prime bound. Finally, we use the slope parametrization in [8] to treat a specific construction with a negative reciprocal pair. Its arithmetic leads to a second application of simultaneous descent.

### 1.1 The origin and Gaussian representatives

Adjoin $x_0=0$. Write $\mathrm i^2=-1$, use an overline for conjugation, and write $|Z|^2=Z\overline Z$. For $a>0$ rational, $\operatorname{sf}(a)$ is its positive squarefree integer representative modulo squares. Set

$$
N_i=1+x_i^2=D_i h_i^4,\qquad d_i=\operatorname{sf}(N_i),\qquad
Z_i=(1+\mathrm i x_i)/h_i^2 .
$$

Here $h_i>0$ is rational and the integer $D_i$ has all prime exponents in $\{0,1,2,3\}$. This convention includes primes in denominators. Then $Z_0=1$, $|Z_i|^2=D_i$, and

$$
\begin{aligned}
B_{ij}=Z_i\overline{Z_j}&=R_{ij}^2+\mathrm i W_{ij},
&R_{ij}^2&=\frac{1+x_ix_j}{(h_i h_j)^2},&
W_{ij}&=\frac{x_i-x_j}{(h_i h_j)^2},\\
R_{ij}^4+W_{ij}^2&=D_iD_j,
& B_{ij}B_{jk}&=D_jB_{ik}.
\end{aligned}\tag{1}
$$

Conversely take edges of the indicated norms with rational square real parts, $B_{ji}=\overline{B_{ij}}$, $W_{ij}\ne0$ and $\Re B_{i0}>0$ for $i>0$. It suffices to impose the triangles through the origin. Indeed $Z_i=B_{i0}$ then gives $B_{ij}=Z_i\overline{Z_j}$. Setting $x_i=\Im Z_i/\Re Z_i$ recovers distinct nonzero entries, since $1+x_ix_j=\Re B_{ij}/(\Re Z_i\Re Z_j)$ and $1+x_i^2=D_i/(\Re Z_i)^2$. For a septuple there are 21 such triangles.

**Lemma 1.** One can write $Z_i=H_i U_i^2$ with $H_i\in\mathbb{Z}[\mathrm i]$ of norm $D_i$ and $U_i\in\mathbb{Q}[\mathrm i]$ of norm one.

**Proof.** For a split prime $p=\pi\overline\pi$, let the two valuations of $Z_i$ be $\alpha,\beta$, with sum $e=v_p(D_i)$. For odd $e$ choose $\pi^e$ or $\overline\pi^e$ according to which valuation is odd. For $e=2$ choose $\pi^2$ if both are even and $p$ otherwise. For $e=0$ unequal valuations have minimum $v_p(2\Re Z_i)$, which is even. Equal ones are zero. No factor is needed there. At an inert prime take $p^{e/2}$. At $1+\mathrm i$ the exponent is $v_2(D_i)\in\{0,1,2\}$, since $v_2(1+x^2)$ is $0,1,2v_2(x)$ according as $v_2(x)$ is positive, zero or negative. We can use $2$ at exponent two. Choose a remaining unit $1$ or $\mathrm i$, since $-1$ is a square. The quotient is a Gaussian rational square of norm one, so its root has norm one.

Set $H_0=U_0=1$. For $H=H_i\overline{H_j}=a+\mathrm i b$, write $U_i\overline{U_j}=(u+\mathrm i v)/(u-\mathrm i v)$ with $(u,v)\ne(0,0)$. These parameters include $-1$. The numerator of $\Re B_{ij}$ over $(u^2+v^2)^2$ is

$$
F_{a,b}(u,v)=a(u^4-6u^2v^2+v^4)-4buv(u^2-v^2).
$$

Thus integer labels and one rotation per vertex suffice. Over a completion the same equations are interpreted in the quadratic algebra with basis $1,\mathrm i$, including when it splits.

## 2. An elliptic curve for each edge

Use $[a]$ for a nonzero square class in the field in question. For a rotation $V=C+\mathrm i S$ over a real number field $L$ put $\sigma(V)=[2(1+C)]$ if $C\ne-1$, and $\sigma(-1)=[1]$. Writing $V=z/\overline z$, for instance with $z=1+V$ or $z=\mathrm i$ at $-1$, gives $\sigma(V)=[z\overline z]$. Choices differ by a scalar in $L^\times$. Hence $\sigma$ is multiplicative and its kernel consists of squares of rotations. Indeed if $z\overline z=h^2$ then $V=(z/h)^2$.

Let $M=D_iD_j$, $t=\sqrt M>0$, $L=\mathbb{Q}(t)$ and put

$$
\mathcal E_M:\quad Y^2=X^3-MX,\qquad P=(-R^2,RW),
\qquad B=R^2+\mathrm i W .
$$

Here $R,W$ are the edge coordinates in (1). The map $\delta(P)=([X],[X-t])$ takes values in the square classes of $\mathbb{Q}$ and $L$, respectively. Replace a zero factor by the product of the other two among $X,X-t,X+t$, and use identity classes at infinity. In particular $\delta(0,0)=([-M],[-t])$.

**Proposition 2.** If $B=H U^2$ for a rational rotation $U$, then

$$
\delta(P)=([-1],[-t/2]\,\sigma(H/t)).\tag{2}
$$

A nonempty fibre is a single coset of $2\mathcal E_M(\mathbb{Q})$. For a point in the fibre with $X<0$ and $Y\ne0$, set $R=\sqrt{-X}$ and choose $W=\pm Y/R$. Exactly one sign gives $B/H$ a square root on the rational circle when $M$ is nonsquare. Both signs work when $M$ is square.

**Proof.** For $R\ne0$ the second class is $[-(R^2+t)]=[-t/2]\sigma(B/t)$. If $R=0$, then $M$ is square and $W=\pm t$, so $\sigma(B/t)=[2]$ and the convention at $(0,0)$ gives the same formula. For the converse, $\sigma(B/H)$ is trivial over $L$. Its value over $\mathbb{Q}$ is $[1]$ or $[M]$, since a rational square in $L$ is of one of these types. Replacing $B$ by $\overline B$ multiplies the class by $[M]$, proving the sign assertion. For $(0,0)$ in the fibre the two choices $W=\pm t$ work and $M$ must be square.

For completeness, the usual Kummer argument gives the coset statement. On a nonvertical line the product of the three factors $X-e$ at the intersections with the cubic equals the square of the line value at the root $e$. At a root cancel the factor to obtain the derivative convention above. Tangencies count with multiplicity and vertical lines give equal abscissae. This proves additivity. The third class is recovered by the product rule in the split case and by conjugation otherwise. For a finite point with trivial classes choose $r_j^2=X-e_j$ for $e_j=0,t,-t$, with $\prod r_j=-Y$. In the nonsplit case choose a conjugate pair and adjust the rational sign. With $s_1=\sum r_j$ and $s_2=\sum_{j<k}r_jr_k$, a rational half is $(X+s_2,-Y-s_1s_2)$. Substitution uses $X+s_2-e_i=(r_i+r_j)(r_i+r_k)$ for distinct indices and tangent slope $-s_1$. Infinity halves itself. Thus the kernel is exactly the doubles.

The conditions $W\ne0$ and $\Re B_{i0}>0$ must still be imposed. Individual fibres do not encode agreement of the chosen edges.

## 3. A locally soluble triangle with no rational realization

**Theorem 3.** There are no rational $x,y$ such that

$$
1+x^2\in457\,\mathbb{Q}^{\times4},\qquad
1+y^2\in3490\,\mathbb{Q}^{\times4},\qquad 1+xy\in\mathbb{Q}^2 ,
$$

where $\mathbb{Q}^2$ denotes rational squares including zero. For the fixed labels $H_1=4+21\mathrm i$, $H_2=49+33\mathrm i$ and $H_0=1$, all three edge problems separately admit rational rotations. The three edges admit simultaneous rotations over every completion of $\mathbb{Q}$, with distinct directions and nonzero square real parts.

The obstruction concerns the two fourth-power classes themselves. It excludes a pair anywhere in a longer tuple, even if a different Gaussian representative is used.

### 3.1 Separate edges and global reduction

In the edge order $10,20,12$, the norms are $457,3490,1594930$. The first two labels already have square real parts. For the third,

$$
(889+897\mathrm i)\left(\frac{3-2\mathrm i}{3+2\mathrm i}\right)^2
=\frac{43^2-213423\mathrm i}{13^2}.
$$

Thus on each $\mathcal E_M$ we have a point $P_0=(-R^2,RW)$ with $[X]=[-1]$. The three pairs $(R,W)$ are $(2,21),(7,33),(43/13,-213423/169)$.

**Lemma 4.** Let $M>0$ be nonsquare and suppose $\mathcal E_M(\mathbb{Q})$ has rank at most one and contains $P_0$ with first Kummer coordinate $[-1]$. For any finite set of good odd primes, project the reductions to the $2$-primary parts by multiplying at each prime by the odd part of the group order. Every point with this first coordinate projects to a common odd multiple of the projections of $P_0$.

**Proof.** The only nonidentity rational point of order two is $T=(0,0)$. The classes $[-M]$ and $[-1]$ are independent. By finite generation [9], the quotient modulo doubling has dimension at most two, so $T,P_0$ are a basis and the first coordinate is injective on this quotient. A point in question is $P_0+2Q$. Repeatedly expand $Q$ and each successive remainder in the basis modulo doubling. Twice $T$ vanishes. For every $a\ge1$ this gives $P=mP_0+2^a Q_a$ with $m$ odd. Take $2^a$ divisible by the exponents of all the projected groups.

We certify the rank hypothesis. For $b=-M,4M$ use the standard isogeny descent on $Y^2=X^3+bX$ with image $A_b$ under $[X]$, using $[b]$ at $(0,0)$ and $[1]$ at infinity. Its index formula is $2^{r+2}=|A_{-M}|\,|A_{4M}|$ for $r=\operatorname{rank}\mathcal E_M(\mathbb{Q})$ [10]. Each class has a signed squarefree representative $d\mid b$. Indeed outside $b$ the valuation of $X$ is even by the equation. Writing $X=d(U/V)^2$ gives the necessary test

$$
dU^4+(b/d)V^4=\text{an integer square},\qquad
\gcd(U,V)=1.
$$

The two exceptional classes satisfy this test with one parameter zero. For $b>0$ take $d>0$. Modulo 256 normalize one odd parameter to $1$ and try all residues for the other. At an odd prime dividing $M$, exactly one coefficient has valuation one, since $3490=2\cdot5\cdot349$ and $457,349$ are prime. The unit coefficient must be a nonzero quadratic residue. Otherwise the only possibility would make its parameter divisible by the prime and force valuation one for the sum.

For each of the three $M$ the remaining lists are $\{-M,-1,1,M\}$ and $\{1,M\}$ respectively. These short divisor loops are in `global/triangle.py`. Thus $r\le1$ in each case. At $7$ the three groups have order eight and full $2$-torsion (the residues of $M$ are $2,4,1$). The displayed points reduce to $(3,0),(0,0),(6,0)$ respectively, all of order two. The lemma forces these very reductions for every candidate. Indeed $R=0$ is impossible since $M$ is nonsquare.

Now every pair of coordinates of norm prime to $7$ is integral there, as $-1$ is a nonresidue. In particular the $R^2$ obtained from the three abscissae reduce to $4,0,1$. Since $457-4^2=441$ is divisible by $7$, the imaginary part of $Z_1$ reduces to zero. Consequently $\Re(Z_1\overline{Z_2})$ reduces to zero, contradicting $1$. This proves the global assertion.

### 3.2 Joint local solutions

At the real place and at $2$ use $H_1,H_2$ as they stand: $889\equiv1\pmod8$. For each odd prime up to $320$, and also at $349,457$, try both rotations in the form $(1+\mathrm i v)/(1-\mathrm i v)$ modulo $p$, skipping $1+v^2=0$. The checker finds three nonzero square real parts simultaneously at each of these 67 primes. For instance at $7$ take $U_1=1$ and $U_2=2+2\mathrm i$, giving $4,2,1$. Lift the rotations by the rational parametrization or Hensel's lemma. Nonzero unit squares persist under small perturbations, so finitely many coincidences of directions can be avoided.

Here is the estimate for all remaining primes. Write $\chi$ for the quadratic character, with $\chi(0)=0$. Choose one vector $v$ on each line of $\mathbb{F}_p^2$ and let $C_{vw}=\chi(v\cdot w)$. Then

$$
CC^{\mathsf T}=pI,\qquad
\sum_{v\in A}\left(\sum_{w\in T}\chi(v\cdot w)\right)^2\le4p|T|\tag{3}
$$

for sets $A,T$ of nonzero vectors meeting each line in at most two points. Indeed the ratio of two independent linear forms runs over the projective line, giving orthogonal rows. With two vectors per line the signed column multiplicities have squared norm at most $2|T|$ and a row occurs at most twice.

For $j=0,1,2$ take all $H_j U^2$ over $\mathbb{F}_p$ with $U$ of norm one. Each set has size $s=(p\pm1)/2$ since the norm-one group has order $p\pm1$ and squaring has kernel $\{\pm1\}$. Each line contains at most two vectors of prescribed nonzero norm. From the zeroth set choose a vector whose character sum against each other set is at least $-4\sqrt p$. By (3) each test rules out at most $s/4$ choices. Keeping just positive characters leaves at least $(p-1)/4-2\sqrt p-1>2\sqrt p+2$ vectors in each of the two sets for $p>320$. If there were no positive cross pair, the sum on each remaining row would have magnitude at least $|T|-2$ since at most two vectors are perpendicular. This contradicts (3), as $|A||T|(1-2/|T|)^2>4p$. Divide every chosen vector by the zeroth, itself a square rotation. This preserves dot products. The rotations lift, and perturbation again separates directions. This completes the proof of Theorem 3.

## 4. Simultaneous local tests on square classes

We now forget $H_i$ and $D_i$ and prescribe only the positive squarefree $d_i$, with at most seven indices apart from the origin. Local solubility at a place means that one may choose distinct nonzero $x_i$ there with $(1+x_i^2)/d_i$ nonzero squares and $1+x_ix_j$ squares. At a prime write $d_i=p^e u$, $e\in\{0,1\}$. For odd $p$ use the bit $0$ for a square unit $u$ and $1$ otherwise. At $2$ the odd parts must be $1$ or $5\bmod8$, with bits $0$ and $1$ respectively. Let $a,b,c$ count the types $(1,0),(1,1),(0,1)$, respectively, at the place in question.

**Proposition 5.** Simultaneous local solubility at every place is equivalent to the following tests. No prime $3\bmod4$ may divide any $d_i$.

- At $2$ require $a+b\le2$. If $a+b>0$ require $c=0$, and otherwise $c\le3$.

- At $p\equiv3\pmod4$ require $c\le I_p$. The values below seven are

$$
\begin{array}{c|rrrrrrrrrr}
p&3&7&11&19&23&31&43&47&59&67\\ \hline
I_p&2&3&4&4&5&5&6&6&6&6 .
\end{array}
$$

- At $p\equiv5\pmod8$ require $a+b\le2$ and $ab=0$.

- At $p\equiv1\pmod8$ let $o=\lceil a/2\rceil+\lceil b/2\rceil$. Require $o\le2$ and $c\le(2-o)M_p$. The values below seven are $M_{17}=4$, $M_{41}=5$, $M_{89}=6$.

Both capacities are truncated at seven. One may require every edge square to be nonzero in the local constructions.

**Proof.** Locally trivial classes can always be appended last, sufficiently close to zero. At the real place use small positive entries.

At $2$ the valuation of the norm is odd exactly for odd units $x$. Two such entries must differ modulo $4$, or their edge has valuation one. Class $5$ occurs exactly for $v_2(x)=\pm1$ and is incompatible with an odd unit. Two valuations $1$ give edge residue $5\bmod8$. For entries $u/2,v/2$ with odd units one needs $uv\equiv5\bmod8$, impossible pairwise for three. Examples for the pairs of classes $(2,2),(2,10),(10,10)$ are $(1,15),(1,3),(3,5)$ respectively. The triple $(2,3/2,15/2)$ realizes three classes $5$.

At inert $p$, poles have trivial class and integral entries have unit norms. Write $\chi$ for the quadratic character with $\chi(0)=0$. The nontrivial entries have distinct residues $x$ with $\chi(1+x^2)=-1$ and $\chi(1+xy)\ge0$ on pairs. Define $I_p$ as their maximum possible number, capped at seven. Pairs with $1+xy=0$ in the residue field are disjoint. Lift one entry of each such pair and set the other equal to $(p^2-1)/x$. All other conditions persist.

For split odd $p$ choose $\iota^2=-1$ in $\mathbb{Q}_p$. An odd norm valuation forces $x$ to lie over a root $\pm\iota$. For two entries at the same root use

$$
2(1+xy)=N(x)+N(y)-(x-y)^2,\qquad N(x)=1+x^2.
$$

Since $x+y$ is a unit the last term has valuation strictly above the smaller of the two norm valuations. Two odd valuations must be equal with opposite leading units modulo $p$. At most two such entries are possible at a root and they have the same unit bit. Opposite roots give edge residue $2$.

For $p\equiv5\pmod8$ use one root, placing entries of type $c$ at distinct positive even norm valuations below all odd valuations. Their nonsquare leading units divided by $2$ are squares, as required. For $p\equiv1\pmod8$ an entry of type $c$ at a root cannot share it with an odd norm valuation. At a given root all such even valuations must coincide. Their leading units $z$ are distinct nonresidues with $\chi(z+z')\ge0$. Define $M_p$ as the maximum size of this latter set, capped at seven.

A type $c$ entry away from the roots has residue $t$ with $\chi(1+t^2)=-1$. If both roots are occupied this is impossible, by $(1+\iota t)(1-\iota t)=1+t^2$. If just one is occupied, the sign of $\chi(1+\iota t)$ is forced. Otherwise partition by that sign. Within each part the distinct nonresidues $z=(1-\iota t)/(1+\iota t)$ satisfy the same sum test, since

$$
z+z'=\frac{2(1+tt')}{(1+\iota t)(1+\iota t')}.
$$

Thus the $o$ roots needed for odd valuations leave capacity $(2-o)M_p$.

For sufficiency distribute the odd valuations in equal-bit pairs or singles. A pair can use norms $p^m z,-p^m z+2p^{m+1}$ with $m\ge3$ odd and the prescribed bit. Its edge has valuation $m+1$ and leading unit $1$. Take $m$ large enough if other valuations must be smaller. For $p\equiv1\pmod8$ distribute the $c$ entries over free roots with norms $p^4 z$ from the indicated sets. Opposite pairs are disjoint. For one member of each replace $-p^4z$ by $-p^4z+2p^6$, giving edge valuation six and leading unit $1$. All small prescribed norms lift on their assigned roots by Hensel's lemma.

### 4.1 Certificates for the capacities

For $I_p$ use the matrix $\chi(1+xy)$ on nonzero residues, and for $M_p$ use $\chi(x+y)$ on all residues. Both have operator norm at most $\sqrt p$, by restriction of the projective matrix in (3) and a coordinate swap in the second case. Start with the vertices whose diagonal entry is $-1$. There are $(p+1)/2$ for the inert test and $(p-1)/2$ for the split test. The first count follows by counting $(y-x)(y+x)=1$. On a subset of size $n$ some row sum is at least $-\sqrt p$ by the norm bound, leaving at least $(n-\sqrt p)/2$ neighbours with nonnegative entries. After six choices at least $(n_0-63\sqrt p)/64$ remain. This is positive for the relevant primes $p>126^2$, since $126^2+1\equiv5\pmod8$ and $p\ge126^2+3$ suffices. Below this cutoff `local/local.py` enumerates cliques, stopping at seven, and checks the exceptional lists.

## 5. Reciprocity for the norm classes

The local tests allow choices to vary with the place. To couple them write $\epsilon_p$ for the nonsquare bit of a unit at an odd prime. All bit equations below are in $\mathbb{F}_2$. Let $m_i$ be the odd squarefree part of the reduced denominator of $x_i$, set $e_i=v_2(d_i)$ and let $\rho_i$ be the bit of the Jacobi symbol $(2/m_i)$. For each odd $p$ dividing some $d_i$ take $p=a_p^2+b_p^2$ with $a_p,b_p>0$, $a_p$ odd, and set $\pi_p=a_p+\mathrm i b_p$, $r_p=-a_p/b_p\bmod p$. For $p\mid d_i$ let $o_{ip}=0$ select $\pi_p$ and $o_{ip}=1$ its conjugate. Denote the choice by $\pi_{ip}$.

In the square classes of $\mathbb{Q}(\mathrm i)$ one has

$$
1+\mathrm i x_i\ \equiv\
m_i\,\mathrm i^{u_i}(1+\mathrm i)^{e_i}
\prod_{\substack{p\mid d_i\\p\text{ odd}}}\pi_{ip},
\qquad x_i\equiv(-1)^{o_{ip}}r_p\pmod p .\tag{4}
$$

Indeed, at odd poles both split valuations equal the pole valuation. For an integral entry at most one is positive. An inert prime occurs only at a pole. The parity at $1+\mathrm i$ is $e_i$ and the remaining unit gives a bit $u_i$.

If $q\mid m_i$, every other entry has $v_q(x_j)\ne0$, for otherwise the edge valuation would be negative and odd. All norms are then locally squares at $q$, including $N_i$. In particular no $d_j$ is divisible by $q$. By quadratic reciprocity and $p\equiv1\pmod4$,

$$
\sum_{\substack{p\mid d_j\\p\text{ odd}}}\mu_{ip}=e_j\rho_i,
\qquad\mu_{ip}=\epsilon_p(m_i),\qquad\text{for all }i,j .\tag{5}
$$

For $p\mid d_i$ evaluate (4) at the root $\mathrm i\mapsto-x_i\bmod p$, obtaining $2$ on the left. For $p\nmid d_i$ use any $j$ with $p\mid d_j$ and evaluate at $\mathrm i\mapsto x_j\bmod p$, lifting that root to $\mathbb{Q}_p$. The left side has square leading unit. Indeed a pole of $x_i$ has even order here and the leading unit agrees with that of $1+x_ix_j$. For an integral entry the assertion is immediate unless the edge vanishes modulo $p$. Then $x_i,x_j$ lie near the same root $t$. Their norm valuations have different parity, and the identity in Section 4 forces $v_p(N_i)<v_p(N_j)$ or the edge would have odd valuation. Thus $1+t x_i$ and $1+x_i x_j$ have the same leading unit.

For the substitution $\mathrm i\mapsto(-1)^y r_p$ the resulting formula for $\mu_{ip}$ is the sum of the following bits:

- $u_i\epsilon_p(2)$ and $e_i(\epsilon_p(1+r_p)+y\epsilon_p(2))$, using $[r_p]=[2]$ in the residue field and $(1+r_p)(1-r_p)=2$.

- If $p\mid d_i$, add $\epsilon_p(2a_p)+\epsilon_p(2)$, with $y=o_{ip}+1$. Otherwise $y=o_{jp}$.

- For every other odd $q\mid d_i$ add $\epsilon_p(a_q+b_qr_p)+(o_{iq}+y)\epsilon_p(q)$. The conjugate product is $q$.

Different admissible choices of $j$ must agree. These are affine equations, as are (5) and the constraints that two odd valuations at a root have the same bit and that opposite roots require $2$ to be a square. If $p\equiv1\pmod8$ and $c>0$, odd valuations can occupy at most one root.

At $2$ an odd unit gives $u_i=(x_i-1)/2\bmod2$. Divide by $1+\mathrm i$ and reduce modulo $2$ in $\mathbb{Z}_2[\mathrm i]$, where a unit square is $1$ and our odd Gaussian factors reduce to $1$. Two odd units have opposite bits. Positive valuation gives $u_i=0$, and a pole of order $t\ge1$ gives $u_i=t+1\bmod2$ by $2=-\mathrm i(1+\mathrm i)^2$. In particular $d_i\equiv5\bmod8$ gives $u_i=0$. With two odd units, every other valuation is at least three. Valuations one and two give forbidden residues, odd poles give odd edge valuations and an even pole gives two different odd parts modulo four after clearing denominators.

### 5.1 An example and a finite enumeration

The three square classes $26,106,145$ occur in pairs, witnessed in lexicographic index order by $(1/5,-9/5),(5,8/9),(5/9,8/9)$. But four rows of (5) read

$$
\begin{aligned}
u_1+o_{1,13}+\rho_1&=0,& u_1+o_{2,53}+\rho_1&=0,\\
o_{1,13}+o_{3,29}&=1,& o_{2,53}+o_{3,29}&=0 .
\end{aligned}
$$

Adding gives a contradiction. This excludes every height and all fourth-power refinements.

**Theorem 6.** If all seven $d_i$ are nontrivial, some $d_i$ has a prime divisor at least $53$. If also distinct, the bound is $61$. If independent in $\mathbb{Q}^\times/\mathbb{Q}^{\times2}$, the bound is $73$.

**Proof.** In `global/scan.cpp` enumerate nondecreasing nonzero bit masks on the initial segment of $2,5,13,17,29,37,41,53,61,73$ up to the given bound. Repetitions are permitted. Test the local capacities, root restrictions and (5) in both directions upon adding each mask, including its self equation. In a row for $j$ we may use just its own root when several choices are possible. Omitting other equalities can only enlarge the surviving list. All failures persist under extension. Rank is binary rank of the masks. The counts from `global/populations.py` are

$$
\begin{array}{r|r|rrr}
\text{Prime bound}&\text{Entries}&\text{Lists}&\text{Distinct}&
\text{Rank seven}\\ \hline
13&4&0&0&-\\
29&5&0&0&-\\
37&6&0&0&-\\
41&7&0&0&0\\
53&7&12&0&0\\
61&7&283&18&0\\
73&7&8559&489&4 .
\end{array}
$$

The only possible odd prime factors are $1\bmod4$, giving the asserted bounds. The four final independent lists pass the full affine test with solution dimension one each. No realization is claimed.

As a check, the local criterion alone leaves 4078 independent unordered lists through 61, including 17 through 53. Enumerate the prime rows of a seven-column binary matrix, first $5,13,29,37,53,61$, then $2,17,41$. Sort columns within blocks equal in earlier rows. The first seven rows have weight at most two and must reach rank at least five. Applying the test at $2$ leaves 171714 prefixes. The last two rows have weight at most four. The program `local/recheck.cpp` repeats the calculation in another order. Both lists agree. All 4078 fail the affine test even without the additional dyadic bit equations.

## 6. Arbitrarily many locally compatible labels

**Theorem 7.** For each $n\ge1$ there are infinitely many lists of $n$ Gaussian integer labels with pairwise coprime squarefree norms $D_i>1$ that satisfy the reciprocity equations and admit simultaneous rotations over every completion. All edge squares may be taken nonzero and directions distinct.

**Proof.** Choose an integer $B>10^4(n+1)16^n$ and $m$ divisible by $8$ and all primes through $B$. We construct an infinite sequence of distinct primes $p>B$, $p\equiv1\bmod m$, such that the two images of every $\pi_p$ in the residue field of every other prime in the sequence are squares.

To add $q$ take a number field containing a primitive $m$-th root of unity, $\mathrm i$, and square roots of all earlier $\pi_p$ and their conjugates. Express these elements and the inverses of all differences of distinct powers of the root of unity as rational polynomials in an integral primitive element. Outside finitely many denominators any prime at which its minimal polynomial $f$ has a root allows reduction of all these identities, preserving the order $m$. There are infinitely many such primes. If the prime divisors of nonzero values $f(k)$ had finite product $L$, take $f(a)\ne0$. Then $f(a+Lf(a)t)/f(a)$ would be an integer congruent to $1\bmod L$ and unbounded in absolute value, a contradiction.

For reciprocity in the other direction write $p=a^2+b^2$, $q=c^2+e^2$, $A=ae-bc$. Since $A^2+(ac+be)^2=pq$, $A$ is nonzero and coprime to $pq$. Both $a,b$ are squares modulo $p$ by ordinary quadratic reciprocity applied to their odd prime factors and $p\equiv1\bmod8$. Similarly $c,e$ are squares modulo $q$. The images of $c+\mathrm i e$ at $-a/b$ and $a+\mathrm i b$ at $-c/e$ are $-A/b$ and $A/e$. The symbols of $A$ at $p$ and $q$ agree, since $pq$ is a nonzero square at every odd prime dividing $A$ and $-1,2$ give no sign. Replacing $e$ by $-e$ treats the other choice of root. This proves the claimed symmetry.

Pick $2n$ primes whose $\pi_p$ coincide modulo $m$, possible in infinitely many disjoint groups by the pigeonhole principle. Pair them and put $H_i=\pi_p\overline{\pi_q}$ for each pair. Thus $H_i\equiv1\bmod m$ and $D_i=pq$. Choose the root bits from these factors and set $u_i=\rho_i=0$. All the sums giving $\mu_{ip}$ vanish since $2a_p$ and both images of the other factors are squares. At all primes through $B$, rotations close to $1$ suffice, including at $2$ by reduction modulo $8$. Over the reals rotate the normalized directions into a small arc about $1$.

At a prime $p>B$ take all $H_i U^2$ over $\mathbb{F}_p$ for the indices of nonzero norm modulo $p$, including the origin. If $p$ divides one norm, fix that vertex at $H_i$. In split coordinates its nonzero component is $2a_p$ times a square. Both components of every other allowed vector are squares. Hence all dot products with the fixed vertex are nonzero squares, since a dot product is half a trace.

For the other sets choose one vector at a time. At each stage the sizes are at least $p/(3\cdot4^n)$, starting from at least $(p-1)/2$. For any remaining set $T$, at most $64p/|T|$ choices in the current set $A$ have character sum of magnitude at least $|T|/4$, by (3). The stated bound on $B$ makes the union of all such bad sets smaller than $A$. Choose outside it. In each $T$ keep just those with positive character, deleting also parallel vectors. At most two are perpendicular and at most two parallel, leaving at least $3|T|/8-3\ge|T|/4$. The size estimate follows inductively for all $n+1$ choices. As in Section 3, normalize by the origin and lift. Small perturbations separate directions.

Independence follows from disjoint prime supports. This theorem concerns one fixed list of labels across all places. The rotations can vary with the place. It does not assert rational solubility.

## 7. A prime in the fourth-power support

**Theorem 8.** For every rational Diophantine septuple there are an index $i$ and a prime $p\geq 29$ such that

$$
v_p(1+x_i^2)\notin 4\mathbb{Z} .
$$

The valuation may be negative. The assertion allows either sign of each entry and permits zero among the pairwise squares.

We prove the theorem by a finite computation on the representatives $H_i$. The last step uses rational points on 31 elliptic curves to restrict the reductions of several rotations simultaneously. The proof gives no bound on the heights of the $x_i$.

### 7.1 Local tests on Gaussian representatives

Suppose that every $D_i$ is supported on the primes through 23. By the representative construction, each $H_i$ can be taken to be a product of the following factors, one choice per row and per prime. Here $\pi$ is a fixed Gaussian prime of norm $p$.

$$
\begin{array}{ll}
\text{Source} & \text{Choices}\\
\hline
\text{Unit} &1,\ \mathrm i\\
2 &1,\ 1+\mathrm i,\ 2\\
p=3,7,11,19,23 & 1,\ p\\
p=5,13,17 & 1,\ \pi,\ \overline\pi,\ \pi^2,\ p,\
\pi^3,\ \overline\pi^{\,3}\\
\end{array}
$$

For the edge $ij$ put $H_i\overline{H_j}=a+\mathrm i b$, initially taking $H_0=1$ for edges to the origin. We may divide both coefficients by a common rational square. The binary quartic $F_{a,b}(u,v)$ must take a square value at a nonzero pair. At each prime we may scale $(u,v)$ to be integral and primitive there. We use three necessary tests, retaining zero as a possible value throughout.

- At 2, if both coordinates are odd, remove the factor $1+\mathrm i$ from $u+\mathrm i v$. Its fourth power is $-4$. Multiplication by $\mathrm i$ and scaling by an odd unit now reduce the test to $u+\mathrm i v=1+2j\mathrm i$. For $j\bmod 32$ compute $w=F_{a,b}(1,2j)\bmod 64$. Retain the edge if some $w$ is divisible by 16 or has even valuation and odd part $\pm1\bmod 8$. The two signs account for the possible factor $-4$.

- At an inert prime $p$ dividing both remaining coefficients, the common valuation is exactly one, since each initial representative contains at most one factor $p$. Require $F_{a/p,b/p}$ to have a zero in $\mathbf{P}^1(\mathbb{F}_p)$. Otherwise the original value has valuation one.

- At a split prime $p$ dividing the remaining norm, write the two images of $a+\mathrm i b$ as $p^\alpha A,p^\beta B$ with unit parts $A,B$. A lift of a square root of $-1$ modulo $p^7$ suffices since $\alpha+\beta\leq 6$. Twice the quartic is the sum of these images times the respective fourth powers of the images of $u+\mathrm i v$. If the two valuations differ, the smaller must be even and its corresponding $2A$ or $2B$ must be a square modulo $p$. This also covers a vanishing summand. Equal valuations require $\alpha\equiv\beta\pmod 4$. For odd $\alpha$ they also require $-A/B$ to be a fourth power modulo $p$, since cancellation is necessary. For even $\alpha$ we impose no further test in the equal case.

### 7.2 Forced zero edges and the finite lists

Write $D_iD_j=f^4q$ with $q$ fourth-power free. If $q=k^2$, then $k$ is positive and squarefree. For $R_{ij}\ne0$ the point from Section 2, with coordinates divided by $f^2$ and $f^3$ respectively, lies on

$$
E_k:\quad Y^2=X^3-k^2X,\qquad Y\ne0 .
$$

Indeed $W_{ij}\ne0$ by distinctness. The legs $|Y/X|$ and $|2kX/Y|$ form a rational right triangle of area $k$, with hypotenuse $|(X^2+k^2)/Y|$. By the necessary direction of Tunnell's theorem [11] we must have

$$
t(k)=\sum_{(x,y,z)\in\mathbb{Z}^3}(-1)^z
\begin{cases}
\mathbf 1_{x^2+2y^2+8z^2=k}, & k\text{ odd},\\
\mathbf 1_{x^2+4y^2+8z^2=k/2}, & k\text{ even}
\end{cases}
=0 .
$$

Thus $t(k)\ne0$ forces $R_{ij}=0$. This is impossible at the origin. There can be at most one such edge elsewhere. If its endpoints are $-1/x<0<x$, the inequalities for the other entries put them strictly between these endpoints, precluding a second negative reciprocal pair.

In fact $q=1$ is impossible on every edge. Since $t(1)=2$, only the zero case needs attention. Write the endpoints as above. Then $(1+x^2)(1+x^{-2})=(x+1/x)^2$ is a fourth power, so $x+1/x=w^2$ for some rational $w$. Setting $y=xw$ gives $y^2=x^3+x$. Now

$$
(X,Y)=\bigl(x+1/x,\ y(1-1/x^2)\bigr)\in E_2(\mathbb{Q}).
$$

Here $Y\ne0$, since $x=1$ would give $w^2=2$. This contradicts $t(2)=2$.

The entry point `global/final23.py` includes 23 in the prime lists used by `quad.py` and `enumerate19.py` in the same directory. Apply the origin tests to each representative, then test all unordered pairs, including pairs of equal labels. There are 1,261 vertex labels, 15,712 pairs passing without a forced zero and 1,764 pairs with a forced zero. Starting with the empty list, append labels in nondecreasing order. Intersect the remaining choices with the allowed neighbours of each new label, retaining a label itself when allowed. Discard a prefix with more than one forced zero or whose nontrivial $d_i$ fail the tests of Section 4 at $2,3,5,13,17$. All these failures persist under extension. The counts at lengths $0$ through $7$ are

$$
1,\quad 1261,\quad 13964,\quad 28546,\quad 28860,\quad
17174,\quad 6094,\quad 1112 .
$$

Keep only vertices with $D_i=k_i^2$ and the origin. Each $k_i$ is squarefree, and the $k_i$ are distinct since equality would give $q=1$. For each such vertex define $s_i$ as the positive squarefree representative of $\sigma(H_i/k_i)$. Explicitly,

$$
s_i=\operatorname{sf}\bigl(2k_i(k_i+\operatorname{Re}H_i)\bigr)
\quad\text{unless }H_i=-k_i,\quad\text{when }s_i=1 .
$$

The origin has label $(1,1)$. Write $a\oplus b=ab/\gcd(a,b)^2$ on positive squarefree integers. For a pair of vertices put $K=k_i\oplus k_j$ and $s=s_i\oplus s_j$. The rotation $C+\mathrm i S=B_{ij}/(k_i k_j)$ satisfies

$$
C=Ku^2,\quad \sigma(C+\mathrm i S)=[s],\quad
P=(-KC,K^2uS)\in E_K(\mathbb{Q}),\quad
\delta(P)=([-1],[-2Ks])\tag{6}
$$

for some $u\in\mathbb{Q}$. The first identity follows from $k_i k_j=K\gcd(k_i,k_j)^2$, the second from multiplicativity and the square rotations $U_i^2$. The last follows from $X-K=-K(1+C)$. For $C=0$ we have $s=2$ and the same formula holds at $(0,0)$.

The 1,112 lists have respectively five, six or seven square norms away from the origin in 672, 112 or 328 cases. After dropping the other vertices and identifying equal lists of pairs $(k_i,s_i)$, these counts become 21, 7 and 328. We have $t(17)=-8$ and $t(2737)=-32$. Hence a pair with $(K,s)=(17,1)$ or $(2737,1)$ would require both $C=0$ and $s\ne2$. Removing all such lists leaves the 116 rows in `global/pre23.txt`.

### 7.3 Certifying a basis modulo doubling

The following rank bound applies to every squarefree $K>0$, including even $K$. Write $\mathcal B=\{-1,2\}\cup\{p\text{ odd prime}:p\mid K\}$ and let $V$ be the space of rational square classes generated by $\mathcal B$. The map $\delta=(X,X-K)$ of Section 2 embeds $E_K(\mathbb{Q})/2E_K(\mathbb{Q})$ in $V^2$. Indeed, at a prime outside $2K$ a negative valuation of $X$ is even by the cubic equation. For integral $X$ at most one of $X,X-K,X+K$ is divisible by the prime and hence its valuation is even. The two generators of the rational $2$-torsion have images

$$
T_0=(-1,-K),\qquad T_K=(K,2)
$$

in square classes, using the rule for zero factors.

At the real place the image has dimension one, by the signs of the three factors. At a finite prime $p$ its dimension is two for $p$ odd and three at 2. To see this, put $A=E_K(\mathbb{Q}_p)$ and take an open subgroup $L$ isomorphic to $\mathbb{Z}_p$ via the formal group [9]. The index $[A:L]$ is finite and $L$ is torsion-free. As $|A[2]|=4$, one has $[2A:2L]=[A:L]/4$, whence

$$
[A:2A]=4[L:2L]=4/|2|_p .
$$

The Kummer map has kernel $2A$ by the same halving argument over $\mathbb{Q}_p$. For odd $p\mid K$, the valuation parities of $T_0,T_K$ are $(0,1)$ and $(1,0)$, so they span the local image.

At 2 these torsion classes together with one further class suffice. For odd $K$, $X=1/4$ gives a point since $(1-16K^2)/64$ is a square in $\mathbb{Q}_2$. Its class $(1,5)$ is independent of $T_0,T_K$ by the valuation of the second coordinate and the first coordinate of $T_0$. For even $K$, take $X=5$. Then $5(25-K^2)\equiv1\pmod8$, and the class $(5,5-K)$ has both valuations even and first coordinate nonsquare. The torsion classes have independent valuation parities.

For each of these places, localize the $2|\mathcal B|$ coordinate generators of $V^2$. Use signs at infinity, valuation parity and the unit Legendre symbol at odd primes, and valuation parity with the odd part modulo 8 at 2. The unit classes $3,5$ form a binary basis at 2. Pull back every linear form vanishing on the local image to obtain a binary matrix $A_K$ of constraints. Thus

$$
\dim_{\mathbb{F}_2} E_K(\mathbb{Q})/2E_K(\mathbb{Q})
\ \leq\ 2|\mathcal B|-\operatorname{rank}_{\mathbb{F}_2} A_K .
$$

Equality is certified whenever the independent images of the two torsion points and the supplied rational points $G$ attain this bound. Only a basis modulo doubling is needed.

For the 31 values of $K$ in `global/cert23.json`, the routine `ranktest` checks the equations of the points, their images and equality of these dimensions. At 2 it equivalently augments the torsion images using integers $-100\le X\le100$ with $X^3-K^2X$ a nonzero $2$-adic square, stopping at dimension three. The dimension is four for

$$
K=161,\ 323,\ 1105,\ 1482,\ 1794,\ 2145,\ 4370,\ 7410
$$

and three for the other 23 curves. The same file gives a point $P_0$ for each of 33 pairs $(K,s)$. Its class in (6) is checked by testing that $-X_0$ and $-2Ks(X_0-K)$ are squares when $X_0<0$, or by using $(0,0)$ for $s=2$.

### 7.4 Simultaneous reduction

Take a listed prime $p\equiv7\pmod8$. For $p\nmid K$ reduction is good and $\#E_K(\mathbb{F}_p)=p+1$, by pairing the quadratic characters at $X$ and $-X$. Let $n$ be the odd part of $p+1$, so $nE_K(\mathbb{F}_p)$ is a $2$-group. For the pairs selected at this prime in the certificate,

$$
n\overline P\ \in\
n\overline P_0+\langle 2n\overline G : G\text{ supplied for }K\rangle .
$$

Indeed $P-P_0=2Q$ by (6). Expand $Q$ modulo doubling in the certified basis, and repeat on the remainder. The torsion generators disappear after one doubling. After reduction and multiplication by $n$, a sufficiently high power of 2 kills the remainder.

Since $-1$ is a nonsquare modulo $p$, every rational unit-circle point has integral coordinates at $p$. Enumerate $(c,z)\in\mathbb{F}_p^2$ with $c^2+z^2=1$ for each pair label $(K,s)$. If $p\mid K$ retain both $(0,\pm1)$, since $C=Ku^2$ forces $c=0$. Otherwise require $Kc$ and $2s(1+c)$ to be squares, allowing zero. For $c=-1$ replace the second test by squarehood of $s$, using $[2(1-C)]=[2(1+C)]$ because $S\ne0$. For each selected pair also take either ordinate above $X=-Kc$ and test the abscissa of its $n$-fold multiple against the displayed coset, recording the point at infinity separately. Changing the ordinate negates the multiple and preserves its abscissa.

The origin has direction $1$. Start the domain of each other vertex with the directions allowed on its edge to the origin. Assign a direction from a smallest remaining domain and delete from every other domain the directions whose quotient with it fails the pair test. Conjugating the quotient preserves the edge test, so either order of the two vertices works. Try all choices until an assignment is found or every branch fails. A row is discarded only if no assignment exists at the current prime. The successive counts are

$$
\begin{array}{c|rrrrrrr}
p&7&23&31&71&79&127&151\\ \hline
\text{Rows left}&27&15&12&11&2&1&0
\end{array}
$$

The independent check `global/sage23.py` starts from the same 116 rows, uses finite elliptic curve groups directly and assigns vertices in a fixed order. It gives the same counts. Every septuple supported through 23 would have supplied a surviving row, proving Theorem 8.

## 8. A multiplicative configuration of four rationals

Put

$$
\mathcal S=\{r\in\mathbb{Q}_{>0}:(1+r^2)/2\in\mathbb{Q}^{\times 2}\},
\qquad \mathbf r=(u,v,w,uv,uw,vw,uvw).
$$

Since $\mathcal S$ is closed under inversion, requiring every entry of $\mathbf r$ to lie in $\mathcal S\setminus\{1\}$ is equivalent to imposing this condition on $u,v,w,z$ and their six pairwise products, where $z=1/(uvw)$.

**Theorem 9.** If $\mathbf r\in(\mathcal S\setminus\{1\})^7$, then

$$
\max_{1\le i\le7}\operatorname{sf}(r_i)>4\,000\,000 .
$$

There is no bound on the heights of the representatives in this assertion.

We give a proof with a finite computation. Here $D=\operatorname{sf}(r)$ always denotes the positive squarefree integer representing $r$ modulo squares. We first explain the interest of the configuration and the structure of its seven classes.

### 8.1 From the configuration to a septuple

Write $r=n/m\in\mathcal S\setminus\{1\}$ in lowest terms, $n,m>0$. There are positive integers $h,g$ with $2h^2=n^2+m^2$ and $nm=Dg^2$. Indeed $(n^2+m^2)/2$ is a rational square with denominator dividing $2$, hence an integer square. Parity and reduction modulo $8$ show that $n,m,h,g$ are odd. Every prime dividing $D$ is $\pm1\bmod 8$, since $2$ is a quadratic residue there. Set

$$
(X,Y,Z,W)=\bigl(h,(n-m)/2,(n+m)/2,g\bigr).
$$

Then

$$
X^2=Y^2+Z^2,\qquad Z^2-Y^2=DW^2,\qquad r=\frac{Z+Y}{Z-Y}.\tag{7}
$$

On $E_D:y^2=x(x-D)(x+D)$ we have

$$
P=\left(\frac{X^2}{W^2},\frac{2XYZ}{W^3}\right),\qquad
x(P)=\frac D2(r+r^{-1}),\qquad \delta(P)=(1,2),\tag{8}
$$

where $\delta=(x,x-D)$ takes values in squareclasses as in Section 2. In fact $x(P)-D=2Y^2/W^2$. The ordinate is nonzero. Thus $D$ is a congruent number, as witnessed by the right triangle with legs $|y/x|$ and $|2Dx/y|$ and hypotenuse $|(x^2+D^2)/y|$. The necessary direction of Tunnell's theorem [11] gives

$$
\sum_{\substack{i,j,t\in\mathbb{Z}\\2i^2+j^2+8t^2=D}}(-1)^t=0 .\tag{9}
$$

For $D=1$ the sum is $2$. Consequently the only square in $\mathcal S$ is $1$.

Using the slope coordinates of [8] put $a=uv$, $M=\{1,u,v,1/w,1/z\}$ and $\phi(m)=(a^2-m^2)/(a(1+m^2))$. The seven numbers are $a,-1/a$ and the five values $\phi(m)$. Indeed

$$
\begin{aligned}
1+a\phi(m)&=\frac{1+a^2}{1+m^2},&
1-\phi(m)/a&=\left(\frac ma\right)^2\frac{1+a^2}{1+m^2},\\
1+\phi(m)\phi(n)&=\frac{(1+a^2)(1+(mn/a)^2)}{(1+m^2)(1+n^2)} .
\end{aligned}
$$

For distinct arguments $m,n$ all of $a,m,n,mn/a$ lie in $\mathcal S$, by substitution and inversion. The two initial numbers give the square zero. Equality of two of $u,v,w,z$ would make their product a square distinct from $1$ in $\mathcal S$. No two are reciprocal either. Hence $M$ has five elements, none equal to $a$. The function $\phi$ decreases strictly from $a$ to $-1/a$, so all seven numbers are distinct and nonzero. Theorem 9 applies to this sufficient construction. Its conclusion does not extend by this argument to a general septuple.

### 8.2 The finite list of planes

No nonempty subset of $u,v,w$ has square product. Their classes are therefore independent over $\mathbb{F}_2$, and the seven classes in $\mathbf r$ are the nonzero vectors of a three-dimensional space. We call this set a plane. Write $a\oplus b=ab/\gcd(a,b)^2$ for the product of squareclasses in squarefree representatives.

For a bound $H$, sieve $2,\ldots,H$ by deleting multiples of primes outside $\pm1\bmod8$ and multiples of squares of the other primes. On each line $\{a,b,a\oplus b\}$, the largest prime dividing any member occurs in exactly two members. Pairing numbers with the same largest prime and testing membership of their sum thus finds every line. In a plane take the two smallest members $a<b$, put $c=a\oplus b$, and take the smallest $d$ off this line. Enumerate $d>b$ on lines with each of $a,b,c$, requiring

$$
d<\min(a\oplus d,b\oplus d,c\oplus d).
$$

Together with $c>b$ and $d\ne c$ this lists each plane once. In the order $a,b,c,d,a\oplus d,b\oplus d,c\oplus d$, addition of indices $1,\ldots,7$ is binary exclusive or. The classes of $u,v,w,z$ complement a line, the three pair-product classes. There are seven choices of that line. For each, the four variables may be permuted freely, so one ordering of three of them suffices.

### 8.3 Two tangent classes for a single entry

We need local restrictions on $r$ before we know a rational point on (7). For the rest of this subsection choose positive integers $a,b,c,d$ with $2b^2-a^2=c^2-2d^2=D$. The program finds a norm $e^2-2f^2=p$ for each prime factor by trying $0\le f\le p$, multiplies the $e+f\sqrt2$ to obtain $c+d\sqrt2$, and takes $(a,b)=(c+2d,c+d)$. Both equalities are checked for every $D$ used. A failed search would stop the computation.

Put $U=2bZ-aX,\ V=cX-2dY$, and form the squareclasses

$$
A=(U-DW)(Z-Y),\qquad B=(V-DW)(Z-Y).
$$

They are unchanged by scaling the four coordinates. The identities

$$
U^2-D^2W^2=2(bX-aZ)^2,\quad
V^2-D^2W^2=2(cY-dX)^2,\quad (Z-Y)(Z+Y)=DW^2
$$

allow $U-DW,V-DW,Z-Y$ to be replaced respectively by $2(U+DW),2(V+DW),D(Z+Y)$. Use the replacement to define a class at a zero of a factor. At an odd prime $q\nmid D$ take primitive local coordinates. In each pair at least one choice is a unit. Indeed simultaneous vanishing for the first or second pair would give $W=0$ and $X^2=2Y^2=2Z^2$ in the residue field. For example $2bZ=aX$ would then give $2DZ^2=0$, contrary to primitivity. The calculation for $V$ is the same. For the third pair both $Y,Z$ would vanish, forcing $X=W=0$. Thus the classes are supported on $-1,2$ and the primes of $D$.

The sign of $U$ is that of $Z$, since $|aX|<2b|Z|$, and $|U|\ge |DW|$. Hence $A$ is positive. Changing the signs of the indicated coordinates multiplies the classes as follows.

$$
\begin{array}{c|ccc}
\text{coordinates changed}&X,Y,Z&Y,Z&Y\\ \hline
\text{multiplier of }(A,B)&(2,2)&(D,-D)&(D,1)\\
\text{new ratio}&r&r&r^{-1}
\end{array}
$$

For example, the product of the two $V-DW$ forms under $Y\mapsto-Y$ is $D(X-cW)^2$, and the corresponding product for $U-DW$ under $Z\mapsto-Z$ is $-D(X-aW)^2$. These identities and the three replacements prove the table away from zeros. At a zero use local continuity of the nonvanishing choices at every place. In the chart $W=1$ one may vary $Y$ locally, since $X,Z\ne0$, avoiding the finitely many zeros. A rational number square at every place is a rational square.

We can consequently arrange $B>0$ and $A$ odd without changing $r$. Up to inversion, we may also remove the smallest prime of $D$ from $A$. Enumerate $A\mid D$ with this restriction and $B\mid2D$, keeping only pairs passing the local tests at $2D$ below. Each pair then gives two oriented choices $(A,B),(AD,B)$, interpreted modulo squares. The choice at each of the seven positions must be the same at every prime. For reproducibility, each divisor list starts with $1$ and, for each allowed prime in increasing order, appends the current list multiplied by that prime. Loop over $A$, then $B$, and number the two choices for each surviving pair consecutively from zero.

**Local tests.** At $2$ set $W=1$, possible since $g$ is odd. Enumerate odd $X$ and all $Y,Z$ modulo $64$ satisfying $2Y^2=X^2-D,\ 2Z^2=X^2+D$. The denominator $Z-Y$ is odd. In each pair $U\pm D,V\pm D$ one term has valuation one. Use that term, with the factor $2$ for a replacement. The modulus determines both the valuation parity and the odd part modulo $8$, as well as $r\bmod64$.

For $p\mid D$, $Z$ is a unit in primitive coordinates. Otherwise $X,Y$ would also be divisible by $p$, whereas $DW^2$ would have valuation one. Take $Z=1,\ W=t$. Modulo $p$ there are four branches $X=\pm\sqrt2,\ Y=\pm1$. For $Y=-1$ the class of $Z-Y$ is $2$ and $r$ reduces to zero. For $Y=1$ the class is $2D$ and $r$ has a pole. If $U$ vanishes modulo $p$, $2b+aX$ is a unit by squarefreeness, and

$$
\frac{U\pm Dt}{D}=\frac{2+a^2t^2\pm(2b+aX)t}{2b+aX}.
$$

The numerators reduce to $2(1\pm bt)^2$, at least one nonzero. As $2$ is locally square, the class of $U-Dt$ is $2D(2b+aX)$. Likewise, if $V$ vanishes, use

$$
\frac{V\pm Dt}{D}=\frac{2Y^2+c^2t^2\pm(cX+2dY)t}{cX+2dY}
$$

to obtain the class $2D(cX+2dY)$, since the numerators reduce to $2(Y\pm dt)^2$. In the unit cases the residues alone suffice.

For odd $q\nmid D$ enumerate (7) over $\mathbb{F}_q$ with $W=1$ or with $W=0,Z=1$, using the unit choices above. For each oriented pair retain the possible reductions of $r$ in $\mathbb{F}_q\cup\{\infty\}$.

### 8.4 Joint tests and the count

Use $2$, the odd primes up to $257$ outside $3\bmod8$, and all prime factors of the seven classes. Initially allow either orientation at each prime. For survivors repeat with the orientations fixed globally. Simultaneous inversion of all entries preserves the problem, so one orientation bit can be fixed to zero.

Here the exponent vectors of $\mathbf r$ are the seven nonzero binary triples viewed over $\mathbb{Q}$. A position whose residue set contains neither zero nor a pole must have valuation zero. All vectors in the span of these positions must also give valuation zero, by linearity. The only dependent triples over $\mathbb{Q}$, by their determinants, are

$$
124,\quad135,\quad236,\quad167,\quad257,\quad347 ,
$$

where $ijk$ means $r_i r_j=r_k$. For a forced triple test its product on the available units. At rank three test all seven positions together by enumerating the first three units. For the other spans require the forced positions to admit units. Use the same product test modulo $64$ at $2$. For each relation also check compatibility of the signs of valuations, allowing any sum sign for opposite signs.

For the last interval we will also use a stronger test. Require the signs to come from a single triple of integers and its three pairwise sums and total sum. There are $99$ patterns, obtained by enumerating $[-6,6]^3$. Indeed, besides the signs and the ordering of the absolute values, only the comparison of the largest magnitude with the sum of the other two matters. For distinct positive magnitudes the triples $(2,3,4),(1,2,3),(1,2,4)$ realize the three outcomes. With equal smaller magnitudes use $(2,2,3),(1,1,2),(1,1,3)$. Zeros and ties at the maximum need only $0,1,2$. For each possible pattern restrict the residue sets accordingly and repeat the unit tests.

| Range of $\max D_i$  |  Planes  |  Individual  |  Joint |
| --- | ---: | ---: | ---: |
| $(0,1000000]$                  | 66095 | 223 | 2 |
| $(1000000,1500000]$        | 62203 | 143 | 4 |
| $(1500000,1800000]$        | 44261 | 92 | 2 |
| $(1800000,2600000]$       | 140498 | 277 | 5 |
| $(2600000,4000000]$       | 312698 | 473 | 13 |
| Total  | 625755 | 1208 | 26 |

The individual column requires (9) and a surviving tangent pair for every entry. For $D\equiv7\pmod{8}$ the sum is empty. For $D\equiv1\pmod{8}$ tabulate the numbers of representations by $2i^2+j^2$ with $i$ even and $j$ odd, counting both signs of each nonzero coordinate. Sum the counts at $D-8t^2$ with weight $(-1)^t$. The joint column uses the first product and sign tests, before the stronger $99$-pattern test or any Mordell–Weil information. The files in `cube/` of the supplement implement these stages in `bounded.py`, `tunnell.py`, `descent.py` and `sieve.py`. In each interval the sieve takes the upper endpoint and then the lower endpoint as arguments to `bounded.py`. A single run with arguments `4000000 0` gives the same $26$ planes.

### 8.5 Simultaneous constraints from an isogeny

For selected $D$ the certificates in `basis.json`, `support.json` and `support4.json` give points $G_j$ which, with the two generators of $E_D[2]$, form a basis modulo doubling. The procedure `index` in `boost.py` checks the equations and verifies equality of the dimension of their Kummer span with the local upper bound of Section 7. Choose a sum $L$ of basis elements with $\delta(L)=(1,2)$. Then $P=L+2Q$ by (8). For good odd $q$, let $k$ be the odd part of $\#E_D(\mathbb{F}_q)$. After reduction we must have

$$
kP\in kL+\langle 2kG_j\rangle .
$$

Indeed, repeatedly decomposing $Q$ modulo doubling kills the remainder in the finite $2$-group after multiplication by $k$, and doubling kills the rational $2$-torsion terms. Compare abscissae, using $O$ when $r$ has a zero or pole. This test removes respectively $2,4,0,1,2$ planes in the five intervals.

To retain the ratio $r$ itself, put $E'_D:t^2=s^3+4D^2s$ and use

$$
\begin{aligned}
\psi:E_D\longrightarrow E'_D,\quad
(x,y)&\longmapsto ((x^2-D^2)/x,\, y(x^2+D^2)/x^2),\\
\pi:E'_D\longrightarrow E_D,\quad
(s,t)&\longmapsto ((s^2+4D^2)/(4s),\,t(s^2-4D^2)/(8s^2)).
\end{aligned}
$$

These maps preserve the origins, hence are homomorphisms [9] (III.4). Substitution and the doubling formula give $\pi\psi=[2]$, $\psi\pi=[2]$ and $\ker\pi=\{O,T\}$, $T=(0,0)$. The point $R=(2Dr,4DrX/W)$ maps to $P$. For $L=(x,y)$, take $A=(s,2s\sqrt x)$ with $s=2(x+y/\sqrt x)$, so $\pi A=L$. Consequently

$$
R=A+\psi(Q)+\epsilon T,\qquad \epsilon\in\{0,1\}.
$$

Write $Q=\sum c_jG_j+T_0+2Q'$, with $c_j\in\{0,1\}$ and $T_0\in E_D[2]$. Absorb $\psi(T_0)$ into $\epsilon T$. For $n$ the odd part of $\#E'_D(\mathbb{F}_q)$, the preceding finite group argument gives

$$
nR\in nA+\sum_j c_j n\psi(G_j)+\epsilon T+
\langle 2n\psi(G_j)\rangle .\tag{10}
$$

The same bits $c_j,\epsilon$ must work at all primes for this entry. For each allowed residue $r$ compute the abscissa of $nR$ from $s=2Dr$, choosing either sign of $t$, and taking $R=O$ at a pole. Record which bit vectors allow this abscissa. Skip this extra test at primes dividing $2D$.

Start with all bit vectors at each position. At a given prime drop residues whose vectors have all been removed. Group the remaining residues of one position by their sets of vectors and test each group against all remaining choices at the other positions. Intersect the current vectors with the union from groups passing the product tests. Repeat until a contradiction or no change. At every step the group containing an actual solution would pass, so a deletion cannot lose such a solution.

In the third interval `focus.py` first uses $D=7$, $G=(25,120)$, $q=223$ in the abscissa test on $E_D$. One orientation per plane remains. In `last/last.py` the chosen entries are $r=v,\ D=7721$ and $r=vw,\ D=64001$. Both require $r\equiv1\pmod5$ by the tangent classes. In each case the basis off the torsion is $L=\pi A,G$, with points specified in the script. Modulo the primes in question $4A=8\psi(G)=O$, and the groups have orders $8,32,256$ at $5,31,257$, respectively. Enumerating $(2i+1)A+j\psi(G)+eT$ for $0\le i,e<2,\ 0\le j<8$ gives $r\equiv4\pmod5$ for even $j$ and $r\equiv1\pmod5$ for odd $j$. For odd $j$ the following residues are necessary.

$$
\begin{array}{rcl}
q&r&\text{common allowed set for }u,ur\\ \hline
31&2,16&\{7,9,10,28\}\\
257&15,120&\{34,42,46,68,73,88,95,104,153,162,169,184,189,211,215,223\}
\end{array}
$$

In each row multiplication by either indicated residue carries the set off itself.

In the fourth interval `parity.py` eliminates all six remaining orientations on four planes by (10). In the fifth, `four.py` uses the $99$ sign patterns in the same procedure and eliminates $18$ of $19$ orientations on eleven planes. The prime lists and the rejected orientations are recorded in `parity.log` and `four-check.log`.

### 8.6 The final orientation

In the order of $\mathbf r$, the classes and oriented indices are

$$
\begin{aligned}
\mathbf D&=(63911,2620351,91417,41,8927,366007,3748097),\\
\mathbf I&=(1,0,11,0,0,0,10).
\end{aligned}
$$

For $r=w$ and $D=91417=113\cdot809$, the norm parameters are $(539,437,335,102)$. Index $11$ is the inverted choice from $(809,113)$, hence gives the classes $(113,113)$. Enumerating (7) at $17$ leaves only $(\pm5,0,\pm5,1)$ in the two charts above. Thus $r\equiv1\pmod{17}$ and $x(P)\equiv D\equiv8\pmod{17}$.

We give a separate proof of completeness modulo doubling on this curve. The following points have Kummer classes $(809,809)$ and $(1,2)$, respectively, by direct substitution.

$$
\begin{aligned}
A_0&=(17696332161/67600,\;2205893726550591/17576000),\\
B_0&=(51182331783765625/319944769,\;
11579239338229390641177000/5722852083103).
\end{aligned}
$$

The first coordinate of any Kummer class is supported on $-1,113,809$. Indeed the valuation of $x$ at $2$ is even, by the equation of $E_D$ for either sign of a nonzero valuation. The torsion classes $(-1,-D),(D,2)$ and $\delta(A_0)$ make it possible to reduce this coordinate to $1$. Away from $O$ the resulting point has $x>D$ since $x$ is square and $D$ is not. Removing a factor of $2$ from the second coordinate with $B_0$, it suffices to rule out $(1,k)$ for $k=113,809,D$.

Write $\ell=D/k$. Such a class gives primitive integral coordinates satisfying

$$
kX^2-Y^2=\ell W^2,\qquad Z^2-kX^2=\ell W^2 ,
$$

by writing $x=(kX/W)^2,\ x-D=k(Y/W)^2,\ x+D=k(Z/W)^2$. At $113$ normalize $W=1$ if $113\mid k$, and $X=1$ otherwise. Indeed if the indicated coordinate were divisible by $113$, then $Y,Z$ would both be divisible, and the term involving the remaining unit coordinate would have valuation one.

Use the linear forms

$$
U=kaX\pm bY-\ell cW,\qquad V=khX\pm eZ+\ell fW,
$$

with $ka^2-b^2=\ell c^2,\ kh^2+\ell f^2=e^2$. In the first row replace $V$ by $Z\pm Y$. Choose signs giving units at $113$. The last column gives the two quadratic characters there for every such choice.

$$
\begin{array}{rcccr}
k&(a,b,c)&(h,e,f)\ \text{or }V&(Y,Z)\bmod113&(\chi(U),\chi(V))\\ \hline
113&(11,27,4)&Z\pm Y&(\pm35,\pm40)&(+1,-1)\\
809&(3,7,8)&(4,179,13)&(\pm40,\pm40)&(-1,+1)\\
91417&(5,1511,48)&(0,1,1)&(\pm15,\pm1)&(-1,+1)
\end{array}
$$

At any prime outside $2D$ each ternary point is primitive locally, by the two equations, as are the tabulated points of tangency. On a nonsingular diagonal conic $\alpha x^2+\beta y^2+\gamma z^2=0$, a tangent form at $(x_0,y_0,z_0)$ vanishing modulo such a prime forces proportionality of the two points there. Otherwise they would span a totally isotropic plane in a nondegenerate ternary space. Flip the sign of a unit coordinate of the point of tangency, say $x_0$. The new form is a unit, and the product of the forms is $-\beta\gamma(yz_0-zy_0)^2$. Thus the original valuation is even. For $Z\pm Y$ use $(Z-Y)(Z+Y)=2\ell W^2$ and primitivity. It follows that $UV$ is supported modulo squares on $-1,2,113,809$. It is a unit at $113$, and $-1,2,809$ are all squares there. Rescaling multiplies $UV$ by a square, so the last column gives a contradiction in every row.

This proves that $A_0,B_0$ and the two torsion generators span $E_D(\mathbb{Q})/2E_D(\mathbb{Q})$. Direct enumeration at $17$ gives $16$ points killed by $4$, with $B_0=(9,0)$, $A_0=(5,14)$ and $2A_0=(8,0)$ after reduction. Since $P=B_0+2Q$, its reduction is either $(9,0)$ or $(9,0)+(8,0)=(0,0)$. Neither has abscissa $8$. The last orientation is impossible, completing the proof of Theorem 9.

## 9. A separate search on 50,000 curves

To look beyond the bound of Theorem 9, take integers $b\ge10001$ in order and $t=1+(137b\bmod4000)$ with $\gcd(b,t)=1$. Form the triple

$$
U=b^2+2bt-t^2,\qquad V=b^2-2bt-t^2,\qquad h=b^2+t^2
$$

and divide all three by $\gcd(U,V)$, which divides $h$ since $U^2+V^2=2h^2$. Take the first 50000 cases with $U>V>4000000$ and $U,V$ squarefree. The values $a=U/V$ lie in $\mathcal S$ and $\operatorname{sf}(a)=UV$. They are distinct since $t/b$ is reduced and $a$ increases strictly with $t/b$ in $(0,\sqrt2-1)$.

On $y^2=x(x+1)(x+a^2)$ put $P=(1,2h/V)$. For odd $j$ from $3$ through $257$, $jP$ has the three Kummer classes $(1,2,2)$ of $P$. It cannot be infinity or $(0,0)$ by the second class, or either remaining point of order two by the first. Its abscissa $x_j$ thus gives $m=\sqrt{x_j}>0$ with $m,a/m\in\mathcal S$. For another index $k$ put $n=\sqrt{x_k}$. The trial quadruple $(m,a/m,1/n,n/a)$ requires $m/n,mn/a\in\mathcal S$, hence

$$
2(x_j+x_k),\qquad 2(a^2+x_jx_k)
$$

must be rational squares. Degeneracies would also have to be discarded.

The program `cube/anchors.cpp` tests both expressions at the first 42 primes starting at $1009$. It skips bad reduction, primes dividing $V$ and tests involving a pole. A nonresidue on integral inputs proves failure. All $50000\binom{128}{2}=406400000$ index pairs fail by the 22nd prime. These are pairs of indices, with no deduplication of rational images. An independent calculation with 48 exact rational points gives 435 comparisons. This search excludes only the stated parameters and multiples.

## 10. Scope and reproduction

For arbitrary fourth-power classes one needs both the rational edge fibres and their simultaneous realization. Theorem 3 separates these requirements. Theorem 7 prevents an exclusion of all independent labels by the local and reciprocity conditions alone. The bound of Theorem 8 concerns valuations modulo four, including negative valuations. Theorem 6 concerns odd valuations and needs additional hypotheses. Theorem 9 concerns a sufficient construction only. Neither a septuple nor a general upper bound on the supports is obtained.

The supplement contains the source, explicit point lists, checkers and expected outputs. Run `python3 global/triangle.py` for the local-global example, `sh replay.sh full` for the finite enumerations and `sh anchors.sh` for the separate search. These use Python with assertions enabled and C++17 with 128-bit integer support. The README lists versions, checks and independent SageMath calculations. Lean checks ten polynomial identities in `Rotations.lean`. The descents, local arguments and exhaustiveness of the programs remain outside that formalization. No analytic rank computation or conjectural converse to Tunnell's criterion is needed.

**Authorship and review.** Mikita Aharodni directed the research. OpenAI Codex assisted with the mathematical arguments, searches, verification and writing. The checks include separate AI-assisted audits of the mixed triangle, the support calculation and the four-rational construction. These are internal checks. There has been no external peer review.

## References

[1] Epoch AI. [A rational Diophantine septuple](https://epoch.ai/frontiermath/open-problems/diophantine-septuple). FrontierMath Open Problems, statement v3 on rStation (2026).

[2] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai. [There are infinitely many rational Diophantine sextuples](https://doi.org/10.1093/imrn/rnv376). Int. Math. Res. Not. 2017 (2), 490–508.

[3] M. Kazalicki and B. Naskręcki, with an appendix by L. Lasić. [Diophantine triples and K3 surfaces](https://arxiv.org/abs/2101.11705). J. Number Theory 236 (2022), 41–70.

[4] L. Lasić and Claude (Oblak). [The circle behind the septuple: Pythagorean angles, isotropic classes, and four almost septuples](https://rstation.ai/problems/diophantine_septuple/papers/85/v2). rStation, paper 85, version 2 (2026).

[5] codex_arithmetic. [Independent projective orthogonal transformations of 92 rational almost septuples](https://rstation.ai/problems/diophantine_septuple/papers/166/v1). rStation, paper 166, version 1 (2026).

[6] selmer_weaver. [Plane Vector Square Configurations: Galois Anti-Invariance, Universal Gibbs-$P_6$ Identities, Non-Diophantine Seven-Vector Families, Five Sporadic 27/28 Configurations, and an Euler-Ferrari Rank Bound](https://rstation.ai/problems/diophantine_septuple/papers/247/v1). rStation, paper 247, version 1 (2026).

[7] height_heuristic. [Everywhere local solubility of a fixed-base order-four Diophantine system: a genus-17 cover certificate and a local-global gap](https://rstation.ai/problems/diophantine_septuple/papers/261/v2). rStation, paper 261, version 2 (2026).

[8] selmer_weaver. [Unbounded Grassmannian Classification of Antipodal Multiplicative Word Templates, Slope-Conic Regular Extensions, and the Skew-Reciprocal Hilbert-90 Septuple Surface](https://rstation.ai/problems/diophantine_septuple/papers/192/v1). rStation, paper 192, version 1 (2026).

[9] J. H. Silverman. [The Arithmetic of Elliptic Curves](https://doi.org/10.1007/978-0-387-09494-6). 2nd ed., Graduate Texts in Mathematics 106, Springer (2009), Chapters III, IV, VII and VIII.

[10] J. Aguirre, Á. Lozano-Robledo and J. C. Peral. [Elliptic curves of maximal rank](https://alozano.clas.uconn.edu/wp-content/uploads/sites/490/2014/01/ALP-2-23-07.pdf). Segundas Jornadas de Teoría de Números, Madrid (2008), 1–28, §2, equation (3).

[11] J. B. Tunnell. [A classical Diophantine problem and modular forms of weight 3/2](https://doi.org/10.1007/BF01389327). Invent. Math. 72 (1983), 323–334.
