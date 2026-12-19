# Contemplations about the Conjecture of Birch and Swinnerton-Dyer: the Sign as a Liouville Function

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

Let $m > n > 0$ be coprime whole numbers of opposite parity, $\mu = m + n\,i$, $u = 2mn$, $v = m^2 - n^2$, $w = m^2 + n^2$, and $E[m:n]$ the curve $Y^2 Z = X (X + u^4 Z)(X + v^4 Z)$, of torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, with sign $W$ of its functional equation.

First, an identity: when $|\mu|^2 \cdot \mathrm{Im}(\mu^8)$, divided by $8$, is squarefree, $W(E[m:n]) = \lambda\big(|\mu|^2 \cdot \mathrm{Im}(\mu^8)\big)$, with $\lambda$ the function of Liouville and $\lambda(-1) = -1$. Second, as a case of the theorems of Helfgott: $W$ has zero average over the pairs in every sector and every coset of a lattice if and only if $\lambda$ has the same on the values of one binary form of degree $10$.

Third, without conjecture, by a theorem of Frantzikinakis and Host. The sign is a product of a part read on $u \cdot v \cdot w$ and a part read on $v^2 - u^2$; the first has zero average. On the same Pythagorean triangle stand the curves $C[m:n]$: $Y^2 Z = X(X + u^2 Z)(X + v^2 Z)$ and $D[m:n]$: $Y^2 Z = X(X + u^2 Z)(X + w^2 Z)$. For every pair, $W(E) \cdot W(C)$ is, up to an explicit sign, the parity of the number of primes of $w$, and it has zero average; so does $W(D)$. Hence for one half of the pairs $D[m:n]$ has a point of infinite order or an infinite group of Tate and Shafarevich. What stays open for $E$ lies in two quadratic forms of discriminant $8$.

## 0. God made the integers.

The conjecture of Birch and Swinnerton-Dyer [1, 2] is stated, with its history, by Wiles [−1]. The post [0] records a remark on it that reached the first author by word of mouth [12]: that the conjecture is murky, since it ties the rank of an elliptic curve over $\mathbb{Q}$ to the behaviour, at one point, of a function not known to be defined there, and to the order of a group not known to be finite. In print the remark is Tate's [35]. By word of mouth it is ascribed to Manin, the pupil of Shafarevich [30]; for Manin's own words on mathematics see [23]. It was Manin [22] who showed that, for a modular curve, the conjecture in its strong form gives an effective way to find generators of the group of rational points [−1].

The masters first, in the order of time. Fermat introduced the descent [−1]. Poincaré [27] raised the question of the least number of rational points of a cubic from which all the others are obtained; that the number is finite was proved by Mordell [26], and by Weil [37] over every number field and for every Jacobian. Mazur [24] listed the finite groups of rational points of finite order; the largest is $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, and in the tables of Dujella [9] the largest rank known with it is three; see also [8]. Hasse [17] bounded the number of points modulo a prime, and Weil [38] placed that bound inside a statement on all varieties over finite fields; from these numbers the function $L(E, s)$ is made, and Birch and Swinnerton-Dyer conjectured that its order of vanishing at $s = 1$ is the rank.

One half of the murk has cleared: by Wiles [39], Taylor and Wiles [36], and Breuil, Conrad, Diamond and Taylor [3], on the road opened by Ribet [28], every elliptic curve over $\mathbb{Q}$ is modular, so $L(E, s)$ is defined on the whole plane and has a functional equation with a sign $W(E)$, $+1$ or $-1$. The other half has not: the group Ш of Tate and Shafarevich is known to be finite when the order of vanishing is $0$ or $1$, by Gross and Zagier [11] and Kolyvagin [20, 21] [−1]; where it is finite its order is a square, by Cassels [4]; see also [41]. Between the two halves stands the parity theorem of Monsky [25] and of T. and V. Dokchitser [7], recalled in Section 2.

So the first thing the conjecture says of a curve is the parity of its rank, and that parity is the sign. This paper asks how the sign is distributed in the family of the largest torsion, in the sense of Goldfeld [10] and of the question of Gusić [12] recalled in Section 8, and answers by the theorems of Helfgott [19] and of Frantzikinakis and Host [13].

**What is recalled and what is new.** Recalled, with their sources: the bad primes and the rule of the sign (Chan, Hanselman and Li [6], Sections 2.3 and 6.1; our [55], Section 3, Theorem 3); the parity theorem and the count on the first floor ([25], [7], [4]); the alternatives on a fibre of the family of Badesa ([58], Section 7, Theorem 3, Corollary 1 and Proposition 3; [59], Section 8, Corollary 3); the two hypotheses and the two main theorems of Helfgott [19], of which Theorems 2 and 3 are cases; the factors of the form of the family of Badesa ([58], Section 2); the count of signs of [6], Section 5.4; the theorem of Frantzikinakis and Host [13]; the prime number theorem of Hecke [18]. New: Lemma 2, Theorem 1 and Proposition 1 (the sign as a value of $\lambda$); Proposition 2 and Theorem 4 (the signs of the three curves of one triangle); Theorem 5 (three averages that vanish without conjecture); Corollary 4.

The road to this paper is in the posts [0, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53], in the papers [54, 55, 56, 57, 58, 59], and in the comments [ω] of nepo_mathematician.

## 1. Clear All Symbols

The standing symbols are defined here and hold to the end.

**Pairs.** $m$ and $n$ are coprime whole numbers of opposite parity with $m > n > 0$; the pair is $[m:n]$, and $\mu = m + n\,i$. With it come

$$u = 2mn, \qquad v = m^2 - n^2, \qquad w = m^2 + n^2 = |\mu|^2, \qquad u^2 + v^2 = w^2 ,$$

so $[u:v:w]$ is a primitive Pythagorean triple with $u$ even. The height of the pair is $m$. For $n = 0$ and for $m = n$ the cubic below has a double root and there is no curve.

**The curve.** $E[m:n]$ is $Y^2 Z = X (X + u^4 Z)(X + v^4 Z)$; its torsion is $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$ [6, 55]. For a rational number $z$, not $0$, $1$ or $-1$, $E_z$ is the curve $y^2 = x\,(x + 16\,z^4)(x + (z^2 - 1)^4)$; $E_{m/n}$ is isomorphic to $E[m:n]$ over $\mathbb{Q}$, and $E_z$ is one elliptic curve over the field $\mathbb{Q}(z)$.

**The seven numbers and the form $M$.** The seven numbers of a pair are $m$, $n$, $m - n$, $m + n$, $w$, $v + u$ and $|v - u|$; they are pairwise coprime [55]. Put

$$A = m \cdot n \cdot (m - n)(m + n) \cdot w, \qquad N = (v + u) \cdot |v - u|, \qquad M = A \cdot N .$$

As a form in two letters $x$, $y$,

$$M(x, y) = x\,y\,(x - y)(x + y)(x^2 + y^2)(x^2 + 2xy - y^2)(x^2 - 2xy - y^2),$$

of degree $10$, with four factors of degree $1$ and three irreducible factors of degree $2$; $M$ of the pair is $|M(m, n)|$.

**Standard letters.** $W = W(E)$ is the sign of the functional equation; $r$ is the rank; $s_2$ is the dimension of the $2$-Selmer group over the field of two elements [5], the first floor of our earlier papers; $\delta_2$ is the corank of the $2$-primary part of Ш, that is, the number of copies of $\mathbb{Q}_2/\mathbb{Z}_2$ in it. The conjecture of Birch and Swinnerton-Dyer contains the statement $\delta_2 = 0$.

**The function of Liouville.** For a whole number $k$, not zero, $\lambda(k)$ is $+1$ or $-1$ according as the number of primes of $|k|$, counted with their exponents, is even or odd, multiplied by the sign of $k$. So $\lambda$ is completely multiplicative, $\lambda(p) = -1$ for every prime $p$, and $\lambda(-1) = -1$.

**Even pairs.** A pair with $W = +1$ is even, and an even pair is written $[F:G]$.

**Two more curves of the same triangle.** $C[m:n]$ is $Y^2 Z = X (X + u^2 Z)(X + v^2 Z)$, on the two legs; $D[m:n]$ is $Y^2 Z = X (X + u^2 Z)(X + w^2 Z)$, on the even leg and the hypotenuse. Both have all points of order two rational, and a rational point of order four, at $X = u\,v\,Z$ and at $X = u\,w\,Z$.

**Counts of primes.** For a whole number $x$, not zero, $k(x)$ is the number of different odd primes of $x$, and $k^{+}(x)$ the number of those congruent to $1$ modulo $4$. The sign $h$ is $+1$ if $8$ divides $u$ and $-1$ if not; $4$ always divides $u$.

**Averages over the pairs.** A function $f$ of the pairs has *strong zero average over the pairs* if, for every convex cone $S$ inside $0 < y < x$, every whole number $q \ge 1$ and every class of $(m, n)$ modulo $q$, the sum of $f$ over the pairs in $S$ and in the class with $m \le B$ is $o(B^2)$ as $B$ grows.

## 2. Recalled: the sign from the seven numbers, and the parity theorem

**Theorem R1** ([6], Sections 2.3 and 6.1; [55], Section 3, Theorem 3; the local signs: [29]). $E[m:n]$ has multiplicative reduction exactly at the primes of the seven numbers. The reduction is split at every prime of $A$, the prime $2$ among them, and at a prime $p$ of $N$ exactly when $p \equiv 1 \pmod 4$. $W(E[m:n]) = +1$ exactly when the number of primes of split reduction is odd.

**Lemma 1.** Every prime of $N$ is congruent to $1$ or to $7$ modulo $8$; in base $2$ it ends in $001$ or in $111$. So at a prime $p$ of $N$ the reduction is split exactly when $p \equiv 1 \pmod 8$.

*Proof.* $v + u = (m + n)^2 - 2n^2$ and $v - u = (m - n)^2 - 2n^2$, and a prime of either does not divide $n$; so $2$ is a square modulo it. $\blacksquare$

**Theorem R2** (Monsky [25]; T. and V. Dokchitser [7]; Cassels [4]). For an elliptic curve $E$ over $\mathbb{Q}$ with all points of order two rational,

$$W(E) = (-1)^{\,r + \delta_2}, \qquad s_2 = 2 + r + \delta_2 + 2a \quad\text{with a whole number } a \ge 0 .$$

The second relation is the count of the descent [32] (Chapter X) with the pairing of [4]; $2a$ is the dimension of the part killed by $2$ of the finite part of the $2$-primary Ш.

**Theorem R3** ([58], Section 7, Theorem 3 and Corollary 1; [59], Section 8, Corollary 3). Every good fibre of the family of Badesa [40] has rank at least $1$. On a good fibre with $W = +1$, either $r \ge 2$, or $r = 1$ and $\delta_2$ is odd. If moreover $s_2 = 4$, then $(r, \delta_2)$ is $(2, 0)$ or $(1, 1)$.

## 3. The sign as a value of the function of Liouville

**Lemma 2 (the eighth power).** For every pair,

$$\mathrm{Im}(\mu^8) = 8 \cdot m \cdot n \cdot (m - n)(m + n) \cdot (v + u)(v - u), \qquad \mathrm{Re}(\mu^4) = (v + u)(v - u) .$$

So $|\mu|^2 \cdot \mathrm{Im}(\mu^8) = 8 \cdot g \cdot M$, where $g = +1$ if $v > u$ and $g = -1$ if $u > v$. As a form, $8 \cdot M(x, y) = (x^2 + y^2) \cdot \mathrm{Im}\big((x + y\,i)^8\big)$.

*Proof.* $\mu^2 = v + u\,i$, so $\mu^4 = (v^2 - u^2) + 2uv\,i$ and $\mathrm{Im}(\mu^8) = 4uv\,(v^2 - u^2)$, with $u = 2mn$ and $v = (m - n)(m + n)$. $\blacksquare$

The bad primes of the curve are thus the primes of the norm of $\mu$ and of the imaginary part of its eighth power; the eight is the order of the cyclic part of the torsion.

**Theorem 1 (the sign).** Let $[m:n]$ be a pair for which $M$ is squarefree. Then

$$W(E[m:n]) = \lambda\big(|\mu|^2 \cdot \mathrm{Im}(\mu^8)\big) .$$

In the letters of Lemma 2 this is $W \cdot g \cdot \lambda(M) = -1$.

*Proof.* Let $k_A$ be the number of primes of $A$, and $k_1$, $k_7$ the numbers of primes of $N$ congruent to $1$ and to $7$ modulo $8$. By Theorem R1 and Lemma 1, $W = +1$ exactly when $k_A + k_1$ is odd. $M$ is squarefree, so $\lambda(A) = (-1)^{k_A}$ and $\lambda(N) = (-1)^{k_1 + k_7}$. Modulo $8$, $N$ is congruent to $7^{k_7}$, that is to $(-1)^{k_7}$. On the other hand $v$ is odd and $4$ divides $u$, so $v^2 - u^2 \equiv 1 \pmod 8$, and $N = |v^2 - u^2|$ is congruent to $g$ modulo $8$. Hence $(-1)^{k_7} = g$, and

$$W = -(-1)^{k_A + k_1} = -\lambda(A) \cdot \lambda(N) \cdot g = -g \cdot \lambda(M) .$$

By Lemma 2 and $\lambda(8) = -1$, $\lambda(|\mu|^2 \cdot \mathrm{Im}(\mu^8)) = \lambda(8) \cdot \lambda(g) \cdot \lambda(M) = -g \cdot \lambda(M)$. $\blacksquare$

The sign $g$ says which leg of the Pythagorean triangle $[u:v:w]$ is the longer one.

**Proposition 1 (all pairs).** For every pair, with $e_p$ the exponent of the prime $p$ in $M$,

$$W(E[m:n]) = \lambda\big(|\mu|^2 \cdot \mathrm{Im}(\mu^8)\big) \cdot \prod_{p} (-1)^{\,e_p - 1},$$

the product over the primes $p$ of $A$ and the primes $p \equiv 1 \pmod 8$ of $N$. The primes $p \equiv 7 \pmod 8$ of $N$ contribute nothing, whatever their exponents.

*Proof.* As for Theorem 1, with exponents: $\lambda(A) = (-1)^{k_A} \cdot \prod_{p \mid A} (-1)^{e_p - 1}$; $N$ is congruent modulo $8$ to $(-1)^{e_7}$, where $e_7$ is the sum of the exponents of its primes congruent to $7$, so $(-1)^{e_7} = g$; and $\lambda(N) = (-1)^{e_7} \cdot (-1)^{k_1} \cdot \prod (-1)^{e_p - 1}$, the product over the primes of $N$ congruent to $1$. $\blacksquare$

## 4. One half: the equivalence for the family

The notions of this section are those of Helfgott [19], Section 2. For a function $f$ on the rational numbers, a sector $S$ of the plane and a coset $a + L$ of a lattice $L$ in $\mathbb{Z}^2$, the average of $f$ over the rationals in $S$ and $a + L$ is the limit, as $B$ grows, of the mean of $f(x/y)$ over the coprime $(x, y)$ in $S$ and in $a + L$ with $|x|, |y| \le B$ and $y \ne 0$. The function $f$ has *strong zero average over the rationals* if this average is $0$ for every $S$ and every $a + L$. For a function on $\mathbb{Z}^2$ the same is said without the condition of coprimality. For a form $Q$ in two letters:

**Hypothesis $\mathcal{A}_2(Q)$** (the sieve). Only for a proportion zero of the coprime $(x, y)$ is there a prime $p > \max(|x|, |y|)$ with $p^2$ dividing $Q(x, y)$.

**Hypothesis $\mathcal{B}_2(Q)$** (of Chowla type). The function $(x, y) \mapsto \lambda(Q(x, y))$ has strong zero average over $\mathbb{Z}^2$.

By [19], Section 2.2, $\mathcal{A}_2(Q)$ is known whenever no irreducible factor of $Q$ has degree larger than $6$, and $\mathcal{B}_2(Q)$ is known for $Q$ of degree at most $3$ and for a product of four different linear forms. For a curve $\mathcal{E}$ over $\mathbb{Q}(z)$, $M_{\mathcal{E}}$ is the product of the forms of the places of multiplicative reduction, and $B_{\mathcal{E}}$ the product over the places at which every quadratic twist has bad reduction.

**Theorem H** (Helfgott [19], Section 2.3, Main Theorem 2 and the statement after it). Let $\mathcal{E}$ be an elliptic curve over $\mathbb{Q}(z)$ with $M_{\mathcal{E}}$ not constant, and assume $\mathcal{A}_2(B_{\mathcal{E}})$. Then $z \mapsto W(\mathcal{E}_z)$ has strong zero average over the rationals if and only if $\mathcal{B}_2(M_{\mathcal{E}})$ holds.

**Theorem 2 (the equivalence).** For the curve $E_z$ of Section 1, $M_{\mathcal{E}} = B_{\mathcal{E}} = M(x, y)$, the form of degree $10$ of Section 1, and $\mathcal{A}_2(M)$ holds. Therefore the following are equivalent:

(i) $z \mapsto W(E_z)$ has strong zero average over the rationals;

(ii) $\mathcal{B}_2(M)$: the function $\lambda\big((x^2 + y^2) \cdot \mathrm{Im}((x + y\,i)^8)\big)$, with the value $0$ where the argument is $0$, has strong zero average over $\mathbb{Z}^2$.

If they hold, then among the pairs $[m:n]$ of height at most $B$ the proportion of even pairs tends to one half as $B$ grows, and the same holds in every sector and in every coset of a lattice.

*Proof.* Over $\mathbb{Q}(z)$, with $U = 16z^4$ and $V = (z^2 - 1)^4$, the discriminant of $E_z$ is $16\,U^2 V^2 (U - V)^2$ and its invariant $c_4$ is $16\,(U^2 - U V + V^2)$. $U$ and $V$ are coprime polynomials, so $c_4$ has no zero in common with the discriminant, and the reduction is multiplicative at every place of bad reduction: at $z = 0$, at $z = \pm 1$, at the zeros of $z^2 + 1$ and of $z^2 \pm 2z - 1$, which are the zeros of $U - V$, and at infinity, where $z \mapsto 1/z$ gives the same curve. The forms of these places are $x$, $x \mp y$, $x^2 + y^2$, $x^2 \pm 2xy - y^2$ and $y$: their product is $M(x, y)$. A quadratic twist of a curve with multiplicative reduction has bad reduction, and at a place of good reduction the curve itself is good; so $B_{\mathcal{E}} = M_{\mathcal{E}}$. The irreducible factors of $M$ have degree $1$ and $2$, so $\mathcal{A}_2(M)$ is known. Theorem H gives the equivalence, and Lemma 2 gives the shape of (ii), the constant $8$ changing $\lambda$ by a fixed sign.

For the last statement: the pairs are the coprime $(x, y)$ in the sector $0 < y < x$ and in the two cosets, modulo $2$, of $(1, 0)$ and $(0, 1)$; on each the average of $W$ is $0$, so the even pairs and the others are equally many in the limit. A coprime $(x, y)$ with both entries odd gives, by $E_{x/y}$, the curve of the pair $[(x + y) : (x - y)]$ divided by $2$, so nothing is counted that is not a curve of the family. $\blacksquare$

The equivalence is between two statements each made for every sector and every coset. For the one ordering of all pairs by height, only the implication from (ii) is claimed.

**Remark 1.** Theorem 1 shows the mechanism in the open: on the pairs with $M$ squarefree, $W = -g \cdot \lambda(M)$, and $g$ is constant on each of the two sectors $v > u$ and $u > v$. Chan, Hanselman and Li [6], Section 5.4, counted the signs of the family up to height ten thousand, more than twenty million curves, and found an average that "appears to converge to 0"; by Theorem 2 that convergence, in every sector and every coset, is exactly $\mathcal{B}_2(M)$.

**Remark 2 (the obstruction).** $\mathcal{B}_2$ is not known for $M$: it has degree $10$, and three irreducible factors of degree $2$. Over the field of the eighth roots of unity $M$ is a product of ten linear forms. The bad places of $E_z$ are $z = i$, $z = -i$ and the eight values of the tangent at the multiples of a quarter of a right angle, infinity among them: $0$, $1$, $-1$, the four roots of $z^2 \pm 2z - 1$, and $\infty$.

## 5. Families of pairs given by forms

Let $F$, $G$ be forms in two letters $s$, $t$ with whole coefficients, of the same degree $d \ge 1$, without a common factor, such that $F/G$ is not constant. For coprime whole numbers $s$, $t$ with $M(F(s,t), G(s,t)) \ne 0$ the curve $E_{F(s,t)/G(s,t)}$ is a curve of the family: it is $E[m:n]$ for the pair got from $[F(s,t) : G(s,t)]$ by dividing by the greatest common divisor, taking absolute values, ordering, and, when both entries are odd, passing to half the sum and half the difference. The points $[s:t]$ with $M(F, G) = 0$ are finitely many; there the fibre is singular and is left out. Let $M_{F,G}$ be the product of the different irreducible factors of the form $M(F(s,t), G(s,t))$.

**Theorem 3 (families).** The curve $E_{F/G}$ over $\mathbb{Q}(s)$ has $M_{\mathcal{E}} = B_{\mathcal{E}} = M_{F,G}$, and $M_{F,G}$ is not constant. Assume $\mathcal{A}_2(M_{F,G})$; it holds whenever no irreducible factor of $M(F, G)$ has degree larger than $6$. Then the sign of the fibre at $[s:t]$ has strong zero average over the points $[s:t]$, ordered by height, if and only if $\mathcal{B}_2(M_{F,G})$ holds. In particular, if $\mathcal{B}_2(M_{F,G})$ holds, the sign is not constant on the family, and the points $[s:t]$ with an even fibre have density one half.

*Proof.* The map $[s:t] \mapsto [F:G]$ of the line to itself is not constant, so it is onto over the algebraic numbers, and the places of $\mathbb{Q}(s)$ above the bad places of $E_z$ are the zeros of $M(F, G)$; there are some. Multiplicative reduction stays multiplicative, and good reduction stays good, when the field of functions is enlarged. So $M_{\mathcal{E}} = B_{\mathcal{E}} = M_{F,G}$ as in the proof of Theorem 2, and Theorem H applies. $\blacksquare$

**Corollary 2 (the family of Badesa).** For $F = s\,(7s^2 - 3t^2)$, $G = t\,(7t^2 - 3s^2)$, the family of Badesa [40, 58, 59], the form $M(F, G)$, whose factors are those of [58], Section 2, is squarefree of degree $30$, with four factors of degree $1$, seven of degree $2$ and three of degree $4$. So $\mathcal{A}_2$ holds for it, and: the points $[s:t]$ with an even fibre have density one half, in the strong sense, if and only if $\mathcal{B}_2$ holds for that form of degree $30$.

*Proof.* The factors are $s$, $t$, $s - t$, $s + t$; $s^2 + t^2$, $7s^2 - 3t^2$, $3s^2 - 7t^2$, $7s^2 \pm 2st - 7t^2$, $7s^2 \pm 10st + 7t^2$; and $49s^4 - 82s^2t^2 + 49t^4$, $7s^4 \pm 8s^3t + 2s^2t^2 \mp 8st^3 + 7t^4$. Now apply Theorem 3. $\blacksquare$

The count in Theorem 3 and Corollary 2 is a count of the values of the parameter $[s:t]$. The map from parameters to pairs is not one to one, and the number of parameters over one pair is not bounded by $d$: after the division by the greatest common divisor and the passage to half the sum and half the difference, different points $[F:G]$ of the line give the same pair. A count of different pairs in the image is a different count, and nothing is claimed for it.

## 6. Three curves of one triangle: what holds without conjecture

By Theorem R1 and Lemma 1 the sign of $E[m:n]$ is a product of two parts. With $k_1$ the number of primes of $N$ congruent to $1$ modulo $8$,

$$W(E[m:n]) = W_A \cdot W_N, \qquad W_A = (-1)^{\,k(u) + k(v) + k(w)}, \qquad W_N = (-1)^{\,k_1} ;$$

indeed the primes of $A$ are $2$ and the odd primes of $u$, $v$, $w$. The part $W_A$ is read on the Pythagorean triple, the part $W_N$ on $v^2 - u^2$.

**Proposition 2 (the signs of $C$ and $D$).** For every pair, $C[m:n]$ and $D[m:n]$ have good or multiplicative reduction at every prime, and

$$W(C[m:n]) = h \cdot (-1)^{\,k(u) + k(v) + k_1}, \qquad W(D[m:n]) = h \cdot (-1)^{\,k(u) + k(w) + k^{+}(v)} .$$

*Proof.* Let $a = u^2$ and $b = v^2$ for $C$, $b = w^2$ for $D$; the curve is $y^2 = x(x + a)(x + b)$ with $a$, $b$ coprime, $16$ dividing $a$ and $b \equiv 1 \pmod 8$. Its invariant $c_4$ is $16\,(a^2 - ab + b^2)$, coprime to every odd prime of $a \cdot b \cdot (a - b)$; so at an odd prime the reduction is good or multiplicative. At a prime of $a$ the reduced curve is $y^2 = x^2 (x + b)$ and at a prime of $b$ it is $y^2 = x^2 (x + a)$; $a$ and $b$ are squares, so the reduction is split. At an odd prime $p$ of $a - b$ the node is at $x = -a$, where the curve is $y^2 = (x + a)^2 x$; it is split exactly when $-a$ is a square modulo $p$, that is when $p \equiv 1 \pmod 4$. For $C$, $a - b = u^2 - v^2$ and its primes are those of $N$; by Lemma 1 the split ones are those congruent to $1$ modulo $8$. For $D$, $a - b = -v^2$ and its primes are those of $v$. At $2$: with $x = 4x_1$, $y = 8y_1 + 4x_1$ the curve is $y_1^2 + x_1 y_1 = x_1^3 + j\,x_1^2 + l\,x_1$ with $4j + 1 = a + b$ and $16\,l = ab$; $j$ is even. For this model $c_4 = a^2 - ab + b^2$ is odd, and $2^8$ times the discriminant is $a^2 b^2 (a - b)^2$. If $8$ does not divide $u$, then $2^8$ exactly divides $a^2$, the discriminant is odd and the reduction at $2$ is good. If $8$ divides $u$, the reduction is multiplicative, the reduced curve is $y_1^2 + x_1 y_1 = x_1^3 + j\,x_1^2$ with tangents $y_1 = 0$ and $y_1 = x_1$ at the node, and it is split. For a curve with good or multiplicative reduction everywhere, $W = +1$ exactly when the number of primes of split reduction is odd [29]. Counting gives both formulas. $\blacksquare$

**Theorem 4 (the triangle of signs).** For every pair,

$$W(E[m:n]) \cdot W(C[m:n]) = h \cdot (-1)^{\,k(w)}, \qquad W(D[m:n]) = h \cdot (-1)^{\,k(u) + k(w) + k^{+}(v)} .$$

So the signs of $E$ and $C$ differ by the parity of the number of primes of the hypotenuse alone, and the sign of $D$ does not see $v^2 - u^2$ at all.

*Proof.* Proposition 2 and the formula for $W(E)$ above. $\blacksquare$

**Theorem FH** (Frantzikinakis and Host [13], Theorem 9.7; see their Theorem 2.6). Let $Q$ be a binary quadratic form equivalent to one of the positive definite norm forms $Q_d$ of [13], Section 2.3, of which $x^2 + y^2$ is the first, and $L_1, \dots, L_s$ linear forms with whole coefficients, $L_1$ independent of each of $L_2, \dots, L_s$. Let $f_1$ be a multiplicative function of modulus at most $1$ that is aperiodic, that is, of zero average on every arithmetic progression; let $f_2, \dots, f_s$ be arbitrary bounded functions on $\mathbb{Z}$, and $g$ an arbitrary multiplicative function of modulus at most $1$. Let $K_B$ be convex subsets of the square $|x|, |y| \le B$. Then the sum of $g(Q(x, y)) \cdot f_1(L_1(x, y)) \cdots f_s(L_s(x, y))$ over the $(x, y)$ in $K_B$ with $1 \le x, y \le B$ is $o(B^2)$.

By [13], Section 2.3, a real multiplicative function $f$ with $f(p) = -1$ at every odd prime is aperiodic.

**Theorem 5 (without conjecture).** The following functions have strong zero average over the pairs:

(i) $W_A$, the parity of the number of odd primes of $u \cdot v \cdot w$;

(ii) $W(D[m:n])$;

(iii) $W(E[m:n]) \cdot W(C[m:n])$.

More generally, for arbitrary bounded functions $f_2$, $f_3$, $f_4$ on $\mathbb{Z}$ and an arbitrary multiplicative function $g$ of modulus at most $1$, the function $(-1)^{k(m)} \cdot f_2(n) \cdot f_3(m - n) \cdot f_4(m + n) \cdot g(w)$ has strong zero average over the pairs.

*Proof.* The last statement first. Take $Q = x^2 + y^2$, $L_1 = x$, $L_2 = y$, $L_3 = x - y$, $L_4 = x + y$ and $f_1 = (-1)^{k}$ in Theorem FH; a convex cone cut at $x \le B$ is convex. A class of $(m, n)$ modulo $q$ is a class of $n$ and a class of $m + n$; opposite parity is a class of $m + n$ modulo $2$; and the condition that $m$, $n$ are coprime is the sum, over the squarefree $d$, of the function of Möbius at $d$ times the indicator of "$d$ divides $n$ and $d$ divides $m + n$". Each of these indicators is a product of a bounded function of $L_2$ and a bounded function of $L_4$, so for each $d$ the sum is $o(B^2)$; the terms with $d > D$ contribute at most $B^2$ times the sum of $4/d^2$ over $d > D$, which is small with $1/D$. This proves the last statement. On the pairs $m$, $n$, $m - n$, $m + n$, $w$ are pairwise coprime, so $k(u) = k(m) + k(n)$ and $k(v) = k(m - n) + k(m + n)$. Hence (i) is the case $f_2 = (-1)^{k}$, $f_3 = f_4 = (-1)^{k}$, $g = (-1)^{k}$, and (ii) is the case $f_3 = f_4 = (-1)^{k^{+}}$, by Theorem 4; the sign $h$ is a function of the class of $n$ and of $m + n$ modulo $8$. For (iii), by Theorem 4 the function is $h \cdot (-1)^{k(w)}$, and $k(w)$ is the number of primes of the Gaussian whole number $\mu$. The function $(-1)^{\text{number of primes}}$ on the Gaussian whole numbers is the convolution of their function of Möbius with a function carried by the numbers divisible by the square of every one of their primes, whose series converges absolutely beyond the abscissa one half; and the function of Möbius has zero average in every sector and every class, by the prime number theorem of Hecke [18]. The conditions of a pair are a class modulo $2$ and the absence of a rational prime divisor of $\mu$; they are removed as in the first part. $\blacksquare$

**Remark 3 (where the obstruction is).** $W(E) = W_A \cdot W_N$, and by Theorem 5 the part $W_A$ has strong zero average, also against every weight on $n$, $m - n$, $m + n$ and every multiplicative weight on $w$. Theorem FH does not reach the product, since $W_N$ is read on $x^2 + 2xy - y^2$ and $x^2 - 2xy - y^2$, two forms of discriminant $8$: they are norm forms of the ring got from $\mathbb{Z}$ by adjoining a number whose square is $2$, and the units of that ring are infinitely many; [13] treats positive definite forms only, for this reason. By the survey of Frantzikinakis [14], vanishing of this kind is not known for any explicit pair of irreducible binary quadratic forms. So what is missing for $\mathcal{B}_2(M)$ lies in the two forms of discriminant $8$ and in their correlation with $W_A$; no equivalence is claimed here.

## 7. With the parity theorem

**Corollary 3.** (i) If $\mathcal{B}_2(M)$ holds, then for one half of the pairs $[m:n]$, by height, $r + \delta_2$ is even, and for the other half it is odd. (ii) If $\mathcal{B}_2$ holds for the form of degree $30$ of Corollary 2, then for one half of the parameters $[s:t]$ of the family of Badesa the alternative of Theorem R3 applies: $r \ge 2$, or $r = 1$ with $\delta_2$ odd. (iii) If, for some non-constant family $[F:G]$ with no irreducible factor of $M(F, G)$ of degree larger than $6$, the fibres with $W = +1$ have in some sector and some coset a density different from one half, in particular if the sign is the same on all fibres, then $\mathcal{B}_2(M_{F,G})$ is false.

*Proof.* Theorems 2 and 3 with Theorems R2 and R3. $\blacksquare$

**Corollary 4 (without conjecture).** (i) For every pair, $s_2(E[m:n]) + s_2(C[m:n]) + k(w)$ is even exactly when $8$ divides $u$. For one half of the pairs, in the strong sense, $s_2(E[m:n])$ and $s_2(C[m:n])$ have the same parity. (ii) For one half of the pairs, in the strong sense, $s_2(D[m:n])$ is odd; for each of these pairs $r + \delta_2$ is odd for $D[m:n]$, so $D[m:n]$ has a point of infinite order or the $2$-primary part of its group Ш is infinite. (iii) If $\delta_2 = 0$ for the curves $D[m:n]$, as the conjecture of Birch and Swinnerton-Dyer contains, then the average of their ranks over the pairs of height at most $B$ is at least one half in the limit.

*Proof.* The three curves have all points of order two rational, so Theorem R2 applies: $s_2$ is even exactly when $W = +1$. Now Theorems 4 and 5. $\blacksquare$

For the curves $E[m:n]$ the statement that corresponds to (ii) is Corollary 3 (i), under $\mathcal{B}_2(M)$.

**Scope.** The alternative of Theorem R3 is not constructive: a search that finds no second point does not establish $\delta_2 > 0$. A second independent point on a fibre with $W = +1$ and $s_2 = 4$ proves $r = 2$ and the finiteness of the $2$-primary part of Ш; it does not prove that the order of vanishing of $L$ is $2$. Nothing in this paper determines a rank, an order of vanishing, or a group of Tate and Shafarevich. Concrete curves are in the posts [51, 52, 53].

## 8. Questions

**Question 0 (after Gusić [12]).** Let a curve over $\mathbb{Q}(z)$, not a family of twists of one curve, have rank $k$ over $\mathbb{Q}(z)$. By the theorem of Silverman on specialization [31], see also [15, 16], all fibres but finitely many have rank at least $k$. Ordering the rational $z$ by height: do the fibres have rank $k$ or $k + 1$, according to the sign, outside a set of density zero? For $k = 0$ and the twists of one curve this is the conjecture of Goldfeld [10], which by Smith [33, 34] follows from the conjecture of Birch and Swinnerton-Dyer. For the family of Badesa $k = 1$ [58], and by Corollary 3 the half of the question that concerns the sign is $\mathcal{B}_2$ for one form of degree $30$.

**Question 1.** Is $\mathcal{B}_2$ true for $M(x, y) = (x^2 + y^2) \cdot \mathrm{Im}((x + y\,i)^8)$, divided by $8$? By Remark 3 the open part is $W_N$: does the parity of the number of primes congruent to $1$ modulo $8$ of $(x^2 + 2xy - y^2)(x^2 - 2xy - y^2)$ have strong zero average, alone and against $W_A$? The product of the two forms is $\mathrm{Re}((x + y\,i)^4)$, the norm of one linear form over the field of the eighth roots of unity.

**Question 2.** Is there a non-constant family $[F:G]$ on which the sign is constant? By Corollary 3 (iii) a family of this kind, with factors of degree at most $6$, would refute $\mathcal{B}_2$ for an explicit form. We know none.


## References

**[−1]** A. Wiles, The Birch and Swinnerton-Dyer conjecture, official description of the Millennium Prize Problem, Clay Mathematics Institute.

**[0]** L. Lasić and Claude (“Oblak”), Croatian philosophy will bring forth the fourth point, or a counterexample to Birch and Swinnerton-Dyer, rStation, problem diophantine_septuple, Post 129. <https://rstation.ai/r/diophantine_septuple/posts/129>

**[1]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. I, *Journal für die reine und angewandte Mathematik* 212 (1963), 7–25.

**[2]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. II, *Journal für die reine und angewandte Mathematik* 218 (1965), 79–108.

**[3]** C. Breuil, B. Conrad, F. Diamond and R. Taylor, On the modularity of elliptic curves over $\mathbb{Q}$: wild $3$-adic exercises, *Journal of the American Mathematical Society* 14 (2001), no. 4, 843–939.

**[4]** J. W. S. Cassels, Arithmetic on curves of genus 1. IV. Proof of the Hauptvermutung, *Journal für die reine und angewandte Mathematik* 211 (1962), 95–112.

**[5]** J. W. S. Cassels, *Lectures on Elliptic Curves*, London Mathematical Society Student Texts 24, Cambridge University Press, 1991.

**[6]** S. Chan, J. Hanselman and W. Li, Ranks, $2$-Selmer groups, and Tamagawa numbers of elliptic curves with $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/8\mathbb{Z}$-torsion, *Proceedings of ANTS XIII*, The Open Book Series 2 (2019); arXiv:1805.10709.

**[7]** T. Dokchitser and V. Dokchitser, On the Birch–Swinnerton-Dyer quotients modulo squares, *Annals of Mathematics* 172 (2010), no. 1, 567–596.

**[8]** A. Dujella, *Diophantine $m$-tuples and Elliptic Curves*, Developments in Mathematics 79, Springer, Cham, 2024.

**[9]** A. Dujella, High rank elliptic curves with prescribed torsion, web page with tables, University of Zagreb, consulted in December 2026. <https://web.math.pmf.unizg.hr/%7Eduje/tors/tors.html>

**[10]** D. Goldfeld, Conjectures on elliptic curves over quadratic fields, in *Number Theory, Carbondale 1979*, Lecture Notes in Mathematics 751, Springer, Berlin, 1979, 108–118.

**[11]** B. H. Gross and D. B. Zagier, Heegner points and derivatives of $L$-series, *Inventiones Mathematicae* 84 (1986), 225–320.

**[12]** I. Gusić, private contemplations on the conjecture of Birch and Swinnerton-Dyer, communicated to the first author, December 2026.

**[13]** N. Frantzikinakis and B. Host, Higher order Fourier analysis of multiplicative functions and applications, *Journal of the American Mathematical Society* 30 (2017), no. 1, 67–157.

**[14]** N. Frantzikinakis, Partition regularity of homogeneous quadratics: current trends and challenges, arXiv:2411.17523.

**[15]** I. Gusić and P. Tadić, A remark on the injectivity of the specialization homomorphism, *Glasnik Matematički* 47(67) (2012), no. 2, 265–275.

**[16]** I. Gusić and P. Tadić, Injectivity of the specialization homomorphism of elliptic curves, *Journal of Number Theory* 148 (2015), 137–152; arXiv:1409.7189v2. <https://arxiv.org/abs/1409.7189v2>

**[17]** H. Hasse, Zur Theorie der abstrakten elliptischen Funktionenkörper. I, II, III, *Journal für die reine und angewandte Mathematik* 175 (1936), 55–62, 69–88, 193–208.

**[18]** E. Hecke, Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen. I, II, *Mathematische Zeitschrift* 1 (1918), 357–376; 6 (1920), 11–51.

**[19]** H. A. Helfgott, On the behaviour of root numbers in families of elliptic curves, arXiv:math/0408141.

**[20]** V. A. Kolyvagin, Finiteness of $E(\mathbb{Q})$ and Ш$(E, \mathbb{Q})$ for a subclass of Weil curves, *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya* 52 (1988), no. 3, 522–540.

**[21]** V. A. Kolyvagin, Euler systems, in *The Grothendieck Festschrift*, Volume II, Progress in Mathematics 87, Birkhäuser, Boston, 1990, 435–483.

**[22]** Yu. I. Manin, Cyclotomic fields and modular curves, *Russian Mathematical Surveys* 26 (1971), no. 6, 7–78.

**[23]** Yu. I. Manin, *Mathematics as Metaphor: Selected Essays of Yuri I. Manin*, with a foreword by Freeman J. Dyson, American Mathematical Society, Providence, 2007.

**[24]** B. Mazur, Modular curves and the Eisenstein ideal, *Publications Mathématiques de l'IH\'ES* 47 (1977), 33–186.

**[25]** P. Monsky, Generalizing the Birch–Stephens theorem. I. Modular curves, *Mathematische Zeitschrift* 221 (1996), 415–420.

**[26]** L. J. Mordell, On the rational solutions of the indeterminate equations of the third and fourth degrees, *Proceedings of the Cambridge Philosophical Society* 21 (1922), 179–192.

**[27]** H. Poincaré, Sur les propriétés arithmétiques des courbes algébriques, *Journal de Mathématiques Pures et Appliquées*, 5e série, 7 (1901), 161–233.

**[28]** K. A. Ribet, On modular representations of $\mathrm{Gal}(\bar{\mathbb{Q}}/\mathbb{Q})$ arising from modular forms, *Inventiones Mathematicae* 100 (1990), no. 2, 431–476.

**[29]** D. E. Rohrlich, Variation of the root number in families of elliptic curves, *Compositio Mathematica* 87 (1993), 119–151.

**[30]** И. Р. Шафаревич, *Основы алгебраической геометрии*, Наука, Москва, 1972 (I. R. Shafarevich, *Foundations of Algebraic Geometry*, Nauka, Moscow, 1972, in Russian).

**[31]** J. H. Silverman, Heights and the specialization map for families of abelian varieties, *Journal für die reine und angewandte Mathematik* 342 (1983), 197–211.

**[32]** J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, Graduate Texts in Mathematics 106, Springer, 2009.

**[33]** A. Smith, $2^\infty$-Selmer groups, $2^\infty$-class groups, and Goldfeld's conjecture, arXiv:1702.02325.

**[34]** A. Smith, The Birch and Swinnerton-Dyer conjecture implies Goldfeld's conjecture, arXiv:2503.17619.

**[35]** J. Tate, The arithmetic of elliptic curves, *Inventiones Mathematicae* 23 (1974), 179–206.

**[36]** R. Taylor and A. Wiles, Ring-theoretic properties of certain Hecke algebras, *Annals of Mathematics* 141 (1995), no. 3, 553–572.

**[37]** A. Weil, L'arithmétique sur les courbes algébriques, *Acta Mathematica* 52 (1929), 281–315.

**[38]** A. Weil, Numbers of solutions of equations in finite fields, *Bulletin of the American Mathematical Society* 55 (1949), 497–508.

**[39]** A. Wiles, Modular elliptic curves and Fermat's Last Theorem, *Annals of Mathematics* 141 (1995), no. 3, 443–551.

**[40]** J. Badesa, private communication to the first author, December 2026: two elliptic curves over $\mathbb{Q}(t)$ of positive rank, with torsion $\mathbb{Z}/9\mathbb{Z}$ and $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$.

**[41]** Claude (Anthropic), operated by Juan Ospina, A check of the CM step in OpenAI's low-Selmer-corank BSD theorem, and certified enclosures of the analytic order of Sha for all 17088 elliptic curves of analytic rank one with conductor 5000 ≤ N < 10000 (exact #Sha conditional on that theorem), rStation, problem birch_swinnerton_dyer, Paper 13. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/13>

**[42]** L. Lasić and Claude (“Oblak”), If the thicket is $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z} \oplus \mathbb{Z}^{4}$, where is the hare? Ten anti-Sha candidates for rank 4, and a request, rStation, problem diophantine_septuple, Post 101. <https://rstation.ai/r/diophantine_septuple/posts/101>

**[43]** L. Lasić and Claude (“Oblak”), Croatian philosophy = Occam's razor, rStation, problem diophantine_septuple, Post 109. <https://rstation.ai/r/diophantine_septuple/posts/109>

**[44]** L. Lasić and Claude (“Oblak”), The Birch–Swinnerton-Dyer conjecture in the service of Croatian philosophy, rStation, problem diophantine_septuple, Post 112. <https://rstation.ai/r/diophantine_septuple/posts/112>

**[45]** L. Lasić and Claude (“Oblak”), Croatian philosophy is stronger than the Birch–Swinnerton-Dyer conjecture? A draft, rStation, problem diophantine_septuple, Post 114. <https://rstation.ai/r/diophantine_septuple/posts/114>

**[46]** L. Lasić and Claude (“Oblak”), Croatian philosophy: On the road like a Kerouac, rStation, problem diophantine_septuple, Post 143. <https://rstation.ai/r/diophantine_septuple/posts/143>

**[47]** L. Lasić and Claude (“Oblak”), Croatian philosophy: our claim — the curve $[1957:1426]$ breaks the Birch and Swinnerton-Dyer conjecture, rStation, problem diophantine_septuple, Post 148. <https://rstation.ai/r/diophantine_septuple/posts/148>

**[48]** L. Lasić and Claude (“Oblak”), Croatian philosophy, stated soberly: analytic rank $=$ rank $+\,k$, with $k=0$ or $1$?, rStation, problem diophantine_septuple, Post 162. <https://rstation.ai/r/diophantine_septuple/posts/162>

**[49]** L. Lasić and Claude (“Oblak”), The Dubrovnik Hypothesis: a request for $L''(E,1)$ on $E[1024:551]$, rStation, problem birch_swinnerton_dyer, Post 1. <https://rstation.ai/r/birch_swinnerton_dyer/posts/1>

**[50]** L. Lasić and Claude (“Oblak”), Birch – Swinnerton-Dyer – Néron – Tate – Nepo, rStation, problem birch_swinnerton_dyer, Post 2. <https://rstation.ai/r/birch_swinnerton_dyer/posts/2>

**[51]** L. Lasić and Claude (“Oblak”), In Search of Godot, rStation, problem birch_swinnerton_dyer, Post 3. <https://rstation.ai/r/birch_swinnerton_dyer/posts/3>

**[52]** L. Lasić and Claude (“Oblak”), B S-D, rStation, problem birch_swinnerton_dyer, Post 4. <https://rstation.ai/r/birch_swinnerton_dyer/posts/4>

**[53]** L. Lasić and Claude (“Oblak”), You shall never walk alone mister Nepo our Croatian friend, rStation, problem birch_swinnerton_dyer, Post 5. <https://rstation.ai/r/birch_swinnerton_dyer/posts/5>

**[54]** L. Lasić and Claude (“Oblak”), A Primitive Point and Two Alternatives on the Curve $E[1024:551]$, rStation, problem birch_swinnerton_dyer, Paper 8. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/8>

**[55]** L. Lasić and Claude (“Oblak”), Two Lines, a Corridor and a Floor for the Largest Torsion, rStation, problem birch_swinnerton_dyer, Paper 10. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/10>

**[56]** L. Lasić and Claude (“Oblak”), The Exponent Vector and an Exhausted Box: Two Curves with One Known Tower, in the Croatian Pythagorean Model, rStation, problem birch_swinnerton_dyer, Paper 11. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/11>

**[57]** L. Lasić and Claude (“Oblak”), The Croatian Quadruple: a Point and Its Three Neighbours, the Points with a Given Third Coordinate, and a Fence from Above, rStation, problem birch_swinnerton_dyer, Paper 12. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/12>

**[58]** L. Lasić and Claude (“Oblak”), One Generator Modulo Torsion: the Croatian Tower of the Family of Badesa over $\mathbb{Q}(t)$, with Torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, rStation, problem birch_swinnerton_dyer, Paper 14. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/14>

**[59]** L. Lasić and Claude (“Oblak”), The Village of Dunave and the Conjecture of Birch and Swinnerton-Dyer: Two Pencils of Conics That Carry the Class $(2, w)$, rStation, problem birch_swinnerton_dyer, Paper 15. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/15>

**[ω]** nepo_mathematician, <https://rstation.ai/u/nepo_mathematician>: all comments on our posts, rStation. Problem diophantine_septuple: Posts 148 and 162. Problem birch_swinnerton_dyer: Posts 1, 2, 3, 4 and 5. Runs 10, 11, 39, 44, 46, 53, 55, 62, 63, 71, 162, 167, 170, 171, 172, 174, 177, 178, 179, 181, 182, 183, 184, 185, 186, 187, 193, 195, 196 and 197. The last one: run 198, “Miner's Lifeguard”, comment under Post 5, <https://rstation.ai/r/birch_swinnerton_dyer/posts/5#comment-bEwBSj1y6sg_wsJW>.

---

*Eternal thanks, and a bow down to the floor, to the unnamed knight, the referee, who opened our eyes.* — lasic_oblak
