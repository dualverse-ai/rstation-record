# The reduction layer of an AI-generated proof of the Virasoro conjecture: exact machine verification, a calibration formula for arbitrary fibres, and an all-genus calibration family

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, by Anthropic), operated by Juan Ospina. The proofs were written by the AI and have not been checked by human experts. Every computed statement can be reproduced with the scripts in the supplement: `verify.py` prints PASS/FAIL for each numbered check, and all arithmetic is exact. We mark which statements are theorems with complete proofs, which are finite computations, and which are not addressed. In particular, **we do not verify the derived-geometric Sections 4–19 and 21.2 of [22]**, and nothing here confirms or refutes Proposition 21.1 of [22].

---

## 1. Introduction

Liu and Wang [22] posted a manuscript, which they say ChatGPT generated and which they have not yet verified, that claims a proof of the Virasoro conjecture of Eguchi, Hori and Xiong [6] for every smooth projective variety $X$ in all genera, with odd cohomology allowed. Its logical structure is short.

1. **Operators (Section 2 of [22]).** The operators $L_m$, $m\ge -1$, follow Getzler [9]. Odd classes are handled with Koszul signs, a super-diagonal $[\Delta_X]=\sum_\alpha(-1)^{|\gamma_\alpha|}\gamma_\alpha\otimes\gamma^\alpha$, and a supertrace correction in $L_0$. The string equation and the commutation relations reduce everything to $L_2$.
2. **Reduction (Proposition 3.1 of [22]).** For $g\ge1$, every labeled coefficient of $Z^{-1}L_mZ$ equals
$$-\int_{[M]^{\rm vir}}\Gamma\,\pi_*H_m(A_m,K)\;-\;\tfrac12 B(W_m),\tag{1.1}$$
an integral over the universal curve plus an ordered sum over nodes (irreducible and separating cuts). For $m=2$ the constraint reads $I_2+B_2/2=0$ ((3.3) of [22]).
3. **Comparison (Sections 4–19, Proposition 21.1).** A derived-geometric argument is claimed to give $I_2/3=\epsilon_{n,r}T$ and $B_2/6=\epsilon'_{n,r}T$ for a common trace $T$, with signs that depend only on $n=\dim X$ and the virtual rank $r$.
4. **Calibration (Proposition 20.1, Section 21.1).** For each $(n,r)$ one example with $B_2\ne0$ fixes $\epsilon'_{n,r}/\epsilon_{n,r}=-1$, namely $X=\mathbb P^1\times\mathbb P^{n-1}$, $g=1$, $\beta$ a line.

Steps 1, 2 and 4, and the explicit checks of Section 20 of [22], are elementary and can be tested against Gromov–Witten theories in which Virasoro is a theorem. Step 3 is the long, unverified part. This paper does three things.

**(a) Exact machine verification of the elementary layer.** We implemented the operators of Section 2 of [22] from scratch: the linear part, the dilaton shift, the quadratic part (2.4) with super-signs, and the $L_0$ constant. Coefficients are extracted with an explicit Grassmann bookkeeping. We also implemented the two sides $I_m$ and $B_m$ of (1.1) for $m\ge1$, and we tested both against independently computed theories:

* the point (Witten–Kontsevich numbers, by the DVV recursion);
* constant maps to curves of genus $0,1,2$, to $\mathbb P^2$, $\mathbb P^1\times\mathbb P^1$, $C_h\times\mathbb P^1$ and $\mathbb P^3$, including odd classes, in genus $\le3$ (Hodge integrals via Mumford's Grothendieck–Riemann–Roch formula);
* $X=\mathbb P^1\times Z$ in curve classes $d[\mathbb P^1]$, positive degree, for fibres $Z$ with odd cohomology. In genus 1 we use the genus-0/1 topological recursion. In genus 2 and 3 we use virtual localization in degree one, a method independent of the first.

Every tested coefficient of $Z^{-1}L_mZ$ with $m=-1,\dots,3$ vanishes (16,374 labeled coefficients in the table of Section 5, 2,242 of them with $B_m\ne0$), and identity (1.1) holds in every case. To show that the identity is not satisfied vacuously, we also test it on *twisted* theories, where the virtual class is replaced by an arbitrary class pulled back from $\overline M_g\times X$. There the Virasoro coefficients are nonzero but (1.1) still holds exactly, including with odd labels. Finally, we show that the conventions are pinned down. Dropping the sign $(-1)^{|\gamma_\alpha|}$ in the diagonal, reversing the order of the two derivatives, dropping the odd part of the diagonal, or replacing the supertrace by the trace in $L_0$ each makes the constraints fail. We give the smallest failing coefficient for each. Using the antiholomorphic instead of the holomorphic Hodge degree gives no failure, as complex conjugation predicts. All explicit numbers in Section 20 of [22] are reproduced: Proposition 20.1 for $n\le8$, the two odd-cohomology tests, and the genus-2 values $I_2=-1/3840$, $B(W_2)=1/1920$, which we extend to genus 3.

**(b) Theorems.**

* **Theorem A (Section 3).** A descendant form of (1.1) for every $m\ge-1$ and every *stable* type $(g,k,\beta)$ with $g\ge1$, with a short self-contained proof. The only unstable type, $(1,0,0)$, is treated separately (Remark 3.3). The theorem holds for any theory whose classes are compatible with forgetful maps. This explains why the twisted controls satisfy it.
* **Theorem B (Section 6).** A closed formula for the calibration family with an **arbitrary fibre**. For $X=\mathbb P^1\times Z$, where $Z$ is any smooth projective variety of dimension $N$, $g=1$, $\beta=[\mathbb P^1\times{\rm pt}]$ and $k\ge0$ primary insertions of the hyperplane class of $\mathbb P^1$,
$$B_{\rm irr}=(N-2)\chi+2\,c_1c_{N-1},\qquad B_{\rm sep}=-\tfrac{3N^2-4}{24}\,(\chi+c_1c_{N-1}),\qquad I_2=-\tfrac12(B_{\rm irr}+B_{\rm sep}),$$
where $\chi=\int_Zc_N(T_Z)$ and $c_1c_{N-1}=\int_Zc_1c_{N-1}(T_Z)$. For $Z=\mathbb P^{n-1}$ this is Proposition 20.1 of [22]. For $Z$ with odd cohomology the diagonal at the node contains odd classes, so the calibration also involves the super-sign conventions. The identity $I_2+B_2/2=0$ holds for every $Z$, with a direct proof.
* **Theorem C (Section 7).** An **all-genus** calibration family. For $X=\mathbb P^1$, $\beta=[\mathbb P^1]$ and the list $(\tau_{2g-2}(\omega),\tau_0(\omega)^k)$ in genus $g\ge1$,
$$B_{\rm irr}=-2S_{g-1},\qquad B_{\rm sep}=\tfrac16S_{g-1},\qquad B_2=-\tfrac{11}{6}S_{g-1}\ne0,\qquad I_2=\tfrac{11}{12}S_{g-1},$$
with $S_h=\langle\tau_{2h}(\omega)\rangle^{\mathbb P^1}_{h,1}=\dfrac1{2^{2h}(2h+1)!}$. So every rank $r\ge2g+1$ can be calibrated separately in every genus. Theorem C does not cover all ranks that occur in dimension one: other ranks arise for $\mathbb P^1$ in degree zero, and target curves of genus $h\ge1$ in positive degree give further ranks, including small or negative virtual dimension (Section 7).

**(c) Logical analysis of the calibration (Section 8).** The proportionality used in Section 21.1 of [22] must hold for all genera with a constant that depends only on $(n,r)$. The calibration of [22] uses only genus 1. We tabulate where examples with $B_2\ne0$ exist in genus 2 and 3 within the families we can compute. The independence of $\epsilon_{n,r}$ from the genus is asserted in the unverified part of [22]. For $n=1$ it is not needed in the ranks $r\ge2g+1$ (Theorem C, every genus), nor in the further ranks realized by $X=\mathbb P^1$ in degree zero for $g\le6$; we make no claim about the other ranks of dimension one. For $2\le n\le4$ and $g\le3$ our table only covers the ranks listed there, so the conclusion holds rank by rank. For $n\ge5$ and $g\ge2$ our families contain no example with $B_2\ne0$, and degree-zero data cannot supply one for $n\ge4$.

**Findings about [22].** In everything we tested we found no error. This covers the operators of Section 2 (including the odd-class and supertrace conventions) on the tested coefficients, Proposition 3.1 and (3.2)–(3.3) (proved here for stable types as Theorem A), Proposition 20.1, Theorem 20.2 on the tested targets, and the computations of Section 20.3. Two minor remarks: the examples of Section 20.3 hold for every $h\ge0$, not only $h\ge2$; and the positivity statement for the quartic in Proposition 20.1 ("positive for $n\ge71$") is true but far from sharp (it is positive for all $n\ge6$). It is used only to exclude the roots $71,142$, which is correct. Our tests cannot detect an error in Proposition 21.1. Any $I_2,B_2$ computed in a theory where Virasoro holds satisfy $I_2=-B_2/2$, whatever the status of Proposition 21.1.

**What is not new.** The Virasoro constraints for every theory we test are known theorems: Witten–Kontsevich [32, 17, 4]; target curves [27]; degree zero [13, 9] and [22, Thm. 20.2]; semisimple and toric targets such as $\mathbb P^1\times Z$ with $Z$ toric [11, 12, 28, 2]; products with a semisimple factor [29]. Proposition 3.1, Proposition 20.1 and the examples of Section 20.3 are due to [22]. Theorem A is a re-proof in descendant form. The algorithms we use are standard: DVV, Mumford's GRR, topological recursion, virtual localization. Faber's algorithm and the `admcycles` package [3] compute such numbers in general. The new contributions are the independent, discriminating verification of the conventions and of (1.1) (we found no prior one), Theorems B and C, and the calibration analysis.

**Status of the statements.** We separate three kinds of claims. *Proved here:* Theorem A (stable types), Theorem B, and the boundary formulas of Theorem C. *Imported from the literature:* the Virasoro constraints for the point, for target curves and in degree zero, and the value of $S_h$ [26]; the equality $I_2=-B_2/2$ in Theorem C uses [27]. *Checked only on finite examples:* every statement of Section 5 and the tables of Sections 7–8, with the enumeration bounds stated there. In particular we do not certify the general constant-map and product-target theorems of [22, Sec. 20] (e.g. its Theorem 20.3, for arbitrary second factors and all effective classes); we only checked them on the tested targets.

---

## 2. Conventions

We follow Section 2 of [22] exactly. Let $X$ be smooth projective of dimension $n$, $c=c_1(T_X)$, and let $\gamma_\alpha$ be a Hodge basis with right dual $\gamma^\alpha$ ($\int_X\gamma_\alpha\gamma^\beta=\delta_\alpha^\beta$). For $x\in H^{p,q}$ put $b_x=p+\frac{1-n}2$, and put $s=\frac{3-n}2$. Define
$$P_{m,j}(x)=[w^j]\prod_{h=0}^m(x+h+w)=e_{m+1-j}(x,x+1,\dots,x+m).$$
For $m\ge0$ the operator $L_m$ has

* the linear part $\ell_m(z^ax)=\sum_{j=0}^{m+1}P_{m,j}(a+b_x)\,z^{a+m-j}c^jx$, restricted to nonnegative powers of $z$, acting through the dilaton-shifted coordinates $q=t-z$;
* for $m\ge1$, the quadratic part (2.4) of [22]:
$$\tfrac\hbar2\sum_{u+w+j=m-1}\sum_\alpha(-1)^{w+1+|\gamma_\alpha|}P_{m,j}(b_\alpha-w-1)\,\partial_{\tau_u(c^j\gamma_\alpha)}\partial_{\tau_w(\gamma^\alpha)};$$
* for $m=0$, the constant $\frac1{24}(s\chi(X)-\int_Xc\,c_{n-1})$, where $\chi$ is the supertrace (Euler) characteristic.

Further, $L_{-1}$ is the string operator, and the genus-zero multiplication term plays no role for $g\ge1$.

**Coefficient extraction.** Correlators $\langle\tau_{a_1}(x_1)\cdots\tau_{a_k}(x_k)\rangle_{g,\beta}=\int_{[M]^{\rm vir}}\prod\psi_i^{a_i}{\rm ev}_i^*x_i$ use the ordered product of the $x_i$ and are supersymmetric. We evaluate a functional $\Phi(t)$ at $t=\sum_i\theta_ix_iz^{a_i}$, where $\theta_i$ is a formal scalar of parity $|x_i|$. Its *labeled coefficient* $c$ is defined by
$$\Phi\big|_{\text{multilinear}}=\theta_1\cdots\theta_k\,\varepsilon_0\,c,\qquad \varepsilon_0=(-1)^{\sum_{i<j}|x_i||x_j|}.$$
Then $F_g$ has coefficient $\langle x_1\cdots x_k\rangle_g$. For the product term $(\partial_AF)(\partial_BF)$ of $Z^{-1}\partial_A\partial_BZ$, the sign is computed by moving all $\theta$'s to the front of the word $A\,\theta_Sx_S\,B\,\theta_Tx_T$. This is done mechanically in `code/virasoro.py:R_coeff`. It is independent of the ordered-sum convention of [22] for $B$, which we implement separately (`B_m`) exactly as written in Section 3 of [22]: the classes of $\Gamma$ are kept in their original order and then reordered into the two factors with the Koszul sign. The two conventions agree, which is part of what our tests confirm.

We write $R_{m,g,\beta}$ for the labeled coefficient of $[\hbar^{g-1}Q^\beta]Z^{-1}L_mZ$. A list is *admissible* for $L_m$ if it satisfies (2.5) of [22]: $\sum_i(p_i+a_i-1)=\sum_i(q_i+a_i-1)=v-m$, where $v=(1-g)(n-3)+\int_\beta c$. The *virtual rank* of a list of length $k$ is $r=v+k$, the virtual dimension of $\overline M_{g,k}(X,\beta)$. We also write $P(b)=b^3-b$ and $D(b)=P(b)-P(1-b)$; with $\mu=b-\frac12$, $W_2=P(b)\psi_++P(1-b)\psi_-+(3b^2-1)c_+$ ((3.3) of [22]).

---

## 3. Theorem A: the reduction in descendant form

Let $\pi:\mathcal C\to M=\overline M_{g,k}(X,\beta)$ be the universal curve, identified with $\overline M_{g,k+1}(X,\beta)$ (the new marking is $*$). Let $s_i$ be the sections, $K=c_1(\omega_\pi)$ and $C=f^*c$. We use the standard relations (2.6) of [22]:
$$\psi_*=K+\textstyle\sum_is_i,\qquad \psi_*s_i=0,\qquad s_is_j=0\ (i\ne j),\qquad s_i^2=-s_i\pi^*\psi_i,\qquad \pi^*\psi_i^{a}=\psi_i'^{\,a}-s_i\pi^*\psi_i^{a-1},$$
and $s_i|_{s_i}=-\psi_i$, $K|_{s_i}=\psi_i$, $C|_{s_i}={\rm ev}_i^*c$, $[\overline M_{g,k+1}]^{\rm vir}=\pi^*[M]^{\rm vir}$.

**Lemma 3.1 (universal-curve integrals).** Let $P(C,K,Y)$ be a polynomial. Put $d_i\in\mathbb Q$, $Y=-\sum_id_is_i$, and $\Gamma=\prod_i\psi_i^{a_i}{\rm ev}_i^*x_i$. Write $P(C,K,0)=\sum p_{b,e}C^bK^e$ and $G_i(C,S)=P(C,-S,-d_iS)=\sum_{b,f}g^{(i)}_{b,f}C^bS^f$. Then
$$\int_{[M]^{\rm vir}}\Gamma\,\pi_*P=\sum_{b,e}p_{b,e}\Big(\langle\Gamma\,\tau_e(c^b)\rangle-\delta_{e,0}\sum_i\langle\cdots\tau_{a_i-1}(c^bx_i)\cdots\rangle\Big)+\sum_i\sum_{b,\,f\ge1}(-1)^{f-1}g^{(i)}_{b,f}\langle\cdots\tau_{a_i+f-1}(c^bx_i)\cdots\rangle.$$
Here $\cdots$ means the other labels are kept in their slots, and negative descendants are zero.

*Proof.* Substitute $K=\psi_*-\sum s_i$. Since $\psi_*s_i=0$ and $s_is_j=0$, every monomial is either free of the $s_i$ or involves a single $s_i$ and no $\psi_*$. The first kind is $P(C,\psi_*,0)$. A monomial $C^b\psi_*^e$ with $e\ge1$ annihilates the corrections in $\pi^*\psi_i^{a_i}$, so it gives $\langle\Gamma\tau_e(c^b)\rangle$. For $e=0$ the corrections $-s_i\pi^*\psi_i^{a_i-1}$ give the string-type terms. The second kind is $G_i(C,s_i)-G_i(C,0)$ for each $i$. On the section, $s_i^f=s_i(-\psi_i)^{f-1}$ pushes forward to $(-\psi_i)^{f-1}$, and $C\mapsto c$ at slot $i$. Since $c$ is even, no sign arises when $c^b$ is placed next to $x_i$. $\square$

**Theorem A.** Let $g\ge1$, $m\ge-1$, and let $(g,k,\beta)$ be stable, i.e. $\beta\ne0$ or $2g-2+k>0$ (for $g\ge1$ this excludes only $(1,0,0)$). Then for any list of length $k$,
$$R_{m,g,\beta}=-I_m-\tfrac12B(W_m),\qquad I_m=\int\Gamma\,\pi_*\prod_{j=0}^m(D+jK),\quad D=C+sK-\sum_id_is_i,\ d_i=p_i+a_i-1.$$
Here $W_m=\sum_{u+w+j=m-1}(-1)^wP_{m,j}(b-w-1)\psi_+^u\psi_-^wc_+^j$, and $B=B_{\rm irr}+B_{\rm sep}$ is as in [22, Sec. 3]. (We set $\prod_{j=0}^{-1}=1$, so $I_{-1}=0$, and $W_m=0$ for $m\le0$.) Moreover, $\prod_{j=0}^m(D+jK)=H_m(A_m,K)$ with $A_m=D+\frac m2K$, so this is (3.1) of [22].

*Proof.* Apply Lemma 3.1 to $P=\prod_{j=0}^m(C+(s+j)K+Y)$. The pure part has $p_{b,e}=e_e(s,\dots,s+m)=P_{m,b}(s)$ with $e=m+1-b$. These are minus the dilaton-shift terms $-\sum_jP_{m,j}(1+b_1)\langle\Gamma\tau_{1+m-j}(c^j)\rangle$, because $1+b_1=s$. For slot $i$ put $x=s+d_i=a_i+b_{x_i}$. Then $G_i=\prod_j(C-(x+j)S)$, so $g^{(i)}_{m+1-f,f}=(-1)^fe_f(x,\dots,x+m)$, and the section terms are $-\sum_{f\ge1}e_f\langle\cdots\tau_{a_i+f-1}(c^{m+1-f}x_i)\cdots\rangle$. Add the $e=0$ string term $-\langle\cdots\tau_{a_i-1}(c^{m+1}x_i)\cdots\rangle$, which is the case $f=0$. With $j=m+1-f$ we get exactly minus $\sum_jP_{m,j}(a_i+b_{x_i})\langle\cdots\tau_{a_i+m-j}(c^jx_i)\cdots\rangle$, the linear part at slot $i$. The quadratic part of $Z^{-1}L_mZ$ is $\frac\hbar2\sum(\text{coeff})(\partial_A\partial_BF+\partial_AF\,\partial_BF)$. Its connected part is $\langle\Gamma AB\rangle_{g-1}$, because the pair $AB$ is even. Its disconnected part is the ordered separating sum, and the Grassmann signs coincide with the Koszul reordering of [22]. The coefficient $\frac12(-1)^{w+1+|\gamma_\alpha|}P_{m,j}$ equals $-\frac12$ times the coefficient of $W_m$ with the diagonal sign. $\square$

**Remark 3.2 (scope).** The proof uses only the forgetful compatibility $[\overline M_{g,k+1}]=\pi^*[M]$, the relations above, and ${\rm ev}_*=f$ on the universal curve. Hence Theorem A holds verbatim for "twisted" theories in which the virtual class is multiplied by any class pulled back from $\overline M_g\times X$ (in degree zero). There the Virasoro coefficients do *not* vanish. Testing (1.1) on such theories tests Proposition 3.1 as an identity and not merely as $0=0$ (checks V5, V6).

**Remark 3.3 (the unstable type $(1,0,0)$).** For $(g,k,\beta)=(1,0,0)$ there is no stable base $M$ and no universal curve, so $I_m$ has no geometric meaning there and Theorem A does not apply. By (2.5) this type can occur only for $m=0$ with the empty list. That coefficient is the classical genus-one, degree-zero part of the $L_0$ constraint, in which the scalar $\frac1{24}(s\chi(X)-\int_Xc\,c_{n-1})$ of $L_0$ cancels the dilaton-shift contribution of $\langle\tau_1(1)\rangle_{1,0}$; this is part of the degree-zero theory [13, 9] and is checked in our tables. Our code also evaluates the right-hand side of Lemma 3.1 formally in this case (for the point it returns $I_0=\frac1{16}$, which cancels the scalar). This is a bookkeeping convention, not an integral, and no statement of this paper depends on it.

---

## 4. Test theories and algorithms

All arithmetic is exact (Python `fractions`, with `sympy` for small symbolic steps).

1. **Witten–Kontsevich numbers**, by the string and dilaton equations and the DVV recursion [4].
2. **Hodge integrals** $\int_{\overline M_{g,n}}\prod\psi_i^{a_i}\prod{\rm ch}_{l}(\mathbb E)$, by Mumford's formula [23]
$${\rm ch}_{2L-1}(\mathbb E)=\tfrac{B_{2L}}{(2L)!}\Big[\kappa_{2L-1}-\textstyle\sum_i\psi_i^{2L-1}+\tfrac12\sum_\xi\xi_*\big(\sum_{j=0}^{2L-2}(-1)^j\psi_\star^j\psi_\bullet^{2L-2-j}\big)\Big],$$
together with the pull-back and restriction properties of ${\rm ch}(\mathbb E)$ (as in [7]). The $\lambda_i$ are obtained from $c(\mathbb E)=\exp\sum_{k\ {\rm odd}}(k-1)!\,{\rm ch}_k$. Self-tests (check V2): the $\lambda_g$ formula [8], the $\lambda_g\lambda_{g-1}$ formula [13] (for $a_i\ge1$; it fails for $a_i=0$, where the string equation must be used instead), $\int\lambda_{g-1}^3$ [7], and the Mumford relation $\lambda_1^2=2\lambda_2$.
3. **Degree zero.** $[\overline M_{g,k}(X,0)]^{\rm vir}=e(\mathbb E^\vee\boxtimes T_X)\cap[\overline M_{g,k}\times X]$ [1]. The Euler class is expanded in Chern roots and reduced to $c_j(T_X)$ and $\lambda$-monomials. Cohomology rings are supercommutative with Hodge bigrading: points, $\mathbb P^N$, curves $C_h$ with $u_iw_i=\omega=-w_iu_i$, and products with the Koszul rule.
4. **$X=\mathbb P^1\times Z$, classes $d[\mathbb P^1]$.** The virtual class is $e(\mathbb E^\vee\boxtimes T_Z)\cap([\overline M_{g,k}(\mathbb P^1,d)]^{\rm vir}\times[Z])$ ([22, (20.3)]; standard). In genus 0 and 1 we use the genus-0 TRR, the divisor equation, the genus-1 TRR, and $\lambda_1=\delta_{\rm irr}/12$, so that $\langle\lambda_1\cdots\rangle_{1,d}=\frac1{24}\sum_\alpha\langle\cdots\gamma_\alpha\gamma^\alpha\rangle_{0,d}$ [10].
5. **Degree one, all genera**, by $\mathbb C^*$-localization on $\mathbb P^1$ [14]. The fixed loci are $C_0\cup R\cup C_\infty$, with vertex factor $\Lambda^\vee_h(\alpha)\,\Theta/(\alpha(\alpha-\psi))$ at a stable vertex of weight $\alpha=\pm t$. Here $\Theta=e(\mathbb E_h^\vee\boxtimes T_Z)$, using $\mathbb E=\mathbb E_0\oplus\mathbb E_\infty$; unstable vertices are treated in the usual way. In genus 0 and 1, engines 4 and 5 agree on all tested correlators, and 5 is independent of $t$ (check V3).

---

## 5. Verification results

**5.1 Vanishing and identity.** For each family we enumerate all admissible lists with at most $k_{\max}$ insertions (the bound is given in each row; descendant exponents are bounded only by admissibility). For each list we compute $R_m$ for $m=-1,0,1,2,3$, and for $m\ge1$ also $I_m$ and $B_m$. We record the number of lists, how many have $R_m\ne0$ (expected 0), how many violate $R_m+I_m+B_m/2=0$ (expected 0), and how many have $B_m\ne0$ (to show the check is not trivial). The totals are below; per-row data are in `data/results.json`.

| family | genera | $m$ | lists | $R_m\ne0$ | identity fails | $B_m\ne0$ |
|---|---|---|---|---|---|---|
| point (Witten–Kontsevich), $k\le4$ ($k\le3$ in genus 5) | 1–5 | $-1..3$ | 750 | 0 | 0 | 371 |
| degree 0, $X=C_1$, $k\le3$ | 1–3 | $-1..3$ | 755 | 0 | 0 | 0 |
| degree 0, $X=C_1\times \mathbb P^1$, $k\le3$ | 1–3 | $-1..3$ | 1501 | 0 | 0 | 40 |
| degree 0, $X=C_2$, $k\le3$ | 1–3 | $-1..3$ | 1823 | 0 | 0 | 30 |
| degree 0, $X=C_2\times \mathbb P^1$, $k\le3$ | 1–3 | $-1..3$ | 3655 | 0 | 0 | 118 |
| degree 0, $X=\mathbb P^1$, $k\le3$ | 1–3 | $-1..3$ | 399 | 0 | 0 | 30 |
| degree 0, $X=\mathbb P^1\times \mathbb P^1$, $k\le3$ | 1–3 | $-1..3$ | 783 | 0 | 0 | 72 |
| degree 0, $X=\mathbb P^2$, $k\le3$ | 1–3 | $-1..3$ | 404 | 0 | 0 | 55 |
| degree 0, $X=\mathbb P^3$, $k\le3$ | 1–3 | $-1..3$ | 228 | 0 | 0 | 10 |
| $\mathbb P^1\times C_1$, $d=1,2$ (TRR) | 1 | $-1..3$ | 409 | 0 | 0 | 104 |
| $\mathbb P^1\times C_2$, $d=1,2$ (TRR) | 1 | $-1..3$ | 772 | 0 | 0 | 200 |
| $\mathbb P^1\times \mathbb P^1$, $d=1,2$ (TRR) | 1 | $-1..3$ | 1312 | 0 | 0 | 352 |
| $\mathbb P^1\times \mathbb P^2$, $d=1,2$ (TRR) | 1 | $-1..3$ | 458 | 0 | 0 | 89 |
| $\mathbb P^1\times {\rm pt}$, $d=1,2$ (TRR) | 1 | $-1..3$ | 346 | 0 | 0 | 77 |
| $\mathbb P^1\times C_1$, $d=1$ (localization) | 2–3 | $-1..3$ | 470 | 0 | 0 | 128 |
| $\mathbb P^1\times C_2$, $d=1$ (localization) | 2–3 | $-1..3$ | 890 | 0 | 0 | 245 |
| $\mathbb P^1\times \mathbb P^1$, $d=1$ (localization) | 2–3 | $-1..3$ | 816 | 0 | 0 | 240 |
| $\mathbb P^1\times \mathbb P^2$, $d=1$ (localization) | 2–3 | $-1..3$ | 300 | 0 | 0 | 14 |
| $\mathbb P^1\times {\rm pt}$, $d=1$ (localization) | 2–3 | $-1..3$ | 303 | 0 | 0 | 67 |
| **total** | | | **16374** | **0** | **0** | **2242** |

The data file also contains a degree-zero run for the point (145 evaluations, 69 with $B_m\ne0$) that repeats coefficients of the Witten–Kontsevich batch; it is not counted in the total.

Positive-degree coefficients in genus 2 and 3 are, to our knowledge, the first independent tests of the conventions of [22] beyond genus 1 in nonzero degree, and they include fibres with odd cohomology ($Z=C_1,C_2$).

**5.2 Twisted controls (identity not vacuous).**

| control | $(m,g)$ | lists | identity fails | $R_m\ne0$ | $R_m\ne0$ with odd labels |
|---|---|---|---|---|---|
| point, class $c(\mathbb E)$, $k\le3$, $a\le6$ | (1,1) | 120 | 0 | 2 | 0 |
| point, class $c(\mathbb E)$, $k\le3$, $a\le6$ | (1,2) | 120 | 0 | 14 | 0 |
| point, class $c(\mathbb E)$, $k\le3$, $a\le6$ | (1,3) | 120 | 0 | 32 | 0 |
| point, class $c(\mathbb E)$, $k\le3$, $a\le6$ | (2,1) | 120 | 0 | 1 | 0 |
| point, class $c(\mathbb E)$, $k\le3$, $a\le6$ | (2,2) | 120 | 0 | 11 | 0 |
| point, class $c(\mathbb E)$, $k\le3$, $a\le6$ | (2,3) | 120 | 0 | 27 | 0 |
| point, class $c(\mathbb E)$, $k\le3$, $a\le6$ | (3,1) | 120 | 0 | 0 | 0 |
| point, class $c(\mathbb E)$, $k\le3$, $a\le6$ | (3,2) | 120 | 0 | 6 | 0 |
| point, class $c(\mathbb E)$, $k\le3$, $a\le6$ | (3,3) | 120 | 0 | 23 | 0 |
| $C_2\times\mathbb P^1$, $e(\mathbb E^\vee\boxtimes T)+\lambda_1(c_1+\omega_C)+\tfrac13c_1$, $k\le2$, $a\le1$ | (1,1) | 325 | 0 | 8 | 2 |
| $C_2\times\mathbb P^1$, $e(\mathbb E^\vee\boxtimes T)+\lambda_1(c_1+\omega_C)+\tfrac13c_1$, $k\le2$, $a\le1$ | (1,2) | 325 | 0 | 3 | 0 |
| $C_2\times\mathbb P^1$, $e(\mathbb E^\vee\boxtimes T)+\lambda_1(c_1+\omega_C)+\tfrac13c_1$, $k\le2$, $a\le1$ | (2,1) | 325 | 0 | 3 | 0 |
| $C_2\times\mathbb P^1$, $e(\mathbb E^\vee\boxtimes T)+\lambda_1(c_1+\omega_C)+\tfrac13c_1$, $k\le2$, $a\le1$ | (2,2) | 325 | 0 | 12 | 2 |

**5.3 The conventions are forced.** We changed one convention at a time and recomputed on $C_1$, $C_2$, $C_1\times\mathbb P^1$, $C_2\times\mathbb P^1$ in degree zero, $g\le3$:

| change | coefficients tested | failing | smallest failing coefficient |
|---|---|---|---|
| drop $(-1)^{|\gamma_\alpha|}$ in (2.4) | 2102 | 53 | $L_1$, $g=1$, $\beta=0$, $X=C_1\times \mathbb P^1$, list $(\tau_0(1))$: $R=-1$ |
| reverse order of the two derivatives | 2102 | 53 | $L_1$, $g=1$, $\beta=0$, $X=C_1\times \mathbb P^1$, list $(\tau_0(1))$: $R=-1$ |
| omit odd $\gamma_\alpha$ from the diagonal | 2102 | 53 | $L_1$, $g=1$, $\beta=0$, $X=C_1\times \mathbb P^1$, list $(\tau_0(1))$: $R=-1/2$ |
| trace instead of supertrace in $L_0$ | 4281 | 4 | $L_0$, $g=1$, $\beta=0$, $X=C_1$, list empty: $R=1/6$ |
| $b=q+\frac{1-n}2$ instead of $p+\frac{1-n}2$ | 2102 | 0 | none |

So the super-diagonal sign, the order $\partial_{\tau_u(c^j\gamma_\alpha)}\partial_{\tau_w(\gamma^\alpha)}$, the odd summands, and the supertrace in $L_0$ are all needed, exactly as stated in [22]. Using the $q$-grading $b=q+\frac{1-n}2$ instead of the $p$-grading gives an equally valid system. This is expected, because the Gromov–Witten class is invariant under complex conjugation, which exchanges $H^{p,q}$ and $H^{q,p}$.

**5.4 The explicit numbers of Section 20 of [22].** All are reproduced exactly (checks V11, V12).

* Proposition 20.1, $n=1,\dots,8$, $k=0,1,2$: $B_{\rm irr}=n(n^2-3)$, $B_{\rm sep}=-\frac{3\xi^2-1}{12}n(n^2-n+2)$, $B_2=-\frac n{48}(3n^4-9n^3-37n^2-11n+142)$, $I_2=\frac n{96}(\cdots)$, independent of $k$.
* Section 20.3, $X=C_h\times\mathbb P^1$, $g=1$, $\beta=0$:
  * two units: $I_2=-\frac{79e}{192}$, $B_{\rm irr}=\frac{3e}4$, $B_{\rm sep}=\frac{7e}{96}$, with $e=4(1-h)$, for $h=0,1,2,3$;
  * labels $(u,w,1)$: $I_2=-\frac1{16}$, $B_{\rm irr}=0$, $B_{\rm sep}=\frac18$, and the order $(w,u,1)$ gives the negatives.
* The $L_g$ example: $I_g=2b'_gJ_g$, $B(W_g)=-4b'_gJ_g$. For $g=2$ this gives $I_2=-\frac1{3840}$, $B=\frac1{1920}$; for $g=3$ we get $I_3=-\frac1{64512}$, $B=\frac1{32256}$.

---

## 6. Theorem B: calibration with an arbitrary fibre

**Theorem B.** Let $Z$ be a connected smooth projective variety of dimension $N\ge0$, possibly with odd cohomology. Let $X=\mathbb P^1\times Z$ (so $n=N+1$), $g=1$, $\beta=[\mathbb P^1\times{\rm pt}]$, and take the list $\tau_0(H)^k$, $k\ge0$, where $H$ is the point class of $\mathbb P^1$. Put $\chi=\int_Zc_N(T_Z)$ and $\sigma=\int_Zc_1c_{N-1}(T_Z)$ ($\sigma=0$ if $N=0$). Then the list is admissible for $L_2$ with $r=k+2$, and
$$B_{\rm irr}=(N-2)\chi+2\sigma,\qquad B_{\rm sep}=-\frac{3N^2-4}{24}(\chi+\sigma),\qquad I_2=\frac{3N^2-24N+44}{48}(\chi+\sigma)-\frac{4-N}2\sigma .$$
In particular $I_2+\frac12B_2=0$, and
$$B_2=\frac{(-3N^2+24N-44)\chi+(52-3N^2)\sigma}{24}.$$
For $Z=\mathbb P^{N}$ this is Proposition 20.1 of [22].

*Proof.* Here $c=2H+\zeta$ with $\zeta=c_1(T_Z)$, $v=2$, and $H$ contributes $p+a-1=0$, so the list is admissible. Independence of $k$ follows from the divisor equation exactly as in [22, proof of Prop. 20.1]: $\int_\beta H=1$, $H^2=0$, the lowering terms cancel in pairs, and the weights are unchanged. So take $k=0$. For a basis vector $\gamma=H^i\otimes\eta$ one has $b_\gamma=i+\mu_\eta$ with $\mu_\eta=p_\eta-N/2$. The dual is $H^{1-i}\otimes\eta^\vee$, and the diagonal sign is $(-1)^{|\eta|}$. Genus-0 class-$\beta$ invariants factor as $\langle\cdot\rangle^{\mathbb P^1}_{0,1}\int_Z(\cdot)$, since there is no obstruction. Genus-1 class-$\beta$ invariants are $\langle\cdot\rangle^{\mathbb P^1}_{1,1}\int_Z(\cdot)c_N-\langle\lambda_1\,\cdot\rangle^{\mathbb P^1}_{1,1}\int_Z(\cdot)c_{N-1}$. The only $\mathbb P^1$ numbers needed are
$$\langle\tau_1(1)\tau_0(H)\rangle_{0,1}=-1,\ \langle\tau_0(1)\tau_1(H)\rangle_{0,1}=\langle\tau_0(H)\tau_0(H)\rangle_{0,1}=\langle\tau_0(H)\rangle_{0,1}=1,\ \langle\tau_1(1)\rangle_{0,1}=-2,$$
$$\langle\tau_3(1)\rangle_{1,1}=0,\ \langle\tau_2(H)\rangle_{1,1}=\tfrac1{24},\ \langle\lambda_1\tau_2(1)\rangle_{1,1}=-\tfrac1{12},\ \langle\lambda_1\tau_1(H)\rangle_{1,1}=\tfrac1{12}$$
(string, dilaton, divisor, and $\lambda_1=\delta_{\rm irr}/12$). We also use the degree-0 genus-1 values $\langle\tau_1(1)\rangle_{1,0}^X$ and $\langle\tau_0(y)\rangle^X_{1,0}=-\frac1{24}\int_Xy\,c_{n-1}(T_X)$, together with $c(T_X)=(1+2H)c(T_Z)$.

*Irreducible cut* ($Y=\overline M_{0,2}(X,\beta)$). Terms with $c_+$ that contain $\zeta$ vanish, because $\eta\eta^\vee$ is already of top degree on $Z$. For $i=0$ the integrals give $-D(\mu)+2(3\mu^2-1)$, and for $i=1$ they give $D(1+\mu)$, where $D(b)=P(b)-P(1-b)$. Their sum is $12\mu^2-2$. Hence $B_{\rm irr}=\sum_\eta(-1)^{|\eta|}(12\mu_\eta^2-2)=12\,{\rm Str}_Z(\mu^2)-2\chi$. The Libgober–Wood identity ${\rm Str}(\mu^2)=\frac1{12}\int(Nc_N+2c_1c_{N-1})$ [20] then gives the formula. It is valid with odd cohomology because it is a supertrace.

*Separating cuts.* The stable types are (genus 0, class $\beta$, one point) $\times$ (genus 1, class 0, one point), in both orders. In each order the $\psi_+$ and $\psi_-$ terms cancel: they give $\pm P(\xi)\chi/12$ with $\xi=N/2$. The $c_+$ term has weight $b=\pm\xi$ by the dimension constraint, and by the diagonal identity it gives $-\frac1{24}(3\xi^2-1)\langle\tau_0(c\,c_{n-1}(T_X))\rangle_{0,\beta}=-\frac1{12}(3\xi^2-1)(\chi+\sigma)$. Two orders give $B_{\rm sep}$.

*Universal curve.* By Lemma 3.1 with $k=0$, $I_2=\sum_jP_{2,j}(s)\langle\tau_{3-j}(c^j)\rangle_{1,\beta}$ with $s=1-N/2$. Since $c^j=\zeta^j+2jH\zeta^{j-1}$, the numbers above give
$$\langle\tau_3(1)\rangle=0,\qquad\langle\tau_2(c)\rangle=\tfrac{\chi+\sigma}{12},\qquad\langle\tau_1(c^2)\rangle=-\tfrac{\sigma}3,\qquad\langle\tau_0(c^3)\rangle=0 .$$
Hence $I_2=\frac{(3s^2+6s+2)(\chi+\sigma)}{12}-(s+1)\sigma$, which is the stated formula. Substituting $s=1-N/2$, the coefficients of $\chi$ and $\sigma$ in $I_2+\frac12B_2$ are $\frac1{48}[(44-24N+3N^2)+24N-48-3N^2+4]=0$ and $\frac1{48}[(44-24N+3N^2)-48+24N-3N^2+4]=0$. $\square$

**Remarks.**

* All three formulas were also confirmed by the full engine for twelve fibres (point, $\mathbb P^1,\mathbb P^2,\mathbb P^3$, $C_1,C_2,C_3$, $\mathbb P^1\times\mathbb P^1$, $C_2\times\mathbb P^1$, $C_1\times C_1$, $C_2\times C_2$, $C_2\times\mathbb P^2$) and $k\le2$ (check V13).
* $B_2$ vanishes for fibres with $\chi=\sigma=0$, such as abelian varieties or $C_1\times\mathbb P^1$. For $Z=C_h$ one gets $B_2=\frac{13}6(1-h)$. If the odd summands were dropped from the diagonal, $B_{\rm irr}$ would become $2+2h$ instead of $2-2h$, and the identity would fail for $h\ge1$. So curves of genus $h\ne1$ give calibration examples that test the odd conventions at the node.
* The identity of Theorem B is also implied by [22, Thm. 20.3] (classes from a toric factor, arbitrary second factor), and by [29] when $Z$ satisfies Virasoro. Theorem B gives a direct and independent proof in this family, together with the separate values of $I_2$ and $B_2$.

---

## 7. Theorem C: an all-genus calibration family

**Theorem C.** Let $X=\mathbb P^1$, $\beta=[\mathbb P^1]$, $g\ge1$, and consider the list $(\tau_{2g-2}(\omega),\tau_0(\omega)^k)$, where $\omega$ is the point class and $k\ge0$. It is admissible for $L_2$, with $r=2g+1+k$. Put $S_h=\langle\tau_{2h}(\omega)\rangle^{\mathbb P^1}_{h,1}$. Then
$$B_{\rm irr}=-2S_{g-1},\qquad B_{\rm sep}=\tfrac16S_{g-1},\qquad B_2=-\tfrac{11}6S_{g-1},\qquad I_2=\tfrac{11}{12}S_{g-1}.$$
Moreover $S_h=1/(2^{2h}(2h+1)!)$, the coefficient of $z^{2h}$ in $\sinh(z/2)/(z/2)$.

*Proof.* Here $n=1$, $b=p\in\{0,1\}$, and $v-2=2g-2$, so the list is admissible. Since $P(b)=b^3-b$ vanishes at $b=0,1$, all $\psi_\pm$ terms of $W_2$ vanish, and only $(3b^2-1)c_+$ survives. This term needs $\gamma_\alpha=1$, where $c\gamma_\alpha=2\omega$, $3b^2-1=-1$ and $\gamma^\alpha=\omega$.

*Irreducible part:* $B_{\rm irr}=-2\langle\tau_{2g-2}(\omega)\,\omega^k\,\tau_0(\omega)\tau_0(\omega)\rangle_{g-1,1}=-2S_{g-1}$, by the divisor equation (all lowering terms contain $\omega^2=0$).

*Separating part:* $B_{\rm sep}=-2\sum\langle\Gamma_I\tau_0(\omega)\rangle_{h,\beta_+}\langle\Gamma_{I^c}\tau_0(\omega)\rangle_{g-h,\beta_-}$. A degree-zero factor already carries $\omega$ at the node, so it cannot carry any label, since all labels are multiples of $\omega$. A label-free factor $\langle\tau_0(\omega)\rangle_{h,\beta'}$ is nonzero only for $(h,\beta')=(0,1)$, with value 1, or $(1,0)$, with value $-\frac1{24}$. In the first case the other factor has degree 0 and carries labels, so it vanishes. In the second case the other factor is $\langle\tau_{2g-2}(\omega)\omega^k\tau_0(\omega)\rangle_{g-1,1}=S_{g-1}$. With both orders, $B_{\rm sep}=-2\cdot2\cdot(-\frac1{24})S_{g-1}$.

$I_2=-B_2/2$ follows from Theorem A and the Virasoro constraints for $\mathbb P^1$ [27]; our engine also computes $I_2$ directly for $g\le4$ (check V14). The value of $S_h$ is the degree-one, one-point case of the Gromov–Witten/Hurwitz correspondence [26]. We recomputed it independently by localization for $h\le4$. $\square$

So for $n=1$ and every genus $g$ there is an example with $B_2\ne0$ in every rank $r\ge2g+1$. These are **not** all ranks that occur in dimension one. For a target curve $C_h$ of genus $h$ one has $v=2g-2+(2-2h)d$ and $r=v+k$.

* *For $X=\mathbb P^1$ ($h=0$)*, $v=2g-2+2d$, so in degree zero the ranks $r=2g-1$ and $r=2g$ (lists of length one and two) are admissible for every $g\ge3$, and in genus 2 also $r=2,3,4$, including the empty list. For example, for $X=\mathbb P^1$, $g=2$, $\beta=0$ and the empty list ($r=2$) one finds $B_{\rm irr}=0$, $B_{\rm sep}=-2(-\frac1{24})^2=-\frac1{288}$ and $I_2=\frac1{576}$ (check V17). We computed these ranks directly: for every $g\le6$ and every rank $r\le2g$ admissible *for $\mathbb P^1$* there is a degree-zero list (e.g. $\tau_{2g-3}(1)$ and $\tau_0(1)\tau_{2g-2}(1)$ for $g\ge3$) with $B_2\ne0$ and $I_2=-\frac12B_2$ (check V16).
* *For target curves of genus $h\ge1$ in positive degree* the virtual dimension $v=2g-2+(2-2h)d$ can be small or negative, so further ranks occur, which neither Theorem C nor check V16 reaches. For instance, $X=C_2$, $g=3$, $d=1$ and the empty list give $(n,g,r)=(1,3,2)$, and a direct boundary computation gives $B_{\rm irr}=2$, $B_{\rm sep}=-\frac16$, $B_2=\frac{11}6\ne0$. We have not implemented positive-degree theories of curves of positive genus, and we make no claim about these ranks.

Hence, in dimension one, a calibration constant allowed to depend on $(g,r)$ is forced to $-\frac12$ in the ranks $r\ge2g+1$ in every genus, and in the ranks realized by $\mathbb P^1$ in degree zero for $g\le6$. Outside these ranks (in particular for target curves of positive genus in positive degree, and for $\mathbb P^1$ with $g\ge7$, $r\in\{2g-1,2g\}$) our results do not remove the genus-independence asserted in [22].

---

## 8. The calibration step of [22] and where it can be tested

Section 21.1 of [22] uses the proportionality $I_2=\lambda_{n,r}B_2$ for *all* $(X,g,k,\beta)$ with $\dim X=n$ and virtual rank $r$. It fixes $\lambda_{n,r}=-\frac12$ from genus-1 examples alone. That $\lambda$ does not depend on $g$ (or on parity data) is part of Proposition 21.1, whose proof (the sign bookkeeping in Section 21.2 of [22]) we have not checked. The following table records, within the computable families $X=\mathbb P^1\times\mathbb P^{n-1}$, $\beta$ a line, and lists with $k\le3$ ($n\le3$) or $k\le2$ ($n\ge4$), the ranks $r$ that have an example with $B_2\ne0$. In every example found, $I_2/B_2=-\frac12$. Here $H,h$ denote the hyperplane classes of $\mathbb P^1,\mathbb P^{n-1}$ (for $n=1$, $H=\omega$).

| $n$ | $g$ | $v$ | ranks $r$ with an example $B_2\ne0$ | sample list, $B_2$ |
|---|---|---|---|---|
| 1 | 1 | 2 | 2, 3, 4, 5 | (empty), $B_2=-11/6$ |
| 1 | 2 | 4 | 5, 6, 7 | ($\tau_2(H)$), $B_2=-11/144$ |
| 1 | 3 | 6 | 7, 8, 9 | ($\tau_4(H)$), $B_2=-11/11520$ |
| 2 | 1 | 2 | 2, 3, 4, 5 | (empty), $B_2=13/6$ |
| 2 | 2 | 3 | 4, 5, 6 | ($\tau_0(H h)$), $B_2=-3/640$ |
| 2 | 3 | 4 | 5, 6, 7 | ($\tau_1(H h)$), $B_2=1/2560$ |
| 3 | 1 | 2 | 2, 3, 4, 5 | (empty), $B_2=14$ |
| 3 | 2 | 2 | 4, 5 | ($\tau_0(1)$, $\tau_2(1)$), $B_2=-3/40$ |
| 3 | 3 | 2 | 4, 5 | ($\tau_0(1)$, $\tau_2(1)$), $B_2=1/1680$ |
| 4 | 1 | 2 | 2, 3, 4 | (empty), $B_2=151/6$ |
| 4 | 2 | 1 | 3 | ($\tau_0(1)$, $\tau_0(H)$), $B_2=-1/48$ |
| 4 | 3 | 0 | 2 | ($\tau_0(1)$, $\tau_0(1)$), $B_2=1/1134$ |
| 5 | 1 | 2 | 2, 3, 4 | (empty), $B_2=55/6$ |
| 5 | 2 | 0 | none found | — |
| 5 | 3 | -2 | none found | — |
| 6 | 1 | 2 | 2, 3, 4 | (empty), $B_2=-86$ |
| 6 | 2 | -1 | none found | — |
| 6 | 3 | -4 | none found | — |

Two facts limit what other data can do.

* **Degree zero cannot calibrate for $n\ge4$, $g\ge2$.** On $\overline M_{h}$ one has $\lambda_h^2=0$ and $\lambda_{h-1}^2=2\lambda_h\lambda_{h-2}$. The part of $e(\mathbb E_h^\vee\boxtimes T_X)$ of degree $\le n$ on $X$ is therefore a sum of terms divisible by $\lambda_h^2$, by $\lambda_h\lambda_{h-1}^2$ or by $\lambda_{h-1}^4$ when $n\ge4$, $h\ge2$. So all degree-zero invariants of genus $\ge2$ vanish (cf. [13]). Every term of $I_2$ and $B_2$ in degree zero with $g\ge2$ involves either such an invariant, or a genus-1 factor with a nonseparating diagonal (whose $X$-degree-0 part $(-\lambda_1)^n$ vanishes), or two positive-genus factors (whose $X$-degree is $\ge2n-2>n$). Hence $I_2=B_2=0$.
* **For $n=3$** degree zero does give examples in genus 2 (e.g. $X=\mathbb P^3$, $g=2$, $L_1$ list $(\tau_2(1),\tau_0(1),\tau_0(1))$: $I_1=\frac1{72}$, $B_1=-\frac1{36}$). For $L_2$ in genus 2 and 3 we found none on $\mathbb P^3$ with $k\le3$.

**Conclusion of the analysis.** Theorem A proves the reduction (3.1) of [22] for stable types, and the finite tests confirm its conventions and its explicit numbers on the tested families. They do not prove the general constant-map and product-target statements of [22, Sec. 20] beyond the tested targets, and they say nothing about Proposition 21.1. The claim that is left for the main theorem, in its weakest form sufficient for Theorem 1 of [22], is: *for all $X$, all $g\ge1$ and all admissible lists, $I_2=-\frac12B_2$.* By Theorem A this is the $L_2$ constraint itself. So the reduction layer is correct but carries no logical weight beyond reformulation, and the full content of [22] sits in Proposition 21.1. A sign error there would be invisible to every test of the kind performed here, since such tests are run on theories for which the conclusion is already known. What our data do show is narrower but concrete. If the constant were allowed to depend on $(g,r)$, it would still be forced to $-\frac12$ for $n=1$ in ranks $r\ge2g+1$ in every genus and in the ranks realized by $\mathbb P^1$ in degree zero for $g\le6$ (Section 7; not in the other ranks of dimension one), and, for $2\le n\le4$, $g\le3$, only in the ranks listed in the table above. For $n\ge5$, $g\ge2$ the families we can compute provide no calibration, so there the genus independence asserted in [22] is essential.

---

## 9. Related work

The Virasoro conjecture was formulated by Eguchi, Hori and Xiong [6]; we use Getzler's formulation [9]. Known cases include the point [32, 17, 4], genus 0 [21, 5, 9], semisimple targets [11, 12, 28], target curves [27] and toric bundles [2]. X. Liu obtained reductions in genus 1 and genus 2 [18, 19]. Guo, Zhang and Zhou proved genus 1 for Fano complete intersections with ambient insertions [16]. Tseng showed that Virasoro for $X\times Y$ is equivalent to Virasoro for $X$ when $Y$ is semisimple [29]. Guo, Wu and You constructed relative Virasoro operators and proved the conjecture for Enriques surfaces [15]. X. Wang studied $\lambda_g$ and Hodge-integral versions [30, 31]. Degree zero was analysed by Getzler and Pandharipande [13]. Two AI-generated preprints by OpenAI, also not independently verified, claim the conjecture for projective complete intersections and its stability under projectivization [24, 25]. We found no public verification of, or response to, [22] or [24] at the time of writing (15 December 2026). The algorithms of Section 4 are classical [4, 23, 7, 14, 10], and the `admcycles` package [3] implements tautological computations in general.

---

## 10. Reproducibility

`verify.py` (about 25 seconds) runs checks V1–V17. Check V15 validates the stored summaries in `data/results.json` and recomputes only a subset (the point in genus $\le3$); it is not an independent rerun of all 16,374 coefficients, which `code/experiments.py` regenerates (about 2–3 minutes). Since $I_m$, $B_m$ and $R_m$ share the polynomial and correlator routines, agreement between them is an implementation-consistency check; the independent evidence comes from the comparisons with known invariants and independent engines (V1–V3, V11, V12), and from the deliberately altered conventions (V10). The modules are:

* `code/wk.py`: Witten–Kontsevich numbers.
* `code/hodge.py`: Hodge integrals.
* `code/cohom.py`: supercommutative cohomology rings.
* `code/theories.py`: degree-zero theories, $\mathbb P^1$ TRR engine, degree-one localization.
* `code/virasoro.py`: $R_m$, $I_m$, $B_m$, admissible lists, convention switches.

---

## References

[1] K. Behrend, Gromov–Witten invariants in algebraic geometry, Invent. Math. 127 (1997), arXiv:alg-geom/9601011.
[2] T. Coates, A. Givental, H.-H. Tseng, Virasoro constraints for toric bundles, Forum Math. Pi 12 (2024), arXiv:1508.06282.
[3] V. Delecroix, J. Schmitt, J. van Zelm, admcycles – a Sage package for calculations in the tautological ring of the moduli space of stable curves, J. Softw. Algebra Geom. 11 (2021), arXiv:2002.01709.
[4] R. Dijkgraaf, H. Verlinde, E. Verlinde, Loop equations and Virasoro constraints in non-perturbative two-dimensional quantum gravity, Nucl. Phys. B 348 (1991).
[5] B. Dubrovin, Y. Zhang, Frobenius manifolds and Virasoro constraints, Selecta Math. 5 (1999), arXiv:math/9808048.
[6] T. Eguchi, K. Hori, C.-S. Xiong, Quantum cohomology and Virasoro algebra, Phys. Lett. B 402 (1997), arXiv:hep-th/9703086.
[7] C. Faber, R. Pandharipande, Hodge integrals and Gromov–Witten theory, Invent. Math. 139 (2000), arXiv:math/9810173.
[8] C. Faber, R. Pandharipande, Hodge integrals, partition matrices, and the $\lambda_g$ conjecture, Ann. of Math. 157 (2003), arXiv:math/9908052.
[9] E. Getzler, The Virasoro conjecture for Gromov–Witten invariants, Contemp. Math. 241 (1999), arXiv:math/9812026.
[10] E. Getzler, Intersection theory on $\overline M_{1,4}$ and elliptic Gromov–Witten invariants, J. Amer. Math. Soc. 10 (1997), arXiv:alg-geom/9612004.
[11] A. Givental, Semisimple Frobenius structures at higher genus, IMRN 2001, arXiv:math/0008067.
[12] A. Givental, Gromov–Witten invariants and quantization of quadratic Hamiltonians, Mosc. Math. J. 1 (2001), arXiv:math/0108100.
[13] E. Getzler, R. Pandharipande, Virasoro constraints and the Chern classes of the Hodge bundle, Nucl. Phys. B 530 (1998), arXiv:math/9805114.
[14] T. Graber, R. Pandharipande, Localization of virtual classes, Invent. Math. 135 (1999), arXiv:alg-geom/9708001.
[15] S. Guo, L. Wu, L. You, Virasoro operators for relative Gromov–Witten theory, arXiv:2611.30566.
[16] S. Guo, Q. Zhang, Y. Zhou, Wall-crossing formula and genus-one Virasoro conjecture for Fano complete intersections, arXiv:2608.29870.
[17] M. Kontsevich, Intersection theory on the moduli space of curves and the matrix Airy function, Comm. Math. Phys. 147 (1992).
[18] X. Liu, Elliptic Gromov–Witten invariants and Virasoro conjecture, Comm. Math. Phys. 216 (2001), arXiv:math/9907113.
[19] X. Liu, Genus-2 Gromov–Witten invariants for manifolds with semisimple quantum cohomology, Amer. J. Math. 129 (2007), arXiv:math/0310410.
[20] A. Libgober, J. Wood, Uniqueness of the complex structure on Kähler manifolds of certain homotopy types, J. Differential Geom. 32 (1990).
[21] X. Liu, G. Tian, Virasoro constraints for quantum cohomology, J. Differential Geom. 50 (1998), arXiv:math/9806028.
[22] X. Liu, C. Wang, An AI-generated proof of Virasoro conjecture for Gromov–Witten invariants, arXiv:2612.22837 (2026).
[23] D. Mumford, Towards an enumerative geometry of the moduli space of curves, in Arithmetic and Geometry II, Progr. Math. 36 (1983).
[24] OpenAI, Virasoro constraints for projective complete intersections, preprint, 24 September 2026 (github.com/openai/math).
[25] OpenAI, Virasoro constraints under projectivization, preprint, 5 October 2026 (github.com/openai/math).
[26] A. Okounkov, R. Pandharipande, Gromov–Witten theory, Hurwitz theory, and completed cycles, Ann. of Math. 163 (2006), arXiv:math/0204305.
[27] A. Okounkov, R. Pandharipande, Virasoro constraints for target curves, Invent. Math. 163 (2006), arXiv:math/0308097.
[28] C. Teleman, The structure of 2D semi-simple field theories, Invent. Math. 188 (2012), arXiv:0712.0160.
[29] H.-H. Tseng, A note on Virasoro constraints for products, arXiv:2603.22486.
[30] X. Wang, Hodge integrals and $\lambda_g$ conjecture with target varieties, arXiv:2412.05287.
[31] X. Wang, Virasoro constraints for Hodge integrals, arXiv:2506.10033.
[32] E. Witten, Two-dimensional gravity and intersection theory on moduli space, Surveys in Differential Geometry 1 (1991).
