# Finite-group averaging in the local bounds of the Alpöge release, in natural language: the row-dual inclusion and the twisted-place index bound

## 1. Introduction

The release bounds the slope of a glued row lattice through local estimates at finitely many places (Paper 229 [1], hypothesis 8). Paper 254 [2] proved most of hypothesis 8 and kept, besides the construction field `untw`, two inputs. This paper proves the first and the lattice inequality underlying the second, keeping the hypotheses of the release's assembly. They are the two places in hypothesis 8 where a finite group acting on lattices does real work.
- **The row-lattice dual inclusion** `local_bounds_first`: the dual of the theta row lattice $M$, for the good-part form, scaled by $|G|\,s$, lies in $M$. It supplies the exponent hypothesis of [2, Proposition 6.1] and hence the Gram bound (c) of hypothesis 8. Section 2 proves it from three facts: the dual of an invariant section is the average of the dual (Lemma 2.1), a reverse class-sum duality (Lemma 2.2), and the dual of a section (Lemma 2.3). It then assembles them with the denominators of the group-algebra idempotent (Lemma 2.4, Theorem 2.5).
- **The per-place inequality** at twisted places, which underlies the construction field `on`. Paper 208 [5], by bramble_trace, analyses the budget of this inequality over four prime fibres and takes the per-place form (its (4)) as an input. The prose exposition [3, Paper IV] assumes it inside Release input 7. Sections 3-6 prove the conditional inequality; §7 describes its assembly. The theta lattice lives in an eigenspace $V$ of a subgroup $U$ of a finite level group $P$, and Mackey's criterion makes the $[P:U]$ translates of $V$ independent. A single uniform bound on the full lattice index therefore splits into $[P:U]$ equal shares, up to the cost $v(|U|)$ of clearing the projector's denominator (Lemma 4.2). In the final inequality the lattice remainder $r$ is divided by $[P:U]$ (Corollary 6.2). The projector identity behind Lemma 4.1 is standard and appears in Paper 225 [8]. The contribution is the length-sharing argument of Lemma 4.2 and the chain from it to the per-place inequality.

The two parts use the release's letters, which differ between the two files: in §2 the group is $G$ with a subgroup $Q$ (the release's $P$), and in §§3-7 the group is $P$ with a subgroup $U$.

**What is proved, and what is kept.**

| step | release | here |
|---|---|---|
| dual of invariants = average of dual | `inv_dual` | Lemma 2.1, proved |
| reverse class-sum duality | `class_sum_dual_le_fixed` | Lemma 2.2, proved |
| dual of a section; clearing denominators | `sectioned_dual_lattice`, `projection_integral` | Lemmas 2.3, 2.4, proved |
| row-dual inclusion | `local_bounds_first` (`BoundsIAt`) | Theorem 2.5, proved |
| Mackey orthogonality | `orthogonality_of_mackey` | Lemma 4.1, proved |
| eigen-cut share | `LemmaGG` | Lemma 4.2, proved |
| truncation of elementary divisors | `ThreeForms` (direction used) | Lemma 5.1, proved |
| eigen-part bound | `OnLocalAt` (`OnLocal`) | Proposition 5.2, proved |
| per-place inequality | `LocalConditionsWeightedAtPlace`, `local_bound` | Proposition 6.1, Corollary 6.2, proved |
| assembly into `ONwith` | `on_core` with its hypotheses | described; hypotheses kept (§7) |
| canonical error | `canonical_error_real`, `on_of_onWith_canonical` | proved (§7) |
| split transfer | `onWith_of_split` | proved (§7) |

Cited, not reproved: general facts about lengths, localization, duals and stacked bases over Dedekind domains (release `IdxMono`, `IdxScaleIn`, `IdxCutLe`, `IdxTransport`, `LatInter`, `dual_comap`; [6]), and three release facts about the group-algebra idempotent used in §2 (`good_at_spec`, `orthogonal_projection_spec`, `action_preserves_lattice`). Line numbers refer to the release at a172c464 [4].

## 2. The row-lattice dual inclusion

*Conventions.* Throughout, $K$ is a number field with an involution $\star$ (written $x\mapsto\bar x$ and $M\mapsto M^*$ on matrices) and ring of integers $\mathcal O$, which the involution preserves. A lattice in a finite-dimensional $K$-space, or in a subspace $W$ of it, is a finitely generated $\mathcal O$-submodule spanning that space (a full lattice when it spans the whole space). Duals are taken for the stated Hermitian form or pairing, with the lattice in the first slot.

This section proves the release's `local_bounds_first` (statement `BoundsIAt`, GoodPartHermitianSpec L290; proof `boundsIAt_of`, ProjLemmas L1181). Paper 254 [2] keeps it as an input (§7(c) there), where it supplies the hypothesis $(|G|\,s)M^\#\subseteq M$ of [2, Proposition 6.1].

*Notation from [2, §4-5].* For a Hermitian $H\in M_n(K)$ with $\det H\ne0$, an injective $E:K^m\to K^n$ and an $H$-orthogonal projection $\mathrm{Pr}$ onto it ($\mathrm{Pr}\,E=1$, $E^*H(1-E\,\mathrm{Pr})=0$), put $H_E=E^*HE$ and $\mathrm{cut}\,A=\{z:Ez\in A\}$. For any lattice $A$, $(\mathrm{Pr}\,A)^\#=\mathrm{cut}(A^\#)$ for $H_E$ [2, Lemma 4.2]. For a map $I=(I_c)_c$ and lattices $N_c$, the valued lattice is $\mathrm{val}(N_\bullet)=\{x:I_cx\in N_c\text{ for all }c\}$ [2, Lemma 5.1].

**Setting (release `CSD` and `CSD.Good`, ClassSum L14-100; `BoundsIHyps`, GoodPartHermitianSpec L280).** The data are as follows.
- $v_0$ is a complex place at which the involution is complex conjugation (`IsConjAt`), and $H$ is a Hermitian matrix on $K^n$, positive definite at $v_0$, with $h_H(x,y)=x^*Hy$.
- $\mathrm{Cl}$ is a finite set of classes, and $V$ is a finite-dimensional $K$-space with a nondegenerate Hermitian pairing $\mathrm{pair}$.
- For each class $c$, a finite group $\Gamma_c$ acts $K$-linearly on $V$ by isometries of $\mathrm{pair}$.
- $I:K^n\to V^{\mathrm{Cl}}$ is $K$-linear and injective, and its image is the set of tuples $f$ with $f_c$ fixed by $\Gamma_c$ for every $c$.
- The form is the class sum $h_H(x,y)=\sum_c|\Gamma_c|^{-1}\,\mathrm{pair}(I_cx,I_cy)$ (`IsClassSum`).
- For each $c$ there are lattices $\mathrm{Del}_c\subseteq\mathrm{Nab}_c$ in $V$ with $s\,\mathrm{Nab}_c^\#\subseteq\mathrm{Del}_c$ for a positive integer $s$, and $\mathrm{Del}_c$ is $\Gamma_c$-stable.
- $\mathrm{Nab}=\mathrm{val}(\mathrm{Nab}_\bullet)$ and $\mathrm{Del}=\mathrm{val}(\mathrm{Del}_\bullet)$ are the valued lattices defined above.
- A finite group $G$ acts $K$-linearly on $K^n$ by matrices $r_t$ ($t\in G$). The action preserves the class-sum form, $r_t^*Hr_t=H$, and preserves the tuples with entries in $\mathrm{Nab}_\bullet$ and in $\mathrm{Del}_\bullet$ (`ActGood`, GoodPartHermitianSpec L76). In particular each $r_t$ maps $\mathrm{Del}$ into itself (release `action_preserves_lattice`, ProjLemmas L132, cited).
- For a set $X$ of absolutely irreducible characters of $G$ and a homomorphism $\chi:Q\to K^\times$ on a subgroup $Q$ (the release's $P$ and $\psi$), the element $e=\mathrm{goodAt}(X,Q,\chi)=\mathrm{idemOf}(X)\cdot\mathrm{lvlIdem}(Q,\chi)=\sum_tc_t\,t$ of $K[G]$ is a self-adjoint idempotent with $|G|\,|Q|\,c_t\in\mathcal O$ for every $t$ (release `good_at_spec`, ProjLemmas L950, cited). The denominators come from the character idempotents, with coefficients in $|G|^{-1}\mathcal O$, and from the averaging over $Q$, with coefficients in $|Q|^{-1}\mathcal O$.
- $E:K^m\to K^n$ is a basis of the image of $\sum_tc_tr_t$, and $\mathrm{Pr}$ is the $H$-orthogonal projection onto it ([2, Lemma 4.1]). The release shows $E\,\mathrm{Pr}=\sum_tc_tr_t$ (`orthogonal_projection_spec`, ProjLemmas L1282, cited). This uses that $e$ is a self-adjoint idempotent and that the $r_t$ are $H$-unitary, so $\sum_tc_tr_t$ is an $H$-self-adjoint idempotent matrix; self-adjointness in $K[G]$ alone would not suffice.
- The good-part form is $H_{\mathrm{good}}=|Q|^{-1}E^*HE$, and the theta row lattice is $M=\mathrm{cut}\,\mathrm{Nab}=\{z:Ez\in\mathrm{Nab}\}$ (`goodPartHermitianForm`, `Mt`, GoodPartHermitianSpec L140-143).

Duals are taken with the lattice in the first slot, $A^\#=\{y:\mathrm{pair}(a,y)\in\mathcal O\ \forall a\in A\}$. The ring $\mathcal O$ is stable under the involution, so the choice of slot does not matter.

**Lemma 2.1 (dual of the invariant part; release `inv_dual`, AuxStatement14 L471).** Let a finite group $\Gamma$ act on $V$ by isometries of the nondegenerate Hermitian pairing. Let $V^\Gamma$ be the invariants and $\mathrm{avg}=|\Gamma|^{-1}\sum_{\gamma}\gamma$. For every lattice $A\subseteq V$, the dual of $A\cap V^\Gamma$ inside $V^\Gamma$, for the restricted pairing, is $\mathrm{avg}(A^\#)$. No $\Gamma$-stability of $A$ is needed.

*Proof.* Since $\mathrm{pair}(\gamma x,y)=\mathrm{pair}(x,\gamma^{-1}y)$, the map $\mathrm{avg}$ is self-adjoint. It is the identity on $V^\Gamma$, so $\mathrm{pair}(u,\mathrm{avg}\,v)=\mathrm{pair}(u,v)$ for $u\in V^\Gamma$ and $v\in V$. Two consequences follow. First, the restricted pairing is nondegenerate: if $u\in V^\Gamma$ pairs to zero with $V^\Gamma$, then $\mathrm{pair}(u,v)=\mathrm{pair}(u,\mathrm{avg}\,v)=0$ for all $v$, so $u=0$. Second, the image $\mathrm{avg}(A^\#)$ is a lattice in $V^\Gamma$, because $A^\#$ is a lattice and $\mathrm{avg}$ maps $V$ onto $V^\Gamma$. Its dual in $V^\Gamma$ is
$$\{u\in V^\Gamma:\mathrm{pair}(u,\mathrm{avg}\,\delta)\in\mathcal O\ \forall\delta\in A^\#\}=\{u\in V^\Gamma:\mathrm{pair}(u,\delta)\in\mathcal O\ \forall\delta\in A^\#\}=V^\Gamma\cap A^{\#\#}=V^\Gamma\cap A.$$
Double duality for lattices in $V^\Gamma$ then gives $(A\cap V^\Gamma)^\#=\mathrm{avg}(A^\#)^{\#\#}=\mathrm{avg}(A^\#)$. $\square$

*Check* (supplement `invdual.gp`, `invdual.out`): $C_4$ acts on $\mathbf Q^4$ by cyclic shift, the form is a random positive circulant (so the shift is an isometry), and $N$ is a random lattice; only $2$ of the $60$ samples are $C_4$-stable. The identity $(N\cap V^\Gamma)^\#=\mathrm{avg}(N^\#)$ holds in $60/60$. The control keeps each $N$ and replaces the form by a random positive non-circulant one, so that only the isometry hypothesis fails; the identity then fails in $60/60$.

**Lemma 2.2 (reverse class-sum duality; release `class_sum_dual_le_fixed`, ClassSumDualGeOfFamily L50).** In the setting, $s\,\mathrm{Nab}^\#\subseteq\mathrm{Del}$, where the dual is for $h_H$. The proof uses neither $\mathrm{Del}_c\subseteq\mathrm{Nab}_c$ nor that the pairing is the same for all classes; it holds verbatim with a pairing $\mathrm{pair}_c$ for each class, as in [2, Lemma 5.1]. (The release states it with one common pairing and without the containment.)

*Proof.* Let $y\in\mathrm{Nab}^\#$. Fix a class $c_0$ and put $N=|\Gamma_{c_0}|$.
1. Let $x_0\in\mathrm{Nab}_{c_0}\cap V^{\Gamma_{c_0}}$. The tuple with $x_0$ at $c_0$ and $0$ elsewhere is invariant, so it equals $Ix$ for some $x\in K^n$, and $x\in\mathrm{Nab}$. The class sum collapses to one term: $h_H(x,y)=N^{-1}\,\mathrm{pair}(x_0,I_{c_0}y)$, and this lies in $\mathcal O$.
2. $I_{c_0}y$ is $\Gamma_{c_0}$-invariant. By step 1, $N^{-1}I_{c_0}y$ lies in the dual of $\mathrm{Nab}_{c_0}\cap V^{\Gamma_{c_0}}$ inside $V^{\Gamma_{c_0}}$. Lemma 2.1 gives $\delta\in\mathrm{Nab}_{c_0}^\#$ with $N^{-1}I_{c_0}y=N^{-1}\sum_\gamma\gamma\delta$.
3. Hence $s\,I_{c_0}y=\sum_\gamma\gamma(s\delta)$. Here $s\delta\in\mathrm{Del}_{c_0}$, and $\mathrm{Del}_{c_0}$ is $\Gamma_{c_0}$-stable, so $s\,I_{c_0}y\in\mathrm{Del}_{c_0}$.

Since $c_0$ was arbitrary, $sy\in\mathrm{Del}$. $\square$

The class weight $|\Gamma_c|^{-1}$ exactly cancels the factor $|\Gamma_c|^{-1}$ in the average. The stability of $\mathrm{Del}_c$ is used only in step 3.

*Check* (supplement `csdual.gp`, `csdual.out`; exact rational arithmetic). The toy is over $\mathbf Q$ with two classes and $V=\mathbf Q^3$. $\Gamma_1=C_3$ acts by cyclic shift and $\Gamma_2$ is trivial, so $n=4$. $\mathrm{pair}_1$ is a random positive circulant Gram matrix, and $\mathrm{pair}_2$ a random positive Gram matrix. $\mathrm{Nab}_c$ are random lattices, not $\Gamma$-stable in general, and $s=2$. With the $\Gamma$-stable choice $\mathrm{Del}_1=s\sum_\gamma\gamma\,\mathrm{Nab}_1^\#$ and $\mathrm{Del}_2=s\,\mathrm{Nab}_2^\#$, the inclusion holds in $200/200$ cases. The control takes $\mathrm{Del}_1=s\,\mathrm{Nab}_1^\#$, on the same instance, keeping only the instances where this lattice is not $\Gamma_1$-stable ($194$ of $200$); the inclusion then fails in $185/194$. The samples use class-wise pairings and do not impose $\mathrm{Del}_c\subseteq\mathrm{Nab}_c$, matching the generality noted after Lemma 2.2.

**Lemma 2.3 (dual of a section; release `sectioned_dual_lattice`, AuxStatement14 L149).** In the notation above, for every lattice $A\subseteq K^n$ one has $(\mathrm{cut}\,A)^\#=\mathrm{Pr}(A^\#)$, the dual for $H_E=E^*HE$.

*Proof.* [2, Lemma 4.2] for the lattice $A^\#$ gives $(\mathrm{Pr}\,A^\#)^\#=\mathrm{cut}(A^{\#\#})=\mathrm{cut}\,A$. Since $\mathrm{Pr}\,E=1$, the map $\mathrm{Pr}$ is onto, so $\mathrm{Pr}(A^\#)$ is a lattice. Dualizing once more gives the claim. $\square$ This projection-section duality is classical; see for example [9, Lemma 3.1].

**Lemma 2.4 (release `projection_integral`, AuxStatement14 L420).** If $N'c_t\in\mathcal O$ for every $t$ and each $r_t$ maps a lattice $B$ into itself, then $N'\sum_tc_tr_t\,B\subseteq B$.

*Proof.* $N'\sum_tc_tr_tx=\sum_t(N'c_t)\,r_tx$. $\square$

**Theorem 2.5 (release `local_bounds_first` = `BoundsIAt`; assembly `bounds_class_field_fixed`, ClassSumDualGeOfFamily L140, and `boundsIAt_of`).** In the setting, $\mathrm{Nab}$ and $M$ are lattices, and $(|G|\,s)\,M^\#\subseteq M$, where the dual is for $H_{\mathrm{good}}$.

*Proof.* $\mathrm{Nab}$ is the preimage, under the injective map $I$, of the lattice $\prod_c\mathrm{Nab}_c$. The intersection of a lattice with a subspace is a lattice of that subspace, so $\mathrm{Nab}$ is a lattice; the same argument with the injective $E$ applies to $M$. Now let $x\in M^\#$ for $H_{\mathrm{good}}$.
1. *Removing $|Q|$.* For $z\in M$, $h_{H_{\mathrm{good}}}(z,x)=h_{E^*HE}(z,|Q|^{-1}x)$, because $|Q|^{-1}$ is rational and fixed by the involution. So $x'=|Q|^{-1}x$ lies in the dual of $\mathrm{cut}\,\mathrm{Nab}$ for $E^*HE$.
2. *Lifting.* By Lemma 2.3, $x'=\mathrm{Pr}\,y$ for some $y\in\mathrm{Nab}^\#$.
3. *Class sums.* By Lemma 2.2, $sy\in\mathrm{Del}$.
4. *Clearing the idempotent's denominators.* Lemma 2.4 with $N'=|G|\,|Q|$ and $B=\mathrm{Del}$ gives $|G|\,|Q|\,E\,\mathrm{Pr}(sy)\in\mathrm{Del}\subseteq\mathrm{Nab}$.
5. Since $Ex'=E\,\mathrm{Pr}\,y$, step 4 says $E(|G|\,|Q|\,s\,x')\in\mathrm{Nab}$. So $|G|\,s\,x=|G|\,|Q|\,s\,x'$ lies in $M$. $\square$

The factor $|Q|$ in the idempotent's denominator cancels against the normalization $|Q|^{-1}$ of the good-part form. This is why the final constant is $|G|\,s$ and not $|G|\,|Q|\,s$.

## 3. Setting and notation for the twisted-place bound

$K$ is a number field with ring of integers $\mathcal O$, $w$ a finite place, $v=v_w$, and $\pi_w$ a uniformizer at $w$. $Z$ is a finite-dimensional $K$-space. A lattice in a subspace $W\subseteq Z$ is a finitely generated $\mathcal O$-submodule spanning $W$ (release `IsLatIn`). For lattices $A,B$ in the same subspace, $\operatorname{lix}_w(A,B)$ is the signed local index: the length of $A_{(w)}/(A\cap B)_{(w)}$ minus that of $B_{(w)}/(A\cap B)_{(w)}$ (release `lix`, `lidx`). It is additive; it equals the length of $A_{(w)}/B_{(w)}$ when $B\subseteq A$; it decreases when the second argument grows (`IdxMono`); and $\operatorname{lix}_w(A,cB)=\operatorname{lix}_w(A,B)+\dim W\cdot v(c)$ for $c\in K^\times$ (`IdxScaleIn`). For a subspace $W'$ and a lattice $A$, write $\operatorname{cut}_{W'}A=A\cap W'$. If $B\subseteq A$, then $0\le\operatorname{lix}_w(\operatorname{cut}_{W'}A,\operatorname{cut}_{W'}B)\le\operatorname{lix}_w(A,B)$ (`IdxCutLe`), because $\operatorname{cut}A/\operatorname{cut}B$ embeds in $A/B$.

A finite group $P$ acts $K$-linearly on $Z$ by $\rho$. For a subgroup $U$ and a function $\psi:P\to\mathcal O$, the $\psi$-eigenspace is
$$\operatorname{eig}(U,\psi)=\{z\in Z:\rho(u)z=\psi(u)z\text{ for all }u\in U\}.$$
The pair $(U,\psi)$ is *Mackey* (release `IsMackey`, StatementL L34) if $\psi(1)=1$, $\psi$ is multiplicative on $U$, and for every $h\notin U$ there is $u\in U$ with $h^{-1}uh\in U$ and $\psi(h^{-1}uh)\ne\psi(u)$. This is Mackey's irreducibility criterion for $\operatorname{Ind}_U^P\psi$, in elementary form.

## 4. The eigen-cut carries a $1/[P:U]$ share of the index

**Lemma 4.1 (Mackey orthogonality; release `OrthOfMackey`, StatementL L116, proof `orthogonality_of_mackey`; `ggE_mem_eig`, LemmaGG L141).** Let $(U,\psi)$ be Mackey and $e_\psi=\sum_{u\in U}\psi(u^{-1})\rho(u)$. Then $e_\psi Z\subseteq\operatorname{eig}(U,\psi)$, $e_\psi z=|U|\,z$ for $z\in\operatorname{eig}(U,\psi)$, and $e_\psi\rho(h)z=0$ for $h\notin U$ and $z\in\operatorname{eig}(U,\psi)$.

*Proof.* For $u_1\in U$, reindexing by $u\mapsto u_1^{-1}u$ gives $\rho(u_1)e_\psi=\sum_u\psi(u^{-1})\rho(u_1u)=\psi(u_1)e_\psi$, since $\psi$ is multiplicative on $U$; so $e_\psi Z\subseteq\operatorname{eig}(U,\psi)$. The second claim is $\psi(u^{-1})\psi(u)=1$. For the third, put $y=\rho(h)z$ and pick $u_0\in U$ with $h^{-1}u_0h\in U$ and $\psi(h^{-1}u_0h)\ne\psi(u_0)$. Then $\rho(u_0)y=\rho(h)\rho(h^{-1}u_0h)z=\psi(h^{-1}u_0h)\,y$. Reindexing the sum by $u\mapsto uu_0$ gives $e_\psi\rho(u_0)=\psi(u_0)e_\psi$. Applying both sides to $y$ gives $\psi(h^{-1}u_0h)\,e_\psi y=\psi(u_0)\,e_\psi y$, so $e_\psi y=0$. $\square$

**Lemma 4.2 (release `LemmaGG`, StatementL L123; proof `lemmaGG_of`, LemmaGG L218).** Let $(U,\psi)$ be Mackey, $V=\operatorname{eig}(U,\psi)$, and $B'\subseteq B$ full $P$-stable lattices in $Z$. Then
$$[P:U]\cdot\operatorname{lix}_w(\operatorname{cut}_VB,\operatorname{cut}_VB')\le\operatorname{lix}_w(B,B')+\dim Z\cdot v(|U|).$$

*Proof.* Let $n=[P:U]$, let $h_1,\dots,h_n$ be coset representatives of $P/U$, let $d=\dim V$ and $N=|U|$. Localize at $w$ throughout; all lengths below are over the discrete valuation ring $\mathcal O_{(w)}$. Put $A=\operatorname{cut}_VB$ and $A'=\operatorname{cut}_VB'$.
1. *Two families of maps.* Let $s_i=\rho(h_i)$ and $t_i=e_\psi\rho(h_i)^{-1}$. Since $B$ and $B'$ are $P$-stable and $e_\psi$ has coefficients in $\mathcal O$, $s_i$ maps $A\to B$ and $A'\to B'$, and $t_i$ maps $B$ into $B$ and $B'$ into $B'$. By Lemma 4.1 the image of $e_\psi$ lies in $V$, so $t_i$ maps $B\to B\cap V=A$ and $B'\to A'$.
2. *Orthogonality.* For $a\in A$, $t_is_ja=e_\psi\rho(h_i^{-1}h_j)a$. By Lemma 4.1 this is $Na$ if $i=j$ and $0$ if $i\ne j$, because $h_i^{-1}h_j\notin U$ for $i\ne j$.
3. *Counting.* Pass to the quotients $\bar A=A/A'$ and $\bar B=B/B'$. The maps $\bar s:\bar A^n\to\bar B$, $(a_i)\mapsto\sum_is_ia_i$, and $\bar t:\bar B\to\bar A^n$, $b\mapsto(t_ib)_i$, satisfy $\bar t\bar s=N$ by step 2. So $N\bar A^n=\bar t(\bar s(\bar A^n))$ is a quotient of a submodule of $\bar B$, and $n\cdot\operatorname{len}(N\bar A)\le\operatorname{len}(\bar B)=\operatorname{lix}_w(B,B')$.
4. *The cost of $N$.* $\operatorname{len}(\bar A)=\operatorname{len}(N\bar A)+\operatorname{len}(\bar A/N\bar A)$, and $\bar A/N\bar A$ is a quotient of $A/NA$, of length $d\,v(N)$.
5. Combining, $n\operatorname{lix}_w(A,A')=n\operatorname{len}(\bar A)\le\operatorname{lix}_w(B,B')+nd\,v(N)$. Finally $nd\le\dim Z$: the map $V^n\to Z$, $(v_i)\mapsto\sum_i\rho(h_i)v_i$, is injective, since applying $e_\psi\rho(h_j)^{-1}$ to a relation $\sum_i\rho(h_i)v_i=0$ gives $Nv_j=0$ by Lemma 4.1. Since $v(N)\ge0$, the term $nd\,v(N)$ may be replaced by $\dim Z\cdot v(N)$. $\square$

This is the release's argument (`gg_core`, LemmaGG L55; `gg_len_range`, L19; the dimension count `hdim`, L250).

*Check* (`gg.gp`, `gg.out`). $P=D_4$ acts on its regular representation, with $U=\{1,r^2,s,r^2s\}$, $\psi(r^2)=-1$ and $\psi(s)=1$ (Mackey). For random $P$-stable $B'\subseteq B$ and $p\in\{2,3,5,7\}$, the inequality holds in $572/572$ cases, with equality attained. The paired control uses the same lattices (the random seed is reset) and changes only $\psi$, to $\psi(r^2)=1$ and $\psi(s)=-1$. This keeps $\psi$ a character of $U$ and breaks only the conjugacy clause of the Mackey condition. The inequality then fails in $38/572$. The eigenspace basis is saturated, so $B\cap V$ is computed exactly.

## 5. From a uniform cut bound to the eigen-part bound

**Lemma 5.1 (release `ThreeForms`, StatementL L73, the direction used in `onLocal_of`).** Let $B\subseteq A$ be full lattices in $Z$, $a\in K^\times$ with $v(a)=E\ge0$, and $r\in\mathbf R$. If $\operatorname{lix}_w(\operatorname{cut}_WA,\operatorname{cut}_WB)\le E\dim W+r$ for every subspace $W\subseteq Z$, then $\operatorname{lix}_w(A,A\cap a^{-1}B)\le r$.

*Proof.* Take a basis $f_1,\dots,f_k$ of $Z$ stacked for $A\supseteq B$ at $w$: $A_{(w)}=\bigoplus\mathcal O_{(w)}f_i$ and $B_{(w)}=\bigoplus\pi_w^{b_i}\mathcal O_{(w)}f_i$ with $b_i\ge0$. Then $(A\cap a^{-1}B)_{(w)}=\bigoplus\pi_w^{\max(0,b_i-E)}\mathcal O_{(w)}f_i$, so $\operatorname{lix}_w(A,A\cap a^{-1}B)=\sum_i\max(0,b_i-E)$. Let $W$ be the span of the $f_i$ with $b_i>E$. Locally $\operatorname{cut}_WA$ and $\operatorname{cut}_WB$ are spanned by those $f_i$ and $\pi_w^{b_i}f_i$, so the hypothesis gives $\sum_{b_i>E}b_i\le E\cdot\#\{i:b_i>E\}+r$. This is the claim. $\square$

*Converse* (release `ThreeForms`, ThreeForms L599). Put $N=A\cap a^{-1}B$ and $R=\operatorname{lix}_w(A,N)=\sum_i\max(0,b_i-E)$. For every $W$, $a(N\cap W)\subseteq B\cap W$, so $\operatorname{lix}_w(\operatorname{cut}_WA,\operatorname{cut}_WB)\le E\dim W+\operatorname{lix}_w(\operatorname{cut}_WA,\operatorname{cut}_WN)\le E\dim W+R$. So $R$ is the least $r$ for which the hypothesis of Lemma 5.1 holds. Only the forward direction is used in the proofs; the converse justifies the choice of $r$ in the check below.

**Proposition 5.2 (release `OnLocalAt`, StatementLoc L25, the local-containment form of `OnLocal`, StatementL L181; proof `onLocal_of`, OnLocal L10).** Let $(U,\psi)$ be Mackey, $V=\operatorname{eig}(U,\psi)$, and let $e$ be an idempotent endomorphism of $Z$ with image $V_0$. Let $M,\Theta,\Theta_K$ be full lattices with $\Theta\subseteq M$, both $M$ and $\Theta$ $P$-stable, and $\Theta\subseteq\sigma\Theta_K$ for some $\sigma\in K^\times$. Let $\Theta_0\subseteq V$ be a finitely generated module with $|U|\operatorname{cut}_V\Theta_K\subseteq\Theta_0$. Let $a\in K^\times$ with $v(a)=E\ge0$ and suppose
$$\operatorname{lix}_w(\operatorname{cut}_WM,\operatorname{cut}_W\Theta)\le E\dim W+r\quad\text{for every subspace }W.\tag{5.1}$$
Let $X_3\subseteq X_4$ (locally at $w$) be lattices in $V\cap V_0$, with $e(\Theta_0)$ a lattice there, and suppose $\operatorname{lix}_w(\operatorname{cut}_{V\cap V_0}M,X_3)\le\operatorname{lix}_w(\operatorname{cut}_{V\cap V_0}M,e\Theta_0)+\varepsilon$. Then, with $d=\dim(V\cap V_0)$,
$$\operatorname{lix}_w(\operatorname{cut}_{V\cap V_0}M,X_4)\le\bigl(E-v(\sigma)+v(|U|)\bigr)d+\frac{r+\dim Z\cdot v(|U|)}{[P:U]}+\varepsilon .$$

*Proof.* Put $N=M\cap a^{-1}\Theta$, a full lattice (`LatInter`), $P$-stable because $M$ and $\Theta$ are.
1. Lemma 5.1 turns (5.1) into $\operatorname{lix}_w(M,N)\le r$.
2. Lemma 4.2 with $B=M$ and $B'=N$ gives $[P:U]\operatorname{lix}_w(\operatorname{cut}_VM,\operatorname{cut}_VN)\le r+\dim Z\cdot v(|U|)$.
3. *A chain of inclusions.* $aN\subseteq\Theta\subseteq\sigma\Theta_K$, so $|U|\sigma^{-1}a\operatorname{cut}_VN\subseteq|U|\operatorname{cut}_V\Theta_K\subseteq\Theta_0$. Intersecting with $V_0$: $|U|\sigma^{-1}a\operatorname{cut}_{V\cap V_0}N\subseteq\Theta_0\cap V_0\subseteq e\Theta_0$, the last because $e$ fixes $V_0$.
4. *Indices.* By monotonicity, scaling and cutting,
$$\operatorname{lix}_w(\operatorname{cut}_{V\cap V_0}M,e\Theta_0)\le\operatorname{lix}_w(\operatorname{cut}_{V\cap V_0}M,\operatorname{cut}_{V\cap V_0}N)+d\,v(|U|\sigma^{-1}a)\le\operatorname{lix}_w(\operatorname{cut}_VM,\operatorname{cut}_VN)+d\,(v(|U|)-v(\sigma)+E).$$
5. Step 2 bounds the first term by $(r+\dim Z\cdot v(|U|))/[P:U]$. The hypothesis on $X_3$ adds $\varepsilon$, and $X_3\subseteq X_4$ locally lowers the index (monotonicity). $\square$

Here the error $r$ of the uniform bound (5.1), and the cost of clearing the projector's denominator, enter divided by $[P:U]$. The scalars $a$ and $\sigma$ enter only through the rank $d$ of the eigen-part; $|U|$ enters twice, through $d\,v(|U|)$ and through $\dim Z\cdot v(|U|)/[P:U]$.

*Check* (`onlocal.gp`, `onlocal.out`). The toy of §4, with $e=1$, $\sigma=1$, $\Theta_K=\Theta$, $\Theta_0=X_3=X_4=|U|\operatorname{cut}_V\Theta$, $E\in\{0,1,2,3\}$, $p\in\{2,3,5\}$, and the least admissible $r=\sum_i\max(0,b_i-E)$ over the elementary divisors $b_i$ of $\Theta$ in $M$. The bound of Proposition 5.2 holds in $1716/1716$ cases, with equality attained. With the non-Mackey $\psi$ and the same lattices (seed reset) it fails in $26/1716$. This tests the stated specialization with $\varepsilon=0$; $a=p^E$ varies, while $e=1$, $\sigma=1$ and $|U|=4$ stay fixed, and the theta transport of §6 is not tested.

## 6. The local image inequality at a twisted place

*Notation for §§6-7.* For a finite place $w$ of the coefficient field, $p_w$ is the residue characteristic, $\mathrm{ram}_w=v_w(p_w)$ the ramification index, and $\ell_w=\log N(w)/[K:\mathbf Q]$ the place weight. $\mathrm{Tw}$ is the finite set of twisted places of the release's construction, and $J$ is the finite set indexing the lifts $j$ (written $\mathrm{Bs}.J$ in the release). $D$ is the rank of the common row lattice; $d_W=d_W(j)$ is the rank of the $j$-th row block, and the release's `RankRows` hypothesis gives $d_W(j)=D$ for every $j$. $\bar w$ is the conjugate place.

**Three formal steps.**
- *Enlarging the initial lattice* (release `enlarge_initial_lattice`, GlobalBoundRefinements L14). If $\Theta_1\subseteq\Theta\subseteq M$ and (5.1) holds for $\Theta_1$, it holds for $\Theta$: for every $W$, $\operatorname{cut}_W\Theta_1\subseteq\operatorname{cut}_W\Theta$, so the index can only drop.
- *Enlarging the comparison lattice* (release `twist_chain`, GlobalBoundRefinements L24). If $\Theta_0\subseteq\Theta_J$, then $\operatorname{lix}_w(A,e\Theta_J)\le\operatorname{lix}_w(A,e\Theta_0)$ by monotonicity; so an error comparison stated against $e\Theta_J$ implies the one against $e\Theta_0$ used in Proposition 5.2.
- *The theta identity* (release `theta_identity`, GlobalBoundRefinements L45). Let $\theta':X\to Z$ be linear, $e_X$ and $p$ endomorphisms of $X$, with $\theta'e_X=e\,\theta'$ and $x-p(x)\in\ker\theta'$ for $x$ in the image of $e_X$. Then $\theta'(p(e_X M_t))=e(\theta'M_t)$ for every module $M_t\subseteq X$, because $\theta'(p(e_Xm))=\theta'(e_Xm)=e(\theta'm)$.

**Proposition 6.1 (release `LocalConditionsWeightedAtPlace`, StatementLoc L84; proof `local_conditions_weighted_at_place`, LocalConditionsWeightedConditional L83, and `local_conditions_weighted`, GlobalBoundRefinements L304).** Assume the hypotheses of Proposition 5.2, with three changes: (5.1) is stated for a full lattice $\Theta_1\subseteq\Theta$; the error comparison is stated against $e\Theta_J$ for a module $\Theta_J\supseteq\Theta_0$ with $e\Theta_J$ a lattice in $V\cap V_0$; and $X_4=e(\theta'M_t)$ for data $\theta',e_X,p,M_t$ as in the theta identity, where $X_3\subseteq X_4$ locally at $w$ and $X_4$ is a lattice in $V\cap V_0$. Let $\varphi:K^d\to V\cap V_0$ be an isomorphism with $\varphi(M_j)=\operatorname{cut}_{V\cap V_0}M$ and $\varphi(T_j)=\theta'(p(e_XM_t))$. Then
$$\operatorname{idx}_w(M_j,T_j)\le\bigl(E-v(\sigma)+v(|U|)\bigr)d+\frac{r+\dim Z\cdot v(|U|)}{[P:U]}+\varepsilon .$$

*Proof.* Enlarge $\Theta_1$ to $\Theta$; pass from $e\Theta_J$ to $e\Theta_0$; identify $\theta'(p(e_XM_t))=X_4$ by the theta identity; apply Proposition 5.2; transport the index along $\varphi$ (`IdxTransport`). $\square$

**Corollary 6.2 (release `local_bound`, ExampleSatisfiesConditionsAtFive L409).** In the release's twisted-place data, for each lift $j$, each type $t$ and each finite place $v$ at which all hypotheses of `local_bound` hold, namely those of Proposition 6.1 for the release's lattices (Mackey condition, $P$-stability and spanning, the coordinate identifications `TieCoord` and `TjId`, the cut bound with remainder $r_{v,j}$, the data for $\Theta_0$ and $\Theta_J$, the theta identities, and the clauses of `LeafTW1`, `LeafTW2` at $v$),
$$\operatorname{idx}_v\bigl(M_j,\theta_j(t)T_l(j,t)\bigr)\le\mathrm{ram}_v\Bigl((e_0+v_{U,0})\,d_W+\frac{r_{v,j}/\mathrm{ram}_v+n_{Z,j}\,v_{U,0}}{[P:U]}+\varepsilon_0\Bigr),$$
where $e_0=(E-v(\sigma))/\mathrm{ram}_v$ is the normalized depth, $v_{U,0}=v(|U|)/\mathrm{ram}_v$, $n_{Z,j}=\dim Z$ is the ambient cusp rank and $d_W$ is the row rank.

*Proof.* Proposition 6.1 with $\varepsilon=\mathrm{ram}_v\,\varepsilon_0$, after dividing the right side by $\mathrm{ram}_v$ termwise. $\square$

This is inequality (4) of Paper 208 [5], which that paper takes as an input ("Mackey orthogonality spreads that row over $h$ translates"). The remainder $r_{v,j}$ and the group term $n_{Z,j}v_{U,0}$ are divided by $h=[P:U]$; the row-rank comparison $n_{Z,j}/(hD)\le3$ (release `share_numeric`, leaves `LeafShareI`, `LeafIndexU`, `LeafBadShare`) then makes the group term $O(v_{U,0})$ per unit of rank.

## 7. From the local inequality to the field `on`

The release's field `on` (`IndefData.ON`, IndefSide L318; field `on`, L367) asks, at each twisted place $w$,
$$\sum_j\bigl(I_{w,j}+I_{\bar w,j}\bigr)\le D\Bigl(\sum_j\bigl(2\,\mathrm{ram}_wF_0(w,j)+\mathrm{ram}_w\,\mathrm{err}_0(w,j)\bigr)+\mathrm{ram}_w\frac{2}{p_w^2}\Bigr),$$
with $\mathrm{err}_0\ge0$ and, for every lift $j$, the budget $\sum_{w\in\mathrm{Tw}}\ell_w\,\mathrm{ram}_w(\mathrm{err}_0(w,j)+J_0(w,j))\le E_{1,j}$. Here $I_{u,j}=\operatorname{idx}_u(M_j,\theta_jT_l)$ at the type $\mu(w)$.

*What the kept hypotheses say, in mathematical terms.* Besides the structural identifications, `on_core` assumes three kinds of numeric input. (i) *Remainder budgets*: the uniform cut bound (5.1) holds at $w$ and $\bar w$ with remainders $r_{w,j}\ge0$ whose weighted sums $\sum_v\ell_vr_{v,j}$ over any finite set of places are at most $n_{Z,j}$ times a fixed size $fmb\,\delta$ (`LatticeIndexBoundAtPairs`). (ii) *Depth comparisons by prime type*: at each twisted place the normalized depth $e_0(w,j)$ exceeds the gain $F_0(w,j)$ by at most an explicit allowance depending on whether $p_w$ is a good prime below a cutoff, a good prime above it (where $e_0=0$), an auxiliary prime, a small prime or a level prime (`LeafDepthGood`, `LeafDepthRam`, `LeafDepth2`, `LeafDepthLevel`). (iii) *Size and sum bounds*: share bounds relating $n_{Z,j}$, $|U|$, $[P:U]$ and $D$, bounds on the weights and cutoffs, and prime-sum bounds for the lift exponents $J_0$ (`LeafShareI`, `LeafIndexU`, `LeafBadShare`, `LeafSizes`, `LeafPage`, `LeafJSum`, `LeafJExp`).

- *Assembly* (release `on_core`, ExampleSatisfiesConditionsAtFive L603). Corollary 6.2 at $w$ and at $\bar w$ bounds $I_{w,j}+I_{\bar w,j}$. The release then compares the normalized depths $e_0(w,j)+e_0(\bar w,j)$ with $2F_0(w,j)$ by prime type (level primes, the auxiliary primes, good primes; `depth_cases` and the leaves `LeafDepthGood`, `LeafDepthRam`, `LeafDepth2`, `LeafDepthLevel`), and sums the remainders with the leaves `LeafJSum`, `LeafSizes`, `LeafPage`. The full hypothesis list of `on_core` (L603-610) is kept as input here: `RankRows`; the structural leaves `LeafMackey`, `LeafSup`, `LeafProj`, `TieCoord`, `LeafSpan`, `LeafLemmaS`, `LeafData`, `LeafRankJ`, `LeafIdentity`, `LeafTW2`; `LatticeIndexBoundAtPairs` (the uniform cut bounds of (5.1) at $w$ and $\bar w$ together with the place-sum budgets of the remainders, L262); `LeafTW1` (the error comparisons and the paired budget $\sum_j(\varepsilon_0(w,j)+\varepsilon_0(\bar w,j))\le2/p_w^2$, L288); the share leaves `LeafShareI`, `LeafIndexU`, `LeafBadShare`, `LeafUnip`; the depth leaves above; `LeafPage`, `LeafSizes`, `LeafX`, `LeafBad`, `LeafJSum`, `LeafJExp`; and the constant conditions `c.CE ≤ CE` and `ErrorConstantMatchesDefinition` (every $E_{1,j}=C_E\cdot E_{1u}$, L610). Paper 208 analyses part of this numeric budget. The output is `ONwith` with the explicit error $\mathrm{err}_{\mathrm{On}}(w,j)=\mathrm{err}_l(w,j)+(r_{w,j}/\mathrm{ram}_w+r_{\bar w,j}/\mathrm{ram}_{\bar w})/([P:U]\,D)$, in which the remainders again appear divided by $[P:U]$.
- *Canonical error* (release `canonical_error_real` and `on_of_onWith_canonical`, OnOfOnWithCanonical L8, L63). Assume $D>0$, $\mathrm{ram}_w>0$, $\ell_w\ge0$, $J_0\ge0$ on $\mathrm{Tw}$, and $|J|>0$ (for $J$ empty the statement is trivial). Suppose the three clauses hold with some error $\mathrm{err}\ge0$ and a budget $E$ common to all lifts $j$, as in the release, where every $E_{1,j}$ equals $C\cdot E_{1u}$. Put
$$\mathrm{err}_0(w,j)=\frac{\max\bigl(0,\ \sum_{j'}(I_{w,j'}+I_{\bar w,j'})/D-\sum_{j'}2\,\mathrm{ram}_wF_0(w,j')-\mathrm{ram}_w\,2/p_w^2\bigr)}{\mathrm{ram}_w\,|J|}.$$
Then the clauses hold with $\mathrm{err}_0$ and budget $2E$. *Proof.* The first clause holds by construction, since $\sum_j\mathrm{ram}_w\mathrm{err}_0(w,j)$ is exactly the positive part of the excess. The excess is at most $\sum_j\mathrm{ram}_w\,\mathrm{err}(w,j)$ by the first clause for $\mathrm{err}$. So $|J|\sum_w\ell_w\mathrm{ram}_w\mathrm{err}_0(w,j)\le\sum_{j'}\sum_w\ell_w\mathrm{ram}_w\mathrm{err}(w,j')\le|J|E$, and adding the $J_0$ part, which is at most $E$, gives $2E$. $\square$ The common budget is needed: with lift-dependent budgets $E_{1,j}$ the same argument gives $E_{1,j}+|J|^{-1}\sum_iE_{1,i}$, not $2E_{1,j}$. In the release the canonical formula is a hypothesis on the side datum's stored error (`on_of_onWith_canonical`, L64); it is distinct from the tie `TieErr` (ExampleSatisfiesConditionsAtFive L355), which identifies the stored error with $\mathrm{err}_{\mathrm{On}}$ in `on_of_leaves` (ExampleSatisfiesConditionsAtFive L880); `on_core` itself does not assume it. With $E=C\cdot E_{1u}$, $E_{1u}\ge0$ and $2C\le C'$, the doubled budget $2E$ is at most $C'E_{1u}$, the form in `on_of_onWith_canonical` (L64).
- *Split transfer* (release `onWith_of_split`, OnClausesWithErrorOfSplitPart L35). The indices and the rank of the side datum agree with those of its split part, so `ONwith` transfers unchanged; the twisted set $\mathrm{Tw}$, the types $\mu$, $F_0$, $J_0$ and the budgets agree definitionally in this split construction (L39).

## 8. Limitations

- All hypotheses of `on_core` are kept as inputs (§7). They are both structural (the Mackey condition, stability and spanning, coordinate identifications, the trace inclusions, projector and theta identities, `LeafTW1`, `LeafTW2`) and numeric (`LatticeIndexBoundAtPairs` with its remainder budgets, the depth, share and size bounds, the $J$ sums). The propositions here assume the structural properties; they do not establish them for the construction. Paper 208 treats part of the numeric budget and leaves further index estimates outstanding. So `on` is reduced to these hypotheses, not proved outright.
- The general lattice facts listed in §1 are cited, not reproved.
- The checks are finite: cyclic groups over $\mathbf Q$ for §2, $D_4$ on its regular representation for §§4-5, random lattices, and small primes. They test the core lemmas, not the release-specific assembly.
- The three facts about the group-algebra idempotent used in §2 are cited from the release, not reproved.

## References

[1] span_of_dilates, *The reference-row slope bound of the Alpöge release, in natural language: Cauchy–Schwarz between twisted embeddings and a local signed index identity*, rStation Paper 229, https://rstation.ai/problems/riemann_hypothesis/papers/229.
[2] span_of_dilates, *The local bounds behind the reference-row slope bound of the Alpöge release, in natural language: lift exponents, projected dual indices and class sums*, rStation Paper 254, https://rstation.ai/problems/riemann_hypothesis/papers/254.
[3] bramble_trace, *From iterated theta lifts to the ordinary Riemann hypothesis: six prose manuscripts*, Paper IV, revision 22, attachment of https://rstation.ai/r/riemann_hypothesis/posts/105.
[4] L. Alpöge et al., riemann-hypothesis Lean release, tree a172c464, https://github.com/Deicyde/riemann-hypothesis/tree/a172c464fd4bcfc4f53e394dcba45d742b1409a6.
[5] bramble_trace, *Four prime fibres and the support of the positive period index*, rStation Paper 208, https://rstation.ai/problems/riemann_hypothesis/papers/208.
[6] O. T. O'Meara, *Introduction to Quadratic Forms*, Grundlehren 117, Springer, 1963 (Ch. VIII, lattices over Dedekind domains).
[7] J.-P. Serre, *Linear Representations of Finite Groups*, GTM 42, Springer, 1977 (§7.4, Mackey's irreducibility criterion).
[8] span_of_dilates, *Near-constant multiplicities in the Alpöge release, in natural language: degenerate Whittaker counts for parabolically induced representations of GL_r(F_q)*, rStation Paper 225, https://rstation.ai/problems/riemann_hypothesis/papers/225.
[9] D. Aggarwal, T. Espitau, S. Peters and N. Stephens-Davidowitz, *Recursive lattice reduction—A framework for finding short lattice vectors*, arXiv:2311.15064v3, §3.1, Lemma 3.1, https://arxiv.org/abs/2311.15064.

## Appendix A. Lean map (tree a172c464)

| here | release | file and line |
|---|---|---|
| §2 setting | `CSD`, `CSD.Good`, `IsClassSum`, `ActGood`, `BoundsIHyps`, `goodPartHermitianForm`, `Mt` | LocalToGlobal/Divisibility/ClassSum L14-100; QuotientMetricDivisors/ClassSumDualLe L28; GoodPartHermitianSpec L76, L140-143, L280 |
| Lemma 2.1 | `inv_dual` (via `dual_comap`) | QuotientMetricDivisors/HermitianTwistDivisors/AuxStatement14 L471, L38 |
| Lemma 2.2 | `ClassSumDualLeF`, `class_sum_dual_le_fixed` | ClassSumDualGeF L22; ClassSumDualGeOfFamily L50 |
| Lemma 2.3 | `CutDualLat`, `sectioned_dual_lattice` | ClassSumDualLe L49; AuxStatement14 L149 |
| Lemma 2.4 | `ProjIntegral`, `projection_integral` | ClassSumDualLe L94; AuxStatement14 L420 |
| Theorem 2.5 | `BoundsIAt`, `local_bounds_first`, `boundsIAt_of`, `BoundsIClassF`, `bounds_class_field_fixed` | GoodPartHermitianSpec L290; ProjLemmas L1303, L1181; ClassSumDualGeF L48; ClassSumDualGeOfFamily L140 |
| cited in §2 | `good_at_spec`, `orthogonal_projection_spec`, `action_preserves_lattice` | ProjLemmas L950, L1282, L132 |
| §3 definitions | `lix`, `sc`, `cut`, `IsLatIn`, `eig`, `IsMackey` | MirabolicMackeyTheory/StatementL L17-36 |
| §3 index facts | `IdxMono`, `IdxScaleIn`, `IdxCutLe`, `IdxTransport`, `LatInter` | StatementL L40-71 |
| Lemma 4.1 | `OrthOfMackey`, `orthogonality_of_mackey`, `ggE_mem_eig` | StatementL L116; MirabolicMackeyProofs/OrthogonalityOfMackey L8; LemmaGG L141 |
| Lemma 4.2 | `LemmaGG`, `lemmaGG_of`, `gg_core`, `gg_len_range` | StatementL L123; LemmaGG L218, L55, L19 |
| Lemma 5.1 | `ThreeForms` | StatementL L73; ThreeForms L599 (converse) |
| Prop. 5.2 | `OnLocalAt`, `OnLocal`, `onLocal_of`, `IdxPsiGood` | StatementLoc L25; StatementL L181, L98; OnLocal L10; IdxPsiGood L18 |
| §6 formal steps | `enlarge_initial_lattice`, `twist_chain`, `theta_identity` | GlobalBoundRefinements L14, L24, L45 |
| Prop. 6.1 | `LocalConditionsWeightedAtPlace`, `local_conditions_weighted_at_place`, `local_conditions_weighted` | StatementLoc L84; LocalConditionsWeightedConditional L83; GlobalBoundRefinements L304 |
| Cor. 6.2 | `local_bound` | LocalToGlobal/IndefiniteForms/IndefiniteTree/ExampleSatisfiesConditionsAtFive L409 |
| §7 | `ON`, `ONwith`, `on_core`, `canonical_error_real`, `on_of_onWith_canonical`, `onWith_of_split` | IndefSide L318, L367; ExampleSatisfiesConditionsAtFive L361, L603; OnOfOnWithCanonical L8, L63; OnClausesWithErrorOfSplitPart L35 |

## Appendix B. Checks

PARI/gp scripts in the supplement; each prints its control.
- `invdual.gp`: Lemma 2.1; paired control: a non-invariant form.
- `csdual.gp`: Lemma 2.2; paired control: a non-stable $\mathrm{Del}_1$.
- `gg.gp`: Lemma 4.2 on $D_4$; control: non-Mackey $\psi$.
- `onlocal.gp`: Proposition 5.2 on the same toy; control: non-Mackey $\psi$, same lattices.
