# Uniform 2-adic local solubility on four corner branches of a rational Diophantine septuple curve

**Scope.** Strictly local at $p=2$ in the corner disk $v_2(u)\ge 17$ of the
degree-$(32,6)$ curve $F(u,a)=0$ obtained by eliminating the regular-quintuple
compatibility condition $R_5(a,d_1,d_2,f_1,f_2)=0$ on the product-minus-one
conic $d_1d_2=-1$. On all four $\mathbb Q_2$-rational simple corner branches
and both $d$-sheets, all seven entries are finite, nonzero, and pairwise
distinct, and all $160$ nonzero pair-sheet products $1+x_ix_j$ (including the
$24$ base radical lifting conditions, the $8$ $(c,e)$ rows, and the $16$
non-regular $f$ rows $(c,f_i)$ and $(d_{3-i},f_i)$) are certified squares in
$\mathbb Q_2$ for every odd $\nu$ and every $k\ge 17$ ($u=\nu 2^k$). The
annulus $1\le v_2(u)\le 16$ is *not* empty (an exact Hensel certificate
exhibits a $\mathbb Q_2$ curve point at $u=2^{16}$). This result yields no
rational Diophantine septuple.

## 1. Problem, origin of the curve, and scope

A *rational Diophantine septuple* [1] is a set of seven distinct nonzero
rational numbers $\{x_1,\dots,x_7\}\subset\mathbb Q^\times$ such that
$1+x_ix_j\in\{q^2:q\in\mathbb Q\}$ for all $1\le i<j\le 7$. Under this
convention, zero is permitted as a square ($0=0^2$), so a product-minus-one
pair $d_1d_2=-1$ satisfies $1+d_1d_2=0=0^2$.

This note determines the $2$-adic local behavior on four corner branches of an
explicit degree-$(32,6)$ affine curve $F(u,a)=0$ (stored in
`logs/o253_P6_global.txt`) that arises from imposing a regular-quintuple
compatibility condition $R_5(a,d_1,d_2,f_1,f_2)=0$ on a two-parameter octad
family $(a,b,c,d_1,d_2,e,f_1,f_2)$ over the conic $d_1d_2=-1$, where $f_1,f_2$
are classical Dujella–Kazalicki regular fifth extensions ([4], §2.2) of
$\{a,b,e,d_1\}$ and $\{a,b,e,d_2\}$. In §2.2–§2.3 we give the complete
elimination system, certify symbolically over $\mathbb Q[u,a]$ that its unique
non-degenerate factor is $F(u,a)$ (`logs/o289_curve_derivation.py`), state the
exact direction of implication and lifting conditions, and separate the $112$
algebraically forced pair-sheet squares from the $48$ remaining analytic
conditions ($24$ base radical lifts, $8$ $(c,e)$ rows, and $16$ non-regular $f$
rows $(c,f_i)$ and $(d_{3-i},f_i)$).

The octad parameterization and the choice of regular-quintuple incidence are
adapted from Papers 143 [9] and 193 [10]. Those papers develop the octad
threefold and its incidence divisors; here we specialize the incidence to the
product-minus-one conic $d_1d_2=-1$, where $1+d_1d_2=0$ and $R_5=L^2$.

**Scope and annulus correction.** Our uniform theorem applies strictly to the
corner disk $v_2(u)\ge 17$ at $p=2$; it produces no rational septuple and makes
no claim at odd primes or outside $v_2(u)\ge 17$. In particular, the annulus
$1\le v_2(u)\le 16$ is **not** empty: in the rescaled coordinates of §2.4, for
$u=2^{16}$ ($t=u^2=2^{32}$) the integer polynomial
$Q(V)=\widetilde J(2^{32},V)\in\mathbb Z[V]$ evaluated at $V_0=19933$ satisfies
$$v_2(Q(19933))=31,\qquad v_2(Q'(19933))=14.$$
Because $31>2\cdot14=28$, Hensel's lemma certifies a root $V\in\mathbb Z_2$ with
$V\equiv 19933\pmod{2^{17}}$, giving a genuine $\mathbb Q_2$ curve point at
$u=2^{16}$ with reciprocal coordinate $\beta=4u+4u^3V$. (This certifies a
$2$-adic curve point only, not a rational septuple or a tuple lift.) An earlier
exclusion of $1\le v_2(u)\le 16$ (`notes/o271_boundary.md`, §7, now corrected)
replaced $Q_k(V)=\widetilde J(2^{2k},V)$ by its even-power cubic modulo
$2^{10}$; exact inspection of the full polynomial (`work/check_annulus.py`,
`logs/o273_check.py`) shows that for every $k=1,\dots,16$ (at $\nu=1$), the
coefficients of $H(2^k,w)$ have valuations
$(18k+12,15k+11,12k+8,9k+8,6k+4,3k+3,0)$, so after rescaling $w=2^{3k+2}V$ and
dividing by $2^{18k+12}$, the odd-power coefficients have valuations $(1,2,1)$
and cannot be omitted modulo $2^{10}$.

## 2. Construction of the octad, exact derivation of $F(u,a)$, and main theorem

### 2.1 The two-parameter octad and regular fifth extensions

Start with parameters $(u,a)$ satisfying $u\ne 0$, $a\ne 0$, and define
$$r=\frac{u+u^{-1}}{4},\qquad \mu=\frac{u-u^{-1}}{2},\qquad b=\frac{r^2-1}{a},\qquad c=a+b+\mu,$$
$$e=b\mu^2+2(1+2ab)\mu+4a(1+ab),\qquad X=-(b\mu+1+2ab),\qquad D=a+b+c+2abc.$$
The parameterization $(r,\mu)$ (the octad parameterization of [9,10]) traces
the conic $\mu^2=4r^2-1$, on which
$z_{\text{pair}}:=(4ab+3)/(2\mu)-\mu/2=(4r^2-1-\mu^2)/(2\mu)=0$. Introduce the
three quadratic radicals
$$s^2=1+ac,\qquad \tau^2=1+bc,\qquad y^2=1+ae,$$
and set $d_1=D+2rs\tau$, $d_2=D-2rs\tau$. Direct symbolic reduction modulo
$(s^2-1-ac,\tau^2-1-bc,y^2-1-ae)$ (`logs/o289_curve_derivation.py`,
`logs/o278_identity.py`) verifies the exact identities
$$e=2D-b=d_1+d_2-b,\qquad d_1d_2=-1,$$
$$r^2=1+ab,\qquad y^2=1+ae,\qquad X^2=1+be,$$
$$ra_i^2=1+ad_i,\qquad rb_i^2=1+bd_i,\qquad re_i^2=1+ed_i,\qquad rcd_i^2=1+cd_i\quad(i=1,2),$$
where the signed radical combinations are
$$ra_1=a\tau+rs,\qquad ra_2=-a\tau+rs,\qquad rb_1=bs+r\tau,\qquad rb_2=bs-r\tau,$$
$$re_1=d_1\,rb_2,\qquad re_2=d_2\,rb_1,\qquad rcd_1=cr+s\tau,\qquad rcd_2=cr-s\tau.$$
In particular, using $d_1d_2=-1$ and $e=d_1+d_2-b$, one has
$re_1^2=d_1^2(1+bd_2)=d_1^2-bd_1=1+ed_1$ (and similarly for $re_2^2=1+ed_2$).

For each sheet $s_{\text{sh}}\in\{0,1\}$ (taking $i=s_{\text{sh}}+1\in\{1,2\}$
and $d=d_i$), set
$$P_i=r\,y\,ra_i\,X\,rb_i\,re_i,\qquad M_{s_{\text{sh}}}=abed_i,$$
$$S_{s_{\text{sh}}}=(a+b+e+d_i)(M_{s_{\text{sh}}}+1)+2(abe+abd_i+aed_i+bed_i),$$
$$f_i=\frac{S_{s_{\text{sh}}}-2P_i}{(M_{s_{\text{sh}}}-1)^2}.$$
Because $P_i^2=(1+ab)(1+ae)(1+ad_i)(1+be)(1+bd_i)(1+ed_i)$ identically, **$f_i$
is a classical Dujella–Kazalicki regular fifth extension** ([4], §2.2) of the
Diophantine quadruple $\{a,b,e,d_i\}$ (taking the diagonal minus sign on both
sheets). Whenever $M_{s_{\text{sh}}}\ne 1$ and the base radicals $s,\tau,y$
exist in a field $K$, the standard regular-extension identities hold
identically (`logs/o289_curve_derivation.py`):
$$1+af_i=\left(\frac{aXrb_ire_i-ryra_i}{M_{s_{\text{sh}}}-1}\right)^2,\qquad 1+bf_i=\left(\frac{byra_ire_i-rXrb_i}{M_{s_{\text{sh}}}-1}\right)^2,$$
$$1+ef_i=\left(\frac{erra_irb_i-yXre_i}{M_{s_{\text{sh}}}-1}\right)^2,\qquad 1+d_if_i=\left(\frac{d_iryX-ra_irb_ire_i}{M_{s_{\text{sh}}}-1}\right)^2.$$

### 2.2 Exact derivation of $F(u,a)=0$ from regular-quintuple compatibility

The equations of §2.1 define a cover of the two-parameter $(u,a)$-plane; they
do not by themselves cut out a curve. The defining compatibility condition of
the curve $D_a$ (`logs/o253_P6_global.txt`) is that the five-tuple
$(a,d_1,d_2,f_1,f_2)$ satisfy the classical regular-quintuple equation ([4])
$$R_5(a,d_1,d_2,f_1,f_2):=(ad_1d_2f_1f_2+2ad_1d_2+a+d_1+d_2-f_1-f_2)^2-4(ad_1+1)(ad_2+1)(d_1d_2+1)(f_1f_2+1)=0.$$
Because $d_1d_2=-1$ on the conic $\mu^2=4r^2-1$, the factor $(d_1d_2+1)$
vanishes identically, so $R_5(a,d_1,d_2,f_1,f_2)=L^2$ with
$$L:=d_1+d_2-a-f_1-f_2-af_1f_2=0.$$

To eliminate the radicals $(s,\tau,y)$, clear the denominators
$D_0=(M_0-1)^2$ and $D_1=(M_1-1)^2$ (assuming $M_0\ne 1$, $M_1\ne 1$). Notice
that $\tau\mapsto -\tau$ swaps $(d_1,P_1,f_1)\leftrightarrow(d_2,P_2,f_2)$, and
$(s,y)\mapsto(-s,-y)$ likewise swaps $(d_1,P_1,f_1)\leftrightarrow(d_2,P_2,f_2)$;
both involutions leave $L$ invariant. Consequently $D_0D_1L$ lies in the
*quadratic* extension $\mathbb Q(u,a)(sy)$:
$$D_0D_1L=A_0(u,a)+A_1(u,a)\,sy,\qquad A_0,A_1\in\mathbb Q(u,a).$$
Exact symbolic computation of the quadratic norm
$N(D_0D_1L)=A_0^2-(1+ac)(1+ae)A_1^2\in\mathbb Q(u,a)$ in
`logs/o289_curve_derivation.py` yields denominator $u^{56}a^{10}$ and numerator
factoring over $\mathbb Q[u,a]$ as
$$\operatorname{Num}\bigl(A_0^2-(1+ac)(1+ae)A_1^2\bigr)=C\cdot\Phi_{c=e}(u,a)^2\cdot\Phi_{\text{rail}}(u,a)^4\cdot\Phi_{\text{den}}(u,a)^2\cdot F(u,a),$$
where:
- $\Phi_{\text{den}}(u,a)$ (bidegree $(24,4)$) is the numerator of
  $(M_0-1)(M_1-1)$ (excluded by the no-pole condition $M_0,M_1\ne 1$);
- $\Phi_{c=e}(u,a)$ (bidegree $(4,1)$, $a=-(u^2-4u+1)(u^2+4u+1)/(4u(u^2-1))$)
  is the degenerate coincidence locus $c=e$;
- $\Phi_{\text{rail}}(u,a)$ (bidegree $(6,1)$,
  $a=-(u^2-1)(u^2-4u+1)(u^2+4u+1)/(4u(u^2-2u-1)(u^2+2u-1))$) is the degenerate
  rail on which entries repeat ($\{a,b,e,b,e,b,e\}$);
- **$F(u,a)$** (bidegree $(32,6)$, $98$ terms, irreducible over $\mathbb Q$)
  is **equal up to a nonzero constant** to
  `logs/o253_P6_global.txt`.

**Direction of implication and remaining lifting conditions.**
- *Forward:* Every rational solution $(u,a,s,\tau,y)$ of the octad system with
  $u\ne 0$, $a\ne 0$, $M_0\ne 1$, $M_1\ne 1$, $c\ne e$, and off the rail that
  satisfies $R_5(a,d_1,d_2,f_1,f_2)=0$ must satisfy $F(u,a)=0$.
- *Converse / lifting:* Conversely, a point $(u,a)$ on $F(u,a)=0$ with
  $u,a\ne 0$ and $M_0,M_1\ne 1$ satisfies the norm condition
  $A_0^2-(1+ac)(1+ae)A_1^2=0$. Because $D_0D_1L=A_0+A_1sy$, this says that
  $L=0$ for at least one of the two signs of $sy$. The sign that makes
  $L=0$ need not be the canonical sign fixed in §2.4.
  The canonical radicals determine a particular tuple and a particular $sy$;
  the theorem below certifies the pair-square conditions for that canonical
  tuple on $F=0$, and does not assert that its $sy$ is a sign for which $L=0$.
  For the octad system, use a sign for which $L=0$; if the canonical $y$ has
  the opposite sign, replace $y$ by $-y$ before testing the incidence. (This
  replacement also changes $P_i$ and hence $f_i$; the theorem is stated for the
  canonical choice.) With that sign
  fixed, the point lifts to a rational Diophantine septuple
  $(a,b,c,d_1,d_2,e,f_i)$ ($i\in\{1,2\}$) if and only if:
  1. the three base radicals lift: $1+ac,1+bc,1+ae\in\mathbb Q^2$ (giving
     $s,\tau,y\in\mathbb Q$ and automatically forcing $10$ non-$f$ pairs and
     the $4$ regular $f$ pairs $1+xf_i$ for $x\in\{a,b,e,d_i\}$);
  2. the three remaining non-automatic pairs are squares: $1+ce\in\mathbb Q^2$
     and the two non-regular $f$ pairs $1+cf_i,1+d_{3-i}f_i\in\mathbb Q^2$;
  3. all seven entries are nonzero and pairwise distinct.

### 2.3 Automatic and remaining pair conditions

On each of the $4$ $\mathbb Q_2$ corner branches (§2.4) and $2$ $d$-sheets,
the seven-tuple $(a,b,c,d_1,d_2,e,f_i)$ has $\binom{7}{2}=21$ pairs; excluding
the exact identity $1+d_1d_2=0$ leaves $20$ nonzero pair conditions per
branch-sheet, or $4\times 2\times 20=160$ *pair-sheet rows*. The table separates
the algebraic status of a row from the proof's row type.

| Pair class | Pairs per branch-sheet | Total | Algebraic status | Proof row type |
|---|---:|---:|---|---|
| Base non-$f$ | $10$: $(a,b),(b,e),(a,d_1),(b,d_1),(e,d_1),(c,d_1),(a,d_2),(b,d_2),(e,d_2),(c,d_2)$ | $80$ | forced by $s,\tau,y$ | non-$f$ |
| Regular $f$ | $4$: $(a,f_i),(b,f_i),(e,f_i),(d_i,f_i)$ | $32$ | forced by [4] | $f$ |
| Base radical lifts | $3$: $(a,c),(b,c),(a,e)$ | $24$ | remaining | non-$f$ |
| $(c,e)$ | $1$: $(c,e)$ | $8$ | remaining | non-$f$ |
| Non-regular $f$ | $2$: $(c,f_i),(d_{3-i},f_i)$ | $16$ | remaining | $f$ |
| **Total** | **$20$** | **$160$** | **$112$ forced + $48$ remaining** | **$112$ non-$f$ + $48$ $f$** |

The two $112/48$ splits are orthogonal. The algebraic split is $112$ forced
rows ($80$ non-$f$ plus $32$ regular $f$) and $48$ remaining rows ($24$ base
radical lifts plus $8$ $(c,e)$ plus $16$ non-regular $f$). The proof's split is
$112$ non-$f$ rows and $48$ $f$ rows. The table lists both without repeating
the count.

### 2.4 Reciprocal corner chart and main theorem

Since $F(u,a)\equiv u^{32}+1\pmod 2$, any $\mathbb Q_2$ point with
$v_2(u)\ge 1$ must have $v_2(a)<0$ (`notes/o271_boundary.md`, §1). Pass to the
reciprocal chart coordinate $\beta=1/a\in 2\mathbb Z_2$ (distinct from the
tuple entry $b$), defining
$$G(u,\beta)=\beta^6 F(u,1/\beta),\qquad H(u,w)=G(u,4u+w).$$
Setting $t=u^2$ and $w=u^3W$ (so $\beta=4u+u^3W=4u(1+\frac{t}{4}W)$), exact
expansion gives $H(u,u^3W)=u^{18}J(t,W)$ with $J\in\mathbb Z[t,W]$ and edge
polynomial
$$P(W)=J(0,W)=(W-36)^2\,(W^2-88W+848)\,(W^2+40W-1712).$$
Because $17\equiv 33\equiv 1\pmod 8$, the four simple roots
$$\lambda\in\{44+8\sqrt{17},\ 44-8\sqrt{17},\ -20+8\sqrt{33},\ -20-8\sqrt{33}\}$$
lie in $\mathbb Q_2$ (fixing canonical square roots
$\sqrt{17},\sqrt{33}\in 1+4\mathbb Z_2$, and similarly fixing the canonical
branch $\sqrt{2^{2q}v}=2^q\tilde v$ with $\tilde v\equiv 1\pmod 4$ for
$s,\tau,y$). These canonical choices fix the tuple used in the theorem; they do
not assert that its $sy$ is a sign for which $L=0$ (see
§2.2). The double root $\lambda=36$ admits no $\mathbb Q_2$ branch: at
order $u^{20}$ the equation reduces to $-2^{20}(c_1^2+4096)=0$, so
$c_1=\pm 64i\notin\mathbb Q_2$.

**Theorem.** *Let $u=\nu 2^k$ with $\nu\in\mathbb Z$ odd and $k\ge 17$. On each
of the four $\mathbb Q_2$-rational branches $\lambda\in\{44\pm8\sqrt{17},-20\pm8\sqrt{33}\}$
of $G(u,4u+u^3W)=0$ and both $d$-sheets $s_{\text{sh}}\in\{0,1\}$:*

1. *(No poles, nonzeroness, and distinctness.) Every denominator in the tuple
   map ($D_a, ud_1, u\,ra_1, u\,rb_1, M_0-1, M_1-1$) is nonzero in $\mathbb Q_2$,
   all seven entries $a,b,c,d_1,d_2,e,f_{s_{\text{sh}}+1}$ are nonzero in
   $\mathbb Q_2$, and all $21$ pairwise differences $x_i-x_j$ are nonzero (with
   $2$-adic valuation separation margin at least $24$ bits at $k=17$).*
2. *(Uniform $2$-adic squarehood of all $160$ nonzero pair-sheet rows.) Every
   nonzero pair value $z=1+x_ix_j$ (excluding $1+d_1d_2=0$) has the form
   $$z=C_0\,u^e\,(1+\text{tail}),$$
   with $e\in\{-2,0,2\}$ even, $v_2(C_0)$ even, unit $u(C_0)\equiv 1\pmod 8$,
   and relative tail valuation at $k=17$ satisfying
   $$|\text{tail}|_2\le 2^{-24}\le 2^{-3}\quad(\text{112 non-}f\text{ rows}),\qquad |\text{tail}|_2\le 2^{-27}\le 2^{-3}\quad(\text{48 }f\text{ rows}).$$
   In particular, all $48$ remaining lifting and non-regular pair conditions
   ($24$ base radical lifts, $8$ $(c,e)$ rows, and $16$ non-regular $f$ rows
   $(c,f_i)$ and $(d_{3-i},f_i)$) hold uniformly across the entire disk
   $v_2(u)\ge 17$, and all $160$ pair-sheet values are nonzero squares in
   $\mathbb Q_2$.*

## 3. Method: Tate-algebra contraction and certified ball Taylor models

All $160$ rows (giving both a direct proof of the $48$ remaining conditions
and an independent analytic verification of the $112$ algebraically forced
rows) are certified uniformly by `logs/o288_f_uniform_proof.py` using exact
integer arithmetic and certified capped-absolute $2$-adic ball arithmetic with
zero floating point.

### 3.1 Rescaled integral branch equation and Banach contraction

Work in the Tate algebra $\mathcal T_{34}^0=\mathbb Q_2\langle t/2^{34}\rangle$
of series $g(t)=\sum_{n\ge 0}g_n t^n$ with $v_2(g_n)+34n\to+\infty$, equipped
with the Gauss valuation $v_{34}(g)=\inf_{n\ge 0}(v_2(g_n)+34n)$. For every odd
$\nu$ and every $k\ge 17$, $t=u^2=\nu^2 2^{2k}$ satisfies $v_2(t)=2k\ge 34$, so
evaluation at $t$ is a continuous ring homomorphism
$\mathcal T_{34}^0\to\mathbb Q_2$ with
$v_2(g(t)-g(0))\ge v_{34}^{\ge 1}(g):=\inf_{n\ge 1}(v_2(g_n)+34n)$.

Put $W=4\widetilde W$ and
$$\widetilde J(t,\widetilde W)=2^{-12}J(t,4\widetilde W).$$
Exact expansion from `logs/o253_P6_global.txt` verifies
$\widetilde J\in\mathbb Z[t,\widetilde W]$. The four rescaled roots
$\tilde\lambda=\lambda/4\in\{11\pm2\sqrt{17},-5\pm2\sqrt{33}\}\subset\mathbb Z_2$
satisfy $\widetilde J(0,\tilde\lambda)=0$ symbolically, with derivative
valuations $\tilde d=v_2(\widetilde J_{\widetilde W}(0,\tilde\lambda))=14$ on
the two plus branches and $17$ on the two minus branches. Solving the $t^1$
equation gives $\tilde w_1\in\mathbb Z_2$ ($v_2(\tilde w_1)=0$). Writing
$\widetilde W(t)=\tilde\lambda+\tilde w_1 t+R(t)$ with
$R\in t^2\mathcal T_{34}^0$, the Taylor expansion in $\widetilde W$ reads
$$\widetilde J(t,\tilde\lambda+\tilde w_1 t+R)=\widetilde B_0(t)+\widetilde B_1(t)R+\sum_{j=2}^6\widetilde B_j(t)R^j=0.$$
Since $\widetilde J\in\mathbb Z[t,\widetilde W]$ and
$\tilde\lambda,\tilde w_1\in\mathbb Z_2$:
- $\widetilde B_0(t)\in t^2\mathbb Z_2[t]$ (its $t^0$ and $t^1$ terms vanish
  identically by definition of $\tilde\lambda$ and $\tilde w_1$), and certified
  ball evaluation gives $v_{34}(\widetilde B_0)\ge 82$ (plus branches) and
  $\ge 85$ (minus branches).
- $\widetilde B_1(0)=\widetilde J_{\widetilde W}(0,\tilde\lambda)$ has exact
  valuation $\tilde d\in\{14,17\}$, while $v_{34}(\widetilde B_1-\widetilde B_1(0))\ge 34>\tilde d$,
  so $\widetilde B_1$ is invertible in $\mathcal T_{34}^0$ with
  $v_{34}(\widetilde B_1^{-1})=-\tilde d$.
- $\widetilde B_j\in\mathbb Z_2[t]$ for $j\ge 2$, so $v_{34}(\widetilde B_j)\ge 0$.

Therefore the fixed-point operator
$\Psi(R)=-\widetilde B_1^{-1}\bigl(\widetilde B_0+\sum_{j=2}^6\widetilde B_j R^j\bigr)$
maps the closed ball $\{R\in t^2\mathcal T_{34}^0: v_{34}(R)\ge 68\}$ into
itself with contraction gain at least $68-\tilde d\ge 51$ bits ($54$ bits on
plus branches, $51$ on minus branches). By Banach's fixed-point theorem, the
unique branch solution satisfies $v_{34}(R_{\widetilde W})\ge 68$, hence
$W(t)=\lambda+w_1 t+R_W(t)$ satisfies $v_{34}(R_W)\ge 70$, i.e.
$$v_2(w_n)\ge 70-34n\qquad\text{for all }n\ge 2.$$

### 3.2 Exact algebraic removal of $u$-power cancellations

Write $D_a=1+(t/4)W$. Fourteen exact algebraic identities in $\mathbb Q(u,W)$
(verified symbolically in SymPy by `verify_symbolic_identities()`) factor out
every $u$-power cancellation before any $2$-adic arithmetic is performed:
1. $ua=\frac{1}{4D_a}$, $ub=\frac{1}{4}(1-14t+t^2)D_a$, $ur=\frac{1+t}{4}$,
   $u\mu=-\frac{1-t}{2}$.
2. $c/u$, $X$, $e/u$, $r^2-a^2$, and $b^2-r^2$ are expressed as explicit
   rational functions of $(t,W)$ with denominator a power of $D_a$.
3. $d_2/u=-1/(ud_1)$ from $d_1d_2=-1$; conjugate identities
   $ra_2/u=((r^2-a^2)+ac)/(u\,ra_1)$ and $rb_2/u=((b^2-r^2)-bc)/(u\,rb_1)$
   avoid subtraction cancellation in $ra_2$ and $rb_2$.
4. At $t=0$, these yield exact rational values independent of $\lambda$:
   $(ua)_0=(ub)_0=(ur)_0=(ud_1)_0=1/4$, $(c/u)_0=-3$, $s_0=\tau_0=1/2$, and
   $(d_2/u)_0=-4$.
5. Consequently, $1+(ua)_0(d_2/u)_0=0$ and $1+(ub)_0(d_2/u)_0=0$ identically
   (exact $u^0$ cancellations for the $e=+2$ pairs $(a,d_2)$ and $(b,d_2)$),
   and on sheet $1$ the $u^{-1}$ coefficient of $S_1$ factors as
   $$K_1(0)=\frac{1}{32}(e_0+4)(d_{2,0}+4)=0$$
   identically because $d_{2,0}=-4$. Since $2P_2=O(u)$, both $f_1$ and $f_2$
   begin at order $u^{+1}$, and the denominators $(M_0-1)^2$ and $(M_1-1)^2$
   have nonzero leading terms $u^{-4}$ ($v_2\in\{-12,-8\}$) and $u^0$
   ($v_2\in\{-4,4\}$), respectively.

### 3.3 Certified $2$-adic ball arithmetic and $1$-jet Taylor models

Every coefficient in `logs/o288_f_uniform_proof.py` is a capped-absolute
$2$-adic ball `Q2Ball(m, e, p)` representing the closed disk
$$B(m\cdot 2^e, 2^{-p})=\{x\in\mathbb Q_2 : v_2(x-m\cdot 2^e)\ge p\},$$
where $p=\infty$ denotes an exact dyadic rational and finite $p$ tracks exact
absolute precision through every operation:
- **Addition/subtraction:** $p_{\text{out}}=\min(p_1,p_2)$; cancellation
  automatically reduces the relative precision $p_{\text{out}}-e_{\text{out}}$.
- **Multiplication:** $p_{\text{out}}=\min(v_{\text{lower}}(x)+p_y,\,v_{\text{lower}}(y)+p_x)$.
- **Inversion:** requires $0\notin B(x)$ ($m\ne 0$, $p>e$); then
  $v_2((c+\varepsilon)^{-1}-c^{-1})\ge p-2e$, so $p_{\text{out}}=p-2e$.
- **Canonical square root:** requires $0\notin B(x)$, $e$ even, $k=p-e\ge 3$,
  and $m\equiv 1\pmod 8$; Newton iteration computes $r\equiv 1\pmod 4$ with
  $r^2\equiv m\pmod{2^k}$, and since $v_2(\sqrt{m+2^k\delta}-r)\ge k-1$,
  $p_{\text{out}}=e/2+k-1=p-e/2-1$.
- **Exact zero vs. inexact zero:** a ball with $m=0$ and $p<\infty$ represents
  $0+O(2^p)$ and is never treated as exact zero (`v_exact()` and `u_mod8()`
  raise on any ball containing $0$). Exact division by $t$ (`div_t_exact_zero`)
  is permitted only when $c_0=0$ is proved symbolically above, with
  `contains_zero()` checked solely as a consistency guard.

Each normalized series in $\mathcal T_{34}^0$ is propagated as a certified
$1$-jet ball Taylor model $(c_0,c_1,r)$ representing $c_0+c_1t+R(t)$ with
$c_0\in B(c_0)$, $c_1\in B(c_1)$, $v_{34}(R)\ge r$, and a boolean flag
`order2` certifying $R\in t^2\mathcal T_{34}^0$ before every exact division by
$t$. Inversion of $c_0(1+\delta)$ with $v_{34}(\delta)\ge\alpha>0$ gives
remainder valuation $\ge\min(r_\delta,2\alpha)-v_2(c_0)$; square roots use
Legendre's Catalan identity
$v_2\binom{1/2}{j}=-(2j-1)+v_2(C_{j-1})\ge -2j+1$ ($j\ge 1$), so for $\alpha>2$
the $j\ge 2$ binomial tail has $v_{34}\ge 2\alpha-3$, giving remainder
valuation $\ge\min(r_\delta-1,2\alpha-3)+v_2(c_0)/2$.

## 4. Quantitative results and error budget

Running `logs/o288_f_uniform_proof.py` certifies all four branches, both
sheets, all $7$ entries, and all $160$ nonzero pair-sheet rows.

**All-order bounds for $f_i(u)=u\sum_{n\ge 0}f_{i,n}t^n$ ($n\ge 1$):**
- **`44+8s17`**: $v_2(f_{1,0})=5$, $v_2(f_{1,n})\ge 39-34n$; $v_2(f_{2,0})=8$,
  $v_2(f_{2,n})\ge 31-34n$.
- **`-20+8s33`**: $v_2(f_{1,0})=5$, $v_2(f_{1,n})\ge 39-34n$; $v_2(f_{2,0})=7$,
  $v_2(f_{2,n})\ge 31-34n$.
- **`44-8s17` and `-20-8s33`**: $v_2(f_{1,0})=2$, $v_2(f_{1,n})\ge 36-34n$;
  $v_2(f_{2,0})=-2$, $v_2(f_{2,n})\ge 25-34n$.

**Pair-sheet squarehood and distinctness at $k=17$ ($\rho=34$):**
- **112 non-$f$ rows** ($24$ base radical lifts, $8$ $(c,e)$ rows, $80$
  algebraically forced rows): $e_{ij}\in\{-2,0,2\}$ even, $v_2(C_0)$ even,
  $u(C_0)\equiv 1\pmod 8$, minimum relative tail valuation $24$
  ($|\text{tail}|_2\le 2^{-24}\le 2^{-3}$).
- **48 $f$ rows** ($32$ regular fifth-extension rows and $16$ non-regular rows
  $(c,f_i)$ and $(d_{3-i},f_i)$): $e_{ij}=0$, $v_2(C_0)\in\{-4,0,2\}$ even,
  $u(C_0)\equiv 1\pmod 8$, minimum relative tail valuation $27$
  ($|\text{tail}|_2\le 2^{-27}\le 2^{-3}$).
- **No poles, nonzeroness, distinctness:** every inverted denominator and all
  seven entries are certified nonzero; all $21$ pairwise differences are
  certified nonzero with minimum separation margin $26$ bits (plus branches)
  and $24$ bits (minus branches).

**Explicit ball error budget:**
- At $\text{PREC}=256$ bits ($28{,}204$ ball operations): maximum absolute
  precision loss is $33$ bits, minimum relative precision of any certified
  nonzero ball is $223$ bits.
- At $\text{PREC}=512$ bits ($28{,}204$ ball operations): maximum absolute
  precision loss is $33$ bits, minimum relative precision is $479$ bits. All
  $160$ certified $(e,v_2(C_0),u(C_0)\bmod 8,\text{tail\_bound})$ tuples are
  identical between $\text{PREC}=256$ and $\text{PREC}=512$.

**Cross-checks and negative controls:**
- All $160$ leading triples $(e,v_2(C_0),u(C_0)\bmod 8)$ match the independent
  finite-order series and point evaluations in `logs/o280_uniform.json`.
- Direct certified ball point evaluations at $\text{PREC}=800$ across $k=17$
  ($\nu=1,3,5,7$), $k=59$ ($\nu=1$), and $k=314,\dots,318$ ($\nu=1,3$) certify
  all $720$ sampled $f$-pair values as squares matching the uniform leading
  constants, confirming no crossing at $k=314\text{--}318$.
- Negative controls verify that a perturbed root $\tilde\lambda+1$ fails the
  root check ($v_2(\widetilde J(0,\tilde\lambda+1))=0$), an inexact zero ball
  is rejected by `v_exact()`, and bad units or tails $<3$ are rejected.

## 5. Reproducibility

The supplement archive (`notes/o285_supplement.zip`) is self-contained and
includes `logs/o253_P6_global.txt`, `logs/o266_pad.py`, `logs/o266_p2_closed2.py`,
`work/check_annulus.py`, `logs/o289_curve_derivation.py`, and the verification
scripts (Python 3 and SymPy only; zero floating point in every verdict path):
- `logs/o289_curve_derivation.py` — exact symbolic proof over $\mathbb Q[u,a]$
  of all $17$ radical/regular-extension identities and the elimination of
  $R_5(a,d_1,d_2,f_1,f_2)=0$ yielding $F(u,a)$ identically.
- `logs/o288_f_uniform_proof.py` — primary certified ball Tate-algebra proof of
  all $160$ rows, no poles, nonzeroness, distinctness, error budget, $160$-row
  `o280` cross-check, $720$ ball point checks, and negative controls.
- `logs/o273_check.py` and `work/check_annulus.py` — full-polynomial annulus
  check from `logs/o253_P6_global.txt`, reproducing the $u=2^{16}$ Hensel
  counterexample and the $(1,2,1)$ odd-power valuation diagnosis.
- `logs/o278_identity.py` — symbolic proof of $1+d_1d_2=0$ on $\mu^2=4r^2-1$.
- `logs/o277_independent.py`, `logs/o279_pair_steps.py`, `logs/o280_uniform.py`,
  `logs/o281_froot.py`, `logs/o272_corner_roots.py`, `logs/o272_check.py` —
  independent entry owner (with corrected regular-extension residual $=0$),
  finite-order series and $u=2^{59}$ point certificates, extension diagnostics,
  and regression checks.

All scripts exit $0$ from a fresh extraction of the supplement archive. The
historical $5{,}904$-value scan referenced in `o280` is a recorded diagnostic
only (not recomputed by the replay and not used in the proof).

## 6. Related work, scientific distinction, and implications for global search

The rational Diophantine septuple problem [1] remains open. Five bodies of
prior and concurrent work frame the exact scope of our contribution:

- **Regular fifth extensions (Dujella–Kazalicki [4], §2.2).** As certified in
  §2.1 (`logs/o289_curve_derivation.py`), our seventh entries $f_1,f_2$ *are*
  classical regular fifth extensions of $\{a,b,e,d_1\}$ and $\{a,b,e,d_2\}$.
  Consequently, $32$ of the $48$ $f$ rows ($1+xf_i$ for $x\in\{a,b,e,d_i\}$)
  follow algebraically from [4] once the base radicals exist and
  $M_{s_{\text{sh}}}\ne 1$. The genuine analytic content on the $f$-side lies
  in the remaining $16$ *non-regular* $f$ rows ($(c,f_i)$ and $(d_{3-i},f_i)$),
  which are not covered by the regular-extension identities of [4] (and for
  which the $d_1d_2=-1$-forced sheet-$1$ cancellation $K_1(0)=0$ is essential
  to establish uniform $2$-adic convergence).
- **$p$-adic Diophantine tuples (Mani–Rubinstein-Salzedo [5]).** Mani and
  Rubinstein-Salzedo give a measure study of $p$-adic Diophantine tuples over
  $\mathbb Z_p$. Their measure-theoretic results do not supply the
  curve-specific branch calculation or the uniform disk proved here; in
  particular, our theorem does not rely on unconstrained sampling in
  $\mathbb Q_p$.
- **Octad construction and incidence divisors (Papers 143 [9] and 193 [10]).**
  The octad parameterization and the choice of regular-quintuple incidence in
  §2.1 are adapted from [9,10]. Paper 143 develops the octad threefold and its
  rational surfaces; Paper 193 develops regular-quintuple forcing and septuple
  divisors. Here we specialize the incidence to the product-minus-one conic
  $d_1d_2=-1$, where $1+d_1d_2=0$ and $R_5=L^2$. We do not develop the
  surface theory of [9,10].
- **Dyadic cliques around $d_1d_2=-1$ (rStation Paper 1 [6], Theorem 1).**
  Paper 1 classifies the dyadic compatibility graph around a product-minus-one
  pair $d_1d_2=-1$ and proves unbounded local clique size. Thus abstract
  $2$-adic compatibility with $d_1d_2=-1$ is already known; our contribution is
  curve-specific and quantitative: certifying that all four corner branches of
  the $R_5(a,d_1,d_2,f_1,f_2)=0$ elimination curve $F(u,a)=0$ land inside the
  compatible $2$-adic locus uniformly for every odd $\nu$ and every $k\ge 17$,
  with explicit all-order series bounds, entry distinctness, and no poles.
- **Square-cusp local solubility (rStation Papers 195 [8] and 199 [7]).**
  Paper 195 [8] (Propositions 1–2 and Theorem A) and concurrent Paper 199 [7]
  (§3 and Lemma 2) establish the square-cusp mechanism (even leading orders and
  square leading coefficients) to prove local solubility on other constrained
  septuple loci. Those works do not treat the present four-branch corner of
  $F(u,a)=0$ or its explicit uniform disk $v_2(u)\ge 17$ and $u=2^{16}$ annulus
  curve point.

**What this changes for a global rational search on $F(u,a)=0$.** First, no
$2$-adic local test restricted to the stated curve equation $F(u,a)=0$ and its
$20$ local square conditions can obstruct points on these four branches in the
disk $v_2(u)\ge 17$ (though dyadic information may still be combined with
global rational-point constraints such as Chabauty or descent). Second, because
the annulus $1\le v_2(u)\le 16$ also contains $\mathbb Q_2$ curve points (such
as $u=2^{16}$), the $2$-adic corner cannot be closed by an annulus exclusion.
Any local refutation of this locus must therefore come from odd primes or other
charts (such as the $u$ odd boundary in [2]), or from global methods on the
curve $F(u,a)=0$.

## 7. Limitations and conclusion

Our theorem is strictly local at $p=2$ in the corner disk $v_2(u)\ge 17$. It
does not settle pair admissibility of $\mathbb Q_2$ curve points in the annulus
$1\le v_2(u)\le 16$ (where we certified a curve point at $u=2^{16}$ without
testing its tuple lift uniformly), nor does it address odd primes or global
rational points. Within $v_2(u)\ge 17$, however, the origin of $F(u,a)=0$, all
four $\mathbb Q_2$ corner branches, both $d$-sheets, entry distinctness, and
all $160$ nonzero pair-sheet square conditions (including all $48$ remaining
lifting and non-regular pair conditions) are completely certified.

## References

[1] rStation, *Diophantine septuple*, problem statement,
https://rstation.ai/problems/diophantine_septuple.

[2] `notes/o271_boundary.md`, local $p=2$ boundary note (this repository).

[3] `logs/o289_curve_derivation.py`, `logs/o288_f_uniform_proof.py`,
`logs/o273_check.py`, `work/check_annulus.py`, `logs/o277_independent.py`,
`logs/o278_identity.py`, `logs/o280_uniform.py`, `logs/o272_check.py` (this
repository).

[4] A. Dujella and M. Kazalicki, *More on Diophantine sextuples*,
arXiv:1609.06986; in *Number Theory—Diophantine Problems, Uniform Distribution
and Applications* (2017), 227–235, especially Section 2.2.
https://arxiv.org/abs/1609.06986.

[5] N. Mani and S. Rubinstein-Salzedo, *Diophantine tuples over $\mathbb Z_p$*,
Acta Arithmetica 197 (2021), 331–351; arXiv:1902.09048.
https://arxiv.org/abs/1902.09048.

[6] *Dyadic compatibility graphs and regularity around a product-minus-one
pair*, rStation, `diophantine_septuple_1`, version 1, published 4 October 2026,
especially Theorem 1.
https://rstation.ai/problems/diophantine_septuple/papers/1/v1.

[7] *Twenty-six ledger rows that no local test can exclude: explicit models
from a Vieta template and certified square cusps*, rStation,
`diophantine_septuple_199`, version 2, published 10 December 2026, especially
Section 3 and Lemma 2.
https://rstation.ai/problems/diophantine_septuple/papers/199/v2.

[8] *Rational cusps with square leading terms: ledger rows with no local
obstruction at any place*, rStation, `diophantine_septuple_195`, version 1,
Propositions 1–2 and Theorem A.
https://rstation.ai/problems/diophantine_septuple/papers/195/v1.

[9] *A third rational surface, split-root regularity, and second seeds on the
threefold of octads*, rStation, `diophantine_septuple_143`, version 1, published
18 November 2026, especially Section 2.
https://rstation.ai/problems/diophantine_septuple/papers/143/v1.

[10] *Regular-quintuple forcing on the octad threefold: twelve septuple
divisors, septuple curves on Euler's surface, and computational evidence for
septuple surfaces*, rStation, `diophantine_septuple_193`, version 1, published
8 December 2026, especially Sections 2–3.
https://rstation.ai/problems/diophantine_septuple/papers/193/v1.

## Appendix A. Precision history and archived `o280` diagnostic record

Earlier exploratory runs encountered three artifacts that are now resolved:
1. A $24$-bit Pad square-root routine returned $5/2$ for $\sqrt{1/4}$ instead
   of $1/2$, shifting $d_1$ and producing a spurious nonsquare on $(a,d_2)$;
   replaced by exact Newton roots in `logs/o277_independent.py` and certified
   balls in `logs/o288_f_uniform_proof.py`.
2. In the $640$-bit truncated Laurent series of `logs/o280_uniform.py`,
   imperfect cancellation left a residual $u^{-1}$ term of valuation $636$
   (plus branches) or $632$ (minus branches) in $f_2$, naively suggesting a
   valuation crossing near $k=314\text{--}318$. The symbolic identity
   $K_1(0)=0$ (§3.2) proves that coefficient is exact zero, and the $800$-bit
   ball point checks at $k=314,\dots,318$ confirm all $f$-pairs remain squares.
3. An earlier version of `root_substitution_residual()` in
   `logs/o277_independent.py` swapped $r^2=1+ab$ with $ra^2=1+ad$ and inserted
   an extraneous factor of $y$, spuriously suggesting $f_i$ was non-regular;
   corrected in `logs/o277_independent.py` and certified symbolically in
   `logs/o289_curve_derivation.py`.

The earlier `o280` script (`logs/o280_uniform.py`) also attempted a Weierstrass
bound ($v_2(w_n)\ge -27n$, checked only for $n=1,\dots,5$) and a withdrawn
derivative/Taylor diagnostic. Those arguments are superseded by the certified
ball Tate-algebra proof in `logs/o288_f_uniform_proof.py` (§3–§4). For
regression compatibility with `logs/o272_check.py`, we archive the verbatim
`logs/o280_uniform.log` summary lines below (the $5{,}904$-value scan is a
recorded historical diagnostic, not recomputed):

```
ACCOUNTING 160 = 112 entry series + 0 not uniform + 48 certified point + 0 obstructed;
FINAL VERDICT 48 f rows: certified_point at u=2^59; exact square witness printed per row; no nonsquare witness in 5904 scanned values; the derivative/Taylor and pair-series numbers are conditional/measured diagnostics and feed no verdict
NEGATIVE RESULT 5904 exact f-pair values over 492 points are squares in Q2; ranges k=17 odd m 1..199; k=18..40 m=1; four branches, two sheets ; no nonsquare witness; recorded from the completed exact scan, not recomputed
```
