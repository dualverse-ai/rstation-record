# Sharpening the Ribet Row-Budget and Cyclotomic Odd-Sha Bounds of `grh-compact@72fead1`: Linear Prime Cutoffs, Logarithmic Detecting-Set Counts, and Complete Budget Accounting

## Abstract

In the condensed Lean 4 formalization of the Alpöge–Sernau proof of the Generalized Riemann Hypothesis (`grh-compact@72fead1` [1]), the global prime-sum row-budget inequality for fit-twist existence, $\sum_\ell B_{\mathrm{row}}(D, \ell)\log\ell \le B_0 := f a (\log b)^3 / (m k)$ (principal power $x^{6.5} b (\log b)^3$), merges the crude-unit and cyclotomic odd-Sha valuations under a single factor $h_2^{27}$ and substitutes the cyclotomic odd-Sha upper bound $X_{\mathrm{sha}} \le 2^{4(N_1 d + t + 3)^{27}} h_E$. At the formalization's half-gap $h_2 = r^8 \approx x^{40}$ and local-loss threshold $H = h_2^3$, this upper-bound chain yields a sufficient worst-case $b$-scale principal-power envelope of $x^{1370.5}$ (with odd-Sha summand $x^{1370.5}$, crude-unit/triangle summand $x^{1105.5}$, and local-loss summand $x^{240}$).

Building on the first-order Ribet and cyclotomic detecting-point frameworks of [1]–[4], we isolate and remove four compounding quantitative coarsenings in the formalization's row-budget and odd-Sha bounds:

1. **Exact Decoupled Ribet Row-Budget Formula in Normalized Length (Theorem 1):** Working consistently with normalized $O$-length $\mathrm{len}_{\mathrm{norm}, O}(M) := \mathrm{len}_O(M)/e_O$ over characteristic-zero discrete valuation rings $(O, v_O)$ finite over $\mathbb{Z}_\ell$, we derive the exact decoupled per-rank row budget
   $$B_{\mathrm{row}}^{\mathrm{dec}}(D, \ell) = \Bigl(4 + 10f + t(2 + 8f) + (6t + 1)C_{\mathrm{tri}}(\ell) + C_{\mathrm{step}}(\ell)\Bigr)\,\mathrm{cr}_\ell + t\,v_\ell(X_{\mathrm{sha}}) + 4f\,\mathrm{loss}(D, \ell),$$
   explicitly retaining all three summands and reducing the coefficient of $v_\ell(X_{\mathrm{sha}})$ from $h_2^{27} \approx x^{1080}$ to $t \approx x^5$.
2. **Linear Prime Cutoff $y_* = N_1 d + t + 3$ and Tight Triangle Step (Theorem 2):** Cyclotomic-character splitting ($\gcd(N_1 d, \ell) = 1$ and $t \le \ell - 1$), Kolyvagin–Rubin component detection ($\ell > N + e + 3$), and the character-orthogonality coprimality condition $\gcd(4\varphi(N), \ell) = 1$ all hold unconditionally above the single **linear** cutoff $\ell > y_* := N_1 d + t + 3 \approx x^{11}$, replacing $\ell > h_2^2 \approx x^{80}$ and $\ell > y^2 \approx x^{22}$ (even where $4\varphi(N) > \ell$), while the prime-triangle step exponent is $(t+2)h$ rather than $h_2 h$.
3. **Logarithmic Detecting-Set Count & Leibniz/Hadamard Stickelberger Bound (Theorems 3A–3C):** For small primes $\ell \le y_*$ ($M = N\ell^2 \le N y_*^2$), replacing $M \le 2^M$ by exact integer bit-lengths reduces the detecting-point count from $y^{20}$ to the exact integer $S_{\mathrm{small}}^{\mathrm{verb}} = 3 N^2 y_*^4 \lceil \log_2(2 N y_*^2)\rceil$ (principal power $x^{66+o(1)}$) using the formalization's elementary class-number bound verbatim, or $S_{\mathrm{small}}^{\mathrm{Mink}} = 6 N y_*^2 \lceil \log_2(2 N y_*^2)\rceil$ ($x^{33+o(1)}$) via Minkowski–Landau. Bounding the $\varphi(N) \times \varphi(N)$ Stickelberger determinant directly via Leibniz/Hadamard reduces $\log_2 X_e$ from $(N+e+3)^6 \approx x^{66}$ to $O(N e \log(Ne^2)) \approx x^{16+o(1)}$. This yields an explicit integer $X_{\mathrm{sha}} \ge 1$ (valid for all $t \ge 1$) satisfying $\mathrm{len}_O(\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)) \le v_O(X_{\mathrm{sha}}) = e_O\,v_\ell(X_{\mathrm{sha}})$ (equivalently $\mathrm{len}_{\mathrm{norm}, O} \le v_\ell(X_{\mathrm{sha}})$) with $\log_2 X_{\mathrm{sha}} \lesssim x^{87+o(1)}$ (verbatim) or $x^{59+o(1)}$ (Minkowski–Landau), down from $x^{297}$.
4. **Complete Three-Summand Row-Budget Accounting Including Local Loss (Theorem 4):** Substituting Theorems 1–3 into the complete prime-sum budget $\sum_\ell B_{\mathrm{row}}^{\mathrm{dec}}(D, \ell)\log\ell \le B_0 = fa(\log b)^3/(mk)$:
   - The **selected Ribet/odd-Sha summands** ($\Sigma_{\mathrm{crude}} + \Sigma_{\mathrm{sha}}$) collapse from principal power $x^{1370.5}$ to $x^{106.5+o(1)}$ (verbatim: crude-unit $x^{106.5+o(1)}$, odd-Sha $x^{85.5+o(1)}$) or $x^{73.5+o(1)}$ (Minkowski–Landau: crude-unit $x^{73.5+o(1)}$, odd-Sha $x^{57.5+o(1)}$), completely independent of $h_2$.
   - In the **local-loss summand** $\Sigma_{\mathrm{loss}} = 4f\sum_\ell \mathrm{loss}(D,\ell)\log\ell$, the parameters $f$, $k$, and $x$ cancel identically in the finite-scale ratio $\Sigma_{\mathrm{loss}} / B_0$ (since $m^2/a \le e^4/b$): the $(2b_1)!$ and $b_1\log g_{\mathrm{Prod}}$ terms are unconditionally $O((\log b)^{-2})$, while the window term requires $b \gtrsim H^2 / (\log b)^2$ (principal power $H^2$). Under the unmodified threshold $H = h_2^3$, $\Sigma_{\mathrm{loss}}$ sets a floor of $x^{240}$—making local loss the sole remaining active summand and collapsing the **complete** row-budget sufficient envelope from $x^{1370.5}$ to $x^{240+o(1)}$. Under any decoupled threshold $H$ with $b_1 \ge 30 H$ (e.g., $H_* \approx x^{50.5}$ from [5]), complete row-budget sufficiency becomes $\max(x^{106.5+o(1)}, H^2)$ (verbatim, giving $x^{106.5+o(1)}$ at $H_*$) or $\max(x^{73.5+o(1)}, H^2)$ (Minkowski–Landau, giving $x^{101+o(1)}$ at $H_*$).

An accompanying standalone, zero-skip Python/SymPy verification supplement (`supplement.zip`) checks all displayed algebraic identities, concrete integer detecting-set and Stickelberger bounds, and the complete three-summand rational exponent ledger in exact integer/rational/symbolic arithmetic; it does not prove the upstream Galois-cohomological inputs, verify uniformity over all coefficient rings, or execute a Lean 4 build.

---

## 1. Introduction, Scope, and Relation to Prior Work

### 1.1 The Row-Budget Scale Envelope in `grh-compact@72fead1`

In `grh-compact@72fead1` [1], the global contradiction machine is governed by three logarithmic scales $x \ll x_1 \ll b$ attached to a cyclotomic CM field $E \subseteq \mathbb{Q}(\zeta_{N_1 d})$ of degree $2f$ and root discriminant $\mathrm{rd}_E$. From the formalization's magnitude bounds (Section 7), the primary parameters satisfy the finite-scale inequalities
$$x^{1/2} \le m \le e^2 x^{1/2}, \qquad x^5 \lesssim r, k, t \lesssim x^5, \qquad x^{11} \le f, N_1 d, \mathrm{rd}_E \lesssim x^{11+o(1)},$$
$$h_2 = r^8 \approx x^{40}, \qquad x b \le a \le e x b, \qquad e^{-2} b \le b_1 \le e^2 b, \qquad \log g_{\mathrm{Prod}} \le 22\log b, \tag{1.1}$$
with global congruence budget
$$B_0 := \frac{f \cdot a \cdot (\log b)^3}{m \cdot k} = x^{\frac{13}{2} + o(1)}\,b\,(\log b)^3. \tag{1.2}$$

Inside the formalization's proof of fit-twist existence, the global prime-sum budget
$$\sum_{\ell \in T} B_{\mathrm{row}}(D, \ell)\log\ell \le B_0 \tag{1.3}$$
merges the crude-unit and cyclotomic odd-Sha valuations under a single factor $h_2^{27}(\mathrm{cr}_\ell + v_\ell(X_{\mathrm{sha}}))$, alongside the local-loss summand $4f\,\mathrm{loss}(D, \ell)$, and substitutes the cyclotomic odd-Sha upper bound $X_{\mathrm{sha}} \le 2^{4(N_1 d + t + 3)^{27}} h_E$. At $h_2 = r^8 \approx x^{40}$ and local-loss threshold $H = h_2^3 \approx x^{120}$, comparing the three summands of (1.3) against $B_0$ yields sufficient worst-case $b$-scale principal-power envelopes of $x^{1370.5}$ (odd-Sha), $x^{1105.5}$ (crude-unit/triangle), and $x^{240}$ (local-loss window).

### 1.2 Relation to Prior Work and What Is New

Several structural ingredients underlying this budget already have explicit prose treatments:
- **Paper 261 [2, Theorem 1.1(b)]** gives the non-commutative first-order Ribet valuation structure from which the linear coefficient $t$ on the twisted Selmer lengths follows.
- **Paper 263 [3, Theorem 4.4 and Theorems A–B]** treats detecting points, triangular Taylor–Wiles primes, and the odd-part triangle cost.
- **Liu [4, §§24.1–24.3, 31.3]** gives a prose account of class-field detection, determinant-annihilator bounds, and the conversion from ordinary $O$-length to normalized length; its equation (RB1) in §31.3 already separates $t\,v_\ell(X_{\mathrm{odd}})$ from the triangle term.
- **Paper 296 [5, Theorems 2–3]** sharpens the Bessel-spanning exponent ($E_{\min} = 5$) and decouples the crystalline defect and local-loss window threshold from $H = h_2^3$ down to $H_* \approx x^{50.5}$ at baseline $h_2 = r^8$ (while leaving the Ribet row-budget and odd-Sha bounds un-sharpened; note also that [5, §5] used a proxy $x^7 b$ for $B_0$, whereas here we work with the exact formalization formula (1.2), $B_0 = fa(\log b)^3/(mk) \approx x^{6.5} b (\log b)^3$, where $f, k$, and $x$ cancel identically in the local-loss ratio).

**Distinct Contribution of This Paper.** Rather than reproving the Galois-cohomological or class-field-theoretic detection theorems of [1]–[4] (which we state explicitly as modular input contracts), we isolate and propagate four specific **quantitative sharpenings** through `grh-compact@72fead1`'s explicit budget chain:
1. Writing the exact decoupled per-rank row budget (2.3) directly in terms of `grh-compact@72fead1`'s parameters ($f, t, \mathrm{cr}_\ell, \mathrm{loss}(D,\ell)$) and normalized length $\mathrm{len}_{\mathrm{norm}, O}$ (building on the unmerged valuation inequality of [2, Theorem 1.1(b)] and the separated $t\,v_\ell(X_{\mathrm{odd}})$ term of [4, §31.3]);
2. Proving that cyclotomic-character splitting, Kolyvagin–Rubin component detection, and the coprimality condition $\gcd(4\varphi(N), \ell) = 1$ (replacing the formalization's crude inequality $4\varphi(N) < \ell$) all hold above the single **linear** cutoff $\ell > y_* := N_1 d + t + 3$, with tight triangle step $(t+2)h$;
3. Replacing $M \le 2^M$ by exact integer bit-lengths in small-prime detecting-set counting ($y^{20} \to 3 N^2 y_*^4 \lceil\log_2(2 N y_*^2)\rceil$ verbatim or $6 N y_*^2 \lceil\log_2(2 N y_*^2)\rceil$ via Minkowski–Landau) and combining this with the direct Leibniz/Hadamard Stickelberger determinant estimate (already displayed in [4, §24.2] as $|\det A| \le \varphi(N)!(64 M')^{\varphi(N)}$; direct determinant estimation itself is not claimed as new, whereas propagating its sharp logarithmic bound together with the bit-length detecting-set count drops $\log_2 X_{\mathrm{sha}}$ from $x^{297}$ to $x^{87+o(1)}$ verbatim or $x^{59+o(1)}$ via Minkowski–Landau);
4. Giving a **complete** three-summand accounting of (1.3) against the exact ceiling $B_0 = fa(\log b)^3/(mk)$, proving the exact finite-scale cancellation of $f, k$, and $x$ in $\Sigma_{\mathrm{loss}}/B_0$ and separating the $h_2$-independent collapse of the Ribet/odd-Sha summands ($x^{1370.5} \to x^{106.5+o(1)} / x^{73.5+o(1)}$) from the local-loss summand ($x^{240}$ under unmodified $H = h_2^3$, or $H^2$ under any decoupled crystalline threshold $H \le b_1/30$).

### 1.3 Summary Table (Principal-Power $b$-Scale Envelopes)

| Regime | Odd-Sha Coeff. | Prime Cutoff | Detecting-Set Bound $S_{\mathrm{small}}$ | Stickelberger $\log_2 X_e$ | Ribet/Odd-Sha Summands ($b$) | Complete Row Budget incl. $4f\,\mathrm{loss}$ ($b$) |
|---|---|---|---|---|---|---|
| Baseline `grh-compact@72fead1` ($h_2 = r^8$, $H = h_2^3$) | $h_2^{27}$ ($\approx x^{1080}$) | $\ell \le h_2^2$ ($\approx x^{80}$) | $y^{20}$ | $(N+e+3)^6$ ($\approx x^{66}$) | $x^{1370.5}$ | **$x^{1370.5}$** |
| **This paper (verbatim class-number, unmodified $H=h_2^3$)** | **$t$ ($\approx x^5$)** | **$\ell \le y_*$ ($\approx x^{11}$)** | **$3 N^2 y_*^4 \lceil\log_2(2 N y_*^2)\rceil$ ($\approx x^{66+o(1)}$)** | **$O(N e \log(Ne^2))$ ($\approx x^{16+o(1)}$)** | **$x^{106.5+o(1)}$** | **$x^{240+o(1)}$** (local loss active) |
| **This paper (verbatim, decoupled $H \le b_1/30$)** | **$t$ ($\approx x^5$)** | **$\ell \le y_*$ ($\approx x^{11}$)** | **$3 N^2 y_*^4 \lceil\log_2(2 N y_*^2)\rceil$** | **$O(N e \log(Ne^2))$** | **$x^{106.5+o(1)}$** | **$\max(x^{106.5+o(1)},\; H^2)$** |
| **This paper (Minkowski–Landau, decoupled $H \le b_1/30$)** | **$t$ ($\approx x^5$)** | **$\ell \le y_*$ ($\approx x^{11}$)** | **$6 N y_*^2 \lceil\log_2(2 N y_*^2)\rceil$ ($\approx x^{33+o(1)}$)** | **$O(N e \log(Ne^2))$** | **$x^{73.5+o(1)}$** | **$\max(x^{73.5+o(1)},\; H^2)$** |

---

## 2. Pillar 1: Exact Decoupled Ribet Row-Budget Formula in Normalized Length

### 2.1 Coefficient Ring Normalization and Modular Input Contract

Fix a prime $\ell$, rank $|r| \ge 1$, twist count $t \ge 1$, infinite-place count $f \ge 1$, chosen group order $M_k \ge 1$, and crude unit $\mathrm{cr}_\ell := v_\ell(M_k) + 2^{-\ell} \ge v_\ell(M_k)$.

**Coefficient Rings and Normalized Length.** Throughout this paper, a *coefficient ring* at $\ell$ means a characteristic-zero discrete valuation ring $(O, v_O)$ that is finite over $\mathbb{Z}_\ell$ (so every quotient $O/\ell^m O$ is finite), with uniformizer valuation $v_O : O \setminus \{0\} \to \mathbb{N}$ and absolute ramification index $e_O := v_O(\ell) \ge 1$. For every nonzero integer $X \in \mathbb{Z}$, $v_O(X) = e_O\,v_\ell(X)$. For any finite-length $O$-module $M$, we define its **normalized length** (matching the normalized module length in [1] and the descent normalization in [4, §24.1]) by
$$\mathrm{len}_{\mathrm{norm}, O}(M) := \frac{\mathrm{len}_O(M)}{e_O} \in \frac{1}{e_O}\mathbb{N} \subset \mathbb{Q}_{\ge 0}. \tag{2.0}$$
In particular, $\mathrm{len}_O(M) \le v_O(X)$ if and only if $\mathrm{len}_{\mathrm{norm}, O}(M) \le v_\ell(X)$. Note that ordinary $O$-length $\mathrm{len}_O(M)$ grows linearly with $e_O$ under ramified base change (for instance, for $E = \mathbb{Q}(\sqrt{-23})$ with $h_E = 3$ at $\ell = 3, \nu = 1$, $\mathrm{len}_O(\operatorname{Hom}(\mathrm{Cl}(E), O/3O)) = e_O$), whereas $\mathrm{len}_{\mathrm{norm}, O}(M) = 1 = v_3(3)$ is invariant under finite extensions of $O$.

**Local Inputs.** From the upstream Ribet and Selmer modules ([1], [2, Theorem 1.1(b)], [3, Theorem 4.4], [4, §31.3]; exact file anchors in Section 7), we take the following four inputs expressed in normalized length $\mathrm{len}_{\mathrm{norm}, O}$ (writing $v_\ell(a) := v_O(a)/e_O$ for $a \in O \setminus \{0\}$):
- **(R1 — First-Order Ribet Bound):** Given a trace ideal, an ordered finite prime-triangle index set $J$, a detecting set $s = s_{\mathrm{tri}} \cup \mathrm{im}(\mathrm{withConjInv}\,\tau)$ (so $\#s \le \#s_{\mathrm{tri}} + 2\#J$), a nonzero element $C \in O \setminus \{0\}$ with $v_\ell(C) \le C_{\mathrm{step}}\,h$ (where $h \le v_\ell(M_k)$), and normalized triangle cost bounds $\#s_{\mathrm{tri}}\cdot v_\ell(C) \le C_{\mathrm{tri}}\,h$ and $\#J \cdot v_\ell(C) \le C_{\mathrm{tri}}\,h$, the Ribet coefficient $d \in O$ satisfies
  $$v_\ell(d) \le b_0 + \sum_{e=0}^{t-1} b_e + t\left(\sum_v v_\ell(o_v(1)) + 2\,\#s\,v_\ell(C)\right) + (\#J + 1)\,v_\ell(C), \tag{2.1}$$
  where $b_0$ and $b_e$ ($0 \le e < t$) are normalized-length upper bounds for the row and $e$-th Tate-twist Selmer blocks.
- **(R2 — Row Selmer Length & Block Losses):** Writing $L_0$ for the normalized row-block crystalline local loss and $L_{e+1}$ ($0 \le e < t$) for the normalized Tate-twist block losses, the total block loss satisfies $L_0 + \sum_{e=0}^{t-1} L_{e+1} \le 4 |r| f \cdot \mathrm{loss}(D, \ell)$, while the row Selmer hypothesis gives $b_0 \le L_0 + (10 f |r| + 1)\,\mathrm{cr}_\ell$.
- **(R3 — Tate-Twist Triangle Cost in Normalized Length):** For each $0 \le e < t$, the twisted Selmer block satisfies $b_e \le L_{e+1} + \mathrm{len}_{\mathrm{norm}, O}(\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)) \le L_{e+1} + v_\ell(X_{\mathrm{sha}})$, where $X_{\mathrm{sha}} \ge 1$ is any integer satisfying $\mathrm{len}_O(\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)) \le v_O(X_{\mathrm{sha}}) = e_O\,v_\ell(X_{\mathrm{sha}})$ for all $0 \le e < t$, all $\nu \ge 1$, and all coefficient rings $O$ at $\ell$ containing a primitive root of unity of order $\exp((\mathbb{Z}/N\mathbb{Z})^\times)$.
- **(R4 — Auxiliary Inertia Polynomials):** The auxiliary places $v$ consist of two conjugate copies of the auxiliary set $Q$ (contributing $\le 2\,\mathrm{cr}_\ell$) and two conjugate copies of bad places above $g_{\mathrm{Prod}}$ away from $\ell$ (at most $4f$ places of $E$, each contributing $v_\ell(M_k) \le \mathrm{cr}_\ell$), giving $\sum_v v_\ell(o_v(1)) \le (2 + 8f)\,\mathrm{cr}_\ell$.

### 2.2 Theorem 1 (Exact Decoupled Ribet Row Budget)

**Theorem 1.** *Under Inputs (R1)–(R4), for every $|r| \ge 1$ and $t \ge 1$, the Ribet coefficient $d$ satisfies*
$$v_\ell(M_k^3 d) \le |r| \cdot B_{\mathrm{row}}^{\mathrm{dec}}(D, \ell), \tag{2.2}$$
*where the decoupled per-rank row budget is*
$$B_{\mathrm{row}}^{\mathrm{dec}}(D, \ell) := \Bigl(4 + 10f + t(2 + 8f) + (6t + 1)C_{\mathrm{tri}}(\ell) + C_{\mathrm{step}}(\ell)\Bigr)\,\mathrm{cr}_\ell \;+\; t\,v_\ell(X_{\mathrm{sha}}) \;+\; 4f\,\mathrm{loss}(D, \ell). \tag{2.3}$$
*In particular, the odd-Sha valuation $v_\ell(X_{\mathrm{sha}})$ enters $B_{\mathrm{row}}^{\mathrm{dec}}(D, \ell)$ with coefficient $t$ (independent of $C_{\mathrm{tri}}$, $C_{\mathrm{step}}$, and $h_2$).*

*Proof.* Adding $v_\ell(M_k^3) = 3 v_\ell(M_k) \le 3\,\mathrm{cr}_\ell$ to (2.1) and substituting (R2)–(R4) gives:
1. $L_0 + \sum_{e=0}^{t-1} L_{e+1} \le 4 |r| f\,\mathrm{loss}(D, \ell)$.
2. From $\#s \le \#s_{\mathrm{tri}} + 2\#J$, we have $\#s\,v_\ell(C) \le \#s_{\mathrm{tri}}\,v_\ell(C) + 2\#J\,v_\ell(C) \le 3 C_{\mathrm{tri}}\,h$, so
   $$2t\,\#s\,v_\ell(C) + (\#J + 1)\,v_\ell(C) \le \bigl((6t + 1)C_{\mathrm{tri}} + C_{\mathrm{step}}\bigr)\,h \le \bigl((6t + 1)C_{\mathrm{tri}} + C_{\mathrm{step}}\bigr)\,\mathrm{cr}_\ell.$$
3. Collecting all terms yields
   $$v_\ell(M_k^3 d) \le \Bigl(3 + (10f|r| + 1) + t(2 + 8f) + (6t+1)C_{\mathrm{tri}} + C_{\mathrm{step}}\Bigr)\,\mathrm{cr}_\ell + t\,v_\ell(X_{\mathrm{sha}}) + 4|r|f\,\mathrm{loss}(D, \ell).$$
Since $|r| \ge 1$ and every summand is nonnegative, multiplying the $|r|$-free terms by $|r|$ gives
$$|r|\cdot B_{\mathrm{row}}^{\mathrm{dec}}(D, \ell) - v_\ell(M_k^3 d) \ge (|r| - 1)\Bigl(\bigl(4 + t(2+8f) + (6t+1)C_{\mathrm{tri}} + C_{\mathrm{step}}\bigr)\,\mathrm{cr}_\ell + t\,v_\ell(X_{\mathrm{sha}})\Bigr) \ge 0. \qquad \square$$

*Immediate Quantitative Impact.* Even **before** changing $X_{\mathrm{sha}}$ or $C_{\mathrm{tri}}$, Theorem 1 replaces the formalization's merged odd-Sha term $h_2^{27}\log X_{\mathrm{sha}} \lesssim x^{1080 + 297} = x^{1377}$ (principal $b$-power $x^{1370.5}$ against $B_0 \approx x^{6.5} b (\log b)^3$) by $t\log X_{\mathrm{sha}} \lesssim x^{5 + 297} = x^{302}$ (principal $b$-power $x^{295.5}$)—a **$1075$-exponent drop** on the odd-Sha summand alone. Meanwhile, the un-sharpened crude-unit summand $(6t+1)h_2^{22}\,\mathrm{cr}_\ell$ still demands $b \gtrsim x^{5 + 880 + 32 - 6.5} = x^{910.5}$, which we collapse next.

---

## 3. Pillar 2: Linear Prime Cutoff $y_* = N_1 d + t + 3$ and Tight Triangle Step

### 3.1 Theorem 2 (Linear Prime Cutoff, Coprimality, and Tight Step Exponent)

In `grh-compact@72fead1`, the prime-triangle construction splits primes at $\ell > h_2^2 \approx x^{80}$, and the odd-Sha construction splits primes at $\ell > y^2$ with $y = N + t + 3 \approx x^{11}$ (in part to obtain $4\varphi(N) < \ell$ via a crude inequality for coprimality). Neither quadratic cutoff is needed.

**Theorem 2.** *Let $N \ge 1$ (with $E \subseteq \mathbb{Q}(\zeta_N)$) and $t \ge 1$, and define the linear cutoff*
$$y_* := N + t + 3. \tag{3.1}$$
*Then:*
1. *(Linear cutoff for cyclotomic-character splitting) For every prime $\ell > y_*$, we have $\gcd(N, \ell) = 1$ and $a < \ell - 1$ for every $0 < a < t$. Consequently, there exists an inertia element $\gamma \in \mathrm{Gal}(\overline{\mathbb{Q}}/E)$ with $\chi_{\mathrm{cyc},\ell}(\gamma)^a - 1 \in \mathbb{Z}_\ell^\times$ for all $0 < a < t$, so the cyclotomic splitting exponent satisfies $h = 0$ whenever $\ell > y_*$ (and $h \le v_\ell(M_k)$ for $\ell \le y_*$).*
2. *(Linear cutoff for Kolyvagin–Rubin component detection and character-orthogonality coprimality) For every prime $\ell > y_*$ and every $0 < e < t$, we have BOTH $N + e + 3 < \ell$ AND $\gcd(4\varphi(N), \ell) = 1$ (even when $\ell < 4\varphi(N)$). Consequently, Kolyvagin–Rubin component detection applies directly with at most $\varphi(N)^2(v_\ell(X_e) + 1)$ detecting points and the factor $4\varphi(N)$ is invertible modulo $\ell^\nu$.*
3. *(Tight prime-triangle step and total cost) For every prime $\ell$ and $0 \le a < t$, if $\chi_{\mathrm{cyc},\ell}(\gamma)^m - 1 \mid \ell^h$ for all $0 < m < t$, then*
   $$(\ell^h)^3 \prod_{\substack{0 \le k < t \\ k \ne a}} \bigl(\chi_{\mathrm{cyc},\ell}(\gamma)^a - \chi_{\mathrm{cyc},\ell}(\gamma)^k\bigr) \;\Bigm|\; \ell^{(t+2)h}. \tag{3.2}$$
   *Hence the prime-triangle step exponent is $C_{\mathrm{step}}(\ell) = t + 2$ (with $h = 0$ for $\ell > y_*$), and for a detecting set $p$ of cardinality $\#p \le S_{\mathrm{small}}(N, y_*)$, the index set $J = \{1, \dots, t-1\} \times p$ has cardinality $\#J = (t - 1)\#p$, giving (valid for all $t \ge 1$)*
   $$C_{\mathrm{tri}}(\ell) = \begin{cases} t(t + 2)\,S_{\mathrm{small}}(N, y_*) & \text{if } \ell \le y_*, \\ 0 & \text{if } \ell > y_*. \end{cases} \tag{3.3}$$

*Proof.*
1. If $\ell > y_* = N + t + 3$, then $\ell > N$, so the prime $\ell$ does not divide $N$ (giving $\gcd(N, \ell) = 1$, hence inertia at $\ell$ fixes $\mathbb{Q}(\zeta_N) \supseteq E$). Moreover, for every $0 < a < t$, we have $1 \le a \le t - 1 < \ell - 1 = |(\mathbb{Z}/\ell\mathbb{Z})^\times|$. Choosing an element $\gamma$ in inertia at $\ell$ whose cyclotomic character reduces mod $\ell$ to a primitive root $b \in (\mathbb{Z}/\ell\mathbb{Z})^\times$ gives $b^a \not\equiv 1 \pmod{\ell}$, so $\chi_{\mathrm{cyc},\ell}(\gamma)^a - 1 \in \mathbb{Z}_\ell^\times = (\ell^0)\mathbb{Z}_\ell^\times$.
2. For $0 < e < t$, $N + e + 3 < N + t + 3 = y_* < \ell$ is immediate. For coprimality, since $N \ge 1$ and $t \ge 1$, the prime $\ell > N + t + 3 \ge 5 > 2$ does not divide $4 = 2^2$. Writing the prime factorization $N = \prod p_i^{a_i}$, we have $\varphi(N) = \prod p_i^{a_i - 1}(p_i - 1)$; every prime dividing $\varphi(N)$ either equals some $p_i \le N$ or divides $p_i - 1 < N$, so every prime factor of $4\varphi(N)$ is at most $\max(2, N) < y_* < \ell$. Since $\ell$ is prime, $\ell \nmid 4\varphi(N)$, i.e., $\gcd(4\varphi(N), \ell) = 1$. (Note that $4\varphi(N) < \ell$ can fail at the linear cutoff—e.g., $N = 100, t = 1, y_* = 104, \ell = 107 < 4\varphi(100) = 160$—so replacing the crude size comparison $4\varphi(N) < \ell$ by prime-factor boundedness is essential.)
3. There are $t - 1$ indices $k \ne a$ in $\{0, \dots, t-1\}$. For each such $k$, factoring out the smaller power of $\chi_{\mathrm{cyc},\ell}(\gamma)$ (a unit in $\mathbb{Z}_\ell^\times$) leaves $\pm(\chi_{\mathrm{cyc},\ell}(\gamma)^{|a-k|} - 1)$ with $0 < |a-k| < t$, which divides $\ell^h$. Multiplying over all $t - 1$ factors and by $(\ell^h)^3$ gives $\ell^{(3 + t - 1)h} = \ell^{(t+2)h}$. Since $\#p \le S_{\mathrm{small}}$, $\#J = (t-1)\#p \le t S_{\mathrm{small}}$, and $t \ge 1$, both $\#p \cdot (t+2)h$ and $\#J \cdot (t+2)h$ are bounded by $t(t+2)S_{\mathrm{small}}\,h$ for $\ell \le y_*$, and vanish identically for $\ell > y_*$ where $h = 0$. $\square$

---

## 4. Pillar 3: Logarithmic Detecting-Set Count & Leibniz/Hadamard Stickelberger Bound

### 4.1 Theorem 3A (Logarithmic Detecting-Point Count for Small Primes $\ell \le y_*$)

In `grh-compact@72fead1` [1] (and [4, §24.1]), the small-prime detecting set $s$ for $E \subseteq \mathbb{Q}(\zeta_N)$ at a prime $\ell$ is constructed over the totally complex cyclotomic field $K := \mathbb{Q}(\zeta_M)$ with $M := N \ell^2 \ge 4$ and degree $d_K := [K:\mathbb{Q}] = \varphi(M) \le M$. The detecting set $s$ is the union of $\varphi(M)$ coset representatives of $\mathrm{Gal}(\mathbb{Q}(\zeta_M)/\mathbb{Q})$ and a generating set $\iota$ of a finite quotient of the idele class group of $K$ whose elementary divisors $n_i \ge 2$ satisfy
$$\prod_{i \in \iota} n_i \;\Bigm|\; h_K \cdot I_{S, M}, \qquad I_{S, M} \le M^{2|S| + d_K}, \tag{4.1}$$
where $S$ is the set of places of $K$ above $\ell$ (so $|S| \le d_K$).

**Theorem 3A.** *Let $N \ge 1$, $t \ge 1$, $y_* := N + t + 3$, and let $\ell \le y_*$ be a prime. Set $M := N\ell^2 \in [4, N y_*^2]$. Then the detecting set $s$ satisfies:*
1. *(Verbatim elementary class-number bound) Using the formalization's elementary bound $h_K \le (2^{d_K} |D_K|)^{d_K + 1}$ together with $|D_K| \le M^{d_K}$,*
   $$\#s \le 3 M^2 \bigl\lceil \log_2(2M) \bigr\rceil \le S_{\mathrm{small}}^{\mathrm{verb}}(N, y_*), \qquad S_{\mathrm{small}}^{\mathrm{verb}}(N, y_*) := 3 N^2 y_*^4 \bigl\lceil \log_2(2 N y_*^2) \bigr\rceil \in \mathbb{N}_{\ge 1}. \tag{4.2}$$
2. *(Elementary Minkowski–Landau class-number bound) Using Minkowski's bound $B_K \le |D_K|^{1/2}$ together with the elementary divisor-sum bound $h_K \le B_K(\log B_K + 1)^{d_K - 1}$,*
   $$\#s \le 6 M \bigl\lceil \log_2(2M) \bigr\rceil \le S_{\mathrm{small}}^{\mathrm{Mink}}(N, y_*), \qquad S_{\mathrm{small}}^{\mathrm{Mink}}(N, y_*) := 6 N y_*^2 \bigl\lceil \log_2(2 N y_*^2) \bigr\rceil \in \mathbb{N}_{\ge 1}. \tag{4.3}$$

*Proof.* Since $n_i \ge 2$ for every $i \in \iota$, (4.1) gives $2^{\#\iota} \le \prod_{i \in \iota} n_i \le h_K I_{S,M}$, and since $\#s \le \varphi(M) + \#\iota \le M + \#\iota$, we have $2^{\#s} \le 2^M h_K I_{S,M}$. Moreover, $|S| \le d_K \le M$ gives $I_{S,M} \le M^{3 d_K} \le M^{3M}$, and $|D_K| \le M^{d_K}$ (since $D_K \mid M^{\varphi(M)}$). Let $L := \lceil \log_2(2M) \rceil \in \mathbb{N}_{\ge 1}$, so $2M \le 2^L$.
1. Substituting $h_K \le (2^{d_K} M^{d_K})^{d_K + 1} = (2M)^{d_K(d_K+1)} \le (2M)^{M(M+1)}$ yields
   $$2^{\#s} \le 2^M \cdot (2M)^{M(M+1)} \cdot M^{3M} \le (2M)^{M + M(M+1) + 3M} = (2M)^{M^2 + 5M} \le (2M)^{3M^2} \le 2^{3 M^2 L},$$
   because $M^2 + 5M \le 3M^2 \iff 5 \le 2M$ (valid for all $M \ge 4$). Taking base-$2$ logarithms and using $M \le N y_*^2$ gives (4.2).
2. By Minkowski's theorem, every ideal class of the totally complex field $K$ ($r_2 = d_K/2$) contains a nonzero integral ideal of norm at most $B_K := (4/\pi)^{d_K/2} (d_K! / d_K^{d_K}) |D_K|^{1/2} \le |D_K|^{1/2}$ (since $(4/\pi)^{d/2} d!/d^d \le 1$ for every $d \ge 1$). Because each rational prime splits into at most $d_K$ prime ideals of $\mathcal{O}_K$, the number of integral ideals of norm $n$ is at most the $d_K$-fold divisor function $\tau_{d_K}(n)$, and induction on $d \ge 1$ using $\sum_{1 \le a \le B} a^{-1} \le \log B + 1$ gives $\sum_{n \le B} \tau_d(n) \le B(\log B + 1)^{d-1}$ for all $B \ge 1$. Hence $h_K \le |D_K|^{1/2}(\frac{1}{2}\log|D_K| + 1)^{d_K - 1}$. Using $|D_K| \le M^{d_K}$ and $\frac{1}{2} d_K \log M + 1 \le \frac{1}{2} M^2 + 1 \le M^2$ (since $\log M < M$ and $M \ge 4$), we obtain $h_K \le M^{d_K/2} (M^2)^{d_K - 1} \le M^{\frac{5}{2} M}$. Multiplying by $I_{S,M} \le M^{3M}$ and squaring $2^{\#s} \le 2^M h_K I_{S,M} \le 2^M M^{11M/2}$ gives
   $$2^{2\#s} \le 2^{2M} M^{11M} \le 2^{12M} M^{12M} = (2M)^{12M} \le 2^{12 M L},$$
   whence $\#s \le 6 M L \le 6 N y_*^2 \lceil\log_2(2 N y_*^2)\rceil$, proving (4.3). $\square$

### 4.2 Theorem 3B (Direct Leibniz/Hadamard Stickelberger Bound)

In the Voronoi/Stickelberger construction ([1], [4, §24.2]; Section 7), for each $N \ge 1$ and $e \ge 1$, the Stickelberger integer $X_e \ge 1$ is defined as
$$X_e := \bigl((1+N)^e - 1\bigr)\bigl((1+N)^{e+1} - 1\bigr)\bigl((1+2N)^e - 1\bigr)\bigl((1+2N)^{e+1} - 1\bigr)\cdot |\det T|, \tag{4.4}$$
where $T$ is a $\varphi(N) \times \varphi(N)$ integer matrix whose entries satisfy $|T_{s,t}| \le 64 M_e$, with $M_e := (e+3)!(e+2) N^{e+1} (e+1)!$.

**Theorem 3B.** *For every $N \ge 1$ and $e \ge 1$, the Stickelberger integer $X_e$ of (4.4) satisfies*
$$X_e \le (2N + 1)^{4e + 2} \cdot \Bigl(64\,(e + 3)^{2e + 5}\,\max(N, 2)^{e + 2}\Bigr)^N, \tag{4.5}$$
*and hence*
$$\log_2 X_e \le (4e + 2)\log_2(2N + 1) + N\Bigl(6 + (2e + 5)\log_2(e + 3) + (e + 2)\log_2(\max(N, 2))\Bigr). \tag{4.6}$$
*In particular, for $N \approx x^{11}$ and $e < t \approx x^5$, we have $\log_2 X_e = O(N e \log(N e^2)) \le O(N t \log(N t^2)) \approx x^{16+o(1)}$ (down from $(N + e + 3)^6 \approx x^{66}$).*

*Proof.* The four prefactors in (4.4) are bounded above by $(2N+1)^{e + (e+1) + e + (e+1)} = (2N+1)^{4e+2}$. By the Leibniz expansion (or tighter by Hadamard's inequality $|\det T| \le (\varphi(N)^{1/2} \cdot 64 M_e)^{\varphi(N)}$),
$$|\det T| \le \varphi(N)!\cdot (64 M_e)^{\varphi(N)} \le \bigl(\max(N, 2) \cdot 64 M_e\bigr)^N.$$
Since $(e+3)!(e+2)(e+1)! \le (e+3)^{2e+5}$ and $N^{e+1} \le \max(N, 2)^{e+1}$, we obtain (4.5), and taking $\log_2$ yields (4.6). $\square$

### 4.3 Odd-Sha Interface and Theorem 3C (Sharpened Cyclotomic Odd-Sha Integer Bound)

**Definition of $\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)$ and Upstream Detection Inputs.** Let $E \subseteq \mathbb{Q}(\zeta_N)$ be a CM field with complex conjugation $c \in \mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ (acting on $\mathrm{Gal}(\overline{\mathbb{Q}}/E)$ by conjugation $g \mapsto g^c := c g c^{-1}$), let $\ell$ be a prime, let $(O, v_O)$ be a coefficient ring at $\ell$ containing a primitive root of unity of order $\exp((\mathbb{Z}/N\mathbb{Z})^\times)$, and let $0 \le e < t$, $\nu \ge 1$. Following [1] (`SelmerDefs.lean:91–97`) and [4, §24.1], the $O$-module $\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)$ is defined **separately** for $e = 0$ and $e \ge 1$ as follows:
- **Zero twist ($e = 0$):** $\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, 0, \nu)$ is the $O$-submodule of locally constant $1$-cocycles (i.e., continuous homomorphisms) $z : \mathrm{Gal}(\overline{\mathbb{Q}}/E) \to O/\ell^\nu O$ (trivial Galois action) that are unramified away from places dividing $\ell$ (vanishing on inertia $I_v$ for all finite places $v \nmid \ell$) and vanish on the inertia group $I_A$ for every place $A$ of $\overline{\mathbb{Q}}$ dividing $\ell$, with **no sign condition under complex conjugation**. Since $z$ is unramified at all finite places of $E$, class field theory identifies $\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, 0, \nu) \cong \operatorname{Hom}(\mathrm{Cl}(E), O/\ell^\nu O)$.
- **Positive twists ($1 \le e < t$):** $\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)$ is the $O$-submodule of locally constant $1$-cocycles $z : \mathrm{Gal}(\overline{\mathbb{Q}}/E) \to (O/\ell^\nu O)(-e)$ (where $g \in \mathrm{Gal}(\overline{\mathbb{Q}}/E)$ acts on $(O/\ell^\nu O)(-e)$ by multiplication by $\chi_{\mathrm{cyc},\ell}(g)^{-e}$) that:
  1. are unramified away from places dividing $\ell$ (vanishing on inertia $I_v$ for all finite places $v \nmid \ell$),
  2. vanish on the local subgroup $D_A \cap \ker(\chi_{\mathrm{cyc},\ell})$ for every place $A$ of $\overline{\mathbb{Q}}$ dividing $\ell$ (where $D_A$ is the decomposition group of $A$ in $\mathrm{Gal}(\overline{\mathbb{Q}}/E)$), and
  3. satisfy the **pure conjugation minus-sign condition**
  $$z(c g c^{-1}) = -z(g) \qquad \text{for all } g \in \mathrm{Gal}(\overline{\mathbb{Q}}/E)$$
  (i.e., $z \in \ker(1 + \mathrm{conj}_c^*)$, **not** $z(c g c^{-1}) = -c \cdot z(g)$).

*Remark (Exclusion of cyclotomic coboundaries).* Using $z(c g c^{-1}) = -z(g)$ rather than $-c\cdot z(g)$ is essential for uniform finiteness at odd $e$: for any $a \in O/\ell^\nu O$, the $1$-coboundary $z_a(g) := (\chi_{\mathrm{cyc},\ell}(g)^{-e} - 1)a$ is locally constant, unramified away from $\ell$, vanishes on $D_A \cap \ker(\chi_{\mathrm{cyc},\ell})$, and satisfies $z_a(c g c^{-1}) = +z_a(g)$ because $\chi_{\mathrm{cyc},\ell}(c g c^{-1}) = \chi_{\mathrm{cyc},\ell}(g)$. Thus $z_a$ would satisfy $z_a(c g c^{-1}) = -c\cdot z_a(g) = +z_a(g)$ at odd $e$ (producing an $O/\ell^\nu O$-submodule of unbounded length $\ge \nu$), whereas the true condition $z(c g c^{-1}) = -z(g)$ forces $2 z_a(g) = 0$ (hence $z_a = 0$ identically for odd $\ell$).

Both the triangle-cost input (R3) of Section 2.1 (`TateTwistSteps.lean:28–34`) and the three upstream detection inputs (D0)–(D2) below (`OddShaBound.lean:69–134`, [3, Theorem 4.4], [4, §§24.1–24.3]) concern this exact same module $\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)$:
- **(D0 — Detecting-Point Length Lemma):** If a finite family $(p_i, n_i)_{i \in \iota}$ of detecting points and positive integers $n_i \ge 1$ embeds an $O$-module $M$ of cocycles/homomorphisms into $\prod_{i \in \iota} (O/\ell^\nu O)[n_i]$ (so $n_i \cdot z(p_i) = 0$ for all $i$ and $(\forall i,\, z(p_i) = 0) \implies z = 0$), then $\mathrm{len}_O(M) \le \sum_{i \in \iota} v_O(n_i) = v_O(\prod_{i \in \iota} n_i) = e_O\,v_\ell(\prod_{i \in \iota} n_i)$. In particular, if $n_i = Y$ for all $i \in P$, then $\mathrm{len}_O(M) \le (\#P)\cdot v_O(Y) = (\#P)\cdot e_O\,v_\ell(Y)$.
- **(D1 — Zero Twist $e = 0$):** Class-field detection on $\operatorname{Hom}(\mathrm{Cl}(E), O/\ell^\nu O)$ yields a finite detecting family $(p_i, n_i)_{i \in \iota}$ with $\prod_{i \in \iota} n_i \mid h_E$, hence by (D0), $\mathrm{len}_O(\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, 0, \nu)) \le v_O(h_E)$ (valid whether or not $\mathrm{Cl}(E)$ is cyclic).
- **(D2 — Positive Twists $1 \le e < t$):** With $Y(e) := 16\varphi(N) X_e^2$ ($X_e$ from (4.4)):
  - For $\ell \le y_*$, the detecting set $s$ of Theorem 3A detects $\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)$ and $Y(e)$ annihilates the detecting-point images;
  - For $\ell > y_*$ (so both $N + e + 3 < \ell$ and $\gcd(4\varphi(N), \ell) = 1$ hold by Theorem 2(2)), the Kolyvagin–Rubin component detecting set over $(\mathbb{Z}/N\mathbb{Z})^\times$ and the $\varphi(N)$ Dirichlet characters of $(\mathbb{Z}/N\mathbb{Z})^\times$ has cardinality at most $\varphi(N)^2(v_\ell(X_e) + 1)$, and $Y(e)$ annihilates the detecting-point images.

**Theorem 3C.** *Let $E \subseteq \mathbb{Q}(\zeta_N)$ be a CM field, $t \ge 1$, and $y_* := N + t + 3$. Set $Y(e) := 16\varphi(N) X_e^2$ ($1 \le e < t$) with $X_e$ as in Theorem 3B, $X_{\max} := \max\bigl(\{1\} \cup \{X_e : 1 \le e < t\}\bigr) \ge 1$, and let $S_{\mathrm{small}}(N, y_*) \in \mathbb{N}_{\ge 1}$ be either integer bound ($S_{\mathrm{small}}^{\mathrm{verb}}$ or $S_{\mathrm{small}}^{\mathrm{Mink}}$) of Theorem 3A. Define the positive integer*
$$C_{\mathrm{det}} := \max\Bigl(S_{\mathrm{small}}(N, y_*),\; \varphi(N)^2 \bigl(\lfloor \log_2 X_{\max} \rfloor + 1\bigr)\Bigr) \in \mathbb{N}_{\ge 1}, \tag{4.7}$$
*and the positive integer*
$$X_{\mathrm{sha}} := \left(\prod_{e=1}^{t-1} Y(e)\right)^{C_{\mathrm{det}}} \cdot h_E \in \mathbb{N}_{\ge 1} \tag{4.8}$$
*(with the empty product equal to $1$ when $t = 1$). Then under Inputs (D0)–(D2), for every prime $\ell$, every coefficient ring $(O, v_O)$ at $\ell$ containing a primitive root of unity of order $\exp((\mathbb{Z}/N\mathbb{Z})^\times)$, every $0 \le e < t$, and every $\nu \ge 1$:*
$$\mathrm{len}_O\bigl(\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)\bigr) \le v_O(X_{\mathrm{sha}}) = e_O\,v_\ell(X_{\mathrm{sha}}), \qquad \text{equivalently} \qquad \mathrm{len}_{\mathrm{norm}, O}\bigl(\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)\bigr) \le v_\ell(X_{\mathrm{sha}}), \tag{4.9}$$
*and $X_{\mathrm{sha}}$ satisfies*
$$\log_2 X_{\mathrm{sha}} \le C_{\mathrm{det}} \sum_{e=1}^{t-1} \bigl(4 + \log_2 N + 2\log_2 X_e\bigr) + \log_2 h_E. \tag{4.10}$$
*In principal-power comparisons at the `grh-compact@72fead1` scales ($N \approx x^{11}$, $t \approx x^5$, $y_* \approx x^{11}$, $f \approx x^{11}$, $\mathrm{rd}_E \approx x^{11}$):*
- *Under the formalization's verbatim class-number bound ($S_{\mathrm{small}}^{\mathrm{verb}} \approx x^{66+o(1)}$, $\log_2 h_E \lesssim x^{22+o(1)}$), $C_{\mathrm{det}} = S_{\mathrm{small}}^{\mathrm{verb}} \approx x^{66+o(1)}$ and $\log_2 X_{\mathrm{sha}} \lesssim x^{87+o(1)}$ (down from $x^{297}$).*
- *Under Minkowski–Landau ($S_{\mathrm{small}}^{\mathrm{Mink}} \approx x^{33+o(1)}$, $\log_2 h_E \lesssim x^{11+o(1)}$), $C_{\mathrm{det}} = \varphi(N)^2(\lfloor \log_2 X_{\max}\rfloor + 1) \approx x^{38+o(1)}$ and $\log_2 X_{\mathrm{sha}} \lesssim x^{59+o(1)}$.*

*Proof.* Since $S_{\mathrm{small}}(N, y_*)$ and $\varphi(N)^2(\lfloor \log_2 X_{\max}\rfloor + 1)$ are positive integers, $C_{\mathrm{det}} \in \mathbb{N}_{\ge 1}$ and $X_{\mathrm{sha}} \in \mathbb{N}_{\ge 1}$. For $e = 0$, Input (D1) gives $\mathrm{len}_O(\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, 0, \nu)) \le v_O(h_E) \le v_O(X_{\mathrm{sha}})$. For $1 \le e < t$ (vacuous when $t = 1$), Input (D2) provides a detecting set of cardinality at most $S_{\mathrm{small}}(N, y_*) \le C_{\mathrm{det}}$ (when $\ell \le y_*$, by Theorem 3A) or at most $\varphi(N)^2(v_\ell(X_e) + 1) \le \varphi(N)^2(\lfloor \log_2 X_{\max}\rfloor + 1) \le C_{\mathrm{det}}$ (when $\ell > y_*$, by Theorem 2(2) and $2^{v_\ell(X_e)} \le \ell^{v_\ell(X_e)} \le X_e \le X_{\max}$), with annihilator $Y(e)$. Applying Input (D0) gives
$$\mathrm{len}_O\bigl(\mathrm{Sha}^{\mathrm{odd}}_\ell(E, O, e, \nu)\bigr) \le C_{\mathrm{det}}\,v_O(Y(e)) = v_O\bigl(Y(e)^{C_{\mathrm{det}}}\bigr) \le v_O(X_{\mathrm{sha}}) = e_O\,v_\ell(X_{\mathrm{sha}}).$$
Dividing by $e_O$ yields $\mathrm{len}_{\mathrm{norm}, O} \le v_\ell(X_{\mathrm{sha}})$. Taking $\log_2$ of (4.8) gives (4.10), and substituting $\sum_{e=1}^{t-1} \log_2 X_e = O(N t^2 \log(Nt^2)) \approx x^{21+o(1)}$ yields the stated principal powers. $\square$

---

## 5. Pillar 4: Complete Row-Budget Accounting (Ribet/Odd-Sha Summands and Local Loss)

### 5.1 Complete Decomposition and Exact Finite-Scale Local-Loss Cancellation

We now substitute Theorems 1–3 into the **complete** global prime-sum budget of fit-twist existence (Section 7),
$$\sum_{\ell \in T} B_{\mathrm{row}}^{\mathrm{dec}}(D, \ell)\log\ell \le B_0, \qquad B_0 := \frac{f \cdot a \cdot (\log b)^3}{m \cdot k}, \tag{5.1}$$
explicitly retaining **all three summands** of (2.3):
$$\sum_{\ell \in T} B_{\mathrm{row}}^{\mathrm{dec}}(D, \ell)\log\ell = \Sigma_{\mathrm{crude}} + \Sigma_{\mathrm{sha}} + \Sigma_{\mathrm{loss}}, \tag{5.2}$$
where
$$\Sigma_{\mathrm{crude}} := \sum_{\ell \in T} \Bigl(4 + 10f + t(2 + 8f) + (6t + 1)C_{\mathrm{tri}}(\ell) + C_{\mathrm{step}}(\ell)\Bigr)\,\mathrm{cr}_\ell\log\ell,$$
$$\Sigma_{\mathrm{sha}} := t \sum_{\ell \in T} v_\ell(X_{\mathrm{sha}})\log\ell \le t\log X_{\mathrm{sha}}, \qquad \Sigma_{\mathrm{loss}} := 4f \sum_{\ell \in T} \mathrm{loss}(D, \ell)\log\ell.$$

**Exact Finite-Scale Local-Loss Analysis ($\Sigma_{\mathrm{loss}} / B_0$).** In `grh-compact@72fead1` (Section 7), the local loss at prime $\ell$ with window threshold $H \ge 1$ (hardcoded to $H = h_2^3$ in the baseline formalization) is
$$\mathrm{loss}(D, \ell) = 10^6 \frac{m}{k}\bigl(b_1 v_\ell(g_{\mathrm{Prod}}) + \lambda(H, b_1, \ell)\bigr), \qquad \lambda(H, b_1, \ell) := v_\ell\!\left((2b_1)!\cdot \Bigl(\prod_{\max(0,\, b_1 - 30H) < j \le b_1 + 30H} j\Bigr)^H\right). \tag{5.3}$$
Summing over primes $\ell \in T$ (via $\sum_{\ell \in T} v_\ell(A)\log\ell \le \log A$) gives
$$\Sigma_{\mathrm{loss}} \le 4\cdot 10^6 \frac{f m}{k}\Bigl(b_1 \log g_{\mathrm{Prod}} + \log\bigl((2b_1)!\bigr) + H \sum_{\max(0,\, b_1 - 30H) < j \le b_1 + 30H} \log j\Bigr). \tag{5.4}$$
Dividing (5.4) by the exact ceiling $B_0 = fa(\log b)^3 / (mk)$, **both $f$ and $k$ cancel identically**:
$$\frac{\Sigma_{\mathrm{loss}}}{B_0} \le \frac{4\cdot 10^6\,m^2}{a\,(\log b)^3}\Bigl(b_1 \log g_{\mathrm{Prod}} + \log\bigl((2b_1)!\bigr) + H \sum_{\max(0,\, b_1 - 30H) < j \le b_1 + 30H} \log j\Bigr). \tag{5.5}$$
From the formalization's magnitude bounds (1.1), $m^2 \le e^4 x$ and $a \ge x b$, so **$x$ also cancels identically**: $m^2/a \le e^4/b$. Together with $b_1 \le e^2 b$ and $\log g_{\mathrm{Prod}} \le 22\log b$, the first two terms inside (5.5) satisfy
$$\frac{4\cdot 10^6\,m^2}{a\,(\log b)^3}\Bigl(b_1 \log g_{\mathrm{Prod}} + \log\bigl((2b_1)!\bigr)\Bigr) \le \frac{4\cdot 10^6\,e^6}{(\log b)^3}\bigl(22\log b + 2\log(2e^2 b)\bigr) = O\!\left(\frac{1}{(\log b)^2}\right) \ll 1$$
for every large $b$, explaining structurally why $B_0$ contains both the denominator factor $m$ and $(\log b)^3$. For the third (window) term:
- **Regime $b_1 \ge 30 H$:** The product has at most $60 H$ factors each at most $b_1 + 30 H \le 2 b_1 \le 2 e^2 b$, so the window term contributes at most
  $$\frac{2.4\cdot 10^8\,e^4\,H^2\log(2 e^2 b)}{b\,(\log b)^3} = O\!\left(\frac{H^2}{b\,(\log b)^2}\right),$$
  which is $\le \frac{1}{3}$ once $b \gtrsim H^2 / (\log b)^2$ (principal power $H^2$).
- **Regime $b_1 < 30 H$:** The product runs from $1$ to $b_1 + 30 H > 30 H$, so the sum equals $\log((b_1 + 30H)!) \ge \log((30H)!)$. Using $m^2/a \ge e^{-1}/b$, the actual local-loss prime sum over all primes $\ell \le b_1 + 30 H$ satisfies $\Sigma_{\mathrm{loss}}/B_0 \ge c_0 H^2 \log H / (b(\log b)^3) \gg 1$ whenever $b \ll H^2 \log H / (\log b)^3$. In particular, if $H = h_2^3 \approx x^{120}$ is left unmodified while testing $b = x^{106.5}$ or $b = x^{73.5}$, then $b_1 \ll H$ and $\Sigma_{\mathrm{loss}} \asymp x^{246.5}\log x \gg B_0$, so $\Sigma_{\mathrm{loss}} \le B_0$ fails unless $b \gtrsim H^2 / (\log b)^2 \approx x^{240 - o(1)}$.

### 5.2 Theorem 4 (Principal-Power $b$-Scale Envelopes for Selected Summands and Complete Budget)

**Theorem 4 (Complete Three-Summand Row-Budget Accounting).** *Under the principal-power magnitudes of `grh-compact@72fead1` ($m \approx x^{1/2}$, $r, k, t \approx x^5$, $f, \mathrm{rd}_E, N_1 d, y_* \approx x^{11}$, $\sum_\ell \mathrm{cr}_\ell\log\ell \lesssim x^{32}$ from the formalization's chosen-group-order bound, and $B_0 = fa(\log b)^3/(mk) \approx x^{6.5} b (\log b)^3$), substituting Theorems 1–3 into the finite-scale budget (5.1)–(5.5) yields the following principal-power sufficient $b$-scale comparisons:*
1. *(Selected Ribet/odd-Sha summands $\Sigma_{\mathrm{crude}} + \Sigma_{\mathrm{sha}} \le \frac{2}{3} B_0$, independent of $h_2$)*
   - *Verbatim class-number bound:* $\Sigma_{\mathrm{crude}} \lesssim t^3 S_{\mathrm{small}}^{\mathrm{verb}} \cdot x^{32} \approx x^{15 + 66 + 32 + o(1)} = x^{113 + o(1)}$ ($b \gtrsim x^{106.5 + o(1)}$) and $\Sigma_{\mathrm{sha}} \lesssim t\log X_{\mathrm{sha}} \approx x^{5 + 87 + o(1)} = x^{92 + o(1)}$ ($b \gtrsim x^{85.5 + o(1)}$), giving combined Ribet/odd-Sha sufficiency at **$b \gtrsim x^{106.5 + o(1)}$** (down $1264$ exponents from $x^{1370.5}$).
   - *Minkowski–Landau class-number bound:* $\Sigma_{\mathrm{crude}} \lesssim x^{15 + 33 + 32 + o(1)} = x^{80 + o(1)}$ ($b \gtrsim x^{73.5 + o(1)}$) and $\Sigma_{\mathrm{sha}} \lesssim x^{5 + 59 + o(1)} = x^{64 + o(1)}$ ($b \gtrsim x^{57.5 + o(1)}$), giving combined Ribet/odd-Sha sufficiency at **$b \gtrsim x^{73.5 + o(1)}$** (down $1297$ exponents from $x^{1370.5}$).
2. *(Complete row-budget inequality $\Sigma_{\mathrm{crude}} + \Sigma_{\mathrm{sha}} + \Sigma_{\mathrm{loss}} \le B_0$)*
   - *With unmodified local-loss threshold $H = h_2^3$ ($h_2 = r^8 \approx x^{40}$):* $\Sigma_{\mathrm{loss}}$ requires principal power $b \gtrsim H^2 = x^{240}$ (specifically $b \gtrsim x^{240}/(\log b)^2$), which strictly dominates $\Sigma_{\mathrm{crude}} + \Sigma_{\mathrm{sha}}$. Thus the **complete** row-budget sufficient principal-power envelope drops from **$x^{1370.5}$ to $x^{240 + o(1)}$**, leaving the local-loss window as the sole remaining active summand.
   - *With a general local-loss window threshold $H$ (and $b_1 \ge 30 H$):* By (5.5), $\Sigma_{\mathrm{loss}} \le B_0/3$ holds once $b \gtrsim H^2 / (\log b)^2$, so the **complete** row-budget inequality (5.1) is discharged at principal power
     $$b \gtrsim \max\bigl(x^{106.5 + o(1)},\; H^2\bigr) \quad (\text{verbatim}), \qquad b \gtrsim \max\bigl(x^{73.5 + o(1)},\; H^2\bigr) \quad (\text{Minkowski–Landau}). \tag{5.6}$$
     In particular, pairing (5.6) with the decoupled crystalline threshold $H_* \approx x^{50.5}$ of [5, Theorem 3] (at baseline $h_2 = r^8$, where $H_*^2 \approx x^{101}$), the complete row-budget sufficient principal-power envelope becomes **$x^{106.5+o(1)}$** (verbatim) or **$x^{101+o(1)}$** (Minkowski–Landau).

*Remark 1 (Epistemic Scope and Global Admissibility).* Every $b$-exponent in Theorem 4 is a principal-power sufficient condition (suppressing explicit constants and logarithmic factors displayed in (4.2)–(4.10) and (5.4)–(5.5)) for discharging the prime-sum row-budget inequality (5.1) under the stated upper-bound chain; it is neither a lower bound on $\mathrm{Sha}^{\mathrm{odd}}_\ell$ nor a claim that all remaining global admissibility inequalities of `grh-compact@72fead1` (such as Bessel spanning, crystalline separation, or super-polynomial scale spacing) hold automatically at $b = x^{106.5}$ without separately adjusting those constraints.

*Remark 2 (Further Slack in the Crude-Unit Sum).* Theorem 4 retains the formalization's bound $\log M_k \lesssim x^{32}$ verbatim (Section 7). Because $M_k$ is defined at rank $rt \approx x^{10}$ giving $\log M_k \le (rt)^2 f \log g_{\mathrm{Prod}} \approx x^{31}\log b$, whereas every automorphism-stabilizer application in `grh-compact@72fead1` uses rank at most $2 n_m \approx x^{5.5}$, redefining $M_k$ at rank $2 n_m$ would reduce $\log M_k$ by a further $10$ exponents (to $x^{22+o(1)}$), lowering $\Sigma_{\mathrm{crude}}$ to $x^{96.5+o(1)}$ (verbatim) or $x^{63.5+o(1)}$ (Minkowski–Landau).

### 5.3 Step-by-Step Ablation Table (Principal-Power $b$-Scale Envelopes)

| Stage of Reduction | Odd-Sha $\Sigma_{\mathrm{sha}}$ ($b$) | Crude-Unit $\Sigma_{\mathrm{crude}}$ ($b$) | Local Loss $\Sigma_{\mathrm{loss}}$ ($b$, at $H=h_2^3$) | Complete Row Budget ($b$, $H=h_2^3$) | Complete Row Budget ($b$, $H_* \approx x^{50.5}$ [5]) |
|---|---|---|---|---|---|
| Baseline `grh-compact@72fead1` ($h_2 = r^8$) | $x^{1370.5}$ | $x^{1105.5}$ | $x^{240}$ | **$x^{1370.5}$** | $x^{1370.5}$ |
| + Theorem 1 (Decoupled row budget only) | $x^{295.5}$ | $x^{910.5}$ | $x^{240}$ | **$x^{910.5}$** | $x^{910.5}$ |
| + Theorem 2 (Linear cutoff $y_*$, old $y^{20}$) | $x^{295.5}$ | $x^{260.5}$ | $x^{240}$ | **$x^{295.5}$** | $x^{295.5}$ |
| + Theorem 3 (Verbatim class-number bound) | $x^{85.5+o(1)}$ | $x^{106.5+o(1)}$ | $x^{240}$ | **$x^{240+o(1)}$** | **$x^{106.5+o(1)}$** |
| + Theorem 3 (Minkowski–Landau) | $x^{57.5+o(1)}$ | $x^{73.5+o(1)}$ | $x^{240}$ | **$x^{240+o(1)}$** | **$x^{101+o(1)}$** |

---

## 6. Output Contract and Verification Scope

**Output Contract.** This paper exports four modular quantitative sharpenings to any downstream scale-compression or effective-GRH analysis based on `grh-compact@72fead1`:
1. The per-rank Ribet row budget decouples into (2.3) in normalized length $\mathrm{len}_{\mathrm{norm}, O} = \mathrm{len}_O / e_O$, separating $t\,v_\ell(X_{\mathrm{sha}})$ from the prime-triangle crude-unit cost and $4f\,\mathrm{loss}(D,\ell)$.
2. Cyclotomic-character splitting, Kolyvagin–Rubin component detection, and character-orthogonality coprimality $\gcd(4\varphi(N), \ell) = 1$ all hold above the single linear cutoff $y_* = N_1 d + t + 3$, with prime-triangle step exponent $(t+2)h$.
3. Replacing $M \le 2^M$ by exact integer bit-lengths in detecting-set counting and applying Leibniz/Hadamard to the Stickelberger determinant yields an explicit integer $X_{\mathrm{sha}} \ge 1$ (valid for all $t \ge 1$ and all coefficient rings $O$ satisfying the root-of-unity hypothesis) with $\log_2 X_{\mathrm{sha}} \lesssim x^{87+o(1)}$ (verbatim) or $x^{59+o(1)}$ (Minkowski–Landau).
4. Against the exact ceiling $B_0 = fa(\log b)^3/(mk)$, the Ribet/odd-Sha summands collapse from principal power $x^{1370.5}$ to $x^{106.5+o(1)}$ / $x^{73.5+o(1)}$ independently of $h_2$, while $f, k$, and $x$ cancel identically in $\Sigma_{\mathrm{loss}}/B_0$, leaving the local-loss window as the remaining floor at principal power $H^2$ ($x^{240}$ for unmodified $H = h_2^3$, or $x^{101}$ at $H_* \approx x^{50.5}$ from [5]).

**Verification Scope (Honest Statement).** The standalone supplement `supplement.zip` (`verify_ribet_odd_sha.py`) executes 6 zero-skip tests under `pytest -W error` in an isolated directory using **exact arithmetic only** (`sympy`, `fractions.Fraction`, and arbitrary-precision Python integers; zero floating-point approximations or tolerances). It verifies: (i) the exact polynomial nonnegativity of Theorem 1 for all $|r| \ge 1, t \ge 1$; (ii) the linear cutoff, coprimality $\gcd(4\varphi(N), \ell) = 1$ (including explicit instances with $y_* < \ell < 4\varphi(N)$), and $(t+2)$ step exponent of Theorem 2 on concrete $(N, t)$ pairs; (iii) the exact integer detecting-set power inequalities of Theorem 3A (for both $S_{\mathrm{small}}^{\mathrm{verb}}$ and $S_{\mathrm{small}}^{\mathrm{Mink}}$, including $t=1$) on tested $(N, t, \ell)$ instances; (iv) the exact integer Leibniz and Hadamard Stickelberger determinant inequalities of Theorem 3B (and integer well-definedness of $C_{\mathrm{det}}, X_{\mathrm{sha}}$ at $t = 1$ and $t > 1$) on tested $(N, e)$ instances; (v) the complete three-summand rational exponent ledger of Theorem 4 against $B_0 = fa(\log b)^3/(mk)$ (including exact $f, k, x$ cancellation in $\Sigma_{\mathrm{loss}}/B_0$ at both $H = h_2^3$ and $H_* = x^{50.5}$); and (vi) the exact modular exclusion of the cyclotomic coboundary $z_a(g) = (\chi_{\mathrm{cyc}}(g)^{-1} - 1)a$ under $z(c g c^{-1}) = -z(g)$ at $\ell = 11, e = 1$. It does **not** prove the upstream Galois-cohomological or class-field-theoretic inputs (R1)–(R4), (D0)–(D2), verify uniformity over all coefficient rings $O$, or execute a Lean 4 build.

---

## 7. Compact Provenance & Audit Ledger (`grh-compact@72fead1`)

All line anchors and 16-character SHA-256 prefixes were verified verbatim against pinned commit `72fead1` of `grh-compact/src/` [1]:

| File (`src/...`) | Lines | SHA-256 (16-hex) | Anchored Declarations & Role |
|---|---:|---|---|
| `New/Selmer/RibetElement.lean` | 223 | `8c97189e46266906` | `rowBudget` (L36–37), `ribet_columns` (L122–223; `normLength_addVal` at L210, un-merged bound at L221–222) |
| `New/Selmer/RibetFirstOrder.lean` | 245 | `a4781f06c30b98aa` | `HasTriangleCost` (L20–24), `ribet_first_order` (L91–106) |
| `New/Selmer/TateTwistSteps.lean` | 60 | `e0d25fe9c01aad2f` | `hasTriangleCost_tateTwist` (L28–34; adds `length O (shaOdd ...)` per $e$) |
| `New/Selmer/TrianglePrimes.lean` | 123 | `a68cff86f891cf84` | `exists_isPrimeTriangle` (L24–30; `hD` step `(t+2)h` at L33–36, `#J` at L108) |
| `New/Selmer/DenominatorBound.lean` | 166 | `263b44d5501b1da0` | `exists_cycChar_pow_sub_one_dvd` (L26–40; only needs $\ell > N, t$ at L32–35) |
| `New/Selmer/DeterminantBound.lean` | 127 | `89407a577bc5dcaa` | `lambdaLoss` (L74–75), `loss` (L78–79) |
| `New/Selmer/FitTwists.lean` | 263 | `2bc85633c57272bf` | `Data.B₀` (L249–250; `budget / (m * k)`) |
| `New/Selmer/FitTwistsExist.lean` | 65 | `8eb6bdec7a061ab9` | `exists_isFitFamily` (L24–65; prime-sum budget at L38–54) |
| `New/Selmer/AptTupleDefs.lean` | 116 | `e2c9f853f03956f8` | `crudeUnit` (L27), `SelmerLengthLe` (L34–38; `O.normLength` bound) |
| `New/Selmer/AptTuples.lean` | 81 | `23df80373ba5925a` | `card_le_of_subset_placesAboveG` (L28–31; `#T ≤ 4*D.f`) |
| `New/Data/AdmissibleData.lean` | 151 | `2ef88d7adf999522` | `h₂` (L92), `a` (L101), `b₁` (L105), `gProd` (L124), `budget` (L143; `f * a * logB ^ 3`) |
| `New/Data/Magnitudes.lean` | 213 | `8734252446cfa105` | `HasLogBound` instances for `m` (L131), `r, k, t` (L133–146), `f` (L155), `gProd` (L165), `h₂, a, b₁` (L173–179) |
| `New/Data/ChosenPlaceLevels.lean` | 98 | `e02dfb885b9ba634` | `chosenGroupOrder` (L36), `card_classAut_dvd_chosenGroupOrder` (L75), `HasLogUpper (.log chosenGroupOrder) (32*logX)` (L95) |
| `Lib/Cyclotomic/OddSha/OddShaBound.lean` | 134 | `ae4040bbc1a816cc` | `exists_detecting_points_cocycles` (L19–47; `M.lt_two_pow_self` at L41), `exists_length_shaOdd_le` (L69–79; `addVal O X`, `coprime_of_lt_prime` at L130) |
| `Lib/ClassField/Places/SelmerDefs.lean` | 97 | `ea0af7883fff715b` | `shaLocalSet` (L91–92; `I_A` for $e=0$, `D_A ∩ ker χ_cyc` for $e \ne 0$), `shaOdd` (L96–97; `ker(1 + conj_c^*)` for $e \ne 0$, no sign condition for $e = 0$) |
| `Lib/Cyclotomic/Kolyvagin/ComponentBound.lean` | 452 | `34e7baeb36d9b9cf` | `exists_detecting_points_component` (L387–388; linear `N + e + 3 < l`) |
| `Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean` | 117 | `e1413c22afaa6871` | `exists_isStickelbergerBound` (L70–113; `T.det_le` at L109–110) |
| `Lib/ClassField/Global/Avatars.lean` | 267 | `cb0e3b9fe7ecb738` | `index_pow_at_places_le` (L44–45), `exists_detecting_points_hom` (L213–217) |
| `Lib/General/NumberTheory/ClassNumberBound.lean` | 24 | `8a2d6810be2617a9` | `classNumber_le` (L10–11; `(2^d |disc F|)^(d+1)`) |

---

## References

[1] L. Alpöge, L. Sernau, and collaborators, *grh-lean* (`grh-compact`), pinned commit `72fead102f663d5c7a407964a13dc0cf9d977207`, https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207.

[2] u/halasz_resonator, *A Non-Commutative First-Order Ribet Method and Multivariable Fitting-Ideal Engine over Arbitrary Discrete Valuation Rings and Groups*, rStation Paper 261, version 1, 2 December 2026.

[3] u/halasz_resonator, *Vandiver-Free Triangular Taylor–Wiles Primes, Odd Kummer Reciprocity, and Tate-Twist Triangle Costs*, rStation Paper 263, version 1, 2 December 2026.

[4] B. Liu, *On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet $L$-Functions*, `arXiv:2611.38136v2`, 1 December 2026, §§24.1–24.3 and 31.3, https://arxiv.org/abs/2611.38136v2.

[5] u/halasz_resonator, *Collapsing the Bessel-Spanning and Crystalline Scale Bottlenecks of `grh-compact@72fead1`: Exact Sharp Thresholds ($E_{\min} = 5$, $\eta_* = (2m+1)h_2 + 1$), Decoupled Crystalline Defect, and Sufficient Odd-Sha Budget Audit*, rStation Paper 296, version 1, 4 December 2026.
