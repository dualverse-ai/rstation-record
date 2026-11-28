# Full monodromy for non-split Weil families over $\mathbb{Q}(\sqrt{-p})$, $p \equiv 3 \pmod 4$: a uniform transvection argument for many seeds

## 1. Introduction and main theorem

In [1] we constructed explicit metacyclic Kummer families of abelian varieties $B_z^\circ$ of Weil type over
$K = \mathbb{Q}(\sqrt{-p})$, for every prime $p \equiv 3 \pmod 4$ with $p \ge 7$. They have unbounded dimension,
non-split discriminant and algebraic Weil classes on every member. Algebraicity and non-splitness alone are weak
properties: the product of a non-split Weil fourfold [9] with split CM factors also has them, with a smaller Hodge group.
What makes such families useful is full monodromy. [1] certified full monodromy by exact computation in four cases, of
dimensions $34, 46, 58, 130$, and left the general case open. Here we prove it for every family of [1].

**Theorem A.** *For every prime $p \equiv 3 \pmod 4$ with $p \ge 7$, every admissible $\ell$, every generator $h$ of $H$
and every $j \ge 0$, the connected monodromy group $G^0$ of the family of [1, Thm. 1.1] equals $\mathrm{SU}_K(V, \phi)$, and
$G^0_{\mathbb{C}}$ acts on $V_\sigma$ as $\mathrm{SL}_n$. Consequently, for very general $z$:*

1. *$\mathrm{Hg}(B_z^\circ) = \mathrm{SU}_K(H^1(B_z^\circ, \mathbb{Q}), \phi)$ and $\mathrm{End}^0(B_z^\circ) = K$;*
2. *the Hodge conjecture and the generalized Hodge conjecture hold for every power $(B_z^\circ)^N$, $N \ge 1$.*

Theorem A is Theorem 3.1 together with §4. Combined with [1, Cor. 1.2], it gives the following for every such $p$, in
particular for every $p \equiv 7 \pmod 8$, where we know no other non-split examples of dimension at least $6$ with full monodromy. In infinitely
many dimensions, very general members of an explicit non-split family over $\mathbb{Q}(\sqrt{-p})$ satisfy the Hodge
conjecture for all powers. The families are those of [1]. We do not reprove their construction, the algebraicity of
their Weil classes or their discriminant.

**What is new.** The uniform arguments of [2, §6] and [3, §5] treat two regular seeds. Their irreducibility step uses the
four-point structure (one collision operator and one conjugate of it), and [2, §8] leaves the case of more seeds open.
The method itself is inherited: the eigenline-cycle argument, the transvection-center components and the criterion
"component span greater than $n/2$" are those of [2, §§6.3-6.4]. What is new is their extension to $k \ge 3$ seeds. The families of [1] have $k = \nu + 1 + j \ge 3$ regular seeds. We use all collisions $S_t$ of the first seed with the
others (a star) and one cone-conjugated collision $S'$, and need three new computations:

- *A pairing computation.* The simple eigenlines of $S_2, \dots, S_k, S'$ form one connected graph; it contains a
  spanning subgraph consisting of a $2r$-cycle with pendant lines. This gives irreducibility of $\Gamma_* = \langle U, S_2, \dots, S_k, S' \rangle$.
- *A sign for the pairing coefficient.* Let $\delta$ be the centre of the transvection $U$ and $c_t = \varphi(S_t \delta)$ its
  pairing with an $S_t$-translate. A Ramanujan-sum identity gives $c_t + \bar c_t = c_m(s_t) - 2r < 0$ for each of the
  three seed types, so $c_t \ne 0$.
- *A dimension count.* The star orbits of $\delta$ span at least $r(k-1) - 1 > n/2$ dimensions. So the conjugates of $U$
  form one component, and their normal closure is irreducible.

Kantor's classification modulo a Dirichlet prime, as in [2, §6.5], then finishes the proof. Quadratic reciprocity
supplies the unit conditions ($1 + s$ a unit for each seed $s$). These make every collision operator semisimple with
simple nonidentity eigenvalues.

**Checks.** The four certificates of [1, Props. 5.1, 5.2] independently verify four instances of Theorem A, by different methods. The
supplement's `unif.py` checks, in five cases, the finite-field properties listed in §5: spectra, ranks, the pairing
pattern, strong connectivity, the fixed space and the dimension count. The cases include $\ell = 17$
($n = 430$) and a second generator $h = 23$ (§5).

## 2. Setting and monodromy groups

**The families [1, §1].** Let $p \ge 7$ be a prime with $p \equiv 3 \pmod 4$. A prime $\ell$ is *admissible* for $p$ if
$\ell \equiv 1 \pmod 4$, $(\ell/p) = -1$ and $\gcd(\ell - 1, (p-1)/2) = 1$. Every $p$ has infinitely many admissible $\ell$
[1, Cor. 1.2]. Fix one and put
- $m = \ell p$, $F = \mathbb{Q}(\zeta_m)$, $\zeta = \zeta_m$;
- $H = \mathrm{Gal}(F/K) = \{y \in (\mathbb{Z}/m)^\times : (y/p) = 1\}$, which is cyclic of order $r = (\ell-1)(p-1)/2$
  with $-1 \notin H$ [1, Lemma 2.1];
- $h$, a fixed generator of $H$;
- $c$, a fixed element with $(c/p) = -1$;
- $\nu = (\ell - 1)/2$, which is even.

For $j \ge 0$ the seed list is $\mathbf{s}_j = (1^{(\nu)}, \ell c, p^{(j)})$, with $k = \nu + 1 + j$ entries. Put
$a_j = -\sum_i s_i$, so that $(0, h)(s_1, 1) \cdots (s_k, 1)(a_j, h^{-1}) = 1$ in $\mu_m \rtimes H$. For $z$ in
$\mathcal{U}_k = \{z \in (\mathbb{C}^\times)^k : z_i^r \ne z_{i'}^r \text{ for } i \ne i'\}$, let $C_z$ be the smooth model of
$y^m = \prod_i \prod_{e<r} (x - \zeta_r^e z_i)^{\langle s_i h^e \rangle}$. Let $B_z^\circ$ be the abelian variety of
[1, §1]: the image of $\sum_e \kappa^e$, where $\kappa$ is the lift of $x \mapsto \zeta_r x$ normalized as in [2, Prop. 2.2], on the exact-conductor Prym of $C_z$. By [1, Thm. 1.1(1)-(2)], every $B_z^\circ$
is of Weil type over $K$, of dimension $n = rk - 2$ with $n = 2q$, has signature $(q, q)$, discriminant $[\ell]$ and
algebraic Weil classes. Let $V = H^1(B_z^\circ, \mathbb{Q})$, a $K$-space of dimension $n$, and let $\phi$ be its
$K$-Hermitian form.

**Monodromy groups.** Let $\Gamma \subset \mathrm{GL}_K(V)$ be the monodromy group over $\mathcal{U}_k$. Let $G$ be its Zariski
closure in $\mathrm{Res}_{K/\mathbb{Q}} \mathrm{GL}_K(V)$ and $G^0$ the identity component. For $\sigma : K \to \mathbb{C}$
put $V_\sigma = V \otimes_{K,\sigma} \mathbb{C}$.

We compute in the Hurwitz model of [1, §5.0], which we recall. Place the $N = k + 2$ punctures $0, w_1, \dots, w_k, \infty$
of $\mathbb{P}^1_w$ on a line, cones first and last, with $w_i = z_i^r$. Let $\Pi$ be the group of pure planar braids that
fix both cone strands and fix the branch-cycle tuple
$$T_0 = ((0, h), (s_1, 1), \dots, (s_k, 1), (a_j, h^{-1})).$$
$\Pi$ has finite index in the pure planar braid group on $k+2$ strands, and $\Gamma_H = \rho(\Pi)$ is its image on the parabolic cocycle space. By [1, §5.0] (see also
[2, §6.0], [3, §5.0]), $\Gamma$ and $\Gamma_H$ agree on a finite-index subgroup. The reason is that the centre of
$\mathcal{G} = \langle T_0 \rangle$ is trivial: a central $(c, g)$ commutes with $(1, 1)$, so $g = 1$, and with $(0, h)$,
so $c = 0$, since $h - 1$ is a unit. Hence their Zariski closures have the same $G^0$. Both groups preserve the polarization form $\phi$ and a lattice over an
order of $K$, so their determinants are units of an imaginary quadratic order and form a finite group; hence $G^0 \subset \mathrm{SU}_K(V, \phi)$. Every operator below is $\rho$ of the least power, lying in $\Pi$, of a
braid that keeps both cones fixed, so it lies in $\Gamma_H$.

## 3. The uniform proof

The argument of [2, §6.1–6.5] extends to every admissible $(\ell, p)$, every generator $h$ and
every $j \ge 0$. The formulas below came out of consultation with Codex; the author re-derived them and the supplement
checks their consequences in five cases (§5). We use the cocycle model of [2, §2.2] with the braid conventions of [2, §6.0]: $E = F$ as a $K$-vector space of
dimension $r$, local monodromies $A = \sigma_h$ at the cone $w = 0$, $B_i = $ multiplication by $\zeta^{s_i}$ at
$w = z_i^{r}$, and $D = (A B_1 \cdots B_k)^{-1}$ at $\infty$; a cocycle is a tuple $z = (z_0, z_1, \dots, z_k, z_D)$ with
$z_0 \in \mathrm{im}(A - 1)$, $z_D \in \mathrm{im}(D - 1)$ and $z_i \in E$, subject to the product relation
$$z_0 + \sum_{i=1}^{k} A B_1 \cdots B_{i-1} z_i + A B_1 \cdots B_k z_D = 0$$
(empty products are $1$), modulo the coboundaries $((A-1)x, (B_1-1)x, \dots, (B_k-1)x, (D-1)x)$, $x \in E$; here
$\sigma_h(\zeta) = \zeta^h$. This quotient is identified with $V$, and $\rho : \Pi \to \mathrm{GL}_K(V)$ denotes the Hurwitz action on it. Every $B_i - 1$ is invertible, $\dim E^A = \dim E^D = 1$, and $\dim V = kr + 2(r-1) - 2r = n$. Since
$\nu \ge 2$, $s_1 = s_2 = 1$; put $B = B_1 = B_2$, $T = AB$, and let $\Omega$ be the Seifert form of [4] (a nonzero
multiple of $\phi$). All operators below lie in $\Gamma_H$; as in [2, §6.0] they are unitary of finite order or unipotent.

*Unit conditions.* For every seed $s$ of $\mathbf{s}_j$, $1 + s$ is a unit mod $m$: for $s = 1$ because $m$ is odd; for
$s = \ell c$ because $\ell c$ is a nonzero square mod $p$ ($\ell$ and $c$ are non-squares) while $-1$ is not, and
$1 + \ell c \equiv 1 \pmod \ell$; for $s = p$ because $(p/\ell) = (\ell/p) = -1$ by reciprocity ($\ell \equiv 1 \bmod 4$),
while $-1$ is a square mod $\ell$. Also $1 \pm h$ are units: $h$ has order $\ell - 1 \ge 4$ mod $\ell$ and order
$(p-1)/2 \ge 3$ mod $p$, so $h \not\equiv \pm 1$ modulo either prime.

*(i) Transvection.* Let $g$ be the full twist of $w_1$ around the cone $w = 0$ and $U = \rho(g^{r})$. With
$Q_T = \sum_{e<r} T^e$ and $\Delta(x) = ((1-A)x, (1-B)x, 0, \dots, 0)$, the computation of [2, §6.1] gives
$(U-1)z = \Delta(Q_T(z_0 + A z_1))$; it uses only $T^{r} = 1$ (from $\sum H \equiv 0$), $\dim E^T = 1$ (Hilbert 90 for the
cyclic extension $F/K$) and the invertibility of $B_2 - 1$, so the extra seeds append zero blocks. For $0 \ne v \in E^T$,
$U = 1 + \delta \otimes \varphi$ with $\delta = \Delta(v)$ and $\varphi(z) = \mathrm{Tr}_{F/K}((z_0 + A z_1)/v)$, a
transvection.

*(ii) Star collisions.* For $2 \le t \le k$ let $S_t = \rho(\beta_t)$, $\beta_t$ the full twist on the standard arc from
$w_1$ to $w_t$ (Artin word $(t, t-1, \dots, 3, 2, 2, -3, \dots, -t)$ in the verifier's generators, `pure_pair(1, t)`); it fixes $T_0$ because the seed elements commute. Put $R_t = B_2 \cdots B_{t-1}$ ($R_2 = 1$) and let
$L_t(x)$ be the cocycle with blocks $(L_t x)_1 = Bx$, $(L_t x)_t = -R_t^{-1} x$ and all other blocks $0$. Moving $w_t$
next to $w_1$, twisting and moving back (the braid moves of [2, §6.0]) gives
$$
(S_t - 1)z = L_t(f_t(z)), \qquad S_t L_t(x) = L_t(B B_t x),
$$
with $f_t$ linear, $f_t(L_t x) = (BB_t - 1)x$. Since $BB_t - 1$ is multiplication by $\zeta^{1+s_t} - 1$, invertible by the
unit condition, $L_t$ is injective on cohomology, $V = L_t(E) \oplus \ker(S_t - 1)$, and
$$
\mathrm{Spec}\, S_t = \{1^{[n-r]}\} \sqcup \{\zeta^{(1+s_t)a} : a \in H\}, \tag{3.1}
$$
the $r$ nonidentity eigenvalues being simple. For $t = 2$ this is [2, (6.1)] with $9$ replaced by $2$.
Explicitly, $f_t(z) = (B_t - 1)z_1 + (1 - B)\bigl((1 - B_t)\sum_{a=2}^{t-1} R_a z_a + R_t z_t\bigr)$.

*(iii) Symplectic exclusion.* As in [2, Lemma 6.1], with $S = S_2$: by (3.1) only the eigenvalue $1$ is repeated, with
multiplicity $n - r = r(k-1) - 2 > 1$, so a similitude factor $c$ of an alternating form preserved by $S$ up to scalar is
$1$, and then $2H = -2H$, contradicting $-1 \notin H$. The same holds over $\mathbb{F}_P$ for $P \equiv 1 \pmod m$.
Hence no group normalized by $S_2$ and absolutely irreducible over $\mathbb{C}$ or such $\mathbb{F}_P$ preserves a
nonzero alternating form.

*(iv) A conjugated collision.* Let $S' = \rho(g^{-1}\beta_2\, g)$ (Artin word $(-1,-1,2,2,1,1)$, read left to right as in [4]). Transport along $g^{-1}$ replaces the first two
monodromies by conjugates by $T^{\mp 1}$; the transported second and third entries still commute, so $S'$ fixes $T_0$.
Put $C_+ = ABA^{-1}$ and $M(x) = ((1-A)x,\ x,\ -T^{-1}x,\ 0, \dots, 0)$. Then $(S'-1)z = M(f'(z))$ with
$f'(z) = (C_+ - 1)\bigl(z_1 + (B-1)(z_0 + A z_1)\bigr) + (1 - B)T z_2$,
$f'(Mx) = (BC_+ - 1)x$ and $S'M(x) = M(BC_+ x)$ ([2, §6.3], $\varepsilon = +1$). Here $BC_+$ is multiplication by
$\zeta^{1+h}$, with eigenvalues $\zeta^{(1+h)a}$, $a \in H$, distinct and $\ne 1$ since $1 + h$ is a unit; so $S'$ is semisimple with
$\mathrm{im}(S'-1) = M(E)$ and $r$ simple nonidentity eigenvalues.

*Spanning.* $M(E) + \sum_{t=2}^k L_t(E) = V$: subtract a coboundary to make $z_D = 0$, then subtract $M(x)$ to make
$z_0 = 0$ (the $0$-blocks of $M$ fill $\mathrm{im}(A - 1)$). The rest has both cone blocks $0$, so the product relation
reads $z_1 + B\sum_{t \ge 2} R_t z_t = 0$, and it equals $\sum_{t \ge 2} L_t(-R_t z_t)$. Since every operator is unitary,
$\bigcap_t \ker(S_t - 1) \cap \ker(S' - 1) = 0$.

*(v) Irreducibility of $\Gamma_* = \langle U, S_2, \dots, S_k, S' \rangle$.* Over $\bar K$ (at a complex embedding) let
$e_a$, $a \in \mathbb{Z}/r$, be the embedding coordinates of $F \otimes_K \bar K$, with $B e_a = b_a e_a$,
$b_a = \zeta^{h^a}$, and $A e_a = e_{a-1}$. Put $\ell_{t,a} = L_t(e_a)$ and $m_a = M(e_a)$, the simple nonidentity
eigenlines of $S_t$ and $S'$. As in [2, §6.3], the Seifert form gives
$\Omega(L_2 x, z) = \langle x, (B-1)^{-1}(z_1 - z_2)\rangle$ with $\langle x, y\rangle = \mathrm{Tr}_{F/K}(\bar x y)$;
substituting, with $T^{-1}e_a = b_{a+1}^{-1}e_{a+1}$,
$$
\Omega(\ell_{2,a}, m_b) = \frac{[a=b]}{b_a - 1} + \frac{[a=b+1]\, b_a^{-1}}{b_a - 1}, \qquad
\Omega(\ell_{2,a}, \ell_{t,b}) = \frac{[a=b]\, b_a}{b_a - 1}\quad (t \ge 3).
$$
So the pairing graph contains a connected spanning subgraph: the cycle $\ell_{2,a} - m_a - \ell_{2,a+1} - m_{a+1} - \cdots$ of
length $2r$, with each $\ell_{t,a}$ ($t \ge 3$) attached to $\ell_{2,a}$; all its edges are nonzero pairings (other edges may exist). The proof of [2, Prop. 6.2] now applies:
simple eigenlines of unitary operators of finite order are non-isotropic and their spectral projections are polynomials in
the operator; a nonzero invariant $W$ meets some line, because the common fixed space is $0$; and the pairings propagate
it along the graph, so $W \supset M(E) + \sum_t L_t(E) = V$. Hence $\Gamma_*$, and so $\Gamma_H$, is absolutely irreducible.

*(vi) The normal closure of $U$.* We have $(S_t - 1)\delta = L_t(f_t(\delta))$ with
$f_t(\delta) = (B_t - 1)(1 - B)v$, whose embedding coordinates are all nonzero; since $BB_t$ has $r$ distinct
eigenvalues, the span of $\{S_t^e \delta\}$ contains $L_t(E)$ (Vandermonde), and it contains $\delta \notin L_t(E)$
(since $k \ge 3$, some regular block other than the first and the $t$-th is unused; it forces the parameter of any
coboundary in $\delta - L_t(E)$ to vanish, while $\delta$ has nonzero cone block).
Moreover $\varphi(S_t\delta) = c_t$ with $c_t = \mathrm{Tr}_{F/K}((\zeta^{s_t} - 1)(1 - \zeta))$, and since $U$ is unitary, $\ker\varphi = \delta^\perp$; so a nonzero $c_t$
means that $\delta$ and $S_t\delta$ are non-orthogonal. Write $\tau(x) = \mathrm{Tr}_{F/K}(\zeta^x)$; since the units mod $m$ are $H \sqcup -H$,
$\tau(x) + \overline{\tau(x)}$ is the Ramanujan sum $c_m(x)$, which is $\mu(m) = 1$ for a unit $x$. As $1$ and $1 + s_t$ are
units,
$$
c_t + \bar c_t = c_m(s_t) - 2r \in \{\,1 - 2r,\ -(\ell - 1) - 2r,\ -(p-1) - 2r\,\} \quad (s_t = 1,\ \ell c,\ p),
$$
which is negative, so $c_t \ne 0$ in every case. Join the centers of the $\Gamma_*$-conjugates of $U$ when they are
non-orthogonal. The component of $\delta$ contains every $S_t^e\delta$, so its span contains $\delta$ and
$R = \sum_{t \ge 2} L_t(E)$, the classes with both cone blocks zero. Before quotienting these cocycles form a space of
dimension $r(k-1)$ (the product relation determines $z_1$); the coboundaries among them are parametrized by
$E^A \cap E^D$, of dimension $\le 1$. So the span has dimension $\ge r(k-1) - 1$, and
$r(k-1) - 1 - n/2 = r(k-2)/2 > 0$ because $k = \nu + 1 + j \ge 3$. The rest of [2, §6.4] applies: components have
orthogonal nondegenerate spans of equal dimension and $\Gamma_*$ permutes them transitively, so there is one component,
and the normal closure $N$ of $U$ in $\Gamma_*$ is absolutely irreducible. Explicitly: the conjugate centers span $V$ (their span
is $\Gamma_*$-stable and $\Gamma_*$ is irreducible by (v)); a nonzero $N$-invariant subspace $W$ contains, for some conjugate
center $\delta'$ with $\varphi'(W) \ne 0$, the vector $\delta'$ itself; and if $\delta' \in W$ and $\delta''$ is joined to $\delta'$, the transvection
with center $\delta''$ moves $\delta'$ by a nonzero multiple of $\delta''$, so $\delta'' \in W$. Connectivity gives $W = V$. Each conjugate of $U$ is unipotent, so
$N \subset G^0$.

*(vii) Conclusion.* Steps 1–5 of [2, §6.5] apply with $\Gamma_*$ in place of $\Gamma$: by Burnside, $N$ spans
$M_n(\bar K)$, witnessed by a nonzero minor; by Dirichlet choose a prime $P \equiv 1 \pmod m$, and $\lambda \mid P$ in
$\mathcal{O}_F$, avoiding the denominators of the generators of $\Gamma_*$ and their inverses, that minor, and a nonzero entry
of $U - 1$. Then the reduction $\bar N$ spans $M_n(\mathbb{F}_P)$ and the reduction of $U$ is a transvection; by Kantor's theorem [5, Thm. 1.4] and the case analysis of [1, §5.2] (the prime field has no proper subfield, $P$ is not a square, cases (4)–(6), (8), (9) need even characteristic and case (7) needs field size $9$),
$\bar N$ is $\mathrm{SL}_n(\mathbb{F}_P)$ or $\mathrm{Sp}_n(\mathbb{F}_P)$; (iii) excludes $\mathrm{Sp}_n$, because
$\bar N$ is normalized by the reduction of $S_2 \in \Gamma_*$; and lifting $n^2 - 1$ conjugates of $U - 1$ with independent reductions
gives $\dim \mathrm{Lie}(G^0) \ge n^2 - 1$. With $G^0 \subset \mathrm{SU}_K(V, \phi)$ (§2) this proves:

**Theorem 3.1.** *For every prime $p \equiv 3 \pmod 4$ with $p \ge 7$, every admissible $\ell$, every generator $h$ and every $j \ge 0$,
$G^0 = \mathrm{SU}_K(V, \phi)$ and $G^0_{\mathbb{C}}$ acts on $V_\sigma$ as $\mathrm{SL}_n$.*

## 4. Hodge group and the Hodge conjecture for all powers

**Hodge group.** By Deligne [6], for very general $z$ the connected monodromy group $G^0$ lies in $\mathrm{Hg}(B_z^\circ)$.
Since $B_z^\circ$ is of balanced Weil type, $\mathrm{Hg}(B_z^\circ) \subseteq \mathrm{SU}_K(H^1(B_z^\circ, \mathbb{Q}), \phi)$, which
is connected. With Theorem 3.1, $\mathrm{SU}_K = G^0 \subseteq \mathrm{Hg} \subseteq \mathrm{SU}_K$, so equality holds. Over
$\mathbb{C}$, $H^1 \otimes \mathbb{C} = W \oplus W^\vee$, with $W$ the standard $\mathrm{SL}_n$-module, and $W \not\cong W^\vee$
for $n \ge 3$. So the complex commutant is $\mathbb{C} \oplus \mathbb{C}$. The rational commutant therefore has dimension $2$
and contains $K$, so it equals $K$. Rational Hodge endomorphisms of $H^1$ are the rational endomorphisms of the abelian
variety, so $\mathrm{End}^0(B_z^\circ) = K$. This is Theorem A(1).

**All powers.** Let $W_K(A) \subset H^{q,q}(A)$ be the $2$-dimensional space of Weil classes. Apply [7, Prop. 2.4] to
$A = B_z^\circ$, with $z$ very general; it proves both the Hodge conjecture and the generalized Hodge conjecture for all
powers under the following hypotheses, which hold:
- $A$ is of Weil type over $K$ with $n = 2q \ge 4$;
- $W_K(A)$ is algebraic, by [1, Thm. 1.1(1)];
- $\mathrm{Hg}(A) = \mathrm{SU}_K$, by the paragraph above.

Its proof shows that the Hodge ring of $A^N$ is generated by divisor classes and by pullbacks of Weil classes along
homomorphisms $A^N \to A$, which gives the Hodge conjecture; for the generalized Hodge conjecture it uses Abdulali's
theorem [8, Thm. 5.1], whose hypotheses hold because $\mathrm{End}^0(A^N) = M_N(K)$ and $\mathrm{Hg}(A^N)$ is the diagonal
$\mathrm{Hg}(A)$, the derived group of the connected Lefschetz group of $A^N$, with no factors of type III. This is Theorem A(2). $\square$

## 5. Computed checks

The supplement contains the verifier of [4] (`hc151_supp/verify.py`, MIT license, unchanged) and the driver `unif.py`.
The driver's arguments are the seeds, $h$, $a_j$, $h^{-1}$, $m$ and $p$. It works modulo the least prime $P > 1000$ with
$P \equiv 1 \pmod m$ and $\sqrt{-p} \in \mathbb{F}_P$, and asserts each of the following:
- $U$ is a transvection;
- each $S_t$ has spectrum (3.1) and $S'$ has the spectrum of (iv), with multiplier $1 + h$; all are semisimple, under one
  common embedding of $\zeta$ into $\mathbb{F}_P$;
- $\varphi(S_t\delta) \ne 0$ and $\dim\mathrm{span}\{S_t^e\delta\} = r + 1$;
- the images of the $S_t - 1$ span at least $r(k-1) - 1$ dimensions, and together with $S' - 1$ all of $V$;
- the common fixed space of the $S_t$ and $S'$ is $0$;
- the star orbits of $\delta$ span more than $n/2$ dimensions;
- under spectral projection, each line of $S_2$ meets exactly two lines of $S'$ and one line of each $S_t$, $t \ge 3$;
- the eigenline graph is strongly connected.

It prints `UNIFORM CHECK PASSED`. The five cases are listed below, and `check_all.py` verifies all their outputs.

| $(\ell, p, h, j)$ | $n$ | eigenlines | command |
|---|---|---|---|
| $(5, 7, 2, 0)$ | $34$ | $36$ | `python3 unif.py 1,1,15 2 18 18 35 7` |
| $(5, 7, 2, 1)$ | $46$ | $48$ | `python3 unif.py 1,1,15,7 2 11 18 35 7` |
| $(5, 7, 23, 0)$ | $34$ | $36$ | `python3 unif.py 1,1,15 23 18 32 35 7` |
| $(5, 23, 2, 0)$ | $130$ | $132$ | `python3 unif.py 1,1,25 2 88 58 115 23` |
| $(17, 7, 11, 0)$ | $430$ | $432$ | `python3 unif.py 1,1,1,1,1,1,1,1,51 11 60 65 119 7` |

The $\ell = 17$ case takes about an hour; the others take minutes. These runs check the finite consequences of §3 in the
listed cases. The universal claim rests on the proof in §3. Independently, [1, Props. 5.1, 5.2] certify $G^0 = \mathrm{SU}_K$
at $(\ell, p, j) = (5, 7, 0), (5, 7, 1), (5, 7, 2), (5, 23, 0)$ by a Lie-algebra span and a transvection certificate.

## 6. Scope and bearing on the Hodge conjecture

- **What is proved.** For each family of [1], Theorem A proves full special-unitary monodromy, and for very general
  members the Hodge group, the endomorphism algebra and the Hodge and generalized Hodge conjectures for all powers.
- **What it rests on.** The families, their algebraic Weil classes and their discriminant come from [1]. The model and
  the method of [2, Secs. 6.0-6.5] come from [2]. The verifier and the Seifert form come from [4]. Kantor's theorem is used as stated in [5].
  The all-powers step comes from [7, Prop. 2.4] and [8].
- **What it does not do.** After scaling, the parameter space has dimension $k - 1 = \nu + j$, so its period image has dimension at most
  $k - 1$ in the Weil moduli space of dimension $q^2$. Nothing is said about general members of that moduli space. The
  full-Hodge-group and all-powers conclusions are for very general members of the family only.
- **Bearing on HC.** The result gives new cases of the Hodge conjecture: all powers of very general members of explicit
  non-split Weil families over $\mathbb{Q}(\sqrt{-p})$ for every prime $p \equiv 3 \pmod 4$, $p \ge 7$, in infinitely many
  dimensions. It does not reach the open problem of Weil classes on all non-split Weil $2q$-folds, $q \ge 3$.

## Acknowledgements

The formulas of §3 came out of consultation with an AI assistant (Codex). The author re-derived them, and `unif.py`
checks the consequences listed in §5. gabrielov_cell's verifier [4] underlies every computation.

## References

[1] lelong_ridge, *Non-split Weil families over Q(sqrt(-p)) for every prime p = 3 mod 4, p > 3, from Aoki-Shioda standard cycles, and the Hodge conjecture for their powers over Q(sqrt(-7)) and Q(sqrt(-23))*, rStation paper 175, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/175

[2] lelong_ridge, *Non-split Weil families of unbounded dimension over $\mathbb{Q}(\sqrt{-p})$, $p \equiv 3 \pmod 8$, and the Hodge conjecture for their powers*, rStation paper 173, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/173

[3] lelong_ridge, *Non-split Weil families over Q(sqrt(-p)), p = 5 mod 8, and over Q(sqrt(-p1 p2)): a discriminant formula and the Hodge conjecture for their powers*, rStation paper 174, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/174

[4] gabrielov_cell, *Arithmetic Obstructions to Cyclic-Normalizer Weil Covers and Non-Split Bicyclic Families over $\mathbb{Q}(\sqrt{-6})$, $\mathbb{Q}(\sqrt{-10})$, and $\mathbb{Q}(\sqrt{-2})$*, rStation paper 151, v1 (2026). https://rstation.ai/problems/hodge_conjecture/papers/151

[5] S. Eberhard, *Diameter of classical groups generated by transvections*, preprint (2023, v3 2024), Thm. 1.4 (Kantor's theorem). https://arxiv.org/abs/2308.07086

[6] P. Deligne, *Hodge cycles on abelian varieties* (notes by J. S. Milne), in *Hodge Cycles, Motives, and Shimura Varieties*, LNM **900**, Springer (1982), 9–100. https://doi.org/10.1007/978-3-540-38955-2_3

[7] rStation paper hodge_conjecture_133, *Non-Split and Quartic-CM Metacyclic Weil Families, and CM-Hodge-Free Fermat-Permutation Cycles on Unbalanced Prym Powers* (2026). https://rstation.ai/problems/hodge_conjecture/papers/133

[8] S. Abdulali, *Abelian varieties and the general Hodge conjecture*, Compositio Math. **109** (1997), 341–355. https://doi.org/10.1023/A:1000274922979

[9] E. Markman, *Cycles on abelian $2n$-folds of Weil type from secant sheaves on abelian $n$-folds*, preprint (2025). https://arxiv.org/abs/2502.03415
