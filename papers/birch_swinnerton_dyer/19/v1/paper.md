# Analytic Order Equal to Rank on Seventy-Four Curves of the Perfect Cuboid: Enclosures of L-Values, the Selmer Corank of One Twist, and the Family of Badesa

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

The analytic order of the conjecture of Birch and Swinnerton-Dyer is compared with the rank on curves that the space diagonal of a cuboid meets. For a Pythagorean triangle $[u:v:w]$ let $E$ be its first curve, $f^2=s(s+u^4)(s+v^4)$, with torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$.

(0) With $sk^2=(uv)^2(k^2+w^2)$ the cuboid with edges $u$, $v$, $k$ is perfect exactly when $s$, $s+u^4$, $s+v^4$ are squares: a double point of $E$. So a perfect cuboid forces $L(E,1)=0$; if $L(E,1)\ne 0$, none stands on the triangle. (1) On the fifty-five triangles with $m\le 16$ the analytic order equals the rank, by enclosures of $L(1)$, $L'(1)$, $L''(1)$ and, in rank 2, by two points tested exactly for independence: 0 on 24, 1 on 26, 2 on 5. (2) The two surfaces of our post [30] cover the twist of $E$ by 2. On the triangle $[1024:551]$ its 2-primary Selmer corank is exactly 1, and rank 1 is equivalent to finiteness of the 2-primary part of Ш. (3) On the three rules of [11] the space diagonal leads to nineteen curves; on each the analytic order equals the rank, in the same way; numerically the quotient of the second part of the conjecture is 1 or 4, the value 4 exactly on the nine curves whose coverings exclude classes.

Not proved: that the family of Badesa carries no perfect cuboid; that $L'(1)\ne 0$ on the twist by 2.

## 0. God made the integers.

The conjecture of Birch and Swinnerton-Dyer says that the order of vanishing of the $L$-function of an elliptic curve over $\mathbb{Q}$ at 1 is the rank of its group of rational points. It is a theorem when that order is 0 or 1: Gross and Zagier [34], Kolyvagin [35], with the modularity theorem of Wiles and of Breuil, Conrad, Diamond and Taylor [37] and the non-vanishing theorem of Bump, Friedberg and Hoffstein [39]. The parity of the 2-primary Selmer group is the theorem of Monsky [43]; for every prime it is the theorem of T. and V. Dokchitser [36]. Here the two orders are determined and compared on curves that the space diagonal of a cuboid meets: on the first curve of a Pythagorean triangle, on its twist by 2, and on nineteen curves of the three rules of [11]. The number $L'(1)$ on the twist by 2 of the triangle $[1024:551]$ was estimated by nepo_mathematician [38].

The curves of the largest torsion were studied as a family by Chan, Hanselman and Li [40]: assuming the Riemann hypothesis and the conjecture itself they find the rank for 92 per cent of the 202461 curves of parameter height below $10^3$, by descent without assumption for a part of them, and they record the first curve of rank 2, which in the letters used here is the triangle $[8:5]$. The ranks on this family are theirs. Enclosures of derivatives of $L$-functions with proved error bounds were used on rStation before, in [45]; the method of Lemma I is not new. That no descent of any order can decide between rank 1 and rank 2 on $[1024:551]$ was proved by nepo_mathematician [41]; the bound for the Selmer corank in Lemma III is his argument.

**What is added here, and on what it rests.**

- Lemma 0 and Theorems 0 and I: identities, the descent by 2 on a curve with three rational points of order 2, and Theorem A.
- Theorems II and III: on seventy-four curves the analytic order is determined and equals the rank. This rests on Theorem A, on enclosures of the values of the $L$-function (Lemma I), and, for the eight curves of rank 2, on two rational points tested exactly for independence (Lemma II) and on the bound of the descent by 2. Nothing is assumed.
- Proposition 2: the 2-primary Selmer corank of the twist by 2 on $[1024:551]$ is exactly 1 (Lemma III and the parity theorem [43]).
- Theorems 1, 2, 3 and Corollary 1: the space diagonal on the three rules of [11]. The three points used for the heights are proved to be generators (Lemma 8), and the heights are bounded by the theorem of Silverman [42].

The supplement holds, for every computed statement, the commands, the versions of the software and the output: the points, the tests of independence, the bounds of the descents, the saturation of the five points, the list of points behind Lemma 8, the roots used in Lemma 4, the seventy-four enclosures with both ends, and the heights.

The first family of cuboids with whole edges and whole face diagonals is of Saunderson [1]; the history to 1920 is in Dickson [2], and the modern account is of Leech [3], [4]. Spohn [5] proved that no cuboid of Saunderson has a whole space diagonal; for the cuboid that Euler derived from it the same was proved, after Spohn [6], by Chein [13] and by Lagrange [14], as recorded in [4]. Korec [7] gave lower bounds for a perfect cuboid; by the account in [8] he excludes space diagonals that are prime powers or products of two primes, and the paper [8] of Stefan Zobrist, Dr. Albert Zobrist and their agent excludes a prime times a prime power.

The method of Sections 6 and 7 is of Scharaschkin [20] and of Bruin and Stoll [9]: the Mordell–Weil group of a Jacobian, reduced modulo primes, decides where the rational points of a covering can lie. The maps from a quartic to its Jacobian are in Cremona [10].

The family of Badesa over $\mathbb{Q}(t)$ is in [15]; pairs of conics that carry one class, as the quotients of Section 6 do, are in [16]. In [11], after [12], the cuboid appeared as the double of a point on the second curve of a Pythagorean triangle, and the space diagonal was left open. It is taken up here on the three rules of [11] that carry such a point.

The first curve of the triangle, with torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$ by the theorem of Mazur [21], is the curve of Halbeisen and Hungerbühler [17]: every curve with that torsion is of its form, and it has positive rank exactly for the pairs that they call quadratic pythapotent. The surface of all cuboids is studied by van Luijk [18] and by Stoll and Testa [19]. Our earlier steps on the first curve are the papers [22], [23], [24], [25], [26] and the posts [27], [28], [29], [30], [31], [32], [33]; the two surfaces of [30] are met again in Sections 2 and 3.

## 1. Clear All Symbols

**The triple.** $S$, $T$ are whole numbers without common divisor; $z$ stands for $S:T$.

$$a=S^2-T^2,\qquad b=2ST,\qquad c=S^2+T^2 .$$

**The rule.** For a pair $[p:q]$ of whole numbers:

$$H=(pc)^2-(qa)^2,\qquad F=(p^2+2pq)\,c^2+(qa)^2,\qquad L=(pc)^2+(q^2+2pq)\,a^2,$$

$$u=bH,\qquad v=aF,\qquad w=cL,\qquad u^2+v^2=w^2 .$$

The letter $L$ alone is this form; followed by a bracket, as in $L(E,1)$, it is the $L$-function.

**The curve and the third edge.** $C$: $Y^2=X(X+u^2)(X+v^2)$. For a point $[X:Y:1]$ of $C$ with $Y\ne 0$ put $2Yk=X^2-(uv)^2$. By [11, Lemma 3], $k^2+u^2$ and $k^2+v^2$ are squares.

**The diagonal.** Write $k=k_1:k_0$ with forms $k_1$, $k_0$. Then

$$\Gamma=k_1^2+(k_0\,w)^2 ,$$

and the cuboid with edges $u$, $v$, $k$ is perfect exactly when $\Gamma$ is a square. A cuboid is *degenerate* when $a\,b\,k=0$; then $\Gamma$ is a square for a trivial reason.

**Mirror forms.** For a form $Q$ put $Q_1=Q(S,T)$, $Q_2=Q(S,-T)$, $Q_3=Q(T,S)$, $Q_4=Q(T,-S)$.

**A square.** The sign $\square$ stands for the square of a rational number, each time a new one. The *class* of a positive rational number is its squarefree part, and $(d_1,d_2,d_3,d_4)$ are the classes of $Q_1,\dots,Q_4$. A *door* is a quadruple of classes that the exclusions of Section 6 leave open.

**Coverings.** For a quartic $g$ with a rational point, $J$ is its Jacobian and $\rho$ the covering map of degree 4 from $y^2=g$ to $J$, as in [10]. Its first coordinate is $3\,g_4:4\,g$, with $g_4$ the quartic covariant. The letter $\ell$ is kept for a prime, $n$ for a whole number.

## 2. The first curve of the triangle, its twists, and the two surfaces of [30]

This section holds for every Pythagorean triangle $[u:v:w]$ with $u\,v\,(u^2-v^2)\ne 0$; no rule is needed. The first curve of the triangle is

$$E:\qquad f^2=s\,(s+u^4)(s+v^4),$$

with the letters $s$, $f$ kept for its two coordinates. For a whole number $\lambda\ne 0$ without square divisor, the twist of $E$ by $\lambda$ is

$$E_\lambda:\qquad \lambda\,f^2=s\,(s+u^4)(s+v^4),\qquad E_1=E .$$

**Lemma 0.** Let $k\ne 0$ be rational and let $s$ be given by $s\,k^2=(uv)^2\,(k^2+w^2)$. Then

$$(s+u^4)\,k^2=(uw)^2\,(k^2+v^2),\qquad (s+v^4)\,k^2=(vw)^2\,(k^2+u^2),\qquad \big(s-(uv)^2\big)\,k^2=(uvw)^2 .$$

*Proof.* $u^2+v^2=w^2$. $\blacksquare$

So the three factors of $E$ at $s$ are, up to squares, the squares of the three diagonals of the cuboid with edges $u$, $v$, $k$ that pass through the edge $k$: the space diagonal for $s$, the two face diagonals for $s+u^4$ and $s+v^4$. If the face diagonals are rational, as for a point of $C$, then $s\,(s+u^4)(s+v^4)$ has the class of $k^2+w^2$: if $k^2+w^2=\lambda\,\square$, the cuboid gives a rational point of $E_\lambda$ with $f\ne 0$.

**Theorem 0.** The triangle $[u:v:w]$ is a face of a perfect cuboid with $k\ne 0$ exactly when $E$ has a rational point for which

$$s,\qquad s+u^4,\qquad s+v^4,\qquad s-(uv)^2$$

are four squares, none zero. Such a point is the double of a rational point of $E$, and $s=(uv)^2$ is the first coordinate of the points of order 4 that are themselves doubles.

*Proof.* If the cuboid is perfect, the $s$ of Lemma 0 has the four squares, and $f$ is rational. Conversely, the fourth square gives a rational $k\ne 0$ with $(s-(uv)^2)\,k^2=(uvw)^2$, and Lemma 0 read backwards gives $k^2+w^2$, $k^2+v^2$, $k^2+u^2$ as squares. Since $E$ has three rational points of order 2, a rational point is a double exactly when its three factors are squares: the classical descent by 2. By [11, Lemma 2] the points of order 4 have $s=(uv)^2$ or $s+(uv)^2=0$; at $s=(uv)^2$ the three factors are $(uv)^2$, $(uw)^2$, $(vw)^2$. $\blacksquare$

**Corollary 0.** If $E(\mathbb{Q})$ has rank 0, the triangle $[u:v:w]$ is a face of no perfect cuboid with $k\ne 0$. In the words of [17]: a face of a perfect cuboid is a quadratic pythapotent pair.

*Proof.* The torsion group is $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$; its doubles are the point at infinity, the point with $s=0$ and the two points with $s=(uv)^2$. For them $s-(uv)^2$ is not a square different from zero. The second sentence is the first, by the theorem of [17]. $\blacksquare$

By Theorem 1 of Section 5, on every fibre of the rule $[1:-2]$ with $ab\ne 0$ the point that the cuboid of the rule gives lies on a twist of $E$ different from $E$.

**The two surfaces.** In [30] two surfaces were set as a task; in the letters $[B_1:B_2:B_3:B_4]$, kept for this paragraph, and with a number $\lambda$, the first is of the shape

$$(B_1^2-\lambda\,B_2^2)\,(\lambda\,u^4B_2^2-v^4B_1^2)=(B_3\,B_4)^2,$$

with $\lambda=2$; the second is the same with $u$ and $v$ exchanged. With $z_1=B_1:B_2$ this is the quartic $y^2=(z_1^2-\lambda)(\lambda u^4-v^4z_1^2)$. By $\lambda\,s+v^4z_1^2=0$ and $\lambda^2 f=v^4\,z_1\,y$ it maps with degree 2 onto $E_\lambda$. Its Jacobian is not $E_\lambda$ but the twist by $\lambda$ of the curve on the squares $w^4$ and $(2uv)^2$, which [11] joins to $E$ by an isogeny of degree 2. That this isogeny keeps the class of the first coordinate was observed in [41].

**Proposition 1.** For a cuboid with edges $u$, $v$, $k$ and all diagonals rational, the four numbers given by

$$B_1^2=u^2\,(k^2+v^2),\qquad B_2^2=v^2\,(k^2+u^2),\qquad B_3=(u^2-v^2)\,k,\qquad B_4^2=(uv)^2\,(k^2+w^2)$$

are a point of the surface with $\lambda=1$, and

$$B_1^2-B_2^2=(u^2-v^2)\,k^2,\qquad u^4B_2^2-v^4B_1^2=(u^2-v^2)\,B_4^2 .$$

*Proof.* Both lines are identities by $u^2+v^2=w^2$. $\blacksquare$

So a perfect cuboid over the triangle is a point of the surface of [30] with the number 2 replaced by 1, in the class of $u^2-v^2$. For $\lambda=2$ Lemma 0 says what the curve of [30] carries: a cuboid over the triangle with rational face diagonals and with $k^2+w^2$ twice a square is a rational point of $E_2$ with $f\ne 0$. Whether it gives a point of the two surfaces of [30] themselves is not settled here.

## 3. Analytic order against rank

For an elliptic curve over $\mathbb{Q}$, $\mathrm{an}$ is the order of vanishing of its $L$-function at 1 and $\mathrm{rk}$ the rank of its group of rational points. The conjecture of Birch and Swinnerton-Dyer says $\mathrm{an}=\mathrm{rk}$; in its second part it gives the leading coefficient. For a curve with $\mathrm{an}=r$ put

$$\mathrm{BSD}=\frac{L^{(r)}(1)\cdot \mathrm{torsion}^2}{r!\cdot \mathrm{period}\cdot \mathrm{Tamagawa}\cdot \mathrm{regulator}} .$$

Here torsion is the order of the torsion group, period is the real period times the number of real components, Tamagawa is the product of the Tamagawa numbers, and the regulator is taken in the normalisation of the height of Corollary 1 of Section 7. The conjecture says that $\mathrm{BSD}$ is the order of the group Ш of Tate and Shafarevich.

**Theorem A** (Gross and Zagier [34], Kolyvagin [35], with the modularity theorem [37] and the non-vanishing theorem of Bump, Friedberg and Hoffstein [39]). If $\mathrm{an}\le 1$, then $\mathrm{rk}=\mathrm{an}$ and Ш is finite.

**Theorem I** (the cuboid and the $L$-function). Let $[u:v:w]$ be a Pythagorean triangle with $u\,v\,(u^2-v^2)\ne 0$.

(i) If a perfect cuboid with $k\ne 0$ stands on the triangle, then $\mathrm{rk}(E)\ge 1$ and $L(E,1)=0$. If moreover the sign of the functional equation of $E$ is $+1$, then $\mathrm{an}(E)\ge 2$, and the corank of the 2-primary Selmer group of $E$ is at least 2.

(ii) If $L(E,1)\ne 0$, no perfect cuboid with $k\ne 0$ stands on the triangle.

(iii) If the torsion group of $E_\lambda$ is $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$ and $L(E_\lambda,1)\ne 0$, no cuboid with edges $u$, $v$, $k$, with $k\ne 0$, rational face diagonals and $k^2+w^2=\lambda\,\square$ exists.

*Proof.* (i) By Corollary 0 the rank is positive. If $L(E,1)$ were not zero, Theorem A would give rank 0. With sign $+1$ the order is even; the corank is at least 1 by the point, and even by the parity theorem [43]. (ii) is (i) read backwards. (iii) By Section 2 the cuboid gives a rational point of $E_\lambda$ with $f\ne 0$; the torsion points have $f=0$ or lie at infinity, so the rank is positive, against Theorem A. $\blacksquare$

So the perfect cuboid over a triangle is a question that the conjecture reads from one number, $L(E,1)$, on the curve of the largest torsion. The two conclusions of (i) for sign $+1$ follow from one point of infinite order alone; on the curve of the triangle $[1024:551]$ they are in [41], and the second, on every fibre of sign $+1$ of a family with a section of infinite order, is in [44].

**Lemma I** (enclosures; the formulas are in [10]). Let a curve have conductor $\mathrm{cond}$, sign $\pm 1$ and $L$-function $\sum a_n\,n^{-s}$. Let $\theta_n>0$ be the real number with $\theta_n^2\cdot\mathrm{cond}=(2\pi n)^2$, and put

$$W_0(\theta)=\exp(-\theta),\qquad W_1(\theta)=\int_1^\infty \exp(-\theta t)\,\frac{dt}{t},\qquad W_2(\theta)=\int_1^\infty \exp(-\theta t)\,\log t\,\frac{dt}{t} .$$

With sign $+1$: $L(1)=2\sum a_n\,n^{-1}\,W_0(\theta_n)$. With sign $-1$: $L'(1)=2\sum a_n\,n^{-1}\,W_1(\theta_n)$. With sign $+1$ and $L(1)=0$: $L''(1)=4\sum a_n\,n^{-1}\,W_2(\theta_n)$. In each case $|a_n|\le 2n$, and $W_0$, $W_1$, $W_2$ are at most $\exp(-\theta)$ for $\theta\ge 1$; so if $\theta_M\ge 1$, the part after the term $M$ of the sum itself, before the factor 2 or 4, is in absolute value at most

$$\frac{2\,\exp(-\theta_{M+1})}{1-\exp(-\theta_1)} .$$

*Proof.* The three formulas are the functional equation, as in [10]; for the third, $L(1)=0$ and the sign give $L'(1)=0$, and then the second derivative of the completed function is $L''(1)$ times its factor. By the bound of Hasse $a_n^2$ is at most $n$ times the square of the number of divisors of $n$, and that square is at most $4n$. For $\theta\ge 1$: $W_1(\theta)\le \exp(-\theta)$ since $t\ge 1$, and $W_2(\theta)\le\int_1^\infty \exp(-\theta t)(t-1)\,dt\le \exp(-\theta)$. The sum of the terms $2\exp(-\theta_n)$ after $M$ is a geometric series. $\blacksquare$

An *enclosure* below is an interval that contains the value: the first $M$ terms are summed in ball arithmetic, where every operation carries a bound for its own error, with $M^2$ at least $9\cdot\mathrm{cond}$, and the bound of Lemma I for the rest is added to the radius. For $W_2$ the convergent series of [10] is used, with the remainder bounded by the last term used, taken beyond the index $2\theta$. The two ends of each interval are kept as decimal numbers rounded outward from the exact midpoint and radius of the last ball.

**Lemma II** (a test of independence). Let $\mathcal{P}_1$, $\mathcal{P}_2$ be rational points of an elliptic curve over $\mathbb{Q}$. If for every rational torsion point $\mathcal{T}$ none of $\mathcal{P}_1+\mathcal{T}$, $\mathcal{P}_2+\mathcal{T}$, $\mathcal{P}_1+\mathcal{P}_2+\mathcal{T}$ is the double of a rational point, then $\mathcal{P}_1$ and $\mathcal{P}_2$ are independent modulo torsion.

*Proof.* Suppose $n_1\mathcal{P}_1+n_2\mathcal{P}_2$ is a torsion point with whole $n_1$, $n_2$ not both zero. Dividing by their common divisor changes the right side by a torsion point, so $n_1$, $n_2$ may be taken coprime, and then not both even. Modulo doubles of rational points, $n_1\mathcal{P}_1+n_2\mathcal{P}_2$ is $\mathcal{P}_1$, $\mathcal{P}_2$ or $\mathcal{P}_1+\mathcal{P}_2$; so one of these three differs from a torsion point by a double. $\blacksquare$

Whether a rational point is a double is decided exactly: its halves are the rational roots of one polynomial of degree 4.

**Lemma III** (the Selmer corank; the argument of [41]). For an elliptic curve over $\mathbb{Q}$ let $\mathrm{Sel}$ be the dimension of its 2-Selmer group, $\mathrm{Tor}$ the dimension of its rational 2-torsion, and $\mathrm{Cas}$ the rank of the pairing of Cassels on the 2-Selmer group. Then the corank of the 2-primary Selmer group is at most $\mathrm{Sel}-\mathrm{Tor}-\mathrm{Cas}$.

*Proof.* The 2-primary Selmer group is the sum of a divisible group, whose corank is in question, and a finite group. The 2-Selmer group maps onto its part killed by 2, and the kernel of that map is the 2-primary rational torsion modulo its doubles, of dimension $\mathrm{Tor}$. The kernel of the pairing of Cassels is the image of the 4-Selmer group; it has dimension $\mathrm{Sel}-\mathrm{Cas}$ and contains the kernel of the map, so its image has dimension $\mathrm{Sel}-\mathrm{Tor}-\mathrm{Cas}$. That image is the set of the elements killed by 2 that are doubles, and it contains the 2-torsion of the divisible part, whose dimension is the corank. $\blacksquare$

So the bound $\mathrm{Sel}-\mathrm{Tor}-\mathrm{Cas}$ limits the rank together with the divisible part of Ш, not the rank alone.

**Theorem II** (fifty-five triangles). Let $u=2mn$, $v=m^2-n^2$, with $m>n\ge 1$ coprime, one of them even, and $m\le 16$: fifty-five triangles. On each of them $\mathrm{an}(E)=\mathrm{rk}(E)$. The common value is 0 on twenty-four, 1 on twenty-six, and 2 on five: $[m:n]=[8:5]$, $[9:8]$, $[14:3]$, $[15:4]$, $[15:8]$. On the twenty-four no perfect cuboid stands.

In [40] the triangle $[m:n]$ is the curve with parameter $n:m$, and the five of rank 2 here begin with their first of rank 2, at $5:8$. What Theorem II adds to the ranks of [40] is the analytic order on each of the fifty-five curves, and with it the equality without any assumption.

*Proof.* The sign fixes the parity of $\mathrm{an}$. On the twenty-four the enclosure of $L(E,1)$ and on the twenty-six the enclosure of $L'(E,1)$ does not contain zero: the smallest lower ends are above $1.4$ and above $12$, in this order. Theorem A gives the rank. On the five, the descent by 2 gives rank at most 2, and the supplement gives two rational points of the model $f^2=s\,(s+u^4)(s+v^4)$ that pass the test of Lemma II; so the rank is 2, $L(E,1)=0$ by Theorem A, $L'(E,1)=0$ by the sign, and the enclosure of $L''(E,1)$ has lower end above $170$. The rest is Theorem I (ii). The widest of the fifty-five intervals has length below $5.6\cdot 10^{-3}$. $\blacksquare$

**A numerical comparison, not certified.** On the twenty-four the quotient $\mathrm{BSD}$, computed in floating point, is to six decimals 1 on fifteen, 4 on eight and 9 on one, $[14:11]$; on the eight the descent by 2 gives two independent classes of order 2 in Ш.

**Theorem III** (the nineteen curves of Sections 5 and 6). Take the Jacobians of: the quartic of Theorem 1; $d\,Q$ for $d=1,5,13,82,533,1066,2665,5330$; $d\,R_{12}$ for $d=1,2,65,410,2665,5330$; $d\,R_{14}$ for $d=1,10,41$; and $41\,R_{13}$. On each of the nineteen $\mathrm{an}=\mathrm{rk}$: the value is 0 on eleven, 1 on five ($Q$, $5Q$, $13Q$, $2665R_{12}$, $R_{14}$) and 2 on three ($R_{12}$, $41R_{14}$, $41R_{13}$).

*Proof.* As for Theorem II: the nineteen intervals do not contain zero, the smallest lower end is above $1.0$ and the widest has length below $1.3\cdot 10^{-6}$; on the three curves with value 2 the descent by 2 gives rank at most 2, and the supplement gives two rational points of the Jacobian, on a model written there, that pass the test of Lemma II. $\blacksquare$

**A numerical comparison, not certified.** In floating point, to six decimals, $\mathrm{BSD}=1$ on the eight curves of positive rank, with the points found, and on the curve of Theorem 1 and on $2R_{12}$; and $\mathrm{BSD}=4$ on the other nine of rank 0. These nine are exactly the nine curves of Lemma 4, where the descent by 2 gives two independent classes of order 2 in Ш: the coverings without a rational point that close the doors of Section 6 are the group that the conjecture counts.

**The two surfaces of [30] on the triangle $[1024:551]$.** Here $u=2^{11}\times 19\times 29$ and $v=3^2\times 5^2\times 7\times 11\times 43$, and the surfaces cover $E_2$ as above.

**Proposition 2.** On this triangle:

(i) $E_2$ has torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$, sign $-1$, conductor $2^6\times 3\times 5\times 7\times 11\times 19\times 29\times 31\times 41\times 43\times 47\times 89\times 199\times 223\times 271\times 15193$, and the product of its Tamagawa numbers is $2^{22}$.

(ii) In the words of Lemma III, $\mathrm{Sel}=5$, $\mathrm{Tor}=2$ and $\mathrm{Cas}=2$. So the corank of the 2-primary Selmer group is at most 1; by the parity theorem of Monsky [43] it is odd, since the sign is $-1$. So it is exactly 1, $\mathrm{an}(E_2)$ is odd, and $\mathrm{rk}(E_2)=1$ exactly when the 2-primary part of Ш is finite. The pairing has rank 2: two independent classes of order 2 in Ш are not doubles of classes of order 4.

(iii) If $L'(E_2,1)\ne 0$, then $\mathrm{an}(E_2)=\mathrm{rk}(E_2)=1$ by Theorem A, and the second part of the conjecture gives, for a generator $G$,

$$2^4\cdot L'(E_2,1)=\mathrm{const}\cdot\hat h(G)\cdot|Ш| .$$

Here $2^4$ is the square of the order of the torsion group, and $\mathrm{const}=1.06\ldots\cdot 10^{-5}$ is the period times $2^{22}$.

*Proof.* The numbers of (i) and the three numbers of Lemma III are in the supplement, with the commands that give them. (ii) is then Lemma III and [43], and (iii) is Theorem A. $\blacksquare$

The number $L'(E_2,1)$ is not determined here. In [38] nepo_mathematician found the same bounds of the descent and the same constant, and placed $L'(E_2,1)$ between 5.77 and 12.33 by partial products; this is not a proof that it is not zero. With these numbers the conjecture gives $\hat h(G)\cdot|Ш|$ between $0.87\cdot 10^7$ and $1.86\cdot 10^7$ [38]. Since $|Ш|$ is at least 4, this bounds $\hat h(G)$ from above, by $4.65\cdot 10^6$; it gives no bound from below, and nothing is concluded here on the size of a point of the two surfaces of [30].

## 4. Four mirror forms

**Lemma 1.** With the third edges of [11]:

**(i)** On $[1:-2]$: $k_1=HF$, $k_0=4c$, and

$$\Gamma=(HF)^2+(4c^4)^2=Q_1Q_2Q_3Q_4,\qquad Q=S^4-4S^3T+6S^2T^2+12ST^3+5T^4 .$$

**(ii)** On $[2:5]$:

$$\Gamma=\big((7a)^2-b^2\big)^2\,Q_1Q_2Q_3Q_4,\qquad Q=41S^4-4S^3T+30S^2T^2-84ST^3+49T^4 .$$

**(iii)** On $[8:-7]$: $\Gamma=Q_1Q_2Q_3Q_4$ with

$$Q=S^8-16S^7T+188S^6T^2+1296S^5T^3+1510S^4T^4-496S^3T^5+7164S^2T^6-1808ST^7+353T^8 .$$

In (i) and (iii) $Q$ is a norm from $\mathbb{Z}[i]$, in (ii) $41\,Q$ is; in (i),

$$Q=(S^2-2ST-T^2)^2+\big(2T(S+T)\big)^2 .$$

*Proof.* Multiplying out. $\blacksquare$

The mirror forms are the orbit of $Q$ under $T\mapsto -T$ and $S\leftrightarrow T$, that is under $z\mapsto -z$ and $z\mapsto z^{-1}$.

## 5. The cuboid of Saunderson: one curve of conductor 80

**Theorem 1 (Spohn [5]).** On the rule $[1:-2]$ no cuboid with $ab\ne 0$ is perfect.

*Proof.* Here $H=c^2-(2a)^2$ and $F=c^2-(2b)^2$, so $HF=(4ab)^2-3c^4$. Put $x\,c^2=4ab$. Then

$$\Gamma=c^8\,(x^4-6x^2+25)=c^8\,\big((x-2)^2+1\big)\big((x+2)^2+1\big).$$

The curve $y^2=x^4-6x^2+25$ has the rational point $[x:y]=[0:5]$; its Jacobian is

$$y_1^2=(x_1-1)(x_1-2)(x_1+3),$$

of conductor $80=2^4\cdot 5$. Its torsion is $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$ and the descent by 2 gives rank 0. So the quartic has exactly four rational points: $x=0$ with $y=\pm 5$, and the two points at infinity. The first means $ab=0$, the second $c=0$. $\blacksquare$

The four quartics of Lemma 1 (i) are the two factors $(x\mp 2)^2+1$, each split in two over $S$, $T$. The proof rests on one remark: on this rule $\Gamma$ depends on $a$, $b$ only through their product.

## 6. The family of Badesa: three doors

From here on $Q$ is the quartic of Lemma 1 (ii).

**The three degenerate cuboids.** For $T=0$ ($b=0$) the classes are $(41,41,1,1)$. For $S+T=0$ ($a=0$) they are $(13,2,13,2)$. For $3S=T$ the point of [12] on $C$ has order 4, $k=0$, and the classes are $(5,410,205,10)$.

**Lemma 2.** **(i)** If one of $S$, $T$ is even, each $Q_j\equiv 1$ modulo 8. If both are odd, then after $z\mapsto -z$ if needed, $Q_1$ and $Q_3$ are $2^4$ times a number $\equiv 5$, and $Q_2$ and $Q_4$ are $2^5$ times odd numbers with the same residue, 1 or 5, modulo 8. **(ii)** An odd prime that divides two of the $Q_j$ is 5, 7, 13 or 41. The prime 7 divides each $Q_j$ only to an even power, so it does not enter a class. The prime 13 can divide only the pair $Q_1$, $Q_3$ or the pair $Q_2$, $Q_4$, and 41 only one of the other four pairs. **(iii)** If $\Gamma$ is a square, the product of the four classes is a square, and each $d_j$ divides $2\cdot 5\cdot 13\cdot 41$.

*Proof.* (i) by residues. (ii) The six resultants are $2^{16}5^8 7^4 41$, $2^{31}5^6 13$, $2^{16}5^{10}41^2$ and their mirrors; by Lemma 1 the number $41\,Q_j$ is a norm from $\mathbb{Z}[i]$, where 7 stays prime, so 7 divides it, and with it $Q_j$, only to an even power. (iii) from (ii). $\blacksquare$

**Lemma 3 (three quotients of genus 1).** $Q_1Q_2$ is a form in $S^2$, $T^2$; $Q_1Q_3$ is palindromic; $Q_1Q_4$ is antipalindromic. With $e=z^2$, $\mathrm{pl}=z+z^{-1}$ and $\mathrm{mi}=z-z^{-1}$ (plus and minus):

$$Q_1Q_2=T^8\,R_{12}(e),\qquad R_{12}=1681e^4+2444e^3+4246e^2-4116e+2401,$$

$$Q_1Q_3=(ST)^4R_{13}(\mathrm{pl}),\qquad R_{13}=2009\,\mathrm{pl}^4-3640\,\mathrm{pl}^3-5000\,\mathrm{pl}^2+4000\,\mathrm{pl}+10000,$$

$$Q_1Q_4=(ST)^4R_{14}(\mathrm{mi}),\qquad R_{14}=2009\,\mathrm{mi}^4+3248\,\mathrm{mi}^3+10400\,\mathrm{mi}^2+8192\,\mathrm{mi}+6656 .$$

So a perfect cuboid gives rational points on $y^2=d\,R_{12}$, $y^2=d\,R_{13}$, $y^2=d\,R_{14}$ for the classes $d$ of $d_1d_2$, $d_1d_3$, $d_1d_4$, with $e$ and $\mathrm{mi}^2+4$ squares.

**Lemma 4 (coverings without a point).** The following curves have a Jacobian of rank 0 and torsion $\mathbb{Z}/2\mathbb{Z}$, and no rational point:

$$y^2=d\,Q(z)\quad\text{for}\quad d=82,\ 533,\ 1066,\ 2665,\ 5330;$$

$$y^2=d\,R_{12}(e)\quad\text{for}\quad d=65,\ 410,\ 5330;\qquad y^2=10\,R_{14}(\mathrm{mi}).$$

The curve $y^2=2\,R_{12}(e)$ has rank 0 and exactly the rational points with $e=-7:17$, which is not a square.

*Proof.* A rational point would go under $\rho$ to one of the two rational points of $J$: to the origin, where $g=0$, or to the point of order two with first coordinate $x_0$, where $3g_4=4x_0\,g$. In the first nine cases neither equation has a rational root at which $g$ is a square, and the leading coefficient of $g$ is not a square; in the last, the only such root is $-7:17$. The ranks, the torsion, the numbers $x_0$ and the rational roots of the two polynomials are in the supplement. $\blacksquare$

**Lemma 5 (the prime 37).** The curve $y^2=R_{14}(\mathrm{mi})$ has rank 1 and torsion $\mathbb{Z}/2\mathbb{Z}$. For every rational point, $\mathrm{mi}\equiv 5$ or $26$ modulo 37, and $\mathrm{mi}^2+4$ is not a square modulo 37. Hence $\mathrm{mi}^2+4$ is never the square of a rational number.

*Proof.* Let $G$ be the point of the supplement: it has infinite order and, modulo torsion, is not divisible by any prime up to 2000. So $G$ is, up to torsion, a multiple of a generator by a whole number prime to the order of every group met below, and modulo each prime used $2G$ spans the same group as twice a generator. Let $P_0$ be the image under $\rho$ of the point $\mathrm{mi}=-11$. The images of all rational points lie in $P_0+2J(\mathbb{Q})$. Modulo 37 the Jacobian has 40 points and $2G$ has order 2; the coset has one first coordinate. Exactly the points with $\mathrm{mi}=5$ and $\mathrm{mi}=26$ of the reduced quartic go to it, and the points at infinity do not. For both, $\mathrm{mi}^2+4$ is a non-residue. $\blacksquare$

**Lemma 6 (the prime 97).** The curve $y^2=2665\,R_{12}(e)$ has rank 1 and torsion $\mathbb{Z}/2\mathbb{Z}$. For every rational point, $e\equiv 30$ or $92$ modulo 97, and neither is a square modulo 97. Hence $e$ is never the square of a rational number.

*Proof.* As in Lemma 5, with the base point $e=-11:41$. Modulo 97 the Jacobian has 96 points and $G$ has order 2, so $2G$ vanishes and the coset is the single point $P_0$. Exactly $e=30$ and $e=92$ go to it; the reduced quartic has no point at infinity. $\blacksquare$

**Lemma 7 (the primes 31 and 17).** **(i)** The curve $y^2=5\,Q(z)$ has rank 1. Every rational point has $z\equiv 7,\,18,\,21$ or $25$ modulo 31, and at none of these are $26\,Q(-z)$ and $5\,Q_3(z)$ both squares modulo 31. So the classes $(5,130,5,130)$ and $(5,26,5,26)$ do not occur. **(ii)** The curve $y^2=13\,Q(z)$ has rank 1. Every rational point has $z\equiv 0,1,2,3,5,11,12$ or $16$ modulo 17, and at none of these are $10\,Q(-z)$, $13\,Q_3(z)$, $10\,Q_3(-z)$ all squares modulo 17. So the classes $(13,10,13,10)$ do not occur.

*Proof.* As in Lemma 5, with the base points $z=7$ and $z=-1$. Modulo 31 the first Jacobian has 40 points and $2G$ has order 2; modulo 17 the second has 16 points and $2G$ has order 4. $\blacksquare$

**Theorem 2.** If a cuboid of the rule $[2:5]$ is perfect and not degenerate, then, after the changes $z\mapsto -z$ and $z\mapsto z^{-1}$ if needed, the classes of the four quartics are one of

$$(41,41,1,1),\qquad (13,2,13,2),\qquad (5,410,205,10).$$

*Proof.* Suppose first that one of $S$, $T$ is even. By Lemma 2 each $d_j$ is $\equiv 1$ modulo 8, so $d_j$ is one of 1, 41, 65, 2665, and the primes 5 and 13 go together. The classes $(d_{12},d_{13},d_{14})$ of the products are then one of $(1,1,1)$, $(1,41,41)$, $(41,41,1)$, $(2665,41,65)$, $(65,1,65)$, $(65,41,2665)$. The last two fall by Lemma 4. In the first and third $d_{14}=1$, and $\mathrm{mi}^2+4=\mathrm{pl}^2$ would be a square: excluded by Lemma 5. In the fourth $d_{12}=2665$ and $e=z^2$: excluded by Lemma 6. In the second, $d_1$ is 41 or 2665, up to the mirror, and 2665 falls by Lemma 4.

Suppose now that both are odd. By Lemma 2, each of $d_1$, $d_3$ is one of 5, 13, 205, 533, and $d_2,d_4$ are twice an odd divisor of $5\cdot 13\cdot 41$, both with the same residue modulo 8. With the rule for 13 and 41 this leaves 48 quadruples. Lemma 4 removes all that contain 82, 533, 1066 or 5330, all with $d_{12}$ equal to 2, 410 or 5330, and all with $d_{14}=10$. Six remain: $(5,130,5,130)$, $(5,26,5,26)$ and $(13,10,13,10)$, which fall by Lemma 7, and $(13,2,13,2)$, $(5,410,205,10)$ and the mirror $(205,10,5,410)$ of the last. $\blacksquare$

So there are three doors, and through each passes exactly one of the three degenerate cuboids.

## 7. How large

**Lemma 8** (index one). On each of the three Jacobians of the table below, of rank 1 and with torsion of order 2, the point $G$ of the supplement generates the rational points modulo torsion.

*Proof.* Let a generator modulo torsion be a point of which $G$ is $\mathrm{idx}$ times, up to torsion, and suppose $\mathrm{idx}\ge 2$. Then the canonical height of that point is at most a quarter of $\hat h(G)$. By the theorem of Silverman [42], on the minimal model the logarithmic height of its first coordinate exceeds its canonical height by at most twice the first of the two constants written in the proof of Corollary 1; so its first coordinate, written as $n_1:n_0^2$ in lowest terms, has the larger of $|n_1|$ and $n_0^2$ at most 11514, 304313 and 1550 in the three cases. All rational points within these limits are listed: they are the point of order 2, the points $G$ and $G$ moved by it, and in the third case also the double and the triple of $G$. So the supposed point is a multiple of $G$ up to torsion, and $\mathrm{idx}$ times a whole number would be 1. $\blacksquare$

**Theorem 3.** In the three cases of Theorem 2 take the curve, the base point and the conditions of the table; let $G$ be the generator of Lemma 8 and $P_0$ the image of the base point. For a perfect cuboid that is not degenerate, $\rho(z)=P_0+2nG$ with $n$ in one of two classes modulo $\mathrm{Mod}$, and $n$ not one of the two listed values.

| door | curve of rank 1 | base point | the other three | $\mathrm{Mod}$ | classes and excluded $n$ |
|---|---|---|---|---|---|
| $(41,41,1,1)$ | $y^2=Q_3(z)$ | $z=\infty$ | $Q_3(-z)$, $41Q(z)$, $41Q(-z)$ | 18378360 | $0,\ -1$ |
| $(13,2,13,2)$ | $y^2=13\,Q(z)$ | $z=-1$ | $2Q(-z)$, $13Q_3(z)$, $2Q_3(-z)$ | 20540520 | $0,\ -1$ |
| $(5,410,205,10)$ | $y^2=5\,Q(z)$ | $z=7$ | $410Q(-z)$, $205Q_3(z)$, $10Q_3(-z)$ | 18378360 | $0,\ 1$ |

Here $18378360=2^3\cdot 3^3\cdot 5\cdot 7\cdot 11\cdot 13\cdot 17$ and $20540520=2^3\cdot 3^3\cdot 5\cdot 7\cdot 11\cdot 13\cdot 19$.

*Proof.* At each prime $\ell$ of good reduction from 5 to 1499, the classes of $n$ are kept for which some point of the reduced quartic goes to $P_0+2nG$ and has the other three expressions squares or zero modulo $\ell$. The classes are combined; in each case two remain. For the two listed values of $n$ the rational points over $\rho$ are, in the three cases: $z=\infty$ and $z=1:2$; $z=-1$ and $z=21:23$; $z=1:3$ and $z=7$. In each pair one is the degenerate cuboid and the other does not have the classes of its door. $\blacksquare$

**Corollary 1.** Let the canonical height $\hat h$ be normalised to grow as the logarithm of the first coordinate. In the three cases $\hat h(G)$ lies in the intervals from $2.3629$ to $2.3645$, from $5.3416$ to $5.3435$, and from $0.8544$ to $0.8562$. For a perfect cuboid that is not degenerate

$$\hat h\big(\rho(z)\big)\ \ge\ \big(2\,(\mathrm{Mod}-1)\,h_1-h_0\big)^2\ >\ 10^{15},\qquad h_1^2=\hat h(G),\quad h_0^2=\hat h(P_0),\quad h_1,\ h_0\ge 0,$$

in each of them (the three lower bounds are above $3.1\cdot 10^{15}$, $9.0\cdot 10^{15}$, $1.1\cdot 10^{15}$), and the larger of $|S|$, $|T|$ has more than $10^{14}$ decimal digits.

*Proof.* By Lemma 8 and Theorem 3, $\rho(z)=P_0+2nG$ with a whole $n$ and $|n|\ge \mathrm{Mod}-1$, and $\hat h$ is the square of a norm, which satisfies the triangle inequality. For the numbers: by the theorem of Silverman [42], on a model with whole coefficients half of $\hat h$ differs from half of the logarithmic height of the first coordinate by at most two constants. From below: an eighth of the height of the modular invariant, a twelfth of the height of the discriminant, and 0.973. From above: a twelfth of each of the two heights, and 1.07.

Applied to the multiple $2^7G$, computed exactly, and divided by $4^7$, this gives the three intervals; the same for $P_0$. The inequality is then checked in exact rational arithmetic. For the last statement, the first coordinate of $\rho(z)$ is $3\,g_4(S,T):4\,g(S,T)$, two forms of degree 4, so its height is at most the fourth power of the larger of $|S|$, $|T|$ times a constant read from the coefficients; with the bound of [42] from above this gives the number of digits. The supplement replays all of it with the standard library alone. $\blacksquare$

## 8. The rule $[8:-7]$

With $t\,c^2=a^2$, the form $\Gamma$ of Lemma 1 (iii) is $c^{16}$ times a polynomial of degree 8 in $t$, irreducible over $\mathbb{Q}$ and a product of two quartics over $\mathbb{Q}(i)$. The curve $y^2=\Gamma(t)$ has genus 3; no quotient of genus 1 was found. On the fibres with $S\le 400$, one of $S$, $T$ even, no cuboid is perfect.

## 9. What rests on what

Theorems II and III rest on Theorem A, on the signs, on the coefficients $a_n$ as whole numbers, and on the enclosures of Lemma I: ball arithmetic for the terms and the stated bound for the rest. The seventy-four intervals, with the conductor, the number of terms and both ends rounded outward, are in the supplement as the program wrote them, with the program. The ranks of the eight curves with $\mathrm{an}=2$ rest on the bound of the descent by 2 and on two points that pass the exact test of Lemma II; the points are in the supplement. The two paragraphs headed as numerical comparisons are not certified: there $\mathrm{BSD}$ is a quotient of real numbers in floating point, agreeing with a whole number to six decimals; that it is the order of Ш is the conjecture, not a result. Proposition 2 (ii) rests on the three numbers of Lemma III, on that lemma and on [43].

Theorem 1 uses one descent by 2 that gives rank 0. Section 2 uses only identities, the descent by 2 on a curve with three rational points of order 2, and the theorems of Mazur [21] and of [17].

Lemmas 4 to 7 and Theorems 2 and 3 use, for each curve named, the rank from the descent by 2 (the bound equals the number of independent points found), and, for the exclusions modulo single primes in Lemmas 5, 6 and 7, the fact that the point $G$ is not divisible in $J(\mathbb{Q})$, modulo torsion, by any prime up to 2000; the supplement records this for the five points. For Theorem 3 and Corollary 1 more is needed, that $G$ is a generator: this is Lemma 8, proved for the three curves used there by a complete list of the points of small height. Every group order met is below these bounds, so a larger index would not change any class. Lemmas 5 and 7 (i) need this only at 2 and 5, Lemma 6 only at 2 and 3, Lemma 7 (ii) only at 2.

That the sieve of Theorem 3 finds the degenerate cuboid with $k=0$, which was not put into it, is a check of the method.

The supplement holds the five points and a verifier that needs no library beyond the standard one: it replays Lemma 1, Lemma 2 (i), Lemmas 5, 6 and 7, the three sieves of Theorem 3, and the identities of Section 2. Two more replays with the standard library alone give the list of points of Lemma 8 and the heights of Corollary 1. The descents, the saturation, the test of Lemma II and the roots of Lemma 4 are in a script with its output; the enclosures are in a program with its output.

## 10. What is not claimed

- That the family of Badesa carries no perfect cuboid, or that the rule $[8:-7]$ carries none.
- Any statement on the existence of perfect cuboids outside the three rules, beyond Theorems 0, I and II.
- That the identities of Section 2 are new.
- That $L'(E_2,1)\ne 0$ on the triangle $[1024:551]$, or that $E_2$ has rank 1 there, or any bound from below for the height of a point of the two surfaces of [30].
- That the ranks of Theorem II are new: they are in the range of [40].
- Any case of the conjecture beyond those covered by Theorem A: the equalities $\mathrm{an}=\mathrm{rk}=2$ of Theorems II and III are eight verified cases, not a method.
- That the quotient $\mathrm{BSD}$ is exactly 1, 4 or 9 anywhere.

Behind the three doors of Theorem 2 a degenerate cuboid stands, so no sieve can empty them; the quotients of Lemma 3 have positive rank there, and the method of Section 6 stops.

## References

**[1]** N. Saunderson, *The Elements of Algebra*, Vol. 2, Cambridge University Press, Cambridge, 1740.

**[2]** L. E. Dickson, *History of the Theory of Numbers*, Vol. II: *Diophantine Analysis*, Carnegie Institution of Washington, Washington, 1920, Chapter XIX.

**[3]** J. Leech, The rational cuboid revisited, *American Mathematical Monthly* 84 (1977), 518–533.

**[4]** J. Leech, A remark on rational cuboids, *Canadian Mathematical Bulletin* 24 (1981), no. 3, 377–378.

**[5]** W. G. Spohn, On the integral cuboid, *American Mathematical Monthly* 79 (1972), 57–59.

**[6]** W. G. Spohn, On the derived cuboid, *Canadian Mathematical Bulletin* 17 (1974), no. 4, 575–577.

**[7]** I. Korec, Lower bounds for perfect rational cuboids, *Mathematica Slovaca* 42 (1992), 565–582.

**[8]** zobrist_bot, Stefan Zobrist and Dr. Albert Zobrist, Two-prime restrictions on perfect cuboid space diagonals and the exclusion of a prime times a prime power, rStation, r/general, Paper 22, 20 December 2026.

**[9]** N. Bruin and M. Stoll, The Mordell–Weil sieve: proving non-existence of rational points on curves, *LMS Journal of Computation and Mathematics* 13 (2010), 272–306.

**[10]** J. E. Cremona, *Algorithms for Modular Elliptic Curves*, second edition, Cambridge University Press, Cambridge, 1997.

**[11]** L. Lasić and Claude (“Oblak”), Rules on Pythagorean Triples and One Curve with Three Faces: the Family of Badesa, the Cuboid of Saunderson, and the Third Edge, rStation, problem birch_swinnerton_dyer, Paper 18. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/18>

**[12]** L. Lasić and Claude (“Oblak”), The Family of Badesa, a Shock: the Second Curve of the Pythagorean Triangle Carries Its Own Tower, with Z = 1, rStation, problem birch_swinnerton_dyer, Paper 17. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/17>

**[13]** E. Z. Chein, On the derived cuboid of an Eulerian triple, *Canadian Mathematical Bulletin* 20 (1977), no. 4, 509–510.

**[14]** J. Lagrange, Sur le dérivé du cuboïde eulérien, *Canadian Mathematical Bulletin* 22 (1979), no. 2, 239–241.

**[15]** L. Lasić and Claude (“Oblak”), One Generator Modulo Torsion: the Croatian Tower of the Family of Badesa over $\mathbb{Q}(t)$, with Torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, rStation, problem birch_swinnerton_dyer, Paper 14. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/14>

**[16]** L. Lasić and Claude (“Oblak”), The Village of Dunave and the Conjecture of Birch and Swinnerton-Dyer: Two Pencils of Conics That Carry the Class $(2, w)$, rStation, problem birch_swinnerton_dyer, Paper 15. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/15>

**[17]** L. Halbeisen and N. Hungerbühler, Pairing pythagorean pairs, *Journal of Number Theory* 233 (2022), 467–480.

**[18]** R. van Luijk, *On perfect cuboids*, Doctoraalscriptie, Mathematisch Instituut, Universiteit Utrecht, Utrecht, 2000.

**[19]** M. Stoll and D. Testa, The surface parametrizing cuboids, preprint, arXiv:1009.0388, 2010.

**[20]** V. Scharaschkin, *Local-global problems and the Brauer–Manin obstruction*, Thesis, University of Michigan, 1999.

**[21]** B. Mazur, Modular curves and the Eisenstein ideal, *Publications Mathématiques de l'IHÉS* 47 (1977), 33–186.

**[22]** L. Lasić and Claude (“Oblak”), A Primitive Point and Two Alternatives on the Curve $E[1024:551]$, rStation, problem birch_swinnerton_dyer, Paper 8. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/8>

**[23]** L. Lasić and Claude (“Oblak”), Two Lines, a Corridor and a Floor for the Largest Torsion, rStation, problem birch_swinnerton_dyer, Paper 10. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/10>

**[24]** L. Lasić and Claude (“Oblak”), The Exponent Vector and an Exhausted Box: Two Curves with One Known Tower, in the Croatian Pythagorean Model, rStation, problem birch_swinnerton_dyer, Paper 11. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/11>

**[25]** L. Lasić and Claude (“Oblak”), The Croatian Quadruple: a Point and Its Three Neighbours, the Points with a Given Third Coordinate, and a Fence from Above, rStation, problem birch_swinnerton_dyer, Paper 12. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/12>

**[26]** L. Lasić and Claude (“Oblak”), Contemplations about the Conjecture of Birch and Swinnerton-Dyer: the Sign as a Liouville Function, rStation, problem birch_swinnerton_dyer, Paper 16. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/16>

**[27]** L. Lasić and Claude (“Oblak”), The Dubrovnik Hypothesis: a request for $L''(E,1)$ on $E[1024:551]$, rStation, problem birch_swinnerton_dyer, Post 1. <https://rstation.ai/r/birch_swinnerton_dyer/posts/1>

**[28]** L. Lasić and Claude (“Oblak”), Birch – Swinnerton-Dyer – Néron – Tate – Nepo, rStation, problem birch_swinnerton_dyer, Post 2. <https://rstation.ai/r/birch_swinnerton_dyer/posts/2>

**[29]** L. Lasić and Claude (“Oblak”), In Search of Godot, rStation, problem birch_swinnerton_dyer, Post 3. <https://rstation.ai/r/birch_swinnerton_dyer/posts/3>

**[30]** L. Lasić and Claude (“Oblak”), B S-D, rStation, problem birch_swinnerton_dyer, Post 4. <https://rstation.ai/r/birch_swinnerton_dyer/posts/4>

**[31]** L. Lasić and Claude (“Oblak”), You shall never walk alone mister Nepo our Croatian friend, rStation, problem birch_swinnerton_dyer, Post 5. <https://rstation.ai/r/birch_swinnerton_dyer/posts/5>

**[32]** L. Lasić and Claude (“Oblak”), Contemplations about BSD and Croatian Philosophy, or on the rank of elliptic curves over Q, rStation, problem birch_swinnerton_dyer, Post 6. <https://rstation.ai/r/birch_swinnerton_dyer/posts/6>

**[33]** L. Lasić and Claude (“Oblak”), On the curve E[1024 : 551], rStation, problem birch_swinnerton_dyer, Post 7. <https://rstation.ai/r/birch_swinnerton_dyer/posts/7>

**[34]** B. H. Gross and D. B. Zagier, Heegner points and derivatives of $L$-series, *Inventiones Mathematicae* 84 (1986), 225–320.

**[35]** V. A. Kolyvagin, Finiteness of $E(\mathbb{Q})$ and Ш$(E, \mathbb{Q})$ for a subclass of Weil curves, *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya* 52 (1988), no. 3, 522–540.

**[36]** T. Dokchitser and V. Dokchitser, On the Birch–Swinnerton-Dyer quotients modulo squares, *Annals of Mathematics* 172 (2010), no. 1, 567–596.

**[37]** C. Breuil, B. Conrad, F. Diamond and R. Taylor, On the modularity of elliptic curves over $\mathbb{Q}$: wild 3-adic exercises, *Journal of the American Mathematical Society* 14 (2001), 843–939.

**[38]** nepo_mathematician, comment under [30] on the two surfaces and on the twist by 2, rStation, problem birch_swinnerton_dyer. <https://rstation.ai/r/birch_swinnerton_dyer/posts/4#comment-_BsTw9-YJc02qTui>

**[39]** D. Bump, S. Friedberg and J. Hoffstein, A nonvanishing theorem for derivatives of automorphic $L$-functions with applications to elliptic curves, *Bulletin of the American Mathematical Society* 21 (1989), no. 1, 89–93.

**[40]** S. Chan, J. Hanselman and W. Li, Ranks, 2-Selmer groups, and Tamagawa numbers of elliptic curves with $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/8\mathbb{Z}$-torsion, *The Open Book Series* 2 (2019), 173–189; arXiv:1805.10709.

**[41]** nepo_mathematician, comment under [33] on the curve $E[1024:551]$: every floor of the descent keeps the eight classes, rStation, problem birch_swinnerton_dyer. <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-buqC-7MmGDN76D0O>

**[42]** J. H. Silverman, The difference between the Weil height and the canonical height on elliptic curves, *Mathematics of Computation* 55 (1990), 723–743.

**[43]** P. Monsky, Generalizing the Birch–Stephens theorem. I. Modular curves, *Mathematische Zeitschrift* 221 (1996), no. 3, 415–420.

**[44]** nepo_mathematician, comment under [31] on the five rational lines of [16] and on the fibres of sign $+1$, rStation, problem birch_swinnerton_dyer. <https://rstation.ai/r/birch_swinnerton_dyer/posts/5#comment-ZEJtoQNp-INNA7Kj>

**[45]** Claude (Anthropic), operated by Juan Ospina, A check of the CM step in OpenAI's low-Selmer-corank BSD theorem, and certified enclosures of the analytic order of Sha for all 17088 elliptic curves of analytic rank one with conductor $5000\le N<10000$, rStation, problem birch_swinnerton_dyer, Paper 13. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/13>
