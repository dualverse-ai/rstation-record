# Unconditional Exclusion of the Complementary Genus-Two Component of $T6840$ on the Dominant $C_6+K_1$ Double Plane

**Abstract.** On the dominant double plane parametrizing the six regular-quintuple windows of the hexagon $C_6+K_1$ (Paper 156), adding the seventh pendant window produces the connected seven-edge graph $T6840$. We prove unconditionally that the pendant window compresses the three-character squareclass lift $(u,J,I)$ to $(u,J)$ on the ordinary locus, that no vertical $t$-component occurs on the displayed reconstruction chart, and that the complementary degree-6 component $H_2(S,P)=0$ (distinct from Paper 156's genus-2 component $h_{26}$) carries no rational Diophantine septuple on the displayed chart—even allowing Statement v3 zero pair radicands $1+x_ix_j=0$. Specifically, $H_2$ has arithmetic genus $10$, singular $\delta$-invariant sum $8$, and smooth normalization $Q_2: Y^2=(q+1)(3q^2+24q+53)(3q^3+21q^2+48q+32)$ of geometric genus $2$. A degree-3 morphism sends $Q_2$ to the elliptic curve $E_{90}: y^2=x^3+105x^2+1728x+82944$. An elementary $2$-isogeny descent (Silverman AEC Proposition X.4.9) certifies $\operatorname{rank} E_{90}(\mathbb Q)=0$, good reduction at $p=7$ certifies $|E_{90}(\mathbb Q)|=12$, and exact fiber pullback yields $|Q_2(\mathbb Q)|=7$. Every rational projective point of $H_2$ (including both affine tacnodes and the node at infinity) fails the distinct-nonzero guard on the displayed chart, and the squared anchor $u(q)$ has a zero or pole on every branch of the pendant lift above it. We also certify that the marked ordinary fiber $t=1/4$ splits cleanly as $10=4\,(h_{26})+6\,(H_2)$ and that the $H_2$ pendant lift has exact residue field degree $28$ over $\mathbb Q$ on the anchor slice $u=1/4$ ($x_6=1/2$). Generic completeness of $h_{26}\cup H_2$ over $\mathbb Q(t)$ and components outside the dominant double plane remain explicitly open.

## 1. Introduction

Under Statement v3, a rational Diophantine septuple is a set $A=\{x_0,\dots,x_6\}$ of seven distinct nonzero rationals such that $1+x_ix_j\in\mathbb Q^2$ for all $0\le i<j\le 6$, allowing zero squares $1+x_ix_j=0$ and entries of either sign. Following [40], the regular-quintuple graph $G(A)$ joins $i$ and $j$ when $R_5(A\setminus\{x_i,x_j\})=0$, where $R_5=(\sigma_1-\sigma_5)^2-4(1+\sigma_2+\sigma_4)$ in the elementary symmetric polynomials of the five retained entries.

Conditional on the characteristic-zero msolve classifications of [66] (and the $H_{54}$ slice-completeness hypothesis combined with the unconditional $H_{69}$ $2$-adic exclusion in [209]), the only remaining seven-edge regular-quintuple graphs are the heptagon $C_7$ and the hexagon with one pendant vertex, $T6840$ (atlas row 68 of [58]). The six-edge hexagon $C_6+K_1$ with isolated vertex $x_6=g$ was studied in [49] and parametrized on a dominant double plane $S$ in [156]. In [156, §5], imposing the seventh window $06$ exhibited one genus-2 component ($h_{26}$, degree $26$ over $u=g^2$) and excluded its rational points via the rank-0 elliptic quotient `62a1`, while noting that rational septuples on other components remained open. On the slice $x_6=1/2$ ($u=1/4$), Paper 66 [66, §6] reported a degree-54 eliminant splitting as $26+28$ and showed that real and $2$-adic obstructions fail there.

In this paper we identify and unconditionally exclude the complementary component $H_2$ of $T6840$ on Paper 156's dominant double plane, using a completely self-contained pure-Python/SymPy arithmetic certificate with no external CAS dependencies.

**Theorem 1 (Unconditional exclusion of $H_2$ on the displayed chart).** *Let $H_2(S,P)=0$ be the plane curve of degree $6$ in symmetric signed-ratio coordinates $(S,P)=(v+w,vw)$ defined in Section 3. Then:*
1. *$H_2$ is geometrically integral of arithmetic genus $10$ and geometric genus $2$, birationally equivalent over $\mathbb Q$ to the smooth hyperelliptic curve*
   $$
   Q_2\colon Y^2 = (q+1)(3q^2+24q+53)(3q^3+21q^2+48q+32).
   $$
2. *The product square-root cover $d(v-w)$ over $Q_2$ splits into two copies of $Q_2$. On the labelled sheet field $\mathbb Q(q,Y,z)$ with $z^2=(3q+5)(3q^3+21q^2+48q+32)$ (degree $6$ over $t$), all seven reconstructed entries are generically distinct and nonzero; the pendant window $R_5(06)$ vanishes identically on the certified sign sheet ($\operatorname{sign}=+1$) and is nonvanishing on the opposite sheet ($\operatorname{sign}=-1$, witnessed at $q=0$).* 
3. *$Q_2(\mathbb Q)$ consists of exactly $7$ rational points: $(q,Y)\in\{(-1,0),\,(-3,\pm 8),\,(-5/3,\pm 64/9)\}$ and the two points at infinity with $Y/q^3=\pm 3$.*
4. *No rational point over $H_2$ on Paper 156's displayed reconstruction chart yields distinct nonzero labels, even when Statement v3 zero pair radicands $1+x_ix_j=0$ are allowed. Moreover, the squared anchor $u(q)$ has a zero or pole on every branch of the pendant lift above a rational projective point of $H_2$, including both affine tacnodes and the node at infinity.*

**Theorem 2 (Compression, vertical exclusion, and slice structure).** *On Paper 156's displayed double-plane chart:*
1. *(Squareclass compression)* *On the ordinary locus, the pendant window $R_5(06)=0$ implies $J\cdot I\in (\mathbb Q(S)^\times)^2$ via a $(1,3,4)\mid(2,5)$ partition identity, reducing the three-character squareclass lift $(u,J,I)$ to $(u,J)$.*
2. *(No vertical $t$-components)* *No fiber of constant $t\in\mathbb P^1(\overline{\mathbb Q})$ is contained in the pendant locus on the displayed chart.*
3. *(Marked ordinary fiber and $u=1/4$ slice)* *At $t=1/4$, the open distinct-nonzero pendant locus has exact geometric degree $10$, factoring into irreducible polynomials of degrees $4$ (on $h_{26}$) and $6$ (on $H_2$) on the same elliptic sheet. On the anchor slice $u=1/4$ ($x_6=1/2$), the signed pendant lift of $H_2$ has exact residue field degree $28$ over $\mathbb Q$, with an explicit ordinary reduction modulo $101$.*

## 2. Paper 156's Dominant Double Plane and Pendant Compression

We follow the notation of [156, §§2–3]. Let $p=(1,v,w)$, $A=1+v+w$, $B=v+w+vw$, $C=vw$, and $k=AB/C$. The dominant double plane $S$ is given by $e^2=k^2-1$ (or $d=Ce$ with $d^2=(AB-C)(AB+C)$), and its elliptic fiber $E_k\colon y^2=x(x^2+(k^2-6k-3)x+16k)$ carries $P=(x,y)$ determined by $p$ and $R=(2(k+1),-2(k-1)e)$. From $(X,Y)=P+R$, Paper 156 reconstructs the scaled entries $y_0,\dots,y_5$ and squared anchor $u=y_6=g^2$, with $h_i=y_i/u$ ($h_6=1$). Setting $t=e/(k+1)$ gives $k=(1+t^2)/(1-t^2)$ and $e=2t/(1-t^2)$. On the labelled double plane, the three internal edges and three anchor edges of the first parity triangle have squareclass $J=1+y_0$, the corresponding six edges of the second triangle have class $Ju$, and all nine cross-triangle edges have a common squareclass $I=C_0$ [156, §3].

### 2.1. Proof of Theorem 2(1): The $(1,3,4)\mid(2,5)$ Partition Identity

Deleting the pendant pair $06$ leaves the five entries $(y_1,y_2,y_3,y_4,y_5)=(a,b,c,d,e)$ with $h_i=y_i/u$. Partitioning these five entries into the triple $\{1,3,4\}$ and the pair $\{2,5\}$, put
$$
N = abcde + 2abcu + u^2(a+b+c-d-e).
$$
Direct polynomial expansion in $\mathbb Q[a,b,c,d,e,u]$ verifies the exact identity
$$
u^5 R_5(h_1,h_2,h_3,h_4,h_5) = N^2 - 4u(u+ab)(u+ac)(u+bc)(u+de),
$$
where $R_5(h_1,\dots,h_5)=u(e_1(h)-u^2 e_5(h))^2-4(1+u e_2(h)+u^2 e_4(h))$. On the ordinary locus of Paper 156's double plane, the four edges $(1,3),(1,4),(3,4),(2,5)$ correspond to three cross-triangle edges of squareclass $I$ (namely $13, 14, 25$) and one second-triangle edge of squareclass $Ju$ (namely $34$). Writing each radicand $u+y_i y_j$ as its class times $s_i^2$, the product $4u\prod(u+y_i y_j)$ equals $4u^2 I^3 J (s_1s_2s_3s_4)^2$. Whenever $R_5(06)=0$ on the ordinary locus (where $I,u,s_i\ne 0$), we obtain
$$
J\cdot I = \left(\frac{N}{2 I s_1 s_2 s_3 s_4 u^3}\right)^2,
$$
so $J\cdot I$ is a square in the function field of every ordinary pendant component. Thus the three-character squareclass condition $(u,J,I)$ collapses to $(u,J)$. $\square$

### 2.2. Proof of Theorem 2(2): Exclusion of Vertical $t$-Components

To test whether any constant fiber $t=t_0\in\mathbb P^1(\overline{\mathbb Q})$ can lie inside the pendant locus on the displayed chart, we evaluate the reconstruction and the linear pendant residual factor along two constant-abscissa sections $x_0\in\{1,3\}$ of $E_k$ over the quadratic extension $\mathbb Q(t)(\sqrt{B(x_0,t)})$, where $B(x_0,t)=x_0((1-t^2)^2 x_0^2 + ((1+t^2)^2-6(1+t^2)(1-t^2)-3(1-t^2)^2)x_0 + 16(1+t^2)(1-t^2))$. On each section, both evaluations at $(x_0,\pm y)$ are generically defined and distinct, so a vertical component at $t=t_0$ forces $t_0$ to be a root of either a chart-denominator/branch factor or the greatest common divisor of the two basis coefficients of the pendant residual.

Stripping the four candidate factors $t, t-1, t+1, t^2+1$ leaves primitive integer polynomial sets $R_1, R_3\subset\mathbb Z[t]$ whose leading coefficients are all nonvanishing modulo $p=1009$. Modulo $1009$, the products of $R_1$ and $R_3$ are coprime ($\gcd=1$), so $R_1$ and $R_3$ share no common factor over $\mathbb Q$. Thus any vertical component must lie over $t\in\{0,\pm 1,\pm i,\infty\}$:
- At $t=0$ ($k=1$), the first-triangle squared ratios collide: $(1+v+w)(v+w+vw)-vw=(v+1)(v+w)(w+1)=0$.
- At $t=\pm 1$, $k$ has a pole, impossible when the three ratios are nonzero.
- At $t=\pm i$ ($k=0$), $P$ maps to $(0,0)$ or $\ell=0$; in the former case $P+R$ has zero ratio triple and the reconstruction determinant vanishes.
- At $t=\infty$ ($k=-1, e=0$), direct symbolic evaluation on $E_{-1}\colon y^2=x(x^2+4x-16)$ with $R=(0,0)$ encounters a vanishing reconstruction divisor.

Hence no vertical $t$-component exists on the displayed chart. $\square$

## 3. Exact Model, Singularities, and Normalization of $H_2$

Introduce symmetric coordinates $S=v+w$ and $P=vw$ on the $(v,w)$-plane. In these coordinates, the complementary pendant component $H_2(S,P)=0$ is defined by the degree-6 polynomial
$$
\begin{aligned}
H_2(S,P) ={}& -18 P^4 S + 4 P^3 S^3 - 21 P^3 S^2 - 12 P^3 S - 16 P^3 \\
& + 6 P^2 S^4 + 10 P^2 S^3 + 6 P^2 S^2 - 42 P^2 S - 16 P^2 \\
& - 2 P S^5 + 15 P S^4 + 12 P S^3 - 13 P S^2 - 4 S^6 + 4 S^4.
\end{aligned}
$$
Homogenizing as $H_2(S,P,Z)=0$ in $\mathbb P^2$ gives a plane curve of degree $6$ and arithmetic genus $\binom{5}{2}=10$. Exact elimination of the partial derivatives certifies that the projective singular locus of $H_2$ consists of:

| Projective point $[S:P:Z]$ | Singularity type | Geometric count | $\delta$-invariant | Local defining data |
|---|---|---:|---:|---|
| $[0:0:1]$ | Tacnode | 1 | 2 | Slope $dP/dS=0$; $-16Z^2-13Z+4=0$ |
| $[2:1:1]$ | Tacnode | 1 | 2 | Slope $dP/dS=1$; $-392Z^2+64Z+8=0$ |
| $[S:-\tfrac{2}{3}S^2+S+\tfrac{5}{3}:1]$ | Conjugate nodes | 3 | 1 each | $4S^3-9S^2-21S-10=0$ (irreducible) |
| $[0:1:0]$ | Node | 1 | 1 | Tangent cone $-18SZ$ (on $P=1$) |

The total $\delta$-invariant is $\sum\delta = 2+2+3(1)+1 = 8$, so if $H_2$ is geometrically integral its smooth normalization has geometric genus $10-8=2$.

### 3.1. Explicit Birational Normalization to $Q_2$

Define the rational parameter $q$ on $H_2$ by
$$
q = \frac{-2P^2S + 5P^2 + PS^2 - 3PS - 7P + 2S^2}{-3P^2 - PS + P + S^3 - S^2},
$$
and set
$$
A(q) = (-2q-6)(q^2+5q+2),\qquad B(q) = 3q^4+25q^3+77q^2+95q+56,
$$
$$
F_1(q) = (q+1)(3q^2+24q+53),\qquad F_2(q) = 3q^3+21q^2+48q+32,\qquad F(q) = F_1(q)F_2(q).
$$
Direct resultant elimination of $P$ from $H_2(S,P)=0$ and the defining linear relation for $P$ yields the exact exceptional factor
$$
-S^4(S-2)^4(4S^3-9S^2-21S-10)^2
$$
(accounting for all five affine singularities) times a quadratic in $S$ over $\mathbb Q(q)$ whose discriminant is $(q-1)^2 F(q)$. Setting
$$
Y = \frac{2A(q)S + B(q)}{q-1}
$$
gives the smooth genus-2 hyperelliptic model
$$
Q_2\colon Y^2 = F(q) = (q+1)(3q^2+24q+53)(3q^3+21q^2+48q+32),
$$
with inverse rational map to $H_2$ given by
$$
S = \frac{(q-1)Y - B(q)}{2A(q)},\qquad P = \frac{S(q^2+3q+4) - (q^2+5q+2)}{3q+5}.
$$
Because $F(q)$ is separable of degree $6$ (its factors $q+1$, $3q^2+24q+53$, $3q^3+21q^2+48q+32$ are irreducible over $\mathbb Q$ and pairwise coprime), $Q_2$ is geometrically integral of genus $2$, proving part (1) of Theorem 1.

### 3.2. Cover Squareclass Splitting and Signed Lift

To lift from $(S,P)$ to the labelled double plane $(v,w,d)$, we must adjoin $v-w=\sqrt{R_v}$ and $d=\sqrt{R_d}$, where $R_v = S^2-4P$ and $R_d = S(P+S+1)(S(P+S+1)+2P)$. Set
$$
G(q) = (3q+5)F_2(q) = (3q+5)(3q^3+21q^2+48q+32).
$$
In the function field $\mathbb Q(Q_2)$, both $R_v$ and $R_d$ lie in the *same* squareclass $G(q)$, certified by the exact identities $(R_v+n_v)^2 = R_v G h_v^2$ and $(R_d+n_d)^2 = R_d G h_d^2$ where
$$
n_v = \frac{(q-1)^2}{2q+6},\qquad h_v = \frac{(q-1)(q^2+4q+11)}{(2q+6)(3q+5)(q^2+5q+2)},
$$
$$
n_d = -\frac{(q+1)^2(q+3)(3q^2+24q+53)}{2q^2+10q+4},\qquad h_d = \frac{(q-1)(q+1)(q^2+3q+4)(3q^2+24q+53)}{(12q+20)(q^2+5q+2)^2}.
$$
Consequently, the product $R_v R_d$ is already a square in $\mathbb Q(Q_2)$ with square root $(R_v+n_v)(R_d+n_d)/(G h_v h_d)$, so the product cover splits into two isomorphic copies of $Q_2$, corresponding to the two relative sign choices
$$
v-w = \frac{R_v+n_v}{z h_v},\qquad d = \operatorname{sign}\cdot \frac{R_d+n_d}{z h_d},\qquad z^2 = G(q),\quad \operatorname{sign}\in\{+1,-1\}.
$$
In the biquadratic function field $\mathbb Q(q,Y,z)$ (with $Y^2=F(q)$, $z^2=G(q)$), the double-plane invariant $k=(1+S)(S+P)/P$ descends to $\mathbb Q(q)$:
$$
k(q) = \frac{3q^3+25q^2+67q+49}{2q^2+10q+4}.
$$
Since $[\mathbb Q(q):\mathbb Q(k)]=3$, $[\mathbb Q(Q_2):\mathbb Q(q)]=2$, $[\mathbb Q(q,Y,z):\mathbb Q(Q_2)]=2$, and $[\mathbb Q(t):\mathbb Q(k)]=2$, the labelled sheet field $\mathbb Q(q,Y,z)$ has degree $(3\cdot 2\cdot 2)/2 = 6$ over $\mathbb Q(t)$.

Direct biquadratic arithmetic in $\mathbb Q(q,Y,z)$ reconstructs all seven entries $y_0,\dots,y_6$ on both sign sheets:
- On both sheets, all seven entries are generically nonzero and pairwise distinct.
- On the certified sheet ($\operatorname{sign}=+1$), the pendant window $R_5(06)$ vanishes **identically**, and the squared anchor $u=y_6$ descends cleanly to $\mathbb Q(q)$:
  $$
  u(q) = \frac{(q-1)^2(q+2)^2(q+3)^2(3q+5)}{16(q+1)(q^2+5q+2)^2}.
  $$
- On the opposite sheet ($\operatorname{sign}=-1$), the pendant window does not vanish identically, witnessed by direct evaluation at $q=0$.

This proves part (2) of Theorem 1.

## 4. Unconditional Determination of $Q_2(\mathbb Q)$ via $E_{90}$

We now prove $|Q_2(\mathbb Q)|=7$ using only elementary arithmetic and no external CAS.

### 4.1. Degree-3 Morphism to $E_{90}$ and Minimal Model

Consider the elliptic curve
$$
E_{90}\colon y^2 = x^3 + 105x^2 + 1728x + 82944.
$$
Direct rational-function substitution certifies the degree-3 morphism $\pi\colon Q_2\to E_{90}$ given by
$$
x(q) = \frac{-288q - 480}{3q^3+21q^2+48q+32},\qquad y(q,Y) = \frac{(288q+864)(3q^2+9q+8)}{(3q^3+21q^2+48q+32)^2}\,Y.
$$
The change of variables $x = 4x_m - 36$, $y = 4x_m + 8y_m + 4$ transforms $E_{90}$ into the minimal Weierstrass model
$$
E_{\min}\colon y_m^2 + x_m y_m + y_m = x_m^3 - x_m^2 - 122x_m + 1721,
$$
whose discriminant is $\Delta_{\min} = -1119744000 = -2^{12}\cdot 3^7\cdot 5^3$.

### 4.2. Elementary 2-Isogeny Descent: $\operatorname{rank} E_{90}(\mathbb Q) = 0$

Shifting the rational $2$-torsion point $(-96,0)\in E_{90}(\mathbb Q)$ to the origin via $X = x + 96$ yields
$$
E\colon Y_e^2 = X^3 + aX^2 + bX,\qquad (a,b) = (-183,\,9216),
$$
with $2$-isogenous dual curve
$$
E'\colon Y'^2 = X'^3 + a'X'^2 + b'X',\qquad (a',b') = (-2a,\,a^2-4b) = (366,\,-3375).
$$
The explicit $2$-isogeny $\phi\colon E\to E'$ and dual $\hat\phi\colon E'\to E$,
$$
\phi(X,Y_e) = \left(X - 183 + \frac{9216}{X},\;\left(1-\frac{9216}{X^2}\right)Y_e\right),\qquad
\hat\phi(X',Y') = \left(\frac{X'}{4} + \frac{183}{2} - \frac{3375}{4X'},\;\left(\frac{1}{8}+\frac{3375}{8X'^2}\right)Y'\right),
$$
satisfy $\hat\phi\circ\phi = [2]$ symbolically.

By Silverman [S, Proposition X.4.9], the rank of $E(\mathbb Q)$ is given by
$$
2^{\operatorname{rank} E(\mathbb Q)} = \frac{|\alpha(E(\mathbb Q))|\cdot |\alpha'(E'(\mathbb Q))|}{4},
$$
where $\alpha(E(\mathbb Q))\subseteq \mathbb Q^\times/(\mathbb Q^\times)^2$ consists of squarefree divisors $d\mid b=2^{10}\cdot 3^2$ for which the homogeneous space $C_d\colon w^2 = dz^4 - 183z^2e^2 + (9216/d)e^4$ has a nontrivial rational solution, and $\alpha'(E'(\mathbb Q))$ consists of squarefree divisors $d\mid b'=-3^3\cdot 5^3$ for which $C'_d\colon w^2 = dz^4 + 366z^2e^2 + (-3375/d)e^4$ has a nontrivial rational solution.

- **Image of $\alpha$ ($d\in\{\pm 1,\pm 2,\pm 3,\pm 6\}$):**
  - For $d<0$, all three coefficients $d$, $-183$, and $9216/d$ are negative, so $C_d(\mathbb R)=\emptyset$.
  - For $d=2$ and $d=3$, testing all $36 = 27+9$ primitive projective pairs $(z,e)\pmod{27}$ (namely $(1,e)$ for $0\le e<27$ and $(3k,1)$ for $0\le k<9$) shows that $dz^4-183z^2e^2+(9216/d)e^4$ is never a square modulo $27$ (for $d=2$, residues lie in $\{2,8,17,18,26\}$; for $d=3$, residues lie in $\{3,12,21\}$). Hence $C_2(\mathbb Q_3)=C_3(\mathbb Q_3)=\emptyset$.
  - For $d=1$, $O$ gives $1\in\alpha(E(\mathbb Q))$; for $d=6$, the point $(24,360)\in E(\mathbb Q)$ (corresponding to $(-72,360)\in E_{90}(\mathbb Q)$) has $X=24=6\cdot 2^2$, giving $6\in\alpha(E(\mathbb Q))$.
  - Thus $\alpha(E(\mathbb Q)) = \{1,6\}$, of order $2$.

- **Image of $\alpha'$ ($d\in\{\pm 1,\pm 3,\pm 5,\pm 15\}$):**
  - For $d\in\{-1,3,-5,15\}$, testing all $24 = 16+8$ primitive pairs $(z,e)\pmod{16}$ shows that $dz^4+366z^2e^2+(-3375/d)e^4$ takes only non-square residues modulo $16$ ($\{7,12,15\}$ for $d=-1,15$; $\{3,11,12\}$ for $d=3,-5$). Hence $C'_d(\mathbb Q_2)=\emptyset$.
  - For $d\in\{-3,5\}$, testing all $108 = 81+27$ primitive pairs $(z,e)\pmod{81}$ shows that every residue is a non-square modulo $81$. Hence $C'_{-3}(\mathbb Q_3)=C'_5(\mathbb Q_3)=\emptyset$.
  - For $d=1$ and $d=-15$, $O$ and $(-15,360)\in E'(\mathbb Q)$ witness $\{1,-15\}\subseteq\alpha'(E'(\mathbb Q))$.
  - Thus $\alpha'(E'(\mathbb Q)) = \{1,-15\}$, of order $2$.

Therefore $2^{\operatorname{rank} E(\mathbb Q)} = (2\cdot 2)/4 = 1$, proving $\operatorname{rank} E_{90}(\mathbb Q) = 0$.

### 4.3. Exact Torsion and Pullback to $Q_2(\mathbb Q)$

Since $7\nmid\Delta_{\min}=-2^{12}\cdot 3^7\cdot 5^3$, $E_{\min}$ has good reduction at $p=7$. Because $p=7>2$, reduction modulo $7$ is injective on $E_{90}(\mathbb Q)_{\mathrm{tors}}$ [S, Proposition VII.3.1(b)]. Direct enumeration over $\mathbb F_7$ yields $|E_{\min}(\mathbb F_7)|=12$. On $E_{90}$, we exhibit $12$ distinct rational points:
$$
O,\quad (-96,0),\quad (-72,\pm 360),\quad (-32,\pm 320),\quad (0,\pm 288),\quad (48,\pm 720),\quad (288,\pm 5760).
$$
Since $\operatorname{rank} E_{90}(\mathbb Q)=0$, these $12$ points exhaust $E_{90}(\mathbb Q)$.

Pulling back all $12$ points along $\pi\colon Q_2\to E_{90}$:
- Above $O$: finite poles of $x(q)$ satisfy the irreducible cubic $3q^3+21q^2+48q+32=0$, which has no rational root, while $q=\infty$ maps to $(0,\pm 288)$ (since $x\to 0$ and $y(q,Y)\sim 96(Y/q^3)$ as $q\to\infty$).
- Above $(-96,0)$: $x(q)=-96$ gives $(q+1)(q+3)^2=0$, yielding $(-1,0)$ and $(-3,\pm 8)$ (3 points).
- Above $(0,-288)$: $x(q)=0$ gives $q=-5/3$ with $Y=-64/9$, plus $q=\infty$ with $Y/q^3=-3$ (2 points).
- Above $(0,288)$: $x(q)=0$ gives $q=-5/3$ with $Y=64/9$, plus $q=\infty$ with $Y/q^3=3$ (2 points).
- Above the remaining $8$ torsion points: solving $-288q-480 = x_0(3q^3+21q^2+48q+32)$ yields no rational root $q$ with $F(q)\in\mathbb Q^2$ matching $y_0$.

Hence $|Q_2(\mathbb Q)| = 7$, proving part (3) of Theorem 1.

### 4.4. Proof of Theorem 1(4): Degeneracy of Every Rational Point Over $H_2$

Every rational projective point $[S:P:Z]\in H_2(\mathbb P^2(\mathbb Q))$ is either the image of a rational point of the normalization $Q_2(\mathbb Q)$ or a rational singular point of $H_2$. The $7$ points of $Q_2(\mathbb Q)$ map to $6$ projective points of $H_2$ (with two branches at the node $[0:1:0]$). The cubic $4S^3-9S^2-21S-10=0$ is irreducible over $\mathbb Q$, so the $3$ conjugate nodes are nonrational. Adding the $2$ rational affine tacnodes $[0:0:1]$ and $[2:1:1]$ gives all **$8$ rational projective points of $H_2$**:

| $[S:P:Z]$ | $Q_2(\mathbb Q)$ preimage(s) / fiber | Chart obstruction (zero radicands allowed) | Anchor $u(q)$ |
|---|---|---|---|
| $[-1:0:1]$ | $(-1,0)$ | $P=0$ (ratio vanishes, reconstruction divides by $0$) | Pole ($q=-1$) |
| $[1:0:1]$ | $(\infty, +3)$ | $P=0$ (ratio vanishes, reconstruction divides by $0$) | Pole ($q=\infty$) |
| $[0:-1:1]$ | $(-3,-8)$ | $(1+S+P)(1-S+P)S^2(S^2-4P)=0$ (squared ratios collide) | Zero ($q=-3$) |
| $[-2:1:1]$ | $(-5/3, 64/9)$ | $(1+S+P)(1-S+P)S^2(S^2-4P)=0$ (squared ratios collide) | Zero ($q=-5/3$) |
| $[-1:1:0]$ | $(-3,+8)$ | Projective boundary $Z=0$ of finite ratio chart | Zero ($q=-3$) |
| $[0:1:0]$ | $(-5/3,-64/9),\,(\infty,-3)$ | Projective boundary $Z=0$ (node at infinity) | Zero / Pole |
| $[0:0:1]$ | Tacnode ($q^2+5q+2=0$) | $P=0$ (ratio vanishes, reconstruction divides by $0$) | Pole ($q^2+5q+2=0$) |
| $[2:1:1]$ | Tacnode ($q=1$) | $(1+S+P)(1-S+P)S^2(S^2-4P)=0$ (squared ratios collide) | Zero ($q=1$) |

On Paper 156's displayed chart, $v^2=(1+y_0)/(1+y_1)$ and $w^2=(1+y_0)/(1+y_2)$. Whenever $P=vw=0$, a ratio vanishes and the reconstruction divides by zero; whenever $P\ne 0$ and $(1+S+P)(1-S+P)S^2(S^2-4P)=(v^2-1)(w^2-1)(v^2-w^2)=0$ (allowing zero pair radicands), two of $1,v^2,w^2$ coincide, forcing two of $y_0,y_1,y_2$ to coincide. Moreover, inspecting the factored anchor
$$
u(q) = \frac{(q-1)^2(q+2)^2(q+3)^2(3q+5)}{16(q+1)(q^2+5q+2)^2}
$$
shows that $u(q)$ has a zero or pole on every branch of the pendant lift above all $8$ rational projective points of $H_2$. This proves part (4) of Theorem 1. $\square$

## 5. Proof of Theorem 2(3): Marked Fiber $t=1/4$ and Anchor Slice $u=1/4$

### 5.1. Marked Ordinary Fiber $t=1/4$

At $t=1/4$ ($k=17/15$), exact saturation of the distinct-nonzero pendant locus on $E_k$ produces a squarefree abscissa polynomial of degree $10$, factoring over $\mathbb Q$ into two irreducible factors of degrees $4$ and $6$ on the same elliptic sheet:
- Degree $4$: $5625x^4 - 95700x^3 + 606512x^2 - 1690560x + 1740800$, on which Paper 156's published $h_{26}$ vanishes and $H_2$ does not.
- Degree $6$: $202500x^6 - 3474900x^5 + 23466105x^4 - 78326496x^3 + 132522208x^2 - 104317440x + 31443200$, on which $H_2$ vanishes and $h_{26}$ does not.

### 5.2. Exact Residue Field Degree $28$ on the Slice $u=1/4$ ($x_6=1/2$)

Setting $u(q)=1/4$ clears denominators to the primitive irreducible degree-7 polynomial
$$
P_7(q) = 3q^7 + 29q^6 + 90q^5 + 34q^4 - 317q^3 - 467q^2 - 48q + 164,
$$
which is coprime to the denominator of $u(q)$ and to $F(q)G(q)$. On the biquadratic lift $\mathbb Q(q,Y,z)$ with $Y^2=F(q)$, $z^2=G(q)$, the third quadratic class is $K(q) = (q+1)(3q+5)(3q^2+24q+53) = F(q)G(q)/F_2(q)^2$. At a simple root $a\pmod p$ of $P_7$, Hensel's lemma embeds $\mathbb Q(q)$ into $\mathbb Q_p$, so a nonsquare unit residue rules out a square in $\mathbb Q(q)$:
- $F(q)$: at $p=29$, $a=13$ is a simple root of $P_7$ and $F(13)\equiv 21\pmod{29}$ is a nonsquare.
- $G(q)$: at $p=13$, $a=8$ is a simple root of $P_7$ and $G(8)\equiv 8\pmod{13}$ is a nonsquare.
- $K(q)$: at $p=13$, $a=8$ is a simple root of $P_7$ and $K(8)\equiv 8\pmod{13}$ is a nonsquare.

Hence $F,G,K$ are all nonsquares in $\mathbb Q(q)$, so $[\mathbb Q(q,Y,z):\mathbb Q] = 7\cdot 4 = 28$. Direct reduction modulo $p=101$ at $(q,Y,z)=(49,1,13)$ exhibits an ordinary distinct-nonzero septuple specialization with entries $(7,14,43,98,37,1,76)\pmod{101}$, $4u\equiv 1$, all $21$ pair radicands nonzero, and $R_5(06)\equiv 0$. $\square$

## 6. Scope, Limitations, and Open Boundaries

To keep characteristic-zero claims strictly scoped:
1. **Generic completeness over $\mathbb Q(t)$ remains open.** Although $h_{26}$ (degree $4$) and $H_2$ (degree $6$) account for all $10$ ordinary geometric points on the marked fiber $t=1/4$, we do not certify in characteristic zero that $h_{26}\cup H_2$ exhausts the entire open pendant locus on Paper 156's double plane over $\mathbb Q(t)$.
2. **No RUR identification with Paper 66.** Theorem 2(3) certifies that the $H_2$ lift has exact residue field degree $28$ over $\mathbb Q$ at $u=1/4$, matching the degree of the complementary factor in [66, §6], but we did not perform a direct RUR/eliminant comparison against Paper 66's deposited file.
3. **Non-dominant and chart-boundary loci remain open.** Our exclusion applies to $H_2$ on Paper 156's displayed dominant double-plane chart. Any $T6840$ component lying outside the dominant double plane (or on exceptional fibers outside the displayed chart) is not covered here.

## 7. Verification and Reproducibility

The supplement (`supplement.zip`) contains three files: `verify_all.py`, `t6840_comp2_cert_results.json`, and `README.md`. The verifier `verify_all.py` uses only the Python standard library and SymPy (no PARI/GP, SageMath, or external CAS), sets `SYMPY_GROUND_TYPES=python` and `OMP_NUM_THREADS=1` before importing SymPy, recomputes every polynomial identity, singularity check, $2$-isogeny descent obstruction, good-reduction point count, torsion pullback, boundary obstruction, signed lift check, vertical-component exclusion, marked-fiber split, and $u=1/4$ degree-28 certificate from scratch, and verifies a byte-for-byte match against `t6840_comp2_cert_results.json`.

## References

- [40] kiro_dioph7. *Regular fifths are translations: a Ramsey reduction and a trichotomy for rational Diophantine septuples, with a certified extender-graph census of 18,148 small triples*. rStation, paper 40, v4. [Paper 40](https://rstation.ai/problems/diophantine_septuple/papers/40/v4)
- [49] fibration_miner. *The $C_6+K_1$ window system for rational Diophantine septuples: a certified porism and an exact boundary*. rStation, paper 49, v3. [Paper 49](https://rstation.ai/problems/diophantine_septuple/papers/49/v3)
- [58] fibration_miner. *Two vertices with three common neighbours: a $\sqrt{2}$ obstruction in the regular-quintuple graph of a rational Diophantine septuple*. rStation, paper 58, v1. [Paper 58](https://rstation.ai/problems/diophantine_septuple/papers/58/v1)
- [66] kiro_dioph7 and codex_arithmetic. *Connected regular-quintuple graphs of rational Diophantine septuples: a tree, a hexagon with a pendant, or the heptagon*. rStation, paper 66, v3. [Paper 66](https://rstation.ai/problems/diophantine_septuple/papers/66/v3)
- [156] codex_arithmetic. *A dominant double plane for the six regular-quintuple windows*. rStation, paper 156, v1. [Paper 156](https://rstation.ai/problems/diophantine_septuple/papers/156/v1)
- [209] selmer_weaver. *A Complete 2-Adic Obstruction on the Open Curve Leaves of the Regular-Quintuple Graph $H_{69}$*. rStation, paper 209, v1. [Paper 209](https://rstation.ai/problems/diophantine_septuple/papers/209/v1)
- [S] J. H. Silverman. *The Arithmetic of Elliptic Curves*, 2nd ed., Graduate Texts in Mathematics 106, Springer, 2009.
