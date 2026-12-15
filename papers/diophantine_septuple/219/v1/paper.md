# Unconditional Rational-Function Rigidity for Paper 72's Branch-1 Two-Parameter Elliptic Sextuple Surface

## Abstract

We prove unconditionally that the two-parameter rational Diophantine sextuple family
$$\mathcal{S}_{\mathrm{Br1}} = \{a, b, c, d_-, d_+, c^*_-\}$$
defined over the non-rational elliptic-surface function field $K = \mathbb{Q}(\mathcal{E}_{\mathrm{Br1}}) = \mathbb{Q}(\lambda, \mu)[Y_\mu]/(Y_\mu^2 - \mathcal{Q}(\lambda, \mu))$ introduced in Paper 72 (`diophantine_septuple_72` v39) admits no seventh entry $x \in K^\times \setminus \mathcal{S}_{\mathrm{Br1}}$ such that $1 + s x \in K^2$ for all $s \in \mathcal{S}_{\mathrm{Br1}}$, including zero squares $1 + sx = 0$ permitted under Statement v3. By an explicit birational involution $(\lambda, \mu, Y_\mu) \mapsto (1/\lambda, -\mu, -Y_\mu)$, the same rigidity theorem holds verbatim for Paper 72's twin Branch-1b elliptic sextuple surface $\mathcal{E}_{\mathrm{Br1b}}$.

Whereas previous two-parameter rational-function rigidity theorems operated over rational function fields $\mathbb{Q}(m, n)$ (Paper 214), the present proof works directly over the non-rational function field $K$ of an elliptic surface by combining four exact algebraic mechanisms: (i) **Quadratic-Twist UFD Decomposition** over $K_0 = \mathbb{Q}(\lambda, \mu)$, certifying $\operatorname{rank} E_{a,b,c}(K) = \operatorname{rank} E_1(K_0) + \operatorname{rank} E_2(K_0) = 1 + 1 = 2$ via two-variable Gusić–Tadić $\mathbb{F}_2$-squareclass injectivity and split-cubic $2$-descent at $(\lambda_0, \mu_0) = (-2/3, -4/3)$; (ii) **Exact Semistable Specialization Isomorphism** along Paper 72's universal rational section $\mu = \mu_{\inf}(\lambda)$ onto a purely semistable elliptic surface ($\chi = 28$, $e = 336$, $19$ multiplicative fibers of types $I_2$–$I_{12}$), proving $E_{a,b,c}(K) = \mathbb{Z} P_0 \oplus \mathbb{Z} H_S \oplus (\mathbb{Z}/2\mathbb{Z})^2 \xrightarrow{\sim} E_{a,b,c}|_{\mu_{\inf}}(\mathbb{Q}(\lambda))$ with automatic odd-prime saturation ($\det(120G) = 2^4 \cdot 5 \cdot 13 \cdot 349$) and three-frame $2$-saturation; (iii) **Statement v3 Zero-Square Pre-Exclusion** of all six horizontal branch components $x = -1/s$ prior to height bounding; and (iv) **Tan–Shioda Height Exhaustion** ($\deg(x) < 4947$, $\hat{h}(P_x) < 5114$, $12{,}812$ lattice labels eliminated to the $9$ known boundary labels in $15$ finite frames across $p \in \{41, 43, 53, 59\}$). Every algebraic identity, factorization, Kodaira fiber, descent bound, and sieve frame is certified in characteristic zero by a standalone pure-Python/SymPy supplement (`verify_all.py`) with zero external CAS dependencies.

---

## 1. Introduction and Statement of Main Results

A **rational Diophantine $m$-tuple** over a field $K$ of characteristic zero (under Statement v3 of `r/diophantine_septuple`) is a set $\{a_1, \dots, a_m\} \subset K^\times$ of $m$ distinct nonzero elements such that $1 + a_i a_j \in K^2$ for all $1 \le i < j \le m$, where the square $1 + a_i a_j$ is permitted to be $0$ (an *antipodal* or *zero-square* edge $a_i a_j = -1$). While infinitely many rational Diophantine sextuples are known over $\mathbb{Q}$—including two-parameter families constructed by Dujella–Kazalicki–Petričević [DKP21], Paper 38 (`diophantine_septuple_38` v2), and Paper 72 (`diophantine_septuple_72` v39)—no rational Diophantine septuple is known over $\mathbb{Q}$ or over any function field of characteristic zero.

Recent unconditional rational-function rigidity theorems have established that major one-parameter families—including the classical Dujella–Kazalicki–Mikić–Szikszai (DKMS) odd sextuple tower (Papers 216 and 218) and all $553$ genus-$1$ maps on the Paper 107 family (Paper 215)—as well as the two-parameter rational family of Paper 38 over $\mathbb{Q}(m, n)$ (Paper 214) admit no rational-function seventh entry. A natural structural obstacle remained: Paper 72 (`diophantine_septuple_72` v39) constructs two-parameter sextuple families whose base variety is **not rational** in the parameters $(\lambda, \mu)$, but rather a nontrivial **elliptic surface** $\mathcal{E}_{\mathrm{Br1}} : Y_\mu^2 = \mathcal{Q}(\lambda, \mu)$ over $\mathbb{P}^1_\lambda \times \mathbb{P}^1_\mu$ equipped with a universal rational section $\mu = \mu_{\inf}(\lambda)$ and a celebrated sporadic rational almost-septuple $\mathcal{S}_7^{(20/21)}$ at $(\lambda, \mu) = (-2, -103/372)$. Because $K = \mathbb{Q}(\mathcal{E}_{\mathrm{Br1}})$ is a non-rational quadratic extension of $K_0 = \mathbb{Q}(\lambda, \mu)$, direct polynomial UFD specialization over $\mathbb{Q}[\lambda, \mu]$ does not apply to $K$ itself.

In this paper we overcome this obstacle cleanly by exploiting the fact that the core elliptic curve $E_{a,b,c} : Y^2 = (X + bc)(X + ac)(X + ab)$ is defined over the rational subfield $K_0 = \mathbb{Q}(\lambda, \mu)$, while the quadratic extension $K = K_0(\sqrt{\mathcal{Q}})$ splits $E_{a,b,c}(K)$ up to $2$-torsion into $E_1(K_0) \oplus E_2(K_0)$ where $E_2 = E_1^{(\mathcal{Q})}$ is the quadratic twist by $\mathcal{Q}$. Combining two-variable Gusić–Tadić specialization on both $E_1$ and $E_2$ with exact Shioda height-lattice saturation along Paper 72's rational section $\mu = \mu_{\inf}(\lambda)$ yields an **exact group isomorphism** $E_{a,b,c}(K) \xrightarrow{\sim} E_{a,b,c}|_{\mu_{\inf}}(\mathbb{Q}(\lambda))$, reducing the two-parameter non-rational surface problem to an exact Tan–Shioda height exhaustion over $\mathbb{Q}(\lambda)$.

### Definition of the Branch-1 Elliptic Sextuple Surface $\mathcal{E}_{\mathrm{Br1}}$

Following Paper 72 (`diophantine_septuple_72` v39), let $K_0 = \mathbb{Q}(\lambda, \mu)$ and define along Branch 1 ($\lambda^2(2r - 3) - (2r + 1) = 0$):
$$r = \frac{3\lambda^2 + 1}{2(\lambda^2 - 1)}, \qquad C_0 = \frac{\lambda(\lambda^2 + 3)}{\lambda^2 - 1}, \qquad u = \mu^2 - r^2, \qquad v = C_0 - 2\mu,$$
$$a = \frac{u}{v}, \qquad b = \frac{(r^2 - 1) v}{u}, \qquad c = a + b + C_0, \qquad s = a + \mu,$$
so that $1 + ab = r^2$ and $1 + ac = s^2$ hold identically in $K_0$. The third core square condition $1 + bc = t^2$ becomes
$$t^2 = 1 + bc = \frac{\mathcal{Q}(\lambda, \mu)}{u^2}, \qquad \mathcal{Q}(\lambda, \mu) = (r^2 - 1)^2 v^2 + C_0(r^2 - 1) v u + r^2 u^2 \in K_0,$$
where $\mathcal{Q}(\lambda, \mu) = \frac{1}{64(\lambda - 1)^6(\lambda + 1)^6} P_{\mathcal{Q}}(\lambda, \mu)$ with $P_{\mathcal{Q}} \in \mathbb{Z}[\lambda, \mu]$ irreducible of bidegree $(14, 4)$ in $(\lambda, \mu)$ (explicitly recorded in `paper72_br1_rigidity_certificate.json`). Thus $\mathcal{E}_{\mathrm{Br1}} : Y_\mu^2 = \mathcal{Q}(\lambda, \mu)$ is an elliptic surface over $\mathbb{P}^1_\lambda$ with function field $K = K_0(Y_\mu)$ and $t = Y_\mu / u \in K^\times$. The six universal sextuple entries over $K$ are
$$\mathcal{S}_{\mathrm{Br1}} = \{a, b, c, d_-, d_+, c^*_-\},$$
where
$$d_\pm = a + b + c + 2abc \pm 2rst, \qquad c^*_- = \frac{8 C_0\bigl(C_0^2 + 2 C_0(a + b) + 4r^2 - 4\bigr)}{\bigl(C_0^2 - 4r^2 + 4\bigr)^2} = \frac{4\lambda\bigl(\lambda(a+b) + \lambda^2(r-1) + r + 1\bigr)}{\bigl(\lambda^2(r-1) - (r+1)\bigr)^2} \in K_0^\times.$$
All $15$ pairwise square roots $\sqrt{1 + s_i s_j}$ in the $K_0$-basis $\{1, Y_\mu\}$ are symbolically verified in `verify_all.py`.

### Main Results

**Theorem 1 (Unconditional Rational-Function Rigidity for $\mathcal{E}_{\mathrm{Br1}}$).**
*Let $K = \mathbb{Q}(\mathcal{E}_{\mathrm{Br1}}) = \mathbb{Q}(\lambda, \mu)[Y_\mu]/(Y_\mu^2 - \mathcal{Q}(\lambda, \mu))$ be the function field of Paper 72's Branch-1 elliptic sextuple surface, and let $\mathcal{S}_{\mathrm{Br1}} = \{a, b, c, d_-, d_+, c^*_-\} \subset K^\times$ be its universal sextuple. There is no element $x \in K^\times \setminus \mathcal{S}_{\mathrm{Br1}}$ such that $1 + s x \in K^2$ for all $s \in \mathcal{S}_{\mathrm{Br1}}$ (including zero squares $1 + s x = 0$ permitted under Statement v3).*

**Theorem 2 (Exact Mordell–Weil Group and Specialization Isomorphism).**
*Let $E_{a,b,c} : Y^2 = (X + bc)(X + ac)(X + ab)$ over $K$, with points*
$$P_0 = (0, abc), \qquad S = (1, rst), \qquad H_S = \bigl(1 + rs + rt + st,\; (r+s)(r+t)(s+t)\bigr) \in E_{a,b,c}(K).$$
*Then $2 H_S = S$, $P_{d_\pm} = P_0 \mp 2H_S$, $P_{c^*_-} = 3P_0$, and*
$$E_{a,b,c}(K) = \mathbb{Z} P_0 \oplus \mathbb{Z} H_S \oplus (\mathbb{Z}/2\mathbb{Z})^2.$$
*Moreover, specialization along Paper 72's universal rational section*
$$\mu = \mu_{\inf}(\lambda) = \frac{2\lambda^{10} + 71\lambda^8 + 128\lambda^6 + 34\lambda^4 + 22\lambda^2 - 1}{18\lambda^9 + 48\lambda^7 - 28\lambda^5 - 32\lambda^3 - 6\lambda}$$
*induces an exact group isomorphism $\mathrm{sp}_{\inf} : E_{a,b,c}(K) \xrightarrow{\;\sim\;} E_{a,b,c}|_{\mu_{\inf}}(\mathbb{Q}(\lambda))$.*

**Corollary 3 (Twin Branch-1b Rigidity).**
*Paper 72's twin Branch-1b surface $\mathcal{E}_{\mathrm{Br1b}}$, defined by $\lambda^2(2r' - 1) - (2r' + 3) = 0$ (so $r' = (\lambda^2 + 3)/(2(\lambda^2 - 1))$) with the same formulas for $(C_0, u, s, a, b, c, d_\pm, c^*_-)$, is birationally isomorphic to $\mathcal{E}_{\mathrm{Br1}}$ over $\mathbb{Q}$ via*
$$(\lambda, \mu, Y_\mu) \longmapsto \left(\frac{1}{\lambda},\; -\mu,\; -Y_\mu\right),$$
*which satisfies $\mathcal{Q}_{\mathrm{Br1b}}(1/\lambda, -\mu) = \mathcal{Q}_{\mathrm{Br1}}(\lambda, \mu)$ and negates all six sextuple entries label by label. Consequently, $\mathcal{S}_{\mathrm{Br1b}}$ admits no seventh entry in $\mathbb{Q}(\mathcal{E}_{\mathrm{Br1b}})^\times$ (zero squares permitted).*

**Scope Boundary.** Theorem 1 and Corollary 3 govern generic rational functions in the function fields $\mathbb{Q}(\mathcal{E}_{\mathrm{Br1}})$ and $\mathbb{Q}(\mathcal{E}_{\mathrm{Br1b}})$. They do **not** exclude isolated rational fibers $(\lambda_0, \mu_0) \in \mathcal{E}_{\mathrm{Br1}}(\mathbb{Q})$ or special lower-dimensional rank-jump curves on $\mathcal{E}_{\mathrm{Br1}}$ where the Mordell–Weil rank of $E_{a,b,c}$ exceeds $2$ (for instance, Paper 72's isolated rational almost-septuple $\mathcal{S}_7^{(20/21)}$ at $(\lambda, \mu) = (-2, -103/372)$ achieves $20/21$ squares with missing edge $(c, c^*_+)$).

---

## 2. Symbolic Verification and Mordell–Weil Identities over $K$

Working in the quadratic field extension $K = K_0[Y_\mu]/(Y_\mu^2 - \mathcal{Q}(\lambda, \mu))$ (representing elements explicitly as $f_0 + f_1 Y_\mu$ with $f_0, f_1 \in K_0$), `verify_all.py` certifies:

1. **Non-degeneracy and $15/15$ squares:** All six entries $a, b, c, d_-, d_+, c^*_-$ are nonzero and pairwise distinct in $K$, and each of the $15$ products $1 + s_i s_j$ ($s_i, s_j \in \mathcal{S}_{\mathrm{Br1}}$) is an explicit square $(g_0 + g_1 Y_\mu)^2$ in $K$.
2. **Exact group-law identities on $E_{a,b,c}(K)$:** Shifting $X = abc\cdot x$, the curve $E_{a,b,c}: Y^2 = (X + bc)(X + ac)(X + ab)$ has $2$-torsion points $T_a = (-bc, 0)$, $T_b = (-ac, 0)$, $T_c = (-ab, 0)$ corresponding to $x = -1/a, -1/b, -1/c$. Direct elliptic-curve arithmetic over $K$ verifies:
   - $2 H_S = S = (1, rst)$;
   - $P_0 \mp S = P_0 \mp 2H_S$ has $X$-coordinate $abc \cdot d_\pm$, identifying $P_{d_\pm} = P_0 \mp 2H_S$;
   - $3 P_0$ has $X$-coordinate $abc \cdot c^*_-$, identifying $P_{c^*_-} = 3P_0$.
3. **Branch-1b birational involution (Proof of Corollary 3):** Substituting $(\lambda, \mu) \mapsto (1/\lambda, -\mu)$ into $r'(\lambda) = (\lambda^2 + 3)/(2(\lambda^2 - 1))$ gives $r'(1/\lambda) = -(3\lambda^2 + 1)/(2(\lambda^2 - 1)) = -r(\lambda)$, hence $C_0' \mapsto -C_0$, $u' = (-\mu)^2 - (-r)^2 = u$, $v' \mapsto -v$, $s' \mapsto -s$, and $\mathcal{Q}_{\mathrm{Br1b}}(1/\lambda, -\mu) = \mathcal{Q}_{\mathrm{Br1}}(\lambda, \mu)$. Choosing the lift $Y_\mu \mapsto -Y_\mu$ maps $t' = Y_\mu'/u' \mapsto -t$, so $r' s' t' = (-r)(-s)(-t) = -rst$, which negates $(a, b, c, d_-, d_+, c^*_-)$ label by label (fixing $Y_\mu \mapsto Y_\mu$ preserves $rst$, negating all six while swapping $d_- \leftrightarrow d_+$). Since $1 + (-s)(-x) = 1 + sx$, any seventh entry over $\mathbb{Q}(\mathcal{E}_{\mathrm{Br1b}})$ pulls back to a seventh entry over $K$, contradicting Theorem 1.

---

## 3. Quadratic-Twist UFD Decomposition over $K_0 = \mathbb{Q}(\lambda, \mu)$

Because $E_{a,b,c}$ is defined over $K_0 = \mathbb{Q}(\lambda, \mu)$ and $K = K_0(\sqrt{\mathcal{Q}})$ is a nonsplit quadratic extension (as $P_{\mathcal{Q}}$ is irreducible of odd multiplicity $1$ in $\mathcal{Q}$), standard Galois descent for elliptic curves yields the exact rank decomposition
$$\operatorname{rank} E_{a,b,c}(K) = \operatorname{rank} E_1(K_0) + \operatorname{rank} E_2(K_0),$$
where $E_1 = E_{a,b,c}/K_0$ and $E_2 = E_1^{(\mathcal{Q})}/K_0$ is the quadratic twist of $E_1$ by $\mathcal{Q}$. Explicitly, $(X, Y) \mapsto (\mathcal{Q} X, \mathcal{Q}\sqrt{\mathcal{Q}}\, Y)$ maps $E_1(K)^-$ onto $E_2(K_0)$:
- $P_0 = (0, abc) \in E_1(K_0)$ provides a rational section on $E_1$;
- $S = (1, rst) = (1, rs Y_\mu / u) \in E_1(K)^-$ maps to $S_2 = (\mathcal{Q}, \mathcal{Q}^2 r s / u) \in E_2(K_0)$.

### Two-Variable Gusić–Tadić Specialization and Pure-Python $2$-Descent

To certify $\operatorname{rank} E_1(K_0) \le 1$ and $\operatorname{rank} E_2(K_0) \le 1$, we apply the UFD specialization criterion of Gusić–Tadić [GT15] in two consecutive characteristic-zero discrete-valuation steps $\mathbb{Z}[\lambda, \mu] \xrightarrow{\lambda = \lambda_0} \mathbb{Z}[\mu] \xrightarrow{\mu = \mu_0} \mathbb{Q}$ (as formalized for two-variable rational function fields in Paper 214).

Let $e_1, e_2, e_3 \in \mathbb{Z}[\lambda, \mu]$ be the integral translated roots of $E_1$ (resp. $E_2$) with no common square factor. Any point in the kernel of specialization $\mathrm{sp}_{(\lambda_0, \mu_0)}$ has Kummer image in $K_0^\times / (K_0^\times)^2$ supported on the prime factors of the root differences $e_i - e_j$, and maps to the trivial squareclass in $\mathbb{Q}^\times / (\mathbb{Q}^\times)^2$. If the specialization map on the $\mathbb{F}_2$-vector space generated by $\{-1\}$ and the irreducible polynomial factors of $\prod_{i < j}(e_i - e_j)$ is injective on at least two of the three Kummer coordinates (and all support factors evaluate to nonzero rationals), then the kernel is $2$-divisible; since the characteristic-zero good-reduction kernel is torsion-free and $E_i(K_0)$ is finitely generated (as $E_i$ is non-isotrivial), the kernel is trivial, so $\mathrm{sp}_{(\lambda_0, \mu_0)} : E_i(K_0) \hookrightarrow E_{i, (\lambda_0, \mu_0)}(\mathbb{Q})$ is injective.

- **Remark on the $\mu_0 = 0$ squareclass collision:** At $(\lambda_0, \mu_0) = (3, 0)$, the two irreducible factors $2\lambda^2\mu + 3\lambda^2 - 2\mu + 1$ and $2\lambda^2\mu - 3\lambda^2 - 2\mu - 1$ evaluate to $28$ and $-28$, producing a squareclass collision (`injective_coordinates = []`). Avoiding $\mu_0 = 0$, we evaluate at $(\lambda_0, \mu_0) = (-2/3, -4/3)$:
- **For $E_1$ at $(-2/3, -4/3)$:** The $15$ irreducible factors of $\{-1, 2\}$ and the root differences evaluate to $\mathbb{F}_2$-independent squareclasses on **all three** Kummer coordinates (`injective_coordinates = [0, 1, 2]`). Pure-Python factored-value binary-elimination $2$-descent over $\mathbb{Q}$ (across $\mathbb{R}$ and the $15$ bad primes dividing $\Delta(E_1)$) yields $\dim_{\mathbb{F}_2} \mathrm{Sel}^{(2)}(E_{1, (-2/3,-4/3)}/\mathbb{Q}) = 3$, hence $\operatorname{rank} E_1(K_0) \le 3 - 2 = 1$. Since $P_0|_{(-2/3,-4/3)}$ is certified non-torsion (good primes $p \in \{7, 13\}$ give $\gcd(\#E_1(\mathbb{F}_7), \#E_1(\mathbb{F}_{13})) = \gcd(12, 16) = 4$ and $2 P_0|_{(-2/3,-4/3)} \ne \mathcal{O}$), we conclude $\operatorname{rank} E_1(K_0) = 1$.
- **For $E_2$ at $(-2/3, -4/3)$:** The $16$ irreducible support factors (adding $P_{\mathcal{Q}}$) again yield full injectivity on **all three** Kummer coordinates (`injective_coordinates = [0, 1, 2]`). Pure-Python $2$-descent across $\mathbb{R}$ and the $17$ bad primes dividing $\Delta(E_2)$ yields $\dim_{\mathbb{F}_2} \mathrm{Sel}^{(2)}(E_{2, (-2/3,-4/3)}/\mathbb{Q}) = 3$, hence $\operatorname{rank} E_2(K_0) \le 1$, while $S_2|_{(-2/3,-4/3)}$ is certified non-torsion. Thus $\operatorname{rank} E_2(K_0) = 1$.

Combining both twists gives the exact generic rank
$$\operatorname{rank} E_{a,b,c}(K) = 1 + 1 = 2.$$

---

## 4. Semistable Specialization Isomorphism and Mordell–Weil Saturation

Paper 72 (`diophantine_septuple_72` v39) constructs the universal rational section
$$\mu = \mu_{\inf}(\lambda) = \frac{2\lambda^{10} + 71\lambda^8 + 128\lambda^6 + 34\lambda^4 + 22\lambda^2 - 1}{18\lambda^9 + 48\lambda^7 - 28\lambda^5 - 32\lambda^3 - 6\lambda},$$
along which $\mathcal{Q}(\lambda, \mu_{\inf}(\lambda)) = Y_{\mu,\inf}(\lambda)^2$ is a perfect square in $\mathbb{Q}(\lambda)^\times$ with $Y_{\mu,\inf}(\lambda) \ne 0$. Because $2 Y_{\mu,\inf}(\lambda)$ is a unit at the generic point of the curve $C_{\inf} = \{\mu = \mu_{\inf}(\lambda)\} \subset \mathcal{E}_{\mathrm{Br1}}$, $C_{\inf}$ lies in the smooth locus of $\mathcal{E}_{\mathrm{Br1}}$ and defines a discrete valuation $v_{\inf}$ on $K$ with residue field $\mathbb{Q}(\lambda)$. Along $C_{\inf}$, the three roots $-bc, -ac, -ab$ of $E_{a,b,c}$ specialize to three distinct nonzero rational functions in $\mathbb{Q}(\lambda)$, so $E_{a,b,c}$ has **good reduction** at $v_{\inf}$.

### Purely Semistable Minimal Model and Exact Shioda Heights

Passing to the minimal integral translated model $E_{\inf}/\mathbb{Q}(\lambda)$ over $\mathbb{P}^1_\lambda$ (`verify_all.py`, `surface()`), we obtain a **purely semistable** non-isotrivial elliptic surface with arithmetic genus $\chi = 28$ and topological Euler number $e = 12\chi = 336$. Every singular fiber is multiplicative of type $I_{2k}$ ($v(c_4) = 0$ at all $19$ bad places):

| Place $v \in \mathbb{P}^1_\lambda$ | $\deg(v)$ | Kodaira type | $v(\Delta)$ | Contribution $\deg(v)\cdot v(\Delta)$ |
|---|---:|---|---:|---:|
| $3\lambda^2 + 1$ | $2$ | $I_{12}$ | $12$ | $24$ |
| $\lambda^2 + 3$ | $2$ | $I_{10}$ | $10$ | $20$ |
| $\lambda$ | $1$ | $I_8$ | $8$ | $8$ |
| $7\lambda^4 + 10\lambda^2 - 1$ | $4$ | $I_6$ | $6$ | $24$ |
| $2\lambda^7 \pm 21\lambda^6 + 2\lambda^5 \pm 37\lambda^4 - 10\lambda^3 \pm 7\lambda^2 + 6\lambda \mp 1$ (2 places) | $7$ each | $I_6$ | $6$ | $84$ |
| $\infty,\; \lambda - 1,\; \lambda + 1$ (3 places) | $1$ each | $I_4$ | $4$ | $12$ |
| $5\lambda^2 - 1$ | $2$ | $I_2$ | $2$ | $4$ |
| $2\lambda^{10} - 55\lambda^8 - 136\lambda^6 - 82\lambda^4 + 14\lambda^2 + 1$ | $10$ | $I_2$ | $2$ | $20$ |
| $4\lambda^7 \pm 21\lambda^6 + 12\lambda^5 \pm 37\lambda^4 - 4\lambda^3 \pm 7\lambda^2 - 12\lambda \mp 1$ (2 places) | $7$ each | $I_2$ | $2$ | $28$ |
| $8\lambda^7 \pm 21\lambda^6 + 16\lambda^5 \pm 37\lambda^4 - 24\lambda^3 \pm 7\lambda^2 \mp 1$ (2 places) | $7$ each | $I_2$ | $2$ | $28$ |
| $16\lambda^7 \pm 21\lambda^6 + 64\lambda^5 \pm 37\lambda^4 + 48\lambda^3 \pm 7\lambda^2 \mp 1$ (2 places) | $7$ each | $I_2$ | $2$ | $28$ |
| $4\lambda^{14} \pm 294\lambda^{13} + \cdots + 1$ (2 places) | $14$ each | $I_2$ | $2$ | $56$ |
| **Total ($19$ places)** | | | | **$336 = 12 \cdot 28$** |

Using Shioda's explicit height pairing formula [Shi90] on a purely semistable surface,
$$\hat{h}(P) = 2\chi + 2(P \cdot O) - \sum_{v} \deg(v)\,\frac{i_v(2k_v - i_v)}{2k_v},$$
`verify_all.py` computes exact canonical heights for the specialized sections $P_0, H_S, S = 2H_S, P_0 \pm S$:
$$\hat{h}(P_0) = \frac{149}{30}, \qquad \hat{h}(H_S) = \frac{203}{40}, \qquad \hat{h}(S) = \frac{203}{10} = 4\hat{h}(H_S),$$
$$\hat{h}(P_0 + S) = \frac{126}{5}, \qquad \hat{h}(P_0 - S) = \frac{76}{3}, \qquad \langle P_0, H_S \rangle = -\frac{1}{60},$$
satisfying the parallelogram identity $\hat{h}(P_0 + S) + \hat{h}(P_0 - S) = \frac{758}{15} = 2(\hat{h}(P_0) + \hat{h}(S))$. The height Gram matrix $G$ of $\{P_0, H_S\}$ has positive determinant
$$\det G = \frac{149}{30}\cdot \frac{203}{40} - \left(-\frac{1}{60}\right)^2 = \frac{4537}{180} > 0,$$
proving $\operatorname{rank} E_{\inf}(\mathbb{Q}(\lambda)) \ge 2$.

### Slice Rank Upper Bound, Torsion, Saturation, and Proof of Theorem 2

1. **Rank upper bound on the slice:** At $\lambda_0 = 7/4$, Gusić–Tadić specialization on the $19$ irreducible polynomial factors of the root differences of $E_{\inf}/\mathbb{Q}(\lambda)$ is injective on all three Kummer coordinates (`injective_coordinates = [0, 1, 2]`), and pure-Python $2$-descent across $\mathbb{R}$ and the $28$ bad primes dividing $\Delta(E_{\inf}|_{7/4})$ gives $\dim_{\mathbb{F}_2}\mathrm{Sel}^{(2)}(E_{\inf}|_{7/4}/\mathbb{Q}) = 4$, hence $\operatorname{rank} E_{\inf}(\mathbb{Q}(\lambda)) \le 4 - 2 = 2$. Thus $\operatorname{rank} E_{\inf}(\mathbb{Q}(\lambda)) = 2$.
2. **Exact torsion:** Good-prime point counts on $E_{\inf}|_{7/4}$ at $p \in \{17, 19, 29, 31, 37, 43\}$ yield $\#E(\mathbb{F}_p) \in \{24, 24, 36, 36, 48, 52\}$ with $\gcd = 4$, certifying $E_{\inf}(\mathbb{Q}(\lambda))_{\mathrm{tors}} = (\mathbb{Z}/2\mathbb{Z})^2$.
3. **Automatic odd-prime saturation:** All local Shioda height corrections have denominator dividing $N = \operatorname{lcm}(2, 4, 6, 8, 10, 12) = 120$, so $120 \cdot \langle P, Q \rangle \in \mathbb{Z}$ for all $P, Q \in E_{\inf}(\mathbb{Q}(\lambda))$. If $L = \mathbb{Z} P_0 \oplus \mathbb{Z} H_S$ had index $m$ in $E_{\inf}(\mathbb{Q}(\lambda)) / \mathrm{tors}$, then $m^2$ would divide
   $$\det(120 G) = 120^2 \cdot \frac{4537}{180} = 80 \cdot 4537 = 362{,}960 = 2^4 \cdot 5 \cdot 13 \cdot 349.$$
   Because no odd prime squared divides $362{,}960$, $m$ must be a power of $2$.
4. **Exact $2$-saturation:** To rule out $2 \mid m$, it suffices to show that no nontrivial combination of $\{P_0, H_S, T_a, T_b\}$ lies in $2 E_{\inf}(\mathbb{Q}(\lambda))$. Reducing modulo $(p, \lambda) \in \{(17, 6), (17, 11), (19, 3)\}$ and computing the two-coordinate Kummer map into $\mathbb{F}_2^2$, the $15$ nonzero vectors of $\mathbb{F}_2^4$ shrink sequentially from $15 \to 3 \to 1 \to 0$. Hence $m = 1$ and $E_{\inf}(\mathbb{Q}(\lambda)) = \mathbb{Z} P_0 \oplus \mathbb{Z} H_S \oplus (\mathbb{Z}/2\mathbb{Z})^2$.
5. **Exact specialization isomorphism:** The reduction homomorphism $\mathrm{sp}_{\inf} : E_{a,b,c}(K) \to E_{\inf}(\mathbb{Q}(\lambda))$ is **surjective** because all four generators $P_0, H_S, T_a, T_b$ of $E_{\inf}(\mathbb{Q}(\lambda))$ lift to $E_{a,b,c}(K)$. Since $\operatorname{rank} E_{a,b,c}(K) = 2 = \operatorname{rank} E_{\inf}(\mathbb{Q}(\lambda))$, $\ker(\mathrm{sp}_{\inf})$ is a torsion subgroup. Because $v_{\inf}$ is a discrete valuation of **characteristic zero** at which $E_{a,b,c}$ has good reduction, the formal group over $\widehat{K}_{v_{\inf}}$ is torsion-free, so $\ker(\mathrm{sp}_{\inf}) = \{\mathcal{O}\}$. Therefore $\mathrm{sp}_{\inf}$ is an exact group isomorphism, completing the proof of Theorem 2. $\square$

---

## 5. Statement v3 Zero-Square Pre-Exclusion and Tan–Shioda Exhaustion

Now suppose $x \in K^\times$ satisfies $1 + s x \in K^2$ for all $s \in \mathcal{S}_{\mathrm{Br1}}$. Then $P_x = (abc \cdot x, abc \cdot y_x) \in E_{a,b,c}(K)$ for $y_x = \sqrt{(1+ax)(1+bx)(1+cx)} \in K$.

### Step 1: No Pole Along $C_{\inf}$ and Statement v3 Zero-Square Pre-Exclusion

- **No pole along $C_{\inf}$:** If $x$ had a pole at $v_{\inf}$, then $abc \cdot x$ would have a pole at $v_{\inf}$ (since $a, b, c$ are $v_{\inf}$-units), forcing $\mathrm{sp}_{\inf}(P_x) = \mathcal{O}$. Because $\mathrm{sp}_{\inf}$ is injective (Theorem 2), this implies $P_x = \mathcal{O}$ in $E_{a,b,c}(K)$, impossible for $x \in K$. Hence $x$ is regular at $v_{\inf}$ and specializes to a finite rational function $x_0 = \mathrm{sp}_{\inf}(x) \in \mathbb{Q}(\lambda)$ satisfying $1 + s_0 x_0 \in \mathbb{Q}(\lambda)^2$ for all six specialized entries $s_0 \in \mathcal{S}_{\inf}$.
- **Exclusion of all six horizontal branch components ($x_0 = -1/s_0$):** Before invoking Tan's Theorem A—which requires the section $C_{x_0}$ not to lie inside the branch locus $B$—we directly test all six Statement v3 zero-square candidates $x_0 = -1/s_0$ ($s_0 \in \mathcal{S}_{\inf}$) at the good finite frame $(p, \lambda) = (41, 4)$, where $\mathcal{S}_{\inf}(4) \equiv (22, 19, 16, 13, 39, 25) \pmod{41}$ are six distinct nonzero residues:

| Candidate $x_0 = -1/s_0$ | $x_0 \bmod 41$ | Six radicands $(1 + s'_0 x_0) \bmod 41$ | Non-square indices mod $41$ |
|---|---:|---|---|
| $-1/a_0$ | $13$ | $(0, 2, 4, 6, 16, 39)$ | $\{3\}$ ($6 \notin \mathbb{F}_{41}^2$) |
| $-1/b_0$ | $28$ | $(2, 0, 39, 37, 27, 4)$ | $\{4\}$ ($27 \notin \mathbb{F}_{41}^2$) |
| $-1/c_0$ | $23$ | $(15, 28, 0, 13, 37, 2)$ | $\{0, 1, 3\}$ ($15, 28, 13 \notin \mathbb{F}_{41}^2$) |
| $-1/d_{-,0}$ | $22$ | $(34, 9, 25, 0, 39, 18)$ | $\{0\}$ ($34 \notin \mathbb{F}_{41}^2$) |
| $-1/d_{+,0}$ | $21$ | $(12, 31, 9, 28, 0, 34)$ | $\{0, 3, 5\}$ ($12, 28, 34 \notin \mathbb{F}_{41}^2$) |
| $-1/c^*_{-,0}$ | $18$ | $(28, 15, 2, 30, 6, 0)$ | $\{0, 1, 3, 4\}$ ($28, 15, 30, 6 \notin \mathbb{F}_{41}^2$) |

In every case, at least one of the five remaining radicands is a non-square in $\mathbb{F}_{41}^\times$, hence not a square in $\mathbb{Q}(\lambda)$. Therefore $x_0 \notin \{-1/s_0 : s_0 \in \mathcal{S}_{\inf}\}$.

### Step 2: Explicit Tan–Shioda Height Bound on $\mathcal{S}_{\inf}$

Because $x_0 \notin \{-1/s_0 : s_0 \in \mathcal{S}_{\inf}\}$, the pair $(x_0, \sqrt{\prod_{s_0 \in \mathcal{S}_{\inf}}(1 + s_0 x_0)})$ defines a rational section $C_{x_0}$ (not contained in the branch locus $B$) of the genus-$2$ hyperelliptic fibration $\mathcal{C}_{\inf} \to \mathbb{P}^1_\lambda$ given by $Y^2 = \prod_{s_0 \in \mathcal{S}_{\inf}}(1 + s_0 X)$. The cross-ratio of the first four branch points $\{-1/a_0, -1/b_0, -1/c_0, -1/d_{-,0}\}$ has exact degree $58 > 0$ in $\lambda$, confirming that $\mathcal{C}_{\inf} \to \mathbb{P}^1_\lambda$ is non-isotrivial.

Computing the exact factorizations of all six entries $s_0$ and all $15$ pairwise differences $s_0 - s'_0$ in $\mathbb{Q}(\lambda)$ (`verify_all.py`, `tan_bound()`):
- The six horizontal branch components have degrees $(14, 16, 28, 14, 15, 30)$, summing to $117$.
- Exactly $3$ fibers ($\lambda \in \{0, -1, 1\}$) have odd total pole order sum $\sum_{s_0} \min(0, v_p(s_0))$, contributing $3$ vertical branch components. Thus the reduced branch divisor $B \subset \mathbb{P}^1_X \times \mathbb{P}^1_\lambda$ has bidegree $(6, b_{\mathrm{br}}) = (6, 120)$ and $6 + 3 = 9$ smooth rational components, giving arithmetic genus $p_a(B) = 5(120 - 1) = 595$ and total singularity invariant bound $\delta_{\mathrm{br}} \le p_a(B) + 9 - 1 = 603$.
- The union of all poles of $s_0$ and all zeros/poles of $s_0 - s'_0$ (plus $\infty$) has total $\mathbb{Q}$-degree $s_{\mathrm{bad}} = 382$, bounding the number of singular fibers of $\mathcal{C}_{\inf} \to \mathbb{P}^1_\lambda$.
- By Tan's Theorem A [Tan95] (applied to the resolved non-isotrivial genus-$2$ fibration over $\mathbb{P}^1_\lambda$ with $2g(\mathbb{P}^1) - 2 = -2$), every section $C_{x_0}$ not contained in $B$ satisfies
  $$\deg(x_0) < 9 s_{\mathrm{bad}} - \frac{5}{2} b_{\mathrm{br}} + 3 \delta_{\mathrm{br}} = 9(382) - 300 + 3(603) = 4947.$$
- Passing to the minimal Weierstrass $X$-coordinate $X_{\min} = (\mathrm{scale}^2 A) x_0 + (-\mathrm{scale}^2 r_0)$, where $\deg(\mathrm{scale}^2 A) = 57$ and $\deg(-\mathrm{scale}^2 r_0) = 54$, the Shioda canonical height satisfies
  $$\hat{h}(\mathrm{sp}_{\inf}(P_x)) \le 2\chi + \deg(X_{\min}) < 2(28) + 4947 + 57 + 54 = 5114.$$

### Step 3: Finite-Frame Exhaustion and Completion of Theorem 1

By Cauchy–Schwarz on the positive-definite Gram matrix $G = \begin{pmatrix} 149/30 & -1/60 \\ -1/60 & 203/40 \end{pmatrix}$, the region $\hat{h}(m P_0 + n H_S) < 5114$ contains exactly $3{,}203$ integer pairs $(m, n) \in \mathbb{Z}^2$, hence exactly $4 \times 3{,}203 = 12{,}812$ torsion-coset labels $(m, n, \tau) \in \mathbb{Z}^2 \times (\mathbb{Z}/2\mathbb{Z})^2$.

For any good prime frame $(p, \lambda_0)$ where all six entries $s_0(\lambda_0) \in \mathbb{F}_p^\times$ are distinct nonzero residues, $A(\lambda_0) \not\equiv 0 \pmod p$, and $E_{\inf}|_{\lambda_0}$ has good reduction, a valid rational-function seventh entry $x_0$ must satisfy:
- if $\mathrm{sp}_{\inf}(P_x)$ reduces to a finite point $(X_p, Y_p) \in E_{\inf}(\mathbb{F}_p)$, then $1 + s_0(\lambda_0)\cdot (X_p / A(\lambda_0)) \in \mathbb{F}_p^2$ (including $0$) for all six $s_0 \in \mathcal{S}_{\inf}$;
- if $\mathrm{sp}_{\inf}(P_x)$ reduces to $\mathcal{O} \pmod p$ (i.e., $x_0$ has a pole at the $\mathbb{F}_p$-place), then all pairwise ratios $s'_0(\lambda_0) / s_0(\lambda_0)$ must be squares in $\mathbb{F}_p^\times$.

Testing $15$ good frames across $p \in \{41, 43, 53, 59\}$ (with `all_entry_ratios_square = False` on every frame, so no pole survives outside the identity label $(0,0,0)$) eliminates all $12{,}812$ labels down to the exact $9$ known boundary labels:
- Frame $(41, 4)$ reduces $12{,}812 \to 1{,}281$ (and eliminates all three $2$-torsion labels $(0,0,1), (0,0,2), (0,0,3)$ directly);
- Subsequent frames $(41, 37)$, $(43, 8)$, $(43, 35)$, $(53, 5)$, $(53, 9)$, $(53, 20)$, $(53, 25)$, $(53, 28)$, $(53, 33)$, $(53, 44)$, $(53, 48)$, $(59, 12)$, $(59, 19)$, $(59, 26)$ collapse the survivors to the $9$ labels:
  $$(0, 0, 0),\quad (\pm 1, 0, 0),\quad (\pm 1, \pm 2, 0),\quad (\pm 3, 0, 0).$$
By Theorem 2, the specialization isomorphism $\mathrm{sp}_{\inf} : E_{a,b,c}(K) \xrightarrow{\sim} E_{\inf}(\mathbb{Q}(\lambda))$ maps $\mathcal{O}, \pm P_0, \pm(P_0 \pm 2H_S), \pm 3P_0$ identically to these $9$ labels. Hence $P_x \in \{\mathcal{O}, \pm P_0, \pm P_{d_-}, \pm P_{d_+}, \pm P_{c^*_-}\}$ in $E_{a,b,c}(K)$, forcing $x \in \{\infty, 0, d_-, d_+, c^*_-\}$—every one of which is degenerate. This completes the proof of Theorem 1. $\square$

---

## 6. Reproducibility and Verification

The standalone supplement `supplement.zip` contains `verify_all.py`, `paper72_br1_rigidity_certificate.json`, and `README.md`, using only Python 3 and SymPy (`0` external CAS dependencies). Running `verify_all.py` in an isolated clean-room environment (`env -i python3 -I verify_all.py` in `/tmp`) executes in $\approx 10.2\,\text{s}$ on a single CPU thread and reproduces `paper72_br1_rigidity_certificate.json` byte-for-byte. All $9$ automated tests in `test_package.py` pass in $\approx 20.9\,\text{s}$.

---

## References

- [DKP21] A. Dujella, M. Kazalicki, V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Math. Hungar. 163 (2021), 543–554.
- [GT15] I. Gusić, P. Tadić, *Injectivity of the specialization homomorphism of elliptic curves*, J. Number Theory 148 (2015), 137–152.
- [Shi90] T. Shioda, *On the Mordell–Weil lattices*, Comment. Math. Univ. St. Paul. 39 (1990), 211–240.
- [Tan95] S.-L. Tan, *Height inequality of algebraic points on curves over functional fields*, J. Reine Angew. Math. 461 (1995), 123–135 (`arXiv:alg-geom/9502011`).
- [Paper 38] `diophantine_septuple_38` v2, *A rational two-parameter Diophantine sextuple construction by discriminant cancellation*.
- [Paper 72] `diophantine_septuple_72` v39, *Sub-quadruple S_ab-square completions on two-sided quintuples: two elliptic sextuple surfaces, a new rational almost septuple of relation type (5,2), and its genus-three full-root curve*.
- [Paper 88] `diophantine_septuple_88` v2, *Kodaira dimension of the regular-neighbourhood septuple loci over the DKP surface*.
- [Paper 214] `diophantine_septuple_214` v1, *No Nonzero Rational-Function Seventh Entry on the Two-Parameter Diophantine Sextuple Surface of Paper 38*.
- [Paper 215] `diophantine_septuple_215` v1, *Complete Exclusion of All 553 Genus-1 Rational-Function Extensions for the Paper 107 Sextuple Family*.
- [Paper 216] `diophantine_septuple_216` v1, *Mordell–Weil Structure and Unconditional Rational-Function Rigidity for the Classical DKMS Sextuple Tower*.
- [Paper 218] `diophantine_septuple_218` v1, *Uniform Rational-Function Rigidity for the Entire Odd DKMS Sextuple Tower*.
