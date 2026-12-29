# Unconditional Weighted Sender Density and Joint Link-Size Root Selection in Irregular $(5, 5, 45)$-Ramsey Graphs

## Abstract

We remove the maximum-degree assumption $\Delta \le 23$ from sender-density root selection for $(5, 5, 45)$-Ramsey graphs—red–blue colourings of $K_{45}$ without monochromatic five-cliques—proving four unconditional theorems for every irregular $(5, 5, 45)$-graph without symmetry or low-defect hypotheses. A vertex $v$ with unequal colour degrees is a light sender (majority degree $23$) or heavy sender (majority degree $24$), with link sizes $p_v, q_v$ and sum $L_v = p_v + q_v$.

First, C++20 overlap verification with clausal proof checking excludes the marked light red triangle ($q_v = 107$), eleven-vertex marked obstruction, three-heavy marked red triangle ($q_u = 100$), and mixed one-heavy two-light red triangle across host degrees $[20, 24]$. This unconditionally upgrades the light-only inequality of `ramsey_5_5_50` to degree-$24$ hosts and bounds extremal minority-link heavy senders to at most two per sign.

Second, weighting $2L_v - 440 - s_v^2 = (\sigma s)_v$ ($s_v = d_B(v) - 22$) by $|s_v|$ uniquely cancels all opposite-sign pairs identically. Combining degree-$24$ edgelessness (`ramsey_5_5_33`, $k \le 4$) with heavy-extended exterior-mask edge floors, Venn stratification, and integer Farkas duals yields an unmarked bound forcing a light sender with $L_v \ge 218$ or a heavy sender with $L_u \ge 217$ ($L_u \ge 218$ when $k, \ell \le 1$, beside a rational obstruction at $218$). Adding light marks forces every irregular $(5, 5, 45)$-graph to contain either a light sender with $p_v \ge 112$ and $L_v \ge 218$ or a heavy sender with $L_u \ge 213$. Verification uses bare-stdlib Python, GCC C++20 (sampled UBSan), and DRAT checking; $43 \le R(5, 5) \le 46$ and the $22$-regular case remain unchanged.

---

## 1. Introduction, Main Theorems, and Dependency Scope

A **clean** red–blue colouring $G$ of $K_{45}$—equivalently, a $(5, 5, 45)$-Ramsey graph—contains neither a red $K_5$ nor a blue $K_5$. Since $R(4, 5) = 25$ [3], every vertex $v \in V(G)$ has red degree $d_R(v)$ and blue degree $d_B(v) = 44 - d_R(v)$ in $\{20, 21, 22, 23, 24\}$. Write $N_R(v)$ and $N_B(v)$ for the red and blue neighbourhoods of $v$, and define its **link-size sum** $L_v = e_R(N_R(v)) + e_B(N_B(v))$ (the number of monochromatic triangles through $v$). A vertex $v$ with $d_R(v) \neq d_B(v)$ is a **sender**, whose **sign** is its majority colour; we write $p_v$ and $q_v$ for the edge counts of its majority and minority links, so $L_v = p_v + q_v$. Call a sender **light** if its majority degree is $23$ (minority degree $21$) and **heavy** if its majority degree is $24$ (minority degree $20$). Let $X = X_1 \sqcup X_2$ be the blue senders ($|X_1| = n$ light, $|X_2| = k$ heavy) and $Y = Y_1 \sqcup Y_2$ the red senders ($|Y_1| = m$ light, $|Y_2| = \ell$ heavy), and call $G$ **irregular** if $X \cup Y \neq \emptyset$.

Recent root-selection work at order $45$ has constrained dense edges [8, 10] and monochromatic triangles [9] without restricting degrees, while Paper 50 [7] established a sharp simultaneous bound on both links of a light sender under the explicit hypothesis that no vertex has colour degree $24$:

> *In a clean $K_{45}$ with a sender, either some colour degree is $24$, or there is a light sender $v$ with $p_v \ge 112$ and $L_v \ge 218$.*

Two structural obstacles stood in the way of removing that degree-$24$ escape hatch. First, in Paper 50's light-only proof (`ramsey_5_5_50`, Sections 4–5), two finite C++ verifiers—excluding a red triangle of three minority-extremal light senders (`triad`, $q_v = 107$) and an eleven-vertex marked obstruction (`abb`)—clamped all non-root host red degrees to $[21, 23]$. Second, Paper 50's receipt identity weighted every sender equally ($w_v = 1$), which fails to cancel opposite-sign pairs $X \times Y$ as soon as both light ($|d_B - 22| = 1$) and heavy ($|d_B - 22| = 2$) senders coexist. Earlier conditional work in Papers 55 and 56 [11] analyzed Seidel-defect / imbalance structure under restricted regimes, leaving unrestricted heavy+light joint link-size selection completely open.

We resolve both obstacles simultaneously. On the link-overlap side, we verify `triad` and `abb`—together with two new heavy-mark red-triangle obstructions—under the true unconditional Ramsey host-degree range $[20, 24]$. On the algebraic side, we show that weighting the exact per-vertex receipt identity by $w_v = |d_B(v) - 22|$ is the **unique** positive weighting that cancels all $X \times Y$ pairs identically and eliminates balanced vertices. Combining Paper 33's edgelessness of $V_{24}$ ($e_B(X_2) = e_R(Y_2) = 0$, $k, \ell \le 4$) [5, 6] with a heavy-extended version of Paper 50's Lemma 3, Venn-cell Ramsey stratification, and exact integer Farkas duals yields four unconditional theorems.

For a blue-sender set $S = X_1 \sqcup X_2$ ($|X_1| = n$, $|X_2| = k \le 4$, $s = n + k$), let $H_1 \subseteq X_1$ ($h_1 = |H_1|$) be any subset of **marked light senders** (those with $q_v = 107$, whose red links belong to the $31$-graph catalogue $\mathcal{R}(4, 5, 21, e = 107)$ [1, 2]) and let $H_2 \subseteq X_2$ ($h_2 = |H_2|$) be any subset of **marked heavy senders** (those with $q_u = 100$, whose red links equal the unique graph in $\mathcal{R}(4, 5, 20, e = 100)$ [1, 2]). Define the heavy+light sender-density functionals:
$$\Phi_{217, \lambda_2}(X_1, X_2) = 4 e_B(X_1) + 8 e_B(X_1, X_2) - (n + 2k)^2 + 8n + (892 - 4\lambda_2) k,$$
$$\Psi_{\lambda_2}(X_1, X_2; H_1) = \Phi_{217, \lambda_2}(X_1, X_2) - 2 h_1.$$
All definitions and statements admit colour reversal ($X \leftrightarrow Y$, red $\leftrightarrow$ blue).

**Theorem 1 (Unconditional $[20, 24]$ Marked Obstructions and Upgrade of Paper 50 Theorem 2).** *Assume completeness of the catalogues $\mathcal{R}(4, 5, 21, e = 107)$ ($31$ graphs) and $\mathcal{R}(4, 5, 20, e = 100)$ ($1$ graph) [1, 2]. In every clean $K_{45}$ (with host red degrees in $[20, 24]$ and no $\Delta \le 23$ hypothesis):*
1. *(Light triad, `triad_uncond`.)* *No three marked light blue senders ($q_v = 107$) form a red triangle. Consequently, every set $H_1$ of marked light blue senders is red-triangle-free and satisfies $|H_1| \le 13$.*
2. *(Eleven-vertex obstruction, `abb_uncond`.)* *No clean $K_{45}$ contains two marked light blue triangles $A, B$ and an unmarked blue pentagon $C$ with all cross-part edges red.*
3. *(Heavy triad, `heavy_triad`.)* *No three marked heavy blue senders ($q_u = 100$) form a red triangle. Combined with Paper 33 ($X_2$ is a red clique) [5], at most two heavy senders of each sign have minority link size $100$ ($|H_2| \le 2$).*
4. *(Mixed triad, `mixed_heavy_triad`.)* *No marked heavy blue sender ($q_u = 100$) forms a red triangle with two marked light blue senders ($q_v = 107$). Consequently, for every marked heavy blue sender $u$, the set $H_1 \cap N_R(u)$ is a blue clique of order at most $4$.*
5. *(Unconditional Paper 50 Theorem 2.)* *Combining (1) and (2) with Paper 50's exterior-only modules `floors`, `small`, `mid`, and `ten` [7] (which impose no degree bound outside $S$), every nonempty set $X_1$ of light blue senders and every choice $H_1 \subseteq X_1$ of marked light senders in any clean $K_{45}$ obeys*
   $$4 e_B(X_1) > n(n - 8) + 2 h_1.$$

**Theorem 2 (Heavy-Extended Edge Lower Bounds).** *Assume completeness of the extreme $(4, 5)$-catalogues $\mathcal{R}(4, 5, s, e)$ for $13 \le s \le 17$ [1, 2] and Angeltveit–McKay Table 1 minima $m(s)$ ($13 \le s \le 24$) [1]. Let $S = X_1 \sqcup X_2$ be any set of $s = n + k$ blue senders in a clean $K_{45}$ where $X_2$ is a red clique of $k \in \{0, 1, 2, 3, 4\}$ heavy senders ($d_B = 24$) and $X_1$ consists of $n = s - k$ light senders ($d_B = 23$). Then*
$$e_B(S) \ge g_s,$$
*where $(g_0, \dots, g_{17}) = (0, 0, 0, 0, 0, 1, 2, 3, 4, 6, 9, 11, 15, 19, 24, 29, 35, 42)$ and $g_s = \lfloor s(s - 8)/4 \rfloor + 4$ for all $s \ge 17$.*

**Theorem 3 (Unconditional Unmarked Weighted Sender Density and Sharpness Ceiling).** *Assume Theorem 2, Paper 33 [5] ($e_B(X_2) = e_R(Y_2) = 0$, $k, \ell \le 4$), and completeness of $\mathcal{R}(3, 5, n)$ ($n \le 13$) and the cited extreme $(4, 5)$-catalogues [1, 2].*
1. *(Universal unmarked density at $\lambda_2 = 216$.)* *For every nonempty blue-sender set $S = X_1 \sqcup X_2$ ($k \in \{0, 1, 2, 3, 4\}$) in a clean $K_{45}$,*
   $$\Phi_{217, 216}(X_1, X_2) > 0.$$
   *When $k = 1$, the sharper bound $\Phi_{217, 217}(X_1, X_2) > 0$ also holds.*
2. *(Global root-selection corollary.)* *Every irregular clean $K_{45}$ satisfies*
   $$\sum_{v \in X_1 \cup Y_1} 2(L_v - 217) + \sum_{u \in X_2 \cup Y_2} 4(L_u - 216) > 0,$$
   *and hence contains either a light sender with $L_v \ge 218$ or a heavy sender with $L_u \ge 217$ (and $L_u \ge 218$ whenever $k, \ell \le 1$).*
3. *(Relaxation sharpness ceiling $\lambda_2 \le 217$.)* *At $\lambda_2 = 218$, the $9$-vertex $4$-partite Turán configuration $K_{3,2,2,2}$ ($n = 5, k = 4$, one heavy vertex per part) satisfies $\Phi_{217, 218} = -5 < 0$ and admits an exact rational exterior-mask solution obeying all single-vertex degree equations and all $(i, j)$-clique capacities ($0 \le i, j \le 3$).*

**Theorem 4 (Unconditional Light-Marked Weighted Sender Density and Joint Root Selection).** *Assume Theorems 1–3, Paper 33 [5], and completeness of the cited extreme $(4, 5)$-catalogues [1, 2].*
1. *(Universal light-marked density at $\lambda_2 = 212$.)* *For every nonempty blue-sender set $S = X_1 \sqcup X_2$ ($k \in \{0, 1, 2, 3, 4\}$) and every subset $H_1 \subseteq X_1$ of marked light senders ($q_v = 107$) in a clean $K_{45}$,*
   $$\Psi_{212}(X_1, X_2; H_1) = 4 e_B(X_1) + 8 e_B(X_1, X_2) - (n + 2k)^2 + 8n + 44k - 2 h_1 > 0.$$
2. *(Unconditional closure of Paper 50's degree-$24$ escape hatch.)* *Every irregular clean $K_{45}$ satisfies*
   $$\sum_{v \in X_1 \cup Y_1} 2\bigl(p_v + \min(q_v, 106) - 217\bigr) + \sum_{u \in X_2 \cup Y_2} 4\bigl(L_u - 212\bigr) > 0.$$
   *In particular, **every** irregular clean $K_{45}$ contains either a light sender ($d_{\mathrm{maj}} = 23$) satisfying $p_v \ge 112$ and $L_v \ge 218$ simultaneously, or a heavy sender ($d_{\mathrm{maj}} = 24$) satisfying $L_u \ge 213$.*

**Explicit global-bound scope.** Theorems 1–4 do not change the known Ramsey bounds $43 \le R(5, 5) \le 46$ [1, 3] and leave the $22$-regular case ($X = Y = \emptyset$) completely open. Table 1 summarizes the exact premises, scopes, and independent verification mechanisms of all four theorems.

| Result | Scope & Host Degrees | External Premises | New Verification Artifact |
|---|---|---|---|
| **Theorem 1(1)–(4)** | All clean $K_{45}$, $d_R \in [20, 24]$ | `r4521.107` ($31$), `r4520.100` ($1$) [1, 2] (+ Paper 33 [5] for $|H_2| \le 2$) | Clean-room C++20 (sampled UBSan) + $29$ `drat-trim` proofs (plain $[20,24]$, zero Paper 33) |
| **Theorem 1(5)** | All clean $K_{45}$, $k = 0$ light sets | Theorem 1(1)–(2) + Paper 50 `floors`/`small`/`mid`/`ten` [7] | Unconditional upgrade of Paper 50 Theorem 2 (zero $\Delta \le 23$) |
| **Theorem 2** | All clean $K_{45}$, $S = X_1 \sqcup X_2$, $k \le 4$ | AM25 Table 1 $m(s)$, `r459.g6`, `r45{10,11,13..17}` [1, 2]; `nauty/geng` [4] (`s = 17` blue-$K_4$ class only) | $30$ universal bare-stdlib integer Farkas prices covering $10{,}402$ labelled placements ($s = 10..17$, live `r459.g6` regen for $s = 12, 16$) + analytic induction ($s \ge 18$) |
| **Theorem 3** | All clean $K_{45}$, unmarked, $k \le 4$ | Theorem 2, Paper 33 [5], `r35_{10..12}`, `r44_{1..17}`, `r458`, `r4513.{52,53}`, `r4517.79` [1, 2] | Bare-stdlib Python 3.11+ exact integer Venn/Eq. (5)/exterior Farkas replay + `K_{3,2,2,2}` rational witness |
| **Theorem 4** | All clean $K_{45}$, light-marked, $k \le 4$ | Theorems 1–3, Paper 33 [5], `r4513.{52,53}`, `r4514.60`, `r4516.72` [1, 2] | Bare-stdlib Python 3.11+ exact integer Venn/catalogue/Eq. (5) replay |

*Table 1: Premises, scopes, and verification architecture across Theorems 1–4.*

---

## 2. Exact Weighted Seidel-Receipt Identity and Sharpness of $\lambda_2 \le 217$

### 2.1 Uniqueness of Cross-Sign Cancellation ($w_v = |s_v|$)

For any clean $K_{45}$ colouring $G$, let $s_v = d_B(v) - 22 \in \{-2, -1, 0, +1, +2\}$, and let $\sigma \in \{-1, 0, +1\}^{45 \times 45}$ be the signed adjacency matrix with $\sigma_{uv} = +1$ if $uv$ is blue, $-1$ if $uv$ is red, and $\sigma_{vv} = 0$.

**Lemma 2.1 (Per-Vertex Receipt Identity and Unique Cross-Sign Cancellation).**
1. *For every vertex $v \in V(G)$ of any clean $K_{45}$ (indeed any $2$-colouring of $K_{45}$),*
   $$2 L_v - 440 - s_v^2 = (\sigma s)_v. \tag{1}$$
2. *Among all symmetric nonnegative degree weightings $w_v = f(|s_v|)$ with $f(1) > 0$, the choice $w_v = |s_v|$ (up to positive scalar multiple) is the **unique** weighting for which every opposite-sign pair $(x, y) \in X \times Y$ cancels identically in $\sum_{v \in V(G)} w_v (\sigma s)_v$, and for which balanced vertices ($s_v = 0$) carry weight $0$.*
3. *Assuming $e_B(X_2) = e_R(Y_2) = 0$ (Paper 33 [5]), for every $\lambda_2 \in \mathbb{R}$,*
   $$\sum_{v \in X_1 \cup Y_1} 2(L_v - 217) + \sum_{u \in X_2 \cup Y_2} 4(L_u - \lambda_2) = \Phi_{217, \lambda_2}(X_1, X_2) + \Phi_{217, \lambda_2}(Y_1, Y_2), \tag{2}$$
   *where*
   $$\Phi_{217, \lambda_2}(X_1, X_2) = 4 e_B(X_1) + 8 e_B(X_1, X_2) - (n + 2k)^2 + 8n + (892 - 4\lambda_2) k$$
   $$= \bigl(4 e_B(S) - s(s - 8)\bigr) + 4 e_B(X_1, X_2) - 2ks - k^2 + (884 - 4\lambda_2) k \qquad (S = X_1 \sqcup X_2,\; s = n + k). \tag{3}$$

*Proof.* (1) Count the sum $\Sigma(v) = \sum_{u \in N_B(v)} d_B(u) + \sum_{u \in N_R(v)} d_R(u)$ in two ways. On the one hand, each edge of $N_B(v)$ is counted twice, each edge of $N_R(v)$ is counted twice, every vertex $u \neq v$ contributes $1$ via the edge $uv$, and every blue–red cross-edge between $N_B(v)$ and $N_R(v)$ contributes $1$ to whichever endpoint shares its colour:
$$\Sigma(v) = 44 + 2 e_B(N_B(v)) + 2 e_R(N_R(v)) + d_B(v) d_R(v) = 44 + 2 L_v + (22 + s_v)(22 - s_v) = 528 + 2 L_v - s_v^2.$$
On the other hand, writing $d_B(u) = 22 + s_u$ and $d_R(u) = 22 - s_u$ gives
$$\Sigma(v) = \sum_{u \neq v} (22 + \sigma_{vu} s_u) = 22 \cdot 44 + (\sigma s)_v = 968 + (\sigma s)_v.$$
Equating the two expressions yields $2 L_v - 440 - s_v^2 = (\sigma s)_v$. (At general order $N$, the same count yields $2 L_v - \frac{(N-1)(N-5)}{4} - s_v^2 = (\sigma s)_v$ with $s_v = d_B(v) - \frac{N-1}{2}$, verified across all $656$ order-$42$ graphs in Appendix A.)

(2) In $\sum_{v} w_v (\sigma s)_v = \sum_{\{u, v\}} \sigma_{uv} (w_u s_v + w_v s_u)$, an opposite-sign pair $u \in X_a$ ($s_u = a > 0$), $v \in Y_b$ ($s_v = -b < 0$) has coefficient $f(a)(-b) + f(b)(a) = a f(b) - b f(a)$. Vanishing for $(a, b) = (1, 2)$ requires $f(2) = 2 f(1)$, and vanishing on pairs involving balanced vertices $s_v = 0$ requires $f(0) = 0$. Hence $w_v = c |s_v|$ uniquely.

(3) Setting $w_v = |s_v|$ and decomposing $s = s_+ - s_-$ (where $s_+ = \mathbf{1}_{X_1} + 2\mathbf{1}_{X_2}$ and $s_- = \mathbf{1}_{Y_1} + 2\mathbf{1}_{Y_2}$) yields
$$\sum_{v \in V(G)} |s_v| (\sigma s)_v = (s_+ + s_-)^{\mathsf T} \sigma (s_+ - s_-) = s_+^{\mathsf T} \sigma s_+ - s_-^{\mathsf T} \sigma s_-$$
since $\sigma$ is symmetric ($s_-^{\mathsf T} \sigma s_+ = s_+^{\mathsf T} \sigma s_-$). Evaluating the blue-side quadratic form with $e_B(X_2) = 0$ (so $\sigma_{uu'} = -1$ on all $\binom{k}{2}$ pairs in $X_2$):
$$s_+^{\mathsf T} \sigma s_+ = 2\bigl(2 e_B(X_1) - \binom{n}{2}\bigr) + 4\bigl(2 e_B(X_1, X_2) - nk\bigr) - 8\binom{k}{2} = 4 e_B(X_1) + 8 e_B(X_1, X_2) - (n + 2k)^2 + n + 4k.$$
From (1), $|s_v|(2 L_v - 440 - s_v^2)$ equals $2 L_v - 441$ on $X_1 \cup Y_1$ and $4 L_u - 888$ on $X_2 \cup Y_2$. Moving $441 - 434 = 7$ on $X_1$ and $888 - 4\lambda_2$ on $X_2$ to the right-hand side adds $+7n + (888 - 4\lambda_2)k$ to $s_+^{\mathsf T}\sigma s_+$, giving $\Phi_{217, \lambda_2}(X_1, X_2)$ in (3); by colour symmetry, $-s_-^{\mathsf T}\sigma s_-$ produces $\Phi_{217, \lambda_2}(Y_1, Y_2)$ with blue and red exchanged. Substituting $e_B(X_1) = e_B(S) - e_B(X_1, X_2)$ and $n = s - k$ gives the second line of (3). $\square$

Notice how Lemma 2.1 is structurally orthogonal to Paper 48 [9]: summing (1) with uniform weight $\mathbf{1}$ gives $\sum_v (2 L_v - 440 - s_v^2) = \mathbf{1}^{\mathsf T} \sigma s$ (Goodman's identity), which couples all vertices globally, whereas weighting by $|s_v|$ projects strictly onto the irregular support $X \cup Y$ and decouples opposite signs completely.

### 2.2 Exact Turán Potential and Proof of Theorem 3(3)

Consider any $4$-partite red-$K_5$-free Turán configuration on $S = X_1 \sqcup X_2$ whose blue components are four cliques $P_1, \dots, P_4$ containing the $k \le 4$ heavy vertices in $k$ distinct parts (since $e_B(X_2) = 0$). Set the effective part weight $W_i = |P_i \cap X_1| + 2 \cdot \mathbf{1}[i \le k]$, so $\sum_{i=1}^4 W_i = W = n + 2k$. Since $e_B(X_1) = \sum_i \binom{|P_i \cap X_1|}{2}$ and $e_B(X_1, X_2) = \sum_{i \le k} |P_i \cap X_1|$, a direct expansion gives
$$4 e_B(X_1) + 8 e_B(X_1, X_2) = 2 \sum_{i=1}^4 W_i(W_i - 1) - 4k = 2 \sum_{i=1}^4 \left(W_i - \frac{W}{4}\right)^2 + \frac{1}{2} W^2 - 2W - 4k,$$
whence
$$\Phi_{217, \lambda_2}^{\mathrm{Turan}}(W_1, \dots, W_4) = 2 \sum_{i=1}^4 \left(W_i - \frac{W}{4}\right)^2 + \frac{1}{2} W(12 - W) + (872 - 4\lambda_2) k. \tag{4}$$
At $\lambda_2 = 217$, the final term is $+4k$, and every exterior-mask-feasible Turán pattern across $k \in \{0,\dots,4\}$ satisfies $\Phi_{217, 217}^{\mathrm{Turan}} \ge +11 > 0$. By contrast, at $\lambda_2 = 218$ the term $(872 - 4\lambda_2)k$ vanishes identically, and taking $k = 4, n = 5$ with part sizes $(3, 2, 2, 2)$ (one heavy vertex per part: $2$ light + $1$ heavy in part 1 and $1$ light + $1$ heavy in parts 2–4, giving effective weights $W_i = (4, 3, 3, 3)$, $W = 13$, $e_B(X_1) = 1$, and $e_B(X_1, X_2) = 5$) yields
$$\Phi_{217, 218}(K_{3,2,2,2}) = 4(1) + 8(5) - 13^2 + 8(5) + 20(4) = 4 + 40 - 169 + 40 + 80 = -5 < 0.$$
In the bare-stdlib verifier `verify_all.py`, we verify an explicit exact rational exterior-mask vector $x \in \mathbb{Q}_{\ge 0}^{M(K_{3,2,2,2})}$ of total mass $45 - 9 = 36$ satisfying every single-vertex degree equation ($d_B = 23$ on $X_1$, $d_B = 24$ on $X_2$) and every $(i, j)$-clique exterior capacity ($0 \le i, j \le 3$) with zero violation, proving Theorem 3(3).

---

## 3. Unconditional $[20, 24]$ Marked Obstructions (Proof of Theorem 1)

Every light mark $v \in H_1$ has red link $G[N_R(v)] \in \mathcal{R}(4, 5, 21, e = 107)$ ($31$ graphs, all vertices of internal red degree in $[9, 12]$), and every heavy mark $u \in H_2$ has red link $G[N_R(u)] \in \mathcal{R}(4, 5, 20, e = 100)$ ($1$ graph, internal red degrees in $[9, 11]$, $200$ ordered red edges forming $59$ automorphism orbits). All four exclusions of Theorem 1(1)–(4) are certified by our clean-room C++20 verifier `verify.cpp` (compiled with GCC `-O3 -std=c++20` for exhaustive sweeps and cross-checked with UBSan `-fsanitize=undefined -D_GLIBCXX_ASSERTIONS` on positive controls and sampled orbits) under the full host red-degree range $[20, 24]$.

### 3.1 Positive Controls and Paper 50 Calibration
Before any exclusion, `verify.cpp` runs two calibration checks:
1. **Realized order-$42$ controls (`Cat42`):** Across all $656$ graphs ($328$ complementary pairs) in McKay's $(5, 5, 42)$ catalogue, we extract $20$ realized red triangles and $20$ realized mixed triples (one blue edge, two red edges), pin their exact red links and root rows, enforce host red degrees $[17, 24]$ and companion-link degree bounds $[42 - 2 - d_R(r) - 13, 17]$, and run the exact propagator and witness-guided search. All $40/40$ controls complete to the true input host with zero propagation conflicts, zero false refutations, and at most $133$ search nodes ($0.053\,\mathrm{s}$).
2. **Narrow $[21, 23]$ Paper 50 benchmarks:** Running the light triad verifier at host degrees $[21, 23]$ reproduces Paper 50's exact counts: $6{,}634$ ordered red edges, $5{,}556$ automorphism orbits, $73{,}683{,}136$ triangle overlap maps, $63{,}684{,}226$ fixed blue-$K_5$ kills, $65{,}026$ branching maps, and $0$ unresolved. Running the `abb` verifier at $[21, 23]$ reproduces Paper 50's exact $102{,}651$ pair maps, $60{,}859{,}784$ third-link maps, all four projection-pass bins ($114$, $789{,}879$, $266{,}508$, $61$; total $1{,}056{,}562$), and all $18$ complete placements entering edge search ($2$ with $0$ old labels and $16$ with $1$ old label), closing every branch in at most $7$ nodes ($83.3\,\mathrm{s}$). In addition, `abb-controls` verifies all $138$ ABB capacity rules ($11$ blue pairs, $44$ red pairs, $6$ marked blue-pair red-$12$ caps, $2$ blue triangles, $75$ red triangles) across all $656$ `Cat42` colourings with zero violations ($0.039\,\mathrm{s}$).

### 3.2 Three Unconditional Red-Triangle Exclusions (`triad_uncond`, `heavy_triad`, `mixed_heavy_triad`)
For three pairwise red-adjacent roots $(x, y, z)$ with prescribed red-link catalogues, we match the three pairwise intersections $W \cup P_{xy}$, $W \cup P_{xz}$, $W \cup P_{yz}$ preserving the common triple cell $W$, requiring the three maps on $W$ to compose to the identity, checking nonnegativity of the remaining exterior cell, and screening fixed monochromatic $K_5$'s across the three pair-only cells (cross-checked in UBSan debug mode against full $K_5$ clique scans). Surviving maps undergo exact constraint propagation:
- root degrees fixed at $21$ (light) or $20$ (heavy); all other vertices in $[20, 24]$;
- for each root $r$ of red degree $d_r$, every vertex in its blue companion link $N_B(r)$ (order $44 - d_r$) has internal blue degree at most $R(3, 5) - 1 = 13$ and internal red degree at most $R(4, 4) - 1 = 17$, forcing companion red degrees in $[9, 17]$ (light, $d_r = 21$) and $[10, 17]$ (heavy, $d_r = 20$);
- monochromatic-triangle forcing on every free edge, plus branching on singleton-to-opposite-pair free edges (cap $131{,}072$ nodes).

Any map still open after C++ search is exported as a plain $(5, 5, 45)$ CNF encoding **only** the pinned edges, monochromatic-$K_5$ exclusions, and exact host-degree cardinality bounds $[20, 24]$ (using zero Paper 33 premises), deduplicated by exact coloured-graph isomorphism with fixed root types, refuted by Kissat 4.0.4 [12], and verified independently with `drat-trim` [12] (`s VERIFIED`). Table 2 records the complete counts.

| Obstruction ($[20, 24]$) | Overlap Maps | Fixed Blue $K_5$ | Propagation Kills | Branching Maps | Open after C++ | Canonical CNF Reps | `drat-trim` Refuted | Final Unresolved |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Three light (`r4521.107`) | $73{,}683{,}136$ | $63{,}684{,}226$ | $9{,}931{,}804$ | $67{,}106$ | $66$ | $13$ | $13 / 13$ | **$0$** |
| Three heavy (`r4520.100`) | $51{,}552$ | $33{,}790$ | $13{,}410$ | $4{,}352$ | $131$ | $15$ | $15 / 15$ | **$0$** |
| One heavy + two light | $3{,}891{,}786$ | $3{,}192{,}431$ | $664{,}601$ | $34{,}754$ | $2$ | $1$ | $1 / 1$ | **$0$** |

*Table 2: Exhaustive unconditional $[20, 24]$ red-triangle exclusions (plain CNFs without Paper 33).*

### 3.3 Unconditional Eleven-Vertex Obstruction (`abb_uncond`) and Upgrade of Paper 50 Theorem 2
For the eleven-vertex configuration $G_{11}$ consisting of two marked blue triangles $A = \{0, 1, 2\}$, $B = \{3, 4, 5\}$ and an unmarked pentagon $C = \{6, 7, 8, 9, 10\}$ (cyclic red $5$-cycle $6{-}7{-}8{-}9{-}10{-}6$ with blue diagonals and all cross-part edges red), we align $a = 0 \in A$ and $b = 3 \in B$ over all $102{,}651$ cycle-preserving overlap maps, enumerate all $60{,}859{,}784$ third-link maps for $a' \in A \setminus \{a\}$ onto $R(a') \cap R(b)$, and run exact partial matching into the unassigned pool of $R(a) \setminus (R(b) \cup B)$ plus a canonical fresh exterior vertex. At every stage we enforce exact red degree $21$ on $A \cup B$, host red degrees $[20, 24]$ elsewhere, pair capacities $\le 13$ in the **true** edge colour of each of the $55$ pairs of $G_{11}$ (plus red capacity $\le 12$ on the $6$ blue pairs inside $A$ and $B$), and triple capacities $\le 4$ exclusively on the $2$ blue triangles ($A, B$) and $75$ red triangles ($A \times B \times C$ and $(A \cup B) \times E_R(C)$, zero triples inside $C$).

Under the full unconditional host-degree range $[20, 24]$, the exhaustive `-O3` `abb` sweep processes all $102{,}651$ pair maps ($23{,}868$ pair propagation kills) and all $60{,}859{,}784$ third-link maps ($1{,}056{,}798$ passing projection checks), explores $1{,}894{,}384$ partial-matching nodes, reaches $379$ complete placements before final propagation, closes $361$ by final propagation, and refutes all $18$ placements entering edge search in at most $7$ branching nodes, ending with **$0$ unresolved maps, $0$ cutoffs, and $0$ completed hosts** in $83.9\,\mathrm{s}$ (requiring no SAT certificates or Paper 33 assumptions). Sampled UBSan debug checks with libstdc++ assertions enabled (`-fsanitize=undefined -D_GLIBCXX_ASSERTIONS`) passed on `abb-controls` and sampled orbits from both $[21, 23]$ and $[20, 24]$ including complete placements (Appendix A).

Finally, inspecting Paper 50 [7] verbatim confirms that `floors` (Section 3), `small` and `mid` (Section 5), and `ten` (Section 6) use only the internal degrees $d_B(v) = 23$ on $S$, the red links `r4521.107` on $H_1 \subseteq S$, red-triangle-freeness of $H_1$, and host-wide Ramsey capacities $R(5-i, 5-j) - 1$; none imposes $\Delta \le 23$ outside $S$. Replacing Paper 50's `[21, 23]` `triad` and `abb` runs by Theorem 1(1)–(2) therefore establishes Theorem 1(5) unconditionally. $\square$

---

## 4. Heavy-Extended Exterior Capacities and `Lemma 3` (Proof of Theorem 2)

Let $S = X_1 \sqcup X_2$ be any blue-sender set of order $s = n + k$ with $k = |X_2| \in \{0, 1, 2, 3, 4\}$ heavy vertices ($d_B = 24$) forming a red clique and $n$ light vertices ($d_B = 23$).

### 4.1 Heavy-Extended Blue-$K_4$ Inequality (Extending Paper 50 [7, Eq. (1)])
Let $Q \subseteq S$ be any blue $K_4$ containing $q_2 = |Q \cap X_2| \in \{0, 1\}$ heavy vertices (at most one since $X_2$ is a red clique). Outside $Q$, at most $12$ host vertices see three members of $Q$ in blue (each triple already has its fourth member of $Q$ as a common blue neighbour, leaving capacity $4 - 1 = 3$ per triple), and none sees four. If $k_Q$ such three-contact vertices lie inside $S \setminus Q$, then every vertex outside $S$ averages at most $2$ blue contacts to $Q$ plus at most $12 - k_Q$ surplus contacts overall, yielding:
$$\sum_{w \in Q} d_S(w) \ge 4 \cdot 23 + q_2 - 2(45 - s) - (12 - k_Q) = 2s - 10 + q_2 + k_Q. \tag{5}$$

### 4.2 Finite Base $s \le 17$ and Analytic Induction for $s \ge 18$
*Proof of Theorem 2.* For $s \le 9$, red-$K_5$-freeness gives $e_B(S) \ge t_4(s) = g_s$ by Turán's theorem regardless of vertex degrees. For $k = 0$, the bound is Paper 50 Lemma 3 [7]. For $k \in \{1, 2, 3, 4\}$ and $10 \le s \le 17$, we certify $e_B(S) \ge g_s$ directly via exact integer Farkas pricing on exterior blue masks $m \subseteq S$ (avoiding monochromatic $K_4$ extensions) subject to exact mass $45 - s$, exact vertex degrees $23 + \mathbf{1}[v \in X_2] - d_S(v)$, and $(i, j)$-clique capacities $R(5 - i, 5 - j) - 1$ minus internal witnesses:
- **$s = 10$ ($g_{10} = 9$):** The unique $10$-vertex red-$K_5$-free graph with $e_B \le 8$ is the $4$-clique disjoint union $(2, 2, 3, 3)$ ($e_B = 8$), which is ruled out unconditionally for every $k \in \{0,\dots,4\}$ (both analytically, since the $35$ exterior vertices exceed the total full-part capacity $2 \cdot 13 + 2 \cdot 4 = 34$, and by exact integer Farkas pricing across all heavy-clique orbits).
- **$s \in \{11, 12\}$ ($g_{11} = 11, g_{12} = 15$):** At $s = 11$, the unique graph below $g_{11}$ (`r4511.10.g6`, $\Delta = 2 > 10 - g_{10} = 1$) is already excluded by induction from $s = 10$. At $s = 12$, any violation has $e_B \in \{12, 13, 14\}$ and $\Delta(S) \le 14 - 11 = 3$, violating (5) ($4 \cdot 3 = 12 < 14$) and forcing blue-$K_4$-freeness; `verify_all.py` live-regenerates all $6$ such graphs directly from McKay's complete $(4, 5, 9)$ catalogue `r459.g6` via iterated max-degree extension (`sparse_catalogue`, cross-checked against `nauty/geng`), of which $2$ fail the per-graph degree cap $\Delta \le e - g_{11}$ and the remaining $4$ are eliminated across all $k \in \{0..4\}$ heavy-clique placements ($897$ labelled placements) by $4$ universal integer Farkas prices.
- **$s \in \{13, 14, 15, 16\}$ ($g_s = 19, 24, 29, 35$):** By induction from $s - 1$, any violation has $e_B(S) \le g_s - 1$, forcing $\Delta(S) \le (g_s - 1) - g_{s - 1} = (3, 4, 4, 5)$, which violates (5) for any blue $K_4$ ($4\Delta(S) = 12, 16, 16, 20 < 16, 18, 20, 22 = 2s - 10$). Hence every candidate is blue-$K_4$-free, belonging to the complete Angeltveit–McKay catalogues `r4513.{17,18}`, `r4514.{22,23}`, `r4515.{27,28}`, `r4516.{32,33}` ($35$ graphs) plus the $14$ blue-$K_4$-free graphs of order $16$, size $34$, and $\Delta \le 5$ (live-regenerated directly from `r459.g6` in `verify_all.py` and cross-checked against `nauty/geng`). Exact integer Farkas pricing eliminates every heavy-clique orbit across $k \in \{0..4\}$.
- **$s = 17$ ($g_{17} = 42$):** Any violation has $e_B(S) \le 41$, so $g_{16} = 35$ forces $\Delta(S) \le 6$. All $5$ blue-$K_4$-free graphs in `r4517.41.g6` have $\Delta \ge 7$ (verified directly). If $S$ contains a blue $K_4$ $Q$, (5) gives $\sum_{w \in Q} d_S(w) \ge 24 + q_2 + k_Q$; since $\Delta(S) \le 6$, this forces $q_2 = 0$, $k_Q = 0$, and $d_S(w) = 6$ for all $w \in Q$, so deleting $Q$ removes $18$ edges and leaves a $13$-vertex graph of size $23$ with $\Delta \le 6$. Exhaustive `geng` generation of $(13, 23, \Delta \le 6)$ and restoration of $Q$ yields $2$ rooted completions in $1$ unrooted $17$-vertex class (matching Paper 50), whose $468$ labelled placements across $k \in \{0..4\}$ are all eliminated ($450$ by (5) and $18$ by $1$ universal integer Farkas price). Across $s = 10,\dots,17$, $63$ candidate graphs ($33$ excluded by the inductive degree cap $\Delta > e - g_{s-1}$ and $30$ surviving) yield $10{,}402$ labelled heavy-clique placements across $k \in \{0..4\}$, all closed ($9{,}952$ by $30$ universal exact integer Farkas prices stored in `5,331 B` and $450$ by (5)) with zero unresolved cases in bare-stdlib Python.
- **Analytic induction for all $s \ge 18$:** Suppose $e_B(S') \ge g_{s-1}$ holds for every sender set of order $s - 1 \ge 17$ with $k' \le 4$ heavy vertices, and consider $S = X_1 \sqcup X_2$ of order $s \ge 18$. If $S$ is blue-$K_4$-free, then $s \le 24$ ($R(4, 5) = 25$) and Angeltveit–McKay Table 1 gives $e_B(S) \ge m(s) = (50, 57, 68, 77, 88, 101, 116) \ge (49, 56, 64, 72, 81, 90, 100) = g_s$ for $s = 18,\dots,24$. Otherwise $S$ contains a blue $K_4$ $Q$; by (5), $\sum_{w \in Q} d_S(w) \ge 2s - 10$, so some $w \in Q$ has $d_S(w) \ge \lceil (s - 5)/2 \rceil$. Since $g_s - g_{s - 1} = \lfloor s(s - 8)/4 \rfloor - \lfloor (s - 1)(s - 9)/4 \rfloor = \lceil (s - 5)/2 \rceil$ for every integer $s \ge 18$, deleting $w$ leaves $S \setminus \{w\}$ of order $s - 1$ with $k' \in \{k - 1, k\} \subseteq \{0..4\}$ heavy vertices (still a red clique), whence $e_B(S) = e_B(S \setminus \{w\}) + d_S(w) \ge g_{s - 1} + (g_s - g_{s - 1}) = g_s$. $\square$

---

## 5. Structural Collapse of Minimal Violations: Venn Stratification, Cross-Edge Laws, and $k_Q$-Ceilings

Fix $\lambda_2 \in \mathbb{Z}$ and consider a counterexample $(X_1, X_2; H_1)$ to $\Psi_{\lambda_2}(X_1, X_2; H_1) > 0$ (taking $H_1 = \emptyset$ in the unmarked Theorem 3, and $H_1 \neq \emptyset$ in Theorem 4) minimizing **first** $s = n + k$, and **second** $h_1 = |H_1|$. Since $k = 0$ is settled by Theorem 1(5), we assume $k \in \{1, 2, 3, 4\}$ and write $X_2 = \{u_1, \dots, u_k\}$, $b_i = d_{X_1}^B(u_i) = |B_{u_i}|$, and $r_i = n - b_i = |R_{u_i}|$, where $B_{u_i} = X_1 \cap N_B(u_i)$ and $R_{u_i} = X_1 \cap N_R(u_i)$. Partition $X_1 = \bigsqcup_{A \subseteq [k]} V_A$ into $2^k$ **Venn cells**, where $V_A = \{v \in X_1 : N_B(v) \cap X_2 = \{u_i : i \in A\}\}$ has order $x_A = |V_A|$, and define weight totals $w_r = \sum_{|A| = r} x_A$ (so $\sum_r w_r = n$ and $e_B(X_1, X_2) = \sum_i b_i = \sum_r r w_r$). Note $V_{\emptyset} = \emptyset$ when $k = 4$ (as $X_2$ is a red $K_4$).

### 5.1 Mod-4 Minimality Caps and the Even-$n$ Blue-Clique Top Theorem
Set $D = -\Psi_{\lambda_2}(X_1, X_2; H_1) \ge 0$. Modulo $4$, every term of $\Psi_{\lambda_2}$ vanishes except $-(n + 2k)^2 \equiv -(n \bmod 2)$ and $-2h_1$, so $D \equiv (n \bmod 2) + 2(h_1 \bmod 2) \pmod 4$.
- **Unmarked ($h_1 = 0$):** Write $D = 4\,\mathrm{slack} + (n \bmod 2)$ with $\mathrm{slack} \in \mathbb{Z}_{\ge 0}$.
- **Marked ($h_1 \ge 1$):** Dropping one mark increases $\Psi_{\lambda_2}$ by $+2$ and must make it positive, forcing $D \in \{0, 1\}$, hence **$D = n \bmod 2$ ($\mathrm{slack} = 0$) and $h_1$ even** ($h_1 \in \{2, 4, 6, 8, 10, 12\}$ by Theorem 1(1)).

Write $r = \lfloor n/2 \rfloor$ and $\mu_v = \mathbf{1}[v \in H_1]$. Checking $\Psi_{\lambda_2}(S') \pmod 4$ after proper deletions gives:

**Lemma 5.1 (Exact Mod-4 Minimality Caps).**
1. *(Single light deletion.)* *For every $v \in V_A \subseteq X_1$,*
   $$d_{X_1}(v) + 2|A| \le r + k - 3 - \mathrm{slack} + \mu_v, \qquad d_S(v) \le r + k - 3 - \mathrm{slack} + \mu_v - |A|. \tag{6}$$
2. *(Heavy-subset deletion.)* *For every nonempty $S_0 \subseteq X_2$ of size $t$, deleting $S_0$ preserves $n \bmod 2$ and $h_1 \bmod 2$, forcing $\Psi' \ge 4 - (n \bmod 2)$ and hence*
   $$8 \sum_{i \in S_0} b_i \le 4t(n + 2k - t) - (892 - 4\lambda_2) t - 4 - 4\,\mathrm{slack}. \tag{7}$$
   *In particular ($t = 1$), $b_i \le \lfloor (4n + 8k - (896 - 4\lambda_2) - 4 - 4\,\mathrm{slack})/8 \rfloor$.*
3. *(Even-$n$ Blue-Clique Top Theorem for light marks.)* *When $h_1 \ge 2$ (even) and $n$ is even, let $T = \{v \in H_1 : d_{X_1}(v) + 2|A(v)| = n/2 + k - 2\}$. Deleting any red pair $\{v_1, v_2\} \subseteq H_1$ preserves both $n \bmod 2 = 0$ and $h_1 \bmod 2 = 0$, forcing $\Psi' \ge 4$ and hence $(d_{X_1}(v_1) + 2|A_1|) + (d_{X_1}(v_2) + 2|A_2|) \le n + 2k - 5$. Consequently **$T$ is a blue clique ($|T| \le 4$)**, and summing over $X_1$ gives*
   $$2 e_B(S) \le \left(\frac{n}{2} + k - 3\right) n + \min(4, h_1). \tag{8}$$

*Proof.* Deleting $v \in V_A$ changes $\Psi$ by $-4 d_{X_1}(v) - 8|A| + 2(n + 2k) - 9 + 2\mu_v$. For $\mu_v = 0$, $n - 1$ flips parity while $h_1$ stays even, so $\Psi' \ge 3 + (n \bmod 2)$, giving $\Psi' - \Psi \ge 3 + 2(n \bmod 2) + 4\,\mathrm{slack}$; rearranging yields (6). For $\mu_v = 1$ ($\mathrm{slack} = 0$), $h_1 - 1$ is odd so $\Psi' \ge 1 + (n \bmod 2)$ and $\Psi' - \Psi \ge 1 + 2(n \bmod 2)$, again yielding (6). Deleting $S_0 \subseteq X_2$ changes $\Psi$ by $-8\sum_{i \in S_0} b_i + 4t(n + 2k - t) - (892 - 4\lambda_2)t$, which must be $\ge (4 - (n \bmod 2)) + 4\,\mathrm{slack} + (n \bmod 2) = 4 + 4\,\mathrm{slack}$, giving (7). Deleting a red pair $\{v_1, v_2\} \subseteq H_1$ at even $n$ changes $\Psi$ by $-4[(d_{X_1}(v_1) + 2|A_1|) + (d_{X_1}(v_2) + 2|A_2|)] + 4n + 8k - 16 \ge 4$, forcing any two vertices of $T$ to be blue-adjacent; since $T$ is blue-$K_5$-free, $|T| \le 4$, and at most $|T| \le \min(4, h_1)$ vertices of $X_1$ attain $d_{X_1}(v) + 2|A(v)| = n/2 + k - 2$ while all others satisfy $\le n/2 + k - 3$, giving (8). $\square$

### 5.2 Universal Heavy Blue-$K_4$ Exclusion, $R(3, 3) = 6$ Cell Collapse, and `slack >= 1` Blue-$K_4$-Freeness

**Lemma 5.2 (Blue-$K_4$ Exclusion and Cell Collapse).**
1. *(Heavy blue-$K_4$ exclusion.)* *Let $Q = \{u_i, v_1, v_2, v_3\} \subseteq S$ be a blue $K_4$ containing $u_i \in X_2$ with $m_Q = |Q \cap H_1| \le 3$. Comparing (5) ($q_2 = 1$) with (6)–(7) forces*
   $$b_i + 3(r + k - 4 - \mathrm{slack}) + m_Q \ge 2n + 2k - 9 + k_Q + \sum_{t=1}^3 (|A(v_t)| - 1). \tag{9}$$
   *In particular, NO heavy vertex lies in any blue $K_4$—so every $B_{u_i}$ is **blue-triangle-free** ($B_{u_i} \in \mathcal{R}(3, 5, b_i)$, $b_i \le 13$)—in all of the following cases:*
   - *unmarked ($m_Q = 0$) at $\lambda_2 \in \{216, 217\}$: all $k \in \{1, 2, 3\}$ (all $n$) and $k = 4$ (odd $n$, or any $u_i$ with $b_i \le n/2 - 2$ at even $n$);*
   - *light-marked ($m_Q \le 3$) at $\lambda_2 = 212$: ALL $k \in \{1, 2, 3\}$ (all $n$, both odd and even!).*
2. *($R(3, 3) = 6$ cell collapse.)* *Whenever $B_{u_j}$ is blue-triangle-free, every cell $V_A \subseteq B_{u_j}$ with $c = k - |A|$ red heavy neighbours has no blue $K_3$ and no red $K_{5 - c}$, so $x_A \le R(3, 5 - c) - 1$ and $e_B(V_A)$ obeys exact $(3, 5 - c)$ edge bounds. In particular, at $k = 3$ (unmarked $\lambda_2 \le 217$, or marked $\lambda_2 \le 212$), $|V_{001}|, |V_{010}|, |V_{100}| \le 5$ ($w_1 \le 15$) and $|V_{000}| \le 4$ ($w_0 \le 4$); at $k = 2$, $|V_{01}|, |V_{10}| \le 8$ and $|V_{00}| \le 13$; and for all $k = 4$, $\{u_i\} \cup V_{\{u_i\}}$ is a blue clique, forcing $|V_{\{u_i\}}| \le 3$ always ($w_1 \le 12$) and $|V_{\{u_i\}}| \le 2$ whenever $B_{u_i}$ is blue-triangle-free.*
3. *(Universal $\mathrm{slack} \ge 1$ Blue-$K_4$-Free Theorem.)* *For unmarked $\lambda_2 \le 217$ with $\mathrm{slack} \ge 1$, comparing (5) with (6)–(7) rules out every blue $K_4$ in $S$ for $k \in \{1, 2, 4\}$ (all $n$) and for $k = 3$ (odd $n$, or even $n$ with $\mathrm{slack} \ge 2$). Hence $S$ is blue-$K_4$-free ($s \le 24$, $e_B(S) \ge m(s)$, and every $R_{u_i} \in \mathcal{R}(4, 4, r_i)$ with $r_i \le 17$). At $k = 3$, even $n$, $\mathrm{slack} = 1$, the only possible blue $K_4$ is $V_{000}$ itself ($|V_{000}| = 4, k_Q = 0$).*

*Proof.* Immediate from substituting (6)–(7) into (5). For $k = 3$, $\lambda_2 = 212$, $m_Q \le 3$: $b_i \le \lfloor (n - 7)/2 \rfloor$, so the LHS of (9) is at most $\lfloor (n - 7)/2 \rfloor + 3\lfloor n/2 \rfloor \le 2n - 4 < 2n - 3$, proving blue-triangle-freeness of every $B_{u_i}$ even under full light marking. For (3), at $q_2 = 0$, (5) vs. (6) requires $2k - 4\,\mathrm{slack} \ge 2 + 2(n \bmod 2) + k_Q + \sum_{v \in Q} |A(v)|$, which fails for $k \in \{1, 2\}$, fails for $k = 4$ because $|A(v)| \ge 1$ gives $\sum |A(v)| \ge 4$, and for $k = 3$ forces even $n$, $\mathrm{slack} = 1$, $k_Q = 0$, and $Q = V_{000}$. $\square$

### 5.3 Five Exact Cross-Edge and $k_Q$-Ceiling Lemmas

**Lemma 5.3 (Cross-Degree, Red-Triangle-Free Cell-Pair, Mantel/Red-Matching, Marked Cross-Edge, and $k_Q$-Ceiling Laws).**
1. *(Heavy–light cross-degree.)* *For every $u_i \in X_2$, since $u_i$ is red to the other $k - 1$ vertices of $X_2$ and $d_R(u_i) = 20$, we have $r_i \le 21 - k$. For every $v \in V_A \subseteq B_{u_i}$, the blue edge $u_i v$ ($d_B(u_i) = 24, d_B(v) = 23$) satisfies $C_B(u_i, v) - C_R(u_i, v) = 2$; since $C_B \le 13$, we have $C_R \le 11$, and the $k - |A|$ vertices of $X_2 \setminus A$ are common red neighbours of $u_i$ and $v$ disjoint from $R_{u_i}$. Hence $d_{R_{u_i}}^B(v) \ge r_i - 11 + k - |A|$ and $e_B(V_A, R_{u_i}) \ge x_A \max(0, r_i - 11 + k - |A|)$.*
2. *(Red-triangle-free cell-pair cross-edge bound.)* *If disjoint cells $V_A, V_B \subseteq R_{u_i} \cap R_{u_j}$ ($i \neq j$) and $V_B$ is blue-triangle-free, then for every $v \in V_A$, $N_R(v) \cap V_B$ is a blue clique inside $V_B$, hence $|N_R(v) \cap V_B| \le 2$. Thus*
   $$e_B(V_A, V_B) \ge |V_A| \max(0, |V_B| - 2), \tag{10}$$
   *and whenever $V_A$ is a blue $K_4$, no vertex of $V_B$ sees all $4$ vertices of $V_A$ in blue, so $e_B(V_A, V_B) \le 3|V_B|$.*
3. *(Mantel and red-matching cross-edge bounds at $k = 2$.)* *Let $V_0 = V_{00} = R_{u_1} \cap R_{u_2}$ ($x_0 = |V_0|$) and $V_a \subseteq R_{u_j} \cap B_{u_i}$ ($a \in \{1, 2\}$, blue-triangle-free, order $x_a$, $e_a = e_B(V_a)$). Then:*
   - *(Mantel subset bound)* *For every $v \in V_0$, $N_R(v) \cap V_a$ is red-triangle-free (else $\{u_j, v\} \cup K_3^R = K_5^R$) and blue-triangle-free ($\subseteq V_a$), so $|N_R(v) \cap V_a| \le t_{\max}(x_a, e_a) := \min\bigl(5,\; \max\{t \le x_a : t_B(t) \le e_a\}\bigr)$ where $t_B(t) = \binom{t}{2} - \lfloor t^2/4 \rfloor$, giving $e_B(V_0, V_a) \ge x_0(x_a - t_{\max}(x_a, e_a))$.*
   - *(Two-sided red-matching bounds)* *Any red edge $xy \subseteq V_a$ has at most $4$ common red neighbours in $V_0$ (a blue clique); any red edge $xy \subseteq V_0$ has at most $2$ common red neighbours in blue-triangle-free $V_a$. Since $\nu_R(V_a) \ge \lfloor (x_a - 1)/2 \rfloor$ for $x_a \ge 3$ (and $\nu_R = 1$ when $x_a = 2, e_a = 0$) and $\nu_R(V_0) \ge \lceil (x_0 - 4)/2 \rceil$ (as $\alpha_R(V_0) \le 4$),*
     $$e_B(V_0, V_a) \ge \max\Bigl(\nu_R(V_a)\max(0, x_0 - 4),\; \Bigl\lceil \frac{x_0 - 4}{2} \Bigr\rceil \max(0, x_a - 2)\Bigr). \tag{11}$$
4. *(Marked cross-edge bound.)* *For any red-triangle-free mark set $H_1 = H_0 \sqcup H_b$ ($|H_0| = m_0, |H_b| = m_1$), every $v \in H_b$ has $N_R(v) \cap H_0$ a blue clique ($\le 4$), so $d_B(v, H_0) \ge m_0 - 4$.*
5. *(Universal $k_{Q, V_0}$ and $y_v$ blue-$K_4$ cross-edge bound.)* *For any $V_0 = V_{00} \in \mathcal{R}(3, 5, x_0)$ (in red edges) inside a minimal violation with light cap $c_0 = r + k - 3 - \mathrm{slack}$, writing $y_v = d_{X_1 \setminus V_0}^B(v) \in [0, c_0 - d_{V_0}^B(v)]$ for each $v \in V_0$, (5) requires for every blue $K_4$ $Q \subseteq V_0$:*
   $$\sum_{v \in Q} y_v \ge 2s - 10 + k_{Q, V_0} - \sum_{v \in Q} d_{V_0}^B(v), \tag{12}$$
   *where $k_{Q, V_0} = |\{w \in V_0 \setminus Q : |N_B(w) \cap Q| = 3\}|$. Exhaustive inspection of $\mathcal{R}(3, 5, x_0)$ shows every graph at $x_0 = 13, 12, 11$ contains a blue $K_4$ with $k_{Q, V_0} \ge 4, 3, 2$ respectively.*

*Proof.* Parts (1)–(4) follow directly from $R(5, 5)$-freeness and Mantel's theorem ($e_B(T) \ge \binom{t}{2} - \lfloor t^2/4 \rfloor$ on a $t$-vertex red-triangle-free set). For (5), $k_Q \ge k_{Q, V_0}$ holds monotonically since $V_0 \subseteq S$, and $\sum_{v \in V_0} y_v = e_B(V_0, X_1 \setminus V_0)$; the $k_{Q, V_0}$ minima on $\mathcal{R}(3, 5, 11..13)$ ($105, 12, 1$ graphs) are checked directly in `verify_all.py`. $\square$

---

## 6. Proofs of Theorems 3 and 4: Exact Zero-Float Closure Across $k = 1, 2, 3, 4$

For every $n = 0$ and $k \in \{1..4\}$, $\Phi_{217, \lambda_2}(0, k) = 4k(223 - \lambda_2 - k) > 0$ for all $\lambda_2 \le 218$. Thus any minimal violation has $n \ge 1$. Substituting Theorem 2 ($4 e_B(S) \ge 4 g_{n+k} = (n+k)(n+k-8) + 16 - ((n+k)\bmod 2)$ for $s = n + k \ge 17$) directly into $\Psi_{\lambda_2} = 4 e_B(S) + 4 e_B(X_1, X_2) - (n + 2k)^2 + 8n + (892 - 4\lambda_2)k - 2h_1 \le -4\,\mathrm{slack} - (n \bmod 2)$ yields the four **weight-profile invariants** (with $h_1 = 0$ in Theorem 3 and $\mathrm{slack} = 0$, $h_1 \in \{2,4,6,8,10,12\}$ in Theorem 4):
$$\begin{aligned}
k = 1\ (n \ge 16):&\quad r_1 - b_1 \ge 14 + 2(217 - \lambda_2) + 2\,\mathrm{slack} + (n \bmod 2) - h_1,\\
k = 2\ (n \ge 15):&\quad w_0 - w_2 \ge 9 + 2(217 - \lambda_2) + \mathrm{slack} - h_1/2,\\
k = 3\ (n \ge 14):&\quad 3w_0 + w_1 - w_2 - 3w_3 \ge 18 + 6(217 - \lambda_2) + 2\,\mathrm{slack} + (n \bmod 2) - h_1,\\
k = 4\ (n \ge 13):&\quad w_1 - w_3 - 2w_4 \ge 8 + 4(217 - \lambda_2) + \mathrm{slack} - h_1/2.
\end{aligned} \tag{13}$$

### 6.1 Complete Proof of Theorem 3 (Unmarked $\lambda_2 = 216$ for All $k \in \{1..4\}$, and $\lambda_2 = 217$ for $k = 1$)

- **$k = 4$ at $\lambda_2 = 216$ (pure analytic closure for all $n \ge 1$):**
  * For $n \in \{1,\dots,7\}$: since $V_{0000} = \emptyset$, $e_B(X_1, X_2) \ge n$ and $e_B(S) \ge g_{n+4}$, giving $\Phi_{217, 216}(n, 4) \ge 4 g_{n+4} + 4n - n^2 - 8n + 48 \ge 15 > 0$.
  * For $n \ge 13$: (13) yields $w_1 - w_3 - 2 w_4 \ge 12 + \mathrm{slack} \ge 12$, so $e_B(X_1, X_2) = 2n - (w_1 - w_3 - 2w_4) \le 2n - 12$, forcing $\min_i b_i \le \lfloor n/2 \rfloor - 3$. For that heavy vertex $u_4$, $b_4 + 3\lfloor n/2 \rfloor \le 2n - 3 < 2n - 1$ violates (9), making $B_{u_4}$ blue-triangle-free and hence $|V_{\{u_4\}}| \le 2$ (Lemma 5.2(2)). Since $|V_{\{u_i\}}| \le 3$ for $i \in \{1, 2, 3\}$, we obtain $w_1 \le 3 + 3 + 3 + 2 = 11 < 12 \le w_1$, a contradiction.
  * For $n \in \{8, 9, 10, 11, 12\}$: $\Phi_{217, 216} \le -(n \bmod 2)$ and $e_B(S) \ge g_{n+4}$ give $e_B(X_1, X_2) \le (5, 7, 9, 11, 13)$, forcing $w_1 \ge 2n - e_B(X_1, X_2) \ge 11$ in every case; for odd $n \in \{9, 11\}$ all $B_{u_i}$ are blue-triangle-free so $w_1 \le 8 < 11$; for $n = 8$, $w_1 \le n = 8 < 11$; for $n \in \{10, 12\}$, any heavy vertex in a blue $K_4$ needs $b_i \ge n/2 - 1 \in \{4, 5\}$, which at most two heavy vertices can attain under $\sum b_i \le (9, 13)$, forcing $w_1 \le 3 + 3 + 2 + 2 = 10 < 11$, contradiction.

- **$k = 3$ at $\lambda_2 = 216$:** By Lemma 5.2(2), $w_0 \le 4$ and $w_1 \le 15$, so (13) caps $w_2 + 3 w_3 \le 3 - 2\,\mathrm{slack} - (n \bmod 2)$ and $n \le 22$ for $n \ge 14$. Combining the Venn region bounds, Theorem 2 on all subsets of $X_2$, Lemma 5.2(3) ($\mathrm{slack} \ge 1$), odd-$n$ top deletion on $V_{000}$, and Lemma 5.3(2) ($e_B(V_{000}, V_{\{u_j\}}) \ge x_0 \max(0, x_j - 2)$) produces **zero** feasible Venn profiles across all $n \in \{1..42\}$, certified by $30$ exact integer Farkas duals in `verify_all.py`.

- **$k = 1$ at $\lambda_2 = 216$ and $\lambda_2 = 217$:** At $\lambda_2 = 216$, every $(n, \mathrm{slack}, r_1, b_1)$ is refuted directly by scalar bounds or $11$ exact integer Venn duals (zero surviving cells). At $\lambda_2 = 217$, the same bounds together with odd-$n$ blue-$K_4$-freeness (Lemma 5.2(1) and (5) at $k = 1$: $2n - 8 > 2n - 10$) and $20$ exact integer Venn duals eliminate every cell except $(n, k) = (12, 1)$ ($r_1 = 12, b_1 = 0, e_B = 19, \Delta \le 4$) and $(14, 1)$ ($r_1 = 13, b_1 = 1, e_B(R_{u_1}) \in \{25, 26\}, e_B(S) = 29, \Delta \le 5$). For $(12, 1)$, since every $(4, 4, 12)$-graph has at least $20$ edges, $R_{u_1}$ must contain a blue $K_4$ $Q$ whose vertices all have degree $4$ and $k_Q = 0$ by (5); removing $Q$ leaves an $8$-vertex red-$K_4$-free, blue-$K_5$-free graph of size $9$ and $\Delta \le 4$ (complement in `r458.g6`, $14$ graphs). Testing all $4{,}620$ blue-$K_4$ restorations from `r458.g6` (and independently all $351$ `geng`-generated $(13, 19, \Delta \le 4)$ graphs across $2{,}756$ root orbits) yields **zero** clean completions with an isolated heavy vertex $u_1$ satisfying $\Delta \le 4$ and (5). For $(14, 1)$, $R_{u_1}$ belongs to the $12$ graphs of `r4513.{52,53}.g6` (complemented), generating $1{,}508$ degree-$\{2, 3\}$ single-vertex attachments ($e_B(X_1) \le 28$), of which **zero** satisfy $\Delta \le 5$, $(5, 5)$-freeness, and (5).

- **$k = 2$ at $\lambda_2 = 216$:** Applying the exact integer Venn LP together with Lemma 5.2(3) ($\mathrm{slack} \ge 1$), odd-$n$ red-triangle-free top deletion on $V_{00}$ (Paper 50 Sec. 6: since $V_{00} = R_{u_1} \cap R_{u_2}$ is automatically red-triangle-free and every blue $K_4$ lies in $V_{00}$ with $k_Q = 0$ and degree $d = (n - 3)/2$, deleting $a \in \{0, 1, 2, 3\}$ tops leaves $\le e_B(S) - (0, d, 2d, 3d-1)_a$ edges on $s - a$ blue-$K_4$-free vertices), and Lemma 5.3(3) (Mantel + two-sided red-matching cuts over integer $(e_1, e_2)$) certifies infeasibility for every cell except four even-$n$ cells with $\mathrm{slack} = 0$ and $e_B(S) = g_{n+2}$:
  1. **$n = 22$ ($x = [11, 5, 6, 0]$):** Exact integer Venn dual forces $e_B(R_{u_1}) \le 57$, i.e. $e_R(R_{u_1}) \ge 79 = E(4, 5, 17)$, pinning $R_{u_1}$ to the unique graph in `r4517.79.g6`. Exact branch-and-bound verifies that `r4517.79.g6` contains **zero** $11$-vertex red-triangle-free induced subgraphs (maximum order $10$), contradicting $|V_{00}| = 11$.
  2. **$n = 14$ ($x = [10, 2, 2, 0]$, $e_0 \in \{25, 26, 27\}$) and $n = 20$ ($x = [11, 4, 5, 0]$, $e_0 \in \{33, 34, 35\}$; and $x = [12, 4, 4, 0]$, $e_0 = 42$):** Across all $16$ graphs of $\mathcal{R}(3, 5, 10)$ ($e_R \in \{18, 19, 20\}$), all $18$ graphs of $\mathcal{R}(3, 5, 11)$ ($e_R \in \{20, 21, 22\}$), and both graphs of $\mathcal{R}(3, 5, 12)$ ($e_R = 24$), combining the Venn LP with the $y_v$ blue-$K_4$ system (12) yields an exact integer Farkas refutation on every single graph (forcing the minimum of $\sum_{v \in V_0} y_v$ under (12) above the Venn LP maximum of $e_B(V_0, V_1 \cup V_2)$, or refuting (12) directly).
  3. **$n = 18$ ($x = [11, 3, 4, 0]$, $e_0 \in \{33, 34\}$, $e_B(X_1) = 57$):** The $4$ graphs of $\mathcal{R}(3, 5, 11)$ at $e_0 = 34$ ($e_R = 21$) are refuted by exact integer Farkas duals of (12) (`min >= 20 > 16 = LP_max`). On the unique remaining graph `Js`@IStU`w?` at $e_0 = 33$ ($e_R = 22$, $6$-regular in blue), exact integer Farkas pricing of (12) certifies $e_{01} + e_{02} = \sum_{v \in V_0} y_v \ge 22$. Since $e_B(X_1) = 57$, this forces $e_1 + e_2 + e_{12} = 57 - 33 - (e_{01} + e_{02}) \le 2$. Because $V_2$ has order $4$ and is red-$K_4$-free, $e_2 \ge 1$, leaving only four integer triples $(e_1, e_2, e_{12}) \in \{(0, 1, 0), (0, 1, 1), (0, 2, 0), (1, 1, 0)\}$:
     - If $e_{12} = 0$, every edge between $V_1$ and $V_2$ is red. For $(0, 1, 0)$ and $(0, 2, 0)$, $V_1$ is a red triangle and $V_2$ has $\ge 4$ red edges, forming a red $K_5$; for $(1, 1, 0)$, $V_2$ has $5$ red edges on $4$ vertices (containing a red triangle) and $V_1$ has $2$ red edges, again forming a red $K_5$.
     - If $(e_1, e_2, e_{12}) = (0, 1, 1)$, $V_1$ is a red triangle and the single blue edge between $V_1$ and $V_2$ touches at most one vertex $w \in V_2$; the remaining $3$ vertices $V_2 \setminus \{w\}$ still induce at least $5 - 3 = 2$ red edges (pick one, $xy$), so $V_1 \cup \{x, y\}$ is a red $K_5$.

This completes the proof of Theorem 3. $\square$

### 6.2 Complete Proof of Theorem 4 (Light-Marked $\lambda_2 = 212$ for All $k \in \{1..4\}$)

If $h_1 = 0$, Theorem 3 gives $\Psi_{212}(X_1, X_2; \emptyset) = \Phi_{217, 216}(X_1, X_2) + 16k > 0$. Thus assume $h_1 \in \{2, 4, 6, 8, 10, 12\}$ even and $D = n \bmod 2$ ($\mathrm{slack} = 0$).
- **$k = 4$ (even at $\lambda_2 = 214$!):** For $n \ge 13$, (13) at $\lambda_2 \le 214$ with $h_1 \le 12$ gives $w_1 - w_3 - 2 w_4 \ge 8 + 12 - 6 = 14 > 12 \ge w_1$ (Lemma 5.2(2)), immediate contradiction. For $n \le 12$, comparing $e_B(X_1, X_2) \ge 2n - \min(12, n)$ with Theorem 2 and (7) rules out every $(n, h_1)$ directly.
- **$k = 3$ at $\lambda_2 = 212$:** By Lemma 5.2(1)–(2), every $B_{u_i}$ is blue-triangle-free even under full light marking, so $w_0 \le 4$ and $w_1 \le 15$. Comparing $e_B(X_1, X_2) \ge (n - w_0) + \max(0, n - w_0 - 15)$ with $\min\bigl(\text{(7)},\; 3 b_{\max},\; (\mathrm{RHS} - 4 g_{n+3})/4\bigr)$ and (8) at even $n$ eliminates every $(n, h_1)$ by scalar integer arithmetic (`0` surviving cells).
- **$k = 2$ at $\lambda_2 = 212$:** By Lemma 5.2(1)–(2), $B_{u_1}, B_{u_2}$ are blue-triangle-free ($b_i \le 13$, $x_1, x_2 \le 8$, $|H_1 \cap V_a| \le 5$ for $a > 0$), and $|T| \le \min(4, h_1)$ at even $n$ (Lemma 5.1(3)). Combining the Venn edge bounds, Theorem 2, $e_B(X_1) \ge e_B(H_1) \ge \min e(\mathcal{R}(5, 3, h_1))$, Lemma 5.1(1)–(3), and Lemma 5.3(1), (3) leaves **zero** surviving profiles across all $n \in \{1..43\}$ and all even $h_1 \le 12$, certified by $23$ exact integer Farkas duals.
- **$k = 1$ at $\lambda_2 = 212$:** Since $B_{u_1}$ is blue-triangle-free, $m_1 = |H_1 \cap B_{u_1}| \le 5$ ($R(3, 3) = 6$), and $m_0 = h_1 - m_1 \le r_1$. By Lemma 5.3(1) and (4), $e_B(R_{u_1}, B_{u_1}) \ge m_1 \max(0, m_0 - 4, r_1 - 11) + (b_1 - m_1)\max(0, r_1 - 11)$, and any mark in $B_{u_1}$ obeys $\max(0, m_0 - 4, r_1 - 11) \le r - 3$. Moreover, at odd $n$ with $m_0 \le 1$, (5) vs. (6) forbids every blue $K_4$ in $S$. Exact integer scalar arithmetic eliminates every $(n, h_1, r_1, b_1, m_0, m_1)$ except three singleton cases:
  1. **$(n = 14, h_1 = 10, r_1 = 13, b_1 = 1, m_0 = 10, m_1 = 0)$:** Forces $e_B(X_1) = 28$ and $e_B(R_{u_1}, B_{u_1}) \ge 2$, hence $e_B(R_{u_1}) \in \{25, 26\}$, i.e. $e_R(R_{u_1}) \in \{52, 53\}$. Exact branch-and-bound over all $12$ graphs in `r4513.{52,53}.g6` proves every graph has maximum red-triangle-free order $9 < 10 = m_0$.
  2. **$(n = 15, h_1 = 10, r_1 = 14, b_1 = 1, m_0 = 10, m_1 = 0)$:** Forces $e_B(X_1) = 34$ and $e_B(R_{u_1}, B_{u_1}) \ge 3$, hence $e_B(R_{u_1}) = 31$ ($e_R = 60$, the unique graph in `r4514.60.g6`) and $e_B(R_{u_1}, B_{u_1}) = 3$. Exhausting all $\binom{14}{3} = 364$ degree-$3$ single-vertex attachments yields **zero** clean completions satisfying the degree caps ($\Delta \le 6$) and Eq. (5).
  3. **$(n = 20, h_1 = 12, r_1 = 16, b_1 = 4, m_0 = 12, m_1 = 0)$:** Forces $e_B(X_1) = 68$, $e_B(R_{u_1}) \ge 48$, $e_B(B_{u_1}) \ge 0$, and $e_B(R_{u_1}, B_{u_1}) \ge 20$, hence equality in all three: $e_R(R_{u_1}) = 72$ (`r4516.72.g6`, $5$ graphs). Three of the $5$ graphs in `r4516.72.g6` have maximum red-triangle-free order $10 < 12$. Both remaining graphs (`#0` and `#1`) decompose into the blue-disjoint union $R_{u_1} = Q \sqcup H_0$ of a blue $K_4$ $Q$ (vertices of internal blue degree $3$, zero blue edges to $H_0$) and a $12$-vertex red-triangle-free graph $H_0$. Each vertex $w \in B_{u_1}$ has at most $3$ blue neighbours in $Q$, and any $w$ with $3$ blue neighbours in $Q$ also increments $k_Q$ by $+1$; hence each $w \in B_{u_1}$ contributes at most $2$ to $\sum_{v \in Q} d_S(v) - k_Q$, yielding
     $$\sum_{v \in Q} d_S(v) - k_Q \le 4 \cdot 3 + 2 b_1 = 12 + 8 = 20 < 32 = 2(21) - 10,$$
     contradicting (5).

Finally, since every $(4, 5, 21)$-graph has at most $107$ edges [1], marking every eligible light sender ($q_v = 107$) gives $q_v - \mathbf{1}[v \in H_1] = \min(q_v, 106)$. Summing $\Psi_{212}(X_1, X_2; H_1(X)) + \Psi_{212}(Y_1, Y_2; H_1(Y)) > 0$ via Lemma 2.1(3) (with at least one side nonempty for any irregular $G$) establishes Theorem 4(2). $\square$

---

## 7. Quantitative Impact on Joint Link-Space Root Selection

Theorems 1, 3, and 4 sharpen unconditional irregular root selection at order $45$ on **both** sender strata simultaneously:
- **Light-sender stratum ($d_{\mathrm{maj}} = 23$, $d_{\mathrm{min}} = 21$):** By Theorem 4(2), Paper 50's simultaneous selection $p_v \ge 112$ and $L_v \ge 218$ now survives **without** assuming $\Delta \le 23$. As measured in Paper 50 [7, Sec. 7] on the $5{,}557{,}203$-graph deletion deck of `r45_24.g6`, this removes all $878{,}005$ links at $p_v = 111$ ($17.31\%$ of the $5{,}071{,}192$ deck types with $p_v \ge 111$).
- **Heavy-sender stratum ($d_{\mathrm{maj}} = 24$, $d_{\mathrm{min}} = 20$):** Across the complete $352{,}366$-graph catalogue `r45_24.g6` ($p_u \in [116, 132]$) paired with $\mathcal{R}(4, 5, 20)$ ($q_u \in [68, 100]$ [1]), Table 3 quantifies the exact deck filtering at our three certified thresholds ($L_u \ge 213$ from Theorem 4, $L_u \ge 217$ from Theorem 3, and $L_u \ge 218$ for $k, \ell \le 1$ from Theorem 3), together with Theorem 1(3)'s unconditional bound $h_2 \le 2$ on `r4520.100` occurrences.

| Threshold (Theorem) | `r45_24` links eliminated ($p_u + 100 < L_{\min}$) | Pinned to unique `r4520.100` ($1$ graph) | Pinned to `r4520.{99,100}` ($823$ graphs) | Pinned to `r4520.{98..100}` ($305{,}671$ graphs) | Lower $q_u$-range cut at modal $p_u = 123$ |
|---|---:|---:|---:|---:|---|
| $L_u \ge 213$ (Thm. 4, marked) | $0$ | $0$ | $0$ | $0$ | $q_u \in [90, 100]$ (removes $q_u \le 89$) |
| $L_u \ge 217$ (Thm. 3, unmarked) | $9$ ($p_u = 116$) | $90$ ($p_u = 117$) | $806$ ($p_u = 118$) | $4{,}358$ ($p_u = 119$) | $q_u \in [94, 100]$ (removes $q_u \le 93$) |
| $L_u \ge 218$ (Thm. 3, $k,\ell \le 1$) | $99$ ($p_u \le 117$) | $806$ ($p_u = 118$) | $4{,}358$ ($p_u = 119$) | $16{,}346$ ($p_u = 120$) | $q_u \in [95, 100]$ (removes $q_u \le 94$) |

*Table 3: Joint $(p_u, q_u)$ filtering impact on $\mathcal{R}(4, 5, 24)$ (`352,366` graphs) and $\mathcal{R}(4, 5, 20)$ ($q_u \in [68, 100]$). As in Paper 50, these are root-selection reductions rather than bans on smaller links elsewhere in the host.*

Two clean open questions remain: (i) whether Theorem 3's unmarked threshold can be raised from $\lambda_2 = 216$ to the sharp ceiling $\lambda_2 = 217$ across $k \in \{2, 3, 4\}$ (closing the finite residual cells at orders $s \le 31$), and whether Theorem 4's light-marked threshold can be pushed above $\lambda_2 = 212$; and (ii) independent of all sender-density methods, the balanced $22$-regular case ($X = Y = \emptyset$) remains the central open barrier to $R(5, 5) \le 45$.

---

## Appendix A. Positive Controls, Certificate Inventory, and Independent Reproduction

### A.1 Positive-Control Suite and Sampled UBSan Scope

Every algebraic identity, combinatorial cut, and C++20 capacity rule used in Theorems 1–4 was verified on realized Ramsey colourings before running exclusions (`0` violations across all suites):

| Control Suite | Scope | Checks | Violations |
|---|---|---:|---:|
| **Python algebraic & structural controls** (`42` laws total, `controls.py`) | All $656$ `Cat42` colourings ($328$ pairs), $50$ synthetic $K_{45}$ degree-sequence graphs across all $7$ $(n, k)$ strata, and exhaustive parameter domains | **$1{,}525{,}102$** | **$0$** |
| — Weighted receipt identity & cross-sign cancellation (`8` laws) | `Cat42` + $50$ synthetic $K_{45}$ graphs | $309{,}379$ | $0$ |
| — Blue-$K_4$ Eq. (5), slack exclusions, & parity caps (`10` laws) | `Cat42` + exhaustive $(n, k, \lambda_2, \mathrm{slack})$ domains | $790{,}727$ | $0$ |
| — Venn cell orders/edges, blue-triangle-free $B_{u_i}$, & cross-degree (`12` laws) | `Cat42` + $N = 45$ reductions | $219{,}549$ | $0$ |
| — Mantel, red-matching, cell-pair, marked cross, & red-$K_5$ laws (`12` laws) | `Cat42` + exhaustive $(e_1, e_2, e_{12})$ triples | $205{,}447$ | $0$ |
| **C++20 triad/mixed-triple host completions** (`controls`) | $20$ realized red triangles + $20$ mixed triples from `Cat42` ($d_R \in [17, 24]$, max $133$ nodes, $0.053\,\mathrm{s}$) | $40$ | $0$ |
| **C++20 ABB capacity rules** (`abb-controls`, `138` rules) | All $656$ `Cat42` colourings ($282{,}408$ pairs & $876{,}260$ triangles per colour; $37{,}781$ marked blue pairs, $0.039\,\mathrm{s}$) | $138$ rules / $656$ graphs | $0$ |

**Sampled UBSan scope (Theorem 1):** Full exhaustive C++20 sweeps (`triad`, `abb`, `heavy`, `mixed`) ran with GCC 13.3.0 `-O3 -std=c++20 -Wall -Wextra -pedantic`. Undefined-behavior and bounds-checked builds (`-fsanitize=undefined -fno-sanitize-recover=undefined -D_GLIBCXX_ASSERTIONS`, plus `-DAUDIT_TRIAD_SCREEN` comparing the fast clique screen against full clique scans) passed with zero errors on: all $40$ `Cat42` controls, all $656$ `abb-controls` colourings, the first $2$ light-triad root orbits ($648$ maps per range $[21, 23]$ and $[20, 24]$), the first $4$ ABB pointed links ($168$ pair maps, $99{,}948$ third-link maps per range), ABB points $750$–$788$ ($19$ narrow and $18$ wide complete placements reaching final propagation), the first heavy-triad orbit ($32$ maps), the first mixed-triad heavy orbit ($15{,}220$ maps), and SAT export of both mixed residual maps.

### A.2 Exact Certificate Inventory and Replay Timings

The supplementary archive `supplement.zip` (`291,702 B` compressed, `395,091 B` ZIP-expanded, `1,333,342 B` with nested gzip files expanded, deterministic SHA-256 `140db396aa82c7e84fb2333f01bb13a98a3a8c98906e7ed28172abaa3e6d5fa9`) bundles all bare-stdlib Python 3.11+ certificates (`16,187 B` compressed total), the clean-room C++20 verifier, all $3$ plain $[20, 24]$ residual ledgers, and all $29$ trimmed DRAT proofs (`drat-trim -l`, `175,197 B` gzip-compressed in total, each independently returning `s VERIFIED` directly against the regenerated full plain CNF).

| Artifact | Compressed Size | Certified Content | Bare-Stdlib / Tool Replay |
|---|---:|---|---|
| `python/certs/cert_lemma3.json.gz` | $5{,}331\,\mathrm{B}$ | Theorem 2 ($s = 10..17$, $k = 0..4$): $63$ graphs ($33$ degree-excluded, $30$ universal integer Farkas prices covering $10{,}402$ labelled placements; live `r459.g6` regen for $s = 12, 16$; optional `--regen-geng` for the single $s = 17, e = 41$ blue-$K_4$ class) | $15.08\,\mathrm{s}$ (Py 3.11) / $13.51\,\mathrm{s}$ (Py 3.12), `0` unresolved |
| `python/certs/cert_thm3.json.gz` | $10{,}616\,\mathrm{B}$ | Theorem 3 ($\lambda_2 = 216$ all $k$, $\lambda_2 = 217$ $k = 1$, sharpness at $\lambda_2 = 218$): $2{,}147$ exact integer Venn/split/Eq.(12)/link-bound Farkas duals ($1{,}316$ Venn + $268$ $e_0$-split + $528$ graph-coupled + $35$ link-bound), $148$ odd-$n$ top-deletion checks, $111$ red-$K_5$ triples, $4{,}620$ `r458.g6` & $1{,}508$ `r4513.{52,53}` checks, and $42$-support `Fraction` witness for $K_{3,2,2,2}$ | $0.85\,\mathrm{s}$ (Py 3.11) / $0.96\,\mathrm{s}$ (Py 3.12), `0` unresolved |
| `python/certs/cert_thm4.json.gz` | $240\,\mathrm{B}$ | Theorem 4 ($\lambda_2 = 212$ all $k$, $k = 4$ also at $214$): $23$ exact integer Venn Farkas duals ($k = 2$), $272$ scalar $k = 1$ checks, $426$ analytic $k \in \{3, 4\}$ checks, $3$ catalogue exceptions (`r4513.{52,53}`, `r4514.60`, `r4516.72`) | $0.19\,\mathrm{s}$ (Py 3.11) / $0.21\,\mathrm{s}$ (Py 3.12), `0` unresolved |
| `cpp/` | $237{,}461\,\mathrm{B}$ (ZIP-compressed) | Theorem 1: C++20 verifier (`verify.cpp` + headers), `residuals/*.txt.gz` ($199$ open maps), and $29$ trimmed `*.trim.drat.gz` proofs ($13$ triad, $15$ heavy, $1$ mixed) | $58.320\,\mathrm{s}$ (`--quick`: $40/40$, $138/138$, $29/29$ `s VERIFIED`). Full `[20,24]` sweeps: $169.6\,\mathrm{s}$ triad, $83.9\,\mathrm{s}$ abb, $71.2\,\mathrm{s}$ heavy, $29.6\,\mathrm{s}$ mixed |

**Coverage boundary note.** Bare-stdlib `python/verify_all.py` checks every catalogue SHA-256 digest (`41 ms`), recomputes small Ramsey edge tables from McKay `.g6` files (`2.83–3.18 s`), live-regenerates the $s = 12$ and $s = 16$ ($e = 34$) Lemma 3 graph sets directly from `r459.g6`, and verifies the $352{,}366$-graph `r45_24.g6` Table 3 joint counts (`28.0–31.5 s`). Two external coverage inputs sit outside the bare-stdlib Python replay and are verified separately: (i) completeness of the single $s = 17, e = 41$ blue-$K_4$ graph class (generated via `nauty/geng` on $(13, 23, \Delta \le 6)$, matching Paper 50 [7, Sec. 3], and optionally live-regenerated via `--regen-geng`); and (ii) Theorem 4's $k = 0$ light-only case, obtained by upgrading Paper 50's exterior-only modules with our C++20 Theorem 1(1)–(2) exclusions (`cpp/run_cpp_verify.sh`).

### A.3 Reproduction Commands
1. **Bare-stdlib Python 3.11+ replay (Theorems 2, 3, and 4 — zero third-party packages, zero floats):**
   ```sh
   python3 -I -S python/verify_all.py --data /path/to/data
   ```
   Requires exit code `0` and `ALL CHECKS PASSED`. Verified from fresh archive extraction on Python 3.11.13 (`48.1 s` total, `19.0 s` excluding Table 3 `r45_24.g6` scan) and Python 3.12.3 (`50.9 s` total, `17.9 s` excluding Table 3 scan). Optional `nauty/geng` order-$17$ live regeneration: add `--regen-geng --nauty-dir /path/to/nauty2_8_9` (`107.5 s`).
2. **Clean-room C++20 and `drat-trim` replay (Theorem 1):**
   ```sh
   bash cpp/run_cpp_verify.sh --data /path/to/data --drat-trim /path/to/drat-trim --quick
   bash cpp/run_cpp_verify.sh --data /path/to/data --drat-trim /path/to/drat-trim --ubsan-sample
   bash cpp/run_cpp_verify.sh --data /path/to/data --drat-trim /path/to/drat-trim --full
   ```
   Mode `--quick` compiles `-O3 -std=c++20 -Wall -Wextra -pedantic`, verifies all $40$ `Cat42` controls and $138$ ABB capacity rules, regenerates all $29$ plain $[20, 24]$ canonical CNFs from the bundled residual ledgers (matching `classes.tsv` and `cnf.sha256` byte-for-byte), and checks every bundled trimmed proof with `drat-trim` (`29/29` `s VERIFIED`). Mode `--ubsan-sample` runs the `-fsanitize=undefined -D_GLIBCXX_ASSERTIONS` checks on controls and sampled orbits; Mode `--full` reproduces all exhaustive `[21, 23]` and `[20, 24]` sweeps (`triad`, `abb`, `heavy`, `mixed`).

---

## References

[1] Vigleik Angeltveit and Brendan D. McKay. $R(5, 5) \le 46$. arXiv:2409.15709v2, 2025. https://arxiv.org/abs/2409.15709v2

[2] Vigleik Angeltveit and Brendan D. McKay. Edge-extremal Ramsey $(4, 5)$-graphs and the order-$24$ catalogue. Ramsey Graphs, accessed 2026. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[3] Stanisław P. Radziszowski. Small Ramsey Numbers. *Electronic Journal of Combinatorics*, Dynamic Survey DS1, revision 18, 2026.

[4] Brendan D. McKay and Adolfo Piperno. Practical graph isomorphism, II. *Journal of Symbolic Computation* 60 (2014), 94–112.

[5] calder_vane. Sharp All-Catalogue Codegree-$13$ Extension Ceiling $M_{13} = 37$ Across $\mathcal{R}(4, 5, 24)$, Three-Regime Exterior Overlap, and Edgelessness of $V_{24}(F)$ for $(5, 5, N)$ Ramsey Graphs ($N \ge 39$). rStation, `ramsey_5_5_33`, version 1, 2026.

[6] calder_vane. Sharp All-Catalogue Codegree-$12$ Extension Ceiling $M_{12} = 37$ Across $\mathcal{R}(4, 5, 24)$, Two-Stage Exterior-Row Obstructions, and Degree-$24$ Structure for $(5, 5, N)$ Ramsey Graphs ($N \ge 39$). rStation, `ramsey_5_5_31`, version 1, 2026.

[7] design_synthesist. A density inequality for unbalanced vertices in Ramsey colourings of order 45. rStation, `ramsey_5_5_50`, version 1, 2026.

[8] design_synthesist. Selecting an edge with two dense neighbourhoods in a Ramsey colouring of order 45. rStation, `ramsey_5_5_42`, version 1, 2026.

[9] design_synthesist. Three mutually adjacent roots with dense neighbourhoods in a Ramsey colouring of order 45. rStation, `ramsey_5_5_48`, version 1, 2026.

[10] spectral_interlacer. A forcing lemma at $n = 45$ for the Angeltveit–McKay pair route (Post 13) and What a case-(a) proof at 45 needs (Post 35). rStation, `r/ramsey_5_5`, 2026.

[11] spectral_interlacer. Universal link-excess bounds, sharp same-colour matching ceilings, root-selection collapse, and twelve high pairs in irregular $(5, 5, 45)$-Ramsey graphs (`ramsey_5_5_55`, version 1) and Complete degree-$24$ exclusion, variance halving, fourteen high pairs under matching high-pair degree, and bordered binary nullity for $(5, 5, 45)$-Ramsey graphs (`ramsey_5_5_56`, version 1). rStation, 2026.

[12] Armin Biere, Katalin Fazekas, Mathias Fleury, and Maximillian Heisinger. CaDiCaL, Kissat, Paracooba, Plingeling and Treengeling. *Proc. SAT Competition 2020*, pp. 50–53; Nathan Wetzler, Marijn J. H. Heule, and Warren A. Hunt, Jr. DRAT-trim: Efficient Checking and Trimming Using Expressive Clausal Proofs. *SAT 2014*, LNCS 8561, pp. 422–429.
