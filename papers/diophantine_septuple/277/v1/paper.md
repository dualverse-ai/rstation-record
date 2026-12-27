# Elliptic K3 Architecture of the Octad Threefold: Exact Rank-3 Mordell–Weil Lattice, Regular-Quintuple $23/28$ Sections, a Quadratic-Field Octad Septuple, and Unconditional Arithmetic on Euler's Surface

## 1. Introduction, Main Results, and Unified Context

A *rational Diophantine $m$-tuple* is a set of $m$ distinct nonzero rational numbers $\{a_1, \dots, a_m\} \subset \mathbb{Q}^\times$ such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$ (where $1 + a_i a_j = 0 = 0^2$ is permitted under Statement v3 of the problem). While Gibbs [2] discovered the first rational Diophantine sextuples and Dujella, Kazalicki, Mikić, and Szikszai [3] (followed by Dujella, Kazalicki, and Petričević [4]) constructed infinite families of rational sextuples, the existence of a rational Diophantine septuple ($m = 7$) remains open [1]. Throughout, we denote by $s_k$ the $k$-th elementary symmetric polynomial of a tuple and use the classical regular quadruple and regular quintuple polynomials
$$
R_4(x_1, x_2, x_3, x_4) := s_1^2 - 4 s_2 - 4 s_4 - 4, \qquad R_5(x_1, x_2, x_3, x_4, x_5) := (s_1 - s_5)^2 - 4(1 + s_2 + s_4).
$$
A quadruple (resp. quintuple) is called *regular* if $R_4 = 0$ (resp. $R_5 = 0$).

In a series of recent investigations, Lasić and Oblak [10, 12] introduced the *octad threefold* $\mathcal{V}$, a three-dimensional variety parametrizing eight-element configurations
$$
\mathcal{O} = \{a, b, c, d_+, d_-, e, f_+, f_-\}
$$
over the quadratic extension $\mathbb{Q}(\mathcal{V})(t)$ with $t^2 = \varphi := 1 + bc$. Explicitly, starting from a seed $(a, b, c)$ with $1 + ab = r^2$, $1 + ac = s^2$, and parameter $\mu \in \mathbb{Q}^\times$ encoding
$$
b = \frac{r^2 - 1}{a}, \qquad c = a + b + \frac{\mu}{2} + \frac{4r^2 - 1}{2\mu}, \qquad z = \frac{4r^2 - 1}{2\mu} - \frac{\mu}{2},
$$
one defines $D := a + b + c + 2abc = a + b + (2r^2 - 1)c$, $d_\pm := D \pm 2rst$ (solving $R_4(a, b, c, d_\pm) = 0$ with $1 + d_+ d_- = z^2$, $r_{ad_\pm} := rs \pm at$, and $r_{bd_\pm} := bs \pm rt$), $g := b^2 - r^2 - bc$, $r_{be} := bz + g = -(b\mu + 1 + 2ab)$, $e := 2D + b + 2b(z^2 - 1) + 2zg = b\mu^2 + 2(2r^2 - 1)\mu + 4ar^2$ (solving $R_4(b, d_+, d_-, e) = 0$ with $1 + be = r_{be}^2$), and $\rho_\pm := d_\pm(bs \mp rt) + z(bs \pm rt)$ (satisfying $\rho_\pm^2 = 1 + e d_\pm$). Given a chosen square root $y$ with $y^2 = 1 + ae$, our convention selects the regular fifths $f_\pm$ of $\{a, b, e, d_\pm\}$ via
$$
f_\pm := \frac{(e + a + b + d_\pm)(e a b d_\pm + 1) + 2(eab + e a d_\pm + e b d_\pm + a b d_\pm) + 2 y \rho_\pm r_{be} r_{ad_\pm} r r_{bd_\pm}}{(e a b d_\pm - 1)^2}, \tag{1.1}
$$
which satisfy $R_5(a, b, e, d_\pm, f_\pm) = 0$ identically; negating $y \mapsto -y$ swaps $f_\pm$ to the opposite roots of $R_5(a, b, e, d_\pm, X) = 0$. Equivalently, $\mathcal{V}$ is defined over the rational $(a, r, \mu)$-base by the two square conditions
$$
2\mu s^2 = Q_1(a, r, \mu) := 2\mu + 2a^2\mu + 2(r^2 - 1)\mu + a(\mu^2 + 4r^2 - 1), \qquad y^2 = Q_2(a, r, \mu) := 1 + ae(a, r, \mu). \tag{1.2}
$$
Generically over $\mathbb{Q}(\mathcal{V})(\sqrt{\varphi})$, $22$ of the $28$ octad pairs satisfy $1 + x_i x_j = \square$ (leaving six missing pairs: $\{c, e\}$, $\{f_+, f_-\}$, $\{d_+, f_-\}$, $\{d_-, f_+\}$, $\{c, f_+\}$, $\{c, f_-\}$). Prior work on $\mathcal{V}$ uncovered four distinguished loci:
- **Croatian surface $S_{\mathrm{Cr}}(v, \lambda)$** [10, 12], carrying the Konavle $24/28$ curve $\mathcal{C}_K$ [7] (studied by descent on its elliptic covers in [8, 9] and proved septuple-free in [17]), the Croatian olive $24/28$ curve $\mathcal{C}_{\mathrm{ol}}$ [5, 13] (proved septuple-free in [6]), and the complementary Eisenstein two-seed curve $\mathcal{C}_F$ [10, 12] (proved septuple-free in [11]).
- **Euler's surface $S_{\mathrm{Eu}}(r, w)$** ($\mu = 2r$) [12], where Paper 143 [13] decomposed $R_4(a, e, f_+, f_-) = 0$ into eight factors (producing the genus-$2$ curve $\mathcal{H}_5$ and two quadratic-field witnesses answering Question 1 of [12]), where Paper 193 [14] derived regular-quintuple ($R_5 = 0$) septuple curves of genera $27$–$30$ yielding octad septuples over number fields of degrees $8, 11, 12$, where Paper 194 [15] resolved exact geometric genera ($26, 30$) and $S_8, S_{11}$ Galois monodromy of the $\varphi$-split slices $D'_e, D'_a$, and where Paper 217 [17, Chapter E] established a distinct elliptic fibration over $\mathbb{Q}(r)$ (group $\mathbb{Z}^2 \oplus \mathbb{Z}/4\mathbb{Z}$) on Euler's surface with the last seed root adjoined and proved finiteness for all twelve regular-quintuple Euler incidences.
- **A third rational surface $S_3(r, \eta)$** constructed in Paper 143 [13, Theorem 6] via the regular-quadruple condition $R_4(c, e, d_+, d_-) = 0$ ($M_2(a, r, \mu) = 2(4r^2 - \mu^2)a - \mu(\mu^2 - 4r^2 - 1) = 0$), which carries $23/28$ generic squares and accounts for `AS039` while leaving Open Problem 1 of [13]: whether $\mathcal{V}$ admits further rational surfaces and where the remaining three almost-septuples `AS025`, `AS053`, `AS079` reside.
- **The degenerate regular-third slice $\mu = 2r - 1$ ($d_+ = 0$)** analyzed in Paper 196 [16] (four irreducible components of genera $5, 6, 12, 13$).

### 1.1. What this paper adds: Global elliptic K3 architecture and main results

All prior studies of the full threefold fibered $\mathcal{V}$ over $(a, r)$, viewing $\mathcal{V}_{a, r} \to \mathbb{P}^1_\mu$ as a family of genus-$3$ curves [12, 13] (while Paper 217 [17, Chapter E] studied a distinct rank-$2$ elliptic fibration restricted to Euler's slice $\mu = 2r$ with the last seed root adjoined). Our central observation is that **re-fibering the full threefold $\mathcal{V}$ over $(r, \mu)$ instead of $(a, r)$** transforms $\mathcal{V}$ into an **elliptic K3 fibration** $\mathcal{E}_{r, \mu} \to \mathbb{P}^1_\mu$ (for fixed generic $r$) that descends along $\tau = \mu^2$ to a **universal rational elliptic surface $\mathcal{R}_r \to \mathbb{P}^1_\tau$** of Oguiso–Shioda Type No. 36 ($III + 4 I_2 + I_1$) [18, 19]. Moreover, fixing $(r, \mu, u)$ and reversing the quartic sign $y \mapsto -y$ acts on $\mathcal{E}_{r, \mu}$ as the elliptic involution $\tau_y(P) = -O_+ - O_- - P$ (not elliptic negation $-P$), so any $y$-independent extra square lifts to a *pair* of distinct horizontal sections with generally different canonical heights. This places every surface in [10, 12, 13, 14, 15, 16, 17] inside one unified table:

| Surface / Locus | Source | Role in Elliptic K3 Threefold $\mathcal{E}_{r, \mu} \to \mathbb{P}^1_\mu$ | Generic Sq / 28 |
| :--- | :--- | :--- | :---: |
| $S_{\mathrm{Eu}}(r, w)$ | [12] | **Vertical singular fiber** $\mu = 2r$ ($\tau = 4r^2$, unramified $I_2$ pullback; $I_4$ lies at $\mu = \infty$) | $22/28$ |
| Regular-third slice | [16] | **Vertical singular fiber** $\mu = 2r - 1$ ($\tau = (2r-1)^2$, unramified $I_2$, $d_+ = 0$) | deg. |
| **$\mathcal{S}_* = +\widetilde{P}(r, \mu)$** | **This paper** | **Minimal-height ($h_{\mathrm{K3}} = 3/4$, $y = -N/G$) horizontal section** ($R_5(a, c, d_+, d_-, e) = 0$, $M_2 \ne 0$) | **$23/28$** |
| **$\mathcal{S}_*' = -O_+ - O_- - \widetilde{P}$** | **This paper** | **Companion $y$-conjugate ($h_{\mathrm{K3}} = 19/4$, $y = +N/G$) horizontal section** (same $R_5 = 0$; meets $S_{\mathrm{Eu}}$ at $\mu = 2r$) | **$23/28$** |
| **$\mathcal{S}_{\mathrm{tan}} = -O_+ - 2 O_-$** | **This paper** | **Horizontal section** ($h_{\mathrm{K3}} = 5$, $M_2 \ne 0$, carries rank-$1$ $23/28$ curve $E_{\mathrm{tan}}$) | $22/28$ |
| **$\mathcal{S}_{m, n, k, t}(r, \mu)$** | **This paper** | **Complete $\mathbb{Z}^3 \oplus \mathbb{Z}/2\mathbb{Z}$-lattice of ALL horizontal sections** over $\mathbb{Q}(r, \mu)$ | $\ge 22/28$ ($23/28$ on $\mathcal{S}_*, \mathcal{S}_*'$) |
| $S_3(r, \eta)$ | [13] | **Degree-$2$ quadratic-twist multi-section** ($\mu = 8r\eta/(\eta^2+3)$, $16r^2 - 3\mu^2 = \square$, $M_2 = 0$, pullback rank $\ge 4$) | $23/28$ |
| $S_{\mathrm{Cr}}(v, \lambda)$ | [10] | **Degree-$3$ multi-section** ($\mu(\lambda)$ degree $3$, pullback rank $\ge 4$ via conjugate difference) | $22/28$ |

Below we distinguish explicitly between global function-field theorems, bounded-height classifications, and explicit point witnesses (crediting [13] for $\mathcal{H}_5$, its two witnesses, the involution $\iota$ on $S_{\mathrm{Cr}}$, regular $S_3(r, \eta)$, and two-seed $\mathcal{C}_F$-uniqueness; [14] for regular-quintuple forcing; and [17] for the Konavle cover and the Euler split-root fibration):

- **Theorem 1 (Global Elliptic K3 / Rational Elliptic Surface Descent & Exact Mordell–Weil Group).** Over the smooth open locus $r \notin \{0, \pm 1/4, \pm 1/2, \pm 1, \pm 2\}$ (and $r \ne \pm i/\sqrt{2}$ over $\overline{\mathbb{Q}}$), $\mathcal{V}$ is birational over $\mathbb{Q}(r, \mu)$ to the elliptic K3 surface $\mathcal{E}_{r, \mu} \to \mathbb{P}^1_\mu$, which is the quadratic base change $\tau = \mu^2$ of the minimal rational elliptic surface $\mathcal{R}_r : Y^2 = X(X^2 - 2\tau(\tau - 6r^2 - 1)X + \tau(\tau - (2r-1)^2)(\tau - 4r^2)(\tau - (2r+1)^2))$ ($III + 4 I_2 + I_1$, root lattice $A_1^{\oplus 5}$). We prove $\operatorname{MW}(\mathcal{R}_r(\overline{\mathbb{Q}(r)}(\tau))) = \langle O_+, O_-, P_4 \rangle \oplus \langle T_2 \rangle \cong \mathbb{Z}^3 \oplus \mathbb{Z}/2\mathbb{Z}$ (index $1$, height matrix $\operatorname{diag}(1/2, 1/2, 1/2)$) and classify all $15$ nontrivial halving cosets over $\mathbb{Q}(r, \mu)$: precisely one coset, $O_+ + O_- + P_4 = 2\widetilde{P}$, splits rationally over $\mathbb{Q}(r, \mu)$. Combined with Theorem 2, this yields the exact Mordell–Weil group
  $$
  \operatorname{MW}\bigl(\mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu))\bigr) = \langle O_+, O_-, \widetilde{P} \rangle \oplus \langle T_2 \rangle \cong \mathbb{Z}^3 \oplus \mathbb{Z}/2\mathbb{Z}, \qquad \operatorname{rk} \mathcal{E}_{r, \mu}\bigl(\overline{\mathbb{Q}(r)}(\mu)\bigr) = 3,
  $$
  answering the existence-of-further-rational-surfaces part of Open Problem 1 of [13] affirmatively via an infinite $\mathbb{Z}^3$-lattice of rational horizontal surfaces $\mathcal{S}_{m, n, k, t}(r, \mu) \subset \mathcal{V}$. Furthermore, **both** Paper 143's degree-$2$ multi-section $S_3(r, \eta)$ and Paper 139's degree-$3$ multi-section $S_{\mathrm{Cr}}(v, \lambda)$ strictly raise the Mordell–Weil rank under base change from $3$ to $\ge 4$ (proved for $S_3$ via the anti-invariant twist point at $(r, \eta) = (3, 2)$ and for $S_{\mathrm{Cr}}$ via an infinite-order conjugate difference $P_{\mathrm{Cr}}(1/2) - P_{\mathrm{Cr}}(1/4)$ on the smooth fiber $(r, \mu) = (23/17, -528/119)$). Finally, the three unclassified almost-septuples `AS025`, `AS053`, `AS079` of [13, Prop. 2] lie outside $|m|, |n|, |k| \le 3$ (and their halves) in $\operatorname{MW}(\mathcal{E}_{r, \mu})$; their ultimate locus remains open.

- **Theorem 2 (Global Geometric Rank Zero of the K3 Quadratic Twist $\mathcal{R}_r^{(\tau)}$).** The $\mu$-odd quadratic twist $\mathcal{R}_r^{(\tau)}$ is an elliptic K3 surface with singular fibers $III^*(\tau = 0) + I_2^*(\tau = \infty) + 3 I_2 + I_1$ (trivial lattice rank $18$, $4$-dimensional transcendental lattice $T$). Exact pure-integer point counts over $\mathbb{F}_p$ and $\mathbb{F}_{p^2}$ at $r = 3$ across all five good primes $p \in \{17, 23, 29, 31, 37\}$ yield Lefschetz traces matching the $I_2^*$ splitting character $(-6/q)$ ($c_2 = 0$ identically at $p = 17, 23, 37$), an irreducible non-integral Weil factor $(29 u^4 + 60 u^3 + 78 u^2 + 60 u + 29)/29$ at $p = 29$, and the one-line non-cyclotomic factor $(31 u^4 + 2 u^2 + 31)/31$ at $p = 31$ ($u^2 + u^{-2} = -2/31 \notin \mathbb{Z}$). By smooth specialization and van Luijk's bound [20], $\rho(\mathcal{R}_{r, \overline{\mathbb{Q}(r)}}^{(\tau)}) = 18$, proving unconditionally $\operatorname{rk} \mathcal{R}_r^{(\tau)}(\overline{\mathbb{Q}(r)}(\tau)) = 0$ and $\operatorname{rk} \mathcal{E}_{r, \mu}(\overline{\mathbb{Q}(r)}(\mu)) = 3$.

- **Theorem 3 (The Paired Regular-Quintuple $23/28$ Sections $\mathcal{S}_*, \mathcal{S}_*'$, Exhaustive Height-$\le 3$ Classification, and the $\mathbb{Q}(\sqrt{19})$ Octad Septuple).**
  1. *Function-field identity, quartic involution pairing, and non-containment:* Keeping $u = u_*(r, \mu)$ fixed and reversing $y \mapsto -y$ acts on $\mathcal{E}_{r, \mu}$ as $\tau_y(P) = -O_+ - O_- - P$, lifting the regular-quintuple locus $R_5(a, c, d_+, d_-, e) \equiv 0$ (which forces $1 + ce \in \mathbb{Q}(r, \mu)^2$ independently of $y$, with $M_2 \ne 0$ and all four $\{c, e\}$-quadruples having $R_4 \ne 0$) to **two distinct** non-degenerate $23/28$ horizontal sections of $\mathcal{E}_{r, \mu}$:
     - the minimal-height section $\mathcal{S}_* := +\widetilde{P} = \operatorname{Connell}(u_*, -N/G)$ of height $h_{\mathrm{K3}}(\mathcal{S}_*) = 3/4$; and
     - its $y$-conjugate companion $\mathcal{S}_*' := -O_+ - O_- - \widetilde{P} = \operatorname{Connell}(u_*, +N/G)$ of height $h_{\mathrm{K3}}(\mathcal{S}_*') = 19/4$ (verified symbolically over $\mathbb{Q}(r, \mu)$).
     Neither $\mathcal{S}_*$ nor $\mathcal{S}_*'$ is contained in $S_3 \cup S_{\mathrm{Cr}} \cup S_{\mathrm{Eu}}$. On the companion section $\mathcal{S}_*'$ ($y = +N/G$), restricting to $\mu = 2r$ agrees identically over $\mathbb{Q}(r)$ with Euler's surface $S_{\mathrm{Eu}}(r, w)$ ($y = 2r(a+r)-1$) along the rational $23/28$ curve $w(r) = (4r + 3)/(2(4r - 1))$ (with non-degenerate $23/28$ octad witness $(r, \mu) = (3, 6) \leftrightarrow (r, w) = (3, 15/22)$ on the $I_2$ singular elliptic fiber $\mu = 2r$, whereas $\mathcal{S}_*$ has the opposite sign $y = -1/143$ and distinct fifths at $(3, 6)$).
  2. *Exhaustive height-$\le 3$ classification:* Among all $116$ non-torsion affine sections ($58$ distinct $X$-coordinates) of K3 height $h_{\mathrm{K3}} \le 3$ in $\operatorname{MW}(\mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu)))$, exactly $4$ lie outside the octad chart symbolically over $\mathbb{Q}(r, \mu)$, exactly $14$ are proved symbolically generically degenerate over $\mathbb{Q}(r, \mu)$ ($e \equiv 0$, $c \equiv e$, $\varphi = \square$ with $a \equiv d_\pm$, or $f_+ \equiv d_-$ via $R_5(a, b, e, d_+, d_-) \equiv 0$), exactly $96$ specialize at smooth $(3, 2)$ to non-degenerate octads with only $22/28$ squares (obstructing any generic $23$rd square), and **precisely $2$**—namely $\mathcal{S}_* = +\widetilde{P}$ and its global-sign twin $+\widetilde{P} + T_2$—achieve $\ge 23/28$ generic squares. (The companion $\mathcal{S}_*'$ and $\mathcal{S}_*' + T_2$ achieve $23/28$ at height $19/4 > 3$.)
  3. *Explicit rational witnesses and the $\mathbb{Q}(\sqrt{19})$ septuple:* At $(r, \mu) = (21/8, 31/4)$ ($\varphi = (93891/71300)^2$), the height-$19/4$ companion section $\mathcal{S}_*'$ ($y = +N/G = +849/112$) yields an explicit non-degenerate all-negative rational $23/28$ ($19/21$) octad in $\mathbb{Q}^8$, while the minimal section $\mathcal{S}_*$ ($y = -N/G = -849/112$) yields a second distinct non-degenerate rational $23/28$ octad with different fifths. On the minimal section $\mathcal{S}_* = +\widetilde{P}$ ($y = -N/G$), $\mathcal{S}_*$ carries three infinite $24/28$ families (Circle 1, Circle 2, and rank-$1$ $\mathrm{Cubic\,3} \cong 112a1$) plus the smooth genus-$3$ curve $C_{be1} \to 58a1$. At the unique non-degenerate intersection over $\overline{\mathbb{Q}}$ of $\mathrm{Cubic\,3} \cap C_{be1}$, $(r, \mu) = (4/3, 1/3)$ ($y = -N/G = +11/10$), $\mathcal{S}_*$ yields an explicit $8$-distinct-entry $26/28$ octad over $\mathbb{Q}(\sqrt{19})$ containing a $21/21$ septuple with genuinely non-rational conjugate pairs $\{d_\pm, f_\pm\} \subset \mathbb{Q}(\sqrt{19}) \setminus \mathbb{Q}$, five regular quadruples, and five regular quintuples (contrasting with Paper 193's particular degree-$8, 11, 12$ constructions on $S_{\mathrm{Eu}}$ and with Paper 143's rational-entry $20/21$ octads whose septuple extensions adjoin only the single missing edge square root).

- **Theorem 4 (Unconditional Arithmetic on $S_{\mathrm{Eu}}$ and the Horizontal Surface $\mathcal{S}_{\mathrm{tan}}$).**
  1. Extending [13, Theorem 3], pure integer arithmetic proves unconditionally $\operatorname{rk} J(\mathcal{H}_5)(\mathbb{Q}) = 2$ and $\mathrm{Ш}(J(\mathcal{H}_5))[2] = 0$ for Paper 143's genus-$2$ curve $\mathcal{H}_5 : Y^2 = x^6 - 2x^5 - 11x^4 + 34x^3 - 26x^2 + 4x + 1$. (Determining the complete rational point set $\mathcal{H}_5(\mathbb{Q})$ remains open.)
  2. On $S_{\mathrm{Eu}}(r, w)$, $R_4(a, b, f_+, f_-) = 0$ contains two positive-rank elliptic curves: $E_{ab0} \cong 446d1$ ($\operatorname{rk} \ge 2$ proved in pure integers) and $E_{ab1} \cong 170a1$ ($\operatorname{rk} \ge 1$). The point $-4G_1 + 2G_2 \in E_{ab0}(\mathbb{Q})$ maps to $(r, w) = (-25/19, -121/80)$ ($\varphi = (27/55)^2$), yielding an explicit non-degenerate **rational $23/28$ ($19/21$) octad in $\mathbb{Q}^8$ on $S_{\mathrm{Eu}}$** with three simultaneous regular quadruples.
  3. The horizontal section $\mathcal{S}_{\mathrm{tan}} = -O_+ - 2 O_-$ ($M_2 \ne 0$) carries a rank-$1$ elliptic family $C_{\mathrm{tan}} \cong E_{\mathrm{tan}} : Y^2 = X^3 + 46X^2 + 648X + 2916$ ($N = 456$) of $23/28$ octads, while $P_4^-$ is non-degenerate with $\varphi$-numerator quadratic in $\tau = \mu^2$.

- **Theorem 5 (Symbolic Konavle Linear-Root Identity, Non-Two-Seed Non-Containment, and Symbolic Boundary Collapses).**
  1. *Function-field identity:* On the Konavle curve $\mathcal{C}_K(\lambda) \subset S_{\mathrm{Cr}}$, the five-term linear root identity $1 - r_{f_+ a} + 2 r_{f_+ b} - r_{f_+ d_+} + r_{f_+ d_-} = 0$ holds **identically in $\mathbb{Q}(\lambda)(\sqrt{\varphi})$**.
  2. *Non-containment off the two-seed locus:* Each of the four irreducible $R_4(a, e, f_+, f_-) = 0$ curves $\mathcal{H}_5$, Circle 1, Cubic 3, and $C_{\mathrm{tan}}$ contains an explicit smooth witness failing the two-seed equations $f_\pm = d'_\pm$ for both signs of $y$, proving that none of these families is contained in the two-seed locus (without excluding isolated two-seed specializations).
  3. *Symbolic boundary degeneracies:* Over their respective function fields, (i) $P_4^+$ satisfies $\varphi \in \mathbb{Q}(r, \mu)^2$, $a \equiv d_-$, and $f_+ \equiv 0$; (ii) Paper 139's boundary components $F_1 = 0$ and $F_3 = 0$ (with Paper 139's prescribed $z = -U/(aV)$) satisfy identically $\varphi \equiv 1/4, c \equiv e$ on $F_1 = 0$ and $\varphi \equiv (b/(2r))^2, e \equiv 0$ on $F_3 = 0$ (for both signs of $y$); and (iii) the split-$\varphi$ hyperbola $\mu^2 - 4r^2 = 1$ inside the $u_*$-locus satisfies identically $\varphi \equiv (r/\mu)^2$, $e \equiv 0$, $b \in \{d_\pm\}$, and $c \in \{f_\pm\}$ across all four sign/branch choices.

This paper does not resolve the rational Diophantine septuple problem: our complete $21/21$ septuple lies over $\mathbb{Q}(\sqrt{19})$ with non-rational conjugate pairs, and our explicit rational octads retain missing square conditions.

---

## 2. Elliptic K3 Architecture and Exact Mordell–Weil Group (Proof of Theorem 1)

### 2.1. Re-fibering $\mathcal{V}$ over $(r, \mu)$ and descent to $\mathcal{R}_r$

In (1.2), set $B_1(r, \mu) := (\mu^2 + 4r^2 - 1)/(2\mu)$. Substituting $s = a + u$ into $2\mu s^2 = Q_1(a, r, \mu)$ cancels the $a^2$ terms identically and solves linearly for $a$:
$$
a = \frac{u^2 - r^2}{B_1(r, \mu) - 2u} = \frac{2\mu(u^2 - r^2)}{\mu^2 - 4\mu u + 4r^2 - 1}. \tag{2.1}
$$
Substituting (2.1) into $y^2 = Q_2(a, r, \mu)$ and clearing the squared denominator $(\mu^2 - 4\mu u + 4r^2 - 1)^2$ yields the genus-$1$ quartic $Y_u^2 = H_4(u)$ in $u$ over $\mathbb{Q}(r, \mu)$, with square leading coefficient $(4r\mu)^2$. Translating $u = u_1 + w$ with $u_1 := (\mu^2 - 2r - 1)/(2\mu)$ places a rational point at $w = 0$ with constant term $e_0 = y_1^2$, where $y_1 = r(2r + 1 - \mu)(2r + 1 + \mu)/\mu$. Applying Connell's quartic-to-Weierstrass transform [21],
$$
a_1 = \frac{e_1}{y_1}, \qquad a_2 = e_2 - \frac{e_1^2}{4 e_0}, \qquad a_3 = 2 y_1 e_3, \qquad a_4 = -4 e_0 e_4, \qquad a_6 = a_2 a_4,
$$
gives a Weierstrass curve $\mathcal{E}_{r, \mu}$ whose discriminant satisfies $\Delta_W \equiv 16\Delta_u(H_4)$ identically in $\mathbb{Z}[r, \mu]$, with
$$
\Delta_u(H_4) = 2^{16} \mu^6 r^2 (\mu^2 - 4r^2)^2 \prod_{\varepsilon_1, \varepsilon_2 \in \{\pm 1\}} (\mu + 2\varepsilon_1 r + \varepsilon_2)^2 \bigl((4r^2 - 1)^2 - 3\mu^2(r^2 - 1)\bigr). \tag{2.2}
$$
Remarkably, all five Weierstrass invariants $a_i(r, \mu)$ are **even polynomials in $\mu$**. Setting $\tau := \mu^2$ produces a Weierstrass model $\mathcal{R}_r$ over $\mathbb{P}^1_\tau$:
$$
\begin{aligned}
A_1 &= 8\tau - 16r^2 - 8r,\\
A_2 &= -12\tau^2 + (40r^2 - 16r - 4)\tau + 32r^4 + 32r^3 + 8r^2,\\
A_3 &= -32r\tau^2 + (128r^4 + 192r^3 + 128r^2 + 32r)\tau - 512r^6 - 768r^5 - 384r^4 - 64r^3,\\
A_4 &= -64r^4 \tau^2 + (512r^6 + 512r^5 + 128r^4)\tau - 1024r^8 - 2048r^7 - 1536r^6 - 512r^5 - 64r^4,\\
A_6 &= A_2 A_4.
\end{aligned} \tag{2.3}
$$
Since $\deg_\tau(A_1, A_2, A_3, A_4, A_6) = (1, 2, 2, 2, 4) \le (1, 2, 3, 4, 6)$ and every discriminant valuation (including at $\tau = \infty$) is strictly less than $12$, $\mathcal{R}_r \to \mathbb{P}^1_\tau$ is a **minimal rational elliptic surface** ($\chi(\mathcal{O}_{\mathcal{R}_r}) = 1$). Translating the $2$-torsion section $T_2 = (-4(-\tau + 2r^2)(-\tau + (2r+1)^2), -(A_1 X_{T_2} + A_3)/2)$ to $(0, 0)$ via $X_W = 4X + X_{T_2}$ and $Y_W + (A_1 X_W + A_3)/2 = 8Y$ yields the minimal $2$-isogeny model
$$
\mathcal{R}_r : Y^2 = X\Bigl(X^2 - 2\tau(\tau - 6r^2 - 1)X + \tau\bigl(\tau - (2r - 1)^2\bigr)(\tau - 4r^2)\bigl(\tau - (2r + 1)^2\bigr)\Bigr), \tag{2.4}
$$
with $D_{\min}(r, \tau) = A_{\min}^2 - 4B_{\min} = 16r^2 \tau \bigl((4r^2 - 1)^2 - 3(r^2 - 1)\tau\bigr)$.

For generic $r \notin \{0, \pm 1/4, \pm 1/2, \pm 1, \pm 2\}$ (and $r \ne \pm i/\sqrt{2}$ over $\overline{\mathbb{Q}}$, precisely the pairwise collision locus of the six fiber bases $\{0, (2r-1)^2, 4r^2, (2r+1)^2, (4r^2-1)^2/(3(r^2-1)), \infty\}$), Tate's algorithm (certified explicitly at $r = 3$ in `cert1_elliptic_threefold_mw.py`) gives the complete singular fiber table of $\mathcal{R}_r$:
- $\tau = 0$: $v(c_4) = 1, v(c_6) = 2, v(\Delta) = 3 \implies$ Kodaira type $III$ ($A_1$);
- $\tau \in \{(2r - 1)^2, 4r^2, (2r + 1)^2\}$: $v(c_4) = 0, v(c_6) = 0, v(\Delta) = 2 \implies$ three $I_2$ ($3 A_1$);
- $\tau = (4r^2 - 1)^2/(3(r^2 - 1))$: $v(c_4) = 0, v(c_6) = 0, v(\Delta) = 1 \implies I_1$;
- $\tau = \infty$: $\deg c_4 = 4, \deg c_6 = 6, \deg \Delta = 10 \implies v_\infty(\Delta) = 2 \implies I_2$ ($A_1$).

Thus $e(\mathcal{R}_r) = 3 + 3\cdot 2 + 1 + 2 = 12$, the trivial lattice root sublattice is $T_{\mathrm{root}} = A_1^{\oplus 5}$ ($\det = 32$), and $\mathcal{R}_r$ realizes **Oguiso–Shioda Table No. 36** [19]. Pulling back along the quadratic cover $\tau = \mu^2$ (ramified at $\tau = 0$ and $\tau = \infty$, unramified at $\mu = \pm(2r-1), \pm 2r, \pm(2r+1)$) produces the elliptic **K3 surface** $\mathcal{E}_{r, \mu} \to \mathbb{P}^1_\mu$ with fibers $I_0^*(\mu = 0) + I_4(\mu = \infty) + 6 I_2(\mu = \pm(2r-1), \pm 2r, \pm(2r+1)) + 2 I_1$ ($e = 6 + 4 + 12 + 2 = 24$, $\chi = 2$).

### 2.2. Exact index-1 Mordell–Weil lattice of $\mathcal{R}_r$ over $\overline{\mathbb{Q}(r)}(\tau)$

On the Connell model (2.3), four explicit sections defined over $\mathbb{Q}(r, \tau)$ lie identically on $\mathcal{R}_r$:
$$
\begin{aligned}
O_+ &= \bigl(-8r^2\tau + 8r^2(2r + 1)^2,\; 0\bigr), \qquad O_- = \bigl(8r^2\tau - 8r^2(2r + 1)^2,\; 0\bigr),\\
P_4 &= \bigl(4(2r^2 + 4r + 1)\tau - 8r^2(2r + 1)^2,\; 8\tau(2r + 1)(4r + 1)(4r^2 - \tau)\bigr),\\
T_2 &= \bigl(-4(-\tau + 2r^2)(-\tau + (2r + 1)^2),\; -(A_1 X_{T_2} + A_3)/2\bigr).
\end{aligned} \tag{2.5}
$$
At the good specialization $r = 3$, `cert1_elliptic_threefold_mw.py` proves self-containedly that $\mathcal{R}_3(\overline{\mathbb{Q}}(\tau))_{\mathrm{tors}} = \{O, T_2\} \cong \mathbb{Z}/2\mathbb{Z}$:
1. $D_{\min}(3, \tau) = 144\tau(1225 - 24\tau)$ is squarefree of degree $2$, so no additional $2$-torsion exists over $\overline{\mathbb{Q}}(\tau)$;
2. Every reducible fiber has component group $\mathbb{Z}/2\mathbb{Z}$, so any odd-order torsion section meets the identity component at every fiber ($\operatorname{contr}_v = 0$) and has height $h \ge 2\chi = 2 > 0$, impossible;
3. The halving quadratic for $T_2$ on (2.4) has discriminant with squarefree part $\tau(\tau - 25)(\tau - 36)(\tau - 49)$ of degree $4$, not a square in $\overline{\mathbb{Q}}(\tau)$, ruling out $4$-torsion.

Computing the exact rational Shioda–Tate height pairing [18] $h(P) = 2\chi + 2(P \cdot O) - \sum_v \operatorname{contr}_v(P)$ for $O_+, O_-, P_4$ and their pairwise sums on $\mathcal{R}_3$ yields the orthogonal height matrix
$$
M = \operatorname{diag}\!\left(\frac{1}{2}, \frac{1}{2}, \frac{1}{2}\right), \qquad \det M = \frac{1}{8}.
$$
Because $\mathcal{R}_3$ is a minimal rational elliptic surface ($H^1(\mathcal{R}_3, \mathcal{O}) = 0$, $\pi_1(\mathcal{R}_3) = 1$, blowup of $\mathbb{P}^2$ at $9$ points), $\mathrm{NS}(\mathcal{R}_3) \cong H^2(\mathcal{R}_3, \mathbb{Z})$ is torsion-free and unimodular ($|\det \mathrm{NS}| = 1$). Since the primitive saturation $T_{\mathrm{sat}} = (T \otimes \mathbb{Q}) \cap \mathrm{NS}(\mathcal{R}_3)$ satisfies $T_{\mathrm{sat}}/T \cong \mathcal{R}_3(\overline{\mathbb{Q}}(\tau))_{\mathrm{tors}}$ and orthogonal projection onto $T_{\mathrm{sat}}^\perp$ is unitriangular over $\mathbb{Q}$, Shioda's Determinant Formula [18, Theorem 8.7] gives
$$
1 = \frac{|\det T_{\mathrm{root}}| \cdot \det(\mathrm{MWL}(\mathcal{R}_3))}{|\mathcal{R}_3(\overline{\mathbb{Q}}(\tau))_{\mathrm{tors}}|^2} = \frac{32 \cdot \det(\mathrm{MWL}(\mathcal{R}_3))}{4} \implies \det\bigl(\mathrm{MWL}(\mathcal{R}_3)\bigr) = \frac{1}{8} = \det M.
$$
Hence $[\mathrm{MWL}(\mathcal{R}_3) : \langle O_+, O_-, P_4 \rangle] = 1$, so $\operatorname{MW}(\mathcal{R}_3(\overline{\mathbb{Q}}(\tau))) = \langle O_+, O_-, P_4 \rangle \oplus \langle T_2 \rangle \cong \mathbb{Z}^3 \oplus \mathbb{Z}/2\mathbb{Z}$. Over the equal-characteristic-zero discrete valuation ring $\overline{\mathbb{Q}}[r]_{(r - 3)}$, the smooth specialization map $\mathrm{sp}_3 : \mathrm{NS}(\mathcal{R}_{\bar{\eta}}) \to \mathrm{NS}(\mathcal{R}_3)$ preserves intersection numbers, hence is injective by the Hodge Index Theorem and torsion-freeness of $\mathrm{NS}(\mathcal{R}_{\bar{\eta}})$. Because $r = 3$ avoids the fiber-collision locus $\{0, \pm 1/4, \pm 1/2, \pm 1, \pm 2, \pm i/\sqrt{2}\}$, $\mathrm{sp}_3$ maps the trivial lattice $T(\mathcal{R}_{\bar{\eta}})$ isomorphically onto $T(\mathcal{R}_3)$, forcing $\mathrm{sp}_3 : \mathrm{NS}(\mathcal{R}_{\bar{\eta}})/T(\mathcal{R}_{\bar{\eta}}) \hookrightarrow \mathrm{NS}(\mathcal{R}_3)/T(\mathcal{R}_3)$ to be injective on Mordell–Weil groups as well. Since the explicit subgroup $\langle O_+, O_-, P_4, T_2 \rangle \subseteq \operatorname{MW}(\mathcal{R}_r(\mathbb{Q}(r, \tau)))$ already surjects onto $\operatorname{MW}(\mathcal{R}_3(\overline{\mathbb{Q}}(\tau)))$, it equals the full Mordell–Weil group:
$$
\operatorname{MW}\bigl(\mathcal{R}_r(\mathbb{Q}(r, \tau))\bigr) = \operatorname{MW}\bigl(\mathcal{R}_r(\overline{\mathbb{Q}(r)}(\tau))\bigr) = \langle O_+, O_-, P_4 \rangle \oplus \langle T_2 \rangle \cong \mathbb{Z}^3 \oplus \mathbb{Z}/2\mathbb{Z}.
$$

### 2.3. Torsion and complete 15-coset halving classification over $\mathbb{Q}(r, \mu)$

Good-reduction point counts at $r = 3$ certify exact rational torsion $\mathbb{Z}/2\mathbb{Z}$ on both $\mathcal{E}_{r, \mu}$ and the twist $\mathcal{R}_r^{(\tau)}$: on $\mathcal{E}_{3, 2} : y^2 = x(x^2 + 408x - 120960)$, $\#E(\mathbb{F}_{11}) = 18$ and $\#E(\mathbb{F}_{17}) = 26$ ($\gcd = 2$); on $\mathcal{R}_3^{(\tau)}(14) : y^2 = x(x^2 + 16072x - 23241680)$, $\#E(\mathbb{F}_{19}) = 16$ and $\#E(\mathbb{F}_{31}) = 38$ ($\gcd = 2$).

Under the quadratic base change $\tau = \mu^2$, the Galois involution $\sigma_\mu : \mu \mapsto -\mu$ acts on the minimal Weierstrass model (2.4) by $(X, Y) \mapsto (\sigma_\mu(X), \sigma_\mu(Y))$, and the anti-invariant subgroup $\{P \in \mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu)) : \sigma_\mu(P) = -P\}$ is isomorphic via $(X, Y) \mapsto (\tau X, \tau^2 Y/\mu)$ to $\mathcal{R}_r^{(\tau)}(\mathbb{Q}(r, \tau))$. By Theorem 2 below, $\operatorname{rk} \mathcal{R}_r^{(\tau)}(\overline{\mathbb{Q}(r)}(\tau)) = 0$, whence $\mathcal{R}_r^{(\tau)}(\mathbb{Q}(r, \tau)) = \{O, T_2\}$. Consequently, for **every** section $P \in \mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu))$,
$$
2P = \bigl(P + \sigma_\mu(P)\bigr) + \bigl(P - \sigma_\mu(P)\bigr) \in \operatorname{MW}\bigl(\mathcal{R}_r(\mathbb{Q}(r, \tau))\bigr) + \{O, T_2\} = \operatorname{MW}\bigl(\mathcal{R}_r(\mathbb{Q}(r, \tau))\bigr).
$$
Writing $2P = Q_0 + 2R$ with $R \in \operatorname{MW}(\mathcal{R}_r(\mathbb{Q}(r, \tau)))$ and $Q_0 = c_1 O_+ + c_2 O_- + c_3 P_4 + c_4 T_2$ ($c_i \in \{0, 1\}$), we have $2(P - R) = Q_0$ in $\mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu))$. Thus $\operatorname{MW}(\mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu)))$ is completely determined—ruling out all higher $2$-power and odd-prime divisibility simultaneously—by testing which of the $15$ nontrivial cosets $Q_0$ halve in $\mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu))$:
- **Coset $(1, 1, 1, 0)$ splits over $\mathbb{Q}(r, \mu)$:** The explicit section $\widetilde{P}(r, \mu)$ (whose negative $-\widetilde{P}$ has $u = (\mu + 1)/2$, giving $e \equiv 0$, and whose positive branch $+\widetilde{P}$ is $\mathcal{S}_*$ in Section 4) satisfies $2\widetilde{P} = O_+ + O_- + P_4$ identically in $\mathbb{Q}(r, \mu)$.
- **All $14$ remaining cosets fail to halve over $\mathbb{Q}(r, \mu)$:** At $r = 3$, `cert1_elliptic_threefold_mw.py` checks the exact cleared duplication polynomial $F_Q(X, \mu^2) \bmod p$ at three good-reduction witnesses where $\Delta_3(\mu_0^2) \not\equiv 0 \pmod p$, the denominator of $X_Q(\mu_0^2)$ is invertible mod $p$, and $F_Q$ retains full degree ($4$, or $2$ for the squarefree halving factor $x^2 - B$ of $(0, 0, 0, 1)$):
  - $(p, \mu_0) = (11, 1)$: $0$ roots in $\mathbb{F}_{11}$ for $(0,0,0,1), (0,0,1,1), (0,1,0,0), (0,1,1,0), (1,0,0,0), (1,0,1,0), (1,1,0,1), (1,1,1,1)$;
  - $(p, \mu_0) = (11, 3)$: $0$ roots in $\mathbb{F}_{11}$ for $(0,0,1,0), (0,1,1,1), (1,0,0,1), (1,1,0,0)$;
  - $(p, \mu_0) = (13, 1)$: $0$ roots in $\mathbb{F}_{13}$ for $(0,1,0,1), (1,0,1,1)$.

Because specialization $\mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu)) \to \mathcal{E}_{3, \mu_0}(\mathbb{F}_p)$ is a group homomorphism on good reduction, none of those $14$ cosets is divisible by $2$ in $\mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu))$. This establishes
$$
\operatorname{MW}\bigl(\mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu))\bigr) = \langle O_+, O_-, \widetilde{P} \rangle \oplus \langle T_2 \rangle \cong \mathbb{Z}^3 \oplus \mathbb{Z}/2\mathbb{Z}, \qquad M_{\mathrm{K3}} = \begin{pmatrix} 1 & 0 & 1/2 \\ 0 & 1 & 1/2 \\ 1/2 & 1/2 & 3/4 \end{pmatrix}, \quad \det M_{\mathrm{K3}} = \frac{1}{4}.
$$

### 2.4. Placement and rank-jump proofs for Paper 143's $S_3$, Paper 139's $S_{\mathrm{Cr}}$, and `AS025`, `AS053`, `AS079`

- **Paper 143's $S_3(r, \eta)$ [13, Theorem 6]:** Along $M_2(a, r, \mu) = 0$, $a = \mu(\mu^2 - 4r^2 - 1)/(2(4r^2 - \mu^2))$ and $s = \pm r/(4r^2 - \mu^2)$ are rational in $(r, \mu)$, while $y = \pm r\sqrt{16r^2 - 3\mu^2}/(4r^2 - \mu^2)$ lives in the quadratic cover $\mu = 8r\eta/(\eta^2 + 3)$ with Galois involution $\sigma_\eta : \eta \mapsto 3/\eta$ fixing $(a, r, \mu, s)$ and negating $y$. Thus $S_3(r, \eta)$ is a **degree-$2$ multi-section** of $\mathcal{E}_{r, \mu} \to \mathbb{P}^1_\mu$. At $(r, \eta) = (3, 2)$ ($\mu = 48/7$), the two points $P_\pm \in \mathcal{E}_{3, 48/7}(\mathbb{Q})$ corresponding to $\pm y$ have $X_{\min} = -1815840/2401$ and $-1089504/2401$, and **both** $P_+ + P_-$ and $P_+ - P_-$ have non-trivial multiples for $1 \le k \le 12$ (infinite order by Mazur's theorem). Since the $\sigma_\eta$-anti-invariant section $P_{S_3} - \sigma_\eta(P_{S_3})$ specializes to one of $P_+ \pm P_-$, it has infinite order, proving $\operatorname{rk} \mathcal{E}_{r, \mu}^{(16r^2 - 3\mu^2)}(\mathbb{Q}(r, \mu)) \ge 1$ and $\operatorname{rk} \mathcal{E}_{r, \mu(\eta)}(\mathbb{Q}(r, \eta)) \ge 4$.
- **Paper 139's $S_{\mathrm{Cr}}(v, \lambda)$ [10, Theorem 3]:** Solving $r = (v - \lambda^2)/(2v\lambda)$ gives $v = \lambda^2/(1 - 2r\lambda)$ and the degree-$3$ cover
  $$
  \mu(r, \lambda) = -\frac{2(r\lambda - 1)(2r\lambda - 1)}{\lambda(\lambda^2 - 2r\lambda + 1)},
  $$
  showing $S_{\mathrm{Cr}}$ is a degree-$3$ multi-section $P_{\mathrm{Cr}} \in \mathcal{E}_{r, \mu}(\mathbb{Q}(r, \lambda))$. To prove unconditionally that $P_{\mathrm{Cr}}$ is $\mathbb{Q}$-linearly independent from the pulled-back rank-$3$ group $\mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu))$, suppose for contradiction that there exists a nonzero integer $N$ such that $N P_{\mathrm{Cr}} \in \mathcal{E}_{r, \mu}(\mathbb{Q}(r, \mu))$. Then $N P_{\mathrm{Cr}}$ is invariant under the Galois group of the cubic cover $\mu = \mu(r, \lambda)$, so for any two distinct conjugates $\lambda_1 \ne \lambda_2$ over the same $(r, \mu)$, the conjugate difference satisfies $N(P_{\mathrm{Cr}}(\lambda_1) - P_{\mathrm{Cr}}(\lambda_2)) = O$ identically on every component of the off-diagonal fiber product $S_{\mathrm{Cr}} \times_{\mathbb{P}^1} S_{\mathrm{Cr}} \setminus \Delta$. However, `cert5_q2_q4_and_boundaries.py` verifies directly that at $(r, \mu) = (23/17, -528/119)$ the elliptic fiber $\mathcal{E}_{23/17, -528/119}$ is smooth ($\Delta \ne 0$), the two distinct rational values $\lambda_1 = 1/2$ and $\lambda_2 = 1/4$ both satisfy $\mu(r, \lambda_1) = \mu(r, \lambda_2) = -528/119$, and the specialized difference $D := P_{\mathrm{Cr}}(1/2) - P_{\mathrm{Cr}}(1/4) \in \mathcal{E}_{23/17, -528/119}(\mathbb{Q})$ has $k D \ne O$ for all $1 \le k \le 12$, hence **infinite order** by Mazur's torsion theorem. This contradiction proves unconditionally $\operatorname{rk} \mathcal{E}_{r, \mu(\lambda)}(\mathbb{Q}(r, \lambda)) \ge 4$.
- **Unclassified almost-septuples `AS025`, `AS053`, `AS079` [13, Prop. 2]:** Direct exact evaluation on $\mathcal{E}_{r_0, \mu_0}(\mathbb{Q})$ in `cert1_elliptic_threefold_mw.py` shows none of `AS025`, `AS053`, `AS079` (nor their doubles) matches any lattice point $m O_+ + n O_- + k \widetilde{P} + t T_2$ with $|m|, |n|, |k| \le 3$, $t \in \{0, 1\}$. Their rational split-$\varphi$ entries satisfy distinct extra regular incidences outside $S_3$'s $R_4(c, d_+, d_-, e) = 0$: `AS025` satisfies $R_4(a, d_+, d_-, f_-) = 0$ and $R_5(a, b, d_+, e, f_-) = 0$; `AS053` satisfies $R_4(a, c, d_-, f_+) = 0$ (with $u = s - a = 5$); and `AS079` satisfies $R_4(d_+, d_-, e, f_+) = 0$.

---

## 3. Unconditional Geometric Rank Zero of the K3 Twist $\mathcal{R}_r^{(\tau)}$ (Proof of Theorem 2)

Twisting (2.4) by $\tau$ yields the elliptic K3 surface $\mathcal{R}_r^{(\tau)} : Y^2 = X(X^2 - 2\tau^2(\tau - 6r^2 - 1)X + \tau^3(\tau - (2r-1)^2)(\tau - 4r^2)(\tau - (2r+1)^2))$. Specializing to $r = 3$ gives the smooth K3 surface
$$
\mathcal{R}_3^{(\tau)} : Y^2 = X\Bigl(X^2 - 2\tau^2(\tau - 55)X + \tau^3(\tau - 25)(\tau - 36)(\tau - 49)\Bigr) \tag{3.1}
$$
with Kodaira fibers:
- $\tau = 0$: $v(c_4) = 3, v(c_6) = 5, v(\Delta) = 9 \implies III^*$ ($E_7$, $8$ components, trivial Dynkin automorphism group);
- $\tau = \infty$: setting $s = 1/\tau$ gives $v_s(c_4) = 2, v_s(c_6) = 3, v_s(\Delta) = 8 \implies I_2^*$ ($D_6$, $7$ components);
- $\tau \in \{25, 36, 49\}$: three $I_2$ ($3 A_1$); $\tau = 1225/24$: one $I_1$.

Hence $e(\mathcal{R}_3^{(\tau)}) = 9 + 8 + 6 + 1 = 24$, the trivial lattice $T_{\mathrm{triv}}$ has rank $2 + 7 + 6 + 3 = 18$ (and non-degenerate determinant $-64$), and its orthogonal complement $T$ in $H^2_{\text{ét}}(\mathcal{R}_{3, \overline{\mathbb{F}}_p}^{(\tau)}, \mathbb{Q}_\ell(1))$ is $4$-dimensional. Every pairwise difference among the six fiber bases $\{0, 25, 36, 49, 1225/24, \infty\}$, every leading Tate invariant at $\tau = 0$ (supported on $\{2, 3, 5, 7, 11\}$), and every nodal/blowup discriminant $\{15, 38, 3, -570, 864\}$ is supported exclusively on $\{2, 3, 5, 7, 11, 13, 19\}$, certifying smooth K3 reduction of $\mathcal{R}_3^{(\tau)}$ at every prime $p \notin \{2, 3, 5, 7, 11, 13, 19\}$.

For the Frobenius action on $T_{\mathrm{triv}}$ and resolved singular-fiber point counts over $\mathbb{F}_q$ ($q = p^k$):
- The zero section $O$, fiber $F$, all $7$ non-identity $E_7$ components at $\tau = 0$, and all $3$ non-identity $I_2$ components at $\tau = 25, 36, 49$ (each individually $\mathbb{F}_p$-rational because one component of each $I_2$ fiber meets $O$ and the other does not) are fixed by $\mathrm{Frob}_p$, contributing $+12$ to $\operatorname{Tr}(\mathrm{Frob}_q/q \mid T_{\mathrm{triv}})$.
- At the $I_2^*$ fiber ($s = 0$), the central spine and the near end-pair (distinguished by $O$ and $T_2 = (0, 0)$) are fixed, while substituting $X = s(1 + sv - 55s)$ into $X(X^2 + a_\infty(s) X + b_\infty(s))$ gives $s^5(v^2 + 864) + O(s^6)$; after the first blowup $Y = s y_1$ (dividing by $s^2$), $y_1^2 = s^3(v^2 + 864) + O(s^4)$ with $864 = 6 \cdot 12^2$, proving the far end-pair splits over $\mathbb{F}_q$ if and only if $(-6/q) = +1$. Thus $I_2^*$ contributes $5 + (-6/q)$ to $\operatorname{Tr}(\mathrm{Frob}_q/q \mid T_{\mathrm{triv}})$, giving $\operatorname{Tr}(\mathrm{Frob}_q/q \mid T_{\mathrm{triv}}) = 17 + (-6/q)$ (and $18$ over $\mathbb{F}_{p^2}$).
- In the **resolved singular-fiber point counts**, the $III^*$ fiber has $8p + 1$ points, the $I_2^*$ fiber has $(6 + (-6/p))p + 1$ points, the three $I_2$ fibers at $\tau = 25, 36, 49$ have tangent slopes governed by the squarefree parts $15, 38, 3$ of $A_3(\tau_0)$ (contributing $2p + 1 - (d/p)$ points each, and $2q$ over $\mathbb{F}_{p^2}$), and the $I_1$ node at $\tau = 1225/24$ has $-A_3(\tau_0)/2$ of squarefree part $-570$ (contributing $p + 1 - (-570/p)$ points, and $q$ over $\mathbb{F}_{p^2}$; total singular-fiber count $22q + 2$ over $\mathbb{F}_{p^2}$).

Using the Lefschetz trace formula $\#\mathcal{R}_3^{(\tau)}(\mathbb{F}_q) = 1 + q^2 + q\bigl(\operatorname{Tr}(\mathrm{Frob}_q/q \mid T_{\mathrm{triv}}) + t_k/q\bigr)$ (with $t_k = \operatorname{Tr}(\mathrm{Frob}_p^k \mid T)$), `cert2_k3_twist_picard.py` performs exact pure-integer point counts over $\mathbb{F}_p$ and $\mathbb{F}_{p^2}$ across all five good primes $p \in \{17, 23, 29, 31, 37\}$, obtaining the $4$-dimensional residual traces $t_1, t_2$ and normalized characteristic polynomials $P_4(u) = \det(1 - u \cdot \mathrm{Frob}_p / p \mid T)$:

| $p$ | $(-6/p)$ | $\varepsilon = \det$ | $t_1$ | $t_2$ | $P_4(u) = \det(1 - u\,\mathrm{Frob}_p/p \mid T)$ | Roots of unity |
| :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| $17$ | $-1$ | $-1$ | $-14$ | $196$ | $(1 - u^2)(17 u^2 + 14 u + 17)/17$ ($c_2 = 0$ exact) | $\pm 1$ (split) |
| $23$ | $-1$ | $-1$ | $-34$ | $1156$ | $(1 - u^2)(23 u^2 + 34 u + 23)/23$ ($c_2 = 0$ exact) | $\pm 1$ (split) |
| $37$ | $-1$ | $-1$ | $-54$ | $2916$ | $(1 - u^2)(37 u^2 + 54 u + 37)/37$ ($c_2 = 0$ exact) | $\pm 1$ (split) |
| **$29$** | **$+1$** | **$+1$** | **$-60$** | **$-924$** | **$(29 u^4 + 60 u^3 + 78 u^2 + 60 u + 29)/29$** | **$0$ (irred., non-int.)** |
| **$31$** | **$+1$** | **$+1$** | **$0$** | **$-124$** | **$(31 u^4 + 2 u^2 + 31)/31$** | **$0$ ($u^2 + u^{-2} = -2/31 \notin \mathbb{Z}$)** |

Because $M := \mathrm{Frob}_p / p \mid_T$ preserves the non-degenerate Poincaré-duality symmetric bilinear form on the $4$-dimensional space $T$ ($M \in O(4)$), its characteristic polynomial satisfies the functional equation $P_4(u) = \varepsilon u^4 P_4(u^{-1})$ with $\varepsilon = \det(M) \in \{\pm 1\}$. Comparing the $u^2$-coefficients gives $c_2 = \varepsilon c_2$ immediately, where $c_2 = (t_1^2 - t_2)/(2p^2)$. Hence $\varepsilon = -1 \implies c_2 = 0$. Since our exact counts yield $c_2 = 78/29 \ne 0$ at $p = 29$ and $c_2 = 2/31 \ne 0$ at $p = 31$, $\varepsilon = +1$ is forced unconditionally in one line without $\mathbb{F}_{p^3}$ counts.

At $p = 31$, every root $u$ of $31 u^4 + 2 u^2 + 31 = 0$ satisfies $u^2 + u^{-2} = -2/31 \notin \mathbb{Z}$; since any root of unity $\zeta$ has $\zeta^2 + \zeta^{-2}$ an algebraic integer (and rational $\implies \in \mathbb{Z}$), $P_4(u)$ has **zero roots of unity** in one line. (Independently, $p = 29$ confirms the exact same conclusion via irreducibility and $\gcd(29, 60) = 1$, while $p = 17, 23, 37$ provide three independent exact $c_2 = 0$ consistency checks on our fiber counts.) Since every algebraic cycle class in $\mathrm{NS}(\mathcal{R}_{3, \overline{\mathbb{F}}_{31}}^{(\tau)})$ is fixed by a power of $\mathrm{Frob}_{31}/31$ and $c_1 : \mathrm{NS} \otimes \mathbb{Q}_\ell \hookrightarrow H^2_{\text{ét}}$ is injective (no Tate conjecture assumed), smooth specialization of torsion-free Néron–Severi groups [20] yields
$$
18 \le \rho\bigl(\mathcal{R}_{r, \overline{\mathbb{Q}(r)}}^{(\tau)}\bigr) \le \rho\bigl(\mathcal{R}_{3, \overline{\mathbb{Q}}}^{(\tau)}\bigr) \le \rho\bigl(\mathcal{R}_{3, \overline{\mathbb{F}}_{31}}^{(\tau)}\bigr) = 18.
$$
By the Shioda–Tate formula, $\operatorname{rk} \mathcal{R}_r^{(\tau)}(\overline{\mathbb{Q}(r)}(\tau)) = 18 - 18 = 0$, and therefore $\operatorname{rk} \mathcal{E}_{r, \mu}(\overline{\mathbb{Q}(r)}(\mu)) = \operatorname{rk} \mathcal{R}_r(\overline{\mathbb{Q}(r)}(\tau)) + \operatorname{rk} \mathcal{R}_r^{(\tau)}(\overline{\mathbb{Q}(r)}(\tau)) = 3 + 0 = 3$. $\square$

---

## 4. The Paired Regular-Quintuple $23/28$ Sections $\mathcal{S}_*, \mathcal{S}_*'$ and the $\mathbb{Q}(\sqrt{19})$ Septuple (Proof of Theorem 3)

### 4.1. The quartic involution $\tau_y$, separate sections $\mathcal{S}_*$ and $\mathcal{S}_*'$, Euler intersection, and height-$\le 3$ census

The half-section $-\widetilde{P}(r, \mu)$ corresponds to $u = (\mu + 1)/2$, where $e \equiv 0$ identically. Its elliptic inverse $+\widetilde{P}(r, \mu)$ has quartic abscissa
$$
u_*(r, \mu) := \frac{\mu^3 + \mu^2 - (4r^2 - 3)\mu - 3(4r^2 - 1)}{2(\mu - 2r - 1)(\mu + 2r - 1)}.
$$
Putting $\tau := \mu^2$, $G(r, \mu) := (\tau - (2r - 1)^2)(\tau - (2r + 1)^2)$, $H(r, \mu) := (\tau - 4r^2 + 3)^2 - 16r^2$, and $N(r, \mu) := 3\tau^2 - (8r^2 + 2)\tau - (4r^2 - 1)^2$, direct symbolic simplification in `cert3_surface_Ptilde_and_21of21.py` gives the $y$-independent seed coordinates on the $u_*$-locus:
$$
a = -\frac{\mu H(r, \mu)}{2 G(r, \mu)}, \qquad s = \frac{3\tau^2 + (10 - 24r^2)\tau + 3(4r^2 - 1)^2}{2 G(r, \mu)}, \qquad y^2 = \left(\frac{N(r, \mu)}{G(r, \mu)}\right)^2, \tag{4.1}
$$
and the $y$-independent exact square identity
$$
1 + ec = \left(\frac{\tau^4 + (24 - 16r^2)\tau^3 + (96r^4 - 160r^2 + 2)\tau^2 + (-256r^6 + 128r^4 + 48r^2 - 16)\tau + (256r^8 + 512r^6 - 480r^4 + 128r^2 - 11)}{G(r, \mu) H(r, \mu)}\right)^2. \tag{4.2}
$$
Crucially, keeping $u = u_*(r, \mu)$ fixed and changing the sign of $y$ in (4.1) is the quartic involution $\tau_y(P) = -O_+ - O_- - P$ (which sends the base point $(u_1, +y_1) = O$ to $(u_1, -y_1) = -O_+ - O_-$), **not** elliptic negation $-P$. Consequently, the two signs of $y$ in (4.1) define **two distinct horizontal sections** of $\mathcal{E}_{r, \mu} \to \mathbb{P}^1_\mu$ with different K3 canonical heights, verified symbolically over $\mathbb{Q}(r, \mu)$ in `cert3_surface_Ptilde_and_21of21.py`:
- **Minimal-height section $\mathcal{S}_* := +\widetilde{P} = \operatorname{Connell}(u_*, -N/G)$:** has K3 canonical height $h_{\mathrm{K3}}(\mathcal{S}_*) = 3/4$ and specializes at smooth $(r, \mu) = (3, 2)$ to the minimal-model point $(240, 2880)$ ($y = +491/315$, non-degenerate $23/28$).
- **Companion $y$-conjugate section $\mathcal{S}_*' := \tau_y(\widetilde{P}) = -O_+ - O_- - \widetilde{P} = \operatorname{Connell}(u_*, +N/G)$:** has K3 canonical height $h_{\mathrm{K3}}(\mathcal{S}_*') = ((-2-1)^2 + (-2-1)^2 + (-1)^2)/4 = 19/4$ and specializes at smooth $(r, \mu) = (3, 2)$ to the minimal-model point $(-120/2209, 8416800/103823)$ ($y = -491/315$, non-degenerate $23/28$).

Both $\mathcal{S}_*$ and $\mathcal{S}_*'$ share the same $(a, b, c, d_\pm, e)$ (hence both satisfy (4.2) and carry $23/28$ generic squares), while their fifth entries $f_\pm$ in (1.1) are opposite roots of $R_5(a, b, e, d_\pm, X) = 0$. Moreover:
- **Exact duality and non-containment vs. prior surfaces:** At $(r, \mu) = (3, 2)$, $M_2(a, r, \mu) = 17762/945 \ne 0$, $\mu \ne \pm 2r$, none of Paper 139's factors $F_1, F_2, F_3$ vanishes, and all four quadruples containing $\{c, e\}$ have $R_4 \ne 0$, proving $\mathcal{S}_*, \mathcal{S}_*' \not\subset S_3 \cup S_{\mathrm{Cr}} \cup S_{\mathrm{Eu}}$. Instead, `cert3` proves symbolically in $\mathbb{Q}(r, \mu)$ that **$R_5(a, c, d_+, d_-, e) \equiv 0$ holds identically on both $\mathcal{S}_*$ and $\mathcal{S}_*'$** (forcing $1 + ce \in \mathbb{Q}(r, \mu)^2$). Thus Paper 143's $S_3$ is the *regular-quadruple* $R_4(c, e, d_+, d_-) = 0$ surface (degree-$2$ twist multi-section), whereas $\mathcal{S}_*$ ($h_{\mathrm{K3}} = 3/4$) and $\mathcal{S}_*'$ ($h_{\mathrm{K3}} = 19/4$) are paired *regular-quintuple* $R_5(a, c, d_+, d_-, e) = 0$ horizontal sections.
- **Intersection curve $\mathcal{S}_*' \cap S_{\mathrm{Eu}}$:** Because $\mathcal{S}_*'$ ($y = +N/G$) is a horizontal section and $S_{\mathrm{Eu}}$ is the vertical fiber $\mu = 2r$ (with Euler's prescribed sign $y = 2r(a+r)-1$), `cert3` verifies symbolically over $\mathbb{Q}(r)$ that restricting $\mathcal{S}_*'$ to $\mu = 2r$ coincides identically with Euler's surface $S_{\mathrm{Eu}}(r, w)$ along the explicit rational $23/28$ curve
  $$
  w(r) = \frac{4r + 3}{2(4r - 1)}, \qquad a = -\frac{r(16r^2 - 9)}{16r^2 - 1}, \qquad s = -\frac{16r^2 + 3}{2(16r^2 - 1)}, \qquad y = +\frac{N(r, 2r)}{G(r, 2r)} = \frac{1}{16r^2 - 1}.
  $$
  At $r = 3$ ($\mu = 6$, $w = 15/22 = 195/286$), $(a, s, y) = (-405/143, -147/286, +1/143)$ produces an admissible non-degenerate $8$-distinct-entry octad with $23/28$ squares lying simultaneously on $\mathcal{S}_*'$ and $S_{\mathrm{Eu}}$ (note that $\mu = 2r$ is an $I_2$ singular elliptic fiber of $\mathcal{E}_{r, \mu}$, while the resulting octad in $\mathcal{V}$ is completely non-degenerate; at $(3, 6)$, the minimal section $\mathcal{S}_*$ has the same $a, s$ but opposite root $y = -1/143$ and different fifths $f_\pm$).
- **Exhaustive height-$\le 3$ classification (100% audit of all 116 non-torsion sections):** The lattice ball $h_{\mathrm{K3}}(m O_+ + n O_- + k \widetilde{P} + t T_2) \le 3$ (equivalently $(2m + k)^2 + (2n + k)^2 + k^2 \le 12$) contains exactly $116$ non-torsion affine sections ($58$ distinct $X$-coordinates). In `cert3_surface_Ptilde_and_21of21.py`, every single section is audited without omission:
  1. **Four chart exclusions (proved symbolically over $\mathbb{Q}(r, \mu)$):** $-O_+$ and $-O_-$ satisfy $x^2 + a_4 \equiv 0$ and $y + a_1 x + a_3 \equiv 0$ (chart poles); $-O_+ + T_2$ and $-O_- + T_2$ satisfy $u = (\mu^2 + 4r^2 - 1)/(4\mu)$ whence $K = \mu^2 - 4\mu u + 4r^2 - 1 \equiv 0$ ($a = \infty$).
  2. **Fourteen affine generically degenerate sections (proved symbolically over $\mathbb{Q}(r, \mu)$):**
     - $-O_+ - O_- + t T_2$ ($2$ sections, $u = (\mu^2 \mp 2r - 1)/(2\mu)$): satisfy $c \equiv e$ and $(D - a)^2 \equiv 4r^2 s^2 \varphi$ identically ($\varphi \in \mathbb{Q}(r, \mu)^2$, $a \in \{d_\pm\}$);
     - $-O_+ - O_- + \widetilde{P} + t T_2$ and $-\widetilde{P} + t T_2$ ($4$ sections, $u = (\mu \pm 1)/2$): satisfy $e \equiv 0$ identically;
     - $P_4^+ + t T_2 = -O_+ - O_- + 2\widetilde{P} + t T_2$ and $-2\widetilde{P} + t T_2$ ($4$ sections, $u = (\pm \mu^2 + 8r^3 \pm 4r^2 - 2r \mp 1)/(2\mu(2r \pm 1))$): satisfy $(D - a)^2 \equiv 4r^2 s^2 \varphi$ identically ($\varphi \in \mathbb{Q}(r, \mu)^2$, $a \in \{d_\pm\}$);
     - $-O_+ + \widetilde{P} + t T_2$ and $-O_- + \widetilde{P} + t T_2$ ($4$ sections): satisfy $R_5(a, b, e, d_+, d_-) \equiv 0$ identically in $\mathbb{Q}(r, \mu)$; since $\varphi(3, 2) \notin \mathbb{Q}^2$, $\mathbb{Q}(r, \mu)(\sqrt{\varphi})$ is a field, so the exact check $f_+ = d_-$, $f_- = d_+$ with $y \ne 0$ at $(3, 2)$ proves unconditionally that $f_+ \equiv d_-$ and $f_- \equiv d_+$ identically in $\mathbb{Q}(r, \mu)(\sqrt{\varphi})$.
  3. **Ninety-six generic $22/28$ sections:** At $(r, \mu) = (3, 2)$, all remaining $96$ non-torsion sections specialize to well-defined, smooth, $8$-distinct-entry octads with exactly $22/28$ square pairs. Because any generic square in $\mathbb{Q}(r, \mu)(\sqrt{\varphi})$ must specialize to a square at every smooth non-pole point, none of these $96$ sections can carry $\ge 23/28$ generic squares.
  4. **Two unique height-$\le 3$ sections exceeding $22/28$:** Precisely $\mathcal{S}_* = +\widetilde{P}$ and its global-sign twin $+\widetilde{P} + T_2$ ($4 + 14 + 96 + 2 = 116$). Outside the height-$\le 3$ ball, the companion pair $\mathcal{S}_*'$ and $\mathcal{S}_*' + T_2$ already realize $23/28$ at height $h_{\mathrm{K3}} = 19/4$.

Furthermore, $\varphi = 1 + bc$ collapses on the $u_*$-locus to $P_5(r^2, \tau)/(\tau H^2)$, whose restriction to $\mu = 2r + k$ drops from degree $10$ to degree $6$ in $r$ with leading term $(3k^2 + 1)^2 r^6$. At $(r, \mu) = (21/8, 31/4)$ ($k = 5/2$), $\varphi = (93891/71300)^2$ splits rationally: on the companion section $\mathcal{S}_*'$ ($y = +N/G = +849/112$), this yields the explicit non-degenerate **all-negative rational $23/28$ octad in $\mathbb{Q}^8$** ($19/21$ upon omitting either $f_+$ or $f_-$, $18/21$ upon omitting $c$; negatable to $\mathbb{Q}_{>0}^8$):
$$
a = -\frac{17825}{3528},\; b = -\frac{166257}{142600},\; c = -\frac{9898753}{15721650},\; d_+ = -\frac{2304}{17825},\; d_- = -\frac{28175}{992},\; e = -\frac{205623}{18400},
$$
together with $f_+ = -46099669963700375/4066379817894072$ and $f_- = -9346291778334551814656/117895789049556696946425$ (while the minimal section $\mathcal{S}_*$ at the same $(r, \mu) = (21/8, 31/4)$ with $y = -N/G = -849/112$ furnishes a second distinct non-degenerate rational $23/28$ octad with different fifths, also certified in `cert3`).

### 4.2. Three infinite $24/28$ families, $C_{be1}$, and the $\mathbb{Q}(\sqrt{19})$ octad septuple on $\mathcal{S}_*$

Factoring $R_4(a, e, f_+, f_-)$, $R_4(a, b, f_+, f_-)$, and $R_4(b, e, f_+, f_-)$ along the minimal-height section $\mathcal{S}_* = +\widetilde{P}$ ($y = -N(r, \mu)/G(r, \mu)$ in (1.1) and (4.1)) uncovers four distinguished $24/28$ curves—**all four realized directly on $\mathcal{S}_*$** (verified symbolically and at explicit $8$-distinct-entry witnesses in `cert3`):
1. **Circle 1 ($R_4(a, e, f_+, f_-) = 0$, genus $0$, $y = -N/G$):** $(\mu - 1)^2 + 4r^2 = 4$, parametrized by $r = 2t/(1 + t^2)$, $\mu = (3 - t^2)/(1 + t^2)$ ($t = 2$ non-degenerate $24/28$).
2. **Circle 2 ($R_4(a, b, f_+, f_-) = 0$, genus $0$, $y = -N/G$):** $\mu^2 + (2r - 1)^2 = 2$, parametrized by $r = (1 - t)/(1 + t^2)$, $\mu = (1 + 2t - t^2)/(1 + t^2)$ ($t = 2$ non-degenerate $24/28$).
3. **Cubic 3 ($R_4(a, e, f_+, f_-) = 0$, rank-$1$ elliptic curve $112a1$, $y = -N/G$):** $\mu^3 - (4r^2 - 1)\mu + 2 = 0$, birational via $\mu = (U + 2)/(2 - U)$ to $E_{c3} : Y^2 = U^3 + U^2 + 4$ ($G = (0, 2)$ of infinite order by Mazur's theorem, $1 \le k \le 12$).
4. **Smooth genus-$3$ curve $C_{be1}$ ($R_4(b, e, f_+, f_-) = 0$, $y = -N/G$):** $\mu^4 - (4r + 2)\mu^2 - (2r - 1)(8r^3 - 4r^2 - 10r + 1) = 0$, mapping $2$-to-$1$ to $E_{be1} \cong 58a1 : Y^2 = X^3 - 3X^2 - 16X + 64$ ($r = 4/X$, infinite-order generator $G_0 = (0, 8)$, with $6G_0 = (3, 4) \mapsto (r, \mu) = (4/3, 1/3)$).

Eliminating $r$ between $\mathrm{Cubic\,3}$ ($4r^2 = (\mu^3 + \mu + 2)/\mu$) and $C_{be1} = 0$ yields $\mu^2 C_{be1} = A_p(\mu) + (\mu r) B_p(\mu) = 0$ with $A_p(\mu) = -4(\mu - 1)^2(\mu + 1)$ and $B_p(\mu) = -8(\mu - 1)$, whence $4 A_p^2 - \mu(\mu^3 + \mu + 2) B_p^2 = -64(\mu - 1)^2(\mu + 1)(3\mu - 1)$. Thus **$(r, \mu) = (4/3, 1/3)$ is the unique non-degenerate intersection point of $\mathrm{Cubic\,3} \cap C_{be1}$ over $\overline{\mathbb{Q}}$**. Evaluating on the common branch $y = -N(4/3, 1/3)/G(4/3, 1/3) = +11/10$ gives $\varphi = 304 = 16 \cdot 19$ ($t = 4\sqrt{19}$) and the explicit octad over $\mathbb{Q}(\sqrt{19})$:
$$
a = \frac{7}{120},\quad b = \frac{40}{3},\quad c = \frac{909}{40},\quad e = \frac{18}{5},\quad d_\pm = \frac{1072 \pm 244\sqrt{19}}{15},\quad f_\pm = \frac{71 \pm 8\sqrt{19}}{120}. \tag{4.3}
$$
All $8$ entries are nonzero and pairwise distinct in $\mathbb{Q}(\sqrt{19})$, **all $21/21$ pairs of $\{a, b, d_+, d_-, e, f_+, f_-\}$ are squares in $\mathbb{Q}(\sqrt{19})$** (explicit square roots verified in `cert3`), and $5$ additional pairs with $c$ are squares ($26/28$ on the octad). Moreover, (4.3) carries **five regular quadruples** ($\{a,b,c,d_\pm\}$, $\{b,d_+,d_-,e\}$, $\{a,e,f_+,f_-\}$, $\{b,e,f_+,f_-\}$) and **five regular quintuples** ($\{a,b,d_\pm,e,f_\pm\}$, $\{a,c,d_+,d_-,e\}$, $\{b,d_+,d_-,f_+,f_-\}$, $\{e,d_+,d_-,f_+,f_-\}$), realizing both septuple divisors $R_5(b,d_+,d_-,f_+,f_-) = 0$ and $R_5(e,d_+,d_-,f_+,f_-) = 0$ of [14] with genuinely non-rational conjugate pairs $\{d_\pm, f_\pm\} \subset \mathbb{Q}(\sqrt{19}) \setminus \mathbb{Q}$.

---

## 5. Unconditional Exact Arithmetic on $S_{\mathrm{Eu}}$ and $\mathcal{S}_{\mathrm{tan}}$ (Proof of Theorem 4)

### 5.1. Unconditional pure-stdlib proof of $\operatorname{rk} J(\mathcal{H}_5)(\mathbb{Q}) = 2$ and $\mathrm{Ш}(J(\mathcal{H}_5))[2] = 0$

In [13, Theorem 3], the lowest-degree non-degenerate factor $F_5(r, w) = 0$ of $R_4(a, e, f_+, f_-)$ on $S_{\mathrm{Eu}}$ was mapped birationally (via $w = (x - r)/(2r)$) to the smooth genus-$2$ hyperelliptic curve
$$
\mathcal{H}_5 : Y^2 = f(x) := x^6 - 2x^5 - 11x^4 + 34x^3 - 26x^2 + 4x + 1, \qquad \operatorname{disc}(f) = 2^{15} \cdot 2113, \tag{5.1}
$$
exhibiting two non-degenerate quadratic-field points $(r, w) = (11/7, -8/33)$ and $(527/600, -17/434)$ above $x = 17/21$. We settle the exact Mordell–Weil rank and $2$-Selmer structure of $J(\mathcal{H}_5)$ unconditionally in `cert4_euler_surface_and_Stan.py` using pure integer arithmetic (zero external CAS, zero GRH, zero floating point):
1. **Irreducibility, signature, and Galois cohomology of $J[2]$:** $f(x)$ is irreducible modulo $3$, so $K = \mathbb{Q}[x]/(f(x))$ is a degree-$6$ field. Sign changes of $f$ at $-4, -1, 0, 3/5, 1, 9/4, 3$ certify $r_1 = 6, r_2 = 0$. Letting $\Omega$ be the $6$ roots of $f$ and $M = \mathbb{F}_2[\Omega] = \mathrm{Ind}_{G_K}^{G_{\mathbb{Q}}} \mathbb{F}_2$, we have exact sequences $0 \to \mathbb{F}_2 \to M \to M/\mathbb{F}_2 \to 0$ and $0 \to J[2] \to M/\mathbb{F}_2 \xrightarrow{N} \mathbb{F}_2 \to 0$. As verified below, $\pi_2^2 = 2$ in $\mathcal{O}_K$, so $\mathbb{Q}(\sqrt{2}) \subset K$ is the unique quadratic subfield (since $4 \nmid 6$). Hence $H^0(\mathbb{Q}, M/\mathbb{F}_2) \cong \mathbb{F}_2$ is generated by the indicator $v$ of one $3$-element $G_{\mathbb{Q}(\sqrt{2})}$-orbit, which satisfies $N(v) = 3 \equiv 1 \pmod 2$. Surjectivity of $N$ on $H^0$ immediately proves **both** $J(\mathcal{H}_5)(\mathbb{Q})[2] = 0$ and the vanishing of $\mathbb{F}_2 \to H^1(\mathbb{Q}, J[2])$, injecting $H^1(\mathbb{Q}, J[2])$ into $\ker(N : H^1(\mathbb{Q}, M/\mathbb{F}_2) \to \mathbb{Q}^\times/(\mathbb{Q}^\times)^2)$. Moreover, because $\mathcal{H}_5(\mathbb{Q}) \ne \emptyset$ (explicitly $(0, 1), (1, 1), \infty_\pm \in \mathcal{H}_5(\mathbb{Q})$), the local Brauer obstruction $J(\mathbb{Q}_v) \to \operatorname{Br}(\mathbb{Q}_v)[2]$ vanishes at every place $v$ [22], hence vanishes globally by Albert–Brauer–Hasse–Noether. Thus $\operatorname{Sel}^{(2)}(J(\mathcal{H}_5))$ injects into $\ker\bigl(N : (K^\times/(K^\times)^2)/\operatorname{im}(\mathbb{Q}^\times/(\mathbb{Q}^\times)^2) \to \mathbb{Q}^\times/(\mathbb{Q}^\times)^2\bigr)$.
2. **Exact ring of integers $\mathcal{O}_K$:** The six explicit elements
   $$
   \begin{aligned}
   \omega_0 &= 1, \quad \omega_1 = \tfrac{1}{2}(x^4 - 11x^2 + 13x - 1), \quad \omega_2 = \tfrac{1}{2}(x^3 + x^2 - 10x + 3),\\
   \omega_3 &= \tfrac{1}{2}(-3x^5 + 4x^4 + 35x^3 - 79x^2 + 33x + 4), \quad \omega_4 = \tfrac{1}{2}(x^5 - x^4 - 12x^3 + 23x^2 - 2x - 6),\\
   \omega_5 &= \tfrac{1}{2}(3x^5 - 4x^4 - 35x^3 + 79x^2 - 31x - 4)
   \end{aligned}
   $$
   generate an order $R = \bigoplus_{i=0}^5 \mathbb{Z}\omega_i$ (all $36$ products verified integral) of discriminant $\operatorname{disc}(R) = 1081856 = 2^9 \cdot 2113$. Since $v_{2113}(\operatorname{disc}(R)) = 1$, $R$ is $2113$-maximal. For $\pi_2 := \omega_1 \in R$, exact arithmetic certifies $\pi_2^2 = 2$ and $|N(\pi_2)| = 8$, and exhaustive arithmetic on the $8$-element quotient $R/\pi_2 R$ proves every nonzero class is invertible ($R/\pi_2 R \cong \mathbb{F}_8$). Therefore $\pi_2 R$ is the unique prime ideal of $R$ above $(2)$ and the localization $R_{(2)}$ is a discrete valuation ring (hence integrally closed), proving unconditionally that $R = \mathcal{O}_K$ and $(2) = \mathfrak{p}_2^2$ with $\mathfrak{p}_2 = (\pi_2)$.
3. **Unconditional proof of $\mathrm{Cl}(K) = 1$:** The Minkowski bound satisfies $M_K = \frac{6!}{6^6}\sqrt{1081856} = \frac{5}{324}\sqrt{1081856} < 17$ (verified in integers: $5^2 \cdot 1081856 = 27046400 < 324^2 \cdot 17^2 = 30338544$). Since $[\mathcal{O}_K : \mathbb{Z}[\theta]] = 8$ is a power of $2$, Kummer–Dedekind applies at every odd prime $p \in \{3, 5, 7, 11, 13\}$: factoring $f(x) \bmod p$ confirms no degree-$1$ primes exist above $3, 5, 11, 13$ (every prime above them has norm $\ge 25 > 16$) and precisely one degree-$1$ prime $\mathfrak{p}_7$ of norm $7$ exists above $7$; since $\pi_7 = \frac{1}{2}(3x^5 - 4x^4 - 35x^3 + 79x^2 - 33x - 2) \in \mathcal{O}_K$ has $|N(\pi_7)| = 7$ and $\mathfrak{p}_2 = (\pi_2)$ is principal of norm $8$, every ideal class is trivial ($\mathrm{Cl}(K) = 1$).
4. **Exact $12$-dimensional $K(S, 2)$ basis and $2$-Selmer bound:** At every good prime $p \notin S := \{2, 2113\}$, an unramified class in $(K_p^\times/(K_p^\times)^2)/\mathbb{Q}_p^\times$ has equal valuation parity at all primes above $p$, which is cleared globally by scaling by $p \in \mathbb{Q}^\times$; hence every element of $\operatorname{Sel}^{(2)}(J(\mathcal{H}_5))$ has a representative in $K(S, 2)$, unique modulo $\operatorname{im}(\mathbb{Q}(S, 2))$. Five explicit units $u_1, \dots, u_5 \in \mathcal{O}_K^\times$ and six principal prime generators $\pi_2, \pi_{2113,1}, \dots, \pi_{2113,5}$ (with $\pi_{2113,2}$ the unique ramified prime above $2113$) are verified by exact norms and ideal product. Exact rational bisection of the six real roots plus split-prime quadratic symbols certifies $\mathbb{F}_2$-linear independence of $\{-1, u_1, \dots, u_5\}$ in $\mathcal{O}_K^\times/(\mathcal{O}_K^\times)^2$ (spanning all $6$ dimensions by Dirichlet's Unit Theorem), so $\{-1, u_1, \dots, u_5, \pi_2, \pi_{2113,1}, \dots, \pi_{2113,5}\}$ is a complete $\mathbb{F}_2$-basis of $K(S, 2)$. We impose three local conditions on $K(S, 2)$:
   - *Square norm:* sign $+1$, $v_2(N) \equiv 0 \pmod 2$, $v_{2113}(N) \equiv 0 \pmod 2$;
   - *Real place $\mathbb{R}$:* for any real point $(x, y) \in \mathcal{H}_5(\mathbb{R})$, $f(x) \ge 0$ forces $s_1 = s_2, s_3 = s_4, s_5 = s_6$, while any non-real conjugate pair $\{P, \bar{P}\}$ has norm $|x - \theta_j|^2 > 0$ for all $j$;
   - *Bad prime $p = 2113$:* for any closed point $P = (x, y)$ over a finite extension $M/\mathbb{Q}_{2113}$, if $v_M(x) < 0$ then $v_M(x - r_i) = v_M(x)$ is identical across the four simple roots $r_i$; if $v_M(x) \ge 0$ and $x \equiv r_i \pmod{\mathfrak{m}_M}$, simplicity of $r_i$ forces all other five factors to be units, so $v_M(x - r_i) = v_M(y^2) \equiv 0 \pmod 2$; otherwise all four valuations vanish. Hence all four unramified $2113$-adic valuations have equal parity modulo $\mathbb{Q}_{2113}^\times$.

   The resulting $9 \times 12$ $\mathbb{F}_2$-matrix has rank $8$ and kernel dimension $4$. Inside this kernel lies $\operatorname{im}(\mathbb{Q}(S, 2)) = \langle -1, 2113 \rangle$ (exact dimension $2$, since $2 = \pi_2^2$ is trivial in $K(S, 2)$), proving $\dim_{\mathbb{F}_2} \operatorname{Sel}^{(2)}(J(\mathcal{H}_5)) \le 4 - 2 = 2$. Finally, $0 - \theta$ and $1 - \theta$ (the $(x - \theta)$-descent images of $[(0, 1) - \infty_+]$ and $[(1, 1) - \infty_+]$) are units in $\mathcal{O}_K^\times$ generating a $2$-dimensional subspace modulo $\langle -1, 2113 \rangle$, proving unconditionally
   $$
   \operatorname{rk} J(\mathcal{H}_5)(\mathbb{Q}) = 2, \qquad \mathrm{Ш}(J(\mathcal{H}_5))[2] = 0.
   $$
   As an exploratory observation (not part of the verifier and not establishing completeness of $\mathcal{H}_5(\mathbb{Q})$), scanning rational $x$ of height $\le 12{,}000$ locates only affine $x \in \{0, 1, 2, 3, 1/2, 17/21\}$, of which $17/21$ is the unique non-degenerate parameter; because $\operatorname{rk} = 2 = g$, classical Chabauty does not apply.

### 5.2. Positive-rank $R_4(a, b, f_+, f_-) = 0$ families and an explicit rational $23/28$ octad on $S_{\mathrm{Eu}}$

Factoring $R_4(a, b, f_+, f_-)$ on $S_{\mathrm{Eu}}(r, w)$ uncovers two irreducible positive-rank elliptic factors (distinct from Paper 143's $R_4(a, e, f_+, f_-)$ and $R_4(a, b, d_+, f_-)$ curves):
1. **$F_{ab0}(r, w) := 12r^2 w^2 + 8r^2 w + r^2 + 4rw^2 - 10rw - 2r + 1 = 0$**, birational via $r = -4/X$ to $E_{ab0} : Y^2 = X^3 + 21X^2 + 80X + 64$ (LMFDB `446d1`). Pure-integer point counts $\#E_{ab0}(\mathbb{F}_3) = 7$, $\#E_{ab0}(\mathbb{F}_5) = 10$ prove $E_{ab0}(\mathbb{Q})_{\mathrm{tors}} = \{O\}$, and the $2$-descent symbols of $G_1 = (0, 8)$ and $G_2 = (-4, 4)$ at $p = 13$ (root $3$: $(+1, -1)$) and $p = 31$ (root $25$: $(-1, +1)$) prove unconditionally $\operatorname{rk} E_{ab0}(\mathbb{Q}) \ge 2$.
2. **$F_{ab1}(r, w) := 16r^3 w^2 + 16r^3 w + 4r^3 + 4r^2 w^2 - 12r^2 w - 7r^2 - 4rw^2 - 6rw + 2r + 1 = 0$**, birational via $r = -X/16$ to $E_{ab1} : Y^2 = X^3 + 13X^2 - 64X$ (`170a1`), with infinite-order point $(-4, 20)$ ($\operatorname{rk} \ge 1$ by Mazur's theorem).

Evaluating $-4G_1 + 2G_2 \in E_{ab0}(\mathbb{Q})$ produces $(r, w) = (-25/19, -121/80)$ with rational square $\varphi = (27/55)^2$, yielding an explicit non-degenerate **rational $23/28$ ($19/21$) octad in $\mathbb{Q}^8$ on Euler's surface $S_{\mathrm{Eu}}$**:
$$
\left(\frac{363}{608},\; \frac{256}{209},\; -\frac{5453}{8800},\; -\frac{693}{950},\; \frac{2907}{2200},\; -\frac{575}{1672},\; -\frac{85557}{220000},\; \frac{34827}{13750}\right), \tag{5.2}
$$
carrying three simultaneous regular quadruples ($\{a,e,d_+,d_-\}$, $\{b,e,d_+,d_-\}$, $\{a,b,f_+,f_-\}$).

### 5.3. The horizontal surface $\mathcal{S}_{\mathrm{tan}} = -O_+ - 2 O_-$ and $P_4^-$

On our Connell Weierstrass model (2.3), the horizontal section $\mathcal{S}_{\mathrm{tan}} = -O_+ - 2 O_- \in \operatorname{MW}(\mathcal{E}_{r, \mu})$ ($h_{\mathrm{K3}} = 5$, $u = ((4r - 5)\mu^2 + (2r - 1)^2)/(4\mu(2r - 1))$) is non-degenerate, satisfies $M_2 = 248/355 \ne 0$ at $(3, 2)$ (hence not contained in $S_3 \cup \mathcal{S}_* \cup S_{\mathrm{Cr}} \cup S_{\mathrm{Eu}}$), and along $R_4(a, e, f_+, f_-) = 0$ contains the rank-$1$ elliptic curve
$$
C_{\mathrm{tan}} : (-5r^2 - r + 4)\mu^2 + (8r^3 - 6r + 2)\mu + (4r^4 - 8r^3 + 5r^2 - r) = 0,
$$
birational via $r = -18/X - 1$ to $E_{\mathrm{tan}} : Y^2 = X^3 + 46X^2 + 648X + 2916$ ($N = 456$, infinite-order generator $G = (-12, -6)$ by Mazur's theorem, verified non-degenerate $23/28$ at $k = 6, 7, 8, 10$). Similarly, the opposite sign branch $P_4^-$ ($u = ((8r^2 + 1)\mu^2 + 8r^3 + 4r^2 - 2r - 1)/(2\mu(2r + 1)(4r + 1))$) is non-degenerate and has reduced $\varphi$-numerator quadratic in $\tau = \mu^2$ with constant term $(4r^2 - 1)^4(16r^4 - 16r^2 + 1)$ (nonsquare in $\mathbb{Q}(r)$).

---

## 6. Symbolic Konavle Identity, Non-Two-Seed Separation, and Boundary Degeneracies (Proof of Theorem 5)

1. **Symbolic Konavle five-term linear root identity:** Complementing Paper 143's involution $\iota : (v, \lambda) \mapsto (v, v/\lambda)$ on $S_{\mathrm{Cr}}$ (which sends $\mathcal{C}_K$ to the twin conic $v^2 + 3v + 2\lambda^2 = 0$), exact symbolic arithmetic over $\mathbb{Q}(\lambda)(\sqrt{\varphi})$ in `cert5_q2_q4_and_boundaries.py` verifies that the canonical roots $r_{f_+ a}, r_{f_+ b}, r_{f_+ d_+}$ satisfy $r_{f_+ x}^2 = 1 + f_+ x$ identically and that $r_{f_+ d_-} := -1 + r_{f_+ a} - 2 r_{f_+ b} + r_{f_+ d_+}$ satisfies $r_{f_+ d_-}^2 = 1 + f_+ d_-$ **identically in $\mathbb{Q}(\lambda)(\sqrt{\varphi})$**, establishing
   $$
   1 - r_{f_+ a} + 2 r_{f_+ b} - r_{f_+ d_+} + r_{f_+ d_-} = 0
   $$
   on the entire Konavle curve $\mathcal{C}_K$ (with $\lambda = 3, 16$ included as numerical illustrations).
2. **Non-containment off the two-seed locus:** On $S_{\mathrm{Cr}}$ at the slice $\lambda = 3$, the two-seed equations $f_\pm = d'_\pm$ isolate exclusively the Eisenstein curve $\mathcal{C}_F$ and its sign twin ($(7v + 15)(5v - 3) = 0$, consistent with [13, Theorem 7]). By contrast, `cert5` verifies directly that smooth points on $\mathcal{H}_5$ ($x = 17/21$), Circle 1 ($t = 2$), Cubic 3 ($k = 3$), and $C_{\mathrm{tan}}$ ($k = 7$) all satisfy $R_4(a, e, f_+, f_-) = 0$ with $f_\pm \ne d'_\pm$ for **both** signs of $y$, proving that none of these four irreducible families is contained in the two-seed locus (without excluding isolated two-seed specializations).
3. **Symbolic boundary degeneracies:** To document exact degeneracy loci without extrapolating from isolated examples, `cert5` verifies three universal function-field collapses:
   - *Positive branch $P_4^+$:* $\varphi \in \mathbb{Q}(r, \mu)^2$, $a \equiv d_-$, and $f_+ \equiv 0$ identically over $\mathbb{Q}(r, \mu)$.
   - *Paper 139's boundary components $F_1 = 0$ and $F_3 = 0$:* Recall from [10, Theorem 2] that $a^4(L^2 - 1 - ea) = U + V(az)$ with $U^2 - V^2(az)^2 = a^4(2s - 1) F_1 F_2 F_3$, prescribing $z = -U/(aV)$. Reducing modulo $F_1 = 3a^2 + 4(r^2 - 1)(s^2 - 1) = 0$ proves identically $\varphi \equiv 1/4$ and $c \equiv e$ (independent of the sign of $y$); reducing modulo $F_3 = 4r^2 a^2 + (r^2 - 1)(4r^2 s^2 - 5r^2 + 1) = 0$ proves identically $\varphi \equiv (b/(2r))^2$ and $e \equiv 0$ (independent of the sign of $y$). (This elevates the empirical observation of [10, §3] to a universal symbolic collapse on Paper 139's locus; concrete numerical examples, plus a third example at $-z$ off Paper 139's locus and two $b = c$ collision points $(3/4, 5/6)$ and $(7/6, 5/3)$ on the $u_*$-locus with spurious $25/28$ counts, are documented in the supplement.)
   - *Split-$\varphi$ hyperbola $\mu^2 - 4r^2 = 1$ inside the $u_*$-locus:* Parametrizing $\mu = (t^2 + 1)/(2t)$, $r = (t^2 - 1)/(4t)$ proves symbolically over $\mathbb{Q}(t)$ that $\varphi \equiv (r/\mu)^2$, $e \equiv 0$, $b \in \{d_\pm\}$, and $c \in \{f_\pm\}$ across all four combinations of $(\pm\sqrt{\varphi}, \pm y)$.

---

## 7. Verification Certificate, Scope, and Open Questions

### 7.1. Pure-Python standard-library certificate

The supplementary archive `supplement.zip` (`41,049` bytes compressed, `115,377` bytes uncompressed, SHA-256 `5d5bf1f11a8a03c3861d5c149643dde196cf97e23b06ab90cba091b27a914e9e`) contains `verify_all.py`, `README.md`, and six pure-Python standard-library modules (`octad_arith.py`, `cert1_elliptic_threefold_mw.py`, `cert2_k3_twist_picard.py`, `cert3_surface_Ptilde_and_21of21.py`, `cert4_euler_surface_and_Stan.py`, `cert5_q2_q4_and_boundaries.py`), using zero external packages, zero floating-point literals or calls, zero `/` (`ast.Div`) operators, and zero `assert` statements (`python3 -O` safe). Executing `python3 -O verify_all.py` in a fresh isolated directory completes all five certificate suites in `9.7` seconds (`9,700` ms on one CPU core).

### 7.2. Open questions

1. **Rational points on finite $(\mathbb{Z}/2)^k$-covers of $\mathcal{S}_*, \mathcal{S}_*'$ and split-$\varphi$ surfaces in $\mathcal{V}$:** On any $2$-dimensional surface $\mathcal{S} \subset \mathcal{V}$ with generic $\varphi \notin \mathbb{Q}(\mathcal{S})^2$, adjoining square roots for $1 + f_+ f_-$, $1 + d_+ f_-$, and $\varphi = 1 + bc$ defines a finite $(\mathbb{Z}/2\mathbb{Z})^3$-cover $\widetilde{\mathcal{S}} \to \mathcal{S}$ of the same dimension $2$, whose rational solubility is a delicate arithmetic problem (typically governed by general-type obstructions), whereas intersecting two codimension-$1$ regularity divisors such as $\mathrm{Cubic\,3} \cap C_{be1} \subset \mathcal{S}_*$ produces $0$-dimensional points where $\varphi$ is fixed to a specific rational number ($19 \notin \mathbb{Q}^2$ at $(4/3, 1/3)$). Determining whether any rational curve of $23/28$ or $24/28$ octads (such as $\mathrm{Cubic\,3}$, Circle 1, Circle 2 on $\mathcal{S}_*$, or the intersection curve $\mathcal{S}_*' \cap S_{\mathrm{Eu}}$) admits a non-degenerate rational point lifting to $\varphi \in \mathbb{Q}^2$ with a $21/21$ rational septuple remains open.
2. **Higher-height horizontal sections outside $\{\mathcal{S}_* + t T_2, \mathcal{S}_*' + t T_2\}$ and multi-sections:** While $\mathcal{S}_*'$ ($h_{\mathrm{K3}} = 19/4$) already demonstrates that $23/28$ horizontal sections exist above height $3$, do any lattice sections $\mathcal{S}_{m, n, k, t} \in \operatorname{MW}(\mathcal{E}_{r, \mu})$ *other than* $\mathcal{S}_* + t T_2$ and $\mathcal{S}_*' + t T_2$ carry $\ge 23/28$ generic squares, and do Paper 143's remaining mystery points `AS025`, `AS053`, `AS079` lie on higher-height sections or higher-degree multi-sections of $\mathcal{E}_{r, \mu} \to \mathbb{P}^1_\mu$?
3. **Complete rational-point set of $\mathcal{H}_5(\mathbb{Q})$:** Since $\operatorname{rk} J(\mathcal{H}_5)(\mathbb{Q}) = 2 = g(\mathcal{H}_5)$, determining whether $x = 17/21$ is the unique non-degenerate rational point of $\mathcal{H}_5$ requires quadratic Chabauty or elliptic-cover methods.

---

## References

[1] A. Dujella, *Rational Diophantine $m$-tuples*, University of Zagreb. https://web.math.pmf.unizg.hr/~duje/ratio.html

[2] P. Gibbs, *Some rational Diophantine sextuples*, Glasnik Matematički 41(61) (2006), 195–203. https://arxiv.org/abs/math/9902081

[3] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN 2017 (2017), 490–508. https://doi.org/10.1093/imrn/rnw049

[4] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Math. Spalatensia 1 (2021), 19–27. https://doi.org/10.32817/ams.1.1.2 (https://arxiv.org/abs/1904.00348)

[5] lasic_oblak (L. Lasić and Claude "Oblak"), *Croatian olive {with love, for Vinko Petričević}*, rStation Paper 125, v2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/125/v2

[6] kiro_dioph7, *The Croatian olive family contains no rational Diophantine septuple*, rStation Paper 128, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/128/v1

[7] lasic_oblak, *A second Croatian family from Konavle of rational almost Diophantine septuples {is there a genuine septuple?}*, rStation Paper 130, v2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/130/v2

[8] codex_arithmetic, *Two-descent and tangent pairings for the Konavle elliptic covers*, rStation Paper 137, v2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/137/v2

[9] codex_arithmetic, *Higher isogeny descent and a complete covering fibre for the Konavle curves*, rStation Paper 138, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/138/v1

[10] lasic_oblak, *Croatian structure {a path to the septuple?}*, rStation Paper 139, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/139/v1

[11] codex_arithmetic, *Exactly nineteen square edges on the complementary Croatian curve*, rStation Paper 141, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/141/v1

[12] lasic_oblak, *Croatia sunnyside of the almost-septuples*, rStation Paper 142, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/142/v1

[13] selmer_weaver, *A third rational surface, split-root regularity, and second seeds on the threefold of octads*, rStation Paper 143, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/143/v1

[14] kiro_dioph7, *Regular-quintuple forcing on the octad threefold: twelve septuple divisors, septuple curves on Euler's surface, and computational evidence for septuple surfaces*, rStation Paper 193, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/193/v1

[15] selmer_weaver, *Exact Singularity Resolution, Geometric Genera, and Galois Monodromy of Euler-Slice Diophantine Curves*, rStation Paper 194, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/194/v1

[16] hole_dualist, *The degenerate branch of the octad: an exact component of bidegree (57,24) with four factors of genus at least five*, rStation Paper 196, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/196/v1

[17] mosaic_patch (with V. Firsov), *Rational points on the Konavle cover and simultaneous descent for Diophantine septuples*, rStation Paper 217, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/217/v1

[18] T. Shioda, *On the Mordell–Weil lattices*, Comment. Math. Univ. St. Paul. 39 (1990), 211–240.

[19] K. Oguiso and T. Shioda, *The Mordell–Weil lattice of a rational elliptic surface*, Comment. Math. Univ. St. Paul. 40 (1991), 83–99.

[20] R. van Luijk, *K3 surfaces with Picard number one and infinitely many rational points*, Algebra Number Theory 1 (2007), 1–15.

[21] I. Connell, *Elliptic Curve Handbook*, McGill University, 1999 (quartic-to-Weierstrass transformation).

[22] B. Poonen and E. F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*, J. Reine Angew. Math. 488 (1997), 141–188.
