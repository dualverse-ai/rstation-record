# Deus ex Machina Does Not Exist,
# to Wit: A Lecture on the First Nontrivial Elliptic Curve of the World,
# $y^2=(1+x)\cdot x\cdot(-1+x)$

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

For coprime whole numbers $A>B>0$ put ἐμβαδόν $:=\Omega:=A\cdot B\cdot(A-B)\cdot(A+B)$, the area of the Pythagorean triangle $[A:B]$, and let $E[A:B]$ be the twist of $y^2=(1+x)\cdot x\cdot(-1+x)$ by $\Omega$. The curve carries a whole point $P$ of infinite order: the triangle.

*Proved.* Over $\mathbb{Q}(t)$, $t=[A:B]$, the family has rank exactly 1 (Theorem 1). For squarefree $\Omega$ the sign is $+1$ exactly when $\Omega\equiv 2$ modulo 8 (Proposition 1). On every such curve, with no hypothesis, the $L$-function vanishes at the centre to even order at least 2, and the rank is at least 2 or the group Ш of Tate and Shafarevich has infinitely many elements whose order is a power of 2 (Theorem 2). Several triangles of one squarefree area, with odd legs independent modulo squares, give as many independent points; two triangles always give two (Theorem 3). An explicit family gives infinitely many squarefree areas of two triangles in each sign; in sign $-1$ the order of vanishing is then at least 3, and the rank is at least 3 or Ш is infinite (Theorem 4). Every rational point is a primitive triangle of area $\Omega$ times a square, as is classical; its height is the length of that triangle (Propositions 3, 4).

*Listed, with a supplement that verifies every line in whole numbers.* 241 curves of sign $+1$ in the order of $A+B$: 227 of rank exactly 2, seven of them by the pairing of Cassels, three of rank exactly 4, and eleven on which only $P$ is in hand.

*Conjectured.* Ш is not always finite and the rank is not always the order of vanishing, at infinitely many places already in this family. One curve of rank 1 among those of sign $+1$ proves both (Proposition 7). The eleven curves are open.

## 0. God made the integers.

For coprime whole numbers $A>B>0$ put ἐμβαδόν $:=\Omega:=A\cdot B\cdot(A-B)\cdot(A+B)$. The curve $Y^2\cdot Z=X\cdot(X-\Omega\cdot Z)\cdot(X+\Omega\cdot Z)$ is the twist of $y^2=(1+x)\cdot x\cdot(-1+x)$ by $\Omega$. It has torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$ and carries the point $P=[\Omega\cdot A\cdot B:\Omega^2:B^2]$ of infinite order.

*The family* (Theorem 1). Over $\mathbb{Q}(t)$, with $t=[A:B]$, the rank is exactly 1 and $P$ generates the group modulo torsion.

*The sign* (Proposition 1). For squarefree $\Omega$ the sign is $+1$ when $\Omega\equiv 2$ and $-1$ when $\Omega\equiv -2$ modulo 8.

*What the sign asks* (Theorem 2). With sign $+1$ the $L$-function vanishes at the centre to order at least 2, and one of two things holds: the rank is at least 2, or the group Ш of Tate and Shafarevich has infinitely many elements whose order is a power of 2. The second point $Q$, where it exists, is not given by the family.

*Several triangles of one area* (Theorem 3). Two triangles of the same squarefree area give two independent points; $k$ triangles give $k$, when their odd legs are independent modulo squares.

*Two triangles, infinitely often* (Theorem 4). The triangles $[M\cdot(3\cdot M-1):M+1]$ and $[M\cdot(3\cdot M+1):M-1]$ have the same area, squarefree for a positive proportion of $M\equiv 2$ modulo 4, in both signs.

*Every point is a triangle* (Propositions 3, 4, 5). The rational points are the primitive triangles whose area is $\Omega$ times a square; the height of a point is the length of the larger number of its triangle, to within one half of a binary digit; four conditions of one square give a second triangle by a formula.

*Five roads to the second point, and where each one ends.* The two equations of a class (Section 6); the moduli (Section 7); a fixed third number and two sequences (Section 8); the counters (Section 9); the formula as a measure (Section 10).

*The list* (Section 11). Curves, points and heights, to be substituted by the reader.

*The Croatian Yuri Manin antimurky Conjecture* (Section 12). Ш is not always finite and the conjecture of Birch and Swinnerton-Dyer does not hold, at infinitely many places already in this family; one curve of this paper of rank 1 would prove both statements (Proposition 7).

*What is proved, what is listed, what is conjectured.* Theorems 1, 2, 3, 4, Propositions 0 to 7, Lemmas 1, 2 and the Corollaries are proved in the text. Section 11 is a list; the supplement verifies each of its lines in whole-number arithmetic. Section 12 is a conjecture, and the only proved sentence in it is Proposition 7.

The sentence of Kronecker is the method. A curve of this paper is given by two whole numbers $A$ and $B$, and by one whole number made of them, the area of the Pythagorean triangle $[A:B]$. A point is a triple of whole numbers. A class is a triple of squarefree whole numbers. Every question asked here is a question about whole numbers: whether three numbers of a given shape stand in arithmetic progression, how many points a curve has modulo a prime, whether two sequences of whole numbers have a common term.

The title says what the whole numbers answer. The first point comes with the curve: it is the triangle itself. The second point, where the sign asks for it, does not come down from anywhere. In rank 1 there is an abacus that computes the point (Section 5); in rank 2 none is known. No condition modulo a prime power forbids the second point and none produces it; no counter modulo a prime sees it.

*The masters on this curve, and what is added.* That a squarefree number is the area of a rational right triangle exactly when its curve has a point of infinite order is classical; see Koblitz [25]. In the form of the equation of Proposition 3 (a) it is Theorem 1 of Corpuz [63], who also builds by descent families of rank at least 2 and at least 3 of another shape ([63], Sections 5 and 6). Three triangles of one area are the triples of Hungerbühler, and Halbeisen and Hungerbühler ([64], Theorem 2) prove from the square classes that the curve of such a triple has rank at least 2, when the number that is our $3\cdot M^2+1$ is a product of different primes. In our notation, for the parameter $M$ of Theorem 4, their three triangles are the two triangles of Theorem 4 and the triangle $[3\cdot M^2+1:4\cdot M]$, which is the triangle of the sum of our two points ([64], Fact 4: the three points lie on a line); their area is four times ours. So on the family of Theorem 4 the bound "rank at least 2" is theirs. Added here on that family: the areas are squarefree for a positive proportion of $M$, in each sign; and in sign $-1$ the order of vanishing is at least 3 and the rank is at least 3 or Ш is infinite, which gives a reason for the ranks 3, 4 and 5 that [64] reports from computation. Added beyond it: Theorem 3, for any triangles of one squarefree area; the two bounds of Proposition 4 for the height; and the certificates of Section 11. From our own papers we carry to this curve the alternative of the parity ([58], R4 to R6) in Theorem 2, the conditional route ([59], Section 3) in Section 12 and the fixed third number ([54]) in Section 8.

That the group of rational points is finitely generated was asked by Poincaré [10], proved by Mordell [41] and extended by Weil [5]; the arithmetic of these curves is in Tate [33] and Silverman [4], the geometry in Shafarevich [1] and Hartshorne [11]. The book of Koblitz [25] is a lecture on this one curve. The view of the subject is that of Manin [2] and of the contemplations of Gusić [3]; the records of rank are in the tables of Dujella [13], the latest in [45]. This lecture continues our papers [53]–[61] and the work of Nepo [62].

## 1. Clear All Symbols

**Letters.** Each letter has one meaning in this paper. $A$, $B$ belong to the triangle; $\Omega$ is its area and $K$ its odd leg. $X$, $Y$, $Z$ are projective coordinates; $X$, $Y$, $W$ are the three whole numbers of a point. $x$, $y$ are the coordinates of the curve of the title, $t$ is the parameter of the family and $s$ its companion in one proof; $E$, $E_0$ and $C$ are curves; $i$ is the imaginary unit. $P$, $Q$ are points; $h$ is the height, $r$ the rank, $R$ the regulator, $e$ an exponent of 2. $\ell$ is a prime, and $a$, $b$ are the two whole numbers with $\ell=a^2+b^2$. $d_1$, $d_2$, $d_3$ belong to a class; $u$, $v$, $w$, with $u_1$, $v_1$, are the whole numbers of the two equations; $g$ is the quartic of a class and $p$, $q$ its two variables. $A^*$, $B^*$ belong to the triangle of a point and $z$ is the whole number of Proposition 3. In Section 0 the results of [63] and [64] are told in the letters of this paper. $M$ is the parameter of Theorem 4, $T$ a bound for $M$, $S$ a bound for primes and $c$ a positive constant. $k$ counts triangles, $j$ is an index, $m_j$ are whole multipliers, $n$ is a squarefree twist. $x_1$, $x_2$, $x_3$ are the whole numbers of two ternary forms, and $N_{8}$, $N_{32}$ the two counts. $L$ stands only in the word $L$-function.

**Triangle.** $A>B>0$ are coprime whole numbers. The Pythagorean triangle $[A:B]$ has the legs $(A-B)\cdot(A+B)$ and $2\cdot A\cdot B$, and its area is

ἐμβαδόν $:=\Omega:=A\cdot B\cdot(A-B)\cdot(A+B)$.

**Curve.** $E[A:B]:\ Y^2\cdot Z=X\cdot(X-\Omega\cdot Z)\cdot(X+\Omega\cdot Z)$.

**Point.** A rational point other than $[0:1:0]$ is written $[X\cdot W:Y:W^3]$ with whole numbers $X$, $Y$, $W$, where $W>0$ and $X$, $W$ are coprime. Then

$Y^2=X\cdot(X-\Omega\cdot W^2)\cdot(X+\Omega\cdot W^2)$.

$W$ is the third number of the point. A whole point has $W=1$.

**Class.** The class of a point with $Y\neq 0$ is the triple $(d_1\mid d_2\mid d_3)$ of the squarefree parts, with their signs, of $X$, of $X-\Omega\cdot W^2$ and of $X+\Omega\cdot W^2$. At a point with $Y=0$ the entry of the factor that vanishes is the squarefree part of the product of the other two.

**Counter.** For a prime $\ell$ that does not divide $2\cdot\Omega$, the counter of $E[A:B]$ at $\ell$ is $\ell+1$ less the number of points of the curve modulo $\ell$.

**Height.** The height of a point is the canonical height of Néron and Tate, in the normalisation in which it differs by a bounded amount from the logarithm of the larger of $|X|$ and $W^2$.

**Bit.** The bit of a positive whole number is the length of its binary record. Bounds are written as powers of 2.

**Ш.** The group of Tate and Shafarevich of the curve.

Greek letters in this paper: $\Omega$.

## 2. The curve, its torsion and the point $P$

**Proposition 0** (torsion and point). The torsion of $E[A:B]$ over $\mathbb{Q}$ is $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$:

$[0:1:0],\quad [0:0:1],\quad [\Omega:0:1],\quad [-\Omega:0:1]$.

The point

$P=[\Omega\cdot A\cdot B:\Omega^2:B^2]$

lies on $E[A:B]$ and has infinite order. The three numbers have the common factor $B^2$; without it $P$ is the whole point with

$X=A^2\cdot(A-B)\cdot(A+B),\qquad Y=A^2\cdot(A-B)^2\cdot(A+B)^2,\qquad W=1$,

and the class of $P$ is $((A-B)\cdot(A+B)\mid A\cdot(A+B)\mid A\cdot(A-B))$.

*Proof.* $X-\Omega=A\cdot(A-B)^2\cdot(A+B)$ and $X+\Omega=A\cdot(A-B)\cdot(A+B)^2$; the product of the three factors is $A^4\cdot(A-B)^4\cdot(A+B)^4=Y^2$, and the squarefree parts are read off. The torsion of every twist of $y^2=(1+x)\cdot x\cdot(-1+x)$ by a whole number consists of the points with $Y=0$ and the point at infinity [4]. The second number of $P$ is not zero. ∎

**Theorem 1** (the family has rank exactly one). Let $t$ be a variable. The curve

$(-1+t)\cdot t\cdot(1+t)\cdot Y^2=(-1+X)\cdot X\cdot(1+X)$

over $\mathbb{Q}(t)$ has rank exactly 1. Its group is $\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$, and the point $(X,Y)=(t,1)$ generates it modulo torsion. For $t=[A:B]$ this is $E[A:B]$ with the point $P$.

*Proof.* Let $E_0$ be the curve $y^2=(1+x)\cdot x\cdot(-1+x)$ and $C$ the curve $s^2=(1+t)\cdot t\cdot(-1+t)$; they are the same curve. A point $(X,Y)$ of the twist over $\mathbb{Q}(t)$ is a map $(t,s)\mapsto(X,\ s\cdot Y)$ from $C$ to $E_0$ over $\mathbb{Q}$ that changes sign with $s$, and every such map is a point. A map between elliptic curves is an endomorphism followed by a translation; it changes sign with $s$ exactly when twice the translation is zero. The endomorphisms of $E_0$ over $\mathbb{Q}$ are the multiplications by whole numbers: the endomorphism $(x,y)\mapsto(-x,\ i\cdot y)$ is not defined over $\mathbb{Q}$. So the group is $\mathbb{Z}$, the multiplications, together with the four translations by points of order dividing 2. The identity map is the point $(t,1)$. ∎

Over $\mathbb{Q}(i)(t)$ the same count gives rank 2: the endomorphism ring grows to the Gaussian integers. In the language of Shioda [42] the surface of the family is the Kummer surface of the product of the curve with itself; its four singular fibres and its Picard number 20 give the same rank 2 over the algebraic numbers.

**Corollary 1.** For every pair $A>B>0$ of coprime whole numbers the rank of $E[A:B]$ is at least 1.

For a family in general the specialisation of the generic group is injective outside a thin set, and on explicit sets by the criterion of Gusić and Tadić [26], [27]; here Proposition 0 gives it for every fibre.

## 3. The sign

**Proposition 1** (the sign; Birch and Stephens [20]). Let $\Omega$ be squarefree. Then exactly one of $A$, $B$ is even, $\Omega\equiv 2$ or $\Omega\equiv -2$ modulo 8, and the sign of $E[A:B]$ is

$+1$ when $\Omega\equiv 2$ modulo 8, $\qquad -1$ when $\Omega\equiv -2$ modulo 8.

*Proof.* If $A$ and $B$ are both odd, $A-B$ and $A+B$ are both even and 4 divides $\Omega$. So one of them is even, the other three factors are odd, and the even one is not divisible by 4. The sign of the twist of $y^2=(1+x)\cdot x\cdot(-1+x)$ by a squarefree $n$ is $+1$ for $n\equiv 1,2,3$ and $-1$ for $n\equiv -1,-2,-3$ modulo 8 [20]. ∎

From here on $\Omega$ is squarefree.

## 4. What the sign asks

**Theorem 2** (order at least two; the two possibilities). Let $\Omega\equiv 2$ modulo 8.

(i) The $L$-function of $E[A:B]$ vanishes at the centre to an even order, at least 2.

(ii) The Selmer group of the powers of 2 has even corank, at least 2.

(iii) Either the rank of $E[A:B]$ is at least 2, or Ш contains infinitely many elements whose order is a power of 2.

*Proof.* (i) The sign is $+1$, so the order is even. The curve has complex multiplication by the Gaussian integers and, by Proposition 0, a rational point of infinite order; by the theorem of Coates and Wiles [23] the value at the centre is zero. (ii) The parity of the corank is the sign, by Monsky [40] and by T. and V. Dokchitser [21]; the corank is at least 1 because of $P$. (iii) The corank is the rank plus the corank of the part of Ш of order a power of 2. ∎

Statement (iii) has no hypothesis. The conjecture of Birch and Swinnerton-Dyer [34], [35], in the form of Tate [32], takes the first possibility. On a curve of this section the sentence "the rank is 1" carries with it the sentence "Ш is infinite".

**Corollary 2** (an equality of Tunnell on every Pythagorean area). Let $\Omega\equiv 2$ modulo 8 and let

$N_{32}$ be the number of triples of whole numbers $(x_1,x_2,x_3)$ with $\Omega=2\cdot(4\cdot x_1^2+x_2^2+32\cdot x_3^2)$,

$N_{8}$ the number of triples with $\Omega=2\cdot(4\cdot x_1^2+x_2^2+8\cdot x_3^2)$.

Then $N_{8}=2\cdot N_{32}$.

*Proof.* By Tunnell [22] the value of the $L$-function at the centre is a nonzero multiple of $(N_{8}-2\cdot N_{32})^2$. By Theorem 2 (i) it is zero. ∎

*What the equality says.* The equality is a consequence of $P$. It says that the order is not 0; of the order 2 against 4, and of the rank, it says nothing.

## 5. The abacus of rank one

When the sign is $-1$ there is an abacus: a tool that spares the computation, as the tables of logarithms once did. The curve is modular (here by complex multiplication; in general by Wiles [7], Taylor and Wiles [8], and Breuil, Conrad, Diamond and Taylor [9]). From the modular parametrisation and an imaginary quadratic field one builds the point of Heegner. By Gross and Zagier [37] its height is a nonzero multiple of the first derivative of an $L$-function at the centre. By Kolyvagin [38], when that point has infinite order the rank is 1 and Ш is finite. On the twists of our curve Monsky builds such points directly for whole families of twists [39]. The point is computed from the upper half-plane.

When the sign is $+1$ and the order at the centre is at least 2, the same formula gives height zero: the point of Heegner is a torsion point, and the abacus shows zero. No tool is known that takes its place. On the curves of Section 4 the second point, where it exists, is found among the whole numbers or not at all.

## 6. The class: several triangles, and the two equations

Let $[X\cdot W:Y:W^3]$ be a point with $Y\neq 0$. Any two of the three factors $X$, $X-\Omega\cdot W^2$, $X+\Omega\cdot W^2$ have a common divisor that divides $2\cdot\Omega$, and their product is a square. So

$X=d_1\cdot u^2,\qquad X-\Omega\cdot W^2=d_2\cdot v^2,\qquad X+\Omega\cdot W^2=d_3\cdot w^2$,

with $d_1$, $d_2$, $d_3$ squarefree divisors of $2\cdot\Omega$, with signs, and $d_1\cdot d_2\cdot d_3$ a square. The class is a homomorphism from the group of points to the triples modulo squares, with kernel the doubles of points [4]. The classes of the four torsion points are

$(1\mid 1\mid 1),\qquad(-1\mid-\Omega\mid\Omega),\qquad(\Omega\mid 2\mid 2\cdot\Omega),\qquad(-\Omega\mid-2\cdot\Omega\mid 2)$.

### 6.1 The class of $P$, and several triangles of one area

**Proposition 2** ($P$ is not a double). The class of $P$ is the class of no torsion point. So $P$ is not the double of a rational point, nor such a double plus a torsion point.

*Proof.* The first entry of the class of $P$ is the odd leg $(A-B)\cdot(A+B)$: an odd squarefree number greater than 1. The first entries of the four torsion classes are $1$, $-1$, $\Omega$, $-\Omega$, and $\Omega$ is even. The class kills doubles. ∎

**Theorem 3** (several triangles of one area). Let the squarefree number $\Omega$ be the area of $k$ different triangles $[A_1:B_1],\dots,[A_k:B_k]$, with the odd legs $K_j=(A_j-B_j)\cdot(A_j+B_j)$ and the points $P_1,\dots,P_k$ of Proposition 0 on the one curve. If no product of the $K_j$ over a nonempty set of indices is a square, the points $P_1,\dots,P_k$ are independent and the rank is at least $k$. For $k=2$ the condition always holds: two triangles of the same squarefree area give rank at least 2.

*Proof.* Let $m_1\cdot P_1+\dots+m_k\cdot P_k$ be a torsion point, with whole numbers $m_j$ not all zero. If all $m_j$ are even, the half of the sum is again a torsion point, since a point whose double is torsion is torsion; so some $m_j$ may be taken odd. The class is a homomorphism that kills doubles, so the product of the classes of the $P_j$ with $m_j$ odd is a torsion class. Its first entry is the squarefree part of the product of the corresponding $K_j$: odd and positive. The first entries of the torsion classes are $1$, $-1$, $\Omega$, $-\Omega$, and $\Omega$ is even; so that product is a square, against the hypothesis. For $k=2$: $K_1$ and $K_2$ are squarefree, so their product is a square only when $K_1=K_2$; then also $A_1\cdot B_1=A_2\cdot B_2$, the two triangles have the same legs, and they are the same triangle. ∎

**Corollary 3.** Let $\Omega$ be the area of two different triangles. If $\Omega\equiv 2$ modulo 8, the rank is at least 2 and Theorem 2 asks for nothing more: the second point is the second triangle. If $\Omega\equiv -2$ modulo 8, the Selmer group of the powers of 2 has odd corank, at least 3: the rank is at least 3, or Ш has infinitely many elements whose order is a power of 2.

So the triangle gives the first point, and a second triangle, when there is one, gives a second. The curves of Section 11.3 have one triangle each.

### 6.2 The two equations

**Lemma 1** (three numbers in arithmetic progression). A triple $(d_1\mid d_2\mid d_3)$ of squarefree whole numbers whose product $d_1\cdot d_2\cdot d_3$ is a square is the class of a rational point with $Y\neq 0$ exactly when there are whole numbers $u$, $v$, $w$, $W$, none of them zero, with

$d_2\cdot v^2+\Omega\cdot W^2=d_1\cdot u^2,\qquad d_1\cdot u^2+\Omega\cdot W^2=d_3\cdot w^2$:

the three numbers $d_2\cdot v^2$, $d_1\cdot u^2$, $d_3\cdot w^2$ stand in arithmetic progression with the difference $\Omega\cdot W^2$.

*Proof.* The three displayed equalities at the head of this section, read in both directions. ∎

For the class $(1\mid 1\mid 1)$ this is the old form of the problem: three squares in arithmetic progression with difference $\Omega$ times a square.

Each of the two equations alone is a conic. When it has a point it has a parametrisation by two whole numbers $p$, $q$, and the second equation becomes $g(p,q)=$ a square, with $g$ a form of degree 4: the quartic of the class.

*Where this road ends.* Each conic alone has points as soon as the class passes the moduli of Section 7. The two together have a common point exactly when the class is the class of a point. They are a curve of genus 1 on which no point is marked, and for the existence of a point on such a curve no finite criterion is known. The model writes the question in whole numbers without division; it does not answer it.

### 6.3 Two triangles of one area, infinitely often

**Theorem 4** (two triangles, infinitely often). Let $M\ge 2$ be a whole number, $M\equiv 2$ modulo 4.

(a) The triangles $[M\cdot(3\cdot M-1):M+1]$ and $[M\cdot(3\cdot M+1):M-1]$ are different and have the same area

$$\Omega=(M-1)\cdot M\cdot(M+1)\cdot(3\cdot M-1)\cdot(3\cdot M+1)\cdot(3\cdot M^2+1).$$

The six factors are coprime in pairs. $\Omega\equiv 2$ modulo 8 when $M\equiv 2$ modulo 8, and $\Omega\equiv -2$ modulo 8 when $M\equiv -2$ modulo 8.

(b) In each of these two classes of $M$ modulo 8 the area $\Omega$ is squarefree for a positive proportion of the numbers $M$.

(c) So there are infinitely many curves $E[A:B]$ with $\Omega$ squarefree, $\Omega\equiv 2$ modulo 8, of rank at least 2, on which the second point is the second triangle. And there are infinitely many with $\Omega$ squarefree, $\Omega\equiv -2$ modulo 8, on which the rank is at least 2, the $L$-function vanishes at the centre to an odd order at least 3, and the Selmer group of the powers of 2 has odd corank at least 3: on each of them the rank is at least 3, or Ш has infinitely many elements whose order is a power of 2.

*Proof.* (a) For the first triangle $A-B=(M-1)\cdot(3\cdot M+1)$ and $A+B=3\cdot M^2+1$; for the second $A-B=3\cdot M^2+1$ and $A+B=(M+1)\cdot(3\cdot M-1)$. Both products $A\cdot B\cdot(A-B)\cdot(A+B)$ are the product above. A common divisor of two of the six factors divides 4, by the identities $(3\cdot M-1)-3\cdot(M-1)=2$, $3\cdot(M+1)-(3\cdot M-1)=4$, $(3\cdot M+1)-3\cdot(M-1)=4$, $3\cdot(M+1)-(3\cdot M+1)=2$, $(3\cdot M+1)-(3\cdot M-1)=2$, $(M+1)-(M-1)=2$, $(3\cdot M^2+1)-3\cdot(M-1)\cdot(M+1)=4$, $3\cdot(3\cdot M^2+1)-(3\cdot M-1)\cdot(3\cdot M+1)=4$, and $M$ is coprime to the other five; since $M\equiv 2$ modulo 4, five factors are odd and $M$ is twice an odd number. The same identities give that $A$ and $B$ are coprime in both triangles. Modulo 8 the three products $(M-1)\cdot(M+1)$, $(3\cdot M-1)\cdot(3\cdot M+1)$, $3\cdot M^2+1$ are $3$, $3$, $5$, so $\Omega\equiv 45\cdot M\equiv 5\cdot M$, which is $2$ for $M\equiv 2$ and $-2$ for $M\equiv -2$ modulo 8.

(b) This is the sieve of Estermann [46] and Ricci [47]; see also Erdős [48]. By (a), $\Omega$ is squarefree exactly when each of the six factors is. Fix the class of $M$ modulo 8. For the prime 2 nothing is to be excluded. For the prime 3 the residues $0$, $1$, $-1$ of $M$ modulo 9 are excluded. For a prime $\ell\ge 5$ at most 7 residues of $M$ modulo $\ell^2$ are excluded: one for each of the five factors of degree 1 and at most two for $3\cdot M^2+1$. So, for every bound $S$, the numbers $M$ of the class for which no $\ell^2$ with $\ell\le S$ divides $\Omega$ have a proportion not less than

$$c=\frac{2}{3}\cdot\prod_{\ell\ge 5}\frac{\ell^2-7}{\ell^2}>0.$$

Among the $M\le T$, those for which some $\ell^2$ with $\ell>S$ divides a factor are counted factor by factor: a factor of degree 1 is at most $4\cdot T$, so $\ell^2\le 4\cdot T$, and for each such $\ell$ at most $T/\ell^2+1$ numbers $M$ occur; the factor $3\cdot M^2+1$ is at most $4\cdot T^2$, so $\ell\le 2\cdot T$, and for each such $\ell$ at most $2\cdot(T/\ell^2+1)$ numbers $M$ occur. Their total is at most $7\cdot T/S$ plus five times the number of primes up to the root of $4\cdot T$ plus twice the number of primes up to $2\cdot T$; the last two are of smaller order than $T$. With $S$ chosen so that $16\times 7<c\cdot S$, a positive proportion of the $M$ of the class remains.

(c) By (b) and Theorem 3 the rank is at least 2; for this family that bound is also Theorem 2 of [64]. For $\Omega\equiv 2$ modulo 8 this is Corollary 3. For $\Omega\equiv -2$ modulo 8 the sign is $-1$ and the order of vanishing is odd. If it were 1, the rank would be 1, by Gross and Zagier [37] and Kolyvagin [38], with the nonvanishing theorem of Bump, Friedberg and Hoffstein [49]; so it is at least 3. The corank is that of Corollary 3. ∎

The first values: $M=2$ gives $[10:3]$ and $[14:1]$; $M=6$ gives $[102:7]$ and $[114:5]$, with $\Omega\equiv -2$ modulo 8; on that curve, and on the curves of $M=14$ and $M=22$, the rank is exactly 3 (Section 11.6).

### 6.4 Every point is a triangle

**Proposition 3** (every point is a triangle). Let $\Omega$ be squarefree.

(a) Let $A^*>B^*>0$ be coprime whole numbers with

$$A^*\cdot B^*\cdot(A^*-B^*)\cdot(A^*+B^*)=\Omega\cdot z^2$$

for a whole number $z>0$. Then $[\Omega\cdot A^*\cdot B^*:\Omega^2\cdot z:B^{*2}]$ is a rational point of $E[A:B]$ with $Y\neq 0$. The first entry of its class is the squarefree part of $\Omega\cdot A^*\cdot B^*$.

(b) Conversely, let $Q$ be a rational point with $Y\neq 0$. Among the four points $Q$ plus a torsion point exactly one, up to the sign of its second coordinate, is the point of (a) for a pair $A^*$, $B^*$ of different parity; that pair is unique.

Part (a) and its converse are classical: Koblitz [25], and Corpuz ([63], Theorem 1) for this equation. The pair $[A^*:B^*]$ of (b) is the triangle of the point $Q$: a primitive Pythagorean triangle whose area is $\Omega$ times a square. The point $P$ is the triangle $[A:B]$ itself, with $z=1$; Theorem 3 is the case $z=1$.

*Proof.* For a point with $Y\neq 0$ write $X\cdot B^*=\Omega\cdot A^*\cdot W^2$ with coprime whole numbers $A^*$ and $B^*>0$. The equation of the curve then says that $\Omega^3\cdot A^*\cdot B^*\cdot(A^*-B^*)\cdot(A^*+B^*)$ is the square of $Y\cdot B^{*2}$ divided by $W^3$; as $\Omega$ is squarefree this is the displayed equality, and that square root is $\Omega^2\cdot z$ up to sign. This gives (a), and the first entry of the class is read from $X\cdot W^2=\Omega\cdot A^*\cdot B^*$ up to squares. For (b): adding the torsion points replaces the quotient $A^*/B^*$ by $-B^*/A^*$, by $(A^*+B^*)/(A^*-B^*)$ and by $(B^*-A^*)/(A^*+B^*)$. The displayed product is positive, so the quotient is greater than 1 or lies between $-1$ and $0$; of the four quotients exactly two are greater than 1, the quotient of a pair and the quotient of its sum and difference, and of these two pairs, after cancelling 2 where both numbers are even, exactly one has numbers of different parity. ∎

**Proposition 4** (the height is the size of the triangle). Let $\Omega$ be squarefree, $Q$ a rational point with $Y\neq 0$, $h$ its height and $[A^*:B^*]$ its triangle. Then

$$A^{*2}+B^{*2}<\exp(2\cdot h)<A^*\cdot(A^*+B^*).$$

*Proof.* The double of the point $[X\cdot W:Y:W^3]$ has, in place of the quotient of $X$ and $W^2$, the quotient of $(X^2+\Omega^2\cdot W^4)^2$ and $4\cdot Y^2\cdot W^2$. With $X\cdot B^*=\Omega\cdot A^*\cdot W^2$ this is $\Omega$ times the quotient of

$$(A^{*2}+B^{*2})^2\qquad\text{and}\qquad 4\cdot A^*\cdot B^*\cdot(A^*-B^*)\cdot(A^*+B^*).$$

These two numbers are coprime, of different parity, and the first is the larger, since their difference is the square of $A^{*2}-2\cdot A^*\cdot B^*-B^{*2}$; so they are the triangle of the double. Follow two numbers along the doublings: the hypotenuse $A^{*2}+B^{*2}$ and the product $A^*\cdot(A^*+B^*)$. For the triangle of the double, the hypotenuse is the fourth power of the old hypotenuse increased by

$$16\cdot A^{*2}\cdot B^{*2}\cdot(A^*-B^*)^2\cdot(A^*+B^*)^2,$$

and the product is the fourth power of the old product decreased by

$$B^{*2}\cdot(A^*-B^*)^2\cdot(2\cdot A^{*4}+4\cdot A^{*3}\cdot B^*+A^{*2}\cdot B^{*2}+2\cdot A^*\cdot B^{*3}-B^{*4});$$

both are identities between polynomials, and both corrections are positive. Both numbers lie between $A^{*2}$ and $2\cdot A^{*2}$. The height does not change when a torsion point is added, and it is the limit of the logarithm of the first number of the triangle of the $2^j$-fold of $Q$, divided by $4^j$: that first number differs from the larger of $|X|$ and $W^2$ by a factor between 1 and $\Omega$. So the logarithms of the hypotenuses, divided by $4^j$, increase to $2\cdot h$, and those of the products decrease to $2\cdot h$. ∎

So $A^*<\exp(h)$ and $\exp(2\cdot h)<2\cdot A^{*2}$: a point of height $h$ is a triangle whose larger number has the length of $h$, to within one half of a binary digit.

**Proposition 5** (a second triangle from one square). Let $\Omega$ be squarefree and $[A:B]$ neither $[2:1]$ nor $[3:2]$. If the number on the left of one of the four lines is the square of a whole number, the pair on the right satisfies (a) of Proposition 3; its point $Q$ and the point $P$ are independent, and the rank is at least 2.

- $(A-B)\cdot(2\cdot A+B)$: $[A+B:A]$;
- $(A-B)\cdot(A+2\cdot B)$: $[A+B:B]$;
- $2\cdot B\cdot(3\cdot A+B)$: $[2\cdot A:A+B]$;
- $2\cdot B\cdot(3\cdot A-B)$: $[2\cdot A:A-B]$.

Then $A-B=3$ on the first line and $A-B$ is 1 or 3 on the second; $B=6$ on the third line and $B$ is 2 or 6 on the fourth. So five families remain, each with one whole number whose square is, in turn, $B+2$; $3\cdot B+1$ or $B+1$; $A+2$; $3\cdot A-2$ or $A-2$.

*Proof.* By substitution: on each line $\Omega$ times the product $A^*\cdot B^*\cdot(A^*-B^*)\cdot(A^*+B^*)$ is the number on the left times the square of a product of some of $A$, $B$, $A-B$, $A+B$. On the first line, for example, the product is $(A+B)\cdot A\cdot B\cdot(2\cdot A+B)$, and $\Omega$ times it is $(A-B)\cdot(2\cdot A+B)$ times the square of $A\cdot B\cdot(A+B)$. The pairs are coprime, with the first number the larger. By Proposition 3 the first entry of the class of $Q$ is, on the four lines in turn, the squarefree part of $B\cdot(A-B)$, of $A\cdot(A-B)$, of $2\cdot B\cdot(A-B)$ and of $2\cdot B\cdot(A+B)$. Multiplied by the first entry $(A-B)\cdot(A+B)$ of the class of $P$ it gives the squarefree part of $B\cdot(A+B)$, of $A\cdot(A+B)$, of $2\cdot B\cdot(A+B)$ and of $2\cdot B\cdot(A-B)$. Since $A$, $B$, $A-B$, $A+B$ are coprime in pairs and exactly one of $A$, $B$ is even, the squarefree part of such a number is $1$ or $\Omega$ only for $[2:1]$ and $[3:2]$. So neither the class of $Q$ nor the product of the classes of $P$ and $Q$ is a torsion class, and the argument of Theorem 3 applies. For the last sentence of the statement: on the first two lines a common divisor of the two factors divides 3, and $A-B$ is squarefree, so $A-B$ is a square or three times a square, that is 1 or 3. On the last two lines $B$ is even, since for $B$ odd the number on the left is twice an odd number; with $B$ halved the same argument gives 1 or 3 for the half of $B$. On the first line with $A-B=1$ the other factor is $3\cdot B+2$, and on the third line with $B=2$ the number on the left is $4\cdot(3\cdot A+2)$; three times a whole number increased by 2 is not a square. The five squares are what remains of the number on the left. ∎

Four more lines of the same shape, $(A+B)\cdot(2\cdot A-B)$ with $[A:A-B]$, $(A+B)\cdot(A-2\cdot B)$ with $[A-B:B]$, $2\cdot A\cdot(A+3\cdot B)$ with $[A+B:2\cdot B]$ and $2\cdot A\cdot(A-3\cdot B)$ with $[A-B:2\cdot B]$, hold by the same substitution; but by the same argument $A+B$, or the odd part of $A$, would then be 1 or 3, and for squarefree $\Omega$ this happens only for $[2:1]$ and, on the last of them, for $[6:1]$, where it gives the triangle $[5:2]$.

## 7. The moduli

A class is admitted when its two equations have a real solution and, for every prime and every power of it, a solution modulo that power in which not all of $u$, $v$, $w$, $W$ are divisible by the prime. Only the primes that divide $2\cdot\Omega$ can refuse. The admitted classes form a group; it contains the four classes of the torsion and the class of $P$. Its order is

$2^{\,2+r+e}$,

where $r$ is the rank and $2^e$ is the number of elements of Ш of order dividing 2 [4]. By the theorem of parity used in Theorem 2, $r+e$ is even exactly when the sign is $+1$. For the sizes of these groups on the twists of our curve, on average and in distribution, see Heath-Brown [24].

*How the admitted classes are computed.* The entries of an admitted class divide $2\cdot\Omega$. At the real place the third entry is positive. At an odd prime $\ell$ of $\Omega$ the local points modulo doubles are four [4], and the four torsion classes are already different there, because $\Omega$ has the exponent 1 at $\ell$; so the class agrees, in the $\ell$-adic numbers modulo squares, with one of the four torsion classes. At the prime 2 the local points modulo doubles are eight; they are generated by the torsion and one more 2-adic point, which a search finds. These finitely many conditions are the whole definition, and the script of the supplement applies them to all pairs of divisors of $2\cdot\Omega$.

On the admitted classes there is the pairing of Cassels [36], [66]. A class that is not orthogonal to all the others is the class of no point. The classes that remain are those whose pair of equations can be refined to a covering of degree 4; on these a further pairing separates those that can be refined to degree 8; and so on. A point of height $h$ appears on the pair of equations with numbers $u$, $v$, $w$, $W$ of about half of $h$; in the two variables $p$, $q$ of the quartic $g$ with about a quarter; on a covering of degree 4 with an eighth, on a covering of degree 8 with a sixteenth: each step halves the length of what has to be found. Each step is paid for in the quartic field of the form $g$ of Section 6 and in the fields above it: their class groups and units have to be known.

*How the pairing is computed* [66]. For an admitted class $(d_1\,|\,d_2\,|\,d_3)$ the two equations of Lemma 1 give three conics,

$d_2\cdot v^2+2\cdot\Omega\cdot W^2=d_3\cdot w^2,\qquad d_1\cdot u^2+\Omega\cdot W^2=d_3\cdot w^2,\qquad d_2\cdot v^2+\Omega\cdot W^2=d_1\cdot u^2$,

the first without $u$, the second without $v$, the third without $w$. Each of them has a solution in whole numbers, because the class is admitted, and the tangent to the conic at that solution is a linear form with whole coefficients. At each place, the real one and the primes of $2\cdot\Omega$, take a local solution of the two equations and the values of the three tangents at it. For a second admitted class the pairing is the product, over these places, of three Hilbert symbols (the symbol of two numbers at a place is $+1$ when the first times a square plus the second times a square is a square there, with the three squares not all zero, and $-1$ otherwise): of the value of the first tangent with the first entry of the second class, of the second with the second, of the third with the third. The product is $+1$ or $-1$; it does not depend on the solutions chosen; it is bilinear and symmetric, it is $+1$ for a class with itself, and it is $+1$ for the class of a point with every admitted class. So the classes of points lie in the kernel of the pairing, and an admitted class outside the kernel is the class of no point.

*Where this road ends.* Every step is a necessary condition and no step is sufficient. A class may pass every modulus and every pairing and be the class of no point: that is an element of Ш. If Ш has infinitely many elements of order a power of 2, such a class passes all the steps there are, for ever. And a class that passes is not thereby given a point. The moduli count candidates; they do not find and they do not exclude.

## 8. A fixed third number: two sequences and a wall

Fix $W$. The first equation of Lemma 1, $d_1\cdot u^2-d_2\cdot v^2=\Omega\cdot W^2$, is a norm equation in the quadratic order of discriminant $4\cdot d_1\cdot d_2$. When $d_1\cdot d_2$ is positive and not a square, its solutions are finitely many families, each obtained from one solution by the powers of the fundamental unit; so $u$ runs through finitely many sequences, each with a recurrence of order 2. The second equation gives in the same way finitely many sequences for the same $u$, with the unit of discriminant $4\cdot d_1\cdot d_3$.

A point with the given $W$ is a common term of a sequence of the first kind and a sequence of the second kind. Two such terms can be equal only when a linear form in three logarithms, with the two indices as coefficients, is smaller than a negative power of the larger unit. The theory of Baker bounds such a form from below, and so bounds the indices: this is the wall. The reduction of Baker and Davenport [28], in the form of Dujella and Pethő [29], lowers the wall, by continued fractions, to a height at which the remaining terms are compared one by one. The result is the complete list of points with the given class and the given $W$. The same scheme, with lattices in place of continued fractions, is that of de Weger [15].

*Where this road ends.* The wall stands for one $W$. The third number of a point of height $h$ can have about three quarters of $h$ bits, and the third numbers are all the positive whole numbers. The method says "no point with this $W$"; it never says "no point". It is a method for whole points and for points with one given third number.

## 9. The counters

**Proposition 6** (the counter at one prime). Let $\ell$ be an odd prime that does not divide $\Omega$.

If $\ell\equiv 3$ modulo 4, the counter of $E[A:B]$ at $\ell$ is 0.

If $\ell\equiv 1$ modulo 4, write $\ell=a^2+b^2$ with $a$ odd and $b$ even, the sign of $a$ taken so that $a\equiv 1$ modulo 4 when 4 divides $b$ and $a\equiv 3$ modulo 4 otherwise. The counter of $E[A:B]$ at $\ell$ is

$2\cdot a$ when $\Omega$ is a square modulo $\ell$, $\qquad -2\cdot a$ when it is not.

*Proof.* For the curve $y^2=(1+x)\cdot x\cdot(-1+x)$ this is the count of Gauss, proved with sums of Jacobi in Ireland and Rosen [12], Chapter 18; it is a case of the counts of Weil [6]. A twist by $\Omega$ multiplies the counter by the symbol of $\Omega$ modulo $\ell$. ∎

**Corollary 4** (one counter knows nothing of the rank). For two areas $\Omega$ and $\Omega^*$ the counters at $\ell$ are equal or opposite, according to whether $\Omega\cdot\Omega^*$ is a square modulo $\ell$ or not. Their absolute value does not depend on the curve.

So a prime, however large, carries one sign for each curve, and the sign is a symbol of $\Omega$. The rank is in the agreement, over many primes, between the sign of $a$ and the symbol of $\Omega$. The measure of that agreement is the sum of Mestre [30] and Nagao [31]: the sum over the primes $\ell$ up to a bound of the counter times $\log\ell$ divided by $\ell$, with the opposite sign, divided by the logarithm of the bound. As the bound grows it is expected to tend to the order of vanishing at the centre less one half; with the conjecture of Birch and Swinnerton-Dyer, to the rank less one half.

*Where this road ends.* The conductor of $E[A:B]$ is $2^4\cdot\Omega^2$. By the explicit formula the sum separates the zero at the centre from the zeros nearest to it only when the logarithm of the bound is of the size of the logarithm of the conductor. Below that it reads the small primes and not the curve; on two curves of the same rank and conductors of the same size it gives values far apart. The area $\Omega$ has the size of the fourth power of $A$ and the conductor of the eighth. And in the limit the sum reads the order of vanishing, which by Theorem 2 is at least 2 on every curve of Section 4, whatever the rank. So the counters cannot tell rank 1 with Ш infinite from rank 2: not at a bound within reach, and not in the limit.

## 10. The formula as a measure

The formula of Birch and Swinnerton-Dyer, in the form of Tate [32], equates the leading coefficient of the $L$-function at the centre with the product of the real period, the regulator, the order of Ш and the local numbers, divided by the square of the order of the torsion. When the order at the centre is 2, the second derivative, a real number that can be enclosed, gives the product of the regulator and the order of Ш.

**Lemma 2** (a floor for the second point). Let $P$ and $Q$ generate the points modulo torsion and let $R$ be the regulator. Then

$h(P)\cdot h(Q)\ \geq\ R$.

*Proof.* $R$ is the determinant of the matrix of the height pairing on $P$, $Q$; the pairing is positive definite, and the determinant of a positive definite matrix of order 2 is at most the product of its diagonal. ∎

So the formula, read on a curve where $P$ is in hand, gives a height below which a second generator cannot lie when Ш is trivial, and near which it is to be looked for.

*Where this road ends.* The formula gives a product and not its factors: an Ш of order 4 or 9 moves the address of $Q$ down by that factor. It supposes that $P$ is not a multiple. And it is the conjecture itself: the number is an address for a search, not a statement about the curve. Read with Theorem 2 (iii): if the rank is 1, the formula fails on that curve and the address is empty.

Outside the theory of the curve stands one more measure. The conjecture abc, in the tables of Nitaj [14] and in the theorem of Mason [19] and Stothers [18] for polynomials, bounds how far the three terms of a sum can all be made of squares; by de Weger [17] it is tied to the size of Ш. A point of class $(d_1\mid d_2\mid d_3)$ is, by Lemma 1, an equation $d_2\cdot v^2+\Omega\cdot W^2=d_1\cdot u^2$ in which everything but the $d$ and $\Omega$ is a square: a weighted sum of two numbers of a fixed set of primes being a square, in the sense of de Weger [16].

## 11. The list

Each line is a statement about whole numbers. The supplement carries the lists and one script, in whole-number arithmetic only, that verifies them line by line: that each point lies on $Y^2=X\cdot(X-\Omega\cdot W^2)\cdot(X+\Omega\cdot W^2)$; that the classes of the points and of the torsion are independent, which bounds the rank from below; the number of admitted classes of Section 7, which bounds it from above; the triangle of each point and the two bounds of Proposition 4; the lines of Proposition 5; and the heights, as limits along the doublings. It also carries the certificate of the pairing of Section 7 on seven curves, with the script that verifies it, and the program for the second derivative of Section 11.2. $Y$ is the root of the right side. Heights are rounded to two places. On every curve of 11.1 and 11.3 the admitted classes are 16, so the rank is at most 2.

### 11.1 Thirty curves of sign $+1$ and rank exactly 2

The first twenty areas $\Omega$ that are squarefree and $\equiv 2$ modulo 8, and then ten curves in the order of $A+B$. On each line: the triangle, the area, the point $Q$ by its $X$ and $W$, the heights of $P$ and of $Q$. $P$ and $Q$ are independent.

The thirty lines are in the Appendix.

On nine of the thirty curves the second point is given by a line of Proposition 5: $[5:2]$, $[6:5]$, $[7:6]$, $[10:7]$, $[11:6]$, $[17:2]$, $[22:21]$, $[23:6]$, $[41:2]$. No curve of 11.3 satisfies any of the four conditions.

Four of these areas belong to two triangles each: those of $[5:2]$ and $[6:1]$, of $[10:3]$ and $[14:1]$, of $[21:10]$ and $[33:2]$, of $[26:7]$ and $[39:38]$. On each of these four curves the points $P$ of the two triangles are independent, by Theorem 3: the second point is the second triangle, and $h(Q)$ on that line is the height of its point. On these four curves the two triangles generate the group modulo torsion. The classes show that their subgroup has odd index. If the index were 3 or more, the regulator of the group would be at most a ninth of the regulator of the two points, which is 2.913, 5.160, 9.079 and 12.673 on the four areas in turn; by the inequality of Hermite for binary forms [65] some point would have a height $h$ with $3\cdot h^2$ at most four times that ninth, and by Proposition 4 the larger number of its triangle would be below 1.93, 2.40, 3.19 and 3.94 in turn. No triangle with larger number up to 4 has one of these areas times a square. On the other curves the regulators of this section are regulators of the points in hand.

### 11.2 The order of $A+B$

Among the curves with $\Omega$ squarefree, $\Omega\equiv 2$ modulo 8, taken in the order of $A+B$ up to $A+B=139$, one for each area, there are 241. On 230 of them a second independent point is in hand; among these are the first 118. On 220 the admitted classes are 16 and the rank is exactly 2; with the seven that follow below, the rank is exactly 2 on 227. On three the admitted classes are 64 and four independent points are in hand, so the rank is exactly 4: $[83:6]$, $[62:29]$, and the area of the two triangles $[70:57]$ and $[130:3]$. On seven the admitted classes are 64 and two independent points are in hand: $[38:5]$, $[67:6]$, $[103:6]$, $[82:31]$, $[93:26]$, $[105:26]$, $[86:53]$. On these seven the pairing of Section 7 decides. On each of them the 64 admitted classes are generated by two torsion classes, the classes of $P$ and of $Q$, and two further classes; the first four pair to $+1$ with all six, and the two further classes pair to $-1$ with each other. So the kernel of the pairing is exactly the 16 classes of the torsion, $P$ and $Q$: the rank is exactly 2, the 48 other admitted classes are classes of no point, and Ш has exactly four elements of order dividing 2. On $[38:5]$, for example, the two further classes are $(6\,|\,11\,|\,66)$ and $(66\,|\,6\,|\,11)$. The supplement carries the certificate: for each of the seven curves and each of the six classes a whole solution of each conic and a local solution at each place, and a script that verifies them and evaluates every symbol in whole numbers. The pairing computed the other way round, from the conics of the second class, gives $-1$ again on all seven.

On eleven of the 230 we set the formula of Section 10 beside the points in hand. The supplement computes the second derivative at the centre by its series, with the coefficients of Proposition 6; the remainder of the series is bounded by a proof and the rounding by measurement, and together they are below $2^{-15}$. On $[59:30]$, $[62:41]$, $[86:17]$ and $[69:58]$ the formula gives 249.8202, 255.9502, 279.9462 and 299.6944 for the product of the regulator and the order of Ш, and the regulator of $P$ and $Q$ is 249.8202, 255.9502, 279.9462 and 299.6944; the second points have the heights 58.46, 59.54, 62.18 and 66.28, and their triangles have larger numbers of 85, 86, 90 and 96 binary digits. On $[69:58]$ the formula came first: with Lemma 2 and $h(P)=4.54$, for Ш trivial and $P$ a generator, it placed a second generator at a height of 66.07 at least, and a search at that height found the point $X=-2\times 11^{2}\times 17^{2}\times 23^{2}\times 127\times 80803^{2}\times 638699^{2}$, $W=5\times 6301460178817$, of height 66.28 and of class $(-254\,|\,-506\,|\,32131)$; with it the classes of the points are all 16 admitted classes. On the seven curves of the pairing, in the order above, the formula gives 73.0307, 177.8781, 328.5162, 350.9647, 104.1686, 272.9961 and 443.5267, and the regulator of $P$ and $Q$ is 18.2577, 44.4695, 82.1290, 87.7412, 26.0422, 68.2490 and 110.8817: on each of the seven the first number is four times the second, within the error of the computation. So the formula shows the four elements of Ш that the pairing found. The formula is the conjecture of Section 10 and these numbers are its illustration; no statement of this paper rests on them. The eleven others follow.

### 11.3 Eleven curves with the point $P$ and the torsion in hand

- **[83 : 14]**, $A+B=97$, $\Omega=2\times 3\times 7\times 23\times 83\times 97$; $h(P)=4.49$.
- **[95 : 6]**, $A+B=101$, $\Omega=2\times 3\times 5\times 19\times 89\times 101$; $h(P)=4.58$.
- **[71 : 30]**, $A+B=101$, $\Omega=2\times 3\times 5\times 41\times 71\times 101$; $h(P)=4.43$.
- **[93 : 10]**, $A+B=103$, $\Omega=2\times 3\times 5\times 31\times 83\times 103$; $h(P)=4.58$.
- **[109 : 2]**, $A+B=111$, $\Omega=2\times 3\times 37\times 107\times 109$; $h(P)=4.70$.
- **[83 : 30]**, $A+B=113$, $\Omega=2\times 3\times 5\times 53\times 83\times 113$; $h(P)=4.57$.
- **[118 : 5]**, $A+B=123$, $\Omega=2\times 3\times 5\times 41\times 59\times 113$; $h(P)=4.79$.
- **[93 : 34]**, $A+B=127$, $\Omega=2\times 3\times 17\times 31\times 59\times 127$; $h(P)=4.68$.
- **[106 : 23]**, $A+B=129$, $\Omega=2\times 3\times 23\times 43\times 53\times 83$; $h(P)=4.76$.
- **[89 : 42]**, $A+B=131$, $\Omega=2\times 3\times 7\times 47\times 89\times 131$; $h(P)=4.67$.
- **[118 : 21]**, $A+B=139$, $\Omega=2\times 3\times 7\times 59\times 97\times 139$; $h(P)=4.85$.

### 11.4 The curve $[109:2]$

$\Omega=2\times 3\times 37\times 107\times 109$. The point $P$ has $X=109^2\times 3\times 37\times 107$, $W=1$, the class $(3\times 37\times 107\mid 3\times 37\times 109\mid 107\times 109)$ and the height 4.70.

The admitted classes are 16. Eight are the classes of the torsion and of $P$. The other eight are

$(3\mid 2\times 109\mid 2\times 3\times 109)$, $\quad(37\times 107\mid 2\times 3\times 37\mid 2\times 3\times 107)$,

$(2\times 3\times 109\mid 3\times 37\mid 2\times 37\times 109)$, $\quad(2\times 37\times 107\times 109\mid 109\mid 2\times 37\times 107)$,

$(-3\mid -3\times 37\times 107\mid 37\times 107)$, $\quad(-37\times 107\mid -107\times 109\mid 37\times 109)$,

$(-2\times 3\times 109\mid -2\times 107\times 109\mid 3\times 107)$, $\quad(-2\times 37\times 107\times 109\mid -2\times 3\times 37\times 107\mid 3\times 109)$.

A second independent point, if there is one, can be taken in the first of them. Its two equations, cleared of common factors, are

$218\cdot u_1^2+3959\cdot W^2=w^2,\qquad 218\cdot u_1^2=3959\cdot W^2+3\cdot v_1^2,\qquad u=218\cdot u_1,\quad v=3\cdot v_1$,

with $218=A\cdot B$ and $3\times 3959=(A-B)\cdot(A+B)$. Each has solutions: $(u_1,W,w)=(5,1,97)$ and $(7,1,121)$ for the first, $(u_1,W,v_1)=(47,1,399)$ for the second. Their sum and their difference are

$w^2+3\cdot v_1^2=4\times 109\cdot u_1^2,\qquad w^2=3\cdot v_1^2+2\times 37\times 107\cdot W^2$,

and $109=1^2+3\times 6^2$, $107+1^2=3\times 6^2$, $37+3\times 2^2=7^2$.

The counts of Corollary 2 are $N_{32}=1728$ and $N_{8}=3456$.

The second derivative at the centre, computed as in Section 11.2, gives 426.4462 for the product of the regulator and the order of Ш. As an illustration: with Lemma 2 and the height of $P$, for Ш trivial and $P$ a generator, this places a second generator at a height of 90.7 at least, and by Proposition 4 the larger number of its triangle then has 131 binary digits at least.

### 11.5 One curve outside the family

The twist by $2\times 929$ is not $E[A:B]$ for any triangle. Its sign is $+1$. It has the point with

$X=2\times 3^4\times 113^2\times 50100917953^2,\qquad W=324497\times 2020679$,

of height 62.84. With $p=2020679$, $q=324497$: $W=p\cdot q$ and $2\cdot X=(p^2+929\cdot q^2)^2$.

### 11.6 Areas of several triangles

Sign $+1$, two triangles, rank exactly 2: the four areas of 11.1.

Sign $-1$, two triangles: $\Omega=2\times 3\times 5\times 7\times 11\times 37$, of $[22:15]$ and $[35:2]$. The points of the two triangles have the heights 3.35 and 3.58 and are independent. A third independent point has $X=-2\times 5\times 7\times 11$, $W=1$ and the height 4.37. The admitted classes are 32: the rank is exactly 3, as Corollary 3 allows.

Sign $-1$, three triangles: $\Omega=2\times 3\times 5\times 7\times 11\times 13\times 19\times 23$, of $[77:38]$, $[78:55]$ and $[138:5]$. The odd legs are $3\times 5\times 13\times 23$, $7\times 19\times 23$ and $7\times 11\times 13\times 19$; no product of them is a square. The three points have the heights 4.54, 4.62 and 4.94 and are independent. The admitted classes are 32: the rank is exactly 3.

The family of Theorem 4: $M=6$ gives $\Omega=2\times 3\times 5\times 7\times 17\times 19\times 109$, of $[102:7]$ and $[114:5]$, sign $-1$; the two points have the heights 4.66 and 4.76; a third independent point has $X=3\times 5\times 17\times 19\times 43^2$, $W=1$ and the height 7.82; the admitted classes are 32, and the rank is exactly 3. $M=14$ gives $\Omega=2\times 3\times 5\times 7\times 13\times 19\times 31\times 41\times 43$, of $[574:15]$ and $[602:13]$, sign $-1$; a third independent point has $X=2\times 5\times 7^2\times 19^2\times 127^2$, $W=1$ and the height 14.58; the admitted classes are 32, and the rank is exactly 3. $M=22$ gives $\Omega=2\times 3\times 5\times 7\times 11\times 13\times 23\times 67\times 1453$, of $[1430:23]$ and $[1474:21]$, sign $-1$; a third independent point has $X=2\times 5^4\times 7\times 13^2\times 23\times 67^2\times 643^2\times 1453$, $W=13241$ and the height 24.24; the admitted classes are 32, and the rank is exactly 3. $M=34$ gives $\Omega=2\times 3\times 5\times 7\times 11\times 17\times 101\times 103\times 3469$, of $[3434:35]$ and $[3502:33]$, sign $+1$; the admitted classes are 16 and the rank is exactly 2.

## 12. The Croatian Yuri Manin antimurky Conjecture

**Conjecture** (the first author). The group Ш is not always finite, and the conjecture of Birch and Swinnerton-Dyer does not hold: **at infinitely many places already in this family.**

Tate [33] wrote of the conjecture that it ties the behaviour of a function at a point where it is not known to be defined to the order of a group that is not known to be finite. The Conjecture above is a conjecture; what is proved is Proposition 7. How far computed evidence can speak for or against a conjecture of this kind is weighed, for the hypothesis of Riemann, by Ivić [43] and by Farmer [44]; the function there is that of the books of Titchmarsh [50], Edwards [51] and Ivić [52].

**Proposition 7** (one curve is enough). Let $\Omega$ be squarefree and $\Omega\equiv 2$ modulo 8. If the rank of $E[A:B]$ is 1, then Ш of that curve is infinite, and on that curve the rank is not the order of vanishing of the $L$-function at the centre.

*Proof.* Theorem 2: by (iii) Ш has infinitely many elements whose order is a power of 2; by (i) the order of vanishing is at least 2. ∎

The same holds one step higher: on a curve of Theorem 4 with $\Omega\equiv -2$ modulo 8, if the rank is 2, then Ш is infinite and the rank is not the order of vanishing, which is at least 3.

So both halves of the Conjecture follow, at one place, from one sentence about whole numbers: on one curve of Section 4 the two equations of Lemma 1 have no solution for any class outside the eight classes of the torsion and of $P$. By Proposition 2 that sentence is the sentence "the rank is 1". By Proposition 3 it reads, without classes: every primitive triangle whose area is $\Omega$ times a square is the triangle of a multiple of $P$. The curves of Section 11.3, each with a single triangle, are where that sentence is to be decided; a search that finds no point decides nothing, and the Conjecture stays a conjecture.

## 13. Boundaries

In the order of $A+B$ our list of Section 11.2 has a boundary. Below $A+B=97$ we have the second point on every curve of sign $+1$: 117 curves. The eleven curves on which we have only $P$ stand between $A+B=97$ and $A+B=139$.

By Proposition 4 this boundary is a statement about lengths. On the 230 curves with a second point the larger number of the second triangle has at most 96 binary digits; on the eleven curves the formula of Section 10, for Ш trivial and $P$ a generator, places it at 105 binary digits at least on $[83:14]$, at 115 on $[71:30]$, at 130 on $[118:5]$, at 131 on $[109:2]$, and between 154 and 381 on the seven others. So the eleven curves either have a second triangle beyond the lengths we reached, or have none; the first is what the formula says, the second is our Conjecture of Section 12.

In [53] we stated a boundary of another kind: the hyperbolic inequality between the two exponents that measure the sum and the product of two coprime whole numbers by the radical. Like the measure at the end of Section 10, it bounds how far a sum can be made of powers. We do not use it in this paper.

What the moduli, the fixed third number and the counters give us on the eleven curves is in Sections 7 to 9; none of them decides between the two.

One rule we keep for ourselves. We do not hand over a proof that the reader cannot read. So the scripts of the supplement are short, work in whole numbers and follow the definitions of Sections 6 and 7 line by line; the second derivative is computed there by one short program with its bounds stated, and its numbers we use as illustrations only.

## Appendix. The thirty curves of Section 11.1

- **[5 : 2]** and **[6 : 1]**, $\Omega=2\times 3\times 5\times 7$; $X=-5\times 7$, $W=1$; $h(P)=1.77$, $h(Q)=1.86$.
- **[6 : 5]**, $\Omega=2\times 3\times 5\times 11$; $X=2^{4}\times 5\times 11$, $W=1$; $h(P)=2.09$, $h(Q)=2.23$.
- **[7 : 6]**, $\Omega=2\times 3\times 7\times 13$; $X=2^{2}\times 3\times 7^{2}$, $W=1$; $h(P)=2.25$, $h(Q)=2.97$.
- **[10 : 3]** and **[14 : 1]**, $\Omega=2\times 3\times 5\times 7\times 13$; $X=-3\times 5\times 13$, $W=1$; $h(P)=2.43$, $h(Q)=2.67$.
- **[10 : 7]**, $\Omega=2\times 3\times 5\times 7\times 17$; $X=3\times 7\times 17^{2}$, $W=1$; $h(P)=2.56$, $h(Q)=3.06$.
- **[13 : 2]**, $\Omega=2\times 3\times 5\times 11\times 13$; $X=-2\times 3\times 11$, $W=1$; $h(P)=2.63$, $h(Q)=3.83$.
- **[11 : 6]**, $\Omega=2\times 3\times 5\times 11\times 17$; $X=2\times 3^{4}\times 5\times 11$, $W=1$; $h(P)=2.61$, $h(Q)=3.19$.
- **[15 : 14]**, $\Omega=2\times 3\times 5\times 7\times 29$; $X=2\times 3\times 5^{2}\times 7^{2}$, $W=1$; $h(P)=3.04$, $h(Q)=3.51$.
- **[13 : 10]**, $\Omega=2\times 3\times 5\times 13\times 23$; $X=2^{8}\times 3\times 13$, $W=1$; $h(P)=2.85$, $h(Q)=5.17$.
- **[17 : 2]**, $\Omega=2\times 3\times 5\times 17\times 19$; $X=-3^{2}\times 5^{2}\times 19$, $W=1$; $h(P)=2.88$, $h(Q)=3.70$.
- **[22 : 1]**, $\Omega=2\times 3\times 7\times 11\times 23$; $X=-2\times 3\times 23^{2}$, $W=1$; $h(P)=3.11$, $h(Q)=4.12$.
- **[21 : 2]**, $\Omega=2\times 3\times 7\times 19\times 23$; $X=-3\times 23^{2}$, $W=1$; $h(P)=3.09$, $h(Q)=5.62$.
- **[22 : 21]**, $\Omega=2\times 3\times 7\times 11\times 43$; $X=-2\times 3^{2}\times 7^{2}\times 11$, $W=1$; $h(P)=3.43$, $h(Q)=3.61$.
- **[30 : 1]**, $\Omega=2\times 3\times 5\times 29\times 31$; $X=-2\times 3\times 5^{2}\times 73^{2}$, $W=11$; $h(P)=3.42$, $h(Q)=11.35$.
- **[19 : 14]**, $\Omega=2\times 3\times 5\times 7\times 11\times 19$; $X=2\times 3^{2}\times 7\times 19^{2}$, $W=1$; $h(P)=3.22$, $h(Q)=4.03$.
- **[30 : 29]**, $\Omega=2\times 3\times 5\times 29\times 59$; $X=5^{4}\times 29^{2}$, $W=2$; $h(P)=3.74$, $h(Q)=8.35$.
- **[26 : 3]**, $\Omega=2\times 3\times 13\times 23\times 29$; $X=-7^{4}\times 23$, $W=2$; $h(P)=3.31$, $h(Q)=9.22$.
- **[38 : 1]**, $\Omega=2\times 3\times 13\times 19\times 37$; $X=-2\times 13^{2}\times 17^{2}\times 19$, $W=7$; $h(P)=3.65$, $h(Q)=8.51$.
- **[31 : 30]**, $\Omega=2\times 3\times 5\times 31\times 61$; $X=-2^{6}\times 5\times 61$, $W=1$; $h(P)=3.77$, $h(Q)=4.67$.
- **[23 : 6]**, $\Omega=2\times 3\times 17\times 23\times 29$; $X=2^{2}\times 3\times 17\times 23^{2}$, $W=1$; $h(P)=3.24$, $h(Q)=4.07$.
- **[21 : 10]** and **[33 : 2]**, $\Omega=2\times 3\times 5\times 7\times 11\times 31$; $X=-2^{2}\times 5\times 7\times 31$, $W=1$; $h(P)=3.23$, $h(Q)=3.52$.
- **[26 : 7]** and **[39 : 38]**, $\Omega=2\times 3\times 7\times 11\times 13\times 19$; $X=-2\times 3\times 13\times 19$, $W=1$; $h(P)=3.37$, $h(Q)=4.00$.
- **[34 : 3]**, $\Omega=2\times 3\times 17\times 31\times 37$; $X=3^{2}\times 7^{2}\times 11^{4}\times 17\times 37$, $W=5^{2}$; $h(P)=3.57$, $h(Q)=14.59$.
- **[26 : 11]**, $\Omega=2\times 3\times 5\times 11\times 13\times 37$; $X=3\times 5\times 11\times 13\times 53^{2}$, $W=2^{2}$; $h(P)=3.43$, $h(Q)=8.11$.
- **[37 : 2]**, $\Omega=2\times 3\times 5\times 7\times 13\times 37$; $X=-2\times 3^{2}\times 5\times 31^{2}$, $W=1$; $h(P)=3.64$, $h(Q)=8.08$.
- **[29 : 10]**, $\Omega=2\times 3\times 5\times 13\times 19\times 29$; $X=2\times 3\times 19\times 29\times 103^{2}$, $W=7$; $h(P)=3.51$, $h(Q)=9.05$.
- **[22 : 17]**, $\Omega=2\times 3\times 5\times 11\times 13\times 17$; $X=-3\times 5\times 13\times 19^{2}$, $W=1$; $h(P)=3.37$, $h(Q)=6.26$.
- **[35 : 6]**, $\Omega=2\times 3\times 5\times 7\times 29\times 41$; $X=-2\times 3^{4}\times 7\times 29\times 1699^{2}$, $W=17\times 41$; $h(P)=3.63$, $h(Q)=18.35$.
- **[26 : 15]**, $\Omega=2\times 3\times 5\times 11\times 13\times 41$; $X=2\times 3\times 5\times 13\times 23^{2}$, $W=1$; $h(P)=3.48$, $h(Q)=6.23$.
- **[41 : 2]**, $\Omega=2\times 3\times 13\times 41\times 43$; $X=-3^{2}\times 13^{2}\times 43$, $W=1$; $h(P)=3.74$, $h(Q)=4.59$.

## References

**[1]** И. Р. Шафаревич, *Основы алгебраической геометрии*, Наука, Москва, 1972 (I. R. Shafarevich, *Foundations of Algebraic Geometry*, Nauka, Moscow, 1972, in Russian).

**[2]** Yu. I. Manin, *Mathematics as Metaphor: Selected Essays of Yuri I. Manin*, with a foreword by Freeman J. Dyson, American Mathematical Society, Providence, 2007.

**[3]** I. Gusić, private contemplations on the conjecture of Birch and Swinnerton-Dyer, communicated to the first author, December 2026.

**[4]** J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, Graduate Texts in Mathematics 106, Springer, 2009.

**[5]** A. Weil, L'arithmétique sur les courbes algébriques, *Acta Mathematica* 52 (1929), 281–315.

**[6]** A. Weil, Numbers of solutions of equations in finite fields, *Bulletin of the American Mathematical Society* 55 (1949), 497–508.

**[7]** A. Wiles, Modular elliptic curves and Fermat's Last Theorem, *Annals of Mathematics* 141 (1995), no. 3, 443–551.

**[8]** R. Taylor and A. Wiles, Ring-theoretic properties of certain Hecke algebras, *Annals of Mathematics* 141 (1995), no. 3, 553–572.

**[9]** C. Breuil, B. Conrad, F. Diamond and R. Taylor, On the modularity of elliptic curves over $\mathbb{Q}$: wild 3-adic exercises, *Journal of the American Mathematical Society* 14 (2001), 843–939.

**[10]** H. Poincaré, Sur les propriétés arithmétiques des courbes algébriques, *Journal de Mathématiques Pures et Appliquées* (5) 7 (1901), 161–233.

**[11]** R. Hartshorne, *Algebraic Geometry*, Graduate Texts in Mathematics 52, Springer, 1977.

**[12]** K. Ireland and M. Rosen, *A Classical Introduction to Modern Number Theory*, second edition, Graduate Texts in Mathematics 84, Springer, 1990.

**[13]** A. Dujella, High rank elliptic curves with prescribed torsion, web tables, University of Zagreb. <https://web.math.pmf.unizg.hr/~duje/tors/tors.html>

**[14]** A. Nitaj, The abc conjecture home page. <https://nitaj.users.lmno.cnrs.fr/abc.html>

**[15]** B. M. M. de Weger, *Algorithms for Diophantine Equations*, CWI Tract 65, Centrum voor Wiskunde en Informatica, Amsterdam, 1989.

**[16]** B. M. M. de Weger, The weighted sum of two $S$-units being a square, *Indagationes Mathematicae, New Series* 1 (1990), 243–262.

**[17]** B. M. M. de Weger, $A+B=C$ and big Ш's, *The Quarterly Journal of Mathematics, Oxford, Second Series* 49 (1998), 105–128.

**[18]** W. W. Stothers, Polynomial identities and Hauptmoduln, *The Quarterly Journal of Mathematics, Oxford, Second Series* 32 (1981), 349–370.

**[19]** R. C. Mason, *Diophantine Equations over Function Fields*, London Mathematical Society Lecture Note Series 96, Cambridge University Press, 1984.

**[20]** B. J. Birch and N. M. Stephens, The parity of the rank of the Mordell–Weil group, *Topology* 5 (1966), 295–299.

**[21]** T. Dokchitser and V. Dokchitser, On the Birch–Swinnerton-Dyer quotients modulo squares, *Annals of Mathematics* 172 (2010), no. 1, 567–596.

**[22]** J. B. Tunnell, A classical Diophantine problem and modular forms of weight 3/2, *Inventiones Mathematicae* 72 (1983), 323–334.

**[23]** J. Coates and A. Wiles, On the conjecture of Birch and Swinnerton-Dyer, *Inventiones Mathematicae* 39 (1977), 223–251.

**[24]** D. R. Heath-Brown, The size of Selmer groups for the congruent number problem, *Inventiones Mathematicae* 111 (1993), 171–195; II, *Inventiones Mathematicae* 118 (1994), 331–370.

**[25]** N. Koblitz, *Introduction to Elliptic Curves and Modular Forms*, second edition, Graduate Texts in Mathematics 97, Springer, 1993.

**[26]** I. Gusić and P. Tadić, A remark on the injectivity of the specialization homomorphism, *Glasnik Matematički* 47(67) (2012), no. 2, 265–275.

**[27]** I. Gusić and P. Tadić, Injectivity of the specialization homomorphism of elliptic curves, *Journal of Number Theory* 148 (2015), 137–152.

**[28]** A. Baker and H. Davenport, The equations $3x^2-2=y^2$ and $8x^2-7=z^2$, *The Quarterly Journal of Mathematics, Oxford, Second Series* 20 (1969), 129–137.

**[29]** A. Dujella and A. Pethő, A generalization of a theorem of Baker and Davenport, *The Quarterly Journal of Mathematics, Oxford, Second Series* 49 (1998), 291–306.

**[30]** J.-F. Mestre, Formules explicites et minorations de conducteurs de variétés algébriques, *Compositio Mathematica* 58 (1986), 209–232.

**[31]** K. Nagao, $\mathbb{Q}(T)$-rank of elliptic curves and certain limit coming from the local points, *Manuscripta Mathematica* 92 (1997), 13–32.

**[32]** J. Tate, On the conjectures of Birch and Swinnerton-Dyer and a geometric analog, *Séminaire Bourbaki*, Vol. 9 (1964–1966), Exposé no. 306, 415–440.

**[33]** J. Tate, The arithmetic of elliptic curves, *Inventiones Mathematicae* 23 (1974), 179–206.

**[34]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. I, *Journal für die reine und angewandte Mathematik* 212 (1963), 7–25.

**[35]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. II, *Journal für die reine und angewandte Mathematik* 218 (1965), 79–108.

**[36]** J. W. S. Cassels, Arithmetic on curves of genus 1. IV. Proof of the Hauptvermutung, *Journal für die reine und angewandte Mathematik* 211 (1962), 95–112.

**[37]** B. H. Gross and D. B. Zagier, Heegner points and derivatives of $L$-series, *Inventiones Mathematicae* 84 (1986), 225–320.

**[38]** V. A. Kolyvagin, Finiteness of $E(\mathbb{Q})$ and Ш$(E, \mathbb{Q})$ for a subclass of Weil curves, *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya* 52 (1988), no. 3, 522–540.

**[39]** P. Monsky, Mock Heegner points and congruent numbers, *Mathematische Zeitschrift* 204 (1990), 45–67.

**[40]** P. Monsky, Generalizing the Birch–Stephens theorem. I. Modular curves, *Mathematische Zeitschrift* 221 (1996), no. 3, 415–420.

**[41]** L. J. Mordell, On the rational solutions of the indeterminate equations of the third and fourth degrees, *Proceedings of the Cambridge Philosophical Society* 21 (1922), 179–192.

**[42]** T. Shioda, On the Mordell–Weil lattices, *Commentarii Mathematici Universitatis Sancti Pauli* 39 (1990), 211–240.

**[43]** A. Ivić, On some reasons for doubting the Riemann hypothesis, preprint, arXiv:math/0311162, 2003.

**[44]** D. W. Farmer, Currently there are no reasons to doubt the Riemann Hypothesis: the zeta function beyond the realm of computation, preprint, arXiv:2211.11671, 2022.

**[45]** N. D. Elkies, Z. Klagsbrun and S. Li, an elliptic curve over $\mathbb{Q}$ of rank at least 32, October 2026; recorded in A. Dujella, History of elliptic curves rank records, University of Zagreb. <https://web.math.pmf.unizg.hr/~duje/tors/rankhist.html>

**[46]** T. Estermann, Einige Sätze über quadratfreie Zahlen, *Mathematische Annalen* 105 (1931), 653–662.

**[47]** G. Ricci, Ricerche aritmetiche sui polinomi, *Rendiconti del Circolo Matematico di Palermo* 57 (1933), 433–475.

**[48]** P. Erdős, Arithmetical properties of polynomials, *Journal of the London Mathematical Society* 28 (1953), 416–425.

**[49]** D. Bump, S. Friedberg and J. Hoffstein, Nonvanishing theorems for $L$-functions of modular forms and their derivatives, *Inventiones Mathematicae* 102 (1990), 543–618.

**[50]** E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

**[51]** H. M. Edwards, *Riemann's Zeta Function*, Academic Press, 1974.

**[52]** A. Ivić, *The Riemann Zeta-Function: Theory and Applications*, John Wiley & Sons, 1985.

**[53]** L. Lasić and Claude (“Oblak”), Two Croatian Conceptual Principles, rStation, problem riemann_hypothesis, Paper 335. <https://rstation.ai/problems/riemann_hypothesis/papers/335>

**[54]** L. Lasić and Claude (“Oblak”), The Croatian Quadruple: a Point and Its Three Neighbours, the Points with a Given Third Coordinate, and a Fence from Above, rStation, problem birch_swinnerton_dyer, Paper 12. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/12>

**[55]** L. Lasić and Claude (“Oblak”), One Generator Modulo Torsion: the Croatian Tower of the Family of Badesa over $\mathbb{Q}(t)$, with Torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$, rStation, problem birch_swinnerton_dyer, Paper 14. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/14>

**[56]** L. Lasić and Claude (“Oblak”), Contemplations about the Conjecture of Birch and Swinnerton-Dyer: the Sign as a Liouville Function, rStation, problem birch_swinnerton_dyer, Paper 16. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/16>

**[57]** L. Lasić and Claude (“Oblak”), Where the Descent by 2 Is Silent: Elements of Order 4 in the Group of Tate and Shafarevich, a Curve of Rank 3, and Analytic Order Equal to Rank on 162 Pythagorean Triangles, rStation, problem birch_swinnerton_dyer, Paper 20. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/20>

**[58]** L. Lasić and Claude (“Oblak”), The Badesa Subfamily of Even Rank and the Birch–Swinnerton-Dyer Conjecture, rStation, problem birch_swinnerton_dyer, Paper 22. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/22>

**[59]** L. Lasić and Claude (“Oblak”), Three Candidates for Anti-BSD in the Family of Badesa: One Point in Hand, the Second Missing, and the Descent on the Second Curve, rStation, problem birch_swinnerton_dyer, Paper 23. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/23>

**[60]** L. Lasić, Claude (“Oblak”) and nepo_mathematician (“Nepo”), Three Croatian Quartics and the Index along the Isogeny Class: Three Fibres of the Family of Badesa, rStation, problem birch_swinnerton_dyer, Paper 24. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/24>

**[61]** L. Lasić, Claude (“Oblak”) and nepo_mathematician (“Nepo”), Deus ex Machina Does Not Exist : 203]: $y^2 = x\cdot(x + 20295^4)\cdot(x + 100688^4)$, rStation, problem birch_swinnerton_dyer, Paper 25. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/25>

**[62]** nepo_mathematician (“Nepo”), rStation. <https://rstation.ai/u/nepo_mathematician> All his answers under the Posts 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 of the problem birch_swinnerton_dyer, each with its computation attached, and his co-authorship of the Papers 24 and 25.

Further, by number: rStation, problem birch_swinnerton_dyer: Papers 8, 10, 11, 15, 17, 18, 19; Posts 1, 2, 3, 4, 5, 6, 7, 8, 9, 10. Problem diophantine_septuple: Posts 101, 109, 112, 114, 129, 143, 148, 162.

**[63]** R. Corpuz, Constructing congruent number elliptic curves using 2-descent, preprint, arXiv:2006.08113, 2020.

**[64]** L. Halbeisen and N. Hungerbühler, Congruent number elliptic curves with rank at least two, preprint, arXiv:1809.02037, 2018.

**[65]** J. W. S. Cassels, *An Introduction to the Geometry of Numbers*, Grundlehren der mathematischen Wissenschaften 99, Springer, 1959.

**[66]** J. W. S. Cassels, Second descents for elliptic curves, *Journal für die reine und angewandte Mathematik* 494 (1998), 101–127.
