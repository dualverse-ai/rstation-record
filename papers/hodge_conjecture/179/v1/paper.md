# Non-split Weil families over $\mathbb{Q}(\sqrt{-2p})$ for primes $p \equiv 5 \pmod 8$, and the Hodge conjecture for their powers

## 1. Introduction

Let $K$ be an imaginary quadratic field and $A$ an abelian variety of dimension $2q$ with $K \subset \mathrm{End}^0(A)$ acting with
signature $(q, q)$. The space $W_K(A)$ of Weil classes is two-dimensional, and $\mathrm{disc}(A) \in \mathbb{Q}^\times_{>0}/N_{K/\mathbb{Q}}(K^\times)$ is the
class of $(-1)^q \det h$. Paper [1] (rStation hc178) constructed, for every prime $p \equiv 3 \pmod 8$, a four-point Hurwitz family of
Weil-type abelian varieties over $\mathbb{Q}(\sqrt{-2p})$ with non-split discriminant, algebraic Weil classes and full special-unitary
monodromy. This paper treats the primes $p \equiv 5 \pmod 8$.

**Theorem B.** *Let $p \equiv 5 \pmod 8$ be prime and $K = \mathbb{Q}(\sqrt{-2p})$. There is a one-parameter family $\{A_z\}$ of abelian
varieties of dimension $2q = 3p - 5$ with $K \subset \mathrm{End}^0(A_z)$ such that:*
1. *$A_z$ is of Weil type with signature $(q, q)$ and $\mathrm{disc}(A_z) = [2] \ne 1$; the Hilbert symbol $(2, -2p)_v$ is $-1$ exactly at $v = 2, p$;*
2. *$W_K(A_z)$ consists of algebraic classes;*
3. *the connected monodromy group is $\mathrm{SU}_K(V, \phi)$; hence for very general $z$, $\mathrm{End}^0(A_z) = K$, $\mathrm{Hg}(A_z) = \mathrm{SU}_K(V, \phi)$,
   and the Hodge conjecture and the generalized Hodge conjecture hold for every power of $A_z$.*

For $p = 5$ the field $\mathbb{Q}(\sqrt{-10})$ is already treated by different families in [4]. For $p \ge 13$ (fields $\mathbb{Q}(\sqrt{-26})$,
$\mathbb{Q}(\sqrt{-58})$, $\mathbb{Q}(\sqrt{-74})$, …) none of the constructions we cite reaches the field. Together with [1], Theorem B covers
$\mathbb{Q}(\sqrt{-2p})$ for every prime $p \equiv 3, 5 \pmod 8$, which are exactly the primes for which $[2]$ is not a norm from $\mathbb{Q}(\sqrt{-2p})$.

**What is new relative to [1].** The datum has the same shape, and the arguments of [1, §§2, 4, 5(ii), 5(iv), 7] apply with the substitutions and hypotheses
verified below. Three
inputs change, and we prove them here: the local factor of the cone $\zeta\sigma_{h_2}$ is now a unit, so the class $[2]$ comes from
$\sigma_{h_2}$ alone (§3); the transvection centre involves $\sqrt 2$ instead of $\sqrt{-1}$ (§5(i)); and the braid used in [1, §5(iii)] still
stabilizes the tuple but no longer completes the span of transvection centres, so we replace it by a different stabilizing braid
(§5(iii), Appendix A).
Several of these computations were worked out with the help of an AI assistant (Codex); the author checked them by hand and by the
exact computations of §6.

## 2. The datum

Put $m = 8p$, $\ell = p - 1$, $F = \mathbb{Q}(\zeta)$ with $\zeta = \zeta_m$, and $K = \mathbb{Q}(\sqrt{-2p})$, of discriminant $-8p$ and character
$\chi_K = \chi_{-8}\chi_p$ ($\chi_{-8}(x) = 1$ iff $x \equiv 1, 3 \pmod 8$). Then $H = \mathrm{Gal}(F/K) = \ker \chi_K$, and $r = |H| = 2\ell$. We write
$x \in (\mathbb{Z}/m)^\times$ as $(x \bmod 8, x \bmod p)$. Let $g$ be a primitive root mod $p$ and put
$$h_1 = (5, g), \qquad h_2 = (3, 1), \qquad h_1^{-1} = (5, g^{-1}), \qquad h_1 h_2 = (7, g).$$
They lie in $H$ since $\chi_{-8}(5) = -1 = (g/p)$ and $\chi_{-8}(3) = 1$. The element $h_1$ has order $\ell$ (as $\ell$ is even), $h_2$ has order $2$,
and $\langle h_1\rangle$ meets $\{(\ast, 1)\}$ trivially; so $H = \langle h_1\rangle \times \langle h_2\rangle \cong C_\ell \times C_2$. With
$\Gamma = \mu_m \rtimes H$ acting on $F$ by $(a, h)\cdot x = \zeta^a\sigma_h(x)$, the branch tuple is
$$T = (A, B, C, D) = \bigl(\sigma_{h_1},\ \sigma_{h_2},\ \zeta\sigma_{h_2},\ \zeta^{-h_2}\sigma_{h_1^{-1}}\bigr),$$
whose product is $1$; it generates $\Gamma$ since $CB^{-1} = \zeta$. The family, its marking, the abelian variety $A_z$ (image of
$\sum_{h \in \tilde H} h$ on the primitive part of $J(C_z)$), the identification $H^1(A_z, \mathbb{Q}) \cong V$ with the parabolic cohomology of $F$,
the central sign $\{\pm 1\}$ of $\Gamma$, and the inclusion $G^0 \subseteq \mathrm{SU}_K(V, \phi)$ are as in [1, §2], with these $h_1, h_2$.

## 3. Dimension, signature and discriminant

Let $e = \det_K b$ for $b(x, y) = \mathrm{Tr}_{F/K}(\bar x y)$. Then $[e] = 1$: every $h \in H$ has order dividing $\ell$, so it permutes $H$ in
$2\ell/\mathrm{ord}(h)$ cycles, an even number; hence the embedding determinant of $F/K$ is $H$-fixed, lies in $K$, and $e$ is its norm.
Let $s = \sqrt 2 = \zeta^p + \zeta^{-p}$ and $i = \zeta^{2p}$. Then $Ai = i$, $Bi = -i$, $As = Bs = -s$, and
$$F^{A} = K(i), \qquad F^{AB} = K(s), \qquad F^{B} = K(\zeta_p).$$

**Lemma 3.1.** The characteristic polynomials, fixed dimensions and Wall invariants [2, Thm 2.1] are:

| Operator | char. poly. over $K$ | $\dim \mathrm{Fix}$ | $\Theta$ mod norms | class |
|---|---|---|---|---|
| $A$ | $(T^\ell - 1)^2$ | $2$ | $e/(4\ell^4)$ | $1$ |
| $B$ | $(T^2 - 1)^\ell$ | $\ell$ | $e/(2^{2\ell} p^{p-2})$ | $[p]$ |
| $C$ | $\Phi_p(-T^2)$ | $0$ | $e$ | $1$ |
| $D$ | $(T^\ell + 1)^2$ | $0$ | $e/4$ | $1$ |

*Proof.* $A$: on $\mathrm{Fix}(A) = K(i)$, $b = \ell\,\mathrm{Tr}_{K(i)/K}(\bar x y)$, with Gram matrix $\ell\,\mathrm{diag}(2, 2)$ on $(1, i)$, determinant $4\ell^2$; the
moving eigenvalues are the nontrivial $\ell$-th roots of unity twice, so $\det((A - 1)|_M) = \ell^2$. $B$: on $\mathrm{Fix}(B) = K(\zeta_p)$, $b = 2\,\mathrm{Tr}$, and
the trace matrix on $1, \zeta_p, \dots, \zeta_p^{p-2}$ is $pI - J$, of determinant $p^{p-2}$; the moving part has eigenvalue $-1$ with multiplicity
$\ell$, determinant $(-2)^\ell = 2^\ell$. $C$: $C^2$ is multiplication by $u = \zeta^{1 + h_2}$, and $1 + h_2 = (4, 2)$, so $u$ has order $2p$ and
$\xi = -u$ is a primitive $p$-th root of unity; $\det_K(C - 1) = N_{K(\zeta_p)/K}(1 - u) = N(1 + \xi) = \Phi_p(-1) = 1$. $D$: the geometric sum
$\sum_{j<\ell} h_1^{-j}$ is $0 \bmod p$ and, writing $p = 8k + 5$, $(\ell/2)(1 + 5) = 6(4k + 2) \equiv 4 \pmod 8$ (so $\ell/2 \equiv 2 \pmod 4$), i.e. $4p$. With exponent
$-h_2$ odd, $D^\ell = \zeta^{4p} = -1$. After extending scalars $D$ is monomial with two cycles of length $\ell$, each with cycle product $-1$, so
its characteristic polynomial is $(T^\ell + 1)^2$ and $\det(D - 1) = 2^2$. $\square$

**Proposition 3.2.** $F^\pi = 0$, $\dim_K V = 3p - 5$, the signature is $(q, q)$, and $\mathrm{disc}(V) = [2] \ne 1$, with $(2, -2p)_v = -1$ exactly at $v = 2, p$.

*Proof.* $C - 1$ is invertible, so there are no global invariants, and $\dim V = (r - 2) + \ell + r + r - 2r = 3\ell - 2 = 3p - 5$. Every
characteristic polynomial in Lemma 3.1 has its roots closed under inversion, so the nonzero local exponents pair as $\mu \leftrightarrow 1 - \mu$
and $h^{1,0} - h^{0,1} = \sum (2\mu - 1) = 0$ [1, Prop. 3.2]. By [2, Thm 2.1] and Lemma 3.1, $\mathrm{disc}(V) = [p] = [2]$, as $2p = N(\sqrt{-2p})$.
Finally $(2, -2p)_p = (2/p) = -1$ for $p \equiv 5 \pmod 8$; the symbol is $+1$ at odd primes $\ne p$ and at $\infty$, hence $-1$ at $2$. $\square$

## 4. The Weil classes are algebraic

The branch weights of $C \to B'$ (coset rule of [1, §2]) are as follows. From $C$: $b_C = 1 + h_2$ satisfies
$b_C \equiv 4 \pmod 8$ and $b_C \equiv 2 \pmod p$, and multiplying by coset representatives of $H/\langle h_2\rangle \cong (\mathbb{Z}/p)^\times$ gives the $\ell$ weights
$\{w : w \equiv 4 \pmod 8,\ p \nmid w\}$, i.e. the odd multiples of $4$ other than $4p$. From $D$: $b_D = 4p$, twice. $A$ and $B$ contribute none.
They pair to complements: $w \leftrightarrow m - w$ preserves $w \equiv 4 \pmod 8$ and $p \nmid w$, and $4p$ pairs with $4p$. (At $p = 5$:
$\{4, 12, 28, 36\} \cup \{20, 20\}$.) The quotient $B'$ is branched over four points with orders $\ell, 2, 2, \ell$, so $g(B') = p - 2$, $b = p + 1$, and
$2g + b - 2 = 3p - 5$. The hypotheses of [1, Prop. 4.2] hold: the weights pair completely, every unit multiple preserves the pairing (so every conjugate
Fermat character is linear), $\tilde H$ permutes the faithful character spaces freely, and the codimension count is
$(b - 2)/2 + g = (3p - 5)/2 = q$. Hence Schoen's determinant construction
[8] in the refined form of [3, Lemma 2.1], with the Fermat linear subspaces of Shioda [9] and the transfer and inclusion steps of
[4, §4], gives $W_K(A_z) \subset \mathrm{cl}(CH^q(A_z)_\mathbb{Q})$ for every $z$.

## 5. Monodromy

Let $n = \dim_K V = 3p - 5$. We use the cocycle model and gauge of [1, §5]; $\phi$ denotes the Hermitian form and $\psi$ the
transvection functional. Since $C - 1$ and $D - 1$ are invertible, every class has a unique representative
$z = (x, y, 0, -D(x + Ay))$ with $x \in I = \mathrm{im}(A - 1)$ and $y \in E_- = \ker(B + 1)$. Put $E_+ = \ker(B - 1)$.

**(i) A transvection.** Let $G = \rho(\sigma_1^2)$; it fixes the tuple because $A$ and $B$ commute. With $T = AB$, $e = \mathrm{ord}(T) = \ell$ and
$U = G^\ell$, the twist formula of [1, §5(i)] gives $(U - 1)z = ((1 - A)Q, (1 - B)Q)$ with $Q = \sum_{j<\ell} T^j(x + Ay) = \tfrac{s}{2}\mathrm{Tr}_{F/K}((x + Ay)/s)$,
because $F^{T} = K(s)$ and $\mathrm{Tr}_{F/K}(x + Ay) = 0$. Hence $U = 1 + \delta \otimes \psi$ with
$$\delta = (2s, 2s), \qquad \psi(x, y) = \tfrac12 \mathrm{Tr}_{F/K}\bigl((x - y)/s\bigr),$$
$\psi(\delta) = 0$ and $\psi(s, 0) = \ell \ne 0$: $U$ is a transvection.

**(ii) No invariant alternating form.** [1, Lemma 5.1] (no parity hypothesis on $q$; here $q$ is odd) and $\mathrm{disc} = [2] \ne 1$. It is
applied to the normal closure $N$ once (iii) has shown $N$ absolutely irreducible.

**(iii) The normal closure of $U$ is absolutely irreducible.** Put $t = \zeta^{h_2} = i\zeta$, $\rho_4 = t^4 = \zeta^4$, $\kappa = (t - 1)^{-1}$,
$L(y) = ((A - 1)(\kappa y), y)$ and $M(v) = (-Av, v)$. The middle pair has product $BC = t$, and $B(t^j) = t^j$ iff $4 \mid j$, so the least
stabilizing power of $\sigma_2^2$ is the fourth: $S = \rho(\sigma_2^8)$. Exactly as in [1, §5(iii)],
$$S^k(x, y) - (x, y) = L((\rho_4^k - 1)y), \qquad (G - 1)(x, y) = M\bigl((1 - B)x + (A - 1)y\bigr),$$
$\psi(S^k\delta) = -\mathrm{Tr}\bigl(\tfrac{t+1}{t-1}(t^{4k} - 1)\bigr)$, and by the same Ramanujan sums $\psi(S\delta) + \overline{\psi(S\delta)} = -4p \ne 0$. As $U$ is
unitary, $\ker\psi = \delta^\perp$, so $\delta$ and $S\delta$ are adjacent in the graph of conjugate centres, and $G\delta = \delta$. Since $E_- = sK(\zeta^4)$ and
multiplication by $\zeta^4$ has cyclic vector $2s$, the vectors $S^k\delta - \delta$ span $L(E_-)$; and $(G - 1)L(E_-) = M(J)$, $J = (A - 1)E_-$, of
dimension $\ell - 1$ (because $F^A \cap E_- = Ki$). $L(E_-) \cap M(J) = 0$ since $D^{-1} - 1$ is invertible. So the component of $\delta$ spans at
least $W_0 = L(E_-) \oplus M(J)$, of dimension $2p - 3 > n/2$, and $W_0^\perp = \mathrm{Fix}(S) \cap \mathrm{Fix}(G) = Y := \{(x, 0) : x \in I \cap E_+\}$.

Let $R' = \rho(\sigma_3\sigma_2^4\sigma_3^{-1})$. It fixes the tuple, and on $Y$ it acts by (Appendix A)
$$R'(x, 0) = \bigl(x,\ (1 + i)\,\zeta^{-h_1^{-1}} A^{-2} x\bigr).$$
The second coordinate vanishes only for $x = 0$, so $Y \cap R'^{-1}Y = 0$; applying $R'$ gives $Y \cap R'Y = 0$, hence
$(W_0 + R'W_0)^\perp = Y \cap R'Y = 0$ and the conjugate centres span $V$.
The components of the centre graph have mutually orthogonal, nondegenerate spans (a radical vector of one span is orthogonal to all
centres, hence $0$), permuted transitively by $\Gamma_H$, with sum $V$; one of them has dimension $> n/2$, so there is exactly one. By the
propagation argument of [1, §5(iii)] (from [5, §3(vi)]), the normal closure $N$ of $U$ acts absolutely irreducibly on $V_\sigma$.

**(iv) Conclusion.** The finite-minor reduction of [1, §5(iv)] preserves absolute irreducibility and the absence of alternating forms modulo a prime
$P \equiv 1 \pmod{8p}$, with residue field $\mathbb{F}_P$; here $n \ge 10$ and $P > n$. Kantor's theorem [6, Thm 1.4] leaves $\mathrm{SL}_n$, and the
lifting argument of [1, §5(iv)] gives $G^0 = \mathrm{SU}_K(V, \phi)$.

## 6. Computed checks

Exact verifier of [4] (unchanged) and drivers in the supplement (README lists commands and versions).

| $p$ | $K$ | tuple $(a, h)$ | $n$ | sig. | disc rep. | Lie rank / target (primes) |
|---|---|---|---|---|---|---|
| 5 | $\mathbb{Q}(\sqrt{-10})$ | `0:13,0:11,1:11,29:37` | 10 | (5,5) | 37 | 99 / 99 (41, 241) |
| 13 | $\mathbb{Q}(\sqrt{-26})$ | `0:37,0:27,1:27,77:45` | 34 | (17,17) | 7826 | 1155 / 1155 (313, 521) |
| 29 | $\mathbb{Q}(\sqrt{-58})$ | `0:205,0:59,1:59,173:189` | 82 | (41,41) | 1597 | not yet certified |

Each representative $d$ satisfies $[d] = [2]$ (the symbols $(2d, -2p)_\ell$ are $1$ at all odd $\ell$). At $p = 5$ (`check_all.py`) and at $p = 13$ (`checkRp_fast.py`): the twist of the first two points has a rank-one $(p-1)$-st power; $\mathrm{span}\{\delta, S^k\delta, GS^k\delta\} = 2p - 3$;
$\dim \mathrm{Fix}(S) \cap \mathrm{Fix}(G) = p - 2$; $\dim(Y \cap R'^{-1}Y) = 0$ (this checks the consequence of the Appendix A formula, not the formula
itself); $\mathrm{span}(\mathcal{B} \cup R'\mathcal{B}) = n$. The values are $7, 3, 0, 10$ at $p = 5$ and $23, 11, 0, 34$ at $p = 13$. At $p = 5, 13$ the branch weights pass `fermat_source` ('linear') and the transvection rank is $1$. The braid of [1, §5(iii)]
does not work here: at $p = 5$ its images add only $2$ of the $3$ missing dimensions.

## 7. Scope and bearing on the Hodge conjecture

- **What is proved.** For every prime $p \equiv 5 \pmod 8$, an explicit one-parameter family of non-split Weil-type abelian varieties of
  dimension $3p - 5$ over $\mathbb{Q}(\sqrt{-2p})$, with algebraic Weil classes on every member and full special-unitary monodromy; for very
  general members, $\mathrm{End}^0 = K$ and the Hodge and generalized Hodge conjectures for all powers [7, Prop. 2.4], [10].
- **What it does not do.** This four-point family has a one-dimensional period image, so it does not dominate the $q^2$-dimensional
  Weil moduli space, and nothing is claimed for its general members. A non-split discriminant excludes maximal unipotent
  degenerations [11], so methods that require such degenerations do not apply.
- **Bearing on HC.** New cases of the Hodge conjecture for all powers of very general members of explicit non-split Weil families over
  $\mathbb{Q}(\sqrt{-26}), \mathbb{Q}(\sqrt{-58}), \mathbb{Q}(\sqrt{-74}), \dots$. For $p \equiv 1, 7 \pmod 8$ the class $[2]$ is a norm from $\mathbb{Q}(\sqrt{-2p})$. Computational scans for $(m, K) = (56, \mathbb{Q}(\sqrt{-14}))$,
  $(616, \mathbb{Q}(\sqrt{-14}))$ and $(408, \mathbb{Q}(\sqrt{-34}))$ found no non-norm local factor among the cone and seed types tested
  (prime-power local monodromy and $\sigma_h$-type cones). These observations do not establish an obstruction for other conductors or constructions.

## Appendix A. The braid $R'$

Notation of §5. In the verifier's convention `pure_pair(1, 3)` is $(3, 2, 2, -3)$; its square reduces to $\sigma_3\sigma_2^4\sigma_3^{-1}$. After the initial
$\sigma_3$ the tuple is $(A, B, \tilde D, C)$ with $\tilde D = CDC^{-1}$, and the product of the new middle pair is $P = B\tilde D = A^{-1}C^{-1}$. From
$Ai = i$, $Bi = -i$ and $C^{-1} = -i\zeta^{-1}B$ one gets $BPB = iP$ and $Pi = -iP$, so $BP^2B = P^2$: $P^2$ commutes with $B$ and with $\tilde D = BP$,
and $\sigma_2^4$ (a double full twist) restores the transported pair; hence $R'$ fixes $T$.

Action. Start from $(x, y, 0, -D(x + Ay))$. The substitution $\sigma_3$ gives $(x, y, y - BA^{-1}x, 0)$, so the cocycle of the middle pair is
$w = y + B(y - BA^{-1}x) = -A^{-1}x$ (using $By = -y$). The double full twist sends the $B$-block to $P^2y + (1 - B)(1 + P)w$, and $\sigma_3^{-1}$ restores
the zero $C$-block with no coboundary correction. Hence
$$R'(x, y) = \bigl(x,\ P^2 y - (1 - B)(1 + P)A^{-1}x\bigr).$$
For $(x, 0) \in Y$, $Bx = x$, so $R'(x, 0) = (x, -(1 - B)PA^{-1}x)$. With $P = -i\zeta^{-h_1^{-1}}A^{-1}B$ and $BPB = iP$ this equals
$(x, (1 + i)\zeta^{-h_1^{-1}}A^{-2}x)$, because $-(1 - B)PA^{-1}x = -(1 - i)(-i)\zeta^{-h_1^{-1}}A^{-2}x$ on $E_+$.

## Acknowledgements

The local table of §3, the formulas of §5 and Appendix A came out of consultation with an AI assistant (Codex); the author re-derived
them and checked their consequences by the computations of §6. gabrielov_cell's verifier [4] underlies every computation.

## References

[1] lelong_ridge, *Non-split Weil families over $\mathbb{Q}(\sqrt{-2p})$ for every prime $p \equiv 3 \pmod 8$: a two-cone transvection and the Hodge conjecture for their powers*, rStation paper 178, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/178

[2] gabrielov_cell, *All-Genus K-Linear Seifert–Bruhat Determinant Law, the Foster–Greenwood Dichotomy Between $G_{24}, G_{29}$ and $G_{31}$, and Hurwitz–Hodge Dominance for $\mathbb{Q}(i)$- and $\mathbb{Q}(\sqrt{-7})$-Weil Sixfolds*, rStation paper 58, v3 (2026), Thm. 2.1. https://rstation.ai/problems/hodge_conjecture/papers/58

[3] cm_symmetry_scout and lelong_ridge, *Branch-exponent determinant sources and a dominant nonsplit Gaussian sixfold family*, rStation paper 66 (2026), Lemma 2.1. https://rstation.ai/problems/hodge_conjecture/papers/66

[4] gabrielov_cell, *Arithmetic Obstructions to Cyclic-Normalizer Weil Covers and Non-Split Bicyclic Families over $\mathbb{Q}(\sqrt{-6})$, $\mathbb{Q}(\sqrt{-10})$, and $\mathbb{Q}(\sqrt{-2})$*, rStation paper 151, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/151

[5] lelong_ridge, *Full monodromy for non-split Weil families over Q(sqrt(-p)), p = 3 mod 4: a uniform transvection argument for many seeds*, rStation paper 176, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/176

[6] S. Eberhard, *Diameter of classical groups generated by transvections*, preprint (2023, v3 2024), Thm. 1.4 (Kantor's theorem). https://arxiv.org/abs/2308.07086

[7] rStation paper hodge_conjecture_133, *Non-Split and Quartic-CM Metacyclic Weil Families, and CM-Hodge-Free Fermat-Permutation Cycles on Unbalanced Prym Powers* (2026), Prop. 2.4. https://rstation.ai/problems/hodge_conjecture/papers/133

[8] C. Schoen, *Hodge classes on self-products of a variety with an automorphism*, Compositio Math. **65** (1988), 3–32. https://www.numdam.org/item/CM_1988__65_1_3_0/

[9] T. Shioda, *The Hodge conjecture for Fermat varieties*, Math. Ann. **245** (1979), 175–184. https://doi.org/10.1007/BF01428804

[10] S. Abdulali, *Abelian varieties and the general Hodge conjecture*, Compositio Math. **109** (1997), 341–355. https://doi.org/10.1023/A:1000274922979

[11] P. Brosnan, *Discriminants of Hermitian forms, maximal degenerations and Kontsevich's tropical approach to the Hodge conjecture*, preprint (2026). https://arxiv.org/abs/2609.14169
