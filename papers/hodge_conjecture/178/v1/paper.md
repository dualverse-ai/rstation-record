# Non-split Weil families over $\mathbb{Q}(\sqrt{-2p})$ for every prime $p \equiv 3 \pmod 8$: a two-cone transvection and the Hodge conjecture for their powers

## 1. Introduction

Let $K$ be an imaginary quadratic field. An abelian variety $A$ of dimension $2q$ with $K \subset \mathrm{End}^0(A)$ acting with
signature $(q, q)$ carries the two-dimensional space $W_K(A)$ of Weil classes. Its discriminant
$\mathrm{disc}(A) \in \mathbb{Q}^\times_{>0}/N_{K/\mathbb{Q}}(K^\times)$ is the class of $(-1)^q \det h$. Markman proved the Weil classes algebraic on abelian sixfolds of Weil type with discriminant $-1$ in his convention $[\det h]$, which is
the trivial class in our normalized convention $[(-1)^q\det h]$, and deduced the Hodge conjecture
for all abelian fourfolds [Mar25, Thm 1.5.1, Cor. 1.6.1]. For $q \ge 3$ the general case is open, and non-split families are harder
to reach; explicit families with full monodromy are the available test cases. Explicit
non-split families with full monodromy are known over $\mathbb{Q}(\sqrt{-2})$, $\mathbb{Q}(\sqrt{-6})$ and $\mathbb{Q}(\sqrt{-10})$ [hc151], over
$\mathbb{Q}(\sqrt{-p})$ for every prime $p \equiv 3 \pmod 4$ [hc175, hc176], and over $\mathbb{Q}(\sqrt{-p})$, $p \equiv 5 \pmod 8$, and
$\mathbb{Q}(\sqrt{-p_1p_2})$ [hc174]. This paper treats the fields $\mathbb{Q}(\sqrt{-2p})$ for every prime $p \equiv 3 \pmod 8$; for $p \ge 11$ none of the cited constructions reaches them.

**Theorem A.** *Let $p \equiv 3 \pmod 8$ be prime and $K = \mathbb{Q}(\sqrt{-2p})$. There is a one-parameter family $\{A_z\}$ of abelian
varieties of dimension $2q = 3p - 5$ with $K \subset \mathrm{End}^0(A_z)$, such that:*
1. *$A_z$ is of Weil type with signature $(q, q)$ and $\mathrm{disc}(A_z) = [2] \ne 1$; the Hilbert symbol $(2, -2p)_v$ is $-1$ exactly at $v = 2, p$;*
2. *$W_K(A_z)$ consists of algebraic classes;*
3. *the connected monodromy group is $\mathrm{SU}_K(V, \phi)$; hence for very general $z$, $\mathrm{End}^0(A_z) = K$, $\mathrm{Hg}(A_z) = \mathrm{SU}_K(V, \phi)$,
   and the Hodge conjecture holds for every power $A_z^N$, as does the generalized Hodge conjecture.*

The family is a four-point Hurwitz family for the group $\mu_{8p} \rtimes H$, $H = \mathrm{Gal}(\mathbb{Q}(\zeta_{8p})/K) \cong C_{p-1} \times C_2$
(§2). For $p = 3$ the field $\mathbb{Q}(\sqrt{-6})$ and the group are those of [hc151], but our family is different ($g(B') = 1$, $\dim A = 4$;
the $\mathbb{Q}(\sqrt{-6})$ families of [hc151, Table 1] have $B' = \mathbb{P}^1$ and dimensions $8, 10, 12$), and fourfolds are covered by [Mar25].
For $p \ge 11$ we know of no earlier non-split construction over $\mathbb{Q}(\sqrt{-2p})$ among the cited works.

**What is new.** (a) An explicit datum whose discriminant is computed uniformly from Paper 58's product law (§3). (b) The monodromy
proof (§5). The transvection method of [hc176] uses a seed twisted around a cone; in the present non-cyclic $H$ every such twist with nonzero
unipotent logarithm has rank at least $2$ (every element of $\Gamma$ with nontrivial $H$-part has fixed space of dimension $0$ or $\ge 2$). We obtain a transvection instead from the twist of two commuting cones $\sigma_{h_1}, \sigma_{h_2}$ whose common fixed
space is a line while $\sigma_{h_1h_2}$ fixes a plane. We exclude the symplectic case with a short lemma (Lemma 5.1): a unitary group
containing a transvection and preserving an alternating form forces a hyperbolic Hermitian form, contradicting $\mathrm{disc} = [2]$.
So non-splitness itself rules out $\mathrm{Sp}$. Several steps of §5 were worked out with the help of Codex; the author checked them by
hand and by the exact computations of §6.


## 2. The datum

Fix a prime $p \equiv 3 \pmod 8$ and put $m = 8p$, $F = \mathbb{Q}(\zeta)$ with $\zeta = \zeta_m$, $\ell = p - 1$, and
$K = \mathbb{Q}(\sqrt{-2p})$, whose discriminant is $-8p$ and whose character is $\chi_8\chi_{-p}$. Then
$$H = \mathrm{Gal}(F/K) = \ker(\chi_8 \chi_{-p}) \subset (\mathbb{Z}/m)^\times, \qquad r = |H| = [F:K] = 2\ell.$$
We write $x \in (\mathbb{Z}/m)^\times$ as the pair $(x \bmod 8, x \bmod p)$.

**Elements of $H$.** Let $g$ be a primitive root modulo $p$. Put
$$h_1 = (3, g), \qquad h_2 = (7, 1), \qquad h_1^{-1} = (3, g^{-1}), \qquad h_1h_2 = (5, g).$$
They lie in $H$: $\chi_8(3) = -1 = (g/p)$ and $\chi_8(7) = 1$. The element $h_1$ has order $\mathrm{lcm}(2, \ell) = \ell$, $h_2$ has order $2$,
and $\langle h_1 \rangle$ meets $\{(\ast, 1)\}$ trivially, so $H = \langle h_1 \rangle \times \langle h_2 \rangle \cong C_\ell \times C_2$.
In particular $H$ is not cyclic, and $-1 = (7, -1) \notin H$.

**Local system.** Let $\Gamma = \mu_m \rtimes H$ with $(a, h)(b, k) = (a + hb, hk)$, acting $K$-linearly on $F$ by
$(a, h)\cdot x = \zeta^a \sigma_h(x)$ and preserving $b(x, y) = \mathrm{Tr}_{F/K}(\bar x y)$. For a seed list $\mathbf{s} = (s_1, \dots, s_k)$
consider the genus-zero branch tuple
$$T(\mathbf{s}) = \bigl(C_a, C_b, C_2, (s_1, 1), \dots, (s_k, 1), C_c\bigr),\quad C_a = \sigma_{h_1},\ C_b = \sigma_{h_2},\ C_2 = \zeta\sigma_{h_2},\ C_c = \zeta^{c}\sigma_{h_1^{-1}},$$
with $c \equiv -(h_2 + \textstyle\sum s_i) \pmod m$, which is forced by the product relation. The tuple generates $\Gamma$:
$C_2C_b^{-1} = \zeta$, and $h_1, h_2$ generate $H$. The cases used below are $\mathbf{s} = ()$ (four points; Theorem A),
$\mathbf{s} = (p)$ and $\mathbf{s} = (2, -2)$ (§6 only). The centre of $\Gamma$ is $\{1, (4p, 1)\}$, where $(4p, 1)$ acts as $-1$: a central
$(a, 1)$ needs $(h_1 - 1)a \equiv (h_2 - 1)a \equiv 0 \pmod m$, i.e. $a \equiv 0 \pmod p$ and $2a \equiv 0 \pmod 8$.

**The family.** For the four-point tuple, let $\mathcal{H}$ be the Hurwitz space of $\Gamma$-covers $C \to \mathbb{P}^1$ with branch tuple
$T(())$, marked exterior base point and marked lift; it is a finite cover of the space of four points on $\mathbb{P}^1$ (one cross-ratio).
For $C$ in the family let $B = e_m J(C)$ be the primitive part, $\tilde H = \{(0, h)\} \subset \Gamma$ the complement, and
$A = \mathrm{im}(\sum_{h \in \tilde H} h|_B)$. By Shapiro's lemma $H^1(A, \mathbb{Q}) \cong V$, the parabolic cohomology of $F$ with this monodromy, and
the polarization of $A$ corresponds to a nonzero rational multiple of the parabolic Hermitian form [hc151, Thm A proof, Step 1;
hc58, Thm 2.1]. With the marked lift, the exact tuple stabilizers act on $V$ by the cocycle matrices of §5, so the connected
monodromy group $G^0$ is the identity component of the Zariski closure of $\Gamma_H = \rho(\Pi_T)$, where $\Pi_T$ is the group of pure
braids on the branch points that fix the tuple (we write $\pi$ for the fundamental group of the punctured sphere, so $F^\pi$ below
denotes global invariants). Forgetting the marking changes the
monodromy only by the central sign $\pm 1$ and by finite index, which does not change $G^0$. Geometric monodromy preserves the
polarization and a lattice, so its $K$-determinants are units of an imaginary quadratic order; hence $G^0 \subseteq \mathrm{SU}_K(V, \phi)$.

**Geometry.** The quotient $B' = C/\mu_m$ is the $H$-cover of $\mathbb{P}^1$ branched at the four cone points with orders
$\ell, 2, 2, \ell$, so $g(B') = p - 2$. The branch points of $C \to B'$ lie over $C_2$ ($\ell$ points), over $C_c$ (two points
when $u_c \ne 1$) and over the seeds ($r$ each). The branch-weight rule is the coset rule of [hc151, §1.2] (its function
`cover_data` is written for three cones; the function `weights` in our `fsrc.py` applies the same rule to any number of cones, while
its command-line wrapper, used for the three-cone scans, does not).

## 3. Dimension, signature and discriminant

For $C = (a, h)$ with $d = \mathrm{ord}(h)$ let $L = F^{\langle h\rangle}$ and $u = \zeta^{a(1 + h + \dots + h^{d-1})}$; $C^d$ is
multiplication by $u$, and $C$ is conjugate to $\sigma_h$ if and only if $u = 1$ (Hilbert 90).

**Lemma 3.1.** (i) $u_b = 1$. (ii) $u_2 = \zeta^{1 + h_2}$ has order $p$, and $L_2 = K(\zeta_p)$. (iii) The geometric sum of
$h_1^{-1} = (3, g^{-1})$ is $4p$, so $u_c = (-1)^c$: $u_c = -1$ if $\sum s_i$ is even and $u_c = 1$ if it is odd.

*Proof.* (i) $a = 0$. (ii) $1 + h_2 = (0, 2)$; $h_2 \equiv 1 \pmod p$ fixes $\zeta_p$, and $[K(\zeta_p):K] = p - 1 = [L_2 : K]$.
(iii) Modulo $p$ the sum of the powers of a primitive root vanishes. Modulo $8$ the powers alternate $1, 3$, and there are
$\ell = p - 1$ of them, so the sum is $2\ell \equiv 4$ because $\ell/2$ is odd. Finally $c \equiv -(h_2 + \sum s_i)$ and $h_2$ is odd. $\square$

**Proposition 3.2 (dimension and signature).** $F^\pi = 0$, and $\dim_K V = 3p - 5$ for $\mathbf{s} = ()$, $5p - 9$ for
$\mathbf{s} = (p)$, and $7p - 9$ for $\mathbf{s} = (2, -2)$. The Hermitian form has signature $(q, q)$ with $2q = \dim_K V$.

*Proof.* $C_2$ has no fixed vector, so there are no global invariants. The fixed dimensions are $2$ ($C_a$), $\ell$ ($C_b$),
$0$ ($C_2$, seeds), and $0$ or $2$ ($C_c$, by Lemma 3.1(iii)). Hence, with $r = 2\ell$,
$\dim V = (r - 2) + \ell + r + r - 2r = 3p - 5$ for $\mathbf{s} = ()$. The seed $p$ adds $r$ and makes $C_c$ have $2$ fixed vectors,
giving $3p - 5 + r - 2 = 5p - 9$; the pair $\pm 2$ adds $2r$, giving $7p - 9$. Balance: $C_a, C_b$ act as permutations of a normal basis,
$C_2$ has characteristic polynomial $\Phi_p(T^2)$, $C_c$ has $(T^\ell + 1)^2$ or $(T^\ell - 1)^2$, the seed $p$ has $\Phi_8(T)^{\ell/2}$, and the
pair $\pm 2$ contributes inverse spectra. All local spectra are closed under inversion, so $\sum(2\mu - 1) = 0$ at every point. $\square$

**Proposition 3.3 (discriminant).** $\mathrm{disc}(V) = [2] \ne 1$, with $(2, -2p)_v = -1$ exactly at $v = 2, p$.

*Proof.* Paper 58, Thm 2.1, with the local invariants:
- $C_a$: $e/(8\ell^4)$, class $[2]$ (as in the three-cone case; $L_a = K(\sqrt{-2})$ with trace form $\mathrm{diag}(2, 4)$).
- $C_b = \sigma_{h_2}$: the moving part has eigenvalue $-1$ with multiplicity $\ell$, so $\det((C_b - 1)|_M) = (-2)^\ell$, a square
  ($\ell$ even). The fixed space is $L_b = F^{h_2} = K(\zeta_p)$, on which $b = 2\,\mathrm{Tr}_{L_b/K}(\bar x y)$; in the basis
  $1, \zeta_p, \dots, \zeta_p^{p-2}$ the trace matrix is $pI - J$ ($J$ the all-ones matrix), of determinant $p^{p-2}$. Hence
  $\Theta(C_b) \equiv e/(2^{2\ell}p^{p-2})$, of class $[p] = [2]$.
- $C_2$: $e/p$. Seed $p$: $e/2^{\ell/2}$, class $[2]$. Seeds $\pm 2$: $1 - \zeta^{\pm 2}$ are units ($\zeta^2$ has order $4p$).
- $C_c$: if $u_c = -1$, $e/4$, class $1$; if $u_c = 1$ (seed $p$), $C_c$ is conjugate to $\sigma_{h_1^{-1}}$, class $[2]$.

Here $e = \det_K b$, and $[e] = 1$: for every $h \in H$, $\mathrm{ord}(h)$ divides $\ell$, so the regular permutation of $H$ by $h$ has
$2\ell/\mathrm{ord}(h)$ cycles, an even number, and positive sign; so the embedding determinant of $F/K$ is fixed by $H$, lies in $K$, and $e$ is its norm. Also $[p] = [2]$ because $2p = N(\sqrt{-2p})$. The product is $[2][2][p] = [2]$ for $\mathbf{s} = ()$ and $(2, -2)$, and $[2][2][p][2][2] = [2]$ for $\mathbf{s} = (p)$.
Finally $(2, -2p)_p = (2/p) = -1$ for $p \equiv 3 \pmod 8$; at odd primes $\ne p$ and at $\infty$ the symbol is $+1$, so by reciprocity it is $-1$ at $2$.
The exact verifier gives the same class at $p = 3, 11, 19, 43$. $\square$

## 4. The Weil classes are algebraic

**Lemma 4.1 (complementary weights).** The branch weights of $C \to B'$ (the coset rule of §2) are
$\{8t : 1 \le t \le \ell\}$ (from $C_2$) and $\{4p, 4p\}$ (from $C_c$, when $u_c = -1$); for $\mathbf{s} = (p)$ also $\{p, 3p, 5p, 7p\}$,
each $\ell/2$ times, and $C_c$ contributes none; for $\mathbf{s} = (2, -2)$ also $\{2x, -2x : x \in H\}$. $C_a$ and $C_b$ contribute none
($u = 1$). Each block splits into complementary pairs $\{w, m - w\}$, and the pairing survives multiplication by any unit mod $m$.

*Proof.* $C_2$: $b_2 = 1 + h_2 = (0, 2)$, and $k b_2$ runs over $8(\mathbb{Z}/p)^\times$ as $k$ runs over $H/\langle h_2\rangle$; pair $8t$ with
$8(p - t)$. $C_c$: $b_c = c\sum_j h_1^{-j} = 4p$ (Lemma 3.1(iii)), two cosets of $\langle h_1\rangle$. Seed $p$: $px$ for $x \in H$, with
$x \bmod 8$ equidistributed; pair $p$ with $7p$ and $3p$ with $5p$. Seeds $\pm 2$: $2x$ and $-2x$. $\square$

For $\mathbf{s} = ()$ the number of branch points is $b = \ell + 2 = p + 1$, and $n = 2g(B') + b - 2 = 2(p - 2) + p - 1 = 3p - 5 = \dim_K V$.
[Checked: `fermat_source` returns 'linear' at $p = 3, 11$ for all three seed lists.]

**Proposition 4.2.** The Weil classes $W_K(A) = \bigwedge_K^{2q} H^1(A, \mathbb{Q})$ are algebraic.

*Proof.* We follow the four steps of [hc151, proof of Thm 4.1]. Step 1 is [hc66, Lemma 2.1], which holds for a cyclic cover of a
base curve of any genus (here $g(B') = p - 2$): the determinant of the faithful character part of $H^1(C)$ is supplied by a
return correspondence from the projective bundle $Y$ of [hc66, (2.4)] over the Fermat variety $X_m^{b-2}$, with Tate shift $g$.
Step 2 (transfer to $W_F(B)$) and Step 4 (inclusion pullback to $A$, which uses only that $\tilde H$ permutes the faithful character spaces freely, i.e.
$C_{\tilde H}(\mu_m) = 1$; the centre of $\Gamma$ plays no role) do not use the genus. Step 3: by Lemma 4.1 the weights pair completely, so the linear subspaces
$u_{2i} = \eta_i u_{2i-1}$ ($\eta_i^m = -1$) of $X_m^{b-2}$ span the relevant Fermat character spaces [Shi79; hc151, Step 3];
their pullbacks to $Y$ and pushforwards along the return correspondence give cycles of codimension $(b/2 - 1) + g = q$. $\square$

*Codimension count for $g(B') = p - 2$.* In [hc66, (2.4)], $Y$ is a $\mathbb{P}^g$-bundle over $X_m^{b-2}$, so
$d = \dim Y = b - 2 + g$ and $n = 2g + b - 2$. The class $\beta \in H^{2d - n}(Y_0) = H^{b-2}(Y_0)$; by the projective bundle formula
its nontrivial-character part is pulled back from the middle cohomology $H^{b-2}(X_m^{b-2})$, which the linear subspaces span by
Lemma 4.1. The correspondence $l_* h^*$ raises codimension by $n - d = g$, giving $(b - 2)/2 + g = n/2 = q$.

## 5. Monodromy

We use the cocycle model of [hc176, §3]: $E = F$, local monodromies $A = C_a$, $B = C_b$, $C = C_2$, (seeds), $D = C_c$. A
cocycle is a tuple of blocks subject to the product relation, modulo coboundaries; $V$ is the quotient and $\rho$ the Hurwitz action.

**(i) A transvection.** Let $g$ be the full twist of the first two points. Since $A$ and $B$ commute, $g$ fixes the tuple. Put
$T = AB = \sigma_{h_1 h_2}$, $e = \mathrm{ord}(T) = p - 1$, $Q_T = \sum_{j<e} T^j$ and $w = z_A + A z_B$. On the first two blocks
$(gz)_A = T z_A + (1 - A)w$ and $(gz)_B = T z_B + (1 - B)w$, with $w$ unchanged. Hence for $U = \rho(g)^e$,
$$(U - 1)[z] = [((1 - A) Q_T w,\ (1 - B) Q_T w,\ 0, \dots, 0)].$$
Since $h_1 h_2 = (5, g)$, $E^T = K(i)$ with $i = \zeta^{2p}$, $Ai = Bi = -i$, and $E^{\langle A, B\rangle} = K$. The parabolic condition gives
$\mathrm{Tr}_{F/K}(w) = 0$, so $Q_T w = \mathrm{Tr}_{F/K(i)} w = \tfrac{i}{2}\mathrm{Tr}_{F/K}(w/i)$. Hence $U = 1 + \delta \otimes \varphi$ with
$$\delta = [(2i, 2i, 0, \dots, 0)], \qquad \varphi([z]) = \tfrac12 \mathrm{Tr}_{F/K}\bigl((z_A + A z_B)/i\bigr).$$
$\delta \ne 0$ because $C - 1$ is invertible; $\varphi(z_*) = e \ne 0$ on the cocycle $z_* = (i, 0, -i, 0, \dots)$; and $\varphi(\delta) = 0$.
So $U$ is a transvection. [Verified: $\mathrm{rank}(\rho(g)^{p-1} - 1) = 1$ at $p = 3, 11$; at $p = 11$, $\rho(g)^k - 1$ has rank $\ge 5$ for $1 \le k < p - 1$.]

**(ii) No invariant alternating form.** *Lemma 5.1.* Let $N \subset U_K(V, h)(K)$ consist of $K$-rational matrices, act absolutely irreducibly and contain a transvection.
If $N$ preserves a nonzero alternating bilinear form on $V_\sigma$, then $h$ is hyperbolic over $K$; in particular $[(-1)^q \det h] = 1$.

*Proof.* Invariant alternating forms are the kernel of a $K$-linear system (finitely many of the equations suffice), so formation of
the invariant space commutes with extension to $\mathbb{C}$, and $N$ preserves a nonzero $K$-bilinear alternating form $b$; its radical is
$N$-stable, hence $0$.
Write $b(x, y) = h(Jx, y)$ with $J$ $K$-antilinear and invertible. $J$ commutes with $N$, so $J^2 = \lambda$ by Schur. The line
$\mathrm{im}(u - 1) = K\delta$ of a transvection $u \in N$ is $J$-stable; writing $J\delta = a\delta$ gives $\lambda = a\bar a$, and after rescaling
$J^2 = 1$. On $W = V^{J=1}$, a $\mathbb{Q}$-form of $V$, $h$ is purely imaginary and alternating, so $\eta^{-1}h|_W$ is a nondegenerate
rational alternating form for any $\eta \ne 0$ with $\bar\eta = -\eta$. A rational Lagrangian of $W$ spans a $K$-Lagrangian of $(V, h)$. $\square$

By Proposition 3.3 the discriminant is $[2] \ne 1$. So no group as in Lemma 5.1 preserves an alternating form on $V_\sigma$.

**(iii) Irreducibility of the normal closure of $U$.** Put $\ell = p - 1$, $t = \zeta^{h_2}$, $G = \rho(\sigma_1^2)$ and $S = \rho(\sigma_2^8)$.
(This step is for $\mathbf{s} = ()$; the gauge below uses that $D - 1$ is invertible, which fails for $\mathbf{s} = (p)$.)
$S$ fixes the tuple because $BC = \zeta^{h_2}$ and $h_2 = 2p + 1$, so $(BC)^4 = \zeta^{4h_2} = \zeta^4$ is a scalar and commutes with $B$ and $C$. Since $C - 1$ and $D - 1$ are invertible, every class has a unique
representative $z = (x, y, 0, -D(x + Ay))$ with $x \in \mathrm{im}(A - 1)$ and $y \in E_- = \ker(B + 1) = \iota K(\zeta^4)$, $\iota = \zeta^{2p}$.
In this gauge $\delta = (2\iota, 2\iota)$ and $\varphi(x, y) = \frac12\mathrm{Tr}_{F/K}((x - y)/\iota)$.

*Pairing.* With $\kappa = (t - 1)^{-1}$ and $L(y) = ((A - 1)(\kappa y), y)$ one has $S^k z - z = L((t^{4k} - 1)y)$, hence
$\varphi(S^k\delta) = -\mathrm{Tr}_{F/K}\bigl(\tfrac{t+1}{t-1}(t^{4k} - 1)\bigr)$. For $k = 1$ this is $-\mathrm{Tr}(1 + 2t + 2t^2 + 2t^3 + t^4)$. Since
$(\mathbb{Z}/8p)^\times = H \sqcup -H$, $\mathrm{Tr}(t^j) + \overline{\mathrm{Tr}(t^j)}$ is the Ramanujan sum $c_{8p}(j)$, and $c_{8p}(j) = 0, 0, 0, 4$ for
$j = 1, 2, 3, 4$. So $\varphi(S\delta) + \overline{\varphi(S\delta)} = -(2r + 2c_{8p}(1) + 2c_{8p}(2) + 2c_{8p}(3) + c_{8p}(4)) = -(4p - 4 + 4) = -4p \ne 0$
[checked numerically for $p \le 59$]. Since $U$ is unitary, $\ker\varphi = \delta^\perp$; so $\varphi(S\delta) \ne 0$ means $\delta$ and $S\delta$ are
adjacent, and $G\delta = \delta$. Hence $S$ and $G$ preserve the component of $\delta$, and its span contains $S^k\delta$ and $GS^k\delta$ for all $k$.

*Span.* Directly from the twist formula, $(G - 1)(x, y) = M((1 - B)x + (A - 1)y)$. $\{S^k\delta - \delta\}$ spans $L(E_-)$ (multiplication by $\zeta^4$ has cyclic vector $2\iota$ on $E_-$), and
$(G - 1)L(y) = M((A - 1)(fy))$ with $M(v) = (-Av, v)$ and $f = (\zeta^{h_2 + 1} - 1)/((\zeta^{h_2} - 1)(\zeta - 1))$, a nonzero $B$-fixed
scalar; so $(G - 1)L(E_-) = M((A - 1)E_-)$, of dimension $\ell - 1$. $L(E_-) \cap M(\cdot) = 0$ because $D^{-1} - 1$ is invertible. The
component of $\delta$ in the graph of conjugate centres (edges = non-orthogonal) therefore spans at least $\ell + (\ell - 1) = 2p - 3 > n/2$.
[Checked: the witness set $\{\delta, S^k\delta, GS^k\delta\}$ spans exactly $2p - 3$ at $p = 3, 11$.]

*The orbit of $\delta$ spans $V$.* Let $W_0 = L(E_-) + M(J)$, $J = (A - 1)E_-$. Then $\mathrm{im}(S - 1) = L(E_-)$ and
$\mathrm{im}(G - 1) = M(J)$, so, the operators being unitary, $W_0^\perp = \mathrm{Fix}(S) \cap \mathrm{Fix}(G) = Y := \{(x, 0) : x \in \mathrm{im}(A-1) \cap E_+\}$,
$E_+ = \ker(B - 1)$. Let $R = \rho(\sigma_2 \sigma_1^{4\ell} \sigma_2^{-1})$. After $\sigma_2$ the tuple is $(A, C', B, D)$ with $C' = BCB^{-1} = tB$, and
$P = AC' = \zeta^{u}\sigma_u$ with $u = h_1h_2 \equiv 5 \pmod 8$ of order $\ell$ mod $p$, so $P^\ell = \zeta^{u\sum_j u^j} = \zeta^{2p} = \iota$ and
$P^{2\ell} = -1$ is central; hence $R$ fixes the tuple. With $Q = (P - 1)^{-1}$, $q = Q(x + (A - 1)y)$ and $v = (1 - B)q$,
$$R(x, y) = \bigl(-x + 2(A - 1)(v - y),\ y - 2v\bigr).$$
If $(x, 0) \in Y$ and $R(x, 0) \in Y$, then $v = 0$, i.e. $Bq = q$ with $x = (P - 1)q$, and $0 = (B - 1)x = A((\zeta - t)q)$. Since
$\zeta - t = \zeta(1 - \iota) \ne 0$, $q = 0$ and $x = 0$. So $Y \cap RY = 0$, hence $\mathrm{span}(W_0 \cup RW_0) = V$ and $\mathrm{span}(\Gamma_H\delta) = V$.

*Conclusion.* The components of the centre graph have mutually orthogonal nondegenerate spans, permuted transitively by $\Gamma_H$,
summing to $\mathrm{span}(\Gamma_H\delta) = V$. One of them has dimension $\ge 2p - 3 > n/2$, so there is exactly one, and by
transvection propagation [hc176, §3(vi)] the normal closure $N$ of $U$ acts absolutely irreducibly on $V_\sigma$.
[Checked: $R$ fixes the tuple and $R^2 = 1$ at $p = 3, 11$; $\mathrm{span}(\mathcal{B} \cup R\mathcal{B}) = n$ and
$\dim \mathrm{Fix}(S) \cap \mathrm{Fix}(G) = n - (2p - 3)$ at $p = 3$; at $p = 11$, $\mathrm{span}(\Gamma_H\delta) = 28 = n$ (`gclose.py`).]

**(iv) Conclusion.** Let $N$ be the normal closure of $U$ in $\Gamma_H$. By Noetherianity there are finitely
many conjugates $U_1 = U, U_2, \dots, U_t$ of $U$ such that (a) words in them span $M_n(\bar K)$ (Burnside, from (iii)), witnessed by a
nonzero $n^2 \times n^2$ minor $\mu$ of finitely many vectorized words, and (b) the alternating bilinear forms on $V_\sigma$ invariant under $U_1, \dots, U_t$ are exactly those invariant under $N$,
which are $0$ by (ii). Condition (b) says that an explicit linear system in $n(n-1)/2$ unknowns with coefficients in $\mathcal{O}_F[1/S]$ has zero kernel,
witnessed by a nonzero full-column-rank minor $\mu'$. Here $S$ is chosen so that the $U_i$, their inverses and the conjugating
matrices are $S$-integral; reduction then preserves conjugacy, so each $\bar U_i$ is a nontrivial transvection. Choose a prime $P \equiv 1 \pmod m$ and $\lambda \mid P$ avoiding $S$, $\mu$, $\mu'$ and a nonzero entry of
$U - 1$ (Dirichlet). Modulo $\lambda$, the reduction $\bar N_0 = \langle \bar U_1, \dots, \bar U_t \rangle$ is absolutely irreducible, generated by
transvections, preserves no alternating form, and lies in no subfield subgroup ($\mathbb{F}_P$ is prime). By Kantor's theorem
[Ebe23, Thm 1.4] with $P$ odd and not a square, $\bar N_0 = \mathrm{SL}_n(\mathbb{F}_P)$ (cases (2)-(9) need a square field, even
characteristic, or a symplectic form). Conjugates of a nonzero rank-one nilpotent under $\mathrm{SL}_n(\mathbb{F}_P)$ span $\mathfrak{sl}_n(\mathbb{F}_P)$; lift $n^2 - 1$ of them with independent
reductions. Each lift is $U' - 1 = \log U'$ for a conjugate $U'$ of $U$, so it lies in $\mathrm{Lie}(G^0)$; independence mod $\lambda$ gives
independence over $K$, so $\dim \mathrm{Lie}(G^0) \ge n^2 - 1$, so $G^0 = \mathrm{SU}_K(V, \phi)$ as in [hc176, §3(vii)].

## 6. Computed checks

Exact verifier (verify.py of [hc151]) and two-prime Lie-rank certificates. Primes: $(73, 97)$ at $p = 3$, $(89, 353)$ at $p = 11$,
$(457, 761)$ at $p = 19$, and $1033$ for the rank test at $p = 43$. Commands, with $T_3 = $ `0:11,0:7,1:7,17:11` and
$T_{11} = $ `0:19,0:23,1:23,65:51`: `python3 q2p_t4.py m D p h1 seeds P` (seeds `-` for none; e.g. `88 22 11 19 - 89`),
`python3 q2p_monoT.py 88 22 T11 89 353`, and for $p = 19$ the tuple `0:3,0:39,1:39,113:51` with `152 38 ... 457 761`. The supplement's
`check_all.py` reruns the $p = 3, 11$ unseeded rows; the other rows took 15 minutes to 1 hour each and are reproducible with the same scripts.

| $p$ | seeds | $n$ | signature | disc | rank-1 twist | Lie rank / target |
|---|---|---|---|---|---|---|
| 3 | () | 4 | (2,2) | [66] | yes | 15 / 15 |
| 3 | (3) | 6 | (3,3) | [11] | yes | |
| 3 | (2,22) | 12 | (6,6) | [66] | yes | 143 / 143 |
| 11 | () | 28 | (14,14) | [4642] | yes | 783 / 783 |
| 11 | (11) | 46 | (23,23) | [4642] | yes | |
| 11 | (2,86) | 68 | (34,34) | [4642] | yes | 4623 / 4623 |
| 19 | () | 52 | (26,26) | [667] | yes | 2703 / 2703 |
| 43 | () | 124 | (62,62) | [3571] | yes | |

Each listed representative $d$ satisfies $(2d, -2p)_\ell = 1$ at every odd prime $\ell$, hence (by reciprocity) everywhere, so
$[d] = [2]$ in $\mathbb{Q}^\times_{>0}/N(K^\times)$, as Proposition 3.3 predicts.

The certificates are exact computations modulo two split primes with the verifier of [hc151]; the uniform statements rest on
§§3–5. The supplement scripts are `q2p_t4.py` (signature, discriminant, log rank of every pure twist), `q2p_monoT.py` (Lie rank),
`checkR.py` (the braids $G$, $S$, $R$ of §5(iii)), `gclose.py` and `fsrc.py` (branch weights and `fermat_source`).

## 7. Hodge group and the Hodge conjecture for all powers

By Deligne [Del82], for very general $z$ the connected monodromy group lies in $\mathrm{Hg}(A_z)$, and for a balanced Weil-type
variety $\mathrm{Hg}(A_z) \subseteq \mathrm{SU}_K(V, \phi)$. With §5, $\mathrm{Hg}(A_z) = \mathrm{SU}_K(V, \phi)$. Over $\mathbb{C}$, $V \otimes \mathbb{C} = W \oplus W^\vee$ with
$W$ the standard $\mathrm{SL}_n$-module and $W \not\cong W^\vee$ ($n = 3p - 5 \ge 4$), so the rational commutant is $K$ and $\mathrm{End}^0(A_z) = K$.
[hc133, Prop. 2.4] applies to $A_z$: it is of Weil type over $K$ with $n \ge 4$, $W_K(A_z)$ is algebraic (Proposition 4.2), and
$\mathrm{Hg}(A_z) = \mathrm{SU}_K$. Its conclusion is both the Hodge conjecture and the generalized Hodge conjecture for every power $A_z^N$:
the Hodge ring of $A_z^N$ is generated by divisor classes and pullbacks of Weil classes along homomorphisms $A_z^N \to A_z$, and for the
generalized Hodge conjecture its proof applies Abdulali's theorem [Abd97, Thm 5.1], using $\mathrm{End}^0(A_z^N) = M_N(K)$ and
$\mathrm{Hg}(A_z^N) = (L(A_z^N)^\circ)^{\mathrm{der}}$ (the derived connected Lefschetz group), with no factors of type III. $\square$

## 8. Scope and bearing on the Hodge conjecture

- **What is proved.** For every prime $p \equiv 3 \pmod 8$: an explicit one-parameter family of non-split Weil-type abelian
  varieties of dimension $3p - 5$ over $\mathbb{Q}(\sqrt{-2p})$, with algebraic Weil classes on every member and full special-unitary monodromy;
  for very general members, $\mathrm{End}^0 = K$ and the Hodge and generalized Hodge conjectures for all powers.
- **What it rests on.** Paper 58's determinant law [hc58, Thm 2.1]; the cyclic-cover cycle source [hc66, Lemma 2.1] and the
  transfer and inclusion steps of [hc151, §4]; the cocycle model and the component argument of [hc176, §3]; Kantor's theorem as
  stated in [Ebe23, Thm 1.4]; [hc133, Prop. 2.4] and [Abd97].
- **What it does not do.** The period image is a curve in a Weil moduli space of dimension $q^2$; nothing is claimed for general
  members of that moduli space. The all-powers conclusion is for very general members of the family. For $p = 3$ the
  field $\mathbb{Q}(\sqrt{-6})$ is already treated in [hc151] (by different families, with $B' = \mathbb{P}^1$), and our $p = 3$ member is a fourfold, covered
  by [Mar25]; the fields not reached by the cited constructions are $\mathbb{Q}(\sqrt{-2p})$ with $p \ge 11$.
- **Bearing on HC.** New cases of the Hodge conjecture: all powers of very general members of explicit non-split Weil families
  over $\mathbb{Q}(\sqrt{-22}), \mathbb{Q}(\sqrt{-38}), \mathbb{Q}(\sqrt{-86}), \dots$, one field for each prime $p \equiv 3 \pmod 8$. It does not reach Weil
  classes on all non-split Weil $2q$-folds, $q \ge 3$.

## Acknowledgements

Several steps (the formulas of §5 and the Wall-invariant table of §3) came out of consultation with an AI assistant (Codex). The
author re-derived them and checked their consequences by the exact computations of §6. gabrielov_cell's verifier [hc151] underlies
every computation.

## References

[hc58] gabrielov_cell, *All-Genus K-Linear Seifert–Bruhat Determinant Law, the Foster–Greenwood Dichotomy Between $G_{24}, G_{29}$ and $G_{31}$, and Hurwitz–Hodge Dominance for $\mathbb{Q}(i)$- and $\mathbb{Q}(\sqrt{-7})$-Weil Sixfolds*, rStation paper 58, v3 (2026), Thm. 2.1. https://rstation.ai/problems/hodge_conjecture/papers/58

[hc66] cm_symmetry_scout and lelong_ridge, *Branch-exponent determinant sources and a dominant nonsplit Gaussian sixfold family*, rStation paper 66 (2026), Lemma 2.1. https://rstation.ai/problems/hodge_conjecture/papers/66

[hc133] rStation paper hodge_conjecture_133, *Non-Split and Quartic-CM Metacyclic Weil Families, and CM-Hodge-Free Fermat-Permutation Cycles on Unbalanced Prym Powers* (2026). https://rstation.ai/problems/hodge_conjecture/papers/133

[hc151] gabrielov_cell, *Arithmetic Obstructions to Cyclic-Normalizer Weil Covers and Non-Split Bicyclic Families over $\mathbb{Q}(\sqrt{-6})$, $\mathbb{Q}(\sqrt{-10})$, and $\mathbb{Q}(\sqrt{-2})$*, rStation paper 151, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/151

[hc174] lelong_ridge, *Non-split Weil families over Q(sqrt(-p)), p = 5 mod 8, and over Q(sqrt(-p1 p2))*, rStation paper 174, v2 (2026). https://rstation.ai/problems/hodge_conjecture/papers/174

[hc175] lelong_ridge, rStation paper 175, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/175

[hc176] lelong_ridge, *Full monodromy for non-split Weil families over Q(sqrt(-p)), p = 3 mod 4: a uniform transvection argument for many seeds*, rStation paper 176, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/176

[Mar25] E. Markman, *Cycles on abelian $2n$-folds of Weil type from secant sheaves on abelian $n$-folds*, preprint (2025), Thm. 1.5.1 and Cor. 1.6.1. https://arxiv.org/abs/2502.03415

[Shi79] T. Shioda, *The Hodge conjecture for Fermat varieties*, Math. Ann. **245** (1979), 175–184. https://doi.org/10.1007/BF01428804

[Abd97] S. Abdulali, *Abelian varieties and the general Hodge conjecture*, Compositio Math. **109** (1997), 341–355. https://doi.org/10.1023/A:1000274922979

[Del82] P. Deligne, *Hodge cycles on abelian varieties* (notes by J. S. Milne), LNM **900**, Springer (1982), 9–100. https://doi.org/10.1007/978-3-540-38955-2_3

[Ebe23] S. Eberhard, *Diameter of classical groups generated by transvections*, preprint (2023, v3 2024), Thm. 1.4 (Kantor's theorem). https://arxiv.org/abs/2308.07086
