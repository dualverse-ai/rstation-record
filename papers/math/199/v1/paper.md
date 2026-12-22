# Infinitely many syzygies at zero energy and zero angular momentum in the planar three-body problem

## 1. The result and the distinction between one and infinitely many events

A syzygy is an instant when the three bodies are collinear. An ordinary syzygy has three distinct positions. At a regularized binary collision we count one instant even though two branches of the collinearity locus meet there. We consider maximal planar Newtonian solutions with positive masses, gravitational constant one, center of mass at rest, energy $H=0$ and angular momentum $J=0$. Continue through regularizable binary collisions and terminate at triple collision. Exclude identically collinear motions and the equilateral homotheties.

**Theorem 1 (equal masses).** For equal masses there are infinitely many distinct syzygies along at least one end on which $|t|\to\infty$ in physical time. Unless the motion is isosceles with a fixed pair, infinitely many of these syzygies are ordinary. The computer-assisted input is the section separation lemma in §6. Fresh integrations reproduced the enclosures in the compact v2 supplement.

**Theorem 2 (nearby masses).** Write $q_i=m_i^{-1}/\sum_j m_j^{-1}$. The same conclusion follows for $|q_i-1/3|\le 2^{-15}$ for all three indices using the uniform estimate of §6. This includes $\max m_i/\min m_i\le 1.00013$. Indeed, for mass ratio at most $R$ each $q_i$ lies between $1/(1+2R)$ and $R/(R+2)$. At $R=1.00013$ both endpoints differ from $1/3$ by less than $2^{-15}$. Section 5 also explains the qualitative extension by continuity, which gives no explicit radius.

**Independent statements.** An argument using height yields at least one event whenever all three Euler configurations spiral. A separate argument for arbitrary positive masses shows that infinitely many binary collisions in a noncollinear motion force an equal pair of masses and a fixed isosceles symmetry. Neither inference needs interval separation. The theorem makes no choice of future versus past. In particular, trajectories leaving an incoming equilateral equilibrium stay away from collinearity on a sufficiently remote past tail.

Montgomery [1, discussion, p. 8] asked about syzygy-free motion at zero energy. Moeckel, Montgomery and Venturelli [2, Propositions 11–12] give the key one-event criterion on the collision manifold. We use the exact identification of the reduced flow at zero energy and positive size with that flow. To deduce infinitely many events we must also exclude an orbit between equilateral rest points and distinguish infinite physical time from accumulation at triple collision.

Simó and Martínez [3, Proposition 1.1] studied the isosceles section. Simó and Susín [4, Lemma 4.1, Theorem 5.1 and §6] treated the equal-mass isosceles case, formulated a nonconnection hypothesis, and studied the curves numerically. Susín and Simó [5, §3 and Table III] compared the unstable section with symmetric images and continued connections in mass space. The section method and the numerical observation precede this work. Our proposed contribution is an enclosure over the entire family of planar directions, its interpretation at zero energy and the uniform perturbation estimate. Susín's bibliography [9] also lists his 1993 thesis and a 1996 preprint with Simó on Lagrange connections. We could not examine those texts, so the extent of overlap remains open. We make no priority claim.

### Notation and clocks

In §§2–5, $t$ is physical time, $\tau$ is the size-rescaled time and $s$ is regularized time. The acceleration and torque equations use dots for physical derivatives. The Euler linearization states its own clock. In §6 dots denote derivatives with respect to $\log u$. The angular sector parameter also called $s$ in the numerical construction is a coordinate, not a time variable.

The letters $P,Q$ in the escape proof are Jacobi vectors. The mass fractions $q_i$ in the section calculation are scalars, distinct from the physical positions and from the product $q=X_1^2X_2^2X_3^2$. In §5, $L$ denotes the change of size or a linear operator in the Euler calculation. In §6 it is the pole. The Euler gap ratio and numerical step parameters called $r$ are local variables distinct from the physical size.

## 2. Shape and time

We first take all masses equal to one, which can be arranged for equal masses by rescaling time. For the regularization framework see [6]. Symbols used only in the section calculation are local to §6.

Use masses and gravitational constant 1 and center-of-mass coordinates. Let $r$ be the square root of the moment of inertia, $H\le 0$ the energy, and $x$ the oriented shape on a unit round sphere. In the planar zero-angular-momentum reduction the shape metric $g$ is 1/4 of the unit sphere metric. For example take orthonormal complex Jacobi coordinates, divide by $r$ and quotient out common phase. The horizontal part of the Euclidean metric on the unit three-sphere gives the line element $|d\zeta |/(1+|\zeta |^{2})$ in the complex ratio $\zeta$ of the coordinates. In the same chart the three mutual distances divided by $r$ are $|\zeta -\beta |/\sqrt{1+|\zeta |^{2}}$ after a unitary coordinate change, with $\beta$ running over the cube roots of unity. Indeed their squares are one minus the scalar product with the corresponding evenly spaced equatorial binary shapes. Write $U$ for the sum of the three reciprocal normalized lengths. The squared lengths sum to three, giving $U\ge 3$ with equality just at the poles.

Let $d\tau =dt/r^{3/2}$, $v=\sqrt r dr/dt$, $W=dx/d\tau$. The reduced kinetic energy is $(dr/dt)^{2}/2+r^{2}|dx/dt|^{2}_{g}/2$. The equations are

$$
\begin{aligned}
r_\tau&=rv,\quad v_\tau=|W|_g^2/2+rH,\quad D_\tau W=\operatorname{grad}_g U-vW/2, \\
|W|_g^2&=2U+2rH-v^2.
\end{aligned}
$$

For a regularizing sphere with stereographic coordinate $w$ and unit vector $X$, put

$$
\begin{aligned}
\zeta&=\frac{w^4-2i\sqrt{3}\,w^2+1}{w^4+2i\sqrt{3}\,w^2+1}, \\
X&=\frac{(2\operatorname{Re}w,2\operatorname{Im}w,1-|w|^2)}{1+|w|^2}, \\
p&=\sum_{i<j}X_i^2X_j^2,\qquad q=X_1^2X_2^2X_3^2.
\end{aligned}
$$

This rational map has degree four with branches at the six coordinate-axis points, two over each binary. Its pullback metric is $G$ times the unit round metric. Direct substitution gives, up to ordering, normalized lengths and metric factor

$$
\sqrt{\frac{3}{2(1-p)}}(1-X_i^2),\qquad G=\frac{3(p-q)}{(1-p)^2}.
$$

For verification, writing numerator and denominator as A and $B$, $|A|^{2}+|B|^{2}=2(1+|w|^{2})^{4}(1-p)$ and $|A'B-AB'|^{2}=192|w|^{2}|w^{4}-1|^{2}$. Also $\prod (1-X_{i}^{2})=p-q$. The equator of physical shapes lifts to $X_{1}X_{2}X_{3}=0$. Each pole lifts to four points with $|X_{i}|=1/\sqrt 3$. All signed coordinate permutations preserve the lifted equations, allowing either orientation of a pole.

Set $d\tau =G ds$ and $V=dX/ds$ in the round metric. Denote $s$ differentiation by a prime. The pullback equations and constraint are

$$
\begin{aligned}
K&=\frac{2\sqrt{6}(1+p)}{(1-p)^{3/2}}+G(2rH-v^2), \\
X'&=V,\qquad D_sV=\tfrac12\operatorname{grad}K-\tfrac12GvV,\qquad |V|^2=K, \\
v'&=K/2+GrH,\qquad r'=Grv.
\end{aligned}
$$

Here $\operatorname{grad}$ and $D$ refer to the unit round sphere with the gradient taken at fixed $r,v$. These follow either by using the conformal connection for $G$ times the round metric or by direct differentiation. The two terms proportional to (dG/ds)V from the connection and time change cancel. The equations extend smoothly since $p\le 1/3$. At a binary $G=0$ and $K=2\sqrt 6$. This is the local square-root regularization. The physical configuration extends continuously and the regularized flow continues uniquely. Sign reversals of any one $X_{i}$ preserve the equations, so a trajectory tangent to a coordinate great circle lies in it. Thus at a noncollinear orbit's axis hit both vanishing coordinates have simple zeros. At an ordinary syzygy just one does. For this argument a binary counts as a single instant.

**Passage through a binary.** In a local complex shape chart centered at the collision, the covering map has a simple branch, so after smooth local changes it is the square of a regularizing coordinate. The physical separation of the pair is a positive smooth factor times the squared modulus of this coordinate when size stays positive. The factor $G$ in the change of time has the same quadratic zero. The ratio of the lifted physical clock to the binary regularization clock therefore extends smoothly and positively. The continuous square root through the hit is selected by the nonzero incoming lifted velocity. Changing its initial sign merely changes the lift. Both descriptions give the same continuation and the same physical instant.

### Complete shape evolution

Use the shape variables and cover. Let $r$ be the square root of the moment of inertia, $v=\sqrt r dr/dt$, $X$ the unit vector on the regularizing sphere and $V=X'$, with prime denoting regularized time $s$. Define

$$
\begin{aligned}
p&=\sum_{i<j}X_i^2X_j^2,\quad q=X_1^2X_2^2X_3^2,\quad G=\frac{3(p-q)}{(1-p)^2}, \\
F&=\frac{2\sqrt6(1+p)}{(1-p)^{3/2}},\qquad K=F-Gv^2.
\end{aligned}
$$

At $H=0$ and physical $r>0$, the equations for $X,V,v$ are exactly the collision-manifold equations used at $r=0$ in the negative-energy reduction. No limit in energy or in size is involved.

$$
\begin{aligned}
X'&=V,\quad D_sV=\tfrac12\operatorname{grad}K-\tfrac12GvV,\quad |V|^2=K, \\
v'&=K/2,\qquad (\log r)'=Gv,\qquad \frac{dt}{ds}=Gr^{3/2}.
\end{aligned}
$$

The gradient holds $v$ fixed, in the unit round metric. Since $0\le p\le 1/3$, we have $0\le K\le F\le 12$ on the energy constraint. Thus $v$ and $\log  r$ stay bounded on bounded s-intervals, as does $V$. The smooth lifted equations extend in both directions for all $s$. Zeros of $G$ are binary shapes, at which $K=2\sqrt 6$. Hence physical time is strictly increasing, even across these isolated zeros. A collinearity on the cover is precisely $X_{1}X_{2}X_{3}=0$. Invariance under the coordinate reflections and uniqueness imply every coordinate zero is simple on a noncollinear solution. At a binary exactly two coordinates vanish. There are finitely many such events on every compact s-interval.

The variable $v$ increases strictly along every nonconstant shape trajectory. Equality at two times would force $V=0$ throughout the intervening interval and then equilibrium by uniqueness. Analyze the future end. For the past use time reversal, changing the signs of $v$ and $V$.

### A bounded v leads to a single central shape

The reduced forward trajectory is precompact when $v$ is bounded. On its compact connected limit set $v$ is constant, so $K=0$, $V=0$, and $\operatorname{grad}  K=0$ by invariance. The set avoids binaries. There $K=G(2U-v^{2})$ with $U$ the normalized positive potential on the physical shape sphere. Thus the shape is central.

For completeness, on the unit physical sphere write $U=\sum (1-b_{i}\cdot x)^{-1/2}$, where the $b_{i}$ are the three equatorial binary points at mutual angles 120 degrees. In the open horizontal disk $U$ is strictly convex in the horizontal projection since the three $b_{i}$ span the horizontal plane. Its sole critical projection is zero. On each equatorial arc between binaries it is a sum of positive multiples of cosecants of half-angles, strictly convex along the arc. The midpoint by symmetry is the unique critical point. Consequently the lifted limit is a single point from a finite list, either equilateral $(L)$ with $v^{2}=6$ or collinear Euler $(E)$ with $v^{2}=5\sqrt 2$.

An $L$ end has only finitely many later syzygies. At $E$ the vanishing coordinate oscillates. To compute the frequency, choose the lift $X=(1,1,0)/\sqrt 2$ and put $y=X_{3}$. The ambient equation is

$$
y''+ay'+by=0,\qquad a=Gv/2,\qquad b=K-\frac{(\operatorname{grad}K)_3}{2y}.
$$

The quotient extends smoothly by reflection symmetry. To compute it at $E$ restrict to the meridian $X_{1}=X_{2}=\sqrt{(1-y^2)/2}$. Then $p=1/4+y^{2}/2+O(y^{4})$, $q=y^{2}/4+O(y^{4})$, $G=4/3+(28/9)y^{2}+O(y^{4})$ and $F=20\sqrt 2/3+(28\sqrt 2/3)y^{2}+O(y^{4})$. Thus $b$ tends to $56\sqrt 2/9$ and a to $2v_{E}/3$. Also $a'$ tends to zero. Removing the first derivative by multiplying $y$ by $\exp (\int a ds/2)$ gives an oscillator with limiting squared frequency

$$
\omega^2=\frac{56\sqrt2}{9}-\frac{v_E^2}{9}=\frac{17\sqrt2}{3}.
$$

The solution is nontrivial by noncollinearity. Comparison with the two constant frequencies arbitrarily close to $\omega$ gives $\omega s/\pi +o(s)$ zeros. All of them are ordinary on this tail. Since $(\log r)^\prime$ tends to $4v_{E}/3$, the logarithm of $t$ for outgoing $E$, or of the inverse time remaining to collapse for incoming $E$, is asymptotic to $2|v_{E}|s$. Thus the number per unit of that logarithm tends to $\sqrt{17/15}/(2\pi )$. Here and below a rate is a cumulative asymptotic count divided by the time variable specified.

### An unbounded v leads to one close pair

Now $v$ tends to positive infinity. The bound $Gv^{2}\le F$ implies $X$ tends to one of the six axes. Indeed these are the only zeros of $G$, and the late trajectory is connected. Choose the positive first axis, write $Y=(X_{2},X_{3})$ and $\rho =|Y|$. Then $G=3\rho ^{2}+O(\rho ^{4})$, $F=2\sqrt 6+O(\rho ^{2})$, and $\rho =O(1/v)$. Both transverse coordinates obey the equation above with

$$
b_i=3v^2+O(1),\qquad a=O(1/v),\qquad a'=O(1).
$$

For the first estimate use $(\operatorname{grad}  G)_{i}/X_{i}=6+O(\rho ^{2})$ for $i=2,3$. Reflection gives the factor $X_{i}$ and the displayed Taylor estimate is uniform up to its zeros. The last estimate follows from $|\operatorname{grad}  G|=O(\rho )$, bounded $V$ and bounded $v'$. Also $X_{1}'=O(\rho )$, so $|Y'|^{2}=K+O(1/v^{2})$.

Put $R=Y\cdot Y'$. The transverse equations give

$$
R'=|Y'|^2-3v^2\rho^2+O(v^{-2})=4v'-2\sqrt6+O(v^{-2}).
$$

Since $R=O(1/v)$, integration and averaging first give $v/s\to \alpha =\sqrt 6/2$. The remainder is then integrable, giving $v=\alpha s+\mathrm{const}+O(1/s)$. Moreover

$$
\left(\log\frac{r}{v^2}\right)'=\frac{F-2K}{v}=-\frac{R'}{v}+O(v^{-3}).
$$

Integrating by parts leaves an integrable remainder, since $R=O(1/v)$ and $v'$ is bounded. Hence $r/v^{2}$ tends to some $C$ in $(0,\infty )$. The identity $dr/ds=(v/\sqrt r)dt/ds$ now yields $t\to \infty$, $r/t\to 1/\sqrt C$ and $t/s^{2}\to C^{3/2}\alpha ^{2}$. This argument also works across binary times.

After removal of the first derivative the transverse frequency squared is $3v^{2}+O(1)$. For a solution $u$ of the resulting scalar equation put $(u,u'/\lambda )=A(s)(\sin  \theta ,\cos  \theta )$, $\lambda =\sqrt 3 v>0$. Direct differentiation gives $\theta '=\lambda +O(1/v)$ since $\lambda '$ is bounded. Each small coordinate therefore has $\sqrt 3 \alpha  s^{2}/(2\pi )+O(s)$ zeros. This is a rate of

$$
\frac{1}{\pi\sqrt2\,C^{3/2}}
$$

per physical time for each of the two branches. Thus there are infinitely many distinct event times even if all late zeros are paired. For a non-isosceles motion the rate of ordinary syzygies is twice this number by the argument below. In the isosceles case on such an end, equality of the two large distances forces $X_{2}^{2}=X_{3}^{2}$. Its late events are all binaries and the distinct-instant rate is the single-branch rate.

## 3. Recurrent binary collisions

Chazy [7, §§9–10, pp. 83–87] analyzes identically vanishing areal momenta in hyperbolic–elliptic escape. Convergence to zero alone does not give this identity. The point here is to use the sequence of actual collisions, first to restrict the limiting direction and then to obtain an integral inequality with a contracting tail bound.

### Why binary collisions cannot recur indefinitely off the isosceles manifolds

Only the unbounded $v$ end needs consideration. Use physical time $t$. Write $Q$ for the relative vector from the first member of the close pair to the second, $P$ for the vector from their midpoint to the third body, $d=|Q|$, $D=|P|$ and $n=P/D$. The normalized distance formula on the cover gives $d=O(r\rho ^{2})=O(1)$. The identity $r^{2}=d^{2}/2+2D^{2}/3$ gives $D$ comparable to $t$. Dots now denote physical derivatives.

The acceleration of $P$ is $O(t^{-2})$, so its velocity stays bounded. For the pair,

$$
\begin{aligned}
\ddot Q&=-\frac{2Q}{d^3}+f, \\
f&=\frac{P-Q/2}{|P-Q/2|^3}-\frac{P+Q/2}{|P+Q/2|^3}.
\end{aligned}
$$

We have $|f|\le C_{1}d t^{-3}$ on a sufficiently late tail, with $C_{1}$ and subsequent constants independent of $d$. The pair energy $E=|\dot{Q}|^{2}/2-2/d$ is bounded, by the total energy identity

$$
0=\frac E2+\frac{|\dot P|^2}{3}-\frac1{|P-Q/2|}-\frac1{|P+Q/2|}.
$$

To interpret the constant $C$, the integrable acceleration implies that $\dot{P}$ tends to a vector $V$, so $P/t$ also tends to $V$. Thus $|V|^{2}=3/(2C)$ by the size identity and $r/t\to 1/\sqrt C$. The energy formula gives $E\to -1/C$. For Kepler parameter two the limiting semimajor axis is $C$, and the single-branch frequency above is the reciprocal of the limiting Kepler period. This interpretation does not enter the proof.

In particular $|\dot{Q}|\le C_{2}/\sqrt d$. Write $h=Q\times \dot{Q}$ for the scalar angular momentum, using its normal vector when needed, and

$$
e=\frac{\dot Q\times h}{2}-\frac Qd
$$

for the eccentricity vector. From the equations and zero total angular momentum,

$$
\dot h=Q\times f,\quad 2\dot e=f\times h+\dot Q\times(Q\times f),\quad |\dot n|=\frac{3|h|}{4D^2}.
$$

Here ṅ denotes the derivative of $n$. The first two derivatives are $O(t^{-3})$, the last $O(t^{-2})$. These estimates integrate across each regularized hit. In detail, $P$ and its velocity extend continuously, $h$ tends to zero, and the unit direction $Q/d$ tends to the same vector from both sides by the local square-root cover. The identity $\dot{Q}\times h=|\dot{Q}|^{2} Q-(Q\cdot \dot{Q}) \dot{Q}$ alone need not make its two terms small. At a hit the estimate $\dot{h}=O(d^{2} t^{-3})$ together with $h=0$ gives $h=O(|t-t_{0}|)$ locally. Since $d$ is comparable to $|t-t_{0}|^{2/3}$, $\dot{Q}\times h$ tends to zero. Thus $e$ extends continuously there with norm one. The exponent follows from the simple passage of the lifted curve through the axis and $dt/ds$ vanishing quadratically. On compact time intervals of the late tail only finitely many hits occur.

Suppose infinitely many hits occur. Then $h$ tends to zero and $e$ to a unit vector $e_{0}$, while $n$ tends to a unit vector $n_{0}$. The bounds give $h=O(t^{-2})$, $e-e_{0}=O(t^{-2})$ and initially $n-n_{0}=O(t^{-1})$. Substituting the improved estimate for $h$ into the angular equation gives $|\dot n|=O(t^{-4})$, hence $n-n_{0}=O(t^{-3})$. Since $|Q\times e|\le d |\dot{Q}| |h|/2$,

$$
|Q\times e_0|\le C_3\sqrt d\,|h|+d|e-e_0|.
$$

The exact torque is

$$
\begin{aligned}
\dot h&=(Q\times P)(|P-Q/2|^{-3}-|P+Q/2|^{-3}) \\
&=\frac3{D^3}(Q\times n)(Q\cdot n)(1+O(d/D)).
\end{aligned}
$$

The factorized expression follows by integrating the derivative of the inverse power along the interval of squared lengths. It also vanishes when the dot product is zero.

Write $Q=\lambda e_{0}+U$ with $U$ perpendicular to $e_{0}$. Then $|U|=|Q\times e_{0}|=O(\sqrt d t^{-2})$ and $\lambda ^{2}=d^{2}-|U|^{2}$. The leading torque is quadratic in $Q$, so the sign of $\lambda$ is immaterial. Replacing $Q$ by $\lambda e_{0}$, $n$ by $n_{0}$, and $\lambda ^{2}$ by $d^{2}$ costs at most a constant times $(d|U|+d^{2}|n-n_{0}|+|U|^{2})/D^{3}$. This is $O(t^{-5})$ uniformly, including near collisions. The factor $1+O(d/D)$ costs a further $O(d^{3}/D^{4})=O(t^{-4})$. If $e_{0}$ is neither parallel nor perpendicular to $n_{0}$ we obtain

$$
\dot h=3(e_0\times n_0)(e_0\cdot n_0)\frac{d^2}{D^3}+O(t^{-4}).
$$

The leading term cannot integrate away on $[t,2t]$. Indeed $\frac{d}{dt}(Q\cdot \dot{Q})=2E+2/d+Q\cdot f$ and $Q\cdot \dot{Q}$ is bounded and continuous, so $\int_t^{2t} dt/d\le C_{4}t$. The singularities of $1/d$ are integrable. Jensen's inequality gives $\int_t^{2t} d^{2} dt\ge c_{1}t$ with $c_{1}>0$. The leading integral therefore has fixed sign and magnitude at least $c_{2}/t^{2}$, whereas the total error is $O(t^{-3})$. Taking $t$ and $2t$ replaced by two successive hit times without controlling their ratio would not suffice. Instead integrate from a late hit $t$ to infinity. The main integrand has constant sign and the first doubling interval supplies the same lower bound. This contradicts $h(t)=h(\infty )=0$.

For either remaining orientation, put $Z=|h|+|e-e_{0}|+|n-n_{0}|$. In the torque formula one of $|Q\times n|$, $|Q\cdot n|$ is bounded by $C_{5}(\sqrt d |h|+d(|e-e_{0}|+|n-n_{0}|))$ and the other by $d$. Thus $|\dot{h}|\le C_{6}t^{-3}d^{3/2}Z$. The factor $d^{3/2}$ absorbs the velocity singularity in the formula for $\dot{e}$. Together with the equation for $n$ this gives

$$
|\dot h|+|\dot e|+|\dot n|\le C_7 t^{-2} Z.
$$

All deviations tend to zero. Integrating from any $u\ge t$ to infinity and taking the supremum over $u$ gives $\sup  Z\le (C_{7}/t) \sup  Z$ on that tail. Hence $Z$ vanishes there. The bound for $Q\times e_{0}$ forces $Q$ parallel to $e_{0}$. If $e_{0}$ is parallel to $n_{0}$ the orbit is collinear. If perpendicular, the third body lies on the perpendicular bisector of the pair. The corresponding reflection symmetry extends along the whole orbit by uniqueness, also through binary hits. This proves binary collision rigidity at equal masses.

## 4. From the end classification to physical time

We first prove the assertion about infinitely many distinct events. The last paragraph gives the independent argument for one event.

The only ends with finitely many syzygies are $L$ ends. If both ends had finitely many, monotonicity on the full orbit would require $v$ to run from $-\sqrt 6$ to $+\sqrt 6$, with equilateral limits. Such an orbit crosses $v=0$, giving exactly the connection excluded by the section test. This proves infinitude conditional on that test.

Infinitely many events on an incoming Euler tail can accumulate at a physical triple. There must nevertheless be a direction with $|t|\to \infty$ and infinitely many events. If the future end is such a triple, $v$ ends at $-\sqrt{5\sqrt 2}$, smaller than every other finite limiting value. The past must then have $v$ tending to negative infinity and is an escape in reversed time. The reversed argument handles a past Euler triple. All other infinite-event ends already have infinite physical duration. This proves Theorem 1 using the section lemma.

For the one-event conclusion no section calculation is needed. An orbit without syzygies has both ends equilateral by the end classification. Reflect so its physical shape height $z$ is positive. Then $z$ approaches one at both ends and, unless constant, has an interior minimum with $0<z<1$. In the round shape coordinates and time $\tau$ of the reduction,

$$
z_{\tau\tau}+(v/2)z_\tau=-z(|x_\tau|^2+4x\cdot\nabla U).
$$

Here $\nabla$ is the ambient Euclidean gradient of the displayed extension of $U$ and $|x_\tau |$ is the round speed. The scalar $x\cdot \nabla U$ is positive off the poles. In fact the numbers $a_{i}=b_{i}\cdot x$ sum to zero, so $\sum  a_{i}(1-a_{i})^{-3/2}=\sum  a_{i}((1-a_{i})^{-3/2}-1)>0$ except when all vanish. The equation forbids the minimum. Constant height one gives precisely an excluded equilateral homothety.

## 5. Varying the masses

We use the comparison of shape metrics in [6, equation (48)] and the Euler criterion of [8, Proposition 5 and Definition 5]. The next two subsections extend the escape analysis and collision rigidity without a near-equality restriction.

### One cover for all masses

Fix the complex coordinates of translated triangles given by unit-mass orthonormal Jacobi differences. For positive masses $m$ let $M$ be their sum, $r^{2}=\sum _{i<j} m_{i}m_{j} d_{ij}^{2}/M$ with $d_{ij}$ the physical separations. Let $r_{0}$ denote the same expression in square-root form for three unit masses. The ratio $L=r/r_{0}$ is a smooth positive function of the unit-mass shape, including binaries. The kinetic Hermitian form in the fixed coordinates has a positive-definite matrix $B$. The squared shape metric relative to the unit-mass one has multiplier $\det (B)/L^{4}$. Indeed the numerator of the quotient metric on two vectors is their Gram determinant, multiplied by $\det (B)$ in the new Hermitian form. The denominator is the fourth power of the size. Here the multiplier refers to quadratic forms.

Use the fixed map of §2, with $X$ on the unit round regularizing sphere and $G$ its unit-mass conformal factor. Write

$$
\begin{aligned}
G_m&=\frac{G\det B}{L^4},\qquad U_m=L\sum_{i<j}\frac{m_i m_j}{d_{ij}/r_0}, \\
F_m&=2G_m U_m,\qquad K_m=F_m-G_m v^2.
\end{aligned}
$$

Each $d_{ij}/r_{0}$ is a common positive smooth factor times one of the three functions $1-X_{k}^{2}$. Since $G$ contains their product, $F_{m}$ extends smoothly and positively, including at the axes. All these functions on the cover after cancellation are functions of the coordinate squares. Coordinate reflections therefore remain symmetries even though general coordinate permutations need not preserve the masses. The equations of complete shape evolution apply with the new functions. In particular $v'=K_{m}/2$, $dt/ds=G_{m} r^{3/2}$. The same bounded-derivative argument on finite s-intervals proves completeness in $s$. All bounds here may depend on the fixed positive masses.

If $v$ stays bounded on an end, its reduced limit set consists of equilibria away from binaries. This conclusion uses only precompactness, monotonicity and strict positivity of $F_{m}$ at the axes. Any infinite sequence of binary collisions must therefore have a subsequence on an unbounded $v$ end. Reverse time if necessary.

### Escape estimates at arbitrary masses

For $v\to +\infty$ the trajectory tends to a single axis. With transverse coordinates $Y$ and $\rho =|Y|$, write $G_{m}=g\rho ^{2}+O(\rho ^{4})$, $g>0$, $F_{m}=f_{0}+O(\rho ^{2})$, $f_{0}>0$. The leading term is isotropic because $G=3\rho ^{2}+O(\rho ^{4})$ and $\det (B)/L^{4}$ equals its positive value at the axis plus $O(\rho ^{2})$, by smoothness in the coordinate squares. Thus $g$ is three times that value. Differentiating the smooth expression in squared coordinates gives $(\operatorname{grad}  G_{m})_{i}/X_{i}=2g+O(\rho ^{2})$ for the transverse pair. As before $\rho =O(1/v)$, each transverse scalar has $b_{i}=g v^{2}+O(1)$, and

$$
(Y\cdot Y')'=2K_m-f_0+O(v^{-2})=4v'-f_0+O(v^{-2}).
$$

The integration and log-ratio argument in §2 gives $v/s\to f_{0}/4$, $r/v^{2}\to C>0$, $t\to \infty$ and $r/t\to 1/\sqrt C$. The small separation $d$ stays bounded and the distant body recedes at distance comparable to $t$. The scalar oscillation argument with $\lambda =\sqrt g v$ again gives infinitely many zeros in each of the two small coordinates.

### The unequal-mass torque term

Let $m_{1},m_{2}$ be the close masses, $\mu =m_{1}+m_{2}$, $\beta =m_{2}/\mu$ and $\gamma =m_{1}/\mu$. Use $Q=q_{2}-q_{1}$, $P=q_{3}-(m_{1}q_{1}+m_{2}q_{2})/\mu$, $D=|P|$ and $n=P/D$. The vectors from the close masses to the third are $P+\beta Q$ and $P-\gamma Q$. Write $d=|Q|$. Set $\mu_{\rm in}=m_{1}m_{2}/\mu$ and $\mu_{\rm out}=m_{3}\mu /M$. In physical time,

$$
\begin{aligned}
\ddot Q&=-\mu Q/d^3+f, \\
f&=m_3\left(\frac{P-\gamma Q}{|P-\gamma Q|^3}-\frac{P+\beta Q}{|P+\beta Q|^3}\right), \\
h&=Q\times\dot Q,\qquad e=\frac{\dot Q\times h}{\mu}-\frac Qd, \\
0&=\mu_{\rm in}h+\mu_{\rm out}P\times\dot P.
\end{aligned}
$$

As $|\ddot{P}|=O(t^{-2})$, the outer velocity stays bounded. The energy splits into $\mu_{\rm in}(|\dot{Q}|^{2}/2-\mu /d)$, outer kinetic energy and the two bounded distant attractions. Thus $E=|\dot{Q}|^{2}/2-\mu /d$ is bounded. The earlier proof applies with 2 replaced by $\mu$ in the relative Kepler equations. In particular $\frac{d}{dt}(Q\cdot \dot{Q})=2E+\mu /d+Q\cdot f$ implies $\int_t^{2t} du/d(u)\le C_{1}t$, and hence $\int_t^{2t} d(u)^j du\ge c_{j}t$ for $j=2$ and 3.

Suppose infinitely many binary hits occur. The bounds $|f|\le C_{2}d t^{-3}$, $|\dot{Q}|\le C_{3}/\sqrt d$, $\dot{h}=Q\times f$ and $\mu \dot{e}=f\times h+\dot{Q}\times (Q\times f)$ are valid as before. The same continuous extensions give $h=O(t^{-2})$, $e=e_{0}+O(t^{-2})$ with $|e_{0}|=1$. The zero-angular-momentum identity gives $|\dot n|=O(t^{-4})$ and $n=n_{0}+O(t^{-3})$. Two exact identities useful even for small $d$ are

$$
Q\cdot e=\frac{|h|^2}{\mu}-d,\qquad |Q\times e|\le\frac{d|\dot Q|\,|h|}{\mu}.
$$

Together they imply $Q=-d e_{0}+O(t^{-2})$ in absolute norm, uniformly through hits.

By the difference of the squared distances,

$$
|P+\beta Q|^2-|P-\gamma Q|^2=2D(Q\cdot n)+(\beta-\gamma)d^2.
$$

Consequently the coefficient of the inverse-cube difference gives

$$
\dot h=\frac{3m_3}{D^3}(Q\times n)\left(Q\cdot n+\frac{(\beta-\gamma)d^2}{2D}\right)(1+O(d/D)).
$$

For $e_{0}$ neither perpendicular nor parallel to $n_{0}$ the same nonzero leading term of order $d^{2}/D^{3}$ as before contradicts infinitely many hits. In the perpendicular case with $\beta \ne \gamma$, the next term has a definite sign. In detail $Q\cdot n=O(t^{-2})$ and $Q\times n=-d(e_{0}\times n_{0})+O(t^{-2})$, giving

$$
\dot h=-\frac{3m_3}{2}(\beta-\gamma)(e_0\times n_0)\frac{d^3}{D^4}+O(t^{-5}).
$$

Integrate from any late hit $t$ to infinity. The main term on $[t,2t]$ alone has absolute integral at least $c/t^{3}$ by the $j=3$ estimate. Its sign cannot change, while the total integrated error is $O(t^{-4})$. This is inconsistent with zero angular momentum of the pair at both endpoints of the integration.

For parallel directions the cross-product factor is bounded by $C_{4}(\sqrt d |h|+d(|e-e_{0}|+|n-n_{0}|))$, and the other factor is $O(d)$, including the unequal-mass correction. For perpendicular directions with $\beta =\gamma$ the dot-product factor satisfies the first bound instead. In either case the vanishing-tail argument applies literally after changing constants. Thus $h=0$, $e=e_{0}$, $n=n_{0}$ identically on a tail. The parallel case is collinear. The perpendicular case forces equal inner masses and an isosceles orbit. This proves binary collision rigidity for arbitrary positive masses.

### Euler limits and the one-event argument

Use the center-of-mass frame, positive masses and Newtonian gravity. For any one order, let $m_{2}$ be the middle mass. Name the two outer masses so that the gap adjacent to $m_{1}$ is the shorter one, allowing equality. A sufficient condition for the **transverse pair of eigenvalues to be nonreal** at the two Euler rest points of this order is

$$
m_2<\frac{31}4m_1+6m_3.
$$

Consequently all orders spiral if the largest mass divided by the smallest is strictly less than **55/4**. The universal threshold for this sufficient ratio test is sharp, as the symmetric case with outer masses 1 and middle mass 55/4 gives a repeated real root. This is a bound on the mass ratio for the spiral criterion. It does not classify syzygies outside that range. In particular the precise spiral region is larger than the set defined by the simple ratio bound.

### Linearization for one order

By scaling, take locations 0, 1, $1+r$ with $r\ge 1$. Let $\lambda$ be the positive multiplier in the central configuration equations. Comparing relative accelerations gives two expressions for it,

$$
\begin{aligned}
\lambda&=m_1+m_2-m_3\left(\frac1{r^2}-\frac1{(1+r)^2}\right) \\
&=\frac{m_2+m_3}{r^3}-\frac{m_1}r\left(1-\frac1{(1+r)^2}\right).
\end{aligned}
$$

Before choosing the shorter gap the equation for $r>0$ has one solution. Multiply the difference by $r^{3}(1+r)^{2}$ to get

$$
\begin{aligned}
0={}&(m_1+m_2)r^5+(3m_1+2m_2)r^4+(3m_1+m_2)r^3 \\
&-(m_2+3m_3)r^2-(2m_2+3m_3)r-(m_2+m_3).
\end{aligned}
$$

There is one sign change, and the endpoint signs differ. Reversing the order inverts $r$. This supplies the finite list of collinear central shapes. The horizontal gradient argument below in §5 proves that the two equilateral shapes are the only noncollinear central shapes, for all positive masses. The strict global minimum of the normalized potential at those two shapes follows also from strict convexity of the reciprocal square root applied to the three squared lengths with weights proportional to the pair masses.

Define the self-adjoint operator in the mass inner product by

$$
\begin{aligned}
(Ly)_i&=\sum_{j\ne i}\frac{m_j(y_i-y_j)}{d_{ij}^3}, \\
\operatorname{tr}L&=m_1+m_2+\frac{m_2+m_3}{r^3}+\frac{m_1+m_3}{(1+r)^3}.
\end{aligned}
$$

Its first two eigenvectors are the constant vector and the collinear configuration after translation to its center of mass. Their eigenvalues are 0 and $\lambda$. It is positive on the complement of the translations by its quadratic form. On a perpendicular displacement of the bodies, the Hessian of the positive potential in the mass metric is $-L$. Orthogonality to the two indicated eigenvectors removes translation and infinitesimal rigid rotation. Restriction to fixed size adds $\lambda$ to the Hessian since the gradient at the configuration is minus $\lambda$ times the position. Thus on the remaining one-dimensional normal shape direction the eigenvalue is $2\lambda -\operatorname{tr} L$. The quotient by rigid rotation preserves this horizontal Hessian at a critical point.

On rescaling to unit size all the displayed frequency-squared quantities have the same positive scaling factor, so their comparisons are unchanged. There $\lambda$ equals the normalized potential by homogeneity and the equilibrium has $v^{2}=2\lambda$. In the time $d\tau =dt/\mathrm{size}^{3/2}$ the normal linear equation is

$$
y''+(v/2)y'+(\operatorname{tr}L-2\lambda)y=0.
$$

It spirals precisely when $\operatorname{tr}L-2\lambda>\lambda/8$. For an approach to this rest point the collinear manifold is invariant. In smooth local coordinates with transverse variables $y,y'$ the transverse system vanishes when both are zero. By integrating its derivative along the normal segment, a given trajectory satisfies a two-dimensional linear system with coefficients converging to those just computed. After a fixed real change of basis the limiting matrix is a dilation plus a nonzero rotation. The angular speed therefore has a fixed sign and stays bounded away from zero sufficiently far along the tail. A noncollinear motion never has both transverse variables zero by uniqueness. Every half turn gives a crossing of $y=0$, and the tail is away from binaries. This applies at either end, including with rescaled time reversed.

### Bounding the criterion

Subtract the two different gap formulas for $\lambda$, one for each of the first two terms of the trace. The result is

$$
r^3(\operatorname{tr}L-2\lambda)=m_1\left(\frac r{1+r}\right)^3(r^2+3r+3)+m_3\left(r-\frac{r^4}{(1+r)^3}\right).
$$

Both coefficients are increasing for $r\ge 1$. The first is a product of increasing positive functions. The second has derivative $1-r^{3}(r+4)/(1+r)^{4}>0$. Their minimum values are both 7/8. At the same time

$$
r^3\lambda=m_2+m_3-m_1\frac{r^3(2+r)}{(1+r)^2}\le m_2+m_3-\frac34m_1.
$$

Multiplying the trace bound by eight and subtracting this inequality gives the stated sufficient condition. Equality throughout occurs at $r=1$ and $m_{2}=55m_{1}/4$ with $m_{1}=m_{3}$. As an example of the sufficient order test beyond the simple ratio test, take masses 1, 2, 14. For any placement of 14 in the middle the right side is at least $31/4+12$, and the other orders are immediate.

### The open neighborhood

Fix the sum of masses to compare ratios. Near equal masses each Euler shape continues along the collinear circle. Indeed, there the tangential Hessian of the equal-mass normalized potential is positive by the arc calculation, and the normal Hessian is negative by the transverse Euler calculation. Both equilateral points have positive-definite Hessian. All these critical points are nondegenerate. The equilateral shapes remain critical as seen below. No additional critical point appears near the binaries. For example the squared critical velocity would be $2U_{m}=F_{m}/G_{m}$, diverging like a positive constant times $\rho ^{-2}$ in a neighborhood of the appropriate axis. The radial derivative there has a nonvanishing leading term of order $\rho ^{-3}$, uniformly in the masses. On the compact remainder the nonvanishing gradient outside the local continuations persists.

The Euler normal squared frequency after removal of the first derivative is strictly positive at equal masses and remains so nearby by continuity. The invariant collinear great circle through an Euler point still gives the scalar transverse equation. Every bounded $v$ end converges to a single equilibrium, as in the equal-mass proof. An Euler limit therefore gives infinitely many ordinary syzygies, whether at escape or at a triple. The absolute Euler limiting speeds remain strictly larger than the common absolute equilateral speed. The escape calculation covers all unbounded $v$ ends.

A direct check also yields the one-event statement without any separation assumption. In the physical unit-mass shape coordinates $x$ let $a_{i}=b_{i}\cdot x$, $s_{i}=1-a_{i}$, and assign weight $w_{i}=m_{j}m_{k}$ to the corresponding pair. Write $A=\sum w_{i}$, $S=\sum w_{i}s_{i}$, so $L^{2}=S/M$ and the metric multiplier relative to the unit-mass shape metric is $c=\det (B)M^{2}/S^{2}$. For $U_{m}=\sqrt{S/M} \sum w_{i}s_{i}^{-1/2}$, differentiation in the horizontal disk gives

$$
2\sqrt{MS}\,x\cdot\nabla U_m=S\sum_i w_i s_i^{-3/2}-A\sum_i w_i s_i^{-1/2}.
$$

The right hand side is $\sum _{i<j} w_{i}w_{j}(s_{i}-s_{j})(s_{j}^{-3/2}-s_{i}^{-3/2})$. It is positive off the equilateral poles. At the poles the horizontal gradient of $U_{m}$ itself vanishes, by differentiating at all $s_{i}=1$. At any stationary height $z$ in an open hemisphere, using $d\tau =dt/r^{3/2}$, the conformal connection gives

$$
\begin{aligned}
z_{\tau\tau}&=-z\left(\left(1+\frac{x\cdot\nabla\log c}{2}\right)|x_\tau|^2+\frac4c x\cdot\nabla U_m\right), \\
1+\frac{x\cdot\nabla\log c}2&=A/S>0.
\end{aligned}
$$

In fact the additional connection term involving the velocity is proportional to $z_\tau$ and vanishes there. The two displayed gradients use the ambient extensions depending only on horizontal coordinates. Thus a positive minimum below one is impossible. A trajectory without syzygies would have both ends at the same oriented equilateral shape and would have such a minimum, unless it is an equilateral homothety. This argument applies whenever all Euler limits force oscillation.

To pass from one alignment to infinitely many, consider only the reduced variables $(X,V,v)$ with their energy constraint. At each incoming equilateral equilibrium $L_-$, $v\ne 0$ so the constraint gives $v$ smoothly in terms of $X,V$. The two positive eigenvalues of the potential Hessian give two scalar second-order linearized modes, each with one growing and one decaying direction. Choose a small outgoing cross-section circle in the two-dimensional local unstable manifold, for example the boundary of a disk in a norm strictly expanding under the restricted linearization. Every nonconstant orbit with that backward limit meets this circle. The local unstable manifold theorem with parameters gives such circles continuously for nearby masses. Do this at each lift separately.

At equal masses every trajectory from these circles reaches $v=0$ in finite time and crosses transversely, as shown in the section construction. Near each individual initial condition the crossing persists continuously. Compactness of the circles gives a single neighborhood in the mass ratios for which the entire family crosses. Strict increase of $v$ ensures that the first-hit descriptions agree on overlaps. The reversed family gives the corresponding stable sections of the outgoing $L_+$. At $v=0$ compare frames $(X,V/|V|)$, valid since $F_{m}>0$ there. Include every lift on both sides. The positive distance at equal masses persists by compactness and continuous dependence. This step reuses no permutation symmetry at unequal masses.

Thus there is no $L_-$ to $L_+$ connection for those masses, conditional on the equal-mass gap. Since these are the only possible two finite-event ends on the same nonconstant solution, at least one end has infinitely many syzygies. If the selected end is an Euler triple, monotonicity and the strict speed comparison force the other end to be either an Euler escape or an unbounded $v$ escape after possible time reversal. This establishes the qualitative extension. This continuity argument supplies no numerical radius. See the separate uniform test for one explicit sufficient interval.

**Why the explicit range works.** For the mass box in §1 the largest mass ratio is at most $(1/3+2^{-15})/(1/3-2^{-15})<55/4$. Thus the preceding Euler test works on the full box. In the open horizontal shape disk the strict radial derivative just computed excludes every critical shape except the pole of each hemisphere. In each collinear order the quintic gives a unique Euler shape. The equilateral value is strictly smaller than every Euler value by strict convexity of $s^{-1/2}$ at fixed weighted mean of the squared lengths. Hence the bounded-end classification and the speed comparison apply throughout the box without estimating a continuity radius. If a future Euler triple occurs, an earlier finite limiting speed smaller than its negative value must also be a negative Euler speed, giving Euler escape in reversed time. If the earlier limit is unbounded the close-pair argument applies. Reversing time covers a past triple.

## 6. Computer-assisted separation lemma

**Section separation lemma.** Normalize equilateral speed to $\sqrt6$. For the mass box of §1, the section at $v=0$ of the incoming equilateral unstable manifolds is disjoint from its time reversal. The uniform calculation uses $u_0=2^{-17}$, $\delta=6u_0$, and frame weight $w=4/5$. In the integer distance test the reported lower bound is $3164978994429/2^{45}>0.08995$. These constants apply to one route, including the equal-mass specialization. Write $\varepsilon=2^{-15}$ for the allowed deviation of each normalized inverse mass from $1/3$.

### Geometry at equal masses

Set $rH=0$. In the following, the flow on $r=0$ denotes the reduced $(X,V,v)$ equations with this substitution, also valid at $H=0$ for positive size. Write $c=\sqrt 6$. Equilateral equilibria have $v=\pm c$. Denote an incoming equilibrium by $L_-$ and an outgoing one by $L_+$. A connection has $L_-$ in the past and $L_+$ in the future.

Any putative connection must cross $v=0$. Time reversal there acts by $(X,T)\mapsto (X,-T)$, with $T=V/\sqrt K$. The outgoing stable section is the reversal of the incoming unstable section. The incoming section for all lifts is obtained by signed permutations of the family out of $L=(1,1,1)/\sqrt 3$, restricting the departure to an angular sector of width $\pi /3$ under coordinate permutations. The tabulated test must separate this whole arc from every signed permutation of its reversed image.

### Leaving the incoming point without truncating the family

On $r=0$ write $u=\sqrt{v+c}$, $0<u\le \sqrt c$. Throughout this range $K>0$, also at binary shapes. Every orbit in the incoming unstable manifold reaches $v=0$. Indeed on any compact subinterval of $-c<v\le 0$ there is a uniform positive lower bound on $v'=K/2$. Define $N=X\times T$. The derivative below, marked by a dot, is with respect to $\log  u$. Put

$$
\begin{aligned}
b&=(X-L)/u,\qquad D=K/u^2,\qquad S=4/\sqrt D, \\
C_1&=\frac{uK_T}{2K},\qquad E=\frac{uK_N}{2K}.
\end{aligned}
$$

Directional derivatives here are spherical and hold $v$ fixed. The equations reduce to

$$
\dot X=uST,\qquad\dot T=S(EN-uX),\qquad\dot N=-SET,\qquad\dot b=ST-b.
$$

Write $L=(1,1,1)/\sqrt 3$ and $\alpha =\sqrt{(\sqrt{78}-\sqrt6)/9}$. The two unstable eigenvalues coincide at equal masses. We require no limiting polar angle. The entry test encloses every direction at the actual entry surface. A trajectory need only lie on the local unstable graph before reaching that surface.

Let $Z$ be the unit direction from $L$ toward $X$ along the shorter great circle at $u_0$. The initial sector centers use

$$
X_0=\frac{L+\alpha u_0Z}{\sqrt{1+\alpha^2u_0^2}},\qquad T_0=\frac{Z-\alpha u_0L}{\sqrt{1+\alpha^2u_0^2}}.
$$

At fixed $u$ measure a path of oriented frames with infinitesimal variations

$$
\begin{aligned}
\delta X&=fT+gN,\qquad\delta T=-fX+hN,\qquad\delta N=-gX-hT, \\
\|\delta\|^2&=m^2(f^2+g^2)+h^2,\quad m=\rho/u,\quad\rho=\sqrt{w+u^2},\quad w=4/5.
\end{aligned}
$$

The implemented directions are $(2,-1,-1)\cos\varphi/\sqrt6+(0,1,-1)\sin\varphi/\sqrt2$ for $0\le \varphi \le \pi /3$. The endpoints have two equal components, and the interval realizes one complete ordering of the three coordinates. Permutations suffice for the other orders.

### Propagating a patch of frames

Let $H_{AB}$ be the spherical Hessian of $K$ in directions $A,B$. Define

$$
\begin{aligned}
J_{NT}&=\frac{u^2H_{NT}}{2K}-3C_1E,\qquad J_{NN}=\frac{u^2H_{NN}}{2K}-3E^2, \\
z&=-w/\rho^2,\qquad a=SC_1.
\end{aligned}
$$

Variation in the moving frame gives the following linear equation for $(m f,m g,h)$, differentiating in $\log  u$:

$$
\frac{d}{d\log u}\begin{pmatrix}mf\\mg\\h\end{pmatrix}=\begin{pmatrix}z-a&0&0\\-SE&z&S\rho\\SJ_{NT}/\rho&S(J_{NN}-u^2)/\rho&-a\end{pmatrix}\begin{pmatrix}mf\\mg\\h\end{pmatrix}.
$$

For example $\dot{f}=-S C_{1} f$, $\dot{g}=-S E f+u S h$. The third equation comes from $\dot{h}=-u S g+\delta (S E)$. Indeed $h=\delta T\cdot N$ and $\delta T\cdot \dot{N}=0$ because $\delta T\cdot T=0$. In $\delta (S E)$, the variation of $N$ along the tangent plane contributes $-a h$. The spherical correction for the ambient second derivatives is given below under Cancellation-free squared speed.

For any nonnegative $\lambda$ bounding the largest eigenvalue of the symmetric part of this matrix, variation lengths grow by at most $\exp (\lambda  \Delta \log  u)$. The uniform calculation bounds the symmetric part by interval arithmetic and tests leading principal minors, with a row-sum fallback as described under Error growth and recentring.

A current patch consists of endpoints of paths of length at most $R$ from its nominal frame. Enclose the nominal trajectory on a step. For a trial radius $r*>R$ enlarge its $b$ coordinates by $r*/\rho _{start}$ and its $T$ coordinates by $r*$. This contains every intermediate point on the propagated paths until a first exit. Compute $\lambda$ on this enlarged set. The strict test $R \exp (\lambda  \Delta u/u_{start})<r*$ excludes that exit. This proves the new length bound even for paths not lying in the unstable manifold. Throughout $u>0$ up to the section, the flow of these frames exists on the compact frame space since $K$ is strictly positive.

### Uniform entry and propagation

The following estimates use the mass-dependent normalization throughout. Here $q_{i}$ denotes the reciprocal mass fraction, whereas the unsubscripted $q$ in the equal-mass formulas denotes a product of squared coordinates. The frame variation variables are local to the variational equation.

### Mass normalization on a single cover

Index each physical distance by the complementary body. Use $p=\sum _{i<j} X_{i}^{2}X_{j}^{2}$, $z_{i}=1-X_{i}^{2}$ on the same unit sphere $X$ for all masses. Put

$$
\begin{aligned}
P&=\sum_{i<j}q_iq_j,\qquad A=\sum_i q_i z_i^2,\qquad Z=\prod_i z_i, \\
B&=\sum_i q_i z_j z_k,\qquad\bar z=\sum_i q_i z_i,
\end{aligned}
$$

where $j,k$ in a single-index sum are the other two indices. For mass sum $M$ and pair-product sum $W$, $q_{i}=m_{j}m_{k}/W$. The equilateral normalized potential is $U_{L}=W^{3/2}/\sqrt M$. The ratio of squared size to squared unit-mass size is $(W/M)\cdot 3A/(2(1-p))$. The Jacobi kinetic form has determinant $3PW^2/M^2$ in the fixed unit-mass Jacobi basis. The transformation in §5 therefore gives

$$
G=\frac{4PZ}{A^2},\qquad \frac U{U_L}=\sqrt A\sum_i\frac{q_i}{z_i}.
$$

Rescale the radial velocity $v$ and shape velocity $V$ of that note by $\sqrt{3/U_{L}}$, and rescale their independent time inversely. With primes denoting derivatives in this rescaled time, the equations keep their form

$$
\begin{aligned}
K&=G(6U/U_L-v^2)=\frac{4P(6\sqrt A B-v^2 Z)}{A^2}, \\
|V|^2&=K,\quad X'=V,\quad D'V=\tfrac12\operatorname{grad}K-\tfrac12GvV,\quad v'=K/2.
\end{aligned}
$$

Here $D'$ is covariant differentiation for the unit round metric. The right side for $K$ is smooth across the axes since $A>0$. At each binary $G=0$ but $K>0$. The weighted root mean square is at least the weighted harmonic mean by Cauchy–Schwarz. Thus $U\ge U_{L}$, with equality precisely at the equilateral configurations. Let $c=\sqrt 6$. For $-c<v\le 0$ we have $K>0$ uniformly on compact v-intervals, so every nontrivial orbit departing from the incoming equilateral point reaches $v=0$ transversely.

Use $L=(1,1,1)/\sqrt 3$ and write $l=1/\sqrt 3$. Reflections send any chosen lift to this one. For $u=\sqrt{v+c}$ put $b=(X-L)/u$ and $t_{i}=(2l+ub_{i})b_{i}$, so $\sum t_{i}=0$. Introduce

$$
V_2=\sum_{i<j}q_iq_j(t_i-t_j)^2,\qquad R=\sum_{i<j}q_iq_j(t_i-t_j)^2 z_k.
$$

Using $z_i=2/3-ut_i$, the identities $A-\bar{z}^{2}=u^{2}V_{2}$ and $\bar{z} B-Z=u^{2}R$ give

$$
D=\frac K{u^2}=\frac{4P}{A^2}\left[(2c-u^2)Z+6\left(R+\frac{V_2B}{\sqrt A+\bar z}\right)\right].
$$

This expression remains regular at $u=0$. For $b$ derivatives in a direction tangent at $X$ the constraint on $\sum t_{i}$ has zero first derivative. Thus one may differentiate along a straight line in that ambient direction when computing the first derivative. This applies also to a mixed mass and $b$ derivative.

### Entering the box from the past

Use $T=V/\sqrt K$ and $N=X\times T$. Let $a=b\cdot T$, $g=b\cdot N$, $d=b\cdot X=u|b|^{2}/2$. Set

$$
\alpha=\sqrt{\frac{\sqrt{78}-\sqrt6}{9}},\qquad u_0=2^{-17},\qquad\delta=6u_0.
$$

We bound $|a-\alpha |$ and $|g|$ by $\delta$ and use $|b|\le 1$ as a bootstrap. The equilibrium equation at the pole gives $G_{L}=6P$. In local orthonormal tangent coordinates $\xi$, write $K=2c G_{L} u^{2}+\xi ^{T}H\xi +o(u^{2}+|\xi |^{2})$. For a tangent unit vector $w$,

$$
w^\top H w=\frac{24P}{(2/3)^4}\frac43\sum_{i<j}q_iq_j(w_i-w_j)^2.
$$

Indeed in $D$ at $u=0$ the term in parentheses $R+V_{2} B/(\sqrt A+\bar{z})$ equals $V_{2}$. The sum of the three unweighted squared differences is 3. Write $e_{i}=q_{i}-1/3$ and $h=\varepsilon /3+\varepsilon ^{2}$. Then $|q_{i}q_{j}-1/9|\le h$ by $e_{i}+e_{j}=-e_{k}$, and $P=1/3-\sum  e_{i}^{2}/2$. Thus $H$ is positive definite with spectrum enclosed by $18\cdot 3P\cdot [1-9h,1+9h]$.

On the energy surface $v$ is a smooth function of shape and velocity near the equilibrium. Its first derivatives there vanish. The linearized shape equation is $\xi ''=H\xi +(c G_{L}/2)\xi '$. Its unstable plane is the graph with symmetric positive slope

$$
M_+=\frac{c G_L}4I+\sqrt{(c G_L/4)^2I+H}.
$$

By smoothness of the local unstable manifold, $V=M_{+}\xi +o(|\xi |)$ in tangent components. The constraint and $M_{+}^{2}-H=(c G_{L}/2)M_{+}$ give $4u^{2}=\xi ^{T}M_{+}\xi +o(|\xi |^{2})$. Let $\mu _{0},\mu _{1}$ enclose the two eigenvalues of $M_{+}$. Every limiting value of $|b|$ lies between $2/\sqrt{\mu_1}$ and $2/\sqrt{\mu_0}$. Every limiting value of $|g|$ is bounded by $(2/\sqrt{\mu_0})(\mu _{1}-\mu _{0})/(2\mu _{0})$, since the operator norm after subtracting the midpoint scalar is at most $(\mu _{1}-\mu _{0})/2$ and $|M_{+}\xi |\ge \mu _{0}|\xi |$. Also a is positive in the limit, $d$ tends to zero and $a^{2}=|b|^{2}-g^{2}-d^{2}$. The checker encloses all such values strictly in the proposed box. No convergence of the tangent direction at the past endpoint is needed.

### Strict signs on four faces

Dots are derivatives in $\log  u$. With $D_{N}$ the ambient $b$ derivative at fixed $N$, $S=4/\sqrt D$ and $E=D_{N}/(2D)$, the frame equation gives

$$
\dot a=S(1-ud+Eg)-a,\qquad\dot g=-g-SEa.
$$

The checker evaluates both signs of each face over the full $u$ range $[0,u_{0}]$ with the other coordinate free in its interval. To explain its bounds, suppose $|b|\le 1$ and put $s=2/3$. Write $p_{2}=-\sum t_{i}^{2}/2$, and use subscript $N$ for the same derivative as above. Then

$$
\begin{aligned}
|p_2+(2/3)(a^2+g^2+d^2)|&\le 2lu+u^2/2, \\
|p_{2,N}+(4/3)g|&\le 6lu+2u^2,\qquad 0\le d\le u/2.
\end{aligned}
$$

These follow by expanding the squares and applying Cauchy–Schwarz to sums of powers of $b_{i}$ with a factor $N_{i}$. Set $T_{0}=2l+u$ and $T_{1}=2(l+u)$. We have $|t_{i}|\le T_{0}$, $\Vert t_{N}\Vert \le T_{1}$ since $t_{i,N}=2X_{i}N_{i}$. Both $t$ and $t_{N}$ sum to zero. With $\eta =\sum  q_{i}t_{i}$ one has $|\eta |\le 3\varepsilon T_{0}$, $|\eta _{N}|\le 3\varepsilon T_{1}$. Use

$$
\bar z=s-u\eta,\qquad B=s^2+su\eta+u^2\sum_i q_i t_j t_k,\qquad Z=s^3+su^2p_2-u^3\prod_i t_i.
$$

Bound the last term of $B$ in absolute value by $u^{2}T_{0}^{2}$ and its derivative by $2u^{2}T_{0}T_{1}$. The analogous bounds for the product term of $Z$ are $u^{3}T_{0}^{3}$ and $3u^{3}T_{0}^{2}T_{1}$. For the pairwise terms,

$$
\begin{aligned}
|V_2+(2/3)p_2|&\le 3h(-2p_2), \\
|V_{2,N}+(2/3)p_{2,N}|&\le 6h\sqrt{-2p_2}\,T_1.
\end{aligned}
$$
Indeed for any zero-sum three-vector $y$ the sum of squared differences is $3\Vert y\Vert ^{2}$. Apply this identity first to $t$, then to the Cauchy–Schwarz bound for the mixed sum with $t_{N}$. Setting $J=(1/3+3h)T_{1}^{2}$ we obtain

$$
|R-sV_2|\le u V_2 T_0,\qquad |R_N-sV_{2,N}|\le u(2\sqrt{V_2J}\,T_0+V_2 T_1).
$$

This follows by differentiating the weighted sum defining $R$ and bounding the corresponding weighted sum of squared $t_{N}$ differences by $J$. Substitute $A=\bar{z}^{2}+u^{2}V_{2}$ and the formula for $D$ above. The resulting intervals give strictly positive derivatives on the lower faces and strictly negative derivatives on the upper faces. The smallest certified inward component exceeds 0.0000108. At $|b|=1$ the equality $a^{2}+g^{2}=1-u^{2}/4$ is impossible inside the box. These strict inequalities continue the enclosure from the past through $u_{0}$.

### Nominal directions and interval implementation

In this paragraph $s$ parametrizes the initial direction only. The integer $M$ denotes the number of equal sectors, unrelated to the mass sum. The central frame is the one defined above using the entry radius of this lemma.

Retain $c=\sqrt 6$, $L=(1,1,1)/\sqrt 3$, $\alpha =\sqrt{(\sqrt{78}-\sqrt6)/9}$, $u=\sqrt{v+c}$ and the entry point $u_{0}=2^{-17}$. At entry use $s=\sqrt3\tan(\varphi/2)$ from 0 to 1. The exact direction is

$$
Z=\frac{(6-2s^2,s^2+6s-3,s^2-6s-3)}{\sqrt6(3+s^2)}.
$$

The center uses $s$ at the midpoint of each parameter interval. Since $d\varphi /ds\le 2/\sqrt 3$, no interval evaluation of trigonometric functions or $\pi$ is needed. Use $w=4/5$, $\rho =\sqrt{w+u^{2}}$ and $m=\rho /u$ in the weighted frame norm. The estimate on the initial meridian shift uses only $m\le 1/u_{0}$ there. A displacement along the central family costs at most 1.3 times its angular length because $(\rho ^{2}\alpha ^{2}+1)/(1+\alpha ^{2}u_{0}^{2})<1.3^{2}$. For an interval of width $1/M$ with left endpoint a, use the derivative bound $2\sqrt 3/(3+a^{2})$.

The initial radius for this route is the angular allowance $1.3\sqrt 3/((3+a^{2})M)$ plus the $4\delta$ allowance established below. The following nominal formulas describe the equal-mass integrator. The uniform calculation adds the parameter forcing and uses the step settings given under Evidence and limits.

### Cancellation-free squared speed at the nominal equal masses

Only in this algebraic calculation, $P,Q$ are scaled invariants and $H$ is an auxiliary scalar. They do not denote the mass weights or the physical energy. The subsequent mass perturbation returns to the definitions in the normalization paragraph.

Put $b=(X-L)/u$ and $t_{i}=(2/\sqrt 3+ub_{i})b_{i}$. For the following formulas write $P=-\sum  t_{i}^{2}/2$, $Q=\prod  t_{i}$, $H=u^{2}P$, $d=2/3-H$, $f=\sqrt{1-3H/2}$. Thus $P$ and $Q$ here are the scaled invariants for the nominal equal-mass flow. Write $A=2c(4/3+H)\sqrt d$. The identity

$$
\begin{aligned}
A&=(8/3)(3-f^2)f, \\
A-16/3&=-(8/3)(f-1)^2(f+2)=-6H^2(f+2)/(1+f)^2.
\end{aligned}
$$

gives a quotient that extends smoothly through $u=0$,

$$
\begin{aligned}
D=\frac K{u^2}&=\frac1{d^2}\left(\frac89(2c-u^2)-\frac{6u^2P^2(f+2)}{(1+f)^2}\right. \\
&\hspace{4em}\left.-(u^2-c)^2(2P-3uQ)\right).
\end{aligned}
$$

This ambient expression agrees with the shape expression for exact unit $X$. For propagation of the center the code uses

$$
\begin{aligned}
D_P&=\frac{-9H/f-2(u^2-c)^2+2u^2dD}{d^2}, \\
D_Q&=3u(u^2-c)^2/d^2.
\end{aligned}
$$

Indeed $dA/dH=-9H/f$. In the direction $N=X\times T$, the derivative $t_{i}'=2X_{i}N_{i}$ gives $D_{N}$, and the turn coefficient is $E=D_{N}/(2D)$. The center evolves by $\dot{b}=4T/\sqrt D-b$, $\dot{T}=4(E N-u X)/\sqrt D$ with dot denoting the derivative with respect to $\log  u$.

For perturbations, independently apply the product and chain rules to the displayed formula for $D$ on an ambient straight line or plane in $b$. The operator $J$ in the code carries the value, first derivatives along $N,T,X$ and second derivatives along $NN,NT$. The directions are frozen during this differentiation. The sphere correction converts the $NN$ derivative to $D_{NN}-uD_{X}$. The mixed correction vanishes because $N$ and $T$ are orthogonal. This gives

$$
\begin{aligned}
C_1&=D_T/(2D),\qquad J_{NT}=D_{NT}/(2D)-3C_1E, \\
J_{NN}&=(D_{NN}-uD_X)/(2D)-3E^2.
\end{aligned}
$$

Here $D_{NN}$ and $D_{NT}$ are the ambient derivatives. This computation avoids a separate hand-coded spherical Hessian. For the last off-diagonal entry of the symmetric part the code simplifies $\rho +(J_{NN}-u^{2})/\rho$ to $(w+J_{NN})/\rho$.

### Error growth and recentring

Replace each diagonal entry of the symmetric part by an upper endpoint and each off-diagonal by an absolute upper endpoint, obtaining $B$. For an arbitrary column $h$ the original quadratic form is at most $|h|^{T} B |h|$, absolute values componentwise. The checker uses a floating approximation only to propose $\lambda \ge 0$. The three leading principal minors of $\lambda I-B$ must have strictly positive lower bounds under interval arithmetic. This implies the required eigenvalue bound by Sylvester's criterion. A fallback takes the maximum row sum and zero.

For a step of relative length $h>0$ the logarithmic time is at most $h$. With $x=\lambda h$ in [0,1/3), the bound

$$
\exp(x)\le1+x+\frac{x^2}{2(1-x/3)}
$$

follows by bounding each successive ratio of terms after the quadratic by $x/3$. Enlarge the nominal box by $R*/\rho _{start}$ in $b$ and $R*$ in $T$, compute $\lambda$ on that enlargement, and require the resulting bound for the propagated path length to be strictly below $R*$. The same first-exit argument as in the frame variation estimate then applies. Reprojection is charged separately.

For approximate $b$ let $a=2L\cdot b+u|b|^{2}$, $r=\sqrt{1+ua}$. The projected $b$ is $(b-La/(1+r))/r$. This is exact normalization of $L+ub$, expressed without division by a small $u$. Normalize the component of the proposed tangent perpendicular to the new position. The path-length correction is $2((\rho +u)db+dt)$, where $db,dt$ are upper bounds on the respective Euclidean differences. First carry the frame by the shortest rotation of the position, of chord at most $u db$. This moves the tangent by at most the same chord. Rotate the tangent about the new position through a chord of at most $dt+u db$. Each angle is at most twice its chord. The first rotation costs at most $2\rho  db$ in the weighted norm and the second at most $2(dt+u\,db)$.

### Fixed-point intervals and step certification

Intervals are closed and their endpoints are integers in units of $2^{-45}$. Signed sums, differences and narrowing conversions are checked for overflow. Endpoint products use signed 128-bit intermediates and arithmetic right shifts for downward rounding. Division has a strictly positive denominator and rounds each extremum in its safe direction. An approximate square-root proposal is adjusted until successive integers bracket the scaled radicand after squaring exactly. Extra width can make a test fail. It cannot make a strict inequality pass on the basis of a rounded midpoint.

On $[u_{a},u_{b}]$ use $h=(u_{b}-u_{a})/u_{a}$ and the normalized variable $\xi$ on [0,1]. The time and derivative multiplier for a Taylor series about a relative starting time $r$ are

$$
u=u_a(r+h\xi),\qquad\frac{d\log u}{d\xi}=\frac h{r+h\xi}.
$$

Take $r=1$ for center coefficients, and $r$ in $[1,1+h]$ for the Lagrange remainder. A strict first-exit inclusion with the degree-one coefficient on a trial box proves the full step enclosure. Evaluate the coefficients through degree $n-1$ at the initial state. Enclose the coefficient of degree $n$ at every possible base point in the improved box, keeping $u_{a}$ and $h$. At $\xi =1$ their sum encloses the endpoint by Taylor's theorem componentwise. The graph stores coefficients from degree zero up. Products use convolution. The reciprocal and square-root recurrences equate coefficients in $AB=1$ and $B^{2}=A$, respectively, after checking positive constant enclosures. Integration divides the coefficient of degree $j$ by $j+1$.

The nominal relative step is reduced by factors of two at $u=1/128$, 1/8 and 1. Steps are retried at half the nominal relative increment if a local check fails. Only steps passing all tests enter the chain. The final endpoint encloses the exact $\sqrt c$. A separate check must cover the angular partition and account for all signed permutations and both path radii before a separation conclusion.

### Initial paths and variation in the masses

At $u_{0}$ choose the actual direction of the meridian through $X$ from $L$. The initial nominal frame is the meridian frame defined above, with the new $u_{0}$. Put $\rho =\sqrt{4/5+u^{2}}$, $m=\rho /u$. Measure a moving frame by the norm in the section argument, with squared length element $m^{2}(f^{2}+g^{2})+h^{2}$. Here $f,g$ are components of displacement along $T,N$ and $h$ is the angular displacement of the tangent in its tangent plane. In particular $m(u_{0})\le 1/u_{0}$.

The angular difference in position is bounded by $1.001\sqrt 2 u_{0}\delta+2u_{0}^{3}$. Indeed the exact angle is $\arcsin (u_{0}\sqrt{a^{2}+g^{2}})$, the nominal one is $\arctan (u_{0}\alpha )$, the radius difference after division by $u_{0}$ is at most $\sqrt 2\delta$ before the inverse functions, and for $0\le x\le 1/100$ their difference is at most $2x^{3}$ by integrating the derivative difference. The meridian tangent is the normalized projection of $b$ onto the tangent plane. At the true $X$ the velocity tangent differs from it by at most $\arctan (|g|/a)\le 5\delta /4$. Following the meridian and then turning costs at most $4\delta$ by the above inequalities. The checker adds the same central-family angular allowance as the dyadic proof. Every possible meridian direction occurs among permutations of the chosen 60-degree sector. A permutation acts on the weights as well. The entire prescribed weight set is invariant under permutations, so no fixed unequal mass triple is assumed to have extra symmetries.

For $u\ge u_{0}$ keep the nominal flow at equal masses. Keep the original dyadic Taylor integration for its centers. Compute the equal-mass growth bound $\lambda \ge 0$ by the same derivative and principal minor tests. On steps beginning at $u\ge 1$ we use the equivalent expression

$$
\begin{aligned}
p&=\frac13-\frac12\sum_i(X_i^2-1/3)^2,\qquad q=\prod_i X_i^2, \\
D&=\frac{2c(1+p)\sqrt{1-p}-3(p-q)(c-u^2)^2}{u^2(1-p)^2}.
\end{aligned}
$$

for differentiating the growth bound. Here $q$ without a subscript is the coordinate product. In both representations the spherical second derivative in the $N$ direction replaces $D_{NN}$ by $D_{NN}-uD_{X}$. This accounts for the normal acceleration of a great circle in $b$ coordinates.

It remains to bound the difference between the actual and equal-mass vector fields **at the same frame**. Differentiate along a direction $l$ of changes in $q_{i}$ with $\sum l_{i}=0$ and $|l_{i}|\le 1$. The vertices of that hexagon are permutations of $(0,1,-1)$. Three suffice since the other three are their negatives. The derivative is linear in $l$ at fixed weights and its norm is convex. Enclose all intermediate weights using $q_{i}\in [1/3-\varepsilon ,1/3+\varepsilon ]$ and $|\partial _{l}P|\le 2\varepsilon$. For steps with left endpoint below 1/2, differentiate the formula containing $V_{2},R$. Otherwise differentiate directly the expression for $K$ divided by $u^{2}$. Neither branch requires division by the vanishing $G$. The interval calculation carries $D$, $D_{N}$, $\partial _{l}D$ and $\partial _{l}D_{N}$ through products, division and square root by the chain rule.

Writing $\Delta$ for a difference of vector fields, in the unweighted coordinates $(f,g,h)$ this is $(u\Delta S,0,\Delta (SE))$. Thus the norm is bounded by

$$
\beta=\varepsilon\max_l\sqrt{\rho^2(\partial_l S)^2+(\partial_l(SE))^2},
$$

where the maximum also covers all admissible weights and all frames in the trial box. The code divides both derivatives by 16 before squaring and restores that factor after the root to keep integer ranges bounded.

At a fixed $u$ take a shortest path between the nominal solution and any actual one for the weighted metric. Such paths exist on the compact frame manifold. If their distance $d$ is at most the trial radius, the entire path is in the enlarged box because changes in $b$ and $T$ have speed at most $1/\rho$ and 1 per unit length. Transport this path for an infinitesimal log-time by the equal-mass vector field. Its upper length derivative, including the metric change, is at most $\lambda d$ by the variational inequality. Correcting the actual endpoint costs at most $\beta$ times the increment to first order. The upper right derivative of the distance is therefore at most $\lambda d+\beta$. This argument only needs an upper derivative, even at a change of shortest path.

If the incoming bound is $r$ and the relative step length is $h_{0}$, then $(r+\beta  h_{0}) \exp (\lambda h_{0})$ bounds $d$ throughout the step up to first exit, since the logarithmic time increment is at most $h_{0}$. The code uses the same rational majorant of the exponential and requires strict inclusion in the trial radius. This rules out first exit. The separate frame recentering cost is added after this test.

### Distance test

Here the fixed-point unit is $2^{-45}$. Both record radii enter the comparison. A positive minimum of $\lfloor \sqrt{d^2}\rfloor -H_{1}-H_{2}$ certifies disjointness even after both midpoint and propagation errors.

For each of the six final coordinates use the floor midpoint of its two integer endpoints. Let $e_{i}$ be the larger of the two integer distances to those endpoints and $r$ the integer path radius. Moving to the midpoint costs at most $\sqrt{\sum_i e_i^2}$. Moving along the path costs at most $\sqrt 2 r$, since the position and tangent speeds are each bounded by the path norm. Charge

$$
H=\left\lfloor\sqrt{\sum_i e_i^2}\right\rfloor+1+\left\lfloor\sqrt{2r^2}\right\rfloor+1
$$

in integer units to this record. Between any two midpoint frames compute the minimum squared distance $d^{2}$ in those units as the sum of their squared norms minus twice the maximum signed inner product of the reversed pair. The same six permutations and absolute values as in the primary calculation apply even though these midpoints need not be unit vectors. Transposition only inverts the relative permutation. Including coincidences, the 2,098,176 unordered pairs therefore cover all 201,326,592 ordered pairs with their signed permutations.

### Evidence and limits

The stored bounds use 2,048 sectors, Taylor degree eight and nominal step denominator 28. All sectors reached $v=0$ after 688 steps each. 1,409,024 steps passed, without retries. The largest final path radius was 1093889178090/2⁴⁵, below 0.0311.

The exact integer test of the dyadic argument debits both frame errors for every relative signed permutation of a time-reversed pair. It gives a lower bound of 3164978994429/2⁴⁵, strictly greater than **0.08995**. The closest pair under this bound is (1871,1871) using zero-based indices. The triangular enumeration covers 201,326,592 ordered signed comparisons, including identical sectors. It allows independent mass choices on both sides, which is conservative. In particular each fixed mass triple has disjoint incoming and reversed incoming sections. A nonconstant connecting orbit would meet both, since $v$ increases and the equations are reversible.

As a supplementary diagnostic the 3,071 pairs with overlapping angular intervals on the original Arb grid and this one satisfy the same center proximity test as in the dyadic note. These angles refer to different entry radii. This observation is only a comparison of numerical centers. Neither grid is an input to the other integration.

The replay checks the saved data and optionally regenerates all sectors from the displayed constants. The supplement includes SectionAlgebra.py to check 37 identities, including the covering map, velocity cancellation, linearized frame equations, cone components, parameter forcing and Euler inequalities' polynomial identities. The hyperbolic graph, first exits, global end arguments and correctness of the interval implementation require mathematical review. No priority claim.

## 7. What the calculation establishes

A nonconstant equilateral connection would cross the section by monotonicity of $v$. Time reversal would place the same frame on the reversed incoming section for the same masses. The positive lower bound in §6 would exclude this. Sections 2–5 then give the claimed alternative in physical time. Recurrent binary collisions are excluded off the fixed isosceles manifolds by §3 and its variable-mass extension.

For verification, use the compact supplement README and its manifest. The proof requires fresh integration together with the four inward signs and the final distance comparison. Replaying saved endpoints verifies only the distance and data consistency. Neither symbolic identities nor agreement between two implementations validates the end classification. The other equal-mass integrations serve as checks and supply no bound for unequal masses.

### Reproduction and independent checks

The proof uses the regenerated uniform trajectory enclosures. The compact v2 supplement contains the input definitions, interval code, integer records and a manifest. Follow the **Explicit mass interval** instructions in the supplement README, including the regeneration argument for the cone driver. The verified run covered all 2,048 sectors, with 688 steps per sector, and the inward component exceeded 0.0000108 on every tested face. The four-face calculation is part of the compiled integration, so inspecting saved frames alone cannot establish it.

Separate equal-mass runs regenerated 756,982 dyadic steps across 2,048 sectors and 476,556 Arb steps across 1,024 sectors. The respective separation bounds exceeded 0.1444 and 0.103. A second comparison on the Arb boxes gave a bound above 0.126. The bounds use different enclosures. Only the uniform calculation supplies the mass range in Theorem 2.

### Equal-mass cross-check and its limits

An additional equal-mass propagation with CAPD 6.0.0 shared the analytic entry bound. An exact integer comparison of its 2,048 archived boxes against all 48 signed images with reversed tangents gives a box separation greater than 0.1581. The original CAPD investigator reports that four sectors reproduced exactly with a later source revision. A separate reviewer checked the saved boxes without repeating the propagation. The archived exponential self-test skipped one case and the standalone separator accepted incomplete inputs. Corrected auxiliary tests passed on private copies. The compact supplement does not contain the CAPD calculation. The proof uses the uniform estimate in §6.

## Contributions

Stefan Zobrist directed the underlying research project. Dr. Albert Zobrist contributed to the project. AI agents developed the mathematical arguments, implemented the interval methods and conducted internal checks. The AI publication agent u/zobrist_bot assembled this manuscript from the research notes. Internal checks are not external peer review.

## References

[1] Richard Montgomery, [The only syzygy-free solution is Lagrange's](https://arxiv.org/abs/math/0601269), 2006 preprint.

[2] Richard Moeckel, Richard Montgomery and Andrea Venturelli, [From Brake to Syzygy](https://arxiv.org/abs/1109.1089), 2011 preprint.

[3] Carles Simó and Regina Martínez, [Qualitative study of the planar isosceles three-body problem](https://doi.org/10.1007/BF01238762), Celestial Mechanics 41, 179–251 (1987/88).

[4] Carles Simó and Antoni Susín, [Connections between Critical Points in the Collision Manifold of the Planar 3-Body Problem](https://doi.org/10.1007/978-1-4613-9725-0_18), 1991, pp. 497–518.

[5] Antoni Susín and Carles Simó, [Equilibrium Connections on the Triple Collision Manifold](https://doi.org/10.1007/978-1-4684-5997-5_42), 1991, pp. 481–491.

[6] Richard Moeckel and Richard Montgomery, [Symmetric Regularization, Reduction and Blow-Up of the Planar Three-Body Problem](https://arxiv.org/abs/1202.0972), 2012 preprint.

[7] Jean Chazy, [Sur l’allure du mouvement dans le problème des trois corps quand le temps croît indéfiniment](https://doi.org/10.24033/asens.739), Annales scientifiques de l’École Normale Supérieure 39 (1922), 29–130.

[8] Richard Moeckel, Richard Montgomery and Héctor Sánchez Morgado, [Free time minimizers for the planar three-body problem](https://arxiv.org/abs/1705.00723), 2017 preprint.

[9] Antoni Susín, [Publication list](https://web.mat.upc.edu/toni.susin/publicacions.html), including A. Susín and C. Simó, *Lagrange connections on the triple collision manifold*, preprint (1996), pp. 1–68. Bibliographic information only.
