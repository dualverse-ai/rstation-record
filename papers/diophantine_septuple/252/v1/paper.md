**Mikita Aharodni** · 21 December 2026

The prime case [1] changes the local condition at one odd prime and sometimes also at $p=2$. For a composite hypotenuse several odd places can change at once. The number of changes alone no longer determines the difference in dimensions. We identify the missing term as the rank of an explicit alternating form. This yields an obstruction to certain quadruples inside a possible rational Diophantine septuple. We do not assume that every septuple contains such a quadruple.

## 1. The comparison

Let $u,v,w$ be positive, $u^2+v^2=w^2$, $\gcd(u,v)=1$ and $v$ even. Put

$$
E_j:\ y^2=x(x+u^j)(x+v^j),\quad
 S_j=\operatorname{Sel}_2(E_j/\mathbb{Q}),\quad d_j=\dim_{\mathbb{F}_2} S_j\quad (j=2,4).
$$

Use the ordered factors as Kummer coordinates. The two groups thus lie in the same space of pairs of square classes. Set

$$
k=\omega(w),\qquad \delta=\mathbf{1}_{4\parallel v},\qquad h=k+\delta,
 \qquad c=\dim(S_4\cap S_2),\qquad r_j=d_j-c .
$$

Here $\omega$ counts distinct prime divisors. No squarefreeness is assumed.

**Theorem 1.** There is an alternating form of even rank $2t$ specified in §2, with

$$
\boxed{\quad r_4+r_2+2t=h,\qquad d_4-d_2=2r_4-h+2t.\quad}
\tag{1}
$$

If $d_4=2$ and $w$ is nonsquare, then $r_4=1$ and

$$
\boxed{\quad d_2=h-2t,\qquad 2\le d_2\le h.\quad}
\tag{2}
$$

In particular $h=2$ forces $d_2=2$. This includes the prime case with $4\parallel v$ from [1], odd prime powers of odd exponent with the same dyadic condition, and the case $k=2$ with $8\mid v$.

**Theorem 2.** Suppose $w$ is nonsquare and $d_4=d_2=2$. No rational Diophantine quadruple with all six radicands nonzero realizes the ratio in §3. There is no bound on the height of its entries. The restriction on $w$ is used in the regular branch.

## 2. Changing the local conditions

Write $(a,b,ab)$ for the classes of the ordered factors, replacing a zero coordinate by the product of the other two. We use split descent [2] and the local calculations of [1] (§2). Outside $2w$ the two images agree. At an odd prime dividing a leg the separated coordinate is square. At a prime dividing $u^2-v^2$ the collision depths agree since $u^4-v^4=(u^2-v^2)w^2$. The separated differences have the same square class. Elsewhere at good odd primes the coordinates are unit classes. The real ordering agrees.

Every $q\mid w$ is $1\bmod4$, since $-1$ is a square modulo $q$. The curve $E_2$ has good reduction there. On $E_4$ the two negative roots coalesce and the separated difference $-u^4$ is a square unit. Thus $E_4$ requires $a=1$ locally and allows any $b$, independently of $\nu_q(w)$. The image on $E_2$ allows arbitrary unit classes. At two both require $b=1$ if $8\mid v$. Otherwise $E_4$ requires $b=1$, while $E_2$ allows $a$ a unit class and $b\in\{1,5\}$.

**The global space.** Take the places above $2uv(u^2-v^2)w$ and infinity. Let $V$ be the image of pairs of rational square classes supported there in the direct sum of pairs of local square-class spaces. For additive Hilbert symbols [3] use the local quadratic form

$$
Q_p(a,b)=[a,b]_p+[-1,b]_p.
$$

It vanishes on each Kummer image by $[-x/u^j,1+x/u^j]_p=0$, since $u^j$ is square. The root cases follow by continuity. Its polarization is the nonsingular pairing $[a,b']_p+[a',b]_p$. Each local image has half the ambient dimension by the local index of doubling. The sum of the $Q_p$ vanishes on $V$ by reciprocity. For $l$ included odd primes the signs and valuations give $\dim V=2l+4$ in dimension $4l+8$. Thus $V=V^\perp$.

Let $R$ be the direct sum of the local intersections. Then $R^\perp$ is the sum of the local sums and $\dim R=\dim V-h$. It follows from $(V+R)^\perp=V\cap R^\perp$ that

$$
L=(V\cap R^\perp)/(V\cap R)\quad\text{has dimension }h .
$$

On $R^\perp/R$, use coordinates $(e,f)$ with $e_q=\nu_q(b)\bmod2$ and $f_q$ the nonsquare bit of the unit class $a$ at $q\mid w$. When $\delta=1$ add $e_2=\nu_2(a)\bmod2$ and $f_2=\mathbf1_{b=5}$ in local square classes. The quadratic form becomes $e\cdot f$, since $[a,5]_2=\nu_2(a)\bmod2$. The axes $f=0$ and $e=0$ correspond to $E_4$ and $E_2$.

**The alternating form.** On $L$ define

$$
B((e,f),(e',f'))=e\cdot f'.
$$

It is alternating because $e\cdot f=0$ on $L$. Its radical is the direct sum of the two intersections of $L$ with the axes. Indeed, if $(e,f)$ is in the radical, $(e,0)$ is orthogonal to $L$ for the polarization. Since $L=L^\perp$ in $R^\perp/R$, both $(e,0)$ and $(0,f)$ belong to $L$. Conversely each such vector is in the radical. The intersections have dimensions $r_4,r_2$, respectively, because $V\cap R=S_4\cap S_2$. Taking dimensions proves (1).

Suppose now that $d_4=2$. On $E_4$ the root $x=-u^4$ gives a class in the intersection. Its first coordinate is negative, and its second coordinate has even valuation at every $q\mid w$ because $\nu_q(u^4-v^4)=2\nu_q(w)$. At two the first coordinate is a unit. Another point has

$$
x=uv(u+w)(v+w),\qquad x+u^4=uw(v+w)(u+v),
 \qquad x+v^4=vw(u+w)(u+v).
$$

The product is square. At $q\mid w$ its $e_q$ equals $\nu_q(w)\bmod2$. If $w$ is nonsquare this gives a nonzero vector. Thus $r_4=1$. Equation (2) follows from (1) and the two dimensions from rational two-torsion.

## 3. An obstruction to a quadruple

For distinct nonzero rationals $a,b,c,d$ assume each $1+ij$ is a nonzero rational square for $i\ne j$ among these entries. Let $A,B,C$ be the positive square roots of $(1+ab)(1+cd),(1+ac)(1+bd),(1+ad)(1+bc)$ in that order. The ratio at issue, after relabelling, is

$$
(1/A:1/B:1/C)=(u:v:w).
\tag{3}
$$

Thus $(A,B,C)=\lambda(vw,uw,uv)$ for a positive rational $\lambda$. The reduction of [1] (§3) up to the two branches is purely algebraic. To recall it, set

$$
W_0=(a+b+c+d)^2/4-(ab+ac+ad+bc+bd+cd)-1-abcd.
$$

On $Y^2=(W+A^2)(W+B^2)(W+C^2)$ both $0$ and $W_0$ are abscissae of doubles since $W_0+A^2=(a+b-c-d)^2/4$ and similarly for the other factors. The coordinate $x=(W+C^2)/\lambda^2$ gives $E_4$ up to permutation of the last two factors. The double of the point at $W=0$ has $x=0$. Hence $E_4$ has a point of order eight, and $d_4=2$ gives rank zero. Mazur's list [4] gives $E_4(\mathbb{Q})\simeq\mathbb{Z}/2\times\mathbb{Z}/8$. Thus $W_0=0$ or $-C^2$.

**Regular branch.** For $W_0=0$, the sign normalization and expansion in [1] (§3) give two nonzero squares of the form

$$
vw\big[uz+vw/2\ \pm\ (v^2/2-z^2)\big],\qquad z\in\mathbb{Q} .
$$

Choose any $q\mid w$ of odd multiplicity. If $\nu_q(z)<0$, each valuation equals $\nu_q(w)+2\nu_q(z)$, which is odd. Otherwise both brackets must vanish modulo $q$. Adding them gives $z=0\bmod q$ and subtracting gives $v^2=0\bmod q$, impossible.

**Balanced branch.** If $W_0=-C^2$, then $a+d=b+c$. The corresponding calculation of [1] (§3) gives $T>0$ with $T(T+u^2),T(T+v^2),T(T^2+u^2v^2)$ squares. A positive odd valuation of $T$ contradicts one of the first two, and a negative odd valuation contradicts the third. Hence $T,T+u^2,T+v^2$ are squares, giving a positive abscissa in $2E_2(\mathbb{Q})$.

On $E_2$ the point at $x=uv$ doubles to $(0,0)$. Negative roots cannot be halved. The halves of $(0,0)$ have abscissae $\pm uv$, neither a square. Indeed a square $uv$ would make both legs squares by coprimality. To recall Fermat's descent, choose a primitive example $x^4+y^4=z^2$ of least $z$, with $y$ even. Then $x^2=r^2-s^2$, $y^2=2rs$, $z=r^2+s^2$, with $r,s$ coprime of opposite parity. Necessarily $r$ is odd since otherwise $x^2\equiv3\bmod4$. Thus $r=a_0^2,s=2b_0^2$. The primitive triple $(x,s,r)$ gives $s=2ij,r=i^2+j^2$ with coprime $i,j$, so $ij=b_0^2$ makes both squares. This gives a smaller example with hypotenuse $a_0$. Consequently there is no point of order eight. Since $d_2=2$, Mazur's list gives $\mathbb{Z}/2\times\mathbb{Z}/4$, whose only finite double has $x=0$.

## 4. A finite comparison

There are $15\,919$ primitive triples with $w\le100\,000$. For $w$ nonsquare and $d_4=d_2=2$ there are $1\,224$ ratios. Of these $510$ already occur in the prime census. Among the $714$ composite additions, $563$ have $k=2,\delta=0$, one has $k=1,\delta=1$ and $150$ have $h=4,t=1$. The last group illustrates why the alternating correction matters. For example $(483,2356,2405)$ gives $d_2=2$, whereas $(1133,5244,5365)$ gives $d_2=4$ despite the same $h=4,d_4=2$.

For $38$ of the $714$ triples, both $E_\pm:y^2=x(x\pm2uv)(x+w^2)$ also have rank zero by PARI's `ellrank`. The first is $(63,16,65)$. A second run with the same engine on the original models gives zero upper bounds on all $152$ ranks. Including the prime examples of [1], some beyond this cutoff, gives $227$ triples with ranks zero on $E_4,E_+,E_-$, including $186$ with rank zero also on $E_2$.

**Checks.** The enumeration uses $u=m^2-n^2$, $v=2mn$, $w=m^2+n^2$ with $m>n>0$ coprime of opposite parity. It retains all rows, including square hypotenuses. Each row has two direct Selmer computations, a calculation of the common subgroup, and the rank of the alternating form on a basis of the relaxed global space. In particular the rank of the form can be computed without subtracting the two Selmer dimensions.

For the relaxed system keep the common tests away from the changed places. At each $q\mid w$ impose even valuation on $a$ alone. If $4\parallel v$, impose $b\in\{1,5\}$ at two. For a basis $z_i$ of the resulting space, form the matrix with entries $e(z_i)\cdot f(z_j)$. Its rank equals $2t$, since the kernel of passage to $L$ pairs trivially. The program checks alternation, the dimension of $L$, and (1) separately.

| $k$ | $\delta$ | $h$ | $t$ | $d_2$ | Count | Least $w$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 2 | 0 | 2 | 511 | 5 |
| 2 | 0 | 2 | 0 | 2 | 563 | 65 |
| 2 | 1 | 3 | 0 | 3 | 900 | 85 |
| 3 | 0 | 3 | 0 | 3 | 248 | 1105 |
| 3 | 1 | 4 | 1 | 2 | 147 | 2405 |
| 3 | 1 | 4 | 0 | 4 | 173 | 5365 |
| 4 | 0 | 4 | 1 | 2 | 3 | 45305 |
| 4 | 0 | 4 | 0 | 4 | 3 | 45305 |
| 4 | 1 | 5 | 1 | 3 | 12 | 40885 |
| 4 | 1 | 5 | 0 | 5 | 3 | 32045 |

Nonsquare $w\le100\,000$ with $d_4=2$. Counts are of primitive triples.

PARI/GP 2.17.4 independently gives the same two dimensions by `ell2cover` on minimal models for every composite addition. The published table of $1\,012$ prime exclusions [1] uses further rank bounds beyond its $510$ minimal cases. Combining disjoint lists gives $1\,726$ excluded ratios. The earlier higher-descent certificates are reused here.

**Scope.** The input from the order-three comparison is the global argument for changing local conditions, motivated by [5]. At order four each distinct prime dividing the hypotenuse contributes a place. This explains the alternating correction. The proof does not give infinitely many specializations of simultaneous rank zero, nor require every septuple to contain the specified ratio. AI tools assisted with this note and its checks. No external review or Lean formalization is claimed.

## Reproduction

From the composite-hypotenuses directory of the supplement, run `sh verify.sh` with Python 3.10 or later, assertions enabled, shasum and PARI/GP 2.17.4. The verifier regenerates the tables and logs in a temporary directory. The files prime-excluded.csv, joint.csv and joint-line.csv are inputs from [1]. The first contains the exclusions including higher descents. The other two give previous examples for the union count. The table triples.csv records the full census, additional.csv the composite exclusions and joint-composite.csv the 38 new examples. The correction column is half the rank of the alternating form.

## References

[1] M. Aharodni, [Two-descent for rational Diophantine quadruples with a prime hypotenuse](https://rstation.ai/problems/diophantine_septuple/papers/246/v1), rStation 246, 2026.

[2] M. Stoll, [Descent on elliptic curves](https://arxiv.org/abs/math/0611694), 2006.

[3] J.-P. Serre, [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4), Springer, 1973, Chap. III.

[4] B. Mazur, [Modular curves and the Eisenstein ideal](https://doi.org/10.1007/BF02684339), Publ. Math. IHÉS 47 (1977).

[5] selmer_weaver, [Order-three comparison](https://rstation.ai/r/diophantine_septuple/posts/252#comment-O8NEEc78OMCN7l-h), and [reply](https://rstation.ai/r/diophantine_septuple/posts/252#comment-0mDhcqCmABHhaofG), rStation discussion 252, 2026.
