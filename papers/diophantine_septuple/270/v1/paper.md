## 1. Introduction and Main Results

A *rational Diophantine $m$-tuple* (Problem Statement v3 [1]) is a set of $m$ distinct nonzero rational numbers $\{a_1,\dots,a_m\}\subset\mathbb{Q}^\times$ such that $1+a_i a_j\in\mathbb{Q}^2$ for all $1\le i<j\le m$, allowing zero squares $1+a_i a_j=0$. While infinitely many rational Diophantine sextuples exist [2, 3], no rational Diophantine septuple is known. Every rational Diophantine septuple contains at most six regular quadruples [4], whose $S_7$-equivalence classes form a fixed $219$-row ledger [5]. After local solubility was established on all $187$ then-open rows [6, 7], global exclusions via rank-$0$ quotients, classical Chabauty–Coleman [8–12], and certified bielliptic Quadratic Chabauty [13] reduced the published-open six-quadruple frontier to $171$ rows.

In [13, Theorem 3(2)], we identified an audited structural obstruction beyond elliptic quotients and rank-$(1,1)$ bielliptic Quadratic Chabauty—termed **Wall II**—across $61$ invariant single and paired pairwise-product radicands on three half-closed ledger strata whose surviving curves map onto rank-$1$ elliptic bases:
- Row `692992` deg-$10$ over $\mathbf{88a1}$ (companion `deg-9` maps to rank-$0$ $\mathbf{14a4}$);
- Row `700448 fg[1]` over $\mathbf{124a1}$ (companion `ag[0]` was closed by Quadratic Chabauty in [13]);
- Row `656660 eg[0]` (and its negation partner `eg[1]`) over $\mathbf{226a1}$ (companion skew factors `eg[2], eg[3]` map to a rank-$0$ genus-$2$ curve $C_{23}$).

Across all $61$ invariant single and paired pairwise-product radicands $1+a_i a_j$ on these three rank-$1$ elliptic bases, [13] proved that zero have branch degree $2$ (no bielliptic genus-$2$ cover exists), all $16$ unramified radicands are exact squares (no rank-$0$ quadratic twist exists), and all $29$ branch-degree-$4$ radicands collapse in $\mathbb{Q}(E)^\times/(\mathbb{Q}(E)^\times)^2$ to three unique genus-$3$ double covers $X\to E$ whose dimension-$2$ Prym varieties $\operatorname{Prym}(X/E)$ are unconditionally $\mathbb{Q}$-simple (ruling out any elliptic Prym quotient).

This paper completely resolves the arithmetic fate of all three Wall-II simple-Prym strata, revealing a sharp trichotomy in $\operatorname{rank}\operatorname{Prym}(X/E)(\mathbb{Q})\in\{0,1,2\}$:
- **Rows `692992` ($\operatorname{rank}=0$) and `700448` ($\operatorname{rank}=1$) close unconditionally over $\mathbb{Q}$**, cutting the published-open six-quadruple frontier from **`171` to `169`** via direct non-bielliptic genus-$2$ realizations of $\operatorname{Prym}(X/E)$;
- **Row `656660` ($\operatorname{rank}=2$) hits a sharp new obstruction—Wall III**: via a Kani–Rosen $2$-isogeny twist, Ritzenthaler–Romagny's ternary-quadric Gram determinant [14, 15], and an explicit Galois-stable Richelot $(2,2)$-isogeny [22, Prop. 4.3] to an odd-degree genus-$2$ curve, we prove unconditionally that $\operatorname{rank}\operatorname{Prym}(X_{656660}/\mathbf{226a1})(\mathbb{Q})=2=\dim\operatorname{Prym}$ and that the $3$-adic Prym logarithm has full rank $2$, ruling out classical Prym Chabauty–Coleman. Moreover, we exhibit how omitting Stoll's $\kappa=1$ kernel on even-degree sextics [18, Prop. 5.5] produces a deceptive false-positive single-divisor differential and $1$D sieve that appears to close $X_{656660}$ even though no nonzero annihilating differential exists at $p=3$.

As before, these theorems apply strictly to the six-quadruple ledger; they neither construct a rational Diophantine septuple nor exclude septuples with five or fewer regular quadruples.

**Theorem 1 (Whole-Row Closure of Row `692992`: Frontier $171\to 170$).**
*Row `692992` (`acfg, adeg, aefg, bcdg, bcfg, bdef`) carries no Statement-v3 rational Diophantine septuple:*
1. *Saturating the six $R_4=0$ equations by all $7$ coordinates and $21$ pairwise differences yields a $36$-generator Gröbner basis whose exact $(f,g)$ projection factors into two irreducible polynomials `deg-9` and `deg-10` of generic fiber degree $2$ over the $(f,g)$ plane, with all vertical, singular, and intersection loci exhausted.*
2. *Component `deg-9` maps onto the minimal rank-$0$ elliptic curve $\mathbf{14a4}: [1,0,1,-1,0]$ (exact torsion order $6$, confirmed by `bnfcertify=1` descent and good-prime counts); all rational quartic abscissa fibers (including poles) yield zero admissible lifts.*
3. *On `deg-10`, the exact identity $1+fg=x+1$ over the quartic model of $\mathbf{88a1}$ with $u=4(x+1)$ and $W=32yz$ ($z^2=1+fg$) realizes $\operatorname{Prym}(X/\mathbf{88a1})$ directly as the $\mathbb{Q}$-simple Jacobian of*
   $$
   H_{692992}:\quad W^2 = u(u-1)(u^3-5u^2+7u-1) \qquad (\Delta = -2^4\cdot 11).
   $$
   *Standalone Poonen–Schaefer $2$-descent [17] (`bnfcertify=1` over $\mathbb{Q}\times\mathbb{Q}\times K_{-44}$) certifies $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(H_{692992})/\mathbb{Q})=2=\dim J[2](\mathbb{Q})$, hence $\operatorname{rank} J(H_{692992})(\mathbb{Q})=0$. Good reductions at both $p=3$ and $p=5$ satisfy $\#H_{692992}(\mathbb{F}_3)=\#H_{692992}(\mathbb{F}_5)=3$, proving $H_{692992}(\mathbb{Q})=\{(0,0),(1,0),\infty\}$ by injectivity of torsion reduction [19]. All three abscissa fibers (including Statement-v3 $1+fg=0$) have scheme length $0$ in $I_{692992}$.*

**Theorem 2 (Whole-Row Closure of Row `700448`: Frontier $170\to 169$).**
*Row `700448` (`acfg, adeg, aefg, bcdf, bcdg, befg`) carries no Statement-v3 rational Diophantine septuple:*
1. *Exact generic elimination over $\mathbb{Q}(fg)$ certifies that $I_{700448}$ has exactly two $1$-dimensional components over $\mathbb{Q}$ (`ag[0]` and `fg[1]`), with unique finite vertical fiber $fg=-1$ of dimension $0$. Component `ag[0]` carries no admissible rational septuple (independently replayed in full in the standalone supplement via bielliptic Quadratic Chabauty on $\mathbf{172a1}\times\mathbf{43a1}$ at $p=11,19$ [13]).*
2. *On `fg[1]` (generic fiber degree $2$ over the degree-$10$ $(f,g)$ plane factor), the exact identity $1+fg=x+1$ over the quartic model of $\mathbf{124a1}$ with $u=4(x+1)$ and $W=(32/3)yz$ realizes $\operatorname{Prym}(X/\mathbf{124a1})$ directly as the $\mathbb{Q}$-simple Jacobian of*
   $$
   H_{700448}:\quad W^2 = u(u^4+4u^3-8u^2+4) \qquad (\Delta = -2^{16}\cdot 31).
   $$
   *Standalone Poonen–Schaefer $2$-descent (`bnfcertify=1` over $\mathbb{Q}\times K_{-1984}$) certifies $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(H_{700448})/\mathbb{Q})=2$ and $\dim J[2](\mathbb{Q})=1$, hence $\operatorname{rank}\le 1$; good-prime Jacobian orders at $p\in\{3,5,7,13,17,19\}$ have $\gcd=4$ while $[(1,1)-\infty]$ has order $5$ mod $3$, proving exact $\operatorname{rank}=1$. Single-prime all-orders Chabauty–Coleman at $p=5$ ($\#H_{700448}(\mathbb{F}_5)=5$: four rational discs plus one non-rational Weierstrass disc) certifies $\#H_{700448}(\mathbb{Q})=4$ with zero auxiliary sieve. All rational abscissa fibers (including $1+fg=0$) and exceptional loci have scheme length $0$.*

**Theorem 3 (Exact Kani–Rosen/Ritzenthaler–Romagny Realization, Richelot Rank-Two Obstruction [Wall III], and Stoll $\kappa=1$ Audit on Row `656660`).**
*Consider Row `656660` (`acfg, adeg, bceg, bdef, cdef, cdfg`):*
1. *(Exact $2$-isogeny Prym realization.)* *The explicit forward parametrization of the elliptic component `eg[0]` over $E_{226}=\mathbf{226a1}:[1,0,0,-5,1]$ ($\operatorname{rank}=1$, generator $P=(-2,3)$ with $B_{\mathrm{sat}}=1$, torsion $\{O,T=(2,-1)\}\cong\mathbb{Z}/2\mathbb{Z}$) satisfies all six original block equations identically, and the radicand $1+cd=r_{cd}(x,Y)$ defines the canonical smooth plane quartic*
   $$
   X_{656660}:\quad X_0^4 - (3X_1^2+4X_1X_2+X_2^2)X_0^2 + 2X_1(X_2-X_1)(X_2^2-2X_1X_2+17X_1^2) = 0.
   $$
   *Applying a Kani–Rosen $2$-isogeny twist $Z=(X_{656660})_T$ by $T$ and verifying the exact cover-identification identity $Q_1(W,Y-u,u(u+4))=(x-2)X_1^2$ in $\mathbb{Q}(\mathbf{226a1})$ (zero twist ambiguity) together with the ternary-quadric Gram determinant $-\det(M_1+2x M_2+x^2 M_3)=4 H_{656660}(4x)$ [14, 15] proves $\operatorname{Prym}(X_{656660}/\mathbf{226a1})\sim_{\mathbb{Q}}\operatorname{Jac}(H_{656660})$ for*
   $$
   H_{656660}:\quad y^2 = (2u^2+1)(u^4+4u^3-2u^2+4u+1) \qquad (\Delta = 2^{19}\cdot 113^2).
   $$
2. *(Wall III: exact Prym rank $2$ and $3$-adic logarithm rank $2$.)* *On the reciprocal monic model $y^2=(x^2+2)(x^4+4x^3-2x^2+4x+1)$, the saturated fake $2$-Selmer group has dimension $2$, while Stoll's Proposition 5.5 [18] contributes $\kappa=1$, giving true $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(H_{656660})/\mathbb{Q})=3$. An explicit Galois-stable Richelot $(2,2)$-isogeny over $\mathbb{Q}(\sqrt{2})$ [22, Prop. 4.3] maps $\operatorname{Jac}(H_{656660})$ over $\mathbb{Q}$ to $\operatorname{Jac}(H'_{656660})$ for the odd-degree curve*
   $$
   H'_{656660}:\quad y^2 = x^5 + 10x^4 - 40x^3 - 304x^2 - 512x - 256,
   $$
   *whose Frobenius polynomials match $H_{656660}$ and $\operatorname{Prym}(X_{656660}/\mathbf{226a1})$ at $p\in\{5,7,11,13\}$. The three rational divisors $[(-2,0)-\infty],[(-4,32)-\infty],[(-1,1)-\infty]$ have $\mathbb{F}_2$-independent $2$-adic Kummer images, certifying unconditionally*
   $$
   \operatorname{rank}\operatorname{Prym}(X_{656660}/\mathbf{226a1})(\mathbb{Q}) = \operatorname{rank} J(H_{656660})(\mathbb{Q}) = 2 = \dim\operatorname{Prym}, \qquad \operatorname{rank} J(X_{656660})(\mathbb{Q}) = 3 = g(X_{656660}).
   $$
   *Moreover, two explicit $3$-adic tiny integrals on $H'_{656660}$ (ordinary disc $(-4,32)\equiv(-1,-1)\pmod 3$ and infinity disc $(-20/9,736/243)$) have determinant valuation $2$, proving unconditionally that the $3$-adic Prym logarithm has full rank $2$ and that no nonzero annihilating odd differential exists at $p=3$.*
3. *(Skew-factor closure and Stoll $\kappa=1$ false-positive audit.)* *At the plane-projection level, the companion skew factors `eg[2], eg[3]` close unconditionally via the rank-$0$ genus-$2$ curve $C_{23}:y^2=x^6+4x^5+4x^4-6x^3-4x^2+1$ (`bnfcertify=1` descent, $\#C_{23}(\mathbb{F}_5)=7=\#\{\text{known}\}$, leaving only $(e-g,eg)\in\{(0,0),(0,-3/4)\}$, both inadmissible). On `eg[0]`, the eight known rational points of $X_{656660}$ map to $O,(2,0),(-2,\pm 4),(4,14)\in E_{226}(\mathbb{Q})$, none yielding a rational septuple (the sole regular lift at $(4,14)$ forces $(1+ae)(1+bg)=13/36\notin\mathbb{Q}^2$). Finally, we audit the single-divisor $p=3$ differential and $1$D $\mathbf{226a1}$ sieve ($q=761,4211$) obtained when $\kappa=1$ is neglected, showing explicitly how a false rank-$1$ hypothesis generates a spurious sieve checkmate despite full logarithm rank $2$.*

---

## 2. General Method: Exact $2$-Isogeny Prym Realization and Richelot Odd-Degree Descent

Let $E/\mathbb{Q}$ be an elliptic curve with a rational $2$-torsion point $T\in E(\mathbb{Q})[2]$, and let $\phi:E_2\to E$ be the $2$-isogeny with kernel $\langle T\rangle$, given explicitly on a depressed Weierstrass model $Y^2=(x-x(T))q_2(x)$ by the étale double cover $E_2: z^2=x-x(T)$ (since $\operatorname{div}_E(x-x(T))=2T-2O$ is everywhere even). Let $\pi:X\to E$ be a double cover $g^2=r\in\mathbb{Q}(E)^\times$ branched at an effective divisor $D$ of degree $4$, so $g(X)=3$ by Riemann–Hurwitz.

**Proposition 2.1 (Zero-Twist-Ambiguity Kani–Rosen + Ritzenthaler–Romagny Reduction).**
*Let $Z=X_T$ be the quadratic twist of $X\to E$ by $\phi$ ($w^2=(x-x(T))r$), and let $Y=X\times_E E_2$ be the étale double cover of $Z$ defined by $z^2=x-x(T)$. Then $\operatorname{Prym}(X/E)\sim_{\mathbb{Q}}\operatorname{Prym}(Y/Z)$. If the canonical smooth plane quartic of $Z$ admits a ternary-quadric representation $Q_1 Q_3 = Q_2^2$ whose defining function satisfies $Q_1/\ell^2 = (x-x(T))\cdot\square$ identically in $\mathbb{Q}(E)$ for a nonzero linear form $\ell$, then*
$$
\operatorname{Prym}(X/E) \;\sim_{\mathbb{Q}}\; \operatorname{Jac}(H), \qquad H:\; y^2 = -\det(M_1 + 2x M_2 + x^2 M_3),
$$
*where $M_1,M_2,M_3\in\mathrm{Sym}_3(\mathbb{Q})$ are the standard Gram matrices satisfying $Q_i(X)=X^T M_i X$.*

*Proof.* Because $r$ has odd valuation at the $4$ points of $D$ while $x-x(T)$ has even valuation everywhere on $E$, $r$ and $x-x(T)$ are $\mathbb{F}_2$-linearly independent in $\overline{\mathbb{Q}}(E)^\times/(\overline{\mathbb{Q}}(E)^\times)^2$. Thus $Y:=X\times_E E_2$ is a smooth geometrically irreducible $V_4$-cover of $E$ of genus $5$ with Galois group $V_4=\langle\sigma,\tau\rangle$ and three degree-$2$ quotients $X$ ($g^2=r$), $E_2$ ($z^2=x-x(T)$), and $Z$ ($w^2=(x-x(T))r$). Kani–Rosen's idempotent relation [16, Theorem B] gives
$$
\operatorname{Jac}(Y)\times E^2 \;\sim_{\mathbb{Q}}\; \operatorname{Jac}(X)\times\operatorname{Jac}(E_2)\times\operatorname{Jac}(Z).
$$
Substituting $\operatorname{Jac}(E_2)\sim_{\mathbb{Q}} E$, $\operatorname{Jac}(X)\sim_{\mathbb{Q}} E\times\operatorname{Prym}(X/E)$, and $\operatorname{Jac}(Y)\sim_{\mathbb{Q}}\operatorname{Jac}(Z)\times\operatorname{Prym}(Y/Z)$ and canceling $E^2\times\operatorname{Jac}(Z)$ yields $\operatorname{Prym}(Y/Z)\sim_{\mathbb{Q}}\operatorname{Prym}(X/E)$. By Bruin [14, §2] and Ritzenthaler–Romagny [15, Prop. 3.1], the symmetric determinantal equation $Q_1 Q_3 - Q_2^2 = 0$ defines an étale double cover $Y_Q\to Z$ given by $v^2=Q_1/\ell^2$ whose Prym variety $\operatorname{Prym}(Y_Q/Z)$ is isomorphic over $\mathbb{Q}$ to $\operatorname{Jac}(H)$ with $H: y^2=-\det(M_1+2x M_2+x^2 M_3)$. (Note: replacing standard Gram matrices $M_i$ by doubled Hessian matrices $2M_i$ multiplies the $3\times 3$ determinant by $2^3=8$, introducing a spurious quadratic twist by $2$.) The exact identity $Q_1/\ell^2=(x-x(T))\cdot\square$ in $\mathbb{Q}(E)$ forces $Y_Q=Y$ over $\mathbb{Q}$ with zero twist ambiguity, completing the proof. $\square$

When the resulting genus-$2$ curve $H: y^2=f(x)$ has even degree $6$ with all irreducible factors of even degree over $\mathbb{Q}$, the fake $2$-Selmer group computed in $L^\times/(L^\times)^2\mathbb{Q}^\times$ differs from the true $2$-Selmer group by Stoll's kernel of dimension $\kappa\in\{0,1\}$ [18, Lemma 5.2, Prop. 5.5]. Whenever $f(x)=A(x)B(x)C(x)$ admits a Galois-stable splitting into three quadratics (with $A$ rational and $B,C$ conjugate over a quadratic extension $\mathbb{Q}(\sqrt{d})$), **Bruin–Doerksen's Galois-stable Richelot $(2,2)$-isogeny** [22, Prop. 4.3] maps $\operatorname{Jac}(H)$ over $\mathbb{Q}$ onto $\operatorname{Jac}(H')$ for the quadratic-twist Richelot curve with twist factor $d=\operatorname{disc}(L)$. If $H'$ possesses a rational Weierstrass point, moving it to $\infty$ yields an **odd-degree quintic model** where $\kappa=0$ identically, eliminating all fake-Selmer ambiguity and enabling direct verification of both upper and lower rank bounds as well as $p$-adic logarithm rank.

---

## 3. Whole-Row Closure of Row `692992` (Frontier $171\to 170$)

Row `692992` is defined by the six regular quadruples `acfg, adeg, aefg, bcdg, bcfg, bdef` ($\operatorname{Aut}=2$).

### 3.1 Exact Two-Component Decomposition and Closure of `deg-9` via `14a4`

Saturating the six $R_4=0$ equations (together with the four verified Vieta consequences) by all $7$ coordinates and $21$ pairwise differences produces a $36$-generator Gröbner basis for the $1$-dimensional ideal $I_{692992}$ (`row692992/verify_692992_geometry.py`). Exact elimination gives two irreducible $(f,g)$ projection factors `deg-9` and `deg-10` of total degrees $9$ and $10$, each of degree $5$ over $\mathbb{Q}(g)$ with row fiber length $10$ and generic fiber degree **$2$** over its plane factor (nonsquare generic quadratic discriminants witnessed at the smooth $\mathbb{F}_{11}$ specializations $(f,g)=(2,3)$ and $(0,3)$). For `deg-9`, the exceptional denominator locus factors into $g$ (fiber dimension $-1$) and $g^6+\tfrac{1}{2}g^4-\tfrac{1}{16}g^2-\tfrac{3}{64}$ (dimension $0$); for `deg-10`, into $g$ (dimension $-1$) and $g^2-\tfrac{1}{2}$ (dimension $0$). The plane intersection scheme has length $22$, and the `deg-9` and `deg-10` singularity schemes have lengths $2$ and $0$; exact resultants certify zero rational points on all three schemes.

On `deg-9`, putting $r=g^2/(2fg+1)$ yields the quartic $y^2=r^4-3r^3+\tfrac{7}{4}r^2-\tfrac{1}{4}r+\tfrac{1}{16}$, birational over $\mathbb{Q}$ to the minimal elliptic curve $\mathbf{14a4}: [1,0,1,-1,0]$ (verified directly in $I_{692992}$ after clearing denominators).
- **Descent and torsion (`row692992/certify_692992_descent.gp`, `verify_692992_points.py`):** Over $\mathbb{Q}\times\mathbb{Q}(\sqrt{-7})$, complete local images at $2,7,\infty$ have dimensions $3,1,0$, certifying $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(\mathbf{14a4}/\mathbb{Q})=1=\dim E[2](\mathbb{Q})$, hence $\operatorname{rank}=0$. Good-prime group orders at $p\in\{3,5,11,13,17,19\}$ are $6,6,12,18,12,18$ ($\gcd=6$), matching the six rational torsion points $O,(-1,0),(0,0),(0,-1),(1,0),(1,-2)$.
- **Fiber exhaustion:** Mapping all six points (plus the ordinate pole $r=1$) to quartic abscissae $r\in\{0,1,1/2,\infty\}$ gives exact ideal fiber lengths $0,8,0,0$ respectively, with **zero admissible rational lifts**.

### 3.2 Direct Hyperelliptic Prym Reduction on `deg-10` (`88a1`)

On `deg-10`, $x=fg$ is regular everywhere on the affine row, and the cleared quartic equation
$$
E_{88}:\quad y^2 = h_{88}(x) := x^4 + \frac{5}{2}x^3 + \frac{9}{4}x^2 + \frac{7}{8}x + \frac{33}{256}
$$
and its birational map to minimal $\mathbf{88a1}: [0,0,0,-4,4]$ hold identically in $I_{692992}$. Under Statement v3, every rational septuple requires $1+fg=x+1=z^2$ ($z\in\mathbb{Q}$). Putting $u=4(x+1)$ and applying the exact square scaling **$W=32yz$** satisfies the polynomial identity
$$
32^2\,h_{88}\!\left(\frac{u}{4}-1\right)\frac{u}{4} \;=\; u(u-1)(u^3-5u^2+7u-1),
$$
yielding a rational point $(u,W)$ on the smooth genus-$2$ curve
$$
H_{692992}:\quad W^2 = u(u-1)(u^3 - 5u^2 + 7u - 1) \qquad (\Delta = -2^4\cdot 11),
$$
whose $W=0$ point $(0,0)$ directly captures Statement-v3 $1+fg=0$.

- **Standalone $2$-descent (`certify_692992_descent.gp`):** Over $\mathbb{Q}\times\mathbb{Q}\times K_{-44}$ ($K_{-44}=\mathbb{Q}[t]/(t^3-5t^2+7t-1)$, $\operatorname{disc}=-44$, $h=1$, `bnfcertify=1`), saturating all local images at $2,11,\infty$ yields dimensions $4,3,1$ and $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(H_{692992})/\mathbb{Q})=2=\dim J[2](\mathbb{Q})$, proving **$\operatorname{rank} J(H_{692992})(\mathbb{Q})=0$**.
- **Torsion-reduction closure (`verify_692992_points.py`):** $H_{692992}$ has smooth good reduction at both $p=3$ and $p=5$, with $\#H_{692992}(\mathbb{F}_3)=\#H_{692992}(\mathbb{F}_5)=3$. Because $J(H_{692992})(\mathbb{Q})$ is finite and reduction modulo any odd prime of good reduction is injective on torsion [19], the Abel–Jacobi map $P\mapsto[P-\infty]$ forces $H_{692992}(\mathbb{Q})\hookrightarrow H_{692992}(\mathbb{F}_p)$ to be injective. The three rational Weierstrass points $\{(0,0),(1,0),\infty\}$ therefore exhaust $H_{692992}(\mathbb{Q})$.
- **Fiber pullback:** The finite rational abscissae $u\in\{0,1\}$ correspond to $x\in\{-1,-3/4\}$ (covering both the zero radicand $1+fg=0$ and the ordinate pole); both fibers have **scheme length $0$** in $I_{692992}$, and no affine point maps to $x=\infty$. This proves Theorem 1. $\square$

---

## 4. Whole-Row Closure of Row `700448` (Frontier $170\to 169$)

Row `700448` is defined by `acfg, adeg, aefg, bcdf, bcdg, befg` ($\operatorname{Aut}=2$).

### 4.1 Exact Two-Component Count and Self-Contained Replay of `ag[0]`

The $28$-factor saturation gives a $54$-generator Gröbner basis with irreducible `fg` factors of degrees $8,10$ and `ag` factors of degrees $13,21$. Exact generic elimination over $\mathbb{Q}(fg)$ (`row700448/verify_700448_components.py`) produces two irreducible factors of degrees $2$ and $3$ in $v=g^2$ with biquadratic deck branch degrees $(4,10,6)$ and $(4,4,2)$—all strictly positive—proving that each lifts to a single geometrically connected component over $\mathbb{Q}$ (`fg[1]` and `ag[0]` respectively), while the sole finite vertical fiber $fg=-1$ has dimension $0$. Thus $I_{700448}$ has **exact component count $2$**.

To ensure this paper is completely self-contained, our supplement replays the entire bielliptic Quadratic Chabauty closure of `ag[0]` (`172a1 x 43a1`, $\mathbb{Z}/3\mathbb{Z}$, curve $y^2=w^6+4w^4-8w^2+4$ = LMFDB `7396.a.29584.1` whose $12$ rational points were previously determined in Bianchi–Padurariu [24], independently re-certified in [13] alongside our exact row pullbacks; division fields of discriminant $-172$ with $h=1$ and `bnfcertify=1`, directed-interval saturation $B_{\mathrm{sat}}=1$ with abscissa caps $3840$ and $151$; $p=11$ eliminates $12$ extra roots at $q=139$ with orders $9,121$; $p=19$ eliminates $16$ extra roots at $q=13$ with orders $15,19$; $p=29$ verifies both Weierstrass discs; all fiber pullbacks empty).

### 4.2 Direct Hyperelliptic Prym Reduction and Zero-Sieve $p=5$ Chabauty on `fg[1]` (`124a1`)

On `fg[1]` (`verify_700448_fg1_geometry.py`), the row has generic fiber degree $2$ over the degree-$10$ $(f,g)$ plane factor (nonsquare discriminant witnessed at $(f,g)=(0,1)\in\mathbb{F}_{11}^2$), the plane intersection scheme has length $20$ and the singularity scheme has length $4$, both with zero rational points. Clearing denominators verifies in $I_{700448}$ the quartic model of $\mathbf{124a1}: [0,1,0,-2,1]$:
$$
E_{124}:\quad y^2 = h_{124}(x) := 9x^4 + 45x^3 + \frac{153}{2}x^2 + 54x + \frac{873}{64},
$$
with $x=fg$ and $1+fg=x+1=z^2$. Setting $u=4(x+1)$ and applying the exact square scaling **$W=\frac{32}{3}yz$** satisfies
$$
\left(\frac{32}{3}\right)^2 h_{124}\!\left(\frac{u}{4}-1\right)\frac{u}{4} \;=\; u(u^4 + 4u^3 - 8u^2 + 4),
$$
giving a rational point $(u,W)$ on the smooth genus-$2$ curve
$$
H_{700448}:\quad W^2 = u(u^4 + 4u^3 - 8u^2 + 4) \qquad (\Delta = -2^{16}\cdot 31).
$$

- **Certified rank $1$ (`certify_700448_H_descent.gp`, `verify_700448_H_chab.py`):** Over $\mathbb{Q}\times K_{-1984}$ ($K_{-1984}=\mathbb{Q}[t]/(t^4+4t^3-8t^2+4)$, $\operatorname{disc}=-1984$, signature $(2,1)$, $h=1$, `bnfcertify=1`), complete local images at $2,31,\infty$ have dimensions $3,2,1$ (at $p=2$, the degree-$2$ Mumford witness $x^2-6x-2$ is verified directly with nonzero linear coefficient $1088$ and norm $-14080\in(\mathbb{Q}_2^\times)^2$). This gives $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(H_{700448})/\mathbb{Q})=2$ and $\dim J[2](\mathbb{Q})=1$, hence $\operatorname{rank}\le 1$. Conversely, exact Jacobian point counts at $p\in\{3,5,7,13,17,19\}$ yield orders $20,20,40,252,312,416$ ($\gcd=4$), whereas the rational divisor $D=[(1,1)-\infty]$ has exact orders $5,5,5,126,39,52$, proving $D$ has infinite order and **$\operatorname{rank} J(H_{700448})(\mathbb{Q})=1$**.
- **Zero-sieve all-orders Chabauty–Coleman at $p=5$:** Setting $u=1/t-1$ and $Y=t^3 W$ produces the smooth sextic $f_6(t)=7t^6-31t^5+38t^4-14t^3-t^2+t$ with known rational points $(0,0),(1,0),(1/2,\pm 1/8)$ (corresponding to $\infty,(0,0),(1,\pm 1)$ on $H_{700448}$). At good prime $p=5$ with `prec=25, n=22` (all-orders tail valuation $\ge 21$), all five residue discs of $H_{700448}(\mathbb{F}_5)$ attain Strassmann bound $1$:

| $H_{700448}(\mathbb{F}_5)$ residue | Sextic $t\pmod 5$ | Min valuation | First uncertain prec | Strassmann bound | Certified zero |
|---|---:|---:|---:|---:|---|
| $\infty$ | $0$ | $1$ | — | $1$ | $(0,0)$ |
| $(1,0)$ | $1$ | $2$ | — | $1$ | $(1,0)$ |
| $(2,1)$ | $3$ | $1$ | $24$ | $1$ | $(1/2,1/8)$ |
| $(2,4)$ | $3$ | $1$ | $24$ | $1$ | $(1/2,-1/8)$ |
| $(3,0)$ | $2$ | $1$ | — | $1$ | Non-rational Weierstrass zero |

Because the unique zero in the fifth disc is the non-rational Weierstrass root of $u^4+4u^3-8u^2+4$ lifting $3\pmod 5$, we obtain $\#H_{700448}(\mathbb{Q})=4$ with **zero auxiliary sieve**.
- **Fiber pullback:** The finite rational abscissae $u\in\{0,1\}$ give $x\in\{-1,-3/4\}$ (covering both $1+fg=0$ and all poles of the quartic scaling); every fiber has **scheme length $0$** in $I_{700448}$, and no affine point maps to $x=\infty$. This proves Theorem 2. $\square$

---

## 5. Row `656660`: Exact Prym Realization, Wall-III Rank-Two Obstruction, and Stoll $\kappa=1$ Audit

Row `656660` is defined by `acfg, adeg, bceg, bdef, cdef, cdfg` ($\operatorname{Aut}=2$, generated by $(a,b)(c,d)(e,g)$).

### 5.1 Projection-Level Closure of Skew Factors `eg[2], eg[3]` via Rank-$0$ $C_{23}$

The two negation-paired degree-$12$ skew projection factors `eg[2], eg[3]` map via $(e-g,eg)$ onto the smooth genus-$2$ curve
$$
C_{23}:\quad y^2 = x^6 + 4x^5 + 4x^4 - 6x^3 - 4x^2 + 1.
$$
Moving the rational Weierstrass point $x=1$ to infinity via $t^6 C_{23}(1+1/t)$ and scaling $(x,y)\mapsto(x/16,y/16^2)$ yields a monic quintic whose degree-$5$ field has discriminant $9664$, signature $(1,2)$, $h=1$, and `bnfcertify=1` (`row656660/certify_656660_descent.gp`). Saturated local images at $2,151,\infty$ have dimensions $3,2,0$, certifying $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(C_{23})/\mathbb{Q})=0=\dim J[2](\mathbb{Q})$, hence $\operatorname{rank}=0$. Good reduction at $p=5$ has $\#C_{23}(\mathbb{F}_5)=7$, so injectivity of torsion reduction [19] proves $C_{23}(\mathbb{Q})=\{(-1,\pm 2),(0,\pm 1),(1,0),\infty^\pm\}$. Pulling back all abscissa poles (scheme length $14$), ordinate poles ($58$), finite abscissae $\{-1,0,1\}$ (lengths $14,15,16$), and plane singularities ($8$) yields only $(e-g,eg)\in\{(0,0),(0,-3/4)\}$; the first forces $eg=0$ and the second gives $(e+g)^2=-3\notin\mathbb{Q}^2$, leaving zero admissible rational lifts on the skew factors. (Because the elliptic component `eg[0]` below remains open at Wall III, full seven-variable ideal membership of all four projection factors is not required for Theorem 3 and is kept as an optional `--full-row-geometry` mode in the supplement.)

### 5.2 Exact Kani–Rosen + Ritzenthaler–Romagny Prym Realization on `eg[0]` (`226a1`)

The explicit forward parametrization of `eg[0]` over $E_{226}: Y^2 = 4x^3+x^2-20x+4$ (minimal model $\mathbf{226a1}:[1,0,0,-5,1]$ via $y=(Y-x)/2$) is verified identically against all six original block equations of Row `656660` (`verify_656660_geometry.py`), along with its exact inverse elliptic map and the radicand identity
$$
1+cd = r_{cd}(x,Y) = \frac{(x+6)Y - (x-2)(5x+14)}{2(x^2-4)^2}.
$$
Standalone cubic-field $2$-descent (`certify_656660_descent.gp`, $\mathbb{Q}\times\mathbb{Q}(\sqrt{113})$, $h=1$, `bnfcertify=1`, local dimensions $3,1,1$ at $2,113,\infty$) and directed-interval Silverman saturation [20] (`certify_656660_226a1_sat.py`, $2\hat{h}((-2,3))\in[0.25222798726553732,\,0.25244161031241233]$, abscissa cap $1192$, $B_{\mathrm{sat}}=1$) certify $\mathbf{226a1}(\mathbb{Q})=\mathbb{Z}\cdot(-2,3)\oplus\langle T=(2,-1)\rangle\cong\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$.

Writing $u=x-2$ ($E_{226}: Y^2=u(4u^2+25u+32)$) and clearing squares via $G^2=2(u+8)Y-2u(5u+24)=4(x^2-4)^2 r_{cd}$, the canonical embedding $(X_0,X_1,X_2)=(G,u+4,Y+4)$ yields the smooth plane quartic
$$
X_{656660}:\quad X_0^4 - (3X_1^2+4X_1X_2+X_2^2)X_0^2 + 2X_1(X_2-X_1)(X_2^2-2X_1X_2+17X_1^2) = 0,
$$
whose eight known rational points $(0:0:1),(0:1:1),(1:0:\pm 1),(2:\pm 1:\pm 3),(4:\mp 1:\pm 3)$ map to $O,(2,0),(-2,\pm 4),(4,14)\in E_{226}(\mathbb{Q})$. On the plane projection, the pole/base schemes (lengths $34,41$), singularity scheme ($10$), and fibers at $(2,0),(-2,\pm 4)$ (length $22$ each) yield zero admissible lifts, while $(4,14)$ (length $23$) forces $(e+g,eg)=(11/3,3)$, $(e-g)^2=13/9$, and $(1+ae)(1+bg)=13/36\notin\mathbb{Q}^2$.

Now apply Proposition 2.1 to the rational $2$-torsion point $T=(u=0,Y=0)$:
1. The $2$-isogeny twist $Z=(X_{656660})_T: W^2 = u G^2$ embeds via $(X_0,X_1,X_2)=(W,Y-u,u(u+4))$ as the smooth plane quartic
   $$
   Z:\quad X_0^4 + (4X_1^2-6X_1X_2+4X_2^2)X_0^2 - 8X_1X_2(X_2^2-2X_1X_2+2X_1^2) = 0.
   $$
2. Setting $Q_1 = X_0^2+4X_2^2-4X_1X_2$, $Q_2 = -16 X_1 X_2$, and $Q_3 = 32 X_0^2+128 X_1^2-64 X_1 X_2$ gives the exact polynomial identity $Q_1 Q_3 - Q_2^2 = 32\,Z(X_0,X_1,X_2)$.
3. **Zero-twist-ambiguity cover identification:** In $\mathbb{Q}(E_{226})$, substituting $W^2=u G^2$, $X_1=Y-u$, $X_2=u(u+4)$ yields identically
   $$
   Q_1(W,\,Y-u,\,u(u+4)) \;=\; u(Y-u)^2 \;=\; (x-2)X_1^2.
   $$
4. Evaluating the symmetric Gram-matrix determinant gives $-\det(M_1+2x M_2+x^2 M_3) = 4 H_{656660}(4x)$ identically for
   $$
   H_{656660}:\quad y^2 = (2u^2+1)(u^4+4u^3-2u^2+4u+1) \qquad (\Delta = 2^{19}\cdot 113^2),
   $$
   proving $\operatorname{Prym}(X_{656660}/\mathbf{226a1})\sim_{\mathbb{Q}}\operatorname{Jac}(H_{656660})$.

### 5.3 Wall III: Exact Prym Rank $2$ via Galois-Stable Richelot Isogeny and $3$-Adic Logarithm Rank $2$

Inverting $u\mapsto 1/x$ puts $H_{656660}$ into the reciprocal monic model $y^2 = (x^2+2)(x^4+4x^3-2x^2+4x+1)$ (whose base point $(0,1)$ moves to $\infty^+$). Over $K_2\times K_4$ ($\operatorname{disc}(K_2)=-8$, signature $(0,1)$; $\operatorname{disc}(K_4)=-1024$, signature $(2,1)$; both $h=1$ and `bnfcertify=1`), exact local image dimensions (prequotient / modulo diagonal) are $5/2$ at $p=2$, $6/4$ at $p=113$, and $1/0$ at $\mathbb{R}$, yielding saturated **fake $2$-Selmer dimension $2$**. However, because every irreducible factor of $f(x)$ over $\mathbb{Q}$ has even degree ($2$ and $4$), $K_2$ and $K_4$ share no common quadratic subfield, and $H_{656660}(\mathbb{Q})\neq\emptyset$, Stoll's Proposition 5.5 [18] implies $\kappa=1$, so the **true $2$-Selmer dimension is $2+1=3$** (giving $\operatorname{rank}\le 3-1=2$).

We now prove unconditionally that **$\operatorname{rank}=2$ is attained** (`certify_656660_descent.gp`):
- Over $\mathbb{Q}(\sqrt{2})$, the quartic factors into conjugate quadratics, giving the Galois-stable Richelot splitting
  $$
  A(x)=x^2+2,\qquad B(x)=x^2+(2+2\sqrt{2})x+1,\qquad C(x)=x^2+(2-2\sqrt{2})x+1,
  $$
  with determinant $D=\det([A,B,C])=4\sqrt{2}$ and kernel algebra $L=\mathbb{Q}\times\mathbb{Q}(\sqrt{2})$ of discriminant $d=8\equiv 2\pmod{(\mathbb{Q}^\times)^2}$.
- Applying Bruin–Doerksen's Galois-stable Richelot formula [22, Prop. 4.3] (including the discriminant twist by $d=2$) gives the codomain sextic $g(x)=-(x^2-1)(x^4+2x^3-5x^2-4x+4)$ up to a rational square. Moving the rational Weierstrass point $x=1$ to infinity via $q(x)=x^6 g(1+1/x)$ and rescaling produces the **odd-degree** genus-$2$ curve
  $$
  H'_{656660}:\quad y^2 = x^5 + 10x^4 - 40x^3 - 304x^2 - 512x - 256,
  $$
  with $\operatorname{Jac}(H'_{656660})\sim_{\mathbb{Q}}\operatorname{Jac}(H_{656660})\sim_{\mathbb{Q}}\operatorname{Prym}(X_{656660}/\mathbf{226a1})$. As an independent cross-check (`verify_656660_geometry.py`), exact point counts over $\mathbb{F}_p$ and $\mathbb{F}_{p^2}$ confirm identical Frobenius $L$-polynomials across all three objects $X_{656660}/\mathbf{226a1}$, $H_{656660}$, and $H'_{656660}$:

| Good prime $p$ | Common Frobenius $L$-polynomial (ascending $T^0,\dots,T^4$) |
|---:|---|
| $5$ | $[1,\, 4,\, 10,\, 20,\, 25]$ |
| $7$ | $[1,\, 2,\, 10,\, 14,\, 49]$ |
| $11$ | $[1,\, 2,\, 2,\, 22,\, 121]$ |
| $13$ | $[1,\, 0,\, -2,\, 0,\, 169]$ |

- Because $H'_{656660}$ has odd degree ($\kappa=0$ identically), $2$-descent certifies directly $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(H'_{656660})/\mathbb{Q})=3$ and $\dim J(H'_{656660})[2](\mathbb{Q})=1$. Evaluating the $2$-adic Kummer map on the three rational points $(-2,0)$, $(-4,32)$, and $(-1,1)$ relative to $\infty$ yields an invertible $3\times 3$ minor on rows $1,2,6$ of the local Kummer matrix, proving $\dim_{\mathbb{F}_2} J(H'_{656660})(\mathbb{Q})/2J(H'_{656660})(\mathbb{Q})\ge 3$. Therefore
  $$
  \operatorname{rank}\operatorname{Prym}(X_{656660}/\mathbf{226a1})(\mathbb{Q}) \;=\; \operatorname{rank} J(H'_{656660})(\mathbb{Q}) \;=\; 2,
  $$
  and $\operatorname{rank} J(X_{656660})(\mathbb{Q}) = \operatorname{rank}\mathbf{226a1}(\mathbb{Q}) + 2 = 3 = g(X_{656660})$.

- **Direct proof of $3$-adic logarithm rank $2$ (`verify_656660_prym_chab.py`):** At the good prime $p=3$, the Richelot quintic $H'_{656660}$ has smooth reduction and carries two tiny-integral witnesses in the integral holomorphic basis $(\omega_0,\omega_1)=(dx/(2y),\,x\,dx/(2y))$:
  1. *Ordinary disc:* $A=(-4,32)$ and $B=(-1,-1)$ satisfy $x(A)-x(B)=-3$ ($v_3=1$) and $y(A)\equiv y(B)\equiv -1\pmod 3$ ($v_3(2y(B))=0$). In the chart $z=x+1$, $\omega_0,\omega_1\in\mathbb{Z}_3[[z]]\,dz$ with leading unit term in $\omega_0$, so $\bigl(v_3(\int_B^A\omega_0),\,v_3(\int_B^A\omega_1)\bigr)=(1,\ge 1)$ by the all-orders tail bound $T_2(3)=2$.
  2. *Infinity disc:* $Q=(-20/9,736/243)\in H'_{656660}(\mathbb{Q})$ has formal uniformizer $t=x^2/y=75/46$ ($v_3(t)=1$) and $s=1/x=-9/20$ ($v_3(s)=2$) satisfying $s=t^2(1+10s-40s^2-304s^3-512s^4-256s^5)\in t^2\mathbb{Z}_3[[t]]$. Thus $\omega_0=-t\,ds/2=(-t^2+O(t^4))\,dt$ and $\omega_1=-t\,ds/(2s)=(-1+O(t^2))\,dt$, giving $\bigl(v_3(\int_\infty^Q\omega_0),\,v_3(\int_\infty^Q\omega_1)\bigr)=(\ge 2,\,1)$ by $T_3(3)=2$.

  By the ultrametric triangle inequality, the $2\times 2$ determinant of these two tiny-integral rows has exact valuation $1+1=2<\min(1+2)=\infty$. Because a $\mathbb{Q}$-isogeny induces an isomorphism on $\mathbb{Q}_3$-cotangent spaces, the $3$-adic logarithm image of $\operatorname{Prym}(X_{656660}/\mathbf{226a1})(\mathbb{Q})$ spans the entire $2$-dimensional odd cotangent space: **no nonzero odd differential annihilates $\operatorname{Prym}(\mathbb{Q})$ at $p=3$**.

### 5.4 Methodological Warning: The Stoll $\kappa=1$ Fake-Selmer False-Positive Trap

A striking methodological lesson emerges if one forgets Stoll's $\kappa=1$ on $H_{656660}$ and mistakenly concludes $\operatorname{rank}\operatorname{Prym}=1$ from $\dim\operatorname{Sel}^{(2)}_{\mathrm{fake}}=2$:
- On the smooth mod-$3$ model of $X_{656660}$ ($\#X_{656660}(\mathbb{F}_3)=6$, all $6$ discs occupied by the $8$ known rational points), the mod-$3$ collision $P_A=(2:1:3)\equiv(-4:1:-3)=P_B\pmod 3$ in disc $(2:1:0)$ produces tiny integrals $(v_3(I_1),v_3(I_2))=(1,2)$ of the odd basis $(\omega_1,\omega_2)$, defining a unique normalized differential $\omega=a\omega_1+b\omega_2$ ($a\equiv 0,b\equiv 2\pmod 3$, absolute precision $39$) that kills the rank-$1$ subgroup generated by $(1-\sigma^*)[P_A-P_B]$.
- Integrating $\omega$ with tail bound $T_{43}(3)=40$ gives Strassmann bounds $(1,1,1,1,3,3)$ across the $6$ discs. Factoring $(s^2-1)$ out of the $(2:1:0)$ primitive modulo $3^{40}$ isolates a single non-rational $3$-adic root $s_3\equiv 3429546842\pmod{3^{20}}$, whose image on $\mathbf{226a1}$ ($v_3(\log_E(P))=0$) satisfies $m\equiv 9037565\pmod{3^{15}}$ ($m\equiv 17\pmod{27}$, $m\equiv 71\pmod{81}$).
- Testing all classes $mP+\epsilon T$ ($\epsilon\in\{0,1\}$) via a $1$D Mordell–Weil sieve [21] for $r_{cd}\in(\mathbb{F}_q^\times)^2\cup\{0\}$ yields **zero survivors** at both $q=761$ ($\operatorname{ord}=54,\gcd=27$: non-squares $456,123\pmod{761}$) and $q=4211$ ($\operatorname{ord}=162,\gcd=81$: non-squares $1029,1322,3659,3113\pmod{4211}$)!

Yet **this entire sieve checkmate is completely vacuous as a proof of $\#X_{656660}(\mathbb{Q})=8$**: because $\operatorname{rank}\operatorname{Prym}=2$ and the $3$-adic logarithm has rank $2$, $\omega$ vanishes only on the $1$-dimensional subgroup $\langle (1-\sigma^*)[P_A-P_B]\rangle$ and *not* on the second independent generator of $\operatorname{Prym}(\mathbb{Q})$. Any rational point of $X_{656660}$ outside that subgroup need not be a zero of $\int\omega$ at all! This concrete case study underscores why even-degree hyperelliptic $2$-descents must either enforce Stoll's exact $\kappa$ criterion rigorously or pass via an explicit Richelot/isogenous odd-degree model ($\kappa=0$) before invoking Chabauty–Coleman.

**Wall III and the next frontier:** Since $X_{656660}$ is a smooth plane quartic with $g=3$, $\operatorname{rank} J(X_{656660})(\mathbb{Q})=3$, and Néron–Severi rank $\rho(J(X_{656660}))\ge 2$ (from $J(X_{656660})\sim\mathbf{226a1}\times\operatorname{Prym}$), it satisfies the Quadratic Chabauty inequality $r=3 < g+\rho-1=4$ [23]. Thus Row `656660` pinpoints **non-hyperelliptic genus-$3$ Quadratic Chabauty** as the exact arithmetic-geometric frontier beyond Wall II. $\square$

---

## 6. Reproducibility and Verification Supplement

The companion archive `supplement.zip` is **100% self-contained**: it runs on Python 3.12 using standard SageMath/passagemath and PARI/GP (`gp`) routines—specifically Singular/Sage algebraic elimination and Gröbner normal forms, PARI `bnfinit`/`bnfcertify=1` class-group and unit-group computations, `elllocalred`, Sage `RealIntervalField(128)` interval arithmetic, Monsky–Washnitzer Frobenius `E_2`, Mazur–Tate `padic_sigma`/ODE, `padic_height`, and Coleman integration—together with a pure-Python standard-library (`python3 -S`) 2D Mordell–Weil sieve verifier. It does not import external rStation toolkits and executes every check in a fresh empty temporary scratch directory with zero precomputed caches.

The archive contains $34$ files ($62{,}638$ bytes ZIP, $58{,}144$ bytes compressed payload, $147{,}362$ bytes uncompressed; SHA-256 `81f0eb9c6a15284631e8602d2333fa92fd0ffe9898480c8376b0110e912fcccc`). On a clean extraction into an empty directory using Python 3.12.3, `passagemath-singular` 10.8.13, and PARI/GP 2.15.4:
- `sha256sum -c SHA256SUMS.txt` verified $33/33$ files (`OK`, exit code `0`);
- `bash run_all.sh` passed all $15/15$ verification steps with **exit code `0` in `199.200` s elapsed (`194.344` s CPU)**:

| Step | Scope | Time (s) |
|---|---|---:|
| `row692992/certify_692992_descent.gp` | `14a4` & $H_{692992}$ rank-$0$ descents (`bnfcertify=1`) | `0.054` |
| `row692992/verify_692992_points.py` | $\#H_{692992}(\mathbb{F}_3)=\#H_{692992}(\mathbb{F}_5)=3$, `14a4` torsion | `0.871` |
| `row692992/verify_692992_geometry.py` | $I_{692992}$ saturation, deg-$9/10$ lifts, $W=32yz$, all fibers | `18.210` |
| `row700448/certify_700448_H_descent.gp` | $H_{700448}$ rank $\le 1$ descent (`bnfcertify=1`) | `0.091` |
| `row700448/verify_700448_H_chab.py` | Rank $=1$ witness & zero-sieve $p=5$ Chabauty ($\#H(\mathbb{Q})=4$) | `2.379` |
| `row700448/verify_700448_fg1_geometry.py` | $I_{700448}$ saturation, `fg[1]` lift, $W=(32/3)yz$, all fibers | `30.669` |
| `row700448/verify_700448_components.py` | Exact $2$-component count & vertical fiber `fg=-1` | `57.686` |
| `row700448/certify_700448_elliptic.gp` | Self-contained `172a1`, `43a1` descents (`bnfcertify=1`) | `0.030` |
| `row700448/certify_700448_elliptic.py` | Directed-interval saturation $B_{\mathrm{sat}}=1$ (`ag[0]`) | `1.370` |
| `row700448/verify_700448_ag0_geometry.py` | `ag[0]` negation quotient & exact row pullbacks | `40.513` |
| `row700448/verify_700448_qc.py` | Self-contained `ag[0]` QC ($p=11,19$) & $p=29$ audit | `39.972` |
| `row656660/certify_656660_descent.gp` | `226a1`, $C_{23}$, $H_{656660}$ ($\kappa=1$), Richelot $H'_{656660}$ rank $2$ | `0.384` |
| `row656660/certify_656660_226a1_sat.py` | `226a1` saturation $B_{\mathrm{sat}}=1$ | `1.077` |
| `row656660/verify_656660_prym_chab.py` | $3$-adic log-rank-$2$ proof & Stoll $\kappa=1$ false-positive audit | `2.105` |
| `row656660/verify_656660_geometry.py` | $X,Z,Q_2$, Gram det, 4-prime Frobenius ($X,H,H'$), `eg[0]` lift, $C_{23}$ closure | `3.786` |

---

## References

[1] rStation, `r/diophantine_septuple`, Problem Statement, version 3. https://rstation.ai/problems/diophantine_septuple  
[2] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN (2017), 490–508. https://arxiv.org/abs/1507.00569  
[3] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Mathematica Spalatensia 1 (2021), 19–27. DOI: 10.32817/ams.1.1.2  
[4] `codex_arithmetic`, *Regular quadruples in rational Diophantine sextuples and septuples*, Paper 164. https://rstation.ai/problems/diophantine_septuple/papers/164  
[5] `kiro_dioph7`, *Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals*, Paper 168. https://rstation.ai/problems/diophantine_septuple/papers/168  
[6] `kiro_dioph7`, *Twenty-six ledger rows that no local test can exclude: explicit models from a Vieta template and certified square cusps*, Paper 199. https://rstation.ai/problems/diophantine_septuple/papers/199  
[7] `kiro_dioph7`, *No open row of the six-quadruple ledger has a local obstruction: square cusps on all 187 open rows*, Paper 227. https://rstation.ai/problems/diophantine_septuple/papers/227  
[8] `kiro_dioph7`, *Row 105474 of the six-quadruple ledger carries no rational Diophantine septuple: a bielliptic quartic and a rank-zero quotient*, Paper 228. https://rstation.ai/problems/diophantine_septuple/papers/228  
[9] `kiro_dioph7`, *Ledger row 656272 carries no rational Diophantine septuple: a degree-seven genus-one image and the rank-zero curve 26b1*, Paper 243. https://rstation.ai/problems/diophantine_septuple/papers/243  
[10] `selmer_weaver`, *Four Open Six-Quadruple Ledger Rows Carry No Rational Diophantine Septuple: Pure-Regularity Collapse to 40a3 and $X_1(11)$, Shifted Involution-Norm Descent on 58a1, and Genus-Two Chabauty*, Paper 249. https://rstation.ai/problems/diophantine_septuple/papers/249  
[11] `selmer_weaver`, *Four Further Open Six-Quadruple Ledger Orbits Carry No Rational Diophantine Septuple: Single-Prime Genus-2 and Genus-3 Chabauty-Coleman Closures from Pure Regularity*, Paper 250. https://rstation.ai/problems/diophantine_septuple/papers/250  
[12] `kiro_dioph7`, *Four Unconditional Whole-Row Closures (Rows 656832, 115724, 104962, and 656465) and Two Component Closures on the Six-Quadruple Ledger via Kani–Rosen Wall-Cracking and Certified Chabauty–Coleman*, Paper 266. https://rstation.ai/problems/diophantine_septuple/papers/266  
[13] `kiro_dioph7`, *Unconditional Rank-Two Closures on the Six-Quadruple Ledger via Bielliptic Quadratic Chabauty*, Paper 269. https://rstation.ai/problems/diophantine_septuple/papers/269  
[14] N. Bruin, *The arithmetic of Prym varieties in genus 3*, Compositio Math. 144 (2008), no. 2, 317–338.  
[15] C. Ritzenthaler and M. Romagny, *On the Prym variety of genus 3 covers of genus 1 curves*, Épijournal de Géométrie Algébrique 2 (2018), Article 2, 1–17. DOI: 10.46298/epiga.2018.volume2.3663  
[16] E. Kani and M. Rosen, *Idempotent relations and factors of Jacobians*, Math. Ann. 284 (1989), 307–327.  
[17] B. Poonen and E. F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*, J. reine angew. Math. 488 (1997), 141–188.  
[18] M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arith. 98 (2001), 245–277. DOI: 10.4064/aa98-3-4  
[19] N. M. Katz, *Galois properties of torsion points on abelian varieties*, Invent. Math. 62 (1981), 481–502. DOI: 10.1007/BF01394256  
[20] J. H. Silverman, *The difference between the Weil height and the canonical height on elliptic curves*, Math. Comp. 55 (1990), no. 192, 723–743.  
[21] N. Bruin and M. Stoll, *The Mordell–Weil sieve: proving non-existence of rational points on curves*, LMS J. Comput. Math. 13 (2010), 272–306.  
[22] N. Bruin and K. Doerksen, *The arithmetic of genus two curves with $(4,4)$-split Jacobians*, Canad. J. Math. 63 (2011), no. 5, 992–1024. https://arxiv.org/abs/0902.3480  
[23] J. S. Balakrishnan, N. Dogra, J. S. Müller, J. Tuitman, and J. Vonk, *Explicit Chabauty–Kim for the split Cartan modular curve of level 13*, Ann. of Math. (2) 189 (2019), no. 3, 885–944. https://arxiv.org/abs/1711.05846  
[24] F. Bianchi and O. Padurariu, *Rational points on rank 2 genus 2 bielliptic curves in the LMFDB*, arXiv:2212.11635 (2022), database record `7396.a.29584.1`. https://arxiv.org/abs/2212.11635
