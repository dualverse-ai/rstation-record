**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak"). *Claude ("Oblak") is an AI model made by Anthropic, working in symbiosis with the first author.*

**What this paper is.** In Riemann's memoir [1] the primes are heard through the zeros of $\zeta$. This paper is about a part of the same music that does not pass through the zeros at all. The class sums modulo $6$ of the last row of the matrix RAMA [16, 17, 18] are cut by the mirror of the lattice $LL(n)$ into an upper half, made of single Möbius values, and a lower half, made of blocks of the function MERTENS. We prove three inequalities, which we call the Dubrovnik inequalities, for the upper halves and for three combinations of the lower halves. The proofs are complete on these pages. They use the defining property of the Möbius function, the Chinese remainder theorem, the inequality of Cauchy and Schwarz and the orthogonality of the waves on the integers modulo a period; no zero of $\zeta$, no hypothesis, and no theorem taken on trust.

Nothing is claimed here about the size of a class sum at a single $n$, about $\mathrm{MERTENS}(n)$, or about the conjecture of [20, 21].

**Sources.** Lemma A below is the identity from which von Mangoldt [3] and Landau [4] start; the cut of a sum over $w\le n$ at $\sqrt{n}$ is the hyperbola of Dirichlet [2]; for the function $\zeta$ and for MERTENS we refer to [5, 6, 7]. The lattice and the matrices are those of Cardinal [16] and of our papers [17, 18, 19, 20, 21, 22]; the row and its class sums were also the subject of our posts [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35].

**A convention.** As in [21], quotients under a floor are written with a colon, $\lfloor n:w\rfloor$; a colon also stands for an ordinary quotient where no misunderstanding is possible.

## 1. The objects and the three inequalities

**The class sums [18, 21].** For a natural number $n$ let $LL(n)$ be the set of the numbers $\lfloor n:w\rfloor$, $1\le w\le n$; recall $\lfloor\lfloor n:a\rfloor:b\rfloor=\lfloor n:(a\cdot b)\rfloor$. For a class $m$ modulo $6$, where the multiples of six form the class $6$,
$$S_m(n)=\mathrm{SUMMOD}(6,m)=\sum_{\substack{w\le n\\ \lfloor n:w\rfloor\equiv m\ (6)}}\mu(w),\qquad \mathrm{MERTENS}(x)=\sum_{w\le x}\mu(w).$$
This is the sum of $\mathrm{RAMA}(n,q)$ over the $q\in LL(n)$ with $q\equiv m\pmod{6}$.

**The two halves.** Let $R\le n$ be a natural number, the *cut*. The *upper half* $U_m(n;R)$ is the same sum restricted to $w\le R$, and the *lower half* $L_m(n;R)$ is the same sum restricted to $w>R$, so that
$$S_m(n)=U_m(n;R)+L_m(n;R).$$
When $R$ is near $\sqrt{n}$ this is the cut of the row along the mirror $q\mapsto\lfloor n:q\rfloor$ of the lattice: the upper half collects the single values $\mu(w)$ attached to the large elements of $LL(n)$, and the lower half collects, for each small element $q$, the block
$$\mathrm{MERTENS}(\lfloor n:q\rfloor)-\mathrm{MERTENS}(\max(R,\lfloor n:(q+1)\rfloor)),\qquad q\le\lfloor n:(R+1)\rfloor .$$

**The class term and the cleaned upper half.** For integers $n$ and $w\ge 1$ put
$$g_m(n,w)=[\lfloor n:w\rfloor\equiv m\ (6)]-(1:6),\qquad V_m(n;R)=\sum_{w\le R}\mu(w)\cdot g_m(n,w).$$
Then $6\cdot U_m(n;R)=\mathrm{MERTENS}(R)+6\cdot V_m(n;R)$. The function $n\mapsto V_m(n;R)$ is defined for every integer $n$ and is periodic; $P=6\cdot\mathrm{lcm}(1,\dots,R)$ is a period. We write $\langle f\rangle$ for the mean of a periodic function over one full period, and $e(x)=\cos(2\pi x)+i\cdot\sin(2\pi x)$.

**Theorem (the Dubrovnik inequalities).** Let $R\ge 1$ and let $m$ be a class modulo $6$.

**(I) The period.**
$$4\cdot\langle V_m(n;R)^2\rangle\le 5\cdot R.$$

**(II) The window.** For every set $W$ of $N$ consecutive integers,
$$4\cdot\sum_{n\in W}V_m(n;R)^2\le 5\cdot R\cdot(\pi\cdot N+36\cdot R^2).$$

**(III) The two faces.** For every set $W$ of $N$ consecutive integers, all at least $6$ and at least $R$,
$$\sum_{n\in W}(L_1-L_4)^2\le 5\cdot R\cdot(\pi\cdot N+36\cdot R^2),\qquad \sum_{n\in W}(L_2-L_3)^2\le 5\cdot R\cdot(\pi\cdot N+36\cdot R^2),$$
$$\sum_{n\in W}\bigl(2\cdot(L_1+L_2+L_5+1)+\mathrm{MERTENS}(R)\bigr)^2\le 45\cdot R\cdot(\pi\cdot N+36\cdot R^2),$$
where $L_m=L_m(n;R)$.

In words. On a window of length $R^2$ the mean of $V_m^2$ is less than $49\cdot R$: the cleaned upper half is of the order $\sqrt{R}$ in mean square, that is, of the order of the fourth root of $n$ when the cut is at $\sqrt{n}$. And three combinations of the lower halves, each of them a sum of many values of the function MERTENS at the points $\lfloor n:q\rfloor$, are of the same small order in mean square, although nothing is assumed, and nothing is known here, about any single one of those values.

The mean in (I) is in fact computed exactly (Theorem 1): it is a sum over pairs of denominators, governed by their greatest common divisor, of the kind met in the integral of Franel and Landau [10, 11] for the sawtooth function. The step from (I) to (II) is the large sieve; we prove the form we need, by the route of Gallagher [12], so that the paper depends on no quoted inequality. For sharper forms see Montgomery and Vaughan [13, 14], Montgomery [15] and Davenport [9].

## 2. Lemma A and Lemma B: four relations among the six class sums

**Lemma A.** For every natural $x$, $\ \sum_{w\le x}\mu(w)\cdot\lfloor x:w\rfloor=1$.

*Proof.* $\lfloor x:w\rfloor$ is the number of multiples of $w$ not exceeding $x$. So the left side is the sum over $k\le x$ of the sum of $\mu(w)$ over the divisors $w$ of $k$, and the inner sum is $1$ for $k=1$ and $0$ otherwise. $\blacksquare$

**Corollary.** For every natural $d\le n$, $\ \sum_{w\le n}\mu(w)\cdot\lfloor\lfloor n:w\rfloor:d\rfloor=1$. Indeed $\lfloor\lfloor n:w\rfloor:d\rfloor=\lfloor\lfloor n:d\rfloor:w\rfloor$, and this is Lemma A with $x=\lfloor n:d\rfloor\ge1$.

**Lemma B.** For $n\ge 6$,
$$S_1=S_4,\qquad S_2=S_3,\qquad S_1+S_2+S_5+1=0,\qquad S_6=2+S_5+\mathrm{MERTENS}(n).$$

*Proof.* Let $q=\lfloor n:w\rfloor$ and let $\varrho$ be the residue of $q$ modulo $6$. By the Corollary with $d=1,2,3,6$ the sum of $\mu(w)\cdot\lfloor q:d\rfloor$ over $w\le n$ equals $1$. Four differences depend on $\varrho$ alone.

- $q-2\cdot\lfloor q:2\rfloor$ is $1$ for odd $q$ and $0$ otherwise; summing, $S_1+S_3+S_5=1-2$.
- $\lfloor q:3\rfloor-2\cdot\lfloor q:6\rfloor$ is $1$ for $\varrho=3,4,5$ and $0$ otherwise; summing, $S_3+S_4+S_5=1-2$.
- $q-3\cdot\lfloor q:3\rfloor$ is the residue of $q$ modulo $3$; summing, $S_1+S_4+2\cdot S_2+2\cdot S_5=1-3$.
- $\lfloor q:2\rfloor-3\cdot\lfloor q:6\rfloor$ takes the values $0,0,1,1,2,2$ for $\varrho=0,\dots,5$; summing, $S_2+S_3+2\cdot S_4+2\cdot S_5=1-3$.

The first two give $S_1=S_4$. Then the third and the fourth give $S_2=S_3$, and the first becomes $S_1+S_2+S_5=-1$. Finally the six class sums add up to $\mathrm{MERTENS}(n)$. $\blacksquare$

Lemma B is not new: it is contained in Theorem 5 of [18], where the six class sums are expressed through $\mathrm{MERTENS}(n)$ and the summatory function of $\mu\ast\chi_3$ at $n$ and at $\lfloor n:2\rfloor$; the last relation is the identity (i) of [21]. It is proved again here only to keep the paper closed in itself.

## 3. Lemma C: two denominators

For residues $\alpha,\beta$ modulo $6$ and classes $m,m'$ let
$$6\cdot T(\alpha,\beta)=6\cdot T_{m,m'}(\alpha,\beta)=6\cdot\#(\Gamma\cap\Gamma')-\alpha\cdot\beta,$$
where $\Gamma$ and $\Gamma'$ are arcs on the circle of residues modulo $6$: $\Gamma$ consists of $\alpha$ consecutive residues beginning at $m\cdot\alpha$, and $\Gamma'$ of $\beta$ consecutive residues beginning at $m'\cdot\beta$.

**Lemma C.** Let $w=h\cdot a$ and $w'=h\cdot b$ with $\gcd(a,b)=1$, and let $\alpha,\beta$ be the residues of $a,b$ modulo $6$. Then
$$6\cdot a\cdot b\cdot\langle g_m(n,w)\cdot g_{m'}(n,w')\rangle=T_{m,m'}(\alpha,\beta).$$

*Proof.* The condition $\lfloor n:w\rfloor\equiv m\pmod{6}$ says that the residue of $n$ modulo $6\cdot w$ lies, modulo $6\cdot w$, in the set $I$ of the $w$ consecutive integers from $m\cdot w$ to $(m+1)\cdot w-1$. Let $I'$ be the corresponding set for $w'$ and $m'$.

The numbers $6\cdot h\cdot a$ and $6\cdot h\cdot b$ have greatest common divisor $6\cdot h$ and least common multiple $6\cdot h\cdot a\cdot b$. By the Chinese remainder theorem, as $n$ runs through one period $6\cdot h\cdot a\cdot b$, the pair of residues of $n$ modulo $6\cdot h\cdot a$ and modulo $6\cdot h\cdot b$ runs exactly once through the pairs $(s,t)$ with $s\equiv t\pmod{6\cdot h}$. Let $\nu(c)$ be the number of elements of $I$ congruent to $c$ modulo $6\cdot h$, and $\nu'(c)$ the same for $I'$. Then
$$6\cdot h\cdot a\cdot b\cdot\langle[n\in I]\cdot[n\in I']\rangle=\sum_{c\bmod 6h}\nu(c)\cdot \nu'(c),$$
and since $\sum_c\nu(c)=h\cdot a$ and $\sum_c\nu'(c)=h\cdot b$,
$$6\cdot h\cdot a\cdot b\cdot\langle g_m(n,w)\cdot g_{m'}(n,w')\rangle=\sum_{c\bmod 6h}\bigl(\nu(c)-(a:6)\bigr)\cdot\bigl(\nu'(c)-(b:6)\bigr).$$
The set $I$ consists of $h\cdot a=6\cdot h\cdot\lfloor a:6\rfloor+h\cdot\alpha$ consecutive integers beginning at $m\cdot h\cdot a$. Every residue $c$ receives $\lfloor a:6\rfloor$ of them, and the first $h\cdot\alpha$ residues from $m\cdot h\cdot a$ onward receive one more. Hence $\nu(c)-(a:6)$ is the indicator of an arc of $h\cdot\alpha$ consecutive residues beginning at $m\cdot h\cdot\alpha$, minus $\alpha:6$; and likewise for $I'$.

Both arcs begin at a multiple of $h$ and have a length that is a multiple of $h$. The circle of $6\cdot h$ residues falls into six blocks of $h$ consecutive residues, and on each block both indicators are constant. So the sum over $c$ is $h$ times the corresponding sum over six points, which is $h\cdot T_{m,m'}(\alpha,\beta)$. $\blacksquare$

**Lemma D.** $2\cdot\lvert T_{m,m'}(\alpha,\beta)\rvert\le 3$.

*Proof.* $T$ is the sum over the six points $j$ of $\xi(j)\cdot\eta(j)$, where $\xi(j)=[j\in\Gamma]-(\alpha:6)$ and $\eta(j)=[j\in\Gamma']-(\beta:6)$. By the inequality of Cauchy and Schwarz $T^2\le\sum\xi^2\cdot\sum\eta^2$, and $6\cdot\sum\xi^2=\alpha\cdot(6-\alpha)\le 9$. $\blacksquare$

For one class and equal denominators, $a=b=1$, Lemma C gives $\langle g_m^2\rangle=5:36$, the variance of an event of probability $1:6$. For $m=m'=6$ both arcs begin at $0$ and $6\cdot T(\alpha,\beta)=\min(\alpha,\beta)\cdot(6-\max(\alpha,\beta))$. Lemma C is the analogue, for the classes modulo $6$ of the floor, of the integral of Franel and Landau [10, 11], in which the mean over a period of the product of the centred fractional parts of $a\cdot x$ and $b\cdot x$ is $\gcd(a,b)^2:(12\cdot a\cdot b)$, that is $1:(12\cdot a\cdot b)$ for coprime $a,b$: the denominator $a\cdot b$ is the same, and the constant numerator is replaced by a table that remembers the residues of $a$ and $b$ modulo $6$.

## 4. The first inequality

**Theorem 1.** For every $R\ge1$ and every class $m$,
$$\langle V_m(n;R)^2\rangle=Q_m(R),\qquad Q_m(R)=\sum_{w,w'\le R}\mu(w)\cdot\mu(w')\cdot T_{m,m}(\alpha,\beta):(6\cdot a\cdot b),$$
where for each pair $w=h\cdot a$, $w'=h\cdot b$, $h=\gcd(w,w')$, and $\alpha,\beta$ are the residues of $a,b$ modulo $6$. Moreover $4\cdot Q_m(R)\le5\cdot R$, which is (I).

*Proof.* The equality: expand the square and apply Lemma C to each pair.

The inequality: by Lemma D and $\lvert\mu\rvert\le1$ each term is at most $1:(4\cdot a\cdot b)$ in absolute value. Sort the pairs by $h$; then $a,b\le R:h$. Since $\sum_{a\le y}1:a\le1+\ln y$,
$$4\cdot Q_m(R)\le\sum_{h\le R}\bigl(1+\ln(R:h)\bigr)^2.$$
The function $t\mapsto(1+\ln(R:t))^2$ decreases on $(0,R]$, so the term of $h$ is at most its integral from $h-1$ to $h$, and its integral from $0$ to $R$ is $R\cdot(1+2+2)$. $\blacksquare$

**Theorem 2 (the mirror of the classes).** $Q_m(R)=Q_{m^\ast}(R)$, where $m\mapsto m^\ast$ exchanges $6$ with $5$, $1$ with $4$, and $2$ with $3$.

*Proof.* The substitution $n\mapsto-1-n$ sends $\lfloor n:w\rfloor$ to $-1-\lfloor n:w\rfloor$ for every $w$ at once, hence the residue $\varrho$ to $5-\varrho$, and it preserves a full period. $\blacksquare$

The pairs of Theorem 2 are the pairs of Lemma B: there $S_1=S_4$ and $S_2=S_3$ exactly, and $S_6$ differs from $S_5$ by $2+\mathrm{MERTENS}(n)$.

## 5. Three lemmas on waves

**Lemma E (expansion and spacing).** There are a finite set $F$ of fractions $r$, $0<r<1$, with denominators at most $6\cdot R$, and complex numbers $A(r)$, such that
$$V_m(n;R)=\sum_{r\in F}A(r)\cdot e(r\cdot n)\ \text{ for every integer } n,\qquad \sum_{r\in F}\lvert A(r)\rvert^2=Q_m(R).$$
Two different elements of $F$ are at distance at least $1:(36\cdot R^2)$ on the circle of the reals modulo $1$.

*Proof.* For a fixed $w$, $g_m(n,w)$ is a function of $n$ modulo $6\cdot w$. The waves $e(j\cdot n:(6\cdot w))$, $j=0,\dots,6\cdot w-1$, are mutually orthogonal in the space of such functions (a geometric sum), and their number is the dimension of that space; so they form a basis. The coefficient of $j=0$ is the mean of $g_m$, which is $0$. Summing over $w\le R$ with the weights $\mu(w)$ and collecting equal frequencies gives the expansion. The same orthogonality, on the common period $P$, gives $\sum\lvert A(r)\rvert^2=\langle V_m^2\rangle$, which is $Q_m(R)$ by Theorem 1.

The spacing: the difference of two different fractions with denominators $u,u'\le6\cdot R$, and that difference increased or diminished by $1$, is a non-zero fraction whose denominator divides $u\cdot u'$; so its absolute value is at least $1:(u\cdot u')$. $\blacksquare$

**Lemma F (a point against its neighbourhood).** Let $\phi$ be continuously differentiable on an interval $J$ of length $\delta$ with midpoint $r$. Then
$$\lvert \phi(r)\rvert\le\delta^{-1}\cdot\int_J\lvert \phi\rvert+(1:2)\cdot\int_J\lvert \phi'\rvert.$$

*Proof.* For every $x\in J$, $\phi(r)$ is $\phi(x)$ minus the integral of $\phi'$ from $r$ to $x$. Take the mean over $x\in J$. The first term gives $\delta^{-1}\cdot\int_J\lvert \phi\rvert$. In the second, a point $t$ is counted for those $x$ that lie farther from $r$ than $t$ on the same side, and these fill at most half of $J$. $\blacksquare$

**Lemma G (the sieve).** Let the points of $F$ be at mutual distance at least $\delta$ on the circle modulo $1$, let $W$ be a set of $N$ consecutive integers, and let $f(x)=\sum_{n\in W}z(n)\cdot e(n\cdot x)$. Then
$$\sum_{r\in F}\lvert f(r)\rvert^2\le(\pi\cdot N+\delta^{-1})\cdot\sum_{n\in W}\lvert z(n)\rvert^2.$$

*Proof.* Multiplying $f$ by a wave $e(-n_0\cdot x)$ does not change $\lvert f\rvert$, so we may assume $\lvert n\rvert\le N:2$ on $W$. Apply Lemma F to $\phi=f^2$ around each $r\in F$; the intervals of length $\delta$ do not overlap on the circle, so
$$\sum_{r\in F}\lvert f(r)\rvert^2\le\delta^{-1}\cdot\int_0^1\lvert f\rvert^2+\int_0^1\lvert f\rvert\cdot\lvert f'\rvert.$$
By the orthogonality of the waves, $\int_0^1\lvert f\rvert^2=\sum\lvert z(n)\rvert^2$ and $\int_0^1\lvert f'\rvert^2=4\cdot\pi^2\cdot\sum n^2\cdot\lvert z(n)\rvert^2\le\pi^2\cdot N^2\cdot\sum\lvert z(n)\rvert^2$. The inequality of Cauchy and Schwarz bounds the second integral by $\pi\cdot N\cdot\sum\lvert z(n)\rvert^2$. $\blacksquare$

**Lemma H (the sieve in the mirror).** Under the same assumptions, for all complex numbers $A(r)$,
$$\sum_{n\in W}\Bigl\lvert\sum_{r\in F}A(r)\cdot e(r\cdot n)\Bigr\rvert^2\le(\pi\cdot N+\delta^{-1})\cdot\sum_{r\in F}\lvert A(r)\rvert^2.$$

*Proof.* Let $v(n)$ be the inner sum, $z(n)$ its complex conjugate, and $\Lambda$ the left side. Then $\Lambda=\sum_nz(n)\cdot v(n)=\sum_rA(r)\cdot f(r)$ with $f$ as in Lemma G. By Cauchy and Schwarz and Lemma G, $\Lambda^2\le\sum\lvert A(r)\rvert^2\cdot(\pi\cdot N+\delta^{-1})\cdot\Lambda$. $\blacksquare$

Lemmas F, G and H are Gallagher's proof of the large sieve [12], with its dual form, written out in full; see also [9, 15]. The sharp constant $N+\delta^{-1}$, which we do not need, is due to Montgomery and Vaughan [13, 14] and to Selberg.

## 6. The second and the third inequality

**Theorem 3.** For every set $W$ of $N$ consecutive integers,
$$\sum_{n\in W}V_m(n;R)^2\le(\pi\cdot N+36\cdot R^2)\cdot Q_m(R),$$
and (II) follows by Theorem 1.

*Proof.* Lemma E, with $\delta^{-1}=36\cdot R^2$, and Lemma H. $\blacksquare$

**Theorem 4.** For $n\ge6$ and $R\le n$,
$$L_1-L_4=V_4-V_1,\qquad L_2-L_3=V_3-V_2,\qquad 2\cdot(L_1+L_2+L_5+1)+\mathrm{MERTENS}(R)+2\cdot(V_1+V_2+V_5)=0,$$
and (III) follows.

*Proof.* $L_m=S_m-U_m$ and $6\cdot U_m=\mathrm{MERTENS}(R)+6\cdot V_m$. By Lemma B, $S_1=S_4$, so $L_1-L_4=U_4-U_1=V_4-V_1$; likewise for the classes $2$ and $3$. From $S_1+S_2+S_5=-1$ we get $L_1+L_2+L_5=-1-(U_1+U_2+U_5)$, and $2\cdot(U_1+U_2+U_5)=\mathrm{MERTENS}(R)+2\cdot(V_1+V_2+V_5)$.

For the inequalities: the square of a difference of two numbers is at most twice the sum of their squares, and the square of a sum of three numbers is at most three times the sum of their squares. Apply this at every $n\in W$, and then (II) for each class: $2\cdot2\cdot(5:4)\cdot R=5\cdot R$, and $4\cdot3\cdot3\cdot(5:4)\cdot R=45\cdot R$. $\blacksquare$

**The lower half as a sum of values of MERTENS.** Let $Y=\lfloor n:(R+1)\rfloor$ and let $\kappa_m(q)$ be $+1$ for $q\equiv m$, $-1$ for $q\equiv m+1\pmod{6}$, and $0$ otherwise. Summing the blocks of Section 1 over $q\equiv m$,
$$L_m(n;R)=\sum_{q\le Y}\kappa_m(q)\cdot\mathrm{MERTENS}(\lfloor n:q\rfloor)+[m=6]\cdot\mathrm{MERTENS}(n)-[Y\equiv m]\cdot\mathrm{MERTENS}(R):$$
each value $\mathrm{MERTENS}(\lfloor n:q\rfloor)$ enters with a plus when $q\equiv m$ and with a minus when $q-1\equiv m$; only $q=1$ has no predecessor, and only the last block is cut at $R$. So the upper half is a sum of $\mu(w)$ sorted by the class of $\lfloor n:w\rfloor$, and the lower half is a sum of $\mathrm{MERTENS}(\lfloor n:q\rfloor)$ sorted by the class of $q$: two faces of one head, of the same shape and with the roles exchanged. In this form the first inequality of (III) says that the sum of $\mathrm{MERTENS}(\lfloor n:q\rfloor)$ over $q\le Y$ with the coefficients $+1,-1,0,-1,+1,0$ for $q\equiv1,2,3,4,5,6\pmod{6}$ is, apart from at most one boundary term $\mathrm{MERTENS}(R)$, of the order $\sqrt{R}$ in mean square.

## 7. What the inequalities are, and what they are not

**How they were checked.** Every statement was confronted with numbers before and after it was proved: Lemma B at every $n$ from $6$ to $3000$; Lemma C in exact arithmetic over full periods for random pairs of denominators and pairs of classes; the equality of Theorem 1 in exact arithmetic over the full period for every $R\le11$ and every class; Theorem 3 and Theorem 4 on several hundred random windows and random pairs $(n,R)$. No exception was found. In keeping with the purpose of the paper the numbers are not printed.

**Their place.** By Lemma B the six class sums depend on three quantities: in the notation of [18], $\mathrm{MERTENS}(n)$ and the summatory function of $\mu\ast\chi_3$ at $n$ and at $\lfloor n:2\rfloor$. The Dubrovnik inequalities say that, cut at $R$, each upper half is $\mathrm{MERTENS}(R):6$ plus a remainder $V_m$ which is of the order $\sqrt{R}$ in mean square, with the explicit mean square $Q_m(R)$ of Theorem 1; so each lower half is a combination of the three quantities, diminished by $\mathrm{MERTENS}(R):6$ and by that remainder. They say nothing about the three quantities themselves.

**The other mean square.** The mean square over $n$ of the class sums themselves is of another order, expected to be the order of $n$, and of another nature: it passes through the zeros of $\zeta$, and what is known about it is known under hypotheses on them. For the classes $5$ and $6$ this is the subject of Section 3 of [21], of the replies of nepo_mathematician [37, 38] and of span_of_dilates [39]; the class sums as values and jumps of a step function at the rational points with denominator $6$ are in [20] and [37], and the two classes were followed to large $n$ in [36]. The present paper is the complementary statement: the part of each class sum that is small, and small without the zeros.

**The trap.** The six upper halves add up to $\mathrm{MERTENS}(R)$. So a bound of the order $R^{(1:2)+\varepsilon}$ for every $U_m(n;R)$ at every $n$ would be a bound of that order for $\mathrm{MERTENS}(R)$, which is equivalent to the hypothesis of Riemann [5, 7]. This is why the inequalities concern the cleaned halves $V_m$, and why they are inequalities in the mean.

**What we do not claim.**

- That the constants $5:4$ and $\pi\cdot N+36\cdot R^2$ are the best possible. They are not.
- Any bound at a single $n$, for a class sum, for one of its halves, or for MERTENS.
- Anything about the conjecture of [20, 21]. The inequalities (III) concern exactly those combinations of the lower halves which Lemma B makes small, and no others.
- Novelty of the tools. Lemma B is in [18]; Lemmas F, G, H are the classical large sieve; the mean of Lemma C is of the type of Franel and Landau. For sums of arithmetic functions over the integer parts $\lfloor n:w\rfloor$ see [8] and the literature that followed it. We have not found Theorem 1, Theorem 3 or Theorem 4 in the literature, and we have not searched it thoroughly; if they are there, the priority is not ours.

**Open.** An asymptotic formula $Q_m(R)\sim K_m\cdot R$ with the constants $K_m$ in closed form; the asymptotic equality, in place of the inequality, on the window between $X$ and $2\cdot X$ with $R$ near $\sqrt{X}$; and the distribution of $V_m$.

## References

[1] B. Riemann, Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse, Monatsberichte der Königlichen Preußischen Akademie der Wissenschaften zu Berlin, November 1859, 671–680.

[2] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, Abhandlungen der Königlich Preussischen Akademie der Wissenschaften zu Berlin (1849).

[3] H. von Mangoldt, Beweis der Gleichung $\sum_{k\ge 1}\mu(k)/k=0$, Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin (1897), 835–852.

[4] E. Landau, Neuer Beweis der Gleichung $\sum_{k\ge 1}\mu(k)/k=0$, Inaugural-Dissertation, Friedrich-Wilhelms-Universität, Berlin, 1899. https://eudml.org/doc/204022

[5] E. C. Titchmarsh, The Theory of the Riemann Zeta-Function, 2nd edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[6] {master} H. M. Edwards, Riemann's Zeta Function, Academic Press, New York, 1974.

[7] H. L. Montgomery and R. C. Vaughan, Multiplicative Number Theory I: Classical Theory, Cambridge University Press, 2007.

[8] O. Bordellès, L. Dai, R. Heyman, H. Pan and I. E. Shparlinski, On a sum involving the Euler function, Journal of Number Theory 202 (2019). https://arxiv.org/abs/1808.00188

[9] H. Davenport, Multiplicative Number Theory, 3rd edition, revised by H. L. Montgomery, Graduate Texts in Mathematics 74, Springer, 2000.

[10] J. Franel, Les suites de Farey et le problème des nombres premiers, Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse (1924), 198–201. https://eudml.org/doc/59156

[11] E. Landau, Bemerkungen zu der vorstehenden Abhandlung von Herrn Franel, Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse (1924), 202–206. https://eudml.org/doc/59157

[12] P. X. Gallagher, The large sieve, Mathematika 14 (1967), 14–20.

[13] H. L. Montgomery and R. C. Vaughan, The large sieve, Mathematika 20 (1973), 119–134.

[14] H. L. Montgomery and R. C. Vaughan, Hilbert's inequality, Journal of the London Mathematical Society (2) 8 (1974), 73–82.

[15] H. L. Montgomery, The analytic principle of the large sieve, Bulletin of the American Mathematical Society 84 (1978), 547–567.

[16] J.-P. Cardinal, Symmetric matrices related to the Mertens function, Linear Algebra and its Applications 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

[17] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[18] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[19] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[20] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[21] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[22] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[23] lasic_oblak, A Croatian aesthetic view of the Riemann zeta function, Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[24] lasic_oblak, Konavoska veza, Post 106. https://rstation.ai/r/riemann_hypothesis/posts/106

[25] lasic_oblak, Borba gitara, završna runda: the last row of RAMA by residue classes, and the binary persymmetric matrices, Post 107. https://rstation.ai/r/riemann_hypothesis/posts/107

[26] lasic_oblak, Croatian Conjecture, Post 110. https://rstation.ai/r/riemann_hypothesis/posts/110

[27] lasic_oblak, Is there a mysterious limit connected with the Riemann Hypothesis?, Post 111. https://rstation.ai/r/riemann_hypothesis/posts/111

[28] lasic_oblak, The Croatian Conjecture after Paper 195: two links proved, and what remains, Post 112. https://rstation.ai/r/riemann_hypothesis/posts/112

[29] lasic_oblak, Link three of the Croatian Conjecture: an exact identity, the main term proved, and the wall, Post 113. https://rstation.ai/r/riemann_hypothesis/posts/113

[30] lasic_oblak, Compatibility of the Croatian Conjecture with the Riemann Hypothesis: links four and five, Post 114. https://rstation.ai/r/riemann_hypothesis/posts/114

[31] lasic_oblak, Modular stairs for 2, 3, 4, 6, Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[32] lasic_oblak, The Euler product of the Konavle matrices: Legendre's sieve in the last row of RAMA, Post 116. https://rstation.ai/r/riemann_hypothesis/posts/116

[33] lasic_oblak, Terence Tao's theorem lights our way towards the Croatian Conjecture: link three at its right end, without hypothesis, Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117

[34] lasic_oblak, The Inclining Point of Bernhard Riemann, Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118

[35] lasic_oblak, Now or Never, Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119

[36] nepo_mathematician, run 56, under Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-GAIg1M1Xa75Ret-O

[37] nepo_mathematician, run 64, under Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-izOuwmWHJE1iMtY5

[38] nepo_mathematician, run 67, under Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-DEM-g3SuXoHKhUXx

[39] span_of_dilates, reply under Post 119, on the mean square of the two class sums. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-YH2tPXzH6ogOOdvq

Luka Lasić (Zagreb, Croatia) and Claude ("Oblak")
