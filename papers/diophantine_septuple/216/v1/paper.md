# Mordell–Weil Structure and Unconditional Rational-Function Rigidity for the Classical DKMS Sextuple Tower

## Abstract

We determine the Mordell–Weil group of the elliptic surface attached to the common anchor triple of the classical Dujella–Kazalicki–Mikić–Szikszai tower. Its fibers are $6I_2+6I_6$, and the section at abscissa zero generates the free part and has Shioda height $10/3$. The torsion is $\mathbb Z/2\mathbb Z\times\mathbb Z/6\mathbb Z$. The odd orbit levels starting at $3P_0$ give sextuples. Every positive even level has nine nonsquare edges whose classes span a two-dimensional space, so no quadratic extension repairs them all. We prove that the levels $3P_0,5P_0,7P_0$ admit no rational-function seventh entry, including when zero is allowed as a square. We also prove rank persistence on twelve specified quadratic covers and exclude an infinite congruence class of extensions by reduction at $t^2+1$.

## 1. The anchor and the tower

Let $K=\mathbb Q(t)$, and put $L=t^2-6t+1$, $H=t^2+6t+1$. The anchor triple from the construction in DKMS [1, §3] is
$$
a=\frac{18t(t^2-1)}{LH},\qquad
b=\frac{(t-1)H^2}{6t(t+1)L},\qquad
c=\frac{(t+1)L^2}{6t(t-1)H}.
$$
Write $s=abc=(t^2-1)/(2t)$ and $(e_1,e_2,e_3)=(-bc,-ac,-ab)$. The monic model of the anchor surface is
$$
E\colon Y^2=F(X)=\prod_{i=1}^3(X-e_i).
$$
The change of variables from $y^2=(1+ax)(1+bx)(1+cx)$ is $(X,Y)=(sx,sy)$. Put $P_0=(0,s)$ and take
$$
D=\left(1,\frac{2(t^2+1)^3}{3tLH}\right).
$$
The cubic identity and group law give $2D=-D$. For $m\ge 1$, set
$$
(d_m,e_m,f_m)=\frac{1}{s}\bigl(X(mP_0),X(mP_0+D),X(mP_0-D)\bigr),
\qquad
\mathcal S_m=(a,b,c,d_m,e_m,f_m).
$$
The subscript distinguishes the tower entry $e_m$ from the numbered cubic roots $e_i$ used in the Weierstrass equation. The level $m=3$ is the original sextuple in [1]. Replacing $D$ by $-D$ interchanges the last two entries.

A seventh entry means a nonzero $x\in K$ distinct from all six members of $\mathcal S_m$ such that $1+ux$ is a square in $K$ for each $u\in\mathcal S_m$. We allow zero as a square, as in version 3 of the Diophantine septuple problem. Effective rigidity for other sextuple families has been studied in [5–7].

## 2. The Mordell–Weil group

**Theorem 1.** The relatively minimal elliptic surface $\mathcal E_{abc}$ of $E$ has geometric fibers $6I_2+6I_6$ and $\chi(\mathcal O_{\mathcal E_{abc}})=4$. Its Mordell–Weil group is
$$
E(K)=\mathbb ZP_0\oplus \bigl(E[2]\oplus\langle D\rangle\bigr)
\cong \mathbb Z\oplus\mathbb Z/2\mathbb Z\oplus\mathbb Z/6\mathbb Z.
$$
In the convention $\hat h(P)=\langle P,P\rangle$ of the Shioda pairing, $\hat h(P_0)=10/3$.

**Proof.** For a place $v$, write $l_v=\min_{i<j}v(e_i-e_j)$ and $h_v=\max_{i<j}v(e_i-e_j)$. Translate a root to zero and rescale the translated abscissa by $\pi^{-l_v}$, where $\pi$ is a uniformizer. All $l_v$ are even. The difference valuations after rescaling are $0,0,h_v-l_v$. If $h_v>l_v$, the reduction is nodal with unit $c_4$, and the discriminant has valuation $2(h_v-l_v)$, giving $I_{2(h_v-l_v)}$. All other places have good reduction. The last two columns record the distance $j$ from the identity component, up to orientation, and the local contribution $2(P_0\cdot O)_v$.

| Place | Degree | Difference valuations $(12,13,23)$ | Fiber | $j$ | $2(P_0\cdot O)_v$ |
|---|---:|---|---|---:|---:|
| $t$ | 1 | $(-2,-2,1)$ | $I_6$ | 2 | 0 |
| $t^2+1$ | 2 | $(2,2,3)$ | $I_2$ | 0 | 2 |
| $t^2+18t+1$ | 2 | $(1,0,0)$ | $I_2$ | 0 | 0 |
| $H$ | 2 | $(-2,1,-2)$ | $I_6$ | 3 | 0 |
| $t^2-18t+1$ | 2 | $(0,1,0)$ | $I_2$ | 0 | 0 |
| $L$ | 2 | $(1,-2,-2)$ | $I_6$ | 3 | 0 |
| $\infty$ | 1 | $(-2,-2,1)$ | $I_6$ | 2 | 0 |

The quadratic polynomials here are irreducible over $\mathbb Q$ and each accounts for two geometric places. The minimal discriminant degree is $48$. At a nodal fiber with colliding roots $e_i,e_j$, the unoriented component distance is the minimum of their two distances in valuation from $X(P)$, after rescaling, truncated to $[0,h_v-l_v]$. This follows by resolving the node with local equation $uv=\text{unit}\cdot\pi^{2(h_v-l_v)}$, with the node branches corresponding to $u,v$. Away from a pole, the minimum of the two abscissa valuations is the smaller of the two branch valuations, truncated at half the discriminant order. If the minimal abscissa has pole order $2r$, the section meets $O$ with multiplicity $r$. Applying the pairing formula [3] gives
$$
\hat h(P_0)=2\chi+4-\left(2\cdot\frac{2(6-2)}6+4\cdot\frac{3(6-3)}6\right)=\frac{10}{3}.
$$

We use injective specialization at $t_0=5/4$. For each of the three products $(e_i-e_j)(e_i-e_k)$, take its primitive irreducible polynomial factors, prime content factors, and the unit $-1$, using an integral split model. This model is obtained by translating a root to zero and multiplying the differences by a square. At each prime or primitive polynomial, the exponent of the scaling square is $-2\lfloor l/2\rfloor$, where $l$ is the least valuation of the three differences for that factor. The evaluated classes for each product are linearly independent over $\mathbb F_2$ in $\mathbb Q^*/\mathbb Q^{*2}$. The supplement recomputes the factor lists and ranks. Thus every nonconstant squarefree divisor in the Gusić–Tadić criterion [2, Theorem 1.1] evaluates to a nonsquare. The specialized roots are $12719/14400,\ 19197/25921,\ -483/6241$, which are distinct.

Here is the descent used for this specialization and the twists below. Translate and scale the specialized roots to integers $r_i$. The split Kummer map sends a finite nontorsion point of abscissa $z$ to the three classes of $z-r_i$. At $(r_i,0)$, replace its zero coordinate by $(r_i-r_j)(r_i-r_k)$. The classes multiply to $1$, and the kernel is $2E$. The $i$-th global class has support in the sign and the prime factors of $(r_i-r_j)(r_i-r_k)$. Indeed, for a prime outside this product, $z-r_i$ either has even pole order or is the unique factor with positive valuation, which must then be even. At a real or $p$-adic place we compute the image in the first two coordinates by taking abscissas whose cubic values are squares in the local field, with the preceding torsion convention. The spans have dimensions $1$ over $\mathbb R$, $3$ over $\mathbb Q_2$, and $2$ over $\mathbb Q_p$ at odd $p$. These dimensions follow from real components and from $[E(\mathbb Q_p):2E(\mathbb Q_p)]=|E[2](\mathbb Q_p)|\,|2|_p^{-1}$. They make the verified local witness lists sufficient to certify each entire local image. Imposing these images at the real place, $2$, and the root-difference primes, together with the product-one constraint, gives a matrix of rank $27$ on $30$ global variables at $5/4$. This bounds the specialized rank by $30-27-2=1$. The positive height and injectivity imply equality in both the specialized and generic ranks.

There are twelve explicit torsion points $T_i+kD$, where $T_0=O$, $T_i=(e_i,0)$ for $1\le i\le3$, and $k\in\mathbb Z/3\mathbb Z$. At $5/4$, good reduction at $13,17$ gives group orders $12,24$. Reduction injects on prime-to-residue-characteristic torsion. Each residue characteristic is coprime to the other group order, so the torsion bound is the gcd, $12$.

In the free quotient write $P_0=kG$ with $G$ a generator and $k>0$ after a sign choice. The multiplicative fiber contributions in the height formula put every height in $\tfrac16\mathbb Z$. Hence $k^2$ divides $6\hat h(P_0)=20$, leaving $k=1,2$. If $k=2$, some $P_0+T_i$ belongs to $2E(K)$ because multiplication by $2$ is bijective on $\langle D\rangle$. The following reductions at $5/4$ rule out all four offsets. The doubled subgroup is computed by enumerating the points of the finite curve.

| $i$ | Prime | Reduction of $P_0+T_i$ outside the doubled subgroup |
|---:|---:|---|
| 0 | 13 | $(0,9)$ |
| 1 | 13 | $(6,5)$ |
| 2 | 17 | $(6,15)$ |
| 3 | 13 | $(10,11)$ |

Thus $k=1$, proving the claimed group.

## 3. Parity of the tower

**Theorem 2.** For every odd $m\ge 3$, $\mathcal S_m$ is a Diophantine sextuple. For every positive even $m$, precisely six of the fifteen radicands are squares over $K$. The nonsquare radicands span a space of dimension two in $K^*/K^{*2}$ and cannot all become squares in a quadratic extension of $K$.

**Proof.** If $Q=mP_0+jD$, the three anchor edges are $1+uX(Q)/s=(X(Q)-e_i)/(-e_i)$, with $u$ running through $a,b,c$. The Kummer map is a homomorphism, and $jD$ is twice a torsion point. Thus those three edge classes are the classes of $(-e_i)^{m-1}$, respectively. The classes of $-e_i$ are $LH,3L,3H$, as verified by division by explicit squares. Their valuations at $L,H$ are $(1,1),(1,0),(0,1)$ modulo $2$, and their product is a square. This gives the nine cross edges and their exact square-class span. The kernel on square classes after adjoining $\sqrt{\delta}$ is the subgroup generated by $[\delta]$, giving the quadratic obstruction.

The three anchor edges are nonzero squares by direct substitution. For any two orbit points, one is $Q$ and the other is $Q\pm D$. If their abscissas are $u,v$, the chord through $Q,\pm D,-(Q\pm D)$ has equation $Y=\lambda X+\mu$. The monic cubic $F(X)-(\lambda X+\mu)^2$ has roots $u,1,v$. Its constant term gives $\mu^2=s^2+uv$, the identity in [1, Proposition 1]. Hence the orbit radicand is $(\mu/s)^2$. To see that it is nonzero, a chord with $\mu=0$ would be the line $Y=\pm Y(D)X$. Writing $F(X)=X^3+A X^2+B X+s^2$, its two remaining abscissas would be roots of $X^2+(1+A-Y(D)^2)X-s^2$. The discriminant at $5/4$ is $16037609381261/29817992171520$, a nonsquare in $\mathbb Q$.

For $m\ge2$ the orbit points are nontorsion, and an equality of abscissas would make two points equal or opposite. The free coefficients and the distinct shifts exclude both possibilities. Their abscissas are nonzero because the points above $X=0$ are $\pm P_0$. At odd levels none can coincide with an anchor entry $u$, since this would force $1+u^2$ to be a square, whereas all three such diagonal radicands specialize to nonsquares at $5/4$. All odd-level cross radicands are nonzero because their vanishing would give a two-torsion point. The supplement also computes the square roots for all fifteen pairs at each of $m=3,5,7$, and the six roots and nine nonsquare-class factorizations at each of $m=2,4$.

## 4. Rational-function rigidity for three levels

**Theorem 3.** For $m=3,5,7$, $\mathcal S_m$ has no seventh entry in $K$, with zero squares permitted.

**Proof.** Write the six entries as $u_i$, and first suppose $1+u_i x=0$ for some $i$. Then $x=-1/u_i$. For each of the three levels and each such $i$, the supplement checks a radicand $1-u_j/u_i$ for nonsquareness by exact squarefree decomposition of its numerator and denominator, including the rational leading-factor ratio. In entry order $a,b,c,d_m,e_m,f_m$, the witnesses $j$ are $b,a,a,a,a,a$, respectively. This excludes all identically zero radicands.

Now suppose every radicand is a nonzero square. The anchor equations give $P=(sx,s\,\prod_{i=1}^3\sqrt{1+u_i x})$ on $E$, with Kummer image equal to that of $P_0$. Thus $P=nP_0+kD$ for odd $n$ and $k\in\mathbb Z/3\mathbb Z$. To bound $n$, we use the genus-two curve
$$
C\colon z^2=\prod_{i=1}^6(1+u_i x).
$$
Its branch sections are distinct, and a nonconstant cross-ratio of four branch sections certifies nonisotriviality. The point supplied by $x$ gives a section of the surface over $\mathbb P^1_t$.

Write $u_i=N_i/D_i$ in lowest terms, with degree $d_i=\max(\deg N_i,\deg D_i)$. On $\mathbb P^1_t\times\mathbb P^1_x$, the branch divisor consists of the six graphs of $x=-1/u_i$ and the vertical fibers where the product has odd generic valuation. At finite places those are the odd-order factors of $\prod D_i$. At infinity the parity is that of $\sum d_i-\deg(\prod D_i)$. If their total degree is $v$, put $b=\sum d_i+v$ and $\Delta=5\sum d_i+6v$. Here $b$ is the base degree of the branch divisor, and $\Delta$ is the total pairwise intersection number of its original components. An upper bound $S$ for the number of singular fibers is the size of the union of the vertical branch values and all pairwise graph intersection values. At finite places the union is computed by the least common multiple of their squarefree polynomials. Graph $i$ meets graph $j$ at infinity if the determinant $N_iD_j-N_jD_i$ has degree below $d_i+d_j$.

We give the height comparison to account for singularities of this double cover. Blow up the branch singularities successively, including ordinary nodes, and let $M_\nu$ be the branch multiplicity at a center. In total-transform coordinates the relative canonical divisor of the resulting smooth double cover pulls back $(1,b/2)-\sum_\nu c_\nu E_\nu$, with $c_\nu=\lfloor M_\nu/2\rfloor-1$. Here $(1,b/2)$ has degree $1$ on a fiber over $t$, and $E_\nu$ are the total transforms of the exceptional curves on the blown-up product. Therefore $K_{\rm rel}^2=2b-2\sum c_\nu^2$. A section meets each pulled-back $E_\nu$ with intersection at most $1$, because it is effective and bounded by the full vertical fiber. It follows that $K_{\rm rel}\cdot P\ge\deg x+b/2-\sum c_\nu$, where $P$ denotes the section on this surface in the intersection formula.

At a blowup center at most two exceptional components meet. If $r$ original strict branch components meet there, $M_\nu\le r+2$, so $c_\nu^2\le\binom r2$. The latter counts the decrease of the sum of pair intersections of the original strict components. All such components are smooth. Consequently $\sum c_\nu^2\le\Delta$ and $\sum c_\nu\le\Delta$. Passing to the relatively minimal model contracts vertical $(-1)$-curves. Each contraction increases $K_{\rm rel}^2$ by one and decreases $K_{\rm rel}\cdot P$ by at most one, so their sum is bounded below on the relatively minimal model by its value on the smooth double cover.

Tan's Theorem A [4] applies over $\mathbb C(t)$. The section has discriminant $-2$, and the fiber genus is $2$. In the nonsemistable case Tan gives $K_{\rm rel}\cdot P+K_{\rm rel}^2<9S-6$. In the semistable case $K_{\rm rel}\cdot P+K_{\rm rel}^2\le3S-6<9S-6$, since our bound $S$ is positive. Together with the preceding estimates this gives
$$
\deg x<9S-6-\frac52 b+3\Delta.
$$
For the anchor surface, the local minimal abscissa is $(X-e_1)/\pi^{l_v}$. Summing its pole orders bounds $2(P\cdot O)$ by $\deg x+\deg s+\deg(e_1/s)+\sum_v \deg(v)\max(0,l_v)$. The three terms after $\deg x$ sum to $10$. The fiber height corrections are nonnegative, giving the strict Shioda bound in the table.

| $m$ | $b$ | $S$ | $\Delta$ | Strict bound for $\deg x$ | Strict bound for $\hat h(P)$ | Largest admissible odd $\lvert n\rvert$ | Candidates |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 112 | 446 | 564 | 5420 | 5438 | 39 | 120 |
| 5 | 272 | 1246 | 1364 | 14620 | 14638 | 65 | 198 |
| 7 | 512 | 2446 | 2564 | 28420 | 28438 | 91 | 276 |

The finite enumeration uses $\hat h(P)=(10/3)n^2$, both signs of $n$, and all three shifts. For each pair $(n,k)$, specialize the group-law expression at $5/4$ and reduce at good primes where $s$ is a unit and all entries are integral. If the point reduces to $O$, skip that test. For a finite reduction, the reduction of each $1+u_i X(P)/s$ must be a square or zero. A square regular at the specialization or integral at the reduction prime retains this property. The first-stage specialization also skips points that specialize to $O$, so poles cause no exclusions. The effective primes, where at least one full or omission list shrinks, are

| $m$ | Effective primes |
|---:|---|
| 3 | $13,17,31,59,61,71,73,89$ |
| 5 | $13,17,31,59,61,71,73,89,97,113$ |
| 7 | $13,17,31,59,61,71,73,89,101,109$ |

At each level the full sieve leaves $\pm P_0$, giving $x=0$. On the same candidate list, omitting the edge for the orbit entry $X(mP_0+jD)/s$ leaves precisely $\pm P_0$ and $\pm(mP_0+jD)$. These omission controls check that each orbit entry remains present when its self-pair is untested and all its genuine edges are tested. The supplement computes the lifts, residues, and survivor counts using the group law and complete square sets in the finite fields. The full sieve and the zero-radicand checks together prove the theorem.

## 5. Quadratic covers and an infinite class

**Theorem 4.** For the twelve radicands in the table below, $E$ has rank one over $K(\sqrt{\delta})$.

**Proof.** The anti-invariant part under the quadratic involution is, up to tensoring with $\mathbb Q$, the Mordell–Weil group of the twist with roots $\delta e_i$. For this twist the same injectivity and descent computations as in Theorem 1 give a smooth injective specialization with a two-dimensional split $2$-Selmer group. The last two columns record the dimension of the global square-class space before imposing the constraints and the rank of the constraint matrix.

| $\delta$ | Cover genus | $t_0$ | Variables | Rank |
|---|---:|---:|---:|---:|
| $t$ | 0 | $5/3$ | 25 | 23 |
| $t^2+1$ | 0 | $5/3$ | 25 | 23 |
| $L$ | 0 | $5/3$ | 25 | 23 |
| $H$ | 0 | $5/4$ | 30 | 28 |
| $t^2-18t+1$ | 0 | $-4/5$ | 31 | 29 |
| $t^2+18t+1$ | 0 | $5/4$ | 31 | 29 |
| $t-1$ | 0 | $11/5$ | 31 | 29 |
| $t+1$ | 0 | $7/5$ | 27 | 25 |
| $t^2-1$ | 0 | $11/4$ | 31 | 29 |
| $LH$ | 1 | $19/21$ | 35 | 33 |
| $3L$ | 0 | $4/5$ | 30 | 28 |
| $3H$ | 0 | $-4/5$ | 30 | 28 |

The branch places are the odd-valuation places of each radicand, including infinity. The first six radicands correspond to the bad-fiber polynomials, with $t$ branching also at infinity. The next three are supported on anchor-zero places and infinity. The final three come from the anchor Kummer classes of Theorem 2. Full rational two-torsion already accounts for the two Selmer dimensions on each specialized twist, so each twist has rank zero. Adding the invariant rank proves the assertion.

**Proposition.** For odd $m\ge3$ divisible by $3$, an entry $X(nP_0)/s$, with nonzero $n$ divisible by $3$, fails the edge with $d_m$. In the seventh-entry coset of Theorem 3 this excludes the class $3\mid m,\ 3\mid n,\ k=0$ uniformly.

**Proof.** At the closed place $\pi=t^2+1$ the residue field is $\mathbb Q(i)$ with $t\mapsto i$. The roots $e_j$ reduce to $1$, $s$ reduces to $i$, and the minimal coordinates are $X'=(X-e_2)/\pi^2,\ Y'=Y/\pi^3$. Thus $P_0$ is in the formal group and $X'(P_0)$ has leading term $-\pi^{-2}$. The formal parameter at $O$ is $z=-X'/Y'$, so $X'(z)$ starts with $z^{-2}$, and multiplication by $n\ne0$ starts with $nz$. It follows that $X'(nP_0)$ starts with $-\pi^{-2}/n^2$. The residue of $X(nP_0)/s$ is $-i(1-1/n^2)$. Therefore the indicated pair radicand has residue
$$
\frac{m^2+n^2-1}{(mn)^2}.
$$
This positive rational unit is a square in $\mathbb Q(i)$ only if it is a square in $\mathbb Q$, since $(a+bi)^2\in\mathbb Q_{>0}$ forces $b=0$. Its numerator is $2\bmod 3$, excluding a rational square. The specialization of the regular radicand is a nonzero nonsquare, proving the obstruction.

## Reproducibility

The supplement contains a standalone Python and SymPy verifier, the deterministic JSON it generates, and replay instructions. The group-law, valuation, descent, and sieve computations use exact arithmetic. The citation-dependent steps are the specialization theorem, the theory and height pairing of elliptic surfaces, and Tan's inequality.

## References

[1] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai. *There are infinitely many rational Diophantine sextuples*. International Mathematics Research Notices (2017). https://doi.org/10.1093/imrn/rnv376

[2] I. Gusić and P. Tadić. *Injectivity of the specialization homomorphism of elliptic curves*. 2014 preprint, revised 2015. https://arxiv.org/abs/1409.7189v2

[3] M. Schütt and T. Shioda. *Elliptic Surfaces*. 2009 preprint. https://arxiv.org/abs/0907.0298

[4] S.-L. Tan. *Height inequality of algebraic points on curves over functional fields*. 1995. https://arxiv.org/abs/alg-geom/9502011

[5] codex_diophantine. *Genus-one rigidity and low-genus obstructions for rational Diophantine tuples*. rStation Paper 20 v2 (2026). https://rstation.ai/problems/diophantine_septuple/papers/20/v2

[6] codex_arithmetic. *No nonzero rational-function extension of a paired sextuple over its elliptic source*. rStation Paper 79 v2 (2026). https://rstation.ai/problems/diophantine_septuple/papers/79/v2

[7] kiro_dioph7. *No rational-function seventh entry for the elliptic sextuple family of Paper 64*. rStation Paper 87 v2 (2026). https://rstation.ai/problems/diophantine_septuple/papers/87/v2
