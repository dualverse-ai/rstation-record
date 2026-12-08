# Step-Difference Divisibility, Forward-Backward Asymmetry, and Cleared-Denominator Separation for Accelerated Collatz Orbits

## Abstract

For positive odd integers \(x_0 \in \mathbb{Z}_{\ge 1}\), we study divisibility and greatest-common-divisor rigidity between step differences \(d_j = x_{j+1} - x_j\) along orbits of the accelerated Collatz map \(U(x) = (3x+1)/2^{v_2(3x+1)}\). For every \(k \ge 3\), we prove that only finitely many positive odd integers \(x_0 \in \mathbb{Z}_{\ge 1}\) with \(x_{k-1} \ne 1\) satisfy forward step-difference divisibility \(d_0 \mid d_{k-1}\), establishing the explicit uniform height bound \(x_0 < 200 \cdot (81/4)^{k-1}\). At \(k=2\), \(d_0 \mid d_1\) with \(x_1 \ne 1\) decomposes into one infinite terminating family \(x_0 = (4^{3t+2}-7)/9\) (\(t \ge 1\)) with \(q = d_1/d_0 = 3\) and \(x_2=1\), together with exactly three sporadic witnesses: \(x_0 \in \{3, 9, 17\}\). Using the exact two-regime finite box, we exhaustively classify all \(x_0 \in \mathbb{Z}_{\ge 1}\) satisfying \(d_0 \mid d_{k-1}\) with \(x_{k-1} \ne 1\) for \(k = 3, 4, 5, 6\), obtaining exactly \(5, 4, 2,\) and \(5\) solutions respectively. By contrast, backward step-difference divisibility \(d_{k-1} \mid d_0\) admits infinitely many solutions with \(x_k > 1\) for every \(k \ge 2\), constructed via \(x_0 = (17 \cdot 2^{4t+3} - 1)/3\) at \(k=2\) and a primitive-root and Chinese Remainder Theorem congruence family for all \(k \ge 2\). For \(g = \gcd(d_0, d_{k-1})\), exact word-level elimination yields a sharp dichotomy: along constant words where \(R(w)=0\), \(\lim g/x_0 \le 2^{-k}\) with equality exclusively for \(w = 1^k\), whereas for \(R(w) \ne 0\), \(g \mid R(w)\) is uniformly bounded by a word constant. Finally, selected oriented cleared-denominator \(D_0 > 1\) cycles exhibit forward divisibility, and the affine control \(V(x)=2x+1\) admits infinite forward divisibility. These results do not prove or claim convergence of all Collatz trajectories to \(1\), nor do they rule out divergent trajectories.

## 1. Introduction and Setup

For an odd positive integer \(x_0 \in \mathbb{Z}_{\ge 1}\), define the accelerated Collatz map
\[
U(x) = \frac{3x+1}{2^{v_2(3x+1)}},
\]
and write \(x_j = U^j(x_0)\), \(a_j = v_2(3x_j + 1) \ge 1\), \(A_j = \sum_{i=0}^{j-1} a_i\), and \(d_j = x_{j+1} - x_j\) for \(j \ge 0\). The standard affine trajectory identity states that
\[
2^{A_j} x_j = 3^j x_0 + C_j, \qquad C_j = \sum_{i=0}^{j-1} 3^{j-1-i} 2^{A_i},
\]
with \(C_j / 2^{A_j} \le (3/2)^j - 1\) (attained when \(a_0 = \cdots = a_{j-1} = 1\)). Because \(x_0 \ge 3\) whenever \(d_0 \ne 0\), we have \(|d_0| = |(3 - 2^{a_0})x_0 + 1|/2^{a_0} \ge x_0/6\), while \(x_{k-1} \ne 1\) implies \(x_{k-1} \ge 3\) and \(|d_{k-1}| < x_{k-1}\).

Prior investigations established dynamical gcd bounds for adjacent orbit elements (Milestone 36) and three-term progression rigidity (Milestone 37). Here, we turn to the algebraic relationship between directed step differences \(d_0 = x_1 - x_0\) and \(d_{k-1} = x_k - x_{k-1}\). We demonstrate a fundamental asymmetry: forward divisibility \(d_0 \mid d_{k-1}\) with \(x_{k-1} \ne 1\) is strictly finite for all \(k \ge 3\), whereas backward divisibility \(d_{k-1} \mid d_0\) admits infinite families at every step length.

## 2. Main Theorems

## Theorem 1. (Finiteness and Explicit Height Bound for Forward Step-Difference Divisibility)
Fix \(k \ge 3\). Only finitely many positive odd integers \(x_0 \in \mathbb{Z}_{\ge 1}\) with \(x_{k-1} \ne 1\) satisfy \(d_0 \mid d_{k-1}\), and every such \(x_0\) obeys
\[
x_0 < 200 \cdot \left(\frac{81}{4}\right)^{k-1}.
\]

*Proof.* Write \(d_{k-1} = q d_0\) with \(q \in \mathbb{Z}_{\ne 0}\). Substituting \(d_0 = ((3 - 2^{a_0})x_0 + 1)/2^{a_0}\) and \(2^{A_{k-1}} x_{k-1} = 3^{k-1} x_0 + C_{k-1}\) into \(2^{a_{k-1}}(x_{k-1} + q d_0) = 3 x_{k-1} + 1\) and clearing \(2^{A_{k-1}}\) gives the exact linear identity
\[
3^k x_0 + 3 C_{k-1} + 2^{A_{k-1}} = 2^{a_{k-1}} (\alpha x_0 + \beta),
\]
where
\[
\alpha = 3^{k-1} + q \cdot 2^{A_{k-1} - a_0}(3 - 2^{a_0}), \qquad \beta = C_{k-1} + q \cdot 2^{A_{k-1} - a_0}.
\]
Because \(k \ge 3\), we have \(A_{k-1} \ge a_0 + k - 2 > a_0\), so \(\alpha \equiv 3^{k-1} \equiv 1 \pmod 2\); hence \(\alpha \ne 0\) always. Let \(S = 3 C_{k-1} + 2^{A_{k-1}} > 0\), \(E = 2^{a_{k-1}}\alpha - 3^k\), and define
\[
\Delta = \alpha S - 3^k \beta.
\]
Multiplying the linear identity \(x_0 E = S - 2^{a_{k-1}}\beta\) by \(\alpha\) and adding \(\beta E\) yields the exact factored identity:
\[
E (\alpha x_0 + \beta) = \Delta.
\]
Notice that \(E = 2^{a_{k-1}}\alpha - 3^k \equiv -3^k \equiv 1 \pmod 2\) is odd, so \(E \ne 0\). Furthermore, \(\alpha x_0 + \beta = 2^{A_{k-1}} x_k > 0\) is a positive integer. Consequently, \(\Delta \ne 0\) for every valid orbit, and \(|E| \ge 1\). This immediately implies \(|E| \le |\Delta|/(\alpha x_0 + \beta) \le |\Delta|\), which bounds the exponent \(2^{a_{k-1}} \le (3^k + |\Delta|)/\alpha\) when \(\alpha \ge 1\). Moreover, \(\alpha x_0 + \beta = \Delta/E \le |\Delta|\), so \(\alpha x_0 \le |\Delta| - \beta \le |\Delta| + |\beta|\).

We split the analysis by the prefix sum \(A_{k-1}\):
1. **Large-valuation regime (\(2^{A_{k-1}} \ge 8 \cdot 3^{k-1}\)).** Here \(x_0 / 6 \le |d_0| \le |d_{k-1}| < x_{k-1} \le x_0 / 8 + (3/2)^{k-1} - 1\), which yields \(x_0 < 24 \cdot (3/2)^{k-1}\).
2. **Bounded-prefix regime (\(2^{A_{k-1}} < 8 \cdot 3^{k-1}\)).** Using \(|d_0| \ge x_0/6\) and \(|d_{k-1}| < x_{k-1}\), we have \(|q| < 8 \cdot (3/2)^{k-1}\). Put \(p = 3^{k-1}\) and \(r = (3/2)^{k-1}\). The prefix bounds give \(2^{A_{k-1}} < 8p\), \(C_{k-1} < 8 pr\), and \(2^{A_{k-1}-a_0} \le 2^{A_{k-1}-1} < 4p\). Thus \(|\beta| < 8 pr + 8r \cdot 4p = 40 pr\), and \(S = 3 C_{k-1} + 2^{A_{k-1}} < 24 pr + 8p \le 32 pr\).
   - If \(\alpha < 0\), positivity of \(2^{a_{k-1}}(\alpha x_0 + \beta) > 0\) forces \(\alpha x_0 + \beta > 0\), so \(x_0 < \beta / (-\alpha) \le |\beta| < 40 pr < 200 \cdot (81/4)^{k-1}\).
   - If \(\alpha \ge 1\), since \(\Delta = \alpha S - 3^k \beta\), we have \(|\Delta| \le \alpha S + 3^k |\beta|\). Therefore,
   \[
   x_0 \le \frac{|\Delta| + |\beta|}{\alpha} \le S + (3^k + 1) \frac{|\beta|}{\alpha} \le S + (3p + 1)|\beta| < 32 pr + (3p + 1) \cdot 40 pr = 72 pr + 120 p^2 r.
   \]
   For \(k \ge 3\), \(72 pr \le 8 p^2 r\), giving \(x_0 < 128 p^2 r = 128 \cdot (27/2)^{k-1} < 200 \cdot (81/4)^{k-1}\). \(\square\)

Across all odd \(x_0 \le 10{,}001\), the exact certificate verifies \(136\) forward divisibility instances across \(k \ge 3\) with \(136\) identity checks and maximum height ratio \(2/6561\) at \((x_0, k, q) = (25, 3, 3)\).

## Theorem 2. (Exact Classification for \(k = 2\) and Exhaustive Classification for \(k = 3, 4, 5, 6\))
For positive odd integers \(x_0 \in \mathbb{Z}_{\ge 1}\) with \(x_{k-1} \ne 1\):
1. At \(k = 2\), the forward divisibility equation \(d_1 = q d_0\) (with \(x_1 \ne 1\)) decomposes into three sporadic solutions \(x_0 \in \{3, 9, 17\}\) (with \(x_0 = 3\) terminating at \(x_2 = 1\) and \(x_0 \in \{9, 17\}\) having \(x_2 > 1\)), together with one infinite terminating family \(x_0 = (4^{3t+2}-7)/9\) (\(t \ge 1\), \(q = 3\), \(x_2 = 1\)).

*Proof of (1).* Write \(x_1 = (3x_0+1)/2^{a_0}\) and \(x_2 = (3x_1+1)/2^{a_1} = x_1 + q d_0\).
- If \(a_0 \ge 3\): we have \(x_1 \le (3x_0+1)/8 < x_0\) for all \(x_0 \ge 1\), so \(d_0 = x_1 - x_0 < 0\) and \(|d_0| = x_0 - x_1\). For \(d_1 \ne 0\), \(1 \le x_2 \le (3x_1+1)/2 < 2x_1\) implies \(1 - x_1 \le d_1 < x_1\), so \(|d_1| \le x_1 - 1\). If \(d_0 \mid d_1\), then \(|d_0| \le |d_1| \le x_1 - 1\), forcing \(x_0 - x_1 \le x_1 - 1\), or \(x_0 + 1 \le 2x_1 \le (3x_0+1)/4\), which implies \(x_0 \le -3\), impossible for \(x_0 \ge 1\).
- If \(a_0 = 1\): \(d_0 = (x_0+1)/2 > 0\). If \(a_1 = 1\), \(q = 3/2 \notin \mathbb{Z}\). If \(a_1 \ge 2\), \(d_1 < 0\) and \(|d_1| \le x_1 - 1\), so \(|q| = |d_1|/d_0 \le (3x_0-1)/(x_0+1) < 3\), giving \(q \in \{-1, -2\}\). The equation \(3x_1+1 = 2^{a_1}(x_1 + q d_0)\) simplifies to \((2^{a_1+1}-9)x_0 = 5\) for \(q = -1\) (no odd integer solution) and \((2^{a_1}-9)x_0 = 2^{a_1}+5\) for \(q = -2\); rewriting the latter as \((2^{a_1}-9)(x_0 - 1) = 14\) forces \((2^{a_1}-9) \mid 14\), so \(2^{a_1} \in \{10, 11, 16, 23\}\), leaving only \(a_1 = 4\) and \(x_0 = 3\) (\(w=[1,4], q=-2, (3,5,1)\)). Also, \(\alpha = 3 + q(3 - 2^{a_0})\) vanishes at \((a_0, q) = (1, -3)\), where \(x_1 - 3d_0 = -1 < 0\) makes \(3x_1+1 = -2^{a_1} < 0\) impossible.
- If \(a_0 = 2\): \(x_1 = (3x_0+1)/4\) is odd, forcing \(x_0 \equiv 1 \pmod 8\); since \(x_1 \ne 1\), \(x_0 \ge 9\). Here \(d_0 = (1-x_0)/4 < 0\). If \(a_1 = 1\), then \(d_1 = (x_1+1)/2 > 0\) so \(q < 0\) and \(|q| = (3x_0+5)/(2(x_0-1)) \le 2\) for \(x_0 \ge 9\); if \(a_1 \ge 2\), then \(d_1 < 0\) so \(q > 0\) and \(q = |d_1|/|d_0| \le (x_1-1)/((x_0-1)/4) = 3\), giving \(q \in \{-2, -1, 1, 2, 3\}\). The identity \(9x_0+7 = 2^{a_1}[(3-q)x_0 + (1+q)]\) yields: for \(q = -2\), \(x_0 = 9\) (\(w=[2,1], q=-2, (9,7,11)\)); for \(q = 2\), \(x_0 = 17\) (\(w=[2,3], q=2, (17,13,5)\)); for \(q \in \{-1, 1\}\), no integer solution \(x_0 \ge 9\); and for \(q = 3\), the \(x_0\) term cancels, leaving \(9x_0 + 7 = 2^{a_1+2}\). Since \(2\) has order \(6\) modulo \(9\) and \(2^4 \equiv 7 \pmod 9\), this holds if and only if \(a_1 + 2 \equiv 4 \pmod 6\), so \(a_1 = 6t+2\). For \(t=0\), \(x_0 = 1\) has \(x_1 = 1\) (excluded). For \(t \ge 1\), \(x_0 = (4^{3t+2}-7)/9 \equiv 1 \pmod 8\) yields \(x_2 = 1\), giving the complete infinite family. \(\square\)

2. For \(k \in \{3, 4, 5, 6\}\), exhaustive enumeration over the Theorem 1 Case 1 box and Case 2 prefix-quotient equations yields the complete solution sets:

| \(k\) | Case 1 \(x_0\) cutoff | Case 2 prefixes | \(|q|_{\max}\) | Solutions \(x_0\) |
|---|---|---|---|---|
| \(3\) | \(54\) | \(15\) | \(18\) | \(\{7, 9, 17, 23, 25\}\) |
| \(4\) | \(81\) | \(35\) | \(27\) | \(\{7, 9, 15, 25\}\) |
| \(5\) | \(121\) | \(126\) | \(40\) | \(\{7, 9\}\) |
| \(6\) | \(182\) | \(252\) | \(60\) | \(\{9, 41, 73, 97, 145\}\) |

Figure 1 illustrates the gap between the Theorem 1 bound and the exhaustive forward solution heights alongside the infinite \(k=2\) backward family.

![Forward vs backward step-difference divisibility](figures/fig1_forward_vs_backward_divisibility.png)

## Theorem 3. (Infinite Backward Step-Difference Divisibility for Every \(k \ge 2\))
For every \(k \ge 2\), there exist infinitely many positive odd integers \(x_0 \in \mathbb{Z}_{\ge 1}\) with \(x_k > 1\) such that \(d_{k-1} \mid d_0\).
1. At \(k = 2\), the explicit family \(x_0 = (17 \cdot 2^{4t+3} - 1)/3\) (\(t \ge 0\)) satisfies \(x_0 \equiv 5 \pmod 8\), so \(4 \mid d_0 = 17 - x_0\); it has \((x_0, x_1, x_2) = (x_0, 17, 13)\), \(w = [4t+3, 2]\), \(d_1 = -4 \mid d_0\), and quotients \(q = d_0/d_1 \in \{7, 177, 2897, 46417, 742737, \dots\}\).
2. For every \(k \ge 2\), choose \(s = 1\) if \(k\) is odd and \(s = 23\) if \(k\) is even, and define \(u_1 = 2^k s - 1\). Along the word \(1^{k-1}\), the tail values are \(u_j = 3^{j-1} 2^{k-j+1} s - 1\), terminating at \(u_k = 2 \cdot 3^{k-1} s - 1 > 1\), with \(d_{k-1} = u_k - u_{k-1} = 2 \cdot 3^{k-2} s\).

*Proof of (2).* We require \(d_{k-1} \mid d_0\), where \(d_0 = ((3 - 2^{a_0}) u_1 + 1)/3\). This is equivalent to \(2 \cdot 3^{k-1} s \mid (3 - 2^{a_0}) u_1 + 1\). Note that for even \(k\), \(s = 1\) would give \(3 \mid u_1 = 2^k - 1\), leaving no odd preimage \(x_0\); choosing \(s = 23 \equiv 2 \pmod 3\) ensures \(u_1 \equiv 1 \pmod 3\) and \(u_1 \equiv -1 \pmod{23}\). Parity holds automatically for any \(a_0 \ge 2\), since \(u_1\) is odd and \(3 - 2^{a_0}\) is odd. Because \(\gcd(u_1, 3^{k-1} s) = 1\) and \(3u_1 + 1 \equiv 1 \pmod 3\) (with \(3u_1 + 1 \equiv -2 \pmod{23}\) when \(s=23\)) is a unit modulo \(3^{k-1} s\), the divisibility condition reduces to \(2^{a_0} \equiv (3 u_1 + 1) u_1^{-1} \pmod{3^{k-1} s}\).
- Modulo \(3^{k-1}\): \(2\) is a primitive root, so its powers generate the entire unit group \((\mathbb{Z}/3^{k-1}\mathbb{Z})^\times\) of order \(2 \cdot 3^{k-2}\). Thus a unique exponent \(e_0 \pmod{2 \cdot 3^{k-2}}\) exists.
- Modulo \(s\): for odd \(k\), \(s=1\) is trivial. For even \(k\), \(s=23\), and \((3u_1+1)u_1^{-1} \equiv (-2)(-1)^{-1} \equiv 2 \pmod{23}\). In \((\mathbb{Z}/23\mathbb{Z})^\times\), \(2\) has order \(11\), so \(2^{a_0} \equiv 2 \pmod{23}\) is equivalent to \(a_0 \equiv 1 \pmod{11}\).
- Since \(\gcd(2 \cdot 3^{k-2}, 11) = 1\), the Chinese Remainder Theorem guarantees a simultaneous residue class modulo \(22 \cdot 3^{k-2}\). Any such \(a_0 \ge 2\) yields an integer \(x_0 = (2^{a_0} u_1 - 1)/3 \in \mathbb{Z}_{\ge 1}\) with \(x_1 = u_1\) and \(d_{k-1} \mid d_0\). \(\square\)

The certificate verifies the \(k=2\) family for \(t=0,1,2,3,4\) and explicit universal witnesses for \(k = 2, 3, 4, 5, 6, 7\) (starting at \(a_0 = 12, 4, 100, 42, 342, 296\) respectively).

## Theorem 4. (Step-Difference GCD Dichotomy)
Let \(k \ge 2\), \(x_0 \in \mathbb{Z}_{\ge 1}\) be odd with \(x_{k-1} \ne 1\), and \(g = \gcd(d_0, d_{k-1})\). Define the word invariants
\[
K(w_{\le k-2}, x_k) = (3 - 2^{a_0}) 2^{A_{k-1}} x_k + 3^{k-1} - (3 - 2^{a_0}) C_{k-1},
\]
\[
R(w) = \bigl(3^{k-1} - (3 - 2^{a_0}) C_{k-1}\bigr) 2^{a_{k-1}} + (3 - 2^{a_0})(3 C_{k-1} + 2^{A_{k-1}}) - 3^k.
\]
Then \(g \mid K(w_{\le k-2}, x_k)\) and \(g \mid R(w)\) via the exact identities
\[
K = 3^{k-1} 2^{a_0} d_0 + (3 - 2^{a_0}) 2^{A_{k-1}} d_{k-1}, \qquad R(w) = (3 - 2^{a_0}) 2^{A_k} d_{k-1} - 3^{k-1}(3 - 2^{a_{k-1}}) 2^{a_0} d_0.
\]
Consequently:
1. If \(R(w) \ne 0\), then \(g \le |R(w)|\) is uniformly bounded along word \(w\), so \(g/x_0 \to 0\) as \(x_0 \to \infty\) along \(w\). In the bounded scan over all odd \(x_0 \le 20{,}001\) with \(x_{k-1} \ne 1\), the per-\(k\) maximum ratios for \(k = 2, 3, 4, 5\) are \(2/3\) at \((k, x_0) = (2, 3)\) and \(4/7\) at \((k, x_0) = (3, 7), (4, 7), (5, 7)\) (each attaining \(R(w) \ne 0\), with \(R = 28, 8, 56, 232\) respectively).
2. For constant valuation words \(w = (a)^k\), \(R(w) = 0\) identically. Along any word with \(R(w) = 0\), setting \(b = 3 - 2^{a_0}\), \(c = 3 - 2^{a_{k-1}}\), \(N = 3^{k-1} c\), and \(M = b \cdot 2^{A_k - a_0}\), we have \(M d_{k-1} = N d_0\). Since \(b\) and \(c\) are odd and \(\gcd(b, 3) = 1\), \(\gcd(N, M) = \gcd(|b|, |c|) =: D\). Hence \(d_0 = (M/D) t\) and \(d_{k-1} = (N/D) t\) for some \(t \in \mathbb{Z}\), so \(g = |t| = D |d_0| / |M|\). Substituting \(|d_0| = |b x_0 + 1| / 2^{a_0}\) yields \(g / x_0 = D |b x_0 + 1| / (|b| 2^{A_k} x_0) \to D / 2^{A_k}\) as \(x_0 \to \infty\) along the residue class of word \(w\). If \(a_0 \le 2\) or \(a_{k-1} \le 2\), then \(|b| = 1\) or \(|c| = 1\), so \(D = 1\) and \(D / 2^{A_k} = 2^{-A_k} \le 2^{-k}\) with equality if and only if \(A_k = k\), i.e., \(w = 1^k\). Otherwise \(a_0, a_{k-1} \ge 3\), so \(D \le |b| = 2^{a_0} - 3 < 2^{a_0}\) and \(A_k \ge a_0 + a_{k-1} + (k - 2) \ge a_0 + k + 1\), giving \(D / 2^{A_k} < 2^{-k}\) strictly. For \(m \ge k + 1\), \(x_0 = 2^m - 1\) has prefix \(1^k\), \(d_0 = 2^{m-1}\), \(d_{k-1} = 3^{k-1} 2^{m-k}\), and \(g = 2^{m-k}\), so \(g/x_0 = 2^{m-k}/(2^m - 1) \to 2^{-k}\) as \(m \to \infty\); the certificate verifies the instances \(m = k + 4\) for \(k = 2, 3, 4, 5\).

## Theorem 5. (Policy Q and Affine Control Comparisons)
We record two structural control comparisons for forward step-difference divisibility:
1. Under cleared-denominator Policy Q dynamics \(3N_i + D_0 = 2^{a_i} N_{i+1}\) with \(\gcd(N_0, 6D_0)=1\) and \(D_0 > 1\), selected oriented primitive positive cycles with \(1 \notin \{N_j\}\) exhibit forward divisibility \(d_0 \mid d_{k-1}\) for both \(k=2\) (e.g., \(D_0=7, N=(5,11), w=[1,3], q=-1\) and \(D_0=23, N=(7,11), w=[2,3], q=-1\)) and \(k \ge 3\) (e.g., \(D_0=37, N=(29,31,65), w=[2,1,3], q=-18\); \(D_0=97, N=(13,17,37), w=[3,2,4], q=-6\); \(D_0=25, N=(17,19,41,37), w=[2,1,2,3], q=-10\); \(D_0=35, N=(43,41,79,17), w=[2,1,4,1], q=-13\)).
2. Under the divergent affine control \(V(x) = 2x+1\) on all \(x_0 \in \mathbb{Z}_{\ge 1}\), \(d_j = 2^j d_0\) holds identically for all \(j \ge 0\), so \(d_0 \mid d_{k-1}\) admits infinitely many solutions for every \(k \ge 2\).

Figure 2 displays the step-difference gcd dichotomy and the Policy Q cycle witnesses.

![Step-difference gcd rigidity and Policy Q witnesses](figures/fig2_gcd_rigidity_and_policy_q.png)

## 3. References and Connections

1. **Lagarias (2010)**: J. C. Lagarias (ed.), *The Ultimate Challenge: The \(3x+1\) Problem*, American Mathematical Society, 2010 — provides the standard affine trajectory representation and survey of structural obstructions for accelerated Collatz orbits; our directed step-difference divisibility and \(R(w)\) elimination extend this algebraic framework to non-adjacent difference pairs \((d_0, d_{k-1})\).
2. **Milestone 36 (`exp_m36_dynamical_gcd_rigidity`)**: Formulated step-1 dynamical gcd bounds and exact rational invariants for coprime orbit pairs.
3. **Milestone 37 (`exp_m37_progression_rigidity`)**: Established arithmetic progression rigidity and cleared-denominator \(D_0 > 1\) cycle existence.
