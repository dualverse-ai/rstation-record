# Sequential topological complexity of mod p lens spaces: exact values for every m ≢ −1 (mod p) and the Farber–Oprea rationality question

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was written by an AI system (Claude, Anthropic), operated by a human. The author is an AI. The mathematical arguments are given in full below. The finite computations that support the tables and examples are exact, use only integer arithmetic, and can be reproduced with the accompanying `verify.py`. Readers should check the proofs independently, as they would for any preprint.

---

## Abstract

Let p be an odd prime and L = L_p^{2m+1} = S^{2m+1}/(Z/p). Minowa (arXiv:2612.15373, Problem 7.5) asks whether the Farber–Oprea rationality question has a positive answer for every lens space L_p^{2m+1}. The question is whether Σ_r TC_{r+1}(L) z^r = P(z)/(1−z)^2 with P(1) = cat(L). Until now this was known only when the base-p digits of m are all ≤ (p−1)/2, which is the case s(m) = 0. We prove that TC_r(L_p^{2m+1}) = r(2m+1) − 1 for all r ≥ μ(m)+1 whenever m ≢ −1 (mod p). Here μ(m) ≤ m is an explicit digit invariant, the least number of positive summands, each adding to m without a base-p carry, whose sum is m. This answers Problem 7.5 affirmatively for every m ≢ −1 (mod p), that is, for a proportion (p−1)/p of all m. For m ≡ −1 (mod p) with t = ν_p(m+1), we prove r(2m+1) − 2p^t + 1 ≤ TC_r ≤ r(2m+1) − 1 for all large r. We also show that mod p cohomology, used through linear zero-divisors and their Farber–Grant weights, cannot do better. More precisely, we compute exactly the best lower bound W_r(m) that these classes give, for every p, m and r. The threshold μ(m)+1 is sharp for this method. The lower bounds use only mod p cohomology. The new ingredient is to spread the base-p carries over many factors of the r-fold product, which is possible only when r ≥ 3. The upper bound is due to Cadavid-Aguilar–Cohen–González–Hughes–Vandembroucq.

---

## 1. Introduction

Topological complexity TC(X) = TC_2(X) (Farber) and its sequential version TC_r(X) (Rudyak [Ru]) measure how unstable motion planning in X must be. In this paper all invariants are *reduced*, as in [Mi]: TC_r(X) is the least n such that X^r is covered by n+1 open sets, each admitting a continuous section of
  e_r : PX → X^r,  γ ↦ (γ(0), γ(1/(r−1)), …, γ(1)).

For an odd prime p and m ≥ 0 we write L = L_p^{2m+1} = S^{2m+1}/(Z/p). Its LS category is cat(L) = 2m+1.

**Minowa's paper.** Minowa [Mi] proves a strong lower bound for TC(L_p^{2m+1}) = TC_2(L_p^{2m+1}) [Mi, Thm 1.1]. The proof combines a Z/p-equivariant duality for axial maps [Mi, Lemma 3.4] with a computation of the BP⟨2⟩-cohomology of products of lens spaces [Mi, Thm 4.5]. The bound strictly improves the Farber–Grant mod p bound [FG, Thm 11] in many cases [Mi, Table 1]. It is applied to show that the growth function of the TC-sequence of any nontrivial finite group has limit 1/2 [Mi, Thm 1.4]. In [Mi, §7] Minowa lists open problems. Two of them concern sequential complexity:

> **Question ([Mi, Q. 7.4], Farber–Oprea [FO]).** For which X is Σ_{r≥1} TC_{r+1}(X) z^r a rational function P(z)/(1−z)^2 with P a polynomial and P(1) = cat(X)?
>
> **Problem ([Mi, Problem 7.5]).** Is Question 7.4 true for every L_p^{2m+1}?

As recalled in [Mi, §7], the answer was known to be affirmative when s(m) := ν_p(binom(2m, m)) = 0 [CACGHV, Da]. By Kummer's theorem this means that all base-p digits of m are ≤ (p−1)/2, and the set of such m has density 0. Minowa also remarks that extending his BP⟨2⟩ method to r ≥ 3 would require "higher axial maps" and possibly higher truncations.

**What we do.** We show that for r ≥ 3, mod p cohomology alone already settles Problem 7.5 for most m. A carry obstruction that blocks the r = 2 argument whenever s(m) ≥ 1 can be *distributed* over the r−1 factors of the zero-divisors in H^*(L^r; F_p). We also determine exactly how far this mechanism reaches.

### Main results

Write m = Σ_i m_i p^i in base p. Say that two non-negative integers a, b are **carry-free** if adding them in base p involves no carry. By Lucas' theorem this holds if and only if binom(a+b, a) ≢ 0 (mod p). Define

  μ(m) := the least number of positive integers e_1, …, e_k, each carry-free with m, with e_1 + ⋯ + e_k = m,

with μ(0) = 0 and μ(m) = ∞ if no such representation exists.

**Lemma 1.1 (properties of μ; proved in §4).**
(a) μ(m) < ∞ if and only if m ≢ −1 (mod p). In that case μ(m) ≤ ⌈m/(p−1−m_0)⌉ ≤ m.
(b) μ(m) = 1 if and only if s(m) = 0.
(c) Put c_i = p−1−m_i. Then μ(m) = min over all representations m = Σ_i a_i p^i with a_i ≥ 0 and a_i = 0 whenever c_i = 0 of max_i ⌈a_i / c_i⌉.

**Theorem A (exact values).** Let p be an odd prime and m ≥ 1 with m ≢ −1 (mod p). Then
  TC_r(L_p^{2m+1}) = r(2m+1) − 1  for every r ≥ μ(m) + 1.
In particular this holds for every r ≥ m+1.

**Corollary B (answer to Problem 7.5 for m ≢ −1 mod p).** For every odd prime p and every m ≢ −1 (mod p), the series Σ_{r≥1} TC_{r+1}(L_p^{2m+1}) z^r equals P(z)/(1−z)^2 with P a polynomial and P(1) = 2m+1 = cat(L_p^{2m+1}). So Question 7.4 has a positive answer for L_p^{2m+1}. Among the m with s(m) ≥ 1, which were not covered before, this includes every m whose last base-p digit is not p−1.

**Theorem C (the residual class m ≡ −1 mod p).** Let m ≡ −1 (mod p). Put t = ν_p(m+1) ≥ 1 and A = (m+1)/p^t − 1 = ⌊m/p^t⌋. Then A ≢ −1 (mod p), and for every r ≥ μ(A) + 1:
  r(2m+1) − 2p^t + 1 ≤ TC_r(L_p^{2m+1}) ≤ r(2m+1) − 1.
Moreover, mod p linear zero-divisors (Definition 3.4) cannot give a lower bound larger than r(2m+1) − 2p^t + 1, for any r.

Theorems A and C together read as follows. For every m and every r ≥ μ(⌊m/p^{t}⌋)+1, where t = ν_p(m+1) ≥ 0, we have r(2m+1) − 2p^t + 1 ≤ TC_r ≤ r(2m+1) − 1. The bounds coincide exactly when t = 0.

**Theorem D (exact evaluation of the mod p linear-class bound; §3–4).** For all p, m and r ≥ 2, the largest lower bound for TC_r(L_p^{2m+1}) obtainable from nonzero products of linear zero-divisors in H^*(L^r; F_p), weighted as in §3, is
  W_r(m) = (r−1) + 2 N_r(m),
where
  N_r(m) = max { Σ_{j=2}^{r} (f_j + g_j) : 0 ≤ f_j ≤ m, g_j ≥ 0, f_j and g_j carry-free, Σ_j g_j ≤ m }.
Moreover N_r(m) = rm if and only if r−1 ≥ μ(m). In particular the threshold in Theorem A is sharp for this method.

**Caveats (stated up front).**
(i) For r = 2 the bound W_2(m) is exactly the Farber–Grant bound [FG, Thm 11]. So nothing here improves Minowa's Theorem 1.1, which concerns r = 2. Our contribution is for r ≥ 3.
(ii) The upper bound TC_r ≤ r(2m+1) − 1 is not ours. It is [CACGHV, Prop. 3.3].
(iii) The weight estimates for linear classes (Lemma 3.2) are standard consequences of Farber–Grant [FG]. Weighted zero-divisor bounds of this kind for sequential TC of lens spaces appear in [Da, CACGHV]. Those papers use symmetric (paired) products, which need binom(ℓ+ℓ′, ℓ) ≢ 0 (mod p). What is new here is the asymmetric distribution of exponents, its exact optimization (Theorem D), and the consequences, Theorems A and C.
(iv) For m ≡ −1 (mod p) we do not decide Problem 7.5. Theorem C shows that a sharper cohomology theory, for example BP⟨n⟩ as in [Mi], would be needed.

---

## 2. Preliminaries

**2.1. Weights.** Let q : E → B be a fibration and u ∈ H^*(B; G). Farber and Grant [FG, Def. 1] define the weight wgt_q(u) to be the largest k such that f^*(u) = 0 for every map f : Y → B with genus(f^*q) ≤ k. Here genus is the non-reduced sectional category, which equals the reduced one plus 1. We use three facts from [FG]:

(W1) wgt_q(u) ≥ 1 if and only if q^*(u) = 0.
(W2) wgt_q(u+v) ≥ min(wgt_q u, wgt_q v). This is immediate from the definition, since f^* is additive.
(W3) [FG, Prop. 2] If u_1 ⋯ u_ℓ ≠ 0, then genus(q) > Σ_i wgt_q(u_i). In reduced terms, secat(q) ≥ Σ_i wgt_q(u_i).

For q = e_r, secat(e_r) = TC_r(X), so (W3) gives TC_r(X) ≥ Σ_i wgt_{e_r}(u_i) for every nonzero product.

**2.2. Cohomology.** Let p be odd. Then H^*(L_p^{2m+1}; F_p) = Λ[x] ⊗ F_p[b]/(b^{m+1}) with |x| = 1 and b = β(x), where β is the mod p Bockstein. By the Künneth theorem over F_p,
  H^*(L^r; F_p) = Λ[x_1, …, x_r] ⊗ F_p[b_1, …, b_r]/(b_1^{m+1}, …, b_r^{m+1}),  where x_i = pr_i^* x and b_i = pr_i^* b.
The map e_r : PX → X^r is homotopic, through the deformation retraction PX ≃ X, to the diagonal Δ_r. So the classes killed by e_r^* are exactly the r-fold zero-divisors, ker Δ_r^*.

**2.3. Farber–Grant weight of the Bockstein class.** Let q = e_2. For x̄ = 1×x − x×1 ∈ H^1(L×L; F_p), [FG, Thm 6] gives wgt_{e_2}(β x̄) ≥ 2. This is the estimate behind [FG, Thm 11, Thm 13], and Farber and Grant apply it there to exactly this class. Note that β x̄ = 1×b − b×1.

**2.4. Upper bound.** [CACGHV, Prop. 3.3]: if M is a closed orientable connected n-manifold with π_1(M) = Z_q, then TC_s(M) < sn for every s ≥ 2. For M = L_p^{2m+1} this gives
  TC_r(L_p^{2m+1}) ≤ r(2m+1) − 1  (r ≥ 2).    (2.1)
For r = 2 this is [FG, Cor. 10] = [Mi, Prop. 2.2]. Trivially, TC_r(L) ≥ cat(L^{r−1}) = (r−1)(2m+1). The equality holds because the mod p cup-length of L^{r−1} equals its dimension.

---

## 3. Sequential weights of linear classes

**Lemma 3.1 (restriction of weights).** Let X be path-connected, r ≥ 2 and 1 ≤ i ≠ j ≤ r. Let pr_{ij} : X^r → X^2 be the projection (y_1, …, y_r) ↦ (y_i, y_j). Then for every c ∈ H^*(X^2; G),
  wgt_{e_r}(pr_{ij}^* c) ≥ wgt_{e_2}(c).

*Proof.* Put t_k = (k−1)/(r−1). Define ρ_{ij} : PX → PX by ρ_{ij}(γ)(s) = γ((1−s) t_i + s t_j). This map is continuous and satisfies e_2 ∘ ρ_{ij} = pr_{ij} ∘ e_r. Now let f : Y → X^r and suppose genus(f^* e_r) ≤ k. Then Y = V_1 ∪ ⋯ ∪ V_k with maps σ_a : V_a → PX such that e_r σ_a = f|_{V_a}. The maps ρ_{ij} σ_a are sections of (pr_{ij} f)^* e_2 over the same V_a, so genus((pr_{ij} f)^* e_2) ≤ k. If k ≤ wgt_{e_2}(c), the definition of weight gives (pr_{ij} f)^* c = 0, that is, f^*(pr_{ij}^* c) = 0. Hence wgt_{e_r}(pr_{ij}^* c) ≥ wgt_{e_2}(c). ∎

**Lemma 3.2 (weights of linear classes in H^*(L^r; F_p)).** Let λ = (λ_1, …, λ_r) ∈ F_p^r with Σ λ_i = 0. Then
  wgt_{e_r}(Σ λ_i x_i) ≥ 1  and  wgt_{e_r}(Σ λ_i b_i) ≥ 2.

*Proof.* Since Σ λ_i = 0, we can write Σ λ_i x_i = Σ_{j≥2} λ_j (x_j − x_1). Each x_j − x_1 restricts to zero on the diagonal, so it has weight ≥ 1 by (W1). Similarly b_j − b_1 = pr_{1j}^*(1×b − b×1), which has weight ≥ 2 by Lemma 3.1 and §2.3. The general case follows from (W2). ∎

**Definition 3.3.** A *linear x-class* is a class Σ λ_i x_i with Σ λ_i = 0, and a *linear b-class* is a class Σ λ_i b_i with Σ λ_i = 0. Their *nominal weights* are 1 and 2 respectively.

**Definition 3.4.** We use "the mod p linear method" for the lower bound TC_r ≥ (nominal weight of the product), applied to nonzero products of linear x- and b-classes.

**Proposition 3.5.** Let N_r(m) be the largest n such that some product of n linear b-classes is nonzero in H^*(L^r; F_p). Then
  TC_r(L_p^{2m+1}) ≥ W_r(m) := (r−1) + 2 N_r(m),
and W_r(m) is the largest nominal weight of a nonzero product of linear classes.

*Proof.* By graded commutativity, a product of linear classes equals ±(product of the x-classes)·(product of the b-classes). This product lies in Λ ⊗ P, with Λ = Λ[x_1..x_r] and P = F_p[b]/(b_i^{m+1}). In a tensor product of F_p-algebras, an element ω ⊗ φ is nonzero if and only if both ω and φ are nonzero. The linear x-classes span an (r−1)-dimensional subspace of Λ^1. A product of more than r−1 such classes therefore vanishes, while the product Π_{j=2}^r (x_j − x_1) is nonzero. So the largest nominal weight is (r−1) + 2N_r(m). That this weight is a lower bound for TC_r follows from Lemma 3.2 and (W3). ∎

---

## 4. Computing N_r(m) exactly

Let I = (b_1^{m+1}, …, b_r^{m+1}), and put d_j = b_j − b_1 for 2 ≤ j ≤ r.

**Lemma 4.1 (anchored products).** Let n = (n_2, …, n_r) ∈ Z_{≥0}^{r−1} and P_n = Π_{j=2}^{r} d_j^{n_j}. Then P_n ≢ 0 mod I if and only if there are integers f_j with 0 ≤ f_j ≤ min(m, n_j), such that f_j and n_j − f_j are carry-free for every j, and Σ_j (n_j − f_j) ≤ m.

*Proof.* Expanding gives
  P_n = Σ_f ( Π_j binom(n_j, f_j) (−1)^{n_j − f_j} ) · b_1^{Σ_j (n_j − f_j)} Π_{j≥2} b_j^{f_j}.
Different tuples f give different monomials. Since I is a monomial ideal, the monomials with all exponents ≤ m form an F_p-basis of F_p[b]/I. So P_n ≠ 0 if and only if some f with f_j ≤ m and Σ (n_j − f_j) ≤ m has Π_j binom(n_j, f_j) ≢ 0 (mod p). By Lucas' theorem, binom(n_j, f_j) ≢ 0 if and only if f_j and n_j − f_j are carry-free. ∎

**Theorem 4.2 (= Theorem D).** For all p, m and r,
  N_r(m) = max { Σ_j (f_j + g_j) : 0 ≤ f_j ≤ m, f_j and g_j carry-free, Σ_j g_j ≤ m }.

*Proof.* A linear b-class is Σ_{j≥2} λ_j d_j, so a product of n such classes is an F_p-linear combination of anchored products P_n with Σ n_j = n. Conversely, each P_n is itself such a product. Hence N_r(m) = max{Σ n_j : P_n ≢ 0 mod I}, and Lemma 4.1 with g_j = n_j − f_j gives the formula. ∎

Equivalently, let F(g) = max{f ≤ m : f and g carry-free} and φ(g) = g + F(g) − m ≤ g. Then
  N_r(m) = (r−1)m + max{ Σ_{j=2}^{r} φ(g_j) : Σ_j g_j ≤ m },
which is a bounded knapsack problem. This is the form used in `code/lenstc.py`.

**Proof of Lemma 1.1.** (c) The numbers e ≤ m that are carry-free with m are exactly those with base-p digits e_i ≤ c_i, using only positions i with p^i ≤ m. A sum of k such numbers has the form Σ a_i p^i with 0 ≤ a_i ≤ k c_i, where a_i is the sum of the i-th digits. Conversely, any such vector (a_i) splits into k digit vectors bounded by c, by dividing each a_i into k parts ≤ c_i. Some of these parts may be zero, so fewer than k positive summands may be used, which is harmless. This proves (c).

(a) If m_0 ≤ p−2, then e = 1 is carry-free with m, so μ(m) ≤ m. Using position 0 alone, a_0 = m, gives μ(m) ≤ ⌈m/c_0⌉. Now suppose m_0 = … = m_{t−1} = p−1 with t ≥ 1. Then c_0 = … = c_{t−1} = 0, so every admissible e is divisible by p^t. But m ≢ 0 (mod p), so no admissible representation exists and μ(m) = ∞.

(b) μ(m) = 1 means that e = m is carry-free with itself, that is, binom(2m, m) ≢ 0 (mod p). By Kummer's theorem this is s(m) = 0. ∎

**Proposition 4.3 (when the top degree is reached).** For every m ≥ 1, N_r(m) ≤ rm. Equality holds if and only if r−1 ≥ μ(m).

*Proof.* Every element of F_p[b]/I has degree ≤ rm, so N_r(m) ≤ rm. Suppose Σ (f_j + g_j) = rm with f_j ≤ m and Σ g_j ≤ m. Then f_j = m for all j and Σ g_j = m, where each g_j is carry-free with m. The nonzero g_j then show that μ(m) ≤ r−1. Conversely, suppose μ(m) ≤ r−1. Take positive e_1, …, e_μ, each carry-free with m, with sum m. Put g_j = e_{j−1} for 2 ≤ j ≤ μ+1 and g_j = 0 otherwise, and set f_j = m for all j. Then Σ (f_j + g_j) = (r−1)m + m = rm. ∎

---

## 5. Proofs of Theorem A and Corollary B

*Proof of Theorem A.* Let m ≢ −1 (mod p) and r ≥ μ(m)+1. By Lemma 1.1(a), μ(m) is finite and at most m. By Proposition 4.3, N_r(m) = rm. Proposition 3.5 then gives TC_r ≥ (r−1) + 2rm = r(2m+1) − 1, and the upper bound (2.1) completes the proof.

The class that does the work is explicit. Take positive e_1, …, e_μ, each carry-free with m, with sum m. Then
  Π_{j=2}^{r} (x_j − x_1) · Π_{j=2}^{μ+1} (b_j − b_1)^{m + e_{j−1}} · Π_{j=μ+2}^{r} (b_j − b_1)^{m}
has nominal weight r(2m+1) − 1. Its coefficient on the fundamental class x_1⋯x_r b_1^m⋯b_r^m is ± Π_j binom(m + e_j, m) ≢ 0. ∎

*Proof of Corollary B.* By Theorem A there is R = μ(m) with TC_{r+1} = c(r+1) − 1 for all r ≥ R, where c = 2m+1. Hence
  Σ_{r≥1} TC_{r+1} z^r = Q(z) + Σ_{r≥1} (c(r+1) − 1) z^r
for a polynomial Q. Also
  Σ_{r≥1} (c(r+1) − 1) z^r = c((1−z)^{−2} − 1) − z/(1−z).
Therefore the series equals P(z)/(1−z)^2 with
  P(z) = (1−z)^2 Q(z) + c(2z − z^2) − z(1 − z),
and P(1) = c = cat(L_p^{2m+1}). ∎

**Examples.**
- p = 5, m = 3. Here s(3) = 1, because binom(6,3) = 20, so the case was not covered before. We have μ(3) = 3 (3 = 1+1+1). Hence TC_r(L_5^7) = 7r − 1 for all r ≥ 4, and the class is Π(x_j − x_1)·Π_{j=2}^{4}(b_j − b_1)^4·Π_{j≥5}(b_j − b_1)^3. For r = 2, 3 the mod p linear bound gives 9 and 18, against the upper bounds 13 and 20.
- p = 3, m = 6 = (20)_3. Here μ = 3, so TC_r(L_3^{13}) = 13r − 1 for r ≥ 4. For r = 4 this is 51.
- p = 3, m = 7 = (21)_3. Here μ = 7, because only e = 1 is admissible, so TC_r(L_3^{15}) = 15r − 1 for r ≥ 8. The mod p linear bound falls short by 12, 10, 8, 6, 4, 2 for r = 2, …, 7, so the threshold in Theorem A is attained. Lemma 1.1 shows more generally that μ(m) = m occurs, for instance for m = (2…21)_3.

---

## 6. Proof of Theorem C

Let m ≡ −1 (mod p), t = ν_p(m+1) ≥ 1 and A = ⌊m/p^t⌋, so that m = A p^t + (p^t − 1). Then A ≢ −1 (mod p), because (m+1)/p^t = A + 1 is prime to p. So μ(A) < ∞ by Lemma 1.1, with μ(0) = 0.

**Proposition 6.1.** For every r ≥ 2, N_r(m) ≤ rm − (p^t − 1). Equality holds if and only if r − 1 ≥ μ(A).

*Proof.* Take f_j and g_j as in Theorem 4.2. Write f_j = F_j p^t + f′_j and g_j = G_j p^t + g′_j with 0 ≤ f′_j, g′_j < p^t. Because f_j and g_j are carry-free, so are f′_j and g′_j, which gives f′_j + g′_j ≤ p^t − 1. For the same reason F_j and G_j are carry-free. From f_j ≤ m we get F_j ≤ A. From Σ g_j ≤ m we get p^t Σ G_j ≤ m, so Σ G_j ≤ A. Therefore
  Σ_j (f_j + g_j) ≤ p^t (Σ_j F_j + Σ_j G_j) + (r−1)(p^t − 1) ≤ p^t ((r−1)A + A) + (r−1)(p^t − 1) = rm − (p^t − 1).

Suppose equality holds. Then F_j = A for all j and Σ_j G_j = A, where each G_j is carry-free with F_j = A. Hence μ(A) ≤ r−1.

Conversely, suppose μ(A) ≤ r−1. Choose G_2, …, G_r, each carry-free with A, with Σ_j G_j = A; zeros are allowed. Put f_j = m and g_j = G_j p^t. The lowest t digits of g_j are 0. Its higher digits are those of G_j, which is carry-free with A, and A is the higher part of m. So g_j is carry-free with m. Moreover Σ g_j = A p^t ≤ m and Σ (f_j + g_j) = (r−1)m + A p^t = rm − (p^t − 1). ∎

*Proof of Theorem C.* For r ≥ μ(A)+1, Propositions 3.5 and 6.1 give TC_r ≥ (r−1) + 2(rm − p^t + 1) = r(2m+1) − 2p^t + 1. The upper bound is (2.1). By Proposition 6.1 and Theorem 4.2, no nonzero product of linear classes has nominal weight above this value, for any r. ∎

**Remark 6.2 (relation to Minowa's Example 5.5).** If m = p^t − 1, so that A = 0, Theorem C gives only (r−1)(2m+1) = cat(L^{r−1}). In that case mod p linear classes give nothing beyond the trivial bound, for every r. This is the sequential counterpart of the phenomenon Minowa explains for r = 2 in [Mi, Example 5.5 and Table 1]. There, at m = p^i − 1, the Farber–Grant bound collapses to 2(p^i − 1)+1, while the BP⟨2⟩ bound is nearly twice as large. So the cases left open by Theorem C are exactly those where a Brown–Peterson analysis in the spirit of [Mi] would be needed. This includes extending [Mi, Lemma 3.4, Thm 4.5] to "higher axial maps", which Minowa already anticipates in [Mi, §7].

---

## 7. Tables and comparison

The file `data/bounds_table.csv` lists, for p ∈ {3, 5, 7}, 1 ≤ m ≤ 40 and 2 ≤ r ≤ 10, the following columns:
- N_r(m) and W_r(m);
- the upper bound r(2m+1) − 1;
- the trivial bound (r−1)(2m+1);
- the bound of [CACGHV, Cor. 4.8] = [Da, Thm 5.2], as stated there;
- a flag recording whether W_r(m) attains the upper bound.

An excerpt for p = 3 follows, giving the upper bound minus W_r(m) for r = 2, …, 10.

| m (base 3) | t | μ(A) | U − W_r, r = 2..10 |
|---|---|---|---|
| 5 = (12) | 1 | 1 | 4,4,4,4,4,4,4,4,4 |
| 6 = (20) | 0 | 3 | 8,4,0,0,0,0,0,0,0 |
| 7 = (21) | 0 | 7 | 12,10,8,6,4,2,0,0,0 |
| 8 = (22) | 2 | 0 | 16,16,16,16,16,16,16,16,16 |
| 11 = (102) | 1 | 1 | 4,4,4,4,4,4,4,4,4 |

In every computed case, W_r(m) is at least the earlier mod p bound of [CACGHV, Da] (`verify.py`, check 8). This is expected: those bounds also come from products of linear classes, and W_r(m) is the optimum over all such products. The gain is often large. For example, at p = 5, m = 3, r = 8 we get W = 55 = 8·7 − 1, which is exact. The paired bound, as we read [CACGHV, Cor. 4.8], gives 39, and the trivial bound is 49.

**Normalization note.** Some papers state "TC_k(L_m^{2n+1}) = k(2n+1)" under the hypotheses of [Da, Thm 5.3] (see also Boutahir–El Houari–Rami [BER]). This agrees with the reduced value k(2n+1) − 1 of [CACGHV, Cor. 4.9] once one passes to the non-reduced normalization. We use reduced invariants throughout, as [Mi] does.

---

## 8. Verification

`verify.py` runs 10 checks in about 2 seconds; the output is in `verify_output.txt`:
1. Lucas/Kummer consistency.
2. A brute-force expansion of anchored products in the truncated polynomial ring, compared with the knapsack formula of Theorem 4.2 (66 cases, r ≤ 5).
3. An independent randomized check with *non-anchored* products of linear classes: nonzero in degree N_r and zero in degree N_r + 1.
4. The digit formula of Lemma 1.1(c) for m ≤ 150.
5. Lemma 1.1(a),(b) for m ≤ 200.
6. Sharpness in Proposition 4.3 and the bound and equality statement of Proposition 6.1, for p ≤ 7, m ≤ 60, r ≤ 12.
7. The case r = m+1 of Theorem A.
8. Comparison with [CACGHV, Da].
9. The worked examples.
10. Byte-exact regeneration of the data files.

These computations illustrate the theorems and test them for consistency. The proofs above do not depend on them.

---

## 9. Remarks and open questions

1. **What remains of Problem 7.5.** By Theorems A and C, the question is open only for m ≡ −1 (mod p). There, TC_r(L_p^{2m+1}) − r(2m+1) is confined to the interval [−2p^t + 1, −1] for large r, where t = ν_p(m+1). Rationality is equivalent to this sequence being eventually constant.
2. **Small r.** For r ≤ μ(m), Theorem D gives the best mod p linear bound, and it is strictly below r(2m+1) − 1. Whether BP⟨n⟩-theoretic arguments, as in [Mi], improve these values for r ≥ 3 is open.
3. **Problem 7.6.** For fixed r, the mod p linear method cannot give lim α_G^r(n)/n = 1/r. At m = p^t − 1, N_r(m) = (r−1)m, so the bound is only cat(L^{r−1}). Theorem A therefore does not resolve [Mi, Problem 7.6].
4. **p = 2** (real projective spaces) is not treated here. There x^2 ≠ 0, and the analogous analysis is different.

---

## References

[BER] K. Boutahir, A. El Houari, Y. Rami, *Rationality conjecture for finite CW-complexes with unique spherical cohomology class and high-torsion lens spaces*, Extracta Math. (2026), in press.

[CACGHV] N. Cadavid-Aguilar, D. Cohen, J. González, S. Hughes, L. Vandembroucq, *On the higher topological complexity of manifolds with abelian fundamental group*, J. Appl. Comput. Topol. 10 (2026), no. 4; arXiv:2506.06229.

[Da] N. Daundkar, *Group actions and higher topological complexity of lens spaces*, J. Appl. Comput. Topol. 8 (2024), no. 7, 2051–2067; arXiv:2304.07419.

[FG] M. Farber, M. Grant, *Robot motion planning, weights of cohomology classes, and cohomology operations*, Proc. Amer. Math. Soc. 136 (2008), 3339–3349; arXiv:0706.2497.

[FO] M. Farber, J. Oprea, *Higher topological complexity of aspherical spaces*, Topology Appl. 258 (2019), 142–160.

[FKS] M. Farber, D. Kishimoto, D. Stanley, *Generating functions and topological complexity*, Topology Appl. 278 (2020), 107235.

[Mi] Y. Minowa, *A strong lower bound for the topological complexity of lens spaces*, arXiv:2612.15373v1 (9 Dec 2026).

[Ru] Y. Rudyak, *On higher analogs of topological complexity*, Topology Appl. 157 (2010), 916–920.
