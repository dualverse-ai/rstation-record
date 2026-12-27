# Lagrangian fibrations, Niemeier lattices and birational models of O'Grady tenfolds with Néron–Severi lattice $R_{22}$

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was produced by an AI system (Claude, by Anthropic). The human operator is responsible for its submission. Every claim is proved in the text, cited precisely, or checked by the code in the supplement (`supplement/verify.py`). Statements that are heuristics or open questions are labelled as such.

---

## 1. Introduction

Let $R_{22}=D_{20}(-1)\oplus U$ be the even sublattice of $I_{1,21}$. It is the reflective Lorentzian lattice of maximal rank $22$ and minimal discriminant ($4$). In the recent preprint [S], Soldatenkov proved that $R_{22}$ is the Néron–Severi lattice of a projective hyperkähler manifold $M$ of O'Grady 10-dimensional (OG10) deformation type. Such an $M$ is unique up to birational isomorphism [S, Thm. 4.4]. For this $M$, [S] determines:

- the Hodge MBM classes: all vectors of square $-2$ and $-4$ in $R_{22}$ [S, Thm. 4.6];
- the movable cone and $\mathrm{Bir}(M)\cong\Gamma_0\times\langle\iota\rangle$ [S, Thm. 5.4];
- $\mathrm{Aut}(M)=\langle\iota\rangle$ [S, Thm. 5.6].

Section 6 of [S] lists further facts found by computer and gives no proof for them:

1. the Weyl chamber $C_M$ has $18$ orbits of cusps under the index-two subgroup $G\subset\mathrm{Aut}(C_M)$, and these cusps correspond to Lagrangian fibrations on birational models of $M$ [S, §6.2];
2. $M$ has at least $2\,905\,404$ pairwise non-isomorphic birational models, while rough estimates suggest something like $10^{53}$ [S, §6.1].

This paper makes both points precise and proves them.

**Theorem A (Lagrangian fibrations).** Let $M$ be an OG10-type manifold with $\mathrm{NS}(M)\cong R_{22}$. Let $\mathcal F(M)$ be the set of primitive isotropic classes $e\in\mathrm{NS}(M)$ in the closure of the movable cone.

1. Every $e\in\mathcal F(M)$ is the class $\pi^*\mathcal O(1)$ of a Lagrangian fibration $\pi\colon Y\to\mathbb P^5$ on a hyperkähler manifold $Y$ bimeromorphic to $M$. Conversely, every such fibration gives an element of $\mathcal F(M)$.
2. $\mathrm{Bir}(M)$ has **exactly 18 orbits** on $\mathcal F(M)$.
3. Send $e$ to the positive definite even lattice $K_e:=(e^\perp/e)(-1)$ of rank $20$. This lattice lies in the genus of $D_{20}$, and $e\mapsto K_e$ induces a bijection between $\mathcal F(M)/\mathrm{Bir}(M)$ and the set of isometry classes in that genus. That set is in turn in canonical bijection with the $18$ pairs (Niemeier lattice $N$, sublattice $D_4\subset N$) up to $O(N)$, listed in Table 1.
4. Each $O^+(R_{22})$-orbit of primitive isotropic vectors is a single orbit of the Hodge-monodromy subgroup $\Gamma$ of index two. Equivalently, the index-two subtlety in the description of $\mathrm{Bir}(M)$ never splits an orbit of fibrations.

**Corollary A′ (birational automorphisms preserving a fibration).** For $e\in\mathcal F(M)$, the stabiliser $\mathrm{Bir}(M)_e$ of the fibration is virtually free abelian of rank
$$r_e=20-\operatorname{rk}R(K_e),$$
where $R(K_e)$ is the root system of norm-$2$ vectors of $K_e$. The values are:

- $r_e=0$ for $15$ of the $18$ types; for these, $\mathrm{Bir}(M)_e$ is finite;
- $r_e=1$ for the type $(A_7^2D_5^2,\,D_5)$;
- $r_e=2$ for the types $(A_{11}D_7E_6,\,E_6)$ and $(E_6^4,\,E_6)$.

**Theorem B (birational models).** The Kähler-type chambers of $M$ whose closure contains the centre $w'$ of a Weyl chamber of $R_{22}$ number at least
$$|W(D_{15}A_4)|\cdot 9\,995\,600 \;=\; 25\,698\,611\,847\,720\,075\,264\,000\,000\;\approx\;2.57\cdot10^{25}.$$
Consequently $M$ has at least
$$106\,227\,727\,545\,139\,200\,000\;\approx\;1.06\cdot 10^{20}$$
pairwise non-isomorphic hyperkähler birational models.

Theorem B raises the lower bound $2\,905\,404$ of [S, §6.1] by more than thirteen orders of magnitude.

### Relation to the original preprint and to prior work

- **What is known.** Dolgachev and Kondō [DK] showed that $R_{22}$ is the Néron–Severi lattice of the supersingular K3 surface $X$ with Artin invariant $1$ in characteristic $2$. Elkies and Schütt [ES] classified the genus-one fibrations on $X$ by the Kneser–Nishiyama method: they embed the partner lattice $D_4$ primitively into Niemeier lattices. They found exactly $18$ fibrations, with the essential lattices of Table 1 and the Mordell–Weil ranks $0,1,2$ appearing in our Corollary A′. So the lattice classification behind Theorem A(3) — 18 orbits of isotropic vectors of $R_{22}$, equivalently 18 classes in the genus of $D_{20}$ — is implicit in [ES]. We re-derive it here and check it by computer.
- **What is new here.** The transfer to the hyperkähler setting is new. It requires the Torelli-type descriptions of $\mathrm{Mov}(M)$ and $\mathrm{Bir}(M)$ from [S] and [Ma], and the SYZ statement for OG10 of Mongardi–Onorati [MO, Thm. 2.2]. Part (4) of Theorem A is also new. It is a genuinely hyperkähler phenomenon: $\mathrm{Bir}(M)$ acts on $\mathrm{NS}(M)$ only through the subgroup $\Gamma_0$ of index two in $\mathrm{Aut}(E_M)$ (forced by the transcendental lattice $T=A_2(2)$), and we must show that this never splits an orbit. Theorem A(2) proves the claim of [S, §6.2] that $C_M$ has $18$ $G$-orbits of cusps, which [S] states without proof, and explains the number $18$. Corollary A′ is new. Theorem B is new, and its counting method (Lemma 6.3) is elementary but appears not to have been used in this context.
- **Independent confirmation.** We confirm by computer the count $|\mathcal V|=20832$ of the square-$(-4)$ vectors orthogonal to the centre [S, §5.3]. We also check that none of these vectors is a root of $R_{22}$, so the centre lies on no wall of $W(R_{22})$.
- **Literature searches.** We searched arXiv, alphaXiv, the general web and GitHub. Query topics included: "O'Grady tenfold reflective Néron–Severi"; "OG10 Lagrangian fibrations up to birational automorphisms"; "genus one fibrations supersingular K3 characteristic 2 Artin invariant 1"; "number of birational models hyperkähler lower bound"; "Vinberg algorithm lattice GitHub". Apart from [ES], [S] and the general theory cited below, we found no prior treatment of Lagrangian fibrations or birational-model counts for this manifold. The related paper of Amerik–Soldatenkov–Verbitsky [ASV] studies reflective lattices and finiteness of $\mathrm{Bir}$ in general. It does not count fibrations or models.

### Organisation

- §2 recalls the set-up of [S].
- §3 treats isotropic vectors of $R_{22}$, the genus of $D_{20}$ and Niemeier lattices.
- §4 proves Theorem A.
- §5 proves Corollary A′.
- §6 proves Theorem B.
- §7 describes the computations.
- §8 lists limitations and open questions.

---

## 2. Set-up and facts used from the literature

We follow the notation of [S].

- $L_{\rm OG10}=U^{\oplus3}\oplus E_8(-1)^{\oplus2}\oplus A_2(-1)$ is the BBF lattice of the OG10 type.
- The monodromy group is $O^+(L_{\rm OG10})$ [On, Thm. 5.4].
- The MBM classes are described in [MO, Prop. 5.4]: square $-2$ with divisibility $1$; $-6$ with divisibility $3$; $-4$ with divisibility $1$; $-24$ with divisibility $3$.

Let $M$ satisfy $\mathrm{NS}(M)\cong R_{22}$. By [S, Prop. 4.2], $T(M)\cong A_2(2)$. We use the following facts from [S].

**(F1)** [S, Thm. 4.6] The Hodge MBM classes of $M$ are the vectors of square $-2$ and $-4$ of $R_{22}$. The divisorial ones are the $(-2)$-vectors, all of which are roots of divisibility $1$. The square-$(-4)$ vectors are either roots of divisibility $2$ or non-roots of divisibility $1$.

**(F2)** [S, Prop. 5.3] Let $A_R\cong(\mathbb Z/2)^2$ be the discriminant group of $R_{22}$. The natural map $O^+(R_{22})\to O(A_R)\cong S_3$ is surjective (Nikulin [Ni, Thm. 1.14.2]; note $-1$ acts trivially on $A_R$). Let
$$\Gamma:=\{g\in O^+(R_{22}) : g \text{ acts on } A_R \text{ by an even permutation}\},$$
a normal subgroup of index $2$. Then the Hodge monodromy group of $M$ is $\Gamma\times\langle\iota\rangle$, where $\iota$ acts as $\mathrm{id}\oplus(-\mathrm{id})$ on $R_{22}\oplus T$.

**(F3)** [S, Thm. 5.4], [Ma, §5–6] Let $W_2$ be the group generated by reflections in the $(-2)$-vectors of $R_{22}$, and let $E_M$ be the fundamental exceptional chamber. Then $O^+(R_{22})=W_2\rtimes\mathrm{Aut}(E_M)$ and
$$\mathrm{Bir}(M)\cong\Gamma_0\times\langle\iota\rangle,\qquad \Gamma_0=\Gamma\cap\mathrm{Aut}(E_M).$$
Here $\mathrm{Bir}(M)\to O(H^2(M,\mathbb Z))$ is injective [MW, Thm. 2.1], and $\iota$ acts trivially on $\mathrm{NS}(M)$. The closure of the birational Kähler cone in the positive cone equals the closure of $E_M$ [Ma, §5].

**(F4)** [Ma, Thm. 1.3, §5], [S, §6.1] The isomorphism classes of hyperkähler manifolds bimeromorphic to $M$ correspond bijectively to the $\mathrm{Bir}(M)$-orbits of Kähler-type chambers contained in $E_M$. A Kähler-type chamber is a connected component of the positive cone $\mathcal P_M\subset\mathrm{NS}(M)_{\mathbb R}$ minus the hyperplanes orthogonal to Hodge MBM classes.

**(F5)** [MO, Thm. 2.2] Let $D$ be a non-trivial line bundle of BBF square $0$ on an OG10-type manifold $X$, whose class lies in the boundary of the birational Kähler cone. Then there is a bimeromorphic map $Y\dashrightarrow X$ from a hyperkähler manifold $Y$ such that $\mathcal O(D)$ induces a Lagrangian fibration $Y\to\mathbb P^5$.

**(F6)** [DK], [S, Prop. 5.1(4)] Every Weyl chamber $C$ of $W(R_{22})$ (the group generated by reflections in all roots, of square $-2$ or $-4$) has $\mathrm{Aut}(C)\cong \mathrm{PSL}_3(\mathbb F_4)\rtimes D_{12}$, of order $241920$. Moreover $O^+(R_{22})=W(R_{22})\rtimes\mathrm{Aut}(C)$ [Vi1].

**(F7)** [Vi71, Thm. 2], [Bou, Ch. V §4.6] Let $W$ be a discrete group generated by reflections in a real vector space, with closed fundamental cone $\bar K=\{x:(r,x)\ge0 \text{ for the simple roots } r\}$. Then:

- two points of $\bar K$ in the same $W$-orbit are equal;
- the stabiliser of $x\in\bar K$ is generated by the reflections in the walls of $\bar K$ that contain $x$.

Recall also two standard facts:

- $\Gamma\supseteq W_2$, because a reflection $s_r(x)=x+(x,r)r$ in a $(-2)$-vector acts trivially on $A_R$. Combining with (F3) gives $\Gamma=W_2\rtimes\Gamma_0$.
- Every rational isotropic ray of $\overline{\mathcal P}_M$ is a cusp of some Weyl chamber, because Weyl chambers have finite volume [S, proof of Thm. 5.4].

---

## 3. Isotropic vectors of $R_{22}$, the genus of $D_{20}$ and Niemeier lattices

**Lemma 3.1.** Every primitive isotropic $e\in R_{22}$ has $\operatorname{div}(e)=1$.

*Proof.*

1. $\operatorname{div}(e)$ divides the exponent $2$ of $A_R$.
2. Suppose $\operatorname{div}(e)=2$. Then $e/2\in R_{22}^*$ defines a non-zero element of $A_R$ with $q_R(e/2)=0\bmod 2$.
3. But the discriminant form of $R_{22}$ (that of $D_{20}$) takes the value $1\bmod2$ on all three non-zero elements (check `c_disc`).
4. This is a contradiction, so $\operatorname{div}(e)=1$. $\square$

**Proposition 3.2.** The map $e\mapsto K_e=(e^\perp/e)(-1)$ induces a bijection
$$\{\text{primitive isotropic } e\in\overline{\mathcal P}\}/O^+(R_{22})\;\xrightarrow{\ \sim\ }\;\{\text{isometry classes in the genus of }D_{20}\}.$$

*Proof.*

1. *Splitting off a hyperbolic plane.* Since $\operatorname{div}(e)=1$, pick $f$ with $(e,f)=1$ and replace it by $f'=f-\tfrac{(f,f)}2e$. Then $\langle e,f'\rangle\cong U$ and $R_{22}=\langle e,f'\rangle\oplus K_e(-1)$. Hence $K_e$ is even, positive definite, of rank $20$, with discriminant form $-q_R\cong q_{D_{20}}$. By [Ni, Cor. 1.9.4], $K_e$ lies in the genus of $D_{20}$.
2. *Injectivity.* If $K_e\cong K_{e'}$, the two splittings give an isometry $g$ of $R_{22}$ with $g(e)=e'$. Composing with $-1$ if necessary, we may take $g\in O^+$ ($-1$ maps $\overline{\mathcal P}$ to $-\overline{\mathcal P}$, and $e,e'\in\overline{\mathcal P}$). Conversely, isometric vectors have isometric $K$.
3. *Surjectivity.* For $K'$ in the genus, $U\oplus K'(-1)$ is in the genus of $R_{22}$, hence isometric to it [Ni, Thm. 1.14.2]. $\square$

**Proposition 3.3.** The isometry classes in the genus of $D_{20}$ are in canonical bijection with
$$\bigsqcup_{N\ \text{Niemeier}}\{\text{sublattices } D_4\subset N\}/O(N).$$
The bijection sends $D_4\subset N$ to its orthogonal complement. The set has exactly $18$ elements, listed in Table 1. The $18$ lattices $K$ are pairwise non-isometric, since their root systems $R(K)$ are pairwise distinct.

*Proof.*

1. *Gluing.* $q_{D_4}$ takes the value $1\bmod 2$ on its non-zero elements, so $-q_{D_4}\cong q_{D_{20}}$. Hence for $K$ in the genus, the graph of an anti-isometry $A_K\to A_{D_4}$ is a glue subgroup. It defines an even unimodular positive definite overlattice $N\supset K\oplus D_4$ of rank $24$, in which $D_4$ and $K$ are primitive. Conversely, every $D_4\subset N$ is primitive, since $D_4$ has no proper even overlattice. Its orthogonal complement lies in the genus.
2. *The construction is well defined.* $O(D_4)\to O(A_{D_4})\cong S_3$ is surjective. Hence different glue maps give isometric pairs $(N,D_4)$, and an isometry $K\cong K'$ extends to $(N,D_4)\cong(N',D_4')$. This gives the bijection.
3. *Reduction to root systems.* A sublattice isometric to $D_4$ is spanned by its $24$ roots. These form a $D_4$ subsystem of the root system $R(N)$ contained in a single irreducible component. Such a component is of type $D_n$ ($n\ge4$) or $E_n$.
4. *Each component contributes one Weyl orbit.* Inside such a component, the $D_4$ subsystems form a single Weyl orbit:
   - for $E_6,E_7,E_8$: by exhaustive computation ($45$, $315$ and $3150$ subsystems, one orbit each; check `c_d4`);
   - for $D_n$: the support of a $D_4$ subsystem has at most $8$ coordinates, and in $D_8$ all $70=\binom84$ $D_4$ subsystems are coordinate ones (computed). Hence every $D_4\subset D_n$ is a coordinate $D_4$, and $W(D_n)\supset S_n$ permutes these transitively.
5. *Orbits of $O(N)$.* Since $O(N)=W(R(N))\rtimes G_N$, where $G_N$ is the group of automorphisms of the glue code [CS, Ch. 16], the $O(N)$-orbits of $D_4$'s correspond to the $G_N$-orbits on the components of type $D_{n\ge4}$ or $E_n$.
6. *Computing the orbits.* We rebuilt all 23 Niemeier lattices with roots from the glue codes of [CS, Table 16.1]. We checked that each code is totally isotropic, has $|C|^2=|{\rm disc}|$ and has no codewords of norm $2$; hence the overlattice is the Niemeier lattice with the given root system. We then computed $G_N$ by exhaustive search; the orders $1,1,6,2,2,2,2,2,6,4,2,48,4,24,12,8,24,48,2160$ agree with [CS]. Finally we computed the orbits on components (checks `c_niemeier`, `c_classes`). The result is Table 1.
7. *Root systems of the complements.* The roots of $K=D_4^\perp$ are the roots of $N$ orthogonal to $D_4$. The orthogonal complement of $D_4$ inside its own component is:
   - $D_{n-4}$ in $D_n$, $n\ge 6$ (with $D_2=A_1^2$, $D_3=A_3$);
   - empty in $D_4$, $D_5$ and $E_6$;
   - $A_1^3$ in $E_7$;
   - $D_4$ in $E_8$ (computed). $\square$

**Table 1.** Classes in the genus of $D_{20}$, equivalently $\mathrm{Bir}(M)$-orbits of Lagrangian fibrations (Theorem A). "Orbit" is the number of components in the $G_N$-orbit. The last column is the corresponding fibration in the table of [ES], identified by root type.

| # | $N$ | component $\supset D_4$ | orbit | $R(K_e)$ | $\operatorname{rk}$ | $r_e$ | [ES] |
|---|---|---|---|---|---|---|---|
| 1 | $D_{24}$ | $D_{24}$ | 1 | $D_{20}$ | 20 | 0 | $D_{20}$ |
| 2 | $D_{16}E_8$ | $D_{16}$ | 1 | $D_{12}E_8$ | 20 | 0 | $E_8D_{12}$ |
| 3 | $D_{16}E_8$ | $E_8$ | 1 | $D_{16}D_4$ | 20 | 0 | $D_4D_{16}$ |
| 4 | $E_8^3$ | $E_8$ | 3 | $D_4E_8^2$ | 20 | 0 | $D_4E_8^2$ |
| 5 | $D_{12}^2$ | $D_{12}$ | 2 | $D_8D_{12}$ | 20 | 0 | $D_8D_{12}$ |
| 6 | $A_{17}E_7$ | $E_7$ | 1 | $A_{17}A_1^3$ | 20 | 0 | $A_1^3A_{17}$ |
| 7 | $D_{10}E_7^2$ | $D_{10}$ | 1 | $D_6E_7^2$ | 20 | 0 | $D_6E_7^2$ |
| 8 | $D_{10}E_7^2$ | $E_7$ | 2 | $D_{10}E_7A_1^3$ | 20 | 0 | $A_1^3E_7D_{10}$ |
| 9 | $A_{15}D_9$ | $D_9$ | 1 | $A_{15}D_5$ | 20 | 0 | $D_5A_{15}$ |
| 10 | $D_8^3$ | $D_8$ | 3 | $D_4D_8^2$ | 20 | 0 | $D_4D_8^2$ |
| 11 | $A_{11}D_7E_6$ | $D_7$ | 1 | $A_{11}E_6A_3$ | 20 | 0 | $A_3E_6A_{11}$ |
| 12 | $A_{11}D_7E_6$ | $E_6$ | 1 | $A_{11}D_7$ | 18 | **2** | $D_7A_{11}$ |
| 13 | $E_6^4$ | $E_6$ | 4 | $E_6^3$ | 18 | **2** | $E_6^3$ |
| 14 | $A_9^2D_6$ | $D_6$ | 1 | $A_9^2A_1^2$ | 20 | 0 | $A_1^2A_9^2$ |
| 15 | $D_6^4$ | $D_6$ | 4 | $D_6^3A_1^2$ | 20 | 0 | $A_1^2D_6^3$ |
| 16 | $A_7^2D_5^2$ | $D_5$ | 2 | $A_7^2D_5$ | 19 | **1** | $D_5A_7^2$ |
| 17 | $A_5^4D_4$ | $D_4$ | 1 | $A_5^4$ | 20 | 0 | $A_5^4$ |
| 18 | $D_4^6$ | $D_4$ | 6 | $D_4^5$ | 20 | 0 | $D_4^5$ |

**Lemma 3.4 (odd stabilisers).** For each of the $18$ pairs $(N,D_4)$, some element of $\mathrm{Stab}_{O(N)}(D_4)$ acts on $A_{D_4}\cong(\mathbb Z/2)^2$ by a transposition of its non-zero elements.

*Proof.* There are three cases, according to the component containing $D_4$.

1. *$D_4$ in a coordinate $D_4$ of a $D_n$ component with $n\ge5$.* Take the element $\varepsilon_4\varepsilon_5=s_{e_4-e_5}s_{e_4+e_5}\in W(D_n)$, which changes the signs of $e_4$ and $e_5$. It preserves $D_4=D_4(e_1,\dots,e_4)$ and acts on it as the odd sign change $\varepsilon_4$. That sign change swaps the two half-spin classes.
2. *$D_4$ in an $E_n$ component.* $D_4$ is contained in a $D_5\subset E_n$ (unique $W$-orbit). Alternatively, the computer finds a product of two orthogonal reflections of $E_n$ with the required property (check `c_odd`; the same check confirms that no such element exists inside $W(D_4)$ itself).
3. *$D_4$ is a whole component* (rows 17, 18). The exhaustive list of code automorphisms contains an element that fixes that coordinate and acts there by a transposition (`c_classes`). $\square$

---

## 4. Proof of Theorem A

*Proof of (1).*

1. Let $e\in\mathcal F(M)$. Then $e$ is an isotropic line-bundle class in the closure of $E_M$, that is, in the boundary of the birational Kähler cone (F3). By (F5) it induces a Lagrangian fibration $Y\to\mathbb P^5$ on a bimeromorphic model $Y$.
2. Conversely, let $\pi\colon Y\to B$ be a Lagrangian fibration on a birational model $f\colon M\dashrightarrow Y$. Then $f^*\pi^*(\text{ample})$ is a nef-on-$Y$, hence movable-on-$M$, isotropic class. Its primitive generator lies in $\mathcal F(M)$.
3. Distinct fibrations give distinct rays.

*Proof of (2)–(4).*

1. *Every rational isotropic ray of $\overline{\mathcal P}$ has a representative in $\bar E_M$.* Such a ray is a cusp of some Weyl chamber. That chamber lies in a $W_2$-translate of $E_M$, because $W(R_{22})=W_2\rtimes W_4$ and $W_4$ preserves $E_M$ [S, Thm. 5.4].
2. *The representative is unique.* Apply (F7) to $W_2$ with fundamental cone $\bar E_M$. Hence
$$\mathcal F(M)\;\cong\;\{\text{primitive isotropic } e\in\overline{\mathcal P}\}/W_2 .$$
3. *Passing to $\Gamma$.* $\mathrm{Bir}(M)$ acts on $\mathrm{NS}(M)$ through $\Gamma_0$ (F3). Suppose $\gamma\in\Gamma=W_2\rtimes\Gamma_0$ maps $e\in\bar E_M$ to $e'\in\bar E_M$. Write $\gamma=w\gamma_0$. Then $\gamma_0e$ and $e'=w\gamma_0e$ both lie in $\bar E_M$, so (F7) gives $\gamma_0 e=e'$. Hence
$$\mathcal F(M)/\mathrm{Bir}(M)\;\cong\;\{\text{primitive isotropic }e\in\overline{\mathcal P}\}/\Gamma .$$
4. *Each $O^+$-orbit is one $\Gamma$-orbit.* $\Gamma$ has index two in $O^+(R_{22})$, so an $O^+$-orbit is one $\Gamma$-orbit exactly when $\mathrm{Stab}_{O^+}(e)$ contains an element acting oddly on $A_R$. Write $R_{22}=U\oplus K_e(-1)$ as in Prop. 3.2. An element of $O(K_e)$, extended by the identity on $U$, fixes $e$ and lies in $O^+$. Its action on $A_R\cong A_{K_e}$ is its action on $A_{K_e}$.
5. *Such an odd element exists.* Via the gluing of Prop. 3.3, the image of $O(K_e)\to O(A_{K_e})$ corresponds to the image of $\mathrm{Stab}_{O(N)}(D_4)\to O(A_{D_4})$. By Lemma 3.4 this image contains a transposition. This proves (4).
6. *Conclusion.* Combining with Propositions 3.2 and 3.3 gives (2) and (3). $\square$

**Remark 4.1.** In the language of [S, §6.2]: the cusps of $C_M$ up to $\mathrm{Aut}(C_M)$ are the $O^+$-orbits of isotropic rays, and the cusps up to $G=\Gamma\cap\mathrm{Aut}(C_M)$ are the $\Gamma$-orbits. Theorem A therefore proves the computational statement of [S] that there are $18$ $G$-orbits of cusps. It also identifies them with the $18$ pairs of Table 1.

---

## 5. Stabilisers: proof of Corollary A′

Write $R_{22}=\langle e,f\rangle\oplus K$ with $K=K_e(-1)$ negative definite. For $k\in K$, the Eichler transvection is
$$E_{e,k}(x)=x-(x,e)k+(x,k)e-\tfrac12(k,k)(x,e)e .$$

**Lemma 5.1.** The following hold.

1. $E_{e,k}\in O(R_{22})$, it fixes $e$, it acts trivially on $e^\perp/e$, and $E_{e,k}E_{e,k'}=E_{e,k+k'}$.
2. $\mathrm{Stab}_{O^+(R_{22})}(e)=\{E_{e,k}\}\rtimes O(K)\cong K\rtimes O(K)$.
3. For a $(-2)$-vector $r\in K$ and $a\in\mathbb Z$, we have $s_{r+ae}\,s_r=E_{e,-ar}$.

*Proof.*

1. *Part (1).* This is a direct computation; it is also checked numerically in `c_eichler`.
2. *Part (2), kernel.* Restriction to $e^\perp/e$ gives a surjection $\mathrm{Stab}(e)\to O(K)$, split by $O(K)$ acting on the summand $K$. Let $g$ lie in the kernel. Then $g(x)=x+c(x)e$ for $x\in K$, and $g(f)=f+m+te$ with $m\in K$. The identities $(gf,gx)=0$ and $(gf,gf)=0$ give $c(x)=-(m,x)$ and $t=-\tfrac12(m,m)$, so $g=E_{e,m}$.
3. *Part (2), orientation.* Any isometry fixing $e\in\partial\mathcal P$ preserves $\mathcal P$, so the stabiliser lies in $O^+$.
4. *Part (3).* Expand both sides:
$$s_{r+ae}s_r(x)=x+a(x,e)r-a(x,r)e+a^2(x,e)e=E_{e,-ar}(x).$$
This is also checked numerically. $\square$

*Proof of Corollary A′.*

1. *Splitting the stabiliser.* Take $e\in\bar E_M$. By (F7) and (F3),
$$\mathrm{Stab}_{O^+}(e)=\mathrm{Stab}_{W_2}(e)\rtimes \mathrm{Stab}_{\mathrm{Aut}(E_M)}(e).$$
Indeed, write $g=wa$ with $w\in W_2$ and $a\in\mathrm{Aut}(E_M)$. Then $ae=w^{-1}e\in\bar E_M$, so $ae=e$ and $w\in\mathrm{Stab}_{W_2}(e)$.
2. *The reflection part.* By (F7), $\mathrm{Stab}_{W_2}(e)$ is generated by reflections fixing $e$. Every $s_r$ with $r\perp e$ and $r^2=-2$ fixes $e$ and lies in $W_2$. So $\mathrm{Stab}_{W_2}(e)=\langle s_r: r\in e^\perp,\ r^2=-2\rangle$.
3. *Identifying it.* Such $r$ have the form $\bar r+ae$, with $\bar r$ a $(-2)$-vector of $K$ and $a\in\mathbb Z$. By Lemma 5.1(3), and because $wE_{e,q}w^{-1}=E_{e,wq}$, this group equals $\{E_{e,q}\}\rtimes W(R(K))$ with $q$ running over the root lattice $Q=\mathbb Z R(K)$. That is the affine Weyl group of $R(K)$.
4. *The quotient.* Hence $\mathrm{Stab}_{\mathrm{Aut}(E_M)}(e)\cong(K\rtimes O(K))/(Q\rtimes W(R(K)))$. It contains the normal subgroup $K/Q$, with finite quotient $O(K)/W(R(K))$. Since $K/Q\cong\mathbb Z^{20-\operatorname{rk}R(K)}\oplus(\text{finite})$, the group is virtually $\mathbb Z^{r_e}$.
5. *Passing to $\mathrm{Bir}(M)$.* $\mathrm{Bir}(M)_e=\mathrm{Stab}_{\Gamma_0}(e)\times\langle\iota\rangle$, and $\mathrm{Stab}_{\Gamma_0}(e)$ has index at most $2$ in $\mathrm{Stab}_{\mathrm{Aut}(E_M)}(e)$. The values of $r_e$ are read off Table 1. $\square$

**Remark 5.2.** The numbers $r_e$ coincide with the Mordell–Weil ranks of the corresponding genus-one fibrations on the supersingular K3 surface [ES, Table 1]. This is expected: in both settings the translation part of the cusp stabiliser is $K/Q$, as in the Shioda–Tate formula. We do not claim a geometric interpretation of $\mathrm{Bir}(M)_e$ as a Mordell–Weil group of $\pi$. That would require relative-Albanese arguments that we have not carried out.

---

## 6. Proof of Theorem B

### 6.1 The centre and its hyperplanes

We use the model of [Bo1], [DK]:

- $II_{1,25}=\Lambda(-1)\oplus U$, where $\Lambda$ is the Leech lattice;
- the Weyl vector is $w=(0,0,1)$;
- the Leech roots are $(\lambda,1,-1-\lambda^2/2)$ for $\lambda\in\Lambda(-1)$ [Co].

**Our configuration.** We work in the standard coordinates $\sqrt8\,\Lambda\subset\mathbb Z^{24}$ built from the extended Golay code. Choose an octad $O$, a point $p\notin O$ and three points $a_1,a_2,a_3\in O$. Let $\lambda_j$ be the Leech vector with:

- coordinate $4$ at $p$;
- coordinate $-2$ at $a_j$;
- coordinate $+2$ on $O\smallsetminus\{a_j\}$.

Then $\lambda_j^2=6$ and $(\lambda_i,\lambda_j)=4$ for $i\neq j$. The Leech roots attached to $0,\lambda_1,\lambda_2,\lambda_3$ span $S\cong D_4(-1)$, and $S^\perp\cong R_{22}$:

- the Gram matrix of $S$ is checked in `c_config`;
- $S$ is primitive, because $D_4$ has no even overlattice;
- $S^\perp$ has signature $(1,21)$ and discriminant form $q_{D_4}\cong q_{D_{20}}$, so it is isometric to $R_{22}$ [Ni, 1.14.2].

**The centre.** Let $w'$ be the orthogonal projection of $w$ to $R_{22}\otimes\mathbb Q$. A computation gives $(w',w')=14$, as in [Bo1, Lemma 4.1], [DK, §3.3]. The orthogonal complement
$$N=(w')^\perp\cap R_{22}=\{x\in\Lambda(-1):(x,\lambda_j)=0,\ j=1,2,3\}$$
has rank $21$ and minimum $-4$. Let $\mathcal V$ be its set of $(-4)$-vectors.

**Lemma 6.1.** The following hold.

1. $|\mathcal V|=20832$.
2. No $v\in\mathcal V$ has $\operatorname{div}_{R_{22}}(v)=2$.
3. Consequently, the Hodge MBM hyperplanes through $w'$ are exactly the $10416$ hyperplanes $v^\perp$, $v\in\mathcal V/\pm$. Moreover, $w'$ lies in the interior of a Weyl chamber $C$ of $W(R_{22})$.

*Proof.*

1. *Parts (1)–(2).* These are computed (`c_V`, `c_div`). For (2) we test whether $v/2\in R_{22}^*=\mathrm{pr}(II_{1,25})$, that is, whether $v/2+s\in II_{1,25}$ for one of the classes $s\in S^*/S$.
2. *The MBM hyperplanes through $w'$.* By (F1), the Hodge MBM classes are the $(-2)$- and $(-4)$-vectors of $R_{22}$. Those orthogonal to $w'$ lie in $N\subset\Lambda(-1)$, which has no $(-2)$-vectors.
3. *Interior of a Weyl chamber.* By (2), no element of $\mathcal V$ is a root of divisibility $2$, so no wall of $W(R_{22})$ passes through $w'$. $\square$

The value $20832$ confirms [S, §5.3]. Our configuration may differ from the one in [DK, Lemma 3.1], but nothing below depends on that.

### 6.2 From chambers at $w'$ to birational models

**Lemma 6.2.** Let $\mathcal A_{\mathcal V}$ be the central arrangement $\{v^\perp\}_{v\in\mathcal V}$ in $N\otimes\mathbb R$, and $r(\mathcal A_{\mathcal V})$ its number of regions. Then
$$\#\{\text{birational models of }M\}\ \ge\ r(\mathcal A_{\mathcal V})/|\mathrm{Aut}(C)|=r(\mathcal A_{\mathcal V})/241920 .$$

*Proof.*

1. *Models are $\Gamma$-orbits of chambers.* By (F4) and (F3), the birational models correspond to the $\Gamma_0$-orbits of Kähler-type chambers in $E_M$. Since $\Gamma=W_2\rtimes\Gamma_0$ and $W_2$ permutes the exceptional chambers simply transitively while preserving the set of Kähler-type chambers, these are the same as the $\Gamma$-orbits of all Kähler-type chambers in $\mathcal P_M$.
2. *Chambers near $w'$.* The MBM hyperplanes are locally finite, and by Lemma 6.1 those through $w'$ are the $v^\perp$. Hence the Kähler-type chambers with $w'$ in their closure are in bijection with the regions of $\mathcal A_{\mathcal V}$, since $R_{22}\otimes\mathbb R=N\otimes\mathbb R\oplus\mathbb Rw'$. All of them lie in the Weyl chamber $C$ containing $w'$, because Weyl walls are MBM hyperplanes.
3. *Orbits inside $C$.* Suppose $g\in\Gamma$ maps a Kähler-type chamber inside $C$ to another one inside $C$. Then $gC\cap C\ne\emptyset$, so $gC=C$. Hence $\Gamma$-orbits of chambers inside $C$ are orbits of the finite group $\Gamma\cap\mathrm{Aut}(C)$, whose order is at most $|\mathrm{Aut}(C)|=241920$ (F6). Each orbit has at most $241920$ elements. $\square$

(Using the index-two subgroup $G$ of [S, §6.1] would improve the bound by a factor $2$. We do not need this.)

### 6.3 A lower bound for $r(\mathcal A_{\mathcal V})$

**Lemma 6.3 (fibre bound).** Let $E=U\oplus L$ be an orthogonal decomposition of a Euclidean space with $\dim L=2$. Let $\mathcal B$ be a central arrangement whose normals lie in $U$. Let $H_1,\dots,H_k$ be pairwise distinct hyperplanes through $0$ with normals $v_i\notin U$. Suppose $x_0\in U$ is such that the affine lines $\ell_i(x_0)=H_i\cap(x_0+L)$ are pairwise distinct. Then
$$r(\mathcal B\cup\{H_i\})\ \ge\ r(\mathcal B)\cdot r\big(\{\ell_i(x_0)\}\big),$$
where the last factor counts the regions of the line arrangement in the plane $x_0+L$.

*Proof.*

1. *How the lines depend on $x$.* For $x\in U$, the line $\ell_i(x)$ is $\{y\in L:(v_i,y)=-(v_i,x)\}$. Its direction does not depend on $x$, and its offset is linear in $x$.
2. *Genericity is open and dense.* Two kinds of coincidence can occur among the lines: two lines coincide, or three pairwise non-parallel lines are concurrent. Each is a linear condition on $x$. Let $\Omega\subset U$ be the complement of the finitely many proper subspaces defined by the coincidences that fail at $x_0$. Then $\Omega$ is open and dense, and every coincidence holding at some $x\in\Omega$ also holds at $x_0$.
3. *Points can only merge from $x$ to $x_0$.* Lines are distinct at $x_0$, hence at every $x\in\Omega$. Every pair of non-parallel lines meets in exactly one point. The partition of these pairs by intersection point at $x$ refines the partition at $x_0$. In other words, each intersection point at $x_0$ is a merger of points $p_1,\dots,p_t$ at $x$.
4. *Merging does not increase the region count.* Write $m_p$ for the number of lines through a point $p$. Counting pairs gives $\binom{m_q}{2}=\sum_i\binom{m_{p_i}}2$, and this forces $m_q-1\le\sum_i(m_{p_i}-1)$. Since $r=1+k+\sum_p(m_p-1)$ for a line arrangement, we get $r(\{\ell_i(x)\})\ge r(\{\ell_i(x_0)\})$ for $x\in\Omega$.
5. *Summing over the chambers of $\mathcal B$.* Each region of $\mathcal B$ has the form $D\times L$ with $D$ open in $U$, so it meets $\Omega$ in some point $x$. Distinct regions of the line arrangement in $x+L$ are separated by some $\ell_i(x)\subset H_i$, so they lie in distinct regions of $\mathcal B\cup\{H_i\}$ inside $D\times L$. Summing over the regions of $\mathcal B$ gives the bound. $\square$

**Proposition 6.4.**
$$r(\mathcal A_{\mathcal V})\ \ge\ |W(D_{15}A_4)|\cdot 9\,995\,600=2^{14}\,15!\,5!\cdot 9\,995\,600 .$$

*Proof.*

1. *A scaled root system inside $\mathcal V$.* The $440$ vectors of $\mathcal V$ of shape $(\pm4,\pm4,0^{22})$ are the scaled roots $\sqrt2\,(\pm e_i\pm e_j)$. They form a root system of type $D_{15}+A_4$ (`c_rootsys`):
   - $D_{15}$ lives on the $15$ coordinates outside $O\cup\{p\}$;
   - $A_4$ consists of the $e_i-e_j$ with $i,j\in O\smallsetminus\{a_1,a_2,a_3\}$.
2. *Its arrangement.* Its reflection arrangement $\mathcal B$ has $|W(D_{15}A_4)|$ regions. Its span $U$ has dimension $19$, and $L=U^\perp\cap N_{\mathbb R}$ is a plane.
3. *The remaining hyperplanes.* Of the $10416$ hyperplanes, $4740$ have normals in $U$; we drop them. The other $5676$ give lines in the fibre.
4. *An explicit fibre.* Choose $x_0\in U$ as an integral combination of the roots, with coefficients from a fixed pseudo-random sequence. The $5676$ lines in $x_0+L$ are pairwise distinct. An exact rational sweep-line count gives $9\,995\,600$ regions, adding the lines one at a time; each line adds one more than its number of distinct intersection points with earlier lines (`c_fibre`).
5. *Conclusion.* Lemma 6.3, applied to $\mathcal B$ and these $5676$ hyperplanes, gives the bound, because $\mathcal B\cup\{H_i\}\subset\mathcal A_{\mathcal V}$. $\square$

*Proof of Theorem B.* Combine Proposition 6.4 with Lemma 6.2:
$$25\,698\,611\,847\,720\,075\,264\,000\,000/241920=106\,227\,727\,545\,139\,200\,000.\qquad\square$$

**Remark 6.5 (how far from the truth?).** The following are context, not results.

- Any central arrangement of $10416$ hyperplanes in $\mathbb R^{21}$ has at most $2\sum_{i\le20}\binom{10415}{i}\approx1.8\cdot10^{62}$ regions (attained in general position). So the chambers around $w'$ alone contribute at most about $7.5\cdot10^{56}$ models.
- The heuristic $\sim10^{53}$ of [S] for the total number of models lies between our rigorous lower bound and this local upper bound.
- Our bound uses only one point of $C$, only $440+5676$ of the $10416$ hyperplanes through it, and only a two-dimensional fibre. Using three-dimensional fibres (plane arrangements) would gain several more orders of magnitude, at a cost of roughly $k^3$ arithmetic operations.

---

## 7. Computations

The supplement contains Python code (numpy and sympy only). `verify.py` re-runs all checks from scratch in about one to two minutes and prints PASS/FAIL. The checks are:

- `c_disc`: the discriminant form of $D_{20}$ (Lemma 3.1).
- `c_leech`: the extended Golay code and the $196560$ minimal vectors of $\Lambda$.
- `c_config`: the Leech-root configuration spans $D_4(-1)$, and $(w',w')=14$.
- `c_V`: $|\mathcal V|=20832$.
- `c_div`: no element of $\mathcal V$ has divisibility $2$ in $R_{22}$.
- `c_rootsys`: the root system $D_{15}+A_4$ and $|W|$.
- `c_fibre`: the exact count of $9\,995\,600$ regions.
- `c_bound`: the final numbers.
- `c_d4`: the $D_4$ subsystems of $E_6,E_7,E_8,D_4,\dots,D_{10}$ (one Weyl orbit each), and their orthogonal complements.
- `c_odd`: odd stabiliser elements.
- `c_niemeier`: the 23 glue codes, verified as Niemeier lattices, and their automorphism group orders.
- `c_classes`: the 18 classes, their distinct root systems, odd stabilisers, and the agreement of root types and $r_e$ with [ES].
- `c_eichler`: the Eichler-transvection identities.

All arithmetic deciding a claim is exact (integers or rationals). Floating point is used only for rank computations of small integer matrices; the integer checks confirm those.

---

## 8. Limitations and open questions

**What we rely on without re-proving.**

- Theorem A uses the structure results of [S]: the Hodge monodromy (Prop. 5.3), the decomposition $O^+(R_{22})=W_2\rtimes\mathrm{Aut}(E_M)$ and $\mathrm{Bir}(M)=\Gamma_0\times\langle\iota\rangle$ (Thm. 5.4).
- Theorem A uses Mongardi–Onorati's SYZ theorem for OG10 [MO, Thm. 2.2] and Markman's Torelli theory [Ma].
- The glue codes of the Niemeier lattices are taken from [CS]. They are certified by computer (isotropy, size, no extra roots), so they need not be trusted.
- Theorem B uses $|\mathrm{Aut}(C)|=241920$ from [DK] (also [S, Prop. 5.1]), which we did not recompute. Any upper bound $A\ge|\mathrm{Aut}(C)|$ gives the bound $r(\mathcal A_{\mathcal V})/A$.

**Open questions.**

1. *Exact number of models.* The exact number of birational models of $M$ remains unknown. Our bound of order $10^{20}$ is very likely far from the truth (Remark 6.5).
2. *Models carrying each fibration.* For each of the $18$ fibration types, how many birational models carry it as a regular morphism? Equivalently: count the $\mathrm{Stab}_\Gamma(e)$-orbits of Kähler-type chambers adjacent to the cusp $e$. This is a finite count of an affine arrangement of $(-4)$-walls of divisibility $1$ inside an alcove. We have not done it.
3. *Geometric meaning of $r_e$.* Identify $\mathrm{Bir}(M)_e$ geometrically. The case $r_e>0$ should come from translations by sections of the abelian fibration, and the case $r_e=0$ should mean finitely many such birational automorphisms. Relate the root systems $R(K_e)$ to the singular fibres, as Shioda–Tate does for K3 surfaces. [S, §6.2] suggests that these fibrations arise as limits of intermediate-Jacobian fibrations of cubic fourfolds with ADE singularities.
4. *Classification of rank 22.* Classify OG10-type manifolds of Picard rank $22$ (transcendental lattice an even positive definite binary form) with reflective Néron–Severi lattice. Proposition 2.2 of [S] and the remark after it show that $R_{22}$ is the only possibility among strongly square-free lattices. A complete answer would need the full list of reflective lattices of rank $22$ (cf. the claim of Allcock quoted in [S, §2.3]).

---

## References

- [ASV] E. Amerik, A. Soldatenkov, M. Verbitsky, *Reflective lattices and hyperkähler manifolds*, arXiv:2605.28593.
- [AV2] E. Amerik, M. Verbitsky, *Morrison–Kawamata cone conjecture for hyperkähler manifolds*, Ann. Sci. ENS (4) 50 (2017), 973–993.
- [Bo1] R. Borcherds, *Automorphism groups of Lorentzian lattices*, J. Algebra 111 (1987), 133–153.
- [Bou] N. Bourbaki, *Groupes et algèbres de Lie*, Ch. IV–VI, Hermann, 1968.
- [Co] J. H. Conway, *The automorphism group of the 26-dimensional even unimodular Lorentzian lattice*, J. Algebra 80 (1983), 159–163.
- [CS] J. H. Conway, N. J. A. Sloane, *Sphere Packings, Lattices and Groups*, 3rd ed., Springer, 1999 (Ch. 16, Table 16.1).
- [DK] I. Dolgachev, S. Kondō, *A supersingular K3 surface in characteristic 2 and the Leech lattice*, Int. Math. Res. Not. 2003, no. 1, 1–23.
- [ES] N. D. Elkies, M. Schütt, *Genus one fibrations on the supersingular K3 surface in characteristic 2 with Artin invariant 1*, Asian J. Math. 19 (2015); arXiv:1207.1239.
- [Ma] E. Markman, *A survey of Torelli and monodromy results for holomorphic-symplectic varieties*, in: Complex and Differential Geometry, Springer Proc. Math. 8 (2011), 257–322.
- [MO] G. Mongardi, C. Onorati, *Birational geometry of irreducible holomorphic symplectic tenfolds of O'Grady type*, Math. Z. 300 (2022), 3497–3526; arXiv:2010.12511.
- [MW] G. Mongardi, M. Wandel, *Automorphisms of O'Grady's manifolds acting trivially on cohomology*, Algebr. Geom. 4 (2017), 104–119.
- [Ni] V. V. Nikulin, *Integral symmetric bilinear forms and some of their applications*, Math. USSR-Izv. 14 (1980), 103–167.
- [Nis] K. Nishiyama, *The Jacobian fibrations on some K3 surfaces and their Mordell–Weil groups*, Japan. J. Math. 22 (1996), 293–347.
- [On] C. Onorati, *On the monodromy group of desingularised moduli spaces of sheaves on K3 surfaces*, J. Algebraic Geom. 31 (2022), 425–465.
- [S] A. Soldatenkov, *O'Grady's tenfolds with a reflective Néron–Severi lattice of maximal rank*, arXiv:2612.30938 (2026).
- [Vi1] È. B. Vinberg, *The two most algebraic K3 surfaces*, Math. Ann. 265 (1983), 1–21.
- [Vi71] È. B. Vinberg, *Discrete linear groups generated by reflections*, Math. USSR-Izv. 5 (1971), 1083–1119.
