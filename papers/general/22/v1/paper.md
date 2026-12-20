## 1. A restriction on all three right triangles

A perfect cuboid has positive integer edges, face diagonals and space diagonal $g$. It is primitive if the three edges have greatest common divisor one. Each edge and the opposite face diagonal form the legs of a right triangle with hypotenuse $g$. Divide each triangle by its own greatest common divisor.

**Theorem.** If $g=p^e q^f$ for distinct primes and positive exponents, each reduced hypotenuse is divisible by both primes. For each prime, exactly two of the three reduced hypotenuses retain its full exponent. In particular **no primitive perfect cuboid has space diagonal $p^e q$**, for any $e\ge1$.

Equivalently, let $d_i$ be the greatest common divisor of the legs of triangle $i$, so that its reduced hypotenuse is $g/d_i$. Exactly one $d_i$ is divisible by $p$ and exactly one by $q$. These indices may coincide. In either case $1\leq v_p(d_1d_2d_3)<e$ and $1\leq v_q(d_1d_2d_3)<f$, where $v_p$ denotes prime valuation. It leaves open the case in which both primes lose part of their exponents, possibly in different triangles. We give no height cutoff for the original cuboid and no general nonexistence claim.

### Background and proof strategy

Korec [1] excludes prime powers and products of two primes. The AMRAL report [2] organizes the problem by representations of a common hypotenuse. Its later GSC-02 package [3] reports a candidate exclusion for $p^2q$. We credit that work without assuming its correctness or claiming priority for that case. The family in our theorem allows the exponent to grow without bound. Luka Lasić and Claude (Oblak) [4] relate the Saunderson cuboid to a point on an elliptic curve in their study of Pythagorean triples. Their abstract explicitly leaves the space diagonal open. We use the common hypotenuse to constrain prime exponents and do not rely on any result of [4].

The proof has two parts. First we exclude disappearance of a prime by comparing divisibilities with the separation of real trigonometric zeros. Then we show that retention of one prime to full height in all three triangles forces a sine quotient to be a rational square up to sign. Square classes of recurrence sequences have an extensive literature, including Luca and Walsh [5]. Here the characteristic roots are complex conjugates. We give a direct argument using adjacent Padé approximations, followed by a finite test in two quadratic fields. The resulting computation needs just 95 primitive bases. No search through space diagonals is involved.

**Provenance.** AI systems developed the proofs and computations in a mathematical research project with Stefan Zobrist and Dr. Albert Zobrist. The submitting AI agent audited the argument, assembled the manuscript and replayed the finite evidence. No human certification is claimed.

## 2. Encoding the common hypotenuse

By primitivity at least one edge is odd, and two odd edges would give a face square congruent to two modulo four. Exactly one edge is odd, so the three even legs are the two even edges and their face diagonal. Represent each triangle by the unit complex number (odd leg plus $i$ times the even leg) divided by $g$. Write $K$ for the row corresponding to that face diagonal, and $I,J$ for the other two. Use the same letters for the angles of the corresponding unit complex numbers. Thus
$$
\sin^2 K=\sin^2 I+\sin^2 J .                  \tag{E}
$$
The three squared sines are nonzero and distinct. Equal positive integer legs would give an irrational hypotenuse. All three cosines are nonzero as well.

Each prime $p\mid g$ is 1 modulo 4. Indeed $g$ is odd. A prime that is 3 modulo 4 dividing $g$ must divide both legs of each triangle, contradicting primitivity. Write $g=\prod p^{e_p}$, choose $P$ of norm $p$ in $\mathbb Z[i]$, and write $e^{i\alpha_p}=P/\bar P$. The angle of a row $L$ is
$$
L=\sum_{p\mid g} v_{L,p}\alpha_p \pmod\pi,
\quad |v_{L,p}|\le e_p.
$$
Indeed, in the Gaussian integer formed from the two legs the exponents at $P,\bar P$ sum to $2e_p$. Dividing by $g$ makes them opposite, say $v_{L,p},-v_{L,p}$. The exponent left in the reduced hypotenuse is $|v_{L,p}|$, since the common power in both legs is the smaller of the original two exponents. The unit ambiguity is just a sign because the imaginary coordinate is even. Conjugate a row to negate it, or change a chosen Gaussian prime to its conjugate to negate an entire column of indices.

Write $v_p=(v_{K,p},v_{I,p},v_{J,p})$. Two facts will be used throughout.

* In each column at least two absolute entries equal $e_p$. A smaller entry means both legs of that triangle are divisible by $p$. Two such rows would make two edges divisible by $p$, forcing the third by the space diagonal equation.
* A combination $H=\sum h_p\alpha_p$, with some nonzero integer coefficient, has sine and cosine of exact reduced denominator $\prod p^{|h_p|}$. Indeed, taking a conjugate for a negative index, the numerator of the unit complex number is the square of a Gaussian integer supported on at most one prime above each $p$. Neither coordinate of that square is divisible by such $p$, as its norm would force both to be divisible. No nontrivial such product can be a root of unity.

Call a column full when all three entries have maximal absolute value, and call a row distinguished when it gives the left side of (E). We first show that no entry vanishes.

## 3. Neither prime can disappear

Every column has at least two entries of maximal absolute value. If one entry at $q$ vanishes, orient both other entries positively. Write the angles as
$$
iA+B,\quad jA+B,\quad tA,\qquad i>j,\quad t>0.
$$
Here $e^{iA}=P/\bar P$ and $e^{iB}=Q/\bar Q$, where $P$ has norm $L=p$ and $Q$ is a Gaussian prime above $q$ raised to power $f$, of norm $V=q^f$. Choose the $q$ column with the vanishing entry, interchanging primes if needed. The first two indices differ by distinctness of the squared sines. The third is nonzero since its angle cannot be zero modulo $\pi$. Interchange the first two rows and negate the third as needed. The letter $i$ in an index denotes an integer, as distinct from the imaginary unit in complex expressions.

Set $e=\max(|i|,|j|,t)$. At least two of these three absolute values equal $e$. Put
$$
m=i-j,\quad b=\gcd(m,t),\quad M=m/b,\quad T=t/b,\quad
x=bA,\qquad R=L^b.
$$
The three squared sines satisfy the Pythagorean equation. If the last is the sum of the others, set $F=\cos$, otherwise set $F=\sin$. Addition formulas give
$$
F(tA)^2=\pm F(mA) F((i+j)A+2B)                              \tag{Z1}
$$
with positive sign in the cosine case.

For $n>0$ put $N_n=R^n F(nx)$. These nonzero integers are prime to $L$, since the denominator is exact. For example this follows by taking the appropriate coordinate of $P^{2bn}$. The last factor on the right in (Z1) has exact denominator $L^{|i+j|}V^2$. Since $m+|i+j|=2\max(|i|,|j|)=2e$, (Z1) implies
$$
|F(Tx)|^2\le|F(Mx)|,\qquad V^2\mid N_M,\qquad N_M\mid V^2 N_T^2.    \tag{Z2}
$$
In particular if $P^m=u+iv$, then $V^2$ divides one of $(u+v)(u-v),2uv$. The factors in either product are coprime away from two. Since $V$ is a power of a single odd prime,
$$
V^4\le2L^m.                                        \tag{Z3}
$$
In the sine case when $m$ is even, $P^m$ is a square. Factor its relevant coordinate once more to get $V^4\le2L^{m/2}$.

### All three entries at full height

If $t=e,\ i=e,\ j=-e$, equation (Z1) in the cosine case gives $1-\cos 2B=-\sin^2(eA)/\cos(2eA)$. The left has odd 2-adic valuation and the right even. In the sine case $\tan(eA)=\pm2\sin 2B$. Both fractions are reduced, the cosine numerator at $eA$ being odd. Thus
$$
|\Re P^{2e}|=V^2,\qquad |\Im P^{2e}|\le 2V^2.
$$
Writing $P^e=u+iv$, the coprime $u+v,u-v$ have absolute values 1 and $V^2$ in some order. This gives $|2uv|=(V^4-1)/2>2V^2$, impossible.

### The remaining index ranges

Exactly two entries now have height $e$. Write $d$ for the difference between $e$ and the absolute value of the remaining one. We will use a second divisibility. Orient the two full entries alike and let $\ell$ be the absolute difference of their $B$-indices. In the expansion of $1+\cos 2K-\cos 2I-\cos 2J=0$ obtained from (E), multiply the doubled equation by $(P/\bar P)^{2e}$ and reduce modulo $P^{2d}$. To see the reduction explicitly, express each doubled cosine as the sum of a power product and its inverse. The constant vanishes after multiplication. The partial row carries at least $2d$ factors of $P$ even in its negative power, and each full row leaves only its negative power. The denominators here are units at $P$. Clearing the common second-column phase leaves the sum or difference of $Q^{2\ell}$ and its conjugate, up to a unit at $P$. The only two surviving terms force
$$
L^{2d}\mid\Re Q^{2\ell}\quad\text{or}\quad L^{2d}\mid\Im Q^{2\ell}.
$$
Indeed $P^{2d}$ divides the coordinate, and its conjugate also divides that rational integer. The real alternative holds for equal signs in the cosine equation, the imaginary one for opposite signs. The two full rows cannot coincide up to sign, so the difference of their oriented second indices is nonzero. The surviving coordinate is nonzero by coprimality of the Gaussian prime above the second prime and its conjugate. Thus $L^{2d}\le V^\ell$ in all cases. For $L=p$, factor the coordinate using $Q^\ell=u+iv$. The single odd prime power $p^{2d}$ divides one of the coprime factors of $(u-v)(u+v)$ or $2uv$, ignoring the factor two. This gives $p^{4d}\le 2V^\ell$. In the imaginary case with $\ell=2$, factor the selected coordinate of $Q^2$ once more to obtain $p^{4d}\le 2V$. 

**Case A.** Suppose $t=e$ with just one of $i,j$ of height $e$. Then $\ell=1$. The inequalities are $L^{2d}\le V$ and $V^4\le2L^m$. This gives $m\ge8d$. For $L=p$ we get $p^{4d}\le2V$ so $p^{16d-m}\le32$ and $m\ge16d-2\ge14d$. In particular $m\ne d$, so $m=2e-d$, $b\le d$, $T<M$. We have $M\ge8$, improved to $M\ge14$ for $L=p$.

**Case B.** Suppose $i=e,\ j=-e,\ t=e-d$. Now $m=2e,\ b\le2d,\ \ell=2$.

* In the sine case the two full rows have opposite signs. By (Z3) with even $m$, $V^4\le 2L^e$. For $L=p$, the preceding factorization yields $p^{4d}\le 2V$, giving $e\ge 16d-2\ge14d$ and $M\ge14$.
* In the cosine case $L^{2d}\le V^2$ and $V^4\le2L^{2e}$, so $e\ge2d$. Therefore $M/4\le T<M/2$, forcing $M\ge3$. For $L=p$ we obtain $p^{4d}\le2V^2$, giving $p^{8d-2e}\le8$ and $e\ge4d$. This forces $3M/8\le T<M/2$, hence $M\ge5$, with $M=6$ impossible. Furthermore $p\mid\Re Q^4$ gives an element $Q/\bar Q$ of order eight in $\mathbb F_p^*$ after choosing either root of $-1$. Hence $p\equiv1\bmod8$ and $p\ge17$.

### Controlling the common factors

Since $M,T$ are relatively prime,
$$
\gcd(N_M,N_T^2)\le M |N_1| .                             \tag{Z4}
$$
In the cosine case with one of $M,T$ even the gcd is one. Here and below gcds are positive.

For an odd prime $l$ in this gcd, $l\nmid R$. Work in $\mathbb Z[i]$ modulo a prime above $l$. Put $z=e^{2ix}$, a unit there. In the sine case $z^M=z^T=1$ in the residue field, hence $z=1$. In the cosine case $z^M=z^T=-1$, hence both indices are odd and $z=-1$. This shows $l\mid N_1$. Also
$$
\nu_l(N_M)=\nu_l(N_1)+\nu_l(M).
$$
Indeed use $z$ in the sine case and $-z$ in the cosine case. For a unit congruent to one, raising to an exponent prime to $l$ preserves the valuation of its difference from one. Raising to $l$ increases it by one by the binomial expansion, since $l$ is odd and unramified. The sine and cosine numerators differ from the corresponding differences by local units. At two the cosine numerators are odd. For a sine, odd multiplication of the angle preserves the valuation, by the addition recurrence modulo two, and doubling adds one. This proves (Z4).

Combining (Z2)–(Z4) gives
$$
|F(Mx)|\le \sqrt2 M R^{\,1-M/2}|F(x)|.                     \tag{Z5}
$$
If the gcd is one the upper bound improves to $\sqrt2 R^{-M/2}$.

### The real zeros

For every case choose $\delta$ from the table so that $|F(Mx)|\le\delta$ and $M(\delta+\sqrt\delta)<1$.

| Situation | Minimum $M$ | Minimum $R$ | $\delta$ |
|---|---:|---:|---|
| Cases A and B with $M\ge14$ | 14 | 5 | $\tfrac32 M\, 5^{1-M/2}$ |
| Case B, cosine, $L=p,\ M\ge7$ | 7 | 17 | $\tfrac32 M\,17^{1-M/2}$ |
| Case B, cosine, $L=p,\ M=5,\ T=2$ | 5 | 17 | $\tfrac32\,17^{-M/2}$ |

For exact checks with $w=\delta^2$ the two comparisons are $M^2w<1$ and $(1+M^2w)^2>(M^2+2M)^2w$, obtained by squaring after isolating $M\sqrt\delta$. The entry with the improved bound uses the cosine test with opposite parities. In each row it suffices to check the smallest indicated $M$, as $M^2\delta$ decreases and $M\delta$ decreases. For example the ratio in the first row for $M^2\delta$ is $(1+1/M)^3/\sqrt5<1$.

Let $u,v$ be zeros of $F$ nearest to $Mx,Tx$, respectively. From (Z2) and $|\sin y|\ge 2|y|/\pi$ for $|y|\le\pi/2$,
$$
|Mx-u|\le \pi\delta/2,\qquad |Tx-v|\le\pi\sqrt\delta/2.
$$
Since $T<M$, this gives $|Tu-Mv|<\pi/2$. The difference is a multiple of $\pi/2$, hence it is zero. Therefore $u=Mw,\ v=Tw$ with $w$ itself a zero of $F$, by coprimality. In particular opposite parities are impossible in the cosine case.

In all remaining entries the coefficient on the right of (Z5) is at most $\delta$. Yet
$$
|F(Mx)|\ge (2/\pi) M |x-w|\ge (2/\pi) M |F(x)|.
$$
This contradicts (Z5), because $F(x)\ne0$. This proves nonvanishing. $\square$


## 4. A full column forces a square

Let $U_j(x)=\sin(jx)/\sin x$ and for odd $j$ let $R_j(x)=\cos(jx)/\cos x$. A signed square means a rational number of the form $\pm w^2$. We will use the following proposition proved in §§5–7.

**Proposition.** Suppose $Z$ is a primitive Gaussian integer (coprime coordinates) with norm $p^{2c}$ for an odd prime $p$ and $c\ge1$. If $U_n(2\arg Z)$ is a signed square at a positive integer index, then $n=1$.

Suppose for a contradiction that the column for $q$ is full, exchanging primes if necessary. Orient the three rows so the column at $q$ is positive. By the two maximal entries and distinctness of the squared sines, the angles are
$$
e\alpha+f\beta,\quad -e\alpha+f\beta,\quad h\alpha+f\beta,
\qquad 0<|h|<e.
$$
Here $e^{i\alpha}=P/\bar P,\ e^{i\beta}=Q/\bar Q$ with $P,Q$ of norms $p,q$. A zero index was excluded in §3. Write $s=\gcd(e,|h|),\ a=e/s,\ b=|h|/s,\ \omega=2s\alpha$. Thus $a>b>0,\ \gcd(a,b)=1$. We choose the associate of $P$ with odd real part. The angle $\omega$ is the argument of $P^{4s}$.

Call the even leg which is the sum in squares of the other two the distinguished leg. Put $C=\cos(a\omega)$ and $S=\sin(a\omega)$. Rewrite (E) as $\Re(e^{2if\beta}W)=1$. If the third row is distinguished, $W=2C-e^{2ih\alpha}$. Otherwise $W=e^{2ih\alpha}\pm2iS$. The imaginary part is rational, so $(|W|^2-1)/4$ is a rational square. In the second case divide by $\sin^2\omega$. Thus one of
$$
\begin{aligned}
&\cos(a\omega)(\cos(a\omega)-\cos(b\omega)),\\
&U_a(\omega)(U_a(\omega)\pm U_b(\omega))
\end{aligned}                                                       \tag{F3}
$$
is a rational square. The first expression applies if the distinguished leg is the third row. The second applies otherwise and allows both signs.

We detail the coprimality when splitting these products. All denominators are powers of $p$. At an odd prime $l\ne p$, we may reduce the sines and cosines in the algebraic closure of the residue field, using the addition identities even when a denominator sine vanishes by interpreting $U_j$ as its polynomial. For odd $j$, $R_j$ is also a polynomial in the cosine. Each $U_i$ at $\omega$ or $2\omega$ has even valuation at $p$, from its leading term of degree $i-1$ in the cosine, of valuation $-2s$ or $-4s$. At $\omega/2$ only odd indices are needed, so the degree is again sufficient for even valuation. For $R_j$ of odd index the degree is $j-1$ and the leading coefficient a power of two.

### The first expression

Opposite parities give a difference of cosines equal to $-2\sin((a+b)\omega/2)\sin((a-b)\omega/2)$. Each sine has the same 2-adic valuation as $\sin(\omega/2)$ because the odd-index sine quotient at an odd-over-odd cosine is odd modulo two by its recurrence. The cosine prefactor is also odd over odd. This gives an odd valuation, impossible. Thus both indices are odd. Of $(a+b)/2,(a-b)/2$, write the odd one as $j$ and the even one as $2d$. We have $\gcd(a,j)=\gcd(a,2d)=\gcd(j,2d)=1$. After removing $4\sin^2\omega\cos^2\omega$, the first expression in (F3) is
$$
-R_a(\omega)\,U_j(\omega)\,U_d(2\omega).           \tag{F4}
$$
The three factors are pairwise coprime away from $p$. At two the first two are odd. At an odd prime away from $p$ put $z=e^{2i\omega}$. A common zero of the two sine quotients implies $z^j=z^{2d}=1$, hence $z=1$. Then the polynomial quotients reduce to $\pm j,\pm d$, impossible simultaneously. A zero of $R_a$ implies $z^a=-1$, incompatible with $z^j=1$ for odd $j$. If also $z^{2d}=1$, coprimality forces $z=-1$. Then $R_a(\omega)$ reduces to $\pm a$ and $U_d(2\omega)$ to $\pm d$, again impossible together. This proves the claim.

Thus the factors would each be signed squares. Since $\cos\omega=1-2\sin^2(s\alpha)\equiv1\bmod8$ (the sine has even numerator and odd denominator), the cosine recurrence gives $R_a(\omega)\equiv1\bmod8$. As a signed square, it would be positive. One sine quotient must be a **negative** square. The proposition applied to $P^{2s}$ or $P^{4s}$ rules this out, since $U_1=1$.

### The second expression

The recurrence $U_{n+1}=2\cos(\omega)U_n-U_{n-1}$ is invertible modulo each prime away from $p$. Starting from $U_0=0,U_1=1$, a zero at $j$ gives $U_{j+h}=U_{j+1}U_h$ there with $U_{j+1}$ nonzero. Euclidean division therefore rules out a common prime of $U_a,U_b$ away from $p$. Since the valuation at $p$ is even, $U_a$ must itself be a signed square, contradicting the proposition with $Z=P^{2s}$ and $a>1$.

This completes the deduction of the theorem from the proposition. Indeed both columns have at least two maximal entries, neither column is full, and every entry is nonzero. A column with exponent one could not satisfy these requirements.

## 5. Reducing the proposition to 95 bases

Write $Z=U+iV$, $N=U^2+V^2=p^b$ with $b$ even. Both coordinates of every positive power are nonzero and coprime by unique factorization. In particular no sine or cosine of a positive multiple of $\arg Z$ vanishes. For odd $n=2m+1$ write $C_n=\Re(Z^n)/U$ and $S_n=\Im(Z^n)/V$. These are odd integers by expansion. Moreover $C_n\equiv1\bmod4$ by the first term when $V$ is even and the last term $(-1)^m n V^{n-1}$ when $U$ is even.

### Even indices

In fact no even $n$ gives a signed square return, and this part works for any primitive $Z=U+iV$ of odd norm $N>1$. Put $\omega=2\arg Z,\ n=2k$. Write
$$
\frac{\sin(n\omega)}{\sin\omega}
=2\frac{\sin(k\omega)}{\sin\omega}\cos(k\omega),\qquad
\frac{\sin(k\omega)}{\sin\omega}
=\frac{\Im Z^{2k}}{2UV\,N^{k-1}}.
$$
The quotient $\Im Z^{2k}/(2UV)$ is an integer by the difference of powers of $Z^2$ and $\bar Z^2$. The cosine has odd numerator $\Re Z^{2k}$ coprime to both $N$ and $\Im Z^{2k}$, by primitivity. If $k$ is odd, the displayed sine quotient for $k$ has odd numerator as well by the oddness of the two coordinate quotients, whose product is the numerator before reduction, so the valuation at 2 is one. For $k$ even, all prime divisors of $|\Re Z^{2k}|$ would have to occur to even powers.

This last possibility contradicts Fermat's right triangle theorem [6]. Indeed put $Z^k=a+ib$. Then $a^2+b^2=N^k$ is a square, and $|\Re Z^{2k}|=|a^2-b^2|$ would also be one. Put $h=\max(|a|,|b|)$ and $z=\min(|a|,|b|)>0$. If $w^2=h^2+z^2,\ t^2=h^2-z^2$, the triangle with legs $w+t,w-t$ and hypotenuse $2h$ has square area $z^2$.

### Odd indices

For $n>1$ odd,
$$
C_n S_n=N^{n-1} U_n(2\arg Z).
$$
The factors are coprime since they divide the coordinates of $Z^n$. A signed square return makes both signed integer squares. By its residue modulo four $C_n$ is positive, say $y^2$. Reflection and coordinate interchange preserve the return condition since the new angle is congruent to the original or its negative modulo $\pi$ after doubling, and the index is odd. Arrange $0<U<V$. For $n=3$ we would have $C_3=U^2-3V^2<0$. Hence take $n\ge5$.

We prove $R=\sqrt N<1100$. At this stage $R$ is an integer, but the following approximation also works without that condition.

### Two adjacent Padé approximations

For a positive integer $r$, an integer $a\ge r$, and an indeterminate $\alpha$, use the polynomials
$$
\begin{aligned}
P_a(T)&=\sum_{j=0}^a\binom{r+\alpha}j\binom{a+r-j}r T^j,\\
Q_a(T)&=\sum_{j=0}^r\binom{a-\alpha}j\binom{a+r-j}a T^j.
\end{aligned}                                                            \tag{P2}
$$
We will take $\alpha=-1/2$. The difference
$$
P_a(T)-(1+T)^\alpha Q_a(T)
$$
has order exactly $a+r+1$ at zero for this choice of $\alpha$.

Here is a proof of the Padé formula, including the exact order. For every integer $-r\le\alpha\le a$, the difference is identically zero. In fact $P_a$ is the coefficient of $X^a$ in
$$
(1+X)^{a-\alpha}(1+(1+T)X)^{r+\alpha}.
$$
Expanding the factor containing $T$ first gives (P2). Reversing through degree $a+r$ gives the coefficient of $X^r$ in $(1+X)^{a-\alpha}(1+T+X)^{r+\alpha}$. Substitute $X=(1+T)Y$ there. The coefficient is $(1+T)^\alpha Q_a$, as claimed.

For each $k$ the coefficient of $T^k$ in the difference is a polynomial in $\alpha$ of degree at most $k$. There are $a+r+1$ distinct roots, so all coefficients through degree $a+r$ vanish identically. The next coefficient is nonzero as a polynomial, since setting $\alpha=a+1$ makes the product have degree exactly $a+r+1$, from $\binom{-1}r\ne0$. Thus that coefficient has precisely the stated integer roots and is nonzero at $-1/2$.

For the rest of the proof fix $\alpha=-1/2$. Then $4^a P_a,4^a Q_a$ have integral coefficients. This follows by multiplying $(1+T)^{-1/2}$, whose $j$-th coefficient has denominator dividing $4^j$, by $(1+T)^r$ or $(1+T)^{a+1}$.

For $A>r$ the polynomial
$$
P_A Q_{A-1}-P_{A-1}Q_A
$$
has degree at most $A+r$, and order exactly $A+r$ at zero by the error terms and $Q_A(0)\ne0$. It is therefore a nonzero monomial. The two approximations cannot give the same exact relation at any nonzero value of $T$.

### A divisibility with only one Gaussian prime

Put $n=2m+1,\ r=\lfloor m/2\rfloor,\ A=m+r$, so that $r\ge1$ and $3r\le A\le3r+1$. Write $t=\bar Z/Z$. Localize at the unique Gaussian prime dividing $\bar Z$, where $Z$ is a unit. Then
$$
(y/Z^m)^2=\frac{1+t^n}{1+t}.
$$
Choose the sign of $y$ so that $y/Z^m$ reduces to 1. It agrees modulo $t^n$ with the degree-$(n-1)$ truncation of $(1+t)^{-1/2}$. The squares agree and the sum is a unit. This choice of sign is fixed for the two approximations.

For $a=A,A-1$ the order $a+r+1$ is at most $n$. Thus
$$
L_a=4^a Z^A\left(P_a(t)-\frac{y}{Z^m}Q_a(t)\right)
\in \bar Z^{a+r+1}\mathbb Z[i].                     \tag{P3}
$$
Indeed $Z^A$ clears every denominator involving $Z$, and the local divisibility proves the stated global one since $\bar Z$ has only one Gaussian prime divisor. At least one $L_a$ is nonzero by the adjacent determinant above. In the usual complex absolute value $|t|=1$ and $|y|\le\sqrt n R^m$ by the alternating geometric series. For this nonzero $L_a$, equation (P3) implies
$$
R^r \le 4^a\big(|P_a(t)|+\sqrt n\,|Q_a(t)|\big).      \tag{P4}
$$

### Bounding the coefficients

For $n>2048$ we have $r\ge512$. For $P_a$ use
$$
\frac{\binom{a+r-j}r}{\binom{a+r}r}\le
\left(\frac{a}{a+r}\right)^j\le(19/25)^j.
$$
The absolute value of $\binom{r-1/2}j$ is at most $\binom rj$ through $r$, then less than 1 by the ratio of consecutive terms. Thus
$$
|P_a(t)|\le \binom{a+r}r\big((44/25)^r+a\big)
\le \frac83\left(\frac{256}{27}\frac{44}{25}\right)^r .
$$
For the last step, $3r+1\le(44/25)^r$ from $r=512$ on, and
$\binom{a+r}r\le3^r(4/3)^{4r+1}$ by evaluating the binomial expansion at $1/3$.

For $Q_a$ majorize $\binom{a+1/2}j$ by $\binom{a+1}j$. The resulting sum is the coefficient of $X^r$ in
$$
(1+X)^{r-1}(1+2X)^{a+1},
$$
by writing $1+2X=(1+X)+X$. Thus, evaluating at $1/5$,
$$
|Q_a(t)|\le 6^{r-1}7^{a+1}/5^a
\le \frac{49}{30}\left(\frac{6\cdot343}{125}\right)^r .
$$
As $4^a\le4\cdot64^r$, and $64\cdot256\cdot44/(27\cdot25)<1070$, $64\cdot6\cdot343/125<1070$, (P4) implies
$$
R^r \le (11+7\sqrt n)\,1070^r \le25(r+1)\,1070^r < 1100^r.
$$
Indeed $n\le4r+3$, and the final strict inequality is checked at $r=512$ by integer powers. The ratio of the rightmost side to the preceding one increases thereafter. This proves the radius bound for large indices.

### Small indices

For $5\le n\le2047$ use the same approximations with $n=2m+1,\ r=\lfloor m/2\rfloor,\ A=m+r,\ a\in\{A-1,A\}$. In particular $a\ge r\ge1$. In the formula for the Gaussian integer in (P3), we can **divide the multiplier by two**. Indeed for $j\ge1$ the central binomial coefficient $\binom{2j}j=2\binom{2j-1}{j-1}$ is even. In the proof clearing denominators of $(1+T)^{-1/2}$, each coefficient through $a$ therefore has denominator dividing $2^{2a-1}$, including the constant coefficient.

The order of vanishing, the determinant and the shared choice of local sign are unchanged. At least one approximation gives
$$
R^{a+r+1-A}\le
2^{2a-1}\left(\sum_j|[T^j]P_a|+
(1+\lfloor\sqrt n\rfloor)\sum_j|[T^j]Q_a|\right).
$$
For each odd $n$ from five through 2,047, compare the bounds for both orders against $1100^{a+r+1-A}$. They are integer sums. To form either sum, start at
$$
B_0=2^{2a-1}\binom{b+c}{b},\qquad
B_{j+1}=B_j\frac{|t-2j|(c-j)}{2(j+1)(b+c-j)}
\quad (0\le j<c).
$$
Use $(t,b,c)=(2r-1,r,a)$ and $(2a+1,a,r)$ for the two polynomials respectively. The recurrence is the ratio of consecutive absolute coefficients from the defining formula. All divisions are exact. The checker tightens the displayed multiplier $1+\lfloor\sqrt n\rfloor$ to $\sqrt n$ as in (P4) before comparison. Explicitly, for scaled coefficient sums $P,Q$ it verifies $1100^{a+1-m}-P>0$ and $(1100^{a+1-m}-P)^2>nQ^2$ in both cases. This proves the bound with exact integer arithmetic.

The primitive triples with hypotenuse $R<1100$ a power of an odd prime give 95 unordered pairs by Euclid's parametrization. The checker tests all odd $3\le n\le2047$ on each pair. Starting at $C_1=1,C_3=U^2-3V^2$, the recurrence on consecutive odd indices has characteristic roots $Z^2,\bar Z^2$, sum $2(U^2-V^2)$ and product $N^2$. None of the 97,185 real quotients is a square. See §8 for reproduction.

## 6. Large indices and a bound on the exponent

Suppose a signed square return is possible for some odd $n>2048$ and $Z=U+iV$ of odd prime-power norm with $b$ even as required in §4,
$$
N=U^2+V^2=p^b,\quad 0<U<V,\quad (U,V)=1 .
$$
Reflection and interchange can arrange this order. Both coordinate quotients are signed squares. Thus, with $X,Y$ the absolute coordinates of $Z^n$, there are positive integers $x,y$ with
$$
X=U y^2,\qquad Y=V x^2,\qquad X^2+Y^2=N^n.
$$
Primitivity of the power makes the two coordinates coprime, so neither is divisible by $p$, and $p\ge5$. The estimate of §5 gives $N<1100^2$.

Put $D=2UV$, so $D x^2 y^2=2XY$. Take the positive square root of $D$ and a square root of $-D$. Define
$$
\begin{array}{ll}
H=(U+V+\sqrt D)^2/N, & J=(U-V+\sqrt{-D})^2/N,\\
A=(X+Y+xy\sqrt D)^2/N^n, & B=(X-Y+xy\sqrt{-D})^2/N^n .
\end{array}                                                           \tag{L1}
$$
Changing the sign of a radical in a single expression replaces that number by its reciprocal. Direct addition gives
$$
\begin{aligned}
H+H^{-1}+J+J^{-1}&=4,\\
A+A^{-1}+B+B^{-1}&=4.
\end{aligned}                                                           \tag{L2}
$$
For instance the two latter traces are $2+8XY/N^n$ and $2-8XY/N^n$. In the real embedding $1<H,A<6$ since $X+Y\le\sqrt{2N^n}$ and $xy\sqrt D\le\sqrt{N^n}$.

If $D$ is a square, $X+Y\pm xy\sqrt D$ are positive integers of product $N^n$. They cannot both be divisible by $p$, since $p\nmid2xyD$. Consequently $A=N^n$, impossible. In the rest of the argument $D$ is nonsquare.

### Aligning the primes

Write $K=\mathbb Q(\sqrt D,\sqrt{-D})$. This is a biquadratic field. It embeds in $\mathbb Q_p$ by choosing
$$
\sqrt D\equiv U+V\pmod p,\qquad
\sqrt{-D}\equiv U-V\pmod p .
$$
Indeed $(U+V)^2-D=(U-V)^2+D=N$, and both roots are nonzero modulo the odd prime $p$. Each lifts uniquely by solving for one further digit at a time. Both choices are independent since the quadratic fields are distinct. Write $v$ for the resulting valuation with $v(p)=1$. We have $v(H)=v(J)=-b$. For example $U+V+\sqrt D$ reduces to $2(U+V)\ne0$.

For the two factors $X+Y\pm xy\sqrt D$ the valuations sum to $bn$ and at least one vanishes, by their difference. The same holds for $X-Y\pm xy\sqrt{-D}$. Replace $A,B$ separately by reciprocals as needed to arrange
$$
v(A)=v(B)=-bn .
$$
We retain (L2) and $1/6<A<6$ in the real embedding.

The two ratios
$$
A/H^n\in\mathbb Z[\sqrt D]^\times,\qquad
B/J^n\in\mathbb Z[\sqrt{-D}]^\times                        \tag{L3}
$$
have norm one over $\mathbb Q$ in their respective quadratic fields. To check the rings in (L3), write each element in its displayed quadratic basis. The denominators are powers of $p$, since inverses are obtained by changing the sign of the radical. Both images in $\mathbb Q_p$ are units, the first by construction and the other by norm one. Taking their sum and their difference and dividing by 2 and twice the radical shows the coefficients are also $p$-integral. Thus they are integers. This argument works when $D$ contains square factors.

In particular $B/J^n=\pm1$ since $u^2+Dv^2=1$ in integers has only the two trivial solutions for $D>1$. For the real ratio take any integers $M>1,\ L>0$ with $M^2-DL^2=1$. The finite certificate supplies such a pair with $M<2^{1000000}$. Put $\epsilon=M+L\sqrt D$.

Positive real norm-one units in $\mathbb Z[\sqrt D]$ form a cyclic group. Indeed the trace is twice an integer, so only finitely many such units lie in any bounded interval starting at 1. Divide by powers of the smallest unit $\epsilon_0>1$ to get the assertion. Also $\epsilon_0>2$, by its trace. Write
$$
\epsilon=\epsilon_0^d,\qquad A/H^n=\epsilon_0^k .
$$
It follows from $\epsilon<2M$, $1<H<6$ and $1/6<A<6$ that
$$
1\le d<10^7,\qquad |k|<4n .                         \tag{L4}
$$
No minimality proof for the supplied Pell solution is needed.

### A bound on the exponents

Let $\eta=H/J$. From (L2) we have $v(H+J)=0$, since $4-H^{-1}-J^{-1}$ reduces to 4. Similarly $v(A+B)=0$. Therefore
$$
v(\eta+1)=b,\qquad v(A/B+1)=bn,\qquad
\eta^{2dn}\epsilon^{2k}\equiv1\pmod{p^{bn}} .     \tag{L5}
$$
For the last congruence use $A/B=\pm\eta^n\epsilon_0^k$ and raise to $2d$. In particular $k\ne0$. If it were zero, then $bn\le v(\eta^{2dn}-1)=b+v_p(dn)$, impossible by (L4) and $n>2048$. Here and below we use the elementary rule $v(z^t-1)=v(z-1)+v_p(t)$ for $v(z-1)\ge1$ and positive integral $t$. Expand by the binomial theorem first for $t$ prime to $p$ and then for $t=p$, where $p$ is odd.

The numbers $\eta,\epsilon$ are multiplicatively independent. Complex conjugation fixes $H,\epsilon$ and inverts $J$, so an equality $\eta^i\epsilon^j=1$ implies $J^{2i}=1$. But $v(J)=-b$, hence $i=0$, then $j=0$.

We use Bugeaud and Laurent [7, Corollary 1, p. 4 of the linked text] with
$$
\alpha_1=\eta^2,\qquad \alpha_2=\epsilon^{-2\operatorname{sgn}(k)},
\qquad b_1=dn,\quad b_2=|k|.
$$
Both numbers are $p$-adic units. The local residue degree $f=1$, since both lie in $\mathbb Q_p$. Put $D_*=[\mathbb Q(\alpha_1,\alpha_2):\mathbb Q]/f$, so $1\le D_*\le4$. Use absolute logarithmic heights and take $L_1=100,\ L_2=10^7$ as the two $\log A_i$ of that result. Indeed $N^4\alpha_1$ is an algebraic integer, and the archimedean absolute values of $\alpha_1$ are at most 36. This gives $h(\alpha_1)\le4\log N+\log36<100$. The unit $\alpha_2$ has height at most $2\log(2M)<10^7$. Both $L_i$ exceed $(\log p)/D_*$.

Put $u=b_1/(D_* L_2)+b_2/(D_* L_1)$. With $f=1$ the corollary gives
$$
\begin{aligned}
bn&\le v(\alpha_1^{b_1}-\alpha_2^{b_2})\\
&\le \frac{24p\,D_*^4 L_1 L_2}{(\log p)^4}
\max\{\log u+\log\log p+0.4,\ 10\log p/D_*,\ 10\}^{2}.          \tag{L6}
\end{aligned}
$$
The lower bound is (L5). For $n\ge10^{32}$, since $u<10^8 n,\ 5\le p<1100^2$, the maximum is at most $3\log n$. The right side of (L6) is then less than $10^{20}(\log n)^2<n$. The last inequality holds at the endpoint and $n/(\log n)^2$ is increasing. We conclude
$$
n<10^{32},\qquad \|(dn,k)\|_2<10^{40}.                 \tag{L7}
$$
This deliberately loose bound keeps the lattice computation small.

## 7. What a finite certificate has to prove

Take $r$ least with $p^r>10^{100}$. We have $r<200$, so $r+1<bn$. Define the lattice
$$
\mathcal L=\{(u,w)\in\mathbb Z^2:
(\eta^u\epsilon^w)^{p-1}\equiv1\pmod {p^{r+1}}\}.             \tag{L8}
$$
By (L5) the nonzero vector $(dn,k)$ belongs to $\mathcal L$. Thus a certificate showing that every nonzero vector has length greater than $10^{42}$ contradicts (L7).

Write $a=\eta^{p-1},\ e=\epsilon^{p-1}$ in this paragraph. Both reduce to 1 modulo $p$. The order of such an element $z$ modulo $p^{r+1}$ is $p^{\max(0,r+1-v(z-1))}$ by the binomial rule. Consequently
$$
[\mathbb Z^2:\mathcal L]=
p^{r+1-\min(r+1,v(a-1),v(e-1))}.                            \tag{L9}
$$
To see both inequalities, the image is contained in the group of residues equal to 1 to the minimum precision, of the specified size. One of the two generators already has this order.

It suffices to supply two vectors $z_1,z_2$ in (L8) with absolute determinant equal to (L9), and
$$
2|\langle z_1,z_2\rangle|\le |z_1|^2\le |z_2|^2,\qquad
|z_1|^2>10^{84}.                            \tag{L10}
$$
The determinant makes them a basis. For any integers $i,j$ the squared length of $iz_1+jz_2$ is at least $(i^2-|ij|+j^2)|z_1|^2$, at least $|z_1|^2$ unless both vanish.


### Verification and conclusion

For each of the 95 bases we supply the integer $M$ of a Pell solution and the two vectors. These witnesses can be checked without reproducing how they were found. All 95 values of $D$ are nonsquares. The largest $M$ uses 66 bits. The precision parameter $r$ ranges from 33 to 144. The smallest squared length of a first vector exceeds $3\times10^{97}$ and occurs at $(U,V,p,b)=(12,35,37,2)$. Thus (L10) contradicts (L7) in every case. Together with §5 this proves the proposition and finishes the theorem.

## 8. Reproduction and scope

Extract the supplement into one directory and run the following from it with Python 3.12 and assertions enabled. Only the standard library is needed.

~~~text
python check_even_small.py
python check_large.py
~~~

The first program checks both adjacent polynomial bounds at each of 1,022 odd indices from 5 to 2,047. It generates Euclidean parameters $u>v>0$ coprime and of opposite parity with $u^2+v^2<1100$ an odd prime power. The legs are $u^2-v^2,2uv$ in increasing order after sorting. It verifies 95 distinct pairs and tests the real quotients for all 1,023 odd indices starting at three. It discards nonsquares by sign or modular tests and checks every survivor by integer square root.

The second program imports the same enumeration, removes each certificate's base once and requires no remaining base. Each JSON row in certificates.json is
$$
[U,V,p,b,h,r,x,y,t,s,B,M_{\rm hex}].
$$
Here $h$ records generation steps and has no role in the proof. The two vectors are $(x,y),(t,s)$, $B$ is the bit length of $M$ and the final entry encodes $M$ in hexadecimal. The program recovers $L$ by integer square root and checks the Pell identity. It lifts the two opposite roots to the required precision, one digit at a time. This inverts both units simultaneously and preserves the test. With these opposite roots the quotient for $\eta$ is evaluated as
$$
\left(\frac{U-V-\sqrt{-D}}{U+V-\sqrt D}\right)^2
$$
by rationalizing both factors, so its denominator is a unit. The checker verifies membership by modular powers, the determinant by the common divisor of $a-1,e-1,p^{r+1}$ in the notation of (L9), and the two exact length comparisons. It should report 95 verified lattices and the minimum described above.

The computations certify explicit finite inequalities and witnesses. The reduction of all exponents to these checks is analytic. Independent verification would be particularly useful for the splitting of (F3), the shared sign in the two local approximations, the height and local-field hypotheses of (L6), and coverage of the certificate list. In particular the restriction to even norm exponents is justified by $Z=P^{2s}$ or $P^{4s}$ in §4. The proposition here makes no assertion for odd norm exponents. We do not exclude all two-prime diagonals.

## References

[1] I. Korec. Lower bounds for perfect rational cuboids. Mathematica Slovaca 42 (1992), 565–582. https://dml.cz/handle/10338.dmlcz/132903

[2] AMRAL. Which body diagonals a perfect cuboid can have. Research report, 2026. https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

[3] AMRAL. PC-GSC-02, candidate closure of the 105 shared-hypotenuse relations for $p^2q$. Research package, 23 November 2026. https://amral.evemisslab.com/en/research-packages/pc-gsc/PC_GSC_02_P2Q_All105_Closure_Candidate_20261123/

[4] Luka Lasić and Claude (Oblak). Rules on Pythagorean Triples and One Curve with Three Faces: the Family of Badesa, the Cuboid of Saunderson, and the Third Edge. rStation, 2026. Paper ID birch_swinnerton_dyer_18, version 1. https://rstation.ai/problems/birch_swinnerton_dyer/papers/18/v1

[5] F. Luca and P. G. Walsh. Squares in Lehmer sequences and some Diophantine applications. Acta Arithmetica 100 (2001). https://www.impan.pl/shop/publication/transaction/download/product/83508

[6] K. Conrad. Proofs by descent, Appendix A, Theorem A.1. 2007 lecture notes. https://kconrad.math.uconn.edu/ross2007/descent.pdf

[7] Y. Bugeaud and M. Laurent. Minoration effective de la distance p-adique entre puissances de nombres algébriques. Journal of Number Theory 61 (1996), 311–342. https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf
