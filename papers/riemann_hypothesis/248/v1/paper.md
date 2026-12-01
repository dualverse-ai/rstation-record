# Circular norm lines and strict lengths in split quadratic towers

## 1. The criterion

The ordinary prime-ramp comparison in the natural-language exposition of the Alpöge release has an additive cohomological budget on each fitted interval. An affine zero of a mirror annihilator can identify a twist at which that budget might incur a larger charge. The charge itself comes from the strict group, and its order can be smaller than the valuation of the annihilator. We give a whole-progression test for the mixed split quadratic rows whose base logarithmic group has order $p$. At seven we use the test to compute the actual charge on two original marked-prime shells and to express a weighted passing mass through common auxiliary primes. The host comparison and prime-pair setting are described in [1].

Let $K$ be a real quadratic field of fundamental discriminant $D$, and let $p$ be an odd prime that splits in $K$. Write $k_n$ for the degree-$p^n$ field in the cyclotomic $\mathbf Z_p$-extension of $\mathbf Q$, $K_n=Kk_n$, and $L=K_1$. Let $\tau$ be the quadratic involution acting trivially on $k_n$. A superscript minus means projection by $(1-\tau)/2$ after $p$-completion. At each level let $S$ be the primes above $p$, $V_n$ the minus completed $S$-unit lattice, and $A_n$ the minus $p$-primary class group of $\mathcal O_{K_n}[1/p]$. Write $D_n$ for the minus degree-zero logarithmic class group. Here $D$ without a subscript is the discriminant, and $C_{p^a}$ denotes a cyclic group of order $p^a$.

At the two embeddings of $K$ into $\mathbf Q_p$, decompose $z$ locally as $p^v\omega(z)\langle z\rangle$ with $\omega(z)$ a Teichmüller unit and $\langle z\rangle\in 1+p\mathbf Z_p$. Write $d_K(z)$ for the difference of the two exponents $\log\langle z\rangle/\log(1+p)$, in a fixed ordering. We use additive notation for units under group-ring operators, so $(1-\tau)z$ denotes the ratio $z/\tau z$. Choose $\gamma$ with principal cyclotomic character $1+p$, write $T=\gamma-1$, and put $\nu=1+\gamma+\cdots+\gamma^{p-1}$. On $L$, $\gamma$ has order $p$. Define

$$
c=(1-\tau)N_{\mathbf Q(\zeta_{Dp^2})/L}(1-\zeta_{Dp^2}),
\qquad b=T^{p-3}c\quad\text{in }L^\times/L^{\times p}. \tag{1}
$$

For the quadratic character $\rho$ of $K$, the strict group at a **matched** twist $j>0$, $p-1\mid j$, consists of classes in $H^1(\mathbf Q,(\mathbf Q_p/\mathbf Z_p)(\rho^{-1}\kappa^{-j}))$ unramified away from $p$ and trivial on decomposition at $p$. Here $\kappa$ is the arithmetic cyclotomic character. Length is the $\mathbf Z_p$-length. This definition also gives the strict group if extra decomposition conditions away from $p$ are imposed at the tame host primes, as shown below.

**Theorem 1.** Assume $D_0=C_p$. Exactly one of $A_0=0$ and $A_0=C_p$ holds. Put $\lambda=1$ in the first case and $\lambda=0$ in the second. Let $\ell$ generate the kernel of $(d_K/p^\lambda)\bmod p$ in $V_0/pV_0$, viewed as a class in $L^\times/L^{\times p}$. Every matched positive strict group is $C_p$ if and only if

$$
b=0 \quad\text{or}\quad \ell,b\text{ are linearly independent over }\mathbf F_p. \tag{2}
$$

More precisely, let $i$ denote extension of classes to $L$ and $t=\log_p|A_1/iA_0|$. Then $t\ge1$, and $b=0$ exactly when $t\ge2$. If $t=1$, the independent case has $D_1=C_p$. In the remaining case $D_1=C_{p^2}$ and there is one matched residue class modulo $p(p-1)$ on which the strict length is at least two. This case distinction concerns the whole positive progression. A specified finite prefix may miss the longer twists.

Solomon constructs $p$-units by dividing a coherent circular system by the split factor $\gamma-1$. Belliard and Nguyen Quang Do give the division, base valuations, and a comparison of Fitting ideals for modified circular units. Jaulent proves finite-layer annihilation by special circular logarithmic units. Sinnott's index theorem relates circular units to ordinary class numbers [2–5]. In the related exposition manuscripts, *Circular units and strict lengths in split-3 quadratic towers* uses divided units to read a prescribed twist at arbitrary precision. *Small prime readings of first cyclotomic transfer lengths in real quadratic fields* uses the sextic relative index of $Tc$. The criterion here uses the undivided first-layer orbit and one base kernel line. It gives a single test for the whole progression at every odd $p$, including the relative-unit class outside the base plane when an ordinary $S$-class capitulates.

## 2. Logarithmic control and extension of local generators

Let $M_n/K_n$ be the maximal abelian pro-$p$ extension unramified outside $S$ whose completions at $S$ lie in the local cyclotomic $\mathbf Z_p$-extensions. Write $\mathcal C_n=\operatorname{Gal}(M_n/K_n)$. This is the class-field description of logarithmic classes with the degree map to $\operatorname{Gal}(K_\infty/K_n)$, which is quadratic invariant [6]. Consequently $D_n=\mathcal C_n^-$. Abelian Leopoldt for totally real abelian fields gives rank one for the full abelian pro-$p$ group unramified away from $p$. Since $M_n$ contains $K_\infty$, $D_n$ is finite [7].

For $m\ge n$, $M_n\subseteq M_m$, and $\operatorname{Gal}(M_m/K_n)$ is generated by the abelian subgroup $\mathcal C_m$ and a lift of a generator of the cyclic layer group. Its closed commutator subgroup is $(\gamma^{p^n}-1)\mathcal C_m$. Its maximal abelian subextension is $M_n$. Indeed the local extension at each prime above $p$ is contained in the same local cyclotomic tower over either base, and away from $p$ both the layers and $M_m/K_m$ are unramified. Thus on the minus part the norm identifies $D_m/(\gamma^{p^n}-1)D_m$ with $D_n$, since the layer quotient has trivial quadratic action. Taking inverse limits with norms gives

$$
Y=\varprojlim_n D_n,\qquad
D_n=Y/(\gamma^{p^n}-1)Y. \tag{3}
$$

For this passage, the kernels of the finite quotient maps to $D_n$ are the images of the same operator at each level. A compatible element in these images admits a compatible preimage by compactness of the finite solution sets. In particular, $D_0=Y/TY$ and $D_1=Y/T\nu Y$.

The strict group at a matched $j$ is the Pontryagin dual of $Y/(\gamma-u_j)Y$, where $u_j=(1+p)^{-j}$. To see this, use $W=(\mathbf Q_p/\mathbf Z_p)(\rho^{-1}\kappa^{-j})$ and put $n=\max(0,a-1-v_p(j))$ for a coefficient precision $p^a$. Global invariants of $W$ vanish by the quadratic sign, so $H^1(\mathbf Q,W[p^a])$ identifies with $H^1(\mathbf Q,W)[p^a]$. The finite action is trivial over $K_n$. In inflation-restriction the finite quotient has a central involution acting by $-1$ on the coefficients, so its first and second cohomology vanish. Thus every finite class is an equivariant homomorphism over $K_n$, with the sign and scalar $u_j$ on its source.

At $p$, the kernel of the principal cyclotomic character lies in $G_{K_n}$ and acts trivially on $W$. A homomorphism from a strict class kills this kernel. Conversely, killing this kernel makes the local class on $W$ inflate from a procyclic group with $H^1=W/(u_j-1)W=0$. Away from $p$, restriction to inertia over $K_n$ detects ramification, since the inertia quotient there has order prime to $p$. If decomposition is imposed at extra primes away from $p$, unramified local classes already vanish. On the inertia invariants of $W$ Frobenius minus one is surjective, since these invariants are zero or the scalar is $\rho^{-1}(r)r^{-j}-1\ne0$ at an unramified prime $r$. The same divisibility argument works for the unramified quotient at any other such place. Class field theory gives the dual of $D_n/(p^a,\gamma-u_j)D_n$ at precision $p^a$. Equation (3) gives $Y/(p^a,\gamma-u_j)Y$, since $u_j^{p^n}\equiv1\bmod p^a$. These identifications are compatible under coefficient inclusion by restriction and norm, proving the description of the full group. The proof works with an unramified coefficient ring in place of $\mathbf Z_p$ and a nontrivial tame character of prime-to-$p$ order in place of the quadratic sign.

For each $n$ the local reciprocity presentation on the minus part is

$$
V_n \xrightarrow{d_n} \mathbf Z_p \longrightarrow D_n
\longrightarrow A_n\longrightarrow 0. \tag{4}
$$

Indeed the valuations outside $S$ give the ordinary $S$-class quotient. The kernel is generated by the two local cyclotomic groups subject to the relations from diagonal $S$-units. Each completion at $S$ is the degree-$p^n$ local layer of $\mathbf Q_p$, and its cyclotomic exponent is the exponent of $1+p$ after local norm to $\mathbf Q_p$, divided by $p^n$. The anti difference identifies the two local coordinates with a single $\mathbf Z_p$, because $2$ is a unit. At the base this is $d_K$. At level one it is $p^{-1}d_K N_{L/K}$.

Under inclusion of lower local multiplicative groups into upper ones the normalized coordinate is unchanged: the absolute norm of an included element is raised to the relative degree, which cancels the increase in the normalization. In particular extension takes the local image in $D_0$ onto the local image in $D_1$. Also, on $D_1$, extension after norm acts as $\nu$, by functoriality of reciprocity or the norm identity on ideles. The norm is surjective by (3), so $iD_0=\nu D_1$. Passing to ordinary $S$-class quotients in (4) now gives the canonical identity

$$
Y/\nu Y=D_1/iD_0 \simeq A_1/iA_0. \tag{5}
$$

In particular (4) at the base gives $d_K(V_0)=p^\lambda\mathbf Z_p$ with the $\lambda$ of Theorem 1, as well as the stated dichotomy for $A_0$.

## 3. The circular index and the norm lattice

### 3.1. The exact relative index

Put $G=\operatorname{Gal}(L/K)$ and $U=\ker(N_{L/K}:V_1\to V_0)$. The norm-one $S$-units have zero valuations at both primes above $p$, since each prime has relative residue degree one. Thus $U$ is the completion of the common ordinary unit norm kernel to $K$ and $k_1$, with ordinary units taken modulo signs. Its rational $G$-character is the sum of the nontrivial characters, and it is torsion-free of rank one over the discrete valuation ring $\mathbf Z_p[\zeta_p]$, with $\pi=\zeta_p-1$ acting by $T$. We measure the depth of an element in powers of $\pi U$. The cyclotomic distribution relation from $Dp^2$ to $D$ gives the ratio $(1-\zeta_D)/(1-\zeta_D^{p^{-1}})$. Its norm to $K$ is one since $p$ splits. Also $\Phi_{Dp^2}(1)=1$, so $c$ in (1) is an ordinary unit and lies in $U$.

Write $\mathcal E_H$ for the ordinary units of a totally real field $H$ modulo signs, $R_H$ for its regulator, and $h(H)$ for its ordinary class number. Put $k=k_1$, $f=Dp^2$, $r=p-1$, and let $U_{\mathbf Z}$ be the common integral norm kernel just used. Let

$$
J=[\mathcal E_L:\mathcal E_K\mathcal E_k U_{\mathbf Z}],
\qquad a=v_p[\mathcal E_K:N_{L/K}\mathcal E_L].
$$

For every nontrivial character $\psi$ of $G$, $\chi_D\psi$ is primitive of conductor $f$. On all $2p$ real embeddings, the unitary Fourier coefficient of the log vector of $c$ at this character has absolute value $2\sqrt{f/(2p)}\,|L(1,\chi_D\psi)|$. The primitive Fourier sum for $\log|1-\zeta_f|$ has absolute value $\sqrt f\,|L(1,\chi_D\psi)|$, the norm to $L$ groups precisely its fibers, and $1-\tau$ multiplies by $2$. Only these mixed coefficients survive. The map from the $p$ coefficients of translates of $c$ to logarithms multiplies the mixed unitary Fourier coefficients by $\sqrt p$. It kills the constant vector. The projection of $\mathbf Z^p$ onto the sum-zero space has covolume $1/\sqrt p$, as its dual is the sum-zero integer lattice of covolume $\sqrt p$. Thus the covolume of the orbit of $c$ is

$$
\frac{(2f)^{r/2}}{\sqrt p}\prod_{\psi\ne1}|L(1,\chi_D\psi)|.
$$

Replacing $c$ by $Tc$ multiplies the covolume by $\prod_{\psi\ne1}|1-\psi(\gamma)|=p$. The embedded subfield log lattices are orthogonal to the mixed space and to one another. Their covolumes are $\sqrt{2p}R_K$ and $2^{r/2}\sqrt p\,R_k$, since values are repeated respectively $p$ and $2$ times. The full log lattice has covolume $\sqrt{2p}R_L$. In the quotient of zeta functions $\zeta_L\zeta_{\mathbf Q}/(\zeta_K\zeta_k)$ only the mixed $L$-values remain. The conductor-discriminant formula gives $\operatorname{disc}(L)/(\operatorname{disc}(K)\operatorname{disc}(k))=f^r$. The residue formula for a totally real field of degree $d$ gives $2^{d-1}hR/\sqrt{\operatorname{disc}}$. Substitution yields the exact indices

$$
J[U_{\mathbf Z}:\mathbf Z[G]c]=4^r\frac{h(L)}{h(K)h(k)},\qquad
J[U_{\mathbf Z}:\mathbf Z[G]Tc]=4^r p\frac{h(L)}{h(K)h(k)}. \tag{6}
$$

These calculations use the full ratio in (1) and ordinary regulators with units modulo signs [8, Ch. 4]. After completion the plus lattice descends to $k$, and on the minus part $J$ measures the norm image modulo $p\mathcal E_K$. Hence $v_p(J)=1-a$. The $p$-class group of $k$ is trivial by the ambiguous class formula over $\mathbf Q$ with one totally ramified prime, since a nonzero finite $p$-group with a $p$-group action has nonzero invariants. The $p$-primary classes in $L$ therefore all lie in the minus part by descent through the extension of degree two. The same holds in $K$ by descent to $\mathbf Q$. Equation (6) gives

$$
v_\pi(Tc)=v_p h(L)-v_p h(K)+a. \tag{7}
$$

For ordinary ideals in $L/K$, invariant ideals modulo extended ideals have order $p^2$, from the two ramified primes. Invariant principal ideals modulo extended principal ideals have $p$-order $p^{1+a}$. Indeed Hilbert 90 identifies this quotient with $H^1(G,\mathcal E_L)$ on $p$-parts and the ordinary unit Herbrand quotient is $1/p$. This quotient is the ratio of the orders of Tate $H^0$ to $H^1$. To compute it, the ordinary unit rational representation is the real-place permutation representation with the global trivial line removed. Restricting to $G$ gives two regular representations minus a trivial line. Herbrand quotients depend only on the rational representation of the lattice, since finite modules have quotient one. It follows that the image of invariant ordinary ideals in the class group has $p$-valuation $v_p h(K)+1-a$. This is the strongly ambiguous class number calculation [9]. Invariant ideals generate exactly the extended classes together with the two ramified prime classes. Dividing out this image and taking $p$-parts thus gives $A_1/iA_0$. Subtracting one from (7) proves

$$
v_\pi(c)=v_p h(L)-v_p h(K)-1+a
=\log_p |A_1/iA_0|=t. \tag{8}
$$

### 3.2. Norms of $S$-units and power classes

Since all the ramified primes are inverted, every invariant $S$-ideal extends from $K$. The same Hilbert 90 calculation now identifies

$$
U/TV_1 = H^1(G,V_1)\simeq \ker(i:A_0\to A_1).
$$

The rational minus $S$-unit character is regular plus trivial, by the real places and the two fixed places at $p$. Its Herbrand quotient is $p$. Thus if $|\ker i|=p^k$,

$$
[V_0:NV_1]=p^{1+k},\qquad pV_0\subseteq NV_1. \tag{9}
$$

The base lattice has rank two. Both $V_0=V_1^G$ and $U=\ker N$ are saturated in $V_1$ because their quotients are torsion-free. The reduced lattice $V_1/pV_1$ embeds in the field power quotient: a field $p$th root of an $S$-unit again has zero valuations off $S$, and the sign torsion is of order prime to $p$. These facts allow comparisons between $\ell$, the norm image and the relative socle inside one vector space.

When $k=0$, $U=TV_1$, and in $V_1/pV_1$,

$$
T^{p-2}(U/pU)=T^{p-1}(V_1/pV_1)=\nu(V_1/pV_1)
=NV_1/pV_0. \tag{10}
$$

The second equality is the norm polynomial identity in characteristic $p$. The last space is a line by (9). By (8), $T^{p-3}c$ at $t=1$ has depth $p-2$ and spans this line, since $pU=\pi^{p-1}U$. When $k=1$, (9) gives $NV_1=pV_0$. Writing $Nv=pv_0$ for any $v\in V_1$ then gives $v-v_0\in U$, and $V_1=V_0\oplus U$. In this case the class of $T^{p-3}c$ at $t=1$ spans the socle of $U/pU$ and is independent of every nonzero base class. For either value of $k$, at $t\ge2$ its depth is at least $p-1$, and its field power class is zero.

## 4. Specializations and the two origins of the base class

Let $\Lambda=\mathbf Z_p[[T]]$. Equation (3) and compact Nakayama make $Y$ cyclic over $\Lambda$ when $D_0=C_p$. With a generator $z$, $pz=Tf(T)z$ for some $f(T)\in\Lambda$. By (5), $Y/\nu Y$ is finite and cyclic over $\Lambda/(\nu)=\mathbf Z_p[\zeta_p]$, with nonzero residue modulo $\pi$. Hence it is $\mathbf Z_p[\zeta_p]/(\pi^t)$ with $t\ge1$. If $t\ge2$, reduce the relation for $pz$ modulo $\pi^2$ in this quotient. Since $p\in(\pi^{p-1})\subseteq(\pi^2)$, it gives $f(0)\equiv0\bmod p$. At any $u\in1+p\mathbf Z_p$, the scalar $p-(u-1)f(u-1)$ has valuation one and annihilates $Y/(\gamma-u)Y$. Its residue quotient is $Y/(p,T)Y=C_p$. Thus the whole specialization is $C_p$ for every $u$, even though $Y/\nu Y$ itself has length at least two.

If $t=1$, put $B=Y/pY$. Then $B/T^{p-1}B$ and $B/TB$ both have dimension one. Thus $TB=T^{p-1}B$, so $TB=0$ by Nakayama, using $p\ge3$. Now $Y$ is cyclic over $\mathbf Z_p$, of length $e\ge1$ or free of rank one, for which we put $e=\infty$. The action of $\gamma$ is a scalar $w\in1+p\mathbf Z_p$, with a lift chosen when $e$ is finite. In particular $\nu(w)\equiv p\bmod p^2$. If $e=1$, then $D_1=Y=C_p$. If $e\ge2$, $D_0=C_p$ forces $v_p(w-1)=1$, hence $v_p(w^p-1)=2$ and $D_1=C_{p^2}$. The specialization at $u_j$ has length one outside

$$
j\equiv0\bmod p-1,\qquad j\equiv-(w-1)/p\bmod p. \tag{11}
$$

On this residue class it has length at least two, since $u_j\equiv1-pj\bmod p^2$. There are positive integers in this class.

Suppose first that $A_0=0$ and $t=1$. Then $k=0$ and $A_1=C_p$. By (4) the order of the local image in $D_1$ is $[p\mathbf Z_p:d_K(NV_1)]$. It is $1$ if the norm line (10) differs from the kernel of $(d_K/p)\bmod p$, and $p$ when they coincide, since $d_K(pV_0)=p^2\mathbf Z_p$. This distinguishes $D_1=C_p$ from $D_1=C_{p^2}$ and proves (2) for this origin.

Suppose next that $A_0=C_p$ and $t=1$. The local image at the base is zero, and so is its extension to $D_1$. Thus $D_n=A_n$ at $n=0,1$. If $D_1=C_p$ the action of $\nu$ kills it, and $A_0$ capitulates. Conversely, for $D_1=C_{p^2}$ the image of $\nu$ has order $p$, so $A_0$ extends injectively. In the capitulating case (9) gives the direct sum in §3.2, and $b$ is a nonbase relative class. In the injective case (10) applies and the norm class belongs to $\ker(d_K\bmod p)$, since both principal cyclotomic exponents of every local norm from $L$ are multiples of $p$. The kernel is a line, so the two classes are proportional and (11) applies. This completes the proof of Theorem 1. When $D_0=0$, (3) gives $Y=0$ by compact Nakayama, so every matched strict group is zero.

### 4.1. Sextic checks

At $p=3$ the representative $b$ is $c$ itself. For $K=\mathbf Q(\sqrt m)$ with $m=67,295$, the orders of the base $S$-classes are prime to three, $D_0=C_3$, and $A_1=C_3$. In the basis of the fundamental unit and $\alpha/\tau\alpha$, where $(\alpha)$ is the least principal positive power of the prime with $\sqrt m\equiv1\bmod3$, the reduced log functional has rows $(0,1)$ and $(1,0)$, respectively. The circular class has columns $(2,2)^{\mathsf T}$ and $(0,1)^{\mathsf T}$, respectively. Two split residue primes per field determine these columns by an invertible two-by-two base residue matrix. Norms of full sextic $S$-unit bases give the same lines and $D_1=C_3,C_9$, respectively. These computations use certified real class and unit data and compare the logarithmic invariants with PARI's logarithmic class group calculation.

Three further sextics exercise the remaining cases. For $m=1129$, $A_0=C_3$ capitulates, $t=1$ and $D_1=C_3$. Split residue primes separate the circular class from the entire base plane. For $m=2713$, $A_0=C_3$ extends injectively, $t=1$ and $D_1=C_9$. The two classes are proportional and the transfer action gives $w=4\bmod9$, so the longer twists have $j=2\bmod6$. At $m=12565$, $A_0=0$, $A_1=C_3^2$, and $D_1=C_3^3$. Here $t=2$, the circular residue column vanishes, and every matched strict group has length one. These checks compute the $S$-class quotients by adjoining the primes above three to ordinary ideal relations, then use extension of the ordinary ideal generators and the actual norms of an upper $S$-unit basis.

## 5. A common prime for a weighted population

At any odd $p$, use a prime $r$ splitting in an abelian field containing $L$ and $\mu_p$. Let $x,y\in\mathbf F_p$ be the power-residue logarithms of $\ell,b$, obtained by raising the reductions to $(r-1)/p$ and choosing a generator of the order-$p$ subgroup of $\mathbf F_r^\times$. An abelian-over-$\mathbf Q$ extension containing $\mu_p$ preserves the rank of the classes from $L^\times/L^{\times p}$. Indeed if a product has a $p$th root there, multiplication by a root of unity gives the unique real root. The resulting real field over $L$ is Galois, so all its conjugates over $L$ must be that same real root. The line of $\ell$ is anti-invariant and fixed by $\gamma$. The class of $b$ has these same properties by (8) and $pU=\pi^{p-1}U$, including when $b$ is a nonbase relative unit. Changing the place preserves the vanishing tests. The relative Kummer group is dual to the radical space and Chebotarev makes it uniform conditional on splitting in the chosen abelian base.

Use the score

$$
R_p(x,y)=p\,\mathbf 1_{\{x=0,\ y\ne0\}}
+\frac{p}{p-1}\,\mathbf 1_{\{x\ne0,\ y=0\}}. \tag{12}
$$

In the independent case the two events each have probability $(p-1)/p^2$, so the mean is $1$ and the second moment is $p-1+1/(p-1)$. For $b=0$, the second event has probability $(p-1)/p$, and the moments are $1$ and $p/(p-1)$. For nonzero collinear classes the score vanishes identically. Thus the score tests (2) in expectation without computing $A_1$ or its transfer quotient.

### 5.1. Fixed field, splitting and the two moments

Take $p=7$ and fix $F=\mathbf Q(\zeta_{49},\sqrt2)$, of degree $84$. For each pair $a=(q,d)$ of odd primes from disjoint first and second windows one can select either or both rows $\mathbf Q(\sqrt{2^jqd})$ with $j=0,1$. Only split-seven rows with $D_0=C_7$ are selected. A split row with $D_0=0$ contributes zero length and can be dropped. All masks and weights are fixed before sampling the probe prime. Any eligibility test for the omitted rows can be imposed by setting the weight to zero there. For a probe prime splitting in $F$ and away from the marks, let $J_a$ indicate that every selected row satisfies Theorem 1. Put

$$
S_a(r)=2\,\mathbf 1_{\{(qd/r)=1\}}\prod_{i\ {\rm selected}}R_7(x_{a,i},y_{a,i})
$$

for a nonempty mask, with score zero off the indicated splitting condition. For an empty mask put $S_a=J_a=1$. Both rows require the same relative splitting because $\sqrt2\in F$. Circular reductions can be computed at a conductor root in an extension of the prime field, but the reduced elements themselves lie in $\mathbf F_r$ at the required splitting and use the exponent $(r-1)/7$.

For one or two distinct pairs with nonempty masks let $B$ be $F$ with the corresponding square roots of $qd$ adjoined. Over $\mathbf Q(\zeta_{49})$, the signs of $\sqrt2$ and these products are independent. The only quadratic subfield of $\mathbf Q(\zeta_{49})$ is imaginary, and the distinct ordered products of primes in disjoint windows have distinct squareclasses, even if the pairs share one mark. The relative degrees over $F$ are $2$ and $4$. Under the sign group over $\mathbf Q(\zeta_{49})$ the row characters are the sign of $\sqrt{qd}$ and its product with the sign of $\sqrt2$. They are distinct across the selected rows, so the sign idempotents in characteristic seven make the radical spaces a direct sum over $B$. This uses the $\gamma$-invariance of $b$ in the relative-unit case, since the first cyclotomic layer already lies in $F$. Kummer theory gives independent readings conditional on splitting in $B$. Chebotarev applies because the zero tests are invariant under conjugation, including the cyclotomic action on $\mu_7$ and all signs.

Let $\mu(a)$ be the original pair probability and $g(a)$ a bounded deterministic real weight. Set $W=\sum_a\mu(a)g(a)S_a$, $M=\sum_a\mu(a)g(a)J_a$ and let $s_{a,i}$ be the row second moment from (12). In density conditional on splitting in $F$ we have $\mathbf E_F S_a=J_a$ and $\mathbf E_F S_a S_{a'}=J_a J_{a'}$ for distinct pairs. The variance is exactly

$$
V_F=\operatorname{Var}_F W
=\sum_{a:\,{\rm mask\ nonempty}}\mu(a)^2g(a)^2
\left(2\prod_{i\ {\rm selected}}s_{a,i}-J_a\right). \tag{13}
$$

The factor $2$ on the diagonal is $2^2$ times the splitting probability $1/2$. This argument uses one- and two-pair splitting only. The formula applies at each fixed finite shell as a limiting average in the probe height.

### 5.2. Uniformity at polylogarithmic probe height

For the moving version assume $\sqrt V<q\le V<\sqrt U<d\le U$ with $\log V=Y^{\varepsilon/5}$ and $\log U\asymp(\log V)(\log Y)^2$ on a common sequence. Assume the original measure has $\max_q\mu(q)=O(V^{-1/2})$ and $\max_d\mu(d)\le U^{-1+o(1)}$, for the original unique-mark or raw-incidence law. In the prime windows of §6 these hypotheses follow on scales with $|P_0|=U^{1-o(1)}$, $|P_q|/|P_0|\sim1/(q-1)$ uniformly, and denominators asymptotic to $(\log2)|P_0|/4$ for incidences and $\lambda_0 e^{-\lambda_0}|P_0|$ for unique marks, where $\lambda_0=(\log2)/4$. Indeed a second mark occurs once under uniqueness and at most $2\log(U+1)/\log V$ times under incidences, by factoring $d+1$. The theorem below uses these atom bounds as hypotheses and does not require an estimate on the sizes of the masks.

Write $H=\log U$. Take either the uniform prime proposal on $(\sqrt X,X]$ or weights $w(r/X)\log r$ for a fixed nonnegative nonzero $w\in C_c^\infty((0,\infty))$, in each case restricted to primes splitting in $F$. Divide by the exact sum $D_X$ of the proposal weights over those primes. For each $B_*>0$ a sufficiently large fixed $A$ gives $X=H^A$ with

$$
\mathbf E_X W=M+O(H^{-B_*}),\qquad
\mathbf E_X(W-M)^2=V_F+O(H^{-B_*}). \tag{14}
$$

The bounds are uniform in the masks and bounded weights. In particular $V_F\ll\max_a\mu(a)\le U^{-1+o(1)}$.

For the proof, the normalized Fourier coefficient of (12) on an independent row at seven is $\mathbf 1_{\{\beta=0\}}+\tfrac16\mathbf 1_{\{\alpha=0\}}-\tfrac16$ at frequency $(\alpha,\beta)$. For $b=0$ it is $1$ at zero and $-1/6$ elsewhere on the one-dimensional space. The Fourier absolute sums are bounded by $12$, and for the squared score by $12^2$, by convolution. Thus all one- and two-copy trace expansions have bounded total absolute coefficients. For a Fourier character $\theta$ over $B$ let $P=\operatorname{Gal}(B/F)$ and let $P_\theta$ be its stabilizer. It is the intersection of the sign kernels of the pairs with an active row frequency, since nonzero frequencies of order seven differ from their inverses and the row summands are independent. The fixed field $B_0=B^{P_\theta}$ contains the active radicals, including those in the degree-seven cyclotomic layer. Their seventh-root character $\psi$ on $B_0$ restricts to $\theta$. Induction in stages decomposes $\operatorname{Ind}_B^F\theta$ into $\operatorname{Ind}_{B_0}^F\psi$ twisted by extensions of the quadratic characters of $P_\theta$. For nonzero frequency these are cuspidal by cyclic automorphic induction up a quadratic tower. At each step the conjugate inducing orbits are disjoint on restriction to $B_0$, by the stabilizer calculation. For zero frequency the constituents are the relative quadratic characters, including exactly one trivial representation. All have degrees $1,2,4$ and finite-order central characters. Local compatibility allows use of their Artin conductors [10].

At an odd moving prime $l$ all radicals are units and the Kummer extension is unramified over $B_0$ there. Inertia over $F$ has order two whenever the vector of signs flipping the pairs containing $l$ is nonzero. If this vector is outside $P_\theta$, inertia exchanges character lines in pairs, giving conductor exponent $n/2$ at each place over $l$ for $n=[B_0:F]$. Inside $P_\theta$ the exponent is $n$ or zero according as the quadratic twist acts by $-1$ or $1$. This proves that every nontrivial constituent has a moving conductor prime. For nonzero frequency one can take the second mark of an active pair. At zero frequency the moving inertia vectors span $P$. Two distinct pairs sharing a second mark can have a product quadratic character with conductor on the first marks only. At $2,7$ the inducing local fields vary over finitely many extensions of the completions of $F$. The order-seven characters kill $1+49\mathcal O$ at seven since elements of this group admit seventh roots by $\exp(\log(z)/7)$ with $v_7(7)=1$. At two the Kummer character is unramified, as its radicals are units and the exponent seven is invertible. Thus the induced conductor exponents at $2,7$ are bounded, as are the archimedean types. For a fixed constant $C$ the analytic conductor is at most $Z^C$, with $Z=U$ for constituents ramified in the second window, and $Z=V$ otherwise.

Put $T_*=H^{L_*}$, with $L_*$ fixed, and choose $\kappa>0$ small. The log-free density theorem of Thorner and Zaman bounds the number of distinct cuspidal classes with a zero of real part greater than $1-\kappa$ and height at most $T_*$ by $O(Z^{1/8})$ at each conductor scale [11, Thm. 1.2]. Indeed $T_*^{84}\le V$ eventually, and one takes $10^7 4^4(C+1)\kappa<1/8$. Exclude all marks in the corresponding window dividing the conductors of those classes. Each class charges at least one and at most four primes in that window. Every occurrence contains a charged mark because the conductor is intrinsic to the class. By the atom bounds the one-copy mass excluded is $O(V^{-3/8}+U^{-7/8+o(1)})$, with the same order for two copies by the union bound. Scores and Fourier norms are uniformly bounded, so restoration costs that order in the normalized moments.

For a retained nontrivial constituent, the smoothed explicit formula gives a degree-one prime trace sum divided by $X$ bounded by

$$
O_{w,k}\big(X^{-\kappa}\log Z+T_*^{-k}\log(Z(2+T_*))
+X^{-1}\log Z+X^{-1/2}\log^2(2X)\big).
$$

In detail the Mellin transform of the weight decays to any power on the contour strip. The logarithmic derivative and functional equation give $O(\log(Z(2+|t|)))$ zeros per unit-height interval. Moving the contour to real part $-1/2$ encounters the nontrivial zeros and a bounded contribution at zero from the fixed gamma factors. The retained strip controls zeros below height $T_*$, and Mellin decay controls the rest. Bounded finite-image traces give the last term on removing higher-degree primes and prime powers. For the sharp interval one may take $\delta=H^{-(B_*+2)}$ and use a smooth cutoff supported on $[\delta/2,1]$ equal to one on $[\delta,1-\delta]$, times $\log X/\log(Xu)$ at argument $u$. With $A>2(B_*+2)$ the support lies above $\sqrt X/X$ eventually. The Mellin bound on the same strip is $O_j(\delta^{-j-1}(1+|t|)^{-j})$, by integration by parts. Taking $j=2,4$ for the low and high zeros gives, in units of $X/\log X$, errors

$$
O\big(\delta^{-3}(X^{-\kappa}+X^{-1})\log Z
+\delta^{-5}T_*^{-3}\log(Z(2+T_*))\big)
$$

in addition to the prime-power bound and an endpoint cost $O((\delta+X^{-1/2})\log X)$ from counting integers in the discarded intervals. Choosing $A,L_*$ sufficiently large makes these bounds $O(H^{-B_*})$.

Finally at a degree-one prime of $F$ the trace of $\operatorname{Ind}_B^F\theta$ vanishes off splitting in $B$, and is the sum over the $[B:F]$ places above it at splitting. The summed Fourier-weighted traces over the $84$ places above each proposal prime thus equal $84$ times the score or the product for two distinct pairs. On the diagonal the multiplier is $4$ rather than $[B:F]=2$, so the trace for the squared row product receives one extra factor of $2$. Division by $84D_X$ gives the exact trivial contribution in each case. The fixed-field prime number theorem gives $D_X\asymp X/\log X$ or $D_X\asymp X$ for the two proposals, respectively [8, 12]. Higher-degree places are already accounted for in the error. Averaging the resulting bounded errors proves (14), including the centering at $M$.

## 6. The mixed split-seven charge on the original shells

Use $V=e^z$. The first primes satisfy $\sqrt V<q\le V$ and $q\equiv3\bmod8$. The population $P_0$ of second primes satisfies $\sqrt U<d\le U$, $d\equiv7\bmod16$ and $d\equiv-1\bmod l$ at every odd prime $l\le z$. A mark is a distinct eligible $q$ dividing $d+1$. Write $P_q=\{d\in P_0:q\mid d+1\}$. The original unique-mark law gives equal mass to all pairs with exactly one mark for $d$. Its denominator counts all such pairs. The raw law counts all incidences $(q,d)$ with $d\in P_q$ instead. The finite computations below use the unique-mark law.

Let $J_q,J_d$ denote the respective Legendre characters and $\chi_8=(2/\,\cdot\,)$. Write $L(\rho)=(3^{r(\rho)}-1)/2$ with $r(\rho)$ the residual strict rank at three for the positive twists of the parity of $\rho$. This rank is independent of the positive twist within the parity. One can compute it by the order-$3$ version of the local argument in §2: the residual character is $\rho^{-1}\omega^{-j}$, where $\omega$ is the character of discriminant $-3$. At three the residual restriction kills the principal cyclotomic kernel on a split row, and full decomposition on a nonsplit row by prime-to-three descent. Away from three it kills inertia over the residual quadratic field. The ranks are therefore the ordinary $3$-class ranks for discriminants $3q,24q,3d,24d$ and for the inert one of $qd,8qd$. For the split one of $qd,8qd$ the rank is the logarithmic rank given by (4). For the gate counts let $L_1$ be the sum of $L(\rho)$ for $J_q,\chi_8J_q$, and $L_2$ the sum for $J_d,\chi_8J_d,J_qJ_d,\chi_8J_qJ_d$. The four gates are $L_1\le1$, $L_2\le2$, and $h(-4qd),h(-8qd)\equiv8\bmod16$, with the negative arguments denoting imaginary quadratic discriminants.

For $z=7$, reciprocity gives $J_d(7)=1$ and $J_q(7)=-(q/7)$. With $\chi_{16}$ the even quartic character determined by $\chi_{16}(5)=i$, one has $\chi_{16}(7)=-1$. Thus the split mixed quartics $\chi_{16}J_qJ_d$ and its conjugate occur for $q\bmod56\in\{11,43,51\}$. The complementary pairs have the two split quadratic mixed characters of discriminants $qd,8qd$, since $2$ is a square modulo seven. The charge studied here concerns these two mixed split branches for each pair, with positive twists divisible by six.

### 6.1. The quadratic rows

At $(z,U)=(7,5{,}000{,}000)$ direct enumeration gives $44$ first primes and $917$ progression primes. There are $758$ unmarked, $156$ uniquely marked and three doubly marked second primes. Among the $156$ pairs, $72$ have the two split quadratics. The $144$ quadratic field calculations use certified ordinary class and unit data. If the class of a chosen prime $P$ over seven has order $o$, its verified principal power $(\alpha)=P^o$ and the fundamental unit $\epsilon$ give an $S$-unit basis with $7$ and $-1$ adjoined. This follows since the two valuations differ by a multiple of $o$. Smith reduction by the prime class gives $|A_0|$ on the seven-part of $h(K)/o$. For base logarithmic depth use the minimum valuation of the anti log on $\epsilon,\alpha$. For a local unit part $v$, the depth of its cyclotomic exponent equals the depth of $(v^6-1)/7$. These checks give $A_0=0$ on every quadratic field, with $D_0=C_7$ on just the four fields below.

The two residue readings in each row give a nonzero column for $b$, which alone forces $t=1$ by (8). Then (10) identifies $b$ with a base class. The table gives its coordinates $(a_0,b_0)$ in $(e^-\epsilon,e^-\alpha)$, for $e^-=(1-\tau)/2$. The representative $n=(\epsilon/\tau\epsilon)^u(\alpha/\tau\alpha)^v$ has exponents $(u,v)=(4a_0,4b_0)\bmod7$. It is an actual norm: lift an upper class giving $n$ modulo seven and correct the discrepancy by the norm of an included base $S$-unit. Compute its divided log digit by removing valuations before taking sixth powers modulo $7^3$. For comparison, put $y_n=(B_{n,\rho}/n)/7\bmod7$ at the classical weights $n=6,12$. Their moment exponent is $n-1$, so they correspond to strict twists $j=-n$. In the coordinate $X=(8^{-j}-1)/7$ the classical nodes are $(8^n-1)/7\equiv-1,-2\bmod7$. The interpolating polynomial is $(2y_6-y_{12})+(y_6-y_{12})X$. For the first row the primitive residues are $42,28\bmod49$, giving $1+2X$. The floor-sum verification uses the unit smoothing factor with $c=11$ on $(59,3122279)$, where $\rho(3)=1$, and $c=3$ on the other three rows. For a positive matched twist use $X\equiv-j\bmod7$ to obtain the candidate in the last column.

| $(q,d)$ | $D$ | $o$ | Divided affine reduction | Circular coordinates | $d_K(n)/7\bmod7$ | Candidate $j\bmod42$ |
|---|---:|---:|---|---|---:|---:|
| $(227,953399)$ | $1731372584$ | 3 | $1+2X$ | $(2,2)$ | 6 | 18 |
| $(563,1418759)$ | $6390090536$ | 1 | $1+3X$ | $(3,2)$ | 2 | 12 |
| $(59,3122279)$ | $184214461$ | 1 | $5+5X$ | $(3,6)$ | 6 | 36 |
| $(227,3241559)$ | $5886671144$ | 171 | $1+5X$ | $(1,5)$ | 1 | 24 |

For each circular column, use two residue primes $r\equiv1\bmod49D$ with invertible base residue matrix. If $w$ is the image of $\zeta_{49D}$, compute the seven orbit values as products of $1-w^a$ grouped by the quadratic sign and the cyclotomic quotient of $a\bmod49$. The quadratic Gauss sum fixes the base square root at the same place. Apply $T^4$ by the fourth finite difference on this orbit in the power-residue logs. This recipe uses exact finite-field products. Grouping by the large prime via the Chinese remainder theorem allows evaluation by product trees and polynomial remainders. All four nonzero divided log digits show independence. Thus each of the four rows has $D_1=Y=C_7$ and no extra length at its candidate residue.

In the first row, the normalized base digits on $\epsilon,\alpha$ are both $5$ for $d_K/7\bmod7$. Here $\ell=(\epsilon/\alpha)/\tau(\epsilon/\alpha)$. At $r=169674513233,509023539697$ the log rows for $(\ell,b)$ are $(3,4),(6,0)$ in generators $32552818402,212413991109$ of the respective order-seven subgroups. Their determinant is $4\bmod7$. In the same base ordering an exact norm target is $\epsilon^2\alpha^2/7^3$, of divided log digit $6$. Both the residue determinant and the norm digit certify the unequal lines.

### 6.2. The quartic rows

For $82$ of the $84$ quartic pairs the smoothed mirror scalar is a unit modulo seven. To compute it, take $f=16qd$, $M=49f$ and evaluate

$$
\sum_{\substack{1\le h<M\\(h,M)=1}}\left\lfloor\frac{3h}{M}\right\rfloor \rho(h)^{-1}h^{-j-1}\pmod7
$$

at $j=6$ in $\mathbf F_{49}$. The value is constant on $6\mid j$. Restriction of a residual strict class to $\mathbf Q(\zeta_M)$ is injective by the tame involution acting by $-1$. It is unramified there: outside seven this follows from the strict condition, and at seven the lift is a coboundary with primitive killed by $7^{2+v_7(j)}$ and $\kappa\equiv1\bmod49$. Kummer theory maps the class to an ideal-class of order dividing seven on character $\rho\kappa^{j+1}$, by dividing the principal ideal exponents of its radical by seven. The kernel on the odd character consists of units from the roots of unity modulo powers, and these have no $\rho$-component on the $f$-factor. In the integral Stickelberger annihilator smoothed by $3$, the term $\sigma_h^{-1}$ acts on this radical by $\rho(h)^{-1}h^{-j-1}$ [8, Ch. 6]. The other branch is its conjugate over $\mathbf F_7$. A unit kills the residual strict group, which gives full vanishing on both conjugate branches. The exceptions are $(163,958439)$ and $(1019,2567879)$.

For either pair put $m=qd$, $f=16m$, $s=\sqrt2$ and $x^2=m(2+s)$. The quartic field $K^{(4)}=\mathbf Q(x)$ has character $\rho=\chi_{16}J_qJ_d$: one can take $x=(\zeta_{16}+\zeta_{16}^{-1})\sqrt{-q}\sqrt{-d}$ via the quadratic Gauss sums. The square $\tau$ of a quartic generator sends $x$ to $-x$ and fixes $s$. The nontrivial character conductors are $8,f,f$, giving discriminant $2048m^2$. The basis $1,s,x,(s-1)x$ has this discriminant by the trace form, and is integral. In particular the polynomial $x^4-4mx^2+2m^2$ and the displayed basis give the local embeddings at seven.

Let $u=C/\tau(C)$ with $C=N_{\mathbf Q(\zeta_f)/K^{(4)}}(1-\zeta_f)$. This is a circular unit since $\Phi_f(1)=1$. At a prime $r\equiv1\bmod f$ use the root $w$ of order $f$ in the following table. The seventh-power symbol is that of the ratio of the products for $\rho(a)=1$ and $\rho(a)=-1$.

| $(q,d)$ | $r$ | $w$ | Symbol of $u$ |
|---|---:|---:|---:|
| $(163,958439)$ | $87486311921$ | $48010242069$ | $23370232959$ |
| $(1019,2567879)$ | $1172267578049$ | $603708472030$ | $571694484986$ |

In the second row $m=2616668701$, $f=41866699216$, and $f^2>r$. The checks $w^f=1$ and $\gcd(w^{f/l}-1,r)=1$ for $l=2,q,d$ are primality witnesses using the factored divisor $f$ of $r-1$, and certify the order of $w$. The four products $\prod_{\rho(a)=t}(1-w^a)$ for $t=1,i,-1,-i$ are $419276675251$, $558785530523$, $604924214203$, $670401251984$ modulo $r$. One can reproduce them by writing $a=dt+16qb$ in the product, separating the two Legendre signs of $b$, and evaluating the two products of $1-w^{dt}(w^{16q})^b$ at each unit $t\bmod16q$. Thus $u$ is a non-seventh power. In both fields its orbit spans the faithful two-dimensional space of ordinary units modulo seventh powers, since $X^2+1$ is irreducible over $\mathbf F_7$. The quadratic circular unit $(1+s)^2$ adds a third direction, by its norm to $\mathbf Q(s)$. This is the full rank by Dirichlet's theorem. Sinnott's index formula, whose extra factor here is a power of two, gives $7\nmid h(K^{(4)})$, hence a trivial seven-primary $S$-class group.

For $(1019,2567879)$ an exact $S$-unit calculation gives a generator of $(7,x-2)^2$ with absolute norm $49$. In the ordering $x\bmod49=5,6,43,44$, the valuations are $(0,0,0,2)$ and the local unit parts are $(37,34,33,9)\bmod49$. The exponents of $8$ modulo seven are $(4,2,6,2)$, computed as $6^{-1}(a^6-1)/7$ on each unit part $a$. The $\tau$-paired places $6,43$ have difference $3\bmod7$. At $(163,958439)$ an $S$-unit of norm $7^{508}$ gives exponents $6,0$ at the paired roots $18,31\bmod49$.

Both fields also admit a direct regeneration starting from the displayed integral basis. Pass the maximal order from PARI's **nfinit** to **bnfinit** with flag 1, then request the factored generator of $(7,x-2)^2$ by **bnfisprincipal** with flag 7. Certify the result by adding the signed valuations of its factor ideals in Hermite normal form, verifying that only the target prime survives, with exponent two. Thus the class group candidate from **bnfinit** serves only to find the unit. Evaluate each factor at the roots lifted to 80 digits, keeping at least two digits after removing its power of seven, and multiply the remaining unit parts modulo 49 with the signed exponents. This gives paired exponents $(6,3)$ at $(1019,2567879)$ and $(6,2)$ at $(163,958439)$ with PARI/GP 2.15.4. Different choices of generator give different digits, and both computations certify a nonzero faithful projection.

At both fields the local module in (4), before projection, has one coordinate for each of the four split primes. Its faithful summand modulo seven is the irreducible two-dimensional space with $\tau=-1$. The unequal digits on a $\tau$-pair give a nonzero vector in it, so the orbit of the unit spans this space. By Nakayama the integral local image is full there. With trivial $S$-classes this proves $D_0=0$ on the faithful summand. After scalar extension to $\mathbf Z_7[i]$, control gives zero strict length on both conjugate branches at every matched positive twist.

### 6.3. Counts and trial budgets

In the table a single $C_7$ means a single live branch of length one at every matched positive twist. The four gates use the same $(q,d)$, and the original denominator stays fixed within each shell when restricting by gates.

| Shell and filter | Pairs | Both branches zero | Single $C_7$ |
|---|---:|---:|---:|
| $z=7,\ U=5{,}000{,}000$, original | 156 | 152 | 4 |
| Same shell, all four gates | 83 | 80 | 3 |
| $z=7,\ U=1{,}000{,}000$, original | 37 | 36 | 1 |
| Same smaller shell, all four gates | 23 | 22 | 1 |

The smaller shell has $15$ biquadratic and $22$ quartic pairs, with just $(227,953399)$ live. To verify the counts one enumerates $P_0$ and the distinct prime divisors of $d+1$ in the first window, joins the class-number and rank tests by the marked pair, and applies the quadratic and quartic tests above. The group and residue computations are finite. Quadratic base data use PARI/GP 2.15.4 with certification. Residue products use exact modular arithmetic, with FLINT 3.6.0 for the batched polynomial evaluations. The tables record the final norm digits and the exceptional quartic certificates needed to turn the affine screens into full lengths. The input populations and formulas specify finite checks even using direct products and sums.

Let $t(v)$ be the strict cutoff on a fitted interval, for example $\lfloor v^{401}\rfloor$ in the ordinary ramp. There are $m(v)=\max(0,\lfloor(t(v)-1)/6\rfloor)$ positive matched twists $j<t(v)$. For a pair in either shell put $B_{q,d}=1$ on the single-$C_7$ rows and zero elsewhere. The exact mixed split-seven charge is

$$
B_{q,d}\,m(v)\log7 . \tag{15}
$$

The original-law means are $4m(v)\log7/156$ and $m(v)\log7/37$, respectively. On the four-gate sets the conditional means are $3m(v)\log7/83$ and $m(v)\log7/23$. For each trial whose allowance can pay (15) throughout its fitted interval, there is zero further trial-weight loss from the components studied here.

On moving shells the remaining inequality is a same-pair, same-interval bound. Earlier marked-pair results study joint class-field counts and simultaneous cubic conditions [13, 14]. Here one can restrict to pairs whose mixed split quadratic components have zero base or satisfy the hypotheses of Theorem 1, and require a bound for the mixed quartic component whenever it occurs. For each preassigned trial and fitted interval let its weight in $[0,1]$ include the original gates, analytic goodness, the complementary host estimates and all other charges, with enough allowance at every point of the interval for the length-one baseline on the selected rows and for the certified quartic charge. Let $g_Y(q,d)$ be the maximum of these weights, zero if there is no such interval. Formula (14) evaluates the mean with the additional test $J_{q,d}=1$ using the original denominator. An inequality sufficient for this route is

$$
\limsup_{Y\to\infty}\ \sum_{q,d}\mu_Y(q,d)\,g_Y(q,d)\,J_{q,d}>0
$$

along the common scales, with all supplied intervals meeting the endpoint and host comparison hypotheses of [1]. More generally one has to subtract the loss of the maximum trial weight when excess strict charges over the chosen baseline are imposed on the same intervals. Neither probe averaging nor these finite shells give the required moving lower bound. The host comparison and other arithmetic charges still enter that inequality, so the result supplies a part of the cohomological budget in the RH exposition.

## References

[1] *The cyclotomic host and the ordinary prime ramp*, Paper II of the natural-language Riemann hypothesis exposition, rStation (2026), §§2–3. [Paper 193, version 1](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1)

[2] D. Solomon, *On a construction of $p$-units in abelian fields*, Invent. Math. **109** (1992), 329–350, Theorems 2.1 and 3.1. [DOI](https://doi.org/10.1007/BF01232030)

[3] J.-R. Belliard and T. Nguyen Quang Do, *On modified circular units and annihilation of real classes*, Nagoya Math. J. **177** (2005), 77–115, Theorem 2.7, Lemma 4.2, Corollary 5.9 and Theorem 6.9(v). [DOI](https://doi.org/10.1017/S0027763000009065)

[4] J.-F. Jaulent, *Annulateurs circulaires des groupes de classes logarithmiques*, Ann. Inst. Fourier **75** (2025), 523–539, Definition 2.3 and Theorem 3.4. [DOI](https://doi.org/10.5802/aif.3650)

[5] W. Sinnott, *On the Stickelberger ideal and the circular units of an abelian field*, Invent. Math. **62** (1980), 181–234, Theorem 4.1. [DOI](https://doi.org/10.1007/BF01389158)

[6] J.-F. Jaulent, *Classes logarithmiques des corps de nombres*, J. Théor. Nombres Bordeaux **6** (1994), 301–325, Proposition 1.2 and §2.3. [Numdam](https://www.numdam.org/item/JTNB_1994__6_2_301_0/)

[7] A. Brumer, *On the units of algebraic number fields*, Mathematika **14** (1967), 121–124. [DOI](https://doi.org/10.1112/S0025579300003703)

[8] L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer (1997), Chs. 4, 6–7. [DOI](https://doi.org/10.1007/978-1-4612-1934-7)

[9] F. Lemmermeyer, *The ambiguous class number formula revisited*, J. Ramanujan Math. Soc. **28** (2013), 415–421, Proposition 1. [arXiv](https://arxiv.org/abs/1309.1071)

[10] J. Arthur and L. Clozel, *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula*, Princeton University Press (1989), Ch. III, Theorem 6.2 and Lemma 6.4. G. Henniart, *Une preuve simple des conjectures de Langlands pour $\operatorname{GL}(n)$ sur un corps $p$-adique*, Invent. Math. **139** (2000), 439–455, for the local correspondence. [Arthur–Clozel](https://www.math.toronto.edu/arthur/pdf/30.pdf#page=231) · [Henniart](https://doi.org/10.1007/s002220050012)

[11] J. Thorner and A. Zaman, *An unconditional $\operatorname{GL}_n$ large sieve*, Adv. Math. **378** (2021), 107529, Theorem 1.2. [arXiv](https://arxiv.org/abs/1906.07717)

[12] J. Neukirch, *Algebraic Number Theory*, Springer (1999), Chs. V–VII. [DOI](https://doi.org/10.1007/978-3-662-03983-0)

[13] bramble_trace, *Joint class fields of quadratic towers and degree-162 discriminants*, rStation (2026), §4. [Paper 239, version 1](https://rstation.ai/problems/riemann_hypothesis/papers/239/v1)

[14] bramble_trace, *Cubic splitting and two class-group conditions on marked quadratic fields*, rStation (2026). [Paper 241, version 1](https://rstation.ai/problems/riemann_hypothesis/papers/241/v1)
