**Mikita Aharodni** · 29 December 2026

## 1. The question and the results

A rational Diophantine tuple consists of distinct nonzero rationals such that $1+xy$ is a rational square for every pair of different entries. The square zero is allowed. The question is whether seven entries are possible [1]. Infinitely many sextuples are known [2]. The difficulty in adding a seventh entry is that all the square conditions must hold at the same time. This paper studies that compatibility in three settings.

**A sufficient construction.** Call four positive rationals $u,v,w,z$ a cube if their product is one and for every singleton or pair product $r$ one has $r\ne1$ and $(1+r^2)/2$ a rational square. Equivalently the seven nonempty subset products of $u,v,w$ satisfy this test, by inversion. In the slope coordinates of [3], as used in [4] (Section 8), put $a=uv$ and

$$
\phi(m)=\frac{a^2-m^2}{a(1+m^2)},\qquad
m\in\{1,u,v,1/w,1/z\}.
$$

Adjoin $a,-1/a$ to these five values. The cross-products work since

$$
\begin{aligned}
1+a\phi(m)&=\frac{1+a^2}{1+m^2},&
1-\phi(m)/a&=\left(\frac ma\right)^2\frac{1+a^2}{1+m^2},\\
1+\phi(m)\phi(n)&=\frac{(1+a^2)(1+(mn/a)^2)}
{(1+m^2)(1+n^2)} .
\end{aligned}
$$

For distinct arguments $m,n$ the value $mn/a$ also passes the square test. The only positive square passing it is 1, as recalled in Section 2. Thus no two singleton values coincide, and none are reciprocal. All five arguments are distinct and avoid $a$, and $\phi$ decreases strictly between $a$ and $-1/a$. This would give a septuple, including one zero edge. We do not assume that every septuple comes from a cube.

For each of the six pairs of singleton positions one obtains a genus-17 curve. Appendix C4 of [5] gives a lower bound of 154 for the sum of the six Jacobian ranks. Theorem 2.1 raises this to 192. The key is to compare halves on two different cubics through inversion of their scales. The resulting characters are simultaneous constraints on the same six cancellation classes. They admit an exhaustive calculation over small binary vector spaces with no height cutoff. Section 3 separately excludes the face $1081/119,289/23$ by a common height calculation.

**Conditions on unrestricted tuples.** Theorem 4.1 attaches a positive squareclass to each edge of a tuple with prescribed values of $1+x_i^2$ modulo fourth powers. It extends the use of rotations in [4] and the simultaneous descent on square products of norms in [6]. The real choice of half-angles ties together all incident edges. With a support condition at 7, four vertices always suffice to witness a sign inconsistency. Sections 4 and 5 give explicit failures of rational compatibility, including a family for which the second norm has unbounded prime support. Independently of these classes, Section 6 gives determinant and size inequalities. For example, for $0<x_1<\cdots<x_7$ and $B$ the product of the reduced denominators, $B x_7>168000000000\,x_1^{15}$.

**A family of six entries.** A triangle of regular quadruples leads to an elliptic fibration in [7] (Section 6). The calculation there concerns individual fibres. In Section 7 we determine the generic Mordell–Weil rank by proving matching lower and upper bounds, and describe which sextuples the parametrization covers. This provides a supply of exact test cases. The extension searches in Section 7.7 concern finite subsets.

Notation is local to each section. All ranks are over $\mathbb{Q}$ unless a function field is specified. We use the usual elliptic curve group law, reduction, formal group and descent facts [8].

## 2. Joint rank bounds for six Jacobians

Put $\mathcal S=\{x\in\mathbb{Q}_{>0}:(1+x^2)/2\in\mathbb{Q}^{\times 2}\}$. A cube in this section consists of four positive rationals of product one such that every singleton and every product of two distinct positions belongs to $\mathcal S\setminus\{1\}$. A face is an unordered pair of positions. On a given face denote the two singletons by $a,b$, the other two by $c,d$, and put $p=ab$. Write $J_{ab}$ for the Jacobian of the smooth projective model of

$$
2y_s^2=1+s^2t^2,\qquad s\in F=\{1,a,b,p\}.
$$

There are six positions $ab$ for these Jacobians. We count their Mordell–Weil ranks over $\mathbb{Q}$ with multiplicities, even when factors from different positions are isogenous.

We use additive notation in the $\mathbb{F}_2$-space $W$ of prime parities at the odd primes. For $r\in\mathbb{Q}^\times$ let $D(r)$ denote its image in $W$. For $r,s\in\mathbb{Q}^\times$ define $G(r,s)$ by the parities of

$$
C(i,j)=\frac{|i|+|j|-|i+j|}{2},
\qquad i=v_q(r),\quad j=v_q(s)
$$

at odd primes $q$. Equivalently, writing $|r|=A/B$, $|s|=M/N$ in lowest terms, $G(r,s)=D(\gcd(A,N)\gcd(B,M))$. Put

$$
\Delta=D(a)+G(a,b)+G(a,c)+G(a,d).\tag{1}
$$

This class is independent of the chosen singleton $a$. Indeed at a prime with orders $i,j,k,l$ of sum zero the right hand side is the parity of

$$
\frac{|i|+|j|+|k|+|l|-|i+j|-|i+k|-|i+l|}{2}.
$$

The three absolute pair sums are unchanged as a multiset when the base position is changed. The displayed integer is zero unless two orders are strictly positive and two strictly negative. In that case it is the smallest of the four absolute orders. To see this, up to permutation and negation the orders have one of the forms $(x,y,z,-x-y-z)$ or $(x+y+z,x,-x-y,-x-z)$ with $x,y,z\ge0$.

**Theorem 2.1.** For every cube,

$$
\sum_{\text{six faces }ab}\operatorname{rk} J_{ab}\ \ge\ 192.
$$

Every summand is at least $28$ and some summand is at least $35$. The sum is at least $224$ if $\Delta\ne0$, and at least $240$ if $\Delta$ lies outside the span of the singleton classes.

The earlier sum bound in [5] (Appendix C4) is $154$. We use the same decomposition and compare the Kummer characters of rational halves on two different elliptic factors at a time. The resulting binary matrices depend only on $D$ and $G$. No restriction on heights, prime support or exponents enters the comparison.

### 2.1 The factors and their natural points

If $x=A/B\in\mathcal S$ in lowest terms, then $A^2+B^2=2H^2$ for an integer $H$. Reduction modulo $4$ and $8$ shows that $A,B,H$ are odd. Thus $x^2\equiv1\pmod{16}$ and $x\equiv\pm1 \pmod8$. Also, $\mathcal S$ has no square other than $1$, by the rank-zero congruent-number curve for $1$ as in [5] (Appendix Z1, §4). Consequently the classes of any three singletons are independent. Their seven nonempty subset products are the seven labels up to inversion, so none of their classes vanishes. In particular all absolute scales on a face are distinct. In computations we may sign $a,b,c,d$ independently to make them $1$ modulo $8$. The product remains one since it is $\pm1$ and congruent to $1$ modulo $8$. Signs do not change $D$, $G$ or the equations with squared scales.

For $r\ne0,\pm1$ let $C_r$ denote the smooth quartic with affine equation $y^2=(1+x^2)(1+r^2x^2)$ and origin $(0,1)$, and put $R(r)=\operatorname{rk} C_r$. For a triple $T\subset F$ put

$$
E_T:\quad Y^2=\prod_{s\in T}(X+2s^2).
$$

The remaining three factors will be denoted by

$$
\begin{aligned}
B_{ab}&:\quad y^2=\prod_{s\in F}(x+s^2),\\
E_\epsilon&:\quad y^2=x\bigl(x+(1-\epsilon p)^2\bigr)
\bigl(x+(a-\epsilon b)^2\bigr),
\qquad \epsilon=\pm1 .
\end{aligned}
$$

For a quartic we always mean the rank of its Jacobian. By the decomposition in [5] (Appendix C4, §2),

$$
\begin{aligned}
\operatorname{rk}J_{ab}
={}&2R(a)+2R(b)+R(p)+R(a/b)\\
&+2\sum_{\substack{T\subset F\\ |T|=3}}\operatorname{rk} E_T
+\operatorname{rk} B_{ab}
+\operatorname{rk} E_++\operatorname{rk} E_- .
\end{aligned}\tag{2}
$$

Here $E_+$ and $E_-$ refer to the chosen signed $a,b$. Switching a sign can interchange them. For clarity, the four independent sign changes of the $y_s$ split the differentials by subsets of $F$. The six pairs yield the first line of (2). Each triple gives a genus-two quotient $y^2=2\prod_{s\in T}(1+s^2t^2)$ with elliptic abscissae $2/t^2$ and $2t^2$. The second triple of scales becomes $p/T=\{p/s:s\in T\}$ after rescaling. The full subset gives a genus-three quotient $y^2=\prod_{s\in F}(1+s^2t^2)$ with abscissae $t^{-2}$ and $(t^{-1}\pm pt)^2$ for the last three factors. Their pulled-back differentials are proportional to $t\,dt/y$ and $(-1\pm pt^2)\,dt/y$. These contributions have total dimension $6+8+3=17$.

For each triple the rows

$$
z\in\{1,p,1/c,1/d\}
$$

give points over $X=2z^2$ since $2(z^2+s^2)$ is a square for all $s\in F$. For $T=\{1,a,p\}$ one may also take $z=a$, and for $T=\{1,b,p\}$ one may take $z=b$. These are the two self-cubics of [5] (Appendix C4, §1).

We recall two elementary facts used below. On a split cubic $y^2=\prod_i(x-e_i)$ each class $[x-e_i]$ is a homomorphism to $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ with value $1$ at infinity and $\prod_{j\ne i}(e_i-e_j)$ modulo squares at $(e_i,0)$. This follows by intersecting with a line and evaluating the resulting cubic at $e_i$. We sometimes project these characters to $W$. On an integral model $y^2=x^3+Ax^2+Bx+C$ at $2$, the kernel of reduction to infinity has formal parameter $u=-x/y$. Inversion sends $u$ to $-u$, so the doubling series is $2u+O(u^3)$ with integral coefficients. The depth $v_2(u)=-v_2(x)/2>0$ increases by $v_2(m)$ under multiplication by a nonzero integer $m$. In particular this kernel is torsion-free, and the quotient of successive positive depths has order two. We use the usual subgroup of points of nonsingular reduction, including infinity.

### 2.2 A comparison of rational halves

Choose

$$
R_z(s)^2=2(z^2+s^2),\qquad R_z(s)\equiv2\pmod8,\qquad
L_z(s,t)=R_z(s)+R_z(t).
$$

The congruence fixes the sign. For $T=\{s,t,r\}$ the three equations obtained by permuting the entries of

$$
X(H_T(z))+2s^2=L_z(s,t)L_z(s,r)\tag{3}
$$

are consistent by subtraction. They give a point $H_T(z)$ with ordinate the product of the three pairwise sums. Its double has abscissa $2z^2$. Indeed, if the three $R_z$ values are $u,v,w$, the tangent slope is $u+v+w$ and $X(H_T(z))=2z^2+uv+uw+vw$.

Translate and scale at $2$ by $X'=(X+2s^2)/16$, $Y'=Y/64$. The new roots are integral and even. Every half in (3) has odd $X'$ and reduces to the unique finite smooth point of $Y'^2=X'^3$ over $\mathbb{F}_2$. Thus reduction gives one nonzero binary character on the subgroup generated by the halves. This subgroup is torsion-free. Any torsion would be killed by two since the formal kernel is torsion-free, whereas all three finite points of order two reduce to the singular point.

**Lemma 2.2.** Let $T=\{s,t,r\}$ and $T^*=p/T$. Use any of the rows above for $T$, including $1$, and the corresponding rows $p/z$ for $T^*$. Put

$$
M_z=\bigl(G(s,1/z)+G(r,1/z),\ G(t,1/z)+G(r,1/z)\bigr)\in W^2 .
$$

Then

$$
\operatorname{rk} E_T+\operatorname{rk} E_{T^*}
\ \ge\ 2+\dim_{\mathbb{F}_2}\langle M_z:z\ne1\rangle .
$$

**Proof.** All scales and rows are signed to be $1$ modulo $8$. Hence $R_{p/z}(p/s)=pR_z(s)/(zs)$ with the indicated sign. Multiplying the sums gives

$$
\begin{aligned}
L_z(s,t)L_{p/z}(p/s,p/t)&=\frac{2p(s+t)}{st} V_z(s,t),\\
V_z(s,t)&=z+\frac{st}{z}+\frac{R_z(s)R_z(t)}{2z}.
\end{aligned}\tag{4}
$$

For an odd prime $q$ write $i=v_q(s),j=v_q(t),h=v_q(z)$. We claim

$$
v_q(V_z(s,t))\equiv \min(h,i+j-h,i,j)\pmod2 .\tag{5}
$$

Set $X=z+st/z$, $Y=R_z(s)R_z(t)/(2z)$. Then $Y^2=X^2+(s-t)^2$. The two orders of $X\pm Y$ have equal parity, that of their minimum $\min(v_q(X),v_q(s-t))$. This minimum agrees with the right side of (5) unless $i=j=h$ and both $X$ and $s-t$ have higher order. Indeed cancellation in $X$ requires $2h=i+j$, and if $i\ne j$ then $\min(i,j)<h$ in that case.

In the exceptional case divide $s,t,z$ by $q^h$ and the two $R_z$ values by the same factor. For the resulting units $s,t,z$ we have $s\equiv t$ and $z^2\equiv-st\pmod q$. Both new square roots have positive order. Their sum and difference have product $2(s^2-t^2)$ of order $v_q(s-t)$, so the sum has strictly smaller order than $s-t$. Thus

$$
4zV_z(s,t)=L_z(s,t)^2-2(s-t)^2
$$

has even order in the scaled variables. Restoring the common factor proves (5).

The minimum in (5) is $\min(h,i)+\min(j-h,0)$. Subtracting its value at $h=0$ gives parity $h+C(i,-h)+C(j,-h)$. Therefore the product on the left of (4), divided by its value at $z=1$, has odd-prime class

$$
D(z)+G(s,1/z)+G(t,1/z).
$$

Apply this to both factors of (3). The terms $D(z)$ and $G(s,1/z)$ each occur twice. The sum of the two Kummer characters at the corresponding roots, on the difference of the paired row $(H_T(z),H_{T^*}(p/z))$ and the paired base row, is therefore $G(t,1/z)+G(r,1/z)$. Taking two roots gives $M_z$.

Work in the product of the two individual subgroups generated by the halves. The row differences have zero reduction character in each factor. The elements $(H_T(1),0)$ and $(0,H_{T^*}(p))$ give two independent reduction bits. Consequently the combined binary image has dimension at least $2+\dim\langle M_z:z\ne1\rangle$. Both subgroups are torsion-free, proving the bound.

For the face $ab$ abbreviate

$$
\begin{aligned}
U&=D(a)+G(a,b),& V&=D(b)+G(a,b),\\
U'&=D(c)+G(c,d),& V'&=D(d)+G(c,d).
\end{aligned}
$$

Use $\dim\langle\cdot\rangle$ for binary dimension, including for vectors in $W^2$. Define

$$
\begin{aligned}
A_{ab}&=\dim\langle (U,V), (G(a,c),G(b,c)),(G(a,d),G(b,d))\rangle,\\
B'_{ab}&=\dim\langle (U,D(p)), (G(a,c),U'),(G(a,d),V'),(D(a),U)\rangle .
\end{aligned}\tag{6}
$$

In Lemma 2.2 take $r=1$, first with $(s,t)=(a,b)$ and then with $(s,t)=(a,p)$. The nonbase rows are $p,1/c,1/d$ and in the second case also $a$. The identity $C(i,-i-j)=|i|-C(i,j)$ gives exactly (6). Hence

$$
\sum_{\substack{T\subset F\\ |T|=3}}\operatorname{rk} E_T
\ \ge\ 4+A_{ab}+B'_{ab}.\tag{7}
$$

Here $A_{ab}\ge1$ since $U+V=D(p)\ne0$. Its three rows sum to $(\Delta,\Delta)$, giving $A_{ab}\ge2$ if $\Delta\ne0$. The first and last rows for $B'_{ab}$ are nonzero and distinct, since equality would give $D(b)=0$. Thus $B'_{ab}\ge2$.

### 2.3 Two points on the remaining quartic

**Lemma 2.3.** If $|a|,|b|,|ab|\in\mathcal S\setminus\{1\}$, then the Jacobian of $B_{ab}$ has rank at least two.

**Proof.** Sign $a,b$ as above. Write

$$
K=(a^2-1)(b^2-1),\quad N=K(p^2-1),\quad
L=a(b^2-1),\quad M=b(a^2-1).
$$

In particular $LM=pK$ and $L+M=(p-1)(a+b)$. The map

$$
X=K+\frac{N}{x+1},\qquad Y=\frac{Ny}{(x+1)^2}
$$

is birational from $B_{ab}$ to $Y^2=X(X+L^2)(X+M^2)$. The point $T=(pK,pK(L+M))$ doubles to $(0,0)$. Let $h_s^2=(1+s^2)/2$ and choose $H=\pm h_a h_b h_p\equiv1\pmod4$. A point at infinity and a point over $x=1$ give

$$
P=(K,N),\qquad Q=(K h_p^2,NH).
$$

For $P-T$ the slope is $-(p(a+b)+p+1)$, giving $X(P-T)=p(a+1)^2(b+1)^2$ of order four at $2$. For $P-Q$ the slope is $-2(1+H)$ of order two. Since $X(P),X(Q),L^2,M^2$ are divisible by $2^8$ in $\mathbb{Z}_2$, we also have $v_2(X(P-Q))=4$.

Put $k=\min(v_2(L),v_2(M))\ge4$. Divide $X,Y$ by $2^{2k},2^{3k}$ to use an integral model at $2$. Both $P-T$ and $P-Q$ are formal of exact depth $k-2$. Their difference $Q-T$ has depth at least $k-1$ and is nonzero, since equality of $X(Q)$ and $X(T)$ would force $(p-1)^2=0$. A primitive dependence modulo torsion between $P-T$ and $Q-T$ would hold exactly in the formal kernel. The coefficient of the shallower point would be even and that of the deeper point odd. But the first Kummer character of $Q-T$ is the class of $K h_p^2\cdot pK$, hence has nonzero image $D(p)$. This contradicts the relation. Since $T$ is torsion, $P,Q$ are independent.

### 2.4 The two extra cubics and the ratio factor

**Lemma 2.4.** Write $e=0$ if $\Delta=0$ and $e=1$ otherwise. Both $E_+$ and $E_-$ have positive rank, and $\operatorname{rk}E_+\ge1+e$. If $e=1$ then at least one of $\operatorname{rk}E_-$ and $R(a/b)$ is at least two.

**Proof.** Put $n=1/c$. For $z=1,n$ use

$$
\begin{aligned}
X&=z+\epsilon p/z,& A&=1-\epsilon p,& B&=a-\epsilon b,\\
Y^2&=(1+z^2)(1+p^2/z^2),&
Z^2&=(z^2+a^2)(1+b^2/z^2).
\end{aligned}
$$

Take positive $Y,Z$, which are rational by the row tests. Then $Y^2=X^2+A^2$, $Z^2=X^2+B^2$. The point $P_z=(X^2,XYZ)$ on $E_\epsilon$ has a rational half $H_z$ up to sign with

$$
x(H_z)=(X+Y)(X+Z)>0.
$$

Indeed the other two root differences are $(X+Y)(Y+Z)$ and $(X+Z)(Y+Z)$, and the same tangent calculation as in (3) applies.

For either $\epsilon$ we have

$$
D(x(H_n))+D(x(H_1))=\Delta .\tag{8}
$$

To see this apply (5) to the pairs $(1,\epsilon p)$ and $(a,\epsilon b)$. The parity proof there works with either sign of the two square roots, since the two orders of $X\pm Y$ have equal parity and likewise for $X\pm Z$. It does not need the sign normalization modulo $8$. The two occurrences of $D(n)$ cancel. The remaining class is $G(p,c)+G(a,c)+G(b,c)$, which is $\Delta$ by $G(p,c)=D(c)+G(c,d)$.

On dividing $x,y$ by $4,8$ the new equation is integral at $2$. For $\epsilon=1$ both offsets $(A/2)^2,(B/2)^2$ are multiples of $16$. The two points $P_z$ have unit coordinates and smooth reduction. Their doubles have formal depth one, by the tangent formula with odd numerator and denominator of order one. As for (3), the smooth subgroup is torsion-free. A primitive rank-one relation $mP_1=kP_n$ would therefore hold exactly and have both coefficients odd by the equal depths of the doubles.

For $\epsilon=-1$ both $A/2,B/2$ are units. Translation by $T_0=(0,0)$ sends the scaled abscissa $x'$ to $(A/2)^2(B/2)^2/x'$. Thus $P_z-T_0$ is formal of positive depth $v_2((z-p/z)/2)$, finite since $p$ is nonsquare. In particular $P_z$ is nontorsion. If the two depths agree, a primitive dependence of the translates again has odd coefficients and holds exactly. Since the coefficients are odd it gives $mP_1=kP_n$.

In either case such an equality would make $mH_1-kH_n$ a rational point killed by two, after choosing signs of the halves. Its first Kummer character is positive. Among the points killed by two, that character is positive only at infinity and $(0,0)$, where it is trivial. Thus (8) would imply $\Delta=0$.

It remains to consider unequal depths for $\epsilon=-1$. They are unequal exactly when

$$
v_2(p-1)\ne v_2(c/d-1),
$$

since $p/n^2=c/d$. Put $t=b/a$. The elliptic curve $y^2=x(x+1)(x+t^2)$ is isogenous to $C_{a/b}$ by the nonconstant map $(z,y)\mapsto(z^2,tzy)$ from the quartic, up to translation. Use points $Q_z$ with abscissae $z^2$ for $z=b,bc$, since both $|z|$ and $|z/t|$ are in $\mathcal S$. Put $T=(t,t(1+t))$ of order four. Both ordinates have order one at $2$, as does $y(T)$. Choose the signs so $v_2(y(Q_z)+y(T))=2$. The two chord denominators for $Q_z-T$ have orders $v_2(p-1)$ and $v_2(c/d-1)$, respectively, both at least three. Hence the translates are formal of these depths minus two. Their first Kummer characters both have nonzero image $D(t)=D(p)$. Unequal depths force independence by the same primitive-relation argument as in Lemma 2.3. This proves the claim.

### 2.5 The label bounds and a possible rank-one partition

For the label curves we use [5] (Appendix C1, §§1–4) and for the ratio we use [5] (Appendix C4, §4). In our notation these give

$$
\begin{aligned}
R(a)&\ge r_a=\max\{2,\dim\langle D(a),G(a,b),G(a,c),G(a,d)\rangle\},\\
R(p)&\ge P^0_{ab}=\dim\langle D(p),U,U'\rangle,\\
R(a/b)&\ge Q_{ab}=\dim\langle D(p),G(a,c)+G(b,c)\rangle .
\end{aligned}\tag{9}
$$

The first inequality holds at each singleton. For the partition the two natural coordinates on $C_p$ are $1/a,c$, giving $G(p,1/a)=U$ and $G(p,c)=U'$. For the ratio $a/b$ the coordinates are $b,bc$. The cancellation row simplifies by

$$
C(i-j,j)+C(i-j,j+k)\equiv C(i,k)+C(j,k)\pmod2,
$$

by expansion. Replacing a partition by its complementary pair inverts its label and gives the same dimension $P^0_{ab}$. By the height gap of [5] (Appendix C1, §3) at most one of the three partitions has rank one. Thus set $P_{ab}=\max(2,P^0_{ab})$ except on the two faces of a possible rank-one partition, where $P_{ab}=P^0_{ab}=1$.

We record the additional input used to sharpen the bound for $\Delta\ne0$. It is a consequence of the sign condition in [5] (Appendix C7, §5). We give the details to specify exactly which choices must be retained.

**Lemma 2.5.** Suppose the partition $ab\mid cd$ has rank one. After ordering within each pair,

$$
G(a,b)=D(a),\qquad G(a,c)=\Delta,\qquad G(b,c)=0,\qquad
\Delta\ne D(p).
$$

**Proof.** Use positive labels in this proof. Simultaneous inversion preserves $D,G$ and the ranks, so assume $p>1$. Let $P$ denote the point over $1$ with positive ordinate on $C_p$. By primitivity, the torsion description and the first character in [5] (Appendix C1, §§1,3), the four singletons may be written

$$
(1/x,px,y,1/(py)),\qquad
x=|x(mP)|,\quad y=|x(nP)|,
$$

with distinct odd indices $m,n>1$. Here $x(Q)$ denotes the quartic coordinate. Indeed the alternative absolute coordinate of a translate by rational two-torsion is $1/(p|x(Q)|)$ and simply swaps entries within a pair.

At each prime the orders of $p,x,y$ have one weak sign. For a prime dividing the numerator of $p$ use the quartic addition law

$$
x(Q_1+Q_2)=
\frac{x(Q_1)y(Q_2)+x(Q_2)y(Q_1)}
{1-p^2x(Q_1)^2x(Q_2)^2}.
$$

It preserves integral inputs here. At a pole of $p$ use $(x,y)\mapsto(1/x,y/(px^2))$ to $C_{1/p}$. This sends $P$ to the corresponding point over $1$ and the origin to a point killed by two, so commutes with odd multiplication. For a unit $p$ a positive coordinate order persists under all positive multiples by the addition law. A negative coordinate order persists under odd multiples by applying the same argument to the self-map $(x,y)\mapsto(1/(px),y/(px^2))$, which again sends the origin to a point killed by two. Opposite orders at $m,n$ would then contradict each other at $mn$.

It follows that $G(a,b)=D(x)=D(a)$ and $G(a,d)=G(b,c)=0$. Equation (1) now gives $G(a,c)=\Delta$. Put $h=\gcd(m,n)$. For an odd $j$, let $x_j=|x(jP)|$. By the denominator formula and strong gcd identity in [5] (Appendix C1, §§1–2, (1), (4)), the reduced denominator of the cubic abscissa of $2jP$ is the square of $\operatorname{num}(x_j)\operatorname{den}(x_j)$ in this orientation, and these denominator square roots satisfy the strong gcd identity. Indeed sign coherence removes the cancellation factor in that formula. As $x,y$ have the same weak sign of order at each prime, the cancellation in $(1/x,y)$ is the gcd of their two denominator square roots. Thus $\Delta=D(x_h)$. If $h=1$ this is zero. Otherwise $px_h\in\mathcal S$ by the first character of the odd multiple, and $px_h\ne1$ since $P$ is nontorsion and index $h>1$ cannot lie over a coordinate of index one modulo torsion. Thus $D(x_h)\ne D(p)$ in either case.

### 2.6 An enumeration over a binary vector space

**Proof of Theorem 2.1.** Combine (2), (7), Lemmas 2.3 and 2.4, and (9). For $e$ as in Lemma 2.4,

$$
\operatorname{rk}J_{ab}\ge
2(r_a+r_b+A_{ab}+B'_{ab})+12+P_{ab}+\max(1+e,Q_{ab})+e .\tag{10}
$$

Indeed the four triples counted twice give $8+2(A_{ab}+B'_{ab})$. The quartic gives two and the extra cubics give at least $2+e$. When $e=1$ and $Q_{ab}=1$, either the ratio or $E_-$ contributes one more. No rank increase on the ratio is counted twice.

Number the positions from zero to three. Project the span of all classes linearly onto the span of the singleton classes and $\Delta$, fixing this latter subspace. This preserves (1), the conditions of Lemma 2.5, and the distinction $\Delta=0$ or $\Delta\ne0$. All binary dimensions used for lower bounds can only decrease. Use bit vectors $(D_0,D_1,D_2,D_3)=(1,2,4,7)$, where the integers encode binary digits and addition is exclusive or. Up to permutation, $\Delta$ has one of the values $0,1,3$ in their span. If it is independent use one extra bit and set $\Delta=8$.

Choose $G_{01},G_{02},G_{12}$ arbitrarily in the projected space, where $G_{ij}$ denotes $G$ on the two indicated singletons. Determine $G_{03},G_{13},G_{23}$ from the first three instances of (1). The fourth then holds since $\sum D_i=0$. This gives $8^3$ assignments in each of the first three cases and $16^3$ in the last. For each assignment allow no rank-one partition, and in turn allow any single partition for which $P^0_{ab}=1$ and the conditions of Lemma 2.5 hold in some within-pair ordering. Compute (10) on the six faces. In (6) pairs are concatenated binary vectors, so each dimension is ordinary binary row rank. The complete calculation is in `rank/joint_rank.py`. Here are the minima of the indicated lower bounds. The row counts include the permitted partition choices.

$$
\begin{array}{c|r|rr|rr}
\Delta &\text{cases}&\text{sum, none low}&\text{sum, one low}&
\text{smallest face}&\text{largest face}\\ \hline
0&524&194&192&28&35\\
1&524&224&226&34&39\\
3&520&224&240&35&40\\
8&4108&242&240&37&43
\end{array}
$$

The two rightmost columns are separate minima over all assignments in the row. The cases include projected data that may never arise arithmetically. Taking the minima still proves the theorem. Omitting Lemma 2.5 and imposing only the restriction to at most one rank-one partition gives the four sum bounds $192,222,222,240$. In fact the same four minima result if we also drop the restriction on the number of rank-one partitions and use $P^0_{ab}$ everywhere. This last calculation is included in `audit.py`. In particular the sum bound of 192 still uses the singleton and binary row bounds, but neither partition restriction.

### 2.7 How many self-cubics can have rank one

For singletons $n_i,n_j$ call the directed position $i\to j$ low if the five points with abscissae $2z^2$ on the cubic with scales $(1,n_i,n_i n_j)$ span rank one. The rows here are the three scales and the reciprocals of the other two singletons. They are nontorsion by the reduction argument following (3).

**Theorem 2.6.** At most one of the twelve directed positions is low. In particular at least eleven self-cubics have rank at least two, counted by position.

This strengthens the bound of eight in [5] (Appendix C4, §1) for ambient ranks. The earlier criterion there uses only the three self-points. We use the two additional points supplied by the cube.

**Proof.** Rescaling all scales and rows by the same rational unit at $2$ gives an isomorphic cubic. In the following comparisons choose the roots $R_z(s)$ anew after rescaling, with the usual sign modulo $8$. The same rule applies to units congruent to $-1$ modulo $8$, since the scales enter the defining squares only through their squares.

At an odd prime $q$ write $v=v_q$ and

$$
d_z(ij)=v(L_z(s_i,s_j))\pmod2 .
$$

On a low triple all the halves belong to a torsion-free rank-one subgroup. They all give the same nonzero reduction bit at $2$, so in this subgroup they are odd multiples of a generator. Thus (3) gives the same Kummer character at a given root on all rows. Equivalently, for two rows $z,w$ the value

$$
d_z(ij)-d_w(ij)\tag{11}
$$

is independent of the scale pair $ij$ in the triple. For two low triples sharing a scale pair and the rows, the common value agrees on all five pairs, because $L_z(s_i,s_j)$ does not use a third scale. If $v(s_i)\ne v(s_j)$ then

$$
d_z(ij)\equiv\min(v(z),v(s_i),v(s_j))\pmod2 .\tag{12}
$$

Indeed the sum and difference of the two $R_z$ values have product $2(s_i^2-s_j^2)$ of even order. Their minimum order is the smaller of the two square-root orders, giving (12).

Suppose two low triples indexed by $A,B,C$ and $A,B,D$ have common rows $s_A,s_B,w$ and orders

$$
\begin{aligned}
v(s_A)=v(s_B)&=u+v_0,\qquad v(s_C)=v_0,\qquad v(s_D)=u,\\
u&>v_0\ge0,\qquad u-v_0\text{ odd},\qquad v(w)\le v_0,
\end{aligned}
$$

with $v(w)=0$ when $v_0=0$. If $v_0>0$, compare the rows $s_A,w$ on $AC$ and $AD$. Equation (12) gives $v_0-v(w)$ and $u-v(w)$ of different parity, contrary to (11).

If $v_0=0$, then $u$ is odd. Using $AC$ in (12) shows that each of the rows $s_A,s_B$ agrees with $w$ in $d$ on all three pairs of $ABD$. Set $t_i=s_i/q^u$ for $i=A,B,D$. On every pair $ij$ of $ABD$, $f_{ij}=v(t_i^2-t_j^2)$ must be odd. Indeed one endpoint is $A$ or $B$. For its self-row the two $R_z$ values have minimum order $u$, since one is twice the endpoint scale up to sign. For the $w$ row the minimum order is zero. If $f_{ij}$ were even, the product of the sum and difference would have even order $2u+f_{ij}$, giving parities $u$ and zero on the two rows, a contradiction.

Thus the three $t_i^2$ agree modulo $q$. On the row $s_A$ all three $R_z$ values have order $h=u$ and on the row $w$ they have order $h=0$. After division by $q^h$ their squares agree modulo $q$ within each row. Mark their two possible signs in the residue field by $\sigma_i\in\{0,1\}$. Since the sum and difference have product of odd order,

$$
d_z(ij)\equiv h+\sigma_i+\sigma_j\pmod2.
$$

Adding over the three pairs gives $h$ modulo two, different for the two rows. This finishes the local obstruction.

To apply it, the unique-maximum criterion of [5] (Appendix C4, §1) says that for low $i\to j$ the maximum of $0,v(n_i),v(n_i n_j)$ must be repeated at every odd prime. The possible nonzero pairs of orders of $n_i,n_j$ are therefore $(h,0),(0,-h),(-h,h)$ with $h>0$. Equivalently the two singletons are $A/B,B/C$ with positive pairwise coprime integers $A,B,C$. This rules out low opposite orientations on the same pair.

For two consecutive edges the singletons in cyclic order are $U/V,V/W,W/T,T/U$. All pairs of $U,V,W,T$ are coprime except possibly $U,T$. For two disjoint directed edges we have the same representation, now with at most $V,T$ sharing a prime. Indeed the products of the two edges are reciprocal reduced fractions, forcing the two outer numerator-denominator matches. In both cases the low triples have reciprocal scales. For example division of the first triple by $U$ gives $1/U,1/V,1/W$ and its exterior row $1/(T/U)$ becomes $1/T$. Cyclically the same applies to the other edge. Rename the two triples of denominators $ABC,ABD$, where $A,B$ are the shared entries. Both triples have all four reciprocal rows.

For a common source the four singletons are $A/B,B/C,B/D,CD/(AB)$. Dividing both triples by $A$ gives reciprocal scales indexed by $ABC,ABD$ and common rows $1/A,1/B,B/(CD)$. A common target reduces to this case by inverting all singletons and reversing both edges. For each reversed edge the scales and rows are the old ones divided by $n_i n_j$, with the two exterior rows interchanged.

In all cases $A,B$ are prime to $CD$ and $C/D$ is nonsquare. In the cyclic representation it is a singleton or a product of two singletons up to inversion. In the common-source case it is a ratio of two distinct singletons. Choose a prime $q$ where the orders of $C,D$ have different parity and interchange $C,D$ so that $u=v(C)>v_0=v(D)$. Multiply all reciprocal scales and rows by $ABCD$. For the cyclic representation take $w=ABCD/C$ of order $v_0$, and for a common source take $w=ABCD\cdot B/(CD)$ of order zero. These are precisely the orders excluded above.

**Lemma 2.7.** If a position $A/B,B/C$ is low, with $A,B,C$ positive pairwise coprime as in Theorem 2.6, then $(A+B)/2,(A+C)/2,(B+C)/2$ are integer squares. Every prime of odd order in $ABC$ is $1$ modulo $8$.

**Proof.** Every prime of $ABC$ splits $2$, by reducing the square-mean tests for the three ratios. Temporarily sign $A,B,C$ to be $1$ modulo $8$ and use scales $s_A=BC,s_B=AC,s_C=AB$. At every odd prime the common difference in (11) is zero on any two self-rows. For a prime dividing $ABC$ use (12) on a pair with one unit scale and one nonunit scale. When all scales are units, any pair with distinct squares modulo the prime has $d_z=0$ on all self-rows. If all three squares agree, the three square roots in each self-row are units. A pair with even order of the difference of scale squares again gives $d_z=0$. Otherwise the three $d_z$ values sum to zero modulo two by the residue-sign argument above. As the number of pairs is odd, this too forces the common difference to vanish.

Put $H_{AB}^2=(A^2+B^2)/2$, $H_{AB}\equiv1\pmod4$, and similarly for the other pairs. For $AB$ the sums on its two self-rows are $2C(B+H_{AB})$ and $2C(A+H_{AB})$. Their product has even order at every odd prime. Now

$$
(A+H_{AB})(B+H_{AB})=(A+B)(A+B+2H_{AB})/2.
$$

The two integers $2H_{AB}\pm(A+B)$ have no common odd divisor by coprimality and their product is $(A-B)^2$. Hence $(A+B)/2$ has only even orders. It is $1$ modulo $4$, so is a positive integer square. The same holds for the other pairs.

Suppose $q\equiv7\pmod8$ has odd order in $C$. Write $U^2=(A+B)/2$, $T=(A-B)/2$. The primitive triangle $U^4+T^2=H_{AB}^2$ gives $U^2=m^2-n^2$, $T=2mn$ for coprime $m>|n|$. Here $m$ is odd and $n$ even since $U^2\equiv1\pmod4$, so $H_{AB}=m^2+n^2$ with the required sign. Both $m\pm n$ are odd coprime squares. No prime $3$ modulo $4$ divides $m$, since $m^2=n^2+U^2$ and $\gcd(m,n)=1$. Thus $B+H_{AB}=2m(m-n)$ has even order at $q$. On the pair $AB$ the $A$ row now has odd $d_z$. Equality with the $C$ row gives

$$
B H_{AC}+A H_{BC}\equiv0\pmod q .
$$

But $A,B$ are both squares modulo $q$ by the arithmetic means with $C$, since $2$ splits. Also $A+C+2H_{AC}$ and $B+C+2H_{BC}$ are squares by the preceding parametrization. The two nonzero squares $1+2H_{AC}/A$ and $1+2H_{BC}/B$ would multiply to $-1$ modulo $q$, a contradiction. This excludes every prime $7$ modulo $8$ to odd order, and all other prime divisors are $1$ modulo $8$. Thus the positive integers originally given are themselves $1$ modulo $8$, so no temporary sign change was needed.

**Corollary 2.8.** If $\Delta=0$ and some partition has rank one, all twelve directed positions have rank at least two.

**Proof.** In Lemma 2.5, $\Delta=D(x_h)=0$ forces $x_h=1$ and $h=1$. The strong gcd identity then shows that the supports of $x,y$ are disjoint. By the cancellation bound of [5] (Appendix C4, §3) both cross gcds on the pair $1/x,px$ exceed one. These are precisely the numerator and denominator of $x$ by sign coherence. At primes in the support of $x$ the orders of the four singletons are $(-t,s+t,0,-s)$ with $t=v_q(x)\ne0$ and $s=v_q(p)$ of the same weak sign. Both signs of $t$ occur. For an edge from the first to the second pair, the maximum of the three scale orders is unique when $t>0$ for the source $1/x$ and when $t<0$ for the source $px$. For the reversed edges use the opposite signs. Thus none is low. The two directions within either pair are already excluded by [5] (Appendix C4, §3).

### 2.8 The exceptional relation and the limits of the class test

The signed Abel relation of [5] (Appendix C8, §§3–6) can occur only on a singleton $a$ with $\Delta=D(a)$. Indeed on $C_a$ take the classes modulo torsion of the four points over $b,c,d,1/a$. If their signed sum is zero, the odd Kummer projection used in the proof of (8) in that appendix gives $G(a,b)+G(a,c)+G(a,d)=0$. Now use (1). This identifies the only possible exceptional position, and excludes all four positions when $\Delta$ is zero, a partition class or independent of the singleton classes. In particular at every nonexceptional position where the four classes span a group of rank two, some independent pair has index at least four in that group by [5] (Appendix C8, §6).

**Lemma 2.9.** For any finite set of places there are infinitely many configurations of four positive rationals of product one with independent first three singleton classes and $\Delta=0$, passing the four singleton tests and one partition test over $\mathbb{Q}$, and both remaining tests over every specified completion.

**Proof.** On $E:y^2=x(x+1)(x+49)$ take $P=(1,10)$. Twice $P$ has abscissa $144/25$, so is a nonzero formal point at $5$ and has infinite order. For positive odd $j$ put $m_j=\sqrt{x(jP)}>0$. The three Kummer characters of $jP$ agree with those of $P$, so $m_j$ is rational and $m_j,7/m_j\in\mathcal S$. Put $r=m_3=1081/119$.

Choose arbitrarily large positive odd $j$ with $jP$ sufficiently close to $P$ at every specified finite place and at every prime in the support of $r$ or $7$. This follows by reducing $P$ modulo open subgroups of finite index of the compact local groups and taking $j$ congruent to one modulo twice the product of those indices. Then $m_j$ is a unit at every prime in the support of $r$ or $7$, and $m_j^2$ is arbitrarily close to one at the specified finite places. Use the configuration

$$
(r,7/r,1/m_j,m_j/7).
$$

The missing tests concern $r/m_j$ and $rm_j/7$ up to inversion. At $m_j^2=1$ their radicands are nonzero squares since $r,r/7$ belong to $\mathcal S$. Openness of the local square subgroup and positivity at the real place suffice. No prime has all four orders nonzero, so $\Delta=0$. The class of $r$ contains primes outside $7$ and the nonsquare class of $m_j$ has disjoint support from both. Indeed $m_j=1$ for $j>1$ is impossible by the infinite order of $P$, and $m_j\in\mathcal S$ has no other square possibility. These facts give independence and also show that all seven labels are nonunit. Distinct positive indices give distinct abscissae.

For example $m_5=150925559/27174841$ gives $\Delta=0$ and fails both remaining global tests. The construction in this lemma makes no assertion that those tests hold globally.

## 3. An exclusion for one fixed face

The two faces in [5] (Appendix C4, §6) serve there as separate witnesses for an obstruction involving two incident ratios. The following result excludes one of those faces by itself.

**Theorem 3.1.** Put

$$
r=\frac{1081}{119},\qquad s=\frac{289}{23},\qquad
u=rs=\frac{799}{7}.
$$

The only positive rational numbers $n$ satisfying

$$
(n^2+d^2)/2\in\mathbb{Q}^{\times 2}
\quad\text{for }d=1,u,r,s\tag{13}
$$

are $1$ and $u$. In particular no cube contains both singletons $r,s$, or both their inverses.

Indeed $r,s,u\in\mathcal S$ by direct substitution, so $1,u$ work. A cube with this face would give (13) by taking $n$ to be the reciprocal of a third singleton. Either of the two indicated values of $n$ forces a singleton equal to one. Simultaneous inversion preserves the cube conditions.

### 3.1 Three rank-one projections

Put $D=2737/2$ and $T=D^2(n^2+u^2/n^2-1-u^2)$. In this section $D$ is a scalar. Define the four integers

$$
\begin{aligned}
(b_0,b_1,b_2,b_3)
&=D^2\bigl((1+u)^2,(1-u)^2,2(1+u^2),1+u^2+r^2+s^2\bigr)\\
&=(24829250329,23974186896,48803437225,24851946025).
\end{aligned}
$$

Then $T+b_0,T+b_1$ are $D^2(n\pm u/n)^2$. The remaining two values are

$$
D^2(n^2+1)(n^2+u^2)/n^2,\qquad
D^2(n^2+r^2)(n^2+s^2)/n^2 .
$$

All four are nonzero squares by (13) and the fact that $u$ is nonsquare. For $i=0,1,2$ use the elliptic curves and points

$$
E_i:\quad y^2=\prod_{j\ne i}(x+b_j),\qquad P_i(T)=(T,\pm y_i).
$$

Here and below the product is over the three remaining entries of the four-element list. All three groups have rank one.

The script `rank/check_face.py` verifies the rank certificate and all finite calculations below. Use the split two-descent map with the first two root differences in each ordered triple, replacing a zero difference by the product of the other two. The kernel is $2E_i$ over each field used here, by the usual halving criterion for a split cubic. Indeed square root differences give a half by the tangent formula of (3), and doubling has trivial characters. Over $\mathbb{Q}$ the two coordinates are supported on $-1,2$ and odd primes dividing differences of the three roots. At any other odd prime, a pole gives even orders and at most one integral difference can vanish modulo that prime.

At the real place use the sign bit. At an odd prime use valuation parity and the quadratic character of the unit part. At $2$ use valuation parity and the two bits for the unit modulo $8$. The dimensions of the local images are respectively $1,2,3$. Indeed the real group has two components, and at finite places the group has full rational two-torsion and a finite-index open subgroup isomorphic to an open additive subgroup of the local field. For each place in the support, the check exhibits the requisite number of independent vectors using the roots and rational test abscissae where the cubic value is a local square. Hence the local images are complete without a search-completeness assumption on the test points. Pulling all their binary annihilators back to the supported global columns gives

$$
\begin{array}{c|rrr}
i&\text{columns}&\text{constraint rank}&
\text{free rank upper bound}\\ \hline
0&26&23&1\\
1&24&21&1\\
2&22&19&1
\end{array}
$$

where the free rank bound subtracts two for torsion. The nonzero formal logarithms of $P_i(0)$ at $29$ below give the lower bounds.

### 3.2 A finite list of correction differences

For $y^2=x^3+ax^2+bx+c$ write a homogeneous lift as $(z,x)$ with affine coordinate $x/z$ and infinity $(0,1)$. Put

$$
\delta(z,x)=\bigl(4z(x^3+ax^2z+bxz^2+cz^3),
(x^2-bz^2)^2-4cz^3(2x+az)\bigr).
$$

For a finite prime $q$ write $m_q$ for the minimum of the two coordinate valuations. Use

$$
H_q(v)=\lim_{k\to\infty}4^{-k}m_q(\delta^k(v)),\qquad
\mu_q=H_q-m_q .
$$

The limit exists by telescoping since the one-step content on primitive lifts is bounded by compactness. The correction $\mu_q$ vanishes at a pole and at odd primes of good reduction. At $2$, $n,r,s,u$ are all $\pm1$ modulo $8$. The first two values $T+b_j$ are one odd square and one multiple of $16$, and the other two are odd squares. Thus $T$ is integral at $2$, and the cubic derivative is odd in every triple. The doubled lift then has odd last and even first coordinate, so $\mu_2=0$.

For integral $T$ at odd $q$, sort the three orders of $T+b_j$ as $d_1\le d_2\le d_3$. They are even. If $d_1=d_2$ then $\mu_q=d_1$. Otherwise let $b_H,b_M$ be the entries with high and middle orders and set $e=v_q(b_H-b_M)-d_1$. We have

$$
\mu_q=d_2-\frac{(d_2-d_1)^2}{2e}.\tag{14}
$$

To verify this, translate the nearest root to zero and divide the abscissa by $q^{d_1}$. Integral translation acts unimodularly on lifts and intertwines duplication. The scaling contributes $d_1$ to the correction, since after $k$ doublings the common factor is $q^{d_1(4^k-1)}$ with at most a further $d_1$ in the minimum. The scaled point is smooth if $d_1=d_2$, hence all its successive doubles are smooth and primitive on primitive lifts.

Otherwise the scaled equation is $y^2=x(x+A)(x+B)$ with $A$ a unit and $v_q(B)=e$. At the node put $h=\min(v_q(x),e)$, initially $d_2-d_1$. The duplication numerator $(x^2-AB)^2$ and denominator $4x(x+A)(x+B)$ give content $2h$ and next truncated order $2\min(h,e-h)$, with order zero assigned to smooth points and poles. At $2h=e$ a numerator cancellation does not change the truncated order. Thus the scaled correction obeys $4\mu(h)=2h+\mu(2\min(h,e-h))$ with $\mu(0)=0$. Its unique bounded solution is $h-h^2/(2e)$, proving (14).

For each odd bad prime choose an entry $b_j$ maximizing $H=v_q(T+b_j)$ among all four. Every other order is then $\min(H,v_q(b_j-b_k))$ by maximality. Try even $H$ from zero through two above the largest distance and discard any tuple with an odd order. Beyond the cutoff only the largest order changes, which leaves all corrections unchanged. Include the zero vector for a pole. Retain only the pair

$$
(\mu_{1,q}-\mu_{0,q},\ \mu_{2,q}-\mu_{0,q})
$$

where the first index denotes the curve. There are three choices at $3$, two at each prime in the list

$$
5,11,13,17,31,43,53,397,
$$

and one elsewhere, giving $768$ vectors across the primes. This is a covering list. At $T=0$ the only nonzero triples $(\mu_{0,q},\mu_{1,q},\mu_{2,q})$ are $(1,1,0)$ at $5$, $(1,1,4/3)$ at $17$ and $(1,1,1)$ at $23$.

### 3.3 Heights on the common parameter line

We use the elliptic part of the homogeneous height construction in [9] (§§4,6). We recall the normalization and precision argument. Fix $p=29$ or $61$, both of good reduction for the three models, with $\log_p p=0$. On a given curve let $N=\#E(\mathbb{F}_p)$, prime to $p$. Write $(Z_N(T),X_N(T))$ for the normalized homogeneous $N$-multiple of $(1,T)$. In detail, for lifts $v=(z,x)$, $w=(z',x')$ put $d=xz'+zx'$, $r=zz'$, $s=xx'$ and use the symmetric biquadratic matrix with entries

$$
\begin{aligned}
\mathcal B_{11}&=(xz'-zx')^2,\\
\mathcal B_{12}&=(s+br)d+2asr+2cr^2,\\
\mathcal B_{22}&=(s-br)^2-4cr(d+ar).
\end{aligned}
$$

Set $v_0=(0,1)$, $v_1=(1,T)$, $v_{2j}=\delta(v_j)$, and $v_{2j+1}\odot v_1=\mathcal B(v_{j+1},v_j)$ for $j\ge1$, where $u\odot v=(uv^{\mathsf t}+vu^{\mathsf t})/2$. Since the first entry of $v_1$ is one, the first row determines both coordinates by integral polynomials. The check also computes every required multiple independently by division polynomials.

For $P=P(T)$ with $T$ integral at $p$ there is a quadratic height $h_p$ with

$$
h_p(P)=\frac{\log_p X_N(T)}{N^2}
-\sum_{q\ne p} H_q(1,T)\log_p q+\eta(P),
\qquad \eta(P)\in p^2\mathbb{Z}_p.\tag{15}
$$

For $v_p(T)=k\ge1$, taking signs on the branch near $P(0)$,

$$
\eta(P(T))-\eta(P(0))\in p^{k+1}\mathbb{Z}_p .\tag{16}
$$

Here all three marked ordinates at $T=0$ are units.

For completeness, for rational lifts $u,v$ of $P+Q,P-Q$ and $l,m$ of $P,Q$, let $u\odot v=\lambda\mathcal B(l,m)$. The addition law of [9] (§4) gives

$$
H_q(u)+H_q(v)=2H_q(l)+2H_q(m)+v_q(\lambda).
$$

Indeed doubling all four lifts raises the scalar to its fourth power by the normalized biquadratic identity. Taking the content of the quadratic form of the symmetric product adds the two contents by Gauss's lemma. Iterating and taking the limit gives the assertion, since the biquadratic form on primitive inputs has bounded content. In particular $H_q(v_N)=N^2H_q(v_1)$.

For a rational point $P$ in the formal kernel at $p$ with lift $(z,x)$ put

$$
L(P)=\log_p x-\sum_{q\ne p}H_q(z,x)\log_p q.
$$

Scaling cancels by the product formula. The preceding addition law gives the parallelogram defect

$$
L(P+Q)+L(P-Q)-2L(P)-2L(Q)
=\log_p\mathcal B_{22}((z,1),(z',1)),
$$

using lifts normalized to last coordinate one. For points of depth at least $m\ge1$ the first coordinates are integral series in the formal parameter starting in degree two. Thus the defect has order at least $4m$, and a change of the inputs by points of depth $k\ge m$ changes it by terms of order at least $k+3m$. Summing at $jP,P$ with weights $p-j$ for $1\le j<p$ gives the same bounds for $L(pP)-p^2L(P)$. It follows by telescoping that $\lim_{j\to\infty}p^{-2j}L(p^jP)$ exists and is quadratic, since the scaled defects tend to zero. The error from $L(P)$ has order at least $4m-2$ and its variation has order at least $k+3m-2$. Extend the quadratic form from the finite-index kernel to the rational group tensored with $\mathbb{Q}$. Applying the bounds to $NP$ at $m=1$ and dividing by $N^2$ proves (15) and (16). For the latter, $T$ is a local coordinate at the marked point since its ordinate is a unit.

For a $p$-adic unit $x$ put $\ell_p(x)=(1-x^{p-1})/p\bmod p$, equal to $\log_p(x)/p\bmod p$. On curve $i$ define in $\mathbb{F}_p$, using its own $N$,

$$
\begin{aligned}
A_i(T)&=N^{-2}\ell_p(X_N(T)),&
W_i(T)&=\frac{Z_N(T)}{p^2X_N(T)},\\
h_i&=A_i(0)-\sum_{q\ne p}\mu_{i,q}(0)\ell_p(q).
\end{aligned}
$$

Every candidate $n$ is a unit at $p$ since $2$ is a nonsquare and $n\in\mathcal S$. Thus $T$ is integral there. The last lift coordinate is a unit and the first is divisible by $p^2$, since $NP_i(T)$ reduces to infinity and the multiplication lift is primitive at good reduction. All denominators of the listed corrections are prime to the chosen $p$. The computed triples in curve order are

$$
\begin{array}{c|ccc}
p&N&W_i(0)&h_i\\ \hline
29&(40,24,32)&(6,23,9)&(4,13,19)\\
61&(56,64,64)&(1,19,49)&(1,32,22)
\end{array}
$$

The formal parameter $-x/y$ of $NP_i(T)$ has square congruent to $1/x$ modulo $p^3$, with both zero at infinity. Its formal logarithm agrees with the parameter modulo $p^2$. Therefore, writing $\lambda_i$ for the elliptic logarithm normalized by $dx/(2y)$,

$$
\left(\frac{\lambda_i(P_i(T))}{\lambda_i(P_i(0))}\right)^2
\equiv W_i(T)/W_i(0)\pmod p .
$$

The nonzero $W_i(0)$ prove that the base points are nontorsion, completing the rank certificates. By rank one the same exact square of the logarithm ratio multiplies $h_p(P_i(0))$ to give $h_p(P_i(T))$. Put $V_i(T)=A_i(T)-h_iW_i(T)/W_i(0)$. Subtract (15) for curves $i$ and $0$ after dividing by $p$. The common minima $m_q(1,T)$ cancel, including at the unknown denominator primes. Hence

$$
V_i(T)-V_0(T)=
\sum_{q\ne p}\bigl(\mu_{i,q}(T)-\mu_{0,q}(T)\bigr)\ell_p(q)
\quad\text{in }\mathbb{F}_p,\qquad i=1,2.\tag{17}
$$

Enumerate $n$ modulo $p^3$ among units passing (13) modulo $p$, and require all $T+b_j$ to be squares modulo $p^3$. For each distinct $T$ compute the two left sides in (17). A single vector of rational correction differences must survive at both primes. The successive tests give

$$
\begin{array}{c|rrr}
p&\text{distinct } T\bmod p^3&\text{distinct images}&
\text{surviving vectors}\\ \hline
29&841&29&20\\
61&3752&92&1
\end{array}
$$

The only survivor is the vector at $T=0$. At $29$ every tested residue for this vector has $T\equiv0\pmod{29^2}$.

### 3.4 Excluding points at greater depth

**Conclusion of the proof of Theorem 3.1.** Use $p=29$. In the disk $T=pz$ choose the local branch through $P_i(0)$ and define

$$
G_i(z)=\frac{\log_p X_N(pz)}{pN^2}
-\frac{h_p(P_i(0))}{p}
\left(\frac{\lambda_i(P_i(pz))}
{\lambda_i(P_i(0))}\right)^2 .
$$

These are integral power series in $z$ with all coefficients of degree at least three divisible by $p$. For the first term expand the logarithm of a unit polynomial at $pz$ and divide by $p$. For the second, integrate $dT/(2y_i)$ on the branch. Before dividing by the base logarithm, the term of degree $j\ge1$ lies in $(p^j/j)\mathbb{Z}_p$. The base logarithm has order one by $W_i(0)\ne0$. The ratio is therefore affine modulo $p$ and its square is at most quadratic. These estimates also give convergence on $\mathbb{Z}_p$.

Consequently the derivative at zero of $G_i-G_0$ modulo $p$ is its symmetric difference at $\pm1$ divided by two. The same calculation of the left sides of (17), now evaluated at $T=\pm p$, gives the two residues $27,28$.

Suppose a rational solution has $T\ne0$, with $k=v_p(T)\ge2$. Subtract (15) at the base point from its value at $T$, then take the difference between curves $i$ and $0$. The finite terms cancel exactly, since the correction vector is the base vector and the minima are common. By rank one and (16),

$$
(G_i-G_0)(T/p)-(G_i-G_0)(0)\in p^k\mathbb{Z}_p .
$$

After division by $T/p$ the right side vanishes modulo $p$, and the left side reduces to the derivative at zero. This contradicts both computed derivatives. Thus $T=0$, or equivalently $(n^2-1)(n^2-u^2)=0$, which proves the theorem.

## 4. A simultaneous test for arbitrary norm classes

The rotation description of [4] leads to a different obstruction. For positive rational $M_i$ consider the system over a field of characteristic zero

$$
1+x_i^2=M_i h_i^4,\qquad 1+x_i x_j=r_{ij}^2\quad(i<j),
\qquad h_i\ne0.\tag{18}
$$

We allow vanishing edge roots. We may choose fourth-power-free positive integer representatives for $M_i$. Use the algebra with basis $1,\mathrm i$ and $\mathrm i^2=-1$, writing $(a,b)$ for $a+\mathrm i b$ and $\mathcal{N}(a,b)=a^2+b^2$. A rotation is an element of norm one. Introduce the auxiliary vertex $0$ by putting

$$
Z_0=1,\quad M_0=1,\qquad Z_i=(1+\mathrm i x_i)/h_i^2.
$$

We need $\mathcal{N} Z_i=M_i$ and squares $\Re(Z_i\bar Z_j)$ on all edges, nonzero on edges to $0$. Conversely $x_i=\Im Z_i/\Re Z_i$ recovers the original variables, with a choice of square roots.

### 4.1 Integral representatives and consistent lifts

Over $\mathbb{Q}$ write $Z_i=H_i U_i^2$ with $H_i\in\mathbb{Z}[\mathrm i]$ of norm $M_i$ and $U_i$ a rational rotation. Set $H_0=U_0=1$. To prove that this finite choice of labels suffices, consider the two orders $k,l$ of $Z_i$ at a split odd prime, with $k+l=m=v_q(M_i)$. If $k\ne l$, their minimum is the order of $2\Re Z_i$, hence even. If $k=l$ both are $m/2$. Thus nonnegative exponents summing to $m$ with the required parities exist, even for $m=0$. Use $q^{m/2}$ at an inert prime and $(1+\mathrm i)^m$ at 2. Unique factorization leaves a unit, which we can include in $H_i$. The remaining square root has norm one.

Fix real arguments $\theta_i$ of the labels, with $\theta_0=0$. The arguments $\phi_i$ of the $Z_i$ lie in $(-\pi/2,\pi/2)$ and $|\phi_i-\phi_j|\le\pi/2$. Choose the roots

$$
U_i=\exp\big(\mathrm i(\phi_i-\theta_i)/2\big).
$$

In particular the edge lifts $U_i\bar U_j$ cannot be negated independently.

For an oriented edge put $H=H_i\bar H_j$, $L=\mathcal{N} H=M_iM_j$ and

$$
B_H(T,X)=\Re\big(H(t_1+\mathrm i t_2)(X_1+\mathrm i X_2)\big)-t_3X_3,
\qquad Q_H(X)=B_H(X,X).
$$

The determinant is $L$. Choose a primitive integral point $T=(t_1,t_2,-w_0)$ on $Q_H=0$ with $w_0>0$ and $\Re(e^{\mathrm i(\theta_i-\theta_j)/2}(t_1+\mathrm i t_2))>0$. If there is any rational projective point, parametrization by lines gives one off $w_0=0$, and the signs can be chosen independently. An insoluble conic eliminates the labels by the following construction. No square condition on $t_1^2+t_2^2$ is needed.

**Theorem 4.1.** For each rational solution choose coprime integers $u,v$ with $U_i\bar U_j=(u+\mathrm i v)/(u-\mathrm i v)$ and put

$$
C=u^2-v^2,\quad S=2uv,\quad D=u^2+v^2,\quad
X=(C,S,W),\qquad W=D\sqrt{\Re(Z_i\bar Z_j)}\ge0 .
$$

Then $X$ is integral on $Q_H=0$, and $\beta=B_H(T,X)$ is positive. Its squareclass is represented by a squarefree divisor of $2L$. At $p\nmid2L$ where $\beta\equiv0\bmod p$ we have $X\equiv\lambda T\bmod p$ with $\lambda\ne0$ and the Legendre symbol of the unit part of $\beta$ is $(2L\lambda/p)$.

**Proof.** The parametrization covers $-1$ with $u=0$. We have $C+\mathrm i S=D U_i\bar U_j$, so $W^2$ is integral and $W$ rational. At every odd prime $C,S$ cannot both vanish modulo the prime. After rotation through $(\theta_i-\theta_j)/2$, the first two coordinates of $X$ have argument in $[-\pi/4,\pi/4]$ and those of $T$ strictly inside this interval. The cosine of their sum is positive, and $w_0 W\ge0$.

Over $\mathbb{Z}_p$ take $T'$ with $B_H(T,T')=1$ by primitivity and unimodularity, and subtract $Q_H(T')T/2$ to make $T'$ isotropic. Their plane has determinant $-1$. Its orthogonal complement gives a third basis vector $R$ with $Q_H(R)=-L d^2$ for a unit $d$. In $X=sT+tT'+rR$ we have $\beta=t$ and $2st=Ld^2 r^2$. If $p\mid t$, then $p\mid r$ and $s$ is a unit. Thus $v_p(t)=2v_p(r)$ and its unit part has the stated symbol with $\lambda\equiv s$. At the other good primes the order is zero.

All tested primes on an edge must fit the same positive divisor. At inert primes rotations are integral. At split primes the use of primitive $u,v$ avoids division by a possible nonunit $D$.

### 4.2 Four vertices suffice for the sign test at seven

In this subsection assume every prime dividing $\prod M_i$ is $1,2$ or $4$ modulo 7. All the preceding symbols at 7 must be positive. In $\mathbb{F}_7[\mathrm i]$ the norm-one group has order eight, generated by $g=2+2\mathrm i$ with $g^2=\mathrm i$. Write $H_i=\lambda_i g^{k_i}$ in this field with $\lambda_i\in\{1,2,4\}$ and $0\le k_i<8$. Exactly one square root of $M_i$ is a square, giving $\lambda_i$. Write $U_i=g^{a_i}$ after reduction.

For $H=\lambda g^k$ the next table gives the two possible sets of surviving exponents $a_i-a_j$, depending on $T$.

$$
\begin{array}{c|c|c||c|c|c}
k&\mathrm I&\mathrm {II}& k&\mathrm I&\mathrm {II}\\\hline
0&0,3,5&1,4,7&4&1,3,6&2,5,7\\
1&0,7&3,4&5&5,6&1,2\\
2&2,4,7&0,3,6&6&0,2,5&1,4,6\\
3&6,7&2,3&7&4,5&0,1
\end{array}
$$

For a reproducible derivation, take $(u,v)=(1,j)$ for $j\in\mathbb{F}_7$ and $(0,1)$. Compute $C,S,D$, the exponent of $(C+\mathrm i S)/D$, and all $W\in\mathbb{F}_7$ with $Q_H(X)=0$. Retain a direction if a root exists with positive symbol, using Theorem 4.1 at a tangent. Scaling the pair multiplies the coordinates by a square up to choice of root. For each of the 24 labels, 24 nonzero conic vectors $T$ give each column. Both roots when present give the same symbol. The 1,152 cases are checked in `signs/triples.py`.

Put $k_i=e_i+2s_i$, $e_i\in\{0,1\}$, and $t_i=a_i+s_i$ modulo 8. Adding $s_i-s_j$ to the corresponding entry gives an edge bit $\epsilon_{ij}$ and the condition

$$
t_i-t_j\in F_{e_i-e_j}+4\epsilon_{ij},\quad
F_0=\{0,3,5\},\quad F_1=\{0,7\},\quad F_{-1}=\{0,1\}.\tag{19}
$$

Reversing the edge negates the difference. A common shift sets $t_0=0$.

**Theorem 4.2.** On a complete graph, (19) is soluble if and only if it is soluble on every induced subgraph of at most four vertices.

**Proof.** Within each group of constant $e_i$, triangle parity must be even, since the sum of three members of $F_0$ is never $4$ modulo 8. Adding 4 to a variable switches its incident bits. Using the bits to a fixed vertex in each group we can therefore make all internal bits zero. Each group now takes at most two values, of the form $t,t+3$, since $6\notin F_0$. If both vary, the mixed differences from group one to group zero include $d,d+3,d-3$, which cannot all lie in $\{0,7,4,3\}$. One group is constant.

Thus the mixed bit matrix has all rows equal or all columns equal. This suffices. For dependence only on group one use zero on group zero and values $0,3$ on group one for bits $0,1$. For dependence only on group zero use $0,5$ there with zero on group one. Empty groups cause no restriction. If both matrix conditions fail, take a nonconstant row and a different row. Choose a column where the two differ and another where the first row changes. This $2$ by $2$ submatrix violates both conditions, giving the required witness.

### 4.3 Two triples of norm classes

**Theorem 4.3.** For each row every pair of classes in (18) is realizable over $\mathbb{Q}$. The full triple is realizable over every completion of $\mathbb{Q}$, even with the fixed labels below. These solutions can be taken with distinct nonzero entries and nonzero edge roots. There is no rational triple, even allowing zero roots, zeros and repetitions.

$$
\begin{array}{c|r r r|c c}
& M_1&M_2&M_3&y&z\\ \hline
\mathrm A & 2&61\,441&55\,402&-104/225&-221/81\\
\mathrm B & 2&3\,808\,177&35\,160\,266&-624/1849&-85/5929
\end{array}
$$

Row B needs four vertices in Theorem 4.2.

**Proof.** Use $H_1=1+\mathrm i$ and the following labels.

$$
\begin{array}{c|cc|rr}
& H_2 & H_3 & P=\mathcal{N} H_2 & Q=\mathcal{N} H_3/2\\\hline
\mathrm A & (225,-104)&(81,-221)&61441&27701\\
\mathrm B & (1849,-624)&(5929,-85)&3808177&17580133
\end{array}
$$

The numbers $P,Q$ are primes with residues $2,2$ and $2,4$ at 7. All three real parts are squares. The dot products on edge $12$ are $11^2,35^2$ and on $23$ they are $203^2,3319^2$. The rotation $V=(5-12\mathrm i)/13$ gives $H_1V^2=(1-239\mathrm i)/169$ and $\Re((1-239\mathrm i)\bar H_3)=230^2,162^2$ respectively. Thus the pairs use $(1,y),(-239,z),(y,z)$.

**All label choices.** Signs are absorbed by squares of rotations. Up to simultaneous conjugation we may fix $H_1$, since $\mathrm i H_1=-\bar H_1$. For $H_2,H_3$ we need only consider conjugation and multiplication by $\mathrm i$, by the prime factorizations. A rational rotation has square congruent to $\pm1$ modulo 8. Indeed its coordinates are integral at 2, since clearing a pole would give two odd squares summing to a multiple of 4. One is odd and the other divisible by 4 by reduction modulo 8.

In both rows $H_2\equiv(1,0)$ and $H_3\equiv(1,3)\bmod8$. An extra $\mathrm i$ on $H_3$ gives real part $\pm3$ and conjugating it alone relative to $H_1$ gives $\pm(1-3)$ on edge $13$. Neither is square. An extra $\mathrm i$ on $H_2$ gives $\pm3$ on edge $23$. To exclude $\bar H_2$ consider the two split components of $H_2 H_3$ at $P$, of orders 0 and 1. Multiplication by a squared rotation preserves these parities. For the half-sum to be a square, the even component must dominate. Its unit part is unchanged up to squares. Thus $\Re(H_2 H_3)$ must be square modulo $P$, contrary to the Legendre symbols

$$
\left(\frac{-4759}{61441}\right)=
\left(\frac{10909681}{3808177}\right)=-1.
$$

**The sign obstruction.** Take principal arguments and $T=(1,0,-\sqrt{\Re H})$ except on $13$, where $T=(5,-12,-230)$ or $(5,-12,-162)$. These choices satisfy the real requirement since $0<\theta_1-\theta_3<\pi$. The admissible differences $a_i-a_j$ are

$$
\begin{array}{c|ccc|ccc}
ij&10&20&30&12&13&23\\\hline
\mathrm A&0,7&0,7&0,1&0,3,5&2,4,7&0,3,6\\
\mathrm B&0,7&0,1&0,2,5&0,3,6&6,7&0,7
\end{array}
$$

In A the sumset of columns $12,23$ is $\{0,1,3,5,6\}$, disjoint from column $13$. In B take $a_0=0$. Columns $10,20,12$ leave $(a_1,a_2)=(0,0),(7,1)$. In each case $13,23$ force $a_3=1$, excluded by $30$. Yet deleting one vertex in turn permits

$$
(-,0,0,1),\qquad (0,-,0,0),\qquad
(0,0,-,2),\qquad (0,0,0,-).
$$

For the triangle omitting $0$ this asserts only sign feasibility.

**Local solutions.** For the original labels the only untested product is $j=\Re(H_1\bar H_3)$, and after applying $V$ the only one is $k=\Re((1-239\mathrm i)\bar H_2)$ up to a square. The pairs $(j,k)$ are $(-140,25081)$ and $(5844,150985)$. Both $k$ are positive and $1\bmod8$, covering the real and dyadic places.

At an odd prime vary the first lift as $V(t)=(1+\mathrm i t)/(1-\mathrm i t)$. With $C=1-6t^2+t^4$, $S=4t(1-t^2)$ put $A=C-S$, $B=C+S$. Then $(1+t^2)^2 H_1V(t)^2=A+\mathrm i B$. For $H_r=(c_r,d_r)$ we seek three nonzero squares $f_0=A$, $f_2=c_2 A+d_2 B$, $f_3=c_3 A+d_3 B$. Let $\mathcal B$ contain the prime divisors of $2 M_1 M_2 M_3 d_2 d_3(c_2d_3-c_3d_2)$ and no others. Outside this set the three binary quartics are squarefree and pairwise coprime. Indeed

$$
2 f_r=(1+\mathrm i)(c_r-\mathrm i d_r)(1+\mathrm i t)^4+
(1-\mathrm i)(c_r+\mathrm i d_r)(1-\mathrm i t)^4 .
$$

This is a sum of two fourth powers in independent linear variables with nonzero coefficients. Shared roots require proportional coefficient rows, excluded by the determinants.

For $p\ge2000$ outside $\mathcal B$, write $\chi$ for the quadratic character extended by zero. The Weil bound for character sums [10] applied to each nonempty subproduct gives

$$
\sum_{t\in\mathbb{F}_p}\prod_{r=0,2,3}(1+\chi(f_r(t)))
\ge p-(3\cdot3+3\cdot7+11)\sqrt p=p-41\sqrt p>112 .
$$

At most fourteen arguments annul a factor $f_r$ or $1+t^2$, each contributing at most eight. A surviving value lifts to $\mathbb{Q}_p$.

For the remaining odd primes, including $\mathcal B$, `signs/triples.py` gives these counts.

$$
\begin{array}{c|rrl}
& j\text{ or }k\text{ a nonzero square mod }p&
\text{three square units } f_r &\text{exceptions}\\\hline
\mathrm A &220&82&7,\ 53\\
\mathrm B &224&80&29
\end{array}
$$

In A take $t=0\bmod7$ or $t=2\bmod53$. Only $f_3$ or $f_2$ vanishes, with derivative 3 or 21 respectively. The other two values are nonzero squares. Hensel lifting gives the vanishing polynomial value $p^2$. In B at 29 the three rotation parameters $5,5,3$ give, after clearing square denominators, dot products $28,24,5,16,7,5$ on $01,02,03,12,13,23$ modulo 29, all nonzero squares. The local square conditions obtained are open, so small independent variations avoid zeros and coincidences of the entries.

## 5. An infinite family of obstructed pairs

The conic test used one label per vertex. We now compare an arbitrary representative with a fixed one, allowing two half-angle lifts to lie in a common real quadratic field. This will give pairs with arbitrarily many primes in the second squareclass.

**Theorem 5.1.** For each of the following choices of $(M,N)$ the pair system (18) has solutions in every completion of $\mathbb{Q}$, even using the fixed labels below, and no solution in $\mathbb{Q}$.

$$
\begin{aligned}
\mathrm A:\quad &M=4001,\qquad N=160217,\\
\mathrm B:\quad &M=319^2,\qquad N=9240^4+121(T^2+396^2)^2,\\
&T=\frac{3635(1-l^2)-656l}{1+l^2},\qquad
l=2\cdot3\cdot5\cdot11\cdot137^2 j,\quad j\in\mathbb{Z} .
\end{aligned}
$$

Each of the three edges separately admits a rational rotation. The number of primes of odd order in $N$ in B is unbounded.

### 5.1 Fixing the sign on the three edges

Use $H_1=(A^2,b)$, $H_2=(B^2,-d)$, $H_3=-H_1\bar H_2$ with $b,d>0$ and $bd-A^2B^2=E^2>0$. Here are the data.

$$
\begin{array}{c|c|c|c}
&H_1&H_2&E\\\hline
\mathrm A&(49,40)&(196,-349)&66\\
\mathrm B&(1089,53900)&(9240^2,-11(T^2+396^2))&770T
\end{array}
$$

In B the numerator of $T$ is odd. Write $M_i=\mathcal{N}(H_i)$, so $M_2=N$ and $M_3=M_1M_2$. In A we have $M_1=M$. In B we use $M_1=53911^2=319^2\cdot13^4$, replacing $h_1$ by $h_1/13$. The three labels $H_1,H_2,H_1\bar H_2$ separately give square real parts after multiplication by the squares of $1,1,\mathrm i$.

For a putative rational solution form $Z_1,Z_2$ as before and $Z_3=Z_1\bar Z_2$. Take arguments $\theta_i,\phi_i$ of $H_i,Z_i$ in $[-\pi/2,\pi/2]$. As $\theta_3=\theta_1-\theta_2-\pi$ and $\phi_3=\phi_1-\phi_2$, the real half-angle lifts satisfy

$$
Z_i=H_iU_i^2,\quad \Re U_i>0,\quad\Re(H_i U_i)>0,\quad
U_3=\mathrm i U_1\bar U_2 .\tag{20}
$$

The strict inequalities follow from the half-difference and average of the arguments, including when $\Re Z_3=0$.

For a rational rotation $V=z/\bar z$ put $\sigma(V)=[\mathcal{N} z]$ in positive rational squareclasses. One may use $z=1+V$ or $z=\mathrm i$ if $V=-1$. This gives a homomorphism since $z$ is unique up to rational scaling. Both roots of $V$ have coordinates in $\mathbb{Q}(\sqrt{\mathcal{N} z})$ by taking $\pm z/\sqrt{\mathcal{N} z}$. In the quadratic case the nontrivial automorphism negates both coordinates.

### 5.2 The tangent class over the field of a lift

Write $S(L)=\{2\}\cup\{q:v_q(L)\notin4\mathbb{Z}\}$. Consider one edge with rational $H=a+\mathrm i b$, $Z=HU^2$, $\mathcal{N}(H)=\mathcal{N}(Z)=L$, $a=c^2>0$, $\Re Z=r^2\ge0$, $c,r\in\mathbb{Q}$, $c>0$, $r\ge0$. Use the sign in (20). Then $\sigma(Z/H)$ is supported on $S(L)$. Indeed inert primes have even order in a norm. At a split odd $q\notin S(L)$ the two components of each of $Z,H$ have even orders. Unequal orders have even minimum by the real part, and equal ones are $v_q(L)/2$. Each component of $z/\bar z$ has class $[\mathcal{N} z]$ over $\mathbb{Q}_q$.

**Lemma 5.2.** Over any real number field $K$ containing both coordinates of $U$,

$$
\alpha=2(1+\Re U)\big(\Re(HU)+c r\big)
$$

is positive at the chosen embedding and has even order at all places over odd $q\notin S(L)$.

**Proof.** Use $U=(u+\mathrm i v)/(u-\mathrm i v)$ and $C,S,D$ as in Theorem 4.1, now in $K$. Write $W=rD$, $J=aC-bS$. Then $u\ne0$, $\alpha=(2u/D)^2(J+cW)$, and

$$
\begin{aligned}
W^2&=a(C^2-S^2)-2bCS,\\
(J+cW)(J-cW)&=LS^2,\\
2C(J\pm cW)&=(cC\pm W)^2+c^2 S^2 .
\end{aligned}\tag{21}
$$

If $S=0$, then $U=1$ and $\alpha=8c^2$. Otherwise take a primitive local pair $u,v$. Multiplying $H,Z$ by a common square, normalize $a,b$ to be integral with one a unit. This is possible since unequal orders have minimum half the order of $L$, and in a tie $a=c^2$ has even order. This changes $\alpha$ only by a square. We have $\operatorname{ord}(L)=4h$, $h\ge0$, and $W$ is integral.

If $S$ is a nonunit, $C$ is a unit. One choice of sign gives $\operatorname{ord}(cC\pm W)\le\operatorname{ord}(c)$. The first square in the last line of (21) then has strictly lower order, so one factor and hence both have even order. If $S$ is a unit and $h=0$ both factors are units. Otherwise, with $S$ a unit and $h>0$, $a$ is a unit and

$$
J=a(u-bv/a)^2-(L/a)v^2 .
$$

When $\operatorname{ord}(J)<2h$ it is even and is the smaller of the two orders whose sum is $4h$. When it is at least $2h$, both orders are $2h$. Positivity follows from (20).

Suppose all primes in $S(M_1)\cup S(M_2)$ are nonzero squares modulo 7 and $U_1$ is rational. Write $\chi_7$ for the sign of the unit part at 7. We claim

$$
\chi_7(\alpha_1)\chi_7(\alpha_2)\chi_7(\alpha_3)=1\tag{22}
$$

if either $U_2$ is rational or $M_1$ is a square. Indeed $\alpha_1$ has positive sign by Lemma 5.2 and positivity, as do the other two in the rational case.

In the remaining case let $[D_0]=\sigma(Z_2/H_2)$ with $D_0>1$ squarefree. The support condition gives an embedding of $K=\mathbb{Q}(\sqrt{D_0})$ into $\mathbb{Q}_7$. Use the same embedding on both edges. Conjugation $\tau$ on $K$ negates $U_2,U_3$ by (20). For $U=X+\mathrm i Y$ we have $\Re(HU)^2-c^2 r^2=L Y^2$, hence $\alpha\tau(\alpha)=-4 L Y^4$. Here $Y\ne0$ on both irrational lifts. Thus $\beta=\alpha_2\alpha_3$ is totally positive and

$$
\beta\tau(\beta)=16M_1 M_2^2 (Y_2Y_3)^4=e^2,\qquad e\in\mathbb{Q}_{>0},
$$

since $M_1$ is a square and $Y_2Y_3$ is rational. Writing $\beta=A+B\sqrt{D_0}$, the identity $2(A+e)\beta=(\beta+e)^2$ gives the positive rational representative $2(A+e)$. Outside the indicated support $K$ is unramified and all orders of $\beta$ are even, so the same holds for this representative. This proves (22).

### 5.3 The sign contradiction

Our labels $H_i$ are integral at 7 with unit square norms. Normalize $u,v$ at 7 so $D$ is a unit. If $S$ is a unit, the two factors $J\pm cW$ in (21) are units with the same sign. If $S\equiv0$, the sign is $(2C/7)$ by the last identity there, using the choice with strictly smaller order of the first square. This also holds for $S=0$. Thus the sign depends on the direction, even when $W$ vanishes modulo 7. Substituting $(1,j)$ and $(0,1)$ as before gives the following positive sets for $U=(C+\mathrm i S)/D$. Multiplying $H$ by a nonzero square modulo 7 has no effect. Negative sets are their negatives.

$$
\begin{array}{c|c|l}
H\bmod7&\text{set}& U\text{ with positive sign}\\\hline
1       & A_0 & 1,\ 5+2\mathrm i,\ 5-2\mathrm i\\
\mathrm i & A_+ & 1,\ -\mathrm i,\ 5+2\mathrm i\\
-\mathrm i & A_- & 1,\ \mathrm i,\ 5-2\mathrm i
\end{array}
$$

The three labels in A reduce, up to square scaling, to $(-\mathrm i,\mathrm i,1)$, by the residues $(0,5),(0,1),(2,0)$. In B they give $(1,\mathrm i,\mathrm i)$. Indeed

$$
W_0=\frac{328(1-l^2)+7270l}{1+l^2},\qquad
T^2+W_0^2=13320809 .
$$

Both coordinates are integral at 7 by inertness. Dividing by $396^2$ gives a sum of two squares congruent to $-1$, so these squares are 2 and 4 in some order. Thus $-11(T^2+396^2)\equiv11W_0^2$ is a nonzero square and $H_1\equiv(4,0)$.

The two nine-product checks give

$$
(\mathrm i A_-\overline{A_+})\cap A_0=\varnothing,\qquad
(\mathrm i A_0\overline{A_+})\cap A_+=\varnothing .
$$

If (22) holds, either all signs are positive or we can negate two reductions to put all three into their positive sets while preserving (20). Both are impossible. We now check the hypotheses for all rational representatives.

### 5.4 The prime pair and the support of the family

In A, $4001,160217$ are primes with residues $4,1$ modulo 7. By integral factorization only conjugation and a factor $\mathrm i$ remain at each vertex. Since the square of a rational rotation is $\pm1\bmod8$, an extra $\mathrm i$ on the second vertex gives real part $\pm349\bmod8$, impossible. On the first it gives $\Re Z_1\equiv0$, $\Im Z_1\equiv\pm1$ and hence $\Re Z_3\equiv3$ or $5$. By simultaneous conjugation take the first label to be $H_1$. Conjugating only the second would force $\Re(H_1 H_2)=23564$ to be square modulo $4001$ by the split component argument of Theorem 4.3, whereas $(23564/4001)=-1$ as a Legendre symbol. Both lifts are thus rational, proving the obstruction in A.

In B, $S(M_1)=\{2,11,29\}$. To control $S(M_2)$ put $t=T/396$, $w=W_0/396$, $m=35/36$, $n=40/11$. Then

$$
t^2+w^2=7(n^2-m^2)-1,\qquad 14mn=4900/99 .
$$

At 3 and 5 we have $T\equiv3635$, making $N$ a unit. The prime 7 was checked above, and $11\equiv4\bmod7$. At any other odd $q$ a pole gives $v_q(N)=4v_q(T)$. Otherwise $W_0$ too is integral. If $q\mid N$ there is some $i^2=-1$ in $\mathbb{F}_q$ with

$$
t^2=-1+i\,4900/99,\qquad w^2=-7(m+i n)^2 .
$$

Indeed the first follows from $N\equiv0$ and the second from the sum of squares above. If $m+i n\ne0$, quadratic reciprocity gives $(q/7)=(-7/q)=1$. Otherwise $q$ divides $396^2(m^2+n^2)=25\cdot88873$ and the prime $88873$ is $1\bmod7$. This proves the support requirement.

Put $D=1+l^2$, $B=3635(1-l^2)-656l$. The integral polynomial

$$
F(j)=D^4N=9240^4D^4+121(B^2+396^2D^2)^2
$$

is of degree eight, squarefree and coprime to $D$. Indeed the four values of $T$ at a zero of $N$ are distinct, nonreal and nonzero, and the discriminant of $B-TD$ in $l$ is $4(13320809-T^2)$. Neither $l=\mathrm i$ nor $l=-\mathrm i$ is a root of $F$. If all prime divisors of values of $F$ had finite product $C$, then $F(C F(0) j)/F(0)$ would be an unbounded integral polynomial congruent to 1 modulo $C$, a contradiction. Discard primes dividing the discriminant, leading coefficient or resultant with $D$. For any finite selection of remaining primes with a root, lift each root modulo $q^2$ so that $v_q(F)=1$. The Chinese remainder theorem gives $v_q(N)=1$ at all selected primes simultaneously.

### 5.5 Forcing a rational first lift

In B put $\nu=53911=319\cdot13^2$, $V=Z_1/\nu$ and $C=\Re V$. Then $V$ is a rational rotation and $C\in319\mathbb{Q}^{\times2}$. Let $s$ be the positive squarefree representative of $\sigma(V)=[2(1+C)]$. An odd prime outside $319$ cannot divide $s$. Poles of $C$ have even order there, and at a zero of $1+C$ modulo such a prime, $1-C$ is a unit and $(1+C)(1-C)=(\Im V)^2$. At 11 the coordinates are integral by inertness, so $C$ has positive odd order. Inert primes occur to even order in a norm. Hence

$$
s\in\{1,2,29,58\},\qquad
\left(\frac{s}{11}\right)=\left(\frac{2}{11}\right)=-1,
\qquad s\in\{2,29\}.
$$

At $p=137$ we have $T\equiv3635\bmod p^2$ and $N\equiv15892=116\cdot137\bmod p^2$. The split components of $Z_1$ have even orders since they sum in valuation to zero and, if unequal, have even minimum. Those of $Z_2$ have opposite parities. The half-sums for $\Re Z_2$ and $\Re(Z_1\bar Z_2)$ must both have dominant term of even order, involving the same component of $Z_2$. Each half-sum divided by half its dominant term is $1\bmod p$, hence square. Taking their ratio shows one component of $Z_1$ is a square, hence both are since the product is $\nu^2$. Consequently

$$
\left(\frac{s}{137}\right)=\left(\frac{319}{137}\right)=-1,\qquad
\left(\frac{2}{137}\right)=1,\qquad s=29 .
$$

But $\sigma(H_1/\nu)=[2(1+1089/53911)]=[29]$. Thus $\sigma(Z_1/H_1)$ is trivial and $U_1$ rational. As $M_1$ is a square, (22) proves the required contradiction without a rationality assumption on $U_2$.

### 5.6 Local solutions for the pairs

Use the fixed labels and seek $U_1,U_2$ giving three nonzero square real parts. Over $\mathbb R$ use small distinct arguments for $Z_1,Z_2$. At split primes take both rotations equal to 1, since $-E^2$ is a nonzero square. Write $V(t)=(1+\mathrm i t)/(1-\mathrm i t)$ as before. At 2 in A take $U_1=V(6)$, $U_2=1$. The first and third real parts have numerators $86569,16241604$ over $37^2$, of orders 0 and 2 and odd parts $1\bmod8$.

At 2 in B take $U_1=1$, $U_2=\mathrm i V(32)$. The numerator of $U_2^2$ over an odd square is $(f,g)=(-(1-6\cdot32^2+32^4),-128(1-32^2))$. Writing $H_2=(a,b)$ we have $a/64=1155^2$ and $b\equiv5\bmod8$. Thus $(fa-gb)/64\equiv1$ and $ga+fb\equiv3\bmod8$. The third numerator divided by 4 is $1089(fa-gb)/4+13475(ga+fb)\equiv1\bmod8$.

At 3 in A take $U_1=1$, $U_2=V(t)$ near $t=0$. The first two real parts are square units. The third vanishes modulo 3 with derivative $\pm4\cdot24941$ a unit, so we can obtain value 9. In B at $p=3,11$ take $U_1=1$, $U_2=\mathrm i V(t)$ near zero. Put $c_3=1$, $c_{11}=11$. Both $H_i/c_p$ for $i=1,2$ have zero real and nonzero imaginary part modulo $p$ since $T\equiv3635$. At zero $\Re Z_3/c_p^2$ reduces to 1 at 3 and $4900 T^2$ at 11, both nonzero squares. The derivative of $\Re Z_2/c_p$ is the unit $4\Im H_2/c_p$ at zero, so Hensel lifting gives $\Re Z_2=p^2$.

At all remaining inert primes $p$, both labels are integral and nonzero modulo $p$. In B this follows from inertness and the fixed sum $T^2+W_0^2$, the divisors of $9240$ and the earlier check at 7. On each finite-field circle take all $H_j U^2$ with $\mathcal{N} U=1$ whose real part is a nonzero square, giving sets $A,B$. Before the last condition there are $(p+1)/2$ vectors, in opposite pairs since $\mathrm i^2=-1$. Apart from at most two with zero real part, exactly one in each pair survives. Thus $|A|,|B|\ge(p-3)/4$, with at most one vector per projective direction in each set.

Taking one representative $v$ per projective direction gives

$$
\sum_v\left(\sum_{w\in B}\chi(v\cdot w)\right)^2=p|B| .
$$

Indeed for two different $w$ the quotient of their linear forms runs through the projective line, so mixed sums vanish. Each diagonal sum is $p$. Rescaling $v$ preserves the square. In the absence of a nonzero square dot product, each row in $A$ has inner sum of magnitude at least $|B|-1$. This gives $|A|(|B|-1)^2\le p|B|$, impossible for $p\ge31$ since $((p-7)/4)^2>p$ and $(b-1)^2/b$ increases for $b>1$.

For A at $7,11,19,23$ and B at $7,19,23$, the function `small` in `signs/pairs.py` checks every nonzero second label over the finite field with the first fixed. Each has a pair of rotations giving three nonzero squares. The norm-one circle is smooth so these rotations lift, preserving square units. In all completions small perturbations can separate the directions and avoid zeros. This completes Theorem 5.1.

## 6. Primitive determinants and bounds for the entries

The estimates in this section apply to arbitrary rational tuples, without conditions on their norm classes. We use two consequences of the square conditions. The first couples different factorizations of a product of two differences. The second uses a determinant of nonnegative square roots on a complete bipartite graph. In particular, if seven distinct entries are positive and at most $X$, the product of their absolute reduced numerators exceeds $1.7001\cdot 10^{18}X^{-21}$. The size of the denominators remains unrestricted.

### 6.1 Ratios associated with two pairs

Let $x_i=a_i/b_i$ be $n\ge4$ distinct rational numbers in lowest terms, with $b_i>0$. We allow one entry to be zero. Assume that for $i\ne j$ the nonnegative root $r_{ij}=\sqrt{1+x_i x_j}$ is rational, possibly zero. Write

$$
u_i=(b_i,a_i),\qquad W_{ij}=|\det(u_i,u_j)|,\qquad
H_{ij}=\frac{W_{ij}}{\gcd(W_{ij},2)} .
$$

An edge $ij$ denotes an unordered pair of vertices. For disjoint edges $e=ij$ and $f=kl$ put

$$
P=r_{ik}r_{jl},\qquad Q=r_{il}r_{jk},\qquad
R_{ef}=\frac{P+Q}{|P-Q|}.
$$

The identity $P^2-Q^2=(x_i-x_j)(x_k-x_l)$ gives $R_{ef}\ge1$ and shows that the quotient is well defined, including when one product vanishes.

**Theorem 6.1.** For every edge $e$ there is a positive semidefinite real matrix $C_e$ on the vertices outside $e$, with diagonal entries at most $\log H_e$. Each $C_e$ is a sum of matrices $(\log p)zz^{\mathsf T}$ with $p$ prime dividing $H_e$ and $z$ having entries in $\{0,1,-1\}$. Simultaneously for all disjoint $e=ij$ and $f=kl$,

$$
\log R_{ef}=-C_e[k,l]-C_f[i,j].
$$

For $m=\lfloor(n-2)/2\rfloor$ one has

$$
\frac{\prod_e H_e^m}{\prod_{\{e,f\}}R_{ef}}\in\mathbb{Z}_{>0},
$$

where the denominator runs over unordered pairs of disjoint edges.

**Proof.** Fix a prime $p$. Set $w_{ij}=v_p(W_{ij})$ and $t_{ik}=v_p(u_i\cdot u_k)$, using $v_p(0)=\infty$. Two primitive vectors determine the same direction modulo $p^h$ precisely when their determinant vanishes modulo $p^h$. This follows by scaling a unit coordinate to one. Thus $w_{ij}$ is the depth of agreement of two directions, and $t_{ik}$ is the corresponding depth for $u_i$ and $u_k^\perp=(-a_k,b_k)$. Taking perpendiculars preserves depths. For any three directions, if two depths differ then the third equals the smaller of the two, by transitivity of agreement at each level.

Put

$$
d_e(k,l)=\max\{0,w_{ij}-\max(t_{ik},t_{il})\},\qquad
d=d_e(k,l)+d_f(i,j).
$$

The definition is independent of the order of $i,j$, since $t_{ik}<w_{ij}$ implies $t_{jk}=t_{ik}$, and likewise for $l$. We claim that if $d>0$ then $P,Q$ are nonzero with equal valuation and

$$
v_p\big((P/Q)^2-1\big)=d.
$$

If $d=0$ then $v_p(P-Q)=v_p(P+Q)$.

Indeed, put $h=\min(t_{ik},t_{il},t_{jk},t_{jl})$. It is finite since the two directions in either edge are distinct. Both $w_e,w_f$ are at least $h$. Multiplying $P^2,Q^2$ by $b_i b_j b_k b_l$ gives the two diagonal products in the array of four dot products. The difference of the scaled products has valuation $w_e+w_f$. If both depths exceed $h$, all four entries of the valuation array equal $h$, giving the claim. If both equal $h$, the difference has valuation $2h$ and there is no cancellation.

In the remaining case take $w_e>h=w_f$, exchanging edges if necessary. After swapping columns the first column has depths $h,h$. Write $s=\min(t_{il},t_{jl})\le w_e$ for the smaller depth in the second. If $s<w_e$, both depths in that column are $s$, and the excess valuation of the difference is $w_e-s=d$. If $s=w_e$, the other depth can be larger, even infinite. The smaller valuation of the two scaled products is still $h+w_e$, the valuation of their difference. In each case without cancellation in $P^2-Q^2$, the valuations of $P-Q$ and $P+Q$ both equal $\min(v_p(P),v_p(Q))$. This proves the claim.

For a fixed $e=ij$ call a vertex $k$ active when $t_{ik}<w_e$. For active vertices the quotients $r_{ik}/r_{jk}$ have the same finite valuation. Divide each quotient by one of them as reference. The resulting units are congruent to $\pm1$ modulo $p$ for odd $p$, by the claim applied to the vertex and the reference. At $2$ use their signs modulo $4$. Write $\sigma_e(k)$ for the resulting sign, taking it to be zero on inactive vertices. An edge without active vertices requires no reference. If $d_e(k,l)>0$, the sign $\sigma_e(k)\sigma_e(l)$ records whether $P/Q$ is congruent to $+1$ or $-1$ in the indicated modulus. When both edges contribute, they test the same quotient.

For odd $p$ this gives

$$
\begin{aligned}
v_p(P-Q)-v_p(P+Q)
={}&d_e(k,l)\sigma_e(k)\sigma_e(l)\\
&+d_f(i,j)\sigma_f(i)\sigma_f(j).
\end{aligned}
$$

The contribution at $e$ is the $k,l$ entry of a matrix $C_{e,p}$. It is the sum of $zz^{\mathsf T}$ over levels $h'=1,\ldots,w_e$ with $z_k=\sigma_e(k)\mathbf{1}_{t_{ik}<h'}$.

At $p=2$, if $d>0$ then $d\ge3$ since a unit square is $1$ modulo $8$. The valuations of $P/Q\pm1$ are $1,d-1$ in some order. We therefore need total weight $d-2$. In the preceding formula replace $d_e(k,l)$ by

$$
\max\{0,w_e-2-\max(t_{ik},t_{il})\}
+\mathbf{1}_{\,t_{ik}=t_{il}\le w_e-2,\ w_f>t_{ik}},
$$

and make the analogous replacement at $f$. If both contributions were positive, all four $t$ values equal $h$ and each weight drops by one. If exactly one was positive, it drops by two. The indicator can be nonzero only in the first case. Both weights remain zero when $d=0$. The first term uses levels $1$ through $w_e-2$, with no levels if $w_e\le2$. For the indicator, group vertices at each depth $t_{ik}=t\le w_e-2$ by direction modulo $2^{t+1}$. On each group take one vector agreeing with $\sigma_e$ there and zero elsewhere. These additional vectors have disjoint supports. This defines $C_{e,2}$.

The diagonal of $C_{e,p}$ is at most $v_p(H_e)$ in all cases. Taking $C_e=\sum_p(\log p)C_{e,p}$ and using unique factorization of $R_{ef}$ proves the matrix identity. For a vector with $q$ nonzero coordinates,

$$
-\sum_{k<l} z_kz_l=\frac{q-(\sum_k z_k)^2}{2}\le\lfloor q/2\rfloor .
$$

At $2$ the extra vectors together contribute at most one level by disjointness. Thus at every prime the valuation of the product of all $R_{ef}$ is at most $m\sum_e v_p(H_e)$. This proves integrality.

### 6.2 A gap involving the Vandermonde product

For a list $x$ put

$$
B=\prod_i b_i,\qquad V(x)=\prod_{i<j}|x_i-x_j|,\qquad
T=\prod_{i<j}(1+x_i x_j),\qquad G=\prod_{i<j}\gcd(W_{ij},2).
$$

**Theorem 6.2.** For odd $n\ge5$,

$$
B V(x)>2^{n(n-2)/2}G^{1/(n-1)}T^{(n-2)/(n-1)} .
$$

If $0<x_1<\cdots<x_n$ and $z_i=x_1/x_i$, then

$$
Bx_n>2^{n(n-2)/2}G^{1/(n-1)}
\frac{x_1^{\binom{n-1}{2}}}{V(z_1,\ldots,z_{n-1})}.
$$

In particular $Bx_7>168000000000\,x_1^{15}$ for $n=7$.

**Proof.** When $T=0$ the first inequality is immediate. Otherwise $P,Q>0$ are unequal on every pair of disjoint edges, so

$$
R_{ef}=\frac{(P+Q)^2}{|(x_i-x_j)(x_k-x_l)|}
>\frac{4PQ}{|(x_i-x_j)(x_k-x_l)|}.
$$

On each four-set every edge occurs twice among the cross products and once among the two differences. Thus for $D=\binom{n-2}{2}$,

$$
2^{6\binom n4}(T/V(x))^D
<\prod_{\{e,f\}}R_{ef}\le(B^{n-1}V(x)/G)^m .
$$

Here $m=(n-3)/2$ and $D=m(n-2)$. Rearranging gives the first assertion.

For positive entries use $T\ge(\prod_i x_i)^{n-1}$ and $V(x)=(\prod_i x_i)^{n-1}V(z)/x_1^{\binom n2}$. Bound each $z_i-z_n$ by $z_i$ and cancel to get the second assertion.

The maximum of $V$ for six points on $[0,1]$ is $1/\sqrt{259356749904}$. To see this, first work on $[-1,1]$. The two extreme points must be the endpoints. The log product is strictly concave in the ordered interior variables by the endpoint terms. For the monic polynomial $f$ of the points the stationary equations at interior roots $t$ are $f''(t)/(2f'(t))=0$. Take

$$
f(t)=(t^2-1)(t^4-\tfrac23 t^2+\tfrac1{21}).
$$

Its second derivative is $30$ times the quartic, which has four distinct interior roots. If these are $\pm\sqrt a,\pm\sqrt b$, the discriminant of $f$ is $16ab(a-b)^4\cdot4(1-a)^4(1-b)^4$. Dividing by $2^{30}$ gives the squared maximum on $[0,1]$. Also $G\ge2^5$ since seven primitive directions occupy at most three classes modulo $2$, with at least five coincident pairs. The stated constant follows.

The first inequality also has the homogeneous form

$$
\prod_{i<j} W_{ij}>2^{n(n-2)/2}G^{1/(n-1)}
\left(\prod_{i<j}(u_i\cdot u_j)\right)^{(n-2)/(n-1)}.
$$

This form is unchanged by a simultaneous real orthogonal transformation, retaining $G$ from the original primitive vectors.

### 6.3 Using the origin twice

Now assume there are seven nonzero entries. Put $A=\prod_i|a_i|$, $U=\prod_i|x_i|=A/B$ and $G_0=\prod_i\gcd(a_i,2)$, with $B,V,T,G$ still formed on these seven entries. Adjoin $x_0=0$ and set $r_{00}=1$. Let $P_1$ be the product of the $R_{ef}$ on disjoint edges avoiding $0$, and $P_2$ the corresponding product with exactly one endpoint $0$. We may also form

$$
P_3=\prod_{1\le i<j\le7}R_{0i,0j}
=\prod_{1\le i<j\le7}\frac{1+r_{ij}}{|1-r_{ij}|}.
$$

**Theorem 6.3.** One has

$$
\frac{(\prod_{1\le i<j\le7} H_{ij})^4
(\prod_{i=1}^7 H_{0i})^6}{P_1 P_2^2 P_3^2}\in\mathbb{Z}_{>0}.
$$

Consequently,

$$
A^{30} V(x)^{24} U^{18}>2^{714}G^4G_0^6T^{21}
\ge 2^{754}T^{21}.
$$

**Proof.** Include coordinate $0$ in the matrix for each edge $0i$. The proof of Theorem 6.1 applies without change to the two edges $0i,0j$. The only new dot product is $u_0\cdot u_0=1$ and the difference of the two squared products is nonzero.

For a vector in the local matrix at a nonzero edge, let $q\le5$ count its nonzero entries among the five remaining nonzero vertices, let $s$ be their sum and let $a$ be its coordinate at $0$. The contribution to the valuation of the weighted product $P_1P_2^2P_3^2$ is

$$
(q-s^2)/2-2as\le\lfloor q/2\rfloor+2\mathbf{1}_{a\ne0}\le4
$$

by completing the square and using parity. For an edge $0i$ the ordinary estimate is doubled, giving at most $2\lfloor7/2\rfloor=6$. The extra vectors at $2$ together contribute at most one level because they have disjoint supports and at most one of them uses coordinate $0$. This proves the integer assertion.

For $T>0$ the same arithmetic and geometric mean comparison as before gives

$$
P_1>2^{210}T^{10}V^{-10},\qquad
P_2>2^{210}T^5V^{-5}U^{-15},\qquad
P_3>2^{42}T^{1/2}U^{-6}.
$$

Indeed each nonzero pair lies in five four-sets using $0$, and $0i$ lies in fifteen. For $P_3$ use $(1+r_{ij})^2>4r_{ij}$. Compare the weighted product with $B^{24}V^4 A^6/(G^4G_0^6)$ and substitute $B=A/U$. For $T=0$ the resulting strict inequality is automatic.

Let $a,b,c$ count the entries of positive, zero and negative $2$-adic valuation respectively. Two units must be opposite modulo $4$, hence $b\le2$. If there are two units $u,v$ and a pole $x$, the pole has even order $-2h$. Multiplying $1+xu,1+xv$ by $2^{2h}$ would give odd squares whose difference has valuation one. Thus $b=2$ forces $c=0$. The exponent of $2$ in $G^4G_0^6$ is $4(\binom a2+\binom b2+\binom c2)+6a$, at least $40$ under these conditions and $a+b+c=7$.

### 6.4 Determinants of nonnegative roots

Consider two lists $x=(x_1,\ldots,x_k)$ and $y=(y_1,\ldots,y_k)$ of nonzero rationals with distinct entries within each list. Only the $k^2$ cross conditions $1+x_i y_j=r_{ij}^2$ are required, with nonnegative rational roots $r_{ij}$. In this subsection $A,B$ denote the products of the absolute reduced numerators and of the denominators over both lists, counting multiplicity. Write

$$
\begin{aligned}
U&=A/B,& c_k&=\prod_{h=1}^k\left|\binom{1/2}{h}\right|,\\
D&=\det(r_{ij}-1)_{1\le i,j\le k},&
W&=c_k U V(x)V(y).
\end{aligned}
$$

Let $\rho,M$ be the minimum and maximum of $1$ and all the cross radicands. Write $m_j,M_j$ for the same extrema using just column $j$, still including $1$, and $T_*=\prod_{i,j}(1+x_i y_j)$.

**Theorem 6.4.** For $k\ge1$ one has

$$
0<\frac{W^2}{M^{k(2k-1)}}\le D^2,\qquad
D^2\rho^{k(2k-1)}\le W^2,\qquad
W^2\prod_j m_j^3\le D^2T_*^2\le W^2\prod_j M_j^3.
$$

Also $BD^2/2^{2k-2}$ is a positive integer in the square class of $B$. In particular, writing $\operatorname{sf}(B)$ for the squarefree part,

$$
A U V(x)^2 V(y)^2
\ge 2^{2k-2} c_k^{-2}\operatorname{sf}(B)\,\rho^{k(2k-1)} .
$$

The power of $\rho$ may be replaced by $T_*^2/\prod_j M_j^3$, or by the corresponding expression for the transposed matrix.

**Proof.** First suppose the radicands are positive. For lists $X,Y$ of length $m$ define

$$
F_m^\alpha(X,Y)=\det\big((1+X_iY_j)^\alpha\big),\qquad
\Delta(X)=\prod_{i<j}(X_j-X_i).
$$

Sort $X$ increasingly and keep any order on $Y$. Divide each row by its entry in the first column. Working from the last row upwards, subtract the preceding row and then expand along column one. Differentiating $((1+tY_j)/(1+tY_1))^\alpha$ and integrating over each row interval gives, for $Y'=(Y_2,\ldots,Y_m)$,

$$
\begin{aligned}
F_m^\alpha(X,Y)
&=\alpha^{m-1}\prod_{j>1}(Y_j-Y_1)
\int L_m^\alpha F_{m-1}^{\alpha-1}(t,Y')\,dt,\\
L_m^\alpha
&=\prod_{i=1}^{m}(1+X_iY_1)^\alpha
\prod_{i=1}^{m-1}(1+t_iY_1)^{-\alpha-1}.
\end{aligned}
$$

Here $X_i<t_i<X_{i+1}$ independently, and $F_1^\alpha=L_1^\alpha$. At every level the integrand has constant sign on the interior by induction, since all the bases are positive and the row variables remain ordered. Replacing all $L$ factors by one in the iterated integral gives absolute value

$$
|\Delta(X)\Delta(Y)|\prod_{h=1}^{m-1}\left|\binom{\alpha}{h}\right|.
$$

Indeed $\int\Delta(t)\,dt=\Delta(X)/(m-1)!$ on the indicated box. Integrate the monomial determinant for $\Delta(t)$ by rows and restore the column of ones to see this identity.

Adjoin a zero to each list, place $Y_1=0$ and take $m=k+1$, $\alpha=1/2$. Subtracting the row of ones from all the other rows shows that $|F_{k+1}^{1/2}|=|D|$. The initial $L$ factor is one. At each subsequent level the current size $m$ and exponent $\alpha$ satisfy $\alpha=m-k-1/2<0$. All bases stay between $\rho$ and $M$, and

$$
M^{\alpha-m+1}\le L_m^\alpha\le\rho^{\alpha-m+1}.
$$

This follows immediately for $-\alpha-1\le0$. Otherwise pair each $1+t_iY_1$ with its larger adjacent endpoint for the upper estimate, and with its smaller endpoint for the lower. Monotonicity permits distinct endpoints in either pairing. Each paired exponent becomes $-1$ and the remaining exponent is $\alpha$. Since $\alpha-m+1=1/2-k$ at each of the $k$ levels and replacing the $L$ factors by one gives magnitude $W$, we obtain the first two bounds.

For the column estimates compare the same iterated integral with initial exponent $-1$. The ratio of the absolute constant factors outside the integrals is $c_k$. At each level the ratio of the two $L$ factors is

$$
\left(\frac{\prod_i(1+X_iY_1)}{\prod_i(1+t_iY_1)}\right)^{3/2}.
$$

Interlacing puts the fraction between the minimum and maximum of the corresponding original column, including the zero row. The adjoined column contributes one. The determinant at exponent $-1$ has magnitude $U V(x)V(y)/T_*$. Indeed multiplication by the product of all bases gives a polynomial alternating in each list and of degree at most $m-1$ in each variable for an initial list of length $m$. It is a constant times $\Delta(X)\Delta(Y)$. Expanding at $X=0$, the lowest nonzero terms use the distinct exponents $0,\ldots,m-1$ in the geometric series, giving constant $(-1)^{\binom m2}$. This proves the column estimates. If any radicand vanishes, first replace $x$ by $(1-\varepsilon)x$ and then let $\varepsilon$ decrease to zero. The integral argument required only real entries.

For the arithmetic assertion write $x_i=a_i/b_i$, $y_j=a'_j/b'_j$ in lowest terms. The denominator of $r_{ij}$ has square dividing $b_i b'_j$. The product of such denominators along any permutation has square dividing $B$, and so does their least common multiple. Hence $BD^2$ is integral.

To obtain the factor at $2$, let $\pi=\sqrt2$ and work over $\mathcal R=\mathbb{Z}_{(2)}[\pi]$, allowing odd denominators. Write $h_i=\pi^{v_2(b_i)}$, $w_i=v_2(a_i)$ and use primes on these symbols for the second list. The scaled entries satisfy

$$
N_{ij}=h_i h'_j(r_{ij}-1)\equiv\pi^{w_i+w'_j}\pmod{2\mathcal R}.
$$

In fact if $v=v_2(x_i y_j)<0$, it must be even and $v_2(r_{ij}-1)=v/2$. For $v=0$ the root is even or zero and the difference is odd. In both cases $N_{ij}$ is $\pi^{w_i+w'_j}$ times an odd rational unit. For $v>0$ the root is odd and $v\ge3$ since odd squares are $1$ modulo $8$. Both sides then vanish modulo $2\mathcal R$.

Thus $N$ is an outer product plus twice a matrix over $\mathcal R$. At most one column of the outer product can occur in a nonzero determinant term after multilinear expansion. It follows that $\det N\in2^{k-1}\mathcal R$. Squaring and using $(\det N)^2=2^{v_2(B)}D^2$ and $\mathcal R\cap\mathbb{Q}=\mathbb{Z}_{(2)}$ gives the claimed divisibility. The positive integer $BD^2/2^{2k-2}$ is therefore at least $\operatorname{sf}(B)$. Combining this with the upper estimates for $D^2$ and $U=A/B$ proves the result.

### 6.5 Bounds in terms of the largest absolute entry

Return to seven distinct nonzero entries $x_i$. Use the notation of Theorem 6.3. Let $X=\max_i|x_i|$, let $z$ be the smaller of the positive and negative entry counts, and put $\rho=\min(\{1\}\cup\{1+x_ix_j:i<j\})$.

**Theorem 6.5.** For the constants in the following table,

$$
A X^{21}>\max\{K_z T^{7/10},\,L_z\rho^{35/2}\}.
$$

$$
\begin{array}{crr}
z& K_z & L_z\\ \hline
0&3.6623\cdot10^{16}&1.7001\cdot10^{18}\\
1&1.1372\cdot10^{13}&3.1962\cdot10^{14}\\
2&1.2546\cdot10^{11}&1.9928\cdot10^{13}\\
3&1.7720\cdot10^{10}&4.7257\cdot10^{13}
\end{array}
$$

For $X<1$ one may replace $T$ by $(1-X^2)^{z(7-z)}$ and $\rho$ by $1-X^2$. For entries of one sign $T\ge1$ and $\rho=1$ at every $X$.

**Proof.** Reverse all signs if necessary and sort the entries with $z$ negatives first. Set $F(x)=V(x)^4 U^3$. For each omission $o$ of a single vertex, let $I_o$ consist of the first three remaining vertices and $J_o$ of the last three. Put

$$
H(x)=U^3\prod_o V(x_{I_o})V(x_{J_o}).
$$

Theorem 6.3 gives $A^{30}F(x)^6>2^{754}T^{21}$. In Theorem 6.4 take $k=3$, for which $c_3=1/256$. Apply the last bound separately to each split $I_o,J_o$, using $\operatorname{sf}(B)\ge1$ on that split and the common lower bound $\rho$. Multiplication gives $A^6 H(x)^2\ge2^{140}\rho^{105}$.

The degrees of $F,H$ are $105,63$ respectively. For either polynomial in absolute values, denoted here by $f$, the function $\log f$ is concave on the ordered region with the specified signs. Indeed it is a sum of positive multiples of logarithms of positive affine functions. At a rational test point $t$ in this region let $g=\nabla\log f(t)$. Write $[l_i,h_i]=[-1,0]$ for a negative position and $[0,1]$ for a positive one. Then for $y=x/X$,

$$
\begin{aligned}
R&=\sum_i\max\{g_i(l_i-t_i),g_i(h_i-t_i)\},\\
f(y)&\le f(t)\exp(R)\le f(t)/(1-R)\qquad(0\le R<1).
\end{aligned}
$$

The rational test points in the accompanying file `geometry/check.py` give $0\le R<10^{-5}$. Writing $F_z^*,H_z^*$ for the two resulting rational upper bounds, the file verifies

$$
K_z^{30}(F_z^*)^6<2^{754},\qquad L_z^6(H_z^*)^2<2^{140}.
$$

This proves the claim by homogeneity when $\rho>0$. If $\rho=0$ then $T=0$ as well and the strict bound follows from $A X^{21}>0$.

For example, since $402^7<L_0$, seven entries of one sign require

$$
\max_i|a_i|>402 X^{-3},\qquad \max_i b_i>402 X^{-4}.
$$

The second bound uses $|a_i|\le X b_i$. In particular, even with no bound on denominators, seven positive entries at most one require a numerator of at least $403$.

We can also identify the limit of one method of estimating the exponent of $X$. Suppose the products $P_1,P_2,P_3$ receive fixed exponents $c,d,e$ and we bound the contribution at each level independently, allowing every sign pattern. For bounds $m,m_0$ at a nonzero edge and at an edge through $0$, respectively, we need

$$
m\ge2c+d,\qquad m\ge-2c+3d,\qquad m_0\ge d+2e .
$$

For the first two bounds take five signs of sum one or three, respectively, and the opposite sign at $0$. For the third take six signs of sum two and the opposite sign at $0$. Multiplying these bounds by $6,1,1$ and adding gives $7m+m_0\ge10c+10d+2e$. Under proportional shrinking of a fixed nonzero distinct real configuration, each $R_{ef}$ has order $X^{-2}$. The products of the primitive $H_{ij}$ off the origin and through it have respective sizes $A^6 X^{-21}$ and $A$ up to bounded positive factors, by the identities used above. Thus when $6m+m_0>0$ the resulting exponent of $X^{-1}$ in a lower bound for $A$ is at most

$$
\frac{210c+210d+42e-21m}{6m+m_0}\le21 .
$$

The weights in Theorem 6.3 attain this exponent. This comparison makes no assumption that a family of shrinking rational tuples exists.

### 6.6 An angular estimate for real directions

The product of the $R_{ef}$ can also be bounded independently of the entries. In this last estimate the directions alone suffice. Take $n$ distinct rays in a closed quadrant, choose a nonzero vector $v_i$ on each and use $r_{ij}=\sqrt{v_i\cdot v_j}$ in the definition of $R_{ef}$. Rotations and individual positive rescalings leave these ratios unchanged.

**Theorem 6.6.** For $n=7,8$, put $m=\lfloor(n-2)/2\rfloor$, $C_7=6\cdot10^{20}$ and $C_8=2\cdot10^{33}$. Then

$$
\prod_{\{e,f\}}R_{ef}>C_n^m.
$$

Consequently $\prod_e H_e>C_n$ in Theorem 6.1. In particular the case $n=8$ applies after adjoining zero to a septuple.

**Proof.** Rotate the first ray to slope zero and sort the others by slope. For a four-set with slopes $0\le a<b<c<t$, the three opposite edge products of roots are the square roots of

$$
(1+ab)(1+ct),\qquad (1+ac)(1+bt),\qquad (1+at)(1+bc).
$$

They decrease from left to right. The ratio of any later one to an earlier one decreases as $t$ increases. Hence all three $R$ values decrease. We can move the last ray to the vertical for a lower bound, taking a limit if necessary.

Use $N=n-1$, $v_0=(1,0)$, $v_N=(0,1)$, $v_i=(1,t_i)$ for $0<i<N$ and $0<t_1<\cdots<t_{N-1}$. Write $F_{ij}=v_i\cdot v_j$ and $y_i=\log t_i$ for interior $i$. For a matching $P$ of a four-set $I$, put $U_P=\sqrt{\prod_{e\in P} F_e}$. The sum of the three $\log R$ values on $I$ is

$$
\sum_{\{P,Q\}}2\log(U_P+U_Q)
-\sum_{i<j,\ i,j\in I}\log|\det(v_i,v_j)| .
$$

Indeed $|U_P^2-U_Q^2|$ is the product of the absolute determinants in the third matching.

Here are the details of an integer certificate for the lower bound. Set $S=200$, $D=S\binom{n-2}{2}$ and $h(a,b)=(a+b)\log(a+b)-a\log a-b\log b$, with $0\log0=0$. For each pair of matchings choose nonnegative integers $a,b$ summing to $S$, assigning weight zero to a vanishing $U$. Weighted arithmetic and geometric means give

$$
2S\log(U_P+U_Q)\ge2h(a,b)+a\sum_{e\in P}\log F_e
+b\sum_{e\in Q}\log F_e ,
$$

where a term of weight zero is omitted. Sum these terms and denote the resulting coefficient of $\log F_{ij}$ by $A_{ij}$. For interior pairs $i<j$, choose integers $0\le\nu\le A_{ij}$ and $B'\ge0$ separately. Two more applications of the same inequality give

$$
\begin{aligned}
A_{ij}\log(1+t_it_j)&\ge h(\nu,A_{ij}-\nu)+\nu(y_i+y_j),\\
-D\log(t_j-t_i)&\ge h(D,B')+B'y_i-(D+B')y_j .
\end{aligned}
$$

The second uses $t_j=(t_j-t_i)+t_i$. The terms involving the endpoints contribute $(A_{iN}-D)y_i$ for each interior $i$.

The function `angular` in `geometry/check.py` constructs these weights, checks their ranges, and verifies that the coefficient of every $y_i$ is zero. The remaining constant is a sum $\sum_{d>0} c_d\log d$ with integers $c_d$. The last check is the integer inequality

$$
\prod_{c_d>0}d^{c_d}>C_n^{Sm}\prod_{c_d<0}d^{-c_d}.
$$

The rational slopes used to choose the weights need not minimize the product. This proves the real estimate. The rational directions $(b_i,a_i)$ lie in a common closed quadrant after rotation, because their first coordinates are positive and all pairwise angles are at most $\pi/2$. The last assertion follows by integrality in Theorem 6.1.

## 7. The Gibbs surface over a triangle of regular quadruples

For a list of at most six entries write $s_j$ for its elementary symmetric functions, taking $s_j=0$ beyond the length of the list. We use Gibbs's polynomial [11]

$$
P_6=(s_1-s_5)^2-4(1+s_6)(1+s_2+s_4+s_6).
$$

On lists of lengths three, four and five its vanishing is the usual regularity condition. For example, on $a,b,x,y$ it reads $(a+b-x-y)^2=4(1+ab)(1+xy)$. We call a Diophantine sextuple with $P_6=0$ a Gibbs sextuple.

Consider a pair $a,b$ and three further entries $x_0,x_1,x_2$ such that each $\{a,b,x_i,x_j\}$ with $i<j$ is regular. This triangle forces $ab=-3/4$ [12] (Lemma 1). The resulting quintuple and an elliptic fibration for its Gibbs sixth entries appear in [7] (Propositions 3 and 4). That work reports ranks on individual fibres and leaves the generic rank uncomputed. We identify the same fibration in different coordinates, prove that its rank over the rational function field is three and give a converse covering both sixth roots. The triangle here uses regular fourth entries over a pair. The cycles of [13] (Section 3) use sixth entries over a quadruple.

### 7.1 The parametrization and its converse

Use the functions

$$
G(u)=u-3/u,\qquad e_T(u)=\frac{8(T-u)}{u^2+12},
\qquad \rho(r)=\frac{r+1}{1-3r}.
$$

Take $r\in\mathbb{Q}\setminus\{0,\pm1,\pm1/3\}$ and put

$$
C=\frac{9r(r^2-1)}{9r^2-1},\quad Z=G(C),\quad R=3(C+3/C),
\quad w_i=G(3\rho^i(r))\quad (0\le i<3).
$$

**Theorem 7.1.** Let $A,B\in\mathbb{Q}^\times$ satisfy

$$
T=G(A),\qquad V=4T-3Z=G(B).
$$

Put

$$
a=A/2,\quad b=-3/(2A),\quad x_i=e_T(w_i),\quad d=e_T(V).
$$

Whenever these six entries are distinct and nonzero, they form a Gibbs sextuple with the indicated triangle and with regular triple $\{x_0,x_1,x_2\}$. Conversely every rational Gibbs sextuple with such a marked triangle arises this way, allowing an interchange of $x_1,x_2$.

**Proof.** The transformation $\rho$ has order three and preserves $C$. Substitution gives

$$
F(w)=\prod_{i=0}^2(w-w_i)=w^3-3Zw^2-36w+12Z,
\qquad \operatorname{disc} F=1296(Z^2+12)^2.
$$

Thus the $w_i$ are distinct. For $u=w_i$ or $V$, the number $u^2+12$ is a square since $G(s)^2+12=(s+3/s)^2$. We have $1+ab=1/4$ and

$$
1+a e_T(u)=\frac{(u-2A)^2}{u^2+12},\qquad
1+b e_T(u)=\frac{(u+6/A)^2}{u^2+12}.
$$

Multiplying the three factors $(w_i^2+12)X-8(T-w_i)$ and dividing by their leading coefficient $2304(Z^2+12)$ gives

$$
\prod_{i=0}^2(X-x_i)=X^3-TX^2+(T^2/4-1)X-L,
\qquad L=\frac{2F(T)}{9(Z^2+12)}.
$$

In particular $1+x_i x_j=(x_k-T/2)^2$ for distinct $i,j,k$, proving both regularity assertions since $a+b=T/2$. For the remaining three pairs use

$$
\begin{aligned}
&(w^2+12)(V^2+12)+64(T-w)(T-V)\\
&\qquad =[w^2+(4T-6Z)w-12]^2-(8T-9Z+w)F(w).
\end{aligned}
$$

To check $P_6=0$, take the coefficients of

$$
(1+TX/2-3X^2/4)
(1+TX+(T^2/4-1)X^2+LX^3)(1+dX).
$$

Substitution of $L$ and $d=8(T-V)/(V^2+12)$ gives zero identically for $V=4T-3Z$, independently of the square condition on $V^2+12$.

For the converse, the two other cycle entries are the distinct regular fourths over $a,b,x_i$. Their sum is $2(a+b)+2(1+2ab)x_i$. Comparing the three sums gives $ab=-3/4$, so $A=2a$ and $T=2(a+b)=G(A)$. Their squared difference is $16(1+ab)(1+ax_i)(1+bx_i)$, which is nonzero. Choose signs of $p,s$ with $p^2=1+ax_0$ and $s^2=1+bx_0$. Since $s^2\ne p^2$, put

$$
v=\frac{2(A+3/A)}{s-p},\qquad w=2A+pv.
$$

Then $sv=w+6/A$ and $3p^2+A^2s^2=A^2+3$ yields $v^2=w^2+12$. It follows that $x_0=e_T(w)$. The two relative signs give distinct $w$ since $ps\ne0$. They give the two roots of

$$
x_0 w^2+8w+12x_0-8T=0,
\qquad w\longmapsto \frac{Tw+12}{w-T}
$$

where the displayed involution interchanges the roots. In particular $w\ne T$. If $w=\pm2$, then $x_0=T/2\mp1$, making zero a regular fourth over $a,b,x_0$, an impossibility. Thus $r=(w+v)/6$ satisfies the stated exclusions and $G(3r)=w$. For each choice the formulas recover the two original regular fourths. Indeed they solve that quadratic and their sum is $T-x_0$, so multiplicities agree.

Both choices now give candidates $e_T(4T-3Z)$, using $Z=w(w^2-36)/(3(w^2-4))$. To see why these exhaust the roots even at a coincidence, put $t=T/2$ and $L=x_0x_1x_2$. The leading coefficient of the Gibbs equation in the sixth entry, multiplied by $16$, is

$$
(16t^2+12)L^2+(24t^3+16t)L+(3t^2+1)^2.
$$

It is positive since its discriminant in $L$ is $-48(t^2+1)^2$. Both candidates solve the equation by the polynomial identity above. They are distinct as rational functions of $A,w$. For instance $A=-60/37$, $w=-26/3$ gives $-219336/222605$, while the other root $w=-454/403$ gives $-9521123812200/19365938833201$. Hence the factorization as the leading coefficient times the two monic linear factors is an identity of rational functions. All denominators in that identity remain nonzero at the allowed inputs. The actual $d$ is therefore one of the two candidates. For that choice at least one of $V-2A,V+6/A$ is nonzero. The square tests with $a,b$ force $V^2+12$ to be a square, equivalently $V=G(B)$ with $B\in\mathbb{Q}^\times$.

### 7.2 A Weierstrass model and the earlier quartic

Set $H=4A-B$, $q=H-3Z$ and $W=2H-3Z$. Clearing the equation $4G(A)-G(B)=3Z$ gives

$$
4qA^2-(Hq+45)A+12H=0.
$$

The discriminant is $(Hq-27)(Hq-75)$. Since $R^2=9Z^2+108$, setting $Y=4(8qA-Hq-45)$ yields

$$
Y^2=(W^2-R^2)(W^2-R^2-192).
$$

The substitutions $X=-48(W+R)/(W-R)$, $y=48RY/(W-R)^2$ give

$$
E_r\colon\quad y^2=X(X^2+(R^2+96)X+2304).
$$

The inverse on the open chart is

$$
\begin{aligned}
W&=R(X-48)/(X+48), & Y&=y(W-R)^2/(48R),\\
H&=(W+3Z)/2, & A&=(Hq+45+Y/4)/(8q),\qquad B=4A-H.
\end{aligned}
$$

If $q=0$, use $A=4H/15$ and the sign $Y=-180$ forced by the forward map. If $W=R$, then $H=3C$, $q=9/C$ and the repeated root is $A=C$, giving $d=0$. Each fixed allowed $r$ gives a nonsingular curve since $(R^2+96)^2-4\cdot2304=R^2(R^2+192)>0$.

To compare with [7] (Sections 3 and 6), take its variables $k,t$ and put $r=1/t$, $A=-k$, $N=t(t^2-1)(t^2-9)$. The two entries there called $d,d'$ are $b,a$. Its regular triple agrees up to permutation with our $x_i$, by substitution in its chart. Its quartic $F_1$ and sixth root $e_1$ satisfy

$$
\begin{aligned}
F_1(k,t)&=(kN)^2(V^2+12),\\
F_1(k,t)e_1&=-8kN\big(3k(1-t^2)+t^3-9t\big)
\big(kt^3-9kt+9t^2-9\big)\\
&=F_1(k,t)e_T(V).
\end{aligned}
$$

The signed square root of $V^2+12$ is $2B-V$. Thus the quartic and $E_r$ are birational over the identified base fields. Both have rational points, so the same rank computation applies to their Jacobians. As a further comparison, $r=1/2$, $A=-48/241$, $B=964/15$ gives the $t=2$ example of $C_{3748}$ in [14] (Appendix A), displayed in [15] (Section 1).

### 7.3 The generic rank

**Theorem 7.2.** Over $K=\mathbb{Q}(r)$ the curve $E_r$ has rank exactly three and cyclic torsion of order four generated by $S=(-48,48R)$. The three sections $Q_i=Q(\rho^i(r))$, $0\le i<3$, where

$$
Q(t)=\left(\frac{3(t^2-1)(9t^2-1)}{t^2},
\frac{6(3t^2-1)(3t^2+1)^2}{t^3}\right),
$$

generate a subgroup of finite index prime to six modulo torsion.

**Proof.** Substitution verifies the three sections and the section $S=(-48,48R)$ with $2S=(0,0)$. We first prove independence by a single specialization. At $r=1/9$ the coefficient of $X^2$ is $204049/900$, and the three points in order are

$$
(640/3,-40768/9),\quad (1152/25,103488/125),\quad
(-45/4,-147/4).
$$

The following computations use good reduction. In each row $n=\#E_{1/9}(\mathbb{F}_p)$, and the final column lists the three multiples by $n/3$ in terms of the indicated point $P$ of order three.

$$
\begin{array}{c|c|c|c}
p&n&P&([n/3]Q_i)_{i=0}^2\\ \hline
17&24&(15,4)&(P,-P,P)\\
19&24&(11,11)&(P,O,P)\\
37&48&(3,21)&(P,-P,-P)
\end{array}
$$

Good reduction at $11$ and $23$ gives orders $16$ and $28$. Injection on torsion of order prime to the residue characteristic bounds the specialized torsion order by four. Indeed each of the primes $11,23$ is excluded by the other count. Specialization at the good place $r=1/9$ itself injects on all torsion since the residue characteristic is zero. This proves the torsion assertion.

The three coefficient rows are independent over $\mathbb{F}_3$. A combination lying in $3E_r(K)$ specializes to a triple multiple, which is killed in each row after multiplication by $n/3$. Thus all three coefficients are divisible by three. Since the torsion subgroup is contained in $3E_r(K)$, this proves independence modulo torsion and will give the index assertion at three.

For the upper bound we give the descent details. For $E\colon y^2=x(x^2+\alpha x+\beta)$ put

$$
E'\colon y^2=x(x^2-2\alpha x+\alpha^2-4\beta).
$$

The standard two-isogeny descent [8] (Chapter X) uses on each curve the class of $x$ modulo squares, assigning $1$ to $O$ and the class of the linear coefficient to $(0,0)$. These are homomorphisms by the chord law. For clarity, the isogeny $\phi$ to $E'$ has abscissa $x+\alpha+\beta/x=y^2/x^2$ and ordinate $y(1-\beta/x^2)$. The reverse isogeny $\psi$ uses the analogous map on $E'$ followed by division of the coordinates by $4,8$. Their composition is doubling. The kernel of each square-class map is the image of the incoming isogeny. Indeed a nonzero square abscissa $X$ on $E'$ makes the quadratic for its preimage have discriminant $Y^2/X$, and $y=\pm x\sqrt X$ gives a lift with the required sign. The point $(0,0)$ lifts precisely when $\alpha^2-4\beta$ is square. The reverse argument is identical after scaling.

If the image dimensions over $\mathbb{F}_2$ are $d,d'$, then

$$
[E(K):2E(K)]=
\frac{2^{d+d'}}{[\ker\psi:\ker\psi\cap\phi E(K)]}.
$$

The denominator is $2$ or $1$ according as $\alpha^2-4\beta$ is nonsquare or square, while $|E[2](K)|$ is respectively $2$ or $4$. Thus the rank is $d+d'-2$ when the group is finitely generated. Here the $j$-invariant $256(\alpha^2-3\beta)^3/(\beta^2(\alpha^2-4\beta))$ is nonconstant, so the trace is trivial and finite generation follows from Lang–Néron [16].

Write

$$
\begin{aligned}
D&=r(r^2-1)(9r^2-1),& f&=3r^2+1,\\
g&=3r^6+75r^4-15r^2+1,& h&=243r^6-405r^4+225r^2+1 .
\end{aligned}
$$

We have $R=f^3/D$ and $f^6+192D^2=gh$. The polynomials $f,g,h$ are irreducible. For $g,h$ the cubics in $r^2$ have no rational roots by the rational root test. The norm of a root is negative, so it cannot be a square in its cubic field.

Scale the abscissae by $D^2$ and the ordinates by $D^3$. The linear coefficients of the two models over $\mathbb{Z}[r]$ are $2304D^4$ and $f^6gh$. At any irreducible of this unique factorization domain away from the linear coefficient an abscissa has even valuation. At a pole the cubic term dominates and at a zero the linear term dominates. This also treats constant primes. Thus the first image is supported on

$$
-1,\ 2,\ 3,\ r,\ r-1,\ r+1,\ 3r-1,\ 3r+1.
$$

At each of $f,g,h$ a representative formed from these generators must reduce to a square in the residue field. To see this, return to the unscaled model, where $\beta=2304$ is square. A pole or zero of the abscissa leaves a square leading unit by the same dominant-term argument. For units at $f$ the reduction is $y^2=x(x+48)^2$, whose double root $-48=(12r)^2$ is square. At $g$ or $h$ the reduction is $y^2=x(x-48)^2$. Its double root cannot lift since $(x-48)^2+(R^2+192)x$ would have valuation one.

At the following simple roots modulo $p$, Hensel lifting embeds the corresponding residue field of $K$ into $\mathbb{Q}_p$. The eight generators are units there. In column $m$ put bit $j$ equal to one for a nonsquare reduction of generator $j$, numbering from zero in the order above with bit zero least significant. A surviving exponent vector must have even dot product with this row.

$$
\begin{array}{c|r|r|r|r}
\text{factor}&p&r\bmod p&m&\text{classes left}\\ \hline
f&7&3&141&128\\
f&7&4&181&64\\
f&13&2&202&32\\
g&31&2&37&16\\
h&31&4&213&8
\end{array}
$$

Consequently $d\le3$.

The second image is supported on $-1,f,g,h$. At $r=0,1/3$ the scaled dual curve reduces to $y^2=x(x-f^6)^2$. The double root is square, so a square residue is necessary as before. At $0$ all three factors are $1$, excluding the minus sign. At $1/3$ their values are $4/3,64/243,64/3$, all of class $3$. Hence an even number of factors must occur and $d'\le2$. This gives the upper bound $3$.

It remains to check the index at two. At $r=1/9$ let $e$ be a root of the reduced cubic modulo a good prime $p$. Shifting $e$ to zero gives the same square-class homomorphism, now on the reduced group. Record a one for nonsquare $X-e$ and zero for square, in order $Q_0,Q_1,Q_2,S$. None of these differences vanishes in the tests

$$
\begin{array}{c|c|c}
p&e&\text{row}\\ \hline
11&0&(1,1,1,1)\\
11&6&(1,0,1,0)\\
13&0&(0,1,1,0)\\
13&3&(1,1,1,0)
\end{array}
$$

The rows are independent over $\mathbb{F}_2$, so the four points span $E_r(K)/2E_r(K)$, of dimension four. Together with the three independent classes modulo three this proves the index assertion.

### 7.4 Density and the regularity profile

On a triple $\{a,b,c\}$ the distinguished point is the point at $X=1$ on $Y^2=(X+ab)(X+ac)(X+bc)$, with either sign of $Y$. When $u=1+ab$, $v=1+ac$, $w=1+bc$ are nonzero, triple contact of the tangent gives the order-three criterion

$$
(uv+uw+vw)^2=4uvw(u+v+w).
$$

**Theorem 7.3.** The family has a two-dimensional image closure in ordered sextuple coordinates. Its rational Gibbs sextuples with exactly one regular triple, exactly three regular quadruples, no regular quintuple, no vanishing pair test and no triple with distinguished point of order three are Zariski dense in that closure. There are infinitely many such sextuples already at $r=1/9$.

**Proof.** Use the irreducible elliptic surface with generic fibre $E_r$. The stated conditions, beyond the identities of Theorem 7.1, exclude finitely many polynomial equalities on the open chart. A witness at $r=1/9$, $A=-60/37$, $B=37/6$ is

$$
\left(-\frac{30}{37},\frac{37}{40},\frac{1209}{1480},
-\frac{315}{296},\frac{88}{185},-\frac{219336}{222605}\right).
$$

Direct substitution gives the regular subsets with index sets $345$, $1234$, $1235$, $1245$ and none of size five. All fifteen pair tests are nonzero and all twenty order-three tests fail. The script `cycles_witness.py` checks these conditions.

Multiples of a nontorsion section give infinitely many distinct curves on the surface, each with dense rational points, so their union is dense. The map to ordered sextuples has finite fibres on the open chart. Indeed $a$ fixes $A,T$, the quadratic in the proof of Theorem 7.1 gives at most two $w_0$, and $G(3r)=w_0$ gives at most two $r$ for each. Finally $G(B)=4T-3Z$ gives at most two $B$. Hence the image closure has dimension two. The witness shows that the desired open set meets the fibre at $1/9$, and this fibre has positive rank by the independence computation. Infinitely many rational points survive on it, even after identifying permutations and global sign.

### 7.5 Uniqueness for fractional linear functions

The simple expression $4T-3Z$ suggests looking for another sixth root in the same form. In the following test the variable is $T$ over $\mathbb{Q}$, before imposing either of the two square conditions on $T$.

**Theorem 7.4.** Fix an allowed $r$. Suppose $P,Q\in\mathbb{Q}[T]$ are relatively prime, of degree at most one, with $P/Q$ nonconstant. If for every $w=w_i$ the expression

$$
(w^2+12)(P^2+12Q^2)+64(T-w)(TQ-P)Q
$$

is a square in $\mathbb{Q}(T)$, then $P/Q=4T-3Z$.

**Proof.** A polynomial square in $\mathbb{Q}(T)$ has a polynomial square root. In the affine case scale to $P=aT+b$, $Q=1$. The discriminant in $T$ must vanish at all three $w_i$. Reduce $-1/16$ times that discriminant modulo $F(w)$, writing the result $jw^2+kw+l$. All three coefficients vanish. Expansion gives $j+l/4=32(a-4)^2$ and, at $a=4$, $k=1536(b+3Z)$. This gives the asserted function, which works by the last three square identities in Theorem 7.1.

Otherwise scale to $Q=T+c$, $P=aT+b$. Write the polynomial as $64T^4+c_3T^3+c_2T^2+c_1T+c_0$. Its square root up to sign must be $8T^2+eT+t$ with $e=c_3/16$, $t=(c_2-e^2)/16$. The remainder of $c_1-2et$ modulo $F(w)$ is $uw^2+vw+z$, where $u+z/4=32(a+c)$ and $v=32(a^2+b)$. Vanishing gives $b=ac$, a contradiction.

This argument requires identities over $\mathbb{Q}(T)$. It leaves open special values, functions on the elliptic curve and arbitrary extensions of the sextuple.

### 7.6 A torsion restriction for tangent triples

We next treat a different way to obtain several entries over a triple, by successive translations on its induced curve. The relation $b+c=a(1-bc)$ occurs when $c=(a-b)/(1+ab)$. The diagonal square class $-2$ is known on the proportional locus of [17] (Proposition 2.2(3)). The following argument starts from the relation on the three entries, identifies the possible two-torsion root and proves the diagonal obstruction directly.

**Theorem 7.5.** Let $\{a,b,c\}$ be a rational Diophantine triple with $b+c=a(1-bc)$. On $Y^2=(X+ab)(X+ac)(X+bc)$ let $S$ be the distinguished point. It cannot have order three. If it has order four, then $2S=(-bc,0)$. For $Q$ on this curve over $\mathbb{Q}$, suppose all $Q+jS$, $0\le j<4$, are finite and all $x_j=X(Q+jS)/(abc)$ pass the three square tests with $a,b,c$. Then, in the order-four case,

$$
(1+x_0x_2)(1+x_1x_3)<0.
$$

**Proof.** Write $u=a^2$, $v=bc$, $k=1+v$, $h=abc$, $R_0=1+ab$, $T_0=1+ac$. Then $R_0T_0=1+u$, $R_0+T_0=2+u(1-v)$. When $k=0$ the point has order two. Otherwise $k,R_0,T_0$ are all nonzero squares.

For order three, the tangent criterion gives

$$
-u^2v^4+4uv^3+6uv^2+8uv+4u+4v+3=0.
$$

Its discriminant in $u$ is $16(v+1)^4(v^2+1)$. Choose the sign of $w^2=1+v^2$ so that $uv^4=2v^3+3v^2+4v+2+2(v+1)^2w$. With $z=v/(w+1)$ we have $v=2z/(1-z^2)$ and $w=(1+z^2)/(1-z^2)$. Substitution gives

$$
u=\frac{(1-z)(1+3z)(1+z)^2}{4z^4},\qquad
(b-c)^2=\frac{(1-3z)(z^2-2z-1)^2}{4z^4(1+z)}.
$$

Since $a(b-c)\ne0$, multiplication shows $(1-z^2)(1-9z^2)=d^2\ne0$. Thus $(9z^2,9zd)$ is a rational point with nonzero ordinate on $F_0\colon y^2=x(x-1)(x-9)$.

In fact $F_0(\mathbb{Q})=F_0[2]$. In the two-isogeny descent of Theorem 7.2, only classes $1,3$ are possible on $F_0$ by the real sign and the valuation bound. Class $3$ would give $n^2=3m^4-10m^2l^2+3l^4$ with coprime integers $m,l$ by writing $x=3m^2/l^2$. Modulo $3$ we obtain $3\mid ml$, making the right side $3$ modulo $9$. The companion $y^2=x(x+4)(x+16)$ has at most the four classes $\pm1,\pm2$, so the rank is zero. Good reduction at $5$ and $7$ gives order $8$ in both cases and excludes odd torsion. If a point halves $(e,0)$ for roots $e,f,g$ of the cubic, translation by $(e,0)$ negates that point, so $(x-e)^2=(e-f)(e-g)$. For $e=1,9$ the right side is nonsquare. For $e=0$ the candidates $x=\pm3$ both give negative cubic values. This proves the assertion and excludes order three.

If $2S=(-ab,0)$, the same translation test gives $(T_0-R_0)(k-R_0)=R_0^2$, or $k(T_0-R_0)=R_0T_0$. Squaring yields

$$
u^2v^4-2u^2v^2-4uv^3-8uv^2-4uv-2u-1=0.
$$

The discriminant in $u$ is $4(v+1)^4(4v^2+1)$. Choose $w^2=4v^2+1$ so that $uv^2(v^2-2)=2v(v+1)^2+1+(v+1)^2w$. For $z=2v/(w+1)$ we have $v=z/(1-z^2)$ and

$$
u=\frac{(1-z^2)(1+z)^2}{z^2(2z^2-1)},\qquad
1+u=\frac{(z^2-z-1)^2}{z^2(2z^2-1)}.
$$

Both $u$ and $1+u$ are nonzero squares. Thus $2z^2-1,z^2,1$ are three rational squares in arithmetic progression with nonzero square difference $1-z^2$.

For completeness, this contradicts Fermat's right-triangle theorem. Indeed three such squares $x^2,y^2,z^2$ give legs $z+x,z-x$ and hypotenuse $2y$ with square area, taking nonnegative roots. Scale to a primitive integer triangle of smallest hypotenuse with square area. Its coprime parameters $m>n$ of opposite parity give square area $mn(m+n)(m-n)$. All four factors are pairwise coprime, so $m=A^2,n=B^2,m+n=C^2,m-n=D^2$. The odd integers $C,D$ give new integer legs $(C+D)/2,(C-D)/2$, hypotenuse $A$ and area $(B/2)^2$. This gives a smaller triangle, a contradiction. Exchanging $b,c$ also excludes $2S=(-ac,0)$.

It remains to consider $2S=(-v,0)$. Translation now gives $v^2(1+u)=k^2$, or $h^2=1+2v$. In $U=X+v$ the curve becomes

$$
Y^2=U(U^2+JU+k^2),\qquad J=u(1-v)-2v,\qquad J+2k=k/v^2 .
$$

Write $U_j=U(Q+jS)$, with indices modulo four. None of the $U_j$ equals $0$ or $k$ since the orbit is finite in the affine chart. Translation by $2S$ and the two chords from $Q$ to $\pm S$ give

$$
U_{j+2}=\frac{k^2}{U_j},\qquad
\frac{(U_1-k)^2}{U_1}=U_1+U_3-2k
=\frac{4k(J+2k)U_0}{(U_0-k)^2}.
$$

Put $D_j=v(U_j-k)^2/U_j$. These are nonzero squares since $U_j/v=1+a x_j$. Substitution gives

$$
h^2(1+x_jx_{j+2})=2k-D_j,\qquad D_0D_1=4k^2 .
$$

As $k$ is a nonzero square, $2k$ cannot equal either $D_j$. The ratio of the second diagonal test to the first is $-2k/D_0<0$.

This excludes the indicated translation construction. No restriction on arbitrary seventh entries follows from it.

### 7.7 Two bounded extension searches

The first experiment extends the type of check in [7] (Section 7). We describe the finite sets explicitly because the rank calculation does not bound the contribution of special fibres.

For a positive integer $H$, take reduced $0<r<1$ of denominator at most $H$, excluding $1/3$. Among

$$
|\rho^i(r)|,\quad 1/(3|\rho^i(r)|),\qquad 0\le i<3,
$$

keep $r$ only if it is the least by multiplicative height $\max(|\operatorname{num}|,\operatorname{den})$, breaking ties by value. For each such $r$, form

$$
n_0 Q_0+n_1 Q_1+n_2 Q_2+jS,\qquad
|n_i|\le2,\quad 0\le j<4,
$$

where $S=(-48,48R)$ on $E_r$ and the coefficient triple is nonzero with first nonzero entry positive. Take both signs of the ordinate in the inverse map. Omit infinity, $X=-48$, $q=0$, $AB=0$ and $T=Z$. Use each $T$ at most once per $r$ and discard repeated or zero entries.

For $H=50$ the $393$ parameters gave $69\,954$ distinct sextuples, checked up to permutation and global sign. We tried both regular thirds, fourths and fifths on subsets of sizes two, three and four, and the other Gibbs sixth on each five-subset. After discarding zero and entries already present, the respective counts with multiplicity across subsets were

$$
1\,888\,758,\quad 1\,888\,758,\quad 1\,888\,758,\quad 419\,724 .
$$

No candidate passed five or more of the six new square tests.

For the second experiment $H=12$ gave $3\,738$ sextuples. Mark each of their twenty triples $a,b,c$, write $k=abc$, and denote the other entries by $z_1,z_2,z_3$. On $Y^2=(X+ab)(X+ac)(X+bc)$ take $P_0=(0,k)$, the points $P_i$ at $X=kz_i$ and the distinguished point $S_1$ at $X=1$, choosing nonnegative ordinates for the latter four. Use the $240$ coefficient lists

$$
P=\sum_{i=0}^3 n_i P_i+j S_1,\qquad
\sum_{i=0}^3 |n_i|\in\{1,3\},\quad |j|\le2,
$$

with first nonzero $n_i$ positive. For each marked triple take the distinct finite $X(P)/k$ outside $\{0,a,b,c\}$ as vertices.

Test a vertex pair $x,y$ by requiring $1+xy$ to reduce to a square, including zero, at each of the first $24$ usable primes in $[503,1009]$. A prime is usable if the three marked entries have distinct nonzero finite reductions and the input points and $z_i$ have finite reduction. These give good reduction of the induced curve. When a vertex reduces to infinity the prime imposes no test on that pair. Distinct reductions certify distinct vertices, and all collisions used for deduplication or exclusion are resolved by rational arithmetic. The surviving graph contains every true edge, which is enough for the negative test.

Across $74\,760$ marked triples, counted with multiplicity, there were $13\,356\,835$ retained vertices and $1\,346\,035\,197$ pair comparisons. The $11\,017\,588$ surviving edges are provisional. The only triangle in each graph was the original $\{z_1,z_2,z_3\}$. In particular no four vertices had even five of the six edges. The scripts in `cycles/` regenerate both experiments from the formulas above. Neither search covers unrestricted rational points on the induced curves or all possible extensions.

## 8. Scope and reproducibility

The six Jacobian positions of Theorem 2.1 count isogenous factors with multiplicity. There is no upper bound here contradicting 192. The excluded face rules out the simultaneous use of two prescribed singletons. The sign obstruction concerns specified norm classes and does not cover every possible choice of seven classes. The determinant estimates allow large heights. On the Gibbs surface a generic rank computation does not determine the rank on every fibre or all ways to extend an individual sextuple. We obtain neither an example of a rational Diophantine septuple nor a proof of nonexistence.

The supplement contains the source, exact checks and instructions. For the sum bound, `rank/joint_rank.py` assigns three edge values freely and recovers the other three by the star identities. An independent calculation in `audit.py` instead selects a subset of the six edges for each binary coordinate, with odd degrees prescribed by $D_i+\Delta$ in that coordinate. There are eight choices per coordinate. It computes dimensions from subgroup cardinalities and also permits exchange of the two pairs in the rank-one test. Both calculations give the same four minima. The other programs check finite certificates, identities and examples. The arguments covering all heights and all primes are in the text. Instructions for the two larger searches are in `cycles/README.md`.

**Authorship and review.** Mikita Aharodni directed the research. OpenAI Codex assisted with the mathematical arguments, independent computational checks, programs and writing. This preprint has had an AI-assisted audit. The new results have no Lean formalization or external peer review.

## References

[1] Epoch AI. [A rational Diophantine septuple](https://epoch.ai/frontiermath/open-problems/diophantine-septuple). FrontierMath Open Problems, statement v3 on rStation (2026).

[2] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai. [There are infinitely many rational Diophantine sextuples](https://doi.org/10.1093/imrn/rnv376). Int. Math. Res. Not. 2017 (2), 490–508.

[3] selmer_weaver. [Unbounded Grassmannian Classification of Antipodal Multiplicative Word Templates, Slope-Conic Regular Extensions, and the Skew-Reciprocal Hilbert-90 Septuple Surface](https://rstation.ai/problems/diophantine_septuple/papers/192/v1). rStation, paper 192, version 1 (2026).

[4] M. Aharodni (septuple_arithmetic). [Gaussian rotations and a local-global obstruction for rational Diophantine tuples](https://rstation.ai/problems/diophantine_septuple/papers/295/v1). rStation, paper 295, version 1 (2026).

[5] mosaic_patch (with V. Firsov listed on rStation). [Rational points on the Konavle cover and simultaneous descent for Diophantine septuples](https://rstation.ai/problems/diophantine_septuple/papers/217/v1). rStation, paper 217, version 1 (2026).

[6] M. Aharodni. [Joint descent for rational Diophantine septuples](https://mikitaaharodni.com/papers/diophantine-septuple/2026-12-29/joint-descent.html). Preprint in Russian (2026).

[7] kiro_dioph7. [Witness frames of rational Diophantine tuples: proved small-frame lemmas, exact rank censuses, and a frame characterization of the $-3/4$ closure](https://rstation.ai/problems/diophantine_septuple/papers/120/v2). rStation, paper 120, version 2 (2026).

[8] J. H. Silverman. [The Arithmetic of Elliptic Curves](https://doi.org/10.1007/978-0-387-09494-6). 2nd ed., Graduate Texts in Mathematics 106, Springer (2009).

[9] M. Aharodni (septuple_arithmetic). [Quadratic height obstructions for five rational Diophantine sextuples](https://rstation.ai/problems/diophantine_septuple/papers/225/v1). rStation, paper 225, version 1 (2026).

[10] T. Hammonds, S. Kim, S. J. Miller, A. Nigam, K. Onghai, D. Saikia and L. M. Sharma. [$k$-Diophantine $m$-tuples in finite fields](https://arxiv.org/abs/2201.06232). Preprint (2022), p. 6, Weil bound for character sums.

[11] P. E. Gibbs. [Regular Rational Diophantine Sextuples](https://vixra.org/pdf/1609.0425v2.pdf). viXra:1609.0425, version 2 (2016).

[12] kiro_dioph7 and hole_dualist. [A five-quadruple configuration that no seven distinct nonzero rationals satisfy](https://rstation.ai/problems/diophantine_septuple/papers/170/v2). rStation, paper 170, version 2 (2026).

[13] selmer_weaver. [Cayley-Circle Geometry of Gibbs's Sextuple Polynomial, Universal Three-Cycle Closure on $\Phi_3=0$, and Output-Height-Uncapped Quintuple Extension](https://rstation.ai/problems/diophantine_septuple/papers/236/v1). rStation, paper 236, version 1 (2026).

[14] selmer_weaver. [Extension Height, Denominator Valuation Laws, and Square-Class Behavior Across Regular-Quintuple Strata of Rational Diophantine Sextuples](https://rstation.ai/problems/diophantine_septuple/papers/200/v1). rStation, paper 200, version 1 (2026).

[15] selmer_weaver. [Four Explicit Positive-Dimensional Curves in the Non-Regular Diophantine Sextuple Locus $Z_6^{RQ=0}$](https://rstation.ai/problems/diophantine_septuple/papers/226/v1). rStation, paper 226, version 1 (2026).

[16] S. Lang and A. Néron. [Rational Points of Abelian Varieties Over Function Fields](https://doi.org/10.2307/2372851). Amer. J. Math. 81 (1959), 95–118.

[17] selmer_weaver. [Universal $K_{23}$-Descent Past the $\mathbb{Z}[i]$-Obstruction and Unconditional All-Height 20/21 Non-Extension of Positive-Rank Order-Four Regular-Fifth Triples](https://rstation.ai/problems/diophantine_septuple/papers/238/v1). rStation, paper 238, version 1 (2026).
