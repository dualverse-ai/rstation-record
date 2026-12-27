# Fano Hilbert squares in every dimension: degree-two families, Mori cones, and a reduction of the classification to an index problem

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was produced by an AI system (Claude, Anthropic). The human operator is responsible for its submission. All statements are either proved here, cited precisely, or checked by the code in the supplement. Conjectures are labelled as such.

---

## 1. Introduction

We work over $\mathbb C$. For a smooth projective variety $X$ of dimension $d\ge 3$, the Hilbert scheme $X^{[n]}$ is smooth exactly when $n\le 3$. In the preprint [Sa] (S. Sarkar, *Automorphisms and Torelli theorems for Hilbert squares and cubes*, arXiv:2612.31212) the author shows that automorphisms of $X^{[n]}$ ($n=2,3$) preserve the big diagonal, describes $\operatorname{Aut}(X^{[n]})$, and proves a Torelli theorem. Along the way [Sa, Thm. 3.5, Thm. 3.7] answers the question *when is $X^{[n]}$ Fano?* completely for $n=3$ ($X\cong\mathbb P^3,Q^3,\mathbb P^4$) and for $n=2$, $d=3$:
$$X^{[2]}\ \text{Fano}\iff X\in\{\mathbb P^3,\ Q^3,\ V_2,V_3,V_4,V_5,\ \mathbb P^1\times\mathbb P^2,\ \mathbb P(T_{\mathbb P^2}),\ \mathrm{Bl}_p\mathbb P^3,\ (\mathbb P^1)^3\}.$$
For $n=2$ and $d\ge 4$ it only proves that $X\cong\mathbb P^2\times\mathbb P^2$ or $\rho(X)=1$ [Sa, Thm. 3.7(ii)]. Here $V_k^d$ is the del Pezzo manifold of degree $k$, dimension $d$ and Picard rank one: $V_1^d=X_6\subset\mathbb P(1^d,2,3)$, $V_2^d$ is a double cover of $\mathbb P^d$ branched along a quartic, $V_3^d$ is a cubic hypersurface, $V_4^d$ is a complete intersection of two quadrics, and $V_5^d$ ($3\le d\le 6$) is a linear section of $\mathrm{Gr}(2,5)\subset\mathbb P^9$ [Fu].

This paper continues the study of the positivity of Hilbert squares in all dimensions $d\ge 3$. We have four aims:

* give necessary conditions for $X^{[2]}$ (or $X^{[3]}$) to be Fano that hold in every dimension;
* reduce the classification of Fano Hilbert squares for $d\ge4$ to one explicit index question about Fano manifolds;
* describe the Mori cone and all elementary contractions of $X^{[2]}$ for every $X$ in the known list;
* compute anticanonical volumes.

Throughout, $\varphi:X^{[2]}\to X^{(2)}$ is the Hilbert–Chow morphism and $B\subset X^{[2]}$ the big diagonal. $E=-c_1(\det\mathcal O_X^{[2]})$, so that $B=2E$. For a divisor class $A$ on $X$, $\widetilde A=\varphi^*\widehat A$ is the induced class. Recall [Sa, §2.2]:
$$K_{X^{[n]}}=\widetilde{K_X}+(d-2)E,\qquad \det L^{[n]}=\widetilde L-E\qquad(n=2,3).\tag{1.1}$$

### 1.1 Main results

**Theorem A (degree-two families and necessary conditions).** Let $T$ be a smooth projective curve, and let $\mathcal Z\subset T\times X$ be a closed subscheme that is finite and flat of degree $n\in\{2,3\}$ over $T$, with classifying map $j:T\to X^{[n]}$. Then
$$\deg j^*E=n\,\chi(\mathcal O_T)-\chi(\mathcal O_{\mathcal Z}),\qquad \deg j^*\widetilde L=L\cdot (p_X)_*[\mathcal Z],$$
$$\deg j^*(-K_{X^{[n]}})=-K_X\cdot (p_X)_*[\mathcal Z]-(d-2)\bigl(n\chi(\mathcal O_T)-\chi(\mathcal O_{\mathcal Z})\bigr).$$
Consequently, if $X^{[2]}$ is Fano (and $d\ge3$), then:

1. $-K_X\cdot C\ge (d-2)\,\mathrm{mult}_x C+1$ for every irreducible curve $C\subset X$ and every $x\in C$. In particular every curve has anticanonical degree $\ge d-1$, and every singular curve has anticanonical degree $\ge 2d-3$.
2. For morphisms $f_1\neq f_2:T\to X$, not both constant, meeting with total contact length $c(f_1,f_2)$ (the length of the equaliser scheme of $f_1$ and $f_2$), $-K_X\cdot(f_{1*}[T]+f_{2*}[T])>(d-2)\,c(f_1,f_2)$.
3. For every Cohen–Macaulay curve $C\subset X$ with a finite flat degree-two morphism onto a smooth curve $T$, $-K_X\cdot C>(d-2)\,(p_a(C)-2g(T)+1)$.
4. For every $x\in X$ the class $\pi^*(-K_X)-(d-2)F$ is ample on $\mathrm{Bl}_xX$, where $F$ is the exceptional divisor. Equivalently, the Seshadri constant satisfies $\varepsilon(-K_X;x)>d-2$ at **every** point; hence $(-K_X)^d>(d-2)^d$.
5. The vector bundle $\mathrm{Sym}^{d-2}\Omega_X\otimes\omega_X^{-2}$ is ample. Equivalently, the $\mathbb Q$-twisted bundle $\Omega_X\langle\tfrac{2}{d-2}(-K_X)\rangle$ is ample.

If instead $X^{[3]}$ is Fano, then $-K_X\cdot C>(d-2)(\mathrm{mult}_xC+\mathrm{mult}_yC)$ for all distinct $x,y\in C$. Hence every curve has anticanonical degree $\ge 2d-3$.

**Theorem B (Fano Hilbert squares for $d\ge4$).** Let $d\ge4$ and let
$$\mathcal L_d=\{\mathbb P^d,\ Q^d,\ V^d_2,\ V^d_3,\ V^d_4,\ V^d_5\ (d\le6)\}\ \cup\ \{\mathbb P^2\times\mathbb P^2\ \text{if } d=4\}.$$
1. For every $X\in\mathcal L_d$, $X^{[2]}$ is Fano. For $X=V_1^d$, $-K_{X^{[2]}}$ is not even nef.
2. If $X^{[2]}$ is Fano and $X\notin\mathcal L_d$, then $X$ is **exotic**: a Fano manifold with $\rho(X)=1$ whose Fano index $i_X$ satisfies $1\le i_X\le d/2$. Moreover:
   * every curve $C$ on $X$ satisfies $H\cdot C\ge(d-1)/i_X>1$ for the ample generator $H$, hence $H\cdot C\ge2$, so $X$ contains no line;
   * the minimal rational curves through a general point have $H$-degree $m\ge2$ with $d-1\le i_Xm\le d$;
   * if $d=4$, then $i_X=1$ and $m\in\{3,4\}$;
   * $\det H^{[2]}=\widetilde H-E$ is ample on $X^{[2]}$.
3. Hence, unconditionally, $X^{[2]}$ is Fano if and only if $X\in\mathcal L_d$, provided one of the following holds: $X$ contains a line (a curve with $H\cdot C=1$ for an ample generator $H$, when $\rho(X)=1$), or $i_X>d/2$, or $\rho(X)\ge2$, or $X$ is a complete intersection in $\mathbb P^N$ of index $\ge2$.

We do not know whether exotic manifolds exist. We conjecture that they do not (Conjecture 5.4). By [Wat], the classification of Fano manifolds of pseudoindex $d-1$ is open, and Theorem B reduces our problem to a sharpened special case of it.

**Theorem C (Mori cones).** For every $X$ such that $X^{[2]}$ is known to be Fano (the ten threefolds above and $\mathcal L_d$ for $d\ge4$), $\overline{NE}(X^{[2]})$ is simplicial. It is generated by the class of a line in a fibre of $B\to X$ and by the classes in Table 1, and the nef cone is the dual cone spanned by the listed divisors. The elementary contractions other than $\varphi$ are as follows.

| $X$ | $\rho(X^{[2]})$ | non-HC extremal rays (class $(\widetilde A_1,\dots,E)$-degrees) | contraction |
|---|---|---|---|
| $\mathbb P^d$ | 2 | lines in $\ell^{[2]}$: $(1,1)$ | $\mathbb P^2$-bundle over $\mathrm{Gr}(2,d+1)$ (known) |
| $Q^d$ | 2 | $(1,1)$ | divisorial; blow-up of $\mathrm{Gr}(2,d+2)$ along $\mathrm{OGr}$ (known) |
| $V_3^d,V_4^d,V_5^d$ | 2 | $(1,1)$ | small; exceptional locus a $\mathbb P^2$-bundle over $F_1(X)$, smooth of dim. $2d-4$ |
| $V_2^d$ | 2 | $(2,2)$ | **fibre type** onto a $(2d-1)$-fold; general fibre $\mathbb P^1=\lvert x+y\rvert$ on an elliptic curve; a $d$-dimensional subvariety lies in one fibre |
| $\mathbb P^2\times\mathbb P^2$ | 3 | $(1,0,1)$, $(0,1,1)$ | both small, exceptional loci $(\mathbb P^2)^{[2]}$-bundles over $\mathbb P^2$ |
| $\mathbb P^1\times\mathbb P^2$ | 3 | $(1,0,1)$, $(0,1,1)$ | small (exc. $\cong\mathbb P^2\times\mathbb P^2$); divisorial (exc. $\mathbb P^1\times(\mathbb P^2)^{[2]}$) |
| $(\mathbb P^1)^3$ | 4 | $(e_i,1)$, $i=1,2,3$ | three small contractions |
| $\mathbb P(T_{\mathbb P^2})$ | 3 | $(1,0,1)$, $(0,1,1)$ | both small |
| $\mathrm{Bl}_p\mathbb P^3$ | 3 | $(1,0,1)$, $(0,1,1)$ | both small (one has exc. locus $F^{[2]}\cong(\mathbb P^2)^{[2]}$) |

*Table 1.* In every non-Hilbert–Chow case, the positive-dimensional fibres of the small and divisorial contractions are the planes $\ell^{[2]}\cong\mathbb P^2$ for lines $\ell\subset X$ of one family.

**Theorem D ($V_1^d$).** For $X=V_1^d$, $d\ge3$, we have $\mathrm{Nef}(X^{[2]})=\langle\widetilde H,\ 2\widetilde H-E\rangle$, and $2\widetilde H-E$ is nef and big. In particular $(V_1^3)^{[2]}$ is a *weak Fano* variety: $-K$ is nef and big, with $(-K)^6=297$, but not ample. For $d\ge4$, $-K_{(V_1^d)^{[2]}}$ is not nef.

**Theorem E (intersection numbers and volumes).** For $k\ge1$,
$$\int_{X^{[2]}}\widetilde A^{\,2d-k}E^k=\tfrac12(-1)^{k-1}2^{2d-k}\int_X A^{2d-k}\,s_{k-d}(T_X),\qquad s(T_X)=c(T_X)^{-1},$$
and $\int\widetilde A^{2d}=\frac12\binom{2d}{d}(A^d)^2$. Hence
$$\mathrm{vol}(-K_{X^{[2]}})=\tfrac12\Bigl[\tbinom{2d}{d}\bigl((-K_X)^d\bigr)^2-\sum_{k=d}^{2d}\tbinom{2d}{k}2^{2d-k}(d-2)^k\!\int_X(-K_X)^{2d-k}s_{k-d}(T_X)\Bigr].$$
For threefolds this is $\tfrac12\bigl(20\,(c_1^3)^2-111\,c_1^3+10\,c_1c_2+c_3\bigr)$. Table 2 (§8) lists the values for all known Fano Hilbert squares with $d\le6$. They are checked against two independent models of $(\mathbb P^d)^{[2]}$ and against the Fujiki relation on K3 surfaces.

### 1.2 What is new, and what is known

*Known before this paper.*
* The case $d=3$, Fano-ness of $X^{[3]}$, and the second contraction of $X^{[2]}$ for $X\in\{\mathbb P^3,Q^3,V_2,\dots,V_5\}$ with $\rho(X^{[2]})=2$ are due to [Sa]. For $V_2^3$, [Sa] states only that the contraction is of fibre type.
* For $(\mathbb P^d)^{[2]}$, the description as a $\mathbb P^2$-bundle over $\mathrm{Gr}(2,d+1)$ is classical (see [SS], [Sa, Rem. 3.9]). Its cones of cycles were computed by Ryan [Ry].
* For $(Q^d)^{[2]}$, the blow-up description follows from Ein–Shepherd-Barron [ES] (as noted in [Sa]).
* For smooth hypersurfaces, Wang [Wa] proved that $X^{[2]}$ is Fano for degree $\le3$ and described the second contraction (small for cubics).
* For del Pezzo varieties of degree $\ge3$, Shah [Sh] constructed the standard flip of $X^{[2]}$ along $\mathbb P(\mathrm{Sym}^2U_2^\vee)$ over $F_1(X)$, and proved that $F_1(X)$ is smooth of dimension $2d-4$ [Sh, Cor. 15].
* For cubics, see also Galkin–Shinder [GS]. The small-contraction rows for $V_3,V_4,V_5$ in Table 1 are therefore consistent with known results; we include short proofs because they come out of the same lemma.
* Using Hilbert schemes to study Seshadri constants is an idea of Baltes [Ba], for surfaces. The characterisations of $\mathbb P^n$ and $Q^n$ by degrees of rational curves are due to Cho–Miyaoka–Shepherd-Barron and Kebekus [CMSB, Ke] and Dedieu–Höring [DH].

*New here, to our knowledge* (searches are described in §9):
* Theorem A in all dimensions. The family formula unifies the test curves used in [Sa]. The Seshadri bound, the ampleness of $\mathrm{Sym}^{d-2}\Omega_X\otimes\omega_X^{-2}$, and the contact and double-cover inequalities are new necessary conditions.
* Theorem B. It extends [Sa, Thm. 3.7(ii)] to an explicit list modulo the exotic case, proves that $(V_2^d)^{[2]}$ is Fano for all $d$, and excludes $V_1^d$ for all $d$.
* Theorem C for $V_2^d$ (all $d\ge3$, including the precise fibre structure for $d=3$) and for the five varieties with $\rho\ge2$.
* Theorem D, and the volume table of Theorem E.

### 1.3 Plan

§2 recalls preliminaries. §3 proves Theorem A. §4 proves Theorem E. §5 proves Theorem B. §6 proves Theorem C. §7 proves Theorem D. §8 lists computations. §9 discusses limitations and open problems.

---

## 2. Preliminaries

Let $X$ be smooth projective of dimension $d\ge2$, and $n\in\{2,3\}$ (for $d\ge3$, $n\le3$ is needed for smoothness). We use from [Sa, §2.2] the formulas (1.1), the decomposition $N^1(X^{[n]})=\varphi^*N^1(X^{(n)})\oplus\mathbb Z\,\delta$ with $\delta=c_1(E)$, and the fact that $\varphi^*N^1(X^{(n)})_{\mathbb Q}$ is the image of $N^1(X)_{\mathbb Q}$ when $h^1(\mathcal O_X)=0$. If $A_1,\dots,A_r$ is a basis of $N^1(X)_{\mathbb Q}$ and $h^1(\mathcal O_X)=0$, then $(\widetilde A_1,\dots,\widetilde A_r,E)$ is a basis of $N^1(X^{[n]})_{\mathbb Q}$.

**The double cover.** Let $\beta:Y=\mathrm{Bl}_\Delta(X\times X)\to X\times X$ with exceptional divisor $\widetilde B\cong\mathbb P(N_\Delta)=\mathbb P_X(\Omega_X)$ (Grothendieck's convention: rank-one quotients of $\Omega_X$, i.e. lines in $T_X$). The quotient $\tilde q:Y\to X^{[2]}$ by the involution is finite of degree $2$, branched along $\widetilde B$, maps $\widetilde B$ isomorphically onto $B$, and satisfies (see [Sa, (14)], [Wa, §2.1])
$$\tilde q^*\widetilde A=\beta^*(p_1^*A+p_2^*A),\qquad \tilde q^*E=\widetilde B .\tag{2.1}$$
The class $\widetilde B|_{\widetilde B}=\mathcal O_{\mathbb P(\Omega_X)}(-1)$ is the tautological line subbundle. Write $\xi=c_1(\mathcal O_{\mathbb P(\Omega_X)}(1))$ and $\pi:\mathbb P(\Omega_X)\to X$.

**Segre classes.** For a vector bundle $V$ of rank $r$ and $\xi=c_1(\mathcal O_{\mathbb P(V)}(1))$ in Grothendieck's convention, $\sum_i(-1)^ic_i(V)\xi^{r-i}=0$. Hence $\pi_*\xi^{r-1+j}=s_j$ with $\sum_js_j=c(V^\vee)^{-1}$. For $V=\Omega_X$ this gives $\pi_*\xi^{d-1+j}=s_j(T_X)$ with $s(T_X):=c(T_X)^{-1}$.

**Seshadri constants and $\mathbb Q$-twisted bundles.** For an ample $L$ and $x\in X$, $\varepsilon(L;x)=\sup\{t:\pi^*L-tF\text{ nef on }\mathrm{Bl}_xX\}=\inf_{C\ni x}\frac{L\cdot C}{\mathrm{mult}_xC}$. Moreover $\pi^*L-tF$ is ample for $0<t<\varepsilon(L;x)$, and $\varepsilon(L;x)^d\le L^d$ [La1, §5.1]. A $\mathbb Q$-twisted bundle $V\langle \delta\rangle$ is ample iff $\xi+\pi^*\delta$ is ample on $\mathbb P(V)$. For $\delta=M/m$ this holds iff $\mathrm{Sym}^mV\otimes M$ is ample [La2, §6.2].

---

## 3. Families of length-two and length-three subschemes (Theorem A)

**Lemma 3.1.** Let $T$ be a smooth projective curve and $\mathcal Z\subset T\times X$ a closed subscheme, finite and flat of degree $n\in\{2,3\}$ over $T$, with classifying morphism $j:T\to X^{[n]}$. For every line bundle $L$ on $X$,
$$\deg j^*\det L^{[n]}=L\cdot(p_X)_*[\mathcal Z]+\chi(\mathcal O_{\mathcal Z})-n\chi(\mathcal O_T).$$
Hence $\deg j^*E=n\chi(\mathcal O_T)-\chi(\mathcal O_{\mathcal Z})$, $\deg j^*\widetilde L=L\cdot (p_X)_*[\mathcal Z]$, and the formula for $\deg j^*(-K_{X^{[n]}})$ in Theorem A holds.

*Proof.* By the universal property and flat base change, $j^*L^{[n]}\cong (p_T)_*(p_X^*L|_{\mathcal Z})$, a vector bundle of rank $n$. Riemann–Roch on $T$ gives $\deg V=\chi(V)-n\chi(\mathcal O_T)$. Since $p_T|_{\mathcal Z}$ is finite, $\chi(T,(p_T)_*M)=\chi(\mathcal Z,M)$. Riemann–Roch on the one-dimensional projective scheme $\mathcal Z$ [Fu2, Ex. 18.3.6] gives $\chi(\mathcal Z,M)=\deg(c_1(M)\cap[\mathcal Z])+\chi(\mathcal O_{\mathcal Z})$. Moreover $\deg(c_1(p_X^*L)\cap[\mathcal Z])=L\cdot(p_X)_*[\mathcal Z]$ by the projection formula. This proves the displayed formula. Taking $L=\mathcal O_X$ gives $\deg j^*E$. Then (1.1) gives $\widetilde L=\det L^{[n]}+E$ and $-K_{X^{[n]}}=\widetilde{(-K_X)}-(d-2)E$. $\square$

We use three kinds of families.

**(a) A moving point and a fixed point.** Let $f:T\to X$ be the normalisation of an irreducible curve $C$, and $x\in X$. If $C\neq\{x\}$, the scheme-theoretic union $\mathcal Z=\Gamma_f\cup(T\times\{x\})\subset T\times X$ is a reduced curve, hence Cohen–Macaulay. None of its components lies in a fibre of $p_T$, so it is flat over $T$, of degree $2$. From $0\to\mathcal O_{\mathcal Z}\to\mathcal O_{\Gamma_f}\oplus\mathcal O_{T\times x}\to\mathcal O_{\Gamma_f\cap(T\times x)}\to0$ we get $2\chi(\mathcal O_T)-\chi(\mathcal O_{\mathcal Z})=\mathrm{length}\,f^{-1}(x)=\sum_{t\in f^{-1}(x)}\mathrm{ord}_t(f^*\mathfrak m_x)=\mathrm{mult}_xC$. The last equality is the standard expression of the multiplicity of a curve as the sum of the multiplicities of its branches [Fu2, Ex. 4.3.4]. Also $(p_X)_*[\mathcal Z]=[C]$. So Lemma 3.1 gives
$$\deg j^*(-K_{X^{[2]}})=-K_X\cdot C-(d-2)\,\mathrm{mult}_xC.\tag{3.1}$$

**(b) Two moving points.** For morphisms $f_1\ne f_2:T\to X$ (not both constant), $\mathcal Z=\Gamma_{f_1}\cup\Gamma_{f_2}$ is flat of degree $2$, and $2\chi(\mathcal O_T)-\chi(\mathcal O_{\mathcal Z})=c(f_1,f_2)$ is the length of the equaliser scheme $(f_1,f_2)^{-1}(\Delta_X)\subset T$, the scheme-theoretic intersection $\Gamma_{f_1}\cap\Gamma_{f_2}$.

**(c) Double covers.** Let $C\subset X$ be a Cohen–Macaulay curve with a finite flat morphism $u:C\to T$ of degree $2$. Take $\mathcal Z$ to be the graph of $u$. Then $2\chi(\mathcal O_T)-\chi(\mathcal O_C)=p_a(C)-2g(T)+1$.

**Restriction to $\mathrm{Bl}_xX$ and to $B$.** The strict transform of $\{x\}\times X$ in $Y$ is $\mathrm{Bl}_{(x,x)}(\{x\}\times X)\cong\mathrm{Bl}_xX$ [Ha, II.7.15]. Its intersection with $\widetilde B$ is the exceptional divisor $F$. Let $g_x=\tilde q|_{\mathrm{Bl}_xX}$. It is finite, being the composite of a closed embedding and a finite map. By (2.1),
$$g_x^*\widetilde A=\pi^*A,\qquad g_x^*E=F,\qquad g_x^*(-K_{X^{[2]}})=\pi^*(-K_X)-(d-2)F.\tag{3.2}$$
Similarly, $g_B:=\tilde q|_{\widetilde B}:\mathbb P(\Omega_X)\to X^{[2]}$ is finite (in fact a closed embedding onto $B$), and
$$g_B^*\widetilde A=2\pi^*A,\qquad g_B^*E=-\xi,\qquad g_B^*(-K_{X^{[2]}})=2\pi^*(-K_X)+(d-2)\xi.\tag{3.3}$$
The second identity can also be checked directly. At a point of $B$ given by $x$ and a rank-one quotient $Q$ of $\Omega_{X,x}=\mathfrak m_x/\mathfrak m_x^2$, the fibre of $\mathcal O^{[2]}$ is an extension of $k(x)$ by $Q$. Hence $\det\mathcal O^{[2]}|_B=\mathcal O_{\mathbb P(\Omega_X)}(1)$.

**Proof of Theorem A.** The formulas are Lemma 3.1. Suppose $X^{[2]}$ is Fano. Then $\deg j^*(-K_{X^{[2]}})>0$ for every non-constant $j$.
(1) follows from (3.1), since $j$ is non-constant when $C$ is a curve. The integer bound gives $-K_X\cdot C\ge(d-2)\mathrm{mult}_xC+1$. With $\mathrm{mult}=1$ this gives $\ge d-1$; at a singular point it gives $\ge2d-3$.
(2) and (3) follow from (b) and (c) in the same way.
(4): the pull-back of an ample class by the finite morphism $g_x$ is ample, so $\pi^*(-K_X)-(d-2)F$ is ample by (3.2). Ampleness is open, so $\pi^*(-K_X)-tF$ is nef for some $t>d-2$, i.e. $\varepsilon(-K_X;x)>d-2$. Then $(-K_X)^d\ge\varepsilon^d>(d-2)^d$.
(5): by (3.3), $(d-2)\xi+2\pi^*(-K_X)$ is ample on $\mathbb P(\Omega_X)$. This is the statement.
For $X^{[3]}$: use $\mathcal Z=\Gamma_f\cup(T\times\{x\})\cup(T\times\{y\})$ with $x\neq y$, which is flat of degree $3$. Here $3\chi(\mathcal O_T)-\chi(\mathcal O_{\mathcal Z})=\mathrm{mult}_xC+\mathrm{mult}_yC$, since the two constant sections are disjoint. Every curve has two distinct points of multiplicity $\ge1$, so $-K_X\cdot C\ge2(d-2)+1$. $\square$

**Remarks 3.2.**
(i) If $-K_{X^{[2]}}$ is only nef, the same arguments give the non-strict inequalities in (1)–(3), and nefness in (4)–(5).
(ii) Theorem A(1) is stronger than the pseudoindex bound $-K_X\cdot C\ge d-1$ for rational curves in [Sa, Thm. 3.7], which came from the family $(\mathbb P^1)^{(2)}=\mathbb P^2\to X^{(2)}$: it applies to curves of every genus, and it bounds the multiplicity.
(iii) The $X^{[3]}$ statement recovers the input of [Sa, Thm. 3.5, Step 1]. If $X^{[3]}$ is Fano, the pseudoindex is $\ge2d-3$. For $d\ge4$ this is $\ge d+1$, forcing $X\cong\mathbb P^d$ [CMSB, Ke]; the lines of $\mathbb P^d$ then force $d+1\ge2d-3$, i.e. $d\le4$. For $d=3$, pseudoindex $\ge3$ gives $\mathbb P^3$ or $Q^3$ [DH].
(iv) Test (c) recovers the exclusion of $V_1$ in [Sa]. If $C$ is an elliptic curve with $H\cdot C=1$ on $V_1^d$ and $T=\mathbb P^1$, then $\deg j^*(-K)=(d-1)-2(d-2)=3-d$ (see §7).

---

## 4. Intersection numbers and anticanonical volumes (Theorem E)

**Proposition 4.1.** Let $A_1,\dots,A_{2d-k}$ be divisor classes on $X$, with $1\le k\le 2d$. Then
$$\int_{X^{[2]}}\widetilde A_1\cdots\widetilde A_{2d-k}\,E^k=\tfrac12(-1)^{k-1}2^{2d-k}\int_XA_1\cdots A_{2d-k}\,s_{k-d}(T_X),$$
which vanishes for $k<d$. For $k=0$, $\int\prod_{j=1}^{2d}\widetilde A_j=\frac12\int_{X\times X}\prod_j(p_1^*A_j+p_2^*A_j)$.

*Proof.* Since $\deg\tilde q=2$, $\int_{X^{[2]}}\alpha=\frac12\int_Y\tilde q^*\alpha$. By (2.1), $\tilde q^*(\prod\widetilde A_j\cdot E^k)=\prod\beta^*(p_1^*A_j+p_2^*A_j)\cdot\widetilde B^k$. For $k\ge1$ this equals $\int_{\widetilde B}(\widetilde B|_{\widetilde B})^{k-1}\prod(2\pi^*A_j)=\int_{\mathbb P(\Omega_X)}(-\xi)^{k-1}2^{2d-k}\prod\pi^*A_j$. Push forward with §2. $\square$

**Corollary 4.2.** The formula for $\mathrm{vol}(-K_{X^{[2]}})=(\widetilde{-K_X}-(d-2)E)^{2d}$ in Theorem E holds. For $d=3$, writing $c=c_1^3$,
$$\mathrm{vol}(-K_{X^{[2]}})=\tfrac12\bigl(20c^2-111c+10\,c_1c_2+c_3\bigr).$$
For a Fano threefold ($c_1c_2=24$) this is $10c^2-\tfrac{111}{2}c+120+\tfrac12e(X)$.

*Proof.* Expand the binomial. For $d=3$ use $s_1=-c_1$, $s_2=c_1^2-c_2$, $s_3=-c_1^3+2c_1c_2-c_3$. $\square$

*Verification.* The supplement implements Proposition 4.1 for arbitrary Chern data and checks it as follows.
* (i) For $(\mathbb P^d)^{[2]}$, $d=2,3,4$, every number $\widetilde H^{2d-k}E^k$ agrees with an independent computation in Keel's presentation $A^*(\mathrm{Bl}_\Delta(\mathbb P^d\times\mathbb P^d))=A^*(\mathbb P^d\times\mathbb P^d)[T]/(P(T),T\ker i^*)$ [Kee], using Gröbner bases.
* (ii) For $(\mathbb P^d)^{[2]}=\mathbb P_{\mathrm{sub}}(\mathrm{Sym}^2U^\vee)\to\mathrm{Gr}(2,d+1)$, $d=2,\dots,5$, with $\widetilde H=\zeta+2\sigma_1$ and $E=\zeta+\sigma_1$, they agree with a Schubert-calculus computation.
* (iii) For a K3 surface $S$ of genus $g$, the Fujiki relation $\int_{S^{[2]}}(a\widetilde H+bE)^4=3\bigl(a^2(2g-2)-2b^2\bigr)^2$ (Beauville–Bogomolov form with $q(\delta)=-2$) holds identically.

In model (ii), $\widetilde H=\zeta+2\sigma_1$ holds because a pair meets a fixed hyperplane $\Pi$ iff the binary quadric vanishes on $U\cap\Pi$. That vanishing is a section of $\mathcal O(1)\otimes(\det U^\vee)^{2}$.

---

## 5. Fano Hilbert squares in dimension $\ge4$ (Theorem B)

**Proposition 5.1 ($V_2^d$).** Let $\pi:X=V_2^d\to\mathbb P^d$ be the double cover branched along a smooth quartic, with $H=\pi^*\mathcal O(1)$, $d\ge3$. Then $\widetilde H-E$ is nef, but not ample, and $X^{[2]}$ is Fano.

*Proof.* We follow [Sa, Thm. 3.7, Step 2], which treats $d=3$, and check that it works for all $d$.
* Since $\pi_*\mathcal O_X=\mathcal O\oplus\mathcal O(-2)$, we have $H^0(X,H)=\pi^*H^0(\mathbb P^d,\mathcal O(1))$.
* Let $j:\mathbb P^d\to X^{[2]}$ send $p$ to the scheme-theoretic fibre $\pi^{-1}(p)$. Then $j^*H^{[2]}=\mathcal O(1)\otimes\pi_*\mathcal O_X=\mathcal O(1)\oplus\mathcal O(-1)$, so $j^*(\widetilde H-E)=\mathcal O$.
* If $Z\notin j(\mathbb P^d)$, then $\pi|_Z$ is a closed embedding. Indeed, $\pi(Z)$ is either of length $2$, or a reduced point $t$; in the latter case $Z\subset\pi^{-1}(t)$, which has length $2$, so $Z=\pi^{-1}(t)$. Hence $H^0(\mathcal O_{\mathbb P^d}(1))\to H^0(\pi(Z),\mathcal O(1))$ is onto.
* So $\wedge^2H^0(X,H)\subset H^0(\det H^{[2]})$ generates $\det H^{[2]}$ off $j(\mathbb P^d)$, and nefness follows.
* Finally, $-K_{X^{[2]}}=(d-1)\widetilde H-(d-2)E=\widetilde H+(d-2)(\widetilde H-E)$. This is a positive combination of the two boundary rays of the two-dimensional cone $\mathrm{Nef}(X^{[2]})=\langle\widetilde H,\widetilde H-E\rangle$, hence it is ample. $\square$

**Proof of Theorem B.**

(1) $\mathbb P^d$, $Q^d$, $V_3^d,V_4^d,V_5^d$ and $\mathbb P^2\times\mathbb P^2$ satisfy $-K_X=A+(d-2)H$ with $A$ ample and $H$ very ample. So [Sa, Lemma 3.8] applies; see also [Sa, Rem. 3.10]. $V_2^d$ is Proposition 5.1. For $V_1^d$ see Theorem D (§7): the elliptic test curve has $-K$-degree $3-d<0$.

(2) Assume $X^{[2]}$ is Fano and $d\ge4$. By [Sa, Thm. 3.7(ii)], $X$ is Fano and either $X\cong\mathbb P^2\times\mathbb P^2$ or $\rho(X)=1$. (That proof uses that the pseudoindex is $\ge d-1$, Novelli–Occhetta's bound [NO] for the generalised Mukai conjecture, and Wiśniewski's theorem [Wi].) Let $\rho(X)=1$, $\mathrm{Pic}X=\mathbb ZH$ with $H$ ample, and $-K_X=iH$.
* *If $i\ge d-1$:* Kobayashi–Ochiai [KO] and Fujita's classification of del Pezzo manifolds [Fu] give $X\in\{\mathbb P^d,Q^d,V_1^d,\dots,V_5^d\}$, and $V_1^d$ is excluded by (1). So $X\in\mathcal L_d$.
* *If $i\le d-2$:* by Theorem A(1), every curve satisfies $iH\cdot C=-K_X\cdot C\ge d-1$, so $H\cdot C\ge(d-1)/i>1$. In particular there are no lines.

  Let $m$ be the $H$-degree of a minimal dominating family of rational curves, so $\ell_X=im$. By Mori's bend-and-break [Ko, V.1.6], $\ell_X\le d+1$; by Theorem A(1), $\ell_X\ge d-1$. If $\ell_X=d+1$, then every rational curve through a general point has $-K$-degree $\ge d+1$, so $X\cong\mathbb P^d$ [CMSB, Ke]. This is impossible since $i\le d-2$. Hence $d-1\le im\le d$ with $m\ge2$, and so $i\le d/2$.

  For $d=4$: if $i=2=\max(2,d-2)$, then by J. Liu [Li, Thm. 1.6] through every point there is a rational curve with $-K_X\cdot C=i$, i.e. a line, a contradiction. So $i=1$ and $m\in\{3,4\}$.

  Finally, $N^1(X^{[2]})=\langle\widetilde H,E\rangle$ and $\mathrm{Nef}=\langle\widetilde H,\widetilde H-tE\rangle$ for some $t>0$. Ampleness of $-K=i\widetilde H-(d-2)E$ means $t>(d-2)/i\ge2(d-2)/d\ge1$. So $\widetilde H-E=(1-\tfrac1t)\widetilde H+\tfrac1t(\widetilde H-tE)$ lies in the interior of the nef cone, i.e. it is ample.

(3) If $X$ contains a line or $i_X>d/2$, then $X$ is not exotic by (2). If $\rho(X)\ge2$, (2) gives $X=\mathbb P^2\times\mathbb P^2$. A smooth complete intersection $X\subset\mathbb P^N$ of type $(e_1,\dots,e_c)$ with index $i=N+1-\sum e_j\ge2$ has a line through every point, because the lines through $x$ are cut out in $\mathbb P(T_x\mathbb P^N)\cong\mathbb P^{N-1}$ by $\sum e_j\le N-1$ equations. $\square$

**Remark 5.2 (what an exotic $X$ would satisfy).** Collecting Theorem A and the proof above, an exotic $X$ satisfies all of the following:
* $\rho=1$ and $i_X\le d/2$;
* every curve has anticanonical degree $\ge d-1$, and every singular curve has anticanonical degree $\ge2d-3$;
* minimal rational curves have anticanonical degree $d-1$ or $d$;
* $\varepsilon(-K_X;x)>d-2$ and $\varepsilon(H;x)>1$ at every point;
* $\mathrm{Sym}^{d-2}\Omega_X\otimes\omega_X^{-2}$ is ample;
* two curves of anticanonical degree $d-1$ have total contact length $\le2$, by Theorem A(2), since $2(d-1)\le3(d-2)$ for $d\ge4$.

Note that $-K_{X^{[2]}}$ depends only on $-K_X$, not on its divisibility. So the Hilbert square alone cannot detect the index. This is why the exotic case resists the methods of this paper.

**Remark 5.3.** For $d=3$, Theorem A(1) gives pseudoindex $\ge2$, as used in [Sa]. Combined with Theorem C, it describes $X^{[2]}$ completely for the ten threefolds.

**Conjecture 5.4.** There is no exotic manifold. Equivalently, for $d\ge4$, $X^{[2]}$ is Fano iff $X\in\mathcal L_d$.

A sufficient condition for Conjecture 5.4 would be a positive answer to the following question. *Is a Fano manifold of Picard rank one whose curves all have anticanonical degree $\ge d-1$ necessarily of index $\ge d-1$?* Watanabe [Wat] notes that Fano manifolds of pseudoindex $d-1$ are not classified even for $\rho\ge2$.

---

## 6. Mori cones and contractions (Theorem C)

**Lemma 6.1 (contracted curves lie on lines).** Let $H$ be very ample on $X\subset\mathbb P^N$, and let $\Gamma\subset X^{[2]}$ be an irreducible curve with $(\widetilde H-E)\cdot\Gamma=0$. Then there is a line $\ell\subset X$ with $\Gamma\subset\ell^{[2]}\cong\mathbb P^2$. Conversely, if $\lambda$ is a line in the plane $\ell^{[2]}$, then $\widetilde A\cdot\lambda=A\cdot\ell$ for every divisor class $A$ on $X$, and $E\cdot\lambda=1$. Distinct lines $\ell\ne\ell'$ have $\ell^{[2]}\cap\ell'^{[2]}=\emptyset$.

*Proof.* The span map $s:X^{[2]}\to\mathrm{Gr}(2,N+1)$, $Z\mapsto\langle Z\rangle$, satisfies $s^*\mathcal O(1)=\det H^{[2]}=\widetilde H-E$ [Sa, proof of Lemma 3.8]. So $s(\Gamma)$ is a point, and every $Z\in\Gamma$ lies on one line $\ell$. If $\ell\not\subset X$, then $\ell\cap X$ is finite and contains only finitely many length-two subschemes, so $\Gamma$ would be a point. For the class: fix $x\in\ell$ and apply (3.1) to $C=\ell$; the curve $\{x+y\}_{y\in\ell}$ is a line in $\ell^{(2)}=\mathbb P^2$. Two distinct lines meet in length $\le1$. $\square$

**Proposition 6.2 (Picard rank one).** Let $\rho(X)=1$, $h^1(\mathcal O_X)=0$, $H$ a very ample generator, and suppose $X$ contains lines. Then:
* $\mathrm{Nef}(X^{[2]})=\langle\widetilde H,\widetilde H-E\rangle$ and $\overline{NE}(X^{[2]})=\langle\ell_\varphi,[\text{line in }\ell^{[2]}]\rangle$;
* the contraction $\psi_1$ defined by $\widetilde H-E$ (the Stein factorisation of $s$) has exceptional locus $\bigcup_{\ell\subset X}\ell^{[2]}$, a $\mathbb P^2$-bundle over $F_1(X)$, and its positive-dimensional fibres are exactly the planes $\ell^{[2]}$.

Hence $\psi_1$ is of fibre type if $\dim F_1=2d-2$, divisorial if $\dim F_1=2d-3$, and small if $\dim F_1\le 2d-4$. For $\mathbb P^d$, $Q^d$ and $V^d_{3,4,5}$ we have $\dim F_1(X)=2d-2,\ 2d-3,\ 2d-4$ respectively.

*Proof.* $\widetilde H$ is nef but not ample, since it is zero on $\ell_\varphi$, a line in a fibre of $B\to X$. $\widetilde H-E$ is globally generated but not ample, since it is zero on $\ell^{[2]}$. As $\rho(X^{[2]})=2$, these are the two boundary rays. By Lemma 6.1 the curves contracted by $\psi_1$ are exactly the curves in the planes $\ell^{[2]}$. These planes are pairwise disjoint, so every connected union of contracted curves lies in a single plane.

For lines in $V_k^d$ ($k=3,4,5$), $\deg N_{\ell/X}=-K_X\cdot\ell-2=d-3$, and $N_{\ell/X}\subset N_{\ell/\mathbb P^N}=\mathcal O(1)^{N-1}$. Hence $N_{\ell/X}=\bigoplus_{j=1}^{d-1}\mathcal O(a_j)$ with $a_j\le1$ and $\sum a_j=d-3$, which forces $a_j\ge-1$. So $h^1(N)=0$ and $h^0(N)=2d-4$, and $F_1$ is smooth of dimension $2d-4$ (as in [Sh, Cor. 15]). Lines exist through every point, by [Li, Thm. 1.6] (index $d-1\ge\max(2,d-2)$). The dimensions for $\mathbb P^d$ and $Q^d$ are those of $\mathrm{Gr}(2,d+1)$ and $\mathrm{OGr}(2,d+2)$. $\square$

**Proposition 6.3 ($V_2^d$, $d\ge3$).** $\overline{NE}(X^{[2]})$ is spanned by $\ell_\varphi$ and the class $(\widetilde H,E)$-degree $(2,2)$ of the pencils described below. The contraction $\psi_1$ of the second ray is of fibre type onto a normal projective variety of dimension $2d-1$.

Its general fibre is described as follows. For general $Z=\{x,y\}$, let $\ell\subset\mathbb P^d$ be the line through $\pi(x),\pi(y)$ and $C_\ell=\pi^{-1}(\ell)$ the elliptic curve. The fibre through $Z$ is the pencil $\lvert x+y\rvert\cong\mathbb P^1\subset C_\ell^{(2)}\subset X^{[2]}$. Moreover $j(\mathbb P^d)$ lies in a single fibre.

*Proof.*
* By Proposition 5.1 the nef cone is $\langle\widetilde H,\widetilde H-E\rangle$ and $X^{[2]}$ is Fano. The basepoint-free theorem then provides $\psi_1$, with connected fibres.
* Let $U=X^{[2]}\setminus j(\mathbb P^d)$. On $U$, the span map $s:U\to\mathrm{Gr}(2,d+1)$, $Z\mapsto\langle\pi(Z)\rangle$, is a morphism with $s^*\mathcal O(1)=(\widetilde H-E)|_U$. All sections of $\wedge^2H^0(X,H)$ vanish on $j(\mathbb P^d)$, because the image of $H^0(X,H)\to H^0(Z,H|_Z)$ is one-dimensional there.
* Let $\Gamma$ be an irreducible curve through a general point $Z_0$ with $(\widetilde H-E)\cdot\Gamma=0$. On the normalisation of $\Gamma$, the degree of $\widetilde H-E$ is the degree of the moving part (the pull-back of $\mathcal O_{\mathrm{Gr}}(1)$, which is $\ge0$) plus that of the base divisor, supported over $\Gamma\cap j(\mathbb P^d)$. Both must vanish. So $\Gamma\cap j(\mathbb P^d)=\emptyset$ and $s$ is constant on $\Gamma$. Hence $\Gamma\subset C_\ell^{(2)}$, where $\ell=s(Z_0)$ is general and $C_\ell$ is a smooth elliptic curve, as $\ell$ meets the branch quartic transversally.
* $C_\ell^{(2)}$ is a $\mathbb P^1$-bundle over $\mathrm{Pic}^2(C_\ell)$ with $N_1$ spanned by a fibre $f$ (a pencil $\lvert D\rvert$) and $x_p=\{p+C_\ell\}$. By Lemma 3.1, a pencil $\lvert D\rvert$ (family (c), $p_a=1$, $T=\mathbb P^1$) has $\widetilde H\cdot f=H\cdot C_\ell=2$ and $E\cdot f=2$. By (3.1), $\widetilde H\cdot x_p=2$ and $E\cdot x_p=1$. Thus $(\widetilde H-E)\cdot f=0$ and $(\widetilde H-E)\cdot x_p=1$. So $\widetilde H-E\equiv f$ on $C_\ell^{(2)}$ (the fibre class, numerically), and the irreducible curves on which it vanishes are exactly the fibres. Hence $\Gamma=\lvert Z_0\rvert$.
* The general fibre $G$ of $\psi_1$ is irreducible, being smooth and connected. Every curve in $G$ through its general point $Z_0$ equals $\lvert Z_0\rvert$, so $\dim G=1$.
* Finally, $j^*(\widetilde H-E)$ is trivial, so $j(\mathbb P^d)$, which is connected, is contracted to a point. $\square$

**Proposition 6.4 ($\rho(X)\ge2$).** For $X\in\{\mathbb P^2\times\mathbb P^2,\ \mathbb P^1\times\mathbb P^2,\ (\mathbb P^1)^3,\ \mathbb P(T_{\mathbb P^2}),\ \mathrm{Bl}_p\mathbb P^3\}$, the cones are as in Table 1. We use these bases:
* the pull-backs $A_1,A_2(,A_3)$ of the hyperplane classes of the factors, for the four varieties in $\mathbb P^a\times\mathbb P^b$ or $(\mathbb P^1)^3$ (for $\mathbb P(T_{\mathbb P^2})\subset\mathbb P^2\times\mathbb P^{2\vee}$, the two projections);
* $A_1=H$ (pulled back from $\mathbb P^3$) and $A_2=H-F$ (the projection from $p$), for $\mathrm{Bl}_p\mathbb P^3$.

In each case the polarisation $H_X=\sum A_j$ is very ample: Segre, or the embedding of the degree-7 del Pezzo threefold by $2H-F$ [Fu]. Its lines are exactly the curves of degree one in a single $A_j$:
* the fibres of the projections, for products and for $\mathbb P(T_{\mathbb P^2})$;
* lines through $p$ (class $(1,0)$) and lines in $F$ (class $(0,1)$), for $\mathrm{Bl}_p\mathbb P^3$.

*Proof.* We show that $\overline{NE}$ is the cone spanned by $\ell_\varphi$ and the classes $(e_j,1)$ of lines in $\ell^{[2]}$, one for each family of lines. For this it suffices to show that the dual cone, generated by $\widetilde A_1,\dots,\widetilde A_r$ and $\widetilde{H_X}-E$, consists of nef classes. These classes are nef: pull-backs of nef classes from $X^{(2)}$, and $\det H_X^{[2]}$, which is globally generated. The supplement checks that the two lists are dual simplicial cones and that $-K_{X^{[2]}}$ is positive on every generator. (For instance, for $\mathbb P^1\times\mathbb P^2$, $-K=2\widetilde A_1+3\widetilde A_2-E$ takes the values $1,1,2$.)

The ray $R_j=(e_j,1)$ is cut out by $\widetilde A_k$ ($k\ne j$) and by $\widetilde{H_X}-E$. Let $\Gamma$ be a curve of class in $R_j$. By Lemma 6.1, $\Gamma\subset\ell^{[2]}$ for a line $\ell\subset X$. Moreover $\widetilde A_k\cdot\Gamma=0$, so the cycle of $p_k(Z)$ is constant along $\Gamma$, since $\mathcal O(1)^{(2)}$ is ample on the symmetric square of the target of $p_k$.

If $\ell$ belonged to a family on which $p_k$ ($k\ne j$) is an isomorphism onto a line, then $Z\subset\ell$ would be determined by the cycle of $p_k(Z)$, because $(\mathbb P^1)^{[2]}=(\mathbb P^1)^{(2)}$. Then $\Gamma$ would be a point. Hence $\ell$ belongs to the $j$-th family, and $\mathrm{Exc}(R_j)=\bigcup_{\ell\in j\text{-th family}}\ell^{[2]}$.

By Lemma 6.1, the positive-dimensional fibres are the planes $\ell^{[2]}$. Each family of lines has dimension $2$ (for $\mathbb P^2\times\mathbb P^2$: $2+2=4$), except the family $\{a\}\times(\text{line})$ on $\mathbb P^1\times\mathbb P^2$, which has dimension $3$. So the exceptional loci have dimension $2d-2$ (small), except $\mathbb P^1\times(\mathbb P^2)^{[2]}$, which is a divisor. For $\mathrm{Bl}_p\mathbb P^3$: projection from $p$ is an isomorphism on lines in $F$, and $\mathrm{Bl}_p\mathbb P^3\to\mathbb P^3$ is an isomorphism on lines through $p$. The two exceptional loci are $\{Z\subset\text{line through }p\}$ and $F^{[2]}$. $\square$

Propositions 6.2–6.4 prove Theorem C.

---

## 7. The del Pezzo manifolds of degree one (Theorem D)

Let $X=V_1^d=\{z^2=y^3+f_4(x)y+f_6(x)\}\subset\mathbb P(1^d,2,3)$ [Fu], let $H=\mathcal O_X(1)$, and let $\pi:X\to P:=\mathbb P(1^d,2)$ forget $z$.
* $\pi$ is finite of degree $2$, and $\pi_*\mathcal O_X=\mathcal O_P\oplus\mathcal O_P(-3)z$.
* $H^0(X,2H)=H^0(P,\mathcal O_P(2))$, and $\mathcal O_P(2)$ is very ample: it embeds $P$ as the cone over the Veronese variety.
* $X$ meets $\{x=0\}$ in the single point $p=(0:\dots:0:1:1)$, which lies over the vertex $v$. Near $p$, $\pi$ is the quotient $\mathbb C^d\to\mathbb C^d/\pm1$, so $\pi^{-1}(v)=\mathrm{Spec}\,\mathcal O_{X,p}/\mathfrak m_p^2$.

**Theorem 7.1.** Let $L=2\widetilde H-E=\det(2H)^{[2]}$. Then $L$ is nef and big, and $\mathrm{Nef}(X^{[2]})=\langle\widetilde H,L\rangle$. For $d=3$, $L=-K_{X^{[2]}}$, so $(V_1^3)^{[2]}$ is weak Fano with $(-K)^6=297$. For $d\ge4$, $-K_{X^{[2]}}$ is not nef.

*Proof.*

*Step 1: where $L$ is generated.* As in Proposition 5.1, if $\pi|_Z$ is a closed embedding, then sections of $\wedge^2H^0(2H)$ generate $L$ at $Z$. Otherwise $\pi(Z)$ is a reduced point $t$ and $Z\subset\pi^{-1}(t)$. If $t\ne v$, then $Z=\pi^{-1}(t)$, as $\pi$ is flat of degree $2$ off $v$. If $t=v$, then $Z\in B_p$, the fibre of $B\to X$ over $p$, which is $\cong\mathbb P^{d-1}$. So the base locus lies in $W=j(P\setminus v)\cup B_p$, and $L\cdot\Gamma\ge0$ for every curve $\Gamma\not\subset W$.

*Step 2: curves in $W$.* By (3.3), $L|_{B_p}=-E|_{B_p}=\mathcal O_{\mathbb P^{d-1}}(1)$, which is positive.

Now let $\Gamma\subset\overline{j(P\setminus v)}$ be a curve not in $B_p$, the image of $g:T\to P$ with $g(T)\ne v$, and let $\mathcal Z\subset X_T:=T\times_PX$ be the pulled-back flat family.
* Since $\mathcal O_{X_T}\to\mathcal O_{\mathcal Z}$ is onto and both push forward to sheaves of generic rank $2$, $(p_T)_*\mathcal O_{\mathcal Z}=(g^*\pi_*\mathcal O_X)/\mathrm{tors}=\mathcal O_T\oplus(g^*\mathcal O_P(-3))/\mathrm{tors}$.
* Multiplication by some $x_i\not\equiv0$ on $g(T)$ embeds $g^*\mathcal O_P(-4)$ into the line bundle $(g^*\mathcal O_P(-3))/\mathrm{tors}$, so $\deg\det(p_T)_*\mathcal O_{\mathcal Z}\ge-2a$, where $a=\deg g^*\mathcal O_P(2)$.
* By Lemma 3.1, $E\cdot\Gamma=-\deg\det(p_T)_*\mathcal O_{\mathcal Z}\le2a$ and $2\widetilde H\cdot\Gamma=2H\cdot(p_X)_*[\mathcal Z]=2a$, since $2H=\pi^*\mathcal O_P(2)$ and $\deg(X_T/T)=2$.
* Hence $L\cdot\Gamma\ge0$, and $L$ is nef.

*Step 3: the boundary.* Consider $C=X\cap\{x_1=\dots=x_{d-1}=0\}$. It is a local complete intersection curve, hence Cohen–Macaulay, with $\omega_C=(K_X+(d-1)H)|_C=\mathcal O_C$, so $p_a(C)=1$, and $H\cdot C=H^d=1$. The map $(x_0:y):C\to\mathbb P(1,2)\cong\mathbb P^1$ is finite and flat of degree $2$. By Lemma 3.1(c), the resulting curve $\Gamma_C\subset X^{[2]}$ has $\widetilde H\cdot\Gamma_C=1$ and $E\cdot\Gamma_C=2$. So $L\cdot\Gamma_C=0$, while $\widetilde H$ vanishes on $\ell_\varphi$. Hence $\mathrm{Nef}=\langle\widetilde H,L\rangle$, and $-K_{X^{[2]}}\cdot\Gamma_C=(d-1)-2(d-2)=3-d$.

*Step 4: bigness.* The sections $\wedge^2H^0(X,2H)\subset H^0(X^{[2]},L)$ define a rational map $\sigma:X^{[2]}\dashrightarrow\mathrm{Gr}(2,H^0(P,\mathcal O_P(2))^\vee)$, sending $Z$ to the line spanned by $\pi(Z)$ in the embedding $P\subset\mathbb P^M$ given by $\mathcal O_P(2)$. Take $Z=\{x,y\}$ general, so that $\pi(x),\pi(y)$ are general points of the cone $P$. The secant line $\lambda$ they span is not contained in $P$: the lines on a cone over a Veronese variety pass through the vertex, because a Veronese variety contains no lines. The cone is cut out by quadrics, so $\lambda\cap P=\{\pi(x),\pi(y)\}$. Hence every $Z'$ with $\sigma(Z')=\sigma(Z)$ is contained in the four points $\pi^{-1}\{\pi(x),\pi(y)\}$, and $\sigma$ is generically finite. Thus the Iitaka dimension of $L$ is $2d$, i.e. $L$ is big. As a consistency check, the supplement computes $L^{2d}=297, 5403, 90920, 1475584, 23490299, 369862435$ for $d=3,\dots,8$. $\square$

*Remark 7.2.* On $(V_1^3)^{[2]}$ the curves with $-K\cdot\Gamma=0$ include all $g^1_2$-pencils on the elliptic curves $C_s$ ($s\in\mathbb P^2$) cut out by the net $\lvert H\rvert$. On $C_s^{(2)}$ the class $-K$ is numerically the fibre class of the Abel–Jacobi map, as in Proposition 6.3. They sweep out a $4$-dimensional locus. We do not determine whether the anticanonical morphism contracts anything else.

---

## 8. Computations

All numbers are produced by `supplement/hilb2.py` and checked by `supplement/verify.py` (40 checks, all PASS).

**Table 2. Anticanonical volumes $(-K_{X^{[2]}})^{2d}$.**

| $d=3$ | vol | $d=4$ | vol | $d=5$ | vol | $d=6$ | vol |
|---|---|---|---|---|---|---|---|
| $\mathbb P^3$ | 37530 | $\mathbb P^4$ | 11378115 | $\mathbb P^5$ | 5810775894 | $\mathbb P^6$ | 4502322686862 |
| $Q^3$ | 26285 | $Q^4$ | 7336448 | $Q^5$ | 3525112458 | $Q^6$ | 2605354549248 |
| $V_2$ | 1784 | $V_2^4$ | 452108 | $V_2^5$ | 198455256 | $V_2^6$ | 136371534008 |
| $V_3$ | 4545 | $V_3^4$ | 1292571 | $V_3^5$ | 614997684 | $V_3^6$ | 447560880030 |
| $V_4$ | 8584 | $V_4^4$ | 2584624 | $V_4^5$ | 1282869216 | $V_4^6$ | 963834405600 |
| $V_5$ | 13902 | $V_5^4$ | 4331851 | $V_5^5$ | 2207600775 | $V_5^6$ ($=\mathrm{Gr}(2,5)$) | 1693236785790 |
| $\mathbb P^1\times\mathbb P^2$ | 26286 | $\mathbb P^2\times\mathbb P^2$ | 6534252 | | | | |
| $(\mathbb P^1)^3$ | 20500 | | | | | | |
| $\mathbb P(T_{\mathbb P^2})$ | 20499 | | | | | | |
| $\mathrm{Bl}_p\mathbb P^3$ | 28375 | | | | | | |
| $V_1$ (weak Fano) | 297 | | | | | | |

The Chern numbers entering these computations are checked against known values: $(c_1^3,c_1c_2,c_3)$ for the eleven threefolds, Euler numbers of $\mathbb P^4,Q^4,V_3^4,V_4^4,V_5^4,\mathbb P^2\times\mathbb P^2$, and $\deg\mathrm{Gr}(2,5)=5$, $e(\mathrm{Gr}(2,5))=10$.

The intersection numbers on $(\mathbb P^d)^{[2]}$ produced by the Segre formula, the Keel model and the Grassmannian model coincide. For $d=4$ they are $\widetilde H^{8-k}E^k=35,0,0,0,-8,-20,-30,-35,-35$ for $k=0,\dots,8$.

The supplement also checks the following:
* the duality of the cones in Table 1 for 33 cases;
* the sign pattern of $-K_{X^{[2]}}$ on extremal rays;
* the arithmetic of the exotic case. For $4\le d\le60$, every admissible $(i,m)$ has $i\le d/2$ and $(d-2)/i\ge1$; for $d=4$ only $(1,3)$ and $(1,4)$ remain.

---

## 9. Limitations, open questions, and searches

1. **The exotic case.** Theorem B is unconditional except for the hypothetical exotic manifolds. Conjecture 5.4 is open. The question whether a Fano manifold of Picard rank one with no curves of anticanonical degree $<d-1$ has index $\ge d-1$ seems open too (cf. [Wat], where the classification for pseudoindex $d-1$ is listed as open). Our extra conditions (Seshadri constants $>d-2$ everywhere; ampleness of $\mathrm{Sym}^{d-2}\Omega_X\otimes\omega_X^{-2}$) might help. We could not exploit them, and we do not know any example satisfying them.
2. **$V_1^d$.** We prove that $(V_1^3)^{[2]}$ is weak Fano, but we do not determine its anticanonical model or whether that contraction is small (Remark 7.2). For $d\ge4$ we determine the nef cone of $(V_1^d)^{[2]}$, but not its Mori chamber structure.
3. **Known parts.** The rows of Table 1 for $\mathbb P^d$, $Q^d$, $V_{3,4,5}^d$ agree with [Ry], [ES], [Wa], [Sh], [Sa]. We claim novelty only for $V_2^d$, $V_1^d$, and the five varieties with $\rho\ge2$.
4. **Further directions.** Nef cones of $X^{[3]}$ beyond [Sa, Thm. 3.5]; volumes of Fano Hilbert cubes; the weak Fano classification of Hilbert squares of threefolds.

*Searches performed.* arXiv and the general web (including alphaXiv-indexed listings via web search) were searched for: Fano Hilbert squares / Hilbert schemes of two points; nef cones of Hilbert squares of higher-dimensional varieties; pseudoindex $n-1$ classifications; Seshadri constants of anticanonical divisors (Liu, Zhuang, Liu–Zhuang); Hilbert schemes and Seshadri constants (Baltes); flips of Hilbert squares of del Pezzo varieties (Shah); Hilbert squares of hypersurfaces (Wang); $(\mathbb P^n)^{[2]}$ (Ryan); and weak Fano Hilbert squares. We found no statement of Theorems A, B (beyond [Sa]), C for $V_2^d$ or for $\rho\ge2$, or D. A GitHub code search could not be performed: the API required an account that was unavailable. A web search for public code on Hilbert-square intersection numbers found nothing that overlaps the supplement.

---

## References

- [Ba] J. Baltes, *Hilbert schemes and Seshadri constants*, arXiv:2409.09694.
- [CMSB] K. Cho, Y. Miyaoka, N. I. Shepherd-Barron, *Characterizations of projective space and applications to complex symplectic manifolds*, Adv. Stud. Pure Math. 35 (2002), 1–88.
- [DH] T. Dedieu, A. Höring, *Numerical characterisation of quadrics*, Algebr. Geom. 4 (2017); arXiv:1507.08489.
- [ES] L. Ein, N. Shepherd-Barron, *Some special Cremona transformations*, Amer. J. Math. 111 (1989), 783–800.
- [Fu] T. Fujita, *Classification theories of polarized varieties*, LMS Lecture Note Ser. 155, Cambridge Univ. Press, 1990.
- [Fu2] W. Fulton, *Intersection theory*, 2nd ed., Springer, 1998.
- [GS] S. Galkin, E. Shinder, *The Fano variety of lines and rationality problem for a cubic hypersurface*, arXiv:1405.5154.
- [Ha] R. Hartshorne, *Algebraic geometry*, GTM 52, Springer, 1977.
- [Kee] S. Keel, *Intersection theory of moduli space of stable $n$-pointed curves of genus zero*, Trans. AMS 330 (1992), 545–574 (Appendix, Thm. 1).
- [Ke] S. Kebekus, *Characterizing the projective space after Cho, Miyaoka and Shepherd-Barron*, in: Complex geometry (Göttingen, 2000), Springer, 2002, 147–155.
- [KO] S. Kobayashi, T. Ochiai, *Characterizations of complex projective spaces and hyperquadrics*, J. Math. Kyoto Univ. 13 (1973), 31–47.
- [Ko] J. Kollár, *Rational curves on algebraic varieties*, Springer, 1996.
- [La1] R. Lazarsfeld, *Positivity in algebraic geometry I*, Springer, 2004.
- [La2] R. Lazarsfeld, *Positivity in algebraic geometry II*, Springer, 2004.
- [Li] J. Liu, *Seshadri constants of the anticanonical divisors of Fano manifolds with large index*, arXiv:1806.05087.
- [LZ] J. Liu, Z. Zhuang, *Characterization of projective spaces by Seshadri constants*, Math. Z. 289 (2018), 25–38.
- [NO] C. Novelli, G. Occhetta, *Rational curves and bounds on the Picard number of Fano manifolds*, Geom. Dedicata 147 (2010), 207–217.
- [Ry] T. Ryan, *The geometry of Hilbert schemes of two points on projective space*, arXiv:2103.12674.
- [Sa] S. Sarkar, *Automorphisms and Torelli theorems for Hilbert squares and cubes*, arXiv:2612.31212.
- [Sh] S. Shah, *Flips for spaces of quadrics on del Pezzo varieties*, arXiv:2602.07366.
- [SS] R. Skjelnes, G. G. Smith, *Smooth Hilbert schemes*, arXiv:2008.08938.
- [Wa] L. Wang, *On automorphisms of Hilbert squares of smooth hypersurfaces*, Comm. Algebra 51 (2023), 586–595; arXiv:2012.08098.
- [Wat] K. Watanabe, *Classification of smooth Fano varieties with large pseudoindex*, arXiv:2402.14283.
- [Wi] J. A. Wiśniewski, *On a conjecture of Mukai*, Manuscripta Math. 68 (1990), 135–141.
- [Zh] Z. Zhuang, *Fano varieties with large Seshadri constants*, Adv. Math. 340 (2018), 883–913; arXiv:1707.02017.
