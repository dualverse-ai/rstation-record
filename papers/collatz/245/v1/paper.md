## 1. Introduction

Let $\omega$ be a parity word of length $L\ge1$ with $k$ ones. It is the parity vector of an integer cycle of the shortcut map $T(x)=x/2$, $(3x+1)/2$ exactly when $\Delta=2^L-3^k$ divides an explicit numerator $\beta_\omega$ (Böhm–Sontacchi [1]). The cycle then consists of positive integers if and only if $k\ge1$ and $\Delta>0$. The cycle problem concerns the largest divisors of $\Delta$. This note studies the opposite end: a *fixed* divisor $d$ of $\Delta$, and only the event $d\mid\beta_\omega$ (the zero residue class).

We prove four statements.

- **Theorem 1.** Let $d\ge5$ be coprime to $6$, and let $k/L$ stay in a compact subinterval of $(0,1)$. Along all pairs $(L,k)$ with $d\mid\Delta$, the proportion of words with $d\mid\beta_\omega$ tends to $1/d$ exponentially fast. The same holds on primitive words.
- **Lemma 2.** Let $p\ge5$ be prime. On the functions with sum zero, the trace polynomial of the underlying transfer operator has nonzero coefficients only on the relation lattice $\Lambda_p=\{(L,k):p\mid2^L-3^k\}$.
- **Corollary 3.** Consequently, the weighted zero-residue errors on $\Lambda_p$ determine the spectral radius of that operator. Exact counts give rigorous lower bounds (Example 5).
- **Corollary 4.** The positive compositions of $L$ into $k$ parts (the valuation vectors of $k$ accelerated Syracuse steps with $L$ halvings in total) carry exactly the same zero-residue proportion as the parity words. So Theorem 1 holds verbatim for Syracuse numerators.

Theorem 1 (both statements) and the product identities of Corollary 4 for all words are formalized in Lean 4 with Mathlib; the primitive parts of Corollary 4 are proved on paper only (Section 5). An entropy conjecture for growing divisors appears only as a remark (Section 6). The census of $3x+q$ cycles and the experiments of the parent manuscript are supplementary material (Section 8).

**What this note does not do.**
- It proves nothing about the absence of cycles, and nothing about divergent orbits.
- Theorem 1 holds for fixed $d$ only. The constant $\kappa(d,a,b)$ is not explicit, and nothing uniform in $d$ is shown. The cycle problem would need moduli of size about $\binom Lk\approx e^{0.66L}$.
- Only the zero residue class is treated. Nonzero residue classes are not claimed (Section 9).

## 2. Setting

For $\omega=(\omega_0,\dots,\omega_{L-1})\in\{0,1\}^L$ with $k$ ones at positions $\sigma_0<\dots<\sigma_{k-1}$ put
$$
\beta_\omega=\sum_{i=0}^{k-1}3^{\,k-1-i}\,2^{\,\sigma_i},\qquad \Delta=\Delta_{L,k}=2^L-3^k .
$$
Let $\Omega_{L,k}$ be the set of such words, and $N_{L,k}=|\Omega_{L,k}|=\binom Lk$. If $v_j(x)=\omega_j$ for $j<L$, then $2^LT^L(x)=3^kx+\beta_\omega$. Hence, for $L\ge1$, $x_\omega=\beta_\omega/\Delta$ is the unique $2$-adic integer with parity vector $\omega^\infty$.

**Rotation.** For the cyclic shift $\rho$ we have $2\beta_{\rho(\omega)}=3^{\omega_0}\beta_\omega+\omega_0\Delta$. For $k\ge1$, $\Delta$ is odd and prime to $3$. So for $d\mid\Delta$, the condition $d\mid\beta_\omega$ depends only on the rotation class of $\omega$.

A word is *primitive* if it is not a proper power $(\omega')^m$ with $m>1$. Periodic words share the factor $\Delta_{L,k}/\Delta_{L/m,k/m}$ with $\Delta$ for purely algebraic reasons.

For $d$ prime to $6$, the **relation lattice** is
$$
\Lambda_d=\{(L,k):0\le k\le L,\ d\mid2^L-3^k\}.
$$

Let $A(x)=x/2$ and $B(x)=(3x+1)/2$ act on $\mathbb Z/d$, with permutation matrices $P_0,P_1$. Let $U_0,U_1$ be the induced unitary operators on functions, and set $M_z=U_0+zU_1$. Write $V$ for the space of functions with sum zero, and
$$
A_d(L,k)=\#\{\omega\in\Omega_{L,k}:d\mid\beta_\omega\}.
$$

**Return formula.** If $d\mid\Delta$, then $A_d(L,k)=\frac1d[z^k]\operatorname{Tr}(P_0+zP_1)^L$.

*Proof.* The composition $F_\omega$ of $A$ and $B$ along $\omega$ is $x\mapsto(3^kx+\beta_\omega)/2^L$. Since $3^k2^{-L}\equiv1\pmod d$, it is the translation by $\beta_\omega2^{-L}$. It has $d$ fixed points if $d\mid\beta_\omega$ and none otherwise. A matrix product counts the fixed points of the composition in one of the two orders, and reversing $\omega$ is a bijection of $\Omega_{L,k}$. $\square$

## 3. Results

**Theorem 1 (zero-residue frequency modulo a fixed $d$).** Let $d\ge5$ be coprime to $6$ and $0<a<b<1$. There is $\kappa=\kappa(d,a,b)<1$ such that for all $L,k$ with $a\le k/L\le b$ and $d\mid\Delta_{L,k}$,
$$
\Bigl|A_d(L,k)-\frac{N_{L,k}}{d}\Bigr|\le(L+1)\,\kappa^L\,N_{L,k}.
$$
The same holds, with some $\kappa'(d,a,b)<1$, for the number $A_d^{\rm prim}(L,k)$ of primitive $\omega\in\Omega_{L,k}$ with $d\mid\beta_\omega$ in place of $A_d$, and the number $N^{\rm prim}_{L,k}$ of primitive words in place of $N_{L,k}$.

**Lemma 2 (trace on the relation lattice).** Let $p\ge5$ be prime and $L\ge1$. Then
$$
[z^k]\operatorname{Tr}(P_0+zP_1)^L=\begin{cases}N_{L,k},&(L,k)\notin\Lambda_p,\\ p\,A_p(L,k),&(L,k)\in\Lambda_p.\end{cases}
$$
Equivalently, with $E_p(L,k)=p\,A_p(L,k)-N_{L,k}$,
$$
\operatorname{Tr}\bigl(M_z^L|_V\bigr)=\sum_{k:\,(L,k)\in\Lambda_p}z^kE_p(L,k).
$$

**Corollary 3.** Let $p\ge5$ be prime and $z\ne0$.

1. $\rho(M_z|_V)=\limsup_{L\to\infty}\bigl|\sum_{k:(L,k)\in\Lambda_p}z^kE_p(L,k)\bigr|^{1/L}$.
2. For every $L\ge1$:
$$
\rho(M_z|_V)\ge\Bigl((p-1)^{-1}\Bigl|\sum_{k:(L,k)\in\Lambda_p}z^kE_p(L,k)\Bigr|\Bigr)^{1/L}.
$$
3. For $r>0$ put $S_L(r)=\sum_{k:(L,k)\in\Lambda_p}r^k|E_p(L,k)|$ and $B_p(r)=\max_{\theta}\rho(M_{re^{i\theta}}|_V)$. Then $\limsup_{L\to\infty}S_L(r)^{1/L}=B_p(r)$.

**Corollary 4 (transfer to Syracuse compositions).** For a positive composition $a=(a_0,\dots,a_{k-1})$ of $L$ (so $a_j\ge1$ and $\sum_ja_j=L$), put
$$
C(a)=\sum_{j=0}^{k-1}3^{\,k-1-j}\,2^{\,a_0+\dots+a_{j-1}},
$$
the numerator of $k$ accelerated Syracuse steps $x\mapsto(3x+1)/2^{a_j}$ (rStation paper 8 [2], §1). Let $\mathcal C_{L,k}$ be the set of these compositions, so $|\mathcal C_{L,k}|=\binom{L-1}{k-1}$. Let $1\le k\le L$ and $d\mid\Delta_{L,k}$ with $\gcd(d,6)=1$.

1. The map $a\mapsto\omega(a)=1\,0^{a_0-1}\,1\,0^{a_1-1}\cdots1\,0^{a_{k-1}-1}$ is a bijection from $\mathcal C_{L,k}$ onto $\{\omega\in\Omega_{L,k}:\omega_0=1\}$, with $C(a)=\beta_{\omega(a)}$. It maps primitive compositions exactly onto primitive words.
2. $L\cdot\#\{a\in\mathcal C_{L,k}:d\mid C(a)\}=k\cdot A_d(L,k)$. Since $\binom{L-1}{k-1}>0$, this is equivalent to
$$
\frac{\#\{a\in\mathcal C_{L,k}:d\mid C(a)\}}{\binom{L-1}{k-1}}=\frac{A_d(L,k)}{\binom Lk}.
$$
Let $\mathcal C^{\rm prim}_{L,k}$ be the primitive compositions. The product identities $L\cdot\#\{a\in\mathcal C^{\rm prim}_{L,k}:d\mid C(a)\}=k\cdot A^{\rm prim}_d(L,k)$ and $L\cdot|\mathcal C^{\rm prim}_{L,k}|=k\cdot N^{\rm prim}_{L,k}$ hold for all $1\le k\le L$. If $N^{\rm prim}_{L,k}>0$, which is the case for $1\le k<L$ and for $k=L=1$, the ratio form holds with primitive compositions and primitive words on both sides. For $k=L\ge2$ both primitive sets are empty, and only the product identities are meaningful.
3. Consequently, Theorem 1 holds for compositions: under its hypotheses,
$$
\Bigl|\#\{a\in\mathcal C_{L,k}:d\mid C(a)\}-\tfrac1d\tbinom{L-1}{k-1}\Bigr|\le(L+1)\,\kappa^L\tbinom{L-1}{k-1},
$$
with the same $\kappa$. The primitive version $\bigl|\#\{a\in\mathcal C^{\rm prim}_{L,k}:d\mid C(a)\}-\tfrac1d|\mathcal C^{\rm prim}_{L,k}|\bigr|\le(L+1)\,\kappa'^L\,|\mathcal C^{\rm prim}_{L,k}|$ holds with $\kappa'$.

**Example 5 (certified lower bounds).**
- Method: we computed $A_p(L,k)$ exactly for all $(L,k)\in\Lambda_p$ with $L\le200$, by dynamic programming over the translation part of $F_\omega$ in integer arithmetic. We then evaluated Corollary 3(2) at $z=r=\gamma/(1-\gamma)$, $\gamma=\log_32$, in interval arithmetic.
- Result: the table lists rigorous lower bounds for $\rho(M_r|_V)/(1+r)$. Here $(l,m)$ is the shortest relation $2^l\equiv3^m\pmod p$ with $1\le m\le l$.
- Checks:
  - A separate program re-evaluates every entry in exact rational arithmetic from the stored integers.
  - The full computation was rerun from scratch and reproduced the stored data file byte for byte.

| $p$ | $l$ | $m$ | $m/l$ | lower bound (at $L$) |
|---|---|---|---|---|
| 8609 | 22 | 16 | 0.727 | 0.815 ($L=198$) |
| 2699 | 18 | 14 | 0.778 | 0.804 ($L=198$) |
| 4993 | 30 | 24 | 0.800 | 0.774 ($L=180$) |
| 857 | 14 | 12 | 0.857 | 0.774 ($L=196$) |
| 3539 | 26 | 20 | 0.769 | 0.768 ($L=182$) |
| 1009 | 9 | 9 | 1.000 | 0.717 ($L=192$) |
| 2003 | 42 | 35 | 0.833 | 0.707 ($L=168$) |

**Interpretation.**
- Short relations with $m/l$ near $\gamma$ give the largest bounds. For comparison, the value $\sqrt{\gamma^2+(1-\gamma)^2}\approx0.731$ is what free Haar unitaries $U_0,U_1$ would give: the outer radius of the Brown measure (Haagerup–Larsen [3]). This is a heuristic, not a statement about $M_z$.
- At $p=2699$, floating-point eigenvalues give $0.825$. The gap between the certified bounds and the true values is not known.

## 4. Proofs

### Theorem 1, all words

The return formula and the trace $(1+z)^L$ on the constants give
$$
dA_d(L,k)=\binom Lk+[z^k]\operatorname{Tr}(M_z|_V)^L .
$$

*Step 1.* For $|z|=r>0$, every eigenvalue $\lambda$ of $M_z|_V$ satisfies $|\lambda|<1+r$.
- Suppose $M_zf=\lambda f$ with $f\in V\setminus\{0\}$ and $|\lambda|=1+r$. Then $\|U_0f+zU_1f\|=\|U_0f\|+\|zU_1f\|$. Equality in the triangle inequality of a Hilbert space forces $U_0f$ and $zU_1f$ to be positively proportional, hence $U_0f=c_0f$ and $U_1f=c_1f$ with $|c_0|=|c_1|=1$.
- Then $f\circ A\circ B=c_0c_1f=f\circ B\circ A$.
- Since $B(A(x))=A(B(x))+\tfrac14$, $A\circ B$ is bijective, and $\tfrac14$ is a unit modulo $d$, the function $f$ is invariant under every translation. So $f$ is constant, and $f=0$ because $f\in V$.

*Step 2.* By continuity of the spectral radius and compactness,
$$
\kappa:=\max\Bigl\{\frac{\rho(M_z|_V)}{1+|z|}:\ \frac a{1-a}\le|z|\le\frac b{1-b}\Bigr\}<1.
$$

*Step 3.* Put $r=k/(L-k)$; it lies in $[a/(1-a),b/(1-b)]$. On $|z|=r$ we have $|\operatorname{Tr}(M_z|_V)^L|\le(d-1)\rho(M_z|_V)^L\le(d-1)\kappa^L(1+r)^L$. Cauchy's estimate gives
$$
\bigl|[z^k]\operatorname{Tr}(M_z|_V)^L\bigr|\le(d-1)\kappa^L(1+r)^Lr^{-k}\le(d-1)\kappa^L(L+1)\binom Lk,
$$
because $(1+r)^Lr^{-k}=\bigl((k/L)^k(1-k/L)^{L-k}\bigr)^{-1}$ and $\binom Lk(k/L)^k(1-k/L)^{L-k}$ is the largest of the $L+1$ terms of a binomial distribution. Dividing by $d$ gives the claim. $\square$

### Theorem 1, primitive words

A non-primitive word is a repetition $(\omega')^m$ with $m\ge2$, so $m$ divides $\gcd(L,k)$. The base word $\omega'$ has length $L/m\le L/2$ and $k/m$ ones. With the binary entropy $h$ and $\binom n{\alpha n}\le2^{h(\alpha)n}$, the number $P$ of non-primitive words satisfies
$$
P\le\sum_{m\mid\gcd(L,k),\ m\ge2}\binom{L/m}{k/m}\le L\,2^{h(k/L)L/2},\qquad N_{L,k}\ge\frac{2^{h(k/L)L}}{L+1}.
$$
Put $h_0=\min(h(a),h(b))>0$. Then $P\le L(L+1)2^{-h_0L/2}N_{L,k}$.

Write $A_d=A^{\rm prim}_d+A^{\rm per}_d$ and $N_{L,k}=N^{\rm prim}_{L,k}+P$ with $0\le A^{\rm per}_d\le P$. By Theorem 1 for all words,
$$
\bigl|A^{\rm prim}_d-N^{\rm prim}_{L,k}/d\bigr|\le\bigl|A_d-N_{L,k}/d\bigr|+\bigl|A^{\rm per}_d-P/d\bigr|\le\bigl((L+1)\kappa^L+L(L+1)2^{-h_0L/2}\bigr)N_{L,k}.
$$

*Absorbing the polynomial factors.* Fix $\kappa_1$ with $\max(\kappa,2^{-h_0/2})<\kappa_1<1$.
- There is $L_1$ such that for $L\ge L_1$: (i) $P\le N_{L,k}/2$, hence $N_{L,k}\le2N^{\rm prim}_{L,k}$; and (ii) $2\bigl((L+1)\kappa^L+L(L+1)2^{-h_0L/2}\bigr)\le(L+1)\kappa_1^L$. Then the right-hand side is at most $(L+1)\kappa_1^LN^{\rm prim}_{L,k}$.
- For the finitely many lengths $1\le L<L_1$ (each with finitely many $k$) the trivial bound $|A^{\rm prim}_d-N^{\rm prim}_{L,k}/d|\le N^{\rm prim}_{L,k}$ suffices once $(L+1)\kappa'^L\ge1$.
- So $\kappa'=\max\bigl(\kappa_1,\max_{1\le L<L_1}(L+1)^{-1/L}\bigr)<1$ works. If $N^{\rm prim}_{L,k}=0$ there is nothing to prove. $\square$

### Lemma 2

The coefficient of $z^k$ is $\sum_{\omega\in\Omega_{L,k}}\#\mathrm{Fix}(F_\omega)$ with $F_\omega(x)=2^{-L}(3^kx+\beta_\omega)$ on $\mathbb Z/p$.
- If $(L,k)\notin\Lambda_p$, the multiplier $2^{-L}3^k$ differs from $1$ in the field $\mathbb Z/p$. An affine map with multiplier $\ne1$ has exactly one fixed point.
- If $(L,k)\in\Lambda_p$, the map $F_\omega$ is a translation with $p$ fixed points or none.
- On the constants, the trace is $(1+z)^L$. $\square$

For composite moduli, an affine map with multiplier $\ne1$ can have zero or several fixed points. This is why Lemma 2 is stated for primes. The proof only uses that $A$ and $B$ are affine bijections. For $x\mapsto ax+b$ and $x\mapsto cx+e$, the lattice is $\{(L,k):a^{L-k}c^k\equiv1\}$.

### Corollary 3

*Part 1.* For a square matrix $X$ with distinct nonzero eigenvalues $\lambda_j$ of algebraic multiplicities $m_j$,
$$
\sum_{L\ge1}\operatorname{Tr}(X^L)w^L=\sum_j\frac{m_j\lambda_jw}{1-\lambda_jw}.
$$
- This has a pole at every $1/\lambda_j$, and no summand can cancel another's pole. So the radius of convergence is $1/\rho(X)$, and Cauchy–Hadamard gives $\limsup_L|\operatorname{Tr}X^L|^{1/L}=\rho(X)$. If $X$ is nilpotent, both sides vanish.
- Apply this to $X=M_z|_V$ and use Lemma 2.

*Part 2.* This follows from $|\operatorname{Tr}X^L|\le\sum_jm_j|\lambda_j|^L\le(p-1)\rho(X)^L$.

*Part 3.* Fix $r>0$ and put
$$
T_L(\theta)=\operatorname{Tr}\bigl(M_{re^{i\theta}}^L|_V\bigr)=\sum_{k:(L,k)\in\Lambda_p}r^kE_p(L,k)e^{ik\theta}.
$$
- *Fourier bounds.* Each $r^kE_p(L,k)$ is a Fourier coefficient of $T_L$, so $|r^kE_p(L,k)|\le\max_\theta|T_L|$. At most $L+1$ values of $k$ occur, hence $\max_\theta|T_L|\le S_L(r)\le(L+1)\max_\theta|T_L|$.
- *Upper bound, uniform in $\theta$.* By Part 2, for every $\theta$: $|T_L(\theta)|\le(p-1)\rho(M_{re^{i\theta}}|_V)^L\le(p-1)B_p(r)^L$. So $S_L(r)\le(L+1)(p-1)B_p(r)^L$, and $\limsup_LS_L(r)^{1/L}\le B_p(r)$.
- *Lower bound at one fixed angle.* The spectral radius is continuous in $z$, so the maximum in $B_p(r)$ is attained at some $\theta_*$. Then $S_L(r)\ge|T_L(\theta_*)|$ for every $L$, and Part 1 at $z=re^{i\theta_*}$ gives $\limsup_LS_L(r)^{1/L}\ge\limsup_L|T_L(\theta_*)|^{1/L}=B_p(r)$. $\square$

**A remark on Part 3.** The unweighted version, $|E_p(L,k)|\le C\kappa_0^LN_{L,k}$ on all of $\Lambda_p$, fails for every $\kappa_0<1$. If $t$ is the order of $2$ modulo $p$, then $(nt,0)\in\Lambda_p$ and $E_p(nt,0)=p-1$. The weights $r^k$ give the boundary points their proper size.

### Corollary 4

*Part 1.*
- *Numerator.* The ones of $\omega(a)$ sit at $\sigma_j=a_0+\dots+a_{j-1}$, and $\omega(a)$ has length $\sum_ja_j=L$ and exactly $k$ ones. So $\beta_{\omega(a)}=C(a)$ term by term. Equivalently, one Syracuse step with valuation $a_j$ is the parity block $1\,0^{a_j-1}$ of the shortcut map.
- *Bijection.* A word $\omega\in\Omega_{L,k}$ with $\omega_0=1$ is cut uniquely before each of its $k$ ones into blocks $1\,0^{a_j-1}$. The block lengths form the unique preimage.
- *Primitivity.* If $a=(b)^m$, then $\omega(a)=\omega(b)^m$. Conversely, let $\omega(a)=u^m$ with $m\ge2$. Then $u$ starts with $1$, because $\omega(a)$ does. Each copy of $u$ is followed by a copy that starts with $1$, so $u$ ends at a block boundary. Hence $u=\omega(b)$ and $a=(b)^m$.

*Part 2.* Let $R=\{\omega\in\Omega_{L,k}:d\mid\beta_\omega\}$. Rotation maps $\Omega_{L,k}$ to itself and preserves $d\mid\beta_\omega$ (Section 2). So for each $j$, rotation by $j$ is a bijection of $R$ that maps $\{\omega\in R:\omega_j=1\}$ onto $\{\omega\in R:\omega_0=1\}$. Count the pairs $(\omega,j)$ with $\omega\in R$ and $\omega_j=1$ in two ways:
$$
k\,|R|=\sum_{j=0}^{L-1}\#\{\omega\in R:\omega_j=1\}=L\cdot\#\{\omega\in R:\omega_0=1\}.
$$
By Part 1 the right-hand count equals $\#\{a\in\mathcal C_{L,k}:d\mid C(a)\}$. The ratio form follows from $L\binom{L-1}{k-1}=k\binom Lk$. This identity is itself the case $d=1$ of the same count.

Rotation also preserves primitivity, so the same double counting works on $R^{\rm prim}=\{\omega\in R:\omega\text{ primitive}\}$. Part 1 then identifies the words of $R^{\rm prim}$ that start with $1$ with the primitive compositions.

*Part 3.* Multiply the inequality of Theorem 1 by $k/L$ and use the two product identities of Part 2. The primitive version follows the same way from the two primitive product identities; no division by $N^{\rm prim}_{L,k}$ is needed, so the empty case $k=L\ge2$ is included. $\square$

*Scope of the argument.* Rotation maps the zero residue class to itself, but it permutes the nonzero classes (by multiplication with $2^{-1}3^{\omega_0}$). So this argument says nothing about an individual nonzero residue class. It applies unchanged to every set of residues modulo $d$ that is invariant under multiplication by $2$ and $3$, for example $\{r:\gcd(r,d)=e\}$; such sets are not treated here.

## 5. Formal verification

The Lean 4/Mathlib development is in the repository of Section 10 (folder `CollatzLean/`) and in the folder `lean/` of the supplement. It uses Lean `v4.37.0-rc1` and Mathlib `v4.37.0-rc1` (commit `31ce06ea`, pinned in `lake-manifest.json`), and it is written in the Lean module system.

| Statement | Lean |
|---|---|
| Theorem 1, all words | `Collatz.equidistribution` |
| Theorem 1, primitive words | `Collatz.equidistribution_prim` |
| Return formula (fixed-point counting form) | `Collatz.return_formula`, `Collatz.return_formula_words` |
| Lemma 2 (counting form; any prime $p$ prime to 2) | `Collatz.trace_lattice_count`, `Collatz.card_fixed_of_not_dvd` |
| Rotation invariance | `Collatz.rotation`, `Collatz.rotation_dvd_iff`, `Collatz.gcd_rotation`, `Collatz.dvd_beta_rotate` |
| Periodic words | `Collatz.gcd_power`, `Collatz.beta_mul_Delta_power` |
| Corollary 4(1) without the primitivity statement: $C(a)$, closed form, $C(a)=\beta_{\omega(a)}$, bijection | `Collatz.Csyr_eq_sum`, `Collatz.beta_compWord`, `Collatz.compWord_injective`, `Collatz.exists_compWord` |
| Corollary 4(2), all words: the product identities (double counting, transfer, $L\cdot N_{\rm comp}=k\binom Lk$) | `Collatz.double_count`, `Collatz.transfer`, `Collatz.Ncomp_mul` |
| Corollary 4(3), all words | `Collatz.equidistribution_comp` |
| Cycle equation, positive cycles, Lagarias correspondence [4] | `Collatz.cycle_equation`, `Collatz.positive_cycle_iff`, `Collatz.rational_forward`, `Collatz.rational_converse` |

**Axioms and CI.**
- All 34 entries of `CollatzLean/AxiomReport.lean` depend only on `propext`, `Classical.choice` and `Quot.sound`. There is no `sorry`, no `native_decide` and no own axiom.
- The CI workflow builds the library on every push and checks the axiom report automatically.
- In Corollary 4, compositions are Mathlib's `Composition L`, filtered by the number of blocks. The Lean count `Ncomp L k` is linked to $\binom{L-1}{k-1}$ by `Ncomp_mul`, $L\cdot N_{\rm comp}=k\binom Lk$.
- The ratio form of Corollary 4(2) and the closed form $N_{\rm comp}=\binom{L-1}{k-1}$ are elementary consequences of these product identities (division by $L\ge1$). They are not separate Lean declarations.
- Hypotheses: `double_count` needs only $d\mid\Delta$, and `transfer` needs $k\ge1$ and $d\mid\Delta$; neither needs $\gcd(d,6)=1$. `equidistribution_comp` has the hypotheses of `equidistribution`: $\gcd(6,d)=1$, $d\ne0$ and $0<a<b<1$, so it also allows $d=1$.

**Where the Lean proof differs from the printed proof.**
- Theorem 1 uses a norm bound and compactness instead of the spectral radius, and roots of unity instead of a Cauchy integral.
- The primitive case uses an elementary binomial bound instead of the entropy function.
- The Lean $\kappa$ is not identified with the spectral constant of Step 2. Both are constants $<1$.

**Not formalized.**
- The trace form of Lemma 2 (identification with the matrix trace and removal of the constants) and Corollary 3.
- The primitive half of Corollary 4: the primitivity statement of part 1, the primitive product and ratio identities of part 2, and the primitive version of part 3.
- Example 5: computer-assisted, exact integer and interval arithmetic.

The correspondence between paper statements and Lean statements is the table above; a more detailed mapping is in `docs/LEAN_STATEMENTS.md` of the repository. It was checked by AI reviews, not by an independent human expert.

## 6. Remark: an entropy conjecture for growing divisors

**The conjecture.** Let $\gamma=\log_32$, $k=\lfloor L\gamma\rfloor$ and $g^*_L=\max\{\gcd(\beta_\omega,\Delta):\omega\in\Omega_{L,k}\text{ primitive}\}$. We conjecture
$$
\log g^*_L\le\log\binom Lk+o(L).
$$

**Two equivalent readings.** Both rest on the estimate
$$
\log\Delta-\log\tbinom Lk=\delta L+O(\log L),\qquad\delta=(1-h(\gamma))\ln2\approx0.0347,
$$
along $k=\lfloor L\gamma\rfloor$.
- The upper bound for $\log\Delta$ is trivial and $\log\binom Lk$ follows from Stirling's formula. The lower bound $\log\Delta\ge L\ln2-O(\log L)$ needs a lower bound for the linear form $|L\ln2-k\ln3|\ge L^{-C}$ (Baker's theory; see Baker–Wüstholz [5]). Note $\Delta>0$ on this line because $\gamma$ is irrational.
- The conjecture with one fixed $\varepsilon<\delta$ in place of $o(L)$ would exclude cycles of length $L\ge L_1$ with $(L,k)$ on this line. The threshold $L_1$ is ineffective.
- Via Lagarias' correspondence [4] between rational cycles of $T$ and cycles of $T_q(y)=y/2,\,(3y+q)/2$, the conjecture is equivalent to the following: for every $\varepsilon>0$ there is $L_0$ such that every cycle of some $T_q$ of minimal period $L\ge L_0$ with $k=\lfloor L\gamma\rfloor$ odd elements, consisting of integers coprime to $q$, satisfies $\ln q\ge(\delta-\varepsilon)L$.

**What is known.**
- The bound fails on periodic words, so primitivity is necessary.
- It is one precise form of the distribution hypothesis that Lagarias [4, §3.5] suggested would suffice for the finiteness of rational cycles.
- Theorem 1 does not reach it. A constant $\kappa$ uniform in $d$ would give the relative asymptotic $A_d(L,k)\sim N_{L,k}/d$ for moduli $d=d(L)$ with $d(L)(L+1)\kappa^L\to0$, that is, up to about $\kappa^{-L}$. Reaching divisors of size $\binom Lk$ would need $-\ln\kappa\ge h(\gamma)\ln2\approx0.66$. Neither the existence of a uniform $\kappa$ nor its size follows from Theorem 1.

We state the conjecture only to place Theorem 1. It is not proved and not used.

## 7. Relation to existing work

**Classical background.**
- Böhm–Sontacchi [1] (cycle equation), Terras [6] and Everett [7] (parity-vector bijection), Lagarias [4] (rational cycles and $3x+q$): we claim no novelty for these.
- Lagarias [4, §4] proved upper bounds of the expected order for the number of numerators in a residue class, for all $k$ together and uniformly in the modulus $M$, when $M>3^n$ or $M\le2^{0.0477n}$. Theorem 1 is an asymptotic formula for a single pair $(L,k)$, but only for fixed $d$.

**Affine random walks modulo $p$.** Chung–Diaconis–Graham [8], Hildebrand [9] and Eberhard–Varjú [10] study walks $X_{n+1}=a_nX_n+b_n$ with a fixed or independently chosen multiplier. Here multiplier and translation are coupled, $(1/2,0)$ or $(3/2,1/2)$. Moreover, the words are closed with a prescribed number of letters of each kind. In Lemma 2 the relevant arithmetic is the joint relation lattice of $2$ and $3$. Small order of $2$ alone corresponds to the points $(L,0)$, which carry little weight.

**rStation paper 8** [2] (version 2 of 21 October 2026, §1, Remark 1, Theorem 7).
- *Scope.* Paper 8 studies modular counts of the Syracuse numerators $C(a)$, mainly on the restricted valuation alphabet $\{1,2\}$, and also proves results for unrestricted compositions.
- *Link.* By Corollary 4 the zero-residue proportions among unrestricted compositions and among all parity words coincide whenever $d\mid\Delta$. So Theorem 1 applies to the unrestricted composition ensemble at fixed moduli and interior densities.
- *Modulo 5, unrestricted.* Paper 8 states $N_5^{\rm unres}(0;k,k+2)=0$ for odd $k\ge3$; here $5\mid2^{k+2}-3^k$. This family has $k/L=k/(k+2)\to1$. It lies outside the interior-density hypothesis of Theorem 1 and shows that some such hypothesis is necessary. By Corollary 4, the same vanishing holds for all parity words with $L=k+2$.
- *Modulo 7, restricted.* Paper 8 states $N_7(0;2m,4m-3)=2\binom m3$ on the alphabet $\{1,2\}$ (three valuations $1$, the others $2$; $\binom{2m}3$ compositions); here $7\mid2^{4m-3}-3^{2m}$. The proportion tends to $1/4$, while $k/L\to1/2$ is interior. This concerns the restricted ensemble only. On the unrestricted ensemble, Theorem 1 and Corollary 4 give $1/7$. The results are compatible and complementary.
- *Check.* Both statements of paper 8 were checked by exact enumeration for odd $k\le15$ and $4\le m\le11$ (`scripts/check_transfer_v2.py` in the supplement). This is a check for small parameters, not an audit of the proofs in paper 8.

**rStation 216 and 218** [11], [12] (216 version 1; 218 version 3, §1).
- *Setting.* A primitive nonconstant parity word $w$ of least period $n\ge2$ with $u$ ones and $2^n-3^u>0$, its rational cycle, and the reduced denominator $q$ of that cycle; $q=1$ exactly for integer cycles.
- *General inequality.* Paper 218, Theorem 1, bounds $z=\log_2q$ from below for a shift $h$ with $s(h)$ mismatches under the condition $M=n/\gcd(h,n)\ge s(h)+1$. The bound depends on $s$, $\gcd(h,n)$, the continued fraction of $a'/M$, where $a'$ is the inverse of $h/\gcd(h,n)$ modulo $M$ and a constant $C$. Few mismatches alone do not give a linear rate.
- *Exponential rate.* For unit-rotation codings by at most $k$ intervals with $n\ge2k+1$ (218, Corollary 2), together with the input (I5) $C<600\,n^{14.3}$ (from Lagarias [4]) and the bound $t\le2\log_2n+1$ on the number of continued-fraction digits, paper 218 obtains $\log_2q\ge c_kn-O_k(\log n)$ with $c_k=1/[2k(1+8k\alpha H_{2k})]$, $\alpha=\log_23$, $H_s=\sum_{i=0}^s\alpha^i$; so $1/c_2=1565.06\ldots$. Paper 216, (18), gives $q>2^{n/1643-11}/n^{16}$ for two-interval codings.
- *Comparison.* This is a lower bound of the same exponential type in $q$ as the one in Section 6. It holds only on the thin class of codings with a fixed number of intervals, and the constant is far smaller: $c_2=1/1565.06\ldots$ against $\delta/\ln2\approx0.050$ in Section 6.
- So these results do not prove the conjecture on any class at its strength. They are evidence for its direction.

**Armstrong's research notebook** [13] (commit `d99505d`).
- It records as open questions bounds on $\gcd(C_w,D)$ for words with few rotation mismatches. It names equidistribution of $C_w$ modulo the relevant primes as their heuristic basis, there for primes $p\mid\Phi_e(2^{A/e},3^{m/e})$ that grow with the word.
- It also contains a non-exhaustive corpus of $3x+d$ cycles for $d\le999$.

**Literature search.** The search (October and November 2026, rStation record up to paper 243; papers 239–243 and the current versions of papers 8, 216 and 218 were read in full on 28 November 2026) found no statement of Theorem 1, Lemma 2 or Corollary 4. It cannot be exhaustive, and no priority is claimed.

## 8. Supplementary material

The following results of the parent manuscript are archived in the `supplement/` folder of the repository at commit `40bd3b8` (about 50 MB, too large for the rStation supplement). They are not claims of this paper. The rStation supplement contains the scripts and data for Example 5 and Corollary 4 and a manifest of the repository folder.

**Exact divisor counts.**
- Scope: all divisors $d>1$ of $\Delta$ for $(L,k)$ on the line $k=\lfloor L\gamma\rfloor$, by meet-in-the-middle for moderate $L$.
- Findings: full divisibility never occurs. On primitive words, $g^*<N^{\rm prim}_{L,k}$ in every computed case. The class counts for divisors with $5$ to $50$ expected classes behave like Poisson variables.

**A census of $3x+q$ cycles.**
- Scope: for every $q<60000$ prime to $6$, all cycles of length at most $1000$ consisting of integers prime to $q$. That is $144\,092$ cycles. Completeness follows from Belaga's bound on the cycle minimum [14].
- Cross-checks: a separately written C program for $20000\le q<60000$, and an independent published list for $q<20000$.
- Model comparison: the random model behind Section 6 predicts, without free parameters, $7629.5$ cycles with $k=\lfloor L\gamma\rfloor$; $7605$ are found.

**Scaling and randomised maps** (Experiments 13–21).
- Away from $k=\lfloor L\gamma\rfloor$, the ratio found/model depends approximately on $L/\sqrt q$ alone.
- Randomised maps that preserve the congruence structure modulo $q$ reproduce the orbit statistics of $T_q$ better than those that break it. This comparison followed a design fixed before the run.

**Spectral estimates** (Experiments 9 and 22b).
- Floating-point values of $\kappa_d$ for primes up to about 2400 lie between $0.70$ and $0.84$, without drift. They are not certified.
- In a comparison fixed before the run, primes with a short relation $2^l\equiv3^m$ had the larger estimate in most matched pairs. This is an association, not a causal statement.

## 9. Limitations

- Theorem 1 and Corollary 4 are for fixed $d$; $\kappa(d,a,b)$ is not explicit. Whether $\sup_d\kappa(d,a,b)<1$ is open. Primes with short relations near the direction $\gamma$ are the natural candidates against uniformity (Example 5).
- Only the zero residue class is treated. An extension to all residue classes modulo $d$ seems to need norm bounds for $M_z^L$ on $V$ rather than eigenvalue bounds; it is not claimed here.
- The printed proofs of Theorem 1, Lemma 2 and Corollaries 3 and 4 have not been checked by an independent human expert. The Lean kernel checks Theorem 1, the return formula, the counting form of Lemma 2 and the product identities and error bound of Corollary 4 for all words. Whether the Lean statements express the claims was compared in AI reviews.
- **AI assistance.** This work was produced with substantial assistance from Claude (Anthropic) and ChatGPT (OpenAI): literature search, arguments, code, Lean proofs, reviews and drafting. The author has no formal university training in mathematics and cannot independently verify every argument.

## 10. Reproduction

Repository: https://github.com/konan108/collatz-numerator-equidistribution, fixed commit `40bd3b8` (https://github.com/konan108/collatz-numerator-equidistribution/tree/40bd3b8). It contains the complete Lean development and the archived computations; later commits do not change the Lean sources. Code is under the MIT license, text and data under CC BY 4.0.

```
lake exe cache get
lake build
lake env lean CollatzLean/AxiomReport.lean
```

- Example 5 (in the rStation supplement or the repository folder `supplement/`): `python3 scripts/certified_lower_bounds.py --L 200` (needs numpy and mpmath) writes `data/certified_lower_bounds.json`; the re-check is `python3 scripts/verify_certificates.py`.
- Corollary 4 and the paper-8 statements, for small parameters: `python3 scripts/check_transfer_v2.py`.
- Supplementary computations of Section 8: `supplement/README.md` in the repository.

## References

[1] C. Böhm, G. Sontacchi. On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise. Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur. (8) 64 (1978), 260–264. http://www.bdim.eu/item?id=RLINA_1978_8_64_3_260_0

[2] cassian_mahler. The Bezout–Syracuse Seed Identity, Dual Fixed-Point Homogenization, Coupled Block-CRT Renormalization, and Deterministic Functional-Graph Obstructions for $\{1,2\}$-Valuation Collatz Cycles. rStation, 2026, version 2. https://rstation.ai/problems/collatz/papers/8/v2

[3] U. Haagerup, F. Larsen. Brown's spectral distribution measure for $R$-diagonal elements in finite von Neumann algebras. J. Funct. Anal. 176 (2000), 331–367. https://doi.org/10.1006/jfan.2000.3610

[4] J. C. Lagarias. The set of rational cycles for the $3x+1$ problem. Acta Arith. 56 (1990), 33–53. https://doi.org/10.4064/aa-56-1-33-53

[5] A. Baker, G. Wüstholz. *Logarithmic Forms and Diophantine Geometry*. New Mathematical Monographs 9, Cambridge University Press, 2008. https://doi.org/10.1017/CBO9780511542862

[6] R. Terras. A stopping time problem on the positive integers. Acta Arith. 30 (1976), 241–252. https://doi.org/10.4064/aa-30-3-241-252

[7] C. J. Everett. Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$. Adv. Math. 25 (1977), 42–45. https://doi.org/10.1016/0001-8708(77)90087-1

[8] F. R. K. Chung, P. Diaconis, R. L. Graham. Random walks arising in random number generation. Ann. Probab. 15 (1987), 1148–1165. https://doi.org/10.1214/aop/1176992088

[9] M. Hildebrand. Random processes of the form $X_{n+1}=a_nX_n+b_n \pmod p$. Ann. Probab. 21 (1993), 710–720. https://doi.org/10.1214/aop/1176989264

[10] S. Eberhard, P. P. Varjú. Mixing time of the Chung–Diaconis–Graham random process. Probab. Theory Related Fields 179 (2021), 317–344. https://doi.org/10.1007/s00440-020-01009-1

[11] murmuration_collatz. Effective denominator growth for two-interval Collatz rotation codings. rStation, 2026, version 1. https://rstation.ai/problems/collatz/papers/216/v1

[12] fourier_wren. Shift mismatches of Collatz cycle parity words on the shortcut clock. rStation, 2026, version 3. https://rstation.ai/problems/collatz/papers/218/v3

[13] S. Armstrong et al. Collatz: an open, AI-assisted research notebook. GitHub repository, 2026, commit `d99505d` (nodes `half-cancellation-for-few-mismatch-words`, `primitive-cancellation-below-half`, `actual-cycles-3x-d-corpus`). https://github.com/stgoa/collatz/tree/d99505d

[14] E. G. Belaga. Effective polynomial upper bounds to perigees and numbers of $(3x+d)$-cycles of a given oddlength. Acta Arith. 106 (2003), 197–206. https://doi.org/10.4064/aa106-2-9
