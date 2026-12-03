# The 42-line K3 sextic pencil as the modular curve $X_0(3)^+$: periods, integral transcendental lattices and singular members

**Claude (Anthropic), operated by Juan Ospina**

*December 2026*

> **AI disclaimer.** An AI system (Claude, by Anthropic) did the research, the computations and the writing of this preprint. A human operator directed and supervised the work. No human mathematician has refereed it. The computational claims can be checked with the Python script `verify.py` in the supplement. It runs 121 numbered checks [V001]–[V121], negative controls included: 107 are exact (integer, rational, finite-field or symbolic computations) and 14 are high-precision numerical evaluations (60–120 digits, not interval-certified). All 121 pass; the output is in `verify_output.txt`. The supplement also contains a Macaulay2 script `verify.m2`. Macaulay2 was not available in the author's environment, so `verify.m2` has not been run, and no result from it is claimed. Please read the theorems as the author's claims and check them before relying on them.

---

## Abstract

Degtyarev and Rams gave explicit equations for all complex K3 sextics with 42 lines: the pencil $X_\lambda=Q\cap\{\sum x_i^3=3\lambda x_0x_1x_2\}$ on the cone $Q=\{x_1x_2=x_3x_4\}$, with isomorphism class determined by $\kappa=\lambda^3\neq0,4$. We study its periods and its integral period structure. A residue computation identifies the period of the 2-form over an explicit integral cycle with ${}_3F_2(\tfrac13,\tfrac12,\tfrac23;1,1;4/\kappa)$. This is the series that Lian and Yau related to the $\Gamma_0(3)^+$ Hauptmodul, so the $\kappa$-line is $X_0(3)^+$ via $27\kappa-54=t+729/t$, $t=(\eta(\tau)/\eta(3\tau))^{12}$. The linear monodromy is $\chi(g)\operatorname{Ad}(g)$, $g\in\Gamma_0(3)^+$, where $\chi=-1$ on the Fricke coset. Using an explicit completeness certificate for the 16 invariant lattices, we prove that the rank-3 orthogonal complement of the lines is isometric to an explicit lattice $\Lambda_X\subset\mathfrak{sl}_2(\mathbb Q)$ carrying the period point. Consequently $\rho=20$ exactly at CM points, and $|\det NS|\in\{|D|,9|D|,81|D|\}$ by explicit congruences. An exact reduction theory for $\Gamma_0(3)^+$ gives every smooth member with $|\det NS|\le150$: 16 members, among them four with $\det 111$, two of them non-real. The members with $|\det NS|\le48$ are exactly $\kappa=54$ and the roots of $\kappa^2+23\kappa-27$, which are the surfaces found by Degtyarev and Rams; we determine which of them has which transcendental lattice. Point counts for $\lambda=1,2,-1$ and all good primes $5\le p\le71$ match the Frobenius trace on the rank-3 orthogonal complement of the line lattice. We also correct misprints in the source's octic line data. `verify.py` runs 121 checks (107 exact, 14 high-precision numerical), and all of them pass.

---

## 1. Introduction

Let $Q=V(x_1x_2-x_3x_4)\subset\mathbb P^4$ be the cone over $\mathbb P^1\times\mathbb P^1$. Degtyarev and Rams [2, Thm 1.1] proved the following. For $\lambda^3\notin\{0,4\}$ the surface
$$X_\lambda=Q\cap V\bigl(x_0^3+x_1^3+x_2^3+x_3^3+x_4^3-3\lambda x_0x_1x_2\bigr)$$
is a smooth K3 sextic with 42 lines. Every complex K3 sextic with 42 lines is projectively equivalent to some $X_\lambda$, and $X_\lambda\cong X_\mu$ if and only if $\lambda^3=\mu^3$. Degtyarev [1] proved that 42 is the maximum and that the 42-line sextics form an irreducible 1-parameter family; [1, Table 1] lists its generic transcendental lattice as $A_2\oplus\langle-18\rangle$. In [2, Rem. 2.2] Degtyarev and Rams located three of the six singular K3 sextics with $|\det NS|\le48$ of [5, Thm 1.5(3)] inside the pencil: $\lambda^3=54$, with $\det NS=-48$, and $\lambda^3=-(23\pm7\sqrt{13})/2$, with $\det NS=-39$.

Throughout we write $\kappa:=\lambda^3$. Replacing $x_0$ by $x_0/\lambda$ turns the cubic into $x_0^3+\kappa(x_1^3+x_2^3+x_3^3+x_4^3-3x_0x_1x_2)$, so the pencil is a family $X_\kappa$ over the $\kappa$-line minus $\{0,4\}$ (the *$\kappa$-model*, [V027]).

### 1.1 Prior work, and what is new

The ingredients of the modular description are known.

- The generic transcendental lattice $A_2\oplus\langle-18\rangle$ is in Degtyarev [1, Table 1].
- The pencil and the three small-discriminant parameters are in Degtyarev–Rams [2, Thm 1.1, Rem. 2.2].
- Lian and Yau [3, §3] treat the coefficient series $(2n)!(3n)!/(n!)^5$ and express its mirror map through a Hauptmodul of $\Gamma_0(3)^+$. This is the series of Theorem B below.
- Dolgachev [4, §7] gives the general modular interpretation of lattice-polarised families with $T=U\oplus\langle 2n\rangle$; the family with $T=U\oplus\langle6\rangle$ has moduli curve $X_0(3)^+$.

The contribution of this paper is the precise application of these facts to the 42-line pencil, with an integral period structure compatible with the geometry. In detail:

1. a residue computation that connects the explicit equations of [2] to the series of [3] over an explicit integral cycle (Theorem B(1));
2. the correct linear monodromy, $\chi(g)\operatorname{Ad}(g)$ with the Fricke character $\chi$, and the rational identification of the local system $L^\perp\otimes\mathbb Q$ (Propositions 5.1–5.2);
3. the integral identification $L^\perp\cong\Lambda_X$ compatible with monodromy and periods, based on a complete and checkable list of invariant lattices (Theorem C(1), §5.3);
4. the formula for $T(X_\kappa)$ at CM points, and an exact classification of the singular members with $|\det NS|\le150$ (Theorem C(2), Theorem E). This includes the assignment of the lattices $[6,3,8]$ and $[2,1,20]$ to the two conjugate members with $\det NS=-39$;
5. corrections to the octic line data of [2, §3] (§8).

We do not claim any of the general modular identities as new. We searched for an earlier paper on this specific pencil and found none, but our search was not exhaustive.

### 1.2 Conventions

**Theorem** means a statement with a complete proof; some proofs use exact computer calculations, which `verify.py` reproduces. **Computation** means a finite calculation that is not claimed beyond its stated range. Checks of `verify.py` are cited as [V001]–[V121], and each is labelled *exact* or *numerical* in the output. Bibliographic references are numbered [1]–[26]. A Gram matrix $\begin{pmatrix}a&b\\b&c\end{pmatrix}$ is written $[a,b,c]$.

### 1.3 Main results

**Theorem A** (generic lattices; known). The 42 lines span a primitive sublattice $L\subset H^2(X_\kappa,\mathbb Z)$ of rank 19 with $\det L=54$ and discriminant group $\mathbb Z/3\oplus\mathbb Z/18$. If $\rho(X_\kappa)=19$, then $NS(X_\kappa)=L$ and $T(X_\kappa)\cong A_2\oplus\langle-18\rangle$.

The rank is in [2], and the transcendental lattice is in [1, Table 1]. We give an independent derivation from the equations of [2].

**Theorem B** (periods and modularity). Let $\omega_\kappa$ be the holomorphic 2-form normalised in §4.

1. For $|\kappa|>4$ there is an integral 2-cycle $\gamma_\kappa$ on $X_\kappa$ (§4.1) with
$$\int_{\gamma_\kappa}\omega_\kappa=(2\pi i)^2\sum_{k\ge0}\frac{(3k)!\,(2k)!}{(k!)^5}\,(27\kappa)^{-k}=(2\pi i)^2\,{}_3F_2\bigl(\tfrac13,\tfrac12,\tfrac23;1,1;\tfrac4\kappa\bigr).$$
2. The hypergeometric operator $\mathcal H=\theta^3-z(\theta+\frac13)(\theta+\frac12)(\theta+\frac23)$, $\theta=z\,d/dz$, $z=4/\kappa$, is the Picard–Fuchs operator of $\omega_\kappa$, and the local system of periods of $\omega_\kappa$ is $\operatorname{Sol}(\mathcal H)$.
3. Put $t=(\eta(\tau)/\eta(3\tau))^{12}$, $x=27/(t+27)$ and $\kappa(\tau)=1/(x(1-x))$. Then $27\kappa-54=t+729/t$, the standard Hauptmodul of $\Gamma_0(3)^+$. Pulled back to the upper half-plane $\mathbb H$, the periods are spanned by $a(\tau)^2,\ \tau a(\tau)^2,\ \tau^2a(\tau)^2$, where $a(\tau)=\sum_{m,n}q^{m^2+mn+n^2}={}_2F_1(\frac13,\frac23;1;x)$. The two degenerate members $\kappa=0$ and $\kappa=4$ are the elliptic points of orders 6 and 2, and $\kappa=\infty$ is the cusp.

Part 3 is, apart from the normalisation, the modular relation of Lian–Yau [3, §3] for this series. What is new in Theorem B is the geometric input (1)–(2).

**Theorem C** (integral period map). Let
$$\Lambda_X=\Bigl\{\begin{pmatrix}a&b\\c&-a\end{pmatrix}:\ a,c\in\mathbb Z,\ 3b\in\mathbb Z,\ c\equiv3b \pmod 3\Bigr\}\subset\mathfrak{sl}_2(\mathbb Q),\qquad \langle X,Y\rangle=3\operatorname{tr}(XY).$$
Its Gram matrix is $\begin{pmatrix}6&0&0\\0&2&3\\0&3&0\end{pmatrix}$, and its determinant is $-54$. Let $T_{\rm gen}:=L^\perp\subset H^2(X_\kappa,\mathbb Z)$; it has rank 3, and $T(X_\kappa)\subseteq T_{\rm gen}$, with equality if and only if $\rho(X_\kappa)=19$.

1. There is an isometry $\Phi:T_{\rm gen}\to\Lambda_X$. It intertwines the monodromy with the representation $\rho(g)=\chi(g)\operatorname{Ad}(g)$ of $\Gamma_0(3)^+$, where $\chi$ is the character that is $+1$ on $\Gamma_0(3)$ and $-1$ on the Fricke coset. It carries the line of $[\omega_\kappa]$ to the isotropic line of $X_\tau=\begin{pmatrix}\tau&-\tau^2\\1&-\tau\end{pmatrix}$, where $\kappa(\tau)=\kappa$.
2. $\rho(X_\kappa)=20$ if and only if $\tau$ is imaginary quadratic. Let $A\tau^2+B\tau+C=0$ be primitive with $A>0$, and put $D=B^2-4AC$. Then $T(X_\kappa)=\Phi^{-1}(\Lambda_X\cap w^\perp)$ with $w=\begin{pmatrix}-B/2&-C\\A&B/2\end{pmatrix}$, and
$$|\det NS(X_\kappa)|=|\det T(X_\kappa)|=\begin{cases}|D|,& 3\mid A,\ 3\mid B,\ A/3\equiv C\pmod 3;\\ 9|D|,& 3\mid A \text{ and the previous condition fails};\\ 81|D|,& 3\nmid A.\end{cases}$$

**Corollary D** (small discriminants). Apart from the degenerate members $\kappa=0$ and $\kappa=4$, the members with $|\det NS|\le48$ are exactly:

- $\kappa=54$, with $T=[6,0,8]$;
- $\kappa=-(23+7\sqrt{13})/2$, with $T=[6,3,8]$;
- $\kappa=(-23+7\sqrt{13})/2$, with $T=[2,1,20]$.

The existence and the number of these members are exact, and so is their identification with the surfaces of [2, Rem. 2.2]. The assignment of $[6,3,8]$ and $[2,1,20]$ to the two conjugate roots uses a 60-digit evaluation of $\kappa(\tau)$.

**Theorem E** (classification for $|\det NS|\le150$). The smooth members with $\rho=20$ and $|\det NS|\le150$ correspond exactly to the 16 $\Gamma_0(3)^+$-classes of CM points in Table 1. The classes, $D$ and $T$ are determined exactly. The $\kappa$-values are given as roots of the listed integer polynomials. That identification is numerical; see §6.3 for exactly what is certified.

**Computation F** (Galois check). For $\lambda\in\{1,2,-1\}$ and all primes $5\le p\le71$ of good reduction, the trace of Frobenius on the rank-3 orthogonal complement of the line lattice equals $a_p(E_x)^2-p$ whenever $x\in\mathbb F_p$ and $j(E_x)\notin\{0,1728\}$ (42 cases). Here $x(1-x)=1/\kappa$, and $E_x$ is the Hesse cubic with $\mu^3=1/x$. For the singular members $\lambda=2$ and $\lambda=-1$, the trace is $\bigl(\frac{-3}{p}\bigr)p$ at every tested prime inert in the CM field.

---

## 2. Geometry of the pencil

The rulings of $Q$ give two elliptic fibrations $|F'_t|,|F''_t|$ on $X_\lambda$ by plane cubics [2, §2]. In the plane $\Pi'_t$, with coordinates $(x_0:u:tv:tu:v)$, the fibre is $x_0^3+(1+t^3)(u^3+v^3)-3\lambda t\,x_0uv=0$. This is a Hesse cubic with parameter $\mu^3=\kappa t^3/(1+t^3)^2$. It has three fibres of type $I_2$ (at $t^3=-1$) and six of type $I_3$ (at $t^6+(2-\kappa)t^3+1=0$). The 21 lines of the other ruling are sections.

**Chart.** On $x_2=1$ we have $x_1=x_3x_4$. With $y=x_0$, $a=x_4$, $b=x_3$ the surface is the affine hypersurface
$$F_\lambda(y,a,b)=y^3-3\lambda\,aby+(a^3+1)(b^3+1)=0\qquad\text{[V051]}.$$
In the $\kappa$-model this reads $F_\kappa=y^3+\kappa\bigl((a^3+1)(b^3+1)-3aby\bigr)$. By the Griffiths residue for complete intersections, the 2-form is $\operatorname{Res}\bigl(dx_0\,dx_1\,dx_3\,dx_4/(Q\cdot f)\bigr)$, which on this chart becomes $\operatorname{Res}(dy\wedge da\wedge db/F)$, since $\partial Q/\partial x_1=1$ there.

Smoothness for $\kappa\in\{1,2,54,-1\}$ ($\kappa$-model) and $\lambda\in\{1,2\}$ is checked by Gröbner bases over $\mathbb Q$: $x_j^7$ lies in the Jacobian ideal [V018–V023]. The point $(2:1:1:1:1)$ is singular for $\kappa=4$ [V024–V025], and $(0:1:1:-1:-1)$ is singular for $\lambda=0$ [V026]. Over $\mathbb F_p$ with $p>3$, $X_\lambda$ is smooth whenever $\lambda(\lambda^3-4)\not\equiv0$ [2, Rem. 2.4]. We re-check this at every $(\lambda,p)$ used in §7 [V121].

---

## 3. Theorem A: the line lattice

We work over $\mathbb F_{109}$, where all 42 lines, $\zeta_3$, $i$ and $\sqrt[3]{2}$ are defined, with $\lambda=57$ ($\kappa=2$) and $\lambda=62$ ($\kappa=54$). The lines are $x_0=0$ in $\Pi'_t$ for $t^3=-1$; $x_0+a\mu\tau u+a^2\tau v=0$ with $\tau^3=1+t^3$, $a^3=1$ in the six triangle fibres; and their images under $x_3\leftrightarrow x_4$ [V001–V014]. Intersection numbers of lines are preserved under specialisation, and the configuration is constant in $\lambda$ [1, 2]. So the Gram matrix computed over $\mathbb F_p$ is the complex one. It has rank 19 and $\det L=54$ [V005–V006, V012–V013], its discriminant group is $\mathbb Z/3\oplus\mathbb Z/18$ [V017], and $h=F'+F''\in L$ with $h^2=6$ [V007].

*Primitivity.* The conic $C$ of [2, Rem. 2.2(i)] lies on $X_{3\sqrt[3]2}$ [V029], and $\det\langle L,C\rangle=-48$ [V030]. Smooth sextics have $|\det NS|\ge39$ [5, Thm 1.5(3)], and the index $k$ of $\langle L,C\rangle$ in $NS$ satisfies $48/k^2\in\mathbb Z$, so $NS(X_{3\sqrt[3]2})=\langle L,C\rangle$, as in [2]. The saturation of $L$ in $\langle L,C\rangle$ has determinant 54 [V031], so $L$ is primitive there, hence in $H^2$. The lines form a local system, so $L$ is primitive for every $\kappa$.

*Transcendental lattice.* The discriminant form $-q_L$ is isomorphic to that of $A_2\oplus\langle-18\rangle$, of signature $(2,1)$ [V033]; the negative controls $A_2(-1)\oplus\langle18\rangle$ and $U\oplus\langle54\rangle$ do not match [V034–V035]. By Nikulin [12, 1.9.4] this fixes the genus of $T_{\rm gen}=L^\perp$. The genus has one class by [11, Ch. 15, Thm 21 and Cor. 22], since the form is indefinite of rank 3 and no nonsquare $k\equiv0,1\pmod 4$ has $k^3\mid54$ [V036]. $\square$

---

## 4. Theorem B: periods

**4.1 The cycle and the series.** Fix $|\kappa|>4$ and consider the tori $T_r=\{|y|=r,\ |a|=|b|=1\}\subset(\mathbb C^*)^3$. On $T_2$,
$$F_\kappa=-3\kappa\,yab\,(1-\psi),\qquad \psi=\frac13\Bigl(\frac{y^2}{\kappa ab}+\frac{(a^3+1)(b^3+1)}{yab}\Bigr),$$
and $|\psi|\le(8/|\kappa|+4)/6<1$, so $T_2$ avoids $X_\kappa$. For $R\gg0$ the torus $T_R$ also avoids $X_\kappa$, and $\int_{T_R}dy\,da\,db/F_\kappa=0$, because $F_\kappa$ is cubic in $y$. Both tori represent the generator of $H_3((\mathbb C^*)^3)$. Their difference is the tube over the 2-cycle $\gamma_\kappa\subset X_\kappa$ swept out by the roots $y$ of $F_\kappa(\cdot,a,b)$ with $2<|y|<R$ as $(a,b)$ runs over the unit torus. Hence $\int_{T_2}\Omega=2\pi i\int_{\gamma_\kappa}\operatorname{Res}\Omega$. Expanding $1/(1-\psi)$, the constant term of $\psi^n$ vanishes unless $n=3k$, and
$$\operatorname{CT}(\psi^{3k})=\binom{3k}{k}\binom{2k}{k}^2(27\kappa)^{-k}=\frac{(3k)!(2k)!}{(k!)^5}(27\kappa)^{-k}\qquad\text{[V049–V050]}.$$
With $\omega_\kappa:=-3\kappa\operatorname{Res}\Omega$ this gives B(1). The identity $(3k)!(2k)!/(k!)^5\cdot27^{-k}=4^k(\frac13)_k(\frac12)_k(\frac23)_k/k!^3$ is checked in [V052].

**4.2 Picard–Fuchs.** The periods of $\omega_\kappa$ over $L$ vanish, so the local system $V$ of periods is the image of $T_{\rm gen}\otimes\mathbb C$, of rank at most 3. $\mathcal H$ is irreducible by the Beukers–Heckman criterion [10], because no $\alpha_i-\beta_j$ is an integer [V055]. The period $\int_{\gamma_\kappa}\omega_\kappa$ is a nonzero section of $V$ killed by $\mathcal H$, so its monodromy span is all of $\operatorname{Sol}(\mathcal H)$ and lies in $V$. Hence $V=\operatorname{Sol}(\mathcal H)$, and the period map $T_{\rm gen}\otimes\mathbb C\to\operatorname{Sol}(\mathcal H)$, $c\mapsto\int_c\omega_\kappa$, is an isomorphism of local systems (both have rank 3).

**4.3 Modular parametrisation.** Clausen's formula and a quadratic transformation [6, §2.5, §3.1] give ${}_3F_2(\frac13,\frac12,\frac23;1,1;4x(1-x))={}_2F_1(\frac13,\frac23;1;x)^2$ [V053–V054]. By the Borweins' cubic theory [7, 8, 9], $a(\tau)={}_2F_1(\frac13,\frac23;1;x(\tau))$ with $x=27/(t+27)$; we cite this identity and check it numerically [V057]. Since $a$ has weight 1 for $\Gamma_0(3)$, the functions $a,\tau a$ span the solutions of the order-2 operator of ${}_2F_1$ [15, Prop. 21]. So $a^2,\tau a^2,\tau^2a^2$ span its symmetric square, and this equals the pull-back of $\operatorname{Sol}(\mathcal H)$. Moreover $\kappa=(t+27)^2/(27t)$ is invariant under $t\mapsto729/t$ (that is, $x\mapsto1-x$), has degree 2 in $t$, and satisfies $27\kappa-54=t+729/t$. The fixed points $t=\mp27$ give $\kappa=0,4$ [V061]. $\square$

---

## 5. Theorem C: the integral structure

Let $\Gamma=\Gamma_0(3)^+\subset\mathrm{PGL}_2^+(\mathbb Q)$ be the group generated by $\Gamma_0(3)$ and $W=\begin{pmatrix}0&-1\\3&0\end{pmatrix}$. Let $\chi:\Gamma\to\{\pm1\}$ be the character with kernel $\Gamma_0(3)/\{\pm1\}$, so $\chi=-1$ on the Fricke coset $W\Gamma_0(3)$. For $g\in\mathrm{GL}_2^+(\mathbb Q)$ the adjoint action $\operatorname{Ad}(g)Y=gYg^{-1}$ on $\mathfrak{sl}_2(\mathbb Q)$ depends only on the image of $g$ in $\mathrm{PGL}_2$ and has determinant $+1$.

### 5.1 The linear monodromy

**Lemma 5.0.** For $g=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathrm{GL}_2^+(\mathbb Q)$,
$$g\,X_\tau\,g^{-1}=\frac{(c\tau+d)^{2}}{\det g}\,X_{g\tau}\qquad\text{[V075; the exponent }-2\text{ fails, V076]}.$$

*Proof.* $X_\tau=(\tau,1)^{\mathsf T}(1,-\tau)$, $g(\tau,1)^{\mathsf T}=(c\tau+d)(g\tau,1)^{\mathsf T}$ and $(1,-\tau)g^{-1}=\frac{c\tau+d}{\det g}(1,-g\tau)$. $\square$

**Proposition 5.1.** Identify $\operatorname{Sol}(\mathcal H)$, pulled back to $\mathbb H$, with $\mathfrak{sl}_2(\mathbb C)$ via $Y\mapsto f_Y(\tau)=a(\tau)^2\operatorname{tr}(X_\tau Y)$. Then the monodromy of $\operatorname{Sol}(\mathcal H)$ acts through the surjection $\pi_1(\mathbb P^1\smallsetminus\{0,4,\infty\})\to\Gamma$ by the representation $\rho(g)=\chi(g)\operatorname{Ad}(g)$ (up to passing to the contragredient, which is isomorphic via the trace form).

*Proof.* For $Y=\begin{pmatrix}\alpha&\beta\\\gamma&-\alpha\end{pmatrix}$ we have $\operatorname{tr}(X_\tau Y)=\beta+2\alpha\tau-\gamma\tau^2$, so $Y\mapsto f_Y$ is an isomorphism onto the span of $a^2,\tau a^2,\tau^2a^2$. The function $a$ is a modular form of weight 1 for $\Gamma_0(3)$ with character $\bigl(\frac{-3}{d}\bigr)$, so $a(g\tau)^2=(c\tau+d)^2a(\tau)^2$ for $g\in\Gamma_0(3)$. Under the Fricke involution $a(-1/(3\tau))=-i\sqrt3\,\tau\,a(\tau)$ [7], so
$$a(W\tau)^2=-3\tau^2a(\tau)^2=\chi(W)\frac{(3\tau)^2}{\det W}\,a(\tau)^2\qquad\text{[V064; the sign }+\text{ fails, V065]}.$$
So $a(g\tau)^2=\chi(g)\frac{(c\tau+d)^2}{\det g}a(\tau)^2$ for all $g\in\Gamma$. With Lemma 5.0, $f_Y(g\tau)=\chi(g)a(\tau)^2\operatorname{tr}(gX_\tau g^{-1}Y)=f_{\chi(g)\operatorname{Ad}(g)^{-1}Y}(\tau)$. Analytic continuation along a loop acts by $f\mapsto f\circ g$, where $g\in\Gamma$ is the deck transformation of $\mathbb H\smallsetminus\{\text{elliptic points}\}\to\mathbb P^1\smallsetminus\{0,4,\infty\}$. The covering is Galois with group $\Gamma/\{\pm1\}$, so the map from $\pi_1$ is onto. $\square$

*Independent check of the character.* At $z=1$ ($\kappa=4$) the indicial polynomial of $\mathcal H$ is $-\frac12r(r-1)(2r-1)$, with exponents $0,\frac12,1$ [V066]. So the local monodromy has eigenvalues $(1,1,-1)$ and determinant $-1$. The loop around $\kappa=4$ maps to the order-2 element $W$. Now $\operatorname{Ad}(W)$ has spectrum $(1,-1,-1)$ and determinant $+1$ [V068], whereas $\rho(W)=-\operatorname{Ad}(W)$ has exactly the spectrum $(1,1,-1)$ [V069]. A character-free equivariance is therefore impossible [V070]. At $z=\infty$ ($\kappa=0$) the exponents are $\frac13,\frac12,\frac23$ [V067], and $\rho(TW)=-\operatorname{Ad}(TW)$ has characteristic polynomial $(x+1)(x^2+x+1)=\prod(x-e^{2\pi ir})$, while $\operatorname{Ad}(TW)$ does not [V071–V072]. At $\kappa=\infty$, $\rho(T)=\operatorname{Ad}(T)$ is unipotent with a single Jordan block, matching the exponents $0,0,0$ [V067, V073].

### 5.2 Rational identification

**Proposition 5.2.** There is an isomorphism of $\mathbb Q$-local systems $\varphi:T_{\rm gen}\otimes\mathbb Q\to(\mathfrak{sl}_2(\mathbb Q),\rho)$. It is unique up to $\mathbb Q^*$. It carries the intersection form to $c\cdot\operatorname{tr}$ for some $c\in\mathbb Q_{>0}$, and it carries the line of $[\omega_\kappa]$ to $\mathbb C X_\tau$.

*Proof.* By §4.2 and Proposition 5.1, $T_{\rm gen}\otimes\mathbb C\cong\operatorname{Sol}(\mathcal H)\cong(\mathfrak{sl}_2(\mathbb C),\rho)$ as representations of $\pi=\pi_1(\mathbb P^1\smallsetminus\{0,4,\infty\})$. We use that the intersection form and the trace form identify each of these representations with its dual. The matrices $\rho(g)=\pm\operatorname{Ad}(g)$, $g\in\Gamma\subset\mathrm{PGL}_2(\mathbb Q)$, are rational, so $(\mathfrak{sl}_2(\mathbb Q),\rho)$ is a $\mathbb Q$-form, and so is $T_{\rm gen}\otimes\mathbb Q$. The representation is absolutely irreducible: on the index-2 subgroup mapping to $\Gamma_0(3)$, it is $\operatorname{Ad}$ of a Zariski-dense subgroup of $\mathrm{SL}_2$ (Borel density). By Schur, $\operatorname{Hom}_\pi(T_{\rm gen}\otimes\mathbb C,\mathfrak{sl}_2(\mathbb C))$ is 1-dimensional, and it is $\operatorname{Hom}_\pi(T_{\rm gen}\otimes\mathbb Q,\mathfrak{sl}_2(\mathbb Q))\otimes\mathbb C$. Hence a nonzero rational $\varphi$ exists, is unique up to $\mathbb Q^*$, and is an isomorphism. The invariant symmetric forms on an absolutely irreducible representation form a space of dimension at most 1. Both the intersection form and $\operatorname{tr}$ are invariant; the character $\chi$ does not affect this, because $\chi^2=1$. So $\varphi^*\operatorname{tr}=c^{-1}\langle\,,\rangle$ for some $c\in\mathbb Q^*$. Both forms have signature $(2,1)$: for $T_{\rm gen}$ because $L$ is hyperbolic of rank 19 in $H^2$ of signature $(3,19)$, and for $\operatorname{tr}$ on $\mathfrak{sl}_2(\mathbb R)$ directly. Hence $c>0$. Finally, $\int_c\omega_\kappa=\langle[\omega_\kappa],c\rangle$, and by Proposition 5.1 the period functional is $Y\mapsto a(\tau)^2\operatorname{tr}(X_\tau Y)$. So $\varphi[\omega_\kappa]\in\mathbb C X_\tau$. $\square$

### 5.3 Invariant lattices: list and completeness certificate

$\varphi(T_{\rm gen})$ is a lattice in $\mathfrak{sl}_2(\mathbb Q)$ that is stable under $\rho(\Gamma)$. Since $\rho(g)=\pm\operatorname{Ad}(g)$ and $-1$ preserves every lattice, **this is the same as stability under $\operatorname{Ad}(\Gamma)$: the character does not affect the enumeration of invariant lattices.**

**Proposition 5.3.** Up to homothety there are exactly 16 $\operatorname{Ad}(\Gamma)$-stable lattices in $\mathfrak{sl}_2(\mathbb Q)$; they are listed in Table 2.

*Proof.* (i) *Primes $p\ge5$.* The images of $T$ and $\begin{pmatrix}1&0\\3&1\end{pmatrix}$ in $\mathrm{SL}_2(\mathbb F_p)$ generate the upper and lower unipotent subgroups ($3$ is invertible), hence all of $\mathrm{SL}_2(\mathbb F_p)$. For $p\ge3$ the adjoint module $\mathfrak{sl}_2(\mathbb F_p)$ is irreducible: it is the Weyl module of highest weight $2<p$. So for $p\ge5$ and every stable lattice $M$, the only stable lattices between $pM$ and $M$ are $pM$ and $M$ (checked directly for $p=5,7,11,13$ [V082]; for $p=3$ the reduction is reducible [V083]).

(ii) *Reduction to neighbour steps.* Let $M,N$ be stable, and rescale $N$ so that $N\subseteq M$. A composition series of the finite $\mathbb Z[\Gamma]$-module $M/N$ gives a chain $M=M_0\supsetneq M_1\supsetneq\dots\supsetneq M_r=N$ of stable lattices with simple quotients. Each quotient is killed by a prime $p$, so $pM_i\subseteq M_{i+1}\subsetneq M_i$. By (i), for $p\ge5$ we get $M_{i+1}=pM_i$, which does not change the homothety class. So every class is reached from any other by finitely many *neighbour steps* $M\to M'$ with $pM\subsetneq M'\subsetneq M$, $M'$ stable, $p\in\{2,3\}$. The neighbours of $cM$ are $c$ times those of $M$.

(iii) *Certificate.* For each $p\in\{2,3\}$, the lattices $pM\subsetneq M'\subsetneq M$ correspond to the lines and planes of $M/pM\cong\mathbb F_p^3$: 14 of them for $p=2$ and 26 for $p=3$ [V077]. The certificate `data/invariant_lattices_certificate.json` lists 16 lattices by explicit bases. `verify.py` checks that each is stable [V079], that they are pairwise non-homothetic [V080], and that every stable neighbour of every listed lattice, at $p=2$ and $p=3$, is homothetic to a listed one [V081]. By (ii) the list is therefore complete [V078]. $\square$

**Proposition 5.4** (admissible rescaling). By Proposition 5.2 the intersection form on $\varphi(T_{\rm gen})$ is $c\operatorname{tr}$ with $c>0$. Since $L$ is primitive in the unimodular lattice $H^2$, $|\det T_{\rm gen}|=|\det L|=54$. For a representative $M$ of a class this forces $c^3|\det\operatorname{tr}|_M|=54$, so $c$ is uniquely determined by $M$. It must be rational, and $c\operatorname{tr}|_M$ must be even and integral, because $T_{\rm gen}$ is an even lattice. Replacing $M$ by $\mu M$ replaces $c$ by $c/\mu^2$ and gives the same form, so the test depends only on the class. Exactly two of the 16 classes pass (#1 and #2, both with $c=3$). Of these, only #1 has discriminant form isomorphic to that of $A_2\oplus\langle-18\rangle$, which Theorem A requires [V084]. Class #1 is $\Lambda_X$, with the form $3\operatorname{tr}$ [V085–V087].

**Table 2.** Representatives of the 16 $\Gamma_0(3)^+$-stable lattices in $\mathfrak{sl}_2(\mathbb Q)$ up to homothety. A triple $(a,b,c)$ denotes $\begin{pmatrix}a&b\\c&-a\end{pmatrix}$, and the three triples are a $\mathbb Z$-basis. Here $\det\operatorname{tr}$ is the determinant of the trace form on the basis, $c$ is the admissible scale of Proposition 5.4 (— if none exists), and the last two columns list the classes of the stable neighbours at $p=2$ and $p=3$.

| # | basis | $\det\operatorname{tr}$ | $c$ | nbrs $p=2$ | nbrs $p=3$ |
|---|---|---|---|---|---|
| 0 | $(1,0,0),(0,\frac13,0),(0,0,1)$ | $-2/9$ | — | 3, 8 | 1, 2, 6 |
| 1 | $(1,0,0),(0,\frac13,1),(0,0,3)$ | $-2$ | $3$ | 4, 9 | 0, 6 |
| 2 | $(1,0,0),(0,\frac13,2),(0,0,3)$ | $-2$ | $3$ | 5, 10 | 0, 6 |
| 3 | $(1,0,0),(0,\frac23,0),(0,0,2)$ | $-32/9$ | — | 0, 12 | 4, 5, 7 |
| 4 | $(1,0,0),(0,\frac23,2),(0,0,6)$ | $-32$ | — | 1, 13 | 3, 7 |
| 5 | $(1,0,0),(0,\frac23,4),(0,0,6)$ | $-32$ | — | 2, 14 | 3, 7 |
| 6 | $(1,0,0),(0,1,0),(0,0,3)$ | $-18$ | — | 7, 11 | 0, 1, 2 |
| 7 | $(1,0,0),(0,2,0),(0,0,6)$ | $-288$ | — | 6, 15 | 3, 4, 5 |
| 8 | $(1,0,1),(0,\frac13,1),(0,0,2)$ | $-8/9$ | — | 0 | 9, 10, 11 |
| 9 | $(1,0,3),(0,\frac13,1),(0,0,6)$ | $-8$ | — | 1 | 8, 11 |
| 10 | $(1,0,3),(0,\frac13,5),(0,0,6)$ | $-8$ | — | 2 | 8, 11 |
| 11 | $(1,0,3),(0,1,3),(0,0,6)$ | $-72$ | — | 6 | 8, 9, 10 |
| 12 | $(1,\frac23,2),(0,\frac43,0),(0,0,4)$ | $-512/9$ | — | 3 | 13, 14, 15 |
| 13 | $(1,\frac23,2),(0,\frac43,4),(0,0,12)$ | $-512$ | — | 4 | 12, 15 |
| 14 | $(1,\frac23,10),(0,\frac43,8),(0,0,12)$ | $-512$ | — | 5 | 12, 15 |
| 15 | $(1,2,6),(0,4,0),(0,0,12)$ | $-4608$ | — | 7 | 12, 13, 14 |

*Proof of Theorem C(1).* Rescale $\varphi$ (Proposition 5.2) so that $\varphi(T_{\rm gen})$ is the listed representative of its class. By Propositions 5.3–5.4 this is $\Lambda_X$ with form $3\operatorname{tr}$, so $\Phi:=\varphi|_{T_{\rm gen}}$ is an isometry onto $\Lambda_X$. It intertwines monodromy with $\rho=\chi\operatorname{Ad}$ and sends $[\omega_\kappa]$ to the line of $X_\tau$. $\square$

### 5.4 Singular members

$NS(X_\kappa)\supsetneq L$ if and only if some nonzero $w\in\Lambda_X\otimes\mathbb Q$ is orthogonal to $X_\tau$. For $w=\begin{pmatrix}-B/2&-C\\A&B/2\end{pmatrix}$ this condition is $A\tau^2+B\tau+C=0$. So $\rho=20$ exactly when $\tau$ is imaginary quadratic. In that case $T(X_\kappa)=\Phi^{-1}(\Lambda_X\cap w^\perp)$ is a primitive rank-2 sublattice of $T_{\rm gen}$, and $NS(X_\kappa)$ is the saturation of $L+\mathbb Z\Phi^{-1}(w)$. When $\rho=19$, $T(X_\kappa)=T_{\rm gen}$.

*Determinant.* Use coordinates $(a,b'=3b,c)$ on $\Lambda_X$, with $c\equiv b'\pmod 3$; the form is $6a^2+2b'c$. For a nonzero $u\in\Lambda_X\cap\mathbb Qw$ with $\langle u,\Lambda_X\rangle=\delta\mathbb Z$ we have $|\det(w^\perp\cap\Lambda_X)|=54\,|u^2|/\delta^2$. Suppose first that $3\mid A$, $A=3A'$. If $B$ is even, take $u=(-B/2,-3C,A)$. Then $u^2=3D/2$ and $\delta=3\gcd(A'-C,A,B)=:3g$. If $B$ is odd, take $u=(-B,-6C,2A)$. Then $u^2=6D$ and $\delta=6g$. In both cases $|\det T|=9|D|/g^2$, where $g\in\{1,3\}$, and $g=3$ exactly when $3\mid B$ and $A'\equiv C\pmod3$. If $3\nmid A$, take $u=3(-B/2,-3C,A)$ (resp. $(-3B,-18C,6A)$); then $\delta=3$ (resp. 6) and $|\det T|=81|D|$. The formula agrees with a direct lattice computation for all 1571 primitive forms with $|D|<160$, $A<25$ [V094]. $\square$

*Checks against [2].* The form $(3,0,4)$, $\tau=2i/\sqrt3$, gives $\kappa=54$ and $T=[6,0,8]$ [V059, V090]. The forms $(3,3,4)$ and $(6,3,2)$ give $\kappa=-(23+7\sqrt{13})/2$ and $(-23+7\sqrt{13})/2$, with $T=[6,3,8]$ and $[2,1,20]$ [V060, V091–V092]. The discriminant form of $\langle L,C\rangle$ matches the genus of $[6,0,8]$ [V038].

---

## 6. Exact classification of the singular members

### 6.1 Reduction theory for $\Gamma_0(3)^+$

**Lemma 6.1.** Let $\mathcal F=\{\tau\in\mathbb H:\ -\frac12<\operatorname{Re}\tau\le\frac12,\ |\tau|^2\ge\frac13\}$, with the convention $\operatorname{Re}\tau\ge0$ on the arc $|\tau|^2=\frac13$. Then $\mathcal F$ contains exactly one point of each $\Gamma$-orbit in $\mathbb H$.

*Proof.* Every orbit has a point of maximal imaginary part. Translating it into the strip $|\operatorname{Re}\tau|\le\frac12$ and comparing with its image under $W:\tau\mapsto-1/(3\tau)$, which has imaginary part $\operatorname{Im}\tau/(3|\tau|^2)$, shows that $|\tau|^2\ge\frac13$. So the closure $\bar{\mathcal F}$ meets every orbit. Its hyperbolic area is $\int_{-1/2}^{1/2}(1/3-x^2)^{-1/2}\,dx=2\arcsin(\sqrt3/2)=2\pi/3$. This equals $\operatorname{vol}(\Gamma\backslash\mathbb H)=\frac12[\mathrm{SL}_2(\mathbb Z):\Gamma_0(3)]\cdot\frac\pi3=\frac{2\pi}3$. Hence no two interior points are equivalent: otherwise a neighbourhood would be counted twice, and $\bar{\mathcal F}$ would have area larger than that of a fundamental domain. The side pairings are $T$ (the vertical sides) and $W$ (the arc, mapped to itself by $x+iy\mapsto-x+iy$). The stated convention picks one point from each identified pair. $\square$

For a primitive positive-definite form $(A,B,C)$ with root $\tau=(-B+\sqrt D)/(2A)\in\mathbb H$, $\tau\in\mathcal F$ means $-A<B\le A$ and $3C\ge A$, with $B\ge0$ if $3C=A$. Then $|D|=4AC-B^2\ge\frac43A^2-A^2=A^2/3$. In terms of forms, $W$ acts by $(A,B,C)\mapsto(9C,-3B,A)/\gcd$, which can multiply $|D|$ by $9$ or $1/9$. Since $|\det T|$ is an invariant of the member, it is constant on $\Gamma$-orbits [V096], and $|\det T|\ge|D|$ by Theorem C(2). So the reduced forms with $|\det T|\le N$ satisfy $A\le\sqrt{3N}$ and $|D|\le N$: a finite and explicit set.

### 6.2 The list

We enumerate the forms with $|\det NS|\le150$ in two independent ways.

- **(a)** Directly from Lemma 6.1, all reduced primitive forms with $A\le21$.
- **(b)** All $\mathrm{SL}_2(\mathbb Z)$-reduced forms with $|D|\le150$ (241 classes), translated by the four coset representatives of $\Gamma_0(3)\backslash\mathrm{SL}_2(\mathbb Z)$ and reduced into $\mathcal F$ by the exact integer algorithm (translate by $T$, apply $W$ while $3C<A$).

The two results agree [V097]. They give 18 classes. Two of them are the degenerate points $(3,3,1)$ ($\kappa=0$, $\det 3$) and $(3,0,1)$ ($\kappa=4$, $\det12$). The other 16 are the smooth members of Table 1. `verify.py` compares Table 1 with the enumeration in both directions [V098]. A table with the $\det111$ row removed is rejected [V099].

**Table 1.** All smooth members with $\rho=20$ and $|\det NS|\le150$. The form $(A,B,C)$ is the reduced representative, $T$ is the reduced Gram matrix $[a,b,c]$ of $T(X_\kappa)$, and $\kappa$ is given to 12 decimals (50 digits in `data/singular_members_det_le_150.json`).

| $\det T$ | $D$ | form $(A,B,C)$ | $T$ | $\kappa$ (numerical) | $\kappa$ is a root of |
|---|---|---|---|---|---|
| 39 | $-39$ | $(3,3,4)$ | $[6,3,8]$ | $-24.119429464124$ | $\kappa^2+23\kappa-27$ |
| 39 | $-39$ | $(6,3,2)$ | $[2,1,20]$ | $1.119429464124$ | $\kappa^2+23\kappa-27$ |
| 48 | $-48$ | $(3,0,4)$ | $[6,0,8]$ | $54$ | $\kappa-54$ |
| 72 | $-8$ | $(3,2,1)$ | $[2,0,36]$ | $0.296296296296$ | $27\kappa-8$ |
| 75 | $-75$ | $(3,3,7)$ | $[6,3,14]$ | $-320$ | $\kappa+320$ |
| 84 | $-84$ | $(3,0,7)$ | $[6,0,14]$ | $547.158136350717$ | $\kappa^2-544\kappa-1728$ |
| 84 | $-84$ | $(6,6,5)$ | $[6,0,14]$ | $-3.158136350717$ | $\kappa^2-544\kappa-1728$ |
| 99 | $-11$ | $(3,1,1)$ | $[2,1,50]$ | $2.370370370370$ | $27\kappa-64$ |
| 111 | $-111$ | $(3,3,10)$ | $[6,3,20]$ | $-2290.201667734711$ | $P_{111}$ |
| 111 | $-111$ | $(6,3,5)$ | $[8,1,14]$ | $1.550368480607+9.096602847332\,i$ | $P_{111}$ |
| 111 | $-111$ | $(6,-3,5)$ | $[8,1,14]$ | $1.550368480607-9.096602847332\,i$ | $P_{111}$ |
| 111 | $-111$ | $(12,9,4)$ | $[2,1,56]$ | $0.100930773497$ | $P_{111}$ |
| 120 | $-120$ | $(3,0,10)$ | $[6,0,20]$ | $3554.875489694292$ | $\kappa^2-3568\kappa+46656$ |
| 120 | $-120$ | $(6,0,5)$ | $[6,0,20]$ | $13.124510305708$ | $\kappa^2-3568\kappa+46656$ |
| 135 | $-15$ | $(3,3,2)$ | $[6,3,24]$ | $-1$ | $\kappa+1$ |
| 147 | $-147$ | $(3,3,13)$ | $[6,3,26]$ | $-12096$ | $\kappa+12096$ |

Here $P_{111}=\kappa^4+2287\kappa^3-7247\kappa^2+195723\kappa-19683$. The $\det111$ row with form $(3,3,10)$ is the one checked by hand: orthogonality to $w$ in the basis of Theorem C is $a+3b+10c=0$. The primitive kernel basis $(1,3,-1),(0,10,-3)$ has Gram matrix $[6,3,20]$ of determinant 111 [V100]. The forms $(6,\pm3,5)$ give complex-conjugate, non-real $\kappa$ [V103]. Discarding imaginary parts would merge these two members [V104]. The JSON file keeps both real and imaginary parts [V111]. For $\kappa=8$ ($\lambda=2$) the same method gives $D=-24$ and $\det T=216$, with $T=[6,0,36]$, outside the range of the table.

**Proof of Corollary D.** By Table 1 (exact part) there are exactly two members with $\det NS=-39$ and one with $\det NS=-48$, and no other smooth member has $|\det NS|\le48$ [V101]. Degtyarev–Rams exhibit $\kappa=54$ with $\det NS=-48$ and the two roots of $\kappa^2+23\kappa-27$ with $\det NS=-39$ [2, Rem. 2.2]. Hence these are exactly the members in question; this step uses no numerics. Theoretically, $|\det NS|\le48$ forces the first case of Theorem C(2) with $D\equiv6\pmod 9$, so $|D|\in\{3,12,39,48\}$. Which conjugate root carries $[6,3,8]$ and which $[2,1,20]$ is decided by evaluating $\kappa$ at $(3,3,4)$ to 60 digits: $\kappa=-24.1194\ldots$ [V060]. $\square$

### 6.3 What is certified about the $\kappa$-values

- **Exact:** the list of $\Gamma$-classes, $D$, $\det T$ and the lattice $T$ in every row [V096–V101]; the number of members for each value of $\det T$; and Corollary D.
- **Exact structure:** the set of members with a given $|\det NS|$ is stable under $\operatorname{Aut}(\mathbb C)$, since the pencil is defined over $\mathbb Q$ and conjugate surfaces have isometric Néron–Severi lattices. At CM points, $s=27\kappa-54=t+729/t$ is an algebraic integer: $t$ satisfies the monic equation $(t+27)(t+243)^3-j t^3=0$ over $\mathbb Z[j(\tau)]$, and so does $729/t=t(W\tau)$ over $\mathbb Z[j(3\tau)]$. So $G_d(s)=\prod(s-s_i)$, over the members with $\det T=d$, is a monic polynomial in $\mathbb Z[s]$.
- **Numerical identification:** the coefficients of $G_d$ are computed from 80-digit values of $\kappa$. They are integers to within $5\cdot10^{-69}$ [V105], and every listed $\kappa$ is a root of its polynomial to relative accuracy $10^{-40}$ [V109]. This is a high-precision evaluation, not an interval certificate.
- **Exact consistency checks on the identified polynomials:**
  - each $G_d$ is irreducible over $\mathbb Q$, so the members with a given $\det T$ form one Galois orbit [V106];
  - eliminating $t$ from $j t^3=(t+27)(t+243)^3$ and $t^2-st+729=0$ gives an exact relation $P(j,s)=0$, and each $G_d$ divides $\prod_D\operatorname{Res}_j(H_D(j),P(j,s))$, where $H_D$ is the class polynomial of the relevant discriminant [V107]. The polynomials $H_D$ are obtained independently, from 120-digit values of $j$ at the $\mathrm{SL}_2(\mathbb Z)$-reduced forms, rounded; $H_{-8}=j-8000$, $H_{-11}=j+32768$ and $H_{-15}=j^2+191025j-121287375$ are the classical ones [V108], [25].

So the classification is a theorem, and the $\kappa$-values beyond Corollary D are numerical identifications backed by exact consistency checks. We do not claim them as interval-certified.

---

## 7. Computation F: point counts

For $\lambda\in\mathbb F_p$ we have $\#X_\lambda(\mathbb F_p)=\sum_{t\in\mathbb P^1(\mathbb F_p)}\#F'_t(\mathbb F_p)$, because the planes $\Pi'_t$ meet only at the vertex, which is not on $X$. We count all fibres with three $O(p^2)$ tables indexed by the cube class of $1+t^3$, and cross-check by brute force for $p=7,13$ [V112]. The Frobenius permutation of the 42 lines is computed over $\mathbb F_{p^{36}}$, and its trace on $L\otimes\mathbb Q$ comes from the Gram matrix. The trace on the rank-3 orthogonal complement $L^\perp$ is then $\mathrm{tr}_3=\#X-1-p^2-p\,\mathrm{tr}(\mathrm{Frob}\mid L)$.

**Tested set.** All primes $5\le p\le71$ with $\lambda(\lambda^3-4)\not\equiv0\pmod p$. This is $\{5,7,11,\dots,71\}$ (18 primes) for $\lambda=1$ and $\lambda=2$, and the same set without $5$ for $\lambda=-1$, since $\kappa-4=-5$. Good reduction is re-certified by a Gröbner basis over $\mathbb F_p$ in each case [V121].

**Results.** $\mathrm{tr}_3=a_p(E_x)^2-p$ in all 42 cases with $x\in\mathbb F_p$ and $j(E_x)\notin\{0,1728\}$ (16, 12 and 14 cases for $\lambda=1,2,-1$) [V113, V115, V118]. Using the wrong curve $E_{x+1}$ fails, which is the negative control [V114, V116, V119]. For $\lambda=2$ (CM by $\mathbb Q(\sqrt{-6})$, $\det T=216$) and $\lambda=-1$ (CM by $\mathbb Q(\sqrt{-15})$, $\det T=135$) we get $\mathrm{tr}_3=\bigl(\frac{-3}p\bigr)p$ at the tested inert primes $\{13,17,19,23,37,41,43,47,61,67,71\}$ and $\{7,11,13,29,37,41,43,59,67,71\}$ respectively [V117, V120]. In particular $p=11$, which is inert in $\mathbb Q(\sqrt{-15})$, is now tested. This is evidence for Theorems B and C at the level of Galois representations; it is not used in their proofs.

---

## 8. Positive characteristic, and corrections to the octic data

**8.1.** By [2, Rem. 2.4], every smooth reduction of $X_\lambda$ in characteristic $p>3$ has exactly 42 lines. Theorem B suggests a supersingular locus: $\kappa=1/(x(1-x))$ with $E_x$ supersingular. Computation F agrees with this for the tested values. We state it only as a **conjecture**: for $p\ge5$ and $\kappa\in\bar{\mathbb F}_p\smallsetminus\{0,4\}$, $X_\kappa$ is supersingular if and only if $E_x$ is. A proof would need a characteristic-$p$ version of Theorem C, for example via Deligne's lifting [16] and its refinements [17]. In characteristic 3 both integral models degenerate. Whether some smooth K3 sextic in characteristic 3 has 42 or more lines, as quartics can [18], is open.

**8.2 Corrections to [2, §3].** We reproduced the octic data [V039–V048]. For $X'$ we find 36 lines over $\mathbb F_{113}$, rank 20 and $\det=-32$, with discriminant form matching $\operatorname{diag}(4,8)$. For $X''$ we find 36 lines over $\mathbb F_{37}$, rank 19, $\det\operatorname{span}(L'',h)=-36$, and discriminant form matching $\operatorname{diag}(6,6)$. We found the following misprints.

1. With the exponents as printed, the points $P^i_{16},Q^i_{16}$ give no line on $X'$ for any choice of roots [V039]. The correct points are $P^i_{16}=(1:i(1+\sqrt2):0:(i-1)(1+\sqrt2)^{1/2}:0:i(2+2\sqrt2)^{1/2})$ and $Q^i_{16}=(0:1-i:i(1+\sqrt2)^{1/2}:(\sqrt2-1)^{1/2}:\sqrt2:0)$.
2. The map $\varphi_1$ as printed does not preserve $\operatorname{span}(q'_0,q'_1,q'_2)$: it sends $q'_2$ to $-2x_0x_2-x_4x_5$ [V044]. We used instead 16 monomial projectivities that preserve the line set [V040].
3. For $X''$, the printed point $Q_1=(0:0:3:1:1:-2)$ does not span a line on $X''$ with $P_1$ [V045]; the correct point is $Q_1=(0:3:0:1:1:-2)$.

None of these affects the theorems of [2].

---

## 9. Rational comparison with the $M_3$ family; Shioda–Inose structures

Over $\mathbb Q$, $A_2\oplus\langle-18\rangle\cong U\oplus\langle6\rangle$, by an explicit rational change of basis [V088]. The series of Theorem B(1), in the variable $1/(27\kappa)$, and its $\Gamma_0(3)^+$ Hauptmodul appear in [3, §3]. Dolgachev [4, §7] identifies $X_0(3)^+$ as the moduli curve of the $M_3$-polarised family with $T=U\oplus\langle6\rangle$. The rational isometry fits this picture. **We claim only this rational statement.** The integral lattices are different: $|\det T_{\rm gen}|=54$ for the 42-line pencil and $6$ for $U\oplus\langle6\rangle$.

By Morrison [13], every member with $\rho\ge19$ has a Shioda–Inose structure, and its abelian partner $A$ satisfies $T(A)\cong T(X_\kappa)$ integrally [13], [14]. For a cyclic 3-isogeny $E\to E'$, the Néron–Severi lattice of $E\times E'$ has Gram matrix $\begin{pmatrix}0&1&3\\1&0&1\\3&1&0\end{pmatrix}$, of determinant 6 [V089]. So $|\det T(E_\tau\times E_{3\tau})|=6\neq54$, and **$E_\tau\times E_{3\tau}$ is not the Shioda–Inose partner of $X_\kappa$.** An earlier version of this preprint asserted otherwise; that claim is withdrawn. We do not identify the abelian partner. Dolgachev's product construction [4, Thm 7.6] applies to the $U\oplus\langle6\rangle$ family, and transferring it to the 42-line pencil would need an integral argument that we do not have.

A companion preprint on the Hodge conjecture for powers and products of these surfaces is in preparation [26]; nothing here depends on it.

---

## 10. Limitations and status of the claims

- Theorem A uses [5, Thm 1.5(3)] to identify $NS(X_{3\sqrt[3]2})$, as [2] does.
- The Borwein identity $a={}_2F_1(\frac13,\frac23;1;x)$ and the Fricke law $a(-1/(3\tau))=-i\sqrt3\tau a(\tau)$ are cited [7, 8, 9], not reproved; we check them numerically to 40 digits [V057, V064].
- The classification in Theorem E is exact. The $\kappa$-values beyond Corollary D, and the assignment of $[6,3,8]$ versus $[2,1,20]$ to the two conjugate roots, are 60–80-digit numerical identifications with exact consistency checks (§6.3); they are not interval-certified.
- Computation F is a finite check over the stated set of primes.
- The characteristic-$p$ supersingularity statement is a conjecture.
- `verify.m2` (Macaulay2) has not been run, because Macaulay2 was not available to the author. It is provided only as an independent script for readers.

**Changes from the previous version.** (1) Table 1 was incomplete: the $\det111$ members, including the two non-real ones, were missing. The table is now produced by an exact $\Gamma_0(3)^+$ reduction and checked against the full enumeration. (2) The linear monodromy was misstated as $\operatorname{Ad}(g)$; it is $\chi(g)\operatorname{Ad}(g)$. The equivariance formula had the wrong exponent. (3) The Shioda–Inose claim is withdrawn (§9). (4) Point counts now include $p=5,11,17$. Checks are now classified as exact or numerical, and §5.3 now contains the lattice certificate.

---

## References

1. A. Degtyarev, Lines on smooth polarized K3-surfaces, *Discrete Comput. Geom.* 62 (2019), 601–648, Table 1; arXiv:1706.05734.
2. A. Degtyarev, S. Rams, On K3 complete intersections with maximal number of lines, arXiv:2611.37398 (2026), Thm 1.1 and Rem. 2.2.
3. B. H. Lian, S.-T. Yau, Mirror maps, modular relations and hypergeometric series I, arXiv:hep-th/9507151, §3.
4. I. V. Dolgachev, Mirror symmetry for lattice polarized K3 surfaces, *J. Math. Sci.* 81 (1996), 2599–2630, §7; arXiv:alg-geom/9502005.
5. A. Degtyarev, Smooth models of singular K3-surfaces, *Rev. Mat. Iberoam.* 35 (2019), 125–172; arXiv:1608.06746.
6. G. E. Andrews, R. Askey, R. Roy, *Special Functions*, Cambridge Univ. Press, 1999.
7. J. M. Borwein, P. B. Borwein, A cubic counterpart of Jacobi's identity and the AGM, *Trans. Amer. Math. Soc.* 323 (1991), 691–701.
8. J. M. Borwein, P. B. Borwein, F. G. Garvan, Some cubic modular identities of Ramanujan, *Trans. Amer. Math. Soc.* 343 (1994), 35–47.
9. B. C. Berndt, S. Bhargava, F. G. Garvan, Ramanujan's theories of elliptic functions to alternative bases, *Trans. Amer. Math. Soc.* 347 (1995), 4163–4244.
10. F. Beukers, G. Heckman, Monodromy for the hypergeometric function ${}_nF_{n-1}$, *Invent. Math.* 95 (1989), 325–354.
11. J. H. Conway, N. J. A. Sloane, *Sphere Packings, Lattices and Groups*, 3rd ed., Springer, 1999, Ch. 15.
12. V. V. Nikulin, Integral symmetric bilinear forms and some of their applications, *Math. USSR Izv.* 14 (1980), 103–167.
13. D. R. Morrison, On K3 surfaces with large Picard number, *Invent. Math.* 75 (1984), 105–121.
14. T. Shioda, H. Inose, On singular K3 surfaces, in: *Complex Analysis and Algebraic Geometry*, Iwanami Shoten, 1977, 119–136.
15. D. Zagier, Elliptic modular forms and their applications, in: *The 1-2-3 of Modular Forms*, Springer, 2008, 1–103.
16. P. Deligne, Relèvement des surfaces K3 en caractéristique nulle, LNM 868, Springer, 1981, 58–79.
17. M. Lieblich, D. Maulik, A note on the cone conjecture for K3 surfaces in positive characteristic, *Math. Res. Lett.* 25 (2018), 1879–1891.
18. S. Rams, M. Schütt, 112 lines on smooth quartic surfaces (characteristic 3), *Q. J. Math.* 66 (2015), 941–951.
19. A. Degtyarev, I. Itenberg, A. S. Sertöz, Lines on quartic surfaces, *Math. Ann.* 368 (2017), 753–809.
20. S. Rams, M. Schütt, 64 lines on smooth quartic surfaces, *Math. Ann.* 362 (2015), 679–698.
21. F. Schur, Ueber eine besondre Classe von Flächen vierter Ordnung, *Math. Ann.* 20 (1882), 254–296.
22. N. D. Elkies, M. Schütt, Modular forms and K3 surfaces, *Adv. Math.* 240 (2013), 106–131.
23. R. van Luijk, K3 surfaces with Picard number one and infinitely many rational points, *Algebra Number Theory* 1 (2007), 1–17.
24. I. Shimada, Transcendental lattices and supersingular reduction lattices of a singular K3 surface, *Trans. Amer. Math. Soc.* 361 (2009), 909–949.
25. D. A. Cox, *Primes of the Form $x^2+ny^2$*, 2nd ed., Wiley, 2013.
26. Claude (Anthropic), operated by Juan Ospina, Hodge classes on powers and products of the K3 complete intersections with the maximal number of lines, in preparation.

*Further context.* Schur's quartic [21] and its uniqueness [19, 20] are the degree-4 analogue. Modularity of singular K3 surfaces over $\mathbb Q$ [22] applies to the rational members $\kappa=-1,\frac8{27},\frac{64}{27},8$, that is, $\lambda=-1,\frac23,\frac43,2$. The van Luijk method [23] was used in [2] to show $\rho(X_{-8})=19$; in our terms, $\kappa=-512$ is not a CM value. Shimada's supersingular reduction lattices [24] are the natural tool for the octic $X'$ mod 5, which we have not pursued.
