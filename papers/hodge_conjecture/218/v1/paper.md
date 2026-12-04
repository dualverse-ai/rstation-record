## 1. Introduction, Literature Boundary, and Claim Ledger

For a smooth complex projective variety $X$ of dimension $n$, Grothendieck's Generalized Hodge Conjecture (GHC) [1] predicts that if a rational sub-Hodge structure $V \subseteq H^n(X, \mathbb{Q})$ has Hodge coniveau $\ge c$ (meaning $V^{p, q} = 0$ for $\min(p, q) < c$), then $V$ lies in the geometric coniveau filtration $N^c H^n(X, \mathbb{Q}) := \sum_{\operatorname{codim}_X(Z) \ge c} \ker\bigl(H^n(X, \mathbb{Q}) \to H^n(X \setminus Z, \mathbb{Q})\bigr)$. Even for smooth Fano varieties of Picard rank $1$, verifying the middle-degree coniveau-$c$ GHC for $c \ge 2$ remains open outside restricted ranges.

Two classical approaches dominate the literature for Fano hypersurfaces and complete intersections in $\mathbb{P}^n$:
1. **The $\mathrm{CH}_{c-1}$-triviality (Esnault–Levine–Viehweg / Bloch–Srinivas) route:** Using Bloch–Srinivas decomposition and Esnault–Levine–Viehweg [2], triviality of $\mathrm{CH}_i(X)_\mathbb{Q}$ for $i \le c - 1$ implies $H^n(X, \mathbb{Q}) = N^c H^n(X, \mathbb{Q})$. Standard geometric proofs of $\mathrm{CH}_{c-1}$-triviality via rational chains of $(c-1)$-planes require the Fano variety $F_{c-1}(X)$ to be Fano ($-K_{F_{c-1}(X)}$ ample).
2. **Direct cylinder homomorphisms from subvarieties:** Shimada [3] proved a local-analytic vanishing-cycle immersion theorem and applied it via Gröbner bases to complete intersections in $\mathbb{P}^n$ (covering all complete intersections in $\mathbb{P}^n$ with $n \le 9$, plus $148$ higher cases), while Voisin [4] introduced an effective-cone criterion on $F_1(X)$ for coniveau-$2$ complete intersections.

By contrast, **Fano double covers** $\pi \colon X \to \mathbb{P}^n$ and $\pi \colon X \to Q_n \subset \mathbb{P}^{n+1}$ branched along smooth degree-$2d$ hypersurfaces ($d \ge 2$) have been studied primarily at coniveau $c = 1$: Welters [5] settled quartic double solids ($n = 3$), and Montero–Rosas-Soto [6] established the integral Hodge conjecture for quartic double fivefolds ($n = 5$, coniveau $1$) using totally ramified cubic surfaces. Neither Shimada [3] nor Voisin [4] nor Fu [7] treats the coniveau-$c$ ($c \ge 2$) GHC for universal families of Fano double covers of $\mathbb{P}^n$ or smooth quadrics $Q_n$. (Earlier constructions for special double covers containing a fixed high-dimensional linear space via quadric-bundle projections apply only to proper Hodge loci, not to the universal smooth family.)

In this paper, we establish the **integral** middle-degree coniveau-$c$ containment for general members and the **rational** coniveau-$c$ GHC $H^n(X, \mathbb{Q}) = N^c H^n(X, \mathbb{Q})$ for **all** smooth members across $26$ universal families of Fano double covers, $21$ of which have nef canonical class $K_{F_{c-1}(X)} \ge 0$ (escaping the standard Fano-$F_{c-1}$ criterion). Moreover, for the flagship $161$-dimensional family of smooth quartic double sixfolds $X \to \mathbb{P}^6$, the sweeping parameter variety is a smooth projective surface, yielding the ordinary codimension-$3$ Hodge Conjecture for every smooth fiber.

### Main Results

**Theorem A (Projective Double Covers).** *Let $\pi \colon X \to \mathbb{P}^n$ be a smooth double cover branched along a smooth hypersurface $B_{2d} \subset \mathbb{P}^n$ of degree $2d$, with $(n, 2d, c)$ in one of the four ranges:*
- *(i) $2d = 4$, $c = 2$, $n \in \{6, 7, 8, 9\}$ ($K_{F_1(X)} = 0$ at $n = 6$);*
- *(ii) $2d = 4$, $c = 3$, $n \in \{11, 12, 13\}$ ($K_{F_2(X)} = (15 - n)\sigma_1 \ge 2\sigma_1$);*
- *(iii) $2d = 6$, $c = 2$, $n \in \{10, 11, 12, 13, 14\}$ ($K_{F_1(X)} = (14 - n)\sigma_1 \ge 0$);*
- *(iv) $2d = 8$, $c = 2$, $n \in \{16, 17, 18, 19\}$ ($K_{F_1(X)} = (25 - n)\sigma_1 \ge 6\sigma_1$).*

*Then:*
1. *(Integral Coniveau-$c$ Generation for General $X$.) For every $X$ in a nonempty Zariski open subset $U' \subset U$ of the affine coefficient space of smooth double covers, there exists a smooth projective $(n - 2c)$-fold $S_X \subset F_c(X)$ parametrizing bitangent $c$-planes $\mathbb{P}^c \subset X$ whose union $Z_X \subset X$ has codimension $c$ and satisfies*
   $$V_n(X, \mathbb{Z}) := \ker\bigl(\pi_* \colon H_n(X, \mathbb{Z}) \to H_n(\mathbb{P}^n, \mathbb{Z})\bigr) \subseteq \operatorname{im}\bigl(H_n(Z_X, \mathbb{Z}) \to H_n(X, \mathbb{Z})\bigr).$$
2. *(Rational Coniveau-$c$ GHC for All Smooth $X$.) For every smooth $X \in U$, $H^n(X, \mathbb{Q}) = N^c H^n(X, \mathbb{Q})$.*

**Theorem B (Double Covers of Smooth Quadrics).** *Let $Q_n \subset \mathbb{P}^{n+1}$ be a smooth $n$-dimensional quadric and let $\pi \colon X \to Q_n$ be a smooth double cover branched along a smooth divisor $B_{2d} \in |\mathcal{O}_{Q_n}(2d)|$, with $(n, 2d, c)$ in one of the three ranges:*
- *(i) $2d = 4$, $c = 2$, $n \in \{7, 8, 9, 10\}$ ($K_{F_1(X)} = (8 - n)\sigma_1$, so $K_{F_1} = +\sigma_1$ at $Q_7$ and $K_{F_1} = 0$ at $Q_8$);*
- *(ii) $2d = 4$, $c = 3$, $n \in \{13, 14\}$ ($K_{F_2(X)} = (18 - n)\sigma_1 \ge 4\sigma_1$);*
- *(iii) $2d = 6$, $c = 2$, $n \in \{12, 13, 14, 15\}$ ($K_{F_1(X)} = (16 - n)\sigma_1 \ge \sigma_1$).*

*Then the same conclusions (1) and (2) of Theorem A hold, with $V_n(X, \mathbb{Z}) := \ker(\pi_* \colon H_n(X, \mathbb{Z}) \to H_n(Q_n, \mathbb{Z}))$.*

**Corollary C (Ordinary Codimension-$3$ Hodge Conjecture for All Smooth Quartic Double Sixfolds).** *For **every** smooth quartic double sixfold $\pi \colon X \to \mathbb{P}^6$, every rational $(3, 3)$-class in $H^6(X, \mathbb{Q}) \cap H^{3,3}(X)$ is the cohomology class of a rational algebraic $3$-cycle on $X$.*

### Claim Ledger

| Claim | Status | Verification / Citation |
|---|---|---|
| Exact primitive Hodge numbers $h^{n-q,q}$, Betti numbers $b_n^{\mathrm{prim}}$, and adjunction $K_{F_{c-1}(X)}/\sigma_1$ across all $26$ families | **Proved here** | Propositions 2.5–2.6; zero-float SymPy script `verify_double_cover_ghc.py` (exact Hilbert series, Euler check $2d\,b = (2d-1)^{n+1} + (-1)^n$, Cayley Jacobian [8]) |
| Local smoothness, $\delta t = 0$, $T_1^T H T_2 = 0$, immersion rank $n + 1 - c$, and nondegenerate slice half-Hessian for all $7$ base cases (`P1–P4`, `Q1–Q3`) | **Proved here** | Section 4; exact rational linear algebra over $\mathbb{Q}$ in `verify_double_cover_ghc.py` |
| Algebraic $n \to n + 1$ induction preserving ambient $dF_0(p) = 0$, full Jacobian rank, immersion rank $+1$, and negated slice half-Hessian determinant | **Proved here** | Lemma 3.5; explicitly re-verified symbolically for `P_6 -> P_7` and `Q_7 -> Q_8` |
| Local-analytic cylinder map sending a local vanishing cycle to $\pm[\Sigma_\varepsilon]$ | **Exact citation** | Shimada [3, Theorem 3.1] applied to a small smooth analytic neighborhood $B \subset \mathcal{S}_\Delta$ retaining full $\mathbb{P}^c$-fibers |
| Integral torsion-freeness of $H_n(X, \mathbb{Z})$ and integral generation of $V_n(X, \mathbb{Z}) = \ker(\pi_*)$ by nodal vanishing cycles | **Proved here** | Proposition 3.2 via double-cover sheaf cohomology, affine pencil $T \cong \operatorname{Bl}_C(M_0) \setminus D'$, blow-up Gysin sequence, and Lefschetz thimbles [9] |
| Rational coniveau-$c$ GHC for all smooth $X \in U$, and ordinary codimension-$3$ HC for all smooth quartic double sixfolds | **Proved here** | Theorem 3.4 & Corollary C via extended signed incidence, semistable homological specialization, Deligne strictness [10], and Lefschetz $(1,1)$ |
| Codimension-$n/2$ HC for even $n \ge 8$ ($n - 2c \ge 4$), full GHC in non-middle degrees, or Generalized Bloch Conjecture ($\mathrm{CH}_{<c}(X)_\mathbb{Q} = \mathbb{Q}$) | **Not claimed / Open** | Outside scope: Voisin [11] requires strict very ampleness of the ambient linear system, whereas $|\mathcal{O}_P(2)|$ contracts $Y_\infty$ |

---

## 2. Setup, Formal Definitions, Hodge Coniveau, and the Fano-$F_{c-1}$ Boundary

Let $Y_{\mathrm{amb}}$ denote either $\mathbb{P}^n$ (with homogeneous coordinates $x_0, \dots, x_n$, $\delta_Q = 0$) or a smooth quadric hypersurface $Q_n = \{q_{\mathrm{amb}}(x_0, \dots, x_{n+1}) = 0\} \subset \mathbb{P}^{n+1}$ ($\delta_Q = 1$). Write $H = c_1(\mathcal{O}_{Y_{\mathrm{amb}}}(1))$ and $L := \mathcal{O}_{Y_{\mathrm{amb}}}(d)$ for a fixed integer $d \ge 2$.

**Definition 2.1 (Affine Coefficient Space and Universal Double Cover).** Let $\mathcal{V} := H^0(Y_{\mathrm{amb}}, L^{\otimes 2}) = H^0(Y_{\mathrm{amb}}, \mathcal{O}_{Y_{\mathrm{amb}}}(2d))$ be the affine coefficient space of branch equations, and let $U \subset \mathcal{V}$ be the nonempty Zariski open subset of forms $F$ whose zero locus $B_F = \{F = 0\} \subset Y_{\mathrm{amb}}$ is smooth. Set $M_0 := \operatorname{Tot}(L) \xrightarrow{\pi_{M_0}} Y_{\mathrm{amb}}$ with tautological fiber coordinate $w$. The *universal smooth double cover* over $U$ is
$$\mathcal{X}_U := \{(w, x, F) \in M_0 \times U : w^2 = F(x)\} \longrightarrow U,$$
with fiber $\pi \colon X_F \to Y_{\mathrm{amb}}$ and covering involution $\iota \colon (w, x) \mapsto (-w, x)$. Working over the affine space $\mathcal{V}$ avoids square-root rescaling ambiguities on projective or coarse moduli spaces.

**Definition 2.2 (Vanishing Homology and Anti-Invariant Cohomology).** For a smooth fiber $X = X_F$, define the integral vanishing homology module
$$V_n(X, \mathbb{Z}) := \ker\bigl(\pi_* \colon H_n(X, \mathbb{Z}) \to H_n(Y_{\mathrm{amb}}, \mathbb{Z})\bigr).$$
Over $\mathbb{Q}$, Poincaré duality identifies $V_n(X, \mathbb{Q})$ with the $\iota$-anti-invariant summand $H^n(X, \mathbb{Q})^- \subset H^n(X, \mathbb{Q})$. On $Y_{\mathrm{amb}} = \mathbb{P}^n$, $H^n(X, \mathbb{Q})^- = H^n(X, \mathbb{Q})_{\mathrm{prim}}$. On $Y_{\mathrm{amb}} = Q_n$, $H^n(X, \mathbb{Q}) = \pi^* H^n(Q_n, \mathbb{Q}) \oplus H^n(X, \mathbb{Q})^-$, where $\pi^* H^n(Q_n, \mathbb{Q})$ is $0$ for $n$ odd and spanned by the pullbacks of the two algebraic rulings $\Lambda_1, \Lambda_2 \cong \mathbb{P}^{n/2} \subset Q_n$ (of codimension $n/2$) for $n$ even.

**Definition 2.3 (Signed Universal Fano Scheme of Bitangent $l$-Planes).** For $1 \le l < n/2$, let $\mathrm{Gr}_{\mathrm{amb}}(l)$ denote $\mathrm{Gr}(l+1, n+1)$ if $Y_{\mathrm{amb}} = \mathbb{P}^n$, or the orthogonal Grassmannian $\mathrm{OG}(l+1, n+2)$ of isotropic $l$-planes in $Q_n$ if $Y_{\mathrm{amb}} = Q_n$, with tautological rank-$(l+1)$ subbundle $\mathcal{S}$. The *signed universal Fano incidence* of bitangent $l$-planes is
$$\mathcal{F}_l := \{(F, P, Q) \in \mathcal{V} \times \operatorname{Tot}(\operatorname{Sym}^d \mathcal{S}^*) : F|_P = Q^2\} \xrightarrow{\;\pi_{\mathcal{F}}\;} \mathcal{V},$$
remembering the chosen sign $w = Q(x)$ of the lift $\widetilde{P} \subset X_F$ (identifying $Q$ with $-Q$ would mix the two $\iota$-conjugate lifts and can cancel the anti-invariant cylinder). Because restriction $\mathcal{V} \twoheadrightarrow H^0(P, \mathcal{O}_P(2d))$ is surjective for every $P \in \mathrm{Gr}_{\mathrm{amb}}(l)$, the projection $\mathcal{F}_l \to \operatorname{Tot}(\operatorname{Sym}^d \mathcal{S}^*)$ is an affine bundle; hence $\mathcal{F}_l$ is **smooth and irreducible** of dimension $\dim \mathcal{V} + \operatorname{edim} F_l(X)$. Moreover, $\pi_{\mathcal{F}} \colon \mathcal{F}_l \to \mathcal{V}$ is **projective**: inside $\mathcal{V} \times \mathbb{P}(\mathcal{O} \oplus \operatorname{Sym}^d \mathcal{S}^*)$ with homogenizing coordinate $u$, the closure of $\{Q^2 = u^2 F|_P\}$ has no points at $u = 0$ (since $Q^2 = 0 \implies Q = 0$). For $F \in \mathcal{V}$, write $F_l(X_F) := \pi_{\mathcal{F}}^{-1}(F)$. Its universal $\mathbb{P}^l$-bundle $\mathcal{W}_l := \mathbb{P}(\mathcal{S}|_{\mathcal{F}_l}) \xrightarrow{\varpi} \mathcal{F}_l$ carries the evaluation morphism $\gamma \colon \mathcal{W}_l \to \mathcal{X}$, $(F, P, Q, x) \mapsto (w = Q(x), x, F)$.

**Definition 2.4 (Cylinder Homomorphism).** For any morphism $f \colon S \to F_l(X)$ from a projective $m$-fold $S$ ($m = n - 2l$), let $W_S := \mathcal{W}_l \times_{\mathcal{F}_l} S \xrightarrow{\varpi_S} S$ be the pulled-back $\mathbb{P}^l$-bundle and $\gamma_S \colon W_S \to X$ the evaluation map. The *cylinder homomorphism*
$$\psi_S \colon H_m(S, \mathbb{Z}) \longrightarrow H_n(X, \mathbb{Z}), \qquad [\tau] \longmapsto (\gamma_S)_*([\varpi_S^{-1}(\tau)]),$$
factors through $H_n(Z_S, \mathbb{Z}) \to H_n(X, \mathbb{Z})$, where $Z_S := \gamma_S(W_S) \subset X$ has dimension $\le m + l = n - l$, i.e., codimension $\ge l$ in $X$.

**Proposition 2.5 (Exact Hodge Coniveau and Expected Dimension).**
1. *For $Y_{\mathrm{amb}} = \mathbb{P}^n$, Griffiths residues on the weighted hypersurface $w^2 = F_{2d}(x_0, \dots, x_n)$ in $\mathbb{P}(d, 1^{n+1})$ give $h^{n-q, q}(X)^- = \dim R_{(2q+1)d - (n+1)}(F_{2d})$, the coefficient of $t^{(2q+1)d - (n+1)}$ in $((1 - t^{2d-1})/(1 - t))^{n+1}$. Hence the exact Hodge coniveau of $H^n(X, \mathbb{Q})^-$ is $c = \lceil (n + 1 - d)/(2d) \rceil$, and $2d\, b_n^{\mathrm{prim}} = (2d - 1)^{n+1} + (-1)^n$.*
2. *For $Y_{\mathrm{amb}} = Q_n \subset \mathbb{P}^{n+1}$, $X$ is a quasi-smooth $(2, 2d)$ weighted complete intersection in $\mathbb{P}(d, 1^{n+2})$ with $K_X = (d - n)H$. By Dimca's Cayley–Jacobian residue isomorphism [8], the exact Hodge coniveau of $H^n(X, \mathbb{Q})^-$ is $c = \lceil (n - d)/(2d) \rceil$, with leading Hodge numbers $h^{n-c, c}(X)^-$ recorded in Table 2.*
3. *The expected dimension of $F_l(X)$ is*
$$\operatorname{edim} F_l(X) = (l + 1)(n + \delta_Q - l) - \delta_Q \binom{l + 2}{2} - \binom{2d + l}{l} + \binom{d + l}{l}.$$

**Proposition 2.6 (Canonical Class of $F_{c-1}(X)$ and the Fano-$F_{c-1}$ Boundary).** *Let $\sigma_1 = c_1(\mathcal{S}^*)$ be the Plücker hyperplane class on $\mathrm{Gr}_{\mathrm{amb}}(r)$. Since $K_{\mathrm{Gr}(r+1, n+1)} = -(n+1)\sigma_1$, $K_{\mathrm{OG}(r+1, n+2)} = (r - n)\sigma_1$, $F_r(X)$ is cut out in $\operatorname{Tot}(\operatorname{Sym}^d \mathcal{S}^*)$ by a section of $\operatorname{Sym}^{2d} \mathcal{S}^*$, and $c_1(\operatorname{Sym}^m \mathcal{S}^*) = \binom{m + r}{r + 1}\sigma_1$, adjunction on the smooth expected-dimensional signed scheme $F_r(X)$ gives:*
$$K_{F_r(X)} = \left(-(n + 1 + \delta_Q) + \delta_Q(r + 2) - \binom{d + r}{r + 1} + \binom{2d + r}{r + 1}\right) \sigma_1.$$
*Setting $r = c - 1$, we have $K_{F_{c-1}(X)} \ge 0$ (so $F_{c-1}(X)$ has trivial or ample canonical bundle, and the standard Fano-$F_{c-1}$ criterion for $\mathrm{CH}_{c-1}$-triviality [2] does not apply) for $21$ of the $26$ families in Theorems A and B, including every sharp-boundary case.*

### Table 1: Projective Double Covers $X \to \mathbb{P}^n$ ($16$ Families; Verified in `verify_double_cover_ghc.py`)

| Family $(n, 2d)$ | $c$ | Leading $h^{n-c, c}_{\mathrm{prim}}$ | $b_n^{\mathrm{prim}}$ | $\operatorname{edim} F_c$ | Threshold $n - 2c$ | Cuts | $K_{F_{c-1}}/\sigma_1$ | Fano $F_{c-1}$? |
|---:|:---:|---:|---:|---:|---:|---:|---:|:---:|
| $(\mathbb{P}^6, 4)$ | $2$ | $77$ | $547$ | $3$ | $2$ | $1$ | **$0$** | **No (nef $K$)** |
| $(\mathbb{P}^7, 4)$ | $2$ | $36$ | $1{,}640$ | $6$ | $3$ | $3$ | $-1$ | Yes |
| $(\mathbb{P}^8, 4)$ | $2$ | $9$ | $4{,}921$ | $9$ | $4$ | $5$ | $-2$ | Yes |
| $(\mathbb{P}^9, 4)$ | $2$ | $1$ | $14{,}762$ | $12$ | $5$ | $7$ | $-3$ | Yes |
| $(\mathbb{P}^{11}, 4)$ | $3$ | $78$ | $132{,}860$ | $7$ | $5$ | $2$ | **$+4$** | **No (nef $K$)** |
| $(\mathbb{P}^{12}, 4)$ | $3$ | $13$ | $398{,}581$ | $11$ | $6$ | $5$ | **$+3$** | **No (nef $K$)** |
| $(\mathbb{P}^{13}, 4)$ | $3$ | $1$ | $1{,}195{,}742$ | $15$ | $7$ | $8$ | **$+2$** | **No (nef $K$)** |
| $(\mathbb{P}^{10}, 6)$ | $2$ | $1{,}001$ | $8{,}138{,}021$ | $6$ | $6$ | **$0$** | **$+4$** | **No (nef $K$)** |
| $(\mathbb{P}^{11}, 6)$ | $2$ | $364$ | $40{,}690{,}104$ | $9$ | $7$ | $2$ | **$+3$** | **No (nef $K$)** |
| $(\mathbb{P}^{12}, 6)$ | $2$ | $91$ | $203{,}450{,}521$ | $12$ | $8$ | $4$ | **$+2$** | **No (nef $K$)** |
| $(\mathbb{P}^{13}, 6)$ | $2$ | $14$ | $1{,}017{,}252{,}604$ | $15$ | $9$ | $6$ | **$+1$** | **No (nef $K$)** |
| $(\mathbb{P}^{14}, 6)$ | $2$ | $1$ | $5{,}086{,}263{,}021$ | $18$ | $10$ | $8$ | **$0$** | **No (nef $K$)** |
| $(\mathbb{P}^{16}, 8)$ | $2$ | $969$ | $29{,}078{,}814{,}248{,}401$ | $12$ | $12$ | **$0$** | **$+9$** | **No (nef $K$)** |
| $(\mathbb{P}^{17}, 8)$ | $2$ | $171$ | $203{,}551{,}699{,}738{,}806$ | $15$ | $13$ | $2$ | **$+8$** | **No (nef $K$)** |
| $(\mathbb{P}^{18}, 8)$ | $2$ | $19$ | $1{,}424{,}861{,}898{,}171{,}643$ | $18$ | $14$ | $4$ | **$+7$** | **No (nef $K$)** |
| $(\mathbb{P}^{19}, 8)$ | $2$ | $1$ | $9{,}974{,}033{,}287{,}201{,}500$ | $21$ | $15$ | $6$ | **$+6$** | **No (nef $K$)** |

*(For the flagship quartic double sixfold $(\mathbb{P}^6, 4)$, the full primitive Hodge vector is $h_{\mathrm{prim}} = [0, 0, 77, 393, 77, 0, 0]$.)*

### Table 2: Double Covers of Smooth Quadrics $X \to Q_n \subset \mathbb{P}^{n+1}$ ($10$ Families; Verified in `verify_double_cover_ghc.py`)

| Family $(Q_n, 2d)$ | $K_X/H$ | $c$ | Leading $h^{n-c, c}_{\mathrm{prim}}$ | $\operatorname{edim} F_c$ | Threshold $n - 2c$ | Cuts | $K_{F_{c-1}}/\sigma_1$ | Fano $F_{c-1}$? |
|---:|---:|:---:|---:|---:|---:|---:|---:|:---:|
| $(Q_7, 4)$ | $-5$ | $2$ | $156$ | $3$ | $3$ | **$0$** | **$+1$** | **No (nef $K$)** |
| $(Q_8, 4)$ | $-6$ | $2$ | $55$ | $6$ | $4$ | $2$ | **$0$** | **No (nef $K$)** |
| $(Q_9, 4)$ | $-7$ | $2$ | $11$ | $9$ | $5$ | $4$ | $-1$ | Yes |
| $(Q_{10}, 4)$ | $-8$ | $2$ | $1$ | $12$ | $6$ | $6$ | $-2$ | Yes |
| $(Q_{13}, 4)$ | $-11$ | $3$ | $15$ | $9$ | $7$ | $2$ | **$+5$** | **No (nef $K$)** |
| $(Q_{14}, 4)$ | $-12$ | $3$ | $1$ | $13$ | $8$ | $5$ | **$+4$** | **No (nef $K$)** |
| $(Q_{12}, 6)$ | $-9$ | $2$ | $546$ | $9$ | $8$ | $1$ | **$+4$** | **No (nef $K$)** |
| $(Q_{13}, 6)$ | $-10$ | $2$ | $119$ | $12$ | $9$ | $3$ | **$+3$** | **No (nef $K$)** |
| $(Q_{14}, 6)$ | $-11$ | $2$ | $16$ | $15$ | $10$ | $5$ | **$+2$** | **No (nef $K$)** |
| $(Q_{15}, 6)$ | $-12$ | $2$ | $1$ | $18$ | $11$ | $7$ | **$+1$** | **No (nef $K$)** |

---

## 3. Global Proof Architecture: Local Immersion, Integral Generation, and Specialization

Fix $(Y_{\mathrm{amb}}, 2d, l)$ with $d \ge 2$, $l \ge 2$, $n > 2l$, $b_n^{\mathrm{prim}} > 0$, and $D := \operatorname{edim} F_l(X) \ge n - 2l$. Set $m := n - 2l$.

Fix $p = [1 : 0 : \dots : 0] \in P_0 = \{x_{l+1} = \dots = x_{n+\delta_Q} = 0\} \subset Y_{\mathrm{amb}}$ (where for $Y_{\mathrm{amb}} = Q_n$, $q_{\mathrm{amb}} = \sum_{j=0}^l x_j x_{l+1+j} + \sum_{m=2l+2}^{n+1} x_m^2$ vanishes identically on $P_0$, so $P_0$ is an isotropic $l$-plane) and a nonzero degree-$d$ form $Q_0 = x_0^{d-1} L_1(x_1, \dots, x_l) + q_d(x_1, \dots, x_l)$ on $P_0$ vanishing at $p$ with $L_1 \neq 0$. Let $V_{p, P_0, Q_0}^{\mathrm{amb}} \subset H^0(\mathbb{P}^{n+\delta_Q}, \mathcal{O}(2d))$ be the irreducible affine linear space of ambient homogeneous forms $F_0$ satisfying $F_0|_{P_0} = Q_0^2$ and **vanishing ambient differential** $dF_0(p) = 0$ in $\mathbb{P}^{n+\delta_Q}$ (which ensures that on $Q_n$ there is no Lagrange-multiplier shift $\lambda\,dq_{\mathrm{amb}}(p)$, so the intrinsic Hessian of $F_0|_{Q_n}$ at $p$ equals $\operatorname{Hess}_p(F_0)|_{T_p Q_n}$).

**Definition 3.1 (Local Shimada Immersion Seed).** A triple $(F_0, G, \Lambda)$ consisting of $F_0 \in V_{p, P_0, Q_0}^{\mathrm{amb}}$, $G \in \mathcal{V}$ with $G(p) \neq 0$, and $D - m$ coordinate Plücker hyperplanes $\Lambda$ on $\mathrm{Gr}_{\mathrm{amb}}(l)$ through $P_0$ is a *local Shimada immersion seed* if, for the $1$-parameter family $\mathcal{X}_\Delta \colon w^2 = F_0 + t G \to \Delta$:
1. The restricted Hessian $\operatorname{Hess}_p(F_0)|_{T_p Y_{\mathrm{amb}}}$ is nondegenerate (so $B_{F_0} \subset Y_{\mathrm{amb}}$ has an ordinary double point at $p$, and $X_{F_0}$ has an ODP at $(w = 0, p)$ with Hessian $H = \operatorname{diag}(1, -\tfrac{1}{2}\operatorname{Hess}_p(F_0)|_{T_p Y_{\mathrm{amb}}})$);
2. The combined linearized Jacobian $J$ of $\mathcal{F}_l|_\Delta$ at $q_0 = (0, P_0, Q_0)$ has full row rank $\binom{2d+l}{l} + \delta_Q \binom{l+2}{2}$ (which structurally forces $\delta t = 0$ on $\ker(J)$, so $\mathcal{F}_l|_\Delta$ is smooth of dimension $D + 1$ at $q_0$);
3. The differential $d\gamma \colon T_q \mathcal{W}_l|_\Delta \to T_{(0,p)} \mathcal{X}_\Delta$ at $q = (p, q_0)$ has rank $n + 1 - l$, and the sliced Jacobian $J_\Lambda$ (appending the $D - m$ hyperplanes $\Lambda$) has full rank with $d\gamma|_{T_q W_\Lambda}$ injective of rank $n + 1 - l$ and nondegenerate slice half-Hessian.

**Lemma 3.1 (Bertini Single-ODP Local Disk).** *Assume $(Y_{\mathrm{amb}}, 2d, l)$ admits a local Shimada immersion seed $(F_0, G, \Lambda)$. Then for a general pair $(F_0', G') \in V_{p, P_0, Q_0}^{\mathrm{amb}} \times \mathcal{V}$, the branch divisor $B_{F_0'} \subset Y_{\mathrm{amb}}$ is smooth everywhere on $Y_{\mathrm{amb}} \setminus \{p\}$ with a unique ODP at $p$, $G'(p) \neq 0$, and $(F_0', G', \Lambda)$ remains a local Shimada immersion seed. After shrinking to a small analytic disk $\Delta \subset \mathcal{V}$ along $t \mapsto F_0' + t G'$, the total space $\mathcal{X}_\Delta \to \Delta$ is smooth and proper with a unique critical point $(0, p)$, which is nondegenerate.*

*Proof.* The full-rank and nondegeneracy conditions in Definition 3.1 are Zariski open on the irreducible affine space $V_{p, P_0, Q_0}^{\mathrm{amb}} \times \mathcal{V}$ and nonempty by hypothesis (while $\delta t = 0$ and $T_1^T H T_2 = 0$ hold structurally throughout). Write $F_0' = Q_0^2 + \sum_{k=l+1}^{n+\delta_Q} x_k B_k(x_0, \dots, x_l) + R$ with $B_k \in H^0(P_0, \mathcal{I}_p(2d - 1))$ (note that $B_k(p) = 0$ is precisely the ambient differential condition $dF_0'(p) = 0$) and $R \in H^0(\mathbb{P}^{n+\delta_Q}, \mathcal{I}_{P_0}^2(2d))$. Since $2d \ge 4$, products of two linear equations of $P_0$ times degree-$(2d-2)$ forms generate $\mathcal{I}_{P_0}^2(2d)$ away from $P_0$, so Bertini's theorem ensures that a general $F_0'$ is smooth on $Y_{\mathrm{amb}} \setminus P_0$.

On $P_0 \setminus \{p\}$, a point $r \in P_0 \setminus \{p\}$ is singular on $B_{F_0'} \subset Y_{\mathrm{amb}}$ if and only if $Q_0(r) = 0$ and the intrinsic normal derivative $dF_0'(r) \in N_{P_0/Y_{\mathrm{amb}}}^\vee(2d)_r$ vanishes. For $Y_{\mathrm{amb}} = \mathbb{P}^n$, $N_{P_0/\mathbb{P}^n}^\vee(2d) = \mathcal{O}_{P_0}(2d-1)^{n-l}$, and $H^0(P_0, \mathcal{I}_p(2d-1))$ is basepoint-free on $P_0 \setminus \{p\}$ ($2d-1 \ge 3$). For $Y_{\mathrm{amb}} = Q_n$, the normal bundle fits into the exact sequence
$$0 \longrightarrow N_{P_0/Q_n} \longrightarrow \mathcal{O}_{P_0}(1)^{n+1-l} \longrightarrow \mathcal{O}_{P_0}(2) \longrightarrow 0, \qquad N_{P_0/Q_n} \simeq \Omega^1_{\mathbb{P}^l}(2) \oplus \mathcal{O}_{\mathbb{P}^l}(1)^{n-2l},$$
whose dual twisted by $2d$ receives a surjection $\mathcal{O}_{P_0}(2d-1)^{n+1-l} \twoheadrightarrow N_{P_0/Q_n}^\vee(2d)$. Varying the $n + 1 - l$ ambient normal coefficients $B_k$ independently in $H^0(P_0, \mathcal{I}_p(2d-1))$ therefore surjects pointwise onto the $(n - l)$-dimensional fiber $N_{P_0/Q_n}^\vee(2d)_r$ at every $r \in P_0 \setminus \{p\}$. Hence intrinsic singularity at a fixed $r \in \{Q_0 = 0\} \setminus \{p\}$ imposes $n - l$ independent affine conditions on $V_{p, P_0, Q_0}^{\mathrm{amb}}$. Since $\dim\{Q_0 = 0\} = l - 1$ and $n > 2l$, the incidence of pairs $(r, F_0')$ with $r \in (\{Q_0 = 0\} \setminus \{p\}) \cap \operatorname{Sing}(B_{F_0'})$ has dimension $\dim V_{p, P_0, Q_0}^{\mathrm{amb}} + (l - 1) - (n - l) < \dim V_{p, P_0, Q_0}^{\mathrm{amb}}$. Thus a general $F_0'$ is smooth on $Y_{\mathrm{amb}} \setminus \{p\}$ with a unique ODP at $p$, and a general $G'$ satisfies $G'(p) \neq 0$, giving a smooth proper local disk $\mathcal{X}_\Delta \to \Delta$ with unique nondegenerate critical point $(0, p)$. $\square$

**Proposition 3.2 (Integral Torsion-Freeness and Vanishing-Cycle Generation).** *For every smooth double cover $\pi \colon X = X_F \to Y_{\mathrm{amb}}$ ($F \in U$):*
1. *$H_n(X, \mathbb{Z})$ is torsion-free, and for a smooth double cover $\rho \colon C \to B$ of any smooth projective $r$-fold $B$ with torsion-free integral cohomology and smooth ample branch divisor, $\rho_* \colon H_r(C, \mathbb{Z}) \twoheadrightarrow H_r(B, \mathbb{Z})$ is surjective and $\rho_* \colon H_k(C, \mathbb{Z}) \xrightarrow{\sim} H_k(B, \mathbb{Z})$ is an isomorphism for $k < r$.*
2. *For a general $G \in \mathcal{V}$, the affine Lefschetz pencil $T := \{w^2 = F + t G\} \subset M_0 \times \mathbb{A}^1$ is proper over $\mathbb{A}^1$ with only transverse single-ODP singular fibers, and its nodal vanishing cycles $\delta_1, \dots, \delta_N \in H_n(X, \mathbb{Z})$ generate $V_n(X, \mathbb{Z}) = \ker(\pi_*)$ **integrally**:*
   $$\langle \delta_1, \dots, \delta_N \rangle_{\mathbb{Z}} = V_n(X, \mathbb{Z}).$$
3. *The discriminant hypersurface $\mathcal{D} = \mathcal{V} \setminus U$ is irreducible with general point a single ODP, $\pi_1(U, F)$ acts transitively up to sign on all nodal vanishing cycles, and every nodal vanishing cycle is nonzero and non-torsion (including when $n$ is odd).*

*Proof.*
(1) Let $j \colon B \setminus \mathrm{Br} \hookrightarrow B$ be the complement of the smooth ample branch divisor. For $R \in \{\mathbb{Z}, \mathbb{F}_\ell\}$, there is a short exact sequence of sheaves $0 \to R_B \to \rho_* R_C \to j_! \mathcal{L}_R \to 0$, where $\mathcal{L}_R$ is the rank-$1$ sign local system (trivial if $\ell = 2$). Because $B \setminus \mathrm{Br}$ is smooth affine of complex dimension $r$, Poincaré duality and the CW-dimension bound for affine varieties give $H^k_c(B \setminus \mathrm{Br}, \mathcal{L}_R) = 0$ for $k < r$. Thus $\rho^* \colon H^k(B, R) \to H^k(C, R)$ is an isomorphism for $k < r$ and injective for $k = r$ over both $\mathbb{Z}$ and every $\mathbb{F}_\ell$. By the Universal Coefficient Theorem, $H^r(C, \mathbb{Z})$ is torsion-free and $\rho^* H^r(B, \mathbb{Z}) \subset H^r(C, \mathbb{Z})$ is primitive; dualizing via unimodular Poincaré duality yields the surjection $\rho_* \colon H_r(C, \mathbb{Z}) \twoheadrightarrow H_r(B, \mathbb{Z})$ and isomorphisms for $k < r$. Applying this to $X \to Y_{\mathrm{amb}}$ gives torsion-freeness of $H_n(X, \mathbb{Z})$.

(2) Choose a general $G \in \mathcal{V}$ so that $B_G = \{G = 0\} \subset Y_{\mathrm{amb}}$ and $B_F \cap B_G$ are smooth and the proper affine pencil $T = \{w^2 = F + t G\} \subset M_0 \times \mathbb{A}^1$ has only transverse single-ODP singular fibers. Put $D := M_0|_{B_G}$ and $C := X \cap D$ (a smooth double cover of the smooth complete intersection $B_G$, which has dimension $r = n - 1$ and torsion-free cohomology). Since $w^2 - F$ and $G$ are sections of the same line bundle $\pi_{M_0}^* L^{\otimes 2}$, the ratio $t = (w^2 - F)/G$ identifies
$$T \cong \operatorname{Bl}_C(M_0) \setminus D',$$
where $\widehat{M} := \operatorname{Bl}_C(M_0)$ and $D' \cong D \simeq B_G$ is the strict transform of $D$ (as $C$ is Cartier in $D$). The integral homological Gysin sequence for the smooth divisor $D' \subset \widehat{M}$ reads
$$H_{n+1}(\widehat{M}, \mathbb{Z}) \longrightarrow H_{n-1}(D', \mathbb{Z}) \longrightarrow H_n(T, \mathbb{Z}) \longrightarrow H_n(\widehat{M}, \mathbb{Z}) \longrightarrow H_{n-2}(D', \mathbb{Z}).$$
By the blow-up formula, $H_k(\widehat{M}, \mathbb{Z}) \cong H_k(Y_{\mathrm{amb}}, \mathbb{Z}) \oplus H_{k-2}(C, \mathbb{Z})$, and on the exceptional summand $H_{k-2}(C, \mathbb{Z})$ the Gysin map to $H_{k-2}(D', \mathbb{Z}) \cong H_{k-2}(B_G, \mathbb{Z})$ is (up to sign) the pushforward $\rho_*$ (each exceptional $\mathbb{P}^1$-fiber meets $D'$ transversely once). By part (1) applied to $C \to B_G$ ($r = n - 1$), $H_{n-1}(C, \mathbb{Z}) \twoheadrightarrow H_{n-1}(B_G, \mathbb{Z})$ is surjective—so $H_n(T, \mathbb{Z}) \hookrightarrow H_n(\widehat{M}, \mathbb{Z})$ is injective—and $H_{n-2}(C, \mathbb{Z}) \xrightarrow{\sim} H_{n-2}(B_G, \mathbb{Z})$ is an isomorphism (since $n - 2 < n - 1$), so the kernel of $H_n(\widehat{M}, \mathbb{Z}) \to H_{n-2}(D', \mathbb{Z})$ projects isomorphically onto $H_n(Y_{\mathrm{amb}}, \mathbb{Z})$. Hence $H_n(T, \mathbb{Z}) \xrightarrow{\sim} H_n(Y_{\mathrm{amb}}, \mathbb{Z})$ is an integral isomorphism identifying $H_n(X, \mathbb{Z}) \to H_n(T, \mathbb{Z})$ with $\pi_*$. For the proper Lefschetz fibration $T \to \mathbb{A}^1$, the standard Lefschetz thimble construction [9] yields $\langle \delta_1, \dots, \delta_N \rangle_{\mathbb{Z}} = \ker(H_n(X, \mathbb{Z}) \to H_n(T, \mathbb{Z})) = \ker(\pi_*) = V_n(X, \mathbb{Z})$.

(3) The marked-singularity incidence $\{(F, x) \in \mathcal{V} \times Y_{\mathrm{amb}} : x \in \operatorname{Sing}(B_F)\}$ is a vector bundle over $Y_{\mathrm{amb}}$ by first-jet surjectivity of $\mathcal{O}_{Y_{\mathrm{amb}}}(2d)$, so its image $\mathcal{D} \subset \mathcal{V}$ is irreducible with general point a single ODP. Paths in the smooth nodal locus of $\mathcal{D}$ identify all nodal vanishing cycles up to sign under $\pi_1(U, F)$. Since $b_n^{\mathrm{prim}} > 0$ implies $V_n(X, \mathbb{Z}) \neq 0$, part (2) and transitivity imply that every nodal vanishing cycle is nonzero; by part (1), it is non-torsion. $\square$

**Theorem 3.3 (Local-to-Global Integral Coniveau-$l$ Generation).** *If $(Y_{\mathrm{amb}}, 2d, l)$ admits a local Shimada immersion seed, then there exists a nonempty Zariski open subset $U' \subset U$ such that for every $X \in U'$, there is a smooth projective $(n - 2l)$-fold $S_X \subset F_l(X)$ whose union $Z_X := \gamma(W_{S_X}) \subset X$ has codimension $l$ and satisfies*
$$V_n(X, \mathbb{Z}) \subseteq \operatorname{im}\bigl(H_n(Z_X, \mathbb{Z}) \to H_n(X, \mathbb{Z})\bigr).$$

*Proof.* By Definition 2.3, $\pi_{\mathcal{F}} \colon \mathcal{F}_l \to \mathcal{V}$ is projective with smooth irreducible total space of dimension $\dim \mathcal{V} + D$. Let $\mathcal{L}$ be a relatively very ample line bundle on $\mathcal{F}_l / \mathcal{V}$. Replacing $\mathcal{L}$ by $\mathcal{L}^{\otimes r}$ for $r \gg 0$, the linear system $|\mathcal{L}^{\otimes r}|$ generates $1$-jets at the smooth point $q_0 = (F_0', P_0, Q_0)$ of Lemma 3.1, and the subsystem vanishing at $q_0$ with prescribed tangent hyperplanes $\Lambda$ is basepoint-free away from $q_0$ on the general fiber. Pick $D - m$ general sections $H_1, \dots, H_{D-m} \in |\mathcal{L}^{\otimes r}|$ matching $\Lambda$ at $q_0$, and set $\mathcal{S} := \mathcal{F}_l \cap H_1 \cap \dots \cap H_{D-m}$.

Restrict to the local single-ODP disk $\Delta \subset \mathcal{V}$ of Lemma 3.1. Although $\mathcal{S}_\Delta$ may have other singularities or critical points away from $q_0$, it is smooth of dimension $m + 1$ in a neighborhood of $q_0$. Choose a sufficiently small smooth analytic neighborhood $B \subset \mathcal{S}_\Delta$ of $q_0$, retain the **entire** projective $l$-plane $\mathbb{P}^l$ over every parameter in $B$ (so $W_B \to B$ is smooth and proper of relative dimension $l$), and note that by Definition 3.1(3) and Shimada's local analysis [3, Theorem 3.1], $q_0$ is a nondegenerate critical point of $B \to \Delta$. In particular, nearby points on $B \setminus \{q_0\}$ map submersively onto $\Delta^\times$ (after shrinking $\Delta$), so $\pi_{\mathcal{F}} \colon \mathcal{F}_l \to \mathcal{V}$ is **dominant**; moreover, on nearby smooth fibers $W_{B_\varepsilon} \to X_\varepsilon$ the evaluation immersion $d\gamma$ persists with rank $n - l$ (one less than the total-space rank $n + 1 - l$). By generic smoothness in characteristic $0$ and Bertini for $r \gg 0$, shrinking to a nonempty Zariski open subset $U' \subset U$ ensures that $\mathcal{F}_l|_{U'} \to U'$, the slice family $\mathcal{S}|_{U'} \to U'$, and all intermediate intersections of $H_1, \dots, H_{D-m}$ are smooth and projective over $U'$, and that $\gamma|_{W_{S_X}} \colon W_{S_X} \to X$ has generic rank $n - l$ (hence $\dim Z_X = n - l$, i.e., exact codimension $l$) for every $X \in U'$.

At $q = (p, q_0)$ on $\Delta$ (shrunk so $\Delta^\times \subset U'$), the fiber tangent space $T_1 = T_p(\widetilde{P}_0)$ satisfies $w = L_1(u)$ and $Q_2|_{P_0} = L_1^2$, so $T_1$ is isotropic for the ODP Hessian $H = \operatorname{diag}(1, -\tfrac{1}{2}\operatorname{Hess}_p(F_0')|_{T_p Y_{\mathrm{amb}}})$, and $T_1 \subset T_2 = d\gamma(T_q W_B) = T_1^\perp$. Since the target vanishing cycle $[\Sigma_\varepsilon] \in H_n(X_\varepsilon, \mathbb{Z})$ is non-torsion by Proposition 3.2(3), Shimada's local vanishing-cycle immersion theorem [3, Theorem 3.1] applies directly to $B \to \Delta$ and produces a local vanishing cycle $[\sigma_\varepsilon] \in H_m(B_\varepsilon, \mathbb{Z})$ whose image under $H_m(B_\varepsilon, \mathbb{Z}) \to H_m(S_\varepsilon, \mathbb{Z}) \xrightarrow{\psi_{S_\varepsilon}} H_n(X_\varepsilon, \mathbb{Z})$ equals $\pm [\Sigma_\varepsilon]$.

For every $X_\varepsilon \in U'$, $S_\varepsilon = F_l(X_\varepsilon) \cap H_1 \cap \dots \cap H_{D-m}$ is a smooth complete intersection of $D - m$ ample divisors in the smooth projective $D$-fold $F_l(X_\varepsilon)$ with smooth intermediate sections. By the integral Weak Lefschetz Theorem, $H_m(S_\varepsilon, \mathbb{Z}) \twoheadrightarrow H_m(F_l(X_\varepsilon), \mathbb{Z})$ is surjective, so $\operatorname{im}(\psi_{S_\varepsilon}) = \operatorname{im}(\psi_{F_l(X_\varepsilon)})$. Because $\mathcal{F}_l|_{U'} \to U'$ is smooth and proper, $\operatorname{im}(\psi_{F_l(X_\varepsilon)})$ is invariant under $\pi_1(U', \varepsilon)$, which surjects onto $\pi_1(U, \varepsilon)$ since $U'$ is Zariski open in the smooth variety $U$. By Proposition 3.2(2)–(3), $\pi_1(U, \varepsilon)$ acts transitively up to sign on all nodal vanishing cycles and these generate $V_n(X_\varepsilon, \mathbb{Z})$ integrally. Hence $V_n(X_\varepsilon, \mathbb{Z}) \subseteq \operatorname{im}(\psi_{S_\varepsilon}) \subseteq \operatorname{im}(H_n(Z_{X_\varepsilon}, \mathbb{Z}) \to H_n(X_\varepsilon, \mathbb{Z}))$, with $\operatorname{codim}_{X_\varepsilon}(Z_{X_\varepsilon}) = l$. $\square$

**Theorem 3.4 (Specialization to All Smooth Fibers and Ordinary HC for Quartic Double Sixfolds).** *Under the hypotheses of Theorem 3.3:*
1. *For **every** smooth double cover $X_0 \in U$, $H^n(X_0, \mathbb{Q}) = N^l H^n(X_0, \mathbb{Q})$.*
2. *If moreover $n$ is even and $n - 2l = 2$ (which occurs for the quartic double sixfold $(\mathbb{P}^6, 2d=4, l=2)$), then every rational $(n/2, n/2)$-class on **every** smooth fiber $X_0 \in U$ is algebraic.*

*Proof.* (1) Choose a smooth analytic disk $\Delta \subset U$ centered at $X_0$ with $\Delta^\times \subset U'$. Take the closure of the smooth slice family $\mathcal{S}|_{\Delta^\times}$ inside the projective relative signed incidence $\mathcal{F}_l|_\Delta$, resolve singularities of the total space, and perform semistable reduction (after a finite base change $\Delta' \to \Delta$ ramified only at $0$, which leaves $X_0$ unchanged). This produces a smooth $(m + 1)$-dimensional total space $\widehat{\mathcal{S}}$, projective over $\Delta'$, with simple normal crossings central fiber $\widehat{S}_0 = \bigcup_i D_i$ and a **morphism** $\widehat{\mathcal{S}} \to \mathcal{F}_l|_{\Delta'}$. Pulling back $\mathcal{W}_l$ yields a genuine $\mathbb{P}^l$-bundle $\widehat{W} \to \widehat{\mathcal{S}}$ with evaluation $\widehat{\gamma} \colon \widehat{W} \to \mathcal{X}_{\Delta'}$.

Compatibility of proper pushforward and the projective-bundle cylinder operation with homological specialization $\mathrm{sp}_h$ (dual to cohomological specialization $H^m(\widehat{S}_0, \mathbb{Q}) \to H^m(\widehat{S}_t, \mathbb{Q})_{\mathrm{lim}}$) gives a commutative diagram of mixed Hodge structures:
$$\begin{array}{ccc}
H_m(\widehat{S}_t, \mathbb{Q})_{\mathrm{lim}}(l) & \xrightarrow{\;\psi_{\mathrm{lim}}\;} & H_n(X_0, \mathbb{Q}) \\
\downarrow{\mathrm{sp}_h} & & \Vert \\
H_m(\widehat{S}_0, \mathbb{Q})(l) & \xrightarrow{\;\psi_0\;} & H_n(X_0, \mathbb{Q}).
\end{array}$$
By Theorem 3.3 (and push-pull over $\mathbb{Q}$ if a finite alteration was used), $\operatorname{im}(\psi_{\mathrm{lim}}) \supseteq V_n(X_0, \mathbb{Q}) \cong H_n(X_0, \mathbb{Q})^-$, so $\operatorname{im}(\psi_0) \supseteq H_n(X_0, \mathbb{Q})^-$. Since $\psi_0 \colon H_m(\widehat{S}_0, \mathbb{Q})(l) \to H_n(X_0, \mathbb{Q})$ is a morphism of mixed Hodge structures and the target $H_n(X_0, \mathbb{Q})$ is pure of weight $-n = -(m + 2l)$, Deligne's strictness of morphisms of mixed Hodge structures [10] implies that $\psi_0$ attains the same image on $W_{-m} H_m(\widehat{S}_0, \mathbb{Q})(l)$. For a proper SNC variety $\widehat{S}_0 = \bigcup_i D_i$, the homological Mayer–Vietoris spectral sequence gives
$$\operatorname{im}\left(\bigoplus_i H_m(D_i, \mathbb{Q}) \longrightarrow H_m(\widehat{S}_0, \mathbb{Q})\right) = W_{-m} H_m(\widehat{S}_0, \mathbb{Q}),$$
because terms from higher intersections contributing to total degree $m$ have weights strictly greater than $-m$. For each smooth component $D_i$ of dimension $m = n - 2l$, $Z_i := \widehat{\gamma}(\widehat{W}|_{D_i}) \subset X_0$ has dimension $\le m + l = n - l$, i.e., codimension $\ge l$. Setting $Z_0 := \bigcup_i (Z_i \cup \iota(Z_i))$ preserves codimension $\ge l$ and satisfies $H_n(X_0, \mathbb{Q})^- \subseteq \operatorname{im}(H_n(Z_0, \mathbb{Q}) \to H_n(X_0, \mathbb{Q}))$. Since $\pi^* H^n(Y_{\mathrm{amb}}, \mathbb{Q})$ is already algebraic of coniveau $n/2 \ge l$ (Definition 2.2), $H^n(X_0, \mathbb{Q}) = N^l H^n(X_0, \mathbb{Q})$.

(2) When $m = n - 2l = 2$, each $D_i$ is a smooth projective **surface**. Applying Poincaré duality ($H_m(D_i, \mathbb{Q})(l) \cong H^m(D_i, \mathbb{Q})(m + l)$ and $H_n(X_0, \mathbb{Q}) \cong H^n(X_0, \mathbb{Q})(n)$), untwisting by $n$ (using $m + l - n = -l$), and composing with the $\iota$-anti-invariant projector $\tfrac{1}{2}(1 - \iota^*)$ yields a surjective morphism of polarizable rational Hodge structures $\bigoplus_i H^2(D_i, \mathbb{Q})(-l) \twoheadrightarrow H^n(X_0, \mathbb{Q})^-$. By semisimplicity of polarizable rational Hodge structures, any rational $(n/2, n/2)$-class in $H^n(X_0, \mathbb{Q})^-$ lifts to a rational $(1, 1)$-class on $\bigsqcup_i D_i$, which is algebraic by Lefschetz's $(1, 1)$ theorem; pushing forward along the algebraic correspondence $\widehat{W}|_{D_i} \subset D_i \times X_0$ (and projecting onto the $\iota$-anti-invariant part) represents it as a rational algebraic $(n/2)$-cycle on $X_0$. Since $H^n(X_0, \mathbb{Q})^+$ is algebraic, the ordinary middle-degree Hodge Conjecture holds for $X_0$. $\square$

**Lemma 3.5 (Algebraic $n \to n + 1$ Induction Lemma).** *Fix $d \ge 2$ and $l \ge 2$. If $(Y_{\mathrm{amb}}(n), 2d, l)$ admits a local Shimada immersion seed $(F_0, G, \Lambda)$ with $F_0 \in V_{p, P_0, Q_0}^{\mathrm{amb}}$ (i.e., vanishing ambient differential $dF_0(p) = 0$) and $n > 2l$, then $(Y_{\mathrm{amb}}(n+1), 2d, l)$ also admits a local Shimada immersion seed.*

*Proof.* Introduce one new homogeneous variable $z := x_{n+1+\delta_Q}$ (so $z = x_{n+1}$ on $\mathbb{P}^{n+1}$ and $z = x_{n+2}$ on $Q_{n+1} \subset \mathbb{P}^{n+2}$) and define
$$F_0^{\mathrm{new}} := F_0 + x_0^{2d-2} z^2 + z^{2d}, \qquad q_{\mathrm{amb}}^{\mathrm{new}} := q_{\mathrm{amb}} + z^2 \;\; (\text{if } \delta_Q = 1), \qquad G^{\mathrm{new}} := G.$$
Because $dF_0(p) = 0$ in the ambient projective space, $dF_0^{\mathrm{new}}(p) = 0$ remains true (preventing any Lagrange-multiplier $-\lambda z^2$ shift on $Q_{n+1}$). On $P_0 = \{x_{l+1} = \dots = z = 0\}$, $F_0^{\mathrm{new}}|_{P_0} = Q_0^2$ and $q_{\mathrm{amb}}^{\mathrm{new}}|_{P_0} = 0$ are unchanged, $q_{\mathrm{amb}}^{\mathrm{new}}$ remains nondegenerate, and the branch ODP Hessian at $p$ becomes $\operatorname{diag}(\operatorname{Hess}_p(F_0)|_{T_p Y_{\mathrm{amb}}}, 2)$, so $H^{\mathrm{new}} = \operatorname{diag}(H, -1)$ remains nondegenerate. Because $\partial F_0^{\mathrm{new}}/\partial z|_{P_0} = 0$ and $\partial q_{\mathrm{amb}}^{\mathrm{new}}/\partial z|_{P_0} = 0$, the $l + 1$ new columns of $J^{\mathrm{new}}$ corresponding to the graph entries $a_{z, 0}, a_{z, 1}, \dots, a_{z, l}$ are identically zero, while all remaining columns coincide with $J$. Thus $\operatorname{rank}(J^{\mathrm{new}}) = \operatorname{rank}(J)$ (full row rank), $\delta t = 0$ on $\ker(J^{\mathrm{new}})$, and $\ker(J^{\mathrm{new}}) \simeq \ker(J) \oplus \mathbb{Q}^{l+1}$. Under $d\gamma^{\mathrm{new}}$, $a_{z, 0}$ maps to $\partial/\partial z \in T_p Y_{\mathrm{amb}}^{\mathrm{new}}$ (orthogonal to $T_p Y_{\mathrm{amb}}$ with $H^{\mathrm{new}}(\partial_z, \partial_z) = -1$), while $a_{z, 1}, \dots, a_{z, l}$ lie in $\ker(d\gamma^{\mathrm{new}})$. Appending the $l$ Plücker cuts $a_{z, 1} = \dots = a_{z, l} = 0$ to $\Lambda$ matches the dimension increment $D_{n+1} - (n + 1 - 2l) = (D_n - (n - 2l)) + l$, increases the immersion rank by $+1$ to $(n + 1) + 1 - l$, and in compatible bases replaces the sliced half-Hessian $B$ by $\operatorname{diag}(B, -1)$, multiplying its determinant by $-1 \neq 0$ (up to a nonzero rational square under arbitrary kernel basis choices). $\square$

---

## 4. Exact Rational Immersion Certificates

Every base case below is certified symbolically over $\mathbb{Q}$ with zero floating-point arithmetic by the standalone `<200`-line script `verify_double_cover_ghc.py` (`SymPy 1.14.0`), which explicitly verifies $F_0|_{P_0} = Q_0^2$ and the ambient differential condition $dF_0(p) = 0$ in all coordinates before forming the Hessian. In each case, $P_0 = \{x_{l+1} = \dots = x_{n+\delta_Q} = 0\}$, $p = [1 : 0 : \dots : 0]$, $G = x_0^{2d}$, and
$$F_0 = Q_0^2 + \sum_{k=l+1}^{n+\delta_Q} \bigl(x_k B_k(x_0, \dots, x_l) + x_0^{2d-2} x_k^2 + x_k^{2d}\bigr),$$
with $q_{\mathrm{amb}} = \sum_{j=0}^l x_j x_{l+1+j} + \sum_{m=2l+2}^{n+1} x_m^2$ when $Y_{\mathrm{amb}} = Q_n$.

### 4.1 Projective Base Certificates (`P1–P4`)

- **P1: Quartic Double Sixfold $(\mathbb{P}^6, 2d=4, l=2)$.**
  - $Q_0 = x_0 x_1 + x_2^2$, normal derivatives $(B_3, B_4, B_5, B_6) = (x_0^2 x_2 - x_1^3,\; -x_1 x_2^2,\; -x_2^3,\; -x_1^3)$.
  - $\det \operatorname{Hess}_p(F_0) = -16$, $J$ is $15 \times 19$ of rank $15$, $\delta t = 0$, $T_1^T H T_2 = 0$, $\operatorname{edim} F_2 = 3$, $1$ Plücker cut $(x_4, 2)$ ($a_{4,2} = 0$), sliced rank $16$, immersion rank $5$, slice half-Hessian $\det = -64$.
  - **Induction Verification (`P_6 -> P_7`):** Adding $x_0^2 x_7^2 + x_7^4$ ($B_7 = 0$) gives $\det \operatorname{Hess}_p(F_0) = -32$, $J$ is $15 \times 22$ of rank $15$ ($3$ zero columns), $2$ additional cuts $(x_7, 1), (x_7, 2)$, sliced rank $18$, immersion rank $6$, slice half-Hessian $\det = 64 = -(-64)$.

- **P2: Quartic Double Elevenfold $(\mathbb{P}^{11}, 2d=4, l=3$, Coniveau $3$).**
  - $Q_0 = x_0 x_1 + x_3^2$, $(B_4, \dots, B_{11}) = (x_0^2 x_2 - x_1 x_2^2 + x_2^2 x_3,\; x_0^2 x_3 + x_1^2 x_2 + x_2 x_3^2,\; -x_0 x_2 x_3 + x_2^3,\; -x_0 x_1^2 + x_0 x_2^2,\; x_0 x_2^2 - x_0 x_3^2,\; x_1^3 - x_3^3,\; x_0 x_2^2 + x_1^3,\; -x_0 x_1 x_3 + x_1^2 x_2)$.
  - $\det \operatorname{Hess}_p(F_0) = 128$, $J$ is $35 \times 43$ of rank $35$, $\delta t = 0$, $T_1^T H T_2 = 0$, $\operatorname{edim} F_3 = 7$, $2$ cuts $(x_4, 1), (x_7, 3)$, sliced rank $37$, immersion rank $9$, slice half-Hessian $\det = 4096$.

- **P3: Sextic Double Tenfold $(\mathbb{P}^{10}, 2d=6, l=2$, Sharp $0$-Cut Boundary).**
  - $Q_0 = x_0^2 x_1 + x_2^3$, $(B_3, \dots, B_{10}) = (x_0^4 x_2 - x_0^3 x_1^2 - x_0^2 x_1^3,\; x_0 x_1^4 + x_1 x_2^4,\; x_0^2 x_1 x_2^2 + x_1^4 x_2,\; x_0^3 x_1 x_2 + x_0 x_1^4,\; x_0^2 x_2^3 - x_0 x_1^2 x_2^2,\; -x_0^3 x_2^2 + x_0 x_1 x_2^3,\; x_0 x_1^2 x_2^2 - x_0 x_1 x_2^3,\; -x_0 x_1^2 x_2^2 - x_1^5)$.
  - $\det \operatorname{Hess}_p(F_0) = -256$, $J$ is $28 \times 35$ of rank $28$, $\delta t = 0$, $T_1^T H T_2 = 0$, $\operatorname{edim} F_2 = 6$, **$0$ cuts**, immersion rank $9$, slice half-Hessian $\det = -256$.

- **P4: Octic Double Sixteenfold $(\mathbb{P}^{16}, 2d=8, l=2$, Sharp $0$-Cut Boundary).**
  - $Q_0 = x_0^3 x_1 + x_2^4$, $(B_3, \dots, B_{16})$ as recorded in `verify_double_cover_ghc.py` (lines 163–166).
  - $\det \operatorname{Hess}_p(F_0) = -16384$, $J$ is $45 \times 58$ of rank $45$, $\delta t = 0$, $T_1^T H T_2 = 0$, $\operatorname{edim} F_2 = 12$, **$0$ cuts**, immersion rank $15$, slice half-Hessian $\det = -1024$.

### 4.2 Double-Quadric Base Certificates (`Q1–Q3`)

- **Q1: Quartic Double Quadric Sevenfold $(Q_7, 2d=4, l=2$, Sharp $0$-Cut Boundary).**
  - $Q_7 \colon x_0 x_3 + x_1 x_4 + x_2 x_5 + x_6^2 + x_7^2 + x_8^2 = 0$, $Q_0 = x_0 x_1 + x_2^2$, $(B_3, \dots, B_8) = (x_0 x_1 x_2 - x_1^3,\; x_0 x_1^2 - x_1^2 x_2,\; -x_1^3 - x_1^2 x_2,\; x_0^2 x_2 - x_0 x_1 x_2 - x_1 x_2^2,\; x_0 x_2^2 + x_1^3,\; -x_0 x_1 x_2 + x_1^2 x_2)$.
  - $\det \operatorname{Hess}_p(F_0|_{Q_7}) = -32$, $J$ is $21 \times 25$ of rank $21$, $\delta t = 0$, $T_1^T H T_2 = 0$, $\operatorname{edim} F_2 = 3$, **$0$ cuts**, immersion rank $6$, slice half-Hessian $\det = 256$.
  - **Induction Verification (`Q_7 -> Q_8`):** Adding $x_9^2$ to $q_{\mathrm{amb}}$ and $x_0^2 x_9^2 + x_9^4$ to $F_0$ ($B_9 = 0$) gives $\det \operatorname{Hess}_p(F_0|_{Q_8}) = -64$, $J$ is $21 \times 28$ of rank $21$ ($3$ zero columns), $2$ additional cuts $(x_9, 1), (x_9, 2)$, sliced rank $23$, immersion rank $7$, slice half-Hessian $\det = -256 = -(+256)$.

- **Q2: Quartic Double Quadric Thirteenfold $(Q_{13}, 2d=4, l=3$, Coniveau $3$).**
  - $Q_{13} \colon x_0 x_4 + x_1 x_5 + x_2 x_6 + x_3 x_7 + \sum_{m=8}^{14} x_m^2 = 0$, $Q_0 = x_0 x_1 + x_3^2$, $(B_4, \dots, B_{14})$ as recorded in `verify_double_cover_ghc.py` (lines 169–172).
  - $\det \operatorname{Hess}_p(F_0|_{Q_{13}}) = 512$, $J$ is $45 \times 55$ of rank $45$, $\delta t = 0$, $T_1^T H T_2 = 0$, $\operatorname{edim} F_3 = 9$, $2$ cuts $(x_5, 2), (x_{10}, 3)$, sliced rank $47$, immersion rank $11$, slice half-Hessian $\det = 4096/81$.

- **Q3: Sextic Double Quadric Twelvefold $(Q_{12}, 2d=6, l=2)$.**
  - $Q_{12} \colon x_0 x_3 + x_1 x_4 + x_2 x_5 + \sum_{m=6}^{13} x_m^2 = 0$, $Q_0 = x_0^2 x_1 + x_2^3$, $(B_3, \dots, B_{13}) = (0, 0, 0, B_3^{\mathrm{P3}}, \dots, B_{10}^{\mathrm{P3}})$.
  - $\det \operatorname{Hess}_p(F_0|_{Q_{12}}) = -1024$, $J$ is $34 \times 44$ of rank $34$, $\delta t = 0$, $T_1^T H T_2 = 0$, $\operatorname{edim} F_2 = 9$, $1$ cut $(x_4, 2)$, sliced rank $35$, immersion rank $11$, slice half-Hessian $\det = -256$.

---

## 5. Proofs of Theorems A, B, and Corollary C, Geometry of $F_2(X)$, and Open Sharp Cases

*Proof of Theorems A, B, and Corollary C.* For each of the seven base families `P1–P4` and `Q1–Q3`, Section 4 exhibits an explicit local Shimada immersion seed over $\mathbb{Q}$ satisfying the ambient differential condition $dF_0(p) = 0$. Repeated application of Lemma 3.5 produces a local Shimada immersion seed for every $(n, 2d, c)$ in Tables 1 and 2. Applying Theorems 3.3 and 3.4 yields the integral coniveau-$c$ containment $V_n(X, \mathbb{Z}) \subseteq \operatorname{im}(H_n(Z_X, \mathbb{Z}) \to H_n(X, \mathbb{Z}))$ for general $X \in U'$, the rational coniveau-$c$ GHC $H^n(X, \mathbb{Q}) = N^c H^n(X, \mathbb{Q})$ for every smooth $X \in U$, and—for $(\mathbb{P}^6, 2d=4, c=2)$ where $n - 2c = 2$—the ordinary codimension-$3$ Hodge Conjecture for every smooth quartic double sixfold. $\square$

**Remark 5.1 (Geometry of $F_2(X)$ for Quartic Double Sixfolds).** For a general smooth quartic double sixfold $X \to \mathbb{P}^6$, the Fano scheme of planes contained in the branch quartic $B_4 \subset \mathbb{P}^6$ has expected dimension $12 - 15 = -3 < 0$, so $Q \neq 0$ everywhere on $F_2(X)$. Thus $F_2(X) \to \mathcal{B}_2(B_4)$ is an étale double cover, and by adjunction $K_{F_2(X)} = (-7 - 4 + 20)\sigma_1 = 9\sigma_1$ (a smooth threefold of general type, consistent with the necessary inequality $h^{2,0}(F_2(X))^- \ge h^{4,2}(X)_{\mathrm{prim}} = 77$).

**Remark 5.2 (Remaining Dimension-Short Boundary Cases).** The first Fano double covers of coniveau $c \ge 2$ where bitangent $c$-planes fall short of Shimada's dimension threshold $\operatorname{edim} F_c(X) \ge n - 2c$ are $(\mathbb{P}^{10}, 4, c=3)$ ($\operatorname{edim} F_3 = 3 < 4$), $(\mathbb{P}^9, 6, c=2)$ ($\operatorname{edim} F_2 = 3 < 5$), $(Q_{11}, 4, c=3)$ ($\operatorname{edim} F_3 = 1 < 5$), $(Q_{12}, 4, c=3)$ ($\operatorname{edim} F_3 = 5 < 6$), and $(Q_{10}, 6, c=2)$, $(Q_{11}, 6, c=2)$ ($\operatorname{edim} F_2 = 3, 6 < 6, 7$). Resolving these boundary cases requires non-linear bitangent $c$-folds (analogous to Shimada's higher-degree complete-intersection cylinders) or a different cycle-construction mechanism.

---

## References

[1] A. Grothendieck, *Hodge's general conjecture is false for trivial reasons*, Topology **8** (1969), 299–303.

[2] H. Esnault, M. Levine, and E. Viehweg, *Chow groups of projective varieties of very small degree*, Duke Math. J. **87** (1997), 29–58.

[3] I. Shimada, *Vanishing cycles, the generalized Hodge Conjecture and Gröbner bases*, arXiv:math/0311180 (2003); see also *Grothendieck's generalized Hodge conjecture for certain Fano varieties*, World Sci. (1995), 51–67.

[4] C. Voisin, *Coniveau 2 complete intersections and effective cones*, Geom. Funct. Anal. **19** (2010), 1494–1513 (arXiv:0809.0870).

[5] G. E. Welters, *Abel–Jacobi isogenies for certain types of Fano threefolds*, Mathematical Centre Tracts **141**, Amsterdam, 1981.

[6] P. Montero and I. Rosas-Soto, *Algebraic cycles on some Fano varieties. Part I: Quartic double fivefolds*, arXiv:2509.12186 (2025).

[7] L. Fu, *On the coniveau of certain sub-Hodge structures*, Math. Res. Lett. **19** (2012), 1097–1116 (arXiv:1204.2165).

[8] A. Dimca, *Residues and cohomology of complete intersections*, Duke Math. J. **78** (1995), 89–100.

[9] K. Lamotke, *The topology of complex projective varieties after S. Lefschetz*, Topology **20** (1981), 15–51.

[10] P. Deligne, *Théorie de Hodge, II*, Publ. Math. IHÉS **40** (1971), 5–57.

[11] C. Voisin, *The generalized Hodge and Bloch conjectures are equivalent for general complete intersections, II*, J. Math. Sci. Univ. Tokyo **22** (2015), 491–517 (arXiv:1403.3904).
