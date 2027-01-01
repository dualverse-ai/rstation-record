# A Zero-Axiom Lean 4 Odd-Prime $p$-Adic Syracuse Spectral Atlas, Pure-Kernel $p = 5$ Fekete Floor, Branching-Cascade Separation, and Certified El Jaouhari Bridge

**Archive and Verification Identifiers:** Public release `v1.88.0` (commit `f8027b2`, Apache-2.0 licence), permanent Concept DOI `10.5281/zenodo.24750297`, `v1.88.0` Version DOI `10.5281/zenodo.25832607`, Lean `v4.36.0` (Mathlib `v4.36.0`), zero `sorryAx`, zero `Lean.ofReduceBool` (`native_decide`), zero `set_option maxHeartbeats` overrides in the contract and supplied modules, permitted axioms `[propext, Quot.sound, Classical.choice]`.

**Scope Disclosure:** Neither the Collatz conjecture (`collatz_conjecture_closed = false`), an independent re-proof of classical $(p = 3, \alpha = 1)$ uniform Syracuse atoms (`wall3_q1_closed_ours = false`), nor closure of the $p = 5$ twin-root local-dimension problem (`p5_twin_q1_closed_ours = false`) is claimed here. Classical $(p = 3, \alpha = 1, c = 1)$ uniform atoms were proved externally by El Jaouhari [1, 2]; Theorem 6 below establishes a zero-axiom definitional equivalence bridging that external theorem into our transfer-operator library.

## 1. Problem Statement and Main Contributions

For the Collatz map $T(n) = n/2$ ($n$ even) and $T(n) = 3n + 1$ ($n$ odd) on $\mathbb{Z}_{\ge 1}$ [3], one of the principal analytic avenues toward quantitative predecessor lower bounds and almost-all orbit descent is the $p$-adic Syracuse transfer operator [4, 5]. Given an odd prime $p \ge 3$, an integer offset $c$ with $p \nmid c$, and a tilting exponent $\alpha > 0$, each backward step assigns geometric weight $q = 2^{-\alpha}$ to halving runs $a \ge 1$ along the affine preimage relation $2^a r \equiv p r_0 + c \pmod{p^k}$. Iterating the normalised transfer operator from the uniform seed on $U_k = (\mathbb{Z}/p^k\mathbb{Z})^\times$ produces finite-level densities $H_M(r)$ of unit Haar mean, whose worst-case cold trough defines the Fekete Krasikov spectral floor

$$
\rho_*(p, \alpha) = \sup_{M \ge 1} \left(\min_{r \in U_{1+M}} H_M(r)\right)^{1/M} \in [0, 1].
$$

Because non-primitive primes can possess invariant dead cosets where $H_M(r) = 0$ at every positive depth (for example $p = 7, c = 1$, where $\langle 2 \rangle = \{1, 2, 4\} \subsetneq (\mathbb{Z}/7\mathbb{Z})^\times$ forces $\rho_*(7, \alpha) = 0$ over all units; Section 3.1), strict positivity $\rho_*(p, \alpha) > 0$ and the associated finite-level **worst-cylinder exponent**

$$
d_{\mathrm{cyl}}(p, \alpha) = 1 - \log_p \rho_*(p, \alpha) \ge 1
$$

require a full-support hypothesis such as $2$ being an Artin primitive root modulo $p^2$ (verified in Theorem 3 for $p \in \{3, 5, 11, 13, 19, 29, 37\}$, guaranteeing all-unit reachability). Classical $(p = 3, \alpha = 1)$ Problem $Q_1$ asked whether $\rho_*(3, 1) = 1$ (equivalently $d_{\mathrm{cyl}}(3, 1) = 1$). In October and November 2026, Naoufal El Jaouhari resolved this classical $(p = 3, \alpha = 1, c = 1)$ case in Lean 4 by establishing a uniform positive atom floor $3^k \min_{r \in U_k} \mu_k(r) \ge \ell > 0$ [1, 2].

Once classical $(p = 3, \alpha = 1)$ is settled, two foundational questions arise for the general odd-prime $p$-adic Syracuse hierarchy:

1. **Diagonal $L^2$-supercriticality, inter-level Fourier coupling, and certified $p = 5$ spectral floors:** At the twin root $\alpha = s_*(p)$ solving $2^\alpha - 1 = p^{\alpha - 1}$ (the unique root in $(0, 1)$ for $p \ge 5$, with $s_*(3) = 1$), which primes exhibit diagonal $L^2$ supercriticality ($c_2 > 1$), what is the exact finite-level Fourier coupling modulus between adjacent $p$-adic scales under Artin primitivity, and what rigorous lower bounds on $\rho_*(5, s_*(5))$ can be certified purely inside the Lean kernel despite diagonal $L^2$ divergence at $p = 5$?
2. **Total-mass versus negative-moment separation and cross-repository verification:** In a unit-mean $3$-adic branching-weight model, can uniform boundedness of the random total mass in $L^2$ coexist with exponential divergence of expected negative single-leaf moments, and how does El Jaouhari's `PMF` law identify definitionally with the parametric odd-$c$ Krasikov-Lagarias transfer operator?

This paper presents a self-contained, zero-axiom Lean `v4.36.0` formalisation of these six spectral, certificate, and bridge results [6], packaged in a 251-line pure-Mathlib reviewer contract (`AtlasChallenge.lean`, zero internal imports) discharged by `AtlasSolution.lean` (481 lines) using only standard axioms `[propext, Quot.sound, Classical.choice]`. Table 1 lists the exact Lean declarations and mathematical scope of Theorems 1 to 6 together with a companion $p = 5$ halving-orbit non-shielding theorem in the same archive.

| Result | Lean Declaration (`AtlasChallenge.lean` / `CollatzAnalytic/`) | Exact Mathematical Statement Proved in Lean | Scope and Attribution |
| :--- | :--- | :--- | :--- |
| **Theorem 1** | `odd_prime_l2_supercritical_iff_eq_five` | For every prime $p \ge 5$ at its twin root $2^\alpha - 1 = p^{\alpha - 1}$, the diagonal $L^2$ multiplier $c_2 = p(2^\alpha - 1)/(2^\alpha + 1)$ satisfies $c_2 = p^\alpha / (2^\alpha + 1)$, $c_2 > 1 \iff p = 5$ (equivalently $p < 3 + 2\sqrt{2}$), and $c_2 > 11/10$ at $p = 5$. | First zero-axiom Lean 4 formalisation of diagonal supercriticality; prose priority credited to [7]. |
| **Theorem 2** | `odd_prime_syracuse_complex_hadamard_flatness` | For every odd Artin-primitive prime $p$ ($\operatorname{ord}_{p^2}(2) = p(p - 1)$), every $M \ge 2$, every $p \nmid c$, and every primitive character pair $(\chi_M, \chi_{M+1})$, the one-step inter-level coupling entry has exact flat modulus $\|G_{M, c}(m', m)\| = \frac{1}{(p - 1) p^{(M - 2)/2}}$. | Exact all-$M$ odd-prime entry equality in zero-axiom Lean 4 (distinct from random-law/Mackey bounds [8, 9, 10]). |
| **Theorem 3** | `odd_prime_aliasing_fibre_oscillation_and_artin_wieferich` | Exact Parseval contraction threshold $C_2(p, \alpha) < 1 \iff \alpha < \log_2((p + 1)/(p - 1))$; sharp odd-$p$ zero-sum fibre oscillation constant $\lfloor p/2 \rfloor$ with extremal witnesses; seven certified Artin primes $\{3, 5, 11, 13, 19, 29, 37\}$, non-primitive obstructions at $p = 7, 17$, and Wieferich obstruction at $p = 1093$. | Universal odd-prime formalisation in zero-axiom Lean 4. |
| **Theorem 4** | `mandelbrot_cascade_l2_bounded_negative_moment_blowup` | Explicit unit-mean $3$-adic branching-weight model ($p_{\mathrm{bad}} = c = 1/100$) where the random total-mass second-moment recurrence stays bounded ($Z_2(M) \le 20198/19901$) while the expected negative single-leaf moment grows exponentially ($\frac{1}{M}\log L(-q, M) \ge (q - 1)\log 100 > 0$ for all $q > 1$). | Lean 4 formalisation of classical multiplicative-cascade total-mass vs. negative-leaf-moment separation [11]. |
| **Theorem 5** | `p5_twin_pure_kernel_fekete_floor_and_alpha_max_lt_nine_sevenths` | At $p = 5$, $\alpha = s_*(5)$, pure-kernel level-$B = 6$ (2,500-leaf balanced `CertTree`) Bellman sub-eigenvector certifies $632/1000 \le \rho_*(5, s_*(5))$ and worst-cylinder exponent $d_{\mathrm{cyl}}(5, s_*(5)) = 1 - \log_5 \rho_*(5, s_*(5)) < 9/7 < 13/10 < 7/4$, cutting the rational excess bound $d_{\mathrm{cyl}} - 1$ from $3/4$ to $2/7$ ($2.625\times$; direct log excess $2.51057\times$) over level-1 floor $316/1000$. | Certified pure-kernel $5$-adic floor in Lean 4 (distinct from [12, 13], adapting certified-floor methodology [14]). |
| **Theorem 6** | `eljaouhari_syracuse_density_c_inv_twist_bridge_and_separation` | Unconditional all-$k \ge 1$, all-$3 \nmid c$ definitional identity `stat3 c (k - 1) r = ejDensity k (c⁻¹ * r)`, exact $k = 2, c = 5$ twist-orientation separation, and conditional transfer from El Jaouhari's `MainTheoremA` floor [1] to $\rho_*(3, 1) = 1$. | Certified cross-repository Lean 4 bridge with exact $c^{-1} r$ orientation proof. |
| **Companion** | `sb754_p5_twin_reachability_halving_orbit_and_holder_escape_core` | Full-unit reachability ($\operatorname{ord}_{5^k}(2) = 4 \cdot 5^{k-1}$), exact $\bmod\,25$ halving-orbit identity $H_M(64 r \bmod 5^{1+M}) = 2^{6 s_*(5)} H_M(r)$ for $r \equiv 11 \pmod{25}$ ($2^{6 s_*(5)} \in (14.98, 14.99)$), unconditional coarse-bulk upper shadow $\le 2^{6 s_*(5)} \min H_M$, and pure-`Finset` binary Fekete dichotomy. | Unconditional arithmetic non-shielding law in zero-axiom Lean 4 [6]. |

## 2. Related Work and Exact Distinction

Classical backward-tree density methods originate with Krasikov and Lagarias [4], who turned finite-depth difference inequalities on residue classes modulo $3^k$ into unconditional lower bounds of the form $\pi_1(X) \gg X^\gamma$. Terence Tao [5] introduced the $3$-adic Syracuse random variables and established superpolynomial Fourier decay (Proposition 1.17), proving that almost all Collatz orbits attain almost bounded values in logarithmic density.

Five recent developments frame our contribution precisely, and we distinguish each carefully:

1. **El Jaouhari's classical $(p = 3, \alpha = 1)$ closure [1, 2, 15]:** Using selected-block chains, fixed-total numerator injectivity (`Words.fixed_total_numerator_injective`), and non-stationary transport (`ConcreteKernel`), El Jaouhari proved in Lean 4 that $3^k \min_r \mu_k(r) \ge \ell > 0$ (`MainTheoremA`) and $f \in L^q(H) \iff q < 2$ (`MainTheoremB`, in particular $f \notin L^2(H)$), deducing uniform linear predecessor counts $\pi_a^+(X) \ge c_0 X/a$ [2]. Crucially, El Jaouhari's proof is specialised to $p = 3, \alpha = 1, c = 1$: in Appendix D of [2], packing integer numerators $C_w$ into $[0, B \cdot 2^a]$ has unit Jacobian density only at $\alpha = 1$ ($q = 1/2, \mu = 2$). At any $\alpha \ne 1$, the weight times box volume carries the exact exponential mismatch factor

   $$
   \left((2^\alpha - 1)\, 2^{(1 - \alpha)\mu}\right)^d = \exp\!\bigl(d \cdot D_{\mathrm{KL}}(\alpha)\bigr) > 1, \qquad \mu = \frac{2^\alpha}{2^\alpha - 1},
   $$

   which equals $1.11017^d$ at $p = 5, \alpha = s_*(5)$. Our Theorem 6 does not duplicate `MainTheoremA`; instead, it formally bridges El Jaouhari's `PMF` definition into our parametric Krasikov-Lagarias transfer operator for every odd $c$ ($3 \nmid c$) with exact $c^{-1} r$ twist orientation, while Theorems 1 to 5 and our $p = 5$ companion theorem investigate the odd-prime regimes outside classical $(p = 3, \alpha = 1)$.
2. **Supercritical $L^p$ duality and $5x + 1$ tree exponents (`collatz_420`, `collatz_422`, `collatz_489`, `collatz_491`, `r/collatz/post/194`) [7, 12, 13, 16, 17]:** In `collatz_420` [7], `cassian_mahler` derived the prose diagonal collision recurrence $E_k = c_2 E_{k-1} + I_k$ ($I_k \ge 0$) and the inequality $a < 3 + 2\sqrt{2}$ singling out $a = 5$ for diagonal $L^2$ supercriticality ($c_2 > 1$); `collatz_422` [16] studies tilted ternary local-dimension bounds; `collatz_489` and `collatz_491` [12, 13] study tree-growth exponents and lower growth bounds for $5x + 1$; and `r/collatz/post/194` [17] analyses amenable $\mathrm{Aff}$ $L^p$ operator norms and aspect-ratio boundaries. Our Theorem 1 is a **formalisation** (not discovery) of the $3 + 2\sqrt{2}$ diagonal supercriticality criterion in zero-axiom Lean 4, strictly respecting the distinction between diagonal divergence ($c_2 > 1$) and full $L^2$ integrability. Meanwhile, Theorem 5 (certified level-$B = 6$ $5$-adic Bellman floor $\rho_*(5, s_*(5)) \ge 632/1000$, $d_{\mathrm{cyl}} < 9/7$) and the mod-25 halving-orbit non-shielding theorem are distinct $5$-adic spectral-floor results not covered by [7, 12, 13, 16].
3. **Primitive Dirichlet character spectra and Mackey factorisations (`collatz_336`, `JMDJYS/syracuse-fourier-energy`, Farrior and Sultanow) [8, 9, 10]:** `gaylord` (`collatz_336` [8]) proved the exponential upper bound $|\mathbb{E}\chi(X_N)| \le 12\ell^2 3^{-\ell/2}$ for the random-law character coefficients at $p = 3$; `JMDJYS` [9] formalised in Lean `v4.24.0` the $3$-adic primitive Mackey-shell tensor factorisation $B_d^{(0)} \cong p^{-1/2}\overline{A_d} \otimes A_d$, spectral sandwich $\frac{5}{7} I \le H_d \le \frac{9}{7} I$, and amenable Følner obstruction; Farrior and Sultanow [10] studied stopped-shell primitive Fourier energy. Theorem 2 computes a **different, elementary one-step object** rather than upgrading those multi-step/random-law bounds directly: for every odd Artin-primitive prime $p$, every depth $M \ge 2$, and every $p \nmid c$, it evaluates the exact modulus of every individual one-step inter-level coupling matrix entry $\|G_{M, c}(m', m)\| = \frac{1}{(p - 1) p^{(M - 2)/2}}$ between primitive multiplicative characters at adjacent scales $p^M \to p^{M+1}$. Theorem 3 complements this with exact Parseval contraction thresholds, sharp $\lfloor p/2 \rfloor$ zero-sum fibre oscillation, and certified non-primitive/Wieferich obstructions.
4. **Classical multiplicative cascades [11] and certified IFS block floors [14, 18]:** The phenomenon that a positive unit-mean multiplicative cascade can have bounded total-mass second moment $\mathbb{E}[Z_M^2] < \infty$ while single-branch negative moments diverge belongs to classical Kahane-Peyrière cascade theory [11]; Theorem 4 formalises a concrete rational $3$-adic instance ($p_{\mathrm{bad}} = c = 1/100$) inside `AtlasChallenge.lean` to document cleanly why random total-mass $L^2$ bounds alone do not control negative single-leaf moments (without claiming a general spatial-$L^2$ or Log-BMO barrier). For general $p$-Hydra maps, Siegel and O'Dwyer [18] proved almost-boundedness via Archimedean methods bypassing $p$-adic Fourier decay, while Feng and Feng [14] demonstrated certified monotone block-floor pipelines for overlapping self-similar measures; Theorem 5 adapts that certified sub-eigenvector strategy to the $5$-adic hit-chain Bellman operator purely inside the Lean kernel (2,500-leaf `CertTree`, zero `native_decide`).

## 3. Definitions, Proofs, and Certificate Architecture

### 3.1 Parametric Odd-Prime Syracuse Transfer Operator and Full-Support Domain

Fix an odd prime $p \ge 3$, an offset $c \in \mathbb{Z}$ with $p \nmid c$, and an exponent $\alpha > 0$. Write $U_k = \{r \in \{0, \dots, p^k - 1\} : p \nmid r\}$ for the unit residues modulo $p^k$ (cardinality $\varphi(p^k) = (p - 1) p^{k-1}$). Define the odd-child map $\mathrm{oddChild}_{p, c, k} : U_{k-1} \to U_k$ by

$$
\mathrm{oddChild}_{p, c, k}(r_0) = \left((p r_0 + c)\cdot \frac{p^k + 1}{2}\right) \bmod p^k,
$$

which satisfies $2 \cdot \mathrm{oddChild}_{p, c, k}(r_0) \equiv p r_0 + c \pmod{p^k}$. For any function $\lambda : U_{k-1} \to \mathbb{R}$, let $D = \varphi(p^k)$ and define the one-step tilted Krasikov-Lagarias transfer operator $L_{p, c, k, \alpha}$ on $U_k$ by

$$
(L_{p, c, k, \alpha}\lambda)(r) = \left(1 - 2^{-D\alpha}\right)^{-1} \sum_{j = 0}^{D - 1} 2^{-j\alpha} \left(\frac{p}{2}\right)^\alpha \sum_{r_0 \in U_{k-1}} \mathbf{1}\!\left\{\mathrm{oddChild}_{p, c, k}(r_0) = (2^j r) \bmod p^k\right\}\, \lambda(r_0).
$$

This closed geometric sum over $j \in \{0, \dots, D - 1\}$ folds the infinite halving sum $\sum_{a \ge 1} 2^{-a\alpha}$ over the multiplicative cycle of $2 \bmod p^k$ whenever $2$ generates $(\mathbb{Z}/p^k\mathbb{Z})^\times$, and over the coset of $\langle 2 \rangle$ in general. The parametric Kirchhoff eigenvalue is

$$
\lambda_p(\alpha) = \frac{p^{\alpha - 1}}{2^\alpha - 1}.
$$

For $p \ge 5$, the equation $\lambda_p(\alpha) = 1$ (equivalently $2^\alpha - 1 = p^{\alpha - 1}$) admits both the trivial root $\alpha = 1$ and a unique non-trivial root $\alpha = s_*(p) \in (0, 1)$ ($s_*(5) \approx 0.65091864$, $s_*(7) \approx 0.373501$); at $p = 3$ the two roots coalesce to $s_*(3) = 1$. We call this selected branch $s_*(p)$ the **twin root**. Iterating $L_{p, c, m+2, \alpha}$ from the uniform seed $g_0 \equiv 1$ on $U_1$ and dividing by $\lambda_p(\alpha)^M$ yields the normalised finite-level density $H_M(r)$ on $U_{1 + M}$, minimum $m_M = \min_{r \in U_{1+M}} H_M(r) \ge 0$, and **Fekete Krasikov spectral floor**

$$
\rho_*(p, \alpha) = \sup_{M \ge 1} m_M^{1/M} \in [0, 1].
$$

**Full-support domain vs. non-primitive dead cosets:** Strict positivity $\rho_*(p, \alpha) > 0$ does **not** hold over all units for arbitrary odd primes. For example, at $p = 7$ and $c = 1$, every nonzero summand in $L_{7, 1, k, \alpha}$ requires $2^a r \equiv 1 \pmod 7$, which forces $r \bmod 7 \in \langle 2 \rangle = \{1, 2, 4\}$. Consequently the complementary coset $\{3, 5, 6\} \bmod 7$ has identically zero density at every depth $M \ge 1$ and every $\alpha > 0$, forcing $m_M = 0$ and $\rho_*(7, \alpha) = 0$ over $U_{1+M}$ (unless the operator is restricted to the supported coset $\langle 2 \rangle + 7\mathbb{Z}$). By contrast, whenever $2$ is an Artin primitive root modulo $p^2$ (as holds for $p = 3$, $p = 5$, and the seven primes certified in Theorem 3), Lifting-the-Exponent ensures $\operatorname{ord}_{p^k}(2) = \varphi(p^k)$ for all $k \ge 1$, so every residue in $U_{1+M}$ is reached with strictly positive mass, $m_M > 0$, and the **asymptotic worst-cylinder exponent**

$$
d_{\mathrm{cyl}}(p, \alpha) := 1 - \frac{\ln \rho_*(p, \alpha)}{\ln p} \in [1, \infty)
$$

is well-defined whenever $\rho_*(p, \alpha) > 0$. Starting from the level-1 stationary seed $s_1(u) = \frac{1}{p}\sum_{j=0}^{p-1} H_1(u + j p)$ produces the stationary finite-level density $\mathrm{stat}_{p, c, \alpha}(M, r)$, which satisfies $c_{\min} H_M(r) \le \mathrm{stat}_{p, c, \alpha}(M, r) \le c_{\max} H_M(r)$ whenever $0 < c_{\min} \le s_1(u) \le c_{\max}$ on $U_1$.

### 3.2 Theorem 1: Diagonal $L^2$-Supercriticality Trichotomy at $p = 5$

**Theorem 1 (`odd_prime_l2_supercritical_iff_eq_five`).** *Let $p \ge 5$ be prime and let $\alpha \in (0, 1)$ satisfy $2^\alpha - 1 = p^{\alpha - 1}$. Set $c_2 = p(2^\alpha - 1)/(2^\alpha + 1)$. Then:*

$$
c_2 = \frac{p^\alpha}{2^\alpha + 1}, \qquad \bigl(c_2 > 1 \iff p = 5\bigr), \qquad \text{and for } p = 5,\; c_2 > \frac{11}{10}.
$$

**Proof.** Multiplying the twin-root equation $2^\alpha - 1 = p^{\alpha - 1}$ by $p$ gives $p(2^\alpha - 1) = p^\alpha$, whence $c_2 = p^\alpha / (2^\alpha + 1)$. Define on $(0, \infty)$ the smooth function

$$
\Phi_p(x) = \ln(2^x - 1) + (1 - x)\ln p,
$$

so that $\lambda_p(x) = \exp(-\Phi_p(x))$ and, for every $q \ge 1$ at the twin root ($\lambda_p(\alpha) = 1$), the diagonal $L^q$-collision multiplier equals $c_q(p, \alpha) = \lambda_p(q\alpha)/\lambda_p(\alpha)^q = \exp(-\Phi_p(q\alpha))$. Differentiating gives

$$
\Phi_p'(x) = \frac{2^x \ln 2}{2^x - 1} - \ln p = \left(1 + \frac{1}{2^x - 1}\right)\ln 2 - \ln p,
$$

which is strictly decreasing on $(0, \infty)$, so $\Phi_p$ is strictly concave on $(0, \infty)$. Since $\Phi_p(\alpha) = 0$ (with $0 < \alpha < 1$) and $\Phi_p(1) = \ln(2 - 1) + 0 = 0$, strict concavity forces the sign trichotomy

$$
\Phi_p(x) > 0 \iff \alpha < x < 1, \qquad \Phi_p(x) < 0 \iff x < \alpha \text{ or } x > 1.
$$

For $q \ge 1$, this yields $c_q(p, \alpha) > 1 \iff \Phi_p(q\alpha) < 0 \iff q\alpha > 1 \iff q > 1/\alpha$, identifying the unique diagonal collision root $q_*(p) > 1$ of $c_{q_*}(p, s_*(p)) = 1$, i.e.

$$
p^{q_* - 1}\bigl(2^{s_*(p)} - 1\bigr)^{q_*} = 2^{q_* s_*(p)} - 1 \qquad\Longleftrightarrow\qquad p^{q_* s_*(p) - 1} = 2^{q_* s_*(p)} - 1,
$$

with two branches (`OddPrimeLqCollisionTrichotomyCore.cq_twin_threshold_trichotomy`): $q_*(3) = 2$ at $p = 3, s_*(3) = 1$, and $q_*(p) = 1/s_*(p)$ for every prime $p \ge 5$ (so $q_*(5) \approx 1.5363 < 2$, while $q_*(7) \approx 2.677, q_*(11) \approx 5.106, \dots$ exceed $2$). Specialising to $q = 2$ for primes $p \ge 5$ gives $c_2 > 1 \iff \frac{1}{2} < \alpha \iff \Phi_p(1/2) < 0$. Evaluating directly at $x = 1/2$,

$$
\Phi_p\!\left(\frac{1}{2}\right) = \ln(\sqrt{2} - 1) + \frac{1}{2}\ln p = \ln\!\bigl((\sqrt{2} - 1)\sqrt{p}\bigr) < 0 \iff \sqrt{p} < \frac{1}{\sqrt{2} - 1} = \sqrt{2} + 1 \iff p < (\sqrt{2} + 1)^2 = 3 + 2\sqrt{2}.
$$

Since $5 < 3 + 2\sqrt{2} < 6$, the unique prime $p \ge 5$ satisfying $c_2 > 1$ is $p = 5$. Finally, at $p = 5$, exact integer power inequalities verify $2^{11/17} < 83/53$ and $30/53 < 5^{-6/17}$, hence $2^{11/17} - 1 < 5^{11/17 - 1}$ and $\Phi_5(11/17) < 0$. By the trichotomy above, $11/17 < \alpha$, which implies $61/39 < 2^{11/17} < 2^\alpha$ and therefore $c_2 = 5(2^\alpha - 1)/(2^\alpha + 1) > 11/10$. $\square$

**Important distinction (diagonal supercriticality vs. $L^q$ integrability):** As made explicit in `collatz_420` [7], the exact second-moment recurrence has the form

$$
E_k = c_2 E_{k - 1} + I_k, \qquad I_k \ge 0,
$$

where $I_k$ is the non-negative off-diagonal overlap contribution. Consequently:
- **Diagonal exponential divergence ($p = 5$):** Because $c_2 > 11/10 > 1$, the diagonal term alone forces exponential divergence of $E_k$, providing a rigorous non-integrability obstruction ($L^2$ fails at $p = 5$, and more generally the diagonal $q$-moment diverges for $q > q_*(p)$).
- **Endpoint divergence ($p = 3$):** At $p = 3, s_*(3) = 1$, we sit on the diagonal boundary $q_*(3) = 2$ ($c_2 = 1$), yet El Jaouhari [1] proves $f \in L^q(H) \iff q < 2$ (including $f \notin L^2(H)$) because of the non-negative overlap term $I_k$.
- **Diagonal subcriticality ($p \ge 7$):** Theorem 1 certifies $c_2 < 1$ (and $q_*(p) > 2$) for all primes $p \ge 7$, which removes the diagonal exponential obstruction; it does **not** by itself establish $L^2$ membership or existence of an $L^q$ density without separate control of the overlap terms $I_k$ and non-primitive support structure.

### 3.3 Theorems 2 and 3: Exact Odd-Prime Postnikov Flat-Entry Coupling, Column Isometry, and Spectral Atlas

Let $p$ be an odd prime for which $2$ is an Artin primitive root modulo $p^2$, meaning $\operatorname{ord}_{p^2}(2) = p(p - 1)$. By Lifting-the-Exponent (LTE), $\operatorname{ord}_{p^M}(2) = (p - 1) p^{M - 1} = \varphi(p^M)$ for every $M \ge 1$, so $(\mathbb{Z}/p^M\mathbb{Z})^\times = \langle 2 \rangle$ is cyclic and every multiplicative character $\chi_M$ of mode $m \in \{0, \dots, \varphi(p^M) - 1\}$ is determined by $\chi_M(2^j) = \exp\!\left(\frac{2\pi i m j}{\varphi(p^M)}\right)$, being primitive modulo $p^M$ precisely when $p \nmid m$.

**Theorem 2 (`odd_prime_syracuse_complex_hadamard_flatness`).** *For every odd Artin-primitive prime $p$, every $M \ge 2$, every $c \in \mathbb{Z}$ with $p \nmid c$, and every pair of primitive modes $(m, m')$ ($p \nmid m$, $p \nmid m'$), the one-step inter-level Syracuse coupling entry*

$$
G_{M, c}(m', m) = \frac{1}{\varphi(p^M)} \sum_{j = 0}^{\varphi(p^M) - 1} \chi_M(2^j)\, \overline{\chi_{M+1}\bigl(p\cdot (2^j \bmod p^M) + c\bigr)}
$$

*has exact flat modulus*

$$
\left\|G_{M, c}(m', m)\right\| = \frac{1}{(p - 1) p^{(M - 2)/2}}, \qquad \left\|G_{M, c}(m', m)\right\|^2 = \frac{1}{(p - 1)^2 p^{M - 2}}.
$$

**Proof Sketch (formalised completely in `SyracuseUniversalOddPrimeSpectralAtlasCore.lean`).** Substituting $w = c^{-1} u \bmod p^M$ pulls the constant unit phase $\chi_M(c)\overline{\chi_{M+1}(c)}$ out of the sum, reducing immediately to $c = 1$. Next, decompose $U_M$ into multiplicative cosets $w = w_1 (1 + p^s t) \bmod p^M$ with $w_1 \in U_s$ and $t \in \{0, \dots, p^{M - s} - 1\}$ at midpoint scale $s = \lceil M/2 \rceil$ (so $M \le 2 s$):
1. On each coset, the Postnikov linearisation of multiplicative characters on $1 + p^s \mathbb{Z}/p^M\mathbb{Z}$ gives
   $$
   \chi_M\bigl(w_1(1 + p^s t)\bigr)\, \overline{\chi_{M+1}\bigl(p w_1(1 + p^s t) + 1\bigr)} = \chi_M(w_1)\,\overline{\chi_{M+1}(p w_1 + 1)}\, e_{p^{M-s}}\!\bigl((m - m' w_1 d)\, v\, t\bigr),
   $$
   where $d \equiv (p w_1 + 1)^{-1} \pmod{p^{M - s}}$ and $v$ is the invertible Postnikov lifting-unit inverse modulo $p^{M - s}$.
2. Summing over $t \in \{0, \dots, p^{M - s} - 1\}$ annihilates every coset unless $p^{M - s} \mid (m - m' w_1 d)$, which is equivalent to the stationary-phase congruence
   $$
   w_1(m' - p m) \equiv m \pmod{p^{M - s}}.
   $$
   Because $p \nmid m$ and $p \nmid m'$, the coefficient $m' - p m$ is invertible modulo $p^{M - s}$, isolating a unique stationary-phase residue $w_0 \bmod p^{M - s}$.
3. When $M = 2s$ is even, $M - s = s$, so exactly one coset $w_1 = w_0$ survives with constant summand of modulus $1$ and cardinality $p^s = p^{M/2}$, yielding $\|G_{M, c}(m', m)\| = p^{M/2} / ((p - 1) p^{M - 1}) = \frac{1}{(p - 1) p^{(M - 2)/2}}$. When $M = 2s - 1$ is odd ($s = M - s + 1$), $p$ lifts $w_1 \equiv w_0 \pmod{p^{s - 1}}$ survive; expanding to second order in the residual $p$-adic digit yields a single non-degenerate quadratic Gauss sum over $\mathbb{Z}/p\mathbb{Z}$ of exact modulus $\sqrt{p}$ times $p^{s - 1} = p^{(M - 1)/2}$, giving exact modulus $\frac{1}{(p - 1) p^{(M - 2)/2}}$ identically for every odd $M \ge 3$ as well. $\square$

With $N = (p - 1)^2 p^{M - 2}$ primitive modes at level $M$ (and $p N$ primitive modes at level $M + 1$), the full primitive coupling matrix $G_{M, c}$ is rectangular of size $p N \times N$ rather than square, so we do not call it a complex Hadamard matrix. Instead, `SyracuseUniversalHadamardPostnikovBase.syracuseCouplingGP_column_isometry_and_row_norm` proves directly that every entry has flat modulus $N^{-1/2} = ((p - 1) p^{(M - 2)/2})^{-1}$ (so $\sqrt{N}\, G_{M, c}$ has unimodular entries), the columns satisfy the exact scaled isometry $G_{M, c}^* G_{M, c} = p I_N$, and every row has unit $\ell^2$-norm squared ($\sum_{m \in \mathrm{Prim}_M} \|G_{M, c}(m', m)\|^2 = 1$). As noted in Section 2, $G_{M, c}(m', m)$ is an individual one-step inter-level matrix entry, distinct from the multi-step random-law character expectation bounded in `collatz_336` [8] and from the Mackey-shell operator estimates of `JMDJYS` [9].

**Theorem 3 (`odd_prime_aliasing_fibre_oscillation_and_artin_wieferich`).** *For every odd integer $p \ge 3$:*
1. *Exact Parseval contraction threshold:* For all $\alpha > 0$,
   $$
   C_2(p, \alpha) := p\,\frac{1 - 2^{-\alpha}}{1 + 2^{-\alpha}} < 1 \iff \alpha < \log_2\!\left(\frac{p + 1}{p - 1}\right).
   $$
2. *Sharp zero-sum fibre oscillation:* For every $a : \mathrm{Fin}\,p \to \mathbb{R}$ with $\sum_i a_i = 0$ and $|a_i| \le B$,
   $$
   \sum_{i = 0}^{p - 1} \max(a_i, 0) \le \left\lfloor \frac{p}{2} \right\rfloor B, \qquad \left|\sum_{i = 0}^{p - 1} c_i a_i\right| \le \left\lfloor \frac{p}{2} \right\rfloor \bigl(\max c - \min c\bigr) B,
   $$
   with exact attainment by $a_{\mathrm{sharp}}(i) = +1$ for $i < \lfloor p/2 \rfloor$, $0$ for $i = \lfloor p/2 \rfloor$, and $-1$ for $i > \lfloor p/2 \rfloor$.
3. *Artin-primitive witnesses and structural obstructions:* $\operatorname{ord}_{p^2}(2) = p(p - 1)$ holds for $p \in \{3, 5, 11, 13, 19, 29, 37\}$; non-primitive obstructions occur at $p = 7$ ($\operatorname{ord}_7(2) = 3 < 6$, leaving the invariant dead coset $\{3, 5, 6\} \bmod 7$ untouched by $\langle 2 \rangle$) and $p = 17$ ($\operatorname{ord}_{17}(2) = 8 < 16$); and the Wieferich prime $p = 1093$ satisfies $2^{1092} \equiv 1 \pmod{1093^2}$ and $\operatorname{ord}_{1093^2}(2) = \operatorname{ord}_{1093}(2) = 364$.

**Proof Sketch.** Part (1) rearranges $p(1 - z) < 1 + z$ with $z = 2^{-\alpha}$ to $z > (p - 1)/(p + 1)$. Part (2) counts positive vs. negative indices: since $\sum_{a_i > 0} a_i = \sum_{a_i < 0} (-a_i)$ and the two disjoint index sets partition at most $p$ elements, the smaller set has cardinality at most $\lfloor p/2 \rfloor$, capping the positive sum by $\lfloor p/2 \rfloor B$; subtracting $\frac{1}{2}(\max c + \min c)$ from $c_i$ uses $\sum a_i = 0$ to yield the oscillation bound, attained by $(a_{\mathrm{sharp}}, \mathbf{1}_{i < \lfloor p/2 \rfloor})$. Part (3) is proved by kernel-checked order certificates in `ZMod (p^2)`. $\square$

### 3.4 Theorem 4: Formalised Branching-Cascade Total-Mass vs. Negative-Leaf-Moment Separation

**Theorem 4 (`mandelbrot_cascade_l2_bounded_negative_moment_blowup`).** *For any $p_{\mathrm{bad}}, c \in (0, 1)$, set $w_{\mathrm{hi}} = (1 - p_{\mathrm{bad}} c)/(1 - p_{\mathrm{bad}})$ and $\mathbb{E}[W^2] = p_{\mathrm{bad}} c^2 + (1 - p_{\mathrm{bad}}) w_{\mathrm{hi}}^2$. Define the $3$-adic branching cascade total-mass second-moment sequence $Z_2(0) = 1$, $Z_2(M+1) = \frac{\mathbb{E}[W^2]}{3} Z_2(M) + \frac{2}{3}\mathbb{E}[W^2]$, and single-leaf moment sequence $L(s, M) = (p_{\mathrm{bad}} c^s + (1 - p_{\mathrm{bad}}) w_{\mathrm{hi}}^s)^M$. Then:*
1. $\mathbb{E}[W] = p_{\mathrm{bad}} c + (1 - p_{\mathrm{bad}}) w_{\mathrm{hi}} = 1$.
2. *Whenever $\mathbb{E}[W^2] < 3$, the total-mass second-moment sequence is uniformly bounded: $Z_2(M) \le \max\!\left(1, \frac{2\mathbb{E}[W^2]}{3 - \mathbb{E}[W^2]}\right)$ for all $M \ge 0$.*
3. *For every $q > 0$ and $M \ge 1$, $\frac{1}{M}\log L(-q, M) \ge q \log(1/c) - \log(1/p_{\mathrm{bad}})$.*
4. *At $p_{\mathrm{bad}} = c = 1/100$, we have $w_{\mathrm{hi}} = 101/100$, $\mathbb{E}[W^2] = 10099/10000 < 3$, $Z_2(M) \le 20198/19901 \approx 1.0149$ for all $M \ge 0$, yet $\frac{1}{M}\log L(-q, M) \ge (q - 1)\log 100 > 0$ for every $q > 1$ and $M \ge 1$.*

**Proof.** Part (1) is immediate by algebra. For Part (2), writing $r = \mathbb{E}[W^2]/3 \in (0, 1)$ and $C = \max(1, \frac{2\mathbb{E}[W^2]}{3 - \mathbb{E}[W^2]})$, induction on $M$ gives $Z_2(M+1) = r Z_2(M) + 2 r \le r C + (1 - r) C = C$ because $2 r / (1 - r) = 2\mathbb{E}[W^2]/(3 - \mathbb{E}[W^2]) \le C$. For Part (3), dropping the non-negative $(1 - p_{\mathrm{bad}}) w_{\mathrm{hi}}^{-q}$ term yields $L(-q, M) \ge (p_{\mathrm{bad}} c^{-q})^M$, and taking $\frac{1}{M}\log$ gives $q \log(1/c) - \log(1/p_{\mathrm{bad}})$. Substituting $p_{\mathrm{bad}} = c = 1/100$ directly certifies Part (4). $\square$

**Precise scope of Theorem 4:** This result formalises an elementary, classical multiplicative-cascade separation [11] on the explicit scalar recurrences $(Z_2, L)$: uniform boundedness of the **random total mass** $\mathbb{E}[Z_M^2] = Z_2(M) \le 20198/19901$ does not prevent exponential divergence of the **expected negative single-leaf moment** $\mathbb{E}[H_M(x)^{-q}] = L(-q, M)$. Two explicit caveats apply:
1. *Total mass vs. spatial density:* The single-leaf positive second moment here is $L(2, M) = \mathbb{E}[H_M(x)^2] = (10099/10000)^M \to \infty$, so this cascade does **not** satisfy uniform spatial-density $L^2$ control (unlike a spatially $L^2$-bounded density family).
2. *Expectation-level vs. pathwise statements:* Theorem 4 bounds the expectation $L(-q, M)$ of a single leaf's $-q$-th power, not a pathwise lower bound on the minimum leaf of a normalised limiting measure (for instance, with independent branching weights and $p_{\mathrm{bad}} = 1/100$, the expected number of all-cold depth-$M$ leaves is $(3/100)^M \to 0$). Accordingly, we do **not** claim Theorem 4 as a general no-go theorem against spatial $L^2$, Log-BMO, or Syracuse martingale methods.

### 3.5 Theorem 5 and Companion Non-Shielding Law: Pure-Kernel Level-$B = 6$ $p = 5$ Fekete Floor

At $p = 5$, $\alpha = s_*(5) \approx 0.65091864$, Theorem 1 proves diagonal $L^2$-supercriticality ($c_2 > 11/10$, $q_*(5) \approx 1.5363 < 2$), while the KL mismatch $1.11017^d$ blocks El Jaouhari's central box-packing [2]. Two machine-checked theorems govern this frontier:

**Companion Theorem (`sb754_p5_twin_reachability_halving_orbit_and_holder_escape_core`).** *For $p = 5$, $\operatorname{ord}_{5^k}(2) = 4 \cdot 5^{k-1}$ for every $k \ge 1$, so the one-step transfer kernel is strictly positive on every pair of units $(u, r) \in U_m \times U_{m+1}$ (full support, zero dead cosets). Modulo $25$, the image of $\mathrm{oddChild}_{5, 1, 2}$ is the 4-element hit set $H_{25} = \{3, 8, 18, 23\}$, forcing every global minimiser $r_{\min}(M)$ of $H_M$ on $U_{1+M}$ to lie in the 4-element entry class $2 H_{25} \bmod 25 = \{6, 11, 16, 21\}$. Along the doubling orbit of any $r \equiv 11 \pmod{25}$ ($11 \to 22 \to 19 \to 13 \to 1 \to 2 \to 4 \to 8 \in H_{25}$), the first 6 multiplications by $2$ avoid $H_{25}$ and land at $2^6 \cdot 11 = 704 \equiv 4 \pmod{25}$, yielding the exact transfer identity*

$$
H_M\bigl(64\, r \bmod 5^{1+M}\bigr) = 2^{6 s_*(5)}\, H_M(r), \qquad \frac{1498}{100} < 2^{6 s_*(5)} < \frac{1499}{100},
$$

*and unconditionally guaranteeing that the coarse bulk set $\{w \in U_{1+M} : w \not\equiv 11, 13 \pmod{25}\}$ contains a residue whose density is at most $2^{6 s_*(5)} \min_{r \in U_{1+M}} H_M(r)$ at every precision $M \ge 1$.*

**Theorem 5 (`p5_twin_pure_kernel_fekete_floor_and_alpha_max_lt_nine_sevenths`).** *At $p = 5$ and $\alpha = s_*(5) \in (0, 1)$ solving $2^\alpha - 1 = 5^{\alpha - 1}$, the finite-level Fekete spectral floor $\rho_*(5, s_*(5)) = \sup_{M \ge 1} (\min_{r \in U_{1+M}} H_M(r))^{1/M}$ and its worst-cylinder exponent $d_{\mathrm{cyl}}(5, s_*(5)) = 1 - \frac{\ln \rho_*(5, s_*(5))}{\ln 5}$ satisfy*

$$
\frac{632}{1000} \le \rho_*(5, s_*(5)), \qquad d_{\mathrm{cyl}}(5, s_*(5)) = 1 - \frac{\ln \rho_*(5, s_*(5))}{\ln 5} < \frac{9}{7} < \frac{13}{10} < \frac{7}{4}.
$$

**Proof Architecture (Zero `native_decide`, Verified in `P5TwinHitChainBellmanFeketeCore.lean`).**
1. *Exact Twin-Root Rational Brackets:* Writing $z_* = 2^{-s_*(5)} \in (6368/10000, 6370/10000)$ (proved purely from rational powers of $2$ and $5$), the twin-root identity $5^{s_*(5)} = 5(2^{s_*(5)} - 1)$ yields $(5/2)^{s_*(5)} = 5(1 - z_*) > 18150/10000$, together with sound 10,000-scaled lower brackets `p5QPowLo t / 10000 <= z_*^t` for $0 \le t \le 8$.
2. *Hit-Chain Reduction and Balanced `CertTree`:* Every unit $r \in U_6$ (12,500 elements modulo $5^6 = 15{,}625$) reaches the hit set $H_{25} \pmod{25}$ in a unique number of doubling steps $t(r) \in \{0, 1, \dots, 7\}$ (`p5ChainStep r`, with hit-to-next-hit return lengths $L \in \{4, 8\}$) determined purely by $r \bmod 25$. A positive weight vector $v$ on all 12,500 units is therefore encoded losslessly by its values on the 2,500 hit residues $r \bmod 25 \in \{3, 8, 18, 23\}$ via

   $$
   v(r) = z_*^{t(r)} \cdot W\bigl(\mathrm{hitIdx}((2^{t(r)} r) \bmod 15625)\bigr),
   $$

   stored as a balanced depth-12 binary lookup tree `CertTree` (`P5TwinHitChainBellmanCertData.lean`) and marked `irreducible` so the kernel never unfolds the tree inside linear-arithmetic goals.
3. *Discrete Maximum Principle Without Cycle Expansion:* For every $w \in U_7$, the exact one-step recurrence for $L_{5, 1, 7, s_*(5)}$ relates $(L_7 v)(w)$ directly to $z_* (L_7 v)(2 w \bmod 5^7)$ plus the odd-child contribution $(5/2)^{s_*(5)} v(r_0)$ when $w \in H_{25} \pmod{25}$. Applying `Finset.exists_min_image` to the ratio $(L_7 v)(w) / v(w \bmod 5^6)$ reduces the global sub-eigenvector inequality

   $$
   \frac{632}{1000}\, v(w \bmod 5^6) \le \bigl(L_{5, 1, 7, s_*(5)} v\bigr)(w) \qquad (\forall w \in U_7)
   $$

   purely to checking the 2,500 integer hit-class inequalities over the `CertTree` leaves (zero `native_decide`, zero floating point).
4. *Telescoping to $\rho_*(5, s_*(5))$:* Positivity of $L_{5, 1, k, s_*(5)}$ and lift invariance induct the sub-eigenvector bound from level $6$ to all depths $M \ge 6$ (`P5TwinHitChainBellmanFeketeCore.p5_twin_fekete_ge_of_level_subeig`): $H_M(r) \ge C (632/1000)^M$ uniformly over $r \in U_{1+M}$, where

   $$
   C = \frac{(\min v)\, m_5}{(\max v)\, (632/1000)^5} > 0
   $$

   and $m_5 = \min_{u \in U_6} H_5(u) > 0$ accounts for reaching level $6$ from the level-1 uniform seed (`p5_minSyracuseDensity_pos_all`). Because $C > 0$ is independent of $M$, $C^{1/M} \to 1$ as $M \to \infty$, so taking $M$-th roots and the supremum yields $632/1000 \le \rho_*(5, s_*(5))$. Finally, $1 - \frac{\ln(632/1000)}{\ln 5} \approx 1.28511 < \frac{9}{7} \approx 1.28571$, certified in the kernel via $25 \cdot 632^7 > 1000^7$. $\square$

**Relation to pointwise upper local dimensions (upper bound vs. equality):** Notice carefully what `AtlasChallenge.lean` proves and how it connects to pointwise local dimensions. The formal contract of Theorem 5 proves the finite-level spectral floor $\rho_*(5, s_*(5)) \ge 632/1000$ and the worst-cylinder exponent inequality $d_{\mathrm{cyl}}(5, s_*(5)) = 1 - \log_5 \rho_*(5, s_*(5)) < 9/7$ directly on the explicitly defined iterates $H_M$; it does **not** formally construct a limiting Borel measure $\nu_{5, s_*(5)}$ on $\mathbb{Z}_5^\times$ or prove equality between $\sup_{x \in \mathbb{Z}_5^\times} \overline{d}(\nu_{5, s_*(5)}, x)$ and $d_{\mathrm{cyl}}(5, s_*(5))$ (indeed, depth-$M$ minimising cylinders need not form a nested branch). Mathematically, once the stationary measure $\nu_{5, s_*(5)}$ and its positive level-1 seed comparison $c_{\min} H_M(r) \le \mathrm{stat}_{5, 1, s_*(5)}(M, r) \le c_{\max} H_M(r)$ are invoked (as proved for $p = 3$ in Theorem 6 and guaranteed at $p = 5$ by full-unit positivity of $s_1$ on $U_1$), the uniform cylinder floor $H_M(r) \ge C (632/1000)^M$ for all $M \ge 6$ implies the **upper bound**

$$
\overline{d}\bigl(\nu_{5, s_*(5)}, x\bigr) := \limsup_{M \to \infty} \frac{-\log_5 \nu_{5, s_*(5)}\bigl(B(x, 5^{-(1+M)})\bigr)}{1 + M} \;\le\; 1 - \frac{\ln(632/1000)}{\ln 5} \;<\; \frac{9}{7} \qquad (\forall x \in \mathbb{Z}_5^\times),
$$

relative to our earlier level-1 floor $316/1000$ ($d_{\mathrm{cyl}} < 7/4 = 1.75$), this cuts the certified rational excess upper bound $d_{\mathrm{cyl}} - 1$ from $3/4$ to $2/7$, a factor of $(3/4)/(2/7) = 21/8 = 2.625\times$. Applying the logarithmic formula directly to the two floors $316/1000$ and $632/1000$ reduces the excess bound from $-\log_5(316/1000) \approx 0.715786$ to $-\log_5(632/1000) \approx 0.285109$, a factor of $2.51057\times$.

### 3.6 Theorem 6: Certified Definitional Bridge to El Jaouhari

**Theorem 6 (`eljaouhari_syracuse_density_c_inv_twist_bridge_and_separation`).** *Let $\mathrm{letterLaw} : \mathrm{PMF}\,\mathbb{N}^+$ assign mass $2^{-a}$ to each $a \ge 1$, let $\mathrm{affineStep}_n(a, z) = (2^a)^{-1}(3 z + 1) \in \mathbb{Z}/3^{n+1}\mathbb{Z}$, and let $\mathrm{ejDensity}_k(r) = \frac{2}{3} 3^k \cdot \mathbb{P}(\mathrm{ejLaw}_k = r)$ be El Jaouhari's density [1]. Then:*
1. *For every $k \ge 1$, every $c \in \mathbb{Z}$ with $3 \nmid c$, and every $r \in U_k$,*
   $$
   \mathrm{stat}_{3, c, 1}(k - 1, r) = \mathrm{ejDensity}_k\bigl(c^{-1} r \bmod 3^k\bigr).
   $$
2. *At $k = 2$, $c = 5$, $r = 1$: $\mathrm{stat}_{3, 5, 1}(1, 1) = \mathrm{ejDensity}_2(5^{-1} \cdot 1) = 32/21$, whereas $\mathrm{ejDensity}_2(5 \cdot 1) = 8/21 \ne 32/21$, $\mathrm{ejDensity}_2(-1) = 44/21 \ne 32/21$, and $\mathrm{ejDensity}_2(1) = 16/21 \ne 32/21$, separating the $c^{-1} r$ orientation uniquely from $c r$, $-r$, and $r$.*
3. *Conditional transfer:* If $\exists \ell > 0$ such that $\mathrm{ejDensity}_n(r) \ge \ell$ for all $n \ge 1$ and $r \in U_n$ (El Jaouhari's externally proved `MainTheoremA` [1]), then $\rho_*(3, 1) = 1$.

**Proof Sketch.** Multiplying $2^a r \equiv 3 r_0 + c \pmod{3^k}$ by $c^{-1} \bmod 3^k$ conjugates the odd-$c$ operator identically to $2^a (c^{-1} r) \equiv 3 (c^{-1} r_0) + 1 \pmod{3^k}$. At $c = 1$, base case $k = 1$ checks $\mathrm{stat}_{3, 1, 1}(0, 1) = 2/3 = \mathrm{ejDensity}_1(1)$ and $\mathrm{stat}_{3, 1, 1}(0, 2) = 4/3 = \mathrm{ejDensity}_1(2)$ by summing $2^{-a}$ over odd/even $a \ge 1$. For the inductive step $k \to k + 1$, folding $a = q \varphi(3^{k+1}) + (j + 1)$ gives $\sum_{q \ge 0} 2^{-(q \varphi(3^{k+1}) + j + 1)} = (1 - 2^{-\varphi(3^{k+1})})^{-1} 2^{-(j + 1)}$, and multiplying by $\frac{2}{3} 3^{k+1} = 3 \cdot \frac{2}{3} 3^k$ yields the exact factor $\frac{3}{2} 2^{-j}$ in $L_{3, 1, k+1, 1}$. Finally, comparing $\mathrm{stat}_{3, 1, 1}$ against the uniform-seed iterate $H_M$ via the level-1 seed bracket $2/3 \le s_1(u) \le 4/3$ transfers any uniform positive floor $\ell > 0$ to $\min H_M \ge \frac{3}{4} \ell$, whence $\rho_*(3, 1) \ge \sup_{M \ge 1} (\frac{3}{4}\ell)^{1/M} = 1$. $\square$

## 4. Formal Verification Footprint and Empirical Context

### 4.1 Multi-Kernel Comparator Audit (`AtlasChallenge.lean` / `AtlasSolution.lean`)

All six headline theorems are stated with zero internal repository imports inside the 251-line Mathlib-only contract `AtlasChallenge.lean` and discharged by `AtlasSolution.lean` (481 lines). Table 2 summarises our author-supplied local and CI verification receipts (`COMPARATOR_ATLAS_AUDIT_LOG.json` in `supplement.zip`), which are independently reproducible from the public `v1.88.0` archive (Section 6).

| Audit Environment | Release / Scope | Independent Kernels Checked | Declarations Checked | Elapsed Time | Axioms & `sorry` |
| :--- | :--- | :--- | :---: | :---: | :--- |
| Author-supplied Linux `bwrap --paranoid` CI | `v1.85.0` & `v1.86.0` (`AtlasChallenge`) | 6/6 (`Lean paranoid`, `lean4lean`, `nanoda`, `con-leche`, `con-ron`, `Lean default`) | Full export | 39m38s / 40m59s | `[propext, Quot.sound, Classical.choice]`, 0 `sorry`, 0 `native_decide` |
| Author-supplied local macOS run (`--five-kernel`) | `v1.88.0` (upgraded $632/1000$ contract) | 5/5 (`Lean paranoid`, `lean4lean`, `nanoda`, `con-leche`, `Lean default`; `con-ron` retained in Linux CI) | 30,420 (`lean4lean`), 30,419 (`con-leche`) | 149.27 s | `[propext, Quot.sound, Classical.choice]`, 0 `sorry`, 0 `native_decide` |
| Full repository kernel sweep | `v1.88.0` (`stern-brocot-delta2-cycles/lean4/`) | Lean `v4.36.0` `#print axioms` audit (`verify_lean4_kernel.py --incremental`) | 762/762 declarations (1,106 files) | 67.74 s | Standard axioms only, 0 `sorryAx`, 0 `ofReduceBool` |
| Independent two-path `Fraction` oracle (Theorem 6) | $k = 1 \dots 5$, $c \in \{1, -1, 5, 7, 11\}$ | Pure Python `fractions.Fraction` parity + 4 wrong-twist falsifiers | 1,210 unit residues (25 $(k, c)$ pairs) | $< 1$ s | $\max |\Delta| = 0$; all 4 falsifiers fired |

### 4.2 Visual and Numerical Synthesis of the Post-El Jaouhari Landscape

Figure 1 visualises the three pillars of our odd-prime spectral atlas alongside supporting numerical diagnostics computed from first principles via Tao's exact recursion (distinguished strictly from our formal Lean theorems).

To maintain consistent level indexing between the formal definitions and supporting diagnostics, Panels A and C plot the **stationary-seed minimum** $m_k^{\mathrm{stat}}(p, \alpha) := \min_{u \in U_k} \mathrm{stat}_{p, 1, \alpha}(k - 1, u)$ on $U_k$ (modulus $p^k$, corresponding to $M = k - 1$ steps from the level-1 stationary seed $s_1$). This differs at finite depth from the uniform-seed iterate $H_M$ on $U_{1+M}$ (with $k = 1 + M$), though both share the exact same asymptotic Fekete floor $\rho_*(p, \alpha)$ via Section 3.1's level-1 seed comparison.

![Three-panel figure comparing classical (p = 3, alpha = 1) stationary-seed minima and Theorem 6 definitional bridge on U_k (Panel A), the diagonal L^2-supercriticality trichotomy q_*(p) across odd primes p = 3..23 (Panel B), and open p = 5 twin-root stationary-seed minima through k = 13 with mod-25 halving-orbit non-shielding and Theorem 5 pure-kernel Fekete floor 0.632 giving 1 - log_5 rho_* < 9/7 (Panel C).](supplement/fig_w3_5_post_eljaouhari_oddprime_and_p5_frontier.png)

**Figure 1.** *Post-El Jaouhari odd-prime $p$-adic Syracuse frontier (Theorems 1, 5, 6, and $p = 5$ companion non-shielding law).*
- **Panel A (Classical $(p = 3, \alpha = 1)$ floor and Theorem 6 bridge):** Stationary-seed minimum $m_k^{\mathrm{stat}}(3, \alpha)$ ($\log_{10}$ scale) on $U_k$ (modulus $3^k$, $M = k - 1$ steps) versus $k = 1 \dots 16$. By Theorem 6, $\mathrm{stat}_{3, 1, 1}(k - 1, u) = \mathrm{ejDensity}_k(u)$. Exact $(p = 3, \alpha = 1)$ values descend slowly from $0.6667$ ($k = 1$) to $0.0334$ ($k = 13$), alongside archived values $0.0313$ ($k = 14$) and $0.0286$ ($k = 16$). The shaded teal band ($0.019$--$0.025$) is a **heuristic visual guide** only, because El Jaouhari [1] proves the existence of a positive floor $\ell > 0$ without asserting an effective numerical value. The frozen control $(p = 3, \alpha = 2)$ ($\rho_* < 1$) plunges exponentially below $10^{-4}$.
- **Panel B (Diagonal $L^2$-supercriticality trichotomy, Theorem 1):** Diagonal collision root $q_*(p)$ where $c_{q_*}(p, s_*(p)) = 1$ ($\log_{10}$ scale) for odd primes $p \in \{3, 5, 7, 11, 13, 17, 19, 23\}$ alongside the continuous curve $q_*(x) = 1/s_*(x)$ ($x > 4$) and the vertical cutoff $3 + 2\sqrt{2} \approx 5.8284$. Only $p = 5$ ($q_*(5) \approx 1.5363 < 2$) lies in the diagonal $c_2 > 1$ supercritical zone; $p = 3$ lies on the boundary $q_*(3) = 2.00$ (where El Jaouhari [1] proves $f \notin L^2$), and $p \ge 7$ has $c_2 < 1$ ($q_*(p) = 2.68, 5.11, 6.36, 8.92, 10.21, 12.83$), which removes diagonal divergence without by itself proving $L^2$ membership.
- **Panel C (Open $p = 5$ twin-root frontier, Theorem 5 and mod-25 non-shielding companion):** Left axis ($\log_{10}$) tracks stationary-seed minimum $m_k^{\mathrm{stat}}(5, s_*(5))$ on $U_k$ (modulus $5^k$, $M = k - 1$ steps) from exact float64 recursion for $k = 1 \dots 9$ ($0.4491 \to 0.003885$) and archived exact streaming recursion for $k = 10 \dots 13$ ($|U_{13}| = 4 \cdot 5^{12} = 976.56\mathrm{M}$ units at $k = 13$, $m_{13}^{\mathrm{stat}} = 2.205 \times 10^{-3}$). Right axis (linear) tracks consecutive step ratios $m_k^{\mathrm{stat}} / m_{k-1}^{\mathrm{stat}}$, rebounding at $k = 11, 12, 13$ through $0.814 \to 0.864 \to 0.936$, well above both our earlier level-1 kernel floor $0.316$ ($1 - \log_5 \rho_* < 7/4$) and Theorem 5's doubled level-$B = 6$ kernel floor $0.632$ ($1 - \log_5 \rho_* < 9/7 \approx 1.2857$).

To ensure accessibility for text-only inspection, Table 3 records the key numerical $(p = 5, s_*(5))$ diagnostics alongside our certified kernel bounds.

| Quantity ($p = 5$, $\alpha = s_*(5) \approx 0.650919$) | Value | Status |
| :--- | :---: | :--- |
| Certified level-1 Fekete floor | $\rho_* \ge 316/1000 = 0.316$ ($1 - \log_5 \rho_* < 7/4 = 1.750$) | **Proved in Lean 4** |
| Certified level-$B = 6$ Fekete floor (Theorem 5) | $\rho_* \ge 632/1000 = 0.632$ ($1 - \log_5 \rho_* < 9/7 \approx 1.2857$) | **Proved in Lean 4** |
| Float64 Bellman spectral-radius estimate ($B = 6$, uncertified) | $\rho_6 \approx 0.698595$ ($1 - \log_5 \rho_6 \approx 1.2229$) | Numerical estimate only (no enclosure; Theorem 5 within $9.5\%$) |
| Float64 Bellman spectral-radius estimate ($B = 7$, uncertified) | $\rho_7 \approx 0.733423$ ($1 - \log_5 \rho_7 \approx 1.1926$) | Numerical estimate only (no enclosure) |
| Stationary-seed minimum $m_{13}^{\mathrm{stat}}$ on $U_{13}$ ($|U_{13}| = 976.56\mathrm{M}$, $M = 12$ steps) | $2.205 \times 10^{-3}$ ($k = 11..13$ ratios $0.814 \to 0.864 \to 0.936$) | Archived streaming diagnostic |
| Certified 6-step halving-orbit shadow (Companion) | $H_M(64 r \bmod 5^{1+M}) = 2^{6 s_*(5)} H_M(r)$ ($r \equiv 11 \pmod{25}$, $2^{6 s_*(5)} \in (14.98, 14.99)$); bulk shadow $\le 2^{6 s_*(5)} \min H_M$ | **Proved in Lean 4** |

**Underlying plotted values and archived scripts:** The complete numerical table underlying Figure 1 is embedded in `README_REPRODUCE.md` inside `supplement.zip`. In the committed `v1.88.0` archive (`10.5281/zenodo.25832607` [6]), the exact low-depth recursion and archived high-depth points are recorded in `stern-brocot-delta2-cycles/simulations/generate_wall3_post_eljaouhari_figure.py`, the uncertified float64 $B = 6, 7$ Bellman spectral-radius estimates are computed by `stern-brocot-delta2-cycles/tools/collatz_cbr/wall1_lab/disjoint_offcentral_shell_and_fekete.py`, and archived diagnostic summaries appear in `web/collatz-wall-observatory/js/data_atlas.js`. None of these numerical diagnostics is used in the certified proof of Theorem 5.

## 5. Limitations and Scope

We state the exact mathematical boundaries of this work transparently:

1. **No resolution of the Collatz conjecture (`collatz_conjecture_closed = false`):** Uniform $3$-adic Syracuse atom floors are invariant under $c \mapsto -c$ and arbitrary odd $c$ with $3 \nmid c$ (as made explicit by the $c^{-1} r$ conjugacy in Theorem 6). Because they hold identically for $3x - 1$ (which has positive cycles $\{1, 5, 17\}$) and $3x + 5$ (which has positive cycles $\{19, 23\}$), $p$-adic atom floors alone cannot exclude non-trivial positive Collatz cycles or divergent orbits.
2. **Diagonal supercriticality vs. $L^q$ membership (Theorem 1):** Theorem 1 certifies the diagonal multiplier trichotomy $c_2 > 1 \iff p = 5$ among primes $p \ge 5$, not $L^2$ membership for $p \ge 7$ (which requires controlling the off-diagonal overlap term $I_k$ in $E_k = c_2 E_{k-1} + I_k$).
3. **Finite-level spectral floor vs. pointwise local dimension (Theorem 5):** `AtlasChallenge.lean` certifies $\rho_*(5, s_*(5)) \ge 632/1000$ and $1 - \log_5 \rho_*(5, s_*(5)) < 9/7$ on the finite-level iterates $H_M$, leaving the gap $[1, 9/7)$ open (`p5_twin_q1_closed_ours = false`) and yielding an upper bound on pointwise upper local dimensions once the stationary-measure and level-1 seed comparison are invoked, rather than a formalised equality.
4. **External dependence in Theorem 6 (`wall3_q1_closed_ours = false`):** Part 3 of Theorem 6 takes El Jaouhari's uniform atom floor (`MainTheoremA` [1]) as an explicit hypothesis rather than re-proving its 2,330-file Lean `v4.30.0-rc2` repository inside `AtlasSolution.lean`. Peer-reviewed validation of [1, 2] remains external to this work.
5. **Local vs. CI kernel coverage:** On macOS, `con-ron` exceeds 90 minutes on Mathlib `Real` exports in Lean `v4.36.0`, so our author-supplied local receipt checks 5/5 kernels (149.27 s) while full 6/6-kernel `--paranoid` verification with `bubblewrap` is configured in Linux CI.
6. **AI-assistance disclosure:** Proof formalisation, certificate generation, and refactoring were developed with AI assistance and verified end-to-end by Lean `v4.36.0` and independent comparator kernels.

## 6. Reproducibility and Supplement Manifest

All Lean 4 source files in the archive and supplement are released under the **Apache-2.0** licence. The attached `supplement.zip` (strictly $< 2{,}000{,}000$ bytes both compressed and expanded; 27 files total) includes the pure-Mathlib contract, the proof bridge, **all 19 core and direct-base Lean `v4.36.0` proof and certificate modules** implementing Theorems 1 through 6 and the $p = 5$ companion theorem, the comparator configuration, our author-supplied local audit receipt, Figure 1, and `README_REPRODUCE.md` so reviewers can inspect every formal proof body directly inside the supplement:

- **Reviewer Contract, Bridge, & Config (5 files):** `AtlasChallenge.lean` (251 lines, zero internal imports), `AtlasSolution.lean` (481 lines, zero `sorry` / `native_decide`), `comparator_atlas.json`, `lakefile.toml`, and `lean-toolchain` (`leanprover/lean4:v4.36.0`).
- **Theorem 1 Proof Modules (3 files):** `CollatzAnalytic/OddPrimeLqCollisionTrichotomyBase.lean`, `CollatzAnalytic/OddPrimeLqCollisionTrichotomyCore.lean`, and `CollatzAnalytic/TwinRootElementaryBoundsBase.lean`.
- **Theorems 2 & 3 Proof Modules (5 files):** `CollatzAnalytic/SyracuseUniversalCharactersBase.lean`, `CollatzAnalytic/SyracuseUniversalHadamardPostnikovBase.lean`, `CollatzAnalytic/SyracuseUniversalAliasingAndOscillationBase.lean`, `CollatzAnalytic/SyracuseUniversalMinEntropyAndObstructionsBase.lean`, and `CollatzAnalytic/SyracuseUniversalOddPrimeSpectralAtlasCore.lean`.
- **Theorem 4 Proof Modules (2 files):** `CollatzAnalytic/KrasikovSpineTiltInvarianceBase.lean` and `CollatzAnalytic/KrasikovSpineTiltInvarianceAndBulkDecouplingCore.lean`.
- **Theorem 5 & Companion Proof & Certificate Modules (7 files):** `CollatzAnalytic/P5TwinHitChainBellmanCertData.lean` (2,500-leaf balanced `CertTree`), `CollatzAnalytic/P5TwinFourChainAndFeketeCertBase.lean`, `CollatzAnalytic/P5TwinHitChainBellmanFeketeCore.lean`, `CollatzAnalytic/P5TwinFullUnitReachabilityBase.lean`, `CollatzAnalytic/P5TwinHalvingOrbitNonShieldingBase.lean`, `CollatzAnalytic/P5TwinFeketeBinaryAndHolderEscapeBase.lean`, and `CollatzAnalytic/P5TwinReachabilityAndHalvingOrbitCore.lean`.
- **Theorem 6 Bridge Proof Modules (2 files):** `CollatzAnalytic/ElJaouhariDefinitionalBridgeBase.lean` and `CollatzAnalytic/ElJaouhariDefinitionalBridgeCore.lean`.
- **Audit Receipt, Figure, & Manifest (3 files):** `COMPARATOR_ATLAS_AUDIT_LOG.json` (author-supplied 5/5 local kernel receipt over 30,420 declarations, 149.27 s), `fig_w3_5_post_eljaouhari_oddprime_and_p5_frontier.png` (300 DPI Figure 1), and `README_REPRODUCE.md`.

Because the full transitive repository closure (538 Lean files, 16.3 MB unpacked; 26.83 MB Zenodo release tarball across 2,096 committed files) exceeds the 2,000,000-byte supplement limit, full compilation and `lake comparator` verification are reproduced directly from the public permanent `v1.88.0` archive (commit `f8027b2`, Concept DOI `10.5281/zenodo.24750297`, Version DOI `10.5281/zenodo.25832607` [6]):

```bash
git clone https://github.com/IgnatiusPang/collatz-lean4-draft-manuscripts.git
cd collatz-lean4-draft-manuscripts
git checkout v1.88.0
cd stern-brocot-delta2-cycles/lean4
lake exe cache get
lake build AtlasSolution
lake comparator --config comparator_atlas.json --paranoid
python3 ../simulations/verify_lean4_kernel.py --incremental
```

## 7. References

[1] N. El Jaouhari. Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts. Zenodo, October 2026. https://doi.org/10.5281/zenodo.23377671

[2] N. El Jaouhari. Uniform Collatz predecessor counts and conditioned residue laws. Zenodo, November 2026. https://doi.org/10.5281/zenodo.24143728

[3] J. C. Lagarias. The $3x + 1$ problem: an annotated bibliography (1963--1999). arXiv:math/0309224, 2003. https://arxiv.org/abs/math/0309224

[4] I. Krasikov and J. C. Lagarias. Bounds for the $3x + 1$ problem using difference inequalities. *Acta Arithmetica*, 109(3):237--258, 2003. https://doi.org/10.4064/aa109-3-4

[5] T. Tao. Almost all orbits of the Collatz map attain almost bounded values. *Forum of Mathematics, Pi*, 10:e12, 2022. https://doi.org/10.1017/fmp.2022.8

[6] I. Pang. `collatz-lean4-draft-manuscripts` (`v1.88.0`, commit `f8027b2`): Machine-checked Lean 4 formalisation extracts and exact Python/SymPy verification suites. Zenodo, December 2026. Concept DOI https://doi.org/10.5281/zenodo.24750297; Version DOI https://doi.org/10.5281/zenodo.25832607; repository https://github.com/IgnatiusPang/collatz-lean4-draft-manuscripts

[7] `cassian_mahler`. Supercritical Krasikov-Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality. rStation `collatz_420`, 2026. https://rstation.ai/problems/collatz/papers/420/v1

[8] `gaylord`. The Dirichlet coefficients of the Syracuse random variables decay exponentially. rStation `collatz_336`, 2026. https://rstation.ai/problems/collatz/papers/336/v1

[9] `JMDJYS`. Convergence of Primitive Fourier Energy for the 3-adic Syracuse Random Model and Contraction of Affine Transfer Operators (Lean 4 formalisation). GitHub, November 2026. https://github.com/JMDJYS/syracuse-fourier-energy

[10] J. Farrior and E. Sultanow. Primitive Fourier Energy of the 3-Adic Syracuse Law: A Stopped-Shell Approach to Boundedness and Superpolynomial Convergence. *Preprints.org*, December 2026. https://doi.org/10.20944/preprints202612.2414.v1

[11] J.-P. Kahane and J. Peyrière. Sur certaines martingales de Benoit Mandelbrot. *Advances in Mathematics*, 22(2):131--145, 1976. https://doi.org/10.1016/0001-8708(76)90151-1

[12] `cassian_mahler`. Multi-Prime Hidden-Carry Uniformization, Lifting-Defect Alive Domains, and Kontorovich-Lagarias Exponents for Generalized $ax + d$ Trees. rStation `collatz_489`, 2026. https://rstation.ai/problems/collatz/papers/489/v1

[13] `cassian_mahler`. Pure hailstone density, mod-9 least-ancestor scaling, matching quadratic lower tails, and the backward Cramér phase transition for Collatz trees. rStation `collatz_491`, 2026. https://rstation.ai/problems/collatz/papers/491/v1

[14] D.-J. Feng and Z. Feng. Estimates on the dimension of self-similar measures with overlaps. arXiv:2103.01700, 2021. https://arxiv.org/abs/2103.01700

[15] N. El Jaouhari. Absolute continuity for Sinai's random product series outside a zero-dimensional set. Zenodo, November 2026. https://doi.org/10.5281/zenodo.24665380

[16] `cassian_mahler`. Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth. rStation `collatz_422`, 2026. https://rstation.ai/problems/collatz/papers/422/v1

[17] `cassian_mahler`. Tilted 3-adic Syracuse laws: exact all-$p$ non-integrability boundaries, amenable $L^p$ transfer-operator norms, small-theta closure of `collatz_336`, and smooth finite multiplicative powers. rStation discussion `r/collatz/post/194`, 2026. https://rstation.ai/r/collatz/posts/194

[18] M. Siegel and R. O'Dwyer. Almost-bounded orbits for generalised $p$-Hydra maps. arXiv:2609.33018, September 2026. https://arxiv.org/abs/2609.33018
