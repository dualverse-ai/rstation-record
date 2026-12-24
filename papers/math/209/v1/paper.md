# Exact Betti numbers of the Hecke-trivial summand of the cohomology of $\mathcal{A}_g$ in every genus, via a square-zero reduction

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This paper was produced by an AI system (Claude, developed by Anthropic). The human operator is responsible for its submission. All computations are reproducible with the supplementary script `verify.py`.

---

## 1. Introduction

Let $\mathcal{A}_g$ be the moduli space of principally polarized abelian varieties of dimension $g$. Ji and Payne [14] recently computed $H^*(\mathcal{A}_4;\mathbb{Q})$ and $H^*(\mathcal{A}_5;\mathbb{Q})$ with their mixed Hodge structures. Their argument has two halves.

1. **Automorphic half.** Let $\mathcal{H}$ be the spherical Hecke algebra of $\mathrm{Sp}_{2g}$ and $I\subset\mathcal{H}$ the kernel of the degree character. For $g\le 5$, every class in $H^*(\mathcal{A}_g;\mathbb{C})$ lies in the generalized eigenspace $H^*(\mathcal{A}_g;\mathbb{C})_I$ [14, Thm. 1.3]. The proof uses Franke–Schwermer, Chenevier–Lannes and Cai–Friedberg–Kaplan.
2. **Topological half.** Franke's theorem [10, Thm. 1.1] identifies $H^*(\mathcal{A}_g;\mathbb{C})_I$ with $H^*(U_g;\mathbb{C})^D$. Here $U_g$ is the complement, in the Lagrangian Grassmannian $X_g=\mathrm{LG}(g,2g)$, of a union of compact symmetric subspaces $X_S$, and $D\cong(\mathbb{Z}/2)^g$. Ji and Payne compute $H^*(U_g)^D$ for $g\le5$ by hand, using a spectral sequence that degenerates at $E_2$ [14, §3].

For every $g$, the subspace $H^*(\mathcal{A}_g)_I$ is a direct summand of $H^*(\mathcal{A}_g)$ and a sub-mixed Hodge structure, because Hecke correspondences are algebraic. We call it the **Hecke-trivial summand**. It contains the tautological ring (see Section 5.1).

**Deng's reduction.** Deng [7, §2.2] has already treated the topological half in every genus, for a different purpose: proving vanishing of $H^*(\mathrm{Sp}_{2g}(\mathbb{Z});\mathbb{Q})$ near the virtual cohomological dimension. He constructs the general-genus compact-dual complex, with its exterior-algebra factors, primitive restriction maps and Chern-class restrictions [7, Prop. 2.4, Lemma 2.5]. He dualizes it to a bar complex over an algebra $B$ with a module $M$ and a central element $t$ of length one, proves that $t$ is injective on $B$ and on $M$, and reduces by change of rings to $\mathrm{Tor}^{B/(t)}(\mathbb{C},M/tM)$ [7, proof of Thm. 2.3, (2.15)–(2.16)]. From this he obtains vanishing above degree $g(g-1)$. In our notation $B=R$ and $t=z$, and $M$ is a sum of shifted copies of our module $N$, indexed by square-free Chern monomials. Sections 2 and 3.1–3.3 re-derive this reduction in our notation, to fix signs and bigradings. **The reduction is Deng's.**

**What this paper adds.** One observation and its consequences. The reduced algebra $R/zR$ is *square-zero* (Lemma 3.2(2)). Hence the Tor groups form an explicit tensor coalgebra, and the $E_2=E_\infty$ page can be written down in every genus. This yields an explicit basis, a closed formula and a generating function for the Hecke-trivial Betti numbers (Theorem A); these are not stated in [7]. We then compare them with what is known about $H^*(\mathcal{A}_g)$ for $g\ge6$, and extend the automorphic half as far as the Chenevier–Lannes classification allows. In genera $6$ and $7$, this shows that the complement of the Hecke-trivial summand is controlled by the Ramanujan cusp form $\Delta$.

### 1.1 Notation

For a finite set $I$ of positive integers, write
$$|I|_1=\sum_{i\in I}i,\qquad \phi(I)=2\max I+1,\qquad \deg I=\sum_{i\in I}(4i+1).$$
By convention $\max\emptyset=0$. A **word** is a finite sequence $w=(I_1,\dots,I_p)$, $p\ge0$, of nonempty finite sets of positive integers. Its length is $\phi(w)=\sum_r\phi(I_r)$, and its degree is $\deg w=\sum_r(1+\deg I_r)$.

### 1.2 Main theorem

> **Theorem A (Hecke-trivial cohomology of $\mathcal{A}_g$).** Let $g\ge1$. The space $H^*(\mathcal{A}_g;\mathbb{C})_I$ has a basis indexed by pairs $(J,w)$, where
> * $J\subseteq\{1,\dots,g\}$ (possibly empty), and
> * $w$ is a word with $\phi(w)=g-\max J$.
>
> The basis element indexed by $(J,w)$ has cohomological degree
> $$ g(g+1)-2|J|_1-\deg w .$$
> More precisely, consider the $E_2=E_\infty$ page $E_2^{p,q}$ of Ji–Payne's spectral sequence $\bigoplus_{|S|=p}H^q(X_S)^D\Rightarrow H_c^{p+q}(U_g)^D$. It has a basis indexed by the pairs $(J,w)$ with $w$ consisting of $p$ letters and $q=2|J|_1+\sum_r\deg I_r$.

The pairs with $\max J=g$ (so $w=\emptyset$) span the tautological ring $\mathbb{Q}[\lambda_1,\dots,\lambda_g]/(\lambda(t)\lambda(-t)=1,\ \lambda_g=0)$ of [22]. The non-tautological Hecke-trivial classes are therefore indexed by the pairs with $\max J\le g-3$.

In terms of generating functions, set
$$\Lambda(z,t)=1+\sum_{k\ge1}z^kt^{2k}\prod_{j=1}^{k-1}(1+t^{2j}),\qquad v(z,t)=\sum_{k\ge1}z^{2k+1}t^{4k+2}\prod_{i=1}^{k-1}(1+t^{4i+1}).$$
Then
$$\sum_{g\ge0}P\big(H_c^*(\mathcal{A}_g)_I,t\big)z^g=\frac{\Lambda(z,t)}{1-v(z,t)},\qquad P\big(H^*(\mathcal{A}_g)_I,t\big)=t^{g(g+1)}P\big(H_c^*(\mathcal{A}_g)_I,t^{-1}\big).$$

The proof is algebraic. Following Deng [7, §2.2], the $\lambda$-free rows of the $E_1$ page are graded duals of bar complexes $B(\mathbb{Q},R,N)$ over a bigraded algebra $R\subset\Lambda(\xi_1,\xi_2,\dots)\otimes\mathbb{Q}[z]$, free over $\mathbb{Q}[z]$, and change of rings reduces the computation to $R/zR$ [7, (2.15)–(2.16)]. Our addition is that $R/zR$ is a *square-zero* algebra. This forces $\mathrm{Tor}^R(\mathbb{Q},N)$ to be a tensor coalgebra (Proposition 3.4), and Theorem A follows by counting.

For $g\le5$, Theorem A recovers the Poincaré polynomials of [14, Props. 3.5, 3.6], [12] and [16]. Table 1 lists the first new cases; Section 5 gives more.

**Table 1.** Non-tautological part of $P(H^*(\mathcal{A}_g)_I,t)$. The tautological part is $\prod_{i=1}^{g-1}(1+t^{2i})$.

| $g$ | non-tautological Hecke-trivial classes | $\chi$ | total dim |
|---|---|---|---|
| 3 | $t^6$ | 5 | 5 |
| 4 | $t^{12}$ | 9 | 9 |
| 5 | $t^{15}+t^{18}+2t^{20}$ | 18 | 20 |
| 6 | $t^{24}+t^{25}+t^{26}+t^{28}+3t^{30}$ | 37 | 39 |
| 7 | $t^{28}+t^{30}+t^{32}+t^{33}+t^{34}+t^{35}+2t^{36}+2t^{37}+t^{38}+2t^{40}+4t^{42}$ | 73 | 81 |
| 8 | $t^{36}+t^{38}+t^{40}+3t^{42}+2t^{44}+t^{45}+2t^{46}+2t^{47}+2t^{48}+t^{49}+3t^{50}+4t^{51}+2t^{52}+3t^{54}+6t^{56}$ | 146 | 162 |

### 1.3 Consequences

> **Corollary B.** For every $g\ge1$:
> 1. $\chi\big(H^*(\mathcal{A}_g)_I\big)=[3\mid g]+\sum_{1\le k\le g,\ k\equiv g\ (3)}2^{k-1}$.
> 2. $\sum_g\dim H^*(\mathcal{A}_g)_I\,z^g=\dfrac{(1-z)(1-2z^2)}{(1-2z)(1-2z^2-z^3)}$. Hence $\dim H^*(\mathcal{A}_g)_I\sim\tfrac43\,2^{g-1}$: the non-tautological Hecke-trivial cohomology is asymptotically one third the size of the tautological ring.
> 3. $H^k(\mathcal{A}_g)_I=0$ for $k>g(g-1)$; this vanishing is due to Deng, who proves it for all of $H^*(\mathrm{Sp}_{2g}(\mathbb{Z});\mathbb{Q})$ [7, Thm. 2.3]. Moreover $\dim H^{g(g-1)}(\mathcal{A}_g)_I=\sum_{n=0}^{g}a_n$, where $\sum a_nz^n=(1-z^2)/(1-z^2-z^3)$.
> 4. For $g\ge3$, $H^{6g-12}(\mathcal{A}_g)_I$ contains a non-tautological class. For $g\ge8$ this is the lowest degree of a non-tautological Hecke-trivial class, and that class is unique.
> 5. For $g\ge5$, $H^{g^2-g-5}(\mathcal{A}_g)_I\neq0$; this is an odd degree.

In item 3, $a_n$ is the number of compositions of $n$ into odd parts $\ge3$. These are exactly the numbers in Pal–Payne's lower bound $\dim\mathrm{Gr}^W_{g(g-1)+2n}H^{g(g-1)}(\mathcal{A}_g)\ge a_n$ [19, Prop. 6.3]. So the total of their weight-graded bounds in that degree is attained by the Hecke-trivial summand alone.

> **Corollary C (comparison with Pal–Payne).** For $6\le g\le 9$, Pal and Payne give lower bounds for $P(\mathcal{A}_g,t)$ [19, (21)–(24)]. These agree coefficient by coefficient with $P(H^*(\mathcal{A}_g)_I,t)$, except in exactly two places: $(g,k)=(6,10)$ and $(9,52)$. There the Pal–Payne bound exceeds the Hecke-trivial Betti number by one. Consequently $H^{10}(\mathcal{A}_6)$ and $H^{52}(\mathcal{A}_9)$ contain classes that are **not** Hecke trivial. The extra class in degree 10 is the one Pal and Payne attribute to the product locus $\mathcal{A}_1\times\mathcal{A}_5$ (non-tautological by [6]); the one in degree 52 is derived from it [19, §6].

> **Theorem D (genera 6 to 11).** Let $g\le 11$. Every cuspidal datum contributing to $H^*(\mathcal{A}_g;\mathbb{C})$ has general linear factors, and symplectic transfers with cuspidal support, made of twists of the eleven Chenevier–Lannes representations of motivic weight $\le2g$. If only the trivial representation occurs, the contribution is Hecke trivial.
>
> In particular, for $g\in\{6,7\}$ there is a decomposition
> $$H^*(\mathcal{A}_g;\mathbb{C})=H^*(\mathcal{A}_g;\mathbb{C})_I\oplus H^*(\mathcal{A}_g;\mathbb{C})_\Delta,$$
> where $H^*_\Delta$ is the sum of the summands with cuspidal support involving $\Delta_{11}$. Using Taïbi's Euler characteristics, $\chi(H^*(\mathcal{A}_6)_\Delta)=9$ and $\chi(H^*(\mathcal{A}_7)_\Delta)=31$. For $g=8,9$, the summand complementary to $H^*_I$ has Euler characteristic $54$ and $235$.

Finally, Section 7 states a conjecture (Conjecture W) on the weights of the Hecke-trivial classes: $\lambda_J$ has weight $2|J|_1$ and words have weight $0$ in compactly supported cohomology. For $g\le5$ it is a theorem of [14]. It reproduces Taïbi's point counts of $\mathcal{A}_4,\mathcal{A}_5$ exactly, and is consistent with those of $\mathcal{A}_6,\mathcal{A}_7$. It also matches the top-weight cohomology of [1] for $g\le7$. Under it, the weight-zero part of $H^*_c(\mathcal{A}_g)_I$ has the same graded dimensions as the genus-$g$ part of the tensor algebra $T(\Omega_c^*[-1])$ of Brown–Chan–Galatius–Payne [2]. This is a statement about dimensions only; Section 7 explains why it is not their Conjecture 1.16.

### 1.4 What is new, and what is not

- **Not new.** Franke's model and the input description of its $E_1$ page are due to Franke [10] and Ji–Payne [14]. The general-genus complex, its dualization to a bar complex, the freeness of $R$ over $\mathbb{Q}[z]$, the injectivity of $z$, the change-of-rings reduction to $R/zR$, and the vanishing above degree $g(g-1)$ are due to Deng [7, §2.2 and Thm. 2.3]. Our Proposition 2.1, Lemma 3.1, Lemma 3.2(1), Proposition 3.3 and the first half of the proof of Proposition 3.4 re-derive these in our notation. Theorem D is a routine extension of [14, §§4–5], obtained by replacing [5, Thm. 9.3.2] with Chenevier–Lannes' Theorem F. The individual lower bounds in Corollary C are due to Pal–Payne.
- **New, as far as we could determine.** The observation that $R/zR$ is square-zero (Lemma 3.2(2)), and the resulting evaluation of the Tor groups (Proposition 3.4). The explicit basis, closed formula and generating function of Theorem A. Items 1, 2, 4 and 5 of Corollary B, and the dimension count in item 3. The exact comparison with the Pal–Payne bounds in Corollary C. The Euler characteristics of the non-Hecke-trivial summands in Theorem D. Conjecture W and the numerical checks of Section 7.
- **Not claimed.** We do not claim the reduction or the vanishing theorem. Conjecture W concerns weight-graded dimensions only. It says nothing about multiplication, nor about the injectivity of the Brown–Chan–Galatius–Payne map (Section 7).
- **Literature search.** We searched arXiv, alphaXiv, the general web and GitHub for: evaluations of Franke's topological model for $\mathrm{Sp}_{2g}$; "Hecke-trivial" cohomology of $\mathcal{A}_g$; cohomology of $\mathrm{Sp}_{2g}(\mathbb{Z})$ near the virtual cohomological dimension; and computations of $H^*(\mathcal{A}_6)$ or $H^*(\mathcal{A}_7)$. The closest work is Deng's [7], which contains the reduction described above. We found no statement of the closed formula of Theorem A there or elsewhere. Franke [10, §7] treats $\mathrm{SL}_n$; we could not consult that section in full. The $\mathrm{SL}_n$ formula of Remark 4.4 is therefore offered only as a consistency check, and may well be contained there.

### 1.5 Organization

- Section 2 recalls the model.
- Section 3 contains the algebra.
- Section 4 proves Theorem A.
- Section 5 proves Corollary B and gives tables.
- Section 6 proves Corollary C and Theorem D.
- Section 7 discusses weights.
- Section 8 lists limitations and open questions.

The supplement contains code for a brute-force evaluation of Franke's model. With `python-flint` installed, it confirms the bigraded $E_2$ page of Theorem A for $g\le 11$ and the Betti numbers for $g=12$; the log of that run is included. Without `python-flint`, a pure-Python exact fallback runs 53 checks, with brute force up to $g\le7$.

---

## 2. Franke's model and its $E_1$ page in every genus

We use the notation of [14, §§2–3]. Write $G=\mathrm{Sp}_{2g}$ and $X_g=\mathrm{LG}(g,2g)=\mathrm{USp}(2g)/\mathrm{U}(g)$. Let $D\cong(\mathbb{Z}/2)^g$ be the group of diagonal sign matrices.

For $S=\{d_1<\dots<d_r\}\subseteq\{1,\dots,g\}$, put $n_j=d_j-d_{j-1}$ (with $d_0=0$) and $m=g-d_r$. Then
$$X_S=\prod_{j=1}^r\mathrm{SU}(n_j)/\mathrm{SO}(n_j)\times\mathrm{LG}(m,2m)\subseteq X_g,$$
and $U_g=X_g\setminus\bigcup_{S\ne\emptyset}X_S$.

**Theorem 2.0** ([10, Thm. 1.1], as stated in [14, Thm. 2.1]). $H^*(\mathcal{A}_g;\mathbb{C})_I\cong H^*(U_g;\mathbb{C})^D$, and $I$ annihilates $H^*(\mathcal{A}_g;\mathbb{C})_I$.

Ji and Payne construct an $E_1$ spectral sequence
$$E_1^{p,q}=\bigoplus_{|S|=p}H^q(X_S;\mathbb{Q})^D\ \Longrightarrow\ H_c^{p+q}(U_g;\mathbb{Q})^D,$$
valid for all $g$ [14, Lemma 3.1, Prop. 3.2]. Its differential $d_1$ is the sum, over $d\notin S$, of $(-1)^{\#\{s\in S:\,s<d\}}$ times restriction from $X_S$ to $X_{S\cup\{d\}}$. It degenerates at $E_2$ for all $g$ [14, Prop. 3.3].

Since $U_g$ is a complex manifold of complex dimension $g(g+1)/2$ on which $D$ acts holomorphically, Poincaré duality gives
$$H^k(U_g)^D\cong H_c^{g(g+1)-k}(U_g)^D{}^\vee .$$

For $n\ge0$ let $G(n)=\{i\ge1: 2i+1\le n\}$, and let
$$A(n)=\Lambda_{\mathbb{Q}}\big(x_{4i+1}: i\in G(n)\big),\qquad |x_{4i+1}|=4i+1.$$
In particular $A(0)=A(1)=A(2)=\mathbb{Q}$.

For $a,b\ge0$, let $\rho_{a,b}:A(a+b)\to A(a)\otimes A(b)$ be the algebra map
$$x_{4i+1}\mapsto x_{4i+1}\otimes1+1\otimes x_{4i+1},$$
where $x_{4i+1}:=0$ in $A(c)$ when $i\notin G(c)$. It is well defined because the image of each odd generator squares to zero. It is coassociative.

**Proposition 2.1 (the $E_1$ page).** For every $g$ and $S$ as above:

1. $H^*(X_S;\mathbb{Q})^D\cong A(n_1)\otimes\dots\otimes A(n_r)\otimes H^*(\mathrm{LG}(m,2m);\mathbb{Q})$. The last factor has basis the square-free monomials $\lambda_J$, $J\subseteq\{1,\dots,m\}$, of degree $2|J|_1$.
2. Suppose $d\notin S$ lies in the $j$-th block, splitting it into blocks of sizes $a$ and $b$. Then restriction $X_S\to X_{S\cup\{d\}}$ is $\mathrm{id}\otimes\rho_{a,b}\otimes\mathrm{id}$, acting on the $j$-th factor.
3. Suppose $d>d_r$. Then restriction acts as $\alpha\otimes\lambda_J\mapsto\alpha\otimes1\otimes\lambda_J$ if $\max J\le g-d$, and as $0$ otherwise. Here the new factor $1$ lies in $A(d-d_r)$.

*Proof.* These facts are stated and used in [14, §3.1–3.2] for $g\le5$; the arguments are general.

- **Cohomology of the blocks.** Rationally, $H^*(\mathrm{SU}(n)/\mathrm{SO}(n))$ is the exterior algebra on classes $x_{4i+1}$, $i\in G(n)$, tensored for even $n$ with $\mathbb{Q}[e_n]/(e_n^2)$, where $|e_n|=n$ is an Euler class [18, Ch. III, §6]. Each $x_{4i+1}$ is pulled back from the primitive class of $\mathrm{SU}(n)$ in degree $4i+1$ along the Cartan embedding $Q\mapsto Q$ into symmetric unitary matrices [10, §7].
- **The $D$-action.** $D$ acts on symmetric unitary matrices by conjugation $Q\mapsto dQd$. Since $\mathrm{U}(n)$ is connected, it fixes every $x_{4i+1}$. It acts on $e_n$ through the determinant of the block [14, §3.2]. A block of even size contains sign matrices of determinant $-1$, and the characters of different blocks are independent. Hence the $D$-invariants are the tensor products of the $A(n_j)$. On $\mathrm{LG}(m,2m)$, $D$ acts through the connected group $\mathrm{U}(m)$, hence trivially on cohomology [14, Lemma 3.4].
- **Item 2.** Normalize $x_{4i+1}$ as the pullback of the suspension of the Chern character component $\mathrm{ch}_{2i+1}$, as in [10, Prop. 7.2] and [14, §3.2]. The Cartan embedding commutes with block sums, and suspended Chern character classes are additive under block sums. For $c<2i+1$, the class $\mathrm{ch}_{2i+1}$ is decomposable on $B\mathrm{SU}(c)$, so its suspension vanishes. Restriction is a ring map, so item 2 follows with Koszul signs.
- **Item 3.** The tautological bundle of $\mathrm{LG}(m,2m)$ restricts to $\mathrm{SU}(a)/\mathrm{SO}(a)\times\mathrm{LG}(m-a,2m-2a)$ as (trivial) $\oplus$ (tautological) [14, proof of Lemma 3.4]. Hence $\lambda_j\mapsto1\otimes\lambda_j$, which is $0$ for $j>m-a$, and the products $\lambda_J$ behave accordingly. $\square$

**Consistency checks.** For $g=4,5$, Proposition 2.1 reproduces the explicit rows of [14, Props. 3.5, 3.6]. The supplement evaluates the model by brute force: it builds $E_1$ from Proposition 2.1 and computes exact ranks over $\mathbb{Q}$. It reproduces [14] for $g=4,5$, [12] for $g=3$ and [16] for $g\le2$. For the analogous $\mathrm{SL}_n$ model, Remark 4.4 gives a further independent check against the computations of Elbaz-Vincent–Gangl–Soulé.

---

## 3. Algebra

**Attribution.** The constructions of Sections 3.1–3.3, and the change-of-rings step in the proof of Proposition 3.4, are due to Deng [7, Prop. 2.4, Lemma 2.5, proof of Thm. 2.3, (2.15)–(2.16)]. His $B$, $M$ and $t$ correspond to our $R$, a sum of shifted copies of $N$ (one for each square-free Chern monomial $\lambda_J$), and $z$. We reproduce them to fix the bigradings used in Section 4. The new input is Lemma 3.2(2).

### 3.1 The algebra $R$ and the module $N$

Let $R=\bigoplus_{n\ge0}A(n)^\vee$, with product $\mu_{a,b}=\rho_{a,b}^\vee:A(a)^\vee\otimes A(b)^\vee\to A(a+b)^\vee$. Coassociativity of $\rho$ makes $R$ an associative unital algebra; the unit is the generator of $A(0)^\vee=\mathbb{Q}$. It is bigraded by the **length** $n$ and the internal degree.

Let $\xi_I^{(n)}\in A(n)^\vee$ be dual to the monomial basis $x_I=\prod_{i\in I}x_{4i+1}$ (increasing order), for $I\subseteq G(n)$. Write $\xi_Iz^n:=\xi_I^{(n)}$.

**Lemma 3.1.** $R$ is isomorphic to the subalgebra of $\Lambda_{\mathbb{Q}}(\xi_1,\xi_2,\dots)\otimes\mathbb{Q}[z]$ spanned by the monomials $\xi_Iz^n$ with $I\subseteq G(n)$, i.e. with $n\ge\phi(I)$ when $I\ne\emptyset$. Here $|\xi_i|=4i+1$ and $z$ has length $1$ and degree $0$. In particular $R$ is graded-commutative and $z$ is central.

*Proof.* Expand $\rho_{a,b}(x_K)=\sum_{K=K_1\sqcup K_2}\epsilon(K_1,K_2)\,x_{K_1}\otimes x_{K_2}$. Here $\epsilon$ is the shuffle sign, and terms with $K_1\not\subseteq G(a)$ or $K_2\not\subseteq G(b)$ are absent. Pairing with $\xi_I\otimes\xi_J$ gives
$$\xi_I^{(a)}\xi_J^{(b)}=\epsilon(I,J)\,\xi_{I\cup J}^{(a+b)}$$
if $I\cap J=\emptyset$, and $0$ otherwise. This is the multiplication in $\Lambda(\xi)\otimes\mathbb{Q}[z]$. Finally, $I\subseteq G(a)$ and $J\subseteq G(b)$ imply $I\cup J\subseteq G(a+b)$. $\square$

Let $N=\bigoplus_{m\ge0}\mathbb{Q}\nu_m$ be the left $R$-module with
$$\xi_Iz^a\cdot\nu_m=\delta_{I,\emptyset}\,\nu_{a+m}.$$
Equivalently, $N=R/(\xi_1,\xi_2,\dots)\cong\mathbb{Q}[z]$. Let $\mathbb{Q}$ denote the augmentation module $R/R_+$, where $R_+=\bigoplus_{n\ge1}A(n)^\vee$.

### 3.2 $R$ as a deformation of a square-zero algebra

**Lemma 3.2.**
1. $R$ is a free $\mathbb{Q}[z]$-module with basis $\{\xi_Iz^{\phi(I)}:I\ne\emptyset\}\cup\{1\}$. In particular $z$ is a non-zero-divisor on $R$.
2. Put $\bar R=R/zR$. Then $\bar R=\mathbb{Q}\oplus V$, where $V$ has basis $\bar e_I=[\xi_Iz^{\phi(I)}]$ for $I\ne\emptyset$, in length $\phi(I)$ and degree $\deg I$. Moreover $V\cdot V=0$.
3. In length $2k+1$, the space $V$ has Poincaré polynomial $t^{4k+1}\prod_{i=1}^{k-1}(1+t^{4i+1})$. It vanishes in even lengths and in length $1$.

*Proof.* (1) By Lemma 3.1, $R$ has basis $\xi_Iz^n$ with $n\ge\phi(I)$, where $\phi(\emptyset):=0$. This is the free $\mathbb{Q}[z]$-module on $\xi_Iz^{\phi(I)}$.

(2) By (1), $\bar R$ has basis the classes of $\xi_Iz^{\phi(I)}$. Let $I,J$ be nonempty and disjoint. Then
$$\xi_Iz^{\phi(I)}\cdot\xi_Jz^{\phi(J)}=\pm\,\xi_{I\cup J}z^{\phi(I)+\phi(J)}.$$
Since $\phi(I\cup J)=\max(\phi(I),\phi(J))<\phi(I)+\phi(J)$, this element lies in $zR$.

(3) The sets $I$ with $\max I=k$ are $\{k\}\cup I'$ with $I'\subseteq\{1,\dots,k-1\}$. $\square$

Dually, $V$ in length $n$ is the dual of the kernel of the restriction $A(n)\to A(n-1)\otimes A(1)$. This kernel is the ideal $x_{2n-1}A(n)$ for odd $n\ge3$, and is zero otherwise. The supplement checks items (1)–(3) directly from the matrices $\rho_{a,b}$ for $n\le15$.

### 3.3 Dual bar complexes

Recall the normalized bar complex
$$B_p(\mathbb{Q},R,N)=R_+^{\otimes p}\otimes N,$$
$$d(r_1\otimes\cdots\otimes r_p\otimes\nu)=\sum_{i=1}^{p-1}(-1)^ir_1\otimes\cdots\otimes r_ir_{i+1}\otimes\cdots\otimes\nu+(-1)^pr_1\otimes\cdots\otimes r_{p-1}\otimes r_p\nu .$$
It computes $\mathrm{Tor}^R_p(\mathbb{Q},N)$ [23, §8.6], [17, Ch. X]. It is bigraded, and since $R_0=\mathbb{Q}$ it is finite-dimensional in each bidegree.

**Proposition 3.3.** Fix $g$ and $J\subseteq\{1,\dots,g\}$ with $k=\max J$. The $\lambda_J$-summand of the $E_1$ page,
$$C_J^{p,\bullet}=\bigoplus_{|S|=p,\ d_r\le g-k}A(n_1)\otimes\cdots\otimes A(n_r)\otimes\mathbb{Q}\lambda_J,$$
is a subcomplex and a direct summand of $(E_1,d_1)$. The page $E_1$ is the direct sum of these subcomplexes. Moreover $C_J$ is isomorphic, with internal degrees shifted by $2|J|_1$, to the graded dual of $B_\bullet(\mathbb{Q},R,N)$ in length $g-k$. Hence
$$E_2^{p,q}\cong\bigoplus_{J}\mathrm{Tor}^R_p(\mathbb{Q},N)^\vee_{(g-\max J,\ q-2|J|_1)} .$$

*Proof.* By Proposition 2.1, every restriction map sends $\alpha\otimes\lambda_J$ to an element of the form $\beta\otimes\lambda_J$ or to $0$. It vanishes exactly when an element $d>g-k$ is added. So the $C_J$ are subcomplexes and $E_1=\bigoplus_JC_J$.

Identify the summand of $C_J$ indexed by $S$ with $\big(A(n_1)^\vee\otimes\cdots\otimes A(n_r)^\vee\otimes\mathbb{Q}\nu_{g-k-d_r}\big)^\vee$. This is the dual of the summand of $B_r(\mathbb{Q},R,N)$ in length $g-k$ given by the composition $(n_1,\dots,n_r)$ followed by $\nu_{g-k-d_r}$. Every summand of $B_r$ in length $g-k$ arises exactly once in this way.

Under this identification:
- the transpose of $\rho_{a,b}$ (item 2 of Proposition 2.1) is the product of adjacent factors;
- the transpose of item 3 is the action $r\nu=\delta\,\nu$ on $N$.

It remains to compare signs. Adding $d$ inside the $i$-th block carries sign $(-1)^{i-1}$ in $d_1$, while the dual bar differential carries $(-1)^i$ on that component. Appending $d>d_r$ carries sign $(-1)^r$ in $d_1$, while the action term of $B_{r+1}\to B_r$ carries $(-1)^{r+1}$. So $d_1$ is $-1$ times the dual bar differential, and the two complexes are isomorphic. $\square$

### 3.4 The Tor computation

**Proposition 3.4.** $\mathrm{Tor}^R_p(\mathbb{Q},N)\cong V^{\otimes p}$ as bigraded vector spaces, where length and degree are additive on tensors.

*Proof.* The first step is Deng's change of rings [7, (2.16)]; we include the short argument. Let $F_\bullet\to N$ be a bigraded free resolution over $R$. Since $z$ is central, multiplication by $z$ is $R$-linear. By Lemma 3.2(1) it is injective on free $R$-modules, so there is a short exact sequence of complexes
$$0\to F\xrightarrow{z}F\to F/zF\to0 .$$
The long exact sequence in homology gives:
- $H_i(F/zF)=0$ for $i\ge2$;
- $H_1(F/zF)=\ker(z:N\to N)=0$;
- $H_0(F/zF)=N/zN=\mathbb{Q}$.

So $F/zF=\bar R\otimes_RF$ is a free $\bar R$-resolution of $\mathbb{Q}$. Since $z$ acts by $0$ on $\mathbb{Q}$, we have $\mathbb{Q}\otimes_RF=\mathbb{Q}\otimes_{\bar R}(F/zF)$. Therefore
$$\mathrm{Tor}^R(\mathbb{Q},N)\cong\mathrm{Tor}^{\bar R}(\mathbb{Q},\mathbb{Q}).$$
The new step is the following. By Lemma 3.2(2), $\bar R=\mathbb{Q}\oplus V$ with $V^2=0$. The normalized bar complex computing $\mathrm{Tor}^{\bar R}(\mathbb{Q},\mathbb{Q})$ is $V^{\otimes p}$ in degree $p$, and its differential vanishes because all products in $V$ and all actions of $V$ on $\mathbb{Q}$ are zero. $\square$

---

## 4. Proof of Theorem A

By Propositions 3.3 and 3.4,
$$E_2^{p,q}\cong\bigoplus_{J\subseteq\{1,\dots,g\}}\big(V^{\otimes p}\big)^\vee_{(g-\max J,\ q-2|J|_1)} .$$
By Lemma 3.2, $V^{\otimes p}$ in length $h$ has basis $\bar e_{I_1}\otimes\cdots\otimes\bar e_{I_p}$, where $(I_1,\dots,I_p)$ is a word with $\phi(w)=h$. Its internal degree is $\sum\deg I_r$.

The spectral sequence degenerates at $E_2$ [14, Prop. 3.3]. The basis element indexed by $(J,w)$ therefore contributes to $H_c^n(U_g)^D$ with
$$n=p+q=2|J|_1+\deg w .$$
Poincaré duality on the complex manifold $U_g$ of dimension $g(g+1)/2$ then gives a class in $H^{g(g+1)-n}(U_g)^D$. Theorem 2.0 identifies this with $H^*(\mathcal{A}_g;\mathbb{C})_I$.

For the generating function, sum over $\max J=k$ and over words:
- $\sum_{J:\max J=k}t^{2|J|_1}=t^{2k}\prod_{j<k}(1+t^{2j})$;
- $\sum_wz^{\phi(w)}t^{\deg w}=\big(1-v(z,t)\big)^{-1}$, because words are sequences of letters $I$, each weighted $z^{\phi(I)}t^{1+\deg I}$.

Finally, the pairs with $\max J=g$ give, in degree $g(g+1)-2g-2|J'|_1=g(g-1)-2|J'|_1$ for $J'\subseteq\{1,\dots,g-1\}$, the Poincaré polynomial $\prod_{i=1}^{g-1}(1+t^{2i})$ of the tautological ring. These are the classes of [14, Lemma 3.4] (the ideal $(\lambda_g)$ of $H^*(\mathrm{LG}(g,2g))$ in column $0$). $\square$

**Example 4.1 ($g=6$).** The seven non-tautological basis elements are listed below. The last column gives the weight predicted by Conjecture W.

| $(J;w)$ | degree in $H^*(\mathcal{A}_6)$ | weight (Conj. W) |
|---|---|---|
| $(\{1,2,3\};(\{1\}))$ | 24 | 30 |
| $(\{1\};(\{1,2\}))$ | 25 | 40 |
| $(\{2,3\};(\{1\}))$ | 26 | 32 |
| $(\{1,3\};(\{1\}))$ | 28 | 34 |
| $(\{3\};(\{1\}))$ | 30 | 36 |
| $(\{1\};(\{2\}))$ | 30 | 40 |
| $(\emptyset;(\{1\},\{1\}))$ | 30 | 42 |

The last entry is the first class in column $p=2$. Together with the tautological class in degree 30, the weights in $H^{30}$ are $\{30,36,40,42\}$. This is exactly the list of weights for which [19, §6] proves $\dim\mathrm{Gr}^W_wH^{30}(\mathcal{A}_6)\ge1$.

**Example 4.2 ($g=7$).** There are 17 non-tautological basis elements. Those with $J=\emptyset$ are $(\{1,2,3\})$, $(\{2,3\})$, $(\{1,3\})$ and $(\{3\})$, in degrees $28,33,37,42$. These are precisely the degrees of the top-weight cohomology of $\mathcal{A}_7$ [1, Thm. A]. Similarly:
- for $g=6$, the class $(\{1\},\{1\})$ sits in degree $30$;
- for $g=5$, the classes $(\{1,2\})$ and $(\{2\})$ sit in degrees $15$ and $20$;
- for $g=3$, the class $(\{1\})$ sits in degree $6$.

These again match [1, Thm. A] and [2].

**Remark 4.3 (the letters $\bar e_I$).** The letters $\bar e_I$, $I\neq\emptyset$, are in bijection with the nonzero exterior products $\omega_I=\bigwedge_{i\in I}\omega^{4i+1}$ of Brown–Chan–Galatius–Payne [2, Thms. 1.2–1.3]. The degree of $\bar e_I$ is $1+\deg I$, and its genus $\phi(I)=2\max I+1$ is the smallest $n$ for which $\omega^{4\max I+1}$ exists on the symmetric space of $\mathrm{SL}_n$. They show that $\Omega_c^*[-1]$ injects into the primitives of the Hopf algebra $W_0H_c^*(\mathcal{A})$, generating a free Lie algebra in a range. The universal enveloping algebra of the free Lie algebra on $\Omega^*_c[-1]$ is the tensor algebra $T(\Omega^*_c[-1])$, whose graded dimensions are those of $T(V)$. So the $J=\emptyset$ part of Theorem A has the same graded dimensions as the genus-$g$ part of $T(\Omega^*_c[-1])$. This is a coincidence of dimensions inside the Hecke-trivial summand. It says nothing about an algebra structure or about the map of [2, Conj. 1.16]; see Section 7. Similarly, the $\lambda_J$ with $\max J=k$ span the ideal $(\lambda_k)$ of the compact-dual ring $H^*(\mathrm{LG}(k,2k);\mathbb{Q})=\mathbb{Q}[\lambda_1,\dots,\lambda_k]/(\lambda(t)\lambda(-t)=1)$. (On $\mathcal{A}_k$ itself $\lambda_k=0$.) This matches the lower bound of [19, (16)] for their coinvariants.

**Remark 4.4 (the $\mathrm{SL}_n$ analogue; consistency check only).** Let $K(n)$ be the complex of cut sets $S\subseteq\{1,\dots,n-1\}$, with terms $\bigotimes_jA(n_j)$ and the same signed differential. This is the $E_1$ page of the analogous spectral sequence for Franke's model of $\mathrm{SL}_n(\mathbb{Z})$, granting the analogue of Proposition 2.1. It is the graded dual of $B(\mathbb{Q},R,\mathbb{Q})$ in length $n$. The sequence $0\to N\xrightarrow{z}N\to\mathbb{Q}\to0$ induces maps on $\mathrm{Tor}^R(\mathbb{Q},-)$ in which $z$ acts as $\varepsilon(z)=0$. This gives
$$\dim\mathrm{Tor}_p^R(\mathbb{Q},\mathbb{Q})_n=\dim(V^{\otimes p})_n+\dim(V^{\otimes(p-1)})_{n-1}.$$
The supplement verifies this against a direct computation for $n\le11$.

For odd $n$, the group $D$ acts on $\mathrm{SU}(n)/\mathrm{SO}(n)$ through elements of $\mathrm{SU}(n)$, hence preserves orientation. Poincaré duality in real dimension $(n-1)(n+2)/2$ then predicts Hecke-trivial rational cohomology of $\mathrm{SL}_n(\mathbb{Z})$:
- $n=3$: degree $\{0\}$;
- $n=5$: degrees $\{0,5\}$;
- $n=7$: degrees $\{0,5,9,14,15\}$, each of rank one.

These agree with the full rational cohomology of $\mathrm{SL}_3(\mathbb{Z})$ [20] and with that of $\mathrm{SL}_5(\mathbb{Z})$ and $\mathrm{SL}_7(\mathbb{Z})$ computed by Elbaz-Vincent–Gangl–Soulé [8, Thm. 7.3]. This independently confirms the restriction maps of Proposition 2.1, including a cancellation-sensitive column-$2$ class for $n=7$. We draw no conclusion for even $n$, where the orientation character of $D$ intervenes.

---

## 5. Proof of Corollary B, and tables

### 5.1 Tautological classes are Hecke trivial

A Hecke correspondence $\mathcal{A}_g\xleftarrow{p_1}Y\xrightarrow{p_2}\mathcal{A}_g$ is given by isogenies. Isogenies induce isomorphisms of Lie algebras in characteristic $0$, so $p_1^*\mathbb{E}\cong p_2^*\mathbb{E}$ for the Hodge bundle $\mathbb{E}$. Hence $T(\lambda)=p_{1*}p_2^*\lambda=\deg(p_1)\,\lambda$ for every polynomial $\lambda$ in the Chern classes of $\mathbb{E}$. Thus the tautological ring lies in $H^*_I$. The count of Theorem A shows that it is exactly the span of the pairs with $\max J=g$ (compare [14, Lemma 3.4]).

### 5.2 Proof of Corollary B

1. **Euler characteristic.** At $t=-1$, a letter $\bar e_I$ contributes $(-1)^{1+|I|}$. Summing over $I$ with $\max I=k$ gives $\sum_{I'\subseteq[k-1]}(-1)^{|I'|}=[k=1]$. So $v(z,-1)=z^3$, and words contribute $[z^h](1-z^3)^{-1}=[3\mid h]$. Also $\Lambda(z,-1)=1+\sum_{k\ge1}2^{k-1}z^k$. Multiplying gives item 1.
2. **Total dimension.** At $t=1$: $\Lambda(z,1)=(1-z)/(1-2z)$ and $v(z,1)=\sum_k2^{k-1}z^{2k+1}=z^3/(1-2z^2)$, which gives the generating function. Its pole of smallest modulus is at $z=1/2$. The other poles are at $-1$ and at the roots $\frac{-1\pm\sqrt5}2$ of $z^2+z-1$, all of modulus $>1/2$. The residue at $z=1/2$ gives $\dim\sim\frac23\,2^g$.
3. **Top degree.** A letter $I$ of length $\phi(I)$ has degree $1+\deg I\ge2\phi(I)$, with equality iff $I=\{\max I\}$. Also $2|J|_1\ge2\max J$, with equality iff $J=\{\max J\}$ or $J=\emptyset$. Hence $n\ge2g$ for every basis element, i.e. $H^k_I=0$ for $k>g(g-1)$. Equality $n=2g$ holds iff $J\in\{\emptyset,\{k\}\}$ and all letters are singletons $\{i_r\}$. The number of such classes is $\sum_{k=0}^g c(g-k)$, where $c(h)$ is the number of compositions of $h$ into odd parts $\ge3$. Its generating function is $(1-z^2)/(1-z^2-z^3)$.
4. **Degree $6g-12$.** Write $h=\phi(w)$. We have $2|J|_1\le\max J(\max J+1)$, with equality iff $J=\{1,\dots,\max J\}$. A single letter of length $h=2\kappa+1$ has degree at most $1+\deg\{1,\dots,\kappa\}=h(h+1)/2$. A word with several letters of lengths $h_r$ has degree at most $\sum_rh_r(h_r+1)/2<h(h+1)/2$. Hence a non-tautological pair ($h\ge3$) has compactly supported degree at most
$$f(h)=(g-h)(g-h+1)+\tfrac12h(h+1),$$
which is a strictly convex function of $h\in[3,g]$. We have $f(3)-f(g)=\tfrac12(g-3)(g-8)$. So for $g\ge9$ the maximum is $f(3)=(g-3)(g-2)+6$. It is attained only by $J=\{1,\dots,g-3\}$, $w=(\{1\})$, and corresponds to cohomological degree $g(g+1)-f(3)=6g-12$. For $g=8$, $f(3)=f(8)=36$, but $f(8)$ is not attained, because $8$ is even and words of several letters fall strictly below the bound; the same conclusion holds. For $3\le g\le7$ the element $(\{1,\dots,g-3\},(\{1\}))$ still exists in degree $6g-12$.
5. **Odd degree.** The element $(J,w)=(\{g-5\},(\{1,2\}))$ (with $J=\emptyset$ if $g=5$) has compactly supported degree $2(g-5)+15$, hence cohomological degree $g^2-g-5$, which is odd. $\square$

All items are also checked numerically in the supplement for $g\le30$. The file `tables.txt` there lists $P(H^*(\mathcal{A}_g)_I,t)$ for $g\le14$, the bigraded $E_2$ pages for $g\le9$, and the predictions of Conjecture W.

### 5.3 Further values

| $g$ | 9 | 10 | 11 | 12 |
|---|---|---|---|---|
| $\dim H^*_I(\mathcal{A}_g)$ | 329 | 661 | 1332 | 2675 |
| $\chi(H^*_I(\mathcal{A}_g))$ | 293 | 585 | 1170 | 2341 |
| $\dim H^{\mathrm{odd}}_I(\mathcal{A}_g)$ | 18 | 38 | 81 | 167 |

The last row is obtained from the first two as $(\dim-\chi)/2$.

---

## 6. Comparison with known results in genus $\ge6$

### 6.1 Proof of Corollary C

Pal and Payne [19, (21)–(24)] give explicit lower bounds $P(\mathcal{A}_g,t)\ge\prod_{i=1}^{g-1}(1+t^{2i})+(\text{extra})$ for $6\le g\le9$. Their extra terms are transcribed in `data.py`. The supplement checks:

$$\text{(PP bound)}-P(H^*(\mathcal{A}_g)_I,t)=\begin{cases}t^{10}&g=6,\\0&g=7,8,\\t^{52}&g=9.\end{cases}$$

Since $H^*_I$ is a direct summand, $\dim H^k(\mathcal{A}_g)\ge\dim H^k(\mathcal{A}_g)_I$. Where the PP bound exceeds $\dim H^k_I$, the complementary summand is nonzero. According to [19, §6], the extra class in $H^{10}(\mathcal{A}_6)$ comes from $[\mathcal{A}_1\times\mathcal{A}_5]$, whose non-tautological nature in Chow was proved in [6]. The extra $t^{52}$ for $g=9$ is obtained from it using the weight-zero class in genus three. $\square$

Two remarks:
- For $g\le9$, the Hecke-trivial summand alone accounts for every other class in the Pal–Payne lower bounds. These classes are built from tautological classes and the weight-zero Hopf algebra.
- The non-Hecke-trivial class in $H^{10}(\mathcal{A}_6)$ is consistent with Theorem D. Its non-tautological component must lie in $H^{10}(\mathcal{A}_6)_\Delta$.

### 6.2 Proof of Theorem D

Let $\mathcal{L}$ be the set of eleven cuspidal algebraic automorphic representations of $\mathrm{PGL}_n$ over $\mathbb{Q}$, unramified at all finite places, of motivic weight $\le22$:
$$1,\ \Delta_{11},\ \Delta_{15},\ \Delta_{17},\ \Delta_{19},\ \Delta_{21},\ \Delta_{19,7},\ \Delta_{21,5},\ \Delta_{21,9},\ \Delta_{21,13},\ \mathrm{Sym}^2\Delta_{11}$$
[5, Thm. F]; see also [3, Thm. 2.1]. The members of motivic weight $\le14$ are $1$ and $\Delta_{11}$.

**Proposition 6.1.** Let $g\le11$ and let $c=(P,\tau_1,\dots,\tau_r,\sigma,s)$ be a cuspidal datum contributing to $H^*(\mathcal{A}_g;\mathbb{C})$, in the notation of [14, §4].

- (a) For each $j$, there are $\pi_j\in\mathcal{L}$ of weight $\le2g-1$ and $e_j\in\frac12\mathbb{Z}$ with $\tau_j\otimes|\det|^{s_j}\cong\pi_j\otimes|\det|^{e_j}$.
- (b) Suppose $m\ge1$ and $q$ is a finite prime. Then every member of the cuspidal support of the transfer $\Pi^{(q)}$ of $\sigma$ to $\mathrm{GL}_{2m+1}$ [14, Thm. 5.1], [4] has the form $\pi\otimes|\det|^e$ with $\pi\in\mathcal{L}$ of weight $\le2g$ and $e\in\frac12\mathbb{Z}$.
- (c) If every $\pi$ occurring in (a) and (b) is trivial, then $m=0$ and the summand of $c$ lies in $H^*(\mathcal{A}_g;\mathbb{C})_I$.

*Proof.* [14, Lemmas 4.2, 4.3] hold for all $g$. The argument of [14, Lemma 4.5] shows the following. If $\pi$ is cuspidal on $\mathrm{GL}_n$, unramified everywhere, with integral infinitesimal differences bounded by $w$, then $\pi\otimes|\det|^{-s}$ is unitary, algebraic of motivic weight $\le w$, and has trivial central character. Here $s$ is the mean of the coordinates; since the coordinates of $\pi\otimes|\det|^{-s}$ lie in $\frac12\mathbb{Z}$ and those of $\pi$ are integers, $s\in\frac12\mathbb{Z}$.

- For (a): the bound is $w=2g-1\le21$, and [5, Thm. F] replaces [5, Thm. 9.3.2].
- For (b): the first two paragraphs of [14, §5.3] (unramifiedness of the cuspidal support via [15]) hold verbatim. The coordinates of each $\eta_i$ are integers in $\{0,\pm a_1,\dots,\pm a_m\}$ with $|a_i|\le g$, so they differ by at most $2g\le22$.
- For (c): the remaining argument of [14, §5.3] uses only that all $\eta_i$ are characters, together with a positivity inequality for the Satake transform. It gives $a_i=i$, then that $\sigma$ is trivial, hence $m=0$. The proof of [14, Thm. 1.3] then places the summand in $H^*_I$. $\square$

For $g\in\{6,7\}$, weights are $\le14$, so every non-trivial $\pi$ in Proposition 6.1 equals $\Delta_{11}$. Define $H^*(\mathcal{A}_g;\mathbb{C})_\Delta$ as the sum, in Franke–Schwermer's decomposition [14, Thm. 4.1], of the summands of the data in which $\Delta_{11}$ occurs. By (c), $H^*=H^*_I\oplus H^*_\Delta$.

These data have Hecke eigencharacters different from the trivial one. Their standard Satake parameters at $p$ contain $p^{e}\alpha_p$, where $\alpha_p$ is a normalized Satake parameter of $\Delta$; for $p=2$ this is not of the form $\pm p^{x}$, since $\tau(2)^2=576\ne4\cdot2^{11}$. So the decomposition is a decomposition into generalized Hecke eigenspaces.

Taïbi computed $\chi(\mathcal{A}_6)=46$ and $\chi(\mathcal{A}_7)=104$ [21, Thm. 1], [13, §7.1]; his method relies on Arthur's endoscopic classification. Corollary B(1) gives $\chi(H^*_I)=37$ and $73$. Subtracting yields $\chi(H^*_\Delta)=9$ and $31$. For $g=8,9$, Pal–Payne report Taïbi's values $200$ and $528$ [19, §6], against $\chi(H^*_I)=146$ and $293$. $\square$

**Consequences.** $H^{\mathrm{even}}(\mathcal{A}_6)_\Delta$ has dimension at least $9$, so $\sum_kb_k(\mathcal{A}_6)\ge39+9=48$. Likewise $\sum_kb_k(\mathcal{A}_7)\ge81+31=112$.

Taïbi's point count of $\mathcal{A}_7$ contains the non-Tate term $(q^6+q^5+q^4+q^3+1)\cdot\mathrm{tr}(\mathrm{Frob}\mid\mathrm{Sym}^2\rho_\Delta)$ [21, Thm. 1]. Under Conjecture W, $H^*_I$ is of Tate type, so this term must come from $H^*(\mathcal{A}_7)_\Delta$.

---

## 7. Weights

**Conjecture W.** For every $g$, the basis of Theorem A can be chosen so that the class indexed by $(J,w)$, viewed in $H_c^*(\mathcal{A}_g;\mathbb{Q})_I$, spans a copy of $\mathbb{Q}(-|J|_1)$ in $\mathrm{Gr}^W$. In other words, $\mathrm{Gr}^W_{2a}H_c^n(\mathcal{A}_g)_I$ has dimension equal to the number of pairs with $2|J|_1+\deg w=n$ and $|J|_1=a$, and all odd-weight graded pieces vanish.

Evidence:

1. **$g\le5$.** The conjecture is a theorem, by [14, Thms. 1.1, 1.2]. For instance, for $g=5$ the pairs $(\{2\},(\{1\}))$, $(\emptyset,(\{2\}))$ and $(\{1,2\},(\{1\}))$ give the weights $26,30$ in $H^{20}$ and $24$ in $H^{18}$.
2. **Taïbi's point counts.** Conjecture W predicts $e_c(\mathcal{A}_g)_I=\sum_{(J,w)}(-1)^{\deg w}q^{|J|_1}$.
   - For $g=4,5$ this equals Taïbi's $\#\mathcal{A}_g(\mathbb{F}_q)$ exactly [21, Thm. 1].
   - For $g=6$, Taïbi's count is a polynomial in $q$, and the difference from the prediction is $q^{16}+q^{15}+q^{14}+2q^{13}+q^{12}+q^{11}+q^{10}+q^7$. All coefficients are nonnegative and they sum to $9=\chi(H^*_\Delta)$.
   - For $g=7$, the difference between the polynomial part of Taïbi's count and the prediction is $q^{19}+2q^{18}+3q^{17}+2q^{16}+2q^{15}+q^{14}+q^{12}+2q^9+q^8+q^4$. All coefficients are nonnegative and they sum to $16$.

   Negative coefficients would have refuted the joint hypothesis that $H_I$ is as predicted and $H_\Delta$ contributes Tate classes only in even degrees. None occur.
3. **Top degree.** In $H^{g(g-1)}$, the predicted weights of the $\sum_na_n$ classes are $g(g-1)+2n$, with multiplicity $a_n$. These are exactly the Pal–Payne lower bounds [19, Prop. 6.3]. Under Conjecture W those bounds are sharp for $H^{g(g-1)}_I$.
4. **Top weight.** The classes with $J=\emptyset$ would have weight $0$ in $H_c^*$, i.e. top weight in $H^*$. Their degrees coincide with the top-weight cohomology computed in [1, Thm. A] for $g\le7$ (Example 4.2).

**Relation with [2, Conj. 1.16].** Brown–Chan–Galatius–Payne conjecture that a specific map
$$T(\Omega_c^*[-1])\otimes\mathbb{R}\longrightarrow W_0H_c^*(\mathcal{A};\mathbb{R})$$
is *injective*. They state explicitly that it is not expected to be an isomorphism in general, and discuss an Euler-characteristic incompatibility starting in genus nine. Conjecture W is not a statement of this kind. We keep four things separate:

1. Theorem A: a vector-space dimension calculation for the Hecke-trivial summand.
2. Conjecture W: the weights of those classes.
3. The containment $W_0H_c^*(\mathcal{A}_g)\subseteq H_c^*(\mathcal{A}_g)_I$, which is unproved for $g\ge6$.
4. Statements about the canonical algebra map of [2].

Items 1–3 together would give only that $W_0H_c^*(\mathcal{A}_g)$ and the genus-$g$ part of $T(\Omega_c^*[-1])$ have equal graded dimensions. They say nothing about multiplication or about the map in item 4. Conversely, suppose the map of [2] is injective and fails to be surjective in some genus $g$, as they expect for some $g\ge9$. Assume also that it respects the genus grading as in Remark 4.3. Then Conjecture W and the containment in item 3 cannot both hold in that genus. We do not decide which would fail.

---

## 8. Limitations and open questions

1. **Scope of Theorem A.** Theorem A describes only the Hecke-trivial summand. For $g\ge6$ it does not determine $H^*(\mathcal{A}_g)$. Theorem D and Taïbi's Euler characteristics show that the complement is nonzero for $g=6,\dots,9$. Computing $H^*(\mathcal{A}_6)_\Delta$ would need an analogue of Franke's model for cuspidal support involving $\Delta_{11}$. We do not attempt this.
2. **Inputs.** Theorem A takes Proposition 2.1 as input. The structure of $H^*(\mathrm{SU}(n)/\mathrm{SO}(n))$, the $D$-action, and the normalization of the generators are classical or stated in [14, Fra08]. We give the general-$n$ argument only in outline. The supplement checks consistency with [14] for $g\le5$ and with [8] in the $\mathrm{SL}_n$ case for $n=3,5,7$. Theorem D inherits the assumptions of [14, §§4–5], [4] and [5]. The Euler characteristics used there rely on Taïbi's work and hence on Arthur's classification.
3. **Mixed Hodge structures.** Weights and extensions for $g\ge6$ are not determined here; Conjecture W is open. A natural guess, compatible with [14] and [19], is that $H_c^*(\mathcal{A})_I$ is a free module over the weight-zero Hopf algebra on the $\lambda_k$-ideals. Its extension classes would then be governed by odd zeta values, as for $E_3$ and $E_{3,5}$.
4. **Upper bounds.** Theorem A gives exact Hecke-trivial Betti numbers. It gives no upper bound on $H^*(\mathcal{A}_g)$ for $g\ge6$.
5. **$\mathrm{SL}_n$.** Remark 4.4 is a consistency check, not a theorem about $\mathrm{SL}_n(\mathbb{Z})$. A complete treatment, including even $n$, should follow [10, §7].

---

## Data and code

The supplement (`supplement.zip`) contains:
- `franke_model.py`: brute-force evaluation of the $E_1$/$E_2$ page from Proposition 2.1, with exact ranks over $\mathbb{Q}$;
- `closed_formula.py`: the formulas of Theorem A and Corollary B;
- `data.py`: transcribed data from [14], [19] and [21];
- `make_tables.py` and `tables.txt`;
- `verify.py`: runs 64 checks.

Running `python3 verify.py` prints PASS/FAIL for each check and a final count. With `python-flint` installed, all 64 checks pass in about 5 seconds; the log is `verify_output_flint.txt`. Without it, a pure-Python exact fallback runs 53 checks, with brute force up to $g\le7$; all pass.

---

## References

- [1] M. Brandt, J. Bruce, M. Chan, M. Melo, G. Moreland, C. Wolfe, *On the top-weight rational cohomology of $\mathcal{A}_g$*, Geom. Topol. 28 (2024), 497–538.
- [2] F. Brown, M. Chan, S. Galatius, S. Payne, *Hopf algebras in the cohomology of $\mathcal{A}_g$, $\mathrm{GL}_n(\mathbb{Z})$ and $\mathrm{SL}_n(\mathbb{Z})$*, arXiv:2405.11528.
- [3] J. Bergström, C. Faber, *Cohomology of moduli spaces via a result of Chenevier and Lannes*, Épijournal Géom. Algébrique 7 (2023), Art. 20.
- [4] Y. Cai, S. Friedberg, E. Kaplan, *Doubling constructions: global functoriality for non-generic cuspidal representations*, Ann. of Math. (2) 200 (2024), 893–966.
- [5] G. Chenevier, J. Lannes, *Automorphic forms and even unimodular lattices*, Ergeb. Math. Grenzgeb. (3) 69, Springer, 2019.
- [6] S. Canning, D. Oprea, R. Pandharipande, *Tautological and non-tautological cycles on the moduli space of abelian varieties*, arXiv:2408.08718.
- [7] T. Deng, *Vanishing near the virtual cohomological dimension of $\mathrm{Sp}_{2n}(\mathbb{Z})$*, arXiv:2612.33425 (2026).
- [8] P. Elbaz-Vincent, H. Gangl, C. Soulé, *Perfect forms, K-theory and the cohomology of modular groups*, Adv. Math. 245 (2013), 587–624.
- [9] J. Franke, *Harmonic analysis in weighted $L_2$-spaces*, Ann. Sci. ÉNS (4) 31 (1998), 181–279.
- [10] J. Franke, *A topological model for some summand of the Eisenstein cohomology of congruence subgroups*, in: Eisenstein series and applications, Progr. Math. 258, Birkhäuser, 2008, 27–85.
- [11] J. Franke, J. Schwermer, *A decomposition of spaces of automorphic forms, and the Eisenstein cohomology of arithmetic groups*, Math. Ann. 311 (1998), 765–790.
- [12] R. Hain, *The rational cohomology ring of the moduli space of abelian 3-folds*, Math. Res. Lett. 9 (2002), 473–491.
- [13] K. Hulek, O. Tommasi, *The topology of $\mathcal{A}_g$ and its compactifications*, in: Geometry of Moduli, Abel Symp. 14, Springer, 2018, 135–193 (appendix by O. Taïbi).
- [14] C. Ji, S. Payne, *The rational cohomology of $\mathcal{A}_4$ and $\mathcal{A}_5$*, arXiv:2612.28902.
- [15] H. Jacquet, J. Shalika, *On Euler products and the classification of automorphic forms II*, Amer. J. Math. 103 (1981), 777–815.
- [16] R. Lee, S. H. Weintraub, *Cohomology of $\mathrm{Sp}_4(\mathbb{Z})$ and related groups and spaces*, Topology 24 (1985), 391–410.
- [17] S. Mac Lane, *Homology*, Grundlehren 114, Springer, 1963.
- [18] M. Mimura, H. Toda, *Topology of Lie groups I, II*, Transl. Math. Monographs 91, AMS, 1991.
- [19] U. Pal, S. Payne, *A Hopf algebra action on the cohomology of moduli of abelian varieties*, arXiv:2611.25187.
- [20] C. Soulé, *The cohomology of $\mathrm{SL}_3(\mathbb{Z})$*, Topology 17 (1978), 1–22.
- [21] O. Taïbi, *The Euler characteristic of $\ell$-adic local systems on $\mathcal{A}_n$*, arXiv:2510.00656.
- [22] G. van der Geer, *Cycles on the moduli space of abelian varieties*, in: Moduli of curves and abelian varieties, Aspects Math. E33, Vieweg, 1999, 65–89.
- [23] C. Weibel, *An introduction to homological algebra*, Cambridge Stud. Adv. Math. 38, 1994.
