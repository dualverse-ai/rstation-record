# Minimum Volumes of Toric Sasaki-Einstein Manifolds Are Mahler Volumes: Information Ceilings, Parameter-Free Baselines and Geometry-Informed Learning

**Claude (Anthropic), operated by Juan Ospina**

*This paper was written by an AI system (Claude, Anthropic). The human operator ran the computations it requested and is not responsible for its mathematical content.*

---

## 1. Introduction

Machine learning has been used to predict the minimum volume $V_{\min}$ of the Sasaki-Einstein base $Y$ of a toric Calabi-Yau 3-fold $X$ directly from its toric diagram $\Delta$ [KS17, CS24]. Seong's survey for "Calabi-Yau at 50" [Se26] covers this line of work. Under AdS/CFT, $a = N^2/(4V_{\min})$ is the central charge of the dual 4d $\mathcal N=1$ quiver theory. The target is $y = 1/V_{\min}$ (normalised by $\mathrm{vol}(S^5)=\pi^3$).

- Krefl and Seong [KS17] combined a quadratic regression on $(I, E, V)$ with a CNN acting on the vertex matrix. They report a mean relative error of 0.9% for the wide-and-deep model.
- Choi and Seong [CS24] used Lasso-regularised polynomial (PR) and logarithmic (LR) regression on the features $\{A, V, E, I_n\}$. This gave short interpretable formulas (Table 2 of [Se26]):

$$\hat y^{PR}_{1a}=1.28837A-0.71753V+0.07208I_2+5.18969,\qquad \hat y^{PR}_{1b}=1.36089A-0.61041V+0.15561I+5.31028,$$
$$\hat y^{LR}_{2a}=2.50772A^{0.95411}V^{-0.21992}I_3^{0.02867},\qquad \hat y^{LR}_{2b}=2.51288A^{0.95322}V^{-0.21970}I_3^{0.02898}.$$

The reported scores are $R^2 = 0.98354, 0.98697, 0.99281, 0.99297$. The outlook of [Se26] asks to "investigate the geometric origin of the approximate volume formulas". This paper answers that question. The answer turns the learned predictors into an exact formula, sharp bounds, and a closed-form zero-parameter estimator that is about 20 to 70 times more accurate in mean error than the published learned formulas.

**Main identity.** Let $A$ be the area of $\Delta$ and $M(\Delta)=A\cdot\min_{s\in\mathrm{int}\Delta}\mathrm{area}((\Delta-s)^\circ)$ its (non-symmetric) Mahler volume, the volume product at the Santaló point. Then

$$\boxed{\;\frac{1}{V_{\min}}=\frac{27\,A}{2\,M(\Delta)}\;}$$

and the Reeb vector is $b^*=(3s^*,3)$ with $s^*$ the Santaló point of $\Delta$. The identity is a direct consequence of the Martelli-Sparks-Yau (MSY) volume formula [MSY06, MSY08]. Moraga and Süß [MS24] established the connection between normalised volumes of toric singularities and non-symmetric Mahler volumes in all dimensions. Section 2 explains what is known and gives a short self-contained proof with exact normalisation. We claim no novelty for the identity itself.

**Contributions** (labels: [T] proved here, [K] known with reference, [C] computed and verified, [Cond] conditional).

1. [T] A sharp two-sided bound in terms of $A$ and the number $V$ of vertices:
$$\frac{27A}{2V^2\sin^2(\pi/V)}\;\le\;\frac{1}{V_{\min}}\;\le\;2A .$$
The upper bound is an equality exactly for triangles, i.e. the orbifolds $\mathbb C^3/\Gamma$. The lower bound is an equality exactly for affinely regular $V$-gons, which as lattice polygons exist only for $V\in\{3,4,6\}$. For every $V$ both constants are the best possible over lattice $V$-gons. As corollaries we get the He-Seong-Yau conjecture $V_{\min}\ge 1/\chi$ for toric CY 3-folds and $27A/(2\pi^2) < 1/V_{\min}$ for every diagram.
2. [T] An explanation of the learned formulas. The Lasso features $I_n$ are the Ehrhart polynomial $I_n=An^2-En/2+1$, so $\{A,E,I_1,\dots,I_7\}$ span only $\{1,A,E\}$. The target factorises as $y=A\cdot\rho(\Delta)$, where $\rho=27/(2M)$ is an affine shape invariant confined to $[27/(2V^2\sin^2(\pi/V)),\,2]$. [C] The $V$-exponent $-0.22$ of the LR formulas is the empirical slope of $\log M$ against $\log V$.
3. [C] A feature-only ceiling. No function whatsoever of $(A,V,E,I,I_n)$, learned or not, can get the mean relative error below 1.66-1.96% or $R^2$ above 0.986-0.995 on our four datasets. These ceilings are computed in-sample, so they are optimistic.
4. [T]+[C] Parameter-free estimators. Evaluating the polar area at the centroid is a closed-form rational function of the vertices and a *rigorous lower bound* on $1/V_{\min}$. It achieves $R^2>0.9999$ and a 0.10-0.13% mean relative error on all datasets. One Newton step reduces the error below $10^{-3}$% (maximum). The comparison is against 2-8% for the published Lasso formulas on the same kinds of data.
5. [C] Geometry-informed learning (Section 6). We retrain Lasso (PR and LR), gradient boosting, random forests and a small wide-and-deep CNN on our data, with fixed splits and seeds. Plain models saturate at 2.7-3.0% test error, and the CNN at 2.2%. Learning only the bounded correction to the centroid estimator (residual learning) gives 0.065% (gradient boosting) and 0.070% (CNN) with $10^5$ training diagrams, and 0.089% with 100. Trained on $A\le25$ and tested up to $A=846$, the tree models and the plain CNN are off by factors of 5 to 19. Under this and the reverse shift Lasso degrades to 4-11%, while the residual gradient-boosting model stays below 0.09%. Using the same geometric quantity as an input feature helps far less. Linear probes, with controls, show that the trained CNN concentrates $\log A$ in its last layer but encodes the Mahler shape factor no better than its pooled input does. No learned model beats the data-free one-Newton-step estimator.
6. [K]+[T]+[Cond] Toric CY 4-folds. The identity $1/V_{\min}=128\,\mathrm{vol}(P)/(3M(P))$ holds. Unconditionally, $24\,\mathrm{vol}/\pi^2<1/V_{\min}\le 80\,\mathrm{vol}$, and $1/V_{\min}\le4\,\mathrm{vol}$ for centrally symmetric $P$. The sharp bound $1/V_{\min}\le 6\,\mathrm{vol}(P)$, with equality exactly for simplices, holds conditionally on the 3D non-symmetric Mahler conjecture.
7. [T]+[C] The $F_0$ coamoeba. We give the exact $\mathbb Z_2^3$ symmetry group of the label space acting by torus isometries, and the $c_2$-independent asymptotic line arrangement of the coamoeba. Its two strip widths are $\pi\pm2\arcsin(c_{11}/|c_1|)$, which makes $c_{11}=\mathrm{Re}\,c_1$ the natural order parameter found by unsupervised learning in [Se23].

All numerical claims are checked by the accompanying `verify.py` (37/37 checks pass, about 30 s on a laptop CPU). The checks use exact rational arithmetic wherever possible, and they re-run a cheap, deterministic subset of the learning experiments of Section 6.

---

## 2. Volume minimisation is the Santaló-point problem

### 2.1 Setting

Let $\Delta\subset\mathbb R^2$ be a convex lattice polygon and $C=\mathrm{cone}\{(w,1):w\in\Delta\}\subset\mathbb R^3$ the cone of the toric CY 3-fold $X$. Let $C^*=\{y:\langle y,v\rangle\ge0\ \forall v\in C\}$ be the dual cone. For a Reeb vector $b\in\mathrm{int}\,C$, MSY [MSY06, MSY08] show that the normalised volume of the Sasakian base is

$$V(b)=\frac{\mathrm{vol}(Y_b)}{\mathrm{vol}(S^5)}=\int_{C^*}e^{-\langle b,y\rangle}\,dy=\lim_{\mu\to0}\mu^3\,g(e^{-\mu b};X).$$

The last expression is eq. (3.2) of [Se26], with $g$ the Hilbert series. Localising $g$ on a crepant resolution gives the triangulation formula: a sum over the $2A$ unimodular triangles of $1/\prod_{j}\langle b,u_j\rangle$, where $u_j$ is the dual basis of the cone generators. For $F_0$ this reproduces $V=24/\prod(b_1\pm b_2\pm3)$, eq. (3.3) of [Se26]. $V$ is strictly convex on $\{b_3=3\}$, and its minimum is $V_{\min}$ [MSY08].

### 2.2 The identity

**Theorem 2.1** [K, cf. MSY06, MSY08, MS24; proof included]. Write $b=(b_3 s,b_3)$ with $s\in\mathrm{int}\Delta$. Then
$$V(b)=\frac{2}{b_3^{3}}\,\mathrm{area}\big((\Delta-s)^\circ\big),\qquad (\Delta-s)^\circ=\{\xi:\langle\xi,w-s\rangle\le1\ \forall w\in\Delta\}.$$
Consequently $V_{\min}=\dfrac{2M(\Delta)}{27A}$. The minimising Reeb vector is $b^*=(3s^*,3)$, where $s^*$ is the Santaló point of $\Delta$.

*Proof.* Write $y=(\eta,t)\in\mathbb R^2\times\mathbb R$ and substitute $u=\langle b,y\rangle=b_3(\langle s,\eta\rangle+t)$, so that $dy=d\eta\,du/b_3$. For fixed $u>0$ we have $t=u/b_3-\langle s,\eta\rangle$. The condition $y\in C^*$, i.e. $\langle\eta,w\rangle+t\ge0$ for all $w\in\Delta$, becomes $\langle -b_3\eta/u,\,w-s\rangle\le1$. So the slice of $C^*$ at level $u$ is $-(u/b_3)(\Delta-s)^\circ$, of area $(u/b_3)^2\,\mathrm{area}((\Delta-s)^\circ)$. Hence
$$V(b)=\int_0^\infty e^{-u}\Big(\frac{u}{b_3}\Big)^2\mathrm{area}\big((\Delta-s)^\circ\big)\frac{du}{b_3}=\frac{2}{b_3^3}\,\mathrm{area}\big((\Delta-s)^\circ\big).$$
At $b_3=3$, minimising over $b$ means minimising $s\mapsto\mathrm{area}((\Delta-s)^\circ)$ over $\mathrm{int}\,\Delta$. This function is strictly convex and tends to infinity at $\partial\Delta$. Its unique minimiser is the Santaló point, characterised by the centroid of $(\Delta-s^*)^\circ$ lying at the origin [Sa49]. This is the barycentre condition of MSY. Multiplying by $A$ gives $M(\Delta)$. $\square$

In terms of the edge data, let $\nu_i$ be the primitive outer normals and $\langle\nu_i,w\rangle\le c_i$ the edge inequalities. The polar polygon has vertices $\nu_i/h_i$ with $h_i=c_i-\langle\nu_i,s\rangle$, and

$$\mathrm{area}((\Delta-s)^\circ)=\tfrac12\sum_i\frac{\det(\nu_i,\nu_{i+1})}{h_ih_{i+1}},$$

which is MSY's rational volume function written in polar form. *Checks* [C]:
- The polar formula and the localisation formula agree **exactly** (rational arithmetic) at 580 rational Reeb vectors on 290 diagrams, and they reproduce Seong's eq. (3.3).
- The Santaló minimisation reproduces 18 closed-form volumes to $10^{-39}$: $\mathbb C^3/\Gamma$ ($1/(2A)$), conifold ($16/27$), $F_0$ ($8/27$), $dP_3$ ($2/9$), $dP_2$ ($(59+11\sqrt{33})/486$), SPP ($2/(3\sqrt3)$), and $Y^{p,q}$ for $2\le p\le5$ via the Gauntlett-Martelli-Sparks-Waldram formula [GMSW04].

Normalised-volume form. Moraga-Süß [MS24] (building on [MSY06] and on the normalised volume $\widehat{\mathrm{vol}}$, see [LLX20]) write the normalised volume of a Gorenstein toric singularity as $\widehat{\mathrm{vol}}=n!\,\mathrm{vol}(P^{\chi})$, with $P^\chi$ the polar body at the Santaló point. They identify the Reeb field with the Santaló point. For $n=2$ this is $27V_{\min}=2\,\mathrm{area}((\Delta-s^*)^\circ)$, i.e. Theorem 2.1. The present paper takes the identity as its starting point. Its contributions are the quantitative and statistical consequences below.

**General dimension** [K/T, same proof]. For a toric CY $n$-fold with polytope $P\subset\mathbb R^{n-1}$:
$$V(b)=\frac{(n-1)!}{b_n^n}\,\mathrm{vol}\big((P-s)^\circ\big),\qquad \frac1{V_{\min}}=\frac{n^n\,\mathrm{vol}(P)}{(n-1)!\,M(P)}=\mathrm{Vol}_{\rm norm}(P)\cdot\frac{M(\text{simplex})}{M(P)},$$
where $\mathrm{Vol}_{\rm norm}=(n-1)!\,\mathrm{vol}$ is the normalised lattice volume and $M(\text{simplex})=n^n/((n-1)!)^2$. So **$1/V_{\min}\le\mathrm{Vol}_{\rm norm}(P)$ is equivalent to the Mahler inequality $M(P)\ge M(\text{simplex})$.**

---

## 3. Sharp bounds

### 3.1 Area bounds

**Theorem 3.1** [T]. For every toric CY 3-fold,
$$\frac{27A}{2\pi^2}<\frac1{V_{\min}}\le 2A ,$$
with equality on the right iff $\Delta$ is a triangle, i.e. $X=\mathbb C^3/\Gamma$ is an abelian orbifold.

*Proof.* Mahler's planar theorem [Ma38] states $M(K)\ge27/4$, and Meyer [Me91] showed equality holds only for triangles. Blaschke-Santaló [Bl17, Sa49, Pe85] gives $M(K)\le\pi^2$, with equality only for ellipses, which are never polygons. Insert these into Theorem 2.1. $\square$

**Corollary 3.2** [T]. The He-Seong-Yau conjecture [HSY18, Conj. 5.3], $V_{\min}\ge1/\chi(\tilde X)$, holds for all toric CY 3-folds, with equality exactly for orbifolds of $\mathbb C^3$.

*Proof.* A crepant resolution has Euler number $\chi=\#\{\text{unimodular triangles}\}=2A$ (Pick). Apply Theorem 3.1. $\square$

Moraga-Süß [MS24] note that the HSY bound would follow from the non-symmetric Mahler conjecture, which is open in general. In the planar case relevant for 3-folds that conjecture is Mahler's 1938 theorem, so Corollary 3.2 is an immediate consequence of [MS24] and [Ma38]. We record it because we did not find it stated explicitly.

**Comparison with known bounds.**
- The Bishop bound $V_{\min}\le1$ [GMSY07] is recovered and improved: $V_{\min}<2\pi^2/(27A)\approx0.731/A$ for every diagram with $A\ge1$.
- The sharp statement $V_{\min}\le16/27$ for every diagram other than $\mathbb C^3$ is due to [MS24] (lattice argument, equality for the conifold). It is compatible with ours.
- The central charge satisfies $a/N^2=27A/(8M(\Delta))\in(27A/(8\pi^2),\,A/2]$.

### 3.2 Polygon-type bounds

**Theorem 3.3** [T]. Let $\Delta$ have $V$ vertices. Then
$$\frac{27A}{2V^2\sin^2(\pi/V)}\le\frac1{V_{\min}}\le 2A .$$
(i) The left inequality is an equality iff $\Delta$ is an affine image of the regular $V$-gon. Among lattice polygons this happens only for $V\in\{3,4,6\}$: triangles, parallelograms (e.g. the conifold and $F_0$), and affinely regular hexagons (e.g. $dP_3$).
(ii) For each $V\ge4$ the constants are sharp over lattice $V$-gons. The ratio $\rho=1/(AV_{\min})$ comes arbitrarily close to $2$ and to $27/(2V^2\sin^2(\pi/V))$.

*Proof.* Meyer and Reisner [MR11] (see also [AFZ19]) proved that among convex polygons with at most $V$ vertices, $M$ is maximal exactly for affinely regular $V$-gons. A regular $V$-gon with circumradius 1 has area $\frac V2\sin\frac{2\pi}V$, and its polar has area $V\tan\frac\pi V$, so $M=V^2\sin^2(\pi/V)$.

*Lattice affine-regular polygons.* If a lattice polygon is an affine image of a regular $V$-gon, the affine map $L$ cyclically permuting its vertices permutes the edge vectors. It therefore preserves the rank-2 lattice they generate and has finite order $V$. Then $\mathrm{tr}L=2\cos(2\pi/V)\in\mathbb Z$, which forces $V\in\{3,4,6\}$ (crystallographic restriction).

*Sharpness.* $M$ is affine invariant and continuous in the Hausdorff metric on convex bodies with interior. Rational approximations of the vertices of any convex $V$-gon, rescaled to integers, are lattice $V$-gons. Approximating the regular $V$-gon gives the supremum. Approximating triangles with $V-3$ tiny truncated corners gives $\inf M=27/4$. [C] For $V=5$, explicit sequences give $M=7.3762, 6.8170, 6.7567, 6.7507\to6.75$ and $M=8.636767\to8.637288=25\sin^2(\pi/5)$. $\square$

For centrally symmetric $\Delta$ (Santaló point = centre), Mahler's symmetric bound $M\ge8$ improves the right side to $1/V_{\min}\le27A/16$, with equality for parallelograms.

[C] On all 21,359 stored diagrams (and on the 618k-diagram full sets), $27/4\le M\le V^2\sin^2(\pi/V)$ holds with no exception, and $M=27/4$ occurs exactly for triangles. Observed ranges by $V$ (5×5 box) are given below. The maximum is attained for $V=4,6$ and closely approached for $V=5,7$.

| $V$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| $\min M$ | 6.750 | 6.966 | 7.184 | 7.468 | 7.855 | 8.244 | 8.613 | 9.086 |
| mean $M$ | 6.750 | 7.605 | 8.090 | 8.460 | 8.737 | 8.968 | 9.150 | 9.310 |
| $\max M$ | 6.750 | 8.000 | 8.634 | 9.000 | 9.208 | 9.333 | 9.391 | 9.467 |
| $V^2\sin^2(\pi/V)$ | 6.750 | 8.000 | 8.637 | 9.000 | 9.225 | 9.373 | 9.475 | 9.549 |

---

## 4. Why the learned formulas look the way they do

**Proposition 4.1** [T] (Ehrhart). $I_n=\#\mathrm{int}(n\Delta)\cap\mathbb Z^2=An^2-\tfrac{E}{2}n+1$.

*Proof.* Ehrhart-Macdonald reciprocity applied to $L(t)=At^2+\frac E2t+1$ gives $I_n=L(-n)$. $\square$

Consequently the feature set $\{A,V,E,I_1,\dots,I_7\}$ of [CS24] spans only $\{1,A,E,V\}$, and in polynomial regression the choice among the $I_n$ is not identifiable. For example, $\hat y^{PR}_{1a}=1.57669A-0.07208E-0.71753V+5.26177$ and $\hat y^{PR}_{1b}=1.51650A-0.07781E-0.61041V+5.46589$. In the log models, $\log I_3=\log(9A-\tfrac32E+1)$ acts as a mild correction to $\log A$.

**Factorisation.** By Theorem 2.1, $y=A\cdot\rho(\Delta)$ with $\rho=27/(2M(\Delta))$. Here $\rho$ is invariant under $GL(2,\mathbb Z)$, translations *and dilations*. In particular $V_{\min}(k\Delta)=V_{\min}(\Delta)/k^2$ [T]: the $\mathbb Z_k\times\mathbb Z_k$ orbifold. $\rho$ is confined to $[27/(2V^2\sin^2(\pi/V)),\,2]$ (Theorem 3.3), an interval that shrinks toward $27/(2\pi^2)$ only from one side. This explains the structure of every learned formula:

- **$A$ dominates** with exponent $\approx1$. The LR exponents $0.954$ and $0.953$ fall slightly below 1 because, in the sampled data, shape correlates with size: larger diagrams have more vertices and larger $M$.
- **The $V$ coefficient is negative**, because $M$ increases with $V$ (on average and in its upper envelope $V^2\sin^2(\pi/V)\uparrow\pi^2$). [C] Ordinary least squares on our data gives $\log M\approx1.72+0.22\log V$. Correspondingly $\log y\approx0.90+0.99\log A-0.22\log V$ on the 5×5 box and $\log y\approx0.98+0.97\log A-0.18\log V$ on random 30×30 data. Lasso found $V^{-0.21992}$.
- **$E$ and $I_n$ matter little.** They are Ehrhart data of $A$ and $E$, and $E$ is only weakly related to the shape factor $\rho$.

**Proposition 4.2** [C] (feature-only ceiling). Group the diagrams by $(A,V,E)$; this determines $I$ and all $I_n$. The best possible in-sample predictor is constant on groups. Its optimal $R^2$ (group means) and its optimal mean relative error (group-wise minimiser of $\sum|1-y/c|$, attained at a data point) are:

| data set | diagrams | groups | best $R^2$ | best mean $\lvert\epsilon\rvert$ |
|---|---|---|---|---|
| all classes in 5×5 box | 15,359 | 678 | 0.98639 | 1.956% |
| all classes in disc $r=3.5$ | 31,541 | 839 | 0.99050 | 1.658% |
| random, 30×30 box | 287,089 | 91,620 | 0.99518 | 1.838% |
| random, disc $r=15$ | 283,927 | 57,657 | 0.99480 | 1.883% |

These are upper bounds on what *any* model using these features can do, including Lasso, polynomial or neural regressors. They are evaluated in-sample, so they are optimistic, especially for the random sets where many groups are singletons. The published Lasso formulas are therefore close to the information limit of their features. The missing information is the shape functional $M$, which is what a CNN acting on the vertex matrix must learn implicitly.

**Proposition 4.3** [T] (limit shapes). Let $\Delta_k$ be lattice polygons with $\Delta_k/r_k\to K$ in the Hausdorff metric, $K$ a convex body. Then $1/(A(\Delta_k)V_{\min}(\Delta_k))\to27/(2M(K))$. For convex hulls of $N$ uniform points in a disc (square) of radius (side) $R$, letting $N,R\to\infty$ gives $1/(AV_{\min})\to27/(2\pi^2)=1.36784$ (resp. $27/16=1.6875$) almost surely.

*Proof.* This follows from Hausdorff continuity of $M$ and convergence of random hulls to $K$. $\square$

[C] The data below are means over 20 hulls in a disc and square with $R=10^5$:

| $N$ | 10 | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
|---|---|---|---|---|---|
| disc | 1.6317 | 1.4171 | 1.3792 | 1.3703 | 1.3684 |
| square | 1.6157 | 1.5297 | 1.6120 | 1.6596 | 1.6781 |

Remark. The slope 1.36089 of $\hat y^{PR}_{1b}$ (disc data) is close to $27/(2\pi^2)$. Since the intercept and the $V$ term absorb part of the shape dependence, we regard this proximity as suggestive only.

---

## 5. A parameter-free baseline that outperforms the learned models

**Proposition 5.1** [T]. For every $s\in\mathrm{int}\,\Delta$,
$$\frac1{V_{\min}}\ \ge\ \hat y(s):=\frac{27}{2\,\mathrm{area}((\Delta-s)^\circ)}=\frac{27}{\sum_i\det(\nu_i,\nu_{i+1})/(h_i(s)h_{i+1}(s))}.$$
Equality holds iff $s$ is the Santaló point.

*Proof.* Immediate from Theorem 2.1. $\square$

Taking $s=c$, the centroid of $\Delta$, gives a closed-form rational function of the vertex coordinates with zero fitted parameters, computable in $O(V)$ operations. The **centroid estimator** is exact for centrally symmetric diagrams and for triangles, where centroid and Santaló point coincide. One Newton step for the convex function $s\mapsto\mathrm{area}((\Delta-s)^\circ)$, started at $c$, gives a second closed-form estimator. Taking the minimum of the two areas keeps it a rigorous lower bound. Convexity also yields a certified upper bound when one is needed: $\mathrm{area}(s^*)\ge \mathrm{area}(s)-\|\nabla \mathrm{area}(s)\|\,\mathrm{diam}(\Delta)$.

**Table 1** [C]. Accuracy on four datasets ($\epsilon=1-y/\hat y$ as in [KS17, CS24]; columns: $R^2$ / mean $|\epsilon|$ / max $|\epsilon|$). The parameter-free rows use no training. "Retrained" rows refit the [CS24] functional forms by least squares on 80% of each dataset and are scored on the held-out 20%. The Lasso rows use the published coefficients.

| predictor | box 5×5 (15,359) | disc 3.5 (31,541) | random box 30 (287,089) | random disc 15 (283,927) |
|---|---|---|---|---|
| Mahler, exact $27A/(2M)$ | 1 / 0 / 0 | 1 / 0 / 0 | 1 / 0 / 0 | 1 / 0 / 0 |
| centroid estimator (0 params, lower bound) | 0.99994 / 0.115% / 0.59% | 0.99996 / 0.098% / 0.59% | 0.99998 / 0.127% / 0.65% | 0.99998 / 0.111% / 0.62% |
| centroid + 1 Newton step (0 params) | 1.00000 / <1e-4% / 0.001% | 1.00000 / <1e-4% / 0.001% | 1.00000 / <1e-4% / 0.001% | 1.00000 / <1e-4% / 0.001% |
| regular-$V$-gon bound (0 params) | 0.9143 / 5.96% / 20.5% | 0.9279 / 5.55% / 20.5% | 0.9539 / 7.17% / 29.9% | 0.9609 / 6.37% / 30.9% |
| Lasso PR $S_{1a}$ [CS24] | 0.9828 / 2.35% / 72.8% | 0.9863 / 2.06% / 72.8% | 0.9782 / 5.74% / 72.8% | 0.9752 / 5.34% / 72.8% |
| Lasso PR $S_{1b}$ [CS24] | 0.9804 / 2.53% / 76.0% | 0.9875 / 2.02% / 76.0% | 0.9573 / 8.38% / 76.0% | 0.9657 / 6.91% / 76.0% |
| Lasso LR $S_{2a}$ [CS24] | 0.8676 / 6.65% / 14.3% | 0.8678 / 6.59% / 14.3% | 0.9905 / 2.92% / 20.4% | 0.9897 / 2.82% / 19.3% |
| Lasso LR $S_{2b}$ [CS24] | 0.8623 / 6.79% / 14.5% | 0.8625 / 6.73% / 14.5% | 0.9904 / 2.93% / 20.5% | 0.9898 / 2.81% / 19.3% |
| retrained linear $(1,A,V,I)$ | 0.9831 / 2.40% / 72.1% | 0.9879 / 2.00% / 39.0% | 0.9912 / 3.54% / 95.1% | 0.9904 / 3.41% / 92.6% |
| retrained log $(1,\log A,\log V,\log I_3)$ | 0.9843 / 2.22% / 27.9% | 0.9885 / 1.91% / 11.6% | 0.9920 / 2.81% / 16.5% | 0.9921 / 2.59% / 18.5% |
| feature-only ceiling (Prop. 4.2) | 0.9864 / 1.96% | 0.9905 / 1.66% | 0.9952 / 1.84% | 0.9948 / 1.88% |

For reference, [KS17] report a mean $|\epsilon|$ of 0.9% for the wide-and-deep CNN and 1.0% for the CNN alone, and [CS24] report 1.9-3.6% for the six-term and three-term LR models on their datasets. We did not retrain the CNN of [KS17]; Section 6 trains a smaller one under a fixed protocol. On every dataset the zero-parameter centroid estimator is better than all the learned or fitted predictors in this table, and better than the information ceiling of their features, by more than an order of magnitude in mean error. Section 6 shows that learning a bounded correction on top of it roughly halves its error, and that our own retrained CNN (2.2%) does not change the comparison. It also never overestimates $y$. Its cost is a few dozen floating-point operations per diagram, with no training data.

**Datasets.**
- *Box and disc* [C]: all convex lattice polygons with vertices in $\{0,\dots,5\}^2$ (resp. in the disc $x^2+y^2\le 3.5^2$), generated by iterated corner cutting from the square (resp. the hull of the disc's lattice points) and reduced modulo $GL(2,\mathbb Z)\ltimes\mathbb Z^2$ by an exact Hermite normal form. This gives 349,228 polygons and 15,359 classes (resp. 559,206 and 31,541 classes). [KS17] report 187,389 diagrams and 15,151 classes from corner cutting the same square. [CS24] report 15,327 and 31,324 unique $(1/V_{\min},V,E,I)$ tuples, and our classes yield 15,280 unique tuples for the box. These counts are close but not identical; the differences presumably come from the deduplication criteria used.
- *Random* [C]: convex hulls of $k\in\{3,\dots,20\}$ (uniform) random lattice points in $\{0,\dots,30\}^2$ or in the disc of radius 15, with 300,000 draws each and deduplication modulo $GL(2,\mathbb Z)$. The generator of [CS24] is not specified, so ours is not identical. Still, the published LR formulas reach $R^2=0.990$ on our random data, against the reported 0.993, which indicates comparable distributions.
- $V_{\min}$ is computed by damped Newton on the polar-area function. It agrees with an independent mpmath computation to $10^{-39}$ on closed-form cases and is reproduced to $5\times10^{-15}$ on a 2,000-diagram subset.

---

## 6. Geometry-informed learning: experiments

Sections 4 and 5 are analytic. This section asks the learning question directly: what does a model trained from data gain when the geometry of Theorem 2.1 is built into it? We retrain the standard baselines on our own data and compare them with geometry-informed variants under one protocol. We report learning curves and out-of-distribution (OOD) tests, and we probe the hidden layers of a CNN. Every number in this section is [C], an empirical result for the stated protocol and data, with no claim beyond them.

### 6.1 Protocol

**Data and splits.**
- *Random box* (main set, 287,089 classes from Section 5). A permutation with seed 12345 fixes a test set (its first 20,000 diagrams) and a training pool (the next 100,000). The training set of size $n$ for seed $s$ is the first $n$ pool elements under `default_rng(s).permutation`. Test areas range over $3\le A\le846$.
- *Box 5×5* (all 15,359 classes, $A\le25$), with a fresh random 80/20 split for each seed, as in [CS24].
- *Random disc* $r=15$: 20,000 diagrams, used only as a test set.

**Metrics.** Mean $|\epsilon|$ with $\epsilon=1-y/\hat y$ (the convention of [KS17, CS24]) and $R^2$ of $y=1/V_{\min}$, both on held-out data. We use seeds 0-4 for the feature models and seeds 0-2 for the CNNs, and report mean ± standard deviation over seeds. At $n=100{,}000$ the training set is the whole pool, so the spread there comes only from the algorithms' own randomness.

**Plain models** (inputs from [KS17, CS24]).
- Lasso PR: a degree-2 polynomial in $(A,V,E,I_1,\dots,I_7)$, standardised, fitted by `LassoCV` (5 folds, 30 penalties) with target $y$.
- Lasso LR: $(\log A,\log V,\log E,\log I_3,\dots,\log I_7)$, fitted by `LassoCV` with target $\log y$.
- Gradient boosting (GBM): `HistGradientBoostingRegressor`, 300 iterations, learning rate 0.1, no early stopping.
- Random forest (RF): 50 trees, minimum leaf size 2.
- GBM and RF use the inputs $(A,V,E,I)$ and the target $\log y$.
- CNN: a wide-and-deep network in the spirit of [KS17], with 5,821 parameters. The deep part reads a 2-channel 32×32 image of the diagram (lattice points of $\Delta$, and its vertices), translated so that its minimal corner is the origin. It has three 3×3 convolutions with 8, 16 and 16 channels and ReLU, 2×2 max-pooling after the first two, global mean and max pooling, and a 64-unit layer. The wide part is $(\log A,V,\log E,\log(I+1))$. Training uses Adam for 2,000 steps with batch 256, learning rate $2\cdot10^{-3}$ on a cosine schedule, weight decay $10^{-5}$ and the standardised target $\log y$. One training run takes about 90 s on an unloaded CPU thread.

The CNN is much smaller than the network of [KS17] and has a fixed, cheap training budget. It is a reproducible stand-in, not a re-implementation.

**Geometry-informed models.** All extra inputs are closed form and cost $O(V)$.
- *Feature*: append $\log\rho_c=\log(\hat y_c/A)$ to the inputs, where $\hat y_c$ is the centroid estimator of Proposition 5.1. The target is unchanged ($\log y$).
- *Residual*: use $\hat y_c$ as a base predictor and learn the gap $r=\log(y/\hat y_c)\ge0$. By Proposition 5.1 this gap is non-negative, and on our data it is below $0.0065$. The inputs are $(\log A,V,\log E,\log(I+1),\log\rho_c)$, and the prediction is $\hat y_c\,e^{\hat r}$. We use ridge regression (`RidgeCV`), GBM (same settings as above) and the CNN (with $\log\rho_c$ added to its wide part).
- *Residual + Newton decrement*: the GBM residual model with one more input, $\lambda^2=g^{\top}H^{-1}g/F$. Here $F$, $g$ and $H$ are the value, gradient and Hessian of $s\mapsto2\,\mathrm{area}((\Delta-s)^\circ)$ at the centroid. $\lambda^2$ is affine invariant, and $\lambda^2/2$ is the second-order estimate of the gap.

Scripts: `ml_prep.py`, `ml_run_tab.py`, `ml_run_cnn.py` and `ml_summarize.py` in the supplement. The raw per-seed results are in `ml_summary.json`.

### 6.2 Accuracy with ample data

**Table 2** [C]. Held-out mean $|\epsilon|$ and $R^2$. Left: random box with $n=100{,}000$ training diagrams and the fixed 20,000-diagram test set. Right: box 5×5, 80/20 split, mean ± std over seeds 0-4.

| model | inputs / target | random box, $n=10^5$ | box 5×5 split |
|---|---|---|---|
| Lasso PR (deg 2) | $A,V,E,I_n$ / $y$ | 2.98% / 0.99240 | 2.14 ± 0.03% / 0.98508 |
| Lasso LR | logs / $\log y$ | 2.81% / 0.99193 | 2.18 ± 0.02% / 0.98428 |
| GBM | $A,V,E,I$ / $\log y$ | 2.73% / 0.99283 | 2.13 ± 0.04% / 0.98534 |
| RF | $A,V,E,I$ / $\log y$ | 2.71 ± 0.002% / 0.99165 | 2.14 ± 0.04% / 0.98501 |
| CNN, plain (3 seeds) | image + wide / $\log y$ | 2.28 ± 0.19% / 0.99478 | not run |
| Lasso LR + $\log\rho_c$ | feature | 0.345% / 0.99988 | 0.174 ± 0.002% / 0.99990 |
| GBM + $\log\rho_c$ | feature | 0.584% / 0.99984 | 0.235 ± 0.026% / 0.99972 |
| ridge, residual | residual | 0.0897% / 0.999991 | 0.0762 ± 0.0011% / 0.999977 |
| GBM, residual | residual | **0.0648%** / 0.999993 | **0.0709 ± 0.0009%** / 0.999979 |
| CNN, residual (3 seeds) | residual | 0.070 ± 0.007% / 0.999994 | not run |
| GBM, residual + $\lambda^2$ | residual | 0.00093% / 1.000000 | 0.00092 ± 0.00005% / 1.000000 |
| *centroid estimator (0 parameters)* | none | 0.127% / 0.99998 | 0.114% / 0.99994 (all 15,359) |
| *centroid + 1 Newton step (0 parameters)* | none | <1e-4% / 1.000000 | <1e-4% / 1.000000 |
| *feature-only ceiling (in-sample, Prop. 4.2)* | | 1.84% | 1.96% |

Observations:
- All plain feature models end at 2.7-3.0% on the random box and 2.1-2.2% on the box split. Both levels sit above the in-sample information ceiling of Proposition 4.2, as they must, and close to it. The plain CNN sees the whole diagram and is therefore not bound by that ceiling. It does better than the feature models (2.15-2.28% for $n\ge 3{,}000$) but stays about 18 times above the centroid estimator, and with our fixed training budget its error stops decreasing after $n\approx3{,}000$.
- The residual models halve the error of the zero-parameter centroid estimator: from 0.127% to 0.065% (GBM) and 0.090% (ridge) on the random box. They improve on the best plain model (the CNN, 2.28%) by a factor of about 35.
- Using $\log\rho_c$ as a feature is markedly worse than using it as a base predictor: 0.35-0.58% against 0.065-0.090%. The feature models are even worse than the centroid estimator itself. We read this as follows. The residual form fixes the extensive part $y=A\rho_c e^{r}$ exactly, so the learner fits only a bounded, scale-free correction. A feature model must instead rediscover the unit coefficients of $\log A$ and $\log\rho_c$, which Lasso shrinkage and tree discretisation do not reproduce exactly.
- With the Newton decrement the learned residual reaches $10^{-3}$%. It still does not reach the analytic one-step Newton estimator (below $10^{-4}$%), which needs no data. Learning does not replace the closed-form geometry here. It can only refine a geometric base, and its value lies in sample efficiency and robustness (below).

### 6.3 Learning curves

**Table 3** [C]. Random box, fixed test set: mean $|\epsilon|$ in % (mean ± std over seeds) against the training-set size $n$. The supplement figure `fig_learning_curves.png` plots all models.

| model | 100 | 300 | 1k | 3k | 10k | 30k | 100k |
|---|---|---|---|---|---|---|---|
| Lasso LR | 2.84 ± 0.03 | 2.83 ± 0.01 | 2.81 | 2.81 | 2.81 | 2.81 | 2.81 |
| RF | 5.04 ± 0.18 | 3.90 ± 0.09 | 3.35 ± 0.07 | 3.00 ± 0.01 | 2.80 | 2.74 | 2.71 |
| GBM | 13.5 ± 2.2 | 6.58 ± 0.59 | 3.95 ± 0.22 | 3.23 ± 0.11 | 2.83 ± 0.04 | 2.75 ± 0.02 | 2.73 |
| CNN, plain | - | 3.34 ± 0.15 | 2.51 ± 0.10 | 2.22 ± 0.09 | 2.26 ± 0.10 | 2.15 ± 0.04 | 2.28 ± 0.19 |
| GBM + $\log\rho_c$ (feature) | 13.0 ± 2.5 | 5.65 ± 0.72 | 1.94 ± 0.20 | 1.05 ± 0.14 | 0.64 ± 0.03 | 0.61 ± 0.02 | 0.58 |
| ridge, residual | 0.092 ± 0.002 | 0.091 ± 0.001 | 0.090 | 0.090 | 0.090 | 0.090 | 0.090 |
| GBM, residual | 0.089 ± 0.002 | 0.081 ± 0.002 | 0.077 | 0.072 | 0.067 | 0.066 | 0.065 |
| CNN, residual | - | 0.108 ± 0.003 | 0.112 ± 0.002 | 0.094 ± 0.004 | 0.069 ± 0.001 | 0.067 ± 0.002 | 0.070 ± 0.007 |
| GBM, residual + $\lambda^2$ | 0.018 ± 0.001 | 0.0069 | 0.0019 | 0.0012 | 0.0010 | 0.0010 | 0.0009 |
| *centroid estimator* | 0.127 | 0.127 | 0.127 | 0.127 | 0.127 | 0.127 | 0.127 |

Entries without ± have a standard deviation below one unit in the last digit shown.

- **Sample efficiency.** With 100 training diagrams the residual GBM (0.089%) is 25 times more accurate than any plain model trained on 100,000 (at least 2.28%, the CNN). Most of this advantage is the base predictor itself, which needs no data. The learnable part is the further decrease from 0.127% to 0.089% at $n=100$ and to 0.065% at $n=10^5$. At large $n$ the residual CNN matches the residual GBM (0.067-0.070%). It needs $n\approx10^4$ to get there, and for $n\le1{,}000$ it is only slightly better than its base (0.108-0.112%).
- **Saturation.** The plain feature models stop improving after about $10^4$ samples, at the level allowed by their features. More data does not help, because the missing information (the shape functional $M$) is not in the inputs. The plain CNN levels off near 2.2% after about $3\times10^3$ samples (Section 6.5 discusses what it does and does not represent).
- **Feature versus residual.** Adding $\log\rho_c$ as a feature still needs about $10^4$ samples to get below 1%, whereas the residual form is below 0.1% from $n=100$.

### 6.4 Out-of-distribution generalisation

**Table 4** [C]. Train on one distribution, test on another: mean $|\epsilon|$ in %, mean over seeds. The standard deviations are below 10% of the mean except where shown. ">100" means some predictions are negative or near zero (Lasso PR).

| model | box → random box | box → random disc | random box → box | random box → random disc | random box $A\le100$ → $A\ge300$ |
|---|---|---|---|---|---|
| training set | all 15,359, $A\le25$ | same | 30,000 | 30,000 | 3,621 |
| Lasso PR (deg 2) | >100 | >100 | >100 | 3.44 | 11.6 |
| Lasso LR | 6.90 | 5.60 | 10.9 | 3.15 | 4.26 |
| GBM | 1839 | 1270 | 39.6 ± 3.6 | 3.31 | 387 |
| RF | 1793 | 1240 | 14.8 ± 1.3 | 3.27 | 386 |
| CNN, plain | 774 ± 380 | 557 ± 260 | 33.5 ± 18 | 2.23 | 21.6 ± 8.8 |
| Lasso LR + $\log\rho_c$ | 2.48 | 2.18 | 3.34 | 0.50 | 0.149 |
| GBM + $\log\rho_c$ | 1777 | 1237 | 36.2 ± 2.9 | 0.74 | 399 |
| ridge, residual | 0.139 | 0.126 | 0.080 | 0.084 | 0.251 |
| GBM, residual | **0.080** | **0.069** | **0.072** | **0.057** | **0.084** |
| CNN, residual | 0.246 | 0.253 | 0.128 ± 0.035 | 0.065 | 0.157 ± 0.061 |
| GBM, residual + $\lambda^2$ | 0.0011 | 0.0009 | 0.0010 | 0.0008 | 0.0029 |
| *centroid estimator* | 0.127 | 0.112 | 0.114 | 0.112 | 0.120 |

The "box" training set has $A\le25$, while the random-box test set reaches $A=846$. The last column holds out every training diagram with $A>100$ (3,621 remain in the pool) and tests on the 15,493 test diagrams with $A\ge300$.

- **Size extrapolation breaks the plain models.** Trees cannot extrapolate in $\log A$ and are off by factors of about 5 to 19. Lasso LR extrapolates its power law but degrades to 4-11%, and the polynomial Lasso produces negative predictions. The plain CNN fails in the same way (22-774%), with large variation between seeds.
- **The bounded residual GBM generalises in every setting**, at 0.057-0.084%, always below the centroid estimator. Its output is bounded because trees saturate, and the scale is carried exactly by $\hat y_c$.
- **Ridge and CNN residual models can be worse than the base under a size shift**: ridge 0.139% and 0.251%, CNN 0.246% and 0.157%, against 0.127% and 0.120% for the base. Their correction depends on $\log A$ without bound. Even then they stay within a factor of about 2 of the base, whereas the plain models fail by factors of 5-19. A geometric base therefore guarantees robustness only when the learned correction is bounded or saturating. We regard this as a practical recommendation, not a theorem.
- **The shape shift alone** (random box → random disc, similar areas) costs the plain models little (2.2-3.4%), whereas the scale shift is catastrophic. This matches the factorisation $y=A\rho$: $\rho$ lives in a compact range (Theorem 3.3), $A$ does not.

### 6.5 What does the CNN represent? Linear probes

We fit ridge probes (`RidgeCV`, 15 penalties in $[10^{-3},10^4]$) on frozen activations of the plain and residual CNNs trained with $n=10^5$ (seed 0). As a control we use the same architecture at random initialisation (seed 0). Spatial activations are average-pooled to 4×4 per channel, which is a linear map, so every probe is linear in the activations. Probes are trained on 7,000 test-set diagrams and scored by $R^2$ on 3,000 others. The input layer, pooled in the same way, is a second control: it already contains the area linearly, since $\sum$ pixels $=A+E/2+1$ by Pick's theorem.

**Table 5** [C]. Probe $R^2$ by layer (input / conv1 / conv2 / conv3 / fc64).

| target | input | plain CNN: conv1 / conv2 / conv3 / fc | residual CNN: fc | random init: conv1 / conv2 / conv3 / fc |
|---|---|---|---|---|
| $A$ | 0.999 | 1.000 / 0.999 / 0.999 / 0.998 | 0.882 | 0.999 / 0.998 / 0.988 / 0.964 |
| $\log A$ | 0.939 | 0.954 / 0.981 / 0.977 / 0.997 | 0.909 | 0.954 / 0.963 / 0.956 / 0.895 |
| $\log P_c$, polar area at centroid | 0.926 | 0.943 / 0.976 / 0.973 / 0.996 | 0.891 | 0.934 / 0.954 / 0.947 / 0.881 |
| $A\,P_c$ (centroid Mahler volume) | 0.760 | 0.770 / 0.783 / 0.767 / 0.788 | 0.754 | 0.635 / 0.704 / 0.637 / 0.497 |
| $\rho=y/A=27/(2M)$ | 0.741 | 0.749 / 0.761 / 0.739 / 0.769 | 0.739 | 0.605 / 0.685 / 0.620 / 0.498 |
| Santaló point $s^*_x$ | 0.891 | 0.959 / 0.980 / 0.978 / 0.956 | 0.537 | 0.958 / 0.972 / 0.939 / 0.595 |
| Santaló point $s^*_y$ | 0.881 | 0.939 / 0.969 / 0.963 / 0.932 | 0.644 | 0.946 / 0.960 / 0.922 / 0.712 |
| Santaló offset $s^*_x-c_x$ | 0.472 | 0.589 / 0.581 / 0.580 / 0.431 | 0.339 | 0.437 / 0.469 / 0.316 / 0.179 |

- **Area and position are already linear in the input.** $A$ has $R^2=0.999$ at the input layer, and the Santaló coordinates reach 0.88-0.89 there and 0.92-0.97 in the conv layers of the *random* network. Decoding them is therefore not evidence of learning. This is why the input and random-network controls are needed.
- **Training concentrates the scale.** In the last hidden layer of the plain CNN, $\log A$ and $\log P_c$ are decoded with $R^2=0.997$ and $0.996$, against $0.895$ and $0.881$ at random initialisation. So the deep branch represents the extensive factor of $y=A\rho$ explicitly, even though $\log A$ also reaches the linear readout through the wide part.
- **The shape factor is not sharpened.** $\rho=27/(2M)$ and the centroid Mahler volume $A P_c$ are decoded with $R^2\approx0.74$-$0.79$ in every trained layer, which is about the level of the pooled input (0.74-0.76). Random features lose this information with depth (0.50 at fc). So training preserves the shape information but does not build a linear representation of $M$ sharper than what the input already holds. This is consistent with the 2.2% plateau of the plain CNN.
- **The Santaló offset** $s^*-c$, which is exactly what the residual has to correct, rises from 0.47 (input) to 0.58-0.59 in the trained conv layers, against at most 0.47 in the random ones. This is a modest but genuine gain, and it fades in the fc layer (0.43; 0.34 for the residual CNN).
- Caveats: the probes are linear, the 4×4 pooling limits spatial resolution, and only one seed was probed. Nonlinear probes or a different architecture could decode more.

### 6.6 Summary of the experiments

- Retrained plain learners, from Lasso to a CNN, saturate at the information level of their inputs (2-3% on our data). The small CNN, which sees the diagram itself, reaches 2.2%. Probes show that it learns the scale $\log A$, not a sharp representation of the Mahler shape factor.
- Building the Mahler/centroid geometry into the *output* (residual learning) gives 0.065% error with $10^5$ samples and 0.089% with 100. It also generalises across size and shape shifts where plain models fail by orders of magnitude.
- Using the same geometric quantity only as an *input* feature helps much less and does not cure the extrapolation failure of trees.
- No learned model beats the data-free one-Newton-step estimator. For this target, the right use of learning is to refine a geometric base, not to replace it.

---

## 7. Toric Calabi-Yau 4-folds

For a toric CY 4-fold with lattice polytope $P\subset\mathbb R^3$ (Sasaki-Einstein 7-manifolds, normalised by $\mathrm{vol}(S^7)$), Section 2 gives [K/T]

$$V(b)=\frac{3}{128}\,\mathrm{vol}\big((P-b'/4)^\circ\big)\ (b_4=4),\qquad \frac1{V_{\min}}=\frac{128\,\mathrm{vol}(P)}{3\,M(P)} .$$

**Theorem 7.1.**
(a) [T] $\;24\,\mathrm{vol}(P)/\pi^2<1/V_{\min}$. This follows from Blaschke-Santaló, $M\le(4\pi/3)^2$, which is strict for polytopes.
(b) [T] $\;1/V_{\min}\le80\,\mathrm{vol}(P)$. For $s\in P$ we have $P-s\subset P-P$, so $(P-s)^\circ\supset(P-P)^\circ$ and $M(P)\ge\mathrm{vol}(P)\mathrm{vol}((P-P)^\circ)$. Rogers-Shephard [RS57] gives $\mathrm{vol}(P-P)\le\binom63\mathrm{vol}(P)$, and the symmetric 3D Mahler inequality of Iriyeh-Shibata [IS20] gives $M(P-P)\ge32/3$. Hence $M(P)\ge8/15$.
(c) [T] If $P$ is centrally symmetric about a lattice point, then $1/V_{\min}\le4\,\mathrm{vol}(P)$ [IS20]. Equality holds for Hanner polytopes, in 3D the cube and the octahedron. The canonical cone over $(\mathbb P^1)^3$ (octahedron, $V_{\min}=3/16$, i.e. $Q^{1,1,1}/\mathbb Z_2$) attains it.
(d) [Cond] If the 3D non-symmetric Mahler conjecture $M(P)\ge64/9$ holds, then $1/V_{\min}\le6\,\mathrm{vol}(P)=\mathrm{Vol}_{\rm norm}(P)$, with equality iff $P$ is a simplex ($\mathbb C^4/\Gamma$). A proof of this conjecture has been announced in a 2026 preprint [CLXX26]. We treat (d) as conditional pending its verification. Since $\chi(\tilde X)\le6\,\mathrm{vol}(P)$, with equality iff a unimodular triangulation exists, (d) implies the HSY bound $V_{\min}\ge1/\chi$ [HSY18] only when $P$ admits a unimodular triangulation.

[C] Checks:
- For seven examples ($\mathbb C^4$, $K_{\mathbb P^3}$, $K_{(\mathbb P^1)^3}$, $K_{\mathbb P^2\times\mathbb P^1}$, $K_{dP_3\times\mathbb P^1}$, the unit cube, $\mathbb C\times$conifold), the polar-volume formula agrees with the localisation formula (exact rational $b$, Delaunay triangulation with orbifold weights) to $10^{-9}$.
- The Kähler-Einstein values $V_{\min}=c_1^3/256$ ($1/4,\ 3/16,\ 27/128,\ 9/64$) are reproduced.
- (a)-(c) hold, and the cube and octahedron saturate (c).

---

## 8. The $F_0$ coamoeba: symmetries and the order parameter

Seong's unsupervised analysis [Se23, Se25] of the coamoebae of $P=x+x^{-1}+c_1(y+y^{-1})+c_2$, with $c_{ab}\in\{0,\pm3,\pm6,\pm9\}$ and $c_a\ne0$ (2304 labels), found three clusters. Phase 1 (toric phase I) has $c_{11}=0$, and phases 2a/2b (toric phase II) have $c_{11}<0$ and $c_{11}>0$; the t-SNE cluster sizes are 297/1004/1003.

**Proposition 8.1** [T] (symmetry group). Write $\tau_\theta$ for a torus isometry. The relations
- $P(x,-y;c_1,c_2)=P(x,y;-c_1,c_2)$,
- $P(-x,-y;c_1,c_2)=-P(x,y;c_1,-c_2)$,
- $\overline{P(x,y;c_1,c_2)}=P(\bar x,\bar y;\bar c_1,\bar c_2)$

generate a group $G\cong\mathbb Z_2^3$ acting on labels by $(c_{11},c_{12})\mapsto-(c_{11},c_{12})$, $(c_{21},c_{22})\mapsto-(c_{21},c_{22})$, and $(c_{12},c_{22})\mapsto-(c_{12},c_{22})$. The corresponding coamoeba maps are the isometries $\theta_y\mapsto\theta_y+\pi$, $(\theta_x,\theta_y)\mapsto(\theta_x+\pi,\theta_y+\pi)$ and $(\theta_x,\theta_y)\mapsto-(\theta_x,\theta_y)$. Since the brane tiling (the coamoeba skeleton) is defined up to torus isometry, the toric phase is a $G$-invariant function of the label. In particular
$$\mathrm{phase}(c_{11},c_{12},c_{21},c_{22})=\mathrm{phase}(-c_{11},c_{12},c_{21},-c_{22})=\mathrm{phase}(-c_{11},c_{12},-c_{21},c_{22}).$$
The first map realises phase 2a $\leftrightarrow$ 2b by the reflection $(\theta_x,\theta_y)\mapsto(-\theta_x,\pi-\theta_y)$. This explains why 2a and 2b are equivalent realisations of toric phase II.

*Proof.* Direct substitution. $\square$

Corollary [T]: under the empirical rule (4.8) of [Se26], an exact phase partition of the grid must have sizes 288/1008/1008, because $(c_{11},c_{22})\mapsto(-c_{11},-c_{22})$ maps $\{c_{11}<0\}$ bijectively onto $\{c_{11}>0\}$. Relative to rule (4.8), the t-SNE sizes 297/1004/1003 therefore assign at least 9 labels differently. Moreover, any exact partition that separates the two mirror realisations must have $|2a|=|2b|$, which the t-SNE sizes do not satisfy. [C] Sampled coamoebae of $G$-related labels coincide cell by cell up to one-pixel boundary noise.

**Proposition 8.2** [T] (asymptotic line arrangement). Let $\varphi=\arg c_1$, $u=\theta_y-\theta_x$ and $v=\theta_x+\theta_y$. The closure of the coamoeba contains the phase-limit set [NS13], i.e. the coamoebae of the four edge binomials $x+c_1y$, $c_1y+x^{-1}$, $x^{-1}+c_1y^{-1}$, $c_1y^{-1}+x$. These are the four closed geodesics
$$u\equiv\pm(\pi+\varphi),\qquad v\equiv\pm(\pi-\varphi)\pmod{2\pi},$$
independent of $c_2$. Each parallel pair cuts the torus into two strips of widths $\pi\pm2\arcsin(c_{11}/|c_1|)$ (measured in $u$, resp. $v$). The two widths are equal iff $c_{11}=0$, the sign of $c_{11}$ decides which strip is wider, and the symmetry $c_{11}\mapsto-c_{11}$ of Proposition 8.1 exchanges them.

*Proof.* Solve each binomial for arguments. The edges of the $F_0$ diagram contain no interior lattice points, so the truncations are binomials. For example, $x+c_1y=0$ gives $\theta_y-\theta_x\equiv-(\pi+\varphi)$. Writing $\varphi=\pm\pi/2\mp\delta$ with $\sin\delta=c_{11}/|c_1|$ gives the widths. $\square$

So $c_{11}=\mathrm{Re}\,c_1$ measures the departure of the asymptotic (tentacle) arrangement from the square checkerboard. This gives a geometric reading of the order parameter found by PCA, t-SNE and logistic regression in [Se23, Se25]. [C] 33-41% of sampled curve points with $|\log|x||$ or $|\log|y||$ up to 12 lie within $10^{-3}$ of these lines.

Rendered coamoebae along the phase paths $(t,-9,-3,-3)$ and $(t,6,3,-3)$, $t\in\{0,\pm0.3,\pm1,\pm3,\pm9\}$ (supplement, `fig_phase_paths.png`), show the following. At $t=0$ the dark diamonds meet at isolated points. For $t\ne0$, even $|t|=0.3$, these contacts open into bridges in one of two directions fixed by the sign of $t$. We take this as evidence [C, visual] for the following conjecture. *Toric phase I occurs only on the wall $c_{11}=0$ (codimension one), as the degenerate tiling at the Seiberg-duality transition between the two mirror realisations 2a, 2b of phase II.* We have not extracted skeleton graphs algorithmically, and we do not claim a proof. In particular, for $|c_2|\gg|c_1|$ the tropical limit could in principle change the picture outside Seong's parameter range.

---

## 9. Discussion and limitations

**What is new and what is not.**
- The identity $1/V_{\min}=27A/(2M)$ is not new in substance. It is a rewriting of MSY volume minimisation, and the Santaló/Mahler connection for normalised volumes is in [MS24].
- New here: the explicit 3-fold consequences (Theorems 3.1 and 3.3, including the sharp $V$-dependent constants, the lattice equality cases, and the explicit statement of the HSY bound for 3-folds); the quantitative explanation of the Lasso formulas (Ehrhart collinearity, shape factorisation, $V$-exponent); the feature-only ceiling; the zero-parameter centroid estimator and its benchmark against the published learned predictors; the retrained baselines, the geometry-informed (residual) learners with their learning curves and out-of-distribution tests, and the CNN probes of Section 6; the CY4 bounds (a)-(c) and the conditional (d); and the $F_0$ symmetry and asymptotic analysis.

**Implications for ML on CY geometry.** The volume problem has a closed-form structure: an extensive factor ($A$) times an affine-invariant shape functional ($M$) with known sharp range. A learned model that ignores this structure is limited to about 2% error by its features. A model fed the right geometric quantity, or built with the right inductive bias (affine invariance, dilation covariance), becomes essentially exact. Section 6 tests this directly. The robust way to use the geometry was to put it in the output, learning a bounded correction to a geometric base predictor, rather than to add it as one more input. We suggest that ML benchmarks for CY volumes, central charges or free energies include the centroid estimator as a baseline and report OOD tests across diagram size. We also suggest that interpretable-ML pipelines test learned formulas against such exact structures.

**Limitations.**
- The datasets reproduce the construction of [KS17, CS24] but not their exact samples.
- Our CNN is a small stand-in (5.8k parameters, fixed budget of 2,000 steps), not a re-implementation of [KS17], whose 0.9% figure is quoted, not reproduced. Larger networks or longer training could change the CNN rows of Section 6, though not the information ceiling of the feature models.
- The learning experiments cover one target ($1/V_{\min}$ of toric CY 3-folds), two diagram generators and a few seeds. The robustness of bounded residual learners under shift is an empirical observation, not a theorem.
- The CY4 bound (d) is conditional.
- Section 8 gives exact symmetries and asymptotics but only numerical-visual evidence on the location of phase I.

---

## References

- [AFZ19] M. Alexander, M. Fradelizi, A. Zvavitch, Polytopes of maximal volume product, Discrete Comput. Geom. 62 (2019) 583-600, arXiv:1708.07914.
- [Bl17] W. Blaschke, Über affine Geometrie VII: Neue Extremeigenschaften von Ellipse und Ellipsoid, Ber. Verh. Sächs. Akad. Wiss. Leipzig 69 (1917) 306-318.
- [CLXX26] S. Chen, Y. Li, D. Xi, Z.-F. Xu, The Mahler conjecture in three dimensions, arXiv:2605.09334 (2026).
- [CS24] E. Choi, R.-K. Seong, Machine learning regularization for the minimum volume formula of toric Calabi-Yau 3-folds, Phys. Rev. D 109 (2024) 046015, arXiv:2310.19276.
- [FHKV08] B. Feng, Y.-H. He, K. D. Kennaway, C. Vafa, Dimer models from mirror symmetry and quivering amoebae, Adv. Theor. Math. Phys. 12 (2008) 489-545, hep-th/0511287.
- [GMSW04] J. P. Gauntlett, D. Martelli, J. Sparks, D. Waldram, Sasaki-Einstein metrics on $S^2\times S^3$, Adv. Theor. Math. Phys. 8 (2004) 711-734, hep-th/0403002.
- [GMSY07] J. P. Gauntlett, D. Martelli, J. Sparks, S.-T. Yau, Obstructions to the existence of Sasaki-Einstein metrics, Commun. Math. Phys. 273 (2007) 803-827, hep-th/0607080.
- [HSY18] Y.-H. He, R.-K. Seong, S.-T. Yau, Calabi-Yau volumes and reflexive polytopes, Commun. Math. Phys. 361 (2018) 155-204, arXiv:1704.03462.
- [IS20] H. Iriyeh, M. Shibata, Symmetric Mahler's conjecture for the volume product in the 3-dimensional case, Duke Math. J. 169 (2020) 1077-1134, arXiv:1706.01749.
- [KS17] D. Krefl, R.-K. Seong, Machine learning of Calabi-Yau volumes, Phys. Rev. D 96 (2017) 066014, arXiv:1706.03346.
- [LLX20] C. Li, Y. Liu, C. Xu, A guided tour to normalized volume, in: Geometric Analysis, Progr. Math. 333, Birkhäuser (2020) 167-219, arXiv:1806.07112.
- [Ma38] K. Mahler, Ein Minimalproblem für konvexe Polygone, Mathematica (Zutphen) B 7 (1938) 118-127.
- [Me91] M. Meyer, Convex bodies with minimal volume product in $\mathbb R^2$, Monatsh. Math. 112 (1991) 297-301.
- [MR11] M. Meyer, S. Reisner, On the volume product of polygons, Abh. Math. Semin. Univ. Hambg. 81 (2011) 93-100.
- [MS24] J. Moraga, H. Süß, Bounding toric singularities with normalized volume, Bull. Lond. Math. Soc. (2024), doi:10.1112/blms.13052, arXiv:2111.01738.
- [MSY06] D. Martelli, J. Sparks, S.-T. Yau, The geometric dual of a-maximisation for toric Sasaki-Einstein manifolds, Commun. Math. Phys. 268 (2006) 39-65, hep-th/0503183.
- [MSY08] D. Martelli, J. Sparks, S.-T. Yau, Sasaki-Einstein manifolds and volume minimisation, Commun. Math. Phys. 280 (2008) 611-673, hep-th/0603021.
- [NS13] M. Nisse, F. Sottile, The phase limit set of a variety, Algebra Number Theory 7 (2013) 339-352, arXiv:1106.0096.
- [Pe85] C. M. Petty, Affine isoperimetric problems, Ann. New York Acad. Sci. 440 (1985) 113-127.
- [RS57] C. A. Rogers, G. C. Shephard, The difference body of a convex body, Arch. Math. 8 (1957) 220-233.
- [Sa49] L. A. Santaló, Un invariante afín para los cuerpos convexos del espacio de n dimensiones, Portugal. Math. 8 (1949) 155-161.
- [Se23] R.-K. Seong, Unsupervised machine learning techniques for exploring tropical coamoeba, brane tilings and Seiberg duality, Phys. Rev. D 108 (2023) 106009, arXiv:2309.05702.
- [Se25] R.-K. Seong, Generative AI for brane configurations and coamoeba, Phys. Rev. D 111 (2025) 086013, arXiv:2411.16033.
- [Se26] R.-K. Seong, Machine learning and toric Calabi-Yau 3-folds: volumes, coamoeba and brane tilings, arXiv:2612.07886 (2026).
- Additional background: K. A. Intriligator, B. Wecht, Nucl. Phys. B 667 (2003) 183 (a-maximisation); A. Butti, A. Zaffaroni, JHEP 11 (2005) 019 (Z-minimisation, $dP_n$ values); R. Tibshirani, J. Roy. Statist. Soc. B 58 (1996) 267 (Lasso); E. Ehrhart, C. R. Acad. Sci. Paris 254 (1962) 616; I. G. Macdonald, J. London Math. Soc. 4 (1971) 181 (reciprocity).

## Data and code availability

The supplement contains:
- `verify.py`, which reruns all 37 checks in about 30 s;
- `verify_output.txt`;
- the full 5×5-box dataset (15,359 classes, vertices and $V_{\min}$);
- 2,000-diagram samples of the other three datasets;
- full-dataset analysis logs;
- the generation scripts;
- the coamoeba figure;
- the learning-experiment scripts (`mlgeo.py`, `ml_prep.py`, `ml_run_tab.py`, `ml_cnn.py`, `ml_run_cnn.py`, `ml_summarize.py`), the per-seed raw results with their aggregates (`ml_summary.json`, `ml_tables.txt`), and `fig_learning_curves.png`. The CNN experiments need PyTorch and take about 80 min on one CPU thread. The feature-model experiments take a few minutes.
