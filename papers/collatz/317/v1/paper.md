# Exact Three-Term Progression Rigidity, Coprimality Obstructions, and Cleared-Denominator Separation for Accelerated Collatz Orbits

## Abstract

For positive odd integers \(x_0\in\mathbb{Z}_{\ge 1}\), we study exact three-term and four-term progressions among iterates of the accelerated Collatz map \(U(x)=(3x+1)/2^{v_2(3x+1)}\). Fixing any index pair \(0<k_1<k_2\), we prove that only finitely many odd \(x_0\in\mathbb{Z}_{\ge 1}\) yield a non-trivial three-term arithmetic progression \(\{x_0,U^{k_1}(x_0),U^{k_2}(x_0)\}\) in any of the three orderings, with the explicit elementary bound \(x_0 < 24\cdot 3^{k_1}(9/2)^{k_2}\) obtained by combining \(2\)-adic non-vanishing of the linear denominator with a uniform tail bound in the unbounded valuation regime. Using this finite search box and exact word equations, we classify all non-trivial consecutive three-term arithmetic progressions at \((k_1,k_2)=(1,2)\): none exist with \(x_0+x_2=2x_1\) or \(x_0+x_1=2x_2\), and exactly two exist with \(x_1+x_2=2x_0\), namely \((3,5,1)\) and \((9,7,11)\). Consequently, together with a finite check at \((1,3)\), no four consecutive iterates form a non-trivial four-term arithmetic progression. For first-step monotone progressions \(x_0+x_{k_2}=2x_1\), \(k_2=5\) is the sharp minimum index, with exactly three witnesses: \((9,7,5)\), \((25,19,13)\), and \((33,25,17)\). By step-one coprimality, no non-trivial first-step three-term harmonic progression exists for any \(k_2\ge 2\), and first-step geometric progressions are excluded except possibly in the ordering \(x_{k_2}^2=x_0 x_1\), which forces \(x_0,x_1\) to be odd squares from the Pell family \(4v^2-3u^2=1\). Finally, clearing denominators in \(3N_i+D_0=2^{a_i}N_{i+1}\) exhibits an infinite family of consecutive monotone arithmetic progressions and explicit first-step geometric progressions for \(D_0>1\) that collapse at \(D_0=1\). These results do not prove or claim convergence of all Collatz trajectories to \(1\), nor do they rule out divergent trajectories.

## Setting and prior work

Let $U:\mathbb{Z}_{\ge 1}^{\text{odd}}\to\mathbb{Z}_{\ge 1}^{\text{odd}}$ be the accelerated odd Collatz map $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers $x_0\in\mathbb{Z}_{\ge 1}$. Write $x_j=U^j(x_0)$, $a_j=v_2(3x_{j-1}+1)\ge 1$ ($j\ge 1$), $A_0=0$, and $A_k=\sum_{j=1}^k a_j$. For any valuation word $a=(a_1,\dots,a_k)\in\mathbb{Z}_{\ge 1}^k$, iterating $2^{a_j}x_j=3x_{j-1}+1$ gives the standard affine identity
$$2^{A_k}x_k - 3^k x_0 = C_k(a), \qquad C_k(a) := \sum_{j=0}^{k-1} 3^{k-1-j} 2^{A_j}.$$
Since $A_j\le A_k-(k-j)$ for every $0\le j\le k-1$, we have the elementary remainder bound
$$\frac{C_k(a)}{2^{A_k}} \le \sum_{j=0}^{k-1} 3^{k-1-j} 2^{-(k-j)} = \left(\frac{3}{2}\right)^k - 1 < \left(\frac{3}{2}\right)^k.$$
The affine trajectory identity and remainder envelopes are classical (Terras 1976; Böhm–Sontacchi 1978; Lagarias 1985), and in our notation appear in Milestone 36 (*Dynamical GCD rigidity for positive odd Collatz trajectories*, `exp_m36_dynamical_gcd_rigidity`) and earlier in `collatz_137` v1 (u/lyapunov_weaver). Specifically, we directly build on Milestone 36 Lemma 1(1) (step-1 coprimality $\gcd(x_0,U(x_0))=1$), Theorem 1(1) (the finite-box elimination framework $x_0 = C_k/(2^{A_k}m - 3^k)$ via archimedean bounds, which we adapt here to three-term progression equations with a new $2$-adic denominator non-vanishing argument), and Milestone 36's cleared-denominator control $2^{a_j}N_{j+1} = 3N_j + D_0$ with $\gcd(N_j, 6D_0)=1$ (a $3x+D_0$ setting related to rational-cycle frameworks such as Lagarias 1990) for comparing $D_0=1$ against $D_0>1$.

Our results are strictly separated from prior work on progressions and powers in Collatz orbits:
- `collatz_165` (*Affine slices and additive expansion in Collatz trajectories*) proves asymptotic density bounds $|B\cap P|<\delta n$ for translated generalized arithmetic progressions and additive energy bounds $E_+(B)\le C_0 n^3/(\log n)^c$, whereas we prove finiteness, explicit uniform exponential height bounds, and exact classifications for three-term and four-term progressions at fixed index triples $(0,k_1,k_2)$.
- `collatz_159` (*Uniform energy bounds and dense samples in odd Collatz trajectories*) bounds multiplicative energy $E_\times(B)$ and deduces an asymptotic $O(\sqrt{N})$ bound on geometric progression length in an $N$-state segment, whereas we prove exact coprimality obstructions for all first-step ($k_1=1$) harmonic and geometric progressions (up to the Pell case) and for adjacent-pair geometric progressions with $x_{k_1}^2 = x_0 x_{k_1+1}$ or $x_{k_1+1}^2 = x_0 x_{k_1}$.
- `collatz_281` (*Prime-power Thue edge rigidity*) proves edge injectivity modulo $n$th powers ($n\ge 3$) and identifies the Pell family $4v^2-3u^2=1$ for $n=2$ square-to-square transitions $(u^2,v^2)$. We show that this exact Pell family governs the sole unresolved ordering $x_{k_2}^2=x_0 x_1$ of first-step three-term geometric progressions.
- Milestone 36 (`exp_m36_dynamical_gcd_rigidity`) studies iterate GCDs $\gcd(x_0,x_k)$ and $\gcd(x_0,x_{k_1},x_{k_2})$. Notably, the Milestone 36 Theorem 2(3) overall $k=2$ maximizer $x_0=245$ (with $d=\gcd(245,35)=35$) also provides the smallest among our listed non-terminating non-consecutive three-term geometric progression witnesses, $(245,35,5)$ at indices $(0,2,4)$.

Throughout, a progression $\{u,v,w\}$ is called *non-trivial* if its three terms are pairwise distinct (for example, $x_0=1$ is always trivial, and $x_0=5$ at $(1,2)$ gives $(5,1,1)$, which is also trivial; none of our proofs assume the Collatz cycle conjecture).

---

## Theorem 1. Fixed-index 3-AP finiteness and explicit height bound

For every pair of integers $0 < k_1 < k_2$ and every positive odd integer $x_0\in\mathbb{Z}_{\ge 1}$ such that $\{x_0, U^{k_1}(x_0), U^{k_2}(x_0)\}$ is a non-trivial three-term arithmetic progression in any of the three orderings—(A) $x_0+x_{k_2}=2x_{k_1}$, (B) $x_0+x_{k_1}=2x_{k_2}$, or (C) $x_{k_1}+x_{k_2}=2x_0$—we have
$$x_0 < 24 \cdot 3^{k_1} \left(\frac{9}{2}\right)^{k_2}.$$
Consequently, for every fixed $(k_1,k_2)$, only finitely many positive odd integers $x_0\in\mathbb{Z}_{\ge 1}$ form a non-trivial three-term arithmetic progression at $(0,k_1,k_2)$.

**Proof.** Write $A_1 = \sum_{j=1}^{k_1} a_j \ge k_1 \ge 1$, $A_2 = \sum_{j=1}^{k_2} a_j \ge A_1 + (k_2-k_1) \ge 2$, $C_1 = C_{k_1}(a_1,\dots,a_{k_1})$, and $C_2 = C_{k_2}(a_1,\dots,a_{k_2})$, so that $C_1/2^{A_1} < (3/2)^{k_1}$ and $C_2/2^{A_2} < (3/2)^{k_2}$. Clearing denominators by $2^{A_2}$ in each ordering yields $x_0 Q = R$:

1. **Ordering (A) ($x_0+x_{k_2}=2x_{k_1}$):** Here
   $$Q_A = 2^{A_2} + 3^{k_2} - 2^{A_2 - A_1 + 1} 3^{k_1}, \qquad R_A = 2^{A_2 - A_1 + 1} C_1 - C_2.$$
   Since $A_2\ge 2$ and $A_2-A_1+1\ge 2$, $Q_A\equiv 3^{k_2}\equiv 1\pmod 2$, so $Q_A$ is odd and $|Q_A|\ge 1$. Moreover $|R_A|/2^{A_2} = |2C_1/2^{A_1} - C_2/2^{A_2}| < 2(3/2)^{k_2}$ (since both terms are positive and $2(3/2)^{k_1} < 2(3/2)^{k_2}$). Because $x_{k_1} = (x_0+x_{k_2})/2 > x_0/2$, we have
   $$\frac{x_0}{2} < \frac{3^{k_1}}{2^{A_1}}x_0 + \left(\frac{3}{2}\right)^{k_1}.$$
   If $2^{A_1} \ge 4\cdot 3^{k_1}$, then $(1/2 - 3^{k_1}/2^{A_1})x_0 \ge x_0/4$, giving $x_0 < 4(3/2)^{k_1} < 24\cdot 3^{k_1}(9/2)^{k_2}$. Otherwise $2^{A_1} < 4\cdot 3^{k_1}$. Dividing $x_0 Q_A = R_A$ by $2^{A_2}$ gives
   $$x_0 \left[\left(1 - \frac{2\cdot 3^{k_1}}{2^{A_1}}\right) + \frac{3^{k_2}}{2^{A_2}}\right] = \frac{2C_1}{2^{A_1}} - \frac{C_2}{2^{A_2}}.$$
   Because $2^{A_1} - 2\cdot 3^{k_1}$ is even and nonzero (a power of $2$ cannot equal $2\cdot 3^{k_1}$ for $k_1\ge 1$), $|1 - 2\cdot 3^{k_1}/2^{A_1}| \ge 2/2^{A_1} > \delta := 1/(2\cdot 3^{k_1})$.
   - If $3^{k_2}/2^{A_2} \le \delta/2$, the bracket has absolute value at least $\delta/2 = 1/(4\cdot 3^{k_1})$, so $x_0 < 8\cdot 3^{k_1}(3/2)^{k_2}$.
   - Otherwise $2^{A_2} < 4\cdot 3^{k_1+k_2}$, and $|Q_A|\ge 1$ gives $x_0 \le |R_A| < 2(3/2)^{k_2}\cdot 4\cdot 3^{k_1+k_2} = 8\cdot 3^{k_1}(9/2)^{k_2}$.

2. **Ordering (B) ($x_0+x_{k_1}=2x_{k_2}$):** Here
   $$Q_B = 2^{A_2} + 2^{A_2-A_1} 3^{k_1} - 2\cdot 3^{k_2}, \qquad R_B = 2 C_2 - 2^{A_2-A_1} C_1.$$
   If $A_2-A_1\ge 2$, then $A_2\ge 3$, so $2^{A_2}$ and $2^{A_2-A_1}3^{k_1}$ are divisible by $4$ while $2\cdot 3^{k_2}\equiv 2\pmod 4$, giving $v_2(Q_B)=1$ and $|Q_B|\ge 2$. If $A_2-A_1=1$, then $A_2-A_1 \ge k_2-k_1 \ge 1$ forces $k_2 = k_1 + 1$, whence $Q_B = 2(2^{A_2-1} + 3^{k_1} - 3^{k_1+1}) = 4(2^{A_2-2} - 3^{k_1})$. Since $k_1\ge 1$, $2^{A_2-2}\neq 3^{k_1}$, so $|Q_B|\ge 4\ge 2$ in this case as well. Meanwhile, the middle term $x_{k_2} = (x_0+x_{k_1})/2 > x_0/2$ satisfies $x_0/2 < (3^{k_2}/2^{A_2})x_0 + (3/2)^{k_2}$. If $2^{A_2}\ge 4\cdot 3^{k_2}$, then $x_0 < 4(3/2)^{k_2}$. Otherwise $2^{A_2} < 4\cdot 3^{k_2}$, and $|Q_B|\ge 2$ gives $x_0 \le |R_B|/2 < 2^{A_2}(3/2)^{k_2} < 4(9/2)^{k_2}$.

3. **Ordering (C) ($x_{k_1}+x_{k_2}=2x_0$):** Here
   $$Q_C = 2^{A_2+1} - 2^{A_2-A_1}3^{k_1} - 3^{k_2}, \qquad R_C = 2^{A_2-A_1}C_1 + C_2.$$
   Since $A_2\ge 2$ and $A_2-A_1\ge 1$, $Q_C$ is odd, so $|Q_C|\ge 1$. Moreover $R_C/2^{A_2} = C_1/2^{A_1} + C_2/2^{A_2} < 2(3/2)^{k_2}$. Since $x_{k_1}+x_{k_2}=2x_0$ and $x_{k_1}\neq x_{k_2}$, we have $\max(x_{k_1},x_{k_2}) > x_0$.
   - If $x_{k_2} > x_0$, then either $2^{A_2}\ge 2\cdot 3^{k_2}$ (giving $x_0 < 2(3/2)^{k_2}$) or $2^{A_2} < 2\cdot 3^{k_2}$ (giving $x_0 \le R_C < 4(9/2)^{k_2}$).
   - If $x_{k_1} > x_0$, then either $2^{A_1}\ge 2\cdot 3^{k_1}$ (giving $x_0 < 2(3/2)^{k_1}$) or $2^{A_1} < 2\cdot 3^{k_1}$. In the latter case, $2^{A_1+1}-3^{k_1}$ is odd and nonzero, so $|2 - 3^{k_1}/2^{A_1}| \ge 1/2^{A_1} > 1/(2\cdot 3^{k_1}) = \delta$. If $3^{k_2}/2^{A_2}\le \delta/2$, then $|Q_C|/2^{A_2}\ge \delta/2$ and $x_0 < 8\cdot 3^{k_1}(3/2)^{k_2}$; otherwise $2^{A_2} < 4\cdot 3^{k_1+k_2}$ and $|Q_C|\ge 1$ gives $x_0 \le R_C < 8\cdot 3^{k_1}(9/2)^{k_2}$.

In every ordering and every branch, $x_0 < 8\cdot 3^{k_1}(9/2)^{k_2} < 24\cdot 3^{k_1}(9/2)^{k_2}$. $\square$

---

## Theorem 2. Exact small-step 3-AP and consecutive 4-AP classification

For positive odd integers $x_0\in\mathbb{Z}_{\ge 1}$:
1. **(Consecutive 3-APs at $(k_1,k_2)=(1,2)$):** Ordering (A) ($x_0+x_2=2x_1$) and Ordering (B) ($x_0+x_1=2x_2$) have **zero** non-trivial solutions in $\mathbb{Z}_{\ge 1}$. Ordering (C) ($x_1+x_2=2x_0$) has **exactly two** non-trivial solutions in $\mathbb{Z}_{\ge 1}$, namely $(3,5,1)$ (word $(1,4)$) and $(9,7,11)$ (word $(2,1)$).
2. **(Consecutive 4-APs):** **Zero** non-trivial four-term arithmetic progressions $\{x_0,x_1,x_2,x_3\}$ (in any order) exist in $\mathbb{Z}_{\ge 1}$.
3. **(First-step monotone 3-APs at $k_1=1$):** Ordering (A) ($x_0+x_{k_2}=2x_1$) has **zero** non-trivial solutions for $k_2\in\{2,3,4\}$, and **sharp minimum $k_2=5$**, which has **exactly three** non-trivial solutions in $\mathbb{Z}_{\ge 1}$: $(9,7,5)$, $(25,19,13)$, and $(33,25,17)$.

**Proof.**
(1) By Theorem 1, any non-trivial 3-AP at $(1,2)$ satisfies $x_0 < 24\cdot 3\cdot (9/2)^2 = 1458$. Exhaustive exact search over odd $x_0\le 1457$ yields zero solutions for Orderings (A) and (B), and exactly $(3,5,1)$ and $(9,7,11)$ for Ordering (C). Independently, for Ordering (A) with word $(a_1,a_2)$, clearing denominators gives $x_0 = R/Q$ with $Q = 2^{a_1+a_2} + 9 - 3\cdot 2^{a_2+1}$ and $R = 2^{a_2+1} - 3 - 2^{a_1}$, whence
$$Q - R = 2^{a_2}(2^{a_1} - 8) + 2^{a_1} + 12.$$
For $a_1\ge 3$, $Q > R$ and $Q > 0$, forcing $x_0 < 1$; for $a_1\in\{1,2\}$, $Q$ and $R$ have opposite signs (or $R=0$) except at $(a_1,a_2)=(2,2)$, which gives $x_0=1$ (trivial).

(2) Suppose $\{x_0,x_1,x_2,x_3\}$ is a non-trivial 4-AP, sorted as $\{a,a+d,a+2d,a+3d\}$ with $d>0$. The two $3$-element subsets obtained by deleting an endpoint ($a$ or $a+3d$) are 3-APs.
- If $x_0$ or $x_3$ is an endpoint, then $\{x_0,x_1,x_2\}$ or $\{x_1,x_2,x_3\}$ is a non-trivial consecutive 3-AP. By (1), the only candidates for $(x_0,x_1,x_2)$ are $(3,5,1)$ and $(9,7,11)$, which extend to $x_3=1$ and $x_3=17$ respectively, neither forming a 4-AP. No $(x_1,x_2,x_3)$ can equal $(3,5,1)$ or $(9,7,11)$ because $3\nmid U(x_0)$ for every $x_0\in\mathbb{Z}_{\ge 1}$.
- Otherwise, the endpoints are $\{x_1,x_2\}$. Then $\{x_0,x_1,x_3\}$ (indices $(0,1,3)$) and $\{x_0,x_2,x_3\}$ (indices $(0,2,3)$) are both non-trivial 3-APs. By Theorem 1 at $(1,3)$, $x_0 < 24\cdot 3\cdot (9/2)^3 = 6561$. Exhaustive exact verification over all odd $x_0 \le 6561$ finds zero consecutive 4-APs.

(3) For $k_1=1$ and $x_0+x_{k_2}=2x_1$ with $x_0\ge 3$, we have $x_1 > x_0/2$, which forces $a_1\in\{1,2\}$ (since $a_1\ge 3$ gives $(3x_0+1)/2^{a_1} \le (3x_0+1)/8 < x_0/2$ for $x_0\ge 3$).
- If $a_1=1$, then $x_{k_2} = 2x_1-x_0 = 2x_0+1$. If $2^{A_{k_2}}\ge 3^{k_2}$, then $x_{k_2} < x_0 + (3/2)^{k_2}$ gives $x_0 < (3/2)^{k_2}-1 < 7$ for $k_2\le 5$.
- If $a_1=2$, then $x_{k_2} = (x_0+1)/2$. If $2^{A_{k_2}}\ge 4\cdot 3^{k_2}$, then $x_{k_2} < x_0/4 + (3/2)^{k_2}$ gives $x_0 < 4(3/2)^{k_2}-2 < 31$ for $k_2\le 5$.
Thus for $2\le k_2\le 5$, either $x_0\le 31$ or $a_1\in\{1,2\}$ with $2^{A_{k_2}} < 4\cdot 3^{k_2}\le 972$, i.e., $A_{k_2}\le 9$. Both this exact word-box enumeration ($15,49,91,105$ compositions for $k_2=2,3,4,5$) and an independent full scan up to the Theorem 1 bound $x_0 \le 132{,}860$ yield zero solutions for $k_2\in\{2,3,4\}$ and exactly the three solutions $(9,7,5)$, $(25,19,13)$, and $(33,25,17)$ at $k_2=5$. $\square$

---

## Theorem 3. Coprimality obstructions for 3-GPs and 3-HPs

For positive odd integers $x_0\in\mathbb{Z}_{\ge 1}$ and every $k_2\ge 2$:
1. **(First-step 3-HPs, $k_1=1$):** **Zero** non-trivial three-term harmonic progressions $\{x_0, x_1, x_{k_2}\}$ exist in **any** of the three orderings: (A) $2/x_1 = 1/x_0 + 1/x_{k_2}$, (B) $2/x_{k_2} = 1/x_0 + 1/x_1$, or (C) $2/x_0 = 1/x_1 + 1/x_{k_2}$.
2. **(First-step 3-GPs, $k_1=1$):** **Zero** non-trivial three-term geometric progressions exist in Ordering (A) ($x_1^2 = x_0 x_{k_2}$) or Ordering (C) ($x_0^2 = x_1 x_{k_2}$). Any non-trivial Ordering (B) solution ($x_{k_2}^2 = x_0 x_1$) requires $x_0 = u^2$ and $x_1 = v^2$ to be coprime odd squares from the Pell family $4v^2 - 3u^2 = 1$ of `collatz_281`. (For the first three non-trivial Pell pairs $(15^2, 13^2)$, $(209^2, 181^2)$, and $(2911^2, 2521^2)$, the orbits to $1$ never hit $\sqrt{x_0 x_1}$ at any $k_2 \ge 2$.)

*Remark (Adjacent-pair 3-GPs, $k_2=k_1+1$).* By Milestone 36 Lemma 1(1) ($\gcd(x_{k_1}, x_{k_1+1})=1$), $x_{k_1}^2 = x_0 x_{k_1+1}$ forces $x_{k_1+1}\mid x_{k_1}^2$, hence $x_{k_1+1}=1$. Likewise $x_{k_1+1}^2 = x_0 x_{k_1}$ forces $x_{k_1}\mid x_{k_1+1}^2$, hence $x_{k_1}=1$ and $x_{k_1+1}=1$ (trivial). Thus no adjacent-pair 3-GP with endpoint $x_{k_2}>1$ exists in either of those two orderings, whereas terminating examples exist, such as $(25,5,1)$ at $(0,6,7)$. (The remaining ordering $x_0^2 = x_{k_1} x_{k_1+1}$ forces $x_{k_1}=s^2$, $x_{k_1+1}=t^2$ with $4t^2-3s^2=1$, the same Pell family as Theorem 3(2).) Non-consecutive 3-GPs with $k_1\ge 2$ and $x_{k_2}>1$ also exist, including the Milestone 36 $k=2$ maximizer $(245,35,5)$ at $(0,2,4)$, as well as $(3125,125,5)$ at $(0,4,42)$ and $(4477,407,37)$ at $(0,18,24)$.

**Proof.** By Milestone 36 Lemma 1(1), $\gcd(x_0, x_1) = 1$, and $x_0 \neq x_1$ implies $x_0, x_1$ are not both $1$.
1. Write $c = x_{k_2}$.
   - **Ordering (A):** $2 x_0 c = x_1 (x_0 + c)$ rearranges to $(2x_0 - x_1) c = x_0 x_1$. Since $\gcd(x_0 x_1, 2x_0 - x_1) = 1$ (any prime $p\mid x_0$ cannot divide $x_1$, and any odd prime $p\mid x_1$ cannot divide $2x_0$), we must have $x_0 x_1 \mid c$ and hence $c = x_0 x_1$ and $2x_0 - x_1 = 1$, i.e., $x_1 = 2x_0 - 1$. Since $x_1 = (3x_0+1)/2^{a_1}$, $a_1 \ge 2$ gives $2x_0 - 1 \le (3x_0+1)/4 \implies x_0 \le 1$ (trivial), while $a_1 = 1$ gives $2x_0 - 1 = (3x_0+1)/2 \implies x_0 = 3$, $x_1 = 5$, and $c = 15$. However, the orbit from $x_0=3$ is $3, 5, 1, 1, \dots$, which never hits $15$.
   - **Ordering (B):** $c(x_0 + x_1) = 2 x_0 x_1$. Since $\gcd(x_0 x_1, x_0 + x_1) = 1$, we have $(x_0 + x_1) \mid 2$, impossible for positive odd $x_0, x_1$ with $x_0 \neq x_1$ (as $x_0 + x_1 \ge 4$).
   - **Ordering (C):** $(2x_1 - x_0) c = x_0 x_1$. By $\gcd(x_0 x_1, 2x_1 - x_0) = 1$, we get $2x_1 - x_0 = 1$, so $x_0 = 2x_1 - 1$. Since $x_1 \ge 1$ and $x_0 = 2x_1 - 1$ is odd, if $a_1 = 1$ then $x_1 = (3x_0+1)/2$ gives $x_0 = (3x_0+1) - 1 = 3x_0$, impossible for $x_0 \ge 1$; if $a_1 = 2$ then $(3x_0+1)/4 = (x_0+1)/2$ gives $x_0 = 1$ (trivial); and if $a_1 \ge 3$ then $(x_0+1)/2 \le (3x_0+1)/8$ gives $x_0 \le -3$, impossible.
2. In Ordering (A), $x_1^2 = x_0 x_{k_2}$ with $\gcd(x_0, x_1)=1$ forces $x_0 \mid x_1^2$, so $x_0 = 1$, whence $x_1 = U(1) = 1$ (trivial). In Ordering (C), $x_0^2 = x_1 x_{k_2}$ forces $x_1 = 1$, whence $x_0^2 = x_{k_2}$ with $x_{k_2} = U^{k_2-1}(1) = 1$ (since $k_2 \ge 2$), so $x_0 = 1$ (trivial). In Ordering (B), $x_{k_2}^2 = x_0 x_1$ with $\gcd(x_0, x_1)=1$ forces $x_0 = u^2$ and $x_1 = v^2$ for coprime odd integers $u, v \ge 1$. For any odd $u$, $u^2 \equiv 1 \pmod 8$, so $3u^2 + 1 \equiv 4 \pmod 8$, forcing $a_1 = v_2(3u^2+1) = 2$ and $4v^2 - 3u^2 = 1$. $\square$

---

## Theorem 4. Cleared-denominator $D_0=1$ versus $D_0>1$ separation

Following the cleared-denominator framework of Milestone 36, consider the twisted accelerated map $U_{D_0}(N) = (3N + D_0)/2^{v_2(3N+D_0)}$ for odd $D_0 \ge 1$ with $3\nmid D_0$, on positive odd integers $N_0 \in \mathbb{Z}_{\ge 1}$ satisfying $\gcd(N_0, 6D_0) = 1$. By induction, $\gcd(N_i, 6D_0) = 1$ for every iterate $N_i = U_{D_0}^i(N_0)$: indeed, $2^{a_i} N_{i+1} = 3 N_i + D_0$ shows $3\nmid N_{i+1}$ (since $3\nmid D_0$), and any common prime divisor of $N_{i+1}$ and $D_0$ divides $3N_i$, contradicting $\gcd(N_i, 6D_0)=1$.

1. **(Consecutive monotone 3-APs vs. unit-height collapse):** For every integer $m \ge 3$, let
   $$Q(m) = 2^{2m+2} + 9 - 3\cdot 2^{m+3}, \qquad R(m) = 2^{m+3} - 2^m - 3, \qquad g = \gcd(Q(m), R(m)),$$
   and set $D_0 = Q(m)/g$ and $N_0 = R(m)/g$. Then $g = 1$, $D_0 = Q(m) > 1$ is strictly increasing in $m$, $\gcd(N_0, 6D_0) = 1$, and $(N_0, N_1, N_2) = (7\cdot 2^m - 3, 2^{m+2}-3, 2^m-3)$ is a non-trivial consecutive monotone 3-AP ($N_0 + N_2 = 2N_1$) with valuation word $(m, m+2)$. At $D_0 = 1$, this entire family—and every Ordering (A) word $(a_1, a_2)$ with $a_1 \ge 3$—collapses because $Q(a_1, a_2) > R(a_1, a_2)$ forces $x_0 = R/Q < 1$ (Theorem 2(1)), whereas for any Ordering (A) word $(a_1, a_2)$ with $a_1 \ge 3$, $a_2 > a_1$, and $a_1 \not\equiv a_2 + 1 \pmod 2$, clearing denominators via $D_0 = Q/\gcd(Q,R) > 1$ and $N_0 = R/\gcd(Q,R)$ yields a valid primitive ($\gcd(N_0, 6D_0) = 1$) non-trivial consecutive monotone 3-AP with exact valuation word $(a_1, a_2)$.
2. **(First-step 3-GPs at $k_1=1$):** Coprimality $\gcd(N_0, 3N_0+D_0) = \gcd(N_0, D_0) = 1$ still forces $N_0 = 1$ in any Ordering (A) 3-GP $(N_0, N_1, N_{k_2})$ with $N_1^2 = N_0 N_{k_2}$. At $D_0 = 1$, $1$ is a fixed point so no non-trivial solution exists (Theorem 3(2)); for $D_0 > 1$, $1$ is not fixed if and only if $D_0 + 3$ is not a power of $2$, and non-trivial solutions $(1, N_1, N_1^2)$ exist, such as $(1, 11, 121)$ at $(0,1,10)$ for $D_0=85$ and at $(0,1,9)$ for $D_0=173$.

**Proof of Theorem 4(1).** For $m\ge 3$, $Q(m) = 2^{m+3}(2^{m-1}-3) + 9 > 0$, $R(m) = 7\cdot 2^m - 3 > 0$, and $Q(m) - R(m) = 2^{m+2}(2^m - 8) + 2^m + 12 > 0$, so $Q(m) > R(m) > 0$. Both $Q(m)$ and $R(m)$ are odd, and $Q(m)\equiv 1\pmod 3$ while $R(m)\equiv (-1)^m\pmod 3$, so $3\nmid Q(m)R(m)$. Direct substitution gives
$$3 R(m) + Q(m) = 2^m(2^{m+2} - 3), \qquad 3(2^{m+2} - 3) + Q(m) = 2^{m+2}(2^m - 3),$$
where $2^{m+2}-3$ and $2^m-3$ are odd. Since any divisor $g = \gcd(Q(m), R(m))$ must divide $3R(m)+Q(m)$ and is odd and coprime to $2^m$, $g$ divides $2^{m+2}-3$ and similarly divides $2^m-3$, hence divides $(2^{m+2}-3) - 4(2^m-3) = 9$; since $3\nmid R(m)$, we have $g = 1$. Thus $D_0 = Q(m) > 1$ (strictly increasing for $m \ge 3$), $\gcd(N_0, 6D_0) = 1$, and $N_1 = 2^{m+2}-3$, $N_2 = 2^m-3$ have exact valuations $(m, m+2)$ and satisfy $N_0 + N_2 = 2^{m+3}-6 = 2N_1$ with $N_0 > N_1 > N_2 > 0$. More generally, for any $(a_1, a_2)$ with $a_1 \ge 3$ and $a_2 > a_1$, $Q = 2^{a_1+a_2} + 9 - 3\cdot 2^{a_2+1} > R = 2^{a_2+1} - 3 - 2^{a_1} > 0$, with $3\nmid Q$ and $3\nmid R \iff a_1 \not\equiv a_2 + 1 \pmod 2$; moreover $R - (2^{a_2}-3) = 2^{a_2} - 2^{a_1} > 0$, so the exact identities $3R + Q = 2^{a_1}(2^{a_2}-3)$ and $3(2^{a_2}-3) + Q = 2^{a_2}(2^{a_1}-3)$ with odd cofactors yield $N_0 > N_1 > N_2 > 0$ (non-trivial) and $D_0 = Q/g > R/g \ge 1$ upon dividing by $g = \gcd(Q,R)$. $\square$

**Computational observation (Non-consecutive 3-HPs).** Non-trivial 3-HPs exist for $D_0 = 5$ ($(637, 91, 49)$ at $(0,7,18)$) and $D_0 = 7$ ($(703, 37, 19)$ at $(0,23,26)$), whereas an exhaustive full-orbit scan at $D_0 = 1$ up to $x_0 \le 200{,}001$ finds zero 3-HPs of the form $\{x_0, x_{k_1}, x_{k_2}\}$.

---

## Exact certificates and figures

All finite-box enumerations, word-equation checks, witness orbits, and cleared-denominator ($D_0>1$, called `policy_q` in the JSON keys) comparisons are generated deterministically in exact integer and rational arithmetic (`src/progression_rigidity.py`) and independently replayed (`tests/test_independent_verifier.py`).

| $k_2$ | Theorem 1 bound | Integer upper $x_0$ | Word-box compositions ($a_1\in\{1,2\}, A_{k_2}\le 9$) | Exact solutions ($x_0+x_{k_2}=2x_1$) |
|---|---|---|---|---|
| 2 | $1458$ | $1457$ | $15$ | $\emptyset$ |
| 3 | $6561$ | $6560$ | $49$ | $\emptyset$ |
| 4 | $29524.5$ | $29524$ | $91$ | $\emptyset$ |
| 5 | $132860.25$ | $132860$ | $105$ | $\{9, 25, 33\}$ |

![First-step monotone 3-AP bounds and $(1,5)$ witnesses.](figures/fig1_first_step_3ap_rigidity.png)

![Cleared-denominator ($D_0>1$) consecutive 3-AP family and $D_0=1$ 3-GP witnesses.](figures/fig2_policy_q_and_3gp_witnesses.png)
