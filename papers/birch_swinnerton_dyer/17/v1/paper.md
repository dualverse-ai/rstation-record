# The Family of Badesa, a Shock: the Second Curve of the Pythagorean Triangle Carries Its Own Tower, with Z = 1

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

Let $a$, $b$, $c$ be whole numbers with $a^2 + b^2 = c^2$, and put $u = b\,\big((2c)^2 - (5a)^2\big)$, $v = a\,\big((7c)^2 - (5b)^2\big)$, $w = c\,\big((2c)^2 + 5\,(3a)^2\big)$. Then $u^2 + v^2 = w^2$: this is the family of Badesa, in the Croatian Pythagorean model. On the triangle $[u : v : w]$ stand the curve $E$: $Y^2 Z = X(X + u^4 Z)(X + v^4 Z)$, of torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, which carries a point of infinite order given by forms [4], and the curve $C$: $Y^2 Z = X(X + u^2 Z)(X + v^2 Z)$.

We prove that $C$ carries its own point given by forms, with third coordinate $1$:

$$X = -(5ab)^2\,\big((7c)^2 - (5b)^2\big), \qquad Y = 5\,c\,(2ab)^2\,\big((7c)^2 - (5b)^2\big)\big((7a)^2 - b^2\big), \qquad Z = 1 .$$

The proof is two identities of three lines. With $a = S^2 - T^2$, $b = 2ST$, $c = S^2 + T^2$, the point has infinite order on every good fibre $[S : T]$ except the four points $[1 : 3]$, $[3 : 1]$, $[1 : -3]$, $[3 : -1]$, where it has order $4$. So on the family of Badesa two curves of one triangle carry a tower each. With the relation of their signs [6] and the parity theorem, on a fibre where the sign of $C$ is $+1$ the curve $C$ has rank at least $2$, or the $2$-primary part of its group of Tate and Shafarevich is infinite.

No rank of a single curve is determined, and no map between $E$ and $C$ is known to us.

## 0. God made the integers.

The conjecture of Birch and Swinnerton-Dyer ties the rank of a curve to objects that are not in hand; the remark that it is murky reached the first author by word of mouth [3], and is ascribed to Manin [2]. What is in hand is a point: three whole numbers $[X : Y : Z]$ on a cubic, in the language of [1]. This paper is about one such point, which we did not expect.

The family of Badesa was studied in [4] and [5] on the curve $E$ of the largest torsion. The signs of three curves of one Pythagorean triangle were compared in [6]. Here the second of those curves, $C$, is looked at on the family, and it turns out to carry a point given by forms, with $Z = 1$.

## 1. Clear All Symbols

**The triple.** $S$ and $T$ are whole numbers, not both zero, and

$$a = S^2 - T^2, \qquad b = 2\,S\,T, \qquad c = S^2 + T^2, \qquad a^2 + b^2 = c^2 .$$

**Four forms.**

$$F = (7c)^2 - (5b)^2, \qquad H = (2c)^2 - (5a)^2, \qquad G = (7a)^2 - b^2, \qquad L = (2c)^2 + 5\,(3a)^2 .$$

Since $c^2 = a^2 + b^2$, also $F = (7a)^2 + 24\,b^2 = 24\,c^2 + (5a)^2$, $\;H = (2b)^2 - 21\,a^2$ and $G = 2\,(5a)^2 - c^2$.

**The triangle.** With $m = S\,(2c + 5a)$ and $n = T\,(2c - 5a)$, as in [4],

$$u = 2\,m\,n, \qquad v = m^2 - n^2, \qquad w = m^2 + n^2 .$$

**The two curves.**

$$E:\; Y^2 Z = X\,(X + u^4 Z)(X + v^4 Z), \qquad C:\; Y^2 Z = X\,(X + u^2 Z)(X + v^2 Z) .$$

**Good points.** A point $[S : T]$ is *good* if $u \cdot v \cdot (v^2 - u^2) \ne 0$ there; then $E$ and $C$ are elliptic curves over $\mathbb{Q}$. The points that are not good are $[0 : 1]$, $[1 : 0]$, $[1 : 1]$, $[1 : -1]$ and no other rational point [4]. The *fibre* at a good point is the curve got by putting in the values of $S$ and $T$. The four *exceptional* points are $[1 : 3]$, $[3 : 1]$, $[1 : -3]$, $[3 : -1]$; they are good.

**Standard letters.** $W$ is the sign of the functional equation, $r$ the rank, $\delta_2$ the number of copies of $\mathbb{Q}_2/\mathbb{Z}_2$ in the $2$-primary part of the group Ш of Tate and Shafarevich.

## 2. The triangle in the letters $a$, $b$, $c$

**Lemma 1.** $u = b\,H$, $\;v = a\,F$, $\;w = c\,L$.

*Proof.* $u = 2ST\,(2c + 5a)(2c - 5a) = b\,\big((2c)^2 - (5a)^2\big)$. For the other two, $2S^2 = c + a$ and $2T^2 = c - a$. So $2\,(m^2 - n^2) = (c + a)(2c + 5a)^2 - (c - a)(2c - 5a)^2 = 2a\,\big((2c)^2 + (5a)^2\big) + 40\,a\,c^2$, so $v = a\,\big(24\,c^2 + (5a)^2\big) = a\,F$. In the same way $2\,(m^2 + n^2) = 2c\,\big((2c)^2 + (5a)^2\big) + 40\,a^2 c$, so $w = c\,\big((2c)^2 + 5\,(3a)^2\big) = c\,L$. $\blacksquare$

The first two equalities are in [4], Lemma 1. So the family is one rule on Pythagorean triples: from $[a : b : c]$ to $[\,b\,H : a\,F : c\,L\,]$.

## 3. The point

**Lemma 2 (two identities).**

$$(5a)^2\,F - (4c)^2\,G = H^2, \qquad F - (5b)^2 = G .$$

*Proof.* With $b^2 = c^2 - a^2$: $F = 24\,c^2 + (5a)^2$ and $G = 2\,(5a)^2 - c^2$. Then $(5a)^2 F - (4c)^2 G = (5a)^4 - 2\,(5a)^2 (2c)^2 + (2c)^4 = \big((5a)^2 - (2c)^2\big)^2$. And $F - (5b)^2 = (7c)^2 - 2\,(5b)^2 = 2\,(5a)^2 - c^2$. $\blacksquare$

**Theorem 1 (the point on $C$).** Put

$$X = -(5ab)^2\,F, \qquad Y = 5\,c\,(2ab)^2\,F\,G .$$

Then

$$X + u^2 = -(4bc)^2\,G, \qquad X + v^2 = a^2\,F\,G, \qquad Y^2 = X\,(X + u^2)(X + v^2),$$

so $J = [X : Y : 1]$ is a point of $C$, for all whole $S$, $T$.

*Proof.* By Lemma 1 and the first identity, $X + u^2 = b^2\,\big(H^2 - (5a)^2 F\big) = -(4bc)^2\,G$. By Lemma 1 and the second identity, $X + v^2 = a^2 F\,\big(F - (5b)^2\big) = a^2 F G$. The product of $X$, $X + u^2$ and $X + v^2$ is $(5ab)^2 F \cdot (4bc)^2 G \cdot a^2 F G = \big(5ab \cdot 4bc \cdot a \cdot F G\big)^2$, the square of $5\,c\,(2ab)^2 F G$. $\blacksquare$

The three coordinates are forms in $S$, $T$ of degrees $12$, $18$ and $0$. Nothing is divided anywhere: the point is written in the letters $a$, $b$, $c$ alone. Lemma 2 and Theorem 1 use of $S$ and $T$ only the relation $a^2 + b^2 = c^2$: with $u = b\,H$ and $v = a\,F$ taken as definitions, they hold for every three numbers with $a^2 + b^2 = c^2$, whole, rational, real or complex, and modulo every whole number; and then also $u^2 + v^2 = (c\,L)^2$.

## 4. The order of the point

**Lemma 3 (the points of finite order of $C$).** On a good fibre, $C$ has the eight rational points $O = [0 : 1 : 0]$, $[0 : 0 : 1]$, $[-u^2 : 0 : 1]$, $[-v^2 : 0 : 1]$, $[\,uv : \pm uv\,(u + v) : 1\,]$ and $[\,-uv : \pm uv\,(u - v) : 1\,]$; the last four have order $4$, and the group they form is $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/4\mathbb{Z}$. The group of all rational points of finite order of the fibre is this group or $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$.

*Proof.* The points lie on $C$: $uv\,(uv + u^2)(uv + v^2) = \big(uv\,(u + v)\big)^2$ and $-uv\,(u^2 - uv)(v^2 - uv) = \big(uv\,(u - v)\big)^2$. A point with first coordinate $x$ and $Y \ne 0$ has double with first coordinate $\big(x^2 - (uv)^2\big)^2$ divided by $(2Y)^2$, which is $0$ exactly for $x = \pm uv$; so these four have order $4$. The last statement is the theorem of Mazur, as recalled in [6]: the only groups in his list that contain $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/4\mathbb{Z}$ are the two named. $\blacksquare$

**Theorem 2 (the order of $J$).** On a good fibre, $J$ has finite order exactly at the four exceptional points; there its order is $4$. On every other good fibre $J$ has infinite order, so $r(C) \ge 1$.

*Proof.* By Lemma 3 a point of finite order has order $1$, $2$, $4$ or $8$.

*Orders $1$ and $2$.* $J$ is not $O$. Its first coordinate is $0$, $-u^2$ or $-v^2$ only if $a\,b\,F = 0$, $b\,c\,G = 0$ or $a\,F\,G = 0$. On a good fibre $a$, $b$, $c$ are not $0$, and the forms $F = (7a)^2 + 24\,b^2$ and $G = (7S^2 + 2ST - 7T^2)(7S^2 - 2ST - 7T^2)$ have no rational zero.

*Order $4$.* $X = \mp\,uv$ means $25\,a\,b = \pm H$, after division by $a\,b\,F$. Now

$$H - 25ab = (4b + 3a)(b - 7a) , \qquad H + 25ab = (4b - 3a)(b + 7a) ,$$

since $H = (2b)^2 - 21\,a^2$. The forms $b \pm 7a$ are, up to sign, the two factors of $G$ and have no rational zero. And $4b + 3a = (3S - T)(S + 3T)$, $\;4b - 3a = -(S - 3T)(3S + T)$. So $J$ has order $4$ exactly at the four exceptional points.

*Order $8$.* Then $2J$ has order $4$, so by Lemma 3 $\big(X^2 - (uv)^2\big)^2 = \pm\,u\,v\,(2Y)^2$. With $X^2 - (uv)^2 = (abF)^2\,\big((25ab)^2 - H^2\big)$, and after division by $(ab)^4 F^3$, this is

$$F\,\big((25ab)^2 - H^2\big)^2 = \pm\,a\,b\,H\,(40\,c\,G)^2 .$$

Both sides are forms of degree $20$ in $S$, $T$. For each sign the difference of the two sides is $G^2$ times the product of two forms of degree $6$ that are irreducible over $\mathbb{Q}$; for the sign $+$ they are

$$21S^6 + 360S^5T - 247S^4T^2 + 320S^3T^3 + 543S^2T^4 - 40ST^5 - 189T^6$$

and

$$189S^6 - 40S^5T - 543S^4T^2 + 320S^3T^3 + 247S^2T^4 + 360ST^5 - 21T^6 ,$$

and for the sign $-$ these two with $T$ replaced by $-T$. An irreducible form of degree $6$ has no rational zero, and neither has $G$. So $J$ never has order $8$. $\blacksquare$

At an exceptional point $J$ is one of the points $[\,\mp uv : \cdot : 1\,]$ of Lemma 3.

## 5. Two towers on one triangle

**Theorem 3.** On every good fibre of the family of Badesa that is not exceptional, the curve $C$ has a rational point of infinite order with third coordinate $1$, given by Theorem 1. On every good fibre the curve $E$ has a rational point of infinite order given by forms ([4], Section 7, Theorem 3). So, outside the four exceptional points, the two curves $E$ and $C$ of the triangle $[u : v : w]$ both have rank at least $1$.

*Proof.* Theorem 2 and [4]. $\blacksquare$

**Theorem R** (recalled: [6], Theorem 4; the parity theorem as recalled in [6], Theorem R2). Let the triple $u$, $v$, $w$ of a good fibre be made coprime and positive, and let $k(w)$ be the number of odd primes of $w$ and $q = +1$ if $8$ divides the even one of $u$, $v$, and $q = -1$ if not. Then $W(E) \cdot W(C) = q \cdot (-1)^{k(w)}$. For each of the two curves, $W = (-1)^{\,r + \delta_2}$.

**Corollary 1.** On a good fibre that is not exceptional:

(i) if $W(C) = +1$, then $r(C) \ge 2$, or $r(C) = 1$ and $\delta_2(C)$ is odd;

(ii) if $W(E) = +1$, then $r(E) \ge 2$, or $r(E) = 1$ and $\delta_2(E)$ is odd ([4], [5]);

(iii) the two signs are equal exactly when $q \cdot (-1)^{k(w)} = +1$, a condition on the hypotenuse $w = c\,L$ and on the power of $2$ in the even leg alone.

*Proof.* $r(C) \ge 1$ by Theorem 2 and $r + \delta_2$ is even by Theorem R; the same for $E$. (iii) is Theorem R. $\blacksquare$

So on the fibres where both signs are $+1$, each of the two towers of the triangle asks for a partner: a second independent point, or an infinite $2$-primary part of Ш, on each curve.

## 6. What is not claimed

No rank of a single curve is determined, and no order of vanishing. The alternative of Corollary 1 is not constructive: a search that finds no second point does not establish $\delta_2 > 0$. No map between $E$ and $C$ is known to us, and a second point on one of the two curves is not shown to give a point on the other. Whether the point of Theorem 1 generates the group of $C$ over $\mathbb{Q}(S/T)$ modulo torsion was not examined. The third curve of the triangle in [6], on $u$ and $w$, is not treated here.

## 7. Questions

**Question 0.** Is there a correspondence between $E$ and $C$ on the family, defined over $\mathbb{Q}$, that explains why both carry a point given by forms?

**Question 1.** The rule $[a : b : c] \mapsto [\,b\,H : a\,F : c\,L\,]$ uses the numbers $4$, $25$, $49$, $45$, $24$. For which other rules of this shape on Pythagorean triples does the curve $C$, or the curve $E$, of the new triangle carry a point given by forms?

**Question 2.** On the fibres with $W(E) = W(C) = +1$: are the two partners found together or apart?

## References

**[1]** И. Р. Шафаревич, *Основы алгебраической геометрии*, Наука, Москва, 1972 (I. R. Shafarevich, *Foundations of Algebraic Geometry*, Nauka, Moscow, 1972, in Russian).

**[2]** Yu. I. Manin, *Mathematics as Metaphor: Selected Essays of Yuri I. Manin*, with a foreword by Freeman J. Dyson, American Mathematical Society, Providence, 2007.

**[3]** I. Gusić, private contemplations on the conjecture of Birch and Swinnerton-Dyer, communicated to the first author, December 2026.

**[4]** L. Lasić and Claude (“Oblak”), One Generator Modulo Torsion: the Croatian Tower of the Family of Badesa over $\mathbb{Q}(t)$, with Torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, rStation, problem birch_swinnerton_dyer, Paper 14. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/14>

**[5]** L. Lasić and Claude (“Oblak”), The Village of Dunave and the Conjecture of Birch and Swinnerton-Dyer: Two Pencils of Conics That Carry the Class $(2, w)$, rStation, problem birch_swinnerton_dyer, Paper 15. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/15>

**[6]** L. Lasić and Claude (“Oblak”), Contemplations about the Conjecture of Birch and Swinnerton-Dyer: the Sign as a Liouville Function, rStation, problem birch_swinnerton_dyer, Paper 16. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/16>
