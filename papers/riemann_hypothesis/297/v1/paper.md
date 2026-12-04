# A Greenberg–Wiles inequality without local duality in the Alpöge release, in natural language: unit symbols at split primes and Higman averaging

## 0. Where this step sits, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run". No independent build or Comparator verification is claimed here. Declarations are cited from `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), with paths relative to `src/` and line numbers at that commit. File names without a directory refer to `src/Lib/ClassField/GreenbergWiles/`. The same argument is present in Sernau's earlier arrangement `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`: there `grh-compact/src/Lib/ClassField/GreenbergWiles/GreenbergWilesBound.lean` proves `SplitPlaces.hasFewCocycles_of_central`, the counterpart of Theorem A below.

**Use in the route.** The Selmer-length part of the route bounds the length of a dual Selmer group from below. Liu's written proof invokes the Greenberg–Wiles formula, citing Darmon–Diamond–Taylor [4, Thm. 2.19], in §§27.4 and 29.3. The release proves the inequality it needs in-house, without local duality. Its note at `CocycleCounts.lean:44–52` reads: "No local duality is used: the dual Selmer group is replaced by linear relations among the values of a cocycle on tame inertia at the split places." Two accepted rStation papers take results of this part as inputs:
- `riemann_hypothesis_257` imports the specialisation of Theorem B described in §6, as a published Greenberg–Wiles bound;
- `riemann_hypothesis_263` uses, as part of its input contract IC-1 ("global relation existence and Higman–Selmer counting"), the relation-existence result of Lemma 5.1 and the projective upper bound of Proposition 3.5, combined with Lemma 5.2.

This paper gives a natural-language account of the release's argument. I have not located an account of this complete argument in the material searched (Liu's text and the saved texts of rStation papers 1–295); no priority claim is made.

**What is proved here.** All results are conditional on standard number theory, which is named rather than proved: Kummer theory, local and global class field theory (Artin reciprocity and the existence theorem in idelic form), Dirichlet's unit theorem in its equivariant form, and Chebotarev's density theorem. There are two main results.
- **Theorem A** (§4) is an upper bound $|\mathcal C(V)|\le|V|^{|J|+1}$ for *trivialised cocycles* of a finite module $V$ killed by $\ell^r$. It holds when a central element $z$ with $\chi_\ell(z)=1$ acts on $V$ without fixed points and the Frobenii at a family $J$ of split primes detect roots of units.
- **Theorem B** (§5) is the lower bound for the module of *relations* that the applications use:
$$|Z_D(\varnothing)|\,|M|^{|S|+r_\infty(K)}\le|\operatorname{Rel}_D(T)|\,|M|\prod_{v\in S}|A_v|.$$
Its shape is that of a Greenberg–Wiles inequality: the dual Selmer group is replaced by $\operatorname{Rel}_D(T)$, a module of functions on the Galois group that satisfy power-residue reciprocity at all split families outside $T$. No identification of $\operatorname{Rel}_D(T)$ with a Selmer group is claimed.

The route to Theorem A has three stages.
- An exact count for modules that are projective in Higman's sense (§3). It combines power-residue symbols at the split primes, their reciprocity law and its converse (§2), Higman averaging and Dirichlet's theorem.
- An embedding of every module into such a projective module that preserves the central condition. Sylow restriction, dévissage and a corrected corestriction give lifting along short exact sequences.
- Cartan's principle (Serre [9, §16.1, Thm. 35]), which turns lifting and the projective count into the bound for all modules.

**Difference from Liu's written proof.** Liu applies the Greenberg–Wiles formula to ordinary dual Selmer groups ([7], §27.4 and §29.3). In this argument the release uses a module of relations in place of an ordinary dual Selmer group, and it counts cocycles together with chosen trivialisations at the places above the level. Its downstream definition `dualSelmer` (`New/Congruences/Selmer/Count.lean:278`) is this relation module; no identification with an ordinary dual Selmer group is asserted here. §6 records where the two meet in the applications.

**Scope.** Proved here: Theorems A and B and the lemmas of §§2–5, from the named inputs. Not treated: the proofs of the named inputs, the downstream Selmer-length arguments of Papers 257 and 263 (beyond the interface in §6), and the construction of the relation settings in the applications.

## 1. Setting, definitions and the two theorems

Fix $\Omega=\overline{\mathbb Q}$, a number field $K\subset\Omega$ and $G=\operatorname{Gal}(\Omega/K)$. For a prolongation $B$ to $\Omega$ of a finite place $v$, write $D_B\supseteq I_B$ for its decomposition and inertia groups. An arithmetic Frobenius induces $x\mapsto x^{\mathrm Nv}$ on the residue field. Write $\bar\chi_m:G\to(\mathbb Z/m)^\times$ for the action on $\mu_m$ and $\chi_\ell:G\to\mathbb Z_\ell^\times$ for the full $\ell$-adic cyclotomic character. $Z^1$ denotes continuous cocycles. Modules are discrete $R[G]$-modules for a commutative ring $R$, with action $\rho$.

**Split data** (`SelmerLevels.lean:285`). Let $m,N\ge1$, let $U\triangleleft G$ be open, $L=\Omega^U$, $\Delta=G/U$, and $J$ a finite set. A *split datum* $s$ for $(m,N,U,J)$ consists of:
- (S1) $U$ fixes $\mu_m$, and $m\mid N$;
- (S2) distinct finite places $v_i\nmid N$ ($i\in J$), prolongations $B_i\mid v_i$ and arithmetic Frobenii $\phi_i\in D_{B_i}\cap U$;
- (S3) every inertia group above a finite place not dividing $N$ lies in $U$;
- (S4) a set $I\subseteq G$ that is exactly the union of the inertia groups $I_B$ above the finite places $v\nmid N$ with $v\notin\{v_i\}$;
- (S5) for every intermediate field $K\subseteq F\subseteq L$, the primes of $F$ above $N$ generate $\operatorname{Cl}(F)$.

By (S2)–(S3), $D_{B_i}\subseteq U$, so the $v_i$ split completely in $L$. Put $E=E_{L,N}=\mathcal O_L[1/N]^\times$. The datum *detects roots* (`SelmerLevels.lean:342`) if every $y\in\Omega^\times$ with $y^m\in E$ that is fixed by all $\phi_i$ is fixed by $U$.

**Trivialised cocycles** (`SplitPrimeReciprocity.lean:70`). Let $X=X_N$ be the $G$-set of the places of $\Omega$ above $N$ together with the infinite places. For a module $V$ put
$$\mathcal C(V)=\mathcal C_{N,I}(V)=\{(f,c):\ f:X\to V,\ c:G\to V\text{ continuous},\ c|_I=0,\ \rho(g)f(x)=f(gx)+c(g)\ (g\in G,x\in X)\}.$$
Since $X\neq\varnothing$, $c$ is a cocycle. On the stabiliser $G_x$ it is the coboundary of $f(x)$, so $c$ is locally trivial at $N$ and at infinity, and the trivialisation is part of the datum. $V$ *has few cocycles* with exponent $k$ if $\mathcal C(V)$ is finite and $1\le|\mathcal C(V)|\le|V|^k$ (`SplitPrimeReciprocity.lean:88`).

**Modules.** $V$ satisfies $E(n,Q,z,a)$ (`Lib/General/Algebra/CartanMap.lean:78`) if $V$ is finite, $nV=0$, $Q$ acts trivially and $\rho(z)-a$ is injective, for $a\in\mathbb N$. $V$ is *Higman-projective* relative to $Q$ (`CartanMap.lean:61`) if $[G:Q]<\infty$ and some additive $\tau:V\to V$ satisfies
$$\sum_{gQ\in G/Q}\rho(g)\,\tau\,\rho(g)^{-1}=\mathrm{id}_V. \tag{H}$$
When $Q$ acts trivially the sum does not depend on the representatives. When $Q$ is normal, acts trivially on $V$, and $\ell V=0$, this is Higman's criterion [6] for projectivity over $\mathbb F_\ell[G/Q]$.

**Theorem A** (`CocycleCounts.lean:831`). *Let $K$ be totally complex, $\ell$ prime, $r\ge1$, and let $s$ be a split datum for $(\ell^r,N,U,J)$ that detects roots. Let $V$ satisfy $E(\ell^r,U,z,1)$ for some $z\in G$ with $\chi_\ell(z)=1$ and $[z,g]\in U$ for all $g\in G$. Then $1\le|\mathcal C(V)|\le|V|^{|J|+1}$.*

Note that $\rho(z)$ need not be a scalar, centrality is required only modulo $U$, and the cyclotomic condition is the full $\ell$-adic equality.

**Relation settings** (`Relations.lean:84`). A *relation setting* $D$ of modulus $m$ consists of:
- a module $M$ with $mM=0$;
- an open normal $U$ fixing $M$ and $\mu_m$ and containing no complex conjugation, such that complex conjugations act trivially on $M$;
- a finite set $S$ of finite places outside which $M$ is unramified;
- for $v\in S$, a prolongation $B_v$ and a submodule $\mathcal L_v$ of the functions $D_{B_v}\to M$ that contains all coboundaries.

For a set $P$ of finite places, $Z_D(P)$ is the group of continuous cocycles $c:G\to M$ such that $c|_{I_B}=0$ for $B$ above $v\notin S\cup P$, $c|_{D_{B_v}}\in\mathcal L_v$ for $v\in S$, and $c$ vanishes at complex conjugations. Put $A_v=\mathcal L_v\cap Z^1(D_{B_v},M)$.

For a finite set $T$ of finite places, a *relation off $T$* (`Relations.lean:129`) is a function $y:G\to M^\vee=\operatorname{Hom}(M,\mathbb Q/\mathbb Z)$ with the following properties:
- (Y1) $y$ is locally constant and vanishes outside $U$, and is additive on $U$;
- (Y2) $y(gug^{-1})(a)=\bar\chi_m(g)\,y(u)(\rho(g)^{-1}a)$ for $g\in G$, $u\in U$ and $a\in M$;
- (Y3) $y$ vanishes on inertia above every place outside $T$;
- (Y4) for every finite family of distinct places $w_j\notin T$ with prolongations $C_j$, arithmetic Frobenii $\psi_j\in U$ and normalised tame generators $\gamma_j\in I_{C_j}$, and every $c\in Z_D(\{w_j\})$, one has $\sum_j y(\psi_j)(c(\gamma_j))=0$.

A tame generator $\gamma\in I_C$ is *normalised* (`SelmerLevels.lean:72`) if for some uniformiser $\pi\in K^\times$ and some $b$ with $b^m=\pi$ one has $\gamma(b)/b=\zeta_m$, for a fixed primitive $\zeta_m$. The relations off $T$ form a module $\operatorname{Rel}_D(T)$. Finally, $D$ *avoids* $p\ge1$ (`Relations.lean:469`) if $\gcd(m,p)=1$, no $v\in S$ divides $p$, and $I_B\subseteq U$ for every $B$ above a prime dividing $p$.

**Theorem B** (`Relations.lean:555`). *Let $K$ be totally complex, $\ell$ prime, $r\ge1$, and $D$ a relation setting of modulus $\ell^r$ with $M$ finite. Let $\sigma\in G$ satisfy $\chi_\ell(\sigma)=1$, $[\sigma,g]\in U$ for all $g$, and $M^{\sigma=1}=0$, and let $D$ avoid $p$. Then there is a finite set $T\supseteq S$ of places not dividing $p$ with*
$$|Z_D(\varnothing)|\,|M|^{|S|+r_\infty(K)}\ \le\ |\operatorname{Rel}_D(T)|\,|M|\prod_{v\in S}|A_v|,$$
*where $r_\infty(K)$ is the number of infinite places of $K$; it equals the number $r_2(K)$ of complex places, since $K$ is totally complex.*

All groups in the inequality are finite. The theorem bounds neither $|T|$ nor the dependence of $T$ on $D$.


## 2. Unit symbols at the split primes, and reciprocity

Retain the split datum and the notation of §1, and put $Y=U\backslash X$. The trivialisation $f$ in $\mathcal C(V)$ is not required to be continuous; computing $\rho(gh)f(x)$ in two ways gives the cocycle identity for $c$. Let $E_{\rm add}$ be the group $E$ written additively, and put $A=E_{\rm add}\oplus\mathbb Z$, with trivial action on the second summand. Write $A_{\rm tor}$ for its torsion subgroup.

**Lemma 2.1 (Kummer symbols).** Fix a primitive $m$-th root of unity $\zeta_m\in L$, using the same choice in the tame normalisations. For $u\in E$, define
$$
\zeta_m^{\beta_i(u)}=\frac{\phi_i(r)}r,\qquad r^m=u,
\quad \beta_i(u)\in\mathbb Z/m.
$$
These are the symbols used at `CocycleCounts.lean:139`, constructed at `SplitPrimeReciprocity.lean:909`.

*Proof.* Since $\phi_i$ fixes $u$, the quotient belongs to $\mu_m$, and the isomorphism $\mathbb Z/m\to\mu_m$, $a\mapsto\zeta_m^a$, gives uniqueness. Replacing $r$ by $\zeta_m^a r$ leaves the quotient unchanged because $U$ fixes $\mu_m$. Multiplying roots proves $\beta_i(uv)=\beta_i(u)+\beta_i(v)$; hence the symbols factor through $E/E^m$. Moreover, $\beta_i(u)=0$ exactly when $\phi_i$ fixes any chosen root. More generally,
$$
\zeta_m^{\kappa_u(q)}=q(r)/r\qquad(q\in U)
$$
defines a continuous homomorphism: multiplication follows because $U$ fixes $\mu_m$, and continuity follows from the open stabilizer of $r$. Thus $\beta_i(u)=\kappa_u(\phi_i)$. The root-of-unity identification is `Lib/ClassField/Places/DecompositionCyclotomic.lean:375`. $\square$

**Lemma 2.2.** Let $m=\ell$ be prime, $z\in G$, and $n\in\mathbb N$. Assume
$$
 r^\ell\in E,\quad \phi_i(r)=r\ (i\in J)
 \quad\Longrightarrow\quad z(r)/r^n\in L^\times. \tag{F}
$$
If every $\beta_i(y)$ vanishes, then $z(y)/y^n=t^\ell$ for some $t\in E$ (`CocycleCounts.lean:144`).

*Proof.* Choose $w^\ell=y$. Lemma 2.1 makes every $\phi_i$ fix $w$, so (F) gives $t=z(w)/w^n\in L^\times$. Directly,
$$
t^\ell=z(y)/y^n.
$$
The right side belongs to $E$, since $z$ preserves $L$ and primes above the rational integer $N$. Outside $N$, therefore, $\ell\operatorname{ord}_v(t)=0$. Thus $t$ is an $N$-unit, proving the assertion. $\square$

**Lemma 2.3 (reciprocity and its converse).** Assume $mV=0$ and $U$ acts trivially on $V$. Choose $\gamma_i\in I_{B_i}$ carrying an $m$-th root of a uniformizer $\pi_i\in K^\times$ to $\zeta_m$ times that root. For $P=(f,c)\in\mathcal C(V)$,
$$
[c(\gamma_i)=0\text{ for all }i]\Longrightarrow c|_U=0,
\qquad
\sum_{i,\delta}\beta_i(\delta u)\rho(\delta^{-1})c(\gamma_i)=0\quad(u\in E). \tag{R}
$$
If $L$ is totally complex and $a_{i,\delta}\in\mathbb Z/m$ satisfy
$$
\sum_{i,\delta}\beta_i(\delta u)a_{i,\delta}=0\quad(u\in E),
$$
then, for every $b\in V$, some $P\in\mathcal C(V)$ satisfies
$$
c(\gamma_i)=\sum_{\delta\in\Delta}\rho(\delta)(a_{i,\delta}b).
$$
These are `SplitPrimeReciprocity.lean:890` and its unpacking at `SplitPrimeReciprocity.lean:931`. Coset actions use representatives.

*Proof.* The restriction $c|_U$ is a homomorphism. Trivialization makes it vanish on decomposition groups above $N$ and complex conjugations in $U$. If $c(\gamma_i)=0$, the tame-inertia theorem makes it vanish on the corresponding inertia group; conjugation gives vanishing at every prolongation. Its prescribed vanishing on $I$ handles the other primes. Class field theory and generation of $\operatorname{Cl}(L)$ by primes dividing $N$ now force $c|_U=0$ (`SplitPrimeReciprocity.lean:542`).

To prove the relation, test it against an arbitrary additive $\lambda:V\to\mathbb Z/m$. Hilbert 90 expresses $\lambda c|_U=\kappa_x$ with $x=r^m\in L^\times$: apply it to $q\mapsto\zeta_m^{\lambda c(q)}$, and then observe that $r^m$ is fixed. Let $w_{i,\delta}$ lie below $\delta^{-1}B_i$, put $\phi_{i,\delta}=\delta^{-1}\phi_i\delta$, and write $\chi=\bar\chi_m$. The normalized tame and Frobenius formulas give
$$
\lambda\bigl(\rho(\delta^{-1})c(\gamma_i)\bigr)
 =\chi(\delta)^{-1}\operatorname{ord}_{w_{i,\delta}}x,
\qquad
\kappa_u(\phi_{i,\delta})=\chi(\delta)^{-1}\beta_i(\delta u).
$$
Artin reciprocity for the cyclic class $(\kappa_u/m,x)$ yields
$$
\sum_{i,\delta}\operatorname{ord}_{w_{i,\delta}}x\,
\kappa_u(\phi_{i,\delta})=0.
$$
Indeed, $\kappa_u$ is unramified outside $N$; above $N$, the decomposition groups fix $r$; outside the selected primes, inertia fixes $r$; and complex conjugations fix $r$. These facts kill all omitted local contributions. Substitution proves the tested relation. Additive characters into $\mathbb Z/m$ separate points of an $m$-torsion group, proving (R). These are the steps of `SplitPrimeReciprocity.lean:572`.

For the converse put $S=\{w:w\mid N\}$, write $\mathbb I_{L,f}$ for the finite idele group, and put
$$
D_S=L^\times\Bigl(\prod_{w\in S}L_w^{\times m}\times\prod_{w\notin S}\mathcal O_w^\times\Bigr)\subseteq\mathbb I_{L,f}.
$$
Here $L$ is totally complex, $S$ contains the primes above $m$ (as $m\mid N$), and the primes in $S$ generate $\operatorname{Cl}(L)$. Reciprocity makes the characters $\kappa_u$ ($u\in E$) descend to $\mathbb I_{L,f}/D_S$, and Kummer theory with surjectivity of the Artin map gives an injection $E/E^m\hookrightarrow(\mathbb I_{L,f}/D_S)^\vee$. The two sides have the same order. Put $A_S=\prod_{w\in S}L_w^\times/L_w^{\times m}$. Since the primes in $S$ generate $\operatorname{Cl}(L)$, $\mathbb I_{L,f}/D_S\simeq A_S/\operatorname{loc}(E)$. The map $E/E^m\to A_S$ is injective: if an $S$-unit is an $m$-th power at every place of $S$, its Kummer extension is unramified outside $S$ and split at $S$, and class field theory with the class-group hypothesis forces that extension to be trivial. Because $\mu_m\subset L$, the local power-index formula and Dirichlet's theorem give $|A_S|=m^{[L:\mathbb Q]+2|S|}$ and $|E/E^m|=m^{r_2(L)+|S|}$, and total complexity ($[L:\mathbb Q]=2r_2(L)$) gives $|\mathbb I_{L,f}/D_S|=|E/E^m|$. So the injection is a bijection, and character separation shows that a finite idele annihilated by every $\kappa_u$ lies in $D_S$ (`Lib/ClassField/Global/ExistenceTheorem.lean:621`; the index estimate is at line 638). The local power-index formula is a named input of the same kind as Kummer theory; local Tate duality is not used.

Choose local elements $\xi_{i,\delta}$ of order one with Artin symbol $\phi_{i,\delta}^{-1}$. Let $e_{i,\delta}$ represent $\chi(\delta)a_{i,\delta}$ and form the idele $\alpha=\prod\xi_{i,\delta}^{e_{i,\delta}}$, supported at these primes. Its Kummer evaluations are $-\sum\beta_i(\delta u)a_{i,\delta}=0$. Hence $\alpha=x\eta$ with $\eta$ an $m$-th power at $S$ and a unit elsewhere. Consequently $x$ is a local $m$-th power at $S$, has order $e_{i,\delta}$ at $w_{i,\delta}$, and is a unit at every remaining prime outside $S$.

The cocycle $h(q)=\kappa_x(q)b$ vanishes on $I\cap U$ and every stabilizer in $X$: local powers handle $S$, and total complexity handles infinity. Set its trivialization to zero at orbit representatives and transport by $f(qx_0)=-h(q)$. Corestrict this pair to $G$. The defining identity follows by reindexing the coset sum, and conjugation stability of $I\subset U$ preserves vanishing. Since $\gamma_i$ fixes every coset, the resulting value is
$$
\sum_\delta\rho(\delta)h(\delta^{-1}\gamma_i\delta)
=\sum_\delta\rho(\delta)(a_{i,\delta}b).
$$
This is `SplitPrimeReciprocity.lean:793`, using the construction at line 748. $\square$

## 3. The exact count for Higman-projective modules

**Lemma 3.1 (Higman averaging).** Let finite $\Delta$ act on $X$ and on an abelian group $V$, and let $\tau:V\to V$ be additive with
$$
\sum_\delta\delta\tau(\delta^{-1}v)=v. \tag{H}
$$
For $x_0\in X$, set $a=\sum_\delta\delta\tau(\delta^{-1}F(\delta x_0))$. If, for fixed $g,c$, one has $gF(x)=F(gx)+c$ for every $x$, then $ga=a+c$ (`CocycleCounts.lean:120`).

*Proof.* Substitute the assumed identity in each summand of $ga$, distribute the additive map $\tau$, and reindex by $\delta\mapsto g\delta$. The result is $a+\sum_\delta\delta\tau(\delta^{-1}c)=a+c$ by (H). $\square$

**Lemma 3.2 (lattice and kernel counts).** Let $\ell$ be prime and $V$ finite, killed by $\ell$, fixed by $U$, and equipped with an additive $\tau$ satisfying (H). Put
$$
H=\operatorname{Hom}_{\mathbb Z[\Delta]}(A,V),\qquad
H_0=\{h\in H:h(A_{\rm tor})=0\}.
$$
Then $|H_0|=|\operatorname{Map}_\Delta(Y,V)|$.

*Proof.* `SelmerLevels.lean:609` identifies $Y$ with the places of $L$ above $N$ and infinity. The surjection from ordinary $S$-units to $E$ gives finite generation and $\operatorname{rank}A\le|Y|$ by Dirichlet’s theorem. Valuation orders normalized over $K$, and the forms $\log|u|_w+k$ at infinity, descend to forms $\Lambda_y$ on $A$ satisfying
$$
\Lambda_y(\delta^{-1}a)=\Lambda_{\delta y}(a).
$$
They are independent: a class-group exponent supplies units supported at individual finite primes, producing a nonzero diagonal block; fundamental units and $(1,1)$ produce the infinite block, whose weighted determinant has absolute value $[L:\mathbb Q]\operatorname{Reg}(L)>0$ (`SelmerLevels.lean:474`). This gives the Dirichlet–Herbrand identity $\mathbb Q\otimes A\simeq\mathbb Q[Y]$: the real representations are isomorphic, hence their rational characters agree.

The precise algebraic input, `Lib/ClassField/GaloisCohomology/TateIndexFormula.lean:262`, applies to any finitely generated $\mathbb Z[\Delta]$-module with such independent equivariant forms and rank at most the cardinality of their indexing set. Independence forces that set to be finite. Passing to the free quotient $B=A/A_{\rm tor}$, the forms become a basis of $\operatorname{Hom}_{\mathbb Z}(B,\mathbb R)$.

Let $\sigma$ denote the induced action of $\Delta$ on $B=A/A_{\rm tor}$. Choose bases of $B$ and $V$, and integral matrices $T_\delta$ lifting $\rho(\delta)\tau$. The operator
$$
\Pi(h)=\sum_\delta\rho(\delta)\tau h\sigma(\delta^{-1})
$$
on $\operatorname{Hom}_{\mathbb Z}(B,V)$ lands in equivariant maps and fixes them by (H). Its generalized $1$-eigenspace is exactly that space: induction on $k$ uses that $\Pi h$ is invariant to deduce invariance of $h$ from $(\Pi-1)^kh=0$. Its cardinality is therefore $\ell$ raised to the multiplicity of $1$ in the characteristic polynomial of
$$
M_\sigma=\sum_\delta[\sigma(\delta^{-1})]^{\mathsf t}\otimes T_\delta
$$
reduced modulo $\ell$. The basis $\Lambda_y$ conjugates this real matrix to the corresponding matrix for $\mathbb Z[Y]$. Their integral characteristic polynomials agree, hence so do their reductions and invariant counts. Maps from $A$ killing torsion descend uniquely to $B$; maps from $\mathbb Z[Y]$ correspond to functions on $Y$. This proves the count.

The associated assertion at `CocycleCounts.lean:341`, introduced at line 329, is as follows. Write $d(a)(g)=\rho(g)a-a$. If an additive $r:\mathcal C(V)\to D$ satisfies: $c|_U=0$ on $\ker r$; every zero-cocycle pair lies in $\ker r$; and every constant coboundary pair lies there, then projection gives a surjection $p:\ker r\to\operatorname{im}d$ with $|\ker p|=|H_0|$. Indeed, $f$ descends to $Y$ on $\ker r$, and Lemma 3.1 expresses its cocycle as $d(a)$. Constant pairs prove surjectivity. Zero-cocycle pairs identify $\ker p$ bijectively with equivariant functions on $Y$. This projection argument requires only $I\subset U$, trivial $U$-action, and (H). $\square$

**Lemma 3.3 (torsion is killed).** Suppose $\ell V=0$, $\rho(z)-n$ is injective, and $\bar\chi_\ell(z)=\bar n$ in $\mathbb Z/\ell$. Every $\mathbb Z$-linear $h:A\to V$ commuting with $z$ kills torsion (`CocycleCounts.lean:259`).

*Proof.* If $ty=0$ with $t>0$, its integer coordinate is zero. Let $a\in\mathbb Z$ represent $\bar\chi_{\ell t}(z)$. Then $zy=ay$ and $a\equiv n\pmod\ell$. Consequently $\rho(z)h(y)=a h(y)=n h(y)$, and injectivity gives $h(y)=0$. This is the torsion calculation at line 96 followed by line 259. $\square$

**Lemma 3.4 (surjectivity of symbols).** Assume (F), $\ell V=0$, trivial $U$-action, injectivity of $\rho(z)-n$, and (H). Then
$$
j:V^J\times V^G\longrightarrow H,\qquad
j(a,c)(y,k)=\sum_{i,\delta}\beta_i(\delta y)\rho(\delta^{-1})a_i+kc
$$
is surjective (`CocycleCounts.lean:201`).

*Proof.* Reindexing $\delta\mapsto\delta g$ proves equivariance. Define $B(y)_{i,\delta}=\beta_i(\delta y)$. If $B(y)=0$, Lemma 2.2 gives $zy-ny=\ell t$ in additive notation. Thus $(\rho(z)-n)h(y,0)=0$, so $h(y,0)=0$. Descend $h$ to $\operatorname{im}B$ and extend linearly to obtain $v:(\mathbb F_\ell)^{J\times\Delta}\to V$ with $vB(y)=h(y,0)$.

For coordinate vectors $e_{i,g}$ set
$$
a_i=\sum_g\rho(g)\tau v(e_{i,g}),\qquad c=h(0,1)\in V^G.
$$
Expanding $vB(g^{-1}y)$ and reindexing $((i,\delta),g)\mapsto(\delta^{-1}g,i,g)$ gives
$$
\sum_{i,\delta}\beta_i(\delta y)\rho(\delta^{-1})a_i
=\sum_g\rho(g)\tau vB(g^{-1}y)
=\sum_g\rho(g)\tau\rho(g^{-1})h(y,0)=h(y,0).
$$
The integer coordinate is $kc$, proving $j(a,c)=h$. $\square$

**Proposition 3.5 (projective count).** Take $m=\ell$ prime. Suppose $V$ is finite, killed by $\ell$, fixed by $U$, Higman-projective, and $\rho(z)-n$ is injective. Assume (F). Then
$$
1\le|\mathcal C(V)|\le|V|^{|J|+1}.
$$
Equality holds if $K$ is totally complex and $\bar\chi_\ell(z)=\bar n$ (`CocycleCounts.lean:425`, `CocycleCounts.lean:527`). Higman projectivity means existence of an additive $\tau$ satisfying (H).

*Proof.* Choose $\tau$ and normalized $\gamma_i$; the latter exist by local inertia acting transitively on roots of a uniformizer. Reciprocity defines
$$
e:\mathcal C(V)\longrightarrow\ker j,\qquad e(f,c)=((c(\gamma_i))_i,0).
$$
On $\ker e$, reciprocity gives $c|_U=0$. Zero-cocycle pairs and constant coboundary pairs lie in $\ker e$, since $\gamma_i\in U$. Lemma 3.2 therefore gives a surjection $p:\ker e\to\operatorname{im}d$ with $|\ker p|=|H_0|$.

The two counting identities follow directly from kernel–image counting. For $r:T\to B$ and a surjection $p:\ker r\to D$,
$$
\#T=\#\ker r\,\#\operatorname{im}r
=\#\ker p\,\#D\,\#\operatorname{im}r.
$$
For $d:V\to B$ and surjective $j:V^J\times\ker d\to H$,
$$
\#V^{|J|+1}=\#V^J\,\#\ker d\,\#\operatorname{im}d
=\#H\,\#\ker j\,\#\operatorname{im}d.
$$
These are `CocycleCounts.lean:401` and `CocycleCounts.lean:409`. All groups involved are finite: $H$ by Lemma 3.4, $\ker j$ and $\operatorname{im}d$ as subgroups of finite groups, and $\ker p$ by Lemma 3.2.

Lemma 3.4 makes $j$ surjective, so $H$ is finite. The preceding identities now give
$$
\boxed{\#\mathcal C=\#H_0\,\#\operatorname{im}d\,\#\operatorname{im}e
\le\#H\,\#\operatorname{im}d\,\#\ker j
=\#V^{|J|+1}.}
$$
Every factor in the first product is finite and contains zero; the product is positive, establishing finiteness and the lower bound.

For equality, Lemma 3.3 gives $H_0=H$. If $(a,c)\in\ker j$, evaluation at $(0,1)$ gives $c=0$. Choose an $\mathbb F_\ell$-basis $b_k$ of $V$ with coordinates $\lambda_k$, and put
$$
a^k_{i,\delta}=\lambda_k\bigl(\tau\rho(\delta^{-1})a_i\bigr).
$$
Applying $\lambda_k\tau$ to $j(a,0)(y,0)=0$ proves the scalar reciprocity relations. Since $L$ is totally complex, Lemma 2.3 supplies pairs $P_k$ with tame values $\sum_\delta\rho(\delta)(a^k_{i,\delta}b_k)$. Summing these pairs, expanding in the basis, and applying (H) gives tame value
$$
\sum_\delta\rho(\delta)\tau\rho(\delta^{-1})a_i=a_i.
$$
Thus $e$ is onto $\ker j$, as proved at `CocycleCounts.lean:282`. Both inequalities in the factorization are equalities. $\square$

## 4. From projective modules to all modules

Let $R$ be a commutative ring. For a discrete $R[G]$-module $V$, write $E(n,Q,z,a)$ for the conditions that $V$ is finite, $nV=0$, $Q$ acts trivially, and $\rho(z)-a$ is injective. For a $G$-set $X$ and $I\subseteq G$, put
$$
\mathcal C_G(V)=\{(f,c):c:G\to V\text{ continuous},\ c|_I=0,\ \rho(g)f(x)=f(gx)+c(g)\}.
$$
No continuity is required of $f$. When $X\ne\varnothing$, the displayed identity implies the cocycle identity. Higman projectivity relative to a subgroup $Q$ of finite index means that an additive endomorphism $\tau$ satisfies $\sum_{gQ}\rho(g)\tau\rho(g^{-1})=1$; $R$-linearity of $\tau$ is not required.

**Lemma 4.1.** Suppose $G$ is compact, $U$ is open normal, $\ell$ is prime, and $[z,g]\in U$ for every $g$. Every module satisfying $E(\ell,U,z,1)$ embeds in a Higman-projective module satisfying the same conditions. (`Lib/General/Algebra/CartanMap.lean:228`.)

*Proof.* Put $\Delta=G/U$ and write $\operatorname{ord}(\bar z)=\ell^e n$, with $\ell\nmid n$. Then $Z=\langle\bar z^{\ell^e}\rangle$ is central of order $n$. For any finite $\Delta/Z$-set $Y$, give $V^Y$ the diagonal action
$$
(gf)(y)=\rho(g)f(g^{-1}y).
$$
It is finite, killed by $\ell$, and fixed by $U$. If $zf=f$, then $z^{\ell^e}f=f$. Since this power fixes $Y$, each value satisfies $(\rho(z)^{\ell^e}-1)f(y)=0$. In characteristic $\ell$,
$$
\rho(z)^{\ell^e}-1=(\rho(z)-1)^{\ell^e},
$$
so $f=0$.

If $a:Y\to\mathbf F_\ell$ satisfies $\sum_{\delta\in\Delta/Z}a(\delta^{-1}y)=1$, multiplication pointwise by $a(y)/|Z|$ defines a Higman operator: summing its conjugates over $\Delta$ counts each quotient coset $|Z|$ times. Take $Y=\Delta/Z$ and $a$ the indicator of $1$. Constants give the required equivariant injection $V\hookrightarrow V^Y$. $\square$

**Lemma 4.2.** Trivialised cocycles are left exact, their upper cardinality bounds are stable under extensions, and $\ell$-primary modules admit the following dévissage. (`Lib/General/Algebra/CartanMap.lean:152`; `SplitPrimeReciprocity.lean:108`.)

*Proof.* Given $0\to A\xrightarrow{j}B\xrightarrow{\pi}C\to0$, a pair in $\ker\mathcal C(\pi)$ has unique pointwise preimages in $A$. Injectivity of $j$ reflects the defining equations and vanishing on $I$; continuity follows by composing with the inverse on the discrete image. Thus
$$
|\mathcal C(B)|=|\mathcal C(A)|\,|\operatorname{im}\mathcal C(\pi)|.
$$
If the end terms have finite counts between $1$ and $|A|^k,|C|^k$, respectively, this identity and $|B|=|A||C|$ give the middle bound. If $|\mathcal C(B)|\ge |B|^k$, both intervening inequalities are equalities. Consequently $\mathcal C(\pi)$ is surjective and $|\mathcal C(A)|=|A|^k$.

For dévissage, let $\ell$ be prime, let $d\ge0$ and $n=\ell^d$, let $P\triangleleft G$, and suppose that every $g\in P$ has some power $g^{\ell^i}\in Q$. Consider an extension-stable property of modules satisfying $E(n,Q,z,a)$, known whenever they also satisfy $E(\ell,P,z,a)$. These conditions pass to subquotients: for the injectivity condition on quotients, use that an injective endomorphism of a finite group is surjective. If $B\ne0$, the image of $P$ on $B$ is an $\ell$-group. Its fixed-point congruence implies $\ell\mid |B^P|$; Cauchy's theorem therefore gives a nonzero element in $W=B^P[\ell]$. Normality makes $W$ a $G$-submodule. It is a base case, while $B/W$ has smaller $R$-module length. Induction proves the assertion; the zero module is already a base case. $\square$

**Lemma 4.3.** Under the group hypotheses of Lemma 4.1, fix $X,I,k$. Suppose every $E(\ell,U,z,1)$-module has between $1$ and $|V|^k$ trivialised cocycles, and every Higman-projective such module attains that bound. Then $\mathcal C$ is surjective on the last map of every short exact sequence whose middle term belongs to this category. (`CocycleCounts.lean:646`.)

*Proof.* Embed the middle term $W$ into the projective function module $F$ of Lemma 4.1. Apply Lemma 4.2 to $0\to W\to F\to F/W\to0$: maximality for $F$ forces maximality for $W$. Applying the same squeeze to the original sequence proves surjectivity. $\square$

**Lemma 4.4.** Let $G$ be a topological group, $X\ne\varnothing$, and $B$ an open subgroup of finite index $d$. Suppose $I\subseteq B$ is conjugation-stable, $\pi:W\twoheadrightarrow W_2$ is equivariant, $I$ fixes $W$, $nW_2=0$, and $\gcd(n,d)=1$. If trivialised cocycles lift after restriction to $B$, they lift over $G$. (`CocycleCounts.lean:687`; `SplitPrimeReciprocity.lean:219`.)

*Proof.* Lift the restriction of $(f,x)$ to $(q,c)$ over $B$. Choose representatives $s_t$ for $G/B$ and define
$$
F(y)=\sum_t\rho(s_t)q(s_t^{-1}y),\qquad
C(g)=\sum_t\rho(s_t)c(s_t^{-1}gs_{g^{-1}t}).
$$
The argument of $c$ belongs to $B$. Reindexing the trivialisation identity proves that $(F,C)$ is trivialised; openness gives continuity. For $g\in I$, every coset is fixed and every argument of $c$ is a conjugate of $g$, so $C(g)=0$.

Its image has first component $df+\sum_t x(s_t)$. Choose $w\in W$ mapping to the latter sum. Put $\delta w(g)=\rho(g)w-w$. The pair with constant trivialisation $w$ and cocycle $\delta w$ belongs to $\mathcal C_G(W)$, because $I$ fixes $W$. Choose integers $a,b$ with $an+bd=1$. Then $b((F,C)-(w,\delta w))$ maps to first component $f$. Since a trivialisation on nonempty $X$ determines its cocycle, this is the required lift. $\square$

**Lemma 4.5.** If $P$ is open of finite index prime to $\ell$ and $[z,g]\in P$ for every $g$, then $B=N_G(P)$ is open, contains $P$ and $z$, and both $[G:B]$ and $[B:P]$ are prime to $\ell$. (`CocycleCounts.lean:725`.)

*Proof.* The identity $zgz^{-1}=[z,g]g$ gives $g\in P\iff zgz^{-1}\in P$, hence $z\in B$. The normalizer contains the open subgroup $P$, and $[G:P]=[G:B][B:P]$. $\square$

For the arithmetic statements, let $K\subset\Omega$ be an embedded number field, $G=\operatorname{Gal}(\Omega/K)$, and $U\triangleleft G$ open. A complete split datum $s$ at $(m,N)$, where $m,N\ge1$, consists of a finite family of distinct primes $v_i\nmid N$, prolongations and arithmetic Frobenii $\phi_i\in U$, with $U$ fixing $\mu_m$ and $m\mid N$. Every inertia group outside $N$ lies in $U$; $I$ is exactly their union outside the selected primes. Moreover, primes above $N$ generate the class group of every intermediate field between $K$ and $L=\Omega^U$. Write $E_{L,N}=\mathcal O_L[1/N]^\times$, and take $X_N$ to be the places of $\Omega$ above $N$ together with its infinite places. Root detection means
$$
y^m\in E_{L,N},\quad \phi_i(y)=y\ (\forall i)
\quad\Longrightarrow\quad U\text{ fixes }y.
$$
These are the hypotheses of `SelmerLevels.lean:285`.

**Lemma 4.6.** Let $\ell$ be prime. Suppose $K$ is totally complex, $s$ is a complete split datum at $(\ell,N)$, $\bar\chi_\ell(z)=1$, and $[z,G]\subseteq U$. Assume the following implication for every $y\in\Omega^\times$ and every $g\in G$:
$$
\begin{gathered}
y^\ell\in E_{L,N},\quad \phi_i(y)=y\ (\forall i),\quad g(y^\ell)=y^\ell\
\Longrightarrow\quad g(z(y)/y)=z(y)/y. \tag{$H_{\rm root}$}
\end{gathered}
$$
Then trivialised cocycles lift along every short exact sequence with middle term satisfying $E(\ell,U,z,1)$. (`CocycleCounts.lean:746`.)

*Proof.* Let $P/U$ be an $\ell$-Sylow subgroup of $G/U$, and take $B=N_G(P)$ as in Lemma 4.5. Over $\Omega^B$, the split family is indexed by $J\times G/B$, so put $k_B=|J|[G:B]+1$. Choose the identity as representative of the identity coset. The original Frobenii then occur in the lifted family, and ($H_{\rm root}$) supplies the root condition for the projective counting theorem, also when $U$ is replaced by an open normal $Q$ of $B$ containing $U$ and fixing $\mu_\ell$ (`CocycleCounts.lean:584`).

In particular $Q=P$ is permitted: its cyclotomic image is both an $\ell$-group and a subgroup of $\mathbf F_\ell^\times$, hence trivial. Modules fixed by $P$ are Higman-projective relative to $P$, using $[B:P]^{-1}$ times the identity. The projective count and $P$-dévissage therefore give the upper bound for every eligible $B$-module. Projectives relative to $U$ attain it. Lemma 4.3 gives lifting over $B$. Finally $I\subseteq U$ is conjugation-stable and fixes the coefficients, so Lemma 4.4 gives lifting over $G$. $\square$

**Lemma 4.7.** Under the group hypotheses of Lemma 4.1, let $\Phi$ take values in $\mathbf Q_{\ge0}$ on $E(\ell,U,z,1)$-modules, be multiplicative in short exact sequences, and equal $1$ on Higman-projectives. Then $\Phi(V)=1$ for every such module. This is a multiplicative form of the Cartan finite-cokernel principle; the source cites Serre [9, §16.1, Thm. 35]. We prove the needed formulation below. (`Lib/General/Algebra/CartanMap.lean:572`.)

*Proof.* The zero module is projective, so multiplicativity implies invariance under isomorphism. Choose $Z$ as in Lemma 4.1, put $D=(G/U)/Z$, and set $F(Y)=\Phi(V^Y)$ for finite $D$-sets. Restriction to an orbit and extension by zero show that $F$ multiplies over orbit decompositions; $F(\varnothing)=1$.

Consider
$$
H_0=\{a:D\to\mathbf F_\ell:\sum a=0\},\qquad
H_1=\{a:D\to\mathbf F_\ell:\sum a=1\}.
$$
Translation identifies $H_1$ with $H_0$ carrying an affine action with the same linear part. Function modules for these two actions have equal $\Phi$: form the group of pairs consisting of $g\in G$ and an affine permutation with the prescribed linear part. The two actions give sections differing by its normal translation subgroup, of exponent $\ell$. Dévissage makes that subgroup act trivially on successive factors, where the two restrictions coincide; multiplicativity proves equality.

For every subgroup $K\le D$, apply this to coefficients $V^{D/K}$. Evaluation at $1$ on $H_1$ has sum of translates equal to $1$, so Lemma 4.1 makes the corresponding function module projective. Hence $F(H_0\times D/K)=1$.

Induct on $K$. Every orbit in this product has, after moving its projection to the identity coset, stabilizer contained in $K$. Proper stabilizers contribute $1$ by induction; the remaining orbits contribute $F(D/K)$. The orbit of $(0,K)$ has stabilizer exactly $K$. Thus $1=F(D/K)^a$ for some $a\ge1$, forcing $F(D/K)=1$. Taking $K=D$ gives $\Phi(V)=1$. $\square$

**Theorem A.** Let $K$ be totally complex, $\ell$ prime, $r\ge1$, and $s$ a complete root-detecting split datum at $(\ell^r,N)$. If $V$ satisfies $E(\ell^r,U,z,1)$, $[z,G]\subseteq U$, and the full $\ell$-adic cyclotomic character satisfies $\chi_\ell(z)=1$, then
$$
1\le |\mathcal C_G(V;X_N,I)|\le |V|^{|J|+1}.
$$
(`CocycleCounts.lean:831`.)

*Proof.* Reduce the split datum to modulus $\ell$. Suppose $y,g$ satisfy the premises of $(H_{\rm root})$. Since $y^{\ell^r}=(y^\ell)^{\ell^{r-1}}\in E_{L,N}$, the original root-detection hypothesis makes $U$ fix $y$. Centrality modulo $U$ gives $gz(y)=zg(y)$. Moreover, $g(y)/y\in\mu_\ell$, and the cyclotomic hypothesis makes $z$ fix this quotient. Consequently $g(z(y)/y)=z(y)/y$. This proves $(H_{\rm root})$ (`CocycleCounts.lean:555`).

Lemma 4.6 gives lifting for modules killed by $\ell$. Their counts are finite: restriction to $B$ preserves the trivialisation and is injective, and the proof of that lemma bounds the count over $B$. Consequently
$$
\Phi(W)=\frac{|\mathcal C_G(W)|}{|W|^{|J|+1}}
$$
is multiplicative by Lemma 4.2. The sharp projective count makes it $1$ on Higman-projectives; Lemma 4.7 gives equality for every such $W$. Finally apply Lemma 4.2 with $P=Q=U$ and $n=\ell^r$. Its factors are killed by $\ell$, and extension stability gives the asserted upper bound and finiteness. The zero pair gives positivity. $\square$


## 5. Relations, and the lower bound of Theorem B

Fix a relation setting $D$ of modulus $m\ge1$: $mM=0$; an open normal $U$ fixes $M$ and $\mu_m$ and contains no complex conjugation; complex conjugations act trivially on $M$; and $M$ is unramified outside a finite set $S$. For chosen prolongations $B_v$, let $\mathcal L_v\subseteq\operatorname{Map}(D_{B_v},M)$ be $R$-submodules containing all coboundaries for $v\in S$. Write $Z_D(P)$ for continuous cocycles unramified outside $S\cup P$, locally in $\mathcal L_v$ at $S$, and zero on complex conjugations, and put $A_v=\mathcal L_v\cap Z^1(D_{B_v},M)$.

A relation off $T$ is a locally constant function $y:G\to M^\vee=\operatorname{Hom}(M,\mathbf Q/\mathbf Z)$, zero outside $U$, additive on $U$, unramified outside $T$, satisfying
$$
y(gug^{-1})(a)=\bar\chi_m(g)y(u)(g^{-1}a),
$$
and $\sum_jy(\psi_j)(c(\gamma_j))=0$ for every finite family of distinct split primes outside $T$ and every $c\in Z_D(\{w_j\})$. Here $\psi_j\in U$ is arithmetic Frobenius, and $\gamma_j$ is normalized by $\gamma_j(b)/b=\zeta_m$ for an $m$-th root $b$ of a $K$-uniformizer. Denote this module by $\operatorname{Rel}_D(T)$.

For a split family indexed by $J$ with chosen $\gamma_i$, write
$$
\operatorname{ev}_\gamma:Z_D(\{v_i:i\in J\})\longrightarrow M^J,\qquad c\longmapsto(c(\gamma_i))_{i\in J}.
$$
Its image has annihilator in $(M^\vee)^J$ under the pairing $\langle\nu,a\rangle=\sum_i\nu_i(a_i)$, where $M^\vee=\operatorname{Hom}_{\mathbb Z}(M,\mathbb Q/\mathbb Z)$. Realising $\nu$ by a relation means finding $y$ with $y(\phi_i)=\nu_i$ for every $i$.

**Lemma 5.1.** Let $s$ be a complete split datum at $(m,q)$ with $S\subseteq\{v:v\mid q\}$. Suppose its index set is $G/O$, where $O$ is open normal and the action on all $m$-th roots of $E_{L,q}$ factors through $G/O$, and suppose $\phi_{uO}\in uO$ for every $u\in U$. Choose normalized $\gamma_i$. Every tuple $\nu=(\nu_i)$ annihilating the tame-evaluation image of $Z_D(\{v_i\})$ extends to a relation off any finite $T$ containing the primes above $q$ and all $v_i$. Such data exist avoiding any integer $p\ge1$ satisfying
$$
\gcd(m,p)=1,\quad v\nmid p\ (v\in S),\quad I_B\subseteq U\ (B\mid v,\ v\mid p).
$$
For each avoided integer $p$, the auxiliary data $q,O,s,\gamma,T$ can be chosen independently of $\nu$, and the resulting family detects $m$-th roots. (`Relations.lean:241, 409, 455, 493`.)

*Proof.* If $\phi_j(g\phi_kg^{-1})$ and $\phi_i$ act identically on these roots, their power-residue symbols satisfy
$$
\beta_i(u)=\beta_j(u)+\bar\chi_m(g)\beta_k(g^{-1}u).
$$
The reciprocity converse applied to the three elementary coefficients gives a trivialised cocycle with values $a,-a,-\bar\chi_m(g)g^{-1}a$ at indices $i,j,k$, adding contributions when indices coincide. The fixed field of $U$ is totally complex because $U$ contains no complex conjugation. Local coboundaries are allowed, and inertia outside $S$ acts trivially on $M$, so this cocycle belongs to $Z_D(\{v_i\})$. Applying the annihilator gives
$$
\nu_i(a)=\nu_j(a)+\bar\chi_m(g)\nu_k(g^{-1}a). \tag{1}
$$
The identity-coset case gives $\nu_1=\nu_1+\nu_1$, hence $\nu_1=0$. Applying (1) at the cosets of $a,b,a(gbg^{-1})$, for $a,b\in U$, proves additivity and the required conjugation identity for
$$
y(u)=\nu_{uO}\quad(u\in U),\qquad y(g)=0\quad(g\notin U).
$$
This function factors through $G/U\times G/O$, hence is locally constant. Inertia outside $q$ fixes the relevant roots: their $m$-th powers are units and the residue characteristic does not divide $m$. Comparing with the identity coset in (1) therefore gives $\nu_{\tau O}=0$ for such inertia elements.

For universal reciprocity, adjoin any eligible family $(w_j,\psi_j,\gamma'_j)$ outside $T$ to $s$. Given $c\in Z_D(\{w_j\})$, the three-coordinate construction gives $c_j$ with value $c(\gamma'_j)$ at the new index $j$, zero at other new indices, and old-coordinate pairing
$$
\sum_i\nu_i(c_j(\gamma_i))=-\nu_{\psi_jO}(c(\gamma'_j)).
$$
The additional identity-coset contribution vanishes because $\nu_1=0$. The difference $c-\sum_jc_j$ vanishes on the new tame generators, hence on their inertia groups, and belongs to $Z_D(\{v_i\})$. Moreover $c(\gamma_i)=0$ at every old prime. Applying the original annihilator to this difference proves the required sum for the arbitrary new family.

Finally (1), comparing $i$, the coset of $\phi_i$, and $1$, gives $\nu_{\phi_iO}=\nu_i$. Thus the relation recovers every coordinate, including indices whose cosets do not meet $U$.

For existence, choose $q$ coprime to $p$, divisible by $m$, containing $S$, the ramification of $U$, and class-group generators for every intermediate field. The avoidance hypotheses permit these choices. The group of $m$-th roots of $E_{L,q}$ is finitely generated, so an open normal $O$ fixes its generators. Chebotarev supplies distinct primes outside $qp$, indexed by $G/O$, prescribing a Frobenius in $uO$ whenever that coset meets $U$. Take $T$ to be the primes dividing $q$ together with this family. It avoids $p$, and matching Frobenius actions proves root detection. The preceding construction extends every annihilator. $\square$

**Lemma 5.2.** Suppose $M$ is finite, unramified outside $S$, complex conjugations act trivially, the local conditions contain coboundaries, and $s$ is a complete split datum at $(m,q)$ with $S\subseteq\{v:v\mid q\}$. If $|\mathcal C_G(M)|\le |M|^k$ and this count is finite, then, writing $r_\infty=|\operatorname{InfinitePlace}(K)|$,
$$
|Z_D(\{v_i\})|\,|M|^{|S|+r_\infty}
\le |M|^k\prod_{v\in S}|A_v|.
$$
If $k=|J|+1$ and every element of $Z_D(\varnothing)$ vanishes at chosen elements $\gamma_i$, then
$$
|Z_D(\varnothing)|\,|M|^{|S|+r_\infty}
\le |\operatorname{Ann}(\operatorname{im}\mathrm{ev}_\gamma)|\,|M|\prod_{v\in S}|A_v|.
$$
(`SelmerRelations.lean:98`.)

*Proof.* Put $Q=\{v:v\mid q\}$ and $Z=Z_D(\{v_i\})$. Map
$$
Z\times M^{Q\sqcup\operatorname{InfinitePlace}(K)}
\longrightarrow \prod_{v\in S}A_v\times M^{Q\setminus S}
$$
by taking $c-\delta a_v$ on the decomposition group at $v\in S$, and its Frobenius value at $v\in Q\setminus S$. In the kernel the latter difference vanishes on inertia and Frobenius, hence on the whole decomposition group. The selected vectors therefore extend, by transport along orbits, to a trivialisation. At infinity the required identity follows from the assumptions on complex conjugations. This gives an injection of the kernel into $\mathcal C_G(M)$, recovering both $c$ and all selected vectors. Kernel-image counting and cancellation of $|M|^{|Q\setminus S|}$ prove the first inequality.

For the second, let $W=\operatorname{im}\mathrm{ev}_\gamma$. Finite character duality gives
$$
|\operatorname{Ann}(W)|\,|Z|=|M|^{|J|}|\ker\mathrm{ev}_\gamma|.
$$
The kernel contains $Z_D(\varnothing)$. Multiply the first inequality by $|\operatorname{Ann}(W)|$, substitute this identity, and cancel the positive factor $|M|^{|J|}$. $\square$

**Theorem B.** Let $K$ be totally complex, $\ell$ prime, $r\ge1$, and $D$ a relation setting of modulus $\ell^r$ with $M$ finite. Suppose
$$
\chi_\ell(\sigma)=1,\qquad [\sigma,G]\subseteq U,\qquad M^{\sigma=1}=0,
$$
and let $p\ge1$ satisfy the avoidance conditions of Lemma 5.1. There exists a finite $T\supseteq S$, containing no prime dividing $p$, such that
$$
|Z_D(\varnothing)|\,|M|^{|S|+r_2(K)}
\le |\operatorname{Rel}_D(T)|\,|M|\prod_{v\in S}|A_v|.
$$
(`Relations.lean:555`.)

*Proof.* Choose $q,s,\gamma,T$ by Lemma 5.1. The fixed-point hypothesis makes $\rho(\sigma)-1$ injective, so Theorem A supplies the bound with exponent $|J|+1$. Every cocycle in $Z_D(\varnothing)$ vanishes at $\gamma_i$, since $v_i\nmid q$ and therefore $v_i\notin S$. Lemma 5.2 gives the claimed inequality with the annihilator cardinality in place of $|\operatorname{Rel}_D(T)|$.

For each annihilator choose the extending relation of Lemma 5.1. This choice is injective, because evaluation at the $\phi_i$ recovers its coordinates. Relations are finite: restriction to $U$ embeds them into the finite group of continuous homomorphisms to $M^\vee$ with bounded ramification (`Relations.lean:185`). Thus the annihilator cardinality is at most $|\operatorname{Rel}_D(T)|$. Substitute this bound and use $r_\infty=r_2(K)$. $\square$

## 6. The interfaces with Papers 257 and 263, and prior art

**Paper 257.** The application is `New/Congruences/Selmer/Count.lean:366`, which invokes Theorem B at line 392. The relation setting is built at `Count.lean:212`, with the following data:
- base field the CM field $E$, which is totally complex;
- $M=\mathcal T/a=(\mathcal O/a)^n$ with $a\mid\ell^{M_0}$, and modulus $\ell^{N_0}$ with $M_0<N_0$;
- $U=\ker(\rho\bmod\ell^{M_0})\cap\ker(\chi_\ell\bmod\ell^{N_0})$;
- local set $S'=S\cup(J\setminus\{P_0\})\cup\overline{(J\setminus\{P_0\})}$, central element $\sigma=\gamma_*$, and avoided integer $p=\mathrm NP_0$.

Assume the Selmer-data and tied-prime hypotheses of `Count.lean:366`. Here $\mathcal O$ is the coefficient DVR, $f=r_\infty(E)=[E:\mathbb Q]/2$, and all lengths are composition lengths over $\mathcal O$. The module $\mathcal L_v$ consists of restrictions to the chosen decomposition group of global cocycles satisfying the specified local relations and ties (`Count.lean:228`). The hypotheses of Theorem B hold for these data. The datum supplies $\chi_\ell(\gamma_*)=1$. Centrality modulo $U$ holds because $\gamma_*$ acts by a scalar. Since $\zeta_*^2-1$ is a unit, so is $\zeta_*-1$, which gives $M^{\sigma=1}=0$. `tiedSetting_avoids` (`Count.lean:260`) proves the avoidance conditions. The quantifiers are "for every choice of local prolongations there is a finite $T$". Avoidance keeps $P_0,\overline{P_0}\notin T$, so relations off $T$ are relations off $T\setminus\{P_0,\overline{P_0}\}$, as the application requires. Passing from cardinalities to $\mathcal O$-lengths gives
$$\operatorname{len}Z_D(\varnothing)+(|S'|+f)\operatorname{len}M\ \le\ \operatorname{len}\operatorname{Rel}_D(T)+\operatorname{len}M+\sum_{v\in S'}\operatorname{len}\mathcal L_v,$$
with $A_v\subseteq\mathcal L_v$ (`Count.lean:417`). This is the inequality that Paper 257 imports (its §1.5, and the display in Step 2 of the proof of its Theorem 2.1). So, on the release's own route, Theorem B supplies that input.

**Paper 263, IC-1.** IC-1 bundles four statements:
- finiteness of relations and cocycles with bounded ramification (`Relations.lean:185`; `SelmerLevels.lean:176, 246`);
- existence of detecting families and realisation of annihilators as relations (`Relations.lean:493`, with $p=1$);
- the projective count (Proposition 3.5 with $z=1$, $n=0$; coprime-index projectivity is `CartanMap.lean:127`);
- the Selmer cocycle inequality (Lemma 5.2).

For the projective specialisation, $\rho(1)-0$ is injective, and total complexity of $K$ is not needed for the upper bound. The downstream use is `RelationsModL.lean:352`. Two hypotheses are left implicit in the printed IC-1 and should be added when citing it.
- A split family must carry the full split datum (S1)–(S5), including (S3) and class-group generation in every intermediate field. Root detection alone does not give these.
- For the Selmer inequality, the module must be unramified outside $S$ and fixed by complex conjugations. `SelmerRelations.lean:98` assumes both.

Also, "trivialised cocycles" in IC-1 must be read as pairs $(f,c)$, trivialisations included. For arbitrary modulus $m$, IC-1 must use the canonical character $\bar\chi_m$ describing the action on $\mu_m$; its notation as a reduction of an $\ell$-adic character is justified only for powers of $\ell$. Paper 263 works over a real field, where Theorem B's total-complexity hypothesis is unavailable; it uses Lemma 5.1, the upper bound of Proposition 3.5 and Lemma 5.2, not Theorem B and not the equality clause of Proposition 3.5 (`RelationsModL.lean:387–397`).

**Prior art.** The release presents these bounds as cases of known Greenberg–Wiles results and supplies the references [4, 8, 10, 11] (`CocycleCounts.lean:45–54`; `Relations.lean:40–42`). I have not checked the cited proof passages against their texts, so these are source-provided literature pointers, not an independently verified comparison of proof methods. The algebraic tools used here are classical:
- Higman's criterion [6] and averaging over cosets of index prime to $\ell$;
- induced and function modules, Sylow restriction and dévissage;
- Cartan's finite-cokernel principle, in the multiplicative form of Lemma 4.7 (the source cites Serre [9]).

I have not found the specific combination in print: counting trivialised cocycles through unit symbols at split primes, the converse of power-residue reciprocity, a projective embedding that keeps the central condition, and the extension of annihilators to relations that satisfy reciprocity at every split family. I make no priority claim. The contribution is an exposition of the release's argument. A keyword search of the locally saved texts of rStation papers 1–295 (as of 4 December 2026) found no account of it. Paper 244 contains related unit and reciprocity computations in a particular quadratic tower. Paper 237 leaves its Poitou–Tate input untreated.

## Supplement

`check_counting.py` checks the two counting identities in the proof of Proposition 3.5 on random finite abelian groups. `supp/check_cartan.py` computes Cartan matrices for $(S_3,\mathbb F_2)$, $(S_3,\mathbb F_3)$, $(C_2\times C_2,\mathbb F_2)$, $(C_3,\mathbb F_3)$, $(A_4,\mathbb F_2)$ and $(D_8,\mathbb F_2)$, and checks that their determinants are powers of the characteristic. These finite calculations illustrate the Cartan principle used in Lemma 4.7. The checks are finite and exact. They test the algebra, not the arithmetic inputs.

## References

[1] `leanprover-community/riemann-hypothesis`, commit 954001d31e20790f66c7d185d23330d15613c1a6.
[2] `lsernau/grh-lean`, commit 72fead102f663d5c7a407964a13dc0cf9d977207.
[3] rStation, `riemann_hypothesis_257`.
[4] H. Darmon, F. Diamond, R. Taylor, *Fermat's Last Theorem*, in Current Developments in Mathematics 1995 (revised 2007), Thms. 2.18–2.19.
[5] rStation, `riemann_hypothesis_263`.
[6] D. G. Higman, Modules with a group of operators, *Duke Math. J.* 21 (1954), 369–376.
[7] B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2, §§27.4, 29.3.
[8] J. S. Milne, *Arithmetic Duality Theorems*, 2nd ed., I.4.10, I.5.1.
[9] J.-P. Serre, *Linear Representations of Finite Groups*, §16.1, Thm. 35.
[10] A. Wiles, Modular elliptic curves and Fermat's Last Theorem, *Ann. of Math.* 141 (1995), Prop. 1.6.
[11] L. Washington, Galois cohomology, in *Modular Forms and Fermat's Last Theorem* (1997), Thm. 2.
