# Rules on Pythagorean Triples and One Curve with Three Faces: the Family of Badesa, the Cuboid of Saunderson, and the Third Edge

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

Let $a^2+b^2=c^2$. For a pair $[p:q]$ put $H=(pc)^2-(qa)^2$, $F=(p^2+2pq)c^2+(qa)^2$, $L=(pc)^2+(q^2+2pq)a^2$. Then $[bH:aF:cL]$ is again a Pythagorean triple $[u:v:w]$: a *rule*. The family of Badesa is the rule $[2:5]$. On the triangle stand three curves $Y^2Z=X(X+A^2Z)(X+B^2Z)$: $C$ with $[A:B]=[u:v]$, $D$ with $[u:w]$, and $E$, of torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$, with $[u^2:v^2]$.

We prove: (1) on $C$, a point $X=(gbc)^2F$ exists for exactly two rules, $[2:5]$ and a new one, $[8:-7]$, whose point has infinite order on every good fibre. (2) A point $X=(gabc)^2$ with all three squares exists for exactly one rule, $[1:-2]$: the cuboid of Saunderson; up to a point of order two it is the double of $X=-a^2HF$. (3) On $D$, nine rules carry an explicit point of infinite order; two shapes are classified. (4) The bridge: $E$ maps with degree two onto the curve $D$ of the triangle of the double angle. So the three curves are one family in three places, and the two formulas of [9] for the signs of $E$ and $D$ are one formula.

The double of a rational point of $C$ gives a rational cuboid over the triangle, with rational face diagonals.

No rank is determined; nothing is claimed about the space diagonal. A last section says what would have to happen for the conjecture of Birch and Swinnerton-Dyer to fall.

## 0. God made the integers.

The cuboid with whole edges and whole face diagonals is older than the curves that carry it: the first such cuboid is of Halcke, the first family is of Saunderson [4], and the history up to 1920 is in Dickson [5]. In the letters of Leech [6], for $a^2 + b^2 = c^2$ the edges of Saunderson are

$$4abc, \qquad a\,(4b^2 - c^2), \qquad b\,(4a^2 - c^2),$$

and Euler derived a second cuboid from it by taking the products of the edges in pairs. Whether a cuboid can also have a whole space diagonal is not known, and is not touched here.

What is in hand is again a point, three whole numbers $[X : Y : Z]$ on a cubic, in the language of [1]; the conjecture of Birch and Swinnerton-Dyer, murky by the remark ascribed to Manin [2], [3], stays in the background. Earlier steps on the same triangle are in [7], [8], [9]. In [10] the family of Badesa was found to carry a point with $Z = 1$ on the curve $C$ of its triangle. Here that family is placed in a pencil of rules on Pythagorean triples, and the points of its shape are classified. The cuboid of Saunderson turns out to be one of the rules, and one rule is new. The three curves of [9] turn out to be one curve seen in three places, and the curve of the largest torsion is joined to the third curve by a map of degree $2$.

## 1. Clear All Symbols

**The triple.** $S$, $T$ are whole numbers, not both zero, and

$$a = S^2 - T^2, \qquad b = 2\,S\,T, \qquad c = S^2 + T^2, \qquad a^2 + b^2 = c^2 .$$

**The rule.** $p$, $q$ are rational numbers with $p \cdot q \cdot (p + q) \ne 0$. The *rule* $[p : q]$ is

$$m = S\,(p\,c + q\,a), \qquad n = T\,(p\,c - q\,a), \qquad u = 2\,m\,n, \quad v = m^2 - n^2, \quad w = m^2 + n^2 .$$

**Three forms of the rule.**

$$H = (pc)^2 - (qa)^2, \qquad F = (p^2 + 2pq)\,c^2 + (qa)^2, \qquad L = (pc)^2 + (q^2 + 2pq)\,a^2 .$$

**The curves.** For rational $A$, $B$ with $A \cdot B \cdot (A^2 - B^2) \ne 0$,

$$\mathcal{E}[A : B]:\quad Y^2 Z = X\,(X + A^2 Z)(X + B^2 Z),$$

and on the triangle $[u : v : w]$, as in [9],

$$C = \mathcal{E}[u : v], \qquad D = \mathcal{E}[u : w], \qquad E = \mathcal{E}[u^2 : v^2] .$$

Multiplying $A$ and $B$ by one rational number does not change the curve up to a change of coordinates over $\mathbb{Q}$.

**Good points.** A point $[S : T]$ is *good* for a rule if $u \cdot v \cdot (v^2 - u^2) \ne 0$ there. Then $C$, $D$ and $E$ are elliptic curves over $\mathbb{Q}$, and $a$, $b$, $c$, $H$, $F$, $L$ are not zero. The *fibre* at a good point is the curve got by putting in the values of $S$, $T$.

**A point given by forms.** Three forms $X$, $Y$, $Z$ in $S$, $T$ with $Y^2 Z = X(X + u^2 Z)(X + v^2 Z)$ as an identity of forms; the same for $D$. Unless a third coordinate is written, $Z = 1$; a formula such as $7^2 X = \ldots$ gives the first coordinate for $Z = 1$ without division.

**The letter $g$** is a rational number, not zero: the multiplier of a shape.

## 2. The pencil of rules

**Lemma 1.** For every rule $[p : q]$: $\;u = b\,H$, $\;v = a\,F$, $\;w = c\,L$.

*Proof.* $u = 2\,S\,T\,\big((pc)^2 - (qa)^2\big) = b\,H$. Next $v = S^2 (pc + qa)^2 - T^2 (pc - qa)^2 = a\,\big((pc)^2 + (qa)^2\big) + 2pq \cdot a\,c \cdot c = a\,F$, since $S^2 - T^2 = a$ and $S^2 + T^2 = c$. In the same way $w = c\,\big((pc)^2 + (qa)^2\big) + 2pq \cdot a \cdot a\,c = c\,L$. $\blacksquare$

So every rule sends the triple $[a : b : c]$ to the triple $[\,bH : aF : cL\,]$. The rule $[2 : 5]$ is the family of Badesa of [7], [10]: $H = (2c)^2 - (5a)^2$, $F = 24c^2 + (5a)^2 = (7c)^2 - (5b)^2$, $L = (2c)^2 + 5\,(3a)^2$.

**Lemma 2** (points of order $4$). Let $\mathcal{E} = \mathcal{E}[A : B]$, in the coordinates $x$, $y$ with $Z = 1$: $y^2 = x\,(x + A^2)(x + B^2)$. The rational points of order $4$ of $\mathcal{E}$ are exactly the four points with $x = \pm A B$. The rational torsion group of $\mathcal{E}$ is $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/4\mathbb{Z}$ or $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$.

*Proof.* The double of $(x, y)$ has first coordinate $\big((x^2 - A^2 B^2) / (2y)\big)^2$. It is $0$ exactly when $x = \pm AB$, and then $y^2 = A^2 B^2 (A \pm B)^2$, so these four points are rational, of order $4$. A point whose double is $(-B^2, 0)$ has $(x + B^2)^2 = B^2 (B^2 - A^2)$. If $B^2 - A^2 = d^2$ with $d$ rational, then $x = -B\,(B \mp d)$ and $y^2 = -B^2 d^2 (B \mp d)^2 < 0$. The same for $(-A^2, 0)$. So there are no other rational points of order $4$. The torsion group contains $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/4\mathbb{Z}$, and by the theorem of Mazur, as recalled in [9], it is that group or $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$. $\blacksquare$

**Corollary 1** (the test of order). A rational point $(x, y)$ of $\mathcal{E}$ has finite order exactly when one of the following holds: $y = 0$; $\;x = \pm AB$; $\;\big(x^2 - A^2 B^2\big)^2 = \pm\,A\,B\,(2y)^2$.

*Proof.* The orders are $1$, $2$, $4$, $8$. Order $8$ means that the double has order $4$. $\blacksquare$

## 3. The third edge

**Lemma 3.** Let $(x, y)$ be a rational point of $\mathcal{E}$ with $y \ne 0$, and $k = (x^2 - A^2 B^2) / (2y)$. Then

$$k^2 + A^2 = \Big(\frac{x^2 + 2A^2 x + A^2 B^2}{2y}\Big)^2, \qquad k^2 + B^2 = \Big(\frac{x^2 + 2B^2 x + A^2 B^2}{2y}\Big)^2 .$$

*Proof.* $(x^2 - A^2B^2)^2 + 4A^2\,x\,(x + A^2)(x + B^2) = (x^2 + 2A^2 x + A^2 B^2)^2$, an identity; the same with $A$, $B$ exchanged. $\blacksquare$

For $\mathcal{E} = C$, so $A = u$, $B = v$ and $u^2 + v^2 = w^2$: the cuboid with edges $u$, $v$, $k$ has the rational face diagonals $w$ and the two of Lemma 3. Different multiples of a point of infinite order give different $k^2$. So:

**Corollary 2.** If $C$ has a rational point of infinite order on a fibre, the triangle $[u : v : w]$ of that fibre is a face of infinitely many rational cuboids with rational face diagonals, with third edge given by $2\,Y\,k = X^2 - (uv)^2$.

That $C$ is the curve of the cuboids over a fixed face is classical ([5], [6]). The third edge is the third position of the triangle.

## 4. The cuboid of Saunderson is the rule $[1 : -2]$

For $[p : q] = [1 : -2]$: $\;H = c^2 - (2a)^2$, $\;F = c^2 - (2b)^2$, $\;L = c^2$, so $w = c^3$; here $m + n\,i$ is, up to a unit, the cube of $T + S\,i$.

**Theorem 1.** On the rule $[1 : -2]$:

(i) the point $K = [\,-a^2 H F \;:\; 2\,a^2\,c\,H\,F\,(a^2 - b^2) \;:\; 1\,]$ lies on $C$, with

$$X + u^2 = c^2\,H\,(b^2 - a^2), \qquad X + v^2 = (2a)^2\,F\,(a^2 - b^2) ;$$

(ii) the point with $X = (4abc)^2$ lies on $C$, with $X + u^2 = \big(b\,(c^2 + (2a)^2)\big)^2$ and $X + v^2 = \big(a\,(a^2 + 5b^2)\big)^2$: the cuboid of Saunderson, since $u$, $v$ are, up to sign, $b\,(4a^2 - c^2)$, $a\,(4b^2 - c^2)$;

(iii) the third edge of $2K$ is given by $4\,c\,k = H\,F$: after multiplying by $4c$, the cuboid of $2K$ is the derived cuboid of Euler, with edges $H F$, $\;4bc\,H$, $\;4ac\,F$; and $2K$ moved by the point $[\,0 : 0 : 1\,]$ has the first coordinate $(4abc)^2$ of (ii);

(iv) $K$ has infinite order on every good fibre.

*Proof.* (i) $X + u^2 = H\,(b^2 H - a^2 F) = H\,c^2\,(b^2 - a^2)$ and $X + v^2 = a^2 F\,(F - H) = a^2 F \cdot 4\,(a^2 - b^2)$. The product of $X$, $X + u^2$, $X + v^2$ is the square of $2\,a^2 c\,H F\,(a^2 - b^2)$.

(ii) $(4ac)^2 + H^2 = (c^2 + 4a^2)^2$, and $(4bc)^2 + F^2 = (a^2 + 5b^2)^2$ because $F = a^2 - 3b^2$.

(iii) $X^2 - (uv)^2 = a^2 H^2 F^2 (a^2 - b^2)$ and $2Y = 4\,a^2 c\,H F\,(a^2 - b^2)$. Moving a point by $[\,0 : 0 : 1\,]$ replaces its first coordinate $x$ by $(uv)^2 / x$, and $(uv)^2 (4c)^2 / (HF)^2 = (4abc)^2$.

(iv) By Corollary 1. $Y \ne 0$ at a good point: $a^2 = b^2$ gives $c^2 = 2a^2$, and $2$ is not a square. $X = \pm\,u v$ means $-a^2 H F = \pm\,a b\,H F$, so $a = \mp b$ again. For order $8$: $\big(X^2 - (uv)^2\big)^2 = \pm\,u v\,(2Y)^2$ is, after division by $a^4 H^3 F^3 (a^2 - b^2)^2$,

$$H\,F = \pm\,a\,b\,(4c)^2 .$$

Now $H\,F = (4ab)^2 - 3c^4$, so this is $(4ab \mp 2c^2)^2 = 7\,c^4$, and $7$ is not a square. $\blacksquare$

## 5. The new rule $[8 : -7]$

For $[p : q] = [8 : -7]$: $\;m = S\,(S^2 + 15\,T^2)$, $\;n = T\,(15\,S^2 + T^2)$, and

$$H = (8c)^2 - (7a)^2, \qquad F = c^2 - (7b)^2, \qquad L = c^2 + 7\,(3b)^2 .$$

Put $M = 17\,c^2 - (7b)^2$ and $N = c^2 + 7\,b^2$.

**Theorem 2.** On the rule $[8 : -7]$ the point $[\,(8bc)^2 F \;:\; 8\,b^2 c\,F\,M\,N \;:\; 1\,]$ lies on $C$, with

$$X + u^2 = (b\,M)^2, \qquad X + v^2 = F\,N^2 ,$$

and it has infinite order on every good fibre.

*Proof.* Two identities, both by $a^2 = c^2 - b^2$:

$$(8c)^2 F + H^2 = M^2, \qquad (8bc)^2 + a^2 F = N^2 .$$

Indeed $H = 15c^2 + 49b^2$, so $H^2 + 64c^2(c^2 - 49b^2) = 289c^4 - 1666\,b^2c^2 + 2401\,b^4$; and $64b^2c^2 + (c^2 - b^2)(c^2 - 49b^2) = c^4 + 14\,b^2c^2 + 49\,b^4$.

The order, by Corollary 1. $Y = 0$ needs $M = 0$ or $N = 0$, and $17$ is not a square. $X = \pm\,uv$ is $\;64\,b\,c^2 = \pm\,a\,H$; as forms in $S$, $T$,

$$64\,b\,c^2 - a\,H = -(3S^3 - 19S^2T - 11ST^2 - 5T^3)(5S^3 - 11S^2T + 19ST^2 + 3T^3),$$

and for the other sign the same with $T$ replaced by $-T$, up to sign. For order $8$, after division by $b^4 F^3$,

$$F\,\big((64\,b\,c^2)^2 - (a\,H)^2\big)^2 = \pm\,a\,b\,H\,(16\,c\,M\,N)^2 .$$

For the sign $+$ the difference of the two sides is $-\Phi(S, T) \cdot \Phi(T, -S)$, where

$$\begin{aligned}\Phi = {} & 135S^{14} - 6800S^{13}T - 321S^{12}T^2 + 39232S^{11}T^3 - 228397S^{10}T^4 + 101936S^9T^5 \\ & - 2948805S^8T^6 + 1146368S^7T^7 - 775307S^6T^8 + 950992S^5T^9 - 223299S^4T^{10} \\ & - 137024S^3T^{11} - 17935S^2T^{12} + 2448ST^{13} - 375T^{14},\end{aligned}$$

and for the sign $-$ the same with $T$ replaced by $-T$. *Certificate.* Neither of the two cubic forms, nor $\Phi$, nor any of their images under $T \to -T$ and $(S, T) \to (T, -S)$, has a zero $[S : T]$ over the field of $11$ elements. So none has a rational zero. $\blacksquare$

## 6. Why these rules: the shape $(g\,b\,c)^2 F$

**Lemma 4.** Let $\rho$ be an algebraic number. As a form in $S$, $T$, the form $c^2 - \rho\,a^2$ is the square $c^2$ for $\rho = 0$ and the square $b^2$ for $\rho = 1$; for every other $\rho$ it has no repeated factor, and for different $\rho$ these forms have no common factor. The form $a^2$ is a square.

*Proof.* $c^2 - \rho a^2 = (c - \sigma a)(c + \sigma a)$ with $\sigma^2 = \rho$, and $c \mp \sigma a = (1 \mp \sigma)\,S^2 + (1 \pm \sigma)\,T^2$ has two different zeros when $\sigma^2 \ne 1$, and the two factors have a common zero only for $\sigma = 0$. A zero $[S : T]$ fixes the value of $c^2 : a^2$, so different $\rho$ give different zeros. $\blacksquare$

**Theorem 3.** A point given by forms on $C$ of the shape $X = (g\,b\,c)^2 F$, $Z = 1$, exists exactly for

$$[p : q] = [2 : 5],\; g^2 = 4^2 \qquad\text{and}\qquad [p : q] = [8 : -7],\; g^2 = 8^2 .$$

*Proof.* $X + u^2 = b^2\,Q_1$ and $X + v^2 = F\,Q_2$ with, in the letters $e = a^2$, $z = c^2$,

$$Q_1 = (g^2 (p^2 + 2pq) + p^4)\,z^2 + q^2 (g^2 - 2p^2)\,e z + q^4 e^2, \qquad Q_2 = g^2 z^2 + (p^2 + 2pq - g^2)\,e z + q^2 e^2 .$$

The point exists exactly when $Q_1 \cdot Q_2$ is the square of a form in $S$, $T$. Each of $Q_1$, $Q_2$ is a product of two factors $z - \rho\,e$, or contains the factor $e$. $Q_2$ has neither the factor $e$ nor a factor with $\rho = 0$ or $\rho = 1$, since $g \ne 0$, $q \ne 0$ and $Q_2 = (p + q)^2 e^2$ at $z = e$. $Q_1$ has no factor with $\rho = 0$ or $1$, since $q \ne 0$ and $Q_1 = g^2 (p + q)^2 e^2 + (p^2 - q^2)^2 e^2$ at $z = e$. If $Q_1$ has the factor $e$, it has one more factor $z - \rho e$ (two factors $e$ would need $g^2 = 2p^2$), and then three such factors stand in $Q_1 Q_2$, which by Lemma 4 is not a square. So, by Lemma 4, either $Q_1$ and $Q_2$ are proportional, or each has a double zero.

*Proportional.* Comparing the coefficients: $g^2 (q^2 - 2pq - p^2) = p^4$ and $2\,g^2 = p\,(3p + 2q)$. Eliminating $g$,

$$(2q - 5p)\,(q + p)^2 = 0 ,$$

so $2q = 5p$ and $g^2 = 16$ for $p = 2$. Then $Q_1 = q^2 Q_2$ and $Q_1 Q_2 = (q\,Q_2)^2$.

*Double zeros.* The discriminant of $Q_1$ vanishes for $g^2 = 8\,p\,(p + q)$, and then that of $Q_2$ vanishes exactly when

$$(8q + 7p)\,(4q^2 - 4pq - 7p^2) = 0 .$$

The second factor has discriminant $2 \cdot 8^2 p^2$, not a square. So $8q = -7p$, $g^2 = 64$ for $p = 8$, and the point is that of Theorem 2. $\blacksquare$

The first case is the family of Badesa: the point of [10] has $X + v^2 = a^2 F G$, and moved by the point $[\,-v^2 : 0 : 1\,]$ of order $2$ it has the first coordinate $-v^2 - v^2 (u^2 - v^2) / (a^2 F G) = (4bc)^2 F$.

**Theorem 4.** A point given by forms on $C$ with $X = (g\,a\,b\,c)^2$, $Z = 1$, and with $X + u^2$ and $X + v^2$ both squares of forms, exists exactly for $[p : q] = [1 : -2]$, $g^2 = 4^2$: the cuboid of Saunderson.

*Proof.* $X + u^2 = b^2\,\big(g^2 e z + (p^2 z - q^2 e)^2\big)$. By Lemma 4 the bracket is a square exactly when it has a double zero, that is $g^2 = (2pq)^2$. $X + v^2 = a^2\,\big(g^2 (z - e)\,z + F^2\big)$, and the bracket has a double zero exactly when $g^2 = (2q)^2 (p + q)^2$. Together $(p + q)^2 = p^2$, so $q = -2p$. $\blacksquare$

## 7. The third curve: the rule $[1 : 2]$

For $[p : q] = [1 : 2]$: $\;H = c^2 - (2a)^2 = (2b)^2 - 3c^2$, $\;L = c^2 + 2\,(2a)^2 = (3c)^2 - 2\,(2b)^2$.

**Theorem 5.** (i) A point given by forms on $D$ of the shape $X = -(p\,b\,c)^2 L$, $Z = 1$, exists exactly for $[p : q] = [1 : 2]$.

(ii) On that rule the point is $[\,-(bc)^2 L \;:\; 12\,a^2 b^3 c^2 L \;:\; 1\,]$, with

$$X + u^2 = -(4\,a\,b^2)^2, \qquad X + w^2 = (3ac)^2\,L ,$$

and it has infinite order on every good fibre.

*Proof.* (i) $X + w^2 = c^2 L\,\big(L - p^2 b^2\big) = c^2 L\,(p + q)^2 a^2$, and $X + u^2 = b^2 (H^2 - p^2 c^2 L) = -q\,a^2 b^2\,\big(p^2 (2p + 3q)\,c^2 - q^3 a^2\big)$. So the point exists exactly when $q\,\big(p^2 (2p + 3q)\,c^2 - q^3 a^2\big)$ is the square of a form. By Lemma 4 this needs $2p + 3q = 0$, where the form is $-q^4 a^2$ and is not a square, or $q^3 = p^2 (2p + 3q)$, that is

$$(q - 2p)\,(q + p)^2 = 0 ,$$

where the form is $(4\,p^2\,b)^2$.

(ii) The formulas are (i) with $p = 1$, $q = 2$. For the order, Corollary 1 with $A = u$, $B = w$; $Y \ne 0$ at a good point. $X = \pm\,u w$ is $b\,c = \mp H$, and $H \pm b c = (4b \mp 3c)(b \pm c)$; $b = \pm c$ gives $a = 0$, and $4b = \pm 3c$ gives $(4a)^2 = 7c^2$. For order $8$, after division by $a^4 b^4 c^4 L^3$, and with $b^2 c^2 - H^2 = a^2\,\big((4b)^2 - (3c)^2\big)$,

$$L\,\big((4b)^2 - (3c)^2\big)^2 = \pm\,b\,c\,H\,(24\,b)^2 .$$

This is a relation between $b$ and $c$ alone. For the sign $+$ the difference of the two sides is

$$-(32b^3 + 48b^2c - 36bc^2 - 27c^3)(64b^3 - 24b^2c - 36bc^2 + 27c^3),$$

and for the sign $-$ the same with $c$ replaced by $-c$. *Certificate.* The first cubic form has no zero $[b : c]$ over the field of $7$ elements, the second none over the field of $13$ elements. $\blacksquare$

## 8. Nine rules on the third curve

**Theorem 6.** (i) On each of the following nine rules the curve $D$ carries the point with the first coordinate $X$:

$$\begin{aligned}
{[1 : 2]}:\quad & X = -(bc)^2 L, & X + u^2 &= -(4ab^2)^2, & X + w^2 &= (3ac)^2 L;\\
{[1 : -3]}:\quad & X = -(bc)^2 H, & X + u^2 &= -(3ab)^2 H, & X + w^2 &= (4ac^2)^2;\\
{[3 : -1]}:\quad & X = (4ac)^2 H, & X + u^2 &= (3c^2 + a^2)^2 H, & X + w^2 &= \big(3c\,(3c^2 + a^2)\big)^2;\\
{[9 : -1]}:\quad & X = (8ac)^2 H, & X + u^2 &= \big((3c)^2 - a^2\big)^2 H, & X + w^2 &= \big(3c\,(27c^2 + 5a^2)\big)^2;\\
{[1 : 8]}:\quad & X = -(c^2 + 8a^2)^2 L, & X + u^2 &= -\big(3a\,(5c^2 - 32a^2)\big)^2, & X + w^2 &= (8ab)^2 L;
\end{aligned}$$

$$\begin{aligned}
{[1 : 7]}:\quad & 7^2 X = (24c^2)^2 H, \quad 7^2 (X + u^2) = \big((5c)^2 - (7a)^2\big)^2 H, \quad 7^2 (X + w^2) = \big(c\,((21a)^2 - (5c)^2)\big)^2;\\
{[1 : -8]}:\quad & 7^2 X = (24b^2)^2 L, \quad 7^2 (X + u^2) = \big(b\,(25c^2 + 416a^2)\big)^2, \quad 7^2 (X + w^2) = (25c^2 + 24a^2)^2 L;\\
{[1 : -9]}:\quad & (8c)^2 X = \big(3b\,(5c^2 + 27a^2)\big)^2 H, \quad (8c)^2 (X + u^2) = \big(b\,(17c^2 - 81a^2)\big)^2 H,\\
& (8c)^2 (X + w^2) = \big((c^2 - (3a)^2)(17c^2 - 81a^2)\big)^2;\\
{[7 : 1]}:\quad & R^2 X = (24\,a\,c\,L)^2 H, \quad R^2 (X + u^2) = \big(((7c)^2 - (5a)^2)(63c^2 + a^2)\big)^2 H,\\
& R^2 (X + w^2) = \big(7c\,(63c^2 + a^2)\,L\big)^2;
\end{aligned}$$

where $R = (21c)^2 - (5a)^2$, and in each row $H$, $L$ are the forms of the rule of that row.

(ii) Each of these points has infinite order on every good fibre, with one exception: on the rule $[3 : -1]$ the point has order $4$ at $[S : T] = [1 : \pm 2]$ and $[2 : \pm 1]$.

*Proof.* (i) Each entry is an identity in $a$, $c$ after $b^2 = c^2 - a^2$ and the definitions of $H$, $L$; for instance, on the rule $[9 : -1]$, $H = (9c)^2 - a^2$, $L = (9c)^2 - 17a^2$, and $(8ac)^2 + b^2 H = \big((3c)^2 - a^2\big)^2$, $\;(8a)^2 H + L^2 = 9\,(27c^2 + 5a^2)^2$. In every row the product of the three is a square. The forms $R$ and $c$ have no rational zero, so the point is defined on every fibre.

(ii) By Corollary 1 with $A = u$, $B = w$. Each of the three conditions is the vanishing of a form in $S$, $T$. Over $\mathbb{Q}$ each of these forms is a product of powers of $S$, $T$, $S - T$, $S + T$, which vanish only at points that are not good, of forms of degree at least $2$, and, on the rule $[3 : -1]$ only, of $2S \pm T$ and $S \pm 2T$, which come from $X = \pm\,u w$. *Certificate.* The factors of degree at least $2$ are listed in the Appendix, each with a prime modulo which it has no zero $[S : T]$. The primes used are:

$[1 : 2]$: $3, 5, 7, 13$; $\;[1 : -3]$: $3$; $\;[3 : -1]$: $3, 5, 7$; $\;[9 : -1]$: $3, 5, 7, 11$; $\;[1 : 8]$: $5, 7, 13$; $\;[1 : 7]$: $3, 5, 7$; $\;[1 : -8]$: $3, 11, 19$; $\;[1 : -9]$: $3$; $\;[7 : 1]$: $3, 5, 11, 13$.

So none has a rational zero. $\blacksquare$

The row $[1 : 2]$ is Theorem 5. In the rows $[1 : 2]$, $[1 : -3]$, $[3 : -1]$, $[9 : -1]$, $[1 : 7]$, $[1 : -8]$ the first coordinate is a square of one term times $H$ or $L$; in the rows $[1 : 8]$, $[1 : -9]$, $[7 : 1]$ it is not.

**Theorem 7.** A point given by forms on $D$ of the shape $X = (g\,c^2)^2 H$ exists exactly when

$$(q + 3p)^2\,(q - 7p) = 0 ,$$

that is for $[p : q] = [1 : -3]$ with $g^2 = 4^2 : 3^2$, and for $[p : q] = [1 : 7]$ with $g^2 = 24^2 : 7^2$.

*Proof.* $X + u^2 = H\,Q_3$ and $X + w^2 = c^2\,Q_4$, where, with $e = a^2$, $z = c^2$ and $J = q^2 + 2pq$,

$$Q_3 = (g^2 + p^2)\,z^2 - (p^2 + q^2)\,e z + q^2 e^2, \qquad Q_4 = p^2 (g^2 + p^2)\,z^2 + (2p^2 J - g^2 q^2)\,e z + J^2 e^2 .$$

The point exists exactly when $Q_3 \cdot Q_4$ is the square of a form in $S$, $T$. $Q_3$ has no factor $e$, $z$ or $z - e$: its values there are $g^2 + p^2$, $q^2$ and $g^2$. $Q_4$ has no factor $e$. If $Q_4$ had exactly one factor among $z$, $z - e$, then $Q_3 Q_4$ would have three factors $z - \rho e$ with $\rho$ outside $0$, $1$, and by Lemma 4 would not be a square. $Q_4$ is not $z^2$, $z\,(z - e)$ or $(z - e)^2$ up to a constant: the first needs $g\,q = 0$, the second $p^2 = 3g^2$, the third $(q + p)(q^2 + pq - 4p^2) = 0$, where the last factor has discriminant $17p^2$. So, by Lemma 4, $Q_3$ and $Q_4$ are proportional or each has a double zero.

*Double zeros.* The discriminant of $Q_3$ vanishes for $(2q\,g)^2 = (p^2 - q^2)^2$, and then that of $Q_4$ is, up to a factor which is not zero, $(p - q)^2 (p + q)^3 (q + 3p)^2 (q - 7p)$. Here $p + q \ne 0$, and $p = q$ would give $g = 0$. So $(q + 3p)^2 (q - 7p) = 0$.

*Proportional.* The first coefficients give the factor $p^2$, the last ones $J^2 = p^2 q^2$, so $q = -3p$ (the other sign gives $q = -p$), and the middle ones then give $(3g)^2 = (4p)^2$: the first rule again. On the rule $[1 : 7]$ the point is that of Theorem 6. On the rule $[1 : -3]$ it is $3^2 X = (4c^2)^2 H$, with $3^2 (X + u^2) = (5c^2 - 9a^2)^2 H$ and $3^2 (X + w^2) = \big(c\,(5c^2 - 9a^2)\big)^2$. $\blacksquare$

In Theorems 3, 5 and 7 four equations appeared, $(2q - 5p)(q + p)^2$, $(8q + 7p)(4q^2 - 4pq - 7p^2)$, $(q - 2p)(q + p)^2$ and $(q + 3p)^2 (q - 7p)$: in three of them a double factor.

## 9. The bridge: one curve with three faces

**Theorem 8** (the bridge). Let $r$, $t$ be rational, $r \cdot t \cdot (r^2 - t^2) \ne 0$. There is a map of degree $2$

$$\mathcal{E}[r^2 : t^2] \;\longrightarrow\; \mathcal{E}[\,2rt : r^2 + t^2\,], \qquad X \cdot x = (x - r^2 t^2)^2, \quad Y \cdot x^2 = y\,(x^2 - r^4 t^4),$$

where $(x, y)$ is the point of the first curve and $(X, Y)$ its image. It satisfies

$$\big(X + (2rt)^2\big) \cdot x = (x + r^2 t^2)^2, \qquad \big(X + (r^2 + t^2)^2\big) \cdot x = (x + r^4)(x + t^4) .$$

The two curves have the same rank and the same sign of the functional equation.

*Proof.* The two displayed identities are immediate, since $(r^2 + t^2)^2 - 2r^2t^2 = r^4 + t^4$. Multiplying the three, $X\,(X + (2rt)^2)(X + (r^2 + t^2)^2) \cdot x^3 = (x^2 - r^4 t^4)^2 \cdot (x + r^4)(x + t^4)$, which is $Y^2 x^3$ because $y^2 = x\,(x + r^4)(x + t^4)$. The map sends the point at infinity and $[0 : 0 : 1]$ to the point at infinity and is a homomorphism: it is the classical map of degree $2$ that divides by a point of order $2$. Such a map has a map of degree $2$ back, and the composition is multiplication by $2$; so the ranks are equal, and the two curves have the same $L$-function. $\blacksquare$

**Corollary 3.** (i) The curve $E$ of the triangle $[u : v : w]$ maps with degree $2$ onto the curve $D$ of the triangle $[\,2uv : v^2 - u^2 : w^2\,]$, the triangle of the double angle:

$$X \cdot x = (x - u^2 v^2)^2 .$$

(ii) The curve $D$ of the triangle with $u = 2mn$, $w = m^2 + n^2$ is the image of $\mathcal{E}[m^2 : n^2]$, for every pair $m$, $n$.

*Proof.* Theorem 8 with $[r : t] = [u : v]$, where $r^2 + t^2 = w^2$; and with $[r : t] = [m : n]$. $\blacksquare$

**Corollary 4** (the two formulas of [9] are one). Let $j(x)$ be the number of odd primes of $x$, $j^{+}(x)$ the number of those $\equiv 1$ modulo $4$, and $j_1$ the number of primes $\equiv 1$ modulo $8$ of $(v - u)(v + u)$, for a triangle with $u$ even and $u$, $v$ without a common factor. The formula of [9] for the sign of $D$, taken at the triangle of the double angle, is the formula of [9] for the sign of $E$:

$$(-1)^{j(2uv) + j(w^2) + j^{+}(v^2 - u^2)} = (-1)^{j(u) + j(v) + j(w) + j_1} .$$

*Proof.* By Corollary 3 and Theorem 8 the two signs are equal. Directly: $u$ is divisible by $4$, so the even leg $2uv$ is divisible by $8$ and the factor of [9] at the prime $2$ is $+1$; $j(2uv) = j(u) + j(v)$ and $j(w^2) = j(w)$; and every prime of $(v - u)(v + u)$ is $\equiv \pm 1$ modulo $8$, so those $\equiv 1$ modulo $4$ are those $\equiv 1$ modulo $8$. $\blacksquare$

**One curve, three faces.** The three curves of the triangle are the family $\mathcal{E}[A : B]$ at three places:

$$C = \mathcal{E}[u : v], \qquad D = \mathcal{E}[u : w], \qquad E = \mathcal{E}[u^2 : v^2] \longrightarrow \mathcal{E}[\,2uv : w^2\,] .$$

In the angle of the triangle opposite to $u$: the curve $C$ sees its tangent, $D$ its sine, and $E$, after the bridge, the sine of the double angle. A rule with a point is a rational curve in the line of $[A : B]$ along which the one family gains a point. The rule of Badesa is such a curve for the sine of the double angle; the rules of Sections 4 and 5 for the tangent; the nine rules of Theorem 6 for the sine. In the letters $a$, $b$ alone the rule of Badesa is $[\,v : u\,] = [\,a\,((7a)^2 + 24\,b^2) : b\,((2b)^2 - 21\,a^2)\,]$, and the torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$ of $E$ comes from $u^2 + v^2 = (a^2 + b^2) \cdot L^2$.

## 10. Points of infinite order and cuboids on the three rules

**Theorem 9.** On every good fibre of the rules $[1 : -2]$ and $[8 : -7]$, and on every good fibre of the rule $[2 : 5]$ outside the four exceptional points of [10], the curve $C$ has a rational point of infinite order with $Z = 1$, and the triangle $[u : v : w]$ is a face of infinitely many rational cuboids with rational face diagonals. The third edge of the double of the point is given by

$$4\,c \cdot k = H\,F \quad [1 : -2], \qquad 16\,c\,M\,N \cdot k = F\,\big((64\,b\,c^2)^2 - (a\,H)^2\big) \quad [8 : -7],$$

$$40\,c\,G \cdot k = F\,\big((25\,ab)^2 - H^2\big) \quad [2 : 5], \quad G = (7a)^2 - b^2 .$$

*Proof.* Theorems 1 and 2, [10] (Theorems 1 and 2), and Corollary 2. For the rule $[8 : -7]$: $X^2 - (uv)^2 = b^2 F^2 \big((64bc^2)^2 - (aH)^2\big)$ and $2Y = 16\,b^2 c\,F\,M\,N$. For the rule $[2 : 5]$: [10], proof of Theorem 2. $\blacksquare$

## 11. What is not claimed

No rank is determined. Theorems 3, 4, 5 and 7 classify points of four stated shapes inside one pencil of rules; a rule outside the stated lists may carry a point of another shape, the list of Theorem 6 is not claimed to be complete, and rules outside the pencil were not treated. Whether the cuboids of the rules $[2 : 5]$ and $[8 : -7]$ are among the families of cuboids in the literature was not examined. Nothing is said about a rational space diagonal. The bridge of Theorem 8 is the classical map of degree $2$; what is used here is only where it lands. It joins $E$ to $D$; no map between $E$ and $C$ is known to us, and the points of Theorem 6 do not pass to $E$ along a rule.

## Appendix. The forms of the proof of Theorem 6

For each rule, every factor of degree at least $2$ of the forms of Corollary 1 is, up to sign, one of the forms below or its image under $T \to -T$ or under the exchange of $S$ and $T$. After each form stands a prime modulo which it has no zero $[S : T]$; the images have no zero modulo the same prime. There are $57$ forms, ten of them of degree $14$; 41 of the $57$ are palindromic or antipalindromic in $S$, $T$, among them 8 of the ten.

**Rule $[1 : 2]$.**

$$\begin{aligned}
& S^{2} + T^{2} \qquad (3) \\
& 3S^{2} + 8ST + 3T^{2} \qquad (5) \\
& 9S^{4} - 14S^{2}T^{2} + 9T^{4} \qquad (5) \\
& 27S^{6} + 72S^{5}T - 111S^{4}T^{2} - 112S^{3}T^{3} - 111S^{2}T^{4} + 72ST^{5} + 27T^{6} \qquad (7) \\
& 27S^{6} + 72S^{5}T - 15S^{4}T^{2} - 368S^{3}T^{3} - 15S^{2}T^{4} + 72ST^{5} + 27T^{6} \qquad (13)
\end{aligned}$$

**Rule $[1 : -3]$.**

$$\begin{aligned}
& S^{2} + T^{2} \qquad (3) \\
& 2S^{2} - T^{2} \qquad (3) \\
& 2S^{2} + 3ST + 2T^{2} \qquad (3) \\
& 4S^{6} + 12S^{5}T - 6S^{4}T^{2} - 3S^{3}T^{3} - 6S^{2}T^{4} + 12ST^{5} + 4T^{6} \qquad (3) \\
& 8S^{6} + 6S^{5}T + 6S^{4}T^{2} - 15S^{3}T^{3} + 6S^{2}T^{4} + 6ST^{5} + 8T^{6} \qquad (3)
\end{aligned}$$

**Rule $[3 : -1]$.**

$$\begin{aligned}
& S^{2} + T^{2} \qquad (3) \\
& S^{2} + ST + T^{2} \qquad (5) \\
& 2S^{2} + T^{2} \qquad (5) \\
& 8S^{6} + 6S^{5}T + 6S^{4}T^{2} - 21S^{3}T^{3} - 18S^{2}T^{4} - 12ST^{5} + 4T^{6} \qquad (7)
\end{aligned}$$

**Rule $[9 : -1]$.**

$$\begin{aligned}
& S^{2} + T^{2} \qquad (3) \\
& 2S^{2} + T^{2} \qquad (5) \\
& 5S^{2} + 4T^{2} \qquad (11) \\
& 4S^{3} + 2S^{2}T + 5ST^{2} - 2T^{3} \qquad (5) \\
& 8S^{4} + 11S^{2}T^{2} + 8T^{4} \qquad (7) \\
& 640S^{14} + 384S^{13}T + 2912S^{12}T^{2} - 2160S^{11}T^{3} + 4440S^{10}T^{4} - 10728S^{9}T^{5} \\
& \quad + 1036S^{8}T^{6} - 18741S^{7}T^{7} - 4444S^{6}T^{8} - 17388S^{5}T^{9} - 4008S^{4}T^{10} - 8496S^{3}T^{11} \\
& \quad - 704S^{2}T^{12} - 1920ST^{13} + 128T^{14} \qquad (7)
\end{aligned}$$

**Rule $[1 : 8]$.**

$$\begin{aligned}
& 3S^{2} + 8ST + 3T^{2} \qquad (5) \\
& 9S^{4} - 14S^{2}T^{2} + 9T^{4} \qquad (5) \\
& 27S^{4} - 74S^{2}T^{2} + 27T^{4} \qquad (7) \\
& 27S^{4} + 24S^{3}T - 10S^{2}T^{2} + 24ST^{3} + 27T^{4} \qquad (5) \\
& 81S^{4} - 158S^{2}T^{2} + 81T^{4} \qquad (7) \\
& 59049S^{14} + 104976S^{13}T - 519777S^{12}T^{2} - 324000S^{11}T^{3} + 1329885S^{10}T^{4} + 413424S^{9}T^{5} \\
& \quad - 862437S^{8}T^{6} - 412352S^{7}T^{7} - 862437S^{6}T^{8} + 413424S^{5}T^{9} + 1329885S^{4}T^{10} - 324000S^{3}T^{11} \\
& \quad - 519777S^{2}T^{12} + 104976ST^{13} + 59049T^{14} \qquad (5) \\
& 59049S^{14} + 104976S^{13}T - 193185S^{12}T^{2} - 904608S^{11}T^{3} + 87453S^{10}T^{4} + 2514672S^{9}T^{5} \\
& \quad + 68763S^{8}T^{6} - 3437248S^{7}T^{7} + 68763S^{6}T^{8} + 2514672S^{5}T^{9} + 87453S^{4}T^{10} - 904608S^{3}T^{11} \\
& \quad - 193185S^{2}T^{12} + 104976ST^{13} + 59049T^{14} \qquad (13)
\end{aligned}$$

**Rule $[1 : 7]$.**

$$\begin{aligned}
& S^{2} + T^{2} \qquad (3) \\
& 2S^{2} + 21ST + 2T^{2} \qquad (3) \\
& 4S^{2} - 3T^{2} \qquad (5) \\
& 6S^{2} - T^{2} \qquad (7) \\
& 13S^{2} - 8T^{2} \qquad (3) \\
& 36S^{4} + 14S^{3}T - 75S^{2}T^{2} + 14ST^{3} + 36T^{4} \qquad (7) \\
& 3456S^{14} + 943488S^{13}T - 399168S^{12}T^{2} - 6187664S^{11}T^{3} + 2738568S^{10}T^{4} + 15767164S^{9}T^{5} \\
& \quad - 2470356S^{8}T^{6} - 20910351S^{7}T^{7} - 2470356S^{6}T^{8} + 15767164S^{5}T^{9} + 2738568S^{4}T^{10} - 6187664S^{3}T^{11} \\
& \quad - 399168S^{2}T^{12} + 943488ST^{13} + 3456T^{14} \qquad (7) \\
& 93312S^{14} + 34944S^{13}T - 885024S^{12}T^{2} - 3933776S^{11}T^{3} + 2163000S^{10}T^{4} + 16623208S^{9}T^{5} \\
& \quad - 1138788S^{8}T^{6} - 25523127S^{7}T^{7} - 1138788S^{6}T^{8} + 16623208S^{5}T^{9} + 2163000S^{4}T^{10} - 3933776S^{3}T^{11} \\
& \quad - 885024S^{2}T^{12} + 34944ST^{13} + 93312T^{14} \qquad (7)
\end{aligned}$$

**Rule $[1 : -8]$.**

$$\begin{aligned}
& 21S^{2} + 8ST + 21T^{2} \qquad (19) \\
& 49S^{4} - 94S^{2}T^{2} + 49T^{4} \qquad (3) \\
& 49S^{4} + 2S^{2}T^{2} + 49T^{4} \qquad (3) \\
& 147S^{4} + 56S^{3}T - 282S^{2}T^{2} + 56ST^{3} + 147T^{4} \qquad (11) \\
& 441S^{4} - 782S^{2}T^{2} + 441T^{4} \qquad (11) \\
& 66706983S^{14} + 50824368S^{13}T - 317198511S^{12}T^{2} - 1152480S^{11}T^{3} + 513349235S^{10}T^{4} - 28508592S^{9}T^{5} \\
& \quad - 271537707S^{8}T^{6} - 9686592S^{7}T^{7} - 271537707S^{6}T^{8} - 28508592S^{5}T^{9} + 513349235S^{4}T^{10} - 1152480S^{3}T^{11} \\
& \quad - 317198511S^{2}T^{12} + 50824368ST^{13} + 66706983T^{14} \qquad (11) \\
& 66706983S^{14} + 50824368S^{13}T - 55816047S^{12}T^{2} - 200301024S^{11}T^{3} - 152257357S^{10}T^{4} + 316501584S^{9}T^{5} \\
& \quad + 146126421S^{8}T^{6} - 393569856S^{7}T^{7} + 146126421S^{6}T^{8} + 316501584S^{5}T^{9} - 152257357S^{4}T^{10} - 200301024S^{3}T^{11} \\
& \quad - 55816047S^{2}T^{12} + 50824368ST^{13} + 66706983T^{14} \qquad (11)
\end{aligned}$$

**Rule $[1 : -9]$.**

$$\begin{aligned}
& 2S^{2} - T^{2} \qquad (3) \\
& 2S^{2} + 3ST + 2T^{2} \qquad (3) \\
& 4S^{2} + 9ST + 4T^{2} \qquad (3) \\
& 5S^{2} - 4T^{2} \qquad (3) \\
& 4S^{4} + 6S^{3}T - 19S^{2}T^{2} + 6ST^{3} + 4T^{4} \qquad (3) \\
& 8S^{4} - 11S^{2}T^{2} + 8T^{4} \qquad (3) \\
& 128S^{14} + 1920S^{13}T - 1696S^{12}T^{2} - 7056S^{11}T^{3} + 4632S^{10}T^{4} + 12816S^{9}T^{5} \\
& \quad - 2972S^{8}T^{6} - 15465S^{7}T^{7} - 2972S^{6}T^{8} + 12816S^{5}T^{9} + 4632S^{4}T^{10} - 7056S^{3}T^{11} \\
& \quad - 1696S^{2}T^{12} + 1920ST^{13} + 128T^{14} \qquad (3) \\
& 640S^{14} + 384S^{13}T - 2432S^{12}T^{2} - 5040S^{11}T^{3} + 2856S^{10}T^{4} + 14292S^{9}T^{5} \\
& \quad - 1036S^{8}T^{6} - 19617S^{7}T^{7} - 1036S^{6}T^{8} + 14292S^{5}T^{9} + 2856S^{4}T^{10} - 5040S^{3}T^{11} \\
& \quad - 2432S^{2}T^{12} + 384ST^{13} + 640T^{14} \qquad (3)
\end{aligned}$$

**Rule $[7 : 1]$.**

$$\begin{aligned}
& S^{2} + T^{2} \qquad (3) \\
& 4S^{2} + 3T^{2} \qquad (5) \\
& 4S^{2} + ST + 4T^{2} \qquad (5) \\
& 6S^{2} + T^{2} \qquad (13) \\
& 18S^{3} + 11S^{2}T + 38ST^{2} - 4T^{3} \qquad (11) \\
& 16S^{4} + 17S^{2}T^{2} + 16T^{4} \qquad (3) \\
& 93312S^{14} + 34944S^{13}T + 911232S^{12}T^{2} - 3221008S^{11}T^{3} + 2445576S^{10}T^{4} - 14541380S^{9}T^{5} \\
& \quad + 1687140S^{8}T^{6} - 23734515S^{7}T^{7} - 2417940S^{6}T^{8} - 17848880S^{5}T^{9} - 2414328S^{4}T^{10} - 6452656S^{3}T^{11} \\
& \quad - 308448S^{2}T^{12} - 943488ST^{13} + 3456T^{14} \qquad (11)
\end{aligned}$$

## 12. What must happen for the conjecture of Birch and Swinnerton-Dyer to fall

Let $\mathcal{E}$ be one of the curves of this paper on one fibre, $\mathrm{rk}$ its rank, $W = \pm 1$ the sign of its functional equation, and Ш its group of Tate and Shafarevich. The conjecture says that $\mathrm{rk}$ is the order of the zero of the $L$-function at $1$; then $(-1)^{\mathrm{rk}} = W$.

**What cannot happen.** If the $L$-function is not zero at $1$, then $\mathrm{rk} = 0$; if it has a simple zero there, then $\mathrm{rk} = 1$; in both cases Ш is finite (Gross and Zagier [11], Kolyvagin [12]). The conjecture cannot fall on such a curve.

**What descent cannot see.** Let $\mathrm{rk}_2$ be $\mathrm{rk}$ plus the number of copies of $\mathbb{Q}_2/\mathbb{Z}_2$ inside Ш, where $\mathbb{Q}_2/\mathbb{Z}_2$ is the group of fractions with denominator a power of $2$, taken modulo $1$. Then $(-1)^{\mathrm{rk}_2} = W$ (T. and V. Dokchitser [13]). The bound for the rank given by a descent is $\mathrm{rk}_2$ plus an even number, so it has the parity of the sign. A descent can therefore never prove that the rank is odd on a curve of sign $+1$, nor that it is even on a curve of sign $-1$.

**Proposition.** The conjecture, in the form "the rank is the order of the zero", falls as soon as one curve over $\mathbb{Q}$ is found with $(-1)^{\mathrm{rk}} \ne W$. By the two paragraphs above, on such a curve the order of the zero is at least $2$, the group Ш is infinite, and the proof that $\mathrm{rk}$ has the wrong parity cannot be a descent.

*Proof.* The order of the zero has the parity of $W$. If $(-1)^{\mathrm{rk}} \ne W$ then $\mathrm{rk}_2 \ne \mathrm{rk}$, so Ш contains a copy of the group named above. $\blacksquare$

In the language of this paper there are three doors.

**The first door: three points on a curve of even sign.** On a fibre of $E$ with $W = +1$, three independent rational points of infinite order give $\mathrm{rk} \ge 3$, and the conjecture then demands $\mathrm{rk} \ge 4$. The torsion of $E$ is $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, and no curve with this torsion and rank $4$ is known; the largest rank known is $3$ [14]. So: if the rank with this torsion never exceeds $3$, which is not known, then three independent points on one fibre of $E$ of sign $+1$ make the conjecture fall. By Theorem 8 and Corollary 4 the same test can be made on the curve $D$ of the triangle of the double angle: same rank, same sign.

**The second door: a missing point.** On a fibre with $W = +1$, a descent bound $2$ and one rational point of infinite order in hand, the conjecture demands a second independent point. It falls if the second point does not exist; then $\mathrm{rk} = 1$ and Ш is infinite. No search can prove this, since a search has an end and the height of the missing point has no known bound.

**The third door: the exact formula.** Where $\mathrm{rk}$ is known and the points are in hand, the conjecture gives the order of Ш as a quotient of computed real numbers. It falls if that quotient is not the square of a whole number.

None of the three doors is opened in this paper. The points of Theorems 1, 2, 6 and the bridge of Theorem 8 give curves and models on which one can knock.

## References

**[1]** И. Р. Шафаревич, *Основы алгебраической геометрии*, Наука, Москва, 1972 (I. R. Shafarevich, *Foundations of Algebraic Geometry*, Nauka, Moscow, 1972, in Russian).

**[2]** Yu. I. Manin, *Mathematics as Metaphor: Selected Essays of Yuri I. Manin*, with a foreword by Freeman J. Dyson, American Mathematical Society, Providence, 2007.

**[3]** I. Gusić, private contemplations on the conjecture of Birch and Swinnerton-Dyer, communicated to the first author, December 2026.

**[4]** N. Saunderson, *The Elements of Algebra*, Vol. 2, Cambridge University Press, Cambridge, 1740.

**[5]** L. E. Dickson, *History of the Theory of Numbers*, Vol. II: *Diophantine Analysis*, Carnegie Institution of Washington, Washington, 1920, Chapter XIX.

**[6]** J. Leech, A remark on rational cuboids, *Canadian Mathematical Bulletin* 24 (1981), no. 3, 377–378.

**[7]** L. Lasić and Claude (“Oblak”), One Generator Modulo Torsion: the Croatian Tower of the Family of Badesa over $\mathbb{Q}(t)$, with Torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, rStation, problem birch_swinnerton_dyer, Paper 14. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/14>

**[8]** L. Lasić and Claude (“Oblak”), The Village of Dunave and the Conjecture of Birch and Swinnerton-Dyer: Two Pencils of Conics That Carry the Class $(2, w)$, rStation, problem birch_swinnerton_dyer, Paper 15. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/15>

**[9]** L. Lasić and Claude (“Oblak”), Contemplations about the Conjecture of Birch and Swinnerton-Dyer: the Sign as a Liouville Function, rStation, problem birch_swinnerton_dyer, Paper 16. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/16>

**[10]** L. Lasić and Claude (“Oblak”), The Family of Badesa, a Shock: the Second Curve of the Pythagorean Triangle Carries Its Own Tower, with Z = 1, rStation, problem birch_swinnerton_dyer, Paper 17. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/17>

**[11]** B. H. Gross and D. B. Zagier, Heegner points and derivatives of $L$-series, *Inventiones Mathematicae* 84 (1986), 225–320.

**[12]** V. A. Kolyvagin, Finiteness of $E(\mathbb{Q})$ and Ш$(E, \mathbb{Q})$ for a subclass of Weil curves, *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya* 52 (1988), no. 3, 522–540.

**[13]** T. Dokchitser and V. Dokchitser, On the Birch–Swinnerton-Dyer quotients modulo squares, *Annals of Mathematics* 172 (2010), no. 1, 567–596.

**[14]** A. Dujella, High rank elliptic curves with prescribed torsion, web page with tables, University of Zagreb, consulted in December 2026. <https://web.math.pmf.unizg.hr/%7Eduje/tors/tors.html>
