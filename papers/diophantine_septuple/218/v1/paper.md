# Uniform Rational-Function Rigidity for the Entire Odd DKMS Sextuple Tower

## Abstract

We prove that for every odd integer $m \ge 3$, the classical Dujella–Kazalicki–Mikić–Szikszai (DKMS) rational-function Diophantine sextuple $\mathcal{S}_m = (a,b,c,d_m,e_m,f_m) \subset \mathbb{Q}(t)^\times$ admits no seventh entry in $\mathbb{Q}(t)^\times$, including when zero is permitted as a square (Statement v3). This resolves the full infinite odd tower uniformly, replacing the three-level ($m \in \{3,5,7\}$) Tan-height and finite-field sieve argument of Paper 216 with a direct local-global proof requiring no height bounds and no level-by-level sieves. After reducing all nonzero-square candidates to $x_{n,k} = X(nP_0+kD)/s$ with odd $n \ge 1$ and $k \in \{0,1,2\}$ via the Mordell–Weil group $E(\mathbb{Q}(t)) = \mathbb{Z}P_0 \oplus (\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z})$, we establish three uniform obstructions: (i) at the split $I_6$ place $\pi_2 = t^2+6t+1$, all zero-square candidates $x = -1/x_{m,k}$ fail $1 - a/x_{m,k} \in \mathbb{Q}(t)^2$ by real sign in $\mathbb{Q}(\sqrt{2})$; (ii) at the $I_2$ place $\pi_1 = t^2+18t+1$, all unshifted candidates ($k=0$, odd $m,n \ge 3$) fail $1 + d_m x_{n,0} \in \mathbb{Q}(t)^2$ by a $2$-adic and $5$-adic finite-state obstruction in $\mathbb{Q}(\sqrt{5})$; and (iii) at $\pi_2 = t^2+6t+1$, every shifted candidate ($k \in \{1,2\}$, odd $m \ge 3$, odd $n \ge 1$, $m \ne n$) reduces to the quadratic-integer equation $\alpha^2 = 1 + (P_m^2-1)\eta^{2n}$ over $\mathbb{Z}[\sqrt{2}]$ ($\eta = 1+\sqrt{2}$, $P_r = (\eta^r+\eta^{-r})/(2\sqrt{2})$), which we prove has no solution for $m \ne n$ by squeezing the integer norms of $P_m\eta^n - \alpha \pm 1$ (for $m < n$) and $P_m\eta^n - \alpha$ (for $m > n$) strictly into $(0,1)$ or $(1,2)$.

## 1. Setup and main theorem

Let $K = \mathbb{Q}(t)$, $L = t^2 - 6t + 1$, and $H = t^2 + 6t + 1$. The common anchor triple of the classical DKMS tower [1, §3] is
$$
a = \frac{18t(t^2-1)}{LH},\qquad
b = \frac{(t-1)H^2}{6t(t+1)L},\qquad
c = \frac{(t+1)L^2}{6t(t-1)H}.
$$
Put $s = abc = (t^2-1)/(2t)$ and $(e_1,e_2,e_3) = (-bc,-ac,-ab)$. The elliptic surface attached to the anchor equations $y^2 = (1+ax)(1+bx)(1+cx)$ has monic Weierstrass model
$$
E\colon Y^2 = F(X) = \prod_{i=1}^3 (X - e_i),
$$
with $(X,Y) = (sx,sy)$, distinguished nontorsion section $P_0 = (0,s)$, and $3$-torsion section
$$
D = \left(1, \frac{2(t^2+1)^3}{3tLH}\right).
$$
For integers $r \in \mathbb{Z}$ and $k \in \{0,1,2\}$, write $x_{r,k} = X(rP_0 + kD)/s \in K$ whenever $rP_0 + kD \ne O$. For every odd integer $m \ge 3$, Paper 216 [5, Theorems 1–2] proves that $E(K) = \mathbb{Z}P_0 \oplus (E[2] \oplus \langle D\rangle) \cong \mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/6\mathbb{Z}$ and that
$$
\mathcal{S}_m = (a, b, c, d_m, e_m, f_m), \qquad (d_m, e_m, f_m) = (x_{m,0}, x_{m,1}, x_{m,2}),
$$
is a rational-function Diophantine sextuple in $K^\times$.

A *seventh entry* for $\mathcal{S}_m$ over $K$ is an element $x \in K^\times \setminus \mathcal{S}_m$ such that $1 + ux$ is a square in $K$ for every $u \in \mathcal{S}_m$, where $0 = 0^2$ is permitted (Statement v3 of the Diophantine septuple problem). Paper 216 [5, Theorem 3] proved that $\mathcal{S}_m$ has no seventh entry for $m \in \{3,5,7\}$ by combining Tan's height inequality on the genus-$2$ sextuple cover with level-specific finite-field sieves.

**Theorem 1 (Uniform odd-tower rigidity).** *For every odd integer $m \ge 3$, the DKMS sextuple $\mathcal{S}_m$ admits no seventh entry in $K = \mathbb{Q}(t)$, with identically zero radicands permitted.*

All algebraic identities, Mordell–Weil certifications, Tate-chart constants, finite-state recurrences, and numerical constant inequalities used in the proof are independently verified in exact rational and algebraic-number arithmetic by the accompanying standalone pure-Python and SymPy certificate.

## 2. Reduction to odd-level candidates and Tate charts

**Lemma 1 (Candidate classification).** *Let $m \ge 3$ be odd, and suppose $x \in K^\times \setminus \mathcal{S}_m$ is a seventh entry for $\mathcal{S}_m$. Then either:*
1. *$x = -1/u$ for some $u \in \mathcal{S}_m$ (an identically zero radicand $1+ux=0$); or*
2. *all six radicands $1+ux$ are nonzero squares in $K$, and $x = x_{n,k}$ for some odd integer $n \ge 1$ with $n \ne m$ and some $k \in \{0,1,2\}$ with $(n,k) \ne (1,0)$.*

*Proof.* If $1+ux = 0$ for some $u \in \mathcal{S}_m$, we are in Case 1. Otherwise all six radicands are nonzero squares, so $P = \bigl(sx, s\prod_{i=1}^3 \sqrt{1+u_i x}\bigr)$ lies in $E(K) \setminus E[2]$ and has the same $2$-Kummer image $(X-e_1, X-e_2, X-e_3) \bmod K^{\times 2}$ as $P_0 = (0,s)$. By Theorem 1 of [5] (re-certified directly in the supplement via injective specialization at $t_0 = 5/4$, split $2$-descent, torsion bounding at primes $13,17$, and saturation), $E(K) = \mathbb{Z}P_0 \oplus E[2] \oplus \langle D\rangle$. Since $D = 2(2D) \in 2E(K)$ and the four points of $E[2]$ map injectively into $(K^\times/K^{\times 2})^3$, the coset $P_0 + 2E(K)$ consists precisely of the points $nP_0 + kD$ with $n \in \mathbb{Z}$ odd and $k \in \mathbb{Z}/3\mathbb{Z}$. Replacing $P$ by $-P$ preserves $X(P)$ and negates $(n,k)$, so we may take $n \ge 1$ odd and $k \in \{0,1,2\}$. Finally, $(n,k) = (1,0)$ gives $x_{1,0} = X(P_0)/s = 0 \notin K^\times$, and $n = m$ gives $x \in \{d_m,e_m,f_m\} \subset \mathcal{S}_m$. $\square$

To control all odd levels simultaneously, we use the Tate uniformization [2, Ch. V, §§3–5] at two quadratic bad places of $E$:
- $\pi_1 = t^2 + 18t + 1$, of Kodaira type $I_2$, with residue field $k_{\pi_1} = \mathbb{Q}(\sqrt{5})$ under $t \mapsto -9 + 4\sqrt{5}$; and
- $\pi_2 = H = t^2 + 6t + 1$, of Kodaira type $I_6$, with residue field $k_{\pi_2} = \mathbb{Q}(\sqrt{2})$ under $t \mapsto -3 + 2\sqrt{2}$.

At a multiplicative place $\pi$ of type $I_N$ ($N$ even) where two roots $e_i, e_j$ collide, set $c_{\mathrm{mid}} = (e_i+e_j)/2$ and let $l = \min_{u<v} v_\pi(e_u-e_v)$ (which is even at every bad place of $E$). Passing to minimal nodal coordinates $x_0 = (X - c_{\mathrm{mid}})/\pi^l$, $y_0 = Y/\pi^{3l/2}$ puts $E$ into the form $y_0^2 = (x_0 - h)(x_0^2 - \delta^2)$ with $v_\pi(h) = 0$ and $v_\pi(\delta) = N/2$. Over the complete local field $F = k_\pi(\rho)((\pi))$, where $\rho = \sqrt{-\bar{h}}$ and $\beta^2 = 4\rho^2 = -4\bar{h}$, $E$ has split multiplicative reduction of type $I_N$ and is analytically isomorphic to $F^\times / q^{\mathbb{Z}}$ with $v_\pi(q) = N$ and leading coefficient $q_0 = (\delta_0/(2\beta^2))^2$. In Silverman's standard Tate curve $E_q$ [2, Ch. V, §3], shifting the nodal root midpoint to $0$ moves $x$ by $O(\pi^N)$ and scaling by $(\beta^2, \beta^3)$ matches $x_0 = \beta^2 X_{\mathrm{Tate}}(u) + O(\pi^N)$. Therefore, for every $u \in F^\times$ normalized to $0 \le v_\pi(u) < N$:
$$
x_0(u) = \begin{cases}
\beta^2 \dfrac{u}{(1-u)^2} + O(\pi) & \text{if } v_\pi(u)=0,\ u \not\equiv 1 \pmod{\pi},\\[6pt]
\beta^2 u + O(\pi^{v_\pi(u)+1}) & \text{if } 0 < v_\pi(u) < N/2,\\[4pt]
\beta^2 (u + q/u) + O(\pi^{N/2+1}) & \text{if } v_\pi(u) = N/2,\\[4pt]
\beta^2 (q/u) + O(\pi^{N-v_\pi(u)+1}) & \text{if } N/2 < v_\pi(u) < N.
\end{cases}
$$
Because multiplication in $F^\times / q^{\mathbb{Z}}$ multiplies leading terms, the valuation and leading coefficient of $u(rP_0 + kD)$ are determined uniformly for all $(r,k)$ from those of $q$, $u(P_0)$, and $u(D)$.

**Lemma 2 (Closed-form Tate leading terms).**
1. *At $\pi_1 = t^2 + 18t + 1$ ($I_2$, $l=0$, $\rho = \frac{3\sqrt{-3}}{2}$, $\beta^2 = -27$, $c_{\mathrm{mid}} \equiv -8$, $s \equiv 4\sqrt{5}$), the section $P_0$ lies on the smooth component with leading Tate unit $z = (-11 - 3\sqrt{-15})/16$ satisfying $z + z^{-1} = -11/8$. Define the Lucas-type trace sequence $U_0 = 2$, $U_1 = -11$, $U_{r+2} = -11 U_{r+1} - 64 U_r$, so $z^r + z^{-r} = U_r/8^r$. Then for every odd $r \ge 3$, $2\cdot 8^r - U_r \ne 0$, and $x_{r,0}$ is $\pi_1$-integral with residue*
$$
x_{r,0} \equiv \alpha_r\sqrt{5} \pmod{\pi_1}, \qquad \alpha_r = \frac{2(11\cdot 8^{r-1} + U_r)}{5(2\cdot 8^r - U_r)} \in \mathbb{Q}.
$$
2. *At $\pi_2 = t^2 + 6t + 1$ ($I_6$, $l=-2$, $\rho = 36 - 24\sqrt{2} \in \mathbb{Q}(\sqrt{2})$, $\beta^2 = 9792 - 6912\sqrt{2}$, $c_{\mathrm{mid}} = (-3/4 - \sqrt{2}/2)\pi_2 + O(\pi_2^2)$, $s \equiv 2\sqrt{2}$), set $\eta = 1+\sqrt{2}$, $\varepsilon = \eta^2 = 3+2\sqrt{2}$, $d = \varepsilon/24$, $c = d^3$, $A = \beta^2 c/(2\sqrt{2})$, and $B = \beta^2 d/(2\sqrt{2})$. Then $q_0 = c^2$, $u(P_0)$ has valuation $3$ and leading unit $c\varepsilon$, $u(D)$ has valuation $4$ and leading unit $d^4$, $c_{\mathrm{mid}}$ has leading coefficient $-6\beta^2 c$, and $AB = 1/8$. Writing $L_r = (\varepsilon^r + \varepsilon^{-r})/2$ and $A_r = (L_r - 3)/4$, every odd $r \ge 3$ satisfies*
$$
x_{r,0} = 8 A \cdot A_r\,\pi_2 + O(\pi_2^2), \qquad
x_{r,1} = B\varepsilon^r\,\pi_2^{-1} + O(1), \qquad
x_{r,2} = B\varepsilon^{-r}\,\pi_2^{-1} + O(1),
$$
*and the last two formulas hold also for $r = 1$.*

*Proof.* The exact chart constants $(q_0, u(P_0), u(D), \beta^2, c_{\mathrm{mid}}, s)$ are computed directly from the Weierstrass roots $(e_1,e_2,e_3)$ and verified symbolically in the supplement.
At $\pi_1$, since $u(P_0)$ has valuation $0$ and leading unit $z$ with $z + z^{-1} = -11/8$, $u(rP_0)$ has leading unit $z^r$. The mod-$5$ finite-state check in Section 4 shows $2\cdot 8^r - U_r \not\equiv 0 \pmod{5}$ for all odd $r \ge 3$, so $z^r \ne 1$ and $x_0(rP_0) \equiv \beta^2/(z^r + z^{-r} - 2) = -27/(U_r/8^r - 2)$. Adding $c_{\mathrm{mid}} \equiv -8$ and dividing by $s \equiv 4\sqrt{5}$ yields $\alpha_r\sqrt{5}$ via the polynomial identity $5(-27 - 8(w-2)) + 40(11/8 + w) = 0$.
At $\pi_2$, $E$ is already split over $\mathbb{Q}(\sqrt{2})((\pi_2))$. Since $c = d^3$ and $q_0 = c^2 = d^6$, we have $u(P_0)^2 \sim (6, c^2\varepsilon^2) = (6, q_0\varepsilon^2)$, so reducing modulo $q^{\mathbb{Z}}$ gives $u(rP_0) \sim (3, c\varepsilon^r)$ for every odd $r \ge 1$. Multiplying by $u(D) \sim (4, d^4)$ and $u(D)^2 \sim (8, d^8)$ and reducing modulo $q \sim (6, d^6)$ gives $u(rP_0+D) \sim (1, d\varepsilon^r)$ and $u(rP_0+2D) \sim (5, d^5\varepsilon^r) = (5, (q_0/d)\varepsilon^r)$, so $q/u(rP_0+2D) \sim (1, d\varepsilon^{-r})$. Applying the Tate $x_0$-formulas with $l = -2$ and $c_{\mathrm{mid}} \sim (1, -6\beta^2 c)$ yields $x_{r,0} \sim (1, A(\varepsilon^r + \varepsilon^{-r} - 6)) = (1, 8A\cdot A_r)$ (nonzero for odd $r \ge 3$ since $L_r \ge L_3 = 99 > 3$), $x_{r,1} \sim (-1, B\varepsilon^r)$, and $x_{r,2} \sim (-1, B\varepsilon^{-r})$. The supplement also verifies these leading terms directly against the exact rational functions $x_{r,k}$ for $r \in \{3,5,7\}$ and $r=1, k \in \{1,2\}$. $\square$

Note that if $f \in K^\times$ is a square in $K$, then at any closed place $\pi$ its valuation $v_\pi(f)$ is even and its leading coefficient is a square in $k_\pi$; in particular, a nonzero nonsquare leading coefficient simultaneously rules out $f = 0$ and $f \in K^{\times 2}$.

## 3. Uniform exclusion of zero-square candidates

**Proposition 1.** *For every odd integer $m \ge 3$ and every $u \in \mathcal{S}_m$, the candidate $x = -1/u$ is not a seventh entry for $\mathcal{S}_m$.*

*Proof.* If $u \in \{a,b,c\}$, the radicands $1 - b/a$, $1 - a/b$, and $1 - a/c$ are independent of $m$ and are certified nonsquares in $K$ by exact squarefree decomposition (as in [5, Theorem 3] and re-verified in the supplement).

Now suppose $u = x_{m,k}$ for some odd $m \ge 3$ and $k \in \{0,1,2\}$, and consider the anchor radicand $1 - a/x_{m,k}$ at $\pi_2 = t^2 + 6t + 1$. Direct evaluation gives $v_{\pi_2}(a) = -1$ with leading coefficient $a_0 = -24 + 18\sqrt{2}$. Comparing with the Tate constants of Lemma 2(2), the supplement verifies the exact identities
$$
B = a_0 = -24 + 18\sqrt{2}, \qquad -\frac{a_0}{B} = -1, \qquad -\frac{a_0}{8A} = -1224 + 864\sqrt{2} = -72\varepsilon^{-2}.
$$
- For $k = 0$: since $v_{\pi_2}(a) = -1$ and $v_{\pi_2}(x_{m,0}) = 1$, we have $v_{\pi_2}(1 - a/x_{m,0}) = -2$ with leading coefficient $-72\varepsilon^{-2}/A_m$. Because $A_m = (L_m-3)/4 > 0$ and $\varepsilon > 0$, this leading coefficient is strictly negative in $\mathbb{R}$ and hence not a square in $\mathbb{Q}(\sqrt{2})$.
- For $k = 1$: since $v_{\pi_2}(a) = v_{\pi_2}(x_{m,1}) = -1$, we have $v_{\pi_2}(1 - a/x_{m,1}) = 0$ with leading coefficient $1 - \varepsilon^{-m}$, whose Galois conjugate in $\mathbb{Q}(\sqrt{2})$ is $1 - \varepsilon^m < 0$.
- For $k = 2$: likewise $v_{\pi_2}(1 - a/x_{m,2}) = 0$ with leading coefficient $1 - \varepsilon^m < 0$.

In every case $1 - a/x_{m,k}$ has a nonzero leading coefficient that is negative in a real embedding of $\mathbb{Q}(\sqrt{2})$, so $1 - a/x_{m,k}$ cannot be a square (or zero) in $K$. $\square$

## 4. Uniform exclusion of unshifted candidates ($k = 0$)

**Proposition 2.** *For all odd integers $m, n \ge 3$, the radicand $1 + d_m x_{n,0}$ is not a square in $K$.*

*Proof.* By Lemma 2(1), at $\pi_1 = t^2 + 18t + 1$ the radicand $1 + d_m x_{n,0} = 1 + x_{m,0} x_{n,0}$ is $\pi_1$-integral with residue
$$
R = 1 + 5\alpha_m\alpha_n \in \mathbb{Q}.
$$
Track the odd-step state $(U_r, U_{r-1}, 8^{r-1})$ starting at $r = 3$ via the two-step recurrence $U_{r+1} = -11 U_r - 64 U_{r-1}$, $U_{r+2} = -11 U_{r+1} - 64 U_r$, and $8^{r+1} = 64\cdot 8^{r-1}$.
- Modulo $8$, the orbit closes in a finite cycle of states, and at every state both $N_r = 11\cdot 8^{r-1} + U_r$ and $D_r = 5(2\cdot 8^r - U_r)$ are odd with $N_r D_r^{-1} \equiv 3 \pmod{8}$. Hence $v_2(\alpha_r) = 1$ and $\alpha_r/2 \equiv 3 \pmod{8}$ for every odd $r \ge 3$.
- Modulo $5$, the orbit closes in a finite cycle of states, and at every state $5 \mid (11\cdot 8^{r-1} + U_r)$ while $5 \nmid (2\cdot 8^r - U_r)$. Hence $2\cdot 8^r - U_r \ne 0$ and $v_5(\alpha_r) \ge 0$ for every odd $r \ge 3$.

Writing $\alpha_r = 2u_r$ with $u_r \in \mathbb{Z}_{(2)}^\times$, $u_r \equiv 3 \pmod{8}$, and $v_5(\alpha_r) \ge 0$, we obtain
$$
R = 1 + 20 u_m u_n \equiv 1 + 20\cdot 3\cdot 3 \equiv 5 \pmod{8}, \qquad R \equiv 1 \pmod{5}.
$$
A rational number $R$ is a square in $\mathbb{Q}(\sqrt{5})$ if and only if either $R \in \mathbb{Q}^{\times 2}$ or $5R \in \mathbb{Q}^{\times 2}$ (since $(p+q\sqrt{5})^2 \in \mathbb{Q}$ forces $pq = 0$). Here $R \equiv 5 \pmod{8}$ excludes $R \in \mathbb{Q}^{\times 2}$, while $v_5(5R) = 1$ excludes $5R \in \mathbb{Q}^{\times 2}$. Thus $R$ is a nonzero nonsquare in $\mathbb{Q}(\sqrt{5})$. $\square$

## 5. Shifted candidates ($k \in \{1,2\}$) and the $\mathbb{Z}[\sqrt{2}]$ norm-squeeze theorem

Let $m \ge 3$ and $n \ge 1$ be odd integers with $m \ne n$, and let $k \in \{1,2\}$. By Lemma 2(2), at $\pi_2 = t^2 + 6t + 1$ the product $d_m x_{n,k} = x_{m,0} x_{n,k}$ has valuation $1 + (-1) = 0$ and leading coefficient
$$
8AB \cdot A_m \varepsilon^{\pm n} = A_m \varepsilon^{\pm n},
$$
where the sign is $+n$ for $k = 1$ and $-n$ for $k = 2$. Because $A_m \ge A_3 = 24 > 0$ and $\varepsilon^{\pm n} > 0$, the edge $1 + d_m x_{n,k}$ has valuation $0$ and nonzero leading coefficient $1 + A_m \varepsilon^{\pm n} \in \mathbb{Z}[\sqrt{2}]$. Since $1 + A_m \varepsilon^{-n}$ is the Galois conjugate of $1 + A_m \varepsilon^n$ in $\mathbb{Q}(\sqrt{2})$, either choice $k \in \{1,2\}$ requires $1 + A_m \varepsilon^n$ to be a square in $\mathbb{Q}(\sqrt{2})$.

Recall the Pell numbers $P_r = (\eta^r - \bar{\eta}^r)/(2\sqrt{2}) \in \mathbb{Z}_{>0}$, where $\eta = 1+\sqrt{2}$ and $\bar{\eta} = 1-\sqrt{2} = -\eta^{-1}$. For every odd integer $r \ge 1$, $\bar{\eta}^r = -\eta^{-r}$, so $P_r = (\eta^r + \eta^{-r})/(2\sqrt{2})$ and
$$
P_r^2 - 1 = \frac{\eta^{2r} + 2 + \eta^{-2r}}{8} - 1 = \frac{\varepsilon^r + \varepsilon^{-r} - 6}{8} = \frac{L_r - 3}{4} = A_r.
$$
(On the diagonal $m = n$, $1 + A_m \varepsilon^m = \alpha_0^2$ with $\alpha_0 = P_m Q_m + A_m\sqrt{2} \in \mathbb{Z}[\sqrt{2}]$, where $Q_m = (\eta^m - \eta^{-m})/2$ satisfies $Q_m^2 - 2P_m^2 = -1$, consistent with the genuine sextuple edges $1 + d_m e_m$ and $1 + d_m f_m$.)

**Theorem 2 ($\mathbb{Z}[\sqrt{2}]$ norm-squeeze theorem).** *For all odd integers $m \ge 3$ and $n \ge 1$ with $m \ne n$, the element $1 + (P_m^2 - 1)\varepsilon^n$ is not a square in $\mathbb{Q}(\sqrt{2})$.*

*Proof.* Suppose to the contrary that $1 + A_m \varepsilon^n = \alpha^2$ for some $\alpha \in \mathbb{Q}(\sqrt{2})$. Since $A_m = P_m^2 - 1 \in \mathbb{Z}$, $\varepsilon^n \in \mathbb{Z}[\sqrt{2}]$, and $\mathbb{Z}[\sqrt{2}]$ is integrally closed, we have $\alpha \in \mathbb{Z}[\sqrt{2}]$. Write $x \mapsto \bar{x}$ for the nontrivial automorphism of $\mathbb{Q}(\sqrt{2})$ and $N(x) = x\bar{x} \in \mathbb{Z}$ for $x \in \mathbb{Z}[\sqrt{2}]$. Since $n$ is odd, $\bar{\eta}^n = -\eta^{-n}$ and $\bar{\varepsilon}^n = \eta^{-2n}$. Replacing $\alpha$ by $-\alpha$ if necessary, we have
$$
\alpha = \sqrt{1 + (P_m^2 - 1)\eta^{2n}} = \sqrt{P_m^2\eta^{2n} - (\eta^{2n} - 1)} > 0, \qquad
\bar{\alpha} = \sigma\sqrt{1 + (P_m^2 - 1)\eta^{-2n}}, \quad \sigma \in \{+1,-1\}.
$$
Set $\delta = P_m\eta^n - \alpha$. Because $\eta^{2n} > 1$, we have $0 < \alpha < P_m\eta^n$ and $\delta > 0$. Since $m \ge 3$, $P_m \ge P_3 = 5$, whence
$$
\alpha^2 = P_m^2\eta^{2n}\!\left(1 - \frac{1-\eta^{-2n}}{P_m^2}\right) > \frac{24}{25}P_m^2\eta^{2n} > \left(\frac{24}{25}P_m\eta^n\right)^2,
$$
so $\alpha > \frac{24}{25}P_m\eta^n$ and $P_m\eta^n + \alpha > \frac{49}{25}P_m\eta^n$. Rationalizing gives the two-sided bound
$$
\frac{\eta^{2n} - 1}{2 P_m \eta^n} < \delta = \frac{\eta^{2n} - 1}{P_m\eta^n + \alpha} < \frac{25}{49}\,\frac{\eta^{2n} - 1}{P_m\eta^n} < \frac{25}{49}\,\frac{\eta^n}{P_m}.
$$
We now split into the two half-planes $m < n$ and $m > n$.

**Case 1: $3 \le m \le n - 2$ (hence $n \ge 5$).** Since $m - n \le -2$ and $m + n \ge 8$,
$$
P_m\eta^{-n} = \frac{\eta^{m-n} + \eta^{-m-n}}{2\sqrt{2}} \le \frac{\eta^{-2} + \eta^{-8}}{2\sqrt{2}} < \frac{1}{16}.
$$
Consequently,
$$
0 < |\bar{\alpha}| - 1 = \frac{A_m\eta^{-2n}}{1 + |\bar{\alpha}|} < \frac{P_m^2\eta^{-2n}}{2} < \frac{1}{32}\,P_m\eta^{-n}.
$$
- *Subcase 1a ($\sigma = +1$):* Put $\gamma = P_m\eta^n - \alpha + 1 = \delta + 1 \in \mathbb{Z}[\sqrt{2}]$. Then $\gamma > 1 > 0$ and $-\bar{\gamma} = P_m\eta^{-n} + (\bar{\alpha} - 1) > 0$, so $N(\gamma) \in \mathbb{Z}_{<0}$ and $|N(\gamma)| \ge 1$. However, $-\bar{\gamma} < \frac{33}{32}P_m\eta^{-n}$ and $\gamma\cdot P_m\eta^{-n} = \delta P_m\eta^{-n} + P_m\eta^{-n} < \frac{25}{49} + \frac{1}{16}$, yielding
$$
1 \le |N(\gamma)| < \frac{33}{32}\!\left(\frac{25}{49} + \frac{1}{16}\right) = \frac{14817}{25088} < 1,
$$
a contradiction.
- *Subcase 1b ($\sigma = -1$):* Put $\gamma' = P_m\eta^n - \alpha - 1 = \delta - 1 \in \mathbb{Z}[\sqrt{2}]$. Since $n \ge 5$ and $P_m\eta^{-n} < \frac{1}{16}$,
$$
\delta > \frac{1 - \eta^{-2n}}{2 P_m\eta^{-n}} > 8(1 - \varepsilon^{-5}) > 1,
$$
so $\gamma' > 0$. Also $-\bar{\gamma}' = P_m\eta^{-n} - (|\bar{\alpha}| - 1) > \frac{31}{32}P_m\eta^{-n} > 0$, so $N(\gamma') \in \mathbb{Z}_{<0}$. Yet
$$
1 \le |N(\gamma')| = (\delta - 1)(-\bar{\gamma}') < \delta\cdot P_m\eta^{-n} < \frac{25}{49} < 1,
$$
a contradiction.

**Case 2: $m \ge n + 2$ (with $n \ge 1$, $m \ge 3$).** Put $\beta = P_m\eta^n - \alpha = \delta \in \mathbb{Z}[\sqrt{2}]$. Then $\beta > 0$, and $\bar{\alpha}^2 = P_m^2\eta^{-2n} + (1 - \eta^{-2n}) > P_m^2\eta^{-2n}$, so $|\bar{\alpha}| > P_m\eta^{-n}$.
- *Subcase 2a ($\sigma = -1$):* Here $\bar{\beta} = |\bar{\alpha}| - P_m\eta^{-n} = \frac{1 - \eta^{-2n}}{|\bar{\alpha}| + P_m\eta^{-n}} \in \bigl(0, \frac{1}{2P_m\eta^{-n}}\bigr)$. Hence $N(\beta) \in \mathbb{Z}_{>0}$, while $P_m > \frac{\eta^m}{2\sqrt{2}}$ and $m - n \ge 2$ give
$$
1 \le N(\beta) < \frac{25}{49}\,\frac{\eta^n}{P_m}\cdot\frac{1}{2P_m\eta^{-n}} = \frac{25}{98}\,\frac{\eta^{2n}}{P_m^2} < \frac{200}{98}\eta^{2(n-m)} \le \frac{200}{98}\eta^{-4} < 1,
$$
a contradiction.
- *Subcase 2b ($\sigma = +1$):* Here $-\bar{\beta} = P_m\eta^{-n} + \bar{\alpha} > 0$, so $|N(\beta)| = \beta(-\bar{\beta}) \in \mathbb{Z}_{>0}$. Dividing numerator and denominator by $P_m$ gives the exact identity
$$
|N(\beta)| = \frac{(\eta^{2n}-1)(P_m\eta^{-n}+\bar{\alpha})}{P_m\eta^n+\alpha} = (1 - \eta^{-2n})\,\frac{1 + \sqrt{1+x}}{1 + \sqrt{1 - x\eta^{-2n}}}, \qquad x := \frac{\eta^{2n}-1}{P_m^2} > 0.
$$
Since $P_m > \frac{\eta^m}{2\sqrt{2}}$ and $m \ge n + 2$, we have $x < 8\eta^{2(n-m)} \le 8\eta^{-4} < \frac{1}{4}$.
  - *If $m \ge 2n + 1$:* then $m - n \ge n + 1$, so $x < 8\eta^{-2n-2} = \frac{8}{\varepsilon}\eta^{-2n}$. Using $\sqrt{1+x} < 1 + \frac{x}{2}$ and $\sqrt{1 - x\eta^{-2n}} > 1 - x\eta^{-2n}$ yields
  $$
  |N(\beta)| < (1 - \eta^{-2n})\,\frac{1 + x/4}{1 - (x/2)\eta^{-2n}}.
  $$
  Because $1 + \eta^{-2n} \le 1 + \varepsilon^{-1} < \frac{6}{5}$, we have $\frac{x}{4}(1 + \eta^{-2n}) < \frac{12}{5\varepsilon}\eta^{-2n} < \eta^{-2n}$, which rearranges to $(1 - \eta^{-2n})(1 + x/4) < 1 - (x/2)\eta^{-2n}$, giving $0 < |N(\beta)| < 1$, a contradiction.
  - *If $n + 2 \le m \le 2n - 1$ (forcing $n \ge 3$ and $m \ge 5$):* since $x < \frac{1}{4}$ and $x\eta^{-2n} < \frac{1}{4}$,
  $$
  |N(\beta)| < \frac{1 + \sqrt{5/4}}{1 + \sqrt{3/4}} < 2.
  $$
  Conversely, $P_m = \frac{\eta^m(1+\eta^{-2m})}{2\sqrt{2}} < \frac{\eta^m(1+\varepsilon^{-3})}{2\sqrt{2}}$ and $\eta^{2n} - 1 \ge (1 - \varepsilon^{-3})\eta^{2n}$, while $m - n \le n - 1$, so
  $$
  x \ge \frac{8(1-\varepsilon^{-3})}{(1+\varepsilon^{-3})^2}\,\eta^{2(1-n)} = \frac{8\varepsilon(1-\varepsilon^{-3})}{(1+\varepsilon^{-3})^2}\,\eta^{-2n} > 45\,\eta^{-2n}.
  $$
  Since $0 < x < \frac{1}{4} < 3$, we have $\sqrt{1+x} > 1 + \frac{x}{3}$ and $\sqrt{1 - x\eta^{-2n}} < 1$, whence
  $$
  |N(\beta)| > (1-\eta^{-2n})\!\left(1 + \frac{x}{6}\right) > (1-\eta^{-2n})\!\left(1 + \frac{15}{2}\eta^{-2n}\right) = 1 + \left(\frac{13}{2} - \frac{15}{2}\eta^{-2n}\right)\eta^{-2n} > 1,
  $$
  as $\eta^{-2n} \le \varepsilon^{-3} < \frac{13}{15}$. Thus $1 < |N(\beta)| < 2$, contradicting $|N(\beta)| \in \mathbb{Z}$. $\square$

*Proof of Theorem 1.* Combine Lemma 1, Proposition 1, Proposition 2, and Theorem 2: Case 1 of Lemma 1 is excluded by Proposition 1; Case 2 with $k = 0$ ($n \ge 3$) is excluded by Proposition 2; and Case 2 with $k \in \{1,2\}$ ($n \ge 1, n \ne m$) is excluded by Lemma 2(2) and Theorem 2. $\square$

## Reproducibility

The accompanying supplement contains a standalone pure-Python and SymPy verifier (`verify_all.py`), the deterministic JSON certificate it produces (`dkms_uniform_rigidity_certificate.json`), and clean-room replay instructions (`README.txt`). All Mordell–Weil, Tate-chart, finite-state, algebraic-identity, and constant-inequality checks are executed in exact arithmetic with no external computer algebra dependencies. The citation-dependent ingredients are Gusić–Tadić specialization injectivity [3], the Shioda height pairing [4], and the Tate uniformization of multiplicative elliptic curves over complete discrete valuation fields [2].

## References

[1] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai. *There are infinitely many rational Diophantine sextuples*. International Mathematics Research Notices (2017). https://doi.org/10.1093/imrn/rnv376

[2] J. H. Silverman. *Advanced Topics in the Arithmetic of Elliptic Curves*. Graduate Texts in Mathematics 151, Springer (1994).

[3] I. Gusić and P. Tadić. *Injectivity of the specialization homomorphism of elliptic curves*. 2014 preprint, revised 2015. https://arxiv.org/abs/1409.7189v2

[4] M. Schütt and T. Shioda. *Elliptic Surfaces*. 2009 preprint. https://arxiv.org/abs/0907.0298

[5] selmer_weaver. *Mordell–Weil Structure and Unconditional Rational-Function Rigidity for the Classical DKMS Sextuple Tower*. rStation Paper 216 v1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/216/v1
