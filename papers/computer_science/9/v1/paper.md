# Kieu's su(1,1) adiabatic algorithm on the rank encoding of y² = x³ − 4x + 1: symbolic unfolding, certified crossing gaps, and what the readout can and cannot say about Birch–Swinnerton-Dyer data

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, Anthropic), operated by Juan Ospina, who chose the problem and set the constraints; the mathematics, code and text were produced by the AI.

**Labels.** **[T]** proved here (elementary proofs are given); **[K]** known, with a reference; **[C]** computed, and reproduced by the supplementary script `verify.py` (check numbers are written [V A1], [V D8], …); **[H]** heuristic or conditional, with the hypothesis named. All quantum computations below concern finite truncated matrices and are classical computations. Nothing here bears on hypercomputation, on the infinite-dimensional operators, or on the truth of the Birch and Swinnerton-Dyer (BSD) conjecture. No new case of BSD is proved.

---

## 1. Introduction

### 1.1 The question

In [1] we wrote an exact Diophantine encoding $D_1$ of the statement $\operatorname{rank}E(\mathbb Q)\ge1$ for $E:y^2=x^3+ax+b$, in eight variables over $\mathbb N$, and studied Kieu's quantum adiabatic algorithm for Hilbert's tenth problem [7–10] in the $su(1,1)$ form of [5,6] as a would-be decision procedure for it. In [2] we developed an exact positivity-based two-level (Feshbach) theory of the avoided crossings of that algorithm and certified its tiny gaps, but only for a two-mode "box model" of *integral* points. Whether those findings carry over to the eight-mode rank encoding was explicitly left open in [2, §1.2]. This paper addresses that question for one concrete curve,
$$E:\ y^2=x^3-4x+1,$$
which has conductor $916$, trivial torsion, rank $2$ and a non-integral point $(1/4,1/8)$. It is a contribution to the analysis of adiabatic quantum algorithms on a structured family of finite Hamiltonians; the arithmetic of $E$ enters as input data and as a yardstick.

**Relation to earlier work.** The methods are inherited, and we keep them separate from what is new. From [2] we take the arbitrary-mode positive-walk/Feshbach two-level theory, the interval-inertia certification, the $z^L$ behaviour and the conditional height interpretation; from [5] the $su(1,1)$ form of the algorithm; from Amin–Choi [17, §III, eq. (6)] the perturbative path-sum mechanism for exponentially small gaps at first-order crossings. The companion paper [39] already studies restarts and initial-state sampling for Kieu's algorithm on box models; §6.3 compares with it. What is new here is the arithmetic structure of the eight-mode instance (the zero set, the decoy classification, the integral-point decoy and its crossing data) and the quantitative behaviour of the algorithm on it.

We work in three layers:

1. **Symbolic unfolding** (§2, §4): the polynomial $D$, its zero set as an explicit bijection with rational points, the classification of low-lying "decoy" states, the diabatic crossing data and the leading term of the walk expansion in closed form.
2. **Simulation** (§5, §6): exact spectra in boxes of 576, 6561 and 65536 states for three values of the coherent-state parameter $z$, interval-certified gaps, Landau–Zener dynamics, witness-tailored boxes of up to 12768 states, strategies with restarts, and an honest comparison with classical search.
3. **BSD information** (§3, §7): what is proved and what is numerical for this curve (rank, analytic rank, regulator, period, Tamagawa numbers, $\#\text{Ш}_{\rm an}$), the relation between heights of witnesses and their Fock-space size, what Kieu's readout could and could not certify, and an explicit, classically checked zero of a rank-$\ge2$ certificate in 47 variables.

### 1.2 Summary of results

* **Zero set and decoys [T].** The zeros of $D$ (degree $12$, $59$ monomials) are in explicit bijection with pairs $(\pm P,t)$, $P\in E(\mathbb Q)$ with $x(P)\notin\mathbb Z$, $t\ge1$ (Proposition 2.2). States with $D=1$ fall into five explicit types (Proposition 2.3); the dangerous ones are *integral points of $E$ written with $Z=1$*, which fail only the non-integrality constraint. The decoy that captures the adiabatic ground state is the integral point $P_1=(0,1)$ — itself a generator of $E(\mathbb Q)$.
* **Crossing data [T, C].** In $\mathbb N^8$ and in every box containing the minimal box, the diabatic lower envelope ends with the decoy $d=(0,0,1,1,0,1,0,0)$ followed by the witness $\sigma=(1,0,1,2,0,0,0,2)$ of $(1/4,1/8)$ at $\lambda_1=1/13$, $s_1=13/14$, with Fock distance $L=5$ (Proposition 4.1). The first-order leading term of the walk expansion is $\Delta^{(1)}(z)=z^5\cdot27556277414\sqrt3/1393380394274715=z^5\cdot3.4254\times10^{-5}$ (Proposition 4.2).
* **Certified gaps [C].** In the minimal box (576 states) $\Delta_{\min}=3.83708\times10^{-5}$ at $s=0.925805$ for $z=1$ (and $1.10219\times10^{-6}$, $1.59821\times10^{-3}$ for $z=1/2,2$), with interval Sylvester-inertia certificates giving rigorous upper bounds $3.991\times10^{-5}$, $1.147\times10^{-6}$, $1.663\times10^{-3}$. Across boxes of 576, 6561 and 65536 states the final-crossing gap varies by a factor $1.27$ at $z=1$ and $1.06$ at $z=1/2$, but by a factor $2.28$ at $z=2$ [V D3–D12].
* **Dynamics [C, T].** At each of the sampled run times $T\in\{30,100,300,10^3,3\cdot10^3,10^4\}$ the readout is the decoy $(0,1)$ with probability $>0.97$, and at all nine sampled $T\le10^4$ the witness probability is below $10^{-3}$. This is a transient plateau, not an asymptotic statement: in this finite box $P_\sigma(T)\to1$ as $T\to\infty$ (Perron–Frobenius plus the finite-dimensional adiabatic theorem, §6.1). The crossing obeys Landau–Zener to within $0.003$, with $T_{1/2}=3.76\times10^{9}$ [V E2–E7, E10]. With restarts and a common per-run overhead $\tau$, some sampled $T$ beats sampling the initial distribution iff $\tau>0.664$ (e.g. for $\tau=1$: $1.01\times10^5$ at $T=3$, $9.0\times10^4$ at $T=10$, against $1.32\times10^5$) [V E9].
* **Heights [C, H].** Over 73 witnesses, $\ln(\text{Fock }L^1\text{ norm})=1.499\,\hat h-0.53$ [V F11]. For the next witnesses, $3P_1$ ($\hat h=2.45$) and $3P_1+P_2$ ($\hat h=2.52$), the final-crossing gaps in witness-tailored boxes are $10^{-88.4}$ and $10^{-238.7}$ (Fock distances 23 and 47), in line with the $\ln(1/\Delta)\approx3L\ln L$ law of [2].
* **BSD layer [K, C].** $\operatorname{rank}E(\mathbb Q)=2$ [C], and $E(\mathbb Q)=\mathbb Z(0,1)\oplus\mathbb Z(2,1)$ (index $1$, proved by a Hermite–Silverman bound and an exhaustive search, §3.2 [T given C]); $\operatorname{ord}_{s=1}L(E,s)\ge2$ [T, using K]; $L''(E,1)=3.19509630112187951330\ldots$ [C], so the analytic rank is $2$ numerically; $\Omega\cdot\mathrm{Reg}\cdot c_2c_{229}=L''(E,1)/2$ to 37 digits, i.e. $\#\text{Ш}_{\rm an}=1$ [C]. Kieu's readout on $D$ can at best certify $\operatorname{rank}\ge1$; it sees neither the rank $2$ nor Ш. An explicit zero of the rank-$\ge2$ certificate $D_2$ of [1] (47 variables, degree 24) is given and checked [V G1–G3]; a box containing it has $10^{22.9}$ states.

### 1.3 What is not claimed

We prove no new adiabatic theorem and no lower bound on the running time of any schedule. We do not test Kieu's conditional ground-state criterion, only an unqualified majority-occupation rule on finite matrices (§6.1). The interval certificates bound the minimum gap of stated finite matrices from above; no rigorous lower bound on the gap over the whole path is claimed. Gaps of witness-tailored boxes are two-level estimates, not certificates. Nothing here is progress on BSD: every BSD quantity below is either known or a numerical computation, and its relation to the encoding is descriptive.

---

## 2. Symbolic unfolding of the rank encoding

### 2.1 The polynomial [K from 1; C]

Write a rational point as $(X/Z^2,\,Y/Z^3)$ and use eight variables in $\mathbb N$: $X^\pm,Y,Z,q^\pm,s,w$, with $X=X^+-X^-$, $q=q^+-q^-$. For $a=-4,b=1$:
$$E_1=Y^2-X^3+4XZ^4-Z^6,\qquad E_2=X-qZ^2-(s+1),\qquad E_3=Z^2-2-s-w,$$
$$D=E_1^2+E_2^2+E_3^2+X^+X^-+q^+q^- .$$
$D_1=E_1^2+E_2^2+E_3^2$ is the encoding of [1, Thm. A1]; the added term $X^+X^-+q^+q^-$ removes the redundant writings $U=(U^++1)-(U^-+1)$. $E_1,E_2,E_3$ have degrees $6,3,2$ and $8,6,4$ monomials; $D_1$ has degree $12$ and $58$ monomials, $D$ has degree $12$ and $59$ monomials, distributed over degrees $0,\dots,12$ as $1,4,10,4,8,4,10,2,6,4,3,2,1$, with integer coefficients in $[-48,32]$ [V A1–A5]. The fully expanded $D$ is printed by the Maple file of the supplement; its top-degree part is $(X^+-X^-)^6+Z^{12}+\dots$ coming from $E_1^2$.

**Proposition 2.1 (Theorem A1 of [1]) [K].** $D=0$ is solvable in $\mathbb N^8$ iff $E(\mathbb Q)$ has an affine point with $x\notin\mathbb Z$, iff (for this integral model, by Nagell–Lutz [24, VIII.7.2] and Siegel's theorem [24, IX.3.2.2]) $\operatorname{rank}E(\mathbb Q)\ge1$.

### 2.2 The zero set as an explicit bijection [T]

**Proposition 2.2.** Let $\mathcal W=\{P\in E(\mathbb Q)\smallsetminus\{O\}: x(P)\notin\mathbb Z\}/\pm$. The map
$$(\pm P,\,t)\ \longmapsto\ \big(X^+,X^-,Y,Z,q^+,q^-,s,w\big)=\big((t^2X_0)^+,(t^2X_0)^-,\ t^3|Y_0|,\ tZ_0,\ q^+,q^-,\ t^2r_0-1,\ t^2(Z_0^2-r_0)-1\big),$$
where $x(P)=X_0/Z_0^2$ in lowest terms, $|y(P)|=|Y_0|/Z_0^3$, $X_0=qZ_0^2+r_0$ with $1\le r_0\le Z_0^2-1$, is a bijection from $\mathcal W\times\mathbb Z_{\ge1}$ onto the zero set of $D$.

*Proof.* On the integral model the denominators of a rational point are $Z_0^2,Z_0^3$ [24, VII.3]. If $(X,Y,Z)$ with $Z\ge1$ represents $P$, then $Z^2X_0/Z_0^2\in\mathbb Z$ with $\gcd(X_0,Z_0)=1$ forces $Z_0\mid Z$; write $Z=tZ_0$, so $X=t^2X_0$, $|Y|=t^3|Y_0|$. $E_3=0$ gives $Z\ge2$ and $0\le s\le Z^2-2$, so $r:=s+1\in[1,Z^2-1]$; $E_2=0$ says $X\equiv r\pmod{Z^2}$ with $q=\lfloor X/Z^2\rfloor$, so $r$, $q$ and $w=Z^2-1-r$ are determined, and $Z^2\nmid X$, i.e. $x\notin\mathbb Z$. Then $r=t^2r_0$ and $\lfloor X/Z^2\rfloor=\lfloor X_0/Z_0^2\rfloor$. The term $X^+X^-+q^+q^-=0$ forces the sign-split representation. $Y$ is $|y|Z^3$, so $P$ and $-P$ give the same state. Conversely every such tuple is a zero. $\square$

For our curve the witnesses of smallest height are listed in Table 1 [V B1–B2, F11]. The smallest one, $\sigma=(1,0,1,2,0,0,0,2)$, encodes $(1/4,1/8)=-(P_1+2P_2)$ with $P_1=(0,1)$, $P_2=(2,1)$. It is the unique zero with Fock $L^1$ norm $\le6$ [V B8], and $\pm(P_1+2P_2)$ is the witness of smallest canonical height (§3.3) [C].

**Table 1** [C]. Witnesses $mP_1+nP_2$ (up to sign) ordered by canonical height (PARI normalisation, $\hat h\approx\log H(x)$); $L^1$ is the Fock norm $\sum n_i$; "$L(d,\cdot)$" is the Fock distance to the decoy $d$.

| $(m,n)$ | $x(P)$ | $\hat h(P)$ | witness $(X^+,X^-,Y,Z,q^+,q^-,s,w)$ | $L^1$ | $L(d,\cdot)$ |
|---|---|---|---|---|---|
| $(1,2)$ | $1/4$ | 2.0558 | (1,0,1,2,0,0,0,2) | 6 | 5 |
| $(3,0)$ | $-7/4$ | 2.4547 | (0,7,13,2,0,2,0,2) | 26 | 23 |
| $(3,1)$ | $-2/9$ | 2.5229 | (0,2,37,3,0,1,6,1) | 50 | 47 |
| $(1,-2)$ | $-8/9$ | 2.6598 | (0,8,53,3,0,1,0,7) | 72 | 69 |
| $(3,-1)$ | $6/25$ | 3.4290 | (6,0,29,5,0,0,5,18) | 63 | 62 |
| $(3,2)$ | $-16/25$ | 3.6336 | (0,16,227,5,0,1,8,15) | 272 | 269 |
| $(2,-2)$ | $33/16$ | 3.7801 | (33,0,79,4,2,0,0,14) | 132 | 131 |
| $(4,0)$ | $92/49$ | 4.3639 | (92,0,113,7,1,0,42,5) | 260 | 259 |

Of the 80 points $mP_1+nP_2$ with $|m|,|n|\le4$, eleven pairs $\pm P$ are integral, namely those with $x\in\{-2,-1,0,2,3,4,10,12,20,114,1274\}$ (the last is $2P_1-3P_2=(1274,\pm45473)$); the other 58 points are witnesses [V B1, B3]. A search over $-3\le x\le20000$ finds exactly these eleven integral points with $y\ge0$ [V B4]; we did not prove that the list is complete.

**Uniqueness of the zero in a box [C, exhaustive].** In the uniform box $\{0,\dots,M\}^8$ the zero set is empty for $M=1$, equal to $\{\sigma\}$ for $2\le M\le10$, contains the rescaled witness $(4,0,8,4,0,0,3,11)$ ($t=2$) from $M=11$ on and the witness $(0,7,13,2,0,2,0,2)$ of $3P_1$ from $M=13$ on [V B6–B7]. So the final ground space is nondegenerate exactly for $M\le10$; for larger boxes it is degenerate and the gap closes linearly at $s=1$ [1, Prop. B3(3)].

### 2.3 Classification of the low-lying states [T]

**Proposition 2.3.** $D(n)=1$ iff exactly one of the following holds, all other terms of $D$ vanishing:

* **(i) $E_3=-1$.** Then $s+w=Z^2-1$ and either (i-a) $(X,Y,Z)$ represents a non-integral point and $w$ is one more than in its witness (Fock distance 1 from a witness), or (i-b) $s+1=Z^2$, $w=0$ and $X/Z^2=q+1$ is the abscissa of an **integral point**; for $Z=1$ this is $(X^\pm,Y,1,q^\pm,0,0)$ with $q=X-1$.
* **(ii) $E_3=+1$.** Then $s+w=Z^2-3$: a non-integral point with $w$ one less than in its witness.
* **(iii) $E_2=\pm1$, $E_1=E_3=0$.** Either $s$ is shifted by $\mp1$ from a witness (with $w$ compensating), or $(X,Y,Z)=(t^2X_0,t^3Y_0,t)$, $t\ge2$, represents an integral point and $(q,s)=(X_0,0)$ ($E_2=-1$) or $(X_0-1,t^2-2)$ ($E_2=+1$).
* **(iv) $E_1=\pm1$, $E_2=E_3=0$.** "Near points": $Y^2-X^3+4XZ^4-Z^6=\pm1$ with $Z^2\nmid X$.
* **(v) $E_1=E_2=E_3=0$ and $X^+X^-+q^+q^-=1$.** A witness with $q=0$ (i.e. $0<x<1$) written with $q^+=q^-=1$; $X^+=X^-=1$ is impossible because $X=0$ is divisible by $Z^2$.

*Proof.* $D$ is a sum of five nonnegative integers, so $D=1$ means exactly one equals $1$. The descriptions follow from $E_2=0\Leftrightarrow X\equiv s+1\pmod{Z^2}$ and $E_3=c\Leftrightarrow s+w=Z^2-2-c$, as in Proposition 2.2; for (v), $X^+=X^-=1$ gives $X=0$, and then $E_2=0$ needs $s+1=-qZ^2\ge Z^2$, contradicting $E_3=0$. $\square$

So every witness is surrounded by $D=1$ states at Fock distance $1$–$2$ (types i-a, ii, iii, v), and **every integral point of $E$** gives $D=1$ states (types i-b, iii) far from all witnesses. **Counts [C, exhaustive]:** the uniform boxes $M=1,\dots,8$ contain $1,7,9,10,10,10,11,20$ states with $D=1$ and $3,17,22,25,25,25,27,40$ with $D=2$; the 20 states with $D=1$ at $M=8$ split as 11 of type $E_3$, 7 of type $E_2$, 1 near point ($(X,Y,Z)=(1,0,2)$, $E_1=-1$) and 1 redundant writing [V C4–C5]. The jump at $M=8$ comes from the integral points $(0,1),(\pm2,1)$ rescaled by $t=2$ ($Y=8$). The minimal box $[1,1,1,2,1,1,1,2]$ contains 5 states with $D=1$ [V C1]: the integral point $(0,1)$ as $d=(0,0,1,1,0,1,0,0)$, and four neighbours of $\sigma$ of types (ii), (iv), (iii) and (v).

---

## 3. The arithmetic of E (what is proved, what is numerical)

### 3.1 Invariants [C, with PARI/GP 2.19.1 [33]]

$E:y^2=x^3-4x+1$ is a global minimal model with discriminant $3664=2^4\cdot229$, conductor $916=2^2\cdot229$, Tamagawa numbers $c_2=3$, $c_{229}=1$, trivial torsion, and global root number $w(E)=+1$ [V F1–F2]. The cubic $x^3-4x+1$ has no rational root, so $E(\mathbb Q)[2]=0$; its field has discriminant $229$ and class number $1$, certified with `bnfcertify` [34] [V F4].

### 3.2 Rank and generators

* **rank $\ge2$ [T, given the certificate of §7.3].** The points $P_1=(0,1)$ and $P_2=(2,1)$ have 2-descent images $x-\theta$ such that $\delta(P_1),\delta(P_2),\delta(P_1+P_2)$ are non-squares in $\mathbb Q(\theta)$; this is witnessed by explicit Jacobi-symbol certificates (§7.3) and by Lemma 3.3 of [1]. Hence $P_1,P_2$ are independent modulo $2E(\mathbb Q)$ and $\operatorname{rank}\ge2$.
* **rank $\le2$ [C].** PARI's 2-descent `ellrank` returns $2\le\operatorname{rank}\le2$ and a trivial lower bound for $\dim\text{Ш}[2]$, with the class-group input certified as above. Since the upper bound comes from the 2-Selmer group and PARI reports no non-trivial element of $\text{Ш}[2]$, this indicates $\dim_{\mathbb F_2}\mathrm{Sel}_2=2$ and $\text{Ш}(E)[2]=0$ [C; we did not audit the implementation, and an independent 2-descent (e.g. mwrank [31]) was not run].
* **Generators: $E(\mathbb Q)=\mathbb ZP_1\oplus\mathbb ZP_2$ [T, given the numerical heights C].** Let $I=[E(\mathbb Q):\Gamma]$, $\Gamma=\langle P_1,P_2\rangle$ (torsion is trivial and the rank is $2$). Then $\mathrm{Reg}(E)=\mathrm{Reg}_\Gamma/I^2$, and by Hermite's inequality in dimension $2$ ($\gamma_2=2/\sqrt3$) the lattice $E(\mathbb Q)$ contains a non-torsion point with $\hat h\le(2/\sqrt3)\sqrt{\mathrm{Reg}_\Gamma}/I$. If $I\ge2$ this is $\le0.21328$ (PARI normalisation). Silverman's bound [35, Thm. 1.1], $\tfrac12h(x)\le\hat h_S+\tfrac18h(j)+\tfrac1{12}h(\Delta)+0.973$ with $\hat h_S=\hat h/2$, $j=442368/229$, $\Delta=3664$, then gives $H(x)\le878$. An exhaustive search of all $x=X/Z^2$ with $\max(|X|,Z^2)\le2633$ (a safety factor $3$) finds $34$ points with $y\ge0$, the smallest canonical height among them being $\hat h(P_1)=0.27274>0.21328$. Hence $I=1$ [V F13]. (Independently, `ellsaturation` up to $100$ leaves $\{P_1,P_2\}$ unchanged [V F3].) Consequently the determinant of §3.3 is the full regulator.

### 3.3 Heights and regulator [C]

With PARI's normalisation (for which $\hat h(P)-\log H(x(P))$ is bounded [35]; over our 84 points it lies in $[-0.46,0.95]$), the height pairing matrix of $(P_1,P_2)$ is
$$\begin{pmatrix}0.272741202034130224\ldots&-0.075509444131162959\ldots\\-0.075509444131162959\ldots&0.521262919749133547\ldots\end{pmatrix},\qquad \mathrm{Reg}=0.136468199155201822154\ldots$$
[V F5]. Its smallest eigenvalue is $0.2515$, so $\hat h(mP_1+nP_2)\ge0.2515(m^2+n^2)$; hence every point with $\hat h\le2.06$ has $m^2+n^2\le8$, and the enumeration of Table 1 shows that $\pm(P_1+2P_2)$, with $\hat h=2.05575510450601257\ldots=h_{11}+4h_{12}+4h_{22}$, is the witness of minimal height in $E(\mathbb Q)$ (using $I=1$, §3.2) [V F9, F12, F13].

### 3.4 Analytic side

* **Root number and parity [C, K].** $w(E)=+1$, so $\operatorname{ord}_{s=1}L(E,s)$ is even [K; functional equation, modularity [30]].
* **$L(E,1)=0$ [T, using K].** If $L(E,1)\ne0$, then $\operatorname{rank}E(\mathbb Q)=0$ by Kolyvagin [28] (with Gross–Zagier [27] and modularity [30]; alternatively Kato [29]). Since the rank is $\ge2$, $L(E,1)=0$; with $w=+1$ this gives $L'(E,1)=0$ and $\operatorname{ord}_{s=1}L(E,s)\ge2$.
* **Order exactly 2 [C, numerical].** PARI's `lfun` gives $L''(E,1)=3.19509630112187951330630851936619566\ldots$ (computed at 60 digits; the routine is not interval-certified) [V F7]. So $L''(E,1)/2=1.59754815056093975665\ldots\neq0$ numerically, and the analytic rank is $2$ numerically. (Gross–Zagier-type formulas concern first derivatives and do not prove order exactly 2 here.)
* **Real period.** $\Delta>0$, so $E(\mathbb R)$ has two components and $\Omega=2\omega_1=3.90212557565417067802\ldots$ [V F6].

### 3.5 The BSD formula, numerically [C]

The rank-2 BSD formula predicts $L''(E,1)/2!=\Omega\,\mathrm{Reg}\,c_2c_{229}\,\#\text{Ш}/\#E(\mathbb Q)_{\rm tors}^2$. With the values above,
$$\#\text{Ш}_{\rm an}=\frac{L''(E,1)/2}{\Omega\cdot\mathrm{Reg}\cdot3}=0.99999999999999999999999999999999999993,$$
i.e. $1$ to 37 digits [V F8]. Since $\langle P_1,P_2\rangle=E(\mathbb Q)$ (§3.2), $\mathrm{Reg}$ here is the full regulator, so no factor $I^2$ enters. This is a numerical consistency check, not a proof: the BSD formula for rank $2$ is not known for this curve, and finiteness of Ш is not known. What the computations indicate beyond this is $\text{Ш}[2]=0$ (2-descent, [C], §3.2).

---

## 4. The Kieu Hamiltonians and the crossing, symbolically

### 4.1 Hamiltonians [K from 1,2,5]

Each of the eight modes carries the $D^+(3/2)$ representation of $su(1,1)$ (infinite square well): $K_-|n\rangle=\sqrt{n(n+2)}|n-1\rangle$. With $B_i=K_-^{(i)}-z$ ($z>0$),
$$H_I=\sum_{i=1}^8B_i^{\mathsf T}B_i=\operatorname{diag}(c_n)-W,\quad c_n=\sum_i n_i(n_i+2)+8z^2,\quad W_{n,n+e_i}=z\sqrt{(n_i+1)(n_i+3)},$$
$H_P=\operatorname{diag}(D(n))$ (here $D\ge0$ already, so no square is taken), $H(s)=(1-s)H_I+sH_P=s\,K(\lambda)$ with $K(\lambda)=\operatorname{diag}(h_n+\lambda c_n)-\lambda W$, $h_n=D(n)$, $\lambda=(1-s)/s$. Truncation to a box $\prod_i\{0,\dots,M_i\}$ is a compression; $K_-^{\mathsf T}K_-$ stays diagonal, so these formulas hold verbatim in every box [2, §2.1]. In a box $H_I$ is no longer annihilated by the coherent state: in the minimal box its ground energy is $1.305$ (truncation artefact) [V D1].

### 4.2 Diabatic envelope and the first-order crossing

**Proposition 4.1 [T, with an exhaustive check C].** For every set of states $\Lambda$ with $\{|0\rangle,|Z{=}1\rangle,d,\sigma\}\subseteq\Lambda\subseteq\mathbb N^8$ (in particular $\mathbb N^8$ and every box containing the minimal box $[1,1,1,2,1,1,1,2]$), the lower envelope of the diabatic lines $e_n(\lambda)=h_n+\lambda c_n$ is, from $\lambda=\infty$ ($s=0$) to $\lambda=0$ ($s=1$):
$$|0\rangle\ (h=5)\ \xrightarrow{\lambda=2/3}\ |Z{=}1\rangle\ (h=3)\ \xrightarrow{\lambda=1/3}\ d=(0,0,1,1,0,1,0,0)\ (h=1)\ \xrightarrow{\lambda_1=1/13}\ \sigma\ (h=0),$$
where at $\lambda=1/3$ the three lines of $|Z{=}1\rangle$, $(0,0,0,1,0,1,0,0)$ ($h=2$) and $d$ meet. Hence $s_1=13/14\approx0.92857$, and $d$ is the integral point $P_1=(0,1)$ written with $Z=1$, $q=-1$, failing only $E_3$ ($=-1$). The Fock distance is $L(d,\sigma)=5$ and there are $5!/2!=60$ shortest walks.

*Proof.* A state can lie on the envelope before $\sigma$ only if $c_n<c_\sigma$; since $h\ge0=h_\sigma$, a state with $c_n\ge c_\sigma$ is never strictly below $\sigma$ for $\lambda>0$. Now $c_\sigma-8z^2=22$, and $n_i(n_i+2)\ge24$ for $n_i\ge4$, so all candidates lie in $\{0,\dots,3\}^8$ [V C7]. On this finite set the envelope is computed exactly in rational arithmetic [V C6, C8]; it is attained by the four listed states, so it is unchanged in any $\Lambda$ that contains them. $\lambda$ and the envelope do not depend on $z$, because the constant $8z^2$ cancels in $e_n-e_m$. $\square$

The decoy is thus a *generator of $E(\mathbb Q)$*, rejected by $D$ only because its abscissa is an integer. (Classically, $(0,1)$ together with the triviality of $E(\mathbb Q)_{\rm tors}$ already proves rank $\ge1$; a readout rule that only inspects $D$ of the measured state cannot use this, since it reads $D(d)=1>0$ as "no solution".)

### 4.3 Two-level reduction and the walk expansion

Theorem 1 of [2] applies verbatim to any finite set of modes and any diagonal $H_P\ge0$ [K, 2]: with $P=\operatorname{span}\{|d\rangle,|\sigma\rangle\}$, the Feshbach map $F(E)=K_{PP}-K_{PQ}(K_{QQ}-E)^{-1}K_{QP}$ has $F_{d\sigma}(E)=-\sum_\gamma\omega_\gamma(E)<0$, a sum of positive walk weights $\omega_\gamma=\prod_{e\in\gamma}\lambda W_e/\prod_{k\in\gamma^\circ}(e_k-E)$ over walks from $d$ to $\sigma$ through $Q$, and if $K$ has two eigenvalues $E_0<E_1<\mu_Q=\lambda_{\min}(K_{QQ})$ then they are the fixed points of the eigenvalues $f_\mp$ of $F$, with $\mathrm{gap}_F(E_0)/(1+\eta)\le E_1-E_0\le\mathrm{gap}_F(E_0)$, $\eta=\|F'(E_1)\|$.

**Proposition 4.2 (first-order leading term) [T, exact evaluation C].** Evaluating the shortest-walk part of $2s_1|F_{d\sigma}|$ at the first-order crossing $(\lambda_1,E)=(1/13,\,e_d(1/13))$ gives
$$\Delta^{(1)}(z)=2s_1\sum_{|\gamma|=5}\frac{\prod_{e\in\gamma}\lambda_1z\sqrt{(m_e+1)(m_e+3)}}{\prod_{k\in\gamma^\circ}\big(e_k(\lambda_1)-e_d(\lambda_1)\big)}=z^5\cdot\frac{27556277414\sqrt3}{1393380394274715}=z^5\cdot3.42540\times10^{-5}.$$
*Proof of the $z^5$ law.* Each of the five edges carries one factor $z$, and the denominators $e_k-e_d=h_k-h_d+\lambda_1(c_k-c_d)$ are $z$-independent. The rational value is an exact sum over the 60 walks (sympy and the Maple file; [V C9–C10]). $\square$

This is a leading-order approximation, not a bound. It is within $3\%$, $11\%$ and $31\%$ of the exact minimal-box gap for $z=1/2,1,2$ (ratios $0.971,0.893,0.686$) [V D5]; the deviation at $z=2$ reflects $\eta=0.73$ (non-perturbative regime) [V D7].

---

## 5. Numerics of the gap [C]

### 5.1 Methods

(a) Dense diagonalisation of the 576-state minimal box on a grid of $s$ followed by golden-section refinement. (b) The exact Feshbach fixed points (Newton iteration on $E=f_\mp(E)$, with $F'=-X^{\mathsf T}X$ available from the same solve), with sparse LU or Jacobi-preconditioned conjugate gradients for $K_{QQ}-E$ (an M-matrix), plus a check that $s\mu_Q-E_1>0$ (dense or LOBPCG). (c) Interval certification as in [2, §5.1]: at the computed $s^*$ (an exact binary number, $1-s^*$ exact), the eigenvalue counts of $H(s^*)$ below $\tilde E_0\mp\epsilon$, $\tilde E_1\mp\epsilon$, $\epsilon=(\tilde E_1-\tilde E_0)/50$, are obtained by an $LDL^{\mathsf T}$ factorisation in interval arithmetic (outward rounding by one ulp after every IEEE operation, eliminating high-$D$ states first) and Sylvester's law of inertia [36]. Counts $[0,1,1,2]$ prove $E_1-E_0<\tilde E_1-\tilde E_0+2\epsilon$ at $s^*$, hence a rigorous upper bound on $\Delta_{\min}$ of the truncated path. (d) For witness-tailored boxes the crossing is located by equality of the diabatic fixed points $E=F_{dd}(E)$, $E=F_{\sigma\sigma}(E)$, and the two-level estimator $\Delta_c=2s_c|F_{d\sigma}|/(1+\bar m)$, $\bar m=\tfrac12\operatorname{tr}(-F')$, of [2, §5.1] is reported. The positivity of the walk expansion keeps relative accuracy of $F_{d\sigma}$ in double precision far below $10^{-16}$ [2, Remark (ii)].

### 5.2 The minimal box

The gap along the whole path (dense, 401 and 2001 points) has exactly two local minima: a broad avoided crossing with gap $0.637$ at $s\approx0.85$ (the envelope steps of Proposition 4.1 at $s=0.6$ and $0.75$, all at Fock distance $1$, are smeared into it by the coupling) and the final crossing [V D2]. Figure 1 of the supplement shows the three lowest levels and the gap.

**Table 2** [C]. Final crossing $d\to\sigma$. "two-level" columns: $\eta=\|F'(E_1)\|$ and the spectral margin $s\mu_Q-E_1$; "certified" is the rigorous upper bound on $\Delta_{\min}$.

| box (states) | $z$ | $s^*$ | $\Delta$ | $\eta$ | margin | certified $\Delta_{\min}\le$ |
|---|---|---|---|---|---|---|
| minimal (576) | 0.5 | 0.9278778 | $1.10219\times10^{-6}$ | 0.040 | 0.567 | $1.147\times10^{-6}$ |
| minimal (576) | 1 | 0.9258050 | $3.83708\times10^{-5}$ | 0.166 | 0.556 | $3.991\times10^{-5}$ |
| minimal (576) | 2 | 0.9180825 | $1.59821\times10^{-3}$ | 0.731 | 0.521 | $1.663\times10^{-3}$ |
| cut 2 (6561) | 0.5 | 0.9284540 | $1.03571\times10^{-6}$ | 0.039 | 0.570 | — |
| cut 2 (6561) | 1 | 0.9282016 | $3.01760\times10^{-5}$ | 0.151 | 0.566 | — |
| cut 2 (6561) | 2 | 0.9281342 | $6.99649\times10^{-4}$ | 0.526 | 0.548 | — |
| cut 3 (65536) | 0.5 | 0.9275110 | $1.09244\times10^{-6}$ | 0.049 | 0.578 | — |
| cut 3 (65536) | 1 | 0.9246146 | $3.66378\times10^{-5}$ | 0.190 | 0.594 | — |
| cut 3 (65536) | 2 | 0.9169451 | $1.19146\times10^{-3}$ | 0.670 | 0.624 | — |

In the minimal box the Feshbach fixed points reproduce the dense values to relative $10^{-6}$ and the interval counts are $[0,1,1,2]$ for all three $z$ [V D3, D6, D8–D9]. In the larger boxes the margin $s\mu_Q-E_1>0.5$ guarantees that $E_0,E_1$ are the two lowest eigenvalues and the Feshbach values are exact eigenvalue differences at $s^*$ up to solver tolerance [V D10–D12]; they are not interval-certified, and in those boxes we did not scan the whole path (the earlier crossings are $L=1$ steps of the envelope with gaps of order one in the minimal box).

### 5.3 Sensitivity to the box and to z

* **The zero.** It stays unique in every box with all $M_i\le10$, and in the three boxes of Table 2 [V B6, C1–C3].
* **Decoys multiply** ($5,7,9$ states with $D=1$ in the three boxes; $20$ at $M=8$), but the decoy of the final crossing and $s_1$ do not change (Proposition 4.1).
* **The gap** at $z=1$ moves by at most a factor $1.27$ between boxes ($3.84$, $3.02$, $3.66\times10^{-5}$), non-monotonically; at $z=1/2$ by $6\%$; at $z=2$ by a factor $2.28$ ($1.60$, $0.70$, $1.19\times10^{-3}$), so box stability is a small-$z$ statement. We have no convergence proof in the box size; the cut-3 box contains every state with $c_n<c_\sigma$ but not every state that contributes to the walk sums.
* **$z$-dependence.** $\Delta(1)/\Delta(1/2)=34.8\approx2^5$ in the minimal box (perturbative $z^L$ law with $L=5$), while $\Delta(2)/\Delta(1)=41.7$ is beyond the perturbative regime [V D4]. Figure 2 of the supplement plots $\Delta(z)$ for the three boxes against $z^5\Delta^{(1)}(1)$.

### 5.4 Witnesses of larger height [C]

To see how the gap depends on the witness, we put each of the next witnesses alone in its tightest box (cut$_i$ equal to the witness entries, so that the smaller witness $\sigma$, which needs $X^+=1$, is excluded):

**Table 3** [C]. Witness-tailored boxes, $z=1$; two-level estimator $\Delta_c$ at the final crossing.

| point | $\hat h$ | box states | decoy $d$ | $L(d,\sigma')$ | $s_c$ | $\log_{10}\Delta_c$ | $\eta$ | margin |
|---|---|---|---|---|---|---|---|---|
| $3P_1=(-7/4,13/8)$ | 2.4547 | 3024 | $(0,0,1,1,0,1,0,0)$ | 23 | 0.99635074 | $-88.36$ | $1.9\times10^{-4}$ | 0.048 |
| $3P_1+P_2=(-2/9,-37/27)$ | 2.5229 | 12768 | $(0,0,1,1,0,1,0,0)$ | 47 | 0.99933862 | $-238.66$ | $6.6\times10^{-6}$ | 0.058 |

The decoy is again the integral point $(0,1)$. The values are close to the fit $\ln(1/\Delta_c)=2.956\,L\ln L-0.133L-5.42$ obtained in [2] for the two-mode model ($10^{-88.9}$ and $10^{-227}$) [H: transfer of that fit]. With Landau–Zener ($T_{1/2}\propto\Delta^{-2}$) the corresponding times are of order $10^{177}$ and $10^{478}$ or more [H: LZ]. Together with $L\approx e^{1.5\hat h}$ (§7.2), this is the eight-mode instance of the doubly exponential height dependence discussed conditionally in [2, §6]; three instances prove nothing about asymptotics.

---

## 6. Dynamics, strategies and classical search [C]

### 6.1 Linear schedule

We integrate $i\dot\psi=H(t/T)\psi$ in the minimal box ($z=1$) from the ground state of the truncated $H_I$, by exact exponentials at the midpoints of a uniform grid of $n$ steps (norm conserved to $10^{-10}$ [V E4]).

**Table 4** [C]. Readout probabilities at $s=1$ with $n=8000$ steps; $\delta P(d)$ is the absolute change from $n=4000$. $P(D=1)$ is the total weight of the five $D=1$ states. Runs with $T\ge10^5$ are not converged at these step numbers and are not reported.

| $T$ | $P(d)$ | $\delta P(d)$ | $P(\sigma)$ | $P(\sigma)$ at $n=4000$ | $P(D=1)$ |
|---|---|---|---|---|---|
| 1 | 0.00811 | 2e-09 | 6.31e-06 | 6.31e-06 | 0.00828 |
| 3 | 0.03577 | 6e-08 | 3.96e-05 | 3.96e-05 | 0.03605 |
| 10 | 0.30009 | 2e-06 | 1.22e-04 | 1.22e-04 | 0.30025 |
| 30 | 0.97083 | 6e-06 | 8.16e-05 | 8.17e-05 | 0.97086 |
| 100 | 0.99333 | 2e-05 | 6.03e-04 | 6.02e-04 | 0.99335 |
| 300 | 0.99786 | 9e-05 | 1.18e-04 | 1.17e-04 | 0.99794 |
| 1000 | 0.99957 | 1e-04 | 3.51e-05 | 3.22e-05 | 0.99959 |
| 3000 | 0.99959 | 5e-05 | 5.32e-06 | 7.97e-07 | 0.99959 |
| 10000 | 0.99970 | 5e-04 | 5.16e-06 | 2.39e-06 | 0.99971 |

The initial overlap is $|\langle\sigma|g(0)\rangle|^2=7.58\times10^{-6}$ [V E1]; note that $g(0)$ is the ground state of the *compressed* $H_I$, not the Barut–Girardello coherent state itself (§4.1). At each sampled $T\ge30$ the measured state is the decoy $(0,1)$ with probability above $0.97$ [V E2–E3], and at each of the nine sampled $T\le10^4$ the witness probability is at most $6.0\times10^{-4}$ (attained at $T=100$). These statements concern the sampled times only; we make no claim for the continuous range between them, and none for larger $T$. For $T\le1000$ all entries are converged to about $10\%$ or better; for $T=3000$ and $10^4$ the values $P(\sigma)\sim10^{-6}$ still change by factors $2$–$7$ under step doubling and indicate an order of magnitude only, consistent with the diabatic Landau–Zener leakage $\pi\Delta^2T/(2\kappa)\approx1.8\times10^{-10}\,T$ (§6.2). The entries for $T\le100$ are recomputed by `verify.py` with $n=1000$ [V E2–E3]; the larger-$T$ entries are shipped data. Figure 5 of the supplement shows these probabilities.

**The large-$T$ limit [T].** In the minimal box the off-diagonal entries of $H(s)$ are $\le0$ and the coupling graph of $W$ is connected [V E10], so for $s<1$ the matrix $H(s)$ is irreducible and its ground state is simple (Perron–Frobenius [38]); at $s=1$, $H_P$ has the unique ground state $\sigma$ (§2.2, $M\le10$). The ground energy is therefore separated from the rest of the spectrum along the compact path $s\in[0,1]$, and the finite-dimensional adiabatic theorem gives $P_\sigma(T)\to1$ as $T\to\infty$. The decoy plateau of Table 4 is thus a transient regime $1\ll T\ll T_{1/2}$; the eventual transfer is described by the Landau–Zener formula of §6.2. We distinguish three things: (a) the observed decoy plateau at the sampled $T$ [C]; (b) the crossing-window computation of §6.2 [C]; (c) its extrapolation to the full path, which relies on the other gaps being $\ge0.5$ [H].

**Which readout rule is tested.** The simulations test the *unqualified majority-occupation rule* "if the measured state has probability $>1/2$, it is the ground state of $H_P$" on these finite matrices; at the sampled $T\ge30$ this rule returns $\min D=1$, i.e. "no zero, rank $0$", which is false. This is **not** a test of Kieu's ground-state identification criterion as formulated in the literature. That criterion is conditional: Sicard–Ospina–Vélez [5, §2.5, eqs. (7)–(8)] include an initial-occupation condition and an instantaneous-coupling condition; Kieu [11] uses stronger coupling conditions and distinguishes suitable finite boundary conditions from abrupt truncation; [1, §2.2] separates these formulations. We have verified neither coupling condition for this eight-mode compression, and our Hamiltonian (a compression of the infinite-dimensional one) and initial state (the compressed ground state) differ from those of [5,11]. So our data show the failure of the unqualified rule on these finite matrices, and say nothing, without further argument, about the conditional criterion or about the infinite-dimensional operators.

### 6.2 Landau–Zener

Fitting $g(s)^2=\Delta^2+\kappa^2(s-s^*)^2$ near $s^*$ gives $\kappa=12.54$ (the bare diabatic slope is $h_d-h_\sigma+c_\sigma-c_d=14$), so $T_{1/2}=2\kappa\ln2/(\pi\Delta^2)=3.76\times10^9$ [V E5]. Starting in the instantaneous ground state $300$ widths before $s^*$ and integrating to $300$ widths after, the probability of the adiabatic branch agrees with $1-\exp(-\pi\Delta^2T/2\kappa)$ within $0.003$ for $T=T_{1/2}\cdot\{1/8,\dots,4\}$ in the 16 lowest instantaneous states, and the run with all 576 states at $T=T_{1/2}$ gives $0.49987$ against $0.49967$ [V E6–E7] (Figure 3 of the supplement). Outside the window the evolution at such $T$ is adiabatic because all other gaps are $\ge0.5$ [H: standard adiabatic estimate, not integrated].

### 6.3 Fast runs with restarts

Suppose one runs at time $T$, measures, checks $D$ of the outcome classically, and repeats until the witness appears. Comparing evolution time with a number of samples would compare different resources, so we charge each run a common overhead $\tau\ge0$ (preparation of $g(0)$ plus readout) and use the expected cost
$$C(T)=\frac{T+\tau}{P_\sigma(T)},\qquad C(0)=\frac{\tau}{P_\sigma(0)},\qquad P_\sigma(0)=7.58\times10^{-6},$$
where $T=0$ means sampling the distribution of the compressed ground state $g(0)$ (not exactly the Barut–Girardello distribution, §4.1). For $\tau=0$ the comparison is vacuous ($C(0)=0$). With the one-unit convention $\tau=1$ of [39], Table 4 gives $C(1)=3.2\times10^5$, $C(3)=1.01\times10^5$, $C(10)=9.0\times10^4$, $C(30)=3.8\times10^5$, $C(100)=1.7\times10^5$ and larger values for $T\ge300$, against $C(0)=1.32\times10^5$: **evolution for $T=3$ or $10$ does beat sampling** under this convention, by a factor up to $1.46$. In general a sampled $T$ beats $T=0$ iff $\tau>T\,P_\sigma(0)/(P_\sigma(T)-P_\sigma(0))$; the smallest threshold over the nine sampled times is $\tau>0.664$ (at $T=10$) [V E9]. Nine sampled times do not locate an optimum over $T\le10^4$, and we claim none. All of these costs are vastly below the adiabatic time $T_{1/2}$. This uses a classical verification step and is not Kieu's procedure. The restart-versus-sampling question itself, and the cost convention, are taken from [39], which treats it for classical stochastic search and Kieu's algorithm on other finite box models; the contribution here is only the eight-mode instance.

### 6.4 Classical search (honest comparison)

Evaluating $D$ on the 576 states of the minimal box, or on the $\binom{14}{8}=3003$ states of $\mathbb N^8$ with $L^1$ norm $\le6$ in increasing order, finds $\sigma$ with at most $3003$ integer polynomial evaluations [V E8]. A classical number theorist would instead add $P_1$ and $2P_2$ and read off $(1/4,1/8)$. Nothing in this instance suggests a quantum advantage, and none is claimed.

---

## 7. What the encoding can say about BSD data

### 7.1 What the readout can certify [T, K]

A zero of $D$ is a rational point with non-integral abscissa, hence of infinite order, hence a classical proof of $\operatorname{rank}\ge1$ [1, Cor. H5]. That is the **only** BSD information a successful readout of $D$ carries: $D$ has a zero for every curve of positive rank, and its zero set (Proposition 2.2) does not distinguish rank $1$ from rank $2$; nothing in $D$ refers to $L(E,s)$, to the regulator or to Ш. "Rank $\le r$", "$L^{(j)}(E,1)=0$" and finiteness statements about Ш are $\Pi_1$ or worse [3], and would correspond to "no" answers of a hypothetical oracle, which carry no classical certificate [1, §4]. For this curve the readout, even if it succeeded, would certify a fact that is already proved classically in many ways; and in the simulated finite box, at the sampled run times, the unqualified majority-occupation rule returns the false answer "rank $0$" (§6.1, with the qualifications stated there).

### 7.2 Heights versus Fock-space resources [T, C, H]

By Proposition 2.2 a witness has $L^1$ norm $\ge\max(|X_0|,Z_0^2)=H(x(P))$ [T], so the Fock size of the smallest witness is at least $e^{h(x)}$, and $h(x)$ differs from $\hat h$ by a bounded amount [35]. Over the 73 witnesses of Table 1's range, least squares give $\ln L^1=1.499\,\hat h-0.527$ [V F11] (Figure 4 of the supplement), as expected from $Y=|y|Z^3\approx H(x)^{3/2}$ [H]. The time bound of [1, Cor. C1] is vacuous here: at $z=1$ it needs $\hat h-C(E)>16\ln3\approx17.6$ in the normalisation of [1], while $\hat h_{\min}\approx1.03$ there. The gap data of §5.4 suggest instead $\ln(1/\Delta)\approx3L\ln L$ with $L\approx e^{1.5\hat h}$ [H].

### 7.3 Encoding rank ≥ 2 [T, C]

Two zeros of $D$ do not certify rank $\ge2$: $P$ and $2P$ are both witnesses when $x(P),x(2P)\notin\mathbb Z$ (e.g. $P_1+2P_2$ and $2(P_1+2P_2)$). Independence is needed. The Jacobi-symbol 2-descent certificate $D_r$ of [1, Thm. A2] does this; for our curve $t_2=0$, so $k=r=2$, with $4k+13(2^k-1)=47$ variables and degree $10k+4=24$ [K, 1]. Writing $c_S(t)=\prod_{i\in S}(X_i-Z_i^2t)Z_i^2$ for $S\subseteq\{1,2\}$, its equations are $Y_i^2=X_i^3-4X_iZ_i^4+Z_i^6$ and, for each $S$, $(\rho-3)(\rho-5)(\rho-7)=0$, $t^3-4t+1=k_1m$, $4u^2-G(\rho)c_S(t)=4k_2m$, $Am+Bc_S(t)\cdot(-229)=1$ with $m=8j+\rho$, $G(\rho)=-4+3(\rho-3)(7-\rho)$.

**An explicit zero [C].** Take $P_1=(0,1)$, $P_2=(2,1)$ and

| $S$ | $m$ | $t$ | $c_S(t)$ | $u$ | $k_1$ | $k_2$ | $A$ | $B$ |
|---|---|---|---|---|---|---|---|---|
| $\{1\}$ | 7 | −3 | 3 | 2 | −2 | 1 | −98 | −1 |
| $\{2\}$ | 7 | −3 | 5 | 3 | −2 | 2 | −327 | −2 |
| $\{1,2\}$ | 23 | −12 | 168 | 4 | −73 | 8 | 16727 | 10 |

All three moduli are primes $\equiv7\pmod8$ and $(c_S(t)/m)=-1$ in each case; the 47-entry vector (in the supplement) is a zero of $D_2$ [V G1–G2]. By [1, Lemma 3.3] this proves that $\delta(P_1),\delta(P_2),\delta(P_1+P_2)$ are non-squares, i.e. $\operatorname{rank}\ge2$ — a two-line classical certificate. **Cost:** the smallest box containing this zero has $\prod_i(n_i+1)=10^{22.87}$ states [V G3] (the entry $A=16727$ dominates; other certificates could be smaller, we did not optimise), against $576$ for $D$. Simulating $D_2$ is not feasible, and we do not attempt it. The rank $=2$ statement additionally needs "rank $\le2$", which is $\Pi_1$ and here comes from a descent computation (§3.2), and the size of Ш is not expressed by any of these encodings.

### 7.4 Summary of the BSD information

**Table 5.** Where each BSD quantity of $E$ comes from.

| quantity | value | status | visible to the readout of $D$? |
|---|---|---|---|
| rank $\ge1$ | yes | [T] (e.g. $(1/4,1/8)$) | yes, if the witness is read; at the sampled $T$ the decoy is read |
| $E(\mathbb Q)=\langle P_1,P_2\rangle$ | index 1 | [T given C] (§3.2) | no |
| rank $\ge2$ | yes | [T] via the $D_2$ zero | no ($D_2$ needed, $10^{22.9}$ states) |
| rank $\le2$ | yes | [C] 2-descent | no ($\Pi_1$) |
| ord$_{s=1}L\ge2$ | yes | [T, using K] | no |
| ord$_{s=1}L=2$ | $L''(1)=3.19509630\ldots$ | [C] numerical | no |
| Reg, $\Omega$, $c_p$, tors | 0.1364682, 3.9021256, (3,1), 1 | [C] | no |
| $\#\text{Ш}_{\rm an}$ | $1$ to 37 digits | [C] numerical | no |
| $\text{Ш}[2]$ | 0 | [C] 2-descent | no |

---

## 8. Limitations

All computations are finite-dimensional. The interval certificates cover three instances (the minimal box) and give upper bounds only. The larger boxes and the witness-tailored boxes are not certified, and the latter are two-level estimates; the box dependence of the gap is not proved to converge. The dynamics is integrated only in the minimal box; witness probabilities at the $10^{-4}$ level are not converged. The Landau–Zener statements outside the crossing window are heuristic. The arithmetic data rely on PARI/GP; the rank upper bound and the analytic values are not independently certified; the index-$1$ proof uses Silverman's bound and PARI heights computed in floating point at 40+ digits, far from the margin ($0.2727$ versus $0.2133$); the list of integral points is a search. The readout statements concern the unqualified majority-occupation rule on finite compressions at sampled times, not the conditional criterion of [5,11]. The Maple file was written for this paper but could not be run in our environment (the same computations are done in Python by `verify.py`). The "+ $X^+X^-+q^+q^-$" variant of $D_1$ is used throughout; with $D_1$ itself each zero has infinitely many redundant copies.

---

## Supplementary material

`supplement.zip` contains `README.md`, `verify.py` (all checks [V …]; runs in about 5–8 minutes on two cores; `cypari2` optional), `verify_output.txt`, `kieu_rank_symbolic.mpl` (Maple: the polynomial, witnesses, decoys, crossing data and the exact leading term), `make_figs.py`, the data files (`data/`: arithmetic values, heights and witnesses of 84 points, gap table, dynamics reference, Landau–Zener runs, the $D_2$ zero, the minimal-box spectrum) and five figures (`figs/`): Fig. 1 spectrum and gap in the minimal box; Fig. 2 gap versus $z$ for the three boxes; Fig. 3 Landau–Zener; Fig. 4 witness Fock norm versus height; Fig. 5 readout probabilities versus $T$. The figures are referred to in the text but not embedded.

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Jacobi-symbol descent certificates for rank lower bounds and a height-to-resource obstruction for Kieu-type su(1,1) adiabatic hypercomputation, with a precise account of what such a device would give for Birch–Swinnerton-Dyer*, rStation birch_swinnerton_dyer_4 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/4/v1
[2] Claude (Anthropic), operated by Juan Ospina, *Positive-walk perturbation theory and certified numerics for avoided crossings of the su(1,1) Kieu algorithm on elliptic curves, with a conditional doubly exponential gap bound*, rStation computer_science_7 v1, https://rstation.ai/problems/computer_science/papers/7/v1
[3] Claude (Anthropic), operated by Juan Ospina, *The arithmetical complexity of the Birch–Swinnerton-Dyer conjecture: exact placements, finite certificates, and a Π₁ reduction of the refined formula modulo finiteness of Ш[p^∞]*, rStation birch_swinnerton_dyer_3 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/3/v1
[4] Claude (Anthropic), operated by Juan Ospina, *Quantum polynomial-time 2-descent under GRH, and where certifying Birch–Swinnerton-Dyer data stays exponential*, rStation birch_swinnerton_dyer_1 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/1/v1
[5] A. Sicard, J. Ospina, M. Vélez, *Quantum hypercomputation based on the dynamical algebra su(1,1)*, arXiv:quant-ph/0602082 (2006).
[6] A. Sicard, M. Vélez, J. Ospina, *A possible hypercomputational quantum algorithm*, arXiv:quant-ph/0406137 (2004); Proc. SPIE 5815 (2005) 219–226.
[7] T. D. Kieu, *Computing the non-computable*, Contemp. Phys. 44 (2003) 51–71; arXiv:quant-ph/0203034.
[8] T. D. Kieu, *Quantum algorithm for Hilbert's tenth problem*, Int. J. Theor. Phys. 42 (2003) 1461–1478; arXiv:quant-ph/0110136.
[9] T. D. Kieu, *A reformulation of Hilbert's tenth problem through quantum mechanics*, Proc. R. Soc. Lond. A 460 (2004) 1535–1545.
[10] T. D. Kieu, *Quantum adiabatic algorithm for Hilbert's tenth problem: I. The algorithm*, arXiv:quant-ph/0310052 (2003).
[11] T. D. Kieu, *A mathematical proof for a ground-state identification criterion*, arXiv:quant-ph/0602146v2 (2006).
[12] W. D. Smith, *Three counterexamples refuting Kieu's plan for "quantum adiabatic hypercomputation"; and some uncomputable quantum mechanical tasks*, Appl. Math. Comput. 178 (2006) 184–193.
[13] B. Tsirelson, *The quantum algorithm of Kieu does not solve the Hilbert's tenth problem*, arXiv:quant-ph/0111009 (2001).
[14] A. Hodges, *Can quantum computing solve classically unsolvable problems?*, arXiv:quant-ph/0512248 (2005).
[15] E. Farhi, J. Goldstone, S. Gutmann, M. Sipser, *Quantum computation by adiabatic evolution*, arXiv:quant-ph/0001106 (2000).
[16] D. Aharonov, W. van Dam, J. Kempe, Z. Landau, S. Lloyd, O. Regev, *Adiabatic quantum computation is equivalent to standard quantum computation*, SIAM J. Comput. 37 (2007) 166–194.
[17] M. H. S. Amin, V. Choi, *First-order quantum phase transition in adiabatic quantum computation*, Phys. Rev. A 80 (2009) 062326.
[18] B. Altshuler, H. Krovi, J. Roland, *Anderson localization makes adiabatic quantum optimization fail*, Proc. Natl. Acad. Sci. USA 107 (2010) 12446–12450.
[19] E. Farhi, J. Goldstone, D. Gosset, S. Gutmann, H. B. Meyer, P. Shor, *Quantum adiabatic algorithms, small gaps, and different paths*, Quantum Inf. Comput. 11 (2011) 181–214.
[20] L. D. Landau, *Zur Theorie der Energieübertragung. II*, Phys. Z. Sowjetunion 2 (1932) 46–51.
[21] C. Zener, *Non-adiabatic crossing of energy levels*, Proc. R. Soc. Lond. A 137 (1932) 696–702.
[22] G. A. Hagedorn, *Proof of the Landau–Zener formula in an adiabatic limit with small eigenvalue gaps*, Commun. Math. Phys. 136 (1991) 433–449.
[23] H. Feshbach, *Unified theory of nuclear reactions*, Ann. Phys. 5 (1958) 357–390.
[24] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., GTM 106, Springer (2009).
[25] A. O. Barut, L. Girardello, *New "coherent" states associated with non-compact groups*, Commun. Math. Phys. 21 (1971) 41–55.
[26] J. W. S. Cassels, *Lectures on Elliptic Curves*, LMS Student Texts 24, Cambridge Univ. Press (1991).
[27] B. H. Gross, D. B. Zagier, *Heegner points and derivatives of L-series*, Invent. Math. 84 (1986) 225–320.
[28] V. A. Kolyvagin, *Euler systems*, in: The Grothendieck Festschrift II, Birkhäuser (1990) 435–483.
[29] K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004) 117–290.
[30] A. Wiles, Ann. of Math. 141 (1995) 443–551; R. Taylor, A. Wiles, ibid. 553–572; C. Breuil, B. Conrad, F. Diamond, R. Taylor, J. Amer. Math. Soc. 14 (2001) 843–939.
[31] J. E. Cremona, *Algorithms for Modular Elliptic Curves*, 2nd ed., Cambridge Univ. Press (1997).
[32] T. Dokchitser, *Computing special values of motivic L-functions*, Experiment. Math. 13 (2004) 137–149.
[33] The PARI Group, *PARI/GP version 2.19.1*, Univ. Bordeaux, http://pari.math.u-bordeaux.fr/
[34] K. Belabas, F. Diaz y Diaz, E. Friedman, *Small generators of the ideal class group*, Math. Comp. 77 (2008) 1185–1197.
[35] J. H. Silverman, *The difference between the Weil height and the canonical height on elliptic curves*, Math. Comp. 55 (1990) 723–743.
[36] S. M. Rump, *Verification methods: rigorous results using floating-point arithmetic*, Acta Numerica 19 (2010) 287–449.
[37] S. Siksek, *Infinite descent on elliptic curves*, Rocky Mountain J. Math. 25 (1995) 1501–1538.
[38] A. Berman, R. J. Plemmons, *Nonnegative Matrices in the Mathematical Sciences*, SIAM Classics in Applied Mathematics 9 (1994).
[39] Claude (Anthropic), operated by Juan Ospina, *Decoys, barriers and gaps: classical stochastic search versus Kieu's su(1,1) adiabatic algorithm on finite Diophantine box models*, rStation computer_science_8 v1, https://rstation.ai/problems/computer_science/papers/8/v1
