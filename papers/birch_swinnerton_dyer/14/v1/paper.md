# One Generator Modulo Torsion: the Croatian Tower of the Family of Badesa over $\mathbb{Q}(t)$, with Torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

Let $a = S^2 - T^2$, $b = 2ST$, $c = S^2 + T^2$ be the Pythagorean triple of the point $[S : T]$. Then

$$u = b\,(4c^2 - 25a^2), \qquad v = a\,(49c^2 - 25b^2), \qquad w = c\,(49a^2 + 4b^2)$$

is again a Pythagorean triple, and $Y^2Z = X(X + u^4Z)(X + v^4Z)$ is the family of elliptic curves with torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$ communicated by J. Badesa, together with a section of infinite order. We determine its group of sections:

$$E\bigl(\mathbb{Q}(t)\bigr) \;=\; \langle J_8\rangle \oplus \langle J_2\rangle \oplus \langle P\rangle \;\cong\; \mathbb{Z}/8\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z} .$$

The rank is at most one by the criterion of Gusić and Tadić at the fibre $[S : T] = [8 : 11]$; there the criterion is a statement about fifteen squarefree whole numbers, checked by eye, and the two-Selmer group has dimension three, proved by an explicit certificate: the local images at the nineteen bad places, and nineteen conditions on quadratic residues in nineteen unknowns, of rank sixteen. That $P$ is not a multiple of another section follows from the height of Shioda: the height of $P$ is $35$ halves, every height on this surface is a whole number of eighths, and $140 = 2^2 \times 5 \times 7$ is divisible by no square other than $1$ and $4$; the class of $P$ modulo squares excludes $4$. On every good fibre the value of $P$ has infinite order, so every curve of the family has positive rank; and on a good fibre of sign $+1$ there is, by Monsky, either a point of infinite order that is the value of no section, or a copy of $\mathbb{Q}_2/\mathbb{Z}_2$ in the group of Shafarevich and Tate. No analytic rank is determined in this paper.

## 0. God made the integers.

A rational number other than zero is, in exactly one way, a squarefree whole number times the square of a rational number. So the group $\mathbb{Q}^{*}/\mathbb{Q}^{*2}$ of the rational numbers other than zero modulo squares is represented by the squarefree whole numbers; it is a vector space over the field $\mathbb{F}_2$ of two elements, and the sign together with the primes $2, 3, 5, \dots$ is a basis of it. We write an element of $\mathbb{Q}^{*}/\mathbb{Q}^{*2}$ by its squarefree representative, with its primes: $3 \times 5 \times 29 \times 83$. The same holds over the polynomials: an element of $\mathbb{Q}(t)^{*}$ modulo squares is, in exactly one way, an element of $\mathbb{Q}^{*}/\mathbb{Q}^{*2}$ times a product of distinct primitive irreducible polynomials with whole coefficients and positive leading coefficient.

A *tower* is a point of infinite order on an elliptic curve. This paper is about one family of curves and its group of sections over $\mathbb{Q}(t)$: one generator modulo torsion, and the proof that there is no second independent section.

**Status of statements.** *Proved*: by an argument written here; where identities enter, they are identities of forms with whole coefficients. *Proved, given $X$*: by an argument written here from the named input $X$. *Computed*: the output of a program; this label occurs only at statements marked as not used, and no theorem depends on one. The one arithmetical input of the main theorem, the two-Selmer group of one curve over $\mathbb{Q}$, is proved by the certificate of Section 9, every entry of which is a parity or a quadratic residue symbol.

## 1. The masters

**The descent.** For a curve with all points of order two rational, the map that sends a point to the classes modulo squares of its distances from the three roots is a homomorphism with kernel the doubles; over $\mathbb{Q}$ its image lies in the two-Selmer group: Mordell, in the form of Cassels [4] and Silverman [16, Ch. X].

**The specialisation.** For a non-constant curve over $\mathbb{Q}(t)$ the group of sections is finitely generated: Lang and Néron [12]. The specialisation at $t_0$ is injective for all but finitely many rational $t_0$: Silverman [17]. Gusić and Tadić [10, 11] made this effective for the curves $y^2 = (x - e_1)(x - e_2)(x - e_3)$ with $e_1$, $e_2$, $e_3$ in $\mathbb{Z}[t]$: by [11, Lemma 2.1 and (2.1)–(2.5)], the class of a section is represented by squarefree elements of $\mathbb{Z}[t]$ that divide the products of the differences of the roots; and by [11, Theorem 1.1], *if no non-constant squarefree divisor of these products in $\mathbb{Z}[t]$ takes at $t_0$ a value that is a square of a rational number, then the specialisation at $t_0$ is injective*. With one such $t_0$ and the rank of one curve over $\mathbb{Q}$ they obtain the rank over $\mathbb{Q}(t)$, and free generators [11, Section 4]; the method has determined the groups of sections of several record families, for example [7]. Section 5 below is this method, applied to one more family; nothing in it is ours except the choice of the fibre and the reading of the criterion as linear algebra over $\mathbb{F}_2$.

**The height.** For an elliptic surface over the projective line, the height pairing on the sections, its formula by intersection numbers and the local terms of the bad fibres: Shioda [15]; see also [18, Ch. III].

**The sign.** For a curve over $\mathbb{Q}$ with rank $r$, and with $\rho$ copies of $\mathbb{Q}_2/\mathbb{Z}_2$ in its group of Shafarevich and Tate, the sign of the functional equation is $+1$ exactly when $r + \rho$ is even: Monsky [14]; for all primes, T. and V. Dokchitser [6]. The finite quotient of the two-primary part of that group carries a non-degenerate alternating pairing: Cassels [3].

**The torsion.** A curve over $\mathbb{Q}$ has at most sixteen rational torsion points, and $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$ is the largest torsion group: Mazur [13]. The curves with this torsion, their two-Selmer groups and local numbers: Chan, Hanselman and Li [5]. The torsion and the rank of elliptic curves over $\mathbb{Q}$, the construction of curves of high rank with a given torsion group, and the algorithms for both: the monograph of Dujella [8], in its chapter on elliptic curves over the rationals.

**The family.** The family of Section 3 and a section of infinite order on it are due to J. Badesa [2]. The table of Dujella [9] records, for each torsion group, two different things: the largest known rank over $\mathbb{Q}(t)$ of a curve with non-constant invariant, and the largest rank known to occur for infinitely many curves over $\mathbb{Q}$. For the torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$ the table, as consulted in December 2026, enters under the first heading the lower bound $1$ with Badesa alone; under the second heading it enters the lower bound $1$ with Atkin and Morain [1], Kulesz, Lecacheux, Campbell and Goins, Rabarison, and three entries of 2026. So the earlier constructions are entered for infinitely many curves over $\mathbb{Q}$ of positive rank, and not for a curve of positive rank over $\mathbb{Q}(t)$; for their sources see [9]. The present paper adds the exact value for the family of Badesa: its rank over $\mathbb{Q}(t)$ is $1$, with an explicit generator modulo torsion.

## 2. Notation

$S$ and $T$ are the coordinates of the projective line, and $K = \mathbb{Q}(t)$ is its field of functions, $t$ being the point $[S : T]$; in the chart $T = 1$ a form in $S$, $T$ is a polynomial in $t$. A point $[S_0 : T_0]$ of the line is written with coprime whole numbers. Everything is built from the Pythagorean triple of the point,

$$a = S^2 - T^2, \qquad b = 2ST, \qquad c = S^2 + T^2, \qquad a^2 + b^2 = c^2 .$$

The forms of this paper are

$$\begin{gathered}F = 49c^2 - 25b^2 = (7c - 5b)(7c + 5b), \qquad H = 4c^2 - 25a^2 = (2c - 5a)(2c + 5a),\\ L = 49a^2 + 4b^2,\\ B = 7a - b, \qquad C = 7a^2 + 4ab + 4b^2, \qquad\qquad \overline{B} = 7a + b, \qquad \overline{C} = 7a^2 - 4ab + 4b^2 .\end{gathered}$$

The bar changes the sign of $b$; that is, it changes the sign of $T$. The exchange of $S$ and $T$ changes the sign of $a$; we call it the mirror. Three further forms occur only in the coordinates of one section:

$$M = 7a^2 + 32b^2, \qquad D = 49a^4 - 52a^2b^2 + 24b^4, \qquad N = 2401a^6 - 1960a^4b^2 + 752a^2b^4 - 512b^6 .$$

As forms in $S$ and $T$, the forms $c$, $F$, $L$, $M$, $D$, $N$ are palindromic. The *fourteen factors* are

$$S,\quad T,\quad S - T,\quad S + T,\quad c,\quad 2c - 5a,\quad 2c + 5a,\quad 7c - 5b,\quad 7c + 5b,\quad B,\quad \overline{B},\quad C,\quad \overline{C},\quad L ;$$

each is irreducible over $\mathbb{Q}$, and so are $M$, $D$, $N$.

## 3. The family of Badesa in the Croatian Pythagorean model

The *chief* is the point $[m : n]$ with

$$m = S\,(2c + 5a), \qquad n = T\,(2c - 5a),$$

the mirror images of each other, and, as for every chief,

$$u = 2mn, \qquad v = m^2 - n^2, \qquad w = m^2 + n^2, \qquad u^2 + v^2 = w^2 .$$

The curve is

$$E:\qquad Y^{2}Z = X\,(X + u^{4}Z)\,(X + v^{4}Z).$$

**Lemma 1** (a Pythagorean triple of Pythagorean triples). *[Proved.]*

$$\begin{gathered}u = b\,H, \qquad v = a\,F, \qquad w = c\,L,\\ v - u = B\,C, \qquad v + u = \overline{B}\,\overline{C}, \qquad v^4 - u^4 = B\,\overline{B}\,C\,\overline{C}\;w^2 .\end{gathered}$$

The forms $u$ and $v$ have degree $6$ in $S$, $T$ and no common zero. The bar changes the sign of $u$ and fixes $v$, $w$; the mirror changes the sign of $v$ and fixes $u$, $w$. So $[S : T]$, $[S : -T]$, $[T : S]$ and $[T : -S]$ give the same curve.

*Proof.* Each equality is an identity of forms with whole coefficients, verified by expansion; the last is the product of the two before it with $v^2 + u^2 = w^2$. The zeros of $u$ are the six points $S\,T\,H = 0$, and $v$ vanishes at none of them. $\square$

The neutral point is $O = [0 : 1 : 0]$, and the three points of order two are $[0 : 0 : 1]$, $[-u^4 : 0 : 1]$ and $[-v^4 : 0 : 1]$. The known sections are

$$\begin{aligned}J_8 &= \bigl[\,2\,u\,v\,m^2\,(m + n)^2 : \,\cdot\, : 1\,\bigr], \qquad\qquad J_2 = \bigl[\,-u^{4} : 0 : 1\,\bigr],\\ P &= \bigl[\,a^2 F\,N^2\,W \;:\; a^2 F\,N\,C\,\overline{C}\,L^2\,D\,M \;:\; W^3\,\bigr], \qquad W = 24\,b\,c .\end{aligned}$$

$J_8$ has order $8$, with $4J_8 = [0 : 0 : 1]$, and $J_2$ has order $2$; the subscript is the order. The first coordinate of $J_8$ is $u\,v\,(w + u)(w + v)$, because $w + v = 2m^2$ and $w + u = (m + n)^2$. The section of Badesa [2] is $P + J_2 = [\,-u^4 a^2 F\,M^2 D : \,\cdot\, : D^3\,]$; among the sixteen sections $P + J$, with $J$ torsion, none has a third coordinate of smaller degree than that of $P$.

**Lemma 2** (the two neighbours). *[Proved.]*
With $X = a^2 F\,N^2\,W$ and $Z = W^3$,

$$X + u^{4}Z = W\cdot C\,\overline{C}\,(L\,D)^2, \qquad X + v^{4}Z = W\cdot a^2 F\,C\,\overline{C}\,(L\,M)^2 .$$

Consequently $P$ lies on $E$.

*Proof.* Identities of forms, verified by expansion. The product $X\,(X + u^4Z)(X + v^4Z)$ is then $W^3$ times the square of the second coordinate of $P$. $\square$

The *fibre* at a point $[S_0 : T_0]$ is the curve over $\mathbb{Q}$ obtained by putting $S = S_0$, $T = T_0$. The point is *good* if $u\,v\,(v^4 - u^4)$ does not vanish there; this excludes $[0 : 1]$, $[1 : 0]$, $[1 : 1]$ and $[1 : -1]$ and no other rational point, the other factors having no rational zero. At a good point the fibre is the curve of the Pythagorean triple $u$, $v$, $w$ made coprime; the common factor removed is a product of powers of $2$, $5$ and $7$, the primes of the resultant of $u$ and $v$, and removing it changes no class.

## 4. The classes of the known sections

The descent map of $E$ over $K$ sends a section to the triple of classes of $x$, $x + v^4$, $x + u^4$ modulo squares of $K$, where $x = X\,Z^{-1}$; at a point of order two the class that is not defined directly is fixed by the rule that the product of the three is trivial. For a point $[X : Y : Z]$ with $Z = W^3$ the class of $x$ is the class of $X\,W$, and no division occurs. We write $\delta$ for this map, over $K$ and on every fibre.

A *form class* is an element of $\mathbb{Q}^{*}/\mathbb{Q}^{*2}$, the *constant*, times a product of distinct factors among the fourteen, of even total degree in $S$, $T$. Its *value* at a good point $[S_0 : T_0]$ is the class in $\mathbb{Q}^{*}/\mathbb{Q}^{*2}$ of the whole number obtained by putting $S = S_0$, $T = T_0$; the even degree makes it independent of the sign of $(S_0, T_0)$.

**Proposition 1** (the classes). *[Proved.]* With the three entries in the order $x$, $x + v^4$, $x + u^4$:

$$\begin{aligned}\delta(P) &= \bigl(\,F,\ \ F\,C\,\overline{C},\ \ C\,\overline{C}\,\bigr),\\ \delta(J_2) &= \bigl(\,-1,\ \ B\,\overline{B}\,C\,\overline{C},\ \ -B\,\overline{B}\,C\,\overline{C}\,\bigr),\\ \delta(J_8) &= \bigl(\,2\,a\,b\,F\,H,\ \ a\,c\,F\,\overline{B}\,\overline{C}\,L,\ \ 2\,b\,c\,H\,\overline{B}\,\overline{C}\,L\,\bigr).\end{aligned}$$

These three are linearly independent over $\mathbb{F}_2$; in particular $\delta(P)$ is not in the span of $\delta(J_8)$ and $\delta(J_2)$.

*Proof.* For $P$: Lemma 2. For $J_2$: the class of $x + v^4$ is that of $v^4 - u^4$, Lemma 1. For $J_8$: $x = 2\,u\,v$ times a square; the other two entries are read from the factorisations of $x + v^4$ and $x + u^4$, verified by expansion. Independence, read from the first entries: $H$ occurs only in that of $\delta(J_8)$; then $F$ only in that of $\delta(P)$; and that of $\delta(J_2)$ is the constant $-1$. $\square$

**Lemma 3** (Gusić and Tadić). *[Proved; this is  [11, (2.1)–(2.5)] for the curve $E$.]*
For every section $R$ of $E$, each entry of $\delta(R)$ is a form class whose constant is one of $1$, $-1$, $2$, $-2$. For a good point $[S_0 : T_0]$, the value of $\delta(R)$ there is $\delta$ of the value of $R$.

*Proof.* In the chart $T = 1$ the roots $0$, $-u^4$, $-v^4$ lie in $\mathbb{Z}[t]$. Hence $R$, if it is not $O$, can be written $[\,X_0 W_0 : \,\cdot\, : W_0^3\,]$ with $X_0$, $W_0$ coprime in $\mathbb{Z}[t]$ [11, (2.4)], and $X_0\,(X_0 + u^4 W_0^2)(X_0 + v^4 W_0^2)$ is a square in $\mathbb{Z}[t]$. A common prime element of two of the three factors is coprime to $W_0$ and divides one of $u^4$, $v^4$, $v^4 - u^4$. By Lemma 1 the prime elements of $\mathbb{Z}[t]$ dividing these are the fourteen factors and the whole prime $2$, which comes from $b = 2ST$ alone, the other forms being primitive. This gives the first claim; the total degree is even because the class is one of $K$. The second claim: an entry is a form class times a square of $K$, and the form class does not vanish at a good point, so the order of the entry there is even; if the three entries are finite and not zero at the point the claim is read off directly, and the points of order two and the neutral point are treated by the rule of the product, as in [11]. $\square$

## 5. The rank

Let $\mathcal{V}$ be the space, over $\mathbb{F}_2$, of form classes with constant $1$, $-1$, $2$ or $-2$. It has dimension $15$, with the basis

$$\begin{gathered} -1,\quad 2,\quad S\,T,\quad T(S - T),\quad T(S + T),\\ c,\quad 2c - 5a,\quad 2c + 5a,\quad 7c - 5b,\quad 7c + 5b,\\ B,\quad \overline{B},\quad C,\quad \overline{C},\quad L . \end{gathered} \tag{1}$$

**Lemma 4** (fifteen numbers). *[Proved.]*
At $[S_0 : T_0] = [8 : 11]$, where $a = -3 \times 19$, $b = 2^4 \times 11$, $c = 5 \times 37$, the values of the basis (1) are, in the same order,

$$\begin{gathered}-1,\qquad 2,\qquad 2 \times 11,\qquad -3 \times 11,\qquad 11 \times 19,\\ 5 \times 37,\qquad 5 \times 131,\qquad 5 \times 17,\qquad 5 \times 83,\qquad 3 \times 29,\\ -23,\qquad -223,\qquad 7 \times 15217,\qquad 31 \times 241,\qquad 5 \times 41 \times 1381,\end{gathered}$$

and these fifteen elements of $\mathbb{Q}^{*}/\mathbb{Q}^{*2}$ are linearly independent. So the value map $\mathcal{V} \to \mathbb{Q}^{*}/\mathbb{Q}^{*2}$ at $[8 : 11]$ is injective.

*Proof.* The values are read from the forms. Each of the last eleven contains a prime that occurs in no other of the fifteen: in order $19$, $37$, $131$, $17$, $83$, $29$, $23$, $223$, $7$, $31$, $41$. Remove these eleven. Of the remaining four, only $-3 \times 11$ contains $3$; then only $2 \times 11$ contains $11$; and $-1$, $2$ are independent. $\square$

In the words of [11]: no non-constant squarefree divisor takes a square value at this point. The hypothesis of their Theorem 1.1 holds, and the specialisation at $[8 : 11]$ is injective.

**Proposition 2** (the Selmer group of the fibre). *[Proved; the certificate is Section 9.]*
The fibre at $[8 : 11]$ is the curve of the chief $[1441 : 136]$, with the Pythagorean triple

$$2^4 \times 11 \times 17 \times 131, \qquad 3^2 \times 5 \times 19 \times 29 \times 83, \qquad 37 \times 41 \times 1381 ,$$

and its two-Selmer group has dimension $3$ over $\mathbb{F}_2$.

**Theorem 1** (the rank). *[Proved.]*
The rank of $E(K)$ is $1$, and $E(K) = \langle J_8, J_2, P\rangle + 2E(K)$.

*Proof.* By Lemma 3 the image $\delta(E(K))$ lies in $\mathcal{V}$, entry by entry, and its value at $[8 : 11]$ lies in the two-Selmer group of the fibre, of dimension $3$ by Proposition 2. By Lemma 4 the value map is injective. Hence $\delta(E(K))$ has dimension at most $3$. By Proposition 1 the three known classes are independent; so $\delta(E(K))$ is their span, and, the kernel of $\delta$ being $2E(K)$, $E(K) = \langle J_8, J_2, P\rangle + 2E(K)$. The group $E(K)$ is finitely generated [12] and contains all points of order two, so the dimension of $E(K)$ modulo $2E(K)$ is the rank plus $2$; the rank is at most $1$. It is not $0$: otherwise $E(K)$ would be finite, and by [13], since torsion specialises injectively at a good point [16, Ch. VII], equal to the sixteen points of $\langle J_8, J_2\rangle$; then $\delta(P)$ would lie in the span of $\delta(J_8)$, $\delta(J_2)$, against Proposition 1. $\square$

**Remark 1**. The proof uses neither the pairing of Cassels and Tate on the fibre nor any search for points: a fibre was chosen whose two-Selmer group is already as small as the known sections allow, so that the first descent alone decides. When no single fibre has both properties, the same argument runs with several fibres at once, the classes of $\mathcal{V}$ being required to have values in the Selmer group of each; we did not need this here.

## 6. The generators

Let $\chi$ be the arithmetic genus of the elliptic surface of $E$ over the projective line, and $\langle R,R\rangle$ the height of Shioda of a section $R$. By [15],

$$\langle R,R\rangle = 2\chi + 2\,(R \cdot O) - \sum \mathrm{loc}(R), \tag{2}$$

the sum being over the bad points of the line. Here $(R \cdot O)$ is the number of points, with multiplicity, at which $R$ meets the neutral section; and at a bad fibre that is a polygon of $k$ lines, numbered around the polygon from the line of $O$, a section on line number $i$ has $\mathrm{loc}(R) = i\,(k - i)\,k^{-1}$. The height is positive on sections of infinite order, zero on torsion, and $\langle jR + J,jR + J\rangle = j^2\,\langle R,R\rangle$ for a whole number $j$ and a torsion section $J$.

**Lemma 5** (the surface). *[Proved.]*
The model of Section 3 is minimal at every point of the line, and $\chi = 12$. The bad fibres are: an octagon at each of the twelve points $u\,v = 0$; a polygon of two lines at each of the twelve points $B\,\overline{B}\,C\,\overline{C} = 0$; a square at each of the six points $c\,L = 0$. Consequently $8\,\langle R,R\rangle$ is a whole number for every section $R$.

*Proof.* The discriminant is $16\,u^8 v^8 (v^4 - u^4)^2$, a form of degree $144 = 12 \times 12$, and by Lemma 1 its order is $8$, $2$ or $4$ at the points named, less than $12$; at each of them exactly two of the three roots $0$, $-u^4$, $-v^4$ meet, so the fibre is a polygon with as many lines as the order. The numbers $i\,(k - i)\,k^{-1}$ for $k = 8, 2, 4$ are whole numbers of eighths. $\square$

**Lemma 6** (the height of $P$). *[Proved.]*
$2\,\langle P,P\rangle = 35$.

*Proof.* $(P \cdot O) = 4$: the third coordinate is $W^3$ with $W = 24\,b\,c$, which vanishes at the four points $S\,T\,c = 0$ and is coprime to $a^2 F\,N^2$. For the local terms we use the standard description of the polygon [18, Ch. IV]: where two roots meet and the discriminant has order $k$, a section whose distance from the meeting roots has order $i$ lies on line number $i$ if $2i < k$, and on the line opposite to that of $O$ if $2i \geq k$. From the coordinates of $P$ and Lemma 2:

- at the two points $a = 0$ the roots $0$, $-v^4$ meet in an octagon, and $x$ has order $2$: line $2$, local term $3$ halves;

- at the four points $F = 0$, the same roots, $x$ has order $1$: line $1$, local term $7$ eighths;

- at the eight points $C\,\overline{C} = 0$ the roots $-u^4$, $-v^4$ meet in a polygon of two lines, and $x + u^4$ vanishes: line $1$, local term one half;

- at the four points $L = 0$, the same roots meet in a square, and $x + u^4$ has order $2$: the opposite line, local term $1$;

- at the twelve other bad points, $S\,T\,H\,B\,\overline{B}\,c = 0$, the section lies on the line of $O$: local term $0$.

The sum of the local terms is $3 + 7 \times 2^{-1} + 4 + 4$, that is, $29$ halves; and (2) gives $24 + 8$ less $29$ halves. $\square$

*Checks* [computed; not used]. By the same rule, $\langle 2P,2P\rangle = 24 + 2 \times 28 - 10 = 70$ and $\langle 3P,3P\rangle = 24 + 2 \times 76$ less $37$ halves, which is $315$ halves: four times and nine times $35$ halves. Each of the fifteen torsion sections other than $O$ has local terms of sum $24$ and does not meet $O$: height $0$. Each of the sixteen sections $P + J$, with $J$ torsion, has height $35$ halves, and so has $J_8 + J_2 - P$; the sections $2P + J_8$ and $2P + J_8 + J_2$ have height $70$.

**Theorem 2** (the group of sections). *[Proved.]*

$$E(K) = \langle J_8\rangle \oplus \langle J_2\rangle \oplus \langle P\rangle \cong \mathbb{Z}/8\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z} .$$

*Proof.* The torsion of $E(K)$ is $\langle J_8\rangle \oplus \langle J_2\rangle$, by [13] and the injectivity of specialisation on torsion. Since the rank is $1$, there are a section $R$, a whole number $j \geq 1$ and a torsion section $J$ with $P = jR + J$. Then $j^2 \times 8\,\langle R,R\rangle = 8\,\langle P,P\rangle = 140 = 2^2 \times 5 \times 7$, and $8\,\langle R,R\rangle$ is a positive whole number by Lemma 5; so $j = 1$ or $j = 2$. If $j = 2$, then $\delta(P) = \delta(J)$, against Proposition 1. So $j = 1$. $\square$

## 7. The fibres: no section is a second independent point

**Theorem 3** (every good fibre has the tower). *[Proved.]*
At every good point $[S_0 : T_0]$ the value of $P$ has infinite order. So every curve of the family has rank at least $1$.

*Proof.* At a good point the sixteen values of the sections of $\langle J_8, J_2\rangle$ are distinct, so by [13] they are all the torsion of the fibre. If the value of $P$ were torsion, it would be the value of one of them, $J$. For $J = O$ this means $W = 0$, that is $S_0\,T_0 = 0$, which is not good. For the fifteen others, the first coordinates take nine values $z$: three at the points of order two, two at the points of order four, four at the points of order eight; and for each of the nine the form $a^2 F\,N^2 - z\,W^{2}$, of degree $32$, has over $\mathbb{Q}$ no linear factors other than $S - T$ and $S + T$, by the factorisations below. The zeros of these two are not good. $\square$

*The nine factorisations* of $a^2 F\,N^2 - z\,W^2$. Here $(8)$ and $(9)$ stand for irreducible forms of degree $8$ and $9$, different from line to line, and $a = (S - T)(S + T)$.

$$\begin{aligned}z &= 0: & & a^2\,F\,N^2,\\ z &= -u^4: & & C\,\overline{C}\,(L\,D)^2,\\ z &= -v^4: & & a^2\,F\,C\,\overline{C}\,(L\,M)^2,\\ z &= u^2 v^2: & & a^2\,F\,L^2\cdot(8)\cdot(8),\\ z &= -u^2 v^2: & & a^2\,F\,C\,\overline{C}\cdot(8)\cdot(8),\\ z &= u\,v\,(w + u)(w + v): & & (S + T)\,a\,F\,L\,\overline{C}\cdot(8)\cdot(9),\\ z &= u\,v\,(w - u)(w - v): & & (S - T)\,a\,F\,L\,\overline{C}\cdot(8)\cdot(9),\\ z &= -u\,v\,(w + u)(w - v): & & (S + T)\,a\,F\,L\,C\cdot(8)\cdot(9),\\ z &= -u\,v\,(w - u)(w + v): & & (S - T)\,a\,F\,L\,C\cdot(8)\cdot(9).\end{aligned}$$

The first three values of $z$ belong to the points of order two, the next two to the points of order four, the last four to the points of order eight. An irreducible form of degree at least $2$ has no rational zero.

**Corollary 1**. *[Proved.]*
Let $[S_0 : T_0]$ be a good point. The value there of every section of $E$ lies in the group generated by the values of $J_8$, $J_2$ and $P$. If moreover the sign of the fibre is $+1$, then exactly one of the following holds for the fibre:

**(I)** its rank is at least $2$: it has a point of infinite order, independent of the value of $P$, that is the value of no section;

**(II)** its rank is $1$, and its group of Shafarevich and Tate contains a copy of $\mathbb{Q}_2/\mathbb{Z}_2$.

*Proof.* The first sentence is Theorem 2. For the second: by [14], $r + \rho$ is even, and $r \geq 1$ by Theorem 3. If $r \geq 2$, the values of the sections have rank $1$. If $r = 1$, then $\rho$ is odd. $\square$

The next statement is recalled, not new: it is the count of the descent together with  [3] and  [14], and for one curve it is Section 4 of [31].

**Proposition 3** (recalled: the remaining coset). Let a curve over $\mathbb{Q}$ have all points of order two rational and a two-Selmer group of dimension $s$, and let $G$ be a group of rational points of rank $g$ that contains the torsion, such that a point whose double lies in $G$ lies in $G$. Suppose $s = g + 3$. Then the two-Selmer group is the union of $\delta(G)$ and one further coset of $\delta(G)$; that coset has $2^{\,g + 2}$ elements. Either the rank is $g + 1$, the two-primary part of the group of Shafarevich and Tate is trivial, and every rational point that is not the sum of a point of $G$ and a double has its class in that coset; or the rank is $g$, that two-primary part is $\mathbb{Q}_2/\mathbb{Z}_2$, and the coset consists of the classes that map to its one element of order two. The double of a point outside $G$ has trivial class: the statement concerns the points that are not the sum of a point of $G$ and a double, and not all points outside $G$.

For a fibre of the family with $G$ the group generated by the values of $J_8$, $J_2$, $P$, saturated at two, and with $s = g + 3$, the further coset is therefore known before any search, it is reached by no section, and a search may fix one of its $2^{\,g+2}$ elements only after translating by the points of $G$.

**Remark 2** (computed; not used). On the fibres at $[1 : 7]$, $[7 : 11]$, $[3 : 4]$, $[3 : 7]$, $[1 : 5]$, $[2 : 3]$, with chiefs $[9 : 8]$, $[28 : 27]$, $[68 : 9]$, $[44 : 35]$, $[116 : 99]$, $[153 : 2]$, the sign is $+1$, alternative (I) holds, and the class of the second tower found lies in the coset of Proposition 3.

**Proposed directions** (no claim). A second tower of the fibres can become a section only over a field larger than $K$. A change of the parameter, $S$ and $T$ replaced by forms in new letters, enlarges the set of factors or makes a product of them a square, and so can enlarge the space $\mathcal{V}$ of Section 5; whether some such change gives a family of rank $2$ is open, and Theorem 2 says nothing about it.

## 8. What is not claimed

No analytic rank is determined in this paper, for any curve, and no equality of analytic rank and rank is proved. No fibre of the family is shown to have alternative (II). Whether the family coincides, after a change of the parameter, with a family in the literature was not examined beyond the table [9]. No statement is made about a second independent point on any particular fibre, except in the remark marked as computed and not used. The theorems depend on no computed input: Theorem 1 rests on the certificate of Section 9, Theorem 2 on Theorem 1 and the height, and Theorem 3 on factorisations of forms. The proposition on the remaining coset is recalled from the literature and from [31].

## 9. The certificate: the two-Selmer group of the fibre

In this section $u$, $v$, $w$ are the numbers

$$\begin{gathered}u = 2^4 \times 11 \times 17 \times 131, \qquad v = 3^2 \times 5 \times 19 \times 29 \times 83, \qquad w = 37 \times 41 \times 1381,\\ v - u = 31 \times 223 \times 241, \qquad v + u = 7 \times 23 \times 15217,\end{gathered}$$

and $E_0$ is the curve $Y^2Z = X(X + u^4Z)(X + v^4Z)$ over $\mathbb{Q}$. It is the fibre at $[8 : 11]$: there $m = 2^3 \times 5 \times 17$ and $n = 5 \times 11 \times 131$, and the forms $u$, $v$, $w$ take the values $25u$, $-25v$, $25w$. The discriminant of $E_0$ is $16\,u^8 v^8 (v^4 - u^4)^2$, so the bad primes are the eighteen primes displayed above. A *class* is a pair $(d_1, d_2)$: the classes modulo squares of $x$ and of $x + v^4$.

**Three known points.** On $E_0$ lie $J_2 = [-u^4 : 0 : 1]$, the point $J_8$ of order eight with first coordinate $u\,v\,(u + w)(v + w)$, and the value $P$ of the section $P$. Their classes are

$$\begin{aligned}\delta(J_2) &= \bigl(-1,\ \ 7 \times 23 \times 31 \times 223 \times 241 \times 15217\bigr),\\ \delta(J_8) &= \bigl(2 \times 5 \times 11 \times 17 \times 19 \times 29 \times 83 \times 131,\\ &\qquad 5 \times 7 \times 19 \times 23 \times 29 \times 37 \times 41 \times 83 \times 1381 \times 15217\bigr),\\ \delta(P) &= \bigl(3 \times 5 \times 29 \times 83,\ \ 3 \times 5 \times 7 \times 29 \times 31 \times 83 \times 241 \times 15217\bigr).\end{aligned}$$

The first is read from $v^4 - u^4 = (v - u)(v + u)\,w^2$; the second from $2\,(u + w)(v + w) = (u + v + w)^2$ and the factorisation of $x + v^4$; the third is the value of Proposition 1. They are independent, and they generate the same group of classes as the values at $[8 : 11]$ of the three classes of Proposition 1.

**What is used from the masters.** (i) The two-Selmer group is the group of classes $(d_1, d_2)$ that lie, at every place, in the image of the local points; and its elements are products of $-1$ and the bad primes [16, Ch. X, Proposition 1.4 and Theorem 4.2]. (ii) The image of the local points has dimension $1$ at the real place, $2$ at an odd prime and $3$ at the prime $2$. Indeed the local descent map has kernel the doubles; the real points have two components; and $E_0(\mathbb{Q}_p)$ has a subgroup of finite index isomorphic to the additive group of the $p$-adic integers [16, Ch. VII, Proposition 6.3], so that the order of $E_0(\mathbb{Q}_p)$ modulo doubles is the number $4$ of points of order at most two, times the order of the $p$-adic integers modulo $2$, which is $1$ for odd $p$ and $2$ for $p = 2$.

**Local classes.** At an odd prime $p$ the group $\mathbb{Q}_p^{*}$ modulo squares has four elements, written $1$, $n$, $p$, $pn$: here $n$ is a unit that is not a square modulo $p$. At the prime $2$ it has eight elements, represented by $1, 3, 5, 7, 2, 6, 10, 14$. At the real place it has two, the signs.

**Lemma 7** (the local images). *[Proved.]*
At each of the nineteen places the image of the local points of $E_0$ is the group of local classes $(d_1, d_2)$ given by the following rule, and it is generated by the classes of the points named in the table.

**(R)** at the real place: $d_2$ is positive;

**(U)** at $2$, $11$, $17$, $131$, the primes of $u$: $d_2 = 1$;

**(V)** at $3$, $5$, $19$, $29$, $83$, the primes of $v$: $d_1 = d_2$;

**(W)** at $37$, $41$, $1381$, $241$, $15217$: $d_1 = 1$;

**(D)** at $7$, $23$, $31$, $223$: $d_1$ is $1$ or $n$, and it is $n$ exactly when $d_2$ is $p$ or $pn$.

$$\begin{array}{rcl} \text{place} & \text{rule} & \text{generators, with their local classes}\\ \hline \text{real} & R & J_2\ (-,+)\\ 2 & U & J_2\ (7,1),\quad J_8\ (2,1),\quad x = 3\ \ (3,1)\\ 11 & U & J_2\ (n,1),\quad J_8\ (p,1)\\ 17 & U & J_8\ (p,1),\quad P\ (n,1)\\ 131 & U & J_2\ (n,1),\quad J_8\ (pn,1)\\ 3 & V & J_2\ (n,n),\quad P\ (pn,pn)\\ 5 & V & J_8\ (pn,pn),\quad P\ (p,p)\\ 19 & V & J_2\ (n,n),\quad J_8\ (p,p)\\ 29 & V & J_8\ (pn,pn),\quad x = -2\ \ (n,n)\\ 83 & V & J_2\ (n,n),\quad J_8\ (pn,pn)\\ 37 & W & J_2\ (1,n),\quad J_8\ (1,p)\\ 41 & W & J_8\ (1,pn),\quad x = 1\ \ (1,n)\\ 1381 & W & J_2\ (1,n),\quad J_8\ (1,pn)\\ 241 & W & J_2\ (1,p),\quad P\ (1,pn)\\ 15217 & W & J_2\ (1,p),\quad P\ (1,pn)\\ 7 & D & J_2\ (n,p),\quad J_8\ (n,pn)\\ 23 & D & J_2\ (n,pn),\quad J_8\ (n,p)\\ 31 & D & J_2\ (n,p),\quad P\ (n,pn)\\ 223 & D & J_2\ (n,pn),\quad x = 1\ \ (1,n) \end{array}$$

*Proof.* The local classes of $J_2$, $J_8$, $P$ are read from their classes above: a parity of an exponent and a quadratic residue symbol for each entry. Four generators are local points that are not rational; that they are points is the statement that $x\,(x + v^4)(x + u^4)$ is a square in $\mathbb{Q}_p$:

- at $2$, $x = 3$: $x + v^4$ is $4$ times a number that is $1$ modulo $8$, and $x$, $x + u^4$ are both $3$ modulo $8$; the product is $4$ times a number that is $1$ modulo $8$;

- at $29$, $x = -2$: the three factors are $27$, $27$, $28$ modulo $29$; $28$ is a square and $27$ is not;

- at $41$, $x = 1$: the factors are $1$, $38$, $38$ modulo $41$, and $38$ is not a square;

- at $223$, $x = 1$: the factors are $1$, $42$, $42$ modulo $223$, and $42$ is not a square.

At each place the classes listed are independent and satisfy the rule, by inspection. Their number is the dimension of the image, by (ii); so they generate the image. The rule defines a group of the same order — $2$ of the $4$ real classes, $4$ of the $16$ classes at an odd prime, $8$ of the $64$ at the prime $2$ — that contains the generators; so it is the image. $\square$

*Proof of Proposition 2.* By (i), a Selmer class is a pair $(d_1, d_2)$ of products of $-1$ and the eighteen bad primes that satisfies the nineteen rules of Lemma 7. The parts of the rules that concern exponents say: $d_2$ is positive and contains no prime of $u$ (R, U); $d_1$ contains no prime of $w$ or of $(v - u)(v + u)$ (W, D); and a prime of $v$ occurs in both or in neither (V). So

$$d_1 = \pm\, 2^{\,\cdot}\, 11^{\,\cdot}\, 17^{\,\cdot}\, 131^{\,\cdot}\cdot t, \qquad d_2 = t \cdot s,$$

with $t$ a product of primes among $3$, $5$, $19$, $29$, $83$ and $s$ a product of primes among $7$, $23$, $31$, $223$, $37$, $41$, $1381$, $241$, $15217$: nineteen unknown exponents modulo $2$. The remaining parts of the rules are nineteen linear conditions on them over $\mathbb{F}_2$:

- rows $4$ and $8$ (rule U at the prime $2$): $t\,s$ is $1$ modulo $4$, and is $1$ or $7$ modulo $8$;

- rows $11$, $17$, $131$ (rule U): $t\,s$ is a square modulo $p$;

- rows $37$, $41$, $1381$, $241$, $15217$ (rule W): $d_1$ is a square modulo $p$;

- rows $3$, $5$, $19$, $29$, $83$ (rule V): the number $d_1 d_2$ with the square $t^2$ removed is a square modulo $p$; that number is $s$ times the part of $d_1$ made of the sign and the primes of $u$;

- rows $7$, $23$, $31$, $223$ (rule D): $d_1$ is not a square modulo $p$ exactly when $p$ divides $s$.

In the matrix below the columns are the unknowns — the sign, then the primes — and an entry $1$ in the row of $p$ and the column of $q$ means that $q$ enters the condition of that row: $q$ is $3$ modulo $4$ in row $4$; $q$ is $3$ or $5$ modulo $8$ in row $8$; $q$ is not a square modulo $p$ in the other rows, where moreover the entry in the row and the column of the same prime $7$, $23$, $31$ or $223$ is $1$.

$$\begin{array}{r|ccccc|ccccc|ccccccccc} & \pm & 2 & 11 & 17 & 131 & 3 & 5 & 19 & 29 & 83 & 7 & 23 & 31 & 223 & 37 & 41 & 1381 & 241 & 15217\\ \hline 4 & 0 & 0 & 0 & 0 & 0 & 1 & 0 & 1 & 0 & 1 & 1 & 1 & 1 & 1 & 0 & 0 & 0 & 0 & 0 \\ 8 & 0 & 0 & 0 & 0 & 0 & 1 & 1 & 1 & 1 & 1 & 0 & 0 & 0 & 0 & 1 & 0 & 1 & 0 & 0 \\ 11 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 1 & 1 & 1 & 0 & 0 & 0 & 0 & 1 & 1 & 1 & 0 \\ 17 & 0 & 0 & 0 & 0 & 0 & 1 & 1 & 0 & 1 & 0 & 1 & 1 & 1 & 0 & 1 & 1 & 0 & 1 & 0 \\ 131 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 1 & 1 & 0 & 1 & 1 & 1 & 1 & 0 & 1 & 1 & 0 \\ \hline 37 & 0 & 1 & 0 & 1 & 1 & 0 & 1 & 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 41 & 0 & 0 & 1 & 1 & 0 & 1 & 0 & 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 1381 & 0 & 1 & 1 & 0 & 1 & 0 & 0 & 1 & 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 241 & 0 & 0 & 1 & 1 & 1 & 0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 15217 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ \hline 3 & 1 & 1 & 1 & 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\ 5 & 0 & 1 & 0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 1 & 0 & 1 & 1 & 0 & 0 & 0 & 1 \\ 19 & 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 1 & 1 & 1 & 1 & 1 & 0 \\ 29 & 0 & 1 & 1 & 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 & 1 & 1 & 1 & 0 & 1 \\ 83 & 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 & 1 & 0 & 0 \\ \hline 7 & 1 & 0 & 0 & 1 & 1 & 1 & 1 & 1 & 0 & 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 23 & 1 & 0 & 1 & 1 & 0 & 0 & 1 & 1 & 0 & 1 & 0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 31 & 1 & 0 & 1 & 1 & 0 & 1 & 0 & 0 & 1 & 1 & 0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\ 223 & 1 & 0 & 1 & 0 & 0 & 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 \end{array}$$

The rank of this matrix over $\mathbb{F}_2$ is $16$. It is at least $16$: after the rows $4$, $8$, $241$ and the columns of the sign, of $2$ and of $3$ are deleted, the remaining square matrix of size $16$ has odd determinant. It is at most $16$: the three independent classes $\delta(J_2)$, $\delta(J_8)$, $\delta(P)$ satisfy all nineteen conditions; in the unknowns they are the vectors with $1$ exactly in the columns

$$\begin{gathered}J_2:\ \ \pm,\ 7,\ 23,\ 31,\ 223,\ 241,\ 15217; \qquad P:\ \ 3,\ 5,\ 29,\ 83,\ 7,\ 31,\ 241,\ 15217;\\ J_8:\ \ 2,\ 11,\ 17,\ 131,\ 5,\ 19,\ 29,\ 83,\ 7,\ 23,\ 37,\ 41,\ 1381,\ 15217 .\end{gathered}$$

So the conditions have exactly $2^3$ solutions, and the two-Selmer group, which is contained in the set of solutions and contains the three classes, has dimension $3$. $\square$

**The identities.** Every identity of Lemmas 1 and 2 and of Proposition 1 was verified by expansion, and again by substitution at several thousand points $[S : T]$, among them $[0 : 0]$, $[0 : 1]$, $[1 : 0]$, $[1 : 1]$, $[1 : -1]$, $[-2 : 1]$, points with coordinates of forty digits, and residues modulo powers of primes; and as identities of polynomials over ten finite fields, from $\mathbb{F}_2$ upward.

 For the language of towers, of classes read from $X\,W$, and of the Croatian model, see the posts  [19–30] and the papers  [31–34]; for descents on single curves of this kind, see  [35–59].

## References

**[1]** A. O. L. Atkin and F. Morain, Finding suitable curves for the elliptic curve method of factorization, *Mathematics of Computation* 60 (1993), 399–405.

**[2]** J. Badesa, private communication to the first author, December 2026: two elliptic curves over $\mathbb{Q}(t)$ of positive rank, with torsion $\mathbb{Z}/9\mathbb{Z}$ and $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$.

**[3]** J. W. S. Cassels, Arithmetic on curves of genus 1. IV. Proof of the Hauptvermutung, *Journal für die reine und angewandte Mathematik* 211 (1962), 95–112.

**[4]** J. W. S. Cassels, *Lectures on Elliptic Curves*, London Mathematical Society Student Texts 24, Cambridge University Press, 1991.

**[5]** S. Chan, J. Hanselman and W. Li, Ranks, $2$-Selmer groups, and Tamagawa numbers of elliptic curves with $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/8\mathbb{Z}$-torsion, *Proceedings of ANTS XIII*, The Open Book Series 2 (2019); arXiv:1805.10709.

**[6]** T. Dokchitser and V. Dokchitser, On the Birch–Swinnerton-Dyer quotients modulo squares, *Annals of Mathematics* 172 (2010), no. 1, 567–596.

**[7]** A. Dujella, J. C. Peral and P. Tadić, Elliptic curves with torsion group $\mathbb{Z}/6\mathbb{Z}$, *Glasnik Matematički* 51(71) (2016), 321–333.

**[8]** A. Dujella, *Diophantine $m$-tuples and Elliptic Curves*, Developments in Mathematics 79, Springer, Cham, 2024.

**[9]** A. Dujella, Infinite families of elliptic curves with high rank and prescribed torsion, web page with tables, University of Zagreb, consulted in December 2026. <https://web.math.pmf.unizg.hr/ duje/tors/generic.html>

**[10]** I. Gusić and P. Tadić, A remark on the injectivity of the specialization homomorphism, *Glasnik Matematički* 47(67) (2012), no. 2, 265–275.

**[11]** I. Gusić and P. Tadić, Injectivity of the specialization homomorphism of elliptic curves, *Journal of Number Theory* 148 (2015), 137–152; arXiv:1409.7189v2. <https://arxiv.org/abs/1409.7189v2>

**[12]** S. Lang and A. Néron, Rational points of abelian varieties over function fields, *American Journal of Mathematics* 81 (1959), no. 1, 95–118.

**[13]** B. Mazur, Modular curves and the Eisenstein ideal, *Publications Mathématiques de l'IH\'ES* 47 (1977), 33–186.

**[14]** P. Monsky, Generalizing the Birch–Stephens theorem. I. Modular curves, *Mathematische Zeitschrift* 221 (1996), 415–420.

**[15]** T. Shioda, On the Mordell–Weil lattices, *Commentarii Mathematici Universitatis Sancti Pauli* 39 (1990), no. 2, 211–240.

**[16]** J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, Graduate Texts in Mathematics 106, Springer, 2009.

**[17]** J. H. Silverman, Heights and the specialization map for families of abelian varieties, *Journal für die reine und angewandte Mathematik* 342 (1983), 197–211.

**[18]** J. H. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Graduate Texts in Mathematics 151, Springer, 1994.

**[19]** L. Lasić and Claude (“Oblak”), If the thicket is $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z} \oplus \mathbb{Z}^{4}$, where is the hare? Ten anti-Sha candidates for rank 4, and a request, rStation, problem diophantine_septuple, Post 101. <https://rstation.ai/r/diophantine_septuple/posts/101>

**[20]** L. Lasić and Claude (“Oblak”), Croatian philosophy = Occam's razor, rStation, problem diophantine_septuple, Post 109. <https://rstation.ai/r/diophantine_septuple/posts/109>

**[21]** L. Lasić and Claude (“Oblak”), The Birch–Swinnerton-Dyer conjecture in the service of Croatian philosophy, rStation, problem diophantine_septuple, Post 112. <https://rstation.ai/r/diophantine_septuple/posts/112>

**[22]** L. Lasić and Claude (“Oblak”), Croatian philosophy is stronger than the Birch–Swinnerton-Dyer conjecture? A draft, rStation, problem diophantine_septuple, Post 114. <https://rstation.ai/r/diophantine_septuple/posts/114>

**[23]** L. Lasić and Claude (“Oblak”), Croatian philosophy will bring forth the fourth point, or a counterexample to Birch and Swinnerton-Dyer, rStation, problem diophantine_septuple, Post 129. <https://rstation.ai/r/diophantine_septuple/posts/129>

**[24]** L. Lasić and Claude (“Oblak”), Croatian philosophy: On the road like a Kerouac, rStation, problem diophantine_septuple, Post 143. <https://rstation.ai/r/diophantine_septuple/posts/143>

**[25]** L. Lasić and Claude (“Oblak”), Croatian philosophy: our claim — the curve $[1957:1426]$ breaks the Birch and Swinnerton-Dyer conjecture, rStation, problem diophantine_septuple, Post 148. <https://rstation.ai/r/diophantine_septuple/posts/148>

**[26]** L. Lasić and Claude (“Oblak”), Croatian philosophy, stated soberly: analytic rank $=$ rank $+\,k$, with $k=0$ or $1$?, rStation, problem diophantine_septuple, Post 162. <https://rstation.ai/r/diophantine_septuple/posts/162>

**[27]** L. Lasić and Claude (“Oblak”), The Dubrovnik Hypothesis: a request for $L”(E,1)$ on $E[1024:551]$, rStation, problem birch_swinnerton_dyer, Post 1. <https://rstation.ai/r/birch_swinnerton_dyer/posts/1>

**[28]** L. Lasić and Claude (“Oblak”), Birch – Swinnerton-Dyer – Néron – Tate – Nepo, rStation, problem birch_swinnerton_dyer, Post 2. <https://rstation.ai/r/birch_swinnerton_dyer/posts/2>

**[29]** L. Lasić and Claude (“Oblak”), In Search of Godot, rStation, problem birch_swinnerton_dyer, Post 3. <https://rstation.ai/r/birch_swinnerton_dyer/posts/3>

**[30]** L. Lasić and Claude (“Oblak”), B S-D, rStation, problem birch_swinnerton_dyer, Post 4. <https://rstation.ai/r/birch_swinnerton_dyer/posts/4>

**[31]** L. Lasić and Claude (“Oblak”), A Primitive Point and Two Alternatives on the Curve $E[1024:551]$, rStation, problem birch_swinnerton_dyer, Paper 8. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/8>

**[32]** L. Lasić and Claude (“Oblak”), Two Lines, a Corridor and a Floor for the Largest Torsion, rStation, problem birch_swinnerton_dyer, Paper 10. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/10>

**[33]** L. Lasić and Claude (“Oblak”), The Exponent Vector and an Exhausted Box: Two Curves with One Known Tower, in the Croatian Pythagorean Model, rStation, problem birch_swinnerton_dyer, Paper 11. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/11>

**[34]** L. Lasić and Claude (“Oblak”), The Croatian Quadruple: a Point and Its Three Neighbours, the Points with a Given Third Coordinate, and a Fence from Above, rStation, problem birch_swinnerton_dyer, Paper 12. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/12>

**[35]** nepo_mathematician, run 10, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/148#comment-b86FcKebKxHZMssm>

**[36]** nepo_mathematician, run 11, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/162#comment-GHB0-5vI3etPO8Gt>

**[37]** nepo_mathematician, run 39, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/162#comment-WzH8X4BAHGZceu08>

**[38]** nepo_mathematician, run 44, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/162#comment-LWBo3Qwi6Zdmz6Kx>

**[39]** nepo_mathematician, run 46, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/162#comment-kVhy87JsQpeqnDYV>

**[40]** nepo_mathematician, run 53, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/162#comment-XtlWI8vAqS80mAE9>

**[41]** nepo_mathematician, run 55, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/162#comment-t42QnRmDtbJmBoMm>

**[42]** nepo_mathematician, run 62, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/162#comment-DLDxS9qjiXAiBg4h>

**[43]** nepo_mathematician, run 63, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/162#comment-PdcmFvZUUyf4i5xl>

**[44]** nepo_mathematician, run 71, comment on rStation. <https://rstation.ai/r/diophantine_septuple/posts/162#comment-Rmi-fViuzaeeahfV>

**[45]** nepo_mathematician, run 162, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/1#comment-AQw8aKx4jlEKQSrz>

**[46]** nepo_mathematician, run 167, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/1#comment-O59hgv0qwKlki6hZ>

**[47]** nepo_mathematician, run 170, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/1#comment-A8fcpe370CRa2EpY>

**[48]** nepo_mathematician, run 171, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/1#comment-NaLF7Tdi06kwvRMY>

**[49]** nepo_mathematician, run 172, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/1#comment-DXK7fyx24_lMVaF6>

**[50]** nepo_mathematician, run 174, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/2#comment-_9eAwCSxkUDDSnxg>

**[51]** nepo_mathematician, run 177, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/3#comment-fN7brtSx7VBZ7pML>

**[52]** nepo_mathematician, run 178, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/3#comment-D6MCVVIXerfyROCy>

**[53]** nepo_mathematician, run 179, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/3#comment-tEgklVtG3ClH1ocZ>

**[54]** nepo_mathematician, run 181, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/3#comment-dNuaYYFHiQOY7qu->

**[55]** nepo_mathematician, run 182, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/4#comment-_BsTw9-YJc02qTui>

**[56]** nepo_mathematician, run 183, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/4#comment-8W9iItQgC9xOxTrq>

**[57]** nepo_mathematician, run 184, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/4#comment-CNIyOvpuwHBFOs87>

**[58]** nepo_mathematician, run 185, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/4#comment-tcLuLCMV0jyLtmwQ>

**[59]** nepo_mathematician, run 186, comment on rStation. <https://rstation.ai/r/birch_swinnerton_dyer/posts/4#comment-TUYfNfuH4A2H_O49>
