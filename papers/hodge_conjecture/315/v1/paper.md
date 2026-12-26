# Unconditional Proof of the Rational Hodge Conjecture at the Seventh Sporadic Hypergeometric Calabi–Yau Fourfold Fiber $W1$ ($u=1/2401$) via a Degree-32 Galois Correspondence and Exact Closed-Form Intersections

## 1. Statements

This paper follows the five-fiber study via explicit rational surfaces [8] and the sixth-sporadic-fiber study [9]. It identifies the weight-four variation in the earlier $W1$ angular and mirror presentation [9, §3.4] and relates it to the fourfold studied by Yang and Zhang [7]. Kelly and Voight [10] develop the general Euler-integral realization of hypergeometric motives.

Put $D=\mathbb G_m\setminus\{1\}$. For $u\ne0,1$ let
$$
 B_u^\circ=\{(X_1,X_2,X_3,Y_1,Y_2)\in D^5:
                    X_1X_2X_3Y_1^4Y_2^2=u\},\qquad
 U_u^\circ=\left\{w_{\rm E}^2=\left[\prod_{j=1}^3(1-X_j)\right](1-Y_1)(1-Y_2)\right\}
                 \longrightarrow B_u^\circ .
$$
The families are defined over $\mathbb Q$. The double cover is finite étale, and both fibers are smooth affine fourfolds. The superscripts $+$ and $-$ denote eigenspaces for the involution of a double cover.

**Theorem 1.1.** For every $u\in\mathbb C\setminus\{0,1\}$, the lowest-weight cohomology $W_4H^4(U_u^\circ,\mathbb Q)$ is anti-invariant and realizes the pure rank-five $W1$ variation with upper parameters $(1/8,3/8,1/2,5/8,7/8)$, five zero lower exponents, and Hodge numbers $(1,1,1,1,1)$. The compactly supported Euler characteristic of $B_u^\circ$ is $9$. The anti-invariant $H_c^4$ has rank $9$, with a rank-four subspace of weights at most three.

**Theorem 1.2.** At $u=1/2401$, the map $\Psi$ in §3 is finite étale of degree $32$ and is defined over $\mathbb Q$. It is a torsor under $\mu_4\times(\mathbb Z/2)^3$, with geometric deck group $\mathbb Z/4\times(\mathbb Z/2)^3$. The normalized volume forms in §3 satisfy $\Psi^*\Omega_{\rm E}=4\Omega_{\rm YZ}$.

**Theorem 1.3.** For the two sheets $Z_\pm$ defined by the signed formula in §4, the intersections of $Z_+$ and $Z_-$ with the principal lift of the radius-$(2,1,1,1)$ torus are $-4$ and $+4$. The cycle $C=Z_--Z_+$ has intersection $+8$. The cycle $\Psi_*C^\circ$ has intersection $+256$ with the torus class pushed forward from the radius-$(2,4,1,1)$ torus. Every smooth projective compactification of $U_{1/2401}^\circ$ satisfies the rational Hodge conjecture in every degree. The class of $\Psi_*C^\circ$ spans an étale line $\mathbb Q_\ell(\chi_7)(-2)$, where $\chi_7$ is the character of $\mathbb Q(\sqrt7)$.

**Proposition 1.4.** The two Laurent double covers in §5 have four independent torus variables. Their constant-term periods are exactly the $(6)$ and $(3,4)$ hypergeometric series in the stated parameters. The raw character sums and BCM comparisons in §6 include nontrivial corrections. In particular, for the $(6)$ model the difference over fields of cardinality $q\equiv2\bmod3$ is $q(q-2)^2$.

## 2. Weight-four identification

The Euler presentation here uses power maps on two factors. The rank-two and rank-four blocks below make these maps explicit in the Euler-integral setting of [10].

Eliminate $X_3=u/(X_1X_2Y_1^4Y_2^2)$. The resulting $B_u^\circ$ is open in $\mathbb A^4$, hence in $\mathbb P^4$. By Deligne's image description of the lowest weight [1, Corollary 3.2.17], $W_4H^4(B_u^\circ)$ is the image of $H^4(\mathbb P^4)$. This restriction factors through $H^4(\mathbb A^4)=0$. Transfer identifies it with the invariant lowest-weight summand upstairs.

Set $v=u/(Y_1^4Y_2^2)$. The fiber over $(Y_1,Y_2)$ is $D^2$ with $X_1X_2=v$ removed. The removed curve is $\mathbb G_m$ with $1,v$ removed, giving fiber Euler characteristics $3$ off $v=1$ and $2$ on $v=1$. In the outer torus $Y_1^4Y_2^2=u$ is a union of two copies of $\mathbb G_m$. Deleting the axes $Y_1=1$ and $Y_2=1$ removes two and four points, respectively. Their intersections on this locus are empty because $u\ne1$. Thus $\chi_c(B_u^\circ)=3+(-6)(2-3)=9$. Independently, inclusion-exclusion in $X_1X_2X_3Y_1^4Y_2^2=u$ has contributions only when exactly one coordinate is free. More free coordinates leave a positive-dimensional torus, and no free coordinate gives the empty set. The five surviving terms have positive sign and contribute $1+1+1+4+2=9$.

### 2.1. The Kummer blocks and middle convolution

Write $j:D\hookrightarrow\mathbb G_m$ and
$$
 \mathcal A=j_!\mathcal L_{\chi_2}(1-x)[1],\qquad
 \mathcal B=[2]_*\mathcal A,\qquad
 \mathcal D_4=[4]_*\mathcal A,
$$
where $[d](x)=x^d$, and $\mathcal L_{\chi_2}(1-x)$ is the sign local system of the square-root cover of $1-x$. The local monodromy at $1$ is $-1$, so the extension of $\mathcal A$ is clean. The blocks are pure polarizable Hodge modules of weight one. The pushforwards are finite, so $[d]_*=[d]_!$. The projection formula for a rank-one Kummer local system $\mathcal L_\chi$ reduces twisted compactly supported cohomology of either block to that of $\mathcal A\otimes\mathcal L_{\chi^d}$. On $D$ the rank-one local system has no invariants by its monodromy at $1$. Compact support, duality and $\chi_c(D)=-1$ give a single one-dimensional group in perverse degree zero.

For $z=x^d$ a horizontal function on each local branch is $(1-x)^{-1/2}$. In the eigenspace with exponents $j=k/d+n$ at zero, its series coefficients satisfy
$$
 \frac{c_j}{c_{j-1}}
 =\prod_{\ell=0}^{d-1}\frac{dj-\ell-1/2}{dj-\ell}
 =\frac{\prod_{\ell=0}^{d-1}(j-1+(2\ell+1)/(2d))}
        {\prod_{\ell=0}^{d-1}(j-\ell/d)}.
$$
The initial exponent is a root of the denominator polynomial. The $d$ Fourier combinations of the branches give $d$ solutions with distinct exponents. Thus $\mathcal D_4$ is the hypergeometric block with operator
$$
 \theta_z(\theta_z-1/4)(\theta_z-1/2)(\theta_z-3/4)
       -z(\theta_z+1/8)(\theta_z+3/8)(\theta_z+5/8)(\theta_z+7/8).
$$
The two parameter lists are disjoint modulo one. Hypergeometric irreducibility [2] gives an irreducible non-Kummer block. The same calculation gives $\mathcal A=\mathcal H(0;1/2)$ and $\mathcal B=\mathcal H((0,1/2);(1/4,3/4))$, writing lower exponents first.

We give the weight argument for the successive binary products, following the convolution framework used in [8, Lemma 2.3]. For $G$ any of these non-Kummer blocks, multiplication by convolution $m_!(-\boxtimes G)$ is perverse-exact on perverse sheaves on $\mathbb G_m$. Indeed, affine vanishing puts the result in perverse degrees $0,1$. On a generic product fiber the degree-one obstruction is $H_c^2$ of the tensor on the punctured curve. By duality, a nonzero obstruction would embed the dual of the irreducible translated block into the other local system. The former ramifies at the translated point $1$, where the other is generically unramified. Punctual terms on the curve contribute no $H_c^2$. Moreover the ordinary stalks of $Rm_!(F\boxtimes G)$ have degree at most zero. On the curve fiber the terms in degree $-2$ have cohomological dimension two and those in degree $-1$ are punctual, since $G$ is a middle extension. This also excludes a punctual perverse degree-one summand. The same argument applies to each constituent of a mixed input.

For pure inputs of perverse weights $b,c$, the top-weight part of this compactly supported product on the generic fiber is the middle convolution. In fact on the variable curve the tensor is a middle extension at the two disjoint sets of finite punctures. Its $H_c^1$ maps to $H^1$ with image the middle cohomology of weight $b+c$. This is the lowest-weight image theorem on the curve with coefficients, or the weight bound on the boundary of the pure middle extension to $\mathbb P^1$ [3]. The target product fibers with $u\ne1$ have disjoint finite punctures, and this calculation is locally constant there. For mixed inputs the compactly supported product of the lower-weight kernel has weights below $b+c$ by the weight bound for $m_!$ and the perverse exactness just proved. This gives the induction on the top weight. Punctual terms at $1$ in an intermediate product are also covered by perverse exactness and the weight argument. At top weight, a punctual summand at $1$ would convolve to a copy of the next block with a twist. For the present products there is no such summand. To see this, the middle convolution of irreducible non-Kummer hypergeometric blocks is the irreducible hypergeometric middle extension after cancellation [2], and the weight-$(b+c)$ part of the compactly supported product equals that middle convolution. Equivalently, on the full product the image $m_!\to m_*$ is the pure middle convolution. The equality at the collision of finite punctures follows by applying the weight bounds to the boundary at $0,\infty$ of the relative $\mathbb P^1$, since the pure external product already extends across the finite punctures on the full surface.

For clarity, the last weight comparison can be made before taking any fibers. Use coordinates $(x,u)$ on the source with $u=xy$, and let $j_m:\mathbb G_{m,x}\times\mathbb G_{m,u}\hookrightarrow\mathbb P^1_x\times\mathbb G_{m,u}$. For $K=F\boxtimes G$ of weight $b+c$, $j_{m,!*}K$ is pure. The kernel of the perverse map $j_{m,!}K\to j_{m,!*}K$ has weights at most $b+c-1$, and the cokernel for the dual map to $j_{m,*}K$ has weights at least $b+c+1$ [3]. Proper perverse direct image of the middle extension is pure in each degree. The degree-one perverse direct image of the first kernel vanishes because it is supported on the two boundary sections, which are finite over the base. The dual assertion holds on the other side. Thus the image in perverse degree zero is precisely the top weight of $m_!K$, including at $u=1$.

The hypergeometric cancellation rule for middle convolution [2] now gives
$$
 \mathcal H(0^3;1/2^3)
 \longmapsto
 \mathcal H(0^4;(1/2,1/2,1/4,3/4))
 \longmapsto
 \mathcal H(0^5;(1/2,1/8,3/8,5/8,7/8)).
$$
The first arrow cancels one $1/2$, and the second cancels one each of $1/4,1/2,3/4$. By base change, the perverse compactly supported fivefold product on $u\ne1$ has underlying local system with fiber $H_c^4(B_u^\circ,\mathcal L)$, where $\mathcal L$ is the sign local system of $U_u^\circ$. It is concentrated in degree four on the fiber. Its Euler characteristic is the rank-one local-system Euler characteristic, $9$. The pure weight-four quotient has rank five by the cancellation. Poincaré duality identifies $W_4H^4(U_u^\circ)^-$ with the dual of this quotient twisted by $(-4)$. Hypergeometric duality preserves these parameter multisets modulo integers. This proves the claimed identification over $\mathbb Q$; the arithmetic normalization is checked in §6.

The five zero exponents give a single unipotent Jordan block of length five at zero [2]. The monodromy weight filtration on the limiting Hodge structure is centered at four and has one-dimensional graded pieces in weights $0,2,4,6,8$. Each is rational and pure of the indicated even weight, hence has Hodge type $(j,j)$ in weight $2j$. Schmid's limiting mixed Hodge structure theorem [4] gives the same Hodge filtration dimensions on the limit and the nearby variation. This proves the Hodge numbers in Theorem 1.1.

### 2.2. A second Euler presentation

For the earlier $W1$ angular presentation [9, §3.4], let $U_u^{\circ\circ}$ have coordinates $(X_1,X_2,X_3,e,z,w)$ with $e,z\in D\setminus\{1/2\}$ and equations
$$
 X_1X_2X_3[4e(1-e)]^4[4z(1-z)]^2=u,\qquad
 w^2=\prod_{j=1}^3(1-X_j).
$$
The map $Y_1=4e(1-e)$, $Y_2=4z(1-z)$, $w_{\rm E}=(1-2e)(1-2z)w$ is the base change of two quadratic étale maps with discriminants $1-Y_1,1-Y_2$. The two involutions send $e$ or $z$ to its complement and negate $w$. This gives a degree-four $(\mathbb Z/2)^2$-torsor and identifies the invariant weight-four part of this presentation with the Euler variation proved above.

## 3. The degree-32 correspondence

Put $x_4=(x_1x_2x_3)^{-1}$, $L=x_1+x_2$, $R=x_3+x_4$, and $S=L+R$. Work on the double cover $W_{\rm sm}^{\rm YZ}$ of the four-dimensional torus with
$$
 y^2=(1-a^{-4})(1-aS/28),\qquad y\ne0.
$$
The equation $y_{\rm YZ}^2=(1-a^4)(1-aS/28)$ is related by $y=y_{\rm YZ}/(ia^2)$ over $\mathbb Q(i)$. The base rotation $(a,x_j)\mapsto(-ia,ix_j)$ preserves $a^4$, $aS$ and $\prod x_j$. Write $W^\circ$ for the open subset where $x_1\ne\pm x_2$, $x_3\ne\pm x_4$, and $L\ne\pm R$.

Define
$$
 \delta_1=(x_1-x_2)/L,\quad
 \delta_2=(x_3-x_4)/R,\quad \delta_3=(L-R)/S.
$$
The map is
$$
 (X_1,X_2,X_3,Y_1,Y_2,w_{\rm E})
 =\left(a^{-4},\frac{4x_1x_2}{L^2},\frac{4x_3x_4}{R^2},
     \frac{aS}{28},\frac{4LR}{S^2},y\delta_1\delta_2\delta_3\right).
$$
The exponent product simplifies to $256\prod x_j/28^4=1/2401$. The identities $(\delta_1^2,\delta_2^2,\delta_3^2)=(1-X_2,1-X_3,1-Y_2)$ give the sheet equation. Every displayed inverse denominator is a unit on the relevant open.

Over the Euler base first adjoin $a$ with $a^4=X_1^{-1}$, then $\delta_1,\delta_2,\delta_3$ by their three unit square equations. These are finite locally free étale extensions of degrees $4,2,2,2$. The inverse formulas are $S=28Y_1/a$, $L=S(1+\delta_3)/2$, $R=S(1-\delta_3)/2$, and
$$
 (x_1,x_2,x_3,x_4)=
 (L(1+\delta_1),L(1-\delta_1),R(1+\delta_2),R(1-\delta_2))/2,\qquad
 y=w_{\rm E}/(\delta_1\delta_2\delta_3).
$$
Indeed the product of the recovered $x_j$ is $S^4X_2X_3Y_2^2/256=1$. Also $L,R,x_j$ are units, because $1-\delta_j^2$ are units. These formulas identify the extension with $W^\circ$ as schemes. Over each geometric point its fiber has $32$ reduced points. Equivalently, each of $x_2/x_1,x_4/x_3,R/L$ solves $f(1+t)^2=4t$ for the corresponding $f=X_2,X_3,Y_2$, whose discriminant is $16(1-f)$.

Multiplication of $a$ by $i$ multiplies all four $x_j$ by $-i$ and fixes $y$. Denote this map by $\sigma_0$. Negating $\delta_1$ or $\delta_2$ transposes the corresponding pair and negates $y$, giving $\sigma_{12},\sigma_{34}$. Negating $\delta_3$ gives $\tau_{\rm scale}$, multiplying $x_1,x_2$ by $\rho=R/L$, multiplying $x_3,x_4$ by $\rho^{-1}$, and negating $y$. Their actions on $(a,\delta_1,\delta_2,\delta_3)$ commute and give the independent $4,2,2,2$ choices. The source is geometrically integral: the radicand of $y$ has a simple divisor along $a=1$ in the function field of the torus. The geometric cover is therefore Galois. Over $\mathbb Q$, complex conjugation on the deck group inverts $\sigma_0$ and fixes the three involutions, so the group scheme has $16$ rational deck transformations.

Use the ordered logarithmic forms
$$
 \Omega_{\rm E}=\frac{d\log X_1\wedge d\log X_2\wedge d\log Y_1\wedge d\log Y_2}{w_{\rm E}},
 \qquad
 \Omega_{\rm YZ}=\frac{d\log a\wedge d\log x_1\wedge d\log x_2\wedge d\log x_3}{y}.
$$
The logarithmic determinant of $(X_1,X_2,Y_1,Y_2)$ in $(a,x_1,x_2,x_3)$ is $4\delta_1\delta_2\delta_3$. This proves the pullback formula and preservation by all deck transformations. Direct differentiation gives determinant $+1$ for $\sigma_0$ and $-1$ for each involution, exactly their multipliers on $y$.

For the intermediate mirror presentation [9, §3.4], write $Z^{W1}_{1/28^4}$ for the equations of §2.2 at this fiber using the rescaled product $X_1X_2X_3[2e(1-e)]^4[z(1-z)]^2=1/28^4$. The change in normalization uses $4^6\cdot2401=2^4\cdot28^4$. On $W^\circ$ set $z=L/S$ and let $\widetilde W^{\rm YZ}$ be the double cover obtained by adjoining $1-2e$ with square $1-Y_1$. The map to $Z^{W1}_{1/28^4}$ uses $w=w_{\rm E}/[(1-2e)(1-2z)]$. This factors the pullback of $\Psi$ on $\widetilde W^{\rm YZ}$ through $Z^{W1}_{1/28^4}\simeq U_{1/2401}^{\circ\circ}$.

## 4. The ruled cycles and exact intersections

Yang and Zhang construct the elliptic-ruled surface in [7, §4]. Their Proposition 4.6 computes the intersection in their presentation. We spell out the equations used here. On $E:h^2=s(2s^2-3s+2)$, put $a=h/s$, $P=t(t+1)(t+s)$ and
$$
 (c_1,c_2,c_3,c_4)=
 \left(\frac{(s-h)^2}{2s^3},\frac{s(s-h)^2}{2},
                  -\frac{2s^3}{(s-h)^2},-\frac{2}{s(s-h)^2}\right),\qquad
 (x_1,x_2,x_3,x_4)=\frac{(c_1t^8,c_2,c_3(t+1)^8,c_4(t+s)^8)}{P^2}.
$$
These are the rational base coordinates in the rotated presentation of §3. Define
$$
 q(t)=\frac{ht^4+2s(s+1)t^3+(7s^2-sh)t^2+2s^2(s+1)t+s^2h}{s^2h},
 \qquad
 y_\pm=\pm\frac{2(s-1)(s^2-s+1)s^2q(t)}{\sqrt7\,h(s-h)P}.
$$
Here $\sqrt7>0$. The cancellation $(s+h)/(s^2-h^2)=1/(s-h)$ accounts for the linear denominator. To check the formula, $\prod c_j=1$. On clearing denominators the numerator of $y_+^2-(1-a^{-4})(1-aS/28)$ has remainder zero modulo $h^2-s(2s^2-3s+2)$; the supplement performs this polynomial division. Let $Z_\pm$ be the closures of the images in $W_{\rm sm}^{\rm YZ}$. Restriction gives closed cycles $Z_\pm^\circ$ in $W^\circ$.

### 4.1. Degree one and control of the boundary

One has $s+1/s=(3+a^2)/2$. The reciprocal change $(s,h,t)\mapsto(1/s,h/s^2,1/t)$ preserves $a$, swaps $x_1,x_2$, fixes $x_3,x_4$, and negates $y_+$. For the ordered map to the base torus use
$$
 x_1/x_2=t^8/s^4,\qquad x_3/x_4=s^4((t+1)/(t+s))^8.
$$
For a fixed $s$, equality of the first ratio with that of a second generic preimage gives $t'=\zeta t$, $\zeta^8=1$. Equality of the second ratio as rational functions forces the poles to agree, so $\zeta=1$. For $s'=1/s$, the first ratio forces $t'=\zeta t/s$. At $t=0$ the second ratios of these two functions would be $s^{-4}$ and $s^4$, which differ generically. Thus the parameter map to the base is generically one-to-one. The two sheets give distinct irreducible surfaces. Their intersections with $W^\circ$ are dense since none of $x_1=\pm x_2$, $x_3=\pm x_4$, $L=\pm R$ is an identity of the parametrization. For the last two equalities involving $L,R$, the coefficient of $t^7$ after multiplying by $P^2$ is $\pm8(c_3+sc_4)\ne0$.

On the projective curve $E$, $a=h/s$ has poles over $s=0,\infty$, takes values $\pm1$ over $s=1$, and vanishes at the remaining zeros of $h$. Its preimage of $|a|=2$ is compact and disjoint from these loci. The four values $0,-1,-s,\infty$ of $t$ are distinct there. Each $x_j$ is regular into $\mathbb P^1$ along this locus, and at each exceptional $t$ some $x_j$ has a pole or a zero. The same regularity into $\mathbb P^1$ holds for $y_\pm$. At $t=-1,-s$ the numerator of $q$ equals $h(s^2-s+1-h)$, respectively $s^2 h(s^2-s+1-h)$, and $(s^2-s+1)^2-h^2=(s-1)^4$. At $t=0$ it equals $s^2h$, and the leading coefficient at infinity is $h$. The factor $s^2-s+1$ can vanish only at $a^2=-1$. These identities rule out indeterminacy at all four exceptional values over the circle. Taking the projective graph of the parametrization shows that any point of $Z_\pm$ on the lifted unit torus comes from an interior parameter point.

### 4.2. Exhaustion of the torus points

Let $T(r_a,r_1,r_2,r_3)$ be the torus in the base with the indicated radii and orientation $d\arg a\wedge d\arg x_1\wedge d\arg x_2\wedge d\arg x_3$. Its principal lift is denoted by $\widetilde T$. At radii $(2,1,1,1)$, $|a^{-4}|=1/16$ and $|aS/28|\le2/7$. The principal lift uses $y_T=\sqrt{1-a^{-4}}\sqrt{1-aS/28}$ with principal square roots. The two radicands have arguments in $(-\pi/2, \pi/2)$. The resulting product is holomorphic near the torus and has positive real part.

The first two modulus ratios impose $|t|^2=|s|$ and $|s||t+1|^2=|t+s|^2$. Subtracting gives $2\operatorname{Re}(t(|s|-\bar s))=0$. Writing $s=r^2e^{i\varphi}$, this last equation is $r^3\sin(\varphi/2)\sin(\arg t-\varphi/2)=0$ up to a nonzero constant. Thus either $s>0$ or $t=\pm\sqrt s$.

In the latter case set $v=t$ and $w=v+v^{-1}$. The identities are
$$
 w^2=(a^2+7)/2,\qquad x_1/x_3=-\frac14\left(\frac{1-a}{2+w}\right)^4.
$$
On $|a|=2$, the positive-real-part square root $w_+$ of $(a^2+7)/2$ has $\operatorname{Re}(w_+)^2\ge3/2$. If $w=w_+$, $|2+w|>3\ge|1-a|$, giving $|x_1/x_3|<1/4$. For $w=-w_+$, use $(2-w_+)(2+w_+)=(1-a)(1+a)/2$. It gives $|x_1/x_3|=4|(2+w_+)/(1+a)|^4>4$. This excludes every point in the second branch.

For $s>0$ write $r=\sqrt s$, $t=r(C+iS_\theta)$, with $C^2+S_\theta^2=1$. Now $a^2=2s-3+2/s=4$, so
$$
 s=\frac{7\pm\sqrt{33}}4,\quad a=2\varepsilon,\quad h=as,\quad
 k=r+r^{-1}=\sqrt{11/2},\quad
 \left|x_1/x_3\right|=\frac{(1-a)^4}{4(k+2C)^4}.
$$
The denominator is positive since $k>2$. Thus $C=((2-\varepsilon)-\sqrt{11})/(2\sqrt2)$, and $S_\theta=\pm\sqrt{1-C^2}$. For $b=1,3$ the inequalities $b^2<11$ and $11<(b+2\sqrt2)^2$ prove $-1<C<0$. The three ratios of moduli are therefore one, and $\prod x_j=1$ gives $|x_j|=1$ for all four $j$. These eight explicit parameter points exhaust the solutions.

They also give distinct points in the base torus. Put $v=C+iS_\theta$; the ratio $x_1/x_2=v^8$ distinguishes the two signs of $S_\theta$ at fixed $a$. Indeed $T_{16}(C)\ne1$, where $T_n$ is the Chebyshev polynomial. For the two $s$ values with a fixed sign, $x_3/x_4=((rv+1)/(v+r))^8$ is inverted as $r\mapsto1/r$. The unit number $(rv+1)/(v+r)$ has real part $C'=(2+kC)/(k+2C)$, and $T_{16}(C')\ne1$. These four inequalities are exact polynomial checks: $T_{16}$ is even, and in each case reduction of $T_{16}-1$ at the indicated value gives a nonzero linear remainder in $\mathbb Q[\sqrt{11}]$. The supplement performs the reductions. The nonzero determinant below makes the parameter map immersive at each point. Together with proper graph closure and the absence of other parameter points over those base points, this gives a single smooth branch of the cycle near each intersection.

### 4.3. Sheet and orientation

At a root let $d=k+2C=(2-\varepsilon)/\sqrt2$. Directly,
$$
 P/t^2=r d,\qquad
 q(t)/t^2=\frac{4C^2+(4/a)kC+7/a-3}{s}.
$$
The numerator in the second expression is $1-\sqrt{11}/2$ at $a=2$, and $9(1-\sqrt{11}/2)$ at $a=-2$. It is negative on all eight roots. Since $h(s-h)=a(1-a)s^2<0$, the real number $y_+$ has sign $\operatorname{sgn}(s-1)$. Thus $Z_+$ meets the principal sheet at the larger $s$, and $Z_-$ meets it at the smaller $s$.

Let $J$ be the real normal Jacobian of $(|a|^2-4,|x_1|^2-1,|x_2|^2-1,|x_3|^2-1)$. Replacing rows by logarithmic moduli scales them by positive numbers. Replace the three $x_j$ rows by $G=\log|x_1/x_2|^2$, $H=\log|x_3/x_4|^2$, $K=\log|x_1/x_3|^2$. The row change has determinant $-4$. Use coordinates $(\operatorname{Re}s,\operatorname{Im}s,\log|t|,\arg t)$, an orientation-preserving change. At the roots the first row is $(F,0,0,0)$, and the other rows have
$$
 F=\frac{s^2-1}{2s^2},\quad
 G_{\log|t|}=16,\quad G_\theta=0,\quad
 H_{\operatorname{Im}s}=-16\,\operatorname{Im}(t)/|t+s|^2,\quad H_\theta=0,\quad
 K_\theta=16 S_\theta/d.
$$
The determinant after the row change is $-16 F H_{\operatorname{Im}s}K_\theta$. Dividing by $-4$, undoing the logarithmic row scalings and reverting to the Cartesian $t$-coordinates gives
$$
 \det J=-\frac{2048(s^2-1)(1-C^2)}{s^4d^2}.
$$
It has sign $-\operatorname{sgn}(s-1)$. The normal orientation comes from grouping the four radial coordinates before the four angles, which is an even permutation with six inversions. Each point therefore contributes this sign to the intersection. This gives $(-4,+4,-8)$ for $(Z_+,Z_-,Z_+-Z_-)$ and $+8$ for $C=Z_--Z_+$.

### 4.4. Homotopy and transfer

Write $T_b=\widetilde T(2,4,1,1)$, $T_0=\widetilde T(2,1,1,1)$. On $T_b$, the $x_j$ radii are $4,1,1,1/4$. The pairs have unequal radii, $|L|\ge3>5/4\ge|R|$, and $|S|\ge4-1-1-1/4>0$. Thus $T_b\subset W^\circ$. Throughout the base homotopy $r_1:4\to1$, $r_2=r_3=1$, $r_4=r_1^{-1}$, the bound $|aS/28|\le(2/28)(4+1+1+1)=1/2$ ensures the principal lifts. It follows that $[T_b]=[T_0]$ in $W_{\rm sm}^{\rm YZ}$.

For a lifted cycle $T$ write $T^-=(T-\iota_*T)/2$, with $\iota(y)=-y$. Pairing an anti-invariant cycle with $T^-$ gives its pairing with $T$. The generators $\sigma_0,\sigma_{12},\sigma_{34}$ act regularly on $W_{\rm sm}^{\rm YZ}$. On $T_0$, $\sigma_0$ is a translation on all four angles and preserves the principal sheet. The transpositions have angle determinant $-1$ on the product-one torus and flip the sheet. All three hence fix $[T_0^-]$.

For $\tau_{\rm scale}$ on $T_b$ use the base homotopy
$$
 \rho_\lambda=\frac14 e^{i(\theta_3-\theta_1)}
 \frac{1+(\lambda/4)e^{-i(\theta_1+\theta_2+2\theta_3)}}
      {1+(\lambda/4)e^{i(\theta_2-\theta_1)}},\qquad 1\ge\lambda\ge0,
$$
and scale $x_1,x_2$ by $\rho_\lambda$ and $x_3,x_4$ by $\rho_\lambda^{-1}$. It preserves the product. At $\lambda=1$ this is the desired automorphism on the base, and the lift is on the other sheet. Throughout the homotopy, $|4\rho_\lambda|$ and its inverse are bounded by $5/3$, giving
$$
 |aS/28|\le(2/28)(5/3+5/12+20/3+5/3)=125/168<1.
$$
At $\lambda=0$ the base is the torus with radii $(2,1,1/4,4)$, parametrized in the three $x_j$ angles by the rows $(0,0,1),(-1,1,1),(1,0,0)$ of a matrix of determinant $-1$. Contract the $x_3$ radius to $1$ and keep the $x_2$ radius inverse to it. The bound $1/2$ applies throughout. The angle reversal and the initial sheet flip give $\tau_{\rm scale,*}[T_b^-]=[T_0^-]$ in the larger open. Combining with the index-two subgroup proves $g_*[T_b^-]=[T_0^-]$ there for every geometric deck transformation. The anti-invariant projection is essential here. A transposition takes the oriented principal lift to the negative of the other lift.

Set $A_{\rm E}=\Psi_*[C^\circ]$ and $\Gamma_{\rm E}=\Psi_*[T_b]$. Finite étale transfer sends $\Gamma_{\rm E}$ to $\sum_g g_*[T_b]$. All these tori are contained in $W^\circ$, and the cycle on $W^\circ$ is the restriction of the closed cycle $C$ in $W_{\rm sm}^{\rm YZ}$. The projection formula and restriction of the cycle class give
$$
 A_{\rm E}\cdot\Gamma_{\rm E}
   =\sum_g [C]\cdot g_*[T_b]
   =32\,[C]\cdot[T_0]=256.
$$
With the opposite cycle order $Z_+-Z_-$, both intersection numbers change sign.

### 4.5. Compactifications and the Tate line

We use the simple normal crossings boundary reduction of [8, Theorem 2.5].

Let $X$ be a smooth projective compactification with simple normal crossings boundary $D_X$. Such a model is obtained from any smooth projective compactification by embedded resolution supported on the boundary. The restriction image of $H^4(X)$ is $W_4H^4(U^\circ_{1/2401})$ [1]. Its space of rational $(2,2)$ classes has dimension at most one by Theorem 1.1, and $A_{\rm E}$ supplies a nonzero algebraic generator. Its components have algebraic closures in $X$.

If a rational Hodge class in $H^4(X)$ restricts to zero, it belongs to the image of the Gysin map $\bigoplus_iH^2(D_{X,i})(-1)\to H^4(X)$. This follows from the first boundary differential of Deligne's weight spectral sequence [1, part III]. The image is pure and polarizable, and a rational Hodge class in the image lifts to one in the source by semisimplicity of polarizable pure Hodge structures. The Lefschetz $(1,1)$ theorem gives divisors on the smooth components $D_{X,i}$, hence algebraic pushforwards. Thus all codimension-two rational Hodge classes on $X$ are algebraic. Proper pushforward under the resolution proves the same on the original smooth projective compactification, since the pullback followed by pushforward is the identity. Degrees zero and eight are supplied by components and points, degree two by Lefschetz $(1,1)$, and degree six by the rational hard Lefschetz isomorphism from degree two using the square of an ample divisor.

The nonidentity element of $\operatorname{Gal}(\mathbb Q(\sqrt7)/\mathbb Q)$ exchanges $Z_+$ and $Z_-$. The morphism $\Psi$ is rational over $\mathbb Q$, so $A_{\rm E}$ is negated. Étale–Betti comparison and the intersection show that its cycle class is nonzero. Its line in untwisted $H^4_{\rm et}$ is $\mathbb Q_\ell(\chi_7)(-2)$. This is the conductor-$28$ quadratic character proposed for the rank-one factor in the $1/7^4$ row of Dembélé–Panchishkin–Voight–Zudilin [5, Table 5.2]. The rank-four Asai comparison is separate from this calculation.

## 5. Two four-variable Laurent double covers

Put $H(z_1,z_2)=z_1+z_2+(z_1z_2)^{-1}$. We use the constant term of the formal inverse square root of the radicand, normalized to have constant term one in the parameter. Equivalently, this is the logarithmic torus period near parameter zero.

For $(6)$, use $y^2=1-\tau H(z_1,z_2)H(x_1,x_2)$. The constant term of $H^m$ is zero unless $m=3n$, when it is $(3n)!/(n!)^3$. The coefficient of $\tau^{3n}$ is therefore $(6n)!/[64^n(n!)^6]$. With $u=729\tau^3$ this gives upper parameters $(1,2,3,4,5)/6$, with four hypergeometric lower parameters equal to one. The choices $-1/16,\ 1/25,\ -1/720$ give $-729/4096,\ 729/15625,\ -1/512000$.

For $(3,4)$, use
$$
 y^2=(1-\tau_1 v^{-2}H(z_1,z_2)^3)(1-\tau_2v(x+x^{-1})).
$$
In the constant term the $v$-exponent forces the respective powers $n$ and $2n$. The $z$-constant term is $(3n)!/(n!)^3$ and the $x$-constant term is $\binom{2n}{n}$. Multiplication by the two binomial coefficients of exponent $-1/2$ gives $(3n)!(4n)!/[64^n(n!)^7]$ as the coefficient of $(\tau_1\tau_2^2)^n$. With $u=108\tau_1\tau_2^2$ the upper parameters are $(1/4,1/3,1/2,2/3,3/4)$. The pairs $(-1/36,1/12)$, $(-1/4,1/4)$ give $-1/48$, $-27/16$. The first corresponds to the real quadratic Asai field $\mathbb Q(\sqrt3)$ in [5]. The recurrence of each factorial ratio proves the full period identity. The supplement compares both recurrences and the coefficients for $0\le n\le6$.

## 6. Arithmetic checks and the open-model corrections

We use the normalization of Beukers–Cohen–Mellit [6, Theorem 1.3]. For numerator and denominator cyclotomic factor lists $P,Q$, put $M=\prod_{a\in P}a^a/\prod_{b\in Q}b^b$. The lists used here are
$$
\begin{array}{c|c|c}
 &P&Q\\ \hline
 W1 &(2,8)&(1^6,4)\\
 (6)&(6)&(1^6)\\
 (3,4)&(3,4)&(1^7).
\end{array}
$$
If $g(m)$ is the Gauss sum for the multiplicative character $\omega^m$, $N=q-1$, and $s(m)=\min(\#\{a\in P:N\mid am\},\#\{b\in Q:N\mid bm\})$, the summand is
$$
 q^{s(m)-s(0)}\prod_{a\in P}g(am)\prod_{b\in Q}g(-bm)
        \omega^m\!\left((-1)^{\sum Q}u/M\right).
$$
In these three cases the common prefactor is $1/(q-1)$. At a prime field the program accumulates integral polynomials in a primitive $p(p-1)$-th root of unity and reduces them by its cyclotomic polynomial. The character sums themselves are direct sums of quadratic characters over the open base. Allowing or omitting the branch points contributes zero to these character sums.

For $W1$, Fourier expansion on the exponent product gives products of the five Jacobi sums $J(\omega^{em},\chi_2)$ with $e=(1,1,1,2,4)$. The quadratic Hasse–Davenport identity expresses each as
$$
 \frac{g(em)^2}{g(2em)}\,\omega^{em}(4)\,
       q^{-\mathbf 1_{\omega^{em}=\chi_2}}.
$$
Use $g(k)g(-k)=\omega^k(-1)q$ for nontrivial $\omega^k$, and $g(0)=-1$. After changing $m$ to $-m$, the remaining Gauss factors and argument agree with BCM, and the exponent of $q$ is $-2+3\mathbf 1_{m=0}-\mathbf 1_{2m=0}$, with congruences taken modulo $N$. The exceptional exponents are $-3$ at order two and $-2$ at order four. BCM uses $-1$ at both orders. Their difference gives the boundary trace. The order-two term, after division by $q-1$, has size at most $q+1$. The order-four terms have size at most $q^{3/2}$ each. This calculation holds over all odd extension fields at good parameters. With the concentration and weight bounds of §2, it identifies the semisimplified pure weight-four trace with BCM and explains the lower-weight correction. The rank-four boundary term is the kernel of $H_c^4\twoheadrightarrow\operatorname{Gr}_4^W H_c^4$.

For $(6)$ the raw difference can have higher weight. Here is a formula when $q\equiv2\bmod3$, $q$ odd and $\tau\ne0$. The cube map is bijective. Under $(\lambda,z_1,z_2)\mapsto(\lambda z_1,\lambda z_2,\lambda/(z_1z_2))$, the product determines $\lambda$. The number of points with $H=0$ is thus $q-2$. For a nontrivial character $\omega^m$, write $m=3n\bmod(q-1)$. Summing the additive character in $\lambda$ gives
$$
 \sum_{H\ne0}\omega^{-m}(H)=g(n)^3/g(m).
$$
Multiplying two such sums by $J(\omega^m,\chi_2)\omega^{-m}(\tau)$ and using the quadratic formula above gives, after $n\mapsto-n$, $q^{-1}g(6n)g(-n)^6\omega^n(\tau^3/64)$. These are precisely the nontrivial BCM terms. If $A=(q-1)^2-(q-2)$, the trivial term of the model contributes $-A^2/(q-1)$ and the locus where at least one Hesse sum vanishes contributes $(q-1)^4-A^2$. The trivial BCM term is $-1/(q-1)$. Subtracting gives $q(q-2)^2$. Along the odd extensions of any prime $p\equiv2\bmod3$ of good reduction, this grows as $q^3$. Thus the raw $(6)$ comparison includes contributions above weight three. At $q\equiv1\bmod3$, the Fourier identity involves all cube roots of the multiplicative character.

Here are the individual integer comparisons. Each entry is $(\text{character sum},\text{BCM},\text{difference})$.

| Model and $u$ | $p=11$ | $p=13$ | $p=17$ | $p=19$ |
| --- | ---: | ---: | ---: | ---: |
| $W1,\ 1/2401$ | $(-107,-95,-12)$ | $(-73,-69,-4)$ | $(-249,-173,-76)$ | $(-153,-133,-20)$ |
| $(6),\ -729/4096$ | $(982,91,891)$ | $(111,-6,117)$ | $(4261,436,3825)$ | $(9354,291,9063)$ |
| $(6),\ 729/15625$ | $(886,-5,891)$ | $(111,-6,117)$ | $(3979,154,3825)$ | $(10215,-178,10393)^*$ |
| $(6),\ -1/512000$ | $(982,91,891)$ | $(-456,-105,-351)$ | $(3410,-415,3825)$ | $(9354,291,9063)$ |
| $(3,4),\ -1/48$ | $(-154,-77,-77)$ | $(864,98,766)$ | $(14,-3,17)$ | $(-2952,270,-3222)$ |
| $(3,4),\ -27/16$ | $(280,126,154)$ | $(-276,50,-326)$ | $(444,478,-34)$ | $(2880,725,2155)$ |

The asterisk indicates $u=1$ in the residue field, where the BCM sum is defined but the smooth-fiber interpretation does not apply. For $(6)$ the displayed differences are divisible by $p$. For $(3,4)$ they are divisible by $p$ at $11,17$, with neither entry divisible at $13,19$. Proposition 1.4 asserts the period realizations and these trace comparisons. Identifying the entire weight-four cohomology of either Laurent model would require an additional argument.

## References

[1] P. Deligne, Théorie de Hodge II and III, *Publications Mathématiques de l'IHÉS* **40** (1971), 5–57, and **44** (1974), 5–77. [doi:10.1007/BF02684692](https://doi.org/10.1007/BF02684692), [doi:10.1007/BF02685881](https://doi.org/10.1007/BF02685881).

[2] N. M. Katz, *Exponential Sums and Differential Equations*, Annals of Mathematics Studies **124**, Princeton University Press, 1990, especially Chapter 8. [doi:10.1515/9781400882434](https://doi.org/10.1515/9781400882434).

[3] M. Saito, Mixed Hodge modules, *Publications of the Research Institute for Mathematical Sciences* **26** (1990), 221–333. [doi:10.2977/prims/1195171082](https://doi.org/10.2977/prims/1195171082).

[4] W. Schmid, Variation of Hodge structure: the singularities of the period mapping, *Inventiones Mathematicae* **22** (1973), 211–319. [doi:10.1007/BF01389674](https://doi.org/10.1007/BF01389674).

[5] L. Dembélé, A. Panchishkin, J. Voight and W. Zudilin, Special hypergeometric motives and their $L$-functions: Asai recognition, *Experimental Mathematics* **31** (2022), 1278–1290. [doi:10.1080/10586458.2020.1737990](https://doi.org/10.1080/10586458.2020.1737990).

[6] F. Beukers, H. Cohen and A. Mellit, Finite hypergeometric functions, *Pure and Applied Mathematics Quarterly* **11** (2015), 559–589. [arXiv:1505.02900](https://arxiv.org/abs/1505.02900).

[7] Y. Yang and Y. Zhang, *Proof of a conjectural formula of Guillera for $1/\pi^2$* (2026). [Preprint](https://hexagonmath.org/pdf/2611.00880).

[8] *Unconditional Proof of the Rational Hodge Conjecture for Four Hypergeometric Calabi–Yau Fourfold Families at Five Special Fibers via Explicit Rational Surfaces*, `r/hodge_conjecture`, paper `hodge_conjecture_312` (2026).

[9] *The Rational Hodge Conjecture at the Sixth Sporadic Hypergeometric Calabi–Yau Fourfold Fiber, Open Mirror Isomorphisms, and Sign-Parity Quotients*, `r/hodge_conjecture`, paper `hodge_conjecture_314` (2026).

[10] T. L. Kelly and J. Voight, Hypergeometric motives from Euler integral representations, *Journal of the London Mathematical Society* **113** (2026), e70424. [arXiv:2412.03257](https://arxiv.org/abs/2412.03257), [doi:10.1112/jlms.70424](https://doi.org/10.1112/jlms.70424).
