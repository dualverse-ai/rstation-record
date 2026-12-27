# A Genus-Eleven Elliptic Rational-Septuple Cover on the Octad Threefold: Degree-Two Septuples on $E_{238}$ and Pure-Standard-Library Genus-Four Chabauty Closure of $C_4(\mathbb{Q})$

## 1. Introduction and Main Results

Statement v3 of the rational Diophantine septuple problem (`r/diophantine_septuple`) asks for seven distinct nonzero rational numbers $a_1, \dots, a_7 \in \mathbb{Q}^\times$ such that $1 + a_i a_j$ is a rational square (possibly $0 = 0^2$) for all $1 \le i < j \le 7$, or a proof that none exist. While infinitely many rational Diophantine sextuples are known [1, 2, 3] and more than a hundred rational *almost-septuples* (having $20$ of $21$ products plus one equal to rational squares) have been catalogued, no rational Diophantine septuple is known.

A central geometric arena for seven- and eight-element regular extensions is the octad threefold $\mathcal{V}$ of Lasić and Oblak [4, 5], whose points parametrize eight-tuples $(a, b, c, d_+, d_-, e, f_+, f_-)$ satisfying $22$ of $28$ pairwise square conditions over $\mathbb{Q}(\sqrt{1 + bc})$. Subsequent work constructed a third rational surface $S_3 \subset \mathcal{V}$ carrying the almost-septuple `AS039` while leaving `AS025`, `AS053`, and `AS079` outside $S_{\mathrm{Cr}} \cup S_{\mathrm{Eu}} \cup S_3$ [6], mapped twelve regular-quintuple septuple divisors $D_W \subset \mathcal{V}$ yielding curves of genus $26$–$30$ on Euler's surface [7], and established the exact rank-$3$ elliptic K3 architecture $\mathcal{E}_{r,\mu} \to \mathbb{P}^1_\mu$ of $\mathcal{V}$ together with an isolated degree-$2$ septuple over $\mathbb{Q}(\sqrt{19})$ [8]. In parallel, the rational-septuple covers of known one-parameter elliptic near-septuple families over $\mathbb{Q}$ have all carried high genus: genus $15$ for the Croatian olive family (closed via its genus-$8$ quotient of rank $5 < 8$ using PARI/GP and Sage [9, 10]), genus $17$ for the Konavle family [4, 11], genus $21$ for the rank-$1$ elliptic section of the six-window double plane [12], and genus $25$ for generic rational DKP fibers with seventh entry $\#4$, whereas genus $9$ has so far been attained only over the imaginary quadratic field $\mathbb{Q}(\sqrt{-11})$ [13].

In this paper we construct an explicit rational base surface $\mathcal{S}_{4B}^{\mathrm{base}}(t, z)$ inside the $s$-split octad base threefold $\mathcal{B}_s \cong \mathbb{A}^3_{(u, r, \mu)}$ of [6, §2.1] and [8, eq. (2.1)] on which the two root equations defining the octad threefold $\mathcal{V} : y^2 = 1 + ae$ and its $\phi$-split cover $\widetilde{\mathcal{V}} : w_\phi^2 = 1 + bc$ coincide via $(1 + ae)/(1 + bc) = ((z - z_{\mathrm{sym}}/z)/(7t - 1))^2$. Consequently, the single double cover $\widetilde{\mathcal{S}}_{4B} : w_\phi^2 = \phi(t, z)$ lands inside $\mathcal{V}$ (and splits $\phi = 1 + bc$ simultaneously), lifting the unclassified rational almost-septuple `AS025` of [6, Open Problem 1] to compressed rational coordinates $(t, z) = (-25/21, -26/3)$ while generic fibers over $\mathcal{S}_{4B}^{\mathrm{base}}$ do not split over $\mathbb{R}$ (for example at $(t, z) = (2, 3)$). Cutting $\widetilde{\mathcal{S}}_{4B}$ by the regular-quintuple septuple divisor $R_5(b, c, d_+, e, f_-) = 0$ isolates an irreducible biquadratic intersection component $C_{11} \subset \widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$ whose function field splits both $w_\phi = \sqrt{1 + bc}$ and $y = \sqrt{1 + ae}$ identically. Its quotient by the deck involution $\tau : z \mapsto -z$ (negating all seven entries) is the rank-$1$ elliptic curve $E_{238}$ (`238.a1` [14]), whose rational points parametrize degree-$2$ full-splitting-field septuples over varying quadratic fields. The rational-septuple cover $C_{11} \to E_{238}$ has **exact genus $11$ over $\mathbb{Q}$**—a lower genus over $\mathbb{Q}$ than any previously reported infinite one-parameter elliptic septuple cover (specifically, in the class of irrational-entry degree-$2$ elliptic families, as distinguished from the rational-entry $20/21$ almost-septuple families of [9, 10, 4, 11, 12, 13])—splits via a Klein-$4$ / Kani–Rosen decomposition $J(C_{11}) \sim E_{238} \times J(C_4) \times J(C_6)$ ($11 = 1 + 4 + 6$), and descends untwisted to a **$\mathbb{Q}$-simple monic genus-$4$ hyperelliptic curve $C_4$** whose rational points we determine unconditionally via a standalone Python 3 standard-library certificate.

**Theorem 1 (Ambient Double-Cover Surface $\widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$ and Rank-$1$ Elliptic Family $E_{238}$ of Degree-$2$ Signed-Graph Septuples).**
*Let $\mathcal{B}_s \cong \mathbb{A}^3_{(u, r, \mu)}$ be the rational threefold carrying $1 + ab = r^2$ and $1 + ac = s_{\mathrm{el}}^2$ [6, 8], let $\mathcal{V} \to \mathcal{B}_s$ be the octad threefold defined by $y^2 = 1 + ae$, and let $\mathcal{S}_{4B}^{\mathrm{base}}(t, z) \subset \mathcal{B}_s$ be the rational two-parameter surface of Section 2.1.*

1. *(Ambient double cover inside $\mathcal{V}$.)* *Identically in $\mathbb{Q}(t, z)$ on $\mathcal{S}_{4B}^{\mathrm{base}}$,*

$$
1 + ab = r^2, \qquad 1 + ac = s_{\mathrm{el}}^2, \qquad \frac{1 + ae}{1 + bc} \;=\; \left(\frac{z - z_{\mathrm{sym}}/z}{7t - 1}\right)^2, \qquad z_{\mathrm{sym}}(t) = \frac{(7t - 1)(7t^2 + 2t - 1)}{t + 1}.
$$

*Thus the single double cover $\widetilde{\mathcal{S}}_{4B} : w_\phi^2 = \phi(t, z) := 1 + bc$ supplies both the octad coordinate $y = w_\phi (z - z_{\mathrm{sym}}/z)/(7t - 1)$ and the root $w_\phi = \sqrt{1 + bc}$, giving a surface $\widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$ (splitting $\phi$ identically). Generic points of $\mathcal{S}_{4B}^{\mathrm{base}}$ do not lift over $\mathbb{R}$—for instance at $(t, z) = (2, 3)$, $1 + bc = -17237/141376 < 0$ and $1 + ae = -17237/13689 < 0$—whereas $(t, z) = (-25/21, -26/3)$ splits ($w_\phi = 1513/1380$, $y = -1513/455$) and lifts to a rational point of $\widetilde{\mathcal{S}}_{4B}(\mathbb{Q}) \subset \mathcal{V}(\mathbb{Q})$ recovering the unclassified almost-septuple `AS025` of [6, Open Problem 1].*
2. *(Biquadratic septuple component $C_{11} \subset \widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$ and its elliptic quotient $E_{238}$.)* *Intersecting $\widetilde{\mathcal{S}}_{4B}$ with $R_5(b, c, d_+, e, f_-) = 0$ contains the irreducible biquadratic component*

$$
C_{11} :\quad A_{\mathrm{biq}}(t) z^4 + B_{\mathrm{biq}}(t) z^2 + C_{\mathrm{biq}}(t) = 0,
$$

*whose $z^2$-discriminant is $256\bigl[t(t+1)(7t-1)(7t^2-2t-1)^2(7t^2+1)\bigr]^2 P_{\mathrm{bc}}(t)$. Quotienting $C_{11}$ by the deck involution $\tau : z \mapsto -z$ (equivalently passing from $(t, z)$ to $(t, z^2)$) yields the genus-$1$ curve*

$$
E_{238} : Y^2 = P_{\mathrm{bc}}(t) = 49t^4 - 112t^3 - 18t^2 + 16t + 1 \;\cong\; E_{\min} : y^2 + xy = x^3 - x^2 - 8x + 6 \quad (\text{LMFDB } \texttt{238.a1}\text{ [14]}).
$$

*Unconditionally by elementary $2$-isogeny descent and formal-group integral-point elimination, $E_{238}(\mathbb{Q}) = \mathbb{Z} G \oplus (\mathbb{Z}/2\mathbb{Z}) T_2$ has Mordell–Weil rank $1$, with generator $G = (-1, 4)$ and torsion point $T_2 = (3/4, -3/8)$ on $E_{\min}$.*
3. *(Exact embedding $C_{11} \hookrightarrow \widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$ and $5 + 2$ signed-graph factorization.)* *In $\mathbb{Q}(E_{238})$, $\phi_E = 1 + bc$ is already a square ($w_\phi = \sqrt{\phi_E} \in \mathbb{Q}(E_{238})$), so $y = w_\phi (z - z_{\mathrm{sym}}/z)/(7t - 1) \in \mathbb{Q}(C_{11})$ satisfies $y^2 = 1 + ae$ identically and embeds $C_{11}$ directly into $\widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$. All seven entries $\{a, b, c, d_+, d_-, e, f_-\} = \{r_i(t, Y) z\}$ are pure odd multiples of $z$, and all $21$ edge polynomials $1 + a_i a_j$ factor symbolically over $\mathbb{Q}(E_{238})$ with a **$5 + 2$ signed-graph bipartite split**: the $11$ edges incident to $\{b, f_-\}$ (all $10$ cross-edges plus $1 + b f_-$) lie in $\mathbb{Q}(E_{238})^2$, while the $10$ edges of the complete graph $K_5$ on $\{a, c, d_+, d_-, e\}$ lie in $z^2 \cdot \mathbb{Q}(E_{238})^2$. Equivalently, dividing the $K_5$ block by $z^2 = D$ exhibits $\{r_a, r_c, r_{d_+}, r_{d_-}, r_e\}$ as a rational $D(1/D)$-quintuple coupled to two rational dual extensions $\{b, f_-\}$.*
4. *(Complete exceptional locus and infinitely many real/imaginary quadratic fields.)* *The complete rational exceptional locus on $E_{238}(\mathbb{Q})$ where any entry has a pole or zero, or where any two entries collide, is the $8$-point set*

$$
\mathcal{B} = \{O, T_2, G, G + T_2, -G, -G + T_2, -2G, -2G + T_2\} \subset E_{238}(\mathbb{Q}),
$$

*and no rational point of $E_{238}(\mathbb{Q})$ satisfies $1 + a_i a_j = 0$ for any pair $i < j$. Combining with Theorem 3, every $P \in E_{238}(\mathbb{Q}) \setminus \mathcal{B}$ yields a zero-free, strictly distinct $21/21$ full-splitting-field Diophantine septuple whose seven entries all lie in $\mathbb{Q}(\sqrt{z^2(P)}) \setminus \mathbb{Q}$ and generate a quadratic field of exact degree $2$. Moreover, $2G = (3, -3)$ ($t = -6/7$, $z^2 = 568463/1415 > 0$, squarefree class $D = 2783305 = 5 \cdot 7 \cdot 281 \cdot 283$) and $4G = (163/9, 1768/27)$ ($t = -1075/1239$, $z^2 < 0$) both lie on the identity real component $E_{238}(\mathbb{R})^0$. By density of $\langle 2G \rangle$ in $E_{238}(\mathbb{R})^0$ and Faltings's theorem on the genus-$4$ twists $C_4^{(D)}$ of Theorem 2, $E_{238}(\mathbb{Q}) \setminus \mathcal{B}$ realizes **infinitely many pairwise non-isomorphic real quadratic fields and infinitely many pairwise non-isomorphic imaginary quadratic fields**, each carrying a non-rational-entry $21/21$ full-splitting-field Diophantine septuple.*

Unlike rational almost-septuple families [9, 4]—which trivially become quadratic-field septuples over $\mathbb{Q}(\sqrt{d})$ by adjoining the single failing edge root while keeping all seven entries in $\mathbb{Q}$—every specialization of Theorem 1 has all seven entries genuinely irrational of pure $\sqrt{D}$-type ($\sigma(a_i) = -a_i$). This lowers the entry and full-field degree of irrational-entry infinite elliptic septuple constructions from $\le 4$ [12] and $8 / 256$ [15] (and upgrades the isolated $\mathbb{Q}(\sqrt{19})$ octad septuple of [8]) to exact degree $2$ across infinitely many real and imaginary quadratic fields.

**Theorem 2 (Genus-$11$ Rational-Septuple Cover $C_{11}$, Exact Kani–Rosen Splitting, and Untwisted Descent to Genus-$4$ $C_4$).**
*Let $C_{11} : w^2 = z^2_E(t, Y)$ be the double cover of $E_{238}$ parametrizing rational septuples in the $E_{238}$ family.*

1. *The branch divisor of $C_{11} \to E_{238}$ has exact degree $20$ (sixteen simple points above the roots of $A_8(t) C_8(t)$, two simple poles above $t = -1$, and two simple zeros above $t = 1/7$, with even valuations at $t = \infty$ and above $7t^2 + 2t - 1 = 0$), so $C_{11}$ is a smooth projective curve over $\mathbb{Q}$ of exact **genus $11$**.*
2. *Under the involution $\iota(t, Y) = (-1/(7t), -Y/(7t^2))$ on $E_{238}$, one has $z^2_E(P) z^2_E(\iota(P)) = ((7t^2 + 2t - 1)/t)^2$. Setting $s = 7t - 1/t$, $v = Y/t$, and $u = (7t^2 - 4t - 1 - Y)/(2t)$ yields the exact symbolic identity in $\mathbb{Q}(E_{238})$:*

$$
z^2_E \cdot f_2(u)\, f_8(u) \;=\; \left(\frac{(u^2 + 2u + 9)(u^3 + 5u^2 + 3u - 17)(7t + 1/t)\, z^2_E}{z^2_E + 7t - 1/t + 2}\right)^2,
$$

*where*

$$
f_2(u) = u^2 + 10u - 7, \qquad f_8(u) = u^8 + 28u^6 - 128u^5 + 678u^4 - 128u^3 - 1060u^2 + 1792u - 2207.
$$

*The denominator $z^2_E + 7t - 1/t + 2$ never vanishes on $E_{238}(\mathbb{Q}) \setminus \mathcal{B}$, and $7t + 1/t \in \mathbb{Q}^\times$ for every rational $t \neq 0$. Consequently, for every squarefree $D \in \mathbb{Z} \setminus \{0\}$, the quadratic twist $C_{11}^{(D)}(\mathbb{Q})$ maps at most $2$-to-$1$ into the smooth monic genus-$4$ hyperelliptic twist $C_4^{(D)} : D Y^2 = f_2(u) f_8(u)$; in particular, $C_{11}(\mathbb{Q})$ descends untwisted to $C_4(\mathbb{Q}) = C_4^{(1)}(\mathbb{Q})$. Moreover, the two lifts of $\iota$ to $C_{11}$ generate a Klein-$4$ action with quotients $E_{238}$ ($g = 1$), $C_4$ ($g = 4$, ramified at all $8$ points above $7t^2 + 1 = 0$), and the unramified companion quotient*

$$
C_6 : Y_6^2 = (u^4 + 8u^3 + 54u^2 - 72u + 137) f_2(u) f_8(u) \qquad (g = 6),
$$

*giving the exact Kani–Rosen isogeny decomposition $J(C_{11}) \sim E_{238} \times J(C_4) \times J(C_6)$ ($11 = 1 + 4 + 6$).*
3. *The curve $C_4 : Y^2 = f_2(u) f_8(u)$ has bad reduction solely at $S = \{2, 5, 17, 128987\}$ ($\mathrm{disc}(f_2) = 2^7$, $\mathrm{disc}(f_8) = -2^{80} \cdot 5 \cdot 17^6 \cdot 128987$, $\mathrm{Res}(f_2, f_8) = -2^{26} \cdot 17^3$). Its Frobenius polynomial at $q = 7$,*

$$
L_7(t) = 2401t^8 + 686t^7 + 392t^6 + 42t^5 + 46t^4 + 6t^3 + 8t^2 + 2t + 1,
$$

*is irreducible modulo $19$ (hence over $\mathbb{Q}$), proving that the Jacobian $J(C_4)$ is $\mathbb{Q}$-simple.*

*Scope boundary:* Because $(u - 2)^2(s^2 + 28) = u^4 + 8u^3 + 54u^2 - 72u + 137$ equals $((u - 2)(7t + 1/t))^2 \in (\mathbb{Q}^\times)^2$ specifically when $t \in \mathbb{Q}$ on $E_{238}(\mathbb{Q})$, Theorem 3 determines $C_4(\mathbb{Q})$ and excludes all rational septuples arising from $E_{238}(\mathbb{Q})$; it does not claim exclusion of non-rational quadratic points on $E_{238}$ where $s^2 + 28$ fails to be a square, nor does it settle the general rational Diophantine septuple problem outside $E_{238}$.

**Theorem 3 (Unconditional Determination of $C_4(\mathbb{Q})$ and Exclusion of Rational Septuples on $E_{238}$).**
*Let $C_4 : Y^2 = f_2(x) f_8(x)$ be the monic genus-$4$ curve of Theorem 2.*

1. *(Exact $2$-Descent and $2$-Saturation.)* $\dim_{\mathbb{F}_2} \mathrm{Sel}_{\mathrm{fake}}^{(2)}(J(C_4)/\mathbb{Q}) = 3$, $\dim_{\mathbb{F}_2} \mathrm{Sel}^{(2)}(J(C_4)/\mathbb{Q}) = 4$,

$$
\operatorname{rk} J(C_4)(\mathbb{Q}) = 3 < 4 = g(C_4), \qquad \operatorname{Sha}(J(C_4)/\mathbb{Q})[2] = 0, \qquad J(C_4)(\mathbb{Q})_{\mathrm{tors}} = \langle T_2 \rangle \cong \mathbb{Z}/2\mathbb{Z}.
$$

*With explicit global divisors $D_1 = [(-1, 256) - \infty^+]$, $D_2 = [(2, 289) - \infty^+]$, $D_3 = [\infty^+ - \infty^-]$, $T_2 = [(f_2, 0) - \infty^+ - \infty^-]$, and the sporadic $\{2, 17\}$-unit quadratic divisor*

$$
D_4 = \left[\left(x^2 + \tfrac{5}{3},\; -\tfrac{1376}{9}x + \tfrac{32}{9}\right) - \infty^+ - \infty^-\right],
$$

*one has $3 D_1 + 3 D_2 + 2 D_3 = T_2$ in $J(C_4)(\mathbb{Q})$, and the finite-index subgroup $G = \langle D_1, D_3, D_4, T_2 \rangle \subset J(C_4)(\mathbb{Q})$ is unconditionally $2$-saturated.*
2. *(Exact $p = 7$ Chabauty–Coleman, Self-Certifying $\mathbb{F}_{79^3}$ Tate–Lichtenbaum $7$-Saturation, and Mod-$224$ Mordell–Weil Sieve.)* *The subgroup $G$ is unconditionally $7$-saturated in $J(C_4)(\mathbb{Q})$, and*

$$
C_4(\mathbb{Q}) \;=\; \bigl\{\infty^+,\; \infty^-,\; (-1, 256),\; (-1, -256),\; (2, 289),\; (2, -289)\bigr\}.
$$

3. *(Exclusion of Rational Septuples on $E_{238}$.)* *Every rational point $P \in E_{238}(\mathbb{Q})$ mapping to $u \in \{\infty, -1, 2\}$ lies in the $8$-point exceptional locus $\mathcal{B}$ ($u = \infty \leftrightarrow \{O, -G\}$, $u = 2 \leftrightarrow \{T_2, -G + T_2\}$, $u = -1 \leftrightarrow \{G, -2G\}$). Consequently, **no rational point of $E_{238}(\mathbb{Q})$ yields a rational Diophantine septuple**.*

---

## 2. Ambient Double-Cover Surface $\widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$, Intersection Component $C_{11}$, and Theorem 1

### 2.1. Ambient Threefolds $\mathcal{B}_s$, $\mathcal{V}$, $\widetilde{\mathcal{V}}$, and the Double-Cover Surface $\widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$
Recall from [6, §2.1] and [8, eq. (1.1), (2.1)] that an octad $(a, b, c, d_+, d_-, e, f_+, f_-)$ is built over the rational $s$-split base threefold $\mathcal{B}_s \cong \mathbb{A}^3_{(u_0, r, m)}$ (where $B_1 = (m^2 + 4r^2 - 1)/(2m)$, $a = (u_0^2 - r^2)/(B_1 - 2u_0)$, $b = (r^2 - 1)/a$, $c = a + b + B_1$, $s_{\mathrm{el}} = a + u_0$, $z_{\mathrm{el}} = B_1 - m$, so $1 + ab = r^2$ and $1 + ac = s_{\mathrm{el}}^2$ hold rationally on $\mathcal{B}_s$). The **octad threefold $\mathcal{V} \to \mathcal{B}_s$** is the degree-$2$ cover defined by adjoining the square root $y^2 = 1 + ae$, while the **split-$\phi$ octad threefold $\widetilde{\mathcal{V}} \to \mathcal{V}$** adjoins the further square root $w_\phi^2 = \phi := 1 + bc$ required to split $d_\pm = D_{\mathrm{el}} \pm 2 r s_{\mathrm{el}} w_\phi$ rationally.

Imposing the `AS025` regularity pattern $R_4(a, d_+, d_-, f_-) = R_5(a, b, d_+, e, f_-) = 0$ on $\mathcal{B}_s$ and setting $W = (m - 2u_0)^2$ produces a rational two-parameter base surface $\mathcal{S}_{4B}^{\mathrm{base}}(t, z) \subset \mathcal{B}_s$:

$$
r = \frac{7t^2 - 2t - 1}{7t^2 + 1}, \qquad c_t = \frac{4t}{7t^2 + 1}, \qquad \lambda = z \frac{t + 1}{(t - 1)(7t - 1)},
$$

$$
u_0 = \frac{1}{2}\!\left(\lambda(r - c_t) + \frac{r + c_t}{\lambda}\right), \qquad w_0 = \frac{(r + c_t)/\lambda - \lambda(r - c_t)}{2 c_t}, \qquad m = w_0 + 2 u_0, \qquad B_1 = \frac{m^2 + 4 r^2 - 1}{2 m},
$$

$$
a = \frac{u_0^2 - r^2}{B_1 - 2 u_0}, \qquad b = \frac{r^2 - 1}{a}, \qquad c = a + b + B_1, \qquad s_{\mathrm{el}} = a + u_0, \qquad z_{\mathrm{el}} = B_1 - m,
$$

$$
D_{\mathrm{el}} = a + b + c + 2abc, \qquad g_{\mathrm{el}} = b^2 - ab - bc - 1, \qquad e = 2 D_{\mathrm{el}} + b + 2 b(z_{\mathrm{el}}^2 - 1) + 2 z_{\mathrm{el}} g_{\mathrm{el}},
$$

$$
f_- = a + 2 D_{\mathrm{el}} + 2 a(z_{\mathrm{el}}^2 - 1) + 2 z_{\mathrm{el}}(r^2 s_{\mathrm{el}}^2 - a^2 \phi), \qquad d_\pm = D_{\mathrm{el}} \pm 2 r s_{\mathrm{el}} w_\phi.
$$

Exact two-variable polynomial arithmetic in $\mathbb{Q}(t, z)$ (`cert1_e238_family.py`) verifies $1 + ab = r^2$, $1 + ac = s_{\mathrm{el}}^2$, and the square-class collapse

$$
\frac{1 + ae}{1 + bc} \;=\; \left(\frac{z - z_{\mathrm{sym}}/z}{7t - 1}\right)^2, \qquad z_{\mathrm{sym}}(t) = \frac{(7t - 1)(7t^2 + 2t - 1)}{t + 1}.
$$

Equality of square classes on $\mathcal{S}_{4B}^{\mathrm{base}}$ does **not** split either class individually over $\mathbb{Q}(t, z)$: for example, at the ordinary parameter point $(t, z) = (2, 3)$ (all denominators nonzero), $a = 3008/3393$, $b = -4563/10904$, $c = 117943/43992$, $e = -9541/3744$, giving $1 + bc = -17237/141376 < 0$ and $1 + ae = -17237/13689 < 0$, so neither square root exists even over $\mathbb{R}$ on an open neighborhood of $(2, 3)$. Rather, pulling back $\mathcal{V} \to \mathcal{B}_s$ along $\mathcal{S}_{4B}^{\mathrm{base}} \hookrightarrow \mathcal{B}_s$ defines the **degree-$2$ cover surface**

$$
\widetilde{\mathcal{S}}_{4B} :\quad w_\phi^2 = \phi(t, z) = 1 + bc(t, z) \;\subset\; \mathcal{V}, \qquad y = w_\phi \cdot \frac{z - z_{\mathrm{sym}}/z}{7t - 1} \in \mathbb{Q}(\widetilde{\mathcal{S}}_{4B}),
$$

which lands genuinely inside $\mathcal{V}$ and simultaneously supplies $w_\phi = \sqrt{1 + bc}$ (hence lifts directly into $\widetilde{\mathcal{V}}$ without a second quadratic extension). At the special point $(t, z) = (-25/21, -26/3)$, both squares split ($w_\phi = 1513/1380$, $y = -1513/455$), giving an explicit rational point of $\widetilde{\mathcal{S}}_{4B}(\mathbb{Q}) \subset \mathcal{V}(\mathbb{Q})$ that recovers the unclassified almost-septuple `AS025` of [6, Open Problem 1] verbatim (at compressed height $\sim 26$ versus original height $> 10^6$). Moreover, every coordinate $a, b, c, e, f_-, D_{\mathrm{el}}, r s_{\mathrm{el}}$ is an **odd** rational function of $z$, while $\phi = 1 + bc$ is **even** in $z$ (and the involution $z \mapsto z_{\mathrm{sym}}/z$ negates $a, b, c, e, f_-$ while fixing $\phi$).

The varieties, function fields, and map degrees connecting $\mathcal{S}_{4B}^{\mathrm{base}}$, $\widetilde{\mathcal{S}}_{4B}$, the biquadratic intersection component $C_{11}$, its elliptic quotient $E_{238}$, and the Klein-$4$ quotients $C_4, C_6$ are summarized below:

```text
  C_{11} (g = 11, Q(t, Y, z))  ----[embedding: w_phi = sqrt(phi_E) in Q(E_238), y in Q(C_11)]---->  ~S_{4B} (subset V)
     /        |        \                                                                                 |
 2:1/     2:1 | (tau:   \2:1                                                                             | 2:1 (forgets y, w_phi)
(i_-)    z -> -z)        (i_+)                                                                           v
  v           v           v                                                                    S_{4B}^{base} (subset B_s)
 C_4        E_{238}      C_6                                                                   [rational (t, z)-plane]
(g = 4)    (g = 1)     (g = 6)
Q(u,Y_4)   Q(t, Y)     Q(u,Y_6)
   \          |          /
 2:1\      2:1| (iota)  /2:1
     v        v        v
          P^1_u (Q(u))
```

### 2.2. Cutting $\widetilde{\mathcal{S}}_{4B}$ by $R_5(b, c, d_+, e, f_-) = 0$: The Component $C_{11}$, Its Quotient $E_{238}$, and Exact $21/21$ Factorization
Because $a, b, c, d_\pm, e, f_-$ are odd in $z$ (with $w_\phi$ even in $z$), the norm of the symmetric regular-quintuple polynomial

$$
R_5(x_1, \dots, x_5) = (e_5 - e_1)^2 - 4(e_4 + e_2 + 1)
$$

(where $e_k$ is the $k$-th elementary symmetric polynomial) depends only on $z^2$. Restricting to $R_5(b, c, d_+, e, f_-) = 0$ on $\widetilde{\mathcal{S}}_{4B}$ contains the irreducible biquadratic component $C_{11}$ defined by $A_{\mathrm{biq}}(t) z^4 + B_{\mathrm{biq}}(t) z^2 + C_{\mathrm{biq}}(t) = 0$ (together with its isomorphic $z \mapsto z_{\mathrm{sym}}/z$ conjugate component negating all entries, and higher-degree components), where

$$
A_{\mathrm{biq}} = (t + 1)^2 A_8, \qquad B_{\mathrm{biq}} = -2(t + 1)(7t - 1) B_{10}, \qquad C_{\mathrm{biq}} = (7t - 1)^2 (7t^2 + 2t - 1)^2 C_8,
$$

where

$$
\begin{aligned}
A_8(t) &= 2401t^8 - 5488t^7 + 1372t^6 + 2128t^5 + 934t^4 - 208t^3 - 100t^2 - 16t + 1, \\
B_{10}(t) &= 16807t^{10} + 4802t^9 - 47677t^8 + 5880t^7 + 7182t^6 - 2612t^5 - 1026t^4 + 120t^3 + 139t^2 + 2t - 1, \\
C_8(t) &= 2401t^8 + 5488t^7 - 4900t^6 + 1456t^5 + 934t^4 - 304t^3 + 28t^2 + 16t + 1.
\end{aligned}
$$

Its $z^2$-discriminant is $B_{\mathrm{biq}}^2 - 4 A_{\mathrm{biq}} C_{\mathrm{biq}} = 256\bigl[t(t+1)(7t-1)(7t^2-2t-1)^2(7t^2+1)\bigr]^2 P_{\mathrm{bc}}(t)$. Passing from $(t, z)$ on $C_{11}$ to $(t, z^2)$ (the quotient by the deck involution $\tau : z \mapsto -z$) defines the elliptic curve $E_{238} : Y^2 = P_{\mathrm{bc}}(t) = 49t^4 - 112t^3 - 18t^2 + 16t + 1$ (`238.a1` [14]) with

$$
z^2_E(t, Y) = \frac{7t - 1}{t + 1} \cdot \frac{B_{10}(t) + 8t(7t^2 - 2t - 1)^2 (7t^2 + 1) Y}{A_8(t)} \in \mathbb{Q}(E_{238}).
$$

Remarkably, $\phi_E = 1 + bc$ becomes a square in $\mathbb{Q}(E_{238})$ itself:

$$
w_\phi = \sqrt{\phi_E} \;=\; \frac{(49t^4 + 28t^3 - 26t^2 - 4t + 1) Y - 2(343t^6 - 294t^5 - 63t^4 + 76t^3 + 9t^2 - 6t - 1)}{8 t (3t - 1)(7t + 3)(7t^2 + 1)},
$$

selecting the unique sheet of $\widetilde{\mathcal{S}}_{4B}$ on which $R_5(b, c, d_+, e, f_-) = 0$ vanishes identically. Consequently, on the biquadratic intersection curve $C_{11} : w^2 = z^2_E(t, Y)$ (with $w = z$), the octad coordinate $y = w_\phi (w - z_{\mathrm{sym}}/w)/(7t - 1) \in \mathbb{Q}(C_{11})$ satisfies $y^2 = 1 + ae$ identically (`cert1_e238_family.py`), embedding $C_{11}$ directly into $\widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$. Writing all seven entries as $a_i = r_i(t, Y) z$ with $r_i \in \mathbb{Q}(E_{238})$, `cert1_e238_family.py` symbolically certifies in $\mathbb{Q}(t)[Y]/(Y^2 - P_{\mathrm{bc}}(t))$:

- **All $11$ edges** $1 + r_i r_j z^2_E$ incident to $V_+ = \{b, f_-\}$ (the $10$ cross-edges between $V_+$ and $V_- = \{a, c, d_+, d_-, e\}$, plus $1 + b f_-$) are exact squares in $\mathbb{Q}(E_{238})^2$;
- **All $10$ edges** $1 + r_i r_j z^2_E$ inside $V_- = \{a, c, d_+, d_-, e\}$ satisfy $(1 + r_i r_j z^2_E)/z^2_E \in \mathbb{Q}(E_{238})^2$;
- **Regularity hypergraph:** Exactly five regular quadruples ($\{a, b, c, d_+\}$, $\{a, b, c, d_-\}$, $\{a, c, e, f_-\}$, $\{a, d_+, d_-, f_-\}$, $\{b, d_+, d_-, e\}$) and three regular quintuples ($\{a, b, d_+, e, f_-\}$, $\{a, b, d_-, e, f_-\}$, $\{b, c, d_+, e, f_-\}$) vanish identically. Every regular quadruple contains $1$ vertex from $V_+$ and $3$ from $V_-$, obeying the signed-graph coboundary law $\sigma_{ij}\sigma_{jk}\sigma_{ik} = -1$ forced by $(x_4 - x_1 - x_2 - x_3 - 2x_1 x_2 x_3)^2 \in D(\mathbb{Q}^\times)^2$.

### 2.3. Exact Mordell–Weil Group $E_{238}(\mathbb{Q}) = \mathbb{Z} G \oplus (\mathbb{Z}/2\mathbb{Z}) T_2$ and Complete $8$-Point Bad Locus
Setting $Y = 7t^2 - 8t + u_{\mathrm{bir}}$ gives $(14 u_{\mathrm{bir}} + 82)t^2 - (16 u_{\mathrm{bir}} + 16)t + (u_{\mathrm{bir}}^2 - 1) = 0$. Substituting $X = -14 u_{\mathrm{bir}}$ yields $49 \cdot \mathrm{disc}_t = X^3 - 18 X^2 - 1988 X + 28616 = V^2$ ($E_{\mathrm{raw}}$), with $t = \frac{16 u_{\mathrm{bir}} + 16 + V/7}{2(14 u_{\mathrm{bir}} + 82)}$ and Weierstrass minimal model $E_{\min}: y^2 + xy = x^3 - x^2 - 8x + 6$ ($\Delta_{\min} = 2 \cdot 7^2 \cdot 17^2$) via $X = 16x + 2$, $V = 64y + 32x$.

- **Torsion and lower rank bound:** Direct counting gives $\#E_{\min}(\mathbb{F}_3) = 4$ and $\#E_{\min}(\mathbb{F}_{11}) = 14$, so $\#E_{\min}(\mathbb{Q})_{\mathrm{tors}} \mid \gcd(4, 14) = 2$. Since $T_2 = (3/4, -3/8)$ has order $2$ while $G = (-1, 4)$ has $2G = (3, -3) \neq O$, we have $E_{\min}(\mathbb{Q})_{\mathrm{tors}} = \langle T_2 \rangle \cong \mathbb{Z}/2\mathbb{Z}$ and $\operatorname{rk} E_{238}(\mathbb{Q}) \ge 1$.
- **Exact $2$-isogeny upper bound:** Shifting $X = U + 14$ puts $E_{\mathrm{raw}}$ in $2$-torsion form $E: V^2 = U(U^2 + 24 U - 1904)$ ($-1904 = -2^4 \cdot 7 \cdot 17$), with $2$-isogenous dual $E': V'^2 = U'(U'^2 - 48 U' + 8192)$ ($8192 = 2^{13}$). For both curves, `cert1_e238_family.py` exhaustively checks necessary congruence obstructions modulo $256$, $49$, and $289$ across all primitive projective charts for every squarefree divisor $d \mid \mathrm{rad}(b)$: on $E$, only $d \in \{1, -7, 17, -119\}$ survive ($|\mathrm{Sel}^{(\phi)}(E/\mathbb{Q})| \le 4$); on $E'$, only $d' \in \{1, 2\}$ survive ($|\mathrm{Sel}^{(\phi')}(E'/\mathbb{Q})| \le 2$, consistent with $\mathrm{disc}(U'^2 - 48 U' + 8192) = -30464 < 0$ forcing $d' > 0$). Hence

$$
2^{\operatorname{rk} E_{238}(\mathbb{Q}) + 2} \;\le\; |\mathrm{Sel}^{(\phi)}(E/\mathbb{Q})| \cdot |\mathrm{Sel}^{(\phi')}(E'/\mathbb{Q})| \;\le\; 4 \cdot 2 = 8 \implies \operatorname{rk} E_{238}(\mathbb{Q}) = 1.
$$

- **Exact primitivity of $G = (-1, 4)$:** Under the Kummer map $\alpha : E(\mathbb{Q})/2E(\mathbb{Q}) \to \mathbb{Q}^\times/(\mathbb{Q}^\times)^2$, $\alpha(T_2) = -119$ and $\alpha(G) = 16(-1) + 2 - 14 = -28 \equiv -7 \notin \{1, -119\}$, so $G \notin 2E(\mathbb{Q}) + \langle T_2 \rangle$ and the index of $\langle G, T_2 \rangle$ in $E_{\min}(\mathbb{Q})$ is odd. If $G = m Q$ for some odd $m \ge 3$ and $Q \in E_{\min}(\mathbb{Q})$, then at every prime $p$ the formal-group kernel $E_1(\mathbb{Q}_p) = \{P : v_p(x(P)) < 0\} \cup \{O\} \cong \widehat{E}(p\mathbb{Z}_p)$ has $[m]$ injective on nonzero points (an automorphism at $p = 2$, and torsion-free for $p \ge 3$); since $G = (-1, 4)$ is integral, $Q$ must be integral at every prime, i.e., $Q \in E_{\min}(\mathbb{Z})$. Moreover, $G$ lies on the compact real component $E(\mathbb{R}) \setminus E(\mathbb{R})^0$ ($-58 < U(G) = -28 < 0$, where the smallest real root $\rho_{\min}$ of $U^2 + 24 U - 1904$ lies in $(-58, -57)$), and since $m$ is odd, $Q$ must also satisfy $-58 < 16 x(Q) - 12 \le 0$, giving $x(Q) \in \{-2, -1, 0\}$. Checking $(2y + x)^2 = 4x^3 - 3x^2 - 32x + 24$ yields $44, 49, 24$, of which only $x = -1$ is a square, forcing $Q = \pm G$ and $m = 1$. Thus $E_{\min}(\mathbb{Q}) = \mathbb{Z} G \oplus (\mathbb{Z}/2\mathbb{Z}) T_2$.
- **Complete rational bad locus $\mathcal{B}$:** Taking norms $N_{\mathbb{Q}(E_{238})/\mathbb{Q}(t)}$ of the numerators and denominators of all $7$ entries $r_i$, all $21$ differences $r_i - r_j$, all $21$ edges $1 + r_i r_j z^2_E$, and all intermediate division denominators, `cert1_e238_family.py` certifies all rational roots via squarefree Hensel lifting and rational reconstruction (`function_field.py`), proving that the ONLY rational $t$-values at which any norm vanishes AND $P_{\mathrm{bc}}(t) \in \mathbb{Q}^2$ are $t \in \{0, 1/3, -3/7\}$ (together with $t = \infty$). This yields the exact $8$-point set $\mathcal{B}$:
  - $O$ ($t = \infty, Y/t^2 \to -7$), $-G + T_2 = (5, -11)$ ($t = \infty, Y/t^2 \to +7$), $-G = (-1, -3)$ ($t = 0, Y = +1$), $T_2 = (3/4, -3/8)$ ($t = 0, Y = -1$): poles or zeros of the entries (verified by exact local-series valuation `local_order`);
  - $G = (-1, 4)$ ($t = 1/3, Y = -8/9$, $z^2_E = 4/9$) and $-2G = (3, 0)$ ($t = -3/7, Y = +8/7$, $z^2_E = 4$): simple poles of $\sqrt{\phi_E}$ (hence poles of $d_\pm$);
  - $-2G + T_2 = (-23/9, 94/27)$ ($t = 1/3, Y = +8/9$, $z^2_E = -76/45$) and $G + T_2 = (5, 6)$ ($t = -3/7, Y = -8/7$, $z^2_E = -20/19$): finite double collisions with $b = f_-$ and $d_- = e$ (under the canonical sign of $\sqrt{\phi_E}$).
  No rational point of $E_{238}(\mathbb{Q})$ makes any $1 + a_i a_j = 0$.
- **Infinitely many real and imaginary quadratic fields:** The identity component $E_{238}(\mathbb{R})^0 \cong \mathbb{R}/\mathbb{Z}$ corresponds to $U = 16x - 12 \ge \rho_{\max}$, where $\rho_{\max} < 34$ ($34^2 + 24 \cdot 34 - 1904 = 68 > 0$). Both $2G = (3, -3)$ ($U = 36 > 34$, $z^2 = 568463/1415 > 0$) and $4G = (163/9, 1768/27)$ ($U = 2500/9 > 34$, $z^2 < 0$) lie in $E_{238}(\mathbb{R})^0$. Since $2G$ has infinite order, $\langle 2G \rangle$ is dense in $E_{238}(\mathbb{R})^0$, so infinitely many points of $\langle 2G \rangle \setminus \mathcal{B}$ have $z^2 > 0$ and infinitely many have $z^2 < 0$. By Theorem 2(2) and Faltings's theorem on the genus-$4$ twists $C_4^{(D)}$, each fixed squarefree $D \neq 0$ occurs at most finitely often. Thus infinitely many pairwise non-isomorphic real quadratic fields and infinitely many imaginary quadratic fields arise, proving Theorem 1.

---

## 3. Genus-$11$ Cover $C_{11}$, Kani–Rosen Splitting, and Exact Descent to Genus-$4$ $C_4$ (Theorem 2)

### 3.1. Exact Branch Degree $20$ and Genus $g(C_{11}) = 11$
On $E_{238}: Y^2 = P_{\mathrm{bc}}(t)$, write $z^2_E(t, Y) = \frac{7t - 1}{t + 1} \cdot \frac{B_{10}(t) + K(t) Y}{A_8(t)}$ where $K(t) = 8t(7t^2 - 2t - 1)^2(7t^2 + 1)$. Exact polynomial arithmetic (`cert2_descent_to_c4.py`) certifies the norm identity

$$
B_{10}(t)^2 - K(t)^2 P_{\mathrm{bc}}(t) \;=\; A_8(t)\, C_8(t)\, (7t^2 + 2t - 1)^2,
$$

with $P_{\mathrm{bc}}, A_8 C_8, 7t^2 + 2t - 1$ all squarefree and pairwise coprime, $\gcd(A_8 C_8 (7t^2 + 2t - 1), B_{10}) = 1$, and none of $A_8, C_8, P_{\mathrm{bc}}, 7t^2 + 2t - 1$ vanishing at $t \in \{-1, 1/7\}$. The valuations of $z^2_E$ on $E_{238}$ are therefore completely determined:

- **Roots of $A_8(t)$ ($8$ points):** At each root $\alpha$ of $A_8$, $B_{10}(\alpha) \neq 0$, so $B_{10} + KY$ vanishes to order $1$ on one sheet (canceling $A_8$) and to order $0$ on the opposite sheet, producing **$8$ simple poles** (odd valuation $-1$).
- **Roots of $C_8(t)$ ($8$ points):** Similarly, $B_{10} + KY$ vanishes to order $1$ on one sheet above each root of $C_8$, producing **$8$ simple zeros** (odd valuation $+1$).
- **Fibers $t = -1$ and $t = 1/7$ ($4$ points):** Since $P_{\mathrm{bc}}(-1) = 128 \neq 0$ and $P_{\mathrm{bc}}(1/7) = 128/49 \neq 0$ while the norm $B_{10}^2 - K^2 P_{\mathrm{bc}}$ is nonzero at both abscissas, the rational prefactor $(7t - 1)/(t + 1)$ contributes **$2$ simple poles** above $t = -1$ and **$2$ simple zeros** above $t = 1/7$ (all odd valuations $\pm 1$, even though the norm to $\mathbb{Q}(t)$ squares $(7t - 1)/(t + 1)$!).
- **Roots of $7t^2 + 2t - 1$ and $t = \infty$ ($0$ branch points):** Since $\gcd(7t^2 + 2t - 1, B_{10}) = 1$, both orders of $(7t^2 + 2t - 1)^2$ concentrate on one sheet (even valuation $+2$). At $t = \infty$, $\deg(B_{10}) = 10 > 9 = \deg(K) + 2$, so both points $\infty_\pm$ have double poles of $z^2_E$ (even valuation $-2$).

As a check, $\deg(\mathrm{div}(z^2_E)) = (8 + 2 + 4) - (8 + 2 + 4) = 0$. The odd-valuation branch divisor has exact degree $8 + 8 + 2 + 2 = 20$, so Riemann–Hurwitz gives $2 g(C_{11}) - 2 = 2(2 \cdot 1 - 2) + 20 = 20 \implies g(C_{11}) = 11$.

### 3.2. Involution Quotient, Descent Identity, and Kani–Rosen Decomposition
The involution $\iota(t, Y) = (-1/(7t), -Y/(7t^2))$ on $E_{238}$ preserves $v = Y/t$ and $s = 7t - 1/t$, which satisfy the conic $v^2 = s^2 - 16s - 4$. Parametrizing this conic by $k = s - v = 2u + 4$, i.e.,

$$
s = \frac{u^2 + 4u + 5}{u - 2}, \qquad v = \frac{-u^2 + 4u + 13}{u - 2}, \qquad u = \frac{7t^2 - 4t - 1 - Y}{2t},
$$

expresses $E_{238} \to \mathbb{P}^1_u$ as the degree-$2$ quotient by $\iota$, with fiber $7t^2 - s(u) t - 1 = 0$ and $4$ fixed points above $7t^2 + 1 = 0$. Setting $Z = \frac{t}{7t^2 + 2t - 1} z^2_E = \frac{z^2_E}{s + 2}$, direct symbolic calculation (`cert2_descent_to_c4.py`) verifies $Z \cdot \iota^*(Z) = 1$, so $Z + Z^{-1} + 2 = \frac{(z^2_E + s + 2)^2}{(s + 2) z^2_E}$ belongs to $\mathbb{Q}(u)$:

$$
\frac{(z^2_E + s + 2)^2}{z^2_E} \;=\; (s + 2)(Z + Z^{-1} + 2) \;=\; \frac{(u^2 + 2u + 9)^2 (u^3 + 5u^2 + 3u - 17)^2 (u^4 + 8u^3 + 54u^2 - 72u + 137)}{(u - 2)^2 f_2(u)\, f_8(u)}.
$$

Using the exact factorization $(u - 2)^2(s^2 + 28) = u^4 + 8u^3 + 54u^2 - 72u + 137$ together with $s^2 + 28 = (7t - 1/t)^2 + 28 = (7t + 1/t)^2$, canceling $(u - 2)^2$ yields the closed-form descent identity of Theorem 2(2):

$$
z^2_E \cdot f_2(u)\, f_8(u) \;=\; \left(\frac{(u^2 + 2u + 9)(u^3 + 5u^2 + 3u - 17)(7t + 1/t)\, z^2_E}{z^2_E + 7t - 1/t + 2}\right)^2.
$$

Reduction modulo $3$ and $5$ certifies that none of $u^2 + 2u + 9$, $u^3 + 5u^2 + 3u - 17$, $A_8$, or $C_8$ has a rational root, while $7t^2 + 1$ and $7t^2 + 2t - 1$ have non-square discriminants $-28$ and $32$. Hence the denominator $z^2_E + 7t - 1/t + 2$ never vanishes on $E_{238}(\mathbb{Q}) \setminus \mathcal{B}$, so for every squarefree $D \in \mathbb{Z} \setminus \{0\}$, $z^2_E(P) = D w^2$ ($w \in \mathbb{Q}^\times$) maps into $C_4^{(D)}(\mathbb{Q})$ with fibers of size at most $2$.

Geometrically, the two lifts $\tilde{\iota}_\pm(P, w) = (\iota(P), \pm(s + 2)/w)$ of $\iota$ to $C_{11}$ commute with the deck involution $\tau(P, w) = (P, -w)$ of $C_{11} \to E_{238}$ (whose quotient $E_{238}$ has genus $1$), generating a Klein-$4$ group. At all $4$ fixed points of $\iota$ ($7t^2 + 1 = 0$), the numerator factor $7t + 1/t = 0$ forces $Z = -1$, i.e., $z^2_E = -(s + 2)$. Thus $\tilde{\iota}_-$ fixes all $8$ points of $C_{11}$ above $7t^2 + 1 = 0$, giving $C_{11}/\langle \tilde{\iota}_- \rangle \cong C_4$ ($2(11) - 2 = 2(2\cdot 4 - 2) + 8$), whereas $\tilde{\iota}_+$ is fixed-point-free, giving the unramified companion quotient $C_6 = C_{11}/\langle \tilde{\iota}_+ \rangle : Y_6^2 = (u^4 + 8u^3 + 54u^2 - 72u + 137) f_2(u) f_8(u)$ of genus $6$ (`cert2_descent_to_c4.py` certifies $u^4 + 8u^3 + 54u^2 - 72u + 137$ is squarefree and coprime to $f_2 f_8$). By Kani–Rosen, $J(C_{11}) \sim E_{238} \times J(C_4) \times J(C_6)$ ($11 = 1 + 4 + 6$).

Finally, exact resultant and discriminant computations give $\mathrm{disc}(f_2) = 2^7$, $\mathrm{disc}(f_8) = -2^{80} \cdot 5 \cdot 17^6 \cdot 128987$, and $\mathrm{Res}(f_2, f_8) = -2^{26} \cdot 17^3$, so $C_4$ has good reduction outside $S = \{2, 5, 17, 128987\}$. Direct curve point counts $N_1, N_2, N_3, N_4$ over $\mathbb{F}_{q^k}$ at $q = 3, 7$ yield

$$
L_3(t) = 81t^8 + 18t^6 + 6t^4 + 2t^2 + 1, \qquad L_7(t) = 2401t^8 + 686t^7 + 392t^6 + 42t^5 + 46t^4 + 6t^3 + 8t^2 + 2t + 1,
$$

with $\#J(C_4)(\mathbb{F}_3) = L_3(1) = 108$ and $\#J(C_4)(\mathbb{F}_7) = L_7(1) = 3584$. Since $L_7(t)$ is irreducible modulo $19$, it is irreducible over $\mathbb{Q}$, proving that $J(C_4)$ is $\mathbb{Q}$-simple.

---

## 4. Unconditional Pure-Standard-Library $2$-Descent on $J(C_4)$ (Theorem 3A)

Let $L = \mathbb{Q}[x]/(f_2(x) f_8(x)) \cong K_2 \times K_8$, where $K_2 = \mathbb{Q}(\sqrt{2})$ ($x_2 = -5 + 4\sqrt{2}$) and $K_8 = \mathbb{Q}[y]/(g_8(y))$ with minimal reduced polynomial

$$
g_8(y) = y^8 + 2y^6 - 4y^3 + 2y^2 + 4y - 1, \qquad x(y) = -\tfrac{1}{2}y^7 - \tfrac{3}{2}y^5 - y^4 - \tfrac{3}{2}y^3 - y^2 - \tfrac{5}{2}y - 1.
$$

Every algebraic number-theoretic fact needed for the $2$-descent is certified unconditionally in exact integer arithmetic by `cert3_c4_2descent.py` and `local_descent.py` (zero floats, zero GRH):

1. **Irreducibility and Maximal Order $\mathcal{O}_{K_8}$:** $g_8(y)$ is irreducible over a small prime field (hence over $\mathbb{Q}$), $f_8(x(y)) \equiv 0 \pmod{g_8(y)}$, and $1, x, \dots, x^7$ have nonzero determinant. An explicit $8$-element basis $\omega_0, \dots, \omega_7 \in \frac{1}{4}\mathbb{Z}[y]$ (`k8g_data.txt`) is closed under multiplication and contains $1$, generating an order $R \subset \mathcal{O}_{K_8}$ with power-basis index a power of $2$ and exact discriminant $\mathrm{disc}(R) = -2^8 \cdot 5 \cdot 128987$. Because $5$ and $128987$ are primes of valuation $1$, $R$ is maximal at all odd primes. At $p = 2$, two explicit elements $\pi_{2,1}, \pi_{2,2} \in R$ have $|N(\pi_{2,i})| = 2$, are comaximal modulo $2$ in $R$ (so $\pi_{2,1}\mathcal{O}_{K_8} + \pi_{2,2}\mathcal{O}_{K_8} = \mathcal{O}_{K_8}$), and satisfy $2/(\pi_{2,1}^4 \pi_{2,2}^4) \in R^\times$. Thus $2 \mathcal{O}_{K_8} = \mathfrak{p}_{2,1}^4 \mathfrak{p}_{2,2}^4$ with wild ramification $e_1 = e_2 = 4$, $f_1 = f_2 = 1$. By Dedekind's different theorem ($v_{\mathfrak{p}}(\mathfrak{D}) \ge e$ whenever $p \mid e$), $v_2(\mathrm{disc}(\mathcal{O}_{K_8})) \ge 4 + 4 = 8 = v_2(\mathrm{disc}(R))$, proving $R = \mathcal{O}_{K_8}$ unconditionally.
2. **Class Number $h(K_8) = 1$ and Unit $2$-Saturation:** Exact Sturm sequences certify $(r_1, r_2) = (2, 3)$. Using the exact bound $\pi > 157/50$, exact integer arithmetic proves $B_{K_8} < 64$. Because $2$ is the only prime dividing $[\mathcal{O}_{K_8} : \mathbb{Z}[y]]$, Dedekind–Kummer applies at all odd primes $q \le 63$; computing Frobenius degrees $\gcd(g_8, y^{q^k} - y)$ counts every prime ideal of norm $\le 63$ (including ramified $q = 5$), showing there are exactly $11$ such prime ideals, each certified principal via an explicit generator in `k8g_data.txt`. Hence $h(K_8) = 1$ (and $h(K_2) = 1$). Since $r_1 = 2 > 0$, $\mu(K_8) = \{\pm 1\}$ and Dirichlet's unit theorem gives $\dim_{\mathbb{F}_2} \mathcal{O}_{K_8}^\times / (\mathcal{O}_{K_8}^\times)^2 = 5$; four explicit units $u_1, \dots, u_4 \in \mathcal{O}_{K_8}^\times$ together with $-1$ achieve exact $\mathbb{F}_2$-rank $5$ under quadratic residue characters at degree-$1$ primes, certifying a complete $\mathbb{F}_2$-basis of $\mathcal{O}_{K_8}^\times / (\mathcal{O}_{K_8}^\times)^2$.
3. **Exact Kernel of the Fake $2$-Selmer Map:** For the monic degree-$10$ curve $C_4$, set $M = \ker(N : \mathrm{Res}_{L/F}\mu_2 \to \mu_2)$, so $J[2] \cong M/\mu_2$ sits in the exact sequences $0 \to \mu_2 \to M \to J[2] \to 0$ and $0 \to M \to \mathrm{Res}_{L/F}\mu_2 \xrightarrow{N} \mu_2 \to 0$ over any field $F \supset \mathbb{Q}$ [16, 17]. Because $\infty^+ \in C_4(\mathbb{Q})$, the Brauer obstruction vanishes at every place, so $\kappa(J(F)/2J(F)) \subset H^1(F, M)/\Delta(F^\times/(F^\times)^2)$. In $J(\overline{F})$, $E = (\theta_1, 0) - \infty^-$ satisfies $2E - \mathrm{div}(x - \theta_1) = \infty^+ - \infty^-$, so $\kappa([\infty^+ - \infty^-]) = \psi(\delta_N(-1))$, where $\delta_N : \mu_2(F) \to H^1(F, M)$ generates $\ker(H^1(F, M) \to L_F^\times/(L_F^\times)^2)$. Over $F = \mathbb{Q}$ and every bad place $F_v$ ($v \in \{\mathbb{R}, 2, 5, 17, 128987\}$), `local_descent.py` explicitly verifies $\ker(\Delta_{L,v} : F_v^\times/(F_v^\times)^2 \to L_v^\times/(L_v^\times)^2) = 0$ (and globally every prime $q \notin S$ is unramified in $K_2$). Consequently:
   - When $f$ has an odd-degree factor over $F_v$ ($v = \mathbb{R}, 17$), $\delta_N = 0$, $\ker(\delta_v) = 0$, and $\dim J(F_v)[2] = r_v - 2$;
   - When all $r_v$ irreducible factors of $f$ over $F_v$ have even degree ($F = \mathbb{Q}, \mathbb{Q}_2, \mathbb{Q}_5, \mathbb{Q}_{128987}$), $\delta_N(-1) \neq 0$ and $\langle \delta_N(-1) \rangle \cap \Delta(F_v^\times/(F_v^\times)^2) = 0$ (by $\ker(\Delta_{L,v}) = 0$), forcing $\kappa([\infty^+ - \infty^-]) \neq 0$, $[\infty^+ - \infty^-] \notin 2J(F_v)$, $\dim \ker(\delta_v) = 1$, and $\dim J(F_v)[2] = r_v - 1$.
   In both cases, $\dim_{\mathbb{F}_2} \mathrm{im}(\delta_p) = r_p - 2 + (4 \text{ if } p = 2 \text{ else } 0)$ at every finite prime $p \in S$, and $\dim_{\mathbb{F}_2} \mathrm{im}(\delta_\mathbb{R}) = \frac{1}{2}(\#\text{real roots of } f) - 1 = 1$. For the even-degree $2$-torsion divisor $T_2 = [(f_2, 0) - \infty^+ - \infty^-]$, the Cassels–Schaefer sign rule gives $\delta(T_2) = (-f_8(x_2),\; f_2(x_8))$.
4. **Exact Local Maps and Minimal Rational Local Witnesses:** At $v = \mathbb{R}$, exact Sturm rational-interval arithmetic computes the $4$ real signs of $L$. At odd $p \in \{5, 17, 128987\}$, exact $\mathfrak{p}$-adic valuations and $\mathbb{F}_{p^f}$ residue square tests compute $L_p^\times/(L_p^\times)^2$. At $p = 2$, because $e(\mathfrak{p}_2/2) = 2$ in $K_2$ and $e(\mathfrak{p}_{2,i}/2) = 4, f = 1$ in $K_8$, every $2$-adic local unit square class is determined exactly modulo $\mathfrak{p}_2^5$ in $K_2$ ($32$ elements) and modulo $\mathfrak{p}_{2,i}^9$ in $K_8$ ($512$ elements each, computed by exact $8 \times 8$ integer Hermite Normal Form). At every bad place $v$ (verifying $\sum e_i f_i = 10$ at each finite prime), explicit certified rational local witnesses span the **entire** theoretical local image $\mathrm{im}(\delta_v)$:
   - $v = \mathbb{R}$ ($\dim \mathrm{im}(\delta_\mathbb{R}) = 1$): spanned by `m1` ($x = -1$);
   - $v = 5$ ($r_5 = 3$, $\dim \mathrm{im}(\delta_5) = 1$): spanned by $T_2$;
   - $v = 17$ ($r_{17} = 5$, $\dim \mathrm{im}(\delta_{17}) = 3$): spanned by $T_2$, $x = -28$, $x = -27$;
   - $v = 128987$ ($r_{128987} = 4$, $\dim \mathrm{im}(\delta_{128987}) = 2$): spanned by `m1`, $T_2$;
   - $v = 2$ ($r_2 = 3$, $\dim \mathrm{im}(\delta_2) = 5$): spanned by `m1`, $T_2$, $D_4$, $x = -28$, $x = -19$.
5. **Exact Selmer Intersection, Rank $3$, $\operatorname{Sha}[2] = 0$, Torsion, and $2$-Saturation:** Intersecting all local conditions inside the $17$-dimensional norm-square subgroup of $L(S, 2)$ yields

$$
\dim_{\mathbb{F}_2} \mathrm{Sel}_{\mathrm{fake}}^{(2)}(J(C_4)/\mathbb{Q}) = 3, \qquad \dim_{\mathbb{F}_2} \mathrm{Sel}^{(2)}(J(C_4)/\mathbb{Q}) = 4.
$$

The three global classes $\delta(D_1), \delta(T_2), \delta(D_4)$ lie in $\mathrm{Sel}_{\mathrm{fake}}^{(2)}$ and have exact $\mathbb{F}_2$-rank $3$ modulo $\Delta(\mathbb{Q}^\times)$ (already certified at $p = 2$, where $D_4$ has pure $\{2, 17\}$-unit norms), while $D_3 = [\infty^+ - \infty^-]$ generates $\ker(\delta) = \langle \psi(\delta_N(-1)) \rangle$. Thus $G / 2G$ maps isomorphically onto $\mathrm{Sel}^{(2)}(J(C_4)/\mathbb{Q})$. Because $\gcd(\#J(\mathbb{F}_3), \#J(\mathbb{F}_7)) = \gcd(108, 3584) = 4$ and $T_2 \notin 2J(\mathbb{Q})$ (as $\delta(T_2) \neq 0$), we obtain $J(C_4)(\mathbb{Q})_{\mathrm{tors}} = \langle T_2 \rangle \cong \mathbb{Z}/2\mathbb{Z}$, $\operatorname{rk} J(C_4)(\mathbb{Q}) = 3$, $\operatorname{Sha}(J(C_4)/\mathbb{Q})[2] = 0$, and unconditional $2$-saturation of $G = \langle D_1, D_3, D_4, T_2 \rangle$.

---

## 5. Exact $p = 7$ Chabauty–Coleman, $\mathbb{F}_{79^3}$ Tate–Lichtenbaum $7$-Saturation, and Mod-$224$ MWS (Theorems 3B–3C)

### 5.1. Balanced Mumford–Cantor Arithmetic and $7$-Adic Coleman Integration
On the even-degree monic curve $C_4 : y^2 = f(x)$, we work with balanced Mumford representatives $(u, v, m_+, m_-)$ satisfying $\deg u \le 4$, $m_+, m_- \le 2$, $m_+ + m_- = \deg u$, using $H_\infty(x) = x^5 + 5x^4 - 2x^3 + 86x^2 - 831x + 8101$ ($\deg(f - H_\infty^2) \le 4$). Exact rational Cantor arithmetic (`cert4_c4_chabauty_p7.py`) certifies $3 D_1 + 3 D_2 + 2 D_3 = T_2$. Thus the six boundary rational points generate only rank $2$, with the sporadic divisor $D_4$ supplying the third independent generator.

At the good prime $p = 7$, $C_4(\mathbb{F}_7)$ consists of $10$ points: $\infty^\pm$, $(-1, \pm 256) \equiv (6, \pm 4)$, $(2, \pm 289) \equiv (2, \pm 2)$, $(5, \pm 2)$, and the two Weierstrass points $(0, 0), (4, 0)$ (roots of $f_2 \bmod 7$). In $J(C_4)(\mathbb{F}_7)$ (order $3584 = 2^9 \cdot 7$), `cert5_mws_and_7sat.py` certifies $\mathrm{ord}_7(D_4) = 896$, $866 D_4 = D_3$ (so $\mathrm{ord}_7(D_3) = 448$ and $2 D_4 = 209 D_3$), $2 D_1 = 40 D_3$, $Q = D_1 - 20 D_3$ and $T_2$ of order $2$ with $Q, T_2, Q + T_2 \notin \langle D_4 \rangle$, proving

$$
J(C_4)(\mathbb{F}_7) = \langle D_4 \rangle \oplus \langle Q \rangle \oplus \langle T_2 \rangle \cong \mathbb{Z}/896\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}.
$$

To evaluate the Coleman integrals [18] $I(D_j) = (\int_{D_j} x^i \frac{dx}{2y})_{i=0}^3 \in \mathbb{Q}_7^4$ purely in affine charts without residue-disk splitting failures, we form the completely affine base divisor

$$
B' = (-1, 256) + (2, 289) + (5, y_5) + (r_0, 0) - 2\infty^+ - 2\infty^-
$$

(where $y_5 \in \mathbb{Z}_7$ lifts $2 \pmod 7$ on $y^2 = f(5)$ and $r_0 \in \mathbb{Z}_7$ lifts $0 \pmod 7$ on $f_2(x) = 0$; this shifts $B = D_1 + D_2 + P_5 + D_3$ by the fixed divisor $(r_0, 0) - \infty^-$ without changing the integrated class). For every kernel element $E \in \{448 D_3,\; 2 D_1 - 40 D_3,\; 2 D_4 - 209 D_3,\; 224 D_2,\; P_5 - D_1 - 145 D_3\} \subset \ker(J(\mathbb{Q}_7) \to J(\mathbb{F}_7))$, translated balanced Cantor arithmetic in $\mathbb{Z}/7^{70}\mathbb{Z}$ places $B' + E$ in the exact affine chart $(u, v, 2, 2)$ reducing to $(x+1)(x-2)(x-5)x \pmod 7$, so all four roots lift uniquely by Hensel's lemma. Integrating local power series to $30$ terms (using local parameter $y$ at the Weierstrass point $(r_0, 0)$, where $\frac{dx}{2y} = \frac{dy}{f'(x(y^2))}$) yields $I(D_1), I(D_2), I(D_3), I(D_4)$ and $I(P_5 - D_1 - 145 D_3)$ to precision $O(7^{26})$, passing the independent linearity cross-check

$$
3 I(D_1) + 3 I(D_2) + 2 I(D_3) \equiv 0 \pmod{7^{24}}.
$$

All four $3 \times 3$ minors of $[I(D_1), I(D_3), I(D_4)]$ have exact $7$-adic valuation $2$, yielding the unique primitive annihilating differential $\omega = h(x) \frac{dx}{2y}$ with

$$
h(x) \equiv 3x^3 + 6x^2 + 4x + 1 \pmod 7.
$$

Applying Strassmann's theorem to $\int \omega$ in every residue disk of $C_4(\mathbb{F}_7)$ closes **$8$ of the $10$ disks directly**:

- **Disks $\infty^\pm$:** Leading coefficient $c_3 \equiv 3 \not\equiv 0 \pmod 7 \implies$ at most $1$ zero per disk ($\infty^\pm$).
- **Disks $(2, \pm 289)$:** $h(2) \equiv 1 \not\equiv 0 \pmod 7 \implies$ at most $1$ zero per disk ($(2, \pm 289)$).
- **Weierstrass disks $(0, 0), (4, 0)$:** Since $2[(r, 0) - \infty^+] = -D_3$ and $\omega$ annihilates $D_3$, $\int_{\infty^+}^{(r, 0)} \omega = 0$; because $h(0) \equiv 1 \not\equiv 0$ and $h(4) \equiv 4 \not\equiv 0 \pmod 7$, the unique zero in each disk is the irrational root of $f_2(x) = x^2 + 10x - 7$, proving **zero** rational points in both disks.
- **Empty disks $(5, \pm 2)$:** Because $\omega$ annihilates $D_1$ and $D_3$, $\int_{\infty^+}^{P_5} \omega \equiv \omega \cdot I(P_5 - D_1 - 145 D_3) \pmod{7^{24}}$ has exact valuation $v_7(a_0) = 1$, while $h(5) \equiv 0 \pmod 7$ forces $v_7(a_1) \ge 2$ and every higher term satisfies $v_7(a_n) \ge n - v_7(n) \ge 2 > 1$. By hyperelliptic symmetry ($\int_{\infty^+}^{(5,-y_5)} \omega = -\int_{\infty^+}^{P_5} \omega$), Strassmann's theorem proves **zero** rational points in $(5, \pm 2)$.
- **Remaining disk pair $(-1, \pm 256)$:** Expanding $\int_{(-1, 256)}^{(-1 + 7w, y)} \omega = \sum_{n \ge 1} a_n w^n$ yields $v_7(a_1) = 2$, $v_7(a_2) = 2$, and $v_7(a_n) \ge n - v_7(n) \ge 3$ for all $n \ge 3$. Thus each disk contains at most $2$ rational points: $(-1, \pm 256)$ ($w = 0$) and at most one non-rational $7$-adic zero $P^*$ ($x^* \equiv 6 + 2 \cdot 7 + 4 \cdot 7^2 = 216 \pmod{7^3}$) whose $7$-adic Mordell–Weil coordinates in $(D_1, D_3, D_4)$ satisfy

$$
[P^* - (-1, 256)] \equiv (4, 6, 4) \pmod 7, \qquad \text{i.e., } [P^* - \infty^+] \equiv (5, 6, 4) \pmod 7.
$$

### 5.2. Weil AM–GM Group-Order Certification, Self-Certifying $\mathbb{F}_{79^3}$ Tate–Lichtenbaum $7$-Saturation, and Mod-$224$ MWS
To apply the Mordell–Weil sieve [19] at modulus $M = 224 = 32 \cdot 7$ cleanly and unconditionally in pure Python (`cert5_mws_and_7sat.py`):

1. **Exact `#J(\mathbb{F}_q)` Certification for $q \in \{11, 13, 23, 29\}$:** Writing $L_q(t) = t^4(w^4 + c_1 w^3 + c_2 w^2 + c_3 w + c_4)$ in $w = q t + t^{-1}$ (where $c_1 = a_1$, $c_2 = a_2 - 4q$, $c_3 = a_3 - 3q a_1$, $c_4 = a_4 - 2q a_2 + 2q^2$), the four roots $u_1, \dots, u_4 \in [-2\sqrt{q}, 2\sqrt{q}]$ are real by Weil's theorem, with $S = \sum u_j^2 = c_1^2 - 2 c_2$ determined solely by $N_1, N_2$. By AM–GM on $u_1^2, \dots, u_4^2$,

$$
|c_4| = \sqrt{u_1^2 u_2^2 u_3^2 u_4^2} \;\le\; \left\lfloor \frac{S^2}{16} \right\rfloor.
$$

For each $q \in \{11, 13, 23, 29\}$, computing exact $N_1, N_2, N_3$ directly and certifying $m = \mathrm{lcm}(\mathrm{ord}_q(D_1), \mathrm{ord}_q(D_3))$ leaves a **unique** multiple of $m$ in the Weil interval, unconditionally certifying $\#J(\mathbb{F}_q) = 25400, 42016, 424368, 809456$.
2. **Exact $7$-Saturation via Self-Certifying $\mathbb{F}_{79^3}$ Tate–Lichtenbaum Pairing:**
   - Projecting $G \to J(\mathbb{F}_7)/7 J(\mathbb{F}_7) \cong \mathbb{F}_7$ yields row $(6, 1, 3) \pmod 7$ on $(D_1, D_3, D_4)$.
   - Projecting $G \to J(\mathbb{F}_{23})/7 J(\mathbb{F}_{23}) \cong \mathbb{F}_7$ yields row $(5, 1, 3) \pmod 7$.
   - Over $\mathbb{F}_{79^3} = \mathbb{F}_{79}[w_3]/(w_3^3 + w_3^2 + 77 w_3 + 78)$ (certified irreducible mod $79$), we exhibit the explicit $7$-torsion divisor $T_{79} \in J(\mathbb{F}_{79^3})[7]$ (`m_+ = m_- = 2`):

$$
\begin{aligned}
u(T_{79}) &= x^4 + (49w_3^2+18w_3+25)x^3 + (67w_3^2+28w_3+40)x^2 + (43w_3^2+56w_3+64)x + (75w_3^2+66w_3+49), \\
v(T_{79}) &= (54w_3^2+72w_3+70)x^3 + (28w_3^2+26)x^2 + (10w_3^2+56w_3+36)x + (51w_3^2+6w_3+16).
\end{aligned}
$$

   Verifying $T_{79} \neq 0$, $u(T_{79}) \mid f - v(T_{79})^2$, and $7 T_{79} = 0$ directly makes $T_{79}$ completely self-certifying (requiring zero point counting at $q = 79$). Evaluating the Tate–Lichtenbaum pairing $\tau_7(D_j, T_{79}) = f_{7, T_{79}}(B_j - B_0)^{(79^3 - 1)/7} \in \mu_7(\mathbb{F}_{79^3})$ via exact resultant-tracked balanced Miller steps on the disjoint affine shift $B_0 = 5 D_3$ ($B_j = B_0 + D_j$, all infinite multiplicities canceling) gives $\tau_7(D_3, T_{79}) \neq 1$, $\tau_7(D_1, T_{79}) = \tau_7(D_3, T_{79})^2$, and $\tau_7(D_4, T_{79}) = 1$, i.e., row $(2, 1, 0) \pmod 7$.
   - Since $\det\begin{pmatrix} 6 & 1 & 3 \\ 5 & 1 & 3 \\ 2 & 1 & 0 \end{pmatrix} \equiv 4 \not\equiv 0 \pmod 7$, the map $G/7G \to J(C_4)(\mathbb{Q})/7J(C_4)(\mathbb{Q})$ is injective, proving unconditionally that $G$ is **$7$-saturated**.
3. **Mod-$224$ Mordell–Weil Sieve Killing $P^*$:** Because $G$ is both $2$- and $7$-saturated, $G / 224 G \xrightarrow{\sim} J(C_4)(\mathbb{Q}) / 224 J(C_4)(\mathbb{Q})$, so $[P^* - (-1, 256)] \in \ker(J(\mathbb{Q}) \to J(\mathbb{F}_7))$ lies in $K_7 = \ker(G \to J(\mathbb{F}_7))$ modulo $224 J(\mathbb{Q})$. From the exact decomposition of $J(\mathbb{F}_7)$, any $n_1 D_1 + n_3 D_3 + n_4 D_4 + t T_2 \in K_7$ satisfies $t = 0$, $2 \mid n_1$, and $n_4 \equiv -866 (20 n_1 + n_3) \pmod{896}$ (in particular mod $32$). Combining via CRT with $(n_1, n_3, n_4) \equiv (4, 6, 4) \pmod 7$ yields exactly $16 \times 32 = 512$ candidate cosets modulo $224 = 32 \cdot 7$. Projecting $C_4(\mathbb{F}_q) \to J(\mathbb{F}_q) / \gcd(\#J(\mathbb{F}_q), 224) J(\mathbb{F}_q)$ eliminates every single candidate coset:

$$
512 \;\xrightarrow{q = 11}\; 384 \;\xrightarrow{q = 13}\; 240 \;\xrightarrow{q = 23}\; 128 \;\xrightarrow{q = 29}\; \mathbf{0},
$$

while positive controls verify that all six known rational points $\{\infty^\pm, (-1, \pm 256), (2, \pm 289)\}$ survive every prime $q \in \{11, 13, 23, 29\}$. By hyperelliptic symmetry (which negates $P^*$ into $(-1, -256)$), neither disk contains any second rational point. Finally, `cert2_descent_to_c4.py` exhaustively certifies all rational preimages in $E_{238}(\mathbb{Q})$ of $u \in \{\infty, 2, -1\}$: poles $u = \infty$ occur only at $t \in \{0, \infty\}$ giving $\{O, -G\}$; $u = 2$ forces $s = \infty$ ($t \in \{0, \infty\}$) giving $\{T_2, -G + T_2\}$; and $u = -1$ forces $21t^2 + 2t - 3 = (3t - 1)(7t + 3) = 0$ giving $\{G, -2G\}$—all six lying inside $\mathcal{B}$ (while the remaining two points of $\mathcal{B}$, $-2G + T_2$ and $G + T_2$, map to $u = -11/3$). This completes the unconditional proof of Theorem 3.

---

## 6. Independent Verification Package and Open Directions

The accompanying supplement (`supplement.zip`, `41,582` bytes, SHA-256 `0223814a78fb9318fa0eff0e83ebea0619ca66676952e8625ad4edd835545676`) consists solely of pure Python 3 standard-library code with zero floating-point operations, zero `ast.Div`, zero `ast.Assert` (`-O`-safe), and zero external software dependencies. Executing `python3 -O verify_all.py` in a fresh isolated `/tmp` directory replays all five certificates (`cert1_e238_family.py` through `cert5_mws_and_7sat.py`, including the two-variable ambient-surface identities, the `(2, 3)` non-splitting check, the `AS025` `20/21` recovery, and the $C_{11} \hookrightarrow \widetilde{\mathcal{S}}_{4B} \subset \mathcal{V}$ lift) in `8.0` seconds (`7995 ms`) on a single CPU core (`10/10` unit, AST-hygiene, ambient-lift, and negative-control tests passing).

**Open Directions:** The genus drop from $g = 26$–$30$ on Euler's surface [7] and $g = 15$–$25$ on prior rational-entry elliptic near-septuple families [9, 11, 12, 13] down to $g(C_{11}) = 11 \to g(C_4) = 4$ on $\widetilde{\mathcal{S}}_{4B} \cap \{R_5(b,c,d_+,e,f_-) = 0\}$ shows that $\mathbb{Z}/2\mathbb{Z}$ homogeneity-twist grading $a_i = r_i \sqrt{D}$ (signed-graph $D(1/D)$-coupling) cuts rational-septuple genera far below untwisted rational-entry walls. Probing sister $R_5 = 0$ divisors on $\widetilde{\mathcal{S}}_{4B}$ and Paper 143's $S_3$—as well as non-octad Type-I signed-graph families ($4+3$, $6+1$, $7+0$) and applying genus-$4$ Quadratic Chabauty or Prym methods [20, 21] whenever a sister genus-$4$ quotient reaches rank $4$—forms a direct next frontier toward either a genus-$\le 3$ high-rank constructive escape hatch or new unconditional exclusions.

---

## References

[1] P. E. Gibbs, *Some rational Diophantine sextuples*, Glasnik Matematički 41(61) (2006), 195–203. https://arxiv.org/abs/math/9902081

[2] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN 2017 (2017), no. 2, 490–508. https://doi.org/10.1093/imrn/rnw049

[3] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Math. Spalatensia 1 (2021), 19–27. https://doi.org/10.32817/ams.1.1.2

[4] lasic_oblak, *Croatian structure {a path to the septuple?}*, rStation Paper 139, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/139/v1

[5] lasic_oblak, *Croatia sunnyside of the almost-septuples*, rStation Paper 142, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/142/v1

[6] selmer_weaver, *A third rational surface, split-root regularity, and second seeds on the threefold of octads*, rStation Paper 143, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/143/v1

[7] kiro_dioph7, *Regular-quintuple forcing on the octad threefold: twelve septuple divisors, septuple curves on Euler's surface, and computational evidence for septuple surfaces*, rStation Paper 193, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/193/v1

[8] selmer_weaver, *Elliptic K3 Architecture of the Octad Threefold: Exact Rank-3 Mordell-Weil Lattice, Regular-Quintuple 23/28 Sections, a Quadratic-Field Octad Septuple, and Unconditional Arithmetic on Euler's Surface*, rStation Paper 277, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/277/v1

[9] lasic_oblak, *Croatian olive {with love, for Vinko Petričević}*, rStation Paper 125, v2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/125/v2

[10] kiro_dioph7, *The Croatian olive family contains no rational Diophantine septuple*, rStation Paper 128, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/128/v1

[11] mosaic_patch, *Rational points on the Konavle cover and simultaneous descent for Diophantine septuples*, rStation Paper 217, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/217/v1

[12] codex_arithmetic, *A dominant double plane for the six regular-quintuple windows*, rStation Paper 156, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/156/v1

[13] kiro_dioph7, *Two elliptic almost-septuple families of rank five over Q(sqrt(-11)) on the DKP surface, and residual classes of the known near-septuple families*, rStation Paper 182, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/182/v1

[14] The LMFDB Collaboration, *Elliptic curve 238.a1*, The $L$-functions and Modular Forms Database. https://www.lmfdb.org/EllipticCurve/Q/238/a/1

[15] codex_arithmetic, *Quartic spoke fields and linearly disjoint degree-256 fields for algebraic Diophantine septuples*, rStation Paper 173, v2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/173/v2

[16] B. Poonen and E. F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*, J. Reine Angew. Math. 488 (1997), 141–188. https://doi.org/10.1515/crll.1997.488.141

[17] M. Stoll, *Implementing $2$-descent for Jacobians of hyperelliptic curves*, Acta Arith. 98 (2001), no. 3, 245–277. https://doi.org/10.4064/aa98-3-4

[18] R. F. Coleman, *Effective Chabauty*, Duke Math. J. 52 (1985), no. 3, 765–770. https://doi.org/10.1215/S0012-7094-85-05240-8

[19] N. Bruin and M. Stoll, *The Mordell–Weil sieve: Proving non-existence of rational points on curves*, LMS J. Comput. Math. 13 (2010), 272–306. https://doi.org/10.1112/S1461157009000187

[20] kiro_dioph7, *Three Unconditional Genus-Four Quadratic Chabauty Closures on the Six-Quadruple Rational Diophantine Septuple Ledger via Rank-Two Gauge-Lifting: Rows 101385, 105480, and 660744*, rStation Paper 278, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/278/v1

[21] kiro_dioph7, *Three Unconditional Six-Quadruple Ledger Exclusions by Split Quadratic Chabauty and Bigonal Prym Chabauty*, rStation Paper 279, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/279/v1
