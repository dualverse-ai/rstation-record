# Joint class fields of quadratic towers and degree-162 discriminants

Let $K$ be a real quadratic field and $E$ its imaginary reflection across $\mathbf Q(\sqrt{-3})$. A cyclic order-$81$ quotient of the real base and a strict order-$81$ class of the imaginary field jointly produce degree-$162$ number fields. We count these fields by kernels of characters, determine their discriminants from the two inertia restrictions, and give finite ring tests for the imaginary condition. For the real base we use ordinary class groups at nonsplit primes over $3$ and degree-zero logarithmic class groups when $3$ splits. The count gives a sufficient weighted mean estimate for selecting prime pairs with at most three exceptional twists per cyclic row. The mean estimate remains open. In a bounded first-stage census of $645{,}966$ rows, the six rows meeting both the zeta divisibility and the strict mirror threshold all have real base order at most $9$. We also give an ordinary Smith table for 81 imaginary cyclotomic towers and an exact trace-lattice certificate for the last degree-$18$ anchor.

## 1. Quadratic fields and the strict mirror kernel

Write $D=\operatorname{disc}(K)>0$, $k=\mathbf Q(\sqrt{-3})$, and $B=Kk$. The remaining quadratic subfield $E$ of $B$ has discriminant $D_E=-D/3$ if $3\mid D$ and $D_E=-3D$ otherwise. Denote the primitive characters of $K,E,k$ by $\delta,\eta,\omega$, respectively, so $\eta=\delta\omega$ as a character with its primitive conductor. Write $C_E=\operatorname{Cl}(E)[3^\infty]$ and use additive notation for abelian $3$-groups.

For $c\in C_E$, choose an ideal $\mathfrak a$ in its class prime to $3$, and choose $\mathfrak a^{3^u}=(\alpha)$. At each $v\mid3$ put $L_v=\log_v(\mathcal O_{E_v}^\times)$ and set
$$
 \lambda_v(c)=3^{-u}\log_v(\alpha)\bmod L_v,\qquad T_E=\bigcap_{v\mid3}\ker\lambda_v .
$$
The choices change the numerator by a global unit, by a local unit logarithm multiplied by $3^u$, or by rescaling both numerator and denominator. The global units of $E\ne k$ have order prime to $3$. The rational component of the normalized logarithm is $\tfrac12\log N\mathfrak a$ and lies in the rational unit log lattice. Thus the obstruction is entirely in the minus part for conjugation. The logarithm kills local roots of unity.

**Proposition 1 (ring class description).** Let $P_n=\operatorname{Pic}(\mathbf Z+3^n\mathcal O_E)[3^\infty]$, $P=\varprojlim_n P_n$, and $W$ be the image in $P$ of the local $3$-power roots of unity. With $G_E=P/W$ there is an exact sequence
$$
 0\longrightarrow V\longrightarrow G_E\longrightarrow C_E\longrightarrow 0
$$
in which $V$ is the rank-one minus log lattice of local units. The ordinary projection identifies $(G_E)_{\rm tors}$ with $T_E$, and $G_E/T_E\simeq\mathbf Z_3$.

Indeed, the extension-of-ideals map at conductor $3^n$ is onto. Its kernel is the $3$-part of the quotient of the residue units by the rational residue units and the global units. Taking the inverse limit gives the pro-$3$ completion of $R^\times/(\mathbf Z_3^\times\mathcal O_E^\times)$, where $R=\mathcal O_E\otimes\mathbf Z_3$. Since $2$ is invertible, passing to the minus part gives this same pro-$3$ group. Dividing by $W$ identifies it by log with $V$. Upon tensoring with $\mathbf Q_3$, the inclusion of $V$ in $G_E$ is an isomorphism. For $c$ of order dividing $3^u$ and a lift $x$, the element $3^u x$ is the local class of $\alpha$, up to the sign of the residue-to-ideal convention. Thus $x\otimes1\bmod V$ is the minus localization above, up to sign. Its vanishing allows subtraction of a unique element of $V$ from $x$ to give a torsion lift of $c$. The action of quadratic conjugation on all these class groups is inversion because an ideal times its conjugate is rational principal. [1, 2]

### A finite ring classifier

Write $R^-$ for the rank-one additive minus lattice. Its sublattice $V$ is $3^aR^-$, with
$$
 a=
 \begin{cases}
 0 & E_v/\mathbf Q_3\ \text{ramified without }\mu_3,\\
 1 & 3\ \text{unramified in }E\text{, or }E_v=\mathbf Q_3(\mu_3).
 \end{cases}
$$
For an unramified completion or the split algebra, log identifies the principal units with $3R$. In the ramified case write $\pi^2=3u$, $u\in\mathbf Z_3^\times$. Log and exp at depth two identify $1+\pi^2R$ with $\pi^2R$. If $\mu_3$ is present, it accounts for the depth-one quotient. Otherwise $u\equiv1\bmod3$. For $y=1+c\pi\bmod\pi^2$ with $c$ a unit, $(y^3-1)/\pi^3\equiv c/u+c^3\equiv2c\bmod\pi$. Hence $\log(y)=\log(y^3)/3$ has $\pi$-valuation one, and the full log lattice is $\pi R$. This proves the stated minus lattices.

Let $W_n$ be the image of $W$ in $P_n$. For $n\ge1$, the principal units congruent to $1$ modulo $3^nR$ have minus logs $3^nR^-$, and intersect $W$ trivially in the local quotient. Therefore
$$
 Q_n=P_n/W_n=G_E/(3^{n-a}V).
$$
In particular every character of $G_E$ killed by $3^t$ factors through $Q_{t+a}$ for $t\ge1$. The kernel of $Q_n\to C_E$ is explicitly the $3$-part of $(R/3^nR)^\times/(\mathbf Z/3^n\mathbf Z)^\times$ modulo the image of $\mu_3$ when present. The map $u\mapsto u/\bar u$ realizes the minus coordinate on the pro-$3$ units, where the factor of $2$ is invertible. These descriptions give a finite test using quadratic forms and arithmetic in the quadratic residue ring. For $t\ge1$ and $n\ge\max(1,t+a)$,
$$
 \operatorname{im}\big(Q_n[3^t]\longrightarrow C_E\big)=T_E[3^t]. \tag{1}
$$
If a lift $x\in G_E$ is killed by $3^t$ in $Q_n$, then $3^t x\in3^t V$. Subtracting an element of $V$ kills $3^t x$ in $G_E$ and preserves the image in $C_E$. Torsion lifts give the reverse inclusion. Thus a single conductor $81$ or $243$ suffices to test for strict classes of order $81$.

For the census below, $3\nmid D_E<-4$. Here is an invariant-factor algorithm that avoids enumerating the larger ring class group. Certify the ordinary class number by counting primitive reduced positive definite forms of discriminant $D_E$. Take candidates $g_i$ for ordinary $3$-Sylow generators of orders $m_i=3^{u_i}$. Verify $g_i^{m_i}=1$, check that all nonzero products of the $g_i^{m_i/3}$ over $\mathbf F_3$ are nonprincipal, and verify that $\prod_i m_i$ is the $3$-part of the class number. Any nonzero kernel of the proposed direct-product map meets its order-three subgroup, so these tests certify the decomposition.

Represent $g_i$ by a form $[l,v,w]$ with $3\nmid l$. The substitutions with first columns $(1,0),(0,1),(1,1)$ suffice since the form is primitive at $3$. For $f=3m_i$, lift to $[l,fv,f^2w]$. The corresponding ideal of the order extends to the original ideal, since $l$ is prime to $f$. The $m_i$-th power of its class is in the local residue kernel and records the unit residue of the generator of the $m_i$-th power of the original ideal, up to inversion. Raise the lifted class to $m_i(3-(D_E/3))$, where $(D_E/3)$ is the Kronecker symbol. The additional factor, $2$ or $4$, kills the tame quotient and preserves the order of the $3$-part. Log identifies that part with $3R^-/3^{u_i+1}R^-$. The order $3^{s_i}$ of the resulting form is consequently the order of $m_i^{-1}\log(\alpha_i)^-\bmod 3R^-$. The target of localization has nested finite cyclic subgroups. On $C_E[3^j]$, the $i$-th source generator is $3^{\max(u_i-j,0)}g_i$, so
$$
 v_3|T_E[3^j]|=\sum_i\min(u_i,j)-\max_i\max(0,s_i-\max(u_i-j,0)). \tag{2}
$$
Use $0$ for the maximum on an empty source. Successive differences count the invariant factors with exponents at least $j$. This classifies the strict kernel even when kernel order and exponent differ. The supplement checks examples of both splitting types by exact principal ideal relations and local valuations as well as by (2).

## 2. The joint field count

Write $B_0(K)$ for the real base of the strict tower. When $3$ is nonsplit, use the ordinary $3$-class group. When $3$ splits, let $C$ be the Galois group of the maximal abelian pro-$3$ extension of $K$ unramified outside $3$ and locally contained in the cyclotomic $\mathbf Z_3$-extension at both primes over $3$. Use $B_0(K)=C^-$, its minus part for the real quadratic involution. The cyclotomic degree quotient has trivial quadratic action, so $C^-$ lies in its kernel. Abelian Leopoldt makes that degree-zero group finite. This realizes $B_0(K)$ as the anti-invariant degree-zero logarithmic class group. In either case let the real class field be the field corresponding to $B_0(K)/81B_0(K)$. In the split case it is cut out by $C^++81C^-$ and is Galois over $\mathbf Q$ since that subgroup is stable. A $3$-extension of a real field has trivial inertia at infinity. In the split case the real exponent-$81$ quotient factors through the ray class group of modulus $3^5\mathcal O_K$, since its inertia characters have order at most $81$ on the principal units of $\mathbf Q_3$. This bounds the modulus needed to read the real inertia image. [1, 3]

For a finite abelian group $A$, let $c_m(A)$ be the number of its cyclic subgroups of order $m$. For $m=81$, equivalently $54c_{81}(A)=|A[81]|-|A[27]|$.

**Theorem 2.** Form the compositum over $B$ of the real exponent-$81$ class field and the imaginary class field corresponding to $G_E/81G_E$. Inside this compositum consider cyclic degree-$81$ extensions of $B$ whose characters are surjective on both the real factor $B_0(K)$ and the imaginary torsion factor $T_E$. Each has a dihedral Galois group over $k$ and gives a field $L$ fixed by a reflection. The counts of isomorphism classes over $k$ and over $\mathbf Q$ are
$$
 M_k=4374\,c_{81}(B_0(K))c_{81}(T_E),\qquad M_{\mathbf Q}=M_k/2. \tag{3}
$$
In particular, when both groups are cyclic of order at least $81$, the counts are $4374$ and $2187$, respectively.

**Proof.** Base change to $B$ preserves each odd-order class-field group. On the two factors $\operatorname{Gal}(B/\mathbf Q)$ acts through $\delta$ and $\eta$ by signs. On any common quotient these actions must agree. An element with opposite signs forces that quotient to be killed by $2$, so the intersection over $B$ is trivial. The product group is
$$
 B_0(K)/81B_0(K)\ \oplus\ G_E/81G_E.
$$
The rank-one free quotient of $G_E$ splits as a topological $\mathbf Z_3$-module. A surjective character on $T_E$ therefore extends in $81$ ways to $G_E$. There are $54c_{81}(B_0(K))$ and $54c_{81}(T_E)$ surjective characters on the indicated factors by finite duality. Divide their product times $81$ by $54$ for simultaneous multiplication by a unit of $\mathbf Z/81\mathbf Z$.

The nontrivial element of $\operatorname{Gal}(B/k)$ inverts both factors. The induced quotient over $k$ is dihedral of order $162$. Its reflection subgroups are conjugate and have trivial core, so the reflection field has degree $81$ over $k$, with normal closure the dihedral field. Distinct kernels have distinct normal closures over $k$, and normal closures embedded in an algebraic closure are unchanged by conjugation over $k$. Hence they give distinct $k$-isomorphism classes. The degree over $\mathbf Q$ is $162$ and $k$ is the unique quadratic subfield, because two distinct quadratic subfields would give a subfield of degree four. The other action on $k$ reverses the relative sign between the two components of the character. A common scalar fixing the first surjective component must be $1$, so it cannot negate the second. The kernels are paired without fixed points and give (3). $\square$

If $B_0(K),T_E$ are cyclic with order at least $81$, normalize the coefficient of a real generator to one. The imaginary torsion coefficient takes $54$ unit values and the imaginary free coefficient takes $81$ values. There are six residue pairs modulo $3$, each with $729$ lifts. This count describes the lifts over $k$ before pairing over $\mathbf Q$.

A related count uses the imaginary factor alone. Let $N_j$ count cyclic degree-$j$ fields over $E$ in $G_E$, and let $E_1$ be the cubic subfield of its free $\mathbf Z_3$-extension. Among the degree-$81$ fields the number whose cubic subfield differs from $E_1$ is
$$
 N_{81}-\frac{1+2N_3+6N_9+18N_{27}}{27}=81c_{81}(T_E). \tag{4}
$$
Indeed the cubic is fixed by $27\chi$. It differs from $E_1$ exactly when $\chi$ has order $81$ on $T_E$. In the complementary case the free coefficient is a unit and the torsion coefficient is killed by $27$. After dividing by $54$ this gives $|T_E[27]|$, while the total number of characters killed by $27$ is $27|T_E[27]|$. If $T_E$ contains an order-$81$ class, the quotient $C_{81}^2$ of $G_E$ supplies $(81^2-27^2)/54=108$ distinct degree-$81$ kernels. In particular $(N_{81}-1)/107$ majorizes the indicator of the strict order-$81$ condition. The joint count (3) also detects small real bases.

## 3. Exact discriminants by inertia order

Let $d_\circ$ be the absolute discriminant of the member of $K,E$ unramified at $3$. Its discriminant is coprime to $-3$, and base change to $k$ gives $\mathfrak d_{B/k}=d_\circ\mathcal O_k$. For a character $\chi$ in (3), the permutation representation of the dihedral group on the $81$ cosets of a reflection is
$$
 \mathbf 1\oplus\bigoplus_{j=1}^{40}\operatorname{Ind}_{B}^{k}\chi^j .
$$
The restriction to the rotation subgroup contains every character once, and a reflection interchanges the opposite characters. The conductor formula for induction and the conductor of a permutation representation give
$$
 \mathfrak d_{L/k}=\mathfrak d_{B/k}^{40}
             \prod_{j=1}^{40}N_{B/k}\mathfrak f(\chi^j).
$$
The characters are unramified away from $3$ over $B$. Since $B/k$ is unramified or split at $3$ with total local degree two, and $L$ is totally imaginary with 81 pairs of complex embeddings, this yields the signed discriminant
$$
 \operatorname{disc}(L)=-3^{81+\beta}d_\circ^{80}. \tag{5}
$$
Here $\beta$ is the sum of the local conductor exponents in the product with local residue-degree weights. In particular the exponent at $2$ is already included in the factor $d_\circ^{80}$. [1, 4]

Let $3^s$ be the order of the imaginary component on $V$, and set $f_\kappa(t)=2t+\kappa$ for $t>0$ and $f_\kappa(0)=0$. Over $B$, the exponent for an imaginary character with inertia order $3^t$ is $f_\kappa(t)$, where $\kappa=1$ for unramified $E$ at $3$, $0$ for ramified $E$ without $\mu_3$, and $2$ for ramified $E$ with $\mu_3$.

To verify this, first suppose $E$ is unramified at $3$. Locally its pro-$3$ minus log lattice starts at $3R^-$. In the split case either factor maps onto the quotient by rational diagonal units. Base change to $B$ pulls back a character by the local norm through the tame quadratic extension with uniformizer $\varpi=\sqrt{-3}$. The traces of $\varpi^{2i}\mathcal O_B$ and $\varpi^{2i+1}\mathcal O_B$ are $3^i\mathcal O_E$ and $3^{i+1}\mathcal O_E$ in each completion. At depths at least two, log identifies the norm with the trace. For inertia order $3^t>1$, the character is nontrivial at depth $2t$ and trivial at depth $2t+1$. In ramified $E$, with $\pi^2=3u$, the minus log of $1+\pi^lR$ for $l\ge2$ is $3^{\lfloor l/2\rfloor}R^-$. The first depth giving triviality is $2(t+a)$, using the depth-one computation in §1 when $t=1,a=0$. The local extension $B/E$ is split or unramified quadratic. In the latter case the norm is onto at each principal-unit depth since every unit at that depth has a square root there and the norm of that square root is the original unit. Thus the exponent is unchanged.

For an unramified real component put
$$
 b_\kappa(s)=2\sum_{j=1}^{40} f_\kappa\!\big(\max(0,s-v_3(j))\big).
$$
The factor $2$ comes from the total local degree over $k_3$. The numbers of $j$ with $v_3(j)=3,2,1,0$ are $1,3,9,27$, respectively. The exact value in (5) is $\beta=b_\kappa(s)$.

| $s$ | Ramified $E$, no $\mu_3$ | Unramified $E$ | Ramified $E$, with $\mu_3$ |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 108 | 162 | 216 |
| 2 | 252 | 324 | 396 |
| 3 | 408 | 486 | 564 |
| 4 | 568 | 648 | 728 |

On a split real row the class field comes from the logarithmic $B_0(K)$. There $B/k$ splits over $3$, $B/E$ splits at the ramified prime $E_3=k_3$, and $d_\circ=D$. Let $3^r$ be the order of the real component on inertia. Over $\mathbf Q_3$ its conductor exponent for $r>0$ is $r+1$ since $4$ generates the principal units. The tame quadratic norm onto the principal units of $\mathbf Q_3$ preserves the inertia order, since a principal unit is the norm of its square root in $\mathbf Q_3$. The trace calculation gives the exact exponent $f_1(r)=2r+1$ for $r>0$ over $k_3$. The orders of both components are the same at the two places over $3$, since they are exchanged with inversion under $\operatorname{Gal}(B/k)$. The imaginary exponent is $f_2(s)=2s+2$ for $s>0$. For inertia order one the corresponding exponent is zero. When both exponents are positive their parity differs. The product has the larger conductor, since the smaller character is already trivial on the last nontrivial unit group of the larger one. For $\chi^j$ replace $r,s$ by $\max(0,r-v_3(j)),\max(0,s-v_3(j))$. Hence
$$
 \beta=\begin{cases}b_1(r)& r>s,\\ b_2(s)&s\ge r.\end{cases} \tag{6}
$$
Equations (5) and (6) are exact for the given inertia restrictions. In all cases $3^{81}d_\circ^{80}\le|\operatorname{disc}(L)|\le3^{809}d_\circ^{80}$. On the first two prime positions $3q,24q$, $E$ is unramified at $3$ and the upper bound improves to $3^{729}d_\circ^{80}$.

There is also a finite count by discriminant. In a splitting $G_E=\mathbf Z_3\oplus T_E$, write a generator of $V$ as $(3^h u,t_0)$ with $u\in\mathbf Z_3^\times$ and $h\ge0$. For each order-$81$ torsion character $\psi$ the values on the inertia generator are
$$
 \psi(t_0)+3^h u a\bmod81,\qquad a\bmod81.
$$
With $g=3^{\min(h,4)}$, each residue in the coset $\psi(t_0)\bmod g$ occurs $g$ times. If that coset excludes zero, the valuation is fixed. If it contains zero, the number of choices of inertia order $3^s$ is $g\varphi(3^s)$ for $0\le s\le4-\min(h,4)$, with $\varphi(1)=1$. Sum over full-order $\psi$, multiply by $c_{81}(B_0(K))$ on an unramified real row, and divide by two for rational isomorphism classes. For the logarithmic base, restrict all full-order real characters to its inertia subgroup as well, and divide the joint character count at each $(r,s)$ by $54$ over $k$ or $108$ over $\mathbf Q$. The exponents are invariant under both actions. Thus the formula counts fields of each discriminant from finite group data. It gives the possible local exponents without requiring each value to occur in a given global row.

For example, $h=0$ gives counts $(54,108,324,972,2916)c_{81}(B_0(K))c_{81}(T_E)$ over $k$ by imaginary order. If $h>0$, the ordinary mirror group $C_E=G_E/V$ is cyclic, and $T_E$ has exponent at least $81$, then $V$ must project nontrivially into $T_E/3T_E$ and $T_E$ must be cyclic. Indeed the image of $V$ in $G_E/3G_E$ has zero free coordinate and its quotient has dimension at most one. Hence $t_0$ is primitive and all counted characters have $s=4$. The ordinary cyclicity hypothesis matters here. For example $G_E=\mathbf Z_3\oplus C_{81}$ with $V$ generated by $(3,3t_0)$ for a generator $t_0$ has cyclic torsion but every value on $V$ is divisible by $3$.

The supplement checks the unit filtration in $(\mathbf Z/3^n\mathbf Z)[x]/(x^2-d)$ for $d=1,-1,3,-3$, using $n=4$ for $d=3$ and $n=5$ otherwise. These representatives cover the split, inert, and two ramified quadratic algebras over $\mathbf Q_3$. For (6) it enumerates all $3^9$ principal units modulo $(\sqrt{-3})^{10}$. The real coordinate is that of the norm in the procyclic principal units modulo $243$. The imaginary coordinate comes from $u/\bar u$ modulo the images of $\mu_3$. Recording the deepest occurrence of each coordinate pair determines the last nontrivial depth for each of the $81^2$ pairs of character coefficients. This checks the finite conductor and discriminant tables directly.

## 4. The exceptional-twist implication and the prime weights

Take $\Lambda=\mathbf Z_3[[T]]$, $T=\gamma-1$, with $\gamma$ of principal cyclotomic value $4$ on the real tower. Let $K_n=K\mathbf Q(\zeta_{3^{n+1}})^+$. Use the real tower $M$ given by the norm limit of the anti ordinary groups if $3$ is nonsplit in $K$ and of the anti degree-zero logarithmic groups if it splits. Put $B_n=M/(\gamma^{3^n}-1)M$, so its base is $B_0(K)$. On a fixed row the host character $\rho$ is quadratic of conductor prime to $3$, and matched positive indices $j$ have $\rho(-1)=(-1)^j$ and $\rho^{-1}\omega^{-j}=\delta$. For the strict group on $(\mathbf Q_3/\mathbf Z_3)(\rho^{-1}\kappa^{-j})$, where $\kappa$ is the full cyclotomic character, impose zero on decomposition at $3$ and on inertia outside $3$. Write $s_j$ for its $\mathbf Z_3$-length.

**Prior strict specialization and base-order estimate.** In these direct and split towers the strict group at each matched $j>0$ is dual to $M/(\gamma-4^{-j})M$. If $B_0$ is cyclic of order $3^b$, then for every $J\ge1$ at most $b$ matched $j\le J$ have $s_j>b(1+\lfloor\log_3 J\rfloor)$. A rank-zero row has trivial strict groups. We use the result in *Count II strict lengths outside a bounded set of twists*, equations (5), (6), (9), (10), and *Cubic fields detecting the fourth generator in a quadratic tower*, under “Base order and exceptional strict twists.” The latter also gives a bound by the number of integral generators of $M$ when finite. [5]

For the specialization, at precision $3^a$ take $n=\max(0,a-1-v_3(j))$ so the coefficient is trivial over $K_n$. Restriction gives equivariant homomorphisms there by inflation–restriction, since a tame involution acts by $-1$ on the finite coefficients. Their equivariance prescribes $\gamma=4^{-j}$. In the nonsplit case the residual action on local decomposition is nontrivial, so a zero divisible localization has a finite local primitive. The unique prime over $3$ has invariant class, which the anti homomorphism kills. In the split case killing the kernel of the local cyclotomic projection is necessary and sufficient. The remaining localization is inflated from $\mathbf Z_3$, whose $H^1$ on the divisible twisted group vanishes because $4^{-j}-1\ne0$ acts surjectively. This gives the logarithmic local condition. Over the lower layers, abelianizing a cyclic layer extension imposes the commutator relation $\gamma^{3^n}-1$. In the nonsplit case the single inertia lift is invariant after abelianization, and in the split case the lower and upper local cyclotomic towers agree. This gives the norm control $B_n=M/(\gamma^{3^n}-1)M$. The identifications at finite precision agree by norm, giving the asserted specializations.

If $B_0$ is cyclic, compact Nakayama gives $M=\Lambda/I$. Choose $F_0\in I$ with $F_0(0)=3^b$. For $x_j=(4^{-j}-1)/3$, $s_j\le v_3(F_0(3x_j))$ whenever the value is nonzero. In the restricted series $F_0(3X)$ the coefficient on $X^i$ has valuation at least $i$. Its minimum coefficient valuation $\mu$ is at most $b$. Weierstrass preparation after division by $3^\mu$ gives a unit times a monic polynomial of degree at most $\mu$. For each root, remove a closest node $x_h$ in valuation distance. Every other node has valuation of its distance to the root at most $v_3(x_j-x_h)=v_3(j-h)\le \lfloor\log_3 J\rfloor$, by the ultrametric inequality and lifting the exponent. Summing over the roots gives the base-order estimate, including the case of roots that equal a node. If $B_0=0$, Nakayama gives $M=0$.

Two further evaluations will be used. At $T=3$, equivalently $\gamma=4$, the specialization has dual $T_E$. This follows from the same descent with positive power $4$ in place of $4^{-j}$. The coefficient character is $\delta\langle\kappa\rangle=\eta\kappa$. Restricting to $E$ and applying Kummer theory gives the minus radicals with valuations divisible by $3^a$ at finite precision and with trivial divisible local class at $3$. Away from $3$, these are the unramified radicals. Taking the $3^a$-th root of the principal ideal gives the ordinary $3^a$-torsion class group, since the global units have order prime to $3$. With a representative prime to $3$, trivial local class in the divisible Kummer group requires its unit logarithm to lie in $3^a L_v$. Indeed the pro-$3$ completion of a local unit group modulo its torsion is the log lattice and the torsion disappears under repeated cubing in the Kummer direct system. These are exactly the conditions defining $T_E$, even for a split $K$ or when an Euler factor vanishes. [5, 6]

Put
$$
 A(D)=60\zeta_K(-1)=
 \sum_{\substack{t\in\mathbf Z,\ t^2<D\\t^2\equiv D\bmod4}}\sigma_1((D-t^2)/4).
$$
The primitive integral annihilator $G(T)$ of the real $M$ is normalized by $G(4^{1-u}-1)=L_3(u,\delta)$, with the even branch of the $3$-adic Dirichlet $L$-function. In particular
$$
 G(15)=(1-3\delta(3))L(-1,\delta)=-\tfrac15(1-3\delta(3))A(D). \tag{7}
$$
The finite-level proof uses the integral Stickelberger relation in the $\eta$-part of the ordinary mirror class groups. For the real tower, dualize its ordinary $S$-class quotients and tensor by roots of unity in the cyclotomic layers. The resulting Kummer radicals inject into the odd mirror class groups, since the only odd unit component is that of the roots of unity and $\eta\ne\omega$. The norm limit of these $S$-class quotients is the real $M$. At nonsplit $3$ the removed prime class is invariant. At split $3$ the local cyclotomic generators killed in the $S$-class quotient map under norms by successively higher powers of $3$, so their inverse limit is zero. One can smooth with $c\equiv1\bmod3$ and $\eta(c)=-1$, where the projected smoothing factor is a unit. The tame inertia groups generate the relative $3$-Sylow in descent from the full conductor, so norms onto the quadratic-component class groups are surjective. Contravariance and the cyclotomic twist give the adjoint substitution $1+T\mapsto4/(1+T)$ and yield the primitive even-branch series on the real group. The second equality in (7) uses $\zeta(-1)=-1/12$ and $\zeta_K(s)=\zeta(s)L(s,\delta)$. The factor multiplying $A(D)$ is a $3$-adic unit. [5, 7, 8]

**Proposition 3 (four exceptions).** Suppose $M=\Lambda/I$ is cyclic. Write $b=v_3|B_0(K)|$, $e=v_3|T_E|$, and $a_D=v_3(A(D))$. If at one cutoff $J$ four matched positive indices have $s_j>3(1+\lfloor\log_3 J\rfloor)$, then
$$
 \min(b,e,a_D)\ge4,\qquad b+e+a_D\ge16. \tag{8}
$$
In particular $B_0(K)$ and $T_E$ each have a cyclic quotient of order $81$, and $81\mid A(D)$.

Let $L_0=\lfloor\log_3 J\rfloor$. For the four nodes $x_i=x_{j_i}$, every $F\in I$ satisfies $v_3(F(3x_i))\ge4+3L_0$. No three indices are congruent modulo $3^{L_0}$, since the common parity would make their span at least $4\cdot3^{L_0}>J$. Also $L_0\ge1$, and lifting the exponent gives $v_3(x_i-x_h)=v_3(j_i-j_h)\le L_0$ for distinct nodes. Thus each Lagrange denominator has valuation at most $3L_0-2$. Divide $F$ by the distinguished polynomial $\prod_i(T-3x_i)$, with integral quotient. For $c\in\mathbf Z_3$, write $m_i=\min(2,v_3(c-x_i))$, setting $m_i=2$ at equality. The quotient contribution at $3c$ is divisible by $3^{4+\sum m_i}$. In the Lagrange interpolation of the remainder, $F(3x_i)$ divided by the denominator has valuation at least six, which supplies $4+m_i$. The other numerator factors supply $\sum_{h\ne i}m_h$. This gives $v_3(F(3c))\ge4+\sum m_i$. At $c=0,1$ use the ideals of evaluations $3^b\mathbf Z_3,3^e\mathbf Z_3$. The cyclic specialization at $T=3$ implies $T_E$ is cyclic. At $c=5$ use $F=G$ and (7). Each $x_i$ contributes at least one across the three centers, which represent all residues modulo $3$. This proves (8). The four-node argument and the strict local comparison are recorded in the prior notes cited in [5, 6]. $\square$

### Sufficient mean on the original marked-prime windows

The first-stage positions are $3q,24q$, where $q\equiv3\bmod8$ is prime in $(V/2,V]$. The second-stage positions are $3d,24d,qd,8qd$, where $d\equiv7\bmod16$ is a prime in $(\sqrt U,U]$ meeting the second-stage congruences, including $d\equiv-1\bmod q$. More explicitly, on the common scales take $z=Y^{\varepsilon/5}$ for fixed $0<\varepsilon<1/52$, $V=e^z$, and $\log U=z(\log Y)^2$. Use the fixed class $d\equiv7\bmod16$, $d\equiv-1\bmod p$ for all odd primes $p\le z$. Retain $d$ when exactly one eligible mark $q$ divides $d+1$. Use the uniform law on those $d$, with their unique marks. Under this law the exact mass of mark $q$ is proportional to $N_q u_q$, the size $N_q$ of its prime fiber times its unique fraction $u_q$. Along the common Landau–Page scales the original prime estimates give $N_q/N_0=(1+o(1))/(q-1)$ uniformly in $q$, with $N_0$ the unmarked population. Brun–Titchmarsh and $\sum_{V/2<q\le V,\ q\equiv3\bmod8}1/(q-1)=O(1/\log V)$ give $u_q=1-O(1/\log V)$. This explains the harmonic first marginal used by the sieve. [9, 10]

Use the prior residual line estimates on these scales. If a row has base rank $r_0$ over $\mathbf F_3$, its line count is $(3^{r_0}-1)/2$. Let $L_1,L_2$ be the sums of these counts at the first and second stages. The estimates give $\mathbf E L_1\le4/3+o(1)$ and $\mathbf E[L_2\mid q]\le8/3+o(1)$ uniformly, for the unique-mark law. The analytic goodness conditions discard $o(1)$ of the pairs on the same scales. These are the sieve and analytic inputs, with the second-stage bound conditional on each mark. The budgets $L_1\le1,L_2\le2$ make every nonzero row cyclic and permit at most three nonzero rows. [9, 10]

For a row position $\rho$ write
$$
 b_\rho=\mathbf E[\mathbf1_{81\mid A(D)} M_k],
$$
using (3) with the ordinary base on direct rows and the logarithmic $B_0(K)$ on the split real row. On a budget-admissible stage flag any nonzero row with all three necessary conditions from (8). Let $F_i$ indicate that stage $i$ has such a row, and $A_i$ indicate that it passes its line budget with $F_i=0$. With $W_1=F_1(2-L_1)_+$ and $W_2=F_2(3-L_2)_+$ one has
$$
 2(1-A_1)\le L_1+W_1,\qquad 3(1-A_2)\le L_2+W_2 .
$$
The first pass is a function of $q$. Multiplying the second inequality by $A_1$ and using the conditional bound on $L_2$ yields
$$
 \mathbf E[A_1A_2]\ \ge\
 \tfrac19\mathbf E A_1-\tfrac13\mathbf E[A_1W_2]-o(1)
 \ \ge\ \frac{2-\mathbf E[3W_1+18A_1W_2]}{54}-o(1).
$$
A flag has a nonzero line, so $W_1\le F_1$ and $W_2\le2F_2$. By the field count, $\mathbf1_{81\mid A(D)}M_k/4374$ majorizes the flag of an individual row on all six positions. Therefore
$$
 3\sum_{\text{two first positions}} b_\rho
       +36\sum_{\text{four second positions}} b_\rho
       \ \le\ 8748-\xi,\qquad \xi>0, \tag{9}
$$
on arbitrarily late common scales would give a share at least $\xi/(54\cdot4374)-o(1)$ after the analytic discards. Every pair in this share would have at most nine exceptional indices among its six quadratic progressions at any common cutoff, by Proposition 3 and the line budgets. A uniform per-position upper mean bounded by $1458/25$ minus a fixed positive constant would suffice, as the coefficients in (9) sum to $150$. The corresponding thresholds for the rational counts are half as large. Using the mirror-only majorant $\mathbf1_{81\mid A}(N_{81}-1)/107$ gives the alternative sufficient threshold $214-\xi$ on the same weighted sum with those unscaled numerators. This is a criterion for one strict arithmetic input of prime-pair selection. Both moving-window estimates remain open, and the Riemann hypothesis is outside the conclusions of these criteria.

## 5. The first-stage census and its finite implication

For each prime $3<q\le20{,}353{,}259$ with $q\equiv3\bmod8$, take $D=3q,24q$. The mirror discriminants are $-q,-8q$. The prime endpoints are inclusive as shown in the table. Both real rows are ramified at $3$, so $B_0(K)=\operatorname{Cl}(K)[3^\infty]$. Call a row a double flag if $81\mid h(E)$ and $81\mid A(D)$.

| Prime range | Primes | Rows | $81\mid h(E)$ | Double flags |
|---|---:|---:|---:|---:|
| $5$–$139$ | 9 | 18 | 0 | 0 |
| $140$–$108{,}999$ | 2,600 | 5,200 | 76 | 7 |
| $109{,}000$–$2{,}312{,}999$ | 40,016 | 80,032 | 1,301 | 74 |
| $2{,}313{,}000$–$20{,}353{,}259$ | 280,358 | 560,716 | 9,850 | 632 |
| Total | 322,983 | 645,966 | 11,227 | 713 |

The exhaustive search used negative-discriminant class-number screening, then Siegel divisor sums on the $81$-divisible rows. The first $85{,}250$ rows also have a separate half-interval character-sum check. The archives record completed blocks, the 713 double flags, and the six real class-group certificates. The short replay sieves the prime denominator again, counts reduced forms and checks the actual ordinary Sylow decomposition on every double flag, recomputes the 713 values of $A(D)$, and applies (2) to each flag. It uses the saved class-number counts, double-flag list and block totals as input. The six real quadratic groups are initialized and certified in separate GP processes. The local pilot checks 36 flags and one order-$81$ control by the independent principal-ideal calculation. The control, at $q=103{,}979$, $D=2{,}495{,}496$, has $v_3(A)=1$ and is outside the double flags. [11]

| Strict invariant factors by order | $1$ | $3$ | $3,3$ | $9$ | $9,3$ | $27$ | $27,3$ | $81$ | $243$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Double flags | 232 | 295 | 25 | 116 | 18 | 17 | 4 | 5 | 1 |

In particular the exponents $1,3,9,27,81,243$ occur $232,320,134,21,5,1$ times. The last six rows are as follows.

| $q$ | $D$ | $v_3(A(D))$ | $T_E$ | Full real class group | Maximum exceptions from the base estimate |
|---:|---:|---:|---|---|---:|
| 4,058,891 | 12,176,673 | 4 | $C_{81}$ | $C_{15}$ | 1 |
| 6,077,299 | 145,855,176 | 5 | $C_{81}$ | $C_6$ | 1 |
| 7,192,883 | 21,578,649 | 6 | $C_{81}$ | $C_3$ | 1 |
| 10,572,659 | 31,717,977 | 4 | $C_{81}$ | $C_3$ | 1 |
| 13,222,091 | 317,330,184 | 4 | $C_{81}$ | $C_6$ | 1 |
| 20,353,259 | 61,059,777 | 4 | $C_{243}$ | $C_9$ | 2 |

The ordinary mirror in the fifth row has $3$-part $C_{243}\oplus C_3$, so a cyclicity assumption on the ordinary mirror would lose a hit. All six real bases are cyclic. Their base lengths are $1,1,1,1,1,2$, so the prior base-order estimate applies at every cutoff. Elsewhere either zeta divisibility or the strict order-$81$ condition fails. **Every cyclic first-stage row in the stated prefix therefore has at most three exceptional matched twists at every cutoff.** The zeta-masked mixed count in (9) is zero throughout this finite first-stage population. This assertion uses the first-stage ordinary real base.

For the mirror-only event, let $P(V)$ be the eligible primes in $V/2<q\le V$, and $Z(V)=\sum_{q\in P(V)}(q-1)^{-1}$. For either position $\alpha=3,24$ let $p_\alpha(V)$ be the sum of weights $(q-1)^{-1}$ for hits at $D=\alpha q$, divided by $Z(V)$. Over nonempty windows with $V\le20{,}353{,}259$, the maximum of $3(p_3(V)+p_{24}(V))$ is attained exactly on
$$
 [8{,}108{,}662,8{,}108{,}699).
$$
There are $65{,}040$ eligible primes there and the hits are at $q=4{,}058{,}891,6{,}077{,}299,7{,}192{,}883$. The exact value is
$$
 \frac{3(1/4058890+1/6077298+1/7192882)}{Z(8108662)}
 \ \in\
 [0.000147993588820120347916275722339896730493671,\,
  0.000147993588820120347916275722339896730493673].
$$
Each prime enters at $q$ and exits at $2q$, giving constant cells. The verifier includes the closed cutoff and the reversed endpoint convention $V/2\le q<V$. For that convention the maximizing interval is open on the left and closed on the right. Using integer prefix sums of $\lfloor S/(q-1)\rfloor$, with $S=10^{48}$, bounds the denominator in a cell with $n$ primes by $[F_*/S,(F_*+n)/S]$ where $F_*$ is the prefix difference. Exact rational bounds separate the maximizing cell from every other cell. The harmonic denominator here is a finite statistic of the first stage. Actual two-stage fibers have the weights $N_q u_q$, and the finite statistic gives no uniform control along arbitrarily late common scales. [11]

## 6. Ordinary imaginary towers on the 81 early flags

Take the 81 double flags through $q=2{,}312{,}999$. Let $L_n=E\mathbf Q(\zeta_{3^{n+1}})^+$, with $L_0=E$, and write $A_n=\operatorname{Cl}(L_n)[3^\infty]$. The $3$-class groups of the real cyclotomic layers vanish by induction using the ambiguous class-number formula, since a single prime ramifies totally at each cubic step. A nonzero $3$-group would have a nonzero invariant under the cubic action. Prime-to-$3$ descent then makes the full ordinary $A_n$ minus for complex conjugation. Neither $E$ nor $L_n$ contains $\mu_3$. Thus the minus $3$-part of the unit group is zero and ideal extension on $A_n$ is injective by Hilbert 90. These ordinary imaginary towers differ from the strict real tower of §4. [1, 8, 12]

### Class-number gains and the lattice shift

For $j\ge1$ let $d_j=v_3(h(L_j)/h(L_{j-1}))$, $e_j=2\cdot3^{j-1}$, and $\pi_j=\zeta_{3^j}-1$. Write $F(X)=G(4(1+X)-1)$, with $G$ as in (7). The finite evaluations can be obtained from
$$
 P_N(Y)=-\sum_{\substack{1\le u<M_N\\(u,M_N)=1}}\frac{u}{M_N}\,
       \eta(u) Y^{\,\ell(u)\bmod N},
 \qquad M_N=3N|D_E|,\quad N=3^j,\quad
 4^{\ell(u)}=\langle u\rangle .
$$
Here $3\nmid D_E$ for these rows. The polynomials are compatible modulo $Y^N-1$. In the reduction from $3N$ to $N$ the sum of the three fractions for each lift is $u/M_N+1$. The additional term sums to zero since $\eta$ is odd and $\ell(-u)=\ell(u)$. To see integrality of a coefficient, fix the residue of $u$ modulo $3N$. By the Chinese remainder theorem the weighted sum over its lifts has a numerator divisible by $|D_E|$ by the ordinary $L(0,\eta)$ formula, and by $3N$ because $\sum_{x\bmod |D_E|}\eta(x)=0$. This works for each sign of the residue modulo $3N$. The limit is the integral distribution in the $Y-1$ variable with $Y=1+X$. Its specialization at $Y=4^{k-1}$ gives the even-branch $L_3(1-k,\delta)$ by the usual smoothed Bernoulli interpolation, with the smoothing factor a unit as in §4. For $Y=\zeta_{3^j}$, the test character is $\eta\psi_j$, where $\psi_j(4)=\zeta_{3^j}$. The finite Bernoulli formula gives $Z_j=F(\pi_j)=L(0,\eta\psi_j)$, with the positive cyclotomic exponent in $P_N$.

The relative CM class-number formula gives $d_j=v_{\pi_j}(Z_j)$. The surviving odd characters between layers are the conjugates of $\eta\psi_j$, and the powers of two and CM unit indices are $3$-adic units. The norm valuation at $3$ equals the $\pi_j$-valuation since the coefficient field is totally ramified of residue degree one. At the first step, the real cubic of discriminant $81$ has class number one. Its Minkowski bound is two and $x^3-3x+1$ is irreducible modulo two. The roots of unity of $L_1$ equal those of $E$. A new root of unity could only give $E=\mathbf Q(\mu_3)$ or $L_1=\mathbf Q(\mu_7)$, both excluded by the quadratic subfield and ramification. For a unit $u$ of $L_1$, $u/\bar u$ is a root of unity, and its cube is the ratio of the two conjugates of the norm of $u$ to $E$. This is a square in the roots of unity of $E$. Cubing preserves square classes, so $u$ can be made real by multiplying by a root of unity. The CM unit index is therefore one. The relative class-number formula now gives $h(L_1)=h(E)N(Z_1)/4$. The replay forms $P_{27}$, computes the exact resultants at orders $3,9,27$, and reads the order $\lambda$ of its shift $P_{27}(1+X)\bmod3$. This computes the order of $\bar F$ because the modulus reduces to $X^{27}$. The orders $2,3,4,5,6,7,8$ occur $42,24,8,3,2,1,1$ times. For $j\ge3$, $e_j\ge18$ and $\lambda\le8$. The term of degree $\lambda$ is the unique term of smallest valuation at $\pi_j$, so $d_j=\lambda$ there. [8, 12]

Put $\mathcal X=\varprojlim A_n$ for ideal norms, $Y=\sigma_4^{-1}$ on the imaginary tower, and $X=Y-1$. The limit has no finite submodule. Indeed a finite submodule is fixed by an open subgroup and killed by $3^b$ for some $b$. Extension of the norm projection from a sufficiently high layer to one at least $b$ steps higher kills the projection, since extension after norm is the group trace. Injectivity of extension makes the projection at the lower layer zero. Ferrero–Washington and the Iwasawa class-number formula therefore give that $\mathcal X$ is free over $\mathbf Z_3$ of rank $\lambda$, the eventual gain. [8, 12]

When $3$ is inert, control gives $A_n=\mathcal X/(Y^{3^n}-1)\mathcal X$, by abelianization and elimination of the single inertia lift. When $3$ splits, choose lifts $\tau,\bar\tau$ of the cyclotomic generator in the two inertia groups over $E$. Put $d=\bar\tau\tau^{-1}\in\mathcal X$, and $J=X\mathcal X+\Lambda_X d$ for $\Lambda_X=\mathbf Z_3[[X]]$. Killing the two inertia lifts at level $n$ imposes their difference $\nu_n d$ in the abelian quotient, where $\nu_n=(Y^{3^n}-1)/(Y-1)$. The commutator relation is $(Y^{3^n}-1)\mathcal X=0$. This gives
$$
 A_n=\mathcal X/\nu_n J .
$$
The lattice $J$ has full rank since $\mathcal X/J=A_0$ is finite. In both cases the passage to level $j$ multiplies the relation lattice by $\Phi_{3^j}(Y)$. The determinant of this operator has valuation $d_j$, by the index of the two relation lattices. Modulo $3$, $\Phi_{3^j}(Y)=X^{e_j}$, which kills the reduction of $\mathcal X$, or of $J$ in the split presentation, whenever $e_j\ge\lambda$. If also $d_j=\lambda$, the operator is $3$ times an integral automorphism of the lattice. Consequently the level-$j$ relation lattice is $3$ times the preceding one in the same ambient $\mathcal X$. It adds one to each Smith exponent after padding by zeros to length $\lambda$. This proves the uniform shift from level two for the entire table.

### The finite anchors

The supplement includes the 81 rows in increasing $q$, with 39 inert and 42 split at $3$. In each row a Smith exponent $a$ denotes a cyclic factor of order $3^a$. The table gives $A_0,A_1,A_2$. For every $n\ge2$ add $n-2$ to each of the $\lambda$ exponents in that row's $A_2$.

For the inert cyclic bases, the ordinary module at level one is cyclic over $\mathbf Z_3[Y]/(Y^3-1)$. The Stickelberger polynomial $P_3$ annihilates it and has determinant of valuation $v_3(h(E))+d_1$, using its values at $1,\zeta_3$. Thus it gives an exact presentation by equality of orders. Reduce the multiplication matrix on $1,Y,Y^2$ to Smith form. Equivalently, if $b=v_3(h(E))$ and $2b>d_1\ge1$, the exponents are $b+1,\lfloor d_1/2\rfloor,\lfloor(d_1-1)/2\rfloor$, omitting zeros. In the order of pairs with matching residues in $\mathbf Z_3\times\mathbf Z_3[\zeta_3]$, the class of $1$ has order $3^{b+1}$ and the quotient by it is $\pi_1\mathbf Z_3[\zeta_3]/\pi_1^{d_1}$. Six other inert fields give the shift already at the first step, using the largest nilpotent block bound $\lambda-r_0+1$ on $\mathcal X/3$, where $r_0$ is the base rank. The other seven inert first layers are certified by the ideals described below. For all 39 inert rows, $d_2=\lambda\le6$, and the shift applies already at step two. [11, 12]

For split mirrors, let $c_0$ be the $3$-part of the class of a prime above $3$. The marked-prime calculation in *Ordinary minus class groups when 3 splits* gives
$$
 \dim_{\mathbf F_3}J/(3,X)J
   =1+\dim_{\mathbf F_3} A_0/(3A_0+\langle c_0\rangle).
$$
The exact sequence for multiplication by $X$ on $0\to J\to\mathcal X\to A_0\to0$ has kernel image $\langle c_0\rangle$ from $\mathcal X^\Gamma$. The image of $J/XJ$ in $\mathcal X/X\mathcal X$ is the free inertia line. Thus $J/XJ$ is an extension of that line by $A_0/\langle c_0\rangle$, which splits additively and gives the rank formula. To identify the invariant image, use the ambiguous ideal sequence. In the minus group the unit cohomology vanishes, so $A_n^\Gamma$ is generated by the extended $A_0$ and the prime class $c_n$ over the marked prime. Its quotient by the extended classes has order $3^n$, and $3^n c_n$ is the extension of $c_0$. Norms on extended classes multiply by the relative degree. The inverse limit of the invariant groups is therefore the line generated by the coherent $c_n$, giving the stated image. The Jordan bound on $J/3J$ then gives the shift from the base on 36 split rows. [12]

For the three other split bases, $c_0$ generates $A_0$. The invariant line $C=\mathbf Z_3 c$ in $\mathcal X$, generated by the coherent prime classes, is the kernel of $X$ and is saturated over $\mathbf Z_3$. The abelian main conjecture gives $\operatorname{char}_{\Lambda_X}\mathcal X=(F(X))$ in the orientation $Y=\sigma_4^{-1}$. This is the odd $\eta$ component after adjoining $\mu_3$ and descending through the prime-to-$3$ factor. In the Tate module formulation the direct limit under ideal extension has Tate module $J$. Identify $A_n=\mathcal X/\nu_n J$ with the subgroup $\nu_n^{-1}\mathcal X/J$ of $\mathcal X[1/3]/J$. The transition map is multiplication by $\nu_m/\nu_n$ in the original coordinates and inclusion in these coordinates. The sums $
u_n$ tend to zero on $\mathcal X$, by continuity of the cyclotomic action modulo each power of $3$. Hence the limit is $\mathcal X[1/3]/J$, and $J$ has the same characteristic ideal as $\mathcal X$. With $C$ removed this yields $\operatorname{char}(\mathcal X/C)=(F(X)/X)$. The image of the inertia lift $d$ generates $\mathcal X/C$ by Nakayama, since its quotient by $X$ and $\mathbf Z_3 d$ is $A_0/\langle c_0\rangle=0$. The cyclic, $\mathbf Z_3$-free module $\mathcal X/C$ thus has relation $F(X)/X$. Lifting to $\mathcal X$ gives $(F(X)/X)d=u|A_0|c$ for a unit $u$, because setting $d=X=0$ gives $A_0$. Absorb $u$ into $c$. At level $n$, imposing $\nu_n d=0$ reduces $(F(X)/X)d$ to $(P_{3^n}(Y)/X)d$ by finite distribution compatibility. Thus $A_n$ is generated by $c,d$ over $R_n=\mathbf Z_3[Y]/(Y^{3^n}-1)$, with the following relations. [12, 13, 14]
$$
 Xc=0,\qquad (P_{3^n}/X)d=|A_0|c,\qquad \nu_n d=0.
$$
The generator $c$ is a unit multiple of $c_n$ and has order $3^n|A_0|$. This is the split Euler factor presentation, with $P_{3^n}(1)=0$ and division by $X=Y-1$ in the polynomial representative. In particular at level one, the cokernel of the marked cyclic subgroup is $\mathbf Z_3[\zeta_3]/(\pi_1^{d_1-1})$. The saved Smith table uses this presentation and the corresponding order of $c_1$. The remaining three split first layers are certified by ideals. For all split rows except $D_E=-5{,}440{,}664$, the recurrence applies at the second step, since $d_2=\lambda$ and the largest nilpotent block on $J/3J$ has length at most six. The exceptional step is resolved next. [11, 12]

### Trace lattices and the prime above 109

In a CM field $L$ of degree $2g$, take a fractional ideal $I$ with $I\bar I=\mathcal O_L$. The form $x\mapsto\operatorname{Tr}_{L/\mathbf Q}(x\bar x)$ is an integral positive-definite quadratic form on the ideal lattice. For nonzero $x\in I$, $x\bar x$ is an integral totally positive element, with positive integer norm in the real subfield. AM–GM over the $g$ real embeddings gives trace at least $2g$. Equality requires $x\bar x=1$, which by equality of ideal norms forces $(x)=I$. Conversely a norm-one generator has trace $2g$. In the quotient of norm-one ideals by norm-one principal ideals, the kernel of the map to the ordinary class group is killed by two. Indeed if $I=(\alpha)$ then $I^2=(\alpha/\bar\alpha)$ with relative norm one. Thus the trace test certifies orders on the $3$-primary subgroup.

If $R_0$ is the Gram matrix after an integral unimodular basis change, every vector $v$ of squared length at most $2g$ satisfies
$$
 v_i^2\le 2g (R_0^{-1})_{ii}
$$
by Cauchy–Schwarz for the Gram metric. The replay verifies the basis determinant and enumerates this integer box with rational arithmetic. For ten degree-six fields it first checks the proposed generator ideals, the upper-order principal factors, and the exact orders using this test at length six. It checks every projective line in the subgroup killed by three. Since any nontrivial kernel meets that subgroup, these $697$ checks certify independence. The product of orders attains the class-number $3$-part in each case. [11]

For the final field $D_E=-5{,}440{,}664$, $q=680{,}083$, the projected prime form above $7$ certifies $A_0=C_{81}$, and the degree-six trace test gives $A_1=C_{243}\oplus C_3^3$. The resultant calculations give $d_1,d_2,d_3=4,10,8$ and $\lambda=8$. Put $W_0(t)=\det(t-X\mid\mathcal X)$ and $N_2(t)=((1+t)^9-1)/t$. Both are monic of degree eight with reduction $t^8$, since the pro-$3$ action makes $X$ nilpotent modulo $3$. The polynomial $B_2=(N_2-W_0)/3$ is integral and Cayley–Hamilton gives $\nu_2 J=3B_2(X)J$. At $\pi=\zeta_9-1$, the norm of $W_0(\pi)$ equals the determinant of $\Phi_9(Y)$ up to sign by the resultant formula. Its valuation at $\pi$ is $d_2=10$, and $N_2(\pi)=0$ with $v_\pi(3)=6$. Hence $v_\pi(B_2(\pi))=4$ and $\bar B_2$ has order exactly four in $t$.

The image $U=(J+3\mathcal X)/3\mathcal X$ has dimension seven from $A_0$. Since $\nu_1\bmod3=X^2$ and $A_1$ has rank four, $\dim X^2U=4$. The Jordan block lengths on $U$ have sum seven and the sum of their truncations at two is three. The only possibility is $(6,1)$. Thus $\dim B_2(X)U=2$. The group $A_2=\mathcal X/(3B_2(X)J)$ has rank eight and $3A_2\simeq\mathcal X/B_2(X)J$ has rank six. Its order is $3^{18}$.

The order witness uses a prime $\mathfrak P$ above $109$ in $L_2$. Take the quadratic generator $a=\sqrt{D_E/4}$ and real generator $b$ satisfying $C(b^3-3b)=0$ with $C(t)=t^3-3t+1$, in the displayed compositum model in the supplement. The residues $a=63,b=7\bmod\mathfrak P$ specify a unique prime. Put
$$
 H=2h(E)N(Z_1)N(Z_2),\quad
 N(Z_1)=4201308,\quad N(Z_2)=1978621009300685267136,\quad
 \mathfrak J=\mathfrak P^{\,H/3^{18}}.
$$
Here $h(E)=1782$. The primitive norms give $v_3(H)=18$. The cofactor is used to construct the test ideal, whose order is proved by the exact identities below. The replay reduces $\mathfrak J^{243}$ to a representative $D'$, checking the exact principal factor in every ideal reduction. On the ideal $(D'/\overline{D'})^2$ the maximum of the 18 scaled inverse-Gram diagonal entries is $635/680083$, so every coordinate bound is zero. On its cube that maximum is $1$ and the replay verifies $-1$ as a norm-one generator. A lift of a saved first-layer order-three ideal gives a separate control with the same triviality pattern. The prime witness therefore has order $729$ before the exponent $243$ is applied, in the class represented by $(\mathfrak J/\bar{\mathfrak J})^2$. With eight factors, of which six have exponent at least two and one has exponent at least six, the minimum sum is $6+5\cdot2+2=18$. This forces
$$
  A_2=C_{729}\oplus C_9^5\oplus C_3^2.
$$
All higher layers follow by the lattice shift already proved. The degree-$18$ replay initializes the field and labels the prime by residues before a separate short certification pass. It uses number-field and exact ideal arithmetic throughout. [11]

## 7. Relation to earlier work and reproducibility

Brink studies prime decomposition and the unramified beginning of the anticyclotomic extension of an imaginary quadratic field. The torsion description in §1 uses that same unramified intersection, expressed as the kernel of the normalized local logarithm after removing local roots of unity. Cohen and Thorne count cubic fields with a prescribed quadratic resolvent through cubic characters and discriminants, and Bhargava, Taniguchi and Thorne provide cubic counts with local specifications of the type used for the residual line budget. The count in §2 uses paired order-$81$ characters on two different quadratic components over $k$. The conductors in §3 depend on their restrictions to inertia, including the locally cyclotomic real component at split $3$. Gold's computations of quadratic $\mathbf Z_3$-invariants and the classical abelian $\mu=0$ theorem provide context for the ordinary imaginary towers. [2, 8, 10, 15, 16]

The supplement contains the exact table inputs, finite classifiers, certificates, and a deterministic runner. It can be extracted and checked offline with Python, PARI/GP and a C compiler on Linux. The bounded replay takes the exhaustive class-number screen's completed blocks as input, then recomputes the local factors and zeta evaluations on every double flag and the six small real bases. The ordinary tower rebuild checks all character norm gains and all ten saved degree-six ideal certificates, plus the separate degree-$18$ anchor. The other ordinary first-layer presentations and recurrence tables are supplied as data with the formulas in §6. The supplement README identifies the saved inputs and the checks run from a clean extraction.

## References

1. J. S. Milne, *Class Field Theory*, for global and local reciprocity, ramification filtrations and abelian class fields. [Course notes](https://www.jmilne.org/math/CourseNotes/CFT.pdf)
2. D. Brink, *Prime decomposition in the anti-cyclotomic extension*, Math. Comp. **76** (2007), 2127–2138. [DOI](https://doi.org/10.1090/S0025-5718-07-01964-3)
3. J.-F. Jaulent, *Classes logarithmiques des corps de nombres*, J. Théor. Nombres Bordeaux **6** (1994), 301–325. A. Brumer, *On the units of algebraic number fields*, Mathematika **14** (1967), 166–172. [Jaulent](https://www.numdam.org/item/JTNB_1994__6_2_301_0/) · [Brumer](https://doi.org/10.1112/S0025579300003703)
4. J.-P. Serre, *Local Fields*, Springer GTM 67, Chapter VI, for Artin conductors and the conductor-discriminant formula. [DOI](https://doi.org/10.1007/978-1-4757-5673-9)
5. *Count II strict lengths outside a bounded set of twists*, research note, equations (5), (6), (9), (10) on exact control. *Cubic fields detecting the fourth generator in a quadratic tower*, research note, “Base order and exceptional strict twists.” These prior results and their hypotheses are restated and proved in §4 in the quadratic case. [Source map in the supplement](supplement/PROVENANCE.md)
6. *Four matched twists on a cyclic quadratic row* and *Imaginary class groups and real quadratic zeta values on the same row*, research notes, including the localization comparison and the four-node bound. [Source map in the supplement](supplement/PROVENANCE.md)
7. D. Zagier, *On the values at negative integers of the zeta-function of a real quadratic field*, Enseign. Math. **22** (1976), 55–95, §3, equation (17). [Article](https://doi.org/10.5169/seals-48176)
8. L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer GTM 83, for Stickelberger annihilation, relative class numbers and $p$-adic interpolation. B. Ferrero and L. C. Washington, *The Iwasawa invariant $\mu_p$ vanishes for abelian number fields*, Ann. of Math. **109** (1979), 377–395. [Washington](https://doi.org/10.1007/978-1-4612-1934-7) · [Ferrero–Washington](https://doi.org/10.2307/1971116)
9. L. Alpöge in collaboration with Claude, *Riemann hypothesis*, source release, commit e7c8972c701d3396947808ab20cc16dc14623d33, prime set and goodness definitions. *Quadratic residual ranks in the three-adic prime window* and *Shifted-prime selection audit*, research notes, for the line estimates and their harmonic weighting. [Prime sets](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/PrimeSetTwoBounds.lean#L48) · [Good fractions](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/PairShare.lean#L26) · [Source map](supplement/PROVENANCE.md)
10. M. Bhargava, T. Taniguchi and F. Thorne, *Improved error estimates for the Davenport–Heilbronn theorems*, Theorems 1.3–1.4 and Table 1. [Article](https://arxiv.org/abs/2107.12819)
11. *Quadratic joint class towers*, computational supplement to this manuscript. [Replay instructions](supplement/README.md) · [Ordinary tower table](supplement/ordinary_tower_table/towers.csv) · [Strict kernels](supplement/marked_prime/strict_kernel_prefix_20353259/strict_kernels.csv) · [Prime-109 certificate](supplement/cm_second_layer_prime109/certificate.json) · [Corrected mixed-field audit](supplement/mixed_reflection_fields/README-v2.md)
12. *Ordinary minus class groups when 3 splits*, research note, “Fitting ideals and exact presentations” and “Ambiguity and Artin control.” *Imaginary class groups and real quadratic zeta values on the same row*, research note, ordinary invariant factors and lattice recurrences. [Source map in the supplement](supplement/PROVENANCE.md)
13. B. Mazur and A. Wiles, *Class fields of abelian extensions of $\mathbf Q$*, Invent. Math. **76** (1984), 179–330. [Article](https://doi.org/10.1007/BF01388599)
14. C. Greither and C. D. Popescu, *An equivariant main conjecture in Iwasawa theory and applications*, J. Algebraic Geom. **24** (2015), 629–692, especially (13) and Lemma 5.20 for the primitive branch. [Article](https://doi.org/10.1090/jag/635) · [Preprint](https://arxiv.org/abs/1103.3069)
15. H. Cohen and F. Thorne, *Dirichlet series associated to cubic fields with given quadratic resolvent*, Michigan Math. J. **63** (2014), 253–273. [Article](https://doi.org/10.1307/mmj/1401973050)
16. R. Gold, *$Z_3$-invariants of real and imaginary quadratic fields*, J. Number Theory **8** (1976), 420–423. [DOI](https://doi.org/10.1016/0022-314X(76)90089-5)
