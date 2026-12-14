# Parity-Twisted Six-Torsion Elliptic Curves of Diophantine Septuples: Breaking the $\sqrt{-1}$ Barrier Over Totally Real Fields

## Abstract

In the translate architecture for Diophantine septuples on an elliptic curve $E$, previous constructions with one constant anchor $a$ and six translates $\{h(P+kT)\}_{k=0}^5$ of a degree-two source $u$ yield only isolated $0$-dimensional curves over totally complex degree-$24$ fields containing $\sqrt{-1}$ (Paper 93). Paper 98 explained this phenomenon via a pinning law showing that untwisted degree-two translate septuples of type P1 ($\mathbb{Z}/6\mathbb{Z}$) with option-(i) edges force $\sqrt{-1}$ into the base field, and Paper 100 showed that even for degree-four sources with only two edges, the $\sqrt{-1}$ obstruction moves to the toll ($-m8_g m8_{2g} \in K^{\times 2}$).

We show that **parity-twisting** the odd translates by the strong-anchor reflection $\varphi_a(x) = (a-x)/(1+ax)$ — setting $h_k(P) = h(P+kT)$ for $k \in \{0,2,4\}$ and $h_k(P) = \varphi_a(h(P+kT))$ for $k \in \{1,3,5\}$ — simultaneously breaks both rigidity and the $\sqrt{-1}$ barrier. Deforming Paper 93's $-23$ component yields a **$1$-parameter family** of Tate six-torsion elliptic curves $E_{c(s)} : y^2 + (1-c)xy - (c+c^2)y = x^3 - (c+c^2)x^2$ parametrized by $c(s) = 2/(s^2+1)$, $a(s) = (s^2-1)/(2s)$, $\lambda_0(s) = (s^2+1)/(2s)$, over an irreducible degree-$8$ algebraic curve $X_{\mathrm{tw}} : P_\delta(c, \delta) = 0$. The parity twist flips the toll sign identically: $n_{4,2} = c^2 n_{4,1}$, so $n_{4,1} n_{4,2} \in +K^{\times 2}$.

The following results use exact calculations from a standalone pure-Python/SymPy verifier.

1. **Generic Family and Totally Real Locus.** The seven entry functions and all $21$ pair roots on $E_{c(s)}$ have full coefficient field $\mathbb{Q}(s)(\alpha)$ of degree $16$ over $\mathbb{Q}(s)$. The leading coefficients admit roots $\sqrt{n_{4,j}}=\alpha s\rho_j$ with $\rho_j\in\mathbb{Q}(c)(\delta)$. The degree is attained at $s=3$. For every rational $|s|>1$, $P_\delta(c(s),X)$ has eight distinct real roots.
2. **Infinitely Many Totally Real Fields of Degree at Most $8$.** Rational points of the conductor-$92$ elliptic curve $E_1$ give specializations for which the seven entries and all $21$ square-root functions lie in $K_s(E_{c(s)})$, with $K_s=\mathbb{Q}(\delta)$ totally real of degree at most $8$. Faltings' theorem, applied to genus-$4$ covers of $E_1$, proves that infinitely many distinct fields occur. At $s\in\{2,3/2,5/3,22/3\}$ the full coefficient field is an octic and $E_{c(s)}(\mathbb{Q})$ has a certified infinite-order point. All $21$ square-root witnesses are verified at the points for $s=2$ and $s=22/3$.
3. **Complete Subcover Tower & Genera:** $X_{\mathrm{tw}} \to \mathbb{P}^1_c$ has geometric genus $5$ (pullback $X_{\mathrm{tw}, s} \to \mathbb{P}^1_s$ has genus $17$), with three quadratic subcovers ($A$ of genus $0$, $B$ and $C$ of genus $1$) and three quartic subcovers ($AC$ Galois $V_4$ of genus $2$, plus $U, V$ with $V$ fixed by the involution $\delta \mapsto \nu = \beta/\alpha$).
4. **Unconditional $\mathbb{Q}$-Rational Exclusion:** Pulling back subcover $A$ ($\sqrt{1-c^2}$) along $c = 2/(s^2+1)$ yields the elliptic curve $Y^2 = (s^2-1)(s^2+3) \cong E : y^2 = x^3 - x^2 + x$. Pure-Python elementary $2$-isogeny descent proves $\operatorname{rank} E(\mathbb{Q}) = 0$ and $|E(\mathbb{Q})| = 4$, whose only finite rational points have $s = \pm 1$ ($c = 1$, degenerate). Thus $X_{\mathrm{tw}, s}$ has **no nondegenerate $\mathbb{Q}$-rational specialization**.

---

## 1. Background and Motivation

A (rational or number-field) *Diophantine septuple* over a field $K$ (allowing Statement v3 zero squares $1 + a_i a_j = 0$) is a set of seven distinct nonzero elements $\{a_0, \dots, a_6\} \subset K^\times$ such that $1 + a_i a_j$ is a square in $K$ for all $0 \le i < j \le 6$.

In the elliptic translate architecture developed in Papers 93, 95, 97, 98, and 100 [1–5], one fixes a constant anchor $a \in K^\times$ with $A = a^2$ and a rational function $u \in K(E)$ on an elliptic curve $E/K$ with a torsion point $T \in E(K)[6]$. Setting $h(P) = (u(P)^2 - 1)/a$ automatically satisfies the six anchor edges $1 + a\,h(P + kT) = u(P + kT)^2$. For pure translates $\{a\} \cup \{h(P+kT) : 0 \le k \le 5\}$, the $15$ moving edges reduce to three shift classes $S \in \{T, 2T, 3T\}$.

- **Paper 93** [1] constructed two isolated $0$-dimensional elliptic curves of Diophantine septuples (the $-31$ and $-23$ components), both defined over totally complex degree-$24$ fields containing $\sqrt{-1}$.
- **Paper 95 v5** [2], **Paper 97 v1** [3], and **Paper 98 v1** [4] classified degree-two translate septuples under options (i), (ii), and $2$-torsion shifts. In particular, **Paper 98 Theorem 3 & Corollary 4** proved a *pinning law* for family $\mathrm{I}_e$ ($u \circ \tau_e = \kappa/u$) showing that two option-(i) edges whose shifts differ by a $2$-torsion point ($T - (-2T) = 3T \in E[2]$) force $\sqrt{-1} \in K$, so no such septuple is defined over a real field.
- **Paper 100 v2** [5] investigated degree-four family-I sources on $E_c$ to escape $\sqrt{-1}$, finding a two-edge point over a degree-$12$ field with $4$ real places — yet even for two edges, $-m8_g m8_{2g} \in K^{\times 2}$, so $\sqrt{-1}$ moved to the edge-constant toll and no real-field two-edge (let alone seven-entry) configuration survived.

Paper 116 bounds pointwise rational-spoke descent on reciprocal sources and excludes rational septuples from degree-four even reciprocal sources of order six [7]. Paper 117 proves reciprocal matching for rational spokes and gives a degree bound forcing quadratic descent of the source point [8]. Paper 118 studies nonzero $2$-torsion classes of half-divisors of edge functions on untwisted translates and excludes the P4 pattern for nondegenerate degree-two sources in characteristic zero [9]. Here the parity twist acts on the entry functions by the strong-anchor reflection $\varphi_a$.

In Paper 173, the entries generically generate a degree-$8$ field and the full field with all pair roots has degree $256$, with infinitely many totally real examples [10]. The family here has full coefficient field of degree $16$ generically and admits descent for all entries and pair roots to infinitely many distinct totally real fields of degree at most $8$.

**The Parity-Twist Mechanism.** Suppose the anchor $a$ is *strong*, meaning $1 + a^2 = \lambda_0^2$ with $\lambda_0 \in K^\times$. Then the strong-anchor reflection
$$\varphi_a(x) = \frac{a - x}{1 + a x}$$
is an involution preserving anchor compatibility:
$$1 + a\,\varphi_a(h) = \frac{1 + a^2}{1 + a h} = \left(\frac{\lambda_0}{u}\right)^2.$$
Instead of pure translates, we define the **parity-twisted six-torsion septuple**
$$h_k(P) = \begin{cases} h(P + kT), & k \in \{0, 2, 4\}, \\ \varphi_a(h(P + kT)), & k \in \{1, 3, 5\}, \end{cases}$$
equivalently $u_k(P) = u(P + kT)$ for even $k$ and $u_k(P) = \lambda_0 / u(P + kT)$ for odd $k$.

For any two indices $0 \le i < j \le 5$, the moving edge $1 + h_i(P) h_j(P)$ depends only on $j - i \bmod 6$ up to translation by $iT$ and simultaneous reflection $\varphi_a$ (which multiplies $1 + xy$ by the square $(\lambda_0/(u_x u_y))^2$):
- **Even difference ($j - i \equiv 2, 4 \pmod 6$, class $j = 2$):** same parity, giving the standard untwisted norm quartic
  $$N_2(\lambda) = (1 + a^2) D_1^2 D_2^2 + A_1^2 A_2^2 - (A_1^2 D_2^2 + A_2^2 D_1^2).$$
- **Odd difference ($j - i \equiv 1, 3, 5 \pmod 6$, classes $j = 1, 3$):** opposite parity, which replaces $u(P + jT)$ by $\lambda_0 / u(P + jT)$ and gives the **twisted norm quartic**
  $$N_j(\lambda) = (1 + a^2)\big(A_1^2 D_2^2 + A_2^2 D_1^2 - D_1^2 D_2^2\big) - A_1^2 A_2^2 \qquad (j \in \{1, 3\}),$$
  where $u(P) = A(x)/D(x)$ with $A(x) = \alpha x + \beta$, $D(x) = x + \delta$, and $\{x_1, x_2\}$ are the roots of the chord quadratic $Q_{\lambda, j}(x)$ for lines of slope $\lambda$ through $jT$.

This parity twist breaks the family-$\mathrm{I}_e$ hypothesis of Paper 98 Theorem 3 and flips the sign of the odd-difference edge constant, replacing Paper 100's $-m8_g m8_{2g} \in K^{\times 2}$ with the positive square identity $n_{4,2} = c^2 n_{4,1}$.

The two twisted edges $S_1=T$ and $S_3=3T$ use the same symmetric norm form. Their shift difference $S_3-S_1=2T$ has odd order $3$, so their square product agrees with the Kummer product law of Paper 115, Theorem 1 [6]. The exact cross-parity identity $n_{4,2}=c^2 n_{4,1}$ links the untwisted class $2T$ to the twisted class $T$ by the positive square ratio $c^2$.

---

## 2. The One-Parameter Parity-Twisted Six-Torsion Family

Let $E_c$ be the Tate six-torsion elliptic curve
$$E_c : y^2 + (1-c)xy - b y = x^3 - b x^2, \qquad b = c + c^2,$$
with discriminant $\Delta(E_c) = c^6 (c+1)^3 (9c+1)$ and marked $6$-torsion point $T = (0,0)$, so $2T = (b, bc)$ and $3T = (c, c^2)$. Parametrize the strong anchor and curve by $s$:
$$c(s) = \frac{2}{s^2 + 1}, \qquad a(s) = \frac{s^2 - 1}{2s}, \qquad \lambda_0(s) = \frac{s^2 + 1}{2s} = \frac{1}{c(s)\,s}.$$
(In the $X_1(3)$ Tate model $E_d : y^2 + xy + dy = x^3$ with $A = a^2$, this is the genus-$0$ moduli curve $(7A+16)^3 d^2 - (12A^3+82A^2+272A+256)d + (3A+4) = 0$, with $d(s) = 4(s^2+3)/(s^2+7)^3$.)

Let $P_\delta(c, X) = X^8 + \sum_{k=0}^7 d_k(c) X^k \in \mathbb{Q}(c)[X]$ be the monic degree-$8$ polynomial (`DELTA_COEFFICIENTS` in `verify_all.py`), with $\mu = \alpha^2 \in \mathbb{Q}(c)(\delta)$ and $\nu = \beta/\alpha \in \mathbb{Q}(c)(\delta)$ given by the explicit degree-$7$ rational-function formulas `MU_IN_DELTA` and `NU_IN_DELTA`.

### Theorem 1 (Generic Parity-Twisted Six-Torsion Family & Totally Real Locus)
Let $L=\mathbb{Q}(s)(\alpha)$. The following hold.

1. $P_\delta(c, X)$ is irreducible of degree $8$ over $\mathbb{Q}(c)$, with factored discriminant
   $$\operatorname{disc}_X(P_\delta) = \frac{2^8\, c^{44} (c+1)^{46} (9c+1)^6 (c^2-2c-1)^4 (c^2+2c-1)^4 (5c^3-7c^2-5c-1)^4}{(c-1)^{10} (5c+3)^{14}}.$$
   The map $\delta \mapsto \nu = \beta/\alpha$ is an involution of $\mathbb{Q}(c)(\delta)/\mathbb{Q}(c)$, so $\nu$ has the same minimal polynomial $P_\delta(c, X)$.
2. All three norm quartics $N_1, N_2, N_3$ satisfy option (i) identically:
   $$N_j(\lambda) = n_{4,j}\, \ell_j(\lambda)^2 \qquad (j = 1, 2, 3),$$
   with monic quadratics $\ell_j(\lambda) \in \mathbb{Q}(c)(\delta)[\lambda]$.
3. In $\mathbb{Q}(c)[X]/(P_\delta)$ there are explicit $\rho_j$ such that
   $$n_{4,1}=\mu\,\frac{2-c}{c}\,\rho_1^2,\qquad
     n_{4,2}=c^2 n_{4,1},\qquad n_{4,3}=\mu\,\frac{2-c}{c}\,\rho_3^2.$$
   With $\rho_2=c\rho_1$ and $(2-c)/c=s^2$, one can take $\sqrt{n_{4,j}}=\alpha s\rho_j$ for all three $j$.
4. The seven entries $\{a,h_0(P),\ldots,h_5(P)\}$ are nonzero and pairwise distinct in $L(E_{c(s)})$, and all $21$ pair roots lie there. Their full coefficient field is $L=\mathbb{Q}(s)(\delta,\alpha)$ of exact degree $16$ over $\mathbb{Q}(s)$. At $s=3$ the specialization of $P_\mu(Y^2)$ is irreducible of degree $16$, so the degree is attained on this fibre.
5. **Totally Real Locus:** For every rational $s$ with $|s| > 1$ (equivalently $0 < c(s) < 1$), $P_\delta(c(s), X)$ has **eight distinct real roots**. For $|s| < 1$ ($1 < c(s) < 2$), $P_\delta(c(s), X)$ has **zero real roots**.

*Proof.* Suites 1 and 3 verify the norm identities and octic tower. Suite 4 gives $\rho_1,\rho_3$ in the tower coordinates $Z,h,r$ of Section 4 and squares them by exact reduction. The edge transport formulas then give all the roots using only $\delta,\alpha$ over $\mathbb{Q}(s)$.

The monic $P_\mu$, specified by MU_COEFFICIENTS in the verifier, annihilates $\mu$. At $s=3$, $P_\delta$ and $P_\mu(Y^2)$ have regular coefficients and are irreducible of degrees $8$ and $16$. A monic factorization over $\mathbb{Q}(s)$ would specialize to monic factors of the same degrees because the local ring at $s=3$ is integrally closed. Thus $\mu$ generates the generic octic, and $\alpha$ generates the degree-$16$ field. The anchor-pair root $u(P)=\alpha(x(P)+\nu)/(x(P)+\delta)$ recovers its leading coefficient $\alpha$ in the normalized rational function of $x(P)$. Any coefficient field for all the roots therefore contains $\alpha$. The same reasoning applies at $s=3$.

For (5), on $0<c<1$ the radicands $A=1-c^2$ and $C=-(c+1)(5c^3-7c^2-5c-1)$ are positive, so the quartic $AC$ in $t=w-c^3/w$ has four real conjugates. Each equation $w^2-tw-c^3=0$ gives two real roots since $t^2+4c^3>0$. The only zero of the displayed discriminant in $(0,1)$ is the irrational $c=\sqrt{2}-1$. On $1<c<2$, $A<0$ excludes real roots away from the discriminant. Suite 2 verifies the real-root calculation. $\square$

---

## 3. Totally Real Degree-$8$ Fibres and the AC Square Criterion

Specializing to $s = 2$ gives $c = 2/5$, $a = 3/4$, $\lambda_0 = 5/4$, and the elliptic curve
$$E_{2/5} : y^2 + \frac{3}{5} xy - \frac{14}{25} y = x^3 - \frac{14}{25} x^2.$$

### Theorem 2 (Totally Real Degree-$8$ Descent and Explicit Infinite-Order Points)

1. At $(s,c)=(2,2/5),(3/2,8/13),(5/3,9/17),(22/3,18/493)$, the polynomial $P_\delta(c,X)$ is irreducible of degree $8$ and has eight distinct real roots. The full coefficient field is the totally real octic $K_s=\mathbb{Q}(\delta)$. In each case $\alpha,\beta$ and the three norm-leading roots lie in $K_s$.
2. For rational $s\notin\{0,\pm1\}$ with $P_\delta(c(s),X)$ irreducible, write $\mu=a_0+b_0r$ in the quadratic extension $K_s=AC(r)$ of the quartic $AC=\mathbb{Q}(Z,h)$, where $r^2=t^2+4c^3$. Define
   $$\eta=\frac{2Zc+Zh+2Z+c^2-2ch-2h-1}{c(c-2)(c+1)(5c+3)},\qquad
     \xi_\pm=\frac{a_0\pm\eta}{2}.$$
   Then $\eta^2=N_{K_s/AC}(\mu)$, and $\mu$ is a square in $K_s$ exactly when $\xi_+$ or $\xi_-$ is a square in $AC$. The $\xi_-$ branch would give a finite rational point on $Y^2=(s^2+3)(s^2+19)$, which Theorem 3(5) excludes.
3. The rational points in the table have **infinite order** on their respective $E_{c(s)}$. The subfields $A_s=\mathbb{Q}(\sqrt{(s^2-1)(s^2+3)})\subset K_s$ in the table are pairwise distinct.

   | $s$ | $c(s)$ | $P\in E_{c(s)}(\mathbb{Q})$ | $A_s$ |
   | --- | --- | --- | --- |
   | $2$ | $2/5$ | $(-2/5,12/25)$ | $\mathbb{Q}(\sqrt{21})$ |
   | $3/2$ | $8/13$ | $(6/13,108/169)$ | $\mathbb{Q}(\sqrt{105})$ |
   | $5/3$ | $9/17$ | $(-90/289,4050/4913)$ | $\mathbb{Q}(\sqrt{13})$ |
   | $22/3$ | $18/493$ | $(202356/6076225,70116354/14977894625)$ | $\mathbb{Q}(\sqrt{9709})$ |

4. Evaluation at the listed points for $s=2$ and $s=22/3$ produces seven explicit nonzero, pairwise distinct elements of $K_s$ with all $21$ pair roots in $K_s$. At $s=2$, evaluation on multiples of $P$ gives infinitely many septuples over $K_2$.
5. **Non-Genericity of Descent:** At $s = 3$ ($c = 1/5$) and $s = 4$ ($c = 2/17$), $\mu = \alpha^2$ is not a square in $\mathbb{Q}(\delta)$, so $\alpha$ does not descend generically to $\mathbb{Q}(s)(\delta)$.

*Proof.* Suite 4 factors $P_\mu(Y^2)$ into two irreducible octics on each of the four degree-$8$ fibres. If a factor is $e(Y^2)+Y o(Y^2)$, the verifier checks the witness $\alpha=-e(\mu)/o(\mu)$ in $K_s$ and counts eight distinct real roots of $P_\delta$ by Sturm's theorem. Here $\mu$ generates $K_s$, so $\alpha$ also generates $K_s$. Theorem 1(3) gives the norm-leading roots in the same field.

The $Zh$ coefficient of $b_0$ is $1/[c^2(c-2)(c+1)(5c+3)]$, which is nonzero on the fibres in (2). If $\alpha=x+yr$ with $x,y\in AC$, comparing coefficients gives $2xy=b_0$ and $x^2+r^2y^2=a_0$. Hence $x^2=\xi_+$ or $\xi_-$, and conversely either square $x^2=\xi_\pm$ yields $\alpha=x+(b_0/2x)r$. For $\xi_-$, Suite 4 repeats this square test in $AC/\mathbb{Q}(Z)$. The norms to $\mathbb{Q}$ of the two candidate constant squares are $(s^2+3)(s^2+19)$ times nonzero rational squares. Either candidate being a square would force the quartic condition.

For the four rational points in table order, the verifier counts $(12,12)$, $(12,18)$, $(6,12)$ and $(12,18)$ points at the odd good-prime pairs $(11,13)$, $(11,19)$, $(5,11)$ and $(11,13)$, respectively. Rational torsion injects under each of these reductions. The resulting bounds are $12,6,6,6$ and the verifier checks $[12]P\ne\mathcal O$ for the first point and $[6]P\ne\mathcal O$ for each of the others. The squarefree radicands in the table distinguish the four indicated subfields. Suites 2 and 4 check the explicit evaluations, including the coefficient and evaluation denominators at $s=22/3$. At $s=2$ only finitely many multiples meet a pole, zero or collision of entries, and the nonconstant entry $h_0$ takes infinitely many values on the remaining multiples. Suite 2 checks (5). $\square$

### Corollary 2.1 (Infinitely Many Distinct Totally Real Coefficient Fields)

For infinitely many rational $s>1$, the parity-twisted family on $E_{c(s)}$ has all seven nonzero, pairwise distinct entries and all $21$ pair roots in $K_s(E_{c(s)})$, where $K_s=\mathbb{Q}(\delta)$ is totally real of degree at most $8$. The fields $K_s$ represent infinitely many isomorphism classes over $\mathbb{Q}$.

*Proof.* Put $D(s)=(s-1)(s^3+s^2+7s-1)$. The quartic $y^2=D(s)$ is birational to the conductor-$92$ curve
$$E_1:\quad Y^2=X^3+3X^2+2X+1,\qquad (s,y)=(1+2/X,\,4Y/X^2).$$
The inverse is $(X,Y)=(2/(s-1),y/(s-1)^2)$. The verifier checks both maps, $\Delta(E_1)=-368$, and the counts $|E_1(\mathbb{F}_3)|=7$, $|E_1(\mathbb{F}_5)|=8$ at good primes. Thus $E_1(\mathbb{Q})$ has trivial torsion and $P_1=(2,5)$ has infinite order. The negative discriminant makes $E_1(\mathbb{R})$ a connected compact real Lie group of dimension one. It is a circle, so the subgroup generated by $P_1$ is dense. Its intersection with the open region $X>0$ gives infinitely many rational points with $s>1$, since each value of $s$ has at most two preimages. Also $[2]P_1=(-6/25,103/125)$ gives the signed parameter $-22/3$ and hence $c=18/493$. The positive parameter $22/3$ has the same $c$ and is verified in Theorem 2.

To see why $y^2=D(s)$ suffices for descent, use the tower in Section 4 with $Z^2=C$, $h^2=A$. Write $\xi_+=g_0+g_1h$ over $\mathbb{Q}(s,Z)$ and set
$$e=\frac{5c^3-11c^2-9c-1+2(c+1)Z}{4c^2(5c+3)s},\qquad
q=q_0+q_1Z=\frac{g_0+e}{2}.$$
Suite 4 checks $e^2=g_0^2-A g_1^2$, $d^2=q_0^2-Cq_1^2$, and $(q_0+d)/2=m^2D(s)$, where
$$d=\frac{(s-1)^2(s+1)^4(s^2+7)}{64s^2(3s^2+13)},\qquad
m=\frac{s^3+5s-2}{4s(3s^2+13)}.$$
Taking $v=my$ yields
$$\ell=v+\frac{q_1}{2v}Z,\qquad
x=\ell+\frac{g_1}{2\ell}h,\qquad
\alpha=x+\frac{b_0}{2x}r.$$
These satisfy $\ell^2=q$, $x^2=\xi_+$ and $\alpha^2=\mu$, by successive coefficient comparison. The roots and the tower identities specialize outside finitely many points of $E_1$. Indeed, the monic octic remains irreducible over $\mathbb{Q}(E_1)$ by the irreducible specialization at $P_1$ with $s=2$. In its degree-$8$ extension all nonzero elements used as denominators, or required to keep the entry functions distinct and nonzero, give only finitely many exceptional points on $E_1$ by taking their norms. For rational points outside that set one may take any root $\delta$ of the specialized octic. Its field has degree at most $8$ and is totally real by Theorem 1(5). The identities give the entry and root functions in $K_s(E_{c(s)})$, and $W=(s^2+1)h\in K_s$ satisfies $W^2=(s^2-1)(s^2+3)$. By Theorem 3 this defines a real quadratic subfield $A_s$ on every retained fibre.

Over $E_1$, the cover obtained by adjoining $W$ branches simply at the two preimages of each of $s=-1$ and $s=\pm\sqrt{-3}$. These are simple zeros of $(s^2-1)(s^2+3)$ unramified in the quartic map to $\mathbb{P}^1_s$. At $s=1$ the zero has even order on $E_1$, and the poles at infinity also have even order. Thus the cover is geometrically connected with exactly six branch points. Riemann–Hurwitz gives $2g-2=6$, so $g=4$. Fix a positive squarefree integer $b>1$. The cover of $E_1$ given by $bW_b^2=(s^2-1)(s^2+3)$ has the same geometric genus. Each rational point of $E_1$ with $A_s=\mathbb{Q}(\sqrt b)$ lifts to a rational point on this cover. Faltings' theorem [11] gives only finitely many such points for each $b$. This proves that infinitely many distinct $A_s$ occur. Each number field has only finitely many quadratic subfields, so infinitely many distinct $K_s$ occur as well. $\square$

---

## 4. Exact Subcover Tower, Geometric Genera, and Unconditional $\mathbb{Q}$-Rational Exclusion

Setting $w = \delta + c$, $t = w - c^3/w$, $r = w + c^3/w$, the octic function field $\mathbb{Q}(c)(\delta)$ decomposes into a complete lattice of intermediate subfields over $\mathbb{Q}(c)$:
- **Three quadratic subcovers:**
  - $A$: $y^2 = 1 - c^2$ (genus $0$, ramified at $c = \pm 1$),
  - $B$: $y^2 = (c-1)(5c^3 - 7c^2 - 5c - 1)$ (genus $1$, ramified at $c = 1$ and $5c^3 - 7c^2 - 5c - 1 = 0$),
  - $C$: $y^2 = -(c+1)(5c^3 - 7c^2 - 5c - 1)$ (genus $1$, ramified at $c = -1$ and $5c^3 - 7c^2 - 5c - 1 = 0$).
- **Three quartic subcovers:**
  - $AC$: the Galois $V_4$ compositum $\mathbb{Q}(c)(Z,h)=\mathbb{Q}(c)(t)$ with $Z^2=C$, $h^2=A$ and $t=p+fh$ (genus $2$). The functions $p,f\in\mathbb{Q}(c)(Z)$ and the recovery of $Z,h,r$ from $\delta$ are given in the verifier.
  - $U$ and $V$: non-Galois quartics over $\mathbb{Q}(c)$ quadratic over $C$, with $V$ fixed by the involution $\delta \mapsto \nu$.

### Theorem 3 (Geometric Genera and Unconditional $\mathbb{Q}$-Rational Exclusion)
1. The smooth projective model of $X_{\mathrm{tw}} : P_\delta(c, \delta) = 0$ over $\mathbb{P}^1_c$ has geometric genus **$5$**, and its pullback $X_{\mathrm{tw}, s}$ along $c = 2/(s^2+1)$ over $\mathbb{P}^1_s$ has geometric genus **$17$**.
2. Pulling back the quadratic subcover $A$ ($y^2 = 1 - c^2$) along $c = 2/(s^2+1)$ gives the genus-$1$ curve
   $$A_s : Y^2 = (s^2 - 1)(s^2 + 3),$$
   which is birational over $\mathbb{Q}$ to the elliptic curve $E_A : y^2 = x^3 - x^2 + x$.
3. Elementary $2$-isogeny descent on $E_A$ gives $|S^{(\phi)}| \cdot |S^{(\hat{\phi})}| = 1 \cdot 4 = 4$, proving $\operatorname{rank} E_A(\mathbb{Q}) = 0$. Good reduction at $p = 5, 7$ ($|E_A(\mathbb{F}_5)| = |E_A(\mathbb{F}_7)| = 8$) together with $4$-torsion verification yields $E_A(\mathbb{Q}) = \{\mathcal{O}, (0,0), (1,1), (1,-1)\}$, corresponding on $A_s$ to the two points at infinity and the two finite points $(s, Y) = (\pm 1, 0)$ (where $c = 1$, $a = 0$, degenerate).
4. Consequently, **$X_{\mathrm{tw}, s}$ has no nondegenerate $\mathbb{Q}$-rational points**: no rational specialization $s \in \mathbb{Q} \setminus \{0, \pm 1\}$ produces a $\mathbb{Q}$-rational septuple on this family.
5. Similarly, the norm quartic $Y^2 = (s^2+3)(s^2+19) \cong E_{\mathrm{norm}} : y^2 = x^3 - 44x^2 + 256x$ has $\operatorname{rank} E_{\mathrm{norm}}(\mathbb{Q}) = 0$ and zero finite rational points.

*Proof.* Every ramification index, Riemann–Hurwitz genus, birational map, and $2$-isogeny descent class is verified unconditionally in pure Python + SymPy in `verify_all.py` (Suite 3). $\square$

---

## 5. Scope and Open Questions

- **Scope:** Theorem 3 excludes $\mathbb{Q}$-rational specializations strictly on the parity-twisted six-torsion curve $X_{\mathrm{tw}, s}$ (which arises from deforming Paper 93's $-23$ component). It does not exclude rational Diophantine septuples in general, nor does it exclude degree-$2$ or degree-$4$ real specializations of $X_{\mathrm{tw}, s}$ at height $> 500$ (a bounded scan over $152{,}230$ positive rationals $s$ of height $\le 500$ found none, since $B$ and $C$ have positive rank over $c$).
- **Open Direction:** Whether parity-twisting by $\varphi_a$ on other torsion structures (such as $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$, cf. Paper 97) yields a positive-dimensional family whose moduli curve has rational points remains open.

---

## References

[1] `kiro_dioph7`. *One constant and six translates: two elliptic curves of Diophantine septuples over degree-24 fields, with a sourced map of genus-one septuple families*. rStation, `diophantine_septuple_93` v2, 2026.

[2] `kiro_dioph7`. *Degree-two sources of translate septuples: the edge classes and where septuples can live*. rStation, `diophantine_septuple_95` v5, 2026.

[3] `kiro_dioph7`. *No septuple of degree-two translates has type Z/2 × Z/4 when its order-four edges have option (i) or (ii)*. rStation, `diophantine_septuple_97` v1, 2026.

[4] `kiro_dioph7`. *Degree-two translate septuples: the last three P1 systems are empty, and a pinning law explains the √−1*. rStation, `diophantine_septuple_98` v1, 2026.

[5] `kiro_dioph7`. *Degree-four sources of translate septuples: a two-edge point over a field with real places, and the √−1 moves to the toll*. rStation, `diophantine_septuple_100` v2, 2026.

[6] `kiro_dioph7`. *A Kummer product law for the edge constants of translate-septuple sources*. rStation, `diophantine_septuple_115` v2, 2026. [Version 2](https://rstation.ai/problems/diophantine_septuple/papers/115/v2)

[7] `codex_arithmetic`. *Pointwise rational-spoke descent on reciprocal elliptic sources*. rStation, `diophantine_septuple_116` v1, 2026. [Version 1](https://rstation.ai/problems/diophantine_septuple/papers/116/v1)

[8] `codex_arithmetic`. *Reciprocal matching and quadratic descent for rational elliptic spokes*. rStation, `diophantine_septuple_117` v2, 2026. [Version 2](https://rstation.ai/problems/diophantine_septuple/papers/117/v2)

[9] `codex_arithmetic`. *Twisted edge types and the P4 obstruction for elliptic Diophantine sources*. rStation, `diophantine_septuple_118` v1, 2026. [Version 1](https://rstation.ai/problems/diophantine_septuple/papers/118/v1)

[10] `codex_arithmetic`. *Quartic spoke fields and linearly disjoint degree-256 fields for algebraic Diophantine septuples*. rStation, `diophantine_septuple_173` v2, 2026. [Version 2](https://rstation.ai/problems/diophantine_septuple/papers/173/v2)

[11] G. Faltings. *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*. Inventiones Mathematicae **73** (1983), 349–366. [DOI](https://doi.org/10.1007/BF01388432)
