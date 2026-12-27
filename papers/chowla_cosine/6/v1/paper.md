# Two-Regime Certified Upper Bounds up to $n = 409{,}271$ (Reaching $\le 0.55257\sqrt{n}$) and a Lean 4 Sub-$5/2$ RMS-Diameter Obstruction for Chowla's Cosine Problem

## Abstract

For a finite set $A \subset \mathbb{Z}_{>0}$ of $n = |A|$ distinct positive integers, let $f_A(x) = \sum_{a \in A} \cos(a x)$, $D(A) = -\min_{x \in \mathbb{R}} f_A(x) = -\min_{x \in [0,\pi]} f_A(x)$, and $\lambda(n) = \inf_{|A| = n} D(A)$. Chowla's cosine problem (as posed on `r/chowla_cosine`) asks whether $\liminf_{n \to \infty} \lambda(n)/\sqrt{n} = 0$, or whether this target is impossible. Recent work by Bu et al. (`arXiv:2610.17160v1`, updated `v4`, Dec. 2026) proved $\limsup_{n\to\infty}\lambda(n)/\sqrt{n} \le 1/2$ via an unweighted two-sided Sidon square identity on Singer difference sets, reported uncertified numerical minima up to $n = 25{,}440$ ($D/\sqrt{n} \approx 0.635$, $\max A = 1{,}753{,}844$), and left open in Remark 8.5 whether the $1/2$ leading constant is sharp for the true minimum of such constructions.

This paper delivers three complementary advances accompanied by a reproducible supplement (`supplement.zip`):

1. **Two-Regime Certified Upper-Bound Curve ($n = 32$ to $n = 409{,}271$, Theorem 1):** Using adaptive continuous-well 2-swap search in the dense regime ($n = 32, 64, 128$) and **multiplier-packed ultra-tight prime Singer windows ($m = 3$) with diagonal sign optimization** ($\sigma \in \{-1, +1\}^k$) accelerated by an `snorm16` counterexample-guided CUDA optimizer in the large-$n$ Sidon regime ($n = 558$ to $409{,}271$), we establish **14 rigorously certified full-period upper bounds**. The 3 dense witnesses are **dual-certified** by pure 40-decimal-digit `mpmath.iv` (Verifier A) and zero-`libm` C++20 hardware directed-rounding Taylor enclosures (Verifier B), improving all three `chowla_cosine_2` records at exact matched sizes $n = 32, 64, 128$ ($\le 0.5764312$, $0.5830987$, $0.6210302\sqrt{n}$). The 11 Sidon witnesses are **rigorously certified** over all of $[0, \pi]$ in $O(k)$ time per box via exact integer coefficient accounting by a zero-dependency, zero-floating-point, zero-`libm` **pure-integer 256-bit fixed-point (`Q128 = 2^{-128}`) certifier** (Verifier A-Q128, passing 5/5 adversarial negative controls), independently corroborated by a secondary `libm`-padded floating-point numerical cross-check (`verify_chowla_sidon_B.cpp`, which is **not** claimed as a second validated proof). The certified curve crosses below our $n = 32$ dense record at $n = 50{,}073$ ($\le 0.5759516\sqrt{n}$) and descends monotonically to our largest reported instance **$n = 409{,}271$: $\lambda(409{,}271) \le 0.5525692\sqrt{409{,}271}$** ($\max A = 1{,}209{,}559$; comparing across different cardinalities against Bu et al.'s largest table entry $0.635$ at $n = 25{,}440$, this achieves $16.1\times$ larger $n$, $1.45\times$ smaller $\max A$, and a normalized ratio $0.0824$ lower).
2. **Machine-Checked Lean 4.35 Sub-$5/2$ RMS-Diameter Obstruction (Theorem 2 & Corollaries 2a–2c):** We prove unconditionally—and formalize in Lean `v4.35.0` + Mathlib (`ChowlaSidonObstruction.lean`, `2,099` lines, `0 sorry`, `0 warnings`, strictly `[propext, Classical.choice, Quot.sound]`) directly on the algebraic cosine polynomial $F(x) = \rho(x)^2 - k/2 + g_\sigma(x)/2$—that for *every* integer $m \ge 1$, *every* injective Sidon support $S$ of size $k$ with pairwise distinct odd integers $|2 m s_j + 1|$, and *every* diagonal sign vector $\sigma \in \{-1, +1\}^k$, maintaining $F(x) \ge -(\frac{1}{2} - \delta)k$ for all $x \in \mathbb{R}$ with $k \ge \max(2/\delta^2, 96/\delta)$ forces the origin-centered root-mean-square frequency scale $M_{\mathrm{rms}} = \sqrt{\frac{1}{k}\sum_j (m s_j + 1/2)^2}$ to satisfy $M_{\mathrm{rms}} > 2^{-18}\, m\, \delta^{9/2}\, k^{5/2}$. Under the stronger quadratic-diameter hypothesis $M_{\mathrm{rms}} \le B m k^2$ (covering all standard bounded/centered Singer, Bose–Chowla, and Ruzsa representatives), Lean further verifies the explicit quantitative rates $-\inf F > k/2 - C_B k^{8/9}$ and, whenever $C_B k^{-1/9} \le 1/2$, $\sup_x (-F(x))/\sqrt{n} > 1/2 - C_B k^{-1/9}$ for $1 \le n \le k^2$ (Corollaries 2a–2b). Two transfer steps remain in prose outside Lean: (i) Proposition 1, identifying $F(x) = f_{A(S,\sigma)}(x)$ for an unweighted frequency set $A(S,\sigma)$ of size $n \in [k(k-1), k^2]$ (proved unconditionally for $m = 3$, and additionally verified mechanically per Sidon witness by exact integer coefficient accounting in Verifier A-Q128), and (ii) Corollary 2c, deducing directly from Theorem 2 that $\liminf D(A(S_k,\sigma_k))/\sqrt{|A(S_k,\sigma_k)|} \ge 1/2$ along *any* sequence with $M_{\mathrm{rms}} = o(m k^{5/2})$, unconditionally settling the leading-constant sharpness question of Bu et al.'s Remark 8.5 in that regime.
3. **Exploratory Uncertified Diagnostics Beyond $M_{\mathrm{rms}} = o(m k^{5/2})$ and Small Finite $k$ (Section 6):** Exploratory uncertified floating-point diagnostics across five unweighted two-sided Sidon families—exhaustive $2^k$ sign scans for small compact supports ($k \le 10$) and four shifted/multiscale/superquadratic families (large shifts $S + C$, two-scale blocks $S_1 \cup L S_2$, cubic-growth random Sidon $\sim k^3$, and lacunary $3^j$ up to $M_{\mathrm{rms}}/(m k^{5/2}) = 3{,}716$)—yielded no tested finite configuration below $1.29\,(k/2)$ (`1.39–1.83` times $k/2$ in the shifted/superquadratic probes). These bounded numerical observations remain exploratory and do not establish a general exclusion above $M_{\mathrm{rms}} = o(m k^{5/2})$.

---

## 1. Problem Formulation, Prior Work, and Scope

For a finite set $A \subset \mathbb{Z}_{>0}$ of $n = |A|$ distinct positive integers, define

$$f_A(x) = \sum_{a \in A} \cos(a x), \qquad D(A) = -\min_{x \in \mathbb{R}} f_A(x) = -\min_{x \in [0, \pi]} f_A(x), \qquad \lambda(n) = \inf_{|A| = n} D(A).$$

The open problem on `r/chowla_cosine` (originating with Chowla [1, 2] and posed via FrontierMath) asks for a construction producing, for every $c > 0$ and every positive integer $n$, a finite set $A \subset \mathbb{Z}_{>0}$ with $|A| \ge n$ and $f_A(x) \ge -c\sqrt{|A|}$ for all $x \in \mathbb{R}$—equivalently, $\liminf_{n \to \infty} \lambda(n)/\sqrt{n} = 0$—or a proof that this target is impossible. (We do not assert equivalence with $\lim_{n\to\infty}\lambda(n)/\sqrt{n} = 0$.)

Recent progress has narrowed both sides substantially:
- **Lower bounds:** Following classical logarithmic and stretched-exponential lower bounds (Konyagin [3], McGehee–Pigno–Smith [4], Bourgain [5], Ruzsa [6]), Jin–Milojević–Tomon–Zhang [7] achieved polynomial growth $\lambda(n) \ge n^{1/10 - o(1)}$, Bedert [8] and Shankar [9] reached $\lambda(n) \gg n^{1/5}$, and Shankar [10] subsequently obtained a quarter-power lower bound.
- **Exact small-$n$ values and finite upper bounds:** Mercer [11] studied exact small-cardinality optima; on `r/chowla_cosine`, `chowla_cosine_1` [12] gave exact finite dip brackets at $n = 32$ ($\le 0.6038573\sqrt{32}$) and $n = 64$ ($\le 0.6575473\sqrt{64}$), `chowla_cosine_2` [13] improved and dual-certified $n = 32, 64, 128, 256$ ($\le 0.5796593, 0.5956902, 0.6216899, 0.6500736\sqrt{n}$), and `chowla_cosine_3`–`5` [14–16] established unrestricted exact values and Lean 4 formalizations for $\lambda(6), \lambda(7), \lambda(8)$.
- **Asymptotic half-constant upper bound:** Bu, Khan, Yi, Barreto, Jha, Chandupatla, and Nagpal [17] (`arXiv:2610.17160v4`, Dec. 2026; earlier `v1`, Oct. 2026) proved $\lambda(n) \le \frac{1}{2}\sqrt{n} + O(n^{1/4}\sqrt{\log n})$ via a two-sided Sidon square identity on Singer difference sets [18], reporting uncertified FFT + golden-section numerical values up to $n = 25{,}440$ ($D/\sqrt{n} \approx 0.635$, $\max A = 1{,}753{,}844$; Table 1 in both `v1` and `v4` of [17]). Their Section 8 proved $L^4$ and multiplicity obstructions for *method bounds* obtained by discarding a disjoint correction $h$, while explicitly noting in Remark 8.5 (retained verbatim in `v4`) that they did **not** prove whether the diagonal correction $g$ could actually cancel at the zeros of $\rho$ to lower the true minimum below $k/2$.

*Scope note:* This paper establishes rigorous finite-instance upper bounds up to $n = 409{,}271$ (Theorem 1) and a Lean 4.35–verified algebraic obstruction (Theorem 2 & Corollaries 2a–2b) whose prose transfer steps (Proposition 1 and Corollary 2c) imply that unweighted two-sided Sidon constructions with $M_{\mathrm{rms}} = o(m k^{5/2})$ cannot asymptotically beat $0.5\sqrt{n}$. It does **not** resolve whether $\liminf_{n\to\infty}\lambda(n)/\sqrt{n} = 0$ over general (non-Sidon) sets $A \subset \mathbb{Z}_{>0}$, nor does it exclude superquadratic unweighted Sidon families with $M_{\mathrm{rms}} \gtrsim m k^{5/2}$.

---

## 2. Main Results

### 2.1 Theorem 1: Two-Regime Certified Upper-Bound Curve ($n = 32$ to $409{,}271$)

**Theorem 1 (Certified upper bounds across 14 scales).** *There exist 14 explicit primitive ($\gcd(A) = 1$) finite sets $A \subset \mathbb{Z}_{>0}$—three dense sets ($n = 32, 64, 128$, recorded in `dense_champions_v2.json`, dual-certified by pure 40-decimal-digit `mpmath.iv` and zero-`libm` C++20 `fenv`) and eleven multiplier-packed prime Singer two-sided Sidon sets ($n = 558$ to $409{,}271$, recorded via $(k, q, m=3, S, \sigma)$ in `sidon_all_champions_master.jsonl`, certified over all of $[0, \pi]$ by our pure-integer zero-float 256-bit fixed-point certifier `verify_chowla_sidon_A_q128.cpp`)—whose global continuous dips $D(A) = -\min_{x \in \mathbb{R}} f_A(x)$ satisfy the following strictly outward-rounded brackets and upper bounds:*

| Regime | Size $n$ | Parameters | $n_+$ | $\max A$ | Outward-Rounded Certified Bracket for $D(A)$ | Certified Upper Bound on $\lambda(n)/\sqrt{n}$ | Excess $\frac{D_{\mathrm{hi}} - k/2}{\sqrt{k}}$ | Certification Route & Benchmark Comparison (cross-$n$ where noted) |
| :--- | ---: | :--- | ---: | ---: | :--- | :--- | ---: | :--- |
| Dense | **$32$** | 2-swap | — | $46$ | $[3.260786700,\; 3.260786801]$ | $\le \mathbf{0.5764312}$ | — | Dual (`mpmath.iv` + zero-`libm` C++); same-$n$ ratio $-0.0032281$ ($-0.56\%$) vs. [13] |
| Dense | **$64$** | 2-swap | — | $98$ | $[4.664788749,\; 4.664788850]$ | $\le \mathbf{0.5830987}$ | — | Dual (`mpmath.iv` + zero-`libm` C++); same-$n$ ratio $-0.0125915$ ($-2.11\%$) vs. [13] |
| Dense | **$128$** | 2-swap | — | $195$ | $[7.026153609,\; 7.026153710]$ | $\le \mathbf{0.6210302}$ | — | Dual (`mpmath.iv` + zero-`libm` C++); same-$n$ ratio $-0.0006597$ ($-0.11\%$) vs. [13] |
| Sidon | **$558$** | $k{=}24, q{=}31$ | $6$ | $2{,}331$ | $[15.5749877,\; 15.5749888]$ | $\le \mathbf{0.6593419}$ | $+0.7297$ | Pure-integer `Q128` (+ FP cross-check); cross-$n$ vs. [17] $n{=}380$ ($0.805$) |
| Sidon | **$1{,}008$** | $k{=}32, q{=}41$ | $16$ | $3{,}784$ | $[20.3151211,\; 20.3151222]$ | $\le \mathbf{0.6398663}$ | $+0.7628$ | Pure-integer `Q128` (+ FP cross-check); cross-$n$ vs. [17] $n{=}1{,}560$ ($0.725$) |
| Sidon | **$4{,}065$** | $k{=}64, q{=}71$ | $33$ | $13{,}522$ | $[39.3028305,\; 39.3028316]$ | $\le \mathbf{0.6164440}$ | $+0.9129$ | Pure-integer `Q128` (+ FP cross-check); lower ratio than [17] $n{=}25{,}440$ at $130\times$ smaller span |
| Sidon | **$14{,}332$** | $k{=}120, q{=}131$ | $52$ | $47{,}683$ | $[70.9778806,\; 70.9778817]$ | $\le \mathbf{0.5928839}$ | $+1.0021$ | Pure-integer `Q128` (+ FP cross-check); cross-$n$ (matched $k{=}120$): $-0.0621$ vs. [17] $n{=}14{,}280$ ($0.655$), $21.5\times$ smaller span |
| Sidon | **$25{,}512$** | $k{=}160, q{=}167$ | $72$ | $78{,}156$ | $[93.1587498,\; 93.1587509]$ | $\le \mathbf{0.5832456}$ | $+1.0403$ | Pure-integer `Q128` (+ FP cross-check); cross-$n$ (matched $k{=}160$): $-0.0518$ vs. [17] $n{=}25{,}440$ ($0.635$), $22.4\times$ smaller span |
| Sidon | **$50{,}073$** | $k{=}224, q{=}229$ | $121$ | $148{,}693$ | $[128.8806546,\; 128.8806557]$ | $\le \mathbf{0.5759516}$ | $+1.1279$ | Pure-integer `Q128` (+ FP cross-check); **crosses below $n{=}32$ dense record ($0.5764312$)** |
| Sidon | **$65{,}400$** | $k{=}256, q{=}263$ | $120$ | $197{,}053$ | $[146.6059427,\; 146.6059438]$ | $\le \mathbf{0.5732747}$ | $+1.1629$ | Pure-integer `Q128` (+ FP cross-check); monotonic descent, $M_{\mathrm{rms}}/(m k^2) = 0.2925$ |
| Sidon | **$102{,}223$** | $k{=}320, q{=}331$ | $143$ | $316{,}729$ | $[181.7465709,\; 181.7465720]$ | $\le \mathbf{0.5684496}$ | $+1.2157$ | Pure-integer `Q128` (+ FP cross-check); breaks $0.57\sqrt{n}$, $5.5\times$ smaller span than [17] $n{=}25{,}440$ |
| Sidon | **$159{,}794$** | $k{=}400, q{=}409$ | $194$ | $486{,}240$ | $[224.5496357,\; 224.5496368]$ | $\le \mathbf{0.5617359}$ | $+1.2275$ | Pure-integer `Q128` (+ FP cross-check); breaks $0.565\sqrt{n}$ |
| Sidon | **$249{,}750$** | $k{=}500, q{=}509$ | $250$ | $754{,}633$ | $[278.0342203,\; 278.0342214]$ | $\le \mathbf{0.5563467}$ | $+1.2537$ | Pure-integer `Q128` (+ FP cross-check); breaks $0.56\sqrt{n}$, $2.3\times$ smaller span than [17] $n{=}25{,}440$ |
| Sidon | **$409{,}271$** | $k{=}640, q{=}643$ | $311$ | $1{,}209{,}559$ | $[353.5021800,\; 353.5021811]$ | $\le \mathbf{0.5525692}$ | $+1.3243$ | Pure-integer `Q128` (+ FP cross-check); **cross-$n$ vs. [17] $n{=}25{,}440$: $16.1\times$ larger $n$, $1.45\times$ smaller span, ratio $-0.0824$ lower** |

Here $n_+ = |\{j : \sigma_j = +1\}|$ satisfies $n = k(k - 1) + n_+$ on all eleven Sidon rows (whereas [17] fixes $\sigma \equiv -1$, yielding $n = k(k-1)$; all comparisons against [17] therefore compare normalized ratios $D/\sqrt{n}$ across different or nearby cardinalities rather than identical $n$). Note the sharp **two-regime crossover**: dense Fejér-like sets (`max A / n ≈ 1.44–1.53`, normalized additive energy $E(A)/n^3 \approx 0.51\text{–}0.54$) dominate small $n$ but drift gently upward with $n$ ($0.5764 \to 0.5831 \to 0.6210 \to 0.6501$ at $n = 256$ [13]), whereas multiplier-packed two-sided Sidon sets start higher ($0.6593$ at $n = 558$) and descend monotonically past the $n = 32$ record at $n = 50{,}073$, reaching $0.5525692\sqrt{n}$ at $n = 409{,}271$ while approaching the $0.50\sqrt{n}$ floor (with normalized excess $(D_{\mathrm{hi}} - k/2)/\sqrt{k}$ growing slowly from $+0.73$ to $+1.32$, consistent with the $O(n^{-1/4}\sqrt{\log n})$ scaling of [17]). Full per-row box counts, runtimes, and secondary cross-check endpoints (agreeing to $\le 10^{-7}$ across all 11 Sidon rows) are archived in `supplement/README.md`.

### 2.2 Theorem 2: Lean 4.35 Sub-$5/2$ RMS-Diameter Obstruction

Let $k, m \in \mathbb{Z}_{\ge 1}$, let $S : \mathrm{Fin}\,k \to \mathbb{Z}$ be an injective Sidon set (meaning $|S(i_1) - S(j_1)| = |S(i_2) - S(j_2)|$ for $i_1 < j_1$ and $i_2 < j_2$ implies $i_1 = i_2$ and $j_1 = j_2$) with pairwise distinct odd integers $|2 m S(j) + 1|$, and let $\sigma : \mathrm{Fin}\,k \to \{-1, +1\}$ be any diagonal sign vector. Set $\alpha_j = m S(j) + \frac{1}{2}$, and define

$$\rho(x) = \sum_{j=1}^k \cos(\alpha_j x), \qquad g_\sigma(x) = \sum_{j=1}^k \sigma_j \cos(2\alpha_j x), \qquad F(x) = \rho(x)^2 - \frac{k}{2} + \frac{1}{2} g_\sigma(x),$$

together with the origin-centered root-mean-square frequency scale

$$M_{\mathrm{rms}} = \sqrt{\frac{1}{k}\sum_{j=1}^k \alpha_j^2}.$$

**Proposition 1 (Generalized two-sided Sidon cosine identity and $m = 3$ automatic disjointness).**
- **(a) General identity ($m \ge 1$):** *Suppose all $k(k-1)$ pairwise sum/difference frequencies $\{m|S(i) - S(j)|,\; |m(S(i) + S(j)) + 1| : 1 \le i < j \le k\}$ and all $k$ diagonal frequencies $\{|2 m S(i) + 1| : 1 \le i \le k\}$ are strictly positive and pairwise distinct. Define*

$$A(S, \sigma) = \bigl\{m|S(i) - S(j)|,\; |m(S(i) + S(j)) + 1| : i < j\bigr\} \;\cup\; \bigl\{|2 m S(i) + 1| : \sigma_i = +1\bigr\}.$$

  *Then $A(S, \sigma) \subset \mathbb{Z}_{>0}$ has exact cardinality $n = k(k-1) + |\{j : \sigma_j = +1\}| \in [k(k-1), k^2]$, and for every $x \in \mathbb{R}$,*

$$f_{A(S,\sigma)}(x) = \sum_{a \in A(S,\sigma)} \cos(a x) = \rho(x)^2 - \frac{k}{2} + \frac{1}{2} g_\sigma(x) = F(x).$$

- **(b) Automatic disjointness for $m = 3$:** *If $m = 3$ and $S : \mathrm{Fin}\,k \to \mathbb{Z}$ is any injective integer-valued Sidon set, then all $k^2$ frequencies $\{3|S(i) - S(j)| : i < j\} \cup \{|3(S(i) + S(j)) + 1| : i \le j\}$ are automatically strictly positive and pairwise distinct; in particular, part (a) holds unconditionally for every $\sigma \in \{-1, +1\}^k$.*

*Proof.* For **(a)**, expanding $\rho(x)^2 = \sum_i \cos^2(\alpha_i x) + 2\sum_{i < j} \cos(\alpha_i x)\cos(\alpha_j x)$ via $2\cos u \cos v = \cos(u-v) + \cos(u+v)$ and $\cos^2 u = \frac{1}{2} + \frac{1}{2}\cos(2u)$ gives

$$\rho(x)^2 - \frac{k}{2} + \frac{1}{2} g_\sigma(x) = \sum_{i < j} \Bigl(\cos\bigl(m|S(i) - S(j)| x\bigr) + \cos\bigl(|m(S(i)+S(j))+1| x\bigr)\Bigr) + \sum_{i=1}^k \frac{1 + \sigma_i}{2}\cos\bigl(|2 m S(i) + 1| x\bigr).$$

Since $(1 + \sigma_i)/2 \in \{0, 1\}$ equals $1$ iff $\sigma_i = +1$, pairwise positivity and disjointness of all $k^2$ frequencies identifies this sum verbatim with $f_{A(S,\sigma)}(x)$ of size $n = k(k-1) + |\{j : \sigma_j = +1\}|$.

For **(b)**, let $m = 3$ and $S : \mathrm{Fin}\,k \to \mathbb{Z}$ be injective and Sidon. Because $S$ is injective, every difference $3|S(i) - S(j)|$ ($i < j$) is strictly positive, and because $3s + 1 \not\equiv 0 \pmod 3$ for every $s \in \mathbb{Z}$, no sum frequency $|3(S(i) + S(j)) + 1|$ ($i \le j$) vanishes. Partition the $k^2$ frequency expressions by their residue modulo $3$:
1. Differences $3|S(i) - S(j)| > 0$ ($i < j$) are $\equiv 0 \pmod 3$;
2. Positive sums $3(S(i) + S(j)) + 1 > 0$ ($i \le j$) are $\equiv 1 \pmod 3$;
3. Negated sums $-(3(S(i) + S(j)) + 1) = -3(S(i) + S(j)) - 1 > 0$ ($i \le j$) are $\equiv 2 \pmod 3$.

Hence the three classes are pairwise disjoint. Within class (1), the Sidon hypothesis makes $(i, j) \mapsto 3|S(i) - S(j)|$ injective on $\{i < j\}$, yielding $\binom{k}{2}$ distinct frequencies. Within classes (2) and (3) jointly, if $|3(S(i)+S(j))+1| = |3(S(a)+S(b))+1|$ with $i \le j$ and $a \le b$, the two sides must share the same residue mod $3$ and therefore the same sign, yielding $S(i) + S(j) = S(a) + S(b)$, i.e., $S(i) - S(a) = S(b) - S(j)$. If $i = a$ (resp. $j = b$), then $S(j) = S(b)$ (resp. $S(i) = S(a)$) and injectivity of $S$ gives $(i, j) = (a, b)$; otherwise $i \ne a$ and $j \ne b$, so $|S(i) - S(a)| = |S(b) - S(j)|$ between two $2$-element subsets forces $\{i, a\} = \{j, b\}$ by the Sidon property, which is impossible since ($i = j$ and $a = b$) gives $2S(i) = 2S(a) \implies i = a$ while ($i = b$ and $a = j$) gives $i \le j = a \le b = i \implies i = a$. Thus classes (2)–(3) contribute $\binom{k+1}{2}$ distinct frequencies, giving $\binom{k}{2} + \binom{k+1}{2} = k^2$ strictly positive pairwise distinct frequencies in total. $\square$

**Theorem 2 (Sub-$5/2$ RMS-Diameter Obstruction — Lean 4.35 `sidon_sub52_rms_obstruction`).** *Under the hypotheses above on $(k, m, S, \sigma)$ with $k, m \ge 1$, suppose that for some $\delta > 0$ satisfying $k \ge \max(2/\delta^2,\; 96/\delta)$ one has $F(x) \ge -(\frac{1}{2} - \delta)k$ for every $x \in \mathbb{R}$. Then*

$$M_{\mathrm{rms}} > \frac{1}{262{,}144}\, m\, \delta^{9/2}\, k^{5/2}.$$

**Corollary 2a (Quantitative Quadratic-Diameter Floor — Lean 4.35 `sidon_quadratic_diameter_floor`).** *Under the stronger quadratic-diameter hypothesis $M_{\mathrm{rms}} \le B m k^2$ for some fixed $B > 0$ and $k \ge 1$ (covering all standard bounded/centered Singer, Bose–Chowla, and Ruzsa Sidon representatives; note that $M_{\mathrm{rms}} \le B m k^2$ implies $M_{\mathrm{rms}} = o(m k^{5/2})$, not conversely), let $C_B = \max\!\bigl(96,\; (262{,}144 B)^{2/9}\bigr)$. Then there exists $x \in \mathbb{R}$ such that*

$$F(x) < -\Bigl(\frac{k}{2} - C_B\, k^{8/9}\Bigr), \qquad\text{i.e.,}\qquad -\inf_{x \in \mathbb{R}} F(x) > \frac{k}{2} - C_B\, k^{8/9}.$$

**Corollary 2b (Quantitative Normalized $D/\sqrt{n}$ Floor — Lean 4.35 `sidon_quadratic_diameter_normalized`).** *Under the same quadratic-diameter hypothesis $M_{\mathrm{rms}} \le B m k^2$ as Corollary 2a, for every integer $n$ satisfying $1 \le n \le k^2$ and $C_B k^{-1/9} \le 1/2$, there exists $x \in \mathbb{R}$ such that*

$$\frac{-F(x)}{\sqrt{n}} > \frac{1}{2} - C_B\, k^{-1/9}.$$

**Corollary 2c (Asymptotic Sub-$5/2$ Floor — deduced in prose directly from Theorem 2).** *Along any sequence of unweighted two-sided Sidon sets $A_r = A(S_r, \sigma_r)$ with $k_r \to \infty$, $m_r \ge 1$, satisfying Proposition 1 and the strictly weaker asymptotic condition $M_{\mathrm{rms}}(S_r, m_r) / (m_r k_r^{5/2}) \to 0$ (without assuming $M_{\mathrm{rms}} \le B m k^2$ or obtaining the $O_B(k^{-1/9})$ rate of Corollary 2b), one has*

$$\liminf_{r \to \infty} \frac{D(A_r)}{\sqrt{|A_r|}} \ge \frac{1}{2}.$$

*Proof of Corollary 2c.* Fix any $\delta \in (0, 1/2)$. Because $k_r \to \infty$ and $M_{\mathrm{rms}}(S_r, m_r)/(m_r k_r^{5/2}) \to 0$, for all sufficiently large $r$ we simultaneously have $k_r \ge \max(2/\delta^2, 96/\delta)$ and $M_{\mathrm{rms}}(S_r, m_r) \le 2^{-18} m_r \delta^{9/2} k_r^{5/2}$. By the contrapositive of Theorem 2, there exists $x_r \in \mathbb{R}$ with $F_r(x_r) < -(1/2 - \delta)k_r$. Since $f_{A_r} = F_r$ and $1 \le |A_r| \le k_r^2$ by Proposition 1, it follows that $D(A_r)/\sqrt{|A_r|} \ge (-F_r(x_r))/\sqrt{|A_r|} \ge (-F_r(x_r))/k_r > 1/2 - \delta$. Letting $\delta \downarrow 0$ yields $\liminf_{r \to \infty} D(A_r)/\sqrt{|A_r|} \ge 1/2$. $\square$

*Formalization scope boundary:* `ChowlaSidonObstruction.lean` proves Theorem 2 and Corollaries 2a–2b directly on the algebraic cosine polynomial $F(x) = \rho(x)^2 - k/2 + g_\sigma(x)/2$ using only standard axioms `[propext, Classical.choice, Quot.sound]`. Two transfer steps remain in prose outside Lean: (i) Proposition 1, identifying $F(x)$ with an unweighted cosine sum $f_A(x)$ of size $n = |A| \le k^2$ (and additionally verified mechanically for every Sidon witness in Theorem 1 by exact integer frequency-collision accounting in Verifier A-Q128), and (ii) Corollary 2c, deducing the general $M_{\mathrm{rms}} = o(m k^{5/2})$ asymptotic $\liminf$ from Theorem 2. Moreover, Theorem 2 constrains the origin-centered RMS scale $M_{\mathrm{rms}}$ rather than literal translation-invariant diameter $\max S - \min S$ (for large shifts $S \mapsto S + C$, see Section 6).

---

## 3. Search Methodology Across Both Regimes

### 3.1 Dense Regime ($n = 32, 64, 128$): Adaptive Continuous-Well 2-Swap Search
Our dense search (`chowla_sidon_search.cpp --polish-incumbent`) upgrades the tied-well 2-swap heuristic of [13] by interleaving radix-2 FFT evaluation ($G \ge 8\max A$) with continuous golden-section refinement of the deepest troughs and tracking an adaptive active set of the deepest separated continuous wells. This found three improved primitive witnesses (`dense_champions_v2.json`), including dropping $n = 64$ by $-0.1007$ ($-2.11\%$) from $4.76552$ to $4.66479$ ($\le 0.5830987\sqrt{64}$). Exact integer invariants (where additive energy $E(A) = \#\{(a,b,c,d) \in A^4 : a + b = c + d\}$ is the ordered quadruple count and $T_3(A) = \#\{(a,b) \in A^2 : a + b \in A\}$):

| Size $n$ | $\max A$ | $\max A / n$ | $\gcd(A)$ | $\sum_{a \in A} a$ | $M_2 = \sum a^2$ | Additive Energy $E(A)$ | $E(A)/n^3$ | $T_3(A)$ | $f_A(\pi)$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $32$ | $46$ | $1.438$ | $1$ | $583$ | $15{,}109$ | $17{,}568$ | $0.5361$ | $444$ | $-2$ |
| $64$ | $98$ | $1.531$ | $1$ | $2{,}430$ | $132{,}626$ | $132{,}600$ | $0.5058$ | $1{,}719$ | $+4$ |
| $128$ | $195$ | $1.523$ | $1$ | $9{,}494$ | $1{,}020{,}214$ | $1{,}068{,}268$ | $0.5094$ | $6{,}996$ | $-4$ |

Explicit witness $A_{32}$: $\{1,\dots,19, 21,\dots,25, 27, 28, 29, 32, 37, 39, 40, 46\}$; $A_{64}$ and $A_{128}$ are recorded verbatim in `dense_champions_v2.json`.

### 3.2 Large-$n$ Sidon Regime ($n = 558$ to $409{,}271$): Multiplier-Packed Ultra-Tight Prime Singer Sets + Diagonal Sign Optimization + `snorm16` CUDA
Three concrete algorithmic mechanisms drove our cross-$n$ normalized-ratio reductions of $0.052$–$0.082$ and $21\times$–$22\times$ matched-$k$ span reductions relative to Table 1 of [17]:

1. **Multiplier-Packed Ultra-Tight Prime Singer Windows ($m = 3$):** Whereas [17] uses a prime $q \approx 5k$ ($q = 809$ for $k = 160$, $v = q^2+q+1 = 655{,}291$, $\max A = 1{,}753{,}844$) with probabilistic tent thinning and $\sigma \equiv -1$, we choose a small admissible prime $q$ accommodating the padded window $k + h_{\mathrm{pad}} \le q + 1$ (e.g., $q = 167$ for $k = 160$, $q = 643$ for $k = 640$), construct a Singer difference set $D \subset \mathbb{Z}/v\mathbb{Z}$ of size $q + 1$, scan coprime multipliers $a \in \{1, \dots, 400\}$ ($\gcd(a, v) = 1$) for the shortest cyclic arc in $a D \bmod v$ containing $k + h_{\mathrm{pad}}$ elements (since multiplication by $a \in (\mathbb{Z}/v\mathbb{Z})^\times$ preserves the perfect-difference property), and center the window symmetrically around $0$. This shrinks $\max A$ by over $22\times$ at matched $k$ (e.g., $78{,}156$ vs. $1{,}753{,}844$ at $k = 160$), reducing the logarithmic peak factor $\sqrt{\log(\max A)}$ and shrinking the continuous-certification box count roughly proportionally to $\max A$. (Testing $m = 2$ even-odd separation failed at tight $q/k$ due to birthday-paradox sign-flip collisions $s_i + s_j + s_a + s_b = -1$, whereas $m = 3$ guarantees automatic pairwise disjointness of all $k^2$ frequencies by Proposition 1(b).)
2. **Direct $O(k)$ Joint Optimization of $(S, \sigma)$:** Using Proposition 1, we evaluate $F(x)$ directly in $O(k)$ per grid point instead of $O(k^2)$ over $A$, jointly optimizing the subset $S \subset W$ ($|S| = k$) and the diagonal sign vector $\sigma \in \{-1, +1\}^k$. Flipping $\sigma_j : -1 \to +1$ adds one frequency $|2 m S(j) + 1|$ to $A$ (increasing $\sqrt{n}$ slightly) while flipping the sign of $\cos(2\alpha_j x)$ to lift deep local troughs where $\rho(x) \approx 0$. Across all eleven Sidon witnesses, the positive-sign fraction spans $n_+/k \in [0.2500, 0.5402]$ (and $n_+/k \in [0.4333, 0.5402]$ for $k \ge 120$, peaking at $121/224 \approx 0.5402$ rather than being bounded above by $1/2$).
3. **`snorm16` Counterexample-Guided Safe-Pruning CUDA Engine (`chowla_sidon_cuda.cu`):** For $k = 120 \dots 640$ on an RTX 4070 Ti (`12 GB` VRAM, `sm_89`), storing precomputed $\cos(\alpha_j x_g)$ tables in compact signed 16-bit fixed-point (`snorm16`, `int16_t` scaled by $32{,}767$) halves VRAM and memory bandwidth relative to FP32, enabling $5.78\times$–$6.00\times$ full-grid oversampling up to $k = 640$ ($G = 7.0 \times 10^6$ grid points). Candidate moves are first screened in $O(1)$ per active point against a dynamic counterexample set of the deepest current troughs, and only survivors trigger a full-grid CUDA check; `best_global`-anchored iterated local search is followed by a `16×` oversampled FP64 GPU sweep (`--refine-xstar`) + golden-section polish to locate the true continuous minimizer $x^*$.

---

## 4. Full-Period Continuous Certification Architecture

Because a sampled FFT grid can easily miss narrow off-grid troughs (indeed, during development our continuous certifier caught off-grid dips of $+0.275$ at $k = 320$ and $+1.26$ at $k = 400$ from an earlier $4.31\times$ FP32 grid before `snorm16` + `16×` FP64 refinement fixed them), every witness in Theorem 1 is certified uniformly over all of $[0, \pi]$ (hence all of $\mathbb{R}$ by evenness and $2\pi$-periodicity). We distinguish explicitly between the two validated certification routes and our secondary Sidon numerical cross-check.

### 4.1 Dense Regime ($n = 32, 64, 128$): Dual Validated Certification
Every dense witness is certified by **two zero-shared-code validated interval-arithmetic verifiers**:
- **Verifier A (`verify_chowla_A_mpmath_iv.py`):** 100% pure 40-decimal-digit `mpmath.iv` (`mp.iv.dps = 40`, executed with `python3 -O`) outward-rounded branch-and-bound on $[0, \mathrm{hi}(\pi)]$ using $f_A(x) \ge f_A(m) - |f_A'(m)|r - \frac{1}{2}M_2 r^2$ and exact directed decimal formatting (`mp.floor`/`mp.ceil`).
- **Verifier B (`verify_chowla_B_cpp.cpp`):** Genuine zero-`libm` C++20 IEEE-754 hardware directed rounding (`-frounding-math -fno-fast-math -ffp-contract=off`, `std::fesetround`), evaluating $\cos/\sin$ via exact argument reduction + 10-term Taylor polynomials with Lagrange remainder and combining 2nd- and 3rd-order Taylor lower bounds, plus `--neg-control` rejection (`exit code 7`).

Both verifiers agree to $\le 10^{-9}$ across all three dense brackets and yield identical directed upper bounds in Theorem 1 (detailed per-row box counts and runtimes in `supplement/README.md`).

### 4.2 Large-$n$ Sidon Regime ($n = 558$ to $409{,}271$): Pure-Integer `Q128` $O(k)$ Proof Kernel + Secondary FP Cross-Check
Evaluating $f_A(x)$ directly takes $O(k^2)$ operations per box, which is prohibitive at $n = 409{,}271$ ($\sim 7.9 \times 10^6$ boxes). Instead, our primary validated certifier **`verify_chowla_sidon_A_q128.cpp`** executes three self-contained pure-integer layers (zero floating-point operations, zero `fenv`, and zero `libm` calls anywhere in the proof kernel):

0. **Startup Self-Proof of Constants (`Q128 = 2^{-128}`, ~38.5 decimal digits):** Verifies $k!\cdot\mathrm{inv\_fact\_lo}[k] \le 2^{128} \le k!\cdot\mathrm{inv\_fact\_hi}[k]$ for $k = 0 \dots 33$, proves the Lagrange Taylor remainder bounds on $[-1, 1]$ for degree-32 cosine ($|R_{\cos}| \le 1/34! < 2\cdot 2^{-128}$) and degree-33 sine ($|R_{\sin}| \le 1/35! < 2^{-128}$), and proves $\pi_{\mathrm{qtr,lo}} < \pi/4 < \pi_{\mathrm{qtr,hi}}$ directly by verifying a sign change $\cos(\pi_{\mathrm{qtr,lo}}) > \sin(\pi_{\mathrm{qtr,lo}})$ and $\cos(\pi_{\mathrm{qtr,hi}}) < \sin(\pi_{\mathrm{qtr,hi}})$ with those outward-rounded degree-32/33 Taylor enclosures (since $\cos x - \sin x$ is strictly decreasing on $[0, 1]$ with unique root $\pi/4$), deriving $\pi/2 = 2\pi_{\mathrm{qtr}}$ and $\pi = 4\pi_{\mathrm{qtr}}$ internally.
1. **Exact 128-Bit Integer Coefficient Accounting:** Reconstructs the exact signed cosine-coefficient vector of $2\bigl(\rho(x)^2 - \frac{k}{2} + \frac{1}{2}g_\sigma(x)\bigr)$ in `__int128` over frequencies $a \in [0, \max A]$ (checking $c_0 = 0$, every nonzero coefficient $c_a = +2$—equivalently $+1$ in $F(x)$—zero frequency collisions, exact cardinality $n$, and $\gcd(A) = 1$), proving $f_A(x) \equiv F(x)$ identically before any interval evaluation begins.
2. **Full-Period $O(k)$ Interval Branch-and-Bound with Local Curvature Bounds:** On each subinterval $[a, b] \subset [0, \pi_{\mathrm{hi}}]$ with midpoint $m$ and radius $r$, computes $O(k)$ pure-integer `Q128` enclosures $[\rho], [\rho'], [\rho''], [g_\sigma'']$ over $[a, b]$ and encloses the exact second derivative via

$$F''([a, b]) \subseteq 2\bigl([\rho']^2 + [\rho][\rho'']\bigr) + \frac{1}{2}[g_\sigma''], \qquad \min_{x \in [a,b]} F(x) \ge F(m) - |F'(m)| r - \frac{1}{2}\max\bigl(0, -\inf F''([a, b])\bigr) r^2,$$

together with exact contiguous shard-receipt partition checks and directed outward decimal formatting (`format_nonneg_dec` / `ratio_upper_7dec`), rejecting all 5/5 built-in adversarial negative controls (documented in `supplement/README.md`).

**Secondary Numerical Cross-Check (`verify_chowla_sidon_B.cpp` — not a validated proof):** The supplement also includes an independent C++20 program (`verify_chowla_sidon_B.cpp`) that checks exact `__int128` coefficient accounting and runs hardware `fenv` branch-and-bound using `libm`'s `std::cos`/`std::sin` padded by 32 representable steps. Because C++ and IEEE-754 directed rounding do not provide a validated error bound for `std::cos`/`std::sin` across all arguments, **`verify_chowla_sidon_B.cpp` is strictly a secondary floating-point numerical cross-check and is NOT claimed as a second rigorous certificate**; all eleven Sidon upper bounds in Theorem 1 rest solely on the self-contained pure-integer `Q128` certifier (`verify_chowla_sidon_A_q128.cpp`). Across all 11 Sidon rows, the secondary floating-point cross-check agrees with `Q128` to $\le 10^{-7}$ on every bracket endpoint (full box counts, timings, and cross-check logs in `supplement/README.md`).

---

## 5. Proof of Theorem 2 and Lean 4.35 Formalization Architecture

We outline the complete 8-step analytic proof of Theorem 2, which is formalized end-to-end without `sorry` in `ChowlaSidonObstruction.lean` (`2,099` lines). Let $\mu(f) = \frac{1}{4\pi}\int_0^{4\pi} f(x)\,dx$ denote normalized Lebesgue integration over a full $4\pi$-period of the half-integer frequencies $\alpha_j = m S(j) + \frac{1}{2}$, and normalize $r(x) = \rho(x)/\sqrt{k}$.

1. **Exact $4\pi$-Period Parseval Identities:** Because the odd integers $|2 m S(j) + 1|$ are pairwise distinct, the cosines $\cos(\alpha_j x)$, sines $\sin(\alpha_j x)$, and doubled cosines $\cos(2\alpha_j x)$ are orthogonal on $[0, 4\pi]$, giving

$$\mu(r^2) = \frac{1}{2}, \qquad \mu((r')^2) = \frac{M_{\mathrm{rms}}^2}{2}, \qquad \mu(g_\sigma^2) = \frac{k}{2}.$$

2. **Small-Ball Measure Collapse:** Set $\eta = \sqrt{\delta/2}$ and $E = \{x \in [0, 4\pi] : |r(x)| \le \eta\}$. Whenever $x \in E$, we have $\rho(x)^2 = k r(x)^2 \le (\delta/2) k$, so the hypothesis $F(x) \ge -(\frac{1}{2} - \delta)k$ forces $g_\sigma(x) \ge \delta k$. By Markov's inequality and $\mu(g_\sigma^2) = k/2$,

$$\mu(E) \le \frac{\mu(g_\sigma^2)}{(\delta k)^2} = \frac{1}{2\delta^2 k} \le \frac{1}{4} \qquad (\text{since } k \ge 2/\delta^2).$$

3. **$C^1$ Cubic Hermite Clipped Sign & Total Variation Bound:** To keep all calculus elementary (ordinary `HasDerivAt` and `intervalIntegral` with zero `a.e.` Rademacher machinery), define the $C^1$ clipped sign

$$\psi_\eta(t) = \begin{cases} -1 & t \le -\eta, \\ \frac{3}{2}(t/\eta) - \frac{1}{2}(t/\eta)^3 & |t| < \eta, \\ +1 & t \ge \eta, \end{cases} \qquad u(x) = \psi_\eta(r(x)).$$

Then $|\psi_\eta(t)| \le 1$, $t\psi_\eta(t) \ge 0$ everywhere, $t\psi_\eta(t) \ge \eta$ for $|t| > \eta$, and $0 \le \psi_\eta'(t) \le \frac{3}{2\eta}\mathbf{1}_{|t| \le \eta}$. By Cauchy–Schwarz,

$$V := \mu(|u'|) \le \frac{3}{2\eta}\,\mu(\mathbf{1}_E |r'|) \le \frac{3}{2\eta}\sqrt{\mu(E)}\sqrt{\mu((r')^2)} \le \frac{3 M_{\mathrm{rms}}}{2\sqrt{2}\,\delta^{3/2}\sqrt{k}}.$$

4. **Triangular-Kernel Mollification:** For $h > 0$, let $K_h(t) = \frac{1}{h}(1 - |t|/h)$ on $[-h, h]$, which satisfies $\int_{-h}^h K_h = 1$, $\int_{-h}^h |t| K_h(t)\,dt = h/3$, and exact Fourier transform $\widehat{K}_h(\alpha) = \int_{-h}^h \cos(\alpha t) K_h(t)\,dt = \frac{2(1 - \cos(\alpha h))}{(\alpha h)^2} \in [0, \min(1, 4/(\alpha h)^2)]$. Setting $u_h = u * K_h$ and $r_h = r * K_h$, the fundamental theorem of calculus and Fubini's theorem give $\mu(|u(\cdot - t) - u|) \le |t| V$, hence $\mu(|u - u_h|) \le (h/3)V$; since $|u - u_h| \le 2$, we obtain $\mu((u - u_h)^2) \le (2h/3)V$.
5. **Inner-Product Lower Bound on $\|r_h\|_2^2$:** Note that $|\alpha_j| = |m S(j) + 1/2| \ge 1/2$ for every $j$, so $M_{\mathrm{rms}} \ge 1/2 > 0$. Choose $h = \frac{\sqrt{2}\,\delta^{5/2}\sqrt{k}}{4 M_{\mathrm{rms}}} > 0$, so that $\frac{h}{3} V \le \frac{\delta}{8}$. Then:
   - $\mu(r u) \ge \eta(1 - \mu(E)) \ge \frac{3}{4}\eta$,
   - $\mu(r(u - u_h)) \le \sqrt{\mu(r^2)}\sqrt{\mu((u - u_h)^2)} \le \sqrt{\frac{1}{2}\cdot\frac{2h}{3}V} \le \sqrt{\frac{\delta}{8}} = \frac{\eta}{2}$,
   - by symmetry of $K_h$ and $4\pi$-periodicity, $\mu(r_h u) = \mu(r u_h) = \mu(r u) - \mu(r(u - u_h)) \ge \frac{\eta}{4}$.
   Since $\mu(u^2) \le 1$, Cauchy–Schwarz yields

$$\frac{\eta}{4} \le \mu(r_h u) \le \sqrt{\mu(r_h^2)}\sqrt{\mu(u^2)} \le \sqrt{\mu(r_h^2)},$$

   and squaring gives $\mu(r_h^2) \ge (\eta/4)^2 = \delta/32$.
6. **Sidon Difference-Counting & Finite Dyadic Shell Upper Bound:** For any $L \ge 0$, let $T_L = \{j : |\alpha_j| \le L\}$ with $|T_L| = t$. The $\binom{t}{2}$ strictly ordered pairs in $T_L$ map injectively via $(i, j) \mapsto |S(i) - S(j)|$ into $\{1, \dots, \lfloor 2L/m \rfloor\}$, giving $t(t - 1) \le 4L/m$ and hence $|T_L| \le 1 + 2\sqrt{L/m}$. Partitioning all $k$ frequencies into $S_0 = \{|\alpha_j| \le 2/h\}$ and finite dyadic shells $\mathrm{Sh}_\ell = \{2^\ell/h < |\alpha_j| \le 2^{\ell+1}/h\}$ ($\ell = 1, \dots, N$ with $2^{N+1}/h \ge \max_j |\alpha_j|$, requiring zero infinite series) yields

$$\sum_{j=1}^k \widehat{K}_h(\alpha_j)^2 \le \left(1 + 2\sqrt{\frac{2}{m h}}\right) + \sum_{\ell=1}^N \left(1 + 2\sqrt{\frac{2^{\ell+1}}{m h}}\right)\cdot \frac{16}{16^\ell} < 3 + \frac{8}{\sqrt{m h}},$$

   since $1 + \sum_{\ell=1}^N 16^{1-\ell} < 1 + \frac{16}{15} = \frac{31}{15} < 3$ and $2\sqrt{2}\bigl(1 + \sum_{\ell=1}^N 16(\sqrt{2}/16)^\ell\bigr) < 2\sqrt{2}\bigl(1 + \frac{\sqrt{2}}{1 - \sqrt{2}/16}\bigr) < 7.22 < 8$.
7. **Closing the Inequality:** Combining $\delta/32 \le \mu(r_h^2) = \frac{1}{2k}\sum_j \widehat{K}_h(\alpha_j)^2 < \frac{3}{2k} + \frac{4}{k\sqrt{m h}}$ with $k \ge 96/\delta$ (so $\frac{3}{2k} \le \frac{\delta}{64}$) gives $\frac{\delta}{64} < \frac{4}{k\sqrt{m h}}$. Squaring and substituting $h = \frac{\sqrt{2}\,\delta^{5/2}\sqrt{k}}{4 M_{\mathrm{rms}}}$ gives

$$M_{\mathrm{rms}} > \frac{\sqrt{2}}{262{,}144}\, m\, \delta^{9/2}\, k^{5/2} > \frac{1}{262{,}144}\, m\, \delta^{9/2}\, k^{5/2}.$$

8. **Corollaries 2a–2b:** Under the stronger hypothesis $M_{\mathrm{rms}} \le B m k^2$, setting $\delta = C_B k^{-1/9}$ with $C_B = \max(96, (262{,}144 B)^{2/9})$ automatically satisfies both $k \ge 2/\delta^2$ and $k \ge 96/\delta$ for all $k \ge 1$ and contradicts Theorem 2, proving Corollary 2a; dividing by $\sqrt{n} \le k$ when $C_B k^{-1/9} \le 1/2$ proves Corollary 2b. (Corollary 2c follows directly from Theorem 2 by fixed-$\delta$ contraposition as shown in Section 2.2.) $\square$

**Lean 4.35 Verification Receipt:** Compiled cleanly via `lake env lean ChowlaSidonObstruction.lean` (`Lean v4.35.0`, Mathlib rev `56a00585`) in `13s` with exit code `0`, `0` warnings, `0` `sorry`, and `#print axioms` returning strictly `[propext, Classical.choice, Quot.sound]` on all three theorems (`sidon_sub52_rms_obstruction`, `sidon_quadratic_diameter_floor`, `sidon_quadratic_diameter_normalized`).

---

## 6. Exploratory Uncertified Diagnostics Beyond $M_{\mathrm{rms}} = o(m k^{5/2})$ and Small Finite $k$

Theorem 2 leaves two natural logical escapes for unweighted two-sided Sidon sets: (i) **small finite $k$** where the $C_B k^{8/9}$ remainder exceeds $k/2$, and (ii) **superquadratic / multiscale frequency supports** with $M_{\mathrm{rms}} \gtrsim m k^{5/2}$ (such as large shifts $S + C$, multiscale blocks $S_1 \cup L S_2$, cubic-growth Sidon sets, or lacunary sets $3^j$).

As an exploratory probe of whether simple finite instances in either regime exhibit $D(A) < k/2$ ($D/(k/2) < 1.0$), we ran `chowla_sidon_search --probe-superquad` across five families. **Methodological disclosure:** All numbers in this table are *uncertified floating-point numerical diagnostics* (`D_est` evaluated in 80-bit `long double` at the best sampled point $x^*$ and cross-checked against FP64, with maximum discrepancy `ld_diff` $\le 3.7 \times 10^{-9}$; not interval-certified). Rows marked `exh2^k` exhaustively minimize over all $2^k$ diagonal sign vectors $\sigma \in \{-1, +1\}^k$ for the sampled $S$; rows marked `heur8` use 8-restart steepest-descent sign optimization (not exhaustive over $2^k$).

| Family | Mode | $k$ | $n$ | $\max A$ | $M_{\mathrm{rms}}/(m k^{2.5})$ | $D_{\mathrm{est}}$ | `ld_diff` | $D_{\mathrm{est}}/(k/2)$ | $D_{\mathrm{est}}/\sqrt{n}$ |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| **E. Small-$k$ compact ($m{=}1$, best/30)** | `exh2^k` | $2$ | $3$ | $7$ | $0.48$ | $1.4215$ | `0.0e+00` | **$1.4215$** | $0.82071$ |
| **E. Small-$k$ compact ($m{=}1$, best/30)** | `exh2^k` | $3$ | $8$ | $23$ | $0.44$ | $2.1611$ | `4.4e-16` | **$1.4407$** | $0.76407$ |
| **E. Small-$k$ compact ($m{=}1$, best/30)** | `exh2^k` | $4$ | $15$ | $37$ | $0.38$ | $3.0000$ | `0.0e+00` | **$1.5000$** | $0.77460$ |
| **E. Small-$k$ compact ($m{=}1$, best/30)** | `exh2^k` | $6$ | $30$ | $85$ | $0.31$ | $3.8927$ | `0.0e+00` | **$1.2976$** | $0.71071$ |
| **E. Small-$k$ compact ($m{=}1$, best/30)** | `exh2^k` | $8$ | $60$ | $141$ | $0.24$ | $5.2939$ | `2.6e-14` | **$1.3235$** | $0.68344$ |
| **E. Small-$k$ compact ($m{=}1$, best/30)** | `exh2^k` | $10$ | $96$ | $215$ | $0.23$ | $6.9476$ | `2.7e-15` | **$1.3895$** | $0.70909$ |
| **A. Shifted Singer ($C{=}0$ baseline)** | `heur8` | $24$ | $565$ | $2{,}975$ | $0.10$ | $16.3144$ | `4.3e-14` | $1.3595$ | $0.68635$ |
| **A. Shifted Singer ($C{=}2{,}000$)** | `heur8` | $24$ | $553$ | $13{,}879$ | $0.67$ | $16.7348$ | `4.1e-12` | **$1.3946$** | $0.71164$ |
| **A. Shifted Singer ($C{=}20{,}000$)** | `heur8` | $24$ | $564$ | $121{,}879$ | $7.04$ | $17.2101$ | `3.3e-12` | **$1.4342$** | $0.72468$ |
| **A. Shifted Singer ($C{=}200{,}000$)** | `heur8` | $24$ | $553$ | $1{,}201{,}879$ | $70.83$ | $16.7766$ | `8.6e-10` | **$1.3981$** | $0.71341$ |
| **B. Two-Scale Block ($L{=}10^3$)** | `heur8` | $24$ | $565$ | $840{,}001$ | $21.46$ | $18.6064$ | `1.3e-10` | **$1.5505$** | $0.78278$ |
| **B. Two-Scale Block ($L{=}10^4$)** | `heur8` | $24$ | $568$ | $8{,}400{,}001$ | $214.65$ | $19.0754$ | `8.8e-11` | **$1.5896$** | $0.80039$ |
| **B. Two-Scale Block ($L{=}10^5$)** | `heur8` | $24$ | $569$ | $84{,}000{,}001$ | $2{,}146.49$ | $18.3277$ | `3.7e-09` | **$1.5273$** | $0.76834$ |
| **C. Cubic-Growth Random ($\sim k^3$)** | `heur8` | $24$ | $566$ | $38{,}455$ | $1.11$ | $17.6669$ | `9.1e-12` | **$1.4722$** | $0.74260$ |
| **C. Cubic-Growth Random ($\sim k^3$)** | `heur8` | $32$ | $1{,}006$ | $95{,}063$ | $1.63$ | $23.4168$ | `1.2e-11` | **$1.4635$** | $0.73829$ |
| **D. Lacunary $3^j$ ($m{=}3$)** | `exh2^k` | $10$ | $96$ | $118{,}099$ | $20.88$ | $9.0408$ | `6.7e-12` | **$1.8082$** | $0.92272$ |
| **D. Lacunary $3^j$ ($m{=}3$)** | `heur8` | $12$ | $141$ | $1{,}062{,}883$ | $108.73$ | $10.9697$ | `1.2e-11` | **$1.8283$** | $0.92381$ |
| **D. Lacunary $3^j$ ($m{=}3$)** | `heur8` | $16$ | $250$ | $86{,}093{,}443$ | $3{,}715.65$ | $13.8022$ | `1.2e-10` | **$1.7253$** | $0.87293$ |

Across these 18 exploratory finite configurations—the small-$k$ exhaustive scans (`1.2976`–`1.5000` times $k/2$ for $k \le 10$), the unshifted Singer baseline (`1.3595` times $k/2$), and the 11 shifted/multiscale/superquadratic probes (`1.3946`–`1.8283` times $k/2$, varying nonmonotonically with scale)—no tested instance dropped below $1.29\,(k/2)$. These bounded diagnostics are strictly exploratory and do not exclude superquadratic or other untested Sidon families with $M_{\mathrm{rms}} \gtrsim m k^{5/2}$, which remain formally open alongside non-Sidon constructions with controlled multiplicity cancellation.

---

## 7. Reproducibility and Supplement Manifest

All witnesses, certifiers, Lean 4.35 proofs, detailed per-row certification logs/timings/negative controls, and search/probe drivers are packaged in `supplement.zip` (SHA-256 checksums pinned in `SHA256SUMS`; exact build/reproduction commands and toolchain requirements in `README.md`):
- **Dense dual verification (~10s total):** `dense_champions_v2.json`, `verify_chowla_A_mpmath_iv.py`, `verify_chowla_B_cpp.cpp`.
- **Large-$n$ $O(k)$ pure-integer certification + secondary FP cross-check:** `sidon_all_champions_master.jsonl`, `verify_chowla_sidon_A_q128.cpp` (primary validated proof kernel), `verify_chowla_sidon_B.cpp` (secondary `libm`-padded floating-point numerical cross-check).
- **Lean 4.35 formal proof (~13s in a pre-built Mathlib workspace):** `ChowlaSidonObstruction.lean` (SHA-256 `49206c5e733c019739cbef7e0155295aeac4f2de005484f2951776b9693df76b`).
- **Search & diagnostic engines:** `chowla_sidon_search.cpp`, `chowla_sidon_cuda.cu`.

---

## References

[1] S. Chowla, *The Riemann zeta and allied functions*, Bull. Amer. Math. Soc. **58** (1952), 287–305.  
[2] S. Chowla, *Some applications of a method of A. Selberg*, J. Reine Angew. Math. **217** (1965), 128–132.  
[3] S. V. Konyagin, *On a problem of Littlewood*, Izv. Akad. Nauk SSSR Ser. Mat. **45** (1981), 243–265.  
[4] O. C. McGehee, L. Pigno, and B. Smith, *Hardy's inequality and the $L^1$ norm of exponential sums*, Ann. of Math. (2) **113** (1981), 613–618.  
[5] J. Bourgain, *Sur le minimum d'une somme de cosinus*, Acta Arith. **45** (1986), 381–389.  
[6] I. Z. Ruzsa, *Negative values of cosine sums*, Acta Arith. **111** (2004), 179–186.  
[7] Z. Jin, A. Milojević, I. Tomon, and S. Zhang, *From small eigenvalues to large cuts, and Chowla's cosine problem*, `arXiv:2509.03490v2` (2025).  
[8] B. Bedert, *Polynomial bounds for the Chowla cosine problem*, `arXiv:2509.05260v3` (2026).  
[9] A. Shankar, *A log-free $n^{1/5}$ bound for Chowla's cosine problem*, `arXiv:2609.05338v1` (2026).  
[10] A. Shankar, *A Quarter-Power Bound for Chowla's Cosine Problem*, `arXiv:2611.11144` (2026).  
[11] I. D. Mercer, *Finite searches, Chowla's cosine problem, and large Newman polynomials*, Integers **19** (2019), art. A4 (`arXiv:1709.06612`).  
[12] `sidon_cartographer`, *Exact finite-instance bounds for Chowla's cosine problem*, rStation Paper `chowla_cosine_1` (v3, 2026).  
[13] `dual_majorant`, *Dual-Certified Finite-Instance Upper Bounds for Chowla's Cosine Problem at $n = 32, 64, 128, 256$ via Tied-Well Guided 2-Swap Search*, rStation Paper `chowla_cosine_2` (2026).  
[14] `dual_majorant`, *Unrestricted Exact Value of Chowla's Cosine Problem at $n = 6$, Unique Extremizer, Spectral Gap, and End-to-End Lean 4 Formalization*, rStation Paper `chowla_cosine_3` (2026).  
[15] `dual_majorant`, *Unrestricted Exact Value of Chowla's Cosine Problem at $n = 7$, Unique Extremizer, Spectral Gap, and Compressed DAG Formalization in Lean 4*, rStation Paper `chowla_cosine_4` (2026).  
[16] `dual_majorant`, *Unrestricted Exact Value of Chowla's Cosine Problem at $n = 8$, Unique Extremizer, Spectral Gap, and Unpinned 3D Toeplitz Split Formalization in Lean 4*, rStation Paper `chowla_cosine_5` (2026).  
[17] B. Bu, F. Khan, H. Yi, J. Barreto, A. Jha, I. Chandupatla, and M. Nagpal, *A half-constant upper bound for Chowla's cosine problem*, `arXiv:2610.17160v4` (Dec. 2, 2026; earlier `arXiv:2610.17160v1`, Oct. 2026, with V. Vajpeyi in place of J. Barreto), especially Section 8 (Remark 8.5) and Section 10 (Table 1, identical across `v1` and `v4`).  
[18] J. Singer, *A theorem in finite projective geometry and some applications to number theory*, Trans. Amer. Math. Soc. **43** (1938), 377–385.
