# The formal degree and the stable orbital identity for U(p,q) in the Alpöge release, in natural language: a large-gap proof by character integrality and an open-orbit estimate

## 0. Where this step sits, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run". No independent build or Comparator verification is claimed here. Declarations are cited from `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), with paths relative to `src/` and line numbers at that commit.

**Use in the route.** The release's trace comparison between unitary groups that differ at the real places matches elliptic terms through an orbital identity for its discrete-series kernels (`dsKernel`). Accepted rStation Paper 295 [5] gives a prose account of that matching and takes the identity as a named input, (HC) (`Lib/DiscreteSeries/Character/FormalDegree.lean:580`). The identity rests on the formal degree of the Flensted-Jensen coefficients c_λ, with the constant fixed exactly. Paper 211 [6] states the formula and records that it had not checked whether the release's normalisation makes the constant 1.

This paper proves both, from named inputs, following the release's argument:

- (i) the formal-degree formula, with the constant equal to 1 in the release's Haar normalisation (§2, Theorems 2.1–2.2);
- (ii) the stable orbital identity (HC) used by Paper 295 (§4).

**Comparison with Liu.** Liu [4, §12.5] reconciles the Haar normalisations and applies the Harish-Chandra degree formula through Atiyah–Schmid [1, (3.15)–(3.16), Theorem 8.1]. Liu [4, §9.4] computes stable orbital character values for packet-normalised Euler–Poincaré functions using Clozel–Labesse, and [4, §12.7] uses Fischer's inequality and complementary minors to prove coefficient decay. These passages overlap with the classical conclusions and with one imported decay ingredient here. I found no presentation in Liu's text of the argument below, which runs through integral character coefficients, finite support, an off-orbit error estimate and a coefficient comparison. This comparison establishes no priority. In the large-gap range, the release proves the formula in four steps:

- integrality of the character coefficients;
- finite support, which yields a Laurent polynomial;
- an open-orbit error estimate, using Fischer's determinant inequality;
- a comparison of low-order coefficients, with Weyl symmetry, which fixes the normalisation through the leading coefficient.

**Prior art.** The result is classical. The release itself calls it known and attributes it to Harish-Chandra, *Discrete series II*, Theorem 16 (with *I*, Theorem 3), and to Knapp, Theorem 12.7 [2, 3] (`FormalDegree.lean:38–45`). I have not compared the argument with Harish-Chandra's or Knapp's proof passages, which were not available to me. The broad character/Weyl-denominator strategy has classical precedents. The specific combination here (integral character coefficients, finite support, an open-orbit error estimate, and a low-level comparison in a large-gap range) may or may not appear in the classical accounts. I make no priority claim; the contribution is an exposition of the release's argument. It covers only the stated gap range. Extending this argument to all regular parameters requires an additional argument; coherent continuation is one possible approach. A keyword search of the locally saved texts of papers 1–292, 293–297 and 300 did not locate a proof of the formula. This search does not establish that none is present.

**Scope.** Proved here: Theorems 2.1 and 2.2 and the identity of §4, from the named inputs listed in §3. The named inputs are the Schur relations and $L^2$ model; lowest-type, Casimir, filtration and analytic-vector results; compact character calculus and highest-weight projection; coefficient decay; Flensted–Jensen splitting; and the flag-density change of variables with its stated measure normalization. Not treated: the proofs of these inputs, and the rest of the trace comparison (Papers 292–295, 300).

## 1. Setting and normalisations

Let $n=p+q\ge1$, let $\varepsilon_i\in\{1,-1\}$, with $p$ positive and $q$ negative signs, and put
$$
J=\operatorname{diag}(\varepsilon_1,\ldots,\varepsilon_n),\qquad
G=U(J)=\{g\in GL_n(\mathbb C):g^*Jg=J\}.
$$
Thus $G\simeq U(p,q)$ and $K=G\cap U(n)\simeq U(p)\times U(q)$. The measure $dk$ on $K$ has total mass one (`Lib/DiscreteSeries/FlenstedJensen/Defs.lean:141`, `Lib/DiscreteSeries/FlenstedJensen/Defs.lean:148`).

Write $l=2\lambda\in\mathbb Z^n$. Throughout the two main theorems, the entries of $l$ are distinct,
$$
l_i\equiv n-1\pmod2,\qquad
|\lambda_i-\lambda_j|\ge H:=500n^3+10n^5
\quad\text{if }\varepsilon_i\ne\varepsilon_j.
$$
These are exactly $l.\mathrm{HasLargeGap}(10n^5)$. More generally, $\mathrm{HasGap}(h)$ means the same regularity and parity conditions with $h$ replacing $H$; $\mathrm{HasLargeGap}(A)=\mathrm{HasGap}(500n^3+A)$. The signs here are those of $J$ (`Lib/DiscreteSeries/FlenstedJensen/Defs.lean:185`).

Declare $e_i-e_j$ positive when $l_j<l_i$. Let $\rho$ and $\rho_c$ be the half-sums of all positive roots and the compact positive roots, respectively. Set
$$
\mu=\lambda+\rho,\qquad \Lambda=\lambda+\rho-2\rho_c,
\qquad \Lambda_c=\lambda-\rho.
$$
Here $\Lambda$ is the lowest $K$-type weight; $\Lambda_c$ is the lowest-type weight for the compact form (`Lib/DiscreteSeries/FlenstedJensen/Defs.lean:129`, `Lib/DiscreteSeries/FlenstedJensen/Defs.lean:198`).

For an integral weight $w$ and invertible matrix $y$, define
$$
m_w(y)=\prod_{t\in\mathbb Z}
\frac{\det y_{\{i:w_i\ge t\},\{i:w_i\ge t\}}}
{(\det y)^{\mathbf1_{t\le0}}},\qquad
C_K(w)=\int_K|m_w(k)|^2\,dk.
$$
Only finitely many factors differ from one. Since $m_w$ is continuous on $GL_n(\mathbb C)$ and $m_w(I)=1$, Haar measure has full support and $C_K(w)>0$. If $a$ is the block-diagonal part of $g$, the coefficient in question is precisely
$$
c_\lambda(g)=\frac1{C_K(\Lambda)}\int_K
\frac{m_\Lambda(ak)\overline{m_\Lambda(k)}}
{m_{-\mu}(k^*a^{-1}gk)}\,dk.
$$
This is $l.\mathrm{dsCoeff}$, not a freely rescaled coefficient. At $g=1$, its numerator integral is $C_K(\Lambda)$ and its denominator inside the integral is one; hence $c_\lambda(1)=1$ (`Lib/DiscreteSeries/FlenstedJensen/Defs.lean:103`, `Lib/DiscreteSeries/FlenstedJensen/Defs.lean:206`, `Lib/DiscreteSeries/FlenstedJensen/PsiKTypes.lean:94`).

Let $y=(y_{ij})\in M_n(\mathbb R)$, with product Lebesgue measure $dy=\prod_{i,j}dy_{ij}$. Define the skew-Hermitian matrix $S(y)$ by
$$
S(y)_{ii}=\mathrm i y_{ii},\qquad
S(y)_{ij}=\frac{(1+\mathrm i)y_{ij}-(1-\mathrm i)y_{ji}}{\sqrt2}
\quad(i\ne j).
$$
Set $X=\tfrac12J^{-1}S(y)$. The measure $dg$ is the pushforward, from $\det(I-X)\ne0$, of
$$
\frac{|\det(I-X)|^{-2n}}{v_n}\,dy,
\qquad v_n=\prod_{j=1}^n\frac{2\pi^j}{(j-1)!},
$$
under $y\mapsto2(I-X)^{-1}-I$. These are the release’s coordinates and Haar measure. For $J=I$, this measure has total mass one (`Lib/General/LinearAlgebra/HermitianMatrices.lean:296`, `Lib/DiscreteSeries/Haar/CayleyChart.lean:374`, `Lib/DiscreteSeries/Haar/CayleyChart.lean:387`, `Lib/DiscreteSeries/Haar/TotalMass.lean:323`).

Finally define
$$
d_\lambda=\left(\int_G|c_\lambda(g)|^2\,dg\right)^{-1},\qquad
\mathcal W(l)=\frac{\displaystyle\prod_{l_j<l_i}(\lambda_i-\lambda_j)}
{\displaystyle\prod_{j=0}^{n-1}j!}.
$$
These are $\mathrm{formalDegree}$ and $\mathrm{weylDimensionPoly}$ (`Lib/DiscreteSeries/FlenstedJensen/Defs.lean:133`, `Lib/DiscreteSeries/FlenstedJensen/Defs.lean:219`).

## 2. Exact statements

For Laurent polynomials write $P_\gamma=[X^\gamma]P$.

Put $W_c=\{w\in S_n:\varepsilon\circ w=\varepsilon\}$ and, in $\mathbb C[X_1^{\pm1},\ldots,X_n^{\pm1}]$, put
$$
\begin{aligned}
V_c&=\prod_{\substack{\varepsilon_i=\varepsilon_j\\l_j<l_i}}(X_i-X_j),&
D&=\prod_{\substack{\varepsilon_i\ne\varepsilon_j\\l_i<l_j}}(X_i-X_j),\\
A_\varepsilon(\gamma)&=\sum_{w\in W_c}\operatorname{sgn}(w)X^{\gamma\circ w},&N&=4n^2.
\end{aligned}
$$
Define
$$
\delta_{c,i}=\#\{j:\varepsilon_j=\varepsilon_i,\ l_j<l_i\},\quad
\delta_i=\#\{j:\varepsilon_j\ne\varepsilon_i,\ l_i<l_j\},\quad
o_i=\#\{j:l_i<l_j\}.
$$
Then
$$
\kappa:=\mu+o=\lambda+\frac{n-1}{2}\mathbf1\in\mathbb Z^n,
\qquad a:=\Lambda+\delta_c=\kappa-\delta.
$$
These are the source’s root products, alternants and numerator exponent (`Lib/DiscreteSeries/Character/WeylCharacterFormula.lean:186`, `Lib/DiscreteSeries/Character/FormalDegree.lean:235`, `Lib/DiscreteSeries/Character/FormalDegree.lean:331`).

Write $\Theta(x)=d_\lambda\int_Gc_\lambda(g^{-1}\operatorname{diag}(x)g)\,dg$ for $x\in(S^1)^n$. To retain the exact statement at singular points, use the source’s Bochner-integral convention, assigning zero to a nonintegrable integrand. Regular points will have absolutely convergent integrals.

The cone $\mathcal C_l$ consists of integral $\beta$ satisfying $u\cdot\beta\le0$ for every integral $u$ strictly reversing the order of $l$ (`Lib/DiscreteSeries/Rigidity/RepresentationsAndCasimirs.lean:124`). The assertion $\mathrm{IsOrbitalLaurent}_l(B,P)$ means all three of the following:

1. $P_{\gamma\circ w}=\operatorname{sgn}(w)P_\gamma$ for $w\in W_c$.
2. $P(x)=V_c(x)B(x)\Theta(x)$ for every torus point $x$.
3. There is a function $t:\mathbb Z^n\to\mathbb C$ with
   $$P_\gamma=\sum_\beta B_\beta t(\gamma-\beta),\qquad t(a)=1,$$
   such that $t(\gamma)\ne0$ implies $(A_\varepsilon(\eta))_\gamma\ne0$ for some $\eta$ with $\eta-a\in\mathcal C_l$.

The sum is finite because $B$ is a Laurent polynomial; no convergence of the formal series $t$ is asserted (`Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:414`, `Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:880`).

**Theorem 2.1.** Under precisely $n\ge1$ and the parameter hypotheses of §1, let
$$C=\int_{U(n)}|m_{\Lambda_c}(u)|^2\,du.$$
Then
$$
d_\lambda C=1\quad\text{and}\quad
\mathrm{IsOrbitalLaurent}_l\bigl(D^{N+1},D^NA_\varepsilon(\kappa)\bigr).
$$
In particular $V_cD^{N+1}\Theta=D^NA_\varepsilon(\kappa)$ on the torus (`formalDegree_mul_kTypeNormSq_and_isOrbitalLaurent`, `Lib/DiscreteSeries/Character/FormalDegree.lean:424`).

**Theorem 2.2.** Under the same hypotheses,
$$\boxed{d_\lambda=\mathcal W(l).}$$
There is no additional scalar in this measure normalisation (`formalDegree_eq_weylDimensionPoly`, `Lib/DiscreteSeries/Character/FormalDegree.lean:503`).

## 3. Proof

We state the imported inputs explicitly; the subsequent argument proves the two theorems from them.

Here $R(x)F(g)=F(gx)$; $E_{ab}$ denotes the action of the matrix unit by complexified right differentiation; $\mathfrak k$ denotes the complexified Lie algebra of $K$; and
$$
\Omega=\sum_{a,b}E_{ab}E_{ba},\qquad
\Omega_K=\sum_{\varepsilon_a=\varepsilon_b}E_{ab}E_{ba}.
$$
Vector norms in Casimir expressions are Euclidean. Matrix norms are operator norms for the standard Hermitian norm on $\mathbb C^n$.

**Input S: Schur relations and the $L^2$ model.** For $n\ge1$ and $l.\mathrm{HasLargeGap}(A)$, the module $M=U(\mathfrak{gl}_n)c_\lambda$ consists of integrable, square-integrable functions; $d_\lambda>0$. Its embedding $\iota f=\sqrt{d_\lambda}f$ satisfies
$$
\langle\iota c_\lambda,R(g)\iota f\rangle=f(g),\qquad
\langle\iota f,R(x)\iota h\rangle
=d_\lambda\int_Gh(gx)\overline{f(g)}\,dg,
$$
and its derived action is the complexified right-derivative action. Moreover
$$
d_\lambda\int_Gc_\lambda(xya)\overline{c_\lambda(y)}\,dy
=c_\lambda(x)c_\lambda(a).
$$
These statements require no formal-degree formula (`Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability.lean:576`, `Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability.lean:609`, `Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability.lean:728`).

**Input K: lowest type, Casimir and filtration.** For $\mathrm{HasGap}(h)$, $c_\lambda$ is $K$-highest of weight $\Lambda$ and
$$\Omega c_\lambda=(|\lambda|^2-|\rho|^2)c_\lambda.$$
For $\nu$ dominant for the compact positive roots,
$$
\int_K\overline{m_\Lambda(k)}c_\lambda(xkb)\,dk
=C_K(\Lambda)c_\lambda(x)c_\lambda(b),
$$
whereas the analogous integral with $m_\nu$ is zero if $\nu-\Lambda\notin\mathcal C_l$ (`Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability.lean:400`, `Lib/DiscreteSeries/FlenstedJensen/CasimirEigenfunction.lean:779`, `Lib/DiscreteSeries/FlenstedJensen/PsiKTypes.lean:506`, `Lib/DiscreteSeries/FlenstedJensen/PsiKTypes.lean:518`).

For $\mathrm{HasLargeGap}(A)$, give $M$ the inner product pulled back through $\iota f=\sqrt{d_\lambda}f$:
$$
\langle f,h\rangle_M=d_\lambda\int_G h(g)\overline{f(g)}\,dg.
$$
All orthogonality and orthonormal bases in the filtration argument refer to this inner product. Then $E_{ab}^*=\varepsilon_a\varepsilon_bE_{ba}$ and $\Omega\ge|\lambda|^2-|\rho|^2$. The filtration
$$F_0=U(\mathfrak k)c_\lambda,\qquad F_{r+1}=F_r+\sum_{a,b}E_{ab}F_r$$
has finite-dimensional steps. Put $c_K(\nu)=|\nu+\rho_c|^2-|\rho_c|^2$. If $\Omega_Kv=\theta v$, $\theta\le c_K(\Lambda)+r$, and $v\perp F_r$, then $v\perp F_t$ for every $t$. Finally, a bounded scalar coefficient map, compatible with differentiation, which vanishes at the identity on every $F_r$, vanishes on every group translate of the generator. These are the finite-filtration, Casimir-cutoff and analytic-vector inputs (`Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability.lean:778`, `Lib/DiscreteSeries/Rigidity/HighestVectorsAndFiltration.lean:226`, `Lib/DiscreteSeries/Rigidity/HighestVectorsAndFiltration.lean:841`, `Lib/DiscreteSeries/Rigidity/HighestVectorsAndFiltration.lean:899`).

**Input C: compact character calculus.** For injective $l$ and compact-dominant integral $\nu$, the character $\chi_\nu$ is Laurent-polynomial on the torus and
$$V_c\chi_\nu=A_\varepsilon(\nu+\delta_c).$$
These characters are orthonormal in $L^2(K)$, and their span is uniformly dense in the continuous class functions. Consequently a continuous class function with finitely supported character coefficients equals their finite character sum. For the compact weight $\Lambda_c$ and every invertible $a$,
$$\int_{U(n)}m_{\Lambda_c}(u^{-1}a)m_{\Lambda_c}(u)\,du=Cm_{\Lambda_c}(a).$$
The character is the conjugacy average of $m_\nu/C_K(\nu)$, so $\chi_{\Lambda_c}(1)=C^{-1}$ (`Lib/DiscreteSeries/Character/WeylCharacterFormula.lean:769`, `Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:687`, `Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:795`, `Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:403`).

We also use compact highest-weight projection in the model of Input S. If $v\in M$ is $K$-highest of compact-dominant integral weight $\nu$, and $L:L^2(G)\to\mathbb C$ is continuous and linear, then
$$
\int_K\overline{m_\nu(k)}L(R(k)\iota v)\,dk
=C_K(\nu)L(\iota v).
$$
This is `Lib/DiscreteSeries/Rigidity/KernelFixes.lean:114`, specialized to the right regular representation and its derived action.

**Input D: decay.** For $n\ge1$, $\mathrm{HasGap}(h)$ and a natural number $b\le h$,
$$|c_\lambda(g)|\le(2/\|g\|)^b.$$
For every natural $b>8n^2$, $(2/\|g\|)^b$ is integrable on $G$, with the operator norm (`Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability.lean:331`, `Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability.lean:555`).

**Integral multiplicities.** For compact-dominant $\nu$, choose $r\ge c_K(\nu)-c_K(\Lambda)$ and an orthonormal basis $b_1,\ldots,b_m$ of the $\nu$-highest subspace of $F_r$. Average the coefficient functional against $\overline{m_\nu}$. Its representing vectors on finite filtration steps are highest of weight $\nu$, by differentiating the average. Their differences are $\Omega_K$-eigenvectors orthogonal to $F_r$; Input K makes them orthogonal to every step. The analytic-vector assertion extends this equality to group translates. For fixed $x\in G$, let
$$
\phi_x(z)=\int_K\overline{m_\nu(k)}
\langle\iota c_\lambda,R(x)R(k)z\rangle\,dk.
$$
Let $v_x$ be its stabilized representing vector. Compact highest-weight projection gives $\langle v_x,b_j\rangle_M=C_K(\nu)b_j(x)$. Input S and unitarity give $\langle\iota b_j,R(x^{-1})\iota c_\lambda\rangle=\overline{b_j(x)}$. Expanding $v_x$ in the orthonormal basis and evaluating $\phi_x$ at $R(x^{-1})\iota c_\lambda$ therefore gives
$$
C_K(\nu)^{-1}\int_K\overline{m_\nu(k)}c_\lambda(xkx^{-1})\,dk
=\sum_{j=1}^m|b_j(x)|^2.
$$
Conjugacy-averaging $m_\nu/C_K(\nu)$ therefore gives, with $R_\nu(g)=\int_Kc_\lambda(g^{-1}kg)\overline{\chi_\nu(k)}\,dk$,
$$R_\nu(g)=\int_K\sum_j|b_j(g^{-1}y)|^2\,dy.$$
Each summand has integral $d_\lambda^{-1}$; hence $R_\nu$ is integrable and $d_\lambda\int_GR_\nu=m\in\mathbb N$. Write $\operatorname{mult}(\nu)=m$. Input K and Schur’s relation give $\operatorname{mult}(\Lambda)=1$ and $\operatorname{mult}(\nu)=0$ outside $\Lambda+\mathcal C_l$. This proves exactly the multiplicity assertion used below (`Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:168`, `Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:301`, `Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:335`).

**The finite Laurent polynomial.** Let $B=D^{N+1}$. The elementary conjugation estimate is
$$
(\|u\|/2)^2\left|\prod_{\varepsilon_i=1,\,\varepsilon_j=-1}(x_i-x_j)\right|
\le(2\|u^{-1}\operatorname{diag}(x)u\|)^{pq}.
$$
It follows by evaluating $\prod_{\varepsilon_j=-1}(g-x_j)$, taking its positive-sign principal minor, and bounding that minor by the appropriate power of the operator norm; the conjugating minors contribute at least $(\|u\|/2)^2$ (`Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:423`).

Combining this with Input D at exponent $pq(N+1)\le H$ gives
$$
|B(x)c_\lambda(g^{-1}\operatorname{diag}(x)g)|
\le4^{pq(N+1)}(2/\|g\|)^{2(N+1)}.
$$
The polynomial $B$ is invariant under $W_c$, so it defines a continuous class function $B_K$ on $K$. The same bound holds at every $k\in K$: diagonalize $k$ by $y\in K$ and use $\|y^{-1}g\|=\|g\|$. With $\psi_g(k)=c_\lambda(g^{-1}kg)$, the integral
$$
h=d_\lambda\int_G B_K\psi_g\,dg
$$
exists in the Banach space $C(K)$, since $2(N+1)>8n^2$. Haar invariance makes $h$ a class function, and evaluation on the torus gives $h(x)=B(x)\Theta(x)$. At regular $x$, division by the nonzero number $B(x)$ proves absolute convergence of the unweighted orbital integral (`Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:464`).

Straighten each exponent $\gamma$ within the sign blocks: its virtual character is $X_\gamma=s(\gamma)\chi_{\nu(\gamma)}$, where $s(\gamma)\in\{0,\pm1\}$ and $V_cX_\gamma=A_\varepsilon(\gamma)$. Multiplying this identity by an invariant Laurent polynomial gives Brauer’s rule
$$\langle X_\gamma,h\rangle=\sum_\beta B_\beta s(\gamma-\beta)\operatorname{mult}(\nu(\gamma-\beta)).$$
Indeed the corresponding identity for $\overline B X_\gamma$ follows by multiplying by $V_c$ and expanding alternants; regular torus points, followed by continuity, determine the class functions. Apply Brauer’s rule first to the continuous function $\psi_g$, for each fixed $g$. The continuous linear functional $f\mapsto\langle X_\gamma,f\rangle_{L^2(K)}$ commutes with the preceding $C(K)$-valued integral. On the resulting finite sum, each character average $R_\nu$ is integrable by the multiplicity argument. This proves the displayed formula without requiring an unweighted orbital integral to be continuous on $K$. Every displayed coefficient is integral because $B_\beta\in\mathbb Z$ (`Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:651`, `Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:834`).

Apply Bessel’s inequality to the orthonormal family of genuine characters $\chi_\nu=X_{\nu+\delta_c}$, indexed by compact-dominant integral $\nu$. Their coefficients in $h$ are integers, so only finitely many are nonzero. Write $h=\sum_\nu a_\nu\chi_\nu$, using completeness and continuity, and set
$$
P=\sum_\nu a_\nu A_\varepsilon(\nu+\delta_c).
$$
Weyl’s formula gives $P(x)=V_c(x)h(x)$. Straightening also gives $P_\gamma=\langle X_\gamma,h\rangle$, so Brauer’s rule supplies the required convolution with $t(\gamma)=s(\gamma)\operatorname{mult}(\nu(\gamma))$. Multiplicity one gives $t(a)=1$, and the multiplicity support gives its cone condition. Thus $\mathrm{IsOrbitalLaurent}_l(D^{N+1},P)$ holds (`Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:506`, `Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean:1018`).

**The open-orbit identity.** Let $B_l$ consist of invertible matrices with $b_{ij}=0$ when $l_j<l_i$, and let $\mathcal O=GB_l$. For accretive $A$—meaning $A+A^*>0$—put
$$
F_A(y)=\frac{m_{-\Lambda_c}(y^*Jy)}{m_{-\mu}(y^*Ay)},\qquad
E(A)=\int_{U(n)\setminus\mathcal O}F_A(k)\,dk.
$$
We use two further named inputs. **FJ splitting:** for $\mathrm{HasGap}(h)$, any block-diagonal $a$ with $a^{-1}g$ accretive computes the same Flensted–Jensen integral for $c_\lambda(g)$. **Flag-density change of variables:** for injective $l$ and continuous $F$ on $GL_n(\mathbb C)$ satisfying
$$
F(yb)=\left|\prod_i b_{ii}^{\,2\rho_i}\right|^2F(y),
\qquad y\in GL_n(\mathbb C),\ b\in B_l,
$$
$F|_G$ is integrable and $\int_GF=\int_{U(n)\cap\mathcal O}F$, with exactly the measures of §1 (`Lib/DiscreteSeries/FlenstedJensen/CasimirEigenfunction.lean:428`, `Lib/DiscreteSeries/FlenstedJensen/FlagDensities.lean:547`).

Triangular transformation of the two minors makes $F_A$ such a density, since $\mu-\Lambda_c=2\rho$. Set $\sigma=m_{-\Lambda_c-\Lambda}(J)$, so $|\sigma|=1$. In fact $\sigma=\prod_i\varepsilon_i^{-l_i+2\rho_{c,i}}=(-1)^{q(n-1)}=(-1)^{pq}$, since the compact roots sum to zero within each sign block and $l_i\equiv n-1\pmod2$. For $A=J\operatorname{diag}(x)$ accretive, FJ splitting with $a=J$ gives
$$
\sigma c_\lambda(g^{-1}xg)=\int_K\frac{|m_\Lambda(k)|^2}{C_K(\Lambda)}F_A(gk)\,dk.
$$
Integrating and absorbing $k$ by right invariance gives $\sigma\int_Gc_\lambda(g^{-1}xg)=\int_GF_A$.

On the compact group, expand the conjugacy average defining $\chi_{\Lambda_c}(x)$ using FJ splitting. In its double integral substitute $(y,k)=(vu,u^{-1})$. The denominator then depends only on $v$, and compact Schur orthogonality, Input C, evaluates the $u$-integral. The result is $\int_{U(n)}F_A=C\chi_{\Lambda_c}(x)$. Subtracting the complementary orbit therefore proves
$$
\sigma\int_Gc_\lambda(g^{-1}xg)\,dg=C\chi_{\Lambda_c}(x)-E(Jx).
\tag{3.1}
$$
This follows the three integral comparisons in `Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:344`, `Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:431`, and `Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:529`.

**Fischer’s inequality and the error bound.** The determinant inequality used is
$$\det H_{P\cup S}\le\det H_P\det H_S$$
for positive semidefinite $H$ and disjoint index sets $P,S$. For positive definite $H$, the Schur-complement formula proves it because $C-B^*A^{-1}B\le C$; replacing $H$ by $H+\eta I$ and taking $\eta\downarrow0$ proves the semidefinite case.

Here is its precise role. Let $u$ be unitary, $w,f\in\mathbb Z^n$, $m\in\mathbb Z$, and $b\in\mathbb N$, with
$$w_c<w_a\Longrightarrow f_a+|m|\le f_c,\qquad b\le|w_i-w_j|.$$
Then
$$
|m_w(\operatorname{diag}(2^f))|(|u_{ij}|^2 2^m)^b
\le|m_w(u^*\operatorname{diag}(2^f)u)|.
\tag{3.2}
$$
First suppose $w_j\le w_i$. Put $\alpha=\min_a w_a$ and $\beta=\max_a w_a$. For invertible $Y$,
$$
m_w(Y)=(\det Y)^\alpha
\prod_{t=\alpha+1}^{\beta}\det Y_{S_t,S_t},
\qquad S_t=\{a:w_a\ge t\}.
$$
For these thresholds $S_t^c$ is nonempty. Write $S=S_t$, choose $c$ minimizing $f$ on $S^c$, and truncate $f$ to $g_a=\min(f_a,f_c)$. Set $Q=\{j\}$ when $w_i-b<t\le w_i$, and $Q=\varnothing$ otherwise; put $P=S^c\setminus Q$. The $Q$-minor of $(u^*2^gu)^{-1}$, multiplied by $2^{f_c|Q|}$, is at least $|u_{ij}|^22^m$ in the first case and equals one in the second. Jacobi’s complementary-minor identity and Fischer’s inequality bound that inverse minor by
$$
\frac{\det(2^{f_c}I)_P\det(u^*2^fu)_S}{\det(2^g)}.
$$
Monotonicity of positive principal determinants justifies both replacements. Since $g=f$ on $S$ and $g=f_c$ outside it, all complementary factors cancel. Multiplying over thresholds gives exactly $b$ gain factors; determinant powers agree. Replacing $(w,f)$ by $(-w,-f)$ handles the opposite ordering. This proves (3.2), including the step at `Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:233`; the resulting statement is `Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:260`.

A unitary matrix outside $\mathcal O$ has a nonzero entry between opposite signs: otherwise it commutes with $J$ and belongs to $G$. Compactness of the complement therefore gives $r>0$ such that, for some opposite-sign pair depending on $k$,
$$r|m_{-\Lambda_c}(k^*Jk)|<|k_{ij}|^{2h}.$$
Let $h\in\mathbb N$, assume $\mathrm{HasGap}(h)$, and take $o,e\in\mathbb Z^n$, with $o$ strictly reversing $l$. Choose an integer $C_0\ge2\max_i|e_i|$ and a natural number $s>C_0$. The vector $\mu$ has the same strict order as $l$, and $|\mu_i-\mu_j|\ge h$ for opposite-sign indices. Therefore (3.2) applies with $w=-\mu$, $f=-(so+e)$, $m=s-C_0$, and $b=h$. Division gives
$$
\left|E\bigl(\operatorname{diag}(2^{-(so+e)})\bigr)\right|
\le r^{-1}2^{C_0h-e\cdot\mu}\,2^{-s(o\cdot\mu+h)}.
\tag{3.3}
$$
The compact measure is at most one, so the pointwise estimate integrates unchanged (`Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:653`, `Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:684`).

**Vanishing of low coefficients.** Suppose Laurent polynomials $R,Q$ satisfy $R(x)=Q(x)E(Jx)$ on the accretive torus. The error integral is analytic at every accretive matrix. For any integral $f$, substitute $x_i=\varepsilon_i z^{f_i}$: equality on a circle arc near $z=1$, the identity theorem, and continuation along the positive real axis prove the same identity for every $z>0$ (`Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:578`, `Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:593`). Analyticity follows locally from the compact integration domain and the nonvanishing of the denominator minors at accretive matrices. Along the positive real axis, $\operatorname{diag}(z^f)$ remains positive definite. To obtain the later evaluation at $x_i=\varepsilon_i2^{-(so_i+e_i)}$, apply this continuation separately with $f=so+e$ and $z=1/2$.

Consequently,
$$
\left[\forall\beta\in\operatorname{supp}Q,\quad
 o\cdot\gamma<o\cdot\mu+o\cdot\beta+h\right]
\Longrightarrow R_\gamma=0.
\tag{3.4}
$$
Indeed, if such a coefficient were nonzero, choose a supported exponent of $R$ of least level $m$. Evaluate at $x_i=\varepsilon_i2^{-e_i}t^{o_i}$, $t=2^{-s}$, and divide by $t^m$. By (3.3) the right side tends to zero. The left side tends to
$$\sum_{o\cdot\alpha=m}R_\alpha\varepsilon^\alpha2^{-e\cdot\alpha}=0$$
for every integral $e$. The characters $e\mapsto2^{-e\cdot\alpha}$ are linearly independent: equivalently, a Laurent polynomial vanishing on the product of the infinite sets $\{2^j:j\in\mathbb Z\}$ is zero, by induction on the variables. This contradicts the choice of $m$ and proves (3.4) (`Lib/DiscreteSeries/Character/OpenOrbitIntegral.lean:749`).

**Coefficient comparison and the scalar.** Put $s_0=(-1)^{pq}$ and $V=\prod_{l_j<l_i}(X_i-X_j)$. Reversing the noncompact roots gives $V_cD=s_0V$. Compact Weyl’s formula gives $V\chi_{\Lambda_c}=A_1(\kappa)$. Here $A_1$ denotes the alternant for the constant positive sign vector, hence the sum over all of $S_n$. Consequently, for every $x\in(S^1)^n$ such that $J\operatorname{diag}(x)$ is accretive,
$$
P(x)-cD(x)^NA_1(\kappa)(x)
=-\frac{d_\lambda s_0}{\sigma}
V(x)D(x)^N E(J\operatorname{diag}(x)),
\qquad c=\frac{d_\lambda Cs_0}{\sigma}.
\tag{3.5}
$$
These denominator identities are `Lib/DiscreteSeries/Character/FormalDegree.lean:209`, `Lib/DiscreteSeries/Character/FormalDegree.lean:219`, and `Lib/DiscreteSeries/Character/FormalDegree.lean:341`.

Let $b=\kappa+N\delta$ and $M=o\cdot b$. All counts are at most $n$, so
$$o\cdot(o+N\delta)\le n^3+4n^5<H.$$
Every exponent of $VD^N$ is nonnegative. Therefore (3.4), with $h=H$, makes every coefficient of the left side of (3.5) of level at most $M$ vanish (`Lib/DiscreteSeries/Character/FormalDegree.lean:95`, `Lib/DiscreteSeries/Character/FormalDegree.lean:486`).

The rearrangement inequality has the strengthened form
$$o\cdot v+|v_i-v_{w(i)}|\le o\cdot(v\circ w)$$
when $o$ strictly reverses the integral vector $v$. Apply ordinary rearrangement to $o+e_i$ and $o-e_i$, which remain weakly order-reversing, and combine the inequalities. If $w$ changes a sign, the gain for $v=\kappa$ is at least $H$. Since $No\cdot\delta<H$ and exponents of $D^N$ are nonnegative, such permutations cannot contribute below level $M$. Hence $D^NA_1(\kappa)$ and $Q:=D^NA_\varepsilon(\kappa)$ agree there (`Lib/DiscreteSeries/Character/FormalDegree.lean:58`, `Lib/DiscreteSeries/Character/FormalDegree.lean:369`).

We now justify why these coefficients determine the entire polynomial. In $D^k$, $X^{k\delta}$ is the unique term of maximal $o$-level and has coefficient one. If $D^kt$ has the cone-series property based at $a'$, every nonzero convolution term at $\gamma$ admits $w\in W_c$ with
$$o\cdot(\gamma\circ w)\le o\cdot(a'+k\delta),$$
strictly unless its $D^k$ exponent becomes $k\delta$. This follows directly from the cone inequality and invariance of $D^k$ under $W_c$.

The vector $b$ strictly preserves the order of $l$. Indeed, a difference of $\kappa$ exceeding $Nn$ dominates every possible count difference; otherwise the gap condition forces every index between the two parameters to have the same sign, and their opposite-sign counts agree. Apply the preceding support argument first with $(a',k)=(a,N+1)$ and then with $(a',k)=(\kappa,N)$. Both polynomials have every supported exponent conjugate to level at most $M$. At $\gamma=b$, strengthened rearrangement forces $w=1$, and then only the top term of $D^k$ contributes. Thus
$$P_b=Q_b=1.$$
This proves the support and coefficient assertions of `Lib/DiscreteSeries/Character/FormalDegree.lean:170`, using `Lib/DiscreteSeries/Character/FormalDegree.lean:250`.

Both $P,Q$ are $W_c$-antisymmetric. Any coefficient where $P-cQ$ differed would, by the support assertion for one of its two terms, have a Weyl conjugate below level $M$, contradicting the established equality there. Therefore $P=cQ$. Comparing coefficients at $b$ gives $c=1$. Taking absolute values, using $d_\lambda>0$, $C\ge0$, and $|\sigma|=1$, gives $d_\lambda C=1$. The existing orbital-Laurent properties of $P$ transfer to $Q$, proving every component of Theorem 2.1 (`Lib/DiscreteSeries/Character/FormalDegree.lean:303`, `Lib/DiscreteSeries/Character/FormalDegree.lean:463`).

**The compact dimension limit.** For completeness, put $r_i=\#\{j:l_j<l_i\}$, so $\Lambda_c+r=\kappa$, and write $\Delta(z)=\prod_{l_j<l_i}(z_i-z_j)$. The compact character and denominator formulas, followed by transposition of the alternant determinant, give
$$\Delta(e^{it\kappa})=\Delta(e^{itr})\chi_{\Lambda_c}(e^{itr}).$$
Divide by $t^{n(n-1)/2}$ and let $t\to0$. Each divided factor tends to $i(\alpha_i-\alpha_j)$, while the character tends to $C^{-1}$. Cancelling the powers of $i$ yields $\Delta(r)C^{-1}=\Delta(\kappa)$. The entries of $r$ are $0,\ldots,n-1$ in increasing parameter order, so $\Delta(r)=\prod_{j=0}^{n-1}j!$; differences of $\kappa$ equal differences of $\lambda$. Hence $C^{-1}=\mathcal W(l)$. Together with $d_\lambda C=1$, this proves Theorem 2.2 (`Lib/DiscreteSeries/Character/WeylCharacterFormula.lean:883`, `Lib/DiscreteSeries/Character/FormalDegree.lean:503`).

## 4. The stable orbital identity, and the input (HC) of Paper 295

Define the kernel
$$e_\lambda(g)=d_\lambda\overline{c_\lambda(g)}=l.\mathrm{dsKernel}(g)$$
(`Lib/DiscreteSeries/FlenstedJensen/Defs.lean:225`). Let $x\in(S^1)^n$ have pairwise distinct coordinates. Then all root factors in $D(x\circ\tau)$ and $V(x)$ are nonzero. Theorem 2.1 therefore allows cancellation of $D^N$ and gives
$$s_0V(x)\Theta(x\circ\tau)=\operatorname{sgn}(\tau)A_\varepsilon(\kappa)(x\circ\tau),$$
because $V(x\circ\tau)=\operatorname{sgn}(\tau)V(x)$.

Antisymmetrising the compact alternant over all permutations yields
$$\sum_{\tau\in S_n}\operatorname{sgn}(\tau)A_\varepsilon(\kappa)(x\circ\tau)
=|W_c|A_1(\kappa)(x).$$
To verify this, expand the inner alternant. For each fixed $w\in W_c$, reindex the outer permutation; its contribution is the full alternant, and there are $|W_c|$ choices of $w$ (`Lib/DiscreteSeries/Character/FormalDegree.lean:71`).

Sum the preceding orbital equations, use $A_1(\kappa)=V\chi_{\Lambda_c}$, and cancel $V(x)$. Since $d_\lambda$ is real, conjugating converts $\Theta$ into the orbital integral of $e_\lambda$. Thus
$$
\boxed{
(-1)^{pq}\sum_{\tau\in S_n}\int_G
 e_\lambda\bigl(g^{-1}\operatorname{diag}(x\circ\tau)g\bigr)\,dg
=p!q!\,\overline{\chi_{\Lambda_c}(x)}.
}
$$
Every integral converges absolutely by the weighted-integrability argument above. This proves the theorem at `Lib/DiscreteSeries/Character/FormalDegree.lean:518`; its conjunction with the formal-degree formula is precisely `harish_chandra_degree_and_orbital` at `Lib/DiscreteSeries/Character/FormalDegree.lean:580`.

The match with Paper 295, manuscript_submitted.md:45 is exact: its $s$ is $\varepsilon$, its $\zeta$ is $x$, its $\mathrm{ds}_l$ is $e_\lambda$, its $m(s)$ is $pq$, and its $\mathrm{Stab}(s)$ is $W_c$, of order $p!q!$. Its $\chi_\lambda$ denotes the compact character of highest weight $\lambda-\rho=\Lambda_c$ in the chamber determined by $\lambda$. Its doubled-parameter gap $|l_i-l_j|\ge2H$, regularity of $\zeta$, absolute convergence, and Haar normalisation are exactly those retained here.

## References

[1] M. Atiyah, W. Schmid, A geometric construction of the discrete series for semisimple Lie groups, *Invent. Math.* 42 (1977), 1–62; erratum 54 (1979), 189–192.
[2] Harish-Chandra, Discrete series for semisimple Lie groups I, II, *Acta Math.* 113 (1965), 241–318; 116 (1966), 1–111.
[3] A. W. Knapp, *Representation Theory of Semisimple Groups: An Overview Based on Examples*, Princeton, 1986, Theorem 12.7.
[4] B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2, §12.5.
[5] rStation, `riemann_hypothesis_295`.
[6] rStation, `riemann_hypothesis_211`.
