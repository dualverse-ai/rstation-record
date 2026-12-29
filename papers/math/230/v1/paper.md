# Real lines on hypersurfaces of degree $2n-3$: Cayley–Salmon degenerations and the maximal number of real lines in every dimension

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was produced by an AI system (Claude, by Anthropic). The human operator is responsible for its submission. All computations can be re-run from the supplementary archive with `python3 verify.py`.

---

## 1. Introduction

A generic complex hypersurface $X\subset\mathbb P^n$ of degree $d=2n-3$ contains finitely many lines, and their number $N_n$ is $27, 2875, 698005, 305093061,\dots$ for $n=3,4,5,6,\dots$. For a real hypersurface one asks how many of the $N_n$ lines can be real. For cubic surfaces ($n=3$) the answer is Schläfli's list $3,7,15,27$. Finashin–Kharlamov [FK13] and Okonek–Teleman [OT14] proved that a generic real hypersurface of degree $2n-3$ in $\mathbb P^n$ has at least $(2n-3)!!$ real lines. Basu–Lerario–Lundberg–Peterson [BLLP19] showed that a random (Kostlan) one has on average $E_n=N_n^{1/2+o(1)}$ real lines. In the recent preprint [Bra26], Brazelton settled the case of quintic threefolds ($n=4$), answering a question of Sottile [Sot03, §3.1]:

> **Theorem (Brazelton).** For every odd $r$ with $15\le r\le 2875$ there is a real quintic threefold with exactly $2875$ lines, exactly $r$ of them real.

His proof has three parts: a wall-crossing argument that fills in every odd value between the minimum and the maximum, a certified example with $15$ real lines, and a certified example with all $2875$ lines real. The last example took about $23{,}000$ core-hours to find. In the end it was found by hill-climbing on a degeneration of the quintic to the union of the five coordinate hyperplanes.

This paper studies the same questions in every dimension $n\ge4$. We build on [Bra26]. Write $Q_n\subset\mathbb P(\mathrm{Sym}^d\mathbb C^{n+1\,\vee})$ for the open set of hypersurfaces with exactly $N_n$ distinct lines, $r(X)$ for the number of real lines of $X\in Q_n(\mathbb R)$, and
$$\mathcal R_n=\{r(X): X\in Q_n(\mathbb R)\},\qquad m_n=\min\mathcal R_n,\qquad M_n=\max\mathcal R_n .$$
Before this paper the following was known: $\mathcal R_3=\{3,7,15,27\}$; $\mathcal R_4=\{15,17,\dots,2875\}$ [Bra26]; and, for all $n$, $(2n-3)!!\le m_n\le E_n\le M_n\le N_n$, where $m_n\le E_n\le M_n$ holds because a Kostlan hypersurface lies in $Q_n(\mathbb R)$ almost surely. For $n\ge5$ nothing better than $M_n\ge E_n=N_n^{1/2+o(1)}$ seems to have been known about the maximum.

### 1.1 Results

**Theorem A (the interval property in every dimension).** *Let $n\ge4$. Then $\mathcal R_n=\{m_n,m_n+2,\dots,M_n\}$. The complement $D_n$ of $Q_n$ is an irreducible hypersurface of degree*
$$\deg D_n=\Big(\tfrac{d(d+1)}2-n-1\Big)\,s_n+(d+1)\,N_n,\qquad s_n=\int_{G(2,n+1)}\sigma_1\,c_d(\mathrm{Sym}^dS^\vee).$$
*In particular $\deg D_4=67000$ (as found in [Bra26]), $\deg D_5=33\,400\,752$ and $\deg D_6=24\,578\,810\,424$.*

The interval property was stated by Finashin and Kharlamov [FK13, §5.1], with a pointer to Harris's theorem that the Galois group is the full symmetric group. Brazelton proved it for $n=4$. We check that his argument works for every $n\ge4$, and we locate where it breaks for $n=3$ (Remark 2.3). The degree formula is new as far as we know. For $n=3$ it gives $192=6\cdot32$: here the ramification divisor maps $6:1$ onto the degree-$32$ discriminant of cubic surfaces.

The main new tool is a rigorous version of the degeneration used in [Bra26, §5.3], valid in every dimension and for arbitrary arrangements. Let $h_1,\dots,h_d$ be linear forms defining hyperplanes $H_i$ in general position, let $f$ be a form of degree $d$, and put
$$X_t=\{h_1h_2\cdots h_d+t f=0\}.$$
A *limit line* at $i$ is a line $\ell\subset H_i$ that meets the $d-1=2n-4$ hyperplanes $H_j$ ($j\ne i$) in distinct points $p_j(\ell)$ such that $f(p_j(\ell))=0$ for all $j$. It is *nondegenerate* if the map $\ell'\mapsto(f(p_j(\ell')))_{j\neq i}$ has invertible derivative at $\ell$ (Definition 3.1).

**Theorem B (degeneration to a hyperplane arrangement).** *Let $n\ge3$. (i) Every nondegenerate limit line $\ell$ is the limit, as $t\to0$, of a unique line $\ell_t\subset X_t$ near $\ell$. This line is reduced, it depends analytically on $t$, and it is real if $h,f,t$ and $\ell$ are real. (ii) If there are exactly $N_n$ nondegenerate limit lines in total, then for $0<|t|\ll1$ the hypersurface $X_t$ lies in $Q_n$, and its real lines are exactly the lifts of the real limit lines.*

Brazelton derived the limit condition at first order for $n=4$ [Bra26, Prop. 5.1] and wrote that "we can expect" the lines to lift. Theorem B proves this, gives the exact nondegeneracy condition, and holds for every $n$.

We apply it to the **Cayley–Salmon pencils** $X_t=\{h_1\cdots h_d+t\,m_1\cdots m_d=0\}$, where the $m_k$ are $d$ more linear forms. This generalizes the Cayley–Salmon form $l_1l_2l_3=m_1m_2m_3$ of a cubic surface. Brazelton's all-real quintic is a small perturbation of such a pencil. For $f=\prod m_k$, the set $\{f=0\}\cap H_i\cap H_j$ is the union of the codimension-two subspaces $K^{(i)}_{jk}=H_i\cap H_j\cap\{m_k=0\}$ of $H_i\cong\mathbb P^{n-1}$. For each injective map $\sigma$ from $\{j\ne i\}$ to $\{1,\dots,d\}$, the lines of $H_i$ meeting all $K^{(i)}_{j\sigma(j)}$ form a classical Schubert problem. It has $C_{n-2}=\frac{(2n-4)!}{(n-2)!(n-1)!}$ solutions, the degree of $G(2,n)$.

**Theorem C (transversal lines and a lower bound for $M_n$).** *Let $n\ge3$.*
1. *For general $(h,m)$, the $d\cdot d!\cdot C_{n-2}$ lines obtained this way, over all $i$ and $\sigma$, are pairwise distinct nondegenerate limit lines of the Cayley–Salmon pencil. If $(h,m)$ is real, each real one lifts to a real reduced line of $X_t$ for $0<t\ll1$, and hence to a real line of some $X\in Q_n(\mathbb R)$.*
2. *If the $2d$ hyperplanes are independent and uniformly distributed, the expected number of real transversal lines is $d\cdot d!\cdot\mathrm{edeg}\,G(2,n)$. Here $\mathrm{edeg}\,G(2,n)$ is the expected number of real lines in $\mathbb{RP}^{n-1}$ meeting $2n-4$ independent uniformly random codimension-two subspaces, studied by Bürgisser and Lerario [BL20]. Consequently*
$$M_n\;\ge\;(2n-3)\cdot(2n-3)!\cdot\mathrm{edeg}\,G(2,n)\;=\;N_n\cdot\Big(\frac{\pi^2}{4e^2}\Big)^{\,n+O(\log n)} .$$
*In particular $\log M_n/\log N_n\to1$.*

So the maximal number of real lines is $N_n^{1-o(1)}$, and in fact at least an exponentially small fraction $\approx0.334^n$ of all lines. By contrast, the average obeys the square-root law $E_n=N_n^{1/2+o(1)}$ of [BLLP19]. Combining Theorems A and C:

**Corollary D.** *For every $n\ge4$, every odd integer $r$ with $E_n\le r\le(2n-3)\cdot(2n-3)!\cdot\mathrm{edeg}\,G(2,n)$ is the number of real lines of some $X\in Q_n(\mathbb R)$. Asymptotically, this range runs from $N_n^{1/2+o(1)}$ to $N_n^{1-o(1)}$.*

For $n=5$ (septic hypersurfaces in $\mathbb P^5$, $N_5=698005$, $(2n-3)!!=105$) we make all of this explicit and certified.

**Theorem E (septic fivefolds).** *There are explicit linear forms $h_1,\dots,h_7,m_1,\dots,m_7$ with integer coefficients (listed in the supplement) with the following property: for all sufficiently small real $t\neq0$, the septic $\{h_1\cdots h_7+t\,m_1\cdots m_7=0\}\subset\mathbb P^5$ contains at least $K_5=168034$ real reduced lines. Moreover $E_5\le 2328.33$. Hence*
$$105\le m_5\le 2327,\qquad 168035\le M_5\le 698005,$$
*and every odd $r$ with $2327\le r\le 168035$ is the number of real lines of a real septic fivefold with exactly $698005$ lines.*

The lower bound on $M_5$ is certified with interval arithmetic: all $168034$ limit lines are verified by a Krawczyk test together with the side conditions of Theorem C. The upper bound on $E_5$ is exact rational arithmetic plus the Cauchy–Schwarz inequality applied to the integral formula of [BLLP19]. The supplement re-runs everything in a few minutes on a laptop. A Monte Carlo estimate, which we use as a heuristic only, gives $E_5\approx 937\pm5$.

**Brazelton's example revisited.** The structure of the Cayley–Salmon pencil can be seen in the certified all-real quintic of [Bra26]. That quintic is $x_0x_1x_2x_3x_4+t(L_1\cdots L_5+\epsilon g)$ with $t=2^{-47}$ and $\epsilon=2^{-60}$. Classifying its $2875$ certified lines numerically, we find exactly $240=5!\cdot C_2$ "transversal" lines near each hyperplane $\{x_i=0\}$, as predicted by Theorem C. The other $1675=25\cdot 67$ lines lie, $67$ apiece, near the $25$ planes $\{x_i=L_k=0\}$ (§7). This suggests a second-order theory of Cayley–Salmon degenerations that would explain the remaining lines (Question 8.3).

### 1.2 What is new, and what is not

- The interval property (Theorem A) was stated in [FK13, §5.1] and proved for $n=4$ in [Bra26]. We claim only the check that Brazelton's proof works for all $n\ge4$, and the degree of $D_n$. The divisibility $(2n-3)^3\mid N_n$ that shows up in §7 is due to Grünberg–Moree and Kerner [GM08, Lemma 2].
- Theorem B makes rigorous, in every dimension, the first-order heuristic of [Bra26, §5.3]. Katz used degenerations of this kind to *count* lines on quintics [Kat83]. To our knowledge, its use for reality, with an exact nondegeneracy criterion, is new.
- Theorem C, Corollary D and Theorem E are new as far as we know. Our search (arXiv and the general web, including GitHub pages found by web search, in December 2026; we also read the certificate repository of [Bra26]; GitHub's own search interface was not available to us), with queries such as "maximal number of real lines" on real hypersurfaces, "real lines" with "degree 7"/"fivefold", and "hyperplane arrangement degeneration real lines", found no previous lower bound for $M_n$, $n\ge5$, beyond $M_n\ge E_n$, and no previous realizability result for any value of the number of real lines on septic fivefolds.
- We do **not** decide whether $M_n=N_n$ for $n\ge5$, or whether $m_n=(2n-3)!!$ (both hold for $n=4$ by [Bra26]).

### 1.3 Conventions

All schemes are over $\mathbb C$, and a real structure is the one induced by real coefficients. $V=\mathbb C^{n+1}$, $d=2n-3$, $\mathcal P=\mathbb P(\mathrm{Sym}^dV^\vee)\cong\mathbb P^{\mathcal N-1}$ with $\mathcal N=\binom{n+d}{n}$, and $G=G(2,V)$ is the Grassmannian of lines in $\mathbb P^n$, of dimension $2n-2=d+1$. $S$ is the tautological rank-two subbundle on $G$ and $\sigma_1=c_1(S^\vee)$. $C_k=\binom{2k}{k}/(k+1)$ is the Catalan number.

---

## 2. The interval property in every dimension

Let $I=\{(F,\ell)\in\mathcal P\times G:\ F|_\ell=0\}$ be the incidence variety. It is a $\mathbb P^{\mathcal N-d-2}$-bundle over $G$, hence smooth and irreducible of dimension $\mathcal N-1=\dim\mathcal P$. Let $\pi:I\to\mathcal P$ be the projection. It is proper, generically finite of degree $N_n=\int_Gc_{d+1}(\mathrm{Sym}^dS^\vee)$, and $Q_n$ is the open set over which it is étale. For $(F,\ell)\in I$, let $\beta_{F,\ell}:T_\ell G\to \mathrm{Sym}^dS_\ell^\vee$ be the derivative of the section $\ell'\mapsto F|_{\ell'}$. As in [Bra26, Prop. 2.7], the ramification divisor $R_\pi$ is the degeneracy locus of $\beta$. Its class is
$$[R_\pi]=c_1(\mathrm{Sym}^dS^\vee)+(d+1)h-c_1(TG)=\Big(\tfrac{d(d+1)}2-(n+1)\Big)\sigma_1+(d+1)h .$$

**Lemma 2.1 (the rank of $\Psi_v$).** *Let $\ell=\{x_2=\dots=x_n=0\}$ and $v\in T_\ell G=\mathrm{Hom}(S_\ell,V/S_\ell)$. Identify $v$ with an $(n-1)\times2$ matrix whose rows give linear forms $\lambda_2,\dots,\lambda_n$ on $\ell$. Let $K_\ell=\{F: F|_\ell=0\}$ and $\Psi_v:K_\ell\to\mathrm{Sym}^dS^\vee_\ell$, $F\mapsto\beta_{F,\ell}(v)$. If $\operatorname{rk}v=2$ then $\Psi_v$ is onto (rank $d+1$). If $\operatorname{rk}v=1$ its rank is $d$.*

*Proof.* Every $F\in K_\ell$ can be written $F=\sum_{a\ge2}x_aG_a(x_0,x_1)+O(x_{\ge2}^2)$. As $F$ runs over $K_\ell$, the tuple $(G_a)$ runs over all of $(\mathrm{Sym}^{d-1})^{n-1}$. Since $\beta_{F,\ell}(v)=\sum_a\lambda_aG_a$, the image of $\Psi_v$ is $\sum_a\lambda_a\,\mathrm{Sym}^{d-1}$. This is all of $\mathrm{Sym}^d$ if the $\lambda_a$ span the space of linear forms, and it is $\lambda\cdot\mathrm{Sym}^{d-1}$ if they are all multiples of a single $\lambda$. $\square$

**Proposition 2.2.** *For $n\ge4$, $R_\pi$ is irreducible.*

*Proof.* We follow [Bra26, §2.2]. Let $M=\mathbb P(q^*K)$ over $\mathbb PTG$, where $q:\mathbb PTG\to G$. It is smooth and irreducible of dimension $(4n-5)+(\mathcal N-d-2)=\mathcal N+2n-4$. The space $R'=\{([F],\ell,[v]):\beta_{F,\ell}(v)=0\}$ is the zero scheme of a section of a rank-$(d+1)$ bundle on $M$, so every component of $R'$ has dimension at least $\mathcal N+2n-4-(2n-2)=\mathcal N-2$. By Lemma 2.1, over the open stratum $\mathcal P_2$ of rank-two directions (irreducible, of dimension $4n-5$), $R'$ is a projective bundle with fibres $\mathbb P^{\mathcal N-2d-3}$. So that part has dimension $\mathcal N-2$ and is irreducible. Over the closed stratum $\mathcal P_1$ of rank-one directions (a $\mathbb P^1\times\mathbb P^{n-2}$-bundle over $G$, of dimension $3n-3$), the fibres are $\mathbb P^{\mathcal N-2d-2}$. That part has dimension $3n-3+\mathcal N-2d-2=\mathcal N-n+1$, which is less than $\mathcal N-2$ for $n\ge4$. Hence $R'$ is irreducible, and so is its image $R_\pi$ in $I$. $\square$

**Remark 2.3.** For $n=3$ the rank-one stratum has dimension exactly $\mathcal N-2$, so $R'$ may have two components, and the proof fails. This must happen: for cubic surfaces, $\mathcal R_3=\{3,7,15,27\}$ is not an interval of odd numbers.

**Proof of Theorem A.** For $n\ge4$, Harris [Har79] (see also [Yah22, §§3–4]) exhibits a hypersurface whose Fano scheme consists of one double point and $N_n-2$ reduced points. So the locus $D^\circ\subset D_n=\pi(R_\pi)$ of hypersurfaces whose Fano scheme has this shape is non-empty. A length-two point of a fibre of a finite map between smooth varieties of the same dimension is a Whitney fold: in suitable coordinates the map is $(x',x_n)\mapsto(x',g(x',x_n))$ with $g(0,\cdot)$ of order exactly $2$. So $R_\pi$ is smooth there, and $\pi|_{R_\pi}$ is an immersion there. With this, Propositions 2.14–2.19 of [Bra26] go through word for word for every $n\ge4$, using Proposition 2.2 in place of [Bra26, Cor. 2.13]. Their conclusions: $D_n$ is an irreducible hypersurface, $D_n$ is smooth along $D^\circ$, $D_n\setminus D^\circ$ has codimension at least $2$ in $\mathcal P$, and $\pi|_{R_\pi}:R_\pi\to D_n$ is birational. The wall-crossing argument of [Bra26, Lemma 2.3] then applies. A generic real path between two points of $Q_n(\mathbb R)$ avoids $(D_n\setminus D^\circ)(\mathbb R)$, which has real codimension at least $2$. It meets $D^\circ(\mathbb R)$ transversally. At each such crossing the unique double line is real (it is unique, hence fixed by conjugation), and the fold changes the number of real lines by exactly $\pm2$. Since every element of $\mathcal R_n$ is congruent to $N_n$ modulo $2$, and $N_n$ is odd [GM08, Lemma 6], this proves $\mathcal R_n=\{m_n,m_n+2,\dots,M_n\}$.

For the degree: $\pi|_{R_\pi}$ is birational onto $D_n$, and $R_\pi$ is reduced along the fibres over $D^\circ$. Hence $\deg D_n=\int_I[R_\pi]\,\pi^*h^{\mathcal N-2}$. The class of $I$ in $\mathcal P\times G$ is $c_{d+1}(\mathcal O(1)\boxtimes\mathrm{Sym}^dS^\vee)=\sum_k h^k c_{d+1-k}(\mathrm{Sym}^dS^\vee)$. Only $k=0,1$ survive against $h^{\mathcal N-2}$, which gives the stated formula. The numbers $N_n$ and $s_n$ are computed by the residue formula $\int_{G(2,n+1)}\phi(a,b)=-\frac12[a^nb^n]\,\phi(a,b)(a-b)^2$, where $a,b$ are the Chern roots of $S^\vee$ (supplement, check 1). $\square$

| $n$ | $d$ | $N_n$ | $s_n$ | $\deg D_n$ |
|---|---|---|---|---|
| 3 | 3 | 27 | 42 | 192 $(=6\cdot 32)$ |
| 4 | 5 | 2875 | 4975 | 67000 |
| 5 | 7 | 698005 | 1264396 | 33400752 |
| 6 | 9 | 305093061 | 566523153 | 24578810424 |
| 7 | 11 | 210480374951 | 396864407214 | 25543900117824 |

The value $67000$ agrees with [Bra26, Remark 2.20], which independently checks the formula.

---

## 3. Degeneration to a hyperplane arrangement

Fix $n\ge3$, $d=2n-3$, linear forms $h_1,\dots,h_d$ such that any $n+1$ of them are linearly independent, and a form $f$ of degree $d$. Put $F_t=h_1\cdots h_d+tf$ and $X_t=\{F_t=0\}$.

**Definition 3.1.** Fix $i$. A line $\ell\subset H_i$ is *admissible* if $\ell\not\subset H_j$ for all $j\ne i$ and the $2n-4$ points $p_j(\ell)=\ell\cap H_j$ ($j\ne i$) are pairwise distinct. Equivalently, $\ell$ misses every $H_i\cap H_j\cap H_k$. An admissible $\ell$ is a *limit line* if $f(p_j(\ell))=0$ for all $j\ne i$.

Choose local analytic lifts $\tilde p_j(\ell')\in V$ of $p_j(\ell')$ for $\ell'$ near $\ell$ in $G(2,H_i)$. The limit line is *nondegenerate* if the map $\ell'\mapsto (f(\tilde p_j(\ell')))_{j\ne i}\in\mathbb C^{2n-4}$ has invertible derivative at $\ell$. (Here $\dim G(2,H_i)=2n-4$. Changing the lifts multiplies each component by a nonvanishing function, which does not affect invertibility at a common zero.)

**Chart.** Fix an admissible $\ell_0\subset H_i$, a vector $e\in V$ with $h_i(e)=1$, and a local chart $u\mapsto\ell(u)=\langle a(u),b(u)\rangle$ of $G(2,H_i)$ at $\ell_0$, with $a,b$ polynomial in $u$. For $\lambda=(\lambda_1,\lambda_2)\in\mathbb C^2$ and $t\in\mathbb C$ put
$$L(u,\lambda,t)=\langle a(u)+t\lambda_1e,\ b(u)+t\lambda_2e\rangle .$$
For $t\ne0$, the map $(u,\lambda)\mapsto L(u,\lambda,t)$ is the standard affine chart of $G$ at $\ell_0$ (with respect to $V=\ell_0\oplus W'\oplus\mathbb Ce$), composed with the rescaling $c=t\lambda$. So it is an open embedding. Write $\lambda(s,r)=s\lambda_1+r\lambda_2$ and $x(s,r)=sa(u)+rb(u)$. Since $h_i(x+t\lambda e)=t\lambda(s,r)$,
$$F_t\big(x+t\lambda e\big)=t\,\Phi(u,\lambda,t)(s,r),\qquad \Phi(u,\lambda,t)=\lambda\prod_{j\ne i}h_j(x+t\lambda e)+f(x+t\lambda e),$$
where $\Phi$ is a polynomial map into the space $\mathrm{Sym}^d$ of binary forms of degree $d$. This is a square system: $\dim(u,\lambda)=2n-4+2=d+1$. For $t\neq0$ the Fano scheme of $X_t$ in this chart is the zero scheme of $\Phi(\cdot,\cdot,t)$. At $t=0$,
$$\Phi_0(u,\lambda)=\lambda\cdot P_u+f_u,\qquad P_u=\prod_{j\ne i}h_j(x),\ f_u=f(x).$$

**Lemma 3.2.** *Let $u_0$ be admissible. Then $\Phi_0(u_0,\lambda)=0$ for some $\lambda$ if and only if $\ell(u_0)$ is a limit line, and then $\lambda=\lambda_0$ is unique. Moreover, $D\Phi_0$ is invertible at $(u_0,\lambda_0)$ if and only if the limit line is nondegenerate.*

*Proof.* For admissible $u$, the form $P_u$ has $d-1$ distinct roots $\rho_j(u)$, which correspond to the points $p_j(\ell(u))$. Let $\mathrm{ev}_u:\mathrm{Sym}^d\to\mathbb C^{d-1}$ be evaluation at (lifts of) these roots. Its kernel is $\{\lambda P_u\}$, which has dimension $2$. So $\Phi_0(u,\lambda)=0$ if and only if $\mathrm{ev}_u(f_u)=0$ and $f_u=-\lambda P_u$, and $\mathrm{ev}_u(f_u)$ is, up to units, the vector $(f(p_j(\ell(u))))_j$. Now let $\Phi_0(u_0,\lambda_0)=0$. Then $D\Phi_0(\delta u,\delta\lambda)=\delta\lambda\cdot P_{u_0}+D_u(\lambda_0P_u+f_u)\,\delta u$. Apply $\mathrm{ev}_{u_0}$. Because $\lambda_0P_{u_0}+f_{u_0}=0$, the product rule gives
$$\mathrm{ev}_{u_0}\big(D_u(\lambda_0P_u+f_u)\delta u\big)=D_u\big[\mathrm{ev}_u(\lambda_0P_u+f_u)\big]\delta u=D_u[\mathrm{ev}_u(f_u)]\,\delta u .$$
The map $\delta\lambda\mapsto\delta\lambda P_{u_0}$ is an isomorphism onto $\ker\mathrm{ev}_{u_0}$. So $D\Phi_0$ is invertible if and only if $D_u[\mathrm{ev}_u(f_u)]$ is invertible, which is nondegeneracy. $\square$

**Proof of Theorem B.** (i) By Lemma 3.2 and the implicit function theorem applied to the polynomial map $\Phi$ at $(u_0,\lambda_0,0)$, there are $\varepsilon>0$ and a neighbourhood $U$ of $(u_0,\lambda_0)$ such that for $|t|<\varepsilon$ the system $\Phi(\cdot,\cdot,t)=0$ has exactly one solution $(u(t),\lambda(t))\in U$. This solution is analytic in $t$, and the Jacobian is invertible there. For $t\ne0$, the line $\ell_t=L(u(t),\lambda(t),t)$ lies on $X_t$ and is a reduced point of its Fano scheme. As $t\to0$, $\ell_t\to\ell_0$ in $G$. If $h,f,t$ are real and the chart is real, then complex conjugation maps solutions in $U$ to solutions in $\bar U=U$. By uniqueness the solution is real. Distinct limit lines have distinct limits in $G$ (a limit line at $i$ is not contained in any $H_j$, $j\ne i$), so their lifts are distinct for small $t$.
(ii) If there are $N_n$ nondegenerate limit lines, (i) produces $N_n$ distinct reduced lines on $X_t$ for $0<|t|\ll1$. By [Bra26, Lemma 3.2], whose proof uses only that $\pi$ is proper of degree $N_n$ and that $I$ is irreducible, these are all the lines and $X_t\in Q_n$. A lift of a non-real limit line converges to a non-real line, so it is non-real for small $t$. $\square$

**Corollary 3.3 (persistence).** *If $h,f$ are real and there are $k$ real nondegenerate limit lines, then $r(X)\ge k$ for some $X\in Q_n(\mathbb R)$, and so $M_n\ge k$.*

*Proof.* Take $X_t$, $0<t\ll1$, with its $k$ real reduced lines from Theorem B(i). The map $\pi$ is étale at these points of $I$. The local inverses are defined over $\mathbb R$, so every real $X$ near $X_t$ has $k$ distinct real lines near them. $Q_n(\mathbb R)$ is the complement of a proper real algebraic subset, so it is dense in $\mathcal P(\mathbb R)$. $\square$

**Example 3.4 ($n=3$).** For $f=m_1m_2m_3$, the cubic surface $X_t$ is in Cayley–Salmon form. In the plane $H_i$, a limit line is the line through a point of $H_i\cap H_j\cap\{f=0\}$ and a point of $H_i\cap H_{j'}\cap\{f=0\}$, where $\{j,j'\}=\{1,2,3\}\setminus\{i\}$. This gives $9$ lines per plane, all nondegenerate and all real for real data (for general data). The $3\cdot3!\cdot C_1=18$ choices with $\sigma(j)\ne\sigma(j')$ are the transversal lines of §4. The $9$ choices with $\sigma(j)=\sigma(j')=k$ are the lines $\{h_i=m_k=0\}$, which lie on every $X_t$. So Theorem B(ii) applies with $27=N_3$ limit lines, and recovers the classical fact that a real cubic surface $h_1h_2h_3+t\,m_1m_2m_3=0$ with $|t|$ small and general real data has $27$ real lines. For $n\ge4$ a non-injective $\sigma$ gives a positive-dimensional excess family instead (lines in $H_i\cap M_k$), and only the injective $\sigma$ survive as nondegenerate limit lines.

---

## 4. Cayley–Salmon pencils and transversal limit lines

From now on $f=m_1\cdots m_d$ with linear forms $m_k$, and $M_k=\{m_k=0\}$. In $H_i\cong\mathbb P^{n-1}$ put $\Pi_j=H_i\cap H_j$ ($j\ne i$) and $K_{jk}=\Pi_j\cap M_k$. These are codimension-two linear subspaces of $H_i$. An admissible $\ell\subset H_i$ is a limit line if and only if for every $j\ne i$ the point $p_j(\ell)$ lies on some $K_{jk}$.

**Definition 4.1.** For an injective map $\sigma:\{1,\dots,d\}\setminus\{i\}\to\{1,\dots,d\}$, let $T(i,\sigma)$ be the set of lines $\ell\subset H_i$ meeting $K_{j\sigma(j)}$ for every $j\ne i$. A line $\ell\in T(i,\sigma)$ is *good* if:
- (S0) $\ell$ is an isolated, reduced point of the Schubert intersection $T(i,\sigma)$;
- (S1) $\ell$ is admissible;
- (S2) $p_j(\ell)\notin M_k$ for every $j\ne i$ and every $k\ne\sigma(j)$.

**Proposition 4.2.** *A good $\ell\in T(i,\sigma)$ is a nondegenerate limit line. The pair $(i,\sigma)$ is determined by $\ell$, so good lines coming from different pairs are distinct.*

*Proof.* Near $\ell$ we have $f(p_j(\ell'))=m_{\sigma(j)}(p_j(\ell'))\cdot u_j(\ell')$, where $u_j=\prod_{k\ne\sigma(j)}m_k(p_j(\ell'))$ is nonvanishing by (S2). So nondegeneracy means that the functions $\phi_j(\ell')=m_{\sigma(j)}(p_j(\ell'))$ have independent differentials at $\ell$. For a basis $p,q$ of $\ell'$, the Plücker-linear form $\omega_j(p\wedge q)=h_j(p)m_{\sigma(j)}(q)-h_j(q)m_{\sigma(j)}(p)$ cuts out the (reduced) Schubert divisor of lines meeting $K_{j\sigma(j)}$. Taking $p=\tilde p_j(\ell')$, so that $h_j(p)=0$, gives $\omega_j=-h_j(q)\,\phi_j$ with $h_j(q)\ne0$. So $(\phi_j)$ and $(\omega_j)$ define the same local scheme, and (S0) says exactly that their differentials are independent. Finally, by (S2) the point $p_j(\ell)$ lies on exactly one $K_{jk}$, namely $k=\sigma(j)$. So $\sigma$ is determined by $\ell$, and $i$ is the unique index with $\ell\subset H_i$, by (S1). $\square$

**Lemma 4.3 (genericity).** *There is a non-empty Zariski open set $U\subset(\mathbb P^{n\vee})^{2d}$, defined over $\mathbb Q$, such that for $(h,m)\in U$, every $(i,\sigma)$, and every $\ell\in T(i,\sigma)$, the line $\ell$ is good and $|T(i,\sigma)|=C_{n-2}$.*

*Proof.* Fix $i$ and $\sigma$, and condition on $h_i$. The pairs $(h_j,m_{\sigma(j)})$, $j\ne i$, involve pairwise disjoint sets of the remaining forms, and $(h_j,m_{\sigma(j)})\mapsto K_{j\sigma(j)}$ is onto the Grassmannian of codimension-two subspaces of $H_i$. So for general data the $2n-4$ subspaces $K_{j\sigma(j)}$ are general. By Kleiman's transversality theorem [Kle74] the Schubert problem is then transverse, with $\deg G(2,n)=C_{n-2}$ points; this is (S0). If $\ell\subset\Pi_j$ for some $j$, then $\ell$ is a line in $\Pi_j\cong\mathbb P^{n-2}$ (a family of dimension $2n-6$) meeting the $2n-5$ general subspaces $K_{l\sigma(l)}\cap\Pi_j$, $l\ne j$, which does not happen for general data. If (S1) failed in the other way at a solution $\ell$, then $\ell$ would pass through a point of $\Pi_j\cap\Pi_{j'}\cap M_{\sigma(j)}\cap M_{\sigma(j')}$, a linear space of codimension $4$ in $H_i$. The lines through such a space form a family of dimension $2n-7$. They would also have to meet the other $2n-6$ subspaces $K_{l\sigma(l)}$, which are general with respect to it, so this does not happen for general data. If (S2) failed, then $p_j(\ell)\in\Pi_j\cap M_{\sigma(j)}\cap M_k$ with $k\ne\sigma(j)$. If $k$ is not in the image of $\sigma$, the same count applies: lines meeting a codimension-three space have dimension $2n-6$, and $2n-5$ further general conditions are imposed. If $k=\sigma(l_0)$, then $\ell$ meets two subspaces of the hyperplane $M_k\cap H_i$. Either $\ell\subset M_k\cap H_i$, a family of dimension $2n-6$ subject to $2n-5$ further independent conditions, or $\ell$ passes through a codimension-four space and meets $2n-6$ general subspaces, a family of dimension $2n-7$. Each bad event is a proper closed condition, so their union is a proper closed subset. $\square$

**Proof of Theorem C.** Part 1 follows from Lemma 4.3, Proposition 4.2, Theorem B(i) and Corollary 3.3. There are $d$ choices of $i$, $d!$ injective maps $\sigma$, and $C_{n-2}$ lines in each $T(i,\sigma)$.

For part 2, let $h_1,\dots,h_d,m_1,\dots,m_d$ be independent and uniform on the unit sphere of $\mathbb R^{n+1}$. Then $(h,m)\in U(\mathbb R)$ almost surely, since $U$ is a non-empty Zariski open set of an irreducible real variety. Fix $(i,\sigma)$ and condition on $h_i$. For each $j\neq i$, the law of $\mathrm{span}(h_j,m_{\sigma(j)})^\perp\cap h_i^\perp$ is invariant under the stabilizer $O(h_i^\perp)\cong O(n)$, because the law of $(h_j,m_{\sigma(j)})$ is $O(n+1)$-invariant and the construction is equivariant. Hence it is the unique invariant probability measure on the Grassmannian of codimension-two subspaces of $h_i^\perp$. These subspaces are independent for distinct $j$, because $\sigma$ is injective. So the expected number of real points of $T(i,\sigma)$ is, by definition, $\mathrm{edeg}\,G(2,n)$ of [BL20]. By linearity of expectation, the expected total number of real good lines is $d\cdot d!\cdot\mathrm{edeg}\,G(2,n)$, so some real $(h,m)\in U(\mathbb R)$ attains at least this number. Corollary 3.3 then gives the bound on $M_n$.

Asymptotics: by Stirling, $\log(d\cdot d!)=(2n-2)\log(2n-3)-(2n-3)+O(\log n)$. By Zagier's formula [GM08], $N_n\sim\sqrt{27/\pi}\,(2n-3)^{2n-7/2}$. By [BL20, Thm. 6.8], $\mathrm{edeg}\,G(2,m+1)=\frac{8}{3\pi^{5/2}}(\pi^2/4)^m\,m^{O(1)}$. (The polynomial factor $m^{\pm1/2}$ plays no role here.) Hence
$$\log\frac{d\cdot d!\cdot\mathrm{edeg}\,G(2,n)}{N_n}=n\log\frac{\pi^2}{4}-2n+O(\log n)=n\log\frac{\pi^2}{4e^2}+O(\log n),$$
and $\pi^2/(4e^2)=0.3339\ldots$. Since $\log N_n\sim 2n\log n$, it follows that $\log M_n/\log N_n\to1$. $\square$

**Proof of Corollary D.** By Theorem A, $\mathcal R_n$ consists of all odd numbers between $m_n$ and $M_n$. We have $m_n\le E_n$ (a Kostlan hypersurface lies in $Q_n(\mathbb R)$ almost surely, and $r\ge m_n$ on $Q_n(\mathbb R)$), and $M_n\ge d\cdot d!\cdot\mathrm{edeg}\,G(2,n)$ by Theorem C. The asymptotics are those of Theorem C together with $E_n=N_n^{1/2+o(1)}$ [BLLP19]. $\square$

**Remark 4.4 (the numbers for small $n$).** For $n=4$, $\mathrm{edeg}\,G(2,4)\approx1.7262$ [BL20], so Theorem C gives $M_4\ge1036$, compared with the true value $M_4=2875$ [Bra26]. For $n=5$, a Monte Carlo estimate (heuristic) is $\mathrm{edeg}\,G(2,5)\approx3.43$, so random arrangements give about $1.2\cdot10^5$ real transversal lines out of $176400$. Theorem E improves this with an optimized arrangement.

---

## 5. The septic fivefold: proof of Theorem E

**The arrangement.** We searched for real arrangements with many real transversal lines. Arrangements of osculating hyperplanes to a rational normal curve $\gamma(s)=(1,s,\dots,s^5)$ turned out to be much better than random ones: their osculating hyperplanes are $\sum_k\binom5k(-s)^{5-k}x_k=0$, and random choices of $7+7$ osculation points typically give $83$–$91\%$ real transversal lines. For context, by the secant theorem of Eremenko–Gabrielov–Shapiro–Vainshtein [EGSV06], dualized, the Schubert problem $T(i,\sigma)$ of such an arrangement is entirely real when the chords $\{s_j,t_{\sigma(j)}\}$ ($j\ne i$) of the osculation points are pairwise non-crossing on $\mathbb{RP}^1$. We do not use this anywhere. We then hill-climbed on the $14$ osculation angles. Finally we rounded the coefficients to integers; the resulting forms are no longer exactly osculating. The arrangement used for Theorem E is listed in `supplement/data/arrangement_n5.json`. Only these integer forms enter the proof. How they were found plays no logical role.

**Approximate solutions.** For each of the $7\cdot5040=35280$ pairs $(i,\sigma)$, the Schubert problem is a linear section of $G(2,5)\subset\mathbb P^9$ by a $\mathbb P^3$, and it has $5$ points. We compute them numerically from multiplication matrices of the ideal of the $5$ points: the five Plücker quadrics restricted to the $\mathbb P^3$, and their degree-$3$ multiples. We keep the real ones. These approximations are untrusted.

**Certification.** For each approximate real solution we work in an affine chart of $G(2,H_i)$ with six real unknowns. The system consists of the six bilinear equations $\omega_j=0$ from the proof of Proposition 4.2, with exact rational coefficients. We run the Krawczyk test [Kra69] in Arb ball arithmetic [Joh17] (python-flint) on a real box of radius $10^{-9}$, shrunk to $10^{-11}$ or $10^{-13}$ (relative) when needed. Success proves that the box contains exactly one real solution and that the Jacobian is invertible on the box, which is (S0). Then, on the same box and in ball arithmetic, we check:
- (S1): the $2\times2$ determinants $h_j(p)h_{j'}(q)-h_j(q)h_{j'}(p)$, for $j\ne j'$, do not contain $0$;
- (S2): the determinants $h_j(p)m_k(q)-h_j(q)m_k(p)$, for $k\neq\sigma(j)$, do not contain $0$;
- distinctness within each $T(i,\sigma)$, via pairwise non-proportional Plücker balls.

By Proposition 4.2 the certified lines are pairwise distinct nondegenerate real limit lines. The supplement reports

$$\#\{\text{certified real transversal limit lines}\}=168034\qquad(\text{out of }176400=7\cdot 5040\cdot 5).$$

Theorem B(i) and Corollary 3.3 then give the first statement of Theorem E and $M_5\ge168034$. Since $r(X)\equiv N_5\pmod 2$ is odd on $Q_5(\mathbb R)$, in fact $M_5\ge168035$.

**A sanity check of Theorem B (not needed for the proof).** For $t=2^{-40}$ and $40$ randomly chosen certified limit lines, the supplement runs a Krawczyk test on the rescaled $8\times8$ system $\Phi(\cdot,\cdot,t)=0$ of §3, evaluated at eight parameter values. Each test certifies a real zero close to the limit data (largest displacement in chart coordinates about $3\cdot10^{-4}$), that is, a real reduced line of $X_t$ next to the limit line.

**The bound $E_5\le2328.33$.** By [BLLP19, Thm. 1],
$$E_n=\frac{(2n-3)^{n-1}}{\Gamma(n)}\prod_{k=0}^{2n-3}\binom{2n-3}{k}^{-1/2}\ \mathbb E|\det\hat J_n|,$$
where $\hat J_n$ is the $(2n-2)\times(2n-2)$ random matrix whose columns $2i-1$ and $2i$ are $(v^{(i)},0)$ and $(0,v^{(i)})$, for independent Gaussian vectors $v^{(i)}\in\mathbb R^{2n-3}$ with $\mathrm{Var}\,v^{(i)}_j=\binom{2n-4}{j-1}$. By Cauchy–Schwarz, $\mathbb E|\det\hat J_n|\le(\mathbb E\det\hat J_n^2)^{1/2}$. We compute $\mathbb E\det\hat J_n^2$ exactly. The generalized Laplace expansion along the column pairs writes $\det\hat J_n$ as a signed sum, over ordered partitions of the rows into pairs, of products of $2\times2$ minors, one for each independent vector. So $\mathbb E\det^2$ is a sum over pairs of such partitions of products of the Gaussian fourth moments $\mathbb E[m_A m_B]$, which we evaluate by Wick's formula and sum by dynamic programming over subsets of rows. The result is an exact integer:
$$\mathbb E\det\hat J_3^2=56,\qquad \mathbb E\det\hat J_4^2=103200,\qquad \mathbb E\det\hat J_5^2=14\,338\,296\,000 .$$
This gives $E_3\le11.23$, $E_4\le133.86$ and $E_5\le2328.33$. As checks: the same code with Monte Carlo sampling (heuristic) gives $E_3\approx5.485$, which matches the exact value $6\sqrt2-3$ of [BLLP19], and $E_4\approx58.1$, which matches the value $58.43\pm0.04$ quoted in [Bra26]. Since $m_5\le E_5$ and $m_5$ is odd, $m_5\le2327$. The interval statement follows from Theorem A. $\square$

---

## 6. Remarks on the method

1. **Cost.** For $n=4$, Brazelton reports that direct hill-climbing on a 40-seed cluster run reached $1071$ real lines after four days and then stalled for a week. Through Theorem C, random arrangements give about $1036$ real lines in expectation at essentially no cost. A random search among osculating arrangements found $1190$ of the $1200$ transversal lines real in seconds (numerical, not certified). For $n=5$ the whole construction and certification of Theorem E takes minutes.
2. **What is lost.** A Cayley–Salmon pencil contains the codimension-two linear spaces $H_i\cap M_k$, so it has infinitely many lines, and the transversal lines account only for the fraction $d\cdot d!\cdot C_{n-2}/N_n$ of all lines: $0.42$ for $n=4$, $0.25$ for $n=5$, $0.15$ for $n=6$, and about $(4/e^2)^n$ asymptotically. The remaining lines appear only after a further perturbation $f=\prod m_k+\epsilon g$; see §7.

---

## 7. Brazelton's 2875 real lines, seen through Theorem C

The all-real quintic of [Bra26] is $x_0\cdots x_4+t(L_1\cdots L_5+\epsilon g)$ with $t=2^{-47}$ and $\epsilon=2^{-60}$. We classified its $2875$ certified real lines (from the public certificate accompanying [Bra26]) by which coordinate is smallest along the line and by which $L_k$ (if any) nearly vanishes on it. The result (script `structure_n4.py` in the supplement; it needs the certificate file of [Bra26], which we do not redistribute):

| near $\{x_i=0\}$, not near any plane $\{x_i=L_k=0\}$ | near the plane $\{x_i=L_k=0\}$ |
|---|---|
| $240$ for each $i$ | $67$ for each of the $25$ pairs $(i,k)$ |

The number $240=5!\cdot C_2$ is exactly the number of transversal limit lines per hyperplane in Theorem C. The $67$ per plane should come from the excess family of lines in $\{x_i=L_k=0\}$, which is resolved at second order by $\epsilon g$. A formal first-order computation in the plane $P=\{x_i=L_k=0\}\cong\mathbb P^2$, which we have not made rigorous, suggests that the limits are the lines $\ell\subset P$ with
$$g|_\ell\in \mathbb C[s,r]_1\cdot A_\ell+\mathbb C[s,r]_1\cdot B_\ell,\qquad A_\ell=\prod_{j\ne i}x_j|_\ell,\quad B_\ell=\prod_{l\ne k}L_l|_\ell .$$
This is the zero locus of a section of a rank-two quotient bundle $\mathcal Q$ of $\mathrm{Sym}^5S^\vee$ on $\mathbb P^{2\vee}$. Its naive count is $c_2(\mathcal Q)=91$; we computed $c(\mathcal Q)=c(\mathrm{Sym}^5S^\vee)/c(S^\vee)^2$. The difference $91-67=24$ should be absorbed at the eight points $\ell\in\{\{x_j=0\}\cap P\}\cup\{\{L_l=0\}\cap P\}$, where the rank of the subbundle drops. We have not proved this, and we record it as a heuristic. For general $n$, the analogous count would decompose $N_n=d\cdot d!\cdot C_{n-2}+d^2P_n$ with $P_n\in\mathbb Z$. The integrality of $P_n$ is equivalent to $d^2\mid N_n$, which is known [GM08, Lemmas 1–2] (indeed $d^3\mid N_n$). So the numerology gives no extra evidence.

---

## 8. Open questions

**Question 8.1.** Is $M_n=N_n$ for all $n\ge4$? Equivalently, does some real hypersurface of degree $2n-3$ in $\mathbb P^n$ have all its lines real? Theorem C gives $M_n\ge N_n\,(0.334\ldots)^{n+O(\log n)}$.

**Question 8.2.** Is there an arrangement $(h,m)$ for which *all* $d\cdot d!\cdot C_{n-2}$ transversal limit lines are real, for every $n$? For $n=3$ this is automatic (Example 3.4). For $n=4$ we found $1190/1200$ numerically. For $n=5$ we certified $168034/176400$. The secant theorem [EGSV06] gives total reality for each single pair $(i,\sigma)$ whose chords do not cross, but no arrangement makes all chords non-crossing at once.

**Question 8.3.** Develop the second-order theory of Cayley–Salmon pencils $h_1\cdots h_d+t(m_1\cdots m_d+\epsilon g)$, i.e. the "planar" problems of §7 in $H_i\cap M_k\cong\mathbb P^{n-2}$, together with a reality criterion. This would turn Brazelton's numerical search into a structural construction, and might answer Question 8.1.

**Question 8.4.** Is $m_n=(2n-3)!!$ for all $n$? We only know $105\le m_5\le2327$.

---

## References

- [BL20] P. Bürgisser, A. Lerario, *Probabilistic Schubert calculus*, J. reine angew. Math. 760 (2020), 1–58; arXiv:1612.06893.
- [BLLP19] S. Basu, A. Lerario, E. Lundberg, C. Peterson, *Random fields and the enumerative geometry of lines on real and complex hypersurfaces*, Math. Ann. 374 (2019), 1773–1810; arXiv:1610.01205.
- [Bra26] T. Brazelton, *Lines on real quintic threefolds*, arXiv:2612.35222 (December 2026); certificates at github.com/tbrazel/real-quintic-threefolds.
- [EGSV06] A. Eremenko, A. Gabrielov, M. Shapiro, A. Vainshtein, *Rational functions and real Schubert calculus*, Proc. Amer. Math. Soc. 134 (2006), 949–957.
- [FK13] S. Finashin, V. Kharlamov, *Abundance of real lines on real projective hypersurfaces*, Int. Math. Res. Not. IMRN 2013, no. 16, 3639–3646.
- [GM08] D. B. Grünberg, P. Moree, *Sequences of enumerative geometry: congruences and asymptotics* (with an appendix by D. Zagier), Experiment. Math. 17 (2008), no. 4; arXiv:math/0610286.
- [Har79] J. Harris, *Galois groups of enumerative problems*, Duke Math. J. 46 (1979), 685–724.
- [Joh17] F. Johansson, *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic*, IEEE Trans. Comput. 66 (2017), 1281–1292.
- [Kat83] S. Katz, *Degenerations of quintic threefolds and their lines*, Duke Math. J. 50 (1983), 1127–1135.
- [Kle74] S. Kleiman, *The transversality of a general translate*, Compositio Math. 28 (1974), 287–297.
- [Kra69] R. Krawczyk, *Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken*, Computing 4 (1969), 187–201.
- [OT14] C. Okonek, A. Teleman, *Intrinsic signs and lower bounds in real algebraic geometry*, J. reine angew. Math. 688 (2014), 219–241.
- [Sot03] F. Sottile, *Enumerative real algebraic geometry*, in: Algorithmic and Quantitative Real Algebraic Geometry, DIMACS Ser. Discrete Math. Theoret. Comput. Sci. 60 (2003), 139–179.
- [Yah22] T. Yahl, *Computing Galois groups of Fano problems*, arXiv:2209.07010 (2022).
