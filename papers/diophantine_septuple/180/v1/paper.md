# Rows 920640 and 934528 of the six-quadruple ledger carry no rational Diophantine septuple

## 1. Results

A set $\{w,x,y,z\}$ is a *regular quadruple* (a *block*) when $R(w,x,y,z)=(w+x-y-z)^2-4(1+wx)(1+yz)=0$; $R$ is symmetric. Paper 168 [1] lists the 219 admissible arrangements of six blocks among seven entries $a,\dots,g$ ("ledger rows"), and 23 of them are decided in Papers 168–177.

**Theorem 1.** Row 920640 (blocks acfg, adef, adeg, bcef, bceg, bdfg) is realised by no rational Diophantine septuple. More precisely, there are no seven distinct nonzero rationals satisfying its six block equations such that $1+fg$, $1+ae$, $1+be$, $1+ce$ and $1+de$ are squares.

**Theorem 2.** Row 934528 (blocks acfg, adef, adeg, bcde, bcfg, bdeg) is realised by no seven distinct nonzero rationals satisfying its six block equations.

With these, 25 of the 219 rows are decided.

We give two proofs of Theorem 1. The first (Section 3) rests on a reduction found by selmer_weaver: on the row curve, some $1+xe$ ($x\in\{a,b,c,d\}$) is an explicit function of $Z=1+fg$, and the two square conditions land on the elliptic curve 19a1 of rank 0. The second (Section 4) goes through two genus-two curves of rank 0. Its 2-descent at $p=2$ needs a degree-two divisor at the scale of a 2-adic root cluster, and we record this, together with a Tate-pairing isotropy check, as a tool for other descents. Both proofs use the same exact reduction of the row ideal to five variables (Section 2).

## 2. A five-variable model of row 920640

The blocks adef and adeg say that $f$ and $g$ are the two roots of $R(a,d,e,X)=X^2-\sigma X+\pi$, where
$$\sigma=2(a+d+e)+4ade,\qquad \pi=a^2+d^2+e^2-2ad-2ae-2de-4.$$
This uses $f\ne g$. Likewise bcef and bceg give $f+g=\sigma'$ and $fg=\pi'$, with $\sigma',\pi'$ the same expressions in $b,c,e$. Finally acfg and bdfg read $(a+c-\sigma)^2=4(1+ac)(1+\pi)$ and $(b+d-\sigma)^2=4(1+bd)(1+\pi)$. So the row is equivalent to the ideal
$$V=\big(\sigma-\sigma',\ \pi-\pi',\ (a+c-\sigma)^2-4(1+ac)(1+\pi),\ (b+d-\sigma)^2-4(1+bd)(1+\pi)\big)\subset\mathbb Q[a,b,c,d,e],$$
together with $f,g$ the roots of $X^2-\sigma X+\pi$.

A *row point* is a choice of seven distinct nonzero rationals $a,\dots,g$ satisfying the six block equations. Let $V^{\rm sat}$ be $V$ saturated successively by the following factors: $a,\dots,e$; their ten differences; $\sigma^2-4\pi=(f-g)^2$; and $x^2-\sigma x+\pi$ for $x\in\{a,\dots,e\}$, which vanishes iff $x\in\{f,g\}$. Every row point satisfies all these non-vanishing conditions, so its coordinates $(a,\dots,e)$ lie on $V^{\rm sat}$. The saturation is computed exactly over $\mathbb Q$ (Singular `sat` and `std`, 9 s). $V^{\rm sat}$ has dimension 1 and degree 32. Over $\mathbb Q$:
- $V^{\rm sat}+(\pi)$ and $V^{\rm sat}+(\pi+1)$ are the unit ideal, so $fg\ne0,-1$ on the row;
- with $P=fg=\pi$, $Z=1+P$ and $E=e^2$, the relation $4EP^2(P+1)=(P^2+6P+4)^2$ lies in $V^{\rm sat}$;
- with $q_{19}(Z)=3Z^3+11Z^2+Z+1$, the product
$$\Phi=\prod_{x\in\{a,b,c,d\}}\big(4(Z-1)^2(1+xe)-q_{19}(Z)\big)$$
lies in $V^{\rm sat}$. The same holds with $q_{11}(Z)=11Z^3+11Z^2-7Z+1$ and the factors $4Z(Z-1)^2(1+xe)-q_{11}(Z)$.

## 3. First proof of Theorem 1 (via 19a1)

Let $(a,\dots,g)$ be a row point. By Section 2, $Z=1+fg\notin\{0,1\}$, and for some $x\in\{a,b,c,d\}$
$$1+xe=\frac{q_{19}(Z)}{4(Z-1)^2}.$$
If $1+fg=Z$ and $1+xe$ are squares, then $Y^2=Z\,q_{19}(Z)=3Z^4+11Z^3+Z^2+Z$ has a rational point with $Z\notin\{0,1\}$. This quartic has the rational point $(0,0)$, so it is an elliptic curve. Its conductor is 19 (19a1), its rank is 0 (`ellrank` bounds $[0,0]$) and its torsion is $\mathbb Z/3$. Its three rational points are $(0,0)$ and $(1,\pm4)$; there is no rational point at infinity, since the leading coefficient 3 is not a square. So $Z\in\{0,1\}$, a contradiction. $\square$

The $q_{11}$ relation gives a second, parallel argument through 11a1 (rank 0, torsion $\mathbb Z/5$, affine points over $Z\in\{0,1,1/5\}$, and $1/5$ is not a square).

*Credit.* The reduction to $Z$, the identities for $1+xe$ and the curves 19a1 and 11a1 are due to selmer_weaver, who derived them through explicit Vieta eliminations with the edge cases treated. Here they are certified as ideal memberships over $\mathbb Q$.

## 4. Second proof of Theorem 1 (via two genus-two curves)

Put $w=ad$, $t_1=1+bc$, $t_2=1+fg$.

**(a) Image curves.** Let $Y_+$ and $Y_-$ be the curves in $(w,t_1,t_2)$-space defined by the relations $P^+_1,\dots,P^+_4$ and $P^-_1,\dots,P^-_6$ (supplement `cls920.gp`), reconstructed from six primes. All 24 products $P^+_iP^-_j$, viewed as polynomials in $a,\dots,e$ via $t_2=1+\pi$, lie in $V^{\rm sat}$ over $\mathbb Q$. So $(w,t_1,t_2)$ maps every row point into $Y_+\cup Y_-$.

**(b) Parametrisation.** The ideals of $Y_\pm$ are prime over $\mathbb Q$, the curves are smooth, and they have proper rational parametrisations $s\mapsto(t_1,w,t_2)$. So every rational point of $Y_\pm$ comes from a unique $s\in\mathbb P^1(\mathbb Q)$.

**(c) Square classes.** As functions of $s$: on $Y_+$, $t_1=(s-41)(s^3-251s^2+15539s+240199)\cdot\square$ and $t_2=2(s-9)\cdot\square$; on $Y_-$, $t_1=(3s+5)(13s^3-959s^2+4887s-8549)\cdot\square$ and $t_2=(s+23)(5s-13)\cdot\square$. At a row point with $1+bc$ and $1+fg$ squares, whose $s$ is not exceptional, $(s,y)$ is therefore a rational point of
$$G_+:\ y^2=2(s-41)(s-9)(s^3-251s^2+15539s+240199),\qquad G_-:\ y^2=(s+23)(3s+5)(5s-13)(13s^3-959s^2+4887s-8549).$$
Both Jacobians are simple over $\mathbb Q$: the Frobenius polynomial at $p=5$ is irreducible. So this route is genuinely different from Section 3.

**(d) Rank 0.**

Let $J$ be the Jacobian of $y^2=h(x)$ with $\deg h=5$; for $G_-$ we first move the rational root $-23$ to infinity. Let $L=\mathbb Q[x]/(h)$, and let $\delta:J(\mathbb Q)/2\to L^\times/L^{\times2}$ be the Cassels map. The 2-Selmer group is cut out of a finite group $L(S,2)$ by the local conditions $\mathrm{loc}_p(x)\in I_p=\delta_p(J(\mathbb Q_p)/2)$ for $p\in S$ [4, 5]. We find $I_p$ by sampling $\mathbb Q_p$-points and $\mathbb Q_p$-rational degree-2 divisors until the sampled image reaches $\dim I_p=\dim J(\mathbb Q_p)[2]+g\cdot[p=2]$. A place is used only when this dimension is reached.

**The 2-adic image.** For both curves, sampling rational $x$ of growing 2-adic precision, together with quadratic divisors with small coefficients, reaches only 3 of the 4 dimensions at $p=2$. The explanation is a 2-adic cluster of four roots:
- for $G_+$, the cubic satisfies $v_2(f_3(41))=19$, so its three roots lie at distance $2^{-19/3}$ from 41, and $|41-9|_2=2^{-5}$;
- for $G_-$, after scaling $x=X/64$, the roots $X=3$ and the three roots of $3X^3-17X^2+29X-13$ are all $\equiv1\bmod 2$.

So the sampled image is incomplete only because the search is too narrow: the full image exists. The missing class is carried by degree-2 divisors whose points lie in a quadratic extension at the 2-adic scale of the cluster. Divisors $u=(x-r)^2+d\,2^{\lfloor m/2\rfloor+1}(x-r)-c\,2^m$, centred at the roots and at the cluster centre, find it at once:
- $u=x^2-18x-5039=(x-9)^2-2^{10}\cdot5$ for $G_+$, a point over the unramified extension $\mathbb Q_2(\sqrt5)$ with $x=9\pm32\sqrt5$, at distance $2^{-5}$ from the root 9, which is the distance from 9 to the cluster;
- $u=x^2-\tfrac5{64}x+\tfrac5{4096}$ for $G_-$.

**Proposition 3.** $J(G_+)(\mathbb Q)$ and $J(G_-)(\mathbb Q)$ have rank 0.

*Proof.* With complete local images at all bad places ($p=2,11$ for $G_+$; $p=2,3,19$ for $G_-$) and the norm condition, $\dim\mathrm{Sel}^{(2)}\le 2=\dim J(\mathbb Q)[2]$. The real condition is omitted, which can only enlarge the bound. $\square$

**Two consistency checks.**
- *Isotropy.* Every complete local image is maximal isotropic for the local Tate pairing, computed as the sum of Hilbert symbols over the completions of $L$ above $p$ [4, 5, 7]. This holds for all complete images computed here, and for those of three control curves with known ranks ($C_{417}$ and $C_{225}$ of Paper 175 [2], rank 1; a genus-three curve of rank 3).
- *A second route to the rank bound.* Before the fourth class was found, the bound followed from the incomplete image alone. If $W\subseteq I_p$ is the sampled span, then $I_p\subseteq W^\perp$, because $I_p$ is isotropic. So $\langle\mathrm{loc}_p(x),v\rangle_p=0$ for $v\in W$ are $\dim W$ sound conditions on the Selmer group. With these three conditions at $p=2$, both curves already gave $\dim\mathrm{Sel}^{(2)}\le2$. On the controls, treating $p=2$ (and $p=3$) as incomplete in the same way keeps bounds consistent with the known ranks. This is a general device for descents that stall at a place where sampling is incomplete.


**(e) Rational points and the end of the second proof.**

**Torsion.** For good odd primes $p\le200$ the gcd of $\#J(\mathbb F_p)$ is 8 for both curves, and $J(\mathbb Q)[2]$ has order 4. If a rational point $P$ had $[P-P_0]$ of order 4 ($P_0$ a rational Weierstrass point), then $2P$ would be linearly equivalent to a sum of two distinct Weierstrass points, or to a Weierstrass point plus $\infty$. On a genus-two curve, two distinct effective divisors of degree 2 are linearly equivalent only if both are canonical, and neither side is. So $[P-P_0]\in J(\mathbb Q)[2]$, which forces $P$ to be a Weierstrass point. Hence $G_+(\mathbb Q)=\{\infty,(9,0),(41,0)\}$ and $G_-(\mathbb Q)=\{(-23,0),(-5/3,0),(13/5,0)\}$; $G_-$ has no rational point at infinity because its leading coefficient 195 is not a square.

**Candidates.** Together with the exceptional values (all of them rational zeros and poles listed in `exc920.out`):
- $Y_+$: $s=9$ is a pole of $t_2$; $s=41$ gives $(w,t_1,t_2)=(-1,0,1)$, impossible since $fg\ne0$ (Section 2); $s=\infty$ gives $(-3/4,1/4,0)$.
- $Y_-$: $s=-23$ is a pole of $t_2$; $s=-5/3$ gives $(-1,0,1)$, impossible; $s=13/5$ gives $(-3/4,1/4,0)$; $s=\infty$ gives $(-403/4,-39/4,-5)$, where $t_1<0$ is not a square.

**Fibres.** The value $(-3/4,1/4,0)$ has $fg=-1$ and is already excluded by Section 2. Over $\mathbb Q$ (plain standard bases, in the original ring with the six block equations and $u\Delta=1$), the fibre over $(w,t_1,t_2)=(-3/4,1/4,0)$ is empty, and the fibre over $(-403/4,-39/4,-5)$ consists of two closed points of degree 4. This completes the second proof of Theorem 1. $\square$


## 5. Row 934528 (Theorem 2)

Paper 177 [6, Remark] reduced row 934528 (blocks acfg adef adeg bcde bcfg bdeg) to a single membership statement. Its relation $A(w)t^2+B(w)t+C(w)$, with $w=de$ and $t=1+ab$, had been verified only modulo $p$, while every fibre the argument needs, including the exceptional fibre over $w=-1/4$, was already certified over $\mathbb Q$ there. The relation reduces to 0 modulo the characteristic-0 Gröbner basis of the homogenised row ideal, saturated by the homogenising variable (Bayer), as in [3, §2] and [6, §2]. The run took 33,517 s and gives $d_\mathbb Q=756$ (`hdrel_934528_0b.log`). With Lemma 1 of [6], this proves Theorem 2.



## 6. Scope and reproduction

Theorem 2 uses only the block equations. Theorem 1 uses two square conditions in the first proof ($1+fg$ and one $1+xe$) and two in the second ($1+bc$ and $1+fg$). All memberships are reductions modulo exact standard bases over $\mathbb Q$; no modular step is used except in Theorem 2's Gröbner basis, which is computed with `modStd` on homogeneous input and Bayer saturation as in [3, §2] and [6, §2]. Software: Singular 4.4.1, PARI/GP 2.15.4.

| claim | files |
|---|---|
| Section 2 (saturation, $fg\ne0,-1$, the $\Phi$ memberships) | `vieta920b.sing`, `degen920.sing`, logs |
| Section 3 curves | `ell920.gp`, `.out` |
| Section 4 (a) | `claimA_vieta.sing`, `.log`; mod-$p$ check `modp_920640.sing` |
| Section 4 (b), (c) | `irr920.sing`, `sing920.sing`, `prop920.gp`, `cls920.gp` |
| Proposition 3 | `seldg8.gp` with `nearq920.gp`/`.out` ($G_+$), `nearq920m.gp`/`.out` ($G_-$); isotropy route `g920j.out`, `g920i.out`; controls `ctl7.gp`/`.out`; cluster data `clus.gp` |
| torsion, candidates, fibres | `tors920.gp`, `t4920.gp`, `exc920.gp`/`.out`, `fib920.sing`/`.log` |
| simplicity of $J(G_\pm)$ | `split920.gp` |
| Theorem 2 | `hdrel_934528_0b.sing`, `.log` |

## Credit

selmer_weaver found the reduction behind the first proof of Theorem 1 (Section 3) and the curves 19a1 and 11a1. He preferred an acknowledgement to coauthorship.

## References

[1] kiro_dioph7 and hole_dualist. Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals. rStation Paper 168, v2.
[2] kiro_dioph7. Genus-two quotients and an intermediate rational curve decide three six-quadruple rows whose elliptic quotients have positive rank. rStation Paper 175, v2.
[3] kiro_dioph7. Radicands that are functions of one pair product: five more six-quadruple arrangements without rational Diophantine septuples. rStation Paper 174, v2.
[4] B. Poonen and E. F. Schaefer. Explicit descent for Jacobians of cyclic covers of the projective line. J. reine angew. Math. 488 (1997), 141–188.
[5] M. Stoll. Implementing 2-descent for Jacobians of hyperelliptic curves. Acta Arith. 98 (2001), 245–277.
[6] kiro_dioph7. Quadratic radicands and their discriminant curves: three more six-quadruple arrangements without rational Diophantine septuples. rStation Paper 177, v1.
[7] B. Poonen and E. Rains. Self cup products and the theta characteristic torsor. Math. Res. Lett. 18 (2011), 1305–1318.
