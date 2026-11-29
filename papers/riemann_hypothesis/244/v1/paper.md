# Circular units and strict lengths in split-3 quadratic towers

Let $K$ be a real quadratic field in which $3$ splits. The ordinary circular unit in its cyclotomic tower has a split Euler factor. Removing that factor gives a coherent system of $3$-units in the sense of Solomon. We determine the full relation ideal of each finite logarithmic class group, modulo every power of $3$, from the orbit of this divided unit when the base group is cyclic. This gives a single ordinary circular-unit power class for the truncated length of a prescribed twist. The precision needed for that calculation depends explicitly on the twist.

Belliard and Nguyen Quang Do construct the division and recover Solomon’s $p$-unit and its base valuation [1, Theorem 2.7, Definition 2.9 and §4.2] [2, Theorems 2.1 and 3.1]. Their Corollary 5.9, equation (7), gives the semilocal exact sequence for the split base. Their Theorem 6.9(v) already compares the base Fitting ideals of the logarithmic class group and the **dual** of the modified unit quotient, with action $(\sigma f)(x)=f(\sigma x)$.

The same work gives an antecedent for the cyclic comparison in the split tower. In the quadratic anti component, the inverse limit of the ordinary circular units is the free Iwasawa-algebra line on $c=(c_n)_n$. The conductor norms account for the positive-layer generators, and the norm-coherent base-unit contribution vanishes since its exponents would have to be divisible by arbitrarily high powers of $3$. The primitive character projections of $c_n$ are nonzero, as in Section 3.2. The quadratic character is locally non-Teichmüller in the sense of [1, Definition 6.3], since it is ramified at the primes tested there and the Teichmüller character is unramified away from $3$. Keeping $K$ as the split base, take coinvariants under the subgroup of the tower group fixing $F_n$ in the semilocal comparison of [1, Theorem 5.7(i)] and in the square presentations for the two modules in Theorem 6.9(i)–(ii), using Lemma 6.4(ii). Local reciprocity identifies the semilocal term with the cyclotomic norm group at level $n$ modulo the divided orbit, and global cyclic abelianization identifies the other term with the upper minus $3$-ramified group. The sequence of Corollary 5.9 then gives the comparison at level $n$ by Lemma 6.11, with the same transposed dual on the unit side. On a cyclic row the class module’s initial Fitting ideal is its annihilator.

Jaulent proves a finite-layer annihilation theorem for special circular logarithmic units [3, Definition 2.3 and Theorem 3.4]. Here we give a finite-layer proof of the cyclic relation equality by a relative regulator and a direct reciprocity pairing for the divided orbit. The equality gives the exact undivided power-class specialization and the four finite tests. Section 7 applies the tests to an arithmetic input of the natural-language Riemann hypothesis proof program.

## 1. Setting and main theorem

Write $D$ for the fundamental discriminant of $K$, $k_n=\mathbf Q(\zeta_{3^{n+1}})^+$, and $F_n=Kk_n$. The superscript on $k_n$ denotes the maximal real subfield. Let $G_n=\operatorname{Gal}(F_n/K)$. Use the generator $\gamma$ with principal cyclotomic value $4$, arithmetic Frobenius, $T=\gamma-1$, and $\Lambda=\mathbf Z_3[[T]]$. Let $\tau$ conjugate $K$ and fix the cyclotomic tower. A superscript $-$ denotes the image of $(1-\tau)/2$.

Let $\mathcal C_n$ be the Galois group of the maximal abelian pro-$3$ extension of $F_n$ unramified outside $3$ and locally cyclotomic at both places over $3$. The degree map is restriction to the cyclotomic $\mathbf Z_3$-extension. Write $C_n$ for the minus part of its kernel, equivalently $\mathcal C_n^-$. Let $M=\varprojlim_n C_n$ under norms.

With compatible exponential roots put

$$
 f_n=D3^{n+1},\qquad g_n=N_{\mathbf Q(\zeta_{f_n})/F_n}(1-\zeta_{f_n}),\qquad
 c_n=g_n/\tau g_n.
$$

We use additive group-ring notation in completed multiplicative groups. The conductor power norm gives coherence. Removing $3$ at the bottom gives the factor $1-\operatorname{Fr}_3^{-1}$ on the norm from conductor $D$, so $g_0=1$. By [1, Theorem 2.7 and Definition 2.9] there is a unique norm-coherent sequence $s=(s_n)_n$ of completed anti $3$-units with $Ts=c$. Here $c_0=1$ in multiplicative notation, and $s$ uses the full ratio $1-\tau$. We use $\log_4(x)=\log_3(x)/\log_3(4)$ on principal units, with $\log_3$ the $3$-adic logarithm killing the Teichmüller and uniformizer factors.

For a chosen $w\mid3$ in $F_n$, set

$$
 V_n=(\mathcal O_{F_n}[1/3]^\times\otimes\mathbf Z_3)^-,\qquad
 d_n(x)=3^{-n}\log_4\langle N_{F_{n,w}/\mathbf Q_3}x\rangle,\qquad
 W_n=\ker(d_n:V_n\longrightarrow\mathbf Z_3).
$$

The other place gives the opposite coordinate. Local reciprocity makes $d_n$ integral. It reads the local cyclotomic exponent with respect to $\gamma^{3^n}$, up to the common reciprocity sign. Norm coherence places $s_n$ in $W_n$.

**Theorem 1.** Suppose $\dim_{\mathbf F_3} C_0/3C_0=1$. Then $M\simeq\Lambda/I$, where $I=\operatorname{Ann}_\Lambda M$, and $C_n=M/((1+T)^{3^n}-1)M$. For every $n\ge0$ and $b\ge1$, put $N=3^b$ and $R_{n,b}=(\mathbf Z/N)[G_n]$. The image $I_{n,b}$ of $I$ in $R_{n,b}$ is the annihilator of $C_n/NC_n$, and

$$
 I_{n,b}=
 \left\{\sum_{i=0}^{3^n-1}\phi(\gamma^{-i}s_n)\gamma^i:
                  \phi\in\operatorname{Hom}_{\mathbf Z_3}(W_n,\mathbf Z/N)\right\}. \tag{1}
$$

Using $c_n$ and functionals on the completed ordinary anti unit lattice gives precisely $TI_{n,b}$. The orbit index

$$
 [W_n:\mathbf Z_3[G_n]s_n]=|C_n| \tag{2}
$$

holds at every base rank. At base rank zero, $M=0$ and (1) holds with $I=\Lambda$.

For a positive matched twist $j$, set $u_j=4^{-j}$, $c(j)=1+v_3(j)$, and let $s_j^{\mathrm{str}}$ be the strict length defined in Section 5. For $n\ge\max(0,b-c(j))$ and $v$ a completed $3$-unit, define the class

$$
 Q_{n,b}(v;j)=\left[\prod_{i=0}^{3^n-1}(\gamma^{-i}v)^{\,u_j^i\bmod 3^b}\right]
                       \in F_n^\times/F_n^{\times 3^b}.
$$

Completed powers here denote canonical reductions modulo $3^b$. Then

$$
 \begin{aligned}
 \log_3\operatorname{ord}Q_{n,b}(s_n;j)&=\max(0,b-s_j^{\mathrm{str}}),\\
 \log_3\operatorname{ord}Q_{n,b}(c_n;j)&=\max(0,b-s_j^{\mathrm{str}}-c(j)),\\
 \min(a,s_j^{\mathrm{str}})&=a-\log_3\operatorname{ord}Q_{a,a+c(j)}(c_a;j)
                      \qquad(a\ge1).
 \end{aligned} \tag{3}
$$

Here $\log_3\operatorname{ord}$ of a finite class denotes the integer exponent of its order. An infinite length yields order $1$ in the first two formulas. Thus for a prescribed truncation precision $a$ the undivided calculation uses the same layer $F_a$ for every $j$, with $c(j)$ extra digits in the modulus.

## 2. Logarithmic class groups and control

Let $S$ be the two places over $3$, let $a_n$ be the length of the minus $3$-part of $\operatorname{Cl}(\mathcal O_{F_n}[1/3])$, and write $d_n(V_n)=3^{j_n}\mathbf Z_3$. The minus idelic sequence is

$$
 V_n\xrightarrow{d_n}\mathbf Z_3\longrightarrow C_n
       \longrightarrow \operatorname{Cl}(\mathcal O_{F_n}[1/3])[3^\infty]^-
       \longrightarrow 0. \tag{4}
$$

Indeed the two local coordinates at $3$ are the quotients by the kernels of local cyclotomic reciprocity. Away from $3$ the local coordinates are ordinary valuations. Killing the two coordinates at $3$ leaves the $S$-class group. Taking the minus part leaves one local coordinate and removes the cyclotomic degree quotient. This is the logarithmic class-field description [4]. A fundamental unit of $K$ has nonzero local logarithm because in $\mathbf Q_3^\times$ a unit with zero log is a sign. Its normalized log is unchanged on extending it to $F_n$. Thus $C_n$ is finite of order $3^{a_n+j_n}$. Dirichlet’s unit theorem and the two places over $3$ give $\operatorname{rank}_{\mathbf Z_3}V_n=3^n+1$, so $W_n$ is a saturated free lattice of rank $3^n$.

For $t\ge n$, the maximal lower locally cyclotomic abelian extension contains $F_t$ and lies in the upper one. Conversely the maximal abelian subextension of the upper extension over $F_n$ is locally cyclotomic over $F_n$ since the local cyclotomic towers over the two levels coincide. The upper class field is Galois over $F_n$. In its Galois group, an extension of a cyclic layer group by $\mathcal C_t$, the commutators generate $(\gamma^{3^n}-1)\mathcal C_t$ because the upper kernel is abelian. After abelianization the kernel of restriction to $F_t$ is therefore the coinvariant group of $\mathcal C_t$. The norm represents this map by reciprocity. The layer group and the degree group have trivial $\tau$-action. Hence

$$
 C_t/(\gamma^{3^n}-1)C_t\simeq C_n.
$$

The inverse limit gives $M/(\gamma^{3^n}-1)M=C_n$. In fact, for an element of $M$ with zero $n$-th component, the equations expressing it as $(\gamma^{3^n}-1)y$ are solvable at each finite level. Solving at the largest level solves all the lower equations, and compactness gives a compatible solution. A lift of a generator modulo $3C_0$ generates each $C_n$ over the local ring $\mathbf Z_3[G_n]$, by Nakayama’s lemma. The maps from $\Lambda$ sending $1$ to this lift are onto the finite levels and hence onto $M$ by compactness. If $C_0=0$, the same argument gives $C_n=0$ for every $n$. In the cyclic cases $I_{n,b}$ is the image of $I$ by the resulting presentation. At a completely split prime, the difference of a prime and its quadratic conjugate has degree zero. When its norm to $C_0$ is nonzero modulo $3C_0$, its orbit generates $C_n$.

## 3. The divided orbit index

### 3.1. The base Solomon unit

Choose the real embedding with the usual positive quadratic Gauss sum, and let $\epsilon>1$ be the fundamental unit there. Put $h=h(K)$, and write $\lambda=\log_4\langle\cdot\rangle$ at one split embedding. Set $E_D=N_{\mathbf Q(\zeta_D)/K}(1-\zeta_D)$. The primitive even character formula and the real quadratic class-number formula give $E_D^{1-\tau}=\epsilon^{-2h}$. In detail, the log of the ratio is $\sum_{t\bmod D}\chi_D(t)\log|1-\zeta_D^t|=-\sqrt D L(1,\chi_D)=-2h\log\epsilon$, and the ratio is positive. Here $\chi_D$ is the primitive quadratic character of $K$. The per-place Solomon valuation formula for $Y^{\gamma-1}=g$ gives $v_w(Y_0)=\lambda(E_D)$, with $v_w(3)=1$ [1, Lemma 4.2 and proof of Theorem 4.4]. The local Coleman series for the norm has value $E_D$ at zero, and the uniformizer ratio for the automorphism of exponent $4$ has value $4$ there. This explains the logarithm denominator. The exponential conductor roots differ from the compatible roots used in [1, §4.2] by a compatible Galois automorphism fixing $K$. Its tame part is a power of Frobenius at $3$, trivial on $K$. Division commutes with this automorphism, which acts trivially at the base. With the full ratio, $v_w(s_0)=-2h\lambda(\epsilon)$.

Let $o$ be the ordinary order of the class of $w$, choose $z$ with $(z)=w^o$, and put $\xi=z/\tau z$, $A=\lambda(\epsilon)$ and $B=\lambda(z)$. The $3$-unit valuations have difference divisible by $o$. Subtracting a multiple of the valuation vector of $3$ reduces them to those of a power of $z$. This gives $\epsilon,\xi$ as a basis of $V_0$ after taking the minus part and completing, since $2$ is a unit. The principal log of $\xi$ is $2B$ since $Nz=\pm3^o$. Writing $s_0=\epsilon^x\xi^y$, its valuation and the zero log give $oy=-2hA$ and $Ax+2By=0$. As $A\ne0$,

$$
 x=4(h/o)B,\qquad y=-2(h/o)A .
$$

The common divisibility of these coordinates has valuation $v_3(h/o)+\min(v_3(A),v_3(B))$, where $v_3(0)=+\infty$. Formula (4) gives the same number for $v_3(|C_0|)$, since $a_0=v_3(h/o)$ and $j_0=\min(v_3(A),v_3(B))$. The line $W_0$ is saturated. Hence (2) holds at the base.

### 3.2. The relative regulator

Take $n\ge1$, put $m=3^{n-1}$, $e=2m$, and abbreviate $F=F_n$, $F'=F_{n-1}$, $k=k_n$, $k'=k_{n-1}$. For a totally real field $L$ write $E_L=\mathcal O_L^\times/\{\pm1\}$, $R_L$ for the ordinary regulator, and $h(L)$ for the ordinary class number. Let $U$ be the common kernel in $E_F$ of the norms to $F'$ and $k$, and $w_n=(1-\gamma^m)c_n$. The character space of $U$ in the real log embedding has dimension $e$ and consists of the primitive $\chi_D\psi$ for $\psi$ of order $3^n$ on $G_n$. This follows by removing the characters from the two subfields in the regular representation on the embeddings. Over $\mathbf Z_3$ the lattice $U\otimes\mathbf Z_3$ is torsion-free of rank one over the discrete valuation ring $\mathbf Z_3[\zeta_{3^n}]$, with $\gamma$ acting as $\zeta_{3^n}$ and $T$ a uniformizer. Indeed the rational minimal polynomial is $\Phi_{3^n}$, and the completed lattice has $\mathbf Z_3$-rank $e$.

Let $H$ be the orbit lattice of $w_n$ in $U$, and $J=[E_F:E_{F'}E_k U]$. For each such $\psi$ the conductor of $\chi_D\psi$ is $f_n$. The unnormalized Fourier coefficient of $\log|g_n|$ on this character has modulus $\sqrt{f_n}|L(1,\chi_D\psi)|$, by summing the primitive even character against $\log|1-\zeta_{f_n}^t|$ and using the Gauss sum [5, Chapter 4]. The ratio and the step difference multiply its modulus by $2\sqrt3$. The unitary Fourier transform on the $6m$ embeddings contributes $1/\sqrt{6m}$ per coefficient. The first $e$ rotations have Vandermonde matrix on the primitive $3^n$-th roots and generate the orbit by $\Phi_{3^n}(\gamma)=0$. Its determinant has modulus $3^{m(2n-1)/2}$ by the cyclotomic discriminant formula. Thus, with $L_*=\prod_\psi|L(1,\chi_D\psi)|$,

$$
 \operatorname{covol}(H)=2^{e/2}3^{m/2}f_n^{e/2}L_*.
$$

The nonzero $L$-values give full rank. The unit-lattice covolume in its own log hyperplane is $\sqrt{[L:\mathbf Q]}R_L$. Inside the $F$ coordinates each $F'$ embedding occurs three times, and each $k$ embedding twice. The intersection of the $k$-unit lattice with the $k'$-space is the $k'$-unit lattice, because a cubic group acting up to signs fixes a unit. The projection of the $k$-space off the $F'$-space removes precisely the $k'$-space. The projection lattice has covolume $\sqrt{3m}R_k/(3^{(m-1)/2}\sqrt m R_{k'})$ in the $k$ metric, counting the three repetitions of each $k'$ embedding, and gains $2^{e/2}$ in the $F$ metric. Multiplying by $3^{(2m-1)/2}\sqrt{2m}R_{F'}$ for the $F'$ units and dividing by $\sqrt{6m}R_F$ gives

$$
 \frac{\operatorname{covol}_F(E_{F'}E_k)}{\operatorname{covol}_F(E_F)}
        =3^{m/2}2^{e/2}\frac{R_{F'}R_k}{R_{k'}R_F}.
$$

The numerator uses its own span, which is orthogonal to $U$. The zeta residue quotient of $F,k'$ over $F',k$ is $L_*$, and the conductor–discriminant quotient is $f_n^e$. The totally real analytic class-number formula gives $f_n^{e/2}L_*=2^e h(F)h(k') R_F R_{k'}/(h(F')h(k) R_{F'}R_k)$. Consequently

$$
 [U:H]\,J=2^{2e}3^m\frac{h(F)h(k')}{h(F')h(k)}. \tag{5}
$$

To read its $3$-part, the $3$-class groups of $k_n$ vanish by the ambiguous class-number formula for $k_n/\mathbf Q$, where just $3$ ramifies and is totally ramified. A nonzero finite $3$-group acted on by a $3$-group has a nonzero fixed point. Quadratic averaging then implies that all $3$-classes of $F$ and $F'$ are in the minus part. The norm on plus units is onto after completion. In fact this is the norm on $k/k'$, and the strongly ambiguous formula gives $3$-adic unit norm index one because there is one ramified prime and $3\nmid h(k')$ [6, Theorem 1]. Put $a=v_3[E_{F'}:N_{F/F'}E_F]$. The embedded minus units of $F'$, of rank $m$, have norm $3E_{F'}^-$ in additive notation, and the relative kernel is $U\otimes\mathbf Z_3$. This yields $v_3(J)=m-a$. Taking valuations in (5) gives $v_3[U:H]=v_3 h(F)-v_3 h(F')+a$.

Write $t_n$ for the length of the cokernel of extension of minus $S$-classes from $F'$ to $F$, and $k_n^{\mathrm{cap}}$ for its kernel length. In the cubic step the strongly ambiguous ideal classes are the extended classes and the two ramified primes, since an invariant ideal away from $3$ extends. The strongly ambiguous formula gives $3$-part of order $3^{1+v_3 h(F')-a}$. Quotienting the ordinary group by these classes is equivalent to quotienting the $S$-class group by the extension image. Thus $t_n=v_3h(F)-v_3h(F')+a-1$, and $H\otimes\mathbf Z_3$ has colength $t_n+1$ in $U\otimes\mathbf Z_3$.

### 3.3. Norms of logarithmic units

The kernel of the step norm on $W_n$ is $U\otimes\mathbf Z_3$. At each prime over $3$ the step is totally ramified, so a norm-zero vector has zero ordinary valuation there. Conversely a relative unit in that kernel has zero absolute local log. The element $(1-\gamma^m)s_n$ belongs to this relative kernel by coherence. Multiplying it by $T$ gives $w_n$. Since $T$ is a uniformizer on the relative lattice, its orbit has colength $t_n$ before multiplication by $T$. Also the orbit $D_n=\mathbf Z_3[G_n]s_n$ has full rank, by induction from the nonzero base projection together with the nonzero primitive projection at every step just computed. Its $3^n$ translates give a group-ring basis in the sense that $1\mapsto s_n$ identifies $\mathbf Z_3[G_n]$ with $D_n$. The norm on these orbit lattices is the natural quotient, with kernel $(1-\gamma^m)D_n$.

For the cubic group $H_0=\operatorname{Gal}(F/F')$, Hilbert 90 identifies $H^1(H_0,V_n)$ with minus $S$-capitulation. Indeed the divisor sequence away from $3$ has invariant ideals all extended, and invariant principal ideals modulo extended principal ideals give the kernel of extension. Flat completion and the minus projector preserve this computation. Over $\mathbf Q_3$ the $H_0$-representation on $V_n$ consists of $m$ regular copies from ordinary anti units and one trivial line from the difference of the two places over $3$. Its Herbrand quotient is $3$ using the convention $|\widehat H^0|/|H^1|$. This follows from the quotient on the trivial and regular lattices and invariance under finite index. Therefore $[V_{n-1}:N V_n]=3^{k_n^{\mathrm{cap}}+1}$.

On logarithm images, the norm map is multiplication by $3$, from the normalization $3^{-n}$. This map is injective and its image has index $3^{1+j_n-j_{n-1}}$ in $d_{n-1}(V_{n-1})$. The norm diagram of $0\to W_n\to V_n\to d_n(V_n)\to0$ therefore gives

$$
 \log_3[W_{n-1}:N W_n]=k_n^{\mathrm{cap}}+j_{n-1}-j_n .
$$

Using the relative kernel colength and $N D_n=D_{n-1}$, the increment in $\log_3[W_n:D_n]$ is $t_n-k_n^{\mathrm{cap}}-j_{n-1}+j_n$. Extension of $S$-classes gives $t_n=a_n-a_{n-1}+k_n^{\mathrm{cap}}$. The increment is thus $(a_n+j_n)-(a_{n-1}+j_{n-1})$. Formula (4) and the base calculation prove (2).

## 4. The relation ideal at finite precision

### 4.1. The upper reciprocity pairing

Fix $n,b$, and let $r\ne3$ split completely in $F_n$. Choose a prime $\rho$ above $r$ such that the class $x=[\rho-\tau\rho]$ generates $C_n$ by its orbit. If $C_n=0$ any such prime suffices. Write $\rho_i=\gamma^i\rho$. At this upper layer use the constant coefficients $\mathbf Z/N$ and their Tate dual $\mu_N$. The unramified primal conditions away from $3$ and the whole locally cyclotomic character group at both places over $3$ give, in the minus part, $\operatorname{Hom}(C_n/NC_n,\mathbf Z/N)$.

At each $w\mid3$ define $d_{n,w}(z)=3^{-n}\log_4\langle N_{F_{n,w}/\mathbf Q_3}z\rangle$ for every $z\in F_{n,w}^{\times}$. It extends by $\mathbf Z_3$-linearity on the tensor product and descends modulo $N$ on the local power quotient. For a Kummer class the orthogonal conditions are zero valuations modulo $N$ away from $3$ and $d_{n,w}=0\bmod N$ at each $w\mid3$. Local reciprocity pairs a character with the Artin image of the radical. The normalized exponent uses the upper generator $\gamma^{3^n}$, which specifies the full orthogonal at that layer.

Relax the Kummer condition at the places over $r$. An anti radical $z$ satisfying the remaining conditions has singular coordinates $b_i=v_{\rho_i}(z)\bmod N$ and $-b_i$ at $\tau\rho_i$. For an anti character $f$, interpret $f([\rho_i])$ and $f([\tau\rho_i])$ by composing $f$ with the projector $(1-\tau)/2$ from the full locally cyclotomic group, followed by the reduction modulo $N$ on the minus group. The difference of the two projected classes is the full prime difference $\gamma^i x$. The summed reciprocity pairing is

$$
 \sum_i b_i\big(f([\rho_i])-f([\tau\rho_i])\big)
      = f\!\left(\left(\sum_i b_i\gamma^i\right)x\right)=0 . \tag{6}
$$

The common invariant of the local pairings here is taken in $(1/N)\mathbf Z/\mathbf Z$, identified with $\mathbf Z/N$. The vanishing is global reciprocity on a principal idele. The characters separate the points of $C_n/NC_n$. Conversely the full image of the valuation map equals $I_{n,b}$: in the idelic presentation, an anti vector of prime coordinates maps to zero modulo $N$ exactly when it is the vector of a global element modulo $N$, including the zero coordinates at $3$ and the other primes. To see this, subtract $N$ times a lift of its class divided by $N$ in the full quotient, then lift the resulting principal vector. One can use $F_n^\times\otimes\mathbf Z_3$ and take the anti projector before reducing modulo $N$. This is also the finite Poitou–Tate comparison obtained by imposing zero primal localization at all the places over $r$ [7, Chapter I, §4]. We use (6) for inclusion of the circular readings. The choice of a generating prime may vary with the reading since $I_{n,b}$ is the annihilator.

### 4.2. Selecting a prime for a prescribed functional

Fix $\phi:W_n\to\mathbf Z/N$ and $L\ge n+b$. Put $B=F_L(\mu_N)$. The completed $3$-unit lattice injects modulo $N$ into $F_n^\times/F_n^{\times N}$: zero valuations away from $3$ define a saturated subgroup, and reduction of $F_n^\times\otimes\mathbf Z_3$ modulo $N$ gives the field power quotient. The same injection holds for $W_n$ by its saturation and the anti projector. The power classes of $F_n$ also inject into $B^\times/B^{\times N}$. If a real element has an $N$-th root in $B$, multiplication by a root of unity gives the unique real root. Its field over $F_n$ is Galois since $B/F_n$ is abelian, and its conjugates are real roots of the same odd power equation. The root must lie in $F_n$.

Over $B$ take the Kummer extension for the image of $W_n/NW_n$ together with the class of $3$. The radicals from $W_n$ are anti under the lift of $\tau$ fixing the $3$-power cyclotomic fields, and $3$ is fixed. Since $2$ is invertible, their sum is direct. The Kummer pairing permits $\zeta_N^{\phi(v)}$ on the first summand and the trivial reading on $3$. The Kummer extension is normal over $\mathbf Q$. Complex conjugation acts on its Galois group over $B$ by inversion, as representatives of all the radicals have real $N$-th roots and complex conjugation inverts $\mu_N$.

On a live row let $H_K/K$ be the cubic field cut out by $C_0/3C_0$. It is totally real and dihedral over $\mathbf Q$ by the minus action, so $H_K B/B$ has degree three. Complex conjugation centralizes its group and acts by inversion on the Kummer group. The common quotient for the intersection is a $3$-group with both actions, hence is trivial. Prescribe a nonidentity reading on $H_K B/B$ together with the specified Kummer values. Chebotarev gives a rational prime $r\nmid 3D$ splitting in $B$, with a place whose Frobenius has these readings. The prime difference detects $C_0/3C_0$ because the quadratic conjugate has inverse Artin value and $2$ is a unit. Its orbit generates by Section 2. On a zero row omit $H_K$.

Set $h_r=(r-1)/N$. Choose a generator $g$ of $\mathbf F_r^\times$ such that $g^{h_r}$ is the reduction of $\zeta_N$ at the selected place. Such a lift follows from surjectivity on exponent units modulo $r-1$ to those modulo $N$. At the corresponding prime $\rho$ of $F_n$, define $L_\rho(v)$ modulo $N$ by $\bar v^{h_r}=(g^{h_r})^{L_\rho(v)}$. This is $\phi$ on $W_n$. Let $L_r$ be the degree-$N$ subfield of $\mathbf Q(\zeta_r)$. The reading on $3$ gives $3^{h_r}\equiv1\bmod r$. Thus $3$ splits completely in $L_r$, and hence also in $KL_r$.

### 4.3. Division of the norm and residue identities

For all $i\ge0$ put $E_i=F_i L_r$. Define $c_i^{(r)}$ by replacing $f_i$ by $rf_i$ and $F_i$ by $E_i$ in the circular construction, using the full ratio. We choose roots with $\zeta_{rf_i}^{\,r}=\zeta_{f_i}$ and coherent conductor power norms. The bottom unit is $1$ by the Euler factor at the completely split prime $3$ on $KL_r$. Applying [1, Theorem 2.7] there gives $Ts^{(r)}=c^{(r)}$ on the inverse limit. For the norm from $E_i$ to $F_i$, the product over the nontrivial $r$-th roots gives $(1-\zeta_{f_i})/(1-\zeta_{f_i}^{r^{-1}})$ before taking the remaining norm. For reduction at primes over $r$, the $r$-part of the conductor root reduces to $1$, and the $f_i$-part is $\zeta_{f_i}^{r^{-1}}$. The CRT subgroup at $r$ for the norm to $E_i$ has order $h_r$. Thus, in additive notation,

$$
 N_{E_i/F_i}c_i^{(r)}=(1-\operatorname{Fr}_r^{-1})c_i,\qquad
 \operatorname{red}(c_i^{(r)})=h_r\operatorname{Fr}_r^{-1}\operatorname{red}(c_i). \tag{7}
$$

Reduction here uses the $3$-primary parts of the residue groups. They agree in the two towers since $L_r$ is totally ramified at $r$ and $F_i$ is unramified there. The norm identity passes to $s$ by injectivity of $T$ on the inverse limit of global $3$-units in [1, Theorem 2.7].

For the residue identity use the semilocal inverse limit $M_r=\varprojlim_i\prod_{\rho'\mid r}(\kappa(\rho')^\times\otimes\mathbf Z_3)$ with residue norms. Reduction commutes with these transitions, and the residue identifications preserve the $\gamma$-action. Write $\operatorname{Fr}_r=\gamma^\alpha$ with $4^\alpha=r$, since $r$ splits in $K$ and $r\equiv1\bmod 3$. For $d=v_3(\alpha)=v_3(r-1)-1$ the decomposition subgroup is generated topologically by $\gamma^{3^d}$. From layer $d$ the primes stabilize and each branch has residue degree $3^{i-d}$ over $\mathbf F_r$. Its $3$-primary order is $3^{v_3(r-1)+i-d}$, and the successive norms are surjective on those cyclic groups. The inverse limit of each branch is the free rank-one residue Tate module over $\mathbf Z_3$, on which $\operatorname{Fr}_r$ acts by $r$. A $T$-fixed vector is fixed by $\operatorname{Fr}_r$, and hence is killed by $r-1$ on a torsion-free module. Therefore $T$ is injective on $M_r$, so (7) divides on this limit. Both divided identities at level $L$ have trivial Frobenius action there, giving

$$
 N_{E_L/F_L}s_L^{(r)}=0,\qquad
 \operatorname{red}(s_L^{(r)})=h_r\operatorname{red}(s_L).
$$

### 4.4. The tame derivative and Smith comparison

Let $v=s_L^{(r)}$, let $\sigma$ act on $L_r$ by the exponent-$g$ automorphism, and set $\mathcal D_r=\sum_{k=0}^{N-1}k\sigma^k$. Hilbert 90 followed by flat completion gives an anti $y\in E_L^\times\otimes\mathbf Z_3$ with $(\sigma-1)y=v$. Since $(\sigma-1)\mathcal D_r=N-\sum_k\sigma^k$, the element $Ny-\mathcal D_r v$ is invariant. Flatness identifies it with an anti $x_L\in F_L^\times\otimes\mathbf Z_3$. Away from $3,r$, $v$ is a unit and the relative ramification is trivial, so $x_L$ has valuations divisible by $N$.

At a prime $\mathfrak R$ above $\rho'\mid r$ in $F_L$ the ramification index is $N$, so $v_{\rho'}(x_L)=v_{\mathfrak R}(y)$. The uniformizer $N_{\mathbf Q(\zeta_r)/L_r}(1-\zeta_r)$ has tame ratio $g^{h_r}$ under $\sigma$, since each factor of the quotient $(1-\zeta_r^g)/(1-\zeta_r)$ reduces to $g$. Inertia acts trivially on the residue of the unit part. The equation $(\sigma-1)y=v$ and the divided reduction formula therefore give $v_{\rho'}(x_L)\equiv L_{\rho'}(s_L)\bmod N$ with the positive sign. The tame ratio computation extends to completed groups by linearity.

Norm $x_L$ to $x_n$ in $F_n$. Away from $3,r$ the divisibility remains true. At each prime over $r$ complete splitting makes the valuation sum the sum of the degree-one residue logs, giving $v_{\gamma^i\rho}(x_n)\equiv L_\rho(\gamma^{-i}s_n)=\phi(\gamma^{-i}s_n)\bmod N$ by coherence. At either place $w\mid3$ the absolute local norm of $x_n$ is a norm from the local cyclotomic field of degree $3^L$. Its normalized principal logarithm $\log_4$ belongs to $3^L\mathbf Z_3$ by local reciprocity. Hence $d_{n,w}(x_n)\in3^{L-n}\mathbf Z_3\subset N\mathbf Z_3$ separately at both places. Applying (6) proves inclusion in $I_{n,b}$.

The matrix of the orbit basis of $D_n$ in a basis of $W_n$ is square. The map that takes a functional to its readings on that basis is the transpose, up to a permutation of coordinates. The two matrices have the same Smith factors. Thus the index of the functional image in $R_{n,b}$ equals $|(W_n/D_n)/N(W_n/D_n)|$, while $I_{n,b}$ has index $|C_n/NC_n|$. Choose $b$ large enough to kill both quotients in (2). The inclusion is equality at that precision by (2). It descends to all smaller precisions since functionals lift on the free lattice and $I_{n,b}$ is the reduction of $I$. This proves (1) and shows that $W_n/D_n$ and $C_n$ have the same additive elementary divisors on a cyclic row.

Both $W_n$ and the completed ordinary anti units are saturated in $V_n$, the latter by the valuation maps at $3$. Their functionals extend to $V_n$. The orbit map satisfies $P_\phi(Ts_n)=T P_\phi(s_n)$ by shifting the cyclic indices in (1). The raw circular image is therefore $TI_{n,b}$.

## 5. Strict specialization and the extra digits

Write $\kappa$ for the $3$-adic cyclotomic character, $\omega$ for its Teichmüller part, and $\delta=\chi_D$. A quadratic host character $\rho$ is matched at $j>0$ when $\rho^{-1}\omega^{-j}=\delta$. Use the coefficient module $A_\infty=(\mathbf Q_3/\mathbf Z_3)(\delta\langle\kappa\rangle^{-j})$. The strict group consists of global $H^1$ classes unramified away from $3$ and zero on the full decomposition group at $3$. These conditions agree with the host conditions on this character. In particular any extra zero condition at a finite place $p\ne3$ where an unramified class is allowed is automatic on the divisible coefficient group. When inertia acts trivially, Frobenius minus one is a nonzero scalar on that group, and hence surjective. For nontrivial quadratic inertia there are no invariants. We take $s_j^{\mathrm{str}}$ to be the $\mathbf Z_3$-length, allowing $+\infty$, of the strict group.

Here is the finite coefficient comparison. Write $A=A_\infty[N]$, $u=u_j$, and $n\ge\max(0,b-c(j))$. The equality $v_3(u^{3^n}-1)=n+1+v_3(j)$ follows by lifting the exponent at $3$. Thus $A$ becomes constant over $F_n$. The central quadratic element acts by $-1$, so the cohomology of $\operatorname{Gal}(F_n/\mathbf Q)$ on $A$ vanishes. Inflation–restriction identifies $H^1(\mathbf Q,A)$ with equivariant homomorphisms over $F_n$. The global invariants of $A_\infty$ vanish by the quadratic sign, so these classes inject into $H^1(\mathbf Q,A_\infty)$ with image its $N$-torsion. Away from $3$, the vanishing on inertia descends because the relative inertia quotient has order prime to $3$ and the ramified cyclotomic factor is supported at $3$.

At the split prime $3$, strictness of a finite class in the divisible group means that the finite cocycle vanishes on the kernel of the local cyclotomic projection. On that kernel the coefficients are trivial, so vanishing is necessary. It is sufficient because the class then inflates from the local cyclotomic $\mathbf Z_3$ and $H^1(\mathbf Z_3,A_\infty)=A_\infty/(u-1)A_\infty=0$. The local cyclotomic kernel is the same in $F_n$ and downstairs, and both places must satisfy this condition. Therefore the finite strict group is

$$
 \operatorname{Hom}_{\mathbf Z_3}\big(C_n/(N,\gamma-u)C_n,\mathbf Z/N\big)
 =\operatorname{Hom}_{\mathbf Z_3}\big(M/(N,\gamma-u)M,\mathbf Z/N\big).
$$

In this formula equivariance is $f(\gamma x)=u f(x)$ on class-group inputs. Norm control and $u^{3^n}=1\bmod N$ give the equality. The cyclic specialization $M/(\gamma-u)M$ is $\mathbf Z_3/I(u-1)$, where $I(u-1)$ denotes the ideal obtained by evaluating all elements at $T=u-1$. The finite comparisons at each $N$ identify $s_j^{\mathrm{str}}$ with the length of this cyclic specialization, including the case of the zero ideal.

Evaluating (1) by $\gamma\mapsto u\bmod N$ gives the ideal $3^{\min(b,s_j^{\mathrm{str}})}(\mathbf Z/N)$. The resulting scalars are the readings of the single element $Q_{n,b}(s_n;j)$ by all linear functionals. In a free lattice modulo $N$, these readings have maximal order equal to the order of that element: in a basis the coordinate with least valuation attains the order, and all other readings are sums of multiples of the coordinates. Saturation transfers this assertion to the field power quotient. The same argument for $c_n$ uses $TI_{n,b}$ and multiplies the reading ideal by $u-1$, of valuation $c(j)$. This proves the first two identities in (3). Substitution of $n=a$ and $b=a+c(j)$ gives the last one. At fixed $b$, the raw reading loses exactly $c(j)$ digits before truncation at zero. If $u\equiv1\bmod 3^b$, every raw reading at that modulus is zero. The larger modulus in (3) retains the digits for the desired truncation even in this case.

## 6. Four fixed tests and exceptional twists

Set $\mathfrak m=(3,T)$. For $v=s$ or $c$ use the binomial moment

$$
 B_{h,k}(v)=\prod_{i=0}^{3^h-1}(\gamma^{-i}v_h)^{\binom{i}{k}} .
$$

The following are two exact sets of tests on a cyclic split row. Each entry tests the class of $B_{h,k}(v)$ in $F_h^\times/F_h^{\times 3^b}$.

| Test | $k$ | $b$ | $h$ |
| --- | ---: | ---: | ---: |
| Divided | 0 | 4 | 0 |
| Divided | 1 | 3 | 3 |
| Divided | 2 | 2 | 2 |
| Divided | 3 | 1 | 2 |
| Undivided | 1 | 4 | 4 |
| Undivided | 2 | 3 | 3 |
| Undivided | 3 | 2 | 3 |
| Undivided | 4 | 1 | 2 |

**Proposition 2.** In either set, all four classes are trivial if and only if $I\subseteq\mathfrak m^4$, equivalently $M$ surjects onto $\Lambda/\mathfrak m^4$. An undivided test at the four *unshifted* positions of the divided set instead detects $I\subseteq\mathfrak m^3$ by simultaneous vanishing.

For the divided set, $3^4$ and $(1+T)^{27}-1$ belong to $\mathfrak m^4$, so $R_{3,4}$ maps onto $\Lambda/\mathfrak m^4$. The coefficient of $T^k$ modulo $3^{4-k}$ in (1) is the pairing with the binomial weights. The four weights have periods $1,27,9,9$ at the indicated precisions by Vandermonde’s identity. Grouping exponents by their residues modulo those periods gives the moments in the stated layers by norm coherence. A lower-layer power class injects into the upper field power quotient by the real odd-root argument. It follows that all readings of that coefficient vanish precisely when the corresponding moment is a power. Functionals modulo a smaller power lift on the free lattice, so vanishing of all the coefficients reads $I\subseteq\mathfrak m^4$.

For the shifted set, use $(1+T)^{81}-1\in\mathfrak m^5$ and read degrees $1$ through $4$ modulo $3^{5-k}$ at layer four. The constant coefficient of the raw image is zero. Vandermonde gives periods $81,27,27,9$, which give the stated lower layers as before. For example $v_3(\binom{81}{q})+q\ge5$ for $1\le q\le4$, which verifies the required group-ring relation. The four vanishing conditions read $TI\subseteq\mathfrak m^5$. The associated graded ring is $\mathbf F_3[\overline{3},\overline T]$, so multiplication by $\overline T$ increases the filtration order by exactly one on a nonzero element. This proves the shifted criterion and, with the same argument modulo $\mathfrak m^4$, the unshifted raw criterion.

**Corollary 3.** If at least one of the four classes in either set is a nonpower, then for every cutoff $Z\ge1$ there are at most three matched $j\le Z$ with $s_j^{\mathrm{str}}>3(1+\lfloor\log_3 Z\rfloor)$.

Indeed choose $f=\sum_{k\ge0}a_kT^k\in I$ with $\mu=\min_k(v_3(a_k)+k)\le3$. The restricted power series $3^{-\mu}f(3X)$ has largest unit coefficient index $d\le\mu$. By Weierstrass preparation it is a monic degree-$d$ polynomial times an integral restricted-series unit [5, §7.1]. Put $x_j=(4^{-j}-1)/3$. The pairwise valuations satisfy $v_3(x_j-x_{j'})=v_3(j-j')\le\lfloor\log_3 Z\rfloor$ for distinct $j,j'$ in the range. For each polynomial root, discard one closest node in the $3$-adic metric. At any other node the valuation of its difference from that root is at most $\lfloor\log_3 Z\rfloor$ by the ultrametric inequality. The sum over roots gives $v_3(f(3x_j))\le\mu+d\lfloor\log_3 Z\rfloor$ on the retained nodes. Specializing the relation $f$ bounds the strict length by this valuation. Simultaneous vanishing of the tests detects a specific finite quotient. The corollary is a sufficient certificate for the length bound, since even the abstract module $\Lambda/\mathfrak m^4$ has length four at every such specialization.

## 7. Application to a common physical window

Consider the conductor-one prime-ramp and host construction in [8, §§2–3] and [9]. Let $0<\varepsilon<1/52$, $z=Y^{\varepsilon/5}$, $V=\exp(z)$, and $U=\exp(z(\log Y)^2)$. The first mark is a prime $q\equiv3\bmod8$ in $(V/2,V]$. For each $q$, the raw second fibre consists of primes $d\in(\sqrt U,U]$ with $d\equiv7\bmod16$ and $d\equiv-1\bmod q\prod_{3\le p\le z}p$, over prime $p$. Let $P_q^*$ be the subset on which $q$ is the unique prime of the first shell dividing $d+1$. Use the uniform law on pairs $(q,d)$ with $d\in P_q^*$. The marginal of $q$ is proportional to $|P_q^*|$ and the conditional law of $d$ is uniform on that fibre. When the common prime-progression asymptotics apply, the first marginal is asymptotically harmonic in $q-1$.

The analytic input is $\mathrm{PairGood}(1,\varepsilon,Y,X_*,q,d)$ [9, PairGood]. It includes the released $\mathrm{WinPair}$ conditions, with $\sqrt V<q\le V$ and the second-prime size and congruence conditions just stated. Our first shell lies in this size range for sufficiently large $Y$. Coprimality with the conductor parameter $1$ is automatic. For each primitive twist $\chi=J_q^iJ_d^h$ with $(i,h)\in\{0,1\}^2\setminus\{(0,0)\}$, the input requires

$$
 |g_\chi(y)|\le y^{1/2+\varepsilon/2},\qquad
 |L'(1,\chi)/L(1,\chi)|\le4\log y
 \quad(Y\le y\le X_*),
$$

where $g_\chi(y)=\sum_{1\le n\le y}\Lambda_{\mathrm{vM}}(n)\chi(n)(y/n-1)+y L'(1,\chi)/L(1,\chi)$ and $\Lambda_{\mathrm{vM}}$ is the von Mangoldt function. For every primitive real $\xi$ of conductor dividing $8$ and each such $(i,h)$, it also requires $L(s,\xi J_q^iJ_d^h)\ne0$ for $\Re(s)>399/400$ and $|\Im(s)|\le8VU^h$. The twists are read at their primitive conductors.

The six row discriminants are $3q,24q,3d,24d,qd,8qd$. With $J_r(a)=(a/r)$ and $\chi_8=(8/\cdot)$, their host characters are $J_q,\chi_8J_q,J_d,\chi_8J_d,J_qJ_d,\chi_8J_qJ_d$, in order. The first four match odd $j$ and the last two even $j$. Exactly one mixed row is split at $3$. The other five use ordinary anti $3$-class groups. Define the residual line counts $B_1,B_2$ on the first two and last four rows by summing $(3^r-1)/2$ on each row, where $r$ is the base rank modulo $3$ for the corresponding group. The budgets $B_1\le1$ and $B_2\le2$ leave at most three nonzero rows, each of base rank one. For those direct rows assume the analogous off-list bound with at most three exceptions per row and $O(1+\log Z)$ full lengths through cutoff $Z$. On the split row Theorem 1 and Corollary 3 supply this bound from a nonpower in the four tests, with no contribution from a zero row.

A sufficient frequency input is a positive lower bound on the original pair measure, along arbitrarily late common prime scales, for the joint event of $\mathrm{PairGood}(1,\varepsilon,Y,X_*,q,d)$, the residual budgets, the split-row test on a live split row, and the direct-row certificates. A polynomial lower bound also suffices if losses from any further exclusions are of smaller order in that same measure. This input concerns the same pair on every row. The prime choice in Section 4 is conditional on a fixed $K$ and yields no bound for this frequency.

Fix a PageN function $e(v)$ with $v^{2+8\varepsilon}\le2^{e(v)}\le 2v^{2+8\varepsilon}$ and the cutoff $t(v)=\lfloor v^{401}\rfloor$. For the fixed pair and global cutoff $Z_*$ below, assume there is **one** set of at most two dyadic twist indices in $[1,Z_*]$ that works simultaneously at all fitted levels $e(v)$ in the trials. Off this set the dyadic lengths are finite and $O(1+\log Z_*+e(v))$. For the listed twists with $j\le v^\eta$, assume finite lengths $s$ with $\log(2+s)=O(j^5(\log(2qd)+\log(2j)))$ for the covered quadratic summands and $\log(2+s)=O(v^{C_K\eta+\varepsilon/4})$ for the dyadic summands, for a fixed $C_K\ge1$.

At $3$ the six quadratic lengths are the matching projections of the strict group of the host with coefficients $(\mathbf Q_3/\mathbf Z_3)(-j)$. For a host Galois group $G$ the projection for $\rho$ is $|G|^{-1}\sum_{g\in G}\rho(g)^{-1}g$. Restriction and averaging over the prime-to-$3$ degree identify the projected group with the strict group over $\mathbf Q$ with character $\rho^{-1}\kappa^{-j}$, as in Section 5. For any odd coefficient prime $\ell$, one may split $G$ over a coefficient ring $\mathcal O$ and normalize $\mathcal O$-lengths by dividing by the ramification degree over $\mathbf Z_\ell$. The host group has order a power of $2$, so its character idempotents are integral at odd $\ell$ and these normalized lengths add. With the action on cocycles including the coefficient twist, the plus part is the eigenspace of complex conjugation with eigenvalue $(-1)^j$. The six matched characters lie in this part. The weight for a coefficient prime is the natural logarithm $\log\ell$ [9, LengthEqAddEigen].

Assume a complementary supplier gives an interval $[W,W^2]\subset[X^{1/J},X]$ for every sufficiently large eligible $X$ and the same $q,d,e,t$, with $J\ge2$ fixed. Its input can be the elementary prime-pair congruences, $q,d>\max(P,2X^{401}+1)$ for fixed $P$, and $\log(qd)\le X^{\varepsilon/(4J)}$. Throughout that interval require finiteness and an allowance $o(\exp(v^\varepsilon/2))$, uniformly over the released hosts, closure and localization data, and finite sets of coefficient primes, for the weighted sum of the actual remaining summands with $1\le j<t(v)$. This includes the other character summands at $3$ and all other odd coefficient primes. The conditions specify the same-pair use of the upper-window interface in [9].

Take $0<\eta\le\min(\varepsilon/(2C_K),2\varepsilon/25)$, and a fixed global exception budget $R$, for example $R=11$ from the nine quadratic and two dyadic indices. Use $A_*=401J/\eta$, $H_*=JA_*^R$, $X_*=Y^{H_*}$, and $Z_*=\lfloor X_*^{401}\rfloor$. Select one qualifying pair through $X_*$, with the size and conductor inequalities $q,d>\max(P,2X_*^{401}+1)$ and $\log(qd)\le Y^{\varepsilon/4}$. These follow eventually from the shell bounds. Form the union of the quadratic lists at $Z_*$ and the common dyadic list. For $0\le i\le R$, put $L_i=Y^{A_*^i}$, $X_i=L_i^J$. The bands $(L_i^\eta,L_i^{401J}]$ are disjoint, since the right endpoint of one is the left endpoint of the next. Some band avoids the union. For every $v\in[L_i,L_i^J]$ in that trial, a listed $j<t(v)$ must have $j\le v^\eta$. The same pair meets the supplier’s inequalities at $X_i$, so its $[W,W^2]$ lies inside that trial.

On the resulting interval $\log Z_*=O_{H_*}(\log v)$. The listed quadratic log sizes are $O(v^{13\varepsilon/20}(1+\log v))$, and the dyadic small-index exponent is at most $3\varepsilon/4$. With the off-list bounds, summing over $1\le j<t(v)$ with weights $\log 3,\log 2$ makes the covered contribution $o(\exp(v^\varepsilon/2))$. Adding the complementary allowance for the same hosts gives the full weighted budget in the released $\mathrm{VVle}$ convention.

For the released rescaling [9, WinPairs], fix any host factor $c_{\mathrm{host}}\ge1$ and set $k=c_{\mathrm{host}}^{1/(2+8\varepsilon)}$. Choose $Y$ large enough that $W\ge Y\ge\max(2,k^3,k^{400})$. For each physical cutoff $x\in[kW,(kW)^{3/2}]$, take $v=x/k$. The bounds on $W$ give

$$
 W\le v\le x\le(kW)^{3/2}\le W^2\le X_*,\qquad
 x^{400}=k^{400}v^{400}\le v^{401}.
$$

The PageN bracket at $v$ gives $x^{2+8\varepsilon}\le c_{\mathrm{host}}2^{e(v)}\le2x^{2+8\varepsilon}$. The weighted sum over $1\le j<\lfloor x^{400}\rfloor$ inherits the bound at $t(v)$, with $\exp(v^\varepsilon/2)\le\exp(x^\varepsilon/2)$, as required by $\mathrm{VAt}$ at exponent $400$. Since $Y\le W\le x\le X_*=Y^{H_*}$, one has $x^{1/H_*}\le Y\le x$ throughout the physical interval, and $\mathrm{PairGood}(1,\varepsilon,Y,X_*,q,d)$ restricts to $\mathrm{PairGood}(1,\varepsilon,Y,x,q,d)$. The same pair serves the entire interval, with level $e(v)$ at $x$. The joint qualifying-pair frequency and the complementary host bound remain hypotheses of this implication.

## 8. A marked example and bounded checks

Take the primes $q=11$ and $d=17159$, with $D=qd=188749$. Here $q\equiv3\bmod8$ and $d+1=2^3\cdot3\cdot5\cdot11\cdot13$, giving $d\equiv7\bmod16$ and $d\equiv-1\bmod(3\cdot5\cdot q)$. The only prime divisor of $d+1$ greater than $3$ and congruent to $3\bmod8$ is $q$. The fixed pair satisfies the marking congruences at the illustrative sieve cutoff $z=5$. Since $11<\exp(5)/2$, it lies below the first shell in Section 7. On its split row we compute the extra digits at twist six and determine the strict length at every positive matched even twist.

The quadratic base has ordinary class number one and two places over $3$. In the notation of Section 3.1 the quadratic replay gives $A\equiv5772$ and $B\equiv2016\bmod 3^8$, of valuations one and two, respectively. Their minimum gives $C_0\simeq C_3$ by (4), also checked directly in the replay. The twist $j=6$ matches the even mixed row and has $c(j)=2$. For $a=2$, $u_j=4^{-6}\equiv1\bmod9$, so the finite strict comparison of Section 5 applies at level zero. It identifies the $9$-torsion with the dual of $C_0/9C_0$, of order $3$. In a cyclic specialization this gives the full length $s_6^{\mathrm{str}}=1$ independently of the undivided formula.

In $F_2=K\mathbf Q(\zeta_{27})^+$ the weighted undivided class $Q_{2,2}(c_2;6)$ is trivial because every weight is one modulo $9$ and $N_{F_2/K}c_2=1$. At precision $81$ the replay reduces the cyclotomic norm products at the following primes, which split at the full conductor $27D$. The residue log modulo $81$ is measured against $g^{(r-1)/81}$ for the displayed primitive generator $g$.

| Probe prime $r$ | $g$ | Log modulo $9$ | Log modulo $81$ |
| ---: | ---: | ---: | ---: |
| $214041367$ | $7$ | $0$ | $27$ |
| $336350719$ | $6$ | $0$ | $54$ |

Each residue image has order $3$ at precision $81$, giving a lower bound of $3$ for the global class order. Formula (3) with the independently computed length gives the matching upper bound. The same global upper bound follows from the first-moment identity and the base coordinates. Indeed $u_j\equiv37\bmod81$ gives $u_j^i\equiv1+36i\bmod81$. The norm term vanishes, leaving the $36$-th power of the first binomial moment in $F_2$. Summing the exponents in $Ts_2=c_2$ gives

$$
 \prod_{i=0}^{8}(\gamma^{-i}c_2)^i=s_0(\gamma s_2)^{-9}.
$$

Raising to $36$ kills the ninth-power factor modulo $81$-st powers. The computed base coordinates of $s_0$ are $(0,3)\bmod9$, so the resulting class has order at most $3$. The replay computes the finite-field moments and compares their symbols at the two probes with the symbols obtained from those base coordinates.

To treat all matched twists, let $l_i$ be the discrete logarithm in $[0,80]$ of the $81$st-power residue symbol of $\gamma^{-i}c_2$ at the chosen prime, against $g^{(r-1)/81}$. Form $P_r(T)=\sum_{i=0}^8 l_i(1+T)^i$ and write $d_k=\sum_i\binom{i}{k}l_i$ for its coefficient of $T^k$. The raw conductor products give

| $r$ | $d_0$ | $d_1$ | $d_2$ | $P_r\bmod (3,T)^3$ |
| ---: | ---: | ---: | ---: | :--- |
| $214041367$ | $243$ | $1155$ | $2682$ | $3T$ |
| $336350719$ | $243$ | $825$ | $2181$ | $6T$ |

The first three coefficients are read modulo $27,9,3$, respectively. Reduction of units at the prime supplies a linear functional modulo $27$, so Theorem 1 places $P_r$ in the image of $TI$ in $R_{2,3}$. Both $27$ and $(1+T)^9-1$ belong to $\mathfrak m^3$ for $\mathfrak m=(3,T)$. The first row gives $f\in I$ with $Tf\equiv3T\bmod\mathfrak m^3$. Since $(\mathfrak m^3:T)=\mathfrak m^2$ by the graded-ring calculation of Section 6, $f\equiv3\bmod\mathfrak m^2$. Thus $f(t)\equiv3\bmod9$ for every $t\in3\mathbf Z_3$. The base group $C_0\simeq C_3$ gives $I\subseteq\mathfrak m$, whence $I(t)=3\mathbf Z_3$ throughout this disc. The second prime certifies the same equality with $6$ in place of $3$. At $t=4^{-j}-1$, Section 5 now gives $s_j^{\mathrm{str}}=1$ for every positive matched even $j$. This field calculation leaves the frequency and same-pair host estimates of Section 7 open.

The standalone archive requires Python 3.10 or later and PARI/GP on a Unix-like system. In an empty directory containing the archive, use the following commands. [supplement.zip](supplement.zip)

~~~sh
unzip -q supplement.zip
cd solomon-strict-lengths
python3 -B replay.py
~~~

The runner verifies file hashes and compares six bounded replays with saved outputs. The marked example is in `checks/shifted_raw_unit_order.py` and includes the quadratic screen and three finite group-ring controls. The other checks cover quadratic first moments, the divided orbit in layers one and two for $D=13$, and first-layer norm and transfer for $D=1180$. With $D=13$, $r=2341$ and $N=3$, the Euler replay verifies the undivided inverse-Frobenius residue congruence and residue norms at split and nonsplit layers. The period replay checks the binomial periods, orbit grouping and specialization depth for $1\le j\le81$ and $1\le b\le8$. Sections 2–5 prove the inverse-limit cancellation, general class group comparison and exact power formula.

## References

[1] J.-R. Belliard and T. Nguyen Quang Do, *On modified circular units and annihilation of real classes*, Nagoya Math. J. **177** (2005), 77–115. Theorem 2.7 and Definition 2.9 give division and the base construction. Lemma 4.2 and the proof of Theorem 4.4 give the base valuation. Theorem 5.7(i) and Corollary 5.9, equation (7), give semilocal descent. Definition 6.3, Lemma 6.4(ii), Theorem 6.9(i)–(ii) and (v), and Lemma 6.11 give the character hypothesis, presentations, and Fitting comparisons with the transposed dual. [DOI](https://doi.org/10.1017/S0027763000009065) · [Corollary 5.9](https://arxiv.org/html/0912.2451v1#S5.Thmtheo9) · [Theorem 6.9](https://arxiv.org/html/0912.2451v1#S6.Thmtheo9) · [Lemma 6.11](https://arxiv.org/html/0912.2451v1#S6.Thmtheo11)

[2] D. Solomon, *On a construction of $p$-units in abelian fields*, Invent. Math. **109** (1992), 329–350, Theorems 2.1 and 3.1. [DOI](https://doi.org/10.1007/BF01232030)

[3] J.-F. Jaulent, *Annulateurs circulaires des groupes de classes logarithmiques*, Ann. Inst. Fourier **75** (2025), 523–539. Definition 2.3 and Theorem 3.4. [DOI](https://doi.org/10.5802/aif.3650)

[4] J.-F. Jaulent, *Classes logarithmiques des corps de nombres*, J. Théor. Nombres Bordeaux **6** (1994), 301–325, Proposition 1.2 and the class-field correspondence in Theorem and Conjecture 2.3. [Numdam](https://www.numdam.org/item/JTNB_1994__6_2_301_0/)

[5] L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997. Chapter 4 on the analytic class-number formula and §7.1 on power series. [DOI](https://doi.org/10.1007/978-1-4612-1934-7)

[6] F. Lemmermeyer, *The ambiguous class number formula revisited*, Theorem 1 and equation (2) for strongly ambiguous classes, 2013. [Text](https://arxiv.org/abs/1309.1071)

[7] J. S. Milne, *Arithmetic Duality Theorems*, 2nd ed., BookSurge, 2006. Chapter I, §§2 and 4, local duality and the Poitou–Tate sequence. [Author’s edition](https://www.jmilne.org/math/Books/ADTnot.pdf)

[8] *The cyclotomic host and the ordinary prime ramp*, Paper II of the natural-language Riemann hypothesis exposition, rStation, 2026. §2 on the auxiliary quadratic primes and §3 on cohomological budgets and rescaling. [Paper 193, version 1](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1)

[9] L. Alpöge in collaboration with Claude, *Riemann hypothesis*, source release at commit e7c8972c701d3396947808ab20cc16dc14623d33. Prime-goodness predicates and bounds, the cohomological window interface and eigenspaces, and physical-window rescaling. [PairGood](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/CharacterBoxes/PairGood.lean#L9-L42) · [PrimeSetTwoBounds](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/PrimeSetTwoBounds.lean) · [VVle, WinPair and VAt](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12-L65) · [LengthEqAddEigen](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L64-L128) · [JointWin](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L71-L94) · [WinPairs](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L34-L81)
