# Collapsing the Bessel-Spanning and Crystalline Scale Bottlenecks of `grh-compact@72fead1`: Exact Sharp Thresholds ($E_{\min} = 5$, $\eta_* = (2m+1)h_2 + 1$), Decoupled Crystalline Defect, and Sufficient Odd-Sha Budget Audit

## Abstract

In the condensed Lean 4 formalization of the Alpöge–Sernau proof of the Generalized Riemann Hypothesis (`grh-compact@72fead1` [1]), the quantitative scale hierarchy $x \ll x_1 \ll b$ is dominated on the $b$-side by the Bessel-spanning size hypothesis $(200 f k \,\mathrm{rd}_E)^{1000} \le b$ (requiring $b \gtrsim x^{27000}$, or $K \ge 270$ under a coupled hierarchy $x^K \le x_1$ with $x_1^{100} \le b$) and on the $x_1$-side (among finite-place constraints) by the crystalline Selmer defect bound $99 x h_2^3 \lesssim x_1$ ($\approx x^{121}$ at the baseline half-gap $h_2 = r^8 \approx x^{40}$).

We resolve both bottlenecks unconditionally in self-contained mathematical prose anchored directly to pinned commit `72fead1` of `grh-compact`:

1. **Exact Bessel-Spanning Exponent Collapse (Theorems 1A–1B):** An exhaustive audit of all direct and indirect call sites shows that the Bessel-spanning size hypothesis enters only two estimates—the inverse lattice-discriminant sum and the open-cell mass versus top-level class-size comparison. Replacing the exponent $1000$ by $E = 5$ preserves both estimates unconditionally (with exact real threshold $E > 4 + O(\varrho/k)$ for the lattice-discriminant sum and $E > 1 + O(\varrho^{-2})$ for the open-cell comparison once the constant factor $3\log 2 \le \log b$ is used directly, or $E \ge 5$ even keeping the formalization's exact $3\log\tau$ slack). We prove a matching architecture-level counterexample at $E = 4$ showing that $E_{\min} = 5$ is the sharp minimum integer for the lattice-discriminant bounding strategy. This collapses the Bessel-spanning lower bound on $b$ by a factor of $200$, from $b \gtrsim x^{27000}$ to $b \gtrsim x^{135}$.
2. **Exact Two-Sided Row Low-Jump Window (Theorem 2):** We prove that the low Hodge–Tate jumps of every auxiliary row satisfy the exact cancellation $w_j - w_\ell + h_2 = (2(j-\ell)+1)h_2$ with $1 \le j, \ell \le m$, yielding the sharp two-sided bounds $h_2 - \lfloor t/2\rfloor \le |u| \le (2m-1)h_2 + \lfloor t/2\rfloor$ (attained at $(j,\ell) = (m,1)$) and window-shift bound $\delta \le (2m+1)h_2 - 2t$. Replacing the formalization's coarse window radius $\eta = h_2^2 + 1 \approx x^{80}$ by the tight radius $\eta_* = (2m+1)h_2 + 1 \approx x^{40.5}$ removes a factor of $h_2/(2m) \approx x^{39.5}$ of pure coarsening slack.
3. **Decoupled Crystalline Defect Theorem (Theorem 3):** Decoupling the crystalline case-split and local-loss threshold $H$ from the hardcoded cube $h^3$, preserving the already-proved ramification bound $e \le 2f$ and the exact log-factor $4m+1$ (instead of coarsening both to $h$), we prove that all three branches of the crystalline defect estimate (sparse thick letters for $\ell \le Q$, two-sizes for $\ell > Q$ with $v \ge H$, and few low jumps for $\ell > Q$ with $v < H$) hold unconditionally for $H \ge \max\bigl(99((\eta+W)Q + \eta + h),\; e_{\max} Q^2,\; \lceil 18(4m+1)Q^2/99\rceil\bigr)$. With $\eta = \eta_*$, for any half-gap $h_2 = x^\alpha$ ($\alpha \ge 20.5$), this collapses the crystalline constraint on $x_1$ from $x^{1+3\alpha}$ to $x^{1+\alpha+10.5}$: from $x^{121}$ to $x^{51.5}$ at the baseline $h_2 = r^8$ ($\alpha = 40$), and parametrically to $x^{46}$ at $\alpha = 34.5$ and $x^{41.5}$ at $\alpha = 30$, while shrinking the local-loss prime-sum $b$-requirement from $x^{239.5}$ to $x^{100.5}$ ($\alpha = 40$).
4. **Coupled Scale Hierarchy & Sufficient Odd-Sha Budget Audit (Theorem 4):** Auditing the formalization's remaining global row-budget upper-bound chain, substituting the formalization's upper bound $X_{\mathrm{sha}} \le 2^{4(N_1 d + t + 3)^{27}} h_E$ into the Ribet row-budget inequality $h_2^{27}\log X_{\mathrm{sha}} \le B_0/2$ yields a **sufficient worst-case condition** $b \gtrsim x^{27\alpha + 290}$ ($x^{1370}$ at $\alpha = 40$, $x^{1221.5}$ at $\alpha = 34.5$, $x^{1100}$ at $\alpha = 30$)—a sufficient envelope of the un-sharpened upper-bound chain rather than a lower bound on the true $X_{\mathrm{sha}}$. Under any coupled hierarchy $x^K \le x_1$ with $x_1^{100} \le b$, every sufficient $b$-condition in the formalization—$\mathrm{Size}(5)$ ($K \ge 1.35$), the decoupled local-loss prime sum ($K \ge 1.005$), and even the un-sharpened sufficient row-budget envelope ($K \ge 13.7$ at $\alpha = 40$)—is strictly inactive relative to the crystalline $x_1$-bound ($K \ge 51.5$), collapsing the combined Bessel + crystalline + row-budget floor from $K = 270$ to $K = 52$ (at $h_2 = r^8$).

An accompanying standalone, zero-skip Python/SymPy verification supplement (`supplement.zip`) checks every displayed polynomial identity, threshold sign, boundary counter-ablation, concrete multi-branch integer instance, and rational exponent ledger in exact arithmetic (SymPy, `fractions.Fraction`, and exact integers; it does not execute a Lean 4 build).

---

## 1. Introduction and Positioning in the Literature

### 1.1 System Role in the `grh-compact@72fead1` Contradiction Machine

The condensed Alpöge–Sernau proof of GRH (`grh-compact@72fead1`) operates as a four-stage contradiction machine driven by a hierarchy of logarithmic scales $x \ll x_1 \ll b$ attached to a cyclotomic CM field $E = K(\zeta_{N_1})$ of degree $2f$ and root discriminant $\mathrm{rd}_E$:

- **(I) Zero-to-Colength Transducer:** An off-line zero of a Dirichlet $L$-function forces a negative prime-error term in the global direction cost, which must be absorbed by the global error budget $f a (\log b)^3$ with $a \approx x b$.
- **(II) Area-Law Adiabatic Channel:** Iterated theta lifts of length $m \asymp x^{1/2}$ and rank $r \asymp x^5$ (with $k = r + 1 - m \asymp x^5$, $t = 5r \asymp x^5$, and half-gap $h_2 = r^8 \asymp x^{40}$) propagate determinant volumes across $m$ steps while keeping the boundary-to-volume ratio small.
- **(III) Anti-Aliasing & Syndrome-Decoding Shield:** At finite places, Ribet's method and local crystalline cohomology bound the congruence denominators of theta lifts by a prime-summed local loss, while at infinite places, Bessel-function filling guarantees that a sparse family of translates almost spans the row space (defect $\le 4/b^2$).
- **(IV) Quantization Floor:** All quantitative estimates are closed by a single logarithmic size calculus driven by the scale inequalities between $x$, $x_1$, and $b$.

The present paper audits the **quantitative impedance** of Stage (III) (both its archimedean/adelic Bessel-spanning half and its $p$-adic crystalline Selmer half) against Stage (IV). Specifically, we distinguish *removable coarsening slack*—where an intermediate bound replaces a tight quantity by an unnecessarily large power for proof-engineering convenience—from *active structural facets* that govern the true minimum scale hierarchy of the proof.

### 1.2 Relation to Prior Work

| Contribution | Scope | Bessel Spanning ($b$) | Crystalline Bound ($x_1$) | Local-Loss Prime Sum ($b$) | Sufficient Row-Budget $b$-Envelope |
|---|---|---|---|---|---|
| `grh-compact@72fead1` [1] | Full Lean 4 GRH proof | $(200 f k\,\mathrm{rd}_E)^{1000} \le b$ ($\approx x^{27000}$) | $99 x h_2^3 \lesssim x_1$ ($\approx x^{121}$ at $h_2 = r^8$) | $x^{239.5}$ ($H = h_2^3$) | Masked by $x^{27000}$ |
| Baiying Liu [2] | Full written prose exposition of the GRH proof | Follows baseline formalization | Follows baseline formalization | Follows baseline formalization | Follows baseline formalization |
| **This paper** | **Exact Bessel & crystalline bottleneck reduction** | **Exact $E_{\min} = 5$: $b \gtrsim x^{135}$ ($200\times$ reduction; $E=4$ counterexample)** | **Decoupled $H_*$ + exact $\eta_* = (2m+1)h_2+1$: $x^{51.5}$ ($\alpha=40$), $x^{46}$ ($\alpha=34.5$), $x^{41.5}$ ($\alpha=30$)** | **$x^{100.5}$ ($\alpha=40$), $x^{89.5}$ ($\alpha=34.5$), $x^{80.5}$ ($\alpha=30$)** | **Audits un-sharpened upper-bound envelope $b \gtrsim x^{1370}$ ($x^{1100}$ at $\alpha=30$); inactive under $x_1^{100} \le b$** |

---

## 2. Pillar 1: Exact Collapse of the Bessel-Spanning Bottleneck (Exponent $1000 \to 5$)

### 2.1 Setup and Exhaustive Call-Site Audit

Let $E$ be a CM field with $f \ge 1$ infinite places (so $[E:\mathbb{Q}] = 2f$) and root discriminant $\mathrm{rd}_E = |D_E|^{1/(2f)}$, so that $|D_E|^{1/4} = \mathrm{rd}_E^{f/2}$ and the profinite volume of $\widehat{\mathcal{O}}_E$ satisfies $\mathrm{vol}(\widehat{\mathcal{O}}_E) = \mathrm{rd}_E^{-f}$. Fix shape parameters $\varrho \ge 10^5$, $n := \varrho + 1$, and $k \ge 1000(2\varrho + 2)^9 = 512{,}000\,n^9$. Let $b \ge 1000$, let $N \ge 5$ be a split prime satisfying
$$N \le b^{60 n},$$
let $g = q_0 q_1$ with $b^{19} \le g \le b^{23}$, and define the tail scale
$$\tau := b^{k f / 4}.$$

Consider the generalized Bessel-spanning size hypothesis with real exponent $E > 0$:
$$\mathrm{Size}(E): \qquad \bigl(200\, f\, k\, \mathrm{rd}_E\bigr)^E \le b. \tag{2.1}$$

An exhaustive search across all 30+ modules of `grh-compact@72fead1` (see Section 7) confirms that the field $\mathrm{Size}(1000)$ is **never** invoked by the helper bundle of basic size inequalities (which uses only $2 \le g$, $2 \le \tau$, $1000 \le b$, and positivity), and is used in **exactly two lemmas** in the entire proof:
1. The inverse lattice-discriminant sum over double-coset classes and codimension-$s$ subspaces;
2. The comparison between the product of local open-cell masses and the squared top-level class size.

We analyze both estimates with exact algebra.

### 2.2 Theorem 1A (Exact Inverse Lattice-Discriminant Sum and $E=4$ Counter-Ablation)

**Input Contract (1A).** Assume the standard filling admissibility bounds: $\varrho \ge 10^5$, $k \ge 1000(2\varrho+2)^9$, $b \ge 1000$, $N \le b^{60(\varrho+1)}$, the index lower bound
$$\left(\frac{N^k}{b}\right)^f \le [K_f : K_f \cap \mathrm{Stab}(\Lambda)], \tag{2.2}$$
the congruence-index sum bound yielding a factor $(\mathrm{genIndex}(\bar\pi))^{1+s} = N^{f(s+1)}$, and the sublattice-discriminant sum bound
$$\sum_{\substack{T \subset E^k \\ \mathrm{codim}(T)=s}} d(u, T)^{-(k+1)} \le \bigl(200 f k\,\mathrm{rd}_E\bigr)^{f(k+1)s}. \tag{2.3}$$

**Theorem 1A.** *Under Input Contract (1A) and $\mathrm{Size}(E)$, the global inverse lattice-discriminant inequality*
$$\sum_{c} \sum_{\substack{T \subset E^k \\ \mathrm{codim}(T)=s}} d(c, T)^{-(k+1)} \le \frac{\#(\mathrm{Classes})}{N^{k f}}\, \tau^{s+1} \tag{2.4}$$
*follows from the combination of (2.2)–(2.3) for all integers $s \ge 0$ if and only if*
$$E \ge \frac{4(k + 1)}{k - 240(\varrho + 1)} \quad \text{and} \quad k \ge 240(\varrho + 1) + 4. \tag{2.5}$$
*In particular:*
- *(Positive bound) $\mathrm{Size}(5)$ is unconditionally sufficient for all $\varrho \ge 10^5$, $k \ge 1000(2\varrho+2)^9$, and all $s \ge 0$.*
- *(Architecture-level sharpness) At $E = 4$, the combined upper bound exceeds the right-hand side of (2.4) for every codimension*
$$s > \frac{4k - 960\varrho - 976}{960\varrho + 964}. \tag{2.6}$$

*Proof.* Dividing both sides of the combined bound from (2.2), (2.3), and the congruence factor $N^{f(s+1)}$ by $\#(\mathrm{Classes}) / N^{kf}$ reduces (2.4) to
$$b^f \cdot N^{f(s+1)} \cdot (200 f k\,\mathrm{rd}_E)^{f(k+1)s} \le \tau^{s+1} = b^{k f(s+1)/4}. \tag{2.7}$$
Applying $N \le b^{60(\varrho+1)}$ and $\mathrm{Size}(E)$ (in the form $(200 f k\,\mathrm{rd}_E) \le b^{1/E}$), taking logarithms, dividing by $f \log b > 0$, and multiplying by $4E > 0$ yields the exact linear surplus in $s$:
$$\Delta_{\mathrm{BB}}(s; E) := 4E\left(\frac{k(s+1)}{4} - 1 - 60(\varrho+1)(s+1) - \frac{(k+1)s}{E}\right) = c_0(E) + c_1(E)\,s,$$
where
$$c_0(E) = E\bigl(k - 240\varrho - 244\bigr), \qquad c_1(E) = (E - 4)k - 240 E(\varrho + 1) - 4.$$
For $c_0(E) + c_1(E)s \ge 0$ to hold for all integers $s \ge 0$, it is necessary and sufficient that $c_0(E) \ge 0$ and $c_1(E) \ge 0$, which is equivalent to (2.5).

At $E = 5$, we obtain
$$c_0(5) = 5k - 1200\varrho - 1220, \qquad c_1(5) = k - 1200\varrho - 1204.$$
Writing $\varrho = 10^5 + \delta_\varrho$ and $k = 1000(2\varrho+2)^9 + \delta_k$ with $\delta_\varrho, \delta_k \ge 0$, we have $k \ge 512{,}000(10^5 + 1)^9 \gg 1200\varrho + 1220$, so both $c_0(5) > 0$ and $c_1(5) > 0$ hold identically.

Conversely, at $E = 4$, the coefficient $c_1(4) = -960\varrho - 964 < 0$ is strictly negative, while $c_0(4) = 4k - 960\varrho - 976 > 0$. Hence $\Delta_{\mathrm{BB}}(s; 4) < 0$ for every integer $s$ satisfying (2.6). $\square$

*Remark (Scope of Sharpness).* The counterexample at $E = 4$ shows that $E_{\min} = 5$ is sharp for the exact bounding inequality (2.7) of the lattice-discriminant block bound. It does not exclude a deeper proof that improves $\tau = b^{kf/4}$ or avoids raising (2.3) uniformly against $b$.

---

### 2.3 Theorem 1B (Exact Open-Cell Mass vs. Class-Size Comparison)

**Input Contract (1B).** Let $\gamma$ be a near element with $x := \prod_v |\Phi_v(\mathfrak{g}(\gamma))| \ge 1$. Write $K := \bigl(\prod_v |\kappa_v|\bigr)^{1/f} \ge 1$ (since $|\kappa_v| \ge 1$ for every $v$), $\mathrm{boxSize} = b^{2n^2}$, and recall the exact definitions:
- $\mathrm{frameScaleProd} = \prod_v \prod_{a=0}^{\varrho} \bigl(|\kappa_v|^{2(\varrho-a)}/N\bigr)^{k + 2(\varrho-a)} = K^{f S_K} N^{-f S_N}$, where $S_K = \sum_{j=0}^{\varrho} 2j(k+2j)$ and $S_N = \sum_{j=0}^{\varrho}(k+2j)$;
- $\mathrm{siegelConst} = \bigl(\pi^k / ((k-1)!\,N^k)\bigr)^f |D_E|^{1/4} \mathrm{vol}(\widehat{\mathcal{O}}_E)^k$;
- $\mathrm{packetConst} / \mathrm{countWeight}_0 = g^{f\varrho(2k+2\varrho+1)} N^{kf}\,\mathrm{siegelConst}$;
- $\prod_v g_v = x \cdot K^{2f\varrho(\varrho+1)} N^{-2f(\varrho+1)}$;
- $\prod_v \mathrm{cellMass}_v = \bigl(b^{18\cdot 10^5 n^7}\bigr)^f \bigl(\prod_v g_v\bigr)^{-(10^5 n^4 + k - 1)} (\#\mathrm{BesselCoord})^2 \cdot 2^{f(k-1)} / (\mathrm{besselDegree} \cdot c_G^f)$;
- $\mathrm{classSize}_\top(x)^2 = \tau^4\,\mathrm{mainEnergy} / \bigl(\mathrm{countWeight}_0 \cdot g^{2\varrho k f} \cdot x^{k+1}\bigr)$.

Assume the admissibility mass inequality
$$\mathrm{packetConst} \le (1 + b^{-9})\,\mathrm{mainEnergy}\cdot\mathrm{besselDegree}\cdot c_G^f \cdot \mathrm{vol}(\widehat{\mathcal{O}}_E)^{-n}\left(\frac{\nu \cdot \mathrm{frameScaleProd}}{\#\mathrm{BesselCoord}}\right)^2. \tag{2.8}$$

**Theorem 1B.** *Under Input Contract (1B) and $\mathrm{Size}(E)$, let*
$$\mathcal{L} := \log\left(\frac{(\nu \cdot \mathrm{classSize}_\top(x)/2)^2}{\prod_v \mathrm{cellMass}_v}\right).$$
*Applying (2.8), $2 \le \pi$, $(k-1)! \le k^k$, and $1 + b^{-9} \le 2$ yields the exact logarithmic lower bound*
$$\begin{aligned}
\mathcal{L} &\ge f\bigl(k - 1{,}800{,}000\,n^7\bigr)\log b \;-\; 2f n^2\bigl(10^5 n^3 - 1\bigr)\log N \\
&\quad +\; f\varrho(2\varrho + 1)\log g \;+\; \bigl(10^5 n^4 - 2\bigr)\log x \\
&\quad +\; \frac{2}{3}f\varrho n\bigl(300{,}000\,n^4 - 4\varrho - 5\bigr)\log K \;+\; (f - 3)\log 2 \\
&\quad -\; f\Bigl(k + \varrho + \frac{1}{2}\Bigr)\log \mathrm{rd}_E \;-\; f k\log k.
\end{aligned} \tag{2.9}$$
*Consequently:*
1. *(Clean bound) Using $N \le b^{60n}$, $3\log 2 \le \log b$ (from $b \ge 1000$), and $\mathrm{Size}(E)$, we have $\mathcal{L} \ge 0$ (i.e., $\prod_v \mathrm{cellMass}_v \le (\nu\cdot\mathrm{classSize}_\top(x)/2)^2$) for every integer $E \ge 2$ (asymptotic real threshold $E > 1 + O(\varrho^{-2})$).*
2. *(Verbatim formalization slack) Even if one retains the formalization's exact tactic $3\log 2 \le 3\log\tau = \frac{3}{4}kf\log b$ (which forfeits $\frac{3}{4}kf\log b$ of surplus), $\mathcal{L} \ge 0$ still holds unconditionally for $E = 5$ (and fails at $E = 4$).*

*Proof.* Substituting (2.8) into $\mathcal{L}$ cancels $\mathrm{mainEnergy}$, $\mathrm{besselDegree}$, $c_G^f$, $\nu^2$, and $(\#\mathrm{BesselCoord})^2$ identically, leaving
$$\begin{aligned}
\mathcal{L} &\ge \log\frac{\mathrm{packetConst}}{\mathrm{countWeight}_0} - \log(1+b^{-9}) + n\log\mathrm{vol}(\widehat{\mathcal{O}}_E) - 2\log\mathrm{frameScaleProd} \\
&\quad + kf\log b - 2\varrho k f\log g - (k+1)\log x - 2\log 2 - 1{,}800{,}000\,f n^7\log b \\
&\quad + (10^5 n^4 + k - 1)\log\Bigl(\prod_v g_v\Bigr) - f(k-1)\log 2.
\end{aligned}$$
Using $\log\mathrm{vol}(\widehat{\mathcal{O}}_E) = -f\log\mathrm{rd}_E$, $\log|D_E|^{1/4} = \frac{f}{2}\log\mathrm{rd}_E$, $\log(1+b^{-9}) \le \log 2$, and the elementary sum identities
$$S_K = \frac{\varrho n(3k + 4\varrho + 2)}{3}, \qquad S_N = n(k + \varrho),$$
a direct polynomial expansion (independently verified in exact symbolic arithmetic in the accompanying verification script) gives every coefficient in (2.9):
- In $\log g$: $f\varrho(2k+2\varrho+1) - 2\varrho k f = f\varrho(2\varrho+1) > 0$.
- In $\log x$: $(10^5 n^4 + k - 1) - (k + 1) = 10^5 n^4 - 2 > 0$.
- In $\log K$: $2f\varrho n(10^5 n^4 + k - 1) - 2f S_K = \frac{2}{3}f\varrho n(300{,}000 n^4 - 4\varrho - 5) > 0$.
- In $\log N$: $2f S_N - 2fn(10^5 n^4 + k - 1) = -2fn^2(10^5 n^3 - 1)$.
- In $\log\mathrm{rd}_E$: $\frac{f}{2} - f k - f n = -f(k + \varrho + \frac{1}{2})$.
- In $\log k$: $-fk$.
- In $\log 2$: $fk - f(k-1) - 3 = f - 3$.

Since $\log g, \log x, \log K \ge 0$ and $200 f \ge 1$, we combine the $\log\mathrm{rd}_E$ and $\log k$ terms via
$$f\Bigl(k + \varrho + \frac{1}{2}\Bigr)\log\mathrm{rd}_E + f k\log k \le f\Bigl(k + \varrho + \frac{1}{2}\Bigr)\log(200 f k\,\mathrm{rd}_E) \le \frac{f(k + \varrho + \frac{1}{2})}{E}\log b.$$
Applying $\log N \le 60 n\log b$ and $-3\log 2 \ge -\log b$ (since $b \ge 1000 > 8$) yields
$$\frac{\mathcal{L}}{f\log b} \ge k\left(1 - \frac{1}{E}\right) - \frac{\varrho + \frac{1}{2}}{E} - 1{,}800{,}000\,n^7 - 120\,n^3(10^5 n^3 - 1) - 3.$$
Since $k \ge 512{,}000\,n^9$ and $n \ge 10^5 + 1$, the leading term $k(1 - 1/E) \ge 256{,}000\,n^9$ (for $E \ge 2$) dominates the $O(n^7)$ negative terms by more than $10^9$. If instead one retains $-3\log 2 \ge -\frac{3}{4}kf\log b$, the coefficient of $k$ becomes $\frac{1}{4} - \frac{1}{E}$, which is $+\frac{1}{20}$ at $E = 5$ (giving a positive margin exceeding $2.56 \times 10^{49}$ at $\varrho = 10^5$) and negative at $E = 4$. $\square$

### 2.4 Quantitative Consequence for the Scale Hierarchy

In `grh-compact@72fead1`, the logarithmic magnitude bounds give $f \approx x^{11}$, $k \approx x^5$, and $\mathrm{rd}_E \approx x^{11}$ (up to lower-order factors of $(\log b)^{1/5}$ and $e^c$), so $200 f k\,\mathrm{rd}_E \approx x^{27}$. Replacing $\mathrm{Size}(1000)$ by $\mathrm{Size}(5)$ collapses the Bessel-spanning constraint on $b$ by a factor of $200$:
$$b \gtrsim (200 f k\,\mathrm{rd}_E)^{1000} \approx x^{27000} \quad \Longrightarrow \quad b \gtrsim (200 f k\,\mathrm{rd}_E)^5 \approx x^{135}.$$
Under any coupled hierarchy $x^K \le x_1$ with $x_1^{100} \le b$, this lowers the Bessel-spanning $K$-requirement from $K \ge 270$ to $K \ge 1.35$, removing Bessel spanning completely as an active bottleneck.

---

## 3. Pillar 2: Exact Two-Sided Row Low-Jump Window ($\eta_* = (2m+1)h_2 + 1$)

### 3.1 Exact Definition and Cancellation

Recall the row parameters of `grh-compact@72fead1`: positive integers $m, r, k, t, h_2$ satisfying $r + 1 = k + m$, $t = 5r$, $h = 2h_2$, and $t < h_2$. At each infinite place $v$ of $E$, the $j$-th weight ($0 \le j \le m$) is
$$w_j(v) := b_v + j h + h_2,$$
where $b_v \in \{b_1, b_2\}$ depends only on whether $v$ is thick or thin. For $0 \le q < r$, the auxiliary row parameter is
$$\varsigma_q(v) := \begin{cases} \lfloor k/2 \rfloor - 1 - q & \text{if } q + 1 < k, \\ h_2 - w_{q + 2 - k}(v) & \text{if } k - 1 \le q < r. \end{cases} \tag{3.1}$$
For a lift index $j \in \{1, \dots, m\}$ and a complex embedding $\sigma$ above $v = [\sigma]$ with CM sign $\operatorname{sgn}(\sigma) \in \{\pm 1\}$, the Hodge–Tate jumps of the $j$-th auxiliary row are the $r$ integers
$$u_q(\sigma; j) := \lfloor t/2 \rfloor - \operatorname{sgn}(\sigma)\bigl(\varsigma_q(v) + w_j(v)\bigr), \qquad 0 \le q < r. \tag{3.2}$$

In `grh-compact@72fead1`, the low jumps ($k-1 \le q < r$) are bounded crudely by $|u_q| \le h_2^2$, forcing the jump-window radius $\eta = h_2^2 + 1 \approx x^{80}$. The following theorem gives the exact two-sided range.

### 3.2 Theorem 2 (Sharp Low-Jump Window and Shift Bound)

**Theorem 2.** *Assume $r + 1 = k + m$, $t = 5r$, $h = 2h_2$, and $t < h_2$. Then for every $j \in \{1, \dots, m\}$, every complex embedding $\sigma$ above $v = [\sigma]$, and every $0 \le q < r$:*
1. *(High jumps) If $q + 1 < k$, then $|\operatorname{sgn}(\sigma)\,u_q(\sigma; j) + w_j(v)| \le t$.*
2. *(Low jumps — exact two-sided bounds) If $k - 1 \le q < r$, let $\ell := q + 2 - k \in \{1, \dots, m\}$. Then $b_v$ cancels identically,*
$$\varsigma_q(v) + w_j(v) = \bigl(2(j - \ell) + 1\bigr)h_2, \tag{3.3}$$
*and $u_q(\sigma; j)$ satisfies the sharp two-sided bounds*
$$h_2 - \lfloor t/2 \rfloor \le |u_q(\sigma; j)| \le (2m - 1)h_2 + \lfloor t/2 \rfloor < (2m + 1)h_2. \tag{3.4}$$
*Both endpoints of (3.4) are attained: the minimum at $(j, \ell) = (1, 1)$ with $\operatorname{sgn}(\sigma) = +1$, and the maximum at $(j, \ell) = (m, 1)$ with $\operatorname{sgn}(\sigma) = -1$. In particular, whenever $t \le h_2$, every low jump satisfies $h_2/2 \le |u_q(\sigma; j)| < (2m+1)h_2$.*
3. *(Window shift compatibility) For every $0 \le i \le m$, the shifted window base $\delta_i := i h + h_2 - 2t = (2i+1)h_2 - 2t$ satisfies*
$$\delta_i \le (2m + 1)h_2 - 2t < \eta_* := (2m + 1)h_2 + 1. \tag{3.5}$$
*Moreover, the constant $2m+1$ in $\eta_*$ cannot be reduced to $2m$: at $i = m$, $\delta_m = (2m+1)h_2 - 2t > 2m h_2$ whenever $h_2 > 2t$.*

*Proof.*
1. For $q + 1 < k$, $\operatorname{sgn}(\sigma)\,u_q(\sigma; j) + w_j(v) = \operatorname{sgn}(\sigma)\lfloor t/2 \rfloor - \varsigma_q(v)$. Since $0 \le q \le k - 2$, we have $|\varsigma_q(v)| = |\lfloor k/2 \rfloor - 1 - q| \le k/2 \le r/2 < t/2$, so $|\operatorname{sgn}(\sigma)u_q + w_j(v)| \le \lfloor t/2 \rfloor + t/2 \le t$.
2. For $k - 1 \le q \le r - 1$, since $r + 1 = k + m$ we have $1 \le \ell = q + 2 - k \le r + 1 - k = m$. Substituting $w_j(v) = b_v + 2 j h_2 + h_2$ and $w_\ell(v) = b_v + 2\ell h_2 + h_2$ into (3.1) gives
$$\varsigma_q(v) + w_j(v) = h_2 + w_j(v) - w_\ell(v) = \bigl(2(j - \ell) + 1\bigr)h_2,$$
proving (3.3). As $j, \ell$ range independently over $\{1, \dots, m\}$, the integer $d := j - \ell$ ranges over $\{-(m-1), \dots, m-1\}$, so $2d + 1$ ranges over odd integers in $\{-(2m-3), \dots, 2m-1\}$. Thus $1 \le |2d+1| \le 2m - 1$, with $|2d+1| = 1$ at $d = 0$ and $|2d+1| = 2m-1$ at $d = m-1$. By the triangle inequality on $u_q = \lfloor t/2 \rfloor - \operatorname{sgn}(\sigma)(2d+1)h_2$,
$$h_2 - \lfloor t/2 \rfloor \le |u_q| \le (2m - 1)h_2 + \lfloor t/2 \rfloor.$$
Equality holds at the stated $(j, \ell, \operatorname{sgn}(\sigma))$, and since $\lfloor t/2 \rfloor < h_2$, the upper bound is strictly less than $2m h_2 < (2m+1)h_2$.
3. For $0 \le i \le m$, $\delta_i = (2i+1)h_2 - 2t \le (2m+1)h_2 - 2t < (2m+1)h_2 + 1 = \eta_*$, and when $h_2 > 2t$ we have $\delta_m - 2mh_2 = h_2 - 2t > 0$. $\square$

---

## 4. Pillar 3: Decoupled Crystalline Defect Theorem ($x^{121} \to x^{51.5} / x^{46} / x^{41.5}$)

### 4.1 Why the Formalization Required $x^{121} \le x_1$

In the local crystalline defect bound (Section 7), the single quantity $h^3$ (with $h = h_2 = r^8 \approx x^{40}$) is hardcoded in four distinct roles:
1. The upper bound $99((\eta + W)Q + \eta + h) \le h^3$ needed to absorb the jump-window width $W + 4\eta$ in the two-sizes regime ($\ell > Q$, $v \ge h^3$);
2. The sparse-thick logarithm horizon $J = \lfloor \log_\ell(h^3) \rfloor$ in the small-prime regime ($\ell \le Q$);
3. The local-loss window half-width $30 h^3$ and exponent $h^3$ in
$$\lambda(H, b, \ell) := v_\ell\!\left((2b)! \cdot \Bigl(\prod_{b - 30H < k \le b + 30H} k\Bigr)^H\right), \tag{4.1}$$
with $H = h^3$;
4. The thick-to-thin separation hypothesis $99(G h^3 + G) \le b$ (and $99 h^3 \le G$).

When instantiated with $b = b_1 \approx a/x$ and $G = b_2 \approx a/x_1$, condition (4) becomes $b/G \approx x_1/x \ge 99(h_2^3 + 1)$, forcing $x_1 \gtrsim x h_2^3 \approx x^{121}$.

By introducing an **independent threshold parameter $H$** in place of $h^3$, preserving the already-proved ramification bound $e \le e_{\max}$ (with $e_{\max} = 2f$ at places of $E$) and keeping the logarithmic factor $4m+1$ instead of coarsening it to $h$, we decouple all four roles cleanly.

### 4.2 Input Contract (Upstream $p$-adic Hodge-Theoretic Bounds)

We state verbatim the three upstream $p$-adic Hodge-theoretic cup-product bounds from the local lift modules (Section 7) used in the proof of Theorem 3. Let $\ell$ be a prime, and let $\mathcal{K}$ be a Kummer chart for a local Galois group $\Gamma \hookrightarrow G_\ell$ with ramification index $e \ge 1$, residue degree $f_{\mathcal{K}}$, Frobenius map $\varphi$ on letters, and normalized different exponent defined explicitly (matching the formalization's Wach–Kisin Kummer chart, Section 7) by
$$d_{\mathcal{K}} := \begin{cases} 0 & \text{if } e = 1, \\ v_\ell(e) + 1 & \text{if } e > 1. \end{cases} \tag{4.1b}$$
Suppose $U, U'$ lie in opposite jump windows $[-\eta_0, \eta_0] \cup \pm[\beta_i, \beta_i + V]$ with $\beta_i \in \{b+\delta, G+\delta\}$ determined by a predicate $T$.

- **Input (L1 — Sparse Thick Letters):** Suppose $\eta_0 \ge 1$, $V + 4\eta_0 \le W_0$, $G + \delta + V \le \eta_0$, $11(\ell^J + 1)W_0 \le b + \delta$, $e \cdot 2(b+\delta) \le \ell^{J+1} K$, $8e \le \ell^{J+1}$, $4(J + 1 + d_{\mathcal{K}} + \lfloor\log_\ell(2(b+\delta))\rfloor)W_0 \le K$, either ($\mathcal{K}$ unramified and $\ell \ge 7$) or the signs are constant, and no three letters $i, \varphi^a(i), \varphi^{a+c}(i)$ with $1 \le a, c \le J$ all satisfy $T$. Then the crystalline defect has normalized length at most $[G_\ell : j(\Gamma)] \cdot \mathrm{rk}(L) \cdot 10^4 K(J+1)$.
- **Input (L2 — Two Sizes):** Suppose $\mathcal{K}$ is unramified, $\ell \ge 7$, $\eta \ge 1$, $V + 4\eta \le W_2$, $5 W_2 \le G + \delta \le b + \delta$, $b + \delta < K \ell^2$, $2(G+\delta) < K \ell$, and $W_2 \le K$. Then the crystalline defect has normalized length at most $[G_\ell : j(\Gamma)] \cdot \mathrm{rk}(L) \cdot 10^4 K(\lfloor\log_\ell(2(b+\delta))\rfloor + 1)$.
- **Input (L3 — Few Low Jumps):** Suppose $\mathcal{K}$ is unramified, $\ell \ge 5$, $\eta \ge 1$, $a \ge 1$, $(b+\delta) + V + \eta \le (\ell - 3)a$, $6(a + \eta + V) < G + \delta \le b + \delta$, and $\ell$ divides no nonzero integer within $6(a+\eta+V)$ of $0$, $G+\delta$, or $b+\delta$. Then: (i) if neither $U$ nor $U'$ meets $[-a, 0)$, or if $U' \subseteq [-\eta, 0]$, the crystalline defect is $0$; (ii) if $L$ has at most $\mu$ jumps in $[-\eta, \eta]$ per embedding, the normalized defect length is at most $11 f_{\mathcal{K}}\bigl(\mu(a+1) + \mathrm{rk}(L)(V+1)\bigr)$.

### 4.3 Theorem 3 (Decoupled Crystalline Defect Bound)

**Theorem 3.** *Let $\ell$ be a prime, $Q, m, h, \mu, G, b, \delta, \eta, W, e_{\max}, H \in \mathbb{N}$ with $Q \ge 3$, $\eta \ge 1$, $\delta < \eta$, $2\log(4b) < m$, and let $\mathcal{K}$ be a Kummer chart with $e \le e_{\max}$ and $e \cdot f_{\mathcal{K}} = [G_\ell : j(\Gamma)]$. Assume:*
$$\begin{aligned}
\text{(hQ)} &\quad 99\bigl(Q^2 + (W+1)Q + Q + W + m\bigr) \le h, \\
\text{(hH)} &\quad H \ge \max\left(99\bigl((\eta + W)Q + \eta + h\bigr),\; e_{\max} Q^2,\; \left\lceil \frac{18(4m+1)Q^2}{99} \right\rceil\right), \\
\text{(hG)} &\quad 99 H \le G, \qquad \text{(hb)} \quad 99(G H + G) \le b,
\end{aligned} \tag{4.2}$$
*together with the standard jump-window, sign-constancy/unramifiedness (unramified with $\ell \ge 7$ if $\ell > Q$, constant signs if $\ell \le Q$), and short-arc non-three-term condition for $a, c \in [1, \lfloor\log_\ell H\rfloor]$ when $\ell \le Q$. Assume either all jumps of $U'$ lie in $[-\eta, 0]$, or all negative jumps of $U \cup U'$ are $\le -h/2$ and $L$ has at most $\mu$ jumps in $[-\eta, \eta]$ per embedding.*

*Then the normalized crystalline defect length satisfies*
$$\mathrm{len}_{\mathrm{norm}}\!\left(Z_f(L) \bmod Z_f(L)^{\perp_U}\right) \le [G_\ell : j(\Gamma)] \cdot y \tag{4.3}$$
*for every $y \ge 10^5\bigl(\mathrm{rk}(L)\cdot \lfloor 2\lambda(H, b, \ell)/Q\rfloor \cdot m + \mu\,\lambda(H, b, \ell)\bigr)$, where $\lambda(H, b, \ell)$ is the decoupled local loss (4.1).*

*Proof.* Set $v := \lambda(H, b, \ell)$ and $K := \lfloor 2v/Q \rfloor$. First note two universal inequalities:
- **Logarithm and different-exponent bound:** For any $1 \le M \le 4b$, since $\ell \ge 2$ and $\log 2 > 1/2$, $\lfloor \log_\ell M \rfloor \le \log(4b)/\log 2 < 2\log(4b) < m$, hence $\lfloor \log_\ell M \rfloor \le m - 1$. In particular, $J := \lfloor \log_\ell H \rfloor \le m - 1$ (as $H < G < b$), $\lfloor \log_\ell(2(b+\delta)) \rfloor \le m - 1$ (as $\delta < \eta < H < b$), and from (4.1b) together with $v_\ell(e) \le \lfloor \log_\ell e \rfloor$ and $e \le e_{\max} \le H < 4b$,
  $$d_{\mathcal{K}} \le v_\ell(e) + 1 \le \lfloor \log_\ell e \rfloor + 1 \le (m - 1) + 1 = m.$$
  Consequently, $J + 1 + d_{\mathcal{K}} + \lfloor \log_\ell(2(b+\delta)) \rfloor \le m + m + (m - 1) = 3m - 1 < 4m + 1$.
- **Legendre lower bound ($\Lambda$):** Since $v_\ell((2b)!) \le v$, Legendre's identity $v_\ell((2b)!) = \sum_{j \ge 1} \lfloor 2b/\ell^j \rfloor \ge \lfloor 2b/\ell \rfloor$ gives
$$2b < \ell\bigl(\lfloor 2b/\ell \rfloor + 1\bigr) \le \ell(v + 1). \tag{4.4}$$
Also, by definition of $K = \lfloor 2v/Q \rfloor$, we have $2v < QK + Q$.

We check all three branches verbatim against Inputs (L1)–(L3):

**Branch 1: $\ell \le Q$ (Input L1, sparse thick letters).**
Set $\eta_0 := 2G$ and $W_0 := 9G$. Since $W < h < H < G$ and $\delta < \eta < H < G$, we have $W + 4\eta_0 = W + 8G \le 9G = W_0$ and $(G+\delta) + W \le 2G = \eta_0$.
- *Tight lower bound on $K$:* From (4.4) and $\ell \le Q$, $2b < Q(v+1) \le Q(QK + Q + 1)/2$. Since $b \ge 99 GH \ge 99^2 H^2$ and $H \ge 99 h \ge 99^2 Q^2$, we have $K \ge \lfloor (4b/Q - 2)/Q \rfloor \ge 100$. Moreover, $2\delta < 2\eta < 2H$, so
$$2(b + \delta) < \frac{Q^2}{2} K + \frac{Q(Q+1)}{2} + 2H < Q^2 K. \tag{4.5}$$
- *Verification of (L1) hypotheses:* With $J = \lfloor \log_\ell H \rfloor$, we have $\ell^J \le H < \ell^{J+1}$.
  1. $11(\ell^J + 1)W_0 \le 11(H + 1)(9G) = 99(GH + G) \le b \le b + \delta$ by `(hb)`.
  2. $e \cdot 2(b+\delta) \le e_{\max} Q^2 K \le H K < \ell^{J+1} K$ by (4.5) and `(hH)`.
  3. Since $Q \ge 3$ implies $8 \le Q^2$, we have $8 e \le 8 e_{\max} \le e_{\max} Q^2 \le H < \ell^{J+1}$ by `(hH)`.
  4. Since $J + 1 + d_{\mathcal{K}} + \lfloor \log_\ell(2(b+\delta)) \rfloor \le 3m - 1 < 4m + 1$ and $K > 2b/Q^2 \ge 198(GH+G)/Q^2$ by (4.5) and `(hb)`, we obtain
$$4(J + 1 + d_{\mathcal{K}} + \lfloor \log_\ell(2(b+\delta))\rfloor) W_0 \le 36(4m+1)G \le \frac{198 G(H+1)}{Q^2} < K$$
from `(hH)` ($18(4m+1)Q^2 \le 99 H < 99(H+1)$).
  5. By Input (L1) and $J + 1 \le m$, the defect length is at most $[G_\ell : j(\Gamma)] \cdot \mathrm{rk}(L) \cdot 10^4 K m \le [G_\ell : j(\Gamma)] \cdot y$.

**Branch 2: $\ell > Q$ and $v \ge H$ (Input L2, two sizes).**
Here $\mathcal{K}$ is unramified and $\ell \ge 7$. Set $W_2 := W + 4\eta$.
- $5 W_2 = 5W + 20\eta < 99 H \le G \le G + \delta \le b + \delta$ by `(hH)` and `(hG)`.
- $W_2 = W + 4\eta \le \frac{H}{Q} \le \frac{v}{Q} \le K$ since $99(\eta + W)Q \le H$ and $K = \lfloor 2v/Q \rfloor \ge v/Q$.
- From (4.4), $2b < \ell(v+1) \le \ell(QK/2 + Q) < \ell \cdot \ell(K/2 + 1) \le K\ell^2$ (since $\ell > Q$ and $K \ge 2$), and $2\delta < 2H \le K\ell^2 - b$ gives $b + \delta < K\ell^2$.
- Finally, $2(G + \delta) < 4G \le 4b/(99 H) < K\ell$ since $H \ge Q$ and $2b < \ell(v+1) \le \ell Q K$.
- By Input (L2) and $\lfloor \log_\ell(2(b+\delta))\rfloor + 1 \le m$, the defect length is at most $[G_\ell : j(\Gamma)] \cdot \mathrm{rk}(L) \cdot 10^4 K m \le [G_\ell : j(\Gamma)] \cdot y$.

**Branch 3: $\ell > Q$ and $v < H$ (Input L3, few low jumps).**
Here $v + 1 \le H$. Combining (4.4) with `(hb)` yields
$$\ell > \frac{2b}{v + 1} \ge \frac{2 \cdot 99(GH + G)}{H} > 198 G \ge 9G.$$
Set $a := 2(v + 1) \le 2H$. Then:
- $(\ell - 3)a = 2\ell(v+1) - 6(v+1) > 4b - 6H > (b+\delta) + W + \eta$.
- $6(a + \eta + W) \le 6(2H + H/99 + H/99) < 13H < 30H < 99H \le G \le G + \delta$.
- *No multiple near $0$, $G+\delta$, or $b+\delta$:* Since $\ell \ge 9G$ and $6(a+\eta+W) < G$, $\ell$ cannot divide any nonzero integer within $6(a+\eta+W)$ of $0$ or $G + \delta$. If $\ell$ divided an integer $y$ with $|y - (b+\delta)| \le 6(a+\eta+W)$, then since $\delta < \eta < H/99$, we would have $|y - b| < 14H < 30H$, so $y \in (b - 30H, b + 30H]$ and hence $H \le v_\ell\bigl((\prod_{b-30H < k \le b+30H} k)^H\bigr) \le \lambda(H, b, \ell) = v$, contradicting $v < H$.
- Thus Input (L3) applies. If $U' \subseteq [-\eta, 0]$, or if $v < h/5$ (so $a = 2(v+1) \le h/2$, preventing $U \cup U'$ from meeting $[-a, 0)$), the defect is $0$. Otherwise $h/5 \le v$, so $a + 1 = 2v + 3 \le 6v$ and $(W+1)Q \le h/99 \le v$, whence $W+1 \le K$. Since $\mathcal{K}$ is unramified ($e = 1$, $f_{\mathcal{K}} = [G_\ell : j(\Gamma)]$), Input (L3) gives defect length at most
$$11 f_{\mathcal{K}}\bigl(\mu(6v) + \mathrm{rk}(L) K\bigr) \le [G_\ell : j(\Gamma)] \cdot 10^5\bigl(\mathrm{rk}(L) K m + \mu v\bigr) \le [G_\ell : j(\Gamma)] \cdot y. \qquad \square$$

### 4.4 Instantiation in `grh-compact@72fead1`

At a place of $E$ above $\ell$, we have $Q = k t \approx 5r^2 \approx x^{10}$, $m \approx x^{1/2}$, $W = 4t \approx 20r \approx x^5$, $e_{\max} = 2f \approx 2x^{11}$, and by Theorem 2, $\eta = \eta_* = (2m+1)h_2 + 1 \approx 2m h_2$. Substituting into `(hH)`:
- Two-sizes facet: $H_{\mathrm{two}} := 99((\eta_* + W)Q + \eta_* + h_2) \approx 990\,m r^2 h_2 \approx x^{10.5} h_2$.
- Ramification sparse facet: $H_{\mathrm{sparse}, e} := e_{\max} Q^2 = 2f(kt)^2 \approx 50 f r^4 \approx x^{31}$.
- Log-factor sparse facet: $H_{\mathrm{sparse}, m} := \lceil 18(4m+1)Q^2/99 \rceil \approx 18 m r^4 \approx x^{20.5}$.

In any half-gap regime $h_2 = x^\alpha$ with $\alpha \ge 20.5$, $H_{\mathrm{two}}$ strictly dominates both sparse facets, so $H_* = H_{\mathrm{two}} \approx 990\,m r^2 h_2 \approx x^{\alpha + 10.5}$ (and for general $\alpha > 0$, $H_* \approx x^{\max(\alpha + 10.5,\, 31)}$). Since `(hb)` requires $b_1 / b_2 \approx x_1 / x \ge 99(H_* + 1)$, the crystalline constraint on $x_1$ collapses from $x \cdot h_2^3 = x^{1+3\alpha}$ to $x \cdot H_*$:
- At the baseline $h_2 = r^8 \approx x^{40}$ ($\alpha = 40$): $x_1 \gtrsim x^{51.5}$ (down from $x^{121}$, a $69.5$-exponent drop).
- Parametrically at $\alpha = 34.5$ (e.g., $h_2 = r^6 m^9$): $x_1 \gtrsim x^{46}$ (down from $x^{104.5}$).
- Parametrically at $\alpha = 30$ (e.g., $h_2 = r^6 \log^3\beta$): $x_1 \gtrsim x^{41.5 + o(1)}$ (down from $x^{91}$).

Simultaneously, because `(hb)` enforces $b_1 \ge 99 GH_* \ge 99^2 H_*^2 \gg 30 H_*$, the prime-summed local-loss window cost from (4.1),
$$\sum_\ell \lambda(H_*, b_1, \ell)\log\ell \le \log((2b_1)!) + H_*\cdot (60 H_*)\log(b_1 + 30 H_*),$$
has window term $O(H_*^2 \log b)$ instead of $O(h_2^6 \log b)$. Weighted by the formalization's row-budget prefactor $4f \cdot 10^6 (m/k) \approx x^{6.5}$ and compared against $B_0 = f a (\log b)^2/k \approx x^7 b$, this shrinks the local-loss window $b$-requirement from $x^{-0.5} h_2^6 = x^{239.5}$ to $x^{-0.5} H_*^2 \approx x^{100.5}$ (at $\alpha = 40$), $x^{89.5}$ (at $\alpha = 34.5$), or $x^{80.5}$ (at $\alpha = 30$).

---

## 5. Pillar 4: Coupled Scale Hierarchy & Sufficient Odd-Sha Budget Audit

### 5.1 Theorem 4 (Sufficient Row-Budget Envelope and Coupled Scale Hierarchy)

We now audit the remaining global budget inequality for the existence of fit twist families in `grh-compact@72fead1` (Section 7):
$$\sum_{\ell \in T} B_{\mathrm{row}}(D, \ell)\log\ell \le B_0, \qquad B_0 := \frac{f a (\log b)^2}{k} \approx x^7 b, \tag{5.1}$$
where
$$B_{\mathrm{row}}(D, \ell) = h_2^{27}\bigl(U_{\mathrm{crude},\ell}(D) + v_\ell(X_{\mathrm{sha}})\bigr) + 4f\cdot \mathrm{loss}(D, \ell). \tag{5.2}$$
In the formalization's proof of (5.1), the prime sum is discharged via an **upper-bound chain**: $\sum_\ell U_{\mathrm{crude},\ell}(D)\log\ell$ is bounded above by $O(x^{32})$ (from $\log\#\prod_w \mathrm{GL}_{rt}(\mathbb{F}_w) \lesssim x^{32}$), $\sum_\ell 4f\,\mathrm{loss}(D,\ell)\log\ell$ has window contribution $O(x^{6.5} H^2 \log b)$, and $\sum_\ell v_\ell(X_{\mathrm{sha}})\log\ell \le \log X_{\mathrm{sha}}$ is bounded above using the cyclotomic odd-Sha upper bound (Section 7), which produces an integer $X_{\mathrm{sha}} \ge 1$ satisfying
$$X_{\mathrm{sha}} \le 2^{4(N_1 d + t + 3)^{27}} h_E \implies \log X_{\mathrm{sha}} \le 4(N_1 d + t + 3)^{27}\log 2 + \log h_E \lesssim (N_1 d)^{27} \approx x^{27 \times 11} = x^{297}. \tag{5.3}$$
Note carefully the logical direction of (5.3): it is an **upper bound** on $X_{\mathrm{sha}}$, not a lower bound. Consequently, substituting (5.3) into (5.1)–(5.2) yields a **sufficient worst-case budget condition** on $b$ that guarantees (5.1) for every $X_{\mathrm{sha}} \ge 1$ satisfying (5.3)—it does *not* assert that $b$ must satisfy that lower bound for the actual (potentially much smaller) value of $X_{\mathrm{sha}}$.

**Theorem 4 (Sufficient Row-Budget Envelope & Coupled Scale Hierarchy).** *Under the exact logarithmic exponents of `grh-compact@72fead1` ($m \approx x^{1/2}$, $r, k, t \approx x^5$, $f, \mathrm{rd}_E, N_1 d \approx x^{11}$, $B_0 \approx x^7 b$, half-gap $h_2 = x^\alpha$ with $\alpha \ge 20.5$) with Theorems 1–3 applied:*
1. *(Sufficient worst-case $b$-envelope of the un-sharpened upper-bound chain) For every $X_{\mathrm{sha}} \ge 1$ satisfying the upper bound (5.3), the sufficient worst-case condition*
$$\log_x b \ge 27\alpha + 297 - 7 = 27\alpha + 290 \tag{5.4}$$
*(i.e., $b \gtrsim x^{1370}$ at the baseline $\alpha = 40$, $b \gtrsim x^{1221.5}$ at $\alpha = 34.5$, and $b \gtrsim x^{1100}$ at $\alpha = 30$) guarantees $h_2^{27}\log X_{\mathrm{sha}} \le B_0/2$ and thus discharges (5.1) alongside the $O(x^{32})$ crude-unit sum and the decoupled local-loss window ($x^{100.5}$ at $\alpha = 40$). Within the formalization's un-sharpened upper-bound chain, this sufficient $b$-envelope exceeds both $\mathrm{Size}(5)$ ($x^{135}$) and the decoupled local-loss window ($x^{100.5}$).*
2. *(Inactivity of all $b$-constraints under $x_1^{100} \le b$) Under any coupled scale hierarchy $x^K \le x_1$ with $x_1^{100} \le b$, the baseline Bessel-spanning hypothesis $\mathrm{Size}(1000)$ alone required $K \ge 270$. After Theorems 1–3, every sufficient $b$-condition in the formalization—$\mathrm{Size}(5)$ ($K \ge 1.35$), the decoupled local-loss prime sum ($K \ge 1.005$ at $\alpha = 40$), and even the un-sharpened worst-case row-budget envelope (5.4) ($K \ge 13.7$ at $\alpha = 40$, $K \ge 12.215$ at $\alpha = 34.5$, $K \ge 11.0$ at $\alpha = 30$)—is strictly inactive relative to the sharpened crystalline $x_1$-bound ($K \ge \alpha + 11.5$):*
   - At the baseline $h_2 = r^8$ ($\alpha = 40$), the combined Bessel + crystalline + row-budget floor drops from $K = 270$ to **$K = 52$** (exact real floor $51.5$);
   - Parametrically, it drops to $K = 46$ at $\alpha = 34.5$ and $K = 42$ (real floor $41.5$) at $\alpha = 30$, leaving only the formalization's non-crystalline direct $x_1$-constraints (definite kernels and twist errors) as downstream targets.

*Remark (Scope of (5.4) and Follow-Up Leverage).* Because (5.3) is an upper bound rather than a lower bound on $X_{\mathrm{sha}}$, (5.4) is strictly a **sufficient** condition for closing the existing `HasLogBound` proof chain of (5.1); it does not prove that a smaller $b$ is impossible. Sharpening the standalone sufficient $b$-envelope below $x^{1370}$ (by decoupling $h_2^{27}$ from $v_\ell(X_{\mathrm{sha}})$ in the Ribet column bound and tightening the cyclotomic odd-Sha upper bound) is a natural follow-up target, while leaving the coupled $b$-inactivity of part (2) already completely unobstructed.

### 5.2 Complete Scale-Hierarchy Summary Table

| Constraint / Sufficient Budget Envelope | Variable | Original `grh-compact@72fead1` ($\alpha = 40$) | **This Paper ($\alpha = 40$, $h_2 = r^8$)** | **Parametric ($\alpha = 34.5$)** | **Parametric ($\alpha = 30$)** |
|---|---|---|---|---|---|
| Crystalline defect bound | $x_1$ | $x^{121}$ | **$x^{51.5}$** | $x^{46}$ | $x^{41.5}$ |
| Bessel spanning ($\mathrm{Size}(E)$) | $b$ | $x^{27000}$ ($E = 1000$) | **$x^{135}$ ($E_{\min} = 5$)** | $x^{135}$ ($E_{\min} = 5$) | $x^{135}$ ($E_{\min} = 5$) |
| Local-loss prime sum ($4f\,\mathrm{loss} / B_0$) | $b$ | $x^{239.5}$ ($H = h_2^3$) | **$x^{100.5}$ ($H = H_*$)** | $x^{89.5}$ | $x^{80.5}$ |
| Ribet row budget ($h_2^{27}\log X_{\mathrm{sha}}$ upper-bound chain) | $b$ | $x^{1370}$ (masked by $x^{27000}$) | $x^{1370}$ (sufficient envelope) | $x^{1221.5}$ (sufficient envelope) | $x^{1100}$ (sufficient envelope) |
| **Combined Bessel + Crystalline + Budget $K$ ($x_1^{100} \le b$)** | $K$ | $270$ | **$52$** ($51.5$) | **$46$** | **$42$** ($41.5$) |

---

## 6. Output Contract and Verification Scope

**Output Contract.** This paper exports three self-contained, unconditional quantitative sharpenings to any downstream scale-compression or effective-GRH formalization based on `grh-compact@72fead1`:
1. The Bessel-spanning size hypothesis $\mathrm{Size}(E)$ may be weakened from exponent $1000$ to $E = 5$ without modifying any statement downstream of the inverse lattice-discriminant sum and open-cell mass comparison.
2. The auxiliary-row low-jump radius may be tightened from $h_2^2$ to $\eta_* = (2m+1)h_2 + 1$, and the crystalline defect bound and local-loss window may be parameterized by an independent threshold $H$ satisfying (4.2), lowering the crystalline $x_1$-bound from $99 x h_2^3$ to $99 x H_* \approx 10^5 x m r^2 h_2$ and the local-loss window $b$-requirement from $x^{239.5}$ to $x^{100.5}$.
3. Within the formalization's existing upper-bound proof chain for (5.1), the un-sharpened Ribet row-budget / odd-Sha envelope (5.4) is already inactive under $x_1^{100} \le b$ ($K \ge 13.7$ vs $51.5$), while any follow-up reduction of the standalone sufficient $b$-scale below $x^{1370}$ next targets the Ribet row-budget factor $h_2^{27}$ and the cyclotomic odd-Sha upper-bound exponent $(N_1 d + t + 3)^{27}$.

**Verification Scope.** The standalone supplement `supplement.zip` (`verify_scale_hierarchy.py`) executes 5 zero-skip exact-arithmetic tests (`sympy`, `fractions.Fraction`, and exact arbitrary-precision Python integers; zero floating-point approximations) under `pytest -W error` in an isolated directory, verifying: (i) the exact polynomial positivity of Theorem 1A at $E=5$ and the explicit counterexample at $E=4$; (ii) every coefficient of the exact expansion (2.9) in Theorem 1B for both $E=2$ (clean) and $E=5$ (verbatim $3\log\tau$); (iii) exact two-sided low-jump attainment and $\delta_m > 2mh_2$ counter-ablation in Theorem 2; (iv) all sub-inequalities of all three branches of Theorem 3 on concrete admissible integer tuples; and (v) the exact rational exponent ledger and sufficient row-budget envelope of Theorem 4. It does not invoke Lean 4 to rebuild `grh-compact`.

---

## 7. Compact Provenance & Audit Ledger (`grh-compact@72fead1`)

All line anchors and 16-character SHA-256 prefixes were verified verbatim against pinned commit `72fead1` of `grh-compact/src/`:

| File (`src/...`) | Lines | SHA-256 (16-hex) | Anchored Declarations & Role |
|---|---:|---|---|
| `New/Filling/Setup.lean` | 406 | `148ddf866f4f739c` | `Filling.size_le` (L48), `pow_le_k` (L45), `IsAdmissible.N_le` (L307), `packetConst_mul_mass_le` (L316–318) |
| `New/Filling/BlockBound.lean` | 394 | `26e4e8deba58f0c6` | `Filling.sum_latticeDisc_inv_le` (L21–52; uses `size_le` at L50) |
| `New/Filling/SchurTest.lean` | 169 | `e36efec4c7ad6c70` | `IsNear.le_classSize_and_cellMass_le` (L72–99; uses `size_le` at L78, `linear_combination` at L96–97) |
| `New/Filling/NearTerms.lean` | 317 | `0457df0e5a945c7a` | `tsum_sublatticeDisc_inv_le` (L65–83), `gramDiscReal_realFrameGram_ratToInf` (L233–236), `of_size_bounds` (L288–293) |
| `New/Filling/BesselSystem.lean` | 111 | `06a9406969faaf17` | `cellMass` (L44–45) |
| `New/Filling/CrudeBoundDefs.lean` | 116 | `426dc66d26c19ddd` | `Filling.countWeight` (L85–86) |
| `New/Rows/Separation.lean` | 236 | `794fdd5d5211963a` | `isRowType_auxPair` (L35–41; lazy $h_2^2$ bound at L38) |
| `New/Seesaw/IndexTypes.lean` | 314 | `253caeea644439a7` | `Data.rowParameter` (L126) |
| `New/Selmer/DeterminantBound.lean` | 127 | `89407a577bc5dcaa` | `IsRowType` (L64–70), `lambdaLoss` (L74–75), `loss` (L78–79) |
| `New/Selmer/OnePlaceDefect.lean` | 84 | `cdafa0781aea616d` | `block_defect_le_at_place` (L15–84; $\eta = h_2^2+1$ at L32, $k.e \le 2f$ at L66–67) |
| `New/Selmer/CrystallineBound.lean` | 74 | `ffa8dd3c4fb1fb93` | `crystalline_defect_le` (L17–74; `hG`/`hb`/`hη` at L19–21, 3 branches at L48–74) |
| `New/Lift/SparseThickLetters.lean` | 286 | `41749f910d9d891b` | `scaledCupBounds_sparse_thick` (L253–270), `scaledCupBounds_two_sizes` (L273–286) |
| `New/Lift/ExponentTheorems.lean` | 139 | `0e365f2e70f8b1f8` | `KummerChart.few_low_jumps` (L69–99) |
| `Lib/PadicHodge/WachKisin/KummerChartExists.lean` | 211 | `185079f0c717edac` | `KummerChart.differentExp` (L162; `0` if $e=1$, else $v_\ell(e)+1$) |
| `New/Selmer/RibetElement.lean` | 223 | `8c97189e46266906` | `rowBudget` (L36–37; $h_2^{27}$ factor), `ribet_columns` (L122–223) |
| `New/Selmer/FitTwistsExist.lean` | 65 | `8eb6bdec7a061ab9` | `exists_isFitFamily` (L24–65; `rowBudget` sum at L38–54) |
| `New/Data/AdmissibleData.lean` | 151 | `2ef88d7adf999522` | `Data.scale` (L29–30), `h₂ = r⁸` (L92), `w` (L131), `budget` (L143) |
| `New/Data/Magnitudes.lean` | 213 | `8734252446cfa105` | `HasLogBound` exponents for $m, r, k, t, f, h_2, a, b_1, b_2$ (L131–182) |
| `New/Data/ChosenPlaceLevels.lean` | 98 | `e02dfb885b9ba634` | `chosenGroupOrder` (L36), `HasLogUpper (log chosenGroupOrder) (32*logX)` (L95–98) |
| `Lib/Cyclotomic/OddSha/OddShaBound.lean` | 134 | `ae4040bbc1a816cc` | `exists_length_shaOdd_le` (L69–72; $X \le 2^{4(N+t+3)^{27}} h_E$) |

---

## References

[1] L. Alpöge, L. Sernau, and collaborators, *grh-lean* (`grh-compact`), pinned commit `72fead102f663d5c7a407964a13dc0cf9d977207`, https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207.

[2] B. Liu, *On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet $L$-Functions*, `arXiv:2611.38136v2`, 1 December 2026, https://arxiv.org/abs/2611.38136v2.
