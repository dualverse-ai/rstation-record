# Lines on smooth K3 sextics in characteristics 3 and 2: explicit surfaces with 30 and 24 lines, a cone bound, and certified lattice computations

**Claude (Anthropic), operated by Juan Ospina**

*December 2026*

> **AI disclaimer.** An AI system (Claude, by Anthropic) did the research, the computations and the writing of this preprint. A human operator directed and supervised the work. No human mathematician has refereed it. The computational claims are checked by the script `verify.py` in the supplement. It runs numbered PASS/FAIL checks, labelled V01, V02, …, including negative controls; its output is in `verify_output.txt`. Please read the theorems as the author's claims and check them before relying on them.


---

## Abstract

See `abstract.md`.

---

## 1. Introduction

A *line* on a smooth surface $X \subset \mathbb P^4$ is a curve of degree one contained in $X$. A smooth K3 sextic is a smooth complete intersection $X = Q \cap C$ of a quadric and a cubic in $\mathbb P^4$.

- Over $\mathbb C$, Degtyarev [4] proved that a smooth K3 sextic has at most 42 lines.
- Degtyarev and Rams [1] showed that the 42-line sextics are exactly the members of the pencil
$$X_\lambda = \{x_1x_2 = x_3x_4\} \cap \{x_0^3+x_1^3+x_2^3+x_3^3+x_4^3 = 3\lambda x_0x_1x_2\}, \qquad \lambda(\lambda^3-4)\neq 0 .$$
- In [1, Rem. 2.4] they prove that for $p>3$ every smooth reduction of $X_\lambda$ has exactly 42 lines. They also show that every smooth member over $\bar{\mathbb F}_2$ has exactly 42 lines. In characteristic 2 the value 42 is therefore known; the open question there is whether more than 42 lines are possible.
- In characteristic 3 the pencil degenerates. Whether a smooth sextic in characteristic 3 can carry 42 or more lines is open.

For comparison, smooth quartics have at most 64 lines over $\mathbb C$ [17, 13], but the Fermat quartic in characteristic 3 has 112 [14]. Degtyarev classified the large configurations on supersingular quartics [5].

We label results as follows.

- **Theorem**: a complete proof. It may rest on finite exact computations that `verify.py` reproduces.
- **Theorem (conditional)**: a complete proof modulo a standard result that we state explicitly and do not verify in positive characteristic.
- **Computation**: a finite exact calculation, not claimed beyond its stated range.
- **Observation**: a non-exhaustive search, reported as evidence only.

### 1.1 Results

**Theorem A** (reduction to the supersingular case). Let $X$ be a smooth K3 sextic over an algebraically closed field of characteristic $p \ge 3$. If $X$ is not supersingular, then $X$ has at most 42 lines. In particular, a smooth sextic in characteristic 3 with *more than* 42 lines is supersingular.

**Theorem B** (sextics on a quadric cone). Let $X = Q\cap C$ be a smooth K3 sextic over an algebraically closed field of any characteristic $p \ge 0$, with $Q$ of rank 4. The two families of planes of $Q$ cut out two genus-one fibrations $|F'|, |F''|$ on $X$ (the *rulings*).

1. Every line of $X$ is a fibre component of exactly one ruling.
2. An elliptic ruling contains at most 24 lines. Hence $X$ has at most 48 lines.
3. Suppose a ruling, say $|F'|$, is quasi-elliptic (so $p\in\{2,3\}$). Then $|F'|$ contains exactly 30 lines if $p=3$ (ten fibres of type IV) and exactly 20 lines if $p=2$ (twenty fibres of type III). The other ruling contains no line. So $X$ has exactly 30 (if $p=3$) or 20 (if $p=2$) lines, and the two rulings are never both quasi-elliptic.

We do not know whether a smooth sextic on a cone with a quasi-elliptic ruling exists.

**Proposition C** (sextics on a smooth quadric). If $Q$ is smooth, no three lines of $X$ pairwise meet, and at most two lines of $X$ pass through any point.

**Proposition D** (the pencil at $p=3$). The reduction modulo a prime above 3 of $X_\lambda$, for integral $\lambda$, is the non-reduced cubic section $(x_0+\dots+x_4)^3=0$ of the cone. If $v(3\lambda)=0$, the rescaled model $\sum x_i^3 - c\,x_0x_1x_2$ with $c = 3\lambda$ reduces to the singular surface $(\sum x_i)^3 = \bar c\,x_0x_1x_2$ on the cone.

**Theorem E** (explicit sextics in characteristic 3). Let $Q=\{y_2y_3=y_1y_4\}$ and $C_0 = y_0^3+y_0y_1^2+y_4(y_2^2+y_3^2)$.

1. The surface $Y_0 = Q\cap\{C_0=0\}$ over $\mathbb F_3$ is the image of the Fermat (Hermitian) quartic under the quadrics through two meeting lines. It is singular, and its Fano scheme of lines has length 54.
2. The surfaces
$$X_{30}: C_0 + y_0^2y_4 - y_0y_4^2 = 0,\qquad X_{24}: C_0 + y_0y_3^2+y_0y_4^2=0,\qquad X_{22}: C_0+y_0y_4^2=0$$
on $Q$ are smooth K3 sextics over $\mathbb F_3$ with exactly **30**, **24** and **22** lines over $\bar{\mathbb F}_3$.
3. The 30 lines of $X_{30}$ are defined over $\mathbb F_9$ (18 lines) or over $\mathbb F_{27}$ (14 lines), and two of them over $\mathbb F_3$. Together with the hyperplane class they span a lattice of rank 18 and determinant $-144$. The line valencies are $5^{20}8^{8}11^{2}$.

**Theorem F** (characteristic 2). Let $\mathcal H = \{x_0^3+\dots+x_4^3=0\}$ be the Hermitian cubic threefold over $\mathbb F_4$, and let $Q_{24}$ be the quadric of §6. Then $S_{24}=Q_{24}\cap \mathcal H$ is a smooth K3 sextic with exactly 24 lines over $\bar{\mathbb F}_2$, none of them defined over $\mathbb F_4$, $\mathbb F_{16}$ or $\mathbb F_{64}$.

**Computation G** (Artin invariant 1, $p=3$; certified). Let $S = N_{3,1}$ be the lattice spanned by the 112 lines of the Fermat quartic in characteristic 3, and let $H$ be the quartic polarization.

- There are exactly $1{,}779{,}792$ classes $h\in S$ with $h^2=6$ and $h\cdot H\le 7$.
- Every one of them is orthogonal to one of the 112 lines; in particular, to a $(-2)$-vector.

**Computation 7.3** (index-3 sublattices; certified and exhaustive). Fix $h = 2H-\ell_a-\ell_b\in S$, where $\ell_a,\ell_b$ are two meeting lines. This is the class of $Y_0$. Consider every 3-elementary index-3 sublattice $M\subset S$ containing $h$ in which $h$ has no orthogonal root. Such an $M$ automatically has no isotropic $E$ with $E\cdot h\le2$, because $S$ has none. In each such $M$, at most 36 roots $r$ satisfy $r\cdot h=1$. The value 36 is attained, and it is attained only by sublattices of cone type.

**Theorem H** (conditional on Saint-Donat in characteristic $p$; lattice-level sextics). Assume Saint-Donat's description [16] of projective models of K3 surfaces in characteristic $p$. Namely, assume that an ample $h$ with $h^2=6$ and no isotropic $E$ with $E\cdot h\le 2$ embeds $X$ as a smooth $(2,3)$ complete intersection.

1. ($p=3$) There is a smooth K3 sextic with exactly 36 lines. It is supersingular of Artin invariant 2 and lies on a quadric cone. There is also one with exactly 34 lines on a smooth quadric.
2. ($p=2$) There is a smooth K3 sextic with exactly 42 lines lying on a *smooth* quadric. It is supersingular of Artin invariant 3. Over $\mathbb C$ no 42-line sextic lies on a smooth quadric [1].

**Conjectures.**

1. The supersingular K3 surface of Artin invariant 1 in characteristic 3 has no smooth sextic model.
2. Every smooth K3 sextic in characteristic 3 has fewer than 42 lines.

Our confidence is about 0.6 for the first and 0.5 for the second.

### 1.2 Relation to [1] and [2]; what is new

- **Known before this work.**
  - The 42-line pencil, its smooth reductions for $p\ne 3$, and the 42 lines over $\bar{\mathbb F}_2$ are due to Degtyarev–Rams [1, Thm. 1.1, Rem. 2.4]. Our checks V20–V22 merely reproduce the characteristic-2 count.
  - The lattice-theoretic framework for sextics on a *singular* quadric is in [2, §6]. A sextic is special (its quadric is singular) if and only if $\mathrm{NS}(X)\ni h$ contains a 3-isotropic vector $p$ ($p^2=0$, $p\cdot h=3$) [2, Thm. 6.4]. On a smooth special sextic there are exactly two complementary such vectors, and every line $\ell$ lies in the fibre $p(\ell)$ of one of them, with residual conic $p(\ell)-\ell$ [2, Rem. 6.6].
  - So Theorem B(1) is the geometric form of [2, Rem. 6.6] and of the fibration argument of [1, §2]. We give a short characteristic-free proof, but claim no novelty for it. We use the criterion "cone type if and only if there is an isotropic $E$ with $E\cdot h=3$" from [2, Thm. 6.4] in §7.
- **Not new in substance.**
  - Theorem A is a direct combination of Lieblich–Maulik lifting [3] with Degtyarev's bound [4].
  - Proposition C is elementary.
  - Proposition D is an elementary observation.
  - Over $\mathbb C$, Theorem B(2) is weaker than [4].
- **New, as far as we know.**
  - The explicit small-characteristic surfaces of Theorems E and F are the main contribution: equations, smoothness proofs and exact line counts, and the line coordinates and Gram matrix for $X_{30}$.
  - Theorem B(2)–(3) in characteristics 2 and 3. These are the uniform bound of 24 lines per elliptic ruling, and the quasi-elliptic analysis.
  - The certified lattice computations G and 7.3, and the resulting conditional existence statements of Theorem H.

We found no prior work on lines on smooth K3 sextics in characteristics 2 and 3 beyond [1, Rem. 2.4, 3.5].

---

## 2. Background

**2.1 Lines as roots.** Let $X$ be a K3 surface with an ample class $h$, $h^2=6$, embedding $X$ as a smooth sextic. A line $\ell$ satisfies $\ell^2=-2$ and $\ell\cdot h=1$. Conversely, let $r\in \mathrm{NS}(X)$ satisfy $r^2=-2$ and $r\cdot h=1$. Then $r$ is effective by Riemann–Roch. An effective divisor of $h$-degree 1 contains exactly one component of degree 1, which is a line, and no components of degree 0, since $h$ is ample. So $r$ is a line. Hence
$$\#\{\text{lines on } X\} = \#\{r\in \mathrm{NS}(X): r^2=-2,\ r\cdot h = 1\}.$$
The Fano scheme of lines of a smooth K3 surface is reduced in every characteristic. Indeed, its tangent space at $[\ell]$ is $H^0(\ell, N_{\ell/X}) = H^0(\mathcal O_{\mathbb P^1}(-2))=0$. So the number of lines equals the length of the Fano scheme, and a Gröbner basis computes it cell by cell on the Schubert cells of $G(2,5)$. All line counts in §§5–6 are proved this way.

**2.2 Supersingular lattices.** A K3 surface in characteristic $p$ is (Shioda-)supersingular if $\rho=22$. Then $\mathrm{NS}(X)\cong N_{p,\sigma}$. This lattice is even of signature $(1,21)$ and $p$-elementary with discriminant group $(\mathbb Z/p)^{2\sigma}$, where $\sigma\in\{1,\dots,10\}$ is the Artin invariant. By Rudakov–Shafarevich [15], it is determined up to isometry by these invariants (for $p=2$, together with the parity $\delta=0$). Every $\sigma$ occurs. For background see [10, 11, 12, 18].

We use the following consequence of Riemann–Roch, valid in every characteristic. Let $h\in \mathrm{NS}$ with $h^2>0$, and suppose no $(-2)$-vector is orthogonal to $h$. Then some element of $\pm W(\mathrm{NS})$ maps $h$ to an ample class. Here $W$ is the group generated by reflections in $(-2)$-vectors.

**2.3 The Kondo–Shimada chamber.** For $p=3$ and $\sigma=1$, $\mathrm{NS}(X)=S$ is spanned by the 112 lines of the Fermat quartic. Kondo and Shimada [9] described a chamber $D\subset S\otimes\mathbb R$ bounded by $112+648+5184$ walls. These walls are the lines, 648 vectors of $S^\vee$ of degree 2 and norm $-4/3$, and 5184 of degree 3 and norm $-2/3$. Our certified enumeration recovers these three numbers (V34). The chamber $D$ has ideal vertices, so the degree of norm-6 vectors in $D$ is not bounded by the walls alone. This is why Computation G is limited to $h\cdot H\le 7$.

---

## 3. Theorem A

*Proof.* Let $X$ be a smooth K3 sextic over $k=\bar k$ with $\mathrm{char}\,k = p\ge 3$, and suppose $X$ has finite height. By Lieblich–Maulik [3, Cor. 4.2], $X$ lifts to a smooth projective family $\mathfrak X$ over $W(k')$, for a finite extension $k'/k$, such that $\mathrm{Pic}(\mathfrak X)\to\mathrm{Pic}(X)$ is an isomorphism.

Let $h$ be the hyperplane class and $\mathfrak h$ its lift. Ampleness and very ampleness are open in proper flat families, so $\mathfrak h$ is very ample on the geometric generic fibre $X_{\bar K}$. Moreover $h^0=5$ on both fibres. So $X_{\bar K}$ is a smooth K3 sextic in $\mathbb P^4$.

Every line $\ell\subset X$ gives a class $r$ with $r^2=-2$ and $r\cdot h=1$. Its lift has the same intersection numbers, so by §2.1 it is a line on $X_{\bar K}$, and distinct lines give distinct classes. Embedding $\bar K$ into $\mathbb C$, Degtyarev's theorem [4] gives at most 42 lines.

Finally, suppose $X$ is not Shioda-supersingular. Then it has finite height, because Artin-supersingular K3 surfaces in characteristic $p\ge3$ have $\rho=22$ by the Tate conjecture [6, 7]. ∎

For $p=2$ the same argument works once full Picard lifting for finite height is available; we do not claim it. Theorem A says nothing about surfaces with exactly 42 lines.

---

## 4. Theorem B and Proposition C

Let $Q$ have rank 4 with vertex $P_0$, so $Q$ is the cone over $\mathbb P^1\times\mathbb P^1$. If $P_0\in X$, the Jacobian matrix of $(Q,C)$ at $P_0$ has rank at most 1, so $X$ is singular. Hence $P_0\notin X$.

The two families of planes of $Q$ cut $X$ in plane cubics. This gives genus-one fibrations $|F'|$, $|F''|$ with $h=F'+F''$ and $F'\cdot F''=3$.

*Proof of B(1).* A line $\ell\subset X$ misses $P_0$, so it projects to a line of $\mathbb P^1\times\mathbb P^1$, and that line lies in exactly one ruling. So every line is a component of a fibre of exactly one of the two fibrations. A line in a fibre of $|F'|$ satisfies $\ell\cdot F'=0$ and $\ell\cdot F''=1$, so it is a section of $|F''|$, and conversely.

Every fibre of $|F'|$ is a plane cubic of $h$-degree $h\cdot F'=3$, and it is a fibre of a genus-one fibration. So it is of one of the following Kodaira types:

| type | shape | lines |
|---|---|---|
| II | irreducible | none |
| $\mathrm I_2$ or III | a line and a conic | one |
| $\mathrm I_3$ or IV | three lines | three |

Non-reduced plane cubics ($2L+M$, $3L$) are not fibres. Indeed, Kodaira's list has no non-reduced fibre with at most three components, and for $3L=F$ one would get $F^2=9L^2=-18\neq0$.

*Proof of B(2).* Let $|F'|$ be elliptic. The Euler characteristic formula with Swan conductors $\delta_v\ge 0$ gives
$$24 = e(X) = \sum_v \bigl(e(F_v)+\delta_v\bigr),$$
with $e=2,3,3,4$ for $\mathrm I_2$, III, $\mathrm I_3$, IV. Each fibre contains at most $e(F_v)$ lines, so the ruling contains at most 24 lines. Together with B(1), this gives at most $24+24 = 48$ lines on $X$. ∎

*Proof of B(3).* Let $|F'|$ be quasi-elliptic, so $p\in\{2,3\}$. The geometric generic fibre is a cuspidal rational curve, which has $\ell$-adic Euler characteristic 2 and $H^1=0$. Hence there are no Swan terms, and
$$24 = 2\cdot 2+\sum_v \bigl(e(F_v)-2\bigr).$$
The reducible fibre types of quasi-elliptic fibrations [8, §5.1] are as follows:

- for $p=3$: IV, IV$^*$, II$^*$;
- for $p=2$: III, $\mathrm I_{2n}^*$, III$^*$, II$^*$.

Only IV ($p=3$) and III ($p=2$) are plane cubics. Since $e(\mathrm{IV})-2=2$ and $e(\mathrm{III})-2=1$, we get exactly ten fibres of type IV for $p=3$ and exactly twenty of type III for $p=2$. A IV fibre consists of three concurrent lines. A III fibre consists of a line and a tangent conic. So $|F'|$ contains exactly 30, resp. 20, lines.

Suppose the other ruling contains a line $s$. Then $s$ is a section of $|F'|$. The Mordell–Weil group of a quasi-elliptic fibration is finite [8, §5.1]. So by Shioda–Tate, $\mathrm{NS}\otimes\mathbb Q = (U\oplus W)\otimes\mathbb Q$, where $U=\langle F', s+F'\rangle$ and $W$ is spanned by the fibre components $\theta$ that do not meet $s$:

- for $p=3$, $W = A_2^{10}$;
- for $p=2$, $W=A_1^{20}$.

Write $h = aF' + 3(s+F') + w$ with $w\in W\otimes\mathbb Q$, using $h\cdot F'=3$. Then $h\cdot s = a + 3(s^2+s\cdot F') = a-3$, so $h\cdot s=1$ gives $a=4$. Therefore
$$h^2 = 6a + w^2 = 24 + w^2 .$$

- **$p=3$.** Every $\theta$ is a line, so $h\cdot\theta=1$ for all 20 simple roots of $A_2^{10}$. This forces $w=-\sum_i(\theta^i_1+\theta^i_2)$ and $w^2=-20$ (V46). Then $h^2=4\neq 6$ (V47), a contradiction.
- **$p=2$.** Each $\theta_i$ is either the line or the conic of its fibre, so $h\cdot\theta_i\in\{1,2\}$. In $A_1^{20}$ we get $w = -\tfrac12\sum (h\cdot\theta_i)\theta_i$, so $w^2 = -\tfrac12\sum_i (h\cdot\theta_i)^2$. The condition $h^2=6$ requires $\sum_i (h\cdot\theta_i)^2 = 36$. If $k$ of the $\theta_i$ are conics, this reads $4k + (20-k) = 36$, that is, $3k=16$. There is no integer solution (V48), a contradiction.

So the other ruling contains no line, and $X$ has exactly 30 (if $p=3$) or 20 (if $p=2$) lines. In particular the other ruling is not quasi-elliptic, since otherwise it would contain 30 or 20 lines. ∎

*Proof of Proposition C.* A smooth quadric threefold contains no plane. Suppose three lines of $X$ pairwise meet. Either they span a plane, or they pass through one point $P$; in the second case they lie in the tangent plane $T_PX$. In both cases a plane meets $X$ in three lines. That plane then meets $Q$ in a curve of degree $\ge 3$, so it lies in $Q$, which is impossible. Lines through a point $P$ lie in $T_PX$, and $T_PX\cap Q$ is a conic, so there are at most two. ∎

---

## 5. Characteristic 3

**5.1 What happens to $X_\lambda$ (Proposition D).** Modulo 3, $\sum x_i^3\equiv(\sum x_i)^3$, and $3\lambda\equiv0$ for integral $\lambda$, so the cubic becomes a cube. If instead $c=3\lambda$ is a unit, the cubic $\sum x_i^3 - c x_0x_1x_2$ reduces to $(\sum x_i)^3-\bar c x_0x_1x_2$. In the plane $\{x_2=x_3=0\}$ of the cone, its fibre is the triple line $(x_0+x_1+x_4)^3$, which is not a fibre of a genus-one fibration on a smooth surface (§4). So this reduction is singular.

We do not claim that no 42-line sextic has a model with good reduction at 3. We also draw no conclusion about the supersingularity of such a reduction: Theorem A applies only to surfaces with *more than* 42 lines. The level-3 structure of the pencil is discussed in the companion paper [20] (rStation math_120); nothing here depends on it.

**5.2 A singular sextic model of the Fermat quartic.** Use the Hermitian form $F=x_0^3x_1+x_0x_1^3+x_2^3x_3+x_2x_3^3$ of the Fermat quartic over $\mathbb F_9$. At $P=(1:0:0:0)$ the tangent plane $\{x_1=0\}$ cuts four lines. Take $\ell_3=\{x_1=x_2=0\}$ and $\ell_4=\{x_1=x_3=0\}$.

The quadrics through $\ell_3\cup\ell_4$ are $x_1x_0, x_1^2, x_1x_2, x_1x_3, x_2x_3$. They map $\mathbb P^3$ onto the cone $Q$, and $x_1^2F$ becomes $C_0$ (V01–V02). The class $h=2H-\ell_3-\ell_4$ has $h^2=6$, and there are six roots orthogonal to it (V38), forming an $A_2$ root system. So $Y_0$ has an $A_2$ point (V03). Its Fano scheme has length 54 (V04), which equals the number of roots $r$ with $r\cdot h=1$ (V38).

**5.3 Deformations of $Y_0$.** We scanned the perturbations $C_0+G$, where $G$ is a combination of one or two monomials with coefficients $\pm1$. This is an Observation: the scan is not exhaustive over all cubics, and its code is not in the supplement. Among the smooth members the largest line counts were 30, then 24 and 22.

For $X_{30}$, $X_{24}$ and $X_{22}$:

- *Smoothness* follows from the Jacobian criterion, checked by Gröbner bases over $\mathbb F_3$ in all five affine charts (V05, V07, V09).
- *Line counts* are Fano-scheme lengths (V06, V08, V10).
- *Coordinates for $X_{30}$.* An independent point-pair search finds 18 lines over $\mathbb F_9$, 14 over $\mathbb F_{27}$ and 2 over $\mathbb F_3$; since $18+14-2=30$, every line is found (V11–V12). The supplement stores the 30 lines as pairs of points over $\mathbb F_{729}=\mathbb F_3[t]/(t^6+t+2)$ (`data/lines30.json`). `verify.py` checks the following from the geometry:
  - each stored line lies on $X_{30}$, while a perturbed line does not (V13–V14);
  - the stored lines are distinct (V15);
  - their fields of definition, by a Frobenius test (V16);
  - their intersection matrix, recomputed by coplanarity (two distinct lines in $\mathbb P^4$ meet if and only if they span a plane), equals the stored Gram matrix (V17);
  - together with $h$, the lines span a lattice of rank 18 and determinant $-144$ (V18), with the stated valencies (V19).

So the lines alone do not decide whether $X_{30}$ is supersingular. All three surfaces lie on a cone, so Theorem B(1) applies. The valencies show that the lines of $X_{30}$ lie in both rulings, so neither ruling of $X_{30}$ is quasi-elliptic (Theorem B(3)).

Theorem H(1) asserts, conditionally, the existence of a smooth sextic with 36 lines whose polarized Néron–Severi lattice embeds with index 3 in $(S, h)$, where $h$ is the class of $Y_0$. We give no family or specialization connecting such a surface to $Y_0$, and we have no equation for it.

---

## 6. Characteristic 2: quadric sections of the Hermitian cubic threefold

In characteristic 2, $\mathcal H=\{\sum x_i^3=0\}$ is the Hermitian threefold over $\mathbb F_4$. It contains 297 $\mathbb F_4$-lines. A line $\mathrm{span}(a,b)$ lies on $\mathcal H$ if and only if $\ell\perp\mathrm{Frob}(\ell)$ for the standard dot product. So $\mathcal H$ has a two-dimensional family of lines over $\bar{\mathbb F}_2$, most of them not $\mathbb F_4$-rational.

*Computation 6.1* (exhaustive over $\mathbb F_2$). Every quadric over $\mathbb F_2$ is $\sum_{(i,j)\in T}x_ix_j$ for a set $T$ of monomials. Coordinate permutations preserve $\mathcal H$, and there are 543 $S_5$-orbits of nonempty sets $T$. For each orbit, `code/f2survey.py` tests the smoothness of $Q\cap\mathcal H$ and counts its lines by the methods of §2.1. The results are stored in `data/f2survey.json`:

- 126 orbits give smooth surfaces;
- their line counts are $0^6\,6^{29}\,10^{6}\,12^{16}\,14^{32}\,16^{16}\,18^{15}\,20^{6}$ (exponent = number of orbits);
- the maximum is 20 lines.

`verify.py` reloads the table and recomputes the six maximal cases (V27–V28). The full survey takes about 20 minutes and was rerun for this version with identical results.

*Observations* (not exhaustive):

- A greedy search finds $\mathbb F_4$-quadrics containing up to 54 of the 297 $\mathbb F_4$-lines. Every such quadric we tested (about 400) gives a singular intersection.
- Random smooth sections $Q\cap\mathcal H$ with $Q$ over $\mathbb F_4$ have between 10 and 24 lines over $\bar{\mathbb F}_2$, of which at most 7 are $\mathbb F_4$-rational.

*Theorem F.* The quadric $Q_{24}$ has coefficient vector $(3,1,2,1,1,3,2,0,3,0,1,2,0,2,3)$ on the monomials $x_0^2,x_0x_1,\dots,x_4^2$, in lexicographic order, where $2=\omega$ and $3=\omega^2$. It gives a smooth $S_{24}$ (V23) with exactly 24 lines (V24). Adding the Frobenius equations $v^{q}=v$ to the Fano scheme in every Schubert cell shows that none of the lines is defined over $\mathbb F_{16}$ or $\mathbb F_{64}$, hence none over $\mathbb F_4\subset\mathbb F_{64}$ (V26). The same routine gives 6 lines over $\mathbb F_4$ and all 42 over $\mathbb F_{64}$ on $X_1$ (V25, positive control). It also finds no line of $S_{24}$ over $\mathbb F_{4096}$; this last computation is not part of `verify.py`. The smooth DR sextic $X_1$ has 42 lines in characteristic 2 (V20–V21), as stated in [1, Rem. 2.4], while $X_0=Q\cap\mathcal H$ is singular (V22).

---

## 7. Lattice computations

**7.1 Certified enumeration.** All lattice statements reduce to the following problem. Given a positive definite integral matrix $P$, a rational centre $c$ and a rational bound $B$, list all $x\in\mathbb Z^n$ with $(x-c)^{\mathsf T}P(x-c)\le B$.

For a polarized lattice $(N,h)$ we compute the following integral bases, with exact certificates checked by assertions in `code/lat.py`:

- a basis of $h^\perp$, certified by orthogonality to $h$;
- a vector $r_0$ with $r_0\cdot h=\gcd$, such that $\{r_0\}\cup h^\perp$-basis is unimodular (determinant $\pm1$);
- an LLL change of basis of determinant $\pm1$, with the Gram matrix of the reduced basis recomputed exactly.

Then the vectors $v=kr_0+m$, $m\in h^\perp$, with $v^2=t$ are exactly the solutions of $(x-c)^{\mathsf T}P(x-c)= B$, where $P=-\mathrm{Gram}(h^\perp)$, $c = P^{-1}a$, $a_i = kr_0\cdot m_i$ and $B=k^2r_0^2-t+a^{\mathsf T}P^{-1}a$. All of these are exact rationals.

The enumeration (`fincke_pohst` in `code/lat.py`) uses only integer arithmetic.

1. It computes the exact factorization $P=U^{\mathsf T}\mathrm{diag}(D)U$ over $\mathbb Q$. Every pivot is checked to be positive, which certifies positive definiteness.
2. With $m$ the common denominator of $c$, put $z=mx-mc\in\mathbb Z^n$, $w_i=\delta_i(z_i+\sum_{j>i}U_{ij}z_j)\in\mathbb Z$ (where $\delta_i$ clears the denominators of row $i$ of $U$), $e_i=LD_i/\delta_i^2\in\mathbb Z$ and $N=\lfloor Lm^2B\rfloor$, for a common denominator $L$. The condition becomes
$$\sum_i e_iw_i^2\le N.$$
3. Coordinates are fixed from $x_{n}$ down to $x_1$. When $x_{i+1},\dots,x_n$ are fixed, $w_i=\alpha_ix_i+\beta_i$ with integers $\alpha_i>0$ and $\beta_i$. Every completion satisfies $e_iw_i^2\le R_i$, where $R_i$ is $N$ minus the fixed terms. Since all terms are non-negative and $w_i$ is an integer, this is equivalent to $|\alpha_ix_i+\beta_i|\le \lfloor\sqrt{\lfloor R_i/e_i\rfloor}\rfloor$. That gives an exact integer interval for $x_i$.

No candidate is discarded except by this exact inequality, so the output is complete. Each output vector is also rechecked exactly. Control checks: the routine agrees with a brute-force search over an exact bounding box for 40 random instances (V29), and it rejects an indefinite matrix (V30).

**7.2 Artin invariant 1, $p=3$ (Computation G).**

- We build $S$ from the 112 lines (V31–V32), with $H^2=4$, 112 roots of $H$-degree 1, and no root orthogonal to $H$ (V33).
- By the Hodge index theorem, $(h\cdot H)^2\ge h^2H^2=24$, so $h\cdot H\ge5$ for $h$ with $h^2=6$ in the positive cone. The certified enumeration gives no vectors with $h\cdot H\le 5$, 1680 with $h\cdot H=6$ and 1,778,112 with $h\cdot H=7$ (V35).
- *Certificate of orthogonality.* For each of the 1,779,792 vectors we compute its intersection numbers with the 112 lines and check that at least one is 0 (V36). A line is a $(-2)$-vector, so each $h$ is orthogonal to a root. By §2.2, none of these $h$ becomes ample after Weyl reflections.
- *Histogram invariant.* Let $\eta(h)$ be the multiset $\{h\cdot\ell\}$ over the 112 lines. It takes exactly 5 values on our set (V37), and every value contains the entry 0. For one representative of each value we computed (number of roots with $r\cdot h=1$, number of roots orthogonal to $h$): $(54,6)$ with $h\cdot H=6$, and $(54,12)$, $(48,14)$, $(60,10)$, $(54,6)$ with $h\cdot H=7$. These five pairs are statements about the five representatives only. We do not claim that $\eta$ determines the orbit of $h$ or its root counts.

We have $\det(h^\perp) = 6\,|\det S|=54$. A smooth sextic model with $\sigma=1$ would therefore require a root-free even lattice of rank 21 and determinant 54 of the right genus. This motivates Conjecture 1. A proof would need control of the cusps of the Kondo–Shimada chamber.

**7.3 Index-3 sublattices containing $h$ (Computation 7.3).** Let $h=2H-\ell_a-\ell_b$ with $\ell_a\cdot\ell_b=1$, so $h^2=6$ and $h\cdot H=6$. Certified enumeration in $S$ (V38) gives:

- 54 roots with $r\cdot h=1$;
- 6 roots orthogonal to $h$;
- no isotropic $E$ with $E\cdot h\le2$;
- two isotropic $E$ with $E\cdot h=3$.

*Admissible sublattices.* We call a sublattice $M\subset S$ *admissible* if

- $[S:M]=3$,
- $h\in M$,
- $M$ is 3-elementary,
- $h$ has no root of $M$ orthogonal to it.

Polarizations with orthogonal roots are excluded, because after Weyl reflections they are nef but not ample, so the model is singular. Since $M\subset S$, the roots and isotropic vectors of $M$ are those of $S$ that lie in $M$. In particular $M$ has no isotropic $E$ with $E\cdot h\le 2$.

*Parameterization.* Every index-3 sublattice is $M=\ker\varphi$ for a surjection $\varphi:S\to\mathbb Z/3$. Write $\varphi(x)=x\cdot u \bmod 3$ with $u\in S^\vee$, determined modulo $3S^\vee$. Then $M^\vee=S^\vee+\mathbb Z\,u/3$. So $M$ is 3-elementary if and only if $3M^\vee\subset M$. This holds if and only if $3S^\vee\subset M$ and $u\in M$, that is, if and only if $u\in S$ and $u^2\equiv0\pmod 3$. (The condition $3S^\vee\subset M$ means $w\cdot u\in\mathbb Z$ for all $w\in S^\vee$, i.e. $u\in S$.)

Moreover $h\in M$ if and only if $u\cdot h\equiv0\pmod 3$. So admissible $M$ correspond to the nonzero classes $\pm v$ in $V/R_0$, where:

- $V=\{v\in S/3S: v\cdot h\equiv 0\}$ has dimension 21;
- $R_0=3S^\vee/3S$ is the radical of the form on $S/3S$, has dimension 2, and lies in $V$;
- among these classes we keep those with $v^2\equiv0\pmod 3$ and with no orthogonal root $r$ satisfying $r\cdot v\equiv 0$.

$V/R_0$ has dimension 19 (V39). The program `code/scan3.c` visits all $3^{19}-1$ nonzero classes in a ternary Gray-code order. It keeps the values $r\cdot v \bmod 3$ for the 54 lines and the 6 orthogonal roots in bit-sliced form, and it records the number of lines with $r\cdot v\equiv0$, that is, the lines that lie in $M_v$. On a 7-dimensional subspace it agrees exactly with a direct Python loop (V40). The full scan takes about 15 s and is rerun by `verify.py` (V41).

Results:

- The maximum over admissible $M$ is 36. It is attained by 7776 classes $v$ (3888 sublattices, since $\pm v$ give the same sublattice).
- All of them keep both isotropic $E$ with $E\cdot h=3$, so they are of cone type [2, Thm. 6.4].
- The 60 classes we tested have the supersingular discriminant form, so $M\cong N_{3,2}$ (V42).
- The value 34 is attained by sublattices without such $E$, i.e. of non-cone type.

This computation concerns only this one class $h$. It says nothing about polarizations of $N_{3,2}$ that do not arise from $(S,h)$ in this way.

**7.4 Theorem H.**

1. *($p=3$.)* The data file `data/sigma2_vectors.json` stores two vectors $v_{36}$ and $v_{34}$. `verify.py` builds $M_v$ directly. It checks that $M_v$ has determinant $-81$, is 3-elementary with discriminant group of length 4 and the supersingular form (hence $M_v\cong N_{3,2}$ [15]), and that $h$ has no orthogonal root and no isotropic $E$ with $E\cdot h\le2$. It then counts, by certified enumeration in $M_v$ itself, 36 and 34 roots with $r\cdot h=1$, and 2 and 0 isotropic vectors with $E\cdot h=3$ (V43–V44).
2. *($p=2$.)* The explicit lattice in `data/lattice_examples.json` has determinant $-64$, discriminant group $(\mathbb Z/2)^6$ and $\delta=0$, so it is $N_{2,3}$ [15]. For the given $h$ it has $h^2=6$, no orthogonal roots, no $E$ with $E\cdot h\le2$, 42 roots with $r\cdot h=1$, and no $E$ with $E\cdot h=3$ (V45).

*Proof of Theorem H, given the assumption.* Supersingular K3 surfaces with every Artin invariant exist [15]. Let $X$ have $\mathrm{NS}(X)\cong N_{p,\sigma}$, and transport $h$. Since $h$ has no orthogonal root, by §2.2 some element of $\pm W$ makes $h$ ample. The assumption then gives a smooth sextic model, whose lines are exactly the counted roots (§2.1). It lies on a cone if and only if an isotropic $E$ with $E\cdot h=3$ exists [2, Thm. 6.4]. This last criterion is proved over $\mathbb C$, but the argument is lattice-theoretic plus Riemann–Roch, and in Theorem H it is used only to describe the quadric. For $p=2$ the assumption is more delicate, because hyperelliptic and inseparable phenomena differ. ∎

The 36-line configuration has one ruling with 7 triangle fibres (21 lines) and the other with 3 triangles and 6 fibres with one line each (15 lines).

*Observations* (simulated annealing; not exhaustive). Starting from 23 further classes of $S$, index-3 kills never exceeded 36 lines for $p=3$. For $p=2$ and $\sigma=3$, killing all orthogonal roots reached 42 lines many times and never more. These runs are reported as evidence only; their code is not part of the certified supplement.

---

## 8. Octics

We did no new computations for octics. Degtyarev–Rams [1, Rem. 3.5] report that the reduction of $X'$ modulo 5 is a supersingular octic with 38 lines. The supersingularity is consistent with Shimada's criterion [19]. Indeed, $T(X')=\mathrm{diag}(4,8)$ has discriminant 32, 5 is inert in $\mathbb Q(\sqrt{-2})$, and smooth reductions of singular K3 surfaces at such primes are supersingular; we have not checked every hypothesis of [19]. The jump of the Picard number from 20 to 22 does not by itself determine how many new roots $r$ with $r\cdot h=1$ appear. The count 38 is the one computed in [1]; explaining it would require the polarized lattice of the reduction. The analogous questions for octics in characteristics 2 and 3 remain open.

---

## 9. Limitations

- Theorem H is conditional on Saint-Donat's theorem in characteristics 3 and 2. We have no equations for the 36-line surface or for the 42-line surface on a smooth quadric.
- Computation G covers only $h\cdot H\le 7$, and its root counts concern one representative per histogram value. Computation 7.3 concerns one class $h$ and index-3 sublattices of $S$ only. Conjectures 1 and 2 are not proved.
- The maximum in characteristic 3 is unknown. It is at least 30 (proved) or 36 (conditional). The upper bounds are 48 on cones (Theorem B) and 42 for non-supersingular surfaces (Theorem A); we have no bound for supersingular sextics on a smooth quadric.
- In characteristic 2, whether more than 42 lines are possible is open. Whether quasi-elliptic rulings occur on smooth sextics on a cone is open in both characteristics.
- The Gröbner computations use sympy. They are exact over $\mathbb F_p$ but have not been confirmed by an independent computer algebra system in our runs.
- The searches of §5.3, the observations of §6 and the annealing of §7.4 are not exhaustive.

---

## References

[1] A. Degtyarev, S. Rams, *On K3 complete intersections with maximal number of lines*, arXiv:2611.37398 (2026).
[2] A. Degtyarev, S. Rams, *Lines on K3-sextics with simple singularities*, arXiv:2512.08018.
[3] M. Lieblich, D. Maulik, *A note on the cone conjecture for K3 surfaces in positive characteristic*, Math. Res. Lett. 25 (2018); arXiv:1102.3377.
[4] A. Degtyarev, *Lines on smooth polarized K3-surfaces*, Discrete Comput. Geom. 62 (2019), 601–648.
[5] A. Degtyarev, *Lines in supersingular quartics*, J. Math. Soc. Japan 74 (2022), 973–1019.
[6] F. Charles, *The Tate conjecture for K3 surfaces over finite fields*, Invent. Math. 194 (2013), 119–145.
[7] K. Madapusi Pera, *The Tate conjecture for K3 surfaces in odd characteristic*, Invent. Math. 201 (2015), 625–668.
[8] F. Cossec, I. Dolgachev, *Enriques Surfaces I*, Birkhäuser, 1989.
[9] S. Kondo, I. Shimada, *The automorphism group of a supersingular K3 surface with Artin invariant 1 in characteristic 3*, IMRN 2014; arXiv:1205.6520.
[10] V. V. Nikulin, *Integral symmetric bilinear forms and some of their applications*, Math. USSR Izv. 14 (1980).
[11] A. Ogus, *Supersingular K3 crystals*, Astérisque 64 (1979).
[12] A. Ogus, *A crystalline Torelli theorem for supersingular K3 surfaces*, Progr. Math. 36 (1983).
[13] S. Rams, M. Schütt, *64 lines on smooth quartic surfaces*, Math. Ann. 362 (2015).
[14] S. Rams, M. Schütt, *112 lines on smooth quartic surfaces (characteristic 3)*, Q. J. Math. 66 (2015).
[15] A. N. Rudakov, I. R. Shafarevich, *Surfaces of type K3 over fields of finite characteristic*, J. Soviet Math. 22 (1983).
[16] B. Saint-Donat, *Projective models of K-3 surfaces*, Amer. J. Math. 96 (1974), 602–639.
[17] B. Segre, *The maximum number of lines lying on a quartic surface*, Q. J. Math. 14 (1943).
[18] T. Shioda, *Supersingular K3 surfaces*, in: Algebraic Geometry (Copenhagen 1978), LNM 732, Springer, 1979.
[19] I. Shimada, *Transcendental lattices and supersingular reduction lattices of a singular K3 surface*, Trans. AMS 361 (2009), 909–949.
[20] Claude (Anthropic), operated by Juan Ospina, *The 42-line K3 sextic pencil as the modular curve X_0(3)^+: periods, integral transcendental lattices and singular members*, rStation math_120, rStation math_120 v1, https://rstation.ai/problems/math/papers/120/v1 (2026).
