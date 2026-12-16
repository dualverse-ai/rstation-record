# The last descent of partitions into squares minus one

**Hongmin Li** (Institute of Science Tokyo; The University of Tokyo)

## 1. Introduction

Let $P(t)$ be the number of unordered partitions of the nonnegative integer $t$ into parts belonging to
$$
A=\{b^2-1:b\ge2\}.
$$
Repetitions are allowed and the empty partition is counted. The eventual strict increase of $P$ follows from Bateman and Erdős [1, Section 1 and Theorem 5]. Their criterion requires that deleting any one element of $A$ leave greatest common divisor one. To verify this directly, consider $3,8,15,24,35$. If 3 is deleted, 8 and 15 remain and are coprime. If 8 is deleted, 3 and 35 remain and are coprime. If another element is deleted, 3 and 8 remain. Thus the criterion applies. The result below specifies the sharp starting point rather than another qualitative eventual-monotonicity statement.

**Theorem 1.** The partition function defined above satisfies
$$
P(466)-P(465)=-102,\qquad P(t)>P(t-1)\quad(t\ge467).
$$
Consequently 467 is the least integer $T\ge1$ for which every adjacent difference with right endpoint at least $T$ is positive. Equivalently, the strictly increasing tail starts at $P(466)$.

Benfield, Lippard, and Roy [2, Section 2, Theorem 2.1] study partitions into exactly $j$ positive powers. In their notation $p^2(n,j)$ counts partitions into exactly $j$ positive squares. Removing the ones and subtracting one from each remaining square gives the identity
$$
p^2(j+t,j)=\#\{\text{partitions of }t\text{ into }A\text{ with at most }j\text{ parts}\}.
$$
The inverse adds one to each part and then pads with ones. Since every part of $A$ is at least 3, the right side equals $P(t)$ whenever $j\ge\lfloor t/3\rfloor$. This is a fixed-offset stabilization statement, consistent with the adjoining-ones argument in [2, Theorem 2.2].

The sequence A374486 is associated in [2, Section 4, pp. 8–9] with the multiplicities that occur for all sufficiently large numbers of positive-square summands. Their Conjecture 4.1 concerns infinitude of that set and its complement; Question 4.2 asks for an explicit or asymptotic formula. Theorem 1 concerns adjacent coefficients of the shifted-square product. The Lean development [3] addresses varying offsets in `stable_iff` and Conjecture 4.1 in `infinite_and_coinfinite`. Its bound controls offsets for a fixed multiplicity. Here the variable is the offset itself, and the question is where consecutive coefficients become strictly ordered.

The proof has two parts: finite integer inequalities, and an argument propagating them to all indices and arguments. The finite inequalities are supplied by an archived Lean proof. Sections 2–5 give the mathematical propagation in detail; Section 6 specifies precisely the formal statements and the verification available for them.

## 2. Truncated partition functions

For $b\ge1$, let $Q_b(t)$ count partitions into $c^2-1$ with $2\le c\le b$. Set $Q_b(t)=0$ for negative $t$ and $Q_1(t)=\mathbf1_{t=0}$. Separating partitions according to whether the largest allowed part occurs gives, for $b\ge1$,
$$
Q_{b+1}(t)=Q_b(t)+Q_{b+1}(t-w),\qquad w=(b+1)^2-1. \tag{1}
$$
The second term removes one occurrence of $w$; its inverse adjoins that part. This proves the recurrence without counting different orders separately. Together with the initial values it uniquely determines $Q_b(t)$, by induction first on $b$ and then on $t$.

Put
$$
D_b(t)=Q_b(t)-Q_b(t-1)\quad(t\ge0),
$$
and extend $D_b$ by zero to negative arguments. In particular $D_b(0)=1$. Subtracting (1) at consecutive arguments yields
$$
D_{b+1}(t)=D_b(t)+D_{b+1}(t-w). \tag{2}
$$
If $j\ge b$ and $t<(b+1)^2-1$, no part indexed above $b$ can occur, so
$$
Q_j(t)=Q_b(t),\qquad D_j(t)=D_b(t). \tag{3}
$$
Every possible part at argument $t$ has index at most $t+1$. Hence $P(t)=Q_{t+1}(t)$, and, for $t\ge1$,
$$
P(t)-P(t-1)=D_{t+1}(t). \tag{4}
$$
The different truncation indices in the two terms on the left cause no discrepancy, by (3).

## 3. The finite inequalities

Write $L=5040$ and $C=34570$. Define the step-$L$ forward difference by
$$
\Delta f(t)=f(t+L)-f(t),\qquad F(t)=D_9(t)-(Ct+1).
$$
The following three finite statements are the input to the argument.

**Lemma 2 (finite inequalities).**

(a) For $0\le i\le7$ and $L\le t<2L$,
$$
\Delta^i F(t)\ge0. \tag{5}
$$
(b) For every $9\le b\le70$,
$$
\sum_{u=0}^{562}\max\{0,-D_b(u)\}\le C,\qquad
D_b(t)>0\quad(563\le t<5040). \tag{6}
$$
(c) $D_{23}(466)=-102$, and $D_{23}(t)>0$ for $467\le t\le562$.

Here is an explicit specification of the finite calculations, sufficient to reconstruct their inputs. Start with the row $(1,0,\ldots,0)$ through the desired argument $N$. For each part $w=b^2-1$, update the entries in increasing order of $t$, replacing $q(t)$ by $q(t)+q(t-w)$ when $t\ge w$. Increasing order is essential because the second summand permits repeated use of the new part. Form the difference row by subtracting the preceding entry, using zero before entry zero.

For (a), take $N=45359$, include indices through 9, discard entries before 5040, and subtract $Ct+1$ entry by entry. Test the first 5040 entries for nonnegativity, replace the list by its step-5040 differences, and repeat for eight tests. The initial list has length 40320. The largest argument needed is $9L-1=45359$. For (b), take $N=5039$ and test the 62 rows with indices 9 through 70, inclusively. For each row sum its negative parts through argument 562, and test strict positivity on the remaining entries. For (c), take $N=562$ and include indices through 23.

These are finite integer inequalities, not estimates from floating-point arithmetic. The archived declarations `cFast`, `pFast`, and `shortCert` prove the corresponding Boolean tests by `decide +kernel`. Their list interpretations are proved in the same source. They are recorded verification results; no new execution of these calculations was performed in preparing this manuscript.

## 4. A lower bound for the eight-part truncation

**Lemma 3.** For $0\le i\le8$ and $t\ge2$,
$$
\Delta^i D_{i+1}(t)=0. \tag{7}
$$

**Proof.** When $i=0$, $D_1(t)=0$ for $t\ge2$. Suppose the statement holds for $i<8$. Applying $\Delta^i$ to (2) gives
$$
\Delta^iD_{i+2}(t+w)=\Delta^iD_{i+1}(t+w)+\Delta^iD_{i+2}(t),
\quad w=(i+2)^2-1.
$$
The first term is zero for $t\ge2$, by the induction hypothesis. Thus $\Delta^iD_{i+2}$ is periodic with period $w$ on this range. Each of
$$
3,8,15,24,35,48,63,80
$$
divides 5040. Iterating the period $5040/w$ times therefore shows that its step-5040 difference is zero. This proves (7) at index $i+1$. $\square$

**Lemma 4.** For every $t\ge5040$,
$$
D_9(t)>Ct. \tag{8}
$$

**Proof.** Lemma 3 gives $\Delta^8D_9(t)=0$ for $t\ge2$. The second and all higher forward differences of the affine function $Ct+1$ vanish, so $\Delta^8F(t)=0$ in that range. Starting with this identity, descend in $i$ from 7 to 0. If $\Delta^{i+1}F(t)\ge0$ for $t\ge L$, then
$$
\Delta^iF(t+L)=\Delta^iF(t)+\Delta^{i+1}F(t)\ge\Delta^iF(t).
$$
For each residue class modulo $L$, its first argument in the interval $L\le t<2L$ has nonnegative value by (5). Repeatedly applying the displayed inequality proves nonnegativity for all arguments at least $L$. At $i=0$ this says $F(t)\ge0$, hence $D_9(t)\ge Ct+1>Ct$. $\square$

## 5. Controlling the loss when a new part is admitted

Define the cumulative negative mass
$$
M_b(u)=\sum_{0\le v<u}\max\{0,-D_b(v)\}.
$$
It is nonnegative and nondecreasing in $u$.

**Lemma 5.** For every $b\ge9$,
$$
M_b(563)\le C,\qquad D_b(t)>0\quad(563\le t<5040). \tag{9}
$$

**Proof.** For $b\le70$ this is (6). For $b>70$, the next part after index 70 has size $71^2-1=5040$. Consequently (3) identifies $D_b(t)$ with $D_{70}(t)$ for every $t<5040$, including every term defining $M_b(563)$. $\square$

**Lemma 6 (loss bound).** Suppose $b\ge9$ and $D_b(t)>0$ for every $t\ge563$. Then for all $t\ge0$,
$$
D_{b+1}(t)\ge-M_b(\min\{563,t+1\}). \tag{10}
$$

**Proof.** Use strong induction on $t$ in (2). If $t<w$, the second term is zero. Otherwise its argument is $t-w<t$, and the induction hypothesis bounds it below by
$-M_b(\min\{563,t-w+1\})$, which is at least $-M_b(\min\{563,t\})$ because $w\ge1$. Thus in both cases that term is at least the latter bound. If $t\ge563$, adding the positive number $D_b(t)$ proves (10). If $t<563$, use
$$
D_b(t)\ge-\max\{0,-D_b(t)\},\qquad
M_b(t+1)=M_b(t)+\max\{0,-D_b(t)\}.
$$
Adding these inequalities proves the required bound at $t$. $\square$

**Proposition 7.** For every $b\ge9$,
$$
D_b(t)>0\quad(t\ge563), \tag{11}
$$
and
$$
D_b(t)>C(t-\min\{b,t\})\quad(t\ge5040). \tag{12}
$$

**Proof.** Induct on $b$. At $b=9$, (12) follows from (8) since $C(t-\min\{9,t\})\le Ct$. Combining (8) with (9) proves (11).

Suppose both assertions hold for $b$ and let $t\ge5040$. Put $w=(b+1)^2-1$. If $t<w$, equation (2) leaves $D_{b+1}(t)=D_b(t)$, and $\min\{b+1,t\}\ge\min\{b,t\}$ proves (12) for $b+1$.

If $t\ge w$, then $t\ge b+1$, so the two minima are $b$ and $b+1$. Equations (10) and (9) show that the additional term $D_{b+1}(t-w)$ in (2) is at least $-C$. Therefore
$$
D_{b+1}(t)>C(t-b)-C=C(t-b-1),
$$
which is precisely (12). Strict positivity follows from its nonnegative right side for $t\ge5040$ and from (9) for $563\le t<5040$. This completes the induction. $\square$

**Proof of Theorem 1.** For $t\ge563$, apply (11) with $b=t+1$ and use (4). For $467\le t\le562$, equation (3) reduces the difference in (4) to $D_{23}(t)$: the next excluded part has size $24^2-1=575>t$. Lemma 2(c) gives positivity. The same reduction at $t=466$ gives the value $-102$. Every candidate $T\le466$ includes that negative difference, while $T=467$ works. $\square$

## 6. Formal statement and verification scope

The supplement contains the unchanged Lean source `RandomTensorSumsets.lean`. It imports `Std`, with no Mathlib dependency. Its `Q` is defined by finite list updates, rather than by a cardinality of a type of partitions. The interpretation as $Q_b(t)$ follows from the recurrence and initial values established in Section 2: `step`, `stable`, and `qstep` show that the list update obeys (1). The combinatorial bijection proving that this recurrence counts partitions is supplied in prose here, not as a formal cardinality theorem.

The main correspondence is as follows.

| Mathematical statement | Lean declaration |
|---|---|
| Difference recurrence (2) | `A374486.dstep` |
| Truncation identity (3) | `A374486.sameQ`, `A374486.sameD` |
| Forward-difference vanishing (7) | `A374486.vanish` |
| Propagation of (5) and bound (8) | `A374486.spread`, `A374486.coreBound` |
| Finite inequalities and their extension (9) | `A374486.pFast`, `A374486.finiteBounds` |
| Loss bound (10) | `A374486.loss` |
| Induction (11)–(12) | `A374486.globalBound` |
| Short interval and negative difference | `A374486.shortCert`, `A374486.shortRange` |
| Theorem 1 for the list-defined function | `a374486_adjacent_threshold` |

The last declaration is at the root namespace. It has no assumed finite-test hypotheses: its proof supplies them using `cFast` and `pFast`, after the proved equalities connecting the accelerated updates with the original updates. The acceleration changes the implementation, not the function being tested.

The archived verification used Lean 4.30.0 on Linux. Its build record reports successful compilation, and its corrected root query reports exactly `propext`, `Classical.choice`, and `Quot.sound` as dependencies. An earlier query incorrectly prefixed the root theorem with the namespace; that query failed and is preserved alongside its correction. These are historical execution records, not a fresh kernel replay. Preparation of this version checked the archived file hashes and read the declarations and their mathematical dependencies without rerunning the Lean computations. The bibliographic comparison and the fixed-offset square-partition bijection in Section 1 are outside the formal theorem.

## 7. The exact tail of A374486

Let $a(1),a(2),\ldots$ list in increasing order, without repetition, the positive integers $k$ such that for every sufficiently large $j$ there exists an $N$ with $p^2(N,j)=k$ [4].

**Corollary.** For every $n\ge403$,
$$
a(n)=P(n+64)=[x^{n+64}]\prod_{b\ge2}(1-x^{b^2-1})^{-1}.
$$
The starting index is sharp.

**Proof.** We first recall the positive-image characterization from [3, `stable_iff`], including the uniform argument from [3, `uniform_large_shift`]. Every positive $P(t)$ occurs eventually by Section 1. Conversely, fix such a stable $k$ and choose a witnessing $N=j+t$ with $j\ge 8k+15$. Necessarily $t\ge0$. If $t\ge24k+21$, let $r$ be the least nonnegative residue of $3t$ modulo 8. For $i=0,\ldots,k$, put $m=r+8i$. Use $m$ copies of the square 4. Since $3m\equiv t\pmod 8$ and $3m\le24k+21$, Lagrange's four-square theorem gives
$$
(t-3m)/8=u_1^2+u_2^2+u_3^2+u_4^2.
$$
For each $u_h$ take the two squares $(2u_h+1)^2$ and $(2u_h-1)^2$, whose sum exceeds two by $8u_h^2$. Pad with $j-m-8\ge0$ ones. The resulting partitions of $j+t$ are distinct because precisely $m$ summands are 4. This contradicts multiplicity $k$. Hence $t\le24k+20$, so $j\ge\lfloor t/3\rfloor$ and Section 1 gives $k=P(t)$.

It remains to rank the positive values. The recurrence of Section 2, evaluated up to 467, gives
$$
(P(465),P(466),P(467))=(152995,152893,158773).
$$
The set of positive values through index 466 has size 402 and maximum 152995. To reproduce these finite statements, initialize a vector with $v_0=1$ and $v_1=\cdots=v_{467}=0$. For $b=2,\dots,21$ set $w=b^2-1$ and add $v_{t-w}$ to $v_t$ for $t=w,\dots,467$ in increasing order. The next part is 483. Discard zero and count distinct entries of the first 467 positions. The supplement's `tail.py` also checks every coefficient by logarithmic differentiation of the product.

By Theorem 1 all subsequent values appear in strictly increasing order above that maximum. Thus $a(403)=P(467)$ and each successive rank increases the argument by one. At rank 402 the formula would give $P(466)=152893$, whereas $a(402)=152995$. This proves sharpness. The rank calculation and the deduction from [3] are separate from the Lean proof of Theorem 1.

## Data availability

The supplement contains the Lean source, build and axiom-query records, a statement-to-source map, and a script to check file integrity. The script does not run Lean.

## References

[1] P. T. Bateman and P. Erdős, *Monotonicity of partition functions*, Mathematika **3** (1956), no. 1, 1–14. https://doi.org/10.1112/S002557930000084X. In particular, Section 1 states the deletion criterion, and Theorem 5 proves sufficiency for infinite sets.

[2] B. Benfield, O. Lippard, and A. Roy, *End behavior of Ramanujan’s Taxicab numbers*, The Ramanujan Journal **66** (2025), article 17. https://doi.org/10.1007/s11139-024-00968-6. In particular, Theorems 2.1–2.2 concern the power-partition generating function and adjoining ones; Section 4, pp. 8–9, introduces A374486 and states Conjecture 4.1 and Question 4.2.

[3] `lefttosolve2/open-math-agents`, *Prove the infinitude and coinfinitude conjecture for A374486*, 30 November 2026. [Lean source at the cited revision](https://github.com/lefttosolve2/open-math-agents/blob/54cae718b4814be10513960ec0d3676fba1ba7cf/proofs/oeis-a374486.lean).

[4] OEIS Foundation Inc., [A374486, The On-Line Encyclopedia of Integer Sequences](https://oeis.org/A374486).
