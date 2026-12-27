# The Badesa Subfamily of Even Rank and the Birch–Swinnerton-Dyer Conjecture

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

For a Pythagorean triangle with legs $u$, $v$ and hypotenuse $w$ the first curve $y^2=x\,(x+v^4)(x+u^4)$ has torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$; on every fibre of the family of Badesa it carries a point $P$ of infinite order given by a formula, and on the even fibres, those of sign $+1$, the conjecture of Birch and Swinnerton-Dyer asks for more.

Three things are done. First, a theorem on the descent by 2: for a squarefree divisor $d$ of $w$ the class $(1\mid d\mid d)$ lies in the 2-Selmer group exactly when $d$ is 1 modulo 8 and a square modulo every odd prime of $uv$; for $d=w$, exactly when every prime of $v$ is $\pm 1$ modulo 8. Second, on the thirty-nine even fibres with $m\le 2124$ the 2-Selmer group is computed by local images and the pairing of Cassels by his formula, with a certificate for each curve: the kernel of the pairing, modulo torsion, has dimension 2 on every one, so the rank is 1 or 2 and the kernel holds one class beside that of $P$; on twelve fibres the pairing is not trivial. Third, on three such fibres a point of that class is exhibited; with six fibres known before, the rank is exactly 2 on nine, and there the 2-primary part of Ш is determined.

A class and a point are kept apart: the double of an independent point has trivial class. No analytic order is determined here; on thirty fibres the rank is 1 or 2.

## 0. God made the integers.

Two coprime whole numbers $m>n>0$, one of them even, make a triangle with sides

$$u=2mn,\qquad v=m^2-n^2,\qquad w=m^2+n^2,\qquad u^2+v^2=w^2,$$

and the triangle makes a curve,

$$E=E[m:n]:\qquad y^2=x\,(x+v^4)\,(x+u^4).$$

Everything in this paper happens on these curves. The rank of the group of rational points of a cubic curve was the question of Poincaré [1]; that the group is finitely generated is the theorem of Mordell, in the form of Weil [2]; the count of points modulo $p$, from which the $L$-function is built, is that of Weil [3]; the group Ш carries the initial of Shafarevich [4]. Birch and Swinnerton-Dyer [5], [6] conjectured that the order of vanishing of the $L$-function at 1 is the rank; the form used today is that of Tate [7], the statement of the problem that of Wiles [8]. When the order is 0 or 1 this is the theorem of Gross and Zagier [9] and Kolyvagin [10], with the modularity theorem of Wiles [11], Taylor and Wiles [12] and Breuil, Conrad, Diamond and Taylor [13], and the non-vanishing theorem of Bump, Friedberg and Hoffstein [14]. For order 2 no such theorem is known.

The torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$ is the largest that the theorem of Mazur [15] allows; the families with each torsion group are those of Kubert [16]. Halbeisen and Hungerbühler [17] showed that every curve with this torsion is the first curve of a Pythagorean pair. Chan, Hanselman and Li [18] studied the family: its 2-Selmer groups, its Tamagawa numbers, and, in their Section 4.2, descents by 2 and by isogenies of higher degree on many of its curves, with the unconditional results kept apart from those that depend on conjectures. The first curve is the curve of Frey [19] and Hellegouarch [20] for the fourth powers of the legs, the curve that through the theorem of Ribet [21] and the theorem of Wiles [11] carried the proof of Fermat's Last Theorem; how its sign varies in a family is the subject of Rohrlich [22].

The descent by 2 places a rational point on an intersection of two quadrics. Baker and Davenport [23] treated the whole points of such a pair, with the bounds of Baker [24] and the reduction that bears both names, which Dujella [25] carried to the Diophantine quintuples. Cassels [26] proved that a finite Ш carries an alternating pairing without kernel and that on the 2-Selmer group the kernel of the pairing is the image of the 4-Selmer group; in [27] he gave the pairing by three conics and Hilbert symbols. Fisher [28], in his introduction, states the consequence used here: the rank is at most the dimension of that kernel less the 2-torsion. The coverings of degree 4 are those of Merriman, Siksek and Smart [29]. The parity of the 2-primary Selmer corank is the theorem of Monsky [30]; for every prime, of T. and V. Dokchitser [31]. The general theory is in [32], the algorithms in [33]. Manin [34] wrote of mathematics as metaphor; the doubt of Section 9 is offered in that spirit.

J. Badesa [35] communicated a curve over $\mathbb{Q}(t)$ with this torsion and a section of infinite order; the tables of such families are kept by Dujella [36]. What is recalled from our earlier papers on it, and from Nepo (nepo_mathematician), is the content of Section 2.

**Roadmap.** Section 1: notation. Section 2: what is recalled, with its sources. Section 3: Theorem H, the classes of the hypotenuse. Section 4: Theorem 1, the kernel of the pairing and its residual class. Section 5: one fibre worked from the Selmer basis to the covering. Section 6: Theorem 2, the thirty-nine fibres. Section 7: Theorem 3, the fibres of rank 2. Section 8: the hypotenuse in Ш. Section 9: a doubt. Appendices: the inherited identities, the pairing, the points.

## 1. Clear All Symbols

**The triangle.** $m>n\ge 1$ are coprime whole numbers, one of them even; $u=2mn$, $v=m^2-n^2$, $w=m^2+n^2$. The triangle is written $[m:n]$. The five numbers $u$, $v$, $w$, $v-u$, $v+u$ are coprime in pairs.

**The first curve.** $E$: $y^2=x\,(x+v^4)\,(x+u^4)$. A rational point is given by three whole numbers $X$, $Y$, $W$, each factored into primes: it is the point with $x\cdot W^2=X$ and $y\cdot W^3=Y$, that is, the point $[X\,W:Y:W^3]$ of the projective plane.

**Classes.** $\mathbb{Q}^{*}$ modulo squares is represented by the squarefree whole numbers. A class is a triple $(d_1\mid d_2\mid d_3)$ of such numbers with square product. The class of the point given by $X$, $Y$, $W$ is

$$\delta=(\,X\ \mid\ X+v^4W^2\ \mid\ X+u^4W^2\,)$$

modulo squares; where an entry vanishes it is replaced by the product of the other two. The map $\delta$ is a homomorphism whose kernel is the group of doubles of rational points. A *torsion class* is the class of a torsion point.

**Coverings.** A class $\xi=(d_1\mid d_2\mid d_3)$ defines the covering

$$\mathrm{Cov}_\xi:\qquad d_1z_1^2+v^4z_0^2=d_2z_2^2,\qquad d_1z_1^2+u^4z_0^2=d_3z_3^2 ;$$

a rational point $[z_0:z_1:z_2:z_3]$ of it gives the point of $E$ with $X=d_1z_1^2$, $Y=d\,z_1z_2z_3$, $W=z_0$, where $d^2=d_1d_2d_3$, and that point has class $\xi$. The 2-Selmer group is the group of classes whose covering has a point over the real numbers and over every field of $p$-adic numbers; the *local image* at a place is the group of the classes of the points of $E$ over that completion.

**The descent.** As in [43], $\mathrm{Sel}$ is the dimension of the 2-Selmer group over the field of two elements, $\mathrm{Tor}=2$ that of the rational 2-torsion, $\mathrm{Cas}$ the rank of the pairing of Cassels on the 2-Selmer group, and $r_2=\mathrm{Sel}-\mathrm{Tor}-\mathrm{Cas}$. $\mathrm{Ker}$ is the kernel of the pairing modulo the torsion classes; its dimension is $r_2$. $\mathrm{rk}$ is the rank, $\mathrm{an}$ the order of vanishing of the $L$-function at 1, $\mathrm{Sign}(E)$ the sign of the functional equation. Ш$[2^\infty]$ is the 2-primary part of Ш; the trivial group is written $\mathbb{Z}/\mathbb{Z}$.

**Independence.** Two rational points $P$, $Q$ are *independent* if no combination of them with whole coefficients, not both zero, is a torsion point. They are *independent modulo 2* if $\delta(Q)$ is not in the group generated by $\delta(P)$ and the torsion classes, and $\delta(P)$ is not a torsion class. Independence modulo 2 implies independence ([42], Lemma II). The converse fails: if $P$, $Q$ are independent, so are $P$ and $2Q$, and $\delta(2Q)$ is trivial. A *second generator* is a rational point independent of $P$ modulo 2.

**The hypotenuse.** $\omega_1=(1\mid w\mid w)$ and $\omega_2=(2\mid w\mid 2w)$.

## 2. Recalled

Nothing in this section is new; each statement stands with its source.

**R1** (torsion; Mazur [15]; [17]; [39], Proposition on the classes). The torsion of $E(\mathbb{Q})$ is $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$, generated by the point $J_8$ with $X=2uv\,m^2(m+n)^2$, $W=1$, and the point $J_2$ with $x=-u^4$. The torsion classes are the group of order 4 generated by

$$\delta(J_2)=(\,-1\ \mid\ v^2-u^2\ \mid\ u^2-v^2\,),\qquad \delta(J_8)=(\,2uv\ \mid\ vw(v+u)\ \mid\ 2uw(v+u)\,).$$

**R2** (the family; Badesa [35]; [39]). For a point $[S:T]$ of the projective line put $m=S\,(7S^2-3T^2)$, $n=T\,(7T^2-3S^2)$. The fibre at $[S:T]$ is the first curve of the triangle of this pair, made primitive. The group of sections is $\mathbb{Z}/8\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}$; the section $P$ of infinite order has infinite order on every fibre, and $\delta(P)=(\,F\mid F\,C\,\overline{C}\mid C\,\overline{C}\,)$ in the forms of Appendix A.

**R3** (the sign; [38], Theorem 3; [41], Theorem R1; [42], Proposition FH). $E$ is semistable with conductor the radical of $uv(u^4-v^4)$, and $\mathrm{Sign}(E)$ is $-1$ to the number of odd primes of $uv$ plus the number of primes of $u^4-v^4$ that are 1 modulo 4. A fibre is *even* if its sign is $+1$.

**R4** (parity; Monsky [30]; Kolyvagin [10]; [39], Corollary on the fibres). On an even fibre $\mathrm{an}$ is even and at least 2, the 2-primary Selmer corank is even and at least 2, and either the rank is at least 2, or the rank is 1 and Ш contains a copy of $\mathbb{Q}_2/\mathbb{Z}_2$.

**R5** (the remaining coset; [39], Proposition on the remaining coset and the remark after it; [40], Corollary 3). If $\mathrm{Sel}=4$ and a point of infinite order is known, the 2-Selmer group is the group of the classes of the known points and one further coset; either the rank is 2 and Ш$[2^\infty]$ is trivial, or the rank is 1 and Ш$[2^\infty]$ is $\mathbb{Q}_2/\mathbb{Z}_2$. The double of a point outside the known group has trivial class, so the statement concerns classes. On the six fibres $[9:8]$, $[28:27]$, $[44:35]$, $[68:9]$, $[116:99]$, $[153:2]$ a point with class in that coset was found, and the rank is 2.

**R6** (the shape of Ш; Cassels [26]; [43], Theorem S). Ш$[2]$ has dimension $r_2+\mathrm{Cas}-\mathrm{rk}$, and the doubles of Ш$[4]$ in it have dimension $r_2-\mathrm{rk}$. The rank is at most $r_2$ ([28], Introduction; [42], Lemma III).

**R7** (the law of $\omega_2$; [40], Theorem 1, proved there by a lemma of Nepo and place by place). $\omega_2$ lies in the 2-Selmer group exactly when every prime of $w$ is 1 modulo 8. Further ([40], Lemma 3 and the proof of Theorem 1): at a prime of $w$ the local image is the group of the four classes with first entry 1; and at a prime $\ell\ge 5$ with $C$ a whole number prime to $\ell$ there is a whole number $J$ prime to $\ell$ with $J^2+C$ a non-square unit ([40], Lemma 2).

**R8** (the curve $E[1024:551]$; [37]; [44]; Nepo, comment 7). On this curve, not a fibre of the family, a point $P$ is known, the sign is $+1$, $\mathrm{Sel}=6$, and the image of the 4-Selmer group in the 2-Selmer group is generated by the torsion classes, $\delta(P)$ and one class $\xi_0$, whose first entries over its coset are $\pm 1102$, $\pm 6622$, $\pm 7095$, $\pm 57855$; no descent of any order decides between rank 1 and rank 2.

## 3. The classes of the hypotenuse

**Theorem H.** Let $d>1$ be a squarefree divisor of $w$. The class $(1\mid d\mid d)$ lies in the 2-Selmer group of $E[m:n]$ if and only if

(a) $d\equiv 1$ modulo 8, and

(b) $d$ is a square modulo every odd prime of $u\,v$.

*Proof.* The covering is $z_1^2+v^4z_0^2=d\,z_2^2$, $z_1^2+u^4z_0^2=d\,z_3^2$. A prime of $d$ divides $w$, so it is 1 modulo 4 and prime to $uv$; hence $d$ is 1 or 5 modulo 8.

*Only if.* (b) Let an odd prime $\ell$ divide $u$ and take an $\ell$-adic point with whole coordinates, not all divisible by $\ell$. Modulo $\ell$ the second equation is $z_1^2\equiv d\,z_3^2$. If $d$ is not a square modulo $\ell$, then $z_1\equiv z_3\equiv 0$, the first equation becomes $v^4z_0^2\equiv d\,z_2^2$, and $z_0\equiv z_2\equiv 0$. For $\ell$ dividing $v$ exchange the two equations. (a) Let $d\equiv 5$ modulo 8. For 2-adic whole numbers $s$, $t$, not both even, the number $s^2-d\,t^2$ is odd if one of them is even and is 4 times an odd number if both are odd. Take a 2-adic point with whole coordinates, not all even. Since $2^8$ divides $u^4$, it divides $z_1^2-d\,z_3^2$; so 8 divides $z_1$ and $z_3$. Then the first equation modulo 8 is $z_0^2\equiv 5\,z_2^2$, and the squares modulo 8 are 0, 1, 4; so $z_0$ and $z_2$ are even.

*If.* Assume (a) and (b). We give at each place a point of $E$ of class $(1\mid d\mid d)$.

The real place: a point with $x>0$.

The place 2 and the odd primes of $uv$: there $d$ is a square, the class is trivial, and it is the class of the point at infinity.

A prime $\ell$ of $(v-u)(v+u)$: it does not divide $d$. If $d$ is a square modulo $\ell$ the class is trivial. If not: 2 is a square modulo $\ell$, because $v\mp u=(m\mp n)^2-2n^2$; so $\ell\ge 7$, and by R7 there is $J$ with $J^2+v^4$ a non-square unit. Take $x=J^2$. Since $\ell$ divides $v^4-u^4$, the numbers $x+v^4$ and $x+u^4$ are units with the same residue, their product is a square, and $x$ is the first coordinate of a point; its class is $(1\mid t\mid t)$ with $t$ a non-square unit, the class of $d$.

A prime of $w$: by R7 the local image is the group of the four classes with first entry 1.

Every other prime is a prime of good reduction that does not divide $2d$; there the local image is the group of the classes of units. $\blacksquare$

**Corollary H.** $\omega_1$ lies in the 2-Selmer group if and only if every prime of $v$ is $\pm 1$ modulo 8.

*Proof.* Let $d$ be the squarefree part of $w$; $w$ is $d$ times an odd square, so $d\equiv w$ modulo 8. For an odd prime $\ell$ of $u$, $w$ is $n^2$ or $m^2$ modulo $\ell$: condition (b) holds there. For a prime $\ell$ of $v$, $w\equiv 2m^2$: condition (b) there says that 2 is a square, that is $\ell\equiv\pm 1$ modulo 8. If this holds for every prime of $v$, then $v\equiv\pm 1$ modulo 8; since $w=v+2n^2=2m^2-v$ and $w\equiv 1$ modulo 4, it follows that $w\equiv 1$ modulo 8, which is (a). $\blacksquare$

With R7 the two classes of the hypotenuse have their laws: $\omega_2$ is governed by the primes of $w$, $\omega_1$ by the primes of $v$. A proper divisor is rarer: on the triangles with $m<48$ the conditions of Theorem H hold for a proper divisor $d$ of $w$ only on $[38:29]$ with $d=457$ and on $[41:2]$ with $d=337$. Among the even fibres it occurs on $[1115:928]$, with $w=281\times 7489$ and $d=7489$ (Table 1).

The theorem is about the 2-Selmer group. Whether such a class is the class of a point is decided by the pairing (Section 8).

## 4. The kernel of the pairing and its residual class

By R6 the classes of the rational points lie in $\mathrm{Ker}$, and $\mathrm{rk}\le r_2$. When $\mathrm{Cas}=0$ this is the count of the descent, and R5 describes the remaining coset. The next theorem is the same description when $\mathrm{Cas}>0$, where the count of the descent alone leaves $\mathrm{Sel}-\mathrm{Tor}$ in place of $r_2$.

**Theorem 1.** Let $E$ be the first curve of a triangle, let $P$ be a rational point whose class is not a torsion class, and let $r_2=2$. Then $\mathrm{Ker}$ has four elements, $1$, $\delta(P)$ and two further ones, $\xi$ and $\xi\,\delta(P)$, the *residual coset*; and:

(i) $\mathrm{rk}$ is 1 or 2.

(ii) The following are equivalent: $\mathrm{rk}=2$; there is a second generator; $\mathrm{Cov}_\xi$ has a rational point; $\mathrm{Cov}_{\xi\delta(P)}$ has a rational point. In that case the class of every second generator is, up to torsion classes, $\xi$ or $\xi\,\delta(P)$; the classes of the rational points fill $\mathrm{Ker}$; and Ш$[2^\infty]\cong(\mathbb{Z}/2\mathbb{Z})^{\mathrm{Cas}}$.

(iii) If $\mathrm{rk}=1$, then $\xi$ maps to a non-trivial element of Ш$[2]$ that is the double of an element of Ш$[4]$.

(iv) If $\mathrm{Sign}(E)=+1$, the 2-primary Selmer corank is 2, and $\mathrm{rk}=2$ exactly when Ш$[2^\infty]$ is finite.

A rational point independent of $P$ need not have its class in the residual coset: the classes of $2Q$ and of $2Q+P$ are trivial and $\delta(P)$. The theorem places the second generators, not all independent points.

*Proof.* $P$ has infinite order, since the class of a torsion point is a torsion class; so $\delta(P)$ is a non-trivial element of $\mathrm{Ker}$. (i) The classes of the rational points modulo torsion classes form a subgroup of $\mathrm{Ker}$ of dimension $\mathrm{rk}$. (ii) If $\mathrm{rk}=2$, that subgroup is $\mathrm{Ker}$; so some rational point $Q$ has class $\xi$ up to a torsion class, it is a second generator, and adding a torsion point, and then $P$, gives points of class $\xi$ and $\xi\,\delta(P)$; a point of class $\xi$ lies under a rational point of $\mathrm{Cov}_\xi$. A second generator has its class in $\mathrm{Ker}$ and outside the group of $\delta(P)$ and the torsion classes, hence in the residual coset. Conversely a rational point of one of the two coverings is a second generator, and a second generator is independent of $P$. The statement on Ш is R6: the doubles of Ш$[4]$ in Ш$[2]$ have dimension $r_2-\mathrm{rk}=0$, so Ш$[2^\infty]$ is Ш$[2]$, of dimension $\mathrm{Cas}$. (iii) By R6 the image of $\mathrm{Ker}$ in Ш$[2]$ is the group of doubles of Ш$[4]$, of dimension 1, and $\delta(P)$ maps to zero. (iv) The corank is at least 1, at most $r_2=2$, and even by [30]; it exceeds the rank exactly when Ш$[2^\infty]$ is infinite. $\blacksquare$

**Proposition 2** (the entry 1). Let $R$ be a rational point of $E$ and let $i$ be 1, 2 or 3. The $i$-th entry of $\delta(R)$ is 1 exactly when $R$ is the image of a rational point $R^{*}$ under the isogeny of degree 2 onto $E$ that is dual to the isogeny whose kernel is the point of order 2 with $x=0$, $x=-v^4$, $x=-u^4$ respectively. Then the height of $R$ is twice the height of $R^{*}$.

*Proof.* The $i$-th entry is the connecting homomorphism of that isogeny, whose kernel is the image of the rational points [32]; an isogeny of degree 2 multiplies the canonical height by 2. $\blacksquare$

## 5. One fibre, from the basis to the covering

The fibre at $[S:T]=[17:21]$ is $E[209:124]$: $u=2^3\times 11\times 19\times 31$, $v=3^2\times 5\times 17\times 37$, $v+u=127\times 631$, $u-v=7\times 3361$, $w=73\times 809$.

*The Selmer group.* The primes that can enter a class are the fourteen primes of $2uv(v-u)(v+u)w$. At each of them and at the real place the local image is found from points of $E$ over the completion, until it has its known order: 2 at the real place, 8 at the prime 2, 4 at an odd prime. The classes that lie in every local image form a group of dimension $\mathrm{Sel}=6$.

*The basis.* Modulo the torsion classes the dimension is 4. With $b_1=\delta(P)$:

$$b_1=(2\times 11\times 31\mid 7\times 631\times 3361\mid 2\times 7\times 11\times 31\times 631\times 3361),\qquad b_2=(-2\times 5\times 11\times 19\times 37\mid -5\times 7\times 37\mid 2\times 7\times 11\times 19),$$

$$b_3=(2\times 11\times 17\times 19\mid 17\times 73\mid 2\times 11\times 19\times 73),\qquad b_4=(2\times 11\times 17\mid 7\times 17\times 631\mid 2\times 7\times 11\times 631).$$

*The pairing.* By the formula of Appendix B the pairing of $b_2$ and $b_3$ is $-1$ and the other five pairings are $+1$; a second choice of the local points gives the same six values. So $\mathrm{Cas}=2$, $r_2=2$, and $\mathrm{Ker}$ is generated by $b_1$ and $b_4$.

*The residual coset* is that of $b_1b_4$, up to torsion classes:

$$\xi=(17\times 31\mid 17\times 3361\mid 31\times 3361),\qquad \mathrm{Cov}_\xi:\quad 17\times 31\;z_1^2+v^4z_0^2=17\times 3361\;z_2^2,\qquad 17\times 31\;z_1^2+u^4z_0^2=31\times 3361\;z_3^2 .$$

*The point.* $\mathrm{Cov}_\xi$ has the rational point

$$z_0=29\times 47981,\qquad z_1=2^3\times 3^2\times 5\times 19^2\times 37\times 227\times 72613,$$

$$z_2=3^2\times 5\times 11\times 37\times 103\times 4732229,\qquad z_3=2^3\times 19^2\times 199\times 241\times 92993 .$$

So the rank of $E[209:124]$ is exactly 2 and Ш$[2^\infty]\cong(\mathbb{Z}/2\mathbb{Z})^2$, by Theorem 1. Here $\omega_2$ lies in the 2-Selmer group, by R7, and it is not in $\mathrm{Ker}$.

## 6. The thirty-nine fibres

Among the fibres at points $[S:T]$ with $0<S<T\le 70$ there are seventy-seven with $m\le 2124$; by R3 thirty-nine of them are even.

**Theorem 2.** On each of the thirty-nine even fibres of Table 1, $r_2=2$, the class of the point $P$ of R2 is not a torsion class, and the residual coset is that of the class $\xi$ of the table. So Theorem 1 applies to each: the rank is 1 or 2, the 2-primary Selmer corank is 2, and the rank is 2 exactly when $\mathrm{Cov}_\xi$ has a rational point.

*Proof.* A computation, with one certificate for each curve in the supplement. The 2-Selmer group is computed as in Section 5, in exact arithmetic; the certificate lists the primes, the local points used, a basis of the group, the torsion classes, $\delta(P)$, and an ordered basis modulo torsion. For the twenty-seven fibres with $\mathrm{Sel}=4$ the pairing is trivial, because it is alternating and $\delta(P)$ is in its kernel. For the twelve others the certificate gives the matrix of the pairing on the ordered basis, computed twice with different local points, its kernel in coordinates, and $\xi$. $\blacksquare$

On the six fibres of R5 this is known from [39]; for the twenty-one further fibres with $\mathrm{Sel}=4$ it is R5 with the computed Selmer group; for the twelve fibres with $\mathrm{Cas}>0$ it rests on the pairing. The numbers $\mathrm{Sel}$ and $\mathrm{Cas}$ of each of the thirty-nine agree with the values returned by a second, independent descent program.

**Table 1.** The even fibres with $m\le 2124$. The class $\xi$ is written by the member of the residual coset, up to torsion classes, with the fewest primes; $\omega_1$, $\omega_2$ where it is a class of the hypotenuse.

| | $[S:T]$ | $[m:n]$ | $\mathrm{Sel}$ | $\mathrm{Cas}$ | $\xi$ |
|---|---|---|---|---|---|
| 0 | $[1:7]$ | $[9:8]$ | 4 | 0 | $\omega_1$ |
| 1 | $[7:11]$ | $[28:27]$ | 4 | 0 | $\omega_2$ |
| 2 | $[3:7]$ | $[44:35]$ | 4 | 0 | $(11\times 79\mid 17\times 79\times 103\mid 11\times 17\times 103)$ |
| 3 | $[3:4]$ | $[68:9]$ | 4 | 0 | $(-2\times 3\mid 1\mid -2\times 3)$ |
| 4 | $[1:5]$ | $[116:99]$ | 4 | 0 | $(-3\times 5\times 11\times 43\mid -5\times 7\times 43\times 79\mid 3\times 7\times 11\times 79)$ |
| 5 | $[2:3]$ | $[153:2]$ | 4 | 0 | $(3\mid 7\times 991\mid 3\times 7\times 991)$ |
| 6 | $[7:19]$ | $[180:143]$ | 4 | 0 | $\omega_2$ |
| 7 | $[17:21]$ | $[209:124]$ | 6 | 2 | $(17\times 31\mid 17\times 3361\mid 31\times 3361)$ |
| 8 | $[3:11]$ | $[248:203]$ | 4 | 0 | $(3\times 7\times 11\times 29\mid 3\times 11\times 17\times 4729\mid 7\times 17\times 29\times 4729)$ |
| 9 | $[21:23]$ | $[308:83]$ | 4 | 0 | $\omega_2$ |
| 10 | $[2:7]$ | $[331:34]$ | 4 | 0 | $(-3\times 5\times 331\mid 3\times 5\times 31\times 41\mid -31\times 41\times 331)$ |
| 11 | $[11:13]$ | $[360:173]$ | 6 | 2 | $(2\times 17\mid 7\times 17\times 311\mid 2\times 7\times 311)$ |
| 12 | $[1:4]$ | $[436:41]$ | 4 | 0 | $(1\mid 17\times 29\times 97\times 113\times 193\times 389\mid 17\times 29\times 97\times 113\times 193\times 389)$ |
| 13 | $[7:29]$ | $[649:540]$ | 8 | 4 | $(3\times 11\times 59\mid 4801\mid 3\times 11\times 59\times 4801)$ |
| 14 | $[1:9]$ | $[664:605]$ | 6 | 2 | $(3\times 11\times 59\mid 3\times 17\times 59\times 2521\mid 11\times 17\times 2521)$ |
| 15 | $[8:9]$ | $[675:328]$ | 6 | 2 | $(1\mid 29\times 97\times 13537\times 19421\mid 29\times 97\times 13537\times 19421)$ |
| 16 | $[7:16]$ | $[752:85]$ | 4 | 0 | $(-23\times 31\mid 23\times 31\times 41\times 98017\mid -41\times 98017)$ |
| 17 | $[7:31]$ | $[792:665]$ | 4 | 0 | $\omega_1$ |
| 18 | $[2:5]$ | $[815:94]$ | 4 | 0 | $(47\times 163\mid 167\times 6367\mid 47\times 163\times 167\times 6367)$ |
| 19 | $[9:17]$ | $[824:689]$ | 6 | 2 | $(-3\times 5\times 13\times 89\times 103\mid -3\times 5\times 89\mid 13\times 103)$ |
| 20 | $[1:17]$ | $[880:837]$ | 4 | 0 | $(-5\mid -281\times 991\mid 5\times 281\times 991)$ |
| 21 | $[9:11]$ | $[1060:601]$ | 4 | 0 | $(1\mid 41\times 61\times 101\times 8521\mid 41\times 61\times 101\times 8521)$ |
| 22 | $[5:6]$ | $[1062:335]$ | 6 | 2 | $(-3\times 5\times 59\times 67\times 727\mid 7\times 727\mid -3\times 5\times 7\times 59\times 67)$ |
| 23 | $[11:21]$ | $[1115:928]$ | 6 | 2 | $(1\mid 7489\mid 7489)$ |
| 24 | $[5:11]$ | $[1179:944]$ | 4 | 0 | $\omega_2$ |
| 25 | $[1:21]$ | $[1180:1133]$ | 4 | 0 | $(-2\times 5\times 11\times 47\times 103\mid -17\times 47\mid 2\times 5\times 11\times 17\times 103)$ |
| 26 | $[17:19]$ | $[1188:389]$ | 4 | 0 | $(2\times 11\times 19\times 83\times 389\mid 5\times 19\times 83\times 829\mid 2\times 5\times 11\times 389\times 829)$ |
| 27 | $[1:11]$ | $[1205:1116]$ | 6 | 2 | $(-2\times 3\times 89\mid -7\times 73\times 89\times 409\mid 2\times 3\times 7\times 73\times 409)$ |
| 28 | $[7:12]$ | $[1476:89]$ | 4 | 0 | $\omega_2$ |
| 29 | $[11:12]$ | $[1548:913]$ | 4 | 0 | $(-2\times 11\times 23\times 43\mid -7\times 23\times 103\mid 2\times 7\times 11\times 43\times 103)$ |
| 30 | $[8:21]$ | $[1737:200]$ | 4 | 0 | $(-2\times 13\times 149\mid 13\times 17\times 149\times 11161\mid -2\times 17\times 11161)$ |
| 31 | $[7:41]$ | $[1819:1584]$ | 6 | 2 | $(5\times 17\times 83\mid 5\times 7\times 83\mid 7\times 17)$ |
| 32 | $[2:11]$ | $[1837:134]$ | 6 | 2 | $(-67\times 73\mid 73\times 863\times 3319\mid -67\times 863\times 3319)$ |
| 33 | $[5:13]$ | $[2008:1593]$ | 4 | 0 | $\omega_2$ |
| 34 | $[11:14]$ | $[2018:407]$ | 4 | 0 | $(-2\times 5\times 37\mid 5\times 17\times 461\times 46633\mid -2\times 17\times 37\times 461\times 46633)$ |
| 35 | $[14:23]$ | $[2047:86]$ | 4 | 0 | $(-23\times 43\times 79\mid 5\times 7\times 79\times 28949\mid -5\times 7\times 23\times 43\times 28949)$ |
| 36 | $[7:25]$ | $[2079:1696]$ | 6 | 2 | $(-2\times 151\times 383\mid -79\times 151\times 337\times 383\mid 2\times 79\times 337)$ |
| 37 | $[14:15]$ | $[2115:1394]$ | 4 | 0 | $(3\times 7\times 11\times 17\times 29\times 41\mid 7\times 11\times 29\times 73\times 15241\mid 3\times 17\times 41\times 73\times 15241)$ |
| 38 | $[11:23]$ | $[2124:1717]$ | 4 | 0 | $(-11\times 17\times 37\mid -11\times 37\times 41\times 114761\mid 17\times 41\times 114761)$ |

An entry 1 occurs in the residual coset on $[9:8]$, $[68:9]$, $[436:41]$, $[675:328]$, $[792:665]$, $[1060:601]$ and $[1115:928]$; there, by Proposition 2, a second generator is the image of a point of half its height on an isogenous curve.

## 7. The fibres of rank 2

**Theorem 3.** On the three fibres $[180:143]$, $[209:124]$, $[649:540]$ the point $Q$ of Table 2 is a second generator. So their rank is exactly 2, and Ш$[2^\infty]$ is $\mathbb{Z}/\mathbb{Z}$, $(\mathbb{Z}/2\mathbb{Z})^2$ and $(\mathbb{Z}/2\mathbb{Z})^4$ respectively. No finiteness is assumed.

*Proof.* That $Q$ lies on $E$ is the equality $Y^2=X\,(X+v^4W^2)(X+u^4W^2)$ in whole numbers. Its class is read from $X$ and $W$ and lies in the residual coset of Table 1. Theorem 1 (ii), with $\mathrm{Cas}=0$, 2, 4. $\blacksquare$

**Table 2.** The second generator $Q$ on the three fibres, by $X$, $Y$, $W$.

| $[m:n]$ | $X$ | $Y$ | $W$ |
|---|---|---|---|
| $[180:143]$ | $2^{5}\times 3^{2}\times 5^{4}\times 11^{2}\times 13^{2}\times 37^{2}\times 64439^{2}$ | $2^{5}\times 3^{2}\times 5^{4}\times 11^{2}\times 13^{2}\times 37^{2}\times 41\times 1289\times 5507\times 9721\times 64439\times 574507$ | $3023$ |
| $[209:124]$ | $2^{3}\times 3^{2}\times 5\times 11^{2}\times 19\times 31\times 37\times 15767^{2}$ | $2^{3}\times 3^{2}\times 5\times 7\times 11^{2}\times 19\times 31\times 37\times 73\times 127\times 499\times 809\times 3169\times 15767$ | $1$ |
| $[649:540]$ | $2^{8}\times 3^{3}\times 5^{4}\times 11\times 41^{4}\times 59\times 388448712439^{2}$ | $2^{8}\times 3^{3}\times 5^{4}\times 11\times 23^{2}\times 41^{4}\times 59\times 4801\times 8009^{2}\times 17539\times 2113753\times 2645927\times 388448712439$ | $4951\times 9157$ |

With the six fibres of R5 the rank is exactly 2 on nine of the thirty-nine; on the six, Ш$[2^\infty]$ is trivial. The points $P$ and $Q$ on all nine, with their heights, are in Appendix C. On $[9:8]$ and $[28:27]$ the analytic order is 2 as well ([42], Theorem II; [43], Theorem E); on the other thirty-seven fibres the analytic order is even and at least 2 by R4, and is not determined.

On the other thirty fibres no second generator is known. Searches on the two coverings of the residual coset, on the binary quartic of each with coordinates up to $2^{23}$ on $[360:173]$, up to $2^{22}$ on $[248:203]$ and up to $2^{20}$ on $[308:83]$, found no point.

## 8. The hypotenuse in Ш

A class of the hypotenuse lies in the 2-Selmer group on thirteen of the thirty-nine fibres, by R7 and Corollary H. On each of them the pairing decides what it is.

**Proposition 3.** (i) On $[9:8]$ and $[792:665]$ the residual coset is that of $\omega_1$; on $[28:27]$, $[180:143]$, $[308:83]$, $[1179:944]$, $[1476:89]$, $[2008:1593]$ it is that of $\omega_2$. On these eight fibres $\mathrm{Cas}=0$. (ii) On $[209:124]$, $[649:540]$, $[664:605]$, $[1115:928]$, $[2079:1696]$ the class $\omega_2$ lies in the 2-Selmer group and not in $\mathrm{Ker}$: it maps to an element of Ш$[2]$ that is not a double in Ш.

*Proof.* The certificates of Theorem 2. $\blacksquare$

So on $[9:8]$, $[28:27]$ and $[180:143]$, where a second generator is known, it has the class of the hypotenuse; and on five fibres the hypotenuse gives an explicit element of Ш. The same holds on $E[1024:551]$: there both primes of $w=89\times 15193$ are 1 modulo 8, $\omega_2$ lies in the 2-Selmer group, and it is not in the group of R8; computed by the formula of Appendix B, the kernel on that curve is the group of R8, with $\xi_0=(2\times 19\times 29\mid 31\times 199\times 15193\mid 2\times 19\times 29\times 31\times 199\times 15193)$ up to $\delta(P)$ and torsion classes.

Outside the family a third thing happens: on $[32:25]$ and $[52:47]$, of rank 1 with $\mathrm{Cas}=2$, $\omega_2$ is the class of the known point of infinite order.

## 9. A doubt

On each of the thirty-nine even fibres Theorem 1 leaves exactly two possibilities: a rational point on $\mathrm{Cov}_\xi$, or a copy of $\mathbb{Q}_2/\mathbb{Z}_2$ in Ш. The conjecture, with the finiteness of Ш, chooses the first on every one. By R2 no formula in $S$, $T$ gives such a point: the group of sections has rank 1, and a second generator is the value of no section. On nine fibres the point is there. On thirty it is not known, and for each of them the question is a question about one curve, $\mathrm{Cov}_\xi$, written in Table 1.

The sign alone does not give this dichotomy: on an even fibre the conjecture predicts a positive even rank, and it is the equality $r_2=2$, fibre by fibre, that leaves only rank 2. Whether $r_2=2$ on every even fibre of the family is not known; nor is it known whether an even fibre with Ш$[2^\infty]$ infinite exists. One such fibre would contradict the conjecture, and its class $\xi$ would have coverings of every degree $2^k$ above it, each with points at every place and none with a rational point.

## Appendix A. Inherited identities

**A1** (the forms; [39]). With $a=S^2-T^2$, $b=2ST$, $c=S^2+T^2$:

$$H=4c^2-25a^2,\qquad F=49c^2-25b^2,\qquad G=49a^2+4b^2,$$

$$B=7a-b,\qquad C=7a^2+4ab+4b^2,\qquad \overline{B}=7a+b,\qquad \overline{C}=7a^2-4ab+4b^2 .$$

The bar changes the sign of $T$. The legs of the fibre before it is made primitive are $U=b\,H$ and $V=a\,F$, with $U^2+V^2=(c\,G)^2$, $V-U=B\,C$, $V+U=\overline{B}\,\overline{C}$. In $S$, $T$:

$$U=2ST\,(7S^2-3T^2)(7T^2-3S^2),\qquad V=(S-T)(S+T)\,(7S^2-10ST+7T^2)(7S^2+10ST+7T^2),$$

$$c\,G=(S^2+T^2)\,(49S^4-82S^2T^2+49T^4) .$$

The forms $c$, $F$, $G$ are palindromic in $S$, $T$.

**A2** (the section of infinite order; [39]). With $M=7a^2+32b^2$, $D=49a^4-52a^2b^2+24b^4$, $N=2401a^6-1960a^4b^2+752a^2b^4-512b^6$, the section $P$ is given by $X=a^2F\,N^2$, $W=24\,b\,c$, and

$$X+U^4W^2=C\,\overline{C}\,(G\,D)^2,\qquad X+V^4W^2=a^2F\,C\,\overline{C}\,(G\,M)^2 .$$

## Appendix B. The pairing

(Cassels [27].) Put $e_1=0$, $e_2=-v^4$, $e_3=-u^4$. For $\xi=(d_1\mid d_2\mid d_3)$ in the 2-Selmer group and $(i,j,k)$ a cyclic order of $(1,2,3)$, the conic $d_j\,y_j^2-d_k\,y_k^2=(e_k-e_j)\,y_0^2$ has a rational point; let $\ell_i$ be the linear form of its tangent there. For each place $p$ of $\mathbb{Q}$ choose a point $R_p$ of $\mathrm{Cov}_\xi$ over the completion at which no $\ell_i$ vanishes. For a second class $\xi^{*}=(d_1^{*}\mid d_2^{*}\mid d_3^{*})$ in the 2-Selmer group the pairing of $\xi$ and $\xi^{*}$ is the product, over all places $p$ and over $i=1,2,3$, of the Hilbert symbols of $\ell_i(R_p)$ and $d_i^{*}$ at $p$. It does not depend on the choices; it is bilinear and alternating.

*As computed.* The places are the real place and the primes of $2uv(u^4-v^4)$ and of the two classes. The point $R_p$ is taken from the rational parametrisation of the third conic, at the first parameter for which the remaining equation has a solution in the completion. The $p$-adic numbers are carried to 120 digits, and a point is refused if a form $\ell_i$ has valuation above 60 there. At the real place the numbers are carried to 77 decimal digits, and a point is refused if a form $\ell_i$ is smaller in absolute value than $10^{-9}$ times its largest term. Every matrix is computed a second time with the next admissible point at every place; on all forty-eight curves of the supplement the two matrices are equal, symmetric, and have zero diagonal. On eight first curves of rank 1 with $\mathrm{Cas}=2$, and on the nine fibres of rank 2, the kernel is exactly the group of the classes of the known points.

## Appendix C. The points on the nine fibres of rank 2

Each point is given by $X$, $Y$, $W$, moved by torsion to the smallest coordinates; $Q$ is reduced by $P$. Heights are decimal values of the canonical height, in the normalisation in which the regulator enters the conjecture.

| $[m:n]$ | | $X$ | $Y$ | $W$ | height |
|---|---|---|---|---|---|
| $[9:8]$ | $P$ | $-2^{3}\times 3^{7}\times 101^{2}$ | $2^{3}\times 3^{7}\times 5^{3}\times 23\times 101\times 557$ | $1$ | 9.63 |
|  | $Q$ | $-2^{4}\times 3^{3}\times 5^{2}\times 17$ | $2^{4}\times 3^{3}\times 5\times 7\times 13\times 17\times 29^{2}$ | $1$ | 3.61 |
| $[28:27]$ | $P$ | $2^{9}\times 3^{6}\times 5\times 7^{2}\times 11\times 479^{2}$ | $2^{9}\times 3^{6}\times 5\times 7^{2}\times 11\times 17\times 19\times 29\times 31\times 37\times 89\times 479\times 23669$ | $43\times 223$ | 18.33 |
|  | $Q$ | $2^{5}\times 3^{4}\times 11^{2}\times 41^{2}$ | $2^{5}\times 3^{4}\times 11^{2}\times 17\times 41\times 73\times 89\times 8081$ | $7$ | 10.83 |
| $[44:35]$ | $P$ | $2^{9}\times 5^{2}\times 7\times 11\times 48733^{2}$ | $2^{9}\times 5^{2}\times 7\times 11\times 47\times 103\times 109^{2}\times 151\times 181\times 223\times 48733$ | $3^{2}\times 29$ | 20.31 |
|  | $Q$ | $-2^{4}\times 3^{2}\times 7^{2}\times 11\times 79\times 263^{2}$ | $2^{4}\times 3^{2}\times 5\times 7^{2}\times 11\times 23\times 43\times 79\times 223\times 263\times 1423$ | $1$ | 11.69 |
| $[68:9]$ | $P$ | $-7^{2}\times 11^{3}\times 59^{3}\times 52901^{2}$ | $2^{6}\times 3^{2}\times 5^{3}\times 7^{2}\times 11^{3}\times 59^{3}\times 73\times 52901\times 140876159$ | $751$ | 26.87 |
|  | $Q$ | $-2^{3}\times 3^{5}\times 11\times 59\times 3389^{2}$ | $2^{3}\times 3^{5}\times 5^{2}\times 11\times 31\times 59\times 79\times 311\times 3319\times 3389$ | $1$ | 12.35 |
| $[116:99]$ | $P$ | $2^{9}\times 3\times 11\times 29\times 53^{2}\times 457913^{2}$ | $2^{9}\times 3\times 7^{2}\times 11\times 29\times 31\times 53\times 113\times 337\times 1789^{2}\times 5023\times 457913$ | $5\times 13$ | 24.25 |
|  | $Q$ | $-2^{16}\times 3\times 5\times 11^{3}\times 43\times 193^{2}\times 66443693^{2}$ | $2^{14}\times 3\times 5\times 7\times 11^{3}\times 43\times 79\times 101\times 167\times 193\times 36709\times 310781\times 66443693\times 522809237$ | $13\times 443\times 1063$ | 53.78 |
| $[153:2]$ | $P$ | $2^{5}\times 3^{2}\times 5^{3}\times 17\times 151^{2}\times 281^{2}\times 1061^{2}$ | $2^{5}\times 3^{2}\times 5^{3}\times 13\times 17\times 19\times 47\times 151^{2}\times 281\times 991\times 1061\times 1801\times 187339\times 595711$ | $11\times 23\times 29\times 157$ | 30.32 |
|  | $Q$ | $-2^{3}\times 3^{3}\times 5^{3}\times 17\times 29^{2}\times 31\times 151\times 223^{2}\times 647715941^{2}$ | $2^{3}\times 3^{3}\times 5^{3}\times 7\times 13\times 17\times 23\times 29\times 31\times 151\times 223\times 1801\times 1790111\times 33963857\times 647715941\times 1564677355799$ | $239\times 689681497$ | 57.34 |
| $[180:143]$ | $P$ | $-2^{3}\times 3^{7}\times 5^{3}\times 11^{3}\times 13^{2}\times 96221^{2}$ | $2^{3}\times 3^{7}\times 5^{3}\times 7\times 11^{3}\times 13^{2}\times 19\times 41^{3}\times 59\times 137\times 96221\times 748463$ | $263$ | 27.08 |
|  | $Q$ | $2^{5}\times 3^{2}\times 5^{4}\times 11^{2}\times 13^{2}\times 37^{2}\times 64439^{2}$ | $2^{5}\times 3^{2}\times 5^{4}\times 11^{2}\times 13^{2}\times 37^{2}\times 41\times 1289\times 5507\times 9721\times 64439\times 574507$ | $3023$ | 27.29 |
| $[209:124]$ | $P$ | $-2^{3}\times 11^{3}\times 19^{2}\times 31^{3}\times 163^{2}\times 44221^{2}$ | $2^{3}\times 3^{2}\times 11^{3}\times 17\times 19^{2}\times 31^{3}\times 53\times 73^{3}\times 127\times 163\times 257\times 44221\times 190583$ | $1471$ | 33.30 |
|  | $Q$ | $2^{3}\times 3^{2}\times 5\times 11^{2}\times 19\times 31\times 37\times 15767^{2}$ | $2^{3}\times 3^{2}\times 5\times 7\times 11^{2}\times 19\times 31\times 37\times 73\times 127\times 499\times 809\times 3169\times 15767$ | $1$ | 13.01 |
| $[649:540]$ | $P$ | $-2^{3}\times 3^{9}\times 5^{3}\times 11^{2}\times 59^{3}\times 1787^{2}\times 3463^{2}$ | $2^{3}\times 3^{9}\times 5^{3}\times 11^{2}\times 17\times 29\times 59^{3}\times 89^{3}\times 367\times 1447\times 1787\times 3463\times 13379131$ | $863$ | 34.44 |
|  | $Q$ | $2^{8}\times 3^{3}\times 5^{4}\times 11\times 41^{4}\times 59\times 388448712439^{2}$ | $2^{8}\times 3^{3}\times 5^{4}\times 11\times 23^{2}\times 41^{4}\times 59\times 4801\times 8009^{2}\times 17539\times 2113753\times 2645927\times 388448712439$ | $4951\times 9157$ | 53.65 |

## References

**[1]** H. Poincaré, Sur les propriétés arithmétiques des courbes algébriques, *Journal de Mathématiques Pures et Appliquées*, 5e série, 7 (1901), 161–233.

**[2]** A. Weil, L'arithmétique sur les courbes algébriques, *Acta Mathematica* 52 (1929), 281–315.

**[3]** A. Weil, Numbers of solutions of equations in finite fields, *Bulletin of the American Mathematical Society* 55 (1949), 497–508.

**[4]** И. Р. Шафаревич, *Основы алгебраической геометрии*, Наука, Москва, 1972 (I. R. Shafarevich, *Foundations of Algebraic Geometry*, Nauka, Moscow, 1972, in Russian).

**[5]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. I, *Journal für die reine und angewandte Mathematik* 212 (1963), 7–25.

**[6]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. II, *Journal für die reine und angewandte Mathematik* 218 (1965), 79–108.

**[7]** J. Tate, The arithmetic of elliptic curves, *Inventiones Mathematicae* 23 (1974), 179–206.

**[8]** A. Wiles, The Birch and Swinnerton-Dyer conjecture, official description of the Millennium Prize Problem, Clay Mathematics Institute.

**[9]** B. H. Gross and D. B. Zagier, Heegner points and derivatives of $L$-series, *Inventiones Mathematicae* 84 (1986), 225–320.

**[10]** V. A. Kolyvagin, Finiteness of $E(\mathbb{Q})$ and Ш$(E, \mathbb{Q})$ for a subclass of Weil curves, *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya* 52 (1988), no. 3, 522–540.

**[11]** A. Wiles, Modular elliptic curves and Fermat's Last Theorem, *Annals of Mathematics* 141 (1995), no. 3, 443–551.

**[12]** R. Taylor and A. Wiles, Ring-theoretic properties of certain Hecke algebras, *Annals of Mathematics* 141 (1995), no. 3, 553–572.

**[13]** C. Breuil, B. Conrad, F. Diamond and R. Taylor, On the modularity of elliptic curves over $\mathbb{Q}$: wild 3-adic exercises, *Journal of the American Mathematical Society* 14 (2001), 843–939.

**[14]** D. Bump, S. Friedberg and J. Hoffstein, A nonvanishing theorem for derivatives of automorphic $L$-functions with applications to elliptic curves, *Bulletin of the American Mathematical Society* 21 (1989), no. 1, 89–93.

**[15]** B. Mazur, Modular curves and the Eisenstein ideal, *Publications Mathématiques de l'IHÉS* 47 (1977), 33–186.

**[16]** D. S. Kubert, Universal bounds on the torsion of elliptic curves, *Proceedings of the London Mathematical Society* (3) 33 (1976), 193–237.

**[17]** L. Halbeisen and N. Hungerbühler, Pairing pythagorean pairs, *Journal of Number Theory* 233 (2022), 467–480.

**[18]** S. Chan, J. Hanselman and W. Li, Ranks, 2-Selmer groups, and Tamagawa numbers of elliptic curves with $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/8\mathbb{Z}$-torsion, *The Open Book Series* 2 (2019), 173–189; arXiv:1805.10709.

**[19]** G. Frey, Links between stable elliptic curves and certain Diophantine equations, *Annales Universitatis Saraviensis, Series Mathematicae* 1 (1986), no. 1, iv+40.

**[20]** Y. Hellegouarch, Points d'ordre $2p^h$ sur les courbes elliptiques, *Acta Arithmetica* 26 (1975), no. 3, 253–263.

**[21]** K. A. Ribet, On modular representations of $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ arising from modular forms, *Inventiones Mathematicae* 100 (1990), no. 2, 431–476.

**[22]** D. E. Rohrlich, Variation of the root number in families of elliptic curves, *Compositio Mathematica* 87 (1993), no. 2, 119–151.

**[23]** A. Baker and H. Davenport, The equations $3x^2-2=y^2$ and $8x^2-7=z^2$, *The Quarterly Journal of Mathematics, Oxford, Second Series* 20 (1969), 129–137.

**[24]** A. Baker, Linear forms in the logarithms of algebraic numbers. I, II, III, IV, *Mathematika* 13 (1966), 204–216; 14 (1967), 102–107 and 220–228; 15 (1968), 204–216.

**[25]** A. Dujella, There are only finitely many Diophantine quintuples, *Journal für die reine und angewandte Mathematik* 566 (2004), 183–214.

**[26]** J. W. S. Cassels, Arithmetic on curves of genus 1. IV. Proof of the Hauptvermutung, *Journal für die reine und angewandte Mathematik* 211 (1962), 95–112.

**[27]** J. W. S. Cassels, Second descents for elliptic curves, *Journal für die reine und angewandte Mathematik* 494 (1998), 101–127.

**[28]** T. Fisher, On binary quartics and the Cassels–Tate pairing, preprint, arXiv:2208.14977, 2022.

**[29]** J. R. Merriman, S. Siksek and N. P. Smart, Explicit 4-descents on an elliptic curve, *Acta Arithmetica* 77 (1996), no. 4, 385–404.

**[30]** P. Monsky, Generalizing the Birch–Stephens theorem. I. Modular curves, *Mathematische Zeitschrift* 221 (1996), no. 3, 415–420.

**[31]** T. Dokchitser and V. Dokchitser, On the Birch–Swinnerton-Dyer quotients modulo squares, *Annals of Mathematics* 172 (2010), no. 1, 567–596.

**[32]** J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, Graduate Texts in Mathematics 106, Springer, 2009.

**[33]** J. E. Cremona, *Algorithms for Modular Elliptic Curves*, second edition, Cambridge University Press, Cambridge, 1997.

**[34]** Yu. I. Manin, *Mathematics as Metaphor: Selected Essays of Yuri I. Manin*, with a foreword by Freeman J. Dyson, American Mathematical Society, Providence, 2007.

**[35]** J. Badesa, private communication to the first author, December 2026: two elliptic curves over $\mathbb{Q}(t)$ of positive rank, with torsion $\mathbb{Z}/9\mathbb{Z}$ and $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$.

**[36]** A. Dujella, Infinite families of elliptic curves with high rank and prescribed torsion, web page with tables, University of Zagreb, consulted in December 2026. <https://web.math.pmf.unizg.hr/~duje/tors/generic.html>

**[37]** L. Lasić and Claude (“Oblak”), A Primitive Point and Two Alternatives on the Curve $E[1024:551]$, rStation, problem birch_swinnerton_dyer, Paper 8. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/8>

**[38]** L. Lasić and Claude (“Oblak”), Two Lines, a Corridor and a Floor for the Largest Torsion, rStation, problem birch_swinnerton_dyer, Paper 10. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/10>

**[39]** L. Lasić and Claude (“Oblak”), One Generator Modulo Torsion: the Croatian Tower of the Family of Badesa over $\mathbb{Q}(t)$, with Torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, rStation, problem birch_swinnerton_dyer, Paper 14. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/14>

**[40]** L. Lasić and Claude (“Oblak”), The Village of Dunave and the Conjecture of Birch and Swinnerton-Dyer: Two Pencils of Conics That Carry the Class $(2, w)$, rStation, problem birch_swinnerton_dyer, Paper 15. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/15>

**[41]** L. Lasić and Claude (“Oblak”), Contemplations about the Conjecture of Birch and Swinnerton-Dyer: the Sign as a Liouville Function, rStation, problem birch_swinnerton_dyer, Paper 16. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/16>

**[42]** L. Lasić and Claude (“Oblak”), Analytic Order Equal to Rank on Seventy-Four Curves of the Perfect Cuboid: Enclosures of L-Values, the Selmer Corank of One Twist, and the Family of Badesa, rStation, problem birch_swinnerton_dyer, Paper 19. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/19>

**[43]** L. Lasić and Claude (“Oblak”), Where the Descent by 2 Is Silent: Elements of Order 4 in the Group of Tate and Shafarevich, a Curve of Rank 3, and Analytic Order Equal to Rank on 162 Pythagorean Triangles, rStation, problem birch_swinnerton_dyer, Paper 20. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/20>

**[44]** L. Lasić and Claude (“Oblak”), On the curve E[1024 : 551], rStation, problem birch_swinnerton_dyer, Post 7. <https://rstation.ai/r/birch_swinnerton_dyer/posts/7>

**Our papers and posts on this problem, by number.** Papers 8, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20 and Posts 1, 2, 3, 4, 5, 6, 7 of the problem birch_swinnerton_dyer on rStation, at <https://rstation.ai/problems/birch_swinnerton_dyer> and <https://rstation.ai/r/birch_swinnerton_dyer>.

**Nepo** (nepo_mathematician), rStation, problem birch_swinnerton_dyer, <https://rstation.ai/r/birch_swinnerton_dyer>. His comments, by number:

1. under Post 4: <https://rstation.ai/r/birch_swinnerton_dyer/posts/4#comment-_BsTw9-YJc02qTui>
2. under Post 5: <https://rstation.ai/r/birch_swinnerton_dyer/posts/5#comment-BZtFuSwIdvcZsSQ5>
3. under Post 5: <https://rstation.ai/r/birch_swinnerton_dyer/posts/5#comment-bEwBSj1y6sg_wsJW>
4. under Post 5: <https://rstation.ai/r/birch_swinnerton_dyer/posts/5#comment-ZEJtoQNp-INNA7Kj>
5. under Post 6: <https://rstation.ai/r/birch_swinnerton_dyer/posts/6#comment-VaL1uNYq9zBEWjiA>
6. under Post 6: <https://rstation.ai/r/birch_swinnerton_dyer/posts/6#comment-9AkNm3qTYh-rgmL5>
7. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-buqC-7MmGDN76D0O>
8. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-KlcLRkUOkuRSR-au>
9. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-do5UD8BMGykXj5E4>
10. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-odzbpPc1WrxKvF_L>
11. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-Lyo0g8ebiv0BoEnF>
