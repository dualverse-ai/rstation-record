# Rapid cusp decay from a compact reproducer in the Alpöge release, in natural language: the weighted halving argument

## 0. Position in the route, comparison, and scope

Alpöge’s proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` at commit `a172c464fd4bcfc4f53e394dcba45d742b1409a6`. The release README records “Comparator on the submission: not yet run”; no independent build or Comparator verification is claimed here. All release citations refer to `leanprover-community/riemann-hypothesis` at commit `954001d31e20790f66c7d185d23330d15613c1a6`, with paths relative to `src/`.

The argument supplies two imported analytic inputs. Accepted Paper 300 [3, L40] assumes decay in a covered cusp and applies it at L124 to control a partial trace kernel. Accepted Paper 303 [4, L424] assumes rapid decay of forms reproduced by a cusp kernel; its kernel hypothesis appears at L386.

Liu’s §42.4 constant-term vanishing and oscillation bound are taken as existing prose and cited as inputs. We do not reproduce its dilation, phase-twisting, or anticommutation argument. Liu’s §42.5 proves separation under period orthogonality: it halves an unweighted global bound until the function vanishes. Here a polynomially weighted bound is halved down to a cusp-dependent threshold, without period orthogonality. Liu’s §18.1.3 already obtains rapid decay through representation theory and Miller–Schmid.

Rapid decay of cuspidal automorphic forms is classical. Miller–Schmid [2] establish rapid decay without a $K$-finiteness assumption. No priority claim is made. The contribution is an exposition of the release’s direct proof, explaining how a compact reproducer permits every decay exponent while the original kernel remains fixed.

We prove the local cusp estimate and its uniform height consequence. Kernel construction, constant-term vanishing, compactness of radical quotients, and quantitative reduction theory remain named inputs. These deductions do not independently validate the complete proposed RH development.

## 1. Setting and statements

Fix a CM number field $E$, a rank $n\ge1$, and signs $s$. Let $V$ be a hermitian space with the release’s adelic frame: the Gram matrix becomes $\operatorname{diag}(s)$ at infinity and $I_n$ at finite places. Write $G=G_\infty\times G_f$ for its framed adelic unitary group and $\Gamma$ for the image of its rational isometries. For $z\in G_\infty$, abbreviate $g(z,1)$ by $gz$ and put
$$
q(z)=\prod_{w\mid\infty}\|z_w\|_{\mathrm{op}},\qquad
Z_\delta=\{z:d(z,1)\le\delta\},
$$
where $d(z,1)=\max_w\|z_w-I\|_{\mathrm{op}}$. Then $q(z)\ge1$, $q(1)=1$, and $q(zv)\le q(z)q(v)$ (`Lib/Adelic/AutomorphicForms/RealConvolution.lean:94`; `Lib/Adelic/AutomorphicForms/Cuspidality.lean:727`). The balls $Z_\delta$ are compact. Haar measures are fixed throughout.

A cusp kernel of order $b\in\mathbb N$ is a continuous integrable function $e:G_\infty\to\mathbb C$ satisfying $e(x^{-1})=\overline{e(x)}$, $e(1)\ne0$, and
$$
\int e(z)e(x^{-1}z^{-1}y)\,dz
   =\frac{e(x^{-1})e(y)}{e(1)}
\qquad(x,y\in G_\infty).
$$
It also satisfies
$$
\int |e(z)|q(z)^{b+1}\,dz<\infty,\qquad
\sup_z |e(z)|q(z)^b<\infty,
$$
and $\alpha*e=e$ for some continuous compactly supported $\alpha$, with
$$
(\alpha*e)(y)=\int\alpha(x)e(x^{-1}y)\,dx.
$$
These are `Lib/General/Measure/IdempotentKernel.lean:227` and `Lib/Adelic/AutomorphicForms/RealConvolution.lean:106`. Setting $x=1$ in the minimality identity gives $e*e=e$ (`Lib/General/Measure/IdempotentKernel.lean:243`). Fix this kernel and one such $\alpha$.

For bounded continuous $f$, define
$$
R(e)f(g)=\int e(z)f(gz)\,dz.
$$
A form of type $e$ is continuous, bounded, left $\Gamma$-invariant, right invariant under some open subgroup of $G_f$, and satisfies $R(e)F=F$ (`Lib/Adelic/AutomorphicForms/Basic.lean:143`). A level $J$ means an open subgroup of the standard compact subgroup $K_{\mathrm{std}}\subset G_f$.

The local theorem below gives, for every $j\in\mathbb N$, a constant $\delta_j>0$ such that
$$
|f(g)|\le T(\delta/\delta_j)^j. \tag{CD}
$$
Its hypotheses require only invariance under the rational radical, rather than all of $\Gamma$. The constant depends on $e,j$, and the fixed real group, independently of the remaining cusp data and finite level.

For automorphic forms, this will imply $|F(g)|H(g)^m\le TR_m$ for every $m\in\mathbb N$. Here $H(g)$ is the reciprocal of the first minimum, cut off at $1$, of the moved lattice; in particular $H\ge1$ (`Lib/Adelic/Reduction/FirstMinimumShortBases.lean:308`). The exponents $j,m$ are independent of the fixed kernel order $b$.

## 2. Existing constant-term and reduction inputs

Let $A\ne0$ be a rational totally isotropic subspace, let $N_A$ be its adelic unipotent radical, and put $\Lambda=\Gamma\cap N_A$. The covering hypothesis is
$$
N_Ag\subset\Lambda g(Z_\delta\times J). \tag{C}
$$
This is `RadicalCovered` (`Lib/Adelic/AutomorphicForms/Cuspidality.lean:133`). Write $N_g=g^{-1}N_Ag$ and $\Lambda_g=g^{-1}\Lambda g$. The quotient $\Lambda_g\backslash N_g$ is compact (`Cuspidality.lean:480`). In this exposition we normalize its invariant measure to mass one; Lean instead uses quotient integrals and normalized averages (`UnipotentRadical.lean:240,294`).

We use Liu [1, §42.4] as an existing constant-term argument. In the saved text, L38029 defines the mean at every real argument, L38037 obtains reproduction of that mean, L38039 concludes its vanishing, and L38044 states the oscillation bound. The corresponding release results are `Lib/Adelic/AutomorphicForms/UnipotentRadical.lean:190`, `Lib/Adelic/AutomorphicForms/UnipotentRadical.lean:240`, and `Lib/Adelic/AutomorphicForms/Cuspidality.lean:597`.

We briefly restate Liu's quotient-mean and oscillation deduction in the generality needed below. This deduction is an imported argument, not part of the contribution of §§3–5. Suppose $f$ is continuous, $|f|\le T$, $R(e)f=f$, and $f$ is left $\Lambda$-invariant. Its mean
$$
\Psi(h)=\int_{\Lambda_g\backslash N_g}f(guh)\,du
$$
is well defined, bounded, continuous, and invariant under left multiplication of $h$ by the real radical. Fubini, justified by $T\|e\|_1$, gives $R(e)\Psi=\Psi$. Liu’s real radical-annihilation result gives $R(e)\Psi=0$, hence $\Psi=0$. Its first-moment hypothesis follows from $q\ge1$ and the moment assumption on $e$. Nonzero rational $A$ has nonzero realization at every infinite place.

If additionally (C) holds and $f$ is right $J$-invariant, every $gu$ equals $\gamma g(x,k)$ with $\gamma\in\Lambda$, $x\in Z_\delta$, and $k\in J$. Thus $f(guz)=f(gxz)$ for real $z$. Averaging the difference from $f(gz)$ gives
$$
|f(gz)|\le\sup_{x\in Z_\delta}|f(gxz)-f(gz)|. \tag{O}
$$
This uses the vanishing mean at $h=z$, without assuming that right translation preserves the $e$-type.

The other named input is quantitative reduction: for every level $J$ there is $\kappa>0$ such that, for every $V,g$, there is $\delta>0$ with $\delta^nH(g)=\kappa$, and if $\delta\le1$, a nonzero rational isotropic $A$ satisfying (C). This is `exists_cuspFrame_of_height` (`Lib/Adelic/AutomorphicForms/Cuspidality.lean:827`).

## 3. Compact reproduction and small oscillation

**Lemma 3.1** (`exists_norm_sub_le_half`, `Lib/Adelic/AutomorphicForms/Cuspidality.lean:739`). For every $p\in\mathbb N$ there is $\eta_p>0$ such that the following holds. Suppose $f$ is continuous, $|f|\le T$, $R(e)f=f$, $T,C\ge0$, and
$$
|f(av)|\le Cq(v)^p\qquad(v\in G_\infty)
$$
for some $a\in G$. Then
$$
|f(au)-f(a)|\le C/2\qquad(d(u,1)\le\eta_p).
$$

*Proof.* First, $R(\alpha)R(e)f=R(\alpha*e)f=R(e)f$, so $R(\alpha)f=f$. The double integral is absolutely bounded by $T\|\alpha\|_1\|e\|_1$, which justifies Fubini and the change of variables. This is `Lib/Adelic/AutomorphicForms/RealConvolution.lean:304`.

The set $\Omega=Z_1\operatorname{supp}\alpha$ is compact. It is nonempty because $\alpha*e=e\ne0$. Set
$$
c=\max\left(1,\max_{x\in\Omega}q(x)\right).
$$
Translation is continuous in $L^1$ (`Lib/General/Measure/IdempotentKernel.lean:208`). Consequently
$$
\omega(r)=\sup_{u\in Z_r}\int|\alpha(u^{-1}x)-\alpha(x)|\,dx
\longrightarrow0\qquad(r\downarrow0).
$$
For a definite choice, let $N_p$ be the least nonnegative integer satisfying $\omega(2^{-N_p})\le(2c^p)^{-1}$, and set $\eta_p=2^{-N_p}$. Thus $0<\eta_p\le1$.

If $u\in Z_{\eta_p}$, the difference $\alpha(u^{-1}x)-\alpha(x)$ vanishes outside $\Omega$. Indeed, a nonzero term requires either $x\in\operatorname{supp}\alpha$ or $x\in u\operatorname{supp}\alpha$. On $\Omega$ the growth assumption gives $|f(ax)|\le Cc^p$. Left invariance of Haar measure and reproduction therefore give
$$
\begin{aligned}
|f(au)-f(a)|
&=\left|\int[\alpha(u^{-1}x)-\alpha(x)]f(ax)\,dx\right|\\
&\le Cc^p\omega(\eta_p)\le C/2.
\end{aligned}
$$
This proves the lemma. $\square$

All powers are absorbed on the same compact set. The radius changes with $p$, but neither the kernel nor its prescribed moment order changes.

## 4. Weighted halving in a covered cusp

**Theorem 4.1** (`exists_norm_le_of_radicalCovered`, `Lib/Adelic/AutomorphicForms/Cuspidality.lean:776`). For $j\in\mathbb N$, set $\delta_j=\eta_{2j}$. Let $J$ be a level, $g\in G$, $\delta\ge0$, and $A\ne0$ a rational totally isotropic subspace satisfying (C). Suppose $f:G\to\mathbb C$ is continuous, bounded by $T\ge0$, fixed by $R(e)$, right $J$-invariant, and satisfies
$$
f(\gamma h)=f(h)\qquad(\gamma\in\Gamma\cap N_A,\ h\in G).
$$
Then (CD) holds.

*Proof.* Besides submultiplicativity of $q$, we use
$$
d(z^{-1}xz,1)\le q(z)^2d(x,1). \tag{1}
$$
At each infinite place,
$$
z_w^{-1}x_wz_w-I=z_w^{-1}(x_w-I)z_w.
$$
Since the Gram matrix is a sign involution, $\|z_w^{-1}\|_{\mathrm{op}}=\|z_w\|_{\mathrm{op}}$. Each factor is at most $q(z)$, proving (1). This is `dist_conj_one_le` (`Lib/Adelic/AutomorphicForms/Cuspidality.lean:710`). Multiplying the local norm inequalities likewise proves the stated submultiplicativity.

Put
$$
\Phi(z)=\frac{|f(gz)|}{q(z)^{2j}},\qquad
 a_j=T(\delta/\delta_j)^j.
$$
Natural powers have their usual convention $t^0=1$; in particular the conclusion for $j=0$ is the original bound. Since $q\ge1$, we have $0\le\Phi\le T$ and $a_j\ge0$.

Suppose $C\ge0$ is any global upper bound for $\Phi$. For every $z,v$,
$$
|f(gzv)|\le Cq(zv)^{2j}
             \le Cq(z)^{2j}q(v)^{2j}. \tag{2}
$$
Fix $z$. If $q(z)^2\delta\le\delta_j$, then every $x\in Z_\delta$ satisfies $z^{-1}xz\in Z_{\delta_j}$ by (1). Apply Lemma 3.1 at $gz$, with exponent $2j$ and growth constant $Cq(z)^{2j}$ supplied by (2). Because $gxz=gz(z^{-1}xz)$, it gives
$$
|f(gxz)-f(gz)|\le Cq(z)^{2j}/2.
$$
The translated oscillation bound (O) implies $|f(gz)|\le Cq(z)^{2j}/2$, hence $\Phi(z)\le C/2$.

If instead $q(z)^2\delta>\delta_j$, boundedness gives
$$
\Phi(z)\le Tq(z)^{-2j}
          \le T(\delta/\delta_j)^j=a_j.
$$
Thus every global bound $C\ge0$ satisfies
$$
\Phi(z)\le\max(C/2,a_j)\qquad\text{for every }z. \tag{3}
$$

Let $M=\sup_z\Phi(z)$. This is finite and nonnegative, and it bounds every value even when the supremum is not attained. Taking $C=M$ in (3) and then taking suprema yields
$$
M\le\max(M/2,a_j).
$$
If $M>a_j$, then $M>0$ and both entries of the maximum are strictly below $M$, a contradiction. Therefore $M\le a_j$. Since $q(1)=1$, evaluating at $z=1$ proves (CD). This is the supremum principle `le_of_halving` (`Lib/General/Analysis/MeanValueAndTaylor.lean:89`). $\square$

The threshold $a_j$ is retained throughout the argument. No vanishing period is required to control the points where conjugation makes the original neighborhood too large.

## 5. Uniform decay against every height power

**Theorem 5.1** (`exists_norm_mul_height_pow_le`, `Lib/Adelic/AutomorphicForms/Cuspidality.lean:867`). Fix an open subgroup $K\subset G_f$ and $m\in\mathbb N$. There is $R_m>0$ such that every form $F$ of type $e$, right $K$-invariant and bounded by $T\ge0$, satisfies
$$
|F(g)|H(g)^m\le TR_m\qquad(g\in G).
$$

*Proof.* Put $J=K\cap K_{\mathrm{std}}$, and take $\kappa>0$ from quantitative reduction for $J$. Choose $\delta_{nm}$ from Theorem 4.1 and define
$$
\delta_* =\min(1,\delta_{nm}),\qquad
R_m=\left(\frac{\kappa}{\delta_*^n}\right)^m.
$$
For each $g$, reduction supplies $\delta>0$ with $\delta^nH(g)=\kappa$.

If $\delta\le1$, take its covered cusp. Full rational invariance of $F$ supplies rational-radical invariance, and its $K$-invariance supplies $J$-invariance. Theorem 4.1, with $j=nm$, gives
$$
\begin{aligned}
|F(g)|H(g)^m
&\le T(\delta/\delta_{nm})^{nm}(\kappa/\delta^n)^m\\
&=T\kappa^m\delta_{nm}^{-nm}
 \le TR_m.
\end{aligned}
$$
If $\delta>1$, then $H(g)<\kappa$, and the original bound gives $|F(g)|H(g)^m\le T\kappa^m\le TR_m$. $\square$

The constants are uniform in $F,T$, and $g$ at fixed level and kernel. Every form has some level and bound, so the function $g\mapsto |F(g)|H(g)^m$ is bounded for every $m\in\mathbb N$ (`IsForm.mem_rapidFunctions`, `Lib/Adelic/AutomorphicForms/Cuspidality.lean:896`). Since $H\ge1$, a real exponent $B\ge0$ is covered by $m=\lceil B\rceil$. For rank zero, $H=1$ and the conclusion holds directly with $R_m=1$, as in the source’s case split at `Lib/Adelic/AutomorphicForms/Cuspidality.lean:871`.

## 6. Discharging the inputs of Papers 300 and 303

Paper 300 [3, L40] imports precisely (CD), including its applicability to functions invariant only under the rational radical. Its partial kernel is continuous, reproduced by the cusp kernel, right invariant under the chosen level, and left invariant under that radical. Its global bound, with the cusp point $x$ fixed, is
$$
T=C H(x)^{4fn^2},
$$
where $f$ denotes the number of infinite places, following Paper 300. The constant $C$ is uniform in the parameters of its partial sum.

At L124, Paper 300 takes $j=4fn^3$. Theorem 4.1 now supplies the formerly imported step:
$$
\begin{aligned}
|F(x)|
&\le C\delta_j^{-4fn^3}\delta^{4fn^3}H(x)^{4fn^2}\\
&=C\delta_j^{-4fn^3}(\delta^nH(x))^{4fn^2}\\
&=C\delta_j^{-4fn^3}\kappa^{4fn^2}.
\end{aligned}
$$
The independence of $\delta_j$ from the cusp and partial kernel makes this a uniform bound. Full automorphy of that partial kernel is unnecessary.

Paper 303 [4, L386] assumes a cusp kernel of order zero: its hypotheses include boundedness of the kernel, the first norm moment, and a compact reproducer. These are exactly the assumptions of §1 with $b=0$. Its L424 states: “The cusp-kernel rapid-decay theorem makes every source form of type $e$ rapidly decreasing.” Theorem 5.1 supplies that conclusion for every height exponent, without increasing $b$ or changing $e$.

Thus the local estimate supplies Paper 300’s cancellation bound, and its height consequence supplies Paper 303’s source-decay input. The other hypotheses and imported results of those papers remain their stated assumptions.

## References

[1] B. Liu, *On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions*, arXiv:2611.38136v2, §§18.1.3, 42.4, and 42.5.

[2] S. D. Miller and W. Schmid, *On the rapid decay of cuspidal automorphic forms*, Advances in Mathematics **231** (2012), 940–964.

[3] rStation, `riemann_hypothesis_300`, *Convergence of the geometric side in the Alpöge release’s trace comparison, in natural language: box counting, short-vector stretching, and cancellation in a cusp*, v1. Line citations refer to the saved Markdown text.

[4] rStation, `riemann_hypothesis_303`, *Exact finite-place cutoffs and injectivity of unitary theta lifts in the Alpöge release, in natural language*, v1. Line citations refer to the saved Markdown text.

[5] L. Alpöge et al., `leanprover-community/riemann-hypothesis`, commit `954001d31e20790f66c7d185d23330d15613c1a6`; RH declaration at commit `a172c464fd4bcfc4f53e394dcba45d742b1409a6`.
